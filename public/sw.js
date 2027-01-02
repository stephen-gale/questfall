// Service worker: lets the game install as an app and play offline.
// The page itself is fetched fresh from the network whenever there is one (the cached copy is only for offline), so
// a new version shows on the next launch; a game left open in the background checks version.txt when it comes back.
// Everything else is kept in one cache for good (ASSETS), not thrown away with each new version (Steve 2026-12-18: the
// loading screen was slow and came twice after a deploy, every model fetched again): scripts have hashed names, and the
// game asks for public/'s files with their contents' hash on the end (`?v=`, src/ui/asset.ts), so a changed file is a
// new address, fetched once, its old copy dropped. VERSION names only the small shell cache; bump it when files in
// public/ are added or removed.
const VERSION = 'laststand-v248';
const SHELL = [
  './', 'index.html', 'manifest.webmanifest',
  'icons/scroll-icon-192.png', 'icons/scroll-icon-512.png', 'icons/scroll-maskable-512.png', 'icons/scroll-apple-touch-icon.png', 'logo.webp',
];
const ASSETS = 'laststand-assets';

self.addEventListener('install', e => {
  // cache: 'reload' skips the browser's own HTTP cache, which can hold a page for 10 minutes on GitHub Pages.
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(SHELL.map(u => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k.startsWith('laststand-') && k !== VERSION && k !== ASSETS).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

// The game's scripts and styles from versions before this page's (it names its own), 4 MB of them a version, dropped.
async function tidy(page) {
  const html = await page.text(), cache = await caches.open(ASSETS);
  if (!html.includes('assets/')) return; // (not the game's page: a sign-in page on some Wi-Fi, say)
  await Promise.all((await cache.keys()).map(r => {
    const name = new URL(r.url).pathname.match(/\/assets\/([^/]+\.(?:js|css))$/)?.[1];
    return name && !html.includes(name) ? cache.delete(r) : null;
  }));
}

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== self.location.origin) return;
  const url = new URL(e.request.url);
  if (url.pathname.endsWith('/version.txt')) return; // (always the network: which build is live)
  // The page: network first (bypassing the HTTP cache), the cached copy only when offline.
  if (e.request.mode === 'navigate') {
    e.respondWith(fetch(e.request, { cache: 'no-store' })
      .then(res => {
        const copy = res.clone();
        if (res.ok) e.waitUntil(tidy(res.clone()).catch(() => {}));
        caches.open(VERSION).then(c => c.put('./', copy));
        return res;
      })
      .catch(() => caches.match('./')));
    return;
  }
  // A file asked for by its hash (`?v=`): the cached copy if it's this one, else fetched once and kept, any older copy
  // of the same file dropped.
  if (url.searchParams.has('v')) {
    e.respondWith(caches.open(ASSETS).then(async cache => {
      const hit = await cache.match(e.request);
      if (hit) return hit;
      // Armour moved to a site of its own (2026-12-29): a copy kept from before is moved there too, not fetched again.
      if (url.pathname.startsWith('/questfall-armour/')) {
        const before = url.href.replace('/questfall-armour/', '/questfall/'), kept = await cache.match(before);
        e.waitUntil(cache.delete(before, { ignoreSearch: true }));
        if (kept) { await cache.put(e.request, kept.clone()); return kept; }
      }
      const res = await fetch(e.request, { cache: 'no-cache' });
      if (res.ok) {
        const copy = res.clone();
        cache.keys(e.request, { ignoreSearch: true })
          .then(old => Promise.all(old.filter(r => r.url !== e.request.url).map(r => cache.delete(r))))
          .then(() => cache.put(e.request, copy));
      }
      return res;
    }));
    return;
  }
  // The rest (hashed scripts, and anything asked for without a hash): the cached copy at once, refreshed behind it.
  e.respondWith(caches.open(ASSETS).then(async cache => {
    const cached = await cache.match(e.request) ?? await caches.match(e.request);
    const network = fetch(e.request)
      .then(res => { if (res.ok) cache.put(e.request, res.clone()); return res; })
      .catch(() => cached);
    return cached || network;
  }));
});
