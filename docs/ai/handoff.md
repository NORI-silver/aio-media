# AIどうしの引き継ぎメモ

どのAI（Claude・ChatGPT・Codex・Gemini・Muse）も、作業の終わりにいちばん上へ1行足します。新しいものが上。
形：`日付 / AI / やったこと / PR / 残り・次の人へ`

- 2026-12-06 / Claude / 毎日のニュース(2本目の回):news/robots-txt-error-handling-2026-12(Google が12/2に robots.txt のエラー時の扱いの説明を訂正。429・5xx は12時間停止→最大30日キャッシュ、DNS・接続エラーは直るまで停止。shiokonbu.com 全体の robots.txt レポートとホストのステータスの実測、時期ごとのチェックリスト)。Search Console の画面3枚を Claude in Chrome で撮影(gsc-robots-report・gsc-host-status・gsc-host-server)。広告の完全一致・フレーズ一致のAI枠は ads/ai-search-ads に記載済みのため見送り / 下のPR / 当サイトの robots.txt レポートの確認日時が 11/09 のまま。次回以降も古いままなら再クロールのリクエストを検討。本体 shiokonbu.com はサーバー接続が11月中ごろに一度しきい値超え
- 2026-12-06 / Claude / 毎日のニュース:news/google-ai-search-conversation(Google が12/1に出した「AI検索の会話で選ばれる5つの方法」と Search Console の生成AIの新しい数字・お気に入り。当サイトの GSC で質問の形の検索語24個中21個が10位以内という実測、時期ごとの手順)。フッターに「Google 検索のお気に入りに追加」リンク(build.py)。news-watch の未判断22件をすべて triage / 下のPR / Google 検索セントラル ブログ本文はこの環境から開けず報道で確認。ブラウザがつながらず新しい画面は撮れなかった(既存の gsc-performance・gsc-ai-report を使用)。クエリグループ・表示シェアが当サイトに出たら画面を撮って追記
- 2026-12-05 / Claude / ニュース news/search-console-ai-clicks-query-groups(12/1 Search Console の生成AIレポートにクリック数・CTR、クエリグループ・表示シェア・プロパティグループ。当サイトの数字、今日・今週・毎月・3か月後の手順つき)。ai-search-more-links-2026-10 の古い一文を直した / 下のPR / Google のブログ本文はこの環境から開けずヘルプ・ガイド・報道で確認。インサイトのクエリグループは当サイトにまだ出ていないので未撮影。出たら撮って足し、日本語の欄の名前を追記
- 2026-12-04 / Claude / 新記事 aio/bing-ai-search(Bing・Yahoo!・DuckDuckGo・Brave の AI 化と、Bing Webmaster Tools・IndexNow・ボットの手順。画面7枚・当サイトの GA4 とYahoo!/Bing の結果比較つき) / 下のPR / Bing Webmaster Tools の AI Performance の画面はログインが要るため未撮影。登録していればあとで差し替え
- 2026-12-04 / Claude / 記事ごとのサムネイル(OGP画像)を自動で作るようにした(tools/ogimage.py、assets/og/)。og:image・twitter:image・Article の image が記事ごとに。サイト共通の og.png(青一色だった)とカテゴリ用も作り直し / 下のPR / 新記事は build.py で自動。デザインを変えるときは DESIGN の番号を上げる
- 2026-12-04 / Claude / AIに読まれやすいかの点検。診断ツールで記事の「最初の段落」が日付行になっていたのを直し、執筆者表示を明示(build.py) / PR #76 / 残り:sameAs(公式SNSなど)がない・お問い合わせ窓口が準備中・OGP画像が全記事共通
- 2026-12-04 / Claude / 過去記事見直しの残り(たとえを直した21本)を確認 → やることが手順で書けていなかった5本(ads/account-structure・ads-seo-aio・us-ad-ai-features、aio/ai-agents-choose・us-ai-search-cases)にチェックリスト・やってはいけないことを追加。残り16本はすでに手順つきの章があるので、水増しを避けて足さなかった / 下のPR / 全記事の見直しはこれで完了
- 2026-12-04 / Claude / Nori「なんで図書館の棚のたとえばっかり」「過去記事もみなおして」→ 図書館を使い回していた10本、案内所・ガイドブック・となり町・お使い・チラシが重なっていた12本、計22本のたとえを記事ごとに選び直し(迷惑メールフィルター、通販のおすすめ順、リサイクルショップ、天気予報、旅行会社など)、図を描き直し。docs/writing.md に「たとえは記事ごとに選び直す」ルールと使ったたとえ一覧、docs/news.md にも同じルール / 下のPR / 新しい記事を書いたら writing.md の一覧に1行足す。図書館は how-search-and-ai-work 専用
- 2026-12-04 / Claude / Nori「過去記事全て見直して」「濃い内容、役に立つ内容」→ 21記事に「読んだあと何をする?」(手順・チェックリスト・やってはいけないこと)を追加、`- [ ] ` をチェックリスト表示に(build.py・style.css)、writing.md・news.md に「濃さ優先」 / 下のPR / 残り:たとえのスレッドが直している23本と、やることの章はあるがチェックリストがない約15本
- 2026-12-04 / Claude / Nori「サイト運営者がなにをしたらいいかを書かないと価値がない」→ news/december-2026-core-update に「サイト運営者がやること」(前・最中・後、10の質問、やってはいけないこと)、docs/news.md・writing.md に必須ルール、毎日のニュース予約にも追加 / 下のPR / たとえの差し替えは「記事のたとえ」スレッドが担当
- 2026-12-04 / Claude / Nori「ニュースは通知できるようにしたい、サイト側で」→ ブラウザのプッシュ通知。/news/・トップ・ニュース記事に「通知を受け取る」、Worker(worker/src/push.js、Durable Object)が5分ごとに /news/feed.xml を見て新しいニュース記事を自動で送る。iPhone はホーム画面に追加で対応(manifest) / 下のPR / 登録数は PushHub の stats()。届かない報告があれば sw.js と push.js を確認
- 2026-12-03 / Claude / Nori「実際の画面の画像を」「これまでの記事も」→ 内蔵ブラウザで30画面を撮り、赤枠つきで50記事すべてに入れた({{screen:…}} と tools/screens.py、手順は docs/writing.md) / 下のPR / 新しい記事も同じ仕組みで画面を入れる。画面が変わったら撮り直す
- 2026-12-03 / Claude / Nori「アメリカのAIO・AIの記事をたくさんリッチに」→ 新記事5本 aio/us-ai-search-trends(2026年の米国の動き+日本で使えるか一覧)・ai-overviews-clicks(Pew・Ahrefs・Seer・Google)・perplexity・ai-search-share(Statcounter・Similarweb+6サイトのGA4)・ai-agents-choose(Instinct・MetaのMuse)。Search Console の生成AIレポートにクリック数が出るようになったので3記事を直した。writing.md のたとえ一覧に追加 / 下のPR / 画面の画像は Mac で撮って足す。日本でMuse・ユニバーサルカート・AIモードのホテル予約が始まったら us-ai-search-trends の表を更新
- 2026-12-03 / Claude / Nori「広告運用をもっとリッチに、米国の機能や実績も」→ 新記事 ads/ai-max・ads/ai-search-ads・ads/us-ad-ai-features、meta-advantage-plus に Meta 決算(2026年4〜6月期)の数字、ads-seo-aio の ChatGPT 広告の日本開始(8/11)、図7枚 / 下のPR / AIモード広告の日本開始・Meta の次の決算(2027年1月)・ChatGPT広告の数字が出たら更新
- 2026-12-03 / Claude / Nori「ニュースは一日一記事」→ 11/11から止まっていた毎日のニュース予約を作り直し(毎日17:37、新しいスレッドで1本)。今日の記事 news/december-2026-core-update(12月コアアップデート予告+11月完了、当サイトのGSC実測つき) / 下のPR / 12月の分が始まったら・完了したら同じ記事に追記
- 2026-12-03 / Claude / SEO強化:AIOツール・AIモードSEO・AIO対策チェックリスト・執筆者プロフィールの検索語に合わせて5ページを直した(docs/guides.md の記録) / 下のPR / 12/8ごろ新記事の表示を確認
- 2026-11-30 / Claude / 新記事 aio/ai-visibility-tools(計測ツールの選び方。Semrush・Ahrefs の公式料金)と aio/btob-aio(BtoBのメリット。Forrester・Responsive の調査) / PR #60前後 / ツールの料金は変わりやすいので3か月ごとに確認
- 2026-11-30 / Claude / Nori「海外の事例も」→ 新記事 aio/us-ai-search-cases(Adobe・Shopify・Walmart・Etsy・Google決算の数字)、google-ai-mode・ucp・ai-agent-protocols に海外事例の章、writing.md に「海外の事例を入れる」ルール / PR #57 / 新しい決算・Adobe の数字が出たら更新
- 2026-11-30 / Claude / seo/sns-vs-search に決算の章(Alphabet・Meta・Reddit・Pinterest・Snap・LINEヤフー・OpenAI、IAB・電通の広告費)を追加 / 下のPR / 次の決算(2027年1〜2月)で数字を更新
- 2026-11-30 / Claude / 新記事 seo/sns-vs-search(SNSと検索どっちが大事?海外・日本の調査+6サイトのGA4チャネル実測)/ 下のPR / 調査の数字は2026年11月30日確認。Pew・総務省の次の年の調査が出たら更新
- 2026-11-30 / Claude / Nori「MCPやUCPなども記事化」→ 新記事 glossary/ucp と aio/ai-agent-protocols(MCP・A2A・UCP・ACP・AP2の比較) / PR #56 / UCP・ACP の日本対応が発表されたら両記事を更新
- 2026-12-04 / Claude / SEO 第2弾:キーワードプランナーで専用ページのない語を受け皿に(「ゼロクリック検索」月720→ai-overviews-clicks に章と seo_title、「クロール済み/検出 インデックス未登録」月390+210→ニュース記事の seo_title、「サーチコンソール 使い方」計1,000超→search-console-start の seo_title、「AIによる概要 消す」月320→ai-overviews の FAQ)。診断結果に共有ボタンと貼れる結果リンク(B以上、被リンク用、GA イベント checker_share)。柱記事へのリンクをトップと4記事から / このPR / 12/18ごろ checker_share の数と上記語の順位を見る
- 2026-12-04 / Claude / 検索流入の強化:柱記事 aio/what-is-aio(「aio とは」月6,600・「aio 対策」月5,400 に専用記事がなかった。開設1か月の Search Console 実測つき)、カテゴリページに seo_title・intro・featured(site.json)を追加し /cost/ と /aio/ を検索語に合わせた、診断ページに「LLMO」、違いの記事を「LLMOとは」(月5,400)向けに / このPR / 12/18ごろ gsc_query site=aio で「aio対策 費用」「llmo診断ツール 無料」「aio 対策 とは」の順位を見る
- 2026-11-30 / Claude / 新記事3本(aio-report-template・aio-strategy-template・aio-learning-resources)。guides.md に Nori の新方針(1日複数本・読者の困りごと優先)を追記 / PR #55 / —
- 2026-11-30 / Claude / 新記事 cost/aio-cost(AIO対策の費用相場。公開料金の集計3つ+当サイトの実費)を公開、ヘッダーの診断ボタンを「無料AIOチェック」に / PR #54 / 公開料金の集計は各社の記事なので、更新されたら数字を見直す
- 2026-11-30 / Claude / 平均順位の改善:診断ページ・ai-overviews ほか4本を Search Console の検索語に合わせて直した / 下のPR / 12/7・12/14ごろに gsc_query site=aio で「aio チェック」「ai overview 表示されない」の順位を見る。費用の記事は未着手
- 2026-11-29 / Claude / 定期作業で aio/google-ai-mode を磨き直し(Search Console の会話調の検索語の実例・表示の確かめ方の質問) / 下のPR / 「AIO対策 費用・相場」で /cost/ の一覧ページが9〜10位に出ているが専用の記事がない(費用の記事を作るか Nori さんに相談)
- 2026-11-22 / Claude / どのAIでも同じ作業ができるように docs/ai/ と GEMINI.md を用意 / このPR / —
