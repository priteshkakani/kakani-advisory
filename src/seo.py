"""Build-time SEO additions: BreadcrumbList and Article structured data, sharper short titles, noindex for utility pages."""
import datetime
import html as H
import json
import re

GUIDE_ROOTS = ("loans", "insurance", "mutual-funds", "bonds", "fixed-deposits", "credit-cards", "credit-score", "services", "learn", "nps")
NOINDEX = ("404.html", "offline/", "admin/", "login/", "account/", "partner-portal/")
SECTION_NAMES = {"loans": "Loans", "insurance": "Insurance", "mutual-funds": "Mutual Funds", "bonds": "Bonds", "fixed-deposits": "Fixed Deposits",
                 "credit-cards": "Credit Cards", "credit-score": "Credit Score", "services": "Services", "calculators": "Calculators", "legal": "Legal",
                 "learn": "Learn", "investments": "Investments", "nps": "NPS", "about": "About", "raipur": "Raipur", "dhamtari": "Dhamtari"}
TODAY = "2026-12-10"  # date of the last content review; update when content is reviewed (keeps builds reproducible)


TITLE_OVERRIDES = {
    "insurance/term-insurance-self-employed/index.html": (
        "Term Insurance for Self-Employed: Income Proof, Cover, Tips",
        "Term insurance for self-employed people and business owners: which income proof insurers accept (ITRs, bank statements), how much cover to take, and how to protect business loans."),
    "insurance/mediclaim-policy/index.html": (
        "Mediclaim vs Health Insurance: Key Differences Explained",
        "Mediclaim vs health insurance: the difference in coverage, room-rent limits, day care, pre- and post-hospitalisation, restore benefit and tax, and which one to choose."),
    "fixed-deposits/compare-fd-rates/index.html": (
        "FD Rates Comparison 2026: Banks, SFBs and Post Office",
        "FD rates comparison for 2026: regular and senior citizen rates at banks, small finance banks and Post Office, each with its source and check date, plus an FD calculator."),
    "fixed-deposits/rates/index.html": (
        "FD Rates Comparison by Bank and NBFC, Every Tenure (2026)",
        "Compare FD rates for every tenure across small finance banks and NBFCs, with regular and senior citizen rates from each issuer's own rate page, and a maturity calculator."),
}


def _text(s):
    return H.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()


STOP = {"and", "or", "for", "to", "the", "with", "of", "a", "an", "in", "on", "your", "you", "vs", "&amp;"}


def fix_headings(html):
    """Keep heading levels inside <main> sequential (no h1->h3 or h2->h4 jumps) without changing visible design."""
    i = html.find("<main"); j = html.find("</main>", i)
    if i < 0 or j < 0:
        return html
    main = html[i:j]
    out, prev, pos = [], 1, 0
    for m in re.finditer(r"<h([1-6])(\b[^>]*)>(.*?)</h\1>", main, re.S):
        lvl = int(m.group(1))
        out.append(main[pos:m.start()]); pos = m.end()
        if lvl > prev + 1 and prev >= 2:
            new = prev + 1
            out.append(f"<h{new}{m.group(2)}>{m.group(3)}</h{new}>"); prev = new; continue
        if lvl > prev + 1 and prev == 1:
            out.append('<h2 class="sr-only">Details</h2>'); prev = 2
            if lvl > 3:
                out.append(f"<h3{m.group(2)}>{m.group(3)}</h3>"); prev = 3; continue
        out.append(m.group(0)); prev = lvl
    out.append(main[pos:])
    return html[:i] + "".join(out) + html[j:]


THIN = re.compile(r"^loans/\d")  # amount-based loan pages: near-duplicates of each other (see docs/seo-page-classification.csv)


