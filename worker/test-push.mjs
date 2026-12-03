// プッシュ通知の動作確認(ネットなし): node --import ./worker/test-hooks.mjs worker/test-push.mjs
import assert from "node:assert/strict";
import nodeCrypto from "node:crypto";
import { DatabaseSync } from "node:sqlite";
import { encryptPayload, makeVapidKeys, vapidHeader, validSubscription, parseFeed, newsMessage, sendPush, PushHub, b64u, unb64u, SITE } from "./src/push.js";

// ブラウザ側の鍵(本物のブラウザと同じ形)
const ua = nodeCrypto.createECDH("prime256v1");
ua.generateKeys();
const authSecret = nodeCrypto.randomBytes(16);
const sub = { endpoint: "https://fcm.googleapis.com/fcm/send/abc", p256dh: b64u(ua.getPublicKey()), auth: b64u(authSecret) };

// RFC 8291 の手順でブラウザ側として復号できるか
function decrypt(buf) {
  const salt = buf.subarray(0, 16), rs = buf.readUInt32BE(16), idlen = buf[20];
  const asPublic = buf.subarray(21, 21 + idlen), ct = buf.subarray(21 + idlen);
  assert.equal(rs, 4096);
  const shared = ua.computeSecret(asPublic);
  const h = (salt, ikm, info, len) => Buffer.from(nodeCrypto.hkdfSync("sha256", ikm, salt, info, len));
  const ikm = h(authSecret, shared, Buffer.concat([Buffer.from("WebPush: info\0"), ua.getPublicKey(), asPublic]), 32);
  const cek = h(salt, ikm, Buffer.from("Content-Encoding: aes128gcm\0"), 16);
  const nonce = h(salt, ikm, Buffer.from("Content-Encoding: nonce\0"), 12);
  const d = nodeCrypto.createDecipheriv("aes-128-gcm", cek, nonce);
  d.setAuthTag(ct.subarray(ct.length - 16));
  const pt = Buffer.concat([d.update(ct.subarray(0, ct.length - 16)), d.final()]);
  assert.equal(pt[pt.length - 1], 2);
  return pt.subarray(0, -1).toString();
}
const msg = JSON.stringify({ title: "テスト", body: "日本語の本文", url: SITE + "/news/" });
assert.equal(decrypt(Buffer.from(await encryptPayload(sub, msg))), msg);

// VAPID の署名が公開鍵で確かめられるか
const keys = await makeVapidKeys();
const hdr = await vapidHeader(sub.endpoint, keys);
const [, jwt, k] = hdr.match(/^vapid t=([^,]+), k=(.+)$/);
assert.equal(k, keys.publicKey);
const [h64, p64, s64] = jwt.split(".");
const claims = JSON.parse(Buffer.from(unb64u(p64)).toString());
assert.equal(claims.aud, "https://fcm.googleapis.com");
assert.ok(claims.sub.startsWith("https://") && claims.exp > Date.now() / 1000);
const pub = await crypto.subtle.importKey("raw", unb64u(keys.publicKey), { name: "ECDSA", namedCurve: "P-256" }, false, ["verify"]);
assert.ok(await crypto.subtle.verify({ name: "ECDSA", hash: "SHA-256" }, pub, unb64u(s64), new TextEncoder().encode(h64 + "." + p64)));

// 宛先の確認(知らないホスト・壊れた鍵は断る)
assert.ok(validSubscription({ endpoint: sub.endpoint, keys: { p256dh: sub.p256dh, auth: sub.auth } }));
assert.ok(validSubscription({ endpoint: "https://web.push.apple.com/QGx", keys: { p256dh: sub.p256dh, auth: sub.auth } }));
for (const bad of ["https://evil.example/x", "http://fcm.googleapis.com/x", "https://fcm.googleapis.com:8443/x", "https://127.0.0.1/x", "nope"])
  assert.equal(validSubscription({ endpoint: bad, keys: { p256dh: sub.p256dh, auth: sub.auth } }), null, bad);
