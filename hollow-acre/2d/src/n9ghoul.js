/* ================= N9 night, slice 1 (n9ghoul.js): the ghoul on the No. 9. The look and the animations are locked
   (spr/lpc/obj/n9n/ghoul.png: 54x64 cells, anchor 27,61, rows N W S E per clip; idle 4, walk 9, run 9, listen 4, reach 7, drag 8, hold 4,
   stagger 8; and, added after the lock, crawl 6 in N and S, rows 32-33, sp/n9char/px/crawl.py r5). It cannot be killed: it has no health and no death; the counters only stagger it, push it back or make it lose you.
   Its mind is plain game logic, no model and no network (sp/n9plan/brakeman_ai.txt, written for the Brakeman, applied to the ghoul):
   - PERCEPTION, 4 times a second (once a second when it is two cars from you): sounds from a queue (footsteps, doors, bolts, the
     lantern, the whistle...), each cut by 3 a hop over the car graph and by the doors in the way (shut -6, bolted -10), heard over a
     threshold set by the level; sight in a 60-degree cone along its facing, 7 tiles at you with your lantern lit, 6 in a lit stretch
     of car, about 2 in the dark; a shut door or a drawn curtain blocks it. Lit lamps are seen from the same car or the next.
   - MEMORY: where it last saw you and last heard you, and when (confidence falls to nothing over 60 s); which places it has checked
     tonight; which doors it found bolted; habit counts per hiding place, kept in the save (S.n9night.hab) and halved every night.
   - SEARCH: Dijkstra over the 41-node car graph to score the places to look, A* (10 per car plus the distance) to the chosen one;
     at most 200 node expansions per tick, resumed on the next tick, and the best path so far after 3 s.
   - DECISION: a utility per action (HUNT, SEARCH, LISTEN, LURE = a trick, POST = rest), a softmax choice drawn from a generator
     seeded from the save, so a night replays the same way; a choice holds until it ends or 3 s (only HUNT and the lamp break in).
   - TRICKS: a cabin door left ajar with it waiting down the corridor; a false knock on a door away from you, then footsteps walking
     off; a silent wait in a vestibule. At most one each 45 s, and 1, 2 or 3 a night by level.
   FAIR: every decision is made from N9G.pc (what it perceived) and its own memory. With ?n9debug the dev build traps any read of
   your position, room or hiding place made while it decides (N9G.cheat counts them; the test expects 0). ================= */
const N9G={g:null,pc:null,tickT:0,tickExp:0,deciding:false,cheat:0,rng:Math.random,lvl:null,
  stat:{ticks:0,work:0,maxWork:0,ms:0,maxMs:0,exp:0,dec:0,acts:{},tricks:{},log:[]}};
const N9G_LVL={1:{thr:7,habit:0,caughtW:0,tricks:1,cabinFirst:0,T:16,listenAll:0,sLit:6,sLamp:7,sDark:2,force:14},
               2:{thr:6,habit:.1,caughtW:.2,tricks:2,cabinFirst:1,T:12,listenAll:0,sLit:6,sLamp:7,sDark:2.5,force:11},
               3:{thr:5,habit:.1,caughtW:.4,tricks:3,cabinFirst:1,T:8,listenAll:1,sLit:8,sLamp:8,sDark:3,force:9}};
const N9G_SPD={walk:1.55,run:4.4,drag:.9};   // tiles a second: the shamble searching, the lurch-run hunting (you run at 5, walk at 3)
const N9G_CAP=200;                           // node expansions a tick, over every search
const n9gNow=()=>N9N.t;
function n9gSeed(s){let a=s>>>0;return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return ((t^(t>>>14))>>>0)/4294967296;};}
const n9gNW=id=>{const n=N9N.nodes[id];return n9nW(n.room,n.x,n.z);};
// ---------------------------------------------------------------- the search: Dijkstra (scores) and A* (paths), resumable, capped
function n9gEdgeCost(e,g){const D=e.door&&N9N.doors[e.door];let c=e.cost;
  if(D){if(D.locked)return Infinity;if(D.bolted){if(g.marks[D.id])return Infinity;c+=8;}else if(!D.open)c+=.75;}
  return c;}
function n9gH(a,b){const A=N9N.nodes[a],B=N9N.nodes[b];const ca=n9nCarIx(A.room),cb=n9nCarIx(B.room);if(ca!==cb)return 10*Math.abs(ca-cb)/4+Math.abs(A.x-B.x)/8;return Math.hypot(A.x-B.x,A.z-B.z)/4;}   // (per 4 tiles; 10 per car is the design's, scaled the same way)
function n9gJob(kind,from,goal){return {kind,from,goal,open:[[0,from]],gs:{[from]:0},came:{},closed:{},done:false,t0:n9gNow(),best:from,bestH:goal?n9gH(from,goal):0};}
function n9gStep(job,g,budget){let n=0;const O=job.open;
  while(O.length&&n<budget){let bi=0;for(let i=1;i<O.length;i++)if(O[i][0]<O[bi][0])bi=i;const [,u]=O.splice(bi,1)[0];if(job.closed[u])continue;job.closed[u]=1;n++;
    if(job.goal){const h=n9gH(u,job.goal);if(h<job.bestH){job.bestH=h;job.best=u;}if(u===job.goal){job.done=true;job.best=u;break;}}
    for(const e of N9N.adj[u]){const c=n9gEdgeCost(e,g);if(!isFinite(c))continue;const ng=job.gs[u]+c;if(job.gs[e.to]===undefined||ng<job.gs[e.to]){job.gs[e.to]=ng;job.came[e.to]=u;O.push([ng+(job.goal?n9gH(e.to,job.goal):0),e.to]);}}}
  if(!O.length)job.done=true;N9G.stat.exp+=n;N9G.tickExp+=n;N9G.stat.work+=n*20;return n;}
function n9gPathTo(job,to){const p=[];let u=to;let k=0;while(u!==undefined&&k++<99){p.unshift(u);if(u===job.from)break;u=job.came[u];}return p[0]===job.from?p:[job.from];}
// ---------------------------------------------------------------- the creature
function n9gNew(){const n=N9N.nodes['D.vR'],w=n9nW(n.room,n.x,n.z);
  return {room:n.room,x:w.x,z:w.z,fx:-1,fz:0,dir:'W',clip:'idle',ft:0,node:'D.vR',path:[],pi:0,act:'POST',actT:0,goal:null,sub:'wait',subT:6,sub2:null,
    mem:{seen:null,heard:null},checked:{},marks:{},tricks:0,trickT:-999,grace:0,retreat:0,lastSeenT:-999,seeing:false,stepT:0,cueT:0,heartT:0,
    job:null,need:true,decT:0,lure:null,lamp:null,spot:null,door:null,bang:0,dripT:0,trail:0,listenGain:0,quietT:0,lastSoundT:0};}
