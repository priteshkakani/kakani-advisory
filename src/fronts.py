"""Front pages for /insurance/, /loans/ and /fixed-deposits/ built from the shared marketplace template."""
import market as M
import data_ins2 as DI
import data_loans2 as DL
from home import build_home
from data_other import INS_HUB, INS_NOTE
from data_loans import LOAN_HUB, LOAN_NOTE
from data_fdrates import FD_RATES, AS_OF

C = "/calculators/"
WHY_COMMON = ("phone", "A real person to talk to", "Free call with Pritesh to look at your loans, deposits and insurance alongside your investments.")


def insurance():
    import ins_home as IH
    build_home("insurance/index.html", dict(
        crumb="Insurance", title="Insurance: Compare Term, Health, Car &amp; More | Kakani Wealth", desc=INS_HUB["lede"],
        h1='Let us help you find the <span>right insurance</span>',
        sub="Understand, compare and choose term, health, motor, travel and business insurance, with free help from a real person.",
        badges=[("60+", "insurance guides"), ("7", "free calculators"), ("₹0", "fee for guidance")],
        tiles=IH.TILES, visible=IH.VISIBLE, quick=[(i, l, ("#calcs" if u == "#ins-calcs" else u)) for i, l, u in IH.QUICK],
        directory=DI.DIRECTORY, dir_h2="Explore every insurance product",
        calcs=[(l, C + s + "/") for l, s in IH.CALCS], calc_h2="Insurance &amp; tax calculators", why=IH.WHY,
        guide_intro=INS_HUB["intro"], guide_rows=INS_HUB["guide"], guide_h2="What cover do you need?",
        form="insurance", form_text="Share a few details and Pritesh will help you understand your options and review the policies you already have, usually within one working day.",
        faqs=INS_HUB["faqs"], note=INS_NOTE))


LOAN_TILES = [
    ("Personal Loan", "/loans/personal-loan/", "cash", "c1", "Unsecured"),
    ("Instant Loan Apps Explained", "/loans/instant-personal-loan/", "bolt", "c3", "What to check"),
    ("Business Loan", "/loans/business-loan/", "briefcase", "c4", "For MSMEs"),
    ("Business Loan Types", "/loans/business-loan-offers/", "percent", "c2", "Filter &amp; compare"),
    ("Home Loan", "/loans/home-loan/", "home", "c5", "Repo-linked rates"),
    ("Home Loan Balance Transfer", "/loans/home-loan-balance-transfer/", "refresh", "c6", "Lower your EMI"),
    ("Loan Against Property", "/loans/loan-against-property/", "building", "c4", "Large amounts"),
    ("Gold Loan", "/loans/gold-loan/", "coin", "c3", "Same-day funds"),
    ("Car Loan", "/loans/car-loan/", "car", "c1", "New &amp; used"),
    ("Education Loan", "/loans/education-loan/", "cap", "c5", "India &amp; abroad"),
    ("Loan Against Mutual Funds", "/loans/loan-against-mutual-funds/", "chart", "c2", "Stay invested"),
    ("Two Wheeler Loan", "/loans/two-wheeler-loan/", "bike", "c6", "Low EMIs"),
    ("Pre-Approved Offers Explained", "/loans/pre-approved-personal-loan/", "shield", "c5", "How they work"),
    ("Low CIBIL Loans", "/loans/personal-loan-low-cibil-score/", "gauge", "c2", "Options that work"),
    ("Mudra Loan", "/loans/mudra-loan/", "shop", "c3", "Up to ₹20 lakh"),
    ("CGTMSE Loan", "/loans/cgtmse-loan/", "lock", "c4", "Collateral-free"),
    ("Debt Consolidation", "/loans/debt-consolidation-loan/", "layers", "c1", "One cheaper EMI"),
    ("Loan for Doctors", "/loans/loan-for-doctors/", "steth", "c6", "Higher limits"),
]


