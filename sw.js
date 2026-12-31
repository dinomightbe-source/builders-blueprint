// Offline copy of the app. The version comes from the build, so a new release replaces the old files.
// Structures, progress and records live in IndexedDB and are never touched here.
const VERSION = 'bb-5.8.0';
const FILES = ['./', './index.html', './viewer-source.txt', './manifest.webmanifest', './icon-180.png', './icon-192.png', './icon-512.png', './icon-maskable-512.png'];
// A new version waits until the player chooses Install update. The first install starts at once.
self.addEventListener('install', e => e.waitUntil(caches.open(VERSION).then(c => Promise.all(FILES.map(f => fetch(f, { cache: 'no-cache' }).then(r => { if (!r.ok) throw Error(f); return c.put(f, r); }))))));
self.addEventListener('message', e => { if (e.data === 'update') self.skipWaiting(); });
self.addEventListener('activate', e => e.waitUntil(
  caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('bb-') && k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(caches.open(VERSION).then(async c => (await c.match(e.request, { ignoreSearch: true })) ||
    fetch(e.request).catch(() => e.request.mode === 'navigate' ? c.match('./index.html') : Response.error())));
});
