"""Kakani Homes: property calculators, Tools and Resources hub, blog and call-back bar (reviewed 25 Dec 2026)."""
import html as Hm, os, shutil
import build as B
import market as M
import calc_docs
from products import CONSENT_HTML, HONEYPOT

WEALTH = "https://kakaniwealth.com"
HCALCS = [
    ("stampduty", "Stamp Duty and Registration Calculator", "stamp-duty-calculator", "Buying", "Estimate stamp duty and registration charges on a property purchase for your state's rates."),
    ("carpet", "Carpet Area vs Super Built-Up Calculator", "carpet-area-calculator", "Buying", "Convert carpet area to super built-up area and find the true price per sq ft of usable space."),
    ("areaconv", "Area Converter", "area-converter", "Buying", "Convert between sq ft, sq m, sq yards (gaj), acres, hectares, guntha and cents."),
    ("constcost", "House Construction Cost Calculator", "construction-cost-calculator", "Buying", "Estimate the budget to build a house from area, local rate per sq ft, contingency and approvals."),
    ("tdsprop", "TDS on Property Purchase Calculator", "tds-on-property-calculator", "Buying", "Work out the TDS a buyer must deduct under Section 194-IA, and what to do when buying from an NRI."),
    ("hlemi", "Home Loan EMI Calculator", "home-loan-emi-calculator", "Home loans", "Calculate the EMI, total interest and total payable on a home loan."),
    ("hlelig", "Home Loan Eligibility Calculator", "home-loan-eligibility-calculator", "Home loans", "Estimate the home loan and property value you may qualify for from your income and EMIs."),
    ("hltax", "Home Loan Tax Benefit Calculator", "home-loan-tax-benefit-calculator", "Home loans", "See how much tax a home loan saves under Sections 24(b) and 80C in the old regime."),
    ("prepay", "Home Loan Prepayment Calculator", "home-loan-prepayment-calculator", "Home loans", "See the interest saved and years cut by prepaying your home loan."),
    ("ltv", "Loan to Value Calculator", "loan-to-value-calculator", "Home loans", "Calculate LTV and down payment, with RBI's home loan LTV caps."),
    ("lapemi", "Loan Against Property EMI Calculator", "loan-against-property-emi-calculator", "Home loans", "Calculate the EMI on a loan against residential or commercial property."),
    ("rentyield", "Rental Yield Calculator", "rental-yield-calculator", "Renting and selling", "Calculate gross and net rental yield on a property after costs and vacancy."),
    ("propcg", "Capital Gains Tax on Property Calculator", "capital-gains-calculator", "Renting and selling", "Estimate long-term capital gains tax on selling property, with and without indexation."),
]
WEALTH_DUP = {"hlemi", "hlelig", "prepay", "ltv", "lapemi"}  # these exist on Kakani Wealth; canonical points there


def quickbar(pkey, heading, product="Property enquiry"):
    return f'''
    <section class="quick-bar" aria-label="Request a call back">
      <form class="wrap qb-form" data-kind="quick-callback" data-pkey="{pkey[:40]}" novalidate>
        <p class="qb-h">{heading}</p>
        <div class="qb-row">
          <input name="phone" type="tel" inputmode="numeric" autocomplete="tel" maxlength="14" placeholder="Enter mobile number" aria-label="Mobile number" required />
          <button class="qb-btn" type="submit">Get a call back</button>
        </div>
        <div class="qb-step2" hidden>
          <input name="name" autocomplete="name" maxlength="80" placeholder="Your name" aria-label="Your name" />
          {CONSENT_HTML}
          {HONEYPOT}
          <input type="hidden" name="product" value="{product}" />
        </div>
        <p class="qb-note">No brokerage, no fee. Kakani Homes is not a RERA-registered agent and does not lend. We never ask for OTPs, PAN or bank details.</p>
      </form>
    </section>'''


