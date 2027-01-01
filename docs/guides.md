# ガイド記事(手順とテーマの順番)

> **★★ 2026-11-30 方針変更(Nori「新しい記事ももっとつくれ」「ユーザ視点で、ユーザがもとめていることを」。下の★より優先)**
> - 新記事の本数の上限(週1〜2本)はやめ、**質を守れる範囲で1日に複数本** 出してよい。
> - テーマは **読者(兼任のマーケ担当・Web担当・経営者)が実際に困っていること** から選ぶ:上司への報告、計画の立て方、費用、外注の選び方、学び方など。Search Console で llms.txt やカテゴリページが代わりに出ている検索語は「専用の記事がない困りごと」なので最優先。
> - 一次情報(当サイトの実際の数字・試した結果)を1つ以上入れるルールは続ける。測っていない体験は書かない。
> - 目標:平均掲載順位10位(2026-12-15、Nori)。順位は Search Console のキーワード別でも見る。

> **★ 2026-11-14 方針変更(Nori 承認。この下の古い書き方より優先)**
> - ガイドを数で増やすのはやめる。**新しい記事は週1〜2本まで**で、**自分たちで実際に測った・試した結果がある記事だけ**(例:shiokonbu の6サイトでのAIクローラーの来方、llms.txt を置いて変わったか、AIの答えに引用されたか、Search Console の生成AIレポートの数字)。測っていない一般論の解説は新しく書かない。
> - 理由:「AIO 対策」「LLMO」「GEO 対策」「llms.txt」「SEOとは」などの頭の語は、SEO会社や大手メディアが上位を固めていて、若いサブドメインでは勝てない(上位10件を確認、2026-11-14)。勝てるのは、①自分たちの実測、②公式発表の速報(`docs/news.md`)、③細かい困りごとの語(GPTBot・Google-Extended・AI Overview 表示されない など)だけ。戦略ドキュメント https://claude.ai/artifact/UbpJr2AuZv9sLYhn6a25Br 。
> - 下の「テーマの順番」の `未着手` は、上の①〜③に当てはまるものだけ選ぶ。当てはまらないテーマは `見送り:勝てない語(2026-11-14 方針)` にしてよい。
> - 磨き直しは続けてよいが、Search Console に表示がある記事を先にする。1日3本などの数の目標はなくす。
> - 下の「約300本」の逆算は取り消し。


(2026-11-14 までの方針。上の★が優先)ニュース(`docs/news.md`)とは別に、**いつ読んでも役に立つ解説記事(ガイド)を1日3本と、既存記事の磨き直しを1日3本** 進めます(1日3回の実行で、毎回「新記事1本+磨き直し1本」。2026-11-10 Nori さん「毎日ブラッシュアップと新記事をガンガンやったほうがよくない?」)(2026-11-10 Nori さん「最短で月1万クリック」の計画。優先順位 pet > aio > agri > wheel > hinata)。

ねらいは、検索される回数が多く、しばらく古くならないテーマで、検索とAIの答えの両方から読者を連れてくることです。数を出すために薄い記事を出すことはしません。1本ずつ、公式の情報で確かめて書きます。

## 毎日の手順

1. `main` を最新にして、`AGENTS.md`・`docs/writing.md`・このファイルを読む。
2. 下の「テーマの順番」で、状態が `未着手` のいちばん上を選ぶ。
3. **かぶりの確認**:`content/articles/` の title・見出しを grep し、同じ検索意図の記事がもうないか確かめる。
   - すでに同じ意図の記事がある → 新しく作らず、その記事に足りない章を足して `updated:` を今日にする(状態は `既存に追記:<パス>`)。
   - 一部だけ重なる → 新しい記事では重なる部分を短くして、既存記事へリンクする。
