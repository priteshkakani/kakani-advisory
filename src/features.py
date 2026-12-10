"""Turtlemint-inspired features: product-first quote box, how-it-works, expert call booking,
service requests & claims help, learn hub, partner programme, term cover calculator support."""
import products as _P
import html
import build as B
import market as M

E = html.escape
INS_TAB_NOTE = "Insurance: information and interest registration only. We are not yet an IRDAI-registered intermediary."

# ---------------------------------------------------------------- quote box (home hero)
def _sel(name, label, opts, req=False):
    return f'<label>{label}<select name="{name}"{" required" if req else ""}>' + "".join(f"<option>{E(o)}</option>" for o in opts) + "</select></label>"


def _inp(name, label, typ="text", extra=""):
    return f'<label>{label}<input name="{name}" type="{typ}" {extra} /></label>'


AMT = ["Under ₹1 lakh", "₹1 – 10 lakh", "₹10 – 50 lakh", "Above ₹50 lakh"]
TABS = [
    ("sip", "Mutual Funds", "invest", "/mutual-funds/", '<input type="hidden" name="product" value="Mutual funds / SIP" />' +
     _sel("amount", "I want to invest", ["₹1,000 – 5,000 a month", "₹5,000 – 25,000 a month", "₹25,000+ a month", "A lump sum"])),
    ("fd", "Fixed Deposits", "invest", "/fixed-deposits/", '<input type="hidden" name="product" value="Corporate fixed deposits" />' + _sel("amount", "Amount", AMT)),
    ("bonds", "Bonds", "invest", "/bonds/", '<input type="hidden" name="product" value="Bonds" />' + _sel("amount", "Amount", AMT)),
    ("hni", "PMS · AIF · SIF", "invest", "/investments/", _sel("product", "Product", ["Specialised Investment Funds (SIF)", "Portfolio Management Services (PMS)", "Alternative Investment Funds (AIF)", "Not sure yet"]) +
     _sel("amount", "Amount", ["₹10 – 50 lakh", "₹50 lakh – ₹1 crore", "Above ₹1 crore"])),
    ("loan", "Loans", "loan", "/loans/", _sel("product", "Loan type", [p["name"] for p in M.LOANS]) + _inp("loan_amount", "Loan amount (₹)", "number", 'min="10000" step="10000"')),
    ("health", "Health", "insurance", "/insurance/health-insurance/", '<input type="hidden" name="product" value="Health insurance" />' +
     _sel("members", "Cover for", ["Myself", "Me + spouse", "Family with children", "Parents"]) + _inp("age", "Eldest member's age", "number", 'min="0" max="99"')),
    ("term", "Term Life", "insurance", "/insurance/term-insurance/", '<input type="hidden" name="product" value="Term insurance" />' +
     _inp("age", "Your age", "number", 'min="18" max="65"') + _sel("cover", "Cover", ["₹50 lakh", "₹1 crore", "₹2 crore", "₹5 crore", "Help me decide"])),
    ("car", "Car", "insurance", "/insurance/car-insurance/", '<input type="hidden" name="product" value="Car insurance" />' +
     _inp("reg_no", "Car registration number", "text", 'placeholder="e.g. MH16 AB 1234" maxlength="13" style="text-transform:uppercase"')),
    ("bike", "Bike", "insurance", "/insurance/two-wheeler-insurance/", '<input type="hidden" name="product" value="Two-wheeler insurance" />' +
     _inp("reg_no", "Bike registration number", "text", 'placeholder="e.g. MH16 XY 5678" maxlength="13" style="text-transform:uppercase"')),
]
ICON = {"sip": "M4 26 L12 16 L18 21 L30 8", "fd": "M19 6 A13 13 0 1 1 18.9 6 M19 11 V19 L25 23", "bonds": "M6 10 H32 V28 H6 Z M6 16 H32",
        "hni": "M6 30 H32 M10 26 V16 H16 V26 M20 26 V10 H26 V26", "loan": "M6 14 L19 6 L32 14 M9 14 V28 M16 14 V28 M22 14 V28 M29 14 V28 M6 30 H32",
        "health": "M19 32 C8 24 4 18 4 13 A7 7 0 0 1 19 9 A7 7 0 0 1 34 13 C34 18 30 24 19 32 Z M14 18 H24 M19 13 V23",
        "term": "M19 5 L31 10 V18 C31 25 25 30 19 32 C13 30 7 25 7 18 V10 Z", "car": "M6 24 V18 L10 11 H28 L32 18 V24 Z M11 28 A2 2 0 1 0 11.1 28 M27 28 A2 2 0 1 0 27.1 28 M6 18 H32",
        "bike": "M10 26 A5 5 0 1 0 10.1 26 M28 26 A5 5 0 1 0 28.1 26 M10 26 L17 15 H24 L28 26 M15 12 H20"}


