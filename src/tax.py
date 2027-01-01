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
 ("tds-returns-filing", "TDS returns filing", "Employers, landlords' tenants, businesses deducting TDS",
  "Quarterly TDS returns (24Q for salary, 26Q for others), Form 16/16A and corrections, handled with an independent CA or tax practitioner.",
  ["TAN check and TDS rates", "Quarterly 24Q/26Q returns (due 31 Jul, 31 Oct, 31 Jan, 31 May)", "Form 16 and 16A generation", "Correction returns for mismatches", "Form 26QB/26QC for property purchase and rent above ₹50,000 a month"],
  ["TAN", "Challans of TDS paid", "Deductee details"]),
 ("digital-signature-certificate", "Digital Signature Certificate (DSC)", "Directors, professionals, GST and MCA filers",
  "Class 3 DSC issued by a licensed Certifying Authority, with Aadhaar-based or video verification. We guide you to a licensed issuer.",
  ["Which DSC class and validity you need", "Signing vs signing + encryption", "Aadhaar eKYC or PAN-based verification", "USB token setup"],
  ["PAN, Aadhaar (given to the issuer only)", "Photo and email/mobile"]),
 ("pan-card-services", "PAN card services", "New PAN, corrections, e-PAN, Aadhaar linking",
  "Step-by-step help to apply for a new PAN, instant e-PAN with Aadhaar, corrections and linking Aadhaar. All applications are made by you on official portals.",
  ["Instant e-PAN free on the income tax portal with Aadhaar", "New PAN or correction through Protean (NSDL) or UTIITSL", "Linking Aadhaar with PAN (fee applies after the deadline)", "PAN for minors, HUF, firms"],
  ["Aadhaar with linked mobile", "Photo and signature for physical PAN"]),
 ("company-registration", "Company and LLP registration", "Founders starting a business",
  "Private limited company (SPICe+) or LLP (FiLLiP) registration on the MCA portal, done by an independent CA or Company Secretary.",
  ["Choosing proprietorship, LLP or private limited", "Name approval", "DSC and DIN for directors", "Incorporation, PAN, TAN, bank account"],
  ["Directors' KYC (to the CA/CS)", "Registered office proof"]),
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
 ("house-property-calculator", "House property income", "Taxable income from a let-out or self-occupied home."),
 ("leave-encashment-calculator", "Leave encashment exemption", "Tax-free leave encashment at retirement or resignation."),
 ("transport-allowance-calculator", "Transport allowance", "Exempt and taxable transport allowance."),
 ("80tta-calculator", "80TTA / 80TTB interest deduction", "Savings and deposit interest deduction, including seniors."),
 ("80dd-calculator", "80DD disabled dependant", "Deduction for a dependant with disability."),
 ("80u-calculator", "80U self disability", "Deduction for a person with disability."),
 ("form-12bb-generator", "Form 12BB generator", "Printable investment declaration for your employer."),
 ("ifsc-code-search", "IFSC code search", "Find bank, branch and address from an IFSC."),
 ("tax-refund-status", "Tax refund status", "How to check your refund on the official portal."),
]

