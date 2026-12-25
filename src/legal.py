"""Legal and disclosure pages (MASTER PROJECT spec section 10).

Facts not yet confirmed by Pritesh are shown as [BRACKETED PLACEHOLDERS] rather than invented.
These pages do not make the business "fully compliant"; see the lawyer-review list in the project report.
"""
import build as B
import market as M
import products as P

EFFECTIVE = "10 December 2026"
VERSION = "v1.0"
PAGE_VERSIONS = {"grievance-redressal": "v1.1", "privacy-policy": "v1.2", "cookie-policy": "v1.2", "data-retention": "v1.1"}
TBC = lambda t: f'<span class="tbc">[{t}]</span>'

ENTITY = f'''<div class="table-wrap"><table class="mk-table legal-ids"><tbody>
<tr><th>Brand</th><td>Kakani Wealth</td></tr>
<tr><th>Legal operating entity</th><td>Pritesh Kakani, trading as Kakani Financial Services ({TBC("LEGAL FORM, e.g. sole proprietorship, TO BE CONFIRMED")}; GSTIN {TBC("TO BE CONFIRMED, if registered")})</td></tr>
<tr><th>Registered intermediary roles</th><td>AMFI-Registered Mutual Fund Distributor, ARN-373766, EUIN E717134 · APMI-registered PMS distributor, APRN10835</td></tr>
<tr><th>What we are not</th><td>Not a bank, NBFC, lender, insurer, insurance intermediary, stockbroker, Online Bond Platform Provider, SEBI-registered investment adviser, research analyst, portfolio manager, AIF manager or PFRDA Point of Presence</td></tr>
<tr><th>Partner institutions</th><td>No transaction partner is currently identified for bonds or corporate fixed deposits on this website. No lender, insurer or card-issuer partners are in place. Any future partner will be named here before customer details are referred.</td></tr>
<tr><th>Product manufacturers</th><td>Mutual fund schemes are managed by the respective asset management companies (AMCs); PMS strategies by the respective SEBI-registered portfolio managers; bonds and corporate FDs are issued by the respective issuers</td></tr>
<tr><th>Our customer-facing role</th><td>For mutual funds and PMS, we act within the relevant distribution registration. Other product pages are educational or enquiry-only unless a named authorised partner arrangement is disclosed. Any transaction is placed only on your instruction through the relevant authorised provider.</td></tr>
<tr><th>Address</th><td>108, Bhagirathi, Renavikar Nagar, Savedi, Ahilyanagar 414003, Maharashtra, India</td></tr>
<tr><th>Contact</th><td>priteshkakani@outlook.com · WhatsApp / call +91 86183 02179</td></tr>
</tbody></table></div>'''

CONTACT = 'Email <a href="mailto:priteshkakani@outlook.com">priteshkakani@outlook.com</a> or WhatsApp / call <a href="https://wa.me/918618302179">+91 86183 02179</a>.'


def S(title, *paras):
    body = "".join(p if p.lstrip().startswith("<") else f"<p>{p}</p>" for p in paras)
    return f'<h2 class="legal-h">{title}</h2>{body}'


def UL(*items):
    return "<ul class=\"checks\">" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


