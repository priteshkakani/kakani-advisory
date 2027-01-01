"""Expert-assisted tax filing (Tax2win CA-assisted style) and audience landing pages, 1 Jan 2027.
Built for search and AI answers: quick-answer box, key facts table, updated date, author, FAQs (FAQPage JSON-LD added by seo.py),
Service JSON-LD. No invented prices, ratings or customer counts; CA-only work goes to an independent CA paid directly."""
import html as H, json
import build as B
import market as M
import tax as T
import taxprice as TP

E = H.escape
UPDATED = "1 January 2027"
AUTHOR = 'By <a href="/about/">Pritesh Kakani</a>, IIT Kharagpur, AMFI-registered MF distributor and full-time F&amp;O trader'

PLANS = [
 ("standard", "Standard", "Salary from one employer, one house property, interest and other income", "ITR-1 or ITR-2"),
 ("multi16", "Multiple Form 16", "Job change in the year: salary from two or more employers", "ITR-1 or ITR-2"),
 ("business", "Freelancer / business (presumptive)", "Professionals under 44ADA, small businesses under 44AD, multiple houses", "ITR-4 or ITR-3"),
 ("capgain", "Capital gains", "Shares, mutual funds, property or gold sold; salary arrears relief under section 89", "ITR-2"),
 ("trader", "F&O and intraday trader", "Futures and options, intraday, turnover and loss carry forward; audit check", "ITR-3"),
 ("nri", "NRI / foreign income", "Non-residents with Indian income, or residents with foreign income and DTAA relief (with an independent CA)", "ITR-2 or ITR-3"),
]

QUIZ_T = '''<div class="tq" id="tax-quiz">
  <div class="tq-q" data-q="res"><p><b>1. Where do you earn income?</b></p><div class="tq-opts"><button type="button" data-v="in">Only in India</button><button type="button" data-v="abroad">India and abroad</button><button type="button" data-v="nri">I am an NRI</button></div></div>
  <div class="tq-q" data-q="emp"><p><b>2. Salary from how many employers this year?</b></p><div class="tq-opts"><button type="button" data-v="0">None</button><button type="button" data-v="1">One</button><button type="button" data-v="2">Two or more</button></div></div>
  <div class="tq-q" data-q="biz"><p><b>3. Business, profession or trading income?</b></p><div class="tq-opts"><button type="button" data-v="no">No</button><button type="button" data-v="pres">Freelance / small business</button><button type="button" data-v="fno">F&amp;O or intraday trading</button></div></div>
  <div class="tq-q" data-q="hp"><p><b>4. House property?</b></p><div class="tq-opts"><button type="button" data-v="0">None or one</button><button type="button" data-v="2">Two or more</button></div></div>
  <div class="tq-q" data-q="cg"><p><b>5. Sold shares, mutual funds, property or gold?</b></p><div class="tq-opts"><button type="button" data-v="no">No</button><button type="button" data-v="yes">Yes</button></div></div>
  <div class="tq-out" role="status" aria-live="polite"><p>Answer the questions to see the right plan and ITR form.</p></div>
</div>
<script>(function(){var q=document.getElementById("tax-quiz");if(!q)return;var a={};var PR=__PRICES__;var P={standard:["Standard","ITR-1 or ITR-2"],multi16:["Multiple Form 16","ITR-1 or ITR-2"],business:["Freelancer / business (presumptive)","ITR-4 or ITR-3"],capgain:["Capital gains","ITR-2"],trader:["F&O and intraday trader","ITR-3"],nri:["NRI / foreign income","ITR-2 or ITR-3"]};
q.querySelectorAll(".tq-q").forEach(function(g){g.querySelectorAll("button").forEach(function(b){b.addEventListener("click",function(){g.querySelectorAll("button").forEach(function(x){x.classList.remove("on")});b.classList.add("on");a[g.dataset.q]=b.dataset.v;pick()})})});
function pick(){if(Object.keys(a).length<5)return;var k=a.res!=="in"?"nri":a.biz==="fno"?"trader":a.cg==="yes"?"capgain":(a.biz==="pres"||a.hp==="2")?"business":a.emp==="2"?"multi16":"standard";
var o=q.querySelector(".tq-out");o.innerHTML='<p class="dc-big">Your plan: '+P[k][0]+'</p><p>Likely form: <b>'+P[k][1]+'</b>. Price: <b>'+(PR[k]||"quoted by an independent CA")+'</b>.</p><a class="btn btn-accent" href="#tax-lead">Book this plan</a>';
var f=document.querySelector("#tax-lead form");if(f){var n=f.querySelector("[name=note]");if(!n){n=document.createElement("input");n.type="hidden";n.name="note";f.appendChild(n)}n.value="Expert-assisted filing plan: "+P[k][0];var s=f.querySelector("select[name=product]");if(s){s.value=k==="trader"||k==="capgain"?"Capital gains and F&O tax filing":k==="nri"?"NRI tax filing":"Expert-assisted ITR filing"}}
try{window.kwEvent&&window.kwEvent("calculator_used",{label:"tax_plan_quiz",page:location.pathname})}catch(e){}}})();</script>'''