LINKED = [("Tax saving (ELSS) calculator", "/calculators/elss-calculator/"), ("NSC", "/calculators/nsc-calculator/"), ("SSY", "/calculators/sukanya-samriddhi-yojana-calculator/"), ("Simple interest", "/calculators/simple-interest-calculator/"), ("Compound interest", "/calculators/compound-interest-calculator/"),
          ("Income tax calculator (old vs new)", "/calculators/income-tax-calculator/"), ("HRA exemption", "/calculators/hra-calculator/"),
          ("Salary (CTC to in-hand)", "/calculators/salary-calculator/"), ("TDS on FD interest", "/calculators/tds-calculator/"),
          ("Gratuity", "/calculators/gratuity-calculator/"), ("GST calculator", "/calculators/gst-calculator/"), ("NPS", "/calculators/nps-calculator/")]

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
            <p class="form-note">Free first call. <a href="/tax/pricing/">See pricing</a>. Don't share PAN, Aadhaar or passwords here.</p>
          </form>'''


SVC_PRICE = {"itr-filing": "From ₹1,999", "capital-gains-fno-tax": "₹5,999 (capital gains) · ₹6,999 (F&O trader)", "tax-planning": "Free",
 "revised-belated-updated-return": "₹999 revised/belated · ₹2,499 ITR-U", "income-tax-notice": "Free for our clients · ₹999 rectification · scrutiny quoted by CA",
 "nri-tax-filing": "Quoted by the CA", "gst-services": "Quoted by the GST practitioner / CA", "tds-returns-filing": "Quoted by the CA", "digital-signature-certificate": "Issuer's price",
 "pan-card-services": "₹299 + government fee", "company-registration": "Quoted by the CA / CS", "huf-registration": "₹1,499"}


def _svc_page(slug, name, who, lede, inc, docs):
    other = "".join(f'<a href="/tax/{s}/">{n}</a>' for s, n, *_ in SERVICES if s != slug)
    faqs = [("Do you file the return for me?", "We prepare it with you and you submit it on the income tax portal and e-verify with Aadhaar OTP, so you stay in control of your login."),
            ("What does it cost?", "See our pricing page: filing plans from ₹1,999, add-ons listed. CA services are quoted and billed by the CA."),
            ("Is my data safe?", "Share documents only on a call or by the secure channel we agree; never send passwords or OTPs. We keep only what is needed for your return.")]
    main = f'''    <main data-product="tax">
{M.hero("Tax", name, lede, [("Tax", "/tax/"), (name, None)], "#tax-lead", "Get a call back")}
      <section class="section"><div class="wrap fa-wrap">
        <article class="fa-main">
          <div class="svc-meta"><div><p class="eyebrow">Best for</p><p><b>{E(who)}</b></p></div><div><p class="eyebrow">Price</p><p><b>{E(SVC_PRICE.get(slug, "On request"))}</b> · <a href="/tax/pricing/">All prices</a></p></div></div>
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

