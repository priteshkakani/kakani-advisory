"""Simplified primary navigation (8 items) and the calculators hub. Every other page stays reachable from
its section hub's directory, so no URL is removed."""
import build as B
import market as M

NAV = [
    ("Investments", [
        ("Mutual funds", [("/mutual-funds/", "All mutual funds"), ("/services/mutual-funds/", "Start a mutual fund enquiry"), ("/mutual-funds/equity-mutual-funds/", "Equity funds"),
                          ("/mutual-funds/debt-mutual-funds/", "Debt funds"), ("/mutual-funds/hybrid-mutual-funds/", "Hybrid funds"), ("/services/elss-tax-saving/", "ELSS tax-saving"), ("/mutual-funds/index-funds-etfs/", "Index funds and ETFs")]),
        ("Wealth and HNI", [("/services/pms/", "Portfolio Management Services"), ("/services/sif/", "SIF · Coming soon"), ("/services/aif/", "AIF · Coming soon"),
                            ("/#nri", "NRI investing"), ("/nps/", "NPS · Education"), ("/investments/", "All investments")]),
    ]),
    ("Fixed Income", [
        ("Bonds", [("/bonds/", "All bonds"), ("/bonds/corporate-bonds/", "Corporate bonds and NCDs"), ("/bonds/government-bonds/", "Government bonds"), ("/bonds/tax-free-bonds/", "Tax-free bonds"),
                   ("/bonds/capital-gain-bonds/", "54EC capital gain bonds"), ("/bonds/how-to-invest-in-bonds/", "How to invest in bonds")]),
        ("Deposits", [("/fixed-deposits/", "All fixed deposits"), ("/fixed-deposits/compare-fd-rates/", "Compare deposit rates"), ("/fixed-deposits/corporate-fd/", "Corporate FDs"),
                      ("/fixed-deposits/small-finance-bank-fd/", "Small finance bank FDs"), ("/fixed-deposits/senior-citizen-fd/", "Senior citizen FDs"), ("/fixed-deposits/post-office-fd/", "Post Office deposits")]),
        ("Small savings", [("/investments/ppf/", "PPF"), ("/investments/sukanya-samriddhi-yojana/", "Sukanya Samriddhi Yojana"), ("/investments/senior-citizen-savings-scheme/", "Senior Citizen Savings Scheme"),
                           ("/nps/", "NPS")]),
    ]),
    ("Loans", [
        ("For business", [("/loans/business-loan/", "Business loan"), ("/loans/cgtmse-loan/", "Collateral-free MSME loan"), ("/loans/machinery-loan/", "Machinery loan"),
                          ("/loans/commercial-vehicle-loan/", "Commercial vehicle loan"), ("/loans/loan-against-property/", "Loan against property")]),
        ("For you", [("/loans/home-loan/", "Home loan"), ("/loans/personal-loan/", "Personal loan"), ("/loans/car-loan/", "Car loan"), ("/loans/education-loan/", "Education loan"),
                     ("/loans/gold-loan/", "Gold loan"), ("/loans/", "All loans")]),
    ]),
    ("Insurance", [
        ("Life and health", [("/insurance/term-insurance/", "Term insurance"), ("/insurance/health-insurance/", "Health insurance"), ("/insurance/family-floater-health-insurance/", "Family floater"),
                             ("/insurance/senior-citizen-health-insurance/", "Senior citizen health")]),
        ("Motor, travel and more", [("/insurance/car-insurance/", "Car insurance"), ("/insurance/two-wheeler-insurance/", "Two-wheeler insurance"), ("/insurance/travel-insurance/", "Travel insurance"),
                                    ("/insurance/home-insurance/", "Home insurance"), ("/insurance/", "All insurance")]),
    ]),
    ("Credit Cards", [
        ("By category", [("/credit-cards/lifetime-free-credit-cards/", "Lifetime free"), ("/credit-cards/cashback-credit-cards/", "Cashback"), ("/credit-cards/rewards-credit-cards/", "Rewards"),
                         ("/credit-cards/travel-credit-cards/", "Travel and lounge"), ("/credit-cards/fuel-credit-cards/", "Fuel"), ("/credit-cards/shopping-credit-cards/", "Shopping"),
                         ("/credit-cards/rupay-upi-credit-cards/", "RuPay on UPI"), ("/credit-cards/premium-credit-cards/", "Premium")]),
        ("By issuer", [("/credit-cards/issuer/hdfc-bank/", "HDFC Bank"), ("/credit-cards/issuer/sbi-card/", "SBI Card"), ("/credit-cards/issuer/axis-bank/", "Axis Bank"),
                       ("/credit-cards/issuer/icici-bank/", "ICICI Bank"), ("/credit-cards/issuer/idfc-first-bank/", "IDFC FIRST Bank"), ("/credit-cards/issuer/american-express/", "American Express")]),
        ("Tools", [("/credit-cards/#card-finder", "Card finder"), ("/credit-cards/compare/", "Compare cards"), ("/credit-cards/", "All credit cards"),
                   ("/credit-cards/secured-credit-cards/", "Cards against an FD"), ("/credit-score/", "Credit score")]),
    ]),
    ("Learn", [
        ("Calculators", [("/calculators/sip-calculator/", "SIP calculator"), ("/calculators/lumpsum-calculator/", "Lump sum calculator"), ("/calculators/goal-planner/", "Goal planner"),
                         ("/calculators/emi-calculator/", "EMI calculator"), ("/calculators/income-tax-calculator/", "Income tax calculator"), ("/calculators/", "All calculators")]),
        ("Learn", [("/learn/", "All guides"), ("/#risk-profiler", "Risk profiler"), ("/kakani-bot/", "Kakani Bot"), ("/credit-score/", "Credit score (information)")]),
    ]),
    ("About", [
        ("Kakani Wealth", [("/about/", "About Pritesh Kakani"), ("/investment-process/", "How we work"), ("/product-availability/", "What we offer"),
                           ("/commission-disclosure/", "How we are paid"), ("/legal/", "Legal and disclosures"), ("/partner/", "Partner with us")]),
    ]),
    ("Contact", [
        ("Get in touch", [("/expert-call/", "Book a consultation"), ("/#contact", "Send an enquiry"), ("/service-requests/", "Service requests and claims"), ("/review/", "Review us on Google"),
                          ("https://wa.me/918618302179", "WhatsApp +91 86183 02179"), ("/ahilyanagar/", "Serving Ahilyanagar"), ("/raipur/", "Serving Raipur"), ("/dhamtari/", "Serving Dhamtari")]),
    ]),
]


