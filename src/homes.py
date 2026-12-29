"""Build kakanihomes.com (Kakani Homes) from the property section, as a separate static site.

    cd src && python3 homes.py /home/claude/kakani-homes

Square Yards-style layout in our own design and words. Enquiry-only: Kakani Homes is not a RERA-registered agent.
Leads go to the same Firebase project as kakaniwealth.com, so they appear in the same CRM.
"""
import os
import re
import shutil
import sys

import build as B
import market as M
import nav as N

SITE = "Kakani Homes"
DOMAIN = "https://kakanihomes.com"
WEALTH = "https://kakaniwealth.com"
LEGAL = "Pritesh Kakani (trading as Kakani Financial Services)"
PHONE, TEL, EMAIL, WA = "+91 86183 02179", "+918618302179", "priteshkakani@outlook.com", "https://wa.me/918618302179"
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(B.ROOT), "kakani-homes")
# first path segments that live on kakanihomes.com; every other site link goes to kakaniwealth.com
LOCAL = {"calculators", "blog", "tools", "app", "search", "sale", "rent", "listing", "post", "requirement", "rera-check", "affordability-calculator", "rent-vs-buy-calculator",
         "manage", "finance", "interiors", "about", "privacy", "terms", "assets", "city", "cities", "partner-with-us", "shortlist", "compare", "styles.css", "script.js", "homes.css", "manifest.webmanifest", "sw.js"}
WRITTEN = []
CITIES = ["Mumbai", "Thane", "Navi Mumbai", "Pune", "Ahilyanagar", "Nashik", "Bengaluru", "Hyderabad"]
slug = lambda c: c.lower().replace(" ", "-")
CITY_ICON = {"Mumbai": "🌉", "Thane": "🏞️", "Navi Mumbai": "🏙️", "Pune": "🏯", "Ahilyanagar": "🏰", "Nashik": "🍇", "Bengaluru": "🌳", "Hyderabad": "🕌"}
NOTE = ("Kakani Homes is <b>not a RERA-registered real estate agent</b>, builder or broker. We do not market projects or charge brokerage. "
        "Listings are posted by owners and reviewed only for completeness, not verified for title, approvals or price. Check documents and, "
        "for new projects, RERA registration on the official state portal before you pay anything.")


def links(html):
    html = html.replace('"/property/"', '"/"').replace("'/property/'", "'/'").replace("/property/", "/")

    def fix(m):
        attr, path = m.group(1), m.group(2)
        seg = path.lstrip("/").split("/")[0].split("?")[0].split("#")[0]
        if seg == "calculators":
            import homes_tools as _HT
            parts = path.strip("/").split("/")
            if len(parts) < 2 or parts[1].split("?")[0] not in {s for _k, _n, s, _g, _d in _HT.HCALCS}:
                return f'{attr}="{WEALTH}{path}"'
        if path in ("/", "") or path.startswith("//") or seg in LOCAL or seg.endswith("-real-estate") or seg.startswith("?") or seg.startswith("#"):
            return m.group(0)
        return f'{attr}="{WEALTH}{path}"'
    return re.sub(r'(href|action)="(/[^"]*)"', fix, html)


# ---------------------------------------------------------------- chrome
def nav():
    import homes_extra as X
    cities, interiors = X.nav_panes()
    base = {p[0]: p for p in [p for p in N.NAV if p[0] == "Property"][0][1]}
    mg = base["Manage"]; fin = base["Finance"]; sell = base["Sell"]; tools = base["Tools"]
    manage = ("Manage", mg[1], mg[2] + [("Sell or rent out", sell[2][0][1])])
    finance = ("Finance", fin[1], fin[2] + [("Calculators", tools[2][0][1])])
    pros = ("Partners", "/partner-with-us/", [
        ("Partner with us", [("/partner-with-us/", "Channel partners"), ("/partner-with-us/", "Home loan DSAs"), ("/partner-with-us/", "Interior designers"), ("/partner-with-us/", "Service vendors")]),
        ("Owners and builders", [("/property/post/", "Post property FREE"), ("/property/rera-check/", "RERA check guide"), ("/property/manage/", "Property management")]),
    ])
    res = ("Tools", "/tools/", [
        ("Calculators", [("/calculators/stamp-duty-calculator/", "Stamp duty"), ("/calculators/home-loan-emi-calculator/", "Home loan EMI"), ("/calculators/home-loan-eligibility-calculator/", "Home loan eligibility"), ("/calculators/area-converter/", "Area converter"), ("/calculators/carpet-area-calculator/", "Carpet area"), ("/calculators/capital-gains-calculator/", "Capital gains"), ("/calculators/rental-yield-calculator/", "Rental yield"), ("/tools/", "All tools")]),
        ("Guides", [("/blog/home-buying-process-india/", "Home buying process"), ("/blog/property-documents-checklist/", "Documents checklist"), ("/blog/stamp-duty-and-registration-charges/", "Stamp duty explained"), ("/blog/rent-agreement-guide/", "Rent agreement guide"), ("/blog/nri-buying-property-india/", "NRI guide"), ("/blog/", "Property blog")]),
    ])
    panes = [cities, base["Buy"], base["Rent"], manage, finance, interiors, res, pros]
    out = []
    for name, url, cols in panes:
        label = name
        body = "".join(f'<div class="mega-col"><p class="mega-h">{h}</p>' + "".join(f'<a href="{u}">{t}</a>' for u, t in items if u != "/property/" and not (name in ("Tools", "Finance") and "interiors" in u)) + "</div>" for h, items in cols)
        out.append(f'<div class="nav-dd mega-dd"><button class="nav-link dd-toggle" type="button" aria-expanded="false">{label} <span class="caret">▾</span></button>'
                   f'<div class="dd-menu mega cols-{len(cols)}">{body}</div></div>')
    out.insert(len(out) - 1, '<a class="nav-link kh-blog-link" href="/blog/">Blog</a>')
    return "\n          ".join(out)


