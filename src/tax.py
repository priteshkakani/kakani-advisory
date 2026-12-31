"""Tax section (Tax2win-style) added 1 Jan 2027: services, browser-only tools, calendar.
Honesty rules: Kakani is not a CA firm and not an ITD-authorised e-return intermediary. Simple returns are prepared
by our team with the client filing/e-verifying on the official portal; audits, notices, NRI, GST go to an independent
Chartered Accountant whom the client pays directly (ICAI rules bar fee-sharing). No portal passwords, no PAN in forms.
Rates: FY 2026-27 new regime slabs, ₹75,000 standard deduction, rebate to ₹12 lakh; equity LTCG 12.5% over ₹1.25 lakh, STCG 20%."""
import html as H
import build as B
import market as M
import products as _P

E = H.escape
SERVICES = [
 ("itr-filing", "Expert-assisted ITR filing", "Salaried, pensioners, interest and rental income",
  "We prepare your return from Form 16, AIS and 26AS, choose the better regime, and walk you through filing and e-verification on the income tax portal.",
  ["Pick the right ITR form and tax regime", "Match income with AIS and Form 26AS", "Claim every deduction you are eligible for", "Review before you file; you submit and e-verify with Aadhaar OTP", "Help with refund tracking"],
  ["Form 16 from employer", "AIS and Form 26AS (downloaded by you)", "Interest certificates, rent receipts, investment proofs", "Home loan certificate if any"]),
 ("capital-gains-fno-tax", "Capital gains and F&O tax filing", "Investors and traders: shares, mutual funds, F&O, intraday",
  "Built by a full-time F&O trader: we compute capital gains from your broker's tax P&L, treat F&O as business income, work out turnover and tell you if a tax audit is needed.",
  ["Equity STCG at 20% and LTCG at 12.5% above ₹1.25 lakh", "F&O and intraday reported in ITR-3 as business income", "Turnover calculation and audit check", "Carry forward of losses (8 years for business, capital losses)", "Audit cases handled by an independent CA"],
  ["Broker tax P&L and ledger (Zerodha, Groww, Upstox, Dhan, Angel One and others)", "Capital gains statement from CAMS/KFintech for mutual funds", "Previous year's ITR if losses were carried forward"]),
 ("tax-planning", "Free tax-saving review", "Anyone choosing between old and new regime",
  "A 15-minute call to compare regimes on your real numbers and plan 80C, 80D and NPS only where they actually save tax.",
  ["Old vs new regime comparison", "80C, 80D, 80CCD(1B) and HRA check", "Salary structure tips", "Advance tax plan if needed"],
  ["Salary slip or CTC break-up", "List of investments and insurance"]),
 ("revised-belated-updated-return", "Revised, belated and updated returns (ITR-U)", "Missed the deadline or made a mistake",
  "We explain which option applies to you, the late fee or additional tax, and prepare the return for you to file.",
  ["Belated return after the due date (late fee under 234F)", "Revised return to fix errors", "Updated return (ITR-U) within the allowed window, with additional tax", "Interest under 234A, 234B, 234C worked out"],
  ["Original ITR acknowledgement if filed", "AIS / 26AS"]),
 ("income-tax-notice", "Income tax notice help", "Received an intimation or notice",
  "We read the notice with you and explain what it means. Replies to scrutiny and demand notices are handled by an independent Chartered Accountant.",
  ["Explain 143(1) intimations and mismatches", "Rectification requests for simple errors", "Connect you with an independent CA for scrutiny, demand and reassessment", "You pay the CA directly; we take no share of their fee"],
  ["Copy of the notice", "ITR filed for that year", "AIS / 26AS"]),
 ("nri-tax-filing", "NRI tax filing", "NRIs with Indian income",
  "Residential status, TDS refunds on NRO interest and property sale, and DTAA relief are handled with an independent Chartered Accountant.",
  ["Residential status check", "NRO interest and rental income", "Capital gains on Indian assets", "DTAA guidance through a CA"],
  ["Passport travel dates", "NRO statements, Form 16A", "Property sale documents"]),
 ("gst-services", "GST registration and returns", "Small businesses and freelancers",
  "We help you decide whether you need GST and connect you with an independent GST practitioner or CA for registration and monthly or quarterly returns.",
  ["Threshold check (₹20 lakh services / ₹40 lakh goods in most states)", "Registration through a GST practitioner or CA", "GSTR-1 and GSTR-3B filing through them"],
  ["PAN and Aadhaar of proprietor (shared with the practitioner, not on our site)", "Business address proof", "Bank details"]),
 ("huf-registration", "HUF formation guidance", "Families planning an HUF for tax",
  "We explain how a Hindu Undivided Family works, the deed, HUF PAN and bank account, and when it actually saves tax.",
  ["Is an HUF worth it for you?", "HUF deed format and signatories", "Applying for HUF PAN and bank account", "Investing in the HUF's name"],
  ["Details of the Karta and members"]),
]

