const CACHE_NAME = 'ise3-v20';
const ASSETS = ['./', './index.html', './manifest.json', './icon.svg', './c1-192.png', './c1-512.png', './portadas.webp', './nuevas.enc', './index.enc?v=i11', './completa/', './completa/index.enc?v=i3', './completa/oficial.enc'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE_NAME).then(c => c.addAll(ASSETS))); self.skipWaiting(); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('ise3-') && k !== CACHE_NAME).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method === 'POST' && u.origin === location.origin && u.pathname.endsWith('/compartir')) {
    e.respondWith((async () => {
      const b = self.registration.scope, f = await e.request.formData(), o = {};
      for (const k of ['title', 'text', 'url']) o[k] = String(f.get(k) || '');
      await (await caches.open(CACHE_NAME)).put(b + 'compartido', new Response(JSON.stringify(o)));
      return Response.redirect(b + '#anadir', 303);
    })());
    return;
  }
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  if (u.pathname.includes('/diario/') && u.pathname.endsWith('.enc')) {
    e.respondWith((async()=>{const cache=await caches.open('lecturas-diarias-v1');const hit=await cache.match(e.request);if(hit)return hit;const r=await fetch(e.request);if(r.ok)await cache.put(e.request,r.clone()).catch(()=>{});return r})());return;
  }
  const req = e.request.mode === 'navigate' || u.pathname.endsWith('.html') || u.pathname.endsWith('/') ? new Request(e.request.url, { cache: 'no-store' }) : e.request;
  e.respondWith(fetch(req).then(r => { if (r.ok) { const c = r.clone(); caches.open(CACHE_NAME).then(cc => cc.put(e.request, c)); } return r; }).catch(() => caches.match(e.request)));
});
