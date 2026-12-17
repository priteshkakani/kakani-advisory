// Kakani Wealth CRM (admin) and referral partner portal.
// Runs on /admin/ and /partner-portal/ only. Uses the Firebase instance set up by assets/auth.js (window.kwFB).
// Access is enforced by Firestore security rules; this file only decides what to show.
const OWNER = "mlWrkruqWTdJG5NnkAsHwpdRCvH3";
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = (t) => String(t ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const PAGE = document.body.dataset.authPage;

const STAGES = [
  ["new", "New"], ["assigned", "Assigned"], ["attempted", "Contact attempted"], ["contacted", "Contacted"], ["qualified", "Qualified"],
  ["meeting", "Meeting scheduled"], ["docs", "Documents pending"], ["submitted", "Application submitted"], ["processing", "Partner processing"],
  ["approved", "Approved"], ["completed", "Disbursed / transaction completed"], ["comm_pending", "Commission pending"], ["comm_received", "Commission received"],
  ["lost", "Lost"], ["not_eligible", "Not eligible"], ["later", "Follow-up later"],
];
const LEGACY = { kyc: "docs", won: "completed" };
const STAGE_LABEL = Object.fromEntries(STAGES);
const CLOSED = ["completed", "comm_pending", "comm_received", "lost", "not_eligible"];
const WON = ["completed", "comm_pending", "comm_received"];
const CONTACTED = ["contacted", "qualified", "meeting", "docs", "submitted", "processing", "approved", ...WON];
const MET = ["meeting", "docs", "submitted", "processing", "approved", ...WON];
const APPLIED = ["submitted", "processing", "approved", ...WON];
const LOST_REASONS = ["Not reachable", "Not interested", "Chose another provider", "Product not available through us", "Not eligible", "Price / rate", "Duplicate", "Spam / test", "Other"];
const ROLES = [["founder", "Founder / super admin"], ["manager", "Sales manager"], ["exec", "Sales executive"], ["referrer", "Referral partner"], ["viewer", "Read-only reporting"]];
const ROLE_LABEL = Object.fromEntries(ROLES);
const PARTNER_CATS = ["Bank", "NBFC", "Housing finance company", "Mutual fund AMC / platform", "Insurance company / intermediary", "SEBI-registered OBPP", "Stockbroker / DP", "PFRDA POP", "Other"];
const AGREEMENT = ["Not started", "In discussion", "Agreement signed", "Expired", "Terminated"];
const COMM_STATUS = ["Expected", "Invoiced", "Received", "Partly received", "Clawed back", "Written off"];

const TEMPLATES = [
  ["ack", "Enquiry acknowledgement", "Hi {first}, thank you for your enquiry with Kakani Wealth (ref {ref}). I'm {me}. When is a good time for a short call?"],
  ["confirm", "Consultation confirmation", "Hi {first}, confirming our call on {meeting}. Google Meet link or phone, as you prefer. Ref {ref}. – {me}, Kakani Wealth"],
  ["docs", "Document checklist", "Hi {first}, for the next step please keep these ready: PAN, Aadhaar (for KYC through the official process), a cancelled cheque and a recent photo. Please do not send OTPs or passwords to anyone. Ref {ref}."],
  ["status", "Application status", "Hi {first}, a quick update on your application (ref {ref}): it is now at the \"{stage}\" stage. I'll update you as soon as it moves. – {me}"],
  ["remind", "Meeting reminder", "Hi {first}, a reminder of our call on {meeting}. Reply here if you need to change the time. – {me}, Kakani Wealth"],
  ["service", "Service request acknowledgement", "Hi {first}, we have received your service request (ref {ref}) and will update you within 2 working days."],
  ["renewal", "Renewal reminder", "Hi {first}, a reminder that a renewal or maturity you asked us to track is coming up. Would you like to discuss options? Reply STOP to stop these reminders."],
  ["feedback", "Review request", "Hi {first}, thank you for working with Kakani Wealth. If you have two minutes, an honest review on Google helps other investors: https://kakaniwealth.com/review/ — positive or critical, all feedback is welcome."],
];

const PLAYBOOK_DEFAULT = [
  ["New lead", "1. Open the lead within 2 working hours. 2. Check the duplicate flag. 3. Assign an owner. 4. Call; if no answer, send the acknowledgement template and mark Contact attempted with a follow-up for tomorrow."],
  ["Discovery call", "Introduce yourself and Kakani Wealth's role (distributor, ARN-373766). Ask what they want to achieve, by when, amount range, existing investments or loans, and how they prefer to be contacted. Do not recommend a product on the first call without understanding their needs. Note everything in the lead's activity."],
  ["Qualifying", "Qualified = clear need, product is ACTIVE or PARTNER_ENABLED, customer is likely eligible (KYC possible, minimums met), and they want a follow-up. If the product is enquiry-only, say so honestly and mark Follow-up later."],
  ["Booking a consultation", "Send the Google Calendar booking link (Talk to Pritesh page) or book the slot yourself; set Meeting scheduled with the date; send the confirmation template."],
  ["Follow-up", "Every open lead must have a follow-up date. Never leave a lead in New for more than 24 hours. After 3 unanswered attempts over 10 days, mark Lost (Not reachable)."],
  ["Documenting consent", "Website and bot leads carry a stored consent version and time. For leads you add by hand, record in the activity how and when the customer agreed to be contacted. For partner products, record their consent to share details with the named partner before sharing."],
  ["Submitting to partners", "Only for PARTNER_ENABLED products with a signed agreement in the Partners tab. Enter the partner's application reference in the lead, set Application submitted, and add the expected commission in Commissions."],
  ["Tracking approvals", "Check partner portals weekly; move leads through Partner processing, Approved and Disbursed / transaction completed; record the transaction value."],
  ["Tracking commission", "When a transaction completes, set Commission pending. When the payout arrives, record the amount and date in Commissions and set Commission received. Record clawbacks as negative entries with a reason."],
  ["Complaints", "Acknowledge within 2 working days, log in the lead activity with type Complaint, resolve within 21 days, and give the escalation routes on the Grievance Redressal page."],
  ["Reviews", "Ask for a Google review only after a completed, satisfactory interaction, using the feedback template. Never offer anything in return and never write reviews for customers."],
  ["Referrals", "Ask satisfied customers if anyone they know may benefit. Referral partners submit through the partner portal; never pay mutual fund commission to non-ARN holders."],
  ["Script: mutual funds", "\"I'm an AMFI-registered mutual fund distributor. I'll explain how the schemes work, their risks and costs, including that regular plans pay me a trail commission and direct plans are cheaper. The decision is yours.\" Ask goal, horizon, comfort with ups and downs. Never promise returns."],
  ["Script: loans", "\"Right now we don't have lender agreements, so I can only note your requirement and explain eligibility and documents. I can't promise approval or a rate.\" Ask amount, purpose, business vintage, turnover and existing EMIs."],
  ["Script: bonds and corporate FDs", "\"These are offered through a SEBI-registered online bond platform. They are not bank deposits and are not insured; returns depend on the issuer.\" Walk through rating, maturity, yield, security and liquidity before anything else."],
  ["Script: insurance", "\"We are not an insurance intermediary, so I can't quote or sell a policy. I can explain how cover works so you can buy from an insurer or registered intermediary.\" Never collect premium or medical records."],
];

const fmtDate = (ts) => (ts && ts.seconds ? new Date(ts.seconds * 1000).toLocaleString("en-IN", { day: "2-digit", month: "short", year: "numeric", hour: "2-digit", minute: "2-digit" }) : "");
const ymd = (d) => d.toLocaleDateString("en-CA"); // local (IST) calendar date, YYYY-MM-DD
const day = (ts) => (ts && ts.seconds ? ymd(new Date(ts.seconds * 1000)) : "");
const today = () => ymd(new Date());
const plusDays = (n) => ymd(new Date(Date.now() + n * 864e5));
const inr = (n) => (n == null || n === "" || isNaN(+n) ? "–" : "₹" + Math.round(+n).toLocaleString("en-IN"));
const num = (v) => (v === "" || v == null || isNaN(+v) ? null : +v);
const pct = (a, b) => (b ? Math.round((a / b) * 100) + "%" : "No data yet");
const digits = (p) => String(p || "").replace(/\D/g, "").slice(-10);
const ownerDefaultName = "Pritesh Kakani";

let RATES = [], FB, me = null, role = "", myName = "", LEADS = [], STAFF = [], PARTNERS = [], COMMS = [], AUDIT = [], EVENTS = [], PRODUCTS = {}, FINANCE = {}, PLAYBOOK = null;
let FILTER = { stage: "", due: false, q: "", product: "", city: "", owner: "", src: "" }, unsub = null, firstSnap = true;

const can = {
  manage: () => ["founder", "manager"].includes(role),
  founder: () => role === "founder",
  edit: () => ["founder", "manager", "exec"].includes(role),
  report: () => ["founder", "manager", "viewer"].includes(role),
};

function init(fb) {
  FB = fb;
  if (!fb.user) { location.replace(`/login/?next=${location.pathname}`); return; }
  if (me && me.uid === fb.user.uid) return;
  me = fb.user;
  resolveRole().then(() => (PAGE === "admin" ? startAdmin() : startPortal())).catch((e) => showDenied(e));
}
if (window.kwFB) init(window.kwFB);
document.addEventListener("kw:auth", (e) => init(e.detail));

async function resolveRole() {
  const { FS, db } = FB;
  if (me.uid === OWNER) { role = "founder"; myName = me.displayName || ownerDefaultName; return; }
  let s = await FS.getDoc(FS.doc(db, "staff", me.uid)).catch(() => null);
  if ((!s || !s.exists()) && me.email) {
    const inv = await FS.getDoc(FS.doc(db, "invites", me.email)).catch(() => null);
    if (inv && inv.exists()) {
      await FS.setDoc(FS.doc(db, "staff", me.uid), { role: inv.data().role, name: inv.data().name || me.displayName || me.email, email: me.email, active: true, createdAt: FS.serverTimestamp() });
      await audit("staff.claim", me.uid, `Claimed invited role ${inv.data().role}`);
      s = await FS.getDoc(FS.doc(db, "staff", me.uid));
    }
  }
  if (s && s.exists() && s.data().active) { role = s.data().role; myName = s.data().name || me.displayName || me.email; }
}

function showDenied() {
  $("#crm-loading").hidden = true;
  const d = $("#crm-denied"); d.hidden = false;
  $("#crm-denied-email").textContent = me ? me.email || me.uid : "";
}

async function audit(action, target, detail) {
  const { FS, db } = FB;
  try { await FS.addDoc(FS.collection(db, "audit"), { actor: me.uid, actorName: String(myName || "").slice(0, 80), action, target: String(target).slice(0, 80), detail: String(detail || "").slice(0, 600), at: FS.serverTimestamp() }); } catch (e) { console.warn("audit", e); }
}

function toast(t, bad) {
  const el = $("#crm-toast"); if (!el) return;
  el.textContent = t; el.className = "crm-toast" + (bad ? " bad" : ""); el.hidden = false;
  clearTimeout(toast.t); toast.t = setTimeout(() => (el.hidden = true), 2600);
}
const nice = (e) => (e && e.code === "permission-denied" ? "You don't have permission to do that." : "Could not save. Check your connection and try again.");

/* ======================================================================= ADMIN */
async function startAdmin() {
  if (!role || role === "referrer") return role === "referrer" ? location.replace("/partner-portal/") : showDenied();
  const { FS, db } = FB;
  $("#crm-loading").hidden = true; $("#crm").hidden = false;
  $("#crm-who").textContent = `${myName} · ${ROLE_LABEL[role]}`;
  $$("[data-need]").forEach((el) => (el.hidden = !el.dataset.need.split(" ").some((r) => r === role)));
  const loads = [
    FS.getDocs(FS.collection(db, "staff")).then((s) => (STAFF = s.docs.map((d) => ({ uid: d.id, ...d.data() })))).catch(() => {}),
    FS.getDoc(FS.doc(db, "config", "products")).then((s) => (PRODUCTS = s.exists() ? s.data().items || {} : {})).catch(() => {}),
    FS.getDocs(FS.collection(db, "rates")).then((s) => (RATES = s.docs.map((d) => ({ id: d.id, ...d.data() })))).catch(() => {}),
    FS.getDoc(FS.doc(db, "config", "playbook")).then((s) => (PLAYBOOK = s.exists() && Array.isArray(s.data().sections) ? s.data().sections.map((x) => [x.h, x.t]) : null)).catch(() => {}),
  ];
  if (can.report()) loads.push(
    FS.getDocs(FS.collection(db, "partners")).then((s) => (PARTNERS = s.docs.map((d) => ({ id: d.id, ...d.data() })))).catch(() => {}),
    FS.getDocs(FS.collection(db, "commissions")).then((s) => (COMMS = s.docs.map((d) => ({ id: d.id, ...d.data() })))).catch(() => {}),
    FS.getDoc(FS.doc(db, "config", "finance")).then((s) => (FINANCE = s.exists() ? s.data().months || {} : {})).catch(() => {}),
    FS.getDocs(FS.query(FS.collection(db, "events"), FS.where("createdAt", ">=", FS.Timestamp.fromMillis(Date.now() - 30 * 864e5)), FS.limit(5000))).then((s) => (EVENTS = s.docs.map((d) => d.data()))).catch(() => {}),
  );
  if (can.manage()) loads.push(FS.getDocs(FS.query(FS.collection(db, "audit"), FS.orderBy("at", "desc"), FS.limit(300))).then((s) => (AUDIT = s.docs.map((d) => d.data()))).catch(() => {}));
  await Promise.all(loads);
  const q = role === "exec" ? FS.query(FS.collection(db, "leads"), FS.where("assignedTo", "==", me.uid)) : FS.query(FS.collection(db, "leads"), FS.orderBy("createdAt", "desc"), FS.limit(3000));
  unsub = FS.onSnapshot(q, (snap) => {
    const before = new Set(LEADS.map((l) => l.id));
    LEADS = snap.docs.map((d) => { const x = { id: d.id, stage: "new", ...d.data() }; x.stage = LEGACY[x.stage] || x.stage; return x; })
      .sort((a, b) => (b.createdAt?.seconds || 0) - (a.createdAt?.seconds || 0));
    if (!firstSnap) {
      const fresh = LEADS.filter((l) => !before.has(l.id));
      if (fresh.length) notifyNew(fresh);
    }
    firstSnap = false;
    renderAll();
  }, (e) => { console.error(e); showDenied(e); });
  bindAdmin();
  startExtra();
  if ("Notification" in window && Notification.permission === "default") $("#crm-notify").hidden = false;
}

function notifyNew(fresh) {
  toast(`${fresh.length} new enquir${fresh.length > 1 ? "ies" : "y"}`);
  document.title = `(${fresh.length}) New lead · Kakani Wealth CRM`;
  // The notification carries no customer details: only a pointer to open the CRM.
  if ("Notification" in window && Notification.permission === "granted") { try { new Notification("Kakani Wealth: new enquiry", { body: "Open the CRM to view it.", tag: "kw-lead" }); } catch (e) {} }
}

const staffName = (uid) => (uid === OWNER ? ownerDefaultName : (STAFF.find((s) => s.uid === uid) || {}).name || "");
const assignable = () => [{ uid: OWNER, name: ownerDefaultName, role: "founder" }].concat(STAFF.filter((s) => s.active && ["founder", "manager", "exec"].includes(s.role) && s.uid !== OWNER));
const productOf = (l) => l.product || l.interest || l.topic || l.purpose || l.form || "Enquiry";
const dupMap = () => { const m = {}; LEADS.forEach((l) => { const k = l.phoneKey || digits(l.phone); if (k) (m[k] = m[k] || []).push(l.id); }); return m; };
const isDue = (l) => !CLOSED.includes(l.stage) && ((l.followUp && l.followUp <= today()) || (!l.followUp && ["new", "assigned"].includes(l.stage)));

function renderAll() {
  renderDash(); renderPipelineBar(); renderLeads(); renderReminders();
  if (can.report()) { renderPartners(); renderComms(); renderSources(); }
  if (can.founder()) { renderProducts(); renderTeam(); renderFinance(); }
  if (can.manage()) renderAudit();
  renderPlaybook(); renderTemplates();
  if (can.manage()) renderRates();
}

/* ---------- deposit rates ---------- */
const RATE_CATS = ["Public sector bank", "Private bank", "Small finance bank", "Post Office", "Corporate"];
const rateStale = (r) => !r.checked || (r.validUntil && today() > r.validUntil) || (Date.now() - new Date(r.checked + "T00:00:00")) / 864e5 > 45;
function renderRates() {
  const rows = RATES.slice().sort((a, b) => RATE_CATS.indexOf(a.category) - RATE_CATS.indexOf(b.category) || String(a.issuer).localeCompare(b.issuer));
  $("#crm-rates").innerHTML = rows.length ? rows.map((r) => `<tr><td><b>${esc(r.issuer)}</b></td><td>${esc(r.category)}</td><td>${esc(r.tenure)}</td><td class="num">${r.general != null ? esc(r.general) + "%" : "–"}</td><td class="num">${r.senior != null ? esc(r.senior) + "%" : "–"}</td>
    <td>${r.sourceUrl ? `<a href="${esc(r.sourceUrl)}" target="_blank" rel="noopener">${esc(r.source || "link")}</a>` : esc(r.source || "")}${r.verified ? "" : ' <span class="crm-warn">unverified</span>'}</td><td>${esc(r.checked || "")}</td>
    <td>${r.active === false ? "Hidden" : rateStale(r) ? '<span class="crm-dup">Stale: shows "verify"</span>' : "Live"}</td><td><button type="button" class="link-btn" data-rate="${r.id}">Edit</button></td></tr>`).join("")
    : '<tr><td colspan="9">No rates in the database yet, so the website shows its built-in defaults. Click "Load current website defaults" to start editing them here.</td></tr>';
}
function rateForm(r = {}) {
  const f = (k, label, type = "text", extra = "") => `<label>${label}<input name="${k}" type="${type}" value="${esc(r[k] ?? "")}" ${extra}></label>`;
  openModal(r.id ? "Edit deposit rate" : "Add deposit rate", `<form id="crm-rate-form" class="crm-grid" data-id="${r.id || ""}">
    ${f("issuer", "Bank or issuer", "text", 'required maxlength="80"')}
    <label>Category<select name="category">${RATE_CATS.map((c) => `<option${c === r.category ? " selected" : ""}>${c}</option>`).join("")}</select></label>
    ${f("tenure", "Tenure", "text", 'required maxlength="60"')}
    ${f("general", "Regular rate % p.a.", "number", 'step="0.01" min="0" max="20"')}${f("senior", "Senior citizen rate % p.a.", "number", 'step="0.01" min="0" max="20"')}
    ${f("minDeposit", "Minimum deposit", "text", 'maxlength="60"')}${f("payout", "Payout frequency", "text", 'maxlength="80"')}
    ${f("premature", "Premature withdrawal", "text", 'maxlength="120"')}${f("dicgc", "Deposit insurance (DICGC)", "text", 'maxlength="120"')}
    ${f("source", "Source name", "text", 'required maxlength="160"')}${f("sourceUrl", "Source link", "url", 'maxlength="300"')}
    ${f("checked", "Date checked", "date", "required")}${f("validUntil", "Valid until (optional)", "date")}
    <label class="crm-wide">Note<input name="note" maxlength="200" value="${esc(r.note || "")}"></label>
    <label><span><input type="checkbox" name="verified" ${r.verified ? "checked" : ""}> Verified on the issuer's site or an official notification</span></label>
    <label><span><input type="checkbox" name="active" ${r.active === false ? "" : "checked"}> Show on website</span></label>
    <div class="crm-wide crm-row"><button class="btn btn-accent" type="submit">Save rate</button>${r.id && can.founder() ? '<button type="button" class="link-btn crm-danger" id="crm-rate-del">Delete</button>' : ""}</div></form>`);
}

/* ---------- dashboard ---------- */
function renderDash() {
  const t = today(), n = LEADS.length;
  const count = (f) => LEADS.filter(f).length;
  const sumComm = (f) => COMMS.filter(f).reduce((a, c) => a + (+c.amount || 0), 0);
  const expected = sumComm((c) => c.kind !== "received" && c.kind !== "clawback");
  const received = sumComm((c) => c.kind === "received");
  const clawed = sumComm((c) => c.kind === "clawback");
  const qualified = count((l) => ["qualified", ...MET].includes(l.stage));
  const won = count((l) => WON.includes(l.stage));
  const value = (re) => LEADS.filter((l) => WON.includes(l.stage) && re.test(productOf(l) + " " + (l.form || ""))).reduce((a, l) => a + (+l.txnValue || 0), 0);
  const spend = Object.values(FINANCE).reduce((a, m) => a + (+m.spend || 0), 0);
  const opex = Object.values(FINANCE).reduce((a, m) => a + (+m.opex || 0), 0);
  const tiles = [
    ["Total enquiries", n || "No data yet"], ["New today", count((l) => day(l.createdAt) === t)], ["Qualified", qualified],
    ["Contact rate", pct(count((l) => CONTACTED.includes(l.stage)), n)], ["Consultation rate", pct(count((l) => MET.includes(l.stage)), n)],
    ["Application rate", pct(count((l) => APPLIED.includes(l.stage)), n)], ["Conversion rate", pct(won, n)],
    ["Follow-ups due", count(isDue)],
  ];
  if (can.report()) tiles.push(
    ["Loan disbursal value", value(/loan/i) ? inr(value(/loan/i)) : "No data yet"],
    ["MF assets gathered (recorded)", value(/mutual|sip|invest|elss/i) ? inr(value(/mutual|sip|invest|elss/i)) : "No data yet"],
    ["Bond / corporate FD value", value(/bond|fd|fixed/i) ? inr(value(/bond|fd|fixed/i)) : "No data yet"],
    ["Commission expected", expected ? inr(expected) : "No data yet"], ["Commission received", received ? inr(received) : "No data yet"],
    ["Clawbacks", clawed ? inr(clawed) : "No data yet"], ["Outstanding payouts", expected ? inr(expected - received) : "No data yet"],
    ["Marketing spend (total)", spend ? inr(spend) : "No data yet"], ["Cost per qualified lead", spend && qualified ? inr(spend / qualified) : "No data yet"],
    ["Cost per converted customer", spend && won ? inr(spend / won) : "No data yet"], ["Operating expenses (total)", opex ? inr(opex) : "No data yet"],
    ["WhatsApp clicks (30 days)", EVENTS.filter((e) => e.type === "wa_click").length || "No data yet"],
  );
  renderFlow();
  $("#crm-tiles").innerHTML = tiles.map(([k, v]) => `<div><span>${k}</span><b${v === "No data yet" ? ' class="nd"' : ""}>${esc(v)}</b></div>`).join("");
  const group = (fn) => { const m = {}; LEADS.forEach((l) => { const k = fn(l) || "Unknown"; m[k] = (m[k] || 0) + 1; }); return Object.entries(m).sort((a, b) => b[1] - a[1]).slice(0, 12); };
  const table = (rows) => rows.length ? rows.map(([k, v]) => `<tr><td>${esc(k)}</td><td>${v}</td></tr>`).join("") : '<tr><td colspan="2">No data yet</td></tr>';
  $("#crm-by-product").innerHTML = table(group(productOf));
  $("#crm-by-city").innerHTML = table(group((l) => (l.city || "").trim().replace(/\b\w/g, (c) => c.toUpperCase())));
  const per = {}; LEADS.forEach((l) => { const k = l.assignedTo ? staffName(l.assignedTo) || "Unknown" : "Unassigned"; per[k] = per[k] || { n: 0, c: 0, w: 0 }; per[k].n++; if (CONTACTED.includes(l.stage)) per[k].c++; if (WON.includes(l.stage)) per[k].w++; });
  $("#crm-by-person").innerHTML = Object.entries(per).map(([k, v]) => `<tr><td>${esc(k)}</td><td>${v.n}</td><td>${pct(v.c, v.n)}</td><td>${v.w}</td></tr>`).join("") || '<tr><td colspan="4">No data yet</td></tr>';
  const rev = {}; COMMS.filter((c) => c.kind === "received" || c.kind === "clawback").forEach((c) => { const k = c.product || "Other"; rev[k] = (rev[k] || 0) + (+c.amount || 0) * (c.kind === "clawback" ? -1 : 1); });
  $("#crm-rev").innerHTML = Object.entries(rev).map(([k, v]) => `<tr><td>${esc(k)}</td><td>${inr(v)}</td></tr>`).join("") || '<tr><td colspan="2">No data yet</td></tr>';
}

/* ---------- lead flow (daily trend, response time, sources) ---------- */
const isTestLead = (l) => l.isTest === true || /^test\b/i.test(String(l.name || "").trim());
function renderFlow() {
  const box = $("#crm-flow"); if (!box) return;
  const real = LEADS.filter((l) => !isTestLead(l)), tests = LEADS.length - real.length;
  const secs = (l) => l.createdAt?.seconds || 0, now = Date.now() / 1000;
  const inDays = (d) => real.filter((l) => secs(l) >= now - d * 86400).length;
  const resp = real.filter((l) => l.firstContactAt && secs(l)).map((l) => (new Date(l.firstContactAt) / 1000 - secs(l)) / 60).filter((m) => m >= 0).sort((a, b) => a - b);
  const med = resp.length ? resp[Math.floor(resp.length / 2)] : null;
  const fmtMin = (m) => (m == null ? "No data yet" : m < 60 ? Math.round(m) + " min" : m < 1440 ? (m / 60).toFixed(1) + " h" : (m / 1440).toFixed(1) + " days");
  const in10 = resp.length ? pct(resp.filter((m) => m <= 10).length, resp.length) : "No data yet";
  const waiting = real.filter((l) => ["new", "assigned"].includes(l.stage)).length;
  const tiles = [["Leads today", real.filter((l) => day(l.createdAt) === today()).length], ["Last 7 days", inDays(7)], ["Last 30 days", inDays(30)],
    ["Median first response", fmtMin(med)], ["Contacted within 10 min", in10], ["Waiting for first call", waiting]];
  const days = [...Array(30)].map((_, i) => ymd(new Date(Date.now() - (29 - i) * 864e5)));
  const per = days.map((d) => real.filter((l) => day(l.createdAt) === d).length), mx = Math.max(1, ...per);
  const bars = days.map((d, i) => `<div class="crm-bar" title="${d}: ${per[i]} lead${per[i] === 1 ? "" : "s"}"><i style="height:${Math.round((per[i] / mx) * 100)}%"></i>${per[i] ? `<b>${per[i]}</b>` : ""}</div>`).join("");
  const grp = (fn) => { const m = {}; real.filter((l) => secs(l) >= now - 30 * 86400).forEach((l) => { const k = fn(l) || "Unknown"; m[k] = (m[k] || 0) + 1; }); return Object.entries(m).sort((a, b) => b[1] - a[1]).slice(0, 8); };
  const tbl = (h, rows) => `<table class="adm-table"><thead><tr><th>${h}</th><th>Leads (30d)</th></tr></thead><tbody>${rows.length ? rows.map(([k, v]) => `<tr><td>${esc(k)}</td><td>${v}</td></tr>`).join("") : '<tr><td colspan="2">No data yet</td></tr>'}</tbody></table>`;
  const funnel = STAGES.map(([k, lab]) => [lab, real.filter((l) => l.stage === k).length]).filter(([, v]) => v);
  box.innerHTML = `<div class="adm-stats crm-tiles">${tiles.map(([k, v]) => `<div><span>${k}</span><b${v === "No data yet" ? ' class="nd"' : ""}>${esc(v)}</b></div>`).join("")}</div>
    <h3 class="sub-h">Leads per day (last 30 days)</h3><div class="crm-bars" role="img" aria-label="Leads per day, last 30 days">${bars}</div>
    <div class="crm-bars-x"><span>${days[0].slice(5)}</span><span>${days[29].slice(5)}</span></div>
    <div class="crm-cols3"><div><h3 class="sub-h">By source</h3>${tbl("Source", grp((l) => [l.src || "direct", l.medium].filter((x) => x && x !== "none").join(" / ")))}</div>
    <div><h3 class="sub-h">By form</h3>${tbl("Form", grp((l) => l.form))}</div>
    <div><h3 class="sub-h">By landing page</h3>${tbl("Page", grp((l) => l.landing || l.page))}</div></div>
    <h3 class="sub-h">Pipeline now</h3>${funnel.length ? `<div class="crm-funnel">${funnel.map(([k, v]) => `<div><span>${esc(k)}</span><i style="width:${Math.max(4, Math.round((v / Math.max(...funnel.map((f) => f[1]))) * 100))}%"></i><b>${v}</b></div>`).join("")}</div>` : '<p class="small-note">No data yet</p>'}
    <p class="small-note">Test leads (name starting with "TEST") are left out of these numbers${tests ? ` (${tests} hidden)` : ""}. Response time counts from the enquiry to the first call, WhatsApp, email or meeting you log in the lead's activity.</p>`;
}

/* ---------- reminders ---------- */
function renderReminders() {
  const t = today(), tom = plusDays(1), old = (l, h) => (l.createdAt?.seconds || 0) < Date.now() / 1000 - h * 3600;
  const upd = (l, d) => ((l.updatedAt || l.createdAt)?.seconds || 0) < Date.now() / 1000 - d * 86400;
  const groups = [
    ["New lead not contacted (24h+)", LEADS.filter((l) => ["new", "assigned"].includes(l.stage) && old(l, 24))],
    ["Follow-up due today or overdue", LEADS.filter((l) => !CLOSED.includes(l.stage) && l.followUp && l.followUp <= t)],
    ["Meeting tomorrow", LEADS.filter((l) => l.meetingAt && l.meetingAt.slice(0, 10) === tom)],
    ["Documents pending (3 days+)", LEADS.filter((l) => l.stage === "docs" && upd(l, 3))],
    ["Application pending (5 days+)", LEADS.filter((l) => l.stage === "submitted" && upd(l, 5))],
    ["Partner has not updated (7 days+)", LEADS.filter((l) => l.stage === "processing" && upd(l, 7))],
    ["Commission pending", LEADS.filter((l) => l.stage === "comm_pending")],
  ];
  $("#crm-reminders").innerHTML = groups.map(([k, rows]) => `<details class="crm-rem"${rows.length ? " open" : ""}><summary>${k} <b>${rows.length}</b></summary>${rows.length ? "<ul>" + rows.slice(0, 30).map((l) => `<li><button type="button" class="link-btn" data-open="${l.id}">${esc(l.name)}</button> · ${esc(productOf(l))} · ${esc(STAGE_LABEL[l.stage] || l.stage)}${l.followUp ? " · due " + esc(l.followUp) : ""}</li>`).join("") + "</ul>" : '<p class="small-note">Nothing here.</p>'}</details>`).join("");
}

/* ---------- pipeline list ---------- */
function renderPipelineBar() {
  $("#crm-stages").innerHTML = [["", "All"]].concat(STAGES).map(([k, l]) => `<button type="button" class="adm-stage${FILTER.stage === k && !FILTER.due ? " is-on" : ""}" data-stage="${k}">${l}<b>${k ? LEADS.filter((x) => x.stage === k).length : LEADS.length}</b></button>`).join("")
    + `<button type="button" class="adm-stage adm-due${FILTER.due ? " is-on" : ""}" data-due="1">Follow-ups due<b>${LEADS.filter(isDue).length}</b></button>`;
  const fill = (sel, vals, label) => { const cur = $(sel).value; $(sel).innerHTML = `<option value="">${label}</option>` + vals.map((v) => `<option${v === cur ? " selected" : ""}>${esc(v)}</option>`).join(""); };
  fill("#f-product", [...new Set(LEADS.map(productOf))].sort(), "All products");
  fill("#f-city", [...new Set(LEADS.map((l) => (l.city || "").trim()).filter(Boolean))].sort(), "All cities");
  fill("#f-src", [...new Set(LEADS.map((l) => l.src || "direct"))].sort(), "All sources");
  const cur = $("#f-owner").value;
  $("#f-owner").innerHTML = '<option value="">All salespeople</option><option value="__none"' + (cur === "__none" ? " selected" : "") + ">Unassigned</option>" + assignable().map((s) => `<option value="${s.uid}"${s.uid === cur ? " selected" : ""}>${esc(s.name)}</option>`).join("");
}
function filtered() {
  const q = FILTER.q.toLowerCase();
  return LEADS.filter((l) => (!FILTER.stage || l.stage === FILTER.stage) && (!FILTER.due || isDue(l))
    && (!FILTER.product || productOf(l) === FILTER.product) && (!FILTER.city || (l.city || "").trim() === FILTER.city)
    && (!FILTER.src || (l.src || "direct") === FILTER.src)
    && (!FILTER.owner || (FILTER.owner === "__none" ? !l.assignedTo : l.assignedTo === FILTER.owner))
    && (!q || [l.name, l.phone, l.email, l.city, productOf(l), l.leadId, l.id, l.partnerRef].join(" ").toLowerCase().includes(q)));
}
function renderLeads() {
  const rows = filtered(), dups = dupMap(), t = today();
  $("#crm-count").textContent = rows.length + " shown";
  $("#crm-body").innerHTML = rows.slice(0, 500).map((l) => {
    const dupN = (dups[l.phoneKey || digits(l.phone)] || []).length;
    return `<tr class="${isDue(l) ? "adm-overdue" : ""}" data-id="${l.id}">
      <td>${fmtDate(l.createdAt)}<br><small class="crm-ref">${esc(l.leadId || l.id.slice(0, 8))}</small></td>
      <td><button type="button" class="link-btn crm-name" data-open="${l.id}">${esc(l.name)}</button>${dupN > 1 ? ` <span class="crm-dup" title="Same mobile number on ${dupN} enquiries">Duplicate ×${dupN}</span>` : ""}<br><small>${esc(l.city || "")}</small></td>
      <td>${esc(productOf(l))}<br><small>${esc(l.page || "")}</small></td>
      <td>${esc(l.src || "direct")}<br><small>${esc([l.medium, l.campaign, l.channel].filter(Boolean).join(" · "))}</small></td>
      <td>${esc(STAGE_LABEL[l.stage] || l.stage)}</td>
      <td>${esc(l.assignedTo ? staffName(l.assignedTo) : "Unassigned")}</td>
      <td>${esc(l.followUp || (["new", "assigned"].includes(l.stage) ? "today" : ""))}</td></tr>`;
  }).join("") || `<tr><td colspan="7">${LEADS.length ? "No enquiries match these filters." : "No data yet. Enquiries from the website appear here automatically."}</td></tr>`;
}

/* ---------- lead detail drawer ---------- */
async function openLead(id) {
  const l = LEADS.find((x) => x.id === id); if (!l) return;
  const d = $("#crm-drawer"); d.hidden = false; d.dataset.id = id;
  const ro = !can.edit();
  const opt = (arr, cur) => arr.map(([k, v]) => `<option value="${k}"${k === cur ? " selected" : ""}>${esc(v)}</option>`).join("");
  const wa = `https://wa.me/${digits(l.phone).length === 10 ? "91" + digits(l.phone) : String(l.phone).replace(/\D/g, "")}`;
  const consent = l.consent ? `Consent ${esc(l.consentVersion || "")} at ${fmtDate(l.consentAt)}${l.partnerConsent != null ? ` · partner sharing: ${l.partnerConsent ? "yes" : "no"}` : ""}` : (l.createdBy ? "Added by staff: record how consent was given in the activity" : "Legacy enquiry (consent checkbox, version not recorded)");
  const details = ["email", "country", "amount", "mode", "loan_amount", "tenure", "employment", "income", "offer", "cover", "age", "time", "contact_pref", "note", "referrerName", "landing", "referrer"]
    .filter((k) => l[k]).map((k) => `<tr><th>${esc(k.replace(/_/g, " "))}</th><td>${esc(l[k])}</td></tr>`).join("");
  $("#crm-drawer-body").innerHTML = `
    <header class="crm-dh"><div><h2>${esc(l.name)}</h2><p>${esc(productOf(l))} · <span class="crm-ref">${esc(l.leadId || l.id)}</span></p></div><button type="button" class="crm-x" id="crm-close" aria-label="Close">×</button></header>
    <p class="crm-contact"><a href="tel:${esc(l.phone)}">${esc(l.phone)}</a> · <a href="${wa}" target="_blank" rel="noopener">WhatsApp</a>${l.email ? ` · <a href="mailto:${esc(l.email)}">${esc(l.email)}</a>` : ""} · ${esc(l.city || "")}</p>
    <p class="small-note">${consent}. Source: ${esc(l.src || "direct")} ${esc([l.medium, l.campaign].filter(Boolean).join(" / "))} · ${fmtDate(l.createdAt)}</p>
    ${details ? `<div class="table-wrap"><table class="mk-table crm-kv"><tbody>${details}</tbody></table></div>` : ""}
    <form id="crm-lead-form" class="crm-grid">
      <label>Stage<select name="stage" ${ro ? "disabled" : ""}>${opt(STAGES, l.stage)}</select></label>
      <label>Assigned to<select name="assignedTo" ${can.manage() ? "" : "disabled"}><option value="">Unassigned</option>${assignable().map((s) => `<option value="${s.uid}"${s.uid === l.assignedTo ? " selected" : ""}>${esc(s.name)}</option>`).join("")}</select></label>
      <label>Follow-up date<input type="date" name="followUp" value="${esc(l.followUp || "")}" ${ro ? "disabled" : ""}></label>
      <label>Meeting<input type="datetime-local" name="meetingAt" value="${esc(l.meetingAt || "")}" ${ro ? "disabled" : ""}></label>
      <label>Priority<select name="priority" ${ro ? "disabled" : ""}>${opt([["", "Normal"], ["high", "High"], ["low", "Low"]], l.priority || "")}</select></label>
      <label>Lost / not-eligible reason<select name="lostReason" ${ro ? "disabled" : ""}><option value=""></option>${LOST_REASONS.map((r) => `<option${r === l.lostReason ? " selected" : ""}>${r}</option>`).join("")}</select></label>
      <label>Partner<select name="partnerId" ${can.manage() ? "" : "disabled"}><option value="">None</option>${PARTNERS.map((p) => `<option value="${p.id}"${p.id === l.partnerId ? " selected" : ""}>${esc(p.name)}</option>`).join("")}</select></label>
      <label>Partner application ref<input name="partnerRef" maxlength="60" value="${esc(l.partnerRef || "")}" ${ro ? "disabled" : ""}></label>
      <label>Transaction / disbursal value (₹)<input name="txnValue" type="number" min="0" step="1" value="${esc(l.txnValue ?? "")}" ${ro ? "disabled" : ""}></label>
      <label class="crm-wide">Next action<input name="nextAction" maxlength="200" value="${esc(l.nextAction || "")}" ${ro ? "disabled" : ""}></label>
      ${ro ? "" : '<div class="crm-wide crm-row"><button class="btn btn-accent" type="submit">Save changes</button><a class="text-link" id="crm-cal" target="_blank" rel="noopener">Add follow-up to Google Calendar</a></div>'}
    </form>
    ${ro ? "" : `<form id="crm-act-form" class="crm-act-form"><select name="type"><option value="call">Call</option><option value="meeting">Meeting</option><option value="note">Note</option><option value="whatsapp">WhatsApp</option><option value="email">Email</option><option value="complaint">Complaint</option><option value="consent">Consent record</option></select>
      <input name="text" maxlength="1000" placeholder="What happened? e.g. Called, discussed SIP of ₹10k, sending scheme info" required><button class="btn btn-primary" type="submit">Log</button></form>`}
    <div class="crm-tpl-row">${TEMPLATES.map(([k, n]) => `<button type="button" class="chip" data-tpl="${k}">${n}</button>`).join("")}</div>
    ${can.manage() ? `<p><button type="button" class="link-btn" id="crm-add-comm">+ Record commission for this lead</button></p>` : ""}
    <h3 class="sub-h">Activity</h3><ol class="crm-activity" id="crm-activity"><li>Loading…</li></ol>
    ${can.founder() ? '<p><button type="button" class="link-btn crm-danger" id="crm-del">Delete this enquiry (test or spam only)</button></p>' : ""}`;
  const cal = $("#crm-cal");
  if (cal) { const f = (l.followUp || today()).replace(/-/g, ""); cal.href = `https://calendar.google.com/calendar/render?action=TEMPLATE&text=${encodeURIComponent("Follow up: " + l.name + " (" + (l.leadId || "") + ")")}&dates=${f}/${f}&details=${encodeURIComponent("https://kakaniwealth.com/admin/")}`; }
  loadActivity(id);
}
async function loadActivity(id) {
  const { FS, db } = FB;
  try {
    const s = await FS.getDocs(FS.query(FS.collection(db, "leads", id, "activity"), FS.orderBy("at", "desc"), FS.limit(200)));
    const l = LEADS.find((x) => x.id === id) || {};
    const legacy = l.notes ? `<li><b>Note</b> <span class="small-note">earlier</span><br>${esc(l.notes)}</li>` : "";
    $("#crm-activity").innerHTML = s.docs.map((d) => d.data()).map((a) => `<li><b>${esc(a.type)}</b> <span class="small-note">${fmtDate(a.at)} · ${esc(a.byName || "")}</span><br>${esc(a.text)}</li>`).join("") + legacy || "<li>No activity yet.</li>";
  } catch (e) { $("#crm-activity").innerHTML = "<li>Could not load activity.</li>"; }
}
async function saveLead(id, patch, summary) {
  const { FS, db } = FB;
  const l = LEADS.find((x) => x.id === id);
  const b = FS.writeBatch(db);
  b.update(FS.doc(db, "leads", id), { ...patch, updatedAt: FS.serverTimestamp(), updatedBy: me.uid });
  b.set(FS.doc(FS.collection(db, "leads", id, "activity")), { type: "change", text: summary.slice(0, 1000), by: me.uid, byName: myName.slice(0, 80), at: FS.serverTimestamp() });
  await b.commit();
  await audit("lead.update", l.leadId || id, summary);
}

/* ---------- partners ---------- */
const PARTNER_FIELDS = [["name", "Legal entity name", "text"], ["category", "Category", PARTNER_CATS], ["registration", "Registration details (verified from the regulator's site)", "text"],
  ["verifiedUrl", "Where verified (link)", "url"], ["agreement", "Agreement status", AGREEMENT], ["agreementStart", "Agreement start", "date"], ["agreementEnd", "Agreement expiry", "date"],
  ["products", "Permitted product categories", "text"], ["rm", "Relationship manager", "text"], ["contact", "Contact details", "text"], ["code", "Our partner code", "text"],
  ["payoutTerms", "Payout terms (confidential)", "text"], ["payoutCycle", "Payout cycle", "text"], ["clawbackTerms", "Clawback terms", "text"],
  ["integration", "Integration status", ["None", "Manual (portal)", "Referral link", "API"]], ["escalation", "Customer complaint escalation contact", "text"], ["notes", "Notes", "text"]];
function renderPartners() {
  const t = today();
  $("#crm-partners").innerHTML = PARTNERS.length ? PARTNERS.map((p) => {
    const exp = p.agreementEnd && p.agreementEnd < t, soon = p.agreementEnd && !exp && p.agreementEnd <= plusDays(45);
    const leads = LEADS.filter((l) => l.partnerId === p.id).length;
    return `<tr><td><b>${esc(p.name)}</b><br><small>${esc(p.category || "")}</small></td><td>${esc(p.registration || "")}</td><td>${esc(p.agreement || "")}${exp ? ' <span class="crm-dup">Expired</span>' : soon ? ' <span class="crm-warn">Expires soon</span>' : ""}<br><small>${esc([p.agreementStart, p.agreementEnd].filter(Boolean).join(" to "))}</small></td><td>${esc(p.products || "")}</td><td>${leads}</td><td>${can.manage() ? `<button type="button" class="link-btn" data-partner="${p.id}">Edit</button>` : ""}</td></tr>`;
  }).join("") : '<tr><td colspan="6">No partners yet. Add a partner only after its registration is verified and an agreement exists or is being negotiated.</td></tr>';
}
function partnerForm(p = {}) {
  const field = ([k, label, type]) => Array.isArray(type)
    ? `<label>${label}<select name="${k}"><option value=""></option>${type.map((o) => `<option${o === p[k] ? " selected" : ""}>${o}</option>`).join("")}</select></label>`
    : `<label${["notes", "payoutTerms", "clawbackTerms", "registration"].includes(k) ? ' class="crm-wide"' : ""}>${label}<input name="${k}" type="${type}" maxlength="300" value="${esc(p[k] || "")}"${k === "name" ? " required" : ""}></label>`;
  openModal(p.id ? "Edit partner" : "Add partner", `<form id="crm-partner-form" class="crm-grid" data-id="${p.id || ""}">${PARTNER_FIELDS.map(field).join("")}<div class="crm-wide crm-row"><button class="btn btn-accent" type="submit">Save partner</button>${p.id && can.founder() ? '<button type="button" class="link-btn crm-danger" id="crm-partner-del">Delete</button>' : ""}</div></form>`);
}

/* ---------- commissions ---------- */
function renderComms() {
  const rows = COMMS.slice().sort((a, b) => String(b.date || "").localeCompare(String(a.date || "")));
  $("#crm-comms").innerHTML = rows.length ? rows.map((c) => `<tr><td>${esc(c.date || "")}</td><td>${esc({ expected: "Expected", received: "Received", clawback: "Clawback / reversal" }[c.kind] || c.kind)}</td><td>${esc(c.product || "")}</td><td>${esc((PARTNERS.find((p) => p.id === c.partnerId) || {}).name || "")}</td><td>${esc(c.leadRef || "")}</td><td class="num">${c.kind === "clawback" ? "−" : ""}${inr(c.amount)}</td><td>${esc(c.status || "")}</td><td>${esc(c.note || "")}</td><td>${can.manage() ? `<button type="button" class="link-btn" data-comm="${c.id}">Edit</button>` : ""}</td></tr>`).join("")
    : '<tr><td colspan="9">No data yet. Record expected commission when a transaction completes, and the actual amount when it is paid.</td></tr>';
}
function commForm(c = {}) {
  openModal(c.id ? "Edit commission entry" : "Record commission", `<form id="crm-comm-form" class="crm-grid" data-id="${c.id || ""}">
    <label>Type<select name="kind" required>${[["expected", "Expected"], ["received", "Received"], ["clawback", "Clawback / reversal"]].map(([k, v]) => `<option value="${k}"${k === c.kind ? " selected" : ""}>${v}</option>`).join("")}</select></label>
    <label>Date<input type="date" name="date" value="${esc(c.date || today())}" required></label>
    <label>Amount (₹, positive)<input type="number" name="amount" min="0" step="1" value="${esc(c.amount ?? "")}" required></label>
    <label>Status<select name="status">${COMM_STATUS.map((s) => `<option${s === c.status ? " selected" : ""}>${s}</option>`).join("")}</select></label>
    <label>Product<input name="product" maxlength="80" value="${esc(c.product || "")}"></label>
    <label>Partner / AMC<select name="partnerId"><option value=""></option>${PARTNERS.map((p) => `<option value="${p.id}"${p.id === c.partnerId ? " selected" : ""}>${esc(p.name)}</option>`).join("")}</select></label>
    <label>Lead reference<input name="leadRef" maxlength="30" value="${esc(c.leadRef || "")}" placeholder="KW-…"></label>
    <label class="crm-wide">Note<input name="note" maxlength="300" value="${esc(c.note || "")}"></label>
    <div class="crm-wide crm-row"><button class="btn btn-accent" type="submit">Save</button>${c.id && can.founder() ? '<button type="button" class="link-btn crm-danger" id="crm-comm-del">Delete</button>' : ""}</div></form>`);
}

/* ---------- sources ---------- */
function renderSources() {
  const c = {};
  LEADS.forEach((l) => { const k = l.src || "direct"; c[k] = c[k] || { n: 0, q: 0, w: 0 }; c[k].n++; if (["qualified", ...MET].includes(l.stage)) c[k].q++; if (WON.includes(l.stage)) c[k].w++; });
  const wa = {}; EVENTS.filter((e) => e.type === "wa_click").forEach((e) => (wa[e.src || "direct"] = (wa[e.src || "direct"] || 0) + 1));
  $("#crm-src").innerHTML = Object.entries(c).sort((a, b) => b[1].n - a[1].n).map(([k, v]) => `<tr><td>${esc(k)}</td><td>${v.n}</td><td>${v.q}</td><td>${v.w}</td><td>${wa[k] || 0}</td></tr>`).join("") || '<tr><td colspan="5">No data yet</td></tr>';
}

/* ---------- products (founder) ---------- */
function renderProducts() {
  const D = window.KW_PRODUCT_DEFAULTS; if (!D) return;
  const NAMES = { mf: "Mutual funds", pms: "PMS", bonds: "Bonds", cfd: "Corporate FDs", sif: "SIF", aif: "AIF", nps: "NPS", bankfd: "Bank FDs", loans: "Loans", ins: "Insurance", cards: "Credit cards", score: "Credit score" };
  $("#crm-products").innerHTML = Object.keys(NAMES).map((k) => {
    const live = { ...(D.products[k] || {}), ...(PRODUCTS[k] || {}) };
    return `<tr data-k="${k}"><td><b>${NAMES[k]}</b>${PRODUCTS[k] ? ' <span class="crm-warn">overridden</span>' : ""}</td>
      <td><select name="status">${Object.keys(D.label).map((s) => `<option value="${s}"${s === live.status ? " selected" : ""}>${D.short[s]}</option>`).join("")}</select></td>
      <td><input name="partner" maxlength="120" value="${esc(live.partner || "")}" placeholder="Partner legal name (only if verified)"></td>
      <td><input name="text" maxlength="400" value="${esc(PRODUCTS[k]?.text || "")}" placeholder="Optional replacement disclosure text"></td></tr>`;
  }).join("");
}

/* ---------- team (founder) ---------- */
async function renderTeam() {
  const { FS, db } = FB;
  let invites = [];
  try { invites = (await FS.getDocs(FS.collection(db, "invites"))).docs.map((d) => ({ email: d.id, ...d.data() })); } catch (e) {}
  const claimed = new Set(STAFF.map((s) => s.email));
  $("#crm-team").innerHTML = `<tr><td>${ownerDefaultName}</td><td>priteshgkakani@gmail.com</td><td>Founder / super admin (owner)</td><td>Active</td><td></td></tr>`
    + STAFF.filter((s) => s.uid !== OWNER).map((s) => `<tr data-uid="${s.uid}"><td>${esc(s.name)}</td><td>${esc(s.email)}</td><td><select name="role">${ROLES.map(([k, v]) => `<option value="${k}"${k === s.role ? " selected" : ""}>${v}</option>`).join("")}</select></td><td>${s.active ? "Active" : "Deactivated"}</td><td><button type="button" class="link-btn" data-toggle-staff="${s.uid}">${s.active ? "Deactivate" : "Reactivate"}</button></td></tr>`).join("")
    + invites.filter((i) => !claimed.has(i.email)).map((i) => `<tr><td>${esc(i.name || "")}</td><td>${esc(i.email)}</td><td>${esc(ROLE_LABEL[i.role] || i.role)}</td><td>Invited, not signed in yet</td><td><button type="button" class="link-btn" data-uninvite="${esc(i.email)}">Cancel invite</button></td></tr>`).join("");
}

/* ---------- finance (founder) ---------- */
function renderFinance() {
  const months = Object.keys(FINANCE).sort().reverse();
  $("#crm-finance").innerHTML = months.map((m) => `<tr><td>${m}</td><td class="num">${inr(FINANCE[m].spend)}</td><td class="num">${inr(FINANCE[m].opex)}</td></tr>`).join("") || '<tr><td colspan="3">No data yet</td></tr>';
}

/* ---------- audit ---------- */
function renderAudit() {
  $("#crm-audit").innerHTML = AUDIT.map((a) => `<tr><td>${fmtDate(a.at)}</td><td>${esc(a.actorName || a.actor)}</td><td>${esc(a.action)}</td><td>${esc(a.target)}</td><td>${esc(a.detail)}</td></tr>`).join("") || '<tr><td colspan="5">No data yet</td></tr>';
}

/* ---------- playbook and templates ---------- */
function renderPlaybook() {
  const secs = PLAYBOOK || PLAYBOOK_DEFAULT;
  $("#crm-playbook").innerHTML = secs.map(([h, t], i) => `<details class="crm-pb"${i < 2 ? " open" : ""}><summary>${esc(h)}</summary>${can.manage() ? `<textarea data-pb="${i}" rows="4" maxlength="2000">${esc(t)}</textarea>` : `<p>${esc(t)}</p>`}</details>`).join("");
}
function renderTemplates() {
  $("#crm-templates").innerHTML = TEMPLATES.map(([, n, t]) => `<details class="crm-pb"><summary>${esc(n)}</summary><p>${esc(t)}</p></details>`).join("");
}
function fillTemplate(key, l) {
  const t = (TEMPLATES.find((x) => x[0] === key) || [])[2] || "";
  return t.replace("{first}", String(l.name || "").split(" ")[0]).replace("{ref}", l.leadId || "").replace("{me}", String(myName).split(" ")[0])
    .replace("{meeting}", l.meetingAt ? new Date(l.meetingAt).toLocaleString("en-IN", { weekday: "short", day: "numeric", month: "short", hour: "numeric", minute: "2-digit" }) : "[date and time]")
    .replace("{stage}", STAGE_LABEL[l.stage] || l.stage);
}

/* ---------- modal ---------- */
function openModal(title, html) {
  const m = $("#crm-modal"); m.hidden = false;
  $("#crm-modal-body").innerHTML = `<header class="crm-dh"><h2>${title}</h2><button type="button" class="crm-x" data-close-modal aria-label="Close">×</button></header>${html}`;
}
const closeModal = () => ($("#crm-modal").hidden = true);

/* ---------- events ---------- */
function bindAdmin() {
  const { FS, db } = FB;
  $$(".crm-tab").forEach((b) => b.addEventListener("click", () => {
    $$(".crm-tab").forEach((x) => x.classList.toggle("is-on", x === b));
    $$(".crm-panel").forEach((p) => (p.hidden = p.id !== b.dataset.panel));
    $("#crm-drawer").hidden = true;
    document.title = "Kakani Wealth CRM";
  }));
  $("#crm-stages").addEventListener("click", (e) => {
    const b = e.target.closest(".adm-stage"); if (!b) return;
    if (b.dataset.due) { FILTER.due = !FILTER.due; FILTER.stage = ""; } else { FILTER.stage = b.dataset.stage; FILTER.due = false; }
    renderPipelineBar(); renderLeads();
  });
  $("#f-q").addEventListener("input", (e) => { FILTER.q = e.target.value; renderLeads(); });
  [["#f-product", "product"], ["#f-city", "city"], ["#f-owner", "owner"], ["#f-src", "src"]].forEach(([s, k]) => $(s).addEventListener("change", (e) => { FILTER[k] = e.target.value; renderLeads(); }));
  document.addEventListener("click", async (e) => {
    const o = e.target.closest("[data-open]"); if (o) { openLead(o.dataset.open); return; }
    if (e.target.id === "crm-close") { $("#crm-drawer").hidden = true; return; }
    if (e.target.closest("[data-close-modal]")) { closeModal(); return; }
    const tp = e.target.closest("[data-tpl]");
    if (tp) {
      const l = LEADS.find((x) => x.id === $("#crm-drawer").dataset.id); if (!l) return;
      const text = fillTemplate(tp.dataset.tpl, l), d = digits(l.phone);
      window.open(`https://wa.me/${d.length === 10 ? "91" + d : String(l.phone).replace(/\D/g, "")}?text=${encodeURIComponent(text)}`, "_blank", "noopener");
      if (can.edit()) { try { const b = FS.writeBatch(db); b.set(FS.doc(FS.collection(db, "leads", l.id, "activity")), { type: "whatsapp", text: "Template: " + tp.textContent, by: me.uid, byName: myName.slice(0, 80), at: FS.serverTimestamp() }); await b.commit(); loadActivity(l.id); } catch (err) {} }
      return;
    }
    if (e.target.id === "crm-add-comm") { const l = LEADS.find((x) => x.id === $("#crm-drawer").dataset.id); commForm({ leadRef: l.leadId || l.id, product: productOf(l), partnerId: l.partnerId || "" }); return; }
    if (e.target.id === "crm-del") {
      const id = $("#crm-drawer").dataset.id, l = LEADS.find((x) => x.id === id);
      if (!confirmInline(e.target, "Click again to permanently delete")) return;
      try { await FS.deleteDoc(FS.doc(db, "leads", id)); await audit("lead.delete", l.leadId || id, `Deleted enquiry from ${l.name}`); $("#crm-drawer").hidden = true; toast("Deleted"); } catch (err) { toast(nice(err), true); }
      return;
    }
    const pe = e.target.closest("[data-partner]"); if (pe) { partnerForm(PARTNERS.find((p) => p.id === pe.dataset.partner)); return; }
    if (e.target.id === "crm-partner-new") { partnerForm(); return; }
    const re_ = e.target.closest("[data-rate]"); if (re_) { rateForm(RATES.find((r) => r.id === re_.dataset.rate)); return; }
    if (e.target.id === "crm-rate-new") { rateForm({ checked: today(), active: true }); return; }
    if (e.target.id === "crm-rate-import") {
      if (RATES.length && !confirmInline(e.target, "Click again to add the defaults alongside existing rates")) return;
      const defs = JSON.parse($("#fd-defaults").textContent);
      try {
        const b = FS.writeBatch(db);
        defs.forEach((d) => b.set(FS.doc(FS.collection(db, "rates")), { ...d, active: true, updatedAt: FS.serverTimestamp(), updatedBy: me.uid }));
        await b.commit(); await audit("rates.import", "rates", `${defs.length} default rates loaded`);
        RATES = (await FS.getDocs(FS.collection(db, "rates"))).docs.map((d) => ({ id: d.id, ...d.data() })); renderRates(); toast("Defaults loaded. Verify each rate and update its source.");
      } catch (err) { toast(nice(err), true); }
      return;
    }
    if (e.target.id === "crm-rate-del") {
      const id = $("#crm-rate-form").dataset.id; if (!confirmInline(e.target, "Click again to delete")) return;
      try { await FS.deleteDoc(FS.doc(db, "rates", id)); await audit("rates.delete", id, ""); RATES = RATES.filter((r) => r.id !== id); renderRates(); closeModal(); } catch (err) { toast(nice(err), true); }
      return;
    }
    const ce = e.target.closest("[data-comm]"); if (ce) { commForm(COMMS.find((c) => c.id === ce.dataset.comm)); return; }
    if (e.target.id === "crm-comm-new") { commForm(); return; }
    if (e.target.id === "crm-partner-del") {
      const id = $("#crm-partner-form").dataset.id; if (!confirmInline(e.target, "Click again to delete")) return;
      try { await FS.deleteDoc(FS.doc(db, "partners", id)); await audit("partner.delete", id, ""); PARTNERS = PARTNERS.filter((p) => p.id !== id); renderPartners(); closeModal(); } catch (err) { toast(nice(err), true); }
      return;
    }
    if (e.target.id === "crm-comm-del") {
      const id = $("#crm-comm-form").dataset.id; if (!confirmInline(e.target, "Click again to delete")) return;
      try { await FS.deleteDoc(FS.doc(db, "commissions", id)); await audit("commission.delete", id, ""); COMMS = COMMS.filter((c) => c.id !== id); renderComms(); renderDash(); closeModal(); } catch (err) { toast(nice(err), true); }
      return;
    }
    const ts = e.target.closest("[data-toggle-staff]");
    if (ts) {
      const s = STAFF.find((x) => x.uid === ts.dataset.toggleStaff);
      try { await FS.updateDoc(FS.doc(db, "staff", s.uid), { active: !s.active }); await audit("staff.active", s.email, `${s.active ? "Deactivated" : "Reactivated"} ${s.name}`); s.active = !s.active; renderTeam(); } catch (err) { toast(nice(err), true); }
      return;
    }
    const ui = e.target.closest("[data-uninvite]");
    if (ui) { try { await FS.deleteDoc(FS.doc(db, "invites", ui.dataset.uninvite)); await audit("staff.uninvite", ui.dataset.uninvite, ""); renderTeam(); } catch (err) { toast(nice(err), true); } return; }
    if (e.target.id === "crm-notify") { Notification.requestPermission().then(() => (e.target.hidden = true)); return; }
    if (e.target.id === "crm-csv") { exportCsv(); return; }
    if (e.target.id === "crm-new-lead") { newLeadForm(); return; }
    if (e.target.id === "crm-signout") { await FB.AU.signOut(FB.auth); location.href = "/"; }
  });
  document.addEventListener("submit", async (e) => {
    const f = e.target;
    if (f.id === "crm-lead-form") {
      e.preventDefault();
      const id = $("#crm-drawer").dataset.id, l = LEADS.find((x) => x.id === id), fd = new FormData(f), patch = {}, changes = [];
      for (const k of ["stage", "assignedTo", "followUp", "meetingAt", "priority", "lostReason", "partnerId", "partnerRef", "txnValue", "nextAction"]) {
        if (!f.elements[k] || f.elements[k].disabled) continue;
        let v = (fd.get(k) || "").toString().trim(); if (k === "txnValue") v = num(v);
        if ((l[k] ?? "") !== (v ?? "") && !(l[k] == null && (v === "" || v === null))) { patch[k] = v; changes.push(`${k}: ${k === "assignedTo" ? staffName(v) || "unassigned" : k === "stage" ? STAGE_LABEL[v] : v}`); }
      }
      if (patch.assignedTo !== undefined) { patch.assignedName = staffName(patch.assignedTo); if (l.stage === "new" && !patch.stage) { patch.stage = "assigned"; changes.push("stage: Assigned"); } }
      if (["lost", "not_eligible"].includes(patch.stage || l.stage) && !(patch.lostReason || l.lostReason)) { toast("Please choose a lost / not-eligible reason.", true); return; }
      if (!CLOSED.includes(patch.stage || l.stage) && !(patch.followUp ?? l.followUp)) { patch.followUp = plusDays(1); changes.push("followUp: " + patch.followUp + " (auto)"); }
      if (!changes.length) { toast("No changes"); return; }
      try { await saveLead(id, patch, changes.join("; ")); toast("Saved"); loadActivity(id); } catch (err) { toast(nice(err), true); }
    }
    if (f.id === "crm-act-form") {
      e.preventDefault();
      const id = $("#crm-drawer").dataset.id, fd = new FormData(f), l = LEADS.find((x) => x.id === id);
      try {
        const b = FS.writeBatch(db);
        b.set(FS.doc(FS.collection(db, "leads", id, "activity")), { type: fd.get("type"), text: fd.get("text").toString().slice(0, 1000), by: me.uid, byName: myName.slice(0, 80), at: FS.serverTimestamp() });
        const patch = { lastContactAt: new Date().toISOString(), updatedAt: FS.serverTimestamp(), updatedBy: me.uid };
        if (!l.firstContactAt && ["call", "meeting", "whatsapp", "email"].includes(fd.get("type"))) patch.firstContactAt = patch.lastContactAt;
        if (["call", "meeting", "whatsapp", "email"].includes(fd.get("type")) && ["new", "assigned"].includes(l.stage)) patch.stage = "attempted";
        b.update(FS.doc(db, "leads", id), patch);
        await b.commit(); f.reset(); toast("Logged"); loadActivity(id);
      } catch (err) { toast(nice(err), true); }
    }
    if (f.id === "crm-partner-form") {
      e.preventDefault();
      const rec = Object.fromEntries([...new FormData(f).entries()].map(([k, v]) => [k, v.toString().trim().slice(0, 300)]));
      rec.updatedAt = FS.serverTimestamp(); rec.updatedBy = me.uid;
      try {
        if (f.dataset.id) { await FS.setDoc(FS.doc(db, "partners", f.dataset.id), rec, { merge: true }); Object.assign(PARTNERS.find((p) => p.id === f.dataset.id), rec); await audit("partner.update", rec.name, rec.agreement || ""); }
        else { const r = await FS.addDoc(FS.collection(db, "partners"), { ...rec, createdAt: FS.serverTimestamp() }); PARTNERS.push({ id: r.id, ...rec }); await audit("partner.create", rec.name, rec.category || ""); }
        renderPartners(); closeModal(); toast("Partner saved");
      } catch (err) { toast(nice(err), true); }
    }
    if (f.id === "crm-comm-form") {
      e.preventDefault();
      const fd = new FormData(f), rec = { kind: fd.get("kind"), date: fd.get("date"), amount: Math.abs(num(fd.get("amount")) || 0), status: fd.get("status"), product: fd.get("product").toString().slice(0, 80),
        partnerId: fd.get("partnerId"), leadRef: fd.get("leadRef").toString().slice(0, 30), note: fd.get("note").toString().slice(0, 300), updatedAt: FS.serverTimestamp(), updatedBy: me.uid };
      try {
        if (f.dataset.id) { await FS.setDoc(FS.doc(db, "commissions", f.dataset.id), rec, { merge: true }); Object.assign(COMMS.find((c) => c.id === f.dataset.id), rec); await audit("commission.update", rec.leadRef || f.dataset.id, `${rec.kind} ${rec.amount}`); }
        else { const r = await FS.addDoc(FS.collection(db, "commissions"), { ...rec, createdAt: FS.serverTimestamp() }); COMMS.push({ id: r.id, ...rec }); await audit("commission.create", rec.leadRef || r.id, `${rec.kind} ${rec.amount}`); }
        renderComms(); renderDash(); closeModal(); toast("Saved");
      } catch (err) { toast(nice(err), true); }
    }
    if (f.id === "crm-rate-form") {
      e.preventDefault();
      const fd = new FormData(f), str = (k, n) => (fd.get(k) || "").toString().trim().slice(0, n);
      const rec = { issuer: str("issuer", 80), category: str("category", 40), tenure: str("tenure", 60), general: num(fd.get("general")), senior: num(fd.get("senior")),
        minDeposit: str("minDeposit", 60), payout: str("payout", 80), premature: str("premature", 120), dicgc: str("dicgc", 120), source: str("source", 160), sourceUrl: str("sourceUrl", 300),
        checked: str("checked", 10), validUntil: str("validUntil", 10), note: str("note", 200), verified: !!fd.get("verified"), active: !!fd.get("active"), updatedAt: FS.serverTimestamp(), updatedBy: me.uid };
      if (rec.sourceUrl && !/^https:\/\//.test(rec.sourceUrl)) { toast("Source link must start with https://", true); return; }
      try {
        const old = RATES.find((r) => r.id === f.dataset.id);
        if (f.dataset.id) { await FS.setDoc(FS.doc(db, "rates", f.dataset.id), rec); Object.assign(old, rec); }
        else { const r = await FS.addDoc(FS.collection(db, "rates"), rec); RATES.push({ id: r.id, ...rec }); }
        await audit("rates." + (f.dataset.id ? "update" : "create"), rec.issuer + " " + rec.tenure, old ? `regular ${old.general} → ${rec.general}, senior ${old.senior} → ${rec.senior}, checked ${rec.checked}` : `regular ${rec.general}, senior ${rec.senior}`);
        renderRates(); closeModal(); toast("Rate saved");
      } catch (err) { toast(nice(err), true); }
    }
    if (f.id === "crm-products-form") {
      e.preventDefault();
      const D = window.KW_PRODUCT_DEFAULTS, items = {}, changes = [];
      $$("#crm-products tr").forEach((tr) => {
        const k = tr.dataset.k, st = tr.querySelector('[name="status"]').value, partner = tr.querySelector('[name="partner"]').value.trim(), text = tr.querySelector('[name="text"]').value.trim();
        const d = D.products[k];
        if (st !== d.status || partner !== (d.partner || "") || text) { items[k] = { status: st }; if (partner) items[k].partner = partner; if (text) items[k].text = text; }
        const was = { ...d, ...(PRODUCTS[k] || {}) };
        if (was.status !== st) changes.push(`${k}: ${was.status} → ${st}`);
        if ((was.partner || "") !== partner) changes.push(`${k} partner: ${partner || "(none)"}`);
      });
      try { await FS.setDoc(FS.doc(db, "config", "products"), { items, updatedAt: FS.serverTimestamp(), updatedBy: me.uid }); PRODUCTS = items; await audit("products.update", "config/products", changes.join("; ") || "saved"); sessionStorage.removeItem("kw_products"); renderProducts(); toast("Product availability updated. Live on the site within 5 minutes."); }
      catch (err) { toast(nice(err), true); }
    }
    if (f.id === "crm-invite-form") {
      e.preventDefault();
      const fd = new FormData(f), email = fd.get("email").toString().trim().toLowerCase(), r = fd.get("role");
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) { toast("Enter a valid Google account email", true); return; }
      try { await FS.setDoc(FS.doc(db, "invites", email), { role: r, name: fd.get("name").toString().trim().slice(0, 80), createdAt: FS.serverTimestamp(), by: me.uid }); await audit("staff.invite", email, `Invited as ${ROLE_LABEL[r]}`); f.reset(); renderTeam(); toast("Invite saved. Ask them to sign in at kakaniwealth.com/login with that Google account, then open /admin/."); }
      catch (err) { toast(nice(err), true); }
    }
    if (f.id === "crm-finance-form") {
      e.preventDefault();
      const fd = new FormData(f), m = fd.get("month");
      FINANCE[m] = { spend: num(fd.get("spend")) || 0, opex: num(fd.get("opex")) || 0 };
      try { await FS.setDoc(FS.doc(db, "config", "finance"), { months: FINANCE, updatedAt: FS.serverTimestamp() }); await audit("finance.update", m, `spend ${FINANCE[m].spend}, opex ${FINANCE[m].opex}`); renderFinance(); renderDash(); f.reset(); toast("Saved"); }
      catch (err) { toast(nice(err), true); }
    }
    if (f.id === "crm-playbook-form") {
      e.preventDefault();
      const secs = (PLAYBOOK || PLAYBOOK_DEFAULT).map(([h, t], i) => [h, ($(`[data-pb="${i}"]`) || {}).value ?? t]);
      try { await FS.setDoc(FS.doc(db, "config", "playbook"), { sections: secs.map(([h, t]) => ({ h, t })), updatedAt: FS.serverTimestamp() }); PLAYBOOK = secs; await audit("playbook.update", "config/playbook", ""); toast("Playbook saved"); }
      catch (err) { toast(nice(err), true); }
    }
    if (f.id === "crm-new-form") {
      e.preventDefault();
      const fd = new FormData(f);
      if (fd.get("consent") !== "on" || !String(fd.get("consentDetails") || "").trim()) { toast("Confirm the customer's consent and record how and when it was given.", true); return; }
      const A = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"; let rnd = "";
      crypto.getRandomValues(new Uint8Array(5)).forEach((x) => (rnd += A[x % A.length]));
      const leadId = `KW-${new Date().toISOString().slice(2, 10).replace(/-/g, "")}-${rnd}`;
      const note = [String(fd.get("note") || "").trim(), "Contact consent recorded: " + String(fd.get("consentDetails")).trim()].filter(Boolean).join(" | ").slice(0, 500);
      const res = await window.kwDB.saveLead({ name: fd.get("name"), phone: fd.get("phone"), email: fd.get("email"), city: fd.get("city"), product: fd.get("product"), note,
        src: fd.get("src") || "offline", channel: "staff", form: "manual", page: "Added in CRM", leadId, consent: true, consentVersion: "staff-recorded", createdBy: me.uid });
      if (res.ok) { await audit("lead.create", leadId, "Added manually; " + String(fd.get("consentDetails")).trim()); closeModal(); toast("Lead added: " + leadId); } else toast("Could not add lead. Check the mobile number and try again.", true);
    }
  });
  document.addEventListener("change", async (e) => {
    const sel = e.target.closest('#crm-team select[name="role"]'); if (!sel) return;
    const uid = sel.closest("tr").dataset.uid, s = STAFF.find((x) => x.uid === uid);
    try { await FS.updateDoc(FS.doc(db, "staff", uid), { role: sel.value }); await audit("staff.role", s.email, `${s.role} → ${sel.value}`); s.role = sel.value; toast("Role updated"); } catch (err) { toast(nice(err), true); }
  });
}
function confirmInline(btn, text) {
  if (btn.dataset.armed) return true;
  btn.dataset.armed = "1"; const old = btn.textContent; btn.textContent = text;
  setTimeout(() => { delete btn.dataset.armed; btn.textContent = old; }, 4000);
  return false;
}
function newLeadForm() {
  openModal("Add a lead you received offline", `<form id="crm-new-form" class="crm-grid">
    <label>Full name<input name="name" required maxlength="100"></label><label>Mobile<input name="phone" required pattern="[+0-9 ]{10,}"></label>
    <label>Email (optional)<input name="email" type="email"></label><label>City<input name="city" maxlength="60"></label>
    <label>Product<input name="product" maxlength="80" placeholder="e.g. Mutual funds / SIP"></label><label>Source<select name="src"><option value="offline">Walk-in / phone</option><option value="referral">Referral</option><option value="event">Event</option><option value="whatsapp">WhatsApp</option></select></label>
    <label class="crm-wide">Note<input name="note" maxlength="300"></label>
    <label class="crm-wide">Consent details (how and when the customer agreed)<input name="consentDetails" required maxlength="180" placeholder="e.g. WhatsApp message, 10 Dec 2026"></label>
    <label class="consent crm-wide"><input type="checkbox" name="consent" required> <span>I confirm the customer explicitly agreed to be contacted by Kakani Wealth. I have recorded how and when below.</span></label>
    <p class="small-note crm-wide">Do not add a person unless consent has actually been obtained.</p>
    <div class="crm-wide"><button class="btn btn-accent" type="submit">Add lead</button></div></form>`);
}
function exportCsv() {
  const cols = ["leadId", "createdAt", "name", "phone", "email", "city", "form", "product", "interest", "topic", "amount", "loan_amount", "page", "src", "medium", "campaign", "channel", "stage", "assignedName", "followUp", "meetingAt", "partnerRef", "txnValue", "lostReason", "consentVersion"];
  const cell = (v) => `"${String(v ?? "").replace(/"/g, '""').replace(/^[=+\-@]/, "'$&")}"`;
  const rows = filtered();
  const csv = [cols.join(",")].concat(rows.map((l) => cols.map((c) => cell(c === "createdAt" ? fmtDate(l.createdAt) : c === "stage" ? STAGE_LABEL[l.stage] || l.stage : l[c])).join(","))).join("\n");
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob(["﻿" + csv], { type: "text/csv" }));
  a.download = `kakani-wealth-leads-${today()}.csv`; a.click();
  audit("lead.export", "csv", `${rows.length} rows`);
}