assert.equal(validSubscription({ endpoint: sub.endpoint, keys: { p256dh: "AAAA", auth: sub.auth } }), null);

// RSS(ニュースだけ拾う)
const feed = (n) => `<rss><channel>${Array.from({ length: n }, (_, i) => `<item><title>記事${i} &amp; 速報</title><link>${SITE}/news/n${i}/</link><description>説明${i}</description></item>`).join("")}<item><title>ガイド</title><link>${SITE}/seo/x/</link></item></channel></rss>`;
assert.deepEqual(parseFeed(feed(2)).map((i) => i.title), ["記事0 & 速報", "記事1 & 速報"]);
assert.equal(newsMessage({ title: "a", description: "x".repeat(200), url: "u" }).body.length, 90);

// 送信の結果(410 は宛先を消す)
assert.equal(await sendPush(sub, { t: 1 }, keys, async () => new Response(null, { status: 201 })), "ok");
assert.equal(await sendPush(sub, { t: 1 }, keys, async () => new Response(null, { status: 410 })), "gone");
assert.equal(await sendPush(sub, { t: 1 }, keys, async () => { throw new Error("net"); }), "error");

// Durable Object の流れ(SQLite と保存領域を node で代用)
const db = new DatabaseSync(":memory:");
const kv = new Map();
let alarm = null;
const ctx = { storage: {
  sql: { exec: (q, ...a) => { const st = db.prepare(q); const rows = /^\s*select/i.test(q) ? st.all(...a) : (st.run(...a), []); return { one: () => rows[0], toArray: () => rows }; } },
  get: async (k) => kv.get(k), put: async (k, v) => { kv.set(k, structuredClone(v)); }, getAlarm: async () => alarm, setAlarm: async (t) => { alarm = t; },
} };
const hub = new PushHub(ctx, {});
assert.ok((await hub.publicKey()).length > 80);
assert.equal(await hub.publicKey(), await hub.publicKey()); // 鍵は1回だけ作る
for (let i = 0; i < 45; i++) await hub.subscribe({ endpoint: `https://fcm.googleapis.com/fcm/send/${String(i).padStart(3, "0")}`, p256dh: sub.p256dh, auth: sub.auth });
await hub.subscribe({ endpoint: "https://fcm.googleapis.com/fcm/send/000", p256dh: sub.p256dh, auth: sub.auth }); // 二重登録しない
assert.equal((await hub.stats()).subscribers, 45);

const feedFetch = (n) => async () => new Response(feed(n));
assert.equal((await hub.checkFeed(feedFetch(2))).first, true); // 初回は送らない
assert.equal(alarm, null);
assert.equal((await hub.checkFeed(feedFetch(2))).fresh, 0);
assert.equal((await hub.checkFeed(feedFetch(3))).fresh, 1); // 1本増えた
assert.ok(alarm);

const sent = [];
const realFetch = globalThis.fetch;
globalThis.fetch = async (u, init) => { sent.push(u); return new Response(null, { status: u.endsWith("/007") ? 410 : 201 }); };
alarm = null; await hub.alarm();
assert.equal(sent.length, 40); assert.ok(alarm); // 40件ずつ
alarm = null; await hub.alarm();
assert.equal(sent.length, 45); assert.equal(alarm, null); // 残り5件で終わり
assert.equal(new Set(sent).size, 45);
assert.equal((await hub.stats()).subscribers, 44); // 410 の宛先は消えた
assert.equal((await hub.stats()).queue, 0);
// 届いた中身はニュースの見出し
assert.equal(await hub.test("https://fcm.googleapis.com/fcm/send/001"), "ok");
assert.equal(await hub.test("https://fcm.googleapis.com/fcm/send/007"), "missing");
globalThis.fetch = realFetch;

console.log("push: ok");
