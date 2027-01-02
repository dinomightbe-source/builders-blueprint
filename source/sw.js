// Offline copy of the app. The version comes from the build, so a new release replaces the old files.
// Structures, progress and records live in IndexedDB and are never touched here.
const VERSION = 'bb-%VERSION%';
const FILES = ['./', './index.html', './viewer-source.txt', './manifest.webmanifest', './icon-180.png', './icon-192.png', './icon-512.png', './icon-maskable-512.png'];
// A new version waits until the player chooses Install update. The first install starts at once.
// Every file must arrive, and the page must match this version, or the old one stays in use.
self.addEventListener('install', e => e.waitUntil(caches.open(VERSION).then(async c => {
  await Promise.all(FILES.map(async f => { const r = await fetch(f, { cache: 'no-cache' }); if (!r.ok) throw Error(f); await c.put(f, r); }));
  if (!(await (await c.match('./index.html')).text()).includes("APPV='%VERSION%'")) { await caches.delete(VERSION); throw Error('mixed versions'); }
})));
self.addEventListener('message', e => { if (e.data === 'update') self.skipWaiting(); });
// Only this app's own numbered caches are removed: other apps can share this address.
const OLD = /^bb-\d+\.\d+\.\d+$/;
self.addEventListener('activate', e => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (OLD.test(k) && k !== VERSION) {
    // 5.7 carried the private farm map inside the page. Keep it on this device; it is no longer in the public files.
    try { const r = await (await caches.open(k)).match('./index.html'); if (r && (await r.clone().text()).includes('const FARMAP=')) await (await caches.open('bb-keep')).put('./old', r); } catch {}
    await caches.delete(k);
  }
  await self.clients.claim();
})()));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(caches.open(VERSION).then(async c => (await c.match(e.request, { ignoreSearch: true })) ||
    fetch(e.request).catch(() => e.request.mode === 'navigate' ? c.match('./index.html') : Response.error())));
});
