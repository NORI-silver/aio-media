// ニュースのプッシュ通知(Web Push)。外部サービスなし・依存パッケージなし。
//
// しくみ
// - 読者がサイトの「通知を受け取る」を押すと、ブラウザが「宛先」(subscription)を作り、ここに登録する
// - 5分ごとの定期実行で https://aio.shiokonbu.com/news/feed.xml を読み、新しいニュース記事があれば全員に送る
// - 宛先と鍵(VAPID)は Durable Object「PushHub」の中(SQLite)にだけ保存する。鍵は最初に使うときに自動で作る
// - 宛先が無効(404/410)になったら消す。送信は40件ずつ(無料プランの1回あたりの外部アクセス上限50に収める)
//
// 暗号化は RFC 8291(aes128gcm)、送り主の証明は RFC 8292(VAPID)。WebCrypto だけで実装している。

import { DurableObject } from "cloudflare:workers";

export const SITE = "https://aio.shiokonbu.com";
export const NEWS_FEED = SITE + "/news/feed.xml";
const BATCH = 40;
const MAX_SUBS = 200_000;

// 宛先として受け付けるプッシュサービス(Chrome/Edge/Firefox/Safari)。それ以外のURLには送らない
const PUSH_HOSTS = [
  /^fcm\.googleapis\.com$/, /^android\.googleapis\.com$/,
  /^updates\.push\.services\.mozilla\.com$/, /^[a-z0-9-]+\.push\.services\.mozilla\.com$/,
  /^web\.push\.apple\.com$/, /^[a-z0-9-]+\.push\.apple\.com$/,
  /^[a-z0-9-]+\.notify\.windows\.com$/,
];

// ------------------------------------------------------------------ 小道具
const enc = new TextEncoder();
export const b64u = (buf) => {
  const b = new Uint8Array(buf);
  let s = "";
  for (let i = 0; i < b.length; i++) s += String.fromCharCode(b[i]);
  return btoa(s).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
};
export const unb64u = (str) => {
  const s = atob(String(str).replace(/-/g, "+").replace(/_/g, "/") + "===".slice((String(str).length + 3) % 4));
  const out = new Uint8Array(s.length);
  for (let i = 0; i < s.length; i++) out[i] = s.charCodeAt(i);
  return out;
};
const concat = (...parts) => {
  const out = new Uint8Array(parts.reduce((n, p) => n + p.length, 0));
  let o = 0;
  for (const p of parts) { out.set(p, o); o += p.length; }
  return out;
};
async function hkdf(salt, ikm, info, len) {
  const key = await crypto.subtle.importKey("raw", ikm, "HKDF", false, ["deriveBits"]);
  return new Uint8Array(await crypto.subtle.deriveBits({ name: "HKDF", hash: "SHA-256", salt, info }, key, len * 8));
}

// 登録を受け付けてよい宛先か(形と送り先のホスト)
export function validSubscription(sub) {
  if (!sub || typeof sub !== "object" || typeof sub.endpoint !== "string" || sub.endpoint.length > 1000) return null;
  let u;
  try { u = new URL(sub.endpoint); } catch { return null; }
  if (u.protocol !== "https:" || u.port || !PUSH_HOSTS.some((re) => re.test(u.hostname))) return null;
  const p256dh = sub.keys && sub.keys.p256dh, auth = sub.keys && sub.keys.auth;
  if (typeof p256dh !== "string" || typeof auth !== "string" || !/^[A-Za-z0-9_-]+=*$/.test(p256dh + auth)) return null;
  try {
    const pk = unb64u(p256dh), au = unb64u(auth);
    if (pk.length !== 65 || pk[0] !== 4 || au.length !== 16) return null;
  } catch { return null; }
  return { endpoint: u.href, p256dh, auth };
}

// ------------------------------------------------------------------ 暗号化(RFC 8291)
export async function encryptPayload(sub, plaintext) {
  const uaPublic = unb64u(sub.p256dh);
  const authSecret = unb64u(sub.auth);
  const local = await crypto.subtle.generateKey({ name: "ECDH", namedCurve: "P-256" }, true, ["deriveBits"]);
  const asPublic = new Uint8Array(await crypto.subtle.exportKey("raw", local.publicKey));
  const uaKey = await crypto.subtle.importKey("raw", uaPublic, { name: "ECDH", namedCurve: "P-256" }, false, []);
  const shared = new Uint8Array(await crypto.subtle.deriveBits({ name: "ECDH", public: uaKey }, local.privateKey, 256));
  const ikm = await hkdf(authSecret, shared, concat(enc.encode("WebPush: info\0"), uaPublic, asPublic), 32);
  const salt = crypto.getRandomValues(new Uint8Array(16));
  const cek = await hkdf(salt, ikm, enc.encode("Content-Encoding: aes128gcm\0"), 16);
  const nonce = await hkdf(salt, ikm, enc.encode("Content-Encoding: nonce\0"), 12);
  const key = await crypto.subtle.importKey("raw", cek, "AES-GCM", false, ["encrypt"]);
  const data = concat(enc.encode(plaintext), new Uint8Array([2])); // 2 = 最後のレコード
  const ct = new Uint8Array(await crypto.subtle.encrypt({ name: "AES-GCM", iv: nonce }, key, data));
  const header = new Uint8Array(21);
  header.set(salt, 0);
  new DataView(header.buffer).setUint32(16, 4096);
  header[20] = asPublic.length;
  return concat(header, asPublic, ct);
}

