/* ================= the Keeper's chores and the Hollow, behind ?v3=1 (docs/STORY_V2.md §2; docs/V3_BUILD.md). Everything it keeps is in S.v3.keep.
   kp3Lamp()        {lit, oil, full}: the lamp in the farmhouse window; oil and full are hours of light
   kp3Kept(day)     whether it was kept on the night of that day
   kp3Ch()          the chapter it goes by: v3Tell('chapter',{n}) from the story, else worked out from the story's steps and the days since
   kp3LampAt()      where you stand, inside, to reach the lamp
   kp3Near()        how near it stands by day: 0 on its post, then a step closer each morning it isn't kept, 4 at the window, 5 the town (from chapter 4)
   Notices given: lamp {lit}, share {kind}, bounds {stone 1-8, n so far}, hint {id} (facing, turned, crows, whistle, prints: the first
   evening's small wrong things, once each), kept {day, ok, all} at each dawn, hollow {phase} (gone from its post, seen, near, back, caught, face, held).
   Chapter 2 is CH02.md §5 (the share decides whether it steps closer; the first walk round the stones), chapters 3 and 4 are CH03.md §5.
   Rule one, everywhere below: it is never drawn in two places in a row. It moves only while it isn't drawn at all. ================= */
const KP3={fr:0,a:0,fov:0,blind:0,gone:0,eye:0,lit:0,walk:null,w:null,h0:null,day:0,face:null,faceT:'',art:new Map(),turnAt:0,chip:null,chipK:'',fl:1,warn:0,crowT:0};
const KP3_FULL=14,KP3_DUSK=18;   // hours a full lamp burns; from dusk to six in the morning is twelve
function kp3S(){const v=v3S();let k=v.keep;if(!k||typeof k!=='object')k=v.keep={v:1};if(!k.lamp)k.lamp={lit:0,oil:KP3_FULL,can:4};if(!k.log)k.log={};if(!k.seen)k.seen={};if(!k.near)k.near=0;if(!k.miss)k.miss=0;return k;}
const kp3St=()=>{const s=V3.on&&S.v3&&S.v3.story;return s&&s.step?s:null;};
const kp3Mk=(id,mk)=>{const m=PLACE_MARKS[id],p=m&&m[mk];return p?{x:p[0],z:p[1]}:null;};
// ---- where things are: the valley's marks, else a spot beside the place itself
const KP3P={
  post:()=>kp3Mk('the_acre','post')||v3At('the_acre'),
  win:()=>{const w=kp3Mk('farmhouse','window'),h=v3At('farmhouse');return w||{x:h.x+1.5,z:h.z};},
  door:()=>kp3Mk('farmhouse','step')||{x:v3At('farmhouse').x,z:v3At('farmhouse').z+1.2},
  under:()=>{const w=KP3P.win();return {x:w.x,z:w.z+.75};}};
// the sill it stands on: from inside, the farmhouse's front wall is seen from behind, so the window on the right outside is the left one here
function kp3Sill(){const R=ROOMS.cabin;if(!R)return null;const m=SPR[R.shell||'room_cabin'],W=(m&&m.room&&m.room.windows)||[];const w=W.length?W.reduce((a,b)=>b[0]<a[0]?b:a):[(R.w||6)*.3,0];return {x:R.ox+w[0],z:R.oz};}
function kp3LampAt(){const s=kp3Sill();return s?{x:s.x+1.05,z:s.z+1.4}:null;}
// ---- the chapter
function kp3Ch(){const k=kp3S(),st=kp3St();if(k.ch)return k.ch;
  if(st&&!st3Is('ch2')&&!st3Done('ch2'))return 1;
  if(st&&!k.c2)k.c2=S.day;const b=k.c2||2;return S.day<b?1:S.day<b+5?2:S.day<b+12?3:4;}
const kp3Say=(m,t,red)=>{const T=typeof ST3!=='undefined'?ST3:null,w=T&&T.mine;if(T)T.mine=true;try{toast(m,t||3,!!red);}finally{if(T)T.mine=w;}};
function kp3Hint(id){const k=kp3S();if(k.seen['h_'+id])return;k.seen['h_'+id]=S.day;v3Tell('hint',{id});}

// ================= the lamp
function kp3Lamp(){if(!V3.on)return {lit:false,oil:0,full:KP3_FULL};const L=kp3S().lamp;return {lit:!!L.lit,oil:L.oil,full:KP3_FULL};}
function kp3Kept(day){return V3.on?!!kp3S().log[day]:false;}
// hours from now to six in the morning, counted from dusk (by day it is turned right down and burns next to nothing)
// (a better burner, and later a storm glass, make a fill last two and three nights: chap3.js says which it has. What's in the tank is counted in a plain lamp's hours)
const kp3Slow=()=>typeof cp3Slower==='function'&&cp3Slower()||1;
const kp3ToDawn=()=>S.hour<8?0:(30-Math.max(KP3_DUSK,S.hour))/kp3Slow();
// what there is to fill it with: his can under the window, then your own flasks, then the farm's chests
function kp3OilHas(){const L=kp3S().lamp;let n=L.can+(S.flasks||0);try{if(v3Has('store3')||typeof sto3Count==='function')n+=ITEMS.lamp_oil?sto3Count('lamp_oil')+inv('lamp_oil'):0;}catch(e){}return n;}
function kp3Fill(){const L=kp3S().lamp;let from='';
  if(L.can>0){L.can--;from=L.can?`Grandpa’s can. ${L.can===1?'One fill':L.can+' fills'} left in it.`:'That’s the last of Grandpa’s can. Coyle’s sells oil.';}
  else if(S.flasks>0){S.flasks--;from=S.flasks?`A flask of your own. ${S.flasks} left.`:'Your last flask.';}
  else if(ITEMS.lamp_oil&&inv('lamp_oil')>0){takeInv('lamp_oil',1);from='A jar of pressed oil.';}
  else{try{if(ITEMS.lamp_oil&&sto3Take('lamp_oil',1)>0)from='A jar of pressed oil, from the chest.';}catch(e){}}
  if(!from)return '';L.oil=KP3_FULL;SFX.refill&&SFX.refill();return from;}
function kp3SetLit(on,quiet){const L=kp3S().lamp;on=on?1:0;if(L.lit===on)return;L.lit=on;if(on&&!quiet)SFX.ignite&&SFX.ignite();KP3.chipK='';KP3.warn=0;v3Tell('lamp',{lit:!!on});}
function kp3LampAct(){const k=kp3S(),L=k.lamp,need=Math.min(KP3_FULL-1,kp3ToDawn());const sl=kp3Sill();if(sl)faceTo(sl.x,sl.z);
  // the morning after the face: wax on the glass. You notice it; it never stands in for lighting the lamp (that touch lights it, and the line comes after)
  const wax=k.seen.wax===S.day&&!k.seen.waxed,see=()=>{k.seen.waxed=1;kp3Say('A run of cold wax, down the glass. Your lamp burns oil. The wax is on the inside.',4);};if(wax&&!kp3LampWants()){see();return;}
  if(L.lit){if(L.oil>=need){kp3Say(kp3Weeps()?'It’ll burn till morning. There’s a dark ring on the sill, under it.':'It’ll burn till morning.',2.6);return;}const f=kp3Fill();kp3Say(f?'You fill the lamp. '+f:'It won’t last till morning, and there’s no oil in the house. Coyle’s sells it.',3,!f);if(!f)SFX.deny&&SFX.deny();return;}
  let f='';if(L.oil<Math.max(.3,need)&&kp3OilHas())f=kp3Fill();
  if(L.oil<.05){kp3Say('The lamp’s dry, and there’s no oil in the house. Coyle’s sells it.',3,true);SFX.deny&&SFX.deny();return;}
  kp3SetLit(1);const first=!k.seen.lit;k.seen.lit=k.seen.lit||S.day;
  kp3Say(first?'The lamp in the window. It looks out at the hill.':L.oil<need?`Lit. There’s only ${Math.max(1,Math.round(L.oil*kp3Slow()))} hours in it.`:f?'Lit, and full. '+f:'The lamp’s lit.',3);
  if(wax)setTimeout(()=>{if(S.mode==='play'&&S.room==='cabin'&&!k.seen.waxed)see();},3200);
  try{if(S.mode==='play')saveGame(true);}catch(e){}}
const kp3LampWants=()=>{const L=kp3S().lamp;return !L.lit?S.hour>=15||!!(kp3St()&&!st3Done('home')):L.oil<Math.min(KP3_FULL-1,kp3ToDawn())&&kp3OilHas()>0;};
// it burns by the clock, and gutters before it dies, so you can see it coming from the yard
function kp3Burn(dh){const L=kp3S().lamp;if(!L.lit)return;if(S.hour>=KP3_DUSK||S.hour<6)L.oil=Math.max(0,L.oil-dh/kp3Slow());
  if(S.hour>=8&&S.hour<9&&KP3.h0<8){kp3SetLit(0,true);if(S.room==='cabin')kp3Say('You turn the lamp down. Full daylight now.',2.2);return;}
  if(L.oil<=1&&KP3.warn<1&&S.hour>=KP3_DUSK){KP3.warn=1;SFX.sputter&&SFX.sputter();kp3Say(S.room==='cabin'?'The window lamp is guttering.':'Back at the house, the light in the window is guttering.',3,true);}
  if(L.oil<=0){L.lit=0;KP3.dry=S.day;KP3.chipK='';SFX.sputter&&SFX.sputter();v3Tell('lamp',{lit:false,dry:true});kp3Say(S.room==='cabin'?'The lamp in the window goes out.':'The light in the farmhouse window goes out.',3.4,true);}}
const kp3Flame=t=>{const L=kp3S().lamp;if(!L.lit)return 0;const low=clamp(L.oil/1.2,0,1),f=.93+.04*Math.sin(t*7.1)+.03*Math.sin(t*12.7);return low>=1?f:f*(.35+.65*low)*(Math.sin(t*23)*Math.sin(t*3.7)>.45-.3*(1-low)?.45:1);};

// ---- how it looks: his tin lamp, on the sill and on the HUD
const KP3_TIN=['....kkk....','...kgGgk...','...kgGgk...','..kgfFfGk..','..kgFWFgk..','..kgFWFgk..','..kggFggk..','...kbBbk...','..kBbbbbk..','kkkbbbbbkkk','kTTTttttddk','kTtttttttdk','.kttttttdk.','..kkkkkkk..'];
const KP3_TPAL={on:{k:'#1c1210',g:'#e8a850',G:'#fff0c0',f:'#ff9a2a',F:'#ffd060',W:'#fffbe8',b:'#a8762c',B:'#e8bc60',T:'#dce0dc',t:'#98a0a0',d:'#5c6468'},off:{k:'#1c1210',g:'#3c4650',G:'#93a2ae',f:'#323a44',F:'#38424c',W:'#4a5660',b:'#7c5a28',B:'#a8843c',T:'#aeb4b2',t:'#747c7e',d:'#484e52'}};
function kp3TinCv(on){const key=on?'tin1':'tin0';if(KP3.art.has(key))return KP3.art.get(key);const c=document.createElement('canvas');c.width=11;c.height=KP3_TIN.length;const g=c.getContext('2d'),p=KP3_TPAL[on?'on':'off'];
  KP3_TIN.forEach((r,y)=>{for(let x=0;x<11;x++)if(p[r[x]]){g.fillStyle=p[r[x]];g.fillRect(x,y,1,1);}});KP3.art.set(key,c);return c;}
// the farmhouse after dark: the lamp lights one window, the one that looks at the hill, and no other. Made from the house's own night picture
function kp3HouseNight(spr){const id='kp3_'+spr;if(SPR[id])return id;const m=SPR[spr],n=SPR[spr+'_n'];if(!m||!n)return null;const a=IMG[m.src],b=IMG[n.src];if(!a||!b||!(a.width&&b.width))return null;
  const w=m.fw,h=m.fh,cv=()=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c;};const A=cv(),B=cv(),ag=A.getContext('2d',{willReadFrequently:true}),bg=B.getContext('2d',{willReadFrequently:true});ag.drawImage(a,0,0);bg.drawImage(b,0,0);
  let da,db;try{da=ag.getImageData(0,0,w,h);db=bg.getImageData(0,0,w,h);}catch(e){return null;}
  const x0=Math.round(m.ax)+22;let L=1e9,R=0,T=1e9,Bt=0;for(let y=Math.round(h*.4);y<h;y++)for(let x=x0;x<w;x++){const i=(y*w+x)*4;if(db.data[i+3]&&db.data[i]>215&&db.data[i+1]>150&&db.data[i+2]<190&&Math.abs(db.data[i]-da.data[i])>60){if(x<L)L=x;if(x>R)R=x;if(y<T)T=y;if(y>Bt)Bt=y;}}
  if(R<L)return null;for(let y=0;y<h;y++)for(let x=0;x<w;x++)if(x<L-3||x>R+3||y<T-4||y>Bt+4)db.data[(y*w+x)*4+3]=0;bg.putImageData(db,0,0);
  IMG[id]=B;SPR[id]=Object.assign({},m,{src:id});KP3.win={x:(L+R)/2-m.ax,y:(T+Bt)/2-m.ay};return id;}
function kp3House(){const h=HOUSES[0];if(!h||!h.e||h.e.room)return;h.lit=false;const on=kp3S().lamp.lit?kp3HouseNight(h.e.spr):null;if(h.e.night!==on)h.e.night=on;}

// ================= the scarecrow by day. It stands dead still: one frame, no sway. Its head is the Hollow's own, unlit
const kp3Glow=(r,g,b)=>r>190&&g>95&&!(r<200&&b>60);
const KP3_ROW={N:0,W:1,S:2,E:3};
// v: which way it faces (S N NW NE SW SE), 'f'+N W S E for standing free on its own two sticks; lit: the candle in its head
// where things sit on the drawings, in their own pixels: sideways from the middle, and up from the feet. New drawings set these to their own.
// head: by facing N W S E; near: how high, and how much further to the side, when it's bent over you; bar: where crows perch; hung: where your things are tied
const KP3_ART={head:{0:[0,146],1:[-9,146],2:[0,146],3:[9,146]},near:[122,4],bar:[[0,-31,93],[1,25,93],[2,-1,149]],hung:[30,96]},KP3_HEAD=KP3_ART.head;
// v: S its everyday self on the post, L on the post with its head up, at the lane or at you (S until there's a drawing of it), N its back, NW NE SW SE its head turned; f+N W S E standing free
function kp3CrowCv(v,lit){if(v==='L')v='S';const key='crow'+v+(lit?1:0);if(KP3.art.has(key))return KP3.art.get(key);const sc=IMG[SPR.scarecrow&&SPR.scarecrow.src],ho=IMG[SPR.hollow&&SPR.hollow.src];if(!sc||!ho||!sc.width||!ho.width)return null;
  const c=document.createElement('canvas');c.width=96;c.height=176;const g=c.getContext('2d',{willReadFrequently:true});g.imageSmoothingEnabled=false;
  const dark=()=>{if(lit)return;const d=g.getImageData(0,0,96,64),a=d.data;for(let i=0;i<a.length;i+=4)if(a[i+3]&&kp3Glow(a[i],a[i+1],a[i+2])){const lo=a[i+2]<70;a[i]=lo?44:20;a[i+1]=lo?16:9;a[i+2]=lo?30:20;}g.putImageData(d,0,0);};
  if(v[0]==='f'){g.drawImage(ho,0,(4+KP3_ROW[v[1]])*176,96,176,0,0,96,176);dark();}
  else if(v==='S'&&!lit)g.drawImage(sc,0,0,96,176,0,0,96,176);else if(v==='N')g.drawImage(sc,0,176,96,176,0,0,96,176);
  else{const N=v[0]==='N',r=v==='S'?6:v[1]==='E'?7:5;g.drawImage(sc,45,352+45,6,13,45,45,6,13);g.drawImage(sc,0,(N?176:0)+57,96,119,0,57,96,119);   // the body and its pole, without the head
    g.drawImage(ho,0,r*176+10,96,r===6?38:36,r===6?0:r===7?-4:4,10,96,r===6?38:36);dark();}
  KP3.art.set(key,c);return c;}
