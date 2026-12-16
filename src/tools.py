"""Interactive sections: bond explorer (listings from the founder-managed `bondlist` collection, never invented),
bond yield calculator, loan finder and loan calculators, credit health check, and the Support and Claims pages.
Facts checked 16 Dec 2026. Insurance claim help is guidance only: Kakani Wealth is not an insurer or IRDAI intermediary."""
import html as H

import build as B
import market as M
from pillar import P

# =================================================================================== BONDS
BOND_EXPLORER_T = '''      <section class="section bx" id="bond-explorer">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Bond explorer</p><h2>Browse bonds by yield, rating and tenure</h2>
            <p class="lede">Filter listed bonds and NCDs, compare yield to maturity, and request a quote. Listings appear only when they come from a SEBI-registered online bond platform, with the source and time shown on every row.</p></div>
          <div class="demo-banner" hidden>🧪 <b>Demo mode.</b> Test bonds are shown, marked DEMO. They are not real offers; checkout is simulated and no money moves. <a href="/bonds/?demo=0">Exit demo</a></div>
          <div class="bq-bar" role="search">
            <span class="bq-label">Quick filters</span>
            <button type="button" class="bq-chip" data-q="min10k">Min inv ≤ ~₹10k</button>
            <button type="button" class="bq-chip" data-q="y12">Yield ≥ 12%</button>
            <button type="button" class="bq-chip" data-q="aaa">AAA to AA-</button>
            <button type="button" class="bq-chip" data-q="secured">Secured</button>
            <button type="button" class="bq-chip" data-q="short">Tenure &lt; 1Y</button>
            <button type="button" class="bq-chip" data-q="taxfree">Tax free</button>
            <button type="button" class="bq-chip" data-q="monthly">Monthly interest</button>
            <button type="button" class="link-btn bq-clear">Clear filters</button>
            <label class="bq-sort"><span aria-hidden="true">⇅</span> <span class="sr-only">Sort</span><select id="bq-sort"><option value="ytm">Sort: highest yield</option><option value="tenure">Shortest tenure</option><option value="min">Lowest min. investment</option><option value="rating">Best rating</option></select></label>
          </div>
          <p class="bq-count" id="bq-count"></p>
          <div class="bq-grid" id="bx-grid"></div>
          <div class="bx-empty-card" id="bx-empty"><b>No live bond quotes right now.</b> Kakani Wealth does not have an active online bond platform partner yet, so we do not show bond prices or inventory. Request a quote below and we will share current options from a SEBI-registered platform when available, or use the government-backed options and the calculator on this page.</div>
          <script src="/assets/bonds.js?v=BONDSV" defer></script>
          <div class="bx-gov">
            <h3>Government-backed options you can buy directly</h3>
            <div class="table-wrap"><table class="mk-table"><thead><tr><th>Option</th><th>Rate or yield</th><th>Tenure</th><th>Interest</th><th>Where to buy</th></tr></thead><tbody>
              <tr><td><b>RBI Floating Rate Savings Bonds 2020 (Taxable)</b></td><td>8.05% for Jul–Dec 2026; resets every 6 months (NSC rate + 0.35%)</td><td>7 years (earlier exit only for seniors)</td><td>Half-yearly</td><td>Agency banks</td></tr>
              <tr><td><b>Treasury bills, G-secs, state development loans</b></td><td>Market-linked; see the RBI Retail Direct portal</td><td>91 days to 40 years</td><td>Half-yearly (G-secs)</td><td>RBI Retail Direct (rbiretaildirect.org.in)</td></tr>
              <tr><td><b>54EC capital gain bonds</b></td><td>Notified by the issuer</td><td>5 years</td><td>Annual</td><td>Issuer branches and authorised channels</td></tr>
            </tbody></table></div>
            <p class="small-note">Rates checked 16 Dec 2026 from RBI announcements; the Floating Rate Savings Bond rate for Jan–Jun 2027 will be announced by RBI.</p>
          </div>
        </div>
      </section>
      <section class="section alt" id="bond-calc">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Calculator</p><h2>Bond yield and cash-flow calculator</h2><p class="lede">Enter a bond's terms to see its yield to maturity, current yield and every interest payment.</p></div>
          <div class="calc-shell bcalc">
            <form class="bcalc-in" id="bcalc" novalidate>
              <label>Investment (face value) ₹<input name="face" type="number" min="1000" step="1000" value="100000" /></label>
              <label>Price per ₹100 face value<input name="price" type="number" min="50" max="150" step="0.01" value="100" /></label>
              <label>Coupon % a year<input name="coupon" type="number" min="0" max="20" step="0.01" value="9" /></label>
              <label>Years to maturity<input name="years" type="number" min="0.5" max="40" step="0.5" value="3" /></label>
              <label>Interest paid<select name="freq"><option value="12">Monthly</option><option value="4">Quarterly</option><option value="2">Half-yearly</option><option value="1" selected>Annual</option><option value="0">Cumulative (at maturity)</option></select></label>
              <label>Your tax slab %<select name="tax"><option value="0">0%</option><option value="5">5%</option><option value="10">10%</option><option value="20">20%</option><option value="30" selected>30%</option></select></label>
            </form>
            <div class="bcalc-out" aria-live="polite">
              <div class="bcalc-kpis"><div><span>Yield to maturity</span><b id="bc-ytm">–</b></div><div><span>Current yield</span><b id="bc-cy">–</b></div><div><span>Post-tax yield (approx.)</span><b id="bc-post">–</b></div><div><span>You invest</span><b id="bc-inv">–</b></div><div><span>Total interest</span><b id="bc-int">–</b></div><div><span>Total received</span><b id="bc-tot">–</b></div></div>
              <details class="bcalc-sched"><summary>Payment schedule</summary><div class="table-wrap"><table class="mk-table"><thead><tr><th>#</th><th>When</th><th>Interest</th><th>Principal</th></tr></thead><tbody id="bc-rows"></tbody></table></div></details>
              <p class="small-note">Illustration only. Ignores accrued interest, fees and the issuer's credit risk. Interest is taxed at your slab rate.</p>
            </div>
          </div>
        </div>
      </section>
'''

