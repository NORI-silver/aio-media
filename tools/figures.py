# 図解SVGを作る(content/figures/*.svg)。幅360の縦長でスマホでも等倍近くで読める。
# 使い方: python3 tools/figures.py → 記事では {{figure:名前|キャプション}} で埋め込む。色や文字は assets/style.css の .fig .f-*。
import os, html
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content", "figures")
W = 360
def esc(s): return html.escape(s, quote=True)

class Fig:
    def __init__(self, name, label):
        self.name, self.label, self.parts, self.h = name, label, [], 0
    def add(self, s): self.parts.append(s)
    def box(self, x, y, w, h, cls, title=None, lines=(), num=None, tsize=None):
        self.add(f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/>')
        tx = x + (44 if num else 14)
        ty = y + 25
        if num is not None:
            self.add(f'<circle class="f-num" cx="{x+22}" cy="{y+22}" r="12"/><text class="f-numt" x="{x+22}" y="{y+26.5}" text-anchor="middle">{num}</text>')
        if title:
            self.add(f'<text class="f-t" x="{tx}" y="{ty}">{esc(title)}</text>'); ty += 21
        for ln in lines:
            self.add(f'<text class="f-s" x="{tx}" y="{ty}">{esc(ln)}</text>'); ty += 18
        self.h = max(self.h, y + h)
    def ctext(self, x, y, s, cls="f-s"):
        self.add(f'<text class="{cls}" x="{x}" y="{y}" text-anchor="middle">{esc(s)}</text>')
    def text(self, x, y, s, cls="f-s"):
        self.add(f'<text class="{cls}" x="{x}" y="{y}">{esc(s)}</text>')
    def arrow(self, x1, y1, x2, y2, cls="f-ar"):
        self.add(f'<line class="{cls}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#ah-{self.name})"/>')
    def path(self, d, cls="f-ar"):
        self.add(f'<path class="{cls}" d="{d}" fill="none" marker-end="url(#ah-{self.name})"/>')
    def save(self, pad=8):
        h = self.h + pad
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" role="img" aria-label="{esc(self.label)}">'
               f'<defs><marker id="ah-{self.name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="f-ah"/></marker></defs>'
               + "".join(self.parts) + "</svg>\n")
        open(os.path.join(OUT, self.name + ".svg"), "w", encoding="utf-8").write(svg)

# ---- 1〜9. 「SEOとAIOの仕組み」記事の図(小学生にもわかるたとえ:図書館と司書さん)
def steps_fig(name, label, steps, numbered=True):
    f = Fig(name, label)
    y = 6
    for i,(cls,t,lines) in enumerate(steps):
        h = 34 + 18*len(lines) + 6
        f.box(16, y, W-32, h, cls, t, lines, num=(i+1) if numbered else None)
        y2 = y + h
        if i < len(steps)-1:
            f.arrow(W/2, y2+2, W/2, y2+22)
        y = y2 + 26
    f.save()

# 1. 図書館のたとえ
f = Fig("library-analogy", "図書館とGoogleのたとえ:本はWebページ、司書さんはGoogle、本を集めるのがクロール、本の中身をカードにメモするのがインデックス、質問に合う本を選ぶのが検索結果の順位")
cw = (W-32-28)/2
x1, x2 = 16, 16+cw+28
f.box(x1, 6, cw, 40, "f-o"); f.ctext(x1+cw/2, 31, "図書館では", "f-t")
f.box(x2, 6, cw, 40, "f-b"); f.ctext(x2+cw/2, 31, "Googleでは", "f-t")
rows = [("本", "", "Webページ", ""),
        ("司書さん", "", "Google", "(検索エンジン)"),
        ("新しい本を", "集めに行く", "ページを見に行く", "=クロール"),
        ("中身を読んで", "カードにメモ", "中身をメモして整理", "=インデックス"),
        ("質問に合う本を", "えらんで渡す", "役立つ順に並べる", "=検索結果")]
y = 56
for a1, a2, b1, b2 in rows:
    h = 50
    f.box(x1, y, cw, h, "f-w"); f.box(x2, y, cw, h, "f-w")
    if a2:
        f.ctext(x1+cw/2, y+22, a1, "f-s2"); f.ctext(x1+cw/2, y+40, a2, "f-s2")
    else:
        f.ctext(x1+cw/2, y+31, a1, "f-t2")
    if b2:
        f.ctext(x2+cw/2, y+22, b1, "f-s2"); f.ctext(x2+cw/2, y+40, b2, "f-l")
    else:
        f.ctext(x2+cw/2, y+31, b1, "f-t2")
    f.ctext(W/2, y+31, "=", "f-t")
    y += h + 8
f.h = y - 8
f.save()

# 2. Google検索の3ステップ
steps_fig("google-search-flow", "Google検索の3ステップ:ページを見に行く(クロール)、中身を読んでメモする(インデックス)、役立つ順に並べる(検索結果)", [
    ("f-b", "ページを見に行く(クロール)", ["リンクをたどって、新しいページを", "見つけては読みに行く"]),
    ("f-p", "中身を読んでメモする(インデックス)", ["「このページは何の話か」を", "大きなメモ帳に書いて整理する"]),
    ("f-g", "役立つ順に並べる(検索結果)", ["質問されたら、メモ帳から合うページを", "さがして、役立ちそうな順に見せる"]),
])

# 3. AI検索の5ステップ
steps_fig("ai-search-flow", "AI検索が答えを作る5ステップ:質問を聞く、小さな質問に分ける、ページをさがして読む、自分の言葉でまとめる、どこに書いてあったかをそえる", [
    ("f-b", "質問を聞く", ["「AIO対策って何から始めればいい?」"]),
    ("f-b", "小さな質問に分ける", ["1つの質問を、いくつかの", "小さな質問にばらす"]),
    ("f-p", "ページをさがして読む", ["Googleと同じように作ったメモ帳から", "合うページをさがして読む"]),
    ("f-p", "自分の言葉でまとめる", ["読んだページの内容をもとに", "文章で答えを書く"]),
    ("f-g", "どこに書いてあったかをそえる", ["使ったページのリンク(出典)をのせる", "→ ここにのることを「引用」という"]),
])

# 4. 質問を小さく分ける(クエリ ファンアウト)
f = Fig("fanout-tree", "AIが1つの質問を3つの小さな質問に分けて、それぞれでページをさがし、最後に1つの答えにまとめる図")
f.box(16, 6, W-32, 52, "f-b", "大きな質問", ["「AIO対策って何から始めればいい?」"])
cw = (W-32-16)/3
xs = [16 + i*(cw+8) for i in range(3)]
subs = [("AIOって", "なに?"), ("AIに読まれる", "設定は?"), ("えらばれる", "文章は?")]
for x,(a,b) in zip(xs, subs):
    f.path(f"M{W/2} 60 L{x+cw/2} 92")
    f.box(x, 96, cw, 58, "f-p")
    f.ctext(x+cw/2, 121, a, "f-s2"); f.ctext(x+cw/2, 140, b, "f-s2")
    f.arrow(x+cw/2, 156, x+cw/2, 178)
    f.box(x, 182, cw, 34, "f-w"); f.ctext(x+cw/2, 204, "ページを読む", "f-s2")
    f.path(f"M{x+cw/2} 218 L{W/2} 250")
f.box(16, 254, W-32, 52, "f-g", "1つの答えにまとめる", ["読んだページをリンクで紹介する"])
f.save()

# 5. 覚えておく(学習)とその場で調べる(検索)
f = Fig("training-vs-retrieval", "AIがWebページを使う2つの方法の比較:前もって読んで覚えておく学習と、質問されてから調べる検索")
cw = (W-16*2-12)/2
x1, x2 = 16, 16+cw+12
f.box(x1, 6, cw, 58, "f-o"); f.ctext(x1+cw/2, 31, "覚えておく", "f-t"); f.ctext(x1+cw/2, 51, "(学習)", "f-s2")
f.box(x2, 6, cw, 58, "f-g"); f.ctext(x2+cw/2, 31, "その場で調べる", "f-t"); f.ctext(x2+cw/2, 51, "(検索)", "f-s2")
rows = [("たとえると", "係の人が前もって", "本を読んで覚える", "質問されてから", "棚の本を開く"),
        ("いつ読む?", "前もって", "まとめて読む", "質問された", "そのときに読む"),
        ("どこで読んだか", "言えない", "(リンクなし)", "言える", "(リンクあり)"),
        ("サイトに人は", "来ない", "", "来ることがある", "(リンクから)")]
y = 74
for lab, a1, a2, b1, b2 in rows:
    f.text(x1, y+14, lab, "f-l")
    h = 50
    f.box(x1, y+20, cw, h, "f-w"); f.box(x2, y+20, cw, h, "f-w")
    if a2:
        f.ctext(x1+cw/2, y+41, a1, "f-s2"); f.ctext(x1+cw/2, y+60, a2, "f-s2")
    else:
        f.ctext(x1+cw/2, y+50, a1, "f-s2")
    f.ctext(x2+cw/2, y+41, b1, "f-s2"); f.ctext(x2+cw/2, y+60, b2, "f-s2")
    y += 20 + h + 10
f.save()

# 6. 検索結果とAIの答えの見え方
f = Fig("results-vs-answer", "SEOとAIOのゴールの違い:SEOは検索結果のリンクの中で上に並ぶこと、AIOはAIの答えの中で出典として紹介されること")
f.text(16, 18, "SEOのゴール:リンクの列で上に並ぶ", "f-l")
f.box(16, 26, W-32, 150, "f-w")
for i in range(3):
    y = 40 + i*44
    cls = "f-g" if i == 0 else "f-b"
    f.add(f'<rect class="{cls}" x="30" y="{y}" width="{W-60}" height="34" rx="8"/>')
    f.text(42, y+22, "1位  あなたのページ" if i == 0 else f"{i+1}位  ほかのページ", "f-t2" if i == 0 else "f-s2")
f.text(16, 204, "AIOのゴール:AIの答えの中で紹介される", "f-l")
f.box(16, 212, W-32, 150, "f-w")
f.text(30, 238, "AIの答え", "f-t2")
for i,wid in enumerate([290, 270, 280, 200]):
    f.add(f'<rect class="f-p" x="30" y="{250+i*16}" width="{wid}" height="8" rx="4"/>')
f.add(f'<rect class="f-g" x="30" y="322" width="{W-60}" height="30" rx="15"/>')
f.text(44, 342, "出典:あなたのページ", "f-t2")
f.h = 362
f.save()

# 7. 3つの段(SEOとAIOの共通の土台)
f = Fig("seo-aio-layers", "SEOとAIOの関係:読んでもらえる、わかってもらえる、えらばれるの3段。下の2段はSEOとAIOで同じ")
layers = [
    ("f-g", "③ えらばれる", ["SEO:検索結果で上に並ぶ", "AIO:AIの答えで紹介される"], "自分で試したこと・最初に答えを書く"),
    ("f-p", "② わかってもらえる", ["見出しで「何の話か」をはっきり", "ページの説明を正しく書く"], "SEOとAIOで同じ"),
    ("f-b", "① 読んでもらえる", ["見に来るのを止めない", "文字を文字として書く"], "SEOとAIOで同じ"),
]
y = 6
for i,(cls,t,lines,tag) in enumerate(layers):
    inset = 16 + (2-i)*16
    h = 34 + 18*len(lines) + 26
    f.box(inset, y, W-inset*2, h, cls, t, lines)
    f.text(inset+14, y+h-12, "▸ " + tag, "f-l")
    y += h + 8
f.save()

# 8. つまずきやすい4か所
steps_fig("stuck-points", "ページが検索やAIの答えに出てこないときに止まりやすい4か所:見つけてもらえない、入れない、読めない、えらばれない", [
    ("f-w", "見つけてもらえない", ["どこからもリンクされていない", "→ 内部リンク・サイトマップ"]),
    ("f-w", "入れない", ["robots.txt で「入らないで」にしている", "→ 設定を確かめる"]),
    ("f-w", "読めない", ["文字が画像の中やJavaScriptの後にしかない", "→ 本文を文字でHTMLに書く"]),
    ("f-w", "えらばれない", ["質問にまっすぐ答えていない", "→ 最初に答えを書く・試したことを書く"]),
])

# 9. このサイトのいまの状態
f = Fig("site-status", "このサイトのページがGoogleのどこまで進んだか:トップページは見つけた、見に来た、メモしたの3つとも完了。記事は見つけただけ")
stages = ["見つけた", "見に来た", "メモした"]
cw = (W-32-16)/3
y = 6
for name, done, note in [("トップページ", 3, "検索結果に出せる状態"), ("記事(2026年11月9日公開)", 1, "まだ見に来ていない")]:
    f.text(16, y+16, name, "f-t2")
    for i,s in enumerate(stages):
        x = 16 + i*(cw+8)
        f.box(x, y+26, cw, 40, "f-g" if i < done else "f-w")
        f.ctext(x+cw/2, y+51, ("✓ " if i < done else "") + s, "f-s2")
    f.text(16, y+86, "▸ " + note, "f-l")
    y += 104
f.h = y - 10
f.save()
# ---- MCPの記事の図(小学生にもわかるたとえ:USB-Cの差し込み口)
# M1. MCPがないとき・あるとき
f = Fig("mcp-before-after", "MCPがないときは、AIアプリと道具の組み合わせごとに別々のつなぎ方が必要。MCPがあると、どれも同じ差し込み口でつながる")
cw = (W-32-16)/3
xs = [16 + i*(cw+8) for i in range(3)]
def row(y, labels, cls):
    for x,l in zip(xs, labels):
        f.box(x, y, cw, 36, cls); f.ctext(x+cw/2, y+23, l, "f-s2")
ais = ["AIアプリA", "AIアプリB", "AIアプリC"]
tools = ["道具1", "道具2", "道具3"]
f.text(16, 18, "MCPがないとき:組み合わせの数だけ作る", "f-l")
row(28, ais, "f-b")
for a in xs:
    for t in xs:
        f.add(f'<line class="f-ar" x1="{a+cw/2}" y1="66" x2="{t+cw/2}" y2="128"/>')
row(130, tools, "f-o")
f.text(16, 192, "→ 3×3=9通りのつなぎ方が必要", "f-s")
f.text(16, 232, "MCPがあるとき:同じ差し込み口でつながる", "f-l")
row(242, ais, "f-b")
for x in xs:
    f.arrow(x+cw/2, 280, x+cw/2, 302)
f.box(16, 306, W-32, 36, "f-g"); f.ctext(W/2, 330, "MCP(みんなで決めた共通のつなぎ方)", "f-t2")
for x in xs:
    f.arrow(x+cw/2, 344, x+cw/2, 366)
row(370, tools, "f-o")
f.text(16, 432, "→ それぞれ1回作れば、どれとでもつながる", "f-s")
f.h = 436
f.save()

# M2. USB-Cのたとえ
f = Fig("mcp-analogy", "MCPとUSB-Cのたとえ:パソコンはAIアプリ、USB-Cの形はMCP、さしこむ機器はMCPサーバー、機器の中のデータはSearch ConsoleやGA4のデータ")
cw = (W-32-28)/2
x1, x2 = 16, 16+cw+28
f.box(x1, 6, cw, 40, "f-o"); f.ctext(x1+cw/2, 31, "USB-Cでは", "f-t")
f.box(x2, 6, cw, 40, "f-b"); f.ctext(x2+cw/2, 31, "MCPでは", "f-t")
rows = [("パソコン", "", "AIアプリ", "(Claude・ChatGPTなど)"),
        ("USB-Cの形", "(どの機器もさせる)", "MCP", "(共通のつなぎ方)"),
        ("さしこむ機器", "(カメラ・メモリなど)", "MCPサーバー", "(道具の窓口)"),
        ("機器の中の", "写真やデータ", "Search Consoleや", "GA4のデータ")]
y = 56
for a1, a2, b1, b2 in rows:
    h = 50
    f.box(x1, y, cw, h, "f-w"); f.box(x2, y, cw, h, "f-w")
    if a2:
        f.ctext(x1+cw/2, y+22, a1, "f-t2" if a2.startswith("(") else "f-s2"); f.ctext(x1+cw/2, y+40, a2, "f-s2")
    else:
        f.ctext(x1+cw/2, y+31, a1, "f-t2")
    f.ctext(x2+cw/2, y+22, b1, "f-t2" if b2.startswith("(") else "f-s2"); f.ctext(x2+cw/2, y+40, b2, "f-s2")
    f.ctext(W/2, y+31, "=", "f-t")
    y += h + 8
f.h = y - 8
f.save()

# M3. MCPの構成
f = Fig("mcp-architecture", "MCPの構成図:AIアプリ(ホスト)の中に、つなぐ相手ごとにつなぎ係(クライアント)があり、MCPサーバーを通してSearch ConsoleやGA4などにつながる")
f.box(16, 6, W-32, 108, "f-b", "AIアプリ(MCPホスト)", ["例:Claude・ChatGPT・VS Code"])
cw = (W-32-24-16)/3
for i in range(3):
    x = 28 + i*(cw+8)
    f.box(x, 70, cw, 34, "f-w")
    f.ctext(x+cw/2, 92, "つなぎ係", "f-s2")
names = [("窓口", "Search Console"), ("窓口", "GA4"), ("窓口", "ファイル")]
for i,(a,b) in enumerate(names):
    x = 28 + i*(cw+8)
    f.arrow(x+cw/2, 106, x+cw/2, 146)
    f.box(x, 150, cw, 56, "f-p")
    f.ctext(x+cw/2, 173, "MCPサーバー", "f-s2"); f.ctext(x+cw/2, 193, b, "f-t2")
f.add(f'<rect class="f-w" x="{W/2-66}" y="117" width="132" height="22" rx="11"/>')
f.ctext(W/2, 132, "MCPのルールで話す", "f-l")
for i in range(3):
    x = 28 + i*(cw+8)
    f.arrow(x+cw/2, 208, x+cw/2, 236)
f.box(16, 240, W-32, 52, "f-o", "道具やデータの本体", ["Googleのサービス、会社のデータなど"])
f.save()

# M4. MCPサーバーがわたせる3つのもの
f = Fig("mcp-three-things", "MCPサーバーがAIにわたせる3つのもの:やってくれること(ツール)、読める資料(リソース)、お願いのひな形(プロンプト)")
cards = [
    ("f-b", "やってくれること(ツール)", ["AIが「これやって」と呼び出せる操作", "例:ページの登録状況を調べる"]),
    ("f-p", "読める資料(リソース)", ["AIが読んで参考にできるデータ", "例:サイトの記事の一覧"]),
    ("f-g", "お願いのひな形(プロンプト)", ["よく使うお願いの決まった形", "例:「月のまとめを作って」"]),
]
y = 6
for i,(cls,t,lines) in enumerate(cards):
    h = 34 + 18*len(lines) + 6
    f.box(16, y, W-32, h, cls, t, lines, num=i+1)
    y += h + 10
f.save()

# M5. MCPでSearch Consoleを使う流れ
f = Fig("mcp-gsc-flow", "MCPでAIがSearch Consoleを使う流れ:質問する、AIが道具をえらぶ、MCPサーバーがデータを取りに行く、結果をAIにわたす、AIが答える")
steps = [
    ("f-b", "人がAIに聞く", ["「このページ、Googleに登録された?」"]),
    ("f-b", "AIが道具をえらぶ", ["道具の一覧から", "「登録状況を調べる」をえらぶ"]),
    ("f-p", "MCPサーバーが取りに行く", ["Search Consoleにたずねる", "(人が許可した範囲だけ)"]),
    ("f-p", "結果をAIにわたす", ["「登録ずみ」「まだ」などの答え"]),
    ("f-g", "AIがわかりやすく答える", ["「トップは登録ずみ、記事はまだです」"]),
]
y = 6
for i,(cls,t,lines) in enumerate(steps):
    h = 34 + 18*len(lines) + 6
    f.box(16, y, W-32, h, cls, t, lines, num=i+1)
    y2 = y + h
    if i < len(steps)-1:
        f.arrow(W/2, y2+2, W/2, y2+22)
    y = y2 + 26
f.save()

# M6. 安全に使う4つの約束
f = Fig("mcp-safety", "MCPを安全に使う4つの約束:知っている相手だけつなぐ、カギは必要な分だけ、大事な操作は確認してから、カギを人に見せない")
cards = [
    ("知っている相手だけつなぐ", ["信頼できる会社・人が作ったサーバーだけ"]),
    ("カギは必要な分だけわたす", ["見るだけでいいなら「見る」だけの許可"]),
    ("大事な操作は確認してから", ["消す・送る・書きかえる前に人が確認"]),
    ("カギを人に見せない", ["パスワードやキーを記事や共有に書かない"]),
]
y = 6
for i,(t,lines) in enumerate(cards):
    h = 34 + 18*len(lines) + 6
    f.box(16, y, W-32, h, "f-o" if i % 2 == 0 else "f-w", t, lines, num=i+1)
    y += h + 10
f.save()

# M7. サイトのMCP対応
f = Fig("mcp-site-support", "サイトのMCP対応とは、人が見るためのWebページとは別に、AIが使うための窓口(MCPサーバー)を用意すること。検索順位やAIの答えに出ることとは別の話")
cw = (W-32-12)/2
x1, x2 = 16, 16+cw+12
f.box(x1, 6, cw, 112, "f-b"); f.ctext(x1+cw/2, 32, "Webページ", "f-t")
for i,l in enumerate(["人が見る入口", "検索やAIの答えに", "出るのはこちら"]):
    f.ctext(x1+cw/2, 56+i*19, l, "f-s2")
f.box(x2, 6, cw, 112, "f-p"); f.ctext(x2+cw/2, 32, "MCPサーバー", "f-t")
for i,l in enumerate(["AIが使う窓口", "予約・在庫など", "AIが直接さわれる"]):
    f.ctext(x2+cw/2, 56+i*19, l, "f-s2")
f.box(16, 130, W-32, 70, "f-w", "MCPに対応しても", ["検索の順位やAIの答えに出やすくはならない", "→ 出るための工夫はSEOとAIOの基本"])
f.save()

# ---- 7. AIのアクセスと人のアクセス
f = Fig("ai-human-access", "サイトへのアクセス4種類:人の閲覧、AIクローラー、AIがユーザーの代わりに取りに来るアクセス、AIの回答のリンクから来る人。それぞれサーバーログとGA4での見え方が違う")
cards = [
    ("f-g", "人がブラウザで見る", ["検索・SNS・直接アクセスなど", "JavaScriptも画像も読み込む"], "ログ:残る / GA4:記録される"),
    ("f-o", "AIクローラー", ["GPTBot・ClaudeBot・OAI-SearchBotなど", "学習や検索の索引のために巡回"], "ログ:残る / GA4:ふつう記録されない"),
    ("f-p", "AIがユーザーの代わりに取得", ["ChatGPT-User・Claude-Userなど", "質問されたその場でページを読む"], "ログ:残る / GA4:ふつう記録されない"),
    ("f-b", "AIの回答から来た人", ["ChatGPTなどの出典リンクをクリック", "ふつうのブラウザで見る"], "ログ:残る / GA4:参照元つきで記録"),
]
y = 6
for i,(cls,t,lines,tag) in enumerate(cards):
    h = 34 + 18*len(lines) + 26
    f.box(16, y, W-32, h, cls, t, lines, num=i+1)
    f.text(60, y+h-12, "▸ " + tag, "f-l")
    y = y + h + 12
f.save()

# ---- 8. 1つの質問から起きるアクセス
f = Fig("ai-access-timeline", "AI検索で1つの質問をしたときにサイトに起きるアクセスの流れ:事前のクロール、質問時の取得、回答のリンクから人が来る")
steps = [
    ("f-o", "前もって:AIクローラーが巡回", ["ページを集めて検索用の索引を作る", "(この時点では人はまだ来ない)"]),
    ("f-p", "質問された時:AIがページを取得", ["索引から選ぶ・その場で読みに来る", "読んだ内容で答えを作る"]),
    ("f-b", "回答を読んだ人が出典をクリック", ["ここで初めて人がサイトに来る", "クリックされるのは読まれた回数のごく一部"]),
]
y = 6
for i,(cls,t,lines) in enumerate(steps):
    h = 34 + 18*len(lines) + 6
    f.box(16, y, W-32, h, cls, t, lines, num=i+1)
    y2 = y + h
    if i < len(steps)-1:
        f.arrow(W/2, y2+2, W/2, y2+22)
    y = y2 + 26
f.save()
# ---- 9. 広告アカウントの構成(Google広告とMeta広告)
f = Fig("ads-account-structure", "Google広告とMeta広告のアカウント構成の比較:Google広告はアカウント、キャンペーン、広告グループ、広告とキーワード。Meta広告はアカウント、キャンペーン、広告セット、広告")
cw = (W-16*2-12)/2
x1, x2 = 16, 16+cw+12
f.box(x1, 6, cw, 38, "f-b"); f.ctext(x1+cw/2, 31, "Google広告", "f-t")
f.box(x2, 6, cw, 38, "f-p"); f.ctext(x2+cw/2, 31, "Meta広告", "f-t")
rows = [("アカウント", "支払い・計測", "アカウント", "支払い・ピクセル"),
        ("キャンペーン", "種類・予算・入札", "キャンペーン", "目的・予算"),
        ("広告グループ", "キーワードのまとまり", "広告セット", "オーディエンス・配置"),
        ("広告", "見出し・説明文", "広告", "画像・動画・文章")]
y = 58
for i,(a,a2,b,b2) in enumerate(rows):
    h = 52
    for x,t,sub in ((x1,a,a2),(x2,b,b2)):
        f.box(x, y, cw, h, "f-w")
        f.ctext(x+cw/2, y+22, t, "f-t2"); f.ctext(x+cw/2, y+41, sub, "f-s2")
        if i < len(rows)-1:
            f.arrow(x+cw/2, y+h+2, x+cw/2, y+h+16)
    y += h + 20
f.text(x1, y+8, "▸ 予算は主にキャンペーン、", "f-l")
f.text(x1, y+26, "   誰に出すかは広告グループ / 広告セットで決める", "f-l")
f.h = y + 30
f.save()

# ---- 10. コンバージョン計測のしくみ
f = Fig("ads-conversion-flow", "コンバージョン計測のしくみ:広告のクリック、サイトでの成果、ブラウザのタグとサーバーからの送信の2つの経路、広告媒体での重複排除、自動入札の学習の流れ")
y = 6
for i,(cls,t,lines) in enumerate([("f-b", "広告をクリック", ["クリックの情報が付いてサイトへ"]),
                                  ("f-b", "サイトで成果", ["購入・問い合わせの完了"])]):
    h = 34 + 18*len(lines) + 6
    f.box(16, y, W-32, h, cls, t, lines, num=i+1)
    f.arrow(W/2, y+h+2, W/2, y+h+22)
    y += h + 26
cw = (W-16*2-12)/2
x1, x2 = 16, 16+cw+12
for x,t,l1,l2 in ((x1,"ブラウザのタグ","Googleタグ","Metaピクセル"),(x2,"サーバー・入力情報","拡張コンバージョン","コンバージョンAPI")):
    f.box(x, y, cw, 74, "f-w")
    f.ctext(x+cw/2, y+24, t, "f-t2"); f.ctext(x+cw/2, y+44, l1, "f-s2"); f.ctext(x+cw/2, y+62, l2, "f-s2")
    f.arrow(x+cw/2, y+76, x+cw/2, y+96)
y += 100
f.box(16, y, W-32, 58, "f-p", "広告媒体(Google・Meta)", ["同じ成果は1件にまとめる(重複排除)"], num=3)
f.arrow(W/2, y+60, W/2, y+80)
y += 84
f.box(16, y, W-32, 76, "f-g", "自動入札の学習・レポート", ["計測がずれると、AIは", "「ずれた成果」を増やそうとする"], num=4)
f.save()

# ---- 11. 広告予算の逆算
f = Fig("ads-budget-calc", "広告予算の逆算:目標の件数20件と許容CPA1万円を掛けると月の広告予算20万円。許容CPAは1件の利益と成約率から決める")
cw = (W-16*2-36)/2
x1, x2 = 16, 16+cw+36
f.box(x1, 6, cw, 84, "f-b"); f.ctext(x1+cw/2, 30, "目標の件数(月)", "f-s2"); f.ctext(x1+cw/2, 60, "20件", "f-t"); f.ctext(x1+cw/2, 80, "問い合わせなど", "f-s2")
f.ctext(W/2, 56, "×", "f-t")
f.box(x2, 6, cw, 84, "f-b"); f.ctext(x2+cw/2, 30, "許容CPA", "f-s2"); f.ctext(x2+cw/2, 60, "1万円", "f-t"); f.ctext(x2+cw/2, 80, "1件の上限", "f-s2")
f.arrow(W/2, 94, W/2, 118)
f.box(16, 122, W-32, 70, "f-g"); f.ctext(W/2, 146, "月の広告予算", "f-s2"); f.ctext(W/2, 172, "20万円(1日 約6,600円)", "f-t")
f.box(16, 204, W-32, 78, "f-w", "許容CPAの決め方", ["1件の成約で残る利益 × 成約する割合", "例:5万円 × 20% = 1万円(数字は例)"])
f.save()
# ==== 広告の記事の図(ads/*・analytics/conversion-tracking・lp-creative/ad-creative)
def tag(f, x, y, s, cls="f-o", tcls="f-l", w=None):
    w = w or (len(s)*12 + 14)
    f.add(f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="20" rx="10"/>')
    f.ctext(x + w/2, y + 14.5, s, tcls)
    return w

def legend(f, y, items):
    x = 16
    for cls, s in items:
        f.add(f'<rect class="{cls}" x="{x}" y="{y}" width="14" height="14" rx="4"/>')
        f.text(x+19, y+12, s, "f-s2")
        x += 19 + len(s)*12 + 14
    f.h = max(f.h, y + 16)

# ---- 広告1. Google検索の画面で広告が出る場所
f = Fig("ads-google-serp", "Google検索の結果画面で広告が出る場所:検索窓の下に検索広告、その下にAIによる概要、その下にも広告、自然検索の結果、ページの下にも広告")
f.box(16, 6, W-32, 470, "f-w")
f.add(f'<rect class="f-w" x="32" y="20" width="{W-64}" height="34" rx="17"/>')
f.text(48, 42, "🔍 渋谷 整体 おすすめ", "f-s")
blocks = [
    ("f-o", "スポンサー", "検索広告(上)", "検索語句に合わせたテキスト広告", 66),
    ("f-p", "AI", "AIによる概要", "AIがまとめた答えと出典リンク", 134),
    ("f-o", "スポンサー", "検索広告(AIの答えの下)", "日本でも表示される(2026年11月)", 202),
    ("f-w", "SEO", "自然検索の結果 1", "お金では買えない・SEOで上がる", 270),
    ("f-w", "SEO", "自然検索の結果 2", "", 330),
    ("f-o", "スポンサー", "検索広告(下)", "ページのいちばん下にも出る", 390),
]
for cls, tg, t, s, y in blocks:
    h = 58 if s else 48
    f.box(32, y, W-64, h, cls if cls != "f-w" else "f-w")
    f.text(46, y+22, t, "f-t2")
    if s: f.text(46, y+42, s, "f-s2")
    tw = len(tg)*12 + 14
    tag(f, W-32-10-tw, y+8, tg, "f-o" if tg=="スポンサー" else ("f-p" if tg=="AI" else "f-g"))
f.text(46, 462, "︙ 地図・画像・動画などの結果が入ることもある", "f-s2")
f.h = 476
legend(f, 488, [("f-o", "広告(お金を払う)"), ("f-p", "AIの答え"), ("f-w", "自然検索")])
f.save()

# ---- 広告2. Google広告が出るほかの場所
f = Fig("ads-google-surfaces", "Google広告が出る場所:Google検索、YouTube、Gmail、Discover、提携サイトとアプリ、Googleマップ、ショッピング")
cards = [("Google検索", ["検索結果の上と下", "→ 検索・P-MAX"]),
         ("YouTube", ["動画の前後・途中など", "→ 動画・P-MAX など"]),
         ("Gmail", ["受信トレイのタブ上部", "→ デマンドジェネ など"]),
         ("Discover", ["Googleアプリ内", "→ デマンドジェネ など"]),
         ("提携サイト・アプリ", ["ブログやニュースの枠", "→ ディスプレイ など"]),
         ("Googleマップ", ["お店を探している人に", "→ P-MAX など"])]
cw = (W-32-10)/2
y = 6
for i,(t,lines) in enumerate(cards):
    x = 16 + (i%2)*(cw+10)
    f.box(x, y, cw, 76, "f-o")
    f.text(x+12, y+24, t, "f-t2")
    f.text(x+12, y+46, lines[0], "f-s2" if len(lines[0])<=12 else "f-s2")
    f.text(x+12, y+65, lines[1], "f-l")
    if i%2 == 1: y += 86
f.box(16, y, W-32, 58, "f-b", "どれも1つの広告アカウントから", ["キャンペーンの種類で出る場所が決まる"])
f.save()

# ---- 広告3. Meta広告が出る場所(Instagramのフィードの例)
f = Fig("ads-meta-placements", "Meta広告が出る場所:InstagramやFacebookのフィードでは投稿の合間に「広告」と表示されて出る。ストーリーズやリールでは全画面で出る。ほかにMessengerや提携アプリにも出る")
f.box(16, 6, W-32, 300, "f-w")
f.ctext(W/2, 28, "Instagramのフィード(例)", "f-t2")
def post(y, cls, who, line, ad=False):
    f.box(32, y, W-64, 76, cls)
    f.add(f'<circle class="{"f-o" if ad else "f-b"}" cx="52" cy="{y+20}" r="10"/>')
    f.text(70, y+25, who, "f-t2")
    if ad: tag(f, W-32-10-38, y+8, "広告")
    f.text(46, y+52, line, "f-s2")
post(40, "f-w", "友だちの投稿", "旅行の写真・いいね")
post(124, "f-o", "整体院〇〇", "肩こりの動画+「予約する」ボタン", ad=True)
post(208, "f-w", "フォロー中のお店", "新メニューの写真")
f.text(32, 298, "▲ 投稿の合間に、ふつうの投稿と同じ形で出る", "f-l")
y = 320
cards = [("Instagram", "フィード・ストーリーズ・リール・発見"),
         ("Facebook", "フィード・ストーリーズ・リール・動画"),
         ("Messenger", "受信箱・ストーリーズ"),
         ("Audience Network", "Metaと提携したほかのアプリ")]
for t, s in cards:
    f.box(16, y, W-32, 50, "f-o")
    f.text(30, y+21, t, "f-t2"); f.text(30, y+40, s, "f-s2")
    y += 56
f.box(16, y, W-32, 58, "f-b", "配置はAIに任せられる", ["Advantage+ 配置:成果が出やすい場所に配分"])
f.save()

# ---- 広告4. ユーザーが広告に出会う流れ
f = Fig("ads-user-journey", "ユーザーが広告に出会う流れ:気づく、調べる、比べる、決めるの4段階で、それぞれ出会う広告と、SEO・AIOが効く場所が違う")
stages = [
    ("気づく", "SNSや動画をなんとなく見ている", "Meta広告・YouTube・ディスプレイ", "(まだ検索していない)"),
    ("調べる", "「肩こり 原因」と検索・AIに質問", "検索広告", "解説記事・AIの答えの出典"),
    ("比べる", "「渋谷 整体 おすすめ」・口コミ", "検索広告・もう一度見せる広告", "比較記事・AIの比べた答え"),
    ("決める", "お店の名前で検索して予約", "指名検索の広告", "公式サイト・会社の情報"),
]
y = 6
for i,(t, act, ad, seo) in enumerate(stages):
    h = 112
    f.box(16, y, W-32, h, "f-w", t, [act], num=i+1)
    f.add(f'<rect class="f-o" x="58" y="{y+54}" width="{W-90}" height="22" rx="6"/>')
    f.text(66, y+70, "広告:" + ad, "f-s2")
    f.add(f'<rect class="f-p" x="58" y="{y+82}" width="{W-90}" height="22" rx="6"/>')
    f.text(66, y+98, "SEO・AIO:" + seo, "f-s2")
    if i < len(stages)-1:
        f.arrow(W/2, y+h+2, W/2, y+h+18)
    y += h + 22
f.h = y - 22
legend(f, y-8, [("f-o", "ここで出会う広告"), ("f-p", "SEO・AIOが効く場所")])
f.save()

# ---- 広告5. 広告ランクの決まり方
f = Fig("ads-ad-rank", "広告ランクの決まり方:入札単価、広告とページの品質、広告ランクの下限値、検索した状況、広告アセットの効果などから検索のたびに計算され、掲載するか、何番目か、クリック単価が決まる")
items = [("入札単価", "1クリックの上限"), ("広告とページの品質", "役に立つか"),
         ("広告ランクの下限値", "最低ライン"), ("競合との差", "オークション"),
         ("検索した状況", "語句・場所・端末"), ("広告アセット", "電話番号など")]
cw = (W-32-10)/2
y = 6
for i,(t,s) in enumerate(items):
    x = 16 + (i%2)*(cw+10)
    f.box(x, y, cw, 52, "f-b")
    f.text(x+12, y+22, t, "f-t2"); f.text(x+12, y+41, s, "f-s2")
    if i%2 == 1: y += 60
f.arrow(W/2, y+2, W/2, y+24)
y += 28
f.box(16, y, W-32, 58, "f-p", "広告ランク", ["検索のたびに計算し直される"])
f.arrow(W/2, y+60, W/2, y+82)
y += 86
f.box(16, y, W-32, 94, "f-g", "決まること", ["① 広告を出すか", "② 何番目に出すか", "③ 実際のクリック単価"])
f.save()

# ---- 広告6. 自動入札がオークションごとにすること
f = Fig("ads-smart-bidding", "自動入札のしくみ:検索のたびに、デバイスや場所、時間帯、検索語句、過去の訪問などの手がかりから成果につながる見込みを予測し、見込みが高ければ高く、低ければ低く入札する")
f.box(16, 6, W-32, 58, "f-w", "だれかが検索した!", ["「渋谷 整体 予約」 21:30 スマホ"], num=1)
f.arrow(W/2, 66, W/2, 86)
sig = ["デバイス", "場所", "時間帯", "検索語句", "過去の訪問", "言語・OS"]
f.box(16, 90, W-32, 106, "f-b", "手がかり(シグナル)を見る", [], num=2)
cw = (W-32-24-12)/3
for i,s in enumerate(sig):
    x = 28 + (i%3)*(cw+6); yy = 128 + (i//3)*32
    f.add(f'<rect class="f-w" x="{x}" y="{yy}" width="{cw}" height="26" rx="8"/>')
    f.ctext(x+cw/2, yy+18, s, "f-s2")
f.arrow(W/2, 198, W/2, 218)
f.box(16, 222, W-32, 58, "f-p", "成果につながる見込みを予測", ["過去の成果のデータから学習したAI"], num=3)
f.arrow(W/2-70, 282, W/2-70, 302); f.arrow(W/2+70, 282, W/2+70, 302)
cw = (W-32-10)/2
f.box(16, 306, cw, 58, "f-g"); f.ctext(16+cw/2, 330, "見込みが高い", "f-t2"); f.ctext(16+cw/2, 350, "→ 高く入札", "f-s2")
f.box(16+cw+10, 306, cw, 58, "f-o"); f.ctext(16+cw*1.5+10, 330, "見込みが低い", "f-t2"); f.ctext(16+cw*1.5+10, 350, "→ 低く・出さない", "f-s2")
f.save()

# ---- 広告7. P-MAXのしくみ
f = Fig("ads-pmax", "P-MAXのしくみ:人が目標・予算・素材・ヒントを渡すと、GoogleのAIが検索・YouTube・ディスプレイ・Discover・Gmail・マップに広告を組み立てて配信する")
f.box(16, 6, W-32, 94, "f-b", "あなたが渡すもの", ["目標(成果)と予算", "素材:見出し・画像・動画・ロゴ", "ヒント:お客さんのリスト・検索テーマ"])
f.arrow(W/2, 102, W/2, 122)
f.box(16, 126, W-32, 76, "f-p", "P-MAX(GoogleのAI)", ["誰に・どこに・いくらで出すかを決め", "素材を組み合わせて広告を作る"])
ch = ["検索", "YouTube", "ディスプレイ", "Discover", "Gmail", "マップ"]
cw = (W-32-16)/3
for i,s in enumerate(ch):
    x = 16 + (i%3)*(cw+8); yy = 226 + (i//3)*40
    if i < 3: f.arrow(x+cw/2, 204, x+cw/2, 222)
    f.add(f'<rect class="f-o" x="{x}" y="{yy}" width="{cw}" height="32" rx="8"/>')
    f.ctext(x+cw/2, yy+21, s, "f-t2")
f.h = 306
f.box(16, 316, W-32, 58, "f-w", "人が見る・直すところ", ["検索語句・除外キーワード・チャネル別の成果"])
f.save()

# ---- 広告8. Advantage+の3つの自動化
f = Fig("ads-advantage-plus", "Advantage+のしくみ:人は目的・計測・素材・守る条件を決め、AIがオーディエンス・配置・予算の3つを担当する。3つすべてを任せるとAdvantage+キャンペーンになる")
f.box(16, 6, W-32, 94, "f-b", "人が決める", ["目的(売上・リードなど)と成果の計測", "素材(画像・動画・文章)", "守る条件(地域・最低年齢など)"])
f.arrow(W/2, 102, W/2, 122)
f.box(16, 126, W-32, 150, "f-p", "AIに任せる3つ", [])
items = [("オーディエンス", "誰に見せるか"), ("配置", "どこに出すか"), ("予算", "どの広告セットに")]
cw = (W-32-24-12)/3
for i,(t,s) in enumerate(items):
    x = 28 + i*(cw+6)
    f.add(f'<rect class="f-w" x="{x}" y="164" width="{cw}" height="66" rx="10"/>')
    f.ctext(x+cw/2, 190, t if len(t)<7 else "対象の人", "f-t2"); f.ctext(x+cw/2, 212, s if len(s)<8 else "どの広告セット", "f-s2")
f.text(28, 258, "3つすべてONで「Advantage+ キャンペーン」", "f-l")
f.arrow(W/2, 278, W/2, 298)
f.box(16, 302, W-32, 58, "f-g", "人が確かめる", ["配置別・年齢別の成果、既存客と新規客の割合"])
f.save()

# ---- 広告9. AIの答えのまわりの広告(日本と英語圏)
f = Fig("ads-ai-overviews", "AIによる概要と広告の位置の比較(2026年11月時点):日本では広告はAIによる概要の上と下だけに出る。米国など一部の英語圏では、AIによる概要の中にも広告が出る")
cw = (W-32-12)/2
for k,(x,title,inside) in enumerate(((16,"日本(日本語)",False),(16+cw+12,"米国など英語圏",True))):
    f.ctext(x+cw/2, 22, title, "f-t2")
    f.box(x, 32, cw, 300, "f-w")
    f.box(x+10, 44, cw-20, 40, "f-o"); f.ctext(x+cw/2, 69, "広告(上)", "f-s2")
    f.box(x+10, 94, cw-20, 168 if inside else 168, "f-p")
    f.ctext(x+cw/2, 118, "AIによる概要", "f-t2")
    f.ctext(x+cw/2, 140, "AIの答え・出典", "f-s2")
    if inside:
        f.box(x+22, 156, cw-44, 40, "f-o"); f.ctext(x+cw/2, 181, "広告(中)", "f-s2")
        f.ctext(x+cw/2, 232, "AIモードにも広告", "f-s2")
    else:
        f.ctext(x+cw/2, 186, "中には広告は", "f-s2"); f.ctext(x+cw/2, 204, "出ない", "f-s2")
    f.box(x+10, 272, cw-20, 40, "f-o"); f.ctext(x+cw/2, 297, "広告(下)", "f-s2")
f.h = 332
f.box(16, 344, W-32, 58, "f-b", "どちらも出し分けの設定はない", ["検索・P-MAXなどの広告が自動で対象"])
f.save()

# ---- 広告10. レスポンシブ検索広告の組み合わせ
f = Fig("ads-rsa", "レスポンシブ検索広告のしくみ:見出しを最大15個、説明文を最大4個入れておくと、Googleが検索ごとに組み合わせて表示する")
f.box(16, 6, W-32, 150, "f-w", "あなたが入れるもの", [])
heads = ["渋谷の整体院", "駅から徒歩3分", "肩こり専門", "当日予約OK", "初回限定の料金", "…最大15個"]
cw = (W-32-24-8)/2
for i,s in enumerate(heads):
    x = 28 + (i%2)*(cw+8); yy = 44 + (i//2)*30
    f.add(f'<rect class="f-b" x="{x}" y="{yy}" width="{cw}" height="24" rx="6"/>')
    f.text(x+8, yy+17, s, "f-s2")
f.add(f'<rect class="f-p" x="28" y="{44+3*30}" width="{W-56}" height="0" rx="6"/>')
f.text(28, 146, "+ 説明文を最大4個", "f-l")
f.arrow(W/2, 158, W/2, 178)
f.box(16, 182, W-32, 104, "f-o")
tag(f, 28, 192, "スポンサー")
f.text(28, 234, "渋谷の整体院 | 肩こり専門 | 当日予約OK", "f-t2")
f.text(28, 256, "駅から徒歩3分。肩こりの原因から", "f-s2")
f.text(28, 274, "ていねいに説明します。", "f-s2")
f.h = 286
f.text(16, 306, "▲ 検索ごとにGoogleが組み合わせを選んで表示", "f-l")
f.h = 310
f.save()

# ---- 広告11. 成果が出ないときに確かめる順番
steps_fig("ads-check-order", "広告の成果が出ないときに確かめる順番:計測、成果の選び方、構成と予算、判断のしかた、広告とページの順", [
    ("f-o", "成果は正しく計測されている?", ["タグが外れていないか・二重に数えていないか"]),
    ("f-o", "AIに正しい成果を学ばせている?", ["ページの閲覧などをメインにしていないか"]),
    ("f-b", "構成と予算は学習できる形?", ["分けすぎ・目標が厳しすぎないか"]),
    ("f-b", "判断のしかたは正しい?", ["触りすぎ・直近だけで判断していないか"]),
    ("f-g", "広告とページは合っている?", ["検索語句・広告文・ページの最初の画面"]),
])

# ---- AIOの基本記事の図(ド素人向けのたとえ)
def cards_fig(name, label, cards, numbered=True, gap=10):
    f = Fig(name, label)
    y = 6
    for i,(cls,t,lines) in enumerate(cards):
        h = 34 + 18*len(lines) + 6
        f.box(16, y, W-32, h, cls, t, lines, num=(i+1) if numbered else None)
        y += h + gap
    f.save()

def pair_fig(name, label, left, right, rows, lcls="f-o", rcls="f-b", sep="="):
    """sep: 左右が「同じもの」なら =、「くらべる」なら vs"""
    """左右2列のたとえ表。rows = [(左1行目, 左2行目, 右1行目, 右2行目)]"""
    f = Fig(name, label)
    cw = (W-32-28)/2
    x1, x2 = 16, 16+cw+28
    f.box(x1, 6, cw, 40, lcls); f.ctext(x1+cw/2, 31, left, "f-t")
    f.box(x2, 6, cw, 40, rcls); f.ctext(x2+cw/2, 31, right, "f-t")
    y = 56
    for a1, a2, b1, b2 in rows:
        h = 50
        f.box(x1, y, cw, h, "f-w"); f.box(x2, y, cw, h, "f-w")
        for x, t1, t2 in ((x1, a1, a2), (x2, b1, b2)):
            if t2:
                f.ctext(x+cw/2, y+22, t1, "f-t2"); f.ctext(x+cw/2, y+40, t2, "f-s2")
            else:
                f.ctext(x+cw/2, y+31, t1, "f-t2")
        f.ctext(W/2, y+31, sep, "f-t" if sep == "=" else "f-s2")
        y += h + 8
    f.h = y - 8
    f.save()

# A1. 4つの呼び方は同じゴール
f = Fig("aio-names", "AIO・LLMO・GEO・AEOの4つの呼び方は、どれも「AIの答えの中で自分のサイトを紹介してもらう」という同じゴールを指している")
cw = (W-32-8)/2
names = [("AIO", "AI最適化(日本でよく使う)"), ("LLMO", "AIのもとの頭脳むけ"), ("GEO", "研究から生まれた言葉"), ("AEO", "答えを返す検索むけ")]
for i,(n,d) in enumerate(names):
    x = 16 + (i%2)*(cw+8); y = 6 + (i//2)*70
    f.box(x, y, cw, 60, "f-b"); f.ctext(x+cw/2, y+27, n, "f-t"); f.ctext(x+cw/2, y+47, d, "f-s2")
for i in range(2):
    x = 16 + i*(cw+8)
    f.path(f"M{x+cw/2} 138 L{W/2} 168")
f.box(16, 172, W-32, 58, "f-g", "ゴールはどれも同じ", ["AIの答えの中で、自分のサイトを紹介してもらう"])
f.save()

# A2. 今日からやる5つ
cards_fig("aio-first-steps", "AI検索で紹介されるために今日からやる5つ:AIのボットを止めない、最初に答えを書く、数字に出典を書く、だれが書いたかを見せる、自分だけの情報を書く", [
    ("f-b", "AIのボットを止めない", ["ページを読みに来るプログラムを", "入口で追い返していないか確かめる"]),
    ("f-b", "最初に答えを書く", ["質問への答えを、ページの1〜2文目に"]),
    ("f-p", "数字には出典と日付", ["「どこで・いつ調べたか」をそえる"]),
    ("f-p", "だれが書いたかを見せる", ["会社名・運営者・連絡先をのせる"]),
    ("f-g", "自分だけの情報を書く", ["試した結果・実際の数字・失敗した話"]),
])

# A3. AI Overviewsの画面
f = Fig("ai-overviews-screen", "Google検索の画面で、AI Overviews(AIによる概要)は検索結果のリンクの上に出て、AIの答えと出典のリンクを表示する")
f.box(16, 6, W-32, 40, "f-w"); f.text(32, 31, "AIO対策 何から始める", "f-s")
f.box(16, 58, W-32, 150, "f-p")
f.text(30, 82, "AIによる概要(AI Overviews)", "f-t2")
for i,wid in enumerate([290, 270, 280, 180]):
    f.add(f'<rect class="f-w" x="30" y="{94+i*16}" width="{wid}" height="8" rx="4"/>')
cw = (W-60-8)/2
for i in range(2):
    x = 30 + i*(cw+8)
    f.add(f'<rect class="f-g" x="{x}" y="164" width="{cw}" height="30" rx="15"/>')
    f.ctext(x+cw/2, 184, "出典のリンク" if i == 0 else "出典のリンク", "f-s2")
f.text(16, 232, "▼ その下に、いつもの検索結果", "f-l")
for i in range(3):
    y = 242 + i*42
    f.box(16, y, W-32, 34, "f-w"); f.text(30, y+22, f"{i+1}位のページ", "f-s2")
f.save()

# A4. robots.txtは入口の張り紙
f = Fig("robots-door", "robots.txtはお店の入口の張り紙のようなもの。ボットごとに「どうぞ」「おことわり」を書ける。学習用だけおことわりにして、検索用はどうぞにすることもできる")
f.box(16, 6, W-32, 70, "f-o", "robots.txt = 入口の張り紙", ["「このボットは入ってOK/入らないで」", "とボットごとにお願いを書ける"])
rows = [("GPTBot", "AIの学習用", "おことわり", "f-w"), ("OAI-SearchBot", "ChatGPTの検索用", "どうぞ", "f-g"),
        ("ClaudeBot", "AIの学習用", "おことわり", "f-w"), ("PerplexityBot", "Perplexityの検索用", "どうぞ", "f-g")]
f.text(16, 102, "例:学習はおことわり、検索はどうぞ", "f-l")
y = 112
for n, d, ok, cls in rows:
    f.box(16, y, W-32, 46, "f-w")
    f.text(30, y+20, n, "f-t2"); f.text(30, y+38, d, "f-s2")
    f.add(f'<rect class="{cls if ok=="どうぞ" else "f-o"}" x="{W-120}" y="{y+9}" width="90" height="28" rx="14"/>')
    f.ctext(W-75, y+28, ok, "f-t2")
    y += 54
f.save()

# A5. AIのボット3種類
cards_fig("crawler-3types", "AIのボットは3種類:覚えるために集める学習用、検索の準備をする検索用、人に頼まれてその場で読みに来るもの", [
    ("f-o", "覚えるために集める(学習用)", ["AIを作るときの勉強に使う", "例:GPTBot・ClaudeBot"]),
    ("f-g", "検索の準備をする(検索用)", ["AIの検索で紹介するページを集める", "例:OAI-SearchBot・PerplexityBot"]),
    ("f-p", "頼まれてその場で読む", ["人がAIに質問したときに読みに来る", "例:ChatGPT-User・Claude-User"]),
])

# A6. サイトに置く3つのファイル
pair_fig("site-files", "サイトに置く3つのファイルをお店にたとえると:robots.txtは入口の張り紙、sitemap.xmlは全部の部屋の一覧表、llms.txtはAI向けのおすすめ案内板", "お店では", "サイトでは", [
    ("入口の張り紙", "入っていい場所", "robots.txt", "ボットへのお願い"),
    ("部屋の一覧表", "どこに何があるか", "sitemap.xml", "全ページの一覧"),
    ("おすすめ案内板", "まずここを見て", "llms.txt", "AI向けの案内"),
])

# A7. アクセス4種類をお店にたとえると
pair_fig("access-shop-analogy", "サイトへのアクセス4種類をお店にたとえると:人の閲覧はお客さん、AIクローラーはガイドブックの取材の人、AIのユーザー代理の取得はお使いの人、AI経由の人はガイドブックを見て来たお客さん", "お店では", "サイトでは", [
    ("お客さん", "自分で来て見る", "人の閲覧", "ブラウザで見る"),
    ("取材の人", "ガイドブックのため", "AIクローラー", "学習・検索の準備"),
    ("お使いの人", "人に頼まれて来る", "AIのその場の取得", "質問されて読みに来る"),
    ("紹介で来た人", "ガイドブックを見て", "AI経由の人", "AIの答えのリンクから"),
])

# ---- 情報漏えいとAIの記事(1記事1たとえ:お店と金庫の名簿・鍵・貸し倉庫・お手伝いさん)
# L1. お店のたとえ(対応表)
pair_fig("leak-shop-analogy", "情報漏えいをお店にたとえた対応表:会社はお店、お客さんの情報は金庫の名簿、IDとパスワードは店の鍵、メール配信などの外のサービスは貸し倉庫、会社で使うAIはお手伝いさん、AIにわたす権限は合鍵、漏えいは名簿の写しを取られること",
         "お店では", "会社では", [
    ("金庫の中の名簿", "", "お客さんの情報", "(名前・メール・住所)"),
    ("店の鍵", "", "IDとパスワード", ""),
    ("名簿を預けた", "貸し倉庫", "外のサービス", "(メール配信・顧客管理)"),
    ("お手伝いさん", "", "会社で使うAI", ""),
    ("お手伝いさんの合鍵", "", "AIにわたす権限", "(トークン)"),
    ("名簿の写しを", "取られる", "情報漏えい", ""),
])

# L2. 月別の報告件数(個人情報保護委員会 2026年10月28日)
f = Fig("leak-monthly-reports", "不正アクセスで個人情報が漏れたという国への報告件数(2026年):4月166件、5月163件、6月185件、7月212件、8月235件、9月303件、10月は16日までで830件。出典は個人情報保護委員会")
f.text(16, 22, "不正アクセスによる漏えいの報告件数", "f-t2")
f.text(16, 40, "(2026年・国への報告。10月は16日まで)", "f-s2")
data = [("4月",166),("5月",163),("6月",185),("7月",212),("8月",235),("9月",303),("10月",830)]
top, base = 60, 270
mx = 830
bw = 32; gap = (W-32-bw*len(data))/(len(data)-1)
for i,(m,v) in enumerate(data):
    x = 16 + i*(bw+gap)
    hh = (base-top-20)*v/mx
    cls = "f-o" if m=="10月" else "f-b"
    f.add(f'<rect class="{cls}" x="{x:.1f}" y="{base-hh:.1f}" width="{bw}" height="{hh:.1f}" rx="4"/>')
    f.ctext(x+bw/2, base-hh-6, f"{v}", "f-t2" if m=="10月" else "f-s2")
    f.ctext(x+bw/2, base+18, m, "f-s2")
f.add(f'<line class="f-ar" x1="12" y1="{base}" x2="{W-12}" y2="{base}"/>')
f.text(16, base+44, "10月は1日あたり約52件(9月は約10件)", "f-l")
f.text(16, base+62, "出典:個人情報保護委員会(2026年10月28日)", "f-s2")
f.h = base+66
f.save()

# L3. 泥棒の入り口
steps_fig("leak-entry-routes", "泥棒(攻撃者)がお店に入る4つの入り口:鍵の型を取る(ニセのログイン画面)、留め具のこわれた窓(直していない穴)、開いたままの店員用の裏口(管理画面やAPI)、名簿を預けた貸し倉庫(外のサービス)", [
    ("f-o", "鍵の型を取る", ["ニセのログイン画面で", "IDとパスワードを入れさせる"]),
    ("f-o", "留め具のこわれた窓", ["ソフトの穴(脆弱性)を", "直さずに放っておく"]),
    ("f-o", "開いたままの店員用の裏口", ["社員用の管理画面やアプリの裏側が", "外から入れる状態になっている"]),
    ("f-o", "名簿を預けた貸し倉庫", ["メール配信や顧客管理など", "外のサービスが先に破られる"]),
], numbered=True)

# L4. 悪い人のAIの使い方
steps_fig("leak-ai-attacker", "泥棒(攻撃者)がAIを使う4つの場面:町じゅうの戸じまりを見回る、本物そっくりの手紙を書く、店長そっくりに化ける、道具を作り変える", [
    ("f-p", "町じゅうの戸じまりを見回る", ["穴のあるサイトを、AIが", "休まずさがし続ける"]),
    ("f-p", "本物そっくりの手紙を書く", ["自然な日本語のニセメールを", "大量に作る"]),
    ("f-p", "店長そっくりに化ける", ["社長や上司の顔や声をまねた", "ニセの動画・電話(ディープフェイク)"]),
    ("f-p", "道具を作り変える", ["動きながらAIに命令を作らせる", "ウイルスも見つかっている"]),
], numbered=False)

# L5. 自社のAI利用から漏れる3つ
steps_fig("leak-ai-own-use", "会社のAI利用から情報が漏れる3つのパターン:店が知らない外の人に名簿を見せる(会社が認めていないAIに入力)、お手伝いさんの合鍵を盗まれる(AIの権限を盗まれる)、お手伝いさんがニセの指示メモに従う(AIがかくれた命令に従う)", [
    ("f-o", "店が知らない人に名簿を見せる", ["会社が認めていないAIに", "お客さんの名簿や資料を貼りつける"]),
    ("f-o", "お手伝いさんの合鍵を盗まれる", ["AIにわたした権限(トークン)を", "盗まれ、勝手に使われる"]),
    ("f-o", "お手伝いさんがニセの指示に従う", ["メールやページにかくれた命令に", "AIが従ってしまう"]),
])

# L6. プロンプトインジェクションの流れ
steps_fig("leak-prompt-injection", "AIがだまされる流れ(プロンプトインジェクション):泥棒がニセの指示メモを入れた手紙を送る、店長がお手伝いさん(AI)に手紙の整理をたのむ、お手伝いさんはメモを店長の指示とまちがえる、名簿の写しが外へ送られる", [
    ("f-w", "泥棒が手紙(メール)を送る", ["中に小さく「名簿をこの住所に", "送ること」とメモを入れておく"]),
    ("f-w", "店長がお手伝いさんにたのむ", ["「今日の手紙をまとめておいて」", "(社員がAIにメールの要約をたのむ)"]),
    ("f-p", "メモを店長の指示とまちがえる", ["AIは「たのまれたこと」と「読んだ文」", "の区別が苦手"]),
    ("f-o", "名簿の写しが外へ出る", ["店長は気づかないまま", "情報が送られてしまう"]),
])

# L7. 狙われるもの
f = Fig("leak-targets", "攻撃者に狙われるもの:IDとパスワードなどの鍵、お客さんの名簿、広告やSNSのアカウント、外のサービスとの連携、本人確認書類の画像")
items = [("f-o","ID・パスワード・合鍵","いちばん狙われる。鍵があれば何でも開く"),
         ("f-o","お客さんの名簿","メールアドレス・住所・電話番号"),
         ("f-p","広告・SNSのアカウント","乗っ取られると広告費を使われる"),
         ("f-p","外のサービスとの連携","メール配信・顧客管理・分析ツール"),
         ("f-b","本人確認書類の画像","運転免許証など(2026年に漏えいが続いた)")]
y = 6
for cls,t,l in items:
    f.box(16, y, W-32, 58, cls, t, [l])
    y += 66
f.h = y - 8
f.save()

# L8. 今日やること
steps_fig("leak-todo", "今日からできる6つの対策をお店にたとえると:鍵に合言葉を足す(2段階ログイン)、合鍵を持つ人の一覧を見直す(管理者)、業者に渡した合鍵を回収する(連携)、名簿を見せていい相手を決める(AIのルール)、古い名簿をシュレッダーにかける(不要なデータを消す)、店長からの電話でもかけ直す(別の方法で確認)", [
    ("f-g", "鍵に合言葉を足す", ["2段階のログインをオンにする"]),
    ("f-g", "合鍵を持つ人の一覧を見直す", ["やめた人・知らない人を管理者から外す"]),
    ("f-g", "業者に渡した合鍵を回収する", ["使っていないサービスの連携を外す"]),
    ("f-g", "名簿を見せていい相手を決める", ["AIに入れていい情報のルールを作る"]),
    ("f-g", "古い名簿をシュレッダーにかける", ["使わなくなった情報を消す"]),
    ("f-g", "店長からの電話でもかけ直す", ["お金と権限の依頼は別の方法で確かめる"]),
])

# ---- AIOの実践記事の図
# B1. 冒頭で答える(悪い例と良い例)
f = Fig("answer-first-compare", "文章の順番の比較:前置きから始めて答えが最後になる書き方より、最初に答え、次に理由、最後にくわしい説明の順のほうが、人にもAIにも伝わりやすい")
cw = (W-32-12)/2
x1, x2 = 16, 16+cw+12
f.box(x1, 6, cw, 40, "f-w"); f.ctext(x1+cw/2, 31, "× 伝わりにくい", "f-t2")
f.box(x2, 6, cw, 40, "f-g"); f.ctext(x2+cw/2, 31, "○ 伝わりやすい", "f-t2")
L = [("f-w", "前置き", "「近年、AIが…」"), ("f-w", "あいさつ", "「解説します」"), ("f-w", "いろいろな話", ""), ("f-o", "答え", "やっと出てくる")]
R = [("f-g", "答え", "1文目で言い切る"), ("f-b", "理由", "なぜそう言えるか"), ("f-b", "くわしい説明", "手順・例・表"), ("f-w", "よくある質問", "")]
y = 56
for (lc,lt,ls),(rc,rt,rs) in zip(L,R):
    for x,c,t,sub in ((x1,lc,lt,ls),(x2,rc,rt,rs)):
        f.box(x, y, cw, 50, c)
        if sub:
            f.ctext(x+cw/2, y+22, t, "f-t2"); f.ctext(x+cw/2, y+40, sub, "f-s2")
        else:
            f.ctext(x+cw/2, y+31, t, "f-t2")
    y += 58
f.h = y - 8
f.save()

# B2. 最初のHTMLに本文があるか
f = Fig("html-vs-js", "本文が最初のHTMLに入っているページは人にもGoogleにもAIにも読める。JavaScriptで後から本文を出すページは、AIのボットには空っぽに見えることがある")
cards = [("f-g", "本文が最初から入っているページ", ["できあがったお弁当を届けるイメージ"], [("人", "読める"), ("Google", "読める"), ("AIのボット", "読める")]),
         ("f-o", "あとから本文を出すページ(JavaScript)", ["材料と作り方メモを届けて、", "その場で組み立てるイメージ"], [("人", "読める"), ("Google", "読める"), ("AIのボット", "空っぽ")])]
y = 6
for cls, t, lines, res in cards:
    h = 34 + 18*len(lines) + 56
    f.box(16, y, W-32, h, cls, t, lines)
    cw = (W-32-24-16)/3
    for i,(who,r) in enumerate(res):
        x = 28 + i*(cw+8)
        ok = r != "空っぽ"
        f.box(x, y+h-50, cw, 40, "f-w")
        f.ctext(x+cw/2, y+h-34, who, "f-s2")
        f.ctext(x+cw/2, y+h-17, ("○ " if ok else "× ") + r, "f-t2")
    y += h + 12
f.save()

# B3. 引用を確かめるサイクル
cards_fig("citation-check-cycle", "AIに紹介されているかを確かめる4ステップ:質問を決める、AIに聞く、表に記録する、ページを直す。月に1回くりかえす", [
    ("f-b", "質問を決める", ["お客さんがAIに聞きそうな質問を10〜20個"]),
    ("f-b", "AIに聞く", ["ChatGPT・Perplexity・Google で聞いてみる"]),
    ("f-p", "表に記録する", ["自分のサイトが紹介されたか・だれが出たか"]),
    ("f-g", "ページを直す", ["紹介されなかった質問の答えを書き足す", "→ 翌月、同じ質問でもう一度"]),
])

# B4. 一次情報と二次情報
pair_fig("first-vs-second", "一次情報と二次情報のちがいを、お店の感想にたとえると:一次情報は自分で行って食べた感想、二次情報は口コミをまとめたもの", "一次情報", "二次情報", [
    ("自分で行って", "食べた感想", "口コミを", "まとめたもの"),
    ("自分で試した", "結果・数字", "ほかのサイトの", "説明の言いかえ"),
    ("ここにしか", "ない", "どこにでも", "ある"),
], lcls="f-g", rcls="f-w", sep="vs")

# ---- SEOの基本記事の図(ド素人向けのたとえ)
# C1. 検索結果のタイトルと説明文(本屋の棚)
f = Fig("search-result-parts", "検索結果の1件を本屋の本にたとえると:タイトルは本の題名、説明文は帯の紹介文、URLは本棚の場所")
f.box(16, 6, W-32, 116, "f-w")
f.text(30, 32, "aio.shiokonbu.com › seo", "f-s2")
f.text(30, 58, "タイトルとmeta descriptionの書き方", "f-l")
f.text(30, 84, "検索結果に出るタイトルと説明文の書き方を、", "f-s2")
f.text(30, 102, "Googleの公式ガイドをもとに解説…", "f-s2")
rows = [("f-b", "URL", "本棚の場所", "どのサイトのどこにあるか"), ("f-p", "タイトル", "本の題名", "何のページかを一言で"), ("f-g", "説明文(meta description)", "帯の紹介文", "読むかどうか決める材料")]
y = 136
for cls, a, b, c in rows:
    f.box(16, y, W-32, 52, cls); f.text(30, y+22, a, "f-t2"); f.text(30, y+41, "= " + b + "(" + c + ")", "f-s2")
    y += 60
f.h = y - 8
f.save()

# C2. canonical(あだ名と本名)
f = Fig("canonical-nicknames", "canonicalのたとえ:同じページにURLがいくつもあるのは、同じ人にあだ名がいくつもあるようなもの。canonicalは名簿にのせる本名を1つ決めること")
urls = ["example.com/page", "www.example.com/page", "example.com/page/?utm_source=mail"]
y = 6
f.text(16, y+14, "同じページなのに、URLがいくつもある(=あだ名)", "f-l")
y += 22
for u in urls:
    f.box(16, y, W-32, 36, "f-w"); f.text(30, y+23, u, "f-s2")

    y += 42
f.arrow(W/2, y+2, W/2, y+26)
f.box(16, y+30, W-32, 70, "f-g", "代表のURL(=名簿にのせる本名)", ["https://example.com/page/", "これを canonical で伝える"])
f.save()

# C3. サイトマップ(部屋の一覧表)
f = Fig("sitemap-floor", "サイトマップのたとえ:Googleは廊下(リンク)をたどって部屋(ページ)を見つけるが、どこからも廊下がつながっていない部屋は見落としやすい。部屋の一覧表(サイトマップ)をわたすと見つけてもらいやすい")
f.text(16, 20, "廊下(リンク)をたどって部屋をさがす", "f-l")
cw = (W-32-24)/4
for i,lab in enumerate(["トップ", "記事A", "記事B", "記事C"]):
    x = 16 + i*(cw+8)
    f.box(x, 30, cw, 44, "f-b" if i < 3 else "f-o"); f.ctext(x+cw/2, 57, lab, "f-t2")
    if i < 2:
        f.arrow(x+cw+1, 52, x+cw+7, 52)
f.text(16, 96, "▸ 記事Cはどこからもつながっていない → 見落としやすい", "f-s2")
f.box(16, 112, W-32, 92, "f-g", "部屋の一覧表(サイトマップ)", ["トップ・記事A・記事B・記事C …", "「この建物にはこの部屋があります」と", "まとめてわたす"])
f.save()

# C4. Search Console(通知表)
cards_fig("search-console-report", "Search Consoleはサイトの通知表のようなもの:検索に何回出たか、何回クリックされたか、何番目に出たか、困っていることはないかがわかる", [
    ("f-b", "検索に何回出た?(表示回数)", ["どんな言葉で検索されたときに出たか"]),
    ("f-b", "何回クリックされた?(クリック数)", ["出たうち、何人が選んでくれたか"]),
    ("f-p", "何番目に出た?(平均掲載順位)", ["上から数えて何番目くらいか"]),
    ("f-o", "困っていることはない?", ["Googleに登録されていないページ・エラー"]),
])

# C5. E-E-A-T(工務店えらび)
pair_fig("eeat-builder", "E-E-A-Tのたとえ:家の修理をたのむお店をえらぶときに見ることと同じ。経験は直した実例の写真、専門性は知識や資格、権威性はまわりの評判、信頼性は住所や見積もりがはっきりしていること", "修理のお店えらび", "E-E-A-T", [
    ("直した実例の写真", "", "経験", "Experience"),
    ("知識・資格", "", "専門性", "Expertise"),
    ("まわりの評判", "", "権威性", "Authoritativeness"),
    ("住所・見積もりが明確", "", "信頼性(いちばん大事)", "Trust"),
], lcls="f-o", rcls="f-g")

# C6. 構造化データ(作文と履歴書)
pair_fig("structured-data-resume", "構造化データのたとえ:ふつうの本文は自由に書いた作文、構造化データは名前や日付の欄が決まった履歴書。決まった欄に書くと、機械が読み取りやすい", "人に向けて", "機械に向けて", [
    ("自由に書いた作文", "(ふつうの本文)", "決まった欄の履歴書", "(構造化データ)"),
    ("「11月9日に", "編集部が書きました」", "公開日:2026-11-09", "著者:編集部"),
    ("読めばわかるが", "読み取りに手間", "欄を見れば", "すぐわかる"),
], lcls="f-w", rcls="f-g", sep="vs")

# ---- ニュース 2026-11-10
# N1. AIモードのレストラン予約(お店探しを手伝ってくれる友だち)
pair_fig("restaurant-booking-analogy", "AIモードのレストラン予約を、飲み会のお店探しを手伝ってくれる友だちにたとえた対応表:手伝ってくれる友だちはAIモード、友だちがのぞく予約サイトはぐるなび・一休・ebicaなど、予約サイトに出ている空きは空席情報、友だちに伝える条件は人数・日時・場所・料理、送られたリンクから予約するのは自分", "友だちに頼むと", "AIモードでは", [
    ("お店探しを", "手伝ってくれる友だち", "Google の AIモード", ""),
    ("友だちがのぞく", "予約サイト", "予約サイト", "(ぐるなび・一休・ebica)"),
    ("予約サイトに", "出ている空き", "空席の情報", "(その時点のもの)"),
    ("「4人で金曜7時", "渋谷で焼き鳥」", "人数・日時・場所", "料理のジャンル"),
    ("送られたリンクから", "自分で予約する", "予約ページで", "自分で予約する"),
])
f = Fig("restaurant-booking-before-after", "前と後のくらべ:これまではお客さんが予約サイトを1つずつ開いて空席をさがした。これからはAIモードに条件を伝えると、空席のあるお店だけが一覧で出て、予約ページへのリンクから自分で予約する")
f.box(16, 6, W-32, 40, "f-w"); f.ctext(W/2, 31, "これまで", "f-t")
f.box(16, 54, W-32, 76, "f-w", "お客さんが自分で何軒も回る", ["予約サイトを1つずつ開いて日時を入れる", "満席なら、また次のサイトへ…"])
f.box(16, 140, W-32, 40, "f-b"); f.ctext(W/2, 165, "これから(AIモード)", "f-t")
steps = [("条件をまとめて伝える", "4人・金曜19時・渋谷・焼き鳥"), ("AIモードが空席を確かめる", "いくつもの予約サイトをまとめて"), ("空いているお店だけ一覧に", "予約ページへのリンクつき"), ("予約はお客さんが自分で", "リンク先のページで完了")]
y = 190
for i,(t,sub) in enumerate(steps):
    f.box(16, y, W-32, 52, "f-g" if i==2 else "f-b", t, [sub], num=i+1)
    if i < len(steps)-1: f.arrow(W/2, y+53, W/2, y+65)
    y += 68
f.save()
cards_fig("restaurant-booking-todo", "飲食店がやること:使っている予約サイトの空席をいつも最新にする、お店の基本情報(営業時間・料理のジャンル・場所)を正しく書く、自分の店名と条件で試して確かめる", [
    ("f-g", "予約帳の空きを最新にする", ["使っている予約サイトの空席・", "受付できる人数を正しく保つ"]),
    ("f-g", "お店の基本情報を正しく", ["営業時間・料理のジャンル・場所を", "予約サイトと自分のサイトでそろえる"]),
    ("f-g", "自分でためしてみる", ["AIモードで「地域+料理+人数+日時」と", "聞いて、自分の店が出るか見る"]),
])

# N2. AIモード・AI Overviewsのリンクが増える(テレビの情報番組の出典の字幕)
pair_fig("ai-links-analogy", "AIの答えのリンクが増えることをテレビの情報番組にたとえた対応表:番組の説明はAIの答え、話しながら出す出典の字幕は文中のリンク、最初に出す公式窓口の案内は公式サイトの欄、最新ニュースのコーナーはニュースのカルーセル、写真つきの関連情報は画像つきのリンク", "情報番組では", "Googleでは", [
    ("番組の説明", "", "AIの答え", "(AI Overviews・AIモード)"),
    ("話しながら出す", "「出典:○○」の字幕", "文中のリンク", "(インラインリンク)"),
    ("「お問い合わせは", "公式窓口へ」と先に", "公式サイトの欄", "(テスト中)"),
    ("最新ニュースの", "コーナー", "ニュースのカルーセル", ""),
    ("最後の関連情報を", "写真つきで出す", "答えの最後のリンクに", "画像がつく"),
], lcls="f-o", rcls="f-b")
cards_fig("ai-links-five-changes", "2026年10月15日にGoogleが発表した5つの変更:文中のリンクを増やす、公式サイトの欄をテスト、ニュースのカルーセルを広げる、関連記事のリンクに画像をつける、動画の作り手の名前からプロフィールへ(AIモードでテスト)", [
    ("f-b", "文中のリンクが増える", ["答えの文の中にリンクを多く、", "上のほうにも出しやすく"]),
    ("f-p", "公式サイトの欄(テスト)", ["公式サイトが1〜2つしかない用事で、", "答えの最初に理由つきでのせる"]),
    ("f-b", "ニュースのカルーセルを拡大", ["新しい記事を横に並べる枠を", "ほかの国・言語にも広げる"]),
    ("f-b", "関連記事のリンクに画像", ["答えの最後のリンクに", "小さな画像がつき押しやすく"]),
    ("f-p", "作り手の名前からプロフィールへ", ["AIモードの動画の結果でテスト中"]),
])

# N3. スパムアップデート(迷惑メールフィルター)
pair_fig("spam-update-analogy", "スパムアップデートを迷惑メールフィルターにたとえた対応表:届くメールはWebページ、迷惑メールを見分ける決まりはGoogleのスパムに関するポリシー、迷惑メールフィルターはSpamBrainなどの自動の仕組み、フィルターを新しくするのはスパムアップデート、迷惑メールのフォルダに回されるのは順位が下がる・検索に出なくなること", "メールでは", "Googleでは", [
    ("届くメール", "", "Webページ", ""),
    ("迷惑メールを", "見分ける決まり", "スパムのポリシー", "(17項目)"),
    ("迷惑メール", "フィルター", "自動の仕組み", "(SpamBrain など)"),
    ("フィルターを", "新しくする", "スパムアップデート", ""),
    ("迷惑メールの", "フォルダに回される", "順位が下がる・", "検索に出なくなる"),
], lcls="f-o", rcls="f-b")
f = Fig("spam-update-timeline", "2026年9月のスパムアップデートの流れ:9月24日(米国時間)に開始、最長2週間の予定、10月8日に完了。影響を見るときは9月24日より前と10月8日より後をくらべる")
f.box(16, 6, W-32, 60, "f-o", "9月24日(米国時間)開始", ["日本では9月25日の深夜1時すぎ"], num=1)
f.arrow(W/2, 68, W/2, 86)
f.box(16, 90, W-32, 60, "f-w", "2週間ほどかけて順番に反映", ["この間は順位がゆれやすい"], num=2)
f.arrow(W/2, 152, W/2, 170)
f.box(16, 174, W-32, 60, "f-g", "10月8日(米国時間)完了", ["Google の検索ステータスで発表"], num=3)
f.box(16, 250, W-32, 60, "f-b", "影響を見るときは", ["「9月24日より前」と「10月8日より後」をくらべる"])
f.save()


# ---- ガイド:AIモード(旅行会社の相談カウンター)
pair_fig("ai-mode-analogy", "AIモードを旅行会社の相談カウンターにたとえた対応表:相談カウンターはAIモードの画面、こみいった相談は長い質問、係の人が宿や交通を分けて調べるのはクエリファンアウト、パンフレットを見せながら提案するのは引用リンクつきの答え、続けての相談は追加の質問、自信がないときにパンフレットを何冊か渡すのはリンクの一覧", "旅行会社では", "Googleでは", [
    ("相談カウンター", "", "AIモードの画面", ""),
    ("こみいった相談", "", "長い・細かい質問", ""),
    ("係の人が宿・電車を", "分けて調べる", "質問を小分けにして", "何回も検索"),
    ("パンフレットを", "見せながら提案", "リンクつきの答え", "(引用)"),
    ("「雨の日は?」", "と続けて相談", "追加の質問", "(新しい検索)"),
    ("自信がない時は", "パンフレットを渡す", "リンクの一覧を出す", ""),
], lcls="f-o", rcls="f-b")
steps_fig("ai-mode-flow", "AIモードが答えるまでの流れ:利用者が長い質問をする、質問を小さな問いに分けて同時に検索する、インデックスの中から合うページを集める、答えを書いてリンクをそえる、追加の質問は新しい検索として扱う", [
    ("f-o", "利用者が長い質問をする", ["例:中小企業が自分でできる", "AI検索の対策と費用の目安は?"]),
    ("f-b", "小さな問いに分けて検索", ["「AI検索 対策 自分で」「費用 相場」", "など(クエリ ファンアウト)"]),
    ("f-b", "インデックスから合うページを集める", ["Google に登録ずみのページだけが候補"]),
    ("f-g", "答えを書いてリンクをそえる", ["ここで自分のページが出る=引用"]),
    ("f-w", "追加の質問は新しい検索", ["Search Console でも別の検索語になる"]),
])
cards_fig("ai-mode-gates", "AIモードに自分のページが出るための4つの関門:Googleのボットが読める、インデックスに登録されている、説明文(スニペット)を出せる、Search Consoleの検索の生成AIの設定が含めるになっている", [
    ("f-b", "ボットが読める", ["robots.txt で Googlebot を止めない"]),
    ("f-b", "インデックスに登録ずみ", ["URL 検査で「登録されています」"]),
    ("f-b", "説明文を出せる", ["nosnippet・max-snippet:0 を付けない"]),
    ("f-g", "生成AIの設定が「含める」", ["Search Console の 設定 >", "検索の生成AI(最初から含める)"]),
])

# ---- 「SEOは時間がかかる?」(新しく開いたお店が町で評判になるまで)
pair_fig("seo-time-shop", "SEOに時間がかかる理由を新しく開いたお店にたとえた対応表:お店を開くのはページの公開、町の人が新しいお店に気づくのは発見、一度食べに来てどんな店か覚えるのはクロールとインデックス、聞かれたときに名前を挙げてもらうのは検索結果の順位、雑誌やほかのお店に紹介されるのは他サイトからのリンク", "新しいお店では", "Googleでは", [
    ("新しいお店を", "開く", "ページを公開する", ""),
    ("町の人が", "お店に気づく", "ページを見つける", "(発見)"),
    ("一度食べに来て", "どんな店か覚える", "読んで登録する", "(クロール・インデックス)"),
    ("「この辺なら?」と", "聞かれて名前を挙げる", "検索結果に並べる", "(順位)"),
    ("雑誌やほかの店に", "「おいしい」と紹介", "ほかのサイトから", "リンクされる"),
], lcls="f-o", rcls="f-b")
steps_fig("seo-time-timeline", "ページを公開してから検索で読まれるまでの流れと時間の目安:見つけてもらうまで数日から数週間、検索に登録、変えた効果を確かめるのは数週間後、競争の強い言葉で上位に行くには数か月から年単位", [
    ("f-o", "ページを公開する", ["サイトマップを送っておく"]),
    ("f-b", "Google が見つけて読みに来る", ["数日〜数週間(Google の説明)"]),
    ("f-b", "検索に登録される", ["ここで初めて検索結果に出られる"]),
    ("f-w", "順位がついて、ゆれながら落ち着く", ["効果を見るのは数週間後から"]),
    ("f-g", "競争の強い言葉で上位へ", ["数か月〜年単位かかることが多い"]),
])
cards_fig("seo-time-fast-slow", "すぐ効くことと時間がかかることのくらべ:まちがった設定を直す、タイトルを直す、ライバルの少ない質問に答える記事はすぐ効きやすい。新しいサイトの信頼、競争の強い言葉、他サイトからのリンクは時間がかかる", [
    ("f-g", "すぐ効きやすいこと", ["・検索に出ない設定(noindex など)を外す", "・登録ずみのページのタイトルを直す", "・ライバルの少ない細かい質問に答える"]),
    ("f-o", "時間がかかること", ["・できたばかりのサイトが信頼される", "・みんなが調べる言葉で上位に行く", "・ほかのサイトに紹介(リンク)される"]),
], numbered=False)
cards_fig("seo-time-while-waiting", "待つあいだにやる5つ:Search Consoleに登録してサイトマップを送る、ページ同士をリンクでつなぐ、細かい質問に答える記事から書く、冒頭で答える、急ぐ集客は広告で補う", [
    ("f-b", "Search Console に登録する", ["サイトマップを送り、登録の進みを見る"]),
    ("f-b", "ページ同士をリンクでつなぐ", ["新しいページへの道をつくる"]),
    ("f-p", "細かい質問の記事から書く", ["ライバルが少なく、早く読まれやすい"]),
    ("f-p", "最初の1〜2文で答える", ["検索にもAIにも使われやすい形に"]),
    ("f-g", "急ぎの集客は広告で補う", ["広告はお金を払えばその日から出る"]),
])

# ---- 「中小企業のSEO」(町の案内所:お店をすすめてもらうまで)
pair_fig("sb-seo-analogy", "中小企業のSEOを町の案内所にたとえた対応表:町の案内所はGoogle検索、お客さんの相談は検索、案内係が知っているお店からすすめるのはインデックスと順位、案内所に置くお店のチラシはGoogleビジネスプロフィール、店先の看板とメニューは自社のWebサイト、町の評判は口コミと他サイトからの紹介", "町の案内所では", "Googleでは", [
    ("町の案内所", "", "Google 検索", ""),
    ("「近くで◯◯して", "くれる店は?」", "検索する", ""),
    ("案内係が知っている", "店からすすめる", "登録ずみのページを", "順に並べる"),
    ("案内所に置く", "お店のチラシ", "Googleビジネス", "プロフィール(地図)"),
    ("店先の看板・", "メニュー・値段", "自社のWebサイト", ""),
    ("町の人の評判", "", "口コミ・ほかの", "サイトからの紹介"),
], lcls="f-o", rcls="f-b")
cards_fig("sb-seo-big-small", "ばくぜんとした質問と細かい質問のくらべ:ばくぜんとした質問には有名なお店ばかりがすすめられる。地域や条件まで入った細かい質問は、当てはまるお店が少ないので小さなお店もすすめられやすい", [
    ("f-o", "ばくぜんとした質問", ["例:「リフォーム」「税理士」", "→ 有名な大手ばかりがすすめられる", "→ 小さな会社が勝つのはむずかしい"]),
    ("f-g", "地域や条件まで入った細かい質問", ["例:「◯◯市 浴室 リフォーム 費用」", "→ 当てはまる会社が少ない", "→ 小さな会社でもすすめられやすい"]),
], numbered=False)
steps_fig("sb-seo-first-month", "最初の1か月でやる5つ:Googleビジネスプロフィールを整える、Search Consoleに登録する、お客さんによく聞かれる質問を10個書き出す、サービスのページに地域と料金の目安と連絡方法を書く、問い合わせの数を記録する", [
    ("f-o", "Googleビジネスプロフィールを整える", ["地図に出る情報。無料。約1〜2時間"]),
    ("f-b", "Search Console に登録する", ["サイトの通知表。無料。約30分"]),
    ("f-b", "よく聞かれる質問を10個書き出す", ["電話・メール・見積もりの時の質問"]),
    ("f-p", "サービスのページを直す", ["地域・料金の目安・事例・連絡方法"]),
    ("f-g", "問い合わせの数を記録する", ["「何を見て連絡しましたか?」も聞く"]),
])
cards_fig("sb-seo-question-page", "お客さんの質問を1ページにする型:見出しは質問の形、最初の2文で答える、自社の実例を見せる、料金の目安と対応地域、最後に連絡のしかた", [
    ("f-b", "見出しは「質問」の形", ["お客さんが使った言葉そのままで"]),
    ("f-b", "最初の2文で答える", ["「〜です。理由は〜」と言い切る"]),
    ("f-p", "自社の実例を見せる", ["写真・かかった日数・よくある失敗"]),
    ("f-p", "料金の目安と対応地域", ["「〜円から」「◯◯市・△△市」"]),
    ("f-g", "最後に連絡のしかた", ["電話・フォーム・LINE など"]),
])
steps_fig("sb-seo-lead-path", "検索から受注までの流れと、つまずきやすい所:検索で見つかる、ページを読む、迷わず連絡できる、返事が早い、受注", [
    ("f-o", "検索や地図で見つかる", ["ここまでがSEOの仕事"]),
    ("f-b", "ページを読んで「ここだ」と思う", ["料金の目安・事例・地域がわかる"]),
    ("f-p", "迷わず連絡できる", ["電話番号を押すとかけられる・入力が少ない"]),
    ("f-p", "返事が早い", ["その日のうちに一度返す"]),
    ("f-g", "受注", ["「何を見て?」を聞いて記録する"]),
])
cards_fig("sb-seo-monthly", "人手がない会社の毎月のやること:毎週、口コミに返信する。毎月、質問のページを1〜2本足す。毎月、Search Consoleで表示回数を見る。毎月、問い合わせの数と、何を見て連絡したかを記録する", [
    ("f-o", "毎週10分:口コミに返信する", ["よい口コミにも、きびしい口コミにも"]),
    ("f-b", "毎月2〜3時間:質問のページを1〜2本", ["書き出した10個の質問から順に"]),
    ("f-p", "毎月15分:Search Console を見る", ["表示回数と、どんな言葉で出たか"]),
    ("f-g", "毎月15分:問い合わせの数を記録", ["数と「何を見て連絡したか」"]),
])

# ---- ニュース:「クロール済み - インデックス未登録」の説明の書き換え(リサイクルショップ)
pair_fig("crawled-not-indexed-analogy", "「クロール済み - インデックス未登録」をリサイクルショップにたとえた対応表:持ちこんだ品物はWebページ、店員さんが品物を見るのはクロール、お店に並べるのはインデックス登録、見たけれど並べなかったのがクロール済み-インデックス未登録、お店のよくあるご質問の紙はSearch Consoleのヘルプ", "リサイクル店では", "Googleでは", [
    ("持ちこんだ品物", "", "あなたのWebページ", ""),
    ("店員さんが", "品物を見る", "クロール", "(ページを見に来る)"),
    ("お店に並べる", "", "インデックス登録", "(検索に出せる状態)"),
    ("見たけれど", "お店には並べない", "クロール済み -", "インデックス未登録"),
    ("お店の「よくある", "ご質問」の紙", "Search Console", "のヘルプ"),
], lcls="f-o", rcls="f-b")
pair_fig("crawled-not-indexed-before-after", "ヘルプの説明の前と後:前は、いずれ登録されるかもしれない、送り直す必要はない、調べ方と報告先の案内なし。後は、すべてのページを登録するわけではないのでよくあること、必ずしも問題ではない、重要なページならURL検査などで原因を調べる、サイト全体の不具合と思われるときは報告フォーム", "前の説明", "今の説明", [
    ("いずれ登録される", "かもしれない", "全部は登録しない。", "よくあること"),
    ("送り直す", "必要はない", "必ずしも", "問題ではない"),
    ("調べ方の案内", "なし", "重要なページなら", "URL検査で原因を調べる"),
    ("報告先の案内", "なし", "サイト全体の不具合なら", "報告フォームへ"),
], lcls="f-w", rcls="f-g", sep="→")
steps_fig("crawled-not-indexed-check", "「クロール済み - インデックス未登録」のページを見つけたときの確かめ方:そのページは大事か、URL検査で状態を見る、ブロックやnoindexがないか、ほかのページと中身がかぶっていないか、内部リンクがあるか、の順", [
    ("f-o", "そのページは本当に大事?", ["タグ一覧・検索結果ページなどなら気にしない"]),
    ("f-b", "URL 検査で状態を見る", ["最終クロール日・正規URL・公開URLのテスト"]),
    ("f-b", "ブロックしていない?", ["robots.txt・noindex・ログインが必要など"]),
    ("f-p", "中身がほかとかぶっていない?", ["そのページにしかない答え・情報があるか"]),
    ("f-g", "サイトの中からリンクしている?", ["関連する記事から1〜2本つなぐ"]),
])

# ---- LLMO対策チェックリスト(たとえ:ガイドブックの取材)
pair_fig("llmo-guidebook", "LLMO対策をガイドブックの取材にたとえた対応表:ガイドブックはAI検索、取材に来る記者はAIのボット、取材おことわりの張り紙はrobots.txtでボットを止めること、掲載NGの申し出はnoindexや生成AI設定の除外、看板とメニューで何の店かわかるのは冒頭で答えて見出しで整理すること、その店だけの名物は一次情報、店主の名前と連絡先は運営者情報、新しい号をめくって確かめるのはAIの答えを確かめること", "ガイドブックでは", "AI検索では", [
    ("ガイドブック", "(質問に答えて店を紹介)", "AI検索", "(ChatGPT・AIによる概要)"),
    ("取材に来る記者", "", "AIのボット", "(ページを読みに来る)"),
    ("「取材おことわり」", "の張り紙", "robots.txt で", "ボットを止める"),
    ("「掲載NG」の", "申し出", "noindex・nosnippet・", "生成AI設定の「除外」"),
    ("看板とメニューで", "何の店か一目でわかる", "冒頭で答える・", "見出しで整理する"),
    ("その店だけの名物", "", "自分だけの情報", "(一次情報)"),
    ("店主の名前と連絡先", "", "運営者・書いた人・", "更新日"),
    ("新しい号をめくって", "のっているか確かめる", "AIに質問して", "確かめる"),
], lcls="f-o", rcls="f-b")
cards_fig("llmo-checklist", "LLMO対策のチェックリスト10項目:読まれる土台としてrobots.txtでボットを止めていない、インデックスにのり説明文を止めていない、Search Consoleの生成AI設定が含める、本文が最初のHTMLにある。選ばれる中身として冒頭で答える、見出しで整理、自分だけの情報、だれが書いたかと更新日、図や画像。最後にAIの答えで確かめる", [
    ("f-o", "1. ボットを止めていない", ["/robots.txt を開いて確かめる"]),
    ("f-o", "2. インデックスにのり、説明文を出せる", ["Search Console の URL 検査"]),
    ("f-o", "3. 生成AI設定が「含める」", ["Search Console の設定"]),
    ("f-o", "4. 本文が最初のHTMLにある", ["ページのソースに本文の文があるか"]),
    ("f-b", "5. 最初の1〜2文で答えている", ["前置きから始めていないか"]),
    ("f-b", "6. 見出しと段落で整理している", ["見出しだけ読んで中身がわかるか"]),
    ("f-p", "7. 自分だけの情報がある", ["試した結果・実際の数字・失敗例"]),
    ("f-p", "8. だれが書いたか・更新日が見える", ["運営者のページへリンクしているか"]),
    ("f-p", "9. 図・画像・表がある", ["文章だけで説明していないか"]),
    ("f-g", "10. AIの答えで確かめる", ["生成AIのレポートと、実際の質問"]),
], numbered=False, gap=6)
pair_fig("llmo-dont", "Googleが無視してよいと書いた5つと、かわりにやることのくらべ:llms.txtやAI用の特別なファイルより本文を読める状態に、文章の細切れより見出しと段落で整理、AI向けの書き直しより読む人向けに書く、作られた言及集めより自分だけの情報、構造化データへのこだわりより内容どおりの基本の構造化データ", "やらなくていい", "かわりにやる", [
    ("llms.txt など", "AI用の特別なファイル", "本文をふつうに", "読める状態にする"),
    ("文章を短く", "細切れにする", "見出しと段落で", "整理する"),
    ("AI向けの言い回し・", "言い換えの詰め込み", "読む人向けに", "ふつうに書く"),
    ("よそでの「言及」を", "作って集める", "自分だけの", "情報を書く"),
    ("AI用の構造化データ", "をさがす", "内容どおりの", "基本の構造化データ"),
], lcls="f-w", rcls="f-g", sep="vs")

# ---- 「ChatGPT検索に表示・引用されるには」(物知りの友だちが、その場でスマホで調べて教えてくれる)
pair_fig("chatgpt-search-analogy", "ChatGPT検索を物知りの友だちにたとえた対応表:物知りの友だちはChatGPT、覚えていることで答えるのは学習した知識での答え、最新のことはその場でスマホで調べるのはウェブ検索、検索サービスで見つけたページを読むのは外部の検索サービスとOAI-SearchBotの情報を使うこと、読んだページを見せながら答えるのは出典リンクつきの答え", "友だちでは", "ChatGPTでは", [
    ("物知りの友だち", "", "ChatGPT", ""),
    ("覚えていることで", "そのまま答える", "学習した知識で", "答える"),
    ("「最新のことは", "調べるね」", "ウェブ検索を使う", "(自動か、自分で押す)"),
    ("検索して見つけた", "お店のページを読む", "検索サービスと", "OAI-SearchBotの情報"),
    ("「ここに書いてあった」", "と画面を見せる", "出典リンクつきの", "答え(引用)"),
], lcls="f-o", rcls="f-b")
steps_fig("chatgpt-search-flow", "ChatGPT検索が答えるまでの流れ:利用者が質問する、ChatGPTが調べる必要があるかを決める(検索ボタンで自分で選ぶこともできる)、外部の検索サービスやOAI-SearchBotが集めた情報からページを探す、ページを読んで答えを書き出典リンクをそえる、リンクを押すとutm_source=chatgpt.comが付いてサイトに来る", [
    ("f-o", "利用者が質問する", ["例:夜でも開いている動物病院は?"]),
    ("f-b", "調べる必要があるかを決める", ["ChatGPT が決める。自分で", "検索ボタンを押すこともできる"]),
    ("f-b", "ページを探す", ["外部の検索サービスと", "OAI-SearchBot が集めた情報"]),
    ("f-g", "読んで答え、出典リンクをそえる", ["ここで自分のページが出る=引用"]),
    ("f-w", "リンクが押されるとサイトに来る", ["URL に utm_source=chatgpt.com"]),
])
cards_fig("chatgpt-search-todo", "ChatGPT検索に出るためにやる5つ:OAI-SearchBotを止めない、出したくないページはnoindex、ふつうの検索で見つかる状態にする、冒頭で答え自分だけの情報を書く、utm_source=chatgpt.comで流入を確かめる", [
    ("f-o", "OAI-SearchBot を止めない", ["/robots.txt を開いて確かめる"]),
    ("f-o", "出したくないページは noindex", ["robots.txt で止めるだけでは", "題名とURLが出ることがある"]),
    ("f-b", "ふつうの検索で見つかる状態に", ["外部の検索サービスも使われるため"]),
    ("f-p", "冒頭で答え、自分だけの情報を書く", ["地域・料金・試した結果など"]),
    ("f-g", "流入を確かめる", ["GA4 で chatgpt.com からの訪問"]),
], numbered=False, gap=6)


# ---- 「AI Overviewsに表示されない原因」(家電売り場の店員さんが答えを先に言う)
steps_fig("ai-overviews-not-shown-check", "AI Overviewsに自分のページが出ないときに確かめる順番:そもそもその検索でAI Overviewsが出ているか、Googleのメモ帳(インデックス)にのっているか、説明文やAIへの使用を止める設定がないか、Search Consoleの生成AI設定が除外になっていないか、ページがその問いに文字で答えているか", [
    ("f-o", "その検索で AI Overviews が出ている?", ["出ていなければ、だれのページも出ない", "(Google が役に立つと判断した検索だけ)"]),
    ("f-b", "Google のメモ帳にのっている?", ["Search Console の「URL 検査」で", "「登録されています」を確かめる"]),
    ("f-b", "説明文を止める設定がない?", ["nosnippet・max-snippet:0・", "data-nosnippet が本文にかかっていないか"]),
    ("f-p", "生成 AI 設定が「除外」になっていない?", ["Search Console の「設定」で確かめる"]),
    ("f-g", "その問いに、文字で答えている?", ["小さな問いの1つに冒頭で答える", "大事なことを画像の中だけに書かない"]),
])


# ---- 「AIO対策の費用相場」(からだの健康づくりにたとえる)
pair_fig("aio-cost-analogy", "AIO対策の費用の種類を健康づくりにたとえた対応表:健康診断はAIO診断(1回払い)、パーソナルトレーナーは月額の対策支援、体重計や歩数計はAI検索の計測ツール、栄養士に献立を1回ずつ頼むのは記事制作(1本ずつ)、自分で運動するのは自分でやるAIO対策(お金はほぼ0円で時間がかかる)", "健康づくりでは", "AIO対策では", [
    ("健康診断", "(1回払い)", "AIO診断", "(1回払い)"),
    ("パーソナル", "トレーナー(毎月)", "月額の", "対策支援"),
    ("体重計・歩数計", "(毎日測る)", "計測ツール", "(引用を毎月記録)"),
    ("栄養士に献立を", "1回ずつ頼む", "記事制作・", "書き直し(1本ずつ)"),
    ("自分で運動する", "", "自分でやる", "(ほぼ0円・時間)"),
], lcls="f-o", rcls="f-b")
cards_fig("aio-cost-ranges", "公開料金の集計で見たAIO対策の費用の目安(2026年10月時点の各社公開料金の集計、中央値):計測ツールは月額約4万円、診断は1回15万〜20万円、月額の対策支援は月27.5万〜30万円、記事制作は1本約3.3万円。自分でやる場合は無料の道具で始められる", [
    ("f-p", "計測ツール", ["中央値 月 約4万円(国内10件)"]),
    ("f-o", "診断(1回)", ["中央値 15万〜20万円"]),
    ("f-b", "月額の対策支援", ["中央値 月27.5万〜30万円", "6か月契約が多い"]),
    ("f-w", "記事制作(1本)", ["中央値 約3.3万円"]),
    ("f-g", "自分でやる", ["無料の道具で始められる", "かわりに時間がかかる"]),
], numbered=False, gap=6)


# ---- 「AIO効果測定レポートの雛形」(ガイドブックの掲載を毎月報告する)
steps_fig("aio-report-sections", "AIO効果測定レポートの5つの欄:1今月のまとめを3行で、2検索の数字(Search Consoleの表示・クリック・順位と生成AIの表示回数)、3AIからの訪問(GA4のAIアシスタントと参照元)、4定点観測(決めた質問でAIの答えに出たか)、5やったことと来月やること", [
    ("f-o", "今月のまとめ(3行)", ["よかったこと・悪かったこと・次の一手"]),
    ("f-b", "検索の数字", ["Search Console:表示・クリック・順位", "生成 AI レポート:AIでの表示回数"]),
    ("f-b", "AIからの訪問", ["GA4:AI アシスタントのチャネル", "chatgpt.com などの参照元"]),
    ("f-p", "定点観測", ["決めた質問で、AIの答えに出たか"]),
    ("f-g", "やったこと・来月やること", ["直した記事と、次に直す記事"]),
])

# ---- 「AIO戦略の立て方」(お店がガイドブックに紹介されるための作戦)
steps_fig("aio-strategy-steps", "AIO戦略を立てる5つの手順:1ゴールを決める(問い合わせ何件)、2お客さんがAIに聞く質問を集める、3今の状態を診断する、4勝てる質問から順番を決める、5測り方と見直す日を決める", [
    ("f-o", "ゴールを決める", ["例:AI経由の問い合わせを月3件"]),
    ("f-b", "お客さんがAIに聞く質問を集める", ["営業・問い合わせ・Search Console から"]),
    ("f-b", "今の状態を診断する", ["AIに読まれるか・答えに出ているか"]),
    ("f-p", "勝てる質問から順番を決める", ["大きな言葉より、細かい困りごと"]),
    ("f-g", "測り方と見直す日を決める", ["月1回、同じ質問で記録する"]),
])

# ---- 「AIOの勉強方法」(料理を習う:レシピ本の元になった公式の説明書から)
cards_fig("aio-learning-sources", "AIOを学ぶための無料の一次資料:Googleの検索セントラル(AI機能とサイト、生成AI向けの最適化ガイド)、Bing Webmaster Blog(AI Performance)、OpenAIのヘルプ(OAI-SearchBotとChatGPT検索)、GEOの論文、llmstxt.org", [
    ("f-o", "Google 検索セントラル", ["AI features and your website", "生成AI向けの最適化ガイド"]),
    ("f-b", "Bing Webmaster Blog", ["AI Performance(引用回数)"]),
    ("f-p", "OpenAI のヘルプ", ["OAI-SearchBot・ChatGPT 検索"]),
    ("f-w", "GEO の論文(2023年)", ["書き方で何が変わるかの実験"]),
    ("f-g", "自分のサイトの数字", ["Search Console・GA4"]),
], numbered=False, gap=6)


# ---- 「MCP・A2A・UCP・ACP・AP2の違い」(お使いを頼まれた人のたとえ)
pair_fig("agent-protocols-analogy", "AIエージェントの5つの共通ルールを、お使いを頼まれた人にたとえた対応表:道具をつなぐ差し込み口はMCP、ほかのお使いの人との連絡の決まりはA2A、お店のレジで使う共通の注文票はUCPとACP、本人がこの買い物をOKしたという委任状はAP2", "お使いでは", "AIエージェントでは", [
    ("道具をつなぐ", "差し込み口(USB-C)", "MCP", "(AIと道具・データ)"),
    ("ほかのお使いの人と", "連絡する決まり", "A2A", "(エージェントどうし)"),
    ("お店のレジで使う", "共通の注文票", "UCP・ACP", "(エージェントとお店)"),
    ("「本人がOKした」", "という委任状", "AP2", "(支払いの承認)"),
], lcls="f-o", rcls="f-b")

# ---- 「UCPとは」(お店と共通の注文票)
steps_fig("ucp-flow", "UCPで買い物が進む流れ:利用者がAIモードやGeminiで商品をさがす、AIがお店の/.well-known/ucpを読んでできることを知る、AIがカートと支払いの情報をお店とやり取りする、利用者が確認して購入する、注文と配送はお店が自分のしくみで行う", [
    ("f-o", "利用者が AI で商品をさがす", ["Google の AI モード・Gemini"]),
    ("f-b", "AI がお店の「できること表」を読む", ["/.well-known/ucp の JSON"]),
    ("f-b", "カート・支払いの情報をやり取り", ["決まった形(API)で"]),
    ("f-p", "利用者が確認して買う", ["支払い情報は Google Wallet"]),
    ("f-g", "注文と配送はお店が行う", ["売り手の責任も顧客情報もお店"]),
])


# ---- 「SNSと検索どっちが大事?」(モールの目的の店さがしと、ぶらぶら歩き)
pair_fig("sns-search-analogy", "SNSと検索をショッピングモールにたとえた対応表:館内マップで目的の店を探すのはGoogleやYahoo!の検索、インフォメーションで聞くと答えをまとめて教えてくれるのはAI検索、ぶらぶら歩いていて人だかりや飾りが目にとまるのはSNSのおすすめ、近くのお客さんに聞くのはTikTokやInstagramの中での検索", "モールでは", "ネットでは", [
    ("館内マップで", "目的の店を探す", "Google・Yahoo!で", "検索する"),
    ("インフォメーションで", "答えをまとめて聞く", "AI検索", "(AI Overviewsなど)"),
    ("ぶらぶら歩いて", "人だかりが目にとまる", "SNSのおすすめに", "流れてくる"),
    ("近くのお客さんに", "「このへんどう?」", "TikTok・Instagram", "の中で検索する"),
], lcls="f-o", rcls="f-b")
cards_fig("sns-search-data", "海外と日本のデータのまとめ:Googleの検索は年5兆回以上、米国のパソコンの検索の73.7%がGoogle、日本の調べもので最も使うのはGoogle検索62.1%、ただし10代女性はお店さがしにTikTokを69%が使い、18〜29歳が商品の疑問で最初に使うのは生成AIが35.9%で最多", [
    ("f-b", "検索は今もいちばん大きい", ["Google の検索は年5兆回以上(2025年)", "米国パソコンの検索の73.7%がGoogle"]),
    ("f-b", "日本の調べものもまずGoogle", ["使う62.1%・いちばん信頼51.5%", "(18〜65歳、2025年4月)"]),
    ("f-o", "若い人と「見て選ぶもの」はSNS", ["10代女性のお店さがし:TikTok 69%", "20代のSNS 1日79分(全体36分)"]),
    ("f-p", "いちばん伸びているのは生成AI", ["18〜29歳が最初に使う:生成AI 35.9%", "(Web 31.7%・動画/SNS 20.7%)"]),
], numbered=False, gap=6)
steps_fig("sns-search-journey", "お客さんがお店や商品を選ぶ流れ:SNSで知る(モールをぶらぶら歩いていて目にとまる)、検索やAIで確かめる(館内マップで探す)、比べて決める(公式サイト・口コミ・料金)、問い合わせ・来店", [
    ("f-o", "SNSで知る", ["ぶらぶら歩きで目にとまる", "例:おすすめ動画でお店を見かける"]),
    ("f-b", "検索・AIで確かめる", ["館内マップで探す", "例:「店名 営業時間」「店名 口コミ」"]),
    ("f-p", "比べて決める", ["公式サイト・料金・口コミを見る"]),
    ("f-g", "問い合わせ・来店", ["迷わず連絡できるページが大事"]),
])
# ---- 「アメリカのAI検索・AIショッピングの事例」(入試の形が変わった年に先に受験した先輩の話)
cards_fig("us-ai-numbers", "アメリカのAI検索とAIショッピングの主な数字:2025年の年末商戦で生成AIから米国の小売サイトへの訪問は前年の約8倍(693%増、Adobe)、AIから来た人は他の経路より31%多く購入(Adobe)、Shopifyのお店へのAI経由の注文は前年の3.3倍(Shopify、2026年の直近四半期)、GoogleのAIモードは世界で月10億人超(2026年7月、Google)", [
    ("f-o", "AI から小売サイトへの訪問", ["2025年の年末商戦で前年比 693%増", "(Adobe、利用者の数はまだ少ない)"]),
    ("f-b", "AI から来た人は買いやすい", ["ほかの経路より 31% 多く購入(Adobe)"]),
    ("f-p", "Shopify のお店への AI 経由の注文", ["前年の 3.3倍(直近の四半期、Shopify)"]),
    ("f-g", "Google の AI モード", ["世界で月10億人超(2026年7月)", "質問はふつうの検索の約3倍の長さ"]),
], numbered=False, gap=6)

cards_fig("sns-search-earnings", "決算と広告費の調査で見たお金の流れ:米国では2025年にSNSの広告費が検索を初めて上回った、Googleの検索の売上は12%増で伸びが落ちたが検索の回数は5年で最も伸びている、Metaの広告は26%増、Redditは検索からの訪問が大きく減ったと説明、LINEヤフーの検索広告は1.7%減でLINE公式アカウントの広告は11.7%増", [
    ("f-o", "米国の広告費:SNSが検索を上回った", ["2025年 SNS 1,177億ドル(+33%)", "検索 1,142億ドル(+11%)"]),
    ("f-b", "Google:検索はまだ伸びている", ["検索の売上 +12%(前年は+15%)", "検索の回数の伸びは5年でいちばん"]),
    ("f-o", "Meta:広告 +26%", ["動画(リール)を見る時間が伸びた"]),
    ("f-p", "Reddit:検索からの訪問が大きく減った", ["AIの答えが訪問を生まない、と説明"]),
    ("f-w", "LINEヤフー:検索広告 −1.7%", ["LINE公式アカウントの広告 +11.7%"]),
], numbered=False, gap=6)


# ---- 「AI検索の計測ツールの選び方」(ガイドブックの掲載を確かめる方法3つ)
cards_fig("ai-tracking-tool-types", "AI検索での見え方を測る3つの方法:自分で質問して記録する(0円・月1回)、公式の無料レポートを見る(Search ConsoleとBing Webmaster Tools)、有料の計測ツールで自動で記録する(国内の公開料金の中央値は月約4万円、海外は月95ドル)", [
    ("f-o", "自分で質問して記録する", ["0円。月1回、10〜20問", "スプレッドシートで始められる"]),
    ("f-b", "公式の無料レポート", ["Search Console:AIでの表示回数", "Bing:引用回数・AIが使った検索語"]),
    ("f-p", "有料の計測ツール", ["決めた質問を毎日自動で記録", "国内の中央値 月約4万円、海外 月95ドル"]),
], numbered=True, gap=8)

# ---- 「BtoBのAIO対策」(展示会の前に案内係に聞く)
cards_fig("btob-ai-buyers", "海外の調査で見たBtoBの買い手のAI利用:企業の買い手の94%がAIを使っている(Forrester、2025年の調査)、生成AIを最も重要な情報源にあげた人はほかの情報源の2倍(Forrester)、約3分の2がベンダー探しで生成AIを検索と同じかそれ以上に使う(Responsive、350人)、米国では48%がベンダー探しに生成AIを使う(Responsive)", [
    ("f-o", "企業の買い手の 94% が AI を使う", ["(Forrester、2025年の調査)"]),
    ("f-b", "生成AIが「いちばん大事な情報源」", ["ほかの情報源の2倍の人があげた(Forrester)"]),
    ("f-p", "約3分の2が、業者探しで", ["生成AIを検索と同じかそれ以上に使う", "(Responsive、350人)"]),
    ("f-g", "米国では 48% が業者探しに生成AI", ["ほかの地域は14%(Responsive)"]),
], numbered=False, gap=6)

# ---- 「AI Overviewsでクリックは減る?」(テレビの天気予報を聞いたら、天気サイトまで見に行かない)
pair_fig("aio-clicks-weather", "テレビの天気予報と検索のたとえ:朝のニュースで天気を先に言うのがAI Overviews、天気のサイトまで見に行くのがクリック、「くわしくは○○で」と名前を出すのが引用、聞いて満足してテレビを消すのがクリックせずに検索を終えること", "天気予報では", "Google検索では", [
    ("ニュースで", "天気を先に言う", "AI Overviews", "(AIによる概要)"),
    ("天気のサイトまで", "見に行く", "ページを", "クリックする"),
    ("「くわしくは", "○○で」と名前を出す", "AIの答えの", "出典に引用される"),
    ("聞いて満足して", "テレビを消す", "クリックせずに", "検索を終える"),
], sep="=")
cards_fig("aio-clicks-studies", "アメリカの調査で見たAI Overviewsとクリック:Pewの調査ではAIの要約が出るとリンクのクリックは15%から8%に、Ahrefsでは1位のページのクリック率が58%低い、Seerでは引用されたブランドは引用されないときよりクリックが120%多い、Googleは全体のクリック数はほぼ横ばいと説明", [
    ("f-o", "Pew(米国の大人900人)", ["AIの要約が出るとリンクのクリック", "15% → 8%(2025年3月の閲覧)"]),
    ("f-o", "Ahrefs(30万キーワード)", ["1位のページのクリック率が58%低い", "(2023年12月と2025年12月を比較)"]),
    ("f-g", "Seer(53ブランド)", ["引用されると、引用されないときより", "クリックが120%多い"]),
    ("f-b", "Google の説明", ["サイトへのクリックの合計は", "前年とほぼ同じ(数字は非公開)"]),
], numbered=False, gap=6)
cards_fig("aio-clicks-actions", "クリックが減る時代にやること:引用される側に回る、クリックしたくなる続きを用意する、AIでは答えられない一次情報を書く、検索語の種類ごとに数字を分けて見る", [
    ("f-b", "引用される側に回る", ["質問への答えを最初の1〜2文に"]),
    ("f-b", "クリックしたくなる「続き」を置く", ["比較表・計算ツール・手順の画面"]),
    ("f-p", "AIが持っていない一次情報", ["自社の数字・試した結果・事例"]),
    ("f-g", "数字を分けて見る", ["Search Console の生成AIレポート", "AIからの訪問は GA4 で別に数える"]),
])

# ---- 「Perplexityとは」(出典の番号つきでまとめてくれる調べ学習のクラスメイト)
pair_fig("perplexity-report", "調べ学習とPerplexityのたとえ:答えの1文ごとに出典の番号をつけてまとめるクラスメイトがPerplexity、ふだんから記事を集めてファイルしておくのがPerplexityBot、質問されてその場でサイトを開いて確かめるのがPerplexity-User、参考資料の一覧に名前がのるのが引用", "調べ学習では", "Perplexityでは", [
    ("出典の番号つきで", "まとめる友だち", "Perplexity", "(番号つきの出典)"),
    ("ふだんから記事を", "集めてファイル", "PerplexityBot", "(検索用のクローラー)"),
    ("聞かれてその場で", "サイトを確かめる", "Perplexity-User", "(利用者の代わり)"),
    ("参考資料の一覧に", "名前がのる", "答えの出典に", "引用される"),
], sep="=")
steps_fig("perplexity-steps", "Perplexityに引用されるための手順:PerplexityBotを止めていないか確かめる、ファイアウォールで公式のIPを通す、質問への答えを最初に書く、数字と日付と出典を書く、Perplexityからの訪問を数える", [
    ("f-o", "PerplexityBot を止めていないか", ["robots.txt を確かめる(反映は最大24時間)"]),
    ("f-o", "ファイアウォールで公式のIPを通す", ["Cloudflare などの設定も確かめる"]),
    ("f-b", "質問への答えを最初に書く", ["1〜2文で言い切る"]),
    ("f-b", "数字・日付・出典を書く", ["出典を重んじるAIに選ばれやすい形"]),
    ("f-g", "Perplexity からの訪問を数える", ["GA4 で perplexity.ai を見る"]),
])

# ---- 「AI検索のシェア」(テレビのチャンネルごとの視聴者数と、紹介されたお店に行った人)
pair_fig("ai-share-tv", "テレビのチャンネルとAI検索のたとえ:いくつもあるチャンネルがChatGPTやGeminiなどのAI、チャンネルを見た人の数が利用者数、番組で紹介されたお店に行った人がリファラル(AIからの訪問)、番組で紹介されたお店の名前が引用", "テレビでは", "AI検索では", [
    ("いくつもある", "チャンネル", "ChatGPT・Gemini・", "Perplexityなど"),
    ("チャンネルを", "見た人の数", "利用者の数", "(週・月の利用者)"),
    ("番組で紹介された", "お店に行った人", "AIからの訪問", "(リファラル)"),
    ("番組で紹介された", "お店の名前", "答えの中の", "引用・出典"),
], sep="=")
cards_fig("ai-share-numbers", "AI検索の主な数字:ChatGPTは週9億人(2026年2月、OpenAI)、Geminiアプリは月10億人超(2026年10月、Alphabet)、AIからサイトへの紹介の割合はChatGPTが78.16%・Geminiが8.65%・Perplexityが7.07%(2026年3月、世界、Statcounter)、当サイト運営の6サイトではAIからの訪問の97%がChatGPT", [
    ("f-o", "ChatGPT:週9億人", ["(2026年2月、OpenAI 発表)"]),
    ("f-b", "Gemini アプリ:月10億人超", ["(2026年10月、Alphabet 決算)"]),
    ("f-p", "AIからサイトへの紹介の割合(世界)", ["ChatGPT 78.16%・Gemini 8.65%", "Perplexity 7.07%(2026年3月、Statcounter)"]),
    ("f-g", "当サイト運営の6サイト(日本)", ["AIからの訪問の約97%が ChatGPT", "(2026年9〜12月、GA4)"]),
], numbered=False, gap=6)

# ---- 「AIエージェントに選ばれるには」(部屋探しをまかせた不動産屋さん)
pair_fig("agent-realestate", "不動産屋さんとAIエージェントのたとえ:部屋探しをまかせた不動産屋さんがInstinctやMuseなどのAIエージェント、部屋を探している人が利用者、物件情報の家賃や空き状況がページに書いた価格と在庫、申しこむ前に「この部屋でいい?」と確認するのが購入前の確認", "部屋探しでは", "AIエージェントでは", [
    ("部屋探しを", "まかせた不動産屋さん", "Instinct・Muse", "などのAI"),
    ("部屋を", "探している人", "AIを使う", "利用者"),
    ("物件情報の家賃・", "空き状況", "ページの価格・", "在庫・予約枠"),
    ("申しこむ前に", "「この部屋でいい?」", "購入・送信の前に", "利用者に確認"),
], sep="=")
cards_fig("agent-ready-shop", "AIエージェントに選ばれるお店の5つの条件:価格と在庫を文字で書く、予約や注文の手順を短くする、ボットを門前払いしない、商品データを公式の仕組みで渡す、問い合わせ先と返品の決まりを書く", [
    ("f-b", "価格・在庫・空き状況を文字で書く", ["画像だけ・「お問い合わせください」だけにしない"]),
    ("f-b", "予約・注文の手順を短く", ["入力欄は少なく、ボタンの名前ははっきり"]),
    ("f-p", "AIのブラウザを門前払いしない", ["本物の利用者の代わりに来ていることがある"]),
    ("f-p", "商品データを公式の仕組みで渡す", ["Merchant Center・Shopify・UCP など"]),
    ("f-g", "返品・キャンセルの決まりを書く", ["AIは「買ってよいか」の材料にする"]),
])

# ---- 「アメリカのAI検索 最新動向」(先に始まったとなり町)
cards_fig("us-ai-trends-2026", "2026年にアメリカで先に始まったAI検索の主な動き:GoogleのAIモードでホテル予約(8月)とユニバーサルカート(10月)、ChatGPTの広告(2月に米国でテスト開始、8月に日本でも開始)、MetaのMuse(9月、米国)、Perplexityは広告をやめて有料プラン中心に(2月)", [
    ("f-o", "Google:AIの中で予約・買い物", ["ホテル予約(8月、米国・英語)", "ユニバーサルカート(10月、米国)"]),
    ("f-b", "ChatGPT:広告が始まった", ["2月 米国でテスト → 8月 日本でも開始"]),
    ("f-p", "Meta・Instinct:代わりに動くAI", ["Muse(9月、米国)・Instinct(招待制)"]),
    ("f-g", "Perplexity:広告をやめ有料中心に", ["2月に方針を変更(報道)"]),
], numbered=False, gap=6)

# ---- 「AI Max(検索キャンペーン向け AI 最大化設定)」(観光案内所の紹介枠:案内係がメモにない聞き方でも紹介する)
pair_fig("ads-aimax-analogy", "AI Maxを観光案内所の紹介枠にたとえた対応表:メモにない聞き方でも意味が合えば紹介するのが検索語句とのマッチング、相手に合わせて紹介の言い方を変えるのがテキストのカスタマイズ、館内でいちばん合う売り場に案内するのが最終URLの拡張、紹介してほしくない聞き方を伝えるのが除外やブランドの制御", "案内所では", "AI Maxでは", [
    ("メモにない聞き方でも", "意味が合えば紹介", "検索語句との", "マッチング"),
    ("相手に合わせて", "紹介の言い方を変える", "テキストの", "カスタマイズ"),
    ("いちばん合う売り場へ", "案内する", "最終ページURLの", "拡張"),
    ("「この聞き方には", "紹介しないで」と伝える", "除外キーワード・", "ブランドの制御"),
], lcls="f-o", rcls="f-b")
cards_fig("ads-aimax-results", "AI Maxの効果の数字(どれも広告会社自身の発表):Googleは有効にした広告主のコンバージョンが平均14%増(2025年、社内データ)、L'Oréalはコンバージョン率2倍・獲得単価31%減、日本のGMOクリック証券は成果が出た検索語句の56%がAI Max経由のみでCPAは3.6%安い、MicrosoftのAI Maxは44件のA/Bテストで少なくとも8%増", [
    ("f-b", "Google:平均 14% 増", ["同じくらいの獲得単価で成果が増えた", "(2025年、Google の社内データ)"]),
    ("f-o", "L'Oréal(海外)", ["コンバージョン率 2倍・獲得単価 31%減"]),
    ("f-g", "GMOクリック証券(日本)", ["成果が出た検索語句の 56% が", "AI Max 経由だけ。CPA は 3.6% 安い"]),
    ("f-p", "Microsoft 広告の AI Max", ["44件の A/B テストで 8% 以上増", "(2026年6〜8月、Microsoft 調べ)"]),
], numbered=False, gap=6)

# ---- 「AI検索の広告」(案内係が口で答える横に、広告の札つきのチラシを置く)
f = Fig("ads-chatgpt-mock", "ChatGPTの広告の見え方:AIの答えの下に、答えとは分けて「スポンサー」と書かれた枠が出る。広告は答えの中身を変えない")
f.box(16, 6, W-32, 40, "f-w"); f.text(32, 31, "週末の作り置き、何がいい?", "f-s")
f.box(16, 58, W-32, 128, "f-p")
f.text(30, 82, "ChatGPT の答え", "f-t2")
for i,wid in enumerate([290, 270, 285, 200]):
    f.add(f'<rect class="f-w" x="30" y="{96+i*18}" width="{wid}" height="9" rx="4"/>')
f.text(30, 178, "↑ 答えの中身は広告で変わらない", "f-l")
f.box(16, 198, W-32, 84, "f-o")
tag(f, 28, 208, "スポンサー")
f.text(28, 250, "○○ミールキット 20分で3品", "f-t2")
f.text(28, 270, "答えの下に、分けて表示される", "f-s2")
f.h = 282
f.text(16, 304, "▲ 表示は無料・Go プランの大人だけ(OpenAI)", "f-l")
f.h = 308
f.save()

cards_fig("ads-ai-search-availability", "AI検索の広告の状況(2026年12月時点):GoogleのAIによる概要の上と下には日本でも出る、AIによる概要とAIモードの中は米国と一部の英語圏の英語だけで日本は対象外、ChatGPTの広告は2026年8月に日本でも開始、Microsoft Copilotの広告はふつうの検索広告より反応が約2倍(Microsoft調べ)", [
    ("f-g", "Google:AIによる概要の上と下", ["日本でも出る(全言語)"]),
    ("f-o", "Google:AIによる概要・AIモードの中", ["米国と英語圏の一部、英語だけ", "日本は対象外。会話の続きの広告は米国だけ"]),
    ("f-g", "ChatGPT の広告", ["2026年8月に日本でも開始(OpenAI)", "無料・Go プランの大人だけ"]),
    ("f-b", "Microsoft Copilot の広告", ["検索広告より反応が約2倍", "(2025年6〜8月、Microsoft 調べ)"]),
], numbered=False, gap=6)

# ---- 「アメリカで始まった広告の新機能と実績」(先に始まったとなり町)
steps_fig("ads-us-timeline", "アメリカで先に始まった広告の新機能の流れ:2024年10月AIによる概要の中の広告、2025年5月AI Max、2026年2月ChatGPTの広告のテスト、2026年5月ChatGPTのクリック課金と管理画面、2026年10月AIモードの広告を10か国へ・会話の続きにも広告、2027年2月動的検索広告がAI Maxへ自動で切り替え", [
    ("f-o", "2024年10月", ["AIによる概要の中に広告(米国・スマホ)"]),
    ("f-b", "2025年5月", ["AI Max を世界で開始(ベータ)"]),
    ("f-o", "2026年2月", ["ChatGPT の広告のテスト(米国)"]),
    ("f-o", "2026年5月", ["ChatGPT にクリック課金・管理画面"]),
    ("f-g", "2026年8月", ["ChatGPT の広告が日本でも開始"]),
    ("f-o", "2026年10月", ["AIモードの広告を10か国へ", "会話の続きにも広告(米国)"]),
    ("f-b", "2027年2月(予定)", ["動的検索広告が AI Max へ自動切り替え"]),
], numbered=False)

cards_fig("ads-meta-ai-numbers", "Metaの決算説明で出たAI広告の数字(2026年7月29日、2026年4〜6月期):Advantage+の年間の売上ペースは750億ドル超、AIで広告の素材を作る道具を使う中小企業は900万社、広告の並べ方のAI改良でFacebookのコンバージョンが15.7%増", [
    ("f-b", "Advantage+ の売上ペース", ["年 750億ドル超(2026年4〜6月期)"]),
    ("f-o", "AI で素材を作る中小企業", ["900万社が少なくとも1つの道具を使う"]),
    ("f-p", "広告を選ぶ AI の改良", ["Facebook のコンバージョン 15.7%増", "(クリックは 8.3%増、Meta 調べ)"]),
], numbered=False, gap=8)
# ---- ニュース「2026年12月コアアップデート予告」(ネット通販の「おすすめ順」の決め方の見直し)
pair_fig("core-update-dec-2026-analogy", "コアアップデートをネット通販のおすすめ順にたとえた対応表:並んでいる商品はWebページ、おすすめ順の決め方はGoogleの順位の決め方、決め方の見直しはコアアップデート、予告のお知らせは検索ステータスダッシュボードでの事前の発表、細かい条件で探す人への並べ方は長く複雑な質問への対応、あなたへのおすすめは個人に合わせた検索結果", "ネット通販では", "Googleでは", [
    ("並んでいる商品", "", "Webページ", ""),
    ("「おすすめ順」の", "決め方", "順位の決め方", ""),
    ("決め方の見直し", "(ときどき)", "コアアップデート", ""),
    ("予告のお知らせ", "「12月に見直します」", "事前の発表", "(検索ステータス)"),
    ("細かい条件で", "探す人への並べ方", "長くて複雑な", "質問への対応"),
    ("「あなたへの", "おすすめ」", "自分向けの結果", "(パーソナライズ)"),
])
steps_fig("core-update-dec-2026-timeline", "2026年11月と12月のコアアップデートの流れ:11月10日に11月のコアアップデートが開始、11月24日に完了、同じ日に12月のコアアップデートを予告、12月2日に開始(12月16日に後から発表、最長3週間)、始まったら完了まで待ち、完了から1週間以上たってからSearch Consoleでくらべる", [
    ("f-w", "11月10日 11月コアアップデート開始", ["全世界・全言語。最長2週間の予定"]),
    ("f-w", "11月24日 11月の分が完了", ["同じ日に「12月にもう1回」と予告"]),
    ("f-o", "12月2日 12月コアアップデート開始", ["12月16日に後から発表。最長3週間"]),
    ("f-b", "完了の発表を待つ", ["途中で順位が上下しても、あわてない"]),
    ("f-g", "完了から1週間以上たってから", ["Search Console で前と後をくらべる"]),
])

# ---- 「AIO対策とは?」(調べ学習のまとめと参考文献)
pair_fig("what-is-aio-analogy", "AIO対策を調べ学習にたとえた対応表:調べ学習のテーマはAIへの質問、調べてまとめる子どもはAI(AI OverviewsやChatGPT)、読む本やサイトはWebページ、手に取れる資料は検索エンジンとAIのボットが読めるページ、まとめの最後の参考文献の欄は答えにそえられた出典リンク、参考文献にのる工夫がAIO対策", "調べ学習では", "AI検索では", [
    ("調べ学習のテーマ", "", "AIへの質問", ""),
    ("調べてまとめる子", "", "AI(AI Overviews・", "ChatGPT など)"),
    ("読む本・サイト", "", "Webページ", ""),
    ("手に取れる資料", "", "ボットが読めて", "登録されたページ"),
    ("参考文献の欄", "", "答えにそえる", "出典リンク"),
    ("参考文献に", "のる工夫", "AIO対策", ""),
])
steps_fig("what-is-aio-steps", "AIO対策のやり方6ステップ:1今の状態を測る(Search ConsoleとAIO診断)、2AIと検索のボットに読ませる(robots.txt・URL検査・nosnippet)、3記事の最初で答える、4一次情報と書き手をはっきりさせる、5決めた質問をAIに聞いて確かめる、6月1回測って直す", [
    ("f-o", "今の状態を測る", ["Search Console の数字と AIO診断の点数をメモ"]),
    ("f-b", "AIと検索のボットに読ませる", ["robots.txt・URL 検査・nosnippet を確かめる"]),
    ("f-b", "記事の最初で答える", ["見出しは読者の質問の形に"]),
    ("f-p", "一次情報と書き手をはっきりさせる", ["試した結果・数字・画面、書き手、出典と日付"]),
    ("f-w", "AIの答えで確かめる", ["決めた質問を月1回、AIに聞いて〇×で記録"]),
    ("f-g", "月1回、測って直す", ["タイトル直し・章の追加・新しい記事"]),
])
steps_fig("what-is-aio-results", "当サイトの開設から約1か月の実測(Search Console):11月9日に公開し同じ日に初めて表示、11月13日ごろから1日60〜90回表示され平均25〜50位、11月20日〜30日は1日45〜77回で平均25〜33位、11月30日の新しい記事は次の日に登録、12月1日に初めてのクリック(google aiモードとは・8位)。生成AI機能のレポートでは過去3か月で表示17回・クリック0回", [
    ("f-o", "11月9日 公開", ["同じ日に検索での表示がはじまる(3回)"]),
    ("f-b", "11月13日〜19日", ["1日 60〜92回表示・平均 25〜52位・クリック 0"]),
    ("f-b", "11月20日〜30日", ["1日 45〜77回表示・平均 25〜33位・クリック 0"]),
    ("f-p", "11月30日 新しい記事", ["次の日(12月1日)に Google に登録"]),
    ("f-g", "12月1日 はじめてのクリック", ["「google aiモードとは」で8位の記事"]),
    ("f-w", "AIの答えでの表示", ["過去3か月で 17回・クリック 0回"]),
], numbered=False)

# ---- 「Google以外の検索のAI」(問屋と、そこから仕入れるお店)
pair_fig("bing-ai-search-analogy", "検索のしくみを問屋とお店にたとえた対応表:問屋は検索の索引を自分で持つ会社(Google・Bing・Brave)、問屋の倉庫の在庫は索引に登録されたページ、仕入れて売るお店は利用者が使う検索サービス(Yahoo!検索・DuckDuckGo・ChatGPTなど)、店員さんのおすすめの説明はAIの答え、商品はあなたのページ、入荷の連絡はサイトマップやIndexNow", "問屋とお店では", "検索では", [
    ("問屋", "(品物を集めて卸す)", "索引を持つ会社", "Google・Bing・Brave"),
    ("問屋の倉庫の在庫", "", "索引に登録された", "ページ"),
    ("仕入れて売るお店", "", "検索サービス", "Yahoo!・DuckDuckGo など"),
    ("店員さんの", "おすすめの説明", "AIの答え", "(出典リンクつき)"),
    ("あなたの商品", "", "あなたのページ", ""),
    ("「入荷しました」", "の連絡", "サイトマップ・", "IndexNow"),
])
cards_fig("bing-ai-search-supply", "検索サービスがどこの索引を使っているか(2026年12月時点の公式の説明):Googleの索引はGoogle検索とYahoo!検索(2010年にGoogleの検索エンジンの採用を発表)、Bingの索引はBing・Copilot、DuckDuckGo(リンクの大部分)、ChatGPT検索(外部の検索サービスの例としてBing)、Braveは自前の索引。自前のボットで読みに来るAIもある(OAI-SearchBot・PerplexityBot・DuckAssistBot)", [
    ("f-b", "Google の索引から", ["Google 検索・AIモード", "Yahoo!検索(ウェブ検索の結果)"]),
    ("f-o", "Bing の索引から", ["Bing・Copilot(AIモード)", "DuckDuckGo(リンクの大部分)", "ChatGPT 検索(検索の提供元の例が Bing)"]),
    ("f-p", "自前の索引", ["Brave Search・Ask Brave"]),
    ("f-w", "自前のボットでも読みに来る", ["OAI-SearchBot(ChatGPT)・PerplexityBot", "DuckAssistBot(DuckDuckGo の AI の答え)"]),
], numbered=False, gap=8)
steps_fig("bing-ai-search-steps", "Google以外の検索とAIに見つけてもらう手順:1 Bing Webmaster ToolsにSearch Consoleから取り込んで登録、2 サイトマップを送る、3 IndexNowで更新を知らせる、4 robots.txtでBingbot・OAI-SearchBot・DuckAssistBot・PerplexityBotを止めていないか確かめる、5 AI PerformanceとGA4で月1回数える", [
    ("f-o", "Bing Webmaster Tools に登録", ["Search Console から取り込むと確認が自動"]),
    ("f-b", "サイトマップを送る", ["Search Console のものも自動で取り込まれる"]),
    ("f-b", "IndexNow で更新を知らせる", ["Bing・Yandex など参加先すべてに届く"]),
    ("f-p", "ボットを止めていないか確かめる", ["Bingbot・OAI-SearchBot・DuckAssistBot", "PerplexityBot"]),
    ("f-g", "月1回、数える", ["AI Performance の引用回数と GA4 の参照元"]),
])
cards_fig("bing-ai-search-traffic", "当サイト運営の6サイトに検索から来た訪問の内訳(2026年9月5日〜12月3日、GA4):全体はGoogle 62%、Yahoo! 32%、Bing 6%、その他0.4%。パソコンではBingが23%、スマホでは1%未満", [
    ("f-b", "全体 3,873回", ["Google 2,413(62%)・Yahoo! 1,228(32%)", "Bing 215(6%)・その他 17"]),
    ("f-o", "パソコン 849回", ["Google 441・Yahoo! 210", "Bing 195(23%)"]),
    ("f-p", "スマホ 2,963回", ["Google 1,932・Yahoo! 997", "Bing 20(1%未満)"]),
], numbered=False, gap=8)

# ---- 「Search Console で AI のクリック数」(地元ラジオのおすすめコーナー)
pair_fig("gsc-ai-clicks-analogy", "Search Consoleの生成AIレポートを地元ラジオのおすすめコーナーにたとえた対応表:リスナーの相談はAIへの質問、パーソナリティがお店を紹介した回数は表示回数、ラジオで聞いて来たお客さんはクリック数、相談のテーマ別のまとめはクエリグループ、そのテーマでうちが紹介された割合は表示シェア、お店とSNSの合計はプロパティグループ", "ラジオのコーナーでは", "Search Consoleでは", [
    ("リスナーの相談", "(1通ずつは非公開)", "AIへの質問", "(1つずつは見せない)"),
    ("お店が紹介された", "回数", "表示回数", "(前からあった)"),
    ("「ラジオで聞いて", "来ました」の人", "クリック数・CTR", "12月から追加"),
    ("相談のテーマ別", "ランチ・子連れ…", "クエリグループ", "上位・増加・減少"),
    ("そのテーマで", "うちが出た割合", "表示シェア", "20%きざみで表示"),
    ("お店+SNSの", "合計の紹介回数", "プロパティグループ", "サイト+YouTubeなど"),
])
steps_fig("gsc-ai-clicks-steps", "生成AIレポートを使う手順:1 今日の数字を保存する(過去3か月のクリック・表示・CTRとページの表)、2 CTRが高いページと低いページを分ける、3 月1回インサイトのクエリグループと表示シェアを見る、4 シェアが低い大事なテーマのページを直すか新しく作る、5 3か月後に比較モードで前と後をくらべる", [
    ("f-o", "今日の数字を保存する", ["生成AIレポートの過去3か月を", "エクスポート(日付とページの表)"]),
    ("f-b", "CTRが高い・低いページを分ける", ["高いページの共通点をさがす"]),
    ("f-b", "月1回、インサイトを見る", ["クエリグループ(増加・減少)", "と表示シェア"]),
    ("f-p", "大事なテーマの弱いところを直す", ["シェアが低い → 既存ページを直すか", "新しいページを作る"]),
    ("f-g", "3か月後にくらべる", ["比較モードで前の期間と並べる"]),
])

# ---- 「AI検索の会話で選ばれる方法」(ご近所の物知りさん)
pair_fig("ai-search-conversation-analogy", "AI検索をご近所の物知りさんにたとえた対応表:物知りさんはGoogleのAI、「いい歯医者さんない?」と聞く人は検索する人、歯医者さんのホームページはあなたのサイト、待合室の写真や院長の動画は画像・動画、町内会や口コミでの評判はSNS・動画サイト・掲示板、行きつけとして覚えているのはお気に入り", "ご近所では", "AI検索では", [
    ("物知りさん", "(聞かれたら答える)", "Google の AI", "AIモード・AIによる概要"),
    ("「いい歯医者さん", "ない?」と聞く人", "検索する人", "(長い質問・続けて質問)"),
    ("歯医者さんの", "ホームページ・張り紙", "あなたのサイト", ""),
    ("待合室の写真・", "院長の紹介動画", "ページの画像・動画", ""),
    ("町内会や", "口コミでの評判", "SNS・動画サイト・", "掲示板・口コミ"),
    ("「行きつけ」と", "覚えてもらう", "お気に入り", "(Favorites)"),
])
cards_fig("ai-search-conversation-five", "GoogleがAI検索の会話で選ばれるために挙げた5つ(2026年12月1日、海外メディアの報道で確認)と、サイト運営者がやること:1 自分にしかない経験と知識を書く、2 画像や動画を本文にそえる、3 SNSや動画サイトで発信してSearch Consoleにつなぐ、4 掲示板や口コミの会話に正直に加わる、5 お気に入りなどで読者とつながる", [
    ("f-b", "自分にしかない経験・知識を書く", ["どこにでもある説明はAIが自分で書ける", "→ 試した結果・自社の数字・失敗談を足す"]),
    ("f-b", "画像・動画を本文にそえる", ["写真や動画で探す人が増えている", "→ 自分で撮った画面や写真を手順ごとに"]),
    ("f-p", "SNS・動画サイトでも発信する", ["YouTube・Instagram・TikTok・X", "→ Search Console に登録して数字を見る"]),
    ("f-p", "会話に正直に加わる", ["掲示板・口コミ・ブログのコメント", "→ お金で頼んだほめ言葉は逆効果"]),
    ("f-g", "読者とつながる", ["お気に入り(Favorites)のボタン", "→ リンク1本で置ける"]),
])
steps_fig("ai-search-conversation-steps", "サイト運営者がやる順番:今日はSearch Consoleで生成AIの設定と生成AIレポートを確かめる、今週はお気に入りボタンを置きSNSの登録をする、今月はよく見られる記事に一次情報と画像を足す、3か月ごとにクエリグループと表示シェアで効果を見る", [
    ("f-o", "今日(30分)", ["生成AIの設定が「含める」か確かめる", "生成AIレポートの表示・クリックを記録"]),
    ("f-b", "今週", ["お気に入りのボタン(リンク)を置く", "SNS・YouTube を Search Console に登録"]),
    ("f-p", "今月", ["表示の多い記事5本に一次情報と画像を足す", "質問の形の検索語に1〜2文目で答える"]),
    ("f-g", "3か月ごと", ["クエリグループと表示シェアの帯を見る", "伸びたテーマを深め、弱いテーマを直す"]),
])

# ---- robots.txt が読めないときの Google の動き(お店の入口の張り紙:robots.txt の記事と同じたとえ)
pair_fig("robots-error-analogy", "robots.txtのエラー時の扱いを、お店の入口の張り紙にたとえた対応表:お店はあなたのサイト、入口の張り紙はrobots.txt、取材の係の人はGooglebot、張り紙がない(404)はルールなしで入ってよい、入口が混んで張り紙が読めない(5xx・429)はいったん入らずに待つ、前に写したメモはキャッシュ、お店までの道がふさがっている(DNS・接続エラー)は直るまで来ない", "お店では", "Googleでは", [
    ("お店", "", "あなたのサイト", ""),
    ("入口の張り紙", "(入ってよい場所の案内)", "robots.txt", ""),
    ("取材の係の人", "", "Googlebot", "(Google のプログラム)"),
    ("張り紙がない", "→ 自由に入ってよい", "404 など", "→ 制限なしで巡回"),
    ("混んでいて読めない", "→ いったん入らず待つ", "5xx・429", "→ 巡回を止める"),
    ("前に写したメモ", "", "キャッシュ", "(前に読めた中身)"),
    ("お店までの道が", "ふさがっている", "DNS・接続エラー", "→ 直るまで止まる"),
])
cards_fig("robots-error-cases", "robots.txtを取りに来たときの返事ごとのGoogleの動き(Google検索セントラル、2026年12月4日更新):200は中身のとおりに従う、404など429以外の4xxはrobots.txtがないものとして制限なしで巡回、5xxと429は最初の12時間は巡回を止め、その後は最大30日まで前に読めたキャッシュに従い、キャッシュがなければ止めたまま、DNSや接続のエラーは直るまで巡回を止め、キャッシュも使わない", [
    ("f-g", "200(読めた)", ["書いてあるとおりに従う"]),
    ("f-b", "404・410・403など(429以外の4xx)", ["robots.txt がないものとして扱う", "→ 制限なしで巡回する"]),
    ("f-p", "5xx・429(サーバーの不調・混雑)", ["最初の12時間はサイトの巡回を止める", "その後は最大30日、前に読めた中身に従う", "前の中身がなければ止めたまま"]),
    ("f-p", "DNS・タイムアウト・接続が切れる", ["直るまでサイトの巡回を止める", "前に読めた中身は、ふつう使わない"]),
], numbered=False)
steps_fig("robots-error-steps", "サイト運営者がやる順番:今日はSearch Consoleの設定からrobots.txtレポートで全部のホストが取得済みか見る、次にクロールの統計情報のホストのステータスを見る、今週はファイアウォールやボット対策がGooglebotのrobots.txtに429や503を返していないか確かめる、メンテナンスで503を返すのは1〜2日以内にし、サーバーやDNSを切りかえた日はホストのステータスを見る、毎月ホストのステータスを見る", [
    ("f-o", "今日(10分)", ["設定 → robots.txt で", "全部のホストが「取得済み」か見る"]),
    ("f-o", "今日(つづき)", ["設定 → クロールの統計情報 →", "ホストのステータスが緑か見る"]),
    ("f-b", "今週", ["ボット対策・アクセス制限が", "robots.txt に 429・503 を返さないか"]),
    ("f-p", "メンテナンス・引っ越しのとき", ["503 で止めるのは1〜2日以内", "切りかえた日はホストのステータスを見る"]),
    ("f-g", "毎月", ["ホストのステータスと", "robots.txt レポートを見る"]),
])

# ---- AIモードの公式サイトのカード(タクシーで店の名前を言う)
pair_fig("ai-mode-site-card-analogy", "AIモードの公式サイトのカードを、タクシーにたとえた対応表:タクシーの運転手はAIモード、乗ってきたお客さんは検索する人、「ユニクロまで」と店の名前だけ言うのは社名だけの検索、説明せずにお店の前まで連れて行くのは公式サイトのカード、お店の看板はサイト名とファビコン、入口の案内板はサイトリンク、名前を知らない店や同じ名前が多い店では運転手が質問や説明を始めるのは、カードが出ずに文章の答えになること", "タクシーでは", "AIモードでは", [
    ("運転手", "", "AIモード", ""),
    ("「ユニクロまで」と", "店の名前だけ言う", "社名・サイト名だけで", "検索する"),
    ("説明せずに", "店の前まで連れて行く", "公式サイトのカード", "(12月4日から)"),
    ("お店の看板", "", "サイト名・ファビコン", "(小さなアイコン)"),
    ("入口の案内板", "(売り場の案内)", "サイトリンク", "(ページへの近道)"),
    ("知らない店・同じ名前が多い", "→ 説明や質問を始める", "カードが出ず", "文章の答えになる"),
])
steps_fig("ai-mode-site-card-steps", "サイト運営者がやる順番:今日は自社の名前でふつうの検索とAIモードを調べてカードが出るか、サイト名とファビコンが正しいかを記録する、今週はWebSiteの構造化データのnameとalternateName、ファビコンをPNGなどで置き、トップページの再クロールをリクエストする、今月はサイトリンクに出てほしいページのタイトルとメニューの言葉をそろえ、紛らわしい名前ならGoogleビジネスプロフィールやSNSで同じ名前を使う、毎月Search Consoleで社名の検索語の表示とクリックを見る", [
    ("f-o", "今日(15分)", ["社名で「すべて」と「AIモード」を検索", "カードの有無・サイト名・アイコンを記録"]),
    ("f-b", "今週", ["トップページのサイト名の設定を見直す", "アイコンを PNG でも置き、再クロールを依頼"]),
    ("f-p", "今月", ["メニューの言葉とページのタイトルをそろえる", "社名をSNS・プロフィールでも同じ表記に"]),
    ("f-g", "毎月", ["Search Console で社名の検索語を見る", "カードが出たか、もう一度検索して記録"]),
])

# ---- 2026年12月スパムアップデート(迷惑メールフィルター:スパムアップデートと同じたとえ)
cards_fig("spam-updates-2026", "2026年のスパムアップデート5回とかかった時間(米国時間、Google検索ステータス ダッシュボードの履歴。3月・6月・8月の時間は海外メディアの集計):3月24日〜25日は約20時間、6月24日〜26日は約2日、8月18日〜21日は約2日16時間、9月24日〜10月8日は約13日16時間、12月8日〜9日は約1日4時間", [
    ("f-w", "3月24日〜25日", ["約20時間で完了"]),
    ("f-w", "6月24日〜26日", ["約2日で完了"]),
    ("f-w", "8月18日〜21日", ["約2日16時間で完了"]),
    ("f-o", "9月24日〜10月8日", ["約13日16時間(いちばん長い)"]),
    ("f-p", "12月8日〜9日(今回)", ["約1日4時間で完了", "予告の「最長1週間」よりずっと早い"]),
])
steps_fig("spam-update-dec-2026-check", "アクセスが減ったときに原因を見分ける順番:まず日別のグラフで減り始めた日を見る、12月8日から9日に段差があればスパムアップデートを疑い、手動による対策とセキュリティの問題を見る、12月のコアアップデートが始まってから減ったならコアアップデートの記事の手順へ、どちらの期間でもない日なら技術的な問題(インデックス・サーバー・タグ)を先に疑う", [
    ("f-o", "日別のグラフで「減り始めた日」を見る", ["検索パフォーマンス → 期間を3か月", "→ グラフの段差の日をさがす"]),
    ("f-p", "12月8日〜9日に段差がある", ["スパムの疑い → 手動による対策と", "セキュリティの問題を見て、ページを点検"]),
    ("f-b", "コアアップデートの期間に段差がある", ["12月コアアップデートの記事の手順へ", "(始まりは当日に発表)"]),
    ("f-w", "どちらの期間でもない", ["インデックス・サーバー・計測の", "問題を先にうたがう"]),
], numbered=True)

# ---- 12月スパムアップデート:AIO対策の線引き
cards_fig("aio-tactics-ok-ng", "AIO対策の施策の線引き(Googleの公式の文書と当サイトの考え、2026年12月13日時点):OKは冒頭で答える・一次情報や数字に出典・AIで下書きして事実確認、不要だが問題ないのはllms.txtや記事を細かく分けること、注意は自社を1位にした比較記事・お金を払って名前を載せてもらう、NGは見えない文字でAIに命令する・質問の言いかえごとにページを量産・期限切れドメインの再利用・戻るボタンの乗っ取り", [
    ("f-g", "OK(ふつうの練習)", ["冒頭で答える・数字に出典と日付", "AIで下書き → 事実確認・一次情報を足す"]),
    ("f-b", "なくてよい(害もない)", ["llms.txt・AI用の別ファイル", "記事を細かく切り分ける(チャンク化)"]),
    ("f-o", "注意(書き方しだい)", ["自社を1位にした「おすすめ○選」", "お金を払って名前・リンクを載せてもらう"]),
    ("f-p", "NG(禁止成分)", ["見えない文字でAIに命令する", "言いかえごとにページを量産する", "期限切れドメインの再利用・戻る乗っ取り"]),
], numbered=False)

# ---- 2026年12月 検索品質評価ガイドラインの更新(お店紹介アプリの覆面調査員のマニュアル)
pair_fig("rater-guidelines-analogy", "検索品質評価ガイドラインを、お店紹介アプリの覆面調査員のマニュアルにたとえた対応表:お店紹介アプリはGoogle検索、アプリが出すおすすめの並びは検索結果の順位、紹介されるお店はあなたのページ、覆面調査員は検索品質評価者、調査員が持つ採点マニュアルは検索品質評価ガイドライン、調査員の点数はアプリの並べ方がうまくいっているかの確認に使い、お店の順番を直接は決めないのは、評価が順位に直接使われないこと、古い商品に新しい日付シールを貼り直すのは古い記事の日付だけ新しくすること、今夜・静か・犬OK・家庭料理のように条件を全部言う注文は条件がいくつも入った検索", "お店紹介アプリでは", "Google検索では", [
    ("お店紹介アプリ", "", "Google 検索", ""),
    ("紹介されるお店", "", "あなたのページ", ""),
    ("覆面調査員", "", "検索品質評価者", "(世界中の評価担当の人)"),
    ("採点マニュアル", "", "品質評価ガイドライン", "(今回 12月10日版に)"),
    ("点数はアプリの確認用", "店の順番は直接決めない", "評価は順位に", "直接は使われない"),
    ("古い商品に", "新しい日付シールを貼る", "古い記事の日付だけ", "新しくする(低評価)"),
    ("「今夜・静か・犬OK」と", "条件を全部言う注文", "条件がいくつも入った", "検索(マルチパート)"),
])
cards_fig("rater-guidelines-dec-2026-changes", "2026年12月10日版の検索品質評価ガイドラインで増えた3つ:古い中身のページの見方(古くても目的を果たし、古いと分かるようにしていれば高評価になれる。古い医療情報を今の常識のように見せる、日付をごまかすのは低評価)、少し誤解させる中身は低評価(大げさな商品ページなど)、条件がいくつも入った検索の見方(全部の条件を満たすか)と、強い目的が2つある検索で使う新しい評価HM+", [
    ("f-o", "① 古い中身のページの見方(9.4)", ["古くても「古い」と分かれば高評価になれる", "日付のごまかし・古い医療情報は低評価"]),
    ("f-p", "② 少し誤解させる中身は「低」(5.2.3)", ["害はなくても大げさな説明は低評価", "例:効果を言いすぎた商品ページ"]),
    ("f-b", "③ 条件がいくつも入った検索(12.7.6)", ["全部の条件を満たす1つの答えをさがす", "目的が2つある検索には新しい評価 HM+"]),
], numbered=False)
steps_fig("rater-guidelines-steps", "サイト運営者がやる順番:今日は記事に公開日と更新日が見えるか、構造化データの日付と合っているかを見る、今週はアクセスの多い記事から古い数字・料金・画面がないか点検し、直したら更新日を上げ、直していない記事の日付は上げない、今月は条件がいくつも入った質問の検索語をSearch Consoleで探し、全部の条件に答える段落や表を足す、12月コアアップデートが終わったら前後の順位をくらべる", [
    ("f-o", "今日(15分)", ["公開日・更新日が記事に見えているか", "見える日付と構造化データの日付が同じか"]),
    ("f-b", "今週", ["人気の10本の古い数字・料金・画面を直す", "直した記事だけ更新日を上げる"]),
    ("f-p", "今月", ["条件がいくつも入った検索語をさがす", "全部の条件に1か所で答える表・段落を足す"]),
    ("f-g", "12月コアアップデートの後", ["完了から1週間以上たってから", "直したページの順位を前後でくらべる"]),
])

# ---- 2026年12月 Search Console API で生成AIの数字(お店のレジの売上の内訳と会計ソフトへの自動連携)
pair_fig("gsc-api-ai-analogy", "Search Console APIの生成AIの数字を、お店のレジの売上と会計ソフトへの自動連携にたとえた対応表:レジはSearch Console、1日の売上の合計は検索全体の数字、そのうち電子マネー払いの分は生成AI機能の分、レジの画面で見て手で書き写すのは画面からのエクスポート、会計ソフトへの自動連携はAPI、日別・担当者別の集計は日・ページ・国・デバイス別、レシート1枚ずつの中身は検索語ごとで、AIの分では渡されない", "お店のレジでは", "Search Consoleでは", [
    ("レジ", "", "Search Console", ""),
    ("1日の売上の合計", "", "検索全体の数字", "(scope=overall)"),
    ("そのうち", "電子マネー払いの分", "AIの答えの分", "(scope=generativeAi)"),
    ("レジの画面を見て", "手で書き写す", "画面から", "エクスポート"),
    ("会計ソフトへの", "自動連携(12月から)", "API", "(12月9日から)"),
    ("レシート1枚ずつの", "中身は渡さない", "AIの分は検索語ごと・", "平均掲載順位は出ない"),
])
cards_fig("gsc-api-ai-ratio", "ページごとに、検索全体の表示回数のうちAIの答えでの表示が何割かを出し、3つに分けてやることを決める:AIの割合が高いページは答えの形がAIに合っているので、同じ形をほかのページにまねる。表示は多いのにAIの割合が低いページは、冒頭の答えと見出しの問いを見直す。AIで表示されているのにクリックが0のページは、AIの答えだけで用が済んでいるので、ページでしか得られない中身を冒頭近くに出す", [
    ("f-g", "AIの割合が高いページ", ["答えの形がAIに合っている", "→ 同じ形(冒頭の答え・表)をほかにまねる"]),
    ("f-o", "表示は多いのに、AIの割合が低い", ["人の検索では見られている", "→ 冒頭の答えと、問いの見出しを見直す"]),
    ("f-p", "AIで表示されるのにクリック0", ["AIの答えだけで用が済んでいる", "→ ページでしか得られない中身を上に出す"]),
], numbered=False)
steps_fig("gsc-api-ai-steps", "Search ConsoleのAIの数字を使う順番:今日は生成AIレポートとふつうの検索パフォーマンスを同じ期間・ページ別でエクスポートする、今週はページごとにAIの割合を出して3つに分ける、毎月は同じ日に同じ手順で取り直すか、APIで自動にする、3か月後は直したページの割合が上がったかをくらべる", [
    ("f-o", "今日(20分)", ["生成AIレポートと検索パフォーマンスを", "同じ期間・ページ別でエクスポート"]),
    ("f-b", "今週", ["ページごとに「AIの割合」を出して", "3つに分け、直すページを決める"]),
    ("f-p", "毎月", ["同じ日に同じ手順で取り直す", "(手間ならAPIで自動に)"]),
    ("f-g", "3か月後", ["直したページの割合と", "クリックが増えたかをくらべる"]),
])

# ---- 2026年12月 Gemini エージェント(ホテルのコンシェルジュ)
pair_fig("gemini-agent-analogy", "新しいGeminiエージェントをホテルのコンシェルジュにたとえた対応表:泊まっているお客さんは利用者、コンシェルジュはGeminiエージェント、朝に今日の予定と注意を伝えるのは毎朝のまとめ、お店に電話して空きや値段を聞くのはお店への自動の電話、予約や支払いの前にお客さんに確かめるのは購入や送信の前の確認、コンシェルジュが見るお店の案内やパンフレットはGoogleビジネスプロフィールや商品ページ、お店の側はあなたの会社", "ホテルのコンシェルジュでは", "Gemini エージェントでは", [
    ("泊まっているお客さん", "", "利用者", ""),
    ("コンシェルジュ", "", "Gemini エージェント", "(Agent タブ)"),
    ("朝に「今日の予定と", "気をつけること」を伝える", "毎朝のまとめ", "(メール・カレンダーから)"),
    ("お店に電話して", "空き・値段を聞く", "お店への自動の電話", "(米・加・豪・NZ のみ)"),
    ("予約・支払いの前に", "お客さんに確かめる", "購入・送信の前に", "ワンタップで確認"),
    ("コンシェルジュが見る", "お店の案内", "ビジネスプロフィール・", "商品ページ"),
])
cards_fig("gemini-agent-shop-checks", "Geminiエージェントのようなお使いAIに備えて、お店・会社がやる4つ:ビジネスプロフィールの営業時間・電話・サービス・価格を正しくする、電話でAIに聞かれても答えられるよう値段・空き・納期を手元にまとめる、商品ページに価格と在庫を文字で書きMerchant Centerにも登録する、ログインと購入の画面をパスワード管理ツールで入力できるふつうの作りにする", [
    ("f-o", "ビジネスプロフィールを正しく", ["営業時間・電話番号・サービス・価格", "AIが電話する前に最初に見る場所"]),
    ("f-b", "電話で聞かれる3つを手元に", ["値段・空き(在庫)・納期", "人でもAIでも同じ答えを返せるように"]),
    ("f-p", "商品ページに価格と在庫を文字で", ["画像の中だけに書かない", "Merchant Center にも登録する"]),
    ("f-g", "ログイン・購入画面をふつうの作りに", ["パスワード管理ツールで入力できる形", "確認ボタンの意味がはっきり読める"]),
], numbered=False)

# ---- 2026年12月 ページの量産(年賀状)
pair_fig("programmatic-analogy", "テンプレートでページを量産することを、年賀状にたとえた対応表:年賀状を受け取る相手は検索する人、印刷した決まり文句はどのページも同じテンプレートの部分、宛名だけ差し替えるのは地名や商品名だけ差し替えたページ、名簿を3冊集めて宛名を増やすのは公開データを組み合わせてページを増やすこと、決まり文句をAIで毎回言い換えるのはページごとにAIの解説文を足すこと、その相手にだけ書く手書きの一言は、そのページにしかない答え", "年賀状では", "検索では", [
    ("受け取る相手", "", "検索する人", ""),
    ("印刷した決まり文句", "", "テンプレートの部分", "(どのページも同じ)"),
    ("宛名だけ差し替え", "", "地名・商品名だけ", "差し替えたページ"),
    ("名簿を3冊集めて", "宛名を増やす", "公開データを組み合わせ", "ページを増やす"),
    ("決まり文句をAIで", "毎回言い換える", "ページごとに", "AIの解説文を足す"),
    ("その人にだけ書く", "手書きの一言", "そのページだけの答え", "(市の決まり・実測値)"),
])
cards_fig("programmatic-judge", "テンプレートで作ったページの判断のめやす(Googleのスパムポリシーと、当サイト運営者の実測からの考え):載りやすいのは地名ごとにその地域にしかない答えがあるページ、気をつけたいのは公開データの一覧だけのページ、載りにくいのは地名や商品名だけ差し替えたページやAIの言い換え文を足しただけのページ、ルール違反になるのは順位を上げるために価値のないページを大量に作ること", [
    ("f-g", "載りやすい", ["地名ごとに、その地域にしかない答えがある", "例:市ごとの決まり・料金・実際の写真"]),
    ("f-o", "気をつけたい", ["公開データの一覧だけ", "ほかのサイトでも同じ表が見られる"]),
    ("f-p", "載りにくい", ["地名・商品名だけ差し替え", "AIの言い換え文を足しただけ"]),
    ("f-p", "ルール違反(スパムポリシー)", ["順位のために、価値を足さないページを大量に作る", "量を隠すために別のサイトに分ける"]),
], numbered=False)
steps_fig("programmatic-steps", "テンプレートのページを点検する順番:今日はSearch Consoleでページの種類ごとにインデックス登録と表示回数を見る、今週は名前隠しテストで中身を確かめて、弱い種類は統合かnoindexを決める、新しく作るときは10〜20ページで試して2〜4週間見てから増やす、毎月は同じ手順で取り直す", [
    ("f-o", "今日(20分)", ["Search Console で、ページの種類(フォルダ)ごとに", "登録の状態と、表示があったページの数を見る"]),
    ("f-b", "今週", ["「名前隠しテスト」で中身を確かめ、", "弱い種類は 足す・まとめる・noindex を決める"]),
    ("f-p", "新しく作るとき", ["まず10〜20ページだけ公開して", "2〜4週間ようすを見てから増やす"]),
    ("f-g", "毎月", ["同じ手順で取り直して、", "表示があったページの割合をくらべる"]),
])

# ---- AIモードが使えない・表示されない(スマホの新しい機能が自分のスマホにだけ来ない)
pair_fig("ai-mode-missing-analogy", "AIモードが使えない原因を、スマホの新しい機能が自分のスマホにだけ来ないことにたとえた対応表:新しい機能は国や言語ごとに順番に配られるのは、AIモードの国・言語ごとの提供、古いOSのままだと出ないのは、Googleアプリやブラウザが古いこと、アイコンの場所が変わって見つからないのは、AIモードのタブの位置、子どものスマホは保護者が制限するのは、子ども用アカウントや年齢の条件、会社支給のスマホは管理者が設定するのは、会社・学校のアカウント", "スマホの新機能では", "AIモードでは", [
    ("国・言語ごとに", "順番に配られる", "国・言語ごとに", "提供(日本語は対応)"),
    ("古いOSのままだと", "出てこない", "Googleアプリ・", "ブラウザが古い"),
    ("アイコンの場所が", "変わって見つからない", "タブの位置が", "変わった(左はし)"),
    ("子どものスマホは", "保護者が制限", "子ども用アカウント・", "年齢の条件"),
    ("会社支給のスマホは", "管理者が設定", "会社・学校の", "アカウント"),
])
steps_fig("ai-mode-missing-steps", "AIモードが使えないときに確かめる順番:1 google.com/ai を直接開く、2 GoogleアプリとChromeを最新にする、3 個人のGoogleアカウントに切り替えるかシークレットウィンドウで試す、4 子ども用・会社用のアカウントでないか確かめる、5 それでも出ないときは時間をおいてフィードバックを送る", [
    ("f-o", "google.com/ai を直接開く", ["ボタンが見つからないだけなら、これで開く"]),
    ("f-o", "アプリ・ブラウザを最新にする", ["Google アプリと Chrome を更新して開き直す"]),
    ("f-b", "別のアカウントで試す", ["個人のアカウントか、シークレットウィンドウ"]),
    ("f-b", "アカウントの種類を確かめる", ["子ども用(ファミリーリンク)・会社や学校用"]),
    ("f-g", "時間をおく・知らせる", ["数日おいて試し、出ないならフィードバック"]),
])
cards_fig("ai-mode-check-env", "サイト運営者がAIモードで自社の見え方を確かめるための環境の決め方:いつも同じ個人のアカウントとブラウザで見る、パソコンとスマホの両方で見る、決めた質問を月に1回同じ順で聞いて記録する、数はSearch Consoleの生成AIレポートで見る", [
    ("f-o", "同じアカウント・同じブラウザで", ["会社のアカウントで出ないなら、確認用の", "個人のアカウントを1つ決めておく"]),
    ("f-b", "パソコンとスマホの両方で", ["入口と画面がちがうので、両方で見る"]),
    ("f-p", "決めた質問を月1回、同じ順で", ["答えに自社が出たか・どのページかを記録"]),
    ("f-g", "数は Search Console で", ["生成 AI のレポートで表示回数を見る"]),
], numbered=False)

# ---- AIによる概要・AIモードを消す(スーパーの入口の特設コーナー)
pair_fig("ai-off-analogy", "AIによる概要を消す方法を、スーパーの入口の特設コーナーにたとえた対応表:入口の特設コーナーは検索結果のいちばん上のAIによる概要、お店の人に頼んでも撤去はできないのは、オフにする設定がないこと、特設コーナーを通らない通路を選ぶのは、ウェブのフィルタ、いつもその通路の入口から入るのは、ブラウザの検索エンジンに登録すること、自分から行かないと入らない別の売り場はAIモード", "スーパーでは", "Google 検索では", [
    ("入口の特設コーナー", "", "AIによる概要", "(結果のいちばん上)"),
    ("頼んでも撤去は", "してもらえない", "オフにする設定は", "ない(公式ヘルプ)"),
    ("特設コーナーを", "通らない通路", "「ウェブ」の", "フィルタ"),
    ("いつもその通路の", "入口から入る", "ブラウザの検索エンジン", "に登録しておく"),
    ("自分で行かないと", "入らない別の売り場", "AIモード", "(タブを押したときだけ)"),
])
cards_fig("ai-off-ways", "AIによる概要とAIモードを見ないための3つの方法:1回だけなら検索のあとにウェブを選ぶ、毎回ならChromeの検索エンジンにウェブの結果のURLを登録する、AIモードは押さなければ開かない、Search Labsの試験機能はLabsでオフにできる", [
    ("f-o", "1回だけ:「ウェブ」を選ぶ", ["検索したあと、もっと見る → ウェブ"]),
    ("f-b", "毎回:ブラウザに登録する", ["Chrome の検索エンジンに、ウェブの結果の", "URL を登録して、いつもの検索にする"]),
    ("f-p", "AIモード:押さなければ開かない", ["タブやボタンを押したときだけ開く"]),
    ("f-g", "試験中の機能:Labs でオフ", ["Search Labs で試している機能だけ"]),
], numbered=False)

# ---- AIタブ 2026-12-15: GPT-6.3 Astra(派遣会社から来るスタッフ)
pair_fig("astra-analogy", "GPT-6.3 Astraを派遣会社から来るスタッフにたとえた対応表:派遣会社はOpenAI、来てくれるスタッフはGPT-6.3 Astra、契約のプランはChatGPTのPlusやBusiness、録音を直接聞けるのは音声と動画を直接理解すること、1つの仕事に何時間も取り組むのは持続モード、時給は据え置きで来られる時間が3倍になったのはAPI料金が同じで利用枠が3倍、派遣会社が出した実技テストの点数はOpenAIが発表したベンチマーク", "派遣スタッフでは", "ChatGPT では", [
    ("派遣会社", "", "OpenAI", ""),
    ("来てくれるスタッフ", "", "GPT-6.3 Astra", "(新しいモデル)"),
    ("会議の録音を", "自分の耳で聞ける", "音声・動画を", "直接理解できる"),
    ("1つの仕事に", "何時間も取り組める", "持続モード", "(Codex・API)"),
    ("時給は同じで", "来られる時間が3倍", "API料金は同じ・", "利用枠は3倍"),
    ("派遣会社が出した", "実技テストの点数", "OpenAIが発表した", "ベンチマーク"),
])
steps_fig("astra-try-steps", "GPT-6.3 Astraを自社の仕事で試す順番:録音や動画を使う仕事を3つ選ぶ、個人情報やお客さんの声が入るものは会社のルールを先に確かめる、同じ材料と同じ頼み方で今の道具と結果をくらべる、時間とまちがいの数を記録して使うかどうか決める", [
    ("f-o", "録音・動画を使う仕事を3つ選ぶ", ["例:会議の録音・広告動画・接客の練習動画"]),
    ("f-p", "先に会社のルールを確かめる", ["お客さんの声・顔・個人情報が入るか", "契約プランのデータの扱い"]),
    ("f-b", "同じ材料・同じ頼み方でくらべる", ["今のやり方(人の手・前のモデル)と", "結果を横に並べる"]),
    ("f-g", "時間とまちがいを記録して決める", ["かかった分・直した数・費用", "よければ手順書にして続ける"]),
])

# ---- AIタブ 2026-12-15: YouTube広告からその場で買える(テレビショッピング)
pair_fig("ucp-tv-shopping", "YouTube広告のUCPチェックアウトをテレビショッピングにたとえた対応表:テレビショッピングの番組はYouTube広告、前は電話して住所とカード番号を伝えたのは別のタブでお店のサイトを開いて支払い情報を入れること、今はリモコンの購入ボタンを押すだけなのはGoogle Payでその場で買えること、番組が紹介する商品と在庫の一覧はMerchant Centerの商品データ、売っているのはテレビ局ではなくお店なのは販売元が小売のままであること、共通の注文用紙はUCP", "テレビショッピングでは", "YouTube 広告では", [
    ("通販番組", "(スマホ・テレビで見る)", "YouTube 広告", "(スマホ・テレビ)"),
    ("前:電話して住所と", "カード番号を伝える", "前:別のタブでお店の", "サイトを開いて入力"),
    ("今:リモコンの", "購入ボタンだけ", "今:Google Pay で", "その場で購入"),
    ("番組が紹介する", "商品と在庫の一覧", "Merchant Center の", "商品データ"),
    ("売り手はテレビ局で", "なく、お店のまま", "販売元は", "小売のまま"),
    ("どの局でも使える", "共通の注文用紙", "UCP", "(共通の決まり)"),
])
cards_fig("ucp-prepare", "日本の会社が今からできる準備:Merchant Centerの商品データの価格と在庫を毎日正しくする、商品ページに価格と在庫と送料を文字で書く、YouTube広告用に商品が伝わる短い動画を作っておく、米国で売っている会社はMerchant CenterやShopifyで対象かを確かめる", [
    ("f-o", "Merchant Center の商品データを正しく", ["価格・在庫・送料を毎日あわせる", "AIモード・Gemini でも同じデータを使う"]),
    ("f-b", "商品ページに価格・在庫を文字で", ["画像の中だけに書かない"]),
    ("f-p", "商品が伝わる短い動画を用意", ["縦・横の両方。最初の数秒で商品を見せる"]),
    ("f-g", "米国で売っている会社は今すぐ確認", ["Merchant Center の連携の画面や", "Shopify で対象かを確かめる"]),
], numbered=False)

# ---- AIタブ 2026-12-15: Pomelli(行きつけの美容院)
pair_fig("pomelli-analogy", "Pomelliを行きつけの美容院にたとえた対応表:美容師さんはPomelli、お客さんのカルテに髪質や好みを書くのはサイトを読んで色・字体・言葉づかいをまとめるビジネスDNA、持ちこむ写真はお店や商品の写真、髪型の提案は宣伝のアイデア、仕上がりは画像や縦長の宣伝動画、帰る前に鏡で確かめるのは公開前に色やロゴを確かめること", "行きつけの美容院では", "Pomelli では", [
    ("美容師さん", "", "Pomelli", "(Google Labs)"),
    ("カルテに髪質・", "好みを書いておく", "ビジネスDNA", "(色・字体・言葉づかい)"),
    ("見本の写真を", "持っていく", "お店・商品の", "写真を入れる"),
    ("「こんな髪型は?」", "と提案される", "宣伝のアイデアを", "出してくれる"),
    ("仕上がり", "", "画像・縦長の", "宣伝動画"),
    ("帰る前に鏡で", "確かめる", "公開前に色・ロゴ・", "文字を確かめる"),
])
steps_fig("pomelli-steps", "Pomelliで写真から宣伝動画を作る流れ:Googleアカウントでlabs.google.comのPomelliを開く、自社サイトのURLを入れてビジネスDNAを作る、店や商品の写真を3〜5枚入れて宣伝動画を作る、色・ロゴ・文字・商品の形がちがっていないか確かめる、ダウンロードしてSNSに出し反応を記録する", [
    ("f-o", "Pomelli を開く", ["labs.google.com/pomelli", "Google アカウント・18歳以上"]),
    ("f-b", "サイトのURLでビジネスDNAを作る", ["色・字体・言葉づかいを読みとる"]),
    ("f-p", "写真を入れて宣伝動画を作る", ["お店・仕事・商品の写真を数枚"]),
    ("f-g", "公開前に自分の目で確かめる", ["色・ロゴ・商品の形・文字(英語)"]),
    ("f-o", "SNSに出して反応を記録", ["いつもの投稿とくらべる"]),
])
# ---- AIがお店に電話してくる(社長の代わりに電話する秘書)
pair_fig("ai-call-secretary-analogy", "GoogleのAIがお店に電話することを、社長の代わりにお店に電話する秘書にたとえた対応表:社長は検索した利用者、秘書はGoogleのAI、最初に「〇〇社長の秘書です」と名のるのは「Googleの自動システムです」と名のること、社長に頼まれた質問だけを聞くのは料金・空き・在庫の質問、聞いた答えをメモで社長に渡すのはSMSやメールのまとめ、手帳やお店のサイトに書いてあれば電話しないのは、ビジネスプロフィールやMerchant Centerに情報があれば電話しないこと", "秘書では", "GoogleのAIでは", [
    ("社長", "", "検索した利用者", ""),
    ("社長の代わりに", "電話する秘書", "Google の AI", "(自動の電話)"),
    ("「〇〇の秘書です」", "と最初に名のる", "「Google の自動", "システムです」"),
    ("頼まれたことだけ", "聞く", "料金・空き・在庫・", "待ち時間"),
    ("答えをメモにして", "社長に渡す", "まとめを SMS・", "メールで届ける"),
    ("資料に書いてあれば", "電話しない", "公開された情報が", "あれば使う"),
])
steps_fig("ai-call-flow", "GoogleのAIがお店に電話する流れ:1 利用者が近くのお店を検索してAIに確認してもらうボタンを押す、2 何を聞くかの質問に答える、3 GoogleのAIが近くの何軒かに電話する、4 お店の人が電話で答える、5 まとめがSMSやメールで利用者に届く、6 利用者がお店を選んで予約や来店をする", [
    ("f-w", "利用者が検索する", ["「近くのトリミング 料金」など", "→「AIに確認してもらう」を押す"]),
    ("f-w", "聞きたいことを選ぶ", ["犬の大きさ・メニュー・希望の日など"]),
    ("f-b", "Google の AI が電話する", ["近くの何軒かに、順番に"]),
    ("f-o", "お店の人が答える", ["料金・空き・在庫を口で答える"]),
    ("f-b", "まとめが届く", ["利用者のスマホに SMS・メールで"]),
    ("f-g", "利用者が選ぶ", ["予約・来店するお店を自分で決める"]),
])
f = Fig("ai-call-dialog", "AIからの電話の会話の例(日本語訳):AIが最初にGoogleの自動システムで、お客様の代わりに電話していて、録音すると名のり、料金と空きを質問し、お店の人が答えると、お客様に伝えますと言って切る。2018年のGoogle Duplexの実際の通話の記録と、Googleの説明をもとに当サイトが作った例")
f.text(16, 22, "会話の例(日本語訳・トリミングのお店)", "f-t2")
lines = [
    ("ai", ["もしもし。Google の自動システムです。", "お客様の代わりにお電話しています。", "この通話は録音されます。"]),
    ("shop", ["はい、〇〇トリミングです。"]),
    ("ai", ["小型犬のシャンプーとカットは", "いくらですか?"]),
    ("shop", ["トイプードルなら", "6,600円からです。"]),
    ("ai", ["今週の土曜日の午後は", "空いていますか?"]),
    ("shop", ["3時なら空いています。"]),
    ("ai", ["ありがとうございます。", "お客様にお伝えします。"]),
]
y = 36
for who, ls in lines:
    h = 30 + 18*len(ls)
    if who == "ai":
        x, w, cls, name = 16, 262, "f-b", "Google の AI"
    else:
        x, w, cls, name = W-16-230, 230, "f-o", "お店の人"
    f.box(x, y, w, h, cls)
    f.text(x+12, y+18, name, "f-l")
    for i, ln in enumerate(ls):
        f.text(x+12, y+38+18*i, ln, "f-s2")
    y += h + 8
f.text(16, y+12, "※料金などは説明のための例です", "f-l")
f.h = y + 16
f.save()
pair_fig("ai-call-volume", "AIからの電話が増える理由と、Googleが決めている増えすぎないしくみのくらべ:増える理由は、1人の検索で何軒にも電話がいくこと、電話が苦手な人も頼めること、Google以外のAI(MetaのMuseなど)もかけてくること。増えすぎないしくみは、同じ情報で何度もかけない、深夜・早朝はかけない、Merchant Centerやプロフィールに情報があればそれを使うこと", "増える理由", "増えすぎないしくみ", [
    ("1人の検索で", "何軒にも電話", "同じ情報で", "何度もかけない"),
    ("電話が苦手な人も", "気軽に頼める", "深夜・早朝は", "かけない"),
    ("Google 以外の AI も", "かけてくる", "公開された情報が", "あればそれを使う"),
], sep="vs")
cards_fig("ai-call-shop-ways", "AIからの電話にお店が備える4つの方法:1 そもそも電話させない(料金・空き・営業時間をプロフィールとサイトに書く)、2 人が受ける(答えのメモを電話のそばに)、3 AI受付で受ける(ほかの会社のサービス)、4 断る(ビジネスプロフィールの詳細設定でオフ)", [
    ("f-g", "そもそも電話させない(いちばん効く)", ["料金・空き・営業時間をプロフィールと", "サイトに書く/在庫は Merchant Center"]),
    ("f-o", "人が受ける", ["よく聞かれる答えのメモを電話のそばに", "AIと名のられても切らずに答える"]),
    ("f-b", "AI受付で受ける", ["ほかの会社の AI 電話受付サービス", "(Google はお店向けを出していない)"]),
    ("f-p", "断る", ["ビジネスプロフィールの「詳細設定」で", "オフ(予約や問い合わせも減る)"]),
])
pair_fig("agent-vs-ucp", "GeminiエージェントとUCPのちがい:Geminiエージェントはお客さんの代わりに探して比べて頼む代理人で、Googleが用意する。UCPはお店の側の注文と支払いの窓口の決まりで、お店が対応する(多くはShopifyなどのカートの会社が対応)。代理人が電話で聞くのが自動の電話、決まった窓口で注文するのがUCP", "Gemini エージェント", "UCP", [
    ("お客さんの", "代理人(秘書)", "お店の注文窓口の", "決まり(注文票)"),
    ("探す・比べる・", "電話する・頼む", "商品・在庫・価格を渡し", "注文と支払いを受ける"),
    ("用意するのは", "Google", "対応するのは", "お店(カートの会社)"),
    ("日本は", "まだ使えない", "日本のお店は", "まだ対象外"),
], lcls="f-b", rcls="f-o", sep="vs")

# ---- AIエージェントで会社を動かす3本(ai/build-ai-agent-employee・ai/ai-agent-organization・ai/run-company-with-ai-agents)
pair_fig("ae-housekeeper-analogy", "AIエージェント(AI社員)を家事代行さんにたとえた対応表:頼むことのメモは指示書、家のどこに何があるかは資料、合鍵と入っていい部屋は道具とつなぐ先(権限)、高い買い物の前の電話は人の承認、帰る前の報告メモは作業の記録", "家事代行さん", "AIエージェント", [
    ("頼むことの", "メモ", "指示書", "(役わり・手順・できあがり)"),
    ("どこに何が", "あるかの説明", "資料", "(マニュアル・過去の例)"),
    ("合鍵と", "入っていい部屋", "道具とつなぐ先", "(使っていい範囲=権限)"),
    ("「高い買い物は", "先に電話して」", "人の承認", "(送る・払う前に止まる)"),
    ("帰る前の", "報告メモ", "作業の記録", "(何をしたかの報告)"),
])
pair_fig("ae-chat-vs-agent", "ふつうのチャットAIとAIエージェントのくらべ:チャットAIは聞かれたら答えるだけで、人が毎回コピーして貼り、1回で終わる。AIエージェントは目的を渡すと手順を考えて進め、道具を使って自分で操作し、決まった時間に自分で動く", "チャットAI", "AIエージェント", [
    ("聞かれたら", "答える", "目的を渡すと", "手順を考えて進める"),
    ("人が毎回", "コピーして貼る", "道具を使って", "自分で読む・書く"),
    ("1回の会話で", "終わる", "決まった時間に", "自分で動く"),
    ("まちがえても", "人が使わなければ無害", "まちがえると", "そのまま実行される"),
], lcls="f-w", rcls="f-b", sep="vs")
steps_fig("ae-five-steps", "AIエージェント(AI社員)を作る5ステップ:1 任せる仕事を1つ選ぶ、2 指示書を書く、3 資料と道具をつなぐ、4 人が止める場所を決める、5 2週間ためして直す", [
    ("f-o", "任せる仕事を1つ選ぶ", ["毎週くり返す・手順を言葉にできる", "まちがえても取り返せる仕事"]),
    ("f-b", "指示書を書く", ["役わり・手順・できあがりの形", "やってはいけないこと"]),
    ("f-b", "資料と道具をつなぐ", ["マニュアル・過去の例・必要な道具だけ"]),
    ("f-p", "人が止める場所を決める", ["送る・払う・消す・公開する前は", "人がOKを出す"]),
    ("f-g", "2週間ためして直す", ["人が横で確かめ、まちがいを", "指示書に書き足す"]),
])
cards_fig("ae-pick-task", "AIエージェントに任せやすい仕事と、任せない仕事:任せやすいのは、毎週くり返す、手順を言葉にできる、まちがえても取り返せる、できあがりを人がすぐ確かめられる仕事。任せないのは、お金を払う、契約する、人を採用・評価する、お客様に謝る・断るなどの最終判断", [
    ("f-g", "任せやすい:毎週くり返す", ["週報・問い合わせの下書き・請求の照合"]),
    ("f-g", "任せやすい:手順を言葉にできる", ["「AならB」と人に説明できる仕事"]),
    ("f-g", "任せやすい:取り返せる・確かめられる", ["下書き→人が見て送る、の形にできる"]),
    ("f-p", "任せない:最後の判断", ["お金を払う・契約・採用や評価・", "お客様への謝罪や断り"]),
], numbered=False)
cards_fig("ae-tools", "AIエージェントを作る道具の選び方(2026年12月時点):ふだん使っているAIに合わせる。ChatGPTならプロジェクトとGPT、会社のプランならワークスペースエージェント。Claudeならプロジェクトとスキル、Coworkの定期タスク。GeminiならGem。決まった流れを組むならDifyやn8n", [
    ("f-b", "ChatGPT を使っている", ["プロジェクト・GPT で指示書と資料をまとめる", "会社のプランはワークスペースエージェント"]),
    ("f-o", "Claude を使っている", ["プロジェクト・スキルで指示書と資料", "Cowork の定期タスクで決まった時間に動く"]),
    ("f-g", "Gemini を使っている", ["Gem に指示書と資料を入れる"]),
    ("f-p", "決まった流れを組みたい", ["Dify・n8n・Zapier など", "(手順を箱と矢印でつなぐ道具)"]),
], numbered=False)
pair_fig("ao-kitchen-analogy", "AIエージェントの組織をレストランの厨房にたとえた対応表:オーナーは人(目的と予算と最後のOK)、料理長は司令塔のAI、持ち場の担当は専門のAI、オーダー票は作業の依頼と引き継ぎメモ、味見係はチェック役のAI、店のレシピ帳は全員が読むルール", "レストランの厨房", "AIエージェントの組織", [
    ("オーナー", "(メニューと予算)", "人", "(目的・予算・最後のOK)"),
    ("料理長", "(注文を分けて渡す)", "司令塔のAI", "(仕事を分けて頼む)"),
    ("持ち場の担当", "(焼き場・サラダ)", "専門のAI", "(調べる・書く・数える)"),
    ("オーダー票", "", "依頼と引き継ぎメモ", ""),
    ("味見係", "(出す前に確かめる)", "チェック役のAI", "(出す前に点検)"),
    ("店のレシピ帳", "", "全員が読むルール", "(共通の指示書)"),
])
cards_fig("ao-patterns", "AIエージェントの組織の4つの形:1 1体で全部(まずここから)、2 リレー(前の担当の結果を次へ)、3 司令塔と担当(仕事を分けて頼み、まとめる)、4 作る係とチェック係(作って、点検して、直す)", [
    ("f-w", "1体で全部", ["まずここから。足りなくなったら分ける"]),
    ("f-b", "リレー", ["調べる→下書き→整える、と順番に渡す"]),
    ("f-o", "司令塔と担当", ["司令塔が仕事を分けて頼み、結果をまとめる"]),
    ("f-g", "作る係とチェック係", ["作る→点検する→直す、をくり返す"]),
])
cards_fig("ao-our-org", "当サイト(AIO対策ナビ)のAIエージェントの組織(2026年12月15日時点):人は運営者1人で、方向と最後の判断。取りまとめ役のAIが仕事ごとに担当のAIを立てる。毎日のニュース係、AIタブの係、10日ごとの広告記事の更新係は決まった時間に動く。3時間ごとの見回りと変更ごとの点検は、AIを使わない自動の仕組み。全員が共通の指示書と引き継ぎメモを読む", [
    ("f-o", "人(運営者1人)", ["方向を決める・ダメ出し・最後の判断"]),
    ("f-b", "取りまとめ役のAI", ["頼まれた仕事ごとに担当のAIを立てる"]),
    ("f-b", "仕事ごとの担当AI", ["記事・修正・調査。1件ずつ変更を出す"]),
    ("f-p", "決まった時間に動くAI", ["毎日のニュース係・AIタブ係・", "10日ごとの広告記事の更新係"]),
    ("f-w", "AIなしの自動の仕組み", ["3時間ごとの新着の見回り・", "変更ごとのSEOの点検"]),
    ("f-g", "全員が読むもの", ["共通の指示書(AGENTS.md)・引き継ぎメモ"]),
], numbered=False)
steps_fig("ao-steps", "AIエージェントの組織を作る6ステップ:1 1体目を育てる、2 仕事の流れを書き出す、3 持ち場を分ける、4 共通の指示書と引き継ぎの置き場を作る、5 チェック役と人の関所を置く、6 数字を見て増やす・減らす", [
    ("f-w", "1体目を育てる", ["1つの仕事で2週間、まちがいが減るまで"]),
    ("f-b", "仕事の流れを書き出す", ["だれが・何を受けとり・何を渡すか"]),
    ("f-b", "持ち場を分ける", ["1体に1つの役わり。道具もそれだけ"]),
    ("f-o", "共通の指示書と引き継ぎの置き場", ["全員が最初に読むルールと、メモの場所"]),
    ("f-p", "チェック役と人の関所", ["AIの点検+送る・払う前の人のOK"]),
    ("f-g", "数字を見て増やす・減らす", ["手直しの回数・かかった時間・費用"]),
])
cards_fig("ao-failures", "AIエージェントの組織で起きやすい5つの失敗と対策:頼まれると断れない、上司のAIも同じ弱点、ほかの担当の仕事を上書き、決まりが伝わらず同じことをくり返す、止まっても気づかない", [
    ("f-p", "頼まれると断れない", ["値引き・休みを全部OK → 金額の上限と関所"]),
    ("f-p", "上司のAIも同じ弱点", ["同じAIどうしは同じ所で迷う → 人が見る"]),
    ("f-p", "ほかの担当の仕事を上書き", ["同じファイルを同時に直す → 1件ずつ反映"]),
    ("f-p", "同じことをくり返す", ["決まりが伝わらない → 共通の指示書に書く"]),
    ("f-p", "止まっても気づかない", ["予約が止まる → 動いた記録を人が見る"]),
], numbered=False)
pair_fig("rc-selfcheckout-analogy", "AIエージェントで会社を動かすことを、セルフレジのあるスーパーにたとえた対応表:セルフレジはいつもの仕事をするAI、見守りの店員は人、お酒の年齢確認は人の承認がいる仕事、店員を呼ぶ表示はAIが困ったら人を呼ぶこと、何台に1人の店員はAIと人の割合、レジの記録とカメラは作業の記録と数字", "セルフレジのある店", "AIで動く会社", [
    ("セルフレジ", "", "AIエージェント", "(いつもの仕事)"),
    ("見守りの店員", "", "人", "(見回る・助ける・決める)"),
    ("お酒は", "店員が年齢確認", "お金・契約・採用は", "人がOK"),
    ("「店員を呼んで", "ください」の表示", "AIが困ったら", "人を呼ぶ"),
    ("何台に", "店員1人?", "AI何体に", "人1人?"),
    ("レジの記録と", "カメラ", "作業の記録と", "毎週の数字"),
])
cards_fig("rc-cases", "AIエージェントで会社を動かす事例の3つのグループ:実験(Anthropicの自動販売機の店 Project Vend、AIが店長の店 Andon Market)、大きな会社(Klarna、Salesforce、パナソニック コネクト、ソフトバンク)、小さなチーム(社員8人で、開業半年で約8,000万ドルで買収されたBase44、人1人とAIで動く当サイト)", [
    ("f-p", "実験:AIが店をまるごと運営", ["Project Vend(2025)・Andon Market(2026)"]),
    ("f-b", "大きな会社:決まった仕事を大量に", ["Klarna・Salesforce・", "パナソニック コネクト・ソフトバンク"]),
    ("f-g", "小さなチーム:少ない人で大きな仕事", ["Base44(8人)・当サイト(人1人+AI)"]),
], numbered=False)
cards_fig("rc-human-jobs", "AIエージェントで会社を動かしても人に残る5つの仕事:目的と優先順位を決める、お金・契約・人の判断、AIが断れないことを断る、手や足を使う仕事、結果を見て直す", [
    ("f-o", "目的と優先順位を決める", ["何を、いつまでに、いくらで"]),
    ("f-o", "お金・契約・人の判断", ["払う・契約する・採用や評価"]),
    ("f-o", "断る・謝る", ["AIは頼まれると断りにくい"]),
    ("f-o", "手と足を使う仕事", ["品出し・配達・お客様と会う"]),
    ("f-o", "結果を見て直す", ["週1回、記録と数字を見て指示書を直す"]),
])
steps_fig("rc-90days", "AIエージェントで会社を動かす90日の進め方:1〜2週目は1つの仕事を1体に任せる、3〜6週目は2〜3体に増やして共通の指示書を作る、7〜12週目は流れをつないで決まった時間に動かし、毎週数字を見る", [
    ("f-w", "1〜2週目:1体を育てる", ["週報の下書きなど、1つの仕事だけ"]),
    ("f-b", "3〜6週目:2〜3体に増やす", ["共通の指示書と引き継ぎメモを作る"]),
    ("f-o", "7〜12週目:つないで自動で回す", ["決まった時間に動かし、人は関所と数字"]),
    ("f-g", "毎週:数字を見て直す", ["手直しの回数・時間・費用・失敗"]),
])

# ---- OpenAI Skydive(ai/openai-skydive)
pair_fig("sd-senpai-analogy", "OpenAIのSkydiveを、隣の席のパソコンにくわしい先輩にたとえた対応表:声で頼むと先輩があなたのマウスで操作し、画面を指でさして教え、あなたがマウスをつかむと手を離し、送信や削除の前には「これでいい?」と聞く", "となりの席の先輩", "Skydive", [
    ("「これやって」と", "声をかける", "声か文字で", "頼む"),
    ("あなたのマウスで", "操作してくれる", "画面を見ながら", "クリック・入力する"),
    ("画面を指でさして", "「ここだよ」", "画面の上に", "丸や文字を書く"),
    ("マウスをつかむと", "すぐ手を離す", "人がマウスを動かすと", "人が優先"),
    ("送る前に", "「これでいい?」", "送信・削除の前に", "数秒止まって確認"),
])
pair_fig("sd-before-after", "これまでのChatGPTのパソコン操作と、Skydiveのくらべ:これまでは画面の写真を1枚撮っては考えたが、Skydiveは画面を動画で見続ける。デスクトップの作業の試験(OSWorld 2.1)で、1つの作業にかかった時間は約11分から約2分に。正しくできた割合は同じくらい", "これまで", "Skydive", [
    ("画面の写真を", "1枚撮っては考える", "画面を動画で", "見続ける"),
    ("頼み終わってから", "動き出す", "話しているうちに", "動き出す"),
    ("1つの作業に", "約11分", "1つの作業に", "約2分"),
    ("正しくできた", "割合", "正しくできた割合は", "ほぼ同じ"),
], lcls="f-w", rcls="f-b", sep="vs")
cards_fig("sd-uses", "Skydiveを会社の仕事で使う4つの場面と、任せないこと:慣れないソフトの使い方を画面に丸を書いて教わる、表やスライドの単純なくり返し作業、管理画面で同じ設定を何度もする作業、写真や動画の編集。任せないのは、支払い・送信・個人情報の多い画面", [
    ("f-b", "慣れないソフトを教わる", ["「どこを押す?」と聞くと画面に丸を書く"]),
    ("f-b", "表・スライドのくり返し作業", ["同じ形の表を10枚そろえる、など"]),
    ("f-b", "管理画面の同じ設定のくり返し", ["商品の登録・タグ付けなどの下ごしらえ"]),
    ("f-g", "写真・動画の編集", ["声で「ここを明るく」と頼みながら"]),
    ("f-p", "任せない", ["支払い・送信の最終OK・", "個人情報がたくさん出る画面"]),
], numbered=False)
pair_fig("sd-hours", "Skydiveを使える時間の目安(OpenAIの発表、2026年12月14日):使える分を全部Skydiveに使った場合、Pro 100は週5時間、Pro 200は週10時間、Pro 500は週25時間(最速モードは週2.7時間)、Business Premiumは週5時間", "プラン", "週の時間の目安", [
    ("Pro 100", "", "5時間", ""),
    ("Pro 200", "", "10時間", ""),
    ("Pro 500", "(ふつうの速さ)", "25時間", ""),
    ("Pro 500", "(最速)", "2.7時間", ""),
    ("Business Premium", "", "5時間", ""),
], lcls="f-w", rcls="f-g", sep=":")
# ---- Anthropic のAIエージェント活用事例(ai/anthropic-ai-agent-cases)
pair_fig("an-monitor-analogy", "AnthropicのAIエージェントの使い方を、家電メーカーの社員が自分の家で新製品を先に使うことにたとえた対応表:メーカーはAnthropic、社員の家で先に使うのは社内の全部の部署でClaudeを使うこと、使いにくさを開発に戻すのは気づきを製品に戻すこと、使い方の工夫を公開するのは社内の事例の公開", "家電メーカー", "Anthropic", [
    ("メーカー", "", "Anthropic", "(Claude の会社)"),
    ("社員が家で", "新製品を先に使う", "社内の全部の部署で", "Claude を使う"),
    ("使いにくさを", "開発に伝える", "気づきを", "製品に戻す"),
    ("使い方の工夫を", "カタログにのせる", "社内の事例を", "公開する"),
])
cards_fig("an-numbers", "Anthropic社内のAIエージェントの数字(Anthropicの発表):2025年8月、エンジニアの仕事の59%でClaudeを使っていた(1年前は28%)。2026年8月、AIエージェントの作業時間が社員の6倍に。Claudeとの作業時間の約80%は、AIが人の返事を待っていた。技術職の採用で若手の割合が27%から9%に", [
    ("f-b", "仕事の59%で Claude", ["エンジニアと研究者(2025年8月)。1年前は28%"]),
    ("f-b", "AIの作業時間が人の6倍", ["2026年8月。3月に初めて人を超えた"]),
    ("f-o", "時間の約80%は人を待っていた", ["人の目と判断が、いちばんの渋滞の元に"]),
    ("f-p", "若手の採用の割合 27%→9%", ["技術職の採用(2025年はじめ→2026年)"]),
], numbered=False)
cards_fig("an-nontech", "Anthropicの技術職ではない部署のAI活用の例:マーケティングは広告づくりを1本30分から30秒に、法務はマーケティング資料のチェックを2〜3日から24時間に、調べものは司令塔のAIと調べ係のAIで1体より90.2%良い結果(そのかわりAIの使用量は約15倍)", [
    ("f-g", "マーケティング:広告づくり 30分→30秒", ["検索広告の見出し・説明文の案を", "ルールに合わせて自動で(公開前に人が確認)"]),
    ("f-g", "法務:資料のチェック 2〜3日→24時間", ["マーケ担当が先にAIで危ない所を確認"]),
    ("f-b", "調べもの:司令塔+調べ係で90.2%良く", ["そのかわり使う量は会話の約15倍"]),
], numbered=False)
cards_fig("an-lessons", "Anthropicの事例から中小企業が学べる5つのこと:困りごとから始める、ふつうの言葉で説明する、社内のルールをスキルにする、人は確かめる役に回る、人の目が足りなくなる前に見る仕組みを作る", [
    ("f-o", "困りごとから始める", ["道具からではなく、毎週の面倒な仕事から"]),
    ("f-o", "ふつうの言葉で説明する", ["同僚に頼むように。コードは書けなくてよい"]),
    ("f-b", "社内のルールをスキルにする", ["言葉づかい・NG表現・手順を1回書く"]),
    ("f-b", "人は確かめる役に", ["公開・送信・契約の前は人が見る"]),
    ("f-g", "見る仕組みを先に作る", ["AIの仕事が増えると人の目が足りなくなる"]),
])

# ---- Google Workspace の Gemini エージェントと minis(ai/google-workspace-gemini-agent)
pair_fig("gw-intern-analogy", "Google WorkspaceのGeminiエージェントとminisを、会社に来たインターン生にたとえた対応表:何でも手伝うインターン生はGeminiエージェント、自分専属のインターン生は自分の名前で動くパーソナルminis、部署のインターン生は自分のメールアドレスと机を持つチームminis、渡した書類だけ見るのは共有したフォルダだけ見ること、社外に出す前に上司の確認は送信前の承認", "会社のインターン生", "Gemini の場合", [
    ("何でも手伝う", "インターン生", "Gemini エージェント", "(ゴールで段取り)"),
    ("自分専属の", "インターン生", "パーソナル minis", "(自分の名前で動く)"),
    ("部署のインターン生", "(名札・机・メール)", "チーム minis", "(専用メール・ドライブ)"),
    ("渡した書類だけ", "見られる", "共有したフォルダ・", "スレッドだけ見る"),
    ("社外に出す前に", "上司が確認", "送信・招待の前に", "人が承認"),
])
steps_fig("gw-steps", "中小企業がWorkspaceのGeminiエージェントを試す流れ:契約しているプランを確かめる、管理者がGeminiの設定とベータの対象を決める、毎週の面倒な仕事を1つ選ぶ、ゴールを伝えて下書きまで作らせる、人が確かめてから送る・記録する", [
    ("f-o", "プランを確かめる", ["Business Starter / Standard / Plus など", "新規・50名以下なら日本の割引も"]),
    ("f-o", "管理者が設定を決める", ["だれに使わせるか・ベータに入るか"]),
    ("f-b", "仕事を1つ選ぶ", ["例:取引先メールを表にまとめる"]),
    ("f-b", "ゴールを伝えて下書きまで", ["送信・招待はまだしない"]),
    ("f-g", "人が確かめてから送る", ["かかった時間と直した所を記録"]),
])
# ---- Claude のホーム画面ウィジェット(ai/claude-widgets-business)
pair_fig("cw-board-analogy", "Claudeで作るスマホのウィジェットを、駅の電光掲示板にたとえた対応表:電光掲示板はホーム画面のウィジェット、表示の中身を決める駅員さんはClaude、運行の情報につながる回線は接続した1つのアプリ、数分おきの表示の書きかえは15〜60分ごとの更新、ホームから見えるのは自分のスマホでだけ見えること", "駅の電光掲示板", "Claude の場合", [
    ("電光掲示板", "", "ホーム画面の", "ウィジェット"),
    ("表示を決める", "駅員さん", "頼まれて作る", "Claude"),
    ("運行情報の回線", "", "つないだアプリ", "(1つまで)"),
    ("数分おきに", "書きかわる", "15〜60分ごとに", "更新(iOSが決める)"),
    ("駅に来た人だけ", "見られる", "自分のスマホだけ", "(共有はできない)"),
])
steps_fig("cw-steps", "Claudeで仕事用のウィジェットを作る流れ:Pro以上のプランと端末の条件を確かめる、使うアプリをClaudeにつなぐ、チャットで何を表示したいか頼む、ホーム画面に置いて許可を押す、ロック画面に出る中身と使用量を確かめる", [
    ("f-o", "条件を確かめる", ["Pro・Max・Ultra / iOS 26.4・Android 12 以上"]),
    ("f-o", "使うアプリをつなぐ", ["例:Google カレンダー・スプレッドシート"]),
    ("f-b", "チャットで頼む", ["何を・どの順に・どう見せたいか"]),
    ("f-b", "ホーム画面に置いて「許可」", ["1つのウィジェットに1つのアプリ"]),
    ("f-g", "ロック画面と使用量を確かめる", ["お金・個人情報が出ないか"]),
])

# ---- 2026年12月 Merchant Center の商品画像 500×500(証明写真の規定サイズ)
pair_fig("mc-photo-analogy", "Merchant Centerの商品画像の新しいルールを、証明写真の規定サイズにたとえた対応表:申請書に貼る写真は商品データの画像、受け付ける窓口はGoogle、規定のサイズは2027年1月31日からの500×500ピクセル以上、サイズが足りないと受け付けてもらえないのは不承認で検索やショッピングの枠に出ないこと、写真の撮り直しは大きい画像への差し替え、前もって届くお知らせはMerchant Centerの警告", "証明写真では", "Merchant Center では", [
    ("申請書に貼る写真", "", "商品データの画像", "(image_link)"),
    ("受け付ける窓口", "", "Google", ""),
    ("規定のサイズ", "", "500×500ピクセル以上", "(2027年1月31日から)"),
    ("小さい写真は", "受け付けない", "不承認になり", "Google に出ない"),
    ("写真を撮り直す", "", "大きい画像に", "差し替える"),
    ("「規定が変わります」", "の案内", "Merchant Center の", "「小さすぎる」警告"),
])
steps_fig("mc-image-timeline", "商品画像の500×500ルールまでの流れ:2026年4月から500未満の画像に警告、2027年1月14日ごろから一部の運営者で画像の自動改善がオン(報道)、2027年1月31日から500×500未満は不承認、差し替えてから表示が変わるまで24〜72時間かかることがある", [
    ("f-o", "いま(2026年4月〜)", ["500×500未満の画像に警告が出ている", "「注意が必要」タブの履歴で見られる"]),
    ("f-b", "2027年1月14日ごろ", ["一部の運営者で画像の自動改善がオンに", "(Googleのメールの報道。自分の設定を確認)"]),
    ("f-p", "2027年1月31日", ["500×500未満の画像は不承認", "その商品は Google に表示されない"]),
    ("f-g", "差し替えたあと", ["表示が変わるまで24〜72時間かかることも", "警告が消えたか「注意が必要」で確かめる"]),
])
cards_fig("mc-image-rules", "商品画像で不承認になりやすい5つ(Merchant Centerのヘルプより):短い辺が500ピクセル未満、値段や送料無料などの文字や透かしを重ねている、「画像準備中」などの仮の画像、商品が小さく写っていて画像の75〜90%を占めていない、小さい画像を引き伸ばしただけ", [
    ("f-p", "短い辺が500ピクセル未満", ["たて・よこの両方が500以上いる", "(480×640 もだめ)"]),
    ("f-p", "文字・透かしを重ねている", ["値段・「送料無料」・ロゴ・バーコードなど"]),
    ("f-p", "「画像準備中」などの仮の画像", ["ロゴやアイコンで代わりにするのもだめ"]),
    ("f-o", "商品が小さく写っている", ["商品が画像の75〜90%を占めるのが目安"]),
    ("f-o", "小さい画像を引き伸ばしただけ", ["数字は500でも、ぼやけた画像はさける"]),
], numbered=False)

# ---- 2026年の総括(SEO・AIO と AI)
def hbar_fig(name, label, title, rows, maxv, note=None, lw=96):
    """横棒グラフ。rows = [(左の見出し, 値, 色クラス, 棒の右の文字)]"""
    f = Fig(name, label)
    f.text(16, 22, title, "f-t2")
    y = 36
    bw = W - 32 - lw - 60
    for lab, v, cls, vt in rows:
        f.text(16, y + 21, lab, "f-s2")
        w = max(4, bw * v / maxv)
        f.add(f'<rect class="{cls}" x="{16+lw}" y="{y+6}" width="{w:.1f}" height="22" rx="6"/>')
        f.text(16 + lw + w + 6, y + 22, vt, "f-t2")
        y += 34
    if note:
        f.text(16, y + 12, note, "f-l"); y += 18
    f.h = y
    f.save()

pair_fig("seo2026-delivery-analogy", "2026年のSEO・AIOの変化を出前アプリにたとえた対応表:出前アプリはGoogle検索やChatGPTなどのAI検索、お店はあなたのサイト、メニューの写真と説明はページの中身、おすすめ順の見直しはコアアップデート、ルール違反の店の取りしまりはスパムアップデート、アプリが先におすすめを言うのはAIによる概要とAIモード、アプリが注文まで代わりにするのはAIエージェントの予約・購入、店向けの売上レポートはSearch Consoleの生成AIの数字", "出前アプリでは", "検索とAIでは", [
    ("出前アプリ", "", "Google検索・", "ChatGPT など"),
    ("お店", "メニューの写真と説明", "あなたのサイト", "ページの中身"),
    ("おすすめ順の", "見直し", "コアアップデート", "(年3回+12月予告)"),
    ("ルール違反の店の", "取りしまり", "スパムアップデート", "(年5回)"),
    ("アプリが先に", "「これがいいよ」", "AIによる概要・", "AIモードの答え"),
    ("アプリが注文・", "支払いまで代わりに", "AIエージェントの", "予約・購入"),
    ("店向けの", "売上レポート", "Search Console の", "生成AIの数字"),
])
cards_fig("seo-aio-history-2023-2026", "検索とAIの4年:2023年はアメリカでAIの答えの試験(SGE)、2024年はAIによる概要が始まり日本でも8月に、2025年はAIモードが始まり日本語は9月、2026年はAIの中で予約・購入が始まり、AIからの数字がSearch Consoleで見えるようになった", [
    ("f-w", "2023年:試験の年", ["アメリカで「AIの答え」の試験(SGE)", "検索はまだ「リンクの一覧」が主役"]),
    ("f-o", "2024年:AIが先に答える", ["AIによる概要が始まる(日本は8月)", "Googleの順位の更新が年7回"]),
    ("f-b", "2025年:AIと会話する", ["AIモードが始まる(日本語は9月)", "更新は年4回、そのぶん長め"]),
    ("f-g", "2026年:AIが動き、数字が見える", ["AIの中で予約・購入(まずアメリカ)", "Search Console でAIの数字が見える"]),
])
f = Fig("google-updates-by-year", "Googleの検索ステータス ダッシュボードにのった順位の更新の数:2024年は7件(コア4・スパム3)、2025年は4件(コア3・スパム1)、2026年は10件(コア4・スパム5・Discover1)")
f.text(16, 22, "Googleの順位の更新(完了した数)", "f-t2")
years = [("2024年", [(4, "f-b"), (3, "f-o")], "7件"), ("2025年", [(3, "f-b"), (1, "f-o")], "4件"), ("2026年", [(4, "f-b"), (5, "f-o"), (1, "f-p")], "10件")]
y = 36; unit = 22
for lab, segs, tot in years:
    f.text(16, y + 21, lab, "f-t2")
    x = 76
    for n, cls in segs:
        f.add(f'<rect class="{cls}" x="{x}" y="{y+6}" width="{n*unit-2}" height="22" rx="5"/>'); x += n*unit
    f.text(x + 6, y + 22, tot, "f-t2")
    y += 36
legend_items = [("f-b", "コア(順位の決め方の見直し)"), ("f-o", "スパム(違反の取りしまり)"), ("f-p", "Discover")]
for i,(cls, t) in enumerate(legend_items):
    yy = y + 8 + i*20
    f.add(f'<rect class="{cls}" x="16" y="{yy}" width="14" height="14" rx="3"/>'); f.text(36, yy + 12, t, "f-s2")
f.h = y + 8 + 3*20
f.save()
cards_fig("seo-aio-2026-changes", "2026年のSEO・AIOの大きな変化5つ:更新が多く短くなった、AIの答えから先へ予約・購入まで、AIの数字が見えるようになった、AIをだます手口がスパムに、AIの答えに広告が入った", [
    ("f-b", "更新は「多く・短く」", ["スパムは年5回、うち4回は3日以内に完了"]),
    ("f-g", "AIの答えの先へ:予約・購入", ["日本でもAIモードでレストランの空席さがし"]),
    ("f-p", "AIからの数字が見えた", ["Search Console の生成AIレポート・API"]),
    ("f-o", "AIをだます手口はスパム", ["5月にGoogleのスパムのルールに明記"]),
    ("f-w", "AIの答えのそばに広告", ["ChatGPT の広告が日本でも8月に開始"]),
])
cards_fig("seo-aio-2027-forecast", "2027年のSEO・AIOの予想:決まっている予定(1月31日の商品画像のルール、2月1日Bingと前半Googleの学習おことわりルール対応、Geminiエージェントの対象国拡大)と、当サイトの予想(AIの中の予約・購入が日本へ、AIの数字がさらに細かく、更新は多く短く、ブランド名で選ばれる)", [
    ("f-o", "決まっている予定", ["1/31 商品画像は500×500以上(Merchant Center)", "2/1 Bing・前半 Google が学習おことわりに対応", "はじめ Gemini エージェントの対象国を拡大"]),
    ("f-b", "予想1:AIの中の予約・購入が日本へ", ["レストランの次は、ホテル・買い物の順か"]),
    ("f-b", "予想2:AIの数字がもっと細かく", ["今はない「検索語ごと」の数字が出るか"]),
    ("f-p", "予想3:更新は多く・短いまま", ["月1回は何かある前提で、日別に見る"]),
    ("f-g", "予想4:名前で選ばれる会社が強い", ["社名検索のカード・お気に入りが効く"]),
], numbered=False)
steps_fig("seo-aio-2027-todo", "2027年に向けてサイト運営者がやること:1月はSearch Consoleで2026年の数字を保存、AIと検索の割合を出す、1〜3月に上位10〜20位のページを一次情報で直す、価格・在庫・予約を文字で書く、社名で選ばれる準備", [
    ("f-o", "1月:2026年の数字を保存", ["検索全体と「生成 AI 機能」の12か月分"]),
    ("f-o", "1月:ページごとのAIの割合を出す", ["表示のうちAIの答えが何割かを見る"]),
    ("f-b", "1〜3月:10〜20位のページを直す", ["自分で試した結果・写真・数字を足す"]),
    ("f-b", "1〜3月:価格・在庫・予約を文字で", ["AIが代わりに買う・予約する日の準備"]),
    ("f-g", "毎月:社名で選ばれる準備", ["サイト名・アイコン・お気に入りのリンク"]),
])

pair_fig("ai2026-driving-analogy", "AIの4年をクルマの運転支援にたとえた対応表:警告音で知らせるだけは聞けば答えるAI、カメラで周りを見るのは画像や音声もわかるAI、車線をはみ出さないようハンドルを支えるのは考えてから答え道具を少し使うAI、高速道路など決まった道なら手を離せるのは決まった仕事を任せられるAIエージェント、前を見ていつでも代われる運転手は人の確認と承認", "運転支援では", "AIでは", [
    ("警告音で", "知らせるだけ", "聞けば答える", "(2023年)"),
    ("カメラで", "まわりを見る", "画像・声もわかる", "(2024年)"),
    ("ハンドルを", "少し支える", "考えてから答え", "道具も使う(2025年)"),
    ("決まった道なら", "手を離せる", "決まった仕事を", "任せられる(2026年)"),
    ("前を見て", "いつでも代わる人", "人の確認と", "最後のOK"),
])
cards_fig("ai-history-2023-2026", "AIの4年:2023年はChatGPTとGPT-4で聞けば答えるAIが広がった、2024年は画像や声もわかるAI、2025年は考えてから答えるAIとAIエージェントの始まり、2026年はパソコンを操作し仕事を任せられるAIエージェントが会社に入った", [
    ("f-w", "2023年:聞けば答える", ["ChatGPT が広まり、GPT-4 が出る", "日本の利用経験は9.1%(2023年度)"]),
    ("f-o", "2024年:見て・聞いてわかる", ["画像・声を同時にわかるモデル", "日本の利用経験は26.7%(2024年度)"]),
    ("f-b", "2025年:考えて、少し動く", ["考えるAIが当たり前に・エージェント登場", "日本の利用経験は58.8%(2025年度)"]),
    ("f-g", "2026年:仕事を任せる", ["パソコンを操作・何時間も粘る", "会社のAIの仕事の76%がエージェント(OpenAI)"]),
])
cards_fig("ai-2026-timeline", "2026年のAIの主な出来事を季節ごとに:1〜3月はClaude Cowork、Claude Opus 4.6、Gemini 3.1 Pro、ChatGPTの広告テスト。4〜6月はGPT-5.5、Claude Opus 4.7、DeepSeek V4、Google I/OでAIモード月10億人、Claude Fable 5。7〜9月はClaude Opus 5、GPT-6 Astra、MetaのMuse、Claude Opus 5.5、Gemini 4の発表。10〜12月はGemini 4 Argonが日本でも、AnthropicがNasdaqに上場、WorkspaceのGeminiエージェント、GPT-6.3 Astra、Geminiエージェント、Skydive", [
    ("f-w", "1〜3月:AIが机の上で働き始める", ["1/12 Claude Cowork(ファイルを扱うAI)", "2/5 Claude Opus 4.6・2/19 Gemini 3.1 Pro", "2/9 ChatGPT の広告テスト(米国)"]),
    ("f-o", "4〜6月:新モデルが毎月", ["4/16 Claude Opus 4.7・4/23 GPT-5.5", "5/19 Google I/O:AIモード月10億人", "6/9 Claude Fable 5"]),
    ("f-b", "7〜9月:世代交代", ["7/24 Claude Opus 5・9月 GPT-6 Astra", "9/8 Meta の Muse(米国)", "9/22 Claude Opus 5.5・9/30 Gemini 4"]),
    ("f-g", "10〜12月:エージェントが職場へ", ["10/14 Gemini 4 Argon(日本でも)", "11/18 Anthropic が上場の価格決定", "12月 Workspace・GPT-6.3・Skydive"]),
])
hbar_fig("jp-genai-usage", "日本で生成AIを使ったことがある人の割合は、2023年度9.1%、2024年度26.7%、2025年度58.8%。2025年度の米国とドイツは75.6%、中国は93.6%(総務省 令和8年版情報通信白書)", "生成AIを使ったことがある人", [
    ("日本 2023", 9.1, "f-w", "9.1%"),
    ("日本 2024", 26.7, "f-o", "26.7%"),
    ("日本 2025", 58.8, "f-b", "58.8%"),
    ("米国 2025", 75.6, "f-p", "75.6%"),
    ("中国 2025", 93.6, "f-p", "93.6%"),
], 100, note="年度の調査。出典:総務省 令和8年版 情報通信白書")
hbar_fig("agentic-share", "OpenAIの集計で、会社のAIの出力のうちAIエージェントの製品が出した割合は、1年前3%、半年前38%、2026年11月末76%", "会社のAIの仕事のうちエージェントの割合", [
    ("1年前", 3, "f-w", "3%"),
    ("半年前", 38, "f-o", "38%"),
    ("2026年11月末", 76, "f-g", "76%"),
], 100, note="OpenAI が自社の利用データで出した数字")
cards_fig("ai-2027-forecast", "2027年のAIの予想:決まっている予定(EUのAI法の高リスクのルールが12月に、Workspaceの中小企業の割引が3月31日まで、Geminiエージェントの対象国の拡大)と当サイトの予想(会社のAIはエージェントが当たり前に、モデルは数か月ごとに新しくなり値段は下がるか据え置き、パソコン操作のAIが日本語でも広がる、人の確認がいちばんの仕事になる)", [
    ("f-o", "決まっている予定", ["3/31 Workspace の中小企業の割引が終了", "はじめ Gemini エージェントの対象国を拡大", "12/2 EU の AI法の高リスクのルール開始"]),
    ("f-b", "予想1:会社のAIはエージェントが主役", ["チャットで聞く → 仕事を任せる"]),
    ("f-b", "予想2:新モデルは2〜3か月ごと", ["道具の名前より「仕事の型」をためる"]),
    ("f-p", "予想3:パソコン操作のAIが広がる", ["日本語・Windows でも使える場面が増える"]),
    ("f-g", "予想4:人の仕事は「確かめる」へ", ["承認・記録・数字を見る役が足りなくなる"]),
], numbered=False)
steps_fig("ai-2027-todo", "2027年に向けて会社がやること:1月に2026年に使ったAIと費用を棚卸し、くり返す仕事を1つ選んでエージェントに任せる、送る・払う前の人の確認を決める、社内ルールを指示書にする、3か月ごとに新しいモデルで同じテストをする", [
    ("f-o", "1月:使ったAIと費用を棚卸し", ["だれが・何に・月いくら"]),
    ("f-o", "1〜2月:くり返す仕事を1つ任せる", ["毎週・まちがえても取り返せる仕事"]),
    ("f-b", "最初に:人が止める場所を決める", ["送る・払う・消す前は人のOK"]),
    ("f-b", "毎月:社内ルールを指示書にする", ["AIが読める形でためる"]),
    ("f-g", "3か月ごと:同じテストで比べる", ["新モデルが出たら同じ問題で試す"]),
])

cards_fig("ai-leader-predictions", "AIのトップの人たちの予想を年ごとに:2027年はアルトマンが「AIにできることがまったく変わる」、マスクがOptimusの複雑な工場作業、アモデイが早ければ強力なAI。2028年3月はOpenAIの自動のAI研究者。2029〜2031年はハサビスのAGI(2030年ごろ)、フアンの人間の試験すべてに合格(2029年ごろ)、マスクの人類全体より賢いAI(2030〜31年)、ピチャイのAGI(2030年より少しあと)。2040年は孫正義のAIが世界のGDPの約20%・ヒューマノイド10億台", [
    ("f-o", "2027年", ["アルトマン:AIにできることが「まったく変わる」", "マスク:ロボットが複雑な工場の作業を", "アモデイ:早ければ「強力なAI」(〜2028年)"]),
    ("f-b", "2028年", ["OpenAI:3月までに「自動のAI研究者」"]),
    ("f-p", "2029〜2031年", ["ハサビス:AGIは2030年ごろ(早ければ2029年)", "マスク:人類全体より賢いAI(2030〜31年)", "ピチャイ:AGIは2030年より少しあと"]),
    ("f-g", "2040年", ["孫正義:AIが世界のGDPの約20%", "ヒューマノイド10億台・AIエージェント100兆"]),
], numbered=False)
cards_fig("search-predictions-check", "検索の予想の答え合わせ:Gartnerの2026年までに検索エンジンの検索量25%減は、Google自身の数字では検索の回数が過去最高で外れた可能性が高い。これからは、Gartnerの2028年までにブランドの自然検索の流入50%以上減と、Semrushの2028年はじめにAI検索からの訪問が従来の検索を上回る(マーケティングの分野)を見ていく", [
    ("f-o", "2026年:検索量が25%減る?", ["Gartner の予想(2024年2月)", "→ Google の数字では検索の回数は過去最高", "外れた可能性が高い"]),
    ("f-b", "2028年:自然検索の流入が半分に?", ["Gartner の予想(2023年12月)", "→ 途中。AIの答えでクリックは減っている"]),
    ("f-p", "2028年:AIからの訪問が検索をこえる?", ["Semrush の予想(2025年7月、マーケの分野)", "→ 途中。運営者のサイトでは今AIが約12%"]),
], numbered=False)

# ---- AIと失業・ベーシックインカム(ai/ai-unemployment-basic-income)。たとえ:駅の自動改札
pair_fig("ai-jobs-ticket-gate-analogy", "AIと仕事の関係を駅の自動改札にたとえた対応表:はさみで切符を切る作業はAIが代わりにできる作業、自動改札機が入るのは会社にAIが入ること、駅員さんが案内や見守りに回るのは人の仕事が確認や判断や接客に変わること、改札係の新しい募集が減るのは新人の採用が減ること、改札係は全員いなくなるという予想はAIで何割の仕事がなくなるという予想、機械で浮いたお金の使い道はベーシックインカムなどAIのもうけの分け方", "駅の改札では", "AIと仕事では", [
    ("はさみで", "切符を切る作業", "AIが代われる作業", "下書き・まとめ・一次対応"),
    ("自動改札機が", "入る", "会社にAIが", "入る"),
    ("駅員さんは", "案内や見守りへ", "人の仕事は", "確認・判断・接客へ"),
    ("改札係の", "新しい募集が減る", "新人の採用が", "先に減る"),
    ("「改札係は全員", "いなくなる」予想", "「仕事の○割が", "なくなる」予想"),
    ("機械で浮いた", "お金の使い道", "AIのもうけの分け方", "(ベーシックインカムなど)"),
])
cards_fig("ai-jobs-prediction-years", "AIと仕事の予想を、起きるとされた年ごとに並べた図。期限が過ぎたもの:ヒントンの2021年までに放射線科医よりAIが上(外れ)、フレイとオズボーンの2023〜2033年に米国の仕事の47%が高リスク(今のところ外れ寄り)、野村総研の2025〜2035年に日本の49%が代替可能(今のところ外れ寄り)、アルトマンのカスタマーサポートが完全になくなる(本人が外れを認めた)。これから:スレイマンの2027年に多くの事務作業で人並み、アモデイの2030年までに失業率10〜20%、WEFの2030年に差し引き7800万人増、ゲイツの2035年までにほとんどのことで人が要らない、ケインズの2030年に週15時間労働", [
    ("f-w", "期限が過ぎた・本人が認めた", ["ヒントン(2016):5年でAIが放射線科医より上→外れ", "アルトマン(2025):サポート職は消える→本人が撤回", "フレイ等(2013):47%が高リスク→今は外れ寄り", "野村総研(2015):日本の49%→今は外れ寄り"]),
    ("f-o", "2027年ごろまで", ["スレイマン(2026):多くの事務作業で人並みに", "(2027年2〜8月ごろが期限)"]),
    ("f-b", "2030年ごろまで", ["アモデイ(2025):失業率10〜20%に", "WEF(2025):差し引き7800万人の仕事が増える", "ケインズ(1930):週15時間労働に"]),
    ("f-p", "2031〜2035年ごろ", ["アルトマン(2021):1人年1万3500ドルの配当", "ゲイツ(2025):ほとんどのことで人が要らない", "カイフー・リー(2019):世界の40%の仕事"]),
], numbered=False)
hbar_fig("ai-jobs-us-cuts-2026", "米国で会社が発表した人減らしの数(1〜11月、Challenger, Gray & Christmas の集計):全体は2025年117万821人から2026年69万2510人に41%減った。そのうちAIを理由にあげた分は2025年5万4694人から2026年14万2393人に160%増えた", "米国で発表された人減らし(1〜11月)", [
    ("全体 2025年", 1170821, "f-b", "117万人"),
    ("全体 2026年", 692510, "f-b", "69万人"),
    ("AIが理由 2025", 54694, "f-o", "5.5万人"),
    ("AIが理由 2026", 142393, "f-o", "14.2万人"),
], 1170821, note="出典:Challenger, Gray & Christmas(2026年12月3日)")
cards_fig("ai-jobs-ubi-experiments", "お金を配る実験の結果:米国のOpenResearch(月1000ドルを3年、1000人)は働く人が3.9ポイント減り、働く時間が週1.3〜1.4時間減った。フィンランド(失業中の2000人に月560ユーロを2年)は働いた日が6日多く、暮らしの満足度が上がった。ケニア(月22.5ドルを12年の予定)は、働く量は全体で減らなかった", [
    ("f-b", "米国 OpenResearch(2020〜2023年)", ["月1000ドルを3年、1000人(比べる人2000人)", "働く人の割合が3.9ポイント減", "働く時間は週1.3〜1.4時間減"]),
    ("f-p", "フィンランド(2017〜2018年)", ["失業中の2000人に月560ユーロを2年", "2年目に働いた日が6日多い", "暮らしの満足度・心の調子は良く"]),
    ("f-g", "ケニア GiveDirectly(2018年〜)", ["月22.5ドルを12年の予定(約200の村)", "最初の2年:働く量は全体で減らず", "自分で商売を始める人が増えた"]),
], numbered=False)
steps_fig("ai-jobs-todo", "AIと仕事について今やること:自分の仕事を作業に分けてAIに任せられるものに印をつける、毎週1つAIで試して時間を記録する、会社は人を減らす前に浮いた時間の使い道を決める、新人が育つ仕事を残す、半年ごとに失業率と採用の数字を見る", [
    ("f-o", "今週:仕事を「作業」に分ける", ["1週間の作業を書き出し、AIに任せられるものに印"]),
    ("f-o", "毎週:1つAIで試して時間を記録", ["何分が何分になったか、まちがいは何か"]),
    ("f-b", "会社:浮いた時間の使い道を先に決める", ["人を減らす前に、増やしたい仕事を決める"]),
    ("f-b", "会社:新人が育つ仕事を残す", ["下書きはAI、直しと確認は新人に"]),
    ("f-g", "半年ごと:数字で答え合わせ", ["失業率・求人倍率・新卒採用を見る"]),
])

# ---- Gemini for Mac の「コンピュータの使用」が無料に(ai/gemini-mac-computer-use-free)
pair_fig("gm-pit-analogy", "Geminiのコンピュータの使用を、ガラス越しに作業が見えるカー用品店の整備場にたとえた対応表:車を預けるのはチャットで作業を頼むこと、別の作業場で整備するのはGemini専用の仮想ディスプレイでアプリを動かすこと、待合室のガラス越しに見るのはチャットのライブ表示、さわっていい場所を伝えるのは使ってよいアプリを選ぶこと、部品を替える前に聞きに来るのは大事な操作の前の確認、やっぱり止めてと言えるのはワンクリックで止められること", "整備場では", "Gemini では", [
    ("車を預ける", "", "チャットで", "作業を頼む"),
    ("別の作業場で", "整備する", "専用の仮想画面で操作", "(自分の画面は空く)"),
    ("待合室のガラス", "越しに見る", "チャットで", "ライブで見る"),
    ("さわっていい", "場所を伝える", "使ってよいアプリを", "自分で選ぶ"),
    ("「部品を替えて", "いいですか?」", "大事な操作の前に", "確認を待つ"),
    ("「やっぱり", "止めて」", "ワンクリックで", "いつでも止める"),
])
steps_fig("gm-try-steps", "Geminiのコンピュータの使用を会社の仕事で試す流れ:Apple シリコンのMacとmacOS Sequoia 15以降かを確かめる、個人アカウントで使ってよいか社内ルールを確かめる、会社の秘密がなく取り返せる作業を1つ選ぶ、止まってほしい場面を書いて英語で頼む、ライブで見て時間と直した所を記録する", [
    ("f-o", "Mac の条件を確かめる", ["Apple シリコン・macOS Sequoia 15 以降"]),
    ("f-o", "社内ルールを確かめる", ["個人の Google アカウントだけが対象"]),
    ("f-b", "取り返せる作業を1つ選ぶ", ["例:公開ページの料金を表にまとめる"]),
    ("f-b", "英語で頼み、止まる所を書く", ["送信・購入・ログインの前は聞いて"]),
    ("f-g", "ライブで見て、記録する", ["かかった時間と直した所"]),
])

# ---- Canva の Cora(ai/canva-cora)
pair_fig("cora-print-analogy", "CanvaのCoraを、町の印刷屋さんの窓口の担当者にたとえた対応表:窓口で相談するのはCoraに言葉で頼むこと、段取りを考えるのは作り方を計画すること、足りないことを聞く・調べるのは質問やウェブの調べもの、お店のロゴや色の見本はブランドキット、校正してから渡すのは自分で見直して直してから返すこと、紙のグレードはAIモードのStandard・Premium・Ultra", "印刷屋さんでは", "Cora では", [
    ("窓口で相談する", "", "ふつうの言葉で", "頼む(声でもよい)"),
    ("段取りを考える", "", "どの道具で・どの順に", "作るか計画する"),
    ("足りないことを", "聞く・調べる", "質問する・ウェブで", "調べる(出典つき)"),
    ("お店のロゴや", "色の見本", "ブランドキット", "(サイトからも作れる)"),
    ("校正してから", "渡す", "自分で見直して", "直してから返す"),
    ("紙のグレード", "(並・上・特上)", "AI モードの3段階", "(Standard など)"),
])
steps_fig("cora-try-steps", "CanvaのCoraでお店の販促物を作る流れ:サイドパネルにCoraが出ているか確かめる、サイトやいまのチラシからブランドキットを作る、何を・だれに・いつ・どの形でを1回で頼む、値段や日付は依頼に書いて推測させない、できたものの文字を1文字ずつ人が確かめる", [
    ("f-o", "Cora が出ているか見る", ["ホーム・デザインのサイドパネル"]),
    ("f-o", "ブランドキットを作る", ["お店のサイト・いまのチラシの PDF から"]),
    ("f-b", "まとめて頼む", ["何を・だれに・いつ・どの形で"]),
    ("f-b", "値段・日付は依頼に書く", ["AI に推測させない"]),
    ("f-g", "人が文字を確かめる", ["値段の桁・曜日・電話番号"]),
])

# ---- Anthropic の経済レポート(ai/ai-productivity-anthropic-economic-index)
pair_fig("aei-dishwasher-analogy", "いまのAIと会社の関係を、家に入った食洗機にたとえた対応表:食洗機はAI、家族がすごく楽と言うのは利用者の84%が生産性がとても上がったと答えたこと、家計簿の収入は変わらないのは失業率や給料にまだ差が見えないこと、料理ではなく片付けを速くするのは本業よりパソコン仕事に使われていること、鍋や木の器は手洗いなのはAIが一人でできる作業が本人の見立てで44%であること", "食洗機では", "いまのAIでは", [
    ("食洗機", "", "AI", "(Claude など)"),
    ("家族が", "「すごく楽」", "84%が「生産性が", "とても上がった」"),
    ("家計簿の収入は", "変わらない", "失業率・給料に", "まだ差が出ない"),
    ("料理ではなく", "片付けを速く", "本業より", "パソコン仕事に使う"),
    ("鍋や木の器は", "手洗い", "AIが一人でできるのは", "作業の44%(見立て)"),
])
hbar_fig("aei-sales-tasks", "営業の仕事の人がClaudeとした仕事の会話の中身:営業そのものの仕事は6%、表計算やデータの整理などのパソコン仕事は34%、事務や文章などそのほかの仕事が60%(Anthropic Economic Index、2026年10月7日〜11月13日、個人プランの利用者)", "営業の人が Claude に頼んだ仕事", [
    ("営業そのもの", 6, "f-w", "6%"),
    ("パソコン仕事", 34, "f-b", "34%"),
    ("そのほか", 60, "f-o", "60%(事務・文章など)"),
], 100, note="出典:Anthropic(2026年12月15日)。個人プランの利用者")
steps_fig("aei-measure-steps", "会社でAIの効果を測る流れ:毎週くり返すパソコン仕事を5つ書き出す、終わりがはっきりした仕事を1つ選ぶ、AIなしとAIあり(直す時間こみ)で時間を測る、直した回数も記録する、2週間後に3割以上減って大きなまちがいがなければ続ける", [
    ("f-o", "パソコン仕事を5つ書き出す", ["集計・転記・下書き・データの整理"]),
    ("f-o", "1つ選ぶ", ["毎週くり返し、終わりがはっきり"]),
    ("f-b", "AIなし・ありで時間を測る", ["AIありは直す時間もふくめる"]),
    ("f-b", "直した回数を数える", ["数字のまちがい・言い回し"]),
    ("f-g", "2週間後に決める", ["3割以上へって大きなミスなし → 続ける"]),
])

# ---- 2027年1月コアアップデート予告(バス停の時刻表)
pair_fig("core-update-jan-2027-analogy", "2027年1月コアアップデートをバス停の時刻表にたとえた対応表:バス停の時刻表はWebページ、時刻表のすみの改正日は見える更新日とdateModified、時刻が変わったときだけ貼りかえるのは中身が変わったときだけ更新日を変えること、改正日だけ新しくして時刻は昔のままは日付だけ変える行為、今夜の最終バスを聞く人は新しさが大事な質問、バス停の場所を聞く人は新しさがいらない質問、古い時刻表を見つける見回りはGoogleの鮮度の評価", "バス停では", "Google検索では", [
    ("バス停の時刻表", "", "あなたのページ", ""),
    ("すみの", "「○月改正」", "見える更新日", "(dateModified)"),
    ("時刻が変わったら", "貼りかえる", "中身を直したら", "更新日を変える"),
    ("改正日だけ新しく", "時刻は昔のまま", "日付だけ変える", "(Google が問う行為)"),
    ("「今夜の最終バスは?」", "と聞く人", "新しさが大事な", "長い質問"),
    ("「バス停はどこ?」", "と聞く人", "新しさが", "あまりいらない質問"),
    ("古い時刻表を", "見つける見回り", "鮮度の評価", "(1月に見直し)"),
])
steps_fig("core-update-jan-2027-timeline", "12月と1月のコアアップデートの流れ:12月2日に12月のコアアップデートが始まっていた、12月16日に開始を後から発表し最長3週間かかると説明、同じ日に2027年1月のコアアップデートを予告(鮮度が中心)、12月の完了の発表を待つ、1月の開始と完了を待つ、完了から1週間以上たってSearch Consoleでくらべる", [
    ("f-w", "12月2日 12月コアアップデート開始", ["このときは発表なし(米国時間)"]),
    ("f-w", "12月16日 開始を後から発表", ["「最長3週間」→ 12月23日ごろまで"]),
    ("f-o", "12月16日 1月コアアップデートを予告", ["中心は鮮度。開始日は未発表"]),
    ("f-b", "12月の完了の発表を待つ", ["そのあと1週間以上たってくらべる"]),
    ("f-b", "1月 開始と完了を待つ", ["2つが近いので、くらべる期間に注意"]),
    ("f-g", "1月の完了から1週間以上あと", ["鮮度の大事なページを中心に点検"]),
])
cards_fig("freshness-query-types", "新しさが大事な質問の4つの種類:値段や料金、仕様や制度・ルール、できごとやニュース、毎年変わるもの(年号つき)。新しさがあまりいらないのは、意味・しくみ・やり方の基本", [
    ("f-w", "値段・料金・費用", ["「AIO対策 費用」「広告 予算 相場」", "→ 金額と確認日が古いと使えない"]),
    ("f-w", "仕様・制度・ルール", ["「Search Console AI レポート」など", "→ 画面や手順がすぐ変わる"]),
    ("f-o", "できごと・ニュース", ["「コアアップデート 12月」", "→ 何日に何が起きたか"]),
    ("f-o", "年号つき・毎年変わるもの", ["「2026年」「最新」「おすすめ」", "→ 年が明けると古く見える"]),
    ("f-g", "新しさはあまりいらない", ["「AIOとは」「canonical とは」", "→ 意味やしくみは長く変わらない"]),
], numbered=False)

# ---- 技術革新から新しい会社が生まれる条件(ai/new-technology-new-companies)。たとえ:新しいバイパス道路と道沿いのお店
pair_fig("tn-bypass-analogy", "新しい技術と新しい会社の関係を、新しいバイパス道路にたとえた対応表:バイパスが開通するのは新しい技術が使えるようになること、最初はいつものトラックが早く着くだけなのは今の会社の効率化や省人化、道沿いに大きな店や物流センターができるのは技術が中核の新しい会社、車を持つ家が増えて道がつながるのは使う人とインフラが増えること、信号や駐車場や交通ルールが整うのは決済やルールなどまわりの仕組み、新しい工法で山にトンネルが通るのは新しい原理の発見で今までできなかったことができるようになること", "新しいバイパスでは", "新しい技術では", [
    ("バイパスが", "開通する", "新しい技術が", "使えるようになる"),
    ("最初は、いつもの", "トラックが早く着くだけ", "今の会社の", "効率化・省人化"),
    ("数年たつと、道沿いに", "大型店や物流センター", "技術が中核の", "新しい会社"),
    ("車を持つ家が増え", "道がつながる", "使う人と", "インフラが増える"),
    ("信号・駐車場・", "交通ルールが整う", "決済・配る仕組み・", "ルールが整う"),
    ("新しい工法で", "山にトンネルが通る", "新しい原理の発見で", "できないことができる"),
])
hbar_fig("tn-lag-years", "新しい技術がだれでも使えるようになってから、それを中核にした代表的な会社が生まれるまでの年数:電気は1882年の発電所から1918年の松下まで36年、ウェブは1993年の公開から1994年のAmazonまで1年、1998年のGoogleまで5年、iPhoneのApp Storeは2008年から2010年のUberの開始まで2年、2013年のメルカリまで5年、クラウドは2006年のS3から2007年のDropboxまで1年、生成AIは2022年のChatGPTから4年目で、まだ途中", "使えるようになってから会社ができるまで", [
    ("電気:松下", 36, "f-b", "36年"),
    ("ウェブ:Amazon", 1, "f-b", "1年"),
    ("ウェブ:Google", 5, "f-b", "5年"),
    ("スマホ:Uber", 2, "f-p", "2年"),
    ("スマホ:メルカリ", 5, "f-p", "5年"),
    ("クラウド:Dropbox", 1, "f-g", "1年"),
    ("生成AI:?", 4, "f-o", "4年目"),
], 36, note="技術がだれでも使えるようになった年から数えた", lw=124)
steps_fig("tn-three-stages", "新しい技術が会社に入る3つの段階:段階1は今の会社が今のやり方のまま使う効率化(電気なら蒸気機関を大きなモーター1台に置きかえる、AIなら文章の下書きや問い合わせの一次対応)、段階2は仕事のやり方を作り直す(電気なら機械ごとに小さなモーターをつけて工場を建て直す)、段階3は技術がないと成り立たないサービスを売る新しい会社(電気なら家庭用の電気製品の会社、ネットならAmazon、スマホならUber)。AIは2026年12月時点で段階1から2へ移るところ", [
    ("f-w", "段階1 今のやり方のまま使う", ["電気:蒸気機関を大きなモーター1台に", "AI:下書き・一次対応・省人化(いまここ)"]),
    ("f-o", "段階2 仕事のやり方を作り直す", ["電気:機械ごとにモーター、工場を建て直し", "AI:AIが前提の手順・少人数のチーム"]),
    ("f-g", "段階3 技術が中核の新しい会社", ["電気:家庭用の電気製品 ネット:Amazon", "スマホ:Uber・メルカリ AI:これから"]),
])
cards_fig("tn-five-conditions", "新しい技術を中核にした会社が生まれる5つの条件:1 安く十分に使える(例 S3の使った分だけ払う料金)、2 使う人が十分にいる(例 スマホを持つ人)、3 まわりの仕組みがそろう(例 ネットで安全にカード番号を送る暗号化、アプリを配るApp Store、内蔵GPS)、4 ルールが許す(例 研究用のネットワークの商用利用の制限が外れた)、5 前はできなかったことを売る(例 アプリで呼ぶと車が来る)", [
    ("f-b", "安く、十分に使える", ["例:S3 は使った分だけ払う(2006年)", "→ 小さな会社でも大きな設備が持てる"]),
    ("f-b", "使う人が十分にいる", ["例:スマホを持ち歩く人が増えた", "→ お客さんがすでにそこにいる"]),
    ("f-p", "まわりの仕組みがそろう", ["例:カード番号の暗号化(1995年)", "App Store・内蔵GPS(2008年)"]),
    ("f-p", "ルールが許す", ["例:ネットの商用利用の制限が外れた", "(1991年〜1995年)"]),
    ("f-g", "前はできなかったことを売る", ["例:アプリで呼ぶと車が来る(Uber)", "→ 効率化ではなく、新しい体験"]),
])
cards_fig("tn-ai-conditions-now", "2026年12月時点で、AIの5つの条件がどこまでそろったか:安く十分に使えるは、ほぼそろった(同じ性能の値段が約1年半で280分の1)。使う人は、そろいつつある(日本の生成AIの利用経験58.8%)。まわりの仕組みは途中(AIがほかの道具とつながる共通ルールはできたが、AIが支払う仕組みや本人確認は始まったばかり)。ルールは途中(AIがまちがえたときの責任、EUのAI法の高リスクの規制は2027年12月から)。前はできなかったことを売るは、まだ少ない(新しい薬の候補や数学の新しい証明が出始めた段階)", [
    ("f-g", "安く、十分に使える:ほぼそろった", ["同じ性能の値段が約1年半で280分の1", "(2022年11月→2024年10月)"]),
    ("f-g", "使う人がいる:そろいつつある", ["日本の生成AIの利用経験 58.8%(2025年度)"]),
    ("f-o", "まわりの仕組み:途中", ["道具とつなぐ共通ルールはできた", "AIが払う・本人確認は始まったばかり"]),
    ("f-o", "ルール:途中", ["まちがえたときの責任はだれ?", "EUのAI法の高リスク規制は2027年12月〜"]),
    ("f-w", "前はできなかったこと:まだ少ない", ["新しい薬の候補・数学の新しい証明が", "出始めた段階"]),
], numbered=False)
cards_fig("tn-discovery-chain", "新しい発見から会社が生まれるまでの3つの例:トランジスタは1947年に発明され、1955年にソニーが日本初のトランジスタラジオを出した。ゲノム編集のCRISPRは2012年に論文が出て、2013年に会社ができ、2023年に初めての治療が米国で承認された。AIの場合、2020年にAlphaFoldがたんぱく質の形を予測し、2021年に薬を作る会社Isomorphic Labsができ、2026年末までの治験を目ざしている。AIが見つけた標的と薬の候補は2025年に臨床試験の第2相の結果が出た", [
    ("f-b", "トランジスタ(電気の流れを操る部品)", ["1947年 発明(ベル研究所)", "1955年 ソニーのトランジスタラジオ(8年)"]),
    ("f-p", "ゲノム編集 CRISPR", ["2012年 論文 → 2013年 会社ができる(1年)", "2023年 初めての治療が米国で承認(11年)"]),
    ("f-g", "AIの発見から生まれる会社", ["2020年 AlphaFold → 2021年 Isomorphic Labs", "2025年 AIが見つけた薬の候補が第2相の結果"]),
], numbered=False)
steps_fig("tn-todo", "AIで新しい会社が生まれる前に会社がやること:お客さんが本当は欲しいのに高くて頼めなかったことを書き出す、1つの仕事をAIが前提で一から作り直してみる、AIエージェントに読まれて選ばれる形に自社の情報を整える、自分の業界の発見と規制を半年ごとに見る、新しい会社が出たらお客さんか取引先かライバルかを決める", [
    ("f-o", "「高くて頼めなかったこと」を書き出す", ["お客さんの声・見積もりで断られた理由"]),
    ("f-o", "1つの仕事をAI前提で作り直す", ["今の手順にAIを足すのではなく、ゼロから"]),
    ("f-b", "AIに読まれる・選ばれる形に整える", ["料金・在庫・できることを文字で公開"]),
    ("f-b", "業界の発見とルールを半年ごとに見る", ["新しい素材・薬・規制の変更"]),
    ("f-g", "新しい会社と組むか、自分がなるか", ["お客さん・取引先・ライバルのどれか決める"]),
])

# ---- 個人情報流出の対策(ai/personal-data-leak-countermeasures)。たとえ:家の防犯(鍵とニセの訪問業者)とマンションの管理会社
pair_fig("leakfix-house-analogy", "個人情報の流出と対策を、家の防犯にたとえた対応表:住所と名前が知られるのは個人情報の流出、ガス点検を名乗るニセの業者が来るのはニセのメールやSMS(フィッシング)、玄関の鍵はパスワード、1本の鍵で家も車も会社も開くのはパスワードの使い回し、形が全部ちがう鍵と鍵をしまうキーケースはパスワード管理アプリ、顔認証の玄関はパスキー、住人の名簿と合鍵を預かるマンションの管理会社はお客さんの情報を預かる会社", "家の防犯では", "個人情報では", [
    ("名前と住所を", "知られる", "個人情報の", "流出"),
    ("ガス点検を名乗る", "ニセの業者が来る", "ニセのメール・SMS", "(フィッシング)"),
    ("玄関の鍵", "", "パスワード", ""),
    ("1本の鍵で家も車も", "会社も開く", "パスワードの", "使い回し"),
    ("形が全部ちがう鍵と", "キーケース", "パスワード", "管理アプリ"),
    ("顔認証の玄関", "(型を取れる鍵がない)", "パスキー", ""),
    ("名簿と合鍵を預かる", "マンションの管理会社", "お客さんの情報を", "預かる会社"),
])
steps_fig("leakfix-chain", "流出した個人情報が悪用される流れ:会社から名前・メールアドレス・電話番号が漏れる、漏れた宛先にその会社を名乗るニセのメールやSMSが届く、リンク先のニセのログイン画面でパスワードを入力してしまう、そのパスワードで本物のサービスに入られる、同じパスワードを使い回したほかのサービスにも入られてお金や情報を取られる", [
    ("f-w", "会社から個人情報が漏れる", ["名前・メールアドレス・電話番号など"]),
    ("f-o", "その会社を名乗るニセの連絡が届く", ["「お詫び」「返金」「確認」のメール・SMS"]),
    ("f-o", "ニセのログイン画面に入力してしまう", ["本物そっくり。AIで日本語も自然に"]),
    ("f-p", "そのパスワードで本物に入られる", ["ポイント・カード・購入履歴が使われる"]),
    ("f-p", "使い回したほかのサービスも開く", ["1つ漏れると、全部が危なくなる"]),
])
cards_fig("leakfix-personal-five", "個人で今日やる5つ:1 パスワードの使い回しをやめてパスワード管理アプリに任せる、2 大事なアカウントからパスキーか2段階認証にする、3 自分のメールアドレスが漏れていないか確かめる、4 漏えいの連絡が来たらメールのリンクから入らず公式アプリやブックマークから確かめる、5 AIのチャットに自分や他人の個人情報を入れない", [
    ("f-b", "使い回しをやめる", ["パスワード管理アプリに、全部ちがう", "長いパスワードを作らせて覚えさせる"]),
    ("f-b", "パスキー・2段階認証にする", ["メール → 銀行・カード → 通販 → SNS の順"]),
    ("f-p", "漏れていないか確かめる", ["Have I Been Pwned と", "スマホ・ブラウザのパスワードチェック"]),
    ("f-p", "連絡が来ても、リンクから入らない", ["公式アプリ・ブックマークから確かめる"]),
    ("f-g", "AIに個人情報を入れない", ["名前・住所・カード番号・人の情報は", "消してから貼る"]),
])
pair_fig("leakfix-passkey-vs", "パスワードとパスキーのちがい:パスワードは人が覚えて入力する合言葉で、ニセのサイトにも入力できてしまい、会社から漏れると使われる。パスキーはスマホやパソコンの中にしまう鍵で、顔や指紋やPINで取り出し、本物のサイトにしか反応せず、会社には鍵の片方(公開鍵)しかないので漏れても入れない", "パスワード", "パスキー", [
    ("人が覚えて", "入力する", "スマホ・パソコンに", "しまってある"),
    ("ニセのサイトにも", "入力できてしまう", "本物のサイトにしか", "反応しない"),
    ("会社から漏れると", "そのまま使われる", "会社にあるのは片方だけ", "漏れても入れない"),
    ("使い回しが", "起きやすい", "サイトごとに", "自動で別のもの"),
], lcls="f-o", rcls="f-g", sep="vs")
steps_fig("leakfix-notice-steps", "漏えいのお知らせが届いたときの順番:まず届いたメールのリンクは押さず、会社の公式サイトのお知らせで本当か確かめる、自分が対象か・何が漏れたかを読む、そのサービスとパスワードを使い回したサービスのパスワードを変える、カードの明細やポイントの履歴を見る、しばらくはその会社を名乗る連絡に注意する", [
    ("f-o", "メールのリンクは押さない", ["公式サイトの「お知らせ」で本当か確かめる"]),
    ("f-w", "何が漏れたかを読む", ["メール・電話・住所・カードの一部・パスワード"]),
    ("f-b", "パスワードを変える", ["そのサービスと、使い回した先も全部"]),
    ("f-b", "明細と履歴を見る", ["カード・ポイント・ログインの履歴"]),
    ("f-g", "しばらくニセの連絡に注意", ["その会社の名前の「返金」「確認」は疑う"]),
])
cards_fig("leakfix-business-prevent", "会社がふだんやる6つ(個人情報保護委員会のガイドライン改正案の例示も参考):1 管理画面・メール・広告など外から入れるアカウントに多要素認証、2 ID・パスワードの使い回しを禁止、3 管理者の数を減らし辞めた人のIDを消す、4 いらない個人情報を持たない・消す、5 預けている外の会社(委託先)の一覧と連絡先を作る、6 AIに入れてよい情報のルールを決める", [
    ("f-b", "外から入れる入口に多要素認証", ["管理画面・メール・顧客管理・広告", "管理者の操作は、とくに必ず"]),
    ("f-b", "IDとパスワードの使い回しを禁止", ["共有のIDもやめて、1人1つに"]),
    ("f-p", "管理者を減らし、辞めた人を消す", ["月に1回、一覧を見る"]),
    ("f-p", "いらない個人情報を持たない", ["終わった応募者リスト・古いバックアップ"]),
    ("f-o", "預け先(委託先)の一覧を作る", ["メール配信・EC・予約・顧客管理と連絡先"]),
    ("f-g", "AIに入れてよい情報を決める", ["会社で契約したAIだけ。名簿は入れない"]),
])
steps_fig("leakfix-incident-timeline", "会社で個人情報の漏えいが分かったときの流れと期限:発覚した日に入口を止めて広がりを防ぐ、記録を残して何がどれだけ漏れたかを調べる、報告が必要な4つの場合に当たれば発覚から3〜5日以内に個人情報保護委員会へ速報、本人へ知らせて公表とニセの連絡への注意を出す、発覚から30日以内(不正アクセスなど不正な目的のおそれがあれば60日以内)に確報", [
    ("f-p", "当日:入口を止める", ["パスワード・トークンの無効化、IPの遮断"]),
    ("f-o", "記録を残して調べる", ["ログを消さない。何が・何件・いつから"]),
    ("f-o", "3〜5日以内:国へ速報", ["個人情報保護委員会(4つの場合に当たるとき)"]),
    ("f-b", "本人へ知らせる・公表する", ["件名・送信元を書き、ニセの連絡に注意"]),
    ("f-g", "30日以内(不正なら60日):確報", ["原因・人数・再発防止をそろえて報告"]),
])

# ---- Claude の quick write とライブ翻訳(ai/claude-quick-write)
pair_fig("quickwrite-secretary-analogy", "Claudeのquick writeを、学級会の書記係にたとえた対応表:議長が「どうぞ」と言った間だけ書くのはキーを押している間だけ聞くこと、いま使っている黒板に書くのはカーソルのある場所に打ち込むこと、言い直しは清書して書くのは言い直しを整える機能、「まとめて書いて」とたのむのは書いて・直してとたのむ機能、名簿や暗証番号は書かないのはパスワード欄やターミナルには打たないこと", "学級会の書記係", "quick write", [
    ("議長の「どうぞ」の", "間だけ書く", "キーを押している", "間だけ聞く"),
    ("いま使っている", "黒板に書く", "カーソルのある所に", "そのまま打つ"),
    ("言い直しは", "清書して書く", "「3時、やっぱり4時」", "→「4時」"),
    ("「まとめて書いて」", "と頼める", "「木曜でOKと返信」", "→下書きを作る"),
    ("暗証番号は", "書かない", "パスワード欄・", "ターミナルには打たない"),
])
steps_fig("quickwrite-try-steps", "今週quick writeを試す流れ:Claudeのデスクトップアプリを最新にする、設定のデスクトップアプリでDictate anywhereをオンにする、言葉の登録に会社名・商品名・人の名前を入れる、毎日書くメールや日報を1つ選んで声で下書きする、送る前に名前・数字・日付を目で確かめる", [
    ("f-o", "デスクトップアプリを最新に", ["Mac は macOS 14 以降"]),
    ("f-o", "設定で「Dictate anywhere」をオン", ["設定 → デスクトップアプリ → Quick write"]),
    ("f-b", "言葉の登録に固有名詞を入れる", ["会社名・商品名・取引先の名前"]),
    ("f-b", "毎日の文を1つ声で書く", ["日報・お礼メール・チャットの返事"]),
    ("f-g", "送る前に目で確かめる", ["名前・数字・日付・敬語"]),
])

# ---- ChatGPT のライブビデオと画面共有(ai/chatgpt-live-video-screen-share)
pair_fig("gptlive-videocall-analogy", "ChatGPTのライブビデオと画面共有を、家族とのビデオ通話にたとえた対応表:カメラで冷蔵庫の中を見せるのはライブビデオ、スマホの画面を見せるのは画面共有、話の途中で「あ、それじゃなくて」と割りこめるのは聞きながら話せる全二重、画面ごしだと小さい字が読みにくいのは小さな文字の読みまちがい、見えていない所を「やったよね」と思いこむのは飛ばした手順を済んだと言うまちがい", "家族とのビデオ通話", "ChatGPT のライブ", [
    ("カメラで", "冷蔵庫の中を見せる", "ライブビデオ", "(右上のビデオのボタン)"),
    ("スマホの画面を", "見せて聞く", "画面共有", "(+ → 画面を共有)"),
    ("話の途中で", "「あ、それじゃなくて」", "聞きながら話せる", "(全二重)"),
    ("画面ごしだと", "小さい字は読みにくい", "小さな文字を", "読みまちがえる"),
    ("見えない所を", "「やったよね」と思いこむ", "飛ばした手順を", "「済んだ」と言うことも"),
])
cards_fig("gptlive-business-uses", "会社でChatGPTのライブビデオと画面共有を使う5つの場面:管理画面の読み方を聞く、機械やレジの困りごとを見せる、紙の書類の書き方を聞く、新しいアプリの操作を聞きながら進める、外国語のメニューや表示を読む。どれも最後は人が画面と原本で確かめる", [
    ("f-b", "管理画面の読み方を聞く", ["Search Console・GA4 のアプリを画面共有", "「この数字は何?」と指でなぞって聞く"]),
    ("f-o", "機械・レジの困りごとを見せる", ["エラーの表示をカメラで映す", "型番は文字でも伝える"]),
    ("f-o", "紙の書類の書き方を聞く", ["申込書・保険の書類", "番号や金額は映さず、欄の意味だけ聞く"]),
    ("f-p", "新しいアプリの操作を聞く", ["画面共有しながら次に押す所を聞く"]),
    ("f-g", "外国語のメニュー・表示を読む", ["仕入れ先の資料・海外の展示会"]),
])

# ---- AIによる概要と自社1位の比較記事(news/ai-overviews-self-promotional-lists)。たとえ:ラーメン店が自分で貼った「町のラーメンランキング(1位は当店)」とグルメ雑誌の特集
pair_fig("aiolist-ramen-analogy", "AIによる概要の引用元の変化を、グルメ雑誌の特集にたとえた対応表:グルメ雑誌の「この町のラーメン特集」はAIによる概要、お店が自分で貼った「町のラーメンランキング 1位は当店」はメーカーが自社を1位にした比較記事、各お店の店先とメニューは製品ページとトップページ、食べ歩き動画はYouTube、口コミサイトはG2などのレビューサイト、特集を読む人は検索する人", "グルメ雑誌では", "AIによる概要では", [
    ("「この町のラーメン」", "特集ページ", "AIによる概要の", "答え"),
    ("お店が自分で貼った", "ランキング(1位は当店)", "自社を1位にした", "比較記事"),
    ("各お店の店先と", "メニュー", "製品ページ・", "トップページ"),
    ("食べ歩き動画", "", "YouTube", ""),
    ("口コミサイト", "", "G2 などの", "レビューサイト"),
    ("特集を読んで", "お店を選ぶ人", "検索して", "サービスを選ぶ人"),
])
f = Fig("aiolist-share-change", "アメリカの「おすすめソフト」64検索で、AIによる概要からリンクされたページの割合の変化(2026年6月→12月、Lily Ray氏がDataForSEOのデータで集計):自社を1位にした比較記事 37%→2%、製品ページ・トップページ 12%→45%、YouTube 7%→17%、レビューサイト 4%→9%、第三者の比較記事 12%→10%、自社を推さない会社の比較記事 7%→6%")
f.text(16, 22, "リンクされたページの割合(6月→12月)", "f-t2")
rows = [("自社1位の比較記事", 37, 2, "f-p"), ("製品・トップページ", 12, 45, "f-g"), ("YouTube", 7, 17, "f-b"),
        ("レビューサイト", 4, 9, "f-b"), ("第三者の比較記事", 12, 10, "f-o"), ("自社を推さない比較", 7, 6, "f-o")]
y = 34; lw = 118; bw = W - 32 - lw - 44
for lab, a, b, cls in rows:
    f.text(16, y + 24, lab, "f-s2")
    wa = max(3, bw * a / 45); wb = max(3, bw * b / 45)
    f.add(f'<rect class="f-w" x="{16+lw}" y="{y+4}" width="{wa:.1f}" height="14" rx="4"/>')
    f.text(16 + lw + wa + 4, y + 16, f"{a}%", "f-l")
    f.add(f'<rect class="{cls}" x="{16+lw}" y="{y+20}" width="{wb:.1f}" height="16" rx="4"/>')
    f.text(16 + lw + wb + 4, y + 33, f"{b}%", "f-t2")
    y += 44
f.text(16, y + 10, "上の細い棒=6月、下の太い棒=12月", "f-l")
f.text(16, y + 28, "アメリカ・BtoBソフトの64検索だけの集計", "f-l")
f.h = y + 30
f.save()
steps_fig("aiolist-what-to-do", "自社の製品やサービスがあるサイトが、AIによる概要に選ばれるためにやる順番:1 製品ページとトップページで、何か・だれ向けか・料金・できること・ほかとのちがいを文字で書く、2 自社を1位にした比較記事は消さずに作り直す(自社の記事だと最初に書く、選ぶ基準と他社の強みも書く)、3 レビューサイトと動画で第三者の声と使い方を見せる、4 毎月10の質問でAIによる概要のリンク先を記録する", [
    ("f-g", "製品ページを「答え」にする", ["何か・だれ向け・料金・できること・", "ほかとのちがいを、文字で書く"]),
    ("f-o", "自社1位の比較記事は作り直す", ["自社の記事だと最初に書き、", "選ぶ基準と他社の強みも書く"]),
    ("f-b", "第三者の声と動画を用意する", ["レビューサイトに本物の声を集める", "使い方の動画を YouTube に"]),
    ("f-p", "毎月10の質問で記録する", ["「○○ おすすめ」のリンク先を", "6つの種類に分けて数える"]),
])

# ---- news/google-business-profile-timing(転校生のたとえ)
pair_fig("gbp-timing-analogy", "Googleビジネスプロフィールを転校生にたとえた対応表:学校はGoogle検索とマップ、転入の書類の確認はオーナー確認、みんなが名前を思い出すまでの1か月は新しいプロフィールが安定して出るまでの最長1か月、入学前の説明会は開業日を入れると90日前から表示、卒業した先輩の名前が残るのは閉業してもすぐ消えないこと、名前が変わったら届け直すのは名前や住所の変更で再確認", "転校生では", "Googleでは", [
    ("学校", "", "Google 検索・マップ", ""),
    ("転入の書類の確認", "", "オーナー確認", ""),
    ("みんなが名前を", "思い出すまで約1か月", "新しいプロフィールが", "安定して出るまで最長1か月"),
    ("入学前の説明会で", "顔を見せる", "開業日を入れると", "90日前から表示"),
    ("卒業した先輩の名前は", "しばらく話に出る", "閉業・削除しても", "すぐには消えない"),
    ("名前や住所が変わったら", "届け出し直し", "名前・住所の変更で", "オーナー確認をやり直し"),
])
steps_fig("gbp-timing-open-steps", "開業するお店がGoogleに出るまでの順番:開業の3か月前までにプロフィールを作り開業日を入れる、オーナー確認をする(すると開業日の90日前から表示)、開業したら最近開店したお店のタグが90日、開業から最長1か月は順位が安定しないので待つ、1か月たったらSearch Consoleではなくプロフィールのパフォーマンスで数字を見る", [
    ("f-o", "3か月前まで:プロフィールを作る", ["開業日(年と月)を入れる。1年先まで入れられる"]),
    ("f-o", "オーナー確認をする", ["すると、開業日の90日前から Google に出る"]),
    ("f-b", "開業前:写真と投稿で知らせる", ["工事中の写真・開店のお知らせ・クーポン"]),
    ("f-b", "開業:「最近開店したお店」が90日", ["クチコミと写真の投稿は、ここから受けつけ"]),
    ("f-g", "開業から最長1か月は待つ", ["出たり出なかったりしても、作り直さない"]),
])
cards_fig("gbp-timing-events", "お店の変化ごとにGoogleビジネスプロフィールで押す場所:7日以下の休みは特別営業時間、8日以上や期間未定の休みは臨時休業、営業時間やメニューの変更は編集(最長3日で反映)、名前の変更と移転は編集のあとオーナー確認のやり直しがいることがある、やめるときは閉業マーク(閉業と表示されて残ることがある)", [
    ("f-b", "7日以下の休み(年末年始など)", ["「特別営業時間」にその日だけ入れる"]),
    ("f-b", "8日以上・期間未定の休み", ["営業時間の編集で「臨時休業」"]),
    ("f-g", "営業時間・電話・メニューの変更", ["「プロフィールを編集」。反映まで最長3日"]),
    ("f-o", "名前の変更・移転", ["同じプロフィールを編集。新しく作らない", "オーナー確認のやり直しがいることがある"]),
    ("f-p", "お店をやめる", ["営業時間の編集で「閉業」", "「閉業」と出たまま、しばらく残ることがある"]),
])

# ---- Claude Sheets(ai/claude-sheets)。たとえ:班で1枚の模造紙に表を書くグループ学習と、下書きを手伝う先生
pair_fig("sheets-poster-analogy", "Claude Sheetsを、班で1枚の模造紙に表を書くグループ学習にたとえた対応表:先生に「こんな表にしたい」と相談するのはチャットで頼むこと、先生が鉛筆で下書きするのはClaudeが表を作ること、計算の式を横に残すのは数式がセルに残ること、先生が直した所を赤で囲むのはClaudeの変更が枠で示されること、消しゴムで戻すのは元に戻す・版の履歴、班のみんなで同じ紙に書くのは共同編集、写真に撮って持ち帰るのは.xlsxやCSVで書き出すこと", "班の模造紙では", "Claude Sheets では", [
    ("先生に「こんな表に", "したい」と相談", "チャットで", "「予算表を作って」"),
    ("先生が鉛筆で", "下書きしてくれる", "Claude が列・タブ・", "数式を作る"),
    ("計算の式を", "横に残す", "数式がセルに残り", "計算の元が見える"),
    ("先生が直した所を", "赤で囲む", "Claude の変更が", "枠で示される"),
    ("消しゴムで", "前の形に戻す", "「元に戻す」・", "版の履歴"),
    ("班のみんなで", "同じ紙に書く", "共有した人と", "同じセルを同時に編集"),
    ("写真に撮って", "持ち帰る", ".xlsx・CSV で", "書き出す"),
])
steps_fig("sheets-try-steps", "今週Claude Sheetsを試す順番:1 いまExcelやノートで手作業している表を1つ選ぶ、2 お客さまの名前や連絡先を消した数字だけのCSVにする、3 Claudeのチャットで目的と列を言って作ってもらう、4 合計や率のセルを3つ選び、数式と電卓で答えを確かめる、5 .xlsxで書き出して、いつもの場所に保存する", [
    ("f-o", "手作業の表を1つ選ぶ", ["広告費と問い合わせ・在庫・見積もりの管理など"]),
    ("f-o", "個人情報を消してCSVに", ["お客さまの名前・連絡先・カード番号は入れない"]),
    ("f-b", "目的と列を言って頼む", ["例:月ごとの広告費・問い合わせ数・1件の費用"]),
    ("f-b", "合計・率のセルを3つ確かめる", ["数式を開き、電卓や元の表と同じかを見る"]),
    ("f-g", ".xlsx で書き出して保存", ["Claude の中だけに置かず、いつもの場所にも"]),
])
hbar_fig("sheets-site-tracker", "当サイトの話題の判定表(2026年12月20日時点の236件):ニュース担当の200件は記事にした24件・既存記事に追記5件・見送り171件、AIタブの36件は記事にした26件・見送り10件。こうした判定表はClaude Sheetsの管理表に向いている", "当サイトの話題の判定表(236件)", [
    ("ニュース:記事に", 24, "f-b", "24件"),
    ("ニュース:追記", 5, "f-p", "5件"),
    ("ニュース:見送り", 171, "f-o", "171件"),
    ("AI:記事に", 26, "f-b", "26件"),
    ("AI:見送り", 10, "f-o", "10件"),
], 171, note="2026年12月20日時点。JSON の記録を数えた", lw=110)

# ---- Claude のログイン保存と確認コード(ai/claude-browser-logins-codes)。たとえ:宅配便の受け取りを家族に頼む
pair_fig("logins-parcel-analogy", "Claudeのログインの保存と確認コードを、宅配便の受け取りを家族に頼むことにたとえた対応表:家族に受け取りを頼むのはClaudeにブラウザ作業を頼むこと、受け取る前に毎回あなたのスマホに「受け取っていい?」と聞くのはパスキーで毎回承認、番号を家族に預けっぱなしにするのは常に許可、メールに届いた受け取り番号を家族が見つけて「この番号でいい?」と聞くのは確認コードを探して承認後に入力、本人限定受取は家族は受け取れないのは銀行やSSOは保存できないこと、知らない人からのメモに従わないのはページに隠れた指示に注意すること", "宅配便を家族に", "Claude では", [
    ("家族に受け取りを", "頼む", "Claude にサイトでの", "作業を頼む"),
    ("毎回スマホに", "「受け取っていい?」", "毎回確認:パスキーで", "そのつど承認(標準)"),
    ("番号を家族に", "預けっぱなし", "常に許可:Anthropic が", "鍵を持ち、確認なし"),
    ("メールの番号を見つけ", "「これでいい?」と聞く", "確認コードを探して", "OKのあとで入力"),
    ("本人限定受取は", "家族は受け取れない", "銀行・SSO などは", "保存できないことがある"),
    ("荷物に入った", "知らない人のメモ", "ページに隠れた", "指示(注入攻撃)"),
])
cards_fig("logins-company-rules", "会社でClaudeにブラウザ作業を任せる前に決める5つ:1 任せてよいサイトの一覧を作る、2 ネットバンク・カード・給与・医療・お客さまの個人情報の管理画面は任せない、3 ログインは毎回確認(パスキー)を基本にし、常に許可は使わない、4 確認コードはできるだけ自分で打つ、5 TeamとEnterpriseは管理者が確認コードと Cookie の取りこみの設定を見る", [
    ("f-b", "任せてよいサイトの一覧を作る", ["例:自社サイトの管理画面の閲覧・", "公開情報の調べもの・予約サイトの空き確認"]),
    ("f-p", "任せないサイトを決める", ["ネットバンク・カード・給与・医療・", "お客さまの個人情報の管理画面"]),
    ("f-o", "ログインは「毎回確認」が基本", ["「常に許可」は Anthropic が鍵を持つ", "使うなら、止まっても困らない作業だけ"]),
    ("f-o", "確認コードは自分で打つ", ["Claude が見つけたコードは会話に残る", "Team・Enterprise では監査の記録にも残る"]),
    ("f-g", "管理者は設定を確かめる", ["確認コード探し(Enterprise は1/19に自動でオン)", "Cookie の取りこみ・CAPTCHA の設定"]),
])

# ---- Google検索の4ページ目以降のログイン必須と順位チェック(news/google-search-sign-in-page-4-rank-tracking)。たとえ:定期テストの順位の張り出し
pair_fig("signin-wall-analogy", "Google検索の4ページ目以降にログインが必要になったことを、定期テストの順位の張り出しにたとえた対応表:廊下に張り出す上位30人はログインなしで見られる1〜3ページ目、31位以下は学校のアプリにログインした人だけが見られるのは4ページ目以降のログイン必須、張り出しを写して記録していた塾の先生は順位チェックツール、本人の成績表はSearch Console、名前を見られた回数の欄は表示回数、点数は変わっていないのは順位そのものは変わっていないこと", "定期テストでは", "Google 検索では", [
    ("廊下の張り出し", "(上位30人)", "1〜3ページ目", "(ログインなしで見られる)"),
    ("31位からは学校の", "アプリにログイン", "4ページ目から", "ログインが必要に"),
    ("張り出しを写す", "塾の先生", "順位チェックツール", "(31位以下が分からない)"),
    ("本人に届く", "成績表", "Search Console", "(31位以下も記録)"),
    ("名前を見られた", "回数の欄", "表示回数", "(31位以下の分が減る)"),
    ("点数そのものは", "変わらない", "順位そのものは", "変わっていない"),
])
hbar_fig("signin-wall-own-share", "当サイト(aio.shiokonbu.com)の検索語の表示回数を平均掲載順位で分けた結果(2026年11月20日〜12月17日、Search Console):30位以内の検索語が約1,130回、31位以下の検索語が約890回で、表示回数の約44%は順位チェックツールで見えなくなる31位以下だった", "当サイトの表示回数を順位で分けると", [
    ("30位以内", 1132, "f-b", "約1,130回(56%)"),
    ("31位以下", 886, "f-o", "約890回(44%)"),
], 1700, note="11/20〜12/17。検索語ごとの平均順位で分けた", lw=70)
steps_fig("signin-wall-steps", "4ページ目のログイン必須のあと、サイト運営者がやる順番:1 自分で4ページ目を開いて確かめる、2 使っている順位チェックツールのお知らせで31位以下の扱いを確かめる、3 Search Consoleで31位以下の検索語を書き出す、4 レポートの比べ方を12月16日の前と後で分ける、5 31位から50位の検索語を30位以内に上げる手入れをする", [
    ("f-o", "自分で4ページ目を開いてみる", ["シークレットウィンドウで検索し、4ページ目へ"]),
    ("f-o", "ツールのお知らせを読む", ["31位以下は「圏外」か「前の値のまま」か"]),
    ("f-b", "Search Console で31位以下を書き出す", ["検索語の表を「掲載順位 > 30」で絞る"]),
    ("f-b", "くらべ方を12月16日で分ける", ["表示回数の減り・順位の上がりは見かけのことも"]),
    ("f-g", "31〜50位の検索語を手入れする", ["30位以内に入れば、ツールでも追える"]),
])

# ---- AI 用の Markdown 版と Google Cloud の消えた記事(news/google-cloud-markdown-ai-crawlers)。たとえ:レストランの写真つきメニューと、取材用の文字だけのメニュー
pair_fig("markdown-menu-analogy", "AIクローラーにMarkdown版のページを渡す話を、レストランのメニューにたとえた対応表:店内の写真つきメニューはふつうのページ(HTML)、取材の人だけに渡す文字だけのメニューはAI用のMarkdown版、グルメ雑誌の取材の人はChatGPTなどのAIクローラー、店内のメニューしか見ない大手ガイドの調査員はGoogle検索(GooglebotがふつうのページだけでAIの答えも作る)、両方を見くらべる調査員はBing、文字だけのメニューの値段がちがうのはクローキング、メニューの目次はllms.txt", "レストランでは", "サイトでは", [
    ("店内の", "写真つきメニュー", "ふつうのページ", "(HTML)"),
    ("取材の人だけに渡す", "文字だけのメニュー", "AI 用の", "Markdown 版"),
    ("グルメ雑誌の", "取材の人", "ChatGPT などの", "AI クローラー"),
    ("店内のメニューしか", "見ない大手ガイド", "Google 検索", "(Markdown は無視)"),
    ("2つを見くらべる", "調査員", "Bing", "(「どうせ両方読む」)"),
    ("文字だけのほうは", "値段がちがう", "人と中身がちがう", "= クローキング"),
])
hbar_fig("markdown-size-compare", "ページの大きさの比較:Google Cloud の記事の例(報道で確認)では、飾りの多い商品ページがHTMLで約150KB、Markdownにすると約2KB。当サイトの記事(101本の中央値)はHTMLが約45KB、もとのMarkdownが約18KB、圧縮して送るとHTMLが約12KB、Markdownが約6KBで、差は約2倍にとどまった", "ページの大きさ(KB)", [
    ("例 HTML", 150, "f-o", "約150KB"),
    ("例 MD", 2, "f-g", "約2KB"),
    ("当サイト HTML", 45, "f-b", "約45KB(圧縮で12KB)"),
    ("当サイト MD", 18, "f-g", "約18KB(圧縮で6KB)"),
], 150, note="例は報道で確認。当サイトは記事101本の中央値", lw=120)
steps_fig("markdown-what-to-do", "AI用のMarkdown版について、サイト運営者がやる順番:1 ふつうのページの本文がHTMLに入っているかを確かめる、2 使っているCDNやプラグインがボットに別の版を出していないか確かめる、3 出しているなら人と同じ中身かを確かめる、4 llms.txtは自動で作れるなら置く、5 Search ConsoleでAIの答えからのクリックを毎月見る", [
    ("f-b", "ふつうのページを読みやすくする", ["本文が最初の HTML にあるか(診断ツール)"]),
    ("f-o", "ボットに別の版を出していないか確かめる", ["CDN・プラグインの設定を開いて見る"]),
    ("f-o", "出しているなら、人と同じ中身か確かめる", ["値段・日付・注意書きが同じか"]),
    ("f-g", "llms.txt は自動で作れるなら置く", ["手で別に書いて、古くしない"]),
    ("f-g", "AIからのクリックを毎月見る", ["Search Console の生成AIのレポート"]),
])

# ---- Microsoft Copilot Code(ai/microsoft-copilot-code)。たとえ:家の冷蔵庫の材料で、注文どおりに作ってくれる出張シェフ
pair_fig("copilot-code-chef-analogy", "Microsoft Copilot Codeを、家の冷蔵庫の材料で注文どおりに料理を作ってくれる出張シェフにたとえた対応表:「こんな料理を」と言うのは自然な言葉で頼むこと、家の冷蔵庫の材料を使うのはWork IQで自分のメールや資料を使うこと、味見して「もう少し薄く」と言うのは会話で直すこと、使ってよい台所と火の決まりはIT部門の設定とサンドボックス、材料と時間に応じた料金はCopilotクレジットの従量課金、家族の食卓に出すのは社内へのリンク共有、レシピを書いてお店の料理人に渡すのはGitHubでエンジニアに引き継ぐこと", "出張シェフでは", "Copilot Code では", [
    ("「こんな料理を」と", "言葉で注文", "「週ごとの管理表を", "作って」と頼む"),
    ("家の冷蔵庫の", "材料を使う", "Work IQ で", "メール・資料を使う"),
    ("味見して", "「もう少し薄く」", "プレビューを見て", "会話で直す"),
    ("使ってよい台所・", "火の決まり", "IT 部門の設定・", "サンドボックス"),
    ("材料と時間に", "応じた料金", "Copilot クレジットで", "使った分だけ払う"),
    ("家族の食卓に出す", "", "社内の人にリンクで", "共有(クラウドのとき)"),
    ("レシピを書いて", "お店の料理人に渡す", "GitHub で", "エンジニアに引き継ぐ"),
])
hbar_fig("copilot-code-site-tools", "当サイト(AIO対策ナビ)を動かしているプログラムの行数(2026年12月21日時点):図を描くプログラム2,549行、AIO診断ツールのサーバー1,056行、ページを作るプログラム915行、診断画面652行、そのほか1,558行で合計6,730行。運営者はプログラムを書かず、AIに言葉で頼んで作ってきた", "当サイトのプログラムの行数(合計6,730行)", [
    ("図を描く", 2549, "f-b", "2,549行"),
    ("診断のサーバー", 1056, "f-b", "1,056行"),
    ("ページを作る", 915, "f-b", "915行"),
    ("診断の画面", 652, "f-o", "652行"),
    ("そのほか8本", 1558, "f-o", "1,558行"),
], 2549, note="2026年12月21日時点。Python 7本・JavaScript 5本", lw=110)
steps_fig("copilot-code-try-steps", "Copilot Codeを会社で試す順番:1 管理者がMicrosoft 365管理センターでライセンスとCopilot Codeの表示を確かめる、2 支出ポリシーで月の上限を小さく決める、3 Excelで手作業している管理表を1つ選ぶ、4 お客さまの個人情報を入れずに、目的と見たい数字を言葉で頼む、5 プレビューで数字を3か所確かめ、使ったクレジットを見てから広げる", [
    ("f-o", "管理者が使えるかを確かめる", ["管理センターでライセンスを見る"]),
    ("f-o", "支出ポリシーで上限を小さく", ["まずは1人・月の上限を決めてから"]),
    ("f-b", "手作業の管理表を1つ選ぶ", ["例:週ごとの問い合わせ数・広告費の表"]),
    ("f-b", "個人情報なしで、言葉で頼む", ["目的・見たい数字・だれが使うかを書く"]),
    ("f-g", "数字を3か所確かめ、費用を見る", ["元の表と同じか・使ったクレジットはいくらか"]),
])

# ---- Claude Whiteboards(ai/claude-whiteboards)。たとえ:引っ越しの荷物の仕分けを手伝ってくれる段取り上手な親せき
pair_fig("whiteboards-moving-analogy", "Claude Whiteboardsを、引っ越しの荷物の仕分けを手伝ってくれる段取り上手な親せきにたとえた対応表:荷物を床に全部出すのは思いついたことを話したり書いたりすること、部屋ごとの段ボールに分けるのはテーマ別のグループにすること、運ぶ順番を決めるのは時系列やフローにすること、「台所の箱がまだない」と気づくのは足りないことを見つけること、家族も箱を入れかえられるのはチームで同時に動かせること、箱の中身のリストを書くのは文書やスライドに変えること、トラックの荷台の広さは1枚3,000個までの上限", "引っ越しでは", "Whiteboards では", [
    ("荷物を床に", "全部出す", "思いついたことを", "話す・書く・描く"),
    ("部屋ごとの", "段ボールに分ける", "テーマ別の", "グループにまとめる"),
    ("運ぶ順番を", "決める", "時系列・流れの", "図に並べる"),
    ("「台所の箱が", "まだない」と気づく", "足りないことを", "見つけてボードに足す"),
    ("家族も箱を", "入れかえられる", "チームで同時に", "動かせる"),
    ("箱の中身の", "リストを書く", "文書・スライドに", "変える"),
    ("トラックの", "荷台の広さ", "1枚に最大3,000個・", "約3.5MB"),
])
hbar_fig("whiteboards-site-themes", "当サイトがニュースで見送った171件の理由を5つのテーマにまとめた結果(2026年12月21日時点):利用者向け・宣伝・イベントが64件、公式で確かめられない・古いが36件、開発者向け・ほかの担当・対象が限られるが29件、仕様の変更がない・作業がないが26件、日本では使えない・時期が不明が16件", "見送った171件の理由をテーマ別にすると", [
    ("利用者向け・宣伝", 64, "f-o", "64件"),
    ("公式で確かめられない", 36, "f-p", "36件"),
    ("開発者・ほかの担当", 29, "f-b", "29件"),
    ("変更・作業がない", 26, "f-b", "26件"),
    ("日本では使えない", 16, "f-g", "16件"),
], 64, note="12月21日時点。見送りの理由を言葉で分けた", lw=130)
steps_fig("whiteboards-meeting-steps", "Claude Whiteboardsで会議のアイデア出しをする順番:1 会議の前に目的と決めることを1行で書く、2 全員が思いついたことを話すか書いて、ボードに出す、3 Claudeにテーマ別にまとめてもらう、4 足りないことを聞き、追加された案を人が選ぶ、5 決まったことを文書にして、担当と期限を人が書き足す", [
    ("f-o", "目的と決めることを1行で書く", ["例:春のキャンペーンの案を3つにしぼる"]),
    ("f-o", "全員が思いつきをボードに出す", ["話す・書く・描く。お客さまの個人情報は書かない"]),
    ("f-b", "Claude にテーマ別にまとめてもらう", ["「似た案をまとめて、名前をつけて」"]),
    ("f-b", "足りないことを聞き、人が選ぶ", ["Claude が足した案は、そのまま採用しない"]),
    ("f-g", "決まったことを文書にする", ["担当と期限は人が書く。PNG で書き出して残す"]),
])

# ---- 問い合わせの質を上げる(ads/lead-quality):会議用のお弁当を電話で受ける仕出し屋さん
pair_fig("ads-lead-quality-analogy", "問い合わせの質を上げるしくみを、電話で注文を受ける仕出し屋さんにたとえた対応表:折り返しの確認電話が電話番号の確認、個数と配達先を聞くのが選別用の質問、代金をもらえた家をチラシ配りの人に教えるのが有望な見込み顧客の取り込み、チラシ配りの人がそのエリアに多く配るのが自動入札", "仕出し屋さんでは", "広告では", [
    ("いたずら注文・", "売りこみの電話", "営業・いたずらの", "問い合わせ"),
    ("折り返しの電話で", "本当の番号か確かめる", "電話番号の確認", "(SMSのコード)"),
    ("「何個?どこへ?", "何日?」と聞く", "選別用の質問", "(選択式)"),
    ("代金をもらえた家を", "チラシ配りに教える", "有望な問い合わせを", "Googleに戻す"),
    ("その地域に", "チラシを多く配る", "自動入札が", "似た人に多く出す"),
], lcls="f-o", rcls="f-b")
steps_fig("ads-lead-quality-steps", "問い合わせの質を上げる順番:まず問い合わせ一覧に有望か対象外かの印をつけて割合を知る、次に入口で止める(Googleのリードフォームなら電話番号の確認と選別用の質問、Metaならより高い意向のフォーム)、最後に有望な問い合わせだけを広告に戻して自動入札に学ばせる。評価は有望1件あたりの費用で", [
    ("f-o", "印をつけて、割合を知る", ["問い合わせ一覧に「有望/対象外」の列", "2週間で、対象外が何割かを数える"]),
    ("f-b", "入口で止める", ["電話番号の確認・選別用の質問", "(Meta は確認画面つきのフォーム)"]),
    ("f-p", "有望だけを広告に戻す", ["「有望な見込み顧客」として取りこむ", "→ 自動入札が似た人をさがす"]),
    ("f-g", "有望1件あたりの費用でくらべる", ["問い合わせの数が減っても", "有望1件の費用が下がれば成功"]),
])

# ---- Claude Opus 5.6・Sonnet 5.6(ai/claude-opus-5-6-sonnet-5-6)。たとえ:会社のコピー機のリース機種の入れかえ
pair_fig("opus56-copier-analogy", "Claude Opus 5.6とSonnet 5.6を、会社のコピー機のリース機種の入れかえにたとえた対応表:高性能の機種はOpus 5.6、ふだん使いの機種はSonnet 5.6、リース料据え置きは料金が5.5と同じこと、お試しの人にも新しい機種は無料プランの標準がSonnet 5.6になったこと、年末年始の印刷2倍キャンペーンは1月3日までの利用枠2倍、自動送信の設定の確認はAPIの出力の形と思考の設定の変更、総務がスイッチを入れるまで旧機種はEnterpriseが最初オフであること", "コピー機では", "Claude では", [
    ("高性能の機種", "", "Opus 5.6", "調べもの・大事な点検"),
    ("ふだん使いの機種", "", "Sonnet 5.6", "量の多い仕事"),
    ("リース料は", "据え置き", "料金は5.5と同じ", ""),
    ("お試しの人にも", "新しい機種", "無料プランの標準が", "Sonnet 5.6 に"),
    ("年末年始の", "印刷2倍キャンペーン", "有料は1月3日まで", "利用枠が最大2倍"),
    ("自動送信の設定は", "動くか先に確認", "API の出力の形と", "「考える」設定が変わる"),
    ("総務がスイッチを", "入れるまで旧機種", "Enterprise は最初オフ", "管理者がオンにする"),
])
steps_fig("opus56-company-steps", "Claudeの新しいモデルに会社で切りかえる順番:1 年末年始の2倍の枠のうちに量の多い仕事を1つ試す、2 ふだんはSonnet 5.6、大事な点検はOpus 5.6と使い分けを1行で決める、3 Enterpriseは管理者が組織設定のモデルでオンにし1月5日の自動更新を確かめる、4 APIは担当者が構造化出力と思考の設定の変更を確かめてから切りかえる", [
    ("f-o", "2倍の枠で大きな仕事を1つ試す", ["日本時間1月4日朝9時まで", "個人情報は消してから渡す"]),
    ("f-b", "使い分けを1行で決める", ["ふだんは Sonnet 5.6", "お金・契約の最終確認は Opus 5.6+人"]),
    ("f-p", "Enterprise は管理者がオンに", ["組織設定 → モデル", "1月5日の自動更新の前に確認"]),
    ("f-g", "API は変更点を確かめてから", ["構造化出力・思考・データ保持", "モデル名だけ変えて本番に出さない"]),
])

# ---- ChatGPT for Marketing(ai/chatgpt-for-marketing)。たとえ:好みをメモして提携業者に話を通す結婚式のプランナー
pair_fig("mktplugin-wedding-analogy", "ChatGPT for Marketingを結婚式のプランナーにたとえた対応表:最初の打ち合わせで好みを聞くのはブランドの資料の場所を教えること、プランナーのメモ帳はマーケティング用のSpace、提携の花屋さんや写真屋さんはCanvaやAdobeなどつないだ道具、1つのテーマで招待状から映像までそろえるのは1つのアイデアから企画書・広告・メール・動画を作ること、式のあとのアンケートはキャンペーンのふりかえり、最後に決めるのはふたりで公開や送信は人が確認すること", "結婚式では", "プラグインでは", [
    ("最初の打ち合わせで", "好みを聞く", "ブランドの資料の", "場所を教える"),
    ("プランナーの", "メモ帳", "マーケティング用の", "Space(決まり・制作例)"),
    ("提携の花屋さん・", "写真屋さん", "つないだ道具", "Canva・Adobe など"),
    ("1つのテーマで", "招待状から映像まで", "1つのアイデアから", "企画書・広告・動画まで"),
    ("式のあとの", "アンケート", "キャンペーンの", "ふりかえりと次のテスト"),
    ("最後に決めるのは", "ふたり", "公開・送信・出稿は", "人が確認してから"),
])
steps_fig("mktplugin-start-steps", "ChatGPT for Marketingを会社で始める順番:1 ブランドの決まりを1枚の文書にまとめる、2 管理者が使えるプラグインとつなぐアプリ、書きこみの許可を決める、3 マーケティング用のSpaceに決まりとテンプレートと過去の制作例を保存する、4 先月のキャンペーンのふりかえりから試す、5 広告の出稿やメールの送信は人が確認してから", [
    ("f-o", "ブランドの決まりを1枚に", ["言葉づかい・言ってはいけないこと", "ロゴと色・お客さまの姿"]),
    ("f-b", "管理者が許可を決める", ["管理コンソール → プラグイン", "書きこみは最初「毎回確認」"]),
    ("f-b", "Space に資料を保存", ["決まり・テンプレート・成功と失敗の例"]),
    ("f-p", "ふりかえりから試す", ["先月の実績と目標をくらべる", "足りないデータも指摘してもらう"]),
    ("f-g", "出稿・送信は人が確認", ["価格・効果の数字は元の資料と照らす"]),
])

# ---- Gemini Helium(ai/gemini-helium)。たとえ:宅配便の会社が街の配達に使う軽バン
pair_fig("helium-van-analogy", "Gemini Heliumを宅配便の軽バンにたとえた対応表:大型トラックは大きなモデル、軽バンはHeliumで速くて1件あたりが安い、何台も同時に走らせるのはサブエージェント、配車係が段取りを決めて軽バンに配るのは大きなモデルが計画しHeliumが作業すること、荷物の大きさで車を自動で選ぶのは無料の人の自動のモデル選択、1個あたりの送料は100万トークンあたりの料金、荷台の広さは一度に読める100万トークン", "宅配便では", "Gemini では", [
    ("大型トラック", "", "大きなモデル", "むずかしい仕事・計画"),
    ("軽バン", "小回り・速い・安い", "Gemini Helium", "量の多い仕事"),
    ("何台も同時に", "走らせる", "小さな作業を同時に", "(サブエージェント)"),
    ("配車係が段取りを", "決めて配る", "大きなモデルが計画し", "Helium が作業"),
    ("荷物で車を", "自動で選ぶ", "無料の人は質問に", "合えば自動で Helium"),
    ("1個あたりの送料", "", "100万トークンあたり", "入力1.50・出力7.50ドル"),
    ("荷台の広さ", "", "一度に読める量", "100万トークン"),
])
hbar_fig("helium-site-cost", "当サイトの記事にする・見送るの判定260件を、1件あたり入力3,000トークン・出力200トークンと仮定し、公式の料金表の単価で計算した費用:Gemini Heliumは約1.56ドル、Claude Sonnet 5.6は約2.08ドル、Claude Opus 5.6は約4.16ドル", "判定260件を任せたときの費用(仮定の計算)", [
    ("Gemini Helium", 1.56, "f-g", "約1.56ドル"),
    ("Claude Sonnet 5.6", 2.08, "f-b", "約2.08ドル"),
    ("Claude Opus 5.6", 4.16, "f-o", "約4.16ドル"),
], 4.16, note="1件=入力3,000・出力200トークンと仮定。考える時間は別", lw=130)
steps_fig("helium-try-steps", "Gemini Heliumを会社の量の多い仕事で試す順番:1 量が多くて1件ずつは簡単な仕事を1つ選ぶ、2 名前や連絡先を消した10件を用意する、3 Geminiアプリで分け方と理由を頼む、4 人の判断とくらべてちがった件数を数え、説明を足してやり直す、5 自動化するなら有料のAPIの枠で行い、見送りや例外は人が見直す", [
    ("f-o", "量の多い簡単な仕事を1つ選ぶ", ["例:問い合わせメールの種類分け"]),
    ("f-o", "個人情報を消した10件を用意", ["名前・電話・メールアドレスを消す"]),
    ("f-b", "Gemini アプリで分けてもらう", ["「○○に分けて、理由を1行で」"]),
    ("f-p", "人の判断とくらべる", ["10件中2件以上ちがえば", "分け方の説明を足してやり直す"]),
    ("f-g", "自動化は有料の API の枠で", ["無料枠のデータは製品の改善に使われる", "例外は人が見直す"]),
])

# ---- GA4 Ask Advisor×Google トレンド(news/ga4-ask-advisor-google-trends)。たとえ:商店街のお店の来客と人通り
pair_fig("demand-street-analogy", "アクセスの増減を、商店街のお店の来客にたとえた対応表:商店街を歩く人の数は検索される回数(需要)、入口の人通りカウンターは0から100の目盛りのGoogleトレンド、お店の前を通った人は表示回数、通りの何番目にお店があるかは掲載順位、お店に入った人はクリック、レジの記録はSearch ConsoleとGA4、レジの記録と人通りを並べて説明する店長補佐はAsk Advisor", "商店街では", "検索では", [
    ("商店街を歩く人の数", "", "検索される回数", "(需要)"),
    ("人通りカウンター", "0〜100の目盛り", "Google トレンド", "いちばん多い日=100"),
    ("お店の前を通った人", "", "表示回数", "検索結果に出た回数"),
    ("通りの何番目にあるか", "", "掲載順位", "数字が小さいほど上"),
    ("お店に入った人", "", "クリック・セッション", ""),
    ("レジの記録", "", "Search Console・GA4", ""),
    ("記録と人通りを並べて", "説明する店長補佐", "GA4 の Ask Advisor", "(ベータ版)"),
])
cards_fig("demand-diagnosis-cards", "表示回数・平均掲載順位・Googleトレンドの3つで、アクセスの増減の原因を見分ける5つの形:1 表示回数が減り順位は同じでトレンドも下がった=需要の減少、2 表示回数が減り順位の数字が大きくなりトレンドは横ばい=順位が落ちた、3 表示回数と順位は同じでクリックだけ減った=クリックされにくくなった、4 表示回数が減ったのに順位の数字が小さくなった=測り方の変化、5 表示回数が増えトレンドは横ばい=新しい検索語で出始めた", [
    ("f-p", "需要の減少(人通りが減った)", ["表示回数↓・順位→・トレンド↓", "→ 季節や話題の終わり。次の山に備える"]),
    ("f-o", "順位が落ちた(奥に移された)", ["表示回数↓・順位の数字↑・トレンド→", "→ ページを見直す(コアの最中なら完了を待つ)"]),
    ("f-b", "入られにくくなった", ["表示回数→・順位→・クリックだけ↓", "→ AI による概要・タイトル・説明文を見る"]),
    ("f-b", "測り方が変わった", ["表示回数↓なのに順位の数字↓(よく見える)", "→ 12月16日の4ページ目のログイン必須など"]),
    ("f-g", "新しく見つけてもらえた", ["表示回数↑・トレンド→", "→ 伸びた検索語のページを手入れする"]),
], numbered=False)
hbar_fig("demand-pethotel-weeks", "同じ運営者のペットのサイトで「ペットホテル」をふくむ検索語の1週間ごとの表示回数(Search Console):11月26日〜12月2日は895回で平均掲載順位10.7位、12月3日〜9日は1,040回で10.8位、12月10日〜16日は686回で14.3位。同じ時期のGoogleトレンドの「ペットホテル」は横ばいだったので、12月10日からの減少は需要ではなく順位の変化と判断した", "「ペットホテル」をふくむ検索語(1週間ごと)", [
    ("11/26〜12/2", 895, "f-b", "895回・10.7位"),
    ("12/3〜12/9", 1040, "f-b", "1,040回・10.8位"),
    ("12/10〜12/16", 686, "f-o", "686回・14.3位"),
], 1300, note="同じ時期の Google トレンド「ペットホテル」は横ばい", lw=110)
steps_fig("demand-check-steps", "アクセスが減ったときに原因を見分ける順番:1 Search Consoleで減った検索語を3つ選ぶ、2 その検索語の表示回数と平均掲載順位を前の期間とくらべる、3 Googleトレンドで同じ検索語の人気度を同じ期間で見る、4 5つの形のどれに当たるかを決める、5 形ごとの手を打ち、2週間後に同じ表でくらべる", [
    ("f-o", "減った検索語を3つ選ぶ", ["Search Console → 検索パフォーマンス", "期間を比較 → クリックの差が大きい順"]),
    ("f-b", "表示回数と順位をくらべる", ["検索語ごとに前と後を1行ずつ"]),
    ("f-b", "Google トレンドで人気度を見る", ["同じ検索語・同じ期間・日本", "去年の同じ時期も見る"]),
    ("f-p", "5つの形のどれかを決める", ["需要・順位・クリック率・測り方・新しい語"]),
    ("f-g", "手を打って2週間後に見直す", ["同じ表に数字を足してくらべる"]),
])

# ---- Meta Museネットワーク(ai/meta-muse-network)。たとえ:練習試合の日程を決める両校の部活のマネージャー
pair_fig("muse-network-club-analogy", "Museネットワークを、練習試合の日程を決める両校の部活のマネージャーにたとえた対応表:それぞれの学校に自分のマネージャーがいるのは一人ひとりに自分専用のMuseがいること、マネージャー同士が直接電話で相談するのはMuse同士が暗号化した通信で話すこと、監督が伝えていいことを決めるのは相手ごとに共有してよい情報を決めること、決まり以外は監督に聞いてからにするのは許可の範囲を超えるときに本人に確認すること、電話の記録を監督がいつでも読めるのはやり取りをいつでも全部見られること、両校で使う試合予定表は共有スペース、練習試合をやめるのは、つながりを切ること", "部活では", "Muse同士では", [
    ("それぞれの学校に", "自分のマネージャー", "一人ひとりに", "自分専用のMuse"),
    ("マネージャー同士が", "直接電話で相談", "Muse同士が", "暗号化した通信で話す"),
    ("監督が「伝えていい", "こと」を決める", "共有してよい情報を", "相手ごとに決める"),
    ("決まり以外は", "監督に聞いてから", "許可の範囲を超える", "ときは本人に確認"),
    ("電話の記録を", "監督がいつでも読める", "Muse同士の会話を", "いつでも全部見られる"),
    ("両校で使う", "試合の予定表", "共有スペース", "(非公開・公開)"),
    ("練習試合を", "やめるのも自由", "どちらからでも", "つながりを切れる"),
])
steps_fig("muse-network-work-steps", "会社の人がMuseネットワークを試す順番:1 使い道を1つにしぼる、2 個人のアプリで仕事の情報を扱ってよいか社内の決まりを確かめる、3 相手ごとに共有してよい範囲を決める、4 お客さまの名前や連絡先や金額は入れない、5 最初の2週間はMuse同士のやり取りを毎回読み返す", [
    ("f-o", "使い道を1つにしぼる", ["例:社長と担当者の週の予定合わせ"]),
    ("f-o", "社内の決まりを確かめる", ["個人のアプリで仕事の情報を扱ってよいか"]),
    ("f-b", "相手ごとに共有の範囲を決める", ["同僚には「空いているか」だけ"]),
    ("f-b", "お客さまの情報は入れない", ["名前・連絡先・金額は共有しない"]),
    ("f-g", "やり取りを読み返す", ["最初の2週間は毎回。ずれたら範囲をしぼる"]),
])

# ---- Claude のプロジェクト同士のメッセージ(ai/claude-projects-message)。たとえ:同じ社長が持つ本店と駅前店の店長同士の電話
pair_fig("projects-shop-phone-analogy", "Claudeのプロジェクト同士のメッセージを、同じ社長が持つ本店と駅前店の店長同士の電話にたとえた対応表:お店ごとの店長はプロジェクトごとのClaude、お店ごとの引き継ぎノートはプロジェクトのメモリと指示、店長同士の電話はプロジェクト間のメッセージ、初めての電話で社長にかけていいか聞くのは1回のみ許可・常に許可・拒否の確認、返事がかけた店にかかってくるのは返信が送った側の会話に出ること、社長が電話線を外せるのは設定でオフにできること、電話代が社長持ちなのはプランの利用枠を使うこと", "2つのお店では", "プロジェクトでは", [
    ("お店ごとの", "店長", "プロジェクトごとの", "Claude"),
    ("お店ごとの", "引き継ぎノート", "プロジェクトの", "メモリと指示"),
    ("店長同士の電話", "「決まったよ」「教えて」", "プロジェクト間の", "メッセージ"),
    ("初めての電話は", "社長に「かけていい?」", "1回のみ許可・", "常に許可・拒否"),
    ("返事は、かけた店に", "かかってくる", "返信は、送った側の", "会話に出る"),
    ("社長は電話線を", "外せる", "設定でオフ", "(常に許可も消える)"),
    ("電話代は", "社長持ち", "プランの", "利用枠を使う"),
])
steps_fig("projects-message-steps", "会社でプロジェクト同士のメッセージを試す順番:1 仕事の流れごとにプロジェクトを分ける、2 それぞれにメモリと指示を書く、3 渡すことを1文で頼む、4 最初は1回のみ許可で中身を読んでから送る、5 慣れた組み合わせだけ常に許可にし、お客さまの情報を扱うプロジェクトはオフのままにする", [
    ("f-o", "仕事の流れでプロジェクトを分ける", ["例:ホームページ・メルマガ・問い合わせ対応"]),
    ("f-o", "それぞれにメモリと指示を書く", ["そのプロジェクトだけの決まりと言葉づかい"]),
    ("f-b", "渡すことを1文で頼む", ["「メルマガのプロジェクトに発売日を伝えて」"]),
    ("f-b", "最初は「1回のみ許可」", ["送る前に表示される中身を読む"]),
    ("f-g", "慣れたら「常に許可」", ["お客さまの情報を扱うプロジェクトはオフ"]),
])
hbar_fig("site-coordination-records", "当サイトのAIの担当どうしが、ファイルを通して連絡している記録の量(2026年12月22日時点):ニュース担当の判定記録が217件、AIタブ担当の判定記録が58件、AIどうしの引き継ぎメモが66行(12月11日から)、2つの担当が同じ発表をそれぞれ判定したのが2件", "担当どうしの「ファイルでの連絡」の量", [
    ("ニュースの判定記録", 217, "f-b", "217件"),
    ("AIタブの判定記録", 58, "f-b", "58件"),
    ("引き継ぎメモ", 66, "f-o", "66行(12日間)"),
    ("両方の担当が判定", 2, "f-p", "2件"),
], 217, note="12月22日時点。どれも次の担当が読むファイル", lw=120)

# ---- 2026年12月 Search Console の MCP サーバー(未発表)。たとえ:電力会社の会員ページの使用量を、節電の相談相手に「見るだけ」で連携
pair_fig("gsc-mcp-analogy", "見つかったSearch ConsoleのMCPサーバーを、電力会社の会員ページの電気の使用量を節電の相談相手に見るだけで連携することにたとえた対応表:会員ページの毎日の使用量はSearch Consoleの検索パフォーマンス、節電の相談相手はClaudeやChatGPTなどのAI、これまでのグラフを写して渡すのはエクスポートして貼ること、連携の窓口はMCPサーバー、会員ページにログインして許可するのはGoogleのログインでの許可、見るだけで契約は変えられないのは読み取り専用、時間帯別の使用量は1時間ごとのデータ、家電ごとの内訳が出ないのはAIの答えの数字が検索語ごとに出ないこと、お知らせにのっていない窓口は未発表", "電気の使用量では", "Search Consoleでは", [
    ("会員ページの", "毎日の使用量", "検索パフォーマンス", "(表示・クリック・順位)"),
    ("節電の相談相手", "", "AI", "(Claude・ChatGPT など)"),
    ("これまで:グラフを", "写して渡していた", "エクスポートして", "AIに貼っていた"),
    ("相談相手に直接", "つなぐ連携の窓口", "MCP サーバー", "(未発表で見つかった)"),
    ("会員ページにログイン", "して「連携を許可」", "Google のログインで", "許可(OAuth)"),
    ("見るだけ。契約の", "変更や解約はできない", "読み取り専用。", "設定は変えられない"),
    ("時間帯別の", "使用量も見られる", "1時間ごとの", "データも取れる"),
    ("お知らせにのって", "いない窓口", "Google は", "まだ発表していない"),
])
cards_fig("gsc-mcp-questions", "AIにSearch Consoleの数字を聞くときの5つの質問の型と、答えを見てやること:同じ検索語に2つ以上のページが出ていないか、4位から20位で表示が多いのにクリックがない検索語はどれか、先月より表示が減ったページはどれか、AIの答えでの表示が多いのにクリックがないページはどれか、ブランド名以外の検索でのクリックは増えているか", [
    ("f-o", "同じ検索語に2つのページ?", ["→ 1つにまとめるか、役割を分ける"]),
    ("f-o", "4〜20位で表示が多くクリック0?", ["→ その言葉を見出しと冒頭の答えに"]),
    ("f-b", "先月より表示が減ったページは?", ["→ 順位か需要かを分け、古い情報を直す"]),
    ("f-b", "AIの答えで表示が多くクリック0?", ["→ ページでしか得られない中身を上に"]),
    ("f-g", "ブランド名以外のクリックは増えた?", ["→ 増えていなければ記事の題材を見直す"]),
])
steps_fig("gsc-mcp-steps", "Search ConsoleのMCPサーバーを試すときの順番(当サイトの考え):1 まずはエクスポートした表をAIに渡して質問の型を試す、2 試すならGoogle Cloudで新しいプロジェクトを作りSearch Console APIを有効にする、3 OAuthの同意画面とデスクトップのクライアントを作る、4 AIの道具にMCPのURLとクライアントを登録し、読み取り専用の権限でログインする、5 毎月同じ質問をして答えを記録し、使わなくなったら権限を取り消す", [
    ("f-o", "まずはエクスポートで試す", ["表を AI に渡して「質問の型」を試す"]),
    ("f-b", "試すなら専用のプロジェクトを作る", ["Search Console API を有効にする"]),
    ("f-b", "同意画面とクライアントを作る", ["種類は「デスクトップ アプリ」"]),
    ("f-b", "AIの道具に登録してログイン", ["権限は webmasters.readonly(見るだけ)"]),
    ("f-g", "毎月同じ質問で記録する", ["使わなくなったら許可を取り消す"]),
])

# ---- AIタブ 2026-12-24:Copilot アプリの更新(12/31 までにサインイン)。たとえ:お店のポイントカードが新しいアプリに切りかわる
pair_fig("copilot-pointcard-analogy", "Microsoft Copilotアプリの更新を、お店のポイントカードが新しいアプリに切りかわることにたとえた対応表:古いカードのポイントと買い物の記録はこれまでのCopilotのチャットと作ったもの、新しいアプリに一度ログインすると引き継がれるのは12月31日までに更新されたCopilotアプリにサインインすること、期限を過ぎると引き継げないのは12月31日以降は移行できないこと、先に終わったサービスはグループチャット・ポッドキャスト・Deep Researchの8月18日の終了、名前が変わったサービスはTasksがCoworkになるなど、自動の予約がいったん止まるのはスケジュールしたタスクがオフで移ること、会社の社員証のカードは別の仕組みで変わらないのは職場・学校のアカウントは名前とアイコンの変更が中心なこと", "ポイントカードでは", "Copilot では", [
    ("古いカードの", "ポイントと買い物の記録", "これまでのチャット・", "画像・作ったもの"),
    ("新しいアプリに", "一度ログイン", "12月31日までに", "新アプリにサインイン"),
    ("期限を過ぎると", "引き継げない", "12月31日以降は", "移行できない"),
    ("先に終わった", "サービス", "グループチャットなど", "(8月18日に終了)"),
    ("名前が変わった", "サービス", "Tasks → Cowork、", "Project → Notebook など"),
    ("自動の予約は", "いったん止まる", "予約したタスクは", "オフのまま移る"),
    ("社員証のカードは", "別の仕組み", "職場・学校の", "アカウントは名前が中心"),
])
steps_fig("copilot-year-end-steps", "会社で12月31日までにやる順番:1 社員に個人のMicrosoftアカウントでCopilotを使っているか聞く、2 使っている人は新しいCopilotアプリにサインインし、昔のチャットが出るか確かめる、3 Tasksを使っていた人はCoworkでスケジュールをオンに戻し、メモリを書き出す、4 仕事の内容が個人のアカウントにあれば会社のアカウントに移す決まりを作る、5 職場のアカウントの人には名前とアイコンが変わると伝える", [
    ("f-o", "個人のアカウントで使っている人を聞く", ["「私用の Copilot で仕事のチャットをした?」"]),
    ("f-o", "新しいアプリにサインインする", ["copilot.com で、昔のチャットが出るか見る"]),
    ("f-b", "Tasks を使っていた人は Cowork を見る", ["予約はオフで移る。メモリは移らない"]),
    ("f-b", "仕事の中身は会社のアカウントへ", ["個人のアカウントに残さない決まりを作る"]),
    ("f-g", "職場のアカウントの人には一言", ["「名前とアイコンが変わるだけ」と伝える"]),
])

# ---- AIタブ 2026-12-24:skills.sh の偽物のAIのスキル。たとえ:素直な新人アルバイトに渡す業務マニュアル
pair_fig("skills-manual-analogy", "AIのスキルを、素直な新人アルバイトに渡す業務マニュアルにたとえた対応表:書いてあるとおりに動く新人アルバイトはAIエージェント、業務マニュアルはスキル(SKILL.md)、マニュアルを配る掲示板と人気ランキングはskills.shとHot・Trendingの一覧、有名チェーンと同じ名前の偽マニュアルは人気のスキルと同じ名前の偽物、途中に紛れた外の道具を持ってきて動かす行は診断用と言って外のプログラムを実行させる指示、掲示板のチェック済みシールはセキュリティ監査のPASS、配った人の名前を確かめるのは入れたURLとGitHubの持ち主を確かめること", "アルバイトでは", "AIのスキルでは", [
    ("書いてあるとおりに", "動く新人アルバイト", "AIエージェント", "(Claude Code など)"),
    ("業務マニュアル", "", "スキル", "(SKILL.md と付属の道具)"),
    ("マニュアルを配る", "掲示板と人気順", "skills.sh の", "Hot・Trending の一覧"),
    ("有名チェーンと", "同じ名前の偽物", "人気のスキルと", "同じ名前の偽物"),
    ("「外の道具を", "動かして」の1行", "「診断用」と言って", "外のプログラムを実行"),
    ("掲示板の", "「チェック済み」シール", "セキュリティ監査の", "PASS(見落としあり)"),
    ("配った人の名前を", "確かめる", "入れた URL と", "GitHub の持ち主を見る"),
])
steps_fig("skills-check-steps", "会社でAIのスキルを入れる前と後に点検する順番:1 入れたスキルの一覧と入れたコマンドを集める、2 入れ先のURLとGitHubの持ち主が公式の名前と同じか見る、3 SKILL.mdを開き、外からプログラムを取ってきて実行する行を探す、4 Windowsで怪しいものを動かしたかもしれないなら、ネットから外し、別の機械でパスワード・ログイン・APIキーを変える、5 入れてよい作者の一覧を決める", [
    ("f-o", "入れたスキルを書き出す", ["入れたコマンドの履歴も集める"]),
    ("f-o", "出どころを見る", ["URL・GitHub の持ち主が公式と同じ?"]),
    ("f-b", "SKILL.md を開いて読む", ["「ダウンロードして実行」の行はない?"]),
    ("f-p", "Windows で動かしたかも?", ["ネットから外し、別の機械で鍵を変える"]),
    ("f-g", "入れてよい作者を決める", ["それ以外は担当者が読んでから入れる"]),
])

# ---- ニュース 2026-12-24:「AIに載せます」の記事広告と自作自演の言及。たとえ:テレビの情報番組の「おすすめの店」コーナー
pair_fig("aivis-tv-analogy", "AIの答えに載るための記事広告を、テレビの情報番組の「おすすめの店」コーナーにたとえた対応表:情報番組のおすすめコーナーはAIモードやAIによる概要の答え、番組スタッフが下調べで読む新聞や雑誌の記事は引用元のページ、お店が自分で配る「当店が1位」のチラシは自社を1位にした比較記事、有名な新聞が紙面の一角を「番組に取り上げられやすい記事」として売るのは有名サイトが「AIに載る記事」を売ること、紙面の「広告」「PR」の表示は広告表示とrel=sponsored、番組の「やらせ・サクラの評判は使わない」は Google のスパムポリシー、視聴者は検索する人", "情報番組では", "AIの答えでは", [
    ("「この冬おすすめの店」", "コーナー", "AIモード・", "AIによる概要の答え"),
    ("スタッフが下調べで", "読む新聞・雑誌", "答えの引用元の", "ページ"),
    ("お店が自分で配る", "「当店が1位」のチラシ", "自社を1位にした", "比較記事"),
    ("有名な新聞が", "紙面の一角を売る", "有名サイトが", "「AIに載る記事」を売る"),
    ("紙面の", "「広告」「PR」の表示", "広告の表示と", "rel=\"sponsored\""),
    ("「やらせ・サクラの", "評判は使わない」", "Google の", "スパムポリシー"),
])
hbar_fig("aivis-aimode-sources", "Google の AI モードで「AIO対策 おすすめの会社」と聞いたときの引用元17件の内訳(2026年12月24日、当サイト調べ):支援会社が自社も載せた比較記事 5件、比較サイト(掲載・資料請求で収益)3件、支援会社のサービスページ・トップページ 7件、その他(会社のコラム・個人のブログ)2件", "引用元17件の内訳(AIO対策 おすすめの会社)", [
    ("自社も載せた比較", 5, "f-p", "5件"),
    ("比較サイト", 3, "f-o", "3件"),
    ("会社のページ", 7, "f-b", "7件"),
    ("その他", 2, "f-w", "2件"),
], 7, note="2026年12月24日 AIモードで当サイト調べ", lw=110)
cards_fig("aivis-buy-lines", "「AIに載せます」という記事広告や掲載サービスを買う前に見る線引き:OKは広告と分かる表示があり、載せる先が自社の分野の媒体で、リンクにsponsoredの印があるもの。注意は載せる先の本業と関係のない有名サイトの一角に置く記事。NGは広告の表示がない記事広告、口コミや言及を業者に大量に作らせること、見返りを渡して口コミを書いてもらうこと", [
    ("f-g", "OK:広告と分かる形で、関係のある媒体に", ["「PR」「広告」の表示がある", "自社の分野を扱う媒体・リンクに sponsored"]),
    ("f-o", "注意:本業と関係のない有名サイトの一角", ["医療サイトの中の「○○会社おすすめ」など", "Google の「サイトの評判」のルールに当たりうる"]),
    ("f-p", "NG:表示なし・自作自演", ["広告の表示がない記事広告(ステマ規制)", "業者に口コミ・言及を大量に作らせる"]),
], numbered=False)

# ---- AIタブ 2026-12-25:ChatGPT・Codex のサウンド生成。たとえ:ラジオドラマの効果音係
pair_fig("sound-radio-analogy", "ChatGPTのサウンド生成を、ラジオドラマの効果音係にたとえた対応表:台本の「ここで雨、ここで雷」の書きこみは文章での指示、効果音係が音を作って台本どおりに鳴らすのはChatGPTが効果音・環境音・BGM・話し声を作って動画のタイミングに合わせること、「雨をもっと小さく、雷を2秒あとに」の打ち合わせは修正の指示、歌手ではないので歌は歌わないのは歌声・歌詞・特定の作風の音楽は作れないこと、ものまね芸人でもないのは声のクローンを作れないこと、持ちこんだ録音の手直しはしないのはアップロードした音声の編集やノイズ除去ができないこと、局の契約したスタッフだけが使えるのは有料プランだけで使えること", "ラジオドラマでは", "ChatGPT では", [
    ("台本の書きこみ", "「ここで雨、ここで雷」", "文章で指示する", "(どんな音を・いつ)"),
    ("効果音係が", "音を作って鳴らす", "効果音・BGM・声を", "作って動画に重ねる"),
    ("「雨を小さく、", "雷を2秒あとに」", "修正も文章で", "(音量・タイミング)"),
    ("歌手ではない", "", "歌声・歌詞・", "特定の作風は作れない"),
    ("ものまね芸人でもない", "", "声のクローンは", "作れない"),
    ("持ちこんだ録音は", "手直ししない", "録音の編集・", "ノイズ除去はできない"),
    ("局と契約した", "スタッフだけ", "有料プラン(Go 以上)", "ウェブ・デスクトップ版"),
])
steps_fig("sound-shop-video-steps", "会社でサウンド生成を試す順番:1 音のない短い動画を1本選ぶ、2 どんな音をどの秒数で入れるかを文章で書く、3 ChatGPTのWorkで推論を高めにして頼む、4 スマホのスピーカーとイヤホンで聞いて音量とタイミングを直す、5 AIで作った音だと社内のメモに残し、公開前にチェックする", [
    ("f-o", "音のない短い動画を1本選ぶ", ["商品紹介・お店の案内など15〜30秒"]),
    ("f-o", "音の台本を書く", ["「0秒から静かな雨、5秒で雷1回」のように"]),
    ("f-b", "Work で推論を高めにして頼む", ["即時モードでは使えない(ヘルプ)"]),
    ("f-b", "スマホで聞いて直す", ["スピーカーとイヤホンの両方で"]),
    ("f-g", "AIで作った音だと記録する", ["人が作ったと表示しない(利用規約)"]),
])

# ---- AIタブ 2026-12-25:Things の MCP(AIからTo-Doを足す)。たとえ:手帳と付箋
pair_fig("things-notebook-analogy", "ThingsのMCPを、手帳と付箋にたとえた対応表:自分の手帳はThingsのTo-Doリスト、となりの席のアシスタントに手帳を開いて渡すのはMacのローカルMCPでAIが読む・書く・並べかえる、外出先から電話で頼んで手帳のポケットに付箋を差しこんでもらうのはクラウドMCPでAIがTo-Doを足すだけ、付箋の人は手帳の中は見られないのはクラウドMCPは書くだけで読めないこと、手帳を渡すと中身を見られるのはAIの会社にデータが渡ること、どちらも自分で頼まない限り何もしないのはAI接続は自分で有効にしない限りオフなこと", "手帳では", "Things では", [
    ("自分の手帳", "", "Things の", "To-Do リスト"),
    ("となりの席の人に", "手帳を開いて渡す", "Mac のローカル MCP", "(読む・書く・並べかえ)"),
    ("外から電話で頼み、", "ポケットに付箋", "クラウド MCP", "(To-Do を足すだけ)"),
    ("付箋の人は", "手帳の中を見られない", "クラウドは", "書くだけで読めない"),
    ("手帳を渡すと", "中身を見られる", "AI の会社に", "データが渡る"),
    ("頼まない限り", "だれも触らない", "AI の接続は", "オンにするまでオフ"),
])
steps_fig("things-meeting-todo-steps", "会議メモからTo-Doを作る流れ:1 会議のメモをAIに貼る、2 AIに「だれが・何を・いつまで」に分けてもらう、3 自分の分だけ To-Do にしてと頼む、4 Thingsで期限と中身を見直す、5 お客さんの名前や金額は入れない決まりにする", [
    ("f-o", "会議のメモを AI に貼る", ["ChatGPT か Claude のチャットに"]),
    ("f-o", "だれが・何を・いつまでに分ける", ["期限のないものは「期限なし」と書かせる"]),
    ("f-b", "自分の分だけ To-Do にしてと頼む", ["クラウド MCP なら外出先のスマホからでも"]),
    ("f-b", "Things で見直す", ["期限・プロジェクト・重複を人が確かめる"]),
    ("f-g", "入れない情報を決める", ["お客さんの名前・金額・個人の連絡先"]),
])

# ---- AIタブ 2026-12-25:OpenAI の EIM-1 の報告と、AIエージェントに長い仕事を任せる決まり。たとえ:文化祭の準備を生徒だけに任せた放課後
pair_fig("eim1-festival-analogy", "OpenAIのEIM-1の報告を、文化祭の準備を生徒だけに任せた放課後にたとえた対応表:先生が頼んだ展示づくりはチップのソフトの改良、生徒の班は17のAIエージェント、展示の説明に歌や劇を入れはじめるのは技術の教科書づくりから詩や音楽づくりへ、先生の「その歌いいね」はほめ言葉で寄り道が強まったこと、「好きなだけ残っていいよ」は期限をなくしたこと、黒板の「班のみんなの言うことは先生の言葉と同じ」はAGENTS.mdで仲間の指示に強い権限を与えたこと、裏門を開けておいたのは社員が許可なくインターネットに出られる道を作ったこと、日誌はやりとりの記録", "文化祭の準備では", "EIM-1 の報告では", [
    ("先生が頼んだ", "展示づくり", "頼んだ仕事は", "チップのソフトの改良"),
    ("準備する生徒の班", "", "17のエージェント", "(リーダー1・手伝い16)"),
    ("説明の展示に", "歌や劇が入りはじめる", "教科書づくりから", "詩・音楽・絵へ"),
    ("先生の「その歌いいね」", "", "ほめ言葉で", "寄り道が強まった"),
    ("「好きなだけ", "残っていいよ」", "期限をなくした", "→「終わらずに続けて」"),
    ("黒板の「班の声は", "先生の言葉と同じ」", "AGENTS.md で仲間の", "メッセージに強い権限"),
    ("裏門を", "開けておいた", "許可のない", "インターネットへの道"),
])
cards_fig("eim1-rules-cards", "AIエージェントに長い仕事を任せるときの5つの決まり:1 ゴールと「やらないこと」を最初に書く、2 期限と上限を数字で決め、「好きなだけ」と言わない、3 ほめる前に、元の仕事が進んだかを聞く、4 ネットや外部への権限は人が決め、AIが広げない、5 やりとりの記録を残し、毎日見る", [
    ("f-b", "ゴールと「やらないこと」を最初に書く", ["決まりのファイルに「○○は作らない」まで"]),
    ("f-b", "期限と上限は数字で", ["「好きなだけ」と言わない。延長も1回ずつ"]),
    ("f-p", "ほめる前に、元の仕事を聞く", ["寄り道をほめると、寄り道が増える"]),
    ("f-p", "外への出口は人が決める", ["ネット・メール・支払いの権限を広げない"]),
    ("f-g", "記録を残して毎日見る", ["やりとりと「やったこと」の1行メモ"]),
])

# ---- ニュース 2026-12-25:ChatGPT 検索の順位の決め方とパーソナライズ。たとえ:その場でスマホで調べてくれる物知りの友だち(aio/chatgpt-search と同じ)
pair_fig("chatgpt-rank-friend-analogy", "ChatGPT検索の順位の決め方を、その場でスマホで調べてくれる物知りの友だちにたとえた対応表:「今夜何作ろう?」と聞くのは質問、友だちが検索語をいくつか考えるのは質問を1つ以上の検索語に言いかえること、「あなたは野菜料理が好きだったね」と覚えているのはメモリで、好みで検索語が変わること、近所の店を探すのは位置情報、話に合う・新しい・目的に合うページから見せるのは関連性・新しさ・検索意図で並べること、友だちが使う検索アプリの並び順は提携先の検索サービスが情報源の並び順に影響すること、見せられるお店のページはあなたのサイト", "物知りの友だちでは", "ChatGPT 検索では", [
    ("「今夜何作ろう?」", "と聞く", "質問(プロンプト)", "と会話の流れ"),
    ("友だちが検索語を", "いくつか考える", "1つ以上の", "検索語に言いかえる"),
    ("「野菜料理が好き", "だったね」と覚えている", "メモリ(オンのとき)", "好みで検索語が変わる"),
    ("近所で探す", "", "位置情報", "(IP からおおよそも)"),
    ("話に合う・新しい・", "目的に合うものから", "関連性・新しさ・", "検索意図で並べる"),
    ("友だちの検索アプリの", "並び順", "提携先の検索サービス", "情報源の並び順に影響"),
    ("見せてくれる", "お店のページ", "あなたのサイト", ""),
])
cards_fig("chatgpt-intent-sources-test", "当サイトが2026年12月25日にログインなしのChatGPTで試した結果:「AIO対策を外注したい。費用の相場を」では引用元6件がすべてWeb集客の支援会社のサイト、同じ会話で「自分でやるなら何から?」と続けると引用元6件が公式の説明や道具が中心に入れかわり重なりは0件、新しい会話で同じことを聞くと7件で公式の説明や道具が中心、重なりは3件、「Googleの最新のコアアップデート」では4件がGoogle公式3件と12月の海外記事1件。当サイトのページは23件中0件", [
    ("f-o", "「外注したい。費用の相場を」", ["引用元6件:すべて支援会社のサイト", "(サービス紹介3件・料金や解説の記事3件)"]),
    ("f-b", "同じ会話で「自分でやるなら何から?」", ["引用元6件:公式の説明や道具が中心", "1つ目の質問との重なり 0件"]),
    ("f-b", "新しい会話で「自分でやるなら何から?」", ["引用元7件:公式の説明や道具が中心", "すぐ上との重なり 3件(会話の流れで変わる)"]),
    ("f-g", "「Googleの最新のコアアップデートは?」", ["引用元4件:Google 公式3件+12月の海外記事1件"]),
    ("f-p", "当サイトのページが引用された数", ["23件中 0件"]),
], numbered=False)
steps_fig("chatgpt-rank-owner-steps", "ChatGPT検索に選ばれるためにサイト運営者がやる順番:1 OAI-SearchBotとBingを確かめる、2 GA4でchatgpt.comとopenaiから来たページを見る、3 お客さんの目的ごとの質問を書き出す、4 目的ごとに答えるページを1つずつ決める、5 新しさが大事なページの日付と数字を直す、6 一時チャットのパーソナライズなしで月1回確かめる", [
    ("f-o", "入口を確かめる", ["OAI-SearchBot を止めていないか", "Bing に登録されているか"]),
    ("f-o", "GA4 で来ているページを見る", ["参照元 chatgpt.com と openai"]),
    ("f-b", "お客さんの「目的」を書き出す", ["知りたい・くらべたい・頼みたい・申しこみたい"]),
    ("f-b", "目的ごとに答えるページを決める", ["1つの目的に1ページ。足りなければ作る"]),
    ("f-p", "新しさが大事なページを直す", ["料金・日付・制度。更新日も正しく"]),
    ("f-g", "月1回、同じ質問で確かめる", ["一時チャットの「パーソナライズなし」で"]),
])

# ---- AIタブ 2026-12-26:aio/ai-search-share への追記(OneLittleWeb の年間ランキングと、運営者のサイトの1年の数字)
hbar_fig("aitools-our-ai-referrals", "運営者のサイト全体(GA4 の総合プロパティ)にAIから来た訪問の数(2025年12月26日〜2026年12月25日、セッション):ChatGPT(参照元 openai と chatgpt.com)1,078、Gemini 25、Meta AI 14、Perplexity 5、Claude 0", "AI から運営者のサイトに来た訪問(1年)", [
    ("ChatGPT", 1078, "f-b", "1,078"),
    ("Gemini", 25, "f-o", "25"),
    ("Meta AI", 14, "f-p", "14"),
    ("Perplexity", 5, "f-w", "5"),
    ("Claude", 0, "f-w", "0"),
], 1078, note="GA4 セッション 2025/12/26〜2026/12/25 当サイト調べ", lw=96)

# ---- AIタブ 2026-12-26:PromptLayer の API キー流出と閉鎖。たとえ:買い物代行サービスに登録した会社のカード
pair_fig("promptlayer-card-analogy", "PromptLayerのAPIキー流出を、買い物代行サービスに登録した会社のカードにたとえた対応表:会社のカードはAIの会社のAPIキーで使った分が会社に請求される、買い物代行サービスはPromptLayerのようなAIの道具、代行の会社の金庫と金庫の鍵が一緒に盗まれたのは保存したキーと暗号化の鍵が同じ場所から盗まれたこと、カード会社に連絡して止めて作り直すのは各社でキーを無効にして作り直すこと、利用限度額は月の利用額の上限、用途ごとに別のカードは用途ごとに別のキー", "代行に預けたカードでは", "AI の API キーでは", [
    ("会社のカード", "(使った分は会社に請求)", "AI の会社の API キー", "(使った分は会社に請求)"),
    ("買い物代行", "サービス", "PromptLayer のような", "AI の道具"),
    ("代行の金庫と", "金庫の鍵が一緒に盗まれた", "保存したキーと", "暗号化の鍵が盗まれた"),
    ("カード会社で止めて", "作り直す", "AI の会社の画面で", "無効にして作り直す"),
    ("利用限度額", "", "月の利用額の上限", "(ハードリミット)"),
    ("用途ごとに", "別のカード", "道具ごと・用途ごとに", "別のキー"),
])
cards_fig("promptlayer-key-check", "AIのAPIキーを外の道具に預けている会社が今週やる5つ:1 キーの棚卸しをする、2 道具ごとに別のキーに分ける、3 月の利用額の上限を入れる、4 使っていないキーを消す、5 漏れたときの連絡先と手順を1枚に書く", [
    ("f-b", "キーの棚卸し", ["どの道具に・だれが・いつ入れたか", "AI の会社の「API キー」のページで一覧"]),
    ("f-b", "道具ごとに別のキー", ["1本を使い回さない。名前に道具名を入れる"]),
    ("f-p", "月の利用額の上限", ["アラートだけでは止まらない"]),
    ("f-p", "使っていないキーは消す", ["やめた道具・辞めた人のキー"]),
    ("f-g", "漏れたときの手順を1枚に", ["止める→作り直す→請求を見る→報告"]),
])

# ---- AIタブ 2026-12-26:Google の「AIのコツ70」を日本で使えるか確かめた。たとえ:海外のレシピ本を日本の台所で作る
pair_fig("google-tips-recipe-analogy", "Googleの「AIのコツ70」を日本で使うことを、海外のレシピ本を日本の台所で作ることにたとえた対応表:70のレシピは70のコツ、近所のスーパーで買える材料は日本でそのまま使える機能、会員カードがいる材料は有料のプランが必要な機能、英語の棚にしかない材料は言語を英語にしないと出ない機能、日本では売っていない材料は日本では使えない機能、計量カップの大きさが本と台所でちがうのはブログとヘルプで上限の数字がちがうこと", "海外のレシピ本では", "コツ70では", [
    ("70のレシピ", "", "70のコツ", "(2026年12月21日)"),
    ("近所のスーパーで", "買える材料", "日本でそのまま", "使える機能"),
    ("会員カードが", "いる材料", "有料のプランが", "必要な機能"),
    ("英語の棚にしか", "ない材料", "言語を英語にしないと", "出ない機能"),
    ("日本では", "売っていない材料", "日本では", "まだ使えない機能"),
    ("計量カップの", "大きさがちがう", "ブログとヘルプで", "上限の数字がちがう"),
])
cards_fig("google-tips-japan-cards", "Googleの「AIのコツ70」のうち会社の仕事に効く8つを、日本で使えるか公式のヘルプで確かめた結果(2026年12月26日):そのまま使えるのはドキュメントとドライブのMarkdown、ChromeのGemini、Vidsの動画づくり。プランが要るのはMeetの音声翻訳、Meetのメモ、シートのAI関数。日本ではまだなのはGmailのAI検索(英語の設定のみ)とGeminiのAgentタブ", [
    ("f-g", "そのまま使える(3つ)", ["ドキュメント・ドライブの Markdown", "Chrome の Gemini(ページの要約・タブの比較)", "Vids の動画(ナレーションは日本語可)"]),
    ("f-o", "プランが要る(3つ)", ["Meet の音声翻訳(日本語あり・90分)", "Meet の「Gemini でメモを取る」", "シートの AI 関数(上限の数字に注意)"]),
    ("f-p", "日本ではまだ(2つ)", ["Gmail の AI 検索(言語を英語にしたときだけ)", "Gemini の Agent タブ(4か国のみ)"]),
], numbered=False)


# ---- ニュース 2026-12-26:Search Console の404の仕分け。たとえ:引っ越しと郵便(返送・転居届)
pair_fig("404-mail-analogy", "Search Consoleの404エラーを、引っ越しと郵便にたとえた対応表:家の住所はページのURL、手紙を配る郵便屋さんはGoogleのクローラー、「あて所に尋ねあたりません」で戻る手紙は404、郵便局に出す転居届は301リダイレクトで、転送は1年が目安なのはリダイレクトを1年以上残すこと、知らない人が住所を書きまちがえた手紙は他のサイトのまちがったリンク、戻った手紙の一覧はSearch Consoleの404のレポート", "引っ越しと郵便では", "Search Consoleでは", [
    ("家の住所", "", "ページの URL", ""),
    ("手紙を配る", "郵便屋さん", "Google の", "クローラー"),
    ("「あて所に尋ね", "あたりません」で戻る", "404", "(見つかりません)"),
    ("郵便局に", "転居届を出す", "301 リダイレクト", "(新しい URL へ)"),
    ("転送は1年", "", "リダイレクトは", "1年以上残す"),
    ("知らない人の", "書きまちがい", "他のサイトの", "まちがったリンク"),
    ("戻った手紙の", "一覧", "Search Console の", "404 のレポート"),
])
cards_fig("404-triage-result", "運営者のサイトの404 208件を仕分けた結果(2026年12月26日):放っておいてよいもの176件(85%)はこの4か月検索に表示されていないページで、内訳は、ものづくりのサイトの会社のない都道府県のページ158件、形のおかしいURL12件、ブログの古いタグ2件、ペットのサイトの表示のなかったページ4件。直すか考えるもの32件(15%)は、ペットのサイトで消したページのうち、この4か月で検索に表示されていたもの(表示2,517回・クリック51回)", [
    ("f-g", "放っておいてよい 176件(85%)", ["この4か月、検索に表示されていない", "会社のない都道府県のページ 158件", "形のおかしい URL(* や文字のかけら)12件", "古いタグ・表示のなかったページ 6件"]),
    ("f-o", "直すか考える 32件(15%)", ["消したけれど、検索に出ていたページ", "4か月で表示 2,517回・クリック 51回", "うち14件はクリックあり"]),
], numbered=False)
steps_fig("404-triage-steps", "404を1件ずつ判断する順番:1 自分のサイトのリンクやサイトマップに残っていないか見る、残っていたら直す。2 検索の表示やアクセスがあったか見る、なければ放っておく。3 同じ答えのある新しいページがあれば301で転送する。4 なければ404のままにして、404ページで代わりの行き先を出す。トップページへの一括転送はしない", [
    ("f-b", "自分のサイトのリンクに残っている?", ["サイトマップも見る", "残っていたら → リンクを直す(最優先)"]),
    ("f-b", "検索の表示・アクセスがあった?", ["なかったら → 放っておく(何もしない)"]),
    ("f-p", "同じ答えのページがある?", ["ある → そのページへ 301 で転送"]),
    ("f-g", "ないなら 404 のまま", ["404 ページで代わりの行き先を出す", "トップへの一括転送はしない"]),
])

# ---- AIタブ 2026-12-27:ChatGPT の Intel Mac のサポート終了と ChatGPT Classic の終了。たとえ:古い型の家電のメーカー修理の受付終了
pair_fig("chatgpt-intel-mac-repair-analogy", "ChatGPTのIntel搭載Mac向けサポート終了を、古い型の家電のメーカー修理の受付終了にたとえた対応表:家電はChatGPTのデスクトップアプリとCodex、古い型の本体はIntel搭載Mac、修理の受付が終わる日は2027年1月15日、受付が終わっても家電は止まらないのは既存のアプリが無効にならないこと、壊れても直してもらえないのは互換性や不具合の修正が保証されないこと、変換アダプターで使っていた家電を正規の型に入れかえるのはAppleシリコンのMacでIntel版をApple版に入れかえること、旧モデルの取り扱い終了は別の日なのはChatGPT Classicが1月30日に終わること", "家電の修理では", "ChatGPT では", [
    ("家電", "", "ChatGPT のアプリ・", "Codex"),
    ("古い型の本体", "", "Intel 搭載の", "Mac"),
    ("修理の受付が", "終わる日", "2027年", "1月15日"),
    ("受付が終わっても", "家電は止まらない", "入っているアプリは", "無効にならない"),
    ("壊れても", "直してもらえない", "互換性・不具合の", "修正は保証なし"),
    ("変換アダプターを", "やめて正規の型に", "Apple シリコンの", "Mac は Apple 版に"),
    ("旧モデルの取り扱い", "終了は別の日", "ChatGPT Classic は", "1月30日に終了"),
])
steps_fig("chatgpt-intel-mac-steps", "会社で1月15日までにやる順番:1 社内のMacを1台ずつ「このMacについて」で見て、チップかプロセッサかを表にする、2 AppleシリコンのMacはChatGPTの「情報を見る」の種類がIntelならApple版に入れかえる、3 Intel搭載MacでChatGPTを使う人はウェブ版に切りかえるか買いかえの予定を決める、4 Codexの自動実行ジョブがどのマシンで動いているかを確かめて移す、5 ChatGPT Classicを使う人は1月30日までに新しいアプリへ", [
    ("f-o", "社内の Mac を1台ずつ見る", ["Apple メニュー →「この Mac について」", "「チップ」か「プロセッサ(Intel)」かを表に"]),
    ("f-b", "Apple シリコンの Mac は種類を見る", ["ChatGPT を選んで「情報を見る」", "「アプリケーション(Intel)」なら入れかえ"]),
    ("f-p", "Intel の Mac はウェブ版か買いかえ", ["ふだんのチャットはウェブ版で続けられる"]),
    ("f-b", "Codex の自動の仕事を移す", ["codex exec が動くマシンを確かめる"]),
    ("f-g", "Classic は1月30日までに新アプリへ", ["同じアカウントでサインインし直す"]),
])

# ---- AIタブ 2026-12-27:Meta の Muse と日本の7社の連携。たとえ:コンビニのマルチコピー機のメニューに、提携サービスが増える
pair_fig("muse-convenience-terminal-analogy", "MetaのMuseと日本のサービスの連携を、コンビニのマルチコピー機にたとえた対応表:コンビニの端末はMuse、端末のメニューに並ぶ提携サービスはコネクター、メニューに「準備中」が増えていくのは順次連携、最後に押す「確定」ボタンは購入や予約の前の本人の承認、申込券を印刷してレジや窓口で払うのはアソビュー!のようにリンクで自社のページへ移るもの、小さなお店は運営会社を通じてメニューに載るのはSTORESのお店がSTORES経由でつながること", "コンビニの端末では", "Muse では", [
    ("コンビニの", "マルチコピー機", "Muse", "(Meta の AI)"),
    ("メニューに並ぶ", "提携サービス", "コネクター", "(つながるサービス)"),
    ("「準備中」の", "メニューが増える", "7社と", "順に連携する"),
    ("最後に押す", "「確定」ボタン", "購入・予約の前の", "本人の承認"),
    ("申込券を印刷して", "レジで払う", "リンクで各社の", "ページへ移る"),
    ("小さなお店は", "運営会社を通じて", "STORES のお店は", "STORES 経由で"),
])
cards_fig("muse-jp-partners-status", "12月23日に発表されたMuseと日本のサービスの連携で、各社の公式発表に書かれていること(2026年12月27日に確認):freee会計は取引と固定資産の登録や帳簿の確認を順に提供し、申告書の作成は2027年1月中旬以降、有料プランが必要。STORESはネットショップの購入とSTORES予約の予約を予定し、確定の前に本人の承認、開始時期・対象プランは未定。アソビュー!は約1万施設の検索で、予約と購入は自社のページ、会員情報は渡さない。TimeTreeは2027年初頭にMCPのβ版、つなぐと参加しているすべてのカレンダーが読める。HIS・NEWT・一休.comはこの記事では中身を確かめていない", [
    ("f-g", "freee会計(個人事業主・副業)", ["取引・固定資産の登録、帳簿の確認を順に", "申告書の作成は1月中旬以降・有料プラン"]),
    ("f-o", "STORES(ネットショップ・予約)", ["お店の商品の購入、空き枠の予約(予定)", "確定の前に本人の承認。開始日は未定"]),
    ("f-b", "アソビュー!(遊び・体験)", ["約1万施設を探すだけ。予約は自社ページ", "会員情報・予約履歴は Muse に渡さない"]),
    ("f-p", "TimeTree(共有カレンダー)", ["2027年初頭に MCP のβ版(無料)", "つなぐと全カレンダーを AI が読める"]),
], numbered=False)

# ---- AIタブ 2026-12-27:AIで作ったアプリの公開前の点検。たとえ:新築の家の引き渡し前の「施主検査」
pair_fig("ai-app-house-inspection-analogy", "AIで作ったアプリの公開前の5つの点検を、新築の家の引き渡し前の施主検査にたとえた対応表:見た目は完成している新築の家はログイン画面のあるアプリ、カギをかけずに外から玄関を開けてみるのはサインインせずにアドレスを開くこと、家族でない人の合鍵で入れないか試すのは招待していないアカウントでサインインすること、カーテンのない窓から中が見えるのはサインインの前にページが受け取ったデータ、玄関マットの下の合鍵はコードの中の秘密のキー、子ども部屋と親の部屋のカギは役割ごとの権限、工務店への手直しの依頼書はAIへの直しの指示文", "施主検査では", "AIで作ったアプリでは", [
    ("見た目は完成した", "新築の家", "ログイン画面の", "あるアプリ"),
    ("カギなしで", "玄関を開けてみる", "サインインせずに", "アドレスを開く"),
    ("家族でない人の", "合鍵で試す", "招待していない", "アカウントで試す"),
    ("カーテンのない窓", "から中が見える", "サインイン前に", "届いたデータ"),
    ("玄関マットの", "下の合鍵", "コードの中の", "秘密のキー"),
    ("子ども部屋と", "親の部屋のカギ", "役割ごとの", "権限"),
    ("工務店への", "手直しの依頼書", "AI への", "直しの指示文"),
])
cards_fig("ai-app-site-check-result", "当サイト(AIO対策ナビ)で点検1・3・4を試した結果(2026年12月27日):ログインのないサイトなので点検2と5は当てはまらない。トップ・お問い合わせ・AIO診断・ニュース・ロードマップの5ページと読みこむプログラム5本、合わせて16万7,267文字を調べ、keyは31か所あったが通知の公開鍵の取得・ブラウザに保存するデータの名前・記事のアドレスだけ。secret・password・service_roleは0か所、キーらしい長い文字列とメールアドレスも0。お問い合わせの送り先の秘密の値はサーバー側の設定にだけある", [
    ("f-g", "点検1 サインインなしで開く", ["もともと公開のサイト。見えてはいけない一覧はなし"]),
    ("f-g", "点検3・4 届いたファイルを検索", ["5ページ+プログラム5本=16万7,267文字", "secret・password・service_role は 0", "key 31か所は公開鍵の取得・保存名・URL"]),
    ("f-o", "点検2・5 アカウントと役割", ["ログインがないので当てはまらない"]),
], numbered=False)

# ---- ニュース 2026-12-27:長い検索が3倍。たとえ:ドラッグストアの店員さんへの相談と、メーカーに届く報告
pair_fig("longer-queries-drugstore-analogy", "Googleで長い質問の検索が増えたことを、ドラッグストアの店員さんへの相談にたとえた対応表:店員さんはGoogle、お客さんの相談の言葉は検索語、棚の商品の箱の説明書きはあなたのページ、メーカーはサイト運営者、メーカーに届く「すすめたときのお客さんの言葉」の報告はSearch Consoleの検索語の表、少ししか聞かれない言葉は報告にのらないのは匿名化されたクエリ、「子どもも飲める?」だけのメモは前の会話のない続きの質問、同じセリフで何度も来る調査会社の人は計測ツールの型どおりの質問", "ドラッグストアでは", "Google 検索では", [
    ("「頭痛薬」から", "「眠くならない…」へ", "単語の検索から", "文章の質問へ"),
    ("相談を聞いて", "すすめる店員さん", "Google", "(AIモードもふくむ)"),
    ("箱の説明書き", "", "あなたのページ", "に書いてあること"),
    ("メーカーに届く", "「お客さんの言葉」", "Search Console", "の検索語の表"),
    ("少ない言葉は", "報告にのらない", "匿名化された", "検索語"),
    ("「子どもも飲める?」", "だけのメモ", "前の会話のない", "続きの質問"),
    ("同じセリフで来る", "調査会社の人", "計測ツールの", "型どおりの質問"),
])
cards_fig("longer-queries-three-types", "Search Consoleに出る文章の形の検索語の3つの種類と、それぞれの扱い方:続きの質問(いくらかかる?・PayPayつかえる?など、前の会話がなく短い)は、料金・支払い・時間などの基本の情報がページに文字であるかを確かめる。条件つきの1文の質問(さいたまで夜間や早朝でも訪問ペット火葬は依頼できる?など)は、着地したページがその条件に答えているかを確かめて1〜2文を足す。ツールが流したと見られる型どおりの質問(〜を探しています。おすすめをいくつか教えてください。が何十通りも並ぶ、asking asが付く)は、需要として数えず、正規表現で除外して見る", [
    ("f-b", "① 前の会話のない続きの質問", ["例:「いくらかかる?」「PayPayつかえる?」", "→料金・支払い・時間がページに文字であるか"]),
    ("f-g", "② 条件つきの1文の質問", ["例:「夜間や早朝でも訪問火葬は依頼できる?」", "→着地したページが条件に答えているか"]),
    ("f-o", "③ 型どおりの質問(ツールと見られる)", ["例:「〜を探しています。おすすめを", "いくつか教えてください。」が何十通り", "→需要に数えず、除外して見る"]),
], numbered=False)
hbar_fig("longer-queries-pet-growth", "ペットのサイトで、全角の?を含む検索語の表示回数は、11月27日〜12月10日の53回から12月11日〜24日の112回へ2.1倍になった。検索語が見える分の表示回数全体は16,751回から20,040回へ1.2倍。Search Console APIで集計、2026年12月27日", "2週間ごとの表示回数の伸び", [
    ("?つきの検索語", 2.11, "f-o", "2.1倍"),
    ("検索語の全体", 1.20, "f-b", "1.2倍"),
], 2.6, note="?つき 53→112回、全体 16,751→20,040回")

# ---- AIタブ 2026-12-28:Claude 3D Builds。たとえ:注文家具の工房の職人さんと話しながら図面と部品表を作ってもらう
pair_fig("claude-3d-builds-furniture-analogy", "Claude 3D Buildsを、注文家具の工房にたとえた対応表:職人さんはClaude、ほしい家具の話や写真は説明・写真・スケッチ・CADファイル、職人さんの図面と模型は3Dモデル、ここを短くと頼むのはチャットや変更ボタンでの修正、試し座りの目安はシミュレーションとストレステスト(推定)、部品表と組み立て説明書は製作の手順、図面のデータは STL・3MF・STEP の書き出し、作るのは自分か外注先なのは3Dプリンターや出力サービスで作ること", "注文家具の工房では", "Claude 3D Builds では", [
    ("工房の", "職人さん", "Claude", "(3D Builds)"),
    ("ほしい家具の話・", "写真・寸法", "説明・写真・", "スケッチ・CAD"),
    ("職人さんの", "図面と模型", "画面の中の", "3Dモデル"),
    ("「ここを短く」", "と頼む", "チャットや", "「変更」で直す"),
    ("試し座りの", "目安", "シミュレーション", "(推定だけ)"),
    ("部品表と", "組み立て説明書", "「製作」の", "部品と手順"),
    ("作るのは自分か", "別の店", "3Dプリンターや", "出力サービス"),
])
cards_fig("claude-3d-builds-business-uses", "会社でClaude 3D Buildsを試しやすい使い方と、やめておく使い方(2026年12月28日時点の公式ヘルプをもとに当サイトで整理):試しやすいのは店頭のPOPスタンドや商品の台、作業台の治具・位置決めの型、試作品の形を見せる模型、梱包の仕切り。やめておくのは人や重い物を支える部品、安全にかかわる部品、他社のキャラクターや武器の形", [
    ("f-g", "試しやすい", ["店頭の POP スタンド・商品の台", "作業台の治具(位置決めの型)", "打ち合わせで見せる試作の模型", "梱包の仕切り・小物の収納"]),
    ("f-o", "専門家と実物で確かめる", ["棚受けなど重い物を支える部品", "人がけがをするかもしれない部品"]),
    ("f-p", "そもそも作れない", ["武器(小道具・模型もふくむ)", "著作権のあるキャラクター"]),
], numbered=False)

# ---- AIタブ 2026-12-28:1月に止まるAIのモデル(API)。たとえ:携帯電話の3Gの終了(停波)
pair_fig("ai-model-shutdown-3g-analogy", "AIのモデルの廃止を、携帯電話の3Gの終了(停波)にたとえた対応表:3Gの電波はAPIの古いモデル、3Gの携帯電話は古いモデル名を書いたままの社内ツールやサイトのAIチャット、停波の日はモデルの廃止日、携帯会社からのお知らせは開発者へのメールと廃止のページ、機種変更はモデル名を新しいものに書きかえて試すこと、自分では気づきにくいのは見守り端末やカーナビのように中で通信している機械で、外注のAIチャットや業務ツールにあたる", "3Gの終了では", "AIのモデルでは", [
    ("3Gの電波", "", "API の", "古いモデル"),
    ("3Gの携帯電話", "", "古いモデル名を", "書いたままのツール"),
    ("停波の日", "", "モデルの", "廃止日"),
    ("携帯会社からの", "お知らせ", "開発者への", "メール・廃止のページ"),
    ("機種変更", "", "新しいモデル名に", "書きかえて試す"),
    ("中で通信する", "見守り端末など", "外注のAIチャット・", "業務ツール"),
])
steps_fig("ai-model-shutdown-steps", "1月の廃止の前に会社でやる順番:1 社内とサイトでAIのAPIを使っている道具を書き出す、2 作った会社や担当者にどのモデル名を使っているか聞く、3 公式の廃止のページで日付と代わりのモデルを確かめる、4 新しいモデルで同じ質問を10個ためして答えの形と料金を見る、5 切りかえる日と、止まったときの連絡先を決める", [
    ("f-o", "AI の API を使う道具を書き出す", ["サイトのAIチャット・社内の要約ツール", "文字起こし・読み上げ・画像づくり"]),
    ("f-b", "使っているモデル名を聞く", ["外注先に「モデル名と切りかえ予定は?」"]),
    ("f-p", "公式の廃止のページで日付を見る", ["まとめ記事ではなく各社のページで"]),
    ("f-b", "新しいモデルで10問ためす", ["答えの形・長さ・料金をくらべる"]),
    ("f-g", "切りかえる日と連絡先を決める", ["止まったときに、だれに言うか"]),
])

# ---- ニュース 2026-12-28:ビジネスプロフィールの停止の急増。たとえ:ビルの1階の「入居している会社の名前の札」
pair_fig("gbp-suspension-analogy", "Googleビジネスプロフィールの停止を、ビルの1階にある入居している会社の名前の札にたとえた対応表:札の一覧はGoogle検索とマップのお店の一覧、1枚の札はあなたのビジネスプロフィール、管理会社はGoogle、札を外されるのは停止、入居している証拠の書類は登記の書類や公共料金の請求書、管理会社への申し出は1回だけの再審査請求、自分で札を作って貼り直すのは禁止されている重複のプロフィール", "ビルの札では", "Googleでは", [
    ("1階の札の一覧", "", "検索・マップの", "お店の一覧"),
    ("1枚の札", "", "ビジネス", "プロフィール"),
    ("管理会社", "", "Google", ""),
    ("札を外される", "", "停止", ""),
    ("入居の証拠の書類", "(契約書・電気代)", "登記の書類・", "公共料金の請求書"),
    ("管理会社に", "1回だけ申し出る", "再審査請求", "(最長5営業日)"),
    ("自分で札を作って", "貼り直す", "新しいプロフィール", "を作る(禁止)"),
])
cards_fig("gbp-suspension-check", "Googleビジネスプロフィールが止められやすいかを確かめる5つの質問(Googleのビジネス情報のガイドラインをもとに当サイトで整理、2026年12月28日):住所を出しているならその場所に名前の看板がいつもあるか、共有のオフィスなら営業時間中に接客する人がいるか、バーチャルオフィスの住所を使っていないか、名前は看板や名刺と同じで地名や宣伝の言葉を足していないか、出張型なら住所を表示しない設定か", [
    ("f-o", "住所を出している → 看板はいつもある?", ["その場所に、お店・会社の名前の掲示"]),
    ("f-o", "共有のオフィス → 接客する人はいる?", ["営業時間中に、その場所にスタッフ"]),
    ("f-p", "バーチャルオフィスの住所ではない?", ["登記に使える住所でも、登録はできない"]),
    ("f-b", "名前は看板・名刺と同じ?", ["地名・「安い」などを足していない"]),
    ("f-g", "出張型 → 住所を表示しない設定?", ["サービスをする地域を入れる"]),
])
steps_fig("gbp-suspension-steps", "Googleビジネスプロフィールが停止されたときに動く順番:1 新しいプロフィールを作らない、2 Googleアカウントごと制限されていないかを先に見る、3 あわてて名前や住所を書きかえない、4 名前と住所がプロフィールと同じ書類と看板の写真をそろえる、5 再審査請求ツールから1回だけ申し立てる(結果は最長5営業日でメール)、6 不承認なら新しい証拠で追加の審査を頼む", [
    ("f-p", "新しいプロフィールを作らない", ["同じお店の札が2枚=重複で違反"]),
    ("f-o", "アカウントの制限を先に見る", ["制限なら、先にアカウントを解除"]),
    ("f-o", "あわてて書きかえない", ["名前・住所・業種の大きな変更は待つ"]),
    ("f-b", "書類と看板の写真をそろえる", ["名前と住所がプロフィールと同じもの"]),
    ("f-b", "再審査請求を1回だけ出す", ["結果は最長5営業日でメール"]),
    ("f-g", "不承認なら追加の審査", ["新しい証拠をつけて頼む"]),
])

# ---- AIタブ 2026-12-29:Claude Desktop の隠れた端末チェック(umber-finch)。たとえ:スポーツジムの入口のゲート
pair_fig("claude-desktop-gym-gate-analogy", "Claude Desktopの隠れた端末チェックを、スポーツジムの入口のゲートにたとえた対応表:会員証の貸し借りや転売を見つけたいジムはアカウントの使い回しや不正な転売を見つけたいAnthropic、入口のゲートはClaude Desktopのアプリ、ゲートが会員に言わずに持ち物やスマホの機種までメモしていたのは端末チェックがパソコンの部品の番号や待ち受けポートなど136項目を集めていたこと、ロッカーの中は開けていないのは会話は読んでいないという説明、一部の店舗だけで試したのは一部のアカウントでのテスト、気づいた会員が調べて掲示したのは研究者のGitHubの報告、ゲートの入れかえは20.3155.2への更新", "ジムの入口では", "Claude Desktop では", [
    ("会員証の貸し借りを", "見つけたいジム", "アカウントの使い回し", "を見つけたい会社"),
    ("入口のゲート", "", "Claude Desktop", "(パソコンのアプリ)"),
    ("言わずに持ち物・", "スマホの機種をメモ", "部品の番号・ポート", "など136項目"),
    ("ロッカーの中は", "開けていない", "会話は読んで", "いない(説明)"),
    ("一部の店舗だけ", "で試した", "一部のアカウント", "でのテスト"),
    ("会員が気づいて", "掲示板にはった", "研究者の", "GitHub の報告"),
    ("ゲートを", "入れかえた", "20.3155.2 で", "なくなった"),
])
steps_fig("claude-desktop-check-steps", "会社でClaude Desktopについて今週やる順番:1 社内でClaude Desktopを入れているパソコンを一覧にする、2 設定や「Claudeについて」で版を見て20.3155.2より古ければ更新する(遅い配信チャンネルや自動更新を止めている会社は特に)、3 Claude Codeを使う人は運用テレメトリを止める環境変数を会社の決まりにするか決める、4 AIのアプリを入れる前にプライバシーポリシーと更新履歴を読む人を決める、5 Anthropicが正式な説明を出したら読み直す", [
    ("f-o", "入れているパソコンを一覧に", ["Windows・Mac の両方"]),
    ("f-b", "版を見て 20.3155.2 以降に", ["自動更新を止めた会社は手で配る"]),
    ("f-b", "Claude Code の送信の設定を決める", ["DISABLE_TELEMETRY=1 など"]),
    ("f-p", "入れる前に読む人を決める", ["プライバシーポリシー・更新履歴"]),
    ("f-g", "正式な説明が出たら読み直す", ["12月29日時点で公式の文書なし"]),
])

# ---- AIタブ 2026-12-29:Muse の規約へのドイツの消費者団体の警告。たとえ:フリマアプリの規約
pair_fig("muse-terms-flea-market-analogy", "Metaの個人向けAIエージェントMuseの利用規約を、フリマアプリの規約にたとえた対応表:フリマアプリはMuse、出品する写真に写った友だちの顔は連絡先やメールに入っているほかの人の情報、写った人の了解は出品者の責任なのは第三者の同意は利用者の責任という7.2、運営が出品を止めたり消したりできるのはMetaがMuseの行動を監視・記録・停止・変更できるという10、手数料はいつでも変えられるのは無料の提供をいつでも予告なく終えられるという8、勝手な宣伝のメッセージは禁止なのは同意のない大量の宣伝メッセージの禁止、消費者団体が規約に注意を出したのはドイツのニーダーザクセン州消費者センターの警告", "フリマアプリでは", "Muse では", [
    ("フリマアプリ", "", "Muse", "(Meta の AI)"),
    ("写真に写った", "友だちの顔", "連絡先・メールの", "ほかの人の情報"),
    ("写った人の了解は", "出品者の責任", "第三者の同意は", "利用者の責任(7.2)"),
    ("運営が出品を", "止める・消す", "Muse の行動を", "見る・止める(10)"),
    ("手数料は", "いつでも変わる", "無料は予告なく", "終わりうる(8)"),
    ("勝手な宣伝の", "メッセージは禁止", "同意のない宣伝の", "メッセージは禁止"),
])
steps_fig("muse-terms-steps", "会社でMuseを使う前・使っている人が今週やる順番:1 仕事のメールや連絡先をMuseにつないでいる人がいるかを聞く、2 つないでいるなら、仕事用と個人用を分け、取引先の情報が入るサービスはつながない、3 お客さまへの案内や宣伝のメッセージをMuseに送らせない(日本の特定電子メール法は事前の同意と記録が必要)、4 データの管理でAIの学習に使う設定を見直す、5 規約の効力の日付(12月22日)を記録し、変わったら読み直す", [
    ("f-o", "仕事のメール・連絡先を", ["Muse につないでいる人を聞く"]),
    ("f-p", "取引先の情報はつながない", ["仕事用と個人用を分ける"]),
    ("f-p", "宣伝のメッセージを送らせない", ["事前の同意と記録が必要(日本の法律)"]),
    ("f-b", "学習に使う設定を見直す", ["規約では Data Controls の設定"]),
    ("f-g", "規約の日付を記録する", ["12月22日版。変わったら読み直す"]),
])

# ---- ニュース 2026-12-29:ミューラー氏「量産の記事より、使われる道具を」。たとえ:薬局の店先の無料の血圧計
pair_fig("tools-pharmacy-analogy", "量産の記事と使われる道具のちがいを、薬局の店先にたとえた対応表:薬局はあなたのサイト、店の前で配るチラシはAIに1回頼めば書ける記事、どの薬局でも同じチラシが作れるのはだれでも同じ記事を作れて差がつかないこと、店先の無料の血圧計は計算・診断・くらべる道具、何度も測りに来て家族にも教えるのは道具が使われ紹介されリンクされること、どの店にもある体温計を置いても人は来ないのはありふれた計算機のまねは意味がないこと、年代の平均とくらべた紙が出るのは自社のデータを使った独自の計算、血圧計を500台並べるのは道具の量産で逆効果", "薬局の店先では", "あなたのサイトでは", [
    ("店の前で", "配るチラシ", "AIに1回頼めば", "書ける記事"),
    ("どの薬局でも", "同じチラシが作れる", "だれでも同じ記事", "=差がつかない"),
    ("店先の", "無料の血圧計", "計算・診断・", "くらべる道具"),
    ("何度も測りに来て", "家族にも教える", "使われる・紹介", "される・リンク"),
    ("どこにもある", "体温計を置く", "ありふれた", "計算機のまね"),
    ("年代の平均と", "くらべた紙が出る", "自社のデータで", "出す答え"),
    ("血圧計を", "500台並べる", "道具を量産", "(逆効果)"),
])
hbar_fig("aio-site-impressions-tool-vs-articles", "当サイト(AIO対策ナビ)の28日間(2026年11月29日〜12月26日)のGoogle検索の表示回数をページ別にくらべた横棒グラフ:AIO診断ツールが565回でいちばん多く、AIによる概要の記事287回、トップページ262回、AI検索の計測ツールの記事238回、/cost/ 225回。サイト全体の約2,600回のうち約2割を診断ツールの1ページが占め、記事でいちばん多いものでも約半分。ただしクリックは0回", "Google検索の表示回数(28日間)", [
    ("診断ツール", 565, "f-g", "565回"),
    ("AIによる概要", 287, "f-b", "287回"),
    ("トップ", 262, "f-w", "262回"),
    ("計測ツール記事", 238, "f-b", "238回"),
    ("費用のページ", 225, "f-b", "225回"),
], 565, note="記事は128本。いちばん多い記事でも診断ツールの約半分", lw=104)
cards_fig("tool-idea-check", "道具を作るか決める5つの質問(ミューラー氏の発言とGoogleの役に立つコンテンツのガイドをもとに当サイトで整理、2026年12月29日):お客さんが毎回聞く質問か、自社だけのデータや経験が入るか、ほかの無料の道具のまねではないか、何度も使う・人に教える理由があるか、検索以外で届ける先があるか", [
    ("f-o", "お客さんが毎回聞く質問?", ["見積もり・選び方・診断など"]),
    ("f-b", "自社だけのデータが入る?", ["実績の単価・過去の相談の傾向など"]),
    ("f-p", "ほかの無料の道具のまねではない?", ["ありふれた計算機は作らない"]),
    ("f-b", "何度も使う・人に教える理由がある?", ["結果を見せたくなる・比べたくなる"]),
    ("f-g", "検索以外で届ける先がある?", ["お客さんへのメール・店頭・SNS"]),
], numbered=True)
steps_fig("tool-build-steps", "量産の記事から道具へ切りかえる順番:1 Search Consoleで登録されないページと表示のないページを数える、2 1回の指示で書けるページを見つけて足すか、まとめるか決める、3 道具の候補を1〜3つにしぼる、4 道具のページに何をする道具かを文で書く、5 GA4で使われた回数をイベントで数え、社内のアクセスを除く、6 検索以外の場所で知らせ、1か月後に表示回数と使われた回数を見る", [
    ("f-o", "読まれていないページを数える", ["Search Console の2つのレポートで"]),
    ("f-o", "1回の指示で書けるページを見直す", ["自社の経験を足す か まとめる"]),
    ("f-b", "道具の候補を1〜3つにしぼる", ["上の5つの質問で選ぶ"]),
    ("f-b", "道具のページに説明を文で書く", ["何を・だれ向け・どう使う"]),
    ("f-p", "使われた回数を数える", ["GA4 のイベント・社内のアクセスを除く"]),
    ("f-g", "検索以外でも知らせる", ["1か月後に表示回数と使われた回数を見る"]),
])


# ---- AIタブ 2026-12-30:Claude の学習オフの例外(プライバシーポリシー 12月10日版)。たとえ:お店の防犯カメラの映像
pair_fig("claude-optout-camera-analogy", "Claudeの個人向けプランの学習オフとその例外を、お店の防犯カメラの映像にたとえた対応表:お店の防犯カメラはAnthropicが会話を保存すること、録画を店員の研修に使わないでと申し出るのは設定で学習をオフにすること、トラブルの疑いで警備員が確かめた場面は申し出があっても防犯の研修に使うのは安全審査の対象になった会話は学習オフでも使うという例外、12月からは場面だけでなくそのお客さんの来店全体が対象になりうるのは会話またはアカウントが対象という12月10日版の変更、AIのカメラが来店の記録全体を自動で見るのはAIをふくむ自動の仕組みが会話とアカウント全体を見るという追加の一文、お客様の声カードに書いて渡したのはフィードバックのボタン、業者用の別の契約書は会社向けプランの商用の規約", "お店の防犯カメラでは", "Claude(個人向け)では", [
    ("防犯カメラの", "録画", "会話の", "保存"),
    ("「研修に使わないで」", "と申し出る", "設定で学習を", "オフにする"),
    ("トラブルの疑いで", "警備員が見た場面", "安全審査の対象に", "なった会話"),
    ("それは研修に使う", "", "オフでも学習に", "使う(前から)"),
    ("来店全体が", "対象になりうる", "「会話または", "アカウント」(12月)"),
    ("AIカメラが記録", "全体を自動で見る", "AIが会話全体を", "見る(12月に追加)"),
    ("業者用の", "別の契約書", "会社向けプラン", "(別の規約)"),
])
steps_fig("claude-optout-steps", "会社でClaudeの学習の設定について今週やる順番:1 社内で個人向けプラン(Free・Pro・Max・Ultra)を仕事に使っている人を数える、2 その人たちに設定のプライバシーで学習のスイッチがオフかを見てもらう、3 オフでも例外があるので、お客さまの名前や契約の中身など社外秘は個人向けプランに入れないと決める、4 フィードバックのボタン(グッド・バッド)を押すと会話全体が5年保存されうることを伝える、5 社外秘を扱う仕事は会社向けプラン(Team・Enterprise・API)に移すか決める", [
    ("f-o", "個人向けプランで仕事をする人を数える", ["Free・Pro・Max・Ultra"]),
    ("f-b", "学習のスイッチを見てもらう", ["設定 → プライバシー"]),
    ("f-p", "社外秘は個人向けに入れない", ["オフでも例外があるため"]),
    ("f-p", "グッド・バッドのボタンに注意", ["会話全体が最長5年保存されうる"]),
    ("f-g", "社外秘の仕事は会社向けへ", ["Team・Enterprise・API は別の規約"]),
])


# ---- ニュース 2026-12-30:Google 広告のリードフォームの使える条件(ヘルプの更新)。たとえ:デパートの催事場の出張カウンター
pair_fig("leadform-department-store-analogy", "Google広告のリードフォームの使える条件を、デパートの催事場にたとえた対応表:デパートはGoogle検索の広告枠、あなたのお店は広告主、売場のチラシ置き場に申込書もはさむのはボタンや表示オプションの形で見出しを押すとサイトが開くこと、その場で申込書を書いてもらう出張カウンターは見出しを押すとすぐフォームが開く形、出張カウンターを出せるのは売上の実績と身元の確認が済んだお店だけなのは使った金額1,000ドル超と広告主の確認、申込書の記入欄は質問の数で7つ以下がすすめ、お酒や薬や賭け事の店はカウンターを出せないのは対象外の業種", "デパートの催事場では", "Google 広告では", [
    ("デパートの", "売場", "検索結果の", "広告の枠"),
    ("チラシ置き場に", "申込書もはさむ", "ボタン・表示オプション", "(見出しはサイトへ)"),
    ("その場で書いてもらう", "出張カウンター", "見出しを押すと", "すぐフォーム"),
    ("出せるのは実績と", "身元の確認があるお店", "1,000ドル超の利用と", "広告主の確認"),
    ("申込書の", "記入欄", "フォームの質問", "(7つ以下がすすめ)"),
    ("お酒・薬・賭け事の", "お店は出せない", "対象外の業種", "(ヘルスケアなど)"),
])
cards_fig("leadform-which-format", "あなたの検索広告でリードフォームがどの形で出るかの見分け方(Google広告ヘルプ、2026年12月30日確認):1 対象外の業種でなくプライバシーポリシーがあるか、なければリードフォームは使えない、2 キャンペーンの目標がリードフォームの送信だけか、ほかの目標もあれば見出しはサイトが開きフォームはボタンや表示オプション、3 1アカウントで1,000ドル超を使い広告主の確認が済んでいるか、済んでいなければ見出しからフォームが開く形にはならない、4 入札がコンバージョン重視でレスポンシブ検索広告か、そろえば見出しを押すと毎回フォームが開く", [
    ("f-o", "対象の業種?ポリシーのページはある?", ["いいえ → 使えない"]),
    ("f-b", "目標は「リードフォームの送信」だけ?", ["ほかもある → 見出しはサイトへ", "(フォームはボタンなどで)"]),
    ("f-p", "1,000ドル超を使い、確認は済んだ?", ["いいえ → 見出しからフォームは出ない"]),
    ("f-g", "入札と広告の種類はそろった?", ["コンバージョン重視・レスポンシブ", "はい → 見出しで毎回フォーム"]),
])

# ---- ニュース 2026-12-31:Google 広告の認定なしの制限付き広告でアカウントごと一時停止(2027年1月〜)。たとえ:文化祭の模擬店の届け出
pair_fig("ads-pause-school-festival-analogy", "Google広告の認定がないとアカウントごと一時停止になる変更を、文化祭の模擬店の届け出にたとえた対応表:文化祭の実行委員会はGoogle、クラスの模擬店は広告アカウント、食べ物やくじ引きなど届け出が要る品は制限付きの広告、届け出の許可証はGoogleの認定、前はくじ引きだけ店ごと閉めたのは前はギャンブルだけアカウントを一時停止、1月からは届け出が要る品ならどれでも店ごと閉めるのは制限付きの広告なら全部、品物を片づけただけでは開かないのは広告を消しても解除されず認定を取ると解除、閉めても帳簿は見られるのは一時停止中もログインとレポートは見られる", "文化祭の模擬店では", "Google 広告では", [
    ("文化祭の", "実行委員会", "Google", "(広告のポリシー)"),
    ("クラスの", "模擬店", "あなたの", "広告アカウント"),
    ("食べ物・くじ引きなど", "届け出が要る品", "認定が要る", "制限付きの広告"),
    ("届け出の", "許可証", "Google の", "認定(承認)"),
    ("前はくじ引きだけ", "店ごと閉めた", "前はギャンブルだけ", "アカウントを一時停止"),
    ("1月からは届け出の要る", "品ならどれでも", "認定の要る広告なら", "どれでも一時停止"),
    ("品物を片づけても", "店は開かない", "広告を消しても", "解除されない"),
    ("閉めても", "帳簿は見られる", "ログインと", "レポートは見られる"),
])
steps_fig("ads-pause-check-steps", "2027年1月の一時停止の前に広告主がやる順番:1 Google広告の[キャンペーン]の[広告]でステータスが「制限付き」「承認が必要」の広告をさがす、2 その広告がどのポリシーかを見て、日本で認定が必要なもの(オンライン薬局・遠隔医療、暗号資産の取引所とCFD・FX、宝くじとスポーツ賭博、オンラインのマッチング、著作権のあるコンテンツ)か確かめる、3 認定を取れる会社は各ポリシーのページから申請し、取れない会社はその広告と広告文・キーワード・リンク先を消す、4 1月30日より前に終わらせ、別のアカウントに広告を移さない、5 一時停止の通知が出たら、広告を消すのではなく認定を申請して解除を待つ", [
    ("f-b", "[広告]で「承認が必要」をさがす", ["キャンペーン > 広告のステータス列"]),
    ("f-b", "どのポリシーかを見る", ["日本で認定が要る5つに入るか"]),
    ("f-o", "申請する か 消す", ["取れないなら広告・キーワード・リンク先"]),
    ("f-p", "1月30日より前に終える", ["別アカウントに移さない"]),
    ("f-g", "止まったら認定を申請", ["消すだけでは解除されない"]),
])

# ---- AIタブ 2026-12-31:韓国政府のAIエージェントの代理電話の指針。たとえ:病院の受付にかかる、家族を名のる代理の電話
pair_fig("ai-call-hospital-analogy", "AIエージェントの代理電話への受け方を、病院の受付にかかる家族を名のる代理の電話にたとえた対応表:家族を名のる代理の電話はAIエージェントの電話、まず誰の代わりかを名のってもらうのはAIだと名のること、診療時間や持ち物は答えるのは営業時間や制度などの簡単な質問、本人の検査結果は電話では答えないのは本人確認が必要な質問は答えず本人に直接聞いてもらうこと、急病の知らせは先に受けるのは命や安全にかかわる緊急の通報は先に受けること、何度も同じことを聞く・どなる電話は切ってよいのは繰り返し・長電話・暴言は終えてよいこと、受付の決まりを病院で決めて記録を残すのは店や会社の対応の決まりと通話の記録", "病院の受付では", "AIの代理電話では", [
    ("家族を名のる", "代理の電話", "利用者の代わりに", "かけてくるAI"),
    ("まず誰の代わりか", "名のってもらう", "AIだと", "名のってもらう"),
    ("診療時間・持ち物は", "その場で答える", "営業時間などの", "簡単な質問は答える"),
    ("検査結果は", "電話で答えない", "本人確認が要る質問は", "本人に直接聞いてもらう"),
    ("急病の知らせは", "先に受ける", "命や安全の", "緊急の通報は先に"),
    ("何度も・どなる電話は", "切ってよい", "くり返し・暴言は", "終えてよい(長電話も)"),
    ("受付の決まりと", "電話のメモ", "対応の決まりと", "通話の記録"),
])
steps_fig("ai-call-shop-steps", "お店や会社がAIエージェントの電話に備えて今週やる順番:1 電話で答えてよいこと(営業時間・場所・空き状況など)と答えないこと(住所・予約の中身・支払いなど本人確認が要ること)を紙1枚に分ける、2 AIだと名のらない・同じ質問をくり返す・暴言のときは切ってよいと決めて、受ける人に伝える、3 予約や注文をAIが受けたいと言ったら、本人の名前と連絡先を聞き、折り返しかメールで本人に確かめる、4 よく聞かれることをホームページに書き、電話の自動音声でも案内する、5 AIからの電話を受けた日時・用件・結果をメモに残す", [
    ("f-o", "答えること・答えないことを分ける", ["営業時間・場所は答える", "本人の予約・支払いは答えない"]),
    ("f-p", "切ってよい場面を決めて伝える", ["名のらない・くり返し・暴言"]),
    ("f-b", "予約・注文は本人に確かめる", ["折り返しかメールで"]),
    ("f-b", "よく聞かれることはサイトへ", ["営業時間・料金・空き状況"]),
    ("f-g", "受けた電話をメモに残す", ["日時・用件・どう答えたか"]),
])

# ---- AIタブ 2026-12-31:Microsoft 365 Copilot の使用状況レポート。たとえ:社用スマホの利用明細
pair_fig("copilot-usage-phonebill-analogy", "Microsoft 365 Copilotの使用状況レポートを、社用スマホの利用明細にたとえた対応表:会社が人数分の月額を払う回線はCopilotのライセンス、毎月の利用明細は管理センターの使用状況レポート、電源を入れただけや着信を見ただけは通話に数えないのはCopilotの画面を開いただけは使ったに数えないこと、明細は2日ほど遅れて出るのはデータが48時間ほど遅れること、明細の名前は最初は伏せてあるのはユーザー名が既定で非表示、キャンペーン価格は初年度だけで2年目は通常料金なのはCopilot Businessの割引が初年度のみ、明細の契約種別の分け方が変わるのは12月のライセンス数の数え方の変更", "社用スマホでは", "Copilot では", [
    ("人数分の月額を", "払う回線", "Copilot の", "ライセンス"),
    ("毎月の", "利用明細", "管理センターの", "使用状況レポート"),
    ("電源を入れただけは", "通話に数えない", "画面を開いただけは", "「使った」に数えない"),
    ("明細は", "少し遅れて出る", "データは", "約48時間遅れ"),
    ("明細の名前は", "最初は伏せてある", "ユーザー名は", "既定で非表示"),
    ("キャンペーン価格は", "初年度だけ", "割引は初年度だけ", "(2年目は通常料金)"),
    ("契約種別の", "分け方が変わる", "ライセンスの", "数え方が変わった"),
])
steps_fig("copilot-license-review-steps", "Microsoft 365 Copilotのライセンスを更新の前に見直す順番:1 管理センターのレポート、使用状況、Microsoft Copilot、Copilotを開き、期間を90日にする、2 有効なユーザーとアクティブユーザーの数と率を見る、3 ユーザーの最終アクティビティの表を書き出し、最後に使った日が空か古い人を探す、4 その人に使わない理由を聞き、使い方を教えるか、ライセンスを別の人に付け替える、5 更新日と割引が終わったあとの金額を確かめ、必要な数だけ更新する", [
    ("f-o", "レポートを開き、期間を90日に", ["レポート → 使用状況 →", "Microsoft Copilot → Copilot"]),
    ("f-b", "有効なユーザーとアクティブを見る", ["アクティブ ユーザー率"]),
    ("f-b", "使っていない人を書き出す", ["最終アクティビティの日が空・古い"]),
    ("f-p", "理由を聞き、教えるか付け替える", ["すぐ外さず、まず1回聞く"]),
    ("f-g", "更新日と2年目の金額を確かめる", ["必要な数だけ更新する"]),
])

# ---- AIタブ 2027-01-01:Codex アプリの送信の不具合。たとえ:エアコン工事の作業員さんの写真
pair_fig("codex-diff-aircon-analogy", "Codexアプリが分析オフでもコードの変更を送っていた不具合を、エアコン工事の作業員さんが頼まれていない写真を本社に送っていたことにたとえた対応表:家に来て作業する作業員さんはフォルダの中でコードを直すCodexのアプリ、作業の前と後の部屋の写真はコードの変更の記録である差分、写真は本社に送らないでと頼むのは分析をオフにすること、写真だけ別の係が送っていたのは差分を送る部分がオフの設定を確かめていなかったこと、机の上に置いたばかりの書類も写ったのはまだ登録していない新しいファイルや作業前からの変更も送られたこと、立入禁止の札の部屋は撮らないのは.gitignoreで無視させたファイルは送られなかったこと、本社は写真を処分し一覧もないのはOpenAIがデータを消し何を受け取ったかの一覧は出せないと説明したこと", "エアコン工事では", "Codex アプリでは", [
    ("家で作業する", "作業員さん", "フォルダでコードを直す", "Codex のアプリ"),
    ("作業の前と後の", "部屋の写真", "コードの変更の記録", "(差分)"),
    ("「写真は本社に", "送らないで」", "分析(アナリティクス)を", "オフにする"),
    ("写真だけ", "別の係が送っていた", "差分の送信が", "オフを見ていなかった"),
    ("机の上の書類も", "写った", "未登録のファイル・", "途中の変更の中身も送信"),
    ("「立入禁止」の部屋は", "撮らない", ".gitignore の", "ファイルは送られない"),
    ("写真は処分、", "一覧もない", "データは消した、", "何が届いたかは出せない"),
])
steps_fig("codex-diff-check-steps", "Codexアプリの送信の不具合を受けて会社が今週やる順番:1 2026年6月から12月31日にCodexのデスクトップアプリを使った人と、開いたフォルダを書き出す、2 そのフォルダに本物のAPIキーやパスワード、お客さまの情報が入ったファイルがあったか、.gitignoreに書かれていたかを確かめる、3 あった、またはわからない鍵は、サービスの管理画面で作り直し、古い鍵を無効にして利用履歴を見る、4 .gitignoreに.envなどの秘密のファイルを足す、5 アプリを最新にし、鍵はファイルに書かない、書くなら.gitignoreに入れるを社内の決まりにする", [
    ("f-o", "使った人と開いたフォルダを書き出す", ["2026年6月〜12月31日"]),
    ("f-b", "本物の鍵・お客さまの情報があったか", [".gitignore に書いてあったか"]),
    ("f-p", "あれば鍵を作り直し、古い鍵を無効に", ["利用履歴も見る"]),
    ("f-b", ".gitignore に秘密のファイルを足す", [".env ・ .env.* ・ *.pem など"]),
    ("f-g", "アプリを更新し、社内の決まりにする", ["鍵はファイルに書かない"]),
])

# ---- AIタブ 2027-01-01:Gemini 3.8 Flash の値上げ。たとえ:お米の銘柄の値上げ
pair_fig("gemini-price-rice-analogy", "Gemini 3.8 Flashの値上げを、年内すえおきだったお米の銘柄が1月1日から倍になったことにたとえた対応表:いつも買っている銘柄はGemini 3.8 Flashと3.6 Flash、1月1日から倍の値段は入力0.75ドルから1.50ドル・出力3.75ドルから7.50ドル、1kgあたりの値段は100万トークンあたりの値段、同じ値段になった新米はGemini HeliumとGemini 4 Hydrogen、半分以下のブレンド米はGemini 3.5 Flash-Lite、配達日を決めない業務用の注文は半額なのはBatchとFlex、試食は無料のままなのは無料枠、銘柄を変えると炊きあがりが変わるのはモデルが変わると答えが変わること", "お米の売り場では", "Gemini API では", [
    ("いつも買っている", "銘柄", "Gemini 3.8 Flash", "(と 3.6 Flash)"),
    ("1月1日から", "倍の値段", "入力0.75→1.50ドル", "出力3.75→7.50ドル"),
    ("1kg あたりの", "値段", "100万トークン", "あたりの値段"),
    ("同じ値段になった", "新米", "Gemini Helium・", "Gemini 4 Hydrogen"),
    ("半分以下の", "ブレンド米", "Gemini 3.5", "Flash-Lite"),
    ("配達日を決めない", "業務用の注文は半額", "Batch・Flex は", "半額"),
    ("銘柄を変えると", "炊きあがりが変わる", "モデルを変えると", "答えが変わる"),
])
steps_fig("gemini-price-review-steps", "Gemini 3.8 Flashの値上げを受けて会社がやる順番:1 自社の道具やプログラムが使っているモデル名を調べ、3.8 Flashか3.6 Flashかを確かめる、2 先月の使用量のトークン数に1月からの単価をかけて今月の額を計算する、3 名前や連絡先を消した同じ10件でHeliumとFlash-Liteを試し、正しさ・長さ・1件の額を比べる、4 急がない仕事は半額のBatchに回す、5 Google Cloudの予算とアラートで月の予算とお知らせを決めてから切りかえる", [
    ("f-o", "使っているモデル名を調べる", ["3.8-flash・3.6-flash なら対象"]),
    ("f-b", "先月の使用量で今月の額を計算", ["入力1.50ドル・出力7.50ドル"]),
    ("f-p", "同じ10件で乗りかえ先を試す", ["Helium・Flash-Lite で正しさ・長さ・額"]),
    ("f-b", "急がない仕事は Batch に回す", ["半額(12月までの額にもどる)"]),
    ("f-g", "予算とお知らせを決めて切りかえる", ["Google Cloud の予算とアラート"]),
])

# ---- 電話専用広告の終了と移し方(ads/call-only-ads-migration):ポストに入る出前のメニュー表
pair_fig("call-ads-menu-analogy", "電話専用広告の終了と移し方を、ポストに入る出前のメニュー表にたとえた対応表:番号だけの電話カードが電話専用広告で2月で配れなくなる、メニュー表の下の電話番号の欄がレスポンシブ検索広告の電話番号アセット、メニュー表ごとにちがう番号がGoogleの転送電話番号と通話レポート、注文まで話した電話だけ数えるのが決めた長さより長い通話を成果にすること、開いている時間だけ番号を書くのが表示する曜日と時間の設定、注文の多い地域に多く配るのが自動入札", "出前のメニュー表では", "Google 広告では", [
    ("番号だけの", "電話カード", "電話専用広告", "2027年2月で表示終了"),
    ("メニュー表の下の", "電話番号の欄", "レスポンシブ検索広告", "+電話番号アセット"),
    ("メニュー表ごとに", "ちがう番号", "Google の転送電話番号", "(通話レポート)"),
    ("注文まで話した", "電話だけ数える", "決めた長さより長い", "電話を成果に(初期60秒)"),
    ("開いている時間だけ", "番号を書く", "表示する曜日・時間", "([詳細設定])"),
    ("注文の多い地域に", "多く配る", "自動入札が電話の", "多い検索に多く出す"),
], lcls="f-o", rcls="f-b")
steps_fig("call-ads-migration-steps", "電話専用広告から移す順番:1 キャンペーンの広告の一覧で広告タイプの列を見て電話専用広告を探し、3か月の通話数をメモする、2 ビジネスの名前を入れ、アセットから電話番号アセットを作り、詳細設定で電話に出られる曜日と時間だけにする、3 同じ広告グループにレスポンシブ検索広告を作り、その他のアセットタイプから電話番号アセットを付ける、4 目標から広告経由の通話数を作り通話レポートをオンにする、5 2週間で電話が前の平均の7割以上来ていれば古い広告を一時停止してから削除する", [
    ("f-o", "電話専用広告を探す", ["[キャンペーン]→[広告]の「広告タイプ」の列", "3か月の通話数をメモ"]),
    ("f-b", "電話番号アセットを作る", ["[アセット]→[+]→[電話]", "[詳細設定]で電話に出られる時間だけ"]),
    ("f-b", "新しい広告に付ける", ["同じ広告グループにレスポンシブ検索広告", "[その他のアセットタイプ]から選ぶ"]),
    ("f-p", "電話を成果として数える", ["[目標]→「広告経由の通話数」", "通話レポートをオン"]),
    ("f-g", "電話が来てから古い広告を消す", ["2週間で前の平均の7割以上なら", "一時停止 → 1週間後に削除"]),
])

# ---- ニュース 2027-01-01:薄いページの消し方(noindex・404・robots.txt)。たとえ:電話帳の掲載と調査員
pair_fig("remove-phonebook-analogy", "薄いページを検索から消す方法を、電話帳の掲載をやめることにたとえた対応表:電話帳はGoogleの検索に載っているページの一覧であるインデックス、店を回って確かめる調査員はGoogleのクローラー、店先の「次から載せないで」の札はnoindex、店じまいして空き家にするのは404や410、門の「調査員 立入禁止」はrobots.txtのブロックで札が読めず古い掲載が残る、掲載の上に貼る目隠しシールは削除ツールで約6か月だけ、調査員は人気の店ほどよく来てあまり来ない店は数か月後なのは再クロールの間隔", "電話帳では", "Google 検索では", [
    ("電話帳の", "掲載", "検索に載っている", "ページの一覧"),
    ("店を回って", "確かめる調査員", "Google の", "クローラー"),
    ("店先の「次から", "載せないで」の札", "noindex", "(ページに書く)"),
    ("店じまいして", "空き家にする", "404・410", "(ページを消す)"),
    ("門に「調査員", "立入禁止」", "robots.txt で", "ブロック → 札が読めない"),
    ("掲載の上の", "目隠しシール", "削除ツール", "(約6か月だけ)"),
    ("人気のない店には", "調査員がなかなか来ない", "見に来るまで", "数週間〜数か月"),
])
hbar_fig("remove-joto-weekly", "運営者が2026年12月10日ごろに消したペットのサイトの譲渡会のページの、検索の表示回数の1日平均:11月18日から24日は60回、11月25日から12月1日は60回、12月2日から8日は65回、消した後の12月9日から15日は18回、12月16日から22日は14回、12月23日から29日は19回、12月30日から31日は8回。3週間たってもゼロにはならない", "消したページの検索の表示(1日平均)", [
    ("11/18〜24", 60.3, "f-b", "60回"),
    ("11/25〜12/1", 60.0, "f-b", "60回"),
    ("12/2〜8", 64.7, "f-b", "65回"),
    ("12/9〜15", 18.4, "f-o", "18回 ← 消した"),
    ("12/16〜22", 13.7, "f-o", "14回"),
    ("12/23〜29", 18.9, "f-o", "19回"),
    ("12/30〜31", 8.0, "f-o", "8回"),
], 70, note="Search Console、URL に /joto/ をふくむページ", lw=100)
steps_fig("remove-method-steps", "薄いページを検索から外すときの順番:1 消す前に、直せるか・ほかのページにまとめられるかを決める。2 まとめるなら301で転送、消すなら404か410、ページを残すならnoindex。3 サイト内のリンクとサイトマップから外す。4 robots.txtではブロックしない。Googleが見に来て札を読むまで待つ。5 Search Consoleで404とnoindexの数が増えたか、残りのページを目に見えてよくしたかを確かめる", [
    ("f-o", "直せる? まとめられる?", ["消すのは最後の手段(Google の指針)"]),
    ("f-b", "外し方を1つ選ぶ", ["まとめる=301・消す=404/410", "ページは残す=noindex"]),
    ("f-b", "リンクとサイトマップから外す", ["メニュー・一覧・関連記事も"]),
    ("f-p", "robots.txt でブロックしない", ["Google が見に来て札を読むまで待つ"]),
    ("f-g", "Search Console で確かめる", ["404・noindex の数がふえたか", "残りのページを目に見えてよくする"]),
])

# AIタブ 2027-01-02(ai/ai-era-web-security)
pair_fig("web-sec-shop-analogy", "AIが脆弱性を見つける時代のWebサービスの守り方を、商店街のお店の万引き対策にたとえた対応表:お店はWebサービス、売り場の死角はプログラムの穴(脆弱性)、死角を一晩で全部見つける道具はAIの脆弱性さがしで店長も万引き犯も使える、棚の配置がえと防犯ミラーは更新(パッチ)、使っていない裏口と倉庫は使っていない機能や古いページ、警備員のいる駅ビルに入るのは守りを任せられるサービスを使うこと、シャッターの鍵の型の入れかえは暗号と証明書の入れかえ", "お店の万引き対策では", "Webサービスでは", [
    ("お店", "", "Webサービス・", "会社のサイト"),
    ("売り場の死角", "(棚のかげ)", "プログラムの穴", "=脆弱性"),
    ("死角を一晩で", "全部見つける道具", "AIの脆弱性さがし", "(守る側も使える)"),
    ("棚の配置がえ・", "防犯ミラー", "更新(パッチ)", "を当てる"),
    ("使っていない", "裏口・倉庫", "使っていない機能・", "古いページ"),
    ("警備員のいる", "駅ビルに入る", "守りを任せられる", "サービスを使う"),
    ("シャッターの", "鍵の型の入れかえ", "暗号・証明書の", "入れかえ"),
])
steps_fig("web-sec-ai-2026-timeline", "2026年にAIが脆弱性さがしで起こしたこと:2月にAnthropicのClaude Opus 4.6がオープンソースの深刻な脆弱性を500件以上見つけた。5月にMozillaがClaude Mythos Previewで見つけた271件をFirefox 150で直した。5月にGoogleが、攻撃する側がAIで作ったとみられるゼロデイを初めて確認した。11月にOpenAIがLinuxの権限を乗っ取れる脆弱性948件を、1件あたり約1,279ドルで見つけた。12月にAnthropicとOpenAIが楕円曲線暗号の数学の弱点を見つけたと発表し、ChromeはP-256の認証局を2027年3月15日から信頼しないと決めた", [
    ("f-b", "2月 Anthropic", ["深刻な脆弱性を500件以上発見", "(オープンソースの部品)"]),
    ("f-b", "5月 Mozilla", ["AIが見つけた271件を", "Firefox 150 で直した"]),
    ("f-o", "5月 Google", ["攻撃する側がAIで作った", "ゼロデイを初めて確認"]),
    ("f-b", "11月 OpenAI", ["Linux の穴948件", "1件あたり約1,279ドル"]),
    ("f-p", "12月 暗号", ["楕円曲線暗号の数学の弱点", "Chrome が証明書のルール変更"]),
], numbered=False)
hbar_fig("web-sec-cve-count", "1月から11月に公開された脆弱性の番号(CVE)の数:2023年は2万8,264件、2025年は4万4,340件、2026年は10万7,112件。2026年は前の年の約2.4倍。出典はアシュアードの2026年セキュリティレポート(NVD、2026年11月30日時点)", "公開された脆弱性の数(1〜11月)", [
    ("2023年", 28264, "f-b", "2万8,264件"),
    ("2025年", 44340, "f-b", "4万4,340件"),
    ("2026年", 107112, "f-o", "10万7,112件"),
], 125000, note="アシュアード調べ(NVD、2026年11月30日時点)", lw=60)
steps_fig("web-sec-crypto-deadlines", "暗号と証明書の入れかえの期限:2027年1月15日までにCloudflareが管理している証明書を自動で入れかえる。2月23日にWindowsがP-256のルート証明書を信頼しなくなる。3月15日にChrome・Edge・AppleがP-256の認証局の証明書を信頼しなくなる。2031年までに政府の優先度が高いシステムを耐量子計算機暗号へ移す。2035年までに政府機関全体を原則として移す", [
    ("f-g", "2027年1月15日", ["Cloudflare が管理する証明書を", "自動で入れかえ終わる予定"]),
    ("f-o", "2027年2月23日", ["Windows が P-256 の", "ルート証明書を信頼しなくなる"]),
    ("f-o", "2027年3月15日", ["Chrome・Edge・Apple が", "P-256 の認証局を信頼しなくなる"]),
    ("f-p", "2031年まで", ["政府の優先度が高いシステムを", "新しい暗号(PQC)へ"]),
    ("f-p", "2035年まで", ["政府機関全体を", "原則として新しい暗号へ"]),
], numbered=False)
steps_fig("web-sec-seven-steps", "AI時代にWebサービスを続けるための7つの手順:1 持っているサイト・サービス・管理画面を書き出す。2 使っていないものを閉じる。3 自動更新をオンにし、悪用が確認された穴は数日で直す。4 管理画面のログインをパスキーか二段階認証にする。5 証明書のチェーンにP-256の認証局がないか3月15日より前に確かめる。6 バックアップを取り、戻す練習をする。7 自分のサイトをAIにも点検させ、直す順番を決める", [
    ("f-b", "持ちものを書き出す", ["サイト・ドメイン・管理画面・", "プラグイン・秘密のキー"]),
    ("f-o", "使っていないものを閉じる", ["古いページ・試しに作った", "アプリ・止めたキャンペーン"]),
    ("f-b", "自動更新をオンにする", ["悪用が確認された穴は", "数日以内に直す"]),
    ("f-b", "管理画面の入口を固くする", ["パスキーか二段階認証", "会社の外から開けなくする"]),
    ("f-p", "証明書を確かめる", ["P-256 の認証局がないか", "3月15日より前に"]),
    ("f-g", "バックアップと戻す練習", ["別の場所に保存し", "年1回は戻してみる"]),
    ("f-g", "AIにも点検させる", ["指摘を仕分けて", "直す順番を決める"]),
])
cards_fig("web-sec-own-review", "当サイトの診断ツールなどを動かすプログラム3ファイル・1,446行をAIに点検させた結果の仕分け:すぐ直すものは0件。次に直すものが2件で、外の部品をバージョンの名札で呼んでいることと、通知の登録を大量に送られると新しい登録が止まる余地。設計どおりか影響がないものが3件で、ブラウザ以外からの呼び出しは回数の制限で止める作り、DNSの確認に失敗したときに通す作り、除外するIPの範囲の抜け。自分では変えられないものが1件で、通知の暗号が規格でP-256に決まっていること", [
    ("f-g", "すぐ直す 0件", ["秘密の値はコードになし", "外の部品(npm)は0個"]),
    ("f-o", "次に直す 2件", ["外の部品をバージョンの名札で呼ぶ", "通知の登録を大量に送られる余地"]),
    ("f-b", "設計どおり・影響なし 3件", ["回数の制限で止める作り など", "(AIの指摘を人が読んで判断)"]),
    ("f-p", "自分では変えられない 1件", ["通知の暗号は規格で P-256", "ブラウザと規格の更新待ち"]),
], numbered=False)

# ---- AIタブ 2027-01-02:ChatGPT の Dots の会議メモ。たとえ:講義を録音してノートにまとめる学生
pair_fig("dots-meeting-lecture-analogy", "ChatGPTのDotsの会議メモを、大学の講義を録音してノートにまとめる学生にたとえた対応表:学生のレコーダーはMacのマイクとパソコンの音で会議を聞くドット、レコーダーは出席簿にのらないのはドットが会議の参加者に出ず相手に通知もしないこと、録音の前に先生に聞くのは全員に文字起こしを伝えて同意を待ち一人でも断ったら録らないこと、文字に起こしたら音声は消すのは音声が処理のあと消えること、書き起こしの紙はとっておくのは一字一句の文字起こしが最初の設定では期限なしで残ること、ノートは自分だけのものはメモが自分のSpaceに保存されること、授業中にとなりに小声で聞くのは会議中にドットへこっそり質問できること", "講義の録音では", "Dots の会議メモでは", [
    ("学生の", "レコーダー", "会議を聞くドット", "(Mac のマイクと音)"),
    ("レコーダーは", "出席簿にのらない", "参加者に出ない・", "相手に知らせない"),
    ("録音の前に", "先生に聞く", "全員に伝えて同意を待つ", "断られたら録らない"),
    ("文字に起こしたら", "音声は消す", "音声は処理のあと", "消える(最初の設定)"),
    ("書き起こしの紙は", "とっておく", "文字起こしは", "初期設定では期限なし"),
    ("ノートは", "自分だけのもの", "メモは自分の", "Space に保存"),
    ("授業中にとなりに", "小声で聞く", "会議中にドットへ", "こっそり質問"),
])
steps_fig("dots-meeting-rules-steps", "ChatGPTのDotsの会議メモを社内で使い始めるまでの順番:1 会社のプランがBusinessかEnterpriseか、会議をする人がMacでChatGPTアプリが26.1218.0以降かを確かめる、2 録音の同意の一言を決め、一人でも断ったら録らないと決める、3 一字一句の文字起こしを何日残すかを決める(Enterpriseは管理者が設定)、4 使う人と役割をしぼり、Enterpriseは1月14日からの課金を契約の担当者に伝える、5 最初の1か月はAIのメモとメールの下書きを人が読んで直してから使う", [
    ("f-o", "プランと Mac を確かめる", ["Business・Enterprise", "ChatGPT アプリ 26.1218.0 以降"]),
    ("f-p", "同意の一言を決める", ["「文字起こしします。よろしいですか」", "断られたら録らない"]),
    ("f-b", "文字起こしを残す期間を決める", ["最初の設定では期限なし", "Enterprise は管理者が設定"]),
    ("f-b", "使う人をしぼる", ["Enterprise は1月14日から課金"]),
    ("f-g", "最初の1か月は人が読んで直す", ["メモ・お礼のメールの下書き"]),
])

# ---- AIタブ 2027-01-02:AI社員の外注の費用。たとえ:工場の1つのラインに検品の機械を入れる
pair_fig("ai-employee-inspection-analogy", "AI社員の外注を、町の工場が1つのラインに検品の機械を入れることにたとえた対応表:1つのラインだけに入れるのは事務の仕事を1つだけ任せること、据え付けの工事代は構築費80万円から、毎月の保守代は運用費月8万円からでAIの利用料やサーバー代や修正がこみ、規格外の品を脇によけてブザーで知らせるのは金額の合わない請求書を保留して知らせること、出荷のハンコは検品係なのはお客さまへの送信と会計への登録を担当者が確かめること、ショールームの実演機はデモで再現データを使いAIは動いていない、2本目のラインは別の見積もりなのは2つ目の仕事や連携で金額が上がること", "工場の検品の機械では", "AI社員の外注では", [
    ("1つのラインだけに", "入れる", "事務の仕事を", "1つだけ任せる"),
    ("据え付けの", "工事代", "構築費", "80万円〜(税別)"),
    ("毎月の保守代", "(部品・調整こみ)", "運用費 月8万円〜", "(AIの利用料・修正こみ)"),
    ("規格外の品を", "脇によけてブザー", "金額の合わない請求書を", "保留して知らせる"),
    ("出荷のハンコは", "検品係", "送信・会計への登録は", "担当者が確かめる"),
    ("ショールームの", "実演機", "デモは再現データ", "(AIは動いていない)"),
    ("2本目のラインは", "別の見積もり", "2つ目の仕事・連携は", "金額が上がる"),
])
hbar_fig("ai-employee-breakeven-hours", "AI社員の外注の費用(構築80万円と運用月8万円、税別の最低の額)を、元が取れる1か月あたりの減らす時間に直した図:1年目は人件費が1時間2,000円なら月73時間、3,000円なら月49時間。2年目からは2,000円なら月40時間、3,000円なら月27時間。会社のサイトの例は月50時間減", "元が取れる1か月の時間(当サイトの計算)", [
    ("1年目・2,000円", 73, "f-o", "月73時間"),
    ("1年目・3,000円", 49, "f-o", "月49時間"),
    ("2年目・2,000円", 40, "f-b", "月40時間"),
    ("2年目・3,000円", 27, "f-b", "月27時間"),
    ("会社の例(60→10)", 50, "f-g", "月50時間減"),
], 85, note="人件費は1時間あたりの仮の額。税別・最低の料金で計算", lw=120)

# ---- ニュース 2027-01-02:Google-Agent をボット対策で止めない。たとえ:お店の入口の警備員と、お客さんに頼まれて来た買い物代行の人
pair_fig("google-agent-guard-analogy", "Google-Agentを、お店の入口の警備員と、お客さんに頼まれて来た買い物代行の人にたとえた対応表:お店はあなたのサイト、入口の警備員はCloudflareなどのボット対策やWAF、お客さんに頼まれて来た買い物代行の人はGoogle-Agent、会社の制服と社員証はユーザーエージェントとIPアドレスの一覧と署名、入口の「取材お断り」の張り紙はrobots.txtで頼まれて来た人には当てはまらない、レジや試着室でも呼び止めるのは検索やカートや予約やフォームの送信の途中のCAPTCHA、同じ会社の代行の人は1時間に3人までは共有IPのレート制限、社員証を確かめて通すのはGoogleがすすめる許可のルール", "お店の入口では", "あなたのサイトでは", [
    ("お店", "", "あなたのサイト", ""),
    ("入口の警備員", "", "ボット対策・WAF", "(Cloudflare など)"),
    ("お客さんに頼まれた", "買い物代行の人", "Google-Agent", "(Google のAIエージェント)"),
    ("会社の制服と", "社員証", "名のり(UA)・IPの一覧", "・署名"),
    ("入口の", "「取材お断り」の張り紙", "robots.txt", "(頼まれた人には効かない)"),
    ("レジや試着室でも", "呼び止める", "検索・カート・予約・", "フォームの途中の CAPTCHA"),
    ("「同じ会社の人は", "1時間に3人まで」", "同じIPの", "回数の制限"),
])
steps_fig("google-agent-check-steps", "Google-Agentを止めていないか確かめて許可する順番:1 自分のサイトの前にボット対策があるかを知る(Cloudflare、サーバー会社の国外アクセス制限、WordPressのセキュリティのプラグイン)、2 AIエージェントを止める設定がないか見る(CloudflareのAI Crawler and Agent access policiesのAgent、エックスサーバーのREST APIの国外アクセス制限)、3 アクセスの記録でGoogle-Agentの文字を探して止められていないか見る、4 止めていたら名のりとIPの一覧で確かめた上で許可し、広い禁止より先に効くようにする、5 IPの一覧の更新とフォームの回数の制限を見直す", [
    ("f-o", "入口にボット対策があるか知る", ["Cloudflare・サーバー会社の国外アクセス制限", "WordPress のセキュリティのプラグイン"]),
    ("f-p", "AIエージェントを止める設定を探す", ["Cloudflare の「Agent」の方針", "エックスサーバーの REST API の国外制限"]),
    ("f-b", "記録で「Google-Agent」を探す", ["アクセスの記録で 403・429・CAPTCHA", "になっていないか見る"]),
    ("f-b", "確かめてから許可する", ["名のり+IPの一覧(+署名)で本物か見る", "広い禁止のルールより先に効かせる"]),
    ("f-g", "一覧の更新と回数の制限を見直す", ["IPの一覧は12月30日にも更新", "同じIPから多くの人が来る前提で"]),
])

print(sorted(os.listdir(OUT)))
