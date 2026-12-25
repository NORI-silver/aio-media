/* AIO対策ナビ:お問い合わせフォーム(/contact/ の <form id="contact-form" data-api="...">)
   しくみ:入力を診断ツールと同じ Cloudflare Workers(worker/src/contact.js)の /api/contact に送り、
   そこから運営者のメールに届く。送り先のアドレスはページに出さない。入力した内容はブラウザにもサーバーにも残さない。 */
(function () {
  var form = document.getElementById("contact-form");
  if (!form) return;
  var api = form.getAttribute("data-api");
  var status = document.getElementById("cf-status");
  var btn = form.querySelector("button[type=submit]");
  var opened = Date.now();
  var busy = false;

  function ga(name, params) { try { if (window.gtag) gtag("event", name, params || {}); } catch (e) {} }
  function say(text, kind) { status.textContent = text; status.className = "cf-status" + (kind ? " cf-" + kind : ""); }
  function val(n) { var el = form.elements[n]; return el ? String(el.value || "").trim() : ""; }

  // 受け付けの準備ができているか(送り先がまだのあいだは送れないことを先に知らせる)
  fetch(api + "/api/contact/status").then(function (r) { return r.json(); }).then(function (j) {
    if (!j.ready) { btn.disabled = true; say("お問い合わせの受け付けを準備中です。もうしばらくお待ちください。", "err"); }
  }).catch(function () {});

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (busy) return;
    var miss = [];
    if (!val("kind")) miss.push("ご相談の種類");
    if (!val("name")) miss.push("お名前");
    if (!val("email")) miss.push("メールアドレス");
    if (!val("message")) miss.push("お問い合わせの内容");
    if (miss.length) { say(miss.join("・") + "を入れてください。", "err"); return; }
    if (form.elements.email.validity && !form.elements.email.validity.valid) { say("メールアドレスの形を確かめてください。", "err"); return; }
    if (!form.elements.agree.checked) { say("プライバシーポリシーへの同意にチェックを入れてください。", "err"); return; }
    busy = true; btn.disabled = true; say("送っています…");
    var body = { kind: val("kind"), name: val("name"), company: val("company"), email: val("email"), url: val("url"),
      message: val("message"), website: val("website"), agree: true, t: opened };
    fetch(api + "/api/contact", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok) throw new Error(j.error || "送れませんでした。"); return j; }); })
      .then(function () {
        ga("contact_submit", { kind: body.kind });
        form.innerHTML = '<div class="cf-done"><p class="push-ok">✓ 送りました。ありがとうございます。</p>' +
          '<p>内容を確かめて、入力いただいたメールアドレスにお返事します。数日たっても届かないときは、迷惑メールのフォルダもご確認ください。</p></div>';
        form.scrollIntoView({ block: "center" });
      })
      .catch(function (err) {
        say((err && err.message) || "送れませんでした。時間をおいて、もう一度お試しください。", "err");
        busy = false; btn.disabled = false;
      });
  });
})();
