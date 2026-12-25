"""Intent landing pages: one job per page, one short form, honest disclosures. Priority order follows the business:
mutual funds (SIP, lump sum) > fixed deposits > bonds > PMS > home loans (information only)."""
import html as H
import build as B
import market as M
import essentials as ESS

WA = "https://wa.me/918618302179?text="

def wa(msg):
    from urllib.parse import quote
    return WA + quote(msg)

PAGES = [
  dict(slug="start-a-sip", kind="invest", pick="SIP", ess=("mutual-funds", "sip"), name="SIP",
       title="Start a SIP Online: Monthly Mutual Fund Investing | Kakani Wealth",
       desc="Start a SIP from ₹500 a month with help from a real person. Choose a fund category for your goal, complete KYC and set up auto-debit. AMFI-registered distributor.",
       eyebrow="Mutual funds · SIP", h1="Start a SIP, with a real person to help you choose",
       lede="A systematic investment plan puts a fixed amount into a mutual fund every month. We help you pick a category that matches your goal, finish KYC and set up the mandate.",
       points=[("Small start", "Many schemes accept SIPs from ₹100–₹500 a month."), ("Habit, not timing", "You buy every month, in rising and falling markets."), ("Flexible", "Pause, step up or stop a SIP; open-ended funds can be redeemed any business day."), ("Your money, your account", "Payments go from your bank straight to the fund house.")],
       steps=["Tell us your goal and monthly amount.", "We explain suitable fund categories and the documents to read.", "You complete KYC (once) and choose the scheme.", "Set up UPI AutoPay or a NACH mandate; the SIP runs on the date you choose."],
       faqs=[("How much do I need to start a SIP?", "Many schemes accept ₹100–₹500 a month. We usually suggest an amount you can keep paying for years."), ("Can I stop a SIP any time?", "Yes. There is no penalty for stopping a SIP itself; an exit load may apply if you redeem units early, and ELSS units are locked in for three years."), ("Is a SIP safe?", "A SIP is a way of paying in, not a product. Its risk is the risk of the fund you choose, and returns are not guaranteed."), ("Do you charge a fee?", "No fee to you. As a distributor we receive a trail commission from the fund house on regular plans. Direct plans have no distributor commission.")],
       related=["sip-investment", "mutual-funds", "elss-tax-saving"], cta="Get a free SIP call back", strong=True),
  dict(slug="invest-lump-sum", kind="invest", pick="Mutual Funds", ess=("mutual-funds", "lump"), name="lump sum investing",
       title="Invest a Lump Sum: Mutual Funds, FDs or Bonds? | Kakani Wealth",
       desc="Have a bonus, maturity or sale proceeds to invest? Compare lump sum options (mutual funds, STP, fixed deposits and bonds) by goal, time horizon and risk, and get a call back.",
       eyebrow="Lump sum", h1="Invest a lump sum without rushing it",
       lede="Got a bonus, a maturity amount or money from a sale? Where it goes depends on when you need it. We walk you through mutual funds, staggered entry (STP), fixed deposits and bonds.",
       points=[("Match the horizon", "Money needed within 3 years usually suits deposits or debt funds; longer goals can take equity risk."), ("Stagger if unsure", "A systematic transfer plan moves money from a debt fund to equity over months."), ("Keep an emergency fund", "Set aside 6 months of expenses before investing the rest."), ("No lock-in surprises", "We point out exit loads, lock-ins and premature-withdrawal rules first.")],
       steps=["Share the amount range and when you may need the money.", "We explain the options and their risks side by side.", "You read the documents and decide.", "You invest from your own bank account; we help with the paperwork."],
       faqs=[("Should I invest all at once or through an STP?", "Neither is always better. An STP reduces the regret of investing just before a fall, while investing at once keeps more money in the market for longer. Your comfort with short-term falls should decide."), ("What is the minimum lump sum?", "Mutual funds often start at ₹1,000–₹5,000; fixed deposits at ₹1,000–₹10,000, depending on the bank."), ("Is my money safe in a debt fund?", "Debt funds carry interest-rate and credit risk and are not guaranteed. Bank FDs are insured by DICGC up to ₹5 lakh per depositor per bank.")],
       related=["mutual-funds", "fixed-deposits", "bonds"], cta="Get a free call back", strong=True),
  dict(slug="explore-fixed-deposits", kind="invest", pick="Fixed Deposits", ess=("fixed-deposits", "fd"), name="fixed deposits",
       title="Explore Fixed Deposits: Compare Rates and Book with Help | Kakani Wealth",
       desc="Compare bank and small finance bank FD rates for regular and senior citizens, with source and check date, then get help choosing tenure and payout. DICGC cover explained.",
       eyebrow="Fixed deposits", h1="Find the right fixed deposit for your money",
       lede="Compare indicative bank and small finance bank rates, choose a tenure and payout, and understand DICGC cover before you book directly with the bank.",
       points=[("Known return", "The rate is fixed for the tenure you book."), ("Senior citizen extra", "Most banks pay seniors 0.25–0.50% more."), ("DICGC cover", "Insured up to ₹5 lakh per depositor per bank, including interest."), ("Spread it", "Split large sums across banks and tenures (an FD ladder).")],
       steps=["Compare rates on our FD rates page.", "Tell us the amount and tenure you are considering.", "We explain payout options, tax and premature-withdrawal rules.", "You open the FD directly with the bank."],
       faqs=[("Are small finance bank FDs safe?", "They are scheduled banks regulated by RBI and covered by DICGC up to ₹5 lakh per depositor per bank. Above that, safety depends on the bank."), ("Is FD interest taxable?", "Yes, at your slab rate. Banks deduct TDS above a threshold; Form 15G/15H can be submitted if eligible."), ("Can I break an FD early?", "Usually yes, with a penalty on the rate. Some tax-saver and non-callable FDs cannot be broken.")],
       related=["fd-interest-rates", "senior-citizen-fd", "small-finance-bank-fd"], cta="Get help choosing an FD", strong=True, extra_link=("/fixed-deposits/compare-fd-rates/", "Compare FD rates →")),
  dict(slug="invest-in-bonds", kind="invest", pick="Bonds", ess=("bonds", "bonds"), name="bonds",
       title="Invest in Bonds in India: How It Works, Risks, Where to Buy | Kakani Wealth",
       desc="How to invest in bonds in India: government securities, corporate bonds, 54EC and tax-free bonds, credit ratings and the risks. Information and enquiry; no live prices shown.",
       eyebrow="Bonds", h1="Understand bonds before you invest in them",
       lede="Bonds pay fixed interest and return your money at maturity, if the issuer pays. We explain the types, ratings and risks, and where bonds are actually bought.",
       points=[("Regular interest", "Coupons are paid on set dates."), ("Credit ratings", "AAA to below investment grade; a rating is an opinion, not a guarantee."), ("Hold to maturity", "Avoids price risk, but not default risk."), ("Where to buy", "SEBI-registered Online Bond Platforms, stockbrokers or RBI Retail Direct.")],
       steps=["Tell us your amount and how long you can stay invested.", "We explain suitable bond types and their risks.", "You compare issues on a SEBI-registered platform.", "Buy through your own demat account."],
       faqs=[("What is the minimum to invest in bonds?", "Many listed corporate bonds can be bought from about ₹10,000; government securities on RBI Retail Direct from smaller amounts."), ("Are bonds safer than shares?", "Their prices usually move less, but a company bond can default. Government securities carry no credit risk but still move with interest rates."), ("Do you sell bonds?", "Not at present. We provide information and help you understand options; bonds are bought on regulated platforms.")],
       related=["bonds", "corporate-bonds", "capital-gain-bonds"], cta="Ask about bonds", strong=False),
  dict(slug="understand-pms", kind="invest", pick="PMS", ess=None, name="PMS",
       title="What Is PMS? Portfolio Management Services Explained | Kakani Wealth",
       desc="Portfolio Management Services explained: ₹50 lakh minimum, how PMS differs from mutual funds, fees, risks and taxation. APMI-registered PMS distributor (APRN10835).",
       eyebrow="For larger portfolios", h1="Understand PMS before you put ₹50 lakh in one",
       lede="A portfolio manager runs a concentrated portfolio in your own demat account. It can suit large, long-term investors, but fees, concentration and tax work differently from mutual funds.",
       points=[("₹50 lakh minimum", "Set by SEBI, in cash or eligible securities."), ("Your own demat", "You see every stock held."), ("Fees", "Management and possibly performance fees, in the Disclosure Document."), ("Concentration", "Fewer stocks means bigger swings, up and down.")],
       steps=["Tell us your portfolio size and horizon.", "We explain how PMS compares with mutual funds for you.", "You read the Disclosure Document and agreement.", "The portfolio manager onboards you directly."],
       faqs=[("PMS or mutual fund?", "Mutual funds are cheaper, more diversified and taxed only when you sell units. PMS offers a personalised, concentrated portfolio but each trade is taxed in your hands."), ("Can PMS lose money?", "Yes. Returns are not guaranteed and a concentrated portfolio can fall more than the market."), ("How are you paid?", "As an APMI-registered distributor we receive a fee from the portfolio manager, disclosed before you invest.")],
       related=["pms", "aif", "sif"], cta="Talk to us about PMS", strong=False, reg="PMS distribution by Pritesh Kakani, APMI-registered distributor APRN10835. We are not a portfolio manager or investment adviser. Investments in securities are subject to market risks; read the Disclosure Document before investing."),
  dict(slug="compare-home-loans", kind="loan", pick="Home loan", ess=("loans", "home-loan"), name="home loans",
       title="Compare Home Loan Options: Rates, Fees, Tenure, Eligibility | Kakani Wealth",
       desc="How to compare home loans: interest rate type, processing fees, tenure, prepayment terms and eligibility. Information only; we have no lender tie-ups and register interest only.",
       eyebrow="Home loans · information", h1="Compare home loan options the right way",
       lede="The lowest advertised rate is not always the cheapest loan. Compare the rate type, fees, tenure and prepayment terms before you sign.",
       points=[("Rate type", "Most home loans are floating and linked to an external benchmark such as the repo rate."), ("All-in cost", "Add processing fee, legal and valuation charges, and any bundled insurance."), ("Prepayment", "Individuals usually pay no penalty to prepay a floating-rate home loan."), ("Eligibility", "Lenders typically keep EMIs within 40–50% of take-home income.")],
       steps=["Check your eligibility and EMI with our calculators.", "Compare offers from at least three lenders.", "Read the sanction letter for fees and reset terms.", "Apply directly with the lender you choose."],
       faqs=[("Do you arrange home loans?", "Not at present. We have no lender tie-ups; this page is information and the form only registers your interest."), ("What credit score do I need?", "Many lenders prefer 700–750 or more for their best rates, though policies differ."), ("Fixed or floating rate?", "Floating rates move with the benchmark and are usually prepayable without penalty; fixed rates cost more and often reset after a few years.")],
       related=["home-loan", "home-loan-interest-rates", "home-loan-balance-transfer"], cta="Register interest", strong=False, extra_link=("/loans/home-loan-interest-rates/", "See indicative home loan rates →")),
]

