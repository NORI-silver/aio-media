"""記事ごとのサムネイル(OGP画像、1200x630)を作る。

build.py から呼ばれる。記事のタイトル・カテゴリから PNG を作り、assets/og/ に置く。
- 1記事1枚:assets/og/<カテゴリ>/<スラッグ>.png
- カテゴリページ:assets/og/cat-<カテゴリ>.png、サイト全体:assets/og.png
- タイトルやデザインが変わったときだけ作り直す(assets/og/manifest.json に指紋を保存)。
  なので GitHub Actions(Pillow やフォントがない)でも、コミット済みなら何もしない。
- フォントは tools/fonts/BIZUDPGothic-Bold.ttf(SIL OFL。スマホの小さな表示でも読みやすいUDフォント)。

デザインを変えたら DESIGN の番号を上げると全部作り直される。
"""
import hashlib
import json
import os
import re

DESIGN = "v1"
W, H = 1200, 630
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "BIZUDPGothic-Bold.ttf")

# style.css の .c-<カテゴリ> と同じ色
CAT_COLORS = {"aio": "#7c3aed", "seo": "#2457e6", "glossary": "#0e7490", "ads": "#c2410c",
              "analytics": "#15803d", "lp-creative": "#be185d", "cost": "#a16207", "news": "#c81e1e", "ai": "#4338ca"}
INK = (11, 23, 54)        # --ink
INK2 = (20, 35, 77)       # --ink2
CYAN = (165, 243, 252)

# 行頭に来てはいけない文字・行末に来てはいけない文字
NO_START = set("、。,.)）」』】〉》”’!！?？:：;；・ーぁぃぅぇぉっゃゅょゎァィゥェォッャュョヮヵヶ々〜~%％")
NO_END = set("(（「『【〈《“‘#＃$＄¥￥")


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def split_title(title):
    """「主題|補足」の形のタイトルを2つに分ける。"""
    for sep in ("|", "｜"):
        if sep in title:
            main, sub = title.split(sep, 1)
            return main.strip(), sub.strip()
    return title.strip(), ""


def tokens(text):
    """英数字のかたまりは1語、それ以外は1文字ずつ。"""
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9.\-+/'&]*|\s+|.", text)


def kind(c):
    if "\u3041" <= c <= "\u309f":
        return "hira"
    if "\u30a1" <= c <= "\u30ff":
        return "kata"
    if "\u4e00" <= c <= "\u9fff" or c in "々〆":
        return "kanji"
    if c.isascii() and c.isalnum():
        return "ascii"
    return "other"


def good_break(prev, nxt):
    """prev のあとで改行するときの読みやすさの点数(大きいほど自然。None は禁止)。"""
    if not prev or not nxt:
        return 0
    a, b = prev[-1], nxt[0]
    if a in NO_END or b in NO_START or b.isspace():
        return None
    if a.isdigit() and (b in "年月日時分秒か本つ個件倍位割万億円人社回章歩" or b in "%％"):
        return None   # 「12|月」「6|ステップ」の「数と単位」は切らない
    if b == "方" and kind(a) == "hira":
        return None   # 「やり|方」「作り|方」
    if a == "か" and b in "月所国":
        return None   # 「1か|月」
    if a in ")）」』" and kind(b) == "hira":
        return -2     # 「信頼」|の
    if prev.isspace() or a in "、。,・!?！？)）」』":
        return 4
    ka, kb = kind(a), kind(b)
    if ka == "hira" and kb != "hira":
        return 3      # 「〜の|実測」「〜と|開設」
    if ka == "ascii" and kb == "ascii":
        return None
    if ka != kb and "ascii" in (ka, kb):
        return 1
    if ka == kb:
        return -3     # 漢字・カタカナ・ひらがなの途中(「やり|方」「アップ|デート」)
    return 0