/* ======================================================================= REFERRAL PARTNER PORTAL */
async function startPortal() {
  const { FS, db } = FB;
  $("#crm-loading").hidden = true;
  if (role !== "referrer" && !can.manage()) return showDenied();
  $("#portal").hidden = false;
  $("#portal-who").textContent = myName;
  const load = async () => {
    try {
      const s = await FS.getDocs(FS.query(FS.collection(db, "leads"), FS.where("referredBy", "==", me.uid)));
      const rows = s.docs.map((d) => ({ id: d.id, ...d.data() })).sort((a, b) => (b.createdAt?.seconds || 0) - (a.createdAt?.seconds || 0));
      $("#portal-list").innerHTML = rows.map((l) => `<tr><td>${fmtDate(l.createdAt)}</td><td>${esc(l.leadId || l.id)}</td><td>${esc(l.name)}</td><td>${esc(l.product || "")}</td><td>${esc(STAGE_LABEL[LEGACY[l.stage] || l.stage] || l.stage)}</td></tr>`).join("") || '<tr><td colspan="5">No referrals yet.</td></tr>';
    } catch (e) { $("#portal-list").innerHTML = '<tr><td colspan="5">Could not load referrals.</td></tr>'; }
  };
  load();
  $("#portal-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const f = e.target, fd = new FormData(f), out = $("#portal-out");
    const A = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"; let rnd = "";
    crypto.getRandomValues(new Uint8Array(5)).forEach((x) => (rnd += A[x % A.length]));
    const leadId = `KW-${new Date().toISOString().slice(2, 10).replace(/-/g, "")}-${rnd}`;
    if (fd.get("consent") !== "on") { out.innerHTML = '<p class="cf-err">Confirm that the customer agreed to be contacted before submitting.</p>'; return; }
    const res = await window.kwDB.saveLead({ name: fd.get("name"), phone: fd.get("phone"), city: fd.get("city"), product: fd.get("product"), note: fd.get("note"),
      src: "referral", form: "referral", page: "Partner portal", leadId, consent: fd.get("consent") === "on", consentVersion: "referrer-2026-12-v1", referredBy: me.uid, referrerName: myName });
    if (res.ok) { f.reset(); out.innerHTML = `<p class="cf-ok">Referral submitted. Reference <b class="cf-ref">${leadId}</b>.</p>`; audit("referral.create", leadId, ""); load(); }
    else out.innerHTML = '<p class="cf-err">Could not submit. Check the mobile number and try again.</p>';
  });
  $("#portal-signout").addEventListener("click", async () => { await FB.AU.signOut(FB.auth); location.href = "/"; });
}