def quote_box():
    tabs = "".join(f'<button type="button" role="tab" class="qtab{" is-on" if i == 0 else ""}" data-tab="{k}" aria-selected="{"true" if i == 0 else "false"}">'
                   f'<svg viewBox="0 0 38 38" aria-hidden="true"><path d="{ICON[k]}" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>{E(n)}</button>'
                   for i, (k, n, *_r) in enumerate(TABS))
    panels = ""
    for i, (k, n, kind, link, spec) in enumerate(TABS):
        note = f'<p class="q-note">{INS_TAB_NOTE}</p>' if kind == "insurance" else ""
        panels += f'''<form class="lead-form quote-form" data-kind="{kind}" data-panel="{k}"{" hidden" if i else ""}>
            <div class="q-fields"><label>Full name<input name="name" required autocomplete="name" /></label>
            <label>Mobile<input name="phone" type="tel" required inputmode="numeric" pattern="[+0-9 ]{{10,}}" autocomplete="tel" /></label>
            {spec}</div>
            {_P.HONEYPOT}{_P.CONSENT_HTML}
            <div class="q-actions"><button class="btn btn-accent" type="submit">Send enquiry</button><a class="text-link" href="{link}">Compare {E(n)} →</a></div>
            {note}
          </form>'''
    return f'''<div class="quote-box">
          <p class="q-title">Enquire or compare</p>
          <div class="qtabs" role="tablist" aria-label="Products">{tabs}</div>
          {panels}
        </div>'''


# ---------------------------------------------------------------- home sections
def how_it_works():
    steps = [("Compare", "Explore 100+ guides, compare products side by side and use free calculators, with no sign-up needed.", "/learn/", "Start learning"),
             ("Invest with personal assistance", "Talk to Pritesh. Get product information, costs and risks explained, and complete paperless KYC on your instruction.", "/expert-call/", "Talk to Pritesh"),
             ("Get servicing", "Raise service requests anytime: statements, nominations, bank or address changes, SIP changes and redemptions.", "/service-requests/", "Raise a request")]
    cards = "".join(f'<li class="hiw-step"><span class="hiw-no">{i+1}</span><h3>{t}</h3><p>{d}</p><a class="text-link" href="{u}">{c} →</a></li>' for i, (t, d, u, c) in enumerate(steps))
    return f'''      <section class="section hiw">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">How It Works</p><h2>Three simple steps</h2></div>
          <ol class="hiw-grid">{cards}</ol>
        </div>
      </section>
'''


TRUST = '''      <section class="trust-strip">
        <div class="wrap trust-grid">
          <div><b>ARN-373766</b><span>AMFI-registered MFD</span></div>
          <div><b>APRN10835</b><span>APMI-registered PMS distributor</span></div>
          <div><b>40+</b><span>Mutual fund houses available</span></div>
          <div><b>100+</b><span>Free guides &amp; calculators</span></div>
          <div><b>IIT KGP</b><span>B.Tech + M.Tech, 9+ yrs in markets</span></div>
        </div>
      </section>
'''


def explore_section():
    tiles = "".join(f'<a href="{u}"><svg viewBox="0 0 38 38" aria-hidden="true"><path d="{d}" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg><b>{n}</b><span>{t}</span></a>' for n, u, t, d in B.TILES)
    return f'''      <section class="section explore">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Explore</p><h2>Everything in one marketplace</h2></div>
          <div class="tiles tiles-light">{tiles}</div>
        </div>
      </section>
'''


def guide_cards(items):
    return "".join(f'<a class="mini-card link-card learn-card" href="{u}" data-cat="{E(c)}"><span class="pill pill-cat">{E(c)}</span><h3>{E(n)}</h3><p>{E(l[:140])}{"…" if len(l) > 140 else ""}</p><span class="text-link">Read guide →</span></a>' for u, n, l, c in items)


def learn_items():
    cat = {"mutual-funds": "Mutual Funds", "fixed-deposits": "Fixed Deposits", "bonds": "Bonds", "loans": "Loans", "credit-cards": "Credit Cards", "insurance": "Insurance", "credit-score": "Credit Score"}
    items = [(M.URL[g["slug"]], g["name"], g["lede"], cat[g["folder"]]) for g in M.GUIDES]
    for sec, label in (("loans", "Loans"), ("credit-cards", "Credit Cards"), ("insurance", "Insurance")):
        items += [(M.URL[p["slug"]], p["name"], p["lede"], label) for p in M.SECTIONS[sec]["items"]]
    items += [(M.URL[s], M.BY[s]["name"], M.BY[s]["lede"], "Mutual Funds") for s in ("sip-investment", "elss-tax-saving")]
    items += [("/fixed-deposits/corporate-fd/", "Corporate fixed deposits", M.BY["corporate-fd"]["lede"], "Fixed Deposits"),
              ("/bonds/bonds-in-india/", "Bonds in India", M.BY["bonds"]["lede"], "Bonds"), ("/credit-score/", "Credit score", M.SCORE["lede"], "Credit Score")]
    for s, n in (("mutual-funds", "Mutual Funds"), ("sif", "SIF"), ("pms", "PMS"), ("aif", "AIF")):
        items.append((f"/services/{s}/", B.SVC[s]["title"], B.SVC[s]["lede"], "Wealth & HNI" if s != "mutual-funds" else "Mutual Funds"))
    return items


