"""Tax pricing (1 Jan 2027). Set by Pritesh to be in line with leading online tax platforms; edit PRICES to change.
CA-only services (audit, scrutiny, NRI/foreign DTAA, GST, TDS, company, DSC) are quoted and billed by the independent CA/CS."""
import html as H
import build as B
import market as M
import tax as T

PRICES = {  # plan key: (name, price, covers, form)
 "standard": ("Standard", 1999, "Salary from one employer, one house property, interest and other income", "ITR-1 / ITR-2"),
 "multi16": ("Multiple Form 16", 2499, "Everything in Standard plus salary from two or more employers", "ITR-1 / ITR-2"),
 "business": ("Freelancer / business", 3999, "Multiple Form 16 plus multiple house properties and presumptive income (44AD/44ADA)", "ITR-4 / ITR-3"),
 "capgain": ("Capital gains", 5999, "Business plus capital gains on shares, funds, property, gold, and section 89 relief", "ITR-2 / ITR-3"),
 "trader": ("F&O and intraday trader", 6999, "Capital gains plus F&O and intraday business income, turnover working, loss carry forward", "ITR-3"),
}
ADDONS = [
 ("Revised or belated return", "₹999", "For returns we prepared; ₹1,999 if first filed elsewhere. 234F late fee is paid by you to the government."),
 ("Updated return (ITR-U)", "₹2,499", "Plus the additional tax you pay to the government."),
 ("143(1) intimation and rectification", "Free for our filing clients", "₹999 for others. Scrutiny and demand replies are handled by an independent CA."),
 ("Advance tax computation", "₹499 per year", "Free with Capital gains and Trader plans."),
 ("Free tax-saving review", "Free", "15-minute call comparing regimes and deductions."),
 ("HUF formation guidance", "₹1,499", "Deed format, PAN and bank account steps. Stamp duty and notary are paid by you."),
 ("PAN card assistance", "₹299", "Guidance for new PAN, correction or Aadhaar link; government fees paid by you."),
 ("NRI and foreign income", "Quoted by the CA", "DTAA and foreign asset schedules through an independent CA."),
 ("GST registration and returns", "Quoted by the CA / GST practitioner", "We connect you with them; you pay them directly."),
 ("TDS returns, DSC, company registration", "Quoted by the CA / CS", "You pay them directly; we take no share."),
 ("Tax audit", "Quoted by the CA", "Only a practising CA can sign an audit."),
]
TERMS = "Prices are for FY 2026-27 returns and include all our charges (GST will be added only if and when we are GST-registered). Government fees, late fees and taxes are separate and paid by you directly."

def fmt(n): return "₹" + f"{n:,}".replace(",", "X").replace("X", ",") if n < 100000 else str(n)

def page():
    cards = "".join(f'<div class="pr-card{" pr-hot" if k == "capgain" else ""}"><h3>{H.escape(n)}</h3><p class="pr-price">{fmt(p)}</p><p>{H.escape(c)}</p><p class="oa-small">Usual form: {f}</p><a class="btn btn-accent btn-sm" href="/tax/expert-assisted-filing/#tax-lead">Choose {H.escape(n)}</a></div>' for k, (n, p, c, f) in PRICES.items())
    add = "".join(f"<tr><td><b>{H.escape(a)}</b></td><td>{H.escape(b)}</td><td>{H.escape(c)}</td></tr>" for a, b, c in ADDONS)
    faqs = [("Do I pay before or after?", "After a free call we confirm the plan; you pay once your computation is ready and before you file."),
            ("What if my case turns out simpler or harder?", "We move you to the right plan and tell you the difference before continuing."),
            ("Are government fees included?", "No. Late fees, additional tax for ITR-U, stamp duty and PAN fees are paid by you directly to the government."),
            ("Why are GST, audit and NRI work quoted separately?", "They are done by an independent CA or GST practitioner whom you engage and pay directly; we take no share of their fee."),
            ("Can I get a refund?", "If we have not started work, yes, in full.")]
    main = f'''    <main data-product="tax">
{M.hero("Tax", "Tax filing pricing", "Simple, fixed prices for expert-assisted income tax filing. Free first call; you know the price before we start.", [("Tax", "/tax/"), ("Pricing", None)], "#plans", "See plans")}
      <section class="section" id="plans"><div class="wrap"><div class="section-head center"><p class="eyebrow">Expert-assisted ITR filing · FY 2026-27</p><h2>Choose your plan</h2><p><a href="/tax/expert-assisted-filing/#plan-quiz">Not sure? Find your plan in 5 questions →</a></p></div>
        <div class="pr-grid">{cards}</div><p class="info-note">{H.escape(TERMS)}</p></div></section>
      <section class="section section-alt"><div class="wrap"><h2>Other services</h2><div class="table-wrap"><table class="mk-table"><thead><tr><th>Service</th><th>Price</th><th>Notes</th></tr></thead><tbody>{add}</tbody></table></div></div></section>
{M.faq_block(faqs)}
      <section class="section"><div class="wrap narrow" id="tax-lead"><div class="fa-card">{T.tax_form("Expert-assisted ITR filing", "Book a free call")}</div><p class="info-note">{H.escape(T.NOTE)}</p></div></section>
{B.disclaimer()}
    </main>'''
    B.write("tax/pricing/index.html", B.page("Tax Filing Pricing FY 2026-27: Expert-Assisted ITR from ₹1,999 | Kakani Wealth",
            "Fixed prices for expert-assisted ITR filing: Standard ₹1,999, Multiple Form 16 ₹2,499, Freelancer ₹3,999, Capital gains ₹5,999, F&O trader ₹6,999. Free first call.", main))

def build_all(): page()
