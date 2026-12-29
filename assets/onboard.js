/* Open your investment account: checklist progress (Firestore users/{uid}/onboarding/state, localStorage fallback)
   and link requests saved to the CRM as leads. No PAN, Aadhaar or bank data is ever collected here. */
(() => {
  const app = document.getElementById("oa-app"), gate = document.getElementById("oa-gate");
  if (!app) return;
  const steps = [...app.querySelectorAll(".oa-step")], form = document.getElementById("oa-req");
  const KEYS = steps.map((s) => s.dataset.step);
  let fb = null, state = {}, asking = "";
  const lsKey = () => "kw_onboard_" + (fb && fb.user ? fb.user.uid : "guest");
  const ev = (n, p) => { try { if (window.kwEvent) window.kwEvent(n, Object.assign({ page: "/open-account/" }, p)); } catch (e) {} };

  function render() {
    let done = 0;
    steps.forEach((s) => {
      const v = state[s.dataset.step] || "todo", st = s.querySelector(".oa-st"), b = s.querySelector(".oa-done");
      if (v === "done") done++;
      s.classList.toggle("is-done", v === "done"); s.classList.toggle("is-req", v === "requested");
      st.textContent = v === "done" ? "Done ✓" : v === "requested" ? "Link requested" : "To do";
      b.textContent = v === "done" ? "Mark as not done" : "I've done this";
    });
    document.getElementById("oa-count").textContent = `${done} of ${steps.length} done`;
    document.getElementById("oa-bar").style.width = (100 * done / steps.length) + "%";
    const next = steps.find((s) => (state[s.dataset.step] || "todo") !== "done");
    if (next && !app.dataset.opened) { open(next, true); app.dataset.opened = "1"; }
  }
  function open(s, only) {
    steps.forEach((x) => { const on = x === s ? (only || x.querySelector(".oa-body").hidden) : false; x.querySelector(".oa-body").hidden = !on; x.querySelector(".oa-head").setAttribute("aria-expanded", on); });
  }
  async function save() {
    try { localStorage.setItem(lsKey(), JSON.stringify(state)); } catch (e) {}
    if (!fb || !fb.user) return;
    try { await fb.FS.setDoc(fb.FS.doc(fb.db, "users", fb.user.uid, "onboarding", "state"), { steps: state, updatedAt: fb.FS.serverTimestamp() }); } catch (e) { console.warn("Progress kept on this device", e.code || e); }
  }
  async function load() {
    try { state = JSON.parse(localStorage.getItem(lsKey()) || "{}") || {}; } catch (e) { state = {}; }
    try {
      const d = await fb.FS.getDoc(fb.FS.doc(fb.db, "users", fb.user.uid, "onboarding", "state"));
      if (d.exists() && d.data().steps) state = Object.assign({}, state, d.data().steps);
    } catch (e) {}
    Object.keys(state).forEach((k) => { if (!KEYS.includes(k) || !["done", "requested"].includes(state[k])) delete state[k]; });
    render();
  }

  steps.forEach((s) => {
    s.querySelector(".oa-head").addEventListener("click", () => open(s));
    s.querySelector(".oa-done").addEventListener("click", () => {
      const k = s.dataset.step; state[k] = state[k] === "done" ? "todo" : "done"; if (state[k] === "todo") delete state[k];
      save(); render(); ev("onboarding_step", { step: k, status: state[k] || "todo" });
      if (state[k] === "done") { const i = steps.indexOf(s), nx = steps.slice(i + 1).find((x) => state[x.dataset.step] !== "done"); if (nx) open(nx, true); }
    });
    const a = s.querySelector(".oa-ask");
    if (a) a.addEventListener("click", () => {
      asking = s.dataset.step; form.hidden = false;
      const p = (fb && fb.profile) || {}, u = (fb && fb.user) || {};
      if (!form.name.value) form.name.value = p.name || u.displayName || "";
      if (!form.phone.value) form.phone.value = (p.phone || u.phoneNumber || "").replace(/^\+91/, "");
      if (!form.email.value) form.email.value = p.email || u.email || "";
      form.scrollIntoView({ behavior: "smooth", block: "center" }); ev("onboarding_link_click", { step: asking });
    });
  });
  form.querySelector(".oa-cancel").addEventListener("click", () => { form.hidden = true; });
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    if (!form.email.value || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(form.email.value)) { let o = form.querySelector(".cf-out"); if (!o) { o = document.createElement("div"); o.className = "cf-out"; form.appendChild(o); } o.innerHTML = '<p class="cf-err">Please enter your email: the links are sent there.</p>'; return; }
    const group = asking === "kyc" ? ["kyc"] : ["basic", "tax", "bank", "nominee"];
    const done = KEYS.filter((k) => state[k] === "done").join(",") || "none";
    form.note.value = `Account opening request: ${asking === "kyc" ? "send CAMS e-KYC link" : "register on NSE MF Invest (basic, tax, bank, nominee)"}. Steps done: ${done}.`;
    await window.kwSubmitLead(form, { form: "open-account", pkey: "account-opening" });
    if (form.querySelector(".cf-ok")) { group.forEach((k) => { if (state[k] !== "done") state[k] = "requested"; }); save(); render(); ev("onboarding_request", { step: asking }); }
  });

  const onAuth = (d) => {
    fb = d;
    if (fb && fb.user) { gate.hidden = true; app.hidden = false; load(); }
    else { gate.hidden = false; app.hidden = true; }
  };
  document.addEventListener("kw:auth", (e) => onAuth(e.detail));
  if (window.kwFB) onAuth(window.kwFB);
})();
