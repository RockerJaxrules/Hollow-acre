/* ================= #vs01 The Hollow Walks (versus mode, W12, slice 1, V1: the match frame). One player is the Hollow, the rest are
   farmers, on a fresh farm for one October: seven days. The farmers win if the three stones burn on the seventh night when the
   bell rings at one; the Hollow wins if they don't, or if every farmer is taken.
   - Made from the friends screen: a third way to play, "The Hollow Walks", for new worlds only. The host's versus world lives in
     a profile of its own (its own save), so their own farm is never touched; a farmhand who joins one starts fresh and nothing
     from the match is written back into their own save.
   - The host picks who is the Hollow, or lets the dice choose. Until then the clock waits at the first morning.
   - Nights run at 90 s a game hour (the day as ever). Beds don't end the night: you lie down and the night goes on; a bed within
     3 tiles of a stove is a safe hearth, where it can't take you. At two the night lets go of everyone, unhurt.
   - The Hollow player: by day a crow's eye over the valley (no powers yet); at night the Tall Man. It freezes in a farmer's
     light (the same reach as the story's), and if it stays lit it is driven back. It can go in at doors. It is the only Hollow:
     every screen shows the same one. If its player goes away, the story's rules take over (it wounds, never takes) until they
     come back.
   - A first catch is the wound the game already has; a second, before healing, takes you (in versus only; the story's death
     screen is unchanged). The taken watch the others, for now.
   - Nothing of the story's own door scares or fakes runs in a versus world. ================= */
const VS={pick:false,fresh:null,lastIn:0,inH:0,burn:0,stun:0,grace:0,cg:0,bed:null,card:null,hud:null,hudTxt:'',ai:null,aiOn:false,hs:null,hsT:0,
  pres:'',presT:0,sendT:0,hold:null,prevH:null,stepT:0,whT:6,brT:2,ended:false,off:[],aiCatch:false,frz:false,hpos:null};
