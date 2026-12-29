"""Sign-in, account and admin pages (Firebase-backed; see AUTH_SETUP.md)."""
import build as B

# Mobile OTP needs Firebase phone sign-in enabled, which requires the paid Blaze plan. Set True once enabled.
PHONE_OTP = False

NOINDEX = '<meta name="robots" content="noindex, nofollow" />'

UNCONFIGURED = '''<p class="info-note" id="auth-unconfigured" hidden>Sign-in is being set up and will be available soon. Meanwhile, you can reach us on
  <a href="https://wa.me/918618302179" target="_blank" rel="noopener noreferrer">WhatsApp</a> or use any enquiry form on the site.</p>
<p class="info-note" id="auth-error" hidden></p>'''

GOOGLE_SVG = '<svg width="20" height="20" viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="m6.3 14.7 6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-7.9l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg>'


def _page(path, title, main, auth_page):
    html = B.page(title, "Sign in to Kakani Wealth", main, f' data-auth-page="{auth_page}"')
    html = html.replace("<title>", NOINDEX + "\n    <title>", 1)
    B.write(path, html)


def login_page():
    main = f'''    <main class="auth-main">
      <section class="auth-wrap">
        <div class="wrap auth-grid">
          <div class="auth-side">
            <p class="eyebrow eyebrow-light">Kakani Wealth Account</p>
            <h1>Sign in to <span>Kakani Wealth</span></h1>
            <p class="hero-lede">Your Money. Your Goals. Better Financial Decisions.</p>
            <ul class="auth-perks">
              <li><b>✓</b> Track every enquiry you send in one place</li>
              <li><b>✓</b> Forms pre-filled with your details</li>
              <li><b>✓</b> Faster service requests and enquiry updates</li>
              <li><b>✓</b> Your data stays private and is never sold</li>
            </ul>
          </div>
          <div class="auth-card">
            {UNCONFIGURED}
            <div data-needs-config>
              <div class="auth-step" id="step-phone">
                <h2>Login / Sign up</h2>
                <p class="auth-sub">{"Use your mobile number or Google account." if PHONE_OTP else "Sign in securely with your Google account."}</p>
                {"" if PHONE_OTP else '<button class="btn auth-google" id="google-btn" type="button">' + GOOGLE_SVG + '<span>Continue with Google</span></button><p class="auth-sub auth-otp-soon">Sign-in with mobile OTP is coming soon. Until then, please use Google. Need help? <a href="https://wa.me/918618302179">WhatsApp us</a>.</p>'}
                <form id="phone-form" novalidate{"" if PHONE_OTP else " hidden"}>
                  <label for="phone">Mobile number</label>
                  <div class="phone-input"><span>+91</span><input id="phone" type="tel" inputmode="numeric" autocomplete="tel-national" maxlength="10" placeholder="10-digit mobile number" required /></div>
                  <label class="consent"><input type="checkbox" id="terms" checked /> <span>I agree to the <a href="/#terms">Terms of Use</a> and <a href="/#privacy">Privacy Policy</a>, and to be contacted about my account and enquiries.</span></label>
                  <button class="btn btn-accent auth-btn" id="send-otp" type="submit">Send OTP</button>
                </form>
                {('<div class="auth-or"><span>or</span></div><button class="btn auth-google" id="google-btn" type="button">' + GOOGLE_SVG + '<span>Continue with Google</span></button>') if PHONE_OTP else ""}
              </div>

              <div class="auth-step" id="step-otp" hidden>
                <h2>Enter OTP</h2>
                <p class="auth-sub">We sent a 6-digit code to <b id="otp-to"></b>. <button type="button" class="link-btn" id="change-number">Change</button></p>
                <form id="otp-form" novalidate>
                  <label for="otp">One-time password</label>
                  <input id="otp" class="otp-input" type="text" inputmode="numeric" autocomplete="one-time-code" maxlength="6" placeholder="••••••" required />
                  <button class="btn btn-accent auth-btn" id="verify-otp" type="submit">Verify &amp; Continue</button>
                </form>
                <p class="auth-sub">Didn't get it? <button type="button" class="link-btn" id="resend-otp" disabled>Resend OTP</button> <span id="resend-timer"></span></p>
              </div>

              <div class="auth-step" id="step-profile" hidden>
                <h2>Complete your profile</h2>
                <p class="auth-sub">Just once. This lets us pre-fill your enquiries.</p>
                <form id="profile-form" class="auth-form" novalidate>
                  <label>Full name<input name="fullname" autocomplete="name" required /></label>
                  <label>Mobile number<div class="phone-input"><span>+91</span><input name="phone" type="tel" inputmode="numeric" maxlength="10" /></div></label>
                  <label>Email<input name="email" type="email" autocomplete="email" /></label>
                  <label>City<input name="city" autocomplete="address-level2" placeholder="e.g. Pune" /></label>
                  <label class="consent"><input type="checkbox" name="marketing" /> <span>Send me occasional updates on new products and market insights (optional).</span></label>
                  <button class="btn btn-accent auth-btn" type="submit">Save &amp; Continue</button>
                </form>
              </div>
              <p class="auth-msg" id="auth-msg" aria-live="polite"></p>
              <p class="auth-fine">Protected by reCAPTCHA. Standard SMS rates may apply. We never ask for passwords, card numbers or bank OTPs.</p>
            </div>
          </div>
        </div>
      </section>
    </main>'''
    _page("login/index.html", f"Login / Sign Up | {B.SITE}", main, "login")


