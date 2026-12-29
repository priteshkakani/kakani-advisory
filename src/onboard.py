"""'Open your investment account' (Scripbox-style onboarding checklist), added 29 Dec 2026.
Data flow: sign in -> 7-step checklist -> requests go to the CRM as leads -> Pritesh registers the investor on
NSE MF Invest with name, email and mobile only -> NSE/CAMS email the investor a link where PAN, KYC, FATCA,
bank and nominee are entered -> investor ticks steps done. Our site never asks for or stores PAN, Aadhaar or bank details."""
import html as H
import build as B

STEPS = [
 ("pan", "PAN details", "Check your KYC status with your PAN",
  "Most people are already KYC-registered through a bank, demat or earlier fund investment. Check your status for free on a KYC registration agency (KRA) website. Enter your PAN there, never on our site.",
  [("Check on CVL KRA", "https://www.cvlkra.com/"), ("Check on CAMS KRA", "https://camskra.com/")], None),
 ("kyc", "KYC details", "Complete free e-KYC if you are not registered",
  "If your status is not 'KYC Registered' or 'Validated', we send you a CAMS e-KYC link by email. You complete it with PAN, Aadhaar OTP and a short selfie or video on the CAMS page. KYC is free.",
  [], "Send me my free KYC link"),
 ("basic", "Basic details", "Name, date of birth, occupation, address",
  "Entered by you on the NSE MF Invest registration page that we email you. One email covers this step and the next three.",
  [], "Send me my account-opening link"),
 ("tax", "Tax details", "FATCA, tax residency and political exposure declaration",
  "A short declaration on the same NSE MF Invest page: country of tax residence, income range and whether you are a politically exposed person.",
  [], "Send me my account-opening link"),
 ("bank", "Bank account details", "Add the bank account for investments and redemptions",
  "Added and verified on the NSE MF Invest page (penny-drop or cancelled cheque). Redemptions are paid only to this account. We never see your bank login or card details.",
  [], "Send me my account-opening link"),
 ("nominee", "Nominee details", "Add a nominee or opt out",
  "SEBI requires every account to add a nominee or formally opt out. You do this on the same NSE MF Invest page.",
  [], "Send me my account-opening link"),
 ("invest", "Start investing", "Set up your first SIP or lump sum",
  "Once NSE confirms your account (usually 1 to 3 working days), we send you the scheme and SIP mandate link to approve. Choose a plan first, or book a call.",
  [("Goal-based plans", "/investment-plans/"), ("Start a SIP", "/start-a-sip/"), ("Talk to Pritesh", "/expert-call/")], None),
]


