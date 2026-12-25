# AIO診断ツールのAPI(Cloudflare Workers)

`https://aio.shiokonbu.com/aio-checker/` の診断を行うAPI。依存パッケージなし。

- `GET /api/check?url=https://example.com/` → 診断結果のJSON(点数・最大38項目・3つの柱の内訳(breakdown)・AIクローラーごとの robots.txt 判定・強化プラン(plan))
- 読みに行くもの:入力したページ、`/robots.txt`、`/llms.txt`、`/sitemap.xml`(User-Agent は `AIOCheckerBot/1.0`)
- 悪用対策:IPごと1分10回・同じサイトへ1分20回(Rate Limiting バインディング)、結果は10分キャッシュ、http/https・80/443番だけ、IP直書き・社内向けドメイン・プライベートIPに解決される名前は拒否、リダイレクトは1回ずつ確認、サイズ上限とタイムアウト、CORS は aio.shiokonbu.com だけ

## ニュースのプッシュ通知(`src/push.js`)

- 読者が `/news/` などの「通知を受け取る」を押すと、ブラウザの通知の宛先を `POST /api/push/subscribe` で登録する(画面は `assets/push.js`、通知の表示は build.py が作る `/sw.js`)
- 5分ごとの定期実行(`[triggers]`)で `https://aio.shiokonbu.com/news/feed.xml` を読み、まだ送っていないニュース記事があれば全員に送る。ニュース記事を main に入れるだけで、5〜15分ほどで通知が届く。手で送る操作はいらない
- 宛先と送信用の鍵(VAPID)は Durable Object `PushHub`(SQLite)の中だけ。鍵は最初の利用時に自動で作るので、Secrets の設定はいらない。初回は「今ある記事は送らない」
- 40件ずつ送る(無料プランの外部アクセス上限)。届かなくなった宛先(404/410)は消す。送り先は Chrome・Firefox・Safari・Edge の通知サーバーだけ受け付ける
- そのほか:`GET /api/push/key`(公開鍵)、`POST /api/push/unsubscribe`、`POST /api/push/test`(登録ずみの宛先にだけテスト通知)
- iPhone はホーム画面に追加したときだけ通知を使える(iOS 16.4 以降)。そのための `/manifest.webmanifest` も build.py が作る

## お問い合わせフォーム(`src/contact.js`)

- `/contact/` のフォーム(画面は `assets/contact.js`、HTMLは build.py の `contact_form()`)が `POST /api/contact` に送る。`GET /api/contact/status` は受け付けの準備ができているか(`{"ready": true}`)
- 中身を確かめて(必須項目・長さ・メールの形・URLの数・同意)、Secret `CONTACT_WEBHOOK` の URL に渡す。そこにある Google Apps Script(`worker/contact-mail.gs`)が、置いたアカウント自身の Gmail に送る。返信先はお問い合わせした人
- **送り先のメールアドレスはリポジトリ・サイト・PR に書かない**(このリポジトリは公開)。Apps Script は送り先を書かずに「自分のアカウント」に送る
- 中身は保存しない。ロボット用の見えない欄が埋まっていたら捨てる。開いて3秒未満の送信は断る。IPごと1分3回(`CONTACT_LIMITER`)。自動返信はしない
- 無料の Google アカウントでは、スクリプトから送れるメールは1日100通まで

### 送り先をつなぐ(一度だけ)

1. サイト用の Google アカウントで https://script.google.com/ を開き、新しいプロジェクトに `worker/contact-mail.gs` を貼る。`KEY` を長いでたらめな文字に変える
2. 「デプロイ」→「新しいデプロイ」→ 種類「ウェブアプリ」、実行するユーザー「自分」、アクセスできるユーザー「全員」。初回はメール送信の許可を求められるので許可する
3. 出てきた URL の最後に `?key=<KEYと同じ文字>` を付けて、GitHub の Settings → Secrets and variables → Actions に `CONTACT_WEBHOOK` として入れる
4. Actions の「Deploy worker」を「Run workflow」で動かす(デプロイのあとに Worker の Secret に入る)。`/api/contact/status` が `ready: true` になればフォームが使える

Apps Script のコードを直したときは「デプロイを管理」→ 編集 → バージョン「新バージョン」で出し直す(URL は変わらない)。

## 確認とデプロイ

```sh
node --import ./worker/test-hooks.mjs worker/test.mjs       # ネットなしで動く確認(このリポジトリの生成ファイルを診断する)
node --import ./worker/test-hooks.mjs worker/test-push.mjs  # プッシュ通知の暗号化・送信の確認
node --import ./worker/test-hooks.mjs worker/test-contact.mjs  # お問い合わせフォームの受け口の確認
cd worker && npx wrangler deploy  # 手元からデプロイする場合
```

main に `worker/` の変更が入ると `.github/workflows/deploy-worker.yml` が自動でデプロイする(Secrets `CLOUDFLARE_API_TOKEN` と `CLOUDFLARE_ACCOUNT_ID` が必要)。

デプロイしたら、表示された `https://aio-checker.<名前>.workers.dev` を `site.json` の `checker_api` に入れて `python3 tools/build.py .`。空のあいだ、診断ページは noindex・「準備中」表示で、ナビやトップからリンクしない。
