"""Property section (Square Yards style), enquiry-only.
Kakani Wealth is not a RERA-registered real estate agent: no project marketing, no brokerage. Owners post resale/rental
listings as leads; a manager publishes reviewed listings to Firestore `proplist` (public read, no owner contact).
Never invent listings: demo listings appear only with ?demo=1 and are marked SAMPLE."""
import build as B
import market as M
from products import CONSENT_HTML, HONEYPOT, FORM_NOTE

CITIES = ["Pune", "Mumbai", "Thane", "Navi Mumbai", "Ahilyanagar", "Nashik", "Nagpur", "Aurangabad", "Bengaluru", "Hyderabad",
          "Chennai", "Delhi", "Noida", "Gurugram", "Ahmedabad", "Kolkata", "Raipur", "Indore", "Jaipur", "Other"]
TYPES = ["Flat / apartment", "Independent house / villa", "Builder floor", "Plot / land", "Shop / showroom", "Office space", "Warehouse / godown"]
NOTE = ("Kakani Wealth is <b>not a RERA-registered real estate agent</b>, builder or broker. We do not market projects or charge brokerage. "
        "Listings are posted by owners and reviewed only for completeness, not verified for title, approvals or price. "
        "Check the property's documents and, for new projects, its RERA registration on the official state portal before you pay anything.")
RERA = [("All states and UTs (official list, MoHUA)", "https://rera.mohua.gov.in/real-estate-regulatory-authorities-of-states-uts.html"),
        ("Maharashtra (MahaRERA)", "https://maharera.maharashtra.gov.in/"), ("Karnataka (K-RERA)", "https://rera.karnataka.gov.in/"),
        ("Tamil Nadu (TNRERA)", "https://rera.tn.gov.in"), ("Uttar Pradesh (UP RERA)", "https://www.up-rera.in"),
        ("Gujarat (GujRERA)", "https://gujrera.gujarat.gov.in"), ("Haryana (HRERA)", "https://haryanarera.gov.in")]
JS = "/assets/property.js"


def opts(xs, first=None):
    return (f'<option value="">{first}</option>' if first else "") + "".join(f"<option>{x}</option>" for x in xs)


def note():
    return f'<div class="wrap"><p class="pt-note pr-note">{NOTE}</p></div>'


def page(rel, title, desc, eyebrow, h1, lede, crumbs, body, noindex=False, js=True):
    main = f'''    <main>
{M.hero(eyebrow, h1, lede, [("Property", "/property/")] + crumbs if rel != "property/index.html" else [("Property", None)], "#pr-main", "Get started")}
{note()}
      <section class="section" id="pr-main"><div class="wrap">{body}</div></section>
{B.disclaimer()}
    </main>'''
    html = B.page(title, desc, main)
    head = ""
    if noindex:
        head += '    <meta name="robots" content="noindex, follow" />\n'
    if js:
        head += f'    <script src="/assets/propsamples.js?v={B._v("assets/propsamples.js")}" defer></script>\n    <script src="{JS}?v={B._v("assets/property.js")}" defer></script>\n'
    html = html.replace("</head>", head + "  </head>", 1)
    B.write(rel, html)


def search_box(compact=False):
    return f'''<form class="pr-search{' pr-compact' if compact else ''}" action="/property/search/" method="get" role="search">
          <div class="pr-tabs" role="radiogroup" aria-label="Buy or rent">
            <label><input type="radio" name="purpose" value="sell" checked><span>Buy</span></label>
            <label><input type="radio" name="purpose" value="rent"><span>Rent</span></label></div>
          <div class="pr-fields">
            <label>City<select name="city">{opts(CITIES[:-1], "Any city")}</select></label>
            <label>Locality<input name="q" maxlength="60" placeholder="e.g. Baner, Savedi"></label>
            <label>Type<select name="type">{opts(TYPES, "Any type")}</select></label>
            <label>BHK<select name="bhk"><option value="">Any</option><option>1</option><option>2</option><option>3</option><option value="4">4+</option></select></label>
            <label>Max budget<select name="max"><option value="">Any</option>
              <option value="15000">₹15,000/mo</option><option value="30000">₹30,000/mo</option><option value="60000">₹60,000/mo</option>
              <option value="3000000">₹30 lakh</option><option value="5000000">₹50 lakh</option><option value="10000000">₹1 crore</option><option value="20000000">₹2 crore</option></select></label>
            <button class="btn btn-accent" type="submit">Search</button></div>
        </form>'''