// ------------------------------------------------------------------ 送り主の証明(VAPID, RFC 8292)
export async function makeVapidKeys() {
  const kp = await crypto.subtle.generateKey({ name: "ECDSA", namedCurve: "P-256" }, true, ["sign", "verify"]);
  return {
    publicKey: b64u(await crypto.subtle.exportKey("raw", kp.publicKey)),
    privateJwk: await crypto.subtle.exportKey("jwk", kp.privateKey),
  };
}

export async function vapidHeader(endpoint, keys) {
  const aud = new URL(endpoint).origin;
  const head = b64u(enc.encode(JSON.stringify({ typ: "JWT", alg: "ES256" })));
  const body = b64u(enc.encode(JSON.stringify({ aud, exp: Math.floor(Date.now() / 1000) + 12 * 3600, sub: SITE + "/about/" })));
  const priv = await crypto.subtle.importKey("jwk", keys.privateJwk, { name: "ECDSA", namedCurve: "P-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign({ name: "ECDSA", hash: "SHA-256" }, priv, enc.encode(`${head}.${body}`));
  return `vapid t=${head}.${body}.${b64u(sig)}, k=${keys.publicKey}`;
}

// 1件送る。戻り値: "ok" | "gone"(宛先が無効) | "error"
export async function sendPush(sub, message, keys, fetchImpl = fetch) {
  const body = await encryptPayload(sub, JSON.stringify(message));
  try {
    const res = await fetchImpl(sub.endpoint, {
      method: "POST",
      headers: {
        Authorization: await vapidHeader(sub.endpoint, keys),
        "Content-Encoding": "aes128gcm",
        "Content-Type": "application/octet-stream",
        TTL: "86400",
        Urgency: "normal",
      },
      body,
    });
    if (res.status === 404 || res.status === 410) return "gone";
    return res.ok ? "ok" : "error";
  } catch {
    return "error";
  }
}

// ------------------------------------------------------------------ ニュースのRSSを読む
const unxml = (s) => s.replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, "$1").replace(/&lt;/g, "<").replace(/&gt;/g, ">")
  .replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, "&").trim();

export function parseFeed(xml) {
  const items = [];
  for (const m of String(xml).matchAll(/<item>([\s\S]*?)<\/item>/g)) {
    const tag = (t) => { const x = m[1].match(new RegExp(`<${t}>([\\s\\S]*?)</${t}>`)); return x ? unxml(x[1]) : ""; };
    const link = tag("link");
    if (link.startsWith(SITE + "/news/")) items.push({ title: tag("title"), url: link, description: tag("description") });
  }
  return items;
}

export function newsMessage(item) {
  const body = item.description.length > 90 ? item.description.slice(0, 89) + "…" : item.description;
  return { title: "【ニュース】" + item.title, body, url: item.url };
}