N9G.start=function(lvl,seed){N9G.lvl=N9G_LVL[lvl]||N9G_LVL[1];N9G.rng=n9gSeed(seed||1);N9G.g=n9gNew();N9G.pc=null;N9G.tickT=0;
  N9G.stat={ticks:0,work:0,maxWork:0,ms:0,maxMs:0,exp:0,dec:0,acts:{},tricks:{},log:[]};N9G.cheat=0;};
N9G.stop=function(){N9G.g=null;};
const n9gLog=m=>{const L=N9G.stat.log;L.push((N9N.t|0)+'s '+m);if(L.length>80)L.shift();};
// ---------------------------------------------------------------- PERCEPTION: the only place that looks at you
function n9gHops(fromRoom,fx,fz,toRoom,tx,tz,maxHops,g){   // graph hops (4 tiles each) from a sound to the ghoul, and the doors' cut
  if(fromRoom===toRoom){let pen=0;for(const id in N9N.doors){const D=N9N.doors[id];if(D.room!==fromRoom||D.kind!=='part')continue;if((D.x-fx)*(D.x-tx)<0)pen+=D.locked||D.bolted?10:D.open?0:6;}return [Math.hypot(fx-tx,(fz-tz)*.7)/4,pen];}
  const a=n9nNear(fromRoom,fx,fz),b=n9nNear(toRoom,tx,tz);if(!a||!b)return [99,0];
  const best={[a]:[0,0]},Q=[a];let w=0;while(Q.length&&w<60){const u=Q.shift();w++;const [h,p]=best[u];if(h>maxHops)continue;
    for(const e of N9N.adj[u]){const D=e.door&&N9N.doors[e.door];const dp=D?(D.locked||D.bolted?10:D.open?0:6):e.door==='SVC'?6:0;const nh=h+Math.max(.5,e.cost),np=p+dp;
      if(!best[e.to]||nh+np/3<best[e.to][0]+best[e.to][1]/3){best[e.to]=[nh,np];Q.push(e.to);}}}
  N9G.stat.work+=w;const r=best[b];if(!r)return [99,0];const n=N9N.nodes[b];return [r[0]+Math.hypot(n.x-tx,n.z-tz)/4,r[1]];}
function n9gPerceive(g,lv){const pc={see:null,touch:false,sounds:[],lamp:null},now=n9gNow();
  // sight: same room, not hidden, inside the cone and the range, no shut door between
  if(S.room===g.room&&!N9N.hid&&S.mode!=='dead'&&g.sub!=='crawl'){const dx=P.x-g.x,dz=P.z-g.z,d=Math.hypot(dx,dz)||.01;const R=n9nR(g.room),pl=n9nL(g.room,P.x,P.z),gl=n9nL(g.room,g.x,g.z);
    let blocked=false;for(const id in N9N.doors){const D=N9N.doors[id];if(D.room===g.room&&D.kind==='part'&&!D.open&&(D.x-pl.x)*(D.x-gl.x)<0)blocked=true;}
    const lamp=lanternOn(),lit=n9nLitAt(g.room,pl.x,pl.z),range=lamp?lv.sLamp:lit?lv.sLit:lv.sDark,cone=lamp?Math.cos(50*Math.PI/180):Math.cos(30*Math.PI/180);
    const dot=(dx*g.fx+dz*g.fz)/d;
    if(!blocked&&(d<1.05||(d<range&&dot>cone))){pc.see={room:g.room,x:P.x,z:P.z,node:n9nNear(g.room,pl.x,pl.z),t:now,d,dir:Math.abs(P.fx)>.3?Math.sign(P.fx):0};if(d<1.05)pc.touch=true;}}
  const X=N9N.exit;if(!pc.see&&g.seeing&&X&&X.from===g.room&&X.to!==g.room&&now-X.t<.8&&g.sub!=='crawl'){const w=n9nW(X.to,X.x,X.z);pc.see={room:X.to,x:w.x,z:w.z,node:n9nNear(X.to,X.x,X.z),t:now,d:99,dir:X.fx,exit:1};}   // it watched you go through
  // sounds since the last tick
  const thr=lv.thr-(g.listenGain||0);
  for(const s of N9N.sounds){if(s.t<=(g.lastHearT||-1))continue;const gl=n9nL(g.room,g.x,g.z);const [h,pen]=n9gHops(s.room,s.x,s.z,g.room,gl.x,gl.z,5,g);const eff=s.loud-3*h-pen;
    if(eff>=thr)pc.sounds.push({room:s.room,x:s.x,z:s.z,loud:eff,kind:s.kind,t:s.t,node:n9nNear(s.room,s.x,s.z)});}
  g.lastHearT=N9N.sounds.length?N9N.sounds[N9N.sounds.length-1].t:g.lastHearT;
  pc.sounds.sort((a,b)=>b.loud-a.loud);pc.sounds.length=Math.min(8,pc.sounds.length);
  // a lamp burning in this car or the next (the light under the doors, along the corridor)
  for(const id in N9N.lamps){const l=N9N.lamps[id];if(!(l.lit>0)||l.snuffed)continue;if(Math.abs(n9nCarIx(l.room)-n9nCarIx(g.room))<=1){pc.lamp={id,room:l.room,x:l.x,z:l.z,node:n9nNear(l.room,l.x,Math.max(1.2,l.z))};break;}}
  return pc;}
// ---------------------------------------------------------------- MEMORY
function n9gRemember(g,pc){const now=n9gNow();
  if(pc.see){if(!g.seeing&&now-g.lastSeenT>8&&!pc.see.exit)g.spotted=1;g.mem.seen={room:pc.see.room,x:pc.see.x,z:pc.see.z,node:pc.see.node,t:now,dir:pc.see.dir||0};g.lastSeenT=now;g.seeing=!pc.see.exit;g.chase=0;}else g.seeing=false;
  if(pc.sounds.length){const s=pc.sounds[0];const w=n9nW(s.room,s.x,s.z);g.mem.heard={room:s.room,x:w.x,z:w.z,node:s.node,t:now,loud:s.loud,kind:s.kind};g.lastSoundT=now;}
  if(pc.lamp&&(!g.lure||g.lure.id!==pc.lamp.id)&&!(N9N.lamps[pc.lamp.id].seenBy))g.lure=pc.lamp;}
