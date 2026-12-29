"""'₹X lakh FD interest per month / for 1 year' pages (29 Dec 2026). All figures are computed here from stated
illustrative rates; they are not any bank's quote. Post Office TD rates: Govt notification for Oct–Dec 2026."""
import html as H
import build as B
import market as M

RATES = [6.5, 7.0, 7.5, 8.0, 8.5]
PO = [("1 year", 1, 6.90), ("2 years", 2, 7.00), ("3 years", 3, 7.10), ("5 years", 5, 7.50)]
BASE = "fixed-deposits/interest"

def inr(x):
    x = int(round(x)); s = str(x)
    if len(s) <= 3: return "₹" + s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return "₹" + ",".join(parts + [tail])

def amt_label(p):
    return f"₹{p // 10000000} crore" if p >= 10000000 else f"₹{p // 100000} lakh"

def mat(p, r, y):  # quarterly compounding
    return p * (1 + r / 400) ** (4 * y)

def monthly(p, r):  # monthly payout FDs pay a slightly discounted rate; this is the simple approximation
    return p * r / 1200

AMOUNTS_M = [100000, 200000, 300000, 500000, 1000000, 2000000, 2500000, 3000000, 4000000, 5000000, 10000000, 30000000]
AMOUNTS_Y = [100000, 200000, 500000, 1000000]

def slug_m(p): return f"{p // 10000000}-crore-fd-interest-per-month" if p >= 10000000 else f"{p // 100000}-lakh-fd-interest-per-month"
def slug_y(p, y=1): return f"{p // 100000}-lakh-fd-interest-for-{y}-year" + ("s" if y > 1 else "")

PAGES = [("m", p, 1) for p in AMOUNTS_M] + [("y", p, 1) for p in AMOUNTS_Y] + [("y", 100000, 5), ("po", 300000, 0)]

def _slug(kind, p, y):
    return slug_m(p) if kind == "m" else slug_y(p, y) if kind == "y" else f"{p // 100000}-lakh-post-office-fd-interest"

def _title(kind, p, y):
    a = amt_label(p)
    if kind == "m": return f"{a} FD Interest Per Month", f"{a} FD interest per month: how much you earn"
    if kind == "y": return (f"{a} FD Interest for {y} Year{'s' if y > 1 else ''}", f"{a} FD for {y} year{'s' if y > 1 else ''}: interest and maturity")
    return f"{a} Post Office FD Interest", f"{a} in a Post Office Time Deposit: interest for 1, 2, 3 and 5 years"

def _related(cur):
    out = []
    for k, p, y in PAGES:
        s = _slug(k, p, y)
        if s != cur: out.append(f'<a href="/{BASE}/{s}/">{_title(k, p, y)[0]}</a>')
    return "".join(out)

