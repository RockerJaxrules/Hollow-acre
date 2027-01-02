/* ================= the new story's spine, behind ?v3=1 (docs/STORY_V2.md §3; docs/V3_BUILD.md). The first evening, from New game to the
   first morning, then the road home and chapter two's promises.
   ST3_BEATS is the story as a list: each beat has the step it belongs to, one goal (a line and a place), a stage (who stands where, which is
   also how a save picks it up again) and what ends it. Only one beat runs at a time; it is kept in S.v3.story with a few flags, and saved
   the moment it changes, so any point can be closed and gone on with.
   st3Is(step) / st3Done(step)   at a step, or past it: funeral, wake, home, lesson, kindling, will, night1, day2, road, ch2
   notices: newgame, step {id}, scene {id,phase}, dusk, night, dawn {day}
   Places come from v3At(id,mark); until the valley has a mark, a spot beside the place's own point. Scenes come from cut3Play; until it has
   one, the same words in the talk box (talk3.js). With the switch on, the old opening, quests, tips, leads and story events never run. ================= */
const ST3_STEPS=['funeral','wake','home','lesson','kindling','will','night1','day2','road','ch2'];
const ST3={cast:{},only:false,b:null,t:0,begun:false,busy:false,hush:0,props:[],crows:[],skip:false,cut:{},near:{}};
function st3S(){const s=v3S();if(!s.story||typeof s.story!=='object')s.story={v:1,step:'',beat:'',f:{},odd:[],kept:{},tools:{}};return s.story;}
const st3Has=()=>V3.on&&!!(S.v3&&S.v3.story&&S.v3.story.step);
function st3Is(step){return st3Has()&&S.v3.story.step===step;}
function st3Done(step){return st3Has()&&ST3_STEPS.indexOf(S.v3.story.step)>ST3_STEPS.indexOf(step)&&ST3_STEPS.indexOf(step)>=0;}

// ---- where things are. A mark from the valley wins; else a spot beside the place (dx,dz paces from its point)
function st3At(id,mark,dx,dz){const m=mark&&PLACE_MARKS[id]&&PLACE_MARKS[id][mark];if(m)return {x:m[0],z:m[1]};const p=v3At(id)||{x:0,z:0};return {x:p.x+(dx||0),z:p.z+(dz||0)};}
const st3Out=x=>x<ROOMS.cabin.ox-40;   // out of doors (the rooms stand past the rim of whichever valley it is)
const st3Mark=(id,mark)=>!!(PLACE_MARKS[id]&&PLACE_MARKS[id][mark]);
const ST3_P={
  grave:()=>st3At('churchyard','grave',0,0),start:()=>st3Mark('churchyard','start')?st3At('churchyard','start'):st3At('churchyard','gate',0,8.5),
  store:()=>st3Mark('coyle_store','door')?st3At('coyle_store','door'):{x:PLACES.coyle_store[0],z:PLACES.coyle_store[1]},
  door:()=>st3Mark('farmhouse','door')?st3At('farmhouse','door'):{x:doorPos.x,z:doorPos.z},
  porch:()=>st3Mark('farmhouse','porch')?st3At('farmhouse','porch'):{x:doorPos.x+1.5,z:doorPos.z+1.5},
  window:()=>st3Mark('farmhouse','window')?st3At('farmhouse','window'):{x:doorPos.x+2.3,z:doorPos.z+.5},
  lane:()=>st3At('farm_lane','gate',0,0),sign:()=>st3At('farm_lane','sign',-2,2.4),
  truck:()=>st3At('farm_yard','truck',-6.5,3.6),shed:()=>st3At('farm_yard','shed',11.5,-1.6),stump:()=>st3At('farm_yard','stump',8.6,1.2),
  well:()=>{const L=[['farm_yard','well_stand'],['farm_field','pump_stand']].filter(q=>st3Mark(q[0],q[1])).map(q=>Object.assign(st3At(q[0],q[1]),{pump:q[0]==='farm_field'}));return L.sort((a,b)=>Math.hypot(a.x-P.x,a.z-P.z)-Math.hypot(b.x-P.x,b.z-P.z))[0]||{x:wellPos.x,z:wellPos.z+.6};},post:()=>st3At('the_acre','post',0,0),
  car:()=>st3At('farm_lane','car',5,1.5),agnes:()=>st3Mark('agnes_house','porch')?st3At('agnes_house','porch'):st3At('agnes_house','door',0,1)};

// ---- the people of a scene: they stand where they're put, or walk a way and stop. ST3.only: nobody else is about
function st3Put(id,x,z,dir,o){const n=npcById(id);if(!n)return null;const c=ST3.cast[id]=Object.assign({x,z,dir:dir||'S',go:null,sp:2.4},o||{});n.x=x;n.z=z;n.dir=c.dir;n.vis=true;n.loc='v3';n.route=null;return c;}
const st3InRoom=x=>{const R=ROOMS[S.room];return !!R&&x>R.ox-1&&x<R.ox+R.w+1;};
// (o.road: down to the store by the gate and the middle of the road, st3Road)
function st3Walk(id,tx,tz,o){const c=ST3.cast[id];if(!c)return;let r=null;try{if(!S.room)r=o&&o.road&&st3Road(c.x,c.z,tx,tz)||routeTo(c.x,c.z,tx,tz);else if(typeof wk3Floor==='function'&&ROOMS[S.room]&&st3InRoom(c.x))r=wk3Floor(S.room,c.x,c.z,tx,tz);}catch(e){}c.go=(r&&r.length?r.map(p=>[p[0],p[1]]):[]).concat([[tx,tz]]);Object.assign(c,o||{});}
function st3Off(id){delete ST3.cast[id];const n=npcById(id);if(n){n.loc=ST3.only?'v3off':null;n.vis=!ST3.only;n.route=null;n.target=null;}}
function st3Clear(only){const T=ST3.truck,go=T&&T.st==='board'&&S.day<2;for(const id of Object.keys(ST3.cast))if(!(go&&ST3.cast[id].board))st3Off(id);ST3.only=!!only;for(const n of npcs){if(ST3.cast[n.def.id])continue;if(only){n.loc='v3off';n.vis=false;n.route=null;}else if(n.loc==='v3off'||n.loc==='v3'){n.loc=null;n.vis=true;n.target=null;}}}
// nobody walks faster than their drawn legs can step (people3.js): their feet would slip
const st3Pace=(id,sp,d)=>typeof pe3Top==='function'?Math.min(sp,pe3Top(id,d)||sp):sp;
function st3CastTick(dt){for(const id of Object.keys(ST3.cast)){const c=ST3.cast[id],n=npcById(id);if(!n)continue;const pd=Math.hypot(P.x-c.x,P.z-c.z);let clip='idle';
    if(c.go&&c.late>0)c.late-=dt;
    else if(c.go){if(c.heel&&c.heel(c)){c.dir=dirOf(P.x-c.x,P.z-c.z);}
      else{let step=st3Pace(id,c.sp,c.go.length?dirOf(c.go[0][0]-c.x,c.go[0][1]-c.z):c.dir)*dt,moved=0;while(step>0&&c.go.length){const [tx,tz]=c.go[0],dx=tx-c.x,dz=tz-c.z,d=Math.hypot(dx,dz);if(d<=step){c.x=tx;c.z=tz;c.go.shift();step-=d;moved+=d;}else{c.x+=dx/d*step;c.z+=dz/d*step;c.dir=dirOf(dx,dz);moved+=step;step=0;}}
        try{npcStride(n,moved);}catch(e){}clip='walk';if(!c.go.length){c.go=null;if(c.face)c.dir=c.face;const f=c.then;c.then=null;if(f)f(c);if(!ST3.cast[id])continue;}}
      if(c.door)c.al=clamp(Math.hypot(c.x-c.door.x,c.z-c.door.z)/.5,0,1);}
    else if(c.trail){const L=ST3.cast[c.trail],T=L&&L.tr;if(T&&T.length){const q=T[0],dx=q[0]-c.x,dz=q[1]-c.z,d=Math.hypot(dx,dz);if(d>.08){const st=Math.min(d,st3Pace(id,c.sp*1.25,dirOf(dx,dz))*dt);c.x+=dx/d*st;c.z+=dz/d*st;c.dir=dirOf(dx,dz);try{npcStride(n,st);}catch(e){}clip='walk';}}}
    if(c.tr){const l=c.tr[c.tr.length-1];if(!l||Math.hypot(l[0]-c.x,l[1]-c.z)>.25){c.tr.push([c.x,c.z]);if(c.tr.length>6)c.tr.shift();}}
    c.d=(c.d||0)+Math.hypot(c.x-n.x,c.z-n.z);c.clip=clip;n.x=c.x;n.z=c.z;n.vis=true;n.loc='v3';n.route=null;n.def.path=[[c.x,c.z]];n.wait=1;n.clip=clip;n.dir=clip==='idle'&&!c.fix&&!c.go&&pd<2.2?dirOf(P.x-c.x,P.z-c.z):c.dir;
    if(c.away&&!c.go&&!onScreen(c.x,c.z,70))st3Off(id);}}

// ---- the scenes and play are one place: what stands in a scene is what stands in the yard, and whoever is walking when it starts is still walking in it
function st3Fit(id){if(typeof CUT3==='undefined')return;const S0=CUT3.scenes,H=S0.hoe_seed_water,W=S0.the_will;
  if(id==='hoe_seed_water'&&H&&!H.st3&&typeof cut3TruckFx!=='undefined'){H.st3=1;const F=cut3TruckFx;F.draw=(g,X,Y)=>{const C=CUT3.cur,k=C&&C.trk;st3TruckDraw(g,X,Y,k?C.t-k>1.25?{in:{pip:1}}:{brd:{pip:Math.max(.001,C.t-k)}}:{});};
    // Everett climbs in at the door on our side, where you can see him do it
    const i=H.beats.findIndex(b=>b.gone&&b.gone.includes('pip'));if(i>0&&H.beats[i-1].walk&&H.beats[i-1].walk.pip){H.beats[i-1]={walk:{pip:[[F.x+ST3_DOOR.pip+1.2,F.z+ST3_TS+.12],[F.x+ST3_DOOR.pip,F.z+ST3_TS]]},sp:1.7,face:{pip:'N'},wait:'walk'};H.beats[i]=Object.assign({},H.beats[i],{run(C){C.trk=C.t;},wait:1.5});}}
  // the pastor: he's where he is, and comes the rest of the way
  if(id==='the_will'&&W&&W.cast.hale){const c=ST3.cast.hale,o=st3At('farmhouse','step'),b=W.beats.find(q=>q.walk&&q.walk.hale);if(!W.st3)W.st3=b&&{at:W.cast.hale.at,w:b.walk.hale};if(!W.st3)return;const w=W.st3.w;
    if(c&&!S.room){const x=c.x-o.x,z=c.z-o.z;W.cast.hale=Object.assign({},W.cast.hale,{at:[x,z,c.go?'N':c.dir]});b.walk.hale=w.filter((q,i)=>i===w.length-1?Math.hypot(q[0]-x,q[1]-z)>.2:q[1]<z-.4);if(!b.walk.hale.length)b.walk.hale=[[x,z]];}
    else{W.cast.hale.at=W.st3.at;b.walk.hale=w;}}}
// ---- a scene: the cutscene if it is there, else its words
function st3Scene(id,done,o){o=o||{};ST3.busy=true;v3Tell('scene',{id,phase:'start'});let over=false;
  const end=sk=>{if(over)return;over=true;ST3.busy=false;if(cine&&cine.st3)cine=null;v3Tell('scene',{id,phase:'end'});if(done)done(sk);};
  if(v3Has('cut3')&&typeof cut3Play==='function'&&!o.words){let ok=true;try{st3Fit(id);ok=cut3Play(id,end);}catch(e){console.error(e);ok=false;}if(ok!==false){ST3.cut[id]=1;st3S().f['cut_'+id]=1;return;}over=false;}
  if(!TK3_SCN[id]){end(false);return;}if(o.cam)cine={st3:1,cam:{x:o.cam.x,z:o.cam.z}};tk3Say(TK3_SCN[id],end,{scene:true,on:o.on});}
// a look at something, with no words
function st3Look(p,sec,done){ST3.busy=true;S.paused=true;cine={st3:1,cam:{x:p.x,z:p.z-1}};setTimeout(()=>{cine=null;S.paused=false;ST3.busy=false;done&&done();},sec*1000);}
const st3Odd=(...k)=>{const o=st3S().odd;for(const q of k)if(!o.includes(q))o.push(q);};
const st3Say=(m,t)=>{ST3.mine=true;try{toast(m,t||3);}finally{ST3.mine=false;}};
const st3Near=(p,r)=>!!p&&Math.hypot(P.x-p.x,P.z-p.z)<r;
const st3Obj=(room,...sp)=>{let b=null;for(const o of OBJ)if(o.room===room&&!o.hide&&(sp.includes(o.spr)||o.as&&sp.includes(o.as)))b=b||o;return b?{x:b.x,z:b.z}:null;};
const st3Rm=(k,x,z)=>({x:ROOMS[k].ox+x,z:ROOMS[k].oz+z});
const st3Lit=()=>{try{if(v3Has('keep3')&&typeof kp3Lamp==='function')return !!(kp3Lamp()||{}).lit;}catch(e){}return !!st3S().f.lamp;};
// how to do a thing, on what the player is holding
const st3Pad=()=>{try{return typeof gpPadMode==='function'&&gpPadMode();}catch(e){return false;}};
const ST3_HOW={walk:()=>st3Pad()?'Left stick to walk.':TOUCH?'Drag to walk.':'WASD to walk, Shift to run.',use:()=>st3Pad()?'Press A.':TOUCH?'Tap it.':'Press X, or right-click.',
  door:()=>st3Pad()?'Go to the door and press A.':TOUCH?'Tap the door to open it.':'Go to the door and press X.',
  talk:()=>st3Pad()?'Press A to talk.':TOUCH?'Tap someone to talk.':'X, or right-click, to talk.',
  tool:k=>{const i=slotOf(k),w=TOOL_NAME[k];return st3Pad()?`Pick the ${w} with the bumpers, then press X on`:TOUCH?`Tap the ${w}, then tap`:`${i>=0?'Press '+slotKey(i):'Pick'} for the ${w}, then click`;}};

// ---- the nine squares: three by three just inside the gate, as clear as can be had there (they are cleared of weeds anyway: a clearer patch across the field isn't worth the walk)
function st3Nine(){const f=st3S().f;if(!f.nine){let best=null,bs=1e9;const free=t=>t&&!t.gh&&!(t.debris&&!t.debris.hide)&&!t.crop;const p=st3Mark('farm_field','gate')?st3At('farm_field','gate'):ST3_P.door();
    for(const t of tiles){if(t.gh)continue;let c=0,ok=true;for(let i=0;i<3&&ok;i++)for(let j=0;j<3;j++){const q=tileAt(t.i+i,t.j+j);if(!q||q.gh||Math.abs(q.x-t.x-i)>.1){ok=false;break;}if(!free(q))c+=1;}if(!ok)continue;c+=Math.hypot(t.x+1-p.x,t.z+1-p.z)*.8;if(c<bs){bs=c;best=t;}}
    f.nine=best?[best.i,best.j]:[0,0];}
  const [a,b]=f.nine,L=[];for(let j=0;j<3;j++)for(let i=0;i<3;i++){const t=tileAt(a+i,b+j);if(t)L.push(t);}return L;}
