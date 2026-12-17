"""Become a loan partner page (Urban Money style), honest about having no lender agreements yet."""
import build as B
import market as M
from products import CONSENT_HTML, HONEYPOT, FORM_NOTE

URL = "/partners/loan-partner/"

FEATURES = [
    ("📊", "One view of every case", "Track each customer you refer: enquiry, call, documents, applied, outcome."),
    ("🏦", "Lender rate updates", "Published rate ranges for personal, home, business and property loans, checked against official pages."),
    ("⏱️", "Real-time status", "Status updates on WhatsApp as each case moves, so you can keep your customer informed."),
    ("🧮", "Eligibility in 1 minute", "Use our eligibility checker with your customer before you share a case."),
    ("🤝", "One point of contact", "A named person handles your cases end to end, by call or WhatsApp."),
]
WHO = ["Chartered accountants and tax consultants", "Property dealers and builders", "Insurance and mutual fund distributors",
       "Car and two-wheeler dealers", "Existing loan connectors / DSAs", "Business owners with a wide network"]
STEPS = [("Register interest", "Share your name, city and the kind of customers you meet."),
         ("We call you", "We explain how referrals work today and what each lender needs."),
         ("Refer a customer", "Send the case on WhatsApp or through the eligibility checker."),
         ("Track it", "Follow each case until the lender's decision.")]
FAQ = [
    ("Do you pay referral commission?", "Not yet. Kakani Wealth has no lender agreements today, so we do not offer or promise any payout. If that changes we will share written terms with registered partners before any case is referred."),
    ("Is Kakani Wealth a bank, NBFC or DSA?", "No. Kakani Wealth is not a lender, NBFC or loan agent. We help customers compare published rates and apply directly with lenders. Approval, rate and amount are always the lender's decision."),
    ("What details can I share about my customer?", "Only name, mobile, city, loan type and rough amount, with the customer's permission. Never send PAN, Aadhaar, bank statements, OTPs or passwords on WhatsApp or through our forms."),
    ("Is there any joining fee?", "No. Registering interest is free and does not commit you to anything."),
]


def build_all():
    feats = "".join(f'<div class="pt-feat"><span aria-hidden="true">{i}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in FEATURES)
    who = "".join(f"<li>{w}</li>" for w in WHO)
    steps = "".join(f'<li><b>{n}. {t}</b><span>{d}</span></li>' for n, (t, d) in enumerate(STEPS, 1))
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
    opts = "".join(f"<option>{w}</option>" for w in WHO + ["Other"])
    form = f'''<form class="lead-form contact-form pt-form" id="pt-form" data-kind="loan-partner" novalidate>
            <h2>Register as a loan partner</h2>
            <label>Full name<input name="name" required autocomplete="name" maxlength="100"></label>
            <label>Mobile<div class="pt-ph"><span>+91</span><input name="phone" type="tel" inputmode="numeric" required autocomplete="tel" maxlength="13" placeholder="10-digit mobile"></div></label>
            <label>City<input name="city" required maxlength="60" placeholder="e.g. Pune"></label>
            <label>You are a<select name="purpose">{opts}</select></label>
            <label>Loan cases you could refer each month<select name="note"><option>1–2</option><option>3–5</option><option>6–10</option><option>More than 10</option></select></label>
            <input type="hidden" name="product" value="Loan partner">
            {HONEYPOT}{CONSENT_HTML}
            <button class="btn btn-accent" type="submit">Register interest</button>
            {FORM_NOTE}
          </form>'''
    main = f'''    <main>
{M.hero("Partners", "Kakani Wealth Loan Partner Program", "Meet people who need a loan? Refer them to us, and we help them compare lenders' published rates and apply directly with the lender. You track every case in one place.", [("Become a Partner", None)], "#pt-form", "Register interest")}
      <div class="wrap"><p class="pt-note"><b>Please note:</b> Kakani Wealth has no lender agreements yet and does not offer or promise referral commission. Registering only records your interest.</p></div>
      <section class="section"><div class="wrap pt-grid">
        <div>
          <h2>What you get</h2><div class="pt-feats">{feats}</div>
          <h2>Who can join</h2><ul class="pt-who">{who}</ul>
          <h2>How it works</h2><ol class="pt-steps">{steps}</ol>
          <h2>Questions</h2><div class="faq">{faq}</div>
        </div>
        <aside class="pt-side">{form}</aside>
      </div></section>
{B.disclaimer()}
    </main>'''
    B.write("partners/loan-partner/index.html", B.page("Become a Loan Partner | Kakani Wealth",
        "Refer customers who need a loan and track every case in one place. Free to join. Kakani Wealth is not a lender or loan agent.", main))