def header_nav():
    out = []
    for label, cols in NAV:
        body = "".join(f'<div class="mega-col"><p class="mega-h">{h}</p>' + "".join(f'<a href="{u}">{t}</a>' for u, t in items) + "</div>" for h, items in cols)
        cls = "nav-dd mega-dd" if len(cols) > 1 else "nav-dd"
        out.append(f'<div class="{cls}"><button class="nav-link dd-toggle" type="button" aria-expanded="false">{label} <span class="caret">▾</span></button>'
                   f'<div class="dd-menu{" mega cols-" + str(len(cols)) if len(cols) > 1 else ""}">{body}</div></div>')
    return "\n          ".join(out)


def calculators_hub():
    cards = "".join(f'<a class="mini-card calc-card" href="/calculators/{B.CALC_SLUG[c]}/"><h3>{n}</h3><p>{B.CALC_INFO.get(c, "")}</p></a>' for c, n in B.CALCS if c in B.CALC_SLUG)
    main = f'''    <main>
{M.hero("Calculators", "Financial calculators", "SIP, lump sum, goal, FD, EMI, loan eligibility, insurance and income tax calculators. Results are estimates based on your inputs and assumed rates, not promises of returns.", [("Calculators", None)], "#all", "See all calculators")}
      <section class="section" id="all"><div class="wrap"><div class="mini-grid">{cards}</div>
        <p class="info-note" style="margin-top:1.5rem">Calculator outputs are illustrations. Assumed returns are not guaranteed, and tax results depend on your full situation.</p></div></section>
{B.disclaimer()}
    </main>'''
    B.write("calculators/index.html", B.page(f"Financial Calculators: SIP, FD, EMI, Tax and Goals | {B.SITE}", "Free SIP, lump sum, goal, FD, EMI, loan eligibility, insurance and income tax calculators with clear assumptions.", main))
