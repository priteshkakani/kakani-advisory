/* Loan eligibility wizard. Estimate = EMI capacity (income × FOIR − existing EMIs) turned into a loan at an assumed rate. */
(function () {
  var dEl = document.getElementById("el-data"); if (!dEl) return;
  var D = JSON.parse(dEl.textContent), $ = function (id) { return document.getElementById(id); };
  var A = { type: new URLSearchParams(location.search).get("type") || "personal" };
  if (!D.types[A.type]) A.type = "personal";
  var ORDER = ["start", "type", "emp", "income", "emi", "amount", "about", "score", "result"], hist = [];
  function num(v) { return parseInt(String(v).replace(/[^0-9]/g, ""), 10) || 0; }
  function inr(n) { n = Math.round(n); if (n >= 1e7) return "₹" + (n / 1e7).toFixed(2).replace(/\.?0+$/, "") + " crore"; if (n >= 1e5) return "₹" + (n / 1e5).toFixed(2).replace(/\.?0+$/, "") + " lakh"; return "₹" + n.toLocaleString("en-IN"); }
  function fmt(inp) { inp.addEventListener("input", function () { var n = num(inp.value); inp.value = n ? n.toLocaleString("en-IN") : ""; }); }
  ["el-inc", "el-emi", "el-amt"].forEach(function (id) { fmt($(id)); });
  function T() { return D.types[A.type]; }
  function head() {
    var t = T(), lo = D.lowest[A.type];
    $("el-tlabel").textContent = t.label.toLowerCase();
    $("el-upto").textContent = { personal: "₹50 lakh", home: "₹5 crore", business: "₹2 crore", lap: "₹5 crore", car: "₹1 crore", education: "₹1 crore", gold: "₹1 crore" }[A.type];
    $("el-from").textContent = lo ? " · published rates from " + lo.toFixed(2) + "% p.a." : "";
    $("el-amt-h").textContent = A.type === "gold" ? "Approximate value of the gold you'll pledge" : A.type === "home" ? "Price of the home you want to buy" : "How much do you need?";
    $("el-ten-l").hidden = A.type === "gold";
    var max = t.maxT, opts = [];
    for (var y = 1; y <= max; y++) if (y <= 5 || y % 5 === 0 || y === max) opts.push('<option value="' + y + '"' + (y === Math.min(max, A.type === "home" ? 20 : 5) ? " selected" : "") + ">" + y + (y === 1 ? " year" : " years") + "</option>");
    $("el-ten").innerHTML = opts.join("");
    document.querySelectorAll("[data-type]").forEach(function (b) { b.classList.toggle("is-on", b.dataset.type === A.type); });
  }
  function show(s, push) {
    document.querySelectorAll(".el-step").forEach(function (x) { x.hidden = x.dataset.s !== s; });
    if (push !== false) hist.push(s);
    if (window.kwEvent) window.kwEvent(s === "result" ? "eligibility_complete" : "eligibility_step", { step: s, product: A.type || "" });
    var i = ORDER.indexOf(s);
    $("el-bar").style.width = Math.round(i / (ORDER.length - 1) * 100) + "%";
    $("el-back").hidden = s === "start" || s === "result";
    $("el-stepn").textContent = s === "start" || s === "result" ? "" : "Step " + i + " of " + (ORDER.length - 2);
    var f = document.querySelector('.el-step[data-s="' + s + '"] input'); if (f && window.innerWidth > 700) f.focus();
    window.scrollTo({ top: 0 });
  }
  function err(id, m) { $(id).textContent = m || ""; $(id).hidden = !m; return !m; }
  var VALID = {
    type: function () {
      var n = $("el-name").value.trim(), p = $("el-phone").value.replace(/\D/g, "");
      return err("el-e0", n.length < 2 ? "Please enter your name." : /\b[A-Z]{5}\d{4}[A-Z]\b/i.test(n) || /\d{4}/.test(n) ? "Please enter your name, not a PAN or ID number." : !/^[6-9]\d{9}$/.test(p) ? "Enter a valid 10-digit Indian mobile number." : "");
    },
    emi: function () { var v = num($("el-inc").value); return err("el-e1", v < 5000 ? "Enter your monthly income (at least ₹5,000)." : ""); },
    about: function () { var v = num($("el-amt").value); return err("el-e2", v < 10000 ? "Enter an amount of ₹10,000 or more." : ""); },
    score: function () {
      var d = $("el-dob").value, age = d ? (Date.now() - new Date(d)) / 3.15576e10 : 0;
      return err("el-e3", !d ? "Enter your date of birth." : age < 18 || age > 80 ? "Please check your date of birth." : $("el-city").value.trim().length < 2 ? "Enter your city." : "");
    }
  };
  document.querySelectorAll("[data-go]").forEach(function (b) { b.addEventListener("click", function () { var to = b.dataset.go; if (VALID[to] && !VALID[to]()) return; show(to); }); });
  document.querySelectorAll("[data-type]").forEach(function (b) { b.addEventListener("click", function () { A.type = b.dataset.type; head(); show("emp"); }); });
  document.querySelectorAll("[data-emp]").forEach(function (b) { b.addEventListener("click", function () { A.emp = b.dataset.emp; $("el-inc-h").textContent = A.emp === "Salaried" ? "Your monthly in-hand salary" : "Your average monthly income (from ITR)"; show("income"); }); });
  document.querySelectorAll(".el-chips button").forEach(function (b) { b.addEventListener("click", function () { var i = b.closest(".el-step").querySelector("input"); i.value = (+b.dataset.v).toLocaleString("en-IN"); if (b.dataset.v === "0") i.value = "0"; }); });
  document.querySelectorAll("[data-sc]").forEach(function (b) { b.addEventListener("click", function () { A.score = +b.dataset.sc; result(); show("result"); }); });
  $("el-back").addEventListener("click", function () { hist.pop(); show(hist[hist.length - 1] || "start", false); });
  $("el-restart").addEventListener("click", function () { hist = []; show("start"); });
  $("el-phone").addEventListener("input", function () { this.value = this.value.replace(/\D/g, "").slice(0, 10); });

  function pv(emi, r, n) { r = r / 1200; return r ? emi * (1 - Math.pow(1 + r, -n)) / r : emi * n; }
  function result() {
    var t = T(), inc = num($("el-inc").value), emi = num($("el-emi").value), need = num($("el-amt").value);
    var age = (Date.now() - new Date($("el-dob").value)) / 3.15576e10, sal = A.emp === "Salaried";
    var foir = sal ? (inc >= 100000 ? 0.55 : 0.5) : 0.45, retire = sal ? 60 : 65;
    var yrs = A.type === "gold" ? 1 : Math.max(1, Math.min(+$("el-ten").value || t.maxT, Math.floor(retire - age)));
    var cap = Math.max(0, inc * foir - emi), max, basis, kv = [], flags = [];
    if (A.type === "gold") {
      max = need * 0.75; basis = "75% of the gold value you entered; lenders value gold at the day's rate and purity.";
      kv.push(["Gold value", inr(need)], ["Typical loan-to-value", "Up to 75%"]);
    } else {
      max = pv(cap, t.rate, yrs * 12);
      if (A.type === "home") { max = Math.min(max, need * (need <= 3e6 ? 0.9 : need <= 7.5e6 ? 0.8 : 0.75)); }
      basis = "Assumes " + t.rate + "% a year over " + yrs + " years, with EMIs up to " + Math.round(foir * 100) + "% of your income.";
      kv.push(["Monthly income", inr(inc)], ["Existing EMIs", inr(emi)], ["EMI you can afford", inr(cap)], ["Tenure used", yrs + (yrs === 1 ? " year" : " years")]);
      var want = Math.min(need, max), wantEmi = want ? want * (t.rate / 1200) / (1 - Math.pow(1 + t.rate / 1200, -yrs * 12)) : 0;
      if (need) kv.push(["You asked for", inr(need)], ["EMI on " + inr(want), inr(wantEmi) + "/month"]);
      if (A.type === "home") flags.push("Banks fund up to 90% of a home's value up to ₹30 lakh, 80% up to ₹75 lakh and 75% above that (RBI limits); the rest is your down payment.");
      var ltvCap = A.type === "home" && max >= need * (need <= 3e6 ? 0.9 : need <= 7.5e6 ? 0.8 : 0.75) - 1;
      if (ltvCap) flags.push("Down payment needed: about " + inr(need - max) + " plus stamp duty and registration.");
      else if (need > max && max > 0) flags.push("The amount you asked for is above this estimate. A co-applicant's income, a longer tenure or closing a small loan first can raise it.");
      if (cap <= 0) flags.push("Your existing EMIs already use most of what lenders allow. Paying off a loan or adding a co-applicant would help.");
      if (age + yrs > retire) flags.push("Lenders usually want the loan repaid by about " + retire + "; we shortened the tenure.");
    }
    if (A.score && A.score < 650 && !t.secured) flags.push("With a score below 650, unsecured loans are hard to get. A secured option such as a gold loan or a loan against FD or mutual funds may work better. See <a href='/loans/personal-loan-low-cibil-score/'>loans with a low score</a>.");
    if (A.score === 0) flags.push("New to credit? Some lenders accept a strong income with no history; a secured credit card can build your score.");
    if (inc < 15000 && sal && A.type === "personal") flags.push("Many lenders want a salary of ₹15,000 to ₹25,000 or more for a personal loan.");
    $("el-r-name").textContent = $("el-name").value.trim().split(" ")[0];
    $("el-r-max").textContent = max > 0 ? inr(Math.floor(max / 1000) * 1000) : "₹0";
    $("el-r-basis").textContent = basis;
    $("el-r-kv").innerHTML = kv.map(function (x) { return "<div><dt>" + x[0] + "</dt><dd>" + x[1] + "</dd></div>"; }).join("");
    $("el-r-flags").innerHTML = flags.map(function (f) { return "<p>" + f + "</p>"; }).join("");
    var L = (D.lenders[A.type] || []).slice().sort(function (a, b) { return a.lo - b.lo; }).slice(0, 6);
    $("el-l-h").hidden = !L.length;
    $("el-r-lenders").innerHTML = L.length ? L.map(function (l) {
      var e = max > 0 && A.type !== "gold" ? Math.min(need || max, max) * (l.lo / 1200) / (1 - Math.pow(1 + l.lo / 1200, -yrs * 12)) : 0;
      return '<div class="el-lend"><div><b>' + l.n + "</b><small>" + l.t + '</small></div><div><span>Rate</span><b>' + l.lo.toFixed(2) + "%" + (l.hi ? " – " + l.hi.toFixed(2) + "%" : "+") + "</b></div><div><span>EMI from</span><b>" + (e ? inr(e) : "–") + '</b></div><a href="' + l.url + '" target="_blank" rel="noopener nofollow">Source</a></div>';
    }).join("") + '<p class="small-note">Published rate ranges reported by comparison sites, not offers. Your rate depends on your profile. <a href="/loans/' + (A.type === "personal" ? "personal-loan/#pl-compare" : A.type === "home" ? "home-loan/#hl-compare" : "business-loan/#bl-compare") + '">See the full comparison</a>.</p>' : "";
    /* prefill the enquiry */
    var f = document.querySelector(".el-lead form"), set = function (n, v) { var x = f.querySelector('[name="' + n + '"]'); if (!x) return; if (x.tagName === "SELECT") { for (var i = 0; i < x.options.length; i++) if (x.options[i].text === v) { x.selectedIndex = i; break; } } else x.value = v; var w = x.closest(".form-row") || x.closest("label"); if (w && v) w.classList.add("el-prefilled"); };
    set("name", $("el-name").value.trim()); set("phone", $("el-phone").value); set("city", $("el-city").value.trim());
    set("product", t.product); set("employment", A.emp); if (A.type !== "gold") set("loan_amount", String(Math.min(need, 1e9) || ""));
    set("income", inc < 25000 ? "Below ₹25,000" : inc < 50000 ? "₹25,000 – ₹50,000" : inc < 100000 ? "₹50,000 – ₹1 lakh" : inc <= 200000 ? "₹1 – 2 lakh" : "Above ₹2 lakh");
    set("tenure", yrs <= 1 ? "Up to 1 year" : yrs <= 3 ? "1 – 3 years" : yrs <= 5 ? "3 – 5 years" : yrs <= 10 ? "5 – 10 years" : "10+ years");
    var note = f.querySelector('input[name="note"]'); if (!note) { note = document.createElement("input"); note.type = "hidden"; note.name = "note"; f.appendChild(note); }
    note.value = ("Eligibility check: " + t.label + ", " + A.emp + ", income " + inr(inc) + "/m, EMIs " + inr(emi) + "/m, wants " + inr(need) + ", est. eligible " + $("el-r-max").textContent + ", score " + (A.score ? (A.score >= 750 ? "750+" : A.score + "+") : "unknown")).slice(0, 480);
  }
  head(); show("start");
})();
