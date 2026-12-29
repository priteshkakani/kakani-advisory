"""Trust blocks for /fixed-deposits/: five promises, DICGC insurance explainer with a cover checker,
and a guides band (29 Dec 2026). Facts: DICGC cover Rs 5 lakh per depositor per bank, principal plus interest,
same right and same capacity; banks under RBI All-Inclusive Directions pay within 90 days; NBFC/corporate FDs not insured."""

PROMISES = [
 ("shield", "Insured", "Bank FDs are covered by DICGC up to ₹5 lakh per depositor per bank, principal and interest. We clearly flag NBFC and corporate FDs, which are not insured."),
 ("bank", "Regulated", "We list only banks and NBFCs regulated by the Reserve Bank of India, plus government-backed Post Office schemes, with the issuer's own rate card and credit rating where relevant."),
 ("user", "Direct", "You book directly with the bank or NBFC, in your own name, paying from your own account. We never collect or hold your money."),
 ("tag", "Free and unbiased", "Comparing and guidance are free. We show all eligible options and disclose any commission before you decide."),
 ("chat", "Human", "A real person, Pritesh Kakani, answers your questions on call or WhatsApp, usually within one working day."),
]

ICONS = {
 "shield": '<path d="M12 3l7 3v6c0 4.4-3 8.3-7 9-4-.7-7-4.6-7-9V6l7-3z"/><path d="M9 12l2 2 4-4"/>',
 "bank": '<path d="M3 10l9-6 9 6"/><path d="M5 10v8M9 10v8M15 10v8M19 10v8M3 20h18"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4-6 8-6s7 2 8 6"/>',
 "tag": '<path d="M3 12V4h8l10 10-8 8L3 12z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
 "chat": '<path d="M4 5h16v11H8l-4 4V5z"/>',
}

GUIDES = [
 ("DICGC claim process", "/blog/dicgc-claim-process/"), ("Form 15G and 15H for FD", "/blog/form-15g-15h-for-fd/"), ("How to open an FD online", "/blog/how-to-open-fd-online/"),
 ("Premature FD withdrawal", "/blog/premature-fd-withdrawal/"), ("How FD interest is calculated", "/blog/how-fd-interest-is-calculated/"), ("Cumulative vs non-cumulative FD", "/blog/cumulative-vs-non-cumulative-fd/"),
 ("FD nominee and claims", "/blog/fd-nomination-and-claim/"), ("FD auto-renewal", "/blog/fd-auto-renewal/"), ("Joint FD rules", "/blog/joint-fd-rules/"),
 ("Senior citizen FD guide", "/blog/senior-citizen-fd-guide/"), ("Tax on FD interest", "/blog/tax-on-fd-interest/"), ("Are small finance bank FDs safe?", "/blog/are-small-finance-bank-fds-safe/"),
 ("PF Form 19 download guide", "/blog/pf-form-19-download-guide/"), ("PF Form 31 advance", "/blog/pf-form-31-advance-withdrawal/"), ("PF Form 10C pension", "/blog/pf-form-10c-pension-withdrawal/"),
 ("EPF transfer (Form 13)", "/blog/epf-transfer-form-13-online/"), ("UAN activation and KYC", "/blog/uan-activation-and-kyc/"), ("TDS on EPF withdrawal", "/blog/epf-withdrawal-tds-rules/"),
 ("How to check EPF balance", "/blog/how-to-check-epf-balance/"), ("Debt funds vs FD", "/blog/debt-funds-vs-fd/"), ("FD minimum period", "/blog/fixed-deposit-minimum-period/"), ("FD minimum amount", "/blog/fixed-deposit-minimum-amount/"), ("NBFC fixed deposit", "/blog/nbfc-fixed-deposit/"), ("FD monthly income", "/blog/fd-monthly-income-scheme/"), ("EPF interest rate 2026", "/blog/epf-interest-rate/"), ("PF withdrawal rules", "/blog/pf-withdrawal-rules/"), ("EPF vs PPF", "/blog/epf-vs-ppf/"), ("FD interest by amount", "/fixed-deposits/interest/"), ("₹10 lakh FD interest per month", "/fixed-deposits/interest/10-lakh-fd-interest-per-month/"), ("₹1 lakh FD for 1 year", "/fixed-deposits/interest/1-lakh-fd-interest-for-1-year/"), ("Emergency fund: FD or liquid fund", "/blog/emergency-fund-fd-or-liquid-fund/"),
]


def _ic(k):
    return f'<svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[k]}</svg>'


