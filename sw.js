// Offline support: keeps the app and question bank on the phone.
// Opens instantly from the saved copy, and fetches any new version in the background for next time.
const C='fcps2-bd6fa540c2';
// An update file installed from the app (Install update) lives in its own cache and is never cleared here.
const UPC='fcps2-user-update';
const ASSETS=['./','./index.html','./manifest.webmanifest','./icon-180.png','./icon-192.png','./icon-512.png','./icon-maskable.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(ASSETS.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C&&k!==UPC).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const r=e.request; if(r.method!=='GET'||new URL(r.url).origin!==location.origin) return;
  const key=r.mode==='navigate'?'./index.html':r;
  e.respondWith(caches.open(C).then(async c=>{
    const hit=await c.match(key,{ignoreSearch:true});
    const net=fetch(r).then(res=>{if(res.ok) c.put(key,res.clone());return res}).catch(()=>hit);
    return hit||net;
  }));
});
