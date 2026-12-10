"""Per-page product availability, regulatory disclosure and specific call to action, decided from the page path.

Statuses come from products.py (the central config); see that file for the four status definitions.
"""
import re
import products as P

ARN_LINE, MF_RISK = P.ARN_LINE, P.MF_RISK


def status_key(rel):
    p = "/" + rel.replace("index.html", "")
    if p.startswith(("/mutual-funds/", "/services/mutual-funds/", "/services/elss-tax-saving/", "/services/sip-investment/", "/portfolio-planning/", "/kakani-bot/")):
        return "mf"
    if p.startswith("/services/pms/"):
        return "pms"
    if p.startswith("/services/sif/"):
        return "sif"
    if p.startswith("/services/aif/"):
        return "aif"
    if p.startswith(("/nps/", "/services/nps/")):
        return "nps"
    if p.startswith(("/bonds/", "/services/bonds-fds/")):
        return "bonds"
    if p.startswith("/fixed-deposits/corporate-fd/"):
        return "cfd"
    if p.startswith("/fixed-deposits/"):
        return "bankfd"
    if p.startswith("/loans/"):
        return "loans"
    if p.startswith("/credit-cards/"):
        return "cards"
    if p.startswith("/insurance/"):
        return "ins"
    if p.startswith("/credit-score/"):
        return "score"
    return None


def ribbon(rel):
    k = status_key(rel)
    if not k:
        return ""
    d = P.get(k)
    partner = f'<span class="avail-pname" data-kw-partner>Partner: {d["partner"]}</span>' if d["status"] == P.PARTNER and d["partner"] and not d["partner"].startswith("[") else '<span class="avail-pname" data-kw-partner hidden></span>' 
    return (f'      <div class="avail avail-{d["css"]}" role="note" data-pkey="{k}"><div class="wrap avail-inner"><span class="avail-pill" data-kw-label>{d["label"]}</span>'
            f'<span class="avail-who">{d["who"]}</span>{partner}<span class="avail-text" data-kw-text>{d["text"]}</span>'
            f'<a class="avail-link" href="/product-availability/">What we offer →</a></div></div>\n')


C = "/calculators/"


def cta(rel):
    """Specific primary call to action (label, href) for a page."""
    p = "/" + rel.replace("index.html", "")
    k = status_key(rel)
    if k == "mf":
        if "elss" in p or "tax" in p:
            return "Start a ₹5,000 monthly ELSS SIP", "#apply"
        return "Start a ₹5,000 monthly SIP", "#apply"
    if k == "pms":
        return "Explore PMS strategies (₹50 lakh+)", "#apply"
    if k in ("sif", "aif", "nps"):
        return f"Register interest in {k.upper()}", "#apply"
    if k == "bonds":
        return "Ask about bonds by rating and maturity", "#apply"
    if k == "cfd":
        return "Ask about rated corporate FDs", "#apply"
    if k == "bankfd":
        return ("Compare bank FD rates", "/fixed-deposits/compare-fd-rates/") if "compare-fd-rates" not in p else ("Calculate FD maturity", C + "fd-calculator/")
    if k == "loans":
        kind = ("business" if any(w in p for w in ("business", "msme", "mudra", "pmegp", "cgtmse", "working-capital", "startup", "dairy", "goat", "poultry", "letter-of-credit", "professional", "loan-for-ca", "term-loan", "machinery", "commercial-vehicle"))
                else "home" if any(w in p for w in ("home", "plot", "construction", "renovation", "nri-home")) else "personal" if "personal" in p or "lakh-personal" in p else "")
        return (f"Check {kind + ' ' if kind else ''}loan eligibility", C + "loan-eligibility-calculator/")
    if k == "ins":
        if "health" in p or "mediclaim" in p or "opd" in p or "cancer" in p or "critical" in p or "hospital" in p:
            return "Understand health cover options", "#apply"
        if "term" in p or "life-insurance" in p:
            return "Work out how much life cover you need", C + "term-insurance-calculator/"
        if any(w in p for w in ("car", "bike", "motor", "vehicle", "two-wheeler", "idv", "no-claim")):
            return "Calculate your vehicle's IDV", C + "idv-calculator/"
        return "Understand your cover options", "#apply"
    if k == "cards":
        return "Compare card fees and rewards", "#apply"
    if k == "score":
        return "Learn how to improve your score", "#apply"
    if p.startswith("/partner/"):
        return "Become a Kakani Wealth distribution partner", "#apply"
    return "Talk to Pritesh", "/expert-call/"


GENERIC = re.compile(r'<a class="btn btn-accent" href="([^"]*)"(?: data-interest="[^"]*")?>(Enquire Now|Book A Portfolio Consultation|Talk To Us|Apply To Partner|Partner With Us)</a>')


def apply(rel, html):
    """Insert the availability ribbon after <main> and swap generic CTAs for specific ones."""
    rb = ribbon(rel)
    if rb:
        html = re.sub(r"(<main[^>]*>\n?)", lambda m: m.group(1) + rb, html, count=1)
    label, href = cta(rel)
    if href == "#apply" and 'id="apply"' not in html:
        href = "/expert-call/"
    html = GENERIC.sub(lambda m: f'<a class="btn btn-accent" href="{href}">{label}</a>', html)
    k = status_key(rel)
    if k:
        html = html.replace('class="contact-form lead-form"', f'class="contact-form lead-form" data-pkey="{k}"')
        if P.PRODUCTS[k][1] == P.PARTNER:
            pc = ('<label class="consent"><input type="checkbox" name="partner_consent" /> <span>Optional: I agree that Kakani Wealth may share my name, mobile and this enquiry '
                  'with its SEBI-registered online bond platform partner, after telling me the partner\'s name. <a href="/legal/bond-distribution/">How this works</a></span></label>')
            html = re.sub(r'(<form class="contact-form lead-form"[^>]*>.*?)(<label class="consent">)', lambda m: m.group(1) + pc + m.group(2), html, flags=re.S)
        if not P.can_transact(k):
            html = html.replace('<button class="btn btn-accent" type="submit">Send enquiry</button>', '<button class="btn btn-accent" type="submit">Register interest</button>')
    return html
