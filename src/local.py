"""Two local service-area pages (Dhamtari, Raipur). No office is claimed: Kakani Wealth's address is in Ahilyanagar."""
import build as B
import market as M

CITIES = {
    "dhamtari": dict(
        name="Dhamtari", lede="Mutual funds, PMS, bonds and corporate FDs for families, farmers, traders and business owners in Dhamtari, by phone, WhatsApp and video call.",
        intro=["Kakani Wealth serves investors in Dhamtari and the surrounding district remotely. Our registered address is in Ahilyanagar, Maharashtra; we do not have an office in Dhamtari. In-person meetings can be arranged by appointment when possible.",
               "Account opening, KYC and mutual fund transactions are paperless: you approve each transaction yourself by OTP and pay from your own bank account directly to the fund house."],
        needs=[("Farm and trading income that varies by season", "Liquid or arbitrage funds to park surplus between seasons, and SIPs sized to what you can keep up in a lean month.", "/mutual-funds/"),
               ("Business owners planning expansion", "We explain business loan, machinery and commercial vehicle finance eligibility and documents. Loans are enquiry-only through us today.", "/loans/business-loan/"),
               ("Fixed income beyond bank FDs", "Rated bonds and corporate FDs through a SEBI-registered online bond platform partner, with credit risk explained first.", "/bonds/"),
               ("Children's education and retirement", "Goal-based SIPs with a clear target amount and date.", "/calculators/children-education-planner/")]),
    "raipur": dict(
        name="Raipur", lede="Mutual funds, PMS, bonds and corporate FDs for professionals, business owners and NRIs from Raipur, by phone, WhatsApp and video call.",
        intro=["Kakani Wealth serves investors in Raipur and across Chhattisgarh remotely. Our registered address is in Ahilyanagar, Maharashtra; we do not have an office in Raipur. In-person meetings can be arranged by appointment when possible.",
               "Everything from KYC to SIP registration is done online, with each transaction approved by you and paid from your own bank account straight to the fund house."],
        needs=[("Salaried professionals and doctors", "Tax-saving ELSS, step-up SIPs and a clear plan for surplus income.", "/services/elss-tax-saving/"),
               ("Business owners and HNIs", "PMS strategies (₹50 lakh minimum) and portfolio reviews with costs and risks laid out.", "/services/pms/"),
               ("Fixed income and capital-gain planning", "Rated bonds and corporate FDs through a partner platform; 54EC bond basics explained.", "/bonds/"),
               ("NRIs with family in Raipur", "Investing in Indian mutual funds from NRE and NRO accounts.", "/#nri")]),
}


def page(slug, c):
    needs = "".join(f'<article class="mini-card"><h3>{t}</h3><p>{d}</p><a class="text-link" href="{u}">Read more →</a></article>' for t, d, u in c["needs"])
    intro = "".join(f'<p class="lede">{p}</p>' for p in c["intro"])
    main = f'''    <main>
{M.hero("Serving " + c["name"], f"Investing from {c['name']} with Kakani Wealth", c["lede"], [(c["name"], None)], "#apply", "Talk to Pritesh")}
      <section class="section">
        <div class="wrap narrow">{intro}
          <h2 class="sub-h">How we help investors in {c["name"]}</h2>
          <div class="mini-grid">{needs}</div>
          <h2 class="sub-h">What you can do through us</h2>
          <p>Mutual funds and PMS are available under our own registrations (AMFI ARN-373766, APMI APRN10835). Bonds and corporate FDs are offered through a SEBI-registered partner platform. Loans and insurance are enquiry-only and education for now. See <a href="/product-availability/">What we offer</a>.</p>
          <h2 class="sub-h">How a first conversation works</h2>
          <ol class="checks"><li>Send an enquiry below or book a 30-minute call.</li><li>We discuss your goal, time frame and comfort with risk, and explain costs including our commission.</li><li>If you decide to invest, KYC and the transaction are done online and approved by you.</li></ol>
        </div>
      </section>
      <section class="section process" id="apply">
        <div class="wrap split split-top">
          <div><p class="eyebrow eyebrow-light">{c["name"]}</p><h2>Send an enquiry from {c["name"]}</h2>
            <p class="lede" style="color:#cfdbe6">We reply within one working day. Prefer a scheduled call? <a href="/expert-call/" style="color:var(--accent)">Book a time with Pritesh →</a></p></div>
          {M.lead_form("invest", None, "Enquiry from " + c["name"])}
        </div>
      </section>
{B.disclaimer()}
    </main>'''
    B.write(f"{slug}/index.html", B.page(f"Mutual Funds, PMS and Bonds in {c['name']} | {B.SITE}", f"Kakani Wealth serves investors in {c['name']}, Chhattisgarh, remotely: mutual funds, PMS, bonds and corporate FDs from an AMFI-Registered Mutual Fund Distributor (ARN-373766).", main))


def build_all():
    for s, c in CITIES.items():
        page(s, c)
