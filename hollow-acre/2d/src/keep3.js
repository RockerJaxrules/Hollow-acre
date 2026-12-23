/* ================= the Keeper's chores and the Hollow, behind ?v3=1 (docs/STORY_V2.md §2; docs/V3_BUILD.md). Everything it keeps is in S.v3.keep.
   kp3Lamp()        {lit, oil, full}: the lamp in the farmhouse window; oil and full are hours of light
   kp3Kept(day)     whether it was kept on the night of that day
   kp3Ch()          the chapter it goes by: v3Tell('chapter',{n}) from the story, else worked out from the story's steps and the days since
   kp3LampAt()      where you stand, inside, to reach the lamp
   Notices given: lamp {lit}, hint {id} (facing, turned, crows, whistle, prints: the first evening's small wrong things, once each).
   Rule one, everywhere below: it is never drawn in two places in a row. It moves only while it isn't drawn at all. ================= */
const KP3={h0:null,day:0,face:null,faceT:'',art:new Map(),turnAt:0,chip:null,chipK:'',fl:1,warn:0,crowT:0};
const KP3_FULL=14,KP3_DUSK=18;   // hours a full lamp burns; from dusk to six in the morning is twelve
function kp3S(){const v=v3S();let k=v.keep;if(!k||typeof k!=='object')k=v.keep={v:1};if(!k.lamp)k.lamp={lit:0,oil:KP3_FULL,can:4};if(!k.log)k.log={};if(!k.seen)k.seen={};if(!k.near)k.near=0;return k;}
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
const kp3ToDawn=()=>S.hour<8?0:30-Math.max(KP3_DUSK,S.hour);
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
  if(L.lit){if(L.oil>=need){kp3Say('It’ll burn till morning.',2);return;}const f=kp3Fill();kp3Say(f?'You fill the lamp. '+f:'It won’t last till morning, and there’s no oil in the house.',3,!f);if(!f)SFX.deny&&SFX.deny();return;}
  let f='';if(L.oil<Math.max(.3,need)&&kp3OilHas())f=kp3Fill();
  if(L.oil<.05){kp3Say('The lamp’s dry, and there’s no oil in the house.',3,true);SFX.deny&&SFX.deny();return;}
  kp3SetLit(1);const first=!k.seen.lit;k.seen.lit=k.seen.lit||S.day;
  kp3Say(first?'The lamp in the window. It looks out at the hill.':L.oil<need?`Lit. There’s only ${Math.max(1,Math.round(L.oil))} hours in it.`:f?'Lit, and full. '+f:'The lamp’s lit.',3);
  try{if(S.mode==='play')saveGame(true);}catch(e){}}
const kp3LampWants=()=>{const L=kp3S().lamp;return !L.lit?S.hour>=15||!!(kp3St()&&!st3Done('home')):L.oil<Math.min(KP3_FULL-1,kp3ToDawn())&&kp3OilHas()>0;};
// it burns by the clock, and gutters before it dies, so you can see it coming from the yard
function kp3Burn(dh){const L=kp3S().lamp;if(!L.lit)return;if(S.hour>=KP3_DUSK||S.hour<6)L.oil=Math.max(0,L.oil-dh);
  if(S.hour>=8&&S.hour<9&&KP3.h0<8){kp3SetLit(0,true);if(S.room==='cabin')kp3Say('You turn the lamp down. Full daylight now.',2.2);return;}
  if(L.oil<=1&&KP3.warn<1&&S.hour>=KP3_DUSK){KP3.warn=1;SFX.sputter&&SFX.sputter();kp3Say(S.room==='cabin'?'The window lamp is guttering.':'Back at the house, the light in the window is guttering.',3,true);}
  if(L.oil<=0){L.lit=0;KP3.chipK='';SFX.sputter&&SFX.sputter();v3Tell('lamp',{lit:false,dry:true});kp3Say(S.room==='cabin'?'The lamp in the window goes out.':'The light in the farmhouse window goes out.',3.4,true);}}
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
function kp3CrowCv(v){const key='crow'+v;if(KP3.art.has(key))return KP3.art.get(key);const sc=IMG[SPR.scarecrow&&SPR.scarecrow.src],ho=IMG[SPR.hollow&&SPR.hollow.src];if(!sc||!ho||!sc.width||!ho.width)return null;
  const c=document.createElement('canvas');c.width=96;c.height=176;const g=c.getContext('2d',{willReadFrequently:true});g.imageSmoothingEnabled=false;
  if(v==='S')g.drawImage(sc,0,0,96,176,0,0,96,176);else if(v==='N')g.drawImage(sc,0,176,96,176,0,0,96,176);
  else{const N=v[0]==='N',E=v[1]==='E';g.drawImage(sc,45,352+45,6,13,45,45,6,13);g.drawImage(sc,0,(N?176:0)+57,96,119,0,57,96,119);   // the body and its pole, without the head
    g.drawImage(ho,0,(E?7:5)*176+10,96,36,E?-4:4,10,96,36);const d=g.getImageData(0,8,96,40),a=d.data;for(let i=0;i<a.length;i+=4)if(a[i+3]&&kp3Glow(a[i],a[i+1],a[i+2])){const lo=a[i+2]<70;a[i]=lo?44:20;a[i+1]=lo?16:9;a[i+2]=lo?30:20;}g.putImageData(d,0,8);}
  KP3.art.set(key,c);return c;}
