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
        typ = kind or ("gold" if "gold" in p else "car" if "car-loan" in p or "two-wheeler" in p else "education" if "education" in p else "lap" if "against-property" in p else "personal")
        return (f"Check {kind + ' ' if kind else ''}loan eligibility", f"/loans/check-eligibility/?type={typ}")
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
    html = bond_section(rel, html)
    import landing
    html = landing.apply(rel, html)
    html = stamp(rel, html)
    k = status_key(rel)
    if k:
        html = html.replace('class="contact-form lead-form"', f'class="contact-form lead-form" data-pkey="{k}"')
        if P.PRODUCTS[k][1] == P.PARTNER:
            pc = ('<label class="consent"><input type="checkbox" name="partner_consent" /> <span>Optional: I agree that Kakani Wealth may share my name, mobile and this enquiry '
                  'with its SEBI-registered online bond platform partner, after telling me the partner\'s name. <a href="/legal/bond-distribution/">How this works</a></span></label>')
            html = re.sub(r'(<form class="contact-form lead-form"[^>]*>.*?)(<label class="consent">)', lambda m: m.group(1) + pc + m.group(2), html, flags=re.S)
        html = html.replace('<button class="btn btn-accent" type="submit">Send enquiry</button>', f'<button class="btn btn-accent" type="submit">{P.form_label(k)}</button>')
    return html


# ---------------------------------------------------------------- bond risks and per-bond checklist (all /bonds/ pages)
BOND_REVIEWED = "10 December 2026"
BOND_TERMS = f'''      <section class="section bond-terms" id="bond-risks">
        <div class="wrap narrow">
          <p class="eyebrow">Before you buy any bond</p>
          <h2>What can go wrong, and what to check</h2>
          <p class="lede">Bond income is not guaranteed. A corporate bond's interest and principal depend on the issuer paying, and you may get back less than you invested if you sell before maturity.</p>
          <div class="table-wrap"><table class="mk-table"><tbody>
            <tr><th>Default risk</th><td>The issuer may delay or fail to pay interest or principal. Unsecured bonds rank behind secured lenders.</td></tr>
            <tr><th>Rating migration</th><td>A rating can be downgraded after you buy, which usually lowers the bond's price. A rating is an agency's opinion, not a guarantee.</td></tr>
            <tr><th>Interest-rate risk</th><td>When market rates rise, existing bond prices fall; longer maturities fall more.</td></tr>
            <tr><th>Liquidity risk</th><td>Many corporate bonds trade rarely. Selling early may take time or need a lower price.</td></tr>
            <tr><th>Early-exit pricing</th><td>If you sell before maturity you get the market price, which can be above or below what you paid.</td></tr>
            <tr><th>Call and put options</th><td>A call lets the issuer repay early (often when rates fall); a put lets you ask for early repayment. Check both dates.</td></tr>
            <tr><th>Coupon vs yield to maturity</th><td>The coupon is paid on face value. Your return is the yield to maturity (YTM), which depends on the price you pay and assumes the issuer pays in full and on time.</td></tr>
            <tr><th>Accrued interest</th><td>Buying between coupon dates, you pay the seller the interest accrued so far; it comes back to you on the next coupon.</td></tr>
            <tr><th>Secured vs unsecured</th><td>Secured bonds are backed by specific assets; unsecured and subordinated bonds carry more loss in a default.</td></tr>
            <tr><th>Tax</th><td>Interest is generally taxed at your slab rate; tax on gains depends on the bond type and holding period. Tax-free and 54EC bonds have their own rules. Confirm with a tax professional.</td></tr>
            <tr><th>Settlement risk</th><td>Trades on an exchange platform settle through the clearing corporation; check settlement timelines before you pay.</td></tr>
          </tbody></table></div>
          <h3 class="sub-h">For every bond, the platform should show you</h3>
          <ul class="checks"><li>Issuer and ISIN</li><li>Credit rating, rating agency and rating date</li><li>Coupon, payment frequency and maturity date</li><li>YTM and the date it was calculated</li><li>Minimum investment</li><li>Secured or unsecured, and seniority</li><li>Call or put dates, if any</li><li>Available quantity or liquidity</li><li>Offer document or information memorandum</li></ul>
          <p class="info-note">Kakani Wealth does not publish live bond inventory, prices or yields. No bond transaction is offered through Kakani Wealth at present; if an authorised platform arrangement becomes active, these details will be shown on that platform before you invest. Reviewed {BOND_REVIEWED}. Sources: SEBI framework for Online Bond Platform Providers; rating-agency rating scales.</p>
        </div>
      </section>
'''


def bond_section(rel, html):
    if not rel.startswith(("bonds/", "services/bonds-fds/")) or rel.startswith("bonds/sovereign-gold-bonds/") or 'id="bond-risks"' in html:
        return html
    return html.replace('      <section class="regulatory">', BOND_TERMS + '      <section class="regulatory">', 1)


# ---------------------------------------------------------------- source and review stamp on time-sensitive pages
REVIEWED = "10 December 2026"
STAMPS = [
    (("loans/",), "Loan rates, fees and amounts on this page are indicative market ranges, not offers. Lenders set final terms in the Key Fact Statement.", "RBI directions on lending and prepayment; published rate cards of banks and NBFCs"),
    (("insurance/",), "Insurance features, limits and waiting periods differ by insurer and plan. Read the policy wording before buying.", "IRDAI regulations; insurers' published policy wordings"),
    (("credit-score/", "credit-cards/"), "Card fees, rewards and score ranges change. Check the issuer's or credit bureau's current terms.", "RBI master directions on credit cards; credit bureau websites"),
    (("calculators/income-tax", "calculators/tax"), "Tax slabs and rebates follow the Union Budget 2026 for tax year 2026–27 under the Income Tax Act, 2025. Your liability depends on your full situation.", "Income Tax Department; Union Budget 2026"),
    (("services/pms", "services/aif", "services/sif", "services/mutual-funds", "mutual-funds/"), "Regulatory minimums and rules (for example PMS ₹50 lakh, AIF ₹1 crore, SIF ₹10 lakh) and tax treatment can change.", "SEBI regulations and circulars; AMFI"),
    (("nps/",), "NPS exit and tax rules change from time to time.", "PFRDA; NPS Trust"),
    (("fixed-deposits/",), "Deposit rates change often. Rates shown carry their own source and check date.", "Banks' rate cards; Ministry of Finance small savings notifications; DICGC"),
]


def stamp(rel, html):
    if 'class="review-stamp"' in html:
        return html
    for prefixes, what, src in STAMPS:
        if rel.startswith(prefixes) and rel.count("/") >= 1:
            block = (f'      <aside class="review-stamp wrap" aria-label="Sources and review date"><p><b>Last reviewed {REVIEWED}.</b> {what} '
                     f'Sources: {src}. Please verify with the issuer or official source before acting; this is general information, not advice.</p></aside>\n')
            return html.replace('      <section class="regulatory">', block + '      <section class="regulatory">', 1)
    return html
