"""Central product configuration: the single source of truth for what Kakani Wealth can offer.

Four statuses (MASTER PROJECT spec, section 3):
  ACTIVE          verified registration of our own to offer the service
  PARTNER_ENABLED offered through a verified, appropriately authorised partner
  ENQUIRY_ONLY    we record interest only; no solicitation, recommendation, transaction or promise
  COMING_SOON     education plus optional interest registration

These are the build-time defaults. The founder can override status, partner name and wording from
/admin/ (Firestore doc config/products); assets/auth.js applies the override on every page at runtime,
so a product can be switched off immediately without a code change.

Never put a partner name, registration or tie-up here unless Pritesh has confirmed it in writing.
"""

ACTIVE, PARTNER, ENQUIRY, INFO, SOON, DISABLED = "ACTIVE", "PARTNER_ENABLED", "ENQUIRY_ONLY", "INFORMATION_ONLY", "COMING_SOON", "DISABLED"
STATUSES = (ACTIVE, PARTNER, ENQUIRY, INFO, SOON, DISABLED)

LABEL = {ACTIVE: "Available through Kakani Wealth", PARTNER: "Available via an authorised partner", ENQUIRY: "Enquiry only",
         INFO: "Information only", SOON: "Coming soon", DISABLED: "Not available"}
SHORT = {ACTIVE: "Available now", PARTNER: "Via partner", ENQUIRY: "Enquiry only", INFO: "Information only", SOON: "Coming soon", DISABLED: "Not available"}
CSS = {ACTIVE: "active", PARTNER: "partner", ENQUIRY: "enquiry", INFO: "info", SOON: "soon", DISABLED: "disabled"}
MEANING = {
    ACTIVE: "You can invest through Kakani Wealth under our own registration. Transactions are placed only on your instruction and authorised by you.",
    PARTNER: "Transactions happen on an authorised partner's platform under the partner's registration. We help you understand the product and the process; the partner executes and holds no money with us.",
    ENQUIRY: "We record your interest and may contact you about it. We cannot recommend, sell or promise anything for this product until a proper arrangement is in place.",
    INFO: "Educational content only. We do not arrange, refer or sell this product; you deal directly with the provider. You can still ask us a general question.",
    SOON: "Educational content only, with optional interest registration. Nothing can be bought through us yet.",
    DISABLED: "Temporarily unavailable through Kakani Wealth. Enquiry forms are switched off.",
}

ARN_LINE = "AMFI-Registered Mutual Fund Distributor · ARN-373766 · EUIN E717134"
MF_RISK = "Mutual fund investments are subject to market risks, read all scheme related documents carefully."

