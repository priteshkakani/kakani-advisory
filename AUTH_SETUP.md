# Sign-in and database setup (Firebase)

The site is static (GitHub Pages), so sign-in and storage run on **Google Firebase**:

| Feature | Firebase service |
|---|---|
| Login with Google | Firebase Authentication – Google provider |
| Login with mobile OTP | Firebase Authentication – Phone provider (Google sends the SMS; no DLT setup needed) |
| User profiles | Firestore `users/{uid}` |
| Enquiries from every form | Firestore `leads/{id}` |
| Leads dashboard | `/admin/` (only your account can read leads) |

Until `assets/firebase-config.js` is filled in, the site works exactly as before: the **Sign In** button stays hidden, and `/login/` shows "being set up".

## One-time setup (about 20 minutes)

1. **Create the project**: go to https://console.firebase.google.com, choose **Add project**, name it `kakani-wealth` and skip Google Analytics.
2. **Upgrade to the Blaze (pay-as-you-go) plan**: Firebase requires billing for SMS (phone OTP). Set a budget alert (for example ₹500/month) under Google Cloud Billing. Firestore and Google sign-in stay within the free quota for a site of this size.
3. **Turn on sign-in methods**: go to *Build → Authentication → Get started → Sign-in method*.
   - Enable **Google** and set the support email.
   - Enable **Phone**. Optionally add a test number (for example `+91 9999999999` with code `123456`) for free testing.
   - Under *Settings → SMS region policy*, allow only **India** to block SMS fraud from abroad.
4. **Authorise your domain**: go to *Authentication → Settings → Authorized domains* and add `kakaniwealth.com` and `www.kakaniwealth.com`.
5. **Create the database**: go to *Build → Firestore Database → Create database*, choose *Production mode* and the location `asia-south1 (Mumbai)`.
6. **Publish the rules**: open *Firestore → Rules*, paste the contents of `firestore.rules` and click **Publish**.
7. **Register the web app**: go to *Project settings → General → Your apps → Web (</>)*, name it `website` and copy the `firebaseConfig` object.
8. **Paste the config**: put that object into `assets/firebase-config.js` as `window.KW_FIREBASE = { ... }`, then commit and push. (These keys are meant to be public; the Firestore rules protect the data.)
9. **Make yourself admin**: visit https://kakaniwealth.com/admin/, sign in, copy the user ID shown, replace `REPLACE_WITH_ADMIN_UID` in `firestore.rules` and publish the rules again. Then reload `/admin/`.

## Recommended hardening

- **App Check (reCAPTCHA Enterprise)**: stops bots from writing fake leads. Enable it under *Build → App Check* and enforce it for Firestore.
- **Budget alerts** on the Blaze plan.
- If a page shows "unauthorised domain", check step 4.

## Data stored

- `users/{uid}`: name, email, phone, city, marketing consent, providers, timestamps
- `leads/{id}`: form fields (name, phone, email, city, product, amount, etc.), page, form type, uid (if signed in), timestamp

Users can edit or delete their profile from **My Account**. Download all leads as a CSV from **/admin/**.

## CRM pipeline (admin dashboard)

Once Firebase is configured and the rules above are published, open https://kakaniwealth.com/admin/ and sign in with your admin account.

- Every enquiry (website forms, quote box, Kakani Bot) is saved with stage "New" plus its source: utm_source / medium / campaign, referring site, landing page and channel (form or bot).
- Change the **Stage** (New → Contacted → Meeting booked → KYC / docs pending → Converted / Not interested), set a **Follow-up** date, an **Owner** and **Notes**. Changes save instantly.
- **Follow-ups due** shows overdue and today's follow-ups (highlighted). The 📅 icon adds the follow-up to Google Calendar so you get a phone reminder.
- **Lead sources** shows enquiries, conversions and WhatsApp-button clicks (last 30 days) per source.
- Tag every link you share so sources are tracked, e.g. `https://kakaniwealth.com/?utm_source=instagram&utm_medium=bio`, `?utm_source=linkedin&utm_medium=post`, `?utm_source=whatsapp&utm_medium=status`.

## Appointment booking (Google Calendar)

1. In Google Calendar on a computer: **Create → Appointment schedule**. Title "Call with Pritesh Kakani", 20 minutes, your available hours, add Google Meet, and booking form fields (name, email, mobile).
2. Save, then **Share → Booking page** and copy the link (starts with `https://calendar.app.google/` or `https://calendar.google.com/calendar/appointments/schedules/...`).
3. Paste it into `assets/firebase-config.js` as `window.KW_BOOKING = "...";` (or send it to Claude). The /expert-call/ page then shows your live calendar; the WhatsApp request form stays below as an alternative.
