"""Property section, Square Yards style: Buy / Rent / Sell / Manage / Finance / Interiors / Tools menus, city listing pages
with list and map views, and service pages. Enquiry-only; sample listings are labelled SAMPLE everywhere."""
import json
import build as B
import property as P
from products import CONSENT_HTML, HONEYPOT, FORM_NOTE

LEAFLET_CSS = "https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css"
CITIES = ["Mumbai", "Thane", "Navi Mumbai", "Pune", "Ahilyanagar", "Nashik", "Bengaluru", "Hyderabad"]
slug = lambda c: c.lower().replace(" ", "-")
SAMPLE_NOTE = ('<p class="sy-sample-note"><b>Sample listings:</b> properties marked <span class="pr-sample">SAMPLE</span> are illustrations to show how the '
               'search works. They are not real and not available. Real owner listings appear without this label after we confirm them with the owner.</p>')


def search_html(preset):
    bhk = "".join(f'<button type="button" class="sy-chip" data-bhk="{b}">{b if b != "4" else "4+"} BHK</button>' for b in ["1", "2", "3", "4"])
    budgets_s = [("", "Min"), ("2000000", "₹20 L"), ("5000000", "₹50 L"), ("10000000", "₹1 Cr"), ("20000000", "₹2 Cr"), ("50000000", "₹5 Cr")]
    budgets_x = [("", "Max"), ("5000000", "₹50 L"), ("10000000", "₹1 Cr"), ("20000000", "₹2 Cr"), ("50000000", "₹5 Cr"), ("100000000", "₹10 Cr")]
    o = lambda xs: "".join(f'<option value="{v}">{t}</option>' for v, t in xs)
    return f'''<div class="sy" id="sy" data-preset='{json.dumps(preset)}'>
        <form class="sy-bar" id="pr-filter" role="search">
          <div class="sy-seg" role="radiogroup" aria-label="Buy or rent"><label><input type="radio" name="purpose" value="sell" checked><span>Buy</span></label><label><input type="radio" name="purpose" value="rent"><span>Rent</span></label></div>
          <select name="city" aria-label="City"><option value="">All cities</option>{"".join(f"<option>{c}</option>" for c in P.CITIES[:-1])}</select>
          <input name="q" placeholder="Search locality" aria-label="Locality" maxlength="60">
          <select name="type" aria-label="Property type"><option value="">All types</option>{"".join(f"<option>{t}</option>" for t in P.TYPES)}</select>
          <div class="sy-chips" aria-label="BHK">{bhk}<input type="hidden" name="bhk"></div>
          <select name="min" aria-label="Minimum budget">{o(budgets_s)}</select><select name="max" aria-label="Maximum budget">{o(budgets_x)}</select>
          <select name="furnish" aria-label="Furnishing"><option value="">Furnishing</option><option>Furnished</option><option>Semi-furnished</option><option>Unfurnished</option></select>
          <select name="age" aria-label="Construction status"><option value="">Status</option><option value="uc">Under construction</option><option value="ready">Ready to move</option></select>
          <button type="button" class="link-btn" id="sy-reset">Reset</button>
        </form>
        {SAMPLE_NOTE}
        <div class="sy-tools"><h1 id="sy-h1">Properties</h1><span id="pr-count" class="sy-count">Loading…</span>
          <label class="sy-sort">Sort by <select id="pr-sort"><option value="rel">Relevance</option><option value="new">Newest</option><option value="low">Price: low to high</option><option value="high">Price: high to low</option><option value="psf">Price per sq ft</option><option value="area">Area: largest</option></select></label>
          <div class="sy-view" role="tablist" aria-label="View"><button type="button" class="is-on" data-view="list" role="tab" aria-selected="true">☰ List</button><button type="button" data-view="map" role="tab" aria-selected="false">🗺 Map</button></div></div>
        <div class="sy-body" id="sy-body"><div id="pr-grid" class="sy-list"></div><div class="sy-map" id="sy-map" hidden><div id="sy-leaf" aria-label="Map of listings"></div></div></div>
        <div id="pr-empty" class="pr-empty" hidden><h3>No properties match these filters</h3><p>Try a wider budget or another locality, or tell us what you need.</p><a class="btn btn-accent" href="/property/requirement/">Post your requirement</a></div>
        <div class="sy-more"><button type="button" class="btn btn-outline" id="sy-more" hidden>Show more properties</button></div>
      </div>'''


