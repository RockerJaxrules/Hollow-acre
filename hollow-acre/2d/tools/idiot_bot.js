/* The idiot bot: plays Hollow Acre the way a careless player does, to find what breaks for people who make dumb decisions, don't read
   anything and try to skip what matters. Built on the playthrough bot (review/inpage.js and review/story.js run inside the page). It
   never changes the game: it only presses what a player can press, and reads what it needs to judge the result.

   How it plays: it skips and fast-clicks every note, talk, tip and cutscene without reading; wanders off and ignores the goal bar; mashes
   the talk and tool keys on everything (people, furniture, doors, water); opens and closes menus fast and clicks whatever is in them;
   throws away, eats and sells things in the wrong order; uses the wrong tool on the wrong thing; sleeps at odd hours or stays out all
   night; runs into walls and corners; quits mid-cutscene and continues; toggles settings while walking. With --mode touch it taps
   randomly, multi-taps and drags off the screen. With --mode coop two idiots share a farm (host and farmhand, over a local relay).
   Now and then it does one careful story step (review/story.js), the way even a careless player sometimes follows the goal, so it
   reaches later parts of the game.

   What it checks, after every action: page errors; numbers gone NaN, infinite or negative; key items, tools, car parts and story
   progress going backwards; things the goal needs thrown away, eaten or sold with no question asked; two panels open at once, the game
   paused with nothing on screen, a key or the joystick stuck down, the page scrolled; every few actions, whether the player can still
   walk (stuck in geometry); a mode the player can't get out of. At the end of a run: quit and Continue (does the save load, and load
   what was saved), a careful player's attempt to carry on the story from there (can it still be won), and, for some seeds, New game
   over a saved farm. Prompts it skipped that said something important and can't be found again in the journal are listed too.

   A run is repeatable from its seed: the bot's choices come from it, and so does the game's Math.random (timing still varies a little).

   Usage: node idiot_bot.js <url of a readable build> <outdir> [--seeds 1-24 | --seed 7] [--mins 3] [--par 2] [--mode mix|desktop|touch|coop]
          node idiot_bot.js --report <outdir>        (rebuild findings.md from the runs already in <outdir>)
   mix: seeds 0-2 mod 5 play on a desktop, 3 on a phone (touch), 4 as two players (coop).
   Writes <outdir>/runs/seed_N.json, <outdir>/shots/*.png, <outdir>/findings.json and <outdir>/findings.md (worst first). */
const {chromium,devices}=require('playwright');const fs=require('fs');const path=require('path');
const argv=process.argv.slice(2);const flag=(k,d)=>{const i=argv.indexOf(k);return i>=0&&i+1<argv.length?argv[i+1]:d;};
const REPORT_ONLY=argv[0]==='--report';
const URL_=REPORT_ONLY?null:argv[0],OUT=path.resolve((REPORT_ONLY?argv[1]:argv[1])||path.join(__dirname,'idiot_run'));
const MINS=+flag('--mins',3),PAR=Math.max(1,+flag('--par',2)),MODE=flag('--mode','mix');
const SEEDS=flag('--seed',null)?[+flag('--seed')]:(()=>{const s=flag('--seeds','1-6');const [a,b]=s.split('-').map(Number);const out=[];for(let i=a;i<=(b||a);i++)out.push(i);return out;})();
const REVIEW=path.join(__dirname,'review');
const INPAGE=fs.readFileSync(path.join(REVIEW,'inpage.js'),'utf8'),STORY=fs.readFileSync(path.join(REVIEW,'story.js'),'utf8');

// ---------------------------------------------------------------- findings: what kind, and how bad (worst first)
const KINDS=[['unwinnable','the game can no longer be won'],['save','a save that won\'t load, or loads something else'],['softlock','soft-lock: no way on'],
  ['security','the page runs what a player typed'],['quest','a key item lost or the story going backwards'],['coop','two players out of step'],
  ['geometry','the player stuck in the world'],['error','page error or exception'],['ui','the UI left broken'],['value','a negative or NaN value'],
  ['confusing','the game let a dumb action lose progress, or hid something important']];
const RANK=Object.fromEntries(KINDS.map((k,i)=>[k[0],i]));
const norm=s=>String(s).replace(/-?\d+(\.\d+)?/g,'#').replace(/\s+/g,' ').trim().slice(0,160);

// ---------------------------------------------------------------- repeatable chance
function rngOf(seed){let a=(seed*2654435761)>>>0||1;const r=()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296;};
  r.int=(lo,hi)=>lo+Math.floor(r()*(hi-lo+1));r.pick=a=>a[Math.floor(r()*a.length)];r.chance=p=>r()<p;
  r.weighted=list=>{const tot=list.reduce((s,x)=>s+x[1],0);let v=r()*tot;for(const x of list){v-=x[1];if(v<=0)return x[0];}return list[list.length-1][0];};return r;}
// the game's own Math.random, from the seed too (an init script: it runs before the game, on every load)
const seedGame=s=>{let a=s>>>0||1;Math.random=function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296;};};
// two players over a relay through this script (each in its own browser context, so each keeps its own save, as on two devices)
const relayNet=()=>{const id=[...crypto.getRandomValues(new Uint8Array(4))].map(b=>b.toString(16).padStart(2,'0')).join('');const rooms={};
  window.__relayIn=m=>{const h=rooms[m.ch];if(h)h(m);};const post=m=>{try{window.__relayOut(m);}catch(e){}};
  window.HollowNet={selfId:id,joinRoom(cfg,name){const ch='net-'+cfg.appId+'-'+name;const acts={},join=[],leave=[],known=new Set();
    rooms[ch]=m=>{if(m.from===id)return;if(m.t==='hello'||m.t==='ack'){if(!known.has(m.from)){known.add(m.from);join.forEach(f=>f(m.from));}if(m.t==='hello')post({ch,t:'ack',from:id});}
      else if(m.t==='bye'){if(known.delete(m.from))leave.forEach(f=>f(m.from));}else if(m.t==='d'&&(!m.to||m.to===id))(acts[m.a]||[]).forEach(f=>f(m.d,m.from));};
    setTimeout(()=>post({ch,t:'hello',from:id}),50);
    const R={makeAction(a,c){if(c&&c.onMessage)(acts[a]=acts[a]||[]).push((d,from)=>c.onMessage(d,{peerId:from}));return {send:(d,o)=>{post({ch,t:'d',a,d,to:(o&&o.target)||null,from:id});return Promise.resolve();}};},
      onPeerJoin:null,onPeerLeave:null,leave(){post({ch,t:'bye',from:id});delete rooms[ch];return Promise.resolve();},getPeers(){return {};}};
    join.push(p=>R.onPeerJoin&&R.onPeerJoin(p));leave.push(p=>R.onPeerLeave&&R.onPeerLeave(p));return R;}};};

