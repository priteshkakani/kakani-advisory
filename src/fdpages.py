"""FD rate pages per issuer (Stable Money style): tenure table, maturity calculator, booking flow.
Kakani Wealth is not a deposit platform: real bookings go to an enquiry and the customer pays the bank directly.
With ?demo=1 the flow simulates PAN entry and payment entirely in the browser (nothing is sent or stored)."""
import html as H
import json

import build as B
import market as M
from data_fdbanks import ISSUERS, CHECKED

E = lambda s: H.escape(str(s), quote=True)


def best(i):
    g = max(i["rows"], key=lambda r: r[3]); s = max(i["rows"], key=lambda r: r[4])
    return g, s


def card(i):
    g, s = best(i)
    return (f'<a class="fdh-card" href="/fixed-deposits/rates/{i["slug"]}/"><div class="fdh-top"><span class="fd-logo" style="--c:{i["color"]};--a:{i["accent"]}">{E(i["short"][0])}</span>'
            f'<div><h3>{E(i["name"])}</h3><p>{E(i["kind"])} · {"DICGC insured up to ₹5 lakh" if i["dicgc"] else "Not DICGC insured"}</p></div></div>'
            f'<dl><div><dt>Highest rate</dt><dd>{g[3]:.2f}%<small> · {E(g[1])}</small></dd></div><div><dt>Senior citizen</dt><dd>{s[4]:.2f}%<small> · {E(s[1])}</small></dd></div>'
            f'<div><dt>Rates effective</dt><dd class="fdh-eff">{E(i["eff"])}</dd></div></dl><span class="fdh-go">View all rates and calculate →</span></a>')


def hub_block():
    cards = "".join(card(i) for i in sorted(ISSUERS, key=lambda i: -best(i)[0][3]))
    return f'''      <section class="section" id="fd-banks">
        <div class="wrap">
          <div class="ms-head"><h2>FD rates by bank and NBFC</h2><p>Every tenure, regular and senior citizen rates, copied from each issuer's own rate page. Pick one to calculate your maturity amount and book.</p></div>
          <div class="fdh-grid">{cards}</div>
          <p class="small-note">Rates checked {CHECKED} on the issuers' websites, for deposits below ₹3 crore. Banks change rates often; the bank's rate on the day your money reaches it applies. Small finance bank deposits are insured by DICGC up to ₹5 lakh per depositor per bank; NBFC deposits are not insured.</p>
        </div>
      </section>
'''