BOND_EXPLORER = BOND_EXPLORER_T.replace('BONDSV', B._v('assets/bonds.js')) if __import__('os').path.exists(B.ROOT + '/assets/bonds.js') else BOND_EXPLORER_T

# =================================================================================== LOANS
LOAN_TOOLS = '''      <section class="section lf" id="loan-finder">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Loan finder</p><h2>Which loan fits, and how much can you borrow?</h2>
            <p class="lede">Answer five questions to see the loan types that suit your need, an estimate of what lenders may offer, and the EMI. No sign-up, nothing is stored.</p></div>
          <div class="lf-grid">
            <form id="lf-form" class="lf-form" novalidate>
              <label>What do you need money for?<select name="purpose">
                <option value="home">Buy or build a home</option><option value="business">Business or working capital</option><option value="personal" selected>Personal needs (medical, wedding, travel)</option>
                <option value="car">Car</option><option value="education">Education</option><option value="urgent">Urgent, short-term (days to months)</option><option value="consolidate">Pay off costly debts</option></select></label>
              <label>Net monthly income ₹<input name="income" type="number" min="5000" step="1000" value="60000" /></label>
              <label>Existing EMIs per month ₹<input name="emis" type="number" min="0" step="500" value="0" /></label>
              <label>Your credit score<select name="score"><option value="800">750 and above</option><option value="720" selected>700–749</option><option value="670">650–699</option><option value="600">Below 650</option><option value="0">No credit history</option></select></label>
              <label>What can you offer as security?<select name="security"><option value="none">Nothing</option><option value="gold">Gold jewellery</option><option value="property">Residential or commercial property</option><option value="fd">Fixed deposit / mutual funds</option></select></label>
              <label>Repay over (years)<input name="years" type="number" min="1" max="30" value="5" /></label>
            </form>
            <div class="lf-out" id="lf-out" aria-live="polite"></div>
          </div>
          <p class="small-note">Estimates use typical lender rules (share of income for EMIs, loan-to-value limits) and an assumed interest rate per loan type. Actual offers depend on the lender. Kakani Wealth is not a lender or loan agent.</p>
        </div>
      </section>
      <section class="section alt" id="loan-calcs">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Loan calculators</p><h2>Save on loans you already have</h2></div>
          <div class="lc-grid">
            <form class="lc-card" id="prepay-calc" novalidate>
              <h3>Prepayment savings</h3>
              <label>Outstanding loan ₹<input name="p" type="number" value="3000000" min="10000" step="10000" /></label>
              <label>Interest rate %<input name="r" type="number" value="8.75" step="0.05" min="1" max="30" /></label>
              <label>Remaining years<input name="y" type="number" value="18" min="1" max="30" /></label>
              <label>Prepay now ₹<input name="x" type="number" value="300000" step="10000" min="0" /></label>
              <div class="lc-out" id="prepay-out"></div>
            </form>
            <form class="lc-card" id="bt-calc" novalidate>
              <h3>Balance transfer savings</h3>
              <label>Outstanding loan ₹<input name="p" type="number" value="3000000" min="10000" step="10000" /></label>
              <label>Current rate %<input name="r1" type="number" value="9.5" step="0.05" min="1" max="30" /></label>
              <label>New lender's rate %<input name="r2" type="number" value="8.75" step="0.05" min="1" max="30" /></label>
              <label>Remaining years<input name="y" type="number" value="15" min="1" max="30" /></label>
              <label>Transfer costs ₹ (fees, legal, stamp)<input name="c" type="number" value="25000" step="1000" min="0" /></label>
              <div class="lc-out" id="bt-out"></div>
            </form>
          </div>
        </div>
      </section>
'''