def header():
    return f"""    <header class="site-header kh-header" id="top"><div class="wrap header-inner">
        <a class="brand" href="/"><span class="brand-mark kh-mark">H</span><span class="brand-text"><span class="brand-name">{SITE}</span><span class="brand-tag">Homes direct from owners</span></span></a>
        <nav class="nav" id="primary-nav" aria-label="Primary">
          {nav()}
          <a class="nav-link kh-mob-only" href="/post/">Post property FREE</a><a class="nav-link kh-mob-only" href="/partner-with-us/">Partner with us</a>
        </nav>
        <div class="kh-cta">
          <a class="sy-hbtn" href="/partner-with-us/">Partner with Us</a>
          <a class="sy-hbtn" href="/post/">Sell or Rent Property</a>
          <a class="kh-icon-btn kh-sl" href="/shortlist/" aria-label="Shortlisted properties" title="Shortlisted properties"><span aria-hidden="true">♡</span><i class="kh-sl-count" hidden>0</i><em>Shortlist</em></a>
          <button type="button" class="kh-icon-btn kh-login-btn" data-kh-login><span aria-hidden="true">👤</span><em>Login</em></button>
          <div class="kh-acct" hidden><button type="button" class="kh-acct-btn" aria-expanded="false" aria-haspopup="true"><span class="kh-acct-ini">U</span><em class="kh-acct-name">Account</em> ▾</button>
            <div class="kh-acct-menu" hidden role="menu"><p class="kh-acct-email"></p><a href="/shortlist/" role="menuitem">♡ My shortlist</a><a href="/post/" role="menuitem">📢 Post property</a><a href="/requirement/" role="menuitem">📝 Post requirement</a><button type="button" id="kh-logout" role="menuitem">Log out</button></div></div>
        </div>
        <a class="kh-icon-btn kh-sl kh-mob-sl" href="/shortlist/" aria-label="Shortlisted properties"><span aria-hidden="true">♡</span><i class="kh-sl-count" hidden>0</i></a>
        <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-nav" aria-label="Open menu"><span></span><span></span><span></span></button>
      </div></header>
"""


LOGIN = """    <div class="kh-modal" id="kh-login" hidden role="dialog" aria-modal="true" aria-labelledby="kh-login-h"><div class="kh-modal-box">
      <button type="button" class="kh-modal-x" data-kh-close aria-label="Close">×</button>
      <div class="kh-modal-side"><b>Kakani Homes</b><ul><li>♡ Save properties on every device</li><li>📢 Track the property you posted</li><li>⚡ Faster enquiries, details filled in</li></ul></div>
      <div class="kh-modal-main"><h2 id="kh-login-h">Login or sign up</h2><p>Use your Google account. We never post anything for you.</p>
        <button type="button" class="kh-google" id="kh-google"><svg width="18" height="18" viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.9 1.2 8 3.1l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.9 1.2 8 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 38.2 44 33 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg>Continue with Google</button>
        <p class="kh-login-msg" id="kh-login-msg" role="status"></p>
        <p class="small-note">Mobile OTP login is coming soon. By continuing you agree to our <a href="/terms/">Terms</a> and <a href="/privacy/">Privacy policy</a>.</p></div>
    </div></div>
"""


def footer():
    col = lambda h, items: f'<div><h2 class="sy-fh">{h}</h2>' + "".join(f'<a href="{u}">{t}</a>' for u, t in items) + "</div>"
    cities = [(f"/{c.lower().replace(' ', '-')}-real-estate/", f"{c} Real Estate") for c in CITIES]
    return f"""
    <footer class="sy-footer"><div class="wrap sy-fgrid">
        {col("Company", [("/about/", "About Us"), ("/partner-with-us/", "Partner with Us"), ("/about/#contact", "Contact Us"), ("/terms/", "Terms and Conditions"), ("/privacy/", "Privacy Policy"), (WEALTH + "/legal/grievance-redressal/", "Grievances")])}
        {col("Network Sites", [(WEALTH + "/", "Kakani Wealth"), (WEALTH + "/loans/", "Loans"), (WEALTH + "/insurance/", "Insurance"), (WEALTH + "/mutual-funds/", "Mutual Funds")])}
        {col("For Professionals", [("/partner-with-us/", "Channel Partners"), ("/partner-with-us/", "Home Loan DSAs"), ("/partner-with-us/", "Interior Designers"), ("/post/", "List Property FREE")])}
        {col("Tools and Resources", [("/tools/", "All Tools and Resources"), ("/calculators/stamp-duty-calculator/", "Stamp Duty Calculator"), ("/calculators/home-loan-emi-calculator/", "Home Loan EMI Calculator"), ("/calculators/home-loan-eligibility-calculator/", "Home Loan Eligibility"), ("/calculators/area-converter/", "Area Converter"), ("/calculators/capital-gains-calculator/", "Capital Gains Calculator"), ("/affordability-calculator/", "Affordability Calculator"), ("/rent-vs-buy-calculator/", "Rent vs Buy Calculator"), ("/interiors/home-interior-cost-calculator/", "Interior Cost Calculator"), ("/rera-check/", "RERA Check Guide"), ("/blog/", "Property Blog"), ("/app/", "Get the App")])}
        {col("Cities", cities)}
      </div>
      <div class="wrap sy-fbottom"><a class="brand brand-light" href="/"><span class="brand-mark kh-mark">H</span><span class="brand-text"><span class="brand-name">{SITE}</span></span></a>
        <p>© 2026 {SITE} · a brand of {LEGAL} · 108, Bhagirathi, Renavikar Nagar, Savedi, Ahilyanagar 414003 · <a href="tel:{TEL}">{PHONE}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <p class="sy-fnote">{NOTE}</p></div>
    </footer>
    <a class="wa-float" href="{WA}" target="_blank" rel="noopener noreferrer" aria-label="Chat on WhatsApp"><svg viewBox="0 0 24 24" width="28" height="28" fill="#fff" aria-hidden="true"><path d="M12 2a10 10 0 00-8.6 15.1L2 22l5-1.3A10 10 0 1012 2zm5.4 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .1-3.3-.8-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.9 2c.1.2.1.4 0 .5l-.4.6c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.7-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg></a>
"""


