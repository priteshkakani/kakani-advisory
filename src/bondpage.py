"""Bond opportunity detail page (Jiraaf-style). Rendered in the browser from one `bondlist` document (?id=),
so it only ever shows listings the founder entered from a real platform. Invest = enquiry; we are not an OBPP."""
import build as B
import market as M

FAQ = [("Who can invest?", "Resident Indian individuals, HUFs and companies with a demat account and completed KYC. NRIs can invest in some issues through their NRO account."),
       ("What happens if I sell before maturity?", "Listed bonds can be sold on the exchange, but liquidity is often thin, so you may get a lower price than you paid. Plan to hold to maturity."),
       ("How is the interest taxed?", "Interest on taxable bonds is added to your income and taxed at your slab rate; TDS may be deducted. Gains on sale are taxed as capital gains."),
       ("What is the main risk?", "Credit risk: the issuer may delay or miss payments. Lower ratings (BBB and below) pay more because this risk is higher. Spread money across issuers."),
       ("What does 'yield to maturity' mean?", "The annual return if you buy at today's price, receive every payment on time and hold to maturity. It is not guaranteed.")]


def rm_bar():
    return f'''      <section class="rm-bar" aria-label="Consult your relationship manager">
        <div class="wrap rm-in">
          <div class="rm-who"><span class="rm-av" aria-hidden="true">PK</span><div><b>Want to understand the opportunity better?</b><span>Consult with your RM, Pritesh Kakani, and get the assistance you need.</span></div></div>
          <div class="rm-act"><a class="btn btn-ghost-dark btn-sm" href="tel:+918618302179">Call +91 86183 02179</a><a class="btn btn-ghost-dark btn-sm" href="{B.WA}" target="_blank" rel="noopener noreferrer">WhatsApp</a><a class="btn btn-accent btn-sm" href="/expert-call/">Book a call</a></div>
        </div>
      </section>
'''