def account_page():
    main = f'''    <main>
      <section class="page-hero page-hero-sm">
        <div class="wrap">
          <p class="crumbs"><a href="/">Home</a> / My Account</p>
          <h1>My Account</h1>
          <p class="hero-lede" data-needs-config>Manage your profile and see the enquiries you've sent.</p>
        </div>
      </section>
      <section class="section">
        <div class="wrap">
          {UNCONFIGURED}
          <p id="acct-loading" data-needs-config>Loading your account…</p>
          <div id="acct" hidden>
            <div class="acct-head"><h2>Hello, <span id="acct-name"></span></h2><p class="small-note">Signed in with <span id="acct-via"></span></p>
              <button class="btn btn-primary" id="signout" type="button">Sign Out</button></div>
            <section class="pf" id="portfolio" aria-label="My portfolio">
              <div class="pf-head"><div><h2>My portfolio</h2><p class="small-note">Add what you hold anywhere. Mutual funds update with the latest NAV; FDs grow with interest. Only you can see this.</p></div>
                <button type="button" class="btn btn-accent" id="pf-add-btn">+ Add investment</button></div>
              <div class="pf-sum">
                <div class="pf-card pf-main"><span>Current value</span><b id="pf-val">₹0</b><small id="pf-asof"></small></div>
                <div class="pf-card"><span>Invested</span><b id="pf-inv">₹0</b></div>
                <div class="pf-card"><span>Total gain</span><b id="pf-gain">₹0</b><small id="pf-gainp"></small></div>
                <div class="pf-card"><span>Insurance cover</span><b id="pf-cover">₹0</b><small id="pf-pols"></small></div>
              </div>
              <div class="pf-alloc" id="pf-alloc" hidden><div class="pf-bar" id="pf-bar"></div><div class="pf-legend" id="pf-legend"></div></div>
              <div class="pf-due" id="pf-due" hidden></div>
              <div class="pf-tabs" role="tablist" id="pf-tabs"></div>
              <div class="pf-list" id="pf-list"><p class="pf-empty">Nothing added yet. Tap <b>+ Add investment</b> to start with a mutual fund, FD, bond or insurance policy.</p></div>
              <p class="small-note">Values are estimates for your own tracking, not account statements. Mutual fund NAVs: published by <a href="https://www.amfiindia.com/net-asset-value" target="_blank" rel="noopener noreferrer">AMFI</a>, fetched from the free public service <a href="https://www.mfapi.in/" target="_blank" rel="noopener noreferrer">mfapi.in</a>. Check your CAS, bank and insurer statements for exact figures. <a href="/expert-call/">Book a free portfolio review</a>.</p>
              <div class="hp-modal" id="pf-modal" hidden role="dialog" aria-modal="true" aria-labelledby="pf-mt"><div class="hp-modal-box pf-box">
                <div class="hp-modal-head"><h3 id="pf-mt">Add investment</h3><button type="button" class="link-btn" data-close>Close ✕</button></div>
                <div class="pf-kinds" id="pf-kinds"><button type="button" data-k="mf" class="is-on">📈 Mutual fund</button><button type="button" data-k="fd">🏦 FD</button><button type="button" data-k="bond">📜 Bond</button><button type="button" data-k="policy">🛡️ Insurance</button><button type="button" data-k="other">💼 Other</button></div>
                <form id="pf-form" novalidate>
                  <div data-for="mf"><label>Search fund<input id="pf-q" placeholder="e.g. Parag Parikh Flexi Cap" autocomplete="off"></label><div class="pf-hits" id="pf-hits"></div><input type="hidden" name="code"></div>
                  <label data-for="mf fd bond policy other">Name<input name="name" maxlength="120" required></label>
                  <label data-for="fd policy">Bank / insurer<input name="provider" maxlength="80"></label>
                  <label data-for="policy">Policy type<select name="ptype"><option>Health</option><option>Term life</option><option>Life / endowment</option><option>ULIP</option><option>Motor</option><option>Other</option></select></label>
                  <div class="form-row"><label data-for="mf bond">Units<input name="units" type="number" min="0" step="any"></label><label data-for="mf bond other">Amount invested (₹)<input name="invested" type="number" min="0" step="any"></label></div>
                  <div class="form-row"><label data-for="fd">Deposit amount (₹)<input name="amount" type="number" min="0" step="any"></label><label data-for="fd">Interest rate (% p.a.)<input name="rate" type="number" min="0" max="50" step="0.01"></label></div>
                  <div class="form-row"><label data-for="fd">Start date<input name="start" type="date"></label><label data-for="fd bond">Maturity date<input name="maturity" type="date"></label></div>
                  <label data-for="fd">Interest<select name="payout"><option value="cumulative">Added to deposit (cumulative)</option><option value="payout">Paid out to me</option></select></label>
                  <div class="form-row"><label data-for="bond">Face value per unit (₹)<input name="face" type="number" min="0" step="any"></label><label data-for="bond">Coupon (% p.a.)<input name="coupon" type="number" min="0" max="50" step="0.01"></label></div>
                  <div class="form-row"><label data-for="policy">Sum assured / cover (₹)<input name="cover" type="number" min="0" step="any"></label><label data-for="policy">Yearly premium (₹)<input name="premium" type="number" min="0" step="any"></label></div>
                  <label data-for="policy">Next renewal / premium date<input name="renew" type="date"></label>
                  <label data-for="policy other">Current value (₹) <small>(fund or surrender value; optional for policies)</small><input name="value" type="number" min="0" step="any"></label>
                  <label data-for="mf fd bond policy other">Note (optional)<input name="note" maxlength="300"></label>
                  <p class="small-note" id="pf-msg" aria-live="polite"></p>
                  <button type="submit" class="btn btn-accent btn-block" id="pf-save">Save</button>
                </form>
              </div></div>
            </section>
            <div class="split split-top acct-grid">
              <form class="contact-form" id="acct-form" novalidate>
                <h3>Profile</h3>
                <label>Full name<input name="fullname" required autocomplete="name" /></label>
                <div class="form-row"><label>Mobile<input name="phone" type="tel" inputmode="numeric" maxlength="10" /></label><label>Email<input name="email" type="email" /></label></div>
                <label>City<input name="city" /></label>
                <label class="consent"><input type="checkbox" name="marketing" /> <span>Send me product updates and market insights</span></label>
                <button class="btn btn-accent" type="submit">Save Changes</button>
                <p class="small-note" id="acct-saved" aria-live="polite"></p>
              </form>
              <div>
                <h3>My enquiries</h3>
                <div class="table-wrap" style="margin-top:1rem"><table class="mk-table"><thead><tr><th>Date</th><th>Reference</th><th>Product</th><th>Status</th></tr></thead><tbody id="acct-enq"></tbody></table></div>
                <p class="small-note">Want your enquiries deleted? <a id="acct-erase" href="mailto:priteshkakani@outlook.com?subject=Delete%20my%20enquiries">Email a deletion request</a>. We confirm within 30 days, except records we must keep by law. See the <a href="/legal/data-retention/">retention policy</a>.</p>
                <div class="vault" id="claims">
                  <div class="acct-row"><h3>My claims</h3><a class="btn btn-accent btn-sm" href="/claims/new/">Request claim help</a></div>
                  <p class="small-note">Status of your insurance claim help requests. We update each step with a date and note.</p>
                  <div id="acct-claims"><p class="small-note">Loading…</p></div>
                </div>
                <div class="vault">
                  <h3>My reminders</h3>
                  <p class="small-note">Track insurance renewals, FD and bond maturities, loan EMIs and SIP reviews in one place. Items due within 30 days are highlighted.</p>
                  <form id="rem-form" class="rem-form" novalidate>
                    <select name="kind" aria-label="Type"><option>Insurance renewal</option><option>FD / bond maturity</option><option>Loan EMI / closure</option><option>SIP / portfolio review</option><option>Tax / KYC deadline</option><option>Other</option></select>
                    <input name="rtitle" placeholder="e.g. Family health policy" maxlength="100" aria-label="Title" required />
                    <input name="provider" placeholder="Insurer / bank / fund (optional)" maxlength="80" aria-label="Provider" />
                    <input name="amount" placeholder="Amount (optional)" maxlength="30" aria-label="Amount" />
                    <input name="due" type="date" aria-label="Due date" required />
                    <button class="btn btn-accent" type="submit">Add Reminder</button>
                  </form>
                  <p class="small-note" id="rem-msg" aria-live="polite"></p>
                  <ul class="rem-list" id="rem-list"></ul>
                </div>
                <div class="danger-zone">
                  <h3>Delete account</h3>
                  <p class="small-note">Removes your profile and sign-in. Enquiries already sent are kept for our records as required, and you can ask us to erase them.</p>
                  <button class="btn btn-ghost-dark" id="delete-ask" type="button">Delete My Account</button>
                  <div id="delete-confirm" hidden><p><b>Are you sure?</b> This cannot be undone.</p>
                    <button class="btn btn-danger" id="delete-yes" type="button">Yes, Delete</button> <button class="btn btn-ghost-dark" id="delete-cancel" type="button">Cancel</button>
                    <p class="small-note" id="delete-msg" aria-live="polite"></p></div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>
    </main>'''
    main = main.replace("    </main>", f'      <script src="/assets/portfolio.js?v={B._v("assets/portfolio.js")}" defer></script>\n    </main>', 1)
    _page("account/index.html", f"My Account | {B.SITE}", main, "account")


