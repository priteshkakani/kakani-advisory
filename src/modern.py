"""Modern light theme pieces (Paisabazaar-style): hero side card and trust strip on every page-hero page,
and a full credit score landing layout. Content is our own; no invented ratings, customer counts or reviews."""
import build as B

CHK = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#e8f0ff"/><path d="M7 12.5l3 3 7-7" fill="none" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SHIELD = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M12 2l8 3v6c0 5-3.4 9.4-8 11-4.6-1.6-8-6-8-11V5z" fill="#16a34a"/><path d="M8 12l3 3 5-6" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/></svg>'

TRUST = [("AMFI-registered", "Mutual fund distributor ARN-373766"), ("APMI-registered", "PMS distributor APRN10835"),
         ("Pan-India, online", "Video calls, e-KYC and e-sign"), ("Sources shown", "Every rate and ratio is dated and linked")]


def side_card(rel):
    if rel.startswith("credit-score/"):
        return f'''<aside class="ph-card">
            <p class="ph-card-tag">Free · 2 minutes</p>
            <h2 class="ph-card-h">Check your credit health</h2>
            <p class="ph-badge">{SHIELD} No impact on your score · No PAN or OTP needed</p>
            <a class="btn btn-accent btn-block" href="/credit-score/#score-check">Check now ›</a>
            <p class="ph-small">Want your official score? Get it free once a year from <a href="https://www.cibil.com" target="_blank" rel="noopener nofollow">CIBIL</a>, <a href="https://www.experian.in" target="_blank" rel="noopener nofollow">Experian</a>, <a href="https://www.equifax.co.in" target="_blank" rel="noopener nofollow">Equifax</a> or <a href="https://www.crifhighmark.com" target="_blank" rel="noopener nofollow">CRIF</a>.</p>
          </aside>'''
    return f'''<aside class="ph-card">
            <p class="ph-card-tag">Free guidance</p>
            <h2 class="ph-card-h">Talk to an expert</h2>
            <ul class="ph-ticks"><li>{CHK}Plain-language comparison for your situation</li><li>{CHK}One person who answers your calls</li><li>{CHK}No spam; reply within one working day</li></ul>
            <a class="btn btn-accent btn-block" href="/expert-call/">Book a free call ›</a>
            <a class="btn btn-ghost btn-block" href="{B.WA}" target="_blank" rel="noopener noreferrer">Chat on WhatsApp</a>
          </aside>'''


def trust():
    items = "".join(f'<div class="ts-item">{CHK}<div><b>{a}</b><span>{b}</span></div></div>' for a, b in TRUST)
    return f'\n      <section class="trust-strip" aria-label="Why Kakani Wealth"><div class="wrap ts-row">{items}</div></section>'


CS_FEATS = [("📊", "See where you stand", "Know your score band before a lender sees it, so there are no surprises when you apply."),
            ("🔎", "Catch errors early", "Wrong late payments or unknown loans can be disputed and fixed within 30 days under RBI rules."),
            ("💸", "Pay less interest", "A higher score can put you in a lender's lower-rate band on home, car and personal loans."),
            ("🛡️", "Spot identity misuse", "Loans or cards opened in your name show up in your report. Lenders must now alert you when they check it."),
            ("💳", "Better cards and limits", "Premium and lifetime-free cards, and higher limits, usually need a strong history."),
            ("🎯", "Plan your next loan", "Time your application and the amount you ask for to match your profile.")]
CS_STEPS = [("Answer 6 quick questions", "Payment history, card use, loan mix, enquiries and age of accounts."),
            ("See your credit health band", "An instant estimate of where you stand, with what helps and what hurts."),
            ("Get the official report", "Download your free annual report from a bureau's own site with your PAN and OTP."),
            ("Fix and improve", "Dispute errors, cut card use below 30% and pay on time; talk to us before your next loan.")]
BANDS = [("300–549", "Poor", "#dc2626"), ("550–649", "Fair", "#ea580c"), ("650–699", "Good", "#ca8a04"), ("700–749", "Very good", "#65a30d"), ("750–900", "Excellent", "#16a34a")]
Y, M, N = '<span class="ic-y" title="Usually yes">✓</span>', '<span class="ic-m" title="Possible, often costlier">!</span>', '<span class="ic-n" title="Usually difficult">✕</span>'
APPROVAL = [("Personal loan", N, M, M, Y, Y), ("Home loan", N, M, Y, Y, Y), ("Credit card", N, M, M, Y, Y), ("Lowest interest rates", N, N, N, M, Y)]
BUREAUS = [("Owner", "TransUnion", "Experian plc", "Equifax Inc.", "CRIF S.p.A."), ("Score range", "300–900", "300–900", "300–900", "300–900"),
           ("Free full report", "Once a year", "Once a year", "Once a year", "Once a year"), ("Licensed by", "RBI", "RBI", "RBI", "RBI")]
TOOLS = [("Credit health check", "Six questions, instant band, no PAN.", "/credit-score/#score-check"), ("Loans with a low score", "Secured and NBFC options explained.", "/loans/personal-loan-low-cibil-score/"),
         ("Raise a CIBIL dispute", "Step-by-step, with RBI timelines.", "/credit-score/cibil-dispute/"), ("Compare personal loans", "13 lenders' published rates.", "/loans/personal-loan/#pl-compare")]