const n9gConf=m=>m?Math.max(0,1-(n9gNow()-m.t)/60):0;
function n9gHabit(spotId,lv){const H=(typeof n9pSave==='function'?n9pSave().hab:null)||{};const h=H[spotId];if(!h||!lv.habit)return 0;return lv.habit*Math.min(h[0]||0,5)+lv.caughtW*Math.min(h[1]||0,5);}
// ---------------------------------------------------------------- DECISION (reads g, its memory and what it perceived; never you)
function n9gCandidates(g,lv,dist,distLK){const now=n9gNow();const m=g.mem.seen&&(!g.mem.heard||g.mem.seen.t>=g.mem.heard.t-3)?g.mem.seen:g.mem.heard;const conf=n9gConf(m);const L=[];
  const mCar=m?n9nCarIx(m.room):-1;
  for(const id in N9N.nodes){const n=N9N.nodes[id];if(!(n.k==='spot'||n.k==='cabin'||id===(m&&m.node)||(g.mem.heard&&id===g.mem.heard.node)))continue;const c=dist[id];if(c===undefined)continue;
    let s=0;const ck=g.checked[id];if(!ck||now-ck>90)s+=15;else s-=40;
    if(m&&id===m.node&&(!ck||ck<m.t))s+=40*conf;
    if(g.mem.heard&&id===g.mem.heard.node&&(!ck||ck<g.mem.heard.t))s+=30*n9gConf(g.mem.heard);
    if(m&&distLK&&distLK[id]!==undefined)s+=25*conf*Math.max(0,1-distLK[id]/2.5);else if(m&&n.room===m.room){const ml=n9nL(m.room,m.x,m.z);s+=25*conf*Math.max(0,1-Math.hypot(n.x-ml.x,n.z-ml.z)/8);}
    if(m&&mCar>=0)s-=10*Math.abs(n9nCarIx(n.room)-mCar)*conf;
    if(n.spot)s+=40*n9gHabit(n.spot,lv);
    if(lv.cabinFirst&&/^n9n_c[SF]/.test(n.room))s+=8;
    s-=2*c;L.push({id,s,c});}
  L.sort((a,b)=>b.s-a.s);return {L,conf};}
function n9gDecide(g,pc,dist,distLK){const lv=N9G.lvl,now=n9gNow();N9G.deciding=true;try{
  const U={};const seenAge=g.mem.seen?now-g.mem.seen.t:999,heardAge=g.mem.heard?now-g.mem.heard.t:999;
  U.HUNT=seenAge<5?100:heardAge<8?60*n9gConf(g.mem.heard):0;
  const tgt=seenAge<5?g.mem.seen:g.mem.heard;if(U.HUNT&&tgt&&n9nCar(tgt.room)===n9nCar(g.room))U.HUNT+=20;
  const cand=n9gCandidates(g,lv,dist,distLK);const best=cand.L[0];const unchecked=cand.L.filter(c=>!g.checked[c.id]).length;
  U.SEARCH=best?30+40*cand.conf+15*Math.min(1,unchecked/4)+10*(best.s>40?1:0)-0.5*best.c:0;
  const dark=!n9nLitAt(g.room,...Object.values(n9nL(g.room,g.x,g.z)));const atGap=N9N.nodes[g.node]&&N9N.nodes[g.node].k==='gap';
  U.LISTEN=(now-g.lastSoundT>10?25:5)+(dark?10:0)+(lv.listenAll&&atGap?15:0)+(g.act==='LISTEN'?-20:0);
  U.LURE=(g.tricks>=lv.tricks||now-g.trickT<45||!(g.mem.seen||g.mem.heard))?-99:20+10*(cand.conf>.2?1:0)-(now-g.trickT<45?20:0);
  U.POST=10+(g.act==='POST'?-10:0);
  if(g.lure&&now-g.lastSeenT>2)U.LAMP=95;
  // the softmax, drawn from the seeded generator
  const keys=Object.keys(U).filter(k=>U[k]>-50),T=lv.T;let mx=-1e9;for(const k of keys)mx=Math.max(mx,U[k]);let sum=0;const w=keys.map(k=>{const v=Math.exp((U[k]-mx)/T);sum+=v;return v;});
  let r=N9G.rng()*sum,pick=keys[keys.length-1];for(let i=0;i<keys.length;i++){r-=w[i];if(r<=0){pick=keys[i];break;}}
  if(U.HUNT>=100)pick='HUNT';   // it has you in its eyes: no dice
  N9G.stat.dec++;return {act:pick,U,best,cand};}finally{N9G.deciding=false;}}
// ---------------------------------------------------------------- setting a goal and walking to it
function n9gGoto(g,goal,speed){g.goal=goal;g.spd=speed;g.job=n9gJob('astar',g.node,goal);g.path=null;g.pi=0;g.sub='plan';}
function n9gStartAct(g,d){const now=n9gNow(),lv=N9G.lvl;g.act=d.act;g.actT=0;g.listenGain=0;N9G.stat.acts[d.act]=(N9G.stat.acts[d.act]||0)+1;
  n9gLog(d.act+' '+JSON.stringify(Object.fromEntries(Object.entries(d.U).map(([k,v])=>[k,Math.round(v)]))));
  if(d.act==='HUNT'){const m=now-(g.mem.seen?g.mem.seen.t:-999)<5?g.mem.seen:g.mem.heard;if(!m){g.need=true;return;}g.target=m;n9gGoto(g,m.node||n9nNear(m.room,...Object.values(n9nL(m.room,m.x,m.z))),N9G_SPD.run);return;}
  if(d.act==='SEARCH'){if(!d.best){g.need=true;return;}g.spot=d.best.id;n9gGoto(g,d.best.id,N9G_SPD.walk);return;}
  if(d.act==='LISTEN'){g.sub='listen';g.subT=3;g.listenGain=4;return;}
  if(d.act==='POST'){n9gGoto(g,'D.vR',N9G_SPD.walk);return;}
  if(d.act==='LAMP'){const l=g.lure;g.lamp=l;g.lure=null;N9N.lamps[l.id].seenBy=1;n9gLog('lured to '+l.id);n9gGoto(g,l.node,N9G_SPD.run);return;}
  if(d.act==='LURE'){n9gTrick(g);return;}}
