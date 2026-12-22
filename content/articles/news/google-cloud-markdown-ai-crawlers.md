---
title: AI用のMarkdown版は必要?Google Cloudの消えた記事と公式の答え
seo_title: AI用Markdown版は必要?Google Cloudの消えた記事と公式見解
description: Google Cloudが「AIクローラーにはMarkdown版を渡そう」と書いた記事を12月に削除しました。Google検索の公式の答え、クローキングの線引き、当サイトで測ったページの大きさ、運営者がやることを解説します。
date: 2026-12-21
updated: 2026-12-22
summary: Google Cloud のブログが2026年12月16日に「AIクローラーには軽い Markdown 版を渡そう」とすすめる記事を出し、数日で削除しました。Google 検索は Markdown 版や llms.txt を無視すると公式に書いているので、Google の順位や AI の答えのために別の版を作る必要はありません。作るなら、人に見せるページと同じ中身にすることが条件です。
---
> **ひとことで言うと**:レストランの **メニュー** の話に似ています。店内には写真つきのメニュー(ふつうのページ)があります。厨房機器のメーカー(Google Cloud)が「グルメ雑誌の取材の人(AI クローラー)には、文字だけの読みやすいメニュー(Markdown 版)を別に渡しましょう。うちの機械で自動で作れます」というチラシを出し、数日で引っこめました。いっぽう、いちばん大きなガイドブックの調査員(Google 検索)は、前から「わたしは店内のメニューしか見ません」と言っています。
>
> ただし本物のメニューとちがって、取材の人に渡すメニューの値段や中身が店内とちがうと、「お客さんをだます店」とみなされることがあります(クローキング)。別のメニューを作るなら、中身を店内とそろえることが条件です。

**あなたがやること:** Google 検索のためなら、**今は何もしなくて大丈夫です**。AI 用の Markdown 版や llms.txt を急いで作る必要はありません。そのかわり、次の3つを確かめてください。

1. **ふつうのページを読みやすく**:本文が最初の HTML に入っているか([AIO診断ツール](/aio-checker/)の「本文の量と、HTMLに本文が入っているか」)
2. **ボットに別の版を出していないか**:CDN(ページを速く届ける配信サービス)やプラグインに「AI 向けに Markdown を出す」設定があり、知らないうちにオンになっていないか
3. **出しているなら同じ中身か**:値段・日付・注意書きが、人の見るページと同じか

