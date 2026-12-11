/* Memory Island service worker.
 * - index.html + JSON (manifest, photo list): network-first, cached copy if offline.
 * - Shell assets (icons, manifest, vendored three.js): precached, cache-first.
 * - Photos: cached the first time a memory is opened, cache-first afterwards.
 * Bump VERSION whenever shell assets change so old caches are dropped.
 */
var VERSION = 'mi-v2';
var SHELL = [
  './',
  './index.html',
  './manifest.json',
  './vendor/three.r128.min.js',
  './icons/apple-touch-icon.png',
  './icons/icon-192.png',
  './icons/icon-512.png'
];

self.addEventListener('install', function (e) {
  e.waitUntil(
    caches.open(VERSION).then(function (c) { return c.addAll(SHELL); }).then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener('activate', function (e) {
  e.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.filter(function (k) { return k !== VERSION; }).map(function (k) { return caches.delete(k); }));
    }).then(function () { return self.clients.claim(); })
  );
});

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET') return;
  var url = new URL(req.url);
  if (url.origin !== self.location.origin) return; // let CDN fallbacks behave normally

  var isPage = req.mode === 'navigate' || url.pathname.endsWith('/') || url.pathname.endsWith('.html') || url.pathname.endsWith('.json');
  if (isPage) {
    e.respondWith(
      // no-cache: always revalidate with the server, so the 10-minute HTTP cache on
      // GitHub Pages can't serve a stale copy of the game after an update
      fetch(req, { cache: 'no-cache' }).then(function (res) {
        var copy = res.clone();
        caches.open(VERSION).then(function (c) { c.put(req, copy); });
        return res;
      }).catch(function () {
        return caches.match(req).then(function (hit) { return hit || caches.match('./index.html'); });
      })
    );
    return;
  }

  e.respondWith(
    caches.match(req).then(function (hit) {
      if (hit) return hit;
      return fetch(req).then(function (res) {
        if (res.ok) {
          var copy = res.clone();
          caches.open(VERSION).then(function (c) { c.put(req, copy); });
        }
        return res;
      });
    })
  );
});