SHORT_T = {"Property Search: Flats, Houses and Plots for Sale and Rent": "Search Flats, Houses and Plots for Sale and Rent",
           "Home Affordability Calculator: How Much House Can I Afford?": "Home Affordability Calculator",
           "Property Management: Rent Agreement, Tenant Verification, NRI Care": "Property Management and Rental Services",
           "Partner with Kakani Homes: Brokers, Loan DSAs, Interior Designers": "Partner with Us: Brokers, Loan DSAs, Designers"}


def seo_text(title, desc):
    title = title.replace("| Kakani Wealth", f"| {SITE}").replace("Kakani Wealth", SITE)
    head, _, tail = title.partition(" | ")
    head = SHORT_T.get(head, head)
    head = re.sub(r"^(.+) Real Estate: Flats, Houses and Plots for Sale and Rent$", r"\1 Property: Buy and Rent Flats, Houses, Plots", head)
    title = head + (" | " + tail if tail else "")
    desc = desc.replace("Kakani Wealth", SITE)
    if len(desc) > 160:
        desc = desc[:155].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    if len(desc) < 70:
        desc = (desc.rstrip(".") + ". Owner listings, home loan help and no brokerage at Kakani Homes.")[:160]
    return title, desc


def page(title, desc, main, body_attr=""):
    title, desc = seo_text(title, desc)
    return f"""<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <script>if(location.protocol==="http:"&&/kakanihomes[.]com$/.test(location.hostname)){{location.replace("https://kakanihomes.com"+location.pathname+location.search+location.hash)}}</script>
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{title}</title>
    <meta name="description" content="{desc.replace('Kakani Wealth', SITE)}" />
    <link rel="canonical" href="__PAGEURL__" />
    <meta property="og:type" content="website" /><meta property="og:site_name" content="{SITE}" /><meta property="og:locale" content="en_IN" />
    <meta property="og:url" content="__PAGEURL__" /><meta property="og:title" content="{title}" /><meta property="og:description" content="{desc}" />
    <meta property="og:image" content="{DOMAIN}/assets/og.png" /><meta property="og:image:width" content="1200" /><meta property="og:image:height" content="630" />
    <meta name="twitter:card" content="summary_large_image" /><meta name="twitter:image" content="{DOMAIN}/assets/og.png" />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <link rel="preload" href="/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin />
    <link rel="preload" href="/assets/fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin />
    <link rel="stylesheet" href="/styles.css?v={B._v('styles.css')}" />
    <link rel="stylesheet" href="/homes.css?v=__HV__" />
    <script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"{SITE}","legalName":"Kakani Financial Services","url":"{DOMAIN}/","telephone":"+91-8618302179","email":"{EMAIL}","founder":{{"@type":"Person","name":"Pritesh Kakani"}},"address":{{"@type":"PostalAddress","addressLocality":"Ahilyanagar","addressRegion":"Maharashtra","addressCountry":"IN"}},"areaServed":{{"@type":"Country","name":"India"}}}}</script>
    <meta name="theme-color" content="#0b0b0b" />
    <script>window.KH_SITE = true;</script>
    <link rel="icon" href="/assets/kh-icon.svg" type="image/svg+xml" />
    <link rel="manifest" href="/manifest.webmanifest" />
    <link rel="apple-touch-icon" href="/assets/app/apple-touch-icon.png" />
    <meta name="apple-mobile-web-app-capable" content="yes" /><meta name="mobile-web-app-capable" content="yes" />
    <meta name="apple-mobile-web-app-title" content="Kakani Homes" /><meta name="apple-mobile-web-app-status-bar-style" content="black" />
    <script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebSite","name":"{SITE}","url":"{DOMAIN}/","potentialAction":{{"@type":"SearchAction","target":"{DOMAIN}/search/?q={{search_term_string}}","query-input":"required name=search_term_string"}}}}</script>
__LD__
  </head>
  <body class="kh"{body_attr}>
{header()}
{main}
{footer()}
{LOGIN}
    <script src="/assets/khsite.js?v=__KSV__" defer></script>
    <script src="/assets/analytics.js?v={B._v('assets/analytics.js')}" defer></script>
    <script src="/script.js?v={B._v('script.js')}" defer></script>
    <script src="/assets/firebase-config.js?v={B._v('assets/firebase-config.js')}" defer></script>
    <script type="module" src="/assets/auth.js?v={B._v('assets/auth.js')}"></script>
  </body>
</html>
"""


def disclaimer(extra=""):
    return f'      <section class="regulatory"><div class="wrap"><p>{NOTE}</p><p>{SITE} is a brand of {LEGAL}. Home loans are given only by banks and housing finance companies; approval, rate and amount are the lender\'s decision.</p></div></section>\n'


def hero(eyebrow, h1, lede, crumbs, cta="#apply", cta_text="Enquire Now"):
    trail = " › ".join(f'<a href="{u}">{t}</a>' if u else t for t, u in crumbs if t != "Property" or u)
    return f'''      <section class="sy-hero"><div class="wrap"><p class="sy-crumbs"><a href="/">Home</a>{" › " + trail if trail else ""}</p><h1>{h1}</h1><p>{lede}</p></div></section>'''