QUIZ = QUIZ_T.replace('__PRICES__', __import__('json').dumps({k: TP.fmt(v[1]) for k, v in TP.PRICES.items()}))


def _ld(name, desc, url):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc, "serviceType": "Income tax return preparation",
            "areaServed": "IN", "url": "https://kakaniwealth.com" + url, "provider": {"@type": "FinancialService", "name": "Kakani Financial Services (Kakani Wealth)", "url": "https://kakaniwealth.com/", "telephone": "+91-8618302179"}}) + "</script>"


def quick(answer, facts):
    rows = "".join(f"<tr><th>{E(a)}</th><td>{E(b)}</td></tr>" for a, b in facts)
    return f'''<div class="qa-box"><p class="eyebrow">Quick answer</p><p>{answer}</p><table class="mk-table"><tbody>{rows}</tbody></table><p class="qa-meta">Updated {UPDATED} · {AUTHOR}</p></div>'''


def assisted():
    plans = "".join(f'<div class="pm-card"><h3>{E(n)}</h3><p class="pr-price">{TP.fmt(TP.PRICES[k][1]) if k in TP.PRICES else "Quoted by CA"}</p><p>{E(w)}</p><p class="oa-small">Usual form: {E(f)}</p><a class="btn btn-ghost btn-sm" href="#tax-lead" data-plan="{k}">Choose</a></div>' for k, n, w, f in PLANS)
    steps = [("Share details", "Answer 5 questions and request a call back. Share documents securely on the call, never passwords."),
             ("Expert review", "We read Form 16, AIS, 26AS and statements, and pick the right form and regime."),
             ("Tax computation", "You get the computation with deductions, tax payable or refund, before anything is filed."),
             ("You file and e-verify", "You submit on incometax.gov.in and e-verify with Aadhaar OTP; we stay on call if you need us.")]
    st = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in steps)
    why = [("One expert, start to finish", "The same person prepares, explains and follows up."), ("Complex cases welcome", "Capital gains, F&O, multiple Form 16, rental income, presumptive business."),
           ("Your login stays yours", "We never ask for portal passwords or OTPs."), ("Fee told upfront", "Free first call; fixed quote before work starts."),
           ("Honest referrals", "Audits, scrutiny notices and NRI DTAA cases go to an independent CA you pay directly."), ("After filing", "Refund tracking, 143(1) intimation and rectification help.")]
    wy = "".join(f'<div class="pm-card"><h3>{a}</h3><p>{b}</p></div>' for a, b in why)
    faqs = [("What is expert-assisted ITR filing?", "An expert prepares your income tax return from your documents, computes tax under the better regime and explains it; you then file and e-verify it on the income tax portal."),
            ("Who should choose assisted filing over self-filing?", "People with capital gains, F&O trading, a job change, rental income, freelance income, or anyone unsure which form or regime to use."),
            ("Is a Chartered Accountant involved?", "Return preparation doesn't legally need a CA. Tax audits, certificates and scrutiny replies are handled by an independent CA whom you engage and pay directly."),
            ("What documents do I need?", "PAN and Aadhaar details (shared on the call, not on our website), Form 16, AIS and Form 26AS, bank interest certificates, broker tax P&L and capital gains statements, rent and investment proofs."),
            ("How long does it take?", "Usually 1 to 3 working days after we receive complete documents; trading and capital gains returns can take longer."),
            ("How much does it cost?", "Plans start at ₹1,999 (Standard) and go to ₹6,999 for F&O traders; see the pricing page. The first call is free."),
            ("When will I get my refund?", "Typically 4 to 6 weeks after e-verification, if your bank account is pre-validated on the portal."),
            ("Can you file a belated, revised or updated return?", "Yes, we prepare belated (with the 234F fee), revised and updated (ITR-U) returns."),
            ("Is my data secure?", "We keep only what your return needs, never ask for passwords or OTPs, and don't collect PAN or Aadhaar through website forms.")]
    main = f'''    <main data-product="tax">
{M.hero("Tax filing", "Expert-assisted ITR filing", "Get your income tax return prepared by an expert: salary, job change, capital gains, F&O, freelance and rental income. Free first call, fee quoted upfront, you stay in control of your login.", [("Tax", "/tax/"), ("Expert-assisted filing", None)], "#plan-quiz", "Find my plan")}
      <section class="section"><div class="wrap fa-wrap">
        <article class="fa-main">
          {quick("Expert-assisted ITR filing means an expert prepares your return and tax computation from Form 16, AIS and statements, and you file and e-verify it yourself on incometax.gov.in. It suits anyone with more than simple salary income.", [("Best for", "Job change, capital gains, F&O, rental, freelance income"), ("Time", "1–3 working days after documents"), ("Price", "From ₹1,999 (see pricing)"), ("Filed by", "You, on incometax.gov.in, with Aadhaar OTP"), ("Audit / notices", "Independent CA, paid directly by you")])}
          <h2 id="plan-quiz">Find your plan in 5 questions</h2>{QUIZ}
          <h2>Plans</h2><div class="pm-grid tx-plans">{plans}</div>
          <p><a href="/tax/pricing/">Full pricing and add-ons →</a></p>
          <h2>How it works</h2><ol class="tx-steps">{st}</ol>
          <h2>Why Kakani Wealth</h2><div class="pm-grid tx-plans">{wy}</div>
          <h2>Filing guides by situation</h2><div class="fd-guide-grid tx-gl">{"".join(f'<a href="/tax/{s}/">{E(h1)}</a>' for s, h1, *_ in AUD)}</div>
          <p class="info-note">{E(T.NOTE)}</p>
        </article>
        <aside class="fa-side" id="tax-lead"><div class="fa-card">{T.tax_form("Expert-assisted ITR filing", "Book expert-assisted filing")}</div></aside>
      </div></section>
{M.faq_block(faqs)}
      <section class="section fd-guides"><div class="wrap"><div class="section-head"><h2>Related tax services</h2></div><div class="fd-guide-grid">{"".join(f'<a href="/tax/{s}/">{E(n)}</a>' for s, n, *_ in T.SERVICES)}</div></div></section>
{B.disclaimer()}
    </main>
    {_ld("Expert-assisted ITR filing", "Income tax return preparation for salaried, investors, traders and freelancers in India.", "/tax/expert-assisted-filing/")}'''
    B.write("tax/expert-assisted-filing/index.html", B.page("Expert-Assisted ITR Filing Online: Plans for Salary, Capital Gains and F&O (FY 2026-27) | Kakani Wealth",
            "Expert-assisted income tax return filing: find your plan in 5 questions, free first call, fixed fee, capital gains and F&O specialists. You file and e-verify securely.", main))