def promises():
    cards = "".join(f'<div class="pm-card"><span class="pm-ic">{_ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in PROMISES)
    return f'''      <section class="section pm-sec" id="our-promises">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Why trust Kakani Wealth with your FD research</p><h2>Our 5 promises</h2></div>
          <div class="pm-grid">{cards}</div>
        </div>
      </section>
'''


def dicgc():
    rows = [("All your accounts at one bank in your own name (savings + FDs + RD)", "Added together, insured up to ₹5 lakh in total"),
            ("A joint FD with your spouse at the same bank", "A separate ₹5 lakh cover (different capacity)"),
            ("An FD for your minor child, with you as guardian", "A separate ₹5 lakh cover"),
            ("FDs at two different banks", "Up to ₹5 lakh at each bank"),
            ("Small finance, payments, regional rural and insured cooperative banks", "Covered like any commercial bank"),
            ("NBFC and corporate FDs, primary cooperative credit societies", "Not covered by DICGC")]
    tr = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows)
    return f'''      <section class="section section-alt dicgc-sec" id="dicgc">
        <div class="wrap dicgc-wrap">
          <div>
            <p class="eyebrow">Deposit insurance</p>
            <h2>Your bank FD is insured up to ₹5 lakh by DICGC</h2>
            <p>The Deposit Insurance and Credit Guarantee Corporation (DICGC) is a wholly owned subsidiary of the Reserve Bank of India. Every bank in India must insure its deposits with it, and the bank pays the premium, not you.</p>
            <ul class="dicgc-points">
              <li><b>₹5 lakh per depositor, per bank</b>, counting principal and interest together.</li>
              <li><b>Same protection</b> at public, private, small finance and insured cooperative banks.</li>
              <li><b>Paid within about 90 days</b> if RBI restricts withdrawals at a bank (All-Inclusive Directions), under the DICGC (Amendment) Act, 2021.</li>
              <li><b>Not covered:</b> NBFC and corporate FDs, which depend on the company's credit rating.</li>
            </ul>
            <div class="table-wrap"><table class="mk-table"><thead><tr><th>Your deposits</th><th>DICGC cover</th></tr></thead><tbody>{tr}</tbody></table></div>
            <p class="info-note">Check whether a bank is insured on the official DICGC website, dicgc.org.in. <a href="/blog/dicgc-claim-process/">How a DICGC claim is paid →</a></p>
          </div>
          <div class="dicgc-calc" id="dicgc-calc">
            <h3>Is all of my money insured?</h3>
            <p class="oa-small">Add what you hold at <b>one bank</b> in your own name, including interest earned so far.</p>
            <label>Savings and current account balance (₹)<input inputmode="numeric" data-k="sav" placeholder="e.g. 150000" /></label>
            <label>Fixed deposits, with interest (₹)<input inputmode="numeric" data-k="fd" placeholder="e.g. 400000" /></label>
            <label>Recurring deposits (₹)<input inputmode="numeric" data-k="rd" placeholder="0" /></label>
            <div class="dicgc-out" role="status" aria-live="polite"><p>Enter your balances to see how much is insured.</p></div>
          </div>
        </div>
      </section>
      <script>(function(){{var b=document.getElementById("dicgc-calc");if(!b)return;var f=function(n){{return "₹"+Math.round(n).toLocaleString("en-IN")}};b.addEventListener("input",function(){{var t=0;b.querySelectorAll("input").forEach(function(i){{var v=+(i.value||"").replace(/[^0-9.]/g,"");if(v>0)t+=v}});var o=b.querySelector(".dicgc-out");if(!t){{o.innerHTML="<p>Enter your balances to see how much is insured.</p>";return}}var ins=Math.min(t,500000),un=t-ins;o.innerHTML="<p class=\\"dc-big\\">"+f(ins)+" insured</p>"+(un>0?"<p class=\\"dc-warn\\">"+f(un)+" is above the ₹5 lakh limit at this bank. Move it to another bank, or into a joint FD (a different capacity), to keep it insured.</p>":"<p class=\\"dc-ok\\">All of your "+f(t)+" at this bank is within the DICGC limit.</p>");try{{window.kwEvent&&window.kwEvent("calculator_used",{{label:"dicgc_check",page:"/fixed-deposits/"}})}}catch(e){{}}}});}})();</script>
'''


def guides():
    links = "".join(f'<a href="{u}">{t}</a>' for t, u in GUIDES)
    return f'''      <section class="section fd-guides" id="fd-guides">
        <div class="wrap">
          <div class="section-head"><p class="eyebrow">Step-by-step guides</p><h2>FD, EPF and PF guides</h2><p>Practical how-tos with steps, forms, tables and FAQs. <a href="/blog/category/deposits/">All deposit guides →</a> · <a href="/blog/category/epf/">All EPF and PF guides →</a></p></div>
          <div class="fd-guide-grid">{links}</div>
        </div>
      </section>
'''


def enhance(rel, html):
    if rel != "fixed-deposits/index.html" or 'id="our-promises"' in html:
        return html
    i = html.find("<main"); j = html.find("</section>", i) + len("</section>")
    html = html[:j] + "\n" + promises() + html[j:]
    k = html.rfind('<section class="regulatory"', 0, html.rfind("</main>"))
    if k < 0: k = html.rfind("</main>")
    return html[:k] + dicgc() + guides() + html[k:]
