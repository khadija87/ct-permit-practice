// Service worker for CT Permit Practice.
// Network-first: always try the network for a fresh copy first, and only
// fall back to the cached copy when the network is unavailable (i.e.
// actually offline). This is what makes the "offline once loaded" promise
// true without ever trapping a visitor on a stale cached version while
// they're online -- bump CACHE_VERSION on any content/behavior change so
// old caches get swept in activate() below.

const CACHE_VERSION = 'ctpermit-v4';
const PRECACHE = [
  './',
  './index.html',
  './questions.json',
  './privacy.html',
  './manifest.webmanifest',
  './assets/signs.js',
  './assets/fonts/lato-700.woff2',
  './assets/fonts/lato-900.woff2',
  './assets/fonts/karla.woff2',
  './assets/fonts/karla-italic.woff2',
  './icons/icon-16.png',
  './icons/icon-32.png',
  './icons/icon-180.png',
  './icons/icon-192.png',
  './icons/icon-512.png',
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_VERSION).then((cache) => cache.addAll(PRECACHE)).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((names) =>
      Promise.all(names.filter((n) => n !== CACHE_VERSION).map((n) => caches.delete(n)))
    ).then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return; // only handle same-origin requests

  event.respondWith(
    fetch(req)
      .then((res) => {
        if (res && res.status === 200) {
          const copy = res.clone();
          caches.open(CACHE_VERSION).then((cache) => cache.put(req, copy));
        }
        return res;
      })
      .catch(() => caches.match(req))
  );
});