def write(rel, title, desc, main, noindex=False, leaflet=False):
    html = B.page(title, desc, main)
    head = ('    <meta name="robots" content="noindex, follow" />\n' if noindex else "") + (f'    <link rel="stylesheet" href="{LEAFLET_CSS}" crossorigin="anonymous" />\n' if leaflet else "")
    head += f'    <script src="/assets/propsamples.js?v={B._v("assets/propsamples.js")}" defer></script>\n    <script src="/assets/property.js?v={B._v("assets/property.js")}" defer></script>\n'
    B.write(rel, html.replace("</head>", head + "  </head>", 1))


def crumbs(items):
    return '<p class="sy-crumbs"><a href="/">Home</a> › <a href="/property/">Property</a>' + "".join(f' › {f"<a href={chr(34)}{u}{chr(34)}>{t}</a>" if u else t}' for t, u in items) + "</p>"


def listing_page(rel, preset, h1, title, desc, crumb):
    main = f'''    <main class="sy-main"><div class="wrap">{crumbs(crumb)}{search_html(dict(preset, h1=h1))}
      <p class="pt-note pr-note">{P.NOTE}</p></div>
{B.disclaimer()}
    </main>'''
    write(rel, title, desc, main, noindex=True, leaflet=True)


def svc_page(rel, title, desc, h1, lede, body, crumb):
    main = f'''    <main class="sy-main"><section class="sy-hero"><div class="wrap">{crumbs(crumb)}<h1>{h1}</h1><p>{lede}</p></div></section>
      <div class="wrap"><p class="pt-note pr-note">{P.NOTE}</p></div>
      <section class="section"><div class="wrap">{body}</div></section>
{B.disclaimer()}
    </main>'''
    write(rel, title, desc, main)


def form(kind, title, fields, button):
    return f'''<form class="lead-form contact-form pr-form" data-kind="{kind}" novalidate><h2>{title}</h2>
            <div class="form-row"><label>Full name<input name="name" required autocomplete="name" maxlength="100"></label><label>Mobile<input name="phone" type="tel" inputmode="numeric" required maxlength="13"></label></div>
            {fields}{HONEYPOT}{CONSENT_HTML}<button class="btn btn-accent" type="submit">{button}</button>{FORM_NOTE}</form>'''


def cards(items):
    return '<div class="pr-cards">' + "".join(f'<a class="pr-card" href="{u}"><span aria-hidden="true">{i}</span><h3>{t}</h3><p>{d}</p></a>' for i, t, d, u in items) + "</div>"


def city_redirects():
    """kakaniwealth.com/<city>-real-estate/ forwards to the Kakani Homes city page (people type either domain)."""
    import os
    for c in ["Mumbai", "Thane", "Navi Mumbai", "Pune", "Ahilyanagar", "Nashik", "Bengaluru", "Hyderabad"]:
        s = slug(c); to = f"https://kakanihomes.com/{s}-real-estate/"
        d = os.path.join(B.ROOT, f"{s}-real-estate"); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(
            f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="UTF-8"><title>{c} Real Estate | Kakani Homes</title>'
            f'<meta name="robots" content="noindex, follow"><link rel="canonical" href="{to}"><meta http-equiv="refresh" content="0; url={to}">'
            f'<script>location.replace("{to}" + location.search + location.hash)</script></head>'
            f'<body><p>{c} real estate has moved to <a href="{to}">Kakani Homes</a>.</p></body></html>\n')


