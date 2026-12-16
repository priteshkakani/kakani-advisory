"""Step-by-step loan eligibility check (Paisabazaar pre-quotes style). Estimates only, from income, EMIs, age and
assumed rates; lists lenders' published rate ranges from the comparators. Ends in an enquiry; no PAN, no credit pull."""
import json

import build as B
import market as M
import data_compare as D

TYPES = {  # key: (label, product name in lead form, assumed rate %, max tenure yrs, secured, headline)
    "personal": ("Personal loan", "Personal loan", 12.0, 5, False),
    "home": ("Home loan", "Home loan", 8.5, 30, True),
    "business": ("Business loan", "Business loan", 15.0, 5, False),
    "lap": ("Loan against property", "Loan against property", 10.0, 15, True),
    "car": ("Car loan", "Car loan", 9.5, 7, True),
    "education": ("Education loan", "Education loan", 10.5, 10, False),
    "gold": ("Gold loan", "Gold loan", 10.0, 3, True),
}


def lenders():
    pl = [dict(n=n, t=t, lo=lo, hi=hi, src=s[0], url=s[1]) for n, t, lo, hi, fee, f5, amt, ten, s, _ in D.PERSONAL_LOANS]
    hl = [dict(n=n, t=t, lo=lo, hi=hi, src=s[0], url=s[1]) for n, t, lo, hi, fee, ten, s in D.HOME_LOANS]
    bl = [dict(n=n, t=t, lo=lo, hi=hi, src=s[0], url=s[1]) for n, t, lo, hi, amt, s in D.BIZ_LOANS]
    return {"personal": pl, "home": hl, "business": bl}


