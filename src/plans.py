"""Goal-based investment plans and the Portfolio Review page (reviewed 25 Dec 2026).
Allocations are illustrative by fund CATEGORY, not scheme recommendations. Distributor: AMFI ARN-373766."""
import html as H
import build as B
import market as M

RISK = "Mutual fund investments are subject to market risks; read all scheme-related documents carefully. Illustrative allocations are by fund category and are not a recommendation; the right mix depends on your risk profile, goals and time horizon."
WA = "https://wa.me/918618302179?text="

PLANS = [
 dict(slug="long-term-wealth", group="portfolio", calc="sip", name="Long-term wealth plan", horizon="7+ years", risk="High",
  tag="Grow wealth over 7 years or more with a diversified equity portfolio.",
  who="Investors building wealth for goals at least seven years away who can stay invested through market falls.",
  mix=[("Large cap or index funds", 40), ("Flexi cap funds", 35), ("Mid cap funds", 15), ("Short-duration debt", 10)],
  how=["Start a monthly SIP and step it up every year.", "Rebalance once a year to the target mix.", "Shift gradually to safer funds in the last 2–3 years before you need the money."],
  faqs=[("How much should I invest?", "Use the SIP calculator to work back from your target amount."), ("What if markets fall?", "Long-term plans expect falls; continuing SIPs buys more units at lower prices.")]),
 dict(slug="short-term-goals", group="portfolio", calc="lumpsum", name="Short-term goals plan", horizon="1–3 years", risk="Low to moderate",
  tag="Park money for goals 1–3 years away with lower volatility than equity.",
  who="People saving for a car, a down payment, a wedding or fees within three years.",
  mix=[("Short-duration or corporate bond funds", 50), ("Arbitrage funds", 30), ("Money market funds", 20)],
  how=["Invest a lump sum or monthly amount.", "Choose funds whose maturity profile matches your goal date.", "Withdraw in the final months as payments fall due."],
  faqs=[("Is this better than an FD?", "Returns are not fixed; tax and flexibility differ. See debt funds vs FD."), ("Can it lose money?", "Debt funds can fall slightly when rates rise or a holding is downgraded.")]),
 dict(slug="cash-management", group="portfolio", calc="fd", name="Cash management plan", horizon="Days to 12 months", risk="Low",
  tag="Keep idle cash working with quick access, instead of a low-interest savings account.",
  who="Anyone holding cash for a few weeks or months, such as a bonus waiting to be invested or business surplus.",
  mix=[("Liquid funds", 70), ("Overnight or money market funds", 30)],
  how=["Move surplus from your savings account.", "Redeem when needed; liquid funds usually pay by the next business day.", "Use an STP to move money into equity gradually if you plan to invest long term."],
  faqs=[("Is there instant redemption?", "Some liquid funds offer instant redemption up to a limit."), ("How is it taxed?", "Gains are taxed at your slab rate.")]),
 dict(slug="tax-saver", group="portfolio", calc="elss", name="Tax saver plan (ELSS)", horizon="3+ years (lock-in)", risk="High",
  tag="Save tax under Section 80C (old regime) while investing in equity with the shortest lock-in.",
  who="Old-regime taxpayers with unused 80C room and a long-term view.",
  mix=[("ELSS funds", 100)],
  how=["Invest monthly from April rather than in a March rush.", "Each instalment is locked for 3 years.", "Continue holding after lock-in if the goal is long-term."],
  faqs=[("Does this help in the new regime?", "No 80C deduction in the new regime."), ("How much tax can I save?", "Up to about ₹46,800 a year in the 30% slab on ₹1.5 lakh, including cess.")]),
 dict(slug="emergency-fund", group="portfolio", calc="rd", name="Emergency fund plan", horizon="Always available", risk="Low",
  tag="Build 6 months of expenses in safe, quick-to-access options.",
  who="Everyone, before taking investment risk.",
  mix=[("Savings account or sweep-in FD", 30), ("Liquid funds", 70)],
  how=["Set a target of six months of essential expenses.", "Build it with a monthly transfer plus bonuses.", "Refill after any use before resuming other investing."],
  faqs=[("Why not equity?", "It may fall when you need the money most."), ("How big should it be?", "Six months is common; more if income is irregular.")]),
 dict(slug="child-education", group="life", calc="education", name="Child education plan", horizon="5–18 years", risk="Moderate to high",
  tag="Plan for school and college costs with a goal date and an amount in future rupees.",
  who="Parents planning for higher education, in India or abroad.",
  mix=[("Flexi cap or large cap funds", 50), ("Mid cap funds", 15), ("Hybrid funds", 20), ("Debt funds", 15)],
  how=["Estimate the future cost with education inflation.", "Start a SIP early and step it up.", "Move to debt and liquid funds over the last 3 years."],
  faqs=[("Should I consider Sukanya Samriddhi?", "For a daughter, SSY can be a stable, tax-free part of the plan."), ("Do I need insurance too?", "Term cover on the earning parent protects the goal.")]),
 dict(slug="retirement", group="life", calc="retire", name="Retirement plan", horizon="10–35 years", risk="Moderate to high",
  tag="Build a retirement corpus that can pay you a monthly income for 25–30 years.",
  who="Working professionals and business owners at any age.",
  mix=[("Index and flexi cap funds", 55), ("Mid cap funds", 10), ("Hybrid funds", 15), ("Debt funds or PPF/EPF", 20)],
  how=["Estimate retirement expenses and corpus with the retirement calculator.", "Combine EPF, PPF or NPS with equity funds.", "At retirement, draw income with an SWP from a balanced mix."],
  faqs=[("When should I start?", "As early as possible; every five years of delay raises the monthly amount sharply."), ("Is NPS part of this?", "It can be; it is low-cost but partly locked until 60.")]),
 dict(slug="first-crore", group="life", calc="stepup", name="My first crore plan", horizon="10–20 years", risk="High",
  tag="Reach ₹1 crore with a step-up SIP and a clear timeline.",
  who="Young earners who want a concrete, motivating milestone.",
  mix=[("Index or large cap funds", 40), ("Flexi cap funds", 35), ("Mid and small cap funds", 25)],
  how=["Pick a timeline (for example 15 years).", "Use the step-up SIP calculator to find the starting amount.", "Raise the SIP every year with your salary."],
  faqs=[("How much SIP for ₹1 crore in 15 years?", "At an assumed 12%, about ₹20,000 a month flat, or roughly ₹12,000 with a 10% yearly step-up. Returns are not guaranteed."), ("Is ₹1 crore enough?", "It is a milestone; inflation means it will be worth less than today.")]),
 dict(slug="dream-planner", group="life", calc="goal", name="Dream planner", horizon="Your choice", risk="Depends on horizon",
  tag="A home down payment, a world trip or a sabbatical: plan any goal with a date and amount.",
  who="Anyone with a specific goal that does not fit the other plans.",
  mix=[("Under 3 years: debt and arbitrage", 100)],
  how=["Write the goal, today's cost and date.", "Use the goal planner for the monthly SIP needed.", "Choose funds by horizon: debt for short goals, equity for long ones."],
  faqs=[("Can I plan several goals?", "Yes, link each goal to its own SIP."), ("What if my date changes?", "Adjust the SIP or the fund mix.")]),
]


