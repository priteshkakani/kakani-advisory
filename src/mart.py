"""KakaniMart.com generator: a Moglix-style industrial and business supplies store with SAMPLE listings.
Ordering is quote-based: the cart becomes a request for quotation that lands in the same lead CRM.
No payments, no live stock or prices. Usage: python3 mart.py /home/claude/kakani-mart"""
import hashlib
import html
import json
import os
import shutil
import sys

import build as B
from products import CONSENT_HTML, HONEYPOT, FORM_NOTE
import mart_data as D

SITE = "KakaniMart"
DOMAIN = "https://kakanimart.com"
LEGAL = "Pritesh Kakani (trading as Kakani Financial Services)"
EMAIL = "priteshkakani@outlook.com"
PHONE, TEL, WA = "+91 86183 02179", "+918618302179", "918618302179"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/kakani-mart"
WRITTEN = []
PRODUCTS = D.products()
NOTE = ("All products shown are <b>SAMPLE listings</b> for demonstration. Brands are placeholders and prices are indicative, "
        "not live stock or offers. An order is confirmed only after we send you a written quote with price, GST, delivery and terms.")
e = html.escape


def money(n):
    s = str(int(n)); h, t = s[:-3], s[-3:]
    while len(h) > 2:
        t = h[-2:] + "," + t; h = h[:-2]
    return "₹" + (h + "," + t if h else t)


def ld(obj):
    return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'


def crumbs_ld(items):
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, **({"item": DOMAIN + u} if u else {})} for i, (n, u) in enumerate([("Home", "/")] + items)]})


def crumbs(items):
    t = " › ".join(f'<a href="{u}">{e(n)}</a>' if u else e(n) for n, u in items)
    return f'<nav class="km-crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › {t}</nav>'


# ------------------------------------------------------------------ layout
LOGO = """<svg class="km-logo-svg" viewBox="0 0 210 44" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="KakaniMart"><defs><linearGradient id="kmg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ef3b3b"/><stop offset="1" stop-color="#b91c1c"/></linearGradient></defs>
<rect x="1" y="2" width="40" height="40" rx="11" fill="url(#kmg)"/><path d="M13 12v20M13 22l11-10M16.5 19l9 13" stroke="#fff" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round" fill="none"/><circle cx="31" cy="31" r="3.2" fill="#ffd21f"/>
<text x="50" y="30" font-family="Inter,Arial,sans-serif" font-size="24" font-weight="800" fill="#1f2937" letter-spacing="-.5">Kakani<tspan fill="#d9232d">Mart</tspan></text></svg>"""

POPULAR = ["cordless drill", "angle grinder", "safety shoes", "safety helmet", "nitrile gloves", "N95 mask", "reflective jacket", "MCB", "RCCB",
           "house wire", "LED flood light", "LED batten", "submersible pump", "monoblock pump", "induction motor", "ball valve", "CPVC pipe",
           "copier paper", "office chair", "floor cleaner", "vacuum cleaner", "pallet truck", "chain pulley block", "corrugated box", "packing tape",
           "stretch film", "bubble wrap", "multimeter", "clamp meter", "vernier caliper", "measuring tape", "pedestal fan", "exhaust fan",
           "air cooler", "welding machine", "welding electrode", "knapsack sprayer", "brush cutter", "air compressor", "floor jack",
           "pressure washer", "spanner set", "screwdriver set", "socket set", "tool kit", "plier", "marble cutter", "circular saw", "heat gun", "water dispenser"]


def pop_slug(q):
    return D.slug(q)


def header():
    cats = "".join(f'<li><a href="/{c}/"><span class="km-mi">{ic}</span> {e(n)}</a><div class="km-fly"><b>{e(n)}</b>' +
                   "".join(f'<a href="/{c}/{s}/">{e(sn)}</a>' for s, sn, _ in subs) + f'<a class="km-all" href="/{c}/">View all ›</a></div></li>'
                   for c, n, ic, col, subs in D.CATS)
    bar = "".join(f'<a href="/{c}/">{e(n)}</a>' for c, n, *_ in D.CATS[:9])
    more = [("/track-quote/", "📦", "Track my quote"), ("/bulk-order/", "📋", "Bulk enquiry"), ("/best-deals/", "🏷️", "Best deals"),
            ("/industry/", "🏭", "Shop by industry"), ("/popular-searches/", "🔎", "Popular searches"), ("/buying-guide/", "📘", "Buying guide"),
            ("/help/", "❓", "Help and FAQs"), ("/contact/", "☎️", "Contact us")]
    morei = "".join(f'<a href="{u}"><span>{i}</span>{t}</a>' for u, i, t in more)
    return f"""<header class="km-head">
  <div class="km-top"><div class="km-wrap"><a class="km-become" href="/sell/">🏪 Become a {SITE} Supplier</a>
    <span class="km-top-r"><a href="/bulk-order/">Bulk Enquiry</a><a href="/help/">Help</a><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp {PHONE}</a>
    <span class="km-dots3"><button type="button" class="km-dotsbtn" aria-label="More options" aria-haspopup="true" aria-expanded="false">⋮</button><div class="km-more" hidden>{morei}</div></span></span></div></div>
  <div class="km-main"><div class="km-wrap">
    <a class="km-logo" href="/" aria-label="{SITE} home">{LOGO}</a>
    <button type="button" class="km-pin" data-pin-open><span>📍</span><span><small>Deliver to</small><b data-pin-label>Enter pincode</b></span></button>
    <form class="km-search" action="/search/" role="search"><input name="q" type="search" placeholder="Search for drills, safety shoes, MCBs, tapes…" aria-label="Search products" autocomplete="off" /><button type="submit" aria-label="Search"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></button><div class="km-sugg" hidden></div></form>
    <nav class="km-acts"><a href="/account/" class="km-act"><span>👤</span><small>Hello, Sign in</small>Account</a><a href="/cart/" class="km-act km-cart-l"><span>🛒<b class="km-cc" hidden>0</b></span><small>Quote</small>Cart</a></nav>
  </div></div>
  <div class="km-catbar"><div class="km-wrap"><div class="km-allcats"><button type="button" class="km-allbtn" aria-haspopup="true">☰ All Categories</button><ul class="km-menu">{cats}</ul></div><nav class="km-bar">{bar}<a href="/categories/">More ›</a></nav></div></div>
</header>
<div class="km-modal" id="km-pinbox" hidden role="dialog" aria-modal="true" aria-labelledby="km-pin-h"><div class="km-mbox">
  <button type="button" class="km-x" data-pin-close aria-label="Close">✕</button>
  <div class="km-mtop"><span class="km-mic">📦</span><h2 id="km-pin-h">Pincode unlocks deals and delivery</h2></div>
  <div class="km-mbody"><label for="km-pin-in">Enter pincode to check delivery information</label>
  <form class="km-pinrow" data-pin-form><span>📍</span><input id="km-pin-in" inputmode="numeric" maxlength="6" placeholder="Enter your pincode" autocomplete="postal-code" /><button type="submit">UPDATE</button></form>
  <p class="km-pinmsg" data-pin-msg hidden></p>
  <button type="button" class="km-geo" data-pin-geo>◎ Use my current location</button></div></div></div>"""