function st3ClearNine(){for(const t of st3Nine()){const o=t.debris;if(o&&!o.hide){o.hide=true;if(o.col){const k=circles.indexOf(o.col);if(k>=0)circles.splice(k,1);}}}}
const st3Grown=()=>{let t=0,p=0,w=0;for(const q of tiles){if(q.gh)continue;if(q.tilled||q.crop)t++;if(q.crop){p++;if(q.crop.watered||q.crop.stage>0)w++;}}return {t,p,w};};

// ---- the story, beat by beat. h:[from,to] the hours it is; the clock waits at the end of them
const st3Mourn=[['hale',0,-1.9,'S'],['silas',-2.1,-.2,'E'],['hollis',2.1,-.2,'W'],['ida',1.7,-2.2,'S'],['mae',-3.4,1,'E'],['pip',-4.2,1.5,'E'],['agnes',3.4,.9,'W'],['otto',4.3,1.6,'W'],['ezra',4.4,.1,'W'],['gideon',-4.6,-.2,'E'],['cora',-3,-2,'E'],
  ['june',3.2,-1.7,'W'],['dunn',-2.2,-3.1,'S'],['nell',2.8,-3,'S'],['wes',-3.7,-3.2,'S'],['tobias',-4.9,.7,'E'],['maud',5,-1.2,'W'],['nan',4.3,-2.6,'W'],['orla',-5.3,-1.6,'E'],['bram',-5.8,-.8,'E'],['abel',.9,-3.4,'S'],['della',-.6,-3.5,'S']];
// ---- the day's black. What the funeral's and the wake's scenes show is kept up while you play between them: the same people in the same black
// (cut3Skin), what they hold, the same marks round the same grave, the drizzle and the grey light (cut3Wx), and black on you too, till you're home
const st3Cut=n=>v3Has('cut3')&&typeof CUT3!=='undefined'&&CUT3.scenes[n]?CUT3.scenes[n].cast:null;
const st3From=(k,x,z,d)=>{const p=st3At('farmhouse',k);P.x=p.x+x;P.z=p.z+z;P.dir=d;P.fx=d==='W'?-1:d==='E'?1:0;P.fz=d==='N'?-1:d==='S'?1:0;};   // you stand where the scene left you (from the farmhouse step, as its scenes count)
const st3By=(x,z)=>{const g=ST3_P.grave(),o=typeof CUT3_GR!=='undefined'?CUT3_GR:{x:0,z:0};return {x:g.x-o.x+x,z:g.z-o.z+z};};   // a spot of the funeral's scene, on the real hill
const st3Black1=()=>st3Has()&&(st3Is('funeral')||st3Is('wake')||(S.v3.story.beat==='lane'&&S.room==='store'));
const st3Dark=()=>st3Has()&&(st3Is('funeral')||st3Is('wake')||(st3Is('home')&&!S.v3.story.f.coat));
const ST3_INK={top:'#1f1c27',top2:'#34303e',bottom:'#181620',bottom2:'#100e14',outer:'#26232f',outer2:'#34303e',shoes:'#16141a',shoes2:'#24212b',socks:'#1f1c27',hat:'#1a1820',hat2:'#2c2935',neck:'#1f1c27',neck2:'#34303e',headacc:'#1f1c27',headacc2:'#34303e',waist:'#141218',waist2:'#4a4656',toppat:'#26232f',botpat:'#1f1c27',outpat:'#2c2935',back:'#1a1820',back2:'#100e14',wrist:'#141218',hand:'#1f1c27'};
// a thing done with her hands: in a pose of her own sheet, or with no gesture at all. (The reset art has no reach facing up or down yet, and today's
// would show for that moment; the day it is drawn this plays it)
function st3Pose(clip,dur,fire){const C=SPR.farmer.clips.slash[P.dir];if(typeof SH!=='undefined'&&SH.pl&&C&&!shCov(SH.pl,'',C[0],2)){ST3.busy=true;setTimeout(()=>{ST3.busy=false;fire();},dur*450);return;}startAnim(clip,dur,null,fire);}
// what she has on: the look you picked, or the same one in black
function st3Worn(dark){const w=S.look&&S.look.w;if(!dark||!w)return w;const k=JSON.parse(JSON.stringify(w));if(!k.body&&S.look.body)k.body=S.look.body;k.pat={};k.c=Object.assign(k.c||{},ST3_INK);return k;}   // (a copy has to carry its body: only the look itself is given S.look's)
// she changes when the drawings for it are in, so her old art never shows between the two (sh1.js lets go of what no look has read for a while)
function st3Dress(){const on=st3Dark();if(on===!!ST3.dark){ST3.dressT=0;return;}
  if(typeof SH!=='undefined'&&SH.on&&SH.idx&&S.look&&S.look.w){let p=null;try{p=shPlan(st3Worn(on));}catch(e){}if(p&&!shReady(p)){const now=performance.now();if(!ST3.dressT)ST3.dressT=now;if(now-ST3.dressT<st3Limit()){if(!SH.pend)shFetch(p.srcs);return;}}}
  ST3.dressT=0;ST3.dark=on;applyLook();}
// is she drawn in the look she's wearing? (no reset art, or none for this look: whatever today's art gives is right)
function st3Drest(){try{if(typeof SH==='undefined'||!SH.on||!S.look||!S.look.w)return true;if(!SH.idx||!!ST3.dark!==st3Dark())return false;const w=st3Worn(ST3.dark);if(!shPlan(w))return true;const I=SH.inst[''];return !!I&&I.c===IMG[SPR.farmer.src]&&I.sig===wdSig(w)+'|'+SH.ver;}catch(e){return true;}}
// how long the new drawings are waited for: six seconds, or twenty while they're still arriving (a slow phone waits a little longer rather than see the old figure)
const st3Limit=()=>typeof SH!=='undefined'&&SH.idx&&SH.pend?20000:6000;
// the first look at her waits in the dark till she is, no longer than that; a slow phone is told why
function st3Wait(go){const done=()=>{try{go&&go();}catch(e){console.error(e);}};st3Dress();if(st3Drest()){done();return;}
  const e=document.createElement('div'),t0=performance.now();let at=t0,off=false;e.id='st3wait';e.setAttribute('role','status');e.style.cssText='position:fixed;inset:0;z-index:70;background:#000;display:grid;place-items:center;color:#d6c8a8;font:18px "Hollow Pixel",monospace;letter-spacing:.06em;transition:opacity .35s';document.body.appendChild(e);
  const iv=setInterval(()=>{const now=performance.now();if(off)return;if(S.mode==='play')S.mode='trans';
    if(now-t0>1200&&!e.textContent)e.textContent='Lacing your boots.';if(now-t0>6000&&e.textContent==='Lacing your boots.')e.textContent='Still lacing your boots.';st3Dress();
    if(!st3Drest()&&now-t0<st3Limit()&&S.mode==='trans'){if(now-at>900&&SH.idx&&!SH.pend){at=now;try{applyLook();}catch(x){}}return;}
    off=true;clearInterval(iv);ST3.waited=[Math.round(now-t0),st3Drest()?'ready':'limit'];if(S.mode==='trans')S.mode='play';done();e.style.pointerEvents='none';e.style.opacity=0;setTimeout(()=>e.remove(),400);},50);
  if(S.mode==='play')S.mode='trans';}
const st3Kid=id=>id==='pip'||id==='tobias';
// how much of the drizzle there is: it comes after the grey and goes before it (at .55, the grey lane, there is none)
const st3Drz=()=>Math.max(0,Math.min(1,((ST3.wet||0)-.6)/.35));
function st3Wet(dt){const t=!st3Has()?0:st3Is('funeral')||st3Is('wake')?1:S.v3.story.beat==='lane'?.55:0;ST3.wet=ST3.wet===undefined||dt===undefined?t:ST3.wet+Math.max(-dt*.12,Math.min(dt*.2,t-ST3.wet));return ST3.wet;}
// the grave: the scene's own, cut square into turned earth, with the coffin down in it; filled in by the time you're out of the store
let ST3_GRV={k:''};
function st3GraveArt(open,earth){const k=open+'|'+earth+'|'+!!(SPR.in_coffin&&IMG[SPR.in_coffin.src]);if(ST3_GRV.k===k)return ST3_GRV.c;const G=CUT3_GR,W=G.w+84,Hh=G.h+66,c=document.createElement('canvas');c.width=W;c.height=Hh;const g=c.getContext('2d'),X=W>>1,Y=Hh>>1,x=X-G.w/2,y=Y-G.h/2;
  for(let i=0;i<420;i++){const a=hash(i,5)*6.28,q=hash(i,7);cut3P(g,Math.round(X+Math.cos(a)*(G.w*.5+q*15)),Math.round(Y+Math.sin(a)*(G.h*.5+q*11)),2+(i%3),2,['#3a2416','#50341f','#6a4a2c','#2c1a10'][i&3]);}
  if(open){cut3P(g,x-3,y-3,G.w+6,G.h+6,'#2a1810');cut3P(g,x,y,G.w,G.h,'#0a0608');cut3Coffin.draw(g,X,Y,0,{cof:{d:1,x:0,k:0,rope:0},earth:earth?[[-6,2],[-1,5],[3,3],[7,8],[-9,9],[1,11],[-4,12],[5,14],[-8,16],[9,4]]:[]});}
  else{for(let j=-4;j<G.h+2;j++){const v=j/G.h,w=Math.round(G.w*.56*Math.sqrt(Math.max(0,1-Math.pow(Math.abs(v-.48)*1.9,4))));for(let i=-w;i<=w;i++){const n=hash(i>>1,(j+9)>>1),q=(j<8?2:v>.8?0:1)+(i<-w*.3?1:i>w*.6?-1:0)+(n>.8?1:n<.18?-1:0);cut3P(g,X+i,y+j-3,1,1,['#2c1a10','#3a2416','#50341f','#6a4a2c','#80603a'][Math.max(0,Math.min(4,q+1))]);}}
    for(let i=0;i<9;i++){const fx=X-10+((i*7)%21),fy=y+20+((i*5)%9);cut3P(g,fx,fy+2,1,5,'#3c5a2a');cut3P(g,fx-1,fy,3,3,['#e8e0d0','#d8a848','#b84a3a'][i%3]);cut3P(g,fx,fy+1,1,1,'#fff6dc');}}
  ST3_GRV={k,c};return c;}
function st3Pit(){if(typeof CUT3_GR==='undefined'||!v3Has('cut3'))return false;const g=ST3_P.grave();for(const o of OBJ)if(o.v3grave&&!o.hide)o.hide=true;
  if(!ST3.pit){ST3.pit=1;addRect(g.x-CUT3_GR.w/2/PPM,g.z-CUT3_GR.h/2/PPM,g.x+CUT3_GR.w/2/PPM,g.z+CUT3_GR.h/2/PPM);const h=st3By(5.4,-2.7);addRect(h.x-1.3,h.z-.35,h.x+1.3,h.z+.1);if(typeof CGRID!=='undefined')CGRID.dirty=true;}return true;}
// ---- from the grave down to Coyle's. Everybody who goes to the wake goes one way: out at the churchyard's big gate, then down the middle of the road, past the
// church, down the steps, over the brook and along Main Street, in long straight runs (routeTo turns square corners, and leaves the churchyard by its side)
// one run: nothing stands in it, half a pace to either side, and it stays on the road (but for its first and last steps)
function st3Run(a,b){const dx=b[0]-a[0],dz=b[1]-a[1],L=Math.hypot(dx,dz),n=Math.max(1,Math.ceil(L*5));if(L<.05)return true;const u=-dz/L,v=dx/L;let I=Math.round(a[0]),J=Math.round(a[1]);
  for(let i=0;i<=n;i++){const x=a[0]+dx*i/n,z=a[1]+dz*i/n,e=Math.min(i,n-i)/n*L<2.4;for(const s of [-.45,0,.45])if(!e&&!val3Clr(x+u*s,z+v*s))return false;if(!e&&!(t3Way(x+u*.3,z+v*.3)&&t3Way(x-u*.3,z-v*.3)))return false;
    const p=Math.round(x),q=Math.round(z);if(!e&&(p!==I&&!val3Pace(Math.min(p,I),J,0)||q!==J&&!val3Pace(p,Math.min(q,J),1)))return false;I=p;J=q;}return true;}
// the middle of the road a spot is on, or the spot itself
function st3Mid(x,z,r){let b=r||2.2,o=[x,z];for(const [k,W] of T3.ways)if(k!=='rail'&&k!=='ferry')for(let i=1;i<W.length;i++){const p=W[i-1],q=W[i],dx=q[0]-p[0],dz=q[1]-p[1],u=clamp(((x-p[0])*dx+(z-p[1])*dz)/(dx*dx+dz*dz||1),0,1),X=p[0]+dx*u,Z=p[1]+dz*u,d=Math.hypot(X-x,Z-z);if(d<b){b=d;o=[X,Z];}}return o;}
const ST3_LN={};
function st3Lane(tx,tz){const K=tx+','+tz;if(ST3_LN[K])return ST3_LN[K];const g=st3At('churchyard','gate'),r=val3Path(g.x,g.z,tx,tz);if(!r||!r.length)return null;const C=[];let x=g.x,z=g.z;
  for(const [a,b] of r){const n=Math.max(1,Math.round(Math.hypot(a-x,b-z)));for(let i=1;i<=n;i++)C.push(st3Mid(x+(a-x)*i/n,z+(b-z)*i/n));x=a;z=b;}
  const m=st3Mid(tx,tz,5);{let k=0,b=9;C.forEach((q,j)=>{const d=Math.hypot(q[0]-m[0],q[1]-m[1]);if(d<b){b=d;k=j;}});C.length=k;}C.push(m,[tx,tz]);   // (off the road straight across from the door, not past it and back)
  const L=[[g.x,g.z],st3Mid(g.x,g.z+2)];let i=-1;for(let k=0,b=9;k<12&&k<C.length;k++){const d=Math.hypot(C[k][0]-L[1][0],C[k][1]-L[1][1]);if(d<b){b=d;i=k;}}C[i]=L[1];
  while(i<C.length-1){let j=C.length-1;while(j>i+1&&!st3Run(C[i],C[j]))j--;L.push(C[j]);i=j;}return ST3_LN[K]=L;}