def redirect(rel, to):
    path = os.path.join(OUT, rel); os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved | {SITE}</title><link rel="canonical" href="{DOMAIN}{to}"><meta name="robots" content="noindex, follow"><meta http-equiv="refresh" content="0; url={to}"><script>location.replace("{to}"+location.search)</script></head><body><p>This page moved to <a href="{to}">{DOMAIN}{to}</a>.</p></body></html>')


def city_landing():
    import homes_city as C
    for c in C.X.CITY:
        main, faq, state = C.page_html(c)
        main += f'''
    <script src="/assets/propsamples.js?v={B._v("assets/propsamples.js")}" defer></script>
    <script src="/assets/property.js?v=__PJV__" defer></script>'''
        html = page(f"{c} Real Estate: Buy, Rent and Sell Property in {c} | {SITE}",
                    f"{c} real estate: search flats, houses and plots for sale and rent in {c}, {state}. Top localities, home loan help and owner listings with no brokerage.", main)
        ld = f'    <script type="application/ld+json">{ld_breadcrumb([("Cities", "/cities/"), (c + " Real Estate", None)])}</script>\n    <script type="application/ld+json">{ld_faq(faq)}</script>'
        write(f"{C.slug(c)}-real-estate/index.html", html.replace("__LD__", ld))


def compare_page():
    main = f'''    <main class="sy-main"><section class="sy-hero2"><div class="wrap"><p class="sy-crumbs"><a href="/">Home</a> › Compare</p><h1>Compare properties</h1><p>Up to 3 properties, side by side.</p></div></section>
      <section class="section"><div class="wrap"><span id="kh-props" hidden></span><div id="kh-compare"><p class="small-note">Loading…</p></div></div></section>
{disclaimer()}    </main>
    <script src="/assets/propsamples.js?v={B._v("assets/propsamples.js")}" defer></script>
    <script src="/assets/property.js?v=__PJV__" defer></script>'''
    html = page(f"Compare Properties | {SITE}", "Compare up to three properties side by side: price, price per sq ft, area, status and amenities.", main)
    html = html.replace('<meta name="robots" content="index, follow, max-image-preview:large" />', '<meta name="robots" content="noindex, follow" />')
    write("compare/index.html", html.replace("__LD__", ""))


def wa_qr(path):
    import segno
    segno.make("https://wa.me/918618302179?text=" + "Hi%20Kakani%20Homes%2C%20please%20send%20me%20new%20listings", error="m").save(path, scale=4, border=2, dark="#0b0b0b")


def shortlist_page():
    main = f'''    <main class="sy-main"><section class="sy-hero"><div class="wrap"><p class="sy-crumbs"><a href="/">Home</a> › Shortlist</p><h1>Your shortlist</h1><p>Properties you saved with ♡. <span id="kh-sl-n"></span></p></div></section>
      <section class="section"><div class="wrap"><p class="small-note kh-sl-hint">Saved on this device. <button type="button" class="link-btn" data-kh-login>Log in</button> to keep your shortlist on every device.</p>
        <span id="kh-props" hidden></span><div id="kh-shortlist" class="sy-list"><p class="small-note">Loading…</p></div></div></section>
{disclaimer()}    </main>
    <script src="/assets/propsamples.js?v={B._v("assets/propsamples.js")}" defer></script>
    <script src="/assets/property.js?v=__PJV__" defer></script>'''
    html = page(f"Your Shortlist | {SITE}", "Properties you saved on Kakani Homes. Log in to keep your shortlist on every device.", main)
    html = html.replace('<meta name="robots" content="index, follow, max-image-preview:large" />', '<meta name="robots" content="noindex, follow" />')
    write("shortlist/index.html", html.replace("__LD__", ""))


def ld_breadcrumb(items):
    import json
    el = [{"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"}]
    for i, (t, u) in enumerate(items, 2):
        d = {"@type": "ListItem", "position": i, "name": re.sub("<[^>]+>", "", t)}
        if u:
            d["item"] = DOMAIN + u if u.startswith("/") else u
        el.append(d)
    return json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": el}, ensure_ascii=False)


def ld_faq(faq):
    import json
    return json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in faq]}, ensure_ascii=False)


def svc(rel, title, desc, h1, lede, body, crumb, faq=None, js=None):
    main = f'''    <main class="sy-main"><section class="sy-hero"><div class="wrap"><p class="sy-crumbs"><a href="/">Home</a>{"".join(f" › <a href={chr(34)}{u}{chr(34)}>{t}</a>" if u else f" › {t}" for t, u in crumb)}</p><h1>{h1}</h1><p>{lede}</p></div></section>
      <section class="section"><div class="wrap">{body}</div></section>
{disclaimer()}    </main>'''
    if js:
        main += f'\n    <script src="/assets/{js}.js?v=__KCV__" defer></script>'
    if "pr-latest" in body:
        main += f'''
    <script src="/assets/propsamples.js?v={B._v("assets/propsamples.js")}" defer></script>
    <script src="/assets/property.js?v=__PJV__" defer></script>'''
    html = page(title, desc, main)
    ld = f'    <script type="application/ld+json">{ld_breadcrumb(crumb)}</script>' + (f'\n    <script type="application/ld+json">{ld_faq(faq)}</script>' if faq else "")
    write(rel, html.replace("__LD__", ld))


SEO_CITY = re.compile(r"^(sale|rent)/(apartments|property|villas)-for-(sale|rent)-in-([a-z-]+)/index\.html$")