// the post with nothing on it. The ropes are still tied
function kp3PostCv(){if(KP3.art.has('post'))return KP3.art.get('post');const c=document.createElement('canvas');c.width=96;c.height=176;const g=c.getContext('2d'),r=(x,y,w,h,k)=>{g.fillStyle=k;g.fillRect(x,y,w,h);};
  r(43,62,9,110,'#150c08');r(44,63,7,108,'#4a3420');r(45,63,2,108,'#7a5a34');r(49,63,2,108,'#33221a');for(let y=68;y<168;y+=11)r(46+(y%3),y,1,5,'#2c1c12');r(44,63,7,1,'#94703f');
  r(5,73,85,7,'#150c08');r(6,74,83,5,'#4f3822');r(6,74,83,2,'#7f5d36');for(let x=10;x<88;x+=13)r(x,77,6,1,'#33221a');r(43,72,9,9,'#150c08');r(44,73,7,7,'#6a4a2a');r(44,74,7,1,'#a88a58');r(44,77,7,1,'#a88a58');
  for(const x of [15,76]){r(x-1,72,7,9,'#150c08');r(x,73,5,7,'#a88f5c');r(x,75,5,1,'#6e5a36');r(x,78,5,1,'#6e5a36');r(x+1,81,1,7,'#a88f5c');r(x+3,81,1,11,'#8a7348');}
  KP3.art.set('post',c);return c;}
// which way it stands: at the lane in the morning; round with its back to you once Caitlyn's truck has been; after the will its head is at your window
function kp3FaceWant(){const st=kp3St(),p=KP3.at||KP3P.post(),w=KP3P.win(),k=kp3S();const house=()=>Math.abs(p.x-w.x)<1.4?'N':(p.x>w.x?'NW':'NE');
  if(k.near>=5)return 'fW';if(k.near>0)return Math.abs(p.x-w.x)<1.6?'fN':p.x>w.x?'fW':'fE';
  if(KP3.eye){const dx=P.x-p.x,dz=P.z-p.z;return dz<-1?(dx<0?'NW':'NE'):Math.abs(dx)<2.2?'L':dx<0?'SW':'SE';}   // the first walk round the stones: it faces you
  if(st&&kp3Ch()===1)return st.f&&(st.f.will||st3Done('will'))?house():st3Done('home')?'N':'L';if(!st&&S.day===1)return S.hour>=18.5?house():'L';
  return k.log[S.day-1]===0||S.day===2?house():'S';}
// could any of it be on the screen, standing there? A wider margin than the drawing's, so the view moving a step never catches it out
const kp3Vis=(x,z)=>!S.room&&onScreen(x,z-2.4,118)&&kp3Fov(x,z)>0;const kp3Shown=p=>kp3Vis(p.x,p.z);
// ---- how near it stands: along the line from its post to the lamp window. 1 is a pace, 4 is at the glass, 5 is the lane, facing town
const kp3Near=()=>V3.on?kp3S().near:0;
function kp3Spot(n){const p=KP3P.post(),w=KP3P.under(),d=Math.hypot(w.x-p.x,w.z-p.z)||1;if(!n)return p;if(n>=5){const g=kp3Mk('farm_lane','gate')||{x:p.x-9,z:p.z+8};return {x:g.x+1.7,z:g.z-1.2};}
  const u=kp3Ch()===2?Math.min(n/d,.5):[0,1/d,.3,.62,1][n];return {x:p.x+(w.x-p.x)*u+(n===4?.5:0),z:p.z+(w.z-p.z)*u+(n===4?.35:0)};}
function kp3Crow(){const k=kp3S(),q=kp3Spot(k.near);if(!KP3.at)KP3.at=q;
  scare.vis=false;const seen=!KP3.gone&&kp3Shown(KP3.at);
  if(!seen&&(KP3.at.x!==q.x||KP3.at.z!==q.z)&&!kp3Shown(q))KP3.at=q;   // it changes places, and turns, only while it isn't on the screen
  const want=kp3FaceWant();if(KP3.face===null||(want!==KP3.face&&!kp3Shown(KP3.at)))KP3.face=want;
  if(kp3Shown(KP3.at)&&!KP3.gone&&Math.hypot(P.x-KP3.at.x,P.z-KP3.at.z)<13)kp3Hint(KP3.face==='S'||KP3.face==='L'?'facing':'turned');}
function kp3CrowDraw(D){if(S.room||S.mode==='title'){KP3.a=0;return;}const k=kp3S(),p=KP3P.post(),q=KP3.at,on=!!q&&!KP3.gone,home=on&&!k.near;
  if(!home&&onScreen(p.x,p.z-2.4,80)){const al=kp3Fov(p.x,p.z),c=kp3PostCv();if(al>0)D.push({z:p.z,mind:1,draw(){const X=Math.round(sx(p.x)),Y=Math.round(sz(p.z));ctx2.globalAlpha=al;shadow(X,Y,5);ctx2.drawImage(c,X-48,Y-171);ctx2.globalAlpha=1;kp3HungDraw(X,Y,al);}});}
  KP3.a=0;if(!on||!onScreen(q.x,q.z-2.4,80))return;const al=kp3Fov(q.x,q.z),c=kp3CrowCv(KP3.face||'S',KP3.lit);if(!c||al<=0)return;KP3.a=al;kp3Trace('crow',q.x,q.z,(KP3.face||'S'),al);
  D.push({z:q.z,mind:1,draw(){const X=Math.round(sx(q.x)),Y=Math.round(sz(q.z));ctx2.globalAlpha=al;shadow(X,Y,8);ctx2.drawImage(c,X-48,Y-171);ctx2.globalAlpha=1;if(home)kp3HungDraw(X,Y,al);
    // crows on the bar, while it's a thing they'll sit on. Come close and they all look at you, at once
    if(kp3Crows()){const near=Math.hypot(P.x-q.x,P.z-q.z)<4.4,t=performance.now()/1000;for(const [i,dx,h] of KP3_ART.bar){if(i===1&&k.hung)continue;const pose=near?'look':Math.sin(t*1.1+i*2.4)>.9?'peck':'perch',dir=near?(P.x+.01>=q.x+dx/PPM?1:-1):i===1?-1:1;crwDraw(X+dx,Y-(KP3.face==='N'&&i===2?6:0),pose,dir,h,1,false);}}}});}
function kp3Crows(){const st=kp3St(),k=kp3S();if(S.hour<6.4||S.hour>=19||k.near>0||KP3.gone)return false;if(kp3Ch()===1)return st?!(st.f&&st.f.will)||S.day>1:S.day>1||S.hour<18.5;return k.log[S.day-1]!==0;}

// ================= the first night: the train, and the prints
function kp3Whistle(v){v=v||1;if(!A.ok)return;for(const [d,l] of [[0,1.6],[2.1,3]])for(const f of [311,370,466])A.tone(f,l,'triangle',.024*v,{delay:d,slide:f*.982,filter:['lowpass',860],verb:true,a:.25});for(let i=0;i<18;i++)A.hiss(.12,.011*v,'lowpass',420,{delay:2.9+i*.31});}
// the ring: right round the house, about your size, and it stops side by side under the window
function kp3Ring(){if(KP3.ring&&KP3.ring.d===S.day)return KP3.ring;const h=v3At('farmhouse'),w=KP3P.under(),cx=h.x,cz=h.z-1.4,rx=5.2,rz=4.1,L=[],a0=Math.atan2((w.z+1.2-cz)/rz,(w.x+.6-cx)/rx);
  for(let i=0;i<46;i++){const a=a0+.35+i/46*(Math.PI*2-.5),s=i%2?.17:-.17;L.push([cx+Math.cos(a)*(rx+s),cz+Math.sin(a)*(rz+s),Math.atan2(Math.cos(a)*rz,-Math.sin(a)*rx),i%2]);}
  const l=L[L.length-1];for(let i=1;i<=4;i++)L.push([l[0]+(w.x-l[0])*i/4.4,l[1]+(w.z-l[1])*i/4.4+(i%2?.13:-.13),Math.atan2(w.z-l[1],w.x-l[0]),i%2]);
  L.push([w.x-.15,w.z,-Math.PI/2,0],[w.x+.15,w.z,-Math.PI/2,1]);L.d=S.day;return KP3.ring=L;}
// one print pressed in the dew: dark where the grass is flattened, a wet edge that catches the light
const kp3PrintCv=(o,side)=>{const key='pr'+o+side;if(KP3.art.has(key))return KP3.art.get(key);const c=document.createElement('canvas');c.width=c.height=17;const g=c.getContext('2d');
  const a=o*Math.PI/8,ca=Math.cos(a),sa=Math.sin(a),s=side?1:-1,inF=(x,y)=>{const u=x*ca+y*sa,v=(-x*sa+y*ca)*s;return (u>-.4&&u<4.8&&Math.abs(v-.25*(u>2.6?1:0))<(u>3.8?1.2:u<.8?1.35:1.95))||(u>-4&&u<-1.5&&Math.abs(v)<1.45);};
  for(let y=0;y<17;y++)for(let x=0;x<17;x++){const X=x-8,Y=(y-8)*1.18;if(inF(X,Y)){g.fillStyle='rgba(10,20,16,.82)';g.fillRect(x,y,1,1);}else if(inF(X+1,Y)||inF(X,Y+1.18)){g.fillStyle='rgba(210,236,224,.5)';g.fillRect(x,y,1,1);}}
  KP3.art.set(key,c);return c;};
function kp3PrintDraw(L,a){if(a<=0)return;ctx2.save();ctx2.globalAlpha=a;for(const [x,z,an,s] of L){if(!onScreen(x,z,20))continue;const o=((Math.round(an/(Math.PI/8))%16)+16)%16;ctx2.drawImage(kp3PrintCv(o,s),Math.round(sx(x))-8,Math.round(sz(z))-8);}ctx2.restore();}
const kp3Dew=()=>!S.room&&S.day===2&&S.hour>=5.5&&S.hour<11&&(!kp3St()||st3Done('night1'));

// ================= what you can see of it: with something out there, only what's in front of you. Behind you the dark closes in, and nothing there is drawn
function kp3Sight(x,z){const dx=x-P.x,dz=z-P.z,d=Math.hypot(dx,dz),f=Math.hypot(P.fx,P.fz)||1;if(d<.35)return 1;const a=Math.acos(clamp((dx*P.fx+dz*P.fz)/(d*f),-1,1));return clamp((1.75-a)/.42,0,1);}   // all of it to 76 degrees off your nose, none of it past 100
const kp3Fov=(x,z)=>KP3.fov>.05?kp3Sight(x,z)*(KP3.blind>0?0:1):KP3.blind>0?0:1;
// a note of everything of it that was drawn, for the test that proves it never moves on the screen
const kp3Trace=(w,x,z,pose,a)=>{if(KP3.trace)KP3.trace.push([KP3.fr,w,x,z,pose,a]);};

// ================= the share: the first thing you pick of a day, on the flat stone at the foot of the post
function kp3Share(){const k=kp3S();if(!k.share||k.share.day!==S.day)k.share={day:S.day,kind:'',laid:''};return k.share;}
function kp3Picked(){const b=S.basket,n=b.length;if(n>(KP3.bn||0)){const h=kp3Share();if(!h.kind)h.kind=b[n-1].kind;}KP3.bn=n;}
const kp3Name=id=>{let n='';try{const i=itemInfo('P:'+id);n=i&&i.name;}catch(e){}return String(n||id).toLowerCase();};
// the one you picked first, if you've still got it; else anything you grew or gathered. What you bought never goes in the basket
function kp3ShareHas(){const h=kp3Share(),b=S.basket;return !b.length?'':h.kind&&b.some(q=>q.kind===h.kind)?h.kind:b[0].kind;}
const kp3Owed=()=>{const h=kp3Share();return !!h.kind&&!h.laid;};
KP3P.share=()=>{const m=PLACE_MARKS.the_acre||{};return kp3Ch()===2&&!kp3S().seen.walk&&m.stile?{x:m.stile[0],z:m.stile[1]}:kp3Mk('the_acre','share')||{x:KP3P.post().x,z:KP3P.post().z+.7};};
function kp3ShareAct(){const k=kp3S(),h=kp3Share(),id=kp3ShareHas(),p=KP3P.share();if(h.laid){kp3Say('That’s today’s. It’s still there.',2);return;}
  if(!id){kp3Say('You’ve nothing you grew. An egg would do.',2.4);SFX.deny&&SFX.deny();return;}
  startAnim('plant',.7,{x:p.x,z:p.z},()=>{const i=kp3ShareHas();if(!i||h.laid)return;takeBasket(i,1);KP3.bn=S.basket.length;h.laid=i;SFX.thud&&SFX.thud(0,.16);try{updateHud();}catch(e){}
    const first=!k.seen.share&&kp3Ch()>=3;k.seen.share=k.seen.share||S.day;if(first){kp3Say('The stone’s warm.',2.6);KP3.straw=1;}else kp3Say(`The ${kp3Name(i)}, on the stone.`,2);v3Tell('share',{kind:i,day:S.day});try{saveGame(true);}catch(e){}});}
const kp3Ico=id=>{const key='ico'+id;if(KP3.art.has(key))return KP3.art.get(key);const m=SPR['icon32_'+id]||SPR['icon_'+id]||SPR[id],im=m&&IMG[m.src];if(!im||!im.width)return null;const c=document.createElement('canvas');c.width=m.fw;c.height=m.fh;c.getContext('2d').drawImage(im,0,0,m.fw,m.fh,0,0,m.fw,m.fh);KP3.art.set(key,c);return c;};

// ================= the bounds: eight stones round the hill, your lamp to each, at dusk. Nobody makes you
const KP3_LET='ABBCCHPT',KP3_BN=[392,440,494,523,587,659,698,784];
function kp3Stones(){const p=KP3P.post(),M=PLACE_MARKS.bounds_path;if(M&&M.stone1)return [1,2,3,4,5,6,7,8].map(i=>({x:M['stone'+i][0],z:M['stone'+i][1]}));return [0,1,2,3,4,5,6,7].map(i=>({x:p.x+Math.sin(i*Math.PI/4)*8,z:p.z+1-Math.cos(i*Math.PI/4)*5.6}));}
function kp3B(){const k=kp3S();if(!k.b||k.b.day!==S.day)k.b={day:S.day,m:0};return k.b;}
const kp3Bn=()=>{let m=kp3B().m,n=0;while(m){n+=m&1;m>>=1;}return n;};
const kp3BOpen=()=>kp3Ch()>=2&&!KP3.walk&&S.hour>=17.5&&S.hour<(kp3B().m?22:21)&&kp3Bn()<8;
// the first time round is the town's own walk: from the north stone, in order, the post on your right
const kp3BFirst=()=>kp3Ch()===2&&!kp3S().seen.walk;
function kp3Touch(i){const b=kp3B(),n0=kp3Bn(),first=kp3BFirst();if(b.m&(1<<i))return;if(first&&i!==n0){kp3Say(n0?`The ${['','second','third','fourth','fifth','sixth','seventh','last'][n0]} stone next. The post stays on your right.`:'The north stone first, nearest the woods. The post stays on your right.',2.8);return;}
  const q=kp3Stones()[i];startAnim('grab',.6,q,()=>{if(b.m&(1<<i))return;b.m|=1<<i;const n=kp3Bn();KP3.bl=KP3.bl||{};KP3.bl[i]=performance.now();if(A.ok){A.tone(KP3_BN[n-1],1.9,'sine',.045,{verb:true});A.tone(KP3_BN[n-1]*2.01,1.2,'sine',.014,{verb:true,delay:.03});}
    v3Tell('bounds',{stone:i+1,n});if(first)kp3Walk1(n);else{kp3Say(n<8?`${n} of 8`:'All eight. The hill’s very quiet.',n<8?1.1:2.8);if(n===8){v3Tell('bounds',{stone:i+1,n,done:true});try{saveGame(true);}catch(e){}}}});}