FLOW = '''      <div class="fd-flow" id="fd-flow" hidden role="dialog" aria-modal="true" aria-label="Book FD">
        <div class="fd-sheet">
          <div class="fd-sh-head"><button type="button" class="fd-back" aria-label="Back">‹</button><span class="fd-sh-bank"><span class="fd-logo fd-logo-sm"></span><b class="fd-sh-name"></b></span><button type="button" class="fd-x" aria-label="Close">✕</button></div>
          <p class="fd-demo-tag" hidden>🧪 Demo: nothing you enter here is sent or saved, and no money moves.</p>
          <section class="fd-step" data-step="summary"><h2>Review your FD</h2><dl class="fd-sum"></dl>
            <label class="fd-payout">Interest payout<select id="fd-payout"><option>At maturity (cumulative)</option><option>Monthly</option><option>Quarterly</option></select></label>
            <button type="button" class="btn fd-cta" data-next>Continue</button></section>
          <section class="fd-step" data-step="pan" hidden><h2>PAN details</h2><p class="fd-sub">FD will be booked against this PAN</p>
            <label class="fd-fl"><span>PAN card number</span><input id="fd-pan" maxlength="10" placeholder="ABCDE1234F" autocomplete="off" spellcheck="false"></label>
            <label class="fd-fl"><select id="fd-sal"><option value="">Select salutation</option><option>Mr</option><option>Ms</option><option>Mrs</option><option>Dr</option></select></label>
            <label class="fd-fl"><input id="fd-pname" placeholder="Name as per PAN" autocomplete="off"></label>
            <label class="fd-fl"><span>Date of birth</span><input id="fd-dob" type="date"></label>
            <label class="fd-consent"><input type="checkbox" id="fd-pc"> I give my consent to the bank to collect and verify PAN with NSDL</label>
            <p class="fd-err" id="fd-pan-err" hidden></p>
            <button type="button" class="btn fd-cta" id="fd-pan-go" disabled>Confirm PAN</button></section>
          <section class="fd-step" data-step="pay" hidden><h2>Complete payment</h2>
            <div class="bo-pamt"><span>Amount payable</span><b class="fd-pay-amt"></b></div>
            <h3 class="bo-psub">Select payment method</h3>
            <label class="bo-pm"><input type="radio" name="fd-pm" value="upi" checked> <span>Pay with UPI <em>Recommended</em></span></label>
            <div class="bo-pbox" data-fpm="upi"><p class="bo-bank">🏦 Demo Bank Ltd <span>****0000</span></p><p class="bo-plimit">✔ Payment up to ₹5,00,000 supported</p><p>Pay from your own bank account; the money goes straight to the bank issuing the FD.</p></div>
            <label class="bo-pm"><input type="radio" name="fd-pm" value="nb"> <span>Proceed with netbanking</span></label>
            <div class="bo-pbox" data-fpm="nb" hidden><p>You will be taken to your bank's netbanking page to approve the payment.</p></div>
            <button type="button" class="btn fd-cta" id="fd-pay-go">🛡 Pay securely via UPI</button>
            <div class="bo-proc" id="fd-proc" hidden><span class="bo-spin"></span><p>Waiting for approval…</p></div></section>
          <section class="fd-step" data-step="lead" hidden><h2>Book this FD with Pritesh</h2><p class="fd-sub">Share your contact details. We'll call you, help you open the FD directly with the bank in your name, and you pay the bank from your own account. We never collect PAN, Aadhaar or bank details on this website.</p>
            <div class="fd-lead">LEADFORM</div></section>
          <section class="fd-step" data-step="done" hidden><div class="bo-tick">✓</div><h2 style="text-align:center">FD booked</h2>
            <p class="fd-done-txt" style="text-align:center"></p><p class="bo-demo-note">Demo: this was a simulation. No PAN was checked, no payment was taken and no FD was opened.</p>
            <button type="button" class="btn fd-cta fd-close2">Done</button></section>
        </div>
      </div>
'''


