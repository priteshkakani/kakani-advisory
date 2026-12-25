// Personalised financial plan: a 4-step questionnaire computed in the browser.
// Income and expense figures never leave the device; only a short non-financial summary is attached if the visitor asks for a call.
(function () {
  var root = document.getElementById("fp-app");
  if (!root) return;
  var steps = root.querySelectorAll(".fp-step"), cur = 0, bar = root.querySelector(".fp-progress i");
  var inr = function (n) { return "₹" + Math.round(n).toLocaleString("en-IN"); };
  var short = function (n) { return n >= 1e7 ? "₹" + (n / 1e7).toFixed(2) + " crore" : n >= 1e5 ? "₹" + (n / 1e5).toFixed(1) + " lakh" : inr(n); };
  function show(i) {
    cur = i; steps.forEach(function (s, k) { s.hidden = k !== i; });
    bar.style.width = ((i + 1) / steps.length * 100) + "%";
    root.querySelector(".fp-count").textContent = "Step " + Math.min(i + 1, 4) + " of 4";
    root.scrollIntoView({ behavior: "smooth", block: "start" });
  }
  root.addEventListener("click", function (e) {
    if (e.target.closest(".fp-next")) { if (valid()) show(cur + 1); }
    if (e.target.closest(".fp-back")) show(cur - 1);
    if (e.target.closest(".fp-go")) { if (valid()) { build(); show(4); } }
    if (e.target.closest(".fp-print")) window.print();
  });
  function valid() {
    var bad = [].slice.call(steps[cur].querySelectorAll("[required]")).filter(function (x) { return x.type === "radio" ? !steps[cur].querySelector("[name=" + x.name + "]:checked") : !x.value; });
    steps[cur].querySelector(".fp-err").textContent = bad.length ? "Please fill the highlighted fields." : "";
    bad.forEach(function (x) { x.classList.add("fp-bad"); });
    return !bad.length;
  }
  var v = function (n) { var el = root.querySelector("[name=" + n + "]"); return el ? (+String(el.value).replace(/[^0-9.]/g, "") || 0) : 0; };
  var s = function (n) { var el = root.querySelector("[name=" + n + "]:checked") || root.querySelector("[name=" + n + "]"); return el ? el.value : ""; };
  function sipNeeded(fv, years, rate) { var i = rate / 1200, n = years * 12; return fv / (((Math.pow(1 + i, n) - 1) / i) * (1 + i)); }
  function build() {
    var age = v("age"), inc = v("income"), exp = v("expenses"), emi = v("emis"), saved = v("emergency"), invested = v("invested"), cover = v("lifecover"), hcover = v("healthcover"), loans = v("loans"), deps = v("deps");
    var riskPts = ["r1", "r2", "r3"].reduce(function (t, n) { return t + (+s(n) || 0); }, 0);
    var profile = riskPts <= 4 ? "Conservative" : riskPts <= 7 ? "Moderate" : "Aggressive";
    var eqShare = { Conservative: 35, Moderate: 60, Aggressive: 80 }[profile];
    var surplus = inc - exp - emi;
    var efTarget = (exp + emi) * 6, efGap = Math.max(efTarget - saved, 0);
    var lifeNeed = deps > 0 || loans > 0 ? Math.max(inc * 12 * 12 + loans - invested, 0) : 0, lifeGap = Math.max(lifeNeed - cover, 0);
    var hNeed = deps > 1 ? 1000000 : 500000; if (age >= 45) hNeed *= 1.5; var hGap = Math.max(hNeed - hcover, 0);
    var goals = [].slice.call(root.querySelectorAll(".fp-goal")).map(function (g) {
      var on = g.querySelector("input[type=checkbox]").checked; if (!on) return null;
      var cost = +g.querySelector(".fg-cost").value.replace(/[^0-9]/g, "") || 0, yrs = +g.querySelector(".fg-yrs").value || 0;
      if (!cost || !yrs) return null;
      var infl = g.dataset.infl ? +g.dataset.infl : 6, fv = cost * Math.pow(1 + infl / 100, yrs);
      var rate = yrs < 3 ? 6.5 : yrs < 7 ? (profile === "Conservative" ? 8 : 9) : (profile === "Conservative" ? 9 : profile === "Moderate" ? 10.5 : 11.5);
      var mix = yrs < 3 ? "Debt and arbitrage funds" : yrs < 7 ? "Hybrid funds" : "Mostly equity funds (" + eqShare + "% equity overall)";
      return { name: g.dataset.name, fv: fv, yrs: yrs, sip: sipNeeded(fv, yrs, rate), mix: mix, rate: rate };
    }).filter(Boolean);
    var totalSip = goals.reduce(function (t, g) { return t + g.sip; }, 0);
    var actions = [];
    if (surplus <= 0) actions.push("Your expenses and EMIs exceed or match your income. Start by cutting costs or restructuring debt before investing.");
    if (efGap > 0) actions.push("Build your emergency fund: " + short(efGap) + " more to reach 6 months of expenses (" + short(efTarget) + "). Use a savings account or liquid fund.");
    if (lifeGap > 0) actions.push("Consider term life cover of about " + short(lifeNeed) + " (you have " + short(cover) + ").");
    if (hGap > 0) actions.push("Raise health cover to at least " + short(hNeed) + " for your family; a super top-up is a low-cost way.");
    if (emi > inc * 0.4) actions.push("EMIs are above 40% of take-home pay. Prioritise prepaying high-interest loans.");
    if (goals.length) actions.push("Start SIPs totalling about " + inr(totalSip) + " a month for your goals" + (surplus > 0 && totalSip > surplus ? " (more than your current surplus of " + inr(surplus) + "; extend timelines, reduce goal amounts or step up SIPs yearly)" : "") + ".");
    actions.push("Review this plan once a year and after major life events.");
    var gRows = goals.map(function (g) { return "<tr><td>" + g.name + "</td><td>" + g.yrs + " yrs</td><td>" + short(g.fv) + "</td><td>" + inr(g.sip) + "</td><td>" + g.mix + "</td></tr>"; }).join("");
    root.querySelector("#fp-result").innerHTML =
      '<div class="fp-head"><div><span>Risk profile</span><b>' + profile + '</b></div><div><span>Monthly surplus</span><b>' + inr(Math.max(surplus, 0)) + '</b></div><div><span>Suggested equity share</span><b>' + eqShare + '%</b></div><div><span>SIP needed for goals</span><b>' + inr(totalSip) + '</b></div></div>' +
      "<h3>Your action plan</h3><ol class='fp-actions'>" + actions.map(function (a) { return "<li>" + a + "</li>"; }).join("") + "</ol>" +
      (gRows ? "<h3>Your goals</h3><div class='table-wrap'><table class='mk-table'><thead><tr><th>Goal</th><th>In</th><th>Future cost</th><th>Monthly SIP</th><th>Where to invest</th></tr></thead><tbody>" + gRows + "</tbody></table></div>" : "") +
      "<h3>Protection check</h3><div class='table-wrap'><table class='mk-table'><tbody><tr><td>Emergency fund</td><td>" + short(saved) + " of " + short(efTarget) + "</td></tr><tr><td>Term life cover</td><td>" + short(cover) + (lifeNeed ? " of about " + short(lifeNeed) : " (no dependants or loans entered)") + "</td></tr><tr><td>Health cover</td><td>" + short(hcover) + " of " + short(hNeed) + "</td></tr></tbody></table></div>" +
      "<p class='small-note'>Assumes 6% inflation (8% for education) and returns of 6.5–11.5% a year depending on horizon and risk profile. Returns are not guaranteed. This is an automated estimate, not personalised advice. Kakani Financial Services is an AMFI-registered mutual fund distributor; we do not sell insurance.</p>";
    var note = document.querySelector("#apply form.lead-form [name=note]");
    if (note) note.value = (profile + " plan, " + goals.length + " goals").slice(0, 60);
    if (window.kwEvent) window.kwEvent("cta_click", { label: "financial_plan_generated", product: "financial-plan" });
  }
  show(0);
})();