TOOLS = [
 ("itr-form-selector", "Which ITR form?", "Answer 6 questions to find ITR-1, 2, 3 or 4."),
 ("late-filing-fee-calculator", "Late filing fee (234F)", "Fee and interest if you file after the due date."),
 ("80c-calculator", "80C deduction planner", "Add EPF, PPF, ELSS, insurance and more; see tax saved."),
 ("80d-calculator", "80D health insurance deduction", "Deduction for self, family and parents, including seniors."),
 ("advance-tax-calculator", "Advance tax calculator", "Instalments due on 15 June, Sept, Dec and March."),
 ("capital-gains-tax-calculator", "Equity capital gains tax", "STCG 20%, LTCG 12.5% above ₹1.25 lakh."),
 ("fno-turnover-calculator", "F&O turnover and audit check", "Turnover from your trades and whether audit may apply."),
 ("crypto-tax-calculator", "Crypto (VDA) tax", "30% tax plus cess and 1% TDS."),
 ("rent-receipt-generator", "Rent receipt generator", "Printable monthly rent receipts for HRA."),
]

LINKED = [("Income tax calculator (old vs new)", "/calculators/income-tax-calculator/"), ("HRA exemption", "/calculators/hra-calculator/"),
          ("Salary (CTC to in-hand)", "/calculators/salary-calculator/"), ("TDS on FD interest", "/calculators/tds-calculator/"),
          ("Gratuity", "/calculators/gratuity-calculator/"), ("GST calculator", "/calculators/gst-calculator/"), ("ELSS", "/calculators/elss-calculator/"), ("NPS", "/calculators/nps-calculator/")]

NOTE = ("Kakani Financial Services is not a firm of Chartered Accountants and is not an e-return intermediary authorised by the Income Tax Department. "
        "We help you prepare your return; you file and e-verify it on incometax.gov.in. Audits, notices, NRI and GST matters are handled by an independent "
        "Chartered Accountant or GST practitioner whom you engage and pay directly. We never ask for your income tax portal password, OTP or bank details.")


def tax_form(service, title="Get tax help"):
    opts = "".join(f'<option{" selected" if n == service else ""}>{E(n)}</option>' for _, n, *_ in SERVICES)
    inc = "".join(f"<option>{x}</option>" for x in ["Salary / pension", "Salary + capital gains", "F&O / intraday trading", "Business or profession", "Rental income", "NRI", "Not sure"])
    return f'''<form class="contact-form lead-form" data-kind="tax" data-pkey="tax">
            <h3>{title}</h3>
            <label>Full name<input name="name" required autocomplete="name" /></label>
            <div class="form-row"><label>Mobile<input name="phone" type="tel" required autocomplete="tel" pattern="[+0-9 ]{{10,}}" /></label>
            <label><span>Email <span class="opt">(optional)</span></span><input name="email" type="email" autocomplete="email" /></label></div>
            <label>Service<select name="product" required>{opts}</select></label>
            <label>Your income type<select name="employment"><option value="">Select</option>{inc}</select></label>
            {_P.HONEYPOT}{_P.CONSENT_HTML}
            <button class="btn btn-accent" type="submit">Request a call back</button>
            <p class="form-note">Free first call. Any fee is quoted upfront before work starts. Don't share PAN, Aadhaar or passwords here.</p>
          </form>'''