TOOL_UI.update({
 "house-property-calculator": '''<div class="tx-tool" data-tool="hp"><label>Property type<select data-k="t"><option value="let">Let out</option><option value="self">Self-occupied</option></select></label><label>Annual rent received (₹)<input data-k="rent" inputmode="numeric" value="240000"></label><label>Municipal tax paid (₹)<input data-k="mun" inputmode="numeric" value="10000"></label><label>Home loan interest for the year (₹)<input data-k="int" inputmode="numeric" value="250000"></label><label>Regime<select data-k="reg"><option value="old">Old</option><option value="new">New</option></select></label></div>''',
 "leave-encashment-calculator": '''<div class="tx-tool" data-tool="leave"><label>Employer<select data-k="gov"><option value="0">Private / non-government</option><option value="1">Central or state government</option></select></label><label>Leave encashment received (₹)<input data-k="rec" inputmode="numeric" value="900000"></label><label>Average monthly salary (basic + DA) of last 10 months (₹)<input data-k="sal" inputmode="numeric" value="80000"></label><label>Years of service<input data-k="yrs" inputmode="numeric" value="20"></label><label>Leave allowed per year (days, max 30 counted)<input data-k="lpy" inputmode="numeric" value="30"></label><label>Leave availed during service (days)<input data-k="used" inputmode="numeric" value="300"></label></div>''',
 "transport-allowance-calculator": '''<div class="tx-tool" data-tool="ta"><label>Transport allowance per month (₹)<input data-k="ta" inputmode="numeric" value="3200"></label><label>Are you blind, deaf and dumb, or orthopedically handicapped (lower limbs)?<select data-k="dis"><option value="0">No</option><option value="1">Yes</option></select></label></div>''',
 "80tta-calculator": '''<div class="tx-tool" data-tool="tta"><label>Age<select data-k="sr"><option value="0">Below 60</option><option value="1">60 or above</option></select></label><label>Savings account interest (₹)<input data-k="sb" inputmode="numeric" value="14000"></label><label>FD / RD / post office deposit interest (₹)<input data-k="fd" inputmode="numeric" value="60000"></label><label>Your slab (old regime)<select data-k="slab"><option value="0.052">5%</option><option value="0.208" selected>20%</option><option value="0.312">30%</option></select></label></div>''',
 "80dd-calculator": '''<div class="tx-tool" data-tool="dd"><label>Disability of dependant<select data-k="sev"><option value="0">40% to 79%</option><option value="1">80% or more (severe)</option></select></label><label>Your slab (old regime)<select data-k="slab"><option value="0.052">5%</option><option value="0.208" selected>20%</option><option value="0.312">30%</option></select></label></div>''',
 "80u-calculator": '''<div class="tx-tool" data-tool="u"><label>Your disability<select data-k="sev"><option value="0">40% to 79%</option><option value="1">80% or more (severe)</option></select></label><label>Your slab (old regime)<select data-k="slab"><option value="0.052">5%</option><option value="0.208" selected>20%</option><option value="0.312">30%</option></select></label></div>''',
 "form-12bb-generator": '''<div class="tx-tool" data-tool="f12"><label>Employee name<input data-k="en"></label><label>Financial year<input data-k="fy" value="2026-27"></label><label>Rent paid in the year (₹)<input data-k="rent" inputmode="numeric" value="0"></label><label>Landlord name and address<input data-k="ll"></label><label>Leave travel concession claimed (₹)<input data-k="ltc" inputmode="numeric" value="0"></label><label>Home loan interest (₹)<input data-k="hl" inputmode="numeric" value="0"></label><label>Lender name and address<input data-k="lender"></label><label>80C investments (₹)<input data-k="c80" inputmode="numeric" value="150000"></label><label>80D health insurance (₹)<input data-k="d80" inputmode="numeric" value="25000"></label><label>80CCD(1B) NPS (₹)<input data-k="nps" inputmode="numeric" value="0"></label><p class="oa-small">Write PAN numbers (landlord above ₹1 lakh rent, lender) by hand on the printout. Nothing leaves your browser.</p><button type="button" class="btn btn-accent tx-print12">Print Form 12BB</button></div>''',
 "ifsc-code-search": '''<div class="tx-tool" data-tool="ifsc"><label>IFSC code<input data-k="code" placeholder="e.g. SBIN0000300" maxlength="11" style="text-transform:uppercase"></label><button type="button" class="btn btn-accent tx-ifsc">Search</button><p class="oa-small">Data from Razorpay's free IFSC service, based on RBI's published IFSC list.</p></div>''',
 "tax-refund-status": '''<div class="tx-tool" data-tool="refund"><ol class="steps-ol"><li>Log in at <a href="https://www.incometax.gov.in/" target="_blank" rel="noopener noreferrer">incometax.gov.in</a> with your PAN.</li><li>Go to e-File → Income Tax Returns → View Filed Returns.</li><li>Open the assessment year and check the status timeline.</li><li>"Refund issued" shows the date and mode; "Refund failed" means you must pre-validate your bank account (My Profile → My Bank Account) and raise a refund reissue request.</li><li>Without logging in, you can also check through the NSDL/Protean refund status page using PAN and assessment year.</li></ol><p class="oa-small">We cannot check refunds for you: that needs your login, which you should never share.</p></div>''',
})
TOOL_FAQ.update({
 "house-property-calculator": [("What is the 30% deduction?", "For a let-out property, 30% of net annual value is allowed for repairs, whatever you actually spend.")],
 "leave-encashment-calculator": [("What is the limit for private employees?", "₹25 lakh over your career, for encashment at retirement or resignation; encashment while in service is fully taxable.")],
 "transport-allowance-calculator": [("Is transport allowance exempt for everyone?", "No. Since 2018 it is fully taxable for most employees; ₹3,200 a month is exempt only for specified disabled employees.")],
 "80tta-calculator": [("Is FD interest covered by 80TTA?", "No, 80TTA covers only savings account interest. Seniors get 80TTB on savings and deposit interest up to ₹50,000.")],
 "80dd-calculator": [("Do I need receipts?", "No. 80DD is a fixed deduction; you need a disability certificate from a medical authority.")],
 "80u-calculator": [("Can I claim both 80U and 80DD?", "80U is for your own disability, 80DD for a dependant's; different people can claim them.")],
 "form-12bb-generator": [("When do I submit Form 12BB?", "To your employer, usually at the start of the year and with proofs in January–March, so TDS reflects your deductions.")],
 "ifsc-code-search": [("What is IFSC?", "An 11-character code that identifies a bank branch for NEFT, RTGS and IMPS.")],
 "tax-refund-status": [("How long does a refund take?", "Usually 4 to 6 weeks after you e-verify, if your bank account is pre-validated.")],
})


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