def footer():
    trust = [("💰", "Great value", "Compare brands and get one quote for all your items."), ("🚚", "Delivery across India", "Delivery time and charges are confirmed in your quote."),
             ("🧾", "Pay after quote", "No payment on this site. You pay only after you accept a written quote."), ("🛡️", "Buyer protection", "Brand, price, GST and terms in writing before you pay."),
             ("💬", "Help desk", f'<a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp chat</a>')]
    tr = "".join(f'<div class="km-tr"><span>{i}</span><b>{t}</b><p>{d}</p></div>' for i, t, d in trust)
    cols = [(SITE, [("/about/", "About us"), ("/sell/", f"Become a supplier"), ("/how-it-works/", "How ordering works"), ("/contact/", "Contact us")]),
            ("Help", [("/contact/", "Contact us"), ("/track-order/", "Track order"), ("/buying-guide/", "Buying guide"), ("/help/", "Help centre")]),
            ("FAQs", [("/help/order-tracking/", "Order tracking"), ("/help/cancellation-and-return/", "Cancellation and return"), ("/help/refund/", "Refund"), ("/help/payment-options/", "Payment options")]),
            (f"{SITE}'s own", [("/popular-searches/", "Popular searches"), ("/best-deals/", "Best deals"), (f"https://wa.me/{WA}", "Online assist"), ("/industry/", "Industry store"), ("/bulk-order/", "Top buying requirement")]),
            ("Miscellaneous", [("/bulk-order/", "Bulk enquiry"), ("/sell/", "Supplier central"), ("/categories/", "All categories"), ("/sitemap.xml", "Sitemap")])]
    c = "".join(f'<div><h3>{e(h)}</h3>' + "".join(f'<a href="{u}">{e(t)}</a>' for u, t in ls) + "</div>" for h, ls in cols)
    pops = " | ".join(f'<a href="/s/{pop_slug(q)}/">{e(q.title() if q.islower() else q)}</a>' for q in POPULAR[:30])
    return f"""<section class="km-trust"><div class="km-wrap">{tr}</div></section>
<footer class="km-foot"><div class="km-wrap"><div class="km-fcols">{c}</div>
  <div class="km-fpop"><h3>Popular searches</h3><p>{pops} | <a href="/popular-searches/">More ›</a></p></div>
  <div class="km-fmid"><div><a class="km-flogo" href="/">{LOGO}</a></div><div class="km-mail"><a href="mailto:{EMAIL}">✉ {EMAIL}</a><small>In case of any concern, mail us</small></div><div class="km-fwa"><a href="https://wa.me/{WA}" target="_blank" rel="noopener">💬 WhatsApp {PHONE}</a></div></div>
  <p class="km-fnote">{NOTE}</p></div>
  <div class="km-fbot"><div class="km-wrap"><span><a href="/terms/">Terms of use</a> | <a href="/privacy/">Privacy policy</a> | <a href="/help/">Help</a></span><span>{SITE} · a brand of {LEGAL} · Ahilyanagar, Maharashtra · © 2026</span></div></div></footer>
<a class="km-wa" href="https://wa.me/{WA}?text=Hi%20KakaniMart%2C%20I%20need%20a%20quote" target="_blank" rel="noopener" aria-label="WhatsApp us">💬</a>"""


def page(rel, title, desc, main, extra_ld="", index=True):
    title = title if len(title) <= 65 else title[:62].rsplit(" ", 1)[0] + "…"
    desc = desc if len(desc) <= 160 else desc[:157].rsplit(" ", 1)[0] + "…"
    url = DOMAIN + "/" + rel.replace("index.html", "")
    h = f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="UTF-8" />
<script>if(location.protocol==="http:"&&/kakanimart[.]com$/.test(location.hostname)){{location.replace("https://kakanimart.com"+location.pathname+location.search+location.hash)}}</script>
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}" />
<link rel="canonical" href="{url}" />
<meta name="robots" content="{'index, follow, max-image-preview:large' if index else 'noindex, follow'}" />
<meta property="og:type" content="website" /><meta property="og:site_name" content="{SITE}" /><meta property="og:locale" content="en_IN" />
<meta property="og:url" content="{url}" /><meta property="og:title" content="{e(title)}" /><meta property="og:description" content="{e(desc)}" />
<meta property="og:image" content="{DOMAIN}/assets/og.png" /><meta name="twitter:card" content="summary_large_image" />
<meta name="theme-color" content="#d9232d" />
<link rel="icon" href="/assets/km-icon.svg" type="image/svg+xml" />
<link rel="manifest" href="/manifest.webmanifest" />
<link rel="apple-touch-icon" href="/assets/app/apple-touch-icon.png" />
<meta name="apple-mobile-web-app-capable" content="yes" /><meta name="mobile-web-app-capable" content="yes" /><meta name="apple-mobile-web-app-title" content="KakaniMart" />
<link rel="preload" href="/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin />
<link rel="stylesheet" href="/styles.css?v={B._v('styles.css')}" />
<link rel="stylesheet" href="/mart.css?v=__MCV__" />
{ld({"@context": "https://schema.org", "@type": "Organization", "name": SITE, "url": DOMAIN + "/", "logo": DOMAIN + "/assets/km-icon.svg", "telephone": "+91-8618302179", "email": EMAIL, "address": {"@type": "PostalAddress", "addressLocality": "Ahilyanagar", "addressRegion": "Maharashtra", "addressCountry": "IN"}})}
{ld({"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": DOMAIN + "/", "potentialAction": {"@type": "SearchAction", "target": DOMAIN + "/search/?q={search_term_string}", "query-input": "required name=search_term_string"}})}
{extra_ld}
</head>
<body class="km">
{header()}
{main}
{footer()}
<script src="/assets/martsite.js?v=__MJV__" defer></script>
<script src="/assets/martauth.js?v=__MAV__" defer></script>
<script src="/assets/martshop.js?v=__MSV__" defer></script>
<script src="/assets/analytics.js?v=__ANV__" defer></script>
<script src="/script.js?v={B._v('script.js')}" defer></script>
<script src="/assets/firebase-config.js?v={B._v('assets/firebase-config.js')}" defer></script>
<script type="module" src="/assets/auth.js?v={B._v('assets/auth.js')}"></script>
</body>
</html>
'''
    h = h.replace('href="/legal/', 'href="https://kakaniwealth.com/legal/')
    p = os.path.join(OUT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(h); WRITTEN.append(rel)


def form(kind, title, fields, button, note=""):
    return f'''<form class="lead-form contact-form km-form" id="{kind}-form" data-kind="{kind}" novalidate><h2>{title}</h2>
