/* Tax tools: browser-only calculators (FY 2026-27 rules). Nothing is sent or stored. */
(function () {
  var root = document.querySelector(".tx-tool"); if (!root) return;
  var out = document.querySelector(".tx-out"), tool = root.dataset.tool;
  var inr = function (n) { return "₹" + Math.round(Math.max(n, 0)).toLocaleString("en-IN"); };
  var v = function (k) { var e = root.querySelector('[data-k="' + k + '"]'); if (!e) return 0; var x = e.value; return e.tagName === "SELECT" || e.type === "month" || isNaN(+String(x).replace(/[, ]/g, "")) ? x : +String(x).replace(/[, ]/g, ""); };
  var n = function (k) { return +String(v(k)).replace(/[^0-9.]/g, "") || 0; };
  var row = function (a, b) { return "<tr><td>" + a + "</td><td><b>" + b + "</b></td></tr>"; };
  var show = function (big, rows, note) { out.innerHTML = '<p class="dc-big">' + big + "</p>" + (rows ? '<table class="mk-table"><tbody>' + rows + "</tbody></table>" : "") + (note ? '<p class="oa-small">' + note + "</p>" : ""); };
  var calc = {
    itr: function () {
      var f, why;
      if (v("biz") === "yes") { f = "ITR-3"; why = "You have business or profession income with regular books, which includes F&O and intraday trading."; }
      else if (v("biz") === "pres") { f = (v("res") === "r" && v("inc") === "lo" && v("cg") !== "yes" && v("hp") === "no" && v("for") === "no") ? "ITR-4 (Sugam)" : "ITR-3"; why = f === "ITR-3" ? "Presumptive income with capital gains, multiple houses, foreign assets, NRI status or income above ₹50 lakh needs ITR-3." : "Presumptive business income, resident, total income up to ₹50 lakh."; }
      else if (v("res") === "n" || v("inc") === "hi" || v("cg") === "yes" || v("hp") === "yes" || v("for") === "yes") { f = "ITR-2"; why = "Capital gains, more than one house, foreign assets or directorship, NRI status or income above ₹50 lakh, without business income."; }
      else { f = "ITR-1 (Sahaj)"; why = "Resident with salary or pension, one house property and other income such as interest, total up to ₹50 lakh."; }
      show("Use " + f, "", why + " The income tax portal also suggests the form when you start filing.");
    },
    late: function () {
      var fee = n("inc") <= 500000 ? 1000 : 5000, i = n("due") * 0.01 * Math.max(Math.ceil(n("m")), 0);
      if (n("inc") <= 0) fee = 0;
      show(inr(fee + i) + " extra", row("Late fee under 234F", inr(fee)) + row("Interest under 234A (1% a month on unpaid tax)", inr(i)), "No late fee applies if total income is below the basic exemption limit. Interest under 234B/234C may also apply if advance tax was short.");
    },
    "80c": function () {
      var t = ["a", "b", "c", "d", "e", "f", "g"].reduce(function (s, k) { return s + n(k); }, 0), d = Math.min(t, 150000), r = +v("slab");
      show(inr(d * r) + " tax saved", row("Total 80C investments", inr(t)) + row("Deduction allowed (max ₹1.5 lakh)", inr(d)) + row("Room left", inr(150000 - d)), "Old regime only. Tax saved includes 4% cess. Consider NPS for an extra ₹50,000 under 80CCD(1B).");
    },
    "80d": function () {
      var ls = +v("ss") ? 50000 : 25000, lp = +v("ps") ? 50000 : 25000, c = Math.min(n("c"), 5000);
      var self = Math.min(n("s") + c, ls), par = Math.min(n("p"), lp), d = self + par;
      show(inr(d * +v("slab")) + " tax saved", row("Self and family (limit " + inr(ls) + ", incl. check-up)", inr(self)) + row("Parents (limit " + inr(lp) + ")", inr(par)) + row("Total 80D deduction", inr(d)), "Old regime only. Premium must be paid by any mode other than cash (check-up can be in cash).");
    },
    adv: function () {
      var net = Math.max(n("t") - n("tds"), 0);
      if (net < 10000) return show("No advance tax needed", "", "Tax after TDS is below ₹10,000. Pay any balance as self-assessment tax before filing.");
      if (+v("pres")) return show(inr(net) + " by 15 March", "", "Presumptive taxpayers can pay all advance tax in one instalment by 15 March.");
      show(inr(net) + " advance tax", row("By 15 June (15%)", inr(net * .15)) + row("By 15 September (45% cumulative)", inr(net * .30)) + row("By 15 December (75% cumulative)", inr(net * .30)) + row("By 15 March (100%)", inr(net * .25)), "Amounts shown are what to pay in each instalment. Shortfalls attract interest under 234B and 234C.");
    },
    cg: function () {
      var st = n("st") * 0.2, ex = Math.min(n("lt"), 125000), lt = (n("lt") - ex) * 0.125, tot = (st + lt) * 1.04;
      show(inr(tot) + " tax", row("STCG at 20%", inr(st)) + row("LTCG exempt (first ₹1.25 lakh)", inr(ex)) + row("LTCG at 12.5% above exemption", inr(lt)) + row("Plus 4% cess", inr((st + lt) * .04)), "For listed shares and equity mutual funds with STT paid. Surcharge may apply above ₹50 lakh income. Losses can be set off as per rules.");
    },
    fno: function () {
      var t = n("p") + n("l") + n("prem"), net = n("p") - n("l"), audit = t > 100000000;
      show("Turnover " + inr(t), row("Net F&O result", (net < 0 ? "Loss " : "Profit ") + inr(Math.abs(net))) + row("Tax audit by turnover (above ₹10 crore)", audit ? "Likely required" : "Not by turnover") + row("ITR form", "ITR-3 (business income)"), (net < 0 ? "A loss can be carried forward for 8 years if you file on time. " : "") + "Below ₹10 crore, audit can still apply if you have opted for the presumptive scheme in the past 5 years and declare lower profit with income above the exemption limit. Confirm with a CA.");
    },
    vda: function () {
      var g = n("s") - n("c"), tax = Math.max(g, 0) * 0.3 * 1.04, tds = n("s") * 0.01;
      show(inr(tax) + " tax", row("Gain", g < 0 ? "Loss " + inr(-g) + " (cannot be set off)" : inr(g)) + row("Tax at 30% + 4% cess", inr(tax)) + row("TDS at 1% on sale value", inr(tds)), "Only the cost of acquisition is deductible. TDS is credited against your final tax.");
    },
    hp: function () {
      var reg = v("reg"), self = v("t") === "self", i = n("int");
      if (self) { var d = reg === "old" ? Math.min(i, 200000) : 0; return show("Loss of " + inr(d), row("Interest deduction (old regime, max ₹2 lakh)", inr(d)), reg === "new" ? "No interest deduction for a self-occupied home in the new regime." : "This loss reduces other income, up to ₹2 lakh."); }
      var nav = Math.max(n("rent") - n("mun"), 0), sd = nav * 0.3, inc = nav - sd - i, setoff = inc < 0 ? (reg === "old" ? Math.max(inc, -200000) : 0) : inc;
      show((inc < 0 ? "Loss " : "Income ") + inr(Math.abs(inc)), row("Net annual value (rent − municipal tax)", inr(nav)) + row("Standard deduction 30%", inr(sd)) + row("Home loan interest", inr(i)) + row(inc < 0 ? "Loss you can set off this year" : "Taxable house property income", inr(Math.abs(setoff))), inc < 0 ? (reg === "old" ? "Loss above ₹2 lakh is carried forward for 8 years." : "In the new regime, a house property loss cannot be set off against other income.") : "");
    },
    leave: function () {
      if (+v("gov")) return show(inr(n("rec")) + " exempt", "", "Leave encashment at retirement is fully exempt for government employees.");
      var bal = Math.max(Math.min(n("lpy"), 30) * n("yrs") - n("used"), 0) / 30 * n("sal"), ex = Math.min(n("rec"), 10 * n("sal"), bal, 2500000);
      show(inr(ex) + " exempt", row("Received", inr(n("rec"))) + row("10 months' average salary", inr(10 * n("sal"))) + row("Leave balance value (30 days a year max)", inr(bal)) + row("Limit", "₹25,00,000") + row("Taxable", inr(n("rec") - ex)), "Exemption is the lowest of these, at retirement or resignation; encashment while in service is taxable.");
    },
    ta: function () {
      var ex = +v("dis") ? Math.min(n("ta"), 3200) : 0;
      show(inr(ex * 12) + " exempt a year", row("Exempt per month", inr(ex)) + row("Taxable per year", inr((n("ta") - ex) * 12)), +v("dis") ? "Exemption applies under the old regime; the new regime also allows it for specified disabled employees." : "For most employees transport allowance is fully taxable; the standard deduction replaced it.");
    },
    tta: function () {
      var sr = +v("sr"), d = sr ? Math.min(n("sb") + n("fd"), 50000) : Math.min(n("sb"), 10000);
      show(inr(d * +v("slab")) + " tax saved", row(sr ? "80TTB deduction (savings + deposits, max ₹50,000)" : "80TTA deduction (savings interest, max ₹10,000)", inr(d)), "Old regime only." + (sr ? "" : " FD interest is not covered by 80TTA."));
    },
    dd: function () { var d = +v("sev") ? 125000 : 75000; show(inr(d * +v("slab")) + " tax saved", row("80DD deduction", inr(d)), "Old regime only. Needs a disability certificate; fixed deduction regardless of actual spending."); },
    u: function () { var d = +v("sev") ? 125000 : 75000; show(inr(d * +v("slab")) + " tax saved", row("80U deduction", inr(d)), "Old regime only. Needs a disability certificate from a medical authority."); },
    f12: function () { show("Ready to print", row("Rent", inr(n("rent"))) + row("LTC", inr(n("ltc"))) + row("Home loan interest", inr(n("hl"))) + row("80C / 80D / 80CCD(1B)", inr(n("c80")) + " / " + inr(n("d80")) + " / " + inr(n("nps"))), "Attach proofs as your employer asks."); },
    ifsc: function () {}, refund: function () {},
    rent: function () {
      var a = v("from").split("-"), b = v("to").split("-"), m = (b[0] - a[0]) * 12 + (b[1] - a[1]) + 1;
      show(m > 0 ? m + " receipts, " + inr(n("r") * m) + " total" : "Check the months", "", "Yearly rent " + inr(n("r") * 12) + (n("r") * 12 > 100000 ? ": landlord's PAN is required for HRA." : "."));
    }
  };
  var run = function () { try { calc[tool](); } catch (e) {} };
  var esc2 = function (x) { return String(x == null ? "" : x).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var ib = root.querySelector(".tx-ifsc");
  if (ib) ib.addEventListener("click", function () {
    var c = String(v("code")).toUpperCase().replace(/[^A-Z0-9]/g, "");
    if (!/^[A-Z]{4}0[A-Z0-9]{6}$/.test(c)) return show("Check the code", "", "An IFSC has 11 characters: 4 letters, a zero, then 6 letters or numbers.");
    out.innerHTML = "<p>Searching…</p>";
    fetch("https://ifsc.razorpay.com/" + c).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
      show(esc2(d.BANK), row("Branch", esc2(d.BRANCH)) + row("Address", esc2(d.ADDRESS)) + row("City / State", esc2(d.CITY) + ", " + esc2(d.STATE)) + row("MICR", esc2(d.MICR || "—")) + row("UPI / NEFT / RTGS / IMPS", [d.UPI, d.NEFT, d.RTGS, d.IMPS].map(function (x) { return x ? "Yes" : "No"; }).join(" / ")), "Source: Razorpay IFSC service (RBI data). Confirm with your bank before large transfers.");
    }).catch(function () { show("Not found", "", "No branch found for " + c + ", or the service is unavailable. Check the code on your cheque book or bank app."); });
  });
  var p12 = root.querySelector(".tx-print12");
  if (p12) p12.addEventListener("click", function () {
    var r = function (a, b) { return "<tr><td style='border:1px solid #333;padding:6px'>" + a + "</td><td style='border:1px solid #333;padding:6px'>" + b + "</td></tr>"; };
    var h = "<div style='font-family:sans-serif'><h2>FORM NO. 12BB</h2><p>Statement showing particulars of claims by an employee for deduction of tax</p><table style='border-collapse:collapse;width:100%'>" + r("Name of employee", esc2(v("en"))) + r("PAN of employee", "____________") + r("Financial year", esc2(v("fy"))) + r("House rent allowance: rent paid", inr(n("rent"))) + r("Name and address of landlord", esc2(v("ll"))) + r("PAN of landlord (if rent above ₹1 lakh)", "____________") + r("Leave travel concession", inr(n("ltc"))) + r("Interest on home loan", inr(n("hl"))) + r("Name and address of lender", esc2(v("lender"))) + r("PAN of lender", "____________") + r("80C", inr(n("c80"))) + r("80D", inr(n("d80"))) + r("80CCD(1B)", inr(n("nps"))) + "</table><p style='margin-top:24px'>Verification: I, ____________, do hereby certify that the information given above is complete and correct.</p><p>Place: ________ &nbsp; Date: ________ &nbsp; Signature: ____________</p></div>";
    var w = window.open("", "_blank"); if (!w) return; w.document.write("<title>Form 12BB</title>" + h); w.document.close(); w.focus(); w.print();
  });
  root.addEventListener("input", run); root.addEventListener("change", run); run();
  var p = root.querySelector(".tx-print");
  if (p) p.addEventListener("click", function () {
    var a = v("from").split("-").map(Number), b = v("to").split("-").map(Number), html = "", esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
    var cnt = (b[0] - a[0]) * 12 + (b[1] - a[1]) + 1;
    for (var i = 0; i < cnt && i < 36; i++) {
      var dt = new Date(a[0], a[1] - 1 + i, 1), label = dt.toLocaleString("en-IN", { month: "long", year: "numeric" });
      html += '<div style="border:1px solid #333;padding:16px;margin:12px 0;page-break-inside:avoid;font-family:sans-serif"><h3 style="margin:0 0 8px">Rent receipt – ' + label + "</h3><p>Received with thanks from <b>" + esc(v("tn")) + "</b> the sum of <b>" + inr(n("r")) + "</b> towards rent for <b>" + esc(v("ad")) + "</b> for " + label + ".</p><p>Landlord: <b>" + esc(v("ln")) + "</b> &nbsp; Landlord PAN: ____________ &nbsp; Signature: ____________</p></div>";
    }
    var w = window.open("", "_blank"); if (!w) return; w.document.write("<title>Rent receipts</title>" + html); w.document.close(); w.focus(); w.print();
    try { window.kwEvent && window.kwEvent("calculator_used", { label: "rent_receipts", page: location.pathname }); } catch (e) {}
  });
})();