TIPS = [("Pay every EMI and card bill on time", "Payment history carries the most weight; set auto-debit."), ("Keep card use under 30%", "Spread spends or ask for a higher limit instead."),
        ("Space out loan applications", "Each lender enquiry dents your score slightly for a while."), ("Keep old cards open", "A longer history helps; close only cards with fees you don't use."),
        ("Mix secured and unsecured credit", "A home or gold loan alongside a card shows range."), ("Check your report twice a year", "Use free reports from different bureaus a few months apart.")]


def credit_landing():
    feats = "".join(f'<article class="fx-card"><span class="fx-ic" aria-hidden="true">{i}</span><h3>{h}</h3><p>{p}</p></article>' for i, h, p in CS_FEATS)
    steps = "".join(f'<li class="st-item"><span class="st-n">{k + 1}</span><h3>{h}</h3><p>{p}</p></li>' for k, (h, p) in enumerate(CS_STEPS))
    bands = "".join(f'<div class="band" style="--c:{c}"><b>{r}</b><span>{n}</span></div>' for r, n, c in BANDS)
    appr = "".join(f"<tr><th>{r[0]}</th>" + "".join(f"<td>{x}</td>" for x in r[1:]) + "</tr>" for r in APPROVAL)
    bur = "".join(f"<tr><th>{r[0]}</th>" + "".join(f"<td>{x}</td>" for x in r[1:]) + "</tr>" for r in BUREAUS)
    tools = "".join(f'<a class="tool-card" href="{u}"><h3>{h}</h3><p>{p}</p><span>Try now →</span></a>' for h, p, u in TOOLS)
    tips = "".join(f'<li>{CHK}<div><b>{a}</b><span>{b}</span></div></li>' for a, b in TIPS)
    why = "".join(f"<li>{CHK}{t}</li>" for t in ["Before applying for any loan or card", "Every 6 months as a health check", "After closing or settling a loan", "If you get an unexpected credit alert"])
    return f'''
      <section class="section ms-sec" id="why-check">
        <div class="wrap">
          <div class="ms-head"><h2>Why check your credit score?</h2><p>Your score is the first thing a lender looks at. Knowing it puts you in control.</p></div>
          <ul class="why-list">{why}</ul>
          <div class="fx-grid">{feats}</div>
        </div>
      </section>
      <section class="section ms-sec ms-alt" id="how-it-works">
        <div class="wrap">
          <div class="ms-head"><h2>How it works</h2><p>From a quick self-check to a cleaner report in four steps.</p></div>
          <ol class="st-row">{steps}</ol>
        </div>
      </section>
      <section class="section ms-sec" id="score-range">
        <div class="wrap">
          <div class="ms-head"><h2>What your score range means</h2><p>Scores in India run from 300 to 900. Lenders set their own cut-offs; this is the usual pattern.</p></div>
          <div class="band-row">{bands}</div>
          <div class="table-wrap"><table class="mk-table ms-table"><thead><tr><th>Typical outcome</th>{"".join(f"<th>{r}</th>" for r, _, _ in BANDS)}</tr></thead><tbody>{appr}</tbody></table></div>
          <p class="small-note">✓ usually approved · ! possible, often at a higher rate or lower amount · ✕ usually difficult. Lenders also weigh income, existing EMIs and employer.</p>
        </div>
      </section>
      <section class="section ms-sec ms-alt" id="bureaus">
        <div class="wrap">
          <div class="ms-head"><h2>India's four credit bureaus compared</h2><p>Each keeps its own copy of your history, so scores can differ slightly.</p></div>
          <div class="table-wrap"><table class="mk-table ms-table"><thead><tr><th></th><th>CIBIL</th><th>Experian</th><th>Equifax</th><th>CRIF High Mark</th></tr></thead><tbody>{bur}</tbody></table></div>
          <p class="small-note">Scroll the table sideways on a phone. Guides: <a href="/credit-score/cibil-score/">CIBIL</a> · <a href="/credit-score/experian-credit-score/">Experian</a> · <a href="/credit-score/equifax-credit-score/">Equifax</a> · <a href="/credit-score/crif-high-mark-score/">CRIF</a> · <a href="/credit-score/free-credit-report/">free report</a></p>
        </div>
      </section>
      <section class="section ms-sec" id="tips">
        <div class="wrap">
          <div class="ms-head"><h2>Six habits that lift your score</h2></div>
          <ul class="tip-grid">{tips}</ul>
          <div class="ms-head" style="margin-top:3rem"><h2>Free credit tools</h2></div>
          <div class="tool-grid">{tools}</div>
        </div>
      </section>
      <div class="sticky-cta" role="complementary"><span>📈 Know where you stand, free</span><a class="btn btn-accent btn-sm" href="#score-check">Check now</a></div>'''


def enhance(rel, html):
    i = html.find('<section class="page-hero')
    if i < 0 or 'class="ph-card"' in html:
        return html
    j = html.find("</section>", i)
    w = html.rfind("</div>", i, j)
    html = html[:w] + "</div>\n          " + side_card(rel) + "\n        " + html[w:j + 10] + trust() + html[j + 10:]
    html = html.replace('<section class="page-hero', '<section class="page-hero ph-modern', 1)
    k = html.find('<div class="wrap">', html.find('ph-modern'))
    html = html[:k] + '<div class="wrap ph-grid"><div class="ph-main">' + html[k + len('<div class="wrap">'):]
    if rel == "credit-score/index.html":
        s = html.find('id="score-check"'); e = html.find("</section>", s) + 10
        html = html[:e] + credit_landing() + html[e:]
    return html
