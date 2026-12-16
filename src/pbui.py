"""Marketplace-style UI blocks: insurance product grid, health plan cards with Add to compare and a members quote
journey, the Kakani Wealth advantage and app sections. Plan features come from published comparisons (named per plan)
and must be checked against each insurer's policy wording; premiums are never shown because they depend on the buyer.
Kakani Wealth is not an insurer or IRDAI intermediary: the journey records an enquiry; it does not sell a policy."""
import html as H
import json

E = lambda t: H.escape(str(t), quote=True)

ICON = {  # simple line icons (24px viewBox)
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "heart": '<path d="M12 20s-7-4.4-7-10a4 4 0 017-2.6A4 4 0 0119 10c0 5.6-7 10-7 10z"/><path d="M8 11h2l1-2 2 4 1-2h2"/>',
    "coins": '<ellipse cx="9" cy="7" rx="5" ry="2.5"/><path d="M4 7v4c0 1.4 2.2 2.5 5 2.5s5-1.1 5-2.5V7"/><path d="M10 15.5c.6 1.2 2.6 2 5 2 2.8 0 5-1.1 5-2.5v-4c0-1.2-1.7-2.2-4-2.4"/>',
    "car": '<path d="M3 16v-3l2-5h14l2 5v3"/><path d="M3 13h18"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>',
    "bike": '<circle cx="6" cy="16" r="3"/><circle cx="18" cy="16" r="3"/><path d="M6 16l4-7h4l4 7M10 9l-2-3H6"/>',
    "family": '<circle cx="8" cy="7" r="2.5"/><circle cx="16" cy="7" r="2.5"/><path d="M4 20v-5a4 4 0 018 0v5M12 20v-5a4 4 0 018 0v5"/>',
    "plane": '<path d="M2 14l20-7-6 13-3-5-5-1z"/><path d="M13 15l3-8"/>',
    "woman": '<circle cx="12" cy="7" r="3"/><path d="M6 21l2-7h8l2 7M9 14l-1-3h8l-1 3"/>',
    "return": '<path d="M4 12a8 8 0 1014-5.3"/><path d="M18 3v4h-4"/><path d="M12 8v4l3 2"/>',
    "pension": '<circle cx="9" cy="7" r="3"/><path d="M3 21v-3a6 6 0 0112 0v3"/><path d="M17 11h4v6h-4z"/>',
    "child": '<circle cx="12" cy="6" r="2.5"/><path d="M8 21l1-6-2-3 5-2 5 2-2 3 1 6"/>',
    "guarantee": '<circle cx="12" cy="12" r="8"/><path d="M9 12l2 2 4-4"/>',
    "group": '<circle cx="7" cy="8" r="2"/><circle cx="12" cy="7" r="2.5"/><circle cx="17" cy="8" r="2"/><path d="M3 18a4 4 0 018 0M8 18a4 4 0 018 0M13 18a4 4 0 018 0"/>',
    "home": '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a1 1 0 01-1 1A16 16 0 014 5a1 1 0 011-1z"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/>',
    "claim": '<path d="M6 3h9l3 3v15H6z"/><path d="M9 9h6M9 13h6M9 17h4"/>',
    "rupee": '<path d="M7 5h10M7 9h10M7 5c5 0 7 1.5 7 4s-2 4-7 4l7 6"/>',
    "id": '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2"/><path d="M6 16a3 3 0 016 0M14 10h4M14 14h3"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
}


def icon(k, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[k]}</svg>'