def page(kind, p, y):
    slug = _slug(kind, p, y); t, h1 = _title(kind, p, y); a = amt_label(p)
    if kind == "m":
        quick = f"At 7% a year, a {a} FD with monthly payout pays about <b>{inr(monthly(p, 7))} a month</b> ({inr(p * 0.07)} a year). At 8% it is about {inr(monthly(p, 8))}."
        rows = "".join(f"<tr><td>{r}%</td><td>{inr(monthly(p, r))}</td><td>{inr(p * r / 100)}</td><td>{inr(mat(p, r, 5))}</td></tr>" for r in RATES)
        table = f'<table class="mk-table"><thead><tr><th>Interest rate</th><th>Monthly payout (approx.)</th><th>Interest per year</th><th>Cumulative FD value after 5 years</th></tr></thead><tbody>{rows}</tbody></table>'
    elif kind == "y":
        quick = f"At 7% with quarterly compounding, {a} grows to <b>{inr(mat(p, 7, y))}</b> in {y} year{'s' if y > 1 else ''}, earning {inr(mat(p, 7, y) - p)} in interest."
        rows = "".join(f"<tr><td>{r}%</td><td>{inr(mat(p, r, y))}</td><td>{inr(mat(p, r, y) - p)}</td><td>{inr(mat(p, r + 0.5, y) - p)}</td></tr>" for r in RATES)
        table = f'<table class="mk-table"><thead><tr><th>Interest rate</th><th>Maturity value</th><th>Interest earned</th><th>Interest at senior rate (+0.5%)</th></tr></thead><tbody>{rows}</tbody></table>'
    else:
        quick = f"In a Post Office 5-year Time Deposit at 7.5% (October–December 2026), {a} earns about <b>{inr(mat(p, 7.5, 5) - p)}</b> over 5 years."
        rows = "".join(f"<tr><td>{n}</td><td>{r}%</td><td>{inr(p * r / 100 if yy == 1 else mat(p, r, yy) - p)}</td><td>{inr(mat(p, r, yy))}</td></tr>" for n, yy, r in PO)
        table = f'<table class="mk-table"><thead><tr><th>Tenure</th><th>Rate (Oct–Dec 2026)</th><th>Interest earned</th><th>Value at maturity (if interest reinvested)</th></tr></thead><tbody>{rows}</tbody></table><p class="info-note">Post Office Time Deposits compute interest quarterly but pay it yearly; the value shown assumes you reinvest it. The 5-year TD qualifies for Section 80C under the old regime. Rates are set by the Government every quarter.</p>'
    yearly_int = p * 0.07
    tds = ("At 7%, yearly interest of " + inr(yearly_int) + (" is above" if yearly_int > 50000 else " is within") +
           " the ₹50,000 TDS threshold for a bank (₹1 lakh for senior citizens). Banks deduct 10% TDS above the threshold if PAN is given; you can submit Form 15G or 15H if your total income is below the taxable limit.")
    banks = -(-p // 500000)
    safety = (f"DICGC insures bank deposits up to ₹5 lakh per depositor per bank, including interest. To keep {a} fully insured, spread it across at least {banks} banks"
              f"{', keeping each below ₹5 lakh with interest' if banks > 1 else ''}. NBFC and corporate FDs are not DICGC-insured." if kind != "po" else
              "Post Office deposits are Government of India small savings schemes, so they are backed by the Government rather than DICGC.")
    faqs = [(f"How much interest will {a} earn in an FD?", re_txt(quick)),
            ("Is FD interest taxable?", "Yes. Interest is added to your income and taxed at your slab rate every year, whether paid out or reinvested."),
            ("Do senior citizens get more?", "Most banks pay senior citizens 0.25% to 0.75% more, and the TDS threshold is ₹1 lakh a year."),
            ("Are these the actual bank rates?", "No. The table uses round illustrative rates. Check the bank's current rate card, or ask us to compare for your amount and tenure.")]
    pick = M.lead_form("invest", "Fixed Deposits", title=f"Get the best rate for your {a}")
    pick = pick.replace('class="contact-form lead-form"', f'class="contact-form lead-form" data-pkey="fd-amount" data-kind="fd-amount"', 1)
    main = f'''    <main data-product="fd-amount">
      <section class="page-hero"><div class="wrap">
        <p class="crumbs"><a href="/">Home</a> / <a href="/fixed-deposits/">Fixed Deposits</a> / <a href="/{BASE}/">FD interest by amount</a> / {t}</p>
        <p class="eyebrow eyebrow-light">Worked examples · Updated 29 Dec 2026</p>
        <h1>{h1}</h1>
        <p class="hero-lede">{quick}</p>
        <div class="hero-actions"><a class="btn btn-accent" href="#fd-lead">Get the best rate for {a}</a><a class="btn btn-ghost-light" href="/calculators/fd-calculator/">Open FD calculator</a></div>
      </div></section>
      <section class="section"><div class="wrap fa-wrap">
        <article class="fa-main">
          <h2>{t} at different rates</h2>
          <div class="table-wrap">{table}</div>
          <p class="info-note">Illustrative calculations at round rates, not quotes. Monthly payout FDs usually pay a slightly lower effective rate than shown. Cumulative values assume quarterly compounding.</p>
          <h2>Tax and TDS</h2><p>{tds}</p>
          <h2>Keeping it safe</h2><p>{safety}</p>
          <h2>How to get more from {a}</h2>
          <ul><li>Compare small finance bank rates; they are often 0.5% to 1% higher and DICGC-insured like other banks.</li><li>Split into several FDs (laddering) so you can break only what you need. <a href="/fixed-deposits/fd-laddering/">FD laddering →</a></li><li>Choose cumulative payout if you don't need monthly income; it earns slightly more.</li><li>Senior citizens: compare with SCSS and POMIS. <a href="/blog/senior-citizen-fd-guide/">Senior citizen FD guide →</a></li></ul>
        </article>
        <aside class="fa-side" id="fd-lead"><div class="fa-card"><h3>Free 10-minute rate check</h3><p class="oa-small">Tell us your amount and tenure. Pritesh will compare current DICGC-insured bank rates for you. No fees, no obligation.</p>{pick}</div></aside>
      </div></section>
{M.faq_block(faqs)}
      <section class="section fd-guides"><div class="wrap"><div class="section-head"><h2>FD interest for other amounts</h2></div><div class="fd-guide-grid">{_related(slug)}</div></div></section>
{B.disclaimer()}
    </main>'''
    desc = H.unescape(re_txt(quick))[:150]
    B.write(f"{BASE}/{slug}/index.html", B.page(f"{t}: Interest Table at 6.5%–8.5% (2026) | Kakani Wealth", desc, main))
    return slug

def re_txt(s):
    import re
    return re.sub(r"<[^>]+>", "", s)

def hub():
    cards = "".join(f'<a class="blog-card" href="/{BASE}/{_slug(k, p, y)}/"><h3>{_title(k, p, y)[0]}</h3><p>{re_txt(_title(k, p, y)[1])}</p><span class="blog-cm">See the table →</span></a>' for k, p, y in PAGES)
    main = f'''    <main>
{M.hero("Fixed Deposits", "FD interest by amount", "How much interest ₹1 lakh to ₹3 crore earns in an FD: monthly payout, yearly interest and 5-year maturity at 6.5% to 8.5%, with tax and DICGC notes.", [("Fixed deposits", "/fixed-deposits/"), ("FD interest by amount", None)], "#amounts", "See amounts")}
      <section class="section" id="amounts"><div class="wrap"><div class="blog-grid">{cards}</div></div></section>
{B.disclaimer()}
    </main>'''
    B.write(f"{BASE}/index.html", B.page("FD Interest by Amount: ₹1 Lakh to ₹3 Crore, Monthly and Yearly | Kakani Wealth",
            "FD interest tables for ₹1 lakh, ₹5 lakh, ₹10 lakh, ₹50 lakh, ₹1 crore and more: monthly payout, yearly interest and maturity at 6.5%–8.5%.", main))

def build_all():
    for k, p, y in PAGES: page(k, p, y)
    hub()