# =================================================================================== CREDIT HEALTH CHECK
SCORE_TOOL = '''      <section class="section sc" id="score-check">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Credit health check</p><h2>How healthy is your credit profile?</h2>
            <p class="lede">Six questions, one minute. You get an estimated score band and a personal action plan. This is not your bureau score: get the real one free from CIBIL, Experian, Equifax or CRIF High Mark.</p></div>
          <div class="sc-grid">
            <form id="sc-form" class="sc-form" novalidate>
              <fieldset><legend>Missed or late payments in the last 2 years</legend>
                <label><input type="radio" name="late" value="0" checked> None</label><label><input type="radio" name="late" value="1"> 1–2, under 30 days</label><label><input type="radio" name="late" value="2"> 3 or more, or 30+ days late</label><label><input type="radio" name="late" value="3"> Settled or written-off account</label></fieldset>
              <fieldset><legend>Credit card balances compared with limits</legend>
                <label><input type="radio" name="util" value="0" checked> Under 30%</label><label><input type="radio" name="util" value="1"> 30–50%</label><label><input type="radio" name="util" value="2"> Over 50%</label><label><input type="radio" name="util" value="9"> I don't have a credit card</label></fieldset>
              <fieldset><legend>Age of your oldest loan or card</legend>
                <label><input type="radio" name="age" value="0" checked> 5+ years</label><label><input type="radio" name="age" value="1"> 2–5 years</label><label><input type="radio" name="age" value="2"> Under 2 years</label><label><input type="radio" name="age" value="3"> No credit yet</label></fieldset>
              <fieldset><legend>Loan or card applications in the last 6 months</legend>
                <label><input type="radio" name="enq" value="0" checked> 0–1</label><label><input type="radio" name="enq" value="1"> 2–3</label><label><input type="radio" name="enq" value="2"> 4 or more</label></fieldset>
              <fieldset><legend>Your mix of credit</legend>
                <label><input type="radio" name="mix" value="0" checked> Secured loan (home/car/gold) and a card</label><label><input type="radio" name="mix" value="1"> Only cards or only personal loans</label><label><input type="radio" name="mix" value="2"> Several personal loans or app loans</label></fieldset>
              <fieldset><legend>Have you checked your report for errors this year?</legend>
                <label><input type="radio" name="chk" value="0"> Yes</label><label><input type="radio" name="chk" value="1" checked> No</label></fieldset>
            </form>
            <div class="sc-out" id="sc-out" aria-live="polite"></div>
          </div>
        </div>
      </section>
'''


def enhance(rel, html):
    blocks = {"bonds/index.html": BOND_EXPLORER, "loans/index.html": LOAN_TOOLS, "credit-score/index.html": SCORE_TOOL}
    b = blocks.get(rel)
    if not b or b[:60] in html:
        return html
    i = html.find("<main"); j = html.find("</section>", i) + len("</section>")
    return html[:j] + "\n" + b + html[j:]


# =================================================================================== CLAIMS hub (guidance) and SUPPORT
CLAIM_NOTE = ("Kakani Wealth is not an insurance company, agent, broker or web aggregator, and does not settle claims. Claim help is free guidance: we explain the process "
              "and documents, help you write to the insurer and escalate correctly, and track your request. The insurer decides every claim. We never ask for your "
              "medical reports, passwords, OTPs or bank details.")

