"""'Personalise your financial plan' and 'Check my portfolio health' tools (reviewed 25 Dec 2026).
Both run in the visitor's browser; no PAN, statements, income or holdings are sent to us."""
import html as H
import build as B
import market as M

RISK = "Mutual fund investments are subject to market risks; read all scheme-related documents carefully. Automated results are estimates for education, not personalised investment advice."
NOTE_FIELD = '<input type="hidden" name="note" value="" />'


def _form(pkey, title, expert=False):
    f = M.lead_form("invest", "Mutual Funds", title=title)
    f = f.replace('class="contact-form lead-form"', f'class="contact-form lead-form" data-pkey="{pkey}"' + (' data-kind="expert"' if expert else ""), 1)
    return f.replace('<label class="kw-hp"', NOTE_FIELD + '<label class="kw-hp"', 1)


def _num(name, label, ph, req=True):
    return f'<label>{label}<input name="{name}" inputmode="numeric" placeholder="{ph}"{" required" if req else ""} /></label>'


def financial_plan():
    goals = [("Retirement", "25", "", "30000000"), ("Child's education", "12", "8", "2500000"), ("Home down payment", "5", "", "2000000"), ("Car", "3", "", "800000"), ("Wealth creation", "15", "", "10000000"), ("Travel or other goal", "2", "", "300000")]
    grows = "".join(f'<div class="fp-goal" data-name="{n}"{f" data-infl={chr(34)}{i}{chr(34)}" if i else ""}><label class="fp-gk"><input type="checkbox" /> {n}</label><input class="fg-cost" inputmode="numeric" placeholder="Cost today, e.g. {int(c):,}" aria-label="{n} cost today" /><select class="fg-yrs" aria-label="Years away">' + "".join(f'<option value="{y}"{" selected" if str(y) == d else ""}>{y} yrs</option>' for y in range(1, 36)) + '</select></div>' for n, d, i, c in goals)
    rq = lambda n, q, opts: f'<fieldset class="fp-r"><legend>{q}</legend>' + "".join(f'<label><input type="radio" name="{n}" value="{p}"{" required" if k == 0 else ""} /> {t}</label>' for k, (t, p) in enumerate(opts)) + "</fieldset>"
    main = f'''    <main data-product="financial-plan">
      <section class="page-hero"><div class="wrap">
        <p class="crumbs"><a href="/">Home</a> / Personalise your financial plan</p><p class="eyebrow eyebrow-light">Free · 3 minutes · Private</p>
        <h1>Personalise your financial plan</h1>
        <p class="hero-lede">Answer a few questions about your money and goals. Get an action plan with your risk profile, emergency fund, protection gaps and the monthly SIP for each goal. Your numbers stay on your device.</p>
      </div></section>
      <section class="section"><div class="wrap narrow">
        <div class="fp-app" id="fp-app">
          <div class="fp-top"><span class="fp-count">Step 1 of 4</span><div class="fp-progress"><i></i></div></div>
          <div class="fp-step"><h2>About you</h2><div class="fp-grid">{_num("age", "Your age", "e.g. 32")}{_num("deps", "People who depend on your income", "e.g. 2")}</div><p class="fp-err" role="alert"></p><div class="fp-nav"><button type="button" class="btn btn-accent fp-next">Next</button></div></div>
          <div class="fp-step" hidden><h2>Your money (monthly, approximate)</h2><div class="fp-grid">{_num("income", "Take-home income (₹/month)", "e.g. 100000")}{_num("expenses", "Household expenses (₹/month)", "e.g. 50000")}{_num("emis", "Loan EMIs (₹/month)", "0", False)}{_num("loans", "Total outstanding loans (₹)", "0", False)}{_num("emergency", "Cash and FDs for emergencies (₹)", "0", False)}{_num("invested", "Investments so far (₹)", "0", False)}{_num("lifecover", "Term life cover you have (₹)", "0", False)}{_num("healthcover", "Health insurance cover (₹)", "0", False)}</div><p class="fp-err" role="alert"></p><div class="fp-nav"><button type="button" class="btn btn-ghost fp-back">Back</button><button type="button" class="btn btn-accent fp-next">Next</button></div></div>
          <div class="fp-step" hidden><h2>Your goals</h2><p>Tick your goals and enter today's cost and how many years away each one is.</p><div class="fp-goals">{grows}</div><p class="fp-err" role="alert"></p><div class="fp-nav"><button type="button" class="btn btn-ghost fp-back">Back</button><button type="button" class="btn btn-accent fp-next">Next</button></div></div>
          <div class="fp-step" hidden><h2>Your comfort with risk</h2>
            {rq("r1", "If your investments fell 20% in a year, you would:", [("Sell to stop further losses", 1), ("Wait and do nothing", 2), ("Invest more at lower prices", 3)])}
            {rq("r2", "Your main aim is:", [("Protect my money", 1), ("Balance safety and growth", 2), ("Maximise long-term growth", 3)])}
            {rq("r3", "Your investing experience:", [("New to investing", 1), ("Some mutual funds or stocks", 2), ("Several years through ups and downs", 3)])}
            <p class="fp-err" role="alert"></p><div class="fp-nav"><button type="button" class="btn btn-ghost fp-back">Back</button><button type="button" class="btn btn-accent fp-go">See my plan</button></div></div>
          <div class="fp-step" hidden><h2>Your personalised plan</h2><div id="fp-result"></div>
            <div class="fp-nav"><button type="button" class="btn btn-ghost fp-back">Edit answers</button><button type="button" class="btn btn-ghost fp-print">Print or save as PDF</button><a class="btn btn-accent" href="#apply" data-cta="plan-talk">Get this plan made for you</a></div></div>
        </div>
      </div></section>
      <section class="section process" id="apply"><div class="wrap split split-top">
        <div><p class="eyebrow eyebrow-light">Next step</p><h2>Turn this into a real plan</h2>
          <ol class="how-list"><li><span>01</span>Request a call with your name and mobile; your income and goals figures are not sent.</li><li><span>02</span>Pritesh discusses your plan, risk profile and existing investments.</li><li><span>03</span>We suggest suitable schemes and set up SIPs in your name.</li><li><span>04</span>We review the plan with you every year.</li></ol></div>
        {_form("financial-plan", "Talk to Pritesh about my plan", True)}
      </div></section>
{M.faq_block([("Is my data stored?", "No. Your figures are processed in your browser and are not sent to us. If you request a call, we receive only your name, mobile and a short summary such as your risk profile and number of goals."), ("How accurate is the plan?", "It uses standard assumptions for inflation and returns; real returns vary. Treat it as a starting point for a conversation."), ("Do you charge for planning?", "No. As an AMFI-registered distributor (ARN-373766) we are paid commission by fund houses on regular plans, disclosed upfront."), ("Do you sell insurance?", "No. The plan shows protection gaps; buy insurance from insurers or IRDAI-licensed intermediaries.")])}
{B.disclaimer(H.escape(RISK))}
    </main>
    <script src="/assets/fplan.js" defer></script>'''
    B.write("financial-plan/index.html", B.page("Personalise Your Financial Plan: Free Goal-Based Planner | Kakani Wealth", "Free personalised financial plan in 3 minutes: risk profile, emergency fund, insurance gaps and the monthly SIP for each goal. Your numbers stay on your device.", main))