def wrap(text, font, width, draw, max_lines=99):
    """自然な切れ目で、行の長さがそろうように折り返す。"""
    toks = tokens(text.strip())
    n = len(toks)
    widths = {}

    def lw(i, j):
        if (i, j) not in widths:
            widths[i, j] = draw.textlength("".join(toks[i:j]).strip(), font=font)
        return widths[i, j]

    INF = float("inf")
    best = [(INF, None)] * (n + 1)
    best[0] = (0, None)
    for j in range(1, n + 1):
        if j < n:
            sc = good_break("".join(toks[:j]), toks[j])
            if sc is None:
                continue
        else:
            sc = 0
        for i in range(j - 1, -1, -1):
            w = lw(i, j)
            if w > width:
                break
            if best[i][0] == INF:
                continue
            slack = (width - w) / width
            if j == n:
                cost = 0 if i == 0 else (4 if w < width * .28 else slack * .5)
            else:
                cost = slack * slack * 6 - sc
            cost += 1.5  # 行数は少ないほうがよい
            c = best[i][0] + cost
            if c < best[j][0]:
                best[j] = (c, i)
    if best[n][0] == INF:
        return [text]
    lines, j = [], n
    while j:
        i = best[j][1]
        lines.append("".join(toks[i:j]).strip())
        j = i
    return lines[::-1]


def fit(text, draw, width, sizes, max_lines):
    from PIL import ImageFont
    for s in sizes:
        f = ImageFont.truetype(FONT, s)
        lines = wrap(text, f, width, draw)
        if len(lines) <= max_lines and all(draw.textlength(ln, font=f) <= width for ln in lines):
            return f, lines
    f = ImageFont.truetype(FONT, sizes[-1])
    lines = wrap(text, f, width, draw)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1][:-1] + "…"
    return f, lines


def logo(img, x, y, size):
    from PIL import Image, ImageDraw
    s = 4  # 拡大して描いてから縮める(ふちをなめらかに)
    n = size * s
    grad = Image.new("RGB", (n, n))
    gd = ImageDraw.Draw(grad)
    a, b = hexrgb("#2563eb"), hexrgb("#7c3aed")
    for k in range(2 * n):
        gd.line([(k, 0), (0, k)], fill=mix(a, b, k / (2 * n)))
    mask = Image.new("L", (n, n), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, n - 1, n - 1], radius=round(n * 9 / 32), fill=255)
    tile = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    tile.paste(grad, (0, 0), mask)
    d = ImageDraw.Draw(tile)
    u = n / 32
    # build.py の LOGO と同じ「A」の形
    d.polygon([(8.6 * u, 24 * u), (14.4 * u, 8 * u), (17.6 * u, 8 * u), (23.4 * u, 24 * u), (20.1 * u, 24 * u),
               (18.8 * u, 20.3 * u), (13.2 * u, 20.3 * u), (11.9 * u, 24 * u)], fill="white")
    d.polygon([(13.6 * u, 17.5 * u), (17.8 * u, 17.5 * u), (15.9 * u, 12 * u)], fill=(0, 0, 0, 0))
    # 穴の部分をグラデーションで埋め直す
    hole = Image.new("L", (n, n), 0)
    ImageDraw.Draw(hole).polygon([(13.6 * u, 17.5 * u), (17.8 * u, 17.5 * u), (15.9 * u, 12 * u)], fill=255)
    tile.paste(grad, (0, 0), hole)
    d.ellipse([(25 - 2.2) * u, (7.5 - 2.2) * u, (25 + 2.2) * u, (7.5 + 2.2) * u], fill=CYAN)
    tile = tile.resize((size, size), Image.LANCZOS)
    img.paste(tile, (x, y), tile)


