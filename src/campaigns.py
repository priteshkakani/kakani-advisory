"""Campaign landing pages for paid and social traffic (noindex, one goal each), the honest wealth-management page,
and the UTM conventions. No campaign is activated from here: these pages only exist for links you choose to run."""
import intents as I

def _c(base, **kw):
    d = dict(next(p for p in I.PAGES if p["slug"] == base)); d.update(kw); return d

REF_FIELD = '<label><span>Who referred you? <span class="opt">(optional)</span></span><input name="note" maxlength="60" autocomplete="off" placeholder="Friend or client name" /></label>'

CAMPAIGNS = [
  _c("start-a-sip", path="lp/google-sip", slug="lp-google-sip", title="Start a SIP with a Real Person to Help | Kakani Wealth",
     h1="Start your SIP this week, with a person to call", eyebrow="SIP · Free call back"),
  _c("explore-fixed-deposits", path="lp/google-fd", slug="lp-google-fd", title="Compare FD Options and Get Help Choosing | Kakani Wealth",
     h1="Compare fixed deposit options before you book", eyebrow="Fixed deposits · Free call back"),
  _c("start-a-sip", path="lp/social", slug="lp-social", title="Start Investing from ₹500 a Month | Kakani Wealth",
     h1="Start investing from ₹500 a month", eyebrow="Mutual funds · Talk to Pritesh",
     lede="Not sure where to start? Tell us your goal and Pritesh will call or WhatsApp you within one working day to explain SIPs in plain language. No fee, no obligation."),
  _c("understand-pms", path="lp/linkedin", slug="lp-linkedin", title="PMS and Mutual Funds for Larger Portfolios | Kakani Wealth",
     h1="Investing ₹50 lakh or more? Compare PMS and mutual funds first", eyebrow="For professionals and business owners", strong=True),
  _c("invest-lump-sum", path="lp/youtube", slug="lp-youtube", title="Have a Question From the Video? Ask Pritesh | Kakani Wealth",
     h1="Watched the video? Ask your question directly", eyebrow="From YouTube",
     lede="Leave your number and question. Pritesh replies on WhatsApp or by phone, usually within one working day. General information only; no recommendation without understanding your situation."),
  _c("start-a-sip", path="lp/refer", slug="lp-refer", title="Referred by a Friend? Get a Free Call | Kakani Wealth",
     h1="A friend sent you here? Welcome", eyebrow="Referral",
     lede="Friends and clients share this page when they think we can help. Tell us who referred you (optional) and Pritesh will call you back. There are no referral rewards or commissions for referring.",
     form_extra=REF_FIELD),
]

PARTNER_HTML = '''      <section class="section alt" id="partner-rules">
        <div class="wrap narrow">
          <div class="section-head center"><p class="eyebrow">For CAs, tax practitioners and DSAs</p><h2>How partnerships work, and what the rules allow</h2></div>
          <div class="ess-grid">
            <div class="ess-item"><h3>CAs and tax practitioners</h3><p>Refer clients who ask about mutual funds, FDs or bonds. AMFI rules do not allow a distributor to share mutual fund commission with anyone who is not AMFI-registered, so referrals are unpaid unless you hold your own ARN.</p></div>
            <div class="ess-item"><h3>DSAs and loan connectors</h3><p>Kakani Financial Services has no lender tie-ups yet. You can register interest on the <a href="/partners/loan-partner/">loan partner page</a>; we will contact you only once tie-ups are in place.</p></div>
            <div class="ess-item"><h3>Insurance</h3><p>We are not IRDAI-registered and cannot appoint POSPs. See the <a href="/partners/insurance-partner/">insurance partner page</a>.</p></div>
            <div class="ess-item ess-reg"><h3>What we never do</h3><p>No client data is shared without written consent, no fees are promised, and no product is pushed for a commission.</p></div>
          </div>
        </div>
      </section>
'''

