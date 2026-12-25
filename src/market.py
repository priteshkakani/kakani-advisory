"""Marketplace pages (investments hub, loans, credit cards, insurance, credit score, portfolio planning).

Built by src/build.py. Content lives in data_invest.py, data_loans.py and data_other.py.
"""
import products as _P
import html
import re
import build as B
from data_invest import INVEST, INVEST_HUB
from data_loans import LOANS, LOAN_HUB, LOAN_NOTE
from data_other import CARDS, CARD_HUB, CARD_NOTE, INS, INS_HUB, INS_NOTE, SCORE
import data_guides as DG
import data_ins2 as DI
import data_loans2 as DL

GUIDES = DG.MF + DG.FD + DG.BONDS + DG.LOANG + DG.CARDG + DG.INSG + DI.INS2 + DL.LOANG2 + DL.FDG2 + DG.SCOREG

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
              "business-loan-offers": "Business Loan Types", "compare-fd-rates": "Compare FD Rates"})
URL.update({"swp-calculator": "/calculators/swp-calculator/", "portfolio-planning": "/portfolio-planning/"})
LABEL.update({"swp-calculator": "SWP calculator", "portfolio-planning": "Goal-based investing"})
GBY = {g["slug"]: g for g in GUIDES}

SECTIONS = {
    "loans": dict(label="Loans", hub=LOAN_HUB, items=LOANS, guides=DG.LOANG + DL.LOANG2, note=LOAN_NOTE, form="loan"),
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
         [("/fixed-deposits/compare-fd-rates/", "Compare FD Rates")] + _l("fd-interest-rates", "senior-citizen-fd", "small-finance-bank-fd", "corporate-fd", "tax-saver-fd", "nri-fd", "dicgc-fd-insurance", "fd-laddering", "post-office-fd", "recurring-deposit", "loan-against-fd",
            "fd-vs-mutual-funds", "fd-vs-rd", "calc-fd")),
        ("Bonds", [("/bonds/", "All Bonds")] +
         _l("bonds-in-india", "corporate-bonds", "government-bonds", "tax-free-bonds", "floating-rate-bonds", "capital-gain-bonds",
            "zero-coupon-bonds", "sovereign-gold-bonds", "how-to-invest-in-bonds")),
        ("Wealth &amp; HNI", [("/services/sif/", "Specialised Investment Funds (SIF) · Coming soon"), ("/services/pms/", "Portfolio Management Services"),
                              ("/services/aif/", "Alternative Investment Funds · Coming soon"), ("/nps/", "NPS · Education"), ("/portfolio-planning/", "Goal-Based Investing"),
                              ("/#nri", "NRI Desk"), ("/investments/", "All Investments")]),
    ],
    "Loans": [(h, [(u, l) for l, u in links]) for h, _, links in DL.LOAN_DIRECTORY],
    "Credit Cards": [
        ("By Benefit", [("/credit-cards/", "All Credit Cards")] + _l("cashback-credit-cards", "rewards-credit-cards", "shopping-credit-cards",
                                                                    "travel-credit-cards", "fuel-credit-cards", "premium-credit-cards")),
        ("By Type", _l("lifetime-free-credit-cards", "secured-credit-cards", "business-credit-cards", "rupay-upi-credit-cards", "credit-score")),
    ],
    "Insurance": [(h, [(u, l) for l, u in links]) for h, _, links in DI.DIRECTORY],
    "Credit Score": [
        ("Credit Score", [("/credit-score/", "Credit Score Guide")] + _l("cibil-score", "experian-credit-score", "equifax-credit-score",
                                                                       "crif-high-mark-score", "free-credit-report", "improve-credit-score")),
    ],
}
INVEST_NAV = [u for g in MEGA["Investments"] for u in g[1]]


def section_nav(sec):
    s = SECTIONS[sec]
    return [(f"/{sec}/", f"All {s['label']}")] + [(URL[p["slug"]], E(p["name"])) for p in s["items"] + s["guides"]]