TILES = [("Term Life Insurance", "/insurance/term-insurance/", "shield", "Compare claims data"), ("Health Insurance", "/insurance/health-insurance/#hp-plans", "heart", "Compare plans"),
         ("Investment Plans", "/insurance/best-investment-plans/", "coins", None), ("Car Insurance", "/insurance/car-insurance/", "car", "New 4-layer rules"),
         ("2 Wheeler Insurance", "/insurance/two-wheeler-insurance/", "bike", None), ("Family Health Insurance", "/insurance/family-floater-health-insurance/", "family", None),
         ("Travel Insurance", "/insurance/travel-insurance/", "plane", None), ("Term Insurance (Women)", "/insurance/term-insurance-for-women/", "woman", None),
         ("Term Plans with Return of Premium", "/insurance/return-of-premium-term-insurance/", "return", None), ("Retirement Plans", "/insurance/pension-plans/", "pension", None),
         ("Child Plans", "/insurance/child-savings-plans/", "child", None), ("Guaranteed Return Plans", "/insurance/guaranteed-return-plans/", "guarantee", None),
         ("Employee Group Health Insurance", "/insurance/group-health-insurance/", "group", None), ("Home Insurance", "/insurance/home-insurance/", "home", None)]
ALSO = [("Investment", "LIC Plans", "/insurance/lic-policies/"), ("Term Life", "Return of Premium", "/insurance/return-of-premium-term-insurance/"),
        ("Health Insurance", "1 Cr Health Insurance", "/insurance/1-crore-health-insurance/"), ("Health Insurance", "Personal Accident", "/insurance/personal-accident-insurance/"),
        ("Health Insurance", "Super Top-up", "/insurance/super-top-up-health-insurance/"), ("Motor Insurance", "Commercial Vehicles", "/insurance/commercial-vehicle-insurance/"),
        ("Business Insurance", "Marine Insurance", "/insurance/marine-insurance/"), ("Business Insurance", "Professional Indemnity for Doctors", "/insurance/professional-indemnity-insurance/"),
        ("Business Insurance", "Directors & Officers Liability", "/insurance/directors-officers-liability-insurance/"), ("Business Insurance", "Workmen Compensation", "/insurance/workmens-compensation-insurance/"),
        ("Others", "Pet Insurance", "/insurance/pet-insurance/"), ("Others", "Personal Cyber Insurance", "/insurance/cyber-insurance/")]


def product_grid():
    tiles = "".join(f'<a class="pg-tile" href="{u}">{f"<span class=pg-badge>{E(b)}</span>" if b else "<span class=pg-badge pg-badge-blank></span>"}<span class="pg-ic">{icon(i)}</span><span class="pg-t">{E(t)}</span></a>' for t, u, i, b in TILES)
    also = "".join(f'<a class="pg-also" href="{u}"><small>{E(c)}</small>{E(t)}</a>' for c, t, u in ALSO)
    return f'''      <section class="section pg" id="products">
        <div class="wrap">
          <div class="pg-head"><div><h2 class="pg-h">Let's find you<br><b>the right insurance</b></h2>
            <div class="pg-points"><span>{icon("check")} Insurers compared on IRDAI claims data</span><span>{icon("claim")} Free claim help, any insurer</span></div></div>
            <a class="pg-promo" href="/insurance/compare-insurers/"><b>Compare insurers</b><span>Health, life and general insurers side by side on IRDAI's FY2024-25 claims data</span><em>Compare now ›</em></a></div>
          <div class="pg-grid">{tiles}</div>
          <p class="pg-also-h">Also explore</p>
          <div class="pg-also-row">{also}</div>
        </div>
      </section>
'''


ADV = [("rupee", "Transparent costs", "We show how we're paid, plan by plan"), ("check", "Data you can check", "Every figure shows its source and date"),
       ("id", "Registered distributor", "AMFI ARN-373766 · APMI APRN10835"), ("claim", "Claims support", "Free claim help, whoever sold the policy"), ("clock", "Happy to help", "Monday to Saturday, 10 am – 7 pm")]


