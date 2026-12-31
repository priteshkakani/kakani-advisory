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
    rent: function () {
      var a = v("from").split("-"), b = v("to").split("-"), m = (b[0] - a[0]) * 12 + (b[1] - a[1]) + 1;
      show(m > 0 ? m + " receipts, " + inr(n("r") * m) + " total" : "Check the months", "", "Yearly rent " + inr(n("r") * 12) + (n("r") * 12 > 100000 ? ": landlord's PAN is required for HRA." : "."));
    }
  };
  var run = function () { try { calc[tool](); } catch (e) {} };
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
