"""Marketplace pages (investments hub, loans, credit cards, insurance, credit score, portfolio planning).

Built by src/build.py. Content lives in data_invest.py, data_loans.py and data_other.py.
"""
import html
import build as B
from data_invest import INVEST, INVEST_HUB
from data_loans import LOANS, LOAN_HUB, LOAN_NOTE
from data_other import CARDS, CARD_HUB, CARD_NOTE, INS, INS_HUB, INS_NOTE, SCORE

E = html.escape
BY = {p["slug"]: p for p in INVEST + LOANS + CARDS + INS + [SCORE]}

# Investment products that already have a /services/ page reuse it; new ones live under /services/ too.
NEW_INVEST = ["sip-investment", "elss-tax-saving"]
SERVICE_MAP = {"mutual-funds": "mutual-funds", "sif": "sif", "pms": "pms", "aif": "aif", "bonds": "bonds-fds", "corporate-fd": "bonds-fds"}

URL = {}
for p in INVEST:
    URL[p["slug"]] = f"/services/{SERVICE_MAP.get(p['slug'], p['slug'])}/"
for sec, items in (("loans", LOANS), ("credit-cards", CARDS), ("insurance", INS)):
    for p in items:
        URL[p["slug"]] = f"/{sec}/{p['slug']}/"
URL.update({"credit-score": "/credit-score/", "insurance-hub": "/insurance/", "calc-sip": "/calculators/sip-calculator/",
            "calc-emi": "/calculators/emi-calculator/", "calc-fd": "/calculators/fd-calculator/"})
LABEL = {p["slug"]: p["name"] for p in BY.values()}
LABEL.update({"bonds": "Bonds & Fixed Deposits", "corporate-fd": "Bonds & Fixed Deposits", "insurance-hub": "All insurance",
              "calc-sip": "SIP Calculator", "calc-emi": "EMI Calculator", "calc-fd": "FD Calculator"})

SECTIONS = {
    "loans": dict(label="Loans", hub=LOAN_HUB, items=LOANS, note=LOAN_NOTE, form="loan"),
    "credit-cards": dict(label="Credit Cards", hub=CARD_HUB, items=CARDS, note=CARD_NOTE, form="card"),
    "insurance": dict(label="Insurance", hub=INS_HUB, items=INS, note=INS_NOTE, form="insurance"),
}

# ---------------------------------------------------------------- nav data used by build.header()
INVEST_NAV = [("/investments/", "All Investments"), ("/services/mutual-funds/", "Mutual Funds"), ("/services/sip-investment/", "SIP Investment"),
              ("/services/elss-tax-saving/", "ELSS Tax Saving"), ("/services/sif/", "Specialised Investment Funds (SIF)"),
              ("/services/pms/", "Portfolio Management Services"), ("/services/aif/", "Alternative Investment Funds"),
              ("/services/bonds-fds/", "Bonds &amp; Fixed Deposits")]


def section_nav(sec):
    s = SECTIONS[sec]
    return [(f"/{sec}/", f"All {s['label']}")] + [(URL[p["slug"]], E(p["name"])) for p in s["items"]]


PLAN_NAV = [("/portfolio-planning/", "Portfolio &amp; Financial Planning"), ("/investment-process/", "Our Investment Process"),
            ("/#risk-profiler", "Risk Profiler"), ("/calculators/goal-planner/", "Goal Planner"),
            ("/calculators/retirement-calculator/", "Retirement Planning"), ("/calculators/children-education-planner/", "Children's Education"),
            ("/#nri", "NRI Desk"), ("/about/", "About Pritesh Kakani"), ("/#contact", "Contact Us")]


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
                '<div class="form-row">' + _sel("employment", "Employment", EMP) + _sel("income", "Monthly income", INCOME) + "</div>")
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
def hub_page(sec, label, H, items, note, kind, url_of):
    cards = "".join(f'''<a class="mini-card link-card" href="{url_of(p)}">{'<span class="pill">Info only</span>' if note else ''}<h3>{E(p["name"])}</h3><p>{E(p["lede"])}</p><p class="kv"><b>{E(p["facts"][0][0])}:</b> {E(p["facts"][0][1])}</p><span class="text-link">Explore →</span></a>''' for p in items)
    intro = "".join(f'<p class="lede">{E(x)}</p>' for x in H["intro"])
    guide = "".join(f"<tr><td>{E(a)}</td><td><b>{E(b)}</b></td><td>{E(c)}</td></tr>" for a, b, c in H["guide"])
    main = f'''    <main>
{hero(label, E(H["h1"]), E(H["lede"]), [(label, None)], "#apply", "Talk To Us")}
      <section class="section">
        <div class="wrap">
          {note_box(note)}
          <div class="mini-grid card-grid">{cards}</div>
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


# ---------------------------------------------------------------- build all
def build_all():
    for slug in NEW_INVEST:
        product_page(BY[slug], "Investments", "/investments/", None, f"services/{slug}/index.html")
    inv_items = [BY[s] for s in ["mutual-funds", "sip-investment", "elss-tax-saving", "sif", "pms", "aif", "bonds", "corporate-fd"]]
    hub_page("investments", "Investments", INVEST_HUB, inv_items, None, "invest", lambda p: URL[p["slug"]])
    for sec, s in SECTIONS.items():
        hub_page(sec, s["label"], s["hub"], s["items"], s["note"], s["form"], lambda p: URL[p["slug"]])
        for p in s["items"]:
            product_page(p, s["label"], f"/{sec}/", s["note"], f"{sec}/{p['slug']}/index.html")
    product_page(SCORE, None, None, None, "credit-score/index.html")
    planning_page()