def _svc_page(slug, name, who, lede, inc, docs):
    other = "".join(f'<a href="/tax/{s}/">{n}</a>' for s, n, *_ in SERVICES if s != slug)
    faqs = [("Do you file the return for me?", "We prepare it with you and you submit it on the income tax portal and e-verify with Aadhaar OTP, so you stay in control of your login."),
            ("What does it cost?", "The first call is free. For filing help we quote a fixed fee upfront based on your income types. CA services are quoted and billed by the CA."),
            ("Is my data safe?", "Share documents only on a call or by the secure channel we agree; never send passwords or OTPs. We keep only what is needed for your return.")]
    main = f'''    <main data-product="tax">
{M.hero("Tax", name, lede, [("Tax", "/tax/"), (name, None)], "#tax-lead", "Get a call back")}
      <section class="section"><div class="wrap fa-wrap">
        <article class="fa-main">
          <p class="eyebrow">Best for</p><p><b>{E(who)}</b></p>
          <h2>What's included</h2><ul class="tick-list">{"".join(f"<li>{E(x)}</li>" for x in inc)}</ul>
          <h2>Keep these ready</h2><ul>{"".join(f"<li>{E(x)}</li>" for x in docs)}</ul>
          <h2>How it works</h2><ol class="steps-ol"><li>Request a call back below.</li><li>15-minute call to understand your income and confirm the fee.</li><li>Share documents securely; we prepare and review the return with you.</li><li>You file and e-verify on incometax.gov.in; we help you track the refund.</li></ol>
          <p class="info-note">{E(NOTE)}</p>
        </article>
        <aside class="fa-side" id="tax-lead"><div class="fa-card">{tax_form(name)}</div></aside>
      </div></section>
{M.faq_block(faqs)}
      <section class="section fd-guides"><div class="wrap"><div class="section-head"><h2>Other tax services</h2></div><div class="fd-guide-grid">{other}</div></div></section>
{B.disclaimer()}
    </main>'''
    B.write(f"tax/{slug}/index.html", B.page(f"{name} | Kakani Wealth Tax", lede[:155], main))