def build_all():
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
    nav = "".join(f'<a href="#bo-{k}" class="bo-nav-a{" is-on" if i == 0 else ""}">{t}<span aria-hidden="true">›</span></a>' for i, (k, t) in enumerate(
        [("summary", "Summary"), ("rating", "Credit rating"), ("other", "Other details"), ("about", "About issuer"), ("highlights", "Key investment highlights"), ("docs", "Documents"), ("faqs", "FAQs")]))
    main = f'''    <main id="bo-root">
      <section class="bo-hero">
        <div class="wrap">
          <a class="bo-back" href="/bonds/#bond-explorer">‹ Back to all bonds</a>
          <div class="bo-head"><span class="bo-logo" id="bo-logo" aria-hidden="true">₹</span><div><h1 id="bo-name">Loading bond…</h1><div class="bo-tags" id="bo-tags"></div></div></div>
          <dl class="bo-stats" id="bo-stats"></dl>
        </div>
      </section>
      <div class="wrap bo-grid" id="bo-body" hidden>
        <nav class="bo-nav" aria-label="Sections">{nav}</nav>
        <div class="bo-main">
          <section id="bo-summary" class="bo-sec"><h2>Summary</h2><div class="bo-pay" id="bo-pay"></div><dl class="bo-rows" id="bo-sum"></dl></section>
          <section id="bo-rating" class="bo-sec"><h2>Credit rating</h2><div class="bo-rate" id="bo-rate"></div>
            <h3 class="bo-sub">Credit risk-o-meter</h3><div class="bo-meter" id="bo-meter"></div></section>
          <section id="bo-other" class="bo-sec"><h2>Other details</h2><dl class="bo-rows" id="bo-oth"></dl></section>
          <section id="bo-about" class="bo-sec"><h2>About issuer</h2><div id="bo-ab"></div></section>
          <section id="bo-highlights" class="bo-sec"><h2>Key investment highlights</h2><ul class="bo-hl" id="bo-hl"></ul></section>
          <section id="bo-docs" class="bo-sec"><h2>Documents</h2><div id="bo-doc"></div></section>
          <section id="bo-faqs" class="bo-sec faq"><h2>FAQs</h2>{faq}</section>
          <p class="small-note">Kakani Wealth is not a stockbroker, online bond platform provider or investment adviser. Listings are copied from the SEBI-registered platform named above, with the time shown; prices and availability change. "Invest now" sends an enquiry; we will guide you to complete the purchase on that platform in your own name. Bonds carry credit, liquidity and interest-rate risk. Read the issue documents before investing.</p>
        </div>
        <aside class="bo-inv" aria-label="Invest">
          <div class="bo-units"><p>Select units <span id="bo-max"></span></p><div class="bo-step"><button type="button" id="bo-minus" aria-label="Fewer units">−</button><input id="bo-n" type="number" min="1" value="1" aria-label="Units"><button type="button" id="bo-plus" aria-label="More units">+</button></div></div>
          <dl class="bo-calc"><div><dt>Yield to maturity</dt><dd id="bo-ytm">–</dd></div><div><dt>Amount payable</dt><dd id="bo-amt">–</dd></div><div><dt>Expected returns <span title="Total interest and principal if held to maturity, before tax. Indicative.">ⓘ</span></dt><dd id="bo-ret">–</dd></div></dl>
          <button type="button" class="link-btn bo-sched-btn" id="bo-sched-btn">👁 Repayment schedule</button>
          <button type="button" class="btn btn-accent btn-block" id="bo-invest">Invest now</button>
          <p class="small-note" id="bo-inv-note">Review the order sheet next. No payment is taken on this website.</p>
        </aside>
      </div>
      <div class="demo-banner" id="bo-demo" hidden>🧪 <b>Demo mode.</b> Test bond and simulated checkout. Not a real bond or offer; no money moves. <a href="/bonds/?demo=0">Exit demo</a></div>
      <section class="bo-view" id="bo-order" hidden>
        <div class="wrap">
          <button type="button" class="link-btn bo-back2" data-view="detail">‹ Back to bond details</button>
          <div class="bo-ohead"><span class="bo-logo" id="bo-o-logo" aria-hidden="true">₹</span><div><h2 class="bo-oh2" id="bo-o-name"></h2><div class="bo-otags" id="bo-o-tags"></div></div></div>
          <div class="bo-osheet">
            <dl class="bo-ogrid" id="bo-o-left"></dl>
            <div class="bo-odet">
              <div class="bo-odet-h"><b>Order details</b><span class="bo-oid">Order ID <b id="bo-o-id"></b></span></div>
              <dl class="bo-olines" id="bo-o-lines"></dl>
              <div class="bo-opay"><span>Amount payable<br><small>(inclusive of stamp duty)</small></span><b id="bo-o-total"></b></div>
              <p class="small-note" id="bo-o-note"></p>
            </div>
          </div>
          <div class="bo-oconfirm">
            <label><input type="checkbox" id="bo-o-agree"> <span>I agree to the <a href="/legal/terms/" target="_blank">terms and conditions</a>. I confirm the details stated in this order sheet<span id="bo-o-agree-x">, and agree to complete the payment and settle as per the details above</span>.</span></label>
            <button type="button" class="btn btn-accent" id="bo-o-go" disabled>Continue to payment</button>
          </div>
        </div>
      </section>
      <section class="bo-view" id="bo-payv" hidden>
        <div class="wrap bo-pwrap">
          <button type="button" class="link-btn bo-back2" data-view="order">‹ Back to order sheet</button>
          <h2 class="bo-ph">Complete payment</h2>
          <div class="bo-pamt"><span>Amount payable</span><b id="bo-p-amt"></b></div>
          <h2 class="bo-psub">Select payment method</h2>
          <label class="bo-pm"><input type="radio" name="bo-pm" value="upi" checked> <span>Pay with UPI <em>Recommended</em></span></label>
          <div class="bo-pbox" data-pm="upi"><p class="bo-bank">🏦 Demo Bank Ltd <span>****0000</span></p><p class="bo-plimit">✔ Payment up to ₹5,00,000 supported</p><p>Please complete the payment on your UPI app from this registered bank account.</p></div>
          <label class="bo-pm"><input type="radio" name="bo-pm" value="nb"> <span>Proceed with netbanking</span></label>
          <div class="bo-pbox" data-pm="nb" hidden><label>Your registered bank<select id="bo-nb"><option>Demo Bank Ltd ****0000</option></select></label><p>You will be taken to your bank's netbanking page to approve the payment.</p></div>
          <button type="button" class="btn btn-accent btn-block" id="bo-p-go">🛡 Pay securely via UPI</button>
          <p class="small-note bo-pc">Your order will be raised after successful payment.</p>
          <div class="bo-proc" id="bo-proc" hidden><span class="bo-spin"></span><p>Waiting for approval on your UPI app…</p></div>
        </div>
      </section>
      <section class="bo-view" id="bo-done" hidden>
        <div class="wrap bo-pwrap" style="text-align:center">
          <div class="bo-tick">✓</div><h2 class="bo-ph">Payment successful</h2>
          <p>Order <b id="bo-d-id"></b> for <b id="bo-d-units"></b> of <b id="bo-d-name"></b> is placed. Units will be credited to your demat account on the settlement date, <b id="bo-d-settle"></b>.</p>
          <p class="bo-demo-note">Demo: this was a simulation. No payment was taken and no order was placed.</p>
          <div class="rm-act" style="justify-content:center"><button type="button" class="btn btn-ghost-dark" id="bo-d-rcpt">⤓ Order receipt</button><a class="btn btn-accent" href="/bonds/?demo=1#bond-explorer">Explore more bonds</a></div>
        </div>
      </section>
      <section class="section" id="bo-missing" hidden><div class="wrap narrow"><h2>This bond is no longer listed</h2><p>It may have been sold out or withdrawn. <a href="/bonds/#bond-explorer">See all bonds</a> or ask us for current options.</p></div></section>
      <div class="hp-modal" id="bo-modal" hidden role="dialog" aria-modal="true" aria-label="Repayment schedule"><div class="hp-modal-box"><div class="hp-modal-head"><h3>Indicative repayment schedule</h3><button type="button" class="link-btn" data-close>Close ✕</button></div><div id="bo-sched"></div><p class="small-note">Calculated from the coupon, frequency and maturity for the units you selected; the issuer's schedule in the information memorandum is final. Before TDS.</p></div></div>
      <div class="hp-modal" id="bo-lead" hidden role="dialog" aria-modal="true" aria-label="Invest enquiry"><div class="hp-modal-box"><div class="hp-modal-head"><h3>Invest in <span id="bo-lead-name"></span></h3><button type="button" class="link-btn" data-close>Close ✕</button></div>
        {M.lead_form("invest", "Bonds", "Request to invest")}</div></div>
{rm_bar()}
    </main>'''
    html = B.page("Bond Opportunity: Yield, Rating, Repayment Schedule | Kakani Wealth", "Bond details: yield to maturity, coupon, rating, tenure, repayment schedule and issuer information. Enquire to invest.", main)
    html = html.replace("</head>", '    <meta name="robots" content="noindex, follow" />\n    <script src="/assets/bonds.js?v=' + B._v("assets/bonds.js") + '" defer></script>\n  </head>', 1)
    B.write("bonds/opportunity/index.html", html)


def enhance(rel, html):
    if not rel.startswith("bonds/") or rel.startswith("bonds/opportunity") or 'class="rm-bar"' in html:
        return html
    return html.replace("    </main>", rm_bar() + "    </main>", 1)