// which way it stands: at the lane in the morning; round with its back to you once Caitlyn's truck has been; after the will its head is at your window
function kp3FaceWant(){const st=kp3St(),p=KP3.at||KP3P.post(),w=KP3P.win(),k=kp3S();const house=()=>Math.abs(p.x-w.x)<1.4?'N':(p.x>w.x?'NW':'NE');
  if(k.near>0)return house();if(st&&kp3Ch()===1)return st.f&&(st.f.will||st3Done('will'))?house():st3Done('home')?'N':'S';if(!st&&S.day===1)return S.hour>=18.5?house():'S';
  return k.log[S.day-1]===0||S.day===2?house():'S';}
const kp3Shown=p=>S.mode==='play'&&!S.room&&!S.paused&&onScreen(p.x,p.z-2.4,64);
function kp3Crow(){const p=KP3P.post();if(!KP3.at)KP3.at={x:p.x,z:p.z};
  scare.vis=false;const want=kp3FaceWant();const seen=kp3Shown(KP3.at);
  if(KP3.face===null||(want!==KP3.face&&!seen))KP3.face=want;   // never while it's on the screen
  if(seen&&Math.hypot(P.x-KP3.at.x,P.z-KP3.at.z)<13)kp3Hint(KP3.face==='S'?'facing':'turned');}
function kp3CrowDraw(D){const p=KP3.at;if(!p||KP3.gone||S.room||!onScreen(p.x,p.z-2.4,80))return;const c=kp3CrowCv(KP3.face||'S');if(!c)return;
  D.push({z:p.z,mind:1,draw(){const X=Math.round(sx(p.x)),Y=Math.round(sz(p.z));shadow(X,Y,8);ctx2.drawImage(c,X-48,Y-171);
    // crows on the bar, while it's a thing they'll sit on. Come close and they all look at you, at once
    if(kp3Crows()){const near=Math.hypot(P.x-p.x,P.z-p.z)<4.4,t=performance.now()/1000;for(const [i,dx,h] of [[0,-31,93],[1,25,93],[2,-1,149]]){const pose=near?'look':Math.sin(t*1.1+i*2.4)>.9?'peck':'perch',dir=near?(P.x+.01>=p.x+dx/PPM?1:-1):i===1?-1:1;crwDraw(X+dx,Y-(KP3.face==='N'&&i===2?6:0),pose,dir,h,1,false);}}}});}
function kp3Crows(){const st=kp3St(),k=kp3S();if(S.hour<6.4||S.hour>=19||k.near>0)return false;if(kp3Ch()===1)return st?!(st.f&&st.f.will)||S.day>1:S.day>1||S.hour<18.5;return k.log[S.day-1]!==0;}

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

