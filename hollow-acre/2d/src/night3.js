/* ================= the rebuild (?v3=1): the house at night, and what you make for it (docs/SYSTEMS_V2.md §6). None of it fights the
   Hollow: it changes what it can see and what you can. Kept in v3S().house; the lamps themselves are things (store3.js).
   nt3Lit(x,z)     a lit lamp post or the farmhouse lamp reaches here: it won't come in
   nt3Shut()       the lamp window's shutters are closed: nothing at the glass; but nobody's watching it, so by morning it's a step closer
   nt3Drawn()      the lamp window's curtains are drawn: it can't see in, and light still shows out
   nt3Bare(room)   a mirror hangs uncovered in there after dark
   nt3Rate(room)   the Home rating {light 0-2, warm 0-1, lived 0-2, n 0-5}
   Notices: house {k:'shut'|'open'|'cover'|'bell'..}, ring {k:'bell'|'chimes',x,z}, mirror {} (it was in the glass), rested {day}.
   What the Keeper's part does with them today is hung on it from here (kp3Face, kp3Walls, kp3House: the end of this file). ================= */
const NT3={t:0,ring:{},scare:0,look:0,rate:0,rm:'',night:0,win:{}};
const NT3_K='#1c1008',NT3_A='#8a5a30',NT3_B='#b8824a',NT3_C='#5a3618';
const NT3_R=3.4;   // how far a lamp post's ring reaches
function nt3S(){const V=v3S();if(!V.house||typeof V.house!=='object')V.house={};const s=V.house;for(const k of ['win','mir'])if(!s[k]||typeof s[k]!=='object')s[k]={};return s;}
const nt3Now=()=>S.day*24+S.hour;
const nt3Dark=()=>S.hour>=18||S.hour<6;
// hours of dark between two moments: lamps only burn after dusk
function nt3DarkH(a,b){let n=0;for(let d=Math.floor(a/24)-1;d<=Math.floor(b/24)+1;d++)n+=Math.max(0,Math.min(b,d*24+30)-Math.max(a,d*24+18));return n;}
const nt3Home=k=>String(k||'').startsWith('cabin');
const nt3Lv=()=>typeof kp3Level==='function'?kp3Level():0;   // how bad a night it is, by the Keeper's part
// ---------------------------------------------------------------- the lamps: {lit, oil (hours of dark left)}
const nt3Lamp=T=>STO3_DEF[T.k]&&STO3_DEF[T.k].burn;
const nt3Oil=key=>inv(key)+sto3Count(key);
function nt3Take(key){if(inv(key)>0){takeInv(key,1);return true;}return sto3Take(key,1)>0;}
function nt3Glow(T){const M=STO3.made.get(T.id),d=STO3_DEF[T.k];if(!M)return;M.o.night=T.lit?d.nspr:null;if(d.ring){const i=lamps.findIndex(l=>l.n3===T.id);if(T.lit&&i<0)lamps.push({e:M.o,x:T.x,z:T.z,dead:false,ph:T.id*1.7,n3:T.id});else if(!T.lit&&i>=0)lamps.splice(i,1);if(typeof KP3!=='undefined')KP3.wl=null;}}
const nt3Nights=h=>{const n=Math.round(h/12);return n<=1?'one night':n===2?'two nights':n+' nights';};
function nt3Use(T){const d=STO3_DEF[T.k];if(T.lit){if(T.oil<d.burn*.5&&nt3Oil(d.fuel)&&nt3Dark()){nt3Take(d.fuel);T.oil=Math.min(d.burn*1.5,T.oil+d.burn);SFX.refill();toast(`Topped up. ${nt3Nights(T.oil)[0].toUpperCase()+nt3Nights(T.oil).slice(1)}.`,1.6);return;}T.lit=0;SFX.sputter&&SFX.sputter();nt3Glow(T);v3Tell('house',{k:'out',id:T.k});return;}
  let f='';if(T.oil<.6){if(!nt3Take(d.fuel)){toast(d.fuel==='candle'?'It wants a new candle. The lamp bench makes them.':'It’s dry, and you’ve no lamp oil. Press some at the lamp bench, or ask at Coyle’s.',2.6);SFX.deny();return;}T.oil=d.burn;f=`Filled and lit: ${nt3Nights(d.burn)}.`;SFX.refill();}
  T.lit=1;SFX.ignite&&SFX.ignite();nt3Glow(T);if(f)toast(f,1.8);const M=STO3.made.get(T.id);burst(T.x,T.z-.1,6,'#ffd27a',.6,.5,1);v3Tell('house',{k:'lit',id:T.k});}
const nt3Label=T=>!T.lit?(T.oil<.6?(STO3_DEF[T.k].fuel==='candle'?'New candle':'Fill the lamp'):'Light it'):nt3Dark()&&T.oil<STO3_DEF[T.k].burn*.5&&nt3Oil(STO3_DEF[T.k].fuel)?'Top it up':'Put it out';
function nt3Lit(x,z){for(const T of sto3Things())if(T.lit&&STO3_DEF[T.k]&&STO3_DEF[T.k].ring&&Math.hypot(T.x-x,T.z-z)<NT3_R)return true;
  if(typeof kp3Lamp==='function'&&kp3Lamp().lit&&!nt3Shut()){const u=KP3P.under();return Math.hypot(u.x-x,u.z+.6-z)<4.6;}return false;}
