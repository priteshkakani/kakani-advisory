# Publishing Kakani Wealth on Google Play and the App Store

The website is already an installable app (PWA): `manifest.webmanifest`, `sw.js`, icons in `assets/icons/`, install page at `/app/`.
The store apps wrap that same site, so every website update reaches the apps automatically.

## What you need (one-time)

| | Google Play | Apple App Store |
|---|---|---|
| Account | Google Play Console, one-time USD 25 | Apple Developer Program, USD 99 / year |
| Account type | Personal works; an Organization account (needs D-U-N-S number) avoids the personal-account testing rule | Organization account recommended for finance apps (needs D-U-N-S) |
| Machine | Any PC with Node.js + JDK 17 (Bubblewrap downloads the Android SDK) | A Mac with Xcode |
| Review time | Usually 1–7 days | Usually 1–3 days |

## Android (Trusted Web Activity, about 1 hour)

1. `npm i -g @bubblewrap/cli`
2. In `mobile/android/`: `bubblewrap init --manifest https://kakaniwealth.com/manifest.webmanifest` (or reuse `twa-manifest.json` here), then `bubblewrap build`.
   This creates `app-release-bundle.aab` and a signing keystore. **Back up the keystore and passwords.**
3. Play Console → Create app → upload the `.aab` to **Internal testing**, then a **Closed test**.
   New *personal* developer accounts must run a closed test with at least 12 testers for 14 days before production access.
4. Play Console → App integrity → copy the **SHA-256** app-signing fingerprint into `mobile/android/assetlinks.template.json`,
   save it as `.well-known/assetlinks.json` at the repo root, and push. This removes the browser address bar in the app.
5. Complete the store listing: Financial features declaration, Data safety form (name, phone, email, city collected for enquiries), privacy policy URL `https://kakaniwealth.com/#privacy`, screenshots.
6. Once live, set `PLAY_URL` in `src/build.py`, run `python3 src/build.py` and push. A "Get it on Google Play" badge appears on `/app/`.

## iPhone (Capacitor, needs a Mac)

1. In `mobile/ios/`: `npm install`, `npm run prepare-www`, `npm run ios` (opens Xcode).
2. Set the signing team, bundle ID `com.kakaniwealth.app`, app icon (use `assets/icons/icon-512.png` scaled to 1024×1024), then Product → Archive → Distribute.
3. App Store Connect: create the app, privacy "nutrition label", review notes.
4. **Review risks to plan for:**
   - Guideline 4.2 (minimum functionality): Apple rejects apps that are just a website. Add native value, such as push notifications for renewal and maturity reminders (the push-notifications plugin is included) and offline calculators.
   - Guideline 3.2.1: apps for investing or money management may need to be submitted by the regulated entity. Submit under the Kakani Financial Services organization account and cite ARN-373766 / APRN10835 in the review notes.
5. Once live, set `APPSTORE_URL` in `src/build.py`, rebuild and push.

## Updating

Website changes appear in both apps automatically. Bump `VERSION` in `sw.js` when CSS or JS changes so installed apps fetch fresh files.
Only store-listing changes (icon, name, permissions) need a new app build.