try{VS.fresh=JSON.parse(JSON.stringify(Object.fromEntries(PERSONAL.filter(k=>S[k]!==undefined).map(k=>[k,S[k]]))));}catch(e){VS.fresh=null;}   /* a fresh farmer's backpack and tools */
const vsOn=()=>{try{return !!(S.world&&S.world.mp&&S.world.play==='hollow');}catch(e){return false;}};
function vsS(){const w=S.world;if(!w.vs)w.vs={hollow:'',hname:'',start:0,fp:[],taken:{},alt:[0,0,0],bell:0,over:null};return w.vs;}
const vsStarted=()=>vsOn()&&!!vsS().start&&!vsS().over;
const vsMe=()=>typeof myPid==='function'?myPid():'';
const vsAmH=()=>vsStarted()&&vsS().hollow===vsMe();
const vsAmT=()=>vsStarted()&&!!vsS().taken[vsMe()];
const vsNightN=()=>vsStarted()?Math.max(1,Math.min(7,S.day-vsS().start+1)):0;
const vsHost=()=>HOST.role==='host'||!HOST.role;
const vsEmit=(t,d,to)=>{try{if(CO.room&&CO.room.emit)CO.room.emit(t,d,to);}catch(e){}};
function vsPeers(){try{return typeof others==='function'?others():[];}catch(e){return [];}}
function vsHollowPeer(){const h=vsS().hollow;for(const p of vsPeers())if(p.presence&&p.presence.pid===h)return p;return null;}
const vsClean=s=>String(s||'').replace(/[<>&"]/g,'').slice(0,24);
// ---------------------------------------------------------------- the friends screen: a third way to play
function vsChip(){const el=$('mpScr');if(!el||el.hidden)return;const k=el.querySelector('.kicker');if(!k||/Open this farm/.test(k.textContent))return;
  const row=[...el.querySelectorAll('.mrow')].find(r=>r.querySelector('.chip[data-k="play"]'));if(!row)return;const box=row.querySelector('.chips');if(!box)return;
  let c=$('vsChip');if(!c){c=document.createElement('button');c.className='chip';c.id='vsChip';c.textContent='The Hollow Walks';box.appendChild(c);
    c.onclick=e=>{e.stopPropagation();VS.pick=true;vsChip();};}
  c.classList.toggle('on',VS.pick);if(VS.pick)for(const b of box.querySelectorAll('.chip[data-k="play"]'))b.classList.remove('on');
  const sm=row.querySelector('small');const say='One of you is the Hollow, the rest are farmers, for one October. The one way to play where you can really lose. Starts a new world in a save of its own: your own farm is kept as it is.';
  if(sm&&VS.pick&&sm.textContent!==say)sm.textContent=say;}
{const el=$('mpScr');if(el){new MutationObserver(()=>{try{vsChip();}catch(e){}}).observe(el,{childList:true,subtree:true,attributes:true,attributeFilter:['hidden']});
  el.addEventListener('click',e=>{const t=e.target;if(!t||!t.closest)return;const pc=t.closest('.chip[data-k="play"]');if(pc){VS.pick=false;return;}
    if(t.id==='mpBack'){VS.pick=false;return;}
    if(t.id==='mpGo'&&VS.pick){const k=el.querySelector('.kicker');if(k&&/Open this farm/.test(k.textContent))return;e.stopImmediatePropagation();e.preventDefault();
      const rules={cabins:'own',money:'shared',play:'hollow',hands:2};for(const b of el.querySelectorAll('.chip.on[data-k]')){const kk=b.dataset.k;if(kk==='play')continue;rules[kk]=kk==='hands'?+b.dataset.v:b.dataset.v;}
      VS.pick=false;vsNewWorld(rules);}},true);}}
// the host's versus world gets a profile of its own (its own save), named for the host's own, so their farm is never touched
const vsProfile=()=>typeof ACCT!=='undefined'&&/^vs_/.test(ACCT.cur);
function vsNewWorld(rules){if(!vsProfile()&&typeof ACCT!=='undefined'&&typeof acctSwitch==='function'){const base=ACCT.cur,id='vs_'+base;
    if(!ACCT.list.find(p=>p.id===id)){const me=typeof acctMe==='function'?acctMe():null;ACCT.list.push({id,name:(((me&&me.name)||'Player')+' · versus').slice(0,24),created:Date.now(),vsOf:base});}
    try{const lk=localStorage.getItem('hollowLook'+ACCT_SUFFIX);if(lk)localStorage.setItem('hollowLook@'+id,lk);sessionStorage.setItem('hollowVsNew',JSON.stringify(rules));}catch(e){}
    acctSwitch(id);return;}
  MPW_NEW=rules;const el=$('mpScr');if(el)el.hidden=true;$('title').hidden=false;$('begin').click();}
// arriving in the versus profile to make the world; and, on its title screen, the way back to your own farm
{let f=null;try{f=sessionStorage.getItem('hollowVsNew');sessionStorage.removeItem('hollowVsNew');}catch(e){}
  if(f&&vsProfile()){let rules=null;try{rules=JSON.parse(f);}catch(e){}if(rules){rules.play='hollow';const go=()=>{if($('loadScr')&&$('loadScr').offsetParent||S.mode!=='title'){setTimeout(go,300);return;}MPW_NEW=rules;$('begin').click();};setTimeout(go,400);}}
  if(vsProfile()){const t=$('title');if(t&&!$('vsBack')){const b=document.createElement('button');b.className='begin second';b.id='vsBack';b.textContent='Back to my own farm';
    b.addEventListener('click',()=>{const me=typeof acctMe==='function'?acctMe():null;const base=(me&&me.vsOf)||ACCT.cur.replace(/^vs_/,'')||'default';acctSwitch(ACCT.list.find(p=>p.id===base)?base:'default');});
    const anchor=$('mpBtn')||$('begin');if(anchor)anchor.after(b);}}}
{const _mb=mpBegin;mpBegin=function(rules){const r=_mb.apply(this,arguments);try{if(rules&&rules.play==='hollow'){S.world.play='hollow';vsS();}}catch(e){}return r;};}
// a farmhand who joins a versus world comes fresh, and nothing of the match goes back into their own save
{const _as=applySnap;applySnap=function(data,first,hand){try{const w=data&&data.S&&data.S.world;if(first&&w&&w.play==='hollow'){const look=(HOST.ownPersonal&&HOST.ownPersonal.look)||S.look;HOST.ownPersonal=hand||(VS.fresh?Object.assign(JSON.parse(JSON.stringify(VS.fresh)),{look}):HOST.ownPersonal);}}catch(e){}return _as.apply(this,arguments);};}
{const _gp=guestPersist;guestPersist=function(){if(!vsOn())return _gp.apply(this,arguments);try{if(CO.room&&CO.room.emit&&HOST.hostPeer)CO.room.emit('mine',{n:myFarmName(),id:myPid(),p:takePersonal()},HOST.hostPeer);}catch(e){}};}
// ---------------------------------------------------------------- the match: who is the Hollow
function vsBroadcast(){if(!vsHost())return;vsEmit('vs',{vs:vsS()});}
function vsStart(pid,name){const v=vsS();if(v.start)return;const ppl=[{pid:vsMe(),n:NAME()||'The host'}].concat(vsPeers().map(p=>({pid:p.presence.pid,n:p.presence.n})));
  if(!pid){const pk=ppl[Math.floor(rand()*ppl.length)];pid=pk.pid;name=pk.n;}
  Object.assign(v,{hollow:pid,hname:vsClean(name),start:S.day,fp:ppl.filter(p=>p.pid!==pid).map(p=>p.pid),fn:Object.fromEntries(ppl.map(p=>[p.pid,vsClean(p.n)])),taken:{},alt:[0,0,0],bell:0,over:null});
  for(const a of altars)a.lit=false;vsBroadcast();vsBegan();}
function vsPickCard(){if(VS.card||!vsOn()||vsS().start||HOST.role==='guest'||S.mode!=='play'||S.paused)return;const ppl=vsPeers();if(!ppl.length)return;
  const all=[{pid:vsMe(),n:NAME()||'You'}].concat(ppl.map(p=>({pid:p.presence.pid,n:vsClean(p.presence.n)||'A farmhand'})));
  const c=document.createElement('div');c.id='vsPick';c.style.cssText='position:fixed;left:50%;top:18%;transform:translateX(-50%);z-index:60;width:min(440px,92vw);padding:16px 18px;text-align:center;font:15px/1.45 "Hollow Pixel",monospace;color:#f4e6c8;background:#2a1a0e;box-shadow:0 0 0 2px #120a04,0 0 0 4px #6a4a26,0 8px 24px rgba(0,0,0,.6)';
  c.innerHTML=`<b style="color:#ffd27a;font-size:17px">The Hollow Walks</b><div style="margin:6px 0 10px;color:#d8c8a8;font-size:13px">Who is the Hollow this October? The others are farmers.</div><div id="vsWho" style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center"></div><div style="margin-top:12px;display:flex;gap:8px;justify-content:center"><button class="btn" id="vsDice">Let the dice choose</button><button class="btn" id="vsLater">Not yet</button></div>`;
  document.body.appendChild(c);VS.card=c;const who=c.querySelector('#vsWho');
  for(const p of all){const b=document.createElement('button');b.className='btn';b.textContent=p.pid===vsMe()?`${p.n} (you)`:p.n;b.onclick=()=>{vsCardOff();vsStart(p.pid,p.n);};who.appendChild(b);}
  $('vsDice').onclick=()=>{vsCardOff();vsStart(null);};$('vsLater').onclick=()=>{vsCardOff();VS.later=performance.now();};}
function vsCardOff(){if(VS.card){VS.card.remove();VS.card=null;}}
// the rules, for each side, when the match begins (and from the line under the day)
const VS_RULES={F:'<p class="date">The Hollow Walks · One October</p><p><b>You are a farmer.</b> Seven days. Farm by day: the days are safe, and the coins buy oil, candles and seed.</p><p>At night it hunts. It cannot move while your light is on it, and if your light stays on it, it is driven back. It can come in at a door.</p><p>Beds don’t end the night. Lie down by a stove (within three steps of it) and it can’t take you there. At two the night lets go of everyone.</p><p>If it catches you once, it opens you up and lets you go. If it catches you again before you’ve healed, you are taken.</p><p><b>To win:</b> on the seventh night, light the three stones (the west woods, the cornfield, the churchyard) and keep them lit until the bell rings at one.</p>',
  H:'<p class="date">The Hollow Walks · One October</p><p><b>You are the Hollow.</b> By day you watch from a crow’s height: you can’t touch anything yet.</p><p>At night you are the Tall Man. Walk with the keys or the stick; hold Shift to go faster. You can’t move while a farmer’s light is on you, and if it stays on you, you are driven back into the dark. Go in at a door with the action key.</p><p>Catch a farmer once and you open them up and let them go. Catch them again before they’ve healed and they are yours.</p><p>A farmer lying down within three steps of a stove can’t be taken.</p><p><b>To win:</b> take every farmer, or keep the three stones from burning when the bell rings at one on the seventh night.</p>'};
function vsBegan(){if(!vsStarted())return;VS.ended=false;const am=vsAmH();if(am)try{S.tut=S.tut||{};S.tut.off=true;}catch(e){}openNote(am?VS_RULES.H:VS_RULES.F,am?'I am the Hollow':'I understand');
  if(am){S.room&&(P.fz=1);}}
// ---------------------------------------------------------------- the wire
{const _hw=hostWire;hostWire=function(){const r=_hw.apply(this,arguments);for(const f of VS.off.splice(0))try{f();}catch(e){}const R=CO.room;
  if(R&&R.on){const on=(t,f)=>VS.off.push(R.on(t,m=>{if(!m||m.isMe)return;try{f(m.data,m.peer);}catch(e){}}));
    on('vs',(d)=>{if(HOST.role!=='guest'||!d||!d.vs||!vsOn())return;const had=!!vsS().start,wasOver=!!vsS().over;S.world.vs=d.vs;
      for(let i=0;i<altars.length;i++)altars[i].lit=!!(d.vs.alt&&d.vs.alt[i]);if(!had&&d.vs.start)vsBegan();if(!wasOver&&d.vs.over)vsEndCard();});
    on('vsT',(d)=>{if(!vsHost()||!d||!vsStarted())return;vsTake(String(d.pid||''),String(d.n||''));});
    on('vsA',(d)=>{if(!vsHost()||!d||!vsStarted())return;const i=d.i|0;if(i<0||i>2)return;vsS().alt[i]=1;altars[i].lit=true;vsBroadcast();});
    on('vsC',(d)=>{if(!d||!vsAmH())return;vsPushBack(+d.x,+d.z,7);VS.grace=7;});
    on('vsH',(d)=>{if(!d||HOST.role!=='guest')return;VS.hs=d;VS.hsT=performance.now();});
    on('vsGo',(d)=>{if(!d||!vsAmH()||!isFinite(d.x))return;P.x=+d.x;P.z=+d.z;collide(P,.3);});}
  return r;};}
setInterval(()=>{try{if(vsOn()&&HOST.role==='host'&&vsS().start)vsBroadcast();}catch(e){}},3000);   /* for anyone who joined late */
function vsTake(pid,n){const v=vsS();if(!pid||v.taken[pid])return;v.taken[pid]={day:S.day,n:vsClean(n||(v.fn&&v.fn[pid])||'')};vsBroadcast();
  if(v.fp.length&&v.fp.every(p=>v.taken[p]))vsEnd('H','Every farmer is taken.');}
function vsEnd(w,why){const v=vsS();if(v.over)return;v.over={w,why,day:S.day};vsBroadcast();vsEndCard();}
function vsEndCard(){if(VS.ended)return;VS.ended=true;const o=vsS().over;if(!o)return;vsCardOff();
  const mine=vsS().hollow===vsMe()?o.w==='H':o.w==='F';
  openNote(`<p class="date">The Hollow Walks · One October</p><p><b>${o.w==='F'?'The farmers win.':'The Hollow wins.'}</b></p><p>${String(o.why||'').replace(/[<>&]/g,'').slice(0,200)}</p><p>${mine?'This October is yours.':'This October is not yours.'}</p>`,'Put it down');}
// ---------------------------------------------------------------- the clock: it waits for the match; nights are long
{const _u=update;update=function(dt){const h0=S.hour,d0=S.day,px=P.x,pz=P.z,room=S.room;_u(dt);if(!vsOn())return;try{
  if(!vsS().start&&S.mode==='play'&&HOST.role!=='guest'){if(VS.hold==null||S.day!==VS.holdD){VS.hold=h0;VS.holdD=S.day;}if(S.hour>VS.hold)S.hour=VS.hold;}
  else if(S.day===d0&&S.hour>h0&&S.hour-h0<.02&&h0>=20)S.hour=h0+(S.hour-h0)*(NIGHT_SEC/90);   /* 90 s a game hour at night */
  if(HOST.role==='host'&&typeof WC!=='undefined'&&WC.day===S.day)WC.hour=S.hour;
  vsTick(dt,px,pz,room);}catch(e){}};}
{const _wt=wcHostTick;wcHostTick=function(){const h=typeof WC!=='undefined'?WC.hour:0;const r=_wt.apply(this,arguments);try{if(vsOn()&&WC.hour>h&&h>=20&&WC.hour-h<.05)WC.hour=h+(WC.hour-h)*(NIGHT_SEC/90);if(vsOn()&&!vsS().start)WC.hour=Math.min(WC.hour,h||WC.hour);}catch(e){}return r;};}
// at two the night lets go of everyone, unhurt (no coins lost: there's nothing to drag you home from)
{const _co=collapse;collapse=function(){if(!vsOn()||HOST.role==='guest')return _co.apply(this,arguments);if(S.mode!=='play')return;S.mode='trans';fade(1);vsGetUp(true);
  setTimeout(()=>{newDay(`Day ${S.day+1}. At two the dark lets go of the valley, all at once, the way a held breath goes.`);fade(0);S.mode='play';},1200);};}
// ---------------------------------------------------------------- beds: lie down, the night goes on; a stove close by keeps you
function vsHearth(){if(!S.room)return false;const near=(re)=>OBJ.filter(o=>o.room===S.room&&!o.hide&&typeof o.spr==='string'&&re.test(o.spr));
  const beds=near(/bed/),stoves=near(/stove/);const bed=beds.sort((a,b)=>Math.hypot(a.x-P.x,a.z-P.z)-Math.hypot(b.x-P.x,b.z-P.z))[0];if(!bed)return false;
  return stoves.some(s=>Math.hypot(s.x-bed.x,s.z-bed.z)<=3.2);}
function vsLie(){if(VS.bed)return;const safe=vsHearth();VS.bed={x:P.x,z:P.z,room:S.room,safe,t:0};
  const c=document.createElement('div');c.id='vsBed';c.style.cssText='position:fixed;left:50%;bottom:22%;transform:translateX(-50%);z-index:55;max-width:min(420px,90vw);padding:14px 18px;text-align:center;font:15px/1.4 "Hollow Pixel",monospace;color:#f4e6c8;background:#2a1a0e;box-shadow:0 0 0 2px #120a04,0 0 0 4px #6a4a26';
  c.innerHTML=`<b style="color:#ffd27a">You lie down.</b><div style="margin:6px 0 12px;color:#d8c8a8;font-size:13px">${safe?'The stove is close and burning. Here it can’t take you. The night goes on until two.':'No fire close by. It could find you here. The night goes on until two.'}</div><button class="btn" id="vsUp">Get up</button>`;
  document.body.appendChild(c);VS.bed.card=c;$('vsUp').onclick=()=>vsGetUp();}
function vsGetUp(quiet){if(!VS.bed)return;if(VS.bed.card)VS.bed.card.remove();VS.bed=null;if(!quiet)toast('You get up.',1.4);}
{const _sl=sleep;sleep=function(){if(!vsOn())return _sl.apply(this,arguments);if(S.mode!=='play')return;
  if(!vsS().start){toast('Not yet: the October hasn’t begun.',2.4);return;}if(vsAmH()||vsAmT())return;
  if(S.hour>=18||S.hour<6){vsLie();return;}toast('Not in daylight. The night comes for everyone, and beds don’t hurry it.',2.8);};}
// ---------------------------------------------------------------- what the Hollow player is: no hands by day, the Tall Man by night
{const _oa=onAct;onAct=function(){if(!vsOn())return _oa.apply(this,arguments);if(vsAmT())return;if(!vsAmH())return _oa.apply(this,arguments);
  if(!isNight()||S.mode!=='play'||S.paused)return;VS.lastIn=performance.now();
  if(S.room){const R=ROOMS[S.room];if(R&&Math.hypot(P.x-(R.ox+R.door),P.z-(R.oz+R.d-.45))<1.3){P.fz=1;leaveRoom(true);}return;}
  let best=null,bd=1.4;for(const k of Object.keys(ROOMS)){const o=ROOMS[k].out;if(!o||!isFinite(o.x))continue;const d=Math.hypot(P.x-o.x,P.z-o.z);if(d<bd){bd=d;best=k;}}
  if(best){enterRoom(best);VS.grace=Math.max(VS.grace,1.6);}};}   /* (a breath before it can take anyone it finds just inside) */
{const _os=onSeed;onSeed=function(){if(vsOn()&&(vsAmH()||vsAmT()))return;return _os.apply(this,arguments);};}
// what each screen draws: the Hollow player's own figure is the Tall Man (or nothing, by day); the taken are not drawn
{const _ld=lifeDrawables;lifeDrawables=function(D,t){_ld(D,t);try{if(!vsStarted())return;if(vsAmH()||vsAmT()){const i=D.findIndex(d=>d.player);if(i>=0)D.splice(i,1);}}catch(e){}};}
{const _dp=drawPeer;drawPeer=function(x,z,look,dir,clip,t,label){try{if(vsStarted()){const v=vsS();if(label&&(label===vsClean(v.hname)||Object.values(v.taken).some(o=>o&&o.n===label)))return;
  if(vsAmH()&&isNight()){const a=[...arguments];a[6]='';a[7]=null;return _dp.apply(this,a);}}}catch(e){}return _dp.apply(this,arguments);};}   /* (its names are not shown to the Hollow at night) */
// the light each farmer carries, as everyone sees it (the story's reach: a lantern's round pool, the hood's lobe, the flashlight's cone)
function vsLitAt(x,z,room){const v=vsS();
  for(const p of vsPeers()){const q=p.presence;if(!q||q.pid===v.hollow||v.taken[q.pid]||(q.r||'')!==(room||''))continue;if(!vsLight(q.li,x-q.x,z-q.z,q.fa))continue;return {x:q.x,z:q.z};}
  if(!vsAmH()&&!vsAmT()&&(S.room||'')===(room||'')&&!VS.bed&&typeof liCode==='function'&&vsLight(liCode(),x-P.x,z-P.z,Math.atan2(P.fz||0,P.fx||0)*180/Math.PI))return {x:P.x,z:P.z};
  return null;}
function vsLight(code,dx,dz,fa){code=String(code||'');if(!code||/0$/.test(code))return false;const d=Math.hypot(dx,dz)||.01,a=(+fa||0)*Math.PI/180,dot=(dx*Math.cos(a)+dz*Math.sin(a))/d;
  if(code[0]==='f')return (d<11.6&&dot>Math.cos(.27))||d<1.5;const R=code[0]==='w'?9.4:8.5;if(d<R)return true;return code.includes('h')&&d<11&&dot>Math.cos(.55);}
function vsPushBack(fx,fz,dist){let dx=P.x-fx,dz=P.z-fz;const d=Math.hypot(dx,dz)||1;P.x+=dx/d*dist;P.z+=dz/d*dist;collide(P,.3);}
// ---------------------------------------------------------------- each frame
function vsTick(dt,px,pz,room0){const v=vsS();
  if(!v.start){if(HOST.role!=='guest'&&S.mode==='play'&&!S.paused&&(!VS.later||performance.now()-VS.later>45000))vsPickCard();vsHud();return;}
  vsCardOff();vsHud();if(v.over)return;
  // lying down: you stay put until you get up (a step gets you up)
  if(VS.bed){if(S.room!==VS.bed.room||S.mode!=='play'){vsGetUp(true);}else if(P.spd>.1&&!S.paused){vsGetUp();}else{P.x=VS.bed.x;P.z=VS.bed.z;}}
  if(vsAmH())vsHollowTick(dt,px,pz,room0);
  else if(vsAmT())vsTakenTick(dt,px,pz);
  if(HOST.role!=='guest')vsHostTick(dt);
  // the bell at one on the seventh night (heard by everyone; the host decides)
  if(vsNightN()===7&&S.hour>=25&&!VS.bellHeard){VS.bellHeard=S.day;SFX.bell&&SFX.bell();}
  if(VS.bellHeard&&VS.bellHeard!==S.day)VS.bellHeard=0;}
function vsHud(){let el=VS.hud;if(!el){const nt=$('note');if(nt)new MutationObserver(()=>{if(VS.hud)VS.hud.style.visibility=nt.hidden?'visible':'hidden';}).observe(nt,{attributes:true,attributeFilter:['hidden']});el=document.createElement('div');el.id='vsHud';el.style.cssText='position:fixed;left:12px;top:74px;z-index:40;padding:4px 9px;font:12px/1.3 "Hollow Pixel",monospace;color:#f4e6c8;background:rgba(42,26,14,.88);box-shadow:0 0 0 1px #6a4a26;pointer-events:auto;cursor:pointer';
    el.onclick=()=>{if(vsStarted())openNote(vsAmH()?VS_RULES.H:VS_RULES.F,'Put it down');};document.body.appendChild(el);VS.hud=el;}
  const v=vsS();let t='';if(S.mode==='title'||!vsOn())t='';else if(!v.start)t=HOST.role==='guest'?'The Hollow Walks · waiting for the host to begin':`The Hollow Walks · farm code ${S.world.code||HOST.code||''} · waiting to begin`;
  else if(v.over)t=`The Hollow Walks · ${v.over.w==='F'?'the farmers won':'the Hollow won'}`;else t=`One October · Night ${vsNightN()} of 7 · ${vsAmH()?'you are the Hollow':vsAmT()?'taken':'farmer'}`;
  if(t!==VS.hudTxt){VS.hudTxt=t;el.textContent=t;el.style.display=t?'block':'none';}
  }
// its own eyes in the dark, on the Hollow player's screen only: a faint cold pool round it (the warm glow of farmers' fear comes later)
const VS_COLD=[[0,[150,168,200]],[.45,[96,112,150]],[1,[40,46,70]]];
{const _g=glowObjs;glowObjs=function(){const r=_g.apply(this,arguments);try{if(vsAmH()&&isNight()&&typeof NIGHT!=='undefined'&&NIGHT.dk>0)nightPool(lctx,sx(P.x),sz(P.z)-8,7*PPM,.5*NIGHT.dk,VS_COLD,.8);}catch(e){}return r;};}
// the Hollow player
function vsHollowTick(dt,px,pz,room0){const night=isNight()&&S.hour<26;if(P.spd>.1)VS.lastIn=performance.now();
  // the player's own things are kept dark: no lantern on the Hollow
  if(S.fuel>0)S.fuel=0;try{const L=liS();if(L&&L.batt>0)L.batt=0;}catch(e){}
  if(VS.grace>0)VS.grace-=dt;if(VS.stun>0)VS.stun-=dt;
  if(!night){H.vis=false;VS.frz=false;VS.burn=0;
    if(S.room&&S.mode==='play'){P.fz=1;leaveRoom(true);}
    // a crow's eye: twice the pace, over everything
    if(S.mode==='play'&&!S.paused&&P.spd>.1&&!S.room){const m=Math.hypot(P.fx,P.fz)||1;P.x=px+P.fx/m*P.spd*2.2*dt;P.z=pz+P.fz/m*P.spd*2.2*dt;if(typeof B!=='undefined'){P.x=clamp(P.x,B.x0+1,B.x1-1);P.z=clamp(P.z,B.z0+1,B.z1-1);}}
    vsPresence({hv:0,hc:'',fz:0,g:0,ia:0});return;}
  // the Tall Man: at nightfall it stands where the crow was, never on top of anyone
  if(!VS.wasNight){VS.wasNight=true;for(const p of vsPeers()){const q=p.presence;if(q&&!q.r&&Math.hypot(q.x-P.x,q.z-P.z)<10){const dx=P.x-q.x,dz=P.z-q.z,d=Math.hypot(dx,dz)||1;P.x=q.x+dx/d*14;P.z=q.z+dz/d*14;collide(P,.3);}}}
  const lit=S.mode==='play'?vsLitAt(P.x,P.z,S.room||''):null;VS.frz=!!lit||VS.stun>0;
  if(VS.frz&&S.room===room0){P.x=px;P.z=pz;}
  else if(S.room===room0){const dx=P.x-px,dz=P.z-pz,d=Math.hypot(dx,dz),run=!!(keys.ShiftLeft||keys.ShiftRight),mx=(run?3.6:2.6)*dt;if(d>mx){P.x=px+dx/d*mx;P.z=pz+dz/d*mx;}}
  if(lit){VS.burn+=dt;if(VS.burn>2.2){VS.burn=0;VS.stun=2.5;vsPushBack(lit.x,lit.z,9);SFX.shriek&&SFX.shriek(0);toast('The light burns. You fall back into the dark.',2.2,true);}}else VS.burn=Math.max(0,VS.burn-dt*.4);
  H.x=P.x;H.z=P.z;H.vis=true;H.alpha=1;H.rise=1;H.state='stalk';H.dir=P.dir||'S';H.clip=VS.frz?'frozen':P.spd>.1?'walk':'idle';H.ft+=dt;H.t+=dt;
  const ia=performance.now()-VS.lastIn>(night?270000:126000)?1:0;
  vsPresence({hv:1,hc:H.clip,fz:VS.frz?1:0,g:VS.grace>0?1:0,ia});}
function vsPresence(p){const s=JSON.stringify(p),now=performance.now();if(s===VS.pres&&now-VS.presT<1500)return;VS.pres=s;VS.presT=now;try{CO.room&&CO.room.presence&&CO.room.presence(p);}catch(e){}}
// the taken: they watch (their part as one of its Hands comes later)
function vsTakenTick(dt,px,pz){if(S.fuel>0)S.fuel=0;if(S.room&&S.mode==='play'){P.fz=1;leaveRoom(true);}}
// ---------------------------------------------------------------- one Hollow on every screen
// where it is: its player's own place, or (if they've gone away) the host's stand-in
function vsSource(){const v=vsS(),p=vsHollowPeer(),now=Date.now();
  if(vsAmH())return null;
  if(p&&p.presence&&(!p.updatedAt||now-p.updatedAt<8000)&&!p.presence.ia&&!VS.aiOn){const q=p.presence;
    // (its own easing: where it really is, in whatever room it is, eased between messages)
    let e=VS.hpos;if(!e||e.r!==(q.r||'')||Math.hypot(q.x-e.x,q.z-e.z)>6)e=VS.hpos={x:q.x,z:q.z,r:q.r||'',t:performance.now()};
    else{const k=Math.min(1,(performance.now()-e.t)/1000*12);e.x+=(q.x-e.x)*k;e.z+=(q.z-e.z)*k;e.t=performance.now();}
    return {x:e.x,z:e.z,r:q.r||'',v:!!q.hv,c:q.hc||'walk',fz:!!q.fz,g:!!q.g,ai:false,d:q.d};}
  if(HOST.role!=='guest'&&VS.ai)return {x:VS.ai.x,z:VS.ai.z,r:'',v:VS.ai.v,c:VS.ai.c,fz:VS.ai.fz,g:VS.ai.g>0,ai:true,d:VS.ai.d};
  if(VS.hs&&performance.now()-VS.hsT<1500){const h=VS.hs;return {x:+h.x,z:+h.z,r:'',v:!!h.v,c:h.c||'walk',fz:!!h.fz,g:!!h.g,ai:true,d:h.d};}
  return null;}
{const _hu=hollowUpdate;hollowUpdate=function(dt){if(!vsOn())return _hu.apply(this,arguments);if(!vsStarted()||vsAmH()){if(!vsAmH())H.vis=false;return 99;}
  const s=vsSource();if(!s||!s.v||!isNight()||(s.r||'')!==(S.room||'')){H.vis=false;VS.prevH=null;return 99;}
  H.x=s.x;H.z=s.z;H.vis=true;H.alpha=1;H.rise=1;H.state='stalk';H.clip=s.c==='frozen'?'frozen':s.c==='idle'?'idle':'walk';H.dir=s.d||dirOf(P.x-H.x,P.z-H.z);H.t+=dt;H.ft+=dt;
  const dx=P.x-H.x,dz=P.z-H.z,d=Math.hypot(dx,dz)||.01;
  // its tells, heard by each farmer from where it really is
  const moved=VS.prevH?Math.hypot(H.x-VS.prevH.x,H.z-VS.prevH.z):0;VS.prevH={x:H.x,z:H.z};
  VS.stepT-=dt;if(moved>.01&&VS.stepT<=0&&d<15){VS.stepT=.55;SFX.thud&&SFX.thud(clamp(-dx/10,-1,1),.06+.25*(1-d/15));}
  const AIM=typeof liAim==='function'?liAim():[P.fx,P.fz],dot=(-dx*AIM[0]-dz*AIM[1])/d;
  VS.whT-=dt;if(VS.whT<=0&&d<14&&dot<.2){VS.whT=6+rand()*6;SFX.whisper&&SFX.whisper(clamp(-dx/10,-1,1));}
  VS.brT-=dt;if(VS.brT<=0&&d<5&&dot<0){VS.brT=2.6;SFX.breath&&SFX.breath(0);}
  // my own light on it
  const LC=typeof liCatch==='function'&&!VS.bed?liCatch(d,dot):null;H.lit=!!(LC&&LC.lit);
  // caught: close, not lit by me or anyone, not just let go, and not lying by a stove
  if(VS.cg>0)VS.cg-=dt;
  if(d<1.1&&!H.lit&&!s.fz&&!s.g&&VS.cg<=0&&S.mode==='play'&&!vsAmT()&&!(VS.bed&&VS.bed.safe)){VS.cg=4;VS.aiCatch=!!s.ai;if(VS.bed)vsGetUp(true);
    vsEmit('vsC',{pid:vsMe(),x:+P.x.toFixed(2),z:+P.z.toFixed(2)});if(HOST.role!=='guest'&&VS.ai)VS.ai.g=7;caught();VS.aiCatch=false;}
  return d;};}
// a second catch before healing takes you (versus only; the story's death screen is unchanged). The stand-in never takes.
{const _di=die;die=function(){if(!vsStarted())return _di.apply(this,arguments);
  if(VS.aiCatch){S.hp=1;S.mode='scare';faceSlam&&faceSlam(1.1,true);setTimeout(()=>{$('scare').hidden=true;$('scare').classList.remove('on');S.mode='play';toast('It opens you up again, and lets you go again. It is only playing with you tonight.',4,true);},1250);return;}
  S.hp=Math.max(1,S.hp);S.mode='scare';faceSlam&&faceSlam(1.6,true);
  setTimeout(()=>{$('scare').hidden=true;$('scare').classList.remove('on');S.mode='play';toast('It takes you. You are still in the valley, and you can still see. You are not a farmer any more.',5,true);
    const me=vsMe(),n=NAME()||'';if(HOST.role==='guest')vsEmit('vsT',{pid:me,n},HOST.hostPeer||undefined);else vsTake(me,n);},1300);};}
// ---------------------------------------------------------------- the host: the stand-in when its player is away, and the end
function vsHostTick(dt){const v=vsS();
  // every farmer taken?
  if(v.fp.length&&v.fp.every(p=>v.taken[p])){vsEnd('H','Every farmer is taken.');return;}
  // the bell at one on the seventh night: are the stones burning?
  if(vsNightN()===7&&S.hour>=25&&!v.bell){v.bell=S.day;const all=altars.every(a=>a.lit);vsEnd(all?'F':'H',all?'The three stones burned when the bell rang at one. It goes back into the corn for a year.':'The bell rang at one and the stones were not all burning.');return;}
  // is the Hollow's player here? if not, the stand-in walks (story rules: it wounds, never takes)
  const p=vsHollowPeer(),here=vsAmH()||(p&&p.presence&&(!p.updatedAt||Date.now()-p.updatedAt<8000)&&!p.presence.ia);
  const night=isNight()&&S.hour<26;
  if(!here&&night){if(!VS.aiOn){VS.aiOn=true;const q=p&&p.presence;VS.ai={x:q?q.x:0,z:q?q.z:-20,v:true,c:'walk',fz:false,g:0,d:'S',burn:0,stun:0};}vsAiTick(dt);}
  else if(VS.aiOn){const safe=!VS.ai||!vsFarmers().some(f=>Math.hypot(f.x-VS.ai.x,f.z-VS.ai.z)<12);if(!night||safe){if(here&&VS.ai&&night&&p)vsEmit('vsGo',{x:VS.ai.x,z:VS.ai.z},p.peer);VS.aiOn=false;VS.ai=null;}else vsAiTick(dt);}
  if(VS.aiOn&&VS.ai){VS.sendT-=dt;if(VS.sendT<=0){VS.sendT=.12;const a=VS.ai;vsEmit('vsH',{x:+a.x.toFixed(2),z:+a.z.toFixed(2),v:a.v?1:0,c:a.c,fz:a.fz?1:0,g:a.g>0?1:0,d:a.d});}}}
function vsFarmers(){const v=vsS(),out=[];for(const p of vsPeers()){const q=p.presence;if(!q||q.pid===v.hollow||v.taken[q.pid]||q.r)continue;out.push({x:q.x,z:q.z});}
  if(!vsAmH()&&!vsAmT()&&!S.room)out.push({x:P.x,z:P.z});return out;}
function vsAiTick(dt){const a=VS.ai;if(!a)return;if(a.g>0)a.g-=dt;if(a.stun>0)a.stun-=dt;const fs=vsFarmers();let t=null,td=40;for(const f of fs){const d=Math.hypot(f.x-a.x,f.z-a.z);if(d<td){td=d;t=f;}}
  const lit=vsLitAt(a.x,a.z,'');a.fz=!!lit||a.stun>0;
  if(lit){a.burn+=dt;if(a.burn>2.2){a.burn=0;a.stun=2.5;const dx=a.x-lit.x,dz=a.z-lit.z,d=Math.hypot(dx,dz)||1;a.x+=dx/d*9;a.z+=dz/d*9;collide(a,.4);}}else a.burn=Math.max(0,a.burn-dt*.4);
  if(a.fz){a.c='frozen';return;}if(!t){a.c='idle';return;}
  const dx=t.x-a.x,dz=t.z-a.z,d=Math.hypot(dx,dz)||1,sp=1.9*dt;a.x+=dx/d*Math.min(sp,d);a.z+=dz/d*Math.min(sp,d);collide(a,.4);a.c='walk';a.d=dirOf(dx,dz);}
// ---------------------------------------------------------------- the stones: only on the seventh night, and they wait for the bell
{const _la=lightAltar;lightAltar=function(a){if(!vsOn())return _la.apply(this,arguments);if(!vsStarted()||vsAmH()||vsAmT())return;
  if(vsNightN()<7){toast('Not yet. The stones are for the seventh night.',2.6);return;}if(a.lit)return;
  S.candles--;a.lit=true;SFX.ignite&&SFX.ignite();burst(a.x,a.z,40,'#ff9040',2.5,1.2,3);const i=altars.indexOf(a);
  if(HOST.role==='guest')vsEmit('vsA',{i},HOST.hostPeer||undefined);else{vsS().alt[i]=1;vsBroadcast();}
  const n=altars.filter(x=>x.lit).length;toast(n<3?`${n} of the three burn. Keep them lit until the bell at one.`:'All three burn. Now keep them lit until the bell at one.',3.2,true);};}
// ---------------------------------------------------------------- none of the story's own door scares, fakes or way out in a versus world
{const _ps=w79pStart;w79pStart=function(){if(vsOn())return;return _ps.apply(this,arguments);};}
{const _pb=w79pBOk;w79pBOk=function(){if(vsOn())return false;return _pb.apply(this,arguments);};}
{const _qo=w79qOk;w79qOk=function(){if(vsOn())return false;return _qo.apply(this,arguments);};}
{const _tk=w79tOk;w79tOk=function(){if(vsOn())return false;return _tk.apply(this,arguments);};}
{const _ca=carAct;carAct=function(){if(vsOn()){toast('Not this October. The road only goes round and brings you back.',2.8);return;}return _ca.apply(this,arguments);};}