4. **検索の確認**:WebSearch でそのキーワードを調べ、上位の記事が何を答えているか、何が足りないかを見る。上位とサイト内にない情報(公式の最新の仕様、手順の画面、当サイトで試した結果など)が半分以上入れられないなら、そのテーマは `見送り:<理由>` にして次へ進む。
5. **公式で確かめる**:Google 検索セントラル、Google 広告ヘルプ、OpenAI・Anthropic・Perplexity・Microsoft の公式ドキュメントなどを WebFetch で開いて、数字・仕様・手順を確かめる。確かめられないことは書かない。出典リンクに確認日を添える。
6. **書く**:`docs/writing.md` のルールをすべて守る(冒頭で答える、ひとつのたとえを通す、図を1枚以上、[初級][中級][上級]、よくある質問、内部リンク3本以上)。当サイトで実際に試せることは試して書く(例:aio.shiokonbu.com のソース、robots.txt、AIO診断ツールの結果)。やっていないことを体験談にしない。かさ増しの段落・言い換えの繰り返しは入れない。
7. `content/roadmap.json` の関係するステップの `articles` にパスを足す。関係する既存記事から新しい記事へのリンクを1〜2本足す。
8. このファイルの表の状態を `公開:<パス> (日付)` に直す。思いついた新しいテーマは表の下に `未着手` で足す。
9. `python3 tools/build.py . && python3 tools/seo_check.py .` で NG 0。ブランチを作って PR、SEO check が緑ならマージする(AGENTS.md の standing approval)。
10. 新記事は週1〜2本まで(★参照)。ニュースの作業やほかの回と同じファイル(roadmap.json・このファイルなど)をさわるので、PR を出す前に `main` を取り直し、ぶつかったら直してから出す。前の回の PR が開いたままなら、先に片付ける(緑ならマージ、赤なら直す)。

## 磨き直し(毎回1本)

新記事とは別の PR で、既存記事を1本よくする。数のための書き足しではなく、読者が得をする変更だけをする。

1. 選び方(2026-11-10 Nori さん承認の優先順位。SHIOKONBU_SEO の gsc_query を site=aio、dimensions page と query で見る):
   1. 表示はあるのにクリック0で、平均順位8〜20くらいの記事 → その記事で実際に検索されている語に合わせて、タイトルと description を書き直す。
   2. その検索語に本文で答えていない記事 → 足りない問い・情報を本文とよくある質問に足す。
   3. 順位11〜20の記事 → 上位の記事にあって、この記事にない情報を足して強める。
   4. 強い記事から弱い記事への内部リンクを足す。
   - 数字が取れないあいだ(推測はしない)は、下の「磨き直しの記録」でいちばん長く手を入れていない記事(`content/articles/` のうち news 以外、`updated:` が古い順)。
   - 新記事は計画どおり続けるが、質を先にする。順位が下がっても慌てて記事を消したり作り直したりしない。
2. 見ること・直すこと:
   - 事実が今も正しいか(公式ページを WebFetch で開き直す。仕様・画面・数字が変わっていれば直し、確認日を今日にする)
   - 検索上位の記事にあって、この記事にない問い・手順があれば足す。よくある質問に、実際に検索されている問いを足す
   - タイトル・description が検索意図に合っているか(28〜40字・80〜120字)
   - 新しく出た記事への内部リンクを足す(新記事から既存へ、既存から新記事へ)
   - 冒頭の答え・たとえ・図が `docs/writing.md` の基準を満たすか
3. 変えたら `updated:` を今日にし、下の表に1行足す(日付・記事・何を変えたか)。直すことが本当にないときは無理に変えず、表に「変更なし(確認のみ)」と書く。

### 磨き直しの記録