P("claims/index.html", standalone=True, eyebrow="Claims", h1="Insurance claim help centre",
  lede="Stuck with a health, life, motor or travel claim? Request free claim help, track its status in My Account, and use our step-by-step guides and escalation routes.",
  crumbs=[("Claims", None)], form="contact", interest="General Enquiry", form_h="Ask a claim question",
  title="Insurance Claim Help: File, Track, Escalate | Kakani Wealth",
  desc="Free insurance claim help: step-by-step guides for health, life, motor and travel claims, a documents checklist, escalation to Bima Bharosa and the Ombudsman, and status tracking.",
  h2="How claim help works",
  facts=[("Cost", "Free"), ("Track status", "My Account > My claims"), ("Health cashless decision", "Within 1 hour of request (IRDAI)"), ("Escalation", "Insurer GRO → Bima Bharosa → Ombudsman")],
  related=[("Request claim help", "/claims/new/"), ("Track my claim", "/account/#claims"), ("Health insurance guide", "/insurance/health-insurance/"), ("Ombudsman guide", "/insurance/insurance-ombudsman-grievance/"), ("Support", "/support/")],
  cta="Request claim help",
  tabs=[
   ("Overview", f"""
1. **Request help**: sign in and tell us the insurer, policy type, claim type and what went wrong. Takes 3 minutes. [Request claim help](/claims/new/)
2. **We review**: within 2 working days we call you, explain what the policy says and what the insurer usually needs.
3. **You act, we guide**: we help you prepare the documents list and draft letters to the insurer; you send them from your own email or app.
4. **Track and escalate**: every step shows in **My Account > My claims**. If the insurer rejects or delays without good reason, we guide you through the grievance officer, Bima Bharosa and the Insurance Ombudsman.
| Status you will see | What it means |
| Received | We have your request |
| Under review | We are reading your policy terms and the insurer's response |
| Documents guidance shared | We have sent you the checklist or draft letter |
| With insurer | You have submitted or re-submitted to the insurer |
| Escalated | Complaint lodged with grievance officer, Bima Bharosa or Ombudsman |
| Resolved / Closed | Claim paid, decided, or you asked us to close |
> {CLAIM_NOTE}
"""),
   ("Health claims", """
## Cashless (network hospital)
1. Show the health card at the hospital's insurance desk; for planned admission, send pre-authorisation in advance; in an emergency, within 24 hours.
2. Under IRDAI's master circular on health insurance, insurers must decide cashless requests within 1 hour and give final discharge authorisation within 3 hours of the hospital's request.
3. At discharge, pay only for non-covered items, co-pay and deductibles.
## Reimbursement
1. Inform the insurer quickly; keep original bills, prescriptions, reports and the discharge summary.
2. File within the policy's time limit (often 15–30 days after discharge).
3. Answer document queries promptly; ask for every deduction in writing.
"""),
   ("Life and term claims", """
1. The nominee informs the insurer and gets a claim reference.
2. Submit the claim form, death certificate, policy document, nominee's ID and bank details, and medical or police papers where relevant.
3. Claims within 3 years of the policy start can be investigated for non-disclosure; after 3 years, Section 45 of the Insurance Act limits the insurer's right to repudiate except for fraud.
4. If the policy cannot be found, ask the insurer to search by the policyholder's name, date of birth and PAN; IRDAI's Bima Bharosa portal also helps with complaints.
"""),
   ("Motor claims", """
1. Inform the insurer immediately; file an FIR for theft, injury or third-party damage.
2. Photograph the vehicle and the spot; don't move it if a spot survey is needed.
3. Repair at a network garage for cashless, or any garage for reimbursement after the survey.
4. Third-party injury claims go to the Motor Accident Claims Tribunal; inform your insurer and share the FIR and court papers.
5. From 15 December 2026 policies follow IRDAI's four-section format; check which section (own damage, personal accident, liability) your claim falls under.
"""),
   ("Travel claims", """
1. In an emergency abroad, call the insurer's 24×7 assistance number first.
2. Baggage loss: get a Property Irregularity Report from the airline at the airport.
3. Theft or passport loss: file a local police report.
4. Keep all bills, boarding passes and reports; file within the time limit after returning.
"""),
   ("Documents", """
| Claim | Usually needed |
| Health reimbursement | Claim form, discharge summary, original bills and receipts, prescriptions, investigation reports, ID, cancelled cheque |
| Death (life / term) | Claim form, death certificate, policy document, nominee ID and bank proof, medical records or FIR and post-mortem report if applicable |
| Motor own damage | Claim form, RC, driving licence, policy, FIR (theft/injury), repair estimate and invoice |
| Travel | Claim form, passport and visa pages, tickets, medical bills, airline or police report |
> Send documents only to the insurer or its TPA through official channels. Do not upload medical records to Kakani Wealth.
"""),
   ("Rejected or delayed", """
1. Ask the insurer for the reason in writing, quoting the policy clause.
2. Write to the insurer's **grievance redressal officer**; insurers must acknowledge and respond within the timelines set by IRDAI (generally 14 days).
3. If unresolved, register on **Bima Bharosa** (bimabharosa.irdai.gov.in) or call the IRDAI toll-free number 155255.
4. Within one year of the insurer's final reply, approach the **Insurance Ombudsman** for your area; the service is free, and awards up to ₹50 lakh are binding on the insurer.
5. Consumer commissions remain available as a further route.
See our [Ombudsman guide](/insurance/insurance-ombudsman-grievance/).
"""),
  ],
  faqs=[("Is claim help really free?", "Yes. We don't charge for claim guidance and never take a share of the claim amount."),
        ("Can Kakani Wealth get my claim approved?", "No. Only the insurer decides claims. We help you understand the policy, prepare correctly and escalate when a decision looks wrong."),
        ("Where do I see my claim status?", "Sign in and open My Account > My claims. Each update we make appears there with a date and note."),
        ("Do I need to have bought the policy through you?", "No. Policies bought from any insurer or intermediary are welcome."),
        ("What should I not share?", "Medical reports, Aadhaar, card numbers, passwords and OTPs. We never need them.")])

