// FilmCraft offline service worker (iPad home-screen app).
//
// After the first visit everything the app needs is in the Cache Storage, so it opens without a
// network connection. Media and projects never pass through here: they are read from the files
// the user picks, and saves go to the device.
//
// - index.html: network first (so an updated build is picked up), cache when offline.
// - everything else from this origin: cache first. The glue and the wasm carry `?v=<build>` in
//   their URL, so a new build gets new cache entries; older versions of the same file are pruned.

const CACHE = "filmcraft-app-v1";
const STATIC = ["audio-worklet.js", "favicon.png", "manifest.webmanifest", "apple-touch-icon.png", "icon-192.png", "icon-512.png"];

function scoped(path) {
  return new URL(path, self.registration.scope).href;
}

async function precache() {
  const cache = await caches.open(CACHE);
  const page = await fetch(scoped("./"), { cache: "no-cache" });
  if (!page.ok) return;
  const html = await page.clone().text();
  await cache.put(scoped("./"), page);
  const m = html.match(/const build = "([0-9a-f]+)"/);
  const v = m ? "?v=" + m[1] : "";
  const urls = ["filmcraft_web.js" + v, "filmcraft_web_bg.wasm" + v, ...STATIC].map(scoped);
  await Promise.all(urls.map(async (u) => {
    try {
      const r = await fetch(u, { cache: "no-cache" });
      if (r.ok) await cache.put(u, r);
    } catch (_) { /* fetched on first use instead */ }
  }));
}

self.addEventListener("install", (ev) => {
  ev.waitUntil(precache().catch(() => {}).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (ev) => {
  ev.waitUntil((async () => {
    for (const k of await caches.keys()) if (k !== CACHE) await caches.delete(k);
    await self.clients.claim();
  })());
});

async function prune(cache, url) {
  const u = new URL(url);
  if (!u.search) return;
  for (const req of await cache.keys()) {
    const o = new URL(req.url);
    if (o.pathname === u.pathname && o.search !== u.search) await cache.delete(req);
  }
}

self.addEventListener("fetch", (ev) => {
  const req = ev.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  const isPage = req.mode === "navigate" || url.pathname.endsWith("/index.html") || url.href === self.registration.scope;
  if (isPage) {
    ev.respondWith((async () => {
      const cache = await caches.open(CACHE);
      try {
        const ctrl = new AbortController();
        const t = setTimeout(() => ctrl.abort(), 4000);
        const r = await fetch(req, { signal: ctrl.signal, cache: "no-cache" });
        clearTimeout(t);
        if (r.ok) await cache.put(scoped("./"), r.clone());
        return r;
      } catch (_) {
        return (await cache.match(scoped("./"))) || Response.error();
      }
    })());
    return;
  }
  ev.respondWith((async () => {
    const cache = await caches.open(CACHE);
    const hit = await cache.match(req);
    if (hit) return hit;
    const r = await fetch(req);
    if (r.ok && r.type === "basic") {
      await cache.put(req, r.clone());
      prune(cache, req.url);
    }
    return r;
  })());
});