// round the stones for the first time (CH02.md §5): every wrong thing comes one stone at a time, and nothing is seen to move
function kp3Walk1(n){KP3.dusk1=S.day;kp3Say([,'A letter, worn nearly smooth. An A.','A B, on this one.','Another B. From here you can see the flat stone, at the foot of the post.','A C. You’re behind it by now. It’s facing you.','Another C. The lanterns in the lane have gone quiet.','An H. There’s a light on, in its head. Only small.','A P. Your flame’s leaning toward the hill.','A T.'][n],3.2);
  if(n>=3)KP3.eye=1;if(n>=6)KP3.lit=1;if(n===5&&A.ok)A.hiss(.5,.02,'lowpass',500);
  if(n===8){KP3.walk={t:0,i:0,seenT:0,un:0,no:0,from:KP3P.door()};KP3.blind=.55;sputT=Math.max(sputT,.5);KP3.gone=1;v3Tell('bounds',{stone:8,n:8,done:true});v3Tell('hollow',{phase:'gone'});setTimeout(()=>{if(KP3.walk){kp3Say('The post is empty. The ropes are still tied.',3.4,true);fearAdd(10,'dark');}},900);}}

// ================= kept or not. The night is told once, at dawn
// chapter 3 begins at noon, and Agnes has till ten the next morning to be found: until she's told you what he did, a night costs you a pace and no more
const kp3Taught=()=>typeof cp3Ch!=='function'||cp3Ch()!==3||!!cp3F('taught3');
function kp3NightKept(){const k=kp3S(),L=k.lamp,h=S.hour,c=kp3Ch();const lamp=k.stared===S.day||(!!L.lit&&(h<12||L.oil>=(30-Math.max(KP3_DUSK,h))/kp3Slow()-.05));if(k.caughtDay===S.day)return false;return c===1?lamp:c===2?!!kp3Share().laid||k.seen.walk===S.day:lamp&&!kp3Owed();}
function kp3Reckon(){const k=kp3S(),c=kp3Ch(),d=S.day,ok=kp3NightKept(),all=kp3Bn()===8;k.log[d]=ok?1:0;
  if(c===2)k.near=all||k.seen.walk?0:ok?k.near:d<2?0:Math.min(4,k.near+1);
  else if(!kp3Taught())k.near=ok?0:1;
  else if(c>=3){if(ok){k.near=0;k.miss=0;k.kept=(k.kept||0)+1;k.good=(k.good||0)+(all?1.5:1);}else{k.miss++;k.near=k.miss>=5&&c>=4?5:Math.min(4,k.miss);}}
  if(k.near&&c>=2){k.round=k.round||[];const q=kp3Spot(k.near);k.round.push([+q.x.toFixed(2),+q.z.toFixed(2),d+1]);while(k.round.length>6)k.round.shift();}
  for(const x in k.log)if(x<d-40)delete k.log[x];return ok;}
// what the morning says, only when it's something you'd see for yourself from the door
// (it's remembered as the day turns, since the face at the glass waits on it; the words wait until you're free to read them)
function kp3Morning(ok){const k=kp3S(),c=kp3Ch(),say=(t,n)=>{let i=0;const f=()=>{if(S.mode==='play'&&!S.paused&&!(typeof TK3!=='undefined'&&TK3.on))kp3Say(t,n);else if(i++<40)setTimeout(f,700);};setTimeout(f,2600);};if(c<3)return;if(ok&&!k.seen.kept&&kp3Taught()){k.seen.kept=S.day;say('The stone on the hill is bare, and clean.',3.4);}
  else if(k.near&&!k.seen['n'+k.near]){k.seen['n'+k.near]=S.day;say([,'The scarecrow’s nearer the house than it was.','It’s off the hill. There’s a round of dead grass where it stood.','It’s in the yard.','It’s at the window. It’s facing in.','It isn’t on the hill. It isn’t in the yard.'][k.near],3.6);}}

// ================= something of yours, on its post
const KP3_HUNG={glove:['your glove',['..kkk...','.kbbbk..','.kbBbkk.','.kbBbbk.','kkbBbbk.','kbkbbbk.','kbbbbbk.','.kbbbk..','.krrrk..','.kkkkk..']],hat:['your hat',['...kkkkk...','..kyyYyyk..','..kyYYyyk..','..krrrrrk..','kkyyYyyyykk','kyyyyyyyyyk','.kkkkkkkkk.']],can:['your watering can',['.....kkk..','kk..kwwwk.','kwkkgggGk.','.kwgggGGkk','..kgggGgkw','..kggGggkw','..kgggggk.','..kkkkkkk.']]};
const KP3_HPAL={k:'#1a1010',b:'#6a4a30',B:'#94704a',r:'#8a3a2c',y:'#b8914a',Y:'#dcb868',g:'#6a7680',G:'#a0aeb4',w:'#4a545c'};
function kp3HungDraw(X,Y,al){const h=kp3S().hung,d=h&&KP3_HUNG[h.k],[a,b]=KP3_ART.hung;if(!d)return;ctx2.globalAlpha=al;ctx2.fillStyle='#a88f5c';ctx2.fillRect(X+a,Y-b,1,8);d[1].forEach((r,y)=>{for(let x=0;x<r.length;x++)if(KP3_HPAL[r[x]]){ctx2.fillStyle=KP3_HPAL[r[x]];ctx2.fillRect(X+a-(r.length>>1)+x,Y-b+8+y,1,1);}});ctx2.globalAlpha=1;}
function kp3HungTake(){const k=kp3S(),h=k.hung;if(!h)return;startAnim('grab',.6,KP3P.post(),()=>{if(!k.hung)return;k.hung=null;kp3Say(h.k==='can'?'You untie your watering can. It’s empty.':h.k==='hat'?'You untie your hat. There’s straw in it.':'You untie your glove. It’s been tied very neatly.',3);SFX.page&&SFX.page();});}

// ================= the small lamp on the HUD: lit or not, and how much of the night is in it
// where it goes: under the day panel, or under whatever is already there (on a phone held upright the goal runs right across, up to three lines of it, with your chips below)
function kp3ChipAt(r){const x=Math.round(r.left)+4,W=44,H=42;let y=Math.round(r.bottom)+9;const L=[];for(const n of document.querySelectorAll('#objective,#inv>*,#stat,#fsX')){const b=n.getBoundingClientRect();if(b.width&&b.height)L.push(b);}
  for(let i=0;i<6;i++){const b=L.find(b=>b.left<x+W+5&&b.right>x-5&&b.top<y+H+5&&b.bottom>y-5);if(!b)break;y=Math.round(b.bottom)+10;}return [x,y];}
function kp3Chip(){const hud=$('hud'),ck=$('clock');if(!hud||!ck)return;let e=KP3.chip;if(!e){e=KP3.chip=document.createElement('button');e.type='button';e.id='cLamp';e.title='The lamp in the window';e.setAttribute('aria-label','The lamp in the window');e.innerHTML='<canvas width="11" height="14"></canvas><i><b></b></i>';
    const st=document.createElement('style');st.textContent='#cLamp{position:fixed;display:none;gap:7px;align-items:center;padding:5px 8px;border:0;margin:0;background:#2a1a0e;box-shadow:0 0 0 2px #1a0e06,0 0 0 4px #b8762c;cursor:pointer;pointer-events:auto;z-index:20}#cLamp canvas{width:22px;height:28px;image-rendering:pixelated;flex:none}#cLamp i{display:block;width:6px;height:26px;background:#120c08;box-shadow:0 0 0 1px #5a4026;position:relative;overflow:hidden}#cLamp b{position:absolute;left:0;right:0;bottom:0;background:#e0a040}#cLamp.out b{background:#6a5640}#cLamp.low b{background:#c8402a}#cLamp.low canvas{animation:kp3b .9s steps(2) infinite}@keyframes kp3b{50%{opacity:.4}}';document.head.appendChild(st);
    e.addEventListener('click',ev=>{ev.stopPropagation();const L=kp3S().lamp;if(typeof gf3Book==='function'&&S.mode==='play'&&!S.paused){e.blur();gf3Book('tonight');return;}kp3Say(L.lit?(L.oil>=kp3ToDawn()?'The window lamp’s lit. There’s oil in it to see the morning.':`The window lamp’s lit. About ${Math.max(1,Math.round(L.oil*kp3Slow()))} hours of oil left in it.`):'The window lamp’s out.',2.6);e.blur();});hud.appendChild(e);}
  const L=kp3S().lamp,known=!!kp3S().seen.lit,r=ck.getBoundingClientRect(),low=L.lit&&S.hour>=KP3_DUSK&&L.oil<kp3ToDawn()-.05,at=known&&r.width?kp3ChipAt(r):[0,0],k=[known,L.lit,Math.ceil(L.oil/KP3_FULL*18),low,at].join();if(k===KP3.chipK||!r.width)return;KP3.chipK=k;
  e.style.display=known?'flex':'none';e.style.left=at[0]+'px';e.style.top=at[1]+'px';e.classList.toggle('out',!L.lit);e.classList.toggle('low',!!low);const c=e.firstChild,g=c.getContext('2d');g.clearRect(0,0,11,14);g.drawImage(kp3TinCv(L.lit),0,0);e.querySelector('b').style.height=Math.round(clamp(L.oil/KP3_FULL,0,1)*100)+'%';}

// ================= the hunt. It is one thing, standing somewhere, and you can only hold it: while any of it is drawn it is a picture, one place
// and one pose. When none of it is, it walks: round to where you aren't looking, and in, as far as the light lets it.
//   level 0 a kept night, or before chapter 3: it stays on its post      1 the lamp's lit but its share's still owed: off its post, on the hill
//   2 the second night unkept: on the farm, outside your light           3 the third: behind you, and it'll take you      4 on: bolder, and at the window
// After midnight a neglected night is one worse. Light the lamp and it goes home, whatever the hour
function kp3Level(){const k=kp3S(),c=kp3Ch();if(c<3||S.hour<20.4||!kp3Taught()||S.bound||KP3.quiet||k.stared===S.day||k.caughtDay===S.day)return 0;const owed=kp3Owed();if(k.lamp.lit)return owed?1:0;
  const n=k.miss+1+(c>=4?1:0);return n<2?0:Math.min(4,n+(S.hour>=24?1:0));}
// its own ground: the farm. From chapter 4, on the worst nights, the town too
const kp3Land=(x,z)=>{const h=v3At('farmhouse');return Math.hypot(x-h.x,z-h.z)<44||(kp3Ch()>=4&&kp3Level()>=4);};
// the walls: a lit window, a street lamp, a lit porch. It never sets a stick inside them
function kp3Walls(){const now=performance.now();if(KP3.wl&&now-KP3.wlT<700)return KP3.wl;const L=[];if(kp3S().lamp.lit){const u=KP3P.under();L.push([u.x,u.z+.6,4.6]);}
  for(const l of lamps)if(!l.dead&&Math.abs(l.x-P.x)<20&&Math.abs(l.z-P.z)<16)L.push([l.x,l.z,3.4]);
  for(let i=1;i<HOUSES.length;i++){const h=HOUSES[i];if(h.lit&&h.e&&!h.e.room&&!h.e.hide&&Math.abs(h.x-P.x)<22&&Math.abs(h.z-P.z)<16)L.push([h.x,h.z+.8,2.9]);}
  KP3.wl=L;KP3.wlT=now;return L;}
const kp3Lit=(x,z,m)=>{for(const [a,b,r] of kp3Walls())if(Math.hypot(x-a,z-b)<r+(m||0))return true;return false;};
// how far your own light holds it off. A lantern is a ring; the flashlight only a cone, and its back's as dark as yours
function kp3Ring0(){if(!lanternOn())return 0;const c=liCur();if(c==='flash')return 0;const low=S.fuel<15?.55+.45*S.fuel/15:1;return (c==='walt'?6.3:5.3)*low;}
const kp3Bearing=()=>Math.atan2(P.fz,P.fx);
function kp3W(){const q=KP3.at||KP3P.post();return KP3.w={x:q.x,z:q.z,th:0,mode:'out',t:3+Math.random()*4,press:0,dan:0,held:0,un:0,eyeT:0,eyeCD:2.4,row:2,f:0,seen:0,twig:0,near:0,cd:0};}
// what it'll look like the next time you see it: chosen while you can't
function kp3Pose(W,d){const dx=P.x-W.x,dz=P.z-W.z,r=Math.abs(dx)>Math.abs(dz)?(dx<0?1:3):(dz<0?0:2);W.row=r+4;W.f=0;if(d<2.7){W.row=16+r;W.f=1;}else if(W.stride){W.row=r;W.f=W.stride%8;}}
// one step of it, only ever called while none of it is on the screen, and never to somewhere that is
function kp3Go(W,x,z,spd,dt){const m=Math.hypot(x-W.x,z-W.z);if(m<.05)return true;const st=Math.min(m,spd*dt),a0=Math.atan2(z-W.z,x-W.x);
  for(const o of [0,.5,-.5,1,-1,1.6,-1.6,2.3,-2.3]){const q={x:W.x+Math.cos(a0+o)*st,z:W.z+Math.sin(a0+o)*st};collide(q,.34);if(kp3Vis(q.x,q.z)||(kp3Lit(q.x,q.z)&&!kp3Lit(W.x,W.z)))continue;const d1=Math.hypot(q.x-P.x,q.z-P.z);if(d1<(W.R||0)&&d1<Math.hypot(W.x-P.x,W.z-P.z))continue;if(Math.hypot(q.x-W.x,q.z-W.z)<st*.2)continue;W.x=q.x;W.z=q.z;return false;}return false;}
