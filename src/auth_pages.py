"""Sign-in, account and admin pages (Firebase-backed; see AUTH_SETUP.md)."""
import build as B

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
            <p class="hero-lede">Your Complete Financial Marketplace. Compare. Choose. Grow.</p>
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
                <p class="auth-sub">Use your mobile number or Google account.</p>
                <form id="phone-form" novalidate>
                  <label for="phone">Mobile number</label>
                  <div class="phone-input"><span>+91</span><input id="phone" type="tel" inputmode="numeric" autocomplete="tel-national" maxlength="10" placeholder="10-digit mobile number" required /></div>
                  <label class="consent"><input type="checkbox" id="terms" checked /> <span>I agree to the <a href="/#terms">Terms of Use</a> and <a href="/#privacy">Privacy Policy</a>, and to be contacted about my account and enquiries.</span></label>
                  <button class="btn btn-accent auth-btn" id="send-otp" type="submit">Send OTP</button>
                </form>
                <div class="auth-or"><span>or</span></div>
                <button class="btn auth-google" id="google-btn" type="button">{GOOGLE_SVG}<span>Continue with Google</span></button>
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
                <div class="table-wrap" style="margin-top:1rem"><table class="mk-table"><thead><tr><th>Date</th><th>Product</th><th>Details</th><th>Page</th></tr></thead><tbody id="acct-enq"></tbody></table></div>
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
    _page("account/index.html", f"My Account | {B.SITE}", main, "account")


def admin_page():
    main = f'''    <main>
      <section class="page-hero page-hero-sm">
        <div class="wrap"><h1>Leads &amp; pipeline</h1><p class="hero-lede">Every enquiry from kakaniwealth.com, with stages, owners, follow-ups and sources.</p></div>
      </section>
      <section class="section">
        <div class="wrap">
          {UNCONFIGURED}
          <p id="adm-loading" data-needs-config>Checking access…</p>
          <div id="adm-denied" class="info-note" hidden>This account is not an admin. To grant access, add this user ID to <code>firestore.rules</code> and publish the rules: <code id="adm-uid"></code></div>
          <div id="adm" hidden>
            <div class="adm-stats"><div><span>Total enquiries</span><b id="adm-total"></b></div><div><span>Last 7 days</span><b id="adm-week"></b></div><div><span>Open pipeline</span><b id="adm-open"></b></div><div><span>Converted</span><b id="adm-conv"></b></div><div><span>Follow-ups due</span><b id="adm-due"></b></div><div><span>WhatsApp clicks (30d)</span><b id="adm-wa"></b></div><div><span>Registered users</span><b id="adm-users"></b></div></div>
            <div class="adm-stages" id="adm-stages"></div>
            <div class="adm-bar">
              <input id="adm-search" type="search" placeholder="Search name, phone, product…" />
              <select id="adm-kind"><option value="">All forms</option><option value="invest">Investments</option><option value="loan">Loans</option><option value="card">Credit cards</option>
                <option value="insurance">Insurance</option><option value="score">Credit score</option><option value="plan">Goal-based investing</option><option value="call">Call requests</option><option value="partner">Partners</option><option value="bot">Kakani Bot</option><option value="contact">Contact</option></select>
              <span id="adm-count" class="small-note"></span><span id="adm-saved" class="small-note adm-saved"></span>
              <button class="btn btn-accent" id="adm-csv" type="button">Download CSV</button>
              <button class="btn btn-primary" id="adm-signout" type="button">Sign Out</button>
            </div>
            <div class="table-wrap"><table class="mk-table adm-table"><thead><tr><th>Date</th><th>Name</th><th>Contact</th><th>Enquiry</th><th>Source</th><th>Stage</th><th>Follow-up</th><th>Owner</th><th>Notes</th></tr></thead><tbody id="adm-body"></tbody></table></div>
            <h3 class="sub-h">Lead sources</h3>
            <div class="table-wrap"><table class="mk-table"><thead><tr><th>Source</th><th>Enquiries</th><th>Converted</th><th>WhatsApp clicks (30d)</th></tr></thead><tbody id="adm-src"></tbody></table></div>
            <p class="small-note">Tip: share links with UTM tags so sources show up here, e.g. kakaniwealth.com/?utm_source=instagram&amp;utm_medium=bio.</p>
          </div>
        </div>
      </section>
    </main>'''
    _page("admin/index.html", f"Admin | {B.SITE}", main, "admin")


def build_all():
    login_page()
    account_page()
    admin_page()
