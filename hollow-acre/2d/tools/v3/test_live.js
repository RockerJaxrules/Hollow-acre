// test_live.js <site folder> [way|play]   what people play, as the GitHub page serves it (<site>/index.html, <site>/hollow-acre/2d with live/ in it), in two parts.
// way: every way in leads to the new version, and only ?old=1, a frame and an app without a connection get the old one. play: it starts, plays and saves; the old
// game's saves and its own never touch; an open page goes over to a newer version by itself and carries on; it opens without a connection
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');const SITE=path.resolve(process.argv[2]||'.');
const T={html:'text/html',js:'text/javascript',json:'application/json',png:'image/png',webmanifest:'application/manifest+json'};let NEW=null,GONE=false,shy=0;const SHY=new Map();const miss=[];
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]);let f=path.join(SITE,u);if(!f.startsWith(SITE)){r.writeHead(403);return r.end();}if(f.endsWith('/'))f+='index.html';
  // the page's server is shy now and then: every 25th file asked for under a build's name is turned away, twice
  if(/[?&]b=\d/.test(q.url)&&/\/live\//.test(u)){if(!SHY.has(u))SHY.set(u,++shy%25?0:2);const k=SHY.get(u);if(k>0){SHY.set(u,k-1);r.writeHead(503);return r.end();}}
  fs.readFile(f,(e,d)=>{if(e||GONE&&/\/live\//.test(u)){miss.push(u);r.writeHead(404);return r.end();}if(NEW&&u.startsWith('/hollow-acre/2d/live/')&&/(\/|index\.html|version\.json|packs\.json)$/.test(u))d=Buffer.from(d.toString().split(NEW[0]).join(NEW[1]));
    r.writeHead(200,{'Content-Type':T[f.split('.').pop()]||'application/octet-stream'});r.end(d);});});
let ok=0,bad=0;const is=(n,v,x)=>{v?ok++:bad++;console.log((v?'ok   ':'FAIL ')+n+(v||x===undefined?'':'  got '+JSON.stringify(x)));};
(async()=>{await new Promise(r=>srv.listen(0,'127.0.0.1',r));const U='http://127.0.0.1:'+srv.address().port;const br=await chromium.launch(),ctx=await br.newContext({viewport:{width:1280,height:720}});
 await ctx.route(u=>u.hostname!=='127.0.0.1',r=>r.abort());const pg=await ctx.newPage(),errs=[];pg.on('pageerror',e=>errs.push(String(e).slice(0,200)));const ev=c=>pg.evaluate(c=>__game.ev(c),c);
 const title=()=>pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:300000});