PARTNER = _c("invest-lump-sum", path="lp/partners", slug="lp-partners", name="partnerships", strong=True, ess=None,
   title="Partner with Kakani Wealth: CAs, Tax Practitioners, DSAs | Kakani Wealth",
   h1="Work with us: CAs, tax practitioners and DSAs", eyebrow="Partnerships",
   lede="Your clients ask about SIPs, FDs and bonds. Refer them to a registered distributor who explains costs and risks plainly. Read how partnerships work and what the rules allow.",
   cta="Talk about a partnership", extra_html=PARTNER_HTML, pick="General Enquiry",
   faqs=[("Do you pay referral fees?", "Not for mutual funds unless you are AMFI-registered with your own ARN; sharing commission with unregistered persons is not permitted. Any arrangement would be in writing."), ("Will you contact my clients without permission?", "No. We call only people who have asked to be contacted."), ("Can I become a sub-broker?", "Mutual fund distribution needs your own NISM certification and AMFI registration; we can explain the steps.")])

WEALTH_HTML = '''      <section class="section alt">
        <div class="wrap narrow">
          <div class="section-head center"><p class="eyebrow">Plain answers</p><h2>Who does what in Indian wealth management</h2></div>
          <div class="table-wrap"><table class="mk-table"><thead><tr><th>Role</th><th>Registered with</th><th>What they can do</th></tr></thead><tbody>
          <tr><td>Mutual fund distributor (that's us)</td><td>AMFI (ARN)</td><td>Explain schemes and help you invest in regular plans; paid by the fund house</td></tr>
          <tr><td>PMS distributor (that's us)</td><td>APMI (APRN)</td><td>Introduce portfolio managers; paid by the manager, disclosed upfront</td></tr>
          <tr><td>Investment adviser (RIA)</td><td>SEBI</td><td>Give personalised advice for a fee paid by you; no commissions</td></tr>
          <tr><td>Portfolio manager</td><td>SEBI</td><td>Manage your money in your demat account under an agreement</td></tr>
          <tr><td>Private bank wealth desk</td><td>RBI / SEBI / AMFI</td><td>Bank products plus distribution, usually for large balances</td></tr>
          </tbody></table></div>
          <p class="small-note">Kakani Wealth is a distributor, not a SEBI-registered investment adviser or portfolio manager.</p>
        </div>
      </section>
'''

WEALTH = _c("invest-lump-sum", path="wealth-management-services", slug="wealth-management-services", name="wealth management", strong=True, ess=("mutual-funds", "wealth"),
   title="Wealth Management Services in India: What a Distributor Does",
   desc="Wealth management services in India explained: how mutual fund and PMS distributors, SEBI-registered advisers and portfolio managers differ, what they charge and how Kakani Wealth helps.",
   eyebrow="Wealth management", h1="Wealth management services in India, explained plainly",
   lede="Wealth management can mean very different services. Here is who does what, how each is paid, and the part Kakani Wealth plays: helping you invest in mutual funds, PMS, FDs and bonds as a registered distributor.",
   points=[("One contact", "Mutual funds, PMS, FDs and bonds in one conversation."), ("Registered", "AMFI ARN-373766 and APMI APRN10835."), ("Clear costs", "We show how we are paid before you invest."), ("Pan-India", "Calls and video meetings anywhere in India and for NRIs.")],
   extra_html=WEALTH_HTML, cta="Book a free call", pick="General Enquiry",
   faqs=[("What is the difference between a distributor and an adviser?", "A distributor is paid by product providers and helps you invest; a SEBI-registered investment adviser is paid only by you and gives personalised advice. Kakani Wealth is a distributor."), ("Is there a minimum portfolio size?", "No minimum to talk to us. Some products have their own minimums, such as ₹50 lakh for PMS."), ("Do you manage money on my behalf?", "No. Investments are made in your own name and accounts, with your approval for each transaction.")],
   related=["mutual-funds", "pms", "sip-investment"])

def build_all():
    for p in CAMPAIGNS + [PARTNER, WEALTH]:
        I.page(p)
