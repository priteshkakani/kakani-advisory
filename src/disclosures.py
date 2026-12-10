"""What We Offer (product availability) and Commission Disclosure pages."""
import build as B
import market as M
import products as P

def availability_page():
    def row(k):
        d = P.get(k)
        extra = f' · Partner: {d["partner"]}' if d["status"] == P.PARTNER and d["partner"] else ""
        return f'<tr><td><a href="{d["url"]}">{d["name"]}</a></td><td><span class="st-badge sb-{d["css"]}" data-pkey="{k}">{d["short"]}</span></td><td>{d["who"]}{extra}</td></tr>'
    rows = "".join(row(k) for k in P.ORDER)
    main = f'''    <main>
{M.hero("What We Offer", "What you can invest in through Kakani Wealth", "What you can do through us today for each product: invest under our own registration, invest via an authorised partner, send an enquiry, or register interest.", [("What We Offer", None)], "/expert-call/", "Talk to Pritesh")}
      <section class="section">
        <div class="wrap narrow">
          <div class="table-wrap"><table class="mk-table avail-table"><thead><tr><th>Product</th><th>Status</th><th>Details</th></tr></thead><tbody>{rows}</tbody></table></div>
          {__import__("landing").roles_table()}
          <h3 class="sub-h">What the labels mean</h3>
          <ul class="checks">{"".join(f'<li><b>{P.SHORT[st]}:</b> {P.MEANING[st]}</li>' for st in P.STATUSES)}</ul>
          <p class="small-note">Statuses are reviewed whenever a registration, agreement or approval changes, and a product is switched off immediately if one lapses.</p>
          <p class="info-note">Kakani Wealth is the brand name of Pritesh Kakani (trading as Kakani Financial Services), an AMFI-Registered Mutual Fund Distributor (ARN-373766, EUIN E717134) and an APMI-Registered PMS Distributor (APRN10835). We are not a SEBI-registered investment adviser; any guidance is incidental to distribution. See our <a href="/commission-disclosure/">commission disclosure</a>.</p>
        </div>
      </section>
{B.disclaimer()}
    </main>'''
    B.write("product-availability/index.html", B.page(f"What We Offer: Product Availability | {B.SITE}", "Which products are available through Kakani Wealth now, which are coming soon, and which are information only.", main))


def commission_page():
    items = [
        ("How we are paid for mutual funds", "When you invest in the <b>regular plan</b> of a mutual fund through us, the fund house (AMC) pays us a trail commission: a percentage of your investment value each year, paid out of the scheme's expense ratio. SEBI does not allow upfront commissions. We do not charge you any separate fee."),
        ("Direct plans", "Every scheme also has a <b>direct plan</b> with a lower expense ratio and no distributor commission, which you can buy directly from the AMC or other platforms. Over long periods the cost difference can be meaningful; we're happy to show you the comparison for any scheme."),
        ("Scheme-wise commission", "Commission rates differ by fund house, scheme and category, and change from time to time. Before you invest, ask us and we'll share the trail commission we receive on the schemes you're considering. Your Consolidated Account Statement (CAS) also shows the commission paid by AMCs in respect of your investments."),
        ("PMS", "For PMS investments made through us, the portfolio manager pays us a distribution fee as set out in the PMS disclosure document and agreement. We'll tell you the amount before you invest."),
        ("Bonds and corporate FDs", "No bond or corporate FD transaction is offered through Kakani Wealth at present, and we receive no payment for them. If an authorised Online Bond Platform Provider arrangement becomes active, any fee from the platform or the issuer will be disclosed before you invest."),
        ("Enquiry-only products", "We don't sell loans, insurance or credit cards and receive no payment for them."),
        ("Managing conflicts of interest", "Because commission can differ between products, there is a potential conflict of interest. We manage it by basing product discussions on your stated requirements and eligibility, disclosing commission, explaining direct-plan alternatives, and placing transactions only on your instruction."),
        ("Not an investment adviser", "We are a mutual fund and PMS distributor, not a SEBI-registered investment adviser. We don't charge advisory fees, and any guidance is incidental to distribution."),
    ]
    body = "".join(f'<h3 class="sub-h">{t}</h3><p class="lede">{d}</p>' for t, d in items)
    main = f'''    <main>
{M.hero("Commission Disclosure", "How Kakani Wealth is paid", "Transparent distribution. Your requirements come first. Here's exactly how we earn, and how you can compare costs.", [("Commission Disclosure", None)], "/expert-call/", "Ask about commission on a scheme")}
      <section class="section">
        <div class="wrap narrow">{body}
          <p class="info-note">Questions about commission? WhatsApp +91 86183 02179 or email priteshkakani@outlook.com. Mutual fund investments are subject to market risks, read all scheme related documents carefully.</p>
        </div>
      </section>
{B.disclaimer()}
    </main>'''
    B.write("commission-disclosure/index.html", B.page(f"Commission Disclosure | {B.SITE}", "How Kakani Wealth, an AMFI-Registered Mutual Fund Distributor, is paid: trail commission on regular plans, direct-plan alternatives and conflict management.", main))


def build_all():
    availability_page()
    commission_page()