def build_all():
    city_redirects()
    # main search page (overwrites the simple one)
    listing_page("property/search/index.html", {}, "Properties", "Property Search: Flats, Houses and Plots for Sale and Rent | Kakani Wealth",
                 "Search flats, houses and plots for sale and rent with list and map views.", [("Search", None)])
    for c in CITIES:
        s = slug(c)
        listing_page(f"property/sale/apartments-for-sale-in-{s}/index.html", {"purpose": "sell", "city": c, "type": "Flat / apartment"}, f"Apartments for sale in {c}",
                     f"Apartments for Sale in {c} | Kakani Wealth", f"Flats and apartments for sale in {c}: filter by locality, BHK and budget, in list or map view.", [("Buy", "/property/search/?purpose=sell"), (f"Apartments in {c}", None)])
        listing_page(f"property/sale/property-for-sale-in-{s}/index.html", {"purpose": "sell", "city": c}, f"Property for sale in {c}",
                     f"Property for Sale in {c} | Kakani Wealth", f"Flats, houses and plots for sale in {c}, in list or map view.", [("Buy", "/property/search/?purpose=sell"), (f"Property in {c}", None)])
        listing_page(f"property/rent/apartments-for-rent-in-{s}/index.html", {"purpose": "rent", "city": c, "type": "Flat / apartment"}, f"Apartments for rent in {c}",
                     f"Apartments for Rent in {c} | Kakani Wealth", f"Flats for rent in {c}: filter by locality, BHK, rent and furnishing, in list or map view.", [("Rent", "/property/search/?purpose=rent"), (f"Rent in {c}", None)])
        listing_page(f"property/sale/villas-for-sale-in-{s}/index.html", {"purpose": "sell", "city": c, "type": "Independent house / villa"}, f"Houses and villas for sale in {c}",
                     f"Houses and Villas for Sale in {c} | Kakani Wealth", f"Independent houses and villas for sale in {c}.", [("Buy", "/property/search/?purpose=sell"), (f"Villas in {c}", None)])

    # listing detail (overwrites)
    det = f'''    <main class="sy-main"><div class="wrap">{crumbs([("Listing", None)])}<h1 id="pr-h1" class="sr-only">Property details</h1>
      <div id="pr-detail"><p class="small-note">Loading listing…</p></div>
      <div class="pr-dgrid" id="pr-dwrap" hidden><div id="pr-dmain"></div><aside class="pr-dside">''' + P.lead_form("property-enquiry", "Contact about this property",
        '<label>I want to<select name="contact_pref"><option>Know more / visit</option><option>Make an offer</option><option>Get a home loan for it</option></select></label>',
        "Send enquiry", '<input type="hidden" name="product" id="pr-prod" value="Property enquiry">') + f'''<p class="small-note">Your number is not shown publicly. We share it with the owner only with your consent.</p></aside></div>
      <h2 id="pr-sim-h" hidden>Similar properties</h2><div id="pr-sim" class="pr-list"></div>
      <p class="pt-note pr-note">{P.NOTE}</p></div>
{B.disclaimer()}
    </main>'''
    write("property/listing/index.html", "Property Listing | Kakani Wealth", "Property listing details.", det, noindex=True, leaflet=True)

    # Manage
    mng = cards([("📝", "Rent agreement help", "What a leave and licence agreement should cover, and how registration works.", "#mg-form"),
                 ("🔎", "Tenant verification", "Police verification steps and the documents to collect from a tenant.", "#mg-form"),
                 ("💸", "Rent tracking", "Track rent due dates and deposit details in one place.", "/account/"),
                 ("🏚️", "Property inspection", "Periodic checks for an empty or rented home, through local partners.", "#mg-form"),
                 ("✈️", "NRI property care", "Help for NRIs managing a home in India: tenants, bills and paperwork.", "#mg-form"),
                 ("🛡️", "Home insurance", "Cover the structure and contents against fire, flood and theft.", "/insurance/home-insurance/")]) + '<div class="pr-one" id="mg-form">' + form("property-manage", "Ask about property management",
        '<label>Service<select name="purpose"><option>Rent agreement help</option><option>Tenant verification</option><option>Property inspection</option><option>NRI property care</option><option>Other</option></select></label><label>City<select name="city">' + "".join(f"<option>{c}</option>" for c in CITIES + ["Other"]) + "</select></label>",
        "Register interest") + '<p class="small-note">These services are being set up through local partners; registering only records your interest. We are not a property manager or legal adviser.</p></div>'
    svc_page("property/manage/index.html", "Property Management: Rent Agreement, Tenant Verification, NRI Care | Kakani Wealth", "Help with rent agreements, tenant verification, inspection and NRI property care.",
             "Manage your property", "Rent agreements, tenant checks, inspections and NRI property care, in one place.", mng, [("Manage", None)])

    # Finance
    fin = cards([("🏠", "Home loan", "Compare lenders' published home loan rates.", "/loans/home-loan/"), ("✅", "Home loan eligibility", "How much you may borrow, in 1 minute.", "/loans/check-eligibility/?type=home"),
                 ("🔁", "Balance transfer", "Move your home loan to a lower rate.", "/loans/home-loan-balance-transfer/"), ("➕", "Top-up home loan", "Extra funds on your existing home loan.", "/loans/top-up-home-loan/"),
                 ("🏢", "Loan against property", "Borrow against a property you own.", "/loans/loan-against-property/"), ("🟩", "Plot loan", "Finance to buy a residential plot.", "/loans/plot-loan/"),
                 ("🏗️", "Home construction loan", "Build on a plot you own.", "/loans/home-construction-loan/"), ("🌍", "NRI home loan", "Home loans for NRIs buying in India.", "/loans/nri-home-loan/"),
                 ("🧮", "EMI calculator", "Monthly EMI for any amount and rate.", "/calculators/emi-calculator/"), ("💰", "Affordability calculator", "Price you can afford.", "/property/affordability-calculator/")])
    svc_page("property/finance/index.html", "Home Loans and Property Finance | Kakani Wealth", "Home loans, balance transfer, top-up, loan against property, plot and NRI home loans, with calculators.",
             "Property finance", "Home loans and property loans from banks and NBFCs, with free calculators.", fin, [("Finance", None)])

    # Interiors
    intr = '''<div class="pr-calc" id="pr-int"><div class="pr-calc-in">
          <label>Home size<select name="bhk"><option value="1">1 BHK</option><option value="2" selected>2 BHK</option><option value="3">3 BHK</option><option value="4">4 BHK</option></select></label>
          <label>Carpet area (sq ft)<input name="area" inputmode="numeric" value="750"></label>
          <label>Finish<select name="pkg"><option value="900">Essential (₹900/sq ft)</option><option value="1500" selected>Premium (₹1,500/sq ft)</option><option value="2500">Luxury (₹2,500/sq ft)</option></select></label>
          <label>Scope<select name="scope"><option value="1">Full home</option><option value="0.45">Kitchen + wardrobes only</option><option value="0.25">Modular kitchen only</option></select></label></div>
          <div class="pr-calc-out" aria-live="polite"></div></div>
        <p class="small-note">Rates per sq ft are our editable assumptions for a rough budget, not quotes. Actual cost depends on materials, city and the contractor.</p>''' + cards(
        [("🍳", "Modular kitchen", "Layouts, materials and what drives the cost.", "#in-form"), ("🚪", "Wardrobes", "Sliding vs hinged, laminates and finishes.", "#in-form"),
         ("🛋️", "Living room", "TV units, false ceiling and lighting.", "#in-form"), ("🛏️", "Bedroom", "Beds, storage and study units.", "#in-form"),
         ("💳", "Home renovation loan", "Finance your interiors.", "/loans/home-renovation-loan/"), ("🛡️", "Home insurance", "Insure contents once done.", "/insurance/home-insurance/")]) + '<div class="pr-one" id="in-form">' + form("property-interiors", "Get a call about interiors",
        '<label>Home size<select name="purpose"><option>1 BHK</option><option selected>2 BHK</option><option>3 BHK</option><option>4 BHK+</option></select></label><label>City<select name="city">' + "".join(f"<option>{c}</option>" for c in CITIES + ["Other"]) + "</select></label>",
        "Request a call") + '<p class="small-note">We connect you with interior firms only after we have partner agreements; today this records your interest.</p></div>'
    svc_page("property/interiors/index.html", "Home Interiors: Cost Estimator and Design Help | Kakani Wealth", "Estimate your home interior budget by size and finish, and request a call.",
             "Home interiors", "Estimate your interiors budget and get help planning your kitchen, wardrobes and rooms.", intr, [("Interiors", None)])
