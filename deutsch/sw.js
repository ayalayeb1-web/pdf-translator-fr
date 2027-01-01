// Garde l'application sur le téléphone : réponse immédiate depuis la copie, mise à jour en arrière-plan.
const C = 'deutsch', F = ['./', 'index.html', 'icone.png'];
self.addEventListener('install', e => e.waitUntil(caches.open(C).then(c => c.addAll(F)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || !e.request.url.startsWith(self.registration.scope)) return;
  e.respondWith(caches.open(C).then(async c => {
    const copie = await c.match(e.request, { ignoreSearch: true });
    const reseau = fetch(e.request).then(r => { if (r.ok) c.put(e.request, r.clone()); return r; });
    if (!copie) return reseau;
    e.waitUntil(reseau.catch(() => {}));
    return copie;
  }));
});