def advantage():
    cards = "".join(f'<div class="adv-card">{icon(i, "adv-ic")}<b>{E(t)}</b><span>{E(s)}</span></div>' for i, t, s in ADV)
    return f'''      <section class="section adv" id="advantage">
        <div class="wrap">
          <h2 class="adv-h">The Kakani Wealth advantage</h2>
          <p class="adv-lede">When you work with us, you get plain-language explanations, honest comparisons from public data, free help when a claim gets stuck, and one person who answers your calls. <a href="/about/">Know more</a></p>
          <div class="adv-grid">{cards}</div>
          <div class="vs">
            <div class="vs-col vs-good"><h3>With Kakani Wealth</h3><ul>
              <li>Compare insurers on IRDAI claims data, not marketing</li><li>Compare loan rates with sources and dates</li><li>Free claim help with status tracking in My Account</li>
              <li>Mutual funds and PMS from a registered distributor</li><li>Commission disclosed upfront</li><li>One named person: Pritesh Kakani</li></ul></div>
            <div class="vs-mid">VS</div>
            <div class="vs-col vs-bad"><h3>Going it alone</h3><ul>
              <li>Hard to compare insurers' claim records</li><li>Rates and fees scattered across lender sites</li><li>Claim disputes handled on your own</li>
              <li>No one to review your portfolio</li><li>Hidden costs only seen later</li><li>A different call centre agent each time</li></ul></div>
          </div>
        </div>
      </section>
'''


def app_block():
    feats = "".join(f"<li>{icon('check', 'ic-s')} {t}</li>" for t in ["Compare loan rates and insurers", "Track enquiries and claim status", "Renewal and maturity reminders", "Calculators that work offline"])
    return f'''      <section class="section appx" id="get-app">
        <div class="wrap appx-grid">
          <div><h2 class="adv-h">Get the Kakani Wealth app</h2><p class="adv-lede">Everything on your phone's home screen. Installs in seconds from your browser, works offline, no app store needed.</p>
            <ul class="appx-list">{feats}</ul>
            <div class="appx-btns"><button type="button" class="btn btn-primary appx-install" data-install>{icon("phone", "ic-s")} Install the app</button>
              <a class="btn btn-ghost-dark" href="/app/">How to install on iPhone and Android</a></div>
            <p class="small-note appx-note" hidden>On iPhone: open this site in Safari, tap Share, then "Add to Home Screen". On Android: tap the browser menu, then "Install app".</p></div>
          <div class="appx-phone" aria-hidden="true"><div class="appx-screen"><div class="appx-top"><b>Kakani Wealth</b><span>Hello!</span></div>
            <div class="appx-card"><span>My claims</span><b>With insurer</b><i></i></div><div class="appx-card"><span>Reminder</span><b>Health policy renewal in 12 days</b></div>
            <div class="appx-icons"><span>{icon("heart")}Health</span><span>{icon("shield")}Term</span><span>{icon("rupee")}Loans</span><span>{icon("coins")}SIP</span></div></div></div>
        </div>
      </section>
'''


# ------------------------------------------------------------------------------------------- health plans
# insurer, plan, types (I individual, F family, S senior), sector, features [(good?, text)], source label, source url, checked
PLANS = [
    ("HDFC ERGO", "my:Optima Secure", "IF", "Private", [(1, "Secure Benefit: base cover doubled from day 1"), (1, "Automatic restore of cover"), (1, "No fixed room rent capping"), (0, "Pre-existing diseases covered after 36 months")],
     "MyMoneyWay plan comparison (Nov 2026)", "https://www.mymoneyway.in/2026/11/best-health-insurance-in-india.html"),
    ("Care Health", "Care Supreme", "IFS", "Private", [(1, "No room rent cap, ICU included"), (1, "No co-payment in the base plan"), (1, "Bonus of 50% of base cover a year, up to 100%"), (1, "Unlimited automatic recharge of cover"), (0, "Pre-existing diseases covered after 36 months")],
     "Nyvo plan comparison (2026)", "https://nyvo.in/health-insurance/care-supreme-vs-niva-bupa-reassure"),
    ("Niva Bupa", "ReAssure 3.0 (Black)", "IF", "Private", [(1, "No room type capping on the Black variant"), (1, "No co-payment, no disease sub-limits"), (1, "Bonus of 100% of base cover a year, up to 1000%"), (1, "Unlimited restoration once the first claim is paid"), (1, "Premium held at entry age until a claim")],
     "Nyvo plan comparison (2026)", "https://nyvo.in/health-insurance/care-supreme-vs-niva-bupa-reassure"),
    ("Aditya Birla Health", "Activ One Max", "IF", "Private", [(1, "No room rent limit"), (1, "No disease sub-limits, nil co-pay"), (1, "Unlimited restoration")],
     "Nyvo no-sub-limit plans (2026)", "https://nyvo.in/health-insurance/no-sub-limit-health-insurance"),
    ("ICICI Lombard", "Elevate", "IF", "Private", [(1, "Unlimited Reset of cover"), (1, "Power Booster and Infinite Care options"), (0, "Room rent through a Room Modifier option"), (0, "Pre-existing diseases covered after 36 months")],
     "MyMoneyWay plan comparison (Nov 2026)", "https://www.mymoneyway.in/2026/11/best-health-insurance-in-india.html"),
    ("Star Health", "Comprehensive", "IFS", "Private", [(1, "Private single AC room"), (1, "Restoration and cumulative bonus"), (1, "OPD and maternity benefits"), (0, "Pre-existing diseases covered after 36 months")],
     "MyMoneyWay plan comparison (Nov 2026)", "https://www.mymoneyway.in/2026/11/best-health-insurance-in-india.html"),
]
CSR = {"Care Health": 96.85, "Niva Bupa": 92.55, "Aditya Birla Health": 95.94, "Star Health": 86.42, "HDFC ERGO": 97.37, "ICICI Lombard": 85.82}