def enhance(rel, html):
    if THIN.match(rel) and 'name="robots"' not in html:
        html = html.replace("<title>", '<meta name="robots" content="noindex, follow" />\n    <title>', 1)
    dm = re.search(r'<meta name="description" content="([^"]*)"', html)
    if dm and len(dm.group(1)) > 160:
        d = dm.group(1)[:157].rsplit(" ", 1)[0].rstrip(",;:.")
        while d.split(" ")[-1].lower() in STOP:
            d = d.rsplit(" ", 1)[0].rstrip(",;:.")
        d += "."
        html = html.replace(dm.group(0), f'<meta name="description" content="{d}"', 1)
        html = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + d + m.group(2), html, count=1)
    if rel.startswith(NOINDEX) and 'name="robots"' not in html:
        html = html.replace("<title>", '<meta name="robots" content="noindex, follow" />\n    <title>', 1)
    html = fix_headings(html)
    if rel == "index.html" or rel.startswith(NOINDEX):
        return html
    parts = rel.replace("index.html", "").strip("/").split("/")
    m = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S)
    h1 = _text(m.group(1)) if m else ""
    # Query-matched titles for pages that already get Search impressions (GSC, Dec 2026)
    if rel in TITLE_OVERRIDES:
        nt, nd = TITLE_OVERRIDES[rel]
        html = re.sub(r"<title>.*?</title>", "<title>" + H.escape(nt, quote=False) + "</title>", html, count=1, flags=re.S)
        for pat in (r'(<meta name="description" content=")[^"]*', r'(<meta property="og:description" content=")[^"]*', r'(<meta name="twitter:description" content=")[^"]*'):
            html = re.sub(pat, lambda m: m.group(1) + H.escape(nd), html, count=1)
        for pat in (r'(<meta property="og:title" content=")[^"]*', r'(<meta name="twitter:title" content=")[^"]*'):
            html = re.sub(pat, lambda m: m.group(1) + H.escape(nt), html, count=1)
    # Sharper titles where the existing one is just "X | Kakani Wealth"
    tm = re.search(r"<title>(.*?)</title>", html, re.S)
    if tm and h1 and rel not in TITLE_OVERRIDES:
        t = tm.group(1)
        base = t.split(" | ")[0]
        if len(t) < 38 and len(h1) > len(base) + 6:
            new = h1
            if len(new) > 58:
                new = h1[:57].rsplit(" ", 1)[0].rstrip(",;:")
                while new.split(" ")[-1].lower() in ("for", "and", "or", "to", "the", "with", "of", "a", "an", "in", "on", "your", "you"):
                    new = new.rsplit(" ", 1)[0].rstrip(",;:")
            html = html.replace(f"<title>{t}</title>", f"<title>{H.escape(new, quote=False)} | Kakani Wealth</title>", 1)
    tm = re.search(r"<title>(.*?)</title>", html, re.S)
    if tm and len(H.unescape(tm.group(1))) > 65 and tm.group(1).endswith(" | Kakani Wealth"):
        html = html.replace(tm.group(0), "<title>" + tm.group(1)[: -len(" | Kakani Wealth")] + "</title>", 1)
    # Breadcrumbs
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": "https://kakaniwealth.com/"}]
    url = "https://kakaniwealth.com/"
    import os
    _root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for i, seg in enumerate(parts):
        url += seg + "/"
        last = i == len(parts) - 1
        # Skip folders that have no page of their own (they would show as 404s in Search Console)
        if not last and not os.path.exists(os.path.join(_root, *parts[: i + 1], "index.html")):
            continue
        name = (h1.split(":")[0] if last and h1 else SECTION_NAMES.get(seg, seg.replace("-", " ").capitalize()))
        items.append({"@type": "ListItem", "position": len(items) + 1, "name": name[:80], "item": url})
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}]
    if parts[0] in GUIDE_ROOTS and len(parts) >= 2 and h1:
        dm = re.search(r'<meta name="description" content="([^"]*)"', html)
        ld.append({"@context": "https://schema.org", "@type": "Article", "headline": h1[:110], "description": _text(dm.group(1)) if dm else "",
                   "author": {"@type": "Person", "name": "Pritesh Kakani", "url": "https://kakaniwealth.com/about/"},
                   "publisher": {"@type": "Organization", "name": "Kakani Wealth", "logo": {"@type": "ImageObject", "url": "https://kakaniwealth.com/assets/icons/icon-512.png"}},
                   "dateModified": TODAY, "mainEntityOfPage": url, "inLanguage": "en-IN"})
    tags = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False).replace("</", "<\\/")}</script>' for x in ld)
    return html.replace("</head>", f"    {tags}\n  </head>", 1)
