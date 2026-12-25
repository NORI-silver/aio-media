// お問い合わせフォームのメールを送る Google Apps Script(運営者の Google アカウントに置く)。
// Worker(worker/src/contact.js)が、確かめたお問い合わせをここへ POST する。
// このスクリプトは、置いたアカウント自身の Gmail に送る。送り先のアドレスはどこにも書かない。
//
// 置き方(くわしくは worker/README.md の「お問い合わせフォーム」)
// 1. サイト用の Google アカウントで https://script.google.com/ →「新しいプロジェクト」→ このファイルの中身を貼る
// 2. 下の KEY を、長くてでたらめな文字に変える(パスワードのようなもの。人に見せない)
// 3.「デプロイ」→「新しいデプロイ」→ 種類「ウェブアプリ」、実行するユーザー「自分」、アクセスできるユーザー「全員」
// 4. 出てきたウェブアプリの URL の最後に ?key=(KEY と同じ文字)を付けたものを、
//    GitHub の Secrets に CONTACT_WEBHOOK という名前で入れる
//
// 無料の Google アカウントは、スクリプトから送れるメールが1日100通まで(Apps Script の割り当て)。

const KEY = "ここを長いでたらめな文字に変える";

function doPost(e) {
  const out = (obj) => ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
  if (!e || !e.parameter || e.parameter.key !== KEY || KEY.indexOf("ここを") === 0) return out({ ok: false, error: "key" });
  let d;
  try {
    d = JSON.parse(e.postData.contents);
  } catch (err) {
    return out({ ok: false, error: "json" });
  }
  const str = (v, max) => String(v || "").slice(0, max);
  MailApp.sendEmail({
    to: Session.getEffectiveUser().getEmail(),
    subject: str(d.subject, 200).replace(/[\r\n]+/g, " "),
    body: str(d.body, 10000),
    replyTo: str(d.replyTo, 254).replace(/[\s,;]/g, ""),
    name: "AIO対策ナビ お問い合わせ",
  });
  return out({ ok: true });
}