TOOL_UI = {
 "itr-form-selector": '''<div class="tx-tool" data-tool="itr"><label>Residential status<select data-k="res"><option value="r">Resident</option><option value="n">Non-resident (NRI)</option></select></label>
  <label>Total income this year<select data-k="inc"><option value="lo">Up to ₹50 lakh</option><option value="hi">Above ₹50 lakh</option></select></label>
  <label>Business, profession, F&O or intraday income?<select data-k="biz"><option value="no">No</option><option value="pres">Yes, under presumptive scheme (44AD/44ADA)</option><option value="yes">Yes, regular books (incl. F&O/intraday)</option></select></label>
  <label>Capital gains (shares, funds, property)?<select data-k="cg"><option value="no">No</option><option value="small">Only equity LTCG up to ₹1.25 lakh</option><option value="yes">Yes, other capital gains or losses</option></select></label>
  <label>More than one house property?<select data-k="hp"><option value="no">No</option><option value="yes">Yes</option></select></label>
  <label>Foreign assets/income, company director or unlisted shares?<select data-k="for"><option value="no">No</option><option value="yes">Yes</option></select></label></div>''',
 "late-filing-fee-calculator": '''<div class="tx-tool" data-tool="late"><label>Total income (₹)<input data-k="inc" inputmode="numeric" value="800000"></label><label>Tax still payable after TDS and advance tax (₹)<input data-k="due" inputmode="numeric" value="20000"></label><label>Months late after the due date<input data-k="m" inputmode="numeric" value="3"></label></div>''',
 "80c-calculator": '''<div class="tx-tool" data-tool="80c"><label>EPF (employee share) (₹)<input data-k="a" inputmode="numeric" value="60000"></label><label>PPF (₹)<input data-k="b" inputmode="numeric" value="0"></label><label>ELSS (₹)<input data-k="c" inputmode="numeric" value="30000"></label><label>Life insurance premium (₹)<input data-k="d" inputmode="numeric" value="20000"></label><label>Home loan principal (₹)<input data-k="e" inputmode="numeric" value="0"></label><label>Children's tuition fees (₹)<input data-k="f" inputmode="numeric" value="0"></label><label>Tax saver FD, NSC, SSY (₹)<input data-k="g" inputmode="numeric" value="0"></label><label>Your slab (old regime)<select data-k="slab"><option value="0.052">5%</option><option value="0.208" selected>20%</option><option value="0.312">30%</option></select></label></div>''',
 "80d-calculator": '''<div class="tx-tool" data-tool="80d"><label>Premium for self, spouse, children (₹)<input data-k="s" inputmode="numeric" value="18000"></label><label>Are you or your spouse 60+?<select data-k="ss"><option value="0">No</option><option value="1">Yes</option></select></label><label>Premium for parents (₹)<input data-k="p" inputmode="numeric" value="30000"></label><label>Is a parent 60+?<select data-k="ps"><option value="0">No</option><option value="1" selected>Yes</option></select></label><label>Preventive health check-up (₹)<input data-k="c" inputmode="numeric" value="3000"></label><label>Your slab (old regime)<select data-k="slab"><option value="0.052">5%</option><option value="0.208" selected>20%</option><option value="0.312">30%</option></select></label></div>''',
 "advance-tax-calculator": '''<div class="tx-tool" data-tool="adv"><label>Estimated total tax for the year (₹)<input data-k="t" inputmode="numeric" value="150000"></label><label>TDS / TCS expected (₹)<input data-k="tds" inputmode="numeric" value="40000"></label><label>Opted for presumptive scheme (44AD/44ADA)?<select data-k="pres"><option value="0">No</option><option value="1">Yes</option></select></label></div>''',
 "capital-gains-tax-calculator": '''<div class="tx-tool" data-tool="cg"><label>Short-term gains on listed shares / equity funds (₹)<input data-k="st" inputmode="numeric" value="50000"></label><label>Long-term gains on listed shares / equity funds (₹)<input data-k="lt" inputmode="numeric" value="200000"></label></div>''',
 "fno-turnover-calculator": '''<div class="tx-tool" data-tool="fno"><label>Total of profits on all F&O trades (₹)<input data-k="p" inputmode="numeric" value="600000"></label><label>Total of losses on all F&O trades, as a positive number (₹)<input data-k="l" inputmode="numeric" value="900000"></label><label>Premium received on options sold (₹)<input data-k="prem" inputmode="numeric" value="0"></label><label>Other total income (₹)<input data-k="oth" inputmode="numeric" value="600000"></label></div>''',
 "crypto-tax-calculator": '''<div class="tx-tool" data-tool="vda"><label>Sale value (₹)<input data-k="s" inputmode="numeric" value="200000"></label><label>Cost of acquisition (₹)<input data-k="c" inputmode="numeric" value="150000"></label></div>''',
 "rent-receipt-generator": '''<div class="tx-tool" data-tool="rent"><label>Tenant name<input data-k="tn" value=""></label><label>Landlord name<input data-k="ln" value=""></label><label>Rented property address<input data-k="ad" value=""></label><label>Monthly rent (₹)<input data-k="r" inputmode="numeric" value="15000"></label><label>From month<input data-k="from" type="month" value="2026-04"></label><label>To month<input data-k="to" type="month" value="2027-03"></label><p class="oa-small">Landlord's PAN is needed if yearly rent is above ₹1 lakh: write it on the printed receipts. Nothing you type here leaves your browser.</p><button type="button" class="btn btn-accent tx-print">Print receipts</button></div>''',
}