// ---------------------------------------------------------------- the windows of a room: the shutters and curtains on them. win['cabin:0']={s:1,c:1}, shut and drawn are the whole room's
function nt3Wins(k){const R=ROOMS[k];if(!R||!nt3Home(k))return [];const m=SPR[R.baseShell||R.shell||('room_'+k)]||SPR[R.shell]||{};return ((m.room&&m.room.windows)||[]).map(w=>w[0]).sort((a,b)=>a-b);}
const nt3W=(k,i)=>nt3S().win[k+':'+i]||{};
const nt3Has=(k,f)=>nt3Wins(k).some((x,i)=>nt3W(k,i)[f]);
const nt3Shut=()=>V3.on&&!!nt3S().shut&&!!nt3W('cabin',0).s;
const nt3Drawn=()=>V3.on&&!!nt3S().drawn&&!!nt3W('cabin',0).c;
const nt3Mirror=k=>OBJ.find(o=>o.spr==='in_mirror'&&o.room===k&&!o.hide);
const nt3Bare=k=>nt3Dark()&&nt3Home(k)&&!!nt3Mirror(k)&&!(nt3S().mir[k]&&nt3S().mir[k].on);
// the next bare window takes the pair you're carrying: the lamp window first
function nt3Hang(f){const k=S.room,id=f==='s'?'shutters':'curtains',i=nt3Wins(k).findIndex((x,j)=>!nt3W(k,j)[f]);if(i<0||!sto3S().bag[id])return;const w=nt3S().win[k+':'+i]||(nt3S().win[k+':'+i]={});sto3Out('N:'+id,1);w[f]=1;
  SFX.thud&&SFX.thud(0,.4);if(f==='s')setTimeout(()=>SFX.thud&&SFX.thud(0,.35),180);const R=ROOMS[k];burst(R.ox+nt3Wins(k)[i],R.oz+.2,10,f==='s'?'#c8a070':'#d8c8a8',1,.6,2);syncSlots();renderHotbar();v3Tell('house',{k:'hang',id});toast(f==='s'?'Shutters up. Close them and nothing can look in. You can’t look out, either.':'Curtains up. Drawn, they keep its eyes out, and the lamp still shows.',3);}
function nt3Close(on){const s=nt3S(),k=S.room;if(nt3Has(k,'s')||!on)s.shut=on?1:0;if(nt3Has(k,'c')||!on)s.drawn=on?1:0;NT3.win.t=performance.now();const sh=nt3Has(k,'s');
  if(sh)[0,140,300].slice(0,nt3Wins(k).filter((x,i)=>nt3W(k,i).s).length+1).forEach(d=>setTimeout(()=>SFX.thud&&SFX.thud(0,.3),d));else SFX.page&&SFX.page();if(typeof KP3!=='undefined')KP3.wl=null;v3Tell('house',{k:on?'shut':'open'});
  if(on&&sh&&!s.told){s.told=1;toast('The shutters are barred. It’s very quiet in here, and you’ve no idea what’s outside.',3.2);}}
// ---------------------------------------------------------------- the Home rating of a room
function nt3Rate(k){const R=ROOMS[k];if(!V3.on||!R||!nt3Home(k))return {light:0,warm:0,lived:0,n:0};let l=0;for(const T of sto3Things())if(T.room===k&&T.lit&&nt3Lamp(T))l++;if(k==='cabin'&&typeof kp3Lamp==='function'&&kp3Lamp().lit)l++;
  const have=OBJ.filter(o=>o.room===k&&!o.hide).map(o=>o.spr),any=re=>have.some(s=>re.test(s))?1:0;const warm=(nt3S().fire||0)>nt3Now()&&any(/stove|hearth/)?1:0;
  const lived=any(/bed|chair|rock|settee|sofa/)+any(/table|desk/)+any(/rug/)+any(/clock|picture|frame|shelf|bookcase|mirror|quilt/)+(nt3Has(k,'c')?1:0);
  const o={light:Math.min(2,l),warm,lived:lived>=4?2:lived>=2?1:0};o.n=o.light+o.warm+o.lived;return o;}

