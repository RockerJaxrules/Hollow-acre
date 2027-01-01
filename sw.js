// The main address only sends you on to the game (index.html). This keeps that little page, so that the address opens without a connection too.
// Everything else has a worker of its own (hollow-acre/2d/sw.js, hollow-acre/2d/live/sw.js).
const K='hollow-door-v1',H=new URL('./',self.location).href;
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(K).then(k=>fetch(H,{cache:'reload'}).then(r=>r.ok?k.put(H,r):0)).catch(()=>{}));});
self.addEventListener('activate',e=>{e.waitUntil(self.clients.claim());});
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.mode!=='navigate'||u.origin+u.pathname.replace(/index\.html$/,'')!==H)return;
  e.respondWith(fetch(e.request).then(r=>{if(r.ok){const c=r.clone();caches.open(K).then(k=>k.put(H,c));}return r;}).catch(()=>caches.match(H).then(r=>r||Response.error())));});