// inside the churchyard: the way to the gate from wherever they stand, round the stones, the grave, and whoever stands about (by: spots)
function st3Yard(by){const G=ST3_P.grave(),g=st3At('churchyard','gate'),q=.25,w=120,h=50,x0=G.x-15,z0=G.z-5.5,M=new Uint8Array(w*h),D=new Float32Array(w*h).fill(1e9),N=new Int32Array(w*h).fill(-1),R=.3;
  const box=(a,b,c,d)=>{for(let j=Math.max(0,Math.ceil((b-z0)/q));j<h&&z0+j*q<=d;j++)for(let i=Math.max(0,Math.ceil((a-x0)/q));i<w&&x0+i*q<=c;i++)M[j*w+i]=2;},ring=(x,z,r,v)=>{for(let j=0;j<h;j++)for(let i=0;i<w;i++)if(Math.hypot(x0+i*q-x,z0+j*q-z)<r)M[j*w+i]=Math.max(v,M[j*w+i]);};
  for(const r of rects)if(r.x1>x0-1&&r.x0<x0+w*q+1&&r.z1>z0-1&&r.z0<z0+h*q+1)box(r.x0-R,r.z0-R,r.x1+R,r.z1+R);for(const c of circles)if(Math.abs(c.x-G.x)<17&&Math.abs(c.z-G.z)<9)ring(c.x,c.z,c.r+R,2);box(G.x-1.05,G.z-1.5,G.x+1.05,G.z+1.5);
  for(const s of segs)if(Math.abs((s.x1+s.x2)/2-G.x)<30&&Math.abs((s.z1+s.z2)/2-G.z)<20){const n=Math.ceil(Math.hypot(s.x2-s.x1,s.z2-s.z1)*5)||1,r=(s.r||.15)+R;for(let i=0;i<=n;i++){const x=s.x1+(s.x2-s.x1)*i/n,z=s.z1+(s.z2-s.z1)*i/n;box(x-r,z-r,x+r,z+r);}}   // the iron fence
  for(const [x,z] of by||[])ring(x,z,.62,1);
  const at=(x,z)=>{const i=Math.round((x-x0)/q),j=Math.round((z-z0)/q);return i<0||j<0||i>=w||j>=h?-1:j*w+i;},I0=[g.x,g.z-1.8],s=at(...I0),Q=[s];D[s]=0;   // (to a spot inside the gate, and from there straight out between its piers)
  while(Q.length){const k=Q.shift(),i=k%w,j=(k/w)|0;for(let b=-1;b<=1;b++)for(let a=-1;a<=1;a++){const I=i+a,J=j+b,n=J*w+I;if(!a&&!b||I<0||J<0||I>=w||J>=h||M[n]===2)continue;const d=D[k]+Math.hypot(a,b)*(M[n]?4:1);if(d<D[n]-1e-3){D[n]=d;N[n]=k;Q.push(n);}}}
  const see=(a,b)=>{const n=Math.ceil(Math.hypot(b[0]-a[0],b[1]-a[1])*9);for(let i=1;i<n;i++)if(M[at(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n)])return false;return true;};
  return (x,z)=>{if(Math.abs(x-g.x)<.7&&z>I0[1]-.1)return [[g.x,g.z]];let k=-1,b=1.6;for(let j=0;j<h;j++)for(let i=0;i<w;i++){const n=j*w+i,d=Math.hypot(x0+i*q-x,z0+j*q-z);if(D[n]<1e8&&d<b){b=d;k=n;}}if(k<0)return null;const C=[];for(;k!==-1;k=N[k])C.push([x0+(k%w)*q,z0+((k/w)|0)*q]);C[C.length-1]=I0;
    const L=[];let i=0;if(b>.2)L.push(C[0]);while(i<C.length-1){let j=C.length-1;while(j>i+1&&!see(C[i],C[j]))j--;L.push(C[j]);i=j;}L.push([g.x,g.z]);return L;};}
// the whole of it, from anywhere: out of the churchyard, or onto the road where it is nearest. null: no such way, ask routeTo
function st3Road(x,z,tx,tz,yard){if(typeof val3Path!=='function'||typeof T3==='undefined'||!T3.ways||!st3Mark('churchyard','gate'))return null;const G=ST3_P.grave(),g=st3At('churchyard','gate'),L=st3Lane(tx,tz);if(!L)return null;
  if(Math.abs(x-G.x)<11&&z<g.z&&z>G.z-5){const r=(yard||st3Yard())(x,z);return r&&r.concat(L.slice(1));}
  let b=9,at=null,k=0;for(let i=1;i<L.length;i++){const p=L[i-1],q=L[i],dx=q[0]-p[0],dz=q[1]-p[1],u=clamp(((x-p[0])*dx+(z-p[1])*dz)/(dx*dx+dz*dz||1),0,1),X=p[0]+dx*u,Z=p[1]+dz*u,d=Math.hypot(X-x,Z-z);if(d<b){b=d;at=[X,Z];k=i;}}if(!at)return null;
  const o=b<.3||st3Run([x,z],at)?[at]:routeTo(x,z,at[0],at[1]);if(!o||!o.length)return null;return o.concat(L.slice(k));}
// ---- who goes to the wake, in the order they go: in ones and twos, the pastor last. The rest stay by the grave
const ST3_GO=[['hollis','nell'],['abel','tobias'],['gideon','dunn'],['otto'],['june','wes'],['della','ezra'],['silas','cora'],['ida','agnes'],['hale']],ST3_GOES=new Set(ST3_GO.flat());
// they leave while Caitlyn sees to you. at: {id:[x,z]}, by: who is stood there and stays. For each the way they go (go), when they set off (t, seconds), and w: the last ones wait
// till they're told. Everybody has their moment to be in the gate, so nobody walks into anybody there
function st3Leaving(at,by){const G=ST3_P.grave(),S0=ST3_P.store(),st=st3Mark('coyle_store','step')?st3At('coyle_store','step'):S0,Y=st3Yard(Object.values(at).concat(by||[])),o={},gz=st3At('churchyard','gate').z;let A=0,w=0;
  // where they are at every tenth of a second, till a few paces past the gate; and does that keep them off those who went before
  const way=(id,p,go)=>{const W=[p];let [x,z]=p,i=0;for(let n=0;n<400&&i<go.length&&!(z>gz&&Math.abs(x-st.x)<Math.abs(G.x-st.x)-9);n++){let s=st3Pace(id,2.4,dirOf(go[i][0]-x,go[i][1]-z))*.1;while(s>0&&i<go.length){const a=go[i][0]-x,b=go[i][1]-z,d=Math.hypot(a,b);if(d<=s){[x,z]=go[i++];s-=d;}else{x+=a/d*s;z+=b/d*s;s=0;}}W.push([x,z]);}return W;},T0=[];
  const free=(W,t)=>T0.every(q=>W.every((a,i)=>{const b=q.W[Math.max(0,Math.round((t-q.t)*10)+i)];return !b||Math.hypot(a[0]-b[0],(a[1]-b[1])*1.3)>.9;}));
  ST3_GO.forEach((g,k)=>{const late=k>=ST3_GO.length-3;if(late&&!w){w=1;A=0;T0.length=0;}g.forEach((id,i)=>{const p=at[id],r=p&&st3Road(p[0],p[1],st.x,st.z,Y);if(!r)return;const y=r.findIndex(q=>q[1]>gz-.01),s=i?.34:-.34;let x=p[0],z=p[1],T=0;
      for(const q of r.slice(0,y+1)){T+=Math.hypot(q[0]-x,q[1]-z)/st3Pace(id,2.4,dirOf(q[0]-x,q[1]-z));x=q[0];z=q[1];}
      const go=r.map((q,j)=>j<y||j>=r.length-1?q:[q[0]+(j>y?s:s*.7),q[1]+(j>y?s*.6:0)]).concat([[S0.x,S0.z]]),W=way(id,p,go);A=Math.max(A+(i?.6:1.2),(late?0:p[0]>G.x?3.4:.85)+T);while(A-T<60&&!free(W,A-T))A+=.1;T0.push({t:A-T,W});o[id]={t:A-T,w:late?1:0,go};});});return o;}
// and when you set off after them they are far ahead: so far that you can't be at the store before the last of them, running all the way as the crow flies. Each stands
// where so many seconds of their own walk are left to the door; whoever has none left is inside. They go in one after another, and are gone in the doorway
function st3Ahead(){if(S.room)return;const d=ST3_P.store(),st=st3Mark('coyle_store','step')?st3At('coyle_store','step'):d,L=typeof val3Path==='function'&&st3Mark('churchyard','gate')?st3Lane(st.x,st.z):null;if(!L)return;let T=Math.hypot(P.x-d.x,P.z-d.z)/PACE.run-2.5;
  for(const g of ST3_GO.slice().reverse()){for(let i=g.length-1;i>=0;i--){if(T<.5)return;const id=g[i],s=i?.34:-.34,R=L.map((q,j)=>j===L.length-1?q:[q[0]+s,q[1]+s*.6]).concat([[d.x,d.z]]);let t=T,k=R.length-1,x=R[0][0],z=R[0][1],D='S';
      for(;k>0;k--){const a=R[k-1],b=R[k],l=Math.hypot(b[0]-a[0],b[1]-a[1]),v=st3Pace(id,2.4,D=dirOf(b[0]-a[0],b[1]-a[1]));if(l/v>=t){const u=t*v/l;x=b[0]+(a[0]-b[0])*u;z=b[1]+(a[1]-b[1])*u;break;}t-=l/v;}
      const c=st3Put(id,x,z,D,{sp:2.4,door:d,then:()=>{if(Math.hypot(P.x-d.x,P.z-d.z)<12&&SFX.thud)SFX.thud(0,.12);st3Off(id);}});if(c)c.go=R.slice(Math.max(1,k));T-=.9;}T-=1;}}
function st3Graveside(n,leave){const g=ST3_P.grave(),C=st3Cut(n);st3Clear(true);
  if(C){for(const id in C){if(id==='you'||(leave&&(st3Pair(id)||ST3_GOES.has(id))))continue;const q=C[id],p=st3By(q.at[0],q.at[1]);st3Put(id,p.x,p.z,q.at[2],{fix:!leave,away:!!leave,hold:q.hold||(id==='hale'?null:(CUT3_MOURN[id]||{}).hold)||null});}return;}
  for(const [id,x,z,d] of st3Mourn)if(!(leave&&(st3Pair(id)||ST3_GOES.has(id))))st3Put(id,g.x+x,g.z+z,d,{fix:!leave,away:!!leave});}
const st3Pair=id=>id==='mae'||id==='pip';
const st3Wakers=[['mae',14,2.2,'S'],['hollis',5.4,8.8,'E'],['silas',7.1,8.7,'W'],['abel',6.2,8.1,'S'],['gideon',6.3,9.5,'N'],['otto',9.9,6.3,'S'],['agnes',3.1,9.2,'E'],['ida',11.6,4,'S'],['ezra',13.2,6.3,'W'],['hale',15.4,5.2,'N'],['pip',15.8,2.2,'S'],['tobias',15.2,8.3,'W'],
  ['june',9.6,2,'S'],['cora',6.7,3,'E'],['dunn',7.7,2.1,'S'],['nell',4.4,3.4,'E'],['wes',12.8,8.9,'E'],['della',13.7,9,'W']];
// the scene's people in Coyle's own room, in the same knots of talk: Hollis telling it to three, Agnes at the table, the pastor by himself
function st3WakeStage(back){const at={};if(back)for(const id in ST3.cast)at[id]=ST3.cast[id];st3Clear(true);const C=st3Cut('wake');for(const [id,x,z,d] of st3Wakers){if(id==='hale'&&st3S().f.cut_wake_end&&st3S().beat==='lane')continue;   // (he went out by the door)
    const p=st3Rm('store',x,z),m=PLACE_MARKS.coyle_store&&PLACE_MARKS.coyle_store['in_'+id];const X=m?m[0]:p.x,Z=m?m[1]:p.z,o=at[id];st3Put(id,o?o.x:X,o?o.z:Z,o?o.dir:d,{hold:C&&C[id]&&C[id].hold||null});if(o&&Math.hypot(o.x-X,o.z-Z)>.05)st3Walk(id,X,Z,{sp:2.2,face:d});}}