// ---------------------------------------------------------------- inside the page (evaluated in the game's scope, after inpage.js)
function IDIOT_PAGE(){if(window.__id&&window.__id.v===1)return 1;
  const pb=window.__pb,vis=pb.vis,now=()=>Math.round(performance.now());
  const I=window.__id={v:1,toasts:[],texts:[],held:false,touching:false};
  // what the game tells the player: toasts, and how long each note, talk line, tip and subtitle stayed up
  // (and whether what it put on screen shows markup as text)
  I.raw=[];try{const _t=toast;toast=function(m){const r=_t.apply(this,arguments);try{I.toasts.push({t:now(),m:String(m).slice(0,240)});if(I.toasts.length>300)I.toasts.splice(0,100);
    const tc=$('toast').textContent||'';if(/<\/?(b|i|em|br|span|strong|p)\b[^>]*>/i.test(tc))I.raw.push(tc.slice(0,140));}catch(e){}return r;};}catch(e){}
  const W=[['note','#note','#noteText'],['talk','#talk','#talkLine'],['tip','#tut','#tut .tx'],['subs','#subs','#subs'],['card','#chCard.on','#chCard']];const cur={};
  setInterval(()=>{try{for(const [k,box,txt] of W){const b=document.querySelector(box),e=document.querySelector(txt);const v=b&&vis(b)&&e?pb.strip(e.innerText||e.textContent).slice(0,600):'';
    const c=cur[k];if(c&&c.text!==v){c.end=now();cur[k]=null;}if(v&&!cur[k]){let o='';try{o=pb.obj().t;}catch(x){}cur[k]={kind:k,text:v,start:now(),end:null,obj:o};I.texts.push(cur[k]);if(I.texts.length>400)I.texts.splice(0,100);}}}catch(e){}},100);
  I.drain=()=>{const t=I.texts.filter(x=>x.end!==null&&!x.taken);t.forEach(x=>x.taken=true);const q=I.toasts.splice(0);return {texts:t.map(({kind,text,start,end,obj})=>({kind,text,start,end,obj})),toasts:q};};
  const cnt=a=>{const m={};for(const b of (a||[]))m[b.kind]=(m[b.kind]||0)+1;return m;};
  I.snap=()=>{let o={};try{o=pb.obj();}catch(e){}const st=S.st||{};
    return {day:S.day,hour:+(+S.hour||0).toFixed(2),coins:S.coins,energy:Math.round(S.energy),hp:S.hp,mode:S.mode,paused:!!S.paused,room:S.room||null,x:+(+P.x).toFixed(2),z:+(+P.z).toFixed(2),
      obj:o.t||'',objText:String(o.d||'').slice(0,160),chapter:typeof sagaChapter==='function'?sagaChapter():null,
      keyItems:(S.keyItems||[]).slice(),parts:Object.assign({},S.parts||{}),tools:Object.assign({},S.tools||{}),rod:S.rod||0,candles:S.candles||0,
      seeds:Object.assign({},S.seeds||{}),inv:Object.assign({},S.inv||{}),basket:cnt(S.basket),lore:(S.lore||[]).length,journal:(S.journal||[]).length,
      carStage:S.carStage||0,carFixed:!!S.carFixed,readLetter:!!S.readLetter,foundCabin:!!S.foundCabin,looped:!!S.looped,
      st:{got:Object.assign({},st.got||{}),set:st.set||0,tithe:st.tithe||0,drawn:!!st.drawn,done:!!st.done,lettersRead:st.lettersRead||0},
      ward:Object.keys(S.ward||{}).filter(k=>S.ward[k]),altars:typeof altars!=='undefined'?altars.filter(a=>a.lit).length:0,
      trip:(()=>{try{return !!((typeof n9jTrip==='function'&&n9jTrip())||(typeof N9N!=='undefined'&&N9N.on));}catch(e){return false;}})()};};
  // what the goal on screen needs the player to keep (car parts, the pumpkins for the battery, the Ward bundles, candles, seeds)
  I.needs=()=>{const n={};let o={};try{o=pb.obj();}catch(e){}const t=o.t||'';
    try{const cs=CAR_STAGES[S.carStage||0];if(/car/i.test(t)&&cs&&cs.need){n['part:'+cs.need]=1;if(cs.need==='battery')n['basket:pumpkin']=3;}}catch(e){}
    try{if(/Ward/.test(t))for(const w of WARD)if(!(S.ward&&S.ward[w.k]))for(const r of w.need){if(r[0]==='b')n['basket:'+r[1]]=r[2];else if(r[0]==='i')n['inv:'+r[1]]=r[2];}}catch(e){}
    if(/Candles|rite|^Wait/.test(t))n.candles=3;if(/^Plant/.test(t))n['seeds:any']=1;if(/^Water/.test(t))n.water=1;
    const have={};for(const k of Object.keys(n))have[k]=I.have(k);return {goal:t,need:n,have};};
  I.have=k=>{const [a,b]=k.split(':');try{if(a==='basket')return basketCount(b);if(a==='inv')return inv(b);if(a==='part')return (S.parts||{})[b]||0;if(k==='candles')return S.candles||0;
    if(k==='water')return S.water||0;if(k==='seeds:any')return Object.values(S.seeds||{}).reduce((x,y)=>x+(+y||0),0);}catch(e){}return 0;};
  // the checks a player would notice
  I.scan=()=>{const out=[];const seen=new Set();
    const walk=(v,p,d)=>{if(out.length>12||d>5||v==null)return;if(typeof v==='number'){if(!Number.isFinite(v))out.push(['value',p+' is '+v]);return;}if(typeof v!=='object'||seen.has(v))return;seen.add(v);
      if(Array.isArray(v)){for(let i=0;i<Math.min(v.length,300);i++)walk(v[i],p+'[]',d+1);return;}for(const k of Object.keys(v))walk(v[k],p+'.'+k,d+1);};
    walk(S,'S',0);walk({x:P.x,z:P.z,fx:P.fx,fz:P.fz},'P',0);try{walk({v:M.v},'M',0);}catch(e){}
    const neg=(p,v)=>{if(typeof v==='number'&&v<0)out.push(['value',p+' is negative ('+(+v).toFixed(2)+')']);};
    neg('S.coins',S.coins);neg('S.energy',S.energy);neg('S.hp',S.hp);neg('S.water',S.water);neg('S.candles',S.candles);neg('S.fuel',S.fuel);
    for(const o of ['seeds','inv','parts'])for(const [k,v] of Object.entries(S[o]||{}))neg('S.'+o+'.'+k,v);
    (S.basket||[]).forEach(b=>neg('the value of a '+b.kind+' in the basket',b.value));
    if(!(S.day>=1))out.push(['value','S.day is '+S.day]);if(S.hour<0||S.hour>27)out.push(['value','S.hour is '+S.hour]);
    try{const h=(($('hud')||{}).innerText||'')+' '+(($('objective')||{}).innerText||'')+' '+(vis($('bagBody'))?$('bagBody').innerText:'');const m=h.match(/NaN|undefined|Infinity|\[object|-\d+ coins|Energy -\d/);
      if(m)out.push(['value','the screen shows "'+m[0]+'": '+pb.strip(h).slice(Math.max(0,h.indexOf(m[0])-50),h.indexOf(m[0])+50)]);}catch(e){}
    const u=pb.ui();const open=Object.keys(u).filter(k=>!['mode','paused','tip'].includes(k)&&u[k]);
    const pe=['note','talk','shop','bagBody','shipBin','craft','mapWrap'].map(id=>$(id)).filter(e=>vis(e));const panels=pe.filter(e=>!pe.some(o=>o!==e&&o.contains(e))).map(e=>e.id);   // (the map tab lives inside the menu)
    if(panels.length>1)out.push(['ui','two panels open at once: '+panels.join(' + ')]);
    const se=document.scrollingElement||document.documentElement;if(window.scrollY>2||window.scrollX>2||se.scrollTop>2||se.scrollLeft>2)out.push(['ui','the page itself scrolled (the game slid off screen)']);
    if(S.mode==='play'&&!S.paused&&!open.length&&$('hud')&&$('hud').hidden)out.push(['ui','the HUD is hidden during play']);
    try{const ks=Object.entries(keys).filter(([k,v])=>v&&!/Shift/.test(k)).map(([k])=>k);if(ks.length&&!I.held)out.push(['ui','the game thinks '+ks.join(', ')+' is still held after it was let go (the player walks or works on their own)']);}catch(e){}
    try{if(typeof joy!=='undefined'&&!I.touching&&(Math.abs(joy.x)>.05||Math.abs(joy.y)>.05))out.push(['ui','the joystick stays pushed with no finger down (the player walks on their own)']);}catch(e){}
    for(const t of I.raw.splice(0))out.push(['ui','a message shows raw HTML tags as text: "'+t+'"']);
    try{if(document.querySelector('.idn'))out.push(['security','the player\'s name is put on the page as HTML (a name with <b class=idn> became a real element)']);if(window.__idx)out.push(['security','the player\'s name ran as script']);}catch(e){}
    return out;};
  // can the player be here (not inside something solid), and is anything holding them still on purpose
  I.geo=()=>{const p={x:P.x,z:P.z};try{collide(p,.3);}catch(e){}let fish=false;try{fish=typeof fishing==='function'&&fishing();}catch(e){}let mg=false;try{mg=MG4.on||(typeof MG!=='undefined'&&MG.on);}catch(e){}
    let zz=false;try{zz=typeof ZB!=='undefined'&&ZB.on;}catch(e){}let pl=false;try{pl=typeof PLACE!=='undefined'&&PLACE.on;}catch(e){}
    return {push:+Math.hypot(p.x-P.x,p.z-P.z).toFixed(2),room:S.room||null,x:+(+P.x).toFixed(2),z:+(+P.z).toFixed(2),mode:S.mode,
      busy:!!(P.anim||P.sit||P.walkTo||(typeof TR!=='undefined'&&TR.ride)||S.mode!=='play'||S.paused||fish||mg||zz||pl||(typeof cine!=='undefined'&&cine)||I.overlays().length||/^(INPUT|TEXTAREA|SELECT)$/.test((document.activeElement||{}).tagName||''))};};
  // things nearby to walk to and mash keys at
  I.targets=()=>{const out=[];const add=(x,z,label,kind)=>{if(Number.isFinite(x)&&Number.isFinite(z))out.push({x:+(+x).toFixed(2),z:+(+z).toFixed(2),label:String(label).slice(0,40),kind,d:+Math.hypot(x-P.x,z-P.z).toFixed(1)});};
    try{for(const it of interact){if(it.on&&!it.on())continue;if(it.npc!==undefined||it.mush||it.cat)continue;let lb='';try{lb=it.label?it.label():'';}catch(e){}add(it.x,it.z,lb||'thing','thing');}}catch(e){}
    try{for(const n of npcs)if(!n.hide)add(n.x,n.z,(n.def&&n.def.id)||'someone','npc');}catch(e){}
    try{add(fishSpot.x,fishSpot.z,'the pond','water');}catch(e){}try{add(LAKE.x,LAKE.z-LAKE.rz+1,'the lake','water');}catch(e){}
    try{add(doorPos.x,doorPos.z,'the cabin door','door');add(binPos.x,binPos.z,'the shipping bin','bin');add(carPos.x,carPos.z,'the car','car');add(wellPos.x,wellPos.z,'the well','water');}catch(e){}
    try{if(S.room){const R=ROOMS[S.room];if(R&&R.out)add(R.ox+(R.w||6)/2,R.oz+(R.h||6)-.5,'the way out','door');}}catch(e){}
    return out.filter(t=>t.d<55).sort((a,b)=>a.d-b.d).slice(0,90);};
  // any big layer over the game that the playthrough's helper doesn't name (the wardrobe, the profile screens, a minigame's own page)
  const KNOWN=new Set(['c','app','hud','fade','lbT','lbB','joy','buttons','objective','toast','subs','crack','saved','view','title']);
  I.overlays=()=>{const vw=innerWidth,vh=innerHeight,out=[];const L=[...document.body.children,...(($('app')||{}).children||[])];
    for(const e of L){if(!e||KNOWN.has(e.id)||e.tagName==='CANVAS'||e.tagName==='SCRIPT'||!vis(e))continue;const cs=getComputedStyle(e);if(+cs.opacity<.05||cs.pointerEvents==='none')continue;
      const r=e.getBoundingClientRect();const a=Math.max(0,Math.min(r.right,vw)-Math.max(r.left,0))*Math.max(0,Math.min(r.bottom,vh)-Math.max(r.top,0));
      if(a>vw*vh*.2)out.push(e.id?'#'+e.id:e.tagName.toLowerCase()+(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\s+/)[0]:''));}
    return out;};
  // what's on screen to read back later: the journal, the lore, the goal
  I.recall=()=>{let t='';try{t+=' '+(S.lore||[]).join(' ')+' '+(S.journal||[]).map(j=>j.text).join(' ');}catch(e){}try{t+=' '+pb.obj().d;}catch(e){}
    try{openJournal();t+=' '+$('noteText').innerText;for(const b of [...document.querySelectorAll('#noteText .jtab,#noteText [data-jt],#noteText .tabs button')].slice(0,8)){try{b.click();t+=' '+$('noteText').innerText;}catch(e){}}$('noteClose').click();}catch(e){}
    try{S.paused=false;}catch(e){}return t.slice(0,200000);};
  return 1;}