def loans():
    build_home("loans/index.html", dict(
        crumb="Loans", title="Loans: Personal, Business, Home &amp; More | Kakani Wealth", desc=LOAN_HUB["lede"],
        h1='Find the <span>right loan</span>, at the right cost',
        sub="Understand and compare personal, business, home, vehicle, gold and education loans, see EMIs for every amount, and know your rights as a borrower.",
        badges=[(f"{sum(len(x[2]) for x in DL.LOAN_DIRECTORY[:5]) + 6}+", "loan guides"), ("12", "EMI tables by amount"), ("0", "prepayment fee on floating loans*")],
        tiles=LOAN_TILES, visible=12,
        quick=[("percent", "Business Loan Types", "/loans/business-loan-offers/"), ("gauge", "Check Credit Score", "/credit-score/"),
               ("calc", "EMI Calculator", C + "emi-calculator/"), ("phone", "Book Free Expert Call", "/expert-call/")],
        directory=DL.LOAN_DIRECTORY, dir_h2="Explore every loan",
        calcs=[("EMI Calculator", C + "emi-calculator/"), ("Home Loan Insurance Calculator", C + "home-loan-insurance-calculator/"),
               ("Income Tax Calculator", C + "income-tax-calculator/"), ("FD Calculator", C + "fd-calculator/"), ("SIP Calculator", C + "sip-calculator/")],
        calc_h2="Loan calculators",
        why=[("shield", "Know your rights", "Plain explanations of RBI rules on prepayment, digital lending, KFS disclosures and fair recovery."),
             ("calc", "See the real cost", "EMI tables for every amount and calculators that show total interest, not just the EMI."), WHY_COMMON],
        guide_intro=LOAN_HUB["intro"] + ["*From 1 January 2026, RBI bars prepayment charges on floating-rate loans to individuals (and to individuals and MSEs for business use) sanctioned or renewed from that date."],
        guide_rows=LOAN_HUB["guide"], guide_h2="Which loan fits your need?",
        form="loan", form_h2="Need help choosing a loan?", form_text="Tell us what you need. We'll explain your options and the true cost. We don't lend yet, so you'll get guidance, not a sales pitch.",
        faqs=LOAN_HUB["faqs"], note=LOAN_NOTE))


FD_TILES = [
    ("Compare FD Rates", "/fixed-deposits/compare-fd-rates/", "percent", "c5", "Dated reference snapshot"),
    ("Senior Citizen FD", "/fixed-deposits/senior-citizen-fd/", "senior", "c3", "Extra 0.25–0.75%"),
    ("Small Finance Bank FD", "/fixed-deposits/small-finance-bank-fd/", "bank", "c1", "Higher rates"),
    ("Corporate FD", "/fixed-deposits/corporate-fd/", "building", "c4", "Rated issuers"),
    ("Tax Saver FD", "/fixed-deposits/tax-saver-fd/", "shield", "c2", "80C (old regime)"),
    ("NRI FD", "/fixed-deposits/nri-fd/", "globe", "c6", "NRE · NRO · FCNR"),
    ("Post Office FD", "/fixed-deposits/post-office-fd/", "home", "c5", "Sovereign-backed"),
    ("Recurring Deposit", "/fixed-deposits/recurring-deposit/", "refresh", "c3", "Save monthly"),
    ("Loan Against FD", "/fixed-deposits/loan-against-fd/", "lock", "c1", "Keep FD intact"),
    ("FD Laddering", "/fixed-deposits/fd-laddering/", "ladder", "c4", "Yearly liquidity"),
    ("FD Calculator", C + "fd-calculator/", "calc", "c2", "Maturity value"),
    ("Bonds", "/bonds/", "layers", "c6", "Beyond FDs"),
]


def fd_rates_block():
    """Deposit rates by category, each with its source and check date. script.js hides stale rates."""
    def card(r):
        return (f'<div class="fd-rate" data-checked="{r["checked"]}" data-valid="{r["validUntil"]}"><span class="fd-bank">{r["issuer"]}</span><span class="fd-type">{r["category"]} · {r["tenure"]}</span>'
                f'<span class="fd-g"><b data-rate>{r["general"]:.2f}%</b> regular</span><span class="fd-s" data-rate2>{r["senior"]:.2f}% senior</span>'
                f'<span class="fd-src">{"Official rate" if r["verified"] else "Secondary source, not verified"} · checked {r["checked"]}</span></div>')
    sfb = sorted([r for r in FD_RATES if r["category"] == "Small finance bank"], key=lambda r: -r["general"])[:4]
    big = sorted([r for r in FD_RATES if r["category"] in ("Public sector bank", "Private bank")], key=lambda r: -r["general"])[:4]
    po = [r for r in FD_RATES if r["category"] == "Post Office"]
    return f'''      <section class="section fd-rates-sec">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Deposit rate snapshot · {AS_OF}</p><h2>Reported deposit rates, with sources</h2></div>
          <h3 class="fd-sub">Small finance banks <small>(DICGC-insured up to ₹5 lakh per bank)</small></h3>
          <div class="fd-rates">{"".join(card(r) for r in sfb)}</div>
          <h3 class="fd-sub">Large public &amp; private banks <small>(DICGC-insured up to ₹5 lakh per bank)</small></h3>
          <div class="fd-rates">{"".join(card(r) for r in big)}</div>
          <h3 class="fd-sub">Post Office Time Deposits <small>(Government small savings, not DICGC)</small></h3>
          <div class="fd-rates">{"".join(card(r) for r in po)}</div>
          <p class="info-note" style="margin-top:1rem">Dated snapshot. Bank rates are reported card rates for deposits below ₹3 crore on specific tenures, compiled from public comparisons (Upstox, Paisabazaar, Policybazaar, Stable Money) and not verified with each bank. These are not live quotes. Post Office rates are the Government's rates for 1 October to 31 December 2026. Corporate FDs are not DICGC-insured. Rates change often: verify with the issuer before investing. Kakani Wealth does not distribute bank or Post Office deposits. <a href="/fixed-deposits/compare-fd-rates/">Full comparison with sources →</a></p>
        </div>
      </section>'''


