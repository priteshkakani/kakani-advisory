"""NPS education page. NPS is COMING_SOON: Kakani Wealth is not a PFRDA Point of Presence (POP)."""
import build as B
import market as M
import products as P


def build_all():
    faqs = [
        ("Can I open NPS through Kakani Wealth?", "Not at present. Kakani Wealth is not a PFRDA-registered Point of Presence. You can open NPS online through the eNPS portal of a Central Recordkeeping Agency, through your bank if it is a POP, or through your employer under the corporate model."),
        ("How much can I take as a lump sum when I retire?", "Under PFRDA's exit rules amended in December 2025, non-government subscribers can generally take up to 80% as a lump sum at normal exit, with at least 20% used to buy an annuity. Smaller balances can be withdrawn fully. Thresholds and conditions apply; check the NPS Trust website before deciding."),
        ("Is NPS tax-efficient?", "Under the old tax regime there is an extra deduction of up to ₹50,000 for your own NPS contributions, over and above the usual investment deduction limit. Employer contributions to NPS get a deduction under both regimes, within limits. Tax rules change; confirm with a tax professional."),
        ("What is the difference between Tier I and Tier II?", "Tier I is the pension account with withdrawal restrictions and tax benefits. Tier II is a voluntary savings account you can withdraw from freely, without Tier I's tax benefits (except a special lock-in variant for government employees)."),
        ("How does NPS compare with mutual funds for retirement?", "NPS has very low costs and tax benefits but locks money until 60 and requires part of the corpus to go into an annuity. Mutual funds are fully flexible but carry no NPS-specific deduction. Many people use both. We can explain mutual fund options; for NPS, use the official channels above."),
    ]
    faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
    rows = [("Who can join", "Indian citizens and NRIs aged 18 to 70"), ("Accounts", "Tier I (pension) and optional Tier II (savings)"),
            ("Investment choice", "Active choice of equity, corporate bonds, government securities and alternatives, or auto choice by age"),
            ("Fund managers", "PFRDA-registered pension funds"), ("Costs", "Among the lowest of any market-linked product; check current charges on the NPS Trust site"),
            ("At exit", "Part lump sum, part annuity; option to defer"), ("Regulator", "Pension Fund Regulatory and Development Authority (PFRDA)")]
    tbl = "".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in rows)
    main = f'''    <main>
{M.hero("NPS", "National Pension System (NPS): how it works", "A low-cost, government-regulated retirement account. This page explains NPS so you can decide; Kakani Wealth does not open NPS accounts.", [("Investments", "/investments/"), ("NPS", None)], "#apply", "Register interest in NPS")}
      <section class="section">
        <div class="wrap narrow">
          <div class="table-wrap"><table class="mk-table legal-ids"><tbody>{tbl}</tbody></table></div>
          <h2 class="sub-h">Where to open NPS today</h2>
          <ul class="checks"><li>The eNPS portal of a Central Recordkeeping Agency (CRA), using Aadhaar or PAN-based KYC.</li><li>Your bank, if it is a registered Point of Presence.</li><li>Your employer, if it offers corporate NPS.</li></ul>
          <p class="info-note">{P.PRODUCTS["nps"][3]} Verify any POP on the PFRDA website before sharing documents.</p>
          <h2 class="sub-h">Common questions</h2>
          <div class="faq">{faq_html}</div>
        </div>
      </section>
      <section class="section process" id="apply">
        <div class="wrap split split-top">
          <div><p class="eyebrow eyebrow-light">Register interest</p><h2>Tell us if you'd like NPS through us later</h2>
            <p class="lede" style="color:#cfdbe6">We'll contact you only if we become authorised to offer NPS. Meanwhile we can explain mutual fund options for retirement.</p></div>
          {M.lead_form("plan", "Retirement planning", "Register interest in NPS")}
        </div>
      </section>
{B.disclaimer()}
    </main>'''
    B.write("nps/index.html", B.page(f"NPS (National Pension System): Tiers, Tax, Exit Rules | {B.SITE}", "How the National Pension System works: Tier I and II, investment choices, tax benefits and the 2025 exit rules. Education only; Kakani Wealth is not a PFRDA POP.", main))