def build_all():
    rows = []
    for i, (k, t, sub, body, links, ask) in enumerate(STEPS, 1):
        lk = "".join(f'<a class="btn btn-ghost btn-sm" href="{h}"{" target=\"_blank\" rel=\"noopener noreferrer\"" if h.startswith("http") else ""}>{n}</a>' for n, h in links)
        rq = f'<button type="button" class="btn btn-accent btn-sm oa-ask" data-ask="{H.escape(ask)}">{ask}</button>' if ask else ""
        rows.append(f'''<li class="oa-step" data-step="{k}">
          <button type="button" class="oa-head" aria-expanded="false"><span class="oa-no">{i}</span><span class="oa-t"><b>{t}</b><span>{sub}</span></span><span class="oa-st" aria-label="Status">To do</span></button>
          <div class="oa-body" hidden><p>{body}</p><div class="oa-acts">{lk}{rq}<button type="button" class="btn btn-ghost btn-sm oa-done">I've done this</button></div></div>
        </li>''')
    main = f'''    <main data-product="open-account">
      <section class="page-hero"><div class="wrap">
        <p class="crumbs"><a href="/">Home</a> / Open your investment account</p><p class="eyebrow eyebrow-light">Free · Paperless · About 10 minutes</p>
        <h1>Open your investment account</h1>
        <p class="hero-lede">Invest in mutual funds through Kakani Wealth (AMFI-registered distributor ARN-373766). Your account is opened on NSE MF Invest, the National Stock Exchange's mutual fund platform. KYC and account opening are free.</p>
      </div></section>
      <section class="section"><div class="wrap oa-wrap">
        <div class="oa-left">
          <h2>How it works</h2>
          <ol class="oa-how"><li>Sign in to save your progress.</li><li>Check your KYC status with your PAN on a KRA website.</li><li>Ask for your links. We register you on NSE MF Invest with only your name, email and mobile.</li><li>NSE and CAMS email you secure links. You enter PAN, bank and nominee details there.</li><li>Tick each step here. We confirm once your account is active and help you start your first SIP.</li></ol>
          <p class="oa-safe"><b>Your data is safe.</b> We never ask for PAN, Aadhaar, bank account numbers, OTPs or passwords on this website. If anyone asks for an OTP on our behalf, do not share it.</p>
        </div>
        <div class="oa-right">
          <div class="oa-gate" id="oa-gate"><p>Sign in to start and save your progress.</p><a class="btn btn-accent" href="/login/?next=/open-account/">Sign in or create account</a></div>
          <div class="oa-app" id="oa-app" hidden>
            <div class="oa-top"><span id="oa-count">0 of {len(STEPS)} done</span><div class="fp-progress"><i id="oa-bar"></i></div></div>
            <ol class="oa-list">{"".join(rows)}</ol>
            <form class="contact-form oa-req" id="oa-req" data-pkey="account-opening" data-kind="open-account" hidden novalidate>
              <h3>Where should we send your links?</h3>
              <p class="oa-small">We use these only to register you on NSE MF Invest and to contact you about this request.</p>
              <label>Full name (as on PAN)<input name="name" required maxlength="100" autocomplete="name" /></label>
              <label>Mobile<input name="phone" required inputmode="tel" autocomplete="tel" placeholder="10-digit mobile" /></label>
              <label>Email (links are sent here)<input name="email" type="email" required autocomplete="email" /></label>
              <input type="hidden" name="product" value="Account opening" /><input type="hidden" name="note" value="" />
              <label class="kw-hp" aria-hidden="true">Leave this empty<input name="website" tabindex="-1" autocomplete="off" /></label>
              <label class="consent"><input type="checkbox" name="consent" required /> <span>I agree to be contacted by Kakani Financial Services by call, WhatsApp, SMS or email about opening my account, and to my name, email and mobile being shared with NSE for registration. <a href="/legal/consent-policy/">Consent policy</a></span></label>
              <div class="oa-acts"><button type="submit" class="btn btn-accent">Send my links</button><button type="button" class="btn btn-ghost oa-cancel">Cancel</button></div>
            </form>
          </div>
        </div>
      </div></section>
      <section class="section section-alt"><div class="wrap narrow">
        <h2>Questions</h2>
        <details><summary>Do I pay anything?</summary><p>No. KYC, account opening and our service are free to you. As a distributor we receive commission from fund houses on regular plans, disclosed in our <a href="/commission-disclosure/">commission disclosure</a>.</p></details>
        <details><summary>Why don't you take my PAN here?</summary><p>PAN, Aadhaar and bank details should be entered only on regulated platforms (KRAs, NSE, CAMS) that are built and audited for it. Our website keeps only your name, contact details and which steps you have ticked.</p></details>
        <details><summary>How long does it take?</summary><p>About 10 minutes of your time. NSE usually activates the account in 1 to 3 working days after the details and bank are verified.</p></details>
        <details><summary>I already invest through another app. Do I need this?</summary><p>Only if you want to invest through us. Your existing investments stay where they are; you can also get a free <a href="/portfolio-review/">portfolio review</a>.</p></details>
      </div></section>
{B.disclaimer(H.escape("Mutual fund investments are subject to market risks; read all scheme-related documents carefully. Kakani Financial Services is an AMFI-registered mutual fund distributor (ARN-373766), not a SEBI-registered investment adviser."))}
    </main>
    <script src="/assets/onboard.js" defer></script>'''
    B.write("open-account/index.html", B.page("Open Your Investment Account Free: Paperless KYC and Mutual Fund Account | Kakani Wealth",
        "Open your mutual fund investment account in 10 minutes: free KYC check, NSE MF Invest registration, bank and nominee. We never ask for PAN or bank details on our site.", main))
