"""Marketplace-style insurance home page (/insurance/): product tiles, full product directory, guide, FAQ and enquiry."""
import build as B
import market as M
import data_ins2 as DI
from data_other import INS_HUB, INS_NOTE

E = M.E

# simple 24px line icons (stroke = currentColor)
ICONS = {
    "umbrella": '<path d="M12 3a9 9 0 0 1 9 9H3a9 9 0 0 1 9-9Z"/><path d="M12 12v7a2 2 0 0 0 4 0"/>',
    "heart": '<path d="M20.8 6.6a5 5 0 0 0-8.8-2.1 5 5 0 0 0-8.8 2.1C2.5 11 12 20 12 20s9.5-9 8.8-13.4Z"/><path d="M5 12h3l2-3 3 6 2-3h4"/>',
    "piggy": '<path d="M5 11a6 6 0 0 1 6-5h3a6 6 0 0 1 6 6v1l2 1v3l-2 .5-1 2.5h-3v-2h-5v2H8l-1-3a5 5 0 0 1-2-4Z"/><circle cx="16" cy="11" r=".9" fill="currentColor"/><path d="M11 6V4"/>',
    "car": '<path d="M3 16v-4l2-5h14l2 5v4H3Z"/><path d="M3 12h18"/><circle cx="7" cy="16.5" r="1.8"/><circle cx="17" cy="16.5" r="1.8"/>',
    "bike": '<circle cx="5.5" cy="16.5" r="3"/><circle cx="18.5" cy="16.5" r="3"/><path d="M5.5 16.5 9 9h5l4.5 7.5M12 9l2 7.5h-5"/><path d="M14 6h3"/>',
    "family": '<circle cx="8" cy="7" r="2.5"/><circle cx="16" cy="7" r="2.5"/><circle cx="12" cy="13" r="2"/><path d="M3.5 20v-3a4.5 4.5 0 0 1 9 0M11.5 20v-3a4.5 4.5 0 0 1 9 0"/>',
    "plane": '<path d="M10.5 3.5 13 10l6.5 2.5c1.5.6 1.5 2 0 2.6L13 17.5 10.5 21H9l1-5-4.5-1.5L4 16H3l.5-3.5L3 9h1l1.5 1.5L10 9 9 3.5h1.5Z"/>',
    "refund": '<path d="M4 12a8 8 0 1 0 2.3-5.7"/><path d="M4 4v4h4"/><path d="M12 8v8M9.5 10.5h4a1.5 1.5 0 0 1 0 3h-3a1.5 1.5 0 0 0 0 3h4"/>',
    "shield": '<path d="M12 3 4 6v6c0 4.5 3.4 8 8 9 4.6-1 8-4.5 8-9V6l-8-3Z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
    "child": '<circle cx="12" cy="6" r="3"/><path d="M7 21v-5l-2-2 3-3h8l3 3-2 2v5"/><path d="M10 21v-4h4v4"/>',
    "sunset": '<path d="M3 18h18M5 21h14"/><path d="M7 18a5 5 0 0 1 10 0"/><path d="M12 6V3M5.6 9.6 3.5 7.5M18.4 9.6l2.1-2.1"/>',
    "home": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
    "woman": '<circle cx="12" cy="7" r="4"/><path d="M12 11v10M9 18h6"/>',
    "parents": '<circle cx="9" cy="7" r="3"/><path d="M3 20v-2a6 6 0 0 1 12 0v2"/><path d="M17 4v8M17 12l-2 8M17 12l2 8"/>',
    "truck": '<path d="M2 6h11v10H2zM13 10h5l3 3v3h-8"/><circle cx="6" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
    "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8Z"/>',
    "grid": '<rect x="3" y="3" width="7.5" height="7.5" rx="2"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="2"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="2"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="2"/>',
    "refresh": '<path d="M20 11a8 8 0 0 0-14.9-3M4 4v4h4"/><path d="M4 13a8 8 0 0 0 14.9 3M20 20v-4h-4"/>',
    "claim": '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13l2 2 4-4"/>',
    "phone": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2Z"/>',
    "calc": '<rect x="5" y="2.5" width="14" height="19" rx="2"/><path d="M8 6.5h8M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15h.01M8 18.5h8"/>',
}