<div class="form-row"><label>Full name<input name="name" required autocomplete="name" maxlength="100"></label><label>Mobile<input name="phone" type="tel" inputmode="numeric" required maxlength="13"></label></div>
{fields}{HONEYPOT}{CONSENT_HTML}<button class="km-btn km-btn-red" type="submit">{button}</button>{FORM_NOTE}{note}</form>'''


# ------------------------------------------------------------------ components
def card(p):
    specs = " · ".join(list(p["specs"].values())[:2])
    return f'''<article class="km-card" data-id="{p["id"]}" data-price="{p["price"]}" data-sub="{p["sub"]}">
<a class="km-img" href="/p/{p["slug"]}/" style="background:{p["col"]}" aria-label="{e(p["name"])}"><span>{p["icon"]}</span><em>SAMPLE</em>{f'<i>{p["off"]}% off</i>' if p["off"] >= 5 else ''}</a>
<div class="km-cb"><a class="km-cn" href="/p/{p["slug"]}/">{e(p["name"])}</a><small>{e(specs)} · Sample brand</small>
<div class="km-pr"><b>{money(p["price"])}</b><s>{money(p["mrp"])}</s></div><small class="km-gst">+{p["gst"]}% GST · per {e(p["unit"])}</small>
<button class="km-btn km-add" type="button" data-add="{p["id"]}">Add to quote cart</button></div></article>'''


def by_cat(c):
    return [p for p in PRODUCTS if p["cat"] == c]


# ------------------------------------------------------------------ pages
def home():
    slides = [("Industrial supplies for every business", "Tools, safety gear, electricals and more. One quote, GST invoice, delivery across India.", "/categories/", "Shop categories", "#0f2a5a"),
              ("Buying in bulk?", "Send one request for many items and get a single consolidated quote.", "/bulk-order/", "Request bulk quote", "#b91c1c"),
              ("Suppliers and manufacturers", f"List your products on {SITE} and reach business buyers.", "/sell/", f"Sell on {SITE}", "#065f46")]
    sl = "".join(f'<div class="km-slide" style="background:{bg}"><div><h2>{h}</h2><p>{t}</p><a class="km-btn km-btn-w" href="{u}">{b}</a></div></div>' for h, t, u, b, bg in slides)
    catg = "".join(f'<a class="km-cat" href="/{c}/"><span style="background:{col}">{ic}</span>{e(n)}</a>' for c, n, ic, col, _ in D.CATS)
    secs = ""
    for c, n, ic, col, subs in D.CATS[:6]:
        ps = by_cat(c)[:10]
        secs += f'<section class="km-sec"><div class="km-sh"><h2>{e(n)}</h2><a href="/{c}/">View all ›</a></div><div class="km-row">{"".join(card(p) for p in ps)}</div></section>'
    deals = sorted(PRODUCTS, key=lambda p: -p["off"])[:10]
    ind = "".join(f'<a class="km-ind" href="/industry/{D.slug(n)}/"><span>{ic}</span>{n}</a>' for n, ic in D.INDUSTRIES)
    pops = "".join(f'<a class="km-chip" href="/s/{pop_slug(q)}/">{e(q)}</a>' for q in POPULAR)
    why = [("🧾", "GST invoice", "Every confirmed order is billed with a proper GST invoice."), ("📋", "One quote for many items", "Add everything to the quote cart and send it once."),
           ("🚚", "Delivery across India", "Delivery time and charges are in your written quote."), ("🤝", "Talk to a person", "Call or WhatsApp us; no bots.")]
    whyh = "".join(f'<div class="km-why"><span>{i}</span><b>{t}</b><p>{d}</p></div>' for i, t, d in why)
    faq = [("Are these real products and prices?", "Not yet. The listings are SAMPLE listings to show how the store works. Prices are indicative. We confirm the actual price, brand, GST and delivery in a written quote."),
           ("How do I order?", "Add products to the quote cart (or send a bulk request), share your name and mobile, and we send a written quote. You order only after you accept it."),
           ("Do you sell to individuals?", "Yes, but most buyers are businesses: factories, builders, offices, hospitals, hotels and shops."),
           ("Can I sell my products here?", f"Yes. Fill in the form on <a href=\"/sell/\">Sell on {SITE}</a> and we will call you.")]
    faqh = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    main = f'''<main class="km-wrap km-home">