IT_GUIDES = [("How to file ITR online", "/blog/how-to-file-itr-online/"), ("Which ITR form", "/blog/which-itr-form-to-file/"), ("Income tax slab rates FY 2026-27", "/blog/income-tax-slab-rates-fy-2026-27/"),
 ("Old vs new tax regime", "/blog/old-vs-new-tax-regime/"), ("Deductions list", "/blog/income-tax-deductions-list/"), ("Form 16 explained", "/blog/form-16-explained/"), ("Rent receipts and HRA", "/blog/rent-receipt-hra-guide/"),
 ("House property tax", "/blog/house-property-income-tax/"), ("Link Aadhaar with PAN", "/blog/link-aadhaar-with-pan/"), ("PAN card guide", "/blog/pan-card-guide/"), ("Aadhaar and income tax", "/blog/aadhaar-for-income-tax/"),
 ("TDS explained", "/blog/tds-explained/"), ("Capital gains (LTCG vs STCG)", "/blog/ltcg-vs-stcg/"), ("F&O income tax", "/blog/fno-income-tax-itr-3/"), ("AIS and Form 26AS", "/blog/ais-form-26as-explained/"),
 ("e-Verify your ITR", "/blog/e-verify-income-tax-return/"), ("Revised return", "/blog/revised-income-tax-return/"), ("Updated return (ITR-U)", "/blog/itr-u-updated-return/"), ("Refund status", "/blog/income-tax-refund-status/"), ("Intimation 143(1)", "/blog/income-tax-notice-143-1/"), ("Belated return", "/blog/belated-return-filing/"), ("HUF tax benefits", "/blog/huf-tax-benefits-guide/"), ("TDS return filing", "/blog/tds-return-filing-guide/")]
GST_GUIDES = [("What is GST", "/blog/gst-explained/"), ("GST system: CGST, SGST, IGST", "/blog/gst-system-cgst-sgst-igst/"), ("GST registration", "/blog/gst-registration-guide/"), ("Input tax credit", "/blog/gst-input-tax-credit/"),
 ("GST procedure", "/blog/gst-procedure/"), ("GST returns and due dates", "/blog/gst-returns-guide/"), ("e-Way bill", "/blog/gst-eway-bill/"), ("GST rates 2026", "/blog/gst-rates-2026/"), ("GST composition scheme", "/blog/gst-composition-scheme/")]
MF_GUIDES = [("Types of mutual funds", "/blog/types-of-mutual-funds/"), ("ELSS tax-saving funds", "/blog/elss-explained/"), ("80C and 80D deductions", "/blog/section-80c-80d-deductions/"), ("Mutual fund taxation", "/blog/mutual-fund-taxation/"), ("ELSS vs PPF", "/blog/elss-vs-ppf/"), ("NPS vs PPF", "/blog/nps-vs-ppf/")]

CAL = [("15 March 2027", "Last advance tax instalment for FY 2026-27 (100%)"), ("31 March 2027", "Last day for old-regime tax-saving investments (80C, 80D, NPS) for FY 2026-27"),
       ("15 June 2027", "First advance tax instalment for FY 2027-28 (15%); Form 16 usually issued by employers"), ("31 July 2027", "Usual ITR due date for individuals not needing audit (check CBDT notifications for extensions)"),
       ("15 September 2027", "Second advance tax instalment (45%)"), ("31 October 2027", "Usual ITR due date for audit cases"),
       ("15 December 2027", "Third advance tax instalment (75%)"), ("31 December 2027", "Usual last date for belated or revised return (confirm current rules)")]