def write(rel, html):
    html = html.replace("<!--KH_APP-->", POCKET)
    if rel.startswith("property/"):
        rel = rel[len("property/"):]
    if rel == "index.html" and WRITTEN.count("index.html") == 0 and "kh-home" not in html:
        return  # the property hub is replaced by the Kakani Homes home page
    m = SEO_CITY.match(rel[len("property/"):] if rel.startswith("property/") else rel)
    if m:
        kind, purpose, cs = m.group(2), m.group(3), m.group(4)
        city = cs.replace("-", " ").title()
        what = {"apartments": "flats and apartments", "property": "flats, houses and plots", "villas": "independent houses and villas"}[kind]
        html = html.replace('    <meta name="robots" content="noindex, follow" />\n', "")
        seo = (f'<section class="kh-seo"><h2>{what.capitalize()} for {purpose} in {city}</h2><p>Browse {what} for {purpose} in {city} directly from owners, with no brokerage. '
               f'Filter by locality, BHK, budget and furnishing, or switch to the map view to see where each home is. '
               f'{"Before you buy, check the title documents and, for under-construction homes, the project&#39;s RERA registration; get your home loan eligibility in advance." if purpose == "sale" else "Before you rent, read the leave and licence agreement, agree the deposit in writing and complete police verification."}</p>'
               f'<p>See <a href="/{cs}-real-estate/">{city} real estate guide</a> · <a href="/{"rent" if purpose == "sale" else "sale"}/apartments-for-{"rent" if purpose == "sale" else "sale"}-in-{cs}/">{"Flats for rent" if purpose == "sale" else "Flats for sale"} in {city}</a> · <a href="/post/">Post your property free</a></p></section>')
        html = html.replace('      <p class="pt-note pr-note">', "      " + seo + '\n      <p class="pt-note pr-note">', 1)
        crumb = [("Buy" if purpose == "sale" else "Rent", f"/search/?purpose={'sell' if purpose == 'sale' else 'rent'}"), (city, f"/{cs}-real-estate/"), (f"{what.capitalize()} for {purpose}", None)]
        html = html.replace("__LD__", f'    <script type="application/ld+json">{ld_breadcrumb(crumb)}</script>')
    html = html.replace("__LD__", "")
    if 'content="noindex' in html:
        html = html.replace('    <meta name="robots" content="index, follow, max-image-preview:large" />\n', "")
    html = links(html)
    url = DOMAIN + "/" + ("" if rel == "index.html" else rel.replace("index.html", ""))
    html = html.replace("__PAGEURL__", url)
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(html)
    WRITTEN.append(rel)