# slug, h1, title, desc, quick answer, facts, sections [(h2, html)], faqs, service preselect
AUD = [
 ("itr-filing-for-salaried", "ITR filing for salaried employees", "ITR Filing for Salaried Employees FY 2026-27: Form, Regime, Deductions",
  "How salaried people file ITR: ITR-1 vs ITR-2, old vs new regime, standard deduction, HRA, Form 16 and AIS checks, refunds.",
  "Most salaried people file ITR-1, or ITR-2 if they have capital gains or more than one house. In the new regime, salary up to ₹12.75 lakh is tax-free after the ₹75,000 standard deduction and rebate.",
  [("Form", "ITR-1 (or ITR-2 with capital gains / 2+ houses)"), ("Due date", "Usually 31 July"), ("Standard deduction", "₹75,000 new, ₹50,000 old"), ("Tax-free up to", "₹12.75 lakh salary (new regime)")],
  [("Steps", "<ol class='steps-ol'><li>Download AIS and Form 26AS; match with Form 16.</li><li>Compare old and new regime with our income tax calculator.</li><li>Report interest from savings, FDs and any other income.</li><li>Claim deductions (old regime): 80C, 80D, HRA, home loan.</li><li>File and e-verify with Aadhaar OTP.</li></ol>"),
   ("Common mistakes", "<ul><li>Missing FD or savings interest shown in AIS</li><li>Claiming HRA in the new regime</li><li>Not reporting a second employer's salary</li></ul>")],
  [("Do I need to file if TDS is already deducted?", "Yes, if income is above the exemption limit; filing is also how you claim any excess TDS back."), ("Can I switch regime every year?", "Salaried people without business income can choose each year while filing.")], "Expert-assisted ITR filing"),
 ("itr-filing-multiple-form-16", "ITR filing with multiple Form 16 (job change)", "ITR Filing After a Job Change: Multiple Form 16, Extra Tax and Refund",
  "Changed jobs? How to file ITR with two Form 16s, why extra tax is often due, standard deduction once, and HRA for both employers.",
  "After a job change, add salary and TDS from every Form 16 in one return. Extra tax is common because each employer applied the rebate and lower slabs separately; the standard deduction is allowed only once.",
  [("Form", "ITR-1 or ITR-2"), ("Standard deduction", "Once, not per employer"), ("Typical issue", "Tax payable at filing"), ("Tip", "Declare previous salary to the new employer (Form 12B)")],
  [("How to avoid a surprise bill", "<ul><li>Give the new employer your previous salary and TDS (Form 12B).</li><li>Pay advance tax if the total crosses ₹10,000 after TDS.</li></ul>")],
  [("Why do I owe tax after two employers deducted TDS?", "Each employer calculated tax as if theirs was your only salary, so lower slabs were used twice.")], "Expert-assisted ITR filing"),
 ("itr-filing-for-traders", "ITR filing for F&O and intraday traders", "ITR for F&O and Intraday Traders: ITR-3, Turnover, Audit, Loss Carry Forward",
  "F&O traders file ITR-3: non-speculative business income, turnover calculation, tax audit limits, expenses, and carrying forward losses for 8 years.",
  "F&O income is non-speculative business income reported in ITR-3; intraday equity is speculative business income. File on time to carry forward losses: 8 years for F&O, 4 years for intraday.",
  [("Form", "ITR-3"), ("F&O", "Non-speculative business, slab rate"), ("Intraday", "Speculative business"), ("Audit", "Generally above ₹10 crore turnover"), ("Loss carry forward", "8 years (F&O), 4 years (intraday)")],
  [("What we do", "<ul><li>Compute turnover from your broker's tax P&amp;L</li><li>Claim expenses: brokerage, internet, software, advisory, depreciation</li><li>Set off losses correctly and carry them forward</li><li>Check audit; audit cases go to an independent CA</li></ul>"),
   ("Tools", "<p><a href='/tax/tools/fno-turnover-calculator/'>F&amp;O turnover calculator</a> · <a href='/blog/fno-income-tax-itr-3/'>F&amp;O tax guide</a></p>")],
  [("Can I file ITR-2 with F&O?", "No, F&O is business income and needs ITR-3 (or ITR-4 under presumptive rules in limited cases)."), ("Can F&O loss reduce salary tax?", "No, business loss cannot be set off against salary.")], "Capital gains and F&O tax filing"),
 ("itr-filing-capital-gains", "ITR filing with capital gains", "ITR for Capital Gains: Shares, Mutual Funds, Property and Gold (FY 2026-27)",
  "Report capital gains in ITR-2: equity STCG 20%, LTCG 12.5% above ₹1.25 lakh, property and gold rules, set-off of losses and exemptions under 54 and 54EC.",
  "Capital gains go in ITR-2 (or ITR-3 with business income). Equity STCG is taxed at 20% and LTCG at 12.5% above ₹1.25 lakh; property and gold held over 24 months are long-term at 12.5%.",
  [("Form", "ITR-2"), ("Equity STCG / LTCG", "20% / 12.5% above ₹1.25 lakh"), ("Property, gold", "Long-term after 24 months, 12.5%"), ("Debt funds (bought after 1 Apr 2023)", "Slab rate")],
  [("What we need", "<ul><li>Broker tax P&amp;L</li><li>CAMS / KFintech capital gains statement</li><li>Property sale deed, purchase cost, improvement bills</li></ul>")],
  [("Is ₹1.25 lakh exemption per fund?", "No, it is for total equity LTCG in the year.")], "Capital gains and F&O tax filing"),
 ("itr-filing-for-freelancers", "ITR filing for freelancers and professionals", "ITR for Freelancers and Professionals: 44ADA, ITR-4, Advance Tax",
  "Freelancers and professionals can use presumptive taxation under 44ADA (50% deemed profit up to ₹75 lakh receipts), file ITR-4, and must pay advance tax.",
  "Eligible professionals with receipts up to ₹75 lakh (if cash receipts are within 5%) can declare 50% as profit under section 44ADA and file ITR-4, without maintaining books.",
  [("Section", "44ADA"), ("Deemed profit", "50% of receipts"), ("Receipt limit", "₹75 lakh (cash ≤ 5%)"), ("Form", "ITR-4 (ITR-3 if not presumptive)"), ("Advance tax", "One instalment by 15 March")],
  [("Who counts as a professional", "<p>Doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, film artists and other notified professions.</p>")],
  [("Do I need GST?", "Usually only above ₹20 lakh turnover for services (₹10 lakh in special states) or for specific cases.")], "Expert-assisted ITR filing"),
 ("itr-filing-for-small-business", "ITR filing for small businesses", "ITR for Small Business: 44AD Presumptive Tax, ITR-4 and Tax Audit",
  "Small businesses can use section 44AD: 6% (digital) or 8% deemed profit up to ₹3 crore turnover, ITR-4, and when a tax audit applies.",
  "Businesses with turnover up to ₹3 crore (if cash receipts are within 5%) can declare 6% of digital and 8% of cash turnover as profit under 44AD and file ITR-4.",
  [("Section", "44AD"), ("Deemed profit", "6% digital, 8% cash"), ("Turnover limit", "₹3 crore (cash ≤ 5%), else ₹2 crore"), ("Form", "ITR-4"), ("Audit", "If profit declared below limits with income above exemption")],
  [("Keep in mind", "<ul><li>Once you opt out of 44AD, you cannot return for 5 years.</li><li>GST returns and ITR turnover should match.</li></ul>")],
  [("Can traders in F&O use 44AD?", "Rarely sensible; most traders file under regular provisions in ITR-3.")], "Expert-assisted ITR filing"),
 ("itr-filing-for-pensioners", "ITR filing for pensioners and senior citizens", "ITR for Pensioners and Senior Citizens: Exemptions, 80TTB, 75+ Rule",
  "Senior citizen tax filing: higher exemption in the old regime, standard deduction on pension, 80TTB, 80D, no advance tax without business income, and the 75+ exemption from filing.",
  "Pensioners get the standard deduction on pension, seniors can claim 80TTB up to ₹50,000 on interest (old regime), and residents aged 75+ with only pension and interest from the same bank may not need to file.",
  [("Standard deduction", "₹75,000 new / ₹50,000 old on pension"), ("Interest deduction", "80TTB up to ₹50,000 (old regime)"), ("TDS on interest", "Above ₹1 lakh a year"), ("Advance tax", "Not needed without business income")],
  [("Forms", "<p>ITR-1 for pension, interest and one house; ITR-2 with capital gains.</p>")],
  [("Do senior citizens need to file ITR?", "Yes if income exceeds the exemption limit, except specified 75+ residents whose bank handles tax under section 194P.")], "Expert-assisted ITR filing"),
 ("itr-filing-for-nri", "ITR filing for NRIs", "ITR Filing for NRIs: Residential Status, NRO Interest, Property Sale, DTAA",
  "NRIs pay tax on Indian income: residential status test, NRO interest TDS, rental income, property sale TDS, ITR-2 and DTAA relief through a CA.",
  "NRIs file ITR-2 (or ITR-3) for Indian income above the exemption limit or to claim refunds of high TDS on NRO interest or property sales. DTAA relief is handled with an independent CA.",
  [("Form", "ITR-2"), ("Taxed in India", "Income earned or received in India"), ("NRE interest", "Tax-free"), ("NRO interest TDS", "30% plus surcharge and cess"), ("DTAA", "Through an independent CA")],
  [("Residential status", "<p>Generally NRI if in India less than 182 days in the year (other tests apply for higher Indian income).</p>")],
  [("Can NRIs claim 80C?", "Yes, for eligible investments like ELSS and life insurance, in the old regime.")], "NRI tax filing"),
 ("itr-filing-for-crypto", "ITR filing for crypto investors", "Crypto Tax in India: 30% Tax, 1% TDS, Schedule VDA in ITR",
  "Report crypto (VDA) in Schedule VDA: 30% tax plus cess, 1% TDS on sales, no deduction except cost, and no set-off of losses.",
  "Gains on crypto and other virtual digital assets are taxed at 30% plus 4% cess, reported in Schedule VDA of ITR-2 or ITR-3. Losses cannot be set off or carried forward, and 1% TDS applies on sales.",
  [("Tax", "30% + 4% cess"), ("TDS", "1% on sale value"), ("Deduction", "Only cost of acquisition"), ("Losses", "No set-off, no carry forward"), ("Form", "ITR-2 / ITR-3, Schedule VDA")],
  [("Tool", "<p><a href='/tax/tools/crypto-tax-calculator/'>Crypto tax calculator</a></p>")],
  [("Is crypto to crypto swap taxable?", "Yes, each transfer is a taxable event at fair value.")], "Capital gains and F&O tax filing"),
]