// the tricks: choose one that fits what it knows
function n9gTrick(g){const lv=N9G.lvl,now=n9gNow();const m=(g.mem.seen&&g.mem.heard)?(g.mem.seen.t>g.mem.heard.t?g.mem.seen:g.mem.heard):(g.mem.seen||g.mem.heard);if(!m){g.need=true;return;}
  const kinds=[];const mc=n9nCarIx(m.room);
  if(n9nCar(m.room)==='n9n_sleeper')kinds.push('ajar');
  kinds.push('knock');kinds.push('vwait');const kind=kinds[Math.floor(N9G.rng()*kinds.length)];g.trick=kind;g.tricks++;g.trickT=now;N9G.stat.tricks[kind]=(N9G.stat.tricks[kind]||0)+1;n9gLog('trick '+kind);
  if(kind==='ajar'){const ids=Object.keys(N9N_CAB).filter(id=>!N9N.doors[id].open);const id=ids[Math.floor(N9G.rng()*ids.length)]||'C_S2';g.door=id;n9gGoto(g,'S.d'+id.slice(2),N9G_SPD.walk);return;}
  if(kind==='knock'){   // a door in a car away from where it last knew you were, then walk off the other way
    const cars=N9N.cars.filter((c,i)=>Math.abs(i-mc)>=1);const car=cars[Math.floor(N9G.rng()*cars.length)]||'n9n_third';const ds=Object.values(N9N.doors).filter(D=>D.room===car&&D.kind==='part'&&!D.locked);
    const D=ds[Math.floor(N9G.rng()*ds.length)];g.door=D?D.id:null;const node=D?n9nNear(car,D.x+(D.x<9?.9:-.9),1.95,['aisle','gap']):n9nNear(car,9,1.95);n9gGoto(g,node,N9G_SPD.walk);return;}
  // a silent wait in the vestibule between it and you
  const gaps=Object.values(N9N.nodes).filter(n=>n.k==='gap'&&Math.abs(n9nCarIx(n.room)-mc)<=1);const n=gaps[Math.floor(N9G.rng()*gaps.length)];n9gGoto(g,n?n.id:'S.vL',N9G_SPD.walk);}
// ---------------------------------------------------------------- THE TICK (4 Hz near you, 1 Hz when two cars away)
function n9gTick(){const g=N9G.g;if(!g)return;const t0=performance.now();const lv=N9G.lvl;N9G.stat.ticks++;N9G.stat.work=0;N9G.tickExp=0;const now=n9gNow();
  if(g.sub==='stagger'||g.sub==='hold'||g.sub==='drag'||g.sub==='reach')return n9gTickEnd(t0);
  const pc=n9gPerceive(g,lv);N9G.pc=pc;n9gRemember(g,pc);
  if(g.retreat>0)return n9gTickEnd(t0);
  if(g.spotted){g.spotted=0;N9G.onSpot&&N9G.onSpot(g);}
  // what interrupts a choice: you, in its eyes; a lamp lit; a new loud sound while it isn't hunting (it turns to it first)
  if(pc.see&&g.act!=='HUNT')g.need=true;
  if(g.lure&&g.act!=='LAMP'&&g.act!=='HUNT')g.need=true;
  if(g.act==='HUNT'&&pc.see){g.target=g.mem.seen;if(pc.see.room!==g.room&&g.goal!==pc.see.node&&g.sub!=='door'&&g.sub!=='bang'&&g.sub!=='crawl'){n9gLog('saw you go through: after you to '+pc.see.node);n9gGoto(g,pc.see.node,N9G_SPD.run);}}
  if(pc.sounds.length&&!pc.see&&g.act!=='HUNT'&&g.act!=='LAMP'&&g.sub!=='listen'&&pc.sounds[0].loud>=lv.thr+2){g.need=true;g.turnTo=pc.sounds[0];}
  g.actT+=now-(g.lastTick||now);g.lastTick=now;
  if(g.actT>3&&(g.act==='LISTEN'||g.act==='POST')&&g.sub!=='door'&&g.sub!=='bang')g.need=true;
  if(g.act==='SEARCH'&&g.actT>25)g.need=true;
  // a decision: Dijkstra from where it stands (capped, resumed), then the utilities
  if(g.need&&g.sub!=='door'&&g.sub!=='bang'&&g.sub!=='check'){
    if(!g.dij||g.dij.from!==g.node)g.dij=n9gJob('dij',g.node,null);
    const mk=g.mem.seen&&(!g.mem.heard||g.mem.seen.t>=g.mem.heard.t-3)?g.mem.seen:g.mem.heard;
    if(mk&&mk.node&&(!g.dij2||g.dij2.from!==mk.node))g.dij2=n9gJob('dij',mk.node,null);if(!mk)g.dij2=null;
    n9gStep(g.dij,g,Math.max(0,N9G_CAP-N9G.tickExp));if(g.dij2&&!g.dij2.done)n9gStep(g.dij2,g,Math.max(0,N9G_CAP-N9G.tickExp));
    if((g.dij.done&&(!g.dij2||g.dij2.done))||now-g.dij.t0>3){const d=n9gDecide(g,pc,g.dij.gs,g.dij2?g.dij2.gs:null);g.dij=null;g.dij2=null;g.need=false;
      if(g.turnTo&&d.act!=='HUNT'&&d.act!=='LAMP'){const s=g.turnTo;g.turnTo=null;const w=n9nW(s.room,s.x,s.z);if(s.room===g.room){const dx=w.x-g.x,dz=w.z-g.z,l=Math.hypot(dx,dz)||1;g.fx=dx/l;g.fz=dz/l;}
        g.act='LISTEN';g.sub='listen';g.subT=.9;g.listenGain=4;N9G.stat.acts.TURN=(N9G.stat.acts.TURN||0)+1;g.need=true;g.actT=2.2;return n9gTickEnd(t0);}   /* it turns its head to the sound before it moves */
      g.turnTo=null;n9gStartAct(g,d);}}
  // the paths: A* steps within the cap
  if(g.sub==='plan'&&g.job){n9gStep(g.job,g,Math.max(0,N9G_CAP-N9G.tickExp));if(g.job.done||now-g.job.t0>3){g.path=n9gPathTo(g.job,g.job.done&&g.job.closed[g.goal]?g.goal:g.job.best);g.pi=0;g.job=null;g.sub='move';}}
  return n9gTickEnd(t0);}