def hub():
    card = lambda s, n, w: f'<a class="blog-card" href="/tax/{s}/"><h3>{E(n)}</h3><p>{E(w)}</p><span class="blog-cm">Learn more →</span></a>'
    BIZ = {"gst-services", "tds-returns-filing", "company-registration", "digital-signature-certificate"}
    svc_i = "".join(card(s, n, w) for s, n, w, *_ in SERVICES if s not in BIZ)
    svc_b = "".join(card(s, n, w) for s, n, w, *_ in SERVICES if s in BIZ)
    tools = "".join(f'<a href="/tax/tools/{s}/">{n}</a>' for s, n, _ in TOOLS) + "".join(f'<a href="{u}">{n}</a>' for n, u in LINKED)
    cal = "".join(f"<tr><td>{d}</td><td>{t}</td></tr>" for d, t in CAL)
    trust = [("Built by an investor and F&O trader", "Pritesh Kakani (IIT Kharagpur) files his own capital gains and F&O returns."),
             ("You stay in control", "You file and e-verify on the official portal. We never ask for your password or OTP."),
             ("Fee told upfront", "Free first call; a fixed quote before any work starts."),
             ("Honest referrals", "CA-only work goes to an independent CA you pay directly; we take no cut.")]
    tr = "".join(f'<div class="pm-card"><h3>{a}</h3><p>{b}</p></div>' for a, b in trust)
    main = f'''    <main data-product="tax">
{M.hero("Tax", "Income tax filing, planning and tools", "Expert-assisted ITR filing, capital gains and F&O returns, free tax-saving review and 30+ free tax tools. Built for salaried people, investors and traders.", [("Tax", None)], "/tax/expert-assisted-filing/", "Start expert-assisted filing")}
      <section class="section pm-sec"><div class="wrap"><div class="pm-grid tx-trust">{tr}</div></div></section>
      <section class="section"><div class="wrap"><div class="section-head"><p class="eyebrow">Services for individuals</p><h2>How we can help</h2></div><div class="blog-grid">{svc_i}</div><div class="section-head" style="margin-top:2rem"><p class="eyebrow">Services for businesses</p><h2>For businesses and professionals</h2></div><div class="blog-grid">{svc_b}</div></div></section>
      <section class="section section-alt fd-guides" id="tax-tools"><div class="wrap"><div class="section-head"><p class="eyebrow">Free tools</p><h2>Tax calculators and utilities</h2><p><a href="/tax/tools/">All tax tools →</a></p></div><div class="fd-guide-grid">{tools}</div></div></section>
      <section class="section"><div class="wrap fa-wrap">
        <div><h2>Tax calendar 2027</h2><div class="table-wrap"><table class="mk-table"><thead><tr><th>Date</th><th>What's due</th></tr></thead><tbody>{cal}</tbody></table></div>
          <h2>Income tax guides</h2><div class="fd-guide-grid tx-gl">{"".join(f'<a href="{u}">{n}</a>' for n, u in IT_GUIDES)}</div>
          <h2>GST guides</h2><div class="fd-guide-grid tx-gl">{"".join(f'<a href="{u}">{n}</a>' for n, u in GST_GUIDES)}</div>
          <h2>Mutual fund and tax-saving guides</h2><div class="fd-guide-grid tx-gl">{"".join(f'<a href="{u}">{n}</a>' for n, u in MF_GUIDES)}</div>
          <p><a href="/tax/glossary/">Tax glossary</a> · <a href="/tax/faq/">Tax FAQs</a> · <a href="/blog/category/tax/">All tax guides</a> · <a href="/blog/category/gst/">All GST guides</a></p>
          <p class="info-note">{E(NOTE)}</p></div>
        <aside class="fa-side" id="tax-lead"><div class="fa-card">{tax_form("Expert-assisted ITR filing")}</div></aside>
      </div></section>
{B.disclaimer()}
    </main>'''
    B.write("tax/index.html", B.page("Income Tax Filing, Planning and Free Tax Calculators | Kakani Wealth",
            "Expert-assisted ITR filing, capital gains and F&O tax returns, free tax-saving review, tax calendar 2027 and 30+ free income tax tools.", main))
    tl = "".join(f'<a class="blog-card" href="/tax/tools/{s}/"><h3>{n}</h3><p>{d}</p><span class="blog-cm">Open →</span></a>' for s, n, d in TOOLS) + \
         "".join(f'<a class="blog-card" href="{u}"><h3>{n}</h3><p>Calculator</p><span class="blog-cm">Open →</span></a>' for n, u in LINKED)
    main2 = f'''    <main>
{M.hero("Tax", "Free tax tools", "Income tax, deductions, capital gains, F&O, crypto, advance tax and rent receipts. All free and private.", [("Tax", "/tax/"), ("Tools", None)], "#tools", "Browse tools")}
      <section class="section" id="tools"><div class="wrap"><div class="blog-grid">{tl}</div></div></section>
{B.disclaimer()}
    </main>'''
    B.write("tax/tools/index.html", B.page("Free Income Tax Tools: 80C, 80D, Advance Tax, ITR Form, F&O Turnover | Kakani Wealth",
            "30+ free tax tools: ITR form selector, 234F late fee, 80C, 80D, advance tax, capital gains, F&O turnover, crypto tax and rent receipts.", main2))

