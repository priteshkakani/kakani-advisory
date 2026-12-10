"""/review/ — sends customers to Kakani Wealth's Google review form.

Google's rules: ask every customer the same way (no "review gating" that filters out unhappy customers),
never offer anything in return, never write or edit reviews for customers.
The Google link is set in assets/firebase-config.js (window.KW_REVIEW_URL); until it exists the button stays hidden.
"""
import build as B
import market as M


def build_all():
    steps = [("Open the Google review form", "Tap the button below. It opens Kakani Wealth's Google Business Profile."),
             ("Sign in to Google", "Use any Google account. Your review shows under your Google name."),
             ("Give a star rating and describe your experience", "What we helped with, how clearly costs and risks were explained, and how quickly we responded.")]
    st = "".join(f'<li class="hiw-step"><span class="hiw-no">{i+1}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(steps))
    main = f'''    <main>
{M.hero("Reviews", "Review Kakani Wealth on Google", "If you have worked with us, an honest review on Google helps other investors decide. Positive or critical, every genuine review is welcome.", [("Review us", None)], "#write", "Write a review")}
      <section class="section" id="write">
        <div class="wrap narrow review-wrap">
          <div class="review-card">
            <h2>Share your experience</h2>
            <p class="lede">Please write about your own experience in your own words. It takes about two minutes.</p>
            <p><a class="btn btn-accent review-btn" id="review-google" href="#" target="_blank" rel="noopener" hidden>Write a review on Google</a></p>
            <p class="info-note" id="review-pending">Our Google Business Profile is being set up. This button will appear here as soon as it is live. Meanwhile, thank you for thinking of us.</p>
          </div>
          <ol class="hiw-grid">{st}</ol>
          <h3 class="sub-h">How we handle reviews</h3>
          <ul class="checks">
            <li>We ask every customer in the same way, whether or not they were happy with us.</li>
            <li>We never offer money, discounts, gifts or anything else for a review.</li>
            <li>We never write, edit or post reviews on anyone's behalf, and we do not ask family or staff to review us.</li>
            <li>We reply to reviews publicly and politely. We never disclose your investments, amounts or other personal details in a reply.</li>
            <li>Reviews describe service experience. They are not a recommendation of any product, and past experience does not indicate future investment returns.</li>
          </ul>
          <p class="small-note">Something went wrong and you want it fixed? You can review us and also raise it with us directly: see our <a href="/legal/grievance-redressal/">grievance process</a>. Please do not include account numbers, PAN, or investment amounts in a public review.</p>
        </div>
      </section>
{B.disclaimer()}
    </main>'''
    B.write("review/index.html", B.page(f"Review Kakani Wealth on Google | {B.SITE}", "Share an honest review of your experience with Kakani Wealth on Google. We ask every customer the same way and never offer anything for a review.", main))