def _crm_script():
    return f'<script type="module" src="/assets/crm.js?v={B._v("assets/crm.js")}"></script>'


def admin_page():
    import json
    from data_fdrates import FD_RATES
    FD_DEFAULTS = json.dumps(FD_RATES, ensure_ascii=False).replace("</", "<\\/")
    T = lambda i, head, body: f'<div class="table-wrap"><table class="mk-table crm-table"><thead><tr>{"".join(f"<th>{h}</th>" for h in head)}</tr></thead><tbody id="{i}">{body}</tbody></table></div>'
    main = f'''    <main class="crm-main">
      <section class="section crm-sec">
        <div class="wrap crm-wrap">
          {UNCONFIGURED}
          <p id="crm-loading" data-needs-config>Checking access…</p>
          <div id="crm-denied" class="info-note" hidden>The account <b id="crm-denied-email"></b> does not have CRM access. Ask Pritesh to invite this Google account from the Team tab, then sign in again.
            <p><a class="btn btn-primary" href="/login/?next=/admin/">Sign in with another account</a></p></div>
          <div id="crm" hidden>
            <header class="crm-top"><div><h1>Kakani Wealth CRM</h1><p class="small-note" id="crm-who"></p></div>
              <div class="crm-row"><button type="button" class="btn btn-primary" id="crm-notify" hidden>Enable new-lead alerts</button><button type="button" class="btn btn-accent" id="crm-new-lead" data-need="founder manager exec">+ Add lead</button><button type="button" class="link-btn" id="crm-signout">Sign out</button></div></header>
            <nav class="crm-tabs" role="tablist">
              <button type="button" class="crm-tab is-on" data-panel="p-dash">Dashboard</button>
              <button type="button" class="crm-tab" data-panel="p-leads">Leads</button>
              <button type="button" class="crm-tab" data-panel="p-partners" data-need="founder manager viewer">Partners</button>
              <button type="button" class="crm-tab" data-panel="p-comms" data-need="founder manager viewer">Commissions</button>
              <button type="button" class="crm-tab" data-panel="p-products" data-need="founder">Products</button>
              <button type="button" class="crm-tab" data-panel="p-claims" data-need="founder manager exec viewer">Claims</button>
              <button type="button" class="crm-tab" data-panel="p-rates" data-need="founder manager">Rates</button>
              <button type="button" class="crm-tab" data-panel="p-bonds" data-need="founder manager">Bonds</button>
              <button type="button" class="crm-tab" data-panel="p-props" data-need="founder manager">Property</button>
              <button type="button" class="crm-tab" data-panel="p-team" data-need="founder">Team</button>
              <button type="button" class="crm-tab" data-panel="p-audit" data-need="founder manager">Audit log</button>
              <button type="button" class="crm-tab" data-panel="p-playbook">Playbook</button>
            </nav>

            <section class="crm-panel" id="p-dash">
              <h3 class="sub-h">Lead flow</h3><div id="crm-flow"></div>
              <h3 class="sub-h">Overall</h3>
              <div class="adm-stats crm-tiles" id="crm-tiles"></div>
              <div class="crm-cols">
                <div><h3 class="sub-h">Reminders</h3><div id="crm-reminders"></div><p class="small-note">The CRM runs in your browser on Firebase's free plan, so alerts appear while this page is open (enable new-lead alerts above). Check this list each morning.</p></div>
                <div><h3 class="sub-h">Leads by product</h3>{T("crm-by-product", ["Product", "Leads"], "")}
                  <h3 class="sub-h">Leads by city</h3>{T("crm-by-city", ["City", "Leads"], "")}</div>
              </div>
              <h3 class="sub-h">Salesperson performance</h3>{T("crm-by-person", ["Person", "Leads", "Contact rate", "Converted"], "")}
              <div data-need="founder manager viewer"><h3 class="sub-h">Leads by marketing source</h3>{T("crm-src", ["Source", "Leads", "Qualified", "Converted", "WhatsApp clicks (30d)"], "")}
                <p class="small-note">Share links with UTM tags so sources show here, e.g. kakaniwealth.com/?utm_source=instagram&amp;utm_medium=bio.</p>
                <h3 class="sub-h">Revenue by product (commission received, net of clawbacks)</h3>{T("crm-rev", ["Product", "Net received"], "")}</div>
              <div data-need="founder"><h3 class="sub-h">Marketing spend and operating expenses</h3>
                <form id="crm-finance-form" class="crm-inline"><input type="month" name="month" required><input type="number" name="spend" min="0" placeholder="Marketing spend ₹"><input type="number" name="opex" min="0" placeholder="Operating expenses ₹"><button class="btn btn-primary" type="submit">Save month</button></form>
                {T("crm-finance", ["Month", "Marketing spend", "Operating expenses"], "")}</div>
            </section>

            <section class="crm-panel" id="p-leads" hidden>
              <div class="adm-stages" id="crm-stages"></div>
              <div class="adm-bar crm-filters">
                <input id="f-q" type="search" placeholder="Search name, phone, reference…" />
                <select id="f-product"></select><select id="f-city"></select><select id="f-owner"></select><select id="f-src"></select>
                <span id="crm-count" class="small-note"></span>
                <button class="btn btn-primary" id="crm-csv" type="button">Export CSV</button>
              </div>
              {T("crm-body", ["Received", "Name", "Enquiry", "Source", "Stage", "Owner", "Follow-up"], "")}
            </section>

            <section class="crm-panel" id="p-partners" hidden>
              <div class="crm-row"><p class="small-note">Banks, NBFCs, housing finance companies, AMCs and platforms, insurers and intermediaries, OBPPs, stockbrokers and DPs, PFRDA POPs. Add a partner only after verifying its registration on the regulator's website. Payout terms here are confidential and never shown publicly.</p>
                <button type="button" class="btn btn-accent" id="crm-partner-new" data-need="founder manager">+ Add partner</button></div>
              {T("crm-partners", ["Partner", "Registration", "Agreement", "Permitted products", "Leads", ""], "")}
            </section>

            <section class="crm-panel" id="p-comms" hidden>
              <div class="crm-row"><p class="small-note">Record expected commission when a transaction completes, the amount actually received when paid, and clawbacks or reversals as separate entries.</p>
                <button type="button" class="btn btn-accent" id="crm-comm-new" data-need="founder manager">+ Record commission</button></div>
              {T("crm-comms", ["Date", "Type", "Product", "Partner", "Lead", "Amount", "Status", "Note", ""], "")}
            </section>

            <section class="crm-panel" id="p-products" hidden>
              <p class="small-note">Changes apply to every page of the website within 5 minutes, without a code change. Switch a product off immediately if a registration, agreement or approval lapses. Only enter a partner name you have verified.</p>
              <form id="crm-products-form">{T("crm-products", ["Product", "Status", "Partner (public)", "Disclosure text override"], "")}<button class="btn btn-accent" type="submit">Save product availability</button></form>
              <ul class="checks small-note"><li><b>Available now (ACTIVE):</b> our own verified registration.</li><li><b>Via partner (PARTNER_ENABLED):</b> verified agreement with an authorised partner and an approved customer journey.</li><li><b>Enquiry only:</b> collect interest; no solicitation, recommendation or transaction.</li><li><b>Coming soon:</b> education and interest registration only.</li></ul>
            </section>

            <section class="crm-panel" id="p-rates" hidden>
              <div class="crm-row"><p class="small-note">Deposit rates shown on /fixed-deposits/compare-fd-rates/. Take every rate from the issuer's own website or an official notification, paste that link as the source and set today's date as "checked". The site hides a rate and shows "Please verify with the issuer" once it is past its validity date or 45 days old. Every change is recorded in the audit log.</p>
                <div class="crm-row"><button type="button" class="btn btn-primary" id="crm-rate-import" data-need="founder manager">Load current website defaults</button><button type="button" class="btn btn-accent" id="crm-rate-new" data-need="founder manager">+ Add rate</button></div></div>
              {T("crm-rates", ["Issuer", "Category", "Tenure", "Regular", "Senior", "Source", "Checked", "Status", ""], "")}
              <script type="application/json" id="fd-defaults">{FD_DEFAULTS}</script>
            </section>

            <section class="crm-panel" id="p-claims" hidden>
              <div class="crm-row"><p class="small-note">Claim help requests from signed-in customers. Claim help is guidance only. Every status change you save, with its note, is visible to the customer in My Account. Never ask for or store medical records.</p>
                <select id="crm-claim-filter"><option value="">All open</option><option value="all">All, including closed</option><option>received</option><option>review</option><option>guidance</option><option>insurer</option><option>escalated</option><option>resolved</option><option>closed</option></select></div>
              {T("crm-claims", ["Received", "Ref", "Customer", "Insurer / policy", "Need", "Status", "Owner", ""], "")}
            </section>

            <section class="crm-panel" id="p-bonds" hidden>
              <div class="crm-row"><p class="small-note">Bond listings shown on /bonds/. Add a listing only from a SEBI-registered online bond platform or an exchange, with its name, link and the exact time you copied it. The website marks listings older than 3 days as "may have changed". Never enter a price or yield you have not seen on the source.</p>
                <button type="button" class="btn btn-accent" id="crm-bond-new">+ Add listing</button></div>
              {T("crm-bonds", ["Issuer", "Type", "Rating", "Coupon", "YTM", "Maturity", "Platform", "As of", "Status", ""], "")}
            </section>

            <section class="crm-panel" id="p-props" hidden>
              <div class="crm-row"><p class="small-note">Owner listings shown on /property/. Owners submit through /property/post/ and arrive as leads (form "property-post"). Call the owner, confirm ownership and details, then add the listing. The owner's name and number are never published. Do not list builder projects: Kakani Wealth is not a RERA agent.</p>
                <button type="button" class="btn btn-accent" id="crm-prop-new">+ Add listing</button></div>
              {T("crm-props", ["Listing", "Locality", "Price / rent", "Sq ft", "Owner lead", "Listed", "Status", ""], "")}
            </section>

            <section class="crm-panel" id="p-team" hidden>
              <form id="crm-invite-form" class="crm-inline"><input name="name" placeholder="Name" maxlength="80" required><input name="email" type="email" placeholder="Their Google account email" required>
                <select name="role"><option value="manager">Sales manager</option><option value="exec">Sales executive</option><option value="referrer">Referral partner</option><option value="viewer">Read-only reporting</option><option value="founder">Founder / super admin</option></select>
                <button class="btn btn-accent" type="submit">Invite</button></form>
              <p class="small-note">The person signs in at kakaniwealth.com/login with that Google account and opens /admin/ (staff) or /partner-portal/ (referral partners). Sales executives see only leads assigned to them.</p>
              {T("crm-team", ["Name", "Email", "Role", "Status", ""], "")}
            </section>

            <section class="crm-panel" id="p-audit" hidden>
              <p class="small-note">Every change to leads, partners, commissions, product availability and team permissions. Entries cannot be edited or deleted.</p>
              {T("crm-audit", ["When", "Who", "Action", "Record", "Detail"], "")}
            </section>

            <section class="crm-panel" id="p-playbook" hidden>
              <h3 class="sub-h">Operating playbook and sales scripts</h3>
              <form id="crm-playbook-form"><div id="crm-playbook"></div><button class="btn btn-accent" type="submit" data-need="founder manager">Save playbook</button></form>
              <h3 class="sub-h">Message templates</h3><p class="small-note">Open a lead and tap a template to send it on WhatsApp to that customer. Templates never include amounts or financial details.</p>
              <div id="crm-templates"></div>
            </section>
          </div>
          <aside class="crm-drawer" id="crm-drawer" hidden><div class="crm-drawer-in" id="crm-drawer-body"></div></aside>
          <div class="crm-modal" id="crm-modal" hidden><div class="crm-modal-in" id="crm-modal-body"></div></div>
          <p class="crm-toast" id="crm-toast" role="status" hidden></p>
        </div>
      </section>
    </main>
    {_crm_script()}'''
    _page("admin/index.html", f"CRM | {B.SITE}", main, "admin")


