// Minimal service worker: lets GriffTunes install as an app and open even if the network blips.
const CACHE = 'grifftunes-shell-v3';
// Files that never change once published, kept on the jukebox so they load instantly and work offline.
// (If one of these files is ever replaced, give it a new name or bump ASSETS.)
const ASSETS = 'grifftunes-assets-v1';
const KEEP = [/\/vendor\//, /\/photos\//, /\/atw\//, /\/efz-bell\.mp3$/, /\/recordwall\//, /\/blackrocks\//];
// Fonts, the memorial's album cover and its photos (Wikimedia Commons): served from the copy on the jukebox, refreshed in the background.
// Chart archive, song library and facts: big files that change at most weekly. Served from the jukebox while the copy
// is under 6 hours old; after that the network is asked first, and the saved copy is the fallback when it can't be reached.
// Hey DJ (wake.js and its models in wake/) and the About text: served from the copy on the jukebox, so Hey DJ starts even
// without internet, and refreshed in the background so a retrained "Hey DJ" model arrives on the next load.
// The Josh DJ's planner (dj.js) the same way, so the DJ works in the car without signal.
const FRESHEN = [/\/wake\//, /\/wake\.js$/, /\/about\.html$/, /\/dj\.js$/];
const DATA = /\/(hot100-top20|country-top20|dance-top25|christian-top25|grad-facts|song-library|christian-hits)\.json$/, DATA_FRESH = 6 * 3600e3;
const REFRESH = [/^https:\/\/fonts\.(googleapis|gstatic)\.com\//, /^https:\/\/(upload|thumb)\.wikimedia\.org\/wikipedia\/commons\//, /^https:\/\/i\.scdn\.co\/image\/ab67616d0000b2737e12e3a6154eb79f0ee4b36c$/];
// GriffTunes Car (car.html) and Mission Control (mission.html) are their own pages: keep their offline copies apart from the jukebox's
const navKey = u => { const m = new URL(u).pathname.match(/\/(car|mission)\.html$/); return m ? `./${m[1]}.html` : './'; };
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(
  caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('grifftunes-assets-') && k !== ASSETS).map(k => caches.delete(k))))
    .then(() => self.clients.claim())
));
self.addEventListener('fetch', e => {
  const req = e.request, url = req.url;
  if (req.mode === 'navigate') {
    e.respondWith(
      fetch(req, { cache: 'no-cache' })   // always check for a newer page, so updates show up on the next reload
        // only a good page is kept; if GitHub answers with an error, the saved page opens instead
        .then(r => { if (!r.ok) return caches.match(navKey(url)).then(hit => hit || r); const copy = r.clone(); caches.open(CACHE).then(c => c.put(navKey(url), copy)); return r; })
        .catch(() => caches.match(navKey(url)))
    );
    return;
  }
  if (req.method !== 'GET' || req.headers.has('range')) return;
  if (url.startsWith(self.location.origin) && KEEP.some(r => r.test(url.split('?')[0]))) {
    e.respondWith(caches.open(ASSETS).then(async c => {
      const hit = await c.match(req, { ignoreSearch: true });
      if (hit) return hit;
      const r = await fetch(req);
      if (r.ok) c.put(req, r.clone());
      return r;
    }));
    return;
  }
  if (url.startsWith(self.location.origin) && FRESHEN.some(r => r.test(url.split('?')[0]))) {
    e.respondWith(caches.open(ASSETS).then(async c => {
      const hit = await c.match(req, { ignoreSearch: true });
      const net = fetch(req).then(r => { if (r.ok) c.put(req.url.split('?')[0], r.clone()); return r; });
      if (hit) { e.waitUntil(net.catch(() => {})); return hit; }
      return net;
    }));
    return;
  }
  if (url.startsWith(self.location.origin) && DATA.test(url.split('?')[0])) {
    e.respondWith(caches.open(ASSETS).then(async c => {
      const key = url.split('?')[0], hit = await c.match(key);
      if (hit && Date.now() - (+hit.headers.get('x-gt-at') || 0) < DATA_FRESH) return hit;
      try {
        const r = await fetch(req);
        if (r.ok) {
          const body = await r.clone().blob();
          await c.put(key, new Response(body, { headers: { 'content-type': r.headers.get('content-type') || 'application/json', 'x-gt-at': String(Date.now()) } }));
        }
        return r.ok || !hit ? r : hit;
      } catch (err) { if (hit) return hit; throw err; }
    }));
    return;
  }
  if (REFRESH.some(r => r.test(url))) {
    e.respondWith(caches.open(ASSETS).then(async c => {
      const hit = await c.match(req);
      const net = fetch(req).then(r => { if (r.ok || r.type === 'opaque') c.put(req, r.clone()); return r; });
      if (hit) { e.waitUntil(net.catch(() => {})); return hit; }
      return net;
    }));
  }
});
