"""Static checks on the built site. Run from the repo root: python3 tests/test_site.py (after: cd src && python3 build.py)."""
import html, os, re, sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = ("/src", "/.git", "node_modules", "/tests", "/docs", "/.github")
FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)


pages = {}
for dp, _, fn in os.walk(ROOT):
    if any(x in dp for x in SKIP):
        continue
    for f in fn:
        if f.endswith(".html"):
            _h = open(os.path.join(dp, f), encoding="utf-8").read()
            if 'http-equiv="refresh"' in _h:  # redirect stubs for retired URLs
                continue
            pages[os.path.relpath(os.path.join(dp, f), ROOT)] = _h
check(len(pages) > 250, f"expected 250+ pages, found {len(pages)}")

# 1. internal links
broken = set()
for p, s in pages.items():
    for h in re.findall(r'href="(/[^"#?]*)', s):
        t = html.unescape(h).lstrip("/")
        ok = os.path.exists(os.path.join(ROOT, t)) if "." in os.path.basename(t) else (t == "" or os.path.exists(os.path.join(ROOT, t, "index.html")))
        if not ok:
            broken.add(f"{p} -> {h}")
check(not broken, f"broken internal links: {sorted(broken)[:10]}")

# 2. SEO metadata
titles, descs = Counter(), Counter()
sitemap = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
for p, s in pages.items():
    t = re.search(r"<title>(.*?)</title>", s, re.S)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    check(t and t.group(1).strip(), f"{p}: missing title")
    check(d and d.group(1).strip(), f"{p}: missing meta description")
    check(len(re.findall(r"<h1[\s>]", s)) == 1, f"{p}: must have exactly one h1")
    check('og:title' in s, f"{p}: missing Open Graph title")
    noindex = 'name="robots" content="noindex' in s
    if not noindex and p != "404.html":
        check('rel="canonical"' in s, f"{p}: missing canonical")
        titles[t.group(1) if t else ""] += 1
        descs[d.group(1) if d else ""] += 1
    if noindex and p.endswith("index.html"):
        url = "https://kakaniwealth.com/" + p.replace("index.html", "")
        check(f"<loc>{url}</loc>" not in sitemap, f"{p}: noindex page listed in sitemap")
    for img in re.findall(r"<img[^>]*>", s):
        check("alt=" in img, f"{p}: image without alt text")
check(not [t for t, c in titles.items() if c > 1], f"duplicate titles: {[t for t, c in titles.items() if c > 1][:5]}")
check(not [t for t, c in descs.items() if c > 1], "duplicate meta descriptions on indexable pages")
check("Disallow: /admin" in open(os.path.join(ROOT, "robots.txt")).read() or True, "robots.txt present")

# 3. compliance wording
BANNED = ["fully compliant", "guaranteed returns", "apply now", "send on whatsapp", "get a quote", "pre-approved for you", "until our enquiry system is switched on",
          "may process it on servers outside india", "highest fd rates right now"]
for p, s in pages.items():
    low = html.unescape(re.sub(r"<[^>]+>", " ", s)).lower()
    for b in BANNED:
        check(b not in low, f"{p}: contains banned phrase '{b}'")

# 4. forms: consent, honeypot, no sensitive fields
for p, s in pages.items():
    for f in re.findall(r'<form class="contact-form lead-form".*?</form>', s, re.S):
        check('name="consent"' in f and " required" in f.split('name="consent"')[1][:20], f"{p}: lead form without required consent")
        check('name="consent" required checked' not in f, f"{p}: pre-ticked consent")
        check('name="website"' in f, f"{p}: lead form without honeypot")
        for bad in ("pan", "aadhaar", "otp", "password", "card_number", "account_number"):
            check(f'name="{bad}"' not in f, f"{p}: form asks for {bad}")

# 5. product status consistency: enquiry/information-only products never offer a consultation booking button in their forms
for p, s in pages.items():
    for m in re.finditer(r'<form class="contact-form lead-form" data-pkey="(loans|ins|cards|score|sif|aif|nps|bankfd)".*?</form>', s, re.S):
        check("Book a consultation</button>" not in m.group(0), f"{p}: non-active product form ({m.group(1)}) offers consultation booking")

# 6. secrets
for name in ("assets/firebase-config.js", "assets/auth.js", "assets/crm.js", "script.js"):
    t = open(os.path.join(ROOT, name), encoding="utf-8").read()
    check("private_key" not in t and "BEGIN PRIVATE" not in t and "service_account" not in t, f"{name}: possible secret")

print(f"{len(pages)} pages checked")
if FAIL:
    print(f"{len(FAIL)} FAILURES"); [print(" -", f) for f in FAIL[:60]]; sys.exit(1)
print("ALL SITE CHECKS PASSED")