TOOL_FAQ = {
 "itr-form-selector": [("Can I use ITR-1 with capital gains?", "Only if the only gain is long-term gain on listed equity or equity funds up to ₹1.25 lakh; otherwise use ITR-2 (or ITR-3 with business income).")],
 "late-filing-fee-calculator": [("What is the late fee?", "₹5,000 under section 234F if you file after the due date, reduced to ₹1,000 if total income is up to ₹5 lakh. Interest of 1% a month under 234A applies on unpaid tax.")],
 "80c-calculator": [("Is 80C available in the new regime?", "No. 80C deductions apply only under the old regime.")],
 "80d-calculator": [("What are the 80D limits?", "₹25,000 for self and family (₹50,000 if anyone is 60+) plus ₹25,000 for parents (₹50,000 if a parent is 60+). Preventive check-up up to ₹5,000 is within these limits.")],
 "advance-tax-calculator": [("Who must pay advance tax?", "Anyone whose tax after TDS is ₹10,000 or more in the year, except resident senior citizens with no business income.")],
 "capital-gains-tax-calculator": [("Is the ₹1.25 lakh exemption per stock?", "No, it is for your total equity long-term gains in the year.")],
 "fno-turnover-calculator": [("How is F&O turnover calculated?", "Per the ICAI Guidance Note, add the absolute value of profit and loss on every trade (and premium on options sold). Audit is generally needed if turnover exceeds ₹10 crore; smaller cases can need audit under presumptive rules, so confirm with a CA.")],
 "crypto-tax-calculator": [("Can crypto losses be set off?", "No. Losses on one crypto asset cannot be set off against any other income or carried forward.")],
 "rent-receipt-generator": [("Do I need rent receipts?", "Employers usually ask for them to give HRA exemption under the old regime.")],
}


def _tool_page(slug, name, desc):
    others = "".join(f'<a href="/tax/tools/{s}/">{n}</a>' for s, n, _ in TOOLS if s != slug)
    main = f'''    <main data-product="tax">
{M.hero("Tax tools", name, desc + " Free, runs in your browser; nothing is saved.", [("Tax", "/tax/"), ("Tools", "/tax/tools/"), (name, None)], "#tool", "Use the tool")}
      <section class="section" id="tool"><div class="wrap fa-wrap">
        <article class="fa-main"><div class="fa-card">{TOOL_UI[slug]}<div class="tx-out" role="status" aria-live="polite"></div></div>
          <p class="info-note">Based on income tax rules for FY 2026-27 as we understand them; for guidance only. From 1 April 2026 the Income-tax Act, 2025 applies and some section numbers have changed; we use the familiar names. Check figures with the official portal or a Chartered Accountant before filing.</p></article>
        <aside class="fa-side" id="tax-lead"><div class="fa-card">{tax_form("Expert-assisted ITR filing", "Want us to check it?")}</div></aside>
      </div></section>
{M.faq_block(TOOL_FAQ[slug])}
      <section class="section fd-guides"><div class="wrap"><div class="section-head"><h2>More tax tools</h2></div><div class="fd-guide-grid">{others}</div></div></section>
{B.disclaimer()}
    </main>
    <script src="/assets/tax.js" defer></script>'''
    B.write(f"tax/tools/{slug}/index.html", B.page(f"{name}: Free Online Tool (FY 2026-27) | Kakani Wealth", desc, main))


CAL = [("15 March 2027", "Last advance tax instalment for FY 2026-27 (100%)"), ("31 March 2027", "Last day for old-regime tax-saving investments (80C, 80D, NPS) for FY 2026-27"),
       ("15 June 2027", "First advance tax instalment for FY 2027-28 (15%); Form 16 usually issued by employers"), ("31 July 2027", "Usual ITR due date for individuals not needing audit (check CBDT notifications for extensions)"),
       ("15 September 2027", "Second advance tax instalment (45%)"), ("31 October 2027", "Usual ITR due date for audit cases"),
       ("15 December 2027", "Third advance tax instalment (75%)"), ("31 December 2027", "Usual last date for belated or revised return (confirm current rules)")]