// ---------------------------------------------------------------- one player: a browser page and what it saw
async function openPlayer(seed,tag,kind,hub){
  const b=await chromium.launch();
  const ctx=await b.newContext(kind==='touch'?{...devices['iPhone 13']}:{viewport:{width:1280,height:720},deviceScaleFactor:1});
  await ctx.route('**/fonts.googleapis.com/**',r=>r.abort());await ctx.route(/nostr|relay\.|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  await ctx.addInitScript(seedGame,(seed*7919+(tag==='guest'?77:13))>>>0);
  const P={seed,tag,kind,b,ctx,touch:kind==='touch',errs:[],log:[],texts:[],toasts:[],findings:[],sigs:{},shotN:0,held:new Set(),t0:Date.now(),
    W:ms=>new Promise(r=>setTimeout(r,ms))};
  if(hub){const send=(m,from)=>{for(const o of hub)if(o!==from&&o.pg)o.pg.evaluate(x=>{try{window.__relayIn&&window.__relayIn(x);}catch(e){}},m).catch(()=>{});};
    P.net={id:null,rooms:new Set()};
    await ctx.exposeBinding('__relayOut',(src,m)=>{if(m&&m.t==='hello'){P.net.id=m.from;P.net.rooms.add(m.ch);}if(m&&m.t==='bye')P.net.rooms.delete(m.ch);send(m,P);});
    // a page that reloads or closes drops its connections, and the others notice (as WebRTC does when the peer goes)
    P.netGone=()=>{if(P.net.id)for(const ch of P.net.rooms)send({ch,t:'bye',from:P.net.id},P);P.net.rooms.clear();P.net.id=null;};
    await ctx.addInitScript(relayNet);hub.push(P);}
  P.el=()=>((Date.now()-P.t0)/1000).toFixed(0)+'s';
  P.attach=pg=>{P.pg=pg;P.cdp=null;if(P.netGone){pg.on('framenavigated',f=>{if(f===pg.mainFrame())P.netGone();});pg.on('close',()=>P.netGone());}
    pg.on('pageerror',e=>{const m=String(e.message).slice(0,300);const at=String(e.stack||'').split('\n').slice(1,3).map(s=>s.trim().replace(/https?:\/\/[^ )]+\//,'')).join(' | ').slice(0,200);P.errs.push({m,at});});
    pg.on('console',m=>{if(m.type()!=='error')return;const t=m.text();if(/Failed to load resource|net::ERR|favicon|fonts\.g|WebSocket|ERR_FAILED/.test(t))return;P.errs.push({m:'console: '+t.slice(0,280),at:''});});
    pg.on('crash',()=>{P.crashed=true;P.errs.push({m:'THE PAGE CRASHED',at:''});});
    pg.on('dialog',d=>{P.dialogs=(P.dialogs||0)+1;P.lastDialog=d.type()+': '+d.message().slice(0,120);d.dismiss().catch(()=>{});});};
  P.attach(await ctx.newPage());
  const lim=(p,ms,dflt)=>Promise.race([p.catch(()=>dflt),new Promise(r=>setTimeout(()=>r(dflt),ms))]);P.lim=lim;
  P.ev=async(code,ms=8000)=>{try{return await lim(P.pg.evaluate(c=>{try{return __game.ev(c);}catch(e){return {__err:e.message};}},code),ms,{__err:'timeout'});}catch(e){return {__err:String(e.message).slice(0,200)};}};
  P.pev=(fn,arg,ms=6000)=>lim(P.pg.evaluate(fn,arg),ms,null);
  P.key=async(code,ms)=>{try{await P.pg.keyboard.down(code);P.held.add(code);await P.W(ms==null?40:ms);await P.pg.keyboard.up(code);P.held.delete(code);}catch(e){}};
  P.down=async code=>{try{await P.pg.keyboard.down(code);P.held.add(code);await P.ev('window.__id&&(__id.held=true);1',2000);}catch(e){}};
  P.upAll=async()=>{for(const c of [...P.held]){try{await P.pg.keyboard.up(c);}catch(e){}P.held.delete(c);}await P.ev('window.__id&&(__id.held=false);1',2000);};
  P.inject=async()=>{await P.ev(INPAGE);await P.ev(STORY);await P.ev('('+IDIOT_PAGE.toString()+')()');};
  P.waitTitle=()=>lim(P.pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000}),160000,null);
  P.waitPlay=ms=>lim(P.pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='play',null,{timeout:ms}),ms+2000,null);
  P.vp=()=>P.pg.viewportSize()||{width:1280,height:720};
  return P;}

// ---------------------------------------------------------------- finding something
async function find(P,kind,msg,detail){const sig=kind+'|'+norm(msg);const f=P.sigs[sig];if(f){f.count++;return f;}
  const shot=`shots/s${P.seed}${P.tag==='host'||P.tag==='guest'?P.tag[0]:''}_${String(P.shotN++).padStart(2,'0')}_${kind}.png`;
  let st=await P.ev('window.__id?__id.snap():null',4000);if(st&&st.__err)st=null;
  try{await P.pg.screenshot({path:path.join(OUT,shot),timeout:12000});}catch(e){}
  const fmt=L=>L.slice(-10).map(a=>`${a.t} ${a.a}${a.d?' ('+a.d+')':''}`);
  const rec={kind,msg:String(msg).slice(0,400),sig,seed:P.seed,player:P.tag,mode:P.kind,t:P.el(),count:1,shot,detail:detail||null,state:st,last:fmt(P.log),
    other:P.mate?{tag:P.mate.tag,last:fmt(P.mate.log)}:null};
  P.findings.push(rec);P.sigs[sig]=rec;console.log(`  [seed ${P.seed}${P.tag!=='solo'?' '+P.tag:''} ${P.el()}] ${kind.toUpperCase()}: ${rec.msg.slice(0,150)}`);return rec;}
const openUi=u=>u&&!u.__err?Object.keys(u).filter(k=>!['mode','paused','tip'].includes(k)&&u[k]):[];

// ---------------------------------------------------------------- the idiot's hands
const DIRS=['KeyW','KeyA','KeyS','KeyD'];
async function hold(P,codes,ms){for(const c of codes)await P.down(c);await P.W(ms);await P.upAll();}
async function tch(P,type,pts){try{if(!P.cdp)P.cdp=await P.ctx.newCDPSession(P.pg);await P.cdp.send('Input.dispatchTouchEvent',{type,touchPoints:(pts||[]).map((p,i)=>({x:Math.round(p[0]),y:Math.round(p[1]),id:p[2]!=null?p[2]:i}))});}catch(e){}}
async function tapAt(P,x,y){await tch(P,'touchStart',[[x,y]]);await P.W(40);await tch(P,'touchEnd',[]);}
// steer toward a point: keys on a desktop, the joystick on a phone. Gives up when it stops getting closer (there's no path finding: walls win)
async function travel(P,rng,tg,secs){const t0=Date.now();let best=1e9,stall=0;const vp=P.vp();const base=[vp.width*.22,vp.height*.74];let fing=false;
  try{while(Date.now()-t0<secs*1000){const p=await P.ev('[P.x,P.z,S.mode,S.paused?1:0]',3000);if(!Array.isArray(p)||p[2]!=='play'||p[3])break;
      const dx=tg.x-p[0],dz=tg.z-p[1],d=Math.hypot(dx,dz);if(d<1.1)break;if(d<best-.3){best=d;stall=0;}else if(++stall>6)break;
      if(P.touch){const k=52/d;const pt=[base[0]+dx*k,base[1]+dz*k];if(!fing){await tch(P,'touchStart',[base]);fing=true;await P.ev('window.__id&&(__id.touching=true);1',2000);}await tch(P,'touchMove',[pt]);await P.W(260);}
      else{await P.upAll();const ks=[];if(Math.abs(dx)>.35)ks.push(dx>0?'KeyD':'KeyA');if(Math.abs(dz)>.35)ks.push(dz>0?'KeyS':'KeyW');if(stall>2)ks.push(rng.pick(DIRS));if(rng.chance(.5))ks.push('ShiftLeft');for(const k of ks)await P.down(k);await P.W(260);}}}
  finally{if(fing){await tch(P,'touchEnd',[]);await P.ev('window.__id&&(__id.touching=false);1',2000);}await P.upAll();}
  const q=await P.ev('[P.x,P.z]',3000);return Array.isArray(q)?+Math.hypot(tg.x-q[0],tg.z-q[1]).toFixed(1):null;}
async function pickTarget(P,rng,kinds){const T=await P.ev('__id.targets()');if(!Array.isArray(T)||!T.length)return null;const L=kinds?T.filter(t=>kinds.includes(t.kind)):T;if(!L.length)return null;
  return rng.chance(.7)?rng.pick(L.slice(0,12)):rng.pick(L);}
// (and the walking keys' rows in the settings: rebinding W A S D would only stop the bot walking, which says nothing about the game)
const DENY=/delete|remove profile|log ?out|sign ?out|reset|erase|wipe|new game|join|leave (the )?farm|quit|exit|title|profile|account|cloud|privacy|http|discord|steam|itch|buy the|support|report a|credits|walk (up|left|down|right)/i;
// Settings opens with "Test: ride the No. 9 (6 days)", one press from a six-day trip away from the farm. Every third seed may press it
// (that's reported); the rest keep clear, so most runs stay on the farm and the careful player can judge the story after them.
const DENY_TRIP=new RegExp(DENY.source+'|test: ride','i');const denyOf=P=>P.seed%3===0?DENY:DENY_TRIP;
// click a random visible button inside whatever is open (the idiot doesn't read the labels, but this bot keeps clear of the ones that end the run)
async function clickRandomButton(P,rng,scope){return P.pev(([sc,r])=>{const vis=e=>e&&e.offsetParent!==null&&getComputedStyle(e).visibility!=='hidden';
    const L=[...document.querySelectorAll((sc||'')+' button,'+(sc||'')+' .chip,'+(sc||'')+' .tab,'+(sc||'')+' [data-r],'+(sc||'')+' [role=button],'+(sc||'')+' .shop-row button')].filter(e=>vis(e)&&!/^(begin|cont|mpBtn|acctOpen)$/.test(e.id)&&!e.closest('#title')&&!new RegExp(r,'i').test((e.textContent||'')+' '+(e.title||'')+' '+(e.id||'')));
    if(!L.length)return null;const e=L[Math.floor(Math.random()*L.length)];const t=(e.textContent||e.id||'').trim().slice(0,30);e.click();return t||e.id||e.className;},[scope||'',denyOf(P).source]);}

const ACT={
  async wander(P,rng){let s='';for(let i=rng.int(1,4);i>0;i--){const ks=[rng.pick(DIRS)];if(rng.chance(.35))ks.push(rng.pick(DIRS));if(rng.chance(.4))ks.push('ShiftLeft');s+=ks.join('+')+' ';await hold(P,ks,rng.int(250,2400));}return s;},
  async wallHug(P,rng){const k=rng.pick(DIRS);await hold(P,rng.chance(.5)?[k,'ShiftLeft']:[k],rng.int(2500,5000));const side=k==='KeyW'||k==='KeyS'?['KeyA','KeyD']:['KeyW','KeyS'];
    for(let i=rng.int(3,9);i>0;i--)await hold(P,[k,rng.pick(side)],rng.int(80,300));return k;},
  async travel(P,rng){const tg=await pickTarget(P,rng);if(!tg)return 'nothing near';const left=await travel(P,rng,tg,rng.int(5,14));
    for(let i=rng.int(2,8);i>0;i--){await P.key(rng.pick(['KeyX','KeyX','Space','KeyC']),rng.int(30,90));await P.W(rng.int(30,160));}return `${tg.label} (${tg.kind}, ${left} m short)`;},
  async spamKeys(P,rng){const K=[['KeyX',6],['Space',6],['KeyC',3],['KeyQ',2],['Digit1',1],['Digit2',1],['Digit3',1],['Digit4',1],['Digit5',1],['Digit6',1],['KeyE',1],['KeyB',1],['KeyJ',1],['KeyM',1],['Escape',2],['Enter',2],['Tab',1],['Digit7',1],['Digit8',1]];
    const n=rng.int(8,30);let s=[];for(let i=0;i<n;i++){const k=rng.weighted(K);s.push(k.replace(/^Key|^Digit/,''));if(rng.chance(.15))await P.down(rng.pick(DIRS));await P.key(k,rng.int(20,90));if(rng.chance(.3))await P.upAll();await P.W(rng.int(20,140));}await P.upAll();return s.join('');},
  async menuSpam(P,rng){let s=[];for(let i=rng.int(4,14);i>0;i--){if(rng.chance(.55)){const k=rng.pick(['KeyE','KeyB','KeyJ','KeyM','Escape','Tab','KeyE','KeyB']);await P.key(k,30);s.push(k.replace(/^Key/,''));}
      else{const c=await clickRandomButton(P,rng,rng.pick(['#bagBody','#note','#shop','#talk','#mapWrap','']));s.push('['+(c||'-')+']');}await P.W(rng.int(30,320));}return s.join(' ');},
  // throw away whatever the goal needs, if it can (the bag's bin, by dragging), else anything
  async trash(P,rng){await P.key('KeyB',40);await P.W(400);const cells=await P.pev(()=>{const r=e=>{const b=e.getBoundingClientRect();return [b.left+b.width/2,b.top+b.height/2];};const t=document.getElementById('invTrash');if(!t||t.offsetParent===null)return null;
      return {trash:r(t),cells:[...document.querySelectorAll('#invGrid .is')].filter(c=>c.offsetParent!==null&&!/^empty$/.test(c.getAttribute('aria-label')||'empty')&&!c.classList.contains('locked')).map(c=>({i:+c.dataset.i,name:c.getAttribute('aria-label'),at:r(c)}))};});
    if(!cells||!cells.cells||!cells.cells.length){await P.key('Escape');return 'nothing to throw';}
    const nd=await P.ev('__id.needs()');const want=nd&&nd.need?Object.keys(nd.need).map(k=>k.split(':')[1]).filter(Boolean):[];
    const pref=cells.cells.filter(c=>want.some(w=>new RegExp(w.replace(/_/g,' '),'i').test(c.name)));const c=pref.length&&rng.chance(.8)?rng.pick(pref):rng.pick(cells.cells);
    const m=P.pg.mouse;try{await m.move(c.at[0],c.at[1]);await m.down();for(let k=1;k<=6;k++){await m.move(c.at[0]+(cells.trash[0]-c.at[0])*k/6,c.at[1]+(cells.trash[1]-c.at[1])*k/6);await P.W(30);}await m.up();}catch(e){}
    await P.W(300);await P.key('Escape');return 'dragged '+c.name+' to the bin';},
  // eat things (seeds too, if the bag lets it), or hold them
  async eat(P,rng){await P.key('KeyB',40);await P.W(400);const L=await P.pev(()=>[...document.querySelectorAll('#invGrid .is')].filter(c=>c.offsetParent!==null&&(c.getAttribute('aria-label')||'empty')!=='empty').map(c=>{const b=c.getBoundingClientRect();return [b.left+b.width/2,b.top+b.height/2,c.getAttribute('aria-label')];}));
    if(!L||!L.length){await P.key('Escape');return 'empty bag';}const c=rng.pick(L);try{await P.pg.mouse.click(c[0],c[1]);}catch(e){}await P.W(200);
    const b=await P.pev(()=>{const e=document.querySelector('#invTip [data-eat],#invTip [data-place]');if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2,e.dataset.eat!=null?'ate':'held'];});
    let r='looked at '+c[2];if(b){try{await P.pg.mouse.click(b[0],b[1]);}catch(e){}r=b[2]+' '+c[2];}await P.W(200);await P.key('Escape');return r;},
  // walk to the shipping bin and ship it all
  async shipAll(P,rng){const tg=await P.ev('({x:binPos.x,z:binPos.z,label:"bin"})');if(!tg||tg.__err)return 'no bin';const left=await travel(P,rng,tg,14);
    for(let i=0;i<3;i++){await P.key('KeyX',40);await P.W(250);}let s='';for(let i=rng.int(1,5);i>0;i--){const c=await clickRandomButton(P,rng,'#shipBin');if(c)s+='['+c+']';await P.W(150);}
    await P.key('Escape');return `${left} m from the bin ${s}`;},
  // talk to someone and buy or sell whatever
  async shopChaos(P,rng){const tg=await pickTarget(P,rng,['npc']);if(!tg)return 'nobody near';await travel(P,rng,tg,12);await P.key('KeyX',40);await P.W(400);let s=tg.label+':';
    for(let i=rng.int(2,8);i>0;i--){const c=await clickRandomButton(P,rng,rng.pick(['#talk','#shop','#shop','#shopRows']));s+=' ['+(c||'-')+']';await P.W(rng.int(60,260));}await P.key('Escape');await P.key('Escape');return s;},
  async wrongTool(P,rng){const d=rng.pick(['Digit1','Digit2','Digit3','Digit4','Digit5','Digit6']);await P.key(d);const tg=await pickTarget(P,rng,['npc','water','door','thing','car','bin']);if(tg)await travel(P,rng,tg,8);
    if(rng.chance(.5))await hold(P,['Space'],rng.int(600,2200));else for(let i=rng.int(3,9);i>0;i--){await P.key(rng.pick(['Space','KeyC']),40);await P.W(80);}return d.slice(5)+' on '+(tg?tg.label:'nothing');},
  // try to sleep at a silly hour (the door and the bed)
  async sleepOdd(P,rng){const tg=await P.ev('S.room==="cabin"?{x:BEDPOS.x,z:BEDPOS.z,label:"bed"}:{x:doorPos.x,z:doorPos.z,label:"door"}');if(!tg||tg.__err)return 'no bed';await travel(P,rng,tg,14);
    for(let i=0;i<3;i++){await P.key('KeyX',40);await P.W(300);}const h=await P.ev('S.hour');return 'at the '+tg.label+' at '+(typeof h==='number'?h.toFixed(1):h);},
  // stay out past midnight, in the open (the bot waits by moving the clock on: the night passes as it would)
  async stayOut(P,rng){const h=await P.ev('S.room?0:(S.hour=Math.max(S.hour,'+(24.6+rng()*1.2).toFixed(2)+'),S.hour)');for(let i=0;i<5;i++)await ACT.wander(P,rng);return 'out at '+(typeof h==='number'?h.toFixed(2):h);},
  async reloadMid(P,rng){const u=await P.ev('__pb.ui()');return await reloadContinue(P,'quit while '+(openUi(u).join('+')||(u&&u.mode)||'playing'));},
  // open the settings while walking, and change things
  // (only the way a player gets there: E or the Menu button, then the tab. A direct call here once opened the menu over a panel that
  // was already open, and the bot reported the stack as the game's)
  async settings(P,rng){const d=rng.pick(DIRS);await P.down(d);await P.key('KeyE',40);await P.W(350);const tab=()=>P.pev(()=>{const t=[...document.querySelectorAll('#bagBody .tabs button,#bagBody .tab,#bagBody button')].find(b=>/settings/i.test(b.textContent)&&b.offsetParent!==null);if(t){t.click();return true;}return false;});
    let ok=await tab();if(!ok){await P.pev(()=>{const m=document.getElementById('btnBag');if(m&&m.offsetParent!==null)m.click();});await P.W(350);ok=await tab();}
    if(!ok){await P.upAll();return 'the menu didn\'t open';}await P.W(300);let s='';for(let i=rng.int(2,7);i>0;i--){const c=await clickRandomButton(P,rng,'#bagBody');s+='['+(c||'-')+']';await P.W(rng.int(60,250));}
    if(rng.chance(.25))await P.key('KeyF');await P.key('Escape');await P.W(200);await P.upAll();return s;},
  async clickWorld(P,rng){const vp=P.vp();let s=0;for(let i=rng.int(2,10);i>0;i--){const x=rng.int(20,vp.width-20),y=rng.int(60,vp.height-60);try{await P.pg.mouse.move(x,y);await P.pg.mouse.down();await P.W(rng.chance(.3)?rng.int(500,1500):40);await P.pg.mouse.up();}catch(e){}s++;await P.W(rng.int(30,200));}return s+' clicks';},
  // even a careless player follows the goal sometimes: one step of the careful bot (review/story.js)
  async careful(P,rng){const clr=async()=>{for(let k=0;k<12;k++){const c=await P.ev('__pb.close1()',3000);if(!c||c.__err)break;await P.W(140);}await P.ev("if(S.paused&&typeof SCENE!=='undefined'&&!SCENE&&$('note').hidden&&(!$('talk')||$('talk').hidden))S.paused=false;1");};
    await clr();const st=await P.ev('__pb.state()');if(!st||st.__err)return 'no state';let r=await P.ev('__pb.story()');if(r&&r.__err)r='ERR '+r.__err;
    if(st.room!=='undercroft'&&(r==='sleep'||/^(idle|ward|ask around|wait for)/.test(String(r))&&rng.chance(.5))){await P.ev("(()=>{try{if(S.room)leaveRoom();}catch(e){}if(S.mode!=='play')return;S.hour=Math.max(S.hour,22.5);P.x=doorPos.x;P.z=doorPos.z+.8;try{sleep();}catch(e){newDay();}})()");r+=' -> slept';}
    await P.W(900);const u=await P.ev('__pb.ui()');if(u&&u.mg)await mashMinigame(P,rng);await clr();return String(r).slice(0,90);},
  // type junk into whatever box there is (the Together tab's chat goes to the other player's screen)
  async typeJunk(P,rng){if(rng.chance(.6)){await P.key('KeyE',40);await P.W(300);const tab=rng.pick(['together','map','journal','dye','wardrobe']);
      await P.pev(t=>{const b=[...document.querySelectorAll('#bagBody .tabs button,#bagBody .tab,#bagBody button')].find(b=>new RegExp('^'+t,'i').test(b.textContent.trim())&&b.offsetParent!==null);b&&b.click();},tab);await P.W(350);}
    const ok=await P.pev(()=>{document.querySelectorAll('[data-idiot]').forEach(e=>e.removeAttribute('data-idiot'));const L=[...document.querySelectorAll('input[type=text],input[type=search],input:not([type]),textarea')].filter(e=>e.offsetParent!==null&&!e.disabled&&!e.readOnly);
      if(!L.length)return null;const e=L[Math.floor(Math.random()*L.length)];e.setAttribute('data-idiot','1');return e.id||e.name||e.placeholder||'a box';});
    if(!ok){await P.key('Escape');return 'no box';}const txt=rng.pick(JUNK);
    try{await P.pg.click('[data-idiot="1"]',{timeout:1500});await P.pg.keyboard.type(txt);await P.pg.keyboard.press('Enter');}catch(e){}await P.W(400);await P.key('Escape');await P.key('Escape');return ok+' <- '+JSON.stringify(txt).slice(0,50);},
  // mash F5: reload again before the game has even come up, a few times
  async mashReload(P,rng){const pre=await P.ev('__id.snap()');for(let i=rng.int(2,4);i>0;i--){try{await P.pg.reload({waitUntil:'commit',timeout:30000});}catch(e){}await P.W(rng.int(80,900));}
    return await reloadContinue(P,'mashing reload',false,pre&&!pre.__err?pre:null);},
  // ---- a phone
  async rotate(P,rng){const vp=P.vp();await P.pg.setViewportSize({width:vp.height,height:vp.width}).catch(()=>{});await P.W(rng.int(300,1500));for(let i=rng.int(1,3);i>0;i--)await ACT.joyWalk(P,rng);
    await P.pg.setViewportSize(vp).catch(()=>{});await P.W(400);return 'turned to '+vp.height+'x'+vp.width+' and back';},
  async tapAnywhere(P,rng){const vp=P.vp();const n=rng.int(3,12);for(let i=0;i<n;i++){await tapAt(P,rng.int(2,vp.width-2),rng.int(2,vp.height-2));await P.W(rng.int(30,250));}return n+' taps';},
  async multiTap(P,rng){const vp=P.vp();for(let i=rng.int(1,4);i>0;i--){const pts=[];for(let k=rng.int(2,4);k>0;k--)pts.push([rng.int(5,vp.width-5),rng.int(5,vp.height-5),k]);await tch(P,'touchStart',pts);await P.W(rng.int(40,300));await tch(P,'touchEnd',[]);await P.W(rng.int(40,200));}return 'multi-tap';},
  async joyWalk(P,rng){const vp=P.vp();const b=[vp.width*rng.int(10,35)/100,vp.height*rng.int(60,85)/100];await tch(P,'touchStart',[b]);await P.ev('window.__id&&(__id.touching=true);1',2000);
    const a=rng()*Math.PI*2,r=rng.int(30,80);for(let k=1;k<=4;k++){await tch(P,'touchMove',[[b[0]+Math.cos(a)*r*k/4,b[1]+Math.sin(a)*r*k/4]]);await P.W(60);}await P.W(rng.int(300,2500));await tch(P,'touchEnd',[]);await P.ev('window.__id&&(__id.touching=false);1',2000);return 'joystick '+Math.round(a*57.3)+'°';},
  // drag the joystick (or anything) right off the edge of the screen, and let go out there (or the phone cancels the touch)
  async dragOff(P,rng){const vp=P.vp();const b=[vp.width*rng.int(8,60)/100,vp.height*rng.int(40,90)/100];const end=rng.pick([[-40,b[1]],[vp.width+40,b[1]],[b[0],vp.height+60],[b[0],-30],[-30,vp.height+30]]);
    await tch(P,'touchStart',[b]);await P.ev('window.__id&&(__id.touching=true);1',2000);for(let k=1;k<=8;k++){await tch(P,'touchMove',[[b[0]+(end[0]-b[0])*k/8,b[1]+(end[1]-b[1])*k/8]]);await P.W(40);}await P.W(rng.int(100,900));
    const how=rng.chance(.7)?'touchEnd':'touchCancel';await tch(P,how,[]);await P.ev('window.__id&&(__id.touching=false);1',2000);return 'dragged off to '+end.map(Math.round).join(',')+', '+how;},
  async tapButtons(P,rng){let s=[];for(let i=rng.int(3,10);i>0;i--){const at=await P.pev(r=>{const L=[...document.querySelectorAll('button,.chip,.tab,[role=button],.hot')].filter(e=>e.offsetParent!==null&&!new RegExp(r,'i').test((e.textContent||'')+' '+(e.id||'')));
      if(!L.length)return null;const e=L[Math.floor(Math.random()*L.length)];const b=e.getBoundingClientRect();return [b.left+b.width/2,b.top+b.height/2,(e.textContent||e.id||'').trim().slice(0,20)];},denyOf(P).source);
      if(!at)break;await tapAt(P,at[0],at[1]);s.push(at[2]);await P.W(rng.int(40,300));}return s.join(' | ');},
  async mashAct(P,rng){const at=await P.pev(()=>{const e=['btnUse','btnAct'].map(i=>document.getElementById(i)).find(e=>e&&e.offsetParent!==null);if(!e)return null;const b=e.getBoundingClientRect();return [b.left+b.width/2,b.top+b.height/2];});if(!at)return 'no button';
    const n=rng.int(5,20);for(let i=0;i<n;i++){await tapAt(P,at[0],at[1]);await P.W(rng.int(20,120));}return n+' taps on the action button';},
};
const JUNK=['<b class="idn">hi</b>','<img src=x onerror="window.__idx=1">','"; alert(1); //','NaN','-1','99999999999999','','     ','💀'.repeat(24),'a'.repeat(300),'{{7*7}} ${7*7}','\u202Eolleh','null','undefined'];
const DESK=[['wander',14],['wallHug',4],['travel',10],['spamKeys',12],['menuSpam',8],['trash',3],['eat',2],['shipAll',2],['shopChaos',3],['wrongTool',4],['sleepOdd',2],['stayOut',1],['reloadMid',2],['settings',3],['careful',10],['clickWorld',4],['typeJunk',3],['mashReload',1]];
const TOUCH=[['tapAnywhere',10],['multiTap',5],['joyWalk',12],['dragOff',6],['tapButtons',10],['mashAct',6],['menuSpam',4],['trash',2],['eat',2],['shipAll',2],['shopChaos',2],['sleepOdd',2],['stayOut',1],['reloadMid',2],['settings',3],['careful',10],['travel',5],['typeJunk',2],['mashReload',1],['rotate',3]];