def home_extras():
    pick = ["how-to-choose-sip-funds", "fd-interest-rates", "sovereign-gold-bonds", "family-floater-health-insurance", "improve-credit-score", "loan-balance-transfer"]
    items = [i for i in learn_items() if any(i[0].endswith(f"/{p}/") for p in pick)]
    return promises_block() + f'''      <section class="section alt">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Learn</p><h2>Popular guides</h2><p class="lede">Plain-language guides to help you choose with confidence.</p></div>
          <div class="mini-grid card-grid">{guide_cards(items)}</div>
          <p style="text-align:center;margin-top:2rem"><a class="btn btn-primary" href="/learn/">See All Guides</a></p>
        </div>
      </section>
      <section class="section expert-band">
        <div class="wrap expert-inner">
          <div><p class="eyebrow eyebrow-light">Free · No Obligation</p><h2>Talk to an expert before you decide</h2>
            <p class="lede">Book a 20-minute call in English, Hindi or Marathi. Pick a time that suits you.</p></div>
          <div class="expert-actions"><a class="btn btn-accent" href="/expert-call/">Talk to Pritesh</a><a class="btn btn-ghost" href="/service-requests/">Service &amp; Claims Help</a></div>
        </div>
      </section>
      <section class="section partner-band">
        <div class="wrap expert-inner">
          <div><p class="eyebrow">Partner Programme</p><h2>CA, tax professional or distributor? Become a Kakani Wealth distribution partner.</h2>
            <p class="lede">Offer your clients mutual funds, PMS, AIF, SIF, bonds and FDs with our research and back-office support.</p></div>
          <div class="expert-actions"><a class="btn btn-primary" href="/partner/">Become A Partner</a></div>
        </div>
      </section>
'''


# ---------------------------------------------------------------- pages
def _form(kind, title, fields, button="Send enquiry"):
    return f'''<form class="contact-form lead-form" data-kind="{kind}">
            <h3>{title}</h3>
            <label>Full name<input name="name" required autocomplete="name" /></label>
            <div class="form-row"><label>Mobile<input name="phone" type="tel" required inputmode="numeric" pattern="[+0-9 ]{{10,}}" autocomplete="tel" /></label>
            <label><span>Email <span class="opt">(optional)</span></span><input name="email" type="email" autocomplete="email" /></label></div>
            {fields}
            {_P.HONEYPOT}{_P.CONSENT_HTML}
            <button class="btn btn-accent" type="submit">{button}</button>
            {_P.FORM_NOTE}
          </form>'''


def expert_call_page():
    slots = ["10 AM – 12 PM", "12 – 2 PM", "2 – 4 PM", "4 – 6 PM", "6 – 8 PM"]
    fields = (_sel("topic", "Topic", ["Start a SIP / mutual funds", "Review my mutual fund holdings", "Investing for retirement", "Investing for children's education", "PMS (₹50 lakh+)", "Bonds / corporate FDs", "SIF / AIF (register interest)",
                                      "NRI investing", "Tax saving", "Loans", "Insurance (information)", "Other"], True) +
              '<div class="form-row"><label>Preferred date<input name="date" type="date" required class="date-min-today" /></label>' + _sel("slot", "Time slot", slots, True) + "</div>" +
              '<div class="form-row">' + _sel("language", "Language", ["English", "Hindi", "Marathi"]) + _sel("mode", "Call type", ["Phone call", "WhatsApp video", "Google Meet", "In person (by appointment)"]) + "</div>" +
              '<label><span>What would you like to discuss? <span class="opt">(optional)</span></span><textarea name="note" rows="3" maxlength="500"></textarea></label>')
    expect = [("Understand you", "Your goals, timelines, existing investments and comfort with risk."), ("Clear information", "Product categories with costs, lock-ins, taxation and risks explained, plus the commission we receive."),
              ("Your requirements first", "If a product doesn't match what you've told us, we'll say so."), ("Written summary", "A short WhatsApp summary of what we discussed and next steps.")]
    cards = "".join(f'<article class="mini-card"><h3>{t}</h3><p>{d}</p></article>' for t, d in expect)
    main = f'''    <main>
{M.hero("Talk to Pritesh", "Book a free call with Pritesh Kakani", "A 30-minute, no-obligation conversation about mutual funds, PMS, bonds or corporate FDs, at a time that suits you. Loans and insurance questions are welcome for general information.", [("Talk to Pritesh", None)], "#book", "Choose A Slot")}
      <section class="section">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">What To Expect</p><h2>A useful conversation, not a sales pitch</h2></div>
          <div class="mini-grid">{cards}</div>
        </div>
      </section>
      <section class="section booking-sec" id="book" hidden>
        <div class="wrap">
          <div id="booking-embed" class="booking-embed" hidden>
            <div class="section-head center"><p class="eyebrow">Pick A Time</p><h2>Book a slot in Pritesh's calendar</h2><p class="lede">You'll get a calendar invite and reminder by email.</p></div>
            <iframe title="Book a call with Pritesh Kakani" loading="lazy" style="border:0;width:100%;height:640px;border-radius:16px;background:#fff"></iframe>
          </div>
        </div>
      </section>
      <section class="section process" id="apply">
        <div class="wrap split split-top" id="booking-alt">
          <div><p class="eyebrow eyebrow-light">Prefer WhatsApp?</p><h2>Request your call</h2>
            <p class="lede" style="color:#cfdbe6">We'll confirm the slot on WhatsApp within one working day. Calls are with Pritesh Kakani, AMFI-registered MFD (ARN-373766).</p>
            <ul class="hero-badges"><li><b>✓</b> Free</li><li><b>✓</b> 30 minutes</li><li><b>✓</b> English · Hindi · Marathi</li></ul></div>
          {_form("expert", "Book a call", fields, "Request Call")}
        </div>
      </section>
{B.disclaimer()}
    </main>'''
    B.write("expert-call/index.html", B.page(f"Talk to Pritesh: Book A Free Call | {B.SITE}", "Book a free, no-obligation call with Pritesh Kakani, AMFI-Registered Mutual Fund Distributor, about mutual funds, PMS, bonds and corporate FDs.", main))