def issuer_page(i):
    seen = set()
    rows = "".join(f'<tr data-i="{k}"><td>{E(r[0])}{" <span class=\'fd-pop\'>↗ Popular</span>" if r[1] == i["popular"] else ""}</td><td>{r[3]:.2f}%</td><td>{r[4]:.2f}%</td></tr>' for k, r in enumerate(i["rows"]) if not (r[0] in seen or seen.add(r[0])))
    data = json.dumps(dict(slug=i["slug"], name=i["name"], short=i["short"], color=i["color"], accent=i["accent"], comp=i["comp"], dicgc=i["dicgc"], popular=i["popular"],
                           rows=[dict(b=r[0], l=r[1], d=r[2], g=r[3], s=r[4]) for r in i["rows"]]), ensure_ascii=False)
    tags = " <span aria-hidden='true'>■</span> ".join(E(t) for t in i["tags"])
    g, s = best(i)
    flow = FLOW.replace("LEADFORM", M.lead_form("invest", "Fixed Deposits", "Book this FD"))
    main = f'''    <main>
      <div class="demo-banner" hidden>🧪 <b>Demo mode.</b> The booking flow is simulated: no PAN is checked or stored and no money moves. <a href="?demo=0">Exit demo</a></div>
      <div class="wrap fd-grid" id="fd-page">
        <article class="fd-main">
          <div class="fd-banner" style="--c:{i["color"]};--a:{i["accent"]}"><span class="fd-bname">{E(i["name"])}</span><span class="fd-logo fd-logo-lg" style="--c:{i["color"]};--a:{i["accent"]}">{E(i["short"][0])}</span></div>
          <div class="fd-head"><p class="crumbs"><a href="/">Home</a> / <a href="/fixed-deposits/">Fixed deposits</a> / <a href="/fixed-deposits/rates/">FD rates</a> / {E(i["short"])}</p>
            <h1>{E(i["short"])} FD rates</h1><p class="fd-tags">{tags}</p></div>
          <div class="fd-tbl"><table><thead><tr><th>Tenure</th><th>Regular</th><th>Sr. Citizen</th></tr></thead><tbody>{rows}</tbody></table></div>
          <dl class="fd-facts"><div><dt>Highest rate</dt><dd>{g[3]:.2f}% ({E(g[1])})</dd></div><div><dt>Senior citizen up to</dt><dd>{s[4]:.2f}%</dd></div><div><dt>Minimum deposit</dt><dd>{E(i["min"])}</dd></div>
            <div><dt>Interest compounding</dt><dd>{E(i["comp"])}</dd></div><div><dt>Deposit insurance</dt><dd>{"DICGC, up to ₹5 lakh per depositor per bank" if i["dicgc"] else "Not covered by DICGC (NBFC deposit)"}</dd></div><div><dt>Rates effective</dt><dd>{E(i["eff"])}</dd></div></dl>
          <p class="small-note">Rates for resident individuals on deposits below ₹3 crore{", ₹15,000 minimum" if i["slug"] == "bajaj-finance" else ""}, as published on <a href="{E(i["url"])}" target="_blank" rel="noopener nofollow">{E(i["name"])}'s website</a> (checked {CHECKED}). Senior citizen = 60 years or older. Interest is taxable; TDS applies above the yearly threshold. Premature withdrawal is usually allowed with a penalty; check the issuer's terms. The rate on the day the bank receives your money applies.</p>
        </article>
        <aside class="fd-calc" aria-label="FD calculator">
          <div class="fd-in2"><label class="fd-fl"><span>Amount</span><input id="fd-amt" type="text" inputmode="numeric" value="₹1,00,000"></label>
            <label class="fd-fl"><span>Sr. Citizen</span><select id="fd-sr"><option value="0">No</option><option value="1">Yes</option></select></label></div>
          <label class="fd-fl"><span>Interest rate and tenure</span><select id="fd-ten"></select></label>
          <dl class="fd-lines"><div><dt>Investment amount</dt><dd id="fd-o-amt"></dd></div><div><dt>Compounding</dt><dd>{E(i["comp"].split(" ")[0])}</dd></div><div><dt>FD rate applicable</dt><dd id="fd-o-rate"></dd></div>
            <div><dt>FD tenure</dt><dd id="fd-o-ten"></dd></div><div><dt>Maturity amount</dt><dd id="fd-o-mat"></dd></div><div><dt>Interest earned</dt><dd id="fd-o-int" class="fd-green"></dd></div></dl>
          <button type="button" class="btn fd-cta" id="fd-book">Invest in this FD</button>
          <p class="small-note">Estimate before tax. Kakani Wealth is not a bank or deposit platform; you book and pay the bank directly.</p>
        </aside>
      </div>
{{FLOW_PLACE}}
      <script type="application/json" id="fdx-data">{data}</script>
{B.disclaimer()}
    </main>'''.replace("{FLOW_PLACE}", flow)
    html = B.page(f"{i['short']} FD Rates {CHECKED[:4]}: Up to {g[3]:.2f}%, Senior {s[4]:.2f}% | Kakani Wealth",
                  f"{i['name']} fixed deposit rates for every tenure, regular and senior citizen, with a maturity calculator. Highest {g[3]:.2f}% ({g[1]}); senior citizens up to {s[4]:.2f}%.", main)
    html = html.replace("</head>", f'    <script src="/assets/fd.js?v={B._v("assets/fd.js")}" defer></script>\n  </head>', 1)
    B.write(f"fixed-deposits/rates/{i['slug']}/index.html", html)


def build_all():
    for i in ISSUERS:
        issuer_page(i)
    main = f'''    <main>
{M.hero("Fixed deposits", "FD rates by bank and NBFC", "Tenure-wise FD rates for regular and senior citizens from each issuer's own website, with a maturity calculator and help to book.", [("Fixed deposits", "/fixed-deposits/"), ("FD rates", None)], "#fd-banks", "See all rates")}
{hub_block()}
{B.disclaimer()}
    </main>'''
    B.write("fixed-deposits/rates/index.html", B.page(f"FD Rates by Bank {CHECKED[:4]}: Small Finance Banks and NBFCs Compared | Kakani Wealth",
            "Compare FD rates for every tenure at Ujjivan, Jana, Unity, AU Small Finance Bank, Bajaj Finance and Shriram Finance, with regular and senior citizen rates and a calculator.", main))


def enhance(rel, html):
    if rel != "fixed-deposits/index.html" or 'id="fd-banks"' in html:
        return html
    i = html.find("<main"); j = html.find("</section>", i) + len("</section>")
    return html[:j] + "\n" + hub_block() + html[j:]
