import re,sys
src=open('/home/user/books/index.html').read()
s=src
def r(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:80],s.count(a))
    s=s.replace(a,b)
# head
r('<meta name="viewport" content="width=device-width,initial-scale=1">','''<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="theme-color" content="#f5eee3" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1c1828" media="(prefers-color-scheme: dark)">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Полка">''')
s=re.sub(r'<meta name="claude:search"[^>]*>\n','',s)
r('@media(prefers-reduced-motion:reduce)','''.top{padding-top:max(clamp(20px,3vw,36px),calc(env(safe-area-inset-top,0px) + 12px))}
.wrap{padding-left:max(4vw,16px,env(safe-area-inset-left,0px));padding-right:max(4vw,16px,env(safe-area-inset-right,0px))}
.install{margin-top:16px;background:var(--sand);border-radius:20px;padding:12px 18px;display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;font-size:14px}
.install[hidden]{display:none}
#dataBtn{position:relative}#dataBtn.due::after{content:"";position:absolute;top:1px;left:calc(50% + 10px);width:11px;height:11px;border-radius:50%;background:var(--heart);border:2px solid var(--card);box-sizing:border-box}
@media(prefers-reduced-motion:reduce)''')
r('<div class="demo" id="demoBar" hidden>','<div class="install" id="installBar" hidden><span id="installText"></span><button class="btn sm pri" id="installBtn" hidden>Установить</button><button class="btn sm soft" id="installNo">Понятно</button></div>\n  <div class="demo" id="demoBar" hidden>')
# storage
r("const lsPut=()=>{if(S.demo)return;try{localStorage.setItem(LS,JSON.stringify({books:S.books,sessions:S.sessions,settings:S.settings}))}catch(e){}};","const lsPut=()=>{if(S.demo)return;idbSave()};")
a=s.index('/*SAVEFILE*/');b=s.index('/*ENDSAVEFILE*/')
s=s[:a]+r'''/*SAVEFILE*/
async function saveFile(name,text){const blob=new Blob([text],{type:'application/json'});
  try{const file=new File([blob],name,{type:'application/json'});if(/iPhone|iPad|iPod|Android/.test(navigator.userAgent)&&navigator.canShare&&navigator.canShare({files:[file]})){await navigator.share({files:[file],title:'Копия книжной полки'});return true}}catch(e){if(e&&e.name==='AbortError')return false}
  const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1500);toast('Файл сохранён в «Загрузки»');return true}
async function persistMany(){lsPut()}
'''+s[b:]
a=s.index('/*BOOT*/');b=s.index('/*ENDBOOT*/')
s=s[:a]+r'''/*BOOT*/
const DBN='knizhnaya-polka',ST='kv';let idbP=null;
const getDB=()=>idbP||(idbP=new Promise((res,rej)=>{const q=indexedDB.open(DBN,1);q.onupgradeneeded=()=>q.result.createObjectStore(ST);q.onsuccess=()=>res(q.result);q.onerror=()=>rej(q.error)}));
async function idbGet(){const d=await getDB();return new Promise((res,rej)=>{const q=d.transaction(ST).objectStore(ST).get('state');q.onsuccess=()=>res(q.result||null);q.onerror=()=>rej(q.error)})}
let saveT=null;
async function writeNow(){saveT=null;const data={books:S.books,sessions:S.sessions,settings:S.settings};
  try{const d=await getDB();await new Promise((res,rej)=>{const tx=d.transaction(ST,'readwrite');tx.objectStore(ST).put(data,'state');tx.oncomplete=res;tx.onerror=()=>rej(tx.error);tx.onabort=()=>rej(tx.error)})}
  catch(e){try{localStorage.setItem(LS,JSON.stringify(data))}catch(e2){toast('Не удалось сохранить на устройстве: освободите место')}}}
function idbSave(){clearTimeout(saveT);saveT=setTimeout(writeNow,200)}
const flush=()=>{if(saveT){clearTimeout(saveT);writeNow()}};
addEventListener('pagehide',flush);document.addEventListener('visibilitychange',()=>{if(document.hidden)flush()});
function backupDue(){const b=$('#dataBtn');const due=!S.demo&&books().length>0&&(!S.settings.lastBackup||diffD(S.settings.lastBackup,today())>14);b.classList.toggle('due',due);b.title=due?'Давно не было копии':''}
(async()=>{
  let st=null;try{st=await idbGet()}catch(e){}
  if(!st)st=lsGet();
  if(st&&(Object.keys(st.books||{}).length||Object.keys(st.sessions||{}).length)){S.books=st.books||{};S.sessions=st.sessions||{};S.settings={...S.settings,...(st.settings||{})};S.demo=false}
  else{if(st&&st.settings)S.settings={...S.settings,...st.settings};if(S.settings.noDemo)S.demo=false;else demo()}
  route();backupDue();
  $('#sync').textContent='Хранится на этом устройстве, работает без интернета';
  try{if(navigator.storage&&navigator.storage.persist)await navigator.storage.persist()}catch(e){}
})();
const _render=render;
/* install hint */
const standalone=matchMedia('(display-mode: standalone)').matches||navigator.standalone===true;
let deferred=null;
const iOS=/iPhone|iPad|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
const hideInstall=()=>{try{return localStorage.getItem('polka.noInstall')==='1'}catch(e){return false}};
if(!standalone&&!hideInstall()){
  if(iOS){$('#installText').textContent='Чтобы полка стала приложением: в Safari нажмите «Поделиться», затем «На экран „Домой“».';$('#installBar').hidden=false}
  addEventListener('beforeinstallprompt',e=>{e.preventDefault();deferred=e;$('#installText').textContent='Поставьте полку на главный экран, и она будет открываться как приложение, даже без интернета.';$('#installBtn').hidden=false;$('#installBar').hidden=false});
}
$('#installBtn').onclick=async()=>{if(!deferred)return;deferred.prompt();try{await deferred.userChoice}catch(e){}deferred=null;$('#installBar').hidden=true};
$('#installNo').onclick=()=>{$('#installBar').hidden=true;try{localStorage.setItem('polka.noInstall','1')}catch(e){}};
addEventListener('appinstalled',()=>{$('#installBar').hidden=true});
if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));
'''+s[b:]
# markBackup should refresh dot
r("function markBackup(){put('settings',{...S.settings,lastBackup:today()});dataInfo()}","function markBackup(){put('settings',{...S.settings,lastBackup:today()});dataInfo();backupDue()}")
assert 'claude.use' not in s, 'claude.use left'
open('/home/user/books-pwa/index.html','w').write(s)
open('/home/user/books-pwa/manifest.webmanifest','w').write('''{
  "name": "Моя книжная полка",
  "short_name": "Полка",
  "description": "Личный трекер чтения книг",
  "lang": "ru",
  "start_url": "./",
  "scope": "./",
  "display": "standalone",
  "orientation": "any",
  "background_color": "#f5eee3",
  "theme_color": "#f5eee3",
  "icons": [
    {"src": "icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
    {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
    {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}
  ]
}
''')
open('/home/user/books-pwa/sw.js','w').write(r'''const V='polka-v4';
const CORE=['./','index.html','manifest.webmanifest','girl-1.jpg','girl-2.jpg','girl-3.jpg','icon-192.png','icon-512.png','apple-touch-icon.png','favicon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const req=e.request;if(req.method!=='GET')return;
  const url=new URL(req.url);
  const same=url.origin===location.origin,font=/fonts\.(googleapis|gstatic)\.com$/.test(url.hostname);
  if(!same&&!font)return;
  e.respondWith(caches.open(V).then(async c=>{
    const key=req.mode==='navigate'?'index.html':req;
    const hit=await c.match(key,{ignoreSearch:same});
    const net=fetch(req).then(res=>{if(res&&(res.ok||res.type==='opaque'))c.put(key,res.clone());return res}).catch(()=>null);
    if(hit){e.waitUntil(net);return hit}
    const res=await net;return res||new Response('',{status:504})
  }));
});
''')
print('built')