const st3Left=()=>TK3_WAKE_SIX.filter(k=>!st3S().f['hi_'+k]);
const st3Hi=()=>TK3_WAKE_SIX.length-st3Left().length;
// which way to go when the thing is through a door
function st3To(p,room){if(!p)return null;if((S.room||null)===(room||null))return p;if(S.room){const R=ROOMS[S.room];return {x:R.ox+R.door,z:R.oz+R.d-.35};}const R=ROOMS[room];return room==='store'?ST3_P.store():room==='cabin'?ST3_P.door():R&&R.out?{x:R.out.x,z:R.out.z}:p;}
const ST3_BEATS=[
  {id:'up',step:'funeral',h:[9.8,10.4],stage(re){st3Graveside('funeral');if(!re){const p=ST3_P.start();P.x=p.x;P.z=p.z;P.dir='N';P.fx=0;P.fz=-1;}},
    goal:()=>['The funeral','Walk up to Grandpa’s grave, through the gate. '+ST3_HOW.walk(),ST3_P.grave()],tick(){if(st3Near(ST3_P.grave(),4.6))st3Scene('funeral',()=>{st3Odd('light','crows');if(st3Cut('funeral')){const p=st3By(.1,1.35);P.x=p.x;P.z=p.z;P.dir='N';P.fx=0;P.fz=-1;}st3Go('earth');},{cam:ST3_P.grave()});}},
  {id:'earth',step:'funeral',h:[9.8,10.6],stage(){st3Graveside('funeral');},goal:()=>['The funeral','Drop a handful of earth on the coffin. '+ST3_HOW.use(),ST3_P.grave()]},
  {id:'chin',step:'funeral',h:[10,10.8],stage(){st3Graveside('funeral');ST3.t=0;if(st3Cut('his_chin'))return;const g=ST3_P.grave();const s=P.x<g.x?-1:1;st3Walk('mae',P.x+1.5*s,P.z+.2,{sp:3,face:s>0?'W':'E'});st3Walk('pip',P.x+2.4*s,P.z+.9,{sp:3.2,face:s>0?'W':'E'});
      const at={},by=[[P.x,P.z],[P.x+1.5*s,P.z+.2],[P.x+2.4*s,P.z+.9]];for(const id in ST3.cast){const c=ST3.cast[id];if(ST3_GOES.has(id))at[id]=[c.x,c.z];else if(!st3Pair(id))by.push([c.x,c.z]);}
      const L=st3Leaving(at,by);for(const id in L)Object.assign(ST3.cast[id],{go:L[id].go,late:L[id].t+(L[id].w?6:0),sp:2.4});ST3.t=0;},
    goal:()=>['The funeral','Stay a moment. Caitlyn’s coming over to you.',ST3.cast.mae],tick(){const c=ST3.cast.mae;if(c&&ST3.t>.4&&(!c.go||ST3.t>5))st3Scene('his_chin',()=>{if(ST3.cut.his_chin){st3Go('follow');return;}S.mode='trans';fade(1);setTimeout(()=>{st3Go('follow');fade(0);S.mode='play';},900);},{cam:{x:P.x,z:P.z}});}},
  {id:'follow',step:'funeral',h:[10.6,11.8],stage(re){const cs=st3Cut('his_chin'),d=ST3_P.store(),a=ST3.cast;st3Graveside('his_chin',true);if(cs&&!re&&!S.room&&st3Near(ST3_P.grave(),9)){const p=st3By(.1,1.35);P.x=p.x;P.z=p.z;P.dir='S';P.fx=0;P.fz=1;}
      st3Ahead();
      const c=st3Put('mae',P.x+(cs&&!re?-.1:1.5),P.z+(cs&&!re?1.95:.6),'S',{sp:2.75,tr:[],heel:q=>Math.hypot(P.x-q.x,P.z-q.z)>7.5&&Math.hypot(P.x-d.x,P.z-d.z)>Math.hypot(q.x-d.x,q.z-d.z)-1});
      st3Put('pip',P.x+(cs&&!re?.55:2.4),P.z+(cs&&!re?1.35:.4),'S',{sp:2.75,trail:'mae',hold:cs?CUT3_H.umbrella:null});if(c)st3Walk('mae',d.x+1.2,d.z+.9,{road:1,face:'W',then:()=>st3Walk('pip',d.x+2.1,d.z+1,{face:'W',trail:null})});},   // (and Everett comes to stand on her far side, clear of the door)
    goal:()=>st3Near(ST3_P.store(),6)?['The wake','Go in. '+ST3_HOW.use(),ST3_P.store()]:['The wake','Follow Caitlyn down the hill to her store, Coyle’s, in the middle of town.',ST3.cast.mae&&ST3.cast.mae.go?ST3.cast.mae:ST3_P.store()],tick(){if(S.room==='store')st3Go('wake');}},
  {id:'wake',step:'wake',h:[12,13],stage(){st3WakeStage();},goal:()=>S.room==='store'?['The wake',`Say hello to three people in the store. ${st3Hi()} of 3. `+(st3Hi()?'':ST3_HOW.talk()),st3Left().map(id=>ST3.cast[id]).filter(Boolean).sort((a,b)=>Math.hypot(a.x-P.x,a.z-P.z)-Math.hypot(b.x-P.x,b.z-P.z))[0]]:['The wake','Go into Coyle’s General Store.',st3To(ST3_P.store(),'store')],
    tick(){if(S.room!=='store')return;const f=st3S().f;if(!f.wake){if(ST3.t<.7)return;f.wake=1;st3Scene('wake',()=>{st3WakeStage();if(st3Cut('wake')){const R=ROOMS.store;P.x=R.ox+R.door;P.z=R.oz+R.d-1.2;P.dir='N';P.fx=0;P.fz=-1;}st3Save();},{});return;}if(st3Hi()>=3&&ST3.t>.4)st3Go('wake2');}},
  {id:'wake2',step:'wake',h:[12.4,13.2],stage(){st3WakeStage();ST3.near={};if(S.room==='store'&&!st3Cut('wake_end')){st3Walk('hale',P.x+1.3,P.z,{sp:2.6});st3Walk('pip',P.x+1.2,P.z+1.1,{sp:2.8});st3Walk('mae',P.x-1.3,P.z+.3,{sp:2.8});}},
    goal:()=>S.room==='store'?['The wake','Wait for Pastor Hale. He’s coming over with something for you.',ST3.cast.hale]:['The wake','Go back into the store. Pastor Hale has something for you.',st3To(ST3_P.store(),'store')],
    tick(){if(S.room!=='store'||ST3.near.on)return;if(ST3.near.out){ST3.near.out=0;this.stage();}const c=ST3.cast.hale;if(!c||(c.go&&ST3.t<4)||ST3.t<.9)return;ST3.near.on=1;
      const give=()=>{const s=st3S();s.f.map=1;S.seeds.turnip=(S.seeds.turnip||0)+9;S.sel='turnip';st3Odd('tall');SFX.coin&&SFX.coin();st3Say('Nine turnip seeds, and Everett’s map.',3);st3Go('lane');};
      st3Scene('wake_end',()=>{if(st3Cut('wake_end')){const d=st3Rm('store',ROOMS.store.door,ROOMS.store.d-.65),e=ST3.cast.pip;st3Off('hale');P.x=d.x-.2;P.z=d.z-1.3;P.dir='W';P.fx=-1;P.fz=0;if(e)st3Put('pip',d.x-1.3,d.z-1.45,'E',{hold:e.hold});}st3MapNote(()=>st3Scene('wake_map',give,{words:1}));},{});}},
  {id:'lane',step:'home',h:[13.2,14.6],stage(re){if(S.room==='store')st3WakeStage(!re);else st3Clear(true);},goal:()=>S.room?['Home','Walk home to Grandpa’s farm. The door’s behind you.',st3To(ST3_P.lane())]:['Home','Walk home: west along the road, out of town, to the HOLLOW ACRE sign.',ST3_P.lane()],
    tick(){if(S.room)return;if(Object.keys(ST3.cast).length)st3Clear(true);if(st3Near(ST3_P.lane(),7)||st3Near(ST3_P.door(),13))st3Look(ST3_P.post(),1.5,()=>st3Go('house'));}},
  {id:'house',step:'home',h:[14,15],stage(){st3Clear(true);st3Cold();},
    goal(){const f=st3S().f,R='cabin';if(!f.note)return ['Home','Read the note on your front door. '+ST3_HOW.use(),st3To(ST3_P.door())];if(S.room!==R)return ['Home','Go in. It’s your house now.',ST3_P.door()];
      if(!f.stove)return ['Home','Kick the stove, by the back wall. That’s how he lit it. '+ST3_HOW.use(),st3Stove()];if(!st3Lit())return ['Home','Light the lamp in the window.',st3LampAt()];return ['Home','Read his order book, on the table.',st3Table()];},
    tick(){const f=st3S().f;if(S.room==='cabin'&&!f.coat)f.coat=1;if(f.stove&&f.book&&st3Lit()&&!S.paused&&ST3.t>.6)st3Go('truck');}},
  {id:'truck',step:'lesson',h:[15,15.6],stage(re){st3TruckIn(re);if(!ST3.near.horn){ST3.near.horn=1;SFX.horn&&SFX.horn();}},
    goal:()=>S.room?['Company','Go out and see who’s there. That was a horn, in the yard.',st3To(ST3_P.truck())]:['Company','Go to Caitlyn. She’s by her truck, in your yard.',ST3.cast.mae],tick(){if(!S.room&&st3Near(ST3.cast.mae,4.4))st3Scene('hoe_seed_water',()=>{if(st3Cut('hoe_seed_water')){st3TruckIn(true);st3From('step',-4.7,6.75,'W');}st3Go('tools');},{cam:ST3_P.truck()});}},
  {id:'tools',step:'lesson',h:[15,15.8],stage(re){st3TruckIn(re);},goal:()=>['The lesson','Take Grandpa’s tools out of the shed, east of the house. '+ST3_HOW.use(),st3To(ST3_P.shed())]},
  {id:'grow',step:'lesson',h:[15.2,16.6],stage(re){st3TruckIn(re);st3ClearNine();if(st3Mark('farm_field','teacher')){const t=st3At('farm_field','teacher'),a=ST3.cast,n=st3Nine(),e=Math.max(...n.map(q=>q.x))+1.3;if(t.x<e&&n.some(q=>Math.hypot(q.x-t.x,q.z-t.z)<1.2))t.x=e;/* beside the nine squares, never on one: a click there would be hers */if(re){a.mae.x=t.x;a.mae.z=t.z;if(a.pip){a.pip.x=t.x+1;a.pip.z=t.z+.6;}}else{st3Round('mae',t.x,t.z,{sp:3.4,face:'W'});st3Round('pip',t.x+1,t.z+.6,{sp:3.2,face:'W'});}}},
    goal(){const n=st3Nine(),g=st3Grown();const at=q=>{let b=null,bd=1e9;for(const t of n)if(q(t)){const d=Math.hypot(t.x-P.x,t.z-P.z);if(d<bd){bd=d;b=t;}}return st3To(b||n[4]);};
      if(g.p<9&&g.t<9)return ['The lesson',`Dig nine squares in the field. ${Math.min(9,g.t)} of 9. ${ST3_HOW.tool('hoe')} a square.`,at(t=>!t.tilled&&!t.crop)];
      if(g.p<9)return ['The lesson',`Sow a turnip seed in each dug square. ${Math.min(9,g.p)} of 9. ${ST3_HOW.tool('seed')} a square.`,at(t=>t.tilled&&!t.crop)];
      if(S.water<=0){const w=ST3_P.well();return ['The lesson',(w.pump?'Fill the can at the windpump, by the gate. ':'Fill the can at the well. ')+ST3_HOW.use(),st3To(w)];}
      return ['The lesson',`Water each seedling. ${Math.min(9,g.w)} of 9. ${ST3_HOW.tool('can')} a square.`,at(t=>t.crop&&!t.crop.watered&&!t.crop.stage)];},
    tick(){const g=st3Grown(),m=ST3.cast.mae;if(m&&!(m.go&&m.go.length)&&Math.hypot(m.x-P.x,m.z-P.z)<.8)st3Walk('mae',m.x,m.z+(P.z>m.z?-1.2:1.2),{sp:1.7,face:'W'});   // you want that square: she steps aside
      if(g.p>=9&&g.w>=9&&!P.anim)st3Go('goes');else if(!(S.seeds.turnip>0)&&g.p<9&&!P.anim&&!S.paused&&ST3.t>2){S.seeds.turnip=9-g.p;S.sel='turnip';st3Say('“Here. I keep a few spare.”',2.4);}}},
  {id:'goes',step:'lesson',h:[16.4,17],stage(re){st3TruckIn(re);if(re&&!S.room){const c=ST3.cast.mae;c.x=P.x+3;c.z=P.z+.8;}st3Walk('mae',P.x+1.5,P.z+.4,{sp:3});st3Walk('pip',P.x+2.4,P.z+.9,{sp:3});ST3.t=0;},goal:()=>['The lesson','Show Caitlyn your nine turnips. She’s coming over.',ST3.cast.mae],
    tick(){const c=ST3.cast.mae;if(!c||(c.go&&ST3.t<6))return;const s=st3S();if(s.f.cut_hoe_seed_water)s.f.turned=1;const q=TK3_SCN.truck_goes.filter((l,i)=>!(s.f.cut_hoe_seed_water&&i>=2&&i<=5));
      ST3.busy=true;tk3Say(q,()=>{ST3.busy=false;S.coins+=20;SFX.coin&&SFX.coin();try{S.friend.mae=Math.max(100,S.friend.mae||0);}catch(e){}st3Odd('turned');st3Say('Twenty coins on account.',2.6);st3TruckOut();st3Go('split');},{scene:true});}},
  {id:'split',step:'kindling',h:[16.8,17.6],stage(re){if(re){st3Clear(true);ST3.truck=null;}},goal(){const n=st3S().f.logs||0;return n<5?['Kindling',`Split five logs on the stump in your yard. ${n} of 5. ${ST3_HOW.tool('axe')} it.`,st3To(ST3_P.stump())]:['Kindling','Tie the kindling up. '+ST3_HOW.use(),st3To(ST3_P.stump())];}},
  {id:'dusk',step:'will',h:[18.7,19.1],stage(re){st3Clear(true);if(re)ST3.truck=null;ST3.near={};const a=ST3_P.lane(),b=st3Will();let z=a.z+4,x=a.x;if(!re&&!S.room){for(let q=a.z-6;q<z;q++)if(!onScreen(x,q,60)&&!onScreen(x,q-1.7,60)){z=q;break;}while(onScreen(x,z,40)&&x>a.x-30)x-=2;}   // (he comes from the nearest spot of the lane you can't see)
      st3Put('hale',x,z,x<a.x?'E':'N',{sp:1.9,fix:0});if(re){const c=ST3.cast.hale;c.x=b.x;c.z=b.z;c.dir='W';}else st3Walk('hale',b.x,b.z,{face:'W'});},
    goal(){const c=ST3.cast.hale;if(S.room)return ['The will','A knock. '+ST3_HOW.door(),st3To(ST3_P.porch())];return ['The will',c&&c.go?'Somebody’s coming up the lane. Meet him on the porch.':'Go out to Pastor Hale. He’s on your porch, with a paper.',c];},
    tick(dt){const c=ST3.cast.hale;if(!c)return;if(S.room){ST3.near.kn=(ST3.near.kn||1)-dt;if(ST3.near.kn<=0&&!c.go){ST3.near.kn=5;for(let i=0;i<3;i++)setTimeout(()=>SFX.thud(0,.22),i*230);}return;}
      const by=st3Near(c,3.6)&&!c.go;if(by&&S.hour<18.3)S.hour=Math.min(18.31,S.hour+dt*.7);if(by&&S.hour>=18.3)st3Scene('the_will',()=>{const s=st3S();s.f.will=1;s.f.turned=1;ST3.turn=1;st3Odd('said','turned');
        if(st3Cut('the_will')){st3Off('hale');ST3.near.left=1;st3From('step',-.35,.45,'S');}else if(!ST3.near.left)st3HaleGoes();   // (the scene has seen him off down the lane with his light)
        st3Look(ST3_P.post(),1.6,()=>st3Go('bed'));},{cam:ST3_P.porch(),on:e=>{if(e==='crows')st3CrowsUp();if(e==='leave')st3HaleGoes();}});}},
  {id:'bed',step:'night1',h:[19.2,20.1],stage(re){if(re)st3Clear(true);if(st3S().f.free)this.free=1;},goal(){const f=st3S().f;if(f.free&&S.hour<18.5)return ['Hollow Acre',S.seeds.turnip>0?'The day’s yours. Plant your nine turnip seeds in the field. Go to bed when you’re done.':'The day’s yours. The turnips are in. Keep the lamp lit, and go to bed when you’re done.',S.seeds.turnip>0?st3To(st3Nine().find(t=>!t.crop)||st3Nine()[4]):!st3Lit()?st3To(st3LampAt(),'cabin'):st3To(st3Bed(),'cabin'),'free'];   // (nothing left to do: the marker waits at the bed, so an early night can be found)
      if(!st3Lit())return ['Night','Light the lamp in the window.',st3To(st3LampAt(),'cabin')];return ['Night','Keep the lamp lit. Go to bed. '+(S.room==='cabin'?ST3_HOW.use():''),st3To(st3Bed(),'cabin')];}},
  {id:'prints',step:'day2',h:[6.2,7.4],stage(){st3Clear(false);},goal:()=>['Morning',S.room?'Go outside. It’s light.':'Follow the footprints in the dew, round the house to your window.',st3To(st3PrintEnd())]},
  {id:'car',step:'road',h:[6.4,10],stage(){st3Clear(false);},goal:()=>['Going home','Drive back to the city. That’s enough of that. Your car’s at the gate.',st3To(ST3_P.car())]},
  {id:'towed',step:'road',h:[9,14],stage(){st3Clear(false);const c=ST3_P.car();st3Put('hollis',c.x-1.8,c.z+1.2,'E',{fix:0});const m=st3Rm('store',14,2.2);st3Put('mae',m.x,m.z,'S',{fix:0});},goal:()=>['Going home','Ask Caitlyn about the road that leads back in. She’s at Coyle’s store, in the middle of town.',st3To(st3Rm('store',14,2.2),'store')]},
  {id:'agnes3',step:'road',h:[9.5,17],stage(){const m=S.room==='store'&&ST3.cast.mae;st3Clear(false);if(m)st3Put('mae',m.x,m.z,m.dir,{fix:0});const a=ST3_P.agnes();st3Put('agnes',a.x,a.z,'S',{});},
    // no bundle in the bag (lost, or put away): the stump at home will always give another
    tick(){const f=st3S().f;if(!S.room&&ST3.cast.mae)st3Off('mae');   // (she's at her counter as long as you're there to see)
      if(f.tied&&inv('kindling')<1&&!ST3.busy&&!TK3.on&&!st3S().kept.agnes){f.tied=0;f.logs=0;}},
    goal(){const n=st3S().f.logs||0;if(inv('kindling')<1)return ['Kindling',n<5?`Split five logs for Agnes, on your stump. ${n} of 5. ${ST3_HOW.tool('axe')} it.`:'Tie the kindling up. '+ST3_HOW.use(),st3To(ST3_P.stump())];
      return ['Kindling','Take Agnes her kindling. Hers is the house just past the garage, with the porch light on.',st3To(ST3_P.agnes())];}},
  {id:'promises',step:'ch2',stage(){st3Clear(false);},goal(){return ST3_CH2();}}];
const ST3_BY={};ST3_BEATS.forEach((b,i)=>{b.i=i;ST3_BY[b.id]=b;});
// the rooms a beat's own line is right in. In any other, the goal is the way out: its line says so and the marker stands on that room's door
const ST3_ROOMS={wake:['store'],wake2:['store'],lane:['store'],house:['cabin'],truck:['cabin'],dusk:['cabin'],bed:['cabin'],prints:['cabin'],car:['cabin'],towed:['store'],agnes3:['store'],promises:['cabin']};
function st3Goal(){const b=ST3.b,g=b&&b.goal?b.goal():['','',null];if(!S.room||!g[2]||g[3]||(ST3_ROOMS[b.id]||[]).includes(S.room))return g;const R=ROOMS[S.room];return R?[g[0],'Not in here. Go back out through the door.',{x:R.ox+R.door,z:R.oz+R.d-.35,out:1}]:g;}
// which doors are open: with the whole town on the hill, or at Coyle's, the rest are shut
function st3Shut(k){const s=S.v3.story;if(s.f.free||st3Done('will')||k==='cabin'||S.room)return '';if(k==='store')return st3Is('funeral')&&s.beat!=='follow'?'Shut. A card in the window: “Back after the funeral.”':ST3_BEATS.indexOf(ST3_BY[s.beat])>ST3_BY.lane.i?'Shut. She’s gone home early, for once.':'';
  return st3Is('funeral')?'Locked. Everybody’s up at the grave.':'Locked. Everybody’s still at Coyle’s.';}