function kp3Tell(W,id,msg,n){const k=kp3S(),c=k.seen['t_'+id]||0;if(c<(n||2)&&msg&&W['s_'+id]!==1){k.seen['t_'+id]=c+1;kp3Say(msg,2.6);}W['s_'+id]=1;}
function kp3Hunt(dt){const k=kp3S();KP3.fr++;if(KP3.blind>0)KP3.blind-=dt;const walk=KP3.walk,lv=kp3Level(),out=!!KP3.w||!!walk||(lv>0&&kp3Land(P.x,P.z))||(KP3.dusk1===S.day&&kp3Bn()>=3&&kp3Bn()<8);KP3.fov=clamp(KP3.fov+(out&&!S.room?dt*.6:-dt*.6),0,1);   // on a neglected night the dark is closer at your back, before anything's in it
  if(walk){kp3WalkBack(dt);return;}
  let W=KP3.w;
  // the farm's young ones are indoors whenever it's off its post, and it never goes where one is
  let kid=false;if((W||lv>1)&&isNight())for(const n of npcs)if(kp3Kid(n.def.id)&&(!n.loc||n.loc==='out')&&n.vis){if(!S.room&&S.mode==='play'&&onScreen(n.x,n.z,64))kid=true;else n.vis=false;}
  if(!W){KP3.gone=0;HZ4.quiet=Math.max(0,HZ4.quiet-dt*.4);HZ4.gutT=Math.max(0,HZ4.gutT-dt);
    if(lv>0&&!kid&&!kp3Shown(KP3.at||KP3P.post())&&!S.room&&kp3Land(P.x,P.z)&&(KP3.wait=(KP3.wait==null?(lv>=3?2:6)+Math.random()*6:KP3.wait-dt))<=0){W=kp3W();KP3.gone=1;KP3.wait=null;v3Tell('hollow',{phase:'gone'});}
    if(S.room==='cabin')kp3House0(dt,lv);return;}
  const dx=P.x-W.x,dz=P.z-W.z,d=Math.hypot(dx,dz)||.01;W.d=d;KP3.gone=1;
  // home again: the lamp lit, its share given, or you off its land
  if(lv===0||kid||!kp3Land(P.x,P.z)){W.mode='home';}else if(W.mode==='home')W.mode='out';
  if(S.room){W.press=0;W.dan=0;HZ4.quiet=Math.max(0,HZ4.quiet-dt*.1);if(W.mode==='home'){KP3.w=null;KP3.gone=0;}if(S.room==='cabin')kp3House0(dt,lv);return;}
  const vis=kp3Vis(W.x,W.z)||W.eyeT>0;if(W.eyeT>0)W.eyeT-=dt;
  // ---- looked at: it's a scarecrow, standing in the grass
  if(kp3Vis(W.x,W.z)){W.held+=dt;W.un=0;W.press=Math.max(0,W.press-dt*.7);W.dan=Math.max(0,W.dan-dt*1.5);if(W.held>.22&&!W.look&&d<11){W.look=1;W.seen++;k.seen.looks=(k.seen.looks||0)+1;v3Tell('hollow',{phase:'seen',d});A.ok&&A.tone(78,1.6,'sine',.05,{slide:62,verb:true});if(d<6)fearAdd(d<3?9:4,'dark');
        if(k.seen.looks===1)setTimeout(()=>kp3Say('It isn’t moving.',2.2),500);}
    if(d<8)fearAdd(dt*.5,'dark');HZ4.quiet=clamp(HZ4.quiet+dt*.8,0,1);W.R=0;return;}
  if(vis)return;   // only its eyes show, and they don't move either
  // ---- not looked at
  W.un+=dt;if(W.look&&W.un>.12){W.look=0;W.held=0;W.stride=Math.random()<.5?1+Math.floor(Math.random()*7):0;
    if(W.mode==='come'&&!(lv>=4&&Math.random()<.5)){W.mode='back';W.t=(lv>=4?3:5)+Math.random()*4;}}
  if(W.un<.16)return;   // a breath, so a quick look round never catches it half way
  if(W.mode==='home'){W.R=0;const q=KP3.at||KP3P.post();if(kp3Go(W,q.x,q.z,d>12?5:3.2,dt)||Math.hypot(W.x-q.x,W.z-q.z)<.3){if(!kp3Shown(q)){KP3.w=null;KP3.gone=0;v3Tell('hollow',{phase:'home'});}}return;}
  // what's behind you just now
  const back=kp3Bearing()+Math.PI,th=Math.atan2(W.z-P.z,W.x-P.x),off=hzWrap(back-th),safe=kp3Lit(P.x,P.z,.4),R0=kp3Ring0(),full=lv>=3;
  W.t-=dt;let r=9.4,spd=2.1;
  if(lv===1){r=9.8;const q=KP3P.post();if(Math.hypot(P.x-q.x,P.z-q.z)>15){kp3Go(W,q.x+2,q.z-3,2,dt);return;}}
  else if(W.mode==='out'){r=8.8;if(W.t<=0&&Math.abs(off)<.9){W.mode='come';W.near=0;}}
  else if(W.mode==='back'){r=10.4;spd=2.8;if(W.t<=0){W.mode='out';W.t=(lv>=4?2:4)+Math.random()*(full?5:9);}}
  else{r=safe?8:Math.max(R0*(1-.72*W.press)+.35,full?.85:3.6);spd=d>7?2:full?1.25+(lv-3)*.35:1;}
  W.R=Math.min(R0*(1-.72*W.press),r)*.98;
  // round the side of you first, then in
  const step=clamp(off,-spd/Math.max(d,1.4)*dt*1.4,spd/Math.max(d,1.4)*dt*1.4),t2=th+(Math.abs(off)<.12?off:step*8),far=Math.max(r,Math.abs(off)>.95&&d>5.4?Math.max(5.4,Math.min(d,9)):0);
  kp3Go(W,P.x+Math.cos(t2)*far,P.z+Math.sin(t2)*far,d>13?4.6:spd,dt);const nd=Math.hypot(P.x-W.x,P.z-W.z);kp3Pose(W,nd);
  // ---- fair warning, in order, from far to close. Each comes before the thing it's about
  const near=nd<11.5&&lv>1;HZ4.quiet=clamp(HZ4.quiet+(near?dt*.8:-dt*.3),0,1);if(near&&HZ4.quiet>=1)kp3Tell(W,'quiet','The crickets have stopped.',2);
  if(W.mode==='come'){const pan=clamp((W.x-P.x)/6,-1,1);
    if(nd<8&&!W.twig){W.twig=1;if(A.ok){A.hiss(.05,.12,'highpass',1800,{pan});A.tone(160,.05,'square',.03,{pan,delay:.01});}}
    if(nd<6.8){kp3Tell(W,'straw','Wet straw on the air, and hot pumpkin.',3);if((W.stT=(W.stT||0)-dt)<=0){W.stT=.5;const l=Math.hypot(dx,dz)||1;parts.push({x:W.x+dx/l*1.2+(Math.random()-.5),z:W.z+dz/l*1.2,y:.6+Math.random()*1.4,vx:dx/l*1.3,vz:dz/l*1.3,vy:.7,t:0,life:1.5,col:'#a8894a',size:1});}}
    if(W.press>.4&&!W.eyes)W.eyeCD=0;if(nd<R0+2.6&&R0>0&&(W.eyeCD-=dt)<=0&&kp3Fov(W.x,W.z)<=0){const e=onScreen(W.x,W.z-4.4,-8),f=onScreen(W.x,W.z,-6);if(e||f){W.eyeCD=6+Math.random()*6;W.eyeT=e?.75:1.1;W.stk=!e;W.eyes=(W.eyes||0)+1;}}   // two uneven eyes at the edge of your light, or the ends of two thin sticks set down side by side; and gone when you turn
    if(nd<R0*(1-.72*W.press)+.9&&R0>0&&!safe){if(full)W.press=Math.min(1,W.press+dt/(lv>=4?15:21));if((HZ4.gutCD-=dt)<=0){HZ4.gutCD=3.4-2.2*W.press;HZ4.gutT=.5+.5*W.press;A.ok&&A.hiss(.3,.03,'lowpass',380,{});if(W.press>.3)kp3Tell(W,'flame','Your flame’s leaning away from something.',2);}}
    if(!safe&&nd<2.7&&full){if(!W.dan){A.ok&&SFX.breath&&SFX.breath(pan);A.ok&&A.tone(52,.5,'sine',.09,{});kp3Tell(W,'behind','Something creaks, right behind you.',3);}W.dan+=dt;W.hb=(W.hb||0)-dt;if(W.hb<=0){W.hb=.62-.1*W.dan;A.ok&&A.tone(50,.16,'sine',.1,{});}fearAdd(dt*3,'dark');
      if(W.dan>(lv>=4?2.6:3.3)&&nd<1.9&&(W.eyes||!R0||W.dan>7)){kp3Caught(W);return;}}else W.dan=Math.max(0,W.dan-dt);
    kp3Voice(W,nd,lv,dt);}
  if(HZ4.gutT>0)HZ4.gutT-=dt;}
const kp3Kid=id=>(typeof BLD_KIDS!=='undefined'?BLD_KIDS:['pip','tobias','finn','bram']).includes(id);
// it has heard your name, so it can borrow your voice, and nobody else's: things you've said yourself, out of doors. Once a night at most
function kp3Voice(W,d,lv,dt){const k=kp3S();if(k.voice===S.day||HZ4.quiet<1||lv<2||d<4.6||d>9||!(k.said||[]).length)return;W.vT=(W.vT==null?4+Math.random()*9:W.vT)-dt;if(W.vT>0)return;k.voice=S.day;const t=k.said[Math.floor(Math.random()*k.said.length)];KP3.say={t:'“'+t+'”',at:performance.now(),x:W.x,z:W.z};
  if(A.ok){const pan=clamp((W.x-P.x)/6,-1,1);A.hiss(1.5,.07,'bandpass',900,{q:3,pan,verb:true});for(let i=0;i<Math.min(9,t.length/4);i++)A.tone(118+Math.random()*34,.09,'triangle',.03,{delay:.12*i,pan,verb:true,filter:['lowpass',900]});}k.seen.voice=k.seen.voice||S.day;}

// ================= the way back from the eighth stone. You can't be caught tonight; it only comes nearer, each time you look
const KP3_WB=[8.4,6.2,4.6,3.3,2.3];
function kp3WalkBack(dt){const w=KP3.walk,k=kp3S();w.t+=dt;let W=KP3.w;if(KP3.lock>0)KP3.lock-=dt;
  if(!W){if(w.t<1.6)return;W=kp3W();W.x=P.x-P.fx*8.4;W.z=P.z-P.fz*8.4;if(kp3Vis(W.x,W.z)){KP3.w=null;return;}kp3Pose(W,8);}
  const d=Math.hypot(P.x-W.x,P.z-W.z);W.d=d;HZ4.quiet=1;const end=Math.hypot(P.x-w.from.x,P.z-w.from.z)<3.2||w.t>150||(!onScreen(KP3P.post().x,KP3P.post().z,150)&&Math.hypot(P.x-KP3P.post().x,P.z-KP3P.post().z)>13&&w.seenN>=2);
  if(kp3Vis(W.x,W.z)){W.held+=dt;w.no=0;if(W.held>.3&&!W.look&&d<10){W.look=1;w.seenN=(w.seenN||0)+1;k.seen.looks=(k.seen.looks||0)+1;v3Tell('hollow',{phase:'seen',d});A.ok&&A.tone(78,1.8,'sine',.05,{slide:60,verb:true});if(d<7)fearAdd(7,'dark');}return;}
  if(end){KP3.walk=null;KP3.w=null;KP3.gone=0;KP3.eye=0;KP3.lit=0;KP3.dusk1=0;k.seen.walk=S.day;k.bdoor=S.day;HZ4.quiet=0;v3Tell('hollow',{phase:'home'});setTimeout(()=>kp3Say('You look back once. It’s on its post, with its head down. The candle’s out.',4),500);try{saveGame(true);}catch(e){}return;}
  W.un+=dt;if(W.look&&W.un>.15){W.look=0;W.held=0;w.i=Math.min(KP3_WB.length-1,w.i+1);}if(!W.look)W.un=0;
  // it keeps its distance behind you as you walk, out of sight
  const r=KP3_WB[w.i],b=kp3Bearing()+Math.PI,x=P.x+Math.cos(b)*r,z=P.z+Math.sin(b)*r;if(!kp3Vis(x,z)){W.x=x;W.z=z;kp3Pose(W,r);}
  w.no+=dt;const pan=0;if(w.no>5.4&&!w.cr){w.cr=1;A.ok&&A.hiss(.5,.09,'bandpass',620,{q:3,pan});}if(w.no>6.7&&w.cr===1){w.cr=2;HZ4.gutT=1.2;kp3Say('Your flame leans over backward.',2);}if(HZ4.gutT>0)HZ4.gutT-=dt;
  // never looked: your own head turns
  if(w.no>8.2){w.no=0;w.cr=0;const q={x:P.x+Math.cos(b)*1.35,z:P.z+Math.sin(b)*1.35};W.x=q.x;W.z=q.z;W.row=16+W.row%4;W.f=1;faceTo(W.x,W.z);KP3.lock=1.7;P.anim=null;A.ok&&SFX.breath&&SFX.breath(0);fearAdd(12,'dark');w.i=Math.max(w.i,2);}}

// ================= caught. A rush of straw and the dark. It has never been seen to hurt you, because it hasn't
function kp3Caught(W){if(S.mode!=='play')return;const k=kp3S();S.mode='scare';S.caught=(S.caught||0)+1;k.caughtDay=S.day;k.caught=(k.caught||0)+1;v3Tell('hollow',{phase:'caught'});try{fish.state='off';}catch(e){}
  const at={x:P.x,z:P.z},home=S.room==='cabin'||Math.hypot(P.x-KP3P.door().x,P.z-KP3P.door().z)<6;try{navigator.vibrate&&navigator.vibrate([90,40,220]);}catch(e){}
  if(W)faceTo(W.x,W.z);faceSlam(.5,true);A.ok&&A.hiss(1.4,.22,'bandpass',1500,{q:.8});if(!S.room)for(let i=0;i<40;i++)parts.push({x:P.x+(Math.random()-.5)*2.4,z:P.z+(Math.random()-.5),y:Math.random()*2.6,vx:(Math.random()-.5)*4,vz:(Math.random()-.5)*2,vy:1+Math.random()*2,t:0,life:1.1,col:i%3?'#b8944c':'#6a5530',size:2});
  setTimeout(()=>fade(1),340);setTimeout(()=>{const e=S.energyMax;k.hung=k.hung||{k:['glove','hat','can'][(k.caught-1)%3],day:S.day};const d=KP3P.door();S.room=null;newDay(home?'You wake in your bed at dawn, on top of the covers. There’s straw in it.':'You wake at dawn, where you fell. There’s straw down your collar.',home?[d.x,d.z+1.3]:[at.x,at.z]);S.energy=Math.round(e*.5);S.hp=Math.max(S.hp,1);kp3Slot();try{updateHud();}catch(x){}
    fade(0);S.mode='play';v3Tell('dawn',{day:S.day,caught:1});setTimeout(()=>{if(S.mode==='play'&&k.hung)kp3Say(`${KP3_HUNG[k.hung.k][0].replace(/^y/,'Y')} is hanging on its post.`,3.6);},6200);try{saveGame(true);}catch(x){}},2300);}
function kp3Slot(){if(kp3S().hung&&kp3S().hung.k==='can')S.water=0;}
function kp3Reset(){document.documentElement.classList.remove('kp3face');Object.assign(KP3,{at:null,face:null,w:null,walk:null,gone:0,eye:0,lit:0,dusk1:0,blind:0,fov:0,lock:0,wait:null,wl:null,say:null,bl:{},hs:null});HZ4.quiet=0;HZ4.gutT=0;}

// ================= how the hunt looks: the thing itself, its candle, the dark at your back, your shadow lying the wrong way
// (the stick ends at the edge of the light are its own legs as it stands there: turn round, and they're the ones you see)
function kp3WDraw(D){const W=KP3.w;if(!W||S.room||S.mode==='title')return;const m=SPR.hollow,im=m&&IMG[m.src];if(!im||!im.width)return;const al=onScreen(W.x,W.z-2.4,90)?kp3Fov(W.x,W.z):0;KP3.wa=al;if(al<=0){if(W.eyeT>0&&W.stk){const k=Math.min(1,W.eyeT*4,(1.1-W.eyeT)*5),r=W.row,f=W.f;kp3Trace('sticks',W.x,W.z,'s',k);D.push({z:W.z,mind:1,draw(){for(const [y,h,a] of [[134,8,.2],[142,8,.5],[150,26,1]]){ctx2.globalAlpha=k*a;ctx2.drawImage(im,f*96,r*176+y,96,h,Math.round(sx(W.x))-48,Math.round(sz(W.z))-(m.ay||171)+y,96,h);}ctx2.globalAlpha=1;}});}return;}kp3Trace('walk',W.x,W.z,W.row+'/'+W.f,al);
  D.push({z:W.z,mind:1,draw(){const X=Math.round(sx(W.x)),Y=Math.round(sz(W.z));ctx2.globalAlpha=al;shadow(X,Y,9);ctx2.drawImage(im,W.f*96,W.row*176,96,176,X-48,Y-(m.ay||171),96,176);ctx2.globalAlpha=1;}});}
function kp3HuntLight(t,L){const W=KP3.w,fl=.86+.09*Math.sin(t*9.3)+.05*Math.sin(t*15.1);
  if(KP3.lit&&KP3.a>0&&KP3.at){const X=sx(KP3.at.x),Y=sz(KP3.at.z)-141;glowAt(X,Y,26,[255,150,50],.7*L*fl*KP3.a);}
  if(!W)return;const r=W.row%4,[hx,hy]=KP3_ART.head[r],X=sx(W.x)+(W.row>=16&&r%2?hx*KP3_ART.near[1]:hx),Y=sz(W.z)-(W.row>=16?KP3_ART.near[0]:hy);
  if(KP3.wa>0){if(r){glowAt(X,Y,13,[255,190,90],.95*L*fl*KP3.wa);glowAt(X,Y,64,[255,120,40],.4*L*fl*KP3.wa);}glowAt(sx(W.x),sz(W.z)-60,70,[120,96,150],.16*L*KP3.wa);}
  else if(W.eyeT>0&&W.stk){const k=Math.min(1,W.eyeT*4,(1.1-W.eyeT)*5);glowAt(sx(W.x),sz(W.z)-8,30,[214,150,84],.62*k);glowAt(sx(W.x),sz(W.z)-2,12,[230,170,100],.4*k);}
  else if(W.eyeT>0&&!W.stk&&onScreen(W.x,W.z-4.4,0)){const k=Math.min(1,W.eyeT*5,(.78-W.eyeT)*8);kp3Trace('eyes',W.x,W.z,'e',k);glowAt(X-6,Y,6,[255,150,50],k);glowAt(X+6,Y+3,5,[255,130,40],.9*k);glowAt(X-6,Y,2.4,[255,240,190],k);glowAt(X+6,Y+3,2,[255,230,170],k);}}