if(V3.on){
// ---------------------------------------------------------------- pictures drawn here: stand-ins until the art comes
const spr=(id,w,h,draw)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');draw((x,y,a,b,col)=>{g.fillStyle=col;g.fillRect(x,y,a,b);});IMG['mem:'+id]=c;SPR[id]={src:'mem:'+id,fw:w,fh:h,ax:w/2|0,ay:h-2,foot:[0,0,0,0]};};
spr('n3_rattle',26,46,p=>{p(11,8,4,37,NT3_K);p(12,8,2,36,NT3_A);p(12,8,1,36,NT3_B);p(3,9,20,3,NT3_K);p(4,10,18,1,NT3_B);for(const [x,y,s] of [[1,14,9],[16,15,9]]){p(x+4,11,1,4,'#c8b48c');p(x+1,y,s-2,s,NT3_K);p(x,y+1,s,s-2,NT3_K);p(x+1,y+1,s-2,s-2,'#8e98a2');p(x+1,y+1,s-2,2,'#d4dce2');p(x+3,y+4,2,2,'#5a626c');}p(9,43,8,2,NT3_K);});
spr('n3_chimes',26,54,p=>{p(4,4,3,49,NT3_K);p(5,4,1,48,NT3_B);p(4,4,18,3,NT3_K);p(5,5,16,1,NT3_B);for(const [x,l] of [[9,18],[13,23],[17,15]]){p(x,7,1,4,'#c8b48c');p(x-1,11,3,l,NT3_K);p(x,11,1,l,'#e0a45a');p(x-1,12,1,l-2,'#9a6230');}p(2,51,7,2,NT3_K);});
const ico=(k,f)=>typeof cicoMake==='function'&&cicoMake(k,f);
ico('shut3',p=>{for(const x of [4,17]){p(x,5,11,22,NT3_A);p(x,5,11,2,NT3_B);p(x,5,1,22,NT3_B);for(let i=0;i<6;i++)p(x+2,9+i*3,7,1,NT3_C);p(x+10,5,1,22,NT3_C);p(x+(x===4?9:0),14,2,3,'#c8a04a');}});
ico('curt3',p=>{p(3,4,26,2,'#c8a04a');for(const x of [5,18]){p(x,6,9,21,'#8e3f36');for(let i=0;i<3;i++){p(x+1+i*3,6,1,21,'#b85a4c');p(x+2+i*3,7,1,20,'#6a2a26');}}p(5,27,9,1,'#d8b46a');p(18,27,9,1,'#d8b46a');});
ico('mcloth3',p=>{p(8,4,16,3,NT3_A);p(8,4,16,1,NT3_B);p(7,7,18,19,'#cfc4ac');p(7,7,18,2,'#efe6d2');for(const x of [10,14,19,22])p(x,9,1,17,'#a89c82');p(7,26,5,2,'#cfc4ac');p(15,26,6,2,'#cfc4ac');});
ico('dbell3',p=>{p(15,3,3,4,'#7a8490');p(12,8,9,3,'#e0b04a');p(10,11,13,9,'#c8902e');p(10,11,4,9,'#f0cc6a');p(8,20,17,3,'#8a5a1a');p(8,20,17,1,'#f0cc6a');p(15,23,3,3,'#3a2a1a');});
const oil='lamp_oil',lampdef=(o)=>Object.assign({fuel:oil,burn:12,use:nt3Use,label:nt3Label,init(T){T.oil=0;T.lit=0;},made(T){nt3Glow(T);},gone(T){const i=lamps.findIndex(l=>l.n3===T.id);if(i>=0)lamps.splice(i,1);},lift(T){T.lit=0;if(T.oil>=nt3Lamp(T)*.75)sto3Give('I:'+STO3_DEF[T.k].fuel,1);}},o);
Object.assign(STO3_DEF,{
  oillamp:lampdef({name:'Oil lamp',spr:'in_oillamp',nspr:'in_oillamp_n',fp:[.5,.3],at:'in',gl:[34,125],desc:'Lights a room. A jar of oil lasts it one night.'}),
  walllamp:lampdef({name:'Wall lamp',spr:'in_walllantern',nspr:'in_walllantern_n',fp:[.5,.3],at:'in',wall:true,gl:[18,110],desc:'Hangs on the back wall. A jar of oil lasts it one night.'}),
  candles3:lampdef({name:'Candelabra',spr:'in_candles',nspr:'in_candles_n',fp:[.6,.3],at:'in',fuel:'candle',burn:24,gl:[38,115],desc:'Three branches. A fresh candle burns two nights.'}),
  post:lampdef({name:'Lamp post',spr:'lamp',nspr:'lamp_n',fp:[.35,.25],at:'out',burn:84,ring:1,desc:'A ring of light outdoors that it won’t cross. Fill it once a week.'}),
  rattle:{name:'Crow rattle',spr:'n3_rattle',fp:[.4,.25],at:'out',desc:'Tin lids on a stick. Stand it by the crops and the crows stay off.',label:()=>'Pick it up',use:sto3PickUp,made:nt3Crows,gone:nt3Crows},
  chimes:{name:'Fence chimes',spr:'n3_chimes',fp:[.5,.25],at:'out',desc:'They ring when something goes by, wind or no wind. Stand them by a fence.',label:()=>'Pick them up',use:sto3PickUp},
  shutters:{name:'Shutters',spr:'shut3',icon:'shut3',fix:1,at:'in',fp:[1,.3],desc:'A pair, for one window.',hold:'Take them to a window at home.'},
  curtains:{name:'Curtains',spr:'curt3',icon:'curt3',fix:1,at:'in',fp:[1,.3],desc:'A pair, for one window.',hold:'Take them to a window at home.'},
  mcloth:{name:'Mirror cloth',spr:'mcloth3',icon:'mcloth3',fix:1,at:'in',fp:[1,.3],desc:'Grandpa covered every mirror he had.',hold:'Take it to a mirror at home.'},
  dbell:{name:'Door bell',spr:'dbell3',icon:'dbell3',fix:1,at:'out',fp:[1,.3],desc:'It rings when something touches the door.',hold:'Take it to your front door.'}});
}
function nt3Crows(){setTimeout(()=>{S.charm=sto3Things().filter(T=>T.k==='rattle').length;},0);}
if(V3.on){
// ---------------------------------------------------------------- the recipes, at the benches of the people who'd know
const wk=(...s)=>['workshop',...s],fg=(...s)=>['forge',{k:'bellows',t:'Heat the metal',band:[.62,.85]},...s],oak=()=>({wood:CA_P.oak});
bn3New('b_farm3',{k:'rattle',name:'Crow rattle',item:'crow_rattle',desc:STO3_DEF.rattle.desc,icon:'n3_rattle',n:{'I:plank':2,'I:nails':4},out:['N:rattle',1],h:1,mg:wk({k:'hammer',t:'Nail the lids on loose',n:4})});
bn3New('b_forge',{k:'oillamp',name:'Oil lamp',desc:STO3_DEF.oillamp.desc,icon:'in_oillamp',n:{'I:copper_bar':1,'I:nails':4},out:['N:oillamp',1],h:2,mg:fg({k:'hammer',t:'Rivet the body',n:4,look:'rivet',metal:'brass'})});
bn3New('b_forge',{k:'walllamp',name:'Wall lamp',desc:STO3_DEF.walllamp.desc,icon:'in_walllantern',n:{'I:copper_bar':1,'I:plank':1},out:['N:walllamp',1],h:2,mg:fg({k:'hammer',t:'Fix the bracket',n:3,look:'rivet',metal:'iron'})});
bn3New('b_forge',{k:'post',name:'Lamp post',item:'lamp_post',desc:STO3_DEF.post.desc,icon:'lamp',n:{'I:plank':6,'I:iron_bar':2,'I:lamp_oil':1},out:['N:post',1],h:4,mg:fg({k:'level',t:'Set the post plumb',look:'post'})});
bn3New('b_forge',{k:'dbell',name:'Door bell',item:'door_bell',desc:STO3_DEF.dbell.desc,icon:'dbell3',n:{'I:copper_bar':2},out:['N:dbell',1],h:2,mg:fg({k:'hammer',t:'Beat out the bell',n:5,look:'rivet',metal:'brass'})});
bn3New('b_forge',{k:'chimes',name:'Fence chimes',item:'fence_chimes',desc:STO3_DEF.chimes.desc,icon:'n3_chimes',n:{'I:copper_bar':1,'I:plank':2,'I:fiber':3},out:['N:chimes',1],h:2,mg:fg({k:'knot',t:'Tie the pipes on'})});
bn3New('b_lamp',{k:'candles3',name:'Candelabra',desc:STO3_DEF.candles3.desc,icon:'in_candles',n:{'I:iron_bar':1,'I:candle':1},out:['N:candles3',1],h:2,mg:['kitchen',{k:'light',t:'Light the wick',look:'lamp'}]});
bn3New('b_carp',{k:'shutters',name:'Shutters',item:'shutters',desc:'One pair, for one window. Closed, nothing can look in.',icon:'shut3',n:{'I:plank':4,'I:nails':8},out:['N:shutters',1],h:3,mg:wk(Object.assign({k:'saw',t:'Cut the boards',n:5},oak()),{k:'hammer',t:'Hang the hinges',n:4})});
bn3New('b_sew',{k:'curtains',name:'Curtains',item:'curtains',desc:'One pair, for one window. It can’t see in; the lamp still shows.',icon:'curt3',n:{'I:cloth':2},out:['N:curtains',1],h:2,mg:['sewing',{k:'sew',t:'Hem them',n:10}]});
bn3New('b_sew',{k:'mcloth',name:'Mirror cloth',item:'mirror_cloth',desc:'“A mirror’s only a window with no shutters.”',icon:'mcloth3',n:{'I:cloth':1},out:['N:mcloth',1],h:1,mg:['sewing',{k:'sew',t:'Hem it all round',n:8}]});
bn3New('b_fire',{k:'stoke',name:'Bank up the stove',desc:'Warm till morning. The house counts it.',icon:'coal',n:{'I:wood':2},hand:1,one:()=>(nt3S().fire||0)>nt3Now()+2&&'It’s burning well',fx(){nt3S().fire=nt3Now()+Math.max(6,30-(S.hour<6?S.hour+24:S.hour));BN3.extra='It’ll last till morning.';},mg:['kitchen',{k:'light',t:'Get it to catch',look:'lamp'}]});
for(const v of ['b_farm3','b_fire']){vendors[v]={name:'',sub:'',rows:()=>BN3.R[v].map(d=>bn3Row(v,d))};CRAFT_VENDORS.add(v);}
BN3_B.farm.tabs[0][1].push('b_farm3');BN3_OF.b_farm3='farm';BN3_B.stove.tabs.push(['Fire',['b_fire']]);BN3_OF.b_fire='stove';
{const _f=vendors.b_furn.rows;vendors.b_furn.rows=()=>_f().filter(r=>r.k!=='lamp'&&r.k!=='candles');}
v3On('craft',e=>{if(e&&e.v==='cook')nt3S().fire=Math.max(nt3S().fire||0,nt3Now()+3);});
// ---------------------------------------------------------------- doing things at home: windows, mirrors, the door. (The keeper's lamp comes first: these wait until it's lit)
const use=o=>{const g=o.at;delete o.at;o.v3=1;o.dyn=true;o.ok=o.ok||(()=>true);let c=null,f=-1;const at=()=>{const n=performance.now();if(n-f>60){f=n;c=g();}return c;};Object.defineProperties(o,{x:{get(){const p=at();return p?p.x:1e6;}},z:{get(){const p=at();return p?p.z:1e6;}}});interact.unshift(o);};
const here=()=>({x:P.x+P.fx*.1,z:P.z+P.fz*.1}),bag=k=>sto3S().bag[k]>0;
// near a window: how close you have to be, given the bed and the stove stand in front of them
const winNear=k=>{const R=ROOMS[k];return P.z-R.oz<2.3&&nt3Wins(k).some(x=>Math.abs(P.x-R.ox-x)<1.3);};
const lampWaits=()=>S.room==='cabin'&&typeof kp3LampWants==='function'&&kp3LampWants();
const mirAt=k=>{const m=nt3Home(k)?nt3Mirror(k):null;return !!m&&P.z-m.z<2.4&&Math.abs(P.x-m.x)<1.1;};
const winAct=far=>{const k=S.room;if(!nt3Home(k)||PLACE.on||!far&&!winNear(k))return null;for(const [f,id] of [['s','shutters'],['c','curtains']])if(bag(id)&&nt3Wins(k).some((x,i)=>!nt3W(k,i)[f]))return [f==='s'?'Hang the shutters':'Hang the curtains',()=>nt3Hang(f)];if(lampWaits()||!far&&mirAt(k)&&bag('mcloth')&&!nt3S().mir[k])return null;
  const s=nt3S(),sh=nt3Has(k,'s'),cu=nt3Has(k,'c');if(!sh&&!cu)return null;const closed=(!sh||s.shut)&&(!cu||s.drawn);
  if(S.hour>=17||S.hour<5)return closed?null:[sh?'Close the shutters':'Draw the curtains',()=>nt3Close(1)];return (s.shut||s.drawn)?[sh?'Open the shutters':'Open the curtains',()=>nt3Close(0)]:null;};
use({r:.6,on:()=>!!winAct(),at:()=>winAct()?here():null,label:()=>(winAct()||[''])[0],act(){const a=winAct();if(a){startAnim&&startAnim('grab',.35,null,()=>{});a[1]();}}});
const mirAct=far=>{const k=S.room;if(!nt3Home(k)||PLACE.on||lampWaits()||!far&&(!mirAt(k)||winAct()))return null;const s=nt3S().mir[k];if(!s)return bag('mcloth')?['Hang the cloth',()=>{sto3Out('N:mcloth',1);nt3S().mir[k]={on:1};syncSlots();renderHotbar();SFX.page&&SFX.page();v3Tell('house',{k:'cover'});toast('Covered. It’s only a cloth. The room feels better with it.',2.6);}]:null;
  return s.on?(nt3Dark()?null:['Uncover the mirror',()=>{s.on=0;SFX.page&&SFX.page();}]):nt3Dark()?['Cover the mirror',()=>{s.on=1;SFX.page&&SFX.page();v3Tell('house',{k:'cover'});}]:null;};
use({r:.6,on:()=>!!mirAct(),at:()=>mirAct()?here():null,label:()=>(mirAct()||[''])[0],act(){const a=mirAct();if(a)a[1]();}});
use({r:.6,on:()=>!S.room&&!nt3S().bell&&bag('dbell')&&Math.hypot(P.x-doorPos.x,P.z-doorPos.z)<2.2,at:here,label:()=>'Hang the bell',act(){sto3Out('N:dbell',1);nt3S().bell=1;syncSlots();renderHotbar();nt3Bell(1);v3Tell('house',{k:'bell'});toast('It’s up. If anything leans on the door, you’ll hear it.',2.8);}});
// a tap on the window or the mirror itself: you walk up to it and do that
{const _t=tapTarget;tapTarget=function(wx,wz){const k=S.room,R=nt3Home(k)?ROOMS[k]:null;if(R&&!PLACE.on){const m=nt3Mirror(k),w=nt3Wins(k).find(x=>Math.abs(R.ox+x-wx)<.75),up=wz-R.oz;
    const hit=(x,z,a,fn)=>({kind:'item',x,z,r:1.1,reach:2.5,it:{x,z,r:2.2,on:()=>true,label:()=>a[0],ok:()=>true,act(){const b=fn(1);if(b)b[1]();}}});
    if(m&&Math.abs(m.x-wx)<.5&&wz>m.z-1.1&&wz<m.z+.15){const a=mirAct(1);if(a)return hit(m.x,R.oz+.4,a,mirAct);}
    else if(w!=null&&up>-2.75&&up<-.9){const a=winAct(1);if(a)return hit(R.ox+w,R.oz+.4,a,winAct);}}
  return _t.apply(this,arguments);};}
// wall pieces keep off the windows
{const _pv=placeValid;placeValid=function(x,z){const sp=PLACE.spec,r=_pv.apply(this,arguments);if(r||!sp||!sp.n3||!sp.wall||!sp.room)return r;const R=ROOMS[sp.room],m=nt3Mirror(sp.room);if(nt3Wins(sp.room).some(w=>Math.abs(R.ox+w-x)<.85))return 'That’s the window.';if(m&&Math.abs(m.x-x)<.6)return 'The mirror hangs there.';return r;};}
// ---------------------------------------------------------------- the pictures: shutters, curtains, the cloth over the mirror, the bell by the door
{const _d=lifeDrawables;lifeDrawables=function(D,t){_d.apply(this,arguments);if(S.mode==='title')return;const s=nt3S(),k=S.room,R0=(x,y,w,h,c)=>{ctx2.fillStyle=c;ctx2.fillRect(x,y,w,h);};
  if(!k){if(s.bell&&onScreen(doorPos.x,doorPos.z,60))D.push({z:doorPos.z+.02,mind:1,draw(){const X=Math.round(sx(doorPos.x))+15,Y=Math.round(sz(doorPos.z))-42,w=NT3.ring.bell&&performance.now()-NT3.ring.bell<1600?Math.round(Math.sin(performance.now()/60)*2):0;R0(X-1,Y-3,6,2,NT3_K);R0(X+1+w,Y-1,3,2,NT3_K);R0(X+w,Y+1,5,5,NT3_K);R0(X+1+w,Y+1,3,4,'#e0b04a');R0(X+1+w,Y+1,1,4,'#fbe08a');R0(X-1+w,Y+5,7,2,NT3_K);R0(X+w,Y+5,5,1,'#c8902e');}});return;}
  if(!nt3Home(k))return;const R=ROOMS[k],Y=Math.round(sz(R.oz));
  nt3Wins(k).forEach((x,i)=>{const w=nt3W(k,i);if(!w.s&&!w.c)return;D.push({z:R.oz-.5,mind:1,draw(){const X=Math.round(sx(R.ox+x));
    if(w.s){const board=(a,b,fl)=>{R0(a-1,Y-83,b+2,46,NT3_K);R0(a,Y-82,b,44,NT3_A);R0(a,Y-82,b,2,NT3_B);R0(a,Y-82,1,44,NT3_B);R0(a+b-1,Y-82,1,44,NT3_C);for(let q=0;q<9;q++)R0(a+2,Y-77+q*4,Math.max(1,b-4),1,NT3_C);R0(fl?a:a+b-2,Y-62,2,4,'#c8a04a');};if(s.shut){board(X-18,18,0);board(X,18,1);R0(X-14,Y-58,28,4,NT3_K);R0(X-13,Y-57,26,2,NT3_B);}else{board(X-26,7,0);board(X+19,7,1);}}
    if(w.c){const cl=(a,b)=>{R0(a-1,Y-86,b+2,54,NT3_K);R0(a,Y-86,b,53,'#8e3f36');for(let q=1;q<b;q+=4){R0(a+q,Y-85,1,52,'#b85a4c');R0(a+q+2,Y-84,1,51,'#6a2a26');}R0(a,Y-34,b,1,'#d8b46a');};if(s.drawn){cl(X-20,20);cl(X+1,19);}else{cl(X-23,9);cl(X+14,9);R0(X-23,Y-56,9,2,'#d8b46a');R0(X+14,Y-56,9,2,'#d8b46a');}R0(X-27,Y-89,54,3,NT3_K);R0(X-26,Y-88,52,1,'#c8a04a');}}});});
  const m=nt3Mirror(k),c=s.mir[k];if(m&&c)D.push({z:m.z+.02,mind:1,draw(){const X=Math.round(sx(m.x)),Y2=Math.round(sz(m.z))-29;if(c.on){R0(X-13,Y2-2,26,36,NT3_K);R0(X-12,Y2-1,24,34,'#cfc4ac');R0(X-12,Y2-1,24,3,'#efe6d2');for(const q of [-9,-4,1,6,9])R0(X+q,Y2+2,1,31,'#a89c82');R0(X-12,Y2+32,24,1,'#8e8268');}else{R0(X+11,Y2+2,5,28,NT3_K);R0(X+12,Y2+3,3,26,'#cfc4ac');}}});
  // in the glass, when nobody has covered it: a face behind your shoulder, for as long as it takes to be sure
  if(NT3.look>0&&m)D.push({z:m.z+.03,mind:1,draw(){const X=Math.round(sx(m.x)),Y2=Math.round(sz(m.z))-18;ctx2.save();ctx2.globalAlpha=Math.min(1,NT3.look*6);R0(X-7,Y2-6,14,11,'#a8521a');R0(X-5,Y2-8,10,15,'#c86a22');R0(X-1,Y2-10,2,3,'#4a5a24');R0(X-5,Y2-3,3,3,'#ffe08a');R0(X+2,Y2-4,3,3,'#ffe08a');for(let q=0;q<5;q++)R0(X-5+q*2,Y2+2+(q%2),2,2,'#ffc04a');ctx2.restore();}});};}
// ---------------------------------------------------------------- the light they give, indoors
{const _i=interiorLight;interiorLight=function(L){_i.apply(this,arguments);const k=S.room;if(!nt3Home(k))return;const t=performance.now()/1000;for(const T of sto3Things()){const d=STO3_DEF[T.k];if(T.room!==k||!T.lit||!d||!d.gl)continue;const f=.93+.05*Math.sin(t*7+T.id)+.03*Math.sin(t*17+T.id*3),X=sx(T.x),Y=sz(T.z)-d.gl[0];glowAt(X,Y,d.gl[1]*f,[255,190,110],Math.max(.12,.85*L));glowAt(X,Y,16,[255,232,176],Math.max(.2,.9*L));}
  if((nt3S().fire||0)>nt3Now()){const s=OBJ.find(o=>o.room===k&&!o.hide&&/in_stove|in_hearth/.test(o.spr));if(s)glowAt(sx(s.x),sz(s.z)-18,95*(.92+.08*Math.sin(t*9)),[255,140,60],.55*L);}};}
}
// a warning doesn't wait its turn behind "Potatoes planted"
function nt3Say(m,d){toastT=0;toast(m,d,true);}
// ---------------------------------------------------------------- fair warning: the bell and the chimes. Where from, in words, for anyone playing without sound
function nt3Bell(quiet){NT3.ring.bell=performance.now();if(A.tone)for(const [f,v,d,w] of [[1568,.07,1.1,0],[2349,.03,.8,.02],[1568,.05,.9,.22]])A.tone(f,d,'triangle',v,{delay:w});if(!quiet){v3Tell('ring',{k:'bell',x:doorPos.x,z:doorPos.z});nt3Say(S.room?'Your door bell. Nobody knocked.':'Your door bell is ringing.',2.4);}}
function nt3Chime(T){NT3.ring['c'+T.id]=performance.now();if(A.tone)[1175,1480,1319,1760].forEach((f,i)=>A.tone(f,1.3,'sine',.035,{delay:i*.13+Math.random()*.05}));const dx=T.x-P.x,dz=T.z-P.z,w=S.room?'outside':Math.abs(dx)>Math.abs(dz)?(dx>0?'to the east':'to the west'):dz>0?'to the south':'to the north';v3Tell('ring',{k:'chimes',x:T.x,z:T.z});nt3Say(`Chimes, ${w}.`,2.2);}
function nt3Hear(){const W=typeof KP3!=='undefined'?KP3.w:null,n=performance.now(),s=nt3S(),near=typeof kp3S==='function'?kp3S().near||0:0;
  if(W&&s.bell&&Math.hypot(doorPos.x-W.x,doorPos.z-W.z)<3.4){if(n-(NT3.ring.bell||-1e9)>25000)nt3Bell();}
  else if(W)for(const T of sto3Things())if(T.k==='chimes'&&Math.hypot(T.x-W.x,T.z-W.z)<5&&n-(NT3.ring['c'+T.id]||-1e9)>25000)nt3Chime(T);
  if(typeof KP3!=='undefined'&&KP3.hs&&s.bell&&KP3.hs.t>5&&!KP3.hs.bell){KP3.hs.bell=1;nt3Bell();}
  // on a night it's close, once, when you're in: the same warning, whether or not it's going to try the door
  if(near>=2&&S.room&&S.hour>=21&&s.rang!==S.day&&nt3Lv()>0){NT3.at=NT3.at&&NT3.at[0]===S.day?NT3.at:[S.day,21.3+Math.random()*3];if(S.hour>=NT3.at[1]){s.rang=S.day;const c=sto3Things().find(T=>T.k==='chimes');if(near>=3&&s.bell)nt3Bell();else if(c)nt3Chime(c);}}}
