const SHELL_CACHE="portfolio-shell-v3";
const CONTENT_CACHE="portfolio-content-v3";
const CURRENT=new Set([SHELL_CACHE,CONTENT_CACHE]);
self.addEventListener("install",event=>{event.waitUntil(caches.open(SHELL_CACHE).then(cache=>cache.add("/index.html")).then(()=>self.skipWaiting()))});
self.addEventListener("activate",event=>{event.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(key=>key.startsWith("portfolio-")&&!CURRENT.has(key)).map(key=>caches.delete(key)))).then(()=>self.clients.claim()))});
self.addEventListener("fetch",event=>{
 const request=event.request;if(request.method!=="GET")return;
 const url=new URL(request.url);if(url.origin!==self.location.origin)return;
 if(url.pathname==="/api/v1/public/content"){
  event.respondWith(fetch(request,{cache:"no-store"}).then(response=>{if(response.ok)caches.open(CONTENT_CACHE).then(cache=>cache.put(request,response.clone()));return response}).catch(async()=>await caches.match(request)||new Response("",{status:503})));return;
 }
 if(url.pathname.startsWith("/api/")||url.pathname.startsWith("/uploads/")||url.pathname.startsWith("/admin")||url.pathname.startsWith("/auth/"))return;
 if(request.mode==="navigate"){
  event.respondWith(fetch(request).then(response=>{if(response.ok)caches.open(SHELL_CACHE).then(cache=>cache.put("/index.html",response.clone()));return response}).catch(()=>caches.match("/index.html")));return;
 }
 if(["script","style","font","image"].includes(request.destination))event.respondWith(caches.match(request).then(hit=>hit||fetch(request).then(response=>{if(response.ok)caches.open(SHELL_CACHE).then(cache=>cache.put(request,response.clone()));return response})));
});