# key: (name, status, who, risk/scope text, url, partner)
PRODUCTS = {
    "mf": ("Mutual funds (SIP, lump sum, STP, SWP)", ACTIVE, ARN_LINE, MF_RISK, "/services/mutual-funds/", ""),
    "pms": ("Portfolio Management Services (PMS)", ACTIVE, "APMI-Registered PMS Distributor · APRN10835",
            "PMS investments are subject to market risks. Minimum investment ₹50 lakh. Returns are not guaranteed; read the Disclosure Document and agreement before investing.",
            "/services/pms/", ""),
    "bonds": ("Bonds", ENQUIRY, "Educational information only",
              "No transaction partner is currently identified on this website. This page is educational only; no bond transaction is offered through Kakani Wealth at present. Bonds are not deposits and are not insured. They carry credit, interest-rate and liquidity risk; returns are not guaranteed. Read the offer document and check the credit rating before investing.",
              "/bonds/", ""),
    "cfd": ("Corporate fixed deposits", ENQUIRY, "Product information only",
            "No corporate FD distribution partner is currently identified on this website. This page is for product information and interest registration only. Corporate FDs are not bank deposits and are not insured by DICGC. Repayment depends on the issuer; check the credit rating and terms.",
            "/fixed-deposits/corporate-fd/", ""),
    "sif": ("Specialised Investment Funds (SIF)", SOON, "Specialised Investment Funds",
            "SIF distribution through Kakani Wealth is not yet active. This page is for education; you can register your interest. Minimum investment ₹10 lakh.", "/services/sif/", ""),
    "aif": ("Alternative Investment Funds (AIF)", SOON, "Alternative Investment Funds",
            "AIF distribution through Kakani Wealth is not yet active. This page is for education; you can register your interest. Minimum investment ₹1 crore.", "/services/aif/", ""),
    "nps": ("National Pension System (NPS)", SOON, "National Pension System",
            "Kakani Wealth is not a PFRDA-registered Point of Presence (POP). This page is for education. You can open NPS through a bank, a POP or the eNPS portal.", "/nps/", ""),
    "bankfd": ("Bank, small finance bank and Post Office deposits", INFO, "Bank fixed deposits",
               "Bank and small finance bank FDs are booked directly with the bank, and Post Office deposits with India Post. Kakani Wealth does not distribute them. Rates shown are for comparison only; verify with the issuer.", "/fixed-deposits/", ""),
    "loans": ("Loans (business, home, personal, LAP, machinery, vehicle)", ENQUIRY, "Loans",
              "Kakani Wealth is not a bank, NBFC, lender or loan agent and has no lender agreements yet. Forms only record your interest; we cannot promise approval, rates or pre-approval.", "/loans/", ""),
    "ins": ("Insurance (life, health, motor, travel, home, commercial)", ENQUIRY, "Insurance",
            "Kakani Wealth is not an IRDAI-registered insurer or insurance intermediary and does not quote, sell or solicit insurance or collect premiums. Information here is educational; forms only record your interest.", "/insurance/", ""),
    "cards": ("Credit cards", INFO, "Credit cards",
              "Kakani Wealth does not issue or distribute credit cards. Information here is educational; apply directly with the issuer.", "/credit-cards/", ""),
    "score": ("Credit score help", INFO, "Credit score",
              "Kakani Wealth does not access your credit report. Check your score free with the credit bureaus or your bank.", "/credit-score/", ""),
}

ORDER = ["mf", "pms", "bonds", "cfd", "sif", "aif", "nps", "bankfd", "loans", "ins", "cards", "score"]


def get(key):
    name, st, who, text, url, partner = PRODUCTS[key]
    return dict(key=key, name=name, status=st, label=LABEL[st], short=SHORT[st], css=CSS[st], who=who, text=text, url=url, partner=partner)


def can_transact(key):
    return PRODUCTS[key][1] in (ACTIVE, PARTNER)


def form_label(key):
    st = PRODUCTS[key][1]
    return {ACTIVE: "Book a consultation", PARTNER: "Book a consultation", ENQUIRY: "Register interest", SOON: "Register interest", INFO: "Ask a question", DISABLED: ""}[st]


def defaults_js():
    """Build-time defaults exposed to the browser (window.KW_PRODUCT_DEFAULTS) so the runtime override knows the baseline."""
    import json
    d = {k: dict(status=v[1], partner=v[5]) for k, v in PRODUCTS.items()}
    return json.dumps(dict(products=d, label=LABEL, short=SHORT, css=CSS), ensure_ascii=False)


# ---------------------------------------------------------------- shared enquiry-form parts
CONSENT_VERSION = "2026-12-v1"
CONSENT_TEXT = ("I agree to be contacted by Kakani Financial Services by call, WhatsApp, SMS or email about this enquiry. "
                "This is not consent to marketing; I can withdraw it any time.")
CONSENT_HTML = (f'<label class="consent"><input type="checkbox" name="consent" required /> <span>{CONSENT_TEXT} '
                f'<a href="/legal/consent-policy/">Consent policy</a></span></label>')
HONEYPOT = '<label class="kw-hp" aria-hidden="true">Leave this empty<input name="website" tabindex="-1" autocomplete="off" /></label>'
FORM_NOTE = ('<p class="small-note">We will try to save your enquiry and show a reference only after it is saved. If saving fails, use the WhatsApp option to contact us. '
             'We never ask for OTPs, passwords, PAN, Aadhaar or card numbers in enquiry forms. <a href="/legal/privacy-policy/">Privacy</a></p>')
