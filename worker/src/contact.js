// お問い合わせフォーム(/contact/)の受け口。
//
// しくみ
// - サイトの /contact/ のフォームが POST /api/contact に送る(画面は assets/contact.js)
// - ここで中身を確かめてから、Secret「CONTACT_WEBHOOK」の URL(運営者の Google アカウントの Apps Script)に渡す。
//   Apps Script がそのアカウント自身の Gmail にメールを送る(コードは worker/contact-mail.gs)
// - 送り先のメールアドレスは、このリポジトリにもサイトにも書かない。Secret と Google アカウントの中だけにある
// - 中身は保存しない(渡すだけ)。届かなかったときは画面に「送れませんでした」と出す
//
// 悪用対策:サイト以外からの呼び出しは CORS で断る、IPごと1分3回(CONTACT_LIMITER)、
// ロボット用の見えない欄(website)が埋まっていたら送ったふりをして捨てる、ページを開いて3秒未満の送信は断る、
// 長さの上限、URLだらけの本文は断る。送った人への自動返信はしない(他人のアドレスに送らせる悪用を防ぐ)。

export const KINDS = ["AIO対策の支援", "広告運用の代行", "LP制作", "記事・取材について", "その他"];
const LIMITS = { name: 60, company: 100, email: 254, url: 300, message: 4000 };

const clean = (v, max) => String(v ?? "").replace(/\r\n?/g, "\n").replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]/g, "").trim().slice(0, max + 1);

// 送られた内容を確かめる。OKなら { ok: true, data }、だめなら { ok: false, error }。ロボットなら { ok: true, spam: true }
export function validateContact(body, now = Date.now()) {
  if (!body || typeof body !== "object") return { ok: false, error: "送られた内容を読めませんでした。" };
  if (clean(body.website, 200)) return { ok: true, spam: true };
  const t = Number(body.t);
  if (!Number.isFinite(t) || now - t < 3000) return { ok: false, error: "送信が早すぎます。数秒おいてから、もう一度押してください。" };
  if (now - t > 24 * 3600 * 1000) return { ok: false, error: "ページを開いてから時間がたちました。ページを開き直してから送ってください。" };
  const d = {
    kind: clean(body.kind, 40),
    name: clean(body.name, LIMITS.name).replace(/\n/g, " "),
    company: clean(body.company, LIMITS.company).replace(/\n/g, " "),
    email: clean(body.email, LIMITS.email).replace(/\s/g, ""),
    url: clean(body.url, LIMITS.url).replace(/\s/g, ""),
    message: clean(body.message, LIMITS.message),
  };
  if (!KINDS.includes(d.kind)) return { ok: false, error: "ご相談の種類を選んでください。" };
  if (!d.name) return { ok: false, error: "お名前を入れてください。" };
  if (!d.email) return { ok: false, error: "メールアドレスを入れてください。" };
  if (!d.message) return { ok: false, error: "お問い合わせの内容を入れてください。" };
  for (const k of Object.keys(LIMITS)) {
    if (d[k].length > LIMITS[k]) return { ok: false, error: `入力が長すぎます(${{ name: "お名前", company: "会社名", email: "メールアドレス", url: "サイトのURL", message: "内容" }[k]}は${LIMITS[k]}文字まで)。` };
  }
  if (!/^[^@\s"<>(),;:]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+$/.test(d.email)) return { ok: false, error: "メールアドレスの形を確かめてください。" };
  if (d.url) {
    let u;
    try { u = new URL(/^https?:\/\//i.test(d.url) ? d.url : "https://" + d.url); } catch { /* 下で断る */ }
    if (!u || !/^https?:$/.test(u.protocol) || !u.hostname.includes(".")) return { ok: false, error: "サイトのURLの形を確かめてください(なければ空のままで大丈夫です)。" };
    d.url = u.href;
  }
  if (d.message.length < 10) return { ok: false, error: "内容をもう少しくわしく書いてください(10文字以上)。" };
  if ((d.message.match(/https?:\/\//gi) || []).length > 5) return { ok: false, error: "本文のURLは5つまでにしてください。" };
  if (body.agree !== true) return { ok: false, error: "プライバシーポリシーへの同意にチェックを入れてください。" };
  return { ok: true, data: d };
}

// メールの件名と本文(Apps Script はこれをそのまま送る)
export function contactMail(d, when = new Date()) {
  const jst = new Date(when.getTime() + 9 * 3600 * 1000).toISOString().replace("T", " ").slice(0, 16);
  const subject = `【AIO対策ナビ】${d.kind}のお問い合わせ(${d.name}様)`.replace(/\n/g, " ").slice(0, 200);
  const body = [
    "AIO対策ナビ(https://aio.shiokonbu.com/contact/)のフォームから、お問い合わせが届きました。",
    "このメールに返信すると、お問い合わせした方に届きます。",
    "",
    `受付日時:${jst}(日本時間)`,
    `ご相談の種類:${d.kind}`,
    `お名前:${d.name}`,
    `会社名:${d.company || "(なし)"}`,
    `メールアドレス:${d.email}`,
    `サイトのURL:${d.url || "(なし)"}`,
    "",
    "―― 内容 ――",
    d.message,
  ].join("\n");
  return { subject, body, replyTo: d.email, name: d.name };
}

export async function handleContact(request, env, url, json, cors, deps = {}) {
  const hook = env.CONTACT_WEBHOOK;
  if (url.pathname === "/api/contact/status" && request.method === "GET") return json({ ready: Boolean(hook) }, 200, cors);
  if (url.pathname !== "/api/contact" || request.method !== "POST") return json({ error: "見つかりません" }, 404, cors);
  if (!cors["Access-Control-Allow-Origin"]) return json({ error: "このフォームは AIO対策ナビ のお問い合わせページから使ってください。" }, 403);
  if (!hook) return json({ error: "お問い合わせの受け付けを準備中です。" }, 503, cors);
  const limiter = env.CONTACT_LIMITER || env.LIMITER;
  if (limiter) {
    const ip = request.headers.get("CF-Connecting-IP") || "unknown";
    const { success } = await limiter.limit({ key: "contact:" + ip });
    if (!success) return json({ error: "送信が続いています。1分ほど待ってからお試しください。" }, 429, cors);
  }
  let body;
  try {
    const text = await request.text();
    if (text.length > 20000) throw new Error();
    body = JSON.parse(text);
  } catch {
    return json({ error: "送られた内容を読めませんでした。" }, 400, cors);
  }
  const v = validateContact(body, deps.now ? deps.now() : Date.now());
  if (!v.ok) return json({ error: v.error }, 400, cors);
  if (v.spam) return json({ ok: true }, 200, cors);
  const doFetch = deps.fetch || fetch;
  try {
    const res = await doFetch(hook, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(contactMail(v.data)),
      signal: AbortSignal.timeout(15000),
    });
    const out = await res.json().catch(() => ({}));
    if (!res.ok || out.ok !== true) throw new Error("webhook " + res.status);
  } catch (e) {
    console.log("contact: 送れませんでした", e && e.message);
    return json({ error: "ただいま送れませんでした。時間をおいて、もう一度お試しください。" }, 502, cors);
  }
  return json({ ok: true }, 200, cors);
}
