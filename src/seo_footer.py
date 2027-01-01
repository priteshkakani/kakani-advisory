"""KreditBee-style keyword footer band and HTML sitemap, built only from pages that exist."""
import os, html as H
import build as B
import data_loans2 as D

def _exists(url):
    if url.startswith("http"): return True
    return os.path.exists(os.path.join(B.ROOT, url.strip("/"), "index.html"))

def _row(title, links):
    links = [(u, n) for u, n in links if _exists(u)]
    if not links: return ""
    return f'<div class="fs-row"><h3>{H.escape(title)}</h3><p>' + "".join(f'<a href="{u}">{H.escape(n)}</a>' for u, n in links) + "</p></div>"

def _calc(keys):
    names = dict(B.CALCS + [(k, n) for k, n, *_ in B.CALCS2])
    return [(f"/calculators/{B.CALC_SLUG[k]}/", names[k]) for k in keys if k in B.CALC_SLUG]

def rows():
    L = lambda g: [(f"/loans/{x['slug']}/", x["name"][0].upper() + x["name"][1:]) for x in g]
    ins = [("term-insurance", "Term insurance"), ("health-insurance", "Health insurance"), ("life-insurance", "Life insurance"), ("car-insurance", "Car insurance"), ("two-wheeler-insurance", "Two-wheeler insurance"), ("international-travel-insurance", "Travel insurance"), ("home-insurance", "Home insurance"), ("health-insurance-for-parents", "Health insurance for parents"), ("family-floater-health-insurance", "Family floater"), ("critical-illness-insurance", "Critical illness"), ("mediclaim-policy", "Mediclaim"), ("term-insurance-self-employed", "Term insurance for self-employed"), ("insurance-claim-guide", "Claim guide")]
    import blog, plans, legal
    return [
        ("Types of personal loans", [("/loans/personal-loan/", "Personal loan")] + L(D.PL) + [("/loans/personal-loan-eligibility-criteria/", "Eligibility criteria"), ("/loans/personal-loan-documents-required/", "Documents required")]),
        ("Personal loans by amount", L(D.AMOUNTS_PL)),
        ("Personal loans by salary", L(D.BY_SALARY)),
        ("Loans for personal needs", L(D.NEED)),
        ("Home and property loans", [("/loans/home-loan/", "Home loan")] + L(D.HOME) + L(D.AMOUNTS_HL)),
        ("Business and other loans", [("/loans/business-loan/", "Business loan")] + L(D.BIZ) + L(D.OTHER)),
        ("Investments and plans", [(f"/investment-plans/{p['slug']}/", p["name"]) for p in plans.PLANS] + [("/start-a-sip/", "Start a SIP"), ("/mutual-funds/", "Mutual funds"), ("/fixed-deposits/", "Fixed deposits"), ("/bonds/", "Bonds"), ("/services/pms/", "PMS"), ("/portfolio-review/", "Portfolio review"), ("/financial-plan/", "Financial plan"), ("/portfolio-health/", "Portfolio health check")]),
        ("Insurance guides", [(f"/insurance/{s}/", n) for s, n in ins]),
        ("Loan EMI calculators", _calc(["emi", "plemi", "hlemi", "caremi", "bikeemi", "bizemi", "eduemi", "lapemi", "goldloan", "lamf", "elig", "hlelig", "prepay", "flat", "apr", "intrate", "ccemi", "ltv", "si", "ci"])),
        ("Investment and tax calculators", _calc(["sip", "stepup", "lumpsum", "mfret", "sipret", "swp", "goal", "retire", "education", "fd", "rd", "ppf", "ssy", "nps", "apy", "nsc", "scss", "pomis", "elss", "epf", "cagr", "roi", "inflation", "tax", "salary", "hra", "gratuity", "gst", "tds", "brokerage", "stockavg"])),
        ("Tax services", [("/tax/expert-assisted-filing/", "Expert-assisted ITR filing"), ("/tax/pricing/", "Tax filing pricing")] + [(f"/tax/{s}/", n) for s, n, *_ in __import__("tax").SERVICES] + [("/tax/", "All tax services")]),
        ("ITR filing for", [(f"/tax/{a[0]}/", a[1].replace("ITR filing for ", "").replace("ITR filing with ", "").capitalize()) for a in __import__("taxlp").AUD]),
        ("Tax tools", [(f"/tax/tools/{s}/", n) for s, n, _ in __import__("tax").TOOLS] + [("/tax/glossary/", "Tax glossary"), ("/tax/faq/", "Tax FAQs")]),
        ("Income tax guides", [(u, n) for n, u in __import__("tax").IT_GUIDES]),
        ("GST guides", [(u, n) for n, u in __import__("tax").GST_GUIDES]),
        ("Guides", [(f"/blog/category/{k}/", n) for k, n in blog.CATS] + [("/blog/", "All articles")]),
        ("Legal and policies", [(f"/legal/{s}/", t) for s, t, *_ in legal.PAGES] if hasattr(legal, "PAGES") else []),
    ]

def band():
    body = "".join(_row(t, l) for t, l in rows())
    return f'''    <section class="footer-seo" aria-label="Popular pages">
      <div class="wrap">{body}
        <div class="fs-row"><h3>Where we serve</h3><p class="fs-plain">Online across India, including Maharashtra, Karnataka, Delhi NCR, Telangana, Tamil Nadu, Gujarat, West Bengal and Rajasthan, and NRIs abroad, by phone and video. Our only office is in Ahilyanagar, Maharashtra.</p></div>
      </div>
    </section>'''

def sitemap_page():
    secs = "".join(f'<section class="hs-sec"><h2>{H.escape(t)}</h2><ul>' + "".join(f'<li><a href="{u}">{H.escape(n)}</a></li>' for u, n in l if _exists(u)) + "</ul></section>" for t, l in rows())
    main = f'''    <main>
      <section class="page-hero page-hero-sm"><div class="wrap"><p class="crumbs"><a href="/">Home</a> / Sitemap</p><h1>Sitemap</h1><p class="hero-lede">Every main section of Kakani Wealth on one page.</p></div></section>
      <section class="section"><div class="wrap hs-grid">{secs}</div></section>
    </main>'''
    B.write("sitemap/index.html", B.page("Sitemap | Kakani Wealth", "All pages on Kakani Wealth: loans, investments, insurance guides, calculators, articles and legal policies.", main))

def inject_all():
    """Insert the band before the footer on every built page (run after all pages are written)."""
    b = band()
    n = 0
    for dp, _, fs in os.walk(B.ROOT):
        if "/." in dp or "/src" in dp or "/tests" in dp or "/node_modules" in dp: continue
        for f in fs:
            if f != "index.html": continue
            p = os.path.join(dp, f); h = open(p).read()
            if 'class="footer-seo"' in h or '<footer class="site-footer' not in h: continue
            open(p, "w").write(h.replace('<footer class="site-footer', b + '\n    <footer class="site-footer', 1)); n += 1
    return n
