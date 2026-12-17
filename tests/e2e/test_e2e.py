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
    await ctx.route("**/clarity.ms/**", lambda r: r.fulfill(status=200, content_type="application/javascript", body=""))
    import re as _re
    src = open(os.path.join(ROOT, "assets/analytics.js")).read()
    src = _re.sub(r'(ga4|gtm|clarity): "[^"]*"', r'\1: ""', src)
    if analytics:
        src = src.replace('ga4: "",', f'ga4: "{analytics}",', 1)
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

        # ---- become a loan partner
        ctx = await ctx_for(b, width=1280); pg = await ctx.new_page()
        await pg.goto(base + "/"); await pg.wait_for_timeout(300)
        ok(await pg.locator(".tb-partner").is_visible(), "Become a Partner button visible in the top bar")
        ok(await pg.evaluate("document.documentElement.scrollWidth <= innerWidth"), "top bar still fits at 1280px")
        await pg.hover(".tb-partner"); await pg.wait_for_timeout(200)
        ok(await pg.locator(".tb-pt-menu a[href='/partners/insurance-partner/']").is_visible(), "partner dropdown shows the insurance partner link")
        await pg.click(".tb-pt-menu a[href='/partners/insurance-partner/']"); await pg.wait_for_load_state()
        ok("cannot appoint POSPs" in await pg.inner_text("main") and await pg.locator("#pt-form[data-kind=insurance-partner]").count() == 1, "insurance partner page has POSP note and its own form")
        await pg.goto(base + "/partners/loan-partner/")
        ok("/partners/loan-partner/" in pg.url and "no lender agreements" in await pg.inner_text("main"), "partner page opens with the no-commission note")
        await pg.fill("#pt-form [name=name]", "Asha Patil"); await pg.fill("#pt-form [name=phone]", "9876543210"); await pg.fill("#pt-form [name=city]", "Pune")
        await pg.select_option("#pt-form [name=purpose]", "Property dealers and builders")
        await pg.check("#pt-form [name=consent]"); await pg.click("#pt-form button[type=submit]"); await pg.wait_for_timeout(800)
        lead = await pg.evaluate("Object.values(Object.fromEntries(Object.entries(window.__store).filter(([k])=>k.startsWith('leads/'))))[0] || null")
        ok(bool(lead) and lead.get("form") == "loan-partner" and lead.get("purpose") == "Property dealers and builders", "partner form saves a lead tagged loan-partner")
        await ctx.close()

        # ---- conversion events: delegated clicks, eligibility steps, Clarity only after consent
        ctx = await ctx_for(b, analytics="G-TEST"); pg = await ctx.new_page()
        await pg.goto(base + "/loans/check-eligibility/?type=personal"); await pg.wait_for_timeout(600)
        ok(await pg.evaluate("typeof window.clarity") == "undefined", "Clarity is not loaded before consent")
        await pg.click(".kw-consent [data-c=yes]"); await pg.wait_for_timeout(200)
        await pg.evaluate("""()=>{const d=document.createElement('div');d.innerHTML='<a id=t1 href="tel:+918618302179">Call</a><a id=t2 href="/loans/check-eligibility/?type=home">Check home loan eligibility</a>';document.body.appendChild(d);
          document.querySelectorAll('#t1,#t2').forEach(a=>a.addEventListener('click',e=>e.preventDefault()));}""")
        await pg.click("#t1"); await pg.click("#t2")
        await pg.evaluate("window.kwEvent('eligibility_step',{step:'emp',product:'personal'})")
        dl = await pg.evaluate("JSON.stringify(window.dataLayer)")
        ok('"phone_click"' in dl and '"eligibility_cta"' in dl and '"eligibility_step"' in dl, "phone, eligibility CTA and wizard-step events reach the dataLayer")
        ok("8618302179" not in dl and "918618302179" not in dl, "phone click event does not carry the phone number")
        await ctx.close()

        # ---- CRM as founder
        seed = """window.__store={'leads/KW-261210-AAAAA':{leadId:'KW-261210-AAAAA',name:'Ravi',phone:'9876543210',phoneKey:'9876543210',city:'Raipur',product:'Mutual Funds',stage:'new',createdAt:{seconds:Math.floor(Date.now()/1000)-90000}},
          'leads/KW-261210-CCCCC':{leadId:'KW-261210-CCCCC',name:'Ravi S',phone:'9876543210',phoneKey:'9876543210',stage:'new',createdAt:{seconds:Math.floor(Date.now()/1000)}},
          'staff/exec1':{role:'exec',name:'Sunil',email:'s@x.com',active:true}};"""
        ctx = await ctx_for(b, OWNER, "priteshgkakani@gmail.com", seed); pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(base + "/admin/"); await pg.wait_for_timeout(1500)
        ok("Founder" in await pg.locator("#crm-who").inner_text(), "founder signs in to the CRM")
        flow = await pg.locator("#crm-flow").inner_text()
        ok("Last 7 days" in flow and "2" in flow and await pg.locator("#crm-flow .crm-bar").count() == 30, "CRM lead-flow shows 7-day count and a 30-day daily chart")
        ok("Median first response" in flow and "By source" in flow and "By form" in flow, "CRM lead-flow shows response time and source/form splits")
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

        # ---- claim help: gate, submit, account status, CRM update
        ctx = await ctx_for(b); pg = await ctx.new_page(); await pg.goto(base + "/claims/new/"); await pg.wait_for_timeout(900)
        ok(await pg.locator("#claim-signin").is_visible() and not await pg.locator("#claim-new").is_visible(), "claim request needs sign-in")
        await ctx.close()
        useed = "window.__store={'users/u1':{name:'Asha Rao',phone:'+919876543210',email:'a@b.com'}};"
        ctx = await ctx_for(b, "u1", "a@b.com", useed); pg = await ctx.new_page(); await pg.goto(base + "/claims/new/"); await pg.wait_for_timeout(1000)
        f = pg.locator("#claim-new")
        ok(await f.locator("[name=name]").input_value() == "Asha Rao", "claim form prefilled from profile")
        await f.locator("[name=insurer]").select_option("Star Health"); await f.locator("[name=policyType]").select_option("Health")
        await f.locator("[name=claimType]").select_option("Reimbursement"); await f.locator("[name=issue]").select_option("Claim delayed")
        await f.locator("button[type=submit]").click(); await pg.wait_for_timeout(300)
        ok(await pg.locator("#claim-msg").inner_text() != "" and not await pg.evaluate("window.__writes.some(w=>w[1].startsWith('claims/'))"), "claim needs consent")
        await f.locator("[name=consent]").check(); await f.locator("button[type=submit]").click(); await pg.wait_for_timeout(600)
        w = await pg.evaluate("(window.__writes.find(w=>w[1].startsWith('claims/'))||[])")
        ok(bool(w) and w[2]["status"] == "received" and w[2]["uid"] == "u1" and w[2]["history"] == [] and w[1].split("/")[1].startswith("KC-") and w[2]["consent"] is True, "claim request saved with status received")
        ok("KC-" in await pg.locator("#claim-new").inner_text(), "claim reference shown after save")
        await ctx.close()
        cseed = useed[:-2] + ",'claims/KC-261216-ABCDE':{claimId:'KC-261216-ABCDE',uid:'u1',name:'Asha Rao',phone:'9876543210',insurer:'Star Health',policyType:'Health',claimType:'Reimbursement',issue:'Claim delayed',status:'insurer',customerNote:'Sent the reminder letter to the TPA.',history:[{status:'review',at:'14 Dec 2026',note:'Reviewed policy'}],createdAt:{seconds:1765800000}},'claims/KC-261216-ZZZZZ':{claimId:'KC-261216-ZZZZZ',uid:'other',name:'X',insurer:'LIC',policyType:'Term',claimType:'Death claim',issue:'x',status:'received',history:[],createdAt:{seconds:1}}};"
        ctx = await ctx_for(b, "u1", "a@b.com", cseed); pg = await ctx.new_page(); await pg.goto(base + "/account/#claims"); await pg.wait_for_timeout(1300)
        t = await pg.locator("#acct-claims").inner_text()
        ok("KC-261216-ABCDE" in t and "With insurer" in t and "reminder letter" in t and "KC-261216-ZZZZZ" not in t, "My Account shows own claim status and note only")
        await ctx.close()
        ctx = await ctx_for(b, OWNER, "o@x.com", cseed); pg = await ctx.new_page(); await pg.goto(base + "/admin/"); await pg.wait_for_timeout(1500)
        await pg.click(".crm-tab[data-panel=p-claims]"); await pg.wait_for_timeout(200)
        ok(await pg.locator("#crm-claims tr").count() == 2, "CRM lists claim requests")
        await pg.locator("#crm-claims [data-claim='KC-261216-ABCDE']").click(); await pg.wait_for_timeout(200)
        await pg.locator("#crm-claim-form [name=status]").select_option("escalated"); await pg.locator("#crm-claim-form [name=note]").fill("Complaint lodged on Bima Bharosa.")
        await pg.locator("#crm-claim-form button[type=submit]").click(); await pg.wait_for_timeout(500)
        st = await pg.evaluate("window.__store['claims/KC-261216-ABCDE']")
        ok(st["status"] == "escalated" and st["history"][-1]["status"] == "escalated" and st["customerNote"].startswith("Complaint") and st["updatedBy"] == OWNER, "CRM status update writes history for the customer")
        await ctx.close()

        # ---- bonds: empty state without listings, live rows with source, quote request, calculator
        ctx = await ctx_for(b); pg = await ctx.new_page(); await pg.goto(base + "/bonds/"); await pg.wait_for_timeout(900)
        ok("No live bond quotes" in await pg.locator("#bx-empty").inner_text(), "bond explorer shows no invented listings")
        ytm = await pg.locator("#bc-ytm").inner_text()
        ok(ytm.startswith("9.0") or ytm.startswith("8.99"), f"bond calculator YTM at par equals coupon ({ytm})")
        await ctx.close()
        bseed = "window.__store={'bondlist/b1':{issuer:'Test Finance Ltd',type:'Corporate bond / NCD',rating:'AA',coupon:9.5,ytm:10.1,maturity:'2029-06-30',freq:'Monthly',minInvest:10000,platform:'Example OBPP',source:'copied',asOf:'2026-12-16T10:00',active:true},'bondlist/b2':{issuer:'Hidden Co',type:'PSU bond',rating:'AAA',coupon:7,ytm:7.2,maturity:'2030-01-01',freq:'Annual',platform:'X',source:'x',asOf:'2026-12-16T10:00',active:false}};"
        ctx = await ctx_for(b, seed=bseed); pg = await ctx.new_page(); await pg.goto(base + "/bonds/"); await pg.wait_for_timeout(1000)
        t = await pg.locator("#bx-grid").inner_text()
        ok("Test Finance Ltd" in t and "Example OBPP" in t and "Hidden Co" not in t, "bond explorer shows active listings with source only")
        await ctx.close()

        # ---- loan finder, prepayment, credit health check, nav
        ctx = await ctx_for(b); pg = await ctx.new_page(); await pg.goto(base + "/loans/"); await pg.wait_for_timeout(600)
        ok(await pg.locator("#lf-out .lf-card").count() >= 1 and "₹" in await pg.locator("#lf-out").inner_text(), "loan finder gives estimates")
        await pg.locator("#lf-form [name=purpose]").select_option("home"); await pg.wait_for_timeout(100)
        ok("Home loan" in await pg.locator("#lf-out").inner_text(), "loan finder reacts to purpose")
        ok("earlier" in await pg.locator("#prepay-out").inner_text() and "EMI falls" in await pg.locator("#bt-out").inner_text(), "prepayment and transfer calculators work")
        await pg.goto(base + "/credit-score/"); await pg.wait_for_timeout(400)
        a = await pg.locator("#sc-out").inner_text(); await pg.locator("#sc-form input[name=late][value='3']").check(); await pg.wait_for_timeout(100)
        ok("Excellent" in a and "Needs work" in await pg.locator("#sc-out").inner_text(), "credit health check updates band")
        labels = await pg.locator(".dd-toggle").all_text_contents()
        ok([l.replace("▾", "").strip() for l in labels] == ["Insurance", "Loans", "Credit Score", "Credit Cards", "Investment", "Calculators", "Support"], f"nav tabs {labels}")
        ok(await pg.locator(".topbar a[href='/support/']").count() == 1 and "Talk to Expert" in await pg.locator(".header-cta").text_content() and "My Account" in await pg.locator(".nav-signin").text_content(), "Talk to Expert and My Account on top")
        await ctx.close()

        # ---- comparators: checkbox filter, checkbox sort, header sort, side-by-side
        ctx = await ctx_for(b); pg = await ctx.new_page(); await pg.goto(base + "/loans/personal-loan/"); await pg.wait_for_timeout(500)
        w = pg.locator("#cmp-pl")
        ok(await w.locator("tbody tr:not([hidden])").count() == 13, "personal loan comparator lists 13 lenders")
        await w.locator(".cmp-f[value='NBFC']").check(); await pg.wait_for_timeout(100)
        ok(await w.locator("tbody tr:not([hidden])").count() == 2, "checkbox filter: NBFCs only")
        await w.locator(".cmp-f[value='NBFC']").uncheck(); await w.locator(".cmp-s[value='rate']").check(); await pg.wait_for_timeout(100)
        rates = await w.locator("tbody tr").evaluate_all("rs=>rs.map(r=>+r.dataset.rate)")
        ok(rates == sorted(rates), "checkbox sort: lowest rate first")
        await w.locator(".cmp-th[data-k='fee']").click(); await pg.wait_for_timeout(100)
        fees = await w.locator("tbody tr").evaluate_all("rs=>rs.map(r=>+r.dataset.fee)")
        ok(fees == sorted(fees), "header sort: processing fee")
        await w.locator(".cmp-pick").nth(0).check(); await w.locator(".cmp-pick").nth(1).check(); await w.locator(".cmp-go").click(); await pg.wait_for_timeout(200)
        ok(await w.locator(".cmp-side").is_visible() and await w.locator(".cmp-side-t tr").count() >= 6, "side-by-side compare")
        await pg.goto(base + "/insurance/compare-insurers/"); await pg.wait_for_timeout(400)
        ok(await pg.locator("#cmp-life tbody tr").count() == 22 and await pg.locator("#cmp-gen tbody tr").count() == 24 and await pg.locator("#cmp-health tbody tr").count() == 5, "insurer comparators complete")
        await pg.locator("#cmp-gen .cmp-f[value='psu']").check(); await pg.wait_for_timeout(100)
        ok(await pg.locator("#cmp-gen tbody tr:not([hidden])").count() == 4, "general insurers PSU filter")
        await ctx.close()

        # ---- health plans: tabs, sector, add to compare, members journey saves an enquiry
        ctx = await ctx_for(b); pg = await ctx.new_page(); await pg.goto(base + "/insurance/health-insurance/"); await pg.wait_for_timeout(600)
        vis = lambda: pg.locator(".hp-card:not([hidden])").count()
        n_ind = await vis(); await pg.click(".hp-tab[data-t='S']"); n_sen = await vis()
        ok(n_ind == 6 and n_sen == 2, f"plan tabs filter ({n_ind}, {n_sen})")
        await pg.check("input[name='hp-sector'][value='Public']"); ok(await vis() == 0 and await pg.locator(".hp-empty").is_visible(), "public insurer filter shows honest empty state")
        await pg.check("input[name='hp-sector'][value='Private']"); await pg.click(".hp-tab[data-t='I']")
        boxes = pg.locator(".hp-card:not([hidden]) .hp-cmp-box")
        await boxes.nth(0).check(); ok(await pg.locator(".hp-tray").is_visible() and await pg.locator(".hp-tray-go").is_disabled(), "compare tray opens; needs 2 plans")
        await boxes.nth(1).check(); await boxes.nth(2).check(); await boxes.nth(3).click()
        ok(await pg.locator(".hp-cmp-box:checked").count() == 3, "compare limited to 3 plans")
        await pg.click(".hp-tray-go"); await pg.wait_for_timeout(200)
        ok(await pg.locator(".hp-modal").is_visible() and await pg.locator(".hp-cmp-t th").count() >= 4, "compare modal shows plans side by side")
        await pg.keyboard.press("Escape"); ok(not await pg.locator(".hp-modal").is_visible(), "compare modal closes")
        await pg.locator(".hp-card .hp-quote").first.click(); await pg.wait_for_timeout(400)
        await pg.check("input[name='mem'][value='Spouse']"); await pg.click(".mj-step[data-step='1'] .mj-next")
        ok(await pg.locator(".mj-ages input").count() == 2, "journey asks age per selected member")
        await pg.locator(".mj-ages input").nth(0).fill("34"); await pg.locator(".mj-ages input").nth(1).fill("31"); await pg.fill("#mj [name=city]", "Nagpur")
        await pg.click(".mj-step[data-step='2'] .mj-next")
        await pg.fill("#mj [name=name]", "Ravi Shah"); await pg.fill("#mj [name=phone]", "9876501234"); await pg.check("#mj [name=consent]")
        await pg.click("#mj button[type=submit]"); await pg.wait_for_timeout(900)
        w = await pg.evaluate("(window.__writes.find(w=>w[1].startsWith('leads/'))||[])")
        ok(bool(w) and w[2]["members"] == "Self 34, Spouse 31" and w[2]["form"] == "health-quote" and "gender" not in w[2] and "mem" not in w[2] and "HDFC ERGO" in w[2]["note"], "health journey saves enquiry with members and plan")
        await pg.goto(base + "/insurance/"); await pg.wait_for_timeout(300)
        ok(await pg.locator(".pg-tile").count() == 14 and await pg.locator("#advantage").count() == 1 and await pg.locator("#get-app [data-install]").count() == 1, "insurance home: product grid, advantage, app")
        await ctx.close()

        # ---- two-level loans menu, home/business loan comparators, mutual fund explorer (API mocked)
        ctx = await ctx_for(b); pg = await ctx.new_page()
        fx = {"meta": {"scheme_name": "Test Flexi Cap Fund - Regular Plan - Growth", "fund_house": "Test AMC", "scheme_category": "Equity Scheme - Flexi Cap Fund"},
              "data": [{"date": f"16-12-{2026 - y}", "nav": str(100 / (1.1 ** y))} for y in range(0, 7)]}
        import json as _j
        await pg.route("https://api.mfapi.in/**", lambda r: r.fulfill(status=200, content_type="application/json", headers={"Access-Control-Allow-Origin": "*"},
                       body=_j.dumps([{"schemeCode": 1, "schemeName": "Test Fund - Regular Plan - Growth"}]) if "search" in r.request.url else _j.dumps(fx)))
        await pg.set_viewport_size({"width": 1366, "height": 900}); await pg.goto(base + "/loans/")
        await pg.locator(".dd-toggle", has_text="Loans").hover(); await pg.wait_for_timeout(300)
        await pg.locator(".m2-tab", has_text="Business loan").first.hover(); await pg.wait_for_timeout(200)
        ok(await pg.locator(".m2-pane.is-on a[href='/loans/mudra-loan/']").first.is_visible(), "loans menu switches to business loan columns")
        await pg.goto(base + "/loans/home-loan/"); await pg.wait_for_timeout(400)
        ok(await pg.locator("#cmp-hl tbody tr").count() == 9, "home loan comparator lists 9 lenders")
        await pg.locator("#cmp-hl .cmp-f[value='Housing finance company']").check(); await pg.wait_for_timeout(150)
        ok(await pg.locator("#cmp-hl tbody tr:visible").count() == 2, "home loan filter by lender type")
        await pg.goto(base + "/loans/business-loan/"); await pg.wait_for_timeout(400)
        ok(await pg.locator("#cmp-bl tbody tr").count() == 6, "business loan comparator lists 6 lenders")
        await pg.goto(base + "/mutual-funds/explore/"); await pg.wait_for_function("document.querySelectorAll('#mfx-list .mfx-card').length >= 28", timeout=10000)
        ok(await pg.locator("#mfx-list .mfx-card").count() == 28, "fund explorer loads every fund")
        ok("▲ 10.00%" in await pg.locator("#mfx-list .mfx-card").first.inner_text(), "fund explorer computes 1Y return")
        await pg.locator(".mfx-chip[data-cat='Small cap']").click(); await pg.wait_for_timeout(150)
        ok(await pg.locator("#mfx-list .mfx-card").count() == 5, "fund category filter")
        boxes = pg.locator("#mfx-list .mfx-pick")
        await boxes.nth(0).check(); await boxes.nth(1).check(); await pg.locator(".mfx-go").click(); await pg.wait_for_timeout(150)
        ok(await pg.locator(".mfx-modal").is_visible() and await pg.locator(".mfx-cmp th").count() >= 10, "fund compare modal")
        await pg.keyboard.press("Escape")
        await pg.locator("#mfx-q").fill("test fund"); await pg.wait_for_timeout(900)
        ok(await pg.locator("#mfx-results .mfx-card").count() == 1, "fund search shows results")
        await pg.goto(base + "/mutual-funds/small-cap-funds/"); await pg.wait_for_function("document.querySelectorAll('#mfx-list .mfx-card').length >= 5", timeout=10000)
        ok(await pg.locator("#mfx-list .mfx-card").count() == 5, "small cap page presets its category")
        await pg.goto(base + "/credit-cards/"); await pg.wait_for_timeout(300)
        n_all = await pg.locator(".cc-row").count()
        await pg.locator(".ccf[data-g='fee'][value='0-0']").check(); await pg.wait_for_timeout(100)
        ok(await pg.locator(".cc-row:visible").count() == 2 and "2 cards" in await pg.locator("#cc-count").text_content(), "card fee filter (lifetime free)")
        await pg.locator(".ccf-clear").first.click(); await pg.wait_for_timeout(100)
        ok(await pg.locator(".cc-row:visible").count() == n_all, "card filters clear")
        cats = pg.locator(".ccf[data-g='cat']")
        for k in range(4): await cats.nth(k).click()
        ok(await pg.locator(".ccf[data-g='cat']:checked").count() == 3, "card categories limited to 3")
        await pg.locator(".ccf-clear").first.click()
        await pg.locator(".ccr-more").first.click(); ok(await pg.locator(".ccr-detail").first.is_visible(), "card read more expands details")
        await pg.locator(".ccr-cmp span").nth(0).click(); await pg.locator(".ccr-cmp span").nth(1).click(); await pg.wait_for_timeout(100)
        ok(await pg.locator("#cc-cmpbar").is_visible() and "cards=" in (await pg.locator("#cc-cmp-go").get_attribute("href")), "card compare tray links to compare page")
        await ctx.close()

        # ---- bonds: cards, quick filters, detail page (test-only listings; the site itself shows none)
        bseed = ("window.__store={'bondlist/b1':{issuer:'Test NBFC Ltd',isin:'INE000T01011',type:'Corporate bond / NCD',sector:'NBFC',rating:'BBB-',agency:'CRISIL',coupon:11,ytm:15,"
                 "maturity:'2027-12-16',settle:'2026-12-18',freq:'Monthly',principal:'At maturity',face:10000,price:9722.79,maxUnits:15,secured:true,platform:'Test platform',source:'test',asOf:'2026-12-16T10:00',active:true,"
                 "about:'Lends to small businesses.',highlights:'Line one\\nLine two'},"
                 "'bondlist/b2':{issuer:'Test PSU',type:'PSU bond',rating:'AAA',coupon:7,ytm:7.2,maturity:'2030-01-01',freq:'Annual',minInvest:100000,platform:'P',source:'s',asOf:'2026-12-16T10:00',active:true},"
                 "'bondlist/b3':{issuer:'Hidden',type:'PSU bond',rating:'AAA',coupon:7,ytm:7,maturity:'2030-01-01',freq:'Annual',platform:'P',source:'s',asOf:'x',active:false}};")
        ctx = await ctx_for(b); pg = await ctx.new_page(); await pg.goto(base + "/bonds/"); await pg.wait_for_timeout(900)
        ok(await pg.locator(".bq-card").count() == 0 and await pg.locator("#bx-empty").is_visible(), "bonds page shows no-quotes state without listings")
        await ctx.close()
        ctx = await ctx_for(b, seed=bseed); pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(base + "/bonds/"); await pg.wait_for_timeout(900)
        ok(await pg.locator(".bq-card").count() == 2 and not await pg.locator("#bx-empty").is_visible(), "bond cards show active listings only")
        ok("15.00" in await pg.locator(".bq-card").first.inner_text(), "bond cards sorted by highest yield")
        await pg.locator(".bq-chip[data-q='aaa']").click(); await pg.wait_for_timeout(100)
        ok(await pg.locator(".bq-card").count() == 1 and "Test PSU" in await pg.locator(".bq-card").first.inner_text(), "bond quick filter AAA to AA-")
        await pg.locator(".bq-clear").click(); await pg.locator(".bq-chip[data-q='min10k']").click(); await pg.wait_for_timeout(100)
        ok(await pg.locator(".bq-card").count() == 1 and "Test NBFC" in await pg.locator(".bq-card").first.inner_text(), "bond quick filter min investment")
        ok(await pg.locator(".rm-bar").count() == 1, "RM consult bar on bonds page")
        await pg.locator(".bq-card").first.click(); await pg.wait_for_timeout(1000)
        ok("/bonds/opportunity/?id=b1" in pg.url and "Test NBFC Ltd" in await pg.locator("#bo-name").text_content(), "bond card opens detail page")
        st = await pg.locator("#bo-stats").inner_text()
        ok("15.00%" in st and "INE000T01011" in st and "BBB-" in st, "detail header shows yield, rating, ISIN")
        ok("₹9,722.79" in await pg.locator("#bo-amt").text_content(), "amount payable for 1 unit")
        await pg.locator("#bo-plus").click(); await pg.wait_for_timeout(100)
        ok("₹19,445.58" in await pg.locator("#bo-amt").text_content(), "units stepper updates amount")
        ok("₹22,200.00" in await pg.locator("#bo-ret").text_content(), "expected returns = 12 monthly coupons + principal for 2 units")
        await pg.locator("#bo-n").fill("99"); await pg.locator("#bo-n").dispatch_event("input")
        ok(await pg.locator("#bo-n").input_value() == "15", "units capped at max")
        await pg.locator("#bo-sched-btn").click(); ok(await pg.locator("#bo-sched tbody tr").count() == 12, "repayment schedule lists 12 monthly payments")
        await pg.keyboard.press("Escape")
        await pg.locator("#bo-invest").click(); await pg.wait_for_timeout(100)
        await pg.locator("#bo-o-agree").check(); await pg.locator("#bo-o-go").click(); await pg.wait_for_timeout(100)
        ok(await pg.locator("#bo-lead").is_visible() and "INE000T01011" in await pg.locator("#bo-lead input[name=note]").input_value(), "invest now opens enquiry with bond details")
        ok(await pg.locator(".rm-bar").count() == 1 and "Consult with your RM" in await pg.locator(".rm-bar").inner_text(), "RM consult bar on detail page")
        await pg.goto(base + "/bonds/opportunity/?id=b3"); await pg.wait_for_timeout(900)
        ok(await pg.locator("#bo-missing").is_visible(), "hidden or unknown bond shows not-listed state")
        # real listing: invest now -> order sheet -> request (no payment screen)
        await pg.goto(base + "/bonds/opportunity/?id=b1"); await pg.wait_for_timeout(900)
        await pg.locator("#bo-invest").click(); await pg.wait_for_timeout(200)
        ok(await pg.locator("#bo-order").is_visible() and "Send investment request" in await pg.locator("#bo-o-go").text_content(), "real listing: order sheet ends in a request, not payment")
        ok(await pg.locator("#bo-o-go").is_disabled(), "order needs terms agreement")
        await pg.locator("#bo-o-agree").check(); await pg.locator("#bo-o-go").click(); await pg.wait_for_timeout(100)
        ok(await pg.locator("#bo-lead").is_visible() and not await pg.locator("#bo-payv").is_visible(), "real listing request opens enquiry form")
        await ctx.close()
        # demo mode: test bonds + simulated checkout
        ctx = await ctx_for(b); pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(base + "/bonds/"); await pg.wait_for_timeout(800)
        ok(await pg.locator(".bq-card").count() == 0, "no demo bonds without demo mode")
        await pg.goto(base + "/bonds/?demo=1"); await pg.wait_for_timeout(800)
        ok(await pg.locator(".bq-card").count() == 3 and await pg.locator(".demo-banner").first.is_visible() and await pg.locator(".bq-demo").count() == 3, "demo mode shows 3 labelled test bonds")
        await pg.locator(".bq-card", has_text="Demo Finance").click(); await pg.wait_for_timeout(800)
        ok("Demo Finance" in await pg.locator("#bo-name").text_content() and await pg.locator("#bo-demo").is_visible(), "demo bond detail page with demo banner")
        await pg.locator("#bo-sched-btn").click(); ok(await pg.locator("#bo-sched tbody tr").count() >= 14, "demo repayment schedule")
        await pg.keyboard.press("Escape")
        await pg.locator("#bo-plus").click(); await pg.locator("#bo-invest").click(); await pg.wait_for_timeout(200)
        o = await pg.locator("#bo-order").inner_text()
        ok("DEMO-" in o and "Accrued interest" in o and "₹20,000.00" in o and "₹19,635.02" in await pg.locator("#bo-o-total").text_content(), "demo order sheet: ID, principal, accrued, total")
        await pg.locator("#bo-o-agree").check(); await pg.locator("#bo-o-go").click(); await pg.wait_for_timeout(200)
        ok(await pg.locator("#bo-payv").is_visible() and "₹19,635.02" in await pg.locator("#bo-p-amt").text_content(), "payment screen shows amount")
        await pg.locator("input[name=bo-pm][value=nb]").check()
        ok(await pg.locator(".bo-pbox[data-pm=nb]").is_visible() and "netbanking" in await pg.locator("#bo-p-go").text_content(), "netbanking option switches")
        await pg.locator("input[name=bo-pm][value=upi]").check(); await pg.locator("#bo-p-go").click()
        ok(await pg.locator("#bo-proc").is_visible(), "UPI shows waiting state")
        await pg.wait_for_timeout(2200)
        ok(await pg.locator("#bo-done").is_visible() and "2 units" in await pg.locator("#bo-done").inner_text() and "simulation" in await pg.locator("#bo-done").inner_text(), "demo payment success screen")
        await pg.go_back(); await pg.wait_for_timeout(200); ok(await pg.locator("#bo-payv").is_visible(), "browser back returns to payment")
        await ctx.close()

        # ---- FD rate pages: calculator, real enquiry flow, demo PAN + payment flow
        ctx = await ctx_for(b); pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(base + "/fixed-deposits/rates/"); await pg.wait_for_timeout(300)
        ok(await pg.locator(".fdh-card").count() == 6, "FD hub lists 6 issuers")
        await pg.goto(base + "/fixed-deposits/rates/ujjivan-small-finance-bank/"); await pg.wait_for_timeout(400)
        ok(await pg.locator(".fd-tbl tbody tr").count() == 12 and await pg.locator(".fd-pop").count() == 1, "Ujjivan table with popular tenure")
        ok("3Y 6M" in await pg.locator("#fd-ten option:checked").text_content() and await pg.locator("#fd-o-rate").text_content() == "8.1%", "calculator defaults to popular tenure")
        await pg.select_option("#fd-ten", label="2Y (7.55%)"); await pg.wait_for_timeout(50)
        ok(await pg.locator("#fd-o-mat").text_content() == "₹1,16,136", "quarterly compounding: ₹1 lakh, 2Y at 7.55%")
        await pg.select_option("#fd-sr", "1"); await pg.wait_for_timeout(50)
        ok(await pg.locator("#fd-o-rate").text_content() == "8.05%", "senior citizen rate applied")
        await pg.locator("#fd-book").click(); await pg.wait_for_timeout(150)
        ok(await pg.locator("#fd-flow").is_visible() and "₹1,00,000" in await pg.locator(".fd-sum").inner_text(), "Invest opens FD review")
        await pg.locator("[data-next]").click(); await pg.wait_for_timeout(100)
        ok(await pg.locator(".fd-step[data-step=lead]").is_visible() and not await pg.locator(".fd-step[data-step=pan]").is_visible(), "real flow asks contact details, never PAN")
        ok("Ujjivan" in await pg.locator(".fd-lead input[name=note]").input_value(), "FD enquiry carries FD details")
        await pg.goto(base + "/fixed-deposits/rates/bajaj-finance/"); await pg.wait_for_timeout(300)
        await pg.select_option("#fd-ten", label="3Y (8.10%)")
        ok(await pg.locator("#fd-o-mat").text_content() == "₹1,26,321", "NBFC yearly compounding: ₹1 lakh, 3Y at 8.10%")
        await pg.goto(base + "/fixed-deposits/rates/ujjivan-small-finance-bank/?demo=1"); await pg.wait_for_timeout(300)
        await pg.locator("#fd-book").click(); await pg.locator("[data-next]").click(); await pg.wait_for_timeout(100)
        ok(await pg.locator(".fd-step[data-step=pan]").is_visible() and await pg.locator(".fd-demo-tag").is_visible(), "demo flow shows PAN step with demo label")
        ok(await pg.locator("#fd-pan-go").is_disabled(), "Confirm PAN disabled until complete")
        await pg.locator("#fd-pan").fill("abcde1234f"); await pg.select_option("#fd-sal", "Mr"); await pg.locator("#fd-pname").fill("Test Person"); await pg.locator("#fd-dob").fill("1990-01-01"); await pg.locator("#fd-pc").check()
        ok(await pg.locator("#fd-pan").input_value() == "ABCDE1234F" and not await pg.locator("#fd-pan-go").is_disabled(), "PAN upper-cased and validated")
        await pg.locator("#fd-pan-go").click(); await pg.wait_for_timeout(100)
        ok(await pg.locator(".fd-step[data-step=pay]").is_visible(), "PAN step leads to payment")
        await pg.locator("input[name=fd-pm][value=nb]").check(); ok("netbanking" in await pg.locator("#fd-pay-go").text_content(), "FD netbanking option")
        await pg.locator("#fd-pay-go").click(); await pg.wait_for_timeout(2200)
        ok(await pg.locator(".fd-step[data-step=done]").is_visible() and "DEMO-FD-" in await pg.locator(".fd-done-txt").inner_text(), "demo FD booked screen")
        ok(await pg.locator("#fd-pan").input_value() == "", "demo PAN cleared after use")
        await ctx.close()

        # ---- loan eligibility wizard
        ctx = await ctx_for(b); pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(base + "/loans/home-loan/"); await pg.wait_for_timeout(300)
        ok(await pg.locator("a[href='/loans/check-eligibility/?type=home']").count() >= 2 and await pg.locator(".el-sticky").count() == 1, "home loan page links to eligibility check + sticky bar")
        await pg.goto(base + "/loans/check-eligibility/?type=personal"); await pg.wait_for_timeout(300)
        ok("personal loan" in await pg.locator(".el-h1").inner_text(), "wizard opens on personal loan")
        await pg.locator("[data-go=type]").click(); ok(await pg.locator("#el-e0").is_visible(), "wizard validates name and mobile")
        await pg.locator("#el-name").fill("Asha Rao"); await pg.locator("#el-phone").fill("98765432101"); 
        ok(await pg.locator("#el-phone").input_value() == "9876543210", "mobile limited to 10 digits")
        await pg.locator("[data-go=type]").click(); await pg.locator("[data-type=personal]").click(); await pg.locator("[data-emp=Salaried]").click()
        await pg.locator("#el-inc").fill("100000"); await pg.locator("[data-go=emi]").click()
        await pg.locator("#el-emi").fill("10000"); await pg.locator("[data-go=amount]").click()
        await pg.locator("#el-amt").fill("500000"); await pg.select_option("#el-ten", "5"); await pg.locator("[data-go=about]").click()
        await pg.locator("#el-dob").fill("1990-01-01"); await pg.locator("#el-city").fill("Pune"); await pg.locator("[data-go=score]").click()
        ok("Step 7 of 7" in await pg.locator("#el-stepn").text_content(), "wizard shows step progress")
        await pg.locator("[data-sc='750']").click(); await pg.wait_for_timeout(100)
        ok(await pg.locator("#el-r-max").text_content() == "₹20.22 lakh", "eligibility: ₹1L income, ₹10k EMI, 55% FOIR, 12%, 5y")
        ok(await pg.locator(".el-lend").count() == 6, "result lists lenders to compare")
        f = pg.locator(".el-lead form")
        ok(await f.locator("[name=name]").input_value() == "Asha Rao" and await f.locator("[name=city]").input_value() == "Pune" and "Eligibility check" in await f.locator("[name=note]").input_value(), "enquiry prefilled from answers")
        await f.locator("input[name=consent]").check(); await f.locator("button[type=submit]").click(); await pg.wait_for_timeout(600)
        w = await pg.evaluate("Object.entries(window.__store||{}).filter(([k])=>k.startsWith('leads/')).map(([k,v])=>v)")
        ok(any(x.get("note","").startswith("Eligibility check") and x.get("product") == "Personal loan" for x in w), "eligibility enquiry saved as lead")
        await pg.goto(base + "/loans/check-eligibility/?type=gold"); await pg.wait_for_timeout(200)
        ok("gold loan" in await pg.locator(".el-h1").inner_text(), "wizard opens on gold loan")
        await ctx.close()

        # ---- my portfolio on the account page (NAV API mocked)
        import datetime as _dt
        start = (_dt.date.today() - _dt.timedelta(days=365)).isoformat(); mat = (_dt.date.today() + _dt.timedelta(days=20)).isoformat()
        pseed = useed[:-2] + (",'users/u1/holdings/h1':{kind:'mf',name:'Test Flexi Cap Fund',code:122640,units:100,invested:5000},"
                 "'users/u1/holdings/h2':{kind:'fd',name:'Test Bank FD',provider:'Test Bank',amount:100000,rate:8,start:'" + start + "',maturity:'" + mat + "',payout:'cumulative'},"
                 "'users/u1/holdings/h3':{kind:'policy',name:'Family health',provider:'Test Insurer',ptype:'Health',cover:1000000,premium:25000,renew:'" + mat + "'},"
                 "'users/u2/holdings/x':{kind:'other',name:'Someone else',value:999}};")
        ctx = await ctx_for(b, "u1", "a@b.com", pseed); pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.route("https://api.mfapi.in/**", lambda r: r.fulfill(status=200, content_type="application/json", headers={"Access-Control-Allow-Origin": "*"},
                       body='[{"schemeCode":122640,"schemeName":"Test Flexi Cap Fund - Regular Plan - Growth"}]' if "search" in r.request.url else '{"meta":{},"data":[{"date":"16-12-2026","nav":"80.00"}]}'))
        await pg.goto(base + "/account/"); await pg.wait_for_timeout(1500)
        ok(await pg.locator(".pf-row").count() == 3 and "Someone else" not in await pg.locator("#pf-list").inner_text(), "portfolio lists only my holdings")
        v = await pg.locator("#pf-val").text_content()
        ok(v == "₹1.16 L", "portfolio value = MF at live NAV (₹8,000) + FD with a year's interest (~₹1,08,243)")
        ok("+" in await pg.locator("#pf-gain").text_content() and await pg.locator("#pf-cover").text_content() == "₹10.00 L", "gain and insurance cover shown")
        ok("Test Bank FD matures in 20 days" in await pg.locator("#pf-due").inner_text() and "Family health renewal due" in await pg.locator("#pf-due").inner_text(), "upcoming maturity and renewal")
        await pg.locator("#pf-add-btn").click(); await pg.locator("#pf-kinds [data-k=fd]").click()
        await pg.locator("#pf-form [name=name]").fill("New FD"); await pg.locator("#pf-form [name=amount]").fill("50000"); await pg.locator("#pf-form [name=rate]").fill("7.5")
        await pg.locator("#pf-form [name=start]").fill(_dt.date.today().isoformat()); await pg.locator("#pf-save").click(); await pg.wait_for_timeout(500)
        ok(await pg.locator(".pf-row").count() == 4 and not await pg.locator("#pf-modal").is_visible(), "add FD to portfolio")
        w = await pg.evaluate("Object.entries(window.__store).filter(([k,v])=>k.startsWith('users/u1/holdings/') && v.name==='New FD').map(([k,v])=>v)")
        ok(w and w[0]["kind"] == "fd" and w[0]["amount"] == 50000 and "units" not in w[0], "FD saved with only FD fields")
        await pg.locator("#pf-add-btn").click()
        await pg.locator("#pf-q").fill("Test Flexi"); await pg.wait_for_timeout(700); await pg.locator("#pf-hits [data-code]").first.click()
        ok((await pg.locator("#pf-form [name=name]").input_value()).startswith("Test Flexi"), "fund search fills the name")
        await pg.keyboard.press("Escape")
        await pg.locator("[data-del]").first.click(); await pg.locator("[data-del]").first.click(); await pg.wait_for_timeout(300)
        ok(await pg.locator(".pf-row").count() == 3, "remove needs a second tap and removes")
        await pg.locator("#pf-tabs [data-t=policy]").click(); ok(await pg.locator(".pf-row").count() == 1, "portfolio type tabs filter")
        await ctx.close()

        # ---- Support menu and pages
        ctx = await ctx_for(b, width=1366); pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(base + "/"); await pg.locator(".sp-dd .dd-toggle").hover(); await pg.wait_for_timeout(300)
        ok(await pg.locator(".sp-menu .sp-item").count() == 10 and await pg.locator(".sp-menu a[href='/support/verify-distributor/']").is_visible(), "Support menu: 10 items in 2 columns")
        for u in ["track", "manage-policies", "preferences", "report-issue", "verify-distributor", "feedback", "call-back", "chat"]:
            r = await pg.goto(base + f"/support/{u}/"); ok(r.status == 200 and await pg.locator("h1").count() == 1, f"support page {u}")
        await pg.goto(base + "/support/verify-distributor/"); ok("ARN-373766" in await pg.locator(".sp-verify").inner_text() and "APRN10835" in await pg.locator(".sp-verify").inner_text(), "verify page shows ARN and APRN")
        await pg.goto(base + "/support/report-issue/")
        f = pg.locator("form[data-kind=support-issue]")
        await f.locator("[name=name]").fill("Ravi K"); await f.locator("[name=phone]").fill("9876501234"); await f.locator("[name=note]").fill("Enquiry not answered yet")
        await f.locator("[name=consent]").check(); await f.locator("button[type=submit]").click(); await pg.wait_for_timeout(700)
        w = await pg.evaluate("Object.entries(window.__store||{}).filter(([k])=>k.startsWith('leads/')).map(([k,v])=>v)")
        ok(any(x.get("form") == "support-issue" and x.get("topic") == "Enquiry not answered" and x.get("note") == "Enquiry not answered yet" for x in w), "report-issue form saves to CRM")
        await pg.goto(base + "/support/"); ok(await pg.locator("#sp-hub .sp-item").count() == 9, "support hub lists help options")
        await pg.goto(base + "/loans/check-eligibility/"); await pg.locator("#el-name").fill("HTXPM4623N"); await pg.locator("#el-phone").fill("9876543210"); await pg.locator("[data-go=type]").click()
        ok("not a PAN" in await pg.locator("#el-e0").text_content() and await pg.locator(".el-step[data-s=start]").is_visible(), "eligibility rejects a PAN typed as name")
        await pg.goto(base + "/support/call-back/"); f = pg.locator("form[data-kind=callback]")
        await f.locator("[name=name]").fill("ABCDE1234F"); await f.locator("[name=phone]").fill("9876501299"); await f.locator("[name=consent]").check(); await f.locator("button[type=submit]").click(); await pg.wait_for_timeout(400)
        w = await pg.evaluate("Object.values(window.__store||{}).filter(v=>v && v.name==='ABCDE1234F').length")
        ok(w == 0 and "ID numbers" in await f.locator(".cf-out").inner_text(), "enquiry forms refuse PAN-like names")
        await ctx.close()

        # ---- layout: no horizontal scroll
        for w in (360, 390, 768, 1366):
            ctx = await ctx_for(b, width=w); pg = await ctx.new_page(); bad = []
            for u in ["/", "/mutual-funds/", "/services/pms/", "/bonds/", "/fixed-deposits/compare-fd-rates/", "/loans/business-loan/", "/insurance/health-insurance/",
                      "/legal/privacy-policy/", "/calculators/", "/admin/", "/account/", "/nps/", "/claims/", "/claims/new/", "/support/", "/loans/", "/credit-score/", "/loans/personal-loan/", "/insurance/compare-insurers/", "/insurance/"]:
                await pg.goto(base + u); await pg.wait_for_timeout(250)
                if await pg.evaluate("document.documentElement.scrollWidth") > w + 1: bad.append(u)
            ok(not bad, f"no horizontal scroll at {w}px {bad}")
            await ctx.close()
        ok(not errs, f"no JavaScript errors {errs[:3]}")
        await b.close()
    print(f"\n{len(PASSES)} passed, {len(FAILS)} failed")
    sys.exit(1 if FAILS else 0)

asyncio.run(main())
