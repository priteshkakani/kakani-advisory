"""Kakani Homes city landing pages (/<city>-real-estate/), laid out like a modern property-portal city page.
Every number on the page is counted live from listings on the site; no ratings, sales figures or price indices are invented."""
from urllib.parse import quote
import homes_extra as X
from products import CONSENT_HTML, HONEYPOT, FORM_NOTE

TYPES_RES = ["Flat / apartment", "Independent house / villa", "Builder floor", "Plot / land"]
TYPES_COM = ["Shop / showroom", "Office space", "Warehouse / godown"]
slug = X.slug


def url(c):
    return f"/{slug(c)}-real-estate/"


def page_html(c):
    state, blurb, locs = X.CITY[c]
    s, q = slug(c), quote(c)
    ptypes = "".join(f'<label data-grp="res"><input type="checkbox" value="{t}"> {t}</label>' for t in TYPES_RES) + \
             "".join(f'<label data-grp="com" hidden><input type="checkbox" value="{t}"> {t}</label>' for t in TYPES_COM)
    trending = [(f"Flats for sale in {l}", f"/search/?purpose=sell&city={q}&q={quote(l)}") for l in locs[:5]] + \
               [(f"2 BHK for rent in {c}", f"/search/?purpose=rent&city={q}&bhk=2"), (f"Ready to move in {c}", f"/search/?purpose=sell&city={q}&age=ready"),
                (f"Furnished flats in {c}", f"/search/?purpose=rent&city={q}&furnish=Furnished"), (f"Villas in {c}", f"/sale/villas-for-sale-in-{s}/")]
    tr = "".join(f'<a href="{u}">{t}</a>' for t, u in trending)
    aud = {
        "buyers": [("🔍", "Search properties", f"/sale/property-for-sale-in-{s}/"), ("🏦", "Home loan", "https://kakaniwealth.com/loans/home-loan/"), ("✅", "Loan eligibility", "https://kakaniwealth.com/loans/check-eligibility/?type=home"),
                   ("💰", "Affordability", "/affordability-calculator/"), ("⚖️", "Rent vs buy", "/rent-vs-buy-calculator/"), ("📜", "RERA check", "/rera-check/"), ("📝", "Post requirement", "/requirement/"), ("♡", "Your shortlist", "/shortlist/")],
        "owners": [("📢", "Sell your property", "/post/"), ("🔑", "Rent out your home", "/post/"), ("🧾", "Free price opinion", "#kh-val"), ("🔧", "Property management", "/manage/"),
                   ("🛋️", "Interiors", "/interiors/"), ("🛠️", "Renovation", "/interiors/home-renovation/"), ("🔁", "Loan balance transfer", "https://kakaniwealth.com/loans/home-loan-balance-transfer/"), ("🏢", "Loan against property", "https://kakaniwealth.com/loans/loan-against-property/")],
        "tenants": [("🏠", "Flats for rent", f"/rent/apartments-for-rent-in-{s}/"), ("🛋️", "Furnished homes", f"/search/?purpose=rent&city={q}&furnish=Furnished"), ("📝", "Post requirement", "/requirement/"),
                    ("📄", "Rent agreement help", "/manage/#mg-form"), ("👮", "Tenant verification", "/manage/#mg-form"), ("⚖️", "Rent vs buy", "/rent-vs-buy-calculator/")],
        "partners": [("🤝", "Partner with us", "/partner-with-us/"), ("🏦", "Loan DSAs", "/partner-with-us/"), ("🛋️", "Interior designers", "/partner-with-us/"), ("🔧", "Service vendors", "/partner-with-us/")],
    }
    atabs = "".join(f'<button type="button" class="kh-atab{" is-on" if i == 0 else ""}" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-tab="{k}">For {k}</button>' for i, k in enumerate(aud))
    apanes = "".join(f'<div class="kh-apane kh-agrid" data-pane="{k}" role="tabpanel"{"" if i == 0 else " hidden"}>' + "".join(f'<a href="{u}"><span aria-hidden="true">{ic}</span>{t}</a>' for ic, t, u in v) + "</div>" for i, (k, v) in enumerate(aud.items()))

    def tiles(purpose, base):
        b = [("1", "1 BHK"), ("2", "2 BHK"), ("3", "3 BHK"), ("4", "4+ BHK")]
        return "".join(f'<a class="kh-tile" href="/search/?purpose={"sell" if purpose == "sale" else "rent"}&city={q}&bhk={k}"><b>{t}</b><span><i data-count="{purpose}:bhk:{k}">–</i> properties</span></a>' for k, t in b)
    budget = [("sale", "max", 5000000, "Under ₹50 L"), ("sale", "max", 10000000, "Under ₹1 Cr"), ("sale", "min", 10000000, "Above ₹1 Cr"), ("rent", "max", 20000, "Rent under ₹20K"), ("rent", "max", 40000, "Rent under ₹40K"), ("rent", "min", 40000, "Rent above ₹40K")]
    bt = "".join(f'<a class="kh-tile" href="/search/?purpose={"sell" if p == "sale" else "rent"}&city={q}&{k}={v}"><b>{t}</b><span><i data-count="{p}:{k}:{v}">–</i> properties</span></a>' for p, k, v, t in budget)
    loc_cards = "".join(f'''<article class="kh-loc"><h3>{l}</h3><p class="kh-loc-c">{c}, {state}</p>
            <div class="kh-loc-n"><div><span>For sale</span><b data-count="sale:loc:{quote(l)}">–</b></div><div><span>For rent</span><b data-count="rent:loc:{quote(l)}">–</b></div></div>
            <p class="kh-loc-l"><a href="/search/?purpose=sell&city={q}&q={quote(l)}">Buy in {l} ›</a><a href="/search/?purpose=rent&city={q}&q={quote(l)}">Rent in {l} ›</a></p></article>''' for l in locs)
    faq = [(f"How do I find a flat in {c} on Kakani Homes?", f"Use the search above: pick Buy or Rent, type a locality, and filter by budget, type, possession and BHK. You can also switch to the map view on the results page."),
           (f"Do you charge brokerage in {c}?", "No. Kakani Homes does not charge buyers, tenants or owners any brokerage or listing fee."),
           (f"Can I get a home loan for a property in {c}?", "Yes. Banks and housing finance companies lend for new and resale homes after checking the property. Check your eligibility in a minute with our tool."),
           ("Why do some properties say SAMPLE?", "Those are illustrations that show how the site works while real owner listings are added. They are not real and not available.")]
    val_form = f'''<form class="lead-form kh-val" id="kh-val" data-kind="property-valuation" novalidate>
            <div class="kh-vrow"><input name="name" placeholder="Your name" required maxlength="100" aria-label="Your name"><input name="phone" type="tel" inputmode="numeric" placeholder="Mobile number" required maxlength="13" aria-label="Mobile">
            <input name="note" placeholder="Locality and flat (e.g. 2 BHK, Baner)" maxlength="120" aria-label="Property"><input type="hidden" name="city" value="{c}"><input type="hidden" name="product" value="Price opinion request">
            <button class="btn btn-accent" type="submit">Get free price opinion</button></div>{HONEYPOT}{CONSENT_HTML}{FORM_NOTE}
            <p class="small-note">A free, informal opinion based on comparable listings; not a certified valuation.</p></form>'''
    main = f'''    <main class="khc" id="kh-city" data-city="{c}"><span id="kh-props" hidden></span>
      <section class="khc-hero"><div class="wrap">
        <p class="sy-crumbs"><a href="/">Home</a> › <a href="/cities/">Cities</a> › {c} Real Estate</p>
        <h1>{c} Real Estate</h1>
        <p class="khc-tag">Flats, houses and plots for sale and rent across {c}, {state}, straight from owners.</p>
        <ul class="khc-stats"><li><b data-count="all">–</b> properties listed</li><li><b>{len(locs)}</b> localities covered</li><li><b>0%</b> brokerage</li><li><b>Free</b> home loan help</li></ul>
        <div class="khc-search">
          <div class="kh-stabs" role="tablist" aria-label="Search type">
            <button type="button" class="kh-stab is-on" role="tab" aria-selected="true" data-tab="buy">Buy</button><button type="button" class="kh-stab" role="tab" aria-selected="false" data-tab="rent">Rent</button>
            <button type="button" class="kh-stab" role="tab" aria-selected="false" data-tab="val">Valuation</button><button type="button" class="kh-stab" role="tab" aria-selected="false" data-tab="list">List Property</button>
            <button type="button" class="kh-stab" role="tab" aria-selected="false" data-tab="loan">Home Loan</button></div>
          <div class="kh-spane" data-pane="buy"><form id="kh-sf" role="search"><input type="hidden" name="purpose" value="sell"><input type="hidden" name="min"><input type="hidden" name="max">
            <div class="kh-sbox"><span aria-hidden="true">🔍</span><input name="q" placeholder="Search locality in {c}, e.g. {locs[0]}" aria-label="Locality" list="kh-locs-{s}" maxlength="60"><datalist id="kh-locs-{s}">{"".join(f'<option value="{l}">' for l in locs)}</datalist><button class="btn btn-accent" type="submit">Search</button></div>
            <div class="kh-filters">
              <div class="kh-fdd"><button type="button" class="kh-fbtn" aria-expanded="false" id="kh-fb-budget">Budget</button><div class="kh-fpanel" hidden><p class="kh-fh">Budget</p><div id="kh-bpre" class="kh-chips"></div>
                <div class="kh-mm"><input type="number" placeholder="Min ₹" aria-label="Minimum budget" oninput="this.form.min.value=this.value"><input type="number" placeholder="Max ₹" aria-label="Maximum budget" oninput="this.form.max.value=this.value"></div></div></div>
              <div class="kh-fdd"><button type="button" class="kh-fbtn" aria-expanded="false" id="kh-fb-type">Property type</button><div class="kh-fpanel" hidden><div class="kh-ptoggle"><button type="button" class="is-on" data-grp="res">Residential</button><button type="button" data-grp="com">Commercial</button></div><div class="kh-ptypes">{ptypes}</div></div></div>
              <div class="kh-fdd"><button type="button" class="kh-fbtn" aria-expanded="false" id="kh-fb-bhk">BHK</button><div class="kh-fpanel" hidden><select name="bhk" aria-label="BHK"><option value="">Any BHK</option><option>1</option><option>2</option><option>3</option><option value="4">4+</option></select></div></div>
              <div class="kh-fdd"><button type="button" class="kh-fbtn" aria-expanded="false" id="kh-fb-age">Possession</button><div class="kh-fpanel" hidden><select name="age" aria-label="Possession"><option value="">Any</option><option value="ready">Ready to move</option><option value="uc">Under construction</option></select></div></div>
              <div class="kh-fdd"><button type="button" class="kh-fbtn" aria-expanded="false">Posted by</button><div class="kh-fpanel" hidden><p class="small-note">All listings are posted by owners. We do not list agents' or builders' inventory.</p></div></div>
              <button type="button" class="link-btn" id="kh-clear">Clear all</button></div></form></div>
          <div class="kh-spane" data-pane="val" hidden>{val_form}</div>
          <div class="kh-spane" data-pane="list" hidden><div class="kh-pane-cta"><p><b>Sell or rent out your property in {c}</b> without brokerage. Your number is never shown publicly.</p><a class="btn btn-accent" href="/post/">Post property FREE</a></div></div>
          <div class="kh-spane" data-pane="loan" hidden><div class="kh-pane-cta"><p><b>Know your home loan budget</b> before you shortlist. Takes a minute; no impact on your credit score.</p><a class="btn btn-accent" href="https://kakaniwealth.com/loans/check-eligibility/?type=home">Check eligibility</a></div></div>
        </div>
      </div></section>

      <section class="khc-sec"><div class="wrap"><h2 class="khc-h">Trending searches in {c}</h2><div class="kh-locs">{tr}</div></div></section>

      <section class="khc-sec khc-alt"><div class="wrap"><div class="khc-hrow"><h2 class="khc-h">Featured properties in {c}</h2><div><button type="button" class="kh-car-nav" data-dir="prev" aria-label="Previous">‹</button><button type="button" class="kh-car-nav" data-dir="next" aria-label="Next">›</button></div></div>
        <div class="kh-ftabs" id="kh-ftabs" aria-label="Filter by locality"></div><div class="kh-track" id="kh-track"><p class="small-note">Loading…</p></div>
        <p class="sy-sample-note"><b>Sample listings:</b> cards marked <span class="pr-sample">SAMPLE</span> are illustrations, not real properties.</p></div></section>

      <section class="khc-sec"><div class="wrap"><div class="khc-banner"><div><h2>Own a property in {c}?</h2><p>List it free and reach buyers and tenants directly. We confirm details with you before it goes live.</p></div><a class="btn" href="/post/">Post property FREE</a></div></div></section>

      <section class="khc-sec"><div class="wrap"><h2 class="khc-h">Everything you need, in one place</h2><div class="kh-atabs" role="tablist">{atabs}</div>{apanes}</div></section>

      <section class="khc-sec khc-alt"><div class="wrap"><h2 class="khc-h">Discover more in {c}</h2><div class="khc-disc">
        <div><div class="khc-dh"><h3>Properties for sale</h3><a href="/sale/property-for-sale-in-{s}/">View all (<span data-count="sale">–</span>) ›</a></div><div class="kh-tiles">{tiles("sale", "")}</div></div>
        <div><div class="khc-dh"><h3>Properties for rent</h3><a href="/rent/apartments-for-rent-in-{s}/">View all (<span data-count="rent">–</span>) ›</a></div><div class="kh-tiles">{tiles("rent", "")}</div></div>
        <div><div class="khc-dh"><h3>By budget</h3><a href="/search/?city={q}">View all ›</a></div><div class="kh-tiles">{bt}</div></div></div></div></section>

      <section class="khc-sec"><div class="wrap"><h2 class="khc-h">Top localities in {c}</h2><div class="kh-locgrid">{loc_cards}</div></div></section>

      <section class="khc-sec khc-alt"><div class="wrap khc-about"><div><h2 class="khc-h">About {c} real estate</h2><p>{blurb}</p>
        <p>Before you buy, check the title documents and, for under-construction homes, the project's RERA registration on the state portal. Before you rent, agree the deposit in writing, register the leave and licence agreement and complete police verification.</p></div>
        <div><h2 class="khc-h">Questions</h2><div class="faq">{"".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a, b in faq)}</div></div></div></section>
    </main>'''
    return main, faq, state