def service_page():
    reqs = [("Change bank / SIP mandate", "Update the bank account for SIP debits and redemptions."), ("Update nominee", "Add or change nominees across your folios."),
            ("Redeem / withdraw", "Full or partial redemption, with tax and exit-load impact explained."), ("Stop, pause or change a SIP", "Pause, step up, reduce or cancel SIPs."),
            ("Switch between funds", "Move money between schemes of the same fund house."), ("Update contact details", "Change mobile, email or address linked to KYC."),
            ("Account statement (CAS)", "Get your consolidated statement across all fund houses."), ("Consolidate folios", "Merge multiple folios of the same fund house."),
            ("Transmission after a death", "Transfer units to a nominee or legal heir."), ("NRI status change", "Update residency status and bank details."),
            ("Insurance claim guidance", "Understand the insurer's claim process and escalation routes."), ("Other request", "Anything else about your investments.")]
    cards = "".join(f'<button type="button" class="mini-card req-card" data-req="{E(t)}"><h3>{E(t)}</h3><p>{E(d)}</p><span class="text-link">Select →</span></button>' for t, d in reqs)
    fields = (_sel("request", "Request type", [t for t, _ in reqs], True) +
              _inp("folio", '<span>Folio number or PAN (last 4 characters only) <span class="opt">(optional)</span></span>', "text", 'maxlength="20"') +
              '<label><span>Details <span class="opt">(optional)</span></span><textarea name="note" rows="3" maxlength="500"></textarea></label>')
    trans = ["Death certificate (copy attested or notarised)", "Transmission request form signed by the nominee or claimant", "KYC of the claimant (PAN, Aadhaar)", "Cancelled cheque or bank statement of the claimant",
             "If there is no nominee: legal heir certificate, succession certificate or probated will, depending on the amount", "Indemnity bond and NOCs from other legal heirs, where applicable"]
    main = f'''    <main>
{M.hero("Service &amp; Claims", "Service requests and claims help", "Changes to SIPs, bank details, nominees, redemptions, statements and transmission, handled with you step by step. Plus guidance on insurance claims.", [("Service Requests", None)], "#apply", "Raise A Request")}
      <section class="section">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Investor Services</p><h2>What do you need help with?</h2><p class="lede">Choose a request type and we'll take it from there.</p></div>
          <div class="mini-grid req-grid">{cards}</div>
        </div>
      </section>
      <section class="section process" id="apply">
        <div class="wrap split split-top">
          <div><p class="eyebrow eyebrow-light">Raise A Request</p><h2>Tell us what you need</h2>
            <p class="lede" style="color:#cfdbe6">Most mutual fund service requests are completed within 3–7 working days once documents are submitted. We'll keep you updated on WhatsApp.</p></div>
          {_form("service", "Service request", fields, "Send Request")}
        </div>
      </section>
      <section class="section alt">
        <div class="wrap split split-top">
          <div>
            <p class="eyebrow">Mutual Fund Claims</p><h2>Transmission: claiming investments after a death</h2>
            <p class="lede">When an investor passes away, units are transferred ("transmitted") to the nominee, joint holder or legal heirs. A registered nominee makes this far simpler. We help families with the paperwork across fund houses at no cost.</p>
            <ul class="check-list">{"".join(f"<li>{E(x)}</li>" for x in trans)}</ul>
          </div>
          <div class="risk-card">
            <h3>Insurance claims: where to go</h3>
            <ul>
              <li>Inform the insurer immediately using the claim number or app on your policy document.</li>
              <li>For cashless hospital treatment, ask the hospital's insurance (TPA) desk to send pre-authorisation.</li>
              <li>Keep all bills, reports, discharge summary and FIR (for accidents or theft).</li>
              <li>If unhappy with the outcome, write to the insurer's grievance officer first.</li>
              <li>Still unresolved after 30 days: IRDAI's <a href="https://bimabharosa.irdai.gov.in" target="_blank" rel="noopener">Bima Bharosa</a> portal or the <a href="https://www.cioins.co.in" target="_blank" rel="noopener">Insurance Ombudsman</a>.</li>
            </ul>
            <p class="small-note">We are not an insurance intermediary; this is general guidance.</p>
          </div>
        </div>
      </section>
{M.faq_block([("Is there a charge for service requests?", "No. Servicing is part of our role as your mutual fund distributor."), ("Can you help with folios not bought through you?", "Yes. We can explain the process for any folio; changing the distributor on a folio is your choice."), ("How do I check if my folios have nominees?", "Your CAS statement shows nomination status. Request a CAS above and we'll review it with you.")])}
{B.disclaimer()}
    </main>'''
    B.write("service-requests/index.html", B.page(f"Service Requests &amp; Claims Help | {B.SITE}", "SIP changes, nominee and bank updates, redemptions, statements, transmission and insurance claim guidance.", main))


