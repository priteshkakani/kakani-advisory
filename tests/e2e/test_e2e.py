"""Browser tests with a simulated Firebase (no real data touched). Needs: pip install playwright && playwright install chromium.
Run from repo root after building: python3 tests/e2e/test_e2e.py"""
import asyncio, functools, http.server, json, os, sys, threading
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FS = open(os.path.join(ROOT, "tests/e2e/fakefs.js")).read()
OWNER = "mlWrkruqWTdJG5NnkAsHwpdRCvH3"
FAILS, PASSES = [], []


def ok(cond, name):
    (PASSES if cond else FAILS).append(name)
    print(("PASS " if cond else "FAIL ") + name)


def serve():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8799), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return "http://127.0.0.1:8799"


def auth_js(uid, email):
    user = "null" if uid is None else json.dumps({"uid": uid, "displayName": "Test", "email": email, "providerData": []})
    return ("export function getAuth(){return {}} export function onAuthStateChanged(a,cb){setTimeout(()=>cb(%s),10)}"
            " export async function signOut(){} export class GoogleAuthProvider{} export class RecaptchaVerifier{} export async function signInWithPopup(){}"
            " export async function signInWithRedirect(){} export async function getRedirectResult(){} export async function signInWithPhoneNumber(){} export async function deleteUser(){}") % user


async def ctx_for(browser, uid=None, email="", seed="", width=1280, analytics=None):
    ctx = await browser.new_context(service_workers="block", viewport={"width": width, "height": 900})

    async def fb(route):
        u = route.request.url
        body = "export function initializeApp(c){return {c}}" if "firebase-app" in u else auth_js(uid, email) if "firebase-auth" in u else FS
        await route.fulfill(status=200, content_type="application/javascript", body=body)
    await ctx.route("https://www.gstatic.com/firebasejs/**", fb)
    await ctx.route("**/calendar.google.com/**", lambda r: r.fulfill(status=200, body=""))
    await ctx.route("**/googletagmanager.com/**", lambda r: r.fulfill(status=200, content_type="application/javascript", body=""))
    await ctx.route("**/assets/firebase-config.js*", lambda r: r.fulfill(status=200, content_type="application/javascript", body="window.KW_FIREBASE={apiKey:'x',projectId:'p'};window.KW_BOOKING=null;"))
    if analytics:
        src = open(os.path.join(ROOT, "assets/analytics.js")).read().replace('ga4: "",', f'ga4: "{analytics}",')
        await ctx.route("**/assets/analytics.js*", lambda r: r.fulfill(status=200, content_type="application/javascript", body=src))
    await ctx.add_init_script(seed + ";window.open=()=>null;")
    return ctx


async def fill(form, phone="9876543210", consent=True):
    for inp in await form.locator("input[required], select[required]").all():
        if not await inp.is_visible():
            continue
        t, tag, name = await inp.get_attribute("type"), await inp.evaluate("e=>e.tagName"), await inp.get_attribute("name")
        if tag == "SELECT": await inp.select_option(index=1)
        elif t == "checkbox":
            if consent: await inp.check()
        elif t == "tel" or name == "phone": await inp.fill(phone)
        elif t == "email": await inp.fill("a@b.com")
        elif t == "number": await inp.fill("30")
        elif t == "date": await inp.fill("2026-12-20")
        else: await inp.fill("Test Person")