GLOSSARY = [
 ("Assessment year (AY)", "The year after the financial year in which income is assessed. From 1 April 2026 the new Act uses 'tax year' instead."),
 ("Advance tax", "Tax paid in instalments during the year when total tax after TDS is ₹10,000 or more."),
 ("AIS", "Annual Information Statement: the department's record of your income, TDS and transactions."),
 ("Belated return", "A return filed after the due date, with a late fee under section 234F."),
 ("Capital gain", "Profit on selling a capital asset such as shares, funds, gold or property."),
 ("CBDT", "Central Board of Direct Taxes, which administers income tax."),
 ("Cess", "Health and education cess of 4% added to income tax."),
 ("DSC", "Digital Signature Certificate used to sign returns and filings electronically."),
 ("e-Verification", "Confirming your filed ITR with Aadhaar OTP, net banking or EVC within 30 days."),
 ("Financial year (FY)", "1 April to 31 March, the year in which income is earned."),
 ("Form 16", "TDS certificate for salary issued by the employer."),
 ("Form 16A", "TDS certificate for non-salary income such as interest or fees."),
 ("Form 26AS", "Annual tax statement showing TDS, TCS and tax paid against your PAN."),
 ("Form 12BB", "Declaration of investments and claims given to the employer."),
 ("Form 15G / 15H", "Declarations to avoid TDS on interest when total income is below the taxable limit."),
 ("GSTIN", "15-digit GST identification number of a registered business."),
 ("HRA", "House rent allowance, partly exempt in the old regime."),
 ("HSN / SAC", "Codes that classify goods (HSN) and services (SAC) for GST."),
 ("HUF", "Hindu Undivided Family, a separate taxpayer with its own PAN."),
 ("Input tax credit (ITC)", "GST paid on purchases that a business can set off against GST collected."),
 ("Intimation 143(1)", "The department's processing summary of your return showing refund, demand or no change."),
 ("ITR", "Income tax return; forms ITR-1 to ITR-7 for different taxpayers."),
 ("ITR-U", "Updated return to report missed income, with additional tax."),
 ("LTCG / STCG", "Long-term and short-term capital gains, taxed at different rates."),
 ("New tax regime", "Default regime with lower slab rates and few deductions."),
 ("Old tax regime", "Optional regime with higher slabs but deductions like 80C, 80D and HRA."),
 ("PAN", "Permanent Account Number, a 10-character tax ID."),
 ("Presumptive taxation", "Sections 44AD/44ADA/44AE where profit is taken as a fixed percentage of turnover."),
 ("Rebate 87A", "Tax rebate that makes income up to ₹12 lakh tax-free in the new regime."),
 ("Revised return", "A return filed to correct errors in the original return."),
 ("Standard deduction", "Flat deduction for salaried people and pensioners: ₹75,000 (new) or ₹50,000 (old)."),
 ("Surcharge", "Extra tax on income above ₹50 lakh."),
 ("TAN", "Tax Deduction and Collection Account Number, needed by those deducting TDS."),
 ("TDS / TCS", "Tax deducted at source by the payer / tax collected at source by the seller."),
 ("Tax audit", "Audit of accounts by a CA under section 44AB when turnover or other conditions are met."),
 ("Turnover (F&O)", "Sum of absolute profits and losses on trades, used for audit and presumptive limits."),
]