const part=process.argv[3]||'';
 if(part!=='play'){const G='/hollow-acre/2d/',at=async(u,o)=>{const p=await ctx.newPage();await p.goto(U+u,{timeout:200000,waitUntil:'commit'});await p.waitForFunction(()=>document.readyState!=='loading',null,{timeout:200000}).catch(()=>{});await p.waitForTimeout(1500);const r=new URL(p.url());let id=await p.evaluate(()=>window.__game?__game.ev('BUILD_ID+(typeof V3!=="undefined"&&V3.on?" new":" old")'):'');await p.close();return r.pathname+' '+id;};
  const L=/^\/hollow-acre\/2d\/live\/ \d+ new$/,O=/^\/hollow-acre\/2d\/ \d+ old$/;let r;
  r=await at('/');is('the main address opens the new version',L.test(r),r);r=await at(G+'?golive=1');is('so does the old address, where the apps start',L.test(r),r);r=await at(G+'?golive=1&old=1');is('?old=1 opens the old game',O.test(r),r);
  GONE=true;r=await at(G+'?golive=1');GONE=false;is('without the new version (an app that has never been online) the old game opens',O.test(r),r);
  const p=await ctx.newPage();await p.goto(U+'/a-page-around-it');await p.setContent('<iframe src="'+U+G+'?golive=1"></iframe>',{waitUntil:'commit'});await p.waitForTimeout(6000);is('in a frame the old game stays',p.frames().slice(1).every(f=>!/\/live\//.test(f.url())),p.frames().map(f=>f.url()));await p.close();}
 if(part==='way'){is('no error',!errs.length,errs.slice(0,4));console.log(ok+' of '+(ok+bad)+' passed');await br.close();srv.close();process.exit(bad?1:0);}
 // the old game's drawer, filled by hand: a farm, the backup of it, and a setting
 await pg.goto(U+'/hollow-acre/2d/icon-192.png');const OLD='{"v":1,"t":5,"S":{"day":9}}';
 await pg.evaluate(o=>{localStorage.setItem('hollowSave1',o);localStorage.setItem('hollowSave1|v3',o);localStorage.setItem('hollowFS','old');return new Promise(r=>{const q=indexedDB.open('hollowKeep',1);q.onupgradeneeded=()=>q.result.createObjectStore('kv');q.onsuccess=()=>{const t=q.result.transaction('kv','readwrite');t.objectStore('kv').put({v:o,w:5,s:'x'},'hollowSave1|v3');t.oncomplete=()=>{q.result.close();r();};};});},OLD);
 await pg.goto(U+'/hollow-acre/2d/live/',{timeout:200000,waitUntil:'commit'});await title();
 is('both rebuild switches on',await ev("V3.on&&SH.on"));
 is('the title leads to the farm in the old game',await pg.evaluate(()=>{const a=document.getElementById('oldFarm');return !!a&&/\/hollow-acre\/2d\/\?old=1$/.test(a.href)&&a.getBoundingClientRect().width>50;}));for(const [w,h] of [[390,844],[844,390],[1280,720]]){await pg.setViewportSize({width:w,height:h});await pg.waitForTimeout(1200);const hit=await pg.evaluate(()=>{const a=document.getElementById('oldFarm'),r=a.getBoundingClientRect(),o=[];const T=document.createTreeWalker(document.getElementById('title'),NodeFilter.SHOW_TEXT);while(T.nextNode()){const n=T.currentNode,e=n.parentElement;if(!n.data.trim()||a.contains(e)||!e.checkVisibility({checkOpacity:true,checkVisibilityCSS:true}))continue;const g=document.createRange();g.selectNodeContents(n);for(const q of g.getClientRects())if(q.width&&q.left<r.right&&q.right>r.left&&q.top<r.bottom&&q.bottom>r.top){o.push(n.data.trim().slice(0,30));break;}}return o.concat(r.left<0||r.right>innerWidth||r.bottom>innerHeight?['out of the screen']:[]);});is('that line lies over nothing at '+w+'x'+h,!hit.length,hit);if(process.argv[4])await pg.screenshot({path:process.argv[4]+'_'+w+'.png'});}
 is("the old game's farm isn't seen",await ev('readSave()===null'),await ev('readSave()'));
 // begun as a player begins it, with "Skip the opening": noon of the first day, the farm theirs
 await ev("ST3.skip=true;startCine('intro')");await pg.waitForFunction(()=>__game.S.mode==='play',null,{timeout:60000}).catch(()=>{});is('a new farm starts',await ev("S.mode==='play'&&!!(S.v3&&S.v3.story)"),await ev("[S.mode,!!(S.v3&&S.v3.story)]"));await ev('S.coins=321');
 is('it saves',await ev('saveGame()'));await pg.waitForTimeout(1500);await ev('S.coins=654');   // (the last thing earned is saved as the page goes over)
 const raw=()=>pg.evaluate(()=>{const o={},d=Object.getOwnPropertyDescriptor(Storage.prototype,'length');for(const k of Object.keys(localStorage))o[k]=localStorage[k];return o;});let R=await raw();
 is("the old game's three things lie untouched",R['hollowSave1']===OLD&&R['hollowSave1|v3']===OLD&&R.hollowFS==='old');
 const own=Object.keys(R).filter(k=>!['hollowSave1','hollowSave1|v3','hollowFS'].includes(k));is('everything else kept wears its own word',own.length>0&&own.every(k=>k.startsWith('new:')),own);
 const dbs=await pg.evaluate(async()=>(await indexedDB.databases()).map(d=>d.name).sort());is('so do its databases',dbs.includes('new:hollowKeep')&&dbs.filter(n=>!n.startsWith('new:')).join()==='hollowKeep',dbs);
 const late=()=>[...SHY].filter(([,k],i)=>(i+1)%25===0);for(let q=0;q<60&&late().some(([,k])=>k>0);q++)await pg.waitForTimeout(1000);   // (it waits up to 15 s before it asks once more)
 const turned=late();is('what the server turned away was asked for again until it came ('+turned.length+' files)',turned.length>2&&turned.every(([,k])=>k===0),turned.filter(([,k])=>k).slice(0,5));
 is('nothing it asked for is missing',!miss.filter(m=>m!=='/favicon.ico').length,miss.slice(0,8));
 // a newer version comes out while the page is open
 const id=await ev('BUILD_ID');NEW=[id,String(+id+7)];await pg.evaluate(()=>dispatchEvent(new Event('focus')));
 await pg.waitForFunction(n=>window.__game&&__game.ev('BUILD_ID')===n&&['play','title'].includes(__game.S.mode)&&!document.getElementById('loadScr'),NEW[1],{timeout:300000}).catch(()=>{});
 is('an open page goes over to the newer version by itself',await ev('BUILD_ID')===NEW[1]);await pg.waitForFunction(()=>__game.S.mode==='play',null,{timeout:90000}).catch(()=>{});
 const now=()=>ev("[S.mode,S.coins,S.day,S.hour>=12&&S.hour<13,!!(S.v3&&S.v3.story)]");await pg.waitForTimeout(5000);
 is('and carries on with the farm as it stood',(await now()).join()==='play,654,1,true,true',await now());
 is('nothing of it was lost in the save',await ev('readSave().S.coins===654'));
 is('its page is kept for a time without a connection',await pg.evaluate(async()=>{for(let i=0;i<40;i++){for(const n of await caches.keys())if(n.startsWith('hollow-live')){const k=await(await caches.open(n)).keys();if(k.some(q=>/\/live\/(\?|$)/.test(q.url)))return true;}await new Promise(r=>setTimeout(r,500));}return false;}));
 is('no error',!errs.length,errs.slice(0,4));console.log(ok+' of '+(ok+bad)+' passed');await br.close();srv.close();process.exit(bad?1:0);})().catch(e=>{console.log('ERR',String(e.stack||e).slice(0,600));process.exit(1);});
