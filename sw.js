// Kakani Wealth service worker: makes the site installable and usable offline.
// Bump VERSION whenever styles.css / script.js / assets change so users get fresh files.
const VERSION = "kw-v24";
const CORE = [
  "/", "/offline/", "/styles.css", "/script.js", "/manifest.webmanifest",
  "/assets/firebase-config.js", "/assets/auth.js", "/assets/bot.js",
  "/assets/icons/icon-192.png", "/assets/icons/icon-512.png", "/assets/icons/apple-touch-icon.png",
  "/calculators/sip-calculator/", "/calculators/emi-calculator/", "/calculators/fd-calculator/",
  "/fixed-deposits/compare-fd-rates/", "/app/",
];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(VERSION).then((c) => c.addAll(CORE)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== VERSION).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});

self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return; // fonts, Firebase, WhatsApp: straight to network
  if (req.mode === "navigate") {
    // Pages: network first (fresh content), fall back to cache, then offline page
    e.respondWith(
      fetch(req).then((res) => { const copy = res.clone(); caches.open(VERSION).then((c) => c.put(req, copy)); return res; })
        .catch(() => caches.match(req, { ignoreSearch: true }).then((r) => r || caches.match("/offline/")))
    );
    return;
  }
  // Static files: cache first, refresh in background. Force a fresh request for JS bundles
  // so security and availability fixes are not hidden behind a still-fresh browser HTTP cache.
  e.respondWith(
    caches.match(req).then((hit) => {
      const refresh = url.pathname === "/script.js" || url.pathname === "/assets/auth.js";
      const net = fetch(req, refresh ? { cache: "reload" } : {}).then((res) => { if (res.ok) { const copy = res.clone(); caches.open(VERSION).then((c) => c.put(req, copy)); } return res; }).catch(() => hit || caches.match(req, { ignoreSearch: true }));
      return hit || net;
    })
  );
});
