# AIタブ(/ai/)の記事を毎日書く手順

2026-12-15 Nori さん「AIってタブを追加して。Anthropic、OpenAI、メタ、グーグル、そのほか主要なプレイヤーの最新ニュースとベンチャー含めた、Instinct とかのニュースとか、具体的なビジネスでのAIの活用の方法とかグローバルで毎日記事書いて、最初は一日3本くらい」。

- カテゴリ:`ai`(site.json の名前「AIニュース・活用」、メニューの表示は「AI」)。記事は `content/articles/ai/<英語スラッグ>.md`。
- 本数:**1日3本**(Nori さんが減らすと言うまで)。濃い記事が3本そろわない日は、薄い記事で数を合わせず、本数を減らして理由を PR に書く(2026-12-04 Nori さん「書くことが目的じゃない。濃い内容、役に立つ内容を」)。
- 毎日のスケジュール実行(新しいスレッドで動く)がこのファイルに従う。決まりを変えるときはこのファイルを直す(スケジュールの指示文は作り直さないと変えられないため)。

## 3本の組み合わせ(目安)

1. **大手のニュース**:Anthropic・OpenAI・Google(Gemini・DeepMind)・Meta・Microsoft・Amazon・Apple・xAI など。新しいモデル、ChatGPT・Gemini・Claude・Meta AI の新機能、提供国・料金の変更。
2. **ベンチャー・AI広告/マーケティングの新サービス**:AIエージェント(Instinct、Meta の Muse など)、AIの広告・販促・接客の新サービス、大きな資金調達や買収で、会社の仕事に関係するもの。
3. **ビジネスでの活用方法**:中小企業がその週から試せる、具体的な使い方(どの道具の、どの画面で、何を入れて、何を確かめるか)。新しい道具の発表や、公式の事例をきっかけにする。

同じ日に同じ会社が3本にならないようにする。

## ニュースの担当の分け方(ダブらせない)

- **SEO・AIO・広告の仕様変更**(コアアップデート、AI Overviews・AIモード、Search Console・GA4・Google 広告の仕様、クローラー・robots.txt)は **ニュース(`news`)の担当**(`docs/news.md`、毎日17:37)。AIタブでは書かない。
- AIタブは、それ以外の **AI企業・AIサービスの話** と **AIの活用方法**。
- 書く前に、`content/articles/news/` と `content/articles/ai/` の最近の記事、`content/news-triage.json`、`content/ai-topics.json` を見て、同じ話題がないか確かめる。ニュース側が「海外だけ」で見送った話(例:米国だけの機能)は、AIタブで「世界の動き」として書いてよい。その場合も「日本で使えるか」を必ず書く。
- 扱った話題(書いた・見送った)は `content/ai-topics.json` に `"<一次資料のURL>": "written:ai/<スラッグ>"` または `"skipped:<短い理由>"` で残す。

## 毎日の手順

1. `main` を最新にして、`AGENTS.md`・`docs/writing.md`・このファイルを読む。
2. 直近2〜3日の発表を集める。公式のニュースルームを先に見る:Anthropic(anthropic.com/news・claude.com/changelog)、OpenAI(openai.com/index・help.openai.com のリリースノート)、Google(blog.google)、Meta(about.fb.com/news)、Microsoft・Amazon(aboutamazon.com)。WebSearch で「AI news <日付>」も見て、ベンチャーの動きを拾う。**必ず公式の発表ページまでたどる。**
3. 候補ごとに「中小企業の会社の人が読んで、何かできるようになるか」で選ぶ。研究の話・株価・人事だけの話は見送る。
4. 書く(下の「書き方」)。図を2枚(たとえの対応表+やることの図)、実際の画面を1枚以上。
5. `python3 tools/build.py . && python3 tools/seo_check.py .` で NG 0・WARN 0。ブランチを切って PR を出し、SEO check が緑ならマージする(AGENTS.md の standing approval)。
6. `docs/writing.md` の「使ったたとえ一覧」に1本ずつ足し、`content/ai-topics.json` を更新し、`docs/ai/handoff.md` に1行残す。

## 書き方(docs/writing.md に加えて)

- 冒頭に `> **ひとことで言うと**:` を、身近なたとえで1〜2文。たとえは記事ごとに選び直す(候補を3つ出していちばん合うもの。使ったたとえ一覧と同じ場面は使わない。図書館は使わない)。
- 続けて `**あなたがやること:**`。会社の人が **今週何をするか** を番号つきで3つまで。日本で使えないものは「今は何もしなくて大丈夫」と先に書き、そのうえで今からできる準備を書く。
- 最初の太字の段落で「だれが・いつ・何を発表したか」を言い切り、公式ページへのリンクと確認日を付ける。
- H2 の流れ:`何が変わった? [初級]`(たとえの図・前と後の表・実際の画面・「日本で使える?」)→ `会社の仕事では、どう使える? [初級]` → `どう試す/何を準備する? [中級]`(今週・今月、手順、チェックリスト、やってはいけないこと)→ `数字の読み方と、わかっていないことは? [上級]`(一次資料の細部、会社自身が書いている注意点、未確認のこと、一次資料の一覧)→ `## よくある質問`。
- **会社の発表の数字は「その会社が出した数字」と書く**(ベンチマーク、事例、利用者数)。他社のほうが上の項目があれば、それも書く。
- **日本で使えるか** を必ず書く(公式の対象国・対象プラン・言語)。わからなければ「発表に書かれていない」と書く。
- 一次情報:当サイトで実際に試した・開いた・測った結果を1つ以上(画面を開いて確かめたこと、運営者のサイトの GA4 / Search Console の数字など)。試していないことを体験談にしない。
- 画面:発表ページや、その道具の画面を内蔵ブラウザで撮って `tools/screens.py` で作る。**他社の記事やデモの画像を、そのまま切り取って使わない**(発表ページの文字の部分を撮る)。cookie の同意は「拒否」を選ぶ。ログインや規約への同意が必要な画面の先には進まない。
- タイトル28〜40字、description 80〜120字。サムネイルは自動(AIタブの記事には公開日が入る)。
- 内部リンク3本以上(AIO・広告の関係する記事、用語集、`/ai/` の関連記事)。
- ロードマップ(`content/roadmap.json`)は、ステップの内容に直接関係する記事だけ足す(AIのニュースは足さなくてよい)。

## 発表元(まず見るところ)

| 会社 | ページ |
|---|---|
| Anthropic | https://www.anthropic.com/news ・ https://claude.com/changelog |
| OpenAI | https://openai.com/news/ ・ https://help.openai.com/en/articles/6825453-chatgpt-release-notes |
| Google | https://blog.google/ (Gemini・Labs・Ads & Commerce) |
| Meta | https://about.fb.com/news/ ・ https://www.facebook.com/business/news |
| Microsoft | https://blogs.microsoft.com/ |
| Amazon | https://www.aboutamazon.com/news |

openai.com は WebFetch で開けないことがあるので、そのときは内蔵ブラウザ(Claude_Browser)の get_page_text で読む(日本語版 `openai.com/ja-JP/...` があればそちらを使う)。
