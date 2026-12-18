"""Kakani Homes city landing pages (/<city>-real-estate/), laid out like a modern property-portal city page.
Every number is counted live from listings on the site. No ratings, reviews, sales or price indices are invented."""
from urllib.parse import quote
import homes_extra as X
from products import CONSENT_HTML, HONEYPOT, FORM_NOTE

TYPES_RES = ["Flat / apartment", "Independent house / villa", "Builder floor", "Plot / land"]
TYPES_COM = ["Shop / showroom", "Office space", "Warehouse / godown"]
slug = X.slug
CITY_ICON = {"Mumbai": "🌉", "Thane": "🏞️", "Navi Mumbai": "🏙️", "Pune": "🏯", "Ahilyanagar": "🏰", "Nashik": "🍇", "Bengaluru": "🌳", "Hyderabad": "🕌"}


def url(c):
    return f"/{slug(c)}-real-estate/"


def page_html(c):
    state, blurb, locs = X.CITY[c]
    s, q = slug(c), quote(c)
    city_opts = "".join(f'<option value="{slug(x)}"{" selected" if x == c else ""}>{x}</option>' for x in X.CITY)
    ptypes = "".join(f'<label data-grp="res"><input type="checkbox" value="{t}"> {t}</label>' for t in TYPES_RES) + \
             "".join(f'<label data-grp="com" hidden><input type="checkbox" value="{t}"> {t}</label>' for t in TYPES_COM)
    trending = [(f"Flats for sale in {l}", f"/search/?purpose=sell&city={q}&q={quote(l)}") for l in locs[:5]] + \
               [(f"2 BHK for rent in {c}", f"/search/?purpose=rent&city={q}&bhk=2"), (f"Ready to move in {c}", f"/search/?purpose=sell&city={q}&age=ready"),
                (f"Furnished flats in {c}", f"/search/?purpose=rent&city={q}&furnish=Furnished")]
    tr = "".join(f'<a href="{u}">{t}</a>' for t, u in trending)

    aud = {
        "Buyers / Owners": [("🏦", "Home Loan", "https://kakaniwealth.com/loans/home-loan/"), ("🛋️", "Home Interior Design", "/interiors/"), ("🧾", "Valuation", "#kh-val-tab"),
                            ("💰", "Affordability Calculator", "/affordability-calculator/"), ("🔑", "Property Management", "/manage/"), ("📢", "Sell or Rent Property", "/post/")],
        "Tenants": [("🏠", "Flats for Rent", f"/rent/apartments-for-rent-in-{s}/"), ("🛋️", "Furnished Homes", f"/search/?purpose=rent&city={q}&furnish=Furnished"), ("📝", "Post Requirement", "/requirement/"),
                    ("📄", "Rent Agreement Help", "/manage/#mg-form"), ("👮", "Tenant Verification", "/manage/#mg-form"), ("⚖️", "Rent vs Buy", "/rent-vs-buy-calculator/")],
        "Partners": [("🤝", "Channel Partners", "/partner-with-us/"), ("🏦", "Loan DSAs", "/partner-with-us/"), ("🎨", "Interior Designers", "/partner-with-us/"), ("🔧", "Service Vendors", "/partner-with-us/")],
        "Builders & Banks": [("📜", "RERA Check Guide", "/rera-check/"), ("🏢", "Loan Against Property", "https://kakaniwealth.com/loans/loan-against-property/"), ("🔁", "Balance Transfer", "https://kakaniwealth.com/loans/home-loan-balance-transfer/"), ("✉️", "Talk to Us", "/partner-with-us/")],
    }
    atabs = "".join(f'<button type="button" class="kh-atab{" is-on" if i == 0 else ""}" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-tab="a{i}">For {k}</button>' for i, k in enumerate(aud))
    apanes = "".join(f'<div class="kh-apane sy-ico-row" data-pane="a{i}" role="tabpanel"{"" if i == 0 else " hidden"}>' + "".join(f'<a href="{u}"><span aria-hidden="true">{ic}</span>{t}</a>' for ic, t, u in v) + "</div>" for i, v in enumerate(aud.values()))

    acc = [("Properties for Sale", [(f"{b} BHK flats for sale", f"/search/?purpose=sell&city={q}&bhk={b}", f"sale:bhk:{b}") for b in "123"] + [("Villas and houses", f"/sale/villas-for-sale-in-{s}/", None), ("Plots", f"/search/?purpose=sell&city={q}&type=Plot+%2F+land", None)]),
           ("Properties for Rent", [(f"{b} BHK flats for rent", f"/search/?purpose=rent&city={q}&bhk={b}", f"rent:bhk:{b}") for b in "123"] + [("Furnished homes", f"/search/?purpose=rent&city={q}&furnish=Furnished", None), ("Shops and offices", f"/search/?purpose=rent&city={q}&type=Shop+%2F+showroom", None)]),
           ("By Budget", [("Under ₹50 lakh", f"/search/?purpose=sell&city={q}&max=5000000", "sale:max:5000000"), ("₹50 lakh – ₹1 crore", f"/search/?purpose=sell&city={q}&min=5000000&max=10000000", None),
                          ("Above ₹1 crore", f"/search/?purpose=sell&city={q}&min=10000000", "sale:min:10000000"), ("Rent under ₹30K", f"/search/?purpose=rent&city={q}&max=30000", "rent:max:30000")])]
    acc_html = "".join(f'<details class="sy-acc"{" open" if i == 0 else ""}><summary>{h}</summary><ul>' + "".join(f'<li><a href="{u}">{t}{f" <i data-count={chr(34)}{k}{chr(34)}>–</i>" if k else ""}</a></li>' for t, u, k in items) + "</ul></details>" for i, (h, items) in enumerate(acc))
    tiles = [("Ready to Move", f"Homes in {c}", f"/search/?purpose=sell&city={q}&age=ready", "sale:ready", "linear-gradient(160deg,#1e293b,#0f766e)", "🏙️"),
             ("Under Construction", f"Homes in {c}", f"/search/?purpose=sell&city={q}&age=uc", "sale:uc", "linear-gradient(160deg,#1e3a8a,#0ea5e9)", "🏗️"),
             ("Above ₹2 Cr", f"Luxury homes in {c}", f"/search/?purpose=sell&city={q}&min=20000000", "sale:min:20000000", "linear-gradient(160deg,#3f3f46,#a16207)", "🛋️")]
    tiles_html = "".join(f'<a class="sy-tall" href="{u}" style="background:{bg}"><span class="sy-tall-ico" aria-hidden="true">{ic}</span><b><i data-count="{k}">–</i> homes</b><strong>{t}</strong><em>{sub}</em></a>' for t, sub, u, k, bg, ic in tiles)

    loc_cards = "".join(f'''<article class="sy-loc" data-loc="{l}"><div class="sy-loc-h"><h3>{l}</h3><span>{c}</span></div>
            <div class="sy-loc-stats"><a href="/search/?purpose=sell&city={q}&q={quote(l)}"><span aria-hidden="true">🏠</span><b data-count="sale:loc:{quote(l)}">–</b>Properties<br>for Sale</a>
              <a href="/search/?purpose=rent&city={q}&q={quote(l)}"><span aria-hidden="true">🔑</span><b data-count="rent:loc:{quote(l)}">–</b>Properties<br>for Rent</a></div>
            <div class="sy-loc-btns"><a class="sy-btn-dark" href="/search/?purpose=sell&city={q}&q={quote(l)}">📈 Homes for Sale</a><a class="sy-btn-yellow" href="/search/?city={q}&q={quote(l)}&view=map">Locality Map →</a></div></article>''' for l in locs)

    cities = "".join(f'<a class="sy-cityt" href="{url(x)}"><span aria-hidden="true">{CITY_ICON[x]}</span><b>{x}</b></a>' for x in X.CITY if x != c)
    faq = [(f"How do I find a flat in {c} on Kakani Homes?", "Use the search at the top: pick Buy or Rent, type a locality, and filter by budget, type, possession and BHK. The results page also has a map view."),
           (f"Do you charge brokerage in {c}?", "No. Kakani Homes does not charge buyers, tenants or owners any brokerage or listing fee."),
           (f"Can I get a home loan for a property in {c}?", "Yes. Banks and housing finance companies lend for new and resale homes after checking the property. Check your eligibility in a minute."),
           ("Why do some properties say SAMPLE?", "Those are illustrations that show how the site works while real owner listings are added. They are not real and not available.")]
    val_form = f'''<form class="lead-form kh-val" id="kh-val" data-kind="property-valuation" novalidate>
            <div class="kh-vrow"><input name="name" placeholder="Your name" required maxlength="100" aria-label="Your name"><input name="phone" type="tel" inputmode="numeric" placeholder="Mobile number" required maxlength="13" aria-label="Mobile">
            <input name="note" placeholder="Locality and flat (e.g. 2 BHK, {locs[0]})" maxlength="120" aria-label="Property"><input type="hidden" name="city" value="{c}"><input type="hidden" name="product" value="Price opinion request">
            <button class="btn sy-btn-yellow" type="submit">Get free price opinion</button></div>{HONEYPOT}{CONSENT_HTML}{FORM_NOTE}
            <p class="small-note">A free, informal opinion based on comparable listings; not a certified valuation.</p></form>'''
    alert_form = f'''<form class="lead-form sy-alert" data-kind="property-alerts" novalidate>
            <div class="sy-alert-row"><input name="name" placeholder="Your name" required maxlength="100" aria-label="Your name"><input name="phone" type="tel" inputmode="numeric" placeholder="Enter mobile number" required maxlength="13" aria-label="Mobile number">
            <input type="hidden" name="city" value="{c}"><input type="hidden" name="product" value="New listing alerts on WhatsApp"><button class="btn sy-btn-yellow" type="submit">Get alerts</button></div>
            {HONEYPOT}{CONSENT_HTML}</form>'''
    main = f'''    <main class="sy" id="kh-city" data-city="{c}"><span id="kh-props" hidden></span>
      <section class="sy-hero"><div class="wrap">
        <p class="sy-badge"><span>✔</span> 0% brokerage <i>•</i> Homes direct from owners</p>
        <h1>{c} Real Estate</h1>
        <p class="sy-tag">From search to keys, we've got you covered <i>•</i> <b><span data-count="all">–</span> properties listed</b></p>
        <div class="sy-sw">
          <div class="sy-stabs" role="tablist" aria-label="Search type">
            <button type="button" class="kh-stab is-on" role="tab" aria-selected="true" data-tab="buy">🏠 Buy</button><button type="button" class="kh-stab" role="tab" aria-selected="false" data-tab="rent">🏷️ Rent</button>
            <button type="button" class="kh-stab" role="tab" aria-selected="false" data-tab="val" id="kh-val-tab">📊 Valuation<sup>FREE</sup></button><button type="button" class="kh-stab" role="tab" aria-selected="false" data-tab="list">📢 List Property<sup>FREE</sup></button>
            <button type="button" class="kh-stab" role="tab" aria-selected="false" data-tab="loan">🏦 Home Loan</button></div>
          <div class="kh-spane sy-spane" data-pane="buy"><form id="kh-sf" role="search"><input type="hidden" name="purpose" value="sell"><input type="hidden" name="min"><input type="hidden" name="max">
            <div class="sy-sbar"><select class="sy-city" aria-label="City" onchange="location.href='/'+this.value+'-real-estate/'">{city_opts}</select>
              <span class="sy-sicon" aria-hidden="true">🔍</span><input name="q" placeholder='Search by "Locality", e.g. {locs[0]}' aria-label="Locality" list="kh-locs-{s}" maxlength="60"><datalist id="kh-locs-{s}">{"".join(f'<option value="{l}">' for l in locs)}</datalist>
              <button class="btn sy-btn-yellow" type="submit">Search</button></div>
            <div class="kh-filters">
              <div class="kh-fdd"><button type="button" class="kh-fbtn" aria-expanded="false" id="kh-fb-budget">Budget</button><div class="kh-fpanel" hidden><p class="kh-fh">Budget</p><div id="kh-bpre" class="kh-chips"></div>
                <div class="kh-mm"><input type="number" placeholder="Min ₹" aria-label="Minimum budget" oninput="this.form.min.value=this.value"><input type="number" placeholder="Max ₹" aria-label="Maximum budget" oninput="this.form.max.value=this.value"></div></div></div>
              <div class="kh-fdd"><button type="button" class="kh-fbtn" aria-expanded="false" id="kh-fb-type">Property type</button><div class="kh-fpanel" hidden><div class="kh-ptoggle"><button type="button" class="is-on" data-grp="res">Residential</button><button type="button" data-grp="com">Commercial</button></div><div class="kh-ptypes">{ptypes}</div></div></div>
              <div class="kh-fdd"><button type="button" class="kh-fbtn" aria-expanded="false" id="kh-fb-bhk">BHK</button><div class="kh-fpanel" hidden><select name="bhk" aria-label="BHK"><option value="">Any BHK</option><option>1</option><option>2</option><option>3</option><option value="4">4+</option></select></div></div>
              <div class="kh-fdd"><button type="button" class="kh-fbtn" aria-expanded="false" id="kh-fb-age">Possession</button><div class="kh-fpanel" hidden><select name="age" aria-label="Possession"><option value="">Any</option><option value="ready">Ready to move</option><option value="uc">Under construction</option></select></div></div>
              <div class="kh-fdd"><button type="button" class="kh-fbtn" aria-expanded="false">Posted by</button><div class="kh-fpanel" hidden><p class="small-note">All listings are posted by owners. We do not list agents' or builders' inventory.</p></div></div>
              <button type="button" class="link-btn" id="kh-clear">Clear all</button></div></form></div>
          <div class="kh-spane sy-spane" data-pane="val" hidden>{val_form}</div>
          <div class="kh-spane sy-spane" data-pane="list" hidden><div class="kh-pane-cta"><p><b>Sell or rent out your property in {c}</b> without brokerage. Your number is never shown publicly.</p><a class="btn sy-btn-yellow" href="/post/">Post property FREE</a></div></div>
          <div class="kh-spane sy-spane" data-pane="loan" hidden><div class="kh-pane-cta"><p><b>Know your home loan budget</b> before you shortlist. Takes a minute; no impact on your credit score.</p><a class="btn sy-btn-yellow" href="https://kakaniwealth.com/loans/check-eligibility/?type=home">Check eligibility</a></div></div>
        </div>
        <p class="sy-trend">Trending: {tr}</p>
      </div></section>

      <div class="wrap sy-stack">
      <section class="sy-box sy-welcome"><h2 id="sy-wh">Welcome!</h2><div class="sy-wgrid">
        <article class="sy-wc sy-wc1"><h3>✨ Property Recommendations</h3><div class="sy-wbody" id="sy-rec"><p class="sy-wempty">Search or shortlist a few homes and we'll suggest similar ones here.</p></div><a class="sy-wfoot" id="sy-rec-link" href="/search/?city={q}">Show Recommendations →</a></article>
        <article class="sy-wc sy-wc2"><h3>🆚 Compare Properties</h3><div class="sy-wbody" id="sy-cmp"><p class="sy-wbig">Compare side by side</p><p class="sy-wempty">Tap <b>+ Compare</b> on up to 3 properties to compare price, area and features.</p><p><span class="sy-pill">Price</span> <span class="sy-pill">Area</span> <span class="sy-pill">Location</span></p></div><a class="sy-wfoot" href="/compare/">Compare Properties →</a></article>
        <article class="sy-wc sy-wc3"><h3>🔎 Continue Your Last Search</h3><div class="sy-wbody" id="sy-last"><p class="sy-wempty">Your last search will appear here.</p></div><p class="sy-wsub">Add prominent localities of <b>{c}</b></p><div class="sy-addloc">{"".join(f'<a href="/search/?purpose=sell&city={q}&q={quote(l)}">{l} <span>+</span></a>' for l in locs[:4])}</div><a class="sy-wfoot" id="sy-last-link" href="/search/?city={q}">Continue Search →</a></article>
        <article class="sy-wc sy-wc4"><h3>♡ Your Shortlist</h3><div class="sy-wbody" id="sy-short"><p class="sy-wempty">Tap ♡ on any property to save it here, on every device once you log in.</p></div><a class="sy-wfoot" href="/shortlist/">View Shortlist →</a></article>
      </div></section>

      <section class="sy-box"><div class="khc-hrow"><div><h2>Featured Properties in {c}</h2><p class="sy-sub">Homes listed directly by owners in {c}. Use the localities below to narrow it down.</p></div><div class="sy-arrows"><button type="button" class="kh-car-nav" data-dir="prev" aria-label="Previous">‹</button><button type="button" class="kh-car-nav" data-dir="next" aria-label="Next">›</button></div></div>
        <div class="kh-ftabs" id="kh-ftabs" aria-label="Filter by locality"></div><div class="kh-track" id="kh-track"><p class="small-note">Loading…</p></div>
        <p class="sy-sample-note"><b>Sample listings:</b> cards marked <span class="pr-sample">SAMPLE</span> are illustrations, not real properties.</p></section>

      <section class="sy-box"><h2>Everything you Need at One Place</h2><div class="kh-atabs sy-atabs" role="tablist">{atabs}</div><div class="sy-ico-box">{apanes}</div></section>

      <section class="sy-box"><h2>Discover More Real Estate Options in {c}</h2><div class="sy-disc"><div class="sy-accs">{acc_html}</div>{tiles_html}</div></section>

      <section class="sy-box"><h2>Top Localities in {c}</h2><p class="sy-sub">Popular localities in {c}, with the number of homes listed for sale and rent on Kakani Homes.</p>
        <div class="kh-ftabs sy-loctabs" id="sy-loctabs"><button type="button" class="is-on" data-sort="all">All Localities</button><button type="button" data-sort="sale">Most Homes for Sale</button><button type="button" data-sort="rent">Most Homes for Rent</button></div>
        <div class="sy-locs" id="sy-locs">{loc_cards}</div></section>

      <section class="sy-box"><h2>Explore Real Estate in Popular Indian Cities</h2><p class="sy-sub">Looking beyond {c}? See homes and localities in other cities.</p><div class="sy-cities">{cities}</div></section>

      <!--KH_APP--><section class="sy-box sy-pocket"><div><h2>New homes in {c}, on WhatsApp</h2><p>Spend less time searching. Get new owner listings in {c} on WhatsApp. <b>Free.</b></p>{alert_form}
        <p class="small-note">Or scan to chat with us on WhatsApp.</p></div><div class="sy-qr"><img src="/assets/wa-qr.svg" alt="QR code to chat with Kakani Homes on WhatsApp" width="150" height="150" loading="lazy"><span>Scan with your phone camera</span></div></section>

      <section class="sy-box"><div class="khc-about"><div><h2>About {c} Real Estate</h2><p>{blurb}</p>
        <p>Before you buy, check the title documents and, for under-construction homes, the project's RERA registration on the state portal. Before you rent, agree the deposit in writing, register the leave and licence agreement and complete police verification.</p></div>
        <div><h2>Questions</h2><div class="faq">{"".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a, b in faq)}</div></div></div></section>
      </div>
    </main>'''
    return main, faq, state
