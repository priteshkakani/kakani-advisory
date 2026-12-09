"""Marketplace pages (investments hub, loans, credit cards, insurance, credit score, portfolio planning).

Built by src/build.py. Content lives in data_invest.py, data_loans.py and data_other.py.
"""
import html
import re
import build as B
from data_invest import INVEST, INVEST_HUB
from data_loans import LOANS, LOAN_HUB, LOAN_NOTE
from data_other import CARDS, CARD_HUB, CARD_NOTE, INS, INS_HUB, INS_NOTE, SCORE
import data_guides as DG
import data_ins2 as DI

GUIDES = DG.MF + DG.FD + DG.BONDS + DG.LOANG + DG.CARDG + DG.INSG + DI.INS2 + DG.SCOREG

E = html.escape
BY = {p["slug"]: p for p in INVEST + LOANS + CARDS + INS + [SCORE]}

# Investment products that already have a /services/ page reuse it; new ones live under /services/ too.
NEW_INVEST = ["sip-investment", "elss-tax-saving"]
SERVICE_MAP = {"mutual-funds": "mutual-funds", "sif": "sif", "pms": "pms", "aif": "aif"}

URL = {}
for p in INVEST:
    URL[p["slug"]] = f"/services/{SERVICE_MAP.get(p['slug'], p['slug'])}/"
URL["bonds"] = URL["bonds-in-india"] = "/bonds/bonds-in-india/"
URL["corporate-fd"] = "/fixed-deposits/corporate-fd/"
for g in GUIDES:
    URL[g["slug"]] = f"/{g['folder']}/{g['slug']}/"
URL["calc-rd"] = "/calculators/rd-calculator/"
URL["business-loan-offers"] = "/loans/business-loan-offers/"
URL["compare-fd-rates"] = "/fixed-deposits/compare-fd-rates/"
for sec, items in (("loans", LOANS), ("credit-cards", CARDS), ("insurance", INS)):
    for p in items:
        URL[p["slug"]] = f"/{sec}/{p['slug']}/"
URL.update({"credit-score": "/credit-score/", "insurance-hub": "/insurance/", "calc-sip": "/calculators/sip-calculator/",
            "calc-emi": "/calculators/emi-calculator/", "calc-fd": "/calculators/fd-calculator/"})
LABEL = {p["slug"]: p["name"] for p in list(BY.values()) + GUIDES}
LABEL.update({"bonds": "Bonds in India", "bonds-in-india": "Bonds in India", "corporate-fd": "Corporate FDs", "insurance-hub": "All insurance",
              "calc-sip": "SIP Calculator", "calc-emi": "EMI Calculator", "calc-fd": "FD Calculator", "calc-rd": "RD Calculator",
              "business-loan-offers": "Business Loan Offers", "compare-fd-rates": "Compare FD Rates"})
URL.update({"swp-calculator": "/calculators/swp-calculator/", "portfolio-planning": "/portfolio-planning/"})
LABEL.update({"swp-calculator": "SWP calculator", "portfolio-planning": "Portfolio & financial planning"})
GBY = {g["slug"]: g for g in GUIDES}

SECTIONS = {
    "loans": dict(label="Loans", hub=LOAN_HUB, items=LOANS, guides=DG.LOANG, note=LOAN_NOTE, form="loan"),
    "credit-cards": dict(label="Credit Cards", hub=CARD_HUB, items=CARDS, guides=DG.CARDG, note=CARD_NOTE, form="card"),
    "insurance": dict(label="Insurance", hub=INS_HUB, items=INS, guides=DG.INSG + DI.INS2, note=INS_NOTE, form="insurance"),
}

# ---------------------------------------------------------------- nav data used by build.header()
def _l(*slugs):
    return [(URL[k], E(LABEL[k])) for k in slugs]


