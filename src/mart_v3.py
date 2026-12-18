"""KakaniMart v3: detailed Moglix-style layout (own code, own wording, no third-party brands, no ratings or made-up claims).
Overrides the header, footer, product card and home page of mart.py, adds grouped Popular searches and an account page.
Usage: python3 mart_v3.py /home/claude/kakani-mart"""
import html
import json
import mart as M
import mart_data as D

e = html.escape
SITE, WA, PHONE, EMAIL = M.SITE, M.WA, M.PHONE, M.EMAIL
P = M.PRODUCTS
_H0, _F0 = M.header, M.footer

# ------------------------------------------------------------------ icons (inline SVG, red like the reference)
def ico(name, size=40):
    paths = {
        "wallet": '<path d="M6 14h30a4 4 0 0 1 4 4v18a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4V16"/><path d="M4 16a4 4 0 0 1 4-4h22l-4-6-16 8"/><rect x="28" y="23" width="14" height="8" rx="3"/><circle cx="33" cy="27" r="1.6" fill="currentColor"/>',
        "truck": '<rect x="3" y="10" width="24" height="20" rx="2"/><path d="M27 16h8l6 7v7H27z"/><circle cx="11" cy="33" r="4" fill="#fff"/><circle cx="34" cy="33" r="4" fill="#fff"/><path d="M8 16h10M8 21h7"/>',
        "card": '<rect x="3" y="9" width="34" height="24" rx="3"/><path d="M3 16h34M9 25h8"/><path d="M36 22l8 3v6c0 5-3.5 8-8 10-4.5-2-8-5-8-10v-6z" fill="#fff"/><path d="m32.5 31 2.5 2.5 4.5-5"/>',
        "shield": '<path d="M28 4l12 4v9c0 8-5 13-12 16-7-3-12-8-12-16V8z"/><path d="m23 18 4 4 7-8"/><path d="M4 34c4-1 8-1 11 1l8 4c2 1 4 0 4-2s-2-3-4-3h-5M4 44l14 0 14-6"/>',
        "headset": '<path d="M8 28v-6a16 16 0 0 1 32 0v6"/><rect x="5" y="26" width="8" height="12" rx="3"/><rect x="35" y="26" width="8" height="12" rx="3"/><path d="M39 38c0 4-4 6-9 6h-4"/>',
        "user": '<circle cx="24" cy="24" r="20"/><circle cx="24" cy="19" r="7"/><path d="M11 37c3-6 8-8 13-8s10 2 13 8"/>',
        "track": '<path d="M5 12h22v18H5z"/><path d="M27 18h8l6 6v6H27"/><circle cx="12" cy="33" r="4" fill="#fff"/><circle cx="34" cy="33" r="4" fill="#fff"/><circle cx="12" cy="9" r="5" fill="#2563eb" stroke="#2563eb"/>',
        "cart": '<path d="M4 6h6l5 24h22l5-16H13"/><circle cx="18" cy="38" r="3"/><circle cx="34" cy="38" r="3"/>',
        "pin": '<path d="M24 44s14-13 14-24a14 14 0 0 0-28 0c0 11 14 24 14 24z"/><circle cx="24" cy="20" r="5" fill="#fff"/>',
        "heart": '<path d="M24 41S6 30 6 17a9 9 0 0 1 18-3 9 9 0 0 1 18 3c0 13-18 24-18 24z"/>',
    }
    return f'<svg class="ico ico-{name}" width="{size}" height="{size}" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[name]}</svg>'