<section class="km-hero"><div class="km-slides" id="km-slides">{sl}</div><div class="km-dots"></div></section>
<section class="km-sec"><div class="km-sh"><h2>Shop by category</h2><a href="/categories/">All categories ›</a></div><div class="km-cats">{catg}</div></section>
<p class="km-sample">{NOTE}</p>
<section class="km-sec"><div class="km-sh"><h2>Top deals of the week <small>(sample)</small></h2></div><div class="km-row">{"".join(card(p) for p in deals)}</div></section>
{secs}
<section class="km-sec km-band"><div><h2>Need many items?</h2><p>Upload or type your list once and get one quote with GST, delivery and payment terms.</p></div><a class="km-btn km-btn-red" href="/bulk-order/">Request bulk quote</a></section>
<section class="km-sec"><div class="km-sh"><h2>Shop by industry</h2><a href="/industry/">Industry store ›</a></div><div class="km-inds">{ind}</div></section>
<section class="km-sec"><div class="km-sh"><h2>Popular searches</h2><a href="/popular-searches/">View all ›</a></div><div class="km-chips">{pops}</div></section>
<section class="km-sec km-faq"><h2>Frequently asked questions</h2>{faqh}</section>
<section class="km-sec km-seo"><h2>{SITE}: industrial and business supplies online</h2><p>{SITE} brings power tools, hand tools, safety equipment and PPE, electricals, pumps and motors, plumbing, office supplies, housekeeping, material handling, packaging and testing instruments to one place for businesses across India. Add what you need to the quote cart and get one written quote with GST invoice and delivery.</p></section>
</main>'''
    faq_ld = ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a.replace('<a href="/sell/">', "").replace("</a>", "")}} for q, a in faq]})
    page("index.html", f"{SITE}: Industrial Tools, Safety and Business Supplies Online",
         "Buy power tools, hand tools, safety PPE, electricals, pumps, plumbing, office and packaging supplies for business. One quote, GST invoice, delivery across India.", main, faq_ld)


def listing(rel, title, h1, intro, items, trail, subs_nav, seo):
    subs = "".join(f'<label><input type="checkbox" value="{s}" data-f="sub"> {e(n)}</label>' for s, n in subs_nav) if subs_nav else ""
    main = f'''<main class="km-wrap km-list">{crumbs(trail)}
<div class="km-lhead"><h1>{e(h1)}</h1><p>{intro}</p></div>
<div class="km-lay"><aside class="km-filt"><h2>Filters</h2>{f'<div><h3>Category</h3>{subs}</div>' if subs else ''}
<div><h3>Price</h3><label><input type="radio" name="pr" value="0-1000" data-f="pr"> Under ₹1,000</label><label><input type="radio" name="pr" value="1000-5000" data-f="pr"> ₹1,000 – ₹5,000</label><label><input type="radio" name="pr" value="5000-20000" data-f="pr"> ₹5,000 – ₹20,000</label><label><input type="radio" name="pr" value="20000-9999999" data-f="pr"> Above ₹20,000</label></div>
<button type="button" class="km-link" data-f-clear>Clear filters</button></aside>
<section><div class="km-ltools"><span><b data-shown>{len(items)}</b> products (sample)</span><label>Sort <select data-sort><option value="rel">Relevance</option><option value="lo">Price: low to high</option><option value="hi">Price: high to low</option><option value="off">Discount</option></select></label></div>
<div class="km-grid" data-grid>{"".join(card(p) for p in items)}</div><p class="km-empty" hidden>No products match these filters.</p>
<p class="km-sample">{NOTE}</p></section></div>
<section class="km-sec km-seo">{seo}</section></main>'''
    il = ld({"@context": "https://schema.org", "@type": "ItemList", "name": h1, "numberOfItems": len(items),
             "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{DOMAIN}/p/{p['slug']}/", "name": p["name"]} for i, p in enumerate(items[:30])]})
    page(rel, title, intro.replace("<b>", "").replace("</b>", ""), main, crumbs_ld([(n, u) for n, u in trail]) + il)


def category_pages():
    for c, n, ic, col, subs in D.CATS:
        items = by_cat(c)
        subn = ", ".join(sn.lower() for _, sn, _ in subs)
        listing(f"{c}/index.html", f"{n}: Buy {n} Online for Business | {SITE}", n,
                f"Buy {n.lower()} for your business: {subn}. One written quote with GST invoice and delivery across India.",
                items, [(n, None)], [(s, sn) for s, sn, _ in subs],
                f"<h2>Buying {e(n.lower())} on {SITE}</h2><p>Choose from {e(subn)}. Add items to the quote cart, tell us the quantity and delivery city, and we send one quote with brand options, GST and delivery time. For large quantities use the <a href=\"/bulk-order/\">bulk order form</a>.</p>")
        for s, sn, _ in subs:
            its = [p for p in items if p["sub"] == s]
            listing(f"{c}/{s}/index.html", f"{sn}: Buy {sn} Online | {SITE}", sn,
                    f"Buy {sn.lower()} for business use. Compare sizes and ratings, then get a written quote with GST invoice and delivery across India.",
                    its, [(n, f"/{c}/"), (sn, None)], [],
                    f"<h2>{e(sn)} for business</h2><p>Pick the type and rating you need, add it to the quote cart and send your requirement. We confirm the brand, price, GST and delivery in writing before you pay anything.</p>")
    allc = "".join(f'<div class="km-call"><a class="km-cat" href="/{c}/"><span style="background:{col}">{ic}</span>{e(n)}</a><ul>' +
                   "".join(f'<li><a href="/{c}/{s}/">{e(sn)}</a></li>' for s, sn, _ in subs) + "</ul></div>" for c, n, ic, col, subs in D.CATS)
    page("categories/index.html", f"All Categories | {SITE}", "Browse every product category on KakaniMart: tools, safety, electricals, pumps, plumbing, office, cleaning, packaging and more.",
         f'<main class="km-wrap">{crumbs([("All categories", None)])}<h1>All categories</h1><div class="km-calls">{allc}</div></main>', crumbs_ld([("All categories", None)]))


def product_pages():
    for p in PRODUCTS:
        rel = [q for q in PRODUCTS if q["sub"] == p["sub"] and q["id"] != p["id"]][:6]
        rel += [q for q in PRODUCTS if q["cat"] == p["cat"] and q["sub"] != p["sub"]][:8 - len(rel)]
        spec = "".join(f"<tr><th>{e(k)}</th><td>{e(v)}</td></tr>" for k, v in p["specs"].items())
        spec += f'<tr><th>Brand</th><td>Sample brand (actual brand confirmed in quote)</td></tr><tr><th>Sold as</th><td>{e(p["unit"])}</td></tr><tr><th>Minimum order</th><td>{p["moq"]}</td></tr><tr><th>GST</th><td>{p["gst"]}%</td></tr><tr><th>Product code</th><td>{p["id"]}</td></tr>'
        main = f'''<main class="km-wrap km-pdp">{crumbs([(p["catName"], f'/{p["cat"]}/'), (p["subName"], f'/{p["cat"]}/{p["sub"]}/'), (p["name"], None)])}