# ---------------------------------------------------------------- pages of our own
def home():
    city_opts = "".join(f"<option>{c}</option>" for c in CITIES)
    tabs = [("sell", "Buy", ""), ("rent", "Rent", ""), ("sell", "Commercial", "Shop / showroom"), ("sell", "Plots", "Plot / land")]
    tab_html = "".join(f'<button type="button" class="kh-tab{" is-on" if i == 0 else ""}" data-purpose="{p}" data-type="{t}">{n}</button>' for i, (p, n, t) in enumerate(tabs))
    popular = [("2 BHK in Pune", "/search/?purpose=sell&city=Pune&bhk=2"), ("Flats for rent in Mumbai", "/rent/apartments-for-rent-in-mumbai/"), ("Under ₹50 lakh", "/search/?purpose=sell&max=5000000"),
               ("Villas in Bengaluru", "/sale/villas-for-sale-in-bengaluru/"), ("Ready to move", "/search/?purpose=sell&age=ready"), ("Furnished rentals", "/search/?purpose=rent&furnish=Furnished")]
    cities = "".join(f'<a class="kh-city" href="/{slug(c)}-real-estate/"><span aria-hidden="true">{CITY_ICON[c]}</span><b>{c}</b><small class="kh-cl"><i>Buy</i> · <i>Rent</i></small></a>' for c in CITIES)
    services = [("🏦", "Home loans", "Compare lenders' published rates and check eligibility in a minute.", "/finance/"),
                ("🛋️", "Interiors", "Estimate your interior budget by home size and finish.", "/interiors/"),
                ("🔑", "Manage property", "Rent agreements, tenant checks and NRI property care.", "/manage/"),
                ("📢", "Post property free", "Sell or rent out without brokerage. Your number stays private.", "/post/"),
                ("⚖️", "Rent or buy?", "See which leaves you better off over your stay.", "/rent-vs-buy-calculator/"),
                ("✅", "RERA check", "Verify a project on the official state portal.", "/rera-check/")]
    svc = "".join(f'<a class="kh-svc" href="{u}"><span aria-hidden="true">{i}</span><b>{t}</b><p>{d}</p><em>Explore ›</em></a>' for i, t, d, u in services)
    why = [("🚫", "No brokerage", "We do not charge buyers, tenants or owners."), ("👤", "Owner direct", "Listings come from owners, reviewed before they go live."),
           ("🔒", "Your number stays private", "We share contact details only with consent."), ("🏦", "Loan help", "Free help comparing home loans from banks and HFCs.")]
    why_h = "".join(f'<div class="kh-why"><span aria-hidden="true">{i}</span><b>{t}</b><p>{d}</p></div>' for i, t, d in why)
    faq = [("Do you charge brokerage?", "No. Kakani Homes does not act as a property agent and charges no brokerage or listing fee."),
           ("Are the listings verified?", "We check that a listing is complete and that the person posting it says they are the owner. We do not verify title, approvals, area or price; always check documents yourself or with a lawyer."),
           ("Why do some listings say SAMPLE?", "Those are illustrations that show how search and maps work while owner listings are added. They are not real properties."),
           ("Can you sell my builder project?", "No. Marketing a RERA-registered project needs a RERA agent registration, which we do not hold.")]
    main = f'''    <main class="kh-home">
      <section class="kh-hero"><div class="wrap">
        <h1>Find your next home,<br><span>direct from owners</span></h1>
        <p class="kh-sub">Flats, houses and plots for sale and rent across India. No brokerage.</p>
        <div class="kh-search"><div class="kh-tabs" role="tablist" aria-label="What are you looking for">{tab_html}<a class="kh-tab kh-tab-post" href="/post/">Post property <b>FREE</b></a></div>
          <form class="kh-form" id="kh-form" action="/search/" method="get" role="search">
            <input type="hidden" name="purpose" value="sell"><input type="hidden" name="type" value="">
            <select name="city" aria-label="City"><option value="">All cities</option>{city_opts}</select>
            <input name="q" placeholder="Search by locality, e.g. Baner, Andheri West, Savedi" aria-label="Locality" maxlength="60">
            <select name="bhk" aria-label="BHK"><option value="">BHK</option><option>1</option><option>2</option><option>3</option><option value="4">4+</option></select>
            <button class="btn btn-accent" type="submit">🔍 Search</button></form>
          <p class="kh-pop">Popular: {" ".join(f'<a href="{u}">{t}</a>' for t, u in popular)}</p></div>
      </div></section>

      <section class="section kh-sec"><div class="wrap"><div class="kh-h"><h2>Explore by city</h2><a href="/search/">View all ›</a></div><div class="kh-cities">{cities}</div></div></section>

      <section class="section kh-sec kh-alt"><div class="wrap"><div class="kh-h"><h2>Featured properties</h2><a href="/search/?purpose=sell">See all ›</a></div>
        <p class="sy-sample-note"><b>Sample listings:</b> cards marked <span class="pr-sample">SAMPLE</span> are illustrations, not real properties. Real owner listings appear without this label.</p>
        <div id="pr-latest" class="pr-list kh-feat" data-limit="8"><p class="small-note">Loading…</p></div></div></section>

      <section class="section kh-sec"><div class="wrap"><div class="kh-h"><h2>Everything for your home</h2></div><div class="kh-svcs">{svc}</div></div></section>

      <section class="kh-band"><div class="wrap kh-band-in"><div><h2>Buying a home? Know your loan first.</h2><p>See how much banks may lend you, based on your income and EMIs. Takes a minute; no impact on your credit score.</p></div>
        <a class="btn btn-accent" href="{WEALTH}/loans/check-eligibility/?type=home">Check home loan eligibility</a></div></section>

      <section class="section kh-sec"><div class="wrap"><!--KH_APP--></div></section>
      <section class="section kh-sec"><div class="wrap"><div class="kh-h"><h2>Why Kakani Homes</h2></div><div class="kh-whys">{why_h}</div></div></section>

      <section class="section kh-sec kh-alt"><div class="wrap kh-two">
        <a class="pr-big" href="/post/"><b>Own a property?</b><span>Post it free. We call you, confirm details and publish it without your phone number.</span><i>Post property ›</i></a>
        <a class="pr-big pr-alt" href="/requirement/"><b>Looking for a home?</b><span>Tell us your budget and area; we call you when a matching owner listing comes in.</span><i>Post requirement ›</i></a>
      </div></section>

      <section class="section kh-sec"><div class="wrap"><div class="kh-h"><h2>Questions</h2></div><div class="faq">{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)}</div></div></section>
{disclaimer()}
    </main>
    <script src="/assets/propsamples.js?v={B._v("assets/propsamples.js")}" defer></script>
    <script src="/assets/property.js?v=__PJV__" defer></script>
    <script>document.addEventListener("DOMContentLoaded",function(){{var f=document.getElementById("kh-form");document.querySelectorAll(".kh-tab[data-purpose]").forEach(function(t){{t.addEventListener("click",function(){{document.querySelectorAll(".kh-tab").forEach(function(x){{x.classList.toggle("is-on",x===t)}});f.purpose.value=t.dataset.purpose;f.type.value=t.dataset.type}})}});f.addEventListener("submit",function(){{[].slice.call(f.elements).forEach(function(e){{if(e.name&&!e.value)e.disabled=true}})}})}});</script>'''
    write("index.html", page(f"{SITE}: Buy, Rent and Sell Homes Direct from Owners",
                              "Search owner-posted flats, houses and plots for sale and rent across India with list and map views. Post property free. No brokerage.", main).replace("__LD__", f'    <script type="application/ld+json">{ld_faq(faq)}</script>'))


def app_icon(size, pad=0.0):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (size, size), (11, 11, 11)); d = ImageDraw.Draw(im)
    m = int(size * (0.14 + pad)); r = int(size * 0.16)
    d.rounded_rectangle([m, m, size - m, size - m], r, fill=(255, 210, 31))
    fn = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
    f = ImageFont.truetype(fn, int((size - 2 * m) * 0.7)) if os.path.exists(fn) else ImageFont.load_default()
    d.text((size / 2, size / 2), "H", font=f, fill=(11, 11, 11), anchor="mm")
    return im


