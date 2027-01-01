// Hollow Acre, the version people play: the worker behind the page. The whole game is kept on the device, so that it opens and plays without a connection
// (the page itself does the keeping: live_keep.js). Every build has a drawer of its own, 'hollow-live-<build>'. The one before stays until the new one is whole:
// whoever loses the connection in the middle of an update still has a whole game.
//  - the page: a glance at version.json; when that build lies here whole, it opens from here at once. A newer one comes from the network. No connection (or none
//    within four seconds): the newest whole build here
//  - pictures, packs, sounds (they are asked for under their build's name, ?b=): from the drawer; else, when the build before had the very same file, from there; else the network
//  - version.json: always the network
const N='hollow-live-',here=new URL('./',self.location).href,key=u=>u.origin+u.pathname.replace(/index\.html$/,'');
self.addEventListener('install',e=>{self.skipWaiting();});
self.addEventListener('activate',e=>{e.waitUntil(self.clients.claim());});
const builds=async()=>(await caches.keys()).filter(k=>/^hollow-live-\d+$/.test(k)).map(k=>k.slice(N.length)).sort((a,b)=>b-a);
const page=async b=>(await caches.open(N+b)).match(here),whole=async b=>!!(await (await caches.open(N+b)).match(here+'whole'));
async function kept(){const B=await builds();for(const b of B)if(await whole(b)){const p=await page(b);if(p)return p;}for(const b of B){const p=await page(b);if(p)return p;}return null;}
// the list of a build's files and what is in them (files.json), read once
const LIST={},read=async(b,ask)=>{const k=await caches.open(N+b);let r=await k.match(here+'files.json');if(!r&&ask){r=await fetch(here+'files.json?b='+b);if(!r.ok)return null;const L=await r.clone().json();if(String(L.id)!==b)return null;await k.put(here+'files.json',r);return L.files;}return r?(await r.json()).files:null;};
const list=(b,ask)=>LIST[b]||(LIST[b]=read(b,ask).catch(()=>null).then(L=>{if(!L)delete LIST[b];return L;}));
async function same(b,path){const O=(await builds()).filter(o=>o!==b);if(!O.length)return null;const L=await list(b,1);if(!L||!L[path])return null;for(const o of O){const M=await list(o);if(M&&M[path]===L[path]){const r=await (await caches.open(N+o)).match(here+path);if(r)return r;}}return null;}
async function open_(req,url){const p=await (async()=>{if(url.searchParams.has('fresh'))return null;const ask=fetch(here+'version.json?t='+Date.now(),{cache:'no-store'}).then(r=>r.ok?r.json():null).then(v=>v&&v.id?String(v.id):'?');
    const id=await Promise.race([ask,new Promise(z=>setTimeout(z,4000,''))]).catch(()=>'');if(!id)return kept();return id!=='?'&&await whole(id)?page(id):null;})().catch(()=>null);
  if(p)return p;try{return await fetch(req,{cache:'no-store'});}catch(e){const k=await kept()||await caches.match(here,{ignoreSearch:true});if(k)return k;throw e;}}
async function file(req,url,b){const k=await caches.open(N+b),u=key(url),hit=await k.match(u);if(hit)return hit;const o=u.startsWith(here)?await same(b,decodeURI(u.slice(here.length))):null;if(o){k.put(u,o.clone()).catch(()=>{});return o;}
  let r;try{r=await fetch(req);}catch(e){r=await caches.match(u,{ignoreSearch:true});if(r)return r;throw e;}if(r.ok&&r.status===200)k.put(u,r.clone()).catch(()=>{});return r;}
self.addEventListener('fetch',e=>{const req=e.request;if(req.method!=='GET')return;const url=new URL(req.url);if(url.origin!==self.location.origin||url.pathname.endsWith('version.json'))return;
  if(req.mode==='navigate'){if(key(url)===here)e.respondWith(open_(req,url));return;}
  const b=url.searchParams.get('b');if(b&&/^\d+$/.test(b)&&!url.searchParams.has('keep')){e.respondWith(file(req,url,b));return;}
  if(b)return;e.respondWith(fetch(req).catch(async x=>{const r=await caches.match(key(url),{ignoreSearch:true});if(r)return r;throw x;}));});
