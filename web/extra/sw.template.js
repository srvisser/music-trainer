/* Keeps the whole app on the device. The page itself is fetched fresh when there is a connection. */
const NAME='mtt-__VERSION__',FILES=__FILES__;
self.addEventListener('install',e=>e.waitUntil(caches.open(NAME).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('mtt-')&&n!==NAME&&n!=='mtt-fonts').map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET')return;
 if(/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname))return e.respondWith(caches.open('mtt-fonts').then(async c=>await c.match(e.request)||fetch(e.request).then(r=>{if(r.ok||r.type==='opaque')c.put(e.request,r.clone());return r})));
 if(u.origin!==location.origin)return;
 if(/\/(snd|vox)\//.test(u.pathname))return e.respondWith(caches.match(u.pathname).then(r=>r||fetch(e.request)));
 e.respondWith(fetch(e.request).then(r=>{if(r.ok){const k=r.clone();caches.open(NAME).then(c=>c.put(e.request,k))}return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match('./'))))});
