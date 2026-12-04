---
title: Bing・Yahoo!のAI検索とは?Google以外のAIO対策
seo_title: Bing・Yahoo!のAI検索と対策|Bing Webmaster Tools
description: Bing・Yahoo!検索・DuckDuckGo・BraveのAI検索のしくみと、どこの検索データを使っているかを実際の画面で解説。Bing Webmaster ToolsやIndexNowなど、サイト運営者がやることもまとめます。
date: 2026-12-04
updated: 2026-12-04
summary: 2026年12月時点で、Bing・Yahoo!検索・DuckDuckGo・Brave も検索結果の上にAIの答えを出しています。Yahoo!検索は Google の検索エンジンを使っているので Google 対策がそのまま効きます。Bing の索引は Copilot・DuckDuckGo・ChatGPT 検索にも使われるので、Bing Webmaster Tools への登録と IndexNow での更新の連絡、ボットを止めないことの3つをやっておきましょう。
---
Google 以外の検索も、2026年12月には **ほとんどが「AIの答え」を出すようになっています**。Bing は検索結果のいちばん上に「AI Overview」を出し、「AIモード」のタブ(Microsoft の呼び名は Copilot Search)も日本語で使えます。Yahoo!検索は AI の答えと「AIモード」「Agent i」、DuckDuckGo は「Search Assist」、Brave は検索結果の上の AI の答えと「Ask Brave」です(どれも2026年12月4日に当サイトで画面を確かめました)。

サイトを運営する人がやることは、エンジンの数ほど多くありません。**Yahoo!検索は Google の検索エンジンを使っている** ので、Google の対策がそのまま効きます。残りの多くは **Bing の検索データ(索引)** を使っているので、**① Bing Webmaster Tools に登録する ② IndexNow で更新を知らせる ③ ボットを止めない** の3つをやれば、Copilot・DuckDuckGo・ChatGPT 検索までまとめて土台ができます。

たとえるなら、検索は **「問屋」と「お店」** の関係です。品物(ページ)を集めて倉庫に置いておく問屋が Google・Bing・Brave で、Yahoo!検索・DuckDuckGo・ChatGPT などの多くのお店は、その問屋から仕入れて店頭に並べています。AI の答えは、店員さんが「この品物はこういうものですよ」と説明してくれるようなものです。だから、お店を1軒ずつ回るより、**大きな問屋の倉庫に自分の商品を入れてもらう** ほうが早く広く届きます。ただし本物の問屋とちがって、お金を払っても倉庫での置き場所(順位)は良くなりません。また、ChatGPT や DuckDuckGo のように、お店が自分でも少し仕入れに来る(自前のボットで読みに来る)ことがあります。

この記事では、Google 以外の検索がどう AI 化しているかを実際の画面で見たうえで、どこの問屋から仕入れているか、日本でどれくらい使われているか、サイト運営者が何をすればいいかを、公式の説明(2026年12月4日に確認)と当サイトの実測で説明します。ChatGPT 検索と Perplexity は、それぞれ「[ChatGPT検索に表示・引用されるには?](/aio/chatgpt-search/)」「[Perplexityとは?](/aio/perplexity/)」でくわしく書いています。

## Google以外の検索は、どうAI化している? [初級]

{{figure:bing-ai-search-analogy|図1 検索のしくみを「問屋とお店」にたとえた対応表}}

主な検索エンジンの AI の機能を、日本から使ったときの様子でまとめます(2026年12月4日に当サイトで確認)。

| 検索エンジン | 検索結果の上の AI の答え | 会話で調べる画面 | 日本語で出るか |
|---|---|---|---|
| **Bing**(Microsoft) | AI Overview(出典つき) | AIモード(Copilot Search) | 出る |
| **Yahoo!検索**(LINEヤフー) | AI の答え(出典リンクつき) | AIモード・Agent i | 出る |
| **DuckDuckGo** | Search Assist(出典を1〜2件) | Duck.ai | 地域を日本にすると出なかった |
| **Brave Search** | AI の答え(出典リンクつき) | Ask Brave | 出る |

### Bing:検索結果の上に「AI Overview」、タブに「AIモード」

Bing(bing.com)で「robots.txtとは」と調べると、ふつうの検索結果より上に **AI Overview** という AI のまとめが出ました。文のあとに出典のサイト名の小さな札が付き、下には出典のページがカードで並びます。

