"""Per-page product availability, regulatory disclosure and specific call to action, decided from the page path.

Status (confirmed by Pritesh, Dec 2026):
  available     - mutual funds (ARN-373766), PMS (APRN10835), bonds, rated corporate FDs
  coming soon   - SIF, AIF, bank FDs through Kakani Wealth
  info only     - loans, credit cards, insurance, credit score
"""
import re

ARN_LINE = "AMFI-Registered Mutual Fund Distributor · ARN-373766 · EUIN E717134"
MF_RISK = "Mutual fund investments are subject to market risks, read all scheme related documents carefully."

STATUS = {
    "mf": ("available", "Available through Kakani Wealth", ARN_LINE, MF_RISK),
    "pms": ("available", "Available through Kakani Wealth", "APMI-Registered PMS Distributor · APRN10835",
            "PMS investments are subject to market risks. Minimum investment ₹50 lakh. Returns are not guaranteed; read the Disclosure Document and agreement before investing."),
    "bonds": ("available", "Available through Kakani Wealth", "Bonds &amp; fixed income",
              "Bonds are not mutual funds and are not covered by deposit insurance. They carry credit, interest-rate and liquidity risk. Read the offer document and check the credit rating before investing."),
    "cfd": ("available", "Available through Kakani Wealth", "Rated corporate fixed deposits",
            "Corporate FDs are not bank deposits and are not insured by DICGC. Returns depend on the issuer's ability to pay; check the credit rating and terms before investing."),
    "sif": ("soon", "Coming soon", "Specialised Investment Funds",
            "SIF distribution through Kakani Wealth is not yet active. This page is for information; you can register your interest. Minimum investment ₹10 lakh."),
    "aif": ("soon", "Coming soon", "Alternative Investment Funds",
            "AIF distribution through Kakani Wealth is not yet active. This page is for information; you can register your interest. Minimum investment ₹1 crore."),
    "bankfd": ("info", "Information only", "Bank fixed deposits",
               "Bank FDs are booked directly with the bank. Kakani Wealth does not distribute bank FDs yet (coming soon). Rates shown are for comparison only."),
    "loans": ("info", "Information only", "Loans",
              "Kakani Wealth does not offer loans yet and is not a lender or loan agent. Forms only register your interest; information here is educational."),
    "cards": ("info", "Information only", "Credit cards",
              "Kakani Wealth does not issue or distribute credit cards. Information here is educational; apply directly with the issuer."),
    "ins": ("info", "Information only", "Insurance",
            "Kakani Wealth is not an IRDAI-registered insurance intermediary and does not sell or solicit insurance. Information here is educational."),
    "score": ("info", "Information only", "Credit score",
              "Kakani Wealth does not access your credit report. Check your score free with the credit bureaus or your bank."),
}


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
    st, label, who, text = STATUS[k]
    return (f'      <div class="avail avail-{st}" role="note"><div class="wrap avail-inner"><span class="avail-pill">{label}</span>'
            f'<span class="avail-who">{who}</span><span class="avail-text">{text}</span>'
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
    if k in ("sif", "aif"):
        return f"Register interest in {k.upper()}", "#apply"
    if k == "bonds":
        return "Explore bonds by rating and maturity", "#apply"
    if k == "cfd":
        return "Explore rated corporate FDs", "#apply"
    if k == "bankfd":
        return ("Compare bank FD rates", "/fixed-deposits/compare-fd-rates/") if "compare-fd-rates" not in p else ("Calculate FD maturity", C + "fd-calculator/")
    if k == "loans":
        kind = ("business" if any(w in p for w in ("business", "msme", "mudra", "pmegp", "cgtmse", "working-capital", "startup", "dairy", "goat", "poultry", "letter-of-credit", "professional", "loan-for-ca", "term-loan"))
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
    return html