function n9gTickEnd(t0){const ms=performance.now()-t0;const S2=N9G.stat;S2.ms+=ms;S2.maxMs=Math.max(S2.maxMs,ms);S2.maxWork=Math.max(S2.maxWork,S2.work);S2.maxExp=Math.max(S2.maxExp||0,N9G.tickExp);}
// ---------------------------------------------------------------- each frame: moving, doors, checks, the animation, what you hear
function n9gFace(g,dx,dz){const l=Math.hypot(dx,dz);if(l<1e-4)return;g.fx=dx/l;g.fz=dz/l;g.dir=dirOf(dx,dz*1.4);}
function n9gTo(g,wx,wz,spd,dt){const dx=wx-g.x,dz=wz-g.z,d=Math.hypot(dx,dz);if(d<.05)return true;const st=Math.min(d,spd*dt);g.x+=dx/d*st;g.z+=dz/d*st;n9gFace(g,dx,dz);g.moving=spd;return d<=st+.001;}
function n9gArrive(g){const now=n9gNow(),id=g.node,n=N9N.nodes[id];g.path=[];
  if(g.act==='HUNT'&&!g.seeing&&n.k!=='spot'&&g.mem.seen&&g.mem.seen.dir&&now-g.mem.seen.t<8&&(g.chase||0)<3){const nb=n9gAhead(id,g.mem.seen.dir);if(nb){g.chase=(g.chase||0)+1;n9gLog('follows your heading to '+nb);n9gGoto(g,nb,N9G_SPD.run);return;}}
  if(g.act==='SEARCH'||(g.act==='HUNT'&&!g.seeing)){if(n.k==='spot'){g.sub='check';g.subT=1.9;g.spot=n.spot;g.clip='reach';g.ft=0;const s=N9N.spots[n.spot];n9gFaceSpot(g,s);return;}
    if(n.k==='cabin'){g.sub='look';g.subT=1.4;g.checked[id]=now;return;}
    g.checked[id]=now;g.need=true;return;}
  if(g.act==='LAMP'&&g.lamp){g.sub='snuff';g.subT=2.6;return;}
  if(g.act==='LURE'){if(g.trick==='ajar'){const D=N9N.doors[g.door];if(D&&!D.open){D.open=true;D.ajar=1;n9gHeard(g,'ajar');}
      const far=n9nNear('n9n_sleeper',D&&D.x<9?D.x+3.4:D?D.x-3.4:8,1.95,['aisle']);g.trick='ajar-wait';n9gGoto(g,far,N9G_SPD.walk);return;}
    if(g.trick==='ajar-wait'||g.trick==='vwait'){g.sub='wait';g.subT=g.trick==='vwait'?15:6;g.listenGain=4;g.quiet=1;return;}
    if(g.trick==='knock'){g.sub='knock';g.subT=1.6;g.clip='reach';g.ft=0;return;}
    if(g.trick==='knock-off'){g.need=true;return;}}
  if(g.act==='POST'){g.sub='wait';g.subT=3;return;}
  g.need=true;}
// the next node along the train in a direction (-1 west, 1 east), by the train's own length (car index x 20 + x along the car)
const n9gTX=id=>{const n=N9N.nodes[id];const c=/^n9n_c[SF]/.test(n.room)?N9N.doors['C_'+n.room.slice(5)].x:n.x;return n9nCarIx(n.room)*20+c;};
function n9gAhead(id,dir){let best=null,bv=0;for(const e of N9N.adj[id]){const B=N9N.nodes[e.to];if(B.k==='spot'||B.k==='cabin')continue;const dv=(n9gTX(e.to)-n9gTX(id))*dir;if(dv>.5&&(!best||dv<bv)){best=e.to;bv=dv;}}return best;}
function n9gFaceSpot(g,s){const w=n9nW(s.room,s.x,s.z-.5);n9gFace(g,w.x-g.x,w.z-g.z);}
// crossing an edge: a door on it, or a change of room
function n9gEdge(g,a,b){const e=N9N.adj[a].find(q=>q.to===b);const D=e&&e.door&&N9N.doors[e.door];
  if(D&&D.locked){g.path=[];g.need=true;return false;}
  if(D&&D.bolted){if(g.act==='HUNT'||g.act==='LAMP'){if(g.sub!=='bang'){g.sub='bang';g.subT=0;g.bang=0;g.door=D.id;n9gLog('bangs on '+D.id);}return false;}
    g.marks[D.id]=1;g.path=[];g.need=true;n9gLog('marks '+D.id+' bolted');return false;}
  if(D&&!D.open){if(g.sub!=='door'){g.sub='door';g.subT=D.kind==='cabin'?1.5:3;g.door=D.id;g.clip='reach';g.ft=0;}return false;}
  return true;}
function n9gCross(g,a,b){const A=N9N.nodes[a],B=N9N.nodes[b];if(A.room===B.room)return;
  const e=N9N.adj[a].find(q=>q.to===b);const D=e&&e.door&&N9N.doors[e.door];if(D&&D.kind==='cabin'){D.open=true;D.t=2.2;}
  g.room=B.room;let w;
  if(B.k==='cabin')w=n9nW(B.room,2.0,1.78);                       // in through the cabin's own door, at the front of the cabin
  else if(A.k==='cabin')w=n9nW(B.room,B.x,.6);                    // out of a cabin, into the corridor from its doorway
  else w=n9nW(B.room,B.x<9?.3:17.7,B.z);                          // across a gangway
  g.x=w.x;g.z=w.z;n9gHeard(g,'door');}