def aud_page(slug, h1, title, desc, ans, facts, secs, faqs, svc):
    body = "".join(f"<h2>{E(h)}</h2>{x}" for h, x in secs)
    main = f'''    <main data-product="tax">
{M.hero("Tax filing", h1, desc, [("Tax", "/tax/"), ("Expert-assisted filing", "/tax/expert-assisted-filing/"), (h1, None)], "#tax-lead", "Get expert help")}
      <section class="section"><div class="wrap fa-wrap">
        <article class="fa-main">{quick(E(ans), facts)}{body}
          <p><a class="btn btn-accent" href="/tax/expert-assisted-filing/#plan-quiz">Find your filing plan</a></p>
          <p class="info-note">{E(T.NOTE)}</p></article>
        <aside class="fa-side" id="tax-lead"><div class="fa-card">{T.tax_form(svc, "Get this filed with expert help")}</div></aside>
      </div></section>
{M.faq_block(faqs)}
      <section class="section fd-guides"><div class="wrap"><div class="section-head"><h2>Other filing situations</h2></div><div class="fd-guide-grid">{"".join(f'<a href="/tax/{s}/">{E(h)}</a>' for s, h, *_ in AUD if s != slug)}</div></div></section>
{B.disclaimer()}
    </main>
    {_ld(h1, desc, "/tax/" + slug + "/")}'''
    B.write(f"tax/{slug}/index.html", B.page(title + " | Kakani Wealth", desc, main))


def build_all():
    assisted()
    for a in AUD: aud_page(*a)
