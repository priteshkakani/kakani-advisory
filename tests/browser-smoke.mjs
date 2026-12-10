import { chromium } from "playwright";

const BASE = process.env.BASE_URL || "http://127.0.0.1:8000";
const routes = [
  "/", "/services/mutual-funds/", "/services/pms/", "/services/aif/", "/services/sif/",
  "/bonds/", "/fixed-deposits/", "/fixed-deposits/compare-fd-rates/",
  "/loans/", "/insurance/", "/credit-cards/", "/credit-score/",
  "/product-availability/", "/legal/", "/legal/privacy-policy/",
  "/legal/bond-distribution/", "/legal/loan-distribution/",
  "/legal/insurance-disclosure/", "/calculators/sip-calculator/",
  "/calculators/fd-calculator/", "/kakani-bot/", "/partner/",
  "/about/", "/expert-call/", "/service-requests/", "/login/", "/account/", "/admin/",
];

const browser = await chromium.launch({ headless: true });
const failures = [];
try {
  const context = await browser.newContext({ viewport: { width: 1440, height: 900 }, serviceWorkers: "block" });
  const page = await context.newPage();
  // Deterministic fake DB: validates the public form journey without writing synthetic
  // records to the live customer database. Firestore rules are tested separately.
  await page.route("**/assets/auth.js*", route => route.fulfill({
    contentType: "text/javascript",
    body: "window.kwDB = { saveLead: async (record) => ({ ok: true, id: record.leadId }) }; window.kwTrack = async () => {};",
  }));
  page.on("pageerror", error => failures.push("browser exception: " + error.message));

  for (const route of routes) {
    const response = await page.goto(BASE + route, { waitUntil: "domcontentloaded" });
    if (!response || response.status() >= 400) failures.push(route + " returned " + (response && response.status()));
    const title = await page.title();
    if (!title) failures.push(route + " has no document title");
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    if (overflow > 2) failures.push(route + " desktop horizontal overflow: " + overflow + "px");
  }

  await page.setViewportSize({ width: 390, height: 844 });
  for (const route of ["/", "/services/mutual-funds/", "/bonds/", "/fixed-deposits/", "/loans/", "/insurance/", "/product-availability/", "/legal/privacy-policy/"]) {
    await page.goto(BASE + route, { waitUntil: "domcontentloaded" });
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    if (overflow > 2) failures.push(route + " mobile horizontal overflow: " + overflow + "px");
  }

  await page.goto(BASE + "/", { waitUntil: "domcontentloaded" });
  const form = page.locator("#contact-form");
  if (await form.count()) {
    await form.locator('[name="name"]').fill("Synthetic QA Visitor");
    await form.locator('[name="phone"]').fill("+919876543210");
    await form.locator('[name="city"]').fill("QA City");
    await form.locator('[name="country"]').fill("India");
    const invalidWithoutConsent = await form.evaluate(el => !el.checkValidity());
    if (!invalidWithoutConsent) failures.push("contact form does not require consent");
    await form.locator('[name="consent"]').check();
    await form.locator('button[type="submit"]').click();
    await page.locator(".cf-ok").waitFor({ timeout: 10000 });
    const success = await page.locator(".cf-ok").innerText();
    if (!success.includes("Enquiry received") || !success.includes("KW-")) failures.push("successful enquiry confirmation/reference missing");
  } else {
    failures.push("homepage contact form not found");
  }

  await page.goto(BASE + "/product-availability/", { waitUntil: "domcontentloaded" });
  const availabilityText = await page.locator("body").innerText();
  if (!availabilityText.includes("Enquiry only")) failures.push("product availability page has no enquiry-only product status");
  await context.close();
} finally {
  await browser.close();
}
if (failures.length) {
  console.error(failures.join("\n"));
  process.exit(1);
}
console.log("Browser smoke QA passed: desktop/mobile routes, consent validation and synthetic lead confirmation.");