<div class="km-pd">
<div class="km-gal" style="background:{p["col"]}"><span>{p["icon"]}</span><em>SAMPLE LISTING</em></div>
<div class="km-pinfo"><h1>{e(p["name"])}</h1><p class="km-brand">Sample brand · Code {p["id"]}</p>
<div class="km-pr km-pr-big"><b>{money(p["price"])}</b><s>{money(p["mrp"])}</s><i>{p["off"]}% off</i></div>
<p class="km-gst">Indicative price per {e(p["unit"])}, +{p["gst"]}% GST. Final price is in your written quote.</p>
<div class="km-buy"><label>Quantity <input type="number" min="{p["moq"]}" value="{p["moq"]}" data-qty></label><button class="km-btn km-btn-red km-add" type="button" data-add="{p["id"]}">Add to quote cart</button>
<a class="km-btn km-btn-o" href="https://wa.me/{WA}?text={e('Hi KakaniMart, please quote for ' + p['name'] + ' (' + p['id'] + ')').replace(' ', '%20')}" target="_blank" rel="noopener">Ask on WhatsApp</a></div>
<div class="km-dcheck"><span>📍 Delivery to <b data-pin-label>your pincode</b></span><button type="button" class="km-link" data-pin-open>Change</button><small data-pin-eta>Delivery time and charges are confirmed in your quote.</small></div>
<ul class="km-ticks"><li>GST invoice with every confirmed order</li><li>Delivery time and charges in your quote</li><li>Bulk price available on request</li></ul>
<table class="km-spec"><caption>Specifications</caption>{spec}</table></div></div>
<p class="km-sample">{NOTE}</p>
<section class="km-sec"><div class="km-sh"><h2>Similar products</h2><a href="/{p["cat"]}/{p["sub"]}/">View all ›</a></div><div class="km-row">{"".join(card(q) for q in rel)}</div></section>
<section class="km-sec">{form("mart-rfq", "Get a bulk quote for this product", f'<input type="hidden" name="product" value="{e(p["name"])} ({p["id"]})"><div class="form-row"><label>Quantity<input name="amount" inputmode="numeric" maxlength="10"></label><label>Delivery city<input name="city" maxlength="60"></label></div><label>Requirement details (optional)<textarea name="note" maxlength="500" rows="2"></textarea></label>', "Request quote")}</section>
</main>'''
        page(f"p/{p['slug']}/index.html", f"{p['name']} ({p['id']}) | {SITE}", f"{p['name']} ({', '.join(p['specs'].values())}). Sample listing; get a written quote with GST invoice and delivery from {SITE}.",
             main, crumbs_ld([(p["catName"], f'/{p["cat"]}/'), (p["subName"], f'/{p["cat"]}/{p["sub"]}/'), (p["name"], None)]), index=False)


def utility_pages():
    page("search/index.html", f"Search Products | {SITE}", "Search industrial and business supplies on KakaniMart.",
         f'<main class="km-wrap km-list">{crumbs([("Search", None)])}<h1 data-sq>Search products</h1><div class="km-grid" data-search-grid></div><p class="km-empty" data-search-empty hidden>No products found. Try a simpler word, or <a href="/bulk-order/">send us your requirement</a>.</p><p class="km-sample">{NOTE}</p></main>', index=False)
    page("cart/index.html", f"Quote Cart | {SITE}", "Your KakaniMart quote cart: review items and quantities, then send them for one written quote with GST and delivery.",
         f'''<main class="km-wrap km-cartp">{crumbs([("Quote cart", None)])}<h1>Quote cart</h1>
<div class="km-cartlay"><section><div data-cart><p class="km-empty">Your quote cart is empty. <a href="/categories/">Browse categories</a>.</p></div></section>
<aside class="km-cartside"><div class="km-sum"><h2>Indicative total</h2><p><span>Items</span><b data-ct-n>0</b></p><p><span>Subtotal</span><b data-ct-sub>₹0</b></p><p><span>GST (indicative)</span><b data-ct-gst>₹0</b></p><p class="km-tot"><span>Total</span><b data-ct-tot>₹0</b></p><small>Sample prices. Your written quote has the final price, delivery and terms. No payment is taken on this site.</small></div>
<p class="km-cartlogin" data-cart-login>📦 <button type="button" class="km-link" data-auth-open="login">Login</button> or <button type="button" class="km-link" data-auth-open="signup">sign up</button> before sending, so you can track this order.</p>
{form("mart-rfq", "Send for quote", '<input type="hidden" name="note" data-cart-note><div class="form-row"><label>Company (optional)<input name="interest" maxlength="80"></label><label>Delivery city<input name="city" maxlength="60" required></label></div><label>Email (optional)<input name="email" type="email" maxlength="120"></label>', "Request quote")}</aside></div></main>''', index=False)
    page("bulk-order/index.html", f"Bulk Order and RFQ: Get One Quote for Many Items | {SITE}",
         "Send your list of tools, safety gear, electricals or supplies once and get a single quote with GST invoice, delivery and payment terms.",
         f'''<main class="km-wrap km-narrow">{crumbs([("Bulk order", None)])}<h1>Bulk order / request for quotation</h1>
