/* AIO対策ナビ:ニュースのプッシュ通知ボタン(<div class="push-box" data-api="..."> に中身を入れる)
   しくみ:ブラウザの通知の宛先を診断ツールと同じ Cloudflare Workers(worker/src/push.js)に登録する。
   新しいニュース記事が出ると、そこから通知が届く。名前やメールアドレスは集めない。 */
(function () {
  var boxes = document.querySelectorAll(".push-box[data-api]");
  if (!boxes.length) return;
  var api = boxes[0].getAttribute("data-api");
  var ua = navigator.userAgent;
  var ios = /iPad|iPhone|iPod/.test(ua) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
  var standalone = navigator.standalone === true || (window.matchMedia && matchMedia("(display-mode: standalone)").matches);
  var supported = "serviceWorker" in navigator && "PushManager" in window && "Notification" in window;
  var busy = false;

  function ga(name) { try { if (window.gtag) gtag("event", name); } catch (e) {} }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  function render(state, note) {
    var html = '<p class="push-h">🔔 新しいニュースを通知で受け取る</p>';
    if (state === "on") {
      html += '<p class="push-ok">✓ 通知を受け取る設定になっています</p>' +
        '<p class="push-p">新しいニュース記事が出たときだけ届きます(多くて1日1〜2回)。</p>' +
        '<p class="push-act"><button type="button" class="push-btn push-sub" data-do="test">届くか試す</button>' +
        '<button type="button" class="push-link" data-do="off">通知をやめる</button></p>';
    } else if (state === "ios") {
      html += '<p class="push-p">iPhone・iPad では、このサイトを<strong>ホーム画面に追加</strong>すると通知を受け取れます(iOS 16.4 以降)。</p>' +
        '<ol class="push-steps"><li>Safari の下にある <strong>共有ボタン</strong>(□に↑のマーク)を押す</li>' +
        '<li><strong>「ホーム画面に追加」</strong>を押す</li><li>ホーム画面にできた「AIO対策ナビ」から開き、このページで<strong>「通知を受け取る」</strong>を押す</li></ol>';
    } else if (state === "denied") {
      html += '<p class="push-p">このブラウザでは通知が<strong>ブロック</strong>されています。アドレスバーの左にある鍵(またはサイト設定)のマークから「通知」を「許可」に変えて、ページを開き直してください。</p>';
    } else if (state === "unsupported") {
      html += '<p class="push-p">このブラウザは通知に対応していません。Chrome・Edge・Firefox・Safari で開くか、<a href="/news/feed.xml">ニュースのRSS</a>を読みこみアプリに登録してください。</p>';
    } else {
      html += '<p class="push-p">新しいニュース記事(Google のアップデートやAI検索の新機能など)が出たときに、スマホやパソコンにお知らせが届きます。登録は無料で、名前やメールアドレスは不要。いつでもやめられます。</p>' +
        '<p class="push-act"><button type="button" class="push-btn" data-do="on">通知を受け取る</button></p>';
    }
    if (note) html += '<p class="push-note" role="status">' + esc(note) + "</p>";
    for (var i = 0; i < boxes.length; i++) boxes[i].innerHTML = html;
  }

  function post(path, body) {
    return fetch(api + "/api/push/" + path, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok) { var e = new Error(j.error || "エラー"); e.data = j; throw e; } return j; }); });
  }
  function keyBytes(b64) {
    var s = atob(b64.replace(/-/g, "+").replace(/_/g, "/") + "===".slice((b64.length + 3) % 4));
    var a = new Uint8Array(s.length);
    for (var i = 0; i < s.length; i++) a[i] = s.charCodeAt(i);
    return a;
  }
  function reg() { return navigator.serviceWorker.register("/sw.js").then(function () { return navigator.serviceWorker.ready; }); }

  function turnOn() {
    return Notification.requestPermission().then(function (p) {
      if (p !== "granted") { render(p === "denied" ? "denied" : "off", p === "denied" ? "" : "通知の許可がまだです。もう一度押して「許可」を選んでください。"); return; }
      return Promise.all([reg(), fetch(api + "/api/push/key").then(function (r) { return r.json(); })]).then(function (x) {
        var sw = x[0], key = x[1].publicKey;
        return sw.pushManager.getSubscription().then(function (old) {
          // 鍵が変わっていたら作り直す
          if (old && old.options && old.options.applicationServerKey) {
            var a = new Uint8Array(old.options.applicationServerKey), b = keyBytes(key), same = a.length === b.length;
            for (var i = 0; same && i < a.length; i++) same = a[i] === b[i];
            if (same) return old;
            return old.unsubscribe().then(function () { return null; });
          }
          return old;
        }).then(function (s) {
          if (s) return s;
          // 通知サーバーにつながらないとき、ずっと待たないように20秒で区切る
          return Promise.race([sw.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: keyBytes(key) }),
            new Promise(function (_, ng) { setTimeout(function () { ng(new Error("通知サーバーにつながりませんでした。")); }, 20000); })]);
        });
      }).then(function (s) { return post("subscribe", s.toJSON()); }).then(function () {
        ga("push_subscribe");
        render("on", "登録しました。「届くか試す」で通知が出るか確かめられます。");
      });
    });
  }
  function current() { return navigator.serviceWorker.getRegistration("/").then(function (r) { return r ? r.pushManager.getSubscription() : null; }); }
  function turnOff() {
    return current().then(function (s) {
      if (!s) return;
      return post("unsubscribe", { endpoint: s.endpoint }).catch(function () {}).then(function () { return s.unsubscribe(); });
    }).then(function () { ga("push_unsubscribe"); render("off", "通知をやめました。"); });
  }
  function test() {
    return current().then(function (s) {
      if (!s) { render("off"); return; }
      return post("test", { endpoint: s.endpoint }).then(function () {
        render("on", "テスト通知を送りました。数秒〜1分ほどで届きます。届かないときは、端末の「おやすみモード」や通知の設定を確かめてください。");
      });
    });
  }

  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest(".push-box [data-do]");
    if (!b || busy) return;
    busy = true;
    b.disabled = true;
    var act = b.getAttribute("data-do");
    (act === "on" ? turnOn() : act === "off" ? turnOff() : test()).catch(function (err) {
      if (err && err.data && err.data.resubscribe) { render("off", err.message); return; }
      return current().then(function (s) { render(s ? "on" : "off", (err && err.message && /[ぁ-ん]/.test(err.message) ? err.message : "うまくいきませんでした。") + "少し待ってからもう一度お試しください。"); });
    }).then(function () { busy = false; });
  });

  if (!supported) { render(ios && !standalone ? "ios" : "unsupported"); return; }
  if (Notification.permission === "denied") { render("denied"); return; }
  current().then(function (s) { render(s && Notification.permission === "granted" ? "on" : "off"); }).catch(function () { render("off"); });
})();
