"""Build-time SEO additions: BreadcrumbList and Article structured data, sharper short titles, noindex for utility pages."""
import datetime
import html as H
import json
import re

GUIDE_ROOTS = ("loans", "insurance", "mutual-funds", "bonds", "fixed-deposits", "credit-cards", "credit-score", "services", "learn", "nps")
NOINDEX = ("lp/", "404.html", "offline/", "admin/", "login/", "account/", "partner-portal/")
SECTION_NAMES = {"loans": "Loans", "insurance": "Insurance", "mutual-funds": "Mutual Funds", "bonds": "Bonds", "fixed-deposits": "Fixed Deposits",
                 "credit-cards": "Credit Cards", "credit-score": "Credit Score", "services": "Services", "calculators": "Calculators", "legal": "Legal",
                 "learn": "Learn", "investments": "Investments", "nps": "NPS", "about": "About", "raipur": "Raipur", "dhamtari": "Dhamtari"}
TODAY = "2026-12-10"  # date of the last content review; update when content is reviewed (keeps builds reproducible)


TITLE_OVERRIDES = {
    "insurance/term-insurance-self-employed/index.html": (
        "Term Insurance for Self-Employed: Income Proof, Cover, Tips",
        "Term insurance for self-employed people and business owners: income proof insurers accept (ITRs, bank statements), how much cover to take and protecting business loans."),
    "insurance/mediclaim-policy/index.html": (
        "Mediclaim vs Health Insurance: Key Differences Explained",
        "Mediclaim vs health insurance: the difference in coverage, room-rent limits, day care, pre- and post-hospitalisation, restore benefit and tax."),
    "fixed-deposits/compare-fd-rates/index.html": (
        "FD Rates Comparison 2026: Banks, SFBs and Post Office",
        "FD rates comparison for 2026: regular and senior citizen rates at banks, small finance banks and Post Office, with source and check date, plus an FD calculator."),
    "fixed-deposits/rates/index.html": (
        "FD Rates Comparison by Bank and NBFC, Every Tenure (2026)",
        "Compare FD rates for every tenure across small finance banks and NBFCs, with regular and senior citizen rates from each issuer's own rate page, and a maturity calculator."),
    "index.html": ("Mutual Fund Distributor India: SIP, PMS, Bonds | Kakani Wealth",
        "AMFI-registered mutual fund distributor (ARN-373766) serving clients across India: start a SIP online, invest a lump sum, compare FDs and bonds, and explore PMS, with a real person to help."),
    "services/mutual-funds/index.html": ("AMFI-Registered Mutual Fund Distributor in India (ARN-373766)",
        "Invest in mutual funds through an AMFI-registered distributor: SIPs and lump sums in regular plans, help with KYC and scheme documents, and clear disclosure of how we are paid."),
    "explore-fixed-deposits/index.html": ("Fixed Deposit Options 2026: Compare Bank and SFB FDs",
        "Compare fixed deposit options across banks and small finance banks: regular and senior citizen rates with source and check date, DICGC cover, tax and premature withdrawal rules."),
    "bonds/corporate-bonds/index.html": ("Corporate Bonds in India: Ratings, Yields, Risks, How to Buy",
        "Corporate bonds and NCDs in India: how credit ratings, yields and coupons work, the risks of default and illiquidity, and where to buy through SEBI-registered platforms."),
    "compare-home-loans/index.html": ("Home Loan Help: Compare Rates, Fees, Tenure and Eligibility",
        "Home loan help before you apply: compare floating rates, processing fees, tenure, prepayment terms and eligibility across lenders. Information only; no lender tie-ups."),
    "start-a-sip/index.html": ("Start SIP Online: Monthly Mutual Fund SIP with Help",
        "Start a SIP online from ₹500 a month with help from a real person: choose a fund category for your goal, complete KYC and set up UPI AutoPay. AMFI-registered distributor."),
    "loans/education-loan/index.html": ("Education Loan Guide 2026: India and Abroad, Collateral, 80E",
        "Education loans for study in India and abroad: eligibility, collateral rules, moratorium, interest and the Section 80E tax deduction. Information only; no lender tie-ups."),
    "credit-score/index.html": ("Credit Score Guide 2026: CIBIL, Experian, How to Improve",
        "How credit scores work in India: CIBIL, Experian, Equifax and CRIF, what moves your score, how to fix report errors and the RBI rules that protect you."),
    "fixed-deposits/index.html": ("Fixed Deposits 2026: FD Rates, DICGC Safety, Tax, Seniors",
        "Fixed deposits explained: compare FD rates, DICGC insurance up to ₹5 lakh, tax and TDS, senior citizen rates, laddering and premature withdrawal."),
    "property/manage/index.html": ("Property Management: Rent Agreement, Tenant Checks, NRI Care",
        "Property management help: rent agreements, tenant verification, rent collection and upkeep for NRI and out-of-town owners."),
    "fixed-deposits/rates/index.html": ("FD Rates Comparison by Bank and NBFC, Every Tenure (2026)",
        "Compare FD rates for every tenure across small finance banks and NBFCs, with regular and senior citizen rates from each issuer's rate page and a maturity calculator."),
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


def _trim(d, n=158):
    if len(d) <= n: return d
    cut = d[:n]
    for sep in (". ", "; ", ", "):
        k = cut.rfind(sep)
        if k > 100: return cut[:k] + "."
    return cut.rsplit(" ", 1)[0] + "."


def _faq_ld(html):
    if "FAQPage" in html: return html
    qs = re.findall(r"<details[^>]*>\s*<summary[^>]*>(.*?)</summary>\s*(?:<div[^>]*>)?\s*<p>(.*?)</p>", html, re.S)
    qs = [(_text(q), _text(a)) for q, a in qs if _text(q) and _text(a)]
    if len(qs) < 2: return html
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q[:300], "acceptedAnswer": {"@type": "Answer", "text": a[:1000]}} for q, a in qs[:20]]}
    import json
    return html.replace("</head>", '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>\n</head>", 1)


def enhance(rel, html):
    html = html.replace('<img src="/assets/app-qr.svg"', '<img loading="lazy" decoding="async" src="/assets/app-qr.svg"')
    if not rel.startswith(NOINDEX):
        html = _faq_ld(html)
    if rel == "index.html" and rel in TITLE_OVERRIDES:
        nt, nd = TITLE_OVERRIDES[rel]; nd = _trim(nd)
        html = re.sub(r"<title>.*?</title>", "<title>" + H.escape(nt, quote=False) + "</title>", html, count=1, flags=re.S)
        for pat in (r'(<meta name="description" content=")[^"]*', r'(<meta property="og:description" content=")[^"]*', r'(<meta name="twitter:description" content=")[^"]*'):
            html = re.sub(pat, lambda m: m.group(1) + H.escape(nd), html, count=1)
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
    _top = rel.split("/")[0]
    if (_top in ("loans", "calculators") or rel.startswith("compare-home-loans/")) and 'class="quick-bar' not in html and "</main>" in html:
        import products as _P
        _pk = (rel.split("/")[1] if rel.count("/") >= 2 else _top)[:40]
        _qb = f'''
    <section class="quick-bar" aria-label="Request a call back">
      <form class="wrap qb-form" data-kind="quick-callback" data-pkey="{_pk}" novalidate>
        <p class="qb-h">{"Want help acting on your result? Get a free call back" if _top == "calculators" else "Comparing loans? Get a free call back"}</p>
        <div class="qb-row">
          <input name="phone" type="tel" inputmode="numeric" autocomplete="tel" maxlength="14" placeholder="Enter mobile number" aria-label="Mobile number" required />
          <button class="qb-btn" type="submit">Get a call back</button>
        </div>
        <div class="qb-step2" hidden>
          <input name="name" autocomplete="name" maxlength="80" placeholder="Your name" aria-label="Your name" />
          {_P.CONSENT_HTML}
          {_P.HONEYPOT}
          <input type="hidden" name="product" value="{"Calculator enquiry" if _top == "calculators" else "Loan guidance"}" />
        </div>
        <p class="qb-note">{"No fee, no obligation. We never ask for OTPs, PAN or bank details." if _top == "calculators" else "Information and guidance only. Kakani Financial Services does not lend and has no lender tie-ups. We never ask for OTPs, PAN or bank details."}</p>
      </form>
    </section>'''
        html = html.replace("</main>", "</main>" + _qb, 1)
    if rel == "loans/index.html" and 'id="loan-tools"' not in html:
        import build as _B, blog as _BL, html as _H
        _c = "".join(f'<a class="other-link" href="/calculators/{s_}/">{n} →</a>' for k, n, s_, g, d in _B.CALCS2 if g in ("Loans", "Loan costs"))
        _a = "".join(f'<a class="blog-card" href="/blog/{a["slug"]}/"><span class="blog-cat">Guide</span><h3>{_H.escape(a["h1"])}</h3></a>' for a in _BL.A if a["cat"] in ("loans", "tax"))[:100000]
        _band = ('\n      <section class="section alt" id="loan-tools"><div class="wrap"><div class="section-head center"><p class="eyebrow">Before you borrow</p><h2>Loan calculators</h2><p>Check EMI, true cost (APR), flat vs reducing rate and eligibility before you talk to any lender.</p></div>'
                 f'<div class="other-grid">{_c}<a class="other-link" href="/calculators/">All calculators →</a></div></div></section>'
                 '\n      <section class="section" id="loan-guides"><div class="wrap"><div class="section-head center"><p class="eyebrow">Guides</p><h2>Borrow smarter</h2></div>'
                 f'<div class="blog-grid">{_a}</div><p class="center" style="margin-top:1rem"><a href="/blog/">All articles →</a></p></div></section>\n')
        _i = html.find('<section class="section faq')
        html = (html[:_i] + _band + html[_i:]) if _i > 0 else html.replace("</main>", _band + "    </main>", 1)
    _ESS_MAP = {"services/sip-investment/index.html": ("mutual-funds", "sip"), "services/elss-tax-saving/index.html": ("mutual-funds", "elss"),
                "services/bonds-fds/index.html": ("bonds", "bonds"), "bonds/bonds-in-india/index.html": ("bonds", "bonds"),
                "mutual-funds/explore/index.html": ("mutual-funds", "explore")}
    _parts = rel.split("/")
    _key = _ESS_MAP.get(rel) or ((_top, _parts[1]) if _top in ("insurance", "loans") and len(_parts) == 3 and _parts[1] not in ("compare-insurers", "check-eligibility", "business-loan-offers") else None)
    if _key and 'id="essentials"' not in html and 'id="at-a-glance"' not in html and "</main>" in html:
        import essentials as _E
        _nm = _text((re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S) or [None, ""])[1]).split(":")[0][:60] or "this product"
        _blk = _E.block(_key[0], _key[1], _nm)
        _i = html.find('<section class="section faq')
        html = (html[:_i] + _blk + html[_i:]) if _i > 0 else html.replace("</main>", _blk + "    </main>", 1)
    if _top in ("mutual-funds", "fixed-deposits", "bonds", "insurance", "loans", "services", "investments", "nps") and rel.count("/") >= 1 and 'class="m-sticky"' not in html and "</main>" in html:
        import intents as _IN
        href = "#apply" if 'id="apply"' in html else "/expert-call/"
        nm = (re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S) or [None, "an investment"])[1]
        nm = _text(nm).split(":")[0][:60]
        html = html.replace("</main>", "</main>\n    " + _IN.sticky(href, "Hi Pritesh, I have a question about " + nm + "."), 1)
    if rel == "index.html" or rel.startswith(NOINDEX):
        return html
    parts = rel.replace("index.html", "").strip("/").split("/")
    m = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S)
    h1 = _text(m.group(1)) if m else ""
    # Query-matched titles for pages that already get Search impressions (GSC, Dec 2026)
    if rel in TITLE_OVERRIDES:
        nt, nd = TITLE_OVERRIDES[rel]; nd = _trim(nd)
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


for _s, _k in ((15000, "15k"), (20000, "20k"), (25000, "25k"), (30000, "30k"), (40000, "40k"), (50000, "50k"), (75000, "75k"), (100000, "1-lakh")):
    _l = f"₹{_s:,}".replace("₹100,000", "₹1,00,000")
    TITLE_OVERRIDES[f"loans/personal-loan-on-{_k}-salary/index.html"] = (
        f"Personal Loan on {_l} Salary: How Much Can You Get?",
        f"How much personal loan you may get on a {_l} monthly salary: indicative amounts by rate and tenure, eligibility tips and documents. Information only, not an offer.")