def calc_page(H, key, name, slug, group, desc):
    sib = [(k, n, s) for k, n, s, g, d in HCALCS if g == group and k != key]
    others = "".join(f'<a class="other-link" href="/calculators/{s}/">{n} →</a>' for k, n, s in sib) + '<a class="other-link" href="/tools/">All tools and resources →</a>'
    doc = B._calc_doc(key, name)
    guides = "".join(f'<a class="other-link" href="/blog/{a["slug"]}/">{Hm.escape(a["h1"])} →</a>' for a in __import__("homes_blog").ARTS if key in a["calcs"])[:4000]
    main = f'''    <main class="sy-main">
{H.hero("Calculators", name, desc, [("Tools", "/tools/"), (name, None)])}
      <section class="section calculators"><div class="wrap">
          <div class="calc-card"><form class="calc-form" id="calc-form" autocomplete="off"></form><div class="calc-result" id="calc-result" aria-live="polite"></div></div>
          <p class="disclaimer">Calculators give estimates for planning only. Rates, rules and charges vary by state and lender; confirm before you pay.</p>
      </div></section>
{doc}
      {('<section class="section"><div class="wrap"><div class="section-head center"><h2>Related guides</h2></div><div class="other-grid">' + guides + '</div></div></section>') if guides else ''}
      <section class="section alt"><div class="wrap"><div class="section-head center"><p class="eyebrow">More tools</p><h2>{group} calculators</h2></div><div class="other-grid">{others}</div></div></section>
{H.disclaimer()}    </main>{quickbar("calc-" + key, "Want help with your property decision? Get a free call back", "Property calculator enquiry")}'''
    html = H.page(f"{name} | Kakani Homes", desc, main, f' data-calc="{key}"')
    crumb = [("Tools", "/tools/"), (name, None)]
    ld = f'    <script type="application/ld+json">{H.ld_breadcrumb(crumb)}</script>'
    if calc_docs.D.get(key):
        ld += f'\n    <script type="application/ld+json">{H.ld_faq(calc_docs.D[key]["faqs"])}</script>'
    html = html.replace("__LD__", ld)
    H.write(f"calculators/{slug}/index.html", html)


def tools_hub(H):
    groups = {}
    for k, n, s, g, d in HCALCS:
        groups.setdefault(g, []).append((f"/calculators/{s}/", n, d))
    groups["Buying"] = [("/affordability-calculator/", "Affordability Calculator", "How much home you can afford from income and savings."), ("/rent-vs-buy-calculator/", "Rent vs Buy Calculator", "Compare the long-term cost of renting and buying.")] + groups["Buying"]
    groups["Interiors"] = [("/interiors/home-interior-cost-calculator/", "Full Home Interior Cost Calculator", "Estimate interior costs by home size and package."), ("/interiors/modular-kitchen-cost-calculator/", "Modular Kitchen Cost Calculator", "Estimate a modular kitchen by layout and finish.")]
    groups["Checks and guides"] = [("/rera-check/", "RERA Check Guide", "How to verify a project on your state RERA portal."), ("/blog/property-documents-checklist/", "Property Documents Checklist", "Every document to check for new and resale homes."), ("/blog/home-buying-process-india/", "Home Buying Process", "12 steps from budget to registration."), ("/blog/rent-agreement-guide/", "Rent Agreement Guide", "Clauses, registration and TDS on rent."), (WEALTH + "/credit-score/", "Check Credit Score", "Understand and improve your score before a home loan."), ("/compare/", "Compare Properties", "Compare shortlisted homes side by side.")]
    sec = "".join(f'<h2 class="calc-group" id="{g.lower().replace(" ", "-")}">{g}</h2><div class="mini-grid">' + "".join(f'<a class="mini-card calc-card" href="{u}"><h3>{Hm.escape(n)}</h3><p>{Hm.escape(d)}</p></a>' for u, n, d in items) + "</div>" for g, items in groups.items())
    count = sum(len(v) for v in groups.values())
    main = f'''    <main class="sy-main">
{H.hero("Tools", "Property tools and resources", f"{count} free calculators, checklists and guides for buying, renting, selling, home loans and interiors.", [("Tools and resources", None)])}
      <section class="section"><div class="wrap">{sec}</div></section>
{H.disclaimer()}    </main>{quickbar("tools", "Need help with a property decision? Get a free call back")}'''
    H.write("tools/index.html", H.page("Property Calculators and Tools: Stamp Duty, EMI, Area, Capital Gains | Kakani Homes",
            "Free property calculators and guides: stamp duty, home loan EMI and eligibility, area converter, carpet area, rental yield, capital gains, TDS and interiors.", main).replace("__LD__", ""))


