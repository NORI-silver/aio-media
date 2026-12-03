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

## 確認とデプロイ

```sh
node --import ./worker/test-hooks.mjs worker/test.mjs       # ネットなしで動く確認(このリポジトリの生成ファイルを診断する)
node --import ./worker/test-hooks.mjs worker/test-push.mjs  # プッシュ通知の暗号化・送信の確認
cd worker && npx wrangler deploy  # 手元からデプロイする場合
```

main に `worker/` の変更が入ると `.github/workflows/deploy-worker.yml` が自動でデプロイする(Secrets `CLOUDFLARE_API_TOKEN` と `CLOUDFLARE_ACCOUNT_ID` が必要)。

デプロイしたら、表示された `https://aio-checker.<名前>.workers.dev` を `site.json` の `checker_api` に入れて `python3 tools/build.py .`。空のあいだ、診断ページは noindex・「準備中」表示で、ナビやトップからリンクしない。
