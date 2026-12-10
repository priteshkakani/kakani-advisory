// Consent-gated analytics. Nothing loads until (1) an ID below is filled in and (2) the visitor accepts.
// Never send names, phone numbers, emails, amounts or other personal or financial data: events carry only
// the event name, page path, form type and product key.
window.KW_ANALYTICS = {
  ga4: "",        // e.g. "G-XXXXXXXXXX" (Google Analytics 4)
  gtm: "",        // e.g. "GTM-XXXXXXX" (Google Tag Manager; use either GTM or GA4 directly)
  ads: "",        // e.g. "AW-XXXXXXXXX" (Google Ads conversion tracking)
  adsLeadLabel: "", // conversion label for a saved enquiry
  metaPixel: "",  // e.g. "123456789012345" (Meta Pixel)
};
(function () {
  const A = window.KW_ANALYTICS, on = A.ga4 || A.gtm || A.ads || A.metaPixel;
  const KEY = "kw_consent";
  let state = null; try { state = localStorage.getItem(KEY); } catch (e) {}
  window.dataLayer = window.dataLayer || [];
  const ALLOWED = ["page", "form", "product", "label", "status"];
  window.kwEvent = (name, params = {}) => {
    if (state !== "yes" || !on) return;
    const p = { page: location.pathname };
    ALLOWED.forEach((k) => { if (params[k] != null) p[k] = String(params[k]).slice(0, 60); });
    window.dataLayer.push({ event: name, ...p });
    if (window.gtag) window.gtag("event", name, p);
    if (window.fbq && name === "generate_lead") window.fbq("track", "Lead");
    if (window.gtag && A.ads && A.adsLeadLabel && name === "generate_lead") window.gtag("event", "conversion", { send_to: `${A.ads}/${A.adsLeadLabel}` });
  };
  const load = () => {
    if (A.gtm) {
      window.dataLayer.push({ "gtm.start": Date.now(), event: "gtm.js" });
      const s = document.createElement("script"); s.async = true; s.src = `https://www.googletagmanager.com/gtm.js?id=${A.gtm}`; document.head.appendChild(s);
    }
    const gid = A.ga4 || A.ads;
    if (gid) {
      const s = document.createElement("script"); s.async = true; s.src = `https://www.googletagmanager.com/gtag/js?id=${gid}`; document.head.appendChild(s);
      window.gtag = function () { window.dataLayer.push(arguments); };
      window.gtag("js", new Date());
      if (A.ga4) window.gtag("config", A.ga4, { anonymize_ip: true, allow_google_signals: false, allow_ad_personalization_signals: false });
      if (A.ads) window.gtag("config", A.ads);
    }
    if (A.metaPixel) {
      !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); }; if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = "2.0"; n.queue = []; t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s); }(window, document, "script", "https://connect.facebook.net/en_US/fbevents.js");
      window.fbq("init", A.metaPixel); window.fbq("track", "PageView");
    }
  };
  if (!on) return;
  if (state === "yes") { load(); return; }
  if (state === "no") return;
  const bar = document.createElement("div");
  bar.className = "kw-consent"; bar.setAttribute("role", "dialog"); bar.setAttribute("aria-label", "Cookie choice");
  bar.innerHTML = '<p>We would like to use analytics cookies to understand which pages help visitors. No names, phone numbers or financial details are sent. <a href="/legal/cookie-policy/">Cookie policy</a></p><div><button type="button" class="btn btn-primary" data-c="no">Only essential</button><button type="button" class="btn btn-accent" data-c="yes">Accept analytics</button></div>';
  bar.addEventListener("click", (e) => {
    const c = e.target.closest("[data-c]"); if (!c) return;
    state = c.dataset.c; try { localStorage.setItem(KEY, state); } catch (x) {}
    bar.remove(); if (state === "yes") load();
  });
  document.addEventListener("DOMContentLoaded", () => document.body.appendChild(bar));
})();
