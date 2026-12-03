# 広告運用の定期更新(10日に1回)

2026-12-03 Nori さん「広告運用は、10日1回更新」。毎月1日・11日・21日に、決まった手順で広告運用の記事(`content/articles/ads/` と、関係する `cost/` `analytics/` `lp-creative/`)を新しくします。ニュースは別(`docs/news.md`、毎日)。

## 手順

1. `main` を最新にして `AGENTS.md`・`docs/writing.md`・`docs/ai/handoff.md`・このファイルを読む。開いている PR を確かめ、同じ記事を二重に直さない。
2. **前回からの新しい発表を集める**(下の「見る場所」)。アメリカで先に始まった機能を優先し、**日本で使えるか**(日本語のヘルプ・日本の公式ブログ・提供国の一覧)を必ず確かめる。
3. 1回で行うのは次のどちらか(両方でもよい)。質を落としてまで数を出さない。
   - **既存記事の更新**:仕様・提供国・数字が変わったものを直し、`updated:` と本文の確認日を今日にする。とくに `ads/us-ad-ai-features`(米国の新機能と実績のまとめ)の表は毎回見直す。
   - **新記事1本**:新しい機能や、読者(兼任の広告担当・経営者)が困っていることで、まだ記事がないもの。
4. 数字は「だれが測ったか・何とくらべたか・期間・国」を書く。広告の会社の発表は「自社の発表」と書く。報道だけで確かめたものは「報道で確認」と書く。
5. `docs/writing.md` のルールをすべて守る(冒頭で答える、その記事にいちばん合うたとえ、図、実際の画面の画像 `{{screen:…}}`、[初級][中級][上級]、よくある質問、内部リンク3本以上)。各記事に「広告主・サイトの持ち主がやること」を、どこを開いて何を押すかまで具体的に書く。
6. `python3 tools/figures.py`(図を足したとき)→ `python3 tools/build.py .` → `python3 tools/seo_check.py .` で NG 0。ブランチを作って PR、SEO check が緑ならマージ(AGENTS.md の決まり)。
7. `docs/ai/handoff.md` に1行、下の「更新の記録」に1行足す。

## 見る場所

- Google:Google 広告ヘルプ(英語・日本語)、blog.google の Ads & Commerce、Google Japan ブログ、business.google.com(英語・日本語の事例)。報道は Search Engine Journal・PPC Land・Search Engine Roundtable
- Meta:決算説明の資料(investor.atmeta.com、四半期ごと)、Meta for Business のニュース
- OpenAI:openai.com の ChatGPT の広告の発表(「Testing ads in ChatGPT」の追記)
- Microsoft 広告:about.ads.microsoft.com のブログ
- LINEヤフー・TikTok・Amazon 広告:日本で使える新機能があれば

## 追いかけていること(2026-12-03 時点)

- Google の AI による概要・AI モードの「中」の広告が日本で始まるか(今は英語のみ)
- 動的検索広告の AI Max への自動切り替え(2027年2月から)
- ChatGPT の広告の成果の数字・料金表・日本の管理画面
- Meta の次の決算(2027年1月ごろ)の Advantage+ の数字

## 更新の記録

| 日付 | やったこと |
|---|---|
| 2026-12-03 | 新記事 ads/ai-max・ads/ai-search-ads・ads/us-ad-ai-features、Meta 決算の数字(PR #63) |