if(V3.on){
// ---------------------------------------------------------------- every half second: oil burns, the bell listens, the mirror looks back, the room is rated
setInterval(()=>{try{if(S.mode!=='play'||S.paused)return;const s=nt3S(),n=nt3Now(),was=s.t==null||s.t>n?n:s.t,dh=nt3DarkH(was,n);s.t=n;
    if(dh>0)for(const T of sto3Things()){if(!T.lit||!nt3Lamp(T))continue;T.oil-=dh;if(T.oil<=0){T.oil=0;T.lit=0;nt3Glow(T);if(dh<2&&(T.room||null)===(S.room||null)&&Math.hypot(T.x-P.x,T.z-P.z)<14){SFX.sputter&&SFX.sputter();toast(`The ${STO3_DEF[T.k].name.toLowerCase()} gutters out.`,2);}}}
    nt3Hear();
    if(nt3Home(S.room)){const r=nt3Rate(S.room).n;if(typeof M!=='undefined'&&r)M.v=Math.min(100,M.v+r*.12*(nt3Drawn()||nt3Shut()?1.4:1));if(S.hour>=19){s.rate=r;s.rateD=S.day;}if(s.shut&&nt3Shut()&&S.hour>=22)s.step=S.day;
      const m=nt3Bare(S.room)&&typeof kp3Ch==='function'&&kp3Ch()>=3&&S.hour>=20.5&&s.glass!==S.day&&nt3Lv()>0?nt3Mirror(S.room):null;
      if(m&&P.z-m.z<2.1&&Math.abs(P.x-m.x)<.9){s.glass=S.day;if(Math.random()<.6){NT3.look=.5;s.step=S.day;if(typeof M!=='undefined')M.v=Math.max(0,M.v-12);if(A.tone){A.tone(92,.9,'sawtooth',.05,{slide:58});A.tone(1864,.12,'sine',.03);}v3Tell('mirror',{room:S.room});}}}
  }catch(e){if(!NT3.err){NT3.err=1;console.error('night3',e);}}},500);
{const _u=update;update=function(dt){const r=_u.apply(this,arguments);if(NT3.look>0)NT3.look-=dt;return r;};}
// ---- the morning after: a good room rests you; shutters or a bare mirror let it come a step nearer unseen
{const _nd=newDay;newDay=function(msg){const s=nt3S(),d=S.day,good=!/collapsed|dragged/.test(msg||'')&&s.rateD===d&&s.rate>=4,step=s.step===d;const r=_nd.apply(this,arguments);try{
    if(good){s.rest=12;s.restD=S.day;if((s.restN=(s.restN||0)+1)<=2)setTimeout(()=>{if(S.mode==='play')toast('You slept well. The house was warm and lit, and you feel it.',3);},3800);v3Tell('rested',{day:S.day});}else s.rest=0;
    if(typeof kp3S==='function'&&kp3Ch()>=3){const k=kp3S();if(step&&k.near<4)k.near++;if(good&&k.near===4)k.near=3;}
  }catch(e){console.error('night3',e);}return r;};}
// (rested: the first of the day's work costs you nothing)
{const _s=spend;spend=function(n){const s=nt3S();if(n>0&&s.rest>0&&s.restD===S.day){const f=Math.min(s.rest,n);s.rest-=f;return _s.call(this,n-f);}return _s.apply(this,arguments);};}
{const _lg=loadGame;loadGame=function(){const r=_lg.apply(this,arguments);try{nt3S().t=nt3Now();nt3Crows();}catch(e){}return r;};}
// ---------------------------------------------------------------- hung on the Keeper's part (keep3.js), until it asks for these itself
if(typeof kp3Face==='function'&&!KP3.nt3){
  {const _f=kp3Face;kp3Face=function(o){o=o||{};if(!o.force&&!o.again){
    // the first one can't be missed: the latch lifts by itself. After that the shutters hold
    if(nt3Shut()&&(o.why==='seam'||KP3.seam===S.day)){nt3S().shut=0;KP3.wl=null;SFX.thud&&SFX.thud(0,.4);if(o.why)return _f.call(this,o);nt3Say('The latch on the shutters lifts. You didn’t touch it.',2.4);setTimeout(()=>{if(S.mode==='play'&&S.room==='cabin')_f(o);},2600);return true;}
    if(nt3Shut()){if(A.hiss)A.hiss(1.4,.06,'bandpass',900,{q:3});nt3S().step=S.day;if(o.why){const q=KP3.quiet;KP3.quiet=1;try{sleep();}finally{KP3.quiet=q;}return false;}nt3Say('Something draws a stick along the shutters, one end to the other. Then it’s quiet.',3.4);return false;}
    if(nt3Drawn()&&!o.T)o.T=26;}return _f.call(this,o);};}
  {const _w=kp3Walls;kp3Walls=function(){const n=KP3.wl,L=_w.apply(this,arguments);if(L!==n&&nt3Shut()&&kp3S().lamp.lit){const u=KP3P.under(),i=L.findIndex(q=>q[0]===u.x&&q[1]===u.z+.6);if(i>=0)L.splice(i,1);}return L;};}
  {const _h=kp3House;kp3House=function(){_h.apply(this,arguments);const h=HOUSES[0];if(nt3Shut()&&h&&h.e&&!h.e.room)h.e.night=null;};}}
v3Part('night');}
