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


AUTH_MODAL = """<div class="km-modal km-authm" id="km-auth" hidden role="dialog" aria-modal="true" aria-labelledby="km-auth-h"><div class="km-abox">
<button type="button" class="km-x" data-auth-close aria-label="Close">✕</button>
<aside class="km-aside"><b>KakaniMart</b><p>Login to track orders, see your quotes, save a wishlist and check out faster.</p><ul><li>📦 Track every order</li><li>🧾 Quotes and GST invoices in one place</li><li>♡ Wishlist on all your devices</li></ul><span class="km-aside-art">🛒</span></aside>
<div class="km-amain"><h2 id="km-auth-h" data-auth-h>Login to KakaniMart</h2>
<div class="km-atabs"><button type="button" data-atab="login" class="on">Login</button><button type="button" data-atab="signup">Sign Up</button></div>
<button type="button" class="km-gbtn" data-google><svg width="18" height="18" viewBox="0 0 48 48"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34.1 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="m6.3 14.7 6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34.1 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg>Continue with Google</button>
<div class="km-or"><span>or</span></div>
<form class="km-af" data-form="login" novalidate><label>Email<input name="email" type="email" autocomplete="email" required maxlength="120"></label>
<label>Password<input name="password" type="password" autocomplete="current-password" required></label>
<button type="button" class="km-link km-forgot" data-atab="reset">Forgot password?</button>
<button type="submit" class="km-btn km-btn-red km-wide">LOGIN</button><p class="km-aswitch">New to KakaniMart? <button type="button" class="km-link" data-atab="signup">Create an account</button></p></form>
<form class="km-af" data-form="signup" hidden novalidate><label>Full name<input name="fullname" autocomplete="name" required maxlength="100"></label>
<div class="km-2"><label>Mobile<input name="phone" type="tel" inputmode="numeric" autocomplete="tel-national" maxlength="10" required placeholder="10-digit mobile"></label><label>City<input name="city" autocomplete="address-level2" maxlength="60"></label></div>
<label>Email<input name="email" type="email" autocomplete="email" required maxlength="120"></label>
<label>Password<input name="password" type="password" autocomplete="new-password" minlength="8" required placeholder="At least 8 characters"></label>
<label class="km-chk"><input type="checkbox" name="terms"> I agree to the <a href="/terms/" target="_blank">terms</a> and <a href="/privacy/" target="_blank">privacy policy</a></label>
<label class="km-chk"><input type="checkbox" name="marketing"> Send me offers on WhatsApp or email (optional)</label>
<button type="submit" class="km-btn km-btn-red km-wide">SIGN UP</button><p class="km-aswitch">Already have an account? <button type="button" class="km-link" data-atab="login">Login</button></p></form>
<form class="km-af" data-form="reset" hidden novalidate><p>Enter your account email and we will send a link to set a new password.</p><label>Email<input name="email" type="email" autocomplete="email" required maxlength="120"></label>
<button type="submit" class="km-btn km-btn-red km-wide">SEND RESET LINK</button><p class="km-aswitch"><button type="button" class="km-link" data-atab="login">Back to login</button></p></form>
<p class="km-amsg" data-auth-msg hidden role="status"></p>
<p class="km-anote">We never ask for OTPs, card numbers or bank passwords. Your password is handled by Google Firebase and is never stored by KakaniMart.</p></div></div></div>"""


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
    acct = [("/account/#profile", "user", "My Profile"), ("/track-order/", "card", "My Orders"), ("/account/#rfq", "wallet", "My RFQs"),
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
    <div class="km-login"><a class="km-loginbtn" href="/account/" data-auth-open="login">{ico("user", 28)}<span>Login Now</span></a>
      <div class="km-ldd"><div class="km-ldd-h"><span>New customer?</span><a href="/account/" data-auth-open="signup">Sign-Up</a></div>{acct_h}</div></div>
    <a class="km-hl" href="/track-order/">{ico("track", 30)}<span>Track Order</span></a>
    <a class="km-hl km-cart-l" href="/cart/"><span class="km-ci-w">{ico("cart", 30)}<b class="km-cc" hidden>0</b></span><span>Cart</span></a>
    <span class="km-dots3"><button type="button" class="km-dotsbtn" aria-label="More options" aria-haspopup="true" aria-expanded="false">⋮</button><div class="km-more" hidden>{morei}</div></span>
  </div></div>
  <nav class="km-strip" aria-label="Categories"><div class="km-wrap">{strip}</div></nav>
</header>
{_H0().split("</header>", 1)[1]}
{AUTH_MODAL}'''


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
    apps = '<div class="km-apps"><a class="km-store" href="/app/#android"><span>▶</span><span><small>Install the app on</small>Android</span></a><a class="km-store" href="/app/#iphone"><span>📱</span><span><small>Install the app on</small>iPhone</span></a></div>'
    soc = "".join(f'<a class="km-soc" href="{u}" target="_blank" rel="noopener" aria-label="{n}">{n[0]}</a>' for n, u in SOCIAL)
    rest = rest.replace('<div class="km-mail">', apps + '<div class="km-mail">', 1)
    if soc:
        rest = rest.replace('<div class="km-fwa">', f'<div class="km-socs">{soc}</div><div class="km-fwa">', 1)
    return f'<section class="km-trust km3t"><div class="km-wrap">{tr}</div></section>{rest}'


# ------------------------------------------------------------------ home
SOCIAL = []  # (name, url) pairs, e.g. ('Instagram', 'https://instagram.com/...'); added only for real accounts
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
              ("/track-order/", "linear-gradient(120deg,#fff1f2,#ffe4e6)", "🚚", "Track Order", "Check the status of your quote or order with your reference number.", "TRACK NOW")]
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
<section class="km-seo3">
<h2>{SITE} – Online Shopping Site for Industrial and Business Products</h2>
<p>{SITE} is an online store for businesses and individuals who buy industrial and everyday business supplies. Our catalogue covers power and hand tools, safety equipment, electricals and lighting, pumps and motors, plumbing, office supplies and pantry, housekeeping, material handling, packaging, welding, agriculture and automotive tools. Buyers add items to a quote cart, share their delivery pincode and receive one written quote with brand options, price, GST invoice and delivery time.</p>
<p>Ordering supplies one vendor at a time takes calls, follow-ups and paperwork. {SITE} brings this into one request: one list, one quote and one point of contact on WhatsApp or email. We are in our launch phase and are adding suppliers category by category; products shown today are sample listings.</p>

<h3>Some of our Top B2B Categories</h3>
<p>These are the categories businesses ask us about most:</p>
<ul>{seo_li}</ul>
<p>We also handle <a href="/plumbing/">plumbing and bath fittings</a>, <a href="/cleaning/">cleaning and housekeeping</a>, <a href="/material-handling/">material handling</a>, <a href="/packaging/">packaging</a>, <a href="/lab/">testing and measuring tools</a>, <a href="/hvac/">fans and cooling</a> and <a href="/welding/">welding</a>.</p>

<h3>Wide range of Products across Brands and Specifications</h3>
<p>For each product you can choose the size, rating or pack you need. Brand options depend on the suppliers we work with for your item and city; we list them in your quote so you can compare before you decide. As suppliers join, each brand will get its own page with its full range.</p>

<h3>Offers and Bulk Pricing</h3>
<ul>
<li><b>GST invoice:</b> every confirmed order comes with a proper GST invoice, so registered businesses can claim input tax credit as per GST rules.</li>
<li><b>Bulk pricing:</b> larger quantities often get a better rate. Send your full list on the <a href="/bulk-order/">bulk order page</a> and we quote item by item.</li>
<li><b>Request for quotation (RFQ):</b> can't find an item? Describe it in an RFQ and we try to source it for you.</li>
<li><b>Pay after quote:</b> no payment is taken on this website. You pay only after you accept a written quote, by the method shown on it (usually bank transfer or UPI).</li>
</ul>

<h3>Why Shop Industrial Supplies Online from {SITE}?</h3>
<p>One quote for everything on your list, a GST invoice, delivery across India and a real person on <a href="https://wa.me/{WA}">WhatsApp</a> when you need help. You see the brand, price, GST and delivery terms in writing before you pay, and you can track every request from your account.</p>

<h3>Take Advantage of Features at KakaniMart.com</h3>
<p>Create a free account to <a href="/track-order/">track orders</a> and see the status of every quote. Save products to your wishlist, keep your delivery pincode and company details handy, and send <a href="/bulk-order/">bulk enquiries</a> for your business. Suppliers can apply through <a href="/sell/">Supplier Central</a>.</p>
<p><b>{SITE} app:</b> install {SITE} on your Android phone or iPhone straight from this website. It opens full screen from your home screen and keeps your cart and wishlist. <a href="/app/">Get the app</a>.</p>
<p class="km-tiny">{M.NOTE}</p>
</section>
<section class="km-popsec"><h2>Popular searches on {SITE}</h2>{pop_html()}</section>
</div></main>'''
    faq_ld = M.ld({"@context": "https://schema.org", "@type": "ItemList", "name": "Categories", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{M.DOMAIN}/{c}/", "name": n} for i, (c, n, *_) in enumerate(D.CATS)]})
    M.page("index.html", f"{SITE}: Online Store for Industrial and Business Supplies",
           "Buy power tools, safety PPE, electricals, pumps, plumbing, office, packaging, welding and agriculture supplies for business. One quote, GST invoice, delivery across India.", main, faq_ld)


def popular_page():
    M.page("popular-searches/index.html", f"Popular Searches | {SITE}", "Popular searches on KakaniMart by category: power tools, safety, electricals, pumps, plumbing, office, packaging and more.",
           f'<main class="km-wrap">{M.crumbs([("Popular searches", None)])}<h1>Popular searches on {SITE}</h1><section class="km-popsec">{pop_html()}</section></main>', M.crumbs_ld([("Popular searches", None)]))


def account_page():
    gate = f'''<section class="km-gate" data-acc-gate><span class="km-gate-i">{ico("user", 54)}</span><h2>Login or sign up</h2><p>See your orders and quotes, keep a wishlist and save your delivery details.</p>
<p><button type="button" class="km-btn km-btn-red" data-auth-open="login">LOGIN</button> <button type="button" class="km-btn" data-auth-open="signup">SIGN UP</button></p></section>'''
    body = f'''<main class="km-wrap km-acc">{M.crumbs([("My account", None)])}<h1>My account</h1>{gate}
<div data-acc-in hidden>
<section class="km-sec km-hello"><div><h2>Hi, <span data-acc-name></span></h2><small data-acc-email></small></div><button type="button" class="km-btn" data-logout>Logout</button></section>
<p class="km-sample" data-acc-verify hidden>Please verify your email: open the link we sent you. <button type="button" class="km-link" data-resend-verify>Resend email</button></p>
<div class="km-accg">
<section id="profile" class="km-sec"><h2>{ico("user", 22)} My profile</h2><form id="km-profile" class="km-pform"><label>Full name<input name="fullname" maxlength="100" autocomplete="name"></label><label>Mobile<input name="phone" type="tel" inputmode="numeric" maxlength="10" autocomplete="tel-national"></label><label>City<input name="city" maxlength="60"></label><label class="km-chk"><input type="checkbox" name="marketing"> Offers on WhatsApp or email</label><button class="km-btn km-btn-red" type="submit">Save</button><p class="km-amsg" data-profile-msg></p></form></section>
<section id="address" class="km-sec"><h2>{ico("pin", 22)} My address</h2><p>Delivery pincode: <b data-pin-label>Enter pincode</b> <button type="button" class="km-link" data-pin-open>Change</button></p><h3>{ico("shield", 18)} Business details</h3><p id="business">Add your company name and GSTIN in the company field of each quote request so your GST invoice is made out correctly.</p><p id="rfq"><a href="/bulk-order/">Send a bulk RFQ ›</a></p></section>
</div>
<section id="orders" class="km-sec"><h2>{ico("card", 22)} My orders and quotes</h2><div data-shop-orders></div><div data-acc-orders></div></section>
</div>
<section id="wishlist" class="km-sec"><h2>{ico("heart", 22)} My wishlist</h2><div class="km-grid" data-wish-grid></div><p class="km-empty" data-wish-empty>Your wishlist is empty. Tap ♡ on any product to save it.</p></section>
<section class="km-sec"><h2>Recently viewed</h2><div class="km-grid" data-recent-grid></div><p class="km-empty" data-recent-empty>Nothing viewed yet.</p></section>
<p class="km-tiny">Cart: <b data-acc-cart>0</b> items · Wishlist and recently viewed are saved on this device.</p>
</main>'''
    M.page("account/index.html", f"My Account | {SITE}", "Your KakaniMart account: orders and quotes, profile, delivery address, wishlist and recently viewed products.", body, index=False)


def track_page():
    body = f'''<main class="km-wrap km-narrow2">{M.crumbs([("Track order", None)])}<h1>Track your order</h1>
<section class="km-gate" data-track-gate><span class="km-gate-i">{ico("track", 60)}</span><h2>Login to track your orders</h2><p>Your quotes and orders are linked to your account. Login or create a free account to see their status.</p>
<p><button type="button" class="km-btn km-btn-red" data-auth-open="login">LOGIN</button> <button type="button" class="km-btn" data-auth-open="signup">SIGN UP</button></p>
<p class="km-tiny">Sent a request without an account? <a href="/track-quote/">Check by reference number</a> or WhatsApp <a href="https://wa.me/{WA}">{PHONE}</a>.</p></section>
<section data-track-list hidden><div data-shop-orders></div><div data-track-orders></div></section></main>'''
    M.page("track-order/index.html", f"Track Order | {SITE}", "Login to KakaniMart to track your orders and quote requests: received, quote sent, order confirmed and completed.", body, M.crumbs_ld([("Track order", None)]))




# ------------------------------------------------------------------ installable app (PWA)
def app_files():
    import os, shutil
    from PIL import Image, ImageDraw
    d = os.path.join(M.OUT, "assets/app"); os.makedirs(d, exist_ok=True)
    def icon(size, pad=0.0):
        im = Image.new("RGB", (size, size), (217, 35, 45)); dr = ImageDraw.Draw(im)
        k = lambda v: v * size / 64 * (1 - 2 * pad) + size * pad
        w = max(2, int(size * 7 / 64 * (1 - 2 * pad)))
        dr.line([(k(20), k(15)), (k(20), k(49))], fill="white", width=w); dr.line([(k(20), k(32)), (k(38), k(15))], fill="white", width=w)
        dr.line([(k(26), k(27)), (k(40), k(49))], fill="white", width=w)
        r = 5 * size / 64 * (1 - 2 * pad); dr.ellipse([k(47) - r, k(47) - r, k(47) + r, k(47) + r], fill=(255, 210, 31))
        return im
    for n, sz, pad in [("icon-192.png", 192, 0.06), ("icon-512.png", 512, 0.06), ("maskable-512.png", 512, 0.16), ("apple-touch-icon.png", 180, 0.06)]:
        icon(sz, pad).save(os.path.join(d, n))
    man = {"name": SITE, "short_name": SITE, "description": "Industrial and business supplies: one quote, GST invoice, delivery across India",
           "id": "/", "start_url": "/?source=app", "scope": "/", "display": "standalone", "background_color": "#ffffff", "theme_color": "#d9232d", "lang": "en-IN",
           "categories": ["business", "shopping"],
           "icons": [{"src": "/assets/app/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/assets/app/icon-512.png", "sizes": "512x512", "type": "image/png"},
                     {"src": "/assets/app/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}],
           "shortcuts": [{"name": "Track order", "url": "/track-order/"}, {"name": "Quote cart", "url": "/cart/"}, {"name": "Bulk order", "url": "/bulk-order/"}]}
    open(os.path.join(M.OUT, "manifest.webmanifest"), "w").write(json.dumps(man, indent=1))
    shutil.copy(os.path.join(M.B.ROOT, "src/mart_assets/sw.js"), os.path.join(M.OUT, "sw.js"))


def app_page():
    main = f"""<main class="km-wrap km-narrow2">{M.crumbs([("App", None)])}<h1>{SITE} app</h1>
<section class="km-sec km-appbox"><div><h2>Industrial supplies in your pocket</h2><p>Install {SITE} on your phone in two taps. It opens full screen from your home screen, keeps your cart, wishlist and account, and shows pages you opened even when you are offline.</p>
<div class="km-apps"><button type="button" class="km-store" data-km-install="android"><span>▶</span><span><small>Install the app on</small>Android</span></button><button type="button" class="km-store" data-km-install="ios"><span>📱</span><span><small>Install the app on</small>iPhone / iPad</span></button></div>
<p class="km-amsg ok" data-km-installed hidden>✓ {SITE} is installed on this device.</p><div class="km-sample" data-km-help hidden></div>
<p class="km-tiny">Free. Installs straight from this website; no app store download needed. Store apps on Google Play and the App Store are planned.</p></div><span class="km-appart">📲</span></section>
<section class="km-sec"><h2 id="android">Android (Chrome)</h2><ol><li>Tap <b>Install on Android</b> above, then <b>Install</b>.</li><li>No box? Tap <b>⋮</b> at the top right of Chrome, then <b>Install app</b> or <b>Add to Home screen</b>.</li></ol>
<h2 id="iphone">iPhone or iPad (Safari)</h2><ol><li>Open this page in <b>Safari</b>.</li><li>Tap <b>Share</b> (square with an arrow), then <b>Add to Home Screen</b> and <b>Add</b>.</li></ol></section></main>"""
    M.page("app/index.html", f"{SITE} App: Install on Android and iPhone", f"Install the free {SITE} app on Android or iPhone: track orders, quote cart and wishlist for industrial and business supplies.", main, M.crumbs_ld([("App", None)]))


# ------------------------------------------------------------------ wire it into mart.py
_orig_utility, _orig_extra = M.utility_pages, M.extra_pages
_orig_product_page = M.page


def utility_pages():
    _orig_utility(); account_page(); track_page()


def extra_pages():
    _orig_extra(); base_pages(); popular_page(); app_page(); app_files()


def page(rel, title, desc, main, extra_ld="", index=True):
    if rel.startswith("p/"):
        pid = rel.split("-")[-1].split("/")[0].upper()
        main = main.replace('<main class="km-wrap km-pdp">', f'<main class="km-wrap km-pdp" data-pid="{pid}">', 1)
        main = main.replace('<div class="km-gal"', f'<button type="button" class="km-wish km-wish-big" data-wish="{pid}" aria-label="Add to wishlist">♡</button><div class="km-gal"', 1)
    return _orig_product_page(rel, title, desc, main, extra_ld, index)


M.header, M.footer, M.card, M.home = header, footer, card, home
M.utility_pages, M.extra_pages, M.page = utility_pages, extra_pages, page

if __name__ == "__main__":
    import sys as _sys
    import mart_shop
    mart_shop.install(M, D, _sys.modules[__name__])
    M.build()
