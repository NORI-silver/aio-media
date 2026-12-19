---
title: Perplexityとは?AI検索で引用されるための対策と設定
seo_title: Perplexity AIとは?引用される対策とPerplexityBotの設定
description: Perplexity(パープレキシティ)は出典つきで答えるアメリカ発のAI検索です。しくみ、2つのボット(PerplexityBot・Perplexity-User)の設定、引用されるための書き方、訪問の数え方を公式情報で解説します。
date: 2026-12-03
updated: 2026-12-19
summary: Perplexity(パープレキシティ)は、質問にウェブの情報をまとめて答え、答えの中に番号つきの出典を必ず付けるアメリカ発のAI検索です。引用されるには、検索用のボット「PerplexityBot」を robots.txt やファイアウォールで止めないことと、質問への答え・数字・日付・出典をページにはっきり書くことが基本です。
---
**Perplexity(パープレキシティ、Perplexity AI とも呼ばれます)** は、質問すると、ウェブのページを調べてまとめた答えを返し、**答えの文ごとに番号つきの出典(どのページに書いてあったか)を付ける** AI検索です。2022年にアメリカ・サンフランシスコで生まれ、日本からも使えます。

自分のサイトが Perplexity の答えに引用されるために大事なのは、**① 検索用のボット「PerplexityBot」を止めないこと**、**② 質問への答え・数字・日付・出典をページにはっきり書くこと** の2つです。

学校の調べ学習にたとえると、Perplexity は **答えの1文ごとに「① ○○新聞より」「② △△のサイトより」と番号をつけて、参考資料の一覧までつけてくれるクラスメイト** です。このクラスメイトは、ふだんから記事を集めてファイルにしておく(PerplexityBot)うえに、質問されるとその場でサイトを開いて確かめにも行きます(Perplexity-User)。ただし本物の調べ学習とちがって、Perplexity は答えを短くまとめて先に渡すので、参考資料の一覧に名前がのっていても、利用者がそのページまで読みに来てくれるとはかぎりません。

この記事では、Perplexity のしくみ、アメリカでの新しい動き、ボットの設定、引用されるための書き方を、Perplexity の公式ドキュメント(2026年12月3日に確認)をもとに説明します。

## Perplexityとは?ほかのAIと何がちがう? [初級]

{{figure:perplexity-report|図1 Perplexityを、出典の番号つきでまとめてくれるクラスメイトにたとえると}}

Perplexity のいちばんの特ちょうは、**出典を必ず見せる** ことです。ChatGPT や Gemini も出典を出すことがありますが、Perplexity は最初から「調べて、出典をつけて答える」ことを中心に作られています。

| くらべること | Perplexity | ChatGPT | Google の AIモード |
|---|---|---|---|
| 作った会社 | Perplexity(米国) | OpenAI(米国) | Google(米国) |
| 出典の出し方 | 答えの文ごとに番号 | 検索したときに出す | 答えの横・下にリンク |
| ページを集めるボット | PerplexityBot | OAI-SearchBot | Googlebot |
| 日本で使える? | 使える | 使える | 使える(日本語) |