TAX_FAQ = [
 ("Who should file an income tax return?", "Anyone whose income exceeds the basic exemption limit, and others in specified cases such as high electricity bills, foreign travel spend, large deposits, or to claim a refund or carry forward losses."),
 ("What is the due date to file ITR?", "Usually 31 July for individuals not needing audit and 31 October for audit cases, unless extended by CBDT."),
 ("Old or new regime: which is better?", "New regime suits most people with few deductions; the old regime can be better if you claim large HRA, home loan interest and 80C/80D. Compare both with our calculator."),
 ("Do you file the return on my behalf?", "We prepare it with you; you file and e-verify on incometax.gov.in so you keep control of your login."),
 ("How much do you charge?", "The first call is free and we quote a fixed fee upfront based on your income types."),
 ("Can you handle F&O and capital gains?", "Yes, that is our speciality; tax audit cases are signed by an independent CA."),
 ("Is my data safe?", "We never ask for portal passwords, OTPs or bank details, and keep only what your return needs."),
 ("Do you handle GST, company registration and notices?", "We guide you and connect you with an independent CA, CS or GST practitioner whom you pay directly."),
]


def extras():
    gl = "".join(f'<div class="gl-item" id="{H.escape(t.lower().replace(" ", "-").replace("/", "").replace("(", "").replace(")", ""))}"><dt>{H.escape(t)}</dt><dd>{H.escape(d)}</dd></div>' for t, d in sorted(GLOSSARY))
    main = f'''    <main>
{M.hero("Tax", "Tax glossary", "Plain-English meanings of 36 income tax and GST terms.", [("Tax", "/tax/"), ("Glossary", None)], "#gl", "Browse terms")}
      <section class="section" id="gl"><div class="wrap narrow"><dl class="gl-list">{gl}</dl><p><a href="/tax/">Tax services and tools →</a></p></div></section>
{B.disclaimer()}
    </main>'''
    B.write("tax/glossary/index.html", B.page("Income Tax and GST Glossary: 36 Terms Explained | Kakani Wealth", "Meanings of income tax and GST terms: AIS, 26AS, ITR-U, TDS, TCS, rebate 87A, ITC, HSN, presumptive tax and more.", main))
    main2 = f'''    <main>
{M.hero("Tax", "Tax FAQs", "Common questions about filing, regimes, fees and how we work.", [("Tax", "/tax/"), ("FAQ", None)], "#tax-lead", "Ask us")}
{M.faq_block(TAX_FAQ)}
      <section class="section"><div class="wrap narrow" id="tax-lead"><div class="fa-card">{tax_form("Expert-assisted ITR filing", "Still have a question?")}</div></div></section>
{B.disclaimer()}
    </main>'''
    B.write("tax/faq/index.html", B.page("Income Tax Filing FAQs | Kakani Wealth Tax", "Answers on who must file ITR, due dates, old vs new regime, fees, F&O and capital gains, and data safety.", main2))


def build_all():
    for s in SERVICES: _svc_page(*s)
    for s, n, d in TOOLS: _tool_page(s, n, d)
    hub()
    extras()