P("support/index.html", standalone=True, eyebrow="Support", h1="Support: how can we help?",
  lede="Service requests, claim help, complaints and quick answers. Reach Pritesh Kakani by WhatsApp, phone or email; we reply within one working day.",
  crumbs=[("Support", None)], form="contact", interest="General Enquiry", form_h="Send a support request",
  title="Support: Service Requests, Claims, Complaints | Kakani Wealth",
  desc="Kakani Wealth support: raise service requests, get insurance claim help, track claim status, contact Pritesh Kakani, and escalate complaints. Replies within one working day.",
  h2="Get help fast",
  facts=[("WhatsApp / phone", "+91 86183 02179"), ("Email", "priteshkakani@outlook.com"), ("Hours", "Mon–Sat, 10 am – 7 pm"), ("Reply time", "Within one working day")],
  related=[("Talk to an expert", "/expert-call/"), ("Service requests", "/service-requests/"), ("Claim help", "/claims/"), ("Track my claim", "/account/#claims"), ("Grievance redressal", "/legal/grievance-redressal/")],
  cta="Send a support request",
  tabs=[
   ("Overview", """
| I want to | Go to |
| Talk to someone about investing | [Talk to an expert](/expert-call/) |
| Change bank, nominee, address or SIP; get statements | [Service requests](/service-requests/) |
| Get help with an insurance claim | [Claim help centre](/claims/) |
| See my claim or enquiry status | [My Account](/account/) |
| Raise a complaint | [Grievance redressal](/legal/grievance-redressal/) |
| Ask a quick question | WhatsApp [+91 86183 02179](https://wa.me/918618302179) |
"""),
   ("Contact", """
- **WhatsApp / phone**: +91 86183 02179
- **Email**: priteshkakani@outlook.com
- **Hours**: Monday to Saturday, 10 am to 7 pm IST (messages outside hours are answered next working day)
- **Meetings**: phone, WhatsApp or video call, by appointment
> We will never ask for OTPs, passwords, card numbers or money transfers to a personal account. Report any such request to us.
"""),
   ("Complaints", """
1. Write to priteshkakani@outlook.com with your reference number; we acknowledge within 2 working days and aim to resolve within 21 days.
2. Mutual fund complaints can also go to the AMC, then SEBI SCORES (scores.sebi.gov.in) and the SMART ODR portal.
3. See [Grievance redressal](/legal/grievance-redressal/) for the full escalation matrix.
"""),
  ],
  faqs=[("How fast do you reply?", "Within one working day for messages and support requests."),
        ("Do I need an account?", "Not for questions. Sign in to request claim help and track its status.")])