// ================= the small lamp on the HUD: lit or not, and how much of the night is in it
function kp3Chip(){const hud=$('hud'),ck=$('clock');if(!hud||!ck)return;let e=KP3.chip;if(!e){e=KP3.chip=document.createElement('button');e.type='button';e.id='cLamp';e.title='The lamp in the window';e.setAttribute('aria-label','The lamp in the window');e.innerHTML='<canvas width="11" height="14"></canvas><i><b></b></i>';
    const st=document.createElement('style');st.textContent='#cLamp{position:fixed;display:none;gap:7px;align-items:center;padding:5px 8px;border:0;margin:0;background:#2a1a0e;box-shadow:0 0 0 2px #1a0e06,0 0 0 4px #b8762c;cursor:pointer;pointer-events:auto;z-index:20}#cLamp canvas{width:22px;height:28px;image-rendering:pixelated;flex:none}#cLamp i{display:block;width:6px;height:26px;background:#120c08;box-shadow:0 0 0 1px #5a4026;position:relative;overflow:hidden}#cLamp b{position:absolute;left:0;right:0;bottom:0;background:#e0a040}#cLamp.out b{background:#6a5640}#cLamp.low b{background:#c8402a}#cLamp.low canvas{animation:kp3b .9s steps(2) infinite}@keyframes kp3b{50%{opacity:.4}}';document.head.appendChild(st);
    e.addEventListener('click',ev=>{ev.stopPropagation();const L=kp3S().lamp;kp3Say(L.lit?(L.oil>=kp3ToDawn()?'The window lamp’s lit. There’s oil in it to see the morning.':`The window lamp’s lit. About ${Math.max(1,Math.round(L.oil))} hours of oil left in it.`):'The window lamp’s out.',2.6);e.blur();});hud.appendChild(e);}
  const L=kp3S().lamp,known=!!kp3S().seen.lit,r=ck.getBoundingClientRect(),low=L.lit&&S.hour>=KP3_DUSK&&L.oil<kp3ToDawn()-.05,k=[known,L.lit,Math.ceil(L.oil/KP3_FULL*18),low,Math.round(r.left),Math.round(r.bottom)].join();if(k===KP3.chipK||!r.width)return;KP3.chipK=k;
  e.style.display=known?'flex':'none';e.style.left=Math.round(r.left)+4+'px';e.style.top=Math.round(r.bottom)+9+'px';e.classList.toggle('out',!L.lit);e.classList.toggle('low',!!low);const c=e.firstChild,g=c.getContext('2d');g.clearRect(0,0,11,14);g.drawImage(kp3TinCv(L.lit),0,0);e.querySelector('b').style.height=Math.round(clamp(L.oil/KP3_FULL,0,1)*100)+'%';}

// ================= today's random scares are quiet: in the rebuild it is one creature, with rules, and every scare comes from it
function kp3Hush(){H.vis=false;H.state='gone';H.timer=99;for(const k in M.cd)if(M.cd[k]<60)M.cd[k]=99;M.figs.length=0;M.dop=null;M.rush=null;M.watcher=null;if(M.v<6)M.v=6;S.storm=false;peekCD=99;sputCD=99;
  const n=S.night||(S.night={});n.phone=2;n.horn=1;n.turn=1;n.crawl=1;phone.ring=false;ruth.vis=false;ruth.on=false;ruth.done=true;const R=roomOf();if(R)R.knockT=1e6;
  for(const h of HOUSES){h.faceDone=S.day;h.faceT=0;}}

// every step of play
function kp3Tick(dt){const k=kp3S();
  if(KP3.day!==S.day){KP3.day=S.day;KP3.h0=S.hour;}
  let dh=S.hour-(KP3.h0==null?S.hour:KP3.h0);if(dh>0&&dh<3)kp3Burn(dh);
  // two in the morning, if you're up to hear it
  if(KP3.h0<25.86&&S.hour>=25.86){kp3Whistle();kp3Hint('whistle');}
  KP3.h0=S.hour;kp3House();kp3Crow();
  if(kp3Dew()&&Math.hypot(P.x-KP3P.under().x,P.z-KP3P.under().z)<3)kp3Hint('prints');
  if((KP3.chT=(KP3.chT||0)-dt)<=0){KP3.chT=.3;kp3Chip();}}

function kp3Use(o){const g=o.at;delete o.at;o.v3=1;o.dyn=true;o.ok=o.ok||(()=>true);Object.defineProperties(o,{x:{get(){const p=g();return p?p.x:1e6;}},z:{get(){const p=g();return p?p.z:1e6;}}});interact.unshift(o);}