// the candle in its head, drawn over the dark: only the cut holes, nothing round them
function kp3LitCv(row,f){const key='lit'+row+'/'+f;if(KP3.art.has(key))return KP3.art.get(key);const m=SPR.hollow,im=m&&IMG[m.src];if(!im||!im.width)return null;const c=document.createElement('canvas');c.width=96;c.height=80;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(im,f*96,row*176,96,80,0,0,96,80);const d=g.getImageData(0,0,96,80),a=d.data;let n=0;for(let i=0;i<a.length;i+=4)if(a[i+3]&&a[i]>200&&a[i+1]>112)n++;else a[i+3]=0;g.putImageData(d,0,0);KP3.art.set(key,n?c:null);return n?c:null;}
function kp3Candle(){const W=KP3.w,t=performance.now()/1000,fl=.82+.1*Math.sin(t*9.3)+.08*Math.sin(t*15.1);const at=(row,f,x,z,a)=>{const c=kp3LitCv(row,f);if(!c||a<=0)return;ctx2.save();ctx2.globalAlpha=a*fl*clamp(nightK*1.6+.25,0,1);ctx2.drawImage(c,Math.round(sx(x))-48,Math.round(sz(z))-171);ctx2.restore();};
  if(W&&!S.room&&KP3.wa>0)at(W.row,W.f,W.x,W.z,KP3.wa);if(KP3.lit&&KP3.a>0&&KP3.at&&KP3.face!=='N'){const v=KP3.face||'S',r=v==='S'||v==='L'?6:v[1]==='E'?7:5,c=kp3LitCv(r,0);if(c){ctx2.save();ctx2.globalAlpha=KP3.a*fl*clamp(nightK*1.6+.25,0,1);ctx2.drawImage(c,Math.round(sx(KP3.at.x))-48+(r===7?-4:r===5?4:0),Math.round(sz(KP3.at.z))-171);ctx2.restore();}}}
// your shadow, thrown by the candle behind you: long and soft while it's far, short and black when it isn't
function kp3Shadow(){const W=KP3.w;if(!W||S.room)return;const d=Math.hypot(P.x-W.x,P.z-W.z);if(d>9.5||kp3Vis(W.x,W.z)||!(KP3.walk||W.mode==='come'))return;const u=1-d/9.5,l=(1.1+d*.42)*PPM,a=Math.atan2(P.z-W.z,P.x-W.x),X=sx(P.x),Y=sz(P.z);
  ctx2.save();ctx2.translate(X,Y-1);ctx2.scale(1,.82);ctx2.rotate(a);const al=.2+.5*u;for(let i=0;i<3;i++){const e=(2-i)*(1.6-u);ctx2.fillStyle=`rgba(8,6,14,${(al/2.4).toFixed(3)})`;ctx2.beginPath();ctx2.moveTo(0,-4-e);ctx2.lineTo(l*.72,-8-e*2);ctx2.lineTo(l*.8,-3.5-e);ctx2.lineTo(l*.8,3.5+e);ctx2.lineTo(l*.72,8+e*2);ctx2.lineTo(0,4+e);ctx2.fill();ctx2.beginPath();ctx2.ellipse(l*.9,0,l*.11+3+e,5.5+e,0,0,6.3);ctx2.fill();}ctx2.restore();}
// the dark at your back
function kp3ShadeCv(){if(KP3.art.has('shade'))return KP3.art.get('shade');const n=128,c=document.createElement('canvas');c.width=c.height=n;const g=c.getContext('2d'),d=g.createImageData(n,n);for(let y=0;y<n;y++)for(let x=0;x<n;x++){const u=(x+.5-n/2)/(n/2),v=(y+.5-n/2)/(n/2),r=Math.hypot(u,v),a=Math.abs(Math.atan2(v,u));const k=clamp((a-1.3)/.62,0,1),q=clamp((r-.07)/.22,0,1);d.data[(y*n+x)*4+2]=6;d.data[(y*n+x)*4+3]=Math.round(232*k*k*(3-2*k)*q);}g.putImageData(d,0,0);KP3.art.set('shade',c);return c;}
function kp3Shade(){if(S.mode!=='title'&&S.mode!=='cine'&&!S.room)kp3Candle();if(KP3.fov<=.02||S.room||S.mode==='title'||S.mode==='cine')return;const r=Math.hypot(VW,VH)*1.02,a=kp3Bearing();KP3.sa=KP3.sa==null?a:KP3.sa+hzWrap(a-KP3.sa)*.35;ctx2.save();ctx2.translate(sx(P.x),sz(P.z)-14);ctx2.rotate(KP3.sa);ctx2.imageSmoothingEnabled=true;ctx2.globalAlpha=KP3.fov*(.62+.2*nightK);ctx2.drawImage(kp3ShadeCv(),-r,-r,r*2,r*2);ctx2.restore();
  if(KP3.blind>0){ctx2.fillStyle=`rgba(4,3,8,${Math.min(.94,KP3.blind*4)})`;ctx2.fillRect(0,0,VW,VH);}
  const v=KP3.say;if(v){const u=(performance.now()-v.at)/1000;if(u>3.6)KP3.say=null;else{const X=clamp(sx(v.x),70,VW-70),Y=clamp(sz(v.z)-60,40,VH-60);ctx2.save();ctx2.font='10px "Hollow Pixel",monospace';ctx2.textAlign='center';ctx2.globalAlpha=Math.min(1,u*2,(3.6-u)*1.4)*.9;ctx2.fillStyle='#0a0810';for(const [i,j] of [[-1,0],[1,0],[0,1],[0,-1]])ctx2.fillText(v.t,X+i,Y+j);ctx2.fillStyle='#b9b2c6';ctx2.fillText(v.t,X,Y);ctx2.restore();}}}

// you turn round, and the view lifts to take all of it in, from the ground up; turn away and it settles back
function kp3Cam(fx,fz){const W=KP3.w,n=performance.now(),dt=Math.min(.05,(n-(KP3.camT||n))/1000);KP3.camT=n;let x=0,z=0;if(W&&S.mode==='play'&&!S.room&&kp3Vis(W.x,W.z)){const hz=Math.min(3.1,Math.max(0,(70-((W.z-fz)*PPM+VH*.56-171))/PPM));z=-hz;x=clamp((W.x-fx)*.22,-1.6,1.6);}
  const c=KP3.cam||(KP3.cam=[0,0]),k=1-Math.exp(-dt*(x||z?3.4:2.2));c[0]+=(x-c[0])*k;c[1]+=(z-c[1])*k;if(!x&&!z&&Math.abs(c[0])+Math.abs(c[1])<.02)c[0]=c[1]=0;return c[0]||c[1]?[fx+c[0],fz+c[1]]:null;}

// ================= the face at the glass (CH03.md, scene 15). The lamp's out, and it's come to the window. You hold it there with your eyes until it's light
// when it comes: the lamp dies while you're in, or you've let it go four nights and the window's dark, or the one night the lamp's own seam gives out
const kp3FaceOk=()=>{const k=kp3S();return kp3Ch()>=3&&kp3Taught()&&k.stared!==S.day&&k.caughtDay!==S.day&&!S.bound&&!KP3.quiet;};
// the seam: in chapter 3, the second night after the first one kept. The lamp weeps for two days first, and it can't be your fault
const kp3Seam=()=>{const k=kp3S();return kp3Ch()===3&&!k.seen.face&&k.seen.kept&&S.day>=k.seen.kept+1&&!k.seen.seamOff;};
const kp3Weeps=()=>{const k=kp3S();return kp3Ch()===3&&!!k.seen.lit&&!k.seen.face&&!!k.seen.kept;};
// indoors, after dark: what goes along the wall outside, before it's at the window. Light the lamp and it stops
function kp3House0(dt,lv){const k=kp3S();
  const due=!k.lamp.lit&&S.hour>=21.5&&kp3FaceOk()&&(KP3.dry===S.day||lv>=4);
  if(kp3Seam()&&S.hour>=25.4&&k.lamp.lit&&kp3FaceOk()){k.lamp.oil=0;k.lamp.lit=0;KP3.chipK='';KP3.dry=S.day;KP3.seam=S.day;SFX.sputter&&SFX.sputter();v3Tell('lamp',{lit:false,dry:true});}
  if(!due){if(KP3.hs)KP3.hs=null;return;}
  const h=KP3.hs||(KP3.hs={t:0,n:0});h.t+=dt;HZ4.quiet=1;const at=(t,n,f)=>{if(h.t>t&&h.n===n){h.n++;f();}};
  at(4,0,()=>kp3Say('The crickets have stopped.',2.4));at(8,1,()=>{kp3Say('A light goes along the wall outside, from one window to the next.',3.4,true);h.g=h.t;});
  at(13,2,()=>{if(kp3First())return;if(A.ok){A.tone(1900,.05,'sine',.07,{});A.tone(2600,.09,'sine',.03,{delay:.01});}});at(14.6,3,()=>kp3Face({}));}
// the first time it comes, and the first time you hold it till the sun's up, are scene 15 (cut3scenes.js): the stare goes between. No such scene, or it can't play: my own short way in and out
const kp3Scene=(id,done)=>v3Has('cut3')&&!!CUT3.scenes[id]&&cut3Play(id,done);
function kp3First(){if(kp3S().seen.face||!kp3Scene('ch3_15_face',()=>kp3Face({cut:1})))return false;KP3.hs=null;return true;}
function kp3Dark(v){const e=$('fade');e.style.transition='none';e.style.opacity=v;void e.offsetWidth;e.style.transition='';}   // black, or not, at once
// the light walking past, seen from the room
function kp3GlowIn(L){const h=KP3.hs;if(!h||!h.g||S.room!=='cabin')return;const R=ROOMS.cabin,u=(h.t-h.g)/6;if(u>1.2)return;const W=((SPR[R.shell||'room_cabin']||{}).room||{}).windows||[],s=kp3Sill();for(const w of W.length?W:[[s.x-R.ox,0]]){const x=R.ox+w[0],k=Math.max(0,1-Math.abs((R.ox+R.w)-(R.w+1)*u-x)/1.6);if(k>0){glowAt(sx(x),sz(R.oz)-52,30,[255,170,70],.9*k*L);glowAt(sx(x),sz(R.oz)-20,90,[255,130,50],.4*k*L);}}}

const KP3F={cv:null,face:null};
// the face, big: the same carved pumpkin, with its candle as a thing that can be turned up and down
function kp3FaceCv(){if(KP3F.face)return KP3F.face;const {W,H}=SC,b=scareBase(),mk=()=>{const c=document.createElement('canvas');c.width=W;c.height=H;return c;};const base=mk(),lit=mk(),mask=mk();const g=base.getContext('2d');
  const d=g.createImageData(W,H);d.data.set(b.data);for(let y=0;y<H;y++)for(let x=0;x<W;x++){const u=(x+.5-96)/86,v=(y+.5-126)/96;if(u*u+v*v>1&&!(y<46&&x>84&&x<112&&b.data[(y*W+x)*4]>30))d.data[(y*W+x)*4+3]=0;}g.putImageData(d,0,0);
  const cx=96,cy=126,rx=86,ry=96,poly=(q,P_)=>{q.beginPath();P_.forEach(([x,y],i)=>i?q.lineTo(x,y):q.moveTo(x,y));q.closePath();q.fill();};
  // two uneven eyes, one a little lower than the other, a nose, and a grin with the teeth somebody cut
  const E=[[[34,80],[50,86],[85,115],[66,127],[45,125]],[[158,90],[143,96],[109,120],[128,133],[149,132]]],N=[[97,127],[88,143],[95,146],[103,144]];
  const M=[[25,143],[41,157],[55,160],[59,173],[68,174],[72,164],[88,168],[91,181],[101,182],[104,168],[120,164],[123,175],[132,173],[136,159],[150,155],[167,140],[160,160],[148,177],[135,190],[132,178],[121,181],[119,198],[104,205],[90,206],[77,199],[74,182],[63,180],[60,190],[47,179],[33,161]],all=[...E,N,M];
  // the knife's cut, seen on the edges the light doesn't reach
  g.fillStyle='#7c4420';all.forEach(q=>{for(const [i,j] of [[-2,-1],[2,-1],[0,-3],[-1,2],[1,2]])poly(g,q.map(([x,y])=>[x+i,y+j]));});g.fillStyle='#160706';all.forEach(q=>poly(g,q));
  g.fillStyle='#cdbf94';for(const [x,y,l] of [[62,190,13],[80,201,20],[99,206,11],[113,202,24],[137,188,9]]){g.fillRect(x,y,3,l);g.fillRect(x-1,y,5,3);g.fillRect(x,y+l,3,2);g.fillStyle='#e8dcb4';g.fillRect(x,y,1,l);g.fillStyle='#cdbf94';}   // wax, run down off the lip
  const m=mask.getContext('2d');m.fillStyle='#fff';all.forEach(q=>poly(m,q));
  // lit: the thickness of the shell first, then the light through it
  const l=lit.getContext('2d'),w2=l.createRadialGradient(96,176,6,96,150,100);w2.addColorStop(0,'#e88a2c');w2.addColorStop(.5,'#b4531a');w2.addColorStop(1,'#6a240c');const gr=l.createRadialGradient(96,178,5,96,152,98);gr.addColorStop(0,'#fff8d4');gr.addColorStop(.25,'#ffdc70');gr.addColorStop(.6,'#f89a28');gr.addColorStop(1,'#c4480e');
  all.forEach(q=>{l.save();l.beginPath();q.forEach(([x,y],i)=>i?l.lineTo(x,y):l.moveTo(x,y));l.closePath();l.clip();l.fillStyle=w2;l.fillRect(0,0,W,H);l.fillStyle=gr;poly(l,q.map(([x,y])=>[x+(x<96?3:-3),y+(q===M?4:5)]));l.restore();});
  return KP3F.face={base,lit,mask,all};}
// (its edges close in by themselves, so the page's own dark ring for a high fear waits: the two together would cover its eyes)
function kp3Face(o){o=o||{};if(S.mode!=='play'&&!o.force)return false;const k=kp3S(),short=typeof fearMode==='function'&&fearMode()!=='full';k.seen.face=k.seen.face||S.day;KP3.hs=null;k.lamp.lit=0;KP3.chipK='';
  const F=KP3.f={t:o.t||0,T:o.T||(short?30:70),short,n:o.n||0,ph:o.again||o.cut?'stare':'in',pt:0,L:[0,0],off:0,imm:0,wet:0,lid:[0,0],lidAt:[-9,-9],eye:[0,0],cand:1,near:0,vx:0,vy:0,dx:0,dy:0,h0:o.again?k.face.h0:S.hour,shk:0,crk:[],ptr:null,kb:0,pi:0,msg:'',msgT:0,done:o.done,save:0,blk:0,pad:[]};
  document.documentElement.classList.add('kp3face');F.near=F.n;for(let i=0;i<F.n;i++)F.crk.push(i);k.face={day:S.day,t:F.t,n:F.n,h0:F.h0};S.mode='play';if(!o.again)try{saveGame(true);}catch(e){}S.mode='cine';for(const q in keys)keys[q]=false;try{$('hud').hidden=true;$('buttons').hidden=true;$('skip').hidden=true;}catch(e){}
  F.pulls=[[.18,1,.35,'knock'],[.44,-1,.2,short?'':'stool'],[.68,.2,1,'tuck']].filter(q=>q[3]);
  if(!KP3F.ui){const u=KP3F.ui=document.createElement('div');u.id='kp3Eyes';u.innerHTML='<button type="button"></button><button type="button"></button>';const st=document.createElement('style');st.textContent='.kp3face #fearVig{opacity:0!important}#kp3Eyes{position:fixed;left:0;right:0;bottom:calc(14px + env(safe-area-inset-bottom));display:none;justify-content:space-between;padding:0 16px;z-index:30;pointer-events:none}#kp3Eyes button{pointer-events:auto;min-width:118px;min-height:54px;font:16px/1.1 "Hollow Pixel",monospace;color:#d8c8a8;background:rgba(18,12,10,.82);border:0;box-shadow:0 0 0 2px #0a0606,0 0 0 4px #5a4026;touch-action:none}#kp3Eyes button.go{color:#fff2c8;box-shadow:0 0 0 2px #0a0606,0 0 0 4px #e0a040}#kp3Eyes button small{display:block;font-size:12px;color:#94836a;margin-top:3px}';document.head.appendChild(st);document.body.appendChild(u);
    [...u.children].forEach((b,i)=>{b.setAttribute('aria-label',i?'Blink your right eye':'Blink your left eye');b.addEventListener('pointerdown',e=>{e.stopPropagation();e.preventDefault();kp3Lid(i);});b.addEventListener('click',e=>{e.stopPropagation();if(e.detail===0)kp3Lid(i);});b.addEventListener('contextmenu',e=>e.preventDefault());});}
  const pad=typeof GP!=='undefined'&&GP.mode==='pad',hint=pad?['LB','RB']:TOUCH?['','']:['Q','E'];[...KP3F.ui.children].forEach((b,i)=>b.innerHTML=(i?'Right eye':'Left eye')+(hint[i]?`<small>${hint[i]}</small>`:''));KP3F.ui.style.display='flex';
  cine={kp3:1,hidePlayer:true,update:kp3FaceStep,custom:kp3FaceDraw};if(!o.again){A.ok&&A.hiss(.9,.05,'bandpass',420,{q:2});v3Tell('hollow',{phase:'face'});}if(o.cut){kp3FaceOn(F);kp3Dark(0);}else fade(0);return true;}