def icon(name, cls="ins-ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


# (label, url, icon, colour, tag)
TILES = [
    ("Term Life Insurance", "/insurance/term-insurance/", "umbrella", "c1", "₹1 Cr cover"),
    ("Health Insurance", "/insurance/health-insurance/", "heart", "c2", "Cashless care"),
    ("Investment Plans", "/insurance/best-investment-plans/", "piggy", "c3", "Compare returns"),
    ("Car Insurance", "/insurance/car-insurance/", "car", "c4", "NCB up to 50%"),
    ("2 Wheeler Insurance", "/insurance/two-wheeler-insurance/", "bike", "c5", "Mandatory cover"),
    ("Family Health Insurance", "/insurance/family-floater-health-insurance/", "family", "c2", "One cover for all"),
    ("Travel Insurance", "/insurance/international-travel-insurance/", "plane", "c6", "Visa-ready"),
    ("Term Plans with Return of Premium", "/insurance/return-of-premium-term-insurance/", "refund", "c1", "Premiums back"),
    ("Guaranteed Return Plans", "/insurance/guaranteed-return-plans/", "shield", "c3", "Fixed payouts"),
    ("Child Savings Plans", "/insurance/child-savings-plans/", "child", "c5", "Premium waiver"),
    ("Retirement Plans", "/insurance/pension-plans/", "sunset", "c4", "Income for life"),
    ("Home Insurance", "/insurance/home-insurance/", "home", "c6", "Structure + contents"),
    # shown after "View all products"
    ("Health Insurance for Parents", "/insurance/health-insurance-for-parents/", "parents", "c2", "No upper age limit"),
    ("Term Insurance for Women", "/insurance/term-insurance-for-women/", "woman", "c1", "Lower premiums"),
    ("Group Health Insurance", "/insurance/group-health-insurance/", "briefcase", "c4", "For employers"),
    ("Commercial Vehicle", "/insurance/commercial-vehicle-insurance/", "truck", "c5", "Taxis & trucks"),
    ("Electric Vehicle Insurance", "/insurance/electric-vehicle-insurance/", "bolt", "c3", "Battery cover"),
    ("Business Insurance", "/insurance/shop-insurance/", "grid", "c6", "Shops & SMEs"),
]
VISIBLE = 12

QUICK = [("refresh", "Renew Policy", "/insurance/renew-insurance-policy/"), ("claim", "File a Claim", "/insurance/insurance-claim-guide/"),
         ("phone", "Book Free Expert Call", "/expert-call/"), ("calc", "Insurance Calculators", "#ins-calcs")]

CALCS = [("Term Insurance Calculator", "term-insurance-calculator"), ("Health Insurance Calculator", "health-insurance-calculator"),
         ("Home Loan Insurance Calculator", "home-loan-insurance-calculator"), ("Car Insurance Calculator", "car-insurance-calculator"),
         ("Bike Insurance Calculator", "bike-insurance-calculator"), ("IDV Calculator", "idv-calculator"), ("Income Tax Calculator", "income-tax-calculator")]

WHY = [("shield", "Unbiased explanations", "Plain-language guides on 60+ insurance topics, written around IRDAI rules, not sales targets."),
       ("calc", "Tools that do the maths", "Cover, IDV, home-loan and tax calculators to size what you actually need."),
       ("phone", "A real person to talk to", "Free call with Pritesh to review your existing policies alongside your investments.")]


def tiles():
    out = []
    for i, (label, url, ic, col, tag) in enumerate(TILES):
        extra = ' data-more hidden' if i >= VISIBLE else ''
        out.append(f'<a class="ins-tile" href="{url}"{extra}><span class="ins-tag">{tag}</span><span class="ins-ic-wrap {col}">{icon(ic)}</span><span class="ins-tile-l">{label}</span></a>')
    return "".join(out)


def directory():
    cols = []
    for head, ic, links in DI.DIRECTORY:
        lis = "".join(f'<li><a href="{u}">{l}</a></li>' for l, u in links)
        cols.append(f'<section class="ins-dir-col"><h3>{icon(ic, "ins-dir-ic")}<span>{head}</span></h3><ul>{lis}</ul></section>')
    return "".join(cols)


def build():
    guide = "".join(f"<tr><td>{E(a)}</td><td><b>{E(b)}</b></td><td>{E(c)}</td></tr>" for a, b, c in INS_HUB["guide"])
    quick = "".join(f'<a class="ins-quick" href="{u}">{icon(ic, "ins-q-ic")}<span>{l}</span></a>' for ic, l, u in QUICK)
    calcs = "".join(f'<a class="ins-calc" href="/calculators/{s}/">{icon("calc", "ins-q-ic")}<span>{l}</span><b>→</b></a>' for l, s in CALCS)
    why = "".join(f'<article class="ins-why">{icon(ic, "ins-why-ic")}<h3>{t}</h3><p>{d}</p></article>' for ic, t, d in WHY)
    main = f'''    <main class="ins-home">
      <section class="ins-hero">
        <div class="wrap">
          <p class="crumbs"><a href="/">Home</a> / Insurance</p>
          <div class="ins-hero-top">
            <div>
              <h1>Let us help you find the <span>right insurance</span></h1>
              <p class="ins-sub">Understand, compare and choose term, health, motor, travel and business insurance, with free help from a real person.</p>
            </div>
            <ul class="ins-badges"><li><b>60+</b> insurance guides</li><li><b>7</b> free calculators</li><li><b>₹0</b> fee for guidance</li></ul>
          </div>
          <div class="ins-tiles" id="ins-tiles">{tiles()}</div>
          <button class="ins-more" type="button" id="ins-more" aria-expanded="false" aria-controls="ins-tiles">View all products <span aria-hidden="true">▾</span></button>
          <div class="ins-quicks">{quick}</div>
        </div>
      </section>

      <section class="section ins-note-sec">
        <div class="wrap">{M.note_box(INS_NOTE)}</div>
      </section>

      <section class="section ins-dir-sec" id="all-products">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">All Products</p><h2>Explore every insurance product</h2></div>
          <div class="ins-dir">{directory()}</div>
        </div>
      </section>

      <section class="section alt" id="ins-calcs">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Free Tools</p><h2>Insurance &amp; tax calculators</h2></div>
          <div class="ins-calcs">{calcs}</div>
        </div>
      </section>

      <section class="section">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Why Kakani Wealth</p><h2>Honest guidance, no pressure</h2></div>
          <div class="ins-whys">{why}</div>
        </div>
      </section>

      <section class="section alt">
        <div class="wrap narrow">
          <div class="section-head center"><p class="eyebrow">Buying Guide</p><h2>What cover do you need?</h2></div>
          {"".join(f'<p class="lede">{E(x)}</p>' for x in INS_HUB["intro"])}
          <div class="table-wrap" style="margin-top:1.6rem"><table class="mk-table"><thead><tr><th>Your situation</th><th>Consider</th><th>Why</th></tr></thead><tbody>{guide}</tbody></table></div>
        </div>
      </section>

      <section class="section process" id="apply">
        <div class="wrap split split-top">
          <div>
            <p class="eyebrow eyebrow-light">Talk To Us</p>
            <h2>Not sure what you need?</h2>
            <p class="lede" style="color:#cfdbe6">Share a few details and Pritesh will help you understand your options and review the policies you already have, usually within one working day.</p>
          </div>
          {M.lead_form("insurance")}
        </div>
      </section>
{M.faq_block(INS_HUB["faqs"])}
{B.disclaimer(E(INS_NOTE))}
    </main>'''
    B.write("insurance/index.html", B.page(f"Insurance: Compare Term, Health, Car &amp; More | {B.SITE}", E(INS_HUB["lede"]), main))