CLAIM_STATUS = [("received", "Received"), ("review", "Under review"), ("guidance", "Documents guidance shared"), ("insurer", "With insurer"),
                ("escalated", "Escalated"), ("resolved", "Resolved"), ("closed", "Closed")]


def claim_new_page():
    insurers = ["LIC", "Star Health", "Niva Bupa", "Care Health", "HDFC ERGO", "ICICI Lombard", "Bajaj Allianz / Bajaj General", "Tata AIG", "New India Assurance", "United India",
                "National Insurance", "Oriental Insurance", "SBI General", "SBI Life", "HDFC Life", "ICICI Prudential Life", "Max Life / Axis Max Life", "Aditya Birla", "Other"]
    opts = lambda xs: "".join(f"<option>{H.escape(x)}</option>" for x in xs)
    main = f'''    <main>
{M.hero("Claims", "Request free claim help", "Tell us about the claim. We review it within 2 working days and you can follow every step in My Account.", [("Claims", "/claims/"), ("Request help", None)], "#claim-form", "Start")}
      <section class="section" id="claim-form">
        <div class="wrap split split-top">
          <div>
            <h2>Before you start</h2>
            <ul class="checks"><li>Have your policy number or claim number handy, if you have them.</li><li>Do <b>not</b> share medical reports, Aadhaar, bank details, passwords or OTPs here.</li><li>You'll need to sign in, so only you can see your claim status.</li></ul>
            <p class="small-note">{H.escape(CLAIM_NOTE)}</p>
          </div>
          <div>
            <p id="claim-signin" class="form-card" hidden><b>Please sign in to request claim help.</b><br>Your requests and their status are private to your account.<br><a class="btn btn-accent" href="/login/?next=/claims/new/">Sign in or create account</a></p>
            <form class="contact-form" id="claim-new" novalidate hidden>
              <h3>Claim details</h3>
              <div class="form-row"><label>Full name *<input name="name" required maxlength="100" autocomplete="name" /></label><label>Mobile *<input name="phone" type="tel" inputmode="numeric" maxlength="10" required /></label></div>
              <label>Email<input name="email" type="email" maxlength="120" /></label>
              <div class="form-row"><label>Insurer *<select name="insurer" required><option value="">Select</option>{opts(insurers)}</select></label>
                <label>Policy type *<select name="policyType" required><option value="">Select</option>{opts(["Health", "Term / life", "Car", "Two-wheeler", "Travel", "Home", "Personal accident", "Other"])}</select></label></div>
              <div class="form-row"><label>Claim type *<select name="claimType" required><option value="">Select</option>{opts(["Cashless", "Reimbursement", "Death claim", "Maturity / survival benefit", "Own damage", "Third party", "Theft", "Other"])}</select></label>
                <label>What do you need help with? *<select name="issue" required><option value="">Select</option>{opts(["Planning to file", "Documents and process", "Claim delayed", "Claim partly paid", "Claim rejected", "Escalation / complaint"])}</select></label></div>
              <div class="form-row"><label>Claim or policy number<input name="claimNo" maxlength="40" /></label><label>Claim amount ₹ (approx.)<input name="amount" maxlength="20" inputmode="numeric" /></label></div>
              <label>Date of event or claim<input name="claimDate" type="date" /></label>
              <label>What happened? (no medical details)<textarea name="summary" rows="4" maxlength="600" placeholder="e.g. Reimbursement filed on 2 Dec, insurer asked for the same documents twice and has not replied."></textarea></label>
              <label class="consent"><input type="checkbox" name="consent" required /> <span>I agree to be contacted by Kakani Financial Services by call, WhatsApp or email about this claim request, and I understand claim help is guidance only and the insurer decides the claim. <a href="/legal/privacy-policy/">Privacy policy</a>.</span></label>
              <button class="btn btn-accent" type="submit">Submit claim help request</button>
              <p class="form-status" id="claim-msg" aria-live="polite"></p>
            </form>
          </div>
        </div>
      </section>
{B.disclaimer()}
    </main>'''
    B.write("claims/new/index.html", B.page("Request Insurance Claim Help | Kakani Wealth", "Request free insurance claim guidance from Kakani Wealth and track the status in My Account.", main, ' data-auth-page="claim-new"'))


def build_all():
    claim_new_page()
