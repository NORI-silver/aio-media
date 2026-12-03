---
title: UCPとは?GoogleのAIで買い物できる仕組みと日本のお店への影響
description: UCP(Universal Commerce Protocol)は、GoogleのAIモードやGeminiの中で商品を買えるようにする共通ルールです。しくみ、参加条件、日本で使えるか、MCP・ACPとの違いを解説します。
date: 2026-11-30
updated: 2026-11-30
summary: UCP(Universal Commerce Protocol)は、Google の AI モードや Gemini などのAIが、お店のシステムと決まった形でやり取りして、利用者がAIの画面から商品を買えるようにする共通ルールです。2026年1月に Google が発表し、2026年11月時点で対象は米国・カナダ・オーストラリアの一部のお店です。
---
UCP(ユー・シー・ピー、Universal Commerce Protocol)は、**Google の AI モードや Gemini などのAIが、お店のシステムと決まった形でやり取りして、利用者が AI の画面のまま商品を買えるようにする共通ルール** です。2026年1月に Google が発表しました。2026年11月時点で使えるのは、**米国・カナダ・オーストラリアの、一部のお店の商品** です。

お使いにたとえると、AI は「**買い物を頼まれた人**」、UCP は **どのお店のレジでも使える「共通の注文票」** です。お店ごとに注文のしかたがちがうと、お使いの人は毎回とまどいます。注文票の書き方が決まっていれば、はじめてのお店でも「この商品を、この数、この支払い方法で」と同じ紙で頼めます。ただし本物のお使いとちがって、最後に「買う」を決めるのは利用者本人で、商品を売る責任と、お客さんの情報はお店に残ります。

この記事では、UCP のしくみ、お店が参加する条件、日本のお店にいま関係があるか、よく一緒に出てくる MCP・A2A・ACP・AP2 との違いを、Google の公式情報(2026年11月30日に確認)で説明します。

## UCPで、何ができるようになる? [初級]

{{figure:ucp-flow|図1 UCPで買い物が進む流れ}}

今は、商品を探すとショッピング広告や AI による概要が出て、買うのはお店のサイトに移ってからです。UCP は、この先の「AI の中で買う」ところまでを決めるルールです。

{{screen:g-shopping|画面1 「ワイヤレスイヤホン」で検索した画面。①ショッピング広告が、②AI による概要より上に出ている(2026年12月3日撮影)}}

これまで、AI に「軽くて防水のスニーカーを探して」と聞くと、AI はおすすめを答え、買うときはお店のサイトに移動する必要がありました。UCP に対応したお店なら、**AI の画面の中で、カートに入れて支払いまで進められます**。