// the days after the chapter's card, until chap3.js has its own goal: his field, his lamp, bed, and a day that's yours
let ST3_CH2=()=>{const s=st3S(),n=Object.keys(s.kept).length;
  if(S.hour>=17.9||S.hour<5)return st3Lit()?['Night','Keep the lamp lit. Go to bed. '+(S.room==='cabin'?ST3_HOW.use():''),st3To(st3Bed(),'cabin')]:['Night','Light the lamp in the window.',st3To(st3LampAt(),'cabin')];
  const near=q=>st3Nine().filter(q).sort((a,b)=>Math.hypot(a.x-P.x,a.z-P.z)-Math.hypot(b.x-P.x,b.z-P.z))[0],ripe=near(t=>t.crop&&t.crop.stage>=3),dry=near(t=>t.crop&&!t.crop.watered&&t.crop.stage<3);
  if(ripe)return ['The farm','The turnips are ready. Pull them up. '+ST3_HOW.use(),st3To(ripe)];
  if(dry&&s.tools.can){if(S.water>0)return ['The farm',ST3_HOW.tool('can')+' the turnips. They’re dry again.',st3To(dry)];const w=ST3_P.well();return ['The farm','The turnips are dry. '+(w.pump?'Fill the can at the windpump. ':'Fill the can at the well. ')+ST3_HOW.use(),st3To(w)];}
  return ['Grandpa’s promises',`Look after the farm till dark. ${n} of Grandpa’s 6 promises kept.`,st3To(st3At('farmhouse','chair',-1.2,-9.4))];};
const st3Will=()=>{if(!st3Cut('the_will'))return ST3_P.porch();const o=st3At('farmhouse','step');return {x:o.x+.85,z:o.z+1};};   // where he waits for you: his place in the scene
const st3Stove=()=>st3Obj('cabin','in_stove','in_stove2','in_range')||st3Rm('cabin',4.9,.95);
const st3Table=()=>st3Obj('cabin','in_table')||st3Rm('cabin',4.2,3.4);
const st3Bed=()=>{const o=st3Obj('cabin','in_bed','in_bedbrass');return o?{x:o.x,z:o.z+.3}:st3Rm('cabin',1.3,2.9);};
// no marker for bed when you're home already; nor where it would lie over your own head: you're there, and the button says what it is
const st3ToBed=g=>{if(S.room!=='cabin')return false;const b=st3Bed();return Math.hypot(g.x-b.x,g.z-b.z)<.9;};
const st3OnYou=g=>{const dx=sx(g.x)-sx(P.x),y=sz(g.z)-(g.sp?60:44)-sz(P.z);return Math.abs(dx)<28&&y+15>-58&&y-3<0;};
const st3LampAt=()=>{if(v3Has('keep3')&&st3Mark('farmhouse','lamp'))return st3At('farmhouse','lamp');const o=st3Obj('cabin','in_desk');return o?{x:o.x-.2,z:o.z+.35}:st3Rm('cabin',3,1.35);};   // on the desk, under the window, till the Keeper's lamp says where

function st3Save(){try{if(S.mode==='play'&&!S.room)saveGame(true);else if(S.mode==='play')saveGame(true);}catch(e){}}
function st3Go(id,re){const b=ST3_BY[id];if(!b)return;const s=st3S(),was=s.step;ST3.b=b;ST3.t=0;s.beat=id;s.step=b.step;if(!re)ST3.near={};
  try{b.stage&&b.stage(!!re);}catch(e){console.error('v3 stage '+id,e);}if(was!==b.step){SFX.page&&SFX.page();v3Tell('step',{id:b.step});}if(!re)setTimeout(st3Save,0);}
function st3Resume(){const s=st3S();ST3.begun=true;st3Quiet();ST3.cast={};ST3.near={horn:1};ST3.turn=!!s.f.turned&&!st3Done('day2')?1:0;ST3.truck=null;st3Go(ST3_BY[s.beat]?s.beat:'up',true);st3Wait();}

// ---- the truck: Caitlyn's, drawn here until the new art has one. It stands nose to the west, the way it leaves, so it needn't turn round before
// you; the driver's door is on your side. T.in: who sits in it; T.brd: who is climbing in (seconds); T.st: board, start, roll
const ST3_DOOR={mae:-.02,pip:-.02},ST3_TS=.86;   // (the door on our side, paces from its middle, and how far in front of it you stand to get in: he slides across, she drives)
function st3TruckIn(re){if(ST3.truck&&!re)return;const s=st3S(),t=ST3_P.truck();ST3.truck=null;st3Clear(true);const T=ST3.truck={x:t.x,z:t.z,v:0,in:{},brd:{},t:0};
  st3Put('mae',t.x+.3,t.z+.95,'S',{});if(s.f.cut_hoe_seed_water)T.in.pip=1;else st3Put('pip',t.x+1.7,t.z+1.1,'E',{});}   // (he was sent into it: he stays there)
// a walk that goes round the truck and not through it
function st3Round(id,x,z,o){const c=ST3.cast[id],T=ST3.truck;if(!c)return;const f=T&&T.z+.3;if(T&&(c.z>f)!==(z>f)&&Math.min(c.x,x)<T.x+2.6&&Math.max(c.x,x)>T.x-2.6){const e=T.x+((c.x+x)/2<T.x-3?-2.7:2.7);st3Walk(id,e,c.z>f?T.z+1.1:T.z-.6,{sp:o&&o.sp||c.sp,then:()=>st3Walk(id,e,c.z>f?T.z-.6:T.z+1.1,{then:()=>st3Walk(id,x,z,o)})});}
  else st3Walk(id,x,z,o);}
// they walk to the cab, each to a door, climb in, the doors shut, the engine turns over, and only then it goes
function st3TruckOut(){const T=ST3.truck;if(!T)return;T.st='board';for(const id of ['pip','mae']){const c=ST3.cast[id];if(!c)continue;c.board=1;c.heel=c.trail=null;if(id==='mae'&&ST3.cast.pip)st3Round(id,T.x+1.1,T.z+1.3,{sp:2.9,face:'W',then:()=>{T.next=1;}});else st3GetIn(id);}}   // one door: she waits behind him
function st3GetIn(id){const T=ST3.truck;if(T)st3Round(id,T.x+ST3_DOOR[id],T.z+ST3_TS,{sp:2.9,face:'N',then:()=>{st3Off(id);T.brd[id]=.001;SFX.click&&SFX.click();}});}
const st3Groc=()=>{if(S.room||typeof cut3Groc==='undefined'||!st3Has()||!(st3Is('lesson')||st3Is('kindling')||st3Is('will')||st3Is('night1')))return null;const o=st3At('farmhouse','step');return {x:o.x+cut3Groc.x,z:o.z+cut3Groc.z};};   // the crate of groceries stays where the scene showed it, till the night (you've had it in by then)
function st3TruckTick(dt){const T=ST3.truck;if(!T||!T.st){veh3Drop('coyle');return;}veh3Get('coyle','out');T.t+=dt;
  if(T.st==='board'){for(const id in T.brd){T.brd[id]+=dt;if(T.brd[id]>1.25){delete T.brd[id];T.in[id]=1;SFX.thud&&SFX.thud(0,.16);}}if(T.next&&T.in.pip&&ST3.cast.mae){T.next=0;st3GetIn('mae');}if(T.in.mae&&!Object.keys(T.brd).length&&!ST3.cast.pip){T.st='start';T.t=0;}return;}
  if(T.st==='start'){if(T.t>.6&&!T.on){T.on=1;SFX.engineStart&&SFX.engineStart();}if(T.t>2.1){T.st='roll';T.t=0;}return;}
  const K=T.way||(T.way=st3TruckWay(T)),hit=!S.room&&[...Array(14+Math.round(T.v*2))].some((_,i)=>{const q=cut3On(K,T.s-1+i*.3);return Math.hypot(P.x-q[0],(P.z-.2)/.75-q[1])<1.15;});   // you're standing in its way: it waits, and says so
  if(hit){T.v=Math.max(0,T.v-dt*11);if(!T.v&&performance.now()-(T.hn||0)>4000){T.hn=performance.now();SFX.horn&&SFX.horn();}}else T.v=Math.min(cut3Slow(K,T.s,7),T.v+dt*1.9);
  T.s+=T.v*dt;const a=cut3On(K,T.s-1.35),b=cut3On(K,T.s+1.35);T.x=(a[0]+b[0])/2;T.z=(a[1]+b[1])*.375;T.yaw=(Math.atan2(b[1]-a[1],b[0]-a[0])*180/Math.PI+360)%360;   // (both axles on the line)
  if(S.room||!onScreen(T.x,T.z,150)||T.s>K.L-2)ST3.truck=null;}
// its way: off to the left over the grass, round into the lane, down it to the road and away to the west, one line without a corner in it (cut3scenes.js, cut3Curve)
function st3TruckWay(T){const R=T3.ways.find(w=>w[0]==='road')[1].filter(p=>p[0]<-21&&p[0]>-120).sort((a,b)=>b[0]-a[0]).map(p=>[p[0]-.5,p[1]-.5]),K=cut3Curve([[T.x+9,T.z],[-23.6,T.z],[-22.5,2.7],[-21.6,6.4],[-21.5,9.6],...R],1.5);T.s=cut3Near(K,T.x,T.z);return K;}
// the truck: vehicles3.js draws it, with who sits in it and who is getting in
const st3TruckDraw=(g,X,Y,T)=>veh3Truck(g,X,Y,T);
function st3HaleGoes(){ST3.near.left=1;const c=ST3.cast.hale;if(!c)return;const a=ST3_P.lane();st3Walk('hale',a.x,a.z+9,{sp:4.2,away:true,fix:1});}
function st3CrowsUp(){const p=ST3_P.post();for(let i=0;i<5;i++)setTimeout(()=>SFX.caw&&SFX.caw(i%2?.3:-.3),i*130);setTimeout(()=>{ST3.crows=[];for(let i=0;i<14;i++)ST3.crows.push({x:p.x+(Math.random()-.5)*3,z:p.z+(Math.random()-.5)*1.4,h:30+Math.random()*30,vx:(Math.random()-.5)*7,vz:-2-Math.random()*3,vh:50+Math.random()*50,t:0,ph:Math.random()*6});},350);}

// ---- Everett's map, on paper
function st3MapNote(done){ST3.busy=true;ST3.note=done;openNote('<canvas class="mp3" aria-label="Everett’s map of the valley, in pencil and crayon. A tall thin man stands on the hill behind your farm."></canvas>','Fold it up',()=>{ST3.busy=false;const d=ST3.note;ST3.note=null;d&&d();});const cv=$('noteText').querySelector('canvas');if(cv)tk3Map(cv);}
function st3Book(){const s=st3S();let now='';const g=ST3.b?st3Goal():null;if(g&&g[1]&&s.f.book)now=g[1].replace(/ (Press X, or right-click\.|Tap it\.|Press A\.)$/,'');SFX.page&&SFX.page();openNote(tk3BookHtml(s,now),'Close the book',()=>{});}

// ---- talking: when the story has the line
const ST3_SAME='“It’ll let you go after the Harvest.”';
function st3Talk(n){if(!st3Has())return false;const s=st3S(),f=s.f,id=n.def.id,b=ST3.b&&ST3.b.id;
  if(b==='wake'&&TK3_WAKE[id]){const k='hi_'+id,first=!f[k];const L=TK3_WAKE[id];tk3Say([{w:id,t:L[first?0:1],x:first?'sad':'neutral'}],()=>{if(first&&st3Hi()<3){f[k]=1;ST3.t=0;SFX.page&&SFX.page();st3Save();}});return true;}
  if(b==='follow'&&(id==='mae'||id==='pip')){const L=id==='mae'?['“Down the stairs and left. You can’t miss it. It’s the one with everybody in it.”','“Watch the third step. Everybody means to fix it.”']:['“I’m allowed to stand on the counter today. Because of the crowd.”','“That’s the garage. That’s the post office. That’s a dog.”'];const k='fo_'+id;f[k]=(f[k]||0)+1;tk3Say([{w:id,t:L[(f[k]-1)%2]}]);return true;}
  if(b==='towed'&&id==='hollis'){tk3Say([{w:id,t:'“Nothing wrong with her. That’s what bothers me.”',x:'think'},{w:id,t:'“Ask at the store. She’ll tell you the same.”'}]);return true;}
  if(b==='towed'&&id==='mae'){tk3Say([{w:id,t:'“You tried the road.” She puts the kettle on without asking.',x:'sad'},{w:id,t:ST3_SAME},{t:'She says it to the kettle.'},{w:id,t:'“Take Agnes that kindling while you’re here. She’ll give you soup. Let her.”',x:'happy'}],()=>st3Go('agnes3'));return true;}
  if(b==='agnes3'&&id==='agnes'){const has=(typeof inv==='function'&&inv('kindling')>0);if(!has){tk3Say([{w:id,t:'“He did my kindling every October, before the frost.”'},{w:id,t:'“There’s no hurry, dear. It’s only that it’s October.”'}]);return true;}
    const after=()=>{takeInv('kindling');s.kept.agnes=S.day;st3Odd('same');try{addFriend('agnes',100);}catch(e){}st3Card('One','The Funeral',()=>st3Go('promises'));};
    if(v3Has('cut3')&&typeof CUT3!=='undefined'&&CUT3.scenes.after_harvest)st3Scene('after_harvest',after);
    else tk3Say([{w:id,t:'“Oh. You tied it the way he did.”',x:'cry'},{w:id,t:'“You went out on the road this morning. I saw you go by. And then I saw you go by.”',x:'think'},{w:id,t:ST3_SAME,x:'neutral',ev:'same'},{t:'She goes on looking at you. She doesn’t seem to know she’s stopped talking.'}],after,{});return true;}
  return false;}
function st3Card(k,t,done){ST3.card=performance.now()+2600;try{const c=$('chCard');c.querySelector('.k').textContent='Chapter '+k;c.querySelector('.t').textContent=t;c.classList.remove('on');void c.offsetWidth;c.classList.add('on');SFX.bell&&SFX.bell();setTimeout(()=>c.classList.remove('on'),5200);}catch(e){}done&&done();}

// ---- night one: the lamp, a train a long way off, and the morning
function st3Whistle(){if(!A.ok)return;for(const [d,l] of [[0,1.5],[1.9,2.6]])for(const f of [311,370,466])A.tone(f,l,'triangle',.026,{delay:d,slide:f*.985,filter:['lowpass',900],verb:true});for(let i=0;i<16;i++)A.hiss(.12,.012,'lowpass',420,{delay:2.6+i*.32});}
function st3Sleep(){const s=st3S(),b=ST3.b&&ST3.b.id;
  if(b&&ST3.b.i<ST3_BY.bed.i){st3Say(S.hour<17?'Not in the middle of the day.':'Not yet. Somebody’s coming up the lane.',2.4);return true;}
  if(b==='bed'){if(!st3Lit()){st3Say('The lamp first. It was in the paper.',2.6);return true;}
    S.mode='trans';ST3.hush=performance.now()+9000;fade(1);v3Tell('night');const el=st3Black();setTimeout(()=>{el.textContent='Two in the morning.';el.style.opacity=1;st3Whistle();},1500);setTimeout(()=>{el.textContent='A train, a long way off.';},3600);setTimeout(()=>{el.style.opacity=0;},5600);
    setTimeout(()=>{el.remove();const d=ST3_P.door();newDay(' ',[d.x,d.z+1.3]);S.hour=6.3;st3Odd('train');st3Go('prints');fade(0);S.mode='play';v3Tell('dawn',{day:S.day});setTimeout(st3Save,700);},6400);return true;}
  return false;}
