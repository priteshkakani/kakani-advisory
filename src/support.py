"""Support menu (Policybazaar style) and its pages under /support/."""
import build as B
import market as M
from products import CONSENT_HTML, HONEYPOT, FORM_NOTE

I = {  # simple line icons
 "track": '<path d="M7 3h8l4 4v14H7z"/><path d="M15 3v4h4M10 12h6M10 16h4"/>',
 "manage": '<circle cx="10" cy="8" r="4"/><path d="M3 21c0-4 3-6 7-6"/><circle cx="17" cy="17" r="3"/><path d="M17 12v2M17 20v2M12 17h2M20 17h2"/>',
 "claims": '<path d="M7 3h8l4 4v14H7z"/><path d="M10 12h6M10 16h3"/><path d="M14 18l2 2 4-4"/>',
 "prefs": '<path d="M4 10v4h3l6 4V6L7 10z"/><path d="M17 9a4 4 0 010 6M19 7a7 7 0 010 10"/>',
 "help": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 015 0c0 2-2.5 2-2.5 4M12 17h.01"/>',
 "verify": '<circle cx="12" cy="8" r="4"/><path d="M5 21c0-4 3-6 7-6s7 2 7 6"/><path d="M9 8l2 2 4-4"/>',
 "feedback": '<path d="M4 5h16v11H8l-4 4z"/><path d="M8 9h8M8 12h5"/>',
 "call": '<path d="M5 4h4l2 5-3 2a11 11 0 005 5l2-3 5 2v4a2 2 0 01-2 2A17 17 0 013 6a2 2 0 012-2z"/>',
 "chat": '<path d="M4 6h16v10H9l-5 4z"/><path d="M8 11h.01M12 11h.01M16 11h.01"/>',
 "more": '<path d="M14 4h6v16h-6"/><path d="M4 12h11M11 8l4 4-4 4"/>',
}
LEFT = [("track", "Track enquiry / request status", "/support/track/"), ("manage", "View / manage policies", "/support/manage-policies/"),
        ("claims", "Claims", "/claims/"), ("prefs", "Communication preferences", "/support/preferences/"), ("help", "Get help / Report an issue", "/support/report-issue/")]
RIGHT = [("verify", "Verify your distributor", "/support/verify-distributor/"), ("feedback", "Distributor feedback", "/support/feedback/"),
         ("call", "Get a call back", "/support/call-back/"), ("chat", "Chat with us", "/support/chat/"), ("more", "View more", "/support/")]


def icon(k):
    return f'<span class="sp-ic" aria-hidden="true"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{I[k]}</svg></span>'


def menu():
    col = lambda items: "".join(f'<a class="sp-item" href="{u}">{icon(k)}<span>{t}</span><b aria-hidden="true">›</b></a>' for k, t, u in items)
    return f'<div class="dd-menu sp-menu"><div class="sp-col">{col(LEFT)}</div><div class="sp-col sp-alt">{col(RIGHT)}</div></div>'


def form(kind, title, fields, button):
    return f'''<form class="lead-form contact-form sp-form" data-kind="{kind}" novalidate>
            <h3>{title}</h3>
            <div class="form-row"><label>Full name<input name="name" required autocomplete="name" maxlength="100"></label><label>Mobile<input name="phone" type="tel" inputmode="numeric" required autocomplete="tel" maxlength="13"></label></div>
            {fields}
            {HONEYPOT}{CONSENT_HTML}
            <button class="btn btn-accent" type="submit">{button}</button>
            {FORM_NOTE}
          </form>'''


def sel(name, label, opts):
    return f'<label>{label}<select name="{name}">' + "".join(f"<option>{o}</option>" for o in opts) + "</select></label>"


def page(slug, h1, lede, crumb, body, title, desc):
    main = f'''    <main>
{M.hero("Support", h1, lede, [("Support", "/support/"), (crumb, None)], "#sp-main", "Get started")}
      <section class="section" id="sp-main"><div class="wrap sp-grid">
        <div class="sp-body">{body}</div>
        <aside class="sp-side"><h3>Other help</h3>{"".join(f'<a class="sp-item" href="{u}">{icon(k)}<span>{t}</span><b aria-hidden="true">›</b></a>' for k, t, u in LEFT + RIGHT[:-1] if u != "/support/" + slug + "/")}</aside>
      </div></section>
{B.disclaimer()}
    </main>'''
    B.write(f"support/{slug}/index.html", B.page(title, desc, main))