使い方はかんたんです。[perplexity.ai](https://www.perplexity.ai/) を開いて質問を入れるだけで、アカウントがなくても試せます。スマホのアプリもあります。

![Perplexityのトップ画面。左上にperplexityのロゴ、中央に「何を知りたいですか?」と表示されている](/assets/img/screens/perplexity-home.png)

(Perplexity のトップ画面、スマホの幅。ログインせずに2026年12月3日に撮影。画面の一部を切り取っています)

### どれくらい使われている?

ウェブ解析サービスの Statcounter の調べでは、**AI のチャットからサイトへ紹介された訪問のうち、Perplexity は7.07%**(2026年3月、世界)で、ChatGPT(78.16%)、Gemini(8.65%)に次ぐ3位でした。1年前(2025年4月)の12.07%からは下がっています([Statcounter、2026年4月2日](https://gs.statcounter.com/press/google-gemini-overtakes-perplexity-to-become-second-largest-source-of-ai-chatbot-referrals-to-websites))。AI検索全体のシェアは[AI検索のシェアは?](/aio/ai-search-share/)にまとめています。

## アメリカではどんな新しい動きがある? [初級]

Perplexity はアメリカで新しいサービスを次々に出しています。主なものを公式ブログと報道から並べます(日付は発表・公開の日)。

- **Comet(コメット)**:AI が組み込まれたブラウザ。ページの要約や、買い物などの作業を代わりにします。2025年7月にパソコン向けに出て、2025年10月に無料でだれでも使えるようになり、2026年3月に iPhone 版も出ました([Wikipedia「Comet (browser)」の出典より](https://en.wikipedia.org/wiki/Comet_(browser)))
- **Computer**:調べものや作業をまとめて任せられる機能(2026年2月)。2026年11月には、チームで使う機能や、有料プラン Pro で毎週一定量使える枠が加わりました([Perplexity 公式ブログ](https://www.perplexity.ai/hub/blog))
- **広告をやめて有料プラン中心に**:2026年2月に、広告で稼ぐ方針をやめ、有料プランを中心にすると報じられました([Wikipedia「Perplexity AI」の出典より](https://en.wikipedia.org/wiki/Perplexity_AI))
- **売上**:CEO の Aravind Srinivas さんは2026年11月、年間の売上のペースが10億ドルをこえたと話したと報じられています([Latent Space、2026年11月16日](https://latent.space/p/ainews-perplexity-hits-a-1b-revenue-run-rate-up-4x-in-2026/)。公式の発表資料ではなく、イベントでの発言の報道です)

**日本との関係** では、2025年8月に読売新聞、続いて朝日新聞と日本経済新聞が、記事を無断で使われたとして Perplexity を訴えています([Wikipedia「Perplexity AI」の出典より](https://en.wikipedia.org/wiki/Perplexity_AI))。記事を書く側としては、**出典を付けて引用されること** と、**中身をそのまま使われること** は別の話だ、という点を知っておくとよいでしょう。

## Perplexityはどうやってページを見つける? [初級]

Perplexity が使うボット(ページを読みに来るプログラム)は、公式に2つ発表されています([Perplexity Crawlers、公式ドキュメント](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md))。

| ボットの名前 | 何をする? | robots.txt は守る? |
|---|---|---|
| **PerplexityBot** | Perplexity の検索結果にサイトを出し、リンクするためにページを集める。AI の学習用ではない | 守る |
| **Perplexity-User** | 利用者の質問を受けて、その場でページを見に行く。答えにリンクを入れることがある | 利用者の操作なので、ふつうは robots.txt を当てはめない |

公式ドキュメントには「**検索結果にサイトを出したいなら、robots.txt で PerplexityBot を許可し、公開している IP アドレスからのアクセスを通してください**」と書かれています。robots.txt などの設定を変えたあと、反映されるまで **最大24時間** かかります。

なお、2024〜2025年には、Perplexity がブロックをすり抜けてページを読んでいるという指摘が、Wired や Cloudflare から出ました。Perplexity は否定し、外部の協力会社にも robots.txt を守らせるようにしたと説明しています([Perplexity のよくある質問](https://hub-prod.perplexity.ai/hub/technical-faq/how-does-perplexity-follow-robots-txt))。

## Perplexityに引用されるには、何をすればいい? [中級]

{{figure:perplexity-steps|図2 Perplexityに引用されるための手順}}

### 1. PerplexityBot を止めていないか確かめる

自分のサイトの `https://自分のドメイン/robots.txt` をブラウザで開き、次のような行がないか見ます。

```
User-agent: PerplexityBot
Disallow: /
```

この2行があると、Perplexity の検索にのりません。止めていなければ、何も書かなくてかまいません。くわしい読み方は[AIクローラーとrobots.txt](/aio/ai-crawler-robots-txt/)にまとめています。

### 2. ファイアウォールやボット対策で止めていないか

robots.txt で許可していても、**Cloudflare などのボット対策の設定で、AI のボットをまとめて止めている** ことがあります。Cloudflare などを使っているなら、管理画面のボット対策の設定で、AI のボットをまとめてブロックする設定がオンになっていないか確かめます。Perplexity は、ボットの名前だけでなく **公式の IP アドレスの一覧**(PerplexityBot は `https://www.perplexity.com/perplexitybot.json`)と組み合わせて通す設定をすすめています。

### 3. 質問への答えを最初に書く

Perplexity は、答えの文ごとに出典を付けます。つまり、**「この1文の根拠はこのページ」と言える短い文** があるページほど使いやすいのです。

- 見出しを質問の形にして、その下の1〜2文で答えを言い切る([冒頭で答える書き方](/aio/answer-first-writing/))
- 1つの段落に、1つのことだけを書く
- 表で比べられるものは表にする

### 4. 数字・日付・出典を書く

「2026年11月時点で、料金は月3,000円から(公式サイト)」のように、**数字には、いつ・どこで調べたかを添えます**。出典を重んじる AI ほど、根拠がはっきりしたページを選びます。自分で試した結果や自社の数字(一次情報)は、ほかのページにはないので特に強みになります([一次情報とは?](/seo/first-party-information/))。

### 5. Perplexity からの訪問を数える

GA4 の「集客」→「トラフィック獲得」で、参照元が `perplexity.ai` や `perplexity` の訪問を見ます。AI からの訪問をまとめて数える方法は[AIに引用されているか確かめる方法](/aio/ai-citation-tracking/)にあります。

## このサイトではどうだった? [中級]

AIO対策ナビの運営者が持つ6つのサイト(日本語)の GA4 を、2026年9月4日〜12月2日の90日分で見たところ、**Perplexity から来た訪問は3回** でした。同じ期間に ChatGPT からは469回、Gemini からは8回です。

世界では AI からの紹介の約7%が Perplexity ですが、**日本語のサイトでは、ChatGPT にくらべてかなり少ない** という結果でした。日本の中小企業のサイトなら、Perplexity だけのために特別なことをするより、**PerplexityBot を止めていないかだけ確かめ、ほかは ChatGPT や Google と共通の対策** をするのが効率的です。英語で海外のお客さんに向けて書いているサイトなら、Perplexity の比重はもっと高くなります。

自分のページが引用されるかは、Perplexity で自社に関係する質問をして、出典の番号に自分のサイトが出るかを見ればわかります。毎月同じ質問で記録すると、変化がわかります。

## ボットの細かい仕様と、確かめ方は? [上級]

### ボットの正式な名前(ユーザーエージェント)

公式ドキュメントにのっている文字列は次のとおりです(2026年12月3日に確認)。

```
PerplexityBot:
Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)

Perplexity-User:
Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Perplexity-User/1.0; +https://perplexity.ai/perplexity-user)
```

IP アドレスの一覧は、PerplexityBot が `https://www.perplexity.com/perplexitybot.json`、Perplexity-User が `https://www.perplexity.com/perplexity-user.json` です。ユーザーエージェントはだれでも名乗れるので、サーバーのログで本物か確かめるときは、**IP アドレスが一覧に入っているか** までくらべます。

### 学習には使わない、と明言している

公式ドキュメントでは、PerplexityBot も Perplexity-User も「AI の基礎モデルの学習のための収集には使わない」と書かれています。学習を止めたい場合の GPTBot や Google-Extended とは役割がちがうので、**PerplexityBot を止めると、学習ではなく検索への表示が止まる** ことに注意してください。

### 止められたニュースサイトの扱い

よくある質問では、「PerplexityBot を robots.txt で止めたニュースサイトの本文は読まない。ただし、ドメイン・見出し・事実の短い要約だけは検索の索引に入ることがある」と書かれています。完全に出したくない場合は、robots.txt だけでなく、ファイアウォールでの遮断もあわせて考えます。

### 利用者が URL を貼ったとき

以前は、利用者が URL を貼ると、robots.txt に関係なくそのページを読みに行く機能がありました。よくある質問によると、この機能は一時的に止められ、**索引にないページは、利用者が URL を貼っても読まない** 形に変わっています(いつ変わったかの日付は書かれていません)。

## よくある質問

### Perplexityは日本でも使える?

使えます。perplexity.ai をブラウザで開くか、スマホのアプリで、日本語で質問できます。アカウントがなくても試せます。

### PerplexityBotを止めると、どうなる?

Perplexity の検索結果や答えの出典に、自分のサイトが出にくくなります。PerplexityBot は AI の学習には使われないと公式に書かれているので、「学習だけ止めたい」目的で止める必要はありません。

### Perplexityに出すための申請や登録は必要?

ありません。Google の Search Console のような、サイトを登録する仕組みは公開されていません(2026年12月3日時点)。PerplexityBot が読めるようにしておくことが入口です。

### Perplexityから来た人はGA4でどう見える?

参照元(source)に `perplexity.ai` や `perplexity` と表示されます。GA4 の初期の設定では「AI Assistant」などのチャネルに分けられることがありますが、表示のされ方はアプリやブラウザによって変わります。

### ChatGPT対策とPerplexity対策はちがう?

基本は同じです。ボットを止めない、質問に最初に答える、数字に出典を付ける、一次情報を書く。ちがうのはボットの名前(ChatGPT は OAI-SearchBot、くわしくは[ChatGPT検索とは?](/aio/chatgpt-search/))と、使っている人の多さです。