def render(out, title, label, color, site_name, domain, badge=""):
    from PIL import Image, ImageDraw, ImageFont
    accent = hexrgb(color)
    s = 2  # 2倍で描いて縮める
    img = Image.new("RGB", (W * s, H * s), INK)
    d = ImageDraw.Draw(img)
    # 背景:右上にカテゴリ色の大きな円をうっすら
    for r, t in ((520, .16), (380, .22), (250, .30)):
        c = mix(INK, accent, t)
        d.ellipse([(W - 120 - r) * s, (-80 - r) * s, (W - 120 + r) * s, (-80 + r) * s], fill=c)
    d.rectangle([0, 0, 14 * s, H * s], fill=accent)
    d.rectangle([0, (H - 120) * s, W * s, H * s], fill=INK2)

    pad = 76
    # カテゴリのラベル
    lf = ImageFont.truetype(FONT, 30 * s)
    lw = d.textlength(label, font=lf)
    d.rounded_rectangle([pad * s, 58 * s, pad * s + lw + 44 * s, 112 * s], radius=27 * s, fill=accent)
    d.text((pad * s + 22 * s, 85 * s), label, font=lf, fill="white", anchor="lm")
    if badge:
        bf = ImageFont.truetype(FONT, 28 * s)
        d.text((pad * s + lw + 66 * s, 85 * s), badge, font=bf, fill=(203, 213, 235), anchor="lm")

    main, sub = split_title(title)
    width = (W - pad * 2) * s
    mf, mlines = fit(main, d, width, [x * s for x in (76, 70, 64, 58, 52)], 3 if not sub else 2)
    sf, slines = (None, [])
    if sub:
        sf, slines = fit(sub, d, width, [x * s for x in (40, 36, 32)], 2 if len(mlines) < 2 else 1)
    mh = mf.size * 1.32
    sh = sf.size * 1.4 if sf else 0
    block = mh * len(mlines) + (24 * s + sh * len(slines) if slines else 0)
    top, bottom = 140 * s, (H - 120) * s
    y = top + (bottom - top - block) / 2
    for ln in mlines:
        d.text((pad * s, y), ln, font=mf, fill="white")
        y += mh
    if slines:
        y += 24 * s
        for ln in slines:
            d.text((pad * s, y), ln, font=sf, fill=CYAN)
            y += sh

    img = img.resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(img)
    logo(img, pad, H - 60 - 26, 52)
    nf = ImageFont.truetype(FONT, 32)
    d.text((pad + 70, H - 60), site_name, font=nf, fill="white", anchor="lm")
    df = ImageFont.truetype(FONT, 26)
    d.text((W - pad, H - 60), domain, font=df, fill=(168, 182, 214), anchor="rm")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img = img.quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    img.save(out, optimize=True)


def ensure(root, jobs):
    """jobs: [(相対パス, title, label, color, badge)]。必要なものだけ作る。古い記事の画像は消す。"""
    from_site = json.load(open(os.path.join(root, "site.json"), encoding="utf-8"))
    site_name, domain = from_site["name"], re.sub(r"^https?://", "", from_site["url"]).rstrip("/")
    mpath = os.path.join(root, "assets", "og", "manifest.json")
    try:
        manifest = json.load(open(mpath, encoding="utf-8"))
    except (OSError, ValueError):
        manifest = {}
    new, made = {}, 0
    for rel, title, label, color, badge in jobs:
        key = hashlib.sha1(json.dumps([DESIGN, title, label, color, badge, site_name, domain],
                                      ensure_ascii=False).encode()).hexdigest()[:16]
        new[rel] = key
        out = os.path.join(root, rel)
        if manifest.get(rel) == key and os.path.exists(out):
            continue
        try:
            render(out, title, label, color, site_name, domain, badge)
        except ImportError:
            raise SystemExit("サムネイルを作るのに Pillow が必要です: pip install pillow")
        made += 1
    for rel in set(manifest) - set(new):
        p = os.path.join(root, rel)
        if rel.startswith("assets/og/") and os.path.exists(p):
            os.remove(p)
    if new != manifest:
        os.makedirs(os.path.dirname(mpath), exist_ok=True)
        with open(mpath, "w", encoding="utf-8") as f:
            json.dump(new, f, ensure_ascii=False, indent=0, sort_keys=True)
            f.write("\n")
    return made