{{screen:bing-ai-overview|画面1 Bing で「robots.txtとは」と調べた画面。①上のタブに「AIモード」、②検索結果の上に AI のまとめ「AI Overview」、③文のあとに出典の札、④下に出典のページ(2026年12月4日撮影)}}

上のタブの **「AIモード」** を押すと、会話の形で調べられる画面に切りかわります。このタブのリンク先は `bing.com/copilotsearch` で、Microsoft が2025年4月4日に発表した **Copilot Search**(Bing の中の AI 検索)の日本語版です([Bing Search Blog「Introducing Copilot Search in Bing」](https://blogs.bing.com/search/2025/4/Introducing-Copilot-Search-in-Bing/))。

{{screen:bing-ai-mode|画面2 Bing の「AIモード」で同じ質問をした画面。①AIモードのタブ、②AI の答え。この質問では、答えの中に出典のリンクは出ませんでした(2026年12月4日撮影)}}

Bing は2026年11月11日に、**AI の答えを出さない方法** も発表しました。検索語のうしろに `-ai` を付けるか、Chrome・Edge 用の拡張機能「Microsoft Bing AI Search Choice」(試験公開)で切りかえます([Bing Search Blog](https://blogs.bing.com/search/2026/11/your-choice-turn-ai-answers-on-or-off-in-bing/))。つまり、何もしなければ AI の答えが出るのがふつう、ということです。

### Yahoo!検索:AI の答えのあとに「出典リンク」

Yahoo!検索でも、質問のような検索語では、検索結果のいちばん上に AI の答えが出ます。答えの中に出典のリンクが入り、その下に「AIに聞いてみよう」と続きの質問の候補が出ます。上のタブには「AIモード」、検索窓の右には LINEヤフーの AI のブランド「Agent i」のボタンがあります。

{{screen:yahoo-ai-answer|画面3 Yahoo!検索で「robots.txtとは」と調べた画面。①AIモードのタブ、②Agent i のボタン、③検索結果の上に AI の答えと出典リンク(2026年12月4日撮影)}}

LINEヤフーの発表では、生成 AI の答えはスマホで2024年10月から、パソコンで2025年8月5日から出ています([LINEヤフー、2025年8月5日](https://www.lycorp.co.jp/ja/news/release/018095/))。2026年4月20日には、Yahoo! JAPAN の AI アシスタントと LINE の AI をまとめた「Agent i」を始めたと報じられています([ビジネス+IT、2026年4月21日](https://www.sbbit.jp/article/cont1/184889))。

### DuckDuckGo:「Search Assist」は設定で止められる

プライバシー(個人の情報を集めないこと)を売りにする DuckDuckGo は、AI の答えを **Search Assist** と呼びます。答えには出典が1〜2件付き、表示は「時々表示する」がはじめの設定で、「オンデマンド(頼んだときだけ)」「もう表示しない」も選べます([DuckDuckGo ヘルプ](https://duckduckgo.com/duckduckgo-help-pages/results/ai-assisted-answers))。

{{screen:ddg-search-assist|画面4 DuckDuckGo で地域を「アメリカ合衆国」にして「what is robots.txt」と調べた画面。①AI の答え「Search Assist」、②出典、③表示の頻度の切りかえ(2026年12月4日撮影)}}

同じ日に地域を「日本」にして「robots.txtとは」と調べると、Search Assist は出ず、ふつうの検索結果だけでした。日本語の検索ではまだ出ないことがある、と考えておきましょう。

### Brave Search:自前の索引から AI の答え

ブラウザの Brave(ブレイブ)を作っている会社の検索エンジン **Brave Search** も、検索結果の上に AI の答えを出します。答えの文のあとに鎖の形のアイコンがあり、出典のページにつながります。2025年9月には、検索と AI との会話をまとめた **Ask Brave** を始めました([Brave、2025年9月29日](https://brave.com/blog/ask-brave/))。

{{screen:brave-answer|画面5 Brave Search で「robots.txtとは」と調べた画面。①検索結果の上の AI の答え、②出典へのリンクのアイコン(2026年12月4日撮影)}}

## どの検索が、どこの「問屋」から仕入れている? [初級]

{{figure:bing-ai-search-supply|図2 検索サービスがどこの索引(問屋)を使っているか}}

検索エンジンの中には、自分でページを集めて整理した **索引(インデックス)** を持つ会社と、ほかの会社の索引を借りている会社があります。たとえで言えば、問屋と、そこから仕入れるお店です。

- **Google の索引を使う**:Yahoo!検索。Google は2010年7月27日に、Yahoo! JAPAN へ検索の技術を提供すると発表しました([Google Japan Blog](https://blog.google/intl/ja-jp/company-news/inside-google/2010_07_yahoo-JAPAN/))
- **Bing の索引を使う**:Copilot(Microsoft 自身)、DuckDuckGo(「ふつうのリンクと画像は大部分を Bing から」、[DuckDuckGo ヘルプ](https://duckduckgo.com/duckduckgo-help-pages/results/sources))、ChatGPT 検索(OpenAI は検索語を「Bing などの外部の検索サービス」に送ることがあると説明、[OpenAI ヘルプ](https://help.openai.com/en/articles/9237897-chatgpt-search))
- **自前の索引**:Brave Search(「350億ページ以上」の自前の索引、[Brave](https://brave.com/blog/ask-brave/))

### 当サイトで比べてみた:Yahoo! は Google とほぼ同じ、Bing はちがう

同じ検索語で、3つの検索エンジンの結果がどれくらい同じかを数えました(2026年12月4日、検索語「AIO対策 費用」、広告をのぞいたふつうの検索結果)。

| くらべた組み合わせ | 同じページの数 | 1位 |
|---|---|---|
| Google の上位9件 と Yahoo! の上位9件 | **9件中6件が同じ** | 同じページ |
| Google の上位9件 と Bing の上位6件 | 6件中2件だけ同じ | ちがうページ |

Yahoo!検索は Google とほぼ同じ顔ぶれで、Bing は半分以上がちがいました。**Google で上位に出るように整えれば Yahoo! にも出るが、Bing は別に見てもらう必要がある** ということです。

## 日本で、Google以外はどれくらい使われている? [中級]

{{screen:statcounter-japan|画面6 Statcounter の日本の検索エンジンのシェア。①2026年11月の全端末の値(Google 61.04%・Bing 30.89%・Yahoo! 6.39%)(2026年12月4日撮影)}}

アクセス解析サービスの Statcounter によると、2026年11月の日本の検索エンジンのシェアは次のとおりです([Statcounter](https://gs.statcounter.com/search-engine-market-share/all/japan)、2026年12月4日に確認)。

| 端末 | Google | Bing | Yahoo! | DuckDuckGo |
|---|---|---|---|---|
| すべて | 61.04% | 30.89% | 6.39% | 0.66% |
| パソコン | 42.12% | **51.99%** | 4.58% | 0.67% |
| スマホ | 88.34% | 0.76% | 8.71% | 0.63% |

パソコンでは Bing が半分をこえています。グラフを見ると、Bing は1年前(2025年11月)には15%に届かないくらいで、2026年に入って急に増えました。ただし Statcounter は、計測のタグを入れたサイトへの訪問を数えたもので、どんなサイトが多く入っているかで数字が変わります。そのまま「日本人の3割が Bing を使っている」とは読めません。

そこで、当サイト運営の6サイトに検索から来た訪問を GA4(Google のアクセス解析)で数えました。

{{figure:bing-ai-search-traffic|図3 当サイト運営の6サイトに検索から来た訪問の内訳(2026年9月5日〜12月3日)}}

| 端末 | Google | Yahoo! | Bing | そのほか(楽天・Ecosia・DuckDuckGo など) |
|---|---|---|---|---|
| すべて(3,873回) | 2,413回(62%) | 1,228回(32%) | 215回(6%) | 17回 |
| パソコン(849回) | 441回 | 210回 | **195回(23%)** | 3回 |
| スマホ(2,963回) | 1,932回 | 997回 | 20回(1%未満) | 14回 |

当サイトの数字では、Bing は全体の6%ですが、**パソコンでは4〜5人に1人が Bing から** 来ていました。パソコンで仕事中に調べる人(会社の担当者など)を相手にするサイトほど、Bing を無視できません。また **Yahoo! が3割** あるので、日本では「Google の索引」に載ることの重みが Statcounter の数字より大きい、とも言えます。

ChatGPT など AI からの訪問のシェアは「[AI検索のシェアは?](/aio/ai-search-share/)」にまとめています。

## サイト運営者は、何をすればいい? [中級]

{{figure:bing-ai-search-steps|図4 Google以外の検索とAIに見つけてもらう手順}}

Google の対策(Search Console への登録など)ができている前提で、**追加でやることは5つ** です。どれも無料で、1時間ほどで終わります。

### 1. Bing Webmaster Tools に登録する

**Bing Webmaster Tools** は、Microsoft が無料で出している「Bing 版の Search Console」です。Bing でどんな検索語で何回出たか、ページが登録されているか、Copilot などの AI の答えで何回引用されたかがわかります。

{{screen:bwt-home|画面7 Bing Webmaster Tools の入口(bing.com/webmasters)。①右上の「Sign in」でログイン、②「Get started」から始める(2026年12月4日撮影)}}

1. `https://www.bing.com/webmasters` を開き、右上の **Sign in** を押して、Microsoft アカウントなどでログインします
2. サイトの追加の画面で、**「Import from Google Search Console(Search Console から取り込む)」** を選びます
3. Google のアカウントでアクセスを許可すると、Search Console で確認ずみのサイトとサイトマップの一覧が出るので、サイトを選んで **Import** を押します

Microsoft のヘルプによると、この方法なら **サイトの持ち主の確認が自動で終わり、サイトマップも取り込まれます**。そのあとも、Search Console に新しいサイトマップを足すと自動で取り込まれます。データが見られるようになるまでは、ふつう48時間かかります([Bing Webmaster Tools ヘルプ「Add and Verify site」](https://www.bing.com/webmasters/help/add-and-verify-site-12184f8b)、2026年12月4日に確認)。

Search Console を使っていない場合は、URL を入れて手で追加し、**XML ファイルをサイトの一番上に置く・`<meta>` タグを入れる・DNS に CNAME を足す** のどれかで持ち主の確認をします。

### 2. サイトマップを送る

Search Console から取り込んだ場合は、サイトマップもいっしょに入っています。手で追加した場合は、左のメニューの **Sitemaps** からサイトマップの URL(例:`https://example.com/sitemap.xml`)を送ります。サイトマップの作り方は「[XMLサイトマップとは?](/seo/xml-sitemap/)」をご覧ください。

### 3. IndexNow で更新を知らせる

**IndexNow(インデックスナウ)** は、ページを足したり直したりしたときに、「このページが変わりました」と検索エンジンにすぐ知らせるしくみです。たとえで言えば、問屋への「入荷しました」の連絡です。

- 参加しているのは Bing・Naver・Seznam.cz・Yandex・Yep など。**1か所に送れば、参加しているすべての検索エンジンに共有されます**([IndexNow FAQ](https://www.indexnow.org/faq)、2026年12月4日に確認)
- **Google は参加していません**(Google には Search Console とサイトマップで知らせます)
- 使うには、自分で決めた鍵(8〜128文字の英数字)を書いた `鍵.txt` をサイトの一番上に置き、変わった URL を送ります
- WordPress なら、IndexNow に対応したプラグインを入れると、記事を公開したときに自動で送られます

**当サイトでやっていること**:記事を公開する(main に入れる)たびに、変わったページを GitHub Actions(自動で動くしくみ)で IndexNow に送っています。2026年11月9日から12月4日までの70回はすべて成功し、最新の回は「200(受け付けた)」で29ページを送りました。

### 4. ボットを止めていないか確かめる

ブラウザで `https://自分のサイト/robots.txt` を開き、次のボットに `Disallow: /` が書かれていないか確かめます。

| ボットの名前 | だれの | 止めるとどうなる |
|---|---|---|
| `bingbot` | Bing | Bing・Copilot・DuckDuckGo・ChatGPT 検索などに出にくくなる |
| `OAI-SearchBot` | OpenAI | ChatGPT 検索の答えに出なくなる |
| `DuckAssistBot` | DuckDuckGo | DuckDuckGo の AI の答えに使われなくなる(ふつうの検索の順位には関係しない) |
| `PerplexityBot` | Perplexity | Perplexity の答えに出にくくなる |

robots.txt の書き方は「[AIクローラーのrobots.txt設定](/aio/ai-crawler-robots-txt/)」にまとめています。サーバーやセキュリティの設定(ファイアウォール)でボットを止めていることもあるので、サーバー会社の管理画面も見ておきましょう。

### 5. 月1回、数える

- **Bing Webmaster Tools の AI Performance**:Copilot や Bing の AI の答えで、自分のサイトが出典として出た回数と、AI が調べるときに使った検索語の一部がわかります。見方は「[AIに引用されているか確認する方法](/aio/ai-citation-tracking/)」で説明しています
- **GA4**:「集客」→「トラフィック獲得」で、ディメンションを「セッションの参照元」にすると、`bing`・`yahoo`・`duckduckgo`・`chatgpt.com` などからの訪問の数がわかります

### やることのチェックリスト

- [ ] Bing Webmaster Tools に、Search Console から取り込んでサイトを登録した
- [ ] Bing Webmaster Tools にサイトマップが入っているのを確かめた
- [ ] IndexNow の鍵のファイルを置き、更新のたびに送るようにした(WordPress ならプラグイン)
- [ ] robots.txt で bingbot・OAI-SearchBot・DuckAssistBot・PerplexityBot を止めていない
- [ ] 月1回、AI Performance の引用回数と GA4 の参照元をメモする日を決めた

### やってはいけないこと

- **「Google だけ見ていればいい」と Bing のボットを止める**:Bing の索引は Copilot・DuckDuckGo・ChatGPT 検索にも使われるので、まとめて見えにくくなります
- **検索エンジンごとに別の文章を書く**:Yahoo! は Google と同じ索引で、Bing も同じページを読みます。ページは1つのまま、冒頭で答える・数字と出典を書くといった基本を整えるほうが、すべての AI に効きます(書き方は「[AIに引用される「冒頭で答える」書き方](/aio/answer-first-writing/)」)
- **`noarchive` や `nocache` を「なんとなく」入れる**:Bing ではこれらが AI の答えでの使われ方にかかわってきました。2027年に新しい設定へ切りかわる予定なので、使っている場合は「[AI学習を一括で断るrobots.txt共通ルール](/news/shared-ai-training-opt-out/)」で日程を確かめてください

## エンジンごとの細かい仕様と、確かめ方は? [上級]

### Bing のボットの正式な名前

Bing のふだんのボットは **bingbot** で、ユーザーエージェント(ボットが名乗る名前)には `bingbot/2.0; +http://www.bing.com/bingbot.htm` が入ります。ほかに、広告の確認用の **AdIdxBot**、ページの画像を作る **BingPreview**・**MicrosoftPreview** などがあります。名前はまねできるので、本物かどうかは IP アドレスで確かめるよう案内されています([Bing Webmaster Tools ヘルプ「Which Crawlers Does Bing Use?」](https://www.bing.com/webmasters/help/which-crawlers-does-bing-use-8c184ec0)、2026年12月4日に確認)。

### Bing の「学習」と「グラウンディング」の設定

Microsoft は2026年10月30日に、AI の学習(AI Training)と、Copilot などで答えの根拠に使うこと(AI Grounding)を、別々に断れる設定を発表しました。ページ単位なら `<meta name="Bingbot" content="ai-grounding:disallow">` のように書きます。AIO に取り組むサイトは、ふつうはグラウンディングを止める必要はありません。日程と書き方は「[AI学習を一括で断るrobots.txt共通ルール](/news/shared-ai-training-opt-out/)」の「BingのAI Grounding設定とは?」にまとめています。

### DuckAssistBot は学習に使わない

DuckDuckGo の AI の答え用のボット **DuckAssistBot**(`DuckAssistBot/1.2; (+http://duckduckgo.com/duckassistbot.html)`)は、答えを作るときにその場でページを読みに来ます。DuckDuckGo は、集めたデータを AI の学習には使わないと説明しています。robots.txt で止めると72時間ほどで反映され、ふつうの検索の順位には影響しません。ふつうの検索用には別に **DuckDuckBot** があり、こちらも robots.txt に従います([DuckAssistBot](https://duckduckgo.com/duckduckgo-help-pages/results/duckassistbot)・[DuckDuckBot](https://duckduckgo.com/duckduckgo-help-pages/results/duckduckbot) のヘルプ、2026年12月4日に確認)。

### Brave のボットは名前を名乗らない

Brave Search のボットは、**ほかのブラウザと見分けられる専用の名前を名乗りません**。そのため、Brave だけを robots.txt で名指しして止めることはできません。Brave は「robots.txt は索引に入れない指示には使わない」とし、検索に出したくないページは `noindex` を入れたうえで、[URL の送信ページ](https://search.brave.com/submit-url)から送り直すよう案内しています([Brave Search のボットの説明](https://search.brave.com/help/brave-search-crawler)、2026年12月4日に確認)。逆に、早く載せてほしいページもこのページから送れます。

### Yahoo!検索の AI はどの AI を使っている?

LINEヤフーの発表では、Yahoo!検索の AI アシスタントは **Google Cloud の Vertex AI** を使い([2025年8月5日](https://www.lycorp.co.jp/ja/news/release/018095/))、スマホ版の「おでかけAIアシスタント」の飲食店の提案は **OpenAI の API** を使っています([2026年2月20日](https://www.lycorp.co.jp/ja/news/release/020126/))。当サイトで撮った画面3では、AI の答えの出典リンクに `utm_source=openai` という印が付いていました。これは OpenAI の検索機能を通ったリンクに付く印で、**この答えの出典が OpenAI の仕組みで選ばれた可能性** を示します(LINEヤフーは、答えの出典の選び方を公表していません)。Yahoo! の AI の答えにも出たいなら、Google だけでなく **OAI-SearchBot を止めない** ことも大事、と考えておくのが安全です。

### ChatGPT 検索と Bing の関係

OpenAI のヘルプには「ChatGPT は、Bing などの外部の検索サービスに、だれのものかわからない形にした検索語を送ることがある」と書かれています。一方で、OpenAI は自前のボット **OAI-SearchBot** でもページを集めています。つまり ChatGPT 検索には **Bing の索引と、自前の集め方の両方** が使われうるので、Bing に登録することと、OAI-SearchBot を止めないことの両方が必要です。くわしくは「[ChatGPT検索に表示・引用されるには?](/aio/chatgpt-search/)」の上級の章をご覧ください。

### Statcounter の数字の読み方

Statcounter の日本の数字では、2026年に Bing のパソコンのシェアが急に上がりました。Statcounter は、タグを入れたサイトのページの表示を数える方法なので、Windows のパソコンで最初から入っているブラウザ(Edge)と検索の設定、計測しているサイトの顔ぶれ、自動で動くプログラムの訪問の混ざり方などで数字が動きます。理由は公表されていないので、**自分のサイトの GA4 の数字とくらべて判断する** のがおすすめです。当サイト運営の6サイトでは、パソコンの Bing は23%でした。

## よくある質問

### Yahoo!検索のための対策は、Googleと別に必要?

ふつうの検索については、別の対策はいりません。Yahoo!検索は Google の検索エンジンを使っていて、当サイトで比べた検索語でも上位9件のうち6件が同じでした。Search Console で Google にページを登録できていれば、Yahoo! にも出る土台ができています。

### Bing Webmaster Toolsは登録しないとだめ?

登録しなくても Bing にページが載ることはあります。ただ、登録すると Bing での表示回数や、Copilot などの AI の答えで引用された回数が見られ、サイトマップも確実に届きます。Search Console から取り込めば数分で終わるので、登録しておきましょう。

### IndexNowはGoogleにも効く?

効きません。2026年12月時点で、IndexNow の参加先に Google は入っていません。Google には、Search Console でサイトマップを送り、新しいページは URL 検査で登録をリクエストします。

### DuckDuckGoやBraveの対策は何をすればいい?

DuckDuckGo のふつうのリンクは大部分が Bing からなので、Bing の対策がそのまま効きます。AI の答え用の DuckAssistBot を止めていないかも確かめてください。Brave は自前の索引なので、載っていないときは Brave の URL の送信ページから送ります。

### AIの答えを出さないBingの使い方はある?

あります。検索語のうしろに `-ai` を付けると、AI の答えなしの結果が出ます。Chrome・Edge 用の拡張機能「Microsoft Bing AI Search Choice」(試験公開)でも切りかえられます(2026年11月11日、Bing の発表)。