MEGA = {
    "Investments": [
        ("Mutual Funds", [("/mutual-funds/", "All Mutual Funds"), ("/services/mutual-funds/", "Invest in Mutual Funds"), ("/kakani-bot/", "Invest By Chat: Kakani Bot")] +
         _l("sip-investment", "daily-sip", "equity-mutual-funds", "debt-mutual-funds", "hybrid-mutual-funds", "large-cap-funds", "mid-cap-funds",
            "small-cap-funds", "index-funds-etfs", "elss-tax-saving", "how-to-choose-sip-funds")),
        ("Fixed Deposits", [("/fixed-deposits/", "All Fixed Deposits")] +
         [("/fixed-deposits/compare-fd-rates/", "Compare FD Rates")] + _l("fd-interest-rates", "dicgc-fd-insurance", "senior-citizen-fd", "corporate-fd", "tax-saver-fd", "post-office-fd", "recurring-deposit", "loan-against-fd",
            "fd-vs-mutual-funds", "fd-vs-rd", "calc-fd")),
        ("Bonds", [("/bonds/", "All Bonds")] +
         _l("bonds-in-india", "corporate-bonds", "government-bonds", "tax-free-bonds", "floating-rate-bonds", "capital-gain-bonds",
            "zero-coupon-bonds", "sovereign-gold-bonds", "how-to-invest-in-bonds")),
        ("Wealth &amp; HNI", [("/services/sif/", "Specialised Investment Funds (SIF)"), ("/services/pms/", "Portfolio Management Services"),
                              ("/services/aif/", "Alternative Investment Funds"), ("/portfolio-planning/", "Portfolio &amp; Financial Planning"),
                              ("/#nri", "NRI Desk"), ("/investments/", "All Investments")]),
    ],
    "Loans": [
        ("Personal Loans", [("/loans/", "All Loans")] + _l("personal-loan", "instant-personal-loan", "loan-balance-transfer", "education-loan")),
        ("Secured Loans", _l("home-loan", "loan-against-property", "loan-against-mutual-funds", "loan-against-shares", "loan-against-fd", "gold-loan")),
        ("Vehicle &amp; Business", _l("business-loan-offers", "business-loan", "mudra-loan", "car-loan", "used-car-loan", "two-wheeler-loan", "calc-emi")),
    ],
    "Credit Cards": [
        ("By Benefit", [("/credit-cards/", "All Credit Cards")] + _l("cashback-credit-cards", "rewards-credit-cards", "shopping-credit-cards",
                                                                    "travel-credit-cards", "fuel-credit-cards", "premium-credit-cards")),
        ("By Type", _l("lifetime-free-credit-cards", "secured-credit-cards", "business-credit-cards", "rupay-upi-credit-cards", "credit-score")),
    ],
    "Insurance": [
        ("Term Insurance", [("/insurance/", "All Insurance")] + _l("term-insurance", "1-crore-term-insurance", "return-of-premium-term-insurance",
            "zero-cost-term-insurance", "term-insurance-for-women", "nri-term-insurance", "term-insurance-self-employed", "term-insurance-for-diabetics",
            "term-insurance-riders", "home-loan-protection-insurance", "term-insurance-claim") + [("/calculators/term-insurance-calculator/", "Term Insurance Calculator")]),
        ("Health Insurance", _l("health-insurance", "family-floater-health-insurance", "health-insurance-for-parents", "senior-citizen-health-insurance",
            "1-crore-health-insurance", "super-top-up-health-insurance", "pre-existing-disease-health-insurance", "critical-illness-insurance", "cancer-insurance",
            "maternity-health-insurance", "opd-health-insurance", "nri-health-insurance", "health-insurance-portability", "mediclaim-policy", "cashless-network-hospitals")),
        ("Investment Plans", _l("ulip-plans", "guaranteed-return-plans", "child-savings-plans", "pension-plans", "annuity-plans", "tax-saving-insurance-plans",
            "endowment-plans", "money-back-plans", "whole-life-insurance", "lic-policies", "nri-investment-plans")),
        ("Car &amp; Bike", _l("car-insurance", "comprehensive-car-insurance", "third-party-car-insurance", "car-insurance-add-ons", "zero-depreciation-car-insurance",
            "two-wheeler-insurance", "third-party-bike-insurance", "electric-vehicle-insurance", "commercial-vehicle-insurance", "no-claim-bonus", "check-vehicle-insurance-status")),
        ("Business &amp; Others", _l("travel-insurance", "home-insurance", "personal-accident-insurance", "group-health-insurance", "shop-insurance", "fire-insurance",
            "marine-insurance", "cyber-insurance", "professional-indemnity-insurance", "directors-officers-liability-insurance", "workmens-compensation-insurance",
            "surety-bond-insurance", "pet-insurance", "solar-panel-insurance")),
        ("Renew &amp; Claims", _l("renew-insurance-policy", "insurance-claim-guide", "insurance-ombudsman-grievance", "check-vehicle-insurance-status", "cashless-network-hospitals")),
    ],
    "Credit Score": [
        ("Credit Score", [("/credit-score/", "Credit Score Guide")] + _l("cibil-score", "experian-credit-score", "equifax-credit-score",
                                                                       "crif-high-mark-score", "free-credit-report", "improve-credit-score")),
    ],
}
INVEST_NAV = [u for g in MEGA["Investments"] for u in g[1]]


def section_nav(sec):
    s = SECTIONS[sec]
    return [(f"/{sec}/", f"All {s['label']}")] + [(URL[p["slug"]], E(p["name"])) for p in s["items"] + s["guides"]]


PLAN_NAV = [("/portfolio-planning/", "Portfolio &amp; Financial Planning"), ("/kakani-bot/", "Kakani Bot: Invest By Chat"), ("/expert-call/", "Book A Free Expert Call"),
            ("/service-requests/", "Service Requests &amp; Claims"), ("/learn/", "Learn: All Guides"), ("/investment-process/", "Our Investment Process"),
            ("/#risk-profiler", "Risk Profiler"), ("/calculators/goal-planner/", "Goal Planner"),
            ("/calculators/retirement-calculator/", "Retirement Planning"), ("/calculators/children-education-planner/", "Children's Education"),
            ("/calculators/term-insurance-calculator/", "Term Cover Calculator"), ("/#nri", "NRI Desk"),
            ("/partner/", "Partner With Us"), ("/about/", "About Pritesh Kakani"), ("/#contact", "Contact Us")]