def sticky(apply_href, msg):
    return (f'<div class="m-sticky" role="complementary" aria-label="Quick contact">'
            f'<a class="ms-cb" href="{apply_href}" data-cta="sticky-callback">Request a call back</a>'
            f'<a class="ms-wa" href="{wa(msg)}" target="_blank" rel="noopener">WhatsApp</a></div>')

def page(p):
    e = H.escape
    pts = "".join(f'<div class="mini-card"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in p["points"])
    steps = '<ol class="how-list">' + "".join(f"<li><span>{i+1:02d}</span>{e(x)}</li>" for i, x in enumerate(p["steps"])) + "</ol>"
    ess = ESS.block(*p["ess"], p["name"]) if p["ess"] else ""
    reg = p.get("reg") or ""
    extra = f' <a class="text-link" href="{p["extra_link"][0]}">{p["extra_link"][1]}</a>' if p.get("extra_link") else ""
    wa_btn = f'<a class="btn btn-wa" href="{wa("Hi Pritesh, I would like help with " + p["name"] + ".")}" target="_blank" rel="noopener" data-cta="intent-wa">Chat on WhatsApp</a>' if p["strong"] else ""
    form = M.lead_form(p["kind"], p["pick"], title="Request a call back").replace('class="contact-form lead-form"', f'class="contact-form lead-form" data-pkey="{p["slug"]}"', 1)
    main = f'''    <main class="intent intent-{"primary" if p["strong"] else "secondary"}" data-product="{p["slug"]}">
      <section class="page-hero">
        <div class="wrap">
          <p class="crumbs"><a href="/">Home</a> / {e(p["eyebrow"])}</p>
          <p class="eyebrow eyebrow-light">{e(p["eyebrow"])}</p>
          <h1>{e(p["h1"])}</h1>
          <p class="hero-lede">{e(p["lede"])}</p>
          <div class="hero-actions"><a class="btn btn-accent" href="#apply" data-cta="intent-hero">{e(p["cta"])}</a> {wa_btn}</div>
          <p class="kwh-links"><a href="/expert-call/">Book a free consultation →</a>{extra}</p>
        </div>
      </section>
      <section class="section">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Why people choose it</p><h2>Key benefits</h2></div>
          <div class="mini-grid">{pts}</div>
        </div>
      </section>
{ess}
      <section class="section process" id="apply">
        <div class="wrap split split-top">
          <div><p class="eyebrow eyebrow-light">How it works</p><h2>Four simple steps</h2>{steps}</div>
          {form}
        </div>
      </section>
{M.faq_block(p["faqs"])}
{M.related(p["related"])}
{B.disclaimer(e(reg))}
    </main>
    {sticky("#apply", "Hi Pritesh, I would like help with " + p["name"] + ".")}'''
    if p.get("extra_html"):
        main = main.replace('      <section class="section process" id="apply">', p["extra_html"] + '      <section class="section process" id="apply">', 1)
    if p.get("form_extra"):
        main = main.replace('<label class="kw-hp"', p["form_extra"] + '<label class="kw-hp"', 1)
    B.write(f'{p.get("path", p["slug"])}/index.html', B.page(p["title"], p["desc"], main))

def build_all():
    for p in PAGES:
        page(p)