def lead_form(kind, title, fields, button, extra=""):
    return f'''<form class="lead-form contact-form pr-form" id="{kind}-form" data-kind="{kind}" novalidate>
            <h2>{title}</h2>
            <div class="form-row"><label>Full name<input name="name" required autocomplete="name" maxlength="100"></label>
            <label>Mobile<input name="phone" type="tel" inputmode="numeric" required autocomplete="tel" maxlength="13"></label></div>
            {fields}{extra}
            {HONEYPOT}{CONSENT_HTML}
            <button class="btn btn-accent" type="submit">{button}</button>
            {FORM_NOTE}
          </form>'''


TOOLS = [("🏠", "Home loan eligibility", "How much a lender may lend you.", "/loans/check-eligibility/?type=home"),
         ("💰", "Affordability calculator", "Price you can afford from income and savings.", "/property/affordability-calculator/"),
         ("⚖️", "Rent vs buy", "Compare the cost of renting and buying.", "/property/rent-vs-buy-calculator/"),
         ("🧮", "Home loan EMI", "Monthly EMI for any amount and rate.", "/calculators/emi-calculator/"),
         ("✅", "RERA check guide", "Verify a project on the official portal.", "/property/rera-check/"),
         ("🏦", "Compare home loans", "Lenders' published home loan rates.", "/loans/home-loan/")]


def tools_grid():
    return '<div class="pr-cards">' + "".join(f'<a class="pr-card" href="{u}"><span aria-hidden="true">{i}</span><h3>{t}</h3><p>{d}</p></a>' for i, t, d, u in TOOLS) + "</div>"