# ---------------------------------------------------------------- forms
INCOME = ["Below ₹25,000", "₹25,000 – ₹50,000", "₹50,000 – ₹1 lakh", "₹1 – 2 lakh", "Above ₹2 lakh"]
EMP = ["Salaried", "Self-employed professional", "Self-employed business", "Retired", "Student / homemaker"]


def _sel(name, label, opts, chosen=None):
    o = "".join(f'<option{" selected" if x == chosen else ""}>{E(x)}</option>' for x in opts)
    return f'<label>{label}<select name="{name}">{o}</select></label>'


def lead_form(kind, chosen=None, title="Send an enquiry"):
    base = ('<label>Full name<input name="name" required autocomplete="name" /></label>'
            '<div class="form-row"><label>Mobile<input name="phone" type="tel" required autocomplete="tel" pattern="[+0-9 ()-]{10,}" /></label>'
            '<label><span>Email <span class="opt">(optional)</span></span><input name="email" type="email" autocomplete="email" /></label></div>'
            '<label>City<input name="city" required placeholder="e.g. Pune" /></label>')
    if kind == "invest":
        spec = (_sel("product", "Interested in", [p["name"] for p in INVEST], chosen) +
                '<div class="form-row">' + _sel("amount", "Amount", ["Under ₹1 lakh", "₹1 – 10 lakh", "₹10 – 50 lakh", "₹50 lakh – ₹1 crore", "Above ₹1 crore"]) +
                _sel("mode", "How", ["Monthly SIP", "Lump sum", "Both"]) + "</div>")
    elif kind == "loan":
        spec = (_sel("product", "Loan type", [p["name"] for p in LOANS], chosen) +
                '<div class="form-row"><label>Loan amount (₹)<input name="loan_amount" type="number" min="10000" step="10000" /></label>' +
                _sel("tenure", "Tenure", ["Up to 1 year", "1 – 3 years", "3 – 5 years", "5 – 10 years", "10+ years"]) + "</div>" +
                '<div class="form-row">' + _sel("employment", "Employment", EMP) + _sel("income", "Monthly income", INCOME) + "</div>" +
                '<input type="hidden" name="offer" />')
    elif kind == "card":
        spec = (_sel("product", "Card type", [p["name"] for p in CARDS], chosen) +
                '<div class="form-row">' + _sel("employment", "Employment", EMP) + _sel("income", "Monthly income", INCOME) + "</div>" +
                _sel("existing_card", "Credit card today?", ["No, this would be my first", "Yes, one card", "Yes, two or more"]))
    elif kind == "insurance":
        spec = (_sel("product", "Insurance type", [p["name"] for p in INS], chosen) +
                '<div class="form-row"><label>Your age<input name="age" type="number" min="18" max="99" /></label>' +
                _sel("cover", "Cover wanted", ["₹5 lakh", "₹10 lakh", "₹25 lakh", "₹50 lakh", "₹1 crore", "₹2 crore+", "Not sure"]) + "</div>")
    elif kind == "score":
        spec = _sel("purpose", "What do you need?", ["Understand my score", "Fix an error in my report", "Improve my score before a loan", "Other"])
    else:
        spec = _sel("product", "I'm interested in", ["Portfolio review", "Goal-based plan", "Retirement planning", "Children's education", "NRI investing", "Mutual Funds / SIP", "PMS / AIF / SIF"], chosen)
    return f'''<form class="contact-form lead-form" data-kind="{kind}">
            <h3>{title}</h3>
            {base}{spec}
            <label class="consent"><input type="checkbox" name="consent" required /> <span>I agree to be contacted by Kakani Financial Services by call, WhatsApp, SMS or email about this enquiry.</span></label>
            <button class="btn btn-accent" type="submit">Send On WhatsApp</button>
            <p class="small-note">Opens WhatsApp with your details filled in. We never ask for OTPs, passwords or card numbers.</p>
          </form>'''


# ---------------------------------------------------------------- blocks
def hero(eyebrow, h1, lede, crumbs, cta="#apply", cta_text="Enquire Now"):
    trail = " / ".join(f'<a href="{u}">{t}</a>' if u else t for t, u in crumbs)
    return f'''      <section class="page-hero">
        <div class="wrap">
          <p class="crumbs"><a href="/">Home</a> / {trail}</p>
          <p class="eyebrow eyebrow-light">{eyebrow}</p>
          <h1>{h1}</h1>
          <p class="hero-lede">{lede}</p>
          <div class="hero-actions">
            <a class="btn btn-accent" href="{cta}">{cta_text}</a>
            <a class="btn btn-ghost" href="{B.WA}" target="_blank" rel="noopener noreferrer">Chat On WhatsApp</a>
          </div>
        </div>
      </section>
'''


def faq_block(faqs, title="Frequently asked questions"):
    q = "".join(f"<details><summary>{E(a)}</summary><p>{E(b)}</p></details>" for a, b in faqs)
    return f'''      <section class="section faq">
        <div class="wrap narrow">
          <div class="section-head center"><p class="eyebrow">FAQs</p><h2>{title}</h2></div>
          {q}
        </div>
      </section>
'''