function st3Black(){const e=document.createElement('div');e.id='st3black';e.style.cssText='position:fixed;inset:0;display:grid;place-items:center;z-index:70;color:#d6c8a8;font:18px "Hollow Pixel",monospace;letter-spacing:.06em;opacity:0;transition:opacity .9s;pointer-events:none;text-align:center;padding:0 20px';document.body.appendChild(e);return e;}
// the ring of prints in the dew: round the house, and it stops under the lit window
const st3PrintEnd=()=>{const w=ST3_P.window();return {x:w.x,z:w.z+.75};};
function st3Prints(){const d=ST3_P.door(),w=st3PrintEnd(),L=[],cx=d.x,cz=d.z-1.9,rx=5.2,rz=4.1;const a0=Math.atan2((w.z+1.2-cz)/rz,(w.x+.6-cx)/rx);for(let i=0;i<46;i++){const a=a0+.35+i/46*(Math.PI*2-.5);L.push([cx+Math.cos(a)*(rx+(i%2?.16:-.16)),cz+Math.sin(a)*(rz+(i%2?.16:-.16)),a]);}
  const l=L[L.length-1];for(let i=1;i<=4;i++)L.push([l[0]+(w.x-l[0])*i/4+(i%2?.12:-.12),l[1]+(w.z-l[1])*i/4,0]);L.push([w.x-.14,w.z,9],[w.x+.14,w.z,9]);return L;}

// ---- a new game
function st3Fresh(){Object.assign(S,{day:1,hour:9.8,coins:12,water:0,sel:'turnip'});for(const k in S.seeds)S.seeds[k]=0;S.basket=[];S.v3=Object.assign({v:1},{story:null});ST3.cast={};ST3.near={};ST3.turn=0;ST3.truck=null;st3Quiet();}
function st3Start(){if(ST3.begun)return;ST3.begun=true;try{if(typeof KP!=='undefined'){KP.started=true;KP.base=Math.max(Date.now(),KP.last+1);}}catch(e){}
  $('title').hidden=true;if($('creator'))$('creator').hidden=true;try{if(typeof FOG!=='undefined'){delete S.fog;delete S.fogId;FOG.g=null;FOG.sid='';}}catch(e){}
  applyLook();st3Fresh();S.storm=false;S.paused=false;S.room=null;H.vis=false;H.state='gone';P.anim=null;$('skip').hidden=true;fade(0);S.mode='play';$('hud').hidden=false;$('buttons').hidden=false;ui.obj.hidden=false;v3Tell('newgame');
  const s=st3S();if(ST3.bday)s.bday=ST3.bday;if(ST3.skip){st3Skipped();return;}
  s.step='funeral';s.beat='up';const p=ST3_P.start();P.x=p.x;P.z=p.z;if(v3Has('cut3'))st3Scene('drive_in',()=>{st3Go('up');st3Wait();});else{st3Go('up');st3Wait();}}
// the birthday on a controller: A takes hold of the month or the day, up and down turn it, A or B lets go
function st3PadBd(){if(typeof gpNav!=='function')return;const mine=()=>{const e=GP.typing;return e&&/^st3(Mo|Dy)$/.test(e.id)&&document.activeElement===e?e:null;},_n=gpNav,_a=gpA;
  gpNav=function(dx,dy){const e=mine();if(!e)return _n.apply(this,arguments);const n=e.options.length;e.selectedIndex=(e.selectedIndex+(dy||dx)+n)%n;e.dispatchEvent(new Event('change',{bubbles:true}));SFX.click&&SFX.click();};
  gpA=function(){const e=mine();if(e&&GP.focus===e){e.blur();GP.typing=null;return;}return _a.apply(this,arguments);};}
// "Skip the opening": noon of the first day, with everything the evening gives already given or done: his tools, the nine squares dug, sown and
// watered, the lamp lit, the book read and written in, the will, the kindling split and tied. Nothing later asks for what you never had
function st3Skipped(){const s=st3S();S.hour=12;S.water=S.waterMax;S.seeds.turnip=0;st3ClearNine();for(const t of st3Nine()){t.tilled=true;t.crop={type:'turnip',stage:0,growth:0,watered:true,pop:0};}S.everTilled=S.everPlanted=S.everWatered=true;
  if(typeof kp3SetLit==='function')kp3SetLit(1,true);st3Odd('light','crows','tall','said','turned');s.f.turned=1;ST3.turn=1;
  s.tools={hoe:1,can:1,pick:1,axe:1};Object.assign(s.f,{map:1,note:1,stove:1,lamp:1,book:1,will:1,free:1,skipped:1,wake:1,logs:5,tied:1});S.readLetter=true;S.coins+=20;addInv('watch3',1);addInv('kindling',1);try{S.friend.mae=100;}catch(e){}
  const d=ST3_P.door();P.x=d.x;P.z=d.z+1.4;P.dir='S';P.fx=0;P.fz=1;st3Go('bed');st3Wait(()=>st3Say('Noon. The will’s been read. The farm is yours, if you keep it through the Harvest.',4.5));}

// ---- the old story never runs
function st3Quiet(){S.tut=S.tut||{done:{}};S.tut.off=true;S.introDrive=true;S.foundCabin=true;S.visitedTown=true;S.knOld=true;S.kn=S.kn||{};S.odd={scare:1,prints:1};S.cat='home';try{cat.vis=false;}catch(e){}S.readLetter=!!st3S().f.note;
  S.night=S.night||{};S.night.phone=S.night.horn=1;for(const o of OBJ)if(o.kind==='wreck')o.hide=true;placeScarecrow(1);st3Pit();ST3.wet=undefined;}
const ST3_MUTE=/brown squares by the cabin|^Help wanted|scarecrow|Tithe|^The bell\b|church bell|Every curtain|Grandpa’s cabin|lantern is lit|peddler|Whiskers|Ward Candle|soil is dry again|in the dirt at 2|^Grandpa’s farm|wrapped around the oak/i;
function st3Strip(){if(ST3.stripped===interact.length)return;const at=[[crossPos.x+.6,crossPos.z+2.6],[boardPos.x,boardPos.z+.4],[tsPos.x,tsPos.z+.4],[farmSignPos.x,farmSignPos.z+.4],[carPos.x-.8,carPos.z+3.4],[pumpPos.x,pumpPos.z+.6],[boothPos.x,boothPos.z+.7]];
  for(const f of (typeof finds!=='undefined'?finds:[]))at.push([f.x,f.z]);for(const a of altars)at.push([a.x,a.z+.5]);
  for(let i=interact.length-1;i>=0;i--){const it=interact[i];if(it.v3)continue;if(it.story===true||it.cat||at.some(a=>Math.abs(a[0]-it.x)<.02&&Math.abs(a[1]-it.z)<.02))interact.splice(i,1);}ST3.stripped=interact.length;}
// a cold stove is only good for kicking: what else can be done at it waits till it's lit
// a room's doorway: you can tap it, or the marker over it, or the dark just past it, and you walk out; X does it too when the goal points there
const st3DoorAt=()=>{const R=S.room&&ROOMS[S.room];return R&&R.door!==undefined?{x:R.ox+R.door,z:R.oz+R.d-.35,end:R.oz+R.d}:null;};
const st3AtDoor=p=>{const d=st3DoorAt();return !!(p&&d&&Math.hypot(p.x-d.x,p.z-d.z)<.15);};
function st3Leave(){P.fx=0;P.fz=1;P.dir='S';leaveRoom();}
const ST3_OUT={v3:1,r:.7,on:()=>!!S.room,label:()=>'Go out',ok:()=>true,act:()=>st3Leave()};
const ST3_NEAR=new Set(['earth','house','tools','split','bed']);
function st3Cold(){const p=st3Stove();for(const it of interact){if(it.v3||it.v3cold||Math.hypot(it.x-p.x,it.z-p.z)>1.1)continue;const on=it.on;it.v3cold=1;it.on=function(){return !(st3Has()&&!st3S().f.stove)&&(!on||on.apply(this,arguments));};}}
function st3Use(o){const g=o.at;delete o.at;o.v3=1;o.dyn=true;o.ok=o.ok||(()=>true);Object.defineProperties(o,{x:{get(){const p=g();return p?p.x:1e6;}},z:{get(){const p=g();return p?p.z:1e6;}}});interact.unshift(o);}
function st3Notice(ev,d){if(ST3['n_'+ev]===S.day)return;ST3['n_'+ev]=S.day;v3Tell(ev,d);}

// ---- a friend whose game is on the other story: the two valleys aren't the same place, so nobody comes in half-way. A knock says which story its game is on, and
// a host on the other one says no before the friend is named, counted or given a cabin. (sent a farm of today's by a host who doesn't know this yet: the same card)
function st3Other(host,neu){if(HOST.role!=='guest'||HOST.joined||$('st3Other'))return;const c=HOST.code;HOST.role=null;S.mode='paused';S.paused=true;
  if(HOST.fromCont)try{sessionStorage.setItem('hollowContOffline',c);}catch(e){}   // (Continue goes to your own farm next, not back here)
  const e=document.createElement('div'),b=document.createElement('b'),p=document.createElement('div'),k=document.createElement('button');e.id='st3Other';e.setAttribute('data-modal','');
  e.style.cssText='position:fixed;left:50%;top:40%;transform:translate(-50%,-50%);z-index:90;width:min(400px,88vw);box-sizing:border-box;padding:18px;text-align:center;font:15px/1.45 "Hollow Pixel",monospace;color:#f4e6c8;background:#2a1a0e;box-shadow:0 0 0 2px #1a0e06,inset 0 0 0 2px #b8521c,6px 6px 0 rgba(0,0,0,.4)';
  b.style.color='#ffd27a';b.textContent=(clean(host)||'The host')+(neu?' is playing the new story.':' is playing the old story.');p.style.cssText='margin:8px 0 14px';p.textContent=neu?'Your game is on the old one, so the two farms don’t match. Open the new story, then join again.':'Your game is on the new one, so the two farms don’t match. Open the old story, then join again.';
  k.className='btn';k.textContent='Back to the title';k.onclick=()=>location.reload();e.append(b,p,k);document.body.appendChild(e);k.focus();}
{const _hw=hostWire;hostWire=function(){const r=CO.room,neu=V3.on;if(r&&r.on&&r.emit&&!r.st3){r.st3=1;const on=r.on,em=r.emit,other=m=>HOST.role==='host'&&m&&!m.isMe&&!!(m.data&&m.data.v3)!==neu;
    on.call(r,'no3',m=>{if(m&&!m.isMe&&m.data)st3Other(m.data.host,!!m.data.neu);});
    on.call(r,'hello',m=>{if(other(m))em.call(r,'no3',{host:NAME()||'',neu},m.peer);});
    r.on=function(t,f){return on.call(r,t,t==='hello'?function(m){return other(m)?undefined:f.apply(this,arguments);}:f);};
    if(neu)r.emit=function(t,d,...k){return em.call(r,t,t==='hello'?Object.assign({v3:1},d):d,...k);};}
  return _hw.apply(this,arguments);};}
