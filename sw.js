// AIO対策ナビ:ニュースのプッシュ通知を表示する(tools/build.py が作る。直接直さない)
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (e) => e.waitUntil(self.clients.claim()));
self.addEventListener("push", (e) => {
  let d = {};
  try { d = e.data ? e.data.json() : {}; } catch (_) { d = { body: e.data && e.data.text() }; }
  e.waitUntil(self.registration.showNotification(d.title || "AIO対策ナビ", {
    body: d.body || "新しいニュースがあります",
    icon: "/assets/icon-192.png",
    badge: "/assets/icon-192.png",
    tag: d.url || "aio-news",
    data: { url: d.url || "/news/" },
  }));
});
self.addEventListener("notificationclick", (e) => {
  e.notification.close();
  const url = new URL((e.notification.data && e.notification.data.url) || "/news/", self.location.origin);
  url.searchParams.set("utm_source", "push");
  url.searchParams.set("utm_medium", "notification");
  e.waitUntil(self.clients.matchAll({ type: "window", includeUncontrolled: true }).then((list) => {
    for (const c of list) if (c.url.split("?")[0] === url.href.split("?")[0] && "focus" in c) return c.focus();
    return self.clients.openWindow(url.href);
  }));
});