def detail_sections(p, form_kind, chosen, with_about=True):
    """Eligibility, documents, charges, how-to-apply + form, FAQs. Shared by marketplace and service pages."""
    elig = "".join(f"<li>{E(x)}</li>" for x in p["elig"])
    docs = "".join(f"<li>{E(x)}</li>" for x in p["docs"])
    ch = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in p["charges"])
    steps = "".join(f"<li><span>{i+1:02d}</span>{E(s)}</li>" for i, s in enumerate(p["steps"]))
    return f'''      <section class="section alt">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Before You Apply</p><h2>Eligibility &amp; documents</h2></div>
          <div class="two-cards">
            <article class="mini-card"><h3>Who can apply</h3><ul class="check-list">{elig}</ul></article>
            <article class="mini-card"><h3>Documents needed</h3><ul class="check-list">{docs}</ul></article>
          </div>
        </div>
      </section>

      <section class="section">
        <div class="wrap narrow">
          <div class="section-head center"><p class="eyebrow">Costs</p><h2>Fees, charges &amp; taxes</h2></div>
          <div class="table-wrap"><table class="mk-table"><thead><tr><th>Item</th><th>Typical amount</th></tr></thead><tbody>{ch}</tbody></table></div>
          <p class="small-note">Indicative figures as of December 2026. Always check the latest scheme document, key fact statement or policy wording.</p>
        </div>
      </section>

      <section class="section process" id="apply">
        <div class="wrap split split-top">
          <div>
            <p class="eyebrow eyebrow-light">Step By Step</p>
            <h2>How to apply</h2>
            <ol class="how-list">{steps}</ol>
          </div>
          {lead_form(form_kind, chosen)}
        </div>
      </section>

{faq_block(p["faqs"])}'''


def related(keys, heading="Related pages"):
    seen, links = set(), []
    for k in keys:
        u = URL.get(k)
        if u and u not in seen:
            seen.add(u); links.append(f'<a class="other-link" href="{u}">{E(LABEL[k])} →</a>')
    return f'''      <section class="section alt">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Explore</p><h2>{heading}</h2></div>
          <div class="other-grid">{"".join(links)}</div>
        </div>
      </section>
'''


def note_box(note):
    return f'<p class="info-note">{E(note)}</p>' if note else ""


# ---------------------------------------------------------------- product page
def product_page(p, sec_label, sec_url, note, out):
    facts = "".join(f"<dt>{E(a)}</dt><dd>{E(b)}</dd>" for a, b in p["facts"])
    about = "".join(f'<p class="lede">{E(x)}</p>' for x in p["about"])
    feats = "".join(f'<article class="mini-card"><h3>{E(a)}</h3><p>{E(b)}</p></article>' for a, b in p["features"])
    types = ""
    if p.get("types"):
        t = "".join(f'<article class="mini-card"><h3>{E(a)}</h3><p>{E(b)}</p></article>' for a, b in p["types"])
        types = f'''      <section class="section">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Options</p><h2>Types &amp; options</h2></div>
          <div class="mini-grid">{t}</div>
        </div>
      </section>
'''
    crumbs = ([(sec_label, sec_url)] if sec_label else []) + [(E(p["name"]), None)]
    main = f'''    <main>
{hero(sec_label or "Credit Score", E(p["h1"]), E(p["lede"]), crumbs)}
      <section class="section">
        <div class="wrap split split-top">
          <div>
            <p class="eyebrow">Overview</p>
            <h2>About {E(p["name"])}</h2>
            {about}
            {note_box(note)}
          </div>
          <aside class="facts-card">
            <h3>At a glance</h3>
            <dl>{facts}</dl>
            <a class="btn btn-accent" href="#apply">Enquire Now</a>
          </aside>
        </div>
      </section>

      <section class="section alt">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Why It Helps</p><h2>Key features &amp; benefits</h2></div>
          <div class="mini-grid">{feats}</div>
        </div>
      </section>
{types}
{detail_sections(p, p["form"], p["name"] if p["form"] != "score" else None)}
{related(p["related"])}
{B.disclaimer(E(note) if note else "")}
    </main>'''
    B.write(out, B.page(f"{E(p['name'])} | {B.SITE}", E(p["lede"]), main))


# ---------------------------------------------------------------- hub page
def _card(p, note, url_of):
    return f'''<a class="mini-card link-card" href="{url_of(p)}">{'<span class="pill">Info only</span>' if (note or p.get("note")) else ''}<h3>{E(p["name"])}</h3><p>{E(p["lede"])}</p><p class="kv"><b>{E(p["facts"][0][0])}:</b> {E(p["facts"][0][1])}</p><span class="text-link">Explore →</span></a>'''