| 日付 | 記事 | 変えたこと |
|---|---|---|
| 2026-11-10 | aio/ai-overviews | 「AIだけ止める設定はない」を、Search Console の「検索の生成 AI 設定」(2026-08-31 全世界)に直した。生成AIレポートが全サイトで使えること(表示回数のみ)を追記。AIモードの記事へのリンクを追加 |
| 2026-11-11 | aio/aio-llmo-geo-aeo-difference | Google公式ガイド(2026-07-10更新)・GEO論文・llmstxt.org を開き直して事実を確認(変更なし)。Googleが「無視してよい」とした5つ、Search Console の「検索の生成 AI 設定」と生成AIレポート、「AIO対策は自分でできる?」の質問を追加。新記事 LLMO対策チェックリストへのリンクを追加 |
| 2026-11-11 | aio/ai-crawler-robots-txt | OpenAI・Anthropic・Perplexity のボットの公式ページを開き直して確認。OAI-AdsBot、OAI-SearchBot を止めても行き先リンクは出ること、Anthropic・Perplexity の IP 一覧、Anthropic の「AI学習に使わないで」の新しい印(2026-10-30〜)、Cloudflare Bot Fight Mode の注意、「robots.txt で止めても題名とURLは出る→noindex」の章と質問を追加。新記事 ChatGPT検索へのリンクを追加 |
| 2026-11-11 | aio/ai-citation-tracking | OpenAI・GA4 の公式ページを開き直して確認。Search Console の「生成 AI パフォーマンス レポート」(表示回数・ページ別、2026-08-31〜全サイト)、Bing Webmaster Tools の AI Performance(引用回数・Grounding queries、2026-06 の Intents・Topics・Citation Share・Compare)、GA4 の「AI アシスタント」チャネルの章と質問を追加。説明文を直し、AI Overviews の「表示されないとき」とLLMOチェックリストへのリンクを追加 |
| 2026-11-14 | glossary/llms-txt | llmstxt.org と Google の AI 向けガイド(2026-07-10更新)を開き直して確認(変更なし)。自前の実測として、Search Console の URL 検査で aio の llms.txt が「送信して登録されました」(11/9 クロール)・検索で1回表示(62位)されたことを章と質問で追加。X-Robots-Tag で止める方法と GitHub Pages では使えない注意を追記 |
| 2026-11-17 | aio/ai-citation-tracking | Search Console(11/1〜11/14)で「AI Overviewsで自社が引用されているか確認できるツールは?」が平均8.3位・表示3・クリック0。題名を「確認する方法と無料ツール|AI Overviews」に、説明文を AI Overviews 先頭に直し、よくある質問の見出しと答えを検索語に合わせた(AI Overviews は Search Console、Copilot は Bing と分けて答える) |
| 2026-11-22 | aio/how-search-and-ai-work | Search Console(10/22〜11/18)で「aio seo 違い」など違いを探す検索が、違いを主題にしていない ads/ads-seo-aio に出ていた(13.8位・表示5・クリック0)。違いの章がある本記事の題名と説明文を「SEOとAIOの違いを図解」に直し、「ひとことで言うと?」の質問を追加。ads/ads-seo-aio の用語説明からリンク |
| 2026-11-29 | aio/google-ai-mode | Search Console(11/5〜11/25)で表示108回・平均25位。この記事に来た会話調の長い検索語3つを「追加の質問が長い検索語として出てくる」の章に実例として追加(推測と明記)。「aiモード表示」(12.2位)に合わせ「AIモードに自分のサイトが表示されるか確認するには?」の質問を追加 |

## テーマの順番

上ほど先に書く。AIO(このサイトの看板)で検索の多いもの → AIOの土台になるSEOの基本 → 用語集、の順。キーワードは目安で、書く前に手順4で確かめる。

