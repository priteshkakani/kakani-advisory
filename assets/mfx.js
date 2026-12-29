/* Mutual fund explorer: live NAVs from mfapi.in (AMFI data), returns computed here. */
(function () {
  var list = document.getElementById("mfx-list");
  if (!list) return;
  var API = "https://api.mfapi.in/mf/";
  var count = document.querySelector(".mfx-count"), res = document.getElementById("mfx-results");
  var sortSel = document.getElementById("mfx-sort"), q = document.getElementById("mfx-q");
  var tray = document.querySelector(".mfx-tray"), modal = document.querySelector(".mfx-modal");
  var funds = list.dataset.funds.split(",").map(function (s) { var p = s.split(":"); return { code: p[0], cat: p[1] }; });
  var cat = list.dataset.cat || "";
  var h = decodeURIComponent((location.hash.match(/cat=([^&]+)/) || [])[1] || "");
  if (h) cat = h;
  var data = {}, picked = [];

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function d(s) { var p = s.split("-"); return new Date(+p[2], +p[1] - 1, +p[0]); }
  function navAt(arr, years) {
    var t = d(arr[0].date); t.setFullYear(t.getFullYear() - years);
    for (var i = 0; i < arr.length; i++) if (d(arr[i].date) <= t) return +arr[i].nav;
    return null;
  }
  function calc(j) {
    var a = j.data || [], now = a.length ? +a[0].nav : null, r = {};
    [1, 3, 5].forEach(function (y) { var o = a.length ? navAt(a, y) : null; r["r" + y] = o ? (y === 1 ? now / o - 1 : Math.pow(now / o, 1 / y) - 1) * 100 : null; });
    var hi52 = null, t = a.length ? d(a[0].date) : null;
    if (t) { t.setFullYear(t.getFullYear() - 1); a.forEach(function (x) { if (d(x.date) >= t) hi52 = Math.max(hi52 || 0, +x.nav); }); }
    var m = j.meta || {};
    return { name: m.scheme_name || "", house: m.fund_house || "", mcat: (m.scheme_category || "").replace(/^(Equity|Debt|Hybrid|Other) Scheme - /, ""), nav: now, date: a.length ? a[0].date : "", hi52: hi52, r1: r.r1, r3: r.r3, r5: r.r5 };
  }
  function pct(v) { return v == null ? "–" : '<b class="' + (v >= 0 ? "up" : "dn") + '">' + (v >= 0 ? "▲ " : "▼ ") + Math.abs(v).toFixed(2) + "%</b>"; }
  function inr(v) { return v == null ? "–" : "₹" + (+v).toLocaleString("en-IN", { maximumFractionDigits: 2, minimumFractionDigits: 2 }); }
  function card(code, f, c) {
    var on = picked.indexOf(code) >= 0;
    return '<article class="mfx-card" data-code="' + code + '" data-cat="' + esc(c || "") + '">' +
      '<div class="mfx-top"><span class="mfx-logo" aria-hidden="true">' + esc((f.house || f.name).slice(0, 1)) + '</span><div><h3>' + esc(f.name) + '</h3><p class="small-note">' + esc(f.house) + (f.mcat ? " · " + esc(f.mcat) : "") + "</p></div></div>" +
      '<dl class="mfx-stats"><div><dt>Current NAV</dt><dd>' + inr(f.nav) + '<small>' + esc(f.date) + '</small></dd></div><div><dt>52-week high</dt><dd>' + inr(f.hi52) + '</dd></div>' +
      '<div class="mfx-r"><dt>1Y return</dt><dd>' + pct(f.r1) + '</dd></div><div class="mfx-r"><dt>3Y return (p.a.)</dt><dd>' + pct(f.r3) + '</dd></div><div class="mfx-r"><dt>5Y return (p.a.)</dt><dd>' + pct(f.r5) + "</dd></div></dl>" +
      '<div class="mfx-act"><label class="hp-cmp"><input type="checkbox" class="mfx-pick"' + (on ? " checked" : "") + "> Add to compare</label>" +
      '<a class="btn btn-primary btn-sm" href="/services/mutual-funds/?fund=' + encodeURIComponent(f.name) + '#apply">Invest now ›</a></div></article>';
  }
  var KEY = "kw-mfx-v1", TTL = 6 * 3600 * 1000, store = {};
  try { store = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { store = {}; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(store)); } catch (e) { /* storage full or blocked */ } }
  function load(code) {
    if (data[code]) return Promise.resolve(data[code]);
    var c = store[code];
    if (c && Date.now() - c.t < TTL) { data[code] = c.f; return Promise.resolve(c.f); }
    return fetch(API + code + "?d=" + new Date().toISOString().slice(0, 10)).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(function (j) {
      data[code] = calc(j); store[code] = { t: Date.now(), f: data[code] }; save(); return data[code];
    });
  }
  function render() {
    var rows = funds.filter(function (f) { return !cat || f.cat === cat; }).filter(function (f) { return data[f.code]; });
    var k = sortSel.value;
    if (k === "name") rows.sort(function (a, b) { return data[a.code].name.localeCompare(data[b.code].name); });
    else if (k) rows.sort(function (a, b) { return (data[b.code][k] == null ? -999 : data[b.code][k]) - (data[a.code][k] == null ? -999 : data[a.code][k]); });
    list.innerHTML = rows.map(function (f) { return card(f.code, data[f.code], f.cat); }).join("");
    var asOf = rows.length ? data[rows[0].code].date : "";
    count.textContent = "Showing " + rows.length + " funds" + (cat ? " in " + cat : "") + (asOf ? " · NAV as of " + asOf : "");
    document.querySelectorAll(".mfx-chip").forEach(function (b) { b.classList.toggle("is-on", b.dataset.cat === cat); });
  }
  function get(code, tries) {
    return load(code).catch(function () { return tries > 0 ? new Promise(function (r) { setTimeout(r, 1500 * (4 - tries)); }).then(function () { return get(code, tries - 1); }) : null; });
  }
  var queue = funds.slice(), done = 0;
  function worker() {
    var f = queue.shift();
    if (!f) return Promise.resolve();
    return get(f.code, 3).then(function () { done++; if (done % 4 === 0) render(); return worker(); });
  }
  function run() { queue = funds.filter(function (f) { return !data[f.code]; }); done = 0; return Promise.all([worker(), worker(), worker()]).then(function () {
    if (!Object.keys(data).length) { count.textContent = "Live NAVs could not be loaded right now. Please try again later or see amfiindia.com."; return; }
    render();
    var miss = funds.filter(function (f) { return !data[f.code] && (!cat || f.cat === cat); }).length;
    if (miss) { count.innerHTML += ' · ' + miss + ' could not load right now. <button type="button" class="link-btn mfx-retry">Retry</button>'; }
  }); }
  run();
  count.addEventListener("click", function (e) { if (e.target.classList.contains("mfx-retry")) { count.textContent = "Loading…"; run(); } });
  document.querySelectorAll(".mfx-chip").forEach(function (b) { b.addEventListener("click", function () { cat = b.dataset.cat; render(); }); });
  sortSel.addEventListener("change", render);

  var timer;
  q.addEventListener("input", function () {
    clearTimeout(timer);
    var v = q.value.trim();
    if (v.length < 3) { res.hidden = true; res.innerHTML = ""; return; }
    timer = setTimeout(function () {
      fetch(API + "search?q=" + encodeURIComponent(v)).then(function (r) { return r.json(); }).then(function (a) {
        a = a.filter(function (x) { return /regular/i.test(x.schemeName) && /growth/i.test(x.schemeName) && !/idcw|dividend|bonus|payout|segregated/i.test(x.schemeName); }).slice(0, 6);
        if (!a.length) { res.hidden = false; res.innerHTML = '<p class="small-note">No Regular-plan Growth option found for “' + esc(v) + '”.</p>'; return; }
        return Promise.all(a.map(function (x) { return load(x.schemeCode).catch(function () { return null; }); })).then(function () {
          res.hidden = false;
          res.innerHTML = '<p class="mfx-rh">Search results</p>' + a.filter(function (x) { return data[x.schemeCode]; }).map(function (x) { return card(String(x.schemeCode), data[x.schemeCode], ""); }).join("");
        });
      }).catch(function () { res.hidden = false; res.innerHTML = '<p class="small-note">Search is unavailable right now.</p>'; });
    }, 350);
  });

  function syncTray() {
    tray.hidden = !picked.length;
    tray.querySelector(".hp-tray-items").innerHTML = picked.map(function (c) { return '<span class="hp-chip">' + esc(data[c].name.replace(/ - Regular.*$/i, "")) + ' <button type="button" data-x="' + c + '" aria-label="Remove">×</button></span>'; }).join("") + (picked.length < 3 ? '<span class="hp-chip hp-chip-empty">Add ' + (3 - picked.length) + " more</span>" : "");
    tray.querySelector(".mfx-go").disabled = picked.length < 2;
    document.querySelectorAll(".mfx-card").forEach(function (el) { el.querySelector(".mfx-pick").checked = picked.indexOf(el.dataset.code) >= 0; });
  }
  document.addEventListener("change", function (e) {
    if (!e.target.classList.contains("mfx-pick")) return;
    var c = e.target.closest(".mfx-card").dataset.code, i = picked.indexOf(c);
    if (e.target.checked && i < 0) { if (picked.length >= 3) { e.target.checked = false; alertBox(); return; } picked.push(c); }
    if (!e.target.checked && i >= 0) picked.splice(i, 1);
    syncTray();
  });
  function alertBox() { count.textContent = "You can compare up to 3 funds. Remove one to add another."; }
  tray.addEventListener("click", function (e) { var x = e.target.closest("[data-x]"); if (x) { picked.splice(picked.indexOf(x.dataset.x), 1); syncTray(); } });
  tray.querySelector(".mfx-clear").addEventListener("click", function () { picked = []; syncTray(); });
  tray.querySelector(".mfx-go").addEventListener("click", function () {
    var rows = [["Fund house", "house"], ["Category", "mcat"], ["Current NAV", "nav"], ["NAV date", "date"], ["52-week high", "hi52"], ["1Y return", "r1"], ["3Y return (p.a.)", "r3"], ["5Y return (p.a.)", "r5"]];
    var t = '<div class="table-wrap"><table class="mk-table"><thead><tr><th>Fund</th>' + picked.map(function (c) { return "<th>" + esc(data[c].name.replace(/ - Regular.*$/i, "")) + "</th>"; }).join("") + "</tr></thead><tbody>" +
      rows.map(function (r) { return "<tr><th>" + r[0] + "</th>" + picked.map(function (c) { var v = data[c][r[1]]; return "<td>" + (/^r\d/.test(r[1]) ? pct(v) : r[1] === "nav" || r[1] === "hi52" ? inr(v) : esc(v || "–")) + "</td>"; }).join("") + "</tr>"; }).join("") +
      "<tr><th></th>" + picked.map(function (c) { return '<td><a class="btn btn-primary btn-sm" href="/services/mutual-funds/?fund=' + encodeURIComponent(data[c].name) + '#apply">Invest now ›</a></td>'; }).join("") + "</tr></tbody></table></div>";
    modal.querySelector(".mfx-cmp").innerHTML = t + "<p class=\"small-note\">Source: NAVs published by AMFI, fetched from mfapi.in; returns calculated by Kakani Wealth. Past performance may or may not be sustained in future.</p>"; modal.hidden = false;
  });
  modal.addEventListener("click", function (e) { if (e.target === modal || e.target.closest(".mfx-close")) modal.hidden = true; });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") modal.hidden = true; });
})();