# ------------------------------------------------------------------ header
def header():
    strip = "".join(f'<a class="km-cs" href="/{c}/"><span class="km-cs-i" style="background:{col}">{ic}</span><span>{e(n)}</span></a>' for c, n, ic, col, _ in D.CATS)
    cats = "".join(f'<li><a href="/{c}/"><span class="km-mi">{ic}</span> {e(n)}</a><div class="km-fly"><b>{e(n)}</b>' +
                   "".join(f'<a href="/{c}/{s}/">{e(sn)}</a>' for s, sn, _ in subs) + f'<a class="km-all" href="/{c}/">View all ›</a></div></li>'
                   for c, n, ic, col, subs in D.CATS)
    more = [("/sell/", "🏪", f"Become a {SITE} supplier"), ("/bulk-order/", "📋", "Bulk enquiry / RFQ"), ("/best-deals/", "🏷️", "Best deals"),
            ("/industry/", "🏭", "Industry store"), ("/popular-searches/", "🔎", "Popular searches"), ("/buying-guide/", "📘", "Buying guide"),
            ("/help/", "❓", "Help and FAQs"), ("/contact/", "☎️", "Contact us")]
    morei = "".join(f'<a href="{u}"><span>{i}</span>{t}</a>' for u, i, t in more)
    acct = [("/account/#profile", "user", "My Profile"), ("/account/#quotes", "card", "My Quotes"), ("/account/#rfq", "wallet", "My RFQs"),
            ("/account/#business", "shield", "My Business Details"), ("/account/#wishlist", "heart", "My Wishlist"), ("/account/#address", "pin", "My Address"),
            ("/sell/", "headset", "Supplier Support")]
    acct_h = "".join(f'<a href="{u}">{ico(i, 22)}<span>{t}</span></a>' for u, i, t in acct)
    return f'''<header class="km-head km3">
  <div class="km-top"><div class="km-wrap"><a class="km-become" href="/sell/">🏪 Become a {SITE} Supplier</a>
    <span class="km-top-r"><a href="/bulk-order/">Bulk Enquiry</a><a href="/industry/">Industry Store</a><a href="/help/">Help</a><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp {PHONE}</a></span></div></div>
  <div class="km-main"><div class="km-wrap">
    <div class="km-allcats km-ham"><button type="button" class="km-allbtn" aria-label="All categories" aria-haspopup="true">☰</button><ul class="km-menu">{cats}</ul></div>
    <a class="km-logo" href="/" aria-label="{SITE} home">{M.LOGO}</a>
    <button type="button" class="km-loc" data-pin-open>{ico("pin", 22)}<span><b data-pin-status>Location not set</b><em>Select delivery location ›</em></span></button>
    <form class="km-search" action="/search/" role="search"><input name="q" type="search" placeholder="Search product, category or type…" aria-label="Search products" autocomplete="off" /><button type="submit" aria-label="Search"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></button><div class="km-sugg" hidden></div></form>
    <div class="km-login"><a class="km-loginbtn" href="/account/">{ico("user", 28)}<span>Login Now</span></a>
      <div class="km-ldd"><div class="km-ldd-h"><span>New customer?</span><a href="/account/#signup">Sign-Up</a></div>{acct_h}</div></div>
    <a class="km-hl" href="/track-quote/">{ico("track", 30)}<span>Track Order</span></a>
    <a class="km-hl km-cart-l" href="/cart/"><span class="km-ci-w">{ico("cart", 30)}<b class="km-cc" hidden>0</b></span><span>Cart</span></a>
    <span class="km-dots3"><button type="button" class="km-dotsbtn" aria-label="More options" aria-haspopup="true" aria-expanded="false">⋮</button><div class="km-more" hidden>{morei}</div></span>
  </div></div>
  <nav class="km-strip" aria-label="Categories"><div class="km-wrap">{strip}</div></nav>
</header>
{_H0().split("</header>", 1)[1]}'''


# ------------------------------------------------------------------ cards
def card(p):
    specs = " · ".join(list(p["specs"].values())[:2])
    return f'''<article class="km-card" data-id="{p["id"]}" data-price="{p["price"]}" data-sub="{p["sub"]}">
<button type="button" class="km-wish" data-wish="{p["id"]}" aria-label="Add {e(p["name"])} to wishlist">♡</button>
<a class="km-img km-pod" href="/p/{p["slug"]}/" style="--c:{p["col"]}" aria-label="{e(p["name"])}"><span>{p["icon"]}</span><em>SAMPLE</em></a>
<div class="km-cb"><a class="km-cn" href="/p/{p["slug"]}/">{e(p["name"])}</a><small>{e(specs)}</small>
<div class="km-pr"><b>{M.money(p["price"])}</b></div><div class="km-mrp"><s>{M.money(p["mrp"])}</s> <i>{p["off"]}% OFF</i></div>
<button class="km-btn km-add" type="button" data-add="{p["id"]}">Add to quote cart</button></div></article>'''


def row(items, rid):
    return f'<div class="km-carousel"><button type="button" class="km-arr km-prev" data-scroll="{rid}" data-dir="-1" aria-label="Previous">‹</button><div class="km-row" id="{rid}">{"".join(card(p) for p in items)}</div><button type="button" class="km-arr km-next" data-scroll="{rid}" data-dir="1" aria-label="Next">›</button></div>'