Google の説明では、UCP でやり取りするのは次のようなことです([Under the Hood: Universal Commerce Protocol](https://developers.googleblog.com/under-the-hood-universal-commerce-protocol-ucp/)、2026年1月11日)。

- **商品をさがす**:AI がお店の商品の情報を読む
- **カートに入れる**:2026年3月から、複数の商品を一度に入れられるようになった
- **支払う**:支払い情報は安全な形(トークン)にして渡す
- **注文を管理する**:注文の状態を確かめる

利用者がこれを使える場所は、Google 検索の **AI モード** と **Gemini** です(Gemini のアプリは「近日」とされています)。AIモードそのものについては「[AIモードとは?](/aio/google-ai-mode/)」で説明しています。

## だれが作った?日本で使える? [初級]

UCP は Google が作り、**Shopify・Etsy・Wayfair・Target・Walmart** が一緒に開発しました。ほかにも Adyen・American Express・Mastercard・Stripe・Visa など20社以上が賛同しています(同上)。だれでも中身を見られる、ひらかれたルールです。

**日本のお店は、2026年11月時点では対象になっていません**。Google の Merchant Center のヘルプでは、対象は米国・カナダ・オーストラリアの商品で、しかも「一部のお店(select merchants)」から順に始める早期アクセスとされています([About the Universal Commerce Protocol (UCP) and UCP-powered checkout feature on Google](https://support.google.com/merchants/answer/16837055)、2026年11月30日確認)。当サイトで、Google の UCP の公式ページ5つ(開発者向けの説明・発表ブログ・更新の発表・始め方・Merchant Center ヘルプ)を2026年11月30日に読み比べましたが、日本で使えるという記載はどこにもありませんでした。

日本のお店が今すぐ何かを変える必要はありません。ただ、AI の中で買い物が完結する流れは広がっているので、**商品の情報を正確に、AI が読める形で出しておく** ことは、今からできる準備です。

### 海外のお店は、どう動いている?

アメリカでは、お店が1つずつ対応するのではなく、ネットショップのサービスがまとめて対応する形が進んでいます。UCP を一緒に作った Shopify は、2026年10月に、自社の商品の一覧とレジのしくみをいろいろな AI から使えるようにしたと発表し、11月には、直近の四半期に AI から Shopify のお店への注文が前年の3.3倍になったと発表しました([Shopify、2026年11月13日](https://www.shopify.com/news/a-stronger-network)。Shopify 自身の集計)。2026年3月には、Salesforce や Stripe も自社のしくみで UCP に対応する予定だと Google が発表しています。ChatGPT 側の事例(Walmart・Etsy)とあわせて「[アメリカのAI検索・AIショッピング事例](/aio/us-ai-search-cases/)」にまとめています。

## お店が参加するには、何が必要? [中級]

対象の国のお店が参加するには、Google の説明では次の準備が必要です([Getting started with Universal Commerce Protocol on Google](https://developers.google.com/merchant/ucp)、2026年11月30日確認)。

1. **Google Merchant Center のアカウント** があり、商品データを登録している
2. 参加の条件を読み、**関心フォーム(interest form)を出す**
3. UCP の **技術的なつなぎこみ** をする(お店のシステムに、決まった形の窓口を作る)
4. **Google Pay & Wallet Console のアカウント** を作る

商品データでは、`native_commerce` の属性で「この商品は AI の中で買える」と指定した商品だけに「購入」のボタンが出ます。支払いは、2026年11月時点では Google Wallet に登録されたカードだけです。

お店のシステムが UCP に対応すると、`/.well-known/ucp` という場所に「**このお店でできること**」を書いた一覧(JSON というデータの形)を置きます。AI はこれを読んで、そのお店で何ができるかを知ります。サイトの入口に robots.txt を置くのと似た考え方です([AIクローラーのrobots.txt設定](/aio/ai-crawler-robots-txt/))。

### 宿泊・飲食にも広がる

Google は、UCP を買い物以外にも広げると発表しています。宿泊(ホテルの予約)は AI モードで受付を始めていて、飲食(料理の注文)は「近日」とされています(Getting started with UCP on Google、2026年11月30日確認)。

### 日本のお店が今やること

UCP は、2026年11月時点で日本のお店は対象ではありません。それでも、今のうちにやっておくと、対象が広がったときにすぐ動けることがあります。

- [ ] **Google Merchant Center に商品を登録しておく**:UCP の前提です。登録しておけば、今でも Google の無料の商品一覧(ショッピングタブなど)に出られます
- [ ] **商品データを正しく、くわしくする**:商品名・値段・在庫・送料・返品の条件をそろえます。AI が商品をくらべるときの材料になります
- [ ] **使っているネットショップのサービスに、対応の予定を聞く**:自分でシステムを作らなくても、サービス側が対応することがあります
- [ ] **Google の UCP のページを、3か月に1回見る**:対象の国が広がったときに気づけます

### やってはいけないこと

- **日本で使えないうちから、自前で UCP のつなぎこみを作る**:仕様や条件が変わる途中で、むだになるおそれがあります
- **「AI の中で売れる」とうたう業者に、まだ使えない機能の費用を払う**:対象の国かどうかを、Google の公式ページで確かめてからにします

## MCP・ACP・AP2とは、何がちがう? [中級]

UCP と一緒に、よく似た略語が出てきます。全体の比較は「[MCP・A2A・UCP・ACP・AP2の違い](/aio/ai-agent-protocols/)」にまとめていますが、ひとことで言うと次のとおりです。

| 略語 | ひとことで | 作ったところ |
|---|---|---|
| [MCP](/glossary/mcp/) | AI と、道具・データをつなぐ共通の差し込み口 | Anthropic(2024年11月) |
| UCP | AI と、お店のレジをつなぐ共通の注文票(Google の AI 向け) | Google ほか(2026年1月) |
| ACP | AI と、お店のレジをつなぐ共通の注文票(ChatGPT 向け) | OpenAI と Stripe(2025年9月) |
| AP2 | 「本人がこの買い物を OK した」ことを証明する委任状 | Google(2025年9月) |

UCP は、MCP・A2A・AP2 と組み合わせて使えるように作られています。たとえば、UCP のやり取りは、ふつうのAPI(システムどうしの窓口)のほか、MCP の形でも行えます(Under the Hood: UCP)。

## UCPの仕様を、もう少しくわしく [上級]

- **見つけ方**:お店は `/.well-known/ucp` に JSON の一覧(マニフェスト)を置き、対応している機能(商品・カート・支払い・注文など)を書く。AI はそれを読んで、使える機能を判断する
- **つなぎ方**:REST API、MCP、A2A のどれでもやり取りできる。ほかのルールには変換の部品(アダプタ)を用意するとしている
- **支払い**:支払いの「手段」(カードなど)と、支払いを「処理するところ」を分けて扱い、カード番号そのものではなくトークンを渡す
- **売り手の責任**:お店が Merchant of Record(売り手として責任を持つ立場)のままで、お客さんのデータもお店が持つ
- **2026年3月19日の追加**:複数商品のカート(Cart)、商品の最新情報を取る Catalog、会員の特典をつなぐ Identity Linking([AI shopping gets simpler with Universal Commerce Protocol updates](https://blog.google/products-and-platforms/products/shopping/ucp-updates/))。同じ発表で、Salesforce・Stripe などがそれぞれのしくみで UCP に対応する予定とされた
- **今後の予定**:配送の追跡や返品など、買ったあとの手続き(Getting started with UCP on Google のロードマップ)

### AIOとの関係

UCP は、AI の答えの中で「どの商品をすすめるか」を決めるルールではありません。決めるのは、これまでどおり AI が読んだ商品の情報とページの中身です。Google は、AI モードに出るために特別な対策は必要ないとしています([AI features and your website](https://developers.google.com/search/docs/appearance/ai-features))。UCP は、**すすめられたあとに、AI の中で買いやすくする** ためのしくみだと考えると、AIO 対策との関係を整理しやすくなります。

## よくある質問

### UCPとは何の略?

Universal Commerce Protocol(ユニバーサル・コマース・プロトコル)の略です。AI とお店のシステムが、商品・カート・支払い・注文の情報を決まった形でやり取りするための、ひらかれたルールです。

### 日本のお店はUCPに対応する必要がある?

2026年11月時点では、日本は対象の国に入っていないので、今すぐの対応は必要ありません。Merchant Center に商品データを正しく登録し、商品の情報をページに文字で正確に書いておくことが、将来の準備になります。

### UCPとACPの違いは?

どちらも「AI の中で買い物をする」ための共通ルールです。UCP は Google が中心になって作り、Google の AI モードや Gemini で使われます。ACP(Agentic Commerce Protocol)は OpenAI と Stripe が作り、ChatGPT の中で買う「Instant Checkout」で使われています。

### UCPとMCPの違いは?

MCP は、AI を道具やデータにつなぐための、いちばん土台になるつなぎ方です。UCP は、その上で「買い物」に話をしぼった決まりです。UCP のやり取りは MCP の形でも行えるので、競争する関係ではなく、組み合わせて使う関係です。