if(V3.on){
  {const _as=applySnap;applySnap=function(data){if(HOST.role==='guest'&&!HOST.joined&&!(data&&data.S&&data.S.v3)){st3Other(HOST.hostName,false);return;}return _as.apply(this,arguments);};}
  // Caitlyn at her counter is somebody: you can't stand where she's standing
  {const _co=collide;collide=function(p,r){const q=_co.apply(this,arguments),c=S.room==='store'&&ST3.cast.mae;if(c&&!c.go&&!c.trail&&c.z<ROOMS.store.oz+2.6){const dx=p.x-c.x,dz=p.z-c.z,d=Math.hypot(dx,dz),R=(r||.3)+.3;if(d<R){if(d<.01)p.z=c.z-R;else{p.x=c.x+dx/d*R;p.z=c.z+dz/d*R;}}}if(S.room||p!==P||!st3Has())return q;const T=ST3.truck,G=st3Groc();for(const [o,w,h,m] of [[T,2,.36,.22],[G,.4,.12,-.05]])if(o){const R=r||.3,dx=p.x-o.x,dz=p.z-o.z-m,ox=w+R-Math.abs(dx),oz=h+R-Math.abs(dz);if(ox>0&&oz>0){if(oz<ox)p.z+=dz<0?-oz:oz;else p.x+=dx<0?-ox:ox;}}return q;};}   // (and her truck and the crate are solid)
  // ---- your look, kept beside the rebuild's own save (save.js): today's farm keeps the look it has. Until you've made someone here, the maker
  // opens on a woman, who has the redrawn art (sh1.js gives her its costume); every body and every piece is there to pick
  {const K='hollowLook'+ACCT_SUFFIX,V=K+'|v3',set=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k===K&&this===localStorage&&v===JSON.stringify(S.look))k=V;return set.call(this,k,v);};
    let raw=null;try{raw=JSON.parse(localStorage.getItem(V)||'null');}catch(e){}for(const k of Object.keys(S.look))delete S.look[k];Object.assign(S.look,LOOK_DEF,raw||{gender:'w',body:'f'});S.look.w=raw&&raw.w&&raw.w.v?wdClean(raw.w):wdMigrate(Object.assign({},LOOK_DEF,raw||{}));wdSync();applyLook();}
  Object.assign(ITEMS,{kindling:{name:'Bundle of kindling',desc:'Five logs, split small and tied. For Agnes, before the frost.',icon:'wood'},watch3:{name:'Grandpa’s pocket watch',desc:'Stopped at two o’clock. It won’t wind.',icon:SPR.icon32_watch?'watch':'iron'}});
  const beat=id=>()=>st3Has()&&!!ST3.b&&ST3.b.id===id&&!ST3.busy;
  // ---- what can be used, and when
  st3Use({at:ST3_P.grave,r:3,on:beat('earth'),label:()=>'Drop earth',act(){const g=ST3_P.grave();faceTo(g.x,g.z);st3Pose('plant',.9,()=>{SFX.plant&&SFX.plant();burst(g.x+(P.x-g.x)*.25,g.z+.1,16,'#5a4030',.9,.7,2);setTimeout(()=>SFX.thud(0,.14),260);st3S().f.earth=1;setTimeout(()=>{if(ST3.b.id==='earth')st3Go('chin');},1100);});}});
  if(!st3Mark('coyle_store','door')){ROOMS.store.out={x:PLACES.coyle_store[0],z:PLACES.coyle_store[1]+.7};
    st3Use({at:ST3_P.store,r:1.5,on:()=>st3Has()&&!S.room&&Math.hypot(tbDoor('store')[0]-ST3_P.store().x,tbDoor('store')[1]-ST3_P.store().z)>1,label:()=>'Enter',act(){enterRoom('store');}});}
  st3Use({at:ST3_P.door,r:1.6,on:()=>st3Has()&&!S.room&&!st3S().f.note,label:()=>st3Done('wake')?'Read note':'Locked',act(){if(!st3Done('wake')){st3Say('Locked. There’s a note on it. It’ll keep till after.',2.4);return;}
    SFX.page&&SFX.page();openNote('<p style="font-size:1.25em">Kick the stove. E.</p>','Go in',()=>{st3S().f.note=1;S.readLetter=true;enterRoom('cabin');});}});
  st3Use({at:()=>st3Stove(),r:1.4,on:()=>st3Has()&&S.room==='cabin'&&!st3S().f.stove,label:()=>'Kick the stove',act(){const p=st3Stove();faceTo(p.x,p.z);SFX.thud(0,.5);cam.shake=Math.max(cam.shake,.35);
    setTimeout(()=>{SFX.ignite&&SFX.ignite();burst(p.x,p.z+.3,18,'#ff9a40',1.1,.9,2);st3S().f.stove=1;st3Say('It sulks. Then it catches.',2.4);st3Save();},420);}});
  st3Use({at:()=>st3LampAt(),r:1.5,on:()=>st3Has()&&S.room==='cabin'&&!v3Has('keep3')&&!st3Lit()&&!!st3S().f.stove,label:()=>'Light the lamp',act(){SFX.ignite&&SFX.ignite();st3S().f.lamp=1;v3Tell('lamp',{lit:true});st3Say('The lamp in the window. It looks out at the hill.',2.8);st3Save();}});
  st3Use({at:()=>st3Table(),r:1.5,on:()=>st3Has()&&S.room==='cabin',label:()=>'Order book',act(){const f=st3S().f;if(f.book){st3Book();return;}{const p=st3Table();faceTo(p.x,p.z);}
    tk3Say([{t:'His cup is still on the table. The tea’s gone cold.'},{t:'Beside it, a green order book, soft at the corners.'}],()=>{f.book=1;SFX.page&&SFX.page();ST3.busy=true;openNote(tk3BookHtml(st3S(),''),'Keep it with you',()=>{ST3.busy=false;ST3.t=0;st3Save();st3Say(TOUCH?'Your order book is in the menu, under Journal.':'Your order book: press J.',3);});});}});
  st3Use({at:()=>st3Rm('cabin',(ROOMS.cabin.door||3)-1.3,(ROOMS.cabin.d||6)-.5),r:.4,on:()=>st3Has()&&S.room==='cabin'&&!st3S().f.hook&&!st3AtDoor(st3Goal()[2]),label:()=>'Look',act(){st3S().f.hook=1;tk3Say([{t:'A coat hook by the door, with nothing on it. The wall is paler where a coat used to hang.'}]);}});
  st3Use({at:ST3_P.shed,r:1.7,on:beat('tools'),label:()=>'Take his tools',act(){const s=st3S();s.tools={hoe:1,can:1,pick:1,axe:1};S.water=0;SFX.coin&&SFX.coin();try{syncSlots();renderHotbar();}catch(e){}st3Say('His hoe, his can, his axe and his pick. The handles are worn to somebody’s hands.',3.6);st3Go('grow');}});
  // the thing the goal line asks for comes first, whichever way you face: anywhere you can stand near it, X (or the button) is that and not the
  // desk, the bed or the chair beside it. Without this you had to look straight at the middle of the table from more than a pace off
  {const _c=computeContext;computeContext=function(){if(performance.now()<(ST3.card||0)&&st3Has())return {label:'',ok:false,act:()=>{}};const c=_c.apply(this,arguments);if(!st3Has()||S.mode!=='play'||ST3.busy||!ST3.b)return c;const g=st3Goal()[2];if(!g)return c;const d=Math.hypot(P.x-g.x,P.z-g.z);
    if(st3AtDoor(g))return d<1.3?{label:'Go out',ok:true,act:st3Leave}:c;if(!ST3_NEAR.has(ST3.b.id)&&!(ST3.b.id==='promises'&&S.room==='cabin')&&!(ST3.b.id==='agnes3'&&inv('kindling')<1))return c;if(d>3.3)return c;
    const L=S.room==='cabin'?st3LampAt():null,lamp=!!L&&Math.hypot(L.x-g.x,L.z-g.z)<.1;let best=null,bd=.6;for(const it of interact){if(it.npc!==undefined||!it.label||(!it.v3&&!S.room)||(it.on&&!it.on()))continue;const l=it.label(),q=lamp&&/lamp/i.test(l)?0:Math.hypot(it.x-g.x,it.z-g.z)+(it.v3||l==='Sleep'?0:.3);if(q<bd){bd=q;best=it;}}
    return best&&d<Math.max((best.r||1)+.3,1.95)?{label:best.label(),ok:best.ok(),act:best.act}:c;};}
  // what today's townsfolk call out as you pass (“Lovely day for it.” by an open grave; the drawing) is not this story's
  {const _o=rxOverheard;rxOverheard=function(){if(st3Has()){RX.bub.length=0;return;}return _o.apply(this,arguments);};}
  {const _t=tapTarget;tapTarget=function(wx,wz){const T=_t.apply(this,arguments),d=S.mode==='play'&&st3DoorAt();if(!d)return T;const g=st3Has()&&ST3.b&&st3AtDoor(st3Goal()[2]),dx=Math.abs(wx-d.x);if(dx>.95||wz<d.end-(g?2.1:.9)||wz>d.end+1.6)return T;
    if(T&&T.kind==='item'&&wz<d.end-.1&&!(g&&dx<.4)&&(T.it.npc!==undefined||Math.hypot(T.x-wx,T.z-wz)<.45))return T;return {kind:'item',it:ST3_OUT,x:d.x,z:d.z,r:.3,reach:.75};};}
  // out of doors, whoever stands in front of what the goal means gives way to it: a tap on the marker is the door, the note or the stump, not a word with them
  {const _t=tapTarget;tapTarget=function(wx,wz){const T=_t.apply(this,arguments);if(!T||T.kind!=='item'||T.it.npc===undefined||S.room||!st3Has()||!ST3.b||ST3.busy)return T;
    const g=st3Goal()[2];if(!g||Math.hypot(wx-g.x,(wz-g.z)*.7)>1||npcs.some(n=>n.vis&&Math.hypot(n.x-g.x,n.z-g.z)<.05))return T;   // (the goal is a person: a word it is)
    let it=null,bd=.9;for(const q of interact){if(q.npc!==undefined||!q.label||(q.on&&!q.on()))continue;const d=Math.hypot(q.x-g.x,q.z-g.z);if(d<bd){bd=d;it=q;}}
    return it?{kind:'item',it,x:it.x,z:it.z,r:Math.min(1.1,(it.r||1)*.8),reach:(it.r||1)+.3}:T;};}
  // (the block he strikes: where it stands and is drawn, one and the same thing each time)
  const ST3_BLOCK={block:1,x:0,z:0},st3Block=()=>{const p=ST3_P.stump();ST3_BLOCK.x=p.x;ST3_BLOCK.z=p.z-(v3Has('valley')?.69:0);return ST3_BLOCK;};
  const chop=()=>st3Has()&&!S.room&&!!st3S().tools.axe&&!st3S().f.tied&&!ST3.busy&&ST3.b&&ST3.b.i>=ST3_BY.split.i;
  st3Use({at:ST3_P.stump,r:1.7,on:()=>chop()&&(st3S().f.logs||0)<5,label:()=>'Chop a log',act(){const p=st3Block(),f=st3S().f;if(typeof shGo==='function'&&shGo('axe',p,()=>this.act(),0))return;faceTo(p.x,p.z);startAnim('axe',.72,null,()=>{f.logs=(f.logs||0)+1;ST3.chop=performance.now();SFX.thud(0,.4);burst(p.x,p.z-.2,12,'#d8a860',1.4,.9,2);if(f.logs>=5)st3Save();});}});
  st3Use({at:ST3_P.stump,r:1.7,on:()=>chop()&&(st3S().f.logs||0)>=5,label:()=>'Tie the kindling',act(){st3S().f.tied=1;addInv('kindling',1);SFX.plant&&SFX.plant();st3Say('A bundle of kindling, for Agnes.',2.6);if(ST3.b.id==='split')st3Go('dusk');else st3Save();}});
  st3Use({at:()=>st3PrintEnd(),r:1.7,on:beat('prints'),label:()=>'Look',act(){tk3Say([{t:'They go all the way round the house. They’re about your size.'},{t:'They stop here, under the window, side by side. The lamp is still lit.'},{t:'Nothing leads up to the house. Nothing leads away.'}],()=>{st3Odd('prints');SFX.page&&SFX.page();ST3.busy=true;
    openNote(tk3BookHtml(st3S(),''),'Close the book',()=>{ST3.busy=false;st3Go('car');});const b=$('noteText');if(b)setTimeout(()=>{const h=[...b.querySelectorAll('h4')].pop();if(h)h.scrollIntoView({block:'start'});},60);});}});
  st3Use({at:ST3_P.car,r:2.4,on:beat('car'),label:()=>'Drive home',act(){SFX.engineStart&&SFX.engineStart();fade(1);const c=ST3_P.car();setTimeout(()=>{fade(0);st3Scene('road_home',()=>{const s=st3S();s.f.road=1;st3Odd('road');S.hour=Math.max(S.hour,9);P.x=c.x-.6;P.z=c.z+1.4;st3Go('towed');},{});},700);}});
  if(!v3Has('valley'))st3Use({at:ST3_P.sign,r:1.5,on:()=>st3Has()&&!S.room,label:()=>'Read',act(){st3Say('HOLLOW ACRE. E. Hollow.',2.4);}});

  {const t=$('title'),k=t&&t.querySelector('.kicker'),g=t&&t.querySelector('.tag');if(k)k.textContent='Chapter One · The Funeral';if(g)g.textContent=readSave()?'The lamp is still in the window. It’s waiting for you to light it.':'They are burying your grandfather this morning. You mean to sell the farm and be home by dark.';}
  // ---- the way in: the last lamp, the maker, the drive in
  addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('#begin'):null;if(!b||ST3.lamp||!v3Has('cut3')||/^Cancel/.test(b.textContent||''))return;e.stopImmediatePropagation();e.preventDefault();A.init&&A.init();ST3.lamp=true;$('title').hidden=true;
    let gone=false;const go=()=>{if(gone)return;gone=true;S.mode='title';wduOpen(false);};try{if(cut3Play('last_lamp',go)===false)go();}catch(x){console.error(x);go();}},true);
  // (a friend on the way into somebody's farm has no opening of their own: this page can only join, its title says so)
  const st3Joins=()=>HOST.role==='guest'||[...document.querySelectorAll('#title button')].some(b=>/^Join farm/.test(b.textContent));
  {const _sc=startCine;startCine=function(k){if(k==='intro'){if(!st3Joins())st3Start();return;}if(k==='escape')return;return _sc.apply(this,arguments);};}
  finishIntro=function(){if(ST3.begun){if(TK3.on)tk3Skip();else if(typeof cut3Skip==='function')cut3Skip();return;}
    cine=null;sub('');$('skip').hidden=true;fade(0);$('title').hidden=true;if($('creator'))$('creator').hidden=true;applyLook();S.storm=false;S.mode='play';H.vis=false;H.state='gone';$('hud').hidden=false;$('buttons').hidden=false;ui.obj.hidden=false;if(st3Joins())return;setTimeout(()=>{if(!ST3.begun)st3Start();},0);};
  {const _lg=loadGame;loadGame=function(){const r=_lg.apply(this,arguments);if(st3Has())st3Resume();else if(!st3Joins()){ST3.begun=false;st3Start();}return r;};}
  {const _o=wduOpen;wduOpen=function(edit){const r=_o.apply(this,arguments);try{let e=$('st3Row');if(!e){e=document.createElement('div');e.id='st3Row';
        const mo=['January','February','March','April','May','June','July','August','September','October','November','December'];
        e.innerHTML='<label class="bd">Birthday <select id="st3Mo" aria-label="Birthday month">'+mo.map((m,i)=>`<option value="${i}"${i===9?' selected':''}>${m}</option>`).join('')+'</select> <select id="st3Dy" aria-label="Birthday day">'+Array.from({length:31},(_,i)=>`<option>${i+1}</option>`).join('')+'</select></label><label class="sk"><input type="checkbox" id="st3Skip"> Skip the opening</label>';
        const css=document.createElement('style');css.textContent='.wdFoot:has(#st3Row){flex-wrap:wrap!important}#st3Row{display:flex;flex:1 0 100%;gap:2px 10px;flex-wrap:wrap;align-items:center;justify-content:space-between;font-size:13px;color:#f4e6c8;padding:0 2px 4px}#st3Row label{display:flex;gap:6px;align-items:center;cursor:pointer;min-height:30px}#st3Row select{font:inherit;font-size:13px;color:#f4e6c8;background:#2a1a0e;border:0;box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 3px #8a5426;padding:6px 4px}#st3Row select:focus{outline:0;box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 4px #ffd27a}#st3Row input{width:20px;height:20px;accent-color:#e8923f}';document.head.appendChild(css);
        const f=$('wdRoot').querySelector('.wdFoot');f.insertBefore(e,f.firstChild);for(const t of ['keydown','keyup','keypress'])e.addEventListener(t,x=>x.stopPropagation());
        const bd=()=>{const d=$('st3Dy'),n=[31,29,31,30,31,30,31,31,30,31,30,31][+$('st3Mo').value],v=Math.min(+d.value||1,n);if(d.options.length!==n)d.innerHTML=Array.from({length:n},(_,i)=>`<option${i+1===v?' selected':''}>${i+1}</option>`).join('');ST3.bday=[+$('st3Mo').value,+d.value];};e.addEventListener('change',()=>{bd();ST3.skip=$('st3Skip').checked;});st3PadBd();}
      e.style.display=edit?'none':'';if(!edit&&!$('cName').value)$('cName').value=['Wren','Robin','Rowan','Ash'][Math.floor(Math.random()*4)];}catch(x){console.error(x);}return r;};}

  // ---- the old story is quiet; its counters (Ward candles, diary pages, engine parts) are off the bar
  for(const k of ['iCandles','iPages','iParts']){const c=$(k)&&$(k).closest('.chip');if(c)c.style.setProperty('display','none','important');}
  sgCurrent=()=>null;sagaTick=()=>{};ruthUpdate=()=>{ruth.vis=false;ruth.on=false;};maeSay=()=>{};maeCome=()=>{};lessonsUpdate=()=>{const e=$('lesson'),m=$('maecard');if(e&&e.style.display!=='none')e.style.display='none';if(m&&m.style.display!=='none')m.style.display='none';};try{tryEv=()=>null;}catch(e){}ldGoal=r=>r;
  {const _q=st3Quiet;st3Quiet=function(){_q();st3Strip();};}
  {const _t=toast;toast=function(m){if(st3Has()&&!ST3.mine&&(performance.now()<ST3.hush||(typeof m==='string'&&(ST3_MUTE.test(m)||!m.trim()))))return;return _t.apply(this,arguments);};}
  {const _h=hollowUpdate;hollowUpdate=function(){if(st3Has()&&!v3Has('keep3')){H.vis=false;H.state='gone';H.timer=9;return 99;}return _h.apply(this,arguments);};}
  {const _p=placeScarecrow;placeScarecrow=function(){if(!V3.on)return _p.apply(this,arguments);const p=ST3_P.post();scare.x=p.x;scare.z=p.z;scare.vis=true;};}
  {const _d=drawSpr,who=new Set(st3Mourn.concat(st3Wakers).map(q=>q[0]).filter(q=>q!=='hale'));drawSpr=function(name,x,y,clip,dir,f,o){if(typeof name==='string'&&who.has(name)&&ST3.cast[name]&&(!o||(!o.ctx&&!o.flip))&&S.mode==='play'&&v3Has('cut3')&&st3Black1()){const m=SPR[name],k=m&&m.clips&&m.clips[clip]&&cut3Skin(name,'black');if(k){const w=m.clips[clip],q=k.rows[(w[dir]||w.S)[0]];if(q!==undefined){ctx2.drawImage(k.c,(f|0)*m.fw,q*m.fh,m.fw,m.fh,Math.round(x-m.ax),Math.round(y-m.ay),m.fw,m.fh);return;}}}return _d.apply(this,arguments);};}
  {const _d=drawSpr;drawSpr=function(name,x,y,clip,dir,f,o){const c=typeof name==='string'&&ST3.cast[name];if(!c||!(c.al<1)||o&&o.ctx)return _d.apply(this,arguments);const a=ctx2.globalAlpha;ctx2.globalAlpha=a*c.al;try{return _d.apply(this,arguments);}finally{ctx2.globalAlpha=a;}};}   // (into the dark of the doorway)
  // black on you for the day: the clothes you picked, in mourning colours. Your own look, and what is saved of it, is not touched
  {const _a=applyLook;applyLook=function(){if(!ST3.dark||(typeof WDU!=='undefined'&&WDU.on)||!S.look.w)return _a.apply(this,arguments);const w=S.look.w;S.look.w=st3Worn(true);try{return _a.apply(this,arguments);}finally{S.look.w=w;wdSync();}};}
  {const _s=sunState;sunState=function(){const s=_s.apply(this,arguments),w=S.room?0:ST3.wet||0;if(!s||s.lamp||w<=.02)return s;if(w>=.5)return null;s.a*=1-w/.5;return s;};}   // no sun, no thrown shadows: they fade as the grey comes
  // the drops land on the ground, under everybody; those in the air pass beside people (cut3Wx)
  {const _r=mindReflection;mindReflection=function(){const r=_r.apply(this,arguments);if(!S.room&&S.mode!=='title'&&st3Has()&&st3Drz()>0&&typeof cut3Wx==='function')cut3Wx(ctx2,{wx:'drizzle',k:st3Drz()},VW,VH,performance.now()/1000,cam.px,cam.pz,2);return r;};}
  {const _m=mindScreen;mindScreen=function(t){const k=S.room||S.mode==='title'||!st3Has()?0:ST3.wet||0;if(k>.02){const q=v=>Math.round(255+(v-255)*k);ctx2.globalCompositeOperation='multiply';ctx2.fillStyle=`rgb(${q(176)},${q(188)},${q(204)})`;ctx2.fillRect(0,0,VW,VH);ctx2.globalCompositeOperation='source-over';if(st3Drz()>0&&typeof cut3Wx==='function'){CUT3.dry=[P].concat(npcs.filter(n=>n.vis),Object.values(ST3.cast)).filter(q=>q&&q.x!==undefined).map(q=>cut3Dry(Math.round(sx(q.x)),Math.round(sz(q.z))));cut3Wx(ctx2,{wx:'drizzle',k:st3Drz()},VW,VH,performance.now()/1000,cam.px,cam.pz,1);}}return _m.apply(this,arguments);};}
  {const _d=drawSpr;drawSpr=function(name,x,y,clip,dir,f,o){if(name==='scarecrow'&&st3Has()&&!v3Has('keep3'))return ST3.turn?_d.call(this,name,x,y,'look','S',2,o):_d.call(this,name,x,y,'idle','S',f,o);return _d.apply(this,arguments);};}
  {const _a=allItemKeys;allItemKeys=function(){const k=_a.apply(this,arguments);if(!st3Has())return k;const T=st3S().tools||{};return k.filter(q=>q.startsWith('T:')?!!T[q.slice(2)]:q.startsWith('L:')?!!T.hoe:true);};}
  {const _tt=townTick;townTick=function(dt){if(!st3Has())return _tt.apply(this,arguments);if(ST3.only)return;const ids=Object.keys(ST3.cast).filter(i=>LIFE[i]);if(!ids.length)return _tt.apply(this,arguments);const sv={};for(const i of ids){sv[i]=LIFE[i];delete LIFE[i];}try{return _tt.apply(this,arguments);}finally{for(const i of ids)LIFE[i]=sv[i];}};}
  sleep=function(){if(S.mode!=='play'||!st3Has()||st3Sleep())return;S.mode='trans';fade(1);v3Tell('night');setTimeout(()=>{const d=ST3_P.door();newDay(`Day ${S.day+1}.`,[d.x,d.z+1.3]);fade(0);S.mode='play';v3Tell('dawn',{day:S.day});},1500);};
  sleepEarly=function(){const s=st3S();if(ST3.b&&ST3.b.i<ST3_BY.bed.i){st3Sleep();return;}tk3Say([{t:`It’s ${fmtTime(S.hour)}. The rest of the day goes if you sleep now.`},{c:[['Stay up',[]],['Sleep',()=>{if(s.beat==='bed')S.hour=Math.max(S.hour,19.4);sleep();}]]}]);};
  collapse=function(){if(S.mode!=='play')return;S.mode='trans';fade(1);setTimeout(()=>{const d=ST3_P.door();newDay('You fell asleep on your feet. You wake in the bed, with your boots off, side by side.',[d.x,d.z+1.3]);fade(0);S.mode='play';v3Tell('dawn',{day:S.day});},1200);};
  {const _e=enterRoom;enterRoom=function(k){if(st3Has()&&S.mode==='play'){const w=st3Shut(k);if(w){SFX.thud&&SFX.thud(0,.2);st3Say(w,2.6);return;}}return _e.apply(this,arguments);};}
  {const _j=openJournal;openJournal=function(){if(!st3Has())return _j.apply(this,arguments);st3Book();};}

  // ---- one goal at a time, and a setting for it
  SET7_DEF.v3prompts=true;if(SET7.v3prompts===undefined)SET7.v3prompts=true;SET7_GK.gameplay.push('v3prompts');
  {const _r=set7Rows;set7Rows=function(g){const R=_r.apply(this,arguments);if(g==='gameplay')R.splice(2,0,{k:'v3prompts',type:'toggle',label:'Story prompts',sub:'The small line and the marker that say where to go next'});return R;};}
  let gc=null,gt=0;ST3.goal=()=>{const now=performance.now();if(!gc||now-gt>120||ST3.gb!==ST3.b){gt=now;ST3.gb=ST3.b;try{gc=st3Goal();}catch(e){console.error(e);gc=['','',null];}}return gc;};
  objective=function(){if(!st3Has()||SET7.v3prompts===false||!ST3.b)return ['','',null];const g=ST3.goal();return [g[0],g[1],g[2]||null];};

  // ---- the clock, the people and the beat, every frame
  {const _u=update;update=function(dt){if(st3Has()){if(!S.dusk&&S.hour>=17.95){S.dusk=true;st3Notice('dusk');}if(!S.bellRung&&S.hour>=19.98){S.bellRung=true;SFX.bell();st3Notice('night');}}
    const r=_u.apply(this,arguments);if(st3Has()){st3Dress();st3Wet(dt);}if(!st3Has()||S.mode!=='play')return r;const b=ST3.b,f=st3S().f;ST3.t+=dt;
    if(b&&b.h&&!(b.id==='bed'&&f.free&&S.hour<19)){if(S.hour<b.h[0])S.hour=Math.min(b.h[0],S.hour+dt*.22);if(S.hour>b.h[1])S.hour=b.h[1];}
    if(ST3.only)for(const n of npcs)if(!ST3.cast[n.def.id]){n.vis=false;n.loc='v3off';n.route=null;}
    st3CastTick(dt);st3TruckTick(dt);
    if(b&&b.tick&&!ST3.busy&&!TK3.on&&!S.paused)try{b.tick(dt);}catch(e){console.error('v3 beat '+b.id,e);}
    const hide=SET7.v3prompts===false;if(ui.obj.hidden!==hide)ui.obj.hidden=hide;return r;};}

  // ---- what the story puts in the world
  const px=(x,y,w,h,c)=>{ctx2.fillStyle=c;ctx2.fillRect(Math.round(x),Math.round(y),w,h);};
  {const _mg=mindGround;mindGround=function(){const d0=S.day;if(st3Has()&&d0===2)S.day=2.5;try{_mg.apply(this,arguments);}finally{S.day=d0;}if(!st3Has()||S.room)return;const s=st3S(),g=ST3_P.grave();
      if(onScreen(g.x,g.z,120)&&ST3.pit){const c=st3GraveArt(s.step==='funeral',!!s.f.earth);ctx2.drawImage(c,Math.round(sx(g.x)-c.width/2),Math.round(sz(g.z)-c.height/2));}
      else if(onScreen(g.x,g.z,120)){const X=sx(g.x),Y=sz(g.z);const open=s.step==='funeral';
        px(X-35,Y-16,70,32,'#4a3a26');px(X-32,Y-19,64,38,'#4a3a26');for(let i=0;i<26;i++){const a=i*2.4;px(X+Math.cos(a)*(27+(i*7)%9),Y+Math.sin(a)*(13+(i*5)%6),3,2,i%3?'#5c482e':'#3a2c1c');}
        if(open){px(X-27,Y-12,54,25,'#120d0a');px(X-27,Y-12,54,4,'#2a1f16');px(X-22,Y-6,44,15,'#6a4426');px(X-22,Y-6,44,3,'#8a5c34');px(X-22,Y+7,44,2,'#3a2414');px(X-2,Y-4,3,10,'#c8a860');px(X-6,Y-2,11,2,'#c8a860');if(s.f.earth)for(let i=0;i<14;i++)px(X-14+(i*11)%27,Y-4+(i*7)%10,3,2,'#4a3424');}
        else{px(X-26,Y-11,52,22,'#5c482e');px(X-23,Y-13,46,24,'#6a5436');for(let i=0;i<18;i++)px(X-22+(i*13)%44,Y-10+(i*7)%19,3,1,'#4a3a26');for(let i=0;i<7;i++)px(X-9+(i*5)%18,Y-4+(i*3)%7,3,3,['#e8e0d0','#d8a848','#b84a3a'][i%3]);}}
      if(ST3.b&&ST3.b.id==='grow'){const t0=performance.now()/500;for(const t of st3Nine()){if(t.crop&&(t.crop.watered||t.crop.stage))continue;const X=sx(t.x-.5),Y=sz(t.z-.5);if(!onScreen(t.x,t.z,40))continue;ctx2.strokeStyle=`rgba(255,226,150,${(.34+.12*Math.sin(t0)).toFixed(2)})`;ctx2.lineWidth=1;ctx2.strokeRect(Math.round(X)+1.5,Math.round(Y)+1.5,29,29);}}
      if(S.day===2&&S.hour<11&&st3Done('night1')){const a=Math.min(1,Math.max(0,(11-S.hour)/2))*.55;for(const [x,z,an] of st3Prints()){if(!onScreen(x,z,30))continue;const X=sx(x),Y=sz(z);ctx2.fillStyle=`rgba(16,24,22,${a.toFixed(2)})`;const v=an===9||Math.abs(Math.cos(an))>.7;ctx2.fillRect(Math.round(X)-(v?2:3),Math.round(Y)-(v?4:2),v?4:7,v?6:4);ctx2.fillRect(Math.round(X)-(v?2:-5),Math.round(Y)+(v?3:-2),v?4:2,v?2:4);}}};}
  {const _ld=lifeDrawables;lifeDrawables=function(D,t){_ld.apply(this,arguments);if(!st3Has())return;const s=st3S(),b=ST3.b;
      // (what they'd hold, an umbrella, a mug, a plate, c.hold, isn't drawn: nobody's sheet has the pose that holds it, and nothing is ever drawn beside a hand)
      if(!S.room){const T=ST3.truck;if(T&&onScreen(T.x,T.z,160))D.push({z:T.z+.55,mind:1,draw(){const q=van3Px(T);st3TruckDraw(ctx2,q[0][0]-cam.px+(VW>>1),q[1][0]-cam.pz+Math.round(VH*.56)+(T.on?Math.round(Math.sin(t*30)*(T.v?1:.6)):0),T);}});
        const gr=st3Groc();if(gr&&onScreen(gr.x,gr.z,40)&&!(typeof CUT3!=='undefined'&&CUT3.cur&&CUT3.cur.id==='hoe_seed_water'))D.push({z:gr.z,mind:1,draw(){cut3Groc.draw(ctx2,Math.round(sx(gr.x)),Math.round(sz(gr.z)));}});
        const q=ST3_P.stump(),bl=v3Has('valley');if(bl)q.z-=.69;if(s.tools.axe&&!s.f.tied&&onScreen(q.x,q.z,60))D.push({z:q.z,mind:1,draw(){const X=sx(q.x),Y=sz(q.z);if(!bl){shadow(X,Y,13);drawSpr('stump_oak',X,Y);}const n=s.f.logs||0;if(n<5){px(X-3,Y-23,7,13,'#6a4426');px(X-3,Y-23,7,3,'#d8b078');px(X-2,Y-22,5,1,'#b88a50');}for(let i=0;i<n;i++){px(X+17+(i%3)*6,Y-3-((i/3)|0)*4,9,3,'#c89a5c');px(X+17+(i%3)*6,Y-3-((i/3)|0)*4,9,1,'#e8c88c');}}});
        if(b&&b.id==='car'||b&&(b.id==='towed'||b.id==='prints')){const c=ST3_P.car();if(onScreen(c.x,c.z,130))D.push({z:c.z+.6,mind:1,draw(){veh3Draw(ctx2,'red',sx(c.x),sz(c.z)+22,{yaw:0});}});}
        if(ST3.pit){const h=CUT3.sets.churchyard.props.find(q=>q.draw&&q.x>6),p=st3By(5.4,-2.7);if(h&&s.step==='funeral'&&onScreen(p.x,p.z,90))D.push({z:p.z,mind:1,draw(){h.draw(ctx2,Math.round(sx(p.x)),Math.round(sz(p.z)));}});}
        for(const k of ST3.crows)D.push({z:k.z+40,mind:1,draw(){const X=Math.round(sx(k.x)),Y=Math.round(sz(k.z)-k.h),u=Math.floor(t*12+k.ph)%2;px(X-1,Y,4,2,'#0c0a10');px(X-(u?5:4),Y-(u?3:-1),4,2,'#0c0a10');px(X+3,Y-(u?3:-1),4,2,'#0c0a10');}});}
      const dt=1/60;for(let i=ST3.crows.length-1;i>=0;i--){const k=ST3.crows[i];k.x+=k.vx*dt;k.z+=k.vz*dt;k.h+=k.vh*dt;if((k.t+=dt)>5)ST3.crows.splice(i,1);}
      // the marker over the place the goal means
      if(S.mode==='play'&&!S.paused&&!ST3.busy&&SET7.v3prompts!==false){const g=ST3.goal()[2];if(g&&onScreen(g.x,g.z,-8)&&!st3ToBed(g)&&!st3OnYou(g))D.push({z:1e6,mind:1,draw(){nightUI(()=>{const per=!!g.sp,X=Math.round(sx(g.x)),Y=Math.round(sz(g.z))-(per?60:44)+Math.round(Math.sin(t*4)*3);for(let i=0;i<6;i++){px(X-6+i,Y+i*2,13-i*2,2,'#1a0e06');}for(let i=0;i<5;i++)px(X-4+i,Y+1+i*2-(i?1:0),9-i*2,2,i<2?'#ffe9a8':'#f0a040');});}});}};}
  {const _ll=lifeLight;lifeLight=function(t,L){_ll.apply(this,arguments);if(!st3Has()||S.room||L<.08)return;
      if(!v3Has('keep3')&&st3Lit()){const w=ST3_P.window();glowAt(sx(w.x),sz(w.z)-26,46+Math.sin(t*7)*1.5,[255,196,112],.95*L);}};}
  v3Part('story3');window.__st3={S:st3S,go:st3Go,b:()=>ST3.b&&ST3.b.id,goal:()=>ST3.goal(),P:ST3_P,beats:ST3_BEATS.map(b=>b.id),T:ST3};}
