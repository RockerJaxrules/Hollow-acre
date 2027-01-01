/* the whole game is kept on the device, so that it plays without a connection: every file of files.json goes into this build's drawer (live_sw.js reads it), the page first.
   What the build before had unchanged is taken from there, only the rest is fetched; a few at a time, fewer while you play. When all of it is there the older builds go,
   and the title says so. It goes on where it stopped the next time. */
(function(){var B='@@BUILD@@',N='hollow-live-';if(!window.caches||!/^https?:$/.test(location.protocol)||window.top!==window||/[?&]nokeep=1/.test(location.search))return;
var here=new URL('./',location.href).href,K=window.HA_KEEP={n:0,of:0,done:false,err:0,got:0},tag=null;
function say(){try{var t=document.getElementById('title');if(!t)return;if(!tag||!tag.isConnected){tag=document.createElement('div');tag.id='offKeep';tag.setAttribute('role','status');t.appendChild(tag);}
  var s=K.done?'Ready to play offline':K.full?'No room on this device to play offline':navigator.onLine===false?'':K.of?'Saving for offline play '+Math.min(99,Math.floor(K.n/K.of*100))+'%':'';if(tag.textContent!==s)tag.textContent=s;tag.className=K.done?'ok':'';}catch(e){}}
function wait(ms){return new Promise(function(z){setTimeout(z,ms);});}
async function get(u,o){for(var c=0;;c++){try{var r=await fetch(u,o);if(r.status===200)return r;if(r.status===404)return null;}catch(e){if(navigator.onLine===false)throw e;}if(c>3)throw new Error('kept back: '+u);await wait([800,2500,6000,15000][c]);}}
async function keep(){var k=await caches.open(N+B);if(await k.match(here+'whole')){K.done=true;say();}
  else{
    // the page: the copy just read, when it is this build's; else asked for under its name
    if(!await k.match(here)){var ok=null;for(var u of [location.href,here+'?v='+B]){var r=await get(u,{cache:u===location.href?'force-cache':'reload'}).catch(function(){return null;});if(!r)continue;var s=await r.text();if(s.indexOf('BUILD_ID="'+B+'"')>0||s.indexOf("BUILD_ID='"+B+"'")>0){ok=s;break;}}
      if(!ok)throw new Error('another build');await k.put(here,new Response(ok,{headers:{'content-type':'text/html; charset=utf-8'}}));}
    var L=await k.match(here+'files.json');if(!L){L=await get(here+'files.json?keep=1&b='+B);if(!L)throw new Error('no list');await k.put(here+'files.json',L.clone());}L=(await L.json()).files;
    var P=Object.keys(L),have={},old=[];(await k.keys()).forEach(function(q){have[decodeURI(q.url.slice(here.length))]=1;});
    for(var n of await caches.keys())if(/^hollow-live-\d+$/.test(n)&&n!==N+B){var o=await caches.open(n),m=await o.match(here+'files.json');if(m)old.push([o,(await m.json()).files]);}
    K.of=P.length;var lost=[],todo=P.filter(function(p){return !have[p];});K.n=P.length-todo.length;say();
    var one=async function(p){for(var q of old)if(q[1][p]===L[p]){var h=await q[0].match(here+p);if(h){await k.put(here+p,h);return;}}
      if(await k.match(here+p))return;var r=await get(here+encodeURI(p)+'?b='+B);if(r){await k.put(here+p,r);K.got++;}};
    var hand=async function(i){while(todo.length){while(i>1&&typeof S!=='undefined'&&S.mode==='play')await wait(400);var p=todo.shift();if(!p)return;try{await one(p);K.n++;}catch(e){if(e&&e.name==='QuotaExceededError'){K.full=true;todo.length=0;}lost.push(p);if(lost.length>30||navigator.onLine===false)todo.length=0;}if(K.n%20===0){say();await wait(15);}}};
    await Promise.all([0,1,2,3].map(hand));if(lost.length)throw new Error(lost.length+' files not here yet, '+lost[0]);await k.put(here+'whole',new Response(B));K.done=true;say();}
  // now that this one is whole, the older ones go
  for(var c of await caches.keys())if(c.indexOf(N)===0&&c!==N+B)await caches.delete(c);
  try{localStorage.setItem('hollowKept',B);}catch(e){}
  // the addresses in front of this one open without a connection too
  try{if(navigator.serviceWorker)[['../sw.js','../'],['../../../sw.js','../../../']].forEach(function(w){navigator.serviceWorker.register(w[0],{scope:w[1]}).catch(function(){});});}catch(e){}
  try{if(navigator.storage&&navigator.storage.persist&&!/Firefox/.test(navigator.userAgent))navigator.storage.persist();}catch(e){}}
var busy=false;async function go(){if(busy||K.done)return;busy=true;try{await keep();}catch(e){K.err++;K.why=String(e&&e.message||e).slice(0,120);if(e&&e.name==='QuotaExceededError')K.full=true;}busy=false;say();}
addEventListener('load',function(){var t=setInterval(function(){if(document.getElementById('loadScr'))return;clearInterval(t);var c=document.createElement('style');c.textContent=@@CSS@@;document.head.appendChild(c);setTimeout(go,2500);setInterval(function(){say();if(!K.done&&!K.full&&navigator.onLine!==false)go();},30000);},500);});
addEventListener('online',function(){setTimeout(go,3000);});})();