def portal_page():
    main = f'''    <main>
      <section class="page-hero page-hero-sm"><div class="wrap"><h1>Referral partner portal</h1><p class="hero-lede">Refer a customer who has agreed to be contacted, and track their status.</p></div></section>
      <section class="section">
        <div class="wrap narrow">
          {UNCONFIGURED}
          <p id="crm-loading" data-needs-config>Checking access…</p>
          <div id="crm-denied" class="info-note" hidden>The account <b id="crm-denied-email"></b> is not a referral partner. To apply, see <a href="/partner/">Partner with us</a>.</div>
          <div id="portal" hidden>
            <p>Signed in as <b id="portal-who"></b> · <button type="button" class="link-btn" id="portal-signout">Sign out</button></p>
            <form id="portal-form" class="contact-form">
              <h3>Refer a customer</h3>
              <label>Customer name<input name="name" required maxlength="100"></label>
              <div class="form-row"><label>Customer mobile<input name="phone" type="tel" required pattern="[+0-9 ]{{10,}}"></label><label>City<input name="city" required maxlength="60"></label></div>
              <label>Interested in<select name="product"><option>Mutual funds / SIP</option><option>PMS (₹50 lakh+)</option><option>Bonds / corporate FDs</option><option>Business loan (enquiry)</option><option>Home loan (enquiry)</option><option>Insurance (information)</option><option>Other</option></select></label>
              <label><span>Note <span class="opt">(optional)</span></span><input name="note" maxlength="300"></label>
              <label class="consent"><input type="checkbox" required> <span>The customer has agreed to be contacted by Kakani Wealth about this. I have not given any investment advice or collected money or documents. <a href="/legal/referral-partner-terms/">Referral terms</a></span></label>
              <button class="btn btn-accent" type="submit">Submit referral</button>
              <div id="portal-out" role="status"></div>
            </form>
            <h3 class="sub-h">Your referrals</h3>
            <div class="table-wrap"><table class="mk-table"><thead><tr><th>Date</th><th>Reference</th><th>Customer</th><th>Product</th><th>Status</th></tr></thead><tbody id="portal-list"></tbody></table></div>
          </div>
        </div>
      </section>
    </main>
    {_crm_script()}'''
    _page("partner-portal/index.html", f"Referral Partner Portal | {B.SITE}", main, "portal")


def build_all():
    login_page()
    account_page()
    admin_page()
    portal_page()
