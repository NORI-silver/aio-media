---
title: MCP・A2A・UCP・ACP・AP2の違い|AIエージェントの共通ルールを図解
description: MCP・A2A・UCP・ACP・AP2は、AIエージェントが道具・ほかのAI・お店・支払いとつながるための共通ルールです。5つの違いを「お使い」のたとえと図でやさしく比べ、マーケ担当がいま知っておくことを公式情報で解説します。
date: 2026-11-30
updated: 2026-11-30
summary: MCPはAIと道具・データ、A2AはAIエージェントどうし、UCPとACPはAIとお店のレジ、AP2は「本人がこの買い物をOKした」証明をつなぐ共通ルールです。どれも、AIが人の代わりに調べたり買ったりする時代に向けて、2024〜2026年に作られました。
---
MCP・A2A・UCP・ACP・AP2 は、どれも **AIエージェント(人の代わりに調べたり、予約したり、買ったりするAI)が、ほかのものとつながるための共通ルール** です。ちがいは「何とつながるか」です。**MCP は道具やデータ、A2A はほかのAIエージェント、UCP と ACP はお店のレジ、AP2 は支払いの承認** とつながります。

お使いにたとえると、AIエージェントは「**買い物や用事を頼まれた人**」です。その人が仕事をするには、①道具を使う(MCP)、②ほかのお使いの人と連絡を取る(A2A)、③お店で注文する(UCP・ACP)、④「本人がこれを買うのを OK した」と証明する(AP2)、が必要です。それぞれに「みんなで決めた共通のやり方」があるから、はじめての道具やお店でもとまどわずに済みます。ただし本物のお使いとちがって、AIエージェントは決めた範囲のことしかできず、大事な場面(支払いなど)では人の確認を入れるように作られています。

略語が増えて「結局どれが自分に関係あるの?」と困っている人に向けて、5つのちがいと、マーケティングやサイト運営の担当者がいま知っておくことを、各社の公式発表(2026年11月30日に確認)で説明します。

## 5つの共通ルールは、何がちがう? [初級]

{{figure:agent-protocols-analogy|図1 5つの共通ルールを「お使い」にたとえると}}

| 略語 | 正式な名前 | 何と何をつなぐ? | お使いでいうと | 作ったところ・発表 |
|---|---|---|---|---|
| [MCP](/glossary/mcp/) | Model Context Protocol | AI と、道具・データ | 道具をつなぐ差し込み口 | Anthropic、2024年11月 |
| A2A | Agent2Agent Protocol | AIエージェントどうし | ほかのお使いの人との連絡 | Google、2025年4月 |
| ACP | Agentic Commerce Protocol | AI と、お店(ChatGPT) | お店の共通の注文票 | OpenAI と Stripe、2025年9月 |
| AP2 | Agent Payments Protocol | AI と、支払いの承認 | 本人の委任状 | Google、2025年9月 |
| [UCP](/glossary/ucp/) | Universal Commerce Protocol | AI と、お店(Google の AI) | お店の共通の注文票 | Google ほか、2026年1月 |

いちばん土台になるのが MCP で、ほかの4つは、その上で「AIどうし」「買い物」「支払い」に話をしぼった決まりです。どれも、だれでも中身を見て使える、ひらかれたルールとして公開されています。

## それぞれ、どんなもの? [初級]

### MCP:AIと道具をつなぐ差し込み口

MCP は、Claude や ChatGPT などの AI を、Search Console・GA4・社内のデータなどの道具につなぐための共通のつなぎ方です。USB-C のように、一度 MCP の形で作れば、対応したいろいろな AI から使えます。Anthropic が2024年11月に発表し、2025年12月に、いろいろな会社が参加する団体 Agentic AI Foundation(Linux Foundation の基金)に預けました([Anthropic、2025年12月9日](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation))。くわしくは「[MCPとは?](/glossary/mcp/)」で説明しています。

### A2A:AIエージェントどうしの連絡の決まり