N9G.frame=function(dt){const g=N9G.g;if(!g||!N9N.on)return;const now=n9gNow();g.moving=0;g.ft+=dt;
  if(g.grace>0)g.grace-=dt;
  // the counters' push and the retreat
  if(g.sub==='stagger'){g.subT-=dt;const k=Math.min(1,dt*3.2);if(g.push){g.x+=g.push[0]*k;g.z+=g.push[1]*k;g.push[0]*=1-k;g.push[1]*=1-k;n9gClamp(g);}g.clip='stagger';
    if(g.subT<=0){g.sub='retreat-go';g.clip='walk';n9gRetreatGoal(g);}n9gCues(g,dt);return;}
  if(g.retreat>0){g.retreat-=dt;if(g.retreat<=0){g.retreat=0;n9gLog('recovers');const c=g.counterAt;if(c){g.mem.seen=null;g.mem.heard={room:c.room,x:c.x,z:c.z,node:c.node,t:now,loud:9,kind:'counter'};}g.need=true;g.sub='wait';g.subT=.5;g.act='SEARCH';}}
  if(g.sub==='hold'||g.sub==='drag'){n9gCues(g,dt);return;}   // n9night.js drives the catch
  if(g.sub==='reach'){g.subT-=dt;g.clip='reach';if(!g.reached&&g.ft>.26){g.reached=1;N9G.onReach&&N9G.onReach(g);}if(g.subT<=0&&g.sub==='reach'){g.sub='move';g.need=true;}n9gCues(g,dt);return;}
  // the catch: it is on you and you are not hidden
  if(g.room===S.room&&!N9N.hid&&g.grace<=0&&g.retreat<=0&&(g.act==='HUNT'||g.seeing)&&S.mode==='play'&&Math.hypot(P.x-g.x,P.z-g.z)<.85){g.sub='reach';g.subT=.6;g.ft=0;g.reached=0;g.clip='reach';n9gFace(g,P.x-g.x,P.z-g.z);n9gCues(g,dt);return;}
  if(g.sub==='crawl'){g.subT-=dt;if(Math.floor(g.subT/1.3)!==Math.floor((g.subT+dt)/1.3))n9gHeard(g,'crawl');
    // the crawl clip: seen going in on all fours, away from you into the hatch (its first 0.9 s), then nothing while it is in the
    // crawlway, then seen coming out toward you on all fours from the back of the wardrobe (its last 0.9 s)
    const c=g.crawl;if(c){if(g.subT>3.3){g.crawlVis=1;g.clip='crawl';g.dir='N';g.z-=.32*dt;}
      else if(g.subT>.9)g.crawlVis=0;
      else{if(!g.crawlOut){g.crawlOut=1;const B=N9N.nodes[c.to];g.room=B.room;const w=n9nW(B.room,B.x,B.z-.15);g.x=w.x;g.z=w.z;g.ft=0;}g.crawlVis=1;g.clip='crawl';g.dir='S';g.z+=.3*dt;}}
    if(g.subT<=0){const c=g.crawl,B=N9N.nodes[c.to];g.room=B.room;const w=n9nW(B.room,B.x,B.z+.15);g.x=w.x;g.z=w.z;g.node=c.to;g.pi++;g.sub='move';g.crawl=null;g.crawlVis=0;g.crawlOut=0;g.clip='idle';n9gSvcSpot(g,c.to);if(g.pi>=g.path.length)n9gArrive(g);}
    return;}
  if(g.sub==='door'||g.sub==='knock'){g.subT-=dt;g.clip=g.ft<.42?'reach':'idle';
    if(g.sub==='knock'&&Math.floor((1.6-g.subT)/.45)!==Math.floor((1.6-g.subT-dt)/.45)&&g.subT>.2){n9gHeard(g,'knock');}
    if(g.subT<=0){if(g.sub==='door'){const D=N9N.doors[g.door];if(D&&!D.bolted&&!D.locked){D.open=true;if(D.kind==='cabin')D.t=2.2;else n9nDoorRect(D);n9gHeard(g,'door');}g.sub='move';}
      else{g.trick='knock-off';const far=n9nNear(g.room,n9nL(g.room,g.x,g.z).x<9?16.5:1.5,1.95,['aisle','gap']);n9gGoto(g,far,N9G_SPD.walk);}}
    n9gCues(g,dt);return;}
  if(g.sub==='bang'){const D=N9N.doors[g.door];g.clip=g.ft%1.2<.45?'reach':'idle';g.subT+=dt;g.bang-=dt;if(g.bang<=0&&D){g.bang=1.2;g.ft=0;n9gHeard(g,'bang');}
    if(!D||!D.bolted){g.sub='move';}else if(g.subT>=N9G.lvl.force){D.bolted=false;D.broken=true;D.open=true;if(D.kind==='cabin')D.t=2.2;else n9nDoorRect(D);n9gHeard(g,'break');n9gLog('forces '+D.id);g.sub='move';}
    else if(g.act!=='HUNT'&&g.act!=='LAMP'){g.marks[D.id]=1;g.sub='move';g.path=[];g.need=true;}
    n9gCues(g,dt);return;}
  if(g.sub==='check'){g.subT-=dt;g.clip=g.ft<.42?'reach':'idle';const s=N9N.spots[g.spot];
    if(s&&g.subT<1.2&&!s.checkedNow){s.checkedNow=1;if(s.kind==='berth'){s.shut=0;s.t=N9N.t;}else s.open=1;SFX.thud(n9gPan(g),.12);
      if(N9N.hid&&N9N.hid.id===s.id){N9G.onFound&&N9G.onFound(g,s);return;}}
    if(g.subT<=0){if(s){s.checkedNow=0;if(s.kind!=='berth')s.open=0;}g.checked[g.node]=now;g.sub='wait';g.subT=0;g.need=true;}
    n9gCues(g,dt);return;}
  if(g.sub==='look'||g.sub==='listen'||g.sub==='wait'||g.sub==='snuff'){g.subT-=dt;g.clip=g.sub==='listen'||g.sub==='wait'&&g.quiet?'listen':g.sub==='snuff'&&g.subT<.8?'reach':g.sub==='snuff'?'listen':'idle';
    if(g.sub==='look'&&Math.floor(g.subT*1.5)!==Math.floor((g.subT+dt)*1.5)){g.fx=-g.fx;g.dir=dirOf(g.fx,g.fz);}
    if(g.sub==='snuff'&&g.subT<.6&&g.lamp){const l=N9N.lamps[g.lamp.id];if(l){if(l.lit>0){l.lit=0;n9gHeard(g,'snuff');n9gLog('snuffs '+g.lamp.id);}g.mem.seen=null;g.mem.heard={room:l.room,x:n9nR(l.room).ox+l.x,z:n9nR(l.room).oz+1.3,node:g.lamp.node,t:now,loud:8,kind:'lamp'};}g.lamp=null;}
    if(g.subT<=0){g.quiet=0;g.listenGain=0;g.sub='move';g.need=true;}n9gCues(g,dt);return;}
  if(g.sub==='retreat-go'){if(!g.path||g.pi>=g.path.length){g.clip='idle';n9gCues(g,dt);return;}}
  // walking the path (or straight at you when it sees you in the same room)
  if(g.act==='HUNT'&&g.seeing&&N9G.pc&&N9G.pc.see&&N9G.pc.see.room===g.room&&g.sub!=='plan'){const s=N9G.pc.see;const gl=n9nL(g.room,g.x,g.z),sl=n9nL(g.room,s.x,s.z);
    let clear=true;for(const id in N9N.doors){const D=N9N.doors[id];if(D.room===g.room&&D.kind==='part'&&!D.open&&(D.x-gl.x)*(D.x-sl.x)<0)clear=false;}
    if(clear){n9gTo(g,s.x,s.z,N9G_SPD.run,dt);g.node=n9nNear(g.room,gl.x,gl.z)||g.node;g.clip='run';n9gTrail(g,dt);n9gCues(g,dt);return;}}
  if(g.sub==='move'&&g.path&&g.path.length){if(g.pi>=g.path.length){n9gArrive(g);n9gCues(g,dt);return;}
    const id=g.path[g.pi];const n=N9N.nodes[id];
    if(n.room!==g.room){const prev=g.path[g.pi-1]||g.node;const e=N9N.adj[prev]&&N9N.adj[prev].find(q=>q.to===id);
      if(e&&e.door==='SVC'){g.sub='crawl';g.subT=4.2;g.crawl={from:prev,to:id};g.clip='crawl';g.dir='N';g.ft=0;g.crawlVis=1;g.crawlOut=0;n9gLog('crawls '+prev+' > '+id);n9gSvcSpot(g,prev);n9gCues(g,dt);return;}
      if(n9gEdge(g,prev,id)){n9gCross(g,prev,id);}else{n9gCues(g,dt);return;}}
    else if(g.pi>0){const prev=g.path[g.pi-1];const e=N9N.adj[prev]&&N9N.adj[prev].find(q=>q.to===id);if(e&&e.door&&N9N.doors[e.door].kind==='part'){const D=N9N.doors[e.door];const gl=n9nL(g.room,g.x,g.z);
        if((D.x-gl.x)*(D.x-n.x)<0&&Math.abs(gl.x-D.x)<.75&&!n9gEdge(g,prev,id)){n9gCues(g,dt);return;}}}
    const w=n9nW(n.room,n.x,n.z);const spd=(g.spd||N9G_SPD.walk)*(g.retreat>0?1:1);
    if(n9gTo(g,w.x,w.z,spd,dt)){g.node=id;g.pi++;if(g.pi>=g.path.length)n9gArrive(g);}
    g.clip=g.moving>2?'run':'walk';n9gTrail(g,dt);n9gCues(g,dt);return;}
  if(g.sub==='move'&&(!g.path||!g.path.length)&&!g.job)g.need=true;
  g.clip='idle';n9gCues(g,dt);};