// skip whatever is up without reading it: whatever key or button is nearest
async function skipThrough(P,rng){let n=0;for(;n<30;n++){const u=await P.ev('__pb.ui()',3000);const o=openUi(u);const ov0=await P.ev('__id.overlays()',3000);const ov=Array.isArray(ov0)?ov0.filter(x=>!/^#(bag|note|talk|shop|mapWrap)$/.test(x)):[];
    if(ov.length&&(!o.length||rng.chance(.4))){if(rng.chance(.5))await P.key('Escape',30);else await clickRandomButton(P,rng,ov[0]);await P.W(rng.int(80,250));continue;}
    if(!o.length&&!(u&&u.tip))break;
    const how=rng.weighted([['Escape',3],['Space',2],['Enter',2],['KeyX',2],['close',4],['click',2]]);
    if(how==='close')await P.ev('__pb.close1()',3000);else if(how==='click'){if(u&&u.cine)await P.pev(()=>{const s=document.getElementById('skip');if(s&&s.offsetParent!==null)s.click();});else if(u&&u.tip)await P.pev(()=>{const s=document.getElementById('tutSkip')||document.getElementById('tutNext');s&&s.click();});else{const vp=P.vp();if(P.touch)await tapAt(P,rng.int(10,vp.width-10),rng.int(10,vp.height-10));else await P.pg.mouse.click(rng.int(10,vp.width-10),rng.int(10,vp.height-10)).catch(()=>{});}}
    else await P.key(how,30);await P.W(rng.int(50,220));}return n+' presses';}
async function mashMinigame(P,rng){const t=Date.now()+rng.int(1500,7000);let n=0;while(Date.now()<t){const k=rng.weighted([['Space',6],['click',3],['Escape',1],['skip',1]]);
    if(k==='click'){const vp=P.vp();await P.pg.mouse.click(rng.int(40,vp.width-40),rng.int(40,vp.height-40)).catch(()=>{});}else if(k==='skip')await P.pev(()=>{const s=document.getElementById('mg4Skip');s&&s.offsetParent!==null&&s.click();});else await P.key(k,rng.int(20,200));
    n++;await P.W(rng.int(30,200));const on=await P.ev('typeof MG4!=="undefined"&&MG4.on',2000);if(on===false)break;}return n+' mashes';}

// ---------------------------------------------------------------- quit and Continue: does the save load, and load what was saved
async function reloadContinue(P,why,noReload,pre){const before=pre||(noReload?null:await P.ev('__id.snap()'));await P.upAll();
  if(!noReload){try{await P.pg.reload({timeout:120000});}catch(e){}await P.waitTitle();}await P.ev(INPAGE);
  const sv=await P.ev(`(()=>{const d=readSave();if(!d)return null;const s=d.S;return {day:s.day,coins:s.coins,keyItems:s.keyItems||[],parts:s.parts||{},carStage:s.carStage||0,readLetter:!!s.readLetter,done:!!(s.st&&s.st.done),mid:!!d.mid};})()`);
  const join=await P.pev(()=>{const b=[...document.querySelectorAll('#title button')].find(b=>/^Join farm/.test(b.textContent)&&b.offsetParent!==null);if(b){b.click();return true;}return false;});
  if(join){const ok=await P.waitPlay(20000);await P.W(2500);await P.inject();P.prev=await P.ev('__id.snap()');if(!ok)await find(P,'coop',`after quitting (${why}), Join farm on the title didn't get the farmhand back in`);
    const j=await P.ev('typeof HOST!=="undefined"?HOST.role+" "+HOST.joined:"?"');return 'rejoined the farm: '+j;}
  const cont=await P.pev(()=>{const c=document.getElementById('cont');return !!(c&&c.offsetParent!==null);});
  if(!cont&&P.tag==='guest'){await find(P,'coop','after quitting, a farmhand who has no farm of their own gets no Continue back to the host\'s farm: the title offers only a new game, so they must find the farm code and join again');
    if(P.joinCode){await P.ev(`hostJoin(${JSON.stringify(P.joinCode)})`);await P.W(3000);await P.waitTitle();const jc=P.joinCode;P.joinCode=null;const r=await reloadContinue(P,why,true);P.joinCode=jc;return r;}return 'farmhand: no way back';}
  // (the game saves from the first moment of play; only a quit during the drive in has nothing to continue)
  if(!cont||!sv||sv.__err){if(before&&!before.__err&&(before.readLetter||before.mode==='play'))await find(P,'save',`Continue was missing after quitting (${why}): the farm on day ${before.day} is gone from the title screen`,{before});
    else P.log.push({t:P.el(),a:'note',d:'quit during the drive in: nothing to continue, as expected'});
    await newGame(P,rngOf(P.seed+99));return 'no Continue: new game';}
  await P.pev(()=>document.getElementById('cont').click());const ok=await P.waitPlay(15000);await P.W(900);await P.inject();
  const after=await P.ev('__id.snap()');
  if(!ok||!after||after.__err){await find(P,'save',`Continue didn't get back into the game (quit while ${why})`,{sv,mode:after&&after.mode});return 'stuck after Continue';}
  const diff=[];if(after.day!==sv.day)diff.push(`day ${sv.day} saved, ${after.day} loaded`);if(after.coins!==sv.coins)diff.push(`coins ${sv.coins} saved, ${after.coins} loaded`);
  const lostK=(sv.keyItems||[]).filter(k=>!after.keyItems.includes(k));if(lostK.length)diff.push('key items saved but not loaded: '+lostK.join(', '));
  for(const [k,v] of Object.entries(sv.parts||{}))if((after.parts[k]||0)<v)diff.push(`car part ${k}: ${v} saved, ${after.parts[k]||0} loaded`);
  if(after.carStage!==sv.carStage)diff.push(`car repair stage ${sv.carStage} saved, ${after.carStage} loaded`);
  if(diff.length)await find(P,'save',`a save loads something other than what was saved (quit while ${why}): ${diff.join('; ')}`,{sv,after});
  // what a player loses by quitting at that moment (the game saves on the way out only while playing)
  if(before&&!before.__err&&before.readLetter&&after){const lost=[];if(after.day<before.day)lost.push(`back to day ${after.day} from ${before.day}`);
    const lk=before.keyItems.filter(k=>!after.keyItems.includes(k));if(lk.length)lost.push('key items '+lk.join(', '));
    if(before.carStage>after.carStage)lost.push('car repair progress');if(before.st.done&&!after.st.done)lost.push('the finished story');
    if(lost.length)await find(P,'save',`quitting while ${String(why).replace(/^quit while /,'')} and continuing loses ${lost.join(', ')}`,{before,after});}
  P.prev=after;return `continued: day ${after.day} ${after.obj}`;}
// a brand-new game, the idiot's way: no reading, a silly name, every skip button
async function newGame(P,rng,o){o=o||{};await P.ev(INPAGE);const names=['','   ','x'.repeat(48),'<b class="idn">Bob</b>','💀💀💀','Robert\'); DROP TABLE farms;--','<img src=x onerror="window.__idx=1">','ŻÓŁĆ ąę','‮evil','Sam'];
  if(!o.inCreator){await P.pev(()=>{const b=document.getElementById('begin');b&&b.click();});await P.W(500);}
  for(let i=rng.int(0,3);i>0;i--){await P.pev(()=>{const b=document.getElementById('cRand');b&&b.click();});await P.W(80);}
  // typed like a player would (the box's own length limit applies)
  const nm=rng.pick(names);try{await P.pg.click('#cName',{clickCount:3,timeout:2000});await P.pg.keyboard.press('Backspace');if(nm)await P.pg.keyboard.type(nm);}catch(e){}
  P.name=await P.pev(()=>{const e=document.getElementById('cName');return e?e.value:null;});
  await P.pev(()=>{const b=document.getElementById('cGo');b&&b.click();});await P.W(600);
  // the drive in: mash until it lets go (a player can't call the game's skip)
  for(let i=0;i<60;i++){const m=await P.ev('S.mode',2000);if(m==='play')break;await P.pev(()=>{const s=document.getElementById('skip');if(s&&s.offsetParent!==null)s.click();});await P.key(rng.pick(['Escape','Space','Enter']),30);await P.W(400);}
  await P.inject();P.prev=await P.ev('__id.snap()');return 'new game as '+JSON.stringify(nm);}

// ---------------------------------------------------------------- after every action: what changed, and what's wrong now
async function check(P,act,pre){
  // page errors
  for(const e of P.errs.splice(0))await find(P,'error',e.m,{at:e.at,action:act});
  if(P.crashed){await recover(P,'the page crashed');return;}
  const cur=await P.ev('__id.snap()');if(!cur||cur.__err)return;
  const scan=await P.ev('__id.scan()');if(Array.isArray(scan))for(const [k,m] of scan)await find(P,k,m,{action:act});
  // what the game told the player, and how long it stayed up
  const dr=await P.ev('__id.drain()');if(dr&&!dr.__err){for(const t of dr.texts)P.texts.push(Object.assign(t,{afterObj:cur.obj,action:act}));P.toasts.push(...dr.toasts.map(t=>t.m));if(P.toasts.length>400)P.toasts.splice(0,200);}
  const a=P.prev;
  if(a&&!a.__err&&cur.readLetter===a.readLetter){const q=[];
    for(const k of a.keyItems)if(!cur.keyItems.includes(k))q.push('key item "'+k+'" is gone');
    for(const [k,v] of Object.entries(a.parts))if((cur.parts[k]||0)<v&&cur.carStage===a.carStage)q.push(`car part ${k} went from ${v} to ${cur.parts[k]||0} with no repair done`);
    for(const [k,v] of Object.entries(a.tools))if(v&&!(cur.tools[k]>=v))q.push(`tool ${k} went from ${v} to ${cur.tools[k]}`);
    if(a.rod>cur.rod)q.push(`the rod went from ${a.rod} to ${cur.rod}`);
    for(const [k,v] of Object.entries(a.st.got))if(v&&!cur.st.got[k])q.push(`the ${k} stone is no longer found`);
    if(cur.st.set<a.st.set)q.push(`stones set went from ${a.st.set} to ${cur.st.set}`);if(a.st.done&&!cur.st.done)q.push('the finished story is unfinished again');
    if(cur.lore<a.lore)q.push(`journal lore went from ${a.lore} to ${cur.lore} entries`);if(cur.journal<a.journal)q.push(`journal notes went from ${a.journal} to ${cur.journal}`);
    if(cur.carStage<a.carStage)q.push(`the car repair went back from stage ${a.carStage} to ${cur.carStage}`);if(a.carFixed&&!cur.carFixed)q.push('the fixed car is broken again');
    if(a.foundCabin&&!cur.foundCabin)q.push('the cabin is no longer found');if(a.looped&&!cur.looped)q.push('the failed escape (looped) was undone');
    for(const w of a.ward)if(!cur.ward.includes(w))q.push(`the ${w} Ward bundle is no longer offered`);
    if(a.chapter&&cur.chapter&&cur.chapter<a.chapter)q.push(`the story went back from chapter ${a.chapter} to ${cur.chapter}`);
    if(cur.candles<a.candles&&cur.altars===a.altars&&!/^(The rite|Wait)$/.test(a.obj))q.push(`candles went from ${a.candles} to ${cur.candles} with no altar lit`);
    for(const m of q)await find(P,'quest',m+' (after: '+act+')',{before:a,after:cur});
    if(cur.day-a.day>=2)await find(P,'value',`one action moved the calendar on ${cur.day-a.day} days (day ${a.day} to ${cur.day}; ${act.split(':')[0]})`,{before:a.day,after:cur.day});
    if(!a.trip&&cur.trip&&!/^careful/.test(act))await find(P,'confusing',`one press boarded the No. 9 for its six-day test ride with no question asked (the farm and its story wait until you step down; after: ${act.split(':')[0]})`,{before:a.obj,after:cur.obj});}
  // the goal's own things, lost to a dumb action with nothing asked first
  if(pre&&pre.need&&a&&cur.obj===pre.goal&&cur.carStage===a.carStage){const conf=(P.texts.slice(-12).some(t=>/sure|really|can.t be undone|cannot be undone|confirm|throw (it|this) away\?|sell (it|this)\?/i.test(t.text))||P.dialogs>(pre.dialogs||0));
    const nowN=await P.ev('__id.needs()');if(nowN&&!nowN.__err)for(const [k,v] of Object.entries(pre.have)){const h=nowN.have[k];if(typeof h==='number'&&h<v&&!conf&&/trash|eat|ship|shop|spam|menu|tap|travel|wrong/.test(act))
      await find(P,'confusing',`no question asked before losing what the goal "${pre.goal}" needs: ${k.replace(':',' ')} went from ${v} to ${h} (${act.split(':')[0]})`,{need:pre.need,before:v,after:h});}}
  P.prev=cur;
  // a mode with nothing to press: count how long
  const u=await P.ev('__pb.ui()',3000);const o=openUi(u);
  if(cur.mode==='play'&&!cur.paused)P.stuckSince=null;else{if(!P.stuckSince)P.stuckSince={t:Date.now(),mode:cur.mode,paused:cur.paused,ui:o.join('+')};}
  if(P.stuckSince&&!P.stuckSince.ui){const ov0=await P.ev('__id.overlays()',3000);if(Array.isArray(ov0)&&ov0.length)P.stuckSince.ui=ov0.join('+');}
  if(P.stuckSince&&Date.now()-P.stuckSince.t>70000){const s=P.stuckSince;P.stuckSince=null;
    // a player's way out: every close button, Escape, the skip button; then quit and Continue
    for(let i=0;i<8;i++){await P.ev('__pb.close1()',3000);await P.key('Escape',30);await P.pev(()=>{const s=document.getElementById('skip');if(s&&s.offsetParent!==null)s.click();});await P.W(300);}
    let m=await P.ev('[S.mode,!!S.paused]');
    // then the screen's own way out, the way a player reads the buttons at last (Cancel, Done, Close, Back)
    if(Array.isArray(m)&&!(m[0]==='play'&&!m[1])){const b=await P.pev(()=>{const e=[...document.querySelectorAll('button')].find(b=>b.offsetParent!==null&&/^(cancel|done|close|back|ok|leave|✕|×)$/i.test(b.textContent.trim()));if(e){const t=e.textContent.trim();e.click();return t;}return null;});
      await P.W(600);const m2=await P.ev('[S.mode,!!S.paused]');if(b&&Array.isArray(m2)&&m2[0]==='play'&&!m2[1]){await find(P,'ui',`Escape and the close buttons don't close "${s.ui||s.mode}": only its own "${b}" button does`,{since:s});m=m2;}}
    if(Array.isArray(m)&&!(m[0]==='play'&&!m[1])){
      await find(P,'softlock',`stuck in "${s.mode}"${s.paused?' (paused)':''} for over a minute with ${s.ui?'"'+s.ui+'" on screen':'nothing on screen to press'}; Escape, the close buttons and Skip don't get out`,{since:s,mode:m});
      await reloadContinue(P,'stuck in '+s.mode);}}
  const ov=await P.ev('__id.overlays()',3000);const ovs=Array.isArray(ov)?ov:[];
  if(cur.mode==='play'&&cur.paused&&!o.length&&!(u&&u.tip)&&!ovs.length){P.pausedN=(P.pausedN||0)+1;if(P.pausedN>=3){P.pausedN=0;await P.key('Escape',30);await P.W(300);const m2=await P.ev('S.paused');
      if(m2===true){const u2=await P.ev('__pb.ui()'),o2=await P.ev('__id.overlays()');if(!openUi(u2).length&&!(Array.isArray(o2)&&o2.length))await find(P,'softlock','the game is paused with nothing on screen: the world is frozen and there is nothing to close',{ui:u2});await P.ev('__pb.close1()');}}}else P.pausedN=0;}
// can the player still walk? (every few actions, when nothing holds them on purpose)
async function moveProbe(P){const g=await P.ev('__id.geo()');if(!g||g.__err||g.busy)return;const u=await P.ev('__pb.ui()');if(openUi(u).length)return;
  // (nothing over the game, and no text box taking the keys: the wardrobe's name box swallows W A S D, as it should)
  const ov=await P.ev('__id.overlays()');if(Array.isArray(ov)&&ov.length)return;if(await P.pev(()=>{const e=document.activeElement;return !!(e&&/^(INPUT|TEXTAREA|SELECT)$/.test(e.tagName));}))return;
  const tryAll=async()=>{let m=0;for(const k of ['KeyW','KeyD','KeyS','KeyA']){const a=await P.ev('[P.x,P.z]');await hold(P,[k],330);const b=await P.ev('[P.x,P.z]');if(Array.isArray(a)&&Array.isArray(b))m=Math.max(m,Math.hypot(b[0]-a[0],b[1]-a[1]));}return m;};
  let m=await tryAll();if(m>.08)return;const g2=await P.ev('__id.geo()');if(!g2||g2.busy)return;
  await hold(P,['KeyW','KeyD','ShiftLeft'],500);await hold(P,['KeyS','KeyA','ShiftLeft'],500);m=await tryAll();if(m>.08)return;const g3=await P.ev('__id.geo()');if(!g3||g3.busy)return;
  await find(P,'geometry',`can't walk in any direction at (${g3.x}, ${g3.z})${g3.room?' in '+g3.room:' outdoors'}${g3.push>.05?`, inside something solid by ${g3.push} m`:''}`,{geo:g3});
  const r=await reloadContinue(P,'stuck in place');const g4=await P.ev('__id.geo()');P.lastStuck=g4;}
async function recover(P,why){P.log.push({t:P.el(),a:'recover',d:why});try{await P.lim(P.pg.close(),5000,null);}catch(e){}P.crashed=false;P.attach(await P.ctx.newPage());
  try{await P.pg.goto(URL_,{timeout:120000});}catch(e){}await P.waitTitle();await P.ev(INPAGE);
  const c=await P.pev(()=>{const c=document.getElementById('cont');if(c&&c.offsetParent!==null){c.click();return true;}return false;});if(c){await P.waitPlay(15000);await P.inject();P.prev=await P.ev('__id.snap()');}else await newGame(P,rngOf(P.seed+7));}

// one action, with a time limit, logged
async function act(P,rng,name){const pre=await P.ev('Object.assign(__id.needs(),{dialogs:0})');if(pre&&!pre.__err)pre.dialogs=P.dialogs||0;let d='';
  try{d=await Promise.race([ACT[name]?ACT[name](P,rng):name==='skip'?skipThrough(P,rng):name==='mash minigame'?mashMinigame(P,rng):null,new Promise((_,rej)=>setTimeout(()=>rej(new Error('action timed out')),60000))]);}
  catch(e){d='ERR '+String(e.message).slice(0,80);}finally{await P.upAll();}
  P.log.push({t:P.el(),a:name,d:String(d==null?'':d).slice(0,140)});if(P.log.length>400)P.log.splice(0,100);P.n=(P.n||0)+1;
  await check(P,name+': '+String(d==null?'':d).slice(0,80),pre&&!pre.__err?pre:null);
  if(P.n%6===0)await moveProbe(P);}
// (--only a,b: only those actions, for trying the bot itself)
const ONLY=flag('--only',null);if(ONLY){const keep=new Set(ONLY.split(','));for(const L of [DESK,TOUCH])for(let i=L.length-1;i>=0;i--)if(!keep.has(L[i][0]))L.splice(i,1);}
async function turn(P,rng){const u=await P.ev('__pb.ui()',3000);
  if(u&&!u.__err&&!openUi(u).length&&rng.chance(.6)){const ov=await P.ev('__id.overlays()',3000);if(Array.isArray(ov)&&ov.length)return act(P,rng,'skip');}
  if(u&&!u.__err&&(u.note||u.talk||u.scene||u.stage||u.closeup||u.card||u.summary||u.tip||u.cine)&&rng.chance(.85))return act(P,rng,'skip');
  if(u&&u.mg&&rng.chance(.75))return act(P,rng,'mash minigame');
  if(u&&(u.cine||u.scene||u.stage||u.closeup||u.mg)&&rng.chance(.08))return act(P,rng,'reloadMid');   // quit mid-cutscene, then Continue
  return act(P,rng,rng.weighted(P.touch?TOUCH:DESK));}

// ---------------------------------------------------------------- a careful player carries on from where the idiot left it: can it still be won?
// (the playthrough's own story loop, review/playthrough.js playStory, as it is: it plays the whole story with nothing forced)
async function probe(P,secs){await P.ev("window.MG4_AUTO=true;window.CG_NO_TUT=true;S.tut&&(S.tut.off=true);1");const t0=Date.now();let last='',same=0,changes=0,it=0,modeStuck=0,lastMode='';const forced=[],goals=[];
  const clear=async()=>{for(let k=0;k<25;k++){const c=await P.ev('__pb.close1()',3000);if(!c||c.__err)break;await P.W(140);}await P.ev("if(S.paused&&typeof SCENE!=='undefined'&&!SCENE&&$('note').hidden&&(!$('talk')||$('talk').hidden))S.paused=false;1");};
  while(Date.now()-t0<secs*1000&&it<300){it++;const st=await P.ev('__pb.state()');if(!st||st.__err){if(P.crashed)await recover(P,'crashed in the probe');await P.W(500);continue;}if(st.done)return {done:true,changes,forced,goals};
    for(const e of P.errs.splice(0))await find(P,'error',e.m,{at:e.at,action:'careful probe'});
    modeStuck=(st.mode===lastMode&&st.mode!=='play')?modeStuck+1:0;lastMode=st.mode;
    if(modeStuck>5){await P.ev("try{if(typeof STG!=='undefined'&&STG&&typeof stgEnd==='function')stgEnd();}catch(e){}try{if(typeof RU!=='undefined'&&RU.on)ruClose();}catch(e){}S.mode='play';S.paused=false;1");forced.push({goal:st.obj,text:st.objText,what:'FORCED out of mode '+st.mode});modeStuck=0;continue;}
    {const u0=await P.ev('__pb.ui()');if(u0&&!u0.__err&&(u0.stage||u0.closeup||u0.note||u0.talk)&&['cine','play','ritual'].includes(st.mode)){for(let k=0;k<80;k++){const u1=await P.ev('__pb.ui()');if(!u1||u1.__err||!(u1.stage||u1.closeup||u1.note||u1.talk))break;await P.ev('__pb.close1()');await P.W(u1.stage?700:350);}continue;}}
    if(['ritual','cine','scare','trans','scene','caught','dead'].includes(st.mode)&&!(await P.ev('__pb.ui().scene'))){const m=st.mode;let k=0;for(;k<40;k++){await P.W(500);const s2=await P.ev('S.mode');if(s2!==m)break;}if(k>=40){await P.pev(()=>{const s=document.getElementById('skip');s&&s.click();});await P.W(800);}continue;}
    const key=st.obj+'|'+(st.objText||'').replace(/\d+ m [a-z-]+|[←→↑↓↖↗↘↙]/g,'').slice(0,60);if(key!==last){if(last)changes++;last=key;same=0;goals.push(st.obj);}else same++;
    let r=await P.ev('__pb.story()');if(r&&r.__err)r='ERR '+r.__err;
    if(same>=6){const f=await P.ev('__pb.force()');if(f&&!f.__err){forced.push({goal:st.obj,text:st.objText,what:f});same=0;}}
    if(st.room!=='undercroft'&&(r==='sleep'||/^(idle|ward|ask around|wait for)/.test(String(r))&&same>=3||st.obj==='ERR'&&same>=4))await P.ev("(()=>{try{if(S.room)leaveRoom();}catch(e){}if(S.mode!=='play')return;S.hour=22.5;P.x=doorPos.x;P.z=doorPos.z+.8;try{sleep();}catch(e){newDay();}})()");
    await P.W(650);let u=await P.ev('__pb.ui()');if(!u||u.__err)continue;
    if(u.cine){for(let k=0;k<26&&u&&u.cine;k++){await P.W(500);u=await P.ev('__pb.ui()');}if(u&&u.cine){await P.pev(()=>{const s=document.getElementById('skip');s&&s.click();});await P.W(700);}}
    if(u&&u.mg){await P.W(2600);await P.W(1500);await P.pev(()=>{const s=document.getElementById('mg4Skip');s&&s.click();});await P.W(900);for(let k=0;k<20;k++){u=await P.ev('__pb.ui()');if(!u||!u.mg)break;await P.W(500);if(k===6)await P.pev(()=>{const s=document.getElementById('mg4Skip');s&&s.click();});}}
    u=await P.ev('__pb.ui()');if(u&&u.scene){for(let k=0;k<30;k++){const s=await P.ev("typeof SCENE!=='undefined'&&!!SCENE");if(!s)break;await P.pev(()=>{const s=document.getElementById('scene');s&&s.click();});await P.W(160);}}
    await clear();}
  return {done:false,changes,forced,goals,end:last};}

// ---------------------------------------------------------------- New game over a saved farm (some seeds): is there a question first?
async function newGameOverSave(P){const rng=rngOf(P.seed+5);try{await P.pg.reload({timeout:120000});}catch(e){}await P.waitTitle();await P.ev(INPAGE);
  const sv=await P.ev('(()=>{const d=readSave();return d?{day:d.S.day,coins:d.S.coins,readLetter:!!d.S.readLetter,key:SAVE_KEY,raw:localStorage.getItem(SAVE_KEY)}:null;})()');if(!sv||sv.__err||!sv.readLetter)return 'no saved farm to lose';
  const d0=P.dialogs||0;await P.pev(()=>{const b=document.getElementById('begin');b&&b.click();});await P.W(900);
  const asked=(P.dialogs||0)>d0||await P.pev(()=>{const t=document.body.innerText;return /are you sure|overwrite|replace your|lose your (farm|save)|start over\?/i.test(t);});
  // the idiot says yes to whatever it's asked
  const yes=await P.pev(()=>{const y=document.getElementById('askYes');if(y&&y.offsetParent!==null){y.click();return true;}return false;});if(yes)await P.W(500);
  await newGame(P,rng,{inCreator:yes});
  // the letter on the door (the game saves from then on), and the first autosave
  // (reading it starts a scene; the game saves once it's back in play: skip through until a save lands)
  await P.ev('__pb.goAct(doorPos.x,doorPos.z)');await P.W(500);const t1=Date.now();let now=null;
  while(Date.now()-t1<75000){const u=await P.ev('__pb.ui()');if(openUi(u).length||(u&&u.mode!=='play'))await skipThrough(P,rng);await P.W(2000);now=await P.pev(k=>localStorage.getItem(k),sv.key);if(now&&now!==sv.raw)break;}
  // an exact copy of the old farm anywhere in the page's storage (the title offers only Continue, so a copy is only of use if the game can bring it back)
  const copies=await P.pev(raw=>Object.keys(localStorage).filter(k=>localStorage.getItem(k)===raw),sv.raw)||[];
  const older=await P.pev(k=>Object.keys(localStorage).filter(q=>q!==k&&/hollowSave/.test(q)).map(q=>{try{const d=JSON.parse(localStorage.getItem(q));return q+' (day '+(d&&d.S?d.S.day:'?')+')';}catch(e){return q;}}),sv.key)||[];
  // and the way back: the title should offer the old farm again
  let back=false;if(now&&now!==sv.raw){try{await P.pg.reload({timeout:120000});}catch(e){}await P.waitTitle();back=!!(await P.pev(()=>{const r=document.getElementById('ngRestore');return !!(r&&r.offsetParent!==null);}));
    const c=await P.pev(()=>{const c=document.getElementById('cont');if(c&&c.offsetParent!==null){c.click();return true;}return false;});if(c){await P.waitPlay(15000);await P.inject();P.prev=await P.ev('__id.snap()');}}
  if(now&&now!==sv.raw&&(!asked||!back))await find(P,'confusing',`New game on the title overwrites the saved farm (day ${sv.day}, ${sv.coins} coins) ${asked?'after a question':'with no question asked'}; ${back?'the title offers it back':copies.length?'an exact copy is kept under '+copies.join(', ')+' but the title doesn\'t offer it':'no copy is kept'}${older.length?' (other saves: '+older.join(', ')+')':''}`,{sv:{day:sv.day,coins:sv.coins},copies,older});
  return `new game over the save: asked ${asked}, overwritten ${!!(now&&now!==sv.raw)}, offered back ${back}`;}

// ---------------------------------------------------------------- prompts skipped that mattered, and can't be found again
const STOP=new Set('about after again against also always another around because been before being below between both cannot could does doing down during each even every from have having here hers herself himself into itself just more most much must never only other ought ours over same shall should some such than that their theirs them then there these they this those through under until very what when where which while whom with would your yours yourself the and for are but not you all any can her was one our out his has had how its may new now old see two way who did get him let put say she too use said says like know will tell back just come came going gone well right left'.split(' '));
const words=t=>[...new Set(String(t).toLowerCase().replace(/[’']/g,'').match(/[a-z]{5,}/g)||[])].filter(w=>!STOP.has(w));
const IMPORTANT=/\b(go|find|bring|ask|talk to|meet|need|must|don.t|do not|never|before|tonight|tomorrow|midnight|dusk|dawn|west|east|north|south|remember|key|stone|tithe|candle|bell|door|letter|car|belt|battery|church|lake|bed)\b/i;
async function skippedPrompts(P){const recall=await P.ev('__id.recall()',15000);const R=typeof recall==='string'?recall.toLowerCase().replace(/[’']/g,''):'';const out=[];
  for(const t of P.texts){if(!['note','talk','tip','card'].includes(t.kind))continue;const up=(t.end||0)-(t.start||0);if(up>1800||t.text.length<70)continue;
    const imp=IMPORTANT.test(t.text)||t.afterObj!==t.obj;if(!imp)continue;const w=words(t.text);if(w.length<5)continue;const hit=w.filter(x=>R.includes(x)).length/w.length;
    if(hit<.35)out.push({kind:t.kind,up,text:t.text.slice(0,300),recall:+hit.toFixed(2),goalBefore:t.obj,goalAfter:t.afterObj});}
  const seen=new Set();return out.filter(o=>{const k=o.text.slice(0,60);if(seen.has(k))return false;seen.add(k);return true;});}

// ---------------------------------------------------------------- one seed
async function runSeed(seed){const mode=MODE==='mix'?(['desktop','desktop','desktop','touch','coop'][seed%5]):MODE;const rng=rngOf(seed);const t0=Date.now();
  const hub=mode==='coop'?[]:null;const players=[];
  try{
    if(mode==='coop'){const A=await openPlayer(seed,'host','desktop',hub),B=await openPlayer(seed,'guest','desktop',hub);players.push(A,B);A.mate=B;B.mate=A;
      for(const Q of [A,B]){await Q.pg.goto(URL_,{timeout:120000}).catch(()=>{});await Q.waitTitle();await Q.pev(()=>localStorage.clear());}
      await newGame(A,rng);await A.ev("__pb.goAct(doorPos.x,doorPos.z)");await skipThrough(A,rng);await A.ev('hostStart()');await A.W(1500);const code=await A.ev('HOST.code');
      await newGame(B,rng);B.joinCode=String(code||'');await B.ev(`hostJoin(${JSON.stringify(String(code||''))})`);await B.W(3000);await B.waitTitle();
      await B.pev(()=>{const b=[...document.querySelectorAll('#title button')].find(b=>/Join farm/.test(b.textContent));b&&b.click();});await B.waitPlay(20000);await B.W(2500);await B.inject();B.prev=await B.ev('__id.snap()');
      const j=await B.ev('typeof HOST!=="undefined"?HOST.role+" "+HOST.joined:"?"');A.log.push({t:A.el(),a:'hosting',d:String(code)});B.log.push({t:B.el(),a:'joined',d:String(j)});
      if(!/guest true/.test(String(j)))await find(B,'coop',`the farmhand couldn't join the host's farm (code ${code}): ${j}`);}
    else{const Q=await openPlayer(seed,'solo',mode,null);players.push(Q);await Q.pg.goto(URL_,{timeout:120000}).catch(()=>{});await Q.waitTitle();await Q.pev(()=>localStorage.clear());await newGame(Q,rng);}
    console.log(`[seed ${seed}] ${mode}${players[0].name!=null?' name '+JSON.stringify(players[0].name):''}`);
    // the idiot plays
    const end=Date.now()+MINS*60e3;while(Date.now()<end){for(const Q of players)await turn(Q,rng);}
    for(const Q of players){await skipThrough(Q,rng);for(const e of Q.errs.splice(0))await find(Q,'error',e.m,{at:e.at,action:'end'});}
    // two players: still in step?
    if(mode==='coop'){const [A,B]=players;const a=await A.ev('[S.day,tiles.filter(t=>t.tilled).length,typeof others==="function"?others().length:-1]'),b=await B.ev('[S.day,tiles.filter(t=>t.tilled).length,typeof others==="function"?others().length:-1,HOST.joined]');
      if(Array.isArray(a)&&Array.isArray(b)){if(a[0]!==b[0])await find(B,'coop',`host and farmhand are on different days (${a[0]} and ${b[0]})`);if(b[3]&&Math.abs(a[1]-b[1])>2)await find(B,'coop',`host and farmhand see different fields (${a[1]} and ${b[1]} squares tilled)`);
        if(a[2]===0||b[2]===0){const ra=await A.ev('HOST.role+" "+(HOST.code||"-")'),rb=await B.ev('HOST.role+" "+HOST.joined');const hr=A.log.some(x=>x.a==='reloadMid'||/continued/.test(x.d||''));
          await find(B,'coop',`a player no longer sees the other (host sees ${a[2]}, farmhand sees ${b[2]})${hr?' after the host quit and continued':''}: host is "${ra}", farmhand is "${rb}"; told: ${(B.toasts.filter(t=>/host|farm|left|stopped|alone|gone/i.test(t)).slice(-2).join(' / ')||'nothing')}`);}}}
    const Q=players[0];
    for(const X of players)X.skipped=await skippedPrompts(X);
    for(const X of players)if(X.tag!=='guest')await reloadContinue(X,'playing (end of the run)');   // (a farmhand's way back was tried during the run)
    const trip=await Q.ev('__id.snap().trip');
    if(trip===true){Q.probe={skipped:'aboard the No. 9 test ride: the careful player only knows the farm story',done:false,changes:-1,forced:[],goals:[]};}else{
    Q.probe=await probe(Q,mode==='coop'?60:100);
    if(!Q.probe.done&&Q.probe.changes===0)await find(Q,'unwinnable',`after the run a careful player could not move the story on from "${(Q.probe.end||'').split('|')[0]}" in ${mode==='coop'?60:100} s${Q.probe.forced.length?' even by forcing it':''}`,{probe:Q.probe});
    for(const f of Q.probe.forced)await find(Q,'quest',`after the run the story would not move on at goal "${f.goal}" without the bot forcing it (${f.what})`,{text:f.text});}
    if(mode!=='coop'&&seed%4===1)Q.newGame=await newGameOverSave(Q);
  }catch(e){console.log(`[seed ${seed}] crashed: ${e.stack||e.message}`);if(players[0])players[0].findings.push({kind:'error',msg:'the bot crashed: '+String(e.message).slice(0,200),sig:'bot|'+norm(e.message),seed,count:1,shot:null,last:[]});}
  const rep={seed,mode,mins:MINS,secs:Math.round((Date.now()-t0)/1000),players:players.map(Q=>({tag:Q.tag,kind:Q.kind,name:Q.name,actions:Q.n||0,findings:Q.findings,probe:Q.probe||null,newGame:Q.newGame||null,skipped:Q.skipped||[],log:Q.log.slice(-60),toasts:[...new Set(Q.toasts)].slice(-60)}))};
  fs.writeFileSync(path.join(OUT,'runs',`seed_${seed}.json`),JSON.stringify(rep,null,1));
  for(const Q of players)try{await Q.b.close();}catch(e){}
  console.log(`[seed ${seed}] done in ${rep.secs}s: ${players.reduce((s,Q)=>s+(Q.n||0),0)} actions, ${players.reduce((s,Q)=>s+Q.findings.length,0)} findings`);return rep;}

// ---------------------------------------------------------------- all the runs: ranked, worst first
function report(){const runs=fs.readdirSync(path.join(OUT,'runs')).filter(f=>/^seed_\d+\.json$/.test(f)).map(f=>JSON.parse(fs.readFileSync(path.join(OUT,'runs',f),'utf8'))).sort((a,b)=>a.seed-b.seed);
  const G={};for(const r of runs)for(const p of r.players)for(const f of p.findings){const g=G[f.sig]=G[f.sig]||{kind:f.kind,msg:f.msg,seeds:new Set(),count:0,first:f,modes:new Set()};g.seeds.add(r.seed);g.count+=f.count||1;g.modes.add(r.mode+(p.tag!=='solo'?' '+p.tag:''));}
  const L=Object.values(G).sort((a,b)=>(RANK[a.kind]??99)-(RANK[b.kind]??99)||b.seeds.size-a.seeds.size||b.count-a.count);
  const sk={};for(const r of runs)for(const p of r.players)for(const s of p.skipped||[]){const k=s.text.slice(0,80);const e=sk[k]=sk[k]||{text:s.text,kind:s.kind,seeds:new Set(),recall:s.recall,goal:s.goalBefore};e.seeds.add(r.seed);}
  const SK=Object.values(sk).sort((a,b)=>b.seeds.size-a.seeds.size).slice(0,25);
  const md=[`# Idiot bot findings`,'',`${runs.length} runs (seeds ${runs.map(r=>r.seed).join(', ')}), ${runs[0]?runs[0].mins:'?'} min of careless play each, then quit and Continue and a careful player's try at carrying on.`,
    `Modes: ${Object.entries(runs.reduce((a,r)=>(a[r.mode]=(a[r.mode]||0)+1,a),{})).map(([k,v])=>v+' '+k).join(', ')}. Actions: ${runs.reduce((s,r)=>s+r.players.reduce((q,p)=>q+p.actions,0),0)}.`,
    `Probe (careful player after the run): ${runs.filter(r=>r.players[0]&&r.players[0].probe&&!r.players[0].probe.skipped&&(r.players[0].probe.done||r.players[0].probe.changes>0)).length} of ${runs.filter(r=>r.players[0]&&r.players[0].probe&&!r.players[0].probe.skipped).length} runs moved the story on (${runs.filter(r=>r.players[0]&&r.players[0].probe&&r.players[0].probe.skipped).length} not judged: aboard the No. 9 test ride).`,'',
    '## Findings, worst first','',...L.map((g,i)=>[`### ${i+1}. [${g.kind}] ${g.msg}`,`- Seeds: ${[...g.seeds].join(', ')} (${g.seeds.size} of ${runs.length} runs; ${g.count} times; ${[...g.modes].join(', ')})`,
      `- First seen: seed ${g.first.seed} at ${g.first.t||'?'}${g.first.shot?`, screenshot \`${g.first.shot}\``:''}`,g.first.detail&&g.first.detail.at?`- Where: ${g.first.detail.at}`:'',
      g.first.state?`- State: day ${g.first.state.day} ${g.first.state.hour}h, goal "${g.first.state.obj}", ${g.first.state.room?'in '+g.first.state.room:'outdoors'} at (${g.first.state.x}, ${g.first.state.z}), mode ${g.first.state.mode}`:'',
      g.first.last&&g.first.last.length?`- Last actions: ${g.first.last.slice(-5).join(' · ')}`:'',g.first.other?`- The ${g.first.other.tag}'s last actions: ${g.first.other.last.slice(-5).join(' · ')}`:'',''].filter(Boolean).join('\n')),
    '## Prompts skipped unread that said something important and could not be found again (journal, lore, goal bar)','',
    ...SK.map(s=>`- (${s.kind}, seeds ${[...s.seeds].join(', ')}, ${Math.round(s.recall*100)}% of its words found again) ${s.text.slice(0,220)}`),'',
    '## Per run','',...runs.map(r=>`- seed ${r.seed} (${r.mode}): ${r.players.map(p=>`${p.tag}: ${p.actions} actions, ${p.findings.length} findings${p.probe?`, probe ${p.probe.skipped?'skipped ('+p.probe.skipped+')':p.probe.done?'finished':p.probe.changes+' goal changes'}${p.probe.forced&&p.probe.forced.length?', '+p.probe.forced.length+' forced':''}`:''}${p.newGame?', '+p.newGame:''}`).join('; ')}`)];
  fs.writeFileSync(path.join(OUT,'findings.md'),md.join('\n')+'\n');
  fs.writeFileSync(path.join(OUT,'findings.json'),JSON.stringify(L.map(g=>Object.assign({},g,{seeds:[...g.seeds],modes:[...g.modes]})),null,1));
  console.log(`report: ${L.length} distinct findings from ${runs.length} runs -> ${path.join(OUT,'findings.md')}`);}

(async()=>{for(const d of ['runs','shots'])fs.mkdirSync(path.join(OUT,d),{recursive:true});
  if(REPORT_ONLY){report();return;}
  console.log(`idiot bot -> ${OUT}: seeds ${SEEDS.join(',')}, ${MINS} min each, ${PAR} at a time, mode ${MODE}`);
  const q=SEEDS.slice();await Promise.all(Array.from({length:Math.min(PAR,q.length)},async()=>{while(q.length){const s=q.shift();await runSeed(s);}}));
  report();})();