A2A は、ちがう会社が作った AIエージェントどうしが、おたがいに「何ができるか」を知らせ合い、仕事を頼み合うための決まりです。それぞれのエージェントは「Agent Card」という自己紹介の紙(JSON というデータの形)を出します。Google が2025年4月9日に発表しました([Announcing the Agent2Agent Protocol (A2A)](https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/))。今は MCP と同じ Agentic AI Foundation で育てられています([A2A プロジェクトのブログ、2026年8月27日](https://a2a-protocol.org/latest/blog/2026/08/27/a-new-chapter-for-a2a-joining-the-agentic-ai-foundation/))。

MCP との分担は、**MCP は「AI と道具」、A2A は「AI と AI」** です。

### ACP:ChatGPTの中で買うための注文票

ACP は、ChatGPT の中で、チャットを出ずに商品を買える「Instant Checkout」のために、OpenAI と決済会社の Stripe が一緒に作った決まりです。2025年9月29日の発表では、まず米国の利用者が、米国の Etsy のお店から1つずつ買える形で始まり、Shopify のお店は「近日」とされていました([OpenAI「Buy it in ChatGPT」](https://openai.com/index/buy-it-in-chatgpt/)、[Stripe の発表](https://stripe.com/newsroom/news/stripe-openai-instant-checkout))。OpenAI は、お店は売れたときに手数料を払うが、**手数料は ChatGPT の検索結果の順番には影響しない** と説明しています。

### UCP:GoogleのAIの中で買うための注文票

UCP は、Google の AI モードや Gemini の中で買い物ができるようにする決まりで、Google が Shopify・Etsy・Wayfair・Target・Walmart と一緒に作り、2026年1月に発表しました。2026年11月時点で、対象は米国・カナダ・オーストラリアの一部のお店です。くわしくは「[UCPとは?](/glossary/ucp/)」で説明しています。

日本でも、AI モードの答えの中で予約できる時間まで出るようになっています。UCP は、こうした「AI の中で手続きまで進む」流れを買い物にも広げるためのルールです。

{{screen:g-ai-mode-booking|画面1 AI モードで「今夜19時に渋谷で2人で予約できるイタリアン」と聞いた画面。①お店の情報と②予約できる時間が答えの中に出る(2026年12月3日撮影)}}

### AP2:「本人がOKした」ことを証明する委任状

AP2 は、AIエージェントが人の代わりに支払うときに、**「本人が、この買い物を、この条件で OK した」ことを、あとから確かめられる形で残す** ための決まりです。Google が2025年9月16日に発表し、Adyen・American Express・Mastercard・PayPal・JCB など60を超える会社が参加しました([Google Cloud Blog](https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol))。

この証明を「Mandate(委任状)」と呼びます。「1万円以下なら、この靴を買っていい」のように最初に頼んだ内容と、実際にカートに入った商品と値段を、改ざんできない電子の署名で残します。AP2 は A2A や MCP、UCP と組み合わせて使えるように作られています。

## マーケ担当・サイト運営者は、何をすればいい? [中級]

2026年11月時点で、**日本の中小企業のサイトが、この5つに今すぐ対応しなければならないことはありません**。UCP も ACP も、日本のお店はまだ対象になっていません。

そのうえで、今からできることは次の3つです。

1. **商品やサービスの情報を、ページに文字で正確に書く**:値段・在庫・送料・対応地域など。AIエージェントがすすめるかどうかは、これまでどおり、AI が読める情報で決まります([LLMO対策のチェックリスト](/aio/llmo-checklist/))
2. **AI のボットを止めていないか確かめる**:検索用の AI クローラーを robots.txt で止めていると、AI はページを読めません([AIクローラーのrobots.txt設定](/aio/ai-crawler-robots-txt/))
3. **ネットショップなら、使っているサービスの対応を見ておく**:Shopify のように UCP・ACP の両方の発表に名前がある会社もあります。自分で作るより、使っているショップのしくみが対応するのを待つほうが早いことが多いです

### 海外では、だれがどう使っている?

- **MCP**:Anthropic の発表から4か月後の2025年3月に、競争相手の OpenAI が自社の開発キットで対応し、ChatGPT にも広げると発表しました([TechCrunch、2025年3月26日](https://techcrunch.com/2025/03/26/openai-adopts-rival-anthropics-standard-for-connecting-ai-models-to-data))
- **ACP**:2025年9月にアメリカの Etsy のお店から ChatGPT の中で買えるようになり、10月にはアメリカ最大の小売チェーン Walmart が、ChatGPT の中で買える形にすると発表しました([Walmart、2025年10月14日](https://corporate.walmart.com/news/2025/10/14/walmart-partners-with-openai-to-create-ai-first-shopping-experiences))
- **UCP**:Shopify・Etsy・Wayfair・Target・Walmart が Google と一緒に作り、Best Buy・The Home Depot・Macy's や、Visa・Mastercard などの決済会社が賛同しました
- **AP2**:Mastercard・American Express・PayPal・日本の JCB など60を超える会社が参加を表明しました

アメリカの小売の数字(AI からの訪問が年末商戦で約8倍など)は「[アメリカのAI検索・AIショッピング事例](/aio/us-ai-search-cases/)」にまとめています。

### 当サイトでの使い方(実例)

当サイトは、5つのうち **MCP を毎日の仕事で使っています**。AI(Claude)を MCP で Search Console と GA4 につなぎ、検索語ごとの順位や、AI アシスタントからの訪問の数を読ませています。たとえば「[AIO効果測定レポートの雛形](/aio/aio-report-template/)」の記入例の数字(2026年11月の表示約1,100回・平均約28位など)は、この方法で集めました。一方、当サイトは商品を売っていないので、UCP・ACP・AP2 は使っていません。

## 仕様を読むときのポイントは? [上級]

- **見つけ方の決まり**:A2A はエージェントの自己紹介(Agent Card)、UCP はお店の `/.well-known/ucp` の一覧(マニフェスト)で、相手が何をできるかを知る。どちらも「決まった場所に、決まった形の JSON を置く」考え方で、robots.txt や llms.txt と似ている
- **重なりと組み合わせ**:UCP は REST API・MCP・A2A のどれでもやり取りでき、AP2 とも組み合わせられると説明されている([Under the Hood: UCP](https://developers.googleblog.com/under-the-hood-universal-commerce-protocol-ucp/))。AP2 の公式サイトは、AP2 を A2A と UCP の拡張と位置づけている([ap2-protocol.org](https://ap2-protocol.org/))
- **支払いの情報の扱い**:ACP では Stripe が「Shared Payment Token」というトークンを出し、カード番号そのものはお店にも AI にも渡さない形にしている(Stripe の発表)。UCP も、支払い手段と処理を分けてトークンで渡す
- **売り手の責任**:ACP・UCP とも、注文・支払い・配送の責任と顧客データはお店に残る、と説明している
- **変わりやすさ**:どれも2024〜2026年に生まれた若いルールで、名前や機能の追加が続いている。たとえば AP2 の委任状の呼び名は、Google の発表(Intent Mandate・Cart Mandate)と、今の公式サイトの説明(Checkout Mandate・Payment Mandate)で変わっている。記事や資料を読むときは、日付を必ず確かめる

## よくある質問

### MCPとA2Aの違いは?

MCP は AI と道具・データをつなぐ決まり、A2A は AIエージェントどうしをつなぐ決まりです。たとえば「Search Console のデータを読む」は MCP、「旅行の予約係の AI に、ホテル探しを別の AI へ頼ませる」は A2A です。両方を組み合わせて使うこともあります。

### UCPとACPはどちらに対応すればいい?

2026年11月時点では、日本のお店はどちらも対象になっていません。対象の国で売っているなら、Google の AI で売りたいなら UCP、ChatGPT で売りたいなら ACP です。Shopify など、使っているネットショップのサービスが対応するかを先に確かめるのが近道です。

### AIエージェントの共通ルールに対応すると、AIにすすめられやすくなる?

すすめられるかどうかを決めるルールではありません。どの商品やページをすすめるかは、AI が読める情報の中身で決まります。OpenAI も、ACP の手数料は検索結果の順番に影響しないと説明しています。共通ルールは、すすめられたあとの「買う」「予約する」を AI の中で進めやすくするものです。

### AP2とは何の略?

Agent Payments Protocol(エージェント・ペイメンツ・プロトコル)の略です。AIエージェントが人の代わりに支払うとき、本人が OK した内容を改ざんできない形で残し、お店や決済会社が安心して取引できるようにするための決まりです。
