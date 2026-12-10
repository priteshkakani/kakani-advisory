"""Consistent 'at a glance' block for core product landing pages (MF, PMS, AIF, SIF, bonds, corporate FDs),
plus a table that separates distribution from investment advice and portfolio management.

Facts here are general and qualified. Reviewed 10 December 2026; re-check against SEBI, AMFI and APMI
sources whenever rules change. Never add return figures or promises.
"""
import products as P

REVIEWED = "10 December 2026"

ROWS = ["What it is", "Who it may suit", "Minimum and eligibility", "Main risks", "Liquidity and lock-in", "Tax (general)", "Fees and our commission", "How it works through us"]

FACTS = {
    "mf": ("services/mutual-funds/", "Mutual funds at a glance", [
        "Pooled schemes managed by SEBI-registered asset management companies (AMCs). Each scheme invests according to its stated category and objective.",
        "Investors who want diversified, professionally managed exposure. The right category depends on your goal's time horizon and how much short-term fall you can accept.",
        "Often ₹100–₹500 a month by SIP or ₹1,000–₹5,000 lump sum, depending on the scheme. KYC is required.",
        "Market, interest-rate, credit and liquidity risk, depending on the scheme. Every scheme carries a riskometer; read it in the scheme documents.",
        "Open-ended schemes can be redeemed on any business day; an exit load may apply for early redemption. ELSS has a 3-year lock-in for each instalment.",
        "Depends on the fund type and holding period, and is taxed in your hands. Equity and debt funds are taxed differently. Confirm current rules with a tax professional.",
        "The AMC charges an expense ratio. Regular plans include a trail commission paid to us by the AMC; direct plans have no distributor commission and a lower expense ratio. <a href=\"/commission-disclosure/\">How we are paid</a>.",
        "You complete KYC, read the scheme documents and choose. Each transaction is placed through authorised AMC, RTA or exchange platforms, approved by you (usually by OTP) and paid from your own bank account to the fund house."]),
    "pms": ("services/pms/", "PMS at a glance", [
        "A portfolio of shares or other securities, held in your own demat account and managed by a SEBI-registered portfolio manager under an agreement with you.",
        "High-net-worth investors with a long horizon who accept a concentrated portfolio and higher volatility than a typical mutual fund.",
        "₹50 lakh minimum under SEBI rules (cash or eligible securities).",
        "Concentration, market and manager risk. Returns are not guaranteed and can be negative.",
        "You can withdraw subject to the agreement; exit charges may apply in the early years. Selling large holdings can take time.",
        "Each buy and sale in your portfolio is taxed in your hands as if you held the securities directly.",
        "The portfolio manager charges management and possibly performance fees, set out in its Disclosure Document. As an APMI-registered distributor we receive a fee from the portfolio manager, which we disclose before you invest.",
        "We share the portfolio manager's Disclosure Document and explain fees and risks. You sign the agreement directly with the portfolio manager, which manages the portfolio. Kakani Wealth does not manage portfolios."]),
    "aif": ("services/aif/", "AIFs at a glance", [
        "Privately pooled funds registered with SEBI in Category I, II or III, investing in areas such as private equity, private credit or hedge-fund-type strategies.",
        "Sophisticated investors who can lock money away for years and accept illiquid, higher-risk investments.",
        "₹1 crore minimum for most investors under SEBI rules (lower thresholds apply to accredited investors in some schemes).",
        "Illiquidity, valuation, concentration, leverage (Category III) and manager risk. Returns are not guaranteed.",
        "Category I and II funds are close-ended, typically with multi-year terms; early exit is limited.",
        "Category I and II are generally taxed in investors' hands (pass-through); Category III is generally taxed at the fund level. Confirm with a tax professional.",
        "Management fees, possible performance fees (carry) and set-up costs, set out in the private placement memorandum.",
        "AIF distribution through Kakani Wealth is coming soon and not active. This page is information only; you can register interest."]),
    "sif": ("services/sif/", "SIFs at a glance", [
        "Specialised Investment Funds: a SEBI category launched by eligible mutual fund houses, allowing strategies (such as limited long-short) not permitted in regular mutual funds.",
        "Experienced investors who understand the strategy and want something between mutual funds and PMS.",
        "₹10 lakh minimum across SIF strategies of an AMC, under SEBI rules.",
        "Strategy, derivative and market risk; a long-short strategy can lose money in both rising and falling markets.",
        "Depends on the strategy: some allow redemption at set intervals only.",
        "Generally taxed like mutual funds of the same asset class. Confirm with a tax professional.",
        "An expense ratio charged by the AMC; distributors may receive commission, which we will disclose.",
        "SIF distribution through Kakani Wealth is coming soon and not active. This page is information only; you can register interest."]),
    "bonds": ("bonds/index.html", "Bonds at a glance", [
        "A loan to a government or company that pays interest and repays face value at maturity, if the issuer meets its obligations.",
        "Investors who want known cash flows and can hold to maturity, and who understand credit risk.",
        "Usually around ₹10,000 for many listed bonds; varies by issue. A demat account is needed.",
        "Default, rating downgrade, interest-rate and liquidity risk (see the full list below).",
        "Listed bonds can be sold on the exchange, but many trade rarely; holding to maturity avoids price risk but not default risk.",
        "Interest is generally taxed at your slab rate; gains depend on the bond type. Tax-free and 54EC bonds have specific rules.",
        "No bond transaction is offered through Kakani Wealth at present, so we receive no fee. Any future fee would be disclosed before you invest.",
        "Information and enquiry only. Listed bonds are bought through a SEBI-registered Online Bond Platform Provider or a stockbroker, and government securities through RBI Retail Direct. Kakani Wealth never holds your money."]),
    "cfd": ("fixed-deposits/corporate-fd/", "Corporate FDs at a glance", [
        "Deposits with companies (mostly NBFCs and housing finance companies) for a fixed term at a stated rate.",
        "Investors seeking a higher rate than bank FDs who accept issuer credit risk.",
        "Varies by issuer, often ₹5,000–₹25,000.",
        "No DICGC deposit insurance. Repayment depends entirely on the company; check the credit rating and the issuer's track record.",
        "Premature withdrawal is restricted (usually not in the first 3 months) and reduces interest.",
        "Interest is taxed at your slab rate; TDS may apply.",
        "No corporate FD is offered through Kakani Wealth at present, so we receive no fee.",
        "Information and interest registration only. Corporate FDs are applied for directly with the issuer or an authorised platform."]),
}