# ------------------------------------------------------------------ popular searches (grouped, like the reference)
def pop_groups():
    g = []
    for c, n, ic, col, subs in D.CATS:
        terms = []
        for s, sn, bases in subs:
            terms.append((sn, f"/{c}/{s}/", None))
            for b in bases:
                terms.append((b[0] + "s" if not b[0].endswith("s") else b[0], f"/s/{D.slug(b[0])}/", b[0]))
        g.append((n, terms))
    return g


def pop_html(limit=None):
    out = ""
    for n, terms in pop_groups():
        t = terms[:limit] if limit else terms
        out += f'<div class="km-pg"><h3>{e(n)}:</h3><p>' + " | ".join(f'<a href="{u}">{e(x)}</a>' for x, u, _ in t) + "</p></div>"
    return f'<div class="km-pgs">{out}</div>'


def base_pages():
    done = set()
    for n, terms in pop_groups():
        for label, url, base in terms:
            if not base or base in done or f"s/{D.slug(base)}/index.html" in M.WRITTEN:
                continue
            done.add(base)
            its = [p for p in P if p["base"] == base]
            sub = its[0]
            others = [p for p in P if p["sub"] == sub["sub"] and p["base"] != base][:8]
            M.listing(f"s/{D.slug(base)}/index.html", f"{label}: Buy {label} Online for Business | {SITE}", label,
                      f"Buy {label.lower()} for business. Compare sizes and ratings, add to the quote cart and get one written quote with GST invoice and delivery across India.",
                      its + others, [(sub["catName"], f"/{sub['cat']}/"), (label, None)], [],
                      f"<h2>Buying {e(label.lower())} on {SITE}</h2><p>Pick the size or rating you need, add it to the quote cart and tell us the quantity and delivery pincode. We confirm brand options, price, GST and delivery in writing before you pay.</p><p>See all <a href=\"/{sub['cat']}/{sub['sub']}/\">{e(sub['subName'].lower())}</a> or <a href=\"/popular-searches/\">popular searches</a>.</p>")


# ------------------------------------------------------------------ footer (trust strip with red icons + grouped popular searches)
def footer():
    trust = [("wallet", "Great Value", "Compare options from several suppliers and get <b>one quote</b> for all your items."),
             ("truck", "Nationwide Delivery", "We deliver <b>across India</b>; time and charges are confirmed in your quote."),
             ("card", "Pay After Quote", "<b>No payment on this site.</b> Pay only after you accept a written quote."),
             ("shield", "Buyer Protection", "Brand, price, GST and terms <b>in writing</b> before you pay."),
             ("headset", "Help Desk", f'<a class="km-wa-l" href="https://wa.me/{WA}" target="_blank" rel="noopener">💬 WhatsApp Chat</a>')]
    tr = "".join(f'<div class="km-tr">{ico(i, 46)}<b>{t}</b><p>{d}</p></div>' for i, t, d in trust)
    base = _F0()
    rest = base.split("</section>", 1)[1]
    return f'<section class="km-trust km3t"><div class="km-wrap">{tr}</div></section>{rest}'


# ------------------------------------------------------------------ home
CITIES = ["Delhi-NCR", "Mumbai", "Bengaluru", "Pune", "Hyderabad", "Chennai", "Kolkata", "Ahmedabad", "Jaipur", "Lucknow", "Indore", "Chandigarh", "Surat", "Vadodara", "Coimbatore", "Ahilyanagar"]


def maxoff(cat):
    return max(p["off"] for p in P if p["cat"] == cat)