def plan_cards():
    cards = []
    for i, (ins, plan, types, sector, feats, src, url) in enumerate(PLANS):
        fl = "".join(f'<li class="{"ok" if g else "warn"}">{E(t)}</li>' for g, t in feats)
        csr = CSR.get(ins)
        data = {"id": f"p{i}", "ins": ins, "plan": plan, "feats": [t for _, t in feats], "csr": csr, "src": src}
        cards.append(f'''<article class="hp-card" data-types="{types}" data-sector="{sector}" data-plan='{E(json.dumps(data, ensure_ascii=False))}'>
              <div class="hp-main"><div class="hp-logo">{E(ins)}</div><div><h3>{E(plan)}</h3>
                <p class="hp-sub">{icon("check", "ic-s")} Insurer paid <b>{csr:.2f}%</b> of claims decided in FY2024-25 (IRDAI)</p>
                <ul class="hp-feats">{fl}</ul><a class="text-link hp-src" href="{E(url)}" target="_blank" rel="noopener nofollow">Source: {E(src)} ›</a></div></div>
              <div class="hp-side"><div class="hp-kv"><span>Cover options</span><b>As per insurer</b></div><div class="hp-kv"><span>Premium</span><b>Depends on age and city</b></div>
                <button type="button" class="btn btn-cta hp-quote" data-plan-name="{E(ins + " " + plan)}">Check premium ›</button></div>
              <label class="hp-cmp"><input type="checkbox" class="hp-cmp-box" value="p{i}"> Add to compare</label>
            </article>''')
    return "".join(cards)