def learn_page():
    items = learn_items()
    cats = ["All"] + sorted({c for *_x, c in items}, key=lambda c: ["Mutual Funds", "Fixed Deposits", "Bonds", "Wealth & HNI", "Loans", "Credit Cards", "Insurance", "Credit Score"].index(c))
    chips = "".join(f'<button type="button" class="chip{" is-on" if c == "All" else ""}" data-cat="{E(c)}">{E(c)}</button>' for c in cats)
    main = f'''    <main>
      <section class="page-hero page-hero-sm">
        <div class="wrap"><p class="crumbs"><a href="/">Home</a> / Learn</p><h1>Learn: guides to every financial product</h1>
          <p class="hero-lede">{len(items)} plain-language guides on mutual funds, deposits, bonds, loans, credit cards, insurance and credit scores.</p></div>
      </section>
      <section class="section">
        <div class="wrap">
          <div class="learn-bar"><input type="search" id="learn-q" placeholder="Search guides, e.g. SIP, gold, term insurance…" aria-label="Search guides" /><div class="chips">{chips}</div></div>
          <p class="small-note" id="learn-count" aria-live="polite"></p>
          <div class="mini-grid card-grid" id="learn-grid">{guide_cards(items)}</div>
        </div>
      </section>
{B.cta_band("Prefer to talk it through?")}
    </main>'''
    B.write("learn/index.html", B.page(f"Learn: Financial Guides | {B.SITE}", "Guides to mutual funds, FDs, bonds, loans, credit cards, insurance and credit scores.", main))


def partner_page():
    who = [("Chartered accountants & tax consultants", "Offer clients investment options alongside tax planning, with our research and execution support."),
           ("Mutual fund distributors (ARN holders)", "Access PMS, AIF, SIF and bond offerings and back-office help for your clients."),
           ("Insurance agents & bank professionals", "Expand into investments. We help you get NISM-certified and registered."),
           ("HR teams & associations", "Financial wellness sessions and investing workshops for members and employees.")]
    cards = "".join(f'<article class="mini-card"><h3>{t}</h3><p>{d}</p></article>' for t, d in who)
    perks = ["Product information and comparison support for your clients", "Paperless onboarding and KYC support", "Holding statements and servicing support", "Training for NISM certification and ARN registration", "Co-branded investor-awareness sessions"]
    fields = ('<div class="form-row">' + _sel("profession", "I am a", ["Chartered accountant", "Tax consultant", "Mutual fund distributor (ARN)", "Insurance agent", "Bank / finance professional", "HR / association", "Other"], True) +
              _inp("city", "City", "text", 'required') + "</div>" + _inp("arn", '<span>ARN / registration number <span class="opt">(if any)</span></span>', "text", 'maxlength="20"') +
              '<label><span>Message <span class="opt">(optional)</span></span><textarea name="note" rows="3" maxlength="500"></textarea></label>')
    main = f'''    <main>
{M.hero("Partner Programme", "Partner with Kakani Wealth", "For CAs, tax professionals, distributors and insurance agents who want to offer clients mutual funds, with onboarding and service support.", [("Partner With Us", None)], "#apply", "Apply To Partner")}
      <section class="section">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Who Can Partner</p><h2>Built for professionals who advise clients</h2></div>
          <div class="mini-grid two-cards">{cards}</div>
        </div>
      </section>
      <section class="section process" id="apply">
        <div class="wrap split split-top">
          <div><p class="eyebrow eyebrow-light">What You Get</p><h2>Partner benefits</h2>
            <ol class="how-list">{"".join(f"<li><span>{i+1:02d}</span>{p}</li>" for i, p in enumerate(perks))}</ol>
            <p class="small-note" style="color:#cfdbe6">Compliance note: SEBI and AMFI rules allow mutual fund commission to be shared only with AMFI-registered distributors. Partners without an ARN can collaborate on a no-fee basis, or get NISM-certified and registered with our help.</p></div>
          {_form("partner", "Partner application", fields, "Send application")}
        </div>
      </section>
{B.disclaimer()}
    </main>'''
    B.write("partner/index.html", B.page(f"Partner Programme | {B.SITE}", "Become a Kakani Wealth distribution partner: for CAs, tax professionals, distributors and insurance agents.", main))


def build_all():
    expert_call_page()
    service_page()
    learn_page()
    partner_page()


# ---------------------------------------------------------------- Stable Money-inspired: promises + FD rate comparison
PROMISES = [("Regulated", "AMFI-registered (ARN-373766) and APMI-registered (APRN10835). Every bank and NBFC we discuss is RBI-regulated, and you can verify it on the RBI website."),
            ("Direct", "Your money goes straight from your bank account to the bank, fund house or issuer, in your own name. We never hold or pool client money."),
            ("Insured where it applies", "Bank FDs are covered by DICGC up to ₹5 lakh per bank. Corporate FDs and bonds are not, and we always tell you which is which."),
            ("Transparent", "Rates, lock-ins, penalties, taxation and our commission are explained before you invest."),
            ("Human", "A real person to call or WhatsApp, in English, Hindi or Marathi, before and after you invest.")]


def promises_block(alt=False):
    cards = "".join(f'<article class="promise"><span class="promise-no">{i+1}</span><h3>{t}</h3><p>{d}</p></article>' for i, (t, d) in enumerate(PROMISES))
    return f'''      <section class="section{" alt" if alt else ""}">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Our Promises</p><h2>Five promises we keep with your money</h2></div>
          <div class="promise-grid">{cards}</div>
        </div>
      </section>
'''


