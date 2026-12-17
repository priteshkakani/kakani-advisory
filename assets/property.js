/* Property section: owner listings (from the manager-reviewed proplist collection via auth.js), post-property and
   requirement forms, affordability and rent-vs-buy calculators. Demo listings only with ?demo=1, marked SAMPLE. */
(function () {
  "use strict";
  var qs = new URLSearchParams(location.search);
  try { if (qs.get("demo") === "1") sessionStorage.setItem("kwDemo", "1"); if (qs.get("demo") === "0") sessionStorage.removeItem("kwDemo"); } catch (e) {}
  var DEMO = false; try { DEMO = sessionStorage.getItem("kwDemo") === "1"; } catch (e) { DEMO = qs.get("demo") === "1"; }
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var esc = function (t) { return String(t == null ? "" : t).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); };
  var num = function (v) { return +String(v || "").replace(/[^\d.]/g, "") || 0; };
  function inr(n) { n = Math.round(n); if (n >= 1e7) return "₹" + (n / 1e7).toFixed(2).replace(/\.?0+$/, "") + " crore"; if (n >= 1e5) return "₹" + (n / 1e5).toFixed(2).replace(/\.?0+$/, "") + " lakh"; return "₹" + n.toLocaleString("en-IN"); }
  var price = function (p) { return inr(p.price) + (p.purpose === "rent" ? "/month" : ""); };
  var title = function (p) { return (p.bhk ? p.bhk + " BHK " : "") + p.ptype + " for " + (p.purpose === "rent" ? "rent" : "sale"); };
  var ICON = { "Flat / apartment": "🏢", "Independent house / villa": "🏡", "Builder floor": "🏘️", "Plot / land": "🟩", "Shop / showroom": "🏬", "Office space": "🏢", "Warehouse / godown": "🏭" };

  var SAMPLES = [
    { id: "demo-1", purpose: "sell", ptype: "Flat / apartment", city: "Pune", locality: "Baner", bhk: 2, area: 950, price: 8500000, furnish: "Semi-furnished", age: "1–5 years", floor: "6 of 12", about: "Sample listing for testing the flow. Corner flat, two balconies, covered parking.", postedOn: "2026-12-15" },
    { id: "demo-2", purpose: "rent", ptype: "Flat / apartment", city: "Pune", locality: "Hinjewadi Phase 1", bhk: 1, area: 620, price: 18000, furnish: "Furnished", age: "5–10 years", floor: "3 of 7", about: "Sample listing for testing the flow. Near IT park, gated society.", postedOn: "2026-12-14" },
    { id: "demo-3", purpose: "sell", ptype: "Independent house / villa", city: "Ahilyanagar", locality: "Savedi", bhk: 3, area: 1600, price: 9500000, furnish: "Unfurnished", age: "5–10 years", floor: "G+1", about: "Sample listing for testing the flow. Bungalow with small garden.", postedOn: "2026-12-12" },
    { id: "demo-4", purpose: "sell", ptype: "Plot / land", city: "Nashik", locality: "Gangapur Road", bhk: 0, area: 2000, price: 4200000, furnish: "Unfurnished", age: "", floor: "", about: "Sample listing for testing the flow. Residential plot.", postedOn: "2026-12-10" },
    { id: "demo-5", purpose: "rent", ptype: "Shop / showroom", city: "Mumbai", locality: "Andheri East", bhk: 0, area: 400, price: 65000, furnish: "Unfurnished", age: "10+ years", floor: "Ground", about: "Sample listing for testing the flow. Road-facing shop.", postedOn: "2026-12-09" },
    { id: "demo-6", purpose: "sell", ptype: "Flat / apartment", city: "Bengaluru", locality: "Whitefield", bhk: 3, area: 1450, price: 13500000, furnish: "Semi-furnished", age: "Under construction", floor: "9 of 18", about: "Sample listing for testing the flow.", postedOn: "2026-12-08" }
  ];

  function card(p) {
    var sample = /^demo-/.test(p.id);
    return '<a class="pr-item" href="/property/listing/?id=' + encodeURIComponent(p.id) + '">' +
      '<div class="pr-img" aria-hidden="true">' + (ICON[p.ptype] || "🏠") + (sample ? '<span class="pr-sample">SAMPLE</span>' : "") + "</div>" +
      '<div class="pr-body"><b class="pr-price">' + esc(price(p)) + "</b><h3>" + esc(title(p)) + "</h3>" +
      "<p>" + esc(p.locality) + ", " + esc(p.city) + "</p>" +
      '<p class="pr-meta">' + (p.area ? esc(p.area) + " sq ft" : "") + (p.furnish ? " · " + esc(p.furnish) : "") + (p.age ? " · " + esc(p.age) : "") + "</p>" +
      '<p class="pr-by">Posted by owner' + (p.postedOn ? " · " + esc(p.postedOn) : "") + "</p></div></a>";
  }

  function match(p, f) {
    if (f.purpose && p.purpose !== f.purpose) return false;
    if (f.city && p.city !== f.city) return false;
    if (f.type && p.ptype !== f.type) return false;
    if (f.bhk && (f.bhk === "4" ? (p.bhk || 0) < 4 : String(p.bhk) !== f.bhk)) return false;
    if (f.q && (p.locality + " " + p.city).toLowerCase().indexOf(f.q.toLowerCase()) < 0) return false;
    if (num(f.min) && p.price < num(f.min)) return false;
    if (num(f.max) && p.price > num(f.max)) return false;
    if (f.furnish && p.furnish !== f.furnish) return false;
    return true;
  }

  var ROWS = null;
  function init(rows) {
    ROWS = (rows || []).concat(DEMO ? SAMPLES : []);
    var latest = $("#pr-latest");
    if (latest) {
      var l = ROWS.slice().sort(function (a, b) { return String(b.postedOn).localeCompare(String(a.postedOn)); }).slice(0, +latest.dataset.limit || 6);
      latest.innerHTML = l.length ? l.map(card).join("") : '<div class="pr-empty"><p>No owner listings yet. We publish each listing after review. <a href="/property/post/">Post yours free</a> or <a href="/property/requirement/">tell us what you need</a>.</p></div>';
    }
    if ($("#pr-grid")) renderSearch();
    if ($("#pr-detail")) renderDetail();
  }
  window.kwPropInit = init;

  /* ---- search page ---- */
  var F = $("#pr-filter");
  function filters() { var o = {}; if (F) new FormData(F).forEach(function (v, k) { o[k] = String(v).trim(); }); return o; }
  function renderSearch() {
    var f = filters(), s = $("#pr-sort").value;
    var rows = ROWS.filter(function (p) { return match(p, f); });
    rows.sort(function (a, b) { return s === "low" ? a.price - b.price : s === "high" ? b.price - a.price : s === "area" ? (b.area || 0) - (a.area || 0) : String(b.postedOn).localeCompare(String(a.postedOn)); });
    $("#pr-count").textContent = rows.length + (rows.length === 1 ? " property" : " properties") + (f.city ? " in " + f.city : "");
    $("#pr-grid").innerHTML = rows.map(card).join("");
    $("#pr-empty").hidden = rows.length > 0;
    if (window.kwEvent) window.kwEvent("property_search", { label: (f.purpose || "") + ":" + (f.city || "any") });
  }
  if (F) {
    ["purpose", "city", "q", "type", "bhk", "max", "min", "furnish"].forEach(function (k) { var v = qs.get(k); if (v && F.elements[k]) F.elements[k].value = v; });
    F.addEventListener("submit", function (e) {
      e.preventDefault(); var u = new URLSearchParams(); new FormData(F).forEach(function (v, k) { if (String(v).trim()) u.set(k, v); });
      history.replaceState(null, "", "?" + u.toString()); if (ROWS) renderSearch();
    });
    $("#pr-sort").addEventListener("change", function () { if (ROWS) renderSearch(); });
  }

  /* ---- detail page ---- */
  function emi(P, r, n) { r = r / 1200; return r ? P * r * Math.pow(1 + r, n) / (Math.pow(1 + r, n) - 1) : P / n; }
  function renderDetail() {
    var id = qs.get("id"), p = ROWS.filter(function (x) { return x.id === id; })[0], box = $("#pr-detail");
    if (!p) { box.innerHTML = '<div class="pr-empty"><h3>This listing is not available</h3><p>It may have been sold, rented or removed by the owner.</p><a class="btn btn-accent" href="/property/search/">Search other homes</a></div>'; return; }
    box.innerHTML = ""; $("#pr-dwrap").hidden = false;
    document.title = title(p) + " in " + p.locality + ", " + p.city + " | Kakani Wealth";
    $("#pr-prod").value = "Property " + p.id + ": " + title(p) + ", " + p.locality + ", " + p.city;
    var kv = [["Price", price(p)], ["Type", p.ptype], ["BHK", p.bhk || "—"], ["Area", p.area ? p.area + " sq ft" : "—"], ["Price per sq ft", p.purpose === "sell" && p.area ? inr(p.price / p.area) : "—"],
      ["Furnishing", p.furnish || "—"], ["Age", p.age || "—"], ["Floor", p.floor || "—"], ["Locality", p.locality + ", " + p.city], ["Posted", p.postedOn || "—"]];
    var loan = p.purpose === "sell" ? '<div class="pr-loan"><h3>Home loan estimate</h3><p>With 20% down payment, a loan of <b>' + inr(p.price * 0.8) + "</b> over 20 years at 8.5% a year is about <b>" + inr(emi(p.price * 0.8, 8.5, 240)) + "/month</b>. Lenders' rates differ.</p>" +
      '<a class="btn btn-outline" href="/loans/check-eligibility/?type=home">Check home loan eligibility</a> <a href="/loans/home-loan/">Compare home loan rates ›</a></div>' : "";
    $("#pr-dmain").innerHTML = '<div class="pr-hero-img" aria-hidden="true">' + (ICON[p.ptype] || "🏠") + (/^demo-/.test(p.id) ? '<span class="pr-sample">SAMPLE LISTING (TEST ONLY)</span>' : "") + "</div>" +
      '<p class="pr-price pr-big-price">' + esc(price(p)) + "</p><h2>" + esc(title(p)) + "</h2><p>" + esc(p.locality) + ", " + esc(p.city) + ' · <span class="pr-by">Posted by owner</span></p>' +
      '<dl class="pr-kv">' + kv.map(function (r) { return "<div><dt>" + esc(r[0]) + "</dt><dd>" + esc(r[1]) + "</dd></div>"; }).join("") + "</dl>" +
      (p.about ? "<h3>About this property</h3><p>" + esc(p.about) + "</p>" : "") + loan +
      '<div class="pr-check"><h3>Before you pay a token amount</h3><ul><li>See the original sale deed / title documents and match the owner\'s ID.</li><li>Check society NOC, property tax receipts and the occupancy certificate.</li><li>For under-construction homes, check the project on the state <a href="/property/rera-check/">RERA portal</a>.</li><li>Never pay cash or transfer money before a written agreement.</li></ul></div>';
    if (window.kwEvent) window.kwEvent("property_view", { product: p.purpose, label: p.city });
  }

  if (!window.KW_FIREBASE || !window.KW_FIREBASE.apiKey) { if ($("#pr-grid") || $("#pr-latest") || $("#pr-detail")) init([]); }
  else if (window.kwProps) init(window.kwProps);
  else setTimeout(function () { if (!ROWS && ($("#pr-grid") || $("#pr-latest") || $("#pr-detail"))) init(window.kwProps || []); }, 9000);

  /* ---- post property: pack details into the lead (owner contact never goes into the public list) ---- */
  var post = $("#property-post-form");
  if (post) post.addEventListener("submit", function (e) {
    e.preventDefault(); e.stopImmediatePropagation();
    var d = new FormData(post), g = function (k) { return String(d.get(k) || "").trim(); }, out = post.querySelector(".cf-out");
    var err = function (m) { if (!out) { out = document.createElement("div"); out.className = "cf-out"; out.setAttribute("role", "status"); post.appendChild(out); } out.innerHTML = '<p class="cf-err">' + m + "</p>"; };
    if (!g("p_loc") || !num(g("p_area")) || !num(g("p_price"))) return err("Please fill locality, area and price.");
    if (/\d{10}/.test(g("p_desc").replace(/\D/g, "").length >= 10 ? g("p_desc").replace(/[\s-]/g, "") : "")) return err("Please don't put phone numbers in the description.");
    if (!d.get("p_owner")) return err("Please confirm you are the owner or authorised by the owner.");
    var note = [g("p_purpose") === "rent" ? "RENT OUT" : "SELL", g("p_type"), (g("p_bhk") !== "0" ? g("p_bhk") + " BHK" : ""), g("p_loc"), num(g("p_area")) + " sqft",
      "₹" + num(g("p_price")) + (g("p_purpose") === "rent" ? "/mo" : ""), g("p_furn"), g("p_age"), g("p_floor") ? "Floor " + g("p_floor") : "", g("p_desc")].filter(Boolean).join(" | ");
    window.kwSubmitLead(post, { product: "Post property: " + (g("p_purpose") === "rent" ? "rent out" : "sell"), note: note.slice(0, 500), purpose: g("p_type") });
  }, true);

  var req = $("#property-requirement-form");
  if (req) req.addEventListener("submit", function (e) {
    e.preventDefault(); e.stopImmediatePropagation();
    var d = new FormData(req), g = function (k) { return String(d.get(k) || "").trim(); };
    var note = [g("purpose"), g("p_type"), g("p_bhk") + " BHK", g("p_loc"), g("p_budget"), "Loan: " + g("p_loan")].filter(Boolean).join(" | ");
    window.kwSubmitLead(req, { product: "Property requirement: " + g("purpose").toLowerCase(), note: note.slice(0, 500) });
  }, true);

  /* ---- calculators ---- */
  function calc(id, fn) {
    var box = $(id); if (!box) return;
    var run = function () { var v = {}; box.querySelectorAll("input").forEach(function (i) { v[i.name] = num(i.value); }); box.querySelector(".pr-calc-out").innerHTML = fn(v); };
    box.addEventListener("input", run); run();
  }
  var kvh = function (rows) { return '<dl class="pr-kv">' + rows.map(function (r) { return "<div><dt>" + r[0] + "</dt><dd>" + r[1] + "</dd></div>"; }).join("") + "</dl>"; };
  calc("#pr-aff", function (v) {
    var n = Math.max(1, v.yrs) * 12, r = v.rate / 1200, cap = Math.max(0, v.inc * v.foir / 100 - v.emi);
    var loanByEmi = r ? cap * (Math.pow(1 + r, n) - 1) / (r * Math.pow(1 + r, n)) : cap * n;
    var byDown = v.sav / 0.2, byEmi = loanByEmi + v.sav, priceMax = Math.min(byEmi, byDown);
    var loan = Math.max(0, priceMax - v.sav);
    return '<p class="pr-res-h">You may afford a home of about</p><p class="pr-res">' + inr(priceMax) + "</p>" +
      kvh([["EMI you can carry", inr(cap) + "/month"], ["Loan this EMI supports", inr(loanByEmi)], ["Loan needed at that price", inr(loan)], ["Limit set by", byDown < byEmi ? "Down payment (80% loan-to-value assumed)" : "EMI capacity"]]) +
      '<a class="btn btn-accent" href="/loans/check-eligibility/?type=home">Check home loan eligibility</a>';
  });
  calc("#pr-rvb", function (v) {
    var n = Math.max(1, v.yrs), dp = v.price * v.dp / 100, L = v.price - dp, r = v.rate / 1200, m = 240, e = emi(L, v.rate, m);
    var bal = L, rent = v.rent, rentPaid = 0, renterPot = dp, buyerPot = 0, i;
    for (i = 0; i < n * 12; i++) {
      if (i && i % 12 === 0) rent *= 1 + v.ri / 100;
      var monthlyEmi = i < m ? e : 0; if (i < m) bal = bal * (1 + r) - e;
      rentPaid += rent; renterPot = renterPot * (1 + v.inv / 1200) + Math.max(0, monthlyEmi - rent);
      buyerPot = buyerPot * (1 + v.inv / 1200) + Math.max(0, rent - monthlyEmi);
    }
    var home = v.price * Math.pow(1 + v.pg / 100, n), buyNet = home - Math.max(0, bal) + buyerPot, rentNet = renterPot;
    var win = buyNet >= rentNet ? "Buying" : "Renting";
    return '<p class="pr-res-h">After ' + n + " years, " + win.toLowerCase() + " leaves you better off by</p><p class=\"pr-res\">" + inr(Math.abs(buyNet - rentNet)) + "</p>" +
      kvh([["Home loan EMI", inr(e) + "/month"], ["Home value then", inr(home)], ["Loan still owed", inr(Math.max(0, bal))], ["Buyer's net worth", inr(buyNet)],
        ["Total rent paid", inr(rentPaid)], ["Renter's invested savings", inr(rentNet)]]);
  });
})();