function kp3FaceOn(F){F.ph='stare';F.pt=0;F.imm=2.5;if(A.ok){A.tone(41,3.2,'sawtooth',.09,{filter:['lowpass',190],verb:true});A.tone(58.3,3,'sine',.12,{verb:true});}cam.shake=.2;fearAdd(12,'scare');kp3FaceMsg('Don’t look away.',3.4);}
function kp3FaceMsg(m,t){const F=KP3.f;F.msg=m;F.msgT=t||3;}
// where you're looking, on the picture: the cursor, your thumb, or the arrows and the stick
function kp3FacePtr(e){const F=KP3.f;if(!F||S.mode!=='cine'||!cine||!cine.kp3||e.target&&e.target.closest&&e.target.closest('#kp3Eyes'))return;
  if(e.type==='pointerdown'&&e.pointerType==='mouse'&&(e.button===0||e.button===2)){e.preventDefault();kp3Lid(e.button?1:0);}
  if(e.pointerType!=='mouse'&&e.type==='pointerdown'&&F.ptr==null)F.ptr=e.pointerId;if(e.pointerType!=='mouse'&&e.pointerId!==F.ptr)return;if((e.type==='pointerup'||e.type==='pointercancel')&&e.pointerType!=='mouse'){F.ptr=null;return;}
  F.kb=0;F.L=[(e.clientX/innerWidth-.5)*2,(e.clientY/innerHeight-.5)*2];}
function kp3Lid(i){const F=KP3.f;if(!F||F.ph!=='stare')return;const now=F.pt;if(now-F.lidAt[i]<.3)return;F.lidAt[i]=now;A.ok&&A.tone(i?210:180,.06,'sine',.03);
  if(now-F.lidAt[1-i]<.16){F.lidAt=[now,now];kp3Slip('You blinked.');return;}F.eye[i]=now;if(F.eye[1-i]&&now-F.eye[1-i]<5&&F.wet>.25){F.wet=0;F.eye=[0,0];F.taught=1;if(F.msg.indexOf('eye')>=0)F.msgT=0;}}
// you looked away, or blinked: it's nearer, and there's a crack in a pane. The third time is the last you know
function kp3Slip(why){const F=KP3.f;if(F.imm>0)return;F.n++;F.imm=2.2;F.off=0;F.shk=.5;F.wet=Math.min(F.wet,.3);F.eye=[0,0];F.blk=.22;F.crk.push(F.n-1);if(A.ok){for(let i=0;i<4;i++)A.tone(2400+Math.random()*900,.04,'square',.03,{delay:i*.07+Math.random()*.03});A.tone(46,.9,'sine',.16,{});}fearAdd(14,'scare');
  if(F.n>=3){F.ph='lost';F.pt=0;return;}kp3FaceMsg(F.n===1?(why||'')+' It’s closer.':'Don’t look away again.',2.6);}
function kp3FaceEnd(held){document.documentElement.classList.remove('kp3face');const k=kp3S(),F=KP3.f;k.face=null;KP3.f=null;cine=null;KP3F.ui.style.display='none';KP3.seam=0;$('hud').hidden=false;$('buttons').hidden=false;
  if(held){k.stared=S.day;k.held=(k.held||0)+1;k.seen.wax=S.day+1;v3Tell('hollow',{phase:'held'});S.mode='trans';fade(1);setTimeout(()=>{const d=KP3P.door();S.room=null;newDay('It was at the glass till the sun came up.',[d.x,d.z+1.3]);S.energy=Math.round(S.energyMax*.6);try{updateHud();}catch(e){}fade(0);S.mode='play';v3Tell('dawn',{day:S.day,held:1});try{saveGame(true);}catch(e){}F&&F.done&&F.done(true);},900);}
  else{S.mode='play';kp3Caught(null);F&&F.done&&F.done(false);}}
function kp3FaceStep(dt){const F=KP3.f;if(!F||S.paused)return;F.pt+=dt;F.msgT-=dt;const k=kp3S();
  if(F.ph==='in'){   // black; a light comes up on the curtain, swinging a little, as if somebody were walking up with a lantern; one tap; and then the curtain isn't there
    if(F.pt>3.1&&!F.tap){F.tap=1;A.ok&&(A.tone(1900,.05,'sine',.08,{}),A.tone(2700,.1,'sine',.03,{delay:.01}));}
    if(F.pt>4.3)kp3FaceOn(F);return;}
  if(F.ph==='lost'){if(F.pt>.9)kp3FaceEnd(false);return;}
  if(F.ph==='dawn'){if(F.pt>1.2&&!F.hen){F.hen=1;A.ok&&(A.tone(520,.12,'square',.02,{slide:640}),A.tone(610,.3,'square',.02,{slide:430,delay:.16}));}if(F.pt>6.4)kp3FaceEnd(true);return;}
  // ---- the stare
  F.t+=dt;S.hour=F.h0+(29.6-F.h0)*clamp(F.t/F.T,0,1);if(S.hour>25.98&&S.hour<30)S.hour=Math.min(S.hour,29.99);F.imm-=dt;F.shk=Math.max(0,F.shk-dt);F.blk=Math.max(0,F.blk-dt);F.near+=(F.n-F.near)*Math.min(1,dt*(F.blk>0?30:0));if((F.save-=dt)<=0){F.save=8;k.face={day:S.day,t:F.t,n:F.n,h0:F.h0};const h=S.hour;S.mode='play';S.hour=Math.min(F.h0,25.9);try{saveGame(true);}catch(e){}S.hour=h;S.mode='cine';}   // (saved as you stand in the room, so closing the game doesn't let you off)
  // the arrows, the letters or the stick move your eyes; the cursor and a thumb are where they are
  let ix=(keys.ArrowRight||keys.KeyD?1:0)-(keys.ArrowLeft||keys.KeyA?1:0),iy=(keys.ArrowDown||keys.KeyS?1:0)-(keys.ArrowUp||keys.KeyW?1:0);
  try{const p=typeof GP!=='undefined'&&GP.mode==='pad'&&gpPad();if(p){const a=gpStick(p,0),b=gpStick(p,2);ix+=a[0]+b[0];iy+=a[1]+b[1];const B=[4,5,6,7].map(i=>gpBtn(p,i));if((B[0]&&!F.pad[0])||(B[2]&&!F.pad[2]))kp3Lid(0);if((B[1]&&!F.pad[1])||(B[3]&&!F.pad[3]))kp3Lid(1);F.pad=B;}}catch(e){}
  if(ix||iy){F.kb=1;F.L[0]=clamp(F.L[0]+ix*dt*1.15,-1,1);F.L[1]=clamp(F.L[1]+iy*dt*1.15,-1,1);}
  // what pulls: a sound first, then the view drifts toward it
  const P0=F.pulls[F.pi];if(P0&&F.t>P0[0]*F.T){F.pi++;F.pull={t:0,x:P0[1],y:P0[2],k:P0[3]};if(A.ok){if(P0[3]==='knock')for(let i=0;i<3;i++)A.tone(96,.12,'sine',.22,{delay:i*.55,pan:.7});else if(P0[3]==='stool'){A.hiss(.09,.25,'lowpass',900,{pan:-.7});A.tone(120,.2,'square',.05,{pan:-.7});A.hiss(.07,.12,'lowpass',700,{pan:-.7,delay:.22});}else for(let i=0;i<4;i++)A.tone(560,.34,'triangle',.028,{slide:690,delay:i*.5});}
    kp3FaceMsg({knock:'Three knocks, at the door behind you.',stool:'Behind you, the stool falls over.',tuck:'Something whines, by your legs. Then it stops.'}[P0[3]],3.2);}
  const tall=VH>VW;let tx=(Math.sin(F.t*.61)*.1+Math.sin(F.t*1.37)*.05)*(tall?.4:1),ty=Math.sin(F.t*.83+1)*(tall?.05:.07);if(F.pull){const q=F.pull;q.t+=dt;const u=clamp((q.t-.5)/1.6,0,1)*clamp((6.4-q.t)/1.6,0,1);if(tall){tx-=q.x*u*.04;ty+=(q.x<0?1:-1)*u*.32;}else{tx-=q.x*u*.62;ty-=q.y*u*.5;}if(q.t>6.5)F.pull=null;}
  F.dx+=(tx-F.dx)*Math.min(1,dt*2.6);F.dy+=(ty-F.dy)*Math.min(1,dt*2.6);
  // are you on it?
  const ax=(F.L[0]-F.dx)*(VW>VH?VW/VH:1),ay=(F.L[1]-F.dy)*(VH>VW?VH/VW:1),on=Math.hypot(ax,ay)<.52+.06*F.n;F.on=on;
  if(on){F.off=Math.max(0,F.off-dt*2);F.cand+=(clamp(.92-.86*F.t/F.T,.06,1)-F.cand)*dt*.9;}else{F.off+=dt;F.cand+=(1.25-F.cand)*dt*3;if(F.off>1&&F.imm<=0)kp3Slip('');}
  // your eyes water. One, then the other
  F.wet=Math.min(1.35,F.wet+dt/(F.short?16:12.5));if(F.wet>.62&&!F.asked){F.asked=1;kp3FaceMsg('Your eyes are watering. Blink one eye at a time.',4);}if(F.wet>=1.34)kp3Slip('You blinked.');
  if((F.hb=(F.hb||0)-dt)<=0){F.hb=on?1.05-.12*F.n:.5;A.ok&&A.tone(48,.15,'sine',.05+.03*F.n,{});}if(!on&&(F.gl=(F.gl||0)-dt)<=0){F.gl=.34;A.ok&&A.tone(3100,.02,'square',.012);}
  fearAdd(dt*(on?.45:1.6),'dark');[...KP3F.ui.children].forEach((b,i)=>b.classList.toggle('go',F.wet>.55&&!(F.eye[i]&&F.pt-F.eye[i]<5)));
  if(F.t>=F.T){F.ph='dawn';F.pt=0;KP3F.ui.style.display='none';F.msgT=0;if(!k.held)kp3Scene('ch3_15_face/2',()=>{kp3Dark(1);kp3FaceEnd(true);});}}
