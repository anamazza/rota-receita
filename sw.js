// Gerado por tools/build_sw.py — não editar à mão.
const V="rota-receita-55d9d6ed85", LEIS="rota-receita-leis-8afc53fb1a";
const SHELL=["./","index.html","manifest.json","icons/icon-192.png","icons/icon-512.png"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(SHELL)).then(()=>self.skipWaiting()));});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V&&k!==LEIS).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));});
self.addEventListener("fetch",e=>{
  const r=e.request; if(r.method!=="GET")return;
  const u=new URL(r.url); if(u.origin!==location.origin)return;
  if(u.pathname.indexOf("/leis/")>=0){ // leis: primeiro o que já está guardado
    e.respondWith(caches.open(LEIS).then(c=>c.match(r).then(h=>h||fetch(r).then(res=>{if(res.ok)c.put(r,res.clone());return res;}))));return;
  }
  // resto: rede primeiro (para pegar versão nova), guardado como reserva sem internet
  e.respondWith(fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(V).then(c=>c.put(r,cp));}return res;})
    .catch(()=>caches.match(r,{ignoreSearch:true}).then(h=>h||caches.match("index.html"))));
});