def home():
    slides = [("pumps", "Reliable Water Pumping", "Submersible and monoblock pumps, motors and pressure boosters", "linear-gradient(115deg,#0b4fa8,#2f80ed 55%,#7cc4ff)", "💧", "Pumps"),
              ("power-tools", "Power Tools for Every Job", "Drills, grinders, saws and blowers for site and workshop", "linear-gradient(115deg,#7a1010,#d9232d 60%,#ff7a59)", "🛠️", "Power Tools"),
              ("safety", "Safety First, Every Shift", "Helmets, shoes, gloves, masks and jackets for your whole team", "linear-gradient(115deg,#14532d,#16a34a 60%,#86efac)", "🦺", "Safety"),
              ("electricals", "Wires, MCBs and LED Lighting", "Everything for panels, wiring and lighting projects", "linear-gradient(115deg,#3b0764,#7c3aed 60%,#c4b5fd)", "💡", "Electricals"),
              ("packaging", "Pack and Ship Smarter", "Boxes, tapes, stretch film and bubble wrap in bulk packs", "linear-gradient(115deg,#78350f,#d97706 60%,#fde68a)", "📦", "Packaging")]
    sl = "".join(f'''<div class="km-slide3" style="background:{bg}"><div class="km-s-txt"><small>{SITE} picks</small><h2>{h}</h2><p>{t}</p><a class="km-shop" href="/{c}/">SHOP NOW <span>➜</span></a></div>
<div class="km-s-art"><div class="km-s-pod"><span>{ic}</span></div><div class="km-s-off"><small>UP TO</small><b>{maxoff(c)}%</b><em>OFF</em><i>sample prices</i></div></div></div>''' for c, h, t, bg, ic, _ in slides)
    tabs = "".join(f'<button type="button" class="km-stab" data-slide="{i}"><b>{e(lbl.upper())}</b><span>Up to {maxoff(c)}% off*</span></button>' for i, (c, h, t, bg, ic, lbl) in enumerate(slides))
    promos = [("/bulk-order/", "linear-gradient(120deg,#ecfdf5,#bbf7d0)", "📦", "Bulk Deals", "Pack-of-5 and carton prices on request", "SHOP NOW"),
              ("/electricals/wires/", "linear-gradient(120deg,#14532d,#3f6212)", "🧵", "Quality Wires", "House wire and armoured cable by the coil", "EXPLORE"),
              ("/power-tools/", "linear-gradient(120deg,#111827,#3f3f46)", "🔩", "Power Tool Week", f"Up to {maxoff('power-tools')}% off* on drills and grinders", "SHOP NOW"),
              ("/bulk-order/", "linear-gradient(120deg,#fff1f2,#ffe4e6)", "🧾", "Bulk Orders?", "Get custom quotes for 10 or 10,000 items", "RAISE AN RFQ")]
    pr = "".join(f'<a class="km-promo" href="{u}" style="background:{bg}"><span class="km-pi">{i}</span><span class="km-pt"><b>{t}</b><small>{d}</small><em>{c} ➜</em></span></a>' for u, bg, i, t, d, c in promos)
    subs_all = [(c, n, s, sn, col, ic) for c, n, ic, col, subs in D.CATS for s, sn, _ in subs]
    cnt = {}
    for p in P:
        cnt[p["sub"]] = cnt.get(p["sub"], 0) + 1
    start = {}
    for p in P:
        start[p["sub"]] = min(start.get(p["sub"], 10 ** 9), p["price"])
    rel_tiles = "".join(f'<a class="km-subt" href="/{c}/{s}/" data-subtile="{s}"><span class="km-pod km-pod-s" style="--c:{col}"><span>{ic}</span><i>▤ {cnt.get(s, 0)}</i></span><b>{e(sn)}</b></a>' for c, n, s, sn, col, ic in subs_all[:10])
    city_t = "".join(f'<button type="button" class="km-city" data-city="{e(x)}">{e(x)}</button>' for x in CITIES)
    city_tiles = "".join(f'<a class="km-ctile" href="/{c}/{s}/"><span class="km-pod" style="--c:{col}"><span>{ic}</span></span><b>{e(sn)}</b><em>Starting from {M.money(start[s])}*</em></a>' for c, n, s, sn, col, ic in subs_all[::4][:9])
    best = sorted(P, key=lambda p: (-p["off"], p["id"]))[::3][:14]
    cards3 = [("/sell/", "linear-gradient(120deg,#eff6ff,#dbeafe)", "🤝", "Supplier Central", "Manufacturers and dealers: list your catalogue and receive business enquiries.", "Become a supplier"),
              ("/industry/", "linear-gradient(120deg,#eef2ff,#e0e7ff)", "🏭", f"{SITE} Industry Store", "Supplies picked for factories, sites, hospitals, hotels, offices and farms.", "Explore store"),
              ("/track-quote/", "linear-gradient(120deg,#fff1f2,#ffe4e6)", "🚚", "Track Order", "Check the status of your quote or order with your reference number.", "TRACK NOW")]
    c3 = "".join(f'<a class="km-c3" href="{u}" style="background:{bg}"><span class="km-c3t"><b>{t}</b><small>{d}</small><em>{b}</em></span><span class="km-c3i">{i}</span></a>' for u, bg, i, t, d, b in cards3)
    csecs = ""
    for c, n, ic, col, subs in [x for x in D.CATS if x[0] in ("electricals", "power-tools", "safety", "pumps", "office", "material-handling")]:
        rel = "".join(f'<a class="km-chip" href="/s/{D.slug(b[0])}/">{e(b[0])}</a>' for _, _, bases in subs for b in bases)
        tiles = "".join(f'<a class="km-cat4" href="/{c}/{s}/"><span class="km-pod" style="--c:{col}"><span>{ic}</span></span><b>{e(sn)}</b><em>Explore now</em></a>' for s, sn, _ in subs[:4])
        csecs += f'<section class="km-csec"><div class="km-sh3"><h2>{e(n.upper())}</h2><a class="km-va" href="/{c}/">VIEW ALL</a></div><div class="km-csec-b"><div class="km-csec-l"><h3>Related products</h3><div class="km-chips">{rel}</div></div><div class="km-csec-r">{tiles}</div></div></section>'
    seo_cats = [("Power tools", "/power-tools/", "drills, angle grinders, circular saws, jigsaws, marble cutters, blowers and heat guns"),
                ("Hand tools", "/hand-tools/", "spanner sets, wrenches, screwdrivers, pliers, bolt cutters and tool kits"),
                ("Safety supplies", "/safety/", "safety helmets, steel toe shoes, gumboots, cut-resistant and nitrile gloves, N95 masks and reflective jackets"),
                ("Electricals", "/electricals/", "house wire, armoured cable, MCBs, RCCBs, distribution boards, LED battens, flood and high bay lights"),
                ("Pumps and motors", "/pumps/", "monoblock and submersible pumps, pressure boosters and induction motors"),
                ("Office supplies and pantry", "/office/", "copier paper, notebooks, stationery, office chairs, cabinets, tea, coffee and disposables"),
                ("Agriculture and garden", "/agriculture/", "battery and manual sprayers, garden hose, hedge shears, brush cutters and drip kits"),
                ("Automotive tools", "/automotive/", "floor jacks, air compressors, pressure washers, tyre inflators and battery chargers")]
    seo_li = "".join(f'<li><b><a href="{u}">{t}</a>:</b> {d}.</li>' for t, u, d in seo_cats)
    main = f'''<main class="km-home3">
<div class="km-wrap">
<section class="km-hero3"><div class="km-h3-vp"><div class="km-slides3" id="km-slides3">{sl}</div>
<button type="button" class="km-harr km-hprev" aria-label="Previous slide">‹</button><button type="button" class="km-harr km-hnext" aria-label="Next slide">›</button><div class="km-hdots"></div></div>
<div class="km-stabs">{tabs}</div></section>
<p class="km-tiny">*Discounts are on SAMPLE listings and show how offers will appear. Final prices are in your written quote.</p>
<section class="km-promos">{pr}</section>
<section class="km-journey" data-journey hidden><h2>Hi there, continue your journey</h2><div class="km-jrow" data-journey-row></div></section>
<section class="km-related"><h2 data-related-h>Popular categories</h2><div class="km-subtiles">{rel_tiles}</div>{row(best[:10], "km-r-rel")}</section>
<section class="km-cities"><div class="km-sh3"><h2>Cities we deliver to</h2><button type="button" class="km-upd" data-pin-open>{ico("pin", 16)} UPDATE</button></div>
<div class="km-citychips">{city_t}</div><p class="km-cnote">We deliver across India. Delivery time and charges for your city are confirmed in your quote.</p><div class="km-ctiles">{city_tiles}</div></section>
<section class="km-best"><div class="km-sh3"><h2>BESTSELLERS <small>(sample)</small></h2><a class="km-va" href="/best-deals/">VIEW ALL</a></div>{row(best, "km-r-best")}</section>
<section class="km-c3s">{c3}</section>
{csecs}
<section class="km-band"><div><h2>Need many items?</h2><p>Type your list once and get one quote with GST, delivery and payment terms.</p></div><a class="km-btn km-btn-red" href="/bulk-order/">Request bulk quote</a></section>
<section class="km-seo3"><h2>{SITE}: online store for industrial and business supplies</h2>
<p>{SITE} is an online store for businesses and individuals who buy tools, safety gear, electricals, pumps, plumbing, office supplies, housekeeping, material handling, packaging, welding, agriculture and automotive products. Add what you need to the quote cart, share your delivery pincode and get one written quote with brand options, price, GST invoice and delivery time.</p>
<h3>Categories on {SITE}</h3><ul>{seo_li}</ul>
<h3>How buying works</h3><p>No payment is taken on this website. You send a quote request; we reply with a written quote; you order only after you accept it. Bulk buyers can send a full list on the <a href="/bulk-order/">bulk order page</a> and get one consolidated quote.</p>
<h3>For suppliers</h3><p>Manufacturers, distributors and dealers can list their products on {SITE}. Fill in the <a href="/sell/">supplier form</a> and we will call you.</p>
<p class="km-tiny">{M.NOTE}</p></section>
<section class="km-popsec"><h2>Popular searches on {SITE}</h2>{pop_html(7)}<p><a href="/popular-searches/">See all popular searches ›</a></p></section>
</div></main>'''
    faq_ld = M.ld({"@context": "https://schema.org", "@type": "ItemList", "name": "Categories", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{M.DOMAIN}/{c}/", "name": n} for i, (c, n, *_) in enumerate(D.CATS)]})
    M.page("index.html", f"{SITE}: Online Store for Industrial and Business Supplies",
           "Buy power tools, safety PPE, electricals, pumps, plumbing, office, packaging, welding and agriculture supplies for business. One quote, GST invoice, delivery across India.", main, faq_ld)


def popular_page():
    M.page("popular-searches/index.html", f"Popular Searches | {SITE}", "Popular searches on KakaniMart by category: power tools, safety, electricals, pumps, plumbing, office, packaging and more.",
           f'<main class="km-wrap">{M.crumbs([("Popular searches", None)])}<h1>Popular searches on {SITE}</h1><section class="km-popsec">{pop_html()}</section></main>', M.crumbs_ld([("Popular searches", None)]))


def account_page():
    body = f'''<main class="km-wrap km-acc">{M.crumbs([("My account", None)])}<h1>My account</h1>
<p class="km-sample">Sign-in is coming soon. Until then, your wishlist, quote cart, address and recently viewed items are saved on this device only.</p>
<div class="km-accg">
<section id="profile" class="km-sec"><h2>{ico("user", 22)} My profile</h2><p>To get quotes on WhatsApp, send any quote request with your name and mobile. <a id="signup" href="/bulk-order/">Send a request</a>.</p></section>
<section id="quotes" class="km-sec"><h2>{ico("card", 22)} My quotes</h2><p>Your current quote cart: <b data-acc-cart>0</b> items. <a href="/cart/">Open cart</a> · <a href="/track-quote/">Track a quote</a></p></section>
<section id="rfq" class="km-sec"><h2>{ico("wallet", 22)} My RFQs</h2><p>Send a list of many items at once on the <a href="/bulk-order/">bulk order page</a>.</p></section>
<section id="business" class="km-sec"><h2>{ico("shield", 22)} My business details</h2><p>Add your company name and GSTIN in your next quote request (company field) so the GST invoice is made out correctly.</p></section>
<section id="address" class="km-sec"><h2>{ico("pin", 22)} My address</h2><p>Delivery pincode: <b data-pin-label>Enter pincode</b> <button type="button" class="km-link" data-pin-open>Change</button></p></section>
</div>
<section id="wishlist" class="km-sec"><h2>{ico("heart", 22)} My wishlist</h2><div class="km-grid" data-wish-grid></div><p class="km-empty" data-wish-empty>Your wishlist is empty. Tap ♡ on any product to save it.</p></section>
<section class="km-sec"><h2>Recently viewed</h2><div class="km-grid" data-recent-grid></div><p class="km-empty" data-recent-empty>Nothing viewed yet.</p></section>
</main>'''
    M.page("account/index.html", f"My Account | {SITE}", "Your KakaniMart account: wishlist, quote cart, delivery address and recently viewed products, saved on this device.", body, index=False)


# ------------------------------------------------------------------ wire it into mart.py
_orig_utility, _orig_extra = M.utility_pages, M.extra_pages
_orig_product_page = M.page


def utility_pages():
    _orig_utility(); account_page()


def extra_pages():
    _orig_extra(); base_pages(); popular_page()


def page(rel, title, desc, main, extra_ld="", index=True):
    if rel.startswith("p/"):
        pid = rel.split("-")[-1].split("/")[0].upper()
        main = main.replace('<main class="km-wrap km-pdp">', f'<main class="km-wrap km-pdp" data-pid="{pid}">', 1)
        main = main.replace('<div class="km-gal"', f'<button type="button" class="km-wish km-wish-big" data-wish="{pid}" aria-label="Add to wishlist">♡</button><div class="km-gal"', 1)
    return _orig_product_page(rel, title, desc, main, extra_ld, index)


M.header, M.footer, M.card, M.home = header, footer, card, home
M.utility_pages, M.extra_pages, M.page = utility_pages, extra_pages, page

if __name__ == "__main__":
    M.build()