def health_plans():
    members = "".join(f'<label class="mj-m"><input type="checkbox" form="mj-x" name="mem" value="{m}"{" checked" if m == "Self" else ""}> {m}</label>' for m in ["Self", "Spouse", "Son", "Daughter", "Father", "Mother"])
    return f'''      <section class="section hp" id="hp-plans">
        <div class="wrap">
          <form class="mj" id="mj" data-kind="health-quote" data-pkey="ins" novalidate>
            <h2 class="mj-h">Health insurance for your family</h2><p class="mj-sub">Tell us who to cover. We'll call you with a plan comparison and the insurers' premiums for your exact ages.</p>
            <div class="mj-step" data-step="1">
              <div class="mj-g" role="radiogroup" aria-label="Gender"><label><input type="radio" form="mj-x" name="gender" value="Male" checked> Male</label><label><input type="radio" form="mj-x" name="gender" value="Female"> Female</label></div>
              <p class="mj-q">Select members you want to insure</p><div class="mj-grid">{members}</div>
              <button type="button" class="btn btn-cta mj-next">Continue ›</button></div>
            <div class="mj-step" data-step="2" hidden>
              <p class="mj-q">Ages of members</p><div class="mj-ages"></div>
              <div class="form-row"><label>City<input name="city" required placeholder="e.g. Pune" autocomplete="address-level2" /></label><label>Cover wanted<select name="cover"><option>₹5 lakh</option><option selected>₹10 lakh</option><option>₹25 lakh</option><option>₹50 lakh</option><option>₹1 crore</option><option>Not sure</option></select></label></div>
              <button type="button" class="btn btn-cta mj-next">Continue ›</button> <button type="button" class="link-btn mj-back">Back</button></div>
            <div class="mj-step" data-step="3" hidden>
              <div class="form-row"><label>Full name<input name="name" required autocomplete="name" /></label><label>Mobile<input name="phone" type="tel" required inputmode="numeric" maxlength="13" autocomplete="tel" /></label></div>
              <input type="hidden" name="members" /><input type="hidden" name="product" value="Health insurance" /><input type="hidden" name="note" />
              <div class="hp-hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off" /></label></div>
              <label class="consent"><input type="checkbox" name="consent" /> <span>I agree to be contacted by Kakani Financial Services by call, SMS, WhatsApp or email about this enquiry. Kakani Wealth is not an insurer or insurance intermediary; I will buy, if at all, directly from an insurer or licensed intermediary. <a href="/legal/privacy-policy/">Privacy policy</a>.</span></label>
              <button type="submit" class="btn btn-cta">Get my plan comparison ›</button> <button type="button" class="link-btn mj-back">Back</button></div>
          </form>

          <form id="mj-x" hidden></form>
          <h2 class="hp-h">Top health insurance plans</h2>
          <div class="hp-tabs" role="tablist"><button type="button" class="hp-tab is-on" data-t="I">Individual</button><button type="button" class="hp-tab" data-t="F">Family Plan</button><button type="button" class="hp-tab" data-t="S">Senior Citizen</button></div>
          <div class="hp-sector"><span>Insurer</span><label><input type="radio" name="hp-sector" value="Private" checked> Private</label><label><input type="radio" name="hp-sector" value="Public"> Public</label></div>
          <div class="hp-list">{plan_cards()}<p class="hp-empty" hidden>No public-sector health plans are listed yet. Public insurers' claims records are in the <a href="/insurance/compare-insurers/#general">general insurer comparison</a>.</p></div>
          <p class="small-note">Features summarised from the published comparisons linked on each plan; variants and add-ons differ. Always read the insurer's policy wording and Customer Information Sheet. No ranking is implied. Claims figures: IRDAI Handbook 2024-25. Kakani Wealth does not sell insurance and earns nothing from these insurers.</p>
          <div class="hp-tray" hidden><div class="hp-tray-items"></div><button type="button" class="btn btn-accent hp-tray-go">Compare</button><button type="button" class="link-btn hp-tray-clear">Clear</button></div>
          <div class="hp-modal" hidden role="dialog" aria-modal="true" aria-label="Compare plans"><div class="hp-modal-box"><div class="hp-modal-h"><h3>Compare plans</h3><button type="button" class="link-btn hp-modal-x">Close ✕</button></div><div class="hp-modal-body"></div></div></div>
        </div>
      </section>
'''


def enhance(rel, html):
    add = None
    if rel == "insurance/index.html" and 'id="products"' not in html:
        add = ("after_hero", product_grid() + advantage() + app_block())
    elif rel == "insurance/health-insurance/index.html" and 'id="hp-plans"' not in html:
        add = ("after_hero", health_plans())
    elif rel in ("index.html", "loans/index.html") and 'id="advantage"' not in html:
        add = ("before_end", advantage() + app_block())
    if not add:
        return html
    where, block = add
    if where == "after_hero":
        i = html.find("<main"); j = html.find("</section>", i) + len("</section>")
        return html[:j] + "\n" + block + html[j:]
    k = html.rfind("</main>")
    return html[:k] + block + html[k:]