PLAN_NAV = [("/portfolio-planning/", "Goal-Based Investing"), ("/kakani-bot/", "Kakani Bot: Invest By Chat"), ("/expert-call/", "Talk to Pritesh (Free Call)"), ("/product-availability/", "What We Offer"), ("/commission-disclosure/", "Commission Disclosure"),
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


INTERESTS = ["Mutual Funds", "SIP", "Bonds", "Fixed Deposits", "PMS", "AIF", "SIF", "NRI Investments", "General Enquiry"]
AMOUNTS = ["Prefer not to say", "Under ₹1 lakh", "₹1 – 5 lakh", "₹5 – 25 lakh", "₹25 lakh – ₹1 crore", "Above ₹1 crore"]
MEETING = ["Phone call", "WhatsApp", "Video call (Google Meet)", "In person, where possible"]


def _interest(chosen):
    """Map a page's product name to the standard investment-interest list."""
    c = (chosen or "").lower()
    for key, val in (("sip", "SIP"), ("pms", "PMS"), ("portfolio management", "PMS"), ("aif", "AIF"), ("alternative", "AIF"), ("sif", "SIF"), ("specialised", "SIF"),
                     ("bond", "Bonds"), ("corporate fd", "Fixed Deposits"), ("fixed deposit", "Fixed Deposits"), (" fd", "Fixed Deposits"), ("nri", "NRI Investments"),
                     ("fund", "Mutual Funds"), ("elss", "Mutual Funds"), ("mutual", "Mutual Funds")):
        if key in " " + c:
            return val
    return "General Enquiry" if chosen else None


import essentials as _ESS


def lead_form(kind, chosen=None, title="Send an enquiry"):
    base = ('<label>Full name<input name="name" required autocomplete="name" /></label>'
            '<div class="form-row"><label>Mobile<input name="phone" type="tel" required autocomplete="tel" pattern="[+0-9 ]{10,}" /></label>'
            '<label><span>Email <span class="opt">(optional)</span></span><input name="email" type="email" autocomplete="email" /></label></div>'
            '<label><span>City <span class="opt">(optional)</span></span><input name="city" placeholder="e.g. Pune" autocomplete="address-level2" /></label>')
    if kind in ("invest", "plan"):
        pick = _interest(chosen)
        spec = (_sel("product", "Investment interest", INTERESTS, pick) +
                '<div class="form-row">' + _sel("amount", "Approximate amount", AMOUNTS) + _sel("contact_pref", "Preferred meeting", MEETING) + "</div>")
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
        spec = _sel("product", "Investment interest", INTERESTS, _interest(chosen))
    if kind not in ("invest", "plan"):
        spec += _sel("contact_pref", "Preferred meeting", MEETING)
    return f'''<form class="contact-form lead-form" data-kind="{kind}">
            <h3>{title}</h3>
            {base}{spec}
            {_P.HONEYPOT}{_P.CONSENT_HTML}
            <button class="btn btn-accent" type="submit">Send enquiry</button>
            {_P.FORM_NOTE}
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
        ("Goal calculators", "Cost a goal (home, education, retirement) for inflation and see the monthly SIP it may need, using assumed returns.", "/calculators/goal-planner/"),
        ("Mutual fund SIPs &amp; lump sums", "Start SIPs, lump sums, STPs and SWPs online, on your instruction, after KYC.", "/services/mutual-funds/"),
        ("Holdings statement walkthrough", "Share your CAS and we'll explain what you hold: categories, overlap, costs, and how direct plans compare. You decide any change.", "/#contact"),
        ("Retirement &amp; education calculators", "Estimate a corpus and an income using SWPs, with clearly stated assumptions.", "/calculators/retirement-calculator/"),
        ("Risk profile questionnaire", "An indicative self-assessment of your comfort with ups and downs, completed during onboarding.", "/#risk-profiler"),
        ("NRI investing", "Investing in Indian mutual funds through NRE/NRO accounts, with FEMA and tax points explained.", "/#nri"),
        ("PMS, bonds &amp; corporate FDs", "PMS from ₹50 lakh, bonds and rated corporate FDs, with risks and costs explained. SIF and AIF are coming soon.", "/services/pms/"),
        ("Servicing", "Nominations, bank and address updates, statements, SIP changes and redemptions.", "/service-requests/"),
    ]
    cards = "".join(f'<a class="mini-card link-card" href="{u}"><h3>{t}</h3><p>{d}</p><span class="text-link">Learn more →</span></a>' for t, d, u in offers)
    stages = [("01", "Understand", "Your stated goals, time horizon, existing investments and comfort with risk."),
              ("02", "Explain", "Information on schemes that match your stated requirements and eligibility: risks, costs, the commission we receive and direct-plan alternatives."),
              ("03", "Transact", "Paperless KYC, SIP mandates and lump sums, placed only on your instruction and authorised by you."),
              ("04", "Service", "Statements, changes and redemptions, and periodic check-ins when your requirements change.")]
    st = "".join(f'<li class="stage"><span class="stage-no">{n}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for n, t, d in stages)
    faqs = [("Do you charge a fee?", "No separate fee. As a mutual fund and PMS distributor, we receive commission from product manufacturers on regular plans; see our commission disclosure. Direct plans, with no distributor commission, are available from AMCs. We are not a SEBI-registered investment adviser, and any guidance is incidental to distribution."),
            ("What do I need to share for a holdings walkthrough?", "Your Consolidated Account Statement (CAS) from CAMS/KFintech or NSDL/CDSL."),
            ("Can you service investments I already hold elsewhere?", "Mutual fund holdings can be moved to our ARN for servicing if you choose. You decide every change."),
            ("Do you work with clients in my city?", "Yes. We work with investors across India and NRIs abroad. Meetings happen by phone, WhatsApp or video call.")]
    main = f'''    <main>
{hero("Goal-Based Investing", "Invest for your goals,<br />with clear information", "Goal calculators, mutual fund SIPs and servicing for families, professionals, business owners and NRIs, from an AMFI-Registered Mutual Fund Distributor (ARN-373766). Any guidance is incidental to distribution.", [("Goal-Based Investing", None)], "#apply", "Start a ₹5,000 monthly SIP")}
      <section class="section">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">What We Help With</p><h2>From goal to first SIP</h2>
          <p class="lede">Use the calculators to size a goal, then invest through mutual funds with information on risks and costs at every step.</p></div>
          <div class="mini-grid card-grid">{cards}</div>
        </div>
      </section>
      <section class="section alt">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">How It Works</p><h2>Four steps, on your instruction</h2></div>
          <ol class="stages stages-4">{st}</ol>
          <p style="text-align:center;margin-top:2rem"><a class="btn btn-primary" href="/investment-process/">See our full process</a></p>
        </div>
      </section>
      <section class="section process" id="apply">
        <div class="wrap split split-top">
          <div>
            <p class="eyebrow eyebrow-light">Get Started</p>
            <h2>Start a ₹5,000 monthly SIP</h2>
            <p class="lede" style="color:#cfdbe6">Tell us your goal. Pritesh will explain suitable scheme information and help you complete KYC online, wherever you are in India.</p>
          </div>
          {lead_form("plan", "Mutual Funds / SIP", "Start my SIP")}
        </div>
      </section>
{faq_block(faqs)}
{B.disclaimer()}
    </main>'''
    B.write("portfolio-planning/index.html", B.page(f"Goal-Based Investing with Mutual Funds | {B.SITE}", "Goal calculators, mutual fund SIPs and servicing from Kakani Wealth, AMFI-Registered Mutual Fund Distributor (ARN-373766).", main))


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
{_ESS.block(g["folder"], g["slug"], g["name"])}{table}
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
           "Kakani Wealth is an AMFI-registered mutual fund distributor (ARN-373766). We share scheme information, set up SIPs on your instruction and service your investments."],
    guide=[("Emergency fund", "Liquid or overnight funds", "Low volatility, quick redemption."), ("1–3 year goal", "Short-duration debt or arbitrage funds", "Stability with modest returns."),
           ("3–5 year goal", "Hybrid / balanced advantage funds", "Some growth with a cushion."), ("5+ year goal", "Flexi, large, mid and small cap funds", "Time to ride out volatility.")],
    faqs=INVEST_HUB["faqs"][:3])
FD_HUB = dict(h1="Fixed deposits: rates, types and alternatives",
    lede="Compare bank, small finance bank, post office and corporate FDs, understand senior citizen benefits and taxation, and see when debt funds or bonds fit better.",
    intro=["Bank fixed deposits are obligations of the issuing bank. DICGC cover is limited to ₹5 lakh per depositor per bank, including principal and interest; corporate FDs are not DICGC-insured and carry issuer credit risk.",
           "Bank and post office deposits are shown for information; bank FDs are booked directly with the bank. Corporate FDs are educational and enquiry-only on this site because no transaction partner is currently identified."],
    guide=[("Safety first", "Large bank or post office FD", "Insured or sovereign-backed."), ("Higher fixed income", "Rated corporate FD or small finance bank FD", "Higher rates, more issuer risk."),
           ("Tax saving", "5-year tax saver FD", "80C deduction (old regime)."), ("Monthly saving", "Recurring deposit", "Builds a corpus monthly.")],
    faqs=[("How much of my money should be in FDs?", "Enough for emergencies and goals within 1–3 years; longer goals usually need growth assets."),
          ("Are small finance bank FDs safe?", "They are RBI-regulated banks and covered by DICGC up to ₹5 lakh per depositor per bank."),
          ("Do FD rates change after I book?", "No. The rate is locked for the tenure; only new deposits get new rates.")])
BOND_HUB = dict(h1="Bonds: fixed income beyond FDs",
    lede="Corporate, government, tax-free, floating rate, 54EC and gold bonds explained, with how they work and what to check.",
    intro=["Many bonds pay periodic interest and may repay principal at maturity, subject to the terms and the issuer's ability to meet its obligations. Government securities are sovereign-backed; corporate bonds carry credit, interest-rate and liquidity risk.",
           "This site provides educational information on bonds and NCDs. No OBPP partner or transaction route is currently active through Kakani Wealth. Government securities can be purchased through RBI Retail Direct."],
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
{hero("Loans", "Compare business loan types", "Typical market ranges by lender category, for education: processing time, interest rate, fees and maximum amount. These are not offers from named lenders.", [("Loans", "/loans/"), ("Business Loan Types", None)], "#offers", "See loan types")}
      <section class="section offers-sec" id="offers">
        <div class="wrap">
          <p class="info-note">Temporary indicative listing by lender category, as of December 2026. These are typical starting rates in the market, not live offers from named lenders. Kakani Financial Services is not a lender or loan agent and has no lender agreements yet; "Send enquiry" only records your interest. We cannot promise approval or rates. Final terms are set by the lender in its Key Fact Statement.</p>
          <div class="offers-grid">
            <aside class="filters" aria-label="Filters">
              <div class="flt-head"><h3>Filters</h3><button type="button" class="flt-clear" id="flt-clear">Clear All</button></div>
              <details class="flt-group" open><summary>Processing time</summary>{radio("time", [("", "Any"), ("Instant", "Same day"), ("1-2", "1 – 2 Days"), ("3-7", "3 – 7 Days"), ("7+", "7+ Days")])}</details>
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
            <p class="eyebrow eyebrow-light">Register interest</p>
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
    B.write("loans/business-loan-offers/index.html", B.page(f"Business Loan Types Compared: Rates, Fees, Speed | {B.SITE}", "Typical business loan ranges by lender category: processing time, interest rate, fees and amount. Education only, not lender offers.", main))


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
    cmp = dict(slug="compare-fd-rates", name="Compare deposit rates", lede="Bank, small finance bank and Post Office deposit rates with sources and check dates, plus an FD calculator.",
               facts=[("Banks compared", "Public, private & small finance")])
    pass  # FD front page built in fronts.py  # FD front page: fronts.py
    hub_page("bonds", "Bonds", BOND_HUB, [BY["bonds"]] + DG.BONDS, None, "invest", lambda p: URL[p["slug"]])
    inv_items = [BY[s] for s in ["mutual-funds", "sip-investment", "elss-tax-saving", "sif", "pms", "aif", "bonds", "corporate-fd"]]
    hub_page("investments", "Investments", INVEST_HUB, inv_items, None, "invest", lambda p: URL[p["slug"]])
    for sec, s in SECTIONS.items():
        if sec not in ("insurance", "loans"):
            hub_page(sec, s["label"], s["hub"], s["items"] + s["guides"], s["note"], s["form"], lambda p: URL[p["slug"]])
        for p in s["items"]:
            product_page(p, s["label"], f"/{sec}/", s["note"], f"{sec}/{p['slug']}/index.html")
    product_page(SCORE, None, None, None, "credit-score/index.html")
    planning_page()
    offers_page()
    import fronts
    fronts.build_all()