ROLES = [
    ("Mutual fund distribution", "AMFI-registered distributor (ARN)", "Shares scheme information and places transactions you authorise; paid trail commission by AMCs", "Yes: ARN-373766, EUIN E717134"),
    ("PMS distribution", "APMI-registered distributor (APRN)", "Introduces you to a portfolio manager; paid a fee by the portfolio manager", "Yes: APRN10835"),
    ("AIF distribution", "Distributor of the AIF manager", "Introduces eligible investors to an AIF", "Not yet: coming soon"),
    ("SIF distribution", "Mutual fund distributor eligible for SIFs", "Shares SIF information and places transactions you authorise", "Not yet: coming soon"),
    ("Investment advice", "SEBI-registered Investment Adviser", "Gives personalised advice for a fee paid by you, with no commission", "No. Kakani Wealth is not an investment adviser"),
    ("Portfolio management", "SEBI-registered portfolio manager", "Manages your portfolio under an agreement", "No. The PMS provider manages your portfolio"),
]


def roles_table():
    rows = "".join(f"<tr><th>{a}</th><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in ROLES)
    return (f'<h3 class="sub-h">Distribution is not advice or portfolio management</h3><div class="table-wrap"><table class="mk-table roles-table">'
            f'<thead><tr><th>Activity</th><th>Who may do it</th><th>What it involves</th><th>Does Kakani Wealth do it?</th></tr></thead><tbody>{rows}</tbody></table></div>')


def block(key):
    _rel, title, vals = FACTS[key]
    d = P.get(key)
    rows = "".join(f"<tr><th>{h}</th><td>{v}</td></tr>" for h, v in zip(ROWS, vals))
    roles = roles_table() if key in ("mf", "pms", "aif", "sif") else ""
    return f'''      <section class="section glance" id="at-a-glance">
        <div class="wrap narrow">
          <p class="eyebrow">At a glance · <span class="st-badge sb-{d["css"]}" data-pkey="{key}">{d["short"]}</span></p>
          <h2>{title}</h2>
          <div class="table-wrap"><table class="mk-table glance-table"><tbody>{rows}</tbody></table></div>
          {roles}
          <p class="small-note">General information, reviewed {REVIEWED}; not a recommendation. Regulatory minimums, tax rules and costs can change. Read the scheme or offer documents before investing. No returns are promised or guaranteed.</p>
          <p><a class="btn btn-accent" href="#apply">{P.form_label(key) or "Contact us"}</a> <a class="text-link" href="/expert-call/">Or book a call with Pritesh →</a></p>
        </div>
      </section>
'''


def apply(rel, html):
    if 'id="at-a-glance"' in html:
        return html
    for key, (prefix, _t, _v) in FACTS.items():
        if rel == prefix + ("" if prefix.endswith(".html") else "index.html"):
            i = html.find("<main")
            j = html.find("</section>", i)
            if i < 0 or j < 0:
                return html
            j += len("</section>")
            return html[:j] + "\n" + block(key) + html[j:]
    return html