def hub_page(sec, label, H, items, note, kind, url_of):
    cards = "".join(f'''<a class="mini-card link-card" href="{url_of(p)}">{'<span class="pill">Info only</span>' if (note or p.get("note")) else ''}<h3>{E(p["name"])}</h3><p>{E(p["lede"])}</p><p class="kv"><b>{E(p["facts"][0][0])}:</b> {E(p["facts"][0][1])}</p><span class="text-link">Explore →</span></a>''' for p in items)
    grid = f'<div class="mini-grid card-grid">{cards}</div>'
    if sec == "insurance":
        by_url = {url_of(p): p for p in items}
        parts, used = [], set()
        for head, links in MEGA["Insurance"]:
            ps = [by_url[u] for u, _ in links if u in by_url and u not in used]
            used.update(url_of(p) for p in ps)
            if ps:
                parts.append(f'<h2 class="hub-group-h" id="{re.sub(r"[^a-z]+", "-", head.lower().replace("&amp;", "and")).strip("-")}">{head}</h2><div class="mini-grid card-grid">' + "".join(_card(p, note, url_of) for p in ps) + "</div>")
        rest = [p for p in items if url_of(p) not in used]
        if rest:
            parts.append('<h2 class="hub-group-h">More</h2><div class="mini-grid card-grid">' + "".join(_card(p, note, url_of) for p in rest) + "</div>")
        jump = "".join(f'<a class="chip-link" href="#{re.sub(r"[^a-z]+", "-", h.lower().replace("&amp;", "and")).strip("-")}">{h}</a>' for h, _ in MEGA["Insurance"])
        grid = f'<nav class="hub-jump" aria-label="Jump to section">{jump}</nav>' + "".join(parts)
    intro = "".join(f'<p class="lede">{E(x)}</p>' for x in H["intro"])
    guide = "".join(f"<tr><td>{E(a)}</td><td><b>{E(b)}</b></td><td>{E(c)}</td></tr>" for a, b, c in H["guide"])
    main = f'''    <main>
{hero(label, E(H["h1"]), E(H["lede"]), [(label, None)], "#apply", "Talk To Us")}
      <section class="section">
        <div class="wrap">
          {note_box(note)}
          {grid}
        </div>
      </section>

      <section class="section alt">
        <div class="wrap narrow">
          <div class="section-head center"><p class="eyebrow">Buying Guide</p><h2>How to choose</h2></div>
          {intro}
          <div class="table-wrap" style="margin-top:1.6rem"><table class="mk-table"><thead><tr><th>Your situation</th><th>Consider</th><th>Why</th></tr></thead><tbody>{guide}</tbody></table></div>
        </div>
      </section>

      <section class="section process" id="apply">
        <div class="wrap split split-top">
          <div>
            <p class="eyebrow eyebrow-light">Get Started</p>
            <h2>Tell us what you need</h2>
            <p class="lede" style="color:#cfdbe6">Share a few details and Pritesh will get back to you on WhatsApp or by phone, usually within one working day.</p>
          </div>
          {lead_form(kind)}
        </div>
      </section>
{faq_block(H["faqs"])}
{B.disclaimer(E(note) if note else "")}
    </main>'''
    B.write(f"{sec}/index.html", B.page(f"{label} | {B.SITE}", E(H["lede"]), main))


# ---------------------------------------------------------------- service-page extras (used by build.service_page)
def merged_bonds_fd():
    b, f = BY["bonds"], BY["corporate-fd"]
    return dict(elig=b["elig"], docs=list(dict.fromkeys(b["docs"] + f["docs"])),
                charges=[("Bonds: " + a, c) for a, c in b["charges"]] + [("Corporate FDs: " + a, c) for a, c in f["charges"]],
                steps=b["steps"], faqs=b["faqs"] + f["faqs"])


def service_extras(slug):
    p = merged_bonds_fd() if slug == "bonds-fds" else BY.get(slug)
    if not p:
        return ""
    chosen = "Bonds" if slug == "bonds-fds" else p.get("name")
    return detail_sections(p, "invest", chosen)