def build_all():
    page("track", "Track your enquiry or request", "See the status of everything you've asked us for: enquiries, claim help and service requests.", "Track status",
         '''<div class="sp-cards">
            <a class="sp-card" href="/account/"><b>Signed in? See it all in My Account</b><span>Your enquiries with their status, claim help with every step dated, your portfolio and reminders.</span><em>Open My Account →</em></a>
            <a class="sp-card" href="/account/#claims"><b>Track claim help</b><span>Each claim request shows where it is: received, under review, with the insurer, settled.</span><em>View my claims →</em></a>
          </div>''' + form("status-request", "Not signed in? Ask for a status update", '<label>Your reference (optional)<input name="request" placeholder="e.g. KW-261216-ABCDE" maxlength="40"></label><input type="hidden" name="topic" value="Status request">', "Request status update") +
         '<p class="small-note">For payments and policy status with an insurer, bank or fund house, check their app or statement; we can help you read it. We never ask you to pay into a personal account.</p>',
         "Track Enquiry and Request Status | Kakani Wealth", "Track your Kakani Wealth enquiries, claim help requests and service requests, or ask for a status update.")
    page("manage-policies", "View and manage your policies", "Keep every policy in one place with renewal reminders, and get help with changes, nominees and renewals.", "Manage policies",
         '''<div class="sp-cards">
            <a class="sp-card" href="/account/#portfolio"><b>Add your policies to My portfolio</b><span>Health, term, life, motor: cover, premium and renewal date in one list. Renewals due in 60 days are flagged.</span><em>Open My portfolio →</em></a>
            <a class="sp-card" href="/insurance/renew-insurance-policy/"><b>Renew a policy</b><span>What to check before renewing, porting a health policy, and keeping your no-claim bonus.</span><em>Renewal guide →</em></a>
            <a class="sp-card" href="/insurance/compare-insurers/"><b>Compare insurers</b><span>Claim settlement ratios and complaints data for every insurer.</span><em>Compare →</em></a>
          </div>''' + form("policy-service", "Need help with a policy?", sel("request", "What do you need?", ["Renewal help", "Change nominee or address", "Add a family member", "Port my health policy", "Understand my policy", "Other"]) + '<label>Insurer and policy type<input name="note" maxlength="300" placeholder="e.g. Star Health family floater"></label><input type="hidden" name="topic" value="Policy service">', "Request help"),
         "View and Manage Insurance Policies | Kakani Wealth", "Track your insurance policies with renewal reminders and get help with renewals, nominee changes and porting.")
    page("preferences", "Communication preferences", "Choose how we contact you, and opt out of updates any time.", "Preferences",
         '''<div class="sp-cards"><a class="sp-card" href="/account/"><b>Signed in? Change it in My Account</b><span>Untick "Send me product updates and market insights" in your profile and save.</span><em>Open My Account →</em></a></div>''' +
         form("preferences", "Update how we contact you", sel("contact_pref", "Contact me by", ["WhatsApp", "Phone call", "Email", "SMS"]) + sel("request", "Marketing updates", ["Stop all marketing messages", "Keep sending me updates"]) + '<input type="hidden" name="topic" value="Communication preferences">', "Save my preference") +
         '<p class="small-note">Service messages about an enquiry or claim you asked for will still reach you. You can also reply STOP on WhatsApp. See our <a href="/legal/consent-policy/">consent policy</a>.</p>',
         "Communication Preferences | Kakani Wealth", "Choose how Kakani Wealth contacts you and opt out of marketing messages.")
    page("report-issue", "Get help or report an issue", "Tell us what went wrong. We reply within one working day; complaints are handled under our grievance policy.", "Report an issue",
         form("support-issue", "Describe the issue", sel("topic", "Topic", ["Enquiry not answered", "Problem with the website", "Mutual fund transaction or SIP", "Insurance or claim help", "Data or privacy request", "Complaint about our service", "Other"]) + '<label>What happened?<textarea name="note" rows="4" maxlength="500" required></textarea></label>', "Submit") +
         '<div class="sp-esc"><b>Not resolved?</b> See <a href="/legal/grievance-redressal/">grievance redressal</a>. For mutual funds you can also use <a href="https://scores.sebi.gov.in" target="_blank" rel="noopener">SEBI SCORES</a> and <a href="https://smartodr.in" target="_blank" rel="noopener">SMART ODR</a>; for insurance, <a href="https://bimabharosa.irdai.gov.in" target="_blank" rel="noopener">IRDAI Bima Bharosa</a>.</div>',
         "Get Help or Report an Issue | Kakani Wealth Support", "Report a problem or raise a complaint with Kakani Wealth, with escalation to SEBI SCORES, SMART ODR and IRDAI Bima Bharosa.")
    page("verify-distributor", "Verify your distributor", "Check our registrations yourself before you invest. Fraudsters often pose as advisers.", "Verify distributor",
         '''<div class="sp-verify">
            <div><span>AMFI ARN</span><b>ARN-373766</b><small>EUIN E717134 · Pritesh Kakani</small><a href="https://www.amfiindia.com/locate-distributor" target="_blank" rel="noopener">Verify on AMFI →</a></div>
            <div><span>APMI PMS distributor</span><b>APRN10835</b><small>Portfolio Management Services</small><a href="https://www.apmiindia.org" target="_blank" rel="noopener">Verify on APMI →</a></div>
          </div>
          <h3>How to check</h3><ol><li>Open the AMFI "Locate distributor" page and search ARN-373766. The name should read Pritesh Kakani.</li><li>Check the ARN is valid on today's date.</li><li>Match the EUIN on your transaction slip or confirmation with E717134.</li></ol>
          <div class="sp-esc"><b>Stay safe.</b> Kakani Wealth is a mutual fund distributor, not a SEBI-registered investment adviser. Money for any investment is paid only to the fund house, insurer, bank or platform, never to a personal account. We never ask for OTPs, passwords or card numbers. Suspect fraud? <a href="/support/report-issue/">Report it</a>.</div>''',
         "Verify Your Distributor: ARN-373766, APRN10835 | Kakani Wealth", "Verify Kakani Wealth's AMFI ARN-373766 (EUIN E717134) and APMI APRN10835 registrations before investing.")
    page("feedback", "Distributor feedback", "How did we do? Your feedback, good or bad, helps us serve you better.", "Feedback",
         form("feedback", "Share your feedback", sel("request", "Overall experience", ["Excellent", "Good", "Average", "Poor"]) + sel("topic", "About", ["Mutual funds / SIP", "Insurance", "Claim help", "Loans or cards", "Bonds / FDs", "Website", "Other"]) + '<label>Your feedback<textarea name="note" rows="4" maxlength="500"></textarea></label>', "Send feedback") +
         '<p class="small-note">We read every message. We don’t publish feedback as reviews without your written permission.</p>',
         "Feedback | Kakani Wealth", "Share feedback on Kakani Wealth's service.")
    page("call-back", "Get a call back", "Pick a time and topic; Pritesh or the team will call you.", "Call back",
         form("callback", "Request a call back", sel("topic", "Topic", ["Mutual funds / SIP", "Health or term insurance", "Claim help", "Loans and cards", "Bonds and FDs", "PMS", "Other"]) +
              '<div class="form-row">' + sel("slot", "Preferred time", ["10 am – 12 pm", "12 pm – 2 pm", "2 pm – 5 pm", "5 pm – 7 pm"]) + sel("language", "Language", ["English", "Hindi", "Marathi"]) + "</div>", "Request call back"),
         "Get a Call Back | Kakani Wealth", "Request a call back from Kakani Wealth about mutual funds, insurance, claims, loans, bonds or FDs.")
    page("chat", "Chat with us", "Quick answers on WhatsApp or from Kakani Bot, any time.", "Chat",
         f'''<div class="sp-cards">
            <a class="sp-card" href="{B.WA}" target="_blank" rel="noopener noreferrer"><b>💬 WhatsApp +91 86183 02179</b><span>Message Pritesh directly. Replies in working hours, usually the same day.</span><em>Open WhatsApp →</em></a>
            <button type="button" class="sp-card" onclick="var b=document.querySelector('.kb-fab,[data-kb-open]'); if(b) b.click();"><b>🤖 Ask Kakani Bot</b><span>Instant answers on products, calculators and how things work.</span><em>Start chat →</em></button>
            <a class="sp-card" href="tel:+918618302179"><b>📞 Call +91 86183 02179</b><span>Monday to Saturday, 10 am to 7 pm.</span><em>Call now →</em></a>
          </div>
          <p class="small-note">Please don’t share OTPs, passwords, PAN, Aadhaar or card numbers in chat.</p>''',
         "Chat With Us: WhatsApp and Kakani Bot | Kakani Wealth", "Chat with Kakani Wealth on WhatsApp or ask Kakani Bot for instant answers.")


def enhance(rel, html):
    if rel != "support/index.html" or 'id="sp-hub"' in html:
        return html
    tile = lambda items: "".join(f'<a class="sp-item" href="{u}">{icon(k)}<span>{t}</span><b aria-hidden="true">›</b></a>' for k, t, u in items if u != "/support/")
    blk = f'<section class="section" id="sp-hub"><div class="wrap"><div class="ms-head"><h2>How can we help?</h2></div><div class="sp-hubgrid"><div class="sp-col">{tile(LEFT)}</div><div class="sp-col sp-alt">{tile(RIGHT)}</div></div></div></section>'
    i = html.find("<main"); j = html.find("</section>", i) + len("</section>")
    return html[:j] + "\n" + blk + html[j:]