if(V3.on){
  // the lamp: from the floor by the bed. When it wants you, it is the first thing your hand goes to
  kp3Use({r:1.25,on:()=>S.room==='cabin'&&!(kp3St()&&!st3Done('home')&&!(kp3St().f||{}).stove),
    at(){const p=kp3LampAt();if(!p)return null;return kp3LampWants()&&Math.hypot(P.x-p.x,P.z-p.z)<1.2?{x:P.x+P.fx*.1,z:P.z+P.fz*.1}:p;},
    label:()=>{const L=kp3S().lamp;return !L.lit?'Light the lamp':kp3LampWants()?'Fill the lamp':'The lamp';},act:kp3LampAct});
  // the story's marker for the lamp means the inside of that window
  try{const m=PLACE_MARKS.farmhouse||(PLACE_MARKS.farmhouse={});Object.defineProperty(m,'lamp',{configurable:true,enumerable:true,get(){const p=kp3LampAt();return p?[p.x,p.z]:null;}});}catch(e){}
  hollowUpdate=function(){H.vis=false;H.state='gone';H.timer=99;return 99;};horrorUpdate=function(){};
  if(typeof st3Prints==='function')st3Prints=()=>[];   // drawn here
  {const _u=update;update=function(dt){kp3Hush();const r=_u.apply(this,arguments);if(S.mode==='play')try{kp3Tick(dt);}catch(e){if(!KP3.err){KP3.err=1;console.error('keep3',e);}}return r;};}
  {const _g=mindGround;mindGround=function(){_g.apply(this,arguments);if(kp3Dew())kp3PrintDraw(kp3Ring(),clamp((11-S.hour)/1.6,0,1));};}
  {const _d=lifeDrawables;lifeDrawables=function(D,t){_d.apply(this,arguments);if(S.mode==='title')return;scare.vis=false;kp3CrowDraw(D);
      // still lit at first light, and on the afternoon you light it: the house's night picture only comes with the dark
      if(!S.room&&kp3S().lamp.lit&&nightK<.8){const h=HOUSES[0],id=h&&h.e&&h.e.night,m=id&&SPR[id],im=m&&IMG[m.src];if(im)D.push({z:h.e.z+.01,mind:1,draw(){ctx2.globalAlpha=.9*(1-nightK);ctx2.drawImage(im,Math.round(sx(h.e.x)-m.ax),Math.round(sz(h.e.z)-m.ay));ctx2.globalAlpha=1;}});}
      if(S.room==='cabin'){const s=kp3Sill();if(s)D.push({z:s.z+.02,mind:1,draw(){const on=kp3S().lamp.lit,c=kp3TinCv(on),X=Math.round(sx(s.x)),Y=Math.round(sz(s.z))-38;if(on){const g=ctx2.createRadialGradient(X,Y-9,1,X,Y-9,19);g.addColorStop(0,'rgba(255,214,130,.62)');g.addColorStop(.45,'rgba(255,170,80,.3)');g.addColorStop(1,'rgba(255,150,60,0)');ctx2.fillStyle=g;ctx2.fillRect(X-19,Y-28,38,38);}ctx2.drawImage(c,X-5,Y-c.height);}});}};}
  {const _l=lifeLight;lifeLight=function(t,L){_l.apply(this,arguments);if(S.room||S.mode==='title')return;const f=kp3Flame(t);if(!f)return;const h=HOUSES[0],w=KP3.win;if(!h||!w)return;const X=sx(h.x)+w.x,Y=sz(h.z)+w.y;if(X<-220||X>VW+220||Y<-160||Y>VH+260)return;
      glowAt(X,Y,30,[255,206,130],.95*L*f);glowAt(X,Y,86,[255,170,84],.42*L*f);const DK=NIGHT.dk||0;nightPool(lctx,X,sz(h.z)+22,3.1*PPM,(.42+.3*DK)*L*f,NIGHT_ICOL,.6);};}
  {const _i=interiorLight;interiorLight=function(L){_i.apply(this,arguments);if(S.room!=='cabin')return;const f=kp3Flame(performance.now()/1000),s=kp3Sill();if(!f||!s)return;const X=sx(s.x),Y=sz(s.z)-46;glowAt(X,Y,18,[255,236,180],.95*L*f);glowAt(X,Y+16,130,[255,184,100],.62*L*f);};}
  v3On('chapter',d=>{if(d&&d.n)kp3S().ch=d.n;});
  v3On('scene',d=>{if(d&&d.id==='the_will'&&d.phase==='end')kp3Hint('crows');});
  v3On('newgame',()=>{KP3.at=null;KP3.face=null;KP3.h0=null;KP3.day=0;KP3.ring=null;KP3.chipK='';});
  // a night slept through: the lamp burns on without you, and the train goes by (night one's own telling is the story's)
  {const _n=newDay;newDay=function(){const L=kp3S().lamp,h=S.hour;if(L.lit&&h>=12){L.oil=Math.max(0,L.oil-(30-Math.max(KP3_DUSK,h)));if(L.oil<=0)L.lit=0;}
      const a=[...arguments];if(!kp3St()&&/scarecrow|knocked|by the ankle|^$/i.test(a[0]||''))a[0]=`Day ${S.day+1}.`;const r=_n.apply(this,a);KP3.h0=S.hour;KP3.day=S.day;KP3.chipK='';KP3.face=null;kp3Hint('whistle');return r;};}
  {const _g=loadGame;loadGame=function(){KP3.at=null;KP3.face=null;KP3.h0=null;KP3.day=0;KP3.chipK='';return _g.apply(this,arguments);};}
  v3Part('keep3');window.__kp3={S:kp3S,K:KP3,P:KP3P,lamp:kp3Lamp,kept:kp3Kept,ch:kp3Ch,at:kp3LampAt,act:kp3LampAct,tick:kp3Tick};}
