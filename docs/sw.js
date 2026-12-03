/* Hashed assets are cache-first. HTML is network-first.
   GitHub Pages cannot set cache headers, so the hash in the filename is the cache key.
   This worker does not call clients.claim, so the first view stays uncached. */
const CACHE = "sfb-v1";
self.addEventListener("install", function () {});
self.addEventListener("activate", function (event) {
  event.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return k !== CACHE; }).map(function (k) { return caches.delete(k); }));
  }));
});
self.addEventListener("fetch", function (event) {
  var req = event.request;
  if (req.method !== "GET") return;
  var url = new URL(req.url);
  if (url.origin !== location.origin) return;
  var hashed = /\/assets\/.+\.[a-f0-9]{10}\.\w+$/.test(url.pathname);
  if (hashed) {
    event.respondWith(caches.open(CACHE).then(function (cache) {
      return cache.match(req).then(function (hit) {
        if (hit) return hit;
        return fetch(req).then(function (res) {
          if (res.ok) cache.put(req, res.clone());
          return res;
        });
      });
    }));
    return;
  }
  if (req.mode === "navigate") {
    event.respondWith(fetch(req).catch(function () { return caches.match(req); }));
  }
});
