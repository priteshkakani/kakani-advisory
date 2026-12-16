/* FD issuer page: calculator + booking flow. Real flow ends in an enquiry; ?demo=1 simulates PAN + payment locally. */
(function () {
  var el = document.getElementById("fdx-data"); if (!el) return;
  var D = JSON.parse(el.textContent), $ = function (id) { return document.getElementById(id); };
  var qs = new URLSearchParams(location.search), DEMO = false;
  try { if (qs.get("demo") === "1") sessionStorage.setItem("kwDemo", "1"); if (qs.get("demo") === "0") sessionStorage.removeItem("kwDemo"); DEMO = sessionStorage.getItem("kwDemo") === "1"; } catch (e) { DEMO = qs.get("demo") === "1"; }
  if (DEMO) document.querySelectorAll(".demo-banner, .fd-demo-tag").forEach(function (x) { x.hidden = false; });
  function inr(n) { return "₹" + Math.round(n).toLocaleString("en-IN"); }
  function amt() { var v = parseInt(String($("fd-amt").value).replace(/[^0-9]/g, ""), 10) || 0; return Math.min(v, 29999999); }
  function sr() { return $("fd-sr").value === "1"; }
  function nbfc() { return /Yearly/.test(D.comp); }
  function maturity(P, r, days) {
    var t = days / 365, n;
    if (nbfc()) { n = Math.floor(t); return P * Math.pow(1 + r, n) * (1 + r * (t - n)); }
    n = Math.floor(t * 4 + 1e-9); return P * Math.pow(1 + r / 4, n) * (1 + r * (t - n / 4));
  }
  var sel = $("fd-ten"), pop = 0;
  function fillSel() {
    var cur = sel.value;
    sel.innerHTML = D.rows.map(function (r, k) { if (r.l === D.popular) pop = k; return '<option value="' + k + '">' + r.l + " (" + (sr() ? r.s : r.g).toFixed(2) + "%)</option>"; }).join("");
    sel.value = cur || String(pop);
  }
  var S = {};
  function calc() {
    var r = D.rows[+sel.value], rate = sr() ? r.s : r.g, P = amt(), m = maturity(P, rate / 100, r.d);
    S = { P: P, r: r, rate: rate, m: m };
    $("fd-o-amt").textContent = inr(P); $("fd-o-rate").textContent = rate + "%"; $("fd-o-ten").textContent = r.l;
    $("fd-o-mat").textContent = inr(m); $("fd-o-int").textContent = inr(m - P);
    $("fd-book").disabled = P < 1000;
  }
  $("fd-amt").addEventListener("input", calc);
  $("fd-amt").addEventListener("blur", function () { this.value = inr(amt()); calc(); });
  $("fd-amt").addEventListener("focus", function () { this.value = amt() || ""; });
  $("fd-sr").addEventListener("change", function () { fillSel(); calc(); });
  sel.addEventListener("change", calc);
  document.querySelectorAll(".fd-tbl tbody tr").forEach(function (tr) { tr.addEventListener("click", function () { sel.value = tr.dataset.i; calc(); }); });
  fillSel(); calc();

  /* ---- booking flow ---- */
  var flow = $("fd-flow"), stack = [];
  document.querySelectorAll(".fd-sh-name").forEach(function (x) { x.textContent = D.short; });
  var lg = flow.querySelector(".fd-logo-sm"); lg.textContent = D.short[0]; lg.style.setProperty("--c", D.color); lg.style.setProperty("--a", D.accent);
  function show(step, push) {
    flow.querySelectorAll(".fd-step").forEach(function (s) { s.hidden = s.dataset.step !== step; });
    if (push !== false) stack.push(step);
    flow.querySelector(".fd-back").style.visibility = stack.length > 1 && step !== "done" ? "visible" : "hidden";
  }
  function row(k, v) { return "<div><dt>" + k + "</dt><dd>" + v + "</dd></div>"; }
  $("fd-book").addEventListener("click", function () {
    calc();
    flow.querySelector(".fd-sum").innerHTML = row("Bank", D.name) + row("Amount", inr(S.P)) + row("Tenure", S.r.l + " (" + S.r.b + ")") + row("Interest rate", S.rate + "% p.a." + (sr() ? " (senior citizen)" : "")) +
      row("Maturity amount", inr(S.m)) + row("Interest earned", '<span class="fd-green">' + inr(S.m - S.P) + "</span>") + row("Deposit insurance", D.dicgc ? "DICGC, up to ₹5 lakh" : "Not DICGC insured (NBFC)");
    stack = []; flow.hidden = false; document.body.style.overflow = "hidden"; show("summary");
  });
  flow.querySelector("[data-next]").addEventListener("click", function () {
    if (DEMO) { show("pan"); return; }
    var f = flow.querySelector(".fd-lead form"), n = f.querySelector("input[name=note]");
    if (!n) { n = document.createElement("input"); n.type = "hidden"; n.name = "note"; f.appendChild(n); }
    n.value = ("FD: " + D.name + ", " + inr(S.P) + ", " + S.r.l + " at " + S.rate + "%" + (sr() ? " (senior)" : "") + ", payout " + $("fd-payout").value + ", est. maturity " + inr(S.m)).slice(0, 480);
    show("lead");
  });
  function close() { flow.hidden = true; document.body.style.overflow = ""; }
  flow.querySelector(".fd-x").addEventListener("click", close);
  flow.querySelector(".fd-close2").addEventListener("click", close);
  flow.querySelector(".fd-back").addEventListener("click", function () { stack.pop(); var p = stack[stack.length - 1]; if (p) show(p, false); else close(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !flow.hidden) close(); });
  /* PAN step (demo only; validated here, never sent anywhere) */
  var pan = $("fd-pan");
  function panOk() {
    var v = pan.value.toUpperCase().replace(/[^A-Z0-9]/g, ""); pan.value = v;
    var okPan = /^[A-Z]{5}[0-9]{4}[A-Z]$/.test(v), dob = $("fd-dob").value, age = dob ? (Date.now() - new Date(dob)) / 3.15576e10 : 0;
    var err = v.length === 10 && !okPan ? "Enter a valid PAN, e.g. ABCDE1234F" : dob && age < 18 ? "The depositor must be 18 or older for this demo" : "";
    $("fd-pan-err").textContent = err; $("fd-pan-err").hidden = !err;
    $("fd-pan-go").disabled = !(okPan && $("fd-sal").value && $("fd-pname").value.trim().length > 1 && dob && age >= 18 && $("fd-pc").checked);
  }
  ["fd-pan", "fd-sal", "fd-pname", "fd-dob", "fd-pc"].forEach(function (id) { $(id).addEventListener("input", panOk); $(id).addEventListener("change", panOk); });
  $("fd-pan-go").addEventListener("click", function () { flow.querySelector(".fd-pay-amt").textContent = inr(S.P); show("pay"); });
  flow.querySelectorAll("input[name=fd-pm]").forEach(function (r) { r.addEventListener("change", function () {
    flow.querySelectorAll("[data-fpm]").forEach(function (b) { b.hidden = b.dataset.fpm !== r.value; });
    $("fd-pay-go").textContent = r.value === "upi" ? "🛡 Pay securely via UPI" : "🛡 Pay securely via netbanking";
  }); });
  $("fd-pay-go").addEventListener("click", function () {
    $("fd-proc").hidden = false; $("fd-pay-go").disabled = true;
    setTimeout(function () {
      $("fd-proc").hidden = true; $("fd-pay-go").disabled = false;
      var no = "DEMO-FD-" + Math.random().toString(36).slice(2, 8).toUpperCase(), mat = new Date(); mat.setDate(mat.getDate() + S.r.d);
      flow.querySelector(".fd-done-txt").innerHTML = "FD <b>" + no + "</b> of <b>" + inr(S.P) + "</b> with " + D.name + " for " + S.r.l + " at " + S.rate + "%. Matures on <b>" + mat.toLocaleDateString("en-IN", { day: "2-digit", month: "short", year: "numeric" }) + "</b> for <b>" + inr(S.m) + "</b>.";
      pan.value = ""; $("fd-pname").value = ""; $("fd-dob").value = ""; $("fd-pc").checked = false; $("fd-sal").value = ""; panOk();
      stack = []; show("done");
    }, 1800);
  });
})();