/* ======================================================================= CLAIMS AND BONDS */
const CL_ST = [["received", "Received"], ["review", "Under review"], ["guidance", "Documents guidance shared"], ["insurer", "With insurer"], ["escalated", "Escalated"], ["resolved", "Resolved"], ["closed", "Closed"]];
const CL_LABEL = Object.fromEntries(CL_ST);
let CLAIMS = [], BONDS = [];
async function startExtra() {
  const { FS, db } = FB;
  if (["founder", "manager", "exec", "viewer"].includes(role) || me.uid === OWNER) {
    FS.onSnapshot(FS.query(FS.collection(db, "claims"), FS.orderBy("createdAt", "desc"), FS.limit(1000)), (snap) => {
      CLAIMS = snap.docs.map((d) => ({ id: d.id, ...d.data() })); renderClaims();
      const open = CLAIMS.filter((c) => c.status === "received").length;
      const t = $('[data-panel="p-claims"]'); if (t) t.textContent = open ? `Claims (${open} new)` : "Claims";
    }, (e) => { $("#crm-claims").innerHTML = '<tr><td colspan="8">Could not load claims (check the Firestore rules are published).</td></tr>'; console.warn(e); });
  }
  if (can.manage()) {
    try { BONDS = (await FS.getDocs(FS.collection(db, "bondlist"))).docs.map((d) => ({ id: d.id, ...d.data() })); } catch (e) {}
    renderBonds();
    try { PROPS = (await FS.getDocs(FS.collection(db, "proplist"))).docs.map((d) => ({ id: d.id, ...d.data() })); } catch (e) {}
    renderProps();
  }
  $("#crm-claim-filter")?.addEventListener("change", renderClaims);
  document.addEventListener("click", extraClick);
  document.addEventListener("submit", extraSubmit, true);
}
function renderClaims() {
  const el = $("#crm-claims"); if (!el) return;
  const f = $("#crm-claim-filter")?.value || "";
  const rows = CLAIMS.filter((c) => (f === "all" ? true : f ? c.status === f : !["resolved", "closed"].includes(c.status)));
  el.innerHTML = rows.length ? rows.map((c) => `<tr><td>${fmtDate(c.createdAt)}</td><td>${esc(c.claimId)}</td><td><b>${esc(c.name)}</b><br><a href="tel:+91${esc(c.phone)}">${esc(c.phone)}</a>${c.email ? "<br>" + esc(c.email) : ""}</td>
    <td>${esc(c.insurer)}<br><span class="small-note">${esc(c.policyType)} · ${esc(c.claimType)}${c.claimNo ? " · " + esc(c.claimNo) : ""}${c.amount ? " · ₹" + esc(c.amount) : ""}</span></td>
    <td>${esc(c.issue)}${c.summary ? `<br><span class="small-note">${esc(c.summary)}</span>` : ""}</td><td>${esc(CL_LABEL[c.status] || c.status)}</td><td>${esc(c.assignedName || "")}</td>
    <td>${role === "viewer" ? "" : `<button type="button" class="link-btn" data-claim="${esc(c.id)}">Update</button>`}</td></tr>`).join("") : '<tr><td colspan="8">No claim requests in this view.</td></tr>';
}
function claimForm(c) {
  openModal(`Update claim ${c.claimId}`, `<form id="crm-claim-form" class="crm-grid" data-id="${esc(c.id)}">
    <label>Status<select name="status">${CL_ST.map(([k, v]) => `<option value="${k}"${k === c.status ? " selected" : ""}>${v}</option>`).join("")}</select></label>
    <label>Owner<select name="owner"><option value="">Unassigned</option>${assignable().map((s) => `<option value="${s.uid}"${s.uid === c.assignedTo ? " selected" : ""}>${esc(s.name)}</option>`).join("")}</select></label>
    <label class="crm-wide">Note for the customer (shown in their account)<textarea name="note" maxlength="500" rows="3" placeholder="e.g. Shared the documents checklist on WhatsApp. Next: send the claim form to the insurer's TPA.">${esc(c.customerNote || "")}</textarea></label>
    <p class="crm-wide small-note">Do not write medical details or internal remarks here: the customer sees this note.</p>
    <div class="crm-wide crm-row"><button class="btn btn-accent" type="submit">Save update</button></div></form>`);
}
const BOND_TYPES = ["Corporate bond / NCD", "PSU bond", "Government security", "State development loan", "Tax-free bond", "54EC bond"];
function renderBonds() {
  const el = $("#crm-bonds"); if (!el) return;
  el.innerHTML = BONDS.length ? BONDS.map((b) => `<tr><td><b>${esc(b.issuer)}</b>${b.isin ? "<br><span class='small-note'>" + esc(b.isin) + "</span>" : ""}</td><td>${esc(b.type)}</td><td>${esc(b.rating)} ${esc(b.agency || "")}</td><td class="num">${esc(b.coupon)}%</td><td class="num">${esc(b.ytm)}%</td>
    <td>${esc(b.maturity)}</td><td>${b.sourceUrl ? `<a href="${esc(b.sourceUrl)}" target="_blank" rel="noopener">${esc(b.platform)}</a>` : esc(b.platform)}</td><td>${esc(b.asOf)}</td><td>${b.active ? "Live" : "Hidden"}</td>
    <td><button type="button" class="link-btn" data-bond="${esc(b.id)}">Edit</button></td></tr>`).join("") : '<tr><td colspan="10">No listings. The website shows "No live bond quotes" until you add listings from a real platform.</td></tr>';
}
/* ---------- property listings (proplist: public, no owner contact) ---------- */
let PROPS = [];
const PTYPES = ["Flat / apartment", "Independent house / villa", "Builder floor", "Plot / land", "Shop / showroom", "Office space", "Warehouse / godown"];
const PCITIES = ["Pune", "Mumbai", "Thane", "Navi Mumbai", "Ahilyanagar", "Nashik", "Nagpur", "Aurangabad", "Bengaluru", "Hyderabad", "Chennai", "Delhi", "Noida", "Gurugram", "Ahmedabad", "Kolkata", "Raipur", "Indore", "Jaipur"];
function renderProps() {
  const el = $("#crm-props"); if (!el) return;
  el.innerHTML = PROPS.length ? PROPS.map((p) => `<tr><td><b>${esc(p.purpose === "rent" ? "Rent" : "Sale")}</b> · ${esc(p.ptype)}${p.bhk ? " · " + esc(p.bhk) + " BHK" : ""}</td><td>${esc(p.locality)}, ${esc(p.city)}</td>
    <td class="num">₹${Number(p.price).toLocaleString("en-IN")}</td><td class="num">${esc(p.area)}</td><td>${esc(p.leadRef || "")}</td><td>${esc(p.postedOn)}</td><td>${p.active ? "Live" : "Hidden"}</td>
    <td><a class="link-btn" href="/property/listing/?id=${esc(p.id)}" target="_blank">View</a> <button type="button" class="link-btn" data-prop="${esc(p.id)}">Edit</button></td></tr>`).join("")
    : '<tr><td colspan="8">No listings yet. Owners\' submissions arrive as leads with form "property-post". Call the owner, confirm the details, then add the listing here.</td></tr>';
}
function propForm(p = {}) {
  const f = (k, label, type = "text", extra = "") => `<label>${label}<input name="${k}" type="${type}" value="${esc(p[k] ?? "")}" ${extra}></label>`;
  const sel = (k, label, list) => `<label>${label}<select name="${k}">${list.map((t) => `<option${String(t) === String(p[k] ?? "") ? " selected" : ""}>${t}</option>`).join("")}</select></label>`;
  openModal(p.id ? "Edit property listing" : "Add property listing", `<form id="crm-prop-form" class="crm-grid" data-id="${p.id || ""}">
    <label>Purpose<select name="purpose"><option value="sell"${p.purpose !== "rent" ? " selected" : ""}>Sale</option><option value="rent"${p.purpose === "rent" ? " selected" : ""}>Rent</option></select></label>
    ${sel("ptype", "Type", PTYPES)}${sel("city", "City", PCITIES)}${f("locality", "Locality / society", "text", 'required maxlength="80"')}
    ${f("bhk", "BHK (0 if not applicable)", "number", 'min="0" max="10" required')}${f("area", "Area (sq ft)", "number", 'min="1" max="1000000" required')}
    ${f("price", "Price, or monthly rent (₹)", "number", 'min="1" max="10000000000" required')}
    ${sel("furnish", "Furnishing", ["Unfurnished", "Semi-furnished", "Furnished"])}${sel("age", "Age", ["", "Under construction", "0–1 years", "1–5 years", "5–10 years", "10+ years"])}
    ${f("floor", "Floor", "text", 'maxlength="20"')}${f("bath", "Bathrooms", "number", 'min="0" max="20"')}${f("facing", "Facing", "text", 'maxlength="20"')}${f("parking", "Parking", "text", 'maxlength="30"')}
    ${f("lat", "Map latitude (locality, optional)", "number", 'step="0.00001" min="6" max="38"')}${f("lng", "Map longitude (optional)", "number", 'step="0.00001" min="68" max="98"')}${f("leadRef", "Owner's lead reference (KW-…), staff only", "text", 'maxlength="20"')}${f("postedOn", "Listed on", "date", "required")}
    <label class="crm-wide">About (no phone numbers or owner name)<textarea name="about" maxlength="1000" rows="3">${esc(p.about || "")}</textarea></label>
    <label class="crm-wide"><input type="checkbox" name="active"${p.active !== false ? " checked" : ""}> Show on website</label>
    <p class="small-note crm-wide">Publish only after calling the owner. Never add a project you are marketing for a builder: that needs RERA agent registration.</p>
    <div class="crm-wide crm-row"><button class="btn btn-accent" type="submit">Save listing</button>${p.id ? '<button type="button" class="link-btn crm-danger" id="crm-prop-del">Delete</button>' : ""}</div></form>`);
  if (!p.postedOn) $("#crm-prop-form").postedOn.value = new Date().toLocaleDateString("en-CA");
}
function bondForm(b = {}) {
  const f = (k, label, type = "text", extra = "") => `<label>${label}<input name="${k}" type="${type}" value="${esc(b[k] ?? "")}" ${extra}></label>`;
  openModal(b.id ? "Edit bond listing" : "Add bond listing", `<form id="crm-bond-form" class="crm-grid" data-id="${b.id || ""}">
    ${f("issuer", "Issuer", "text", 'required maxlength="100"')}${f("isin", "ISIN", "text", 'maxlength="12" pattern="[A-Z0-9]{12}"')}
    <label>Type<select name="type">${BOND_TYPES.map((t) => `<option${t === b.type ? " selected" : ""}>${t}</option>`).join("")}</select></label>
    ${f("rating", "Rating (e.g. AAA, AA+, Sovereign)", "text", 'required maxlength="20"')}${f("agency", "Rating agency", "text", 'maxlength="40"')}
    ${f("coupon", "Coupon % a year", "number", 'required step="0.01" min="0" max="24"')}${f("ytm", "Yield to maturity %", "number", 'required step="0.01" min="0.01" max="24"')}
    ${f("maturity", "Maturity date", "date", "required")}
    <label>Interest paid<select name="freq">${["Monthly", "Quarterly", "Half-yearly", "Annual", "Cumulative"].map((t) => `<option${t === b.freq ? " selected" : ""}>${t}</option>`).join("")}</select></label>
    ${f("minInvest", "Minimum investment (₹)", "number", 'min="0" step="1"')}
    ${f("face", "Face value per unit (₹)", "number", 'min="1" step="1"')}${f("price", "Price per unit incl. accrued interest (₹)", "number", 'min="1" step="0.01"')}
    ${f("maxUnits", "Max units per investor", "number", 'min="1" step="1"')}${f("settle", "Settlement date", "date")}
    <label>Principal repaid<select name="principal">${["At maturity", "Monthly", "Quarterly", "Half-yearly", "Per schedule"].map((t) => `<option${t === b.principal ? " selected" : ""}>${t}</option>`).join("")}</select></label>
    ${f("sector", "Sector (e.g. NBFC, PSU, Infra)", "text", 'maxlength="60"')}${f("trustee", "Debenture trustee", "text", 'maxlength="120"')}
    <label>Tax status<select name="taxStatus">${["Taxable", "Tax-free"].map((t) => `<option${t === b.taxStatus ? " selected" : ""}>${t}</option>`).join("")}</select></label>
    ${f("ratingDate", "Date of rating", "date")}${f("ratingUrl", "Rating rationale link", "url", 'maxlength="300"')}${f("docUrl", "Information memorandum / KID link", "url", 'maxlength="300"')}
    <label class="crm-wide">About the issuer<textarea name="about" maxlength="2000" rows="3">${esc(b.about || "")}</textarea></label>
    <label class="crm-wide">Key investment highlights (one per line)<textarea name="highlights" maxlength="2000" rows="3">${esc(b.highlights || "")}</textarea></label>
    <label><span><input type="checkbox" name="secured" ${b.secured ? "checked" : ""}> Secured</span></label>
    ${f("platform", "Source platform (SEBI-registered OBPP or exchange)", "text", 'required maxlength="100"')}${f("sourceUrl", "Source link", "url", 'maxlength="300"')}
    ${f("source", "How you got it (e.g. copied from platform listing page)", "text", 'required maxlength="160"')}
    ${f("asOf", "Price/yield as of", "datetime-local", "required")}
    <label class="crm-wide">Note<input name="note" maxlength="200" value="${esc(b.note || "")}"></label>
    <label><span><input type="checkbox" name="active" ${b.active === false ? "" : "checked"}> Show on website</span></label>
    <div class="crm-wide crm-row"><button class="btn btn-accent" type="submit">Save listing</button>${b.id ? '<button type="button" class="link-btn crm-danger" id="crm-bond-del">Delete</button>' : ""}</div></form>`);
}
function extraClick(e) {
  const c = e.target.closest("[data-claim]"); if (c) { claimForm(CLAIMS.find((x) => x.id === c.dataset.claim)); return; }
  const b = e.target.closest("[data-bond]"); if (b) { bondForm(BONDS.find((x) => x.id === b.dataset.bond)); return; }
  if (e.target.id === "crm-bond-new") { bondForm(); return; }
  const pp = e.target.closest("[data-prop]"); if (pp) { propForm(PROPS.find((x) => x.id === pp.dataset.prop)); return; }
  if (e.target.id === "crm-prop-new") { propForm(); return; }
  if (e.target.id === "crm-prop-del") {
    const id = $("#crm-prop-form").dataset.id; if (!confirmInline(e.target, "Click again to delete")) return;
    const { FS, db } = FB;
    FS.deleteDoc(FS.doc(db, "proplist", id)).then(async () => { await audit("property.delete", id, ""); PROPS = PROPS.filter((x) => x.id !== id); renderProps(); closeModal(); }).catch((err) => toast(nice(err), true));
    return;
  }
  if (e.target.id === "crm-bond-del") {
    const id = $("#crm-bond-form").dataset.id; if (!confirmInline(e.target, "Click again to delete")) return;
    const { FS, db } = FB;
    FS.deleteDoc(FS.doc(db, "bondlist", id)).then(async () => { await audit("bonds.delete", id, ""); BONDS = BONDS.filter((x) => x.id !== id); renderBonds(); closeModal(); }).catch((err) => toast(nice(err), true));
  }
}
async function extraSubmit(e) {
  const f = e.target; const { FS, db } = FB;
  if (f.id === "crm-claim-form") {
    e.preventDefault(); e.stopImmediatePropagation();
    const c = CLAIMS.find((x) => x.id === f.dataset.id); const owner = f.owner.value;
    const note = f.note.value.trim().slice(0, 500);
    const entry = { status: f.status.value, at: new Date().toLocaleDateString("en-IN", { day: "2-digit", month: "short", year: "numeric" }), note };
    const changed = f.status.value !== c.status || note !== (c.customerNote || "");
    const upd = { status: f.status.value, customerNote: note, assignedTo: owner, assignedName: owner ? staffName(owner) : "", updatedAt: FS.serverTimestamp(), updatedBy: me.uid,
      history: changed ? (c.history || []).concat([entry]).slice(-60) : c.history || [] };
    try { await FS.updateDoc(FS.doc(db, "claims", c.id), upd); await audit("claims.update", c.claimId, `${c.status} → ${upd.status}`); closeModal(); toast("Claim updated. The customer sees it in My Account."); }
    catch (err) { toast(nice(err), true); }
  }
  if (f.id === "crm-prop-form") {
    e.preventDefault(); e.stopImmediatePropagation();
    if (/\d{10}/.test(f.about.value.replace(/[\s-]/g, ""))) { toast("Remove phone numbers from 'About' before publishing.", true); return; }
    const rec = { purpose: f.purpose.value, ptype: f.ptype.value, city: f.city.value, locality: f.locality.value.trim(), bhk: Number(f.bhk.value), area: Number(f.area.value),
      price: Number(f.price.value), furnish: f.furnish.value, postedOn: f.postedOn.value, active: f.active.checked, updatedAt: FS.serverTimestamp(), updatedBy: me.uid };
    [["age", f.age.value], ["floor", f.floor.value.trim()], ["about", f.about.value.trim()], ["leadRef", f.leadRef.value.trim()], ["facing", f.facing.value.trim()], ["parking", f.parking.value.trim()]].forEach(([k, v]) => { if (v) rec[k] = v; });
    ["lat", "lng", "bath"].forEach((k) => { if (f[k].value) rec[k] = Number(f[k].value); });
    try {
      const id = f.dataset.id;
      if (id) { await FS.setDoc(FS.doc(db, "proplist", id), rec); } else { await FS.addDoc(FS.collection(db, "proplist"), rec); }
      await audit(id ? "property.update" : "property.add", rec.locality + ", " + rec.city, `${rec.purpose} · ₹${rec.price}`);
      PROPS = (await FS.getDocs(FS.collection(db, "proplist"))).docs.map((d) => ({ id: d.id, ...d.data() })); renderProps(); closeModal(); toast("Listing saved.");
    } catch (err) { toast(nice(err), true); }
    return;
  }
  if (f.id === "crm-bond-form") {
    e.preventDefault(); e.stopImmediatePropagation();
    const rec = { issuer: f.issuer.value.trim(), type: f.type.value, rating: f.rating.value.trim(), coupon: Number(f.coupon.value), ytm: Number(f.ytm.value), maturity: f.maturity.value,
      freq: f.freq.value, secured: f.secured.checked, platform: f.platform.value.trim(), source: f.source.value.trim(), asOf: f.asOf.value.slice(0, 16), active: f.active.checked,
      updatedAt: FS.serverTimestamp(), updatedBy: me.uid };
    [["isin", f.isin.value.trim().toUpperCase()], ["agency", f.agency.value.trim()], ["sourceUrl", f.sourceUrl.value.trim()], ["note", f.note.value.trim()]].forEach(([k, v]) => { if (v) rec[k] = v; });
    if (f.minInvest.value) rec.minInvest = Number(f.minInvest.value);
    ["face", "price", "maxUnits"].forEach((k) => { if (f[k].value) rec[k] = Number(f[k].value); });
    ["settle", "principal", "sector", "trustee", "taxStatus", "ratingDate", "ratingUrl", "docUrl", "about", "highlights"].forEach((k) => { const v = f[k].value.trim(); if (v) rec[k] = v; });
    try {
      const id = f.dataset.id;
      if (id) { await FS.setDoc(FS.doc(db, "bondlist", id), rec); } else { await FS.addDoc(FS.collection(db, "bondlist"), rec); }
      await audit(id ? "bonds.update" : "bonds.add", rec.issuer, `${rec.ytm}% · ${rec.platform} · ${rec.asOf}`);
      BONDS = (await FS.getDocs(FS.collection(db, "bondlist"))).docs.map((d) => ({ id: d.id, ...d.data() })); renderBonds(); closeModal(); toast("Listing saved.");
    } catch (err) { toast(nice(err), true); }
  }
}