def fds():
    H = M.FD_HUB
    build_home("fixed-deposits/index.html", dict(
        crumb="Fixed Deposits", title="Fixed Deposits: Compare FD Rates, Senior Citizen &amp; Corporate FDs | Kakani Wealth", desc=H["lede"],
        h1='Earn more on your savings with the <span>right FD</span>',
        sub="Compare bank, small finance bank, corporate and post office deposits, and understand senior citizen rates. Rate figures are a dated reference snapshot, not live quotes; verify the exact tenure and issuer rate card before booking.",
        badges=[("Dated snapshot", "early December 2026 comparison"), ("₹5 lakh", "DICGC cover per bank"), (str(sum(len(x[2]) for x in DL.FD_DIRECTORY[:2])), "FD guides")],
        tiles=FD_TILES, visible=12,
        quick=[("percent", "Compare FD Rates", "/fixed-deposits/compare-fd-rates/"), ("calc", "FD Calculator", C + "fd-calculator/"),
               ("layers", "Explore Bonds", "/bonds/"), ("phone", "Book Free Expert Call", "/expert-call/")],
        directory=DL.FD_DIRECTORY, dir_h2="Explore fixed deposits",
        calcs=[("FD Calculator", C + "fd-calculator/"), ("RD Calculator", C + "rd-calculator/"), ("SIP Calculator", C + "sip-calculator/"), ("Income Tax Calculator", C + "income-tax-calculator/")],
        calc_h2="Deposit calculators",
        why=[("percent", "Rate snapshot", "A dated reference comparison across public, private and small finance banks. Always verify the exact tenure and current issuer card."),
             ("shield", "Safety explained", "DICGC insurance, credit ratings and issuer risk explained simply, so higher rates don't hide surprises."), WHY_COMMON],
        guide_intro=H["intro"],
        guide_rows=H["guide"], guide_h2="Which deposit fits you?",
        form="invest", form_h2="Want help understanding fixed-income options?", form_text="Tell us your amount and goal. We can explain bank FD comparisons, bond and corporate FD features and risks. Any transaction route for bonds or corporate FDs will only be presented if an authorised partner arrangement is active and disclosed.",
        faqs=H["faqs"], note=None, extra=fd_rates_block()))


def build_all():
    insurance()
    loans()
    fds()


def quick_links():
    """Tabbed quick-link block for the bottom of the home page (insurance first)."""
    from home import icon
    tabs = [("ins", "Insurance", "/insurance/", DI.DIRECTORY), ("loan", "Loans", "/loans/", DL.LOAN_DIRECTORY), ("fd", "Fixed Deposits", "/fixed-deposits/", DL.FD_DIRECTORY)]
    btns = "".join(f'<button class="ql-tab{" is-on" if i == 0 else ""}" type="button" role="tab" id="ql-t-{k}" aria-controls="ql-p-{k}" aria-selected="{str(i == 0).lower()}">{l}</button>'
                   for i, (k, l, _, _) in enumerate(tabs))
    panels = ""
    for i, (k, l, hub, d) in enumerate(tabs):
        groups = "".join(f'<div class="ql-group"><h3>{icon(ic, "ql-ic")}{h}</h3><div class="ql-links">' + "".join(f'<a href="{u}">{t}</a>' for t, u in links) + "</div></div>"
                         for h, ic, links in d)
        panels += f'<div class="ql-panel" role="tabpanel" id="ql-p-{k}" aria-labelledby="ql-t-{k}"{"" if i == 0 else " hidden"}>{groups}<a class="ql-all" href="{hub}">Explore all {l.lower()} →</a></div>'
    return f'''      <section class="section quick-links" id="quick-links">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Quick Links</p><h2>Find what you need, fast</h2></div>
          <div class="ql-tabs" role="tablist" aria-label="Quick links">{btns}</div>
          {panels}
        </div>
      </section>
'''