// ---- drawn at half size and doubled, like the rest of the close work
function kp3FaceDraw(g0){const F=KP3.f;if(!F){g0.fillStyle='#000';g0.fillRect(0,0,VW,VH);return;}const w=Math.ceil(VW/2),h=Math.ceil(VH/2);let c=KP3F.cv;if(!c||c.width!==w||c.height!==h){c=KP3F.cv=document.createElement('canvas');c.width=w;c.height=h;}const g=c.getContext('2d');g.imageSmoothingEnabled=false;
  const now=performance.now()/1000,p=clamp(F.t/F.T,0,1),dawn=F.ph==='dawn'?1:clamp((p-.7)/.3,0,1),fl=.92+.05*Math.sin(now*9)+.03*Math.sin(now*17.3),stare=F.ph==='stare';
  let cn=F.ph==='in'?0:F.ph==='lost'?0:F.ph==='dawn'?Math.max(0,.06-F.pt*.1):F.cand;cn*=fl;const sh=F.shk>0?Math.round((Math.random()-.5)*F.shk*8):0;
  const tall=h>w,sl=tall?11:15,ww=Math.round(tall?Math.min(w-2*sl-20,h*.6):Math.min(w*.6,h*1.04)),wh=Math.round(Math.min(ww*(tall?1.18:.86),h*.86)),room=tall?(w-ww)/2-sl-4:1e9,ox=Math.round(clamp((stare||F.ph==='lost'?F.dx*w*.5:0)+sh,-room,room)),oy=Math.round((stare||F.ph==='lost'?F.dy*h*.5:0)-(tall?h*.06:0)),cx=w/2+ox,cy=h*.47+oy;
  // the room: a wall with no light on it but what comes through the glass
  const lum=Math.max(cn*.5,dawn*.5);g.fillStyle=`rgb(${8+lum*44|0},${6+lum*24|0},${9+lum*16+dawn*12|0})`;g.fillRect(0,0,w,h);for(let y=0;y<h;y+=9){g.fillStyle=`rgba(0,0,0,.28)`;g.fillRect(0,y+((oy%9)+9)%9,w,1);}
  const near=F.near,x0=Math.round(cx-ww/2),y0=Math.round(cy-wh/2);
  // outside the glass
  g.save();g.beginPath();g.rect(x0,y0,ww,wh);g.clip();const mix=(a,b,k)=>a.map((v,i)=>v+(b[i]-v)*k|0),sk=k=>k<.5?mix([5,6,14],[52,58,74],k*2):mix([52,58,74],[214,170,160],k*2-1),lo=mix([4,5,10],[240,190,150],dawn);const sg=g.createLinearGradient(0,y0,0,y0+wh);sg.addColorStop(0,`rgb(${sk(dawn*.72)})`);sg.addColorStop(1,`rgb(${lo})`);g.fillStyle=sg;g.fillRect(x0,y0,ww,wh);
  const gone=F.ph==='dawn'&&F.pt>3;
  if(F.ph==='in'){const u=clamp((F.pt-.7)/2.3,0,1),sw=Math.sin(F.pt*3.1)*(1-u)*ww*.16;const gg=g.createRadialGradient(cx+sw,cy+wh*.12,2,cx+sw,cy+wh*.12,ww*(.2+.4*u));gg.addColorStop(0,`rgba(255,196,96,${.95*u})`);gg.addColorStop(.5,`rgba(232,130,44,${.6*u})`);gg.addColorStop(1,'rgba(120,40,10,0)');g.fillStyle='#0a0908';g.fillRect(x0,y0,ww,wh);g.fillStyle=gg;g.fillRect(x0,y0,ww,wh);
    for(let x=0;x<ww;x+=7){g.fillStyle=`rgba(20,10,6,${.34+.2*Math.sin(x*1.7)})`;g.fillRect(x0+x,y0,3,wh);}   // his old curtain
    if(F.tap){const q=Math.max(0,1-(F.pt-3.1)*2),bx=x0+ww*.63|0,by=y0+wh*.46+q*2|0;g.fillStyle='rgba(14,8,6,.9)';g.fillRect(bx,by,3,17);g.fillRect(bx-1,by+5,5,2);g.fillRect(bx+1,by+17,3,wh);}}
  else if(gone){// the hill, and it on its post, head down
    const hy=y0+wh*.62;g.fillStyle='#fff0c8';g.beginPath();g.arc(cx+ww*.24,hy-6,7,0,7);g.fill();g.fillStyle='#5a5a3c';g.beginPath();g.moveTo(x0,y0+wh);g.lineTo(x0,hy+12);g.quadraticCurveTo(cx,hy-14,x0+ww,hy+14);g.lineTo(x0+ww,y0+wh);g.fill();for(let i=0;i<150;i++){const u=hash(i,3),v=hash(i,8);g.fillStyle=i%3?'#6c6a42':'#4a4c34';g.fillRect(x0+u*ww|0,hy+6+v*(y0+wh-hy)|0,2,2+(v*3|0));}const cr=kp3CrowCv('S',0);if(cr){g.globalAlpha=.95;g.drawImage(cr,0,0,96,176,Math.round(cx-ww*.08)-14,Math.round(hy-46),28,51);g.globalAlpha=1;}g.fillStyle='rgba(230,226,232,.5)';for(let i=0;i<14;i++)g.fillRect(x0+ww*.86+Math.sin(i*.7)*1.5|0,hy-6-i*4|0,2,4);}
  else{const fc=kp3FaceCv(),sc=(tall?ww/146:wh/172)*[1,1.17,1.38,2.1][Math.min(3,Math.round(near))]*(F.ph==='lost'?1+F.pt*1.4:1),fw=192*sc,fh=256*sc,fx=Math.round(cx-fw/2),fy=Math.round(cy-fh*.5),br=.2+.4*Math.min(1,cn)+.45*dawn;
    g.save();g.beginPath();g.ellipse(cx,cy,fw*.45+ww*.05,fh*.38+ww*.05,0,0,7);g.fillStyle=`rgba(4,3,5,${.5*(1-dawn*.6)})`;g.fill();g.restore();
    // the shell, lit only from inside and by the morning behind it
    const tmp=KP3F.t||(KP3F.t=document.createElement('canvas'));tmp.width=192;tmp.height=256;const q=tmp.getContext('2d');q.globalCompositeOperation='source-over';q.drawImage(fc.base,0,0);q.globalCompositeOperation='source-atop';q.fillStyle=`rgba(5,4,8,${clamp(1-br,0,.9)})`;q.fillRect(0,0,192,256);if(cn>.02){const gl=q.createRadialGradient(96,150,20,96,150,104);gl.addColorStop(0,`rgba(255,120,30,${.34*Math.min(1,cn)})`);gl.addColorStop(1,'rgba(255,80,10,0)');q.fillStyle=gl;q.fillRect(0,0,192,256);}
    g.drawImage(tmp,fx,fy,fw,fh);
    if(F.ph!=='lost'){g.globalAlpha=clamp(cn*1.15,0,1);g.drawImage(fc.lit,fx,fy,fw,fh);g.globalAlpha=1;
      // its candle: tall and pleased when you look away, a blue bead by the end
      const ch=Math.max(2,34*cn)*sc,lx=Math.sin(now*3.3)*(1.4-Math.min(1,cn))*2.4*sc,bx=cx-2*sc,by=fy+178*sc;g.save();g.beginPath();for(const P_ of fc.all){P_.forEach(([x,y],i)=>i?g.lineTo(fx+x*sc,fy+y*sc):g.moveTo(fx+x*sc,fy+y*sc));g.closePath();}g.clip();g.fillStyle='#d8caa0';g.fillRect(bx-3*sc,by,7*sc,30*sc);const blue=cn<.16;for(const [rw,k,col] of [[6,1,blue?'#2a4a9a':'#ffb030'],[4,.76,blue?'#5a86e0':'#ffe070'],[2,.44,blue?'#c0d8ff':'#fffbe8']]){g.fillStyle=col;g.beginPath();g.moveTo(bx-rw*sc*.5,by);g.quadraticCurveTo(bx-rw*sc*.7,by-ch*k*.5,bx+lx*k,by-ch*k);g.quadraticCurveTo(bx+rw*sc*.7,by-ch*k*.5,bx+rw*sc*.5,by);g.fill();}g.restore();}
    if(F.ph==='dawn'&&F.pt>.4)for(let i=0;i<16;i++){const a=clamp(F.pt-.4-i*.06,0,1)*(1-i/16)*.5;g.fillStyle=`rgba(220,214,224,${a})`;g.fillRect(cx-ww*.13+Math.sin(i*.6+now)*2.4|0,fy+fh*.42-i*5|0,3,5);}}
  // cold on the glass, and what it does to it
  g.fillStyle=`rgba(190,210,235,${.05+.05*dawn})`;for(let i=0;i<4;i++){const a=x0+ww*(.1+i*.27);g.beginPath();g.moveTo(a,y0);g.lineTo(a+ww*.07,y0);g.lineTo(a-ww*.12,y0+wh);g.lineTo(a-ww*.19,y0+wh);g.fill();}
  if(!gone&&F.ph!=='in')F.crk.forEach((n,i)=>{const ax=x0+ww*(n?.72:.26),ay=y0+wh*(n?.68:.3);g.strokeStyle='rgba(225,235,245,.75)';g.lineWidth=1;for(let j=0;j<7;j++){let X=ax,Y=ay,A_=j*.9+n;g.beginPath();g.moveTo(X,Y);for(let z=0;z<4;z++){A_+=(hash(j+n*7,z)-.5)*.9;X+=Math.cos(A_)*ww*.05;Y+=Math.sin(A_)*ww*.05;g.lineTo(X,Y);}g.stroke();}});
  g.restore();
  // the frame, the bars, the sill with the dead lamp on it
  const fr=(x,y,W_,H_)=>{const k=.3+lum*1.5;g.fillStyle=`rgb(${Math.min(120,62*k)|0},${Math.min(90,42*k)|0},${Math.min(70,30*k)|0})`;g.fillRect(x,y,W_,H_);g.fillStyle='rgba(0,0,0,.45)';g.fillRect(x,y+H_-1,W_,1);g.fillRect(x+W_-1,y,1,H_);};
  fr(x0-9,y0-9,ww+18,9);fr(x0-9,y0,9,wh);fr(x0+ww,y0,9,wh);fr(x0+(ww>>1)-2,y0,4,wh);fr(x0,y0+(wh>>1)-2,ww,4);fr(x0-sl,y0+wh,ww+sl*2,8);const tin=kp3TinCv(0);g.drawImage(tin,x0+ww-26,y0+wh-26,22,28);
  // what its candle throws on your blanket: warm and shapeless, and thinner as the candle goes down
  const by=y0+wh+16;if(by<h){g.fillStyle=`rgb(${14+lum*60|0},${12+lum*36|0},${18+lum*34|0})`;g.fillRect(0,by,w,h-by);for(let x=-20;x<w+20;x+=16){g.fillStyle='rgba(0,0,0,.22)';g.fillRect(x+((ox%16)+16)%16,by,1,h-by);}if(cn>.05&&F.ph!=='in'){const R=ww*.8,q=g.createRadialGradient(0,0,0,0,0,R),a=.3*Math.min(1,cn);q.addColorStop(0,`rgba(255,150,60,${a})`);q.addColorStop(.5,`rgba(220,100,34,${a*.45})`);q.addColorStop(1,'rgba(160,60,20,0)');g.save();g.beginPath();g.rect(0,by,w,h-by);g.clip();g.translate(cx,by);g.scale(1,.62);g.fillStyle=q;g.fillRect(-R,0,R*2,R);g.restore();}}
  // your own eyes: the edges close in, the water, the lids
  const vg=g.createRadialGradient(w/2,h/2,Math.min(w,h)*(.5-.16*(stare?p:0)-.04*F.n),w/2,h/2,Math.hypot(w,h)*.56);vg.addColorStop(0,'rgba(2,1,4,0)');vg.addColorStop(1,`rgba(2,1,4,${F.ph==='dawn'?.5:.94})`);g.fillStyle=vg;g.fillRect(0,0,w,h);
  g0.imageSmoothingEnabled=false;g0.globalAlpha=1;g0.drawImage(c,0,0,w,h,0,0,w*2,h*2);
  if(stare&&F.wet>.35){const q=(F.wet-.35);g0.globalAlpha=Math.min(.6,q*.75);const o=Math.round(2+q*9);g0.drawImage(c,0,0,w,h,o,Math.round(o*.4),w*2,h*2);g0.globalAlpha=Math.min(.45,q*.5);g0.drawImage(c,0,0,w,h,-o,Math.round(o*.6),w*2,h*2);g0.globalAlpha=1;g0.fillStyle=`rgba(180,200,225,${Math.min(.13,q*.13)})`;g0.fillRect(0,0,VW,VH);}
  if(stare)for(const i of [0,1]){const a=F.pt-F.lidAt[i];if(a<.34){const u=a<.1?a/.1:a<.2?1:1-(a-.2)/.14;const hh=Math.round(VH*.5*u);g0.fillStyle='#060307';g0.fillRect(i?VW>>1:0,0,(VW>>1)+1,hh);g0.fillRect(i?VW>>1:0,VH-hh,(VW>>1)+1,hh);}}
  if(F.ph==='dawn'){const a=F.pt-2.5,u=a>0&&a<1?Math.sin(Math.min(1,a)*Math.PI):0;if(u>0){const hh=Math.ceil(VH*.52*Math.min(1,u*1.5));g0.fillStyle='#060307';g0.fillRect(0,0,VW,hh);g0.fillRect(0,VH-hh,VW,hh);}}
  if(F.ph==='lost'||F.blk>.12){g0.fillStyle=`rgba(2,1,3,${F.ph==='lost'?Math.min(1,F.pt*2.6):.9})`;g0.fillRect(0,0,VW,VH);}
  if(stare){const X=Math.round((F.L[0]+1)/2*VW),Y=Math.round((F.L[1]+1)/2*VH);g0.strokeStyle=F.on?'rgba(255,236,190,.55)':'rgba(255,90,60,.9)';g0.lineWidth=2;g0.beginPath();g0.arc(X,Y,7,0,7);g0.stroke();g0.fillStyle=g0.strokeStyle;g0.fillRect(X-1,Y-1,2,2);
    if(!F.on){g0.fillStyle=`rgba(120,10,6,${Math.min(.3,F.off*.3)})`;g0.fillRect(0,0,VW,VH);}}
  if(F.msgT>0&&F.msg){g0.save();const fs=VW<420?14:16;g0.font=fs+'px "Hollow Pixel",monospace';g0.textAlign='center';g0.globalAlpha=Math.min(1,F.msgT*2);const L=[];let l='';for(const q of F.msg.split(' ')){if(g0.measureText(l+' '+q).width>VW-36&&l){L.push(l);l=q;}else l=l?l+' '+q:q;}L.push(l);L.forEach((t,i)=>{const Y=26+i*(fs+5),W_=g0.measureText(t).width;g0.fillStyle='rgba(6,4,8,.72)';g0.fillRect(VW/2-W_/2-8,Y-fs,W_+16,fs+7);g0.fillStyle='#efe2c4';g0.fillText(t,VW/2,Y);});g0.restore();}}

// ================= the morning after the first walk round the stones (CH02.md, scene 13): it's at the back door. By noon it's on its hill. The cutscene's own, when there is one
function kp3BackDoor(){const k=kp3S();if(k.bdoor!==S.day-1||k.seen.bdoor)return;k.seen.bdoor=S.day;if(typeof CUT3!=='undefined'&&CUT3.scenes&&CUT3.scenes.ch2_13_back_door)return;
  const B={t:0};S.mode='cine';try{$('hud').hidden=true;$('buttons').hidden=true;$('skip').hidden=true;}catch(e){}
  cine={kp3b:1,hidePlayer:true,update(dt){B.t+=dt;if(B.t>4.6&&!B.n){B.n=1;S.hour=12;}if(B.t>5.6){cine=null;S.mode='play';$('hud').hidden=false;$('buttons').hidden=false;KP3.h0=S.hour;fade(0);if(A.ok)for(let i=0;i<3;i++)A.tone(520+i*40,.1,'square',.016,{slide:620,delay:i*.2});kp3Say('Straw, on the step.',3);try{saveGame(true);}catch(e){}}},
    custom(g){const w=Math.ceil(VW/2),h=Math.ceil(VH/2);const c=KP3F.cv&&KP3F.cv.width===w&&KP3F.cv.height===h?KP3F.cv:(KP3F.cv=Object.assign(document.createElement('canvas'),{width:w,height:h})),q=c.getContext('2d');q.imageSmoothingEnabled=false;const open=B.t>2.1&&B.t<4.6,noon=B.t>=4.6,dh=Math.round(h*.86),dw=Math.round(dh*.58),x0=(w-dw)>>1,y0=h-dh;
      q.fillStyle=noon?'#4a3626':'#0b0809';q.fillRect(0,0,w,h);for(let y=0;y<h;y+=8){q.fillStyle='rgba(0,0,0,.25)';q.fillRect(0,y,w,1);}
      if(!open&&!noon){q.fillStyle='#17110e';q.fillRect(x0-7,y0-7,dw+14,dh+7);q.fillStyle='#231a14';q.fillRect(x0,y0,dw,dh);for(let i=1;i<4;i++){q.fillStyle='#120c0a';q.fillRect(x0+(dw*i>>2),y0,1,dh);}q.fillStyle='#8a94a0';q.fillRect(x0,h-7,dw,2);q.fillStyle='#0b0809';q.fillRect(x0+dw*.36|0,h-7,7,2);q.fillRect(x0+dw*.56|0,h-7,7,2);}   // a line of light under the door, with two gaps in it
      else{q.fillStyle=noon?'#6a4c34':'#1c1512';q.fillRect(x0-7,y0-7,dw+14,dh+7);const s=q.createLinearGradient(0,y0,0,h);if(noon){s.addColorStop(0,'#9cc4dc');s.addColorStop(.52,'#d8e4d4');s.addColorStop(.53,'#8a9a4a');s.addColorStop(1,'#a8a050');}else{s.addColorStop(0,'#6c7682');s.addColorStop(1,'#949ca2');}q.fillStyle=s;q.fillRect(x0,y0,dw,dh);
        const cr=kp3CrowCv(noon?'S':'fS',0);if(cr&&!noon){const k=dh/150;q.save();q.beginPath();q.rect(x0,y0,dw,dh);q.clip();q.drawImage(cr,0,0,96,176,w/2-48*k,h-172*k+4,96*k,176*k);q.globalAlpha=.35;q.fillStyle='#d8dce0';for(let i=0;i<9;i++)q.fillRect(w/2+3+Math.sin(i*.8+B.t)*2|0,h-172*k+26*k-i*4|0,2,3);q.restore();}
        else if(cr){q.drawImage(cr,0,0,96,176,x0+dw*.6|0,y0+dh*.53-46|0,28,51);q.fillStyle='#e8c860';for(const [a,b] of [[.3,.99],[.52,.985],[.58,.995]])q.fillRect(x0+dw*a|0,h*b-2|0,6,1);}}
      g.imageSmoothingEnabled=false;g.drawImage(c,0,0,w,h,0,0,w*2,h*2);if(B.t<.5){g.fillStyle=`rgba(0,0,0,${1-B.t*2})`;g.fillRect(0,0,VW,VH);}}};}

