/* My portfolio (account page): user's own holdings in users/{uid}/holdings, valued in the browser. */
(function () {
  var root = document.getElementById("portfolio"); if (!root) return;
  var $ = function (id) { return document.getElementById(id); };
  var KIND = { mf: ["Mutual funds", "#2563eb"], fd: ["Fixed deposits", "#0d9488"], bond: ["Bonds", "#b8862f"], policy: ["Insurance", "#7c3aed"], other: ["Other", "#64748b"] };
  var H = [], NAV = {}, tab = "all", editId = null, FB = null, col = null;
  function inr(n, dp) { if (n == null || isNaN(n)) return "–"; var s = n < 0 ? "−" : ""; n = Math.abs(n); return s + "₹" + n.toLocaleString("en-IN", { maximumFractionDigits: dp || 0, minimumFractionDigits: dp || 0 }); }
  function short(n) { var a = Math.abs(n), s = n < 0 ? "−" : ""; return a >= 1e7 ? s + "₹" + (a / 1e7).toFixed(2) + " Cr" : a >= 1e5 ? s + "₹" + (a / 1e5).toFixed(2) + " L" : inr(n); }
  function esc(t) { var d = document.createElement("div"); d.textContent = t == null ? "" : String(t); return d.innerHTML; }
  function fmtD(s) { var d = new Date(s); return isNaN(d) ? "" : d.toLocaleDateString("en-IN", { day: "2-digit", month: "short", year: "numeric" }); }
  function days(s) { return Math.round((new Date(s) - new Date(new Date().toDateString())) / 864e5); }

  function value(h) {
    if (h.kind === "mf") { var n = NAV[h.code]; return n ? { v: h.units * n.nav, i: h.invested || null, sub: (+h.units).toLocaleString("en-IN", { maximumFractionDigits: 3 }) + " units · NAV " + inr(n.nav, 2) + " on " + n.date } : { v: null, i: h.invested || null, sub: "Fetching NAV…" }; }
    if (h.kind === "fd") {
      var P = h.amount || 0, r = (h.rate || 0) / 100, st = new Date(h.start || Date.now()), end = h.maturity ? new Date(h.maturity) : null, now = new Date();
      var to = end && end < now ? end : now, t = Math.max(0, (to - st) / 3.15576e10), n = Math.floor(t * 4);
      var v = h.payout === "payout" ? P : P * Math.pow(1 + r / 4, n) * (1 + r * (t - n / 4));
      return { v: v, i: P, sub: (h.provider ? esc(h.provider) + " · " : "") + h.rate + "% · " + (end ? (end < now ? "matured " : "matures ") + fmtD(h.maturity) : "no maturity date") + (h.payout === "payout" ? " · interest paid out" : "") };
    }
    if (h.kind === "bond") return { v: (h.units || 0) * (h.face || 0) || null, i: h.invested || null, sub: (h.units || 0) + " units · " + (h.coupon ? h.coupon + "% coupon · " : "") + (h.maturity ? "matures " + fmtD(h.maturity) : "") + " · valued at face value" };
    if (h.kind === "policy") return { v: h.value || null, i: null, cover: h.cover || 0, sub: esc(h.ptype || "") + (h.provider ? " · " + esc(h.provider) : "") + (h.cover ? " · cover " + short(h.cover) : "") + (h.premium ? " · premium " + inr(h.premium) + "/yr" : "") + (h.renew ? " · renews " + fmtD(h.renew) : "") };
    return { v: h.value || h.invested || null, i: h.invested || null, sub: h.note ? esc(h.note) : "" };
  }

  function render() {
    var tot = 0, inv = 0, invForGain = 0, valForGain = 0, cover = 0, pols = 0, by = {}, due = [], latest = "";
    H.forEach(function (h) {
      var x = value(h); h._x = x;
      if (x.v != null) { tot += x.v; by[h.kind] = (by[h.kind] || 0) + x.v; }
      if (x.i != null) inv += x.i;
      if (x.v != null && x.i != null) { invForGain += x.i; valForGain += x.v; }
      if (h.kind === "policy") { pols++; cover += h.cover || 0; }
      if (h.kind === "mf" && NAV[h.code]) latest = NAV[h.code].date;
      [["maturity", "matures"], ["renew", "renewal due"]].forEach(function (k) { if (h[k[0]]) { var d = days(h[k[0]]); if (d >= -7 && d <= 60) due.push([d, h, k[1], h[k[0]]]); } });
    });
    var g = valForGain - invForGain;
    $("pf-val").textContent = short(tot); $("pf-inv").textContent = short(inv);
    $("pf-gain").textContent = (g >= 0 ? "+" : "") + short(g); $("pf-gain").className = g >= 0 ? "pf-up" : "pf-dn";
    $("pf-gainp").textContent = invForGain ? (g >= 0 ? "▲ " : "▼ ") + Math.abs(g / invForGain * 100).toFixed(2) + "%" : "";
    $("pf-cover").textContent = short(cover); $("pf-pols").textContent = pols ? pols + (pols === 1 ? " policy" : " policies") : "";
    $("pf-asof").textContent = latest ? "NAV as of " + latest : "";
    var ks = Object.keys(by).filter(function (k) { return by[k] > 0; });
    $("pf-alloc").hidden = !ks.length;
    $("pf-bar").innerHTML = ks.map(function (k) { return '<span style="width:' + (by[k] / tot * 100) + "%;background:" + KIND[k][1] + '" title="' + KIND[k][0] + '"></span>'; }).join("");
    $("pf-legend").innerHTML = ks.map(function (k) { return '<span><i style="background:' + KIND[k][1] + '"></i>' + KIND[k][0] + " <b>" + (by[k] / tot * 100).toFixed(0) + "%</b> · " + short(by[k]) + "</span>"; }).join("");
    due.sort(function (a, b) { return a[0] - b[0]; });
    $("pf-due").hidden = !due.length;
    $("pf-due").innerHTML = "<b>⏰ Coming up</b>" + due.map(function (d) { return "<span>" + esc(d[1].name) + " " + d[2] + " " + (d[0] < 0 ? "on " + fmtD(d[3]) : d[0] === 0 ? "today" : "in " + d[0] + (d[0] === 1 ? " day" : " days")) + "</span>"; }).join("");
    var counts = { all: H.length }; H.forEach(function (h) { counts[h.kind] = (counts[h.kind] || 0) + 1; });
    $("pf-tabs").innerHTML = [["all", "All"]].concat(Object.keys(KIND).map(function (k) { return [k, KIND[k][0]]; })).filter(function (t) { return t[0] === "all" || counts[t[0]]; })
      .map(function (t) { return '<button type="button" role="tab" data-t="' + t[0] + '" class="' + (tab === t[0] ? "is-on" : "") + '">' + t[1] + " <small>" + (counts[t[0]] || 0) + "</small></button>"; }).join("");
    var rows = H.filter(function (h) { return tab === "all" || h.kind === tab; }).sort(function (a, b) { return (b._x.v || 0) - (a._x.v || 0); });
    $("pf-list").innerHTML = rows.length ? rows.map(function (h) {
      var x = h._x, gn = x.v != null && x.i != null ? x.v - x.i : null;
      return '<div class="pf-row" style="--c:' + KIND[h.kind][1] + '"><div class="pf-ic">' + { mf: "📈", fd: "🏦", bond: "📜", policy: "🛡️", other: "💼" }[h.kind] + '</div><div class="pf-nm"><b>' + esc(h.name) + "</b><small>" + x.sub + "</small></div>" +
        '<div class="pf-amt"><b>' + (x.v != null ? inr(x.v) : h.kind === "policy" ? "Cover " + short(h.cover || 0) : "–") + "</b>" + (gn != null ? '<small class="' + (gn >= 0 ? "pf-up" : "pf-dn") + '">' + (gn >= 0 ? "+" : "") + inr(gn) + (x.i ? " (" + (gn / x.i * 100).toFixed(1) + "%)" : "") + "</small>" : x.i != null ? "<small>Invested " + inr(x.i) + "</small>" : "") + "</div>" +
        '<div class="pf-act"><button type="button" class="link-btn" data-edit="' + h.id + '">Edit</button><button type="button" class="link-btn pf-del" data-del="' + h.id + '">Remove</button></div></div>';
    }).join("") : '<p class="pf-empty">Nothing added yet. Tap <b>+ Add investment</b> to start with a mutual fund, FD, bond or insurance policy.</p>';
  }

  function loadNavs() {
    var codes = H.filter(function (h) { return h.kind === "mf" && h.code && !NAV[h.code]; }).map(function (h) { return h.code; });
    codes.filter(function (c, i) { return codes.indexOf(c) === i; }).forEach(function (c) {
      fetch("https://api.mfapi.in/mf/" + c + "/latest?d=" + new Date().toISOString().slice(0, 10)).then(function (r) { return r.json(); })
        .then(function (j) { var d = (j.data || [])[0]; if (d) { NAV[c] = { nav: +d.nav, date: d.date }; render(); } }).catch(function () {});
    });
  }

  /* modal + form */
  var modal = $("pf-modal"), form = $("pf-form"), kind = "mf";
  function setKind(k) {
    kind = k;
    document.querySelectorAll("#pf-kinds button").forEach(function (b) { b.classList.toggle("is-on", b.dataset.k === k); });
    form.querySelectorAll("[data-for]").forEach(function (el) { el.hidden = el.dataset.for.split(" ").indexOf(k) < 0; });
    form.querySelectorAll(".form-row").forEach(function (r) { r.hidden = !r.querySelector("[data-for]:not([hidden])"); });
  }
  function open(h) {
    editId = h ? h.id : null; form.reset(); $("pf-hits").innerHTML = ""; $("pf-msg").textContent = ""; $("pf-q").value = "";
    $("pf-mt").textContent = h ? "Edit " + h.name : "Add investment";
    $("pf-kinds").hidden = !!h;
    setKind(h ? h.kind : "mf");
    if (h) Object.keys(h).forEach(function (k) { if (form.elements[k] && typeof h[k] !== "object") form.elements[k].value = h[k]; });
    modal.hidden = false;
  }
  $("pf-add-btn").addEventListener("click", function () { open(null); });
  document.querySelectorAll("#pf-kinds button").forEach(function (b) { b.addEventListener("click", function () { setKind(b.dataset.k); }); });
  modal.addEventListener("click", function (e) { if (e.target === modal || e.target.closest("[data-close]")) modal.hidden = true; });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") modal.hidden = true; });
  var t;
  $("pf-q").addEventListener("input", function () {
    clearTimeout(t); var q = this.value.trim(); if (q.length < 3) { $("pf-hits").innerHTML = ""; return; }
    t = setTimeout(function () {
      fetch("https://api.mfapi.in/mf/search?q=" + encodeURIComponent(q)).then(function (r) { return r.json(); }).then(function (a) {
        a = a.filter(function (x) { return /growth/i.test(x.schemeName) && !/idcw|dividend|bonus|payout|segregated/i.test(x.schemeName); }).slice(0, 8);
        $("pf-hits").innerHTML = a.length ? a.map(function (x) { return '<button type="button" data-code="' + x.schemeCode + '">' + esc(x.schemeName) + "</button>"; }).join("") : '<p class="small-note">No match. Try fewer words.</p>';
      }).catch(function () { $("pf-hits").innerHTML = '<p class="small-note">Fund search is unavailable right now.</p>'; });
    }, 300);
  });
  $("pf-hits").addEventListener("click", function (e) {
    var b = e.target.closest("[data-code]"); if (!b) return;
    form.elements.code.value = b.dataset.code; form.elements.name.value = b.textContent.slice(0, 120); $("pf-hits").innerHTML = ""; $("pf-q").value = b.textContent;
  });
  document.addEventListener("click", function (e) {
    var ed = e.target.closest("[data-edit]"), dl = e.target.closest("[data-del]");
    if (ed) open(H.filter(function (h) { return h.id === ed.dataset.edit; })[0]);
    if (dl && FB) {
      var h = H.filter(function (x) { return x.id === dl.dataset.del; })[0];
      if (dl.dataset.sure) FB.FS.deleteDoc(FB.FS.doc(col, dl.dataset.del)).catch(function () { dl.textContent = "Couldn't remove"; });
      else { dl.dataset.sure = "1"; dl.textContent = "Tap again to remove " + (h ? h.name.slice(0, 20) : ""); setTimeout(function () { delete dl.dataset.sure; dl.textContent = "Remove"; }, 4000); }
    }
    var tb = e.target.closest("#pf-tabs [data-t]"); if (tb) { tab = tb.dataset.t; render(); }
  });
  var NUM = ["code", "units", "invested", "amount", "rate", "face", "coupon", "cover", "premium", "value"], STR = ["name", "note", "provider", "start", "maturity", "payout", "ptype", "renew"];
  form.addEventListener("submit", function (e) {
    e.preventDefault(); if (!FB) return;
    var rec = { kind: kind }, msg = $("pf-msg");
    form.querySelectorAll("[data-for]").forEach(function (w) {
      if (w.hidden) return;
      w.querySelectorAll("input,select").forEach(function (el) {
        var n = el.name; if (!n) return; var v = el.value.trim(); if (!v) return;
        if (NUM.indexOf(n) >= 0) { var x = Number(v); if (x > 0) rec[n] = x; } else if (STR.indexOf(n) >= 0) rec[n] = v;
      });
    });
    if (kind === "mf" && form.elements.code.value) rec.code = Number(form.elements.code.value);
    var need = { mf: rec.code && rec.units ? "" : "Pick a fund from the search and enter your units.", fd: rec.amount && rec.rate ? "" : "Enter the deposit amount and interest rate.",
      bond: rec.units && rec.face ? "" : "Enter units and face value.", policy: rec.provider || rec.cover ? "" : "Enter the insurer or the cover amount.", other: rec.value || rec.invested ? "" : "Enter the amount invested or current value." }[kind];
    if (!rec.name) need = "Enter a name.";
    if (need) { msg.textContent = need; return; }
    rec.updatedAt = FB.FS.serverTimestamp();
    $("pf-save").disabled = true; msg.textContent = "Saving…";
    var p = editId ? FB.FS.setDoc(FB.FS.doc(col, editId), Object.assign(rec, { createdAt: (H.filter(function (h) { return h.id === editId; })[0] || {}).createdAt || FB.FS.serverTimestamp() }))
      : FB.FS.addDoc(col, Object.assign(rec, { createdAt: FB.FS.serverTimestamp() }));
    p.then(function () { modal.hidden = true; }).catch(function () { msg.textContent = "Couldn't save. Please check the values and try again."; }).finally(function () { $("pf-save").disabled = false; });
  });

  function start(fb) {
    if (!fb || !fb.user || FB) return; FB = fb;
    col = fb.FS.collection(fb.db, "users", fb.user.uid, "holdings");
    fb.FS.onSnapshot(col, function (snap) {
      H = snap.docs.map(function (d) { return Object.assign({ id: d.id }, d.data()); }); render(); loadNavs();
    }, function () { $("pf-list").innerHTML = '<p class="pf-empty">Your portfolio could not be loaded. Please refresh.</p>'; });
  }
  document.addEventListener("kw:auth", function (e) { start(e.detail); });
  if (window.kwFB) start(window.kwFB);
  render();
})();