くわしい手順は「[順位を守る・上げるために、サイト運営者がやることは?](#順位を守る・上げるために-サイト運営者がやることは)」にまとめました。

## 何があった? [初級]

Google のクラウド部門(Google Cloud)のブログに、2026年12月16日、「あなたのサイトは AI クローラーの準備ができていますか?ボットが読めるように中身を最適化する方法」という記事が出ました(海外メディアの報道で確認)。

**AI クローラー** とは、ChatGPT などの AI が答えを作るために、サイトのページを自動で読みに来るプログラムのことです。**Markdown(マークダウン)** は、`#` で見出し、`-` で箇条書きを表す、飾りのない文字だけの書き方です。

記事の中身は、海外メディアの報道によると次のとおりです。

| 記事が言っていたこと | ひとことで |
|---|---|
| 飾りの多い商品ページは HTML で約150KB、Markdown にすると約2KB | AI には軽い版を渡すと読みやすい |
| ページごとの Markdown 版と llms.txt を前もって作っておく | 自動で作る仕組み(Cloud CDN)を紹介 |
| AI クローラーかどうかは、名前(User-Agent)や `Accept: text/markdown` という合図で見分ける | 人と AI で出し分ける |
| Googlebot などの検索のクローラーには、ふつうの HTML を渡し続ける | 検索エンジンには出し分けない |
| Markdown 版で AI に引用されやすくなるという公の証拠は、まだない | 効果は分からない |
| AI の答えでは「出典をクリックして見に行く人がずっと少ない」 | Google の社員が書いた一文として話題に |

最後の一文が「Google がクリックの減少を認めた」と海外で話題になり、記事は削除されました。2026年12月21日に当サイトが元の URL を開くと、「404(ページが見つかりません)」でした。Google は削除の理由を説明していません。

{{screen:gcloud-ai-crawler-post-404|画面1 Google Cloud のブログの元の URL を開いたところ。①12月22日に開いても「404. That's an error.」と出て、記事は消えたまま(2026年12月22日に撮影)}}

## Google検索の公式の答えは? [初級]

ここが一番大事なところです。**Google 検索の担当部門は、前から「AI 用の特別なファイルはいらない」と公式に書いています。**

Google 検索セントラルの「[生成 AI 検索のための最適化ガイド](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)」(2026年12月2日更新、12月21日に確認)には、次の内容があります。

- Google 検索に出るために、**機械が読むためのファイル、AI 用のテキストファイル、Markdown を新しく作る必要はない**
- Google 検索はそれらを **無視する**。作っても、順位や見え方に **よくも悪くもならない**
- AI の答え(AI Overviews・AI モード)に出るには、ページが **インデックス(Google のデータベースに登録)されていること** が条件

つまり、Google の AI の答えの材料は、Googlebot が読んだ **ふつうのページ** です。Google Cloud の記事も、Googlebot にはふつうの HTML を渡すように書いていました。**Markdown 版を作っても、Google の AI の答えには届きません。**

{{figure:markdown-menu-analogy|図1 AI 用の Markdown 版を、レストランのメニューにたとえると}}

ほかの検索エンジンも同じ向きです。海外メディアの報道(2026年2月)によると、Google のジョン・ミューラーさんは「だれも見ないページを、なぜ AI が見たがるのか」と、Bing のファブリス・カネルさんは「どうせ両方読んで、似ているか確かめる」「人が見ない版は、ほったらかしで壊れていることが多い」と答えています。

**いっぽうで、Google Cloud の記事が言うように「人と AI で出し分ける」なら、気をつけることがあります。** Google の[スパムに関するポリシー](https://developers.google.com/search/docs/essentials/spam-policies)(2026年11月23日更新)は、**クローキング**(人と検索エンジンにちがう中身を見せて、順位を操作しようとすること)を禁止しています。Googlebot に出し分けなければ、このポリシーには直接当たりません。それでも、人に見せない版の値段や日付が古いまま残ると、AI がまちがった情報を答える原因になります。

## Markdown版で何が変わる?当サイトで測った [中級]

「HTML は重くて AI が読みにくい」というのは、どのサイトにも当てはまるのでしょうか。当サイト(AIO対策ナビ)の記事で測りました。

当サイトは、Markdown で書いた記事を、プログラムで HTML のページに変えて公開しています。なので、**同じ記事の「Markdown 版」と「HTML 版」の大きさ** を、そのままくらべられます。2026年12月21日に、記事101本を測った結果です。

| | HTML のページ | もとの Markdown | 差 |
|---|---|---|---|
| 大きさ(中央値) | 約45KB | 約18KB | 約2.5倍 |
| 圧縮して送るとき(gzip) | 約12KB | 約6KB | 約2倍 |
| いちばん差が大きい記事 | | | 約3.5倍 |

{{figure:markdown-size-compare|図2 ページの大きさの比較。Google Cloud の例は約75倍の差、当サイトは約2倍}}

Google Cloud の例は「約150KB → 約2KB」で、約75倍の差でした。当サイトは約2倍です。差がこれだけちがうのは、ページの作りがちがうからです。

- **差が大きいサイト**:商品ページのように、メニュー・おすすめ商品・広告・大きなスクリプトが本文より多いページ。JavaScript(ブラウザで動くプログラム)で後から本文を出すページ
- **差が小さいサイト**:当サイトのように、本文が中心で、スクリプトが少ないページ。たとえば4ページ目のログインの記事は HTML が約54KB で、その約半分が読める文字、スクリプトは約3KB でした

**当サイトの考え(公式の指針ではありません)**:AI 用に別の版を作る前に、まず **ふつうのページを軽く、本文が最初の HTML に入った形** にするほうが、Google にも ChatGPT にも効きます。別の版は、作ったあとも人のページと同じに保ち続ける手間がかかるからです。JavaScript で本文を出すサイトのくわしい直し方は「[AIクローラーはJavaScriptを読める?](/aio/javascript-ai-crawlers/)」にまとめました。

## 順位を守る・上げるために、サイト運営者がやることは? [中級]

{{figure:markdown-what-to-do|図3 AI 用の Markdown 版について、サイト運営者がやる順番}}

### ① 今すぐ(15分)

- **ふつうのページを診断する**:[AIO診断ツール](/aio-checker/)にいちばん読んでほしいページの URL を入れ、「本文の量と、HTMLに本文が入っているか」と「HTMLが重すぎない」(300KB 以下で OK)を見る。NG なら、Markdown 版より先にここを直す
- **CDN の設定を見る**:Cloudflare を使っているなら、管理画面でサイトを選び、「Agent Readiness」→「Markdown for Agents」の「Serve Markdown to AI agents」がオンかオフかを確かめる([Cloudflare の説明](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents)、2026年11月25日更新)。有料プラン(Pro 以上)の機能で、オンにすると `Accept: text/markdown` を送ってきた相手に、ページを Markdown に変えて返します
- **WordPress のプラグインを見る**:「llms.txt」「Markdown」「AI」と名前につくプラグインが、記事ごとに `.md` のページを作っていないか確かめる

### ② 別の版を出していたら(今月中)

Google のポリシーに Markdown 版を名指しで禁止する文はありません(2026年12月21日に確認)。ただし、次の **チェックリスト** を満たしているかを確かめます。

- [ ] Googlebot には、ふつうの HTML を出している(Googlebot に Markdown を出し分けていない)
- [ ] Markdown 版の値段・日付・在庫・注意書き・会社の情報が、人の見るページと同じ
- [ ] ページを直したとき、Markdown 版も自動で作り直される(手で別に書いていない)
- [ ] `.md` の URL が Google 検索に出ていない(`site:自分のドメイン` で検索して、`.md` のページが出ないか見る)
- [ ] 人のページにだけ書いてある大事なこと(注意書き、返品の条件など)が、Markdown 版で抜けていない

### ③ 続けること(毎月)

- **AI からのクリックを数字で見る**:Search Console の「生成 AI」のレポートで、AI の答えからのクリック・表示回数を毎月記録する(見方は「[Search Console の生成AIレポート](/news/search-console-ai-clicks-query-groups/)」)。Markdown 版を作ったりやめたりしたら、その日をメモしておき、前後をくらべる
- **llms.txt は自動で作れるなら置く**:Google 検索は使いませんが、置いて困ることもほとんどありません。手で書くと古くなるので、記事の一覧から自動で作れる場合だけにします(くわしくは「[llms.txtとは?](/glossary/llms-txt/)」)

{{screen:aio-llms-txt|画面2 当サイトの llms.txt(aio.shiokonbu.com/llms.txt)。①サイト名と説明、②主なページへのリンクを、記事を公開するたびに自動で作り直している(2026年12月22日に撮影)}}

### やってはいけないこと

- **Googlebot にだけ別の中身を出す**:クローキングとみなされるおそれがある
- **AI 用の版にだけ、宣伝文句やキーワードを足す**:人に見せない中身で AI の答えを変えようとするのは、Google のポリシーの「人と検索エンジンにちがう中身を見せる」に近い使い方です
- **「AI 用の版を作れば AI に引用される」とうたうサービスに、お金を先に払う**:Google Cloud の記事自身が「公の証拠はまだない」と書いていた
- **AI のボットを止めて、Markdown 版だけを渡す**:AI が人と同じページを見られなくなり、ちがいを確かめられなくなる

## 「出典をクリックする人はずっと少ない」をどう読む? [中級]

消えた記事が話題になった一番の理由は、Google の社員が「AI の答えでは、出典をクリックして見に行く人がずっと少ない」と書いたことでした。Google 検索の担当部門は、これまで「AI Overviews のあるページからのクリックは質が高い」などと説明してきたため、食いちがって見えたのです。

ただし、この一文は **Google Cloud(クラウドを売る部門)のブログ** に書かれたもので、数字もついていませんでした。Google 検索の公式の発表ではありません。

**あなたのサイトでどうなっているかは、自分の数字でしか分かりません。** Search Console の生成 AI のレポートで「AI の答えでの表示回数」と「クリック数」を見て、クリック率を出してください。海外の調査と、クリックが減ったときの対策は「[AI Overviewsでクリックは減る?](/aio/ai-overviews-clicks/)」にまとめています。

## 出し分けのしくみと、確かめ方の細部 [上級]

### 「Accept: text/markdown」とは

ブラウザやクローラーは、ページを取りに行くときに「どんな形で受け取りたいか」を `Accept` という欄で伝えます(HTTP の内容のネゴシエーション)。`Accept: text/markdown` を送ってきた相手にだけ Markdown を返し、ほかには HTML を返すのが、同じ URL で出し分ける方法です。

このとき、応答に `Vary: Accept` を付けて、途中のキャッシュ(保存してくり返し配る仕組み)が人に Markdown を返さないようにします。Cloudflare の Markdown for Agents は、次のように動きます(公式の説明、2026年11月25日更新、12月21日に確認)。

- `Content-Type: text/markdown; charset=utf-8` を返し、`Vary` に `Accept` を足す
- ページの title・description・画像を、先頭の YAML(設定の書き方)に入れる。JSON-LD(構造化データ)は最後にコードとして付ける
- 変換できるのは、HTML が約6MB(6,291,456 バイト)まで

### 自分のサイトを確かめるコマンド

ターミナル(Mac の「ターミナル」、Windows の「PowerShell」)で、次の2つを実行して、返ってくる形と大きさをくらべます(`https://example.com/page/` は自分のページの URL に変える)。

```
curl -s -o /dev/null -w "%{content_type} %{size_download}\n" https://example.com/page/
curl -s -o /dev/null -w "%{content_type} %{size_download}\n" -H "Accept: text/markdown" https://example.com/page/
```

2行目が `text/markdown` なら、Markdown の出し分けがオンです。その場合は、`-H "Accept: text/markdown"` を付けて中身を表示し(`-o /dev/null` を外す)、人のページと同じことが書いてあるかを読んでくらべます。

### Google Cloud の仕組み(AICO)

Google Cloud の記事が紹介していた仕組みは、GitHub に公開されています([cloudcdn-ai-content-optimizer](https://github.com/mikehansen20/cloudcdn-ai-content-optimizer)、2026年12月21日に確認)。前もってサイトを回って Markdown と llms.txt・llms-full.txt を作り、ロードバランサー(入口で振り分ける装置)で AI クローラーだけをそちらへ回します。説明には「Googlebot・Applebot などは、わざと回さない」と書かれています。なお、2026年12月22日にもう一度開くと、このリポジトリは「404」で見られなくなっていました(作った人の公開リポジトリの一覧からも消えています)。ブログ記事に続いて、仕組みのほうも取り下げられたとみられます。

{{screen:aico-readme-what-you-get|画面3 Google Cloud の記事が紹介していた仕組みの説明(GitHub)。①検索エンジン(Googlebot・Applebot)には回さない、②llms.txt・llms-full.txt も自動で作る(2026年12月21日に撮影。画面の飾りが読みこめないため、文字の部分を整えて撮影。12月22日にはこのページは見られなくなっていた)}}

### 知っておくと役に立つ細部

- **Google-Extended はクローラーではない**:Google の[クローラーの説明](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers)(2026年12月4日更新)によると、Google-Extended には専用の User-Agent がなく、robots.txt で使う「合図の名前」です。「Gemini のボットだけに Markdown を渡す」ことは、名前の見分けではできません
- **Googlebot が読むのは最初の2MB まで**:Google の [Googlebot の説明](https://developers.google.com/search/docs/crawling-indexing/googlebot)(2026年2月3日更新)では、HTML などは先頭の2MB までを読みます。ふつうのページを軽くする理由は、ここにもあります
- **当サイトの llms-full.txt は約1.9MB**:全記事の本文を1つにまとめたファイルで、記事が増えるたびに大きくなります。AI 側がどこまで読むかは公表されていないので、大きくなりすぎたら分けることを考えます
- **名前は名のるだけ**:User-Agent は相手が自分で名のる名前で、まねできます。出し分けに使うなら、各社が公開している IP アドレスの一覧でも確かめます

## よくある質問

### AI用のMarkdown版を作ると、Googleの順位は上がりますか?

上がりません。Google は「Markdown や AI 用のファイルは無視する。作っても順位や見え方によくも悪くもならない」と公式のガイドに書いています(2026年12月2日更新)。Google の AI の答えの材料は、ふつうのページです。

### Markdown版を出すと、クローキングでペナルティになりますか?

ポリシーで禁止されているクローキングは、人と検索エンジンにちがう中身を見せて順位を操作しようとすることです。Googlebot にふつうのページを出し、Markdown 版の中身が人のページと同じなら、これに当たる使い方ではない、というのが当サイトの読み方です(Google が Markdown 版について名指しで書いたものはありません)。

### ChatGPTやClaudeは、Markdown版を読んでいますか?

公式に「Markdown 版を優先して読む」と説明している会社は、当サイトが2026年12月21日に調べた範囲では見つかりませんでした。消えた Google Cloud の記事も、`Accept: text/markdown` を送るクローラーは「今はまだ少ない」と書いていたと報道されています。

### llms.txtは置いたほうがいいですか?

自動で作れるなら置いてかまいません。Google 検索は使っていませんが、害もほとんどありません。手で書くと古くなりやすいので、記事の一覧から自動で作れる場合がおすすめです。くわしくは「[llms.txtとは?](/glossary/llms-txt/)」で解説しています。

### Google Cloudの記事は、なぜ消えたのですか?

Google は理由を説明していません(2026年12月21日時点)。記事の「AI の答えでは、出典をクリックする人がずっと少ない」という一文が、Google 検索のこれまでの説明と食いちがうと海外で話題になったあとに、元の URL が404になりました。

## 出典

- [Optimizing your website for generative AI features on Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)(Google 検索セントラル、2026年12月2日更新)
- [スパムに関するポリシー](https://developers.google.com/search/docs/essentials/spam-policies)(Google 検索セントラル、2026年11月23日更新)
- [Googlebot の説明](https://developers.google.com/search/docs/crawling-indexing/googlebot)(2026年2月3日更新)・[Google の一般的なクローラー](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers)(2026年12月4日更新)
- [Markdown for Agents](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents)(Cloudflare、2026年11月25日更新)
- [cloudcdn-ai-content-optimizer](https://github.com/mikehansen20/cloudcdn-ai-content-optimizer)(GitHub、Google Cloud の記事が紹介していた仕組み。2026年12月22日には見られなくなっていた)
- 海外メディアの報道:[Search Engine Roundtable](https://www.seroundtable.com/google-far-fewer-people-click-through-to-see-the-source-42804.html)(2026年12月20日)、[PPC Land:Google Cloud の記事の中身](https://ppc.land/google-cloud-wants-ai-crawlers-fed-2kb-of-markdown-not-150kb-of-html/)(2026年12月20日)、[Search Engine Watch:記事の削除](https://searchenginewatch.com/google-cloud-removes-blog-post-discussing-ai-search-and-source-clicks/)(2026年12月21日)、[PPC Land:ミューラーさん・カネルさんの発言](https://ppc.land/google-and-bing-say-no-separate-markdown-pages-for-ai-violate-search-policies/)
- 元の記事の URL(削除ずみ):cloud.google.com/blog/products/networking/make-your-website-ai-crawler-ready-with-cloud-cdn

いずれも2026年12月21日に確認。当サイトの数字は、2026年12月21日に記事101本の HTML と Markdown の大きさを測ったものです。