def mixbar(mix):
    cols = ["#0f3d5e", "#2f9e95", "#e0b84a", "#9aa9b8", "#6b4f9e"]
    bar = "".join(f'<span style="width:{p}%;background:{cols[i % 5]}" title="{H.escape(n)} {p}%"></span>' for i, (n, p) in enumerate(mix))
    leg = "".join(f'<li><i style="background:{cols[i % 5]}"></i>{H.escape(n)} <b>{p}%</b></li>' for i, (n, p) in enumerate(mix))
    return f'<div class="plan-mix"><div class="pm-bar">{bar}</div><ul class="pm-leg">{leg}</ul></div>'


def plan_page(p):
    e = H.escape
    how = "".join(f"<li><span>{i+1:02d}</span>{e(x)}</li>" for i, x in enumerate(p["how"]))
    others = "".join(f'<a class="other-link" href="/investment-plans/{q["slug"]}/">{e(q["name"])} →</a>' for q in PLANS if q["slug"] != p["slug"])
    form = M.lead_form("invest", "Mutual Funds", title="Get this plan made for you").replace('class="contact-form lead-form"', f'class="contact-form lead-form" data-pkey="plan-{p["slug"]}"', 1)
    mix_note = "For goals under 3 years use debt and arbitrage funds; for 3–7 years a hybrid mix; for 7+ years mostly equity." if p["slug"] == "dream-planner" else ""
    main = f'''    <main data-product="plan-{p["slug"]}">
      <section class="page-hero"><div class="wrap">
        <p class="crumbs"><a href="/">Home</a> / <a href="/investment-plans/">Investment plans</a> / {e(p["name"])}</p>
        <p class="eyebrow eyebrow-light">{"Portfolio plan" if p["group"] == "portfolio" else "Life goal plan"}</p>
        <h1>{e(p["name"])}</h1><p class="hero-lede">{e(p["tag"])}</p>
        <div class="hero-actions"><a class="btn btn-accent" href="#apply" data-cta="plan-hero">Get this plan made for you</a> <a class="btn btn-wa" target="_blank" rel="noopener" href="{WA}Hi%20Pritesh%2C%20I%20am%20interested%20in%20the%20{e(p['name']).replace(' ', '%20')}.">Chat on WhatsApp</a></div>
      </div></section>
      <section class="section"><div class="wrap">
        <div class="plan-facts"><div><b>Horizon</b><span>{e(p["horizon"])}</span></div><div><b>Risk level</b><span>{e(p["risk"])}</span></div><div><b>Suits</b><span>{e(p["who"])}</span></div></div>
        <div class="section-head center" style="margin-top:2rem"><p class="eyebrow">Illustrative mix</p><h2>How the money could be split</h2></div>
        {mixbar(p["mix"])}<p class="small-note">{e(mix_note)} By fund category, for illustration only; we help you choose specific schemes after understanding your risk profile.</p>
      </div></section>
      <section class="section calculators alt"><div class="wrap">
        <div class="section-head center"><p class="eyebrow">Plan the numbers</p><h2>Calculate your monthly amount</h2></div>
        <div class="calc-card"><form class="calc-form" id="calc-form" autocomplete="off"></form><div class="calc-result" id="calc-result" aria-live="polite"></div></div>
      </div></section>
      <section class="section process" id="apply"><div class="wrap split split-top">
        <div><p class="eyebrow eyebrow-light">How it works</p><h2>Three steps</h2><ol class="how-list">{how}</ol>
          <p>Plans are reviewed with you every year, and you can ask for a <a href="/portfolio-review/">free portfolio review</a> any time.</p></div>
        {form}
      </div></section>
{M.faq_block(p["faqs"] + [("How is Kakani Wealth paid?", "We are an AMFI-registered distributor (ARN-373766) and receive commission from fund houses on regular plans, disclosed before you invest. There is no fee to you.")])}
      <section class="section alt"><div class="wrap"><div class="section-head center"><h2>Other plans</h2></div><div class="other-grid">{others}</div></div></section>
{B.disclaimer(e(RISK))}
    </main>'''
    B.write(f"investment-plans/{p['slug']}/index.html", B.page(f"{p['name']}: Goal-Based Investing | Kakani Wealth", p["tag"] + " Illustrative mix, calculator and a free plan from an AMFI-registered distributor.", main, f' data-calc="{p["calc"]}"'))