<p>Type your list (item, size, quantity) once. We reply with one written quote: brand options, price, GST, delivery time and payment terms.</p>
{form("mart-bulk", "Your requirement", '<div class="form-row"><label>Company<input name="interest" maxlength="80"></label><label>Delivery city<input name="city" maxlength="60" required></label></div><label>Email (optional)<input name="email" type="email" maxlength="120"></label><label>Items and quantities<textarea name="note" maxlength="500" rows="6" required placeholder="e.g. Safety helmet yellow – 50 pcs; Steel toe shoes size 8 – 20 pairs"></textarea></label><label>Needed by<select name="time"><option>Within a week</option><option>Within a month</option><option>Just comparing prices</option></select></label>', "Send requirement")}
</main>''', crumbs_ld([("Bulk order", None)]))
    page("sell/index.html", f"Sell on {SITE}: List Your Industrial Products", "Manufacturers, distributors and dealers: list your tools, safety, electrical and industrial products on KakaniMart and reach business buyers.",
         f'''<main class="km-wrap km-narrow">{crumbs([(f"Sell on {SITE}", None)])}<h1>Sell on {SITE}</h1>
<div class="km-steps"><div><b>1</b>Tell us what you sell</div><div><b>2</b>We review your catalogue and prices</div><div><b>3</b>Your products go live and buyer requests reach you</div></div>
<p>We are building our supplier network. There is no listing fee during the launch phase; any future fees or commission will be agreed with you in writing before they apply.</p>
{form("mart-seller", "Supplier details", '<div class="form-row"><label>Business name<input name="interest" maxlength="80" required></label><label>City<input name="city" maxlength="60" required></label></div><label>Email (optional)<input name="email" type="email" maxlength="120"></label><label>What do you sell?<select name="product">' + "".join(f"<option>{n}</option>" for _, n, *_ in D.CATS) + '<option>Other</option></select></label><label>You are a<select name="profession"><option>Manufacturer</option><option>Distributor / dealer</option><option>Importer</option><option>Trader</option></select></label><label>Anything else (optional)<textarea name="note" maxlength="500" rows="3"></textarea></label>', "Send details")}
</main>''', crumbs_ld([(f"Sell on {SITE}", None)]))
    simple("how-it-works", "How ordering works", f'''<ol class="km-ol"><li><b>Add to quote cart.</b> Pick products and quantities, or use the <a href="/bulk-order/">bulk order form</a>.</li><li><b>Send for quote.</b> Share your name, mobile and delivery city. No payment is taken on the website.</li><li><b>Get a written quote.</b> We confirm brand, price, GST, delivery time and payment terms.</li><li><b>Confirm and pay.</b> You order only after you accept the quote. You get a GST invoice.</li></ol><p class="km-sample">{NOTE}</p>''')
    simple("about", f"About {SITE}", f"<p>{SITE} is an online store for industrial and business supplies: tools, safety gear, electricals, pumps, plumbing, office, cleaning, material handling, packaging and testing products. It is a brand of {LEGAL}, Ahilyanagar, Maharashtra, and serves buyers across India.</p><p>We are in our launch phase: the catalogue shows sample listings while we onboard suppliers. Every order is confirmed with a written quote.</p>")
    simple("contact", f"Contact {SITE}", f'<p>Phone / WhatsApp: <a href="tel:{TEL}">{PHONE}</a><br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a><br>Address: 108, Bhagirathi, Renavikar Nagar, Savedi, Ahilyanagar 414003, Maharashtra</p>' +
           form("mart-contact", "Send us a message", '<label>Message<textarea name="note" maxlength="500" rows="4" required></textarea></label>', "Send"))
    simple("privacy", "Privacy", f'<p>When you request a quote, send a bulk order or apply as a supplier, we save the name, mobile and details you enter so we can reply. We do not ask for PAN, Aadhaar, bank details, card numbers or OTPs on this site, and we take no payments here. Your quote cart is stored only in your browser.</p><p>{SITE} uses the same systems as Kakani Wealth; the <a href="https://kakaniwealth.com/legal/privacy-policy/">full privacy policy</a> applies.</p>')
    simple("terms", "Terms of use", f"<p>{NOTE}</p><p>Product details, images and prices on this site are for information. A sale happens only on a written quote that you accept. Full terms: <a href=\"https://kakaniwealth.com/legal/terms/\">Kakani Wealth terms</a>, which apply to {SITE}.</p>")
    page("account/index.html", f"Account | {SITE}", "Your KakaniMart account: quote cart, past quotes and contact details for industrial and business supplies.",
         f'<main class="km-wrap km-narrow">{crumbs([("Account", None)])}<h1>Your account</h1><p>Accounts are coming soon. Your quote cart is saved in this browser. For past quotes, call or WhatsApp <a href="tel:{TEL}">{PHONE}</a>.</p><p><a class="km-btn km-btn-red" href="/cart/">Open quote cart</a></p></main>', index=False)


IND_MAP = {"Manufacturing": ["power-tools", "hand-tools", "safety", "material-handling", "welding", "lab"],
           "Construction": ["power-tools", "safety", "electricals", "plumbing", "material-handling", "welding"],
           "Hospitals": ["cleaning", "safety", "electricals", "hvac", "pantry", "office"],
           "Hotels and Restaurants": ["cleaning", "pantry", "plumbing", "hvac", "electricals"],
           "Offices": ["office", "pantry", "cleaning", "electricals", "hvac"],
           "Warehousing": ["material-handling", "packaging", "safety", "electricals"],
           "Schools and Colleges": ["office", "cleaning", "electricals", "hvac", "pantry"],
           "Agriculture": ["agriculture", "pumps", "plumbing", "automotive"]}


def matches(q):
    w = q.lower().split()
    return [p for p in PRODUCTS if all(x in (p["name"] + " " + p["subName"] + " " + " ".join(p["specs"].values())).lower() for x in w)]


def extra_pages():
    tiles = ""
    for q in POPULAR:
        its = matches(q) or [p for p in PRODUCTS if any(x in p["name"].lower() for x in q.lower().split())][:12]
        t = q.title() if q.islower() else q
        rel_q = [x for x in POPULAR if x != q and any(w in x for w in q.split())][:6] or POPULAR[:6]
        relh = " ".join(f'<a class="km-chip" href="/s/{pop_slug(x)}/">{e(x)}</a>' for x in rel_q)
        listing(f"s/{pop_slug(q)}/index.html", f"{t}: Buy {t} Online for Business | {SITE}", t,
                f"Buy {q} for business use. Compare types and sizes, add to the quote cart and get one written quote with GST invoice and delivery across India.",
                its, [("Popular searches", "/popular-searches/"), (t, None)], [],
                f"<h2>Buying {e(q)} on {SITE}</h2><p>Choose the {e(q)} that fits your work, add it to the quote cart and tell us the quantity and delivery pincode. We confirm brand options, price, GST and delivery in writing before you pay.</p><p><b>Related searches:</b> {relh}</p>")
        tiles += f'<a class="km-chip" href="/s/{pop_slug(q)}/">{e(t)}</a>'
    by_cat = "".join(f'<div class="km-call"><h2>{ic} {e(n)}</h2><div class="km-chips">' + "".join(f'<a class="km-chip" href="/{c}/{s_}/">{e(sn)}</a>' for s_, sn, _ in subs) + "</div></div>" for c, n, ic, col, subs in D.CATS)
    page("popular-searches/index.html", f"Popular Searches | {SITE}", "Popular searches on KakaniMart: drills, grinders, safety shoes, MCBs, pumps, packaging and more industrial supplies for business.",
         f'<main class="km-wrap">{crumbs([("Popular searches", None)])}<h1>Popular searches</h1><div class="km-sec"><div class="km-chips">{tiles}</div></div><h2 class="km-h2">Browse by category</h2><div class="km-calls">{by_cat}</div></main>', crumbs_ld([("Popular searches", None)]))
    deals = sorted(PRODUCTS, key=lambda p: -p["off"])[:40]
    listing("best-deals/index.html", f"Best Deals on Industrial Supplies | {SITE}", "Best deals (sample)", "Top discounts on tools, safety gear, electricals and business supplies. Sample prices; the final price is in your written quote.",
            deals, [("Best deals", None)], [], "<h2>About these deals</h2><p>Deals shown are sample listings. Your written quote has the final price, GST and delivery.</p>")
    ind_t = ""
    for n, ic in D.INDUSTRIES:
        cs = IND_MAP[n]; its = [p for p in PRODUCTS if p["cat"] in cs][:60]
        catl = " ".join(f'<a class="km-chip" href="/{c}/">{e(next(x[1] for x in D.CATS if x[0] == c))}</a>' for c in cs)
        listing(f"industry/{D.slug(n)}/index.html", f"Supplies for {n} | {SITE} Industry Store", f"{ic} Supplies for {n.lower()}",
                f"Tools, safety, electrical and housekeeping supplies for {n.lower()}. One written quote with GST invoice and delivery across India.",
                its, [("Industry store", "/industry/"), (n, None)], [], f'<h2>What {e(n.lower())} buy on {SITE}</h2><p>{catl}</p><p>Need a monthly or annual supply contract? Send your list on the <a href="/bulk-order/">bulk order</a> page.</p>')
        ind_t += f'<a class="km-ind" href="/industry/{D.slug(n)}/"><span>{ic}</span>{e(n)}</a>'
    page("industry/index.html", f"Industry Store: Supplies by Industry | {SITE}", "Shop industrial and business supplies by industry: manufacturing, construction, hospitals, hotels, offices, warehousing, schools and agriculture.",
         f'<main class="km-wrap">{crumbs([("Industry store", None)])}<h1>Industry store</h1><div class="km-sec"><div class="km-inds">{ind_t}</div></div></main>', crumbs_ld([("Industry store", None)]))
    helps = [("order-tracking", "Order tracking", f'<p>After you accept a quote, we share the dispatch details (courier or transporter and tracking number) on WhatsApp and email. To check the status any time, use <a href="/track-order/">Track order</a> after logging in, or <a href="/track-quote/">check by reference</a>, or WhatsApp <a href="https://wa.me/{WA}">{PHONE}</a>.</p>'),
             ("cancellation-and-return", "Cancellation and return", "<p>Cancellation and return terms depend on the product and supplier, so they are written into each quote before you pay. Tell us at once if an item arrives damaged, short or different from the quote, with photos, and we will work with the supplier to fix it under those quote terms.</p><p>Custom-made, cut-to-length and opened consumable items usually cannot be returned; your quote will say so.</p>"),
             ("refund", "Refund", "<p>When a refund applies under your quote terms, it is paid to the account you paid from. The timeline is stated in the quote or confirmed in writing when the refund is approved.</p>"),
             ("payment-options", "Payment options", "<p>No payment is taken on this website. After you accept a written quote, you pay by the method shown on the quote and GST invoice, usually bank transfer (NEFT, RTGS, IMPS) or UPI to the account named on the invoice. We never ask for card numbers, OTPs or passwords on call or chat.</p>")]
    for sl, t, body in helps:
        simple(f"help/{sl}", t, body + '<p><a href="/help/">All help topics</a></p>')
    hl = "".join(f'<li><a href="/help/{sl}/">{t}</a></li>' for sl, t, _ in helps)
    simple("help", "Help centre", f'<ul class="km-ol">{hl}<li><a href="/how-it-works/">How ordering works</a></li><li><a href="/buying-guide/">Buying guide</a></li><li><a href="/track-quote/">Track my quote</a></li><li><a href="/contact/">Contact us</a></li></ul>')
    simple("buying-guide", "Buying guide", "<h2>Power tools</h2><p>Cordless tools suit site work and need batteries; corded tools give steady power for long jobs. Check voltage, chuck size and disc size against your job.</p><h2>Safety and PPE</h2><p>Match the gear to the hazard: helmets for falling objects, steel toe shoes for heavy loads, cut-level gloves for sharp edges, N95 masks for dust. Order enough sizes for the whole team.</p><h2>Electricals</h2><p>Pick the wire size for the load, the MCB rating for the circuit and an RCCB (30 mA) for shock protection. Use a licensed electrician for installation.</p><h2>Pumps</h2><p>Decide by head (height), flow and water source (open well, borewell, tank). Tell us these in your request and we suggest suitable models.</p>")
    tq = form("mart-track", "Your reference", '<label>Quote or order reference<input name="request" maxlength="60" required></label>', "Check status")
    page("track-quote/index.html", f"Track My Quote or Order | {SITE}", "Check the status of your KakaniMart quote or order. Send your reference number and mobile; we reply on WhatsApp or call.",
         f'<main class="km-wrap km-narrow">{crumbs([("Track my quote", None)])}<h1>Track my quote or order</h1><p>Send your reference and we will reply with the status.</p>{tq}</main>', crumbs_ld([("Track my quote", None)]))


def simple(slug_, h1, body):
    page(f"{slug_}/index.html", f"{h1} | {SITE}", f"{h1} – {SITE}, industrial and business supplies across India.",
         f'<main class="km-wrap km-narrow">{crumbs([(h1, None)])}<h1>{e(h1)}</h1>{body}</main>', crumbs_ld([(h1, None)]))


def og_image(path):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (1200, 630), (15, 42, 90)); d = ImageDraw.Draw(im)
    fn = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    f = lambda s: ImageFont.truetype(fn, s) if os.path.exists(fn) else ImageFont.load_default()
    d.rounded_rectangle([80, 80, 200, 200], 24, fill=(220, 38, 38)); d.text((140, 140), "K", font=f(84), fill="white", anchor="mm")
    d.text((230, 100), "KakaniMart", font=f(80), fill="white")
    d.text((80, 270), "Industrial and business supplies", font=f(52), fill=(226, 232, 240))
    d.text((80, 350), "Tools · Safety · Electricals · Pumps · Office", font=f(38), fill=(191, 219, 254))
    d.text((80, 470), "One quote · GST invoice · Delivery across India", font=f(36), fill=(252, 211, 77))
    im.save(path)


def build():
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        if f in (".git", "README.md", "tests", ".github"):
            continue
        p = os.path.join(OUT, f); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    for rel in ["styles.css", "script.js", "assets/auth.js", "assets/firebase-config.js", "assets/fonts"]:
        src, dst = os.path.join(B.ROOT, rel), os.path.join(OUT, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copytree(src, dst) if os.path.isdir(src) else shutil.copy(src, dst)
    shutil.copy(os.path.join(B.ROOT, "src/mart_assets/mart.css"), os.path.join(OUT, "mart.css"))
    shutil.copy(os.path.join(B.ROOT, "src/mart_assets/martsite.js"), os.path.join(OUT, "assets/martsite.js"))
    shutil.copy(os.path.join(B.ROOT, "src/mart_assets/martauth.js"), os.path.join(OUT, "assets/martauth.js"))
    shutil.copy(os.path.join(B.ROOT, "src/mart_assets/martshop.js"), os.path.join(OUT, "assets/martshop.js"))
    open(os.path.join(OUT, "assets/km-icon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#d9232d"/><path d="M20 15v34M20 32l18-17M26 27l14 22" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/><circle cx="47" cy="47" r="5" fill="#ffd21f"/></svg>')
    slim = [{k: p[k] for k in ("id", "slug", "name", "catName", "subName", "icon", "col", "unit", "price", "mrp", "off", "gst", "moq")} | {"s": " ".join(p["specs"].values())} for p in PRODUCTS]
    open(os.path.join(OUT, "assets/products.json"), "w").write(json.dumps(slim, ensure_ascii=False, separators=(",", ":")))
    og_image(os.path.join(OUT, "assets/og.png"))
    import re as _re
    an = open(os.path.join(B.ROOT, "assets/analytics.js")).read()
    an = _re.sub(r'ga4: "G-[A-Z0-9]+"', 'ga4: "G-XCSMR78DFD"', an); an = _re.sub(r'gtm: "GTM-[A-Z0-9]+"', 'gtm: "GTM-54W87S3C"', an); an = _re.sub(r'clarity: "[a-z0-9]+"', 'clarity: "zuw443p37s"', an)
    an = an.replace('href="/legal/', 'href="https://kakaniwealth.com/legal/')
    assert "G-XCSMR78DFD" in an and "GTM-54W87S3C" in an and "zuw443p37s" in an
    open(os.path.join(OUT, "assets/analytics.js"), "w").write(an)
    open(os.path.join(OUT, "assets/km-logo.svg"), "w").write(LOGO.replace('class="km-logo-svg" ', ""))
    open(os.path.join(OUT, "google2b800e67a8d24e23.html"), "w").write("google-site-verification: google2b800e67a8d24e23.html")
    home(); category_pages(); product_pages(); utility_pages(); extra_pages()
    mcv = hashlib.md5(open(os.path.join(OUT, "mart.css"), "rb").read()).hexdigest()[:8]
    mjv = hashlib.md5(open(os.path.join(OUT, "assets/martsite.js"), "rb").read()).hexdigest()[:8]
    for rel in WRITTEN:
        anv = hashlib.md5(open(os.path.join(OUT, "assets/analytics.js"), "rb").read()).hexdigest()[:8]
        p = os.path.join(OUT, rel); h = open(p).read().replace("__MCV__", mcv).replace("__MJV__", mjv).replace("__ANV__", anv).replace("__MAV__", hashlib.md5(open(os.path.join(OUT, "assets/martauth.js"), "rb").read()).hexdigest()[:8]).replace("__MSV__", hashlib.md5(open(os.path.join(OUT, "assets/martshop.js"), "rb").read()).hexdigest()[:8]); open(p, "w").write(h)
    # 404
    shutil.copy(os.path.join(OUT, "about/index.html"), os.path.join(OUT, "404.html"))
    h = open(os.path.join(OUT, "404.html")).read()
    import re
    h = re.sub(r"<main.*</main>", f'<main class="km-wrap km-narrow"><h1>Page not found</h1><p>That page does not exist. <a href="/">Go home</a> or <a href="/search/">search products</a>.</p></main>', h, flags=re.S)
    h = re.sub(r'<meta name="robots" content="[^"]*" />', '<meta name="robots" content="noindex" />', h).replace(f"<title>About {SITE} | {SITE}</title>", f"<title>Page not found | {SITE}</title>")
    open(os.path.join(OUT, "404.html"), "w").write(h)
    urls = [r for r in WRITTEN if 'content="noindex' not in open(os.path.join(OUT, r)).read()]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{DOMAIN}/{'' if r == 'index.html' else r.replace('index.html', '')}</loc></url>\n" for r in sorted(urls)) + "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    open(os.path.join(OUT, "CNAME"), "w").write("kakanimart.com\n")
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    print(f"wrote {len(WRITTEN)} pages ({len(PRODUCTS)} sample products); sitemap {len(urls)} urls")


if __name__ == "__main__":
    build()