// ================= the ground: the round of dead grass where it stood, today's share, the stones you've touched
function kp3RoundCv(){if(KP3.art.has('round'))return KP3.art.get('round');const c=document.createElement('canvas');c.width=44;c.height=30;const g=c.getContext('2d');for(let y=0;y<30;y++)for(let x=0;x<44;x++){const d=Math.hypot((x-21.5)/21,(y-14.5)/14),n=hash(x*3+1,y*5+2);if(d+n*.34<1){g.fillStyle=n>.72?'rgba(196,170,108,.75)':n>.36?'rgba(150,122,74,.72)':'rgba(104,82,52,.7)';g.fillRect(x,y,1,1);}}KP3.art.set('round',c);return c;}
function kp3Ground(){const k=kp3S();for(const [x,z] of k.round||[])if(onScreen(x,z,40))ctx2.drawImage(kp3RoundCv(),Math.round(sx(x))-22,Math.round(sz(z))-15);
  const h=k.share,p=KP3P.share();if(kp3Ch()>=2&&onScreen(p.x,p.z,40)){const X=Math.round(sx(p.x)),Y=Math.round(sz(p.z));if(!v3Has('valley')){ctx2.fillStyle='#2e2c2a';ctx2.fillRect(X-15,Y-6,30,12);ctx2.fillStyle='#8a867c';ctx2.fillRect(X-14,Y-6,28,8);ctx2.fillStyle='#a8a498';ctx2.fillRect(X-13,Y-6,26,2);}
    if(h&&h.day===S.day&&h.laid){const c=kp3Ico(h.laid);if(c)ctx2.drawImage(c,X-(c.width>>1),Y-c.height+4);}}
  if(kp3Ch()>=2){const b=k.b&&k.b.day===S.day?k.b.m:0;kp3Stones().forEach((q,i)=>{if(!onScreen(q.x,q.z,40))return;const X=Math.round(sx(q.x)),Y=Math.round(sz(q.z));if(!v3Has('valley')){ctx2.fillStyle='#26241f';ctx2.fillRect(X-7,Y-19,14,20);ctx2.fillStyle='#7c7a70';ctx2.fillRect(X-6,Y-18,12,18);ctx2.fillStyle='#a09c90';ctx2.fillRect(X-5,Y-18,3,17);}});}}
// a touched stone keeps a little of your light till the walk's done
function kp3StoneLight(t,L){const k=kp3S();if(kp3Ch()<2||!k.b||k.b.day!==S.day||!k.b.m)return;kp3Stones().forEach((q,i)=>{if(!(k.b.m&(1<<i))||!onScreen(q.x,q.z,60))return;const at=(KP3.bl||{})[i],u=at?Math.max(0,1-(performance.now()-at)/1400):0;glowAt(sx(q.x),sz(q.z)-9,22+u*50,[255,200,120],(.3+.6*u)*Math.max(.35,L));});}

// ================= today's random scares are quiet: in the rebuild it is one creature, with rules, and every scare comes from it
function kp3Hush(){H.vis=false;H.state='gone';H.timer=99;for(const k in M.cd)if(M.cd[k]<60)M.cd[k]=99;M.figs.length=0;M.dop=null;M.rush=null;M.watcher=null;if(M.v<6)M.v=6;S.storm=false;peekCD=99;sputCD=99;
  const n=S.night||(S.night={});n.phone=2;n.horn=1;n.turn=1;n.crawl=1;phone.ring=false;ruth.vis=false;ruth.on=false;ruth.done=true;const R=roomOf();if(R)R.knockT=1e6;
  for(const h of HOUSES){h.faceDone=S.day;h.faceT=0;}}

// every step of play
function kp3Tick(dt){const k=kp3S();
  // closed in the middle of the stare: a farm loads at its door, so it's back in to the window, a few seconds before
  if(k.face&&!KP3.f){if(k.face.day!==S.day)k.face=null;else{const p=kp3LampAt();S.room='cabin';if(p){P.x=p.x;P.z=p.z;P.fx=0;P.fz=-1;P.dir='N';}kp3Face({t:Math.max(0,k.face.t-4),n:k.face.n,again:1});return;}}
  if(KP3.day!==S.day){KP3.day=S.day;KP3.h0=S.hour;}
  let dh=S.hour-(KP3.h0==null?S.hour:KP3.h0);if(dh>0&&dh<3)kp3Burn(dh);
  // two in the morning, if you're up to hear it
  if(KP3.h0<25.86&&S.hour>=25.86){kp3Whistle();kp3Hint('whistle');}
  KP3.h0=S.hour;kp3House();kp3Hunt(dt);kp3Crow();KP3.bn=S.basket.length;
  if(KP3.straw&&Math.hypot(P.x-KP3P.post().x,P.z-KP3P.post().z)>2.6){KP3.straw=0;if(!k.near&&!KP3.gone){const q=KP3P.post();for(let i=0;i<9;i++)parts.push({x:q.x-1.1+Math.random()*.2,z:q.z+.05,y:1.9+Math.random()*.3,vx:(Math.random()-.5)*.3,vz:0,vy:0,t:0,life:1.6,col:i%2?'#c8a450':'#8a7038',size:2});kp3Say('Behind you, straw drops out of its sleeve.',2.8);}}
  if(k.hung&&k.hung.k==='can'){if(S.water>0){S.water=0;kp3Say('Your watering can’s up on the hill, tied to the post.',2.6);}}
  if(kp3Dew()&&Math.hypot(P.x-KP3P.under().x,P.z-KP3P.under().z)<3)kp3Hint('prints');
  if((KP3.chT=(KP3.chT||0)-dt)<=0){KP3.chT=.3;kp3Chip();}}

function kp3Use(o){const g=o.at;delete o.at;o.v3=1;o.dyn=true;o.ok=o.ok||(()=>true);Object.defineProperties(o,{x:{get(){const p=g();return p?p.x:1e6;}},z:{get(){const p=g();return p?p.z:1e6;}}});interact.unshift(o);}

if(V3.on){
  // the lamp: from the floor by the bed. When it wants you, it is the first thing your hand goes to
  kp3Use({r:1.25,on:()=>S.room==='cabin'&&!(kp3St()&&!st3Done('home')&&!(kp3St().f||{}).stove),
    finger:()=>kp3LampAt(),
    at(){const p=kp3LampAt();if(!p)return null;return kp3LampWants()&&Math.hypot(P.x-p.x,P.z-p.z)<1.2?{x:P.x+P.fx*.1,z:P.z+P.fz*.1}:p;},
    label:()=>{const L=kp3S().lamp;return !L.lit?'Light the lamp':kp3LampWants()?'Fill the lamp':'The lamp';},act:kp3LampAct});
  kp3Use({r:1.35,on:()=>!S.room&&kp3Ch()>=2&&!!kp3ShareHas()&&!kp3Share().laid&&S.hour>=6,at:()=>KP3P.share(),label:()=>`Lay the ${kp3Name(kp3ShareHas())} on the stone`,act:kp3ShareAct});
  for(let i=0;i<8;i++)kp3Use({r:1.35,on:()=>!S.room&&kp3BOpen()&&!(kp3B().m&(1<<i)),at:()=>kp3Stones()[i],label:()=>'Touch your lamp to the stone',act:()=>kp3Touch(i)});
  kp3Use({r:1.9,on:()=>!S.room&&!!kp3S().hung&&S.hour<20&&S.hour>=6,at:()=>{const p=KP3P.post();return {x:p.x+.5,z:p.z+.5};},label:()=>'Take back '+KP3_HUNG[kp3S().hung.k][0],act:kp3HungTake});
  {const _h=SFX.harvest;SFX.harvest=function(){const r=_h&&_h.apply(this,arguments);try{kp3Picked();}catch(e){}return r;};}
  // the story's marker for the lamp means the inside of that window
  try{const m=PLACE_MARKS.farmhouse||(PLACE_MARKS.farmhouse={});Object.defineProperty(m,'lamp',{configurable:true,enumerable:true,get(){const p=kp3LampAt();return p?[p.x,p.z]:null;}});}catch(e){}
  caught=function(){kp3Caught(KP3.w);};hollowUpdate=function(){H.vis=false;H.state='gone';H.timer=99;return 99;};horrorUpdate=function(){};
  if(typeof st3Prints==='function')st3Prints=()=>[];   // drawn here
  {const _u=update;update=function(dt){kp3Hush();if(KP3.lock>0){for(const q in keys)keys[q]=false;joy.x=joy.y=0;}const r=_u.apply(this,arguments);if(S.mode==='play')try{kp3Tick(dt);}catch(e){if(!KP3.err){KP3.err=1;console.error('keep3',e);}}return r;};}
  {const _g=mindGround;mindGround=function(){_g.apply(this,arguments);if(S.mode==='title')return;if(!S.room){kp3Ground();kp3Shadow();}if(kp3Dew())kp3PrintDraw(kp3Ring(),clamp((11-S.hour)/1.6,0,1));};}
  {const _d=lifeDrawables;lifeDrawables=function(D,t){_d.apply(this,arguments);if(S.mode==='title')return;scare.vis=false;kp3CrowDraw(D);kp3WDraw(D);
      // still lit at first light, and on the afternoon you light it: the house's night picture only comes with the dark
      if(!S.room&&kp3S().lamp.lit&&nightK<.8){const h=HOUSES[0],id=h&&h.e&&h.e.night,m=id&&SPR[id],im=m&&IMG[m.src];if(im)D.push({z:h.e.z+.01,mind:1,draw(){ctx2.globalAlpha=.9*(1-nightK);ctx2.drawImage(im,Math.round(sx(h.e.x)-m.ax),Math.round(sz(h.e.z)-m.ay));ctx2.globalAlpha=1;}});}
      if(S.room==='cabin'){const s=kp3Sill();if(s)D.push({z:s.z+.02,mind:1,draw(){const on=kp3S().lamp.lit,c=kp3TinCv(on),X=Math.round(sx(s.x)),Y=Math.round(sz(s.z))-38;if(on){const g=ctx2.createRadialGradient(X,Y-9,1,X,Y-9,19);g.addColorStop(0,'rgba(255,214,130,.62)');g.addColorStop(.45,'rgba(255,170,80,.3)');g.addColorStop(1,'rgba(255,150,60,0)');ctx2.fillStyle=g;ctx2.fillRect(X-19,Y-28,38,38);}ctx2.drawImage(c,X-5,Y-c.height);}});}};}
  {const _l=lifeLight;lifeLight=function(t,L){_l.apply(this,arguments);if(S.room||S.mode==='title')return;kp3StoneLight(t,L);kp3HuntLight(t,L);const f=kp3Flame(t);if(!f)return;const h=HOUSES[0],w=KP3.win;if(!h||!w)return;const X=sx(h.x)+w.x,Y=sz(h.z)+w.y;if(X<-220||X>VW+220||Y<-160||Y>VH+260)return;
      glowAt(X,Y,30,[255,206,130],.95*L*f);glowAt(X,Y,86,[255,170,84],.42*L*f);const DK=NIGHT.dk||0;nightPool(lctx,X,sz(h.z)+22,3.1*PPM,(.42+.3*DK)*L*f,NIGHT_ICOL,.6);};}
  {const _i=interiorLight;interiorLight=function(L){_i.apply(this,arguments);if(S.room!=='cabin')return;kp3GlowIn(L);const f=kp3Flame(performance.now()/1000),s=kp3Sill();if(!f||!s)return;const X=sx(s.x),Y=sz(s.z)-46;glowAt(X,Y,18,[255,236,180],.95*L*f);glowAt(X,Y+16,130,[255,184,100],.62*L*f);};}
  {const _m=mindScreen;mindScreen=function(){const r=_m.apply(this,arguments);kp3Shade();return r;};}
  {const _a=startAnim;startAnim=function(c){try{if((c==='hoe'||c==='axe'||c==='pick')&&KP3.w&&KP3.w.d<3&&kp3Vis(KP3.w.x,KP3.w.z)&&!KP3.walk){const k=kp3S(),n=!k.seen.swung;k.seen.swung=k.seen.swung||S.day;setTimeout(()=>{A.ok&&A.tone(90,.2,'sine',.12,{});for(let i=0;i<7;i++)parts.push({x:KP3.w?KP3.w.x:P.x,z:KP3.w?KP3.w.z:P.z,y:1.6,vx:(Math.random()-.5)*1.6,vz:.3,vy:1,t:0,life:1,col:'#b8944c',size:2});if(n)kp3Say('It’s like hitting a sack. It doesn’t even turn its head.',3);},420);}}catch(e){}return _a.apply(this,arguments);};}
  {const _w=typeof w52Cam==='function'?w52Cam:null;w52Cam=function(fx,fz){const c=_w&&_w.apply(this,arguments);return c||kp3Cam(fx,fz);};}
  if(typeof tk3Pick==='function'){const _p=tk3Pick;tk3Pick=function(i){try{const c=TK3.pick&&TK3.pick[i];if(c&&!S.room&&S.mode==='play'){const k=kp3S(),t=String(c[0]).replace(/<[^>]*>|[“”"]/g,'').trim();k.said=(k.said||[]).filter(x=>x!==t);if(t.length<44)k.said.push(t);while(k.said.length>14)k.said.shift();}}catch(e){}return _p.apply(this,arguments);};}
  v3On('chapter',d=>{if(d&&d.n)kp3S().ch=d.n;});
  v3On('scene',d=>{if(d&&d.id==='the_will'&&d.phase==='end')kp3Hint('crows');});
  v3On('newgame',()=>{kp3Reset();KP3.h0=null;KP3.day=0;KP3.ring=null;KP3.chipK='';});
  for(const ev of ['pointerdown','pointermove','pointerup','pointercancel'])addEventListener(ev,kp3FacePtr,{capture:true,passive:false});
  addEventListener('contextmenu',e=>{if(cine&&cine.kp3)e.preventDefault();},true);
  addEventListener('keydown',e=>{if(!cine||!cine.kp3)return;if(e.code==='KeyQ'||e.code==='KeyZ'){e.preventDefault();e.stopImmediatePropagation();if(!e.repeat)kp3Lid(0);}else if(e.code==='KeyE'||e.code==='KeyX'){e.preventDefault();e.stopImmediatePropagation();if(!e.repeat)kp3Lid(1);}else if(e.code==='Space'||e.code==='Enter')e.preventDefault();},true);
  {const _s=sleep;sleep=function(){if(S.mode!=='play')return;const k=kp3S(),L=k.lamp,c=kp3Ch(),short=!L.lit||L.oil<kp3ToDawn()-.05;
      if(c>=2&&short&&KP3.asked!==S.day&&S.hour>=12){KP3.asked=S.day;askFirst(L.lit?`There’s only ${Math.max(1,Math.round(L.oil*kp3Slow()))} hours of oil in the window lamp.`:'The lamp in the window is out.','Go to bed','Get up',()=>sleep(),null);return;}
      const seam=kp3Seam()&&L.lit,lv4=c>=3&&!L.lit&&k.miss+1+(c>=4?1:0)>=4;
      if(kp3FaceOk()&&S.room==='cabin'&&(seam||lv4||(L.lit&&short))){const at=seam||!L.lit?25.67:Math.min(25.9,Math.max(KP3_DUSK,S.hour)+L.oil*kp3Slow());S.mode='trans';fade(1);setTimeout(()=>{if(L.lit)v3Tell('lamp',{lit:false,dry:true});L.lit=0;L.oil=0;KP3.dry=S.day;S.hour=Math.max(S.hour,at);S.mode='play';if(!kp3First())kp3Face({why:seam?'seam':'bed'});},1300);return;}
      return _s.apply(this,arguments);};}
  // a night slept through: the lamp burns on without you, and the train goes by (night one's own telling is the story's)
  {const _n=newDay;newDay=function(){const L=kp3S().lamp,h=S.hour,all=kp3Bn()===8,ok=kp3Reckon();if(L.lit&&h>=12){L.oil=Math.max(0,L.oil-(30-Math.max(KP3_DUSK,h))/kp3Slow());if(L.oil<=0)L.lit=0;}
      const a=[...arguments];if(!kp3St()&&/scarecrow|knocked|by the ankle|^$/i.test(a[0]||''))a[0]=`Day ${S.day+1}.`;const r=_n.apply(this,a);KP3.h0=S.hour;KP3.day=S.day;KP3.chipK='';kp3Reset();kp3Hint('whistle');v3Tell('kept',{day:S.day-1,ok,all});kp3Morning(ok);if(kp3S().bdoor===S.day-1)setTimeout(()=>{if(S.mode==='play')kp3BackDoor();},700);return r;};}
  {const _g=loadGame;loadGame=function(){kp3Reset();KP3.h0=null;KP3.day=0;KP3.chipK='';return _g.apply(this,arguments);};}
  v3Part('keep3');window.__kp3={share:kp3ShareAct,touch:kp3Touch,reckon:kp3Reckon,S:kp3S,K:KP3,P:KP3P,lamp:kp3Lamp,face:kp3Face,lid:kp3Lid,level:kp3Level,hunt:kp3Hunt,kept:kp3Kept,near:kp3Near,ch:kp3Ch,at:kp3LampAt,act:kp3LampAct,tick:kp3Tick};}