def hub():
    e = H.escape
    def cards(g):
        return "".join(f'<a class="mini-card plan-card" href="/investment-plans/{p["slug"]}/"><h3>{e(p["name"])}</h3><p>{e(p["tag"])}</p><span class="plan-meta">{e(p["horizon"])} · {e(p["risk"])} risk</span></a>' for p in PLANS if p["group"] == g)
    main = f'''    <main>
      <section class="page-hero"><div class="wrap">
        <p class="crumbs"><a href="/">Home</a> / Investment plans</p><p class="eyebrow eyebrow-light">Goal-based investing</p>
        <h1>If you have a goal, there is a plan for it</h1>
        <p class="hero-lede">Pick a goal, see an illustrative fund mix and calculate the monthly amount. Pritesh then builds your actual plan with schemes that fit your risk profile, free of charge.</p>
        <div class="hero-actions"><a class="btn btn-accent" href="/financial-plan/" data-cta="plans-fplan">Personalise your financial plan</a> <a class="btn btn-light" href="#plans">Explore plans</a> <a class="btn btn-wa" href="/portfolio-review/">Already investing? Get a free review</a></div>
      </div></section>
      <section class="section" id="plans"><div class="wrap">
        <div class="section-head center"><p class="eyebrow">Portfolio plans</p><h2>For how long you want to invest</h2></div><div class="mini-grid">{cards("portfolio")}</div>
        <div class="section-head center" style="margin-top:2.5rem"><p class="eyebrow">Life goal plans</p><h2>For what you want to achieve</h2></div><div class="mini-grid">{cards("life")}</div>
      </div></section>
      <section class="section alt"><div class="wrap narrow blog-body">
        <h2>Why plan by goal?</h2><p>Linking each investment to a goal and a date decides the right mix of equity and debt, keeps you invested through market falls, and shows clearly whether you are on track.</p>
        <h2>How it works</h2><ol><li>Choose a goal and enter its cost and date in the calculator.</li><li>Request a call; we discuss your risk profile, existing investments and cash flow.</li><li>We suggest suitable schemes and set up SIPs in your name.</li><li>We review the plan with you every year.</li></ol>
      </div></section>
{M.faq_block([("Do I have to pay for a plan?", "No. As an AMFI-registered distributor we are paid commission by fund houses on regular plans, disclosed upfront."), ("Are these allocations recommendations?", "They are illustrations by fund category; your plan depends on your risk profile and goals."), ("Can I combine plans?", "Yes, most families have several goals running at once.")])}
{B.disclaimer(e(RISK))}
    </main>'''
    B.write("investment-plans/index.html", B.page("Goal-Based Investment Plans: Retirement, Child Education, First Crore | Kakani Wealth", "Goal-based investment plans: long-term wealth, short-term goals, cash management, tax saving, emergency fund, child education, retirement and your first crore, with calculators.", main))