def build_all():
    # hub
    faq = [("Do you charge brokerage?", "No. Kakani Wealth does not act as a property agent and charges no brokerage or listing fee."),
           ("Are the listings verified?", "We check that a listing is complete and that the person posting it says they are the owner. We do not verify title, approvals, area or price. Always check documents yourself or with a lawyer."),
           ("Can you sell my new project?", "No. Marketing a RERA-registered project needs a RERA agent registration, which we do not hold. Builders should use a registered agent."),
           ("How do you help then?", "Owners can post resale or rental homes free; buyers and tenants can post what they need. We help with the home loan, compare lenders' published rates, and share free calculators.")]
    hub = f'''{search_box()}
        <div class="pr-split">
          <a class="pr-big" href="/property/post/"><b>Post your property free</b><span>Sell or rent out your home. No brokerage. Your number is never shown publicly.</span><i>Post property ›</i></a>
          <a class="pr-big pr-alt" href="/property/requirement/"><b>Tell us what you need</b><span>Looking to buy or rent? Share your budget and area; we call you with matching owner listings.</span><i>Post requirement ›</i></a>
        </div>
        <h2>Explore by city</h2><div class="sy-cities">''' + "".join(f'<a href="/property/sale/apartments-for-sale-in-{c.lower().replace(" ", "-")}/"><b>{c}</b><span>Flats for sale ›</span></a>' for c in ["Mumbai", "Thane", "Navi Mumbai", "Pune", "Ahilyanagar", "Nashik", "Bengaluru", "Hyderabad"]) + '''</div>
        <h2>Latest listings</h2><div id="pr-latest" class="pr-list" data-limit="6"><p class="small-note">Loading listings…</p></div>
        <p><a href="/property/search/?purpose=sell">See all homes for sale ›</a> · <a href="/property/search/?purpose=rent">See all homes for rent ›</a></p>
        <h2>Tools for home buyers</h2>{tools_grid()}
        <h2>Questions</h2><div class="faq">{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)}</div>'''
    page("property/index.html", "Property: Buy, Rent, Post Property Free | Kakani Wealth",
         "Search owner-posted homes for sale and rent, post your property free, and get home loan help. No brokerage. Kakani Wealth is not a RERA agent.",
         "Property", "Buy, rent or sell a home, directly with owners", "Owner-posted homes, free requirement posting, home loan help and buyer tools, with no brokerage.", [], hub)

    # search results
    side = '''<aside class="pr-filters"><h3>Filters</h3><form id="pr-filter">
              <label>Purpose<select name="purpose"><option value="sell">Buy</option><option value="rent">Rent</option></select></label>
              <label>City<select name="city">''' + opts(CITIES[:-1], "Any city") + '''</select></label>
              <label>Locality<input name="q" maxlength="60"></label>
              <label>Type<select name="type">''' + opts(TYPES, "Any type") + '''</select></label>
              <label>BHK<select name="bhk"><option value="">Any</option><option>1</option><option>2</option><option>3</option><option value="4">4+</option></select></label>
              <label>Min price (₹)<input name="min" inputmode="numeric"></label><label>Max price (₹)<input name="max" inputmode="numeric"></label>
              <label>Furnishing<select name="furnish"><option value="">Any</option><option>Furnished</option><option>Semi-furnished</option><option>Unfurnished</option></select></label>
              <button class="btn btn-accent" type="submit">Apply</button></form></aside>'''
    res = f'''<div class="pr-results">{side}<div><div class="pr-bar"><b id="pr-count">Loading…</b>
              <label>Sort<select id="pr-sort"><option value="new">Newest</option><option value="low">Price: low to high</option><option value="high">Price: high to low</option><option value="area">Area: largest</option></select></label></div>
              <div id="pr-grid" class="pr-list"></div>
              <div id="pr-empty" class="pr-empty" hidden><h3>No listings match yet</h3><p>We are just starting and add owner listings after review. Tell us what you need and we will call you when a match comes in.</p>
              <a class="btn btn-accent" href="/property/requirement/">Post your requirement</a></div></div></div>'''
    page("property/search/index.html", "Property Search: Owner Listings for Sale and Rent | Kakani Wealth",
         "Search owner-posted homes for sale and rent by city, locality, BHK and budget.", "Property", "Search owner listings", "Filter by city, locality, BHK and budget. Listings are posted by owners and reviewed before they appear.", [("Search", None)], res, noindex=True)

    # listing detail
    det = '''<div id="pr-detail"><p class="small-note">Loading listing…</p></div>
        <div class="pr-dgrid" id="pr-dwrap" hidden><div id="pr-dmain"></div><aside class="pr-dside">''' + lead_form("property-enquiry", "Contact about this property",
        '<label>I am<select name="contact_pref"><option>Interested to buy / rent</option><option>Want a site visit</option><option>Need a home loan for it</option></select></label>',
        "Send enquiry", '<input type="hidden" name="product" id="pr-prod" value="Property enquiry">') + '''<p class="small-note">We pass your enquiry to the owner only with your consent. Your number is not shown publicly.</p></aside></div>'''
    page("property/listing/index.html", "Property Listing | Kakani Wealth", "Owner-posted property listing.", "Property", "Property details", "Owner-posted listing. Check documents before you pay any token amount.", [("Listing", None)], det, noindex=True)

    # post property
    flds = f'''<div class="form-row"><label>I want to<select name="p_purpose" required><option value="sell">Sell</option><option value="rent">Rent out</option></select></label>
            <label>Property type<select name="p_type" required>{opts(TYPES)}</select></label></div>
            <div class="form-row"><label>City<select name="city" required>{opts(CITIES)}</select></label><label>Locality / society<input name="p_loc" required maxlength="80"></label></div>
            <div class="form-row"><label>BHK<select name="p_bhk"><option value="0">Not applicable</option><option>1</option><option selected>2</option><option>3</option><option>4</option><option value="5">5+</option></select></label>
            <label>Area (sq ft)<input name="p_area" inputmode="numeric" required maxlength="6"></label></div>
            <div class="form-row"><label>Expected price / monthly rent (₹)<input name="p_price" inputmode="numeric" required maxlength="10"></label>
            <label>Furnishing<select name="p_furn"><option>Unfurnished</option><option>Semi-furnished</option><option>Furnished</option></select></label></div>
            <div class="form-row"><label>Property age<select name="p_age"><option>Under construction</option><option>0–1 years</option><option selected>1–5 years</option><option>5–10 years</option><option>10+ years</option></select></label>
            <label>Floor<input name="p_floor" maxlength="20" placeholder="e.g. 4 of 12"></label></div>
            <label>Describe the property (no phone numbers or ID numbers)<textarea name="p_desc" maxlength="400" rows="3"></textarea></label>
            <label class="consent"><input type="checkbox" name="p_owner" required> I am the owner, or authorised by the owner, and the details are correct.</label>'''
    post = '<div class="pr-two">' + lead_form("property-post", "Post your property free", flds, "Submit for review") + '''<aside class="pr-how"><h3>How it works</h3><ol>
          <li><b>Submit details.</b> No photos or documents needed now.</li><li><b>We call you</b> to confirm the details and your ownership.</li>
          <li><b>We publish</b> the listing without your phone number.</li><li><b>Buyers enquire</b> through us; we share their details with you only with their consent.</li></ol>
          <p class="small-note">Free. No brokerage. You can ask us to remove your listing any time.</p></aside></div>'''
    page("property/post/index.html", "Post Property Free: Sell or Rent Your Home | Kakani Wealth", "Post your flat, house, plot or shop for sale or rent free. No brokerage; your number stays private.",
         "Property", "Post your property free", "Sell or rent out your home without brokerage. We review each listing before it goes live.", [("Post property", None)], post)

    # requirement
    rflds = f'''<div class="form-row"><label>I want to<select name="purpose"><option>Buy</option><option>Rent</option></select></label><label>Property type<select name="p_type">{opts(TYPES)}</select></label></div>
            <div class="form-row"><label>City<select name="city">{opts(CITIES)}</select></label><label>Preferred localities<input name="p_loc" maxlength="100"></label></div>
            <div class="form-row"><label>BHK<select name="p_bhk"><option>1</option><option selected>2</option><option>3</option><option>4+</option><option>Any</option></select></label>
            <label>Budget<select name="p_budget"><option>Up to ₹15,000/mo</option><option>₹15,000–30,000/mo</option><option>Above ₹30,000/mo</option><option>Up to ₹30 lakh</option><option>₹30–60 lakh</option><option>₹60 lakh–1 crore</option><option>Above ₹1 crore</option></select></label></div>
            <div class="form-row"><label>When<select name="time"><option>Immediately</option><option>Within 3 months</option><option>3–6 months</option><option>Just exploring</option></select></label>
            <label>Need a home loan?<select name="p_loan"><option>Yes</option><option>No</option><option>Not sure</option></select></label></div>'''
    page("property/requirement/index.html", "Post Your Property Requirement: Buy or Rent | Kakani Wealth", "Tell us the home you want to buy or rent; we call you with matching owner listings and home loan options.",
         "Property", "Tell us what you are looking for", "Share your budget and area. We call you with matching owner listings and home loan options.", [("Requirement", None)],
         '<div class="pr-one">' + lead_form("property-requirement", "Post your requirement", rflds, "Submit requirement") + "</div>")

    # RERA guide
    rera = f'''<div class="pr-one prose"><h2>Why check RERA</h2><p>Under the Real Estate (Regulation and Development) Act, 2016, most new residential and commercial projects must be registered with the state's RERA before they are advertised or sold, and agents who sell them must be registered too. The registration page shows the approved plans, the promised completion date, quarterly progress and any complaints.</p>
        <h2>How to check a project</h2><ol><li>Open the official RERA portal of the state where the project is (links below).</li><li>Find the registered-projects search and enter the RERA number, project name or promoter name.</li>
        <li>Compare the registration with what the builder told you: carpet area, completion date, approvals and promoter name.</li><li>Check that any agent you deal with also appears in the portal's agent list.</li></ol>
        <h2>Official RERA portals</h2><ul class="pr-links">{"".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in RERA)}</ul>
        <p class="small-note">Resale homes in completed buildings usually do not need fresh RERA registration; check the title, the occupancy certificate and the society's no-objection letter instead. This guide is general information, not legal advice.</p></div>'''
    page("property/rera-check/index.html", "How to Check RERA Registration of a Project | Kakani Wealth", "Step-by-step guide to verify a project's RERA registration, with links to official state RERA portals.",
         "Property", "How to check RERA registration", "Verify a project on the official state portal before you pay any booking amount.", [("RERA check", None)], rera, js=False)

    # calculators
    aff = '''<div class="pr-calc" id="pr-aff"><div class="pr-calc-in">
          <label>Monthly take-home income (₹)<input name="inc" inputmode="numeric" value="100000"></label>
          <label>Existing EMIs (₹/month)<input name="emi" inputmode="numeric" value="0"></label>
          <label>Savings for down payment (₹)<input name="sav" inputmode="numeric" value="1500000"></label>
          <label>Home loan rate (% a year)<input name="rate" inputmode="decimal" value="8.5"></label>
          <label>Loan tenure (years)<input name="yrs" inputmode="numeric" value="20"></label>
          <label>Share of income for EMIs (%)<input name="foir" inputmode="numeric" value="50"></label></div>
          <div class="pr-calc-out" aria-live="polite"></div></div>
        <p class="small-note">Lenders usually lend up to 75–90% of the property value depending on the loan size, so the price you can afford is capped by your down payment as well as your EMI. Stamp duty, registration and interiors are extra. Edit the rate to match the lender's current published rate.</p>'''
    page("property/affordability-calculator/index.html", "Home Affordability Calculator: How Much House Can I Afford? | Kakani Wealth",
         "Work out the property price you can afford from your income, existing EMIs, savings and home loan rate.", "Property", "How much home can you afford?", "Based on the EMI you can carry and the down payment you have.", [("Affordability calculator", None)], aff)
    rvb = '''<div class="pr-calc" id="pr-rvb"><div class="pr-calc-in">
          <label>Property price (₹)<input name="price" inputmode="numeric" value="6000000"></label>
          <label>Monthly rent for a similar home (₹)<input name="rent" inputmode="numeric" value="18000"></label>
          <label>Down payment (%)<input name="dp" inputmode="numeric" value="20"></label>
          <label>Home loan rate (% a year)<input name="rate" inputmode="decimal" value="8.5"></label>
          <label>Years you will stay<input name="yrs" inputmode="numeric" value="10"></label>
          <label>Rent increase (% a year)<input name="ri" inputmode="decimal" value="5"></label>
          <label>Property price growth (% a year)<input name="pg" inputmode="decimal" value="5"></label>
          <label>Return on invested savings (% a year)<input name="inv" inputmode="decimal" value="8"></label></div>
          <div class="pr-calc-out" aria-live="polite"></div></div>
        <p class="small-note">A simplified comparison over your stay: it ignores taxes, maintenance, stamp duty and brokerage. Growth and return figures are your assumptions, not forecasts.</p>'''
    page("property/rent-vs-buy-calculator/index.html", "Rent vs Buy Calculator | Kakani Wealth", "Compare the net cost of renting and buying a home over the years you plan to stay.",
         "Property", "Rent or buy?", "Compare where you end up after renting and investing the difference, versus buying with a home loan.", [("Rent vs buy", None)], rvb)