# ---------------------------------------------------------------- portfolio planning page
def planning_page():
    offers = [
        ("Goal-based financial plan", "Every goal (home, children's education, retirement, a business) is costed for inflation and mapped to a time horizon, a monthly SIP and a suitable asset mix.", "/calculators/goal-planner/"),
        ("Portfolio review", "Share your CAS statement and get a review of overlap, category mix, costs, risk and underperformers, with clear next steps.", "/#contact"),
        ("Retirement planning", "Estimate the corpus you need, build it with SIPs and step-ups, then plan an income using SWPs and debt funds.", "/calculators/retirement-calculator/"),
        ("Children's education", "Project future fees at education inflation and start a dedicated portfolio years in advance.", "/calculators/children-education-planner/"),
        ("Risk profiling", "A structured questionnaire to match your portfolio to your real comfort with ups and downs.", "/#risk-profiler"),
        ("NRI investing", "Investing in Indian mutual funds through NRE/NRO accounts, with FEMA and tax points explained.", "/#nri"),
        ("HNI solutions", "SIF from ₹10 lakh, PMS from ₹50 lakh and AIF from ₹1 crore, compared on strategy, fees and risk.", "/services/pms/"),
        ("Ongoing monitoring", "Quarterly reviews and rebalancing so the portfolio stays aligned with your goals.", "/investment-process/"),
    ]
    cards = "".join(f'<a class="mini-card link-card" href="{u}"><h3>{t}</h3><p>{d}</p><span class="text-link">Learn more →</span></a>' for t, d, u in offers)
    stages = [("01", "Discover", "Your goals, income, existing investments, horizon and risk comfort."),
              ("02", "Design", "A written plan per goal: asset allocation, schemes, SIP amounts and costs."),
              ("03", "Implement", "Paperless KYC, SIP mandates and lump sums, executed only with your approval."),
              ("04", "Review", "Quarterly reviews, rebalancing and updates when your life changes.")]
    st = "".join(f'<li class="stage"><span class="stage-no">{n}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for n, t, d in stages)
    faqs = [("Is there a fee for the financial plan?", "No. As a mutual fund and PMS distributor, we are paid commission by product manufacturers, which is disclosed upfront. We do not charge a separate advisory fee and are not a SEBI-registered investment adviser."),
            ("What do I need for a portfolio review?", "Your Consolidated Account Statement (CAS) from CAMS/KFintech or NSDL/CDSL, plus a list of goals and any other investments such as FDs, PPF, EPF and insurance."),
            ("Can you manage investments I already hold elsewhere?", "We can review them and, if you choose, transfer servicing to us for mutual funds. You decide every change."),
            ("Do you work with clients outside Ahilyanagar?", "Yes. Most meetings happen on video, with clients across India and NRIs abroad.")]
    main = f'''    <main>
{hero("Portfolio &amp; Financial Planning", "Portfolio &amp; financial planning,<br />built around your goals", "Goal-based plans, portfolio reviews and ongoing monitoring for families, professionals, business owners and NRIs, from an AMFI-Registered Mutual Fund Distributor (ARN-373766).", [("Portfolio &amp; Financial Planning", None)], "#apply", "Book A Portfolio Consultation")}
      <section class="section">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">What We Do</p><h2>Planning services</h2>
          <p class="lede">The marketplace helps you compare products. Planning decides which products you need, how much, and for which goal.</p></div>
          <div class="mini-grid card-grid">{cards}</div>
        </div>
      </section>
      <section class="section alt">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">How It Works</p><h2>Four steps from goals to a monitored portfolio</h2></div>
          <ol class="stages stages-4">{st}</ol>
          <p style="text-align:center;margin-top:2rem"><a class="btn btn-primary" href="/investment-process/">See our full investment process</a></p>
        </div>
      </section>
      <section class="section process" id="apply">
        <div class="wrap split split-top">
          <div>
            <p class="eyebrow eyebrow-light">Get Started</p>
            <h2>Book a portfolio consultation</h2>
            <p class="lede" style="color:#cfdbe6">A no-obligation call, in person in Ahilyanagar or on video from anywhere in India or abroad.</p>
          </div>
          {lead_form("plan", "Portfolio review", "Book a consultation")}
        </div>
      </section>
{faq_block(faqs)}
{B.disclaimer()}
    </main>'''
    B.write("portfolio-planning/index.html", B.page(f"Portfolio &amp; Financial Planning | {B.SITE}", "Goal-based financial planning, portfolio reviews, retirement and education planning from Kakani Wealth, AMFI-Registered MFD (ARN-373766).", main))


# ---------------------------------------------------------------- guide page
def guide_page(g):
    facts = "".join(f"<dt>{E(a)}</dt><dd>{E(b)}</dd>" for a, b in g["facts"])
    about = "".join(f'<p class="lede">{E(x)}</p>' for x in g["about"])
    pts = "".join(f'<article class="mini-card"><h3>{E(a)}</h3><p>{E(b)}</p></article>' for a, b in g["points"])
    hub_url, hub_label = HUB_OF[g["folder"]]
    table = ""
    if g.get("table"):
        t, heads, rows = g["table"]
        th = "".join(f"<th>{E(h)}</th>" for h in heads)
        tr = "".join("<tr>" + "".join(f"<td>{E(c)}</td>" for c in r) + "</tr>" for r in rows)
        table = f'''      <section class="section">
        <div class="wrap narrow">
          <div class="section-head center"><p class="eyebrow">Compare</p><h2>{E(t)}</h2></div>
          <div class="table-wrap"><table class="mk-table"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>
        </div>
      </section>
'''
    steps_html = ""
    if g.get("steps"):
        steps_html = '<ol class="how-list">' + "".join(f"<li><span>{i+1:02d}</span>{E(x)}</li>" for i, x in enumerate(g["steps"])) + "</ol>"
    else:
        steps_html = '<p class="lede" style="color:#cfdbe6">Share a few details and Pritesh will get back to you on WhatsApp or by phone, usually within one working day. Information on this page is general; we will help you understand what fits your situation.</p>'
    chosen = None
    main = f'''    <main>
{hero(hub_label, E(g["h1"]), E(g["lede"]), [(hub_label, hub_url), (E(g["name"]), None)])}
      <section class="section">
        <div class="wrap split split-top">
          <div>
            <p class="eyebrow">Overview</p>
            <h2>About {E(g["name"])}</h2>
            {about}
            {note_box(g.get("note"))}
          </div>
          <aside class="facts-card">
            <h3>At a glance</h3>
            <dl>{facts}</dl>
            <a class="btn btn-accent" href="#apply">Enquire Now</a>
          </aside>
        </div>
      </section>

      <section class="section alt">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Key Points</p><h2>What you should know</h2></div>
          <div class="mini-grid">{pts}</div>
        </div>
      </section>
{table}
      <section class="section process" id="apply">
        <div class="wrap split split-top">
          <div>
            <p class="eyebrow eyebrow-light">{"Step By Step" if g.get("steps") else "Get Started"}</p>
            <h2>{"How it works" if g.get("steps") else "Talk to us"}</h2>
            {steps_html}
          </div>
          {lead_form(g["form"], chosen)}
        </div>
      </section>
{faq_block(g["faqs"])}
{related(g["related"])}
{B.disclaimer(E(g["note"]) if g.get("note") else "")}
    </main>'''
    B.write(f"{g['folder']}/{g['slug']}/index.html", B.page(f"{E(g['name'])} | {B.SITE}", E(g["lede"]), main))


HUB_OF = {"mutual-funds": ("/mutual-funds/", "Mutual Funds"), "fixed-deposits": ("/fixed-deposits/", "Fixed Deposits"), "bonds": ("/bonds/", "Bonds"),
          "loans": ("/loans/", "Loans"), "credit-cards": ("/credit-cards/", "Credit Cards"), "insurance": ("/insurance/", "Insurance"),
          "credit-score": ("/credit-score/", "Credit Score")}

MF_HUB = dict(h1="Mutual funds: compare categories and start investing",
    lede="Equity, debt, hybrid and index funds explained, with SEBI category rules, taxation and a checklist for choosing SIP funds.",
    intro=["Mutual funds are the simplest way to build a diversified portfolio from ₹100 a month. Start by matching the fund category to your goal's time horizon, then choose consistent, reasonably priced schemes within that category.",
           "Kakani Wealth is an AMFI-registered mutual fund distributor (ARN-373766). We help you shortlist schemes, set up SIPs and review your portfolio."],
    guide=[("Emergency fund", "Liquid or overnight funds", "Low volatility, quick redemption."), ("1–3 year goal", "Short-duration debt or arbitrage funds", "Stability with modest returns."),
           ("3–5 year goal", "Hybrid / balanced advantage funds", "Some growth with a cushion."), ("5+ year goal", "Flexi, large, mid and small cap funds", "Time to ride out volatility.")],
    faqs=INVEST_HUB["faqs"][:3])
FD_HUB = dict(h1="Fixed deposits: rates, types and alternatives",
    lede="Compare bank, small finance bank, post office and corporate FDs, understand senior citizen benefits and taxation, and see when debt funds or bonds fit better.",
    intro=["Fixed deposits give a guaranteed return for a chosen period. Bank deposits are insured up to ₹5 lakh per bank by DICGC; corporate FDs pay more but carry issuer risk.",
           "Kakani Financial Services helps investors compare and invest in rated corporate FDs. Bank and post office deposits are covered here for information."],
    guide=[("Safety first", "Large bank or post office FD", "Insured or sovereign-backed."), ("Higher fixed income", "Rated corporate FD or small finance bank FD", "Higher rates, more issuer risk."),
           ("Tax saving", "5-year tax saver FD", "80C deduction (old regime)."), ("Monthly saving", "Recurring deposit", "Builds a corpus monthly.")],
    faqs=[("How much of my money should be in FDs?", "Enough for emergencies and goals within 1–3 years; longer goals usually need growth assets."),
          ("Are small finance bank FDs safe?", "They are RBI-regulated banks and covered by DICGC up to ₹5 lakh per depositor per bank."),
          ("Do FD rates change after I book?", "No. The rate is locked for the tenure; only new deposits get new rates.")])
BOND_HUB = dict(h1="Bonds: fixed income beyond FDs",
    lede="Corporate, government, tax-free, floating rate, 54EC and gold bonds explained, with how to buy them and what to check.",
    intro=["Bonds pay fixed interest and return your principal on maturity. Government bonds carry sovereign backing; corporate bonds pay more for higher credit risk.",
           "We help investors compare rated corporate bonds and NCDs. Government securities can be bought directly on RBI Retail Direct."],
    guide=[("Maximum safety", "G-secs, T-bills, RBI floating rate bonds", "Sovereign-backed."), ("Higher fixed income", "AAA/AA corporate bonds and NCDs", "Higher yield, credit risk."),
           ("Tax-free income", "Tax-free PSU bonds (secondary market)", "Coupon exempt from tax."), ("Property sale gains", "54EC capital gain bonds", "Exempts LTCG up to ₹50 lakh.")],
    faqs=[("What is the minimum to invest in bonds?", "About ₹10,000 for most corporate bonds and government auctions."),
          ("Can bond prices fall?", "Yes, when interest rates rise or the issuer's credit weakens."),
          ("Bonds or debt funds?", "Direct bonds give known cash flows; debt funds give diversification and easier exit.")])


# ---------------------------------------------------------------- business loan offers
def offers_page():
    import json
    from data_offers import BUSINESS_OFFERS
    data = json.dumps(BUSINESS_OFFERS, ensure_ascii=False).replace("</", "<\\/")
    radio = lambda name, opts: "".join(f'<label class="flt-opt"><input type="radio" name="{name}" value="{v}"{" checked" if i == 0 else ""} /> <span>{t}</span></label>' for i, (v, t) in enumerate(opts))
    main = f'''    <main>
{hero("Loans", "Find business loan offers", "Compare business loan options by processing time, interest rate, fees and maximum amount. Filter, sort and send an enquiry in one place.", [("Loans", "/loans/"), ("Business Loan Offers", None)], "#offers", "See Offers")}
      <section class="section offers-sec" id="offers">
        <div class="wrap">
          <p class="info-note">Temporary indicative listing by lender category, as of December 2026. These are typical starting rates in the market, not live offers from named lenders. Kakani Financial Services does not yet have lender tie-ups; "Apply Now" sends an enquiry so we can contact you once partnerships are in place. Final rates depend on your profile and the lender.</p>
          <div class="offers-grid">
            <aside class="filters" aria-label="Filters">
              <div class="flt-head"><h3>Filters</h3><button type="button" class="flt-clear" id="flt-clear">Clear All</button></div>
              <details class="flt-group" open><summary>Processing time</summary>{radio("time", [("", "Any"), ("Instant", "Instant"), ("1-2", "1 – 2 Days"), ("3-7", "3 – 7 Days"), ("7+", "7+ Days")])}</details>
              <details class="flt-group" open><summary>Interest rate</summary>{radio("rate", [("", "Default"), ("low", "Lowest"), ("high", "Highest")])}</details>
              <details class="flt-group" open><summary>Processing fees</summary>{radio("fee", [("", "Any"), ("zero", "Zero"), ("low", "Lowest"), ("high", "Highest")])}</details>
              <details class="flt-group" open><summary>Loan amount</summary>{radio("amt", [("", "Default"), ("low", "Lowest"), ("high", "Highest")])}</details>
              <details class="flt-group" open><summary>Collateral</summary>{radio("col", [("", "Any"), ("no", "Without collateral"), ("yes", "With collateral")])}</details>
            </aside>
            <div>
              <div class="offers-bar"><p id="offers-count" aria-live="polite"></p>
                <label class="sort-dd">Sort by <select id="offers-sort"><option value="">Recommended</option><option value="rate">Interest rate: low to high</option><option value="fee">Processing fee: low to high</option><option value="amt">Max amount: high to low</option><option value="time">Fastest processing</option></select></label>
              </div>
              <div id="offers-list" class="offers-list"></div>
            </div>
          </div>
        </div>
        <script type="application/json" id="offers-data">{data}</script>
      </section>

      <section class="section process" id="apply">
        <div class="wrap split split-top">
          <div>
            <p class="eyebrow eyebrow-light">Apply</p>
            <h2>Send your business loan enquiry</h2>
            <p class="lede" style="color:#cfdbe6">Your selected option is added to the message. Keep your last 2 years' ITRs, 12 months' bank statements and GST returns ready.</p>
            <p class="lede" style="color:#cfdbe6;margin-top:1rem"><a href="/loans/business-loan/" style="color:var(--accent)">Read the full business loan guide →</a></p>
          </div>
          {lead_form("loan", "Business loan", "Business loan enquiry")}
        </div>
      </section>
{faq_block(BY["business-loan"]["faqs"])}
{related(["business-loan", "mudra-loan", "loan-against-property", "calc-emi"])}
{B.disclaimer(E(LOAN_NOTE))}
    </main>'''
    B.write("loans/business-loan-offers/index.html", B.page(f"Business Loan Offers | {B.SITE}", "Compare business loan options by processing time, interest rate, fees and amount.", main))


# ---------------------------------------------------------------- build all
def build_all():
    for slug in NEW_INVEST:
        product_page(BY[slug], "Mutual Funds", "/mutual-funds/", None, f"services/{slug}/index.html")
    product_page(BY["corporate-fd"], "Fixed Deposits", "/fixed-deposits/", None, "fixed-deposits/corporate-fd/index.html")
    product_page(BY["bonds"], "Bonds", "/bonds/", None, "bonds/bonds-in-india/index.html")
    for g in GUIDES:
        guide_page(g)
    mf_items = [BY["mutual-funds"], BY["sip-investment"], BY["elss-tax-saving"]] + DG.MF
    hub_page("mutual-funds", "Mutual Funds", MF_HUB, mf_items, None, "invest", lambda p: URL[p["slug"]])
    cmp = dict(slug="compare-fd-rates", name="Compare FD rates across banks", lede="Highest FD rates for regular and senior citizens across public, private and small finance banks, with an FD calculator.",
               facts=[("Banks compared", "Public, private & small finance")])
    hub_page("fixed-deposits", "Fixed Deposits", FD_HUB, [cmp, BY["corporate-fd"]] + DG.FD, None, "invest", lambda p: URL[p["slug"]])
    hub_page("bonds", "Bonds", BOND_HUB, [BY["bonds"]] + DG.BONDS, None, "invest", lambda p: URL[p["slug"]])
    inv_items = [BY[s] for s in ["mutual-funds", "sip-investment", "elss-tax-saving", "sif", "pms", "aif", "bonds", "corporate-fd"]]
    hub_page("investments", "Investments", INVEST_HUB, inv_items, None, "invest", lambda p: URL[p["slug"]])
    for sec, s in SECTIONS.items():
        hub_page(sec, s["label"], s["hub"], s["items"] + s["guides"], s["note"], s["form"], lambda p: URL[p["slug"]])
        for p in s["items"]:
            product_page(p, s["label"], f"/{sec}/", s["note"], f"{sec}/{p['slug']}/index.html")
    product_page(SCORE, None, None, None, "credit-score/index.html")
    planning_page()
    offers_page()
