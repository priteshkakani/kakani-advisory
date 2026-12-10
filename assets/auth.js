// Kakani Wealth: sign-in (Google + mobile OTP), user profiles and enquiry storage on Firebase.
// Loaded on every page as an ES module. Does nothing until assets/firebase-config.js is filled in.
const CFG = window.KW_FIREBASE;
const V = "10.12.2";
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const PAGE = document.body.dataset.authPage || "";
const esc = (t) => String(t ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const LEAD_KEYS = ["name", "phone", "email", "city", "country", "product", "interest", "amount", "mode", "loan_amount", "tenure", "employment",
  "income", "offer", "existing_card", "age", "cover", "purpose", "time", "note", "form", "page", "members", "reg_no", "topic", "date", "slot", "language",
  "request", "folio", "profession", "arn", "src", "medium", "campaign", "referrer", "landing", "channel"];

window.kwSaveLead = async () => {};
window.kwTrack = async () => {};

if (!CFG || !CFG.apiKey) {
  $$("[data-needs-config]").forEach((e) => (e.hidden = true));
  const n = $("#auth-unconfigured");
  if (n) n.hidden = false;
} else {
  document.documentElement.classList.add("kw-db-on");
  start().catch((e) => {
    console.error(e);
    const n = $("#auth-error");
    if (n) { n.hidden = false; n.textContent = "Sign-in could not load. Please check your connection and refresh."; }
  });
}

async function start() {
  const base = `https://www.gstatic.com/firebasejs/${V}/`;
  const [A, AU, FS] = await Promise.all([import(base + "firebase-app.js"), import(base + "firebase-auth.js"), import(base + "firebase-firestore.js")]);
  const app = A.initializeApp(CFG);
  const auth = AU.getAuth(app);
  auth.languageCode = "en";
  const db = FS.getFirestore(app);
  let user = null, profile = null;

  const nextUrl = () => {
    const n = new URLSearchParams(location.search).get("next") || "/account/";
    return n.startsWith("/") && !n.startsWith("//") ? n : "/account/";
  };

  /* ---------- nav ---------- */
  const updateNav = () => {
    $$(".nav-signin").forEach((a) => {
      a.hidden = false;
      if (user) { a.textContent = "My Account"; a.href = "/account/"; }
      else { a.textContent = "Sign In"; a.href = "/login/?next=" + encodeURIComponent(location.pathname); }
    });
  };

  /* ---------- prefill enquiry forms for signed-in users ---------- */
  const prefill = () => {
    if (!user) return;
    const vals = { name: profile?.name || user.displayName || "", phone: profile?.phone || user.phoneNumber || "", email: profile?.email || user.email || "", city: profile?.city || "" };
    $$(".lead-form, #contact-form").forEach((f) => Object.entries(vals).forEach(([k, v]) => { const i = f.querySelector(`[name="${k}"]`); if (i && !i.value && v) i.value = v; }));
  };

  /* ---------- save enquiries ---------- */
  window.kwSaveLead = async (data) => {
    const rec = {};
    LEAD_KEYS.forEach((k) => { if (data[k] != null && String(data[k]).trim() !== "") rec[k] = String(data[k]).trim().slice(0, 500); });
    if (!rec.name || !rec.phone) return;
    rec.name = rec.name.slice(0, 100); rec.phone = rec.phone.slice(0, 20);
    rec.uid = user ? user.uid : null;
    rec.createdAt = FS.serverTimestamp();
    rec.stage = "new";
    try { await FS.addDoc(FS.collection(db, "leads"), rec); } catch (e) { console.warn("Lead not saved", e); }
  };
  window.kwTrack = async (type, label) => {
    try {
      const s = window.kwSource ? window.kwSource() : {};
      await FS.addDoc(FS.collection(db, "events"), { type: String(type).slice(0, 30), label: String(label || "").slice(0, 60), page: location.pathname.slice(0, 120), src: String(s.src || "").slice(0, 60), createdAt: FS.serverTimestamp() });
    } catch (e) { /* tracking is best-effort */ }
  };

  const loadProfile = async () => {
    if (!user) { profile = null; return; }
    try { const s = await FS.getDoc(FS.doc(db, "users", user.uid)); profile = s.exists() ? s.data() : null; } catch (e) { profile = null; }
  };

  AU.onAuthStateChanged(auth, async (u) => {
    user = u;
    await loadProfile();
    updateNav();
    prefill();
    if (PAGE === "login") loginState();
    if (PAGE === "account") accountState();
    if (PAGE === "admin") adminState();
  });

  /* =================================================== LOGIN PAGE */
  let confirmation = null, timer = null;
  const show = (id) => $$(".auth-step").forEach((s) => (s.hidden = s.id !== id));
  const msg = (t, ok) => { const m = $("#auth-msg"); if (!m) return; m.textContent = t || ""; m.className = "auth-msg" + (ok ? " ok" : ""); };

  function loginState() {
    if (!user) { if (!confirmation) show("step-phone"); return; }
    if (!profile) {
      show("step-profile");
      const f = $("#profile-form");
      f.fullname.value ||= user.displayName || "";
      f.email.value ||= user.email || "";
      f.phone.value ||= (user.phoneNumber || "").replace(/^\+91/, "");
      return;
    }
    location.replace(nextUrl());
  }

  if (PAGE === "login") {
    AU.getRedirectResult(auth).catch((e) => msg(niceError(e)));
    let verifier = null;
    const getVerifier = () => (verifier ||= new AU.RecaptchaVerifier(auth, "send-otp", { size: "invisible" }));

    $("#google-btn").addEventListener("click", async () => {
      msg("");
      try { await AU.signInWithPopup(auth, new AU.GoogleAuthProvider()); }
      catch (e) {
        if (e.code === "auth/popup-blocked" || e.code === "auth/operation-not-supported-in-this-environment") {
          msg("Opening Google sign-in…");
          try { await AU.signInWithRedirect(auth, new AU.GoogleAuthProvider()); } catch (e2) { msg(niceError(e2)); }
        } else if (e.code !== "auth/popup-closed-by-user") msg(niceError(e));
      }
    });

    $("#phone-form").addEventListener("submit", async (e) => {
      e.preventDefault();
      const digits = $("#phone").value.replace(/\D/g, "").slice(-10);
      if (!/^[6-9]\d{9}$/.test(digits)) return msg("Enter a valid 10-digit mobile number.");
      if (!$("#terms").checked) return msg("Please accept the terms to continue.");
      const btn = $("#send-otp"); btn.disabled = true; btn.textContent = "Sending OTP…"; msg("");
      try {
        confirmation = await AU.signInWithPhoneNumber(auth, "+91" + digits, getVerifier());
        $("#otp-to").textContent = "+91 " + digits.replace(/(\d{5})(\d{5})/, "$1 $2");
        show("step-otp"); $("#otp").focus(); startTimer();
        msg("OTP sent.", true);
      } catch (err) {
        msg(niceError(err));
        try { verifier && verifier.clear(); } catch (x) {} verifier = null;
      } finally { btn.disabled = false; btn.textContent = "Send OTP"; }
    });

    $("#otp-form").addEventListener("submit", async (e) => {
      e.preventDefault();
      const code = $("#otp").value.replace(/\D/g, "");
      if (code.length !== 6) return msg("Enter the 6-digit OTP.");
      const btn = $("#verify-otp"); btn.disabled = true; btn.textContent = "Verifying…";
      try { await confirmation.confirm(code); msg(""); }
      catch (err) { msg(niceError(err)); }
      finally { btn.disabled = false; btn.textContent = "Verify & Continue"; }
    });

    $("#change-number").addEventListener("click", () => { confirmation = null; clearInterval(timer); show("step-phone"); msg(""); });
    $("#resend-otp").addEventListener("click", () => { confirmation = null; show("step-phone"); $("#phone-form").requestSubmit(); });

    $("#profile-form").addEventListener("submit", async (e) => {
      e.preventDefault();
      const f = e.target;
      const phone = f.phone.value.replace(/\D/g, "").slice(-10);
      if (!f.fullname.value.trim()) return msg("Please enter your name.");
      if (phone && !/^[6-9]\d{9}$/.test(phone)) return msg("Enter a valid 10-digit mobile number.");
      const btn = f.querySelector("button"); btn.disabled = true;
      try {
        await FS.setDoc(FS.doc(db, "users", user.uid), {
          name: f.fullname.value.trim().slice(0, 100), email: (f.email.value || "").trim().slice(0, 120), phone: phone ? "+91" + phone : "",
          city: f.city.value.trim().slice(0, 60), marketing: f.marketing.checked, providers: user.providerData.map((p) => p.providerId),
          createdAt: FS.serverTimestamp(), updatedAt: FS.serverTimestamp(),
        });
        location.replace(nextUrl());
      } catch (err) { msg(niceError(err)); btn.disabled = false; }
    });
  }

  function startTimer() {
    let s = 30; const r = $("#resend-otp"), t = $("#resend-timer");
    r.disabled = true; clearInterval(timer);
    const tick = () => { t.textContent = s > 0 ? `Resend in ${s}s` : ""; r.disabled = s > 0; s--; if (s < -1) clearInterval(timer); };
    tick(); timer = setInterval(tick, 1000);
  }

  /* =================================================== ACCOUNT PAGE */
  async function accountState() {
    if (!user) return location.replace("/login/?next=/account/");
    if (!profile) return location.replace("/login/?next=/account/");
    $("#acct-loading").hidden = true; $("#acct").hidden = false;
    $("#acct-name").textContent = profile.name.split(" ")[0];
    $("#acct-via").textContent = user.providerData.map((p) => (p.providerId === "google.com" ? "Google" : p.providerId === "phone" ? "mobile OTP" : p.providerId)).join(" + ");
    const f = $("#acct-form");
    f.fullname.value = profile.name || ""; f.email.value = profile.email || ""; f.phone.value = (profile.phone || "").replace(/^\+91/, ""); f.city.value = profile.city || ""; f.marketing.checked = !!profile.marketing;
    try {
      const q = FS.query(FS.collection(db, "leads"), FS.where("uid", "==", user.uid));
      const rows = (await FS.getDocs(q)).docs.map((d) => d.data()).sort((a, b) => (b.createdAt?.seconds || 0) - (a.createdAt?.seconds || 0));
      $("#acct-enq").innerHTML = rows.length
        ? rows.map((r) => `<tr><td>${fmtDate(r.createdAt)}</td><td>${esc(r.product || r.interest || r.purpose || r.form || "Enquiry")}</td><td>${esc(r.offer || r.amount || r.loan_amount || r.cover || "")}</td><td>${esc(r.page || "")}</td></tr>`).join("")
        : '<tr><td colspan="4">No enquiries yet. Explore <a href="/investments/">investments</a>, <a href="/loans/">loans</a> or <a href="/insurance/">insurance</a> and send one.</td></tr>';
    } catch (e) { $("#acct-enq").innerHTML = '<tr><td colspan="4">Could not load enquiries.</td></tr>'; }
    loadReminders();
  }

  const remCol = () => FS.collection(db, "users", user.uid, "reminders");
  async function loadReminders() {
    const list = $("#rem-list");
    try {
      const rows = (await FS.getDocs(remCol())).docs.map((d) => ({ id: d.id, ...d.data() })).sort((a, b) => a.due.localeCompare(b.due));
      const now = new Date(); now.setHours(0, 0, 0, 0);
      list.innerHTML = rows.length ? rows.map((r) => {
        const days = Math.round((new Date(r.due + "T00:00:00") - now) / 86400000);
        const cls = days < 0 ? "is-over" : days <= 30 ? "is-soon" : "";
        const when = days < 0 ? `${-days} days overdue` : days === 0 ? "Due today" : `In ${days} days`;
        const d = new Date(r.due + "T00:00:00").toLocaleDateString("en-IN", { day: "2-digit", month: "short", year: "numeric" });
        return `<li class="rem ${cls}"><div><span class="rem-kind">${esc(r.kind)}</span><b>${esc(r.title)}</b><span class="small-note">${esc([r.provider, r.amount].filter(Boolean).join(" · "))}</span></div>
          <div class="rem-when"><b>${d}</b><span>${when}</span></div><button type="button" class="link-btn rem-del" data-id="${esc(r.id)}" aria-label="Delete reminder">Remove</button></li>`;
      }).join("") : '<li class="rem-empty">No reminders yet. Add your first renewal or maturity date above.</li>';
    } catch (e) { list.innerHTML = '<li class="rem-empty">Could not load reminders.</li>'; }
  }

  if (PAGE === "account") {
    $("#acct-form").addEventListener("submit", async (e) => {
      e.preventDefault();
      const f = e.target, out = $("#acct-saved");
      const phone = f.phone.value.replace(/\D/g, "").slice(-10);
      if (phone && !/^[6-9]\d{9}$/.test(phone)) { out.textContent = "Enter a valid 10-digit mobile number."; return; }
      try {
        await FS.setDoc(FS.doc(db, "users", user.uid), { name: f.fullname.value.trim().slice(0, 100), email: f.email.value.trim().slice(0, 120), phone: phone ? "+91" + phone : "",
          city: f.city.value.trim().slice(0, 60), marketing: f.marketing.checked, updatedAt: FS.serverTimestamp() }, { merge: true });
        out.textContent = "Saved.";
      } catch (err) { out.textContent = niceError(err); }
    });
    $("#rem-form").addEventListener("submit", async (e) => {
      e.preventDefault();
      const f = e.target, m = $("#rem-msg");
      if (!f.rtitle.value.trim() || !f.due.value) { m.textContent = "Add a title and due date."; return; }
      const rec = { kind: f.kind.value, title: f.rtitle.value.trim().slice(0, 100), due: f.due.value, createdAt: FS.serverTimestamp() };
      if (f.provider.value.trim()) rec.provider = f.provider.value.trim().slice(0, 80);
      if (f.amount.value.trim()) rec.amount = f.amount.value.trim().slice(0, 30);
      try { await FS.addDoc(remCol(), rec); f.reset(); m.textContent = "Reminder added."; loadReminders(); } catch (err) { m.textContent = niceError(err); }
    });
    $("#rem-list").addEventListener("click", async (e) => {
      const b = e.target.closest(".rem-del"); if (!b) return;
      try { await FS.deleteDoc(FS.doc(db, "users", user.uid, "reminders", b.dataset.id)); loadReminders(); } catch (err) { $("#rem-msg").textContent = niceError(err); }
    });
    $("#signout").addEventListener("click", async () => { await AU.signOut(auth); location.href = "/"; });
    $("#delete-ask").addEventListener("click", () => ($("#delete-confirm").hidden = false));
    $("#delete-cancel").addEventListener("click", () => ($("#delete-confirm").hidden = true));
    $("#delete-yes").addEventListener("click", async () => {
      const out = $("#delete-msg");
      try {
        const rs = await FS.getDocs(remCol());
        await Promise.all(rs.docs.map((d) => FS.deleteDoc(d.ref)));
        await FS.deleteDoc(FS.doc(db, "users", user.uid));
        await AU.deleteUser(user);
        location.href = "/?account=deleted";
      } catch (err) {
        out.textContent = err.code === "auth/requires-recent-login" ? "For security, please sign out, sign in again and then delete your account." : niceError(err);
      }
    });
  }

  /* =================================================== ADMIN PAGE: CRM pipeline */
  const STAGES = [["new", "New"], ["contacted", "Contacted"], ["meeting", "Meeting booked"], ["kyc", "KYC / docs pending"], ["won", "Converted"], ["lost", "Not interested"]];
  const STAGE_LABEL = Object.fromEntries(STAGES);
  let LEADS = [], EVENTS = [], FILTER = { stage: "", due: false };
  const today = () => new Date().toISOString().slice(0, 10);
  async function adminState() {
    if (!user) return location.replace("/login/?next=/admin/");
    $("#adm-loading").hidden = true;
    try {
      const snap = await FS.getDocs(FS.query(FS.collection(db, "leads"), FS.orderBy("createdAt", "desc"), FS.limit(2000)));
      LEADS = snap.docs.map((d) => ({ id: d.id, stage: "new", ...d.data() }));
      const since = FS.Timestamp.fromMillis(Date.now() - 30 * 864e5);
      try { EVENTS = (await FS.getDocs(FS.query(FS.collection(db, "events"), FS.where("createdAt", ">=", since), FS.limit(5000)))).docs.map((d) => d.data()); } catch (e) { EVENTS = []; }
      let users = 0; try { users = (await FS.getDocs(FS.collection(db, "users"))).size; } catch (e) {}
      $("#adm").hidden = false;
      $("#adm-users").textContent = users;
      renderAll();
    } catch (e) {
      $("#adm-denied").hidden = false;
      $("#adm-uid").textContent = user.uid;
    }
  }
  function renderAll() { renderStats(); renderStages(); renderSources(); renderLeads(); }
  function renderStats() {
    const week = Date.now() / 1000 - 7 * 86400, t = today();
    const won = LEADS.filter((l) => l.stage === "won").length, closed = LEADS.filter((l) => ["won", "lost"].includes(l.stage)).length;
    $("#adm-total").textContent = LEADS.length;
    $("#adm-week").textContent = LEADS.filter((l) => (l.createdAt?.seconds || 0) > week).length;
    $("#adm-open").textContent = LEADS.filter((l) => !["won", "lost"].includes(l.stage)).length;
    $("#adm-conv").textContent = LEADS.length ? Math.round((won / LEADS.length) * 100) + "%" + (closed ? ` (${won}/${LEADS.length})` : "") : "–";
    $("#adm-due").textContent = LEADS.filter((l) => l.followUp && l.followUp <= t && !["won", "lost"].includes(l.stage)).length;
    $("#adm-wa").textContent = EVENTS.filter((e) => e.type === "wa_click").length;
  }
  function renderStages() {
    $("#adm-stages").innerHTML = [["", "All"]].concat(STAGES).map(([k, l]) => `<button type="button" class="adm-stage${FILTER.stage === k ? " is-on" : ""}" data-stage="${k}">${l}<b>${k ? LEADS.filter((x) => x.stage === k).length : LEADS.length}</b></button>`).join("")
      + `<button type="button" class="adm-stage adm-due${FILTER.due ? " is-on" : ""}" data-due="1">Follow-ups due<b>${$("#adm-due").textContent}</b></button>`;
  }
  function renderSources() {
    const c = {};
    LEADS.forEach((l) => { const k = l.src || "unknown"; c[k] = c[k] || { n: 0, won: 0 }; c[k].n++; if (l.stage === "won") c[k].won++; });
    const waBy = {}; EVENTS.filter((e) => e.type === "wa_click").forEach((e) => { waBy[e.src || "unknown"] = (waBy[e.src || "unknown"] || 0) + 1; });
    const rows = Object.entries(c).sort((a, b) => b[1].n - a[1].n);
    $("#adm-src").innerHTML = rows.map(([k, v]) => `<tr><td>${esc(k)}</td><td>${v.n}</td><td>${v.won}</td><td>${waBy[k] || 0}</td></tr>`).join("") || '<tr><td colspan="4">No data yet.</td></tr>';
  }
  const calLink = (l) => {
    if (!l.followUp) return "";
    const d = l.followUp.replace(/-/g, ""), txt = encodeURIComponent(`Follow up: ${l.name} (${l.phone})`);
    const det = encodeURIComponent(`${l.product || l.interest || l.form || ""}\n${l.notes || ""}\nhttps://kakaniwealth.com/admin/`);
    return `<a class="adm-cal" target="_blank" rel="noopener" title="Add reminder to Google Calendar" href="https://calendar.google.com/calendar/render?action=TEMPLATE&text=${txt}&dates=${d}/${d}&details=${det}">📅</a>`;
  };
  function renderLeads() {
    const q = ($("#adm-search").value || "").toLowerCase(), kind = $("#adm-kind").value, t = today();
    const rows = LEADS.filter((l) => (!kind || l.form === kind) && (!FILTER.stage || l.stage === FILTER.stage)
      && (!FILTER.due || (l.followUp && l.followUp <= t && !["won", "lost"].includes(l.stage))) && (!q || JSON.stringify(l).toLowerCase().includes(q)));
    $("#adm-count").textContent = rows.length + " shown";
    const opts = (cur) => STAGES.map(([k, lb]) => `<option value="${k}"${cur === k ? " selected" : ""}>${lb}</option>`).join("");
    $("#adm-body").innerHTML = rows.map((l) => `<tr data-id="${l.id}" class="${l.followUp && l.followUp <= t && !["won", "lost"].includes(l.stage) ? "adm-overdue" : ""}">
      <td>${fmtDate(l.createdAt)}</td><td><b>${esc(l.name)}</b><br><small>${esc(l.city || "")}</small></td>
      <td><a href="https://wa.me/${esc(String(l.phone).replace(/\D/g, "").replace(/^(\d{10})$/, "91$1"))}" target="_blank" rel="noopener">${esc(l.phone)}</a><br><small>${esc(l.email || "")}</small></td>
      <td>${esc([l.form, l.product || l.interest || l.purpose || l.topic, l.offer || l.amount || l.loan_amount || l.cover].filter(Boolean).join(" · "))}<br><small>${esc(l.page || "")}</small></td>
      <td>${esc(l.src || "")}<br><small>${esc([l.medium, l.campaign, l.channel].filter(Boolean).join(" · "))}</small></td>
      <td><select class="adm-f" data-f="stage">${opts(l.stage)}</select></td>
      <td><input class="adm-f" data-f="followUp" type="date" value="${esc(l.followUp || "")}" /> ${calLink(l)}</td>
      <td><input class="adm-f" data-f="owner" placeholder="Owner" value="${esc(l.owner || "")}" maxlength="40" /></td>
      <td><textarea class="adm-f" data-f="notes" rows="2" maxlength="1000" placeholder="Notes">${esc(l.notes || "")}</textarea></td></tr>`).join("") || '<tr><td colspan="9">No enquiries match.</td></tr>';
  }
  async function saveField(id, f, v) {
    const l = LEADS.find((x) => x.id === id); if (!l) return;
    l[f] = v;
    try { await FS.updateDoc(FS.doc(db, "leads", id), { [f]: v, updatedAt: FS.serverTimestamp() }); $("#adm-saved").textContent = "Saved"; setTimeout(() => ($("#adm-saved").textContent = ""), 1500); }
    catch (e) { $("#adm-saved").textContent = "Could not save: " + niceError(e); }
    renderStats(); renderStages(); renderSources();
    if (f === "followUp") { const td = document.querySelector(`tr[data-id="${id}"] input[data-f="followUp"]`); if (td) { td.nextElementSibling?.remove(); td.insertAdjacentHTML("afterend", " " + calLink(l)); } }
  }
  if (PAGE === "admin") {
    $("#adm-search").addEventListener("input", renderLeads);
    $("#adm-kind").addEventListener("change", renderLeads);
    $("#adm-stages").addEventListener("click", (e) => {
      const b = e.target.closest(".adm-stage"); if (!b) return;
      if (b.dataset.due) { FILTER.due = !FILTER.due; } else { FILTER.stage = b.dataset.stage; FILTER.due = false; }
      renderStages(); renderLeads();
    });
    $("#adm-body").addEventListener("change", (e) => {
      const el = e.target.closest(".adm-f"); if (!el) return;
      saveField(el.closest("tr").dataset.id, el.dataset.f, el.value);
    });
    $("#adm-csv").addEventListener("click", () => {
      const cols = ["createdAt", "name", "phone", "email", "city", "form", "product", "interest", "topic", "offer", "amount", "loan_amount", "cover", "page", "src", "medium", "campaign", "referrer", "landing", "channel", "stage", "followUp", "owner", "notes", "uid"];
      const cell = (v) => `"${String(v ?? "").replace(/"/g, '""')}"`;
      const csv = [cols.join(",")].concat(LEADS.map((l) => cols.map((c) => cell(c === "createdAt" ? fmtDate(l.createdAt) : c === "stage" ? STAGE_LABEL[l.stage] || l.stage : l[c])).join(","))).join("\n");
      const a = document.createElement("a");
      a.href = URL.createObjectURL(new Blob(["﻿" + csv], { type: "text/csv" }));
      a.download = "kakani-wealth-leads-" + today() + ".csv"; a.click();
    });
    $("#adm-signout").addEventListener("click", async () => { await AU.signOut(auth); location.href = "/"; });
  }
}

function fmtDate(ts) {
  if (!ts || !ts.seconds) return "";
  return new Date(ts.seconds * 1000).toLocaleString("en-IN", { day: "2-digit", month: "short", year: "numeric", hour: "2-digit", minute: "2-digit" });
}

function niceError(e) {
  const m = {
    "auth/invalid-phone-number": "That mobile number is not valid.",
    "auth/too-many-requests": "Too many attempts. Please wait a few minutes and try again.",
    "auth/invalid-verification-code": "Incorrect OTP. Please check and try again.",
    "auth/code-expired": "The OTP has expired. Please request a new one.",
    "auth/quota-exceeded": "OTP limit reached for today. Please sign in with Google or try later.",
    "auth/popup-blocked": "Your browser blocked the Google sign-in window. Allow pop-ups and try again.",
    "auth/unauthorized-domain": "This website is not yet authorised for sign-in. Please contact us.",
    "auth/network-request-failed": "Network error. Check your connection and try again.",
    "permission-denied": "You don't have permission to do that.",
  };
  return m[e && e.code] || "Something went wrong. Please try again.";
}