// through a hiding place's back: the press or wardrobe swings open, and anyone hidden in it is found
function n9gSvcSpot(g,id){const n=N9N.nodes[id];const s=n&&n.spot&&N9N.spots[n.spot];if(!s)return;s.open=1;setTimeout(()=>{if(s.open&&!(N9N.hid&&N9N.hid.id===s.id))s.open=0;},1400);SFX.thud(n9gPan(g),.15*n9gNearYou(g));
  if(N9N.hid&&N9N.hid.id===s.id)N9G.onFound&&N9G.onFound(g,s);}
function n9gClamp(g){const R=n9nR(g.room);g.x=clamp(g.x,R.ox+.3,R.ox+R.w-.3);g.z=clamp(g.z,R.oz+.9,R.oz+R.d-.35);}
function n9gRetreatGoal(g){const R=n9nR(g.room),gl=n9nL(g.room,g.x,g.z),c=g.counterAt;const cl=c?n9nL(c.room,c.x,c.z):gl;
  // toward the couplings away from where it was hurt: the far vestibule of this car (a cabin: out to the corridor and on)
  let goal;if(/^n9n_c[SF]/.test(g.room))goal=cl.x<9?'S.vR':'S.vL';else goal=n9nNear(g.room,cl.x<gl.x?17.25:.75,1.95,['gap']);
  g.job=n9gJob('astar',g.node,goal);n9gStep(g.job,g,N9G_CAP);g.path=n9gPathTo(g.job,g.job.done?goal:g.job.best);g.job=null;g.pi=0;g.spd=N9G_SPD.walk*1.3;g.sub='move';g.act='RETREAT';}
// after the first catch it lets you go ("it wants you to run"): no stagger, it backs off down the car into the dark for a while
// (a retreat toward the far vestibule, away from you), and only then searches again from where it let you go
N9G.letGo=function(secs){const g=N9G.g;if(!g)return false;const l=n9nL(g.room,P.x,P.z);g.sub='move';g.job=null;g.path=[];
  g.retreat=secs;g.grace=Math.max(g.grace,secs+1);g.counterAt={room:g.room,x:P.x,z:P.z,node:n9nNear(g.room,l.x,Math.max(1.2,l.z))};
  n9gRetreatGoal(g);g.spd=N9G_SPD.walk;g.clip='walk';n9gLog('lets you go');return true;};
// a counter: the steam, the whistle. It staggers (pushed back from the source), then goes off toward the couplings for a while,
// and afterwards searches from the place it was hurt: its memory is kept, its last-known point is reset there
N9G.stagger=function(room,lx,lz,secs,push,why){const g=N9G.g;if(!g)return false;const w=n9nW(room,lx,lz);
  if(g.room!==room&&!(n9nCar(g.room)===n9nCar(room)&&/^n9n_c/.test(g.room)))return false;
  const dx=g.x-w.x,dz=g.z-w.z,d=Math.hypot(dx,dz)||1;if(d>(push>2.5?9:3.4))return false;
  g.sub='stagger';g.subT=.64;g.clip='stagger';g.ft=0;g.push=[dx/d*push,dz/d*push*.2];g.retreat=secs;g.path=[];g.job=null;g.act='RETREAT';g.grace=Math.max(g.grace,2);
  g.counterAt={room,x:w.x,z:w.z,node:n9nNear(room,lx,Math.max(1.2,lz))};N9G.stat.acts['COUNTER_'+why]=(N9G.stat.acts['COUNTER_'+why]||0)+1;n9gLog('staggered by '+why);return true;};
