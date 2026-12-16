/* Bonds: card grid with quick filters (listings page) and the opportunity detail page.
   Data comes only from the founder-managed bondlist collection via auth.js. */
(function () {
  var RANK = { SOVEREIGN: 0, SOV: 0, AAA: 1, "AA+": 2, AA: 3, "AA-": 4, "A+": 5, A: 6, "A-": 7, "BBB+": 8, BBB: 9, "BBB-": 10, "BB+": 11, BB: 12 };
  function esc(t) { var d = document.createElement("div"); d.textContent = t == null ? "" : String(t); return d.innerHTML; }
  function inr(n, dp) { return "₹" + Number(n).toLocaleString("en-IN", { maximumFractionDigits: dp || 0, minimumFractionDigits: dp || 0 }); }
  function grade(r) { var k = String(r || "").toUpperCase().replace(/\s*\(.*$/, "").trim(); return k in RANK ? RANK[k] : 13; }
  function months(b) { var m = new Date(b.maturity), s = b.settle ? new Date(b.settle) : new Date(); return Math.max(1, Math.round((m - s) / (30.44 * 864e5))); }
  function unitPrice(b) { return b.price || b.minInvest || b.face || 0; }
  window.kwBondMath = { months: months, grade: grade };

  /* ---------------- demo mode (?demo=1): test bonds and a simulated checkout, never real ---------------- */
  var qs = new URLSearchParams(location.search);
  try { if (qs.get("demo") === "1") sessionStorage.setItem("kwDemo", "1"); if (qs.get("demo") === "0") sessionStorage.removeItem("kwDemo"); } catch (e) {}
  var DEMO = false; try { DEMO = sessionStorage.getItem("kwDemo") === "1"; } catch (e) { DEMO = qs.get("demo") === "1"; }
  function iso(dt) { return dt.toISOString().slice(0, 10); }
  var t0 = new Date(), st = new Date(t0); st.setDate(st.getDate() + 2);
  function plusM(n) { var d = new Date(st); d.setMonth(d.getMonth() + n); return iso(d); }
  var stamp = iso(t0) + "T10:00";
  var DEMO_BONDS = [
    { id: "demo-1", demo: true, issuer: "Demo Finance Ltd (test)", isin: "DEMO00000001", type: "Corporate bond / NCD", sector: "NBFC", rating: "BBB", agency: "Demo Ratings", ratingDate: plusM(-5),
      coupon: 12, ytm: 15, settle: iso(st), maturity: (function () { var d = new Date(plusM(15)); d.setDate(d.getDate() - 14); return iso(d); })(), freq: "Monthly", principal: "At maturity", face: 10000, price: 9817.51, maxUnits: 15, secured: true,
      trustee: "Demo Trusteeship Pvt Ltd", taxStatus: "Taxable", platform: "Demo platform", source: "Test data", asOf: stamp, active: true,
      about: "A fictional lender used to test this page. It does not exist.", highlights: "Monthly interest\nSecured by receivables (demo)\nRated BBB (demo)" },
    { id: "demo-2", demo: true, issuer: "Sample Infra Bonds (test)", isin: "DEMO00000002", type: "PSU bond", sector: "Infrastructure", rating: "AAA", agency: "Demo Ratings",
      coupon: 7.4, ytm: 7.25, settle: iso(st), maturity: plusM(36), freq: "Annual", principal: "At maturity", face: 100000, price: 100410, maxUnits: 50, secured: true,
      taxStatus: "Taxable", platform: "Demo platform", source: "Test data", asOf: stamp, active: true, about: "Fictional issuer for testing.", highlights: "AAA (demo)" },
    { id: "demo-3", demo: true, issuer: "Test Housing Finance (test)", isin: "DEMO00000003", type: "Corporate bond / NCD", sector: "HFC", rating: "AA-", agency: "Demo Ratings",
      coupon: 10.2, ytm: 11.1, settle: iso(st), maturity: plusM(9), freq: "Quarterly", principal: "Quarterly", face: 10000, price: 9952.4, maxUnits: 30, secured: false,
      taxStatus: "Taxable", platform: "Demo platform", source: "Test data", asOf: stamp, active: true, about: "Fictional issuer for testing.", highlights: "Short tenure (demo)" }
  ];
  if (DEMO) document.querySelectorAll(".demo-banner").forEach(function (d) { d.hidden = false; });

  /* ---------------- listings grid ---------------- */
  var grid = document.getElementById("bx-grid");
  if (grid) {
    var all = [], on = {};
    var sortSel = document.getElementById("bq-sort"), cnt = document.getElementById("bq-count"), empty = document.getElementById("bx-empty");
    var TEST = {
      min10k: function (b) { return unitPrice(b) && unitPrice(b) <= 11000; }, y12: function (b) { return b.ytm >= 12; },
      aaa: function (b) { return grade(b.rating) <= 4; }, secured: function (b) { return !!b.secured; }, short: function (b) { return months(b) < 12; },
      taxfree: function (b) { return /tax-free/i.test((b.taxStatus || "") + " " + b.type); }, monthly: function (b) { return b.freq === "Monthly"; }
    };
    function card(b) {
      var m = months(b);
      return '<a class="bq-card" href="/bonds/opportunity/?id=' + encodeURIComponent(b.id) + (b.demo ? "&demo=1" : "") + '">' +
        '<div class="bq-top"><span class="bq-logo" aria-hidden="true">' + esc(b.issuer.slice(0, 1)) + '</span><h3>' + esc(b.issuer) + '</h3><span class="bq-rate">◔ ' + esc(b.rating) + "</span></div>" +
        '<dl class="bq-kpi"><div><dd class="bq-y">' + Number(b.ytm).toFixed(2) + '<small>%</small></dd><dt>Yield</dt></div><div><dd>' + m + '<small>M</small></dd><dt>Tenure</dt></div><div><dd>' + (unitPrice(b) ? inr(unitPrice(b)) : "–") + "</dd><dt>Min investment</dt></div></dl>" +
        '<p class="bq-foot">Interest <b>' + esc(b.freq) + '</b> · Principal <b>' + esc(b.principal || "At maturity") + "</b></p>" +
        (b.demo ? '<p class="bq-demo">DEMO · test data</p>' : "") + '<p class="bq-src">' + esc(b.platform) + " · as of " + esc(String(b.asOf).replace("T", " ")) + "</p></a>";
    }
    function render() {
      var rows = all.filter(function (b) { return Object.keys(on).every(function (k) { return !on[k] || TEST[k](b); }); });
      var k = sortSel.value;
      rows.sort(function (x, y) { return k === "tenure" ? months(x) - months(y) : k === "min" ? (unitPrice(x) || 1e12) - (unitPrice(y) || 1e12) : k === "rating" ? grade(x.rating) - grade(y.rating) : y.ytm - x.ytm; });
      grid.innerHTML = rows.map(card).join("");
      empty.hidden = all.length > 0;
      cnt.textContent = all.length ? rows.length + (rows.length === 1 ? " bond found" : " bonds found") + (rows.length ? "" : ". Try removing a filter.") : "";
    }
    document.querySelectorAll(".bq-chip").forEach(function (c) { c.addEventListener("click", function () { on[c.dataset.q] = !on[c.dataset.q]; c.classList.toggle("is-on", on[c.dataset.q]); c.setAttribute("aria-pressed", on[c.dataset.q]); render(); }); });
    document.querySelector(".bq-clear").addEventListener("click", function () { on = {}; document.querySelectorAll(".bq-chip").forEach(function (c) { c.classList.remove("is-on"); c.setAttribute("aria-pressed", "false"); }); render(); });
    sortSel.addEventListener("change", render);
    window.kwBondInit = function (rows) { all = (DEMO ? DEMO_BONDS : []).concat(rows || []); render(); };
    if (window.kwBonds) window.kwBondInit(window.kwBonds); else if (DEMO) window.kwBondInit([]);
  }

  /* ---------------- detail page ---------------- */
  if (!document.getElementById("bo-root")) return;
  var $ = function (id) { return document.getElementById(id); };
  function schedule(b, units) {
    var per = { Monthly: 1, Quarterly: 3, "Half-yearly": 6, Annual: 12 }[b.freq], face = (b.face || unitPrice(b)) * units, out = [], mat = new Date(b.maturity);
    if (!per) { var yrs = months(b) / 12; out.push([mat, face * (Math.pow(1 + b.coupon / 100, yrs) - 1), face]); return out; }
    var d = new Date(mat), list = [];
    var start = b.settle ? new Date(b.settle) : new Date();
    while (d > start) { list.unshift(new Date(d)); d.setMonth(d.getMonth() - per); }
    list.forEach(function (x, i) { out.push([x, face * b.coupon / 100 * per / 12, i === list.length - 1 ? face : 0]); });
    return out;
  }
  function row(k, v) { return v ? "<div><dt>" + k + "</dt><dd>" + v + "</dd></div>" : ""; }
  function fmtD(s) { if (!s) return ""; var d = new Date(s); return isNaN(d) ? esc(s) : d.toLocaleDateString("en-IN", { day: "2-digit", month: "short", year: "numeric" }); }
  function show(b) {
    if (!b) { $("bo-name").textContent = "Bond not found"; $("bo-missing").hidden = false; return; }
    document.title = b.issuer + " bond: " + b.ytm + "% yield | Kakani Wealth";
    $("bo-name").textContent = b.issuer; $("bo-logo").textContent = b.issuer.slice(0, 1);
    $("bo-tags").innerHTML = [b.type, b.sector].filter(Boolean).map(function (t) { return '<span class="bo-tag">' + esc(t) + "</span>"; }).join("");
    var m = months(b);
    $("bo-stats").innerHTML = row("Yield to maturity", Number(b.ytm).toFixed(2) + "%") + row("Min investment", unitPrice(b) ? inr(unitPrice(b), 2) : "On request") + row("Tenure", m + "M") +
      row("Rating", esc((b.agency ? b.agency + " " : "") + b.rating)) + (b.isin ? row("ISIN", esc(b.isin) + ' <button type="button" class="bo-copy" data-isin="' + esc(b.isin) + '" aria-label="Copy ISIN">⧉</button>') : "");
    $("bo-pay").innerHTML = '<div><span class="bo-pi">💰</span><p>Interest<b>' + esc(b.freq) + '</b></p></div><div><span class="bo-pi">🏦</span><p>Principal<b>' + esc(b.principal || "At maturity") + "</b></p></div>";
    $("bo-sum").innerHTML = row("Coupon rate", Number(b.coupon).toFixed(2) + "%") + row("Face value", b.face ? inr(b.face) : "") + row("Settlement date", fmtD(b.settle)) + row("Maturity date", fmtD(b.maturity)) +
      row("Collateral security", b.secured ? "Secured" : "Unsecured") + row("Tax status", esc(b.taxStatus || (/tax-free/i.test(b.type) ? "Tax-free" : "Taxable"))) + row("Trustee", esc(b.trustee));
    $("bo-rate").innerHTML = '<dl class="bo-rgrid">' + row("Rating", '<b class="bo-blue">' + esc(b.rating) + "</b>") + row("Rating agency", esc(b.agency || "–")) + row("Date of rating", fmtD(b.ratingDate) || "–") +
      row("Rating rationale", b.ratingUrl ? '<a href="' + esc(b.ratingUrl) + '" target="_blank" rel="noopener nofollow">⤓ Download</a>' : "–") + "</dl>";
    var g = grade(b.rating), pos = Math.min(100, Math.max(0, g / 12 * 100));
    $("bo-meter").innerHTML = '<div class="bo-bar"><span style="left:' + pos + '%"></span></div><div class="bo-bar-l"><span>Lower risk (AAA)</span><span>Higher risk (BBB- and below)</span></div><p class="small-note">Based only on the credit rating. ' +
      (g >= 8 ? "BBB-category bonds are investment grade but carry meaningfully higher default risk than AA or AAA; keep each issuer to a small share of your portfolio." : "Higher ratings mean lower default risk, but no bond is risk-free.") + "</p>";
    $("bo-oth").innerHTML = row("ISIN", esc(b.isin)) + row("Bond type", esc(b.type)) + row("Listing source", b.sourceUrl ? '<a href="' + esc(b.sourceUrl) + '" target="_blank" rel="noopener nofollow">' + esc(b.platform) + "</a>" : esc(b.platform)) +
      row("Price and yield as of", esc(String(b.asOf).replace("T", " "))) + row("Max units per investor", b.maxUnits ? String(b.maxUnits) : "") + row("Note", esc(b.note));
    $("bo-ab").innerHTML = b.about ? "<p>" + esc(b.about).replace(/\n+/g, "</p><p>") + "</p>" : '<p class="small-note">Issuer details are in the information memorandum. Ask us for a copy.</p>';
    var hl = (b.highlights || "").split(/\n+/).filter(Boolean);
    $("bo-hl").innerHTML = hl.length ? hl.map(function (h) { return "<li>" + esc(h) + "</li>"; }).join("") : '<li class="small-note">Ask your RM for the key highlights of this issue.</li>';
    $("bo-doc").innerHTML = (b.docUrl ? '<a class="bo-docl" href="' + esc(b.docUrl) + '" target="_blank" rel="noopener nofollow">📄 Information memorandum / key information document</a>' : "") +
      (b.ratingUrl ? '<a class="bo-docl" href="' + esc(b.ratingUrl) + '" target="_blank" rel="noopener nofollow">📄 Credit rating rationale</a>' : "") || '<p class="small-note">Documents are available on request.</p>';
    var max = b.maxUnits || 1000, n = $("bo-n");
    n.max = max; $("bo-max").textContent = b.maxUnits ? "(Max " + b.maxUnits + ")" : "";
    $("bo-ytm").textContent = Number(b.ytm).toFixed(2) + "%";
    function calc() {
      var u = Math.min(max, Math.max(1, Math.round(+n.value || 1))); n.value = u;
      var p = unitPrice(b) * u, s = schedule(b, u), tot = s.reduce(function (a, r) { return a + r[1] + r[2]; }, 0);
      $("bo-amt").textContent = unitPrice(b) ? inr(p, 2) : "On request";
      $("bo-ret").textContent = unitPrice(b) ? inr(tot, 2) : "–";
      $("bo-sched").innerHTML = '<div class="table-wrap"><table class="mk-table"><thead><tr><th>#</th><th>Date</th><th>Interest</th><th>Principal</th></tr></thead><tbody>' +
        s.map(function (r, i) { return "<tr><td>" + (i + 1) + "</td><td>" + r[0].toLocaleDateString("en-IN", { day: "2-digit", month: "short", year: "numeric" }) + "</td><td>" + inr(r[1], 2) + "</td><td>" + (r[2] ? inr(r[2], 2) : "–") + "</td></tr>"; }).join("") + "</tbody></table></div>";
      return { u: u, p: p };
    }
    $("bo-minus").onclick = function () { n.value = +n.value - 1; calc(); };
    $("bo-plus").onclick = function () { n.value = +n.value + 1; calc(); };
    n.oninput = calc; calc();
    $("bo-sched-btn").onclick = function () { $("bo-modal").hidden = false; };
    function lead(c) {
      var f = $("bo-lead").querySelector("form");
      $("bo-lead-name").textContent = b.issuer;
      var note = f.querySelector("input[name=note]"); if (!note) { note = document.createElement("input"); note.type = "hidden"; note.name = "note"; f.appendChild(note); }
      note.value = ("Bond: " + b.issuer + (b.isin ? " (" + b.isin + ")" : "") + ", " + b.ytm + "% YTM, " + c.u + " unit(s), approx " + (unitPrice(b) ? inr(c.p) : "price on request") + ", via " + b.platform).slice(0, 480);
      $("bo-lead").hidden = false;
    }
    var ORDER = null;
    function view(v) {
      ["bo-body", "bo-order", "bo-payv", "bo-done"].forEach(function (id) { $(id).hidden = id !== { detail: "bo-body", order: "bo-order", pay: "bo-payv", done: "bo-done" }[v]; });
      document.querySelector(".bo-hero").hidden = v !== "detail";
      window.scrollTo(0, 0);
    }
    function orderSheet() {
      var c = calc(), u = c.u, face = b.face || unitPrice(b), dirty = unitPrice(b);
      var per = { Monthly: 1, Quarterly: 3, "Half-yearly": 6, Annual: 12 }[b.freq] || 12;
      var settle = b.settle ? new Date(b.settle) : new Date(), last = new Date(b.maturity);
      while (last > settle) last.setMonth(last.getMonth() - per);
      var days = Math.max(0, Math.round((settle - last) / 864e5));
      var acc = Math.round(face * b.coupon / 100 * days / 365 * 100) / 100, clean = dirty - acc, disc = Math.round((face - clean) * 100) / 100;
      var inv = Math.round(dirty * u * 100) / 100, stampD = Math.round(inv * 0.000001), tot = inv + stampD;
      var d = new Date(), id = (b.demo ? "DEMO-" : "KW-") + d.toISOString().slice(2, 10).replace(/-/g, "") + "-" + Math.random().toString(36).slice(2, 7).toUpperCase();
      ORDER = { id: id, u: u, tot: tot };
      $("bo-o-logo").textContent = b.issuer.slice(0, 1); $("bo-o-name").textContent = b.issuer;
      $("bo-o-tags").innerHTML = [b.type, b.sector, b.demo ? "Demo" : ""].filter(Boolean).map(function (t) { return '<span class="bo-otag">' + esc(t) + "</span>"; }).join("");
      $("bo-o-left").innerHTML = row("ISIN", esc(b.isin || "–")) + row("Face value", inr(face)) + row("Yield to maturity", Number(b.ytm).toFixed(2) + "%") + row("Coupon rate", b.coupon + "%") +
        row("Order raised on", fmtD(d)) + row("Settlement date", fmtD(b.settle) || "T+1 working day") + row("No. of units", String(u)) + '<div><dt></dt><dd><button type="button" class="btn btn-ghost-dark btn-sm" id="bo-o-rcpt">⤓ Order receipt</button></dd></div>';
      $("bo-o-id").textContent = id;
      $("bo-o-lines").innerHTML = row("Principal", inr(face * u, 2)) + row(disc >= 0 ? "Discount" : "Premium", inr(Math.abs(disc) * u, 2)) + row("Accrued interest", inr(acc * u, 2)) +
        '<hr>' + row("Investment amount", inr(inv, 2)) + row("Stamp duty", inr(stampD));
      $("bo-o-total").textContent = inr(tot, 2);
      $("bo-o-note").textContent = b.demo ? "Note: demo order. The next step simulates payment; no money moves." : "Note: this sends an investment request. We will confirm availability and help you complete the purchase on " + b.platform + " in your own name.";
      $("bo-o-go").textContent = b.demo ? "Continue to payment" : "Send investment request";
      $("bo-o-agree-x").hidden = !b.demo;
      $("bo-o-agree").checked = false; $("bo-o-go").disabled = true;
      $("bo-o-rcpt").onclick = function () { window.print(); };
      return c;
    }
    $("bo-invest").onclick = function () { orderSheet(); view("order"); history.pushState({ v: "order" }, "", "#order"); };
    $("bo-o-agree").onchange = function () { $("bo-o-go").disabled = !this.checked; };
    $("bo-o-go").onclick = function () {
      if (!b.demo) { lead(calc()); return; }
      $("bo-p-amt").textContent = inr(ORDER.tot, 2); view("pay"); history.pushState({ v: "pay" }, "", "#pay");
    };
    document.querySelectorAll("input[name=bo-pm]").forEach(function (r) { r.onchange = function () {
      document.querySelectorAll(".bo-pbox").forEach(function (x) { x.hidden = x.dataset.pm !== r.value; });
      $("bo-p-go").textContent = r.value === "upi" ? "🛡 Pay securely via UPI" : "🛡 Pay securely via netbanking";
    }; });
    $("bo-p-go").onclick = function () {
      var upi = document.querySelector("input[name=bo-pm]:checked").value === "upi";
      $("bo-proc").querySelector("p").textContent = upi ? "Waiting for approval on your UPI app… (demo)" : "Redirecting to your bank… (demo)";
      $("bo-proc").hidden = false; $("bo-p-go").disabled = true;
      setTimeout(function () {
        $("bo-proc").hidden = true; $("bo-p-go").disabled = false;
        $("bo-d-id").textContent = ORDER.id; $("bo-d-units").textContent = ORDER.u + (ORDER.u === 1 ? " unit" : " units"); $("bo-d-name").textContent = b.issuer; $("bo-d-settle").textContent = fmtD(b.settle) || "the settlement date";
        view("done"); history.pushState({ v: "done" }, "", "#done");
      }, 1800);
    };
    $("bo-d-rcpt").onclick = function () { window.print(); };
    document.querySelectorAll(".bo-back2").forEach(function (x) { x.onclick = function () { history.back(); }; });
    window.addEventListener("popstate", function () { var h = location.hash.slice(1); view(h === "order" || h === "pay" || h === "done" ? h : "detail"); });
    document.querySelectorAll("#bo-root .hp-modal").forEach(function (m) { m.addEventListener("click", function (e) { if (e.target === m || e.target.closest("[data-close]")) m.hidden = true; }); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") document.querySelectorAll("#bo-root .hp-modal").forEach(function (m) { m.hidden = true; }); });
    document.addEventListener("click", function (e) { var c = e.target.closest(".bo-copy"); if (c && navigator.clipboard) { navigator.clipboard.writeText(c.dataset.isin).then(function () { c.textContent = "✓"; }).catch(function () {}); } });
    $("bo-body").hidden = false;
    var links = document.querySelectorAll(".bo-nav-a");
    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) links.forEach(function (a) { a.classList.toggle("is-on", a.getAttribute("href") === "#" + e.target.id); }); }); }, { rootMargin: "-40% 0px -55% 0px" });
      document.querySelectorAll(".bo-sec").forEach(function (s) { io.observe(s); });
    }
  };
  var demoId = qs.get("id") || "";
  var demoB = DEMO_BONDS.filter(function (x) { return x.id === demoId; })[0];
  if (demoB) { window.kwBondDetail = function () {}; show(demoB); }
  else { window.kwBondDetail = show; if (window.kwBondOne !== undefined) show(window.kwBondOne || null); }
})();