def app_files():
    import json, segno
    d = os.path.join(OUT, "assets/app"); os.makedirs(d, exist_ok=True)
    for n, sz, pad in [("icon-192.png", 192, 0), ("icon-512.png", 512, 0), ("maskable-512.png", 512, 0.08), ("apple-touch-icon.png", 180, 0)]:
        app_icon(sz, pad).save(os.path.join(d, n))
    man = {"name": "Kakani Homes", "short_name": "Kakani Homes", "description": "Homes for sale and rent, direct from owners",
           "id": "/", "start_url": "/?source=app", "scope": "/", "display": "standalone", "orientation": "portrait",
           "background_color": "#0b0b0b", "theme_color": "#0b0b0b", "lang": "en-IN", "categories": ["lifestyle", "business"],
           "icons": [{"src": "/assets/app/icon-192.png", "sizes": "192x192", "type": "image/png"},
                     {"src": "/assets/app/icon-512.png", "sizes": "512x512", "type": "image/png"},
                     {"src": "/assets/app/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}],
           "shortcuts": [{"name": "Buy", "url": "/search/?mode=sale"}, {"name": "Rent", "url": "/search/?mode=rent"},
                         {"name": "Shortlist", "url": "/shortlist/"}, {"name": "List property", "url": "/post/"}]}
    open(os.path.join(OUT, "manifest.webmanifest"), "w").write(json.dumps(man, indent=1))
    shutil.copy(os.path.join(B.ROOT, "src/homes_assets/sw.js"), os.path.join(OUT, "sw.js"))
    segno.make("https://kakanihomes.com/app/", error="m").save(os.path.join(OUT, "assets/app-qr.svg"), scale=6, border=2)


POCKET = """<section class="sy-box sy-app" id="kh-app"><div class="sy-app-txt"><h2>Real Estate in your pocket</h2>
<p>With our app, spend less time searching and more time at your dream home. Shortlist, compare and contact owners in one tap.</p>
<div class="sy-app-btns"><button type="button" class="sy-store" data-kh-install="android"><span class="sy-store-ic">&#9654;</span><span><small>Install on</small>Android</span></button>
<button type="button" class="sy-store" data-kh-install="ios"><span class="sy-store-ic">&#128241;</span><span><small>Install on</small>iPhone / iPad</span></button></div>
<p class="sy-app-note" data-kh-installed hidden>&#10003; Kakani Homes is installed on this device.</p>
<div class="sy-app-help" data-kh-help hidden></div>
<p class="sy-app-small">Free. Installs straight from this site, no app store download needed, and takes under 1 MB.</p></div>
<div class="sy-app-qr"><img src="/assets/app-qr.svg" alt="QR code to open the Kakani Homes app page" width="150" height="150" loading="lazy" /><small>Scan with your phone camera</small></div></section>"""


def app_page():
    main = f"""<main class="sy"><section class="sy-hero2"><div class="wrap"><h1>Kakani Homes app</h1><p>Real Estate in your pocket. Install it on Android or iPhone in two taps.</p></div></section>
<div class="wrap sy-stack" style="margin-top:22px">{POCKET}
<section class="sy-box"><h2>How to install</h2><div class="sy-steps2">
<div><h3>Android (Chrome)</h3><ol><li>Tap <b>Install on Android</b> above.</li><li>Tap <b>Install</b> in the box that opens.</li><li>If no box opens: tap <b>&#8942;</b> at the top right, then <b>Install app</b> or <b>Add to Home screen</b>.</li></ol></div>
<div><h3>iPhone or iPad (Safari)</h3><ol><li>Open this page in <b>Safari</b>.</li><li>Tap the <b>Share</b> button (square with an arrow).</li><li>Tap <b>Add to Home Screen</b>, then <b>Add</b>.</li></ol></div>
</div><p>The app opens full screen from your home screen, keeps your shortlist and recent searches, and shows pages you have already opened when you are offline.</p></section></div></main>"""
    write("app/index.html", page("Kakani Homes App: Install on Android and iPhone", "Install the free Kakani Homes app on Android or iPhone. Search, shortlist and compare homes direct from owners.", main))


def og_image(path):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (1200, 630), (11, 31, 58)); d = ImageDraw.Draw(im)
    for y in range(630):
        d.line([(0, y), (1200, y)], fill=(11 + y // 20, 31 + y // 12, 58 + y // 4))
    def f(sz):
        for n in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf"]:
            if os.path.exists(n):
                return ImageFont.truetype(n, sz)
        return ImageFont.load_default()
    d.rounded_rectangle([80, 90, 200, 210], 24, fill=(29, 78, 216)); d.polygon([(105, 160), (140, 125), (175, 160), (175, 190), (105, 190)], fill="white")
    d.text((230, 105), SITE, font=f(72), fill="white"); d.text((232, 190), "Homes direct from owners", font=f(34), fill=(147, 197, 253))
    d.text((80, 330), "Flats, houses and plots for sale and rent", font=f(46), fill="white")
    d.text((80, 400), "No brokerage · Home loan help · Interiors", font=f(38), fill=(226, 232, 240))
    d.text((80, 520), "kakanihomes.com", font=f(36), fill=(249, 115, 22))
    im.save(path)


def simple(rel, title, desc, h1, body):
    main = f'    <main class="sy-main">\n{hero("", h1, "", [])}\n      <section class="section"><div class="wrap prose">{body}</div></section>\n{disclaimer()}    </main>'
    write(rel, page(title, desc, main).replace("__LD__", f'    <script type="application/ld+json">{ld_breadcrumb([(h1, None)])}</script>'))


ICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1d4ed8"/><path d="M14 32 32 16l18 16v18H38V38H26v12H14z" fill="#fff"/></svg>'


def build():
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        if f in (".git", "README.md", "tests", ".github"):
            continue
        p = os.path.join(OUT, f)
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    # assets
    for rel in ["styles.css", "script.js", "assets/auth.js", "assets/firebase-config.js", "assets/propsamples.js", "assets/fonts"]:
        src, dst = os.path.join(B.ROOT, rel), os.path.join(OUT, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copytree(src, dst) if os.path.isdir(src) else shutil.copy(src, dst)
    pj = open(os.path.join(B.ROOT, "assets/property.js")).read().replace("/property/", "/")
    pj = re.sub(r'(["\'])/(loans|calculators|insurance|account|legal)/', r'\1' + WEALTH + r'/\2/', pj)
    open(os.path.join(OUT, "assets/property.js"), "w").write(pj)
    open(os.path.join(OUT, "assets/kh-icon.svg"), "w").write(ICON)
    an = open(os.path.join(B.ROOT, "assets/analytics.js")).read()
    an = re.sub(r'ga4: "G-[A-Z0-9]+"', 'ga4: "G-BQ41RZYMPD"', an); an = re.sub(r'gtm: "GTM-[A-Z0-9]+"', 'gtm: "GTM-PV2V43PJ"', an); an = re.sub(r'clarity: "[a-z0-9]+"', 'clarity: "zusd73ve8s"', an)
    assert "G-BQ41RZYMPD" in an and "GTM-PV2V43PJ" in an and "zusd73ve8s" in an
    open(os.path.join(OUT, "assets/analytics.js"), "w").write(an)
    og_image(os.path.join(OUT, "assets/og.png"))
    wa_qr(os.path.join(OUT, "assets/wa-qr.svg"))
    app_files()
    shutil.copy(os.path.join(B.ROOT, "src/homes.css"), os.path.join(OUT, "homes.css"))
    shutil.copy(os.path.join(B.ROOT, "src/homes_assets/khsite.js"), os.path.join(OUT, "assets/khsite.js"))
    shutil.copy(os.path.join(B.ROOT, "src/homes_assets/khcalc.js"), os.path.join(OUT, "assets/khcalc.js"))
    import hashlib
    hv = hashlib.md5(open(os.path.join(OUT, "homes.css"), "rb").read()).hexdigest()[:8]
    pjv = hashlib.md5(pj.encode()).hexdigest()[:8]

    # patch the shared builders, then reuse the property section
    B.page, B.write, B.disclaimer, M.hero = page, write, disclaimer, hero
    import property as P
    import property2 as P2
    P.NOTE = NOTE
    P.build_all()
    P2.build_all()
    home()
    import homes_extra as X
    import sys as _s
    X.city_pages(_s.modules[__name__], None)
    city_landing()
    shortlist_page()
    compare_page()
    app_page()
    X.interior_pages(_s.modules[__name__])
    import homes_calc as KC
    KC.calc_pages(_s.modules[__name__])
    import homes_tools as HT
    HT.build_all(_s.modules[__name__])
    X.partner_page(_s.modules[__name__])
    simple("about/index.html", f"About {SITE}", f"About {SITE}.", f"About {SITE}",
           f"<p>{SITE} helps people find homes directly from owners and get help with home loans, without brokerage. It is a brand of {LEGAL}, Ahilyanagar, Maharashtra, which also runs <a href=\"{WEALTH}/\">Kakani Wealth</a>.</p><p>{NOTE}</p><p>Contact: <a href=\"tel:{TEL}\">{PHONE}</a> · <a href=\"mailto:{EMAIL}\">{EMAIL}</a></p>")
    simple("privacy/index.html", f"Privacy | {SITE}", "How Kakani Homes handles your data.", "Privacy",
           f"<p>When you send an enquiry, post a property or a requirement, we save your name, mobile and the details you enter so we can call you back. We do not ask for PAN, Aadhaar, bank details or OTPs. We share a buyer's or tenant's contact with an owner only with consent.</p><p>{SITE} uses the same systems and the same privacy policy as Kakani Wealth: read the <a href=\"{WEALTH}/legal/privacy-policy/\">full privacy policy</a>. Analytics run only if you accept cookies.</p>")
    simple("terms/index.html", f"Terms | {SITE}", "Terms of use for Kakani Homes.", "Terms of use",
           f"<p>{NOTE}</p><p>Owners are responsible for the accuracy of their listings. We may edit or remove any listing. Calculators give estimates, not offers. Full terms: <a href=\"{WEALTH}/legal/terms/\">Kakani Wealth terms</a>, which apply to {SITE}.</p>")
    page404 = page(f"Page not found | {SITE}", "Page not found.", f'    <main class="sy-main">{hero("", "Page not found", "", [])}<section class="section"><div class="wrap"><p>That page does not exist. <a href="/">Go to the home page</a> or <a href="/search/">search properties</a>.</p></div></section></main>')
    open(os.path.join(OUT, "404.html"), "w").write(links(page404.replace("__LD__", "").replace('<meta name="robots" content="index, follow, max-image-preview:large" />', '<meta name="robots" content="noindex" />')).replace("__PAGEURL__", DOMAIN + "/404.html"))

    for rel in WRITTEN:
        ksv = hashlib.md5(open(os.path.join(OUT, "assets/khsite.js"), "rb").read()).hexdigest()[:8]
        p = os.path.join(OUT, rel); h = open(p).read().replace("__HV__", hv).replace("__PJV__", pjv).replace("__KSV__", ksv).replace("__KCV__", hashlib.md5(open(os.path.join(OUT, "assets/khcalc.js"), "rb").read()).hexdigest()[:8])
        h = re.sub(r'/assets/property\.js\?v=[0-9a-f]+', f"/assets/property.js?v={pjv}", h)
        open(p, "w").write(h)
    # sitemap: index pages only (noindex pages excluded)
    urls = [r for r in WRITTEN if 'content="noindex' not in (_t := open(os.path.join(OUT, r)).read()) and 'rel="canonical" href="https://kakaniwealth.com' not in _t]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{DOMAIN}/{'' if r == 'index.html' else r.replace('index.html', '')}</loc></url>\n" for r in sorted(set(urls))) + "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    open(os.path.join(OUT, "CNAME"), "w").write("kakanihomes.com\n")
    open(os.path.join(OUT, "google2b800e67a8d24e23.html"), "w").write("google-site-verification: google2b800e67a8d24e23.html")  # Search Console
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    print(f"wrote {len(WRITTEN)} pages to {OUT}; sitemap {len(set(urls))} urls")
    import linkpage; print("wrote", linkpage.write(OUT, "homes"))


if __name__ == "__main__":
    build()