// ---------------------------------------------------------------- what you hear of it, and its own blood on the floor
const n9gPan=g=>clamp((g.x-P.x)/8,-1,1);
const n9Cap=(t,p)=>{try{if(typeof cap7Show==='function'&&typeof SET7!=='undefined'&&SET7.captions)cap7Show(t,p||0);}catch(e){}};   // the game's captions, in the train's own words
function n9gNearYou(g){if(g.room===S.room)return 1;if(n9nCar(g.room)===n9nCar(S.room))return .5;const a=n9nCarIx(g.room),b=n9nCarIx(S.room);return Math.abs(a-b)===1?.3:0;}
function n9gHeard(g,what){const k=n9gNearYou(g);if(!k)return;const p=n9gPan(g);
  if(what==='door'||what==='ajar'){SFX.thud(p,(what==='ajar'?.14:.32)*k);if(what==='door'&&k>=.5)n9Cap('A door opens',p);}else if(what==='knock'){SFX.thud(p,.45*k);if(k>=.3)n9Cap('Knocking',p);}else if(what==='snuff')SFX.thud(p,.2*k);else if(what==='bang'){SFX.bang&&k>.4?SFX.bang():SFX.thud(p,.6*k);if(k>=1)cam.shake=Math.max(cam.shake,.25);n9Cap('Something beats on the bolted door',p);}else if(what==='break'){SFX.crash&&SFX.crash();cam.shake=Math.max(cam.shake,.5);n9Cap('The bolt tears out of the frame',p);}else if(what==='crawl'){if(k>=.5){SFX.scrape&&SFX.scrape();n9Cap('Something scrapes inside the wall',p);}}}
function n9gCues(g,dt){const k=n9gNearYou(g);if(!k||S.mode==='dead')return;const p=n9gPan(g);const d=g.room===S.room?Math.hypot(P.x-g.x,P.z-g.z):99;
  if(g.moving&&!g.quiet){g.stepT-=dt;if(g.stepT<=0){g.stepT=g.moving>2?.3:.58;if(k>=1&&d<14)SFX.step(false);else if(k>=.3)SFX.thud(p,.05*k);}}
  g.cueT-=dt;if(g.cueT<=0){g.cueT=2.6+N9G.rng()*2.4;if(d<6&&!g.quiet)SFX.breath(p);else if(k>=.5&&N9G.rng()<.25&&!g.quiet)SFX.scrape&&SFX.scrape();}
  if(d<5){g.heartT-=dt;if(g.heartT<=0){g.heartT=.55+d*.09;SFX.heart(.25+.1*(5-d)/5);}}}
function n9gTrail(g,dt){g.dripT-=dt;if(g.dripT>0)return;g.dripT=1.1+N9G.rng()*.9;if(!(typeof window.GORE_TONED==='undefined'||!window.GORE_TONED))return;   /* Toned: no drips */
  try{if(typeof goreChildNear==='function'&&goreChildNear(g.x,g.z,12))return;goreDecal(g.x+(N9G.rng()-.5)*.2,g.z+.04,.045+N9G.rng()*.03);}catch(e){}}
// ---------------------------------------------------------------- the picture: the locked sheet, in the depth sort, under the light map
const N9G_FPS={idle:3,walk:9,run:14.1,listen:5,reach:12,drag:8,hold:5,stagger:12.5,crawl:9};
if(SPR.n9n_ghoul&&SPR.n9n_ghoul.clips&&!SPR.n9n_ghoul.clips.crawl)SPR.n9n_ghoul.clips.crawl={N:[32,6],S:[33,6],W:[33,6],E:[33,6]};   // the crawl, added after the lock (rows 32-33; it is only seen going away or coming toward you)
function n9gFrame(g){const c=g.clip,n=SPR.n9n_ghoul.clips[c][g.dir||'S'][1],f=N9G_FPS[c]||8,t=g.ft;
  if(c==='walk'||c==='run'){const sp=c==='walk'?Math.max(.6,(g.moving||N9G_SPD.walk)/N9G_SPD.walk):1;return 1+Math.floor(t*f*sp)%8;}
  if(c==='idle'){const i=Math.floor(t*f);const loop=Math.floor(i/4);return (i%4===3&&loop%3!==0)?0:i%4;}   // the twitch only one loop in three
  if(c==='reach'||c==='stagger')return Math.min(n-1,Math.floor(t*f));
  return Math.floor(t*f)%n;}
{const _ld=lifeDrawables;lifeDrawables=function(D,t){_ld.apply(this,arguments);const g=N9G.g;if(!g||!n9nHere()||g.room!==S.room)return;
  if(g.sub==='crawl'&&!g.crawlVis||g.n9own)return;D.push({z:g.z,mind:1,draw(){if(!IMG[SPR.n9n_ghoul.src])return;g._fr=[g.clip,g.dir,n9gFrame(g)];drawSpr('n9n_ghoul',sx(g.x),sz(g.z),g.clip,g.dir,g._fr[2]);if(N9G.dbgDraw)N9G.dbgDraw(g);}});};}
// ---------------------------------------------------------------- the clock: the tick rate, and the per-frame step
{const _u=update;update=function(dt){_u.apply(this,arguments);const g=N9G.g;if(!g||!N9N.on)return;if(S.mode!=='play'&&S.mode!=='scare'&&S.mode!=='trans')return;
  try{N9G.frame(dt);N9G.tickT-=dt;if(N9G.tickT<=0){const far=Math.abs(n9nCarIx(g.room)-n9nCarIx(S.room))>=2;N9G.tickT=far?1:.25;n9gTick();}}catch(e){console.warn('n9g',e);}};}
// ---------------------------------------------------------------- the fairness trap (dev builds with ?n9debug): a read of your place while it decides is counted
if(/[?&]n9debug/.test(location.search)){try{for(const k of ['x','z']){let v=P[k];Object.defineProperty(P,k,{configurable:true,enumerable:true,get(){if(N9G.deciding){N9G.cheat++;console.warn('n9g cheat: read P.'+k);}return v;},set(n){v=n;}});}
  const hidV={v:null};Object.defineProperty(N9N,'hid',{configurable:true,enumerable:true,get(){if(N9G.deciding){N9G.cheat++;console.warn('n9g cheat: read hid');}return hidV.v;},set(n){hidV.v=n;}});
  N9G.trapped=1;}catch(e){console.warn('n9 trap',e);}}
window.__n9g=N9G;