PAGES = [
    ("terms", "Terms and Conditions", "The rules for using kakaniwealth.com and its tools.", [
        S("Who we are", ENTITY),
        S("Acceptance", "By using this website you agree to these terms. If you do not agree, please do not use the site."),
        S("What the website is for",
          "The site gives educational information, calculators and a way to send enquiries. It is not an offer or solicitation to buy any product in any jurisdiction where that would be unlawful.",
          "Each product page shows its status: available through us, available via an authorised partner, enquiry only, or coming soon. See <a href=\"/product-availability/\">What we offer</a>."),
        S("No investment advice",
          "We are a distributor, not a SEBI-registered investment adviser. Any explanation we give is incidental to distribution. You decide whether to invest, after reading the scheme or offer documents."),
        S("Calculators and rates", "Calculator results are estimates based on the inputs and assumptions shown. Rates, returns and fees quoted for comparison may change and are not offers. Past performance does not indicate future returns."),
        S("Your account", "If you create an account you are responsible for keeping access to your Google account or mobile number secure. You can delete your account any time from My Account."),
        S("Money", "We never accept investment money, premiums or loan repayments. Payments for investments go from your own bank account directly to the AMC, issuer, exchange clearing corporation or authorised platform."),
        S("Intellectual property", "Text, calculators and design on this site belong to Kakani Wealth unless stated. Scheme names and trademarks belong to their owners."),
        S("Liability", "We take care to keep information accurate but do not guarantee it is complete or current. To the extent permitted by law, we are not liable for losses from relying on general website content without reading product documents."),
        S("Governing law", f"Indian law applies. Courts at {TBC('JURISDICTION, e.g. Ahilyanagar, TO BE CONFIRMED')} have jurisdiction, without affecting your right to use the grievance routes in our <a href=\"/legal/grievance-redressal/\">Grievance Redressal Policy</a>."),
    ]),
    ("privacy-policy", "Privacy Policy", "What personal data we collect, why, and your rights under the Digital Personal Data Protection Act, 2023.", [
        S("Who is responsible", ENTITY, f"We are the data fiduciary for data collected on this website. Contact for privacy matters: {CONTACT}"),
        S("What we collect",
          UL("Enquiry details you type: name, mobile, email (optional), city, the product or service you ask about, approximate amount or range where asked, preferred contact time and any message. Website forms and Kakani Bot attempt to save these details to Firebase. The bot only submits after you explicitly agree to contact for this enquiry. If a website form database save is unavailable or rejected, up to five pending form enquiries may be kept in local storage in the browser used. The site retries them on a later visit; each pending form record is removed when saved or after seven days, whichever comes first. Expired records are deleted from the browser queue. A reference shown on screen is not proof that a lead was saved.",
             "Your consent record: the consent text version and the time you agreed.",
             "How you reached us: source, campaign and landing page (from the link you used), stored on your device for up to 90 days and attached to an enquiry.",
             "Account details if you sign in: name, email, mobile, city, sign-in method, and reminders you add.",
             "Claim help requests: insurer, policy type, claim type, claim or policy number, approximate amount, date and a short summary you write, plus the status updates we add. We do not collect medical records, identity documents or bank details for claim help.",
             "Anonymous click counts, for example how many times a WhatsApp button was tapped on a page."),
          "We do not ask for Aadhaar, PAN, bank account or card numbers, passwords, OTPs or medical records in enquiry forms. KYC documents for an investment are collected only through the authorised KYC process when you choose to invest."),
        S("Why we use it",
          UL("To reply to your enquiry and give the information or service you asked for.",
             "To keep a record of consent and of our communication, as regulators expect from distributors.",
             "To understand which pages and campaigns bring enquiries, without sending your personal details to advertising or analytics companies.",
             "To send marketing only if you separately opt in; you can opt out any time.")),
        S("Who we share it with",
          "Only as needed for what you asked: the AMC, RTA, exchange platform or portfolio manager when you invest, and our team members who handle your enquiry. We do not currently share bond or corporate FD enquiries with a transaction platform because no such partner is identified on this website. If that changes, the partner and purpose will be shown before you are asked for specific consent.",
          "Service providers may include Google Firebase (database and sign-in), Google Calendar (if you book a call), GitHub Pages (website hosting) and WhatsApp (only if you choose to message us). Our Firestore database is located in Mumbai, India (asia-south1); Firebase sign-in data is processed by Google. Pending enquiry data in your browser is not proof of receipt by Kakani Wealth."),
        S("How long we keep it", "See our <a href=\"/legal/data-retention/\">Data Retention and Deletion Policy</a>."),
        S("Your rights",
          UL("Ask what personal data we hold about you and how it is used.",
             "Correct or update it.",
             "Withdraw consent and ask us to erase it, subject to records we must keep by law.",
             "Nominate someone to exercise your rights if you die or become incapable.",
             "Complain to us first, then to the Data Protection Board of India."),
          f"To use any right: {CONTACT} We reply within {TBC('RESPONSE TIME, proposed 30 days, TO BE CONFIRMED')}."),
        S("Security", "Access to enquiry records is restricted by role: sales staff see only enquiries assigned to them, and every change is logged. Data is encrypted in transit (HTTPS)."),
        S("Changes", f"Version v1.2, effective {EFFECTIVE}. We will update this page and its version if anything changes."),
    ]),
    ("cookie-policy", "Cookie Policy", "What this site stores in your browser.", [
        S("What we store",
          '<div class="table-wrap"><table class="mk-table"><thead><tr><th>Name</th><th>Where</th><th>Purpose</th><th>How long</th></tr></thead><tbody>'
          '<tr><td>kw_src</td><td>Local storage</td><td>Remembers which link or campaign brought you, attached to an enquiry</td><td>90 days</td></tr>'
          '<tr><td>kw_last_submit</td><td>Local storage</td><td>Prevents accidental double submission</td><td>Until cleared</td></tr>'
          '<tr><td>kw_pending</td><td>Local storage</td><td>Temporarily queues up to five enquiries that could not be saved, and retries them on a later visit</td><td>Up to 7 days or until saved</td></tr>'
          '<tr><td>kw_products</td><td>Session storage</td><td>Caches which products are available</td><td>5 minutes</td></tr>'
          '<tr><td>Firebase sign-in</td><td>IndexedDB</td><td>Keeps you signed in, only if you create an account</td><td>Until you sign out</td></tr>'
          '<tr><td>Service worker cache</td><td>Cache storage</td><td>Lets pages load faster and offline</td><td>Until updated</td></tr>'
          '</tbody></table></div>'),
        S("Third parties", "The booking calendar on the Talk to Pritesh page is provided by Google and may set Google cookies when it loads. WhatsApp links open WhatsApp, which has its own privacy policy."),
        S("Analytics", "We use Google Analytics 4, Google Tag Manager and Microsoft Clarity with Google Consent Mode. Before you choose, and if you choose Only essential, these tools run without cookies: Google receives anonymous, cookie-free signals (page viewed, event name, approximate region from the network, browser type), and Clarity records anonymous page interactions without setting cookies, with text you type masked. If you choose Accept analytics, they may also set analytics cookies (such as _ga, _ga_*, _clck and _clsk, kept up to 13 months) to recognise repeat visits. Events never include your name, phone number, email, amounts or other personal or financial details. You can change your choice by clearing site data, which brings the banner back."),
        S("Advertising", "Advertising storage and ad personalisation are always off. Advertising tags (Meta Pixel, Google Ads), if we add them, load only after you choose Accept analytics."),
        S("Control", "You can clear site data in your browser settings at any time."),
    ]),
    ("risk-disclosure", "Risk Disclosure", "The main risks of the products discussed on this site.", [
        S("General", "All investments carry risk. The value of investments can go down as well as up, and you may get back less than you invested. Past performance does not indicate future returns. Nothing on this site guarantees returns."),
        S("Mutual funds", P.MF_RISK + " Equity funds can fall sharply in the short term. Debt funds carry interest-rate, credit and liquidity risk. Check the riskometer in each scheme's documents."),
        S("PMS", "PMS portfolios are concentrated and can be more volatile than mutual funds. The minimum investment is ₹50 lakh. Fees, including any performance fee, reduce returns."),
        S("Bonds and corporate FDs", "Bonds and corporate FDs are not bank deposits and are not insured by DICGC. The issuer may delay or default on interest or principal. Bond prices fall when interest rates rise. Many bonds are hard to sell before maturity. A credit rating is an opinion, not a guarantee."),
        S("SIF, AIF and NPS", "These are complex or long-lock-in products. Through us they are for education and interest registration only."),
        S("Loans", "Borrowing creates a repayment obligation. Missed payments hurt your credit score and can lead to loss of security. Check the Key Fact Statement from the lender before signing."),
        S("Insurance", "Insurance is a contract of protection; read the policy wording, exclusions and waiting periods. Through us, insurance is information and interest registration only."),
    ]),
    ("mutual-fund-distribution", "Mutual Fund Distribution Disclosure", "How we work as an AMFI-Registered Mutual Fund Distributor.", [
        S("Our registration", "Pritesh Kakani is an AMFI-Registered Mutual Fund Distributor, ARN-373766, EUIN E717134. You can verify the ARN on the AMFI website."),
        S("What we do", "We share scheme information, explain costs and risks, help with KYC and place transactions only on your instruction through the AMC, RTA or exchange platforms. Transactions are authorised by you, usually by OTP, and paid from your own bank account to the fund house."),
        S("What we do not do", "We are not a SEBI-registered investment adviser and do not charge advisory fees. We do not guarantee returns or promise outperformance."),
        S("Commission", 'We receive trail commission from AMCs on regular plans; there are no upfront commissions. Direct plans have no distributor commission and a lower expense ratio. Details: <a href="/commission-disclosure/">Commission Disclosure</a>.'),
        S("Scheme data", "Scheme information shown on this site is for education. Always rely on the Scheme Information Document, Key Information Memorandum and the latest factsheet from the AMC."),
        S("Risk", P.MF_RISK),
    ]),
    ("insurance-disclosure", "Insurance Disclosure", "Our status for insurance.", [
        S("Current status", f"Insurance is <b>{P.LABEL[P.ENQUIRY].lower()}</b>. " + P.PRODUCTS["ins"][3]),
        S("What the pages are", "Guides and calculators on life, health, motor, travel, home and commercial insurance are educational. Interest forms let you register interest; we do not pass your details to any insurer or intermediary."),
        S("If this changes", "If we later act through an IRDAI-registered intermediary or as an authorised person under one, this page will name the intermediary, the registration number and the exact product categories permitted."),
        S("Where to buy", "You can buy directly from an IRDAI-registered insurer or through an IRDAI-registered intermediary. Verify registrations on the IRDAI website."),
    ]),
    ("loan-distribution", "Loan Distribution Disclosure", "Our status for loans.", [
        S("Current status", f"Loans are <b>{P.LABEL[P.ENQUIRY].lower()}</b>. " + P.PRODUCTS["loans"][3]),
        S("What we do not do", UL("Approve or sanction loans, or promise approval.", "Quote final interest rates; rates shown are indicative market ranges for education.", "Claim you are pre-approved.", "Collect fees, EMIs or repayments.", "Run a digital lending app.")),
        S("If this changes", "Before we pass any enquiry to a lender, this page will name each lender (bank, NBFC or housing finance company) we have an agreement with, our role, and the grievance officer for the lender, as required under the Reserve Bank of India (Digital Lending) Directions, 2025 where they apply."),
    ]),
    ("bond-distribution", "Bond Distribution Disclosure", "Current status of bond and corporate FD information on this website.", [
        S("Current status", "Kakani Wealth is not an Online Bond Platform Provider (OBPP). No OBPP partner is currently identified as active on this website. Bond and corporate FD pages are educational and enquiry-only; no transaction is offered through Kakani Wealth unless an authorised arrangement is confirmed and disclosed here."),
        S("Our role", "We provide general product information only. We do not execute bond transactions, operate an OBPP, hold securities or accept investment money."),
        S("What to check for every bond", UL("Issuer and instrument type", "Credit rating and rating agency", "Coupon, yield to maturity and payment frequency", "Maturity date and any call or put options", "Secured or unsecured", "Minimum investment", "Liquidity before maturity", "Tax treatment of interest and gains", "Offer document or information memorandum")),
        S("Risks", P.PRODUCTS["bonds"][3]),
        S("Fees", "No bond or corporate FD distribution fee is represented as currently available through Kakani Wealth. Any future remuneration and conflicts will be disclosed before a transaction."),
        S("Sharing your details", "We do not currently share bond or corporate FD enquiries with an OBPP partner. If a partner arrangement becomes active, the partner name and separate consent wording will be published before any data is shared."),
    ]),
    ("grievance-redressal", "Grievance Redressal Policy", "How to raise a complaint, who handles it, timelines and where to escalate.", [
        S("Our principles", UL("Every complainant is treated fairly, courteously and without charge.", "Complaints are acknowledged, recorded and answered in writing.", "We aim to resolve complaints quickly and explain our reasons when we cannot do what is asked.", "Complaint patterns are reviewed to fix the underlying causes.")),
        S("Scope", "This policy covers our services as an AMFI-registered mutual fund distributor and APMI-registered PMS distributor, enquiries made on our websites (kakaniwealth.com, kakanihomes.com, kakanimart.com), our communications, and the handling of your personal data."),
        S("Escalation matrix", f'''<div class="table-wrap"><table class="mk-table"><thead><tr><th>Level</th><th>Who</th><th>How to reach</th><th>Timeline</th></tr></thead><tbody>
<tr><td>Level 1</td><td>Customer service (Kakani Financial Services)</td><td>{CONTACT}</td><td>Acknowledgement within {TBC("2 working days, TO BE CONFIRMED")}; resolution target 7 working days</td></tr>
<tr><td>Level 2</td><td>Grievance Officer: Pritesh Kakani {TBC("OR A DIFFERENT DESIGNATED OFFICER, TO BE CONFIRMED")}</td><td>Email with subject 'Grievance – Level 2' and your reference</td><td>Resolution target 14 days from escalation</td></tr>
<tr><td>Level 3</td><td>Product provider</td><td>AMC investor service desk or RTA (CAMS / KFintech) for mutual funds; the portfolio manager's grievance officer for PMS</td><td>As per the provider's policy</td></tr>
<tr><td>Level 4</td><td>Regulators and ODR</td><td>SEBI SCORES (<a href="https://scores.sebi.gov.in" rel="noopener">scores.sebi.gov.in</a>) and SMART ODR (<a href="https://smartodr.in" rel="noopener">smartodr.in</a>)</td><td>If unresolved within 21 days or you are not satisfied</td></tr>
</tbody></table></div>''', "Please include your name, mobile number, the product or page concerned, your enquiry reference (KW-…) if any, and what outcome you want. We never ask for OTPs, passwords or full account numbers."),
        S("Other complaints", "Personal data complaints can be taken to the Data Protection Board of India after first contacting us. Complaints about loans or insurance providers go to the lender or insurer and then the RBI Integrated Ombudsman (cms.rbi.org.in) or the Insurance Ombudsman; we do not distribute those products today. Report suspected fraud using our name to the cybercrime helpline 1930 or cybercrime.gov.in."),
        S("Review", "This policy and complaint trends are reviewed at least once a year."),
    ]),
    ("fair-practices", "Fair Practices and Responsible Distribution", "How we recommend, disclose and communicate as a distributor.", [
        S("Suitability first", UL("We understand your goals, horizon and risk profile before suggesting any scheme.", "We do not recommend products only because they pay higher commission.", "We explain risks, costs, lock-ins and exit loads in plain language before you invest.")),
        S("Transparency", UL("We disclose that we are a distributor paid by fund houses and portfolio managers, and the commission we receive, as required.", "We state clearly what we do not do: we are not a bank, NBFC, insurer, insurance intermediary, stockbroker or investment adviser.", 'See our <a href="/commission-disclosure/">commission disclosure</a> and <a href="/product-availability/">what we offer</a>.')),
        S("Your money and data", UL("Investments are always made in your own name and paid from your own bank account to the fund house; we never hold your money.", "We never ask for OTPs, passwords or card numbers.", "We collect only the information needed and follow our privacy and data retention policies.")),
        S("Communication", UL("We contact you only after you ask us to, and you can opt out at any time.", "No pressure selling and no guaranteed-return claims.", "Calls at reasonable hours.")),
        S("If something goes wrong", 'Use our <a href="/legal/grievance-redressal/">grievance redressal policy</a>.'),
    ]),
    ("corporate-information", "Corporate Information", "Who we are, our registrations and how to reach us.", [
        S("Entity and registrations", ENTITY),
        S("Group websites", UL('<a href="https://kakaniwealth.com/">Kakani Wealth</a>: mutual fund and PMS distribution, financial education and tools.', '<a href="https://kakanihomes.com/">Kakani Homes</a>: property listings and guides (not a RERA-registered agent).', '<a href="https://kakanimart.com/">KakaniMart</a>: business supplies marketplace (sample listings).')),
        S("Where we serve", "We serve clients online across India and NRIs abroad, by phone and video. Our only office address is the one listed above."),
        S("Policies", UL('<a href="/legal/terms/">Terms and conditions</a>', '<a href="/legal/privacy-policy/">Privacy policy</a>', '<a href="/legal/grievance-redressal/">Grievance redressal</a>', '<a href="/legal/fair-practices/">Fair practices</a>', '<a href="/legal/risk-disclosure/">Risk disclosure</a>')),
    ]),
    ("consent-policy", "Customer Consent and Communication Policy", "What you agree to when you send an enquiry, and how we contact you.", [
        S("Consent text and version", f"Every enquiry form uses this consent text, version <b>{P.CONSENT_VERSION}</b>:",
          f"<blockquote class=\"legal-quote\">{P.CONSENT_TEXT}</blockquote>",
          "We store the version and the time you agreed with your enquiry. Kakani Bot conversations record consent as version bot-2026-12-v1 when you tap \"Yes, go ahead\"."),
        S("Partner sharing", "Where a product is offered through a partner, the form shows a separate optional box naming the partner. We share your details with that partner only if you tick it."),
        S("How we contact you", "By call, WhatsApp, SMS or email about the enquiry you sent, at the time you prefer where you told us. We do not send unsolicited bulk messages."),
        S("Marketing", "Marketing messages (newsletters, offers) are sent only if you separately opt in, for example in My Account. Every marketing message offers a way to stop."),
        S("Withdrawing consent", f"{CONTACT} Reply STOP on WhatsApp, or untick marketing in My Account. Withdrawal does not affect messages already sent or records we must keep."),
        S("What we never ask for", "OTPs, passwords, PINs, card numbers or bank login details. If someone claiming to be from Kakani Wealth asks for these, do not share them and report it to us."),
    ]),
    ("data-retention", "Data Retention and Deletion Policy", "How long we keep data and how to have it deleted.", [
        S("Retention periods",
          '<div class="table-wrap"><table class="mk-table"><thead><tr><th>Data</th><th>Kept for</th></tr></thead><tbody>'
          f'<tr><td>Enquiries that did not lead to an investment</td><td>{TBC("PROPOSED: 3 years from last contact, TO BE CONFIRMED")}</td></tr>'
          f'<tr><td>Client records, consent and communication linked to transactions</td><td>{TBC("PERIOD REQUIRED UNDER SEBI / AMFI RECORD-KEEPING RULES, TO BE CONFIRMED BY COMPLIANCE REVIEW")}</td></tr>'
          '<tr><td>Unsent website enquiries stored in the browser</td><td>Up to 7 days or until saved, whichever comes first</td></tr>'
          '<tr><td>Account profile and reminders</td><td>Until you delete your account</td></tr>'
          '<tr><td>Claim help requests and status history</td><td>Up to 3 years after the request is closed, or earlier on request unless the law requires us to keep it</td></tr>'
          '<tr><td>Anonymous click counts</td><td>Up to 2 years</td></tr>'
          '<tr><td>Anti-spam marker (last 10 digits of mobile and the latest enquiry reference)</td><td>Overwritten on each enquiry; deleted with your data on request</td></tr>'
          '<tr><td>Audit log of staff changes</td><td>As long as the related records</td></tr>'
          '</tbody></table></div>'),
        S("Deleting your data", f"Signed-in users can delete their account and reminders from My Account. For enquiries: {CONTACT} We delete within {TBC('30 days, TO BE CONFIRMED')}, except records we must keep by law, which we restrict and then delete when the period ends."),
    ]),
    ("referral-partner-terms", "Referral and Partner Terms", "Terms for people who refer customers to Kakani Wealth.", [
        S("Who can refer", "Chartered accountants, tax professionals and other individuals approved by us. Approval is by invitation to the referral partner portal."),
        S("What a referrer may do", UL("Introduce a customer who has agreed to be contacted by Kakani Wealth.", "Submit the customer's name, mobile, city and the product they asked about through the portal.")),
        S("What a referrer must not do", UL("Advise, recommend or sell any financial product, or promise returns, approval or rates.", "Collect money, documents, OTPs or passwords from customers.", "Use the Kakani Wealth name in advertising without written approval.", "Submit anyone without their consent.")),
        S("Regulatory limits", "Sharing of mutual fund commission with anyone who is not an AMFI-registered distributor is not permitted. Any referral fee arrangement must be lawful for the product concerned and agreed in writing before any referral."),
        S("Fees", f"{TBC('REFERRAL FEE STRUCTURE, IF ANY, TO BE AGREED IN WRITING; NONE IS PROMISED ON THIS PAGE')}"),
        S("Data", "Referrers see only the status of their own referrals, not our internal notes or commission records. Referrers must keep customer details confidential."),
        S("Ending", "Either side may end the arrangement at any time by written notice. We may remove portal access immediately if these terms are breached."),
    ]),
]


