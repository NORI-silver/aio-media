// お問い合わせフォームの受け口の確認(ネットなし): node --import ./worker/test-hooks.mjs worker/test-contact.mjs
import assert from "node:assert/strict";
import worker from "./src/index.js";
import { validateContact, contactMail, handleContact } from "./src/contact.js";

const now = 1_800_000_000_000;
const good = { kind: "広告運用の代行", name: "山田 太郎", company: "山田商店", email: "taro@example.co.jp", url: "example.co.jp", message: "Google広告の運用をお願いしたいです。月の予算は30万円ほどです。", agree: true, website: "", t: now - 60_000 };

// 中身の確かめ
let v = validateContact(good, now);
assert.ok(v.ok && !v.spam);
assert.equal(v.data.url, "https://example.co.jp/");
assert.equal(validateContact({ ...good, website: "http://spam" }, now).spam, true);
assert.match(validateContact({ ...good, t: now - 1000 }, now).error, /早すぎ/);
assert.match(validateContact({ ...good, t: undefined }, now).error, /早すぎ/);
assert.match(validateContact({ ...good, kind: "なにか" }, now).error, /種類/);
assert.match(validateContact({ ...good, email: "taro@@example" }, now).error, /メールアドレス/);
assert.match(validateContact({ ...good, email: "a@b.com\nBcc: x@y.com" }, now).error, /メールアドレス/);
assert.match(validateContact({ ...good, name: "" }, now).error, /お名前/);
assert.match(validateContact({ ...good, message: "x".repeat(4001) }, now).error, /長すぎ/);
assert.match(validateContact({ ...good, message: "短い" }, now).error, /くわしく/);
assert.match(validateContact({ ...good, message: "見て https://a.com https://b.com https://c.com https://d.com https://e.com https://f.com" }, now).error, /URL/);
assert.match(validateContact({ ...good, url: "javascript:alert(1)" }, now).error, /URL/);
assert.match(validateContact({ ...good, agree: "yes" }, now).error, /同意/);
assert.equal(validateContact({ ...good, name: "山田\n太郎" }, now).data.name, "山田 太郎");

// メールの中身
const m = contactMail(v.data, new Date("2026-12-25T10:00:00Z"));
assert.equal(m.subject, "【AIO対策ナビ】広告運用の代行のお問い合わせ(山田 太郎様)");
assert.equal(m.replyTo, "taro@example.co.jp");
assert.match(m.body, /受付日時:2026-12-25 19:00/);
assert.match(m.body, /月の予算は30万円/);

// 受け口(Apps Script への受け渡しは偽物の fetch で確かめる)
const json = (o, s = 200, h = {}) => new Response(JSON.stringify(o), { status: s, headers: { "Content-Type": "application/json", ...h } });
const cors = { "Access-Control-Allow-Origin": "https://aio.shiokonbu.com" };
const req = (body, path = "/api/contact", method = "POST") => new Request("https://w.example" + path, { method, body: method === "POST" ? JSON.stringify(body) : undefined });
const sent = [];
const okFetch = async (u, init) => { sent.push({ u, body: JSON.parse(init.body) }); return json({ ok: true }); };
const env = { CONTACT_WEBHOOK: "https://script.google.com/macros/s/TEST/exec?key=k" };
const call = (r, e = env, c = cors, f = okFetch) => handleContact(r, e, new URL(r.url), json, c, { now: () => now, fetch: f });

let r = await call(req(null, "/api/contact/status", "GET"));
assert.deepEqual(await r.json(), { ready: true });
r = await call(req(null, "/api/contact/status", "GET"), {});
assert.deepEqual(await r.json(), { ready: false });
assert.equal((await call(req(good), {})).status, 503, "送り先がないあいだは準備中");
assert.equal((await call(req(good), env, {})).status, 403, "サイト以外からは断る");
r = await call(req(good));
assert.equal(r.status, 200);
assert.equal(sent.length, 1);
assert.equal(sent[0].u, env.CONTACT_WEBHOOK);
assert.equal(sent[0].body.replyTo, "taro@example.co.jp");
assert.equal((await call(req({ ...good, website: "x" }))).status, 200);
assert.equal(sent.length, 1, "ロボットの送信は渡さない");
assert.equal((await call(req({ ...good, email: "x" }))).status, 400);
assert.equal((await call(req(good), env, cors, async () => json({ ok: false }))).status, 502, "Apps Script が失敗したら知らせる");
assert.equal((await call(req(good), env, cors, async () => { throw new Error("net"); })).status, 502);
const limited = { ...env, CONTACT_LIMITER: { limit: async () => ({ success: false }) } };
assert.equal((await call(req(good), limited)).status, 429);

// Worker の入口からもつながっているか(CORS)
r = await worker.fetch(new Request("https://w.example/api/contact/status", { headers: { Origin: "https://aio.shiokonbu.com" } }), {}, {});
assert.equal(r.headers.get("Access-Control-Allow-Origin"), "https://aio.shiokonbu.com");
assert.deepEqual(await r.json(), { ready: false });
r = await worker.fetch(new Request("https://w.example/api/contact", { method: "POST", body: "{}", headers: { Origin: "https://evil.example" } }), env, {});
assert.equal(r.status, 403);

console.log("お問い合わせフォームの受け口:OK");
