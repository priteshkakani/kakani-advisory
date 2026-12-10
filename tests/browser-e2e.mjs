import assert from "node:assert/strict";
import { chromium } from "playwright";

const base = "http://127.0.0.1:4173";
const browser = await chromium.launch({ headless: true });
const page = await browser.newPage();
page.setDefaultTimeout(20000);
const pageErrors = [];
page.on("pageerror", (error) => pageErrors.push(error.message));

// Point the production front-end code at the local Firestore emulator; no production data is touched.
await page.route("**/assets/firebase-config.js*", (route) => route.fulfill({
  status: 200,
  contentType: "application/javascript",
  body: `window.KW_FIREBASE = {
    apiKey: "demo-api-key",
    authDomain: "localhost",
    projectId: "demo-kakaniwealth",
    appId: "1:1:web:ci",
    useEmulators: true,
    emulators: { firestore: { host: "127.0.0.1", port: 8080 } }
  };
  window.KW_BOOKING = null;`,
}));
await page.route("https://fonts.googleapis.com/**", (route) => route.abort());
await page.route("https://fonts.gstatic.com/**", (route) => route.abort());

try {
  let response = await page.goto(base + "/", { waitUntil: "domcontentloaded" });
  assert.equal(response.status(), 200, "Homepage must load");
  assert(await page.locator("h1").first().isVisible(), "Homepage headline must be visible");

  response = await page.goto(base + "/bonds/", { waitUntil: "domcontentloaded" });
  assert.equal(response.status(), 200, "Bonds page must load");
  assert(await page.getByText("Enquiry only", { exact: true }).first().isVisible(), "Bonds must render enquiry-only status");

  response = await page.goto(base + "/fixed-deposits/", { waitUntil: "domcontentloaded" });
  assert.equal(response.status(), 200, "Fixed deposits page must load");
  assert(await page.getByText("Dated snapshot", { exact: false }).first().isVisible(), "FD page must show dated rate context");

  response = await page.goto(base + "/services/mutual-funds/", { waitUntil: "domcontentloaded" });
  assert.equal(response.status(), 200, "Mutual funds service page must load");
  const form = page.locator("form.lead-form").first();
  await page.waitForFunction(() => typeof window.kwSubmitLead === "function" && window.kwDB && typeof window.kwDB.saveLead === "function");

  await form.locator('[name="name"]').fill("Kakani CI Test");
  await form.locator('[name="phone"]').fill("9876500021");
  const city = form.locator('[name="city"]');
  if (await city.count()) await city.fill("CI Test");
  const consent = form.locator('[name="consent"]');
  assert.equal(await consent.count(), 1, "Enquiry form must include named consent control");

  // Calling the form handler without consent must be rejected before any Firestore write.
  await consent.uncheck();
  await page.evaluate(() => window.kwSubmitLead(document.querySelector("form.lead-form")));
  await form.locator(".cf-err").waitFor({ state: "visible" });
  assert((await form.locator(".cf-err").innerText()).includes("Please tick the consent box"), "Missing consent must be rejected");

  await consent.check();
  await form.locator('button[type="submit"]').click();
  await form.locator(".cf-ok").waitFor({ state: "visible" });
  const successText = await form.locator(".cf-ok").innerText();
  const leadId = successText.match(/KW-\d{6}-[A-Z0-9]{5}/)?.[0];
  assert(leadId, "Successful submission must return the saved lead reference");

  const stored = await fetch(`http://127.0.0.1:8080/v1/projects/demo-kakaniwealth/databases/(default)/documents/leads/${leadId}`, { headers: { Authorization: "Bearer owner" } });
  assert.equal(stored.status, 200, "Lead must exist in Firestore emulator after the form reports success");
  const body = await stored.json();
  assert.equal(body.fields.consent.booleanValue, true, "Persisted lead must include explicit consent");
  assert.equal(body.fields.stage.stringValue, "new", "New website lead must enter CRM as New");

  assert.deepEqual(pageErrors, [], "Browser pages should not raise uncaught JavaScript errors");
  console.log(`Browser E2E passed: pages loaded, missing consent rejected, lead ${leadId} saved and verified in Firestore emulator.`);
} finally {
  await browser.close();
}
