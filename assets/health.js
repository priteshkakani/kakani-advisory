// Portfolio health check: runs entirely in the browser. Uses public NAV data from api.mfapi.in.
// No PAN, no statements, nothing stored or sent unless the visitor later asks for a review.
(function () {
  var root = document.getElementById("ph-app");
  if (!root) return;
  var API = "https://api.mfapi.in/mf/";
  var funds = []; // {code, name, value, meta, r1, r3, r5}
  var $ = function (s) { return root.querySelector(s); };
  var inr = function (n) { return "₹" + Math.round(n).toLocaleString("en-IN"); };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var q = $("#ph-q"), list = $("#ph-results"), tbl = $("#ph-funds"), out = $("#ph-report");
  var t;
  q.addEventListener("input", function () {
    clearTimeout(t);
    var v = q.value.trim();
    if (v.length < 3) { list.innerHTML = ""; return; }
    t = setTimeout(function () {
      fetch(API + "search?q=" + encodeURIComponent(v)).then(function (r) { return r.json(); }).then(function (a) {
        list.innerHTML = a.slice(0, 8).map(function (f) { return '<button type="button" class="ph-opt" data-c="' + f.schemeCode + '">' + esc(f.schemeName) + "</button>"; }).join("") || "<p class='small-note'>No matching funds.</p>";
      }).catch(function () { list.innerHTML = "<p class='small-note'>Could not reach the fund database. Please try again.</p>"; });
    }, 300);
  });
  list.addEventListener("click", function (e) {
    var b = e.target.closest(".ph-opt"); if (!b) return;
    if (funds.some(function (f) { return f.code === b.dataset.c; })) return;
    funds.push({ code: b.dataset.c, name: b.textContent, value: 100000 });
    list.innerHTML = ""; q.value = ""; draw();
  });
  tbl.addEventListener("input", function (e) {
    var i = e.target.dataset.i; if (i == null) return;
    funds[i].value = Math.max(0, +e.target.value.replace(/[^0-9]/g, "") || 0);
  });
  tbl.addEventListener("click", function (e) {
    var i = e.target.dataset.rm; if (i == null) return;
    funds.splice(+i, 1); draw();
  });
  function draw() {
    tbl.innerHTML = funds.length ? '<table class="mk-table"><thead><tr><th>Fund</th><th>Current value (₹)</th><th></th></tr></thead><tbody>' + funds.map(function (f, i) {
      return "<tr><td>" + esc(f.name) + '</td><td><input class="ph-val" inputmode="numeric" data-i="' + i + '" value="' + f.value + '" aria-label="Current value" /></td><td><button type="button" class="ph-rm" data-rm="' + i + '" aria-label="Remove">✕</button></td></tr>';
    }).join("") + "</tbody></table>" : "<p class='small-note'>Add the funds you hold. Values can be approximate.</p>";
    $("#ph-run").disabled = funds.length === 0;
  }
  function cagr(data, years) {
    // data: [{date:"dd-mm-yyyy", nav:"x"}], newest first
    if (!data || !data.length) return null;
    var last = +data[0].nav, d0 = parse(data[0].date), target = new Date(d0); target.setFullYear(d0.getFullYear() - years);
    for (var i = 0; i < data.length; i++) { if (parse(data[i].date) <= target) return (Math.pow(last / +data[i].nav, 1 / years) - 1) * 100; }
    return null;
  }
  function parse(s) { var p = s.split("-"); return new Date(+p[2], +p[1] - 1, +p[0]); }
  function kind(cat) {
    cat = (cat || "").toLowerCase();
    if (/debt|liquid|overnight|money market|gilt|duration|credit|bond|banking and psu|floater/.test(cat)) return "Debt";
    if (/hybrid|arbitrage|balanced|asset allocation|equity savings/.test(cat)) return "Hybrid";
    if (/gold|silver|commodit/.test(cat)) return "Gold";
    if (/fund of funds|fof|overseas|international/.test(cat)) return "Other";
    return "Equity";
  }
  $("#ph-run").addEventListener("click", function () {
    out.innerHTML = "<p>Analysing your funds…</p>";
    Promise.all(funds.map(function (f) {
      return fetch(API + f.code).then(function (r) { return r.json(); }).then(function (j) {
        f.meta = j.meta || {}; f.r1 = cagr(j.data, 1); f.r3 = cagr(j.data, 3); f.r5 = cagr(j.data, 5);
      }).catch(function () { f.meta = {}; });
    })).then(report);
  });
  function report() {
    var total = funds.reduce(function (s, f) { return s + f.value; }, 0) || 1, issues = [], good = [], score = 100;
    var byCat = {}, byKind = { Equity: 0, Debt: 0, Hybrid: 0, Gold: 0, Other: 0 }, regular = 0, thematic = 0, small = 0;
    funds.forEach(function (f) {
      var cat = f.meta.scheme_category || "Unknown"; byCat[cat] = (byCat[cat] || 0) + 1; byKind[kind(cat)] += f.value;
      if (!/direct/i.test(f.name)) regular += f.value;
      if (/sectoral|thematic/i.test(cat)) thematic += f.value;
      if (/small cap|mid cap/i.test(cat)) small += f.value;
    });
    if (funds.length > 8) { score -= 15; issues.push(["Too many funds", funds.length + " funds. More funds usually means more overlap, not more diversification; 4–6 well-chosen funds are enough for most people."]); } else good.push("A manageable number of funds (" + funds.length + ").");
    var dup = Object.keys(byCat).filter(function (c) { return byCat[c] > 1 && !/unknown/i.test(c); });
    if (dup.length) { score -= 10 * Math.min(dup.length, 3); issues.push(["Duplicate categories", "More than one fund in: " + dup.join(", ") + ". Funds in the same category often hold similar stocks (overlap)."]); } else good.push("No two funds in the same category.");
    var th = thematic / total * 100; if (th > 15) { score -= 10; issues.push(["High sector/thematic exposure", Math.round(th) + "% in sector or thematic funds, which can swing sharply. Many keep this under 10–15%."]); }
    var sm = small / total * 100; if (sm > 40) { score -= 10; issues.push(["High mid/small cap share", Math.round(sm) + "% in mid and small caps. Expect large falls in corrections; fine only for long horizons and high risk tolerance."]); }
    var eq = (byKind.Equity + byKind.Hybrid * 0.6) / total * 100;
    var rg = regular / total * 100; if (rg > 0) issues.push(["Plan type", Math.round(rg) + "% of your value is in regular plans (names without 'Direct'). Regular plans include distributor commission; that can be worth it for ongoing advice, but you should know what you pay."]);
    var lag = funds.filter(function (f) { return f.r3 != null && f.r3 < 0; });
    if (lag.length) { score -= 10; issues.push(["Negative 3-year returns", lag.map(function (f) { return esc(f.name); }).join(", ") + " lost money over 3 years. Check against its category and benchmark before deciding."]); }
    var peers = {}; funds.forEach(function (f) { var c = f.meta.scheme_category; if (c && f.r3 != null) (peers[c] = peers[c] || []).push(f); });
    Object.keys(peers).forEach(function (c) { var g = peers[c]; if (g.length > 1) { g.sort(function (a, b) { return b.r3 - a.r3; }); if (g[0].r3 - g[g.length - 1].r3 > 4) issues.push(["Gap within " + c, esc(g[g.length - 1].name) + " trails " + esc(g[0].name) + " by more than 4% a year over 3 years."]); } });
    score = Math.max(10, Math.min(100, score));
    var band = score >= 80 ? "Healthy" : score >= 60 ? "Needs attention" : "Needs a review";
    var rows = funds.map(function (f) { var p = function (x) { return x == null ? "–" : x.toFixed(1) + "%"; }; return "<tr><td>" + esc(f.name) + "</td><td>" + esc(f.meta.scheme_category || "–") + "</td><td>" + inr(f.value) + "</td><td>" + p(f.r1) + "</td><td>" + p(f.r3) + "</td><td>" + p(f.r5) + "</td></tr>"; }).join("");
    var mix = Object.keys(byKind).filter(function (k) { return byKind[k] > 0; }).map(function (k) { return k + " " + Math.round(byKind[k] / total * 100) + "%"; }).join(" · ");
    out.innerHTML = '<div class="ph-score ph-' + (score >= 80 ? "ok" : score >= 60 ? "mid" : "low") + '"><b>' + score + "/100</b><span>" + band + "</span></div>" +
      "<p><b>Total:</b> " + inr(total) + " &nbsp;·&nbsp; <b>Mix:</b> " + mix + " &nbsp;·&nbsp; <b>Equity exposure:</b> about " + Math.round(eq) + "%</p>" +
      (issues.length ? "<h3>What needs a look</h3><ul class='ph-issues'>" + issues.map(function (x) { return "<li><b>" + x[0] + ":</b> " + x[1] + "</li>"; }).join("") + "</ul>" : "") +
      (good.length ? "<h3>What looks good</h3><ul class='ph-good'>" + good.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>" : "") +
      '<div class="table-wrap"><table class="mk-table"><thead><tr><th>Fund</th><th>Category</th><th>Value</th><th>1Y</th><th>3Y CAGR</th><th>5Y CAGR</th></tr></thead><tbody>' + rows + "</tbody></table></div>" +
      "<p class='small-note'>Returns are NAV-based CAGR from public data and may differ slightly from your statement. This automated check cannot see stock-level overlap, your goals or tax position. Past performance does not guarantee future returns.</p>" +
      "<p><a class='btn btn-accent' href='#apply' data-cta='health-review'>Get my detailed review from Pritesh</a></p>";
    var note = document.querySelector("#apply form.lead-form [name=note]");
    if (note) note.value = ("Health " + score + "/100, " + funds.length + " funds").slice(0, 60);
    if (window.kwEvent) window.kwEvent("cta_click", { label: "portfolio_health_report", product: "portfolio-health" });
    out.scrollIntoView({ behavior: "smooth", block: "start" });
  }
  draw();
})();