def build_all():
    lo = {k: min(x["lo"] for x in v) for k, v in lenders().items()}
    data = json.dumps(dict(types={k: dict(label=v[0], product=v[1], rate=v[2], maxT=v[3], secured=v[4]) for k, v in TYPES.items()}, lenders=lenders(), lowest=lo), ensure_ascii=False)
    chips = "".join(f'<button type="button" class="el-opt" data-type="{k}">{v[0]}</button>' for k, v in TYPES.items())
    main = f'''    <main class="el-main">
      <section class="el-wrap">
        <div class="el-card" id="el">
          <div class="el-prog" aria-hidden="true"><span id="el-bar"></span></div>
          <div class="el-nav"><button type="button" class="el-back" id="el-back" aria-label="Back" hidden>‹ Back</button><span class="el-step-n" id="el-stepn"></span></div>

          <div class="el-step" data-s="start">
            <h1 class="el-h1">Up to <b id="el-upto">₹50 lakh</b> <span id="el-tlabel">personal loan</span><span id="el-from"></span></h1>
            <div class="el-badges"><span>🏦 Compare published rates from banks and NBFCs</span><span>🛡 No impact on your credit score</span></div>
            <label class="el-in"><input id="el-name" autocomplete="name" placeholder="Enter your name (as per PAN card)"></label>
            <label class="el-in el-ph"><span>+91</span><input id="el-phone" type="tel" inputmode="numeric" maxlength="10" placeholder="Enter mobile number" autocomplete="tel-national"></label>
            <p class="el-err" id="el-e0" hidden></p>
            <button type="button" class="btn el-go" data-go="type">Proceed</button>
            <p class="small-note">We only ask what lenders use to judge eligibility: no PAN, Aadhaar, OTP or bank details. Kakani Wealth is not a lender or loan agent; this is an estimate, not an approval.</p>
          </div>

          <div class="el-step" data-s="type" hidden><h2>Which loan do you need?</h2><div class="el-opts">{chips}</div></div>
          <div class="el-step" data-s="emp" hidden><h2>What is your employment type?</h2>
            <div class="el-opts el-col"><button type="button" class="el-opt" data-emp="Salaried">💼 Salaried</button><button type="button" class="el-opt" data-emp="Self-employed business">🏪 Self-employed business</button><button type="button" class="el-opt" data-emp="Self-employed professional">🩺 Self-employed professional<small>Doctor, CA, architect, lawyer</small></button></div></div>
          <div class="el-step" data-s="income" hidden><h2 id="el-inc-h">Your monthly in-hand income</h2>
            <label class="el-in el-rs"><span>₹</span><input id="el-inc" type="text" inputmode="numeric" placeholder="e.g. 60,000"></label>
            <div class="el-chips"><button type="button" data-v="30000">₹30k</button><button type="button" data-v="50000">₹50k</button><button type="button" data-v="75000">₹75k</button><button type="button" data-v="100000">₹1 lakh</button><button type="button" data-v="200000">₹2 lakh</button></div>
            <p class="el-err" id="el-e1" hidden></p><button type="button" class="btn el-go" data-go="emi">Continue</button></div>
          <div class="el-step" data-s="emi" hidden><h2>Total EMIs you pay every month</h2><p class="el-sub">Include all loans and card EMIs. Enter 0 if none.</p>
            <label class="el-in el-rs"><span>₹</span><input id="el-emi" type="text" inputmode="numeric" placeholder="0"></label>
            <div class="el-chips"><button type="button" data-v="0">None</button><button type="button" data-v="5000">₹5k</button><button type="button" data-v="15000">₹15k</button><button type="button" data-v="30000">₹30k</button></div>
            <button type="button" class="btn el-go" data-go="amount">Continue</button></div>
          <div class="el-step" data-s="amount" hidden><h2 id="el-amt-h">How much do you need?</h2>
            <label class="el-in el-rs"><span>₹</span><input id="el-amt" type="text" inputmode="numeric" placeholder="e.g. 5,00,000"></label>
            <label class="el-in el-sel" id="el-ten-l"><span>Repay over</span><select id="el-ten"></select></label>
            <p class="el-err" id="el-e2" hidden></p><button type="button" class="btn el-go" data-go="about">Continue</button></div>
          <div class="el-step" data-s="about" hidden><h2>A little about you</h2>
            <label class="el-in el-lab"><span>Date of birth</span><input id="el-dob" type="date"></label>
            <label class="el-in el-lab"><span>City you live in</span><input id="el-city" autocomplete="address-level2" placeholder="e.g. Pune"></label>
            <p class="el-err" id="el-e3" hidden></p><button type="button" class="btn el-go" data-go="score">Continue</button></div>
          <div class="el-step" data-s="score" hidden><h2>Your credit score, roughly</h2><p class="el-sub">Your best guess is fine. <a href="/credit-score/#score-check" target="_blank">Not sure? Quick self-check</a></p>
            <div class="el-opts el-col"><button type="button" class="el-opt" data-sc="750">750 or more</button><button type="button" class="el-opt" data-sc="700">700 – 749</button><button type="button" class="el-opt" data-sc="650">650 – 699</button><button type="button" class="el-opt" data-sc="600">Below 650</button><button type="button" class="el-opt" data-sc="0">I don't know / new to credit</button></div></div>

          <div class="el-step" data-s="result" hidden>
            <p class="el-hi">Hi <b id="el-r-name"></b>, here's your estimate</p>
            <div class="el-res"><span>You may be eligible for up to</span><b id="el-r-max"></b><small id="el-r-basis"></small></div>
            <dl class="el-kv" id="el-r-kv"></dl>
            <div class="el-flags" id="el-r-flags"></div>
            <h3 class="el-lh" id="el-l-h">Lenders to compare</h3><div class="el-lenders" id="el-r-lenders"></div>
            <h3 class="el-lh">Get help applying</h3>
            <div class="el-lead">{M.lead_form("loan", "Personal loan", "Get a call from a loan expert")}</div>
            <button type="button" class="link-btn" id="el-restart">↺ Start again</button>
          </div>
        </div>
        <aside class="el-side">
          <h3>How this works</h3>
          <ol><li>Answer a few quick questions (about 1 minute).</li><li>See an estimate of the loan you may get, worked out the way lenders do: from your income, existing EMIs and age.</li><li>Compare lenders' published rate ranges, then ask us to help you apply directly with the lender.</li></ol>
          <p class="small-note">Estimates assume a typical rate for each loan type and that lenders allow EMIs up to about half your income. Your actual offer depends on your credit report, employer or business, documents and the lender's policy.</p>
        </aside>
      </section>
      <script type="application/json" id="el-data">{data}</script>
    </main>'''
    html = B.page("Check Loan Eligibility in 1 Minute: Personal, Home, Business Loan | Kakani Wealth",
                  "Check how much personal, home, business, car, gold or education loan you may be eligible for, based on income, EMIs and age. Compare lenders' published rates. No PAN, no credit score impact.", main)
    html = html.replace("</head>", f'    <script src="/assets/elig.js?v={B._v("assets/elig.js")}" defer></script>\n  </head>', 1)
    B.write("loans/check-eligibility/index.html", html)


def enhance(rel, html):
    loanish = rel.startswith("loans/") or rel.startswith("calculators/loan-eligibility") or rel.startswith("calculators/emi") or rel.startswith("credit-score/")
    if not loanish or rel.startswith("loans/check-eligibility") or 'class="el-sticky"' in html:
        return html
    p = "/" + rel.replace("index.html", "")
    typ = ("business" if any(w in p for w in ("business", "msme", "mudra", "pmegp", "cgtmse", "working-capital", "startup", "machinery", "commercial-vehicle", "term-loan", "professional", "loan-for-ca"))
           else "home" if any(w in p for w in ("home", "plot", "construction", "renovation")) else "gold" if "gold" in p else "car" if "car-loan" in p or "two-wheeler" in p
           else "education" if "education" in p else "lap" if "against-property" in p else "personal")
    bar = (f'<div class="el-sticky" role="complementary"><span>⚡ Check your {TYPES[typ][0].lower()} eligibility in 1 minute · no credit score impact</span>'
           f'<a class="btn btn-accent btn-sm" href="/loans/check-eligibility/?type={typ}">Check eligibility</a></div>')
    if rel.startswith("calculators/loan-eligibility"):
        bar += ('<div class="wrap"><div class="el-promo"><b>Want a quick answer?</b> Answer 7 questions and see how much you may get, with lenders to compare. '
                '<a class="btn btn-accent btn-sm" href="/loans/check-eligibility/">Start the 1-minute check</a></div></div>')
    return html.replace("    </main>", "      " + bar + "\n    </main>", 1)