def portfolio_health():
    main = f'''    <main data-product="portfolio-health">
      <section class="page-hero"><div class="wrap">
        <p class="crumbs"><a href="/">Home</a> / <a href="/portfolio-review/">Portfolio review</a> / Portfolio health check</p><p class="eyebrow eyebrow-light">Free · Instant · No PAN needed</p>
        <h1>Check my portfolio health</h1>
        <p class="hero-lede">Add the mutual funds you hold and get an instant health score: number of funds, duplicate categories, sector and small cap exposure, regular vs direct plans, and 1-, 3- and 5-year returns from public NAV data.</p>
      </div></section>
      <section class="section"><div class="wrap narrow">
        <div class="ph-app" id="ph-app">
          <h2>1. Add your funds</h2>
          <label class="ph-search">Search a fund by name<input id="ph-q" autocomplete="off" placeholder="e.g. Parag Parikh Flexi Cap" /></label>
          <div id="ph-results" class="ph-results"></div>
          <div id="ph-funds"></div>
          <h2>2. Get your score</h2>
          <button type="button" class="btn btn-accent" id="ph-run" disabled>Check my portfolio health</button>
          <div id="ph-report" class="ph-report" aria-live="polite"></div>
          <p class="small-note">Your fund list and values stay in your browser. Fund data: NAVs published by <a href="https://www.amfiindia.com/net-asset-value" target="_blank" rel="noopener noreferrer">AMFI</a>, fetched live from the free public service <a href="https://www.mfapi.in/" target="_blank" rel="noopener noreferrer">mfapi.in</a> (not affiliated with AMFI); returns and scores calculated by Kakani Wealth. Prefer a full review including stock overlap? <a href="/portfolio-review/">Book a free portfolio review</a>.</p>
        </div>
      </div></section>
      <section class="section process" id="apply"><div class="wrap split split-top">
        <div><p class="eyebrow eyebrow-light">Go deeper</p><h2>Get a detailed review from Pritesh</h2>
          <ol class="how-list"><li><span>01</span>Request a call; only your name, mobile and score summary are sent.</li><li><span>02</span>Keep your free CAS (from CAMS, KFintech or MF Central) ready.</li><li><span>03</span>We go through it on screen, including stock-level overlap and tax.</li><li><span>04</span>You get a written action plan.</li></ol></div>
        {_form("portfolio-health", "Get my detailed review", True)}
      </div></section>
{M.faq_block([("Why not fetch my portfolio with my PAN?", "Pulling your holdings from MF Central or registrars needs your explicit consent through their own OTP process and a registered integration. We never ask for PAN on our website; you can download your CAS yourself and review it with us on a call."), ("Is the score advice?", "No, it is an automated checklist; decisions should consider your goals, tax and risk."), ("Why might returns differ from my statement?", "Statements show your personal returns based on your purchase dates; we show each fund's NAV-based CAGR.")])}
{B.disclaimer(H.escape(RISK))}
    </main>
    <script src="/assets/health.js" defer></script>'''
    B.write("portfolio-health/index.html", B.page("Check My Portfolio Health: Free Mutual Fund Health Score | Kakani Wealth", "Free mutual fund portfolio health check: instant score for overlap risk, duplicate categories, sector and small cap exposure, regular vs direct plans and 1/3/5-year returns. No PAN needed.", main))


def build_all():
    financial_plan()
    portfolio_health()