| # | テーマ(メインキーワード) | カテゴリ・スラッグ案 | 状態 |
|---|---|---|---|
| 1 | AIモードとは・サイト側の対策(AIモード 対策) | aio/google-ai-mode | 公開:content/articles/aio/google-ai-mode.md (2026-11-10) |
| 2 | LLMO対策のやり方・チェックリスト(LLMO対策) | aio/llmo-checklist | 公開:content/articles/aio/llmo-checklist.md (2026-11-11) |
| 3 | ChatGPT検索に表示・引用されるには(ChatGPT 検索 表示) | aio/chatgpt-search | 公開:content/articles/aio/chatgpt-search.md (2026-11-11) |
| 4 | AI Overviewsに表示されるには・表示されない原因(AI Overviews 表示されるには) | aio/ai-overviews | 既存に追記:content/articles/aio/ai-overviews.md (2026-11-11。「表示されないときに確かめる5つ」の章・図・質問2つを追加、題名を「表示される条件と出ない原因」に) |
| 5 | Perplexityに引用されるには(Perplexity SEO) | aio/perplexity | 未着手 |
| 6 | Geminiで紹介されるには(Gemini 表示) | aio/gemini | 未着手 |
| 7 | Bing Webmaster Tools と IndexNow の始め方(ChatGPT は Bing の索引も使う) | seo/bing-webmaster-tools | 未着手 |
| 8 | AI経由のアクセスをGA4で測る方法(GA4 ChatGPT 流入) | analytics/ga4-ai-referral | 未着手 |
| 9 | ゼロクリック検索とは・対策(ゼロクリック検索) | aio/zero-click-search | 未着手 |
| 10 | AIで書いた記事はSEOで不利?Googleの方針(AI 記事 SEO) | seo/ai-generated-content | 未着手 |
| 11 | ページがインデックスされない原因と直し方(インデックスされない) | seo/not-indexed | 未着手 |
| 12 | 内部リンクの貼り方(内部リンク SEO) | seo/internal-links | 未着手 |
| 13 | SEOキーワードの選び方(キーワード選定) | seo/keyword-research | 未着手 |
| 14 | 検索意図とは・調べ方(検索意図) | seo/search-intent | 未着手 |
| 15 | noindexとは・使い方と注意点(noindex) | seo/noindex | 未着手 |
| 16 | 被リンクとは・自然に増やす方法(被リンク) | seo/backlinks | 未着手 |
| 17 | Core Web Vitalsとは・改善方法(コアウェブバイタル) | seo/core-web-vitals | 未着手 |
| 18 | 見出しタグ(h1・h2)の正しい使い方(見出しタグ SEO) | seo/heading-tags | 未着手 |
| 19 | 301リダイレクトのやり方(301リダイレクト) | seo/301-redirect | 未着手 |
| 20 | パンくずリストとは・設定方法(パンくずリスト) | seo/breadcrumb | 未着手 |
| 21 | 画像のalt属性の書き方(alt属性 SEO) | seo/image-alt | 未着手 |
| 22 | FAQの構造化データの書き方と今の扱い(FAQ 構造化データ) | 既存の seo/structured-data に追記するか手順3で判断 | 未着手 |
| 23 | Search Consoleの検索パフォーマンスの見方(Search Console 見方) | seo/search-console-performance | 未着手 |
| 24 | Googleビジネスプロフィールの始め方(地域のAI検索にも効く) | seo/google-business-profile | 未着手 |
| 25 | 用語:クローラーとは | glossary/crawler | 未着手 |
| 26 | 用語:インデックスとは | glossary/index | 未着手 |
| 27 | 用語:CTR(クリック率)とは | glossary/ctr | 未着手 |
| 28 | 用語:SERPとは | glossary/serp | 未着手 |
| 29 | 用語:RAG(検索拡張生成)とは | glossary/rag | 未着手 |
| 30 | 用語:エンティティとは | glossary/entity | 未着手 |
| 31 | SEOは時間がかかる?効果が出るまでの期間(SEO 時間がかかる) | seo/how-long-seo-takes | 公開:content/articles/seo/how-long-seo-takes.md (2026-11-10、Nori さんの依頼) |
| 32 | 中小企業のSEO対策(中小企業 SEO) | seo/small-business-seo | 公開:content/articles/seo/small-business-seo.md (2026-11-10、Nori さんの依頼。Googleビジネスプロフィールは #24 で深掘り) |
| 33 | SNSと検索どっちが大事?(SNS 検索 どっち) | seo/sns-vs-search | 公開:content/articles/seo/sns-vs-search.md (2026-11-30、Nori さんの依頼。海外・日本の調査7本と shiokonbu 6サイトの GA4 チャネル実測) |
| 34 | AIモードが使えない・表示されない(AIモード 使えない 月9,900) | aio/ai-mode-not-showing | 公開:content/articles/aio/ai-mode-not-showing.md (2026-12-15、Nori さんの「SEO強化」) |
| 35 | AIによる概要・AIモードを消す(aiによる概要 消す 月320・aiモード オフ 月260) | aio/turn-off-ai-overviews | 公開:content/articles/aio/turn-off-ai-overviews.md (2026-12-15、Nori さんの「SEO強化」) |

## テーマを足し続ける(逆算の前提)

(2026-11-14 取り消し。★参照)月1万クリックの逆算(2026-11-10)では、ガイド記事が **約300本** 要る見込み(1本あたり月30クリックと仮置き。12/1 に実際の数字で見直す)。表の `未着手` が10件を切ったら、その回で20件足す。足し方:既存記事のテーマの「関連する検索」「他の人はこちらも質問」、各柱(aio・seo・ads・analytics・cost・lp-creative・glossary)の基本用語、Search Console に出てきた検索語。検索されていない思いつきのテーマは足さない。

## Search Console の数字が出てきたら

aio.shiokonbu.com の Search Console に表示回数がたまってきたら(目安:公開から4週間)、表の順番より、**表示が多いのに順位が11〜30位のテーマの記事を厚くする** ほうを先にする。その日は新しい記事のかわりに既存記事の強化を1本として数える。
| 2026-11-30 | aio-checker・aio/ai-overviews ほか4本 | Search Console(10/31〜11/27)でサイト全体の平均は約28位。表示の4割(435回)が診断ページの「aio チェック」「aio 無料診断」(42.8位)だったため、診断ページの題名を「AIOチェックツール(無料)」にし、「ツールを使わずにチェックする方法」の章・当サイトの診断結果・「ツールの種類」「順位はチェックできる?」の質問を追加。ai-overviews は「表示されない」(11.6位)に合わせ題名と見出しを直した。aio-llmo-geo-aeo-difference に「AIOの種類」「AEOとAIOの違い」、eeat に「執筆者プロフィール」、llmo-checklist に「FAQは必要?」の質問、ai-citation-tracking の記録表の見出しに「効果測定レポートの雛形」(いずれも llms.txt が代わりに出ていた検索語) |
| 2026-12-03 | aio/ai-visibility-tools・google-ai-mode・llmo-checklist・seo/eeat・aio-checker | Search Console(11/3〜11/30)で「aioツール」104回・42位、「aio対策ツール」68回・41位が診断ページに出ていたため、計測ツールの記事の検索用題名を「AIOツールの選び方」にし、診断ツールと計測ツールの2種類の章と「LLMOツールの使い方」の質問を追加(「llmoツール おすすめ 使い方」16回・45位)。AIモードは「aiモード seo」(19回・19位)に合わせ検索用題名と見出しを「SEO対策」に。LLMOチェックリストの検索用題名に「AIO対策チェックリスト」(13回・26位)。E-E-A-Tに「執筆者プロフィールの書き方」の章(「aio 執筆者 プロフィール 最適化」15回、llms.txt が5.5位で代わりに出ていた)。11/30の新記事は12/1にすべて登録済み(URL検査) |
| 2026-12-15 | aio/btob-aio | GSC の検索語(btob aeo・btobのllmo対策・BtoB向けツールの長い相談)に合わせ、タイトルに LLMO・AEO を入れた。当サイトの4週間の実測、「AEO・LLMOはAIOとちがう?」「BtoBに合うツールや外注先は?」の質問と、違いの記事・計測ツール・費用相場へのリンクを追加 |
| 2026-12-19 | aio/perplexity | 実際の検索語「perplexity ai とは」(平均8.7位・クリック0、11/19〜12/16)に合わせ、検索結果のタイトルと冒頭の定義に「Perplexity AI」を入れた |
| 2026-12-22 | aio/aio-learning-resources | 検索語「aio 資格 学習 リソース」(llms.txt が7位・この記事は39位)に合わせ、タイトル・説明・見出しに「学習リソース」を入れ、「学習リソースは何から読めばいい?」の質問を追加 |
| 2026-12-25 | aio/ai-citation-tracking | 検索語「ai overview 計測」(what-is-aio が7.9位で着地)に合わせ検索結果のタイトルを「AI Overviewsの計測方法…」に。Search Console の生成AIレポートのクリック数・CTR(12/1)・API(12/9)・クエリグループを反映し、古い「クリック数は見られない」を直した。「計測するには?」の質問を追加 |
| 2026-12-29 | aio/llmo-checklist | 検索語「aio対策 チェックリスト」(4週で約120表示、トップ・カテゴリ・診断ページに着地し、この記事には0)に合わせ、検索結果のタイトルを「AIO対策チェックリスト…」に。説明・見出しに AIO対策を入れ、「AIO対策とLLMO対策のチェックリストは同じ?」の質問を追加 |
| 2027-01-01 | aio/aio-report-template | 検索語「aio 効果測定 レポート 雛形」(18位・クリック0)。生成AIレポートのクリック数(12/1〜)を欄②に反映し、記入例に12月の実数(表示約3,300・クリック8・約23位)を並べて月ごとにくらべる形にした |