def blog_build(H):
    import blog, homes_blog
    blog.A = homes_blog.ARTS
    blog.CATS = homes_blog.CATS
    names = dict(B.CALCS + [(k, n) for k, n, *_ in B.CALCS2])
    names.update({k: n for k, n, *_ in HCALCS})
    blog.CALCN = names
    for k, n, s, g, d in HCALCS:
        B.CALC_SLUG[k] = s
    blog.EMI_HREF = "/calculators/home-loan-emi-calculator/"
    blog.CALC_TEXT = "Free property calculators: EMI, stamp duty, area, capital gains →"
    blog.HUB = dict(title="Property Blog: Buying, Legal, Stamp Duty, Home Loans, Renting | Kakani Homes",
                    desc="Plain-language property guides: home buying process, RERA and document checks, stamp duty, capital gains, TDS, home loans, rent agreements and NRI property.",
                    lede="Buying, legal checks, stamp duty, home loans, renting and NRI property, explained in plain language with calculators. General information, not legal or tax advice.",
                    site="Kakani Homes")
    _orig = H.write

    def w(rel, html):
        if rel.startswith("blog/"):
            pk = "blog-" + rel.split("/")[1] if rel.count("/") >= 2 else "blog"
            html = html.replace("</main>", "</main>" + quickbar(pk, "Questions about a property? Get a free call back"), 1)
        _orig(rel, html.replace("__LD__", ""))
    B.write = w
    blog.build_all()
    B.write = _orig


def assets(OUT):
    src = os.path.join(B.ROOT, "assets/blog")
    dst = os.path.join(OUT, "assets/blog")
    if os.path.exists(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst)
    P = {"buying": ("#3b2f2f", "#e8b86d", "⌂", "BUY"), "legal": ("#2c3e50", "#9fc5e8", "§", "LEGAL"), "taxes": ("#4a3b12", "#f2c94c", "₹", "TAX"),
         "homeloans": ("#123b5c", "#7fc8f8", "%", "LOAN"), "renting": ("#1e4d3a", "#8fd6b4", "⌂", "RENT"), "nri": ("#3d2a5a", "#c5a3ff", "✈", "NRI")}
    for k, (bg, ac, a, b) in P.items():
        open(os.path.join(dst, f"{k}.svg"), "w").write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 336" width="640" height="336" role="img" aria-hidden="true"><rect width="640" height="336" fill="{bg}"/><circle cx="520" cy="70" r="120" fill="{ac}" opacity=".18"/><circle cx="90" cy="300" r="140" fill="{ac}" opacity=".12"/><rect x="64" y="96" width="250" height="150" rx="18" fill="#fff" opacity=".95"/><rect x="88" y="124" width="120" height="14" rx="7" fill="{bg}" opacity=".5"/><rect x="88" y="152" width="190" height="10" rx="5" fill="{bg}" opacity=".25"/><rect x="88" y="172" width="160" height="10" rx="5" fill="{bg}" opacity=".25"/><rect x="88" y="200" width="80" height="26" rx="13" fill="{ac}"/><text x="470" y="200" font-family="Georgia,serif" font-size="96" font-weight="700" fill="#fff" text-anchor="middle">{a}</text><text x="470" y="250" font-family="Arial,sans-serif" font-size="30" font-weight="700" fill="{ac}" text-anchor="middle" letter-spacing="4">{b}</text></svg>''')


def build_all(H):
    assets(H.OUT)
    for row in HCALCS:
        calc_page(H, *row)
    tools_hub(H)
    blog_build(H)