def hub():
    svc = "".join(f'<a class="blog-card" href="/tax/{s}/"><h3>{E(n)}</h3><p>{E(w)}</p><span class="blog-cm">Learn more →</span></a>' for s, n, w, *_ in SERVICES)
    tools = "".join(f'<a href="/tax/tools/{s}/">{n}</a>' for s, n, _ in TOOLS) + "".join(f'<a href="{u}">{n}</a>' for n, u in LINKED)
    cal = "".join(f"<tr><td>{d}</td><td>{t}</td></tr>" for d, t in CAL)
    trust = [("Built by an investor and F&O trader", "Pritesh Kakani (IIT Kharagpur) files his own capital gains and F&O returns."),
             ("You stay in control", "You file and e-verify on the official portal. We never ask for your password or OTP."),
             ("Fee told upfront", "Free first call; a fixed quote before any work starts."),
             ("Honest referrals", "CA-only work goes to an independent CA you pay directly; we take no cut.")]
    tr = "".join(f'<div class="pm-card"><h3>{a}</h3><p>{b}</p></div>' for a, b in trust)
    main = f'''    <main data-product="tax">
{M.hero("Tax", "Income tax filing, planning and tools", "Expert-assisted ITR filing, capital gains and F&O returns, free tax-saving review and 17 free tax calculators. Built for salaried people, investors and traders.", [("Tax", None)], "#tax-lead", "Get tax help")}
      <section class="section pm-sec"><div class="wrap"><div class="pm-grid tx-trust">{tr}</div></div></section>
      <section class="section"><div class="wrap"><div class="section-head"><p class="eyebrow">Services</p><h2>How we can help</h2></div><div class="blog-grid">{svc}</div></div></section>
      <section class="section section-alt fd-guides" id="tax-tools"><div class="wrap"><div class="section-head"><p class="eyebrow">Free tools</p><h2>Tax calculators and utilities</h2><p><a href="/tax/tools/">All tax tools →</a></p></div><div class="fd-guide-grid">{tools}</div></div></section>
      <section class="section"><div class="wrap fa-wrap">
        <div><h2>Tax calendar 2027</h2><div class="table-wrap"><table class="mk-table"><thead><tr><th>Date</th><th>What's due</th></tr></thead><tbody>{cal}</tbody></table></div>
          <h2>Guides</h2><ul><li><a href="/blog/how-to-file-itr-online/">How to file ITR online, step by step</a></li><li><a href="/blog/which-itr-form-to-file/">Which ITR form to file</a></li><li><a href="/blog/fno-income-tax-itr-3/">F&O income tax and ITR-3</a></li><li><a href="/blog/itr-u-updated-return/">Updated return (ITR-U)</a></li><li><a href="/blog/ais-form-26as-explained/">AIS and Form 26AS explained</a></li><li><a href="/blog/income-tax-refund-status/">Check your refund status</a></li><li><a href="/blog/income-tax-notice-143-1/">Intimation under 143(1)</a></li><li><a href="/blog/category/tax/">All tax guides →</a></li></ul>
          <p class="info-note">{E(NOTE)}</p></div>
        <aside class="fa-side" id="tax-lead"><div class="fa-card">{tax_form("Expert-assisted ITR filing")}</div></aside>
      </div></section>
{B.disclaimer()}
    </main>'''
    B.write("tax/index.html", B.page("Income Tax Filing, Planning and Free Tax Calculators | Kakani Wealth",
            "Expert-assisted ITR filing, capital gains and F&O tax returns, free tax-saving review, tax calendar 2027 and 17 free income tax tools.", main))
    tl = "".join(f'<a class="blog-card" href="/tax/tools/{s}/"><h3>{n}</h3><p>{d}</p><span class="blog-cm">Open →</span></a>' for s, n, d in TOOLS) + \
         "".join(f'<a class="blog-card" href="{u}"><h3>{n}</h3><p>Calculator</p><span class="blog-cm">Open →</span></a>' for n, u in LINKED)
    main2 = f'''    <main>
{M.hero("Tax", "Free tax tools", "Income tax, deductions, capital gains, F&O, crypto, advance tax and rent receipts. All free and private.", [("Tax", "/tax/"), ("Tools", None)], "#tools", "Browse tools")}
      <section class="section" id="tools"><div class="wrap"><div class="blog-grid">{tl}</div></div></section>
{B.disclaimer()}
    </main>'''
    B.write("tax/tools/index.html", B.page("Free Income Tax Tools: 80C, 80D, Advance Tax, ITR Form, F&O Turnover | Kakani Wealth",
            "17 free tax tools: ITR form selector, 234F late fee, 80C, 80D, advance tax, capital gains, F&O turnover, crypto tax and rent receipts.", main2))


def build_all():
    for s in SERVICES: _svc_page(*s)
    for s, n, d in TOOLS: _tool_page(s, n, d)
    hub()