async def main():
    base = serve()
    async with async_playwright() as p:
        b = await p.chromium.launch()
        errs = []

        # ---- public enquiry flow
        ctx = await ctx_for(b); pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(base + "/mutual-funds/?utm_source=test"); await pg.wait_for_timeout(900)
        f = pg.locator("form.lead-form").first
        await fill(f, consent=False); await f.locator("button[type=submit]").click(); await pg.wait_for_timeout(500)
        ok(await pg.evaluate("Object.keys(window.__store).filter(k=>k.startsWith('leads/')).length") == 0, "consent is required before a lead is saved")
        await fill(f); await f.locator("button[type=submit]").click(); await pg.wait_for_timeout(800)
        out = await f.locator(".cf-out").inner_text()
        ok("Enquiry received" in out and "KW-" in out, "enquiry saved with a reference number")
        lead = await pg.evaluate("Object.values(Object.fromEntries(Object.entries(window.__store).filter(([k])=>k.startsWith('leads/'))))[0]")
        ok(lead and lead.get("consentVersion") == "2026-12-v1" and lead.get("src") == "test" and lead.get("stage") == "new" and lead.get("pkey") == "mf", "lead stores consent version, source, stage and product key")
        ok(await pg.evaluate("Object.keys(window.__store).some(k=>k.startsWith('rl/'))"), "rate-limit marker written in the same batch")
        wa = await f.locator('.cf-out a[href*="wa.me"]').get_attribute("href")
        ok("Reference" in wa and "Test%20Person" in wa and "lakh" not in wa, "WhatsApp link carries only reference, name and product")
        await fill(f); await f.locator("button[type=submit]").click(); await pg.wait_for_timeout(400)
        ok("wait a few seconds" in await f.locator(".cf-out").inner_text(), "double submission throttled")
        await pg.evaluate("localStorage.removeItem('kw_last_submit')"); n = await pg.evaluate("window.__writes.length")
        await fill(f); await pg.evaluate("document.querySelector('form.lead-form [name=website]').value='bot'"); await f.locator("button[type=submit]").click(); await pg.wait_for_timeout(400)
        ok(await pg.evaluate("window.__writes.length") == n, "honeypot submissions are not stored")
        await pg.evaluate("document.querySelector('form.lead-form [name=website]').value=''; window.__failBatch='unavailable'")
        await fill(f); await f.locator("button[type=submit]").click(); await pg.wait_for_timeout(400)
        ok(await pg.evaluate("JSON.parse(localStorage.getItem('kw_pending')||'[]').length") == 1, "failed save is queued on the device")
        await pg.evaluate("window.__failBatch=null"); await pg.goto(base + "/"); await pg.wait_for_timeout(1200)
        ok(await pg.evaluate("localStorage.getItem('kw_pending')") is None, "queued enquiry is sent on the next visit")
        await pg.goto(base + "/bonds/"); await pg.wait_for_timeout(700)
        ok("avail-enquiry" in (await pg.locator(".avail").first.get_attribute("class")), "bonds marked enquiry-only (no partner identified)")
        ok(await pg.locator("form.lead-form [name=partner_consent]").count() == 0, "no partner-sharing consent while no partner exists")
        await pg.goto(base + "/loans/business-loan/"); await pg.wait_for_timeout(700)
        ok((await pg.locator("form.lead-form button[type=submit]").first.inner_text()).strip() == "Register interest", "loan form registers interest only")
        await pg.goto(base + "/fixed-deposits/compare-fd-rates/"); await pg.wait_for_timeout(700)
        txt = await pg.locator("#fd-list").inner_text()
        ok("Source:" in txt and "Checked" in txt, "every deposit rate shows its source and check date")
        await ctx.close()

        # ---- analytics consent: nothing before consent, no personal data after
        ctx = await ctx_for(b, analytics="G-TEST"); pg = await ctx.new_page(); await pg.goto(base + "/mutual-funds/"); await pg.wait_for_timeout(700)
        ok(await pg.locator(".kw-consent").count() == 1, "consent banner shown when analytics is configured")
        await pg.click(".kw-consent [data-c=yes]"); f = pg.locator("form.lead-form").first; await fill(f, "9811100000"); await f.locator("button[type=submit]").click(); await pg.wait_for_timeout(600)
        dl = await pg.evaluate("JSON.stringify(window.dataLayer)")
        ok("generate_lead" in dl and "9811100000" not in dl and "Test Person" not in dl, "analytics events carry no personal data")
        await ctx.close()

        # ---- CRM as founder
        seed = """window.__store={'leads/KW-261210-AAAAA':{leadId:'KW-261210-AAAAA',name:'Ravi',phone:'9876543210',phoneKey:'9876543210',city:'Raipur',product:'Mutual Funds',stage:'new',createdAt:{seconds:Math.floor(Date.now()/1000)-90000}},
          'leads/KW-261210-CCCCC':{leadId:'KW-261210-CCCCC',name:'Ravi S',phone:'9876543210',phoneKey:'9876543210',stage:'new',createdAt:{seconds:Math.floor(Date.now()/1000)}},
          'staff/exec1':{role:'exec',name:'Sunil',email:'s@x.com',active:true}};"""
        ctx = await ctx_for(b, OWNER, "priteshgkakani@gmail.com", seed); pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(base + "/admin/"); await pg.wait_for_timeout(1500)
        ok("Founder" in await pg.locator("#crm-who").inner_text(), "founder signs in to the CRM")
        await pg.click(".crm-tab[data-panel=p-leads]")
        ok(await pg.locator("#crm-body tr").count() == 2 and await pg.locator(".crm-dup").count() == 2, "leads visible with duplicate flag")
        await pg.locator(".crm-name").first.click(); await pg.wait_for_timeout(400)
        await pg.select_option("#crm-lead-form [name=assignedTo]", "exec1"); await pg.click("#crm-lead-form button[type=submit]"); await pg.wait_for_timeout(500)
        l = await pg.evaluate("Object.values(window.__store).find(v=>v.assignedTo==='exec1')")
        ok(l and l["stage"] == "assigned" and l.get("followUp"), "lead assigned, stage moved, follow-up set")
        ok(await pg.evaluate("Object.keys(window.__store).some(k=>k.startsWith('audit/'))"), "change written to the audit log")
        await pg.click("#crm-close"); await pg.click(".crm-tab[data-panel=p-rates]"); await pg.click("#crm-rate-import"); await pg.wait_for_timeout(600)
        ok(await pg.evaluate("Object.keys(window.__store).filter(k=>k.startsWith('rates/')).length") >= 8, "rates admin loads defaults into the database")
        await pg.click(".crm-tab[data-panel=p-products]"); await pg.select_option("#crm-products tr[data-k=aif] [name=status]", "DISABLED"); await pg.click("#crm-products-form button[type=submit]"); await pg.wait_for_timeout(400)
        ok(await pg.evaluate("window.__store['config/products'].items.aif.status") == "DISABLED", "product status changed from admin")
        await ctx.close()

        # ---- runtime status override reaches public pages
        ctx = await ctx_for(b, seed="window.__store={'config/products':{items:{aif:{status:'DISABLED'}}}};"); pg = await ctx.new_page()
        await pg.goto(base + "/services/aif/"); await pg.wait_for_timeout(1000)
        ok("avail-disabled" in (await pg.locator(".avail").first.get_attribute("class")) and await pg.locator(".kw-off").count() > 0, "disabled product hides its enquiry form")
        await ctx.close()

        # ---- sales executive sees only assigned leads
        seed2 = seed.replace("stage:'new',createdAt:{seconds:Math.floor(Date.now()/1000)-90000}", "stage:'assigned',assignedTo:'exec1',createdAt:{seconds:1}")
        ctx = await ctx_for(b, "exec1", "s@x.com", seed2); pg = await ctx.new_page(); await pg.goto(base + "/admin/"); await pg.wait_for_timeout(1300)
        await pg.click(".crm-tab[data-panel=p-leads]")
        ok(await pg.locator("#crm-body tr").count() == 1, "sales executive sees only assigned leads")
        ok(not await pg.locator(".crm-tab[data-panel=p-comms]").is_visible(), "sales executive cannot open commissions")
        await ctx.close()

        # ---- unauthorised user
        ctx = await ctx_for(b, "stranger", "x@y.com"); pg = await ctx.new_page(); await pg.goto(base + "/admin/"); await pg.wait_for_timeout(1200)
        ok(await pg.locator("#crm-denied").is_visible(), "unknown account is denied CRM access")
        await ctx.close()

        # ---- layout: no horizontal scroll
        for w in (360, 390, 768, 1366):
            ctx = await ctx_for(b, width=w); pg = await ctx.new_page(); bad = []
            for u in ["/", "/mutual-funds/", "/services/pms/", "/bonds/", "/fixed-deposits/compare-fd-rates/", "/loans/business-loan/", "/insurance/health-insurance/",
                      "/legal/privacy-policy/", "/raipur/", "/calculators/", "/admin/", "/account/", "/nps/"]:
                await pg.goto(base + u); await pg.wait_for_timeout(250)
                if await pg.evaluate("document.documentElement.scrollWidth") > w + 1: bad.append(u)
            ok(not bad, f"no horizontal scroll at {w}px {bad}")
            await ctx.close()
        ok(not errs, f"no JavaScript errors {errs[:3]}")
        await b.close()
    print(f"\n{len(PASSES)} passed, {len(FAILS)} failed")
    sys.exit(1 if FAILS else 0)

asyncio.run(main())