// ------------------------------------------------------------------ 宛先と送信の管理(Durable Object)
export class PushHub extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    this.sql = ctx.storage.sql;
    this.sql.exec("CREATE TABLE IF NOT EXISTS subs (endpoint TEXT PRIMARY KEY, p256dh TEXT NOT NULL, auth TEXT NOT NULL, created INTEGER NOT NULL)");
  }

  async keys() {
    let k = await this.ctx.storage.get("vapid");
    if (!k) {
      k = await makeVapidKeys();
      await this.ctx.storage.put("vapid", k);
    }
    return k;
  }

  async publicKey() {
    return (await this.keys()).publicKey;
  }

  async subscribe(sub) {
    const count = this.sql.exec("SELECT COUNT(*) AS n FROM subs").one().n;
    if (count >= MAX_SUBS) return false;
    this.sql.exec("INSERT INTO subs (endpoint, p256dh, auth, created) VALUES (?, ?, ?, ?) ON CONFLICT(endpoint) DO UPDATE SET p256dh = excluded.p256dh, auth = excluded.auth",
      sub.endpoint, sub.p256dh, sub.auth, Date.now());
    return true;
  }

  async unsubscribe(endpoint) {
    this.sql.exec("DELETE FROM subs WHERE endpoint = ?", endpoint);
  }

  // 登録ずみの宛先にだけテスト通知を送る(読者が「届くか試す」を押したとき)
  async test(endpoint) {
    const row = this.sql.exec("SELECT endpoint, p256dh, auth FROM subs WHERE endpoint = ?", endpoint).toArray()[0];
    if (!row) return "missing";
    const r = await sendPush(row, { title: "AIO対策ナビ:通知のテスト", body: "この通知が見えていれば準備OKです。新しいニュース記事が出たら、このようにお知らせします。", url: SITE + "/news/" }, await this.keys());
    if (r === "gone") this.unsubscribe(endpoint);
    return r;
  }

  async stats() {
    return { subscribers: this.sql.exec("SELECT COUNT(*) AS n FROM subs").one().n, queue: ((await this.ctx.storage.get("queue")) || []).length };
  }

  // 定期実行:新しいニュース記事があれば送信の列に入れる
  async checkFeed(fetchImpl = fetch) {
    const res = await fetchImpl(NEWS_FEED + "?t=" + Date.now(), { headers: { "User-Agent": "AIONewsPush/1.0 (+" + SITE + "/news/)" } });
    if (!res.ok) return { error: res.status };
    const items = parseFeed(await res.text());
    if (!items.length) return { items: 0 };
    const seen = await this.ctx.storage.get("seen");
    const all = items.map((i) => i.url);
    if (!seen) {
      // 初回は「今ある記事は送らない」ことだけ覚える
      await this.ctx.storage.put("seen", all);
      return { first: true, items: items.length };
    }
    const fresh = items.filter((i) => !seen.includes(i.url)).slice(0, 3).reverse(); // 古い順に、一度に3本まで
    await this.ctx.storage.put("seen", [...new Set([...all, ...seen])].slice(0, 300));
    if (!fresh.length) return { fresh: 0 };
    const queue = (await this.ctx.storage.get("queue")) || [];
    for (const i of fresh) queue.push({ message: newsMessage(i), after: "" });
    await this.ctx.storage.put("queue", queue);
    if (!(await this.ctx.storage.getAlarm())) await this.ctx.storage.setAlarm(Date.now() + 1000);
    return { fresh: fresh.length };
  }

  // 列の先頭の通知を40件ずつ送る。残りがあれば1秒後にまた呼ばれる
  async alarm() {
    const queue = (await this.ctx.storage.get("queue")) || [];
    if (!queue.length) return;
    const job = queue[0];
    const rows = this.sql.exec("SELECT endpoint, p256dh, auth FROM subs WHERE endpoint > ? ORDER BY endpoint LIMIT ?", job.after, BATCH).toArray();
    const keys = await this.keys();
    const results = await Promise.all(rows.map((r) => sendPush(r, job.message, keys)));
    rows.forEach((r, i) => { if (results[i] === "gone") this.sql.exec("DELETE FROM subs WHERE endpoint = ?", r.endpoint); });
    if (rows.length < BATCH) queue.shift();
    else job.after = rows[rows.length - 1].endpoint;
    await this.ctx.storage.put("queue", queue);
    if (queue.length) await this.ctx.storage.setAlarm(Date.now() + 1000);
  }
}

// ------------------------------------------------------------------ API(index.js から呼ぶ)
// GET  /api/push/key          → { publicKey }
// POST /api/push/subscribe    { endpoint, keys:{p256dh, auth} }
// POST /api/push/unsubscribe  { endpoint }
// POST /api/push/test         { endpoint } → 登録ずみならその宛先にだけテスト通知
export async function handlePush(request, env, url, json, cors) {
  if (!env.PUSH_HUB) return json({ error: "通知はまだ準備中です。" }, 503, cors);
  const hub = env.PUSH_HUB.get(env.PUSH_HUB.idFromName("news"));
  const path = url.pathname.slice("/api/push/".length);
  if (path === "key" && request.method === "GET") return json({ publicKey: await hub.publicKey() }, 200, cors);
  if (request.method !== "POST" || !["subscribe", "unsubscribe", "test"].includes(path)) return json({ error: "見つかりません" }, 404, cors);
  if (!cors["Access-Control-Allow-Origin"]) return json({ error: "このAPIは AIO対策ナビ から使ってください。" }, 403);
  if (env.LIMITER) {
    const ip = request.headers.get("CF-Connecting-IP") || "unknown";
    const { success } = await env.LIMITER.limit({ key: "push:" + ip });
    if (!success) return json({ error: "操作が多すぎます。1分ほど待ってからお試しください。" }, 429, cors);
  }
  let body;
  try {
    const text = await request.text();
    if (text.length > 4000) throw new Error();
    body = JSON.parse(text);
  } catch {
    return json({ error: "送られた内容を読めませんでした。" }, 400, cors);
  }
  if (path === "subscribe") {
    const sub = validSubscription(body);
    if (!sub) return json({ error: "このブラウザの通知の宛先を受け付けられませんでした。" }, 400, cors);
    if (!(await hub.subscribe(sub))) return json({ error: "ただいま登録を受け付けていません。" }, 503, cors);
    return json({ ok: true }, 200, cors);
  }
  let endpoint = "";
  try { endpoint = new URL(body.endpoint).href; } catch { /* 下で断る */ }
  if (!endpoint) return json({ error: "宛先がありません。" }, 400, cors);
  if (path === "unsubscribe") {
    await hub.unsubscribe(endpoint);
    return json({ ok: true }, 200, cors);
  }
  const r = await hub.test(endpoint);
  if (r === "ok") return json({ ok: true }, 200, cors);
  if (r === "missing" || r === "gone") return json({ error: "通知の登録が見つかりませんでした。もう一度「通知を受け取る」を押してください。", resubscribe: true }, 404, cors);
  return json({ error: "テスト通知を送れませんでした。少し待ってからお試しください。" }, 502, cors);
}