def portfolio_review():
    e = H.escape
    checks = [("Overlap", "Funds that hold the same stocks, so you are less diversified than you think."), ("Performance vs benchmark", "Funds that have lagged their benchmark and category over full market cycles."),
              ("Costs", "Expense ratios, and whether each holding is a regular or direct plan."), ("Asset allocation", "Whether your equity, debt and gold mix still matches your goals and age."),
              ("Goal fit", "Whether each investment is linked to a goal with a suitable horizon."), ("Tax efficiency", "Short- vs long-term gains, the ₹1.25 lakh LTCG exemption and tax-smart withdrawals."),
              ("Too many funds", "Duplicate funds in the same category that add complexity, not returns."), ("Housekeeping", "KYC status, nominees, bank details and old folios.")]
    grid = "".join(f'<div class="ess-item"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in checks)
    selfq = ["I hold more than 8 mutual funds", "I don't know why I own some of my funds", "I haven't reviewed my portfolio in the last year", "Some of my SIPs were started more than 5 years ago", "My funds have no nominee or my KYC may be outdated", "I'm not sure if I'm on track for retirement"]
    sc = "".join(f'<label class="pr-q"><input type="checkbox" /> {e(q)}</label>' for q in selfq)
    form = M.lead_form("invest", "Mutual Funds", title="Book your free portfolio review").replace('class="contact-form lead-form"', 'class="contact-form lead-form" data-pkey="portfolio-review" data-kind="expert"', 1)
    main = f'''    <main data-product="portfolio-review">
      <section class="page-hero"><div class="wrap">
        <p class="crumbs"><a href="/">Home</a> / Portfolio review</p><p class="eyebrow eyebrow-light">Free · No obligation</p>
        <h1>Free mutual fund portfolio review</h1>
        <p class="hero-lede">Find out which of your funds are doing their job and which need a closer look. Pritesh reviews your whole portfolio on a call and gives you a clear, written action plan.</p>
        <div class="hero-actions"><a class="btn btn-accent" href="/portfolio-health/" data-cta="review-health">Check my portfolio health</a> <a class="btn btn-light" href="#apply" data-cta="review-hero">Book my free review</a> <a class="btn btn-wa" target="_blank" rel="noopener" href="{WA}Hi%20Pritesh%2C%20I%20would%20like%20a%20free%20portfolio%20review.">Chat on WhatsApp</a></div>
      </div></section>
      <section class="section"><div class="wrap">
        <div class="section-head center"><p class="eyebrow">What we check</p><h2>Eight checks on your portfolio</h2></div><div class="ess-grid">{grid}</div>
      </div></section>
      <section class="section alt"><div class="wrap narrow">
        <div class="section-head center"><p class="eyebrow">Quick self-check</p><h2>Do you need a review?</h2></div>
        <div class="pr-check" id="pr-check">{sc}<p class="pr-score" id="pr-score" aria-live="polite">Tick what applies to you.</p></div>
      </div></section>
      <section class="section process" id="apply"><div class="wrap split split-top">
        <div><p class="eyebrow eyebrow-light">How it works</p><h2>Four simple steps</h2>
          <ol class="how-list"><li><span>01</span>Book a slot with the form; no documents needed now.</li><li><span>02</span>Download your free Consolidated Account Statement (CAS) from CAMS, KFintech or MF Central and keep it ready for the call.</li><li><span>03</span>On a 30-minute call, we go through it together on screen.</li><li><span>04</span>You receive a written action plan: keep, watch, switch or consolidate, with reasons and tax impact.</li></ol>
          <p class="small-note">Please do not send statements, PAN or account details through this website, email or WhatsApp. We look at your CAS together on the call. Any changes are made only on your instruction.</p></div>
        {form}
      </div></section>
{M.faq_block([("Is the review really free?", "Yes. If you later invest through us in regular plans, we earn commission from fund houses, which we disclose. You are free to act on the plan anywhere."), ("Do you review direct plans?", "Yes, we review your whole portfolio, including direct plans, stocks you mention and FDs."), ("What do I need?", "Your CAS (free from CAMS, KFintech or MF Central) and an idea of your goals."), ("Will you tell me which funds to sell?", "We explain which funds overlap, lag or no longer fit your goals and the tax impact; decisions are yours."), ("How often should I review?", "Once a year, or after major life events.")])}
{B.disclaimer(e(RISK))}
    </main>
    <script>(function(){{var b=document.getElementById("pr-check");if(!b)return;var o=document.getElementById("pr-score");b.addEventListener("change",function(){{var n=b.querySelectorAll("input:checked").length;o.textContent=n===0?"Tick what applies to you.":n<3?n+" of 6: a quick review could still help tidy things up.":n+" of 6: your portfolio would likely benefit from a review. Book a free slot below.";}});}})();</script>'''
    B.write("portfolio-review/index.html", B.page("Free Mutual Fund Portfolio Review: Overlap, Costs, Performance | Kakani Wealth", "Free mutual fund portfolio review by an AMFI-registered distributor: overlap, performance vs benchmark, costs, asset allocation, tax and a written action plan.", main))


def build_all():
    for p in PLANS:
        plan_page(p)
    hub()
    portfolio_review()