def legal_page(slug, title, lede, sections):
    page_version = PAGE_VERSIONS.get(slug, VERSION)
    others = "".join(f'<li><a href="/legal/{s}/"{" aria-current=\"page\"" if s == slug else ""}>{t}</a></li>' for s, t, _l, _x in PAGES)
    main = f'''    <main>
{M.hero("Legal", title, lede, [("Legal", "/legal/"), (title, None)], "/legal/grievance-redressal/", "Raise a grievance")}
      <section class="section">
        <div class="wrap legal-wrap">
          <article class="legal-body">
            <p class="legal-meta">Version {page_version} · Effective {EFFECTIVE}</p>
            {"".join(sections)}
            <p class="legal-meta">Text in [square brackets] is information we have not yet confirmed. Questions: {CONTACT}</p>
          </article>
          <nav class="legal-nav" aria-label="Legal pages"><h3>Legal pages</h3><ul>{others}<li><a href="/commission-disclosure/">Commission Disclosure</a></li><li><a href="/product-availability/">What We Offer</a></li></ul></nav>
        </div>
      </section>
{B.disclaimer()}
    </main>'''
    B.write(f"legal/{slug}/index.html", B.page(f"{title} | {B.SITE}", f"{lede} Kakani Wealth, AMFI-Registered Mutual Fund Distributor ARN-373766.", main))


def index_page():
    cards = "".join(f'<a class="mini-card legal-card" href="/legal/{s}/"><h3>{t}</h3><p>{l}</p></a>' for s, t, l, _x in PAGES)
    main = f'''    <main>
{M.hero("Legal", "Legal and disclosures", "Who we are, what we offer, how we are paid, how we use your data and how to complain.", [("Legal", None)], "/legal/grievance-redressal/", "Raise a grievance")}
      <section class="section">
        <div class="wrap">
          {ENTITY}
          <div class="mini-grid legal-grid">{cards}<a class="mini-card legal-card" href="/commission-disclosure/"><h3>Commission Disclosure</h3><p>How we are paid.</p></a><a class="mini-card legal-card" href="/product-availability/"><h3>What We Offer</h3><p>Status of every product.</p></a></div>
        </div>
      </section>
{B.disclaimer()}
    </main>'''
    B.write("legal/index.html", B.page(f"Legal and Disclosures | {B.SITE}", "Terms, privacy, risk, distribution disclosures, grievance redressal, consent and data retention policies of Kakani Wealth.", main))


def build_all():
    for slug, title, lede, sections in PAGES:
        legal_page(slug, title, lede, sections)
    index_page()
