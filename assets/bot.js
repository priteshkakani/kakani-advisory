/* Kakani Bot: a guided chat for mutual funds, FDs and bonds.
   Runs fully in the browser. Requests go to Kakani Wealth on WhatsApp (and to the leads
   database when sign-in is configured). It never asks for PAN, OTPs, passwords or bank details. */
(() => {
  "use strict";
  const WA = "918618302179";
  const ARN = "AMFI-registered Mutual Fund Distributor · ARN-373766";
  const RISK_LINE = "Mutual fund investments are subject to market risks, read all scheme related documents carefully.";

  const FD_TOP = [
    ["Suryoday Small Finance Bank", 8.25, 8.5], ["Jana Small Finance Bank", 8.1, 8.6], ["slice Small Finance Bank", 7.75, 7.75],
    ["Capital Small Finance Bank", 7.4, 7.9], ["HDFC Bank", 6.6, 7.2], ["ICICI Bank", 6.6, 7.2], ["SBI", 6.4, 7.05],
  ];

  const inr = (n) => "₹" + Math.round(n).toLocaleString("en-IN");
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const num = (s) => { const n = parseFloat(String(s).replace(/[₹,\s]/g, "").replace(/k$/i, "e3").replace(/l(akh)?$/i, "e5")); return isFinite(n) ? n : NaN; };
  const sipFV = (p, yrs, r) => { const i = r / 1200, n = yrs * 12; return i ? p * ((Math.pow(1 + i, n) - 1) / i) * (1 + i) : p * n; };
  const lumpFV = (p, yrs, r) => p * Math.pow(1 + r / 100, yrs);
  const HORIZON_YRS = { "Under 1 year": 1, "1–3 years": 3, "3–5 years": 5, "5–10 years": 10, "10+ years": 15 };

  // ---------------------------------------------------------------- category suggestion (general information, not advice)
  function suggest(d) {
    const h = d.horizon, r = d.risk, g = d.goal;
    if (g === "Save tax (ELSS)") return { mix: "ELSS (tax-saving) equity funds", why: "ELSS gives a Section 80C deduction (old tax regime) with the shortest lock-in among 80C options: 3 years per instalment.", ret: 12 };
    if (h === "Under 1 year" || g === "Emergency fund") return { mix: "Liquid / money-market funds", why: "For money you may need within a year, keep stability first. Avoid equity for such short horizons.", ret: 6.5 };
    if (h === "1–3 years") return { mix: "Arbitrage or short-duration debt funds", why: "Lower volatility than equity for a 1–3 year horizon.", ret: 7 };
    if (h === "3–5 years" || r === "Low") return { mix: "Hybrid funds (balanced advantage / conservative hybrid), with a small equity share", why: "A mix of equity and debt smooths the ride over 3–5 years.", ret: 9 };
    if (r === "High") return { mix: "Flexi-cap core, plus mid-cap / small-cap satellite", why: "Suits long horizons and comfort with sharp interim falls (30–50% in bad years for small caps).", ret: 12 };
    return { mix: "Large-cap / index fund core, plus a flexi-cap fund", why: "Diversified equity for a long horizon, with moderate volatility.", ret: 11 };
  }

  // ---------------------------------------------------------------- FAQ knowledge
  const FAQ = [
    { k: /what (is|are) (a )?mutual fund|mutual fund meaning|explain mutual/i, q: "What is a mutual fund?",
      a: "A mutual fund pools money from many investors and invests it in shares, bonds or money-market instruments, managed by a SEBI-registered fund house (AMC). You own units; their value (NAV) moves with the market. Your money is held by an independent custodian, not by the fund manager or by us." },
    { k: /who can invest|eligib|minor|child.*invest|huf/i, q: "Who can invest?",
      a: "Resident individuals, minors (through a parent or guardian), HUFs, NRIs (some fund houses restrict US/Canada residents), companies and trusts. You need a PAN-based KYC and a bank account in your own name." },
    { k: /how (do i|to|can i) (start|invest|begin)|how .*invest/i, q: "How do I start investing?",
      a: "1) Complete KYC once (PAN, Aadhaar, photo, bank details; we help you do it online). 2) Choose funds that fit your goal and horizon. 3) Start a SIP or a lump sum; the money goes from your bank account straight to the fund house. Tap ‘Start a SIP’ and I'll walk you through it." },
    { k: /kyc/i, q: "What is KYC and how do I check it?",
      a: "KYC is a one-time identity check (PAN, Aadhaar, photo, address, bank) registered with a KRA and valid across all fund houses. Share your name and mobile and we'll check your status and complete e-KYC with you. Please don't type your PAN or Aadhaar number in this chat." },
    { k: /minimum|min(imum)? amount|how much.*start|₹ ?100|₹ ?500/i, q: "What's the minimum amount?",
      a: "Many schemes accept SIPs from ₹100–₹500 a month and lump sums from ₹1,000–₹5,000. The exact minimum is in each scheme's documents." },
    { k: /elss|80c|tax sav/i, q: "How do tax-saving (ELSS) funds work?",
      a: "ELSS funds are equity funds with a 3-year lock-in for each instalment. Investments qualify for the Section 80C deduction (up to ₹1.5 lakh a year with other 80C items) only if you use the old tax regime." },
    { k: /tax|capital gain|ltcg|stcg/i, q: "How are mutual funds taxed?",
      a: "Under the rules in force since 23 July 2024: equity funds held over 12 months pay 12.5% on gains above ₹1.25 lakh a year, and 20% if held for 12 months or less. Debt funds bought after 1 April 2023 are taxed at your slab rate. Tax rules change, so confirm the current treatment with us or your CA before you redeem." },
    { k: /direct.*regular|regular.*direct|commission|expense ratio|how do you (earn|make)/i, q: "Direct vs regular plans: how do you earn?",
      a: "We are a mutual fund distributor, so we offer regular plans and earn a trail commission from the fund house, included in the scheme's expense ratio. Direct plans have no distributor commission and a lower expense ratio, but no distributor service. We disclose our commission on request, and you never pay us a separate fee for mutual funds." },
    { k: /exit load/i, q: "What is an exit load?",
      a: "A small fee some schemes charge if you redeem early, commonly 1% within 12 months for many equity funds. Liquid and overnight funds have little or none. It's stated in each scheme's documents." },
    { k: /safe|risk|guarantee|lose|loss/i, q: "Are mutual funds safe?",
      a: "Mutual funds are regulated by SEBI and your units are held in your name, so the structure is safe. Returns are not guaranteed: equity funds can fall sharply in the short term, and debt funds carry interest-rate and credit risk. Match the fund to your horizon. " + RISK_LINE },
    { k: /redeem|redemption|withdraw|when.*money.*(come|credit)|payout/i, q: "How fast do I get money on redemption?",
      a: "Redemption money goes only to your registered bank account, usually within 1–3 working days (liquid funds often the next working day). Tap ‘Redeem / SWP’ to raise a request." },
    { k: /pause|stop sip|skip sip|cancel sip|missed sip/i, q: "Can I pause or stop a SIP?",
      a: "Yes. Most fund houses let you pause a SIP for a few months or cancel it any time, free of charge. A missed instalment usually just isn't deducted; your bank may charge for a bounced mandate. Raise a request and we'll do it for you." },
    { k: /nri|abroad|overseas|nre|nro/i, q: "Can NRIs invest?",
      a: "Yes, through an NRE or NRO account after NRI KYC. Some fund houses don't accept investors resident in the US or Canada. Our NRI desk can tell you which schemes are open to you." },
    { k: /sip vs|lump ?sum vs|sip or lump/i, q: "SIP or lump sum?",
      a: "A SIP spreads your buying over time and builds a habit; a lump sum puts all the money to work at once. For equity, a common middle path is to park a lump sum in a liquid fund and move it in through an STP over 6–12 months." },
    { k: /stp|swp|switch/i, q: "What are STP, SWP and switch?",
      a: "STP moves a fixed amount from one fund to another at regular intervals. SWP pays you a fixed amount regularly from your investment. A switch moves money between schemes of the same fund house in one go. Each may have tax and exit-load effects; we explain them before you proceed." },
  ];

  // ---------------------------------------------------------------- UI
  function mount(host, inline) {
    host.innerHTML = `
      <div class="kwbot-head">
        <span class="kwbot-av">K</span>
        <div><p class="kwbot-title">Kakani Bot</p><p class="kwbot-sub">Mutual funds · FDs · Bonds · replies in seconds</p></div>
        ${inline ? "" : '<button class="kwbot-x" type="button" aria-label="Close chat">×</button>'}
      </div>
      <div class="kwbot-log" role="log" aria-live="polite"></div>
      <div class="kwbot-chips"></div>
      <form class="kwbot-form" autocomplete="off">
        <input class="kwbot-in" type="text" maxlength="300" placeholder="Type a message…" aria-label="Message" />
        <button class="kwbot-send" type="submit" aria-label="Send">➤</button>
      </form>
      <p class="kwbot-foot">${ARN}. ${RISK_LINE}</p>`;
    const log = host.querySelector(".kwbot-log"), chips = host.querySelector(".kwbot-chips"),
      form = host.querySelector(".kwbot-form"), input = host.querySelector(".kwbot-in");
    let flow = null, step = 0, data = {}, started = false;

    const scroll = () => { log.scrollTop = log.scrollHeight; };
    const say = (html, who = "bot") => {
      const b = document.createElement("div");
      b.className = "kwbot-msg " + who;
      b.innerHTML = html;
      log.appendChild(b); scroll();
    };
    const user = (t) => say(esc(t), "me");
    const setChips = (opts) => {
      chips.innerHTML = "";
      (opts || []).forEach((o) => {
        const c = document.createElement("button");
        c.type = "button"; c.className = "kwbot-chip"; c.textContent = o;
        c.addEventListener("click", () => handle(o));
        chips.appendChild(c);
      });
    };
    const typing = (fn, ms = 380) => {
      const t = document.createElement("div");
      t.className = "kwbot-msg bot kwbot-typing"; t.innerHTML = "<span></span><span></span><span></span>";
      log.appendChild(t); scroll();
      setTimeout(() => { t.remove(); fn(); }, ms);
    };

    const MENU = ["Start a SIP", "Invest a lump sum", "Additional purchase", "Switch / STP", "Redeem / SWP", "FD rates", "Bonds", "SIP calculator", "Ask a question", "Talk to an expert"];
    const menu = (lead = "What would you like to do?") => { flow = null; step = 0; data = {}; say(lead); setChips(MENU); input.placeholder = "Type a message…"; };

    // ---- flows: list of steps {key, ask(d), chips, type, min, optional, after(d)}
    const CONTACT = [
      { key: "name", ask: () => "Your name, please?", type: "text" },
      { key: "phone", ask: () => "Your 10-digit mobile number (the one on WhatsApp)?", type: "phone" },
      { key: "city", ask: () => "Which city are you in?", type: "text", optional: true },
    ];
    const GOALS = ["Wealth creation", "Retirement", "Child's education", "Buying a home", "Save tax (ELSS)", "Emergency fund", "Other"];
    const HORIZONS = Object.keys(HORIZON_YRS);
    const RISKS = ["Low", "Moderate", "High", "Not sure"];

    const FLOWS = {
      sip: {
        title: "Start a SIP", product: "Mutual funds", interest: "Start a SIP",
        steps: [
          { key: "goal", ask: () => "Great choice. What are you investing for?", chips: GOALS },
          { key: "horizon", ask: () => "When will you need this money?", chips: HORIZONS, skip: (d) => d.goal === "Save tax (ELSS)" },
          { key: "amount", ask: () => "How much would you like to invest every month?", chips: ["₹1,000", "₹5,000", "₹10,000", "₹25,000"], type: "amount", min: 100 },
          { key: "risk", ask: () => "If your investment fell 20% in a bad year, what would you do?", chips: ["Sell to avoid more loss", "Wait it out", "Invest more"], map: { "Sell to avoid more loss": "Low", "Wait it out": "Moderate", "Invest more": "High" } },
        ],
        summary(d) {
          const s = suggest(d), yrs = HORIZON_YRS[d.horizon] || 5, fv = sipFV(d.amount, yrs, s.ret);
          d.suggested = s.mix;
          say(`<b>Category that usually fits you:</b> ${esc(s.mix)}<br><span class="kwbot-muted">${esc(s.why)}</span>`);
          say(`<b>Illustration:</b> ${inr(d.amount)}/month for ${yrs} years at an assumed ${s.ret}% a year could grow to about <b>${inr(fv)}</b> (invested ${inr(d.amount * yrs * 12)}).<br><span class="kwbot-muted">Illustrative only. Returns are not guaranteed and can be negative.</span>`);
        },
      },
      lump: {
        title: "Invest a lump sum", product: "Mutual funds", interest: "Lump sum investment",
        steps: [
          { key: "amount", ask: () => "How much would you like to invest?", chips: ["₹50,000", "₹1,00,000", "₹5,00,000", "₹10,00,000"], type: "amount", min: 1000 },
          { key: "goal", ask: () => "What is this money for?", chips: GOALS },
          { key: "horizon", ask: () => "When will you need it?", chips: HORIZONS, skip: (d) => d.goal === "Save tax (ELSS)" },
          { key: "risk", ask: () => "How comfortable are you with ups and downs?", chips: RISKS },
        ],
        summary(d) {
          const s = suggest(d), yrs = HORIZON_YRS[d.horizon] || 5, fv = lumpFV(d.amount, yrs, s.ret);
          d.suggested = s.mix;
          say(`<b>Category that usually fits you:</b> ${esc(s.mix)}<br><span class="kwbot-muted">${esc(s.why)}</span>`);
          if (/flexi|large|mid|equity/i.test(s.mix) && d.amount >= 100000) say("For a large amount in equity, consider parking it in a liquid fund and moving it in through an <b>STP over 6–12 months</b> to spread out market timing.");
          say(`<b>Illustration:</b> ${inr(d.amount)} for ${yrs} years at an assumed ${s.ret}% a year could become about <b>${inr(fv)}</b>.<br><span class="kwbot-muted">Illustrative only. Returns are not guaranteed.</span>`);
        },
      },
      service: {
        title: "Service request", product: "Mutual funds", interest: "Service request",
        steps: [
          { key: "request", ask: () => "Which request is this?", chips: ["Additional purchase", "Switch", "STP", "Redemption", "SWP", "Pause / stop SIP", "Change bank / nominee", "Account statement"] },
          { key: "folio", ask: () => "Which scheme or folio is it for? (Type ‘Skip’ if you're not sure.)", type: "text", optional: true },
          { key: "amount", ask: (d) => /statement|nominee|bank|pause/i.test(d.request) ? null : "Amount? (In ₹, units, or ‘All’.)", type: "text", optional: true },
        ],
        summary(d) {
          const red = /redemption|swp/i.test(d.request);
          say(`Got it: <b>${esc(d.request)}</b>${d.folio ? " · " + esc(d.folio) : ""}${d.amount ? " · " + esc(d.amount) : ""}.` +
            (red ? "<br><span class=\"kwbot-muted\">Redemption money is paid only into your registered bank account.</span>" : ""));
        },
      },
      fd: {
        title: "Book an FD", product: "Fixed deposits", interest: "Bank FD",
        steps: [
          { key: "amount", ask: () => "How much would you like to deposit?", chips: ["₹1,00,000", "₹5,00,000", "₹10,00,000"], type: "amount", min: 1000 },
          { key: "tenure", ask: () => "For how long?", chips: ["Under 1 year", "1–2 years", "2–3 years", "3–5 years", "5+ years"] },
          { key: "age", ask: () => "Are you a senior citizen (60+)?", chips: ["Yes", "No"] },
        ],
        summary(d) {
          if (d.amount > 500000) say("Note: DICGC insurance covers up to <b>₹5 lakh per bank</b> (principal + interest). For larger amounts, consider splitting across banks.");
        },
      },
      bonds: {
        title: "Bonds", product: "Bonds", interest: "Bonds",
        steps: [
          { key: "interest", ask: () => "Which type interests you?", chips: ["Government bonds / T-bills", "Corporate bonds", "Tax-free bonds", "54EC capital-gain bonds", "Not sure"] },
          { key: "amount", ask: () => "Roughly how much?", chips: ["₹1,00,000", "₹5,00,000", "₹10,00,000+"], type: "amount", min: 1000 },
        ],
        summary() {},
      },
      calc: {
        title: "SIP calculator", noLead: true,
        steps: [
          { key: "amount", ask: () => "Monthly SIP amount?", chips: ["₹2,000", "₹5,000", "₹10,000"], type: "amount", min: 100 },
          { key: "years", ask: () => "For how many years?", chips: ["5", "10", "15", "20"], type: "amount", min: 1 },
          { key: "rate", ask: () => "Expected annual return (%)? 10–12% is a common long-term equity assumption.", chips: ["8", "10", "12"], type: "amount", min: 1 },
        ],
        summary(d) {
          const yrs = Math.min(d.years, 50), fv = sipFV(d.amount, yrs, Math.min(d.rate, 30)), inv = d.amount * yrs * 12;
          say(`${inr(d.amount)}/month for ${yrs} years at ${d.rate}%:<br>Invested <b>${inr(inv)}</b> → about <b>${inr(fv)}</b> (gain ${inr(fv - inv)}).<br><span class="kwbot-muted">Illustrative, not guaranteed. <a href="/calculators/step-up-sip-calculator/">Try the step-up SIP calculator →</a></span>`);
        },
      },
    };

    function begin(name, preset = {}) {
      flow = FLOWS[name]; flow.phase = "main"; step = 0; data = { ...preset }; flow.name = name;
      next();
    }

    function next() {
      if (flow.phase === undefined) flow.phase = "main";
      const list = flow.phase === "main" ? flow.steps : CONTACT;
      while (step < list.length) {
        const s = list[step];
        if (data[s.key] != null || (s.skip && s.skip(data))) { step++; continue; }
        const q = s.ask(data);
        if (!q) { step++; continue; }
        typing(() => {
          say(q);
          setChips(s.chips || (s.optional ? ["Skip"] : []));
          input.placeholder = s.type === "phone" ? "10-digit mobile number" : s.type === "amount" ? "Type an amount" : "Type your answer…";
          if (inline || host.classList.contains("open")) input.focus({ preventScroll: true });
        });
        return;
      }
      if (flow.phase === "main") {
        flow.summary(data);
        if (flow.noLead) { delete flow.phase; setTimeout(() => menu("Anything else I can help with?"), 300); return; }
        flow.phase = "ask";
        typing(() => {
          say("To follow up on this request, may Kakani Wealth use your name and mobile number to contact you by call or WhatsApp? Your details will be used for this enquiry only, not for marketing.");
          setChips(["Yes, I consent", "No, back to menu"]);
        });
        return;
      }
      if (flow.phase === "contact") return finish();
    }

    async function finish() {
      const d = data, f = flow;
      const A = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"; let rnd = "";
      crypto.getRandomValues(new Uint8Array(5)).forEach((x) => (rnd += A[x % A.length]));
      const ref = `KW-${new Date().toISOString().slice(2, 10).replace(/-/g, "")}-${rnd}`;
      // The WhatsApp link carries only the reference and topic: no amounts or other financial details in a URL.
      const url = `https://wa.me/${WA}?text=${encodeURIComponent(`Hi Kakani Wealth, (via Kakani Bot) ${f.title}\nReference: ${ref}\nName: ${d.name}`)}`;
      let res = { ok: false };
      try {
        if (window.kwDB) res = await window.kwDB.saveLead({ ...(window.kwSource ? window.kwSource() : {}), channel: "bot", leadId: ref, consent: d.consent === true, consentVersion: d.consentVersion || "bot-2026-12-v2",
          name: d.name, phone: d.phone, city: d.city, product: f.product, interest: d.request || f.interest,
          amount: typeof d.amount === "number" ? String(d.amount) : d.amount, tenure: d.tenure || d.horizon, purpose: d.goal, age: d.age,
          folio: d.folio, request: d.request, note: [d.risk && "Risk: " + d.risk, d.suggested && "Suggested: " + d.suggested].filter(Boolean).join(" · "),
          form: "kakani-bot", page: document.title.split(" | ")[0],
        });
      } catch (e) { res = { ok: false }; }
      if (res.ok && window.kwEventOnce) { window.kwEventOnce("enquiry_form_success", ref, { form: "kakani-bot", product: String(f.product || "").slice(0, 40) }); window.kwEventOnce("generate_lead", ref, { form: "kakani-bot" }); }
      say(res.ok
        ? `Thanks, ${esc(d.name.split(" ")[0])}! Your request is saved. Reference <b>${ref}</b>. A real person will contact you, usually within one working day. WhatsApp is optional:<br>
        <a class="kwbot-wa" href="${url}" target="_blank" rel="noopener noreferrer">Continue on WhatsApp</a>`
        : `Thanks, ${esc(d.name.split(" ")[0])}! I couldn't save this online just now, so please send it to us on WhatsApp so it isn't lost.<br>
        <a class="kwbot-wa" href="${url}" target="_blank" rel="noopener noreferrer">Send on WhatsApp</a>`);
      say(f.product === "Mutual funds"
        ? `<b>What happens next:</b> we check your KYC, confirm the scheme with you, and send a secure transaction link from the exchange platform. You approve it with an OTP and pay from your own bank account (UPI, net banking or mandate) straight to the fund house. We never handle your money.`
        : `<b>What happens next:</b> we'll share current options, rates and terms. You invest directly with the bank or issuer, from your own bank account.`);
      delete flow.phase; flow = null; step = 0; data = {};
      setChips(["Back to menu"]);
      input.placeholder = "Type a message…";
    }

    function answer(raw) {
      const list = flow.phase === "main" ? flow.steps : CONTACT;
      const s = list[step], t = raw.trim();
      if (/^skip$/i.test(t) && s.optional) { data[s.key] = ""; step++; return next(); }
      if (s.type === "amount") {
        const n = num(t);
        if (!isFinite(n) || n < (s.min || 0)) { say(`Please enter a number${s.min ? " of at least " + (s.min >= 100 ? inr(s.min) : s.min) : ""}.`); return; }
        data[s.key] = n;
      } else if (s.type === "phone") {
        const p = t.replace(/[^\d]/g, "").replace(/^(91|0)(?=\d{10}$)/, "");
        if (!/^[6-9]\d{9}$/.test(p)) { say("That doesn't look like a 10-digit Indian mobile number. Please try again."); return; }
        data[s.key] = p;
      } else if (s.key === "name") {
        if (t.length < 2 || /\d{5,}/.test(t)) { say("Please type your name."); return; }
        data[s.key] = t.slice(0, 80);
      } else if (s.chips && !s.optional && s.type !== "text" && !s.chips.includes(t)) {
        say("Please pick one of the options below."); setChips(s.chips); return;
      } else data[s.key] = s.map ? (s.map[t] || t) : t.slice(0, 200);
      if (/\b[A-Z]{5}\d{4}[A-Z]\b/i.test(t) || /\b\d{4}\s?\d{4}\s?\d{4}\b/.test(t)) say("<span class=\"kwbot-muted\">Tip: please don't share PAN, Aadhaar or bank numbers in chat. We'll collect KYC details securely.</span>");
      step++; next();
    }

    function intent(t) {
      const l = t.toLowerCase();
      if (/^(hi+|hello|hey|namaste|menu|back to menu|help)\b/.test(l) || /^start[!. ]*$/.test(l)) return menu("Hello! I'm Kakani Bot. I can help you invest in mutual funds, raise service requests, compare FDs and bonds, or answer questions. What would you like to do?");
      const exact = FAQ.find((f) => f.q.toLowerCase() === l);
      if (exact) { say(esc(exact.a)); return setChips(["Start a SIP", "Ask a question", "Talk to an expert", "Back to menu"]); }
      if (/^book an fd$/.test(l)) return begin("fd");
      if (/talk to an expert|expert|human|call me|advisor|adviser|pritesh/.test(l)) {
        say(`Happy to connect you with a person.<br><a class="kwbot-wa" href="https://wa.me/${WA}?text=${encodeURIComponent("Hi Kakani Wealth, I'd like to talk to an expert.")}" target="_blank" rel="noopener noreferrer">WhatsApp us</a> <a class="kwbot-link" href="/expert-call/">Book a free call →</a> <a class="kwbot-link" href="tel:+918618302179">Call +91 86183 02179</a>`);
        return setChips(MENU);
      }
      if (/^start a sip$|^sip$|start.*sip|monthly invest/.test(l)) return begin("sip");
      if (/lump ?sum|one ?time|invest a lump/.test(l)) return begin("lump");
      if (/^additional purchase$|top ?up|additional/.test(l)) return begin("service", { request: "Additional purchase" });
      if (/^switch \/ stp$/.test(l)) { say("Switch or STP?"); flow = FLOWS.service; flow.name = "service"; flow.phase = "main"; step = 0; data = {}; return setChips(["Switch", "STP"]); }
      if (/^redeem \/ swp$/.test(l)) { say("Redemption or SWP?"); flow = FLOWS.service; flow.name = "service"; flow.phase = "main"; step = 0; data = {}; return setChips(["Redemption", "SWP"]); }
      if (/redeem|redemption|withdraw|sell my|swp/.test(l) && !/how|when|fast/.test(l)) return begin("service", { request: /swp/.test(l) ? "SWP" : "Redemption" });
      if (/sip calculator|calculat/.test(l)) return begin("calc");
      if (/fd rate|fixed deposit|^fd|\bfd\b/.test(l)) {
        say("<b>Highest FD card rates</b> (December 2026, deposits under ₹3 crore):<br>" + FD_TOP.map(([b, g, s]) => `${esc(b)}: <b>${g.toFixed(2)}%</b> · senior ${s.toFixed(2)}%`).join("<br>") +
          '<br><span class="kwbot-muted">Bank FDs are insured by DICGC up to ₹5 lakh per bank. Rates change often; confirm before booking. <a href="/fixed-deposits/compare-fd-rates/">Compare all rates →</a></span>');
        return setChips(["Book an FD", "Back to menu"]);
      }
      if (/bond|g-?sec|t-?bill|54ec|ncd/.test(l)) {
        say('Bonds pay fixed interest and suit steady income. Government bonds carry the lowest credit risk; corporate bonds pay more but depend on the issuer, so check the credit rating. <a class="kwbot-link" href="/bonds/">Explore bonds →</a>');
        return begin("bonds");
      }
      if (/loan|credit card|insurance|policy|claim|cibil|credit score/.test(l)) {
        const to = /loan/.test(l) ? "/loans/" : /card/.test(l) ? "/credit-cards/" : /insur|policy|claim/.test(l) ? "/insurance/" : "/credit-score/";
        say(`We share information and comparisons on loans, cards and insurance, and connect you with the right provider; we don't sell these ourselves yet. <a class="kwbot-link" href="${to}">See the guide →</a>`);
        return setChips(["Talk to an expert", "Back to menu"]);
      }
      if (/^ask a question$/.test(l)) { say("Ask me anything about mutual funds, or pick a common question:"); return setChips(FAQ.slice(0, 8).map((f) => f.q)); }
      const hit = FAQ.find((f) => f.k.test(t));
      if (hit) { say(esc(hit.a)); return setChips(["Start a SIP", "Ask a question", "Talk to an expert", "Back to menu"]); }
      say("I'm not sure I understood. You can pick an option below, or ask a person on WhatsApp.");
      setChips([...MENU.slice(0, 6), "Talk to an expert"]);
    }

    function handle(t) {
      t = String(t).trim(); if (!t) return;
      user(t); chips.innerHTML = "";
      if (flow && flow.phase === "ask") {
        if (/^yes/i.test(t)) { data.consent = true; data.consentVersion = "bot-2026-12-v2"; flow.phase = "contact"; step = 0; return next(); }
        delete flow.phase; flow = null; return menu("No problem. Anything else?");
      }
      if (flow && /^(back to menu|menu|cancel|exit)$/i.test(t)) { delete flow.phase; flow = null; return menu("Sure. What would you like to do?"); }
      if (flow && flow.phase === "main" && flow.name === "service" && !data.request && ["Switch", "STP", "Redemption", "SWP"].includes(t)) { data.request = t; step = 0; return next(); }
      if (flow) return answer(t);
      intent(t);
    }

    form.addEventListener("submit", (e) => { e.preventDefault(); const v = input.value; input.value = ""; handle(v); });

    const start = () => {
      if (started) return; started = true;
      say("Hello! 👋 I'm <b>Kakani Bot</b>, Kakani Wealth's assistant.");
      typing(() => menu("I can help you start a SIP, invest a lump sum, raise service requests (top-up, switch, STP, redemption, SWP), compare FD rates, explore bonds, or answer questions. What would you like to do?"), 500);
    };
    return { start, focus: () => input.focus({ preventScroll: true }) };
  }

  function init() {
    const inline = document.getElementById("kwbot-inline");
    if (inline) {
      inline.classList.add("kwbot");
      const b = mount(inline, true);
      const io = "IntersectionObserver" in window ? new IntersectionObserver((es) => { if (es.some((x) => x.isIntersecting)) { b.start(); io.disconnect(); } }) : null;
      io ? io.observe(inline) : b.start();
      document.querySelectorAll("[data-kwbot-say]").forEach((el) => el.addEventListener("click", () => { inline.scrollIntoView({ behavior: "smooth", block: "center" }); b.start(); }));
      return;
    }
    if (/^\/(admin|login|account)\//.test(location.pathname)) return;
    const panel = document.createElement("div");
    panel.className = "kwbot kwbot-pop"; panel.setAttribute("role", "dialog"); panel.setAttribute("aria-label", "Kakani Bot chat");
    const btn = document.createElement("button");
    btn.type = "button"; btn.className = "kwbot-launch"; btn.setAttribute("aria-label", "Chat with Kakani Bot");
    btn.innerHTML = '<span class="kwbot-launch-ic">💬</span><span class="kwbot-launch-tx">Ask Kakani Bot</span>';
    document.body.append(panel, btn);
    const bot = mount(panel, false);
    const toggle = (open) => {
      panel.classList.toggle("open", open); btn.classList.toggle("hide", open);
      if (open) { bot.start(); setTimeout(bot.focus, 250); }
    };
    btn.addEventListener("click", () => toggle(true));
    panel.querySelector(".kwbot-x").addEventListener("click", () => toggle(false));
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && panel.classList.contains("open")) toggle(false); });
    document.querySelectorAll("[data-kwbot-say]").forEach((el) => el.addEventListener("click", (e) => { e.preventDefault(); toggle(true); }));
  }

  document.readyState === "loading" ? document.addEventListener("DOMContentLoaded", init) : init();
})();