def fd_compare_page():
    import json
    from data_fdrates import FD_RATES, AS_OF
    data = json.dumps(FD_RATES).replace("</", "<\\/")
    steps = [("Pick a bank and tenure", "Compare rates, choose the tenure and payout (cumulative, monthly or quarterly)."),
             ("Complete KYC with the bank", "Most banks now open FDs online with Aadhaar-based video KYC, without opening a savings account in many cases."),
             ("Receive your FD receipt", "The bank issues the receipt directly to you. Interest and maturity are paid into your own bank account.")]
    st = "".join(f'<li class="hiw-step"><span class="hiw-no">{i+1}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(steps))
    faqs = [("Which deposits pay the most?", f"In secondary-source data compiled in {AS_OF}, small finance banks published the highest card rates, and the Post Office 5-year Time Deposit paid 7.5% for October–December 2026. Rates change often, so verify with the issuer before investing."),
            ("Are small finance bank FDs safe?", "They are RBI-regulated scheduled banks, and deposits are insured by DICGC up to ₹5 lakh per depositor per bank, like any other bank."),
            ("Can Kakani Wealth book a bank FD for me?", "No. Bank and Post Office deposits are opened directly with the bank or India Post. Kakani Wealth provides comparison information only. Bonds and corporate FDs are information and enquiry only on this website; no transaction partner is currently identified."),
            ("Are corporate FDs insured like bank FDs?", "No. Corporate FDs are not covered by DICGC deposit insurance; repayment depends on the issuing company. Check the credit rating and terms."),
            ("What is the difference between cumulative and payout FDs?", "Cumulative FDs reinvest interest and pay everything at maturity, so they earn more. Payout FDs pay interest monthly or quarterly for regular income.")]
    main = f'''    <main>
{M.hero("Fixed Deposits", "Compare deposit rates: banks and Post Office", "Indicative regular and senior citizen rates for banks and Post Office Time Deposits, each with its source and check date. Not live quotes; confirm with the issuer before booking.", [("Fixed Deposits", "/fixed-deposits/"), ("Compare FD Rates", None)], "#rates", "Compare Rates")}
      <section class="section fd-sec" id="rates">
        <div class="wrap">
          <p class="info-note">These are not live quotes or a live feed. Each rate shows its source, the date it was checked and whether it was verified with the issuer. A rate older than 45 days, or past its validity date, is replaced by "Please verify with the issuer". DICGC insures bank deposits (including small finance banks) up to ₹5 lakh per depositor per bank; Post Office deposits are Government small savings schemes; corporate FDs carry no deposit insurance. Kakani Financial Services does not distribute bank or Post Office deposits. This table is for comparison only.</p>
          <div class="fd-bar">
            <div class="chips" id="fd-type"><button type="button" class="chip is-on" data-type="">All</button><button type="button" class="chip" data-type="Small finance bank">Small finance banks</button><button type="button" class="chip" data-type="Private bank">Private banks</button><button type="button" class="chip" data-type="Public sector bank">Public sector</button><button type="button" class="chip" data-type="Post Office">Post Office</button></div>
            <div class="seg-toggle" role="radiogroup" aria-label="Depositor type"><button type="button" class="seg-btn is-on" data-cit="general" role="radio" aria-checked="true">Regular</button><button type="button" class="seg-btn" data-cit="senior" role="radio" aria-checked="false">Senior citizen (60+)</button></div>
          </div>
          <div class="fd-grid">
            <div class="fd-list" id="fd-list"></div>
            <aside class="fd-calc" id="fd-calc">
              <h3>FD calculator</h3>
              <label>Deposit<select id="fc-bank"></select></label>
              <div class="fc-rate"><span>Interest rate</span><b id="fc-rate"></b></div>
              <label>Deposit amount <output id="fc-amt-o"></output><input type="range" id="fc-amt" min="10000" max="5000000" step="10000" value="100000" /></label>
              <label>Tenure <output id="fc-yrs-o"></output><input type="range" id="fc-yrs" min="1" max="10" step="1" value="3" /></label>
              <label>Interest payout<select id="fc-pay"><option value="cum">Cumulative (at maturity)</option><option value="m">Monthly payout</option><option value="q">Quarterly payout</option></select></label>
              <div class="fc-out" id="fc-out" aria-live="polite"></div>
              <p class="fc-warn" id="fc-warn" hidden>Illustrative calculator only: the selected rate is a highest reported rate for specific tenure(s), not a quote for every tenure. Confirm the rate and maturity calculation with the bank. Amounts above ₹5 lakh per depositor per bank (including interest) are not fully covered by DICGC.</p>
              <a class="btn btn-accent" href="#apply" style="width:100%">Get Help Choosing</a>
            </aside>
          </div>
        </div>
        <script type="application/json" id="fd-data">{data}</script>
      </section>
{promises_block(True)}
      <section class="section">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">How It Works</p><h2>Booking an FD online, step by step</h2></div>
          <ol class="hiw-grid">{st}</ol>
        </div>
      </section>
      <section class="section process" id="apply">
        <div class="wrap split split-top">
          <div><p class="eyebrow eyebrow-light">Talk To Us</p><h2>Want higher fixed income?</h2>
            <p class="lede" style="color:#cfdbe6">Bank FDs are booked directly with the bank. We can explain the differences between bank deposits, corporate FDs, bonds and debt funds; transaction routes for any non-bank product will be confirmed only where an authorised arrangement is active and disclosed.</p>
            <p style="margin-top:1rem"><a class="text-link" style="color:var(--accent)" href="/fixed-deposits/dicgc-fd-insurance/">How DICGC insurance protects your FD →</a></p></div>
          {M.lead_form("invest", "Corporate fixed deposits", "Fixed income enquiry")}
        </div>
      </section>
{M.faq_block(faqs)}
{M.related(["dicgc-fd-insurance", "senior-citizen-fd", "corporate-fd", "fd-vs-mutual-funds", "calc-fd"])}
{B.disclaimer(M.E(M.DG.INFO_ONLY_DEP))}
    </main>'''
    B.write("fixed-deposits/compare-fd-rates/index.html", B.page(f"Compare FD Rates 2026: Banks, Small Finance Banks, Post Office | {B.SITE}", f"Bank, small finance bank and Post Office deposit rates for regular and senior citizens, each with source and check date, plus an FD calculator.", main))


_old_build_all = build_all


def build_all():
    _old_build_all()
    fd_compare_page()
    import disclosures
    disclosures.build_all()


# ---------------------------------------------------------------- Mobile app (installable web app + store links)
def app_pages():
    feats = [("Home-screen app", "Opens full screen from its own icon, without the browser bar, on Android and iPhone."),
             ("Works offline", "Calculators and pages you've opened stay available without internet."),
             ("FD rates & calculators", "Compare FD rates and run SIP, EMI, FD, RD and goal calculators on the go."),
             ("Quick shortcuts", "Long-press the icon on Android for FD rates, the SIP calculator and a call with Pritesh."),
             ("Your account (coming soon)", "Saved enquiries and renewal reminders, once account sign-in launches."),
             ("Always up to date", "Updates itself automatically. Nothing to download from a store.")]
    cards = "".join(f'<article class="mini-card"><h3>{t}</h3><p>{d}</p></article>' for t, d in feats)
    stores = ""
    if B.PLAY_URL or B.APPSTORE_URL:
        stores = '<div class="store-badges">' + (f'<a class="store-badge" href="{B.PLAY_URL}" target="_blank" rel="noopener">▶ Get it on Google Play</a>' if B.PLAY_URL else "") + \
                 (f'<a class="store-badge" href="{B.APPSTORE_URL}" target="_blank" rel="noopener"> Download on the App Store</a>' if B.APPSTORE_URL else "") + "</div>"
    main = f'''    <main>
      <section class="hero app-hero">
        <div class="wrap market-grid">
          <div>
            <p class="eyebrow eyebrow-light">Kakani Wealth App</p>
            <h1>Your financial marketplace, <span>in your pocket</span></h1>
            <p class="hero-sub">Install the Kakani Wealth app on Android or iPhone in two taps. It's free and needs no app store.</p>
            <div class="hero-actions" style="margin-top:1.6rem">
              <button class="btn btn-accent" id="install-btn" type="button" hidden>Install App</button>
              <a class="btn btn-ghost" href="#android">Android Steps</a><a class="btn btn-ghost" href="#iphone">iPhone Steps</a>
            </div>
            <p class="small-note" id="install-state" style="color:#cfdbe6"></p>
            {stores}
          </div>
          <div class="phone-mock" aria-hidden="true">
            <div class="phone-screen">
              <div class="pm-bar"><img src="/assets/icons/icon-192.png" alt="" width="28" height="28" /><b>Kakani Wealth</b></div>
              <div class="pm-card"><span>FD rate snapshot</span><b>Check by tenure</b></div>
              <div class="pm-card"><span>SIP calculator</span><b>₹10,000 × 15 yrs</b></div>
              <div class="pm-card"><span>My reminders</span><b>Health policy · in 12 days</b></div>
              <div class="pm-grid"><i>MF</i><i>FD</i><i>Bonds</i><i>Loans</i><i>Insurance</i><i>Score</i></div>
            </div>
          </div>
        </div>
      </section>
      <section class="section">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Features</p><h2>What you get in the app</h2></div>
          <div class="mini-grid">{cards}</div>
        </div>
      </section>
      <section class="section alt">
        <div class="wrap two-cards">
          <article class="mini-card" id="android"><h3>Install on Android</h3>
            <ol class="app-steps"><li>Open <b>kakaniwealth.com</b> in Chrome.</li><li>Tap <b>Install App</b> above, or the <b>⋮</b> menu → <b>Install app</b> (or <b>Add to Home screen</b>).</li><li>Tap <b>Install</b>. The Kakani Wealth icon appears on your home screen.</li></ol></article>
          <article class="mini-card" id="iphone"><h3>Install on iPhone / iPad</h3>
            <ol class="app-steps"><li>Open <b>kakaniwealth.com</b> in <b>Safari</b>.</li><li>Tap the <b>Share</b> button (square with an arrow).</li><li>Scroll down and tap <b>Add to Home Screen</b>, then <b>Add</b>.</li></ol></article>
        </div>
      </section>
{M.faq_block([("Is the app free?", "Yes. It is free to install and use."), ("Why isn't it on the Play Store or App Store yet?", "Store versions are in preparation. The installable app gives you the same experience today and updates automatically."), ("Is it safe?", "It runs on kakaniwealth.com over a secure HTTPS connection. We never ask for OTPs, passwords or card numbers."), ("How much space does it take?", "Less than 2 MB, far less than a typical store app.")])}
    </main>'''
    B.write("app/index.html", B.page(f"Get The App | {B.SITE}", "Install the Kakani Wealth app on Android and iPhone: track enquiries, use calculators and reach Pritesh Kakani on WhatsApp in one tap.", main))
    off = '''    <main>
      <section class="page-hero page-hero-sm"><div class="wrap"><h1>You're offline</h1>
        <p class="hero-lede">Check your internet connection. Pages and calculators you've opened before are still available.</p>
        <div class="hero-actions" style="margin-top:1.4rem"><a class="btn btn-accent" href="/calculators/sip-calculator/">SIP Calculator</a><a class="btn btn-ghost" href="/">Try Again</a></div></div></section>
    </main>'''
    html = B.page(f"Offline | {B.SITE}", "You are offline.", off).replace("<title>", '<meta name="robots" content="noindex" />\n    <title>', 1)
    B.write("offline/index.html", html)


# ---------------------------------------------------------------- Kakani Bot (FundzBot-style chat & transact)
def bot_page():
    acts = [("Start a SIP", "Pick a goal, horizon and amount. Get a suitable fund category and a growth illustration, then we set it up."),
            ("Lump sum", "Invest a one-time amount, with an STP option to spread large equity investments over 6–12 months."),
            ("Additional purchase", "Top up an existing folio in a few taps."),
            ("Switch & STP", "Move money between schemes, at once or in instalments."),
            ("Redemption & SWP", "Withdraw, or set up a regular payout. Money goes only to your registered bank account."),
            ("FDs & bonds", "Compare reported deposit rates with sources, and learn how bonds work (information only)."),
            ("SIP calculator", "Quick projections right inside the chat."),
            ("Answers 24×7", "KYC, taxation, ELSS, exit loads, direct vs regular, NRI investing and more.")]
    cards = "".join(f'<article class="mini-card"><h3>{t}</h3><p>{d}</p></article>' for t, d in acts)
    safe = [("No login needed", "Start chatting straight away. Your request is sent to Pritesh on WhatsApp."),
            ("No sensitive data in chat", "We never ask for PAN, Aadhaar, bank account numbers, OTPs or passwords in the chat."),
            ("OTP-approved transactions", "Every transaction is sent to you as a secure link from the exchange platform. Nothing happens until you approve it with an OTP."),
            ("Your money moves directly", "Payments go from your own bank account (UPI, net banking or mandate) to the fund house, bank or issuer. We never hold client money."),
            ("A person checks every request", "A real person at Kakani Wealth reviews each request before anything is processed.")]
    scards = "".join(f'<article class="mini-card"><h3>{t}</h3><p>{d}</p></article>' for t, d in safe)
    faqs = [("Is Kakani Bot free?", "Yes. There is no charge for using the bot or for mutual fund services. As a mutual fund distributor we earn a trail commission from fund houses on regular plans, which we disclose on request."),
            ("Does the bot give investment advice?", "No. It shares general information on fund categories based on your goal, horizon and comfort with risk. Kakani Wealth is an AMFI-registered mutual fund distributor, not a SEBI-registered investment adviser. Read the scheme documents before investing."),
            ("How do I complete a transaction?", "Finish the chat and send your request to us on WhatsApp. We check your KYC, confirm the scheme with you and send a secure exchange transaction link. You approve it with an OTP and pay from your own bank account."),
            ("I don't have KYC yet. Can I still start?", "Yes. Tell the bot what you'd like to do and we'll help you complete e-KYC online first, usually in a few minutes with your PAN and Aadhaar."),
            ("Can I use it on my phone?", "Yes. The bot works on any phone or computer, and inside the Kakani Wealth app. Tap the chat button at the bottom right of any page."),
            ("Who replies on WhatsApp?", "Pritesh Kakani and the Kakani Wealth team, usually within a few working hours, in English, Hindi or Marathi.")]
    steps = [("Say hello", "Open the chat here or tap the chat button on any page."),
             ("Tell us what you need", "Answer a few quick questions. The bot fills in the details for you."),
             ("Approve and invest", "Send it to us on WhatsApp. We send a secure link, and you approve it with an OTP.")]
    st = "".join(f'<li><span class="step-n">{i}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i, (t, d) in enumerate(steps, 1))
    main = f'''    <main>
{M.hero("Kakani Bot", "Invest, transact and get answers by chat", "Start a SIP, invest a lump sum, top up, switch, redeem or set up an STP or SWP in a simple guided chat, with a real person behind every request. No login needed.", [("Investments", "/investments/"), ("Kakani Bot", None)], "#chat", "Say Hello To Kakani Bot")}
      <section class="section" id="chat">
        <div class="wrap bot-layout">
          <div class="bot-intro">
            <p class="eyebrow">Chat &amp; transact</p>
            <h2>Your mutual fund desk, in a chat</h2>
            <p class="lede">Ask questions anytime, get a fund category that suits your goal, and send requests straight to our team on WhatsApp.</p>
            <ol class="bot-steps">{st}</ol>
            <p class="bot-note">{B.REG}. Mutual fund investments are subject to market risks, read all scheme related documents carefully.</p>
          </div>
          <div id="kwbot-inline" class="kwbot-inline" aria-label="Kakani Bot chat"></div>
        </div>
      </section>
      <section class="section alt">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">What you can do</p><h2>Everything you need, in one chat</h2></div>
          <div class="mini-grid">{cards}</div>
        </div>
      </section>
      <section class="section">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Safe by design</p><h2>Convenient, without cutting corners</h2></div>
          <div class="mini-grid">{scards}</div>
        </div>
      </section>
{M.faq_block(faqs, "Kakani Bot: common questions")}
    </main>'''
    B.write("kakani-bot/index.html", B.page("Kakani Bot: Invest In Mutual Funds By Chat | Kakani Wealth",
                                             "Chat with Kakani Bot to start a SIP, invest a lump sum, top up, switch, redeem, set up STP/SWP, compare FD rates and get mutual fund answers. No login needed.", main))
