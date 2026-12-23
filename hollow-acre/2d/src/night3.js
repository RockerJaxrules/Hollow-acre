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
const DC3={on:false,night:0,tab:'',undo:[],sel:null,pat:null,trying:null,last:'',el:null};   // Decorate, version 2 (below)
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
function nt3Glow(T){const M=STO3.made.get(T.id),d=STO3_DEF[T.k];if(!M)return;M.o.night=T.lit||DC3.on&&DC3.night?d.nspr:null;if(d.ring){const i=lamps.findIndex(l=>l.n3===T.id);if(T.lit&&i<0)lamps.push({e:M.o,x:T.x,z:T.z,dead:false,ph:T.id*1.7,n3:T.id});else if(!T.lit&&i>=0)lamps.splice(i,1);if(typeof KP3!=='undefined')KP3.wl=null;}}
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
function nt3Hang(f,at){const k=S.room,id=f==='s'?'shutters':'curtains',i=at!=null&&!nt3W(k,at)[f]?at:nt3Wins(k).findIndex((x,j)=>!nt3W(k,j)[f]);if(i<0||!sto3S().bag[id])return false;const w=nt3S().win[k+':'+i]||(nt3S().win[k+':'+i]={});sto3Out('N:'+id,1);w[f]=1;
  SFX.thud&&SFX.thud(0,.4);if(f==='s')setTimeout(()=>SFX.thud&&SFX.thud(0,.35),180);const R=ROOMS[k];burst(R.ox+nt3Wins(k)[i],R.oz+.2,10,f==='s'?'#c8a070':'#d8c8a8',1,.6,2);syncSlots();renderHotbar();v3Tell('house',{k:'hang',id});if(DC3.on)return true;toast(f==='s'?'Shutters up. Close them and nothing can look in. You can’t look out, either.':'Curtains up. Drawn, they keep its eyes out, and the lamp still shows.',3);return true;}
function nt3Unhang(f,i){const k=S.room,w=nt3W(k,i),key='N:'+(f==='s'?'shutters':'curtains');if(!w[f])return;if(!sto3Fits(key)){sto3Full();return;}delete w[f];if(!nt3Has(k,f))nt3S()[f==='s'?'shut':'drawn']=0;sto3Give(key,1);SFX.page&&SFX.page();}
function nt3Close(on){const s=nt3S(),k=S.room;if(nt3Has(k,'s')||!on)s.shut=on?1:0;if(nt3Has(k,'c')||!on)s.drawn=on?1:0;NT3.win.t=performance.now();const sh=nt3Has(k,'s');
  if(sh)[0,140,300].slice(0,nt3Wins(k).filter((x,i)=>nt3W(k,i).s).length+1).forEach(d=>setTimeout(()=>SFX.thud&&SFX.thud(0,.3),d));else SFX.page&&SFX.page();if(typeof KP3!=='undefined')KP3.wl=null;v3Tell('house',{k:on?'shut':'open'});
  if(on&&sh&&!s.told){s.told=1;toast('The shutters are barred. It’s very quiet in here, and you’ve no idea what’s outside.',3.2);}}
// ---------------------------------------------------------------- the Home rating of a room
// (plan: as it would be with every lamp lit and the stove going: what Decorate shows by day)
function nt3Rate(k,plan){const R=ROOMS[k];if(!V3.on||!R||!nt3Home(k))return {light:0,warm:0,lived:0,n:0};let l=0;for(const T of sto3Things())if(T.room===k&&(T.lit||plan)&&nt3Lamp(T))l++;if(k==='cabin'&&typeof kp3Lamp==='function'&&(plan||kp3Lamp().lit))l++;
  const have=OBJ.filter(o=>o.room===k&&!o.hide).map(o=>o.spr),any=re=>have.some(s=>re.test(s))?1:0;const warm=(plan||(nt3S().fire||0)>nt3Now())&&any(/stove|hearth/)?1:0;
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
  calendar:{name:'Store calendar',spr:'in_calendar',fp:[.6,.3],at:'in',wall:true,desc:'From Coyle’s. It was behind the old paper.',label:()=>'Look at it',use(){toast('Somebody’s put a pencil ring round the Supper.',2.4);}},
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
{const _i=interiorLight;interiorLight=function(L){_i.apply(this,arguments);const k=S.room;if(!nt3Home(k))return;const t=performance.now()/1000;for(const T of sto3Things()){const d=STO3_DEF[T.k];if(T.room!==k||!(T.lit||DC3.on&&DC3.night)||!d||!d.gl)continue;const f=.93+.05*Math.sin(t*7+T.id)+.03*Math.sin(t*17+T.id*3),X=sx(T.x),Y=sz(T.z)-d.gl[0];glowAt(X,Y,d.gl[1]*f,[255,190,110],Math.max(.12,.85*L));glowAt(X,Y,16,[255,232,176],Math.max(.2,.9*L));}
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
}
/* ================= Decorate, version 2 (docs/SYSTEMS_V2.md §8): the screen clears, a tray along the bottom, everything by touch. Time stands
   still while you do it. Paper goes on one stretch of wall at a time (or hold for the whole room); a pattern can be tried before it's
   bought; tap a piece to move, turn or put it away; the last five changes can be undone; Night shows the room after dark, lamps lit.
   Outdoors it does the yard, and the house's outside: roof, clapboard, door, shutters, rail (each bought once, kept for good).
   dc3Can()  is there something of yours to decorate here     dc3Open()  dc3Close()     S.mode is 'deco' while it's on ================= */
const DC3_OUT={roof:{name:'Roof',o:{old:{name:'As it was',cost:0,s:[114,52,65]},cedar:{name:'Cedar shingle',cost:120,c:[150,104,68]},tin:{name:'Tin',cost:160,c:[122,140,148],seam:1},slate:{name:'Slate',cost:260,c:[92,102,116]}}},
  wall:{name:'Clapboard',o:{butter:{name:'Butter',cost:0,s:[214,183,122]},white:{name:'White',cost:90,c:[222,218,206]},sage:{name:'Sage',cost:90,c:[150,168,132]},red:{name:'Barn red',cost:90,c:[158,72,56]},slate:{name:'Slate blue',cost:90,c:[124,146,164]}}},
  door:{name:'Door',o:{teal:{name:'Teal',cost:0,s:[41,117,117]},red:{name:'Red',cost:40,c:[156,58,46]},mustard:{name:'Mustard',cost:40,c:[196,148,58]},oak:{name:'Plain oak',cost:40,c:[142,98,60]}}},
  shut:{name:'Shutters',o:{teal:{name:'Teal',cost:0,s:[41,117,117]},white:{name:'White',cost:40,c:[212,208,196]},red:{name:'Red',cost:40,c:[150,58,48]},black:{name:'Black',cost:40,c:[66,68,76]}}},
  rail:{name:'Porch rail',o:{cream:{name:'Cream',cost:0,s:[219,194,154]},bare:{name:'Bare wood',cost:30,c:[172,126,82]},green:{name:'Green',cost:30,c:[92,116,86]}}}};
const DC3_NELL=['“There. Now it’s a house. Put your things where you like them.”','“Pick it up, turn it, set it down. If it’s green it fits. If it’s red it doesn’t.”','“Paper goes on one wall at a time. Do the wall you look at most.”'];
const dc3O=()=>{const s=nt3S();if(!s.out)s.out={};if(!s.outOwn)s.outOwn=[];return s;};
const dc3Host=()=>typeof HOST==='undefined'||HOST.role!=='guest';
const dc3Open1=()=>houseTier()>=1||!!nt3S().deco;   // Nell's "Mend it" opens it
const dc3Can=()=>V3.on&&S.mode==='play'&&!S.paused&&dc3Host()&&dc3Open1()&&(S.room?nt3Home(S.room):Math.abs(P.x-doorPos.x)<9&&P.z>doorPos.z-4&&P.z<doorPos.z+6);
// ---------------------------------------------------------------- the outside: today's picture of the house, with a part in another colour. The colours of each part, layer by layer (spr/v3)
const DC3_PIC={back:'spr/v3/farmhouse_back.png',front:'spr/v3/farmhouse_front.png',wing:'spr/v3/farmhouse_wing.png'},DC3_IM={};
const DC3_HEX={roof:'723441 552a3f 924a3b 372038 4b3438 ab8152 865646 73473c 7d3e36 97694b 9c4232 865337',wb:'b89669 c4ab8b d3af81 ab8152 d6b77a 865646 9a5d47 a7694a 97694b',ww:'d6b77a f5d596 ab8152 97694b a7694a',teal:'165b61 297575 418d85 193040 134b53 66b0a6 22475b',rail:'dbc29a f1d9ae af9b84 846c5d c4ab8b'};
for(const k in DC3_HEX)DC3_HEX[k]=new Set(DC3_HEX[k].split(' ').map(h=>parseInt(h,16)));
function dc3Part(l,x,y,h){const H=DC3_HEX;
  if(l==='back'){if(y<96&&y>32&&!(x>13&&x<46&&y<63))return H.roof.has(h)?'roof':'';if(y>=96&&y<173&&H.teal.has(h))return x>74&&x<109&&!(y>126&&y<141&&x>81&&x<100)?'door':x<21&&y>130&&y<160?'shut':'';
    return y>=100&&y<172&&x<140&&!(x>20&&x<53&&y>129)&&!(x>71&&x<111&&y>116)&&!(x>118&&y>138&&y<147)&&!(x>25&&x<51&&y>155)&&H.wb.has(h)?'wall':'';}
  if(l==='wing'){if(y>125&&y<134&&x>150)return H.roof.has(h)?'roof':'';if(y<118&&[0x723441,0x552a3f,0x924a3b,0x372038,0x97694b].includes(h)&&!(x>162&&x<206&&y>78))return 'roof';if(y>80&&y<110&&H.teal.has(h)&&(x<172||x>195))return 'shut';
    return y>58&&y<195&&!(x>150&&x<213&&y>124)&&!(x>171&&x<196&&y>79&&y<108)&&H.ww.has(h)?'wall':'';}
  return y>=177&&y<195&&!(x>62&&x<70)&&!(x>112&&x<120)&&x>5&&H.rail.has(h)?'rail':'';}
function dc3Out(){const o=dc3O().out,need=Object.keys(o).some(k=>DC3_OUT[k]&&DC3_OUT[k].o[o[k]]&&DC3_OUT[k].o[o[k]].c);if(!need&&!DC3_IM.on)return;DC3_IM.on=need;
  for(const l in DC3_PIC){const src=DC3_PIC[l],im=DC3_IM[l]||IMG[src];if(!im||!im.width){DC3_IM.on=true;continue;}DC3_IM[l]=im;if(!need){IMG[src]=im;continue;}
    const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const g=c.getContext('2d');g.drawImage(im,0,0);const d=g.getImageData(0,0,c.width,c.height),D=d.data;
    for(let y=0;y<c.height;y++)for(let x=0;x<c.width;x++){const i=(y*c.width+x)*4;if(D[i+3]<200)continue;const p=dc3Part(l,x,y,D[i]<<16|D[i+1]<<8|D[i+2]);if(!p)continue;const q=DC3_OUT[p].o[o[p]];if(!q||!q.c)continue;
      const lum=.3*D[i]+.59*D[i+1]+.11*D[i+2];let f=Math.pow(lum/{roof:74,wall:176,door:92,shut:92,rail:186}[p],p==='roof'?.6:.8);
      if(q.seam){const m=(x+(l==='wing'?0:3))%11;f=(lum<52?.78:1)*(m===0?.6:m===1?1.22:1);}
      for(let k=0;k<3;k++)D[i+k]=Math.min(255,Math.round(q.c[k]*Math.min(1.32,f)));}
    g.putImageData(d,0,0);IMG[src]=c;}
  const W=IMG[DC3_PIC.wing],L=IMG['spr/v3/farmhouse_lamp.png'];if(W&&L&&SPR.v3_farmhouse_wing_n){const c=document.createElement('canvas');c.width=W.width;c.height=W.height;const g=c.getContext('2d');g.drawImage(W,0,0);g.drawImage(L,0,0);IMG['mem:v3_farmhouse_wing_n']=c;}}
// ---------------------------------------------------------------- the walls: a room's back wall in stretches about two paces wide
const dc3N=k=>Math.max(2,Math.round(ROOMS[k].w/2));
function dc3Walls(k){const r=decS().rooms[k]||{},n=dc3N(k),w=(Array.isArray(r.walls)?r.walls:[]).slice(0,n).map(p=>PAPERS[p]?p:'orig');while(w.length<n)w.push(PAPERS[r.paper]?r.paper:'orig');return w;}
function dc3Apply(k){const R=ROOMS[k];if(!R)return;if(!R.baseShell||!String(R.shell||'').startsWith('decor_'))R.baseShell=R.shell||('room_'+k);const base=R.baseShell,m=SPR[base];if(!m)return;
  const W=dc3Walls(k),r=decS().rooms[k]||{},fl=FLOORS[r.floor]?r.floor:'orig',old=R.shell;if(fl==='orig'&&W.every(p=>p==='orig'))R.shell=base;
  else{const key=`decor_${k}_${base}_${W.join('-')}_${fl}`;
    if(!SPR[key])for(const suf of ['','_n']){const mm=SPR[base+suf],im=mm&&IMG[mm.src];if(!im||!im.width){if(!suf)return;continue;}const set={};for(const p of W)set[p]=set[p]||decCanvas(im,m,p,fl);
      const c=set[W[0]],o=document.createElement('canvas');o.width=c.width;o.height=c.height;const g=o.getContext('2d'),s=m.side||12,w=(c.width-s*2)/W.length,h=(m.top||100)-31;g.drawImage(c,0,0);
      W.forEach((p,i)=>{const a=Math.round(s+w*i),b=i===W.length-1?c.width-s:Math.round(s+w*(i+1));if(p!==W[0]){g.clearRect(a,0,b-a,h);g.drawImage(set[p],a,0,b-a,h,a,0,b-a,h);}});
      W.forEach((p,i)=>{if(!i||p===W[i-1])return;const a=Math.round(s+w*i)-2;for(const [x,q,col] of [[a,4,'#2a1a10'],[a+1,2,suf?'#4a3020':'#8a5a34'],[a+1,1,suf?'#5c3e2a':'#ab7a48']]){g.fillStyle=col;g.fillRect(x,8,q,h-8);}});   // a strip of moulding where two papers meet
      IMG['mem:'+key+suf]=o;SPR[key+suf]=Object.assign({},mm,{src:'mem:'+key+suf});}
    R.shell=key;}
  if(old&&old!==R.shell&&String(old).startsWith('decor_'))for(const suf of ['','_n']){delete IMG['mem:'+old+suf];delete SPR[old+suf];}}
// ---------------------------------------------------------------- everything Decorate can change, as one string: that's what Undo goes back to
const dc3Snap=()=>JSON.stringify([S.furnPlaced||[],S.furnBag||[],sto3S().things,sto3S().bag,decS().rooms,dc3O().out,nt3S().win,nt3S().mir,{lamp_oil:inv('lamp_oil'),candle:inv('candle')}]);
const dc3Reg=()=>typeof MPW!=='undefined'&&MPW.reg?MPW.reg.furn:[];
function dc3Gone(e){for(const o of e.objs||[]){o.hide=true;const i=OBJ.indexOf(o);if(i>=0)OBJ.splice(i,1);}for(const [A,L] of [[rects,e.rects],[interact,e.its]])for(const r of L||[]){const i=A.indexOf(r);if(i>=0)A.splice(i,1);}const R=dc3Reg(),i=R.indexOf(e);if(i>=0)R.splice(i,1);}
function dc3Back(j){const [f,fb,th,bg,rm,out,win,mir,iv]=JSON.parse(j);for(const e of dc3Reg().slice())dc3Gone(e);S.furnPlaced=f;S.furnBag=fb;S.cabinLamp=false;for(const p of f)furnHook(p,placeFurnAt(p.k,p.x,p.z,p.rot));
  const s=sto3S();s.bag=bg;for(const M of [...STO3.made.values()])sto3Unbuild(M.T);s.things=th;sto3Boot();const D=decS(),ks=new Set([...Object.keys(D.rooms),...Object.keys(rm)]);D.rooms=rm;for(const k of ks)dc3Apply(k);Object.assign(nt3S(),{out,win,mir});for(const k in iv)S.inv[k]=iv[k];dc3Out();syncSlots();dc3Glow();}
function dc3Glow(){for(const T of sto3Things())if(nt3Lamp(T))nt3Glow(T);}
function dc3Undo(){if(DC3.trying){dc3Drop();return;}const j=DC3.undo.pop();if(!j)return;DC3.sel=null;dc3Back(j);DC3.last=j;SFX.page&&SFX.page();dc3Paint();}
function dc3Did(){if(DC3.trying||PLACE.on)return;const n=dc3Snap();if(n===DC3.last)return;DC3.undo.push(DC3.last);while(DC3.undo.length>5)DC3.undo.shift();DC3.last=n;v3Tell('house',{k:'deco'});dc3Paint();}
// ---------------------------------------------------------------- trying before buying
const dc3Owns=(kind,id)=>kind==='paper'||kind==='floor'?decS().own[kind].includes(id):!DC3_OUT[kind].o[id].cost||dc3O().outOwn.includes(kind+':'+id);
const dc3Item=(kind,id)=>kind==='paper'?PAPERS[id]:kind==='floor'?FLOORS[id]:DC3_OUT[kind].o[id];
function dc3Try(kind,id){if(dc3Owns(kind,id)||DC3.trying)return;DC3.trying={kind,id,base:DC3.last};}
function dc3Drop(){const T=DC3.trying;if(!T)return;DC3.trying=null;DC3.pat=null;dc3Back(T.base);dc3Paint();}
function dc3Buy(){const T=DC3.trying;if(!T)return;const P0=dc3Item(T.kind,T.id);if(S.coins<P0.cost){SFX.deny();toast(`That’s ${P0.cost} coins. You’ve ${S.coins}.`,2);return;}S.coins-=P0.cost;if(T.kind==='paper'||T.kind==='floor')decS().own[T.kind].push(T.id);else dc3O().outOwn.push(T.kind+':'+T.id);
  if(P0.lore&&typeof addLore==='function')addLore(P0.lore);SFX.coin&&SFX.coin();updateHud();DC3.trying=null;dc3Did();dc3Paint();}
function dc3Pick(kind,id){if(DC3.trying)dc3Drop();DC3.sel=null;const out=DC3_OUT[kind];DC3.pat=out?null:{kind,id};if(out){dc3Try(kind,id);dc3O().out[kind]=id;dc3Out();SFX.page&&SFX.page();}
  else if(kind==='floor'){dc3Try(kind,id);dc3Lay(kind,id);}dc3Paint();}
function dc3Lay(kind,id,i){const k=S.room,D=decS(),r=D.rooms[k]||(D.rooms[k]={});if(kind==='floor'){if(r.floor===id)return;r.floor=id;}else{const w=dc3Walls(k);if(i==null)w.fill(id);else w[i]=id;if(w.join()===dc3Walls(k).join())return;r.walls=w;r.paper=w.every(p=>p===w[0])?w[0]:r.paper||'orig';}
  dc3Apply(k);SFX.page&&SFX.page();const R=ROOMS[k],n=dc3N(k);if(kind==='paper')burst(R.ox+(i==null?R.w/2:(i+.5)*R.w/n),R.oz-.9,14,'#e8dcc0',1.4,.6,2);}
// ---------------------------------------------------------------- what's under a tap: a piece, a stretch of wall, a window
function dc3Hit(X,Y){let best=null,bz=-1e9;const t=(o,v)=>{const m=SPR[o.spr];if(!m||o.hide)return;const x=sx(o.x)-m.ax,y=sz(o.z)-m.ay;if(X>=x-3&&X<=x+m.fw+3&&Y>=y-3&&Y<=y+m.fh+3){const z=(o.kind==='flat'?-50:0)+o.z;if(z>bz){bz=z;best=v;}}};
  for(const M of STO3.made.values())if((M.T.room||null)===(S.room||null))t(M.o,{T:M.T,o:M.o});if(S.room==='cabin')for(const e of dc3Reg()){const o=e.made&&e.made.o,p=o&&(S.furnPlaced||[]).find(q=>q.x===o.x&&q.z===o.z&&q.k===o.furnKey);if(p)t(o,{p,e,o});}return best;}
function dc3Tap(e,hold){const r=view.getBoundingClientRect(),X=(e.clientX-r.left)*VW/r.width,Y=(e.clientY-r.top)*VH/r.height,k=S.room,wx=(X+cam.px-(VW>>1))/PPM,wz=(Y+cam.pz-Math.round(VH*.56))/PPM;
  if(k){const R=ROOMS[k],lx=wx-R.ox,up=wz-R.oz,wall=lx>0&&lx<R.w&&up>-3&&up<-.9,A=DC3.pat;
    if(A&&A.kind==='paper'&&wall){dc3Try('paper',A.id);dc3Lay('paper',A.id,hold?null:Math.min(dc3N(k)-1,Math.floor(lx/R.w*dc3N(k))));dc3Paint();return true;}
    if(A&&A.kind==='floor'&&!hold&&lx>0&&lx<R.w&&up>0&&up<R.d&&!dc3Hit(X,Y)){dc3Try('floor',A.id);dc3Lay('floor',A.id);dc3Paint();return true;}
    if(hold)return false;const w=nt3Wins(k).findIndex(x=>Math.abs(x-lx)<.8);if(wall&&w>=0){if(A&&A.kind==='win'){if(!nt3Hang(A.id==='shutters'?'s':'c',w)){SFX.deny();toast('There’s a pair on that one.',1.4);}if(!sto3S().bag[A.id])DC3.pat=null;dc3Did();dc3Paint();return true;}if(nt3W(k,w).s||nt3W(k,w).c){DC3.sel={w};DC3.pat=null;dc3Paint();return true;}}
    const m=nt3Mirror(k);if(m&&Math.abs(m.x-wx)<.5&&wz>m.z-1.1&&wz<m.z+.15&&(nt3S().mir[k]||sto3S().bag.mcloth)){if(nt3S().mir[k]){delete nt3S().mir[k];sto3Give('N:mcloth',1);}else{sto3Out('N:mcloth',1);nt3S().mir[k]={on:1};}SFX.page&&SFX.page();dc3Did();dc3Paint();return true;}}
  if(hold)return false;const h=dc3Hit(X,Y);DC3.sel=h;if(h){DC3.pat=null;SFX.page&&SFX.page();}dc3Paint();return !!h;}
function dc3Move(turn){const s=DC3.sel;if(!s)return;DC3.sel=null;if(s.p){liftFurn(s.p,s.e.made,s.e.its[0]);if(turn){placeRotate();if(!placeValid(PLACE.x,PLACE.z))placeConfirm();}}
  else if(s.T){const T=s.T,d=STO3_DEF[T.k],[w,dd]=d.fp;sto3Unbuild(T);startPlace({spr:sto3Spr(T),w,d:dd,room:T.room||undefined,name:d.name.toLowerCase(),wall:d.wall,n3:T.k,_cg3:1,moving:true,cancel(){sto3Build(T);dc3Glow();},done(x,z){T.x=x;T.z=z;sto3Build(T,true);dc3Glow();}});PLACE.x=T.x;PLACE.z=T.z;PLACE.manual=true;}dc3Paint();}
function dc3Away(f){const s=DC3.sel;if(!s)return;if(s.w!=null){nt3Unhang(f,s.w);if(!nt3W(S.room,s.w).s&&!nt3W(S.room,s.w).c)DC3.sel=null;}
  else if(s.p){if(!sto3Fits('F:'+s.p.k)){sto3Full();return;}dc3Gone(s.e);S.furnPlaced=S.furnPlaced.filter(q=>q!==s.p);if(s.p.k==='lamp')S.cabinLamp=false;S.furnBag.push(s.p.k);syncSlots();SFX.page&&SFX.page();DC3.sel=null;}else if(s.T&&sto3PickUp(s.T)){syncSlots();DC3.sel=null;}dc3Did();dc3Paint();}
// take one from the tray: its outline, in the middle of what you're looking at
function dc3Take(key,e){if(DC3.trying)dc3Drop();DC3.sel=null;const id=key.slice(2),N=key[0]==='N',d=N?STO3_DEF[id]:null;if(d&&d.fix){DC3.pat={kind:'win',id};if(id==='mcloth')toast('Tap the mirror.',1.6);else if(id==='dbell')toast('Hang it by the front door, from outside.',2);dc3Paint();return false;}
  DC3.pat=null;if(N){const no=sto3Here(d);if(no){toast(no,1.6);SFX.deny();return false;}sto3Hold(id,key);}else{if(S.room!=='cabin'){toast('Furniture goes in the front room.',1.8);SFX.deny();return false;}startFurn(id);}
  if(!PLACE.on)return false;const c=e?dc3World(e):[cine.cam.x,cine.cam.z+.4],R=S.room?ROOMS[S.room]:null;if(!e&&R){c[0]=clamp(c[0],R.ox+.8,R.ox+R.w-.8);c[1]=clamp(c[1],R.oz+1.6,R.oz+R.d-1.6);}PLACE.x=Math.round(c[0]*8)/8;PLACE.z=Math.round(c[1]*8)/8;PLACE.manual=true;$('placeHint').innerHTML=`<b>${PLACE.spec.name[0].toUpperCase()+PLACE.spec.name.slice(1)}</b>: tap where it goes, or drag it.`;dc3Paint();return true;}
const dc3World=e=>{const r=view.getBoundingClientRect();return [((e.clientX-r.left)*VW/r.width+cam.px-(VW>>1))/PPM,((e.clientY-r.top)*VH/r.height+cam.pz-Math.round(VH*.56))/PPM+((PLACE.spec||{}).d||0)/2];};
// ---------------------------------------------------------------- the screen
function dc3Tabs(){return S.room?[['furn','Furniture'],['walls','Walls'],['floors','Floors'],['lights','Lights and windows'],['store','Storage']]:[['out','Outdoor'],['store','Storage'],...Object.keys(DC3_OUT).map(k=>['x:'+k,DC3_OUT[k].name])];}
const dc3Sw=(P0,kind)=>{const c=document.createElement('canvas');c.width=44;c.height=30;const g=c.getContext('2d');if(!P0.a&&!P0.c&&!P0.s)return '';const im=g.createImageData(44,30);for(let y=0;y<30;y++)for(let x=0;x<44;x++){const q=P0.a?decPaint(x,y,P0):P0.c||P0.s,f=(kind==='floor'&&!P0.pat||kind==='wall'||kind==='roof')&&y%7===0?.72:1,p=(y*44+x)*4;for(let i=0;i<3;i++)im.data[p+i]=q[i]*f;im.data[p+3]=255;}g.putImageData(im,0,0);return c.toDataURL();};
function dc3Cards(){const t=DC3.tab,out=[],swc=(kind,L)=>{const k=S.room,cur=kind==='paper'?dc3Walls(k):kind==='floor'?[(decS().rooms[k]||{}).floor||'orig']:[dc3O().out[kind]||Object.keys(L)[0]];for(const id in L){const own=dc3Owns(kind,id);out.push({a:`${kind}|${id}`,n:id==='orig'?'As it was':L[id].name,i:dc3Sw(L[id],kind),s:own?'Yours':'Try it · '+L[id].cost,on:DC3.pat&&DC3.pat.kind===kind?DC3.pat.id===id:cur.includes(id),sw:1});}};
  if(t==='walls')swc('paper',PAPERS);else if(t==='floors')swc('floor',FLOORS);else if(t[1]===':')swc(t.slice(2),DC3_OUT[t.slice(2)].o);
  else if(t==='furn'){const C={};for(const k of S.furnBag||[])C[k]=(C[k]||0)+1;for(const k in C)if(FURN[k])out.push({a:'F:'+k,n:FURN[k][0],i:iconOf(FURN[k][1]),s:'×'+C[k]});}
  if(t!=='walls'&&t!=='floors'&&t[1]!==':'){const B=sto3S().bag;for(const k in B){const d=STO3_DEF[k];if(!d||B[k]<=0)continue;if((d.cap?'store':d.at==='out'?'out':d.burn||d.fix?'lights':'furn')!==t)continue;out.push({a:'N:'+k,n:d.name,i:iconOf(d.icon||d.spr),s:'×'+B[k],on:DC3.pat&&DC3.pat.id===k});}}
  return out;}
const DC3_EMPTY={furn:'Nothing in your bag. The carpenter’s bench makes furniture.',lights:'No lamps, shutters or curtains in your bag. The forge, the carpenter’s bench and the sewing table make them.',store:'No chests in your bag. Grandpa’s workbench makes them.',out:'Nothing for the yard in your bag. Lamp posts and chimes come from the forge.'};
function dc3Paint(){const e=DC3.el;if(!e||!DC3.on)return;const R=S.room?ROOMS[S.room]:null,T=dc3Tabs();if(!T.some(q=>q[0]===DC3.tab))DC3.tab=T[0][0];const q=s=>e.querySelector(s);
  q('.nm').textContent=R?R.name:'The yard';if(R){const r=nt3Rate(S.room,1);q('.hr').innerHTML=`<span class="pp" role="img" aria-label="Home rating ${r.n} of 5">${[0,1,2,3,4].map(i=>`<i class="${i<r.n?'on':''}"></i>`).join('')}</span><small>${r.n>=4?'You’ll wake rested':[r.light<2&&'more light',!r.warm&&'a fire',r.lived<2&&'more to live with'].filter(Boolean).slice(0,2).join(', ').replace(/^./,'Wants $&')}</small>`;}else q('.hr').innerHTML='<small>The yard and the house front</small>';
  q('.un').disabled=!DC3.undo.length&&!DC3.trying;q('.ni').setAttribute('aria-pressed',DC3.night?'true':'false');q('.ni').textContent=DC3.night?'Day':'Night';
  const n=nt3S().nell|0;q('.nl').hidden=n>=3||PLACE.on;if(n<3)q('.nl span').textContent=DC3_NELL[n];
  let b='';const s=DC3.sel,X=DC3.trying;if(X){const I=dc3Item(X.kind,X.id);b=`<b>Trying ${I.name}</b><button class="btn hot" data-b="buy">Buy it · ${I.cost}</button><button class="btn" data-b="drop">Put it back</button>`;}
  else if(s&&s.w!=null){const w=nt3W(S.room,s.w);b='<b>This window</b>'+(w.s?'<button class="btn" data-b="ws">Take the shutters down</button>':'')+(w.c?'<button class="btn" data-b="wc">Take the curtains down</button>':'');}
  else if(s){const rot=s.p&&FURN_VIEWS[s.p.k];b=`<b>${s.p?FURN[s.p.k][0]:html(sto3Name?sto3Name(s.T):STO3_DEF[s.T.k].name)}</b><button class="btn hot" data-b="move">Move</button>${rot?'<button class="btn" data-b="turn">Turn</button>':''}<button class="btn" data-b="away">Put away</button>`;}
  else if(DC3.pat)b=`<b>${DC3.pat.kind==='win'?(DC3.pat.id==='mcloth'?'Tap the mirror':DC3.pat.id==='dbell'?'Hang it from outside, by the door':'Tap a window'):DC3.pat.kind==='paper'?'Tap a wall. Hold for the whole room':'Tap the floor'}</b>`;q('.sl').innerHTML=b;q('.sl').hidden=!b||PLACE.on;
  q('.tray').hidden=!!PLACE.on;q('.tabs').innerHTML=T.map(([k,nm])=>`<button class="btn${DC3.tab===k?' on':''}" role="tab" aria-selected="${DC3.tab===k}" data-t="${k}">${nm}</button>`).join('');
  const C=dc3Cards(),el=q('.cards'),sl=el.scrollLeft;el.innerHTML=C.length?C.map(c=>`<button class="cd${c.on?' on':''}${c.sw?' sw':''}" data-a="${c.a}">${c.i?`<img src="${c.i}" alt="">`:'<i class="was"></i>'}<span>${c.n}</span><small>${c.s}</small></button>`).join(''):`<p>${DC3_EMPTY[DC3.tab]||''}</p>`;el.scrollLeft=sl;}
function dc3Cam(){const r=view.getBoundingClientRect(),q=r.height/VH,top=DC3.el.querySelector('.bar').getBoundingClientRect().bottom,bot=DC3.el.querySelector('.tray').getBoundingClientRect().top||innerHeight-150,mid=((top+bot)/2-r.top)/q,R=S.room?ROOMS[S.room]:null,h=(bot-top)/q/PPM;
  const off=(Math.round(VH*.56)-mid)/PPM;if(!R)return {x:doorPos.x+1,z:doorPos.z-1+off,x0:doorPos.x-9,x1:doorPos.x+10,z0:doorPos.z-4+off,z1:doorPos.z+8+off};
  const a=R.oz-3.15,b=R.oz+R.d+.35,z=b-a<=h?(a+b)/2:a+h/2,hw=VW/PPM/2,x=R.ox+R.w/2,ex=Math.max(0,R.w/2+.4-hw);return {x,z:z+off,x0:x-ex,x1:x+ex,z0:z+off,z1:Math.max(z,b-h/2)+off};}
function dc3Open(){if(!dc3Can())return false;if(PLACE.on){const q=toast;toast=function(){};try{placeCancel();}finally{toast=q;}}if(typeof P.sit!=='undefined'&&P.sit)P.sit=null;DC3.on=true;DC3.night=0;DC3.undo=[];DC3.sel=DC3.pat=DC3.trying=null;DC3.was=S.mode;S.mode='deco';for(const k in keys)keys[k]=false;document.body.classList.add('dc3');DC3.el.hidden=false;DC3.last=dc3Snap();
  cine={dc3:1,hidePlayer:true,cam:{x:cam.x,z:cam.z}};dc3Paint();DC3.lim=dc3Cam();cine.cam.x=DC3.lim.x;cine.cam.z=DC3.lim.z;SFX.page&&SFX.page();v3Tell('house',{k:'decorate'});return true;}
function dc3Close(){if(!DC3.on)return;if(PLACE.on)placeCancel();if(DC3.trying)dc3Drop();dc3Did();DC3.on=false;DC3.night=0;dc3Glow();DC3.el.hidden=true;document.body.classList.remove('dc3');if(cine&&cine.dc3)cine=null;S.mode='play';S.paused=false;
  // whatever was set down where you stood: a step to the door
  const R=S.room?ROOMS[S.room]:null;if(R&&rects.some(r=>P.x>r.x0-.25&&P.x<r.x1+.25&&P.z>r.z0-.25&&P.z<r.z1+.25)){P.x=R.ox+R.door;P.z=R.oz+R.d-.8;}syncSlots();renderHotbar();updateHud();SFX.page&&SFX.page();try{saveGame(true);}catch(e){}}
if(V3.on){
decApply=dc3Apply;
{const css=document.createElement('style');css.textContent=`body.dc3 #hud,body.dc3 #buttons,body.dc3>div:not(#app):not(#placeBar):not(#dc3),body.dc3>button{display:none!important}body.dc3can #btnDecor{display:flex!important}body.dc3not #btnDecor{display:none!important}body.dc3 #placeBar{top:calc(env(safe-area-inset-top,0px) + 62px)}
#dc3{position:fixed;inset:0;z-index:28;pointer-events:none;color:var(--bone);font-size:13px;--dp:var(--px-panel,#2a1a10)}#dc3[hidden],#dc3 [hidden]{display:none!important}#dc3 .btn,#dc3 .cd{pointer-events:auto}
#dc3 .bar,#dc3 .sl,#dc3 .nl,#dc3 .tray{position:absolute;left:8px;right:8px;pointer-events:auto;background:var(--dp);box-shadow:0 0 0 2px var(--px-dark),inset 0 0 0 2px var(--px-light),inset 0 0 0 4px var(--px-wood);padding:8px 10px}
#dc3 .bar{top:calc(env(safe-area-inset-top,0px) + 6px);display:flex;gap:8px;align-items:center;max-width:900px;margin:0 auto}#dc3 .bar .nm{font-size:15px;color:#f0b45c;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}#dc3 .bar .hr{flex:1;min-width:0;display:flex;gap:8px;align-items:center;overflow:hidden}#dc3 .hr small{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;opacity:.85}
#dc3 .pp{display:inline-flex;gap:3px}#dc3 .pp i{width:9px;height:12px;background:#3a2818;box-shadow:0 0 0 1px #0d0805,inset 0 0 0 1px #5a4028}#dc3 .pp i.on{background:#ffd27a;box-shadow:0 0 0 1px #0d0805,inset 0 0 0 2px #e8923f,0 0 6px #e8923f}
#dc3 .btn{position:static!important;min-height:36px;padding:6px 11px;font-size:13px;white-space:nowrap}#dc3 .btn:disabled{opacity:.4}#dc3 .btn.hot,#dc3 .tabs .on,#dc3 .ni[aria-pressed=true]{background:#8a4a1c;color:#fff0d0}
#dc3 .tray{bottom:calc(env(safe-area-inset-bottom,0px) + 6px);max-width:900px;margin:0 auto;padding:7px 9px}#dc3 .tabs,#dc3 .cards{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none}#dc3 .tabs{margin-bottom:7px}#dc3 .cards{min-height:92px;padding:3px;touch-action:pan-x}#dc3 .cards p{margin:auto;opacity:.85;text-align:center;line-height:1.35}
#dc3 .cd{flex:0 0 88px;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:3px;padding:6px 3px 5px;background:#241509;color:inherit;border:0;box-shadow:0 0 0 1px #0d0805,inset 0 0 0 1px #5a4028;font:inherit;font-size:11px;line-height:1.15;cursor:pointer}#dc3 .cd img{width:36px;height:36px;object-fit:contain;image-rendering:pixelated;pointer-events:none}#dc3 .cd.sw img,#dc3 .cd .was{width:54px;height:34px;object-fit:fill}#dc3 .cd .was{background:repeating-linear-gradient(90deg,#6a4a2c 0 7px,#5a3c22 7px 8px)}#dc3 .cd small{color:#e8b45c;margin-top:auto}#dc3 .cd.on{box-shadow:0 0 0 2px #e8923f}#dc3 button:focus-visible{outline:2px solid #ffe08a;outline-offset:1px}
#dc3 .sl,#dc3 .nl{bottom:calc(env(safe-area-inset-bottom,0px) + 178px);display:flex;gap:8px;align-items:center;justify-content:center;width:max-content;max-width:calc(100vw - 16px);margin:0 auto;flex-wrap:wrap}#dc3 .sl b{padding:0 4px;color:#f6e6c8;font-weight:400}#dc3 .nl{bottom:auto;top:calc(env(safe-area-inset-top,0px) + 66px);max-width:min(520px,calc(100vw - 16px));flex-wrap:nowrap}#dc3 .nl b{color:#8fc26a;font-weight:400}#dc3 .nl span{line-height:1.35}
@media(max-width:560px){#dc3 .bar{flex-wrap:wrap}#dc3 .bar .nm{flex:1}#dc3 .bar .hr{order:9;flex:1 0 100%}#dc3 .nl{top:calc(env(safe-area-inset-top,0px) + 94px)}body.dc3 #placeBar{top:calc(env(safe-area-inset-top,0px) + 92px);flex-wrap:wrap}body.dc3 #placeBar span{flex:1 0 100%}body.dc3 #placeBar button{flex:1;padding:8px 6px}#dc3 .sl{box-sizing:border-box;width:auto;max-width:none}#dc3 .sl b{flex:1 0 100%;text-align:center}}`;document.head.appendChild(css);
  const e=DC3.el=document.createElement('div');e.id='dc3';e.hidden=true;e.setAttribute('role','region');e.setAttribute('aria-label','Decorate');
  e.innerHTML='<div class="bar"><span class="nm"></span><span class="hr"></span><button class="btn un">Undo</button><button class="btn ni">Night</button><button class="btn hot dn">Done</button></div><div class="nl"><b>Nell</b><span></span><button class="btn">Next</button></div><div class="sl"></div><div class="tray"><div class="tabs" role="tablist"></div><div class="cards"></div></div>';document.body.appendChild(e);
  e.querySelector('.un').onclick=dc3Undo;e.querySelector('.dn').onclick=dc3Close;e.querySelector('.ni').onclick=()=>{DC3.night=DC3.night?0:1;dc3Glow();SFX.page&&SFX.page();dc3Paint();};e.querySelector('.nl .btn').onclick=()=>{nt3S().nell=(nt3S().nell|0)+1;dc3Paint();};
  e.querySelector('.sl').onclick=v=>{const b=v.target.closest('[data-b]');if(!b)return;const k=b.dataset.b;if(k==='buy')dc3Buy();else if(k==='drop')dc3Drop();else if(k==='move')dc3Move();else if(k==='turn')dc3Move(1);else if(k==='away')dc3Away();else dc3Away(k[1]);};
  e.querySelector('.tabs').onclick=v=>{const b=v.target.closest('[data-t]');if(!b)return;if(DC3.trying)dc3Drop();DC3.pat=DC3.sel=null;DC3.tab=b.dataset.t;e.querySelector('.cards').scrollLeft=0;SFX.page&&SFX.page();dc3Paint();};
  // a card: click it, or drag it straight up into the room and let go
  let cd=null;const cards=e.querySelector('.cards');cards.onclick=v=>{const b=v.target.closest('[data-a]');if(!b||cd&&cd.used){cd=null;return;}const a=b.dataset.a;if(a[1]===':')dc3Take(a);else{const [k,i]=a.split('|');dc3Pick(k,i);}};
  cards.addEventListener('pointerdown',v=>{const b=v.target.closest('[data-a]');cd=b&&b.dataset.a[1]===':'?{a:b.dataset.a,x:v.clientX,y:v.clientY,id:v.pointerId}:null;});
  addEventListener('pointermove',v=>{if(!cd||v.pointerId!==cd.id)return;if(!cd.used&&cd.y-v.clientY>22){cd.used=1;cd.go=dc3Take(cd.a,v);}if(cd.go&&PLACE.on){const [x,z]=dc3World(v);PLACE.x=Math.round(x*8)/8;PLACE.z=Math.round(z*8)/8;PLACE.manual=true;}},true);
  const up=v=>{if(!cd||v.pointerId!==cd.id)return;if(cd.go&&PLACE.on){const [x,z]=placeSpot();if(!placeValid(x,z))placeConfirm();}if(cd.used)setTimeout(()=>{cd=null;},0);else setTimeout(()=>{cd=null;},400);};addEventListener('pointerup',up,true);addEventListener('pointercancel',up,true);
  // the room: tap, hold, or drag to look along it
  let d=null;const on=v=>DC3.on&&!PLACE.on&&(v.target===view||v.target&&v.target.id==='c');
  addEventListener('pointerdown',v=>{if(!on(v))return;v.stopImmediatePropagation();v.preventDefault();d={id:v.pointerId,x:v.clientX,y:v.clientY,cx:cine.cam.x,cz:cine.cam.z,e:v};d.t=setTimeout(()=>{if(d&&!d.mv&&dc3Tap(d.e,true))d.done=1;},480);},true);
  addEventListener('pointermove',v=>{if(!d||v.pointerId!==d.id)return;const dx=v.clientX-d.x,dy=v.clientY-d.y;if(!d.mv&&Math.hypot(dx,dy)<9)return;d.mv=1;const r=view.getBoundingClientRect(),q=r.height/VH*PPM,L=DC3.lim;if(cine&&cine.dc3){cine.cam.x=camT.x=clamp(d.cx-dx/q,L.x0,L.x1);cine.cam.z=camT.z=clamp(d.cz-dy/q,L.z0,L.z1);}},true);
  addEventListener('pointerup',v=>{if(!d||v.pointerId!==d.id)return;const q=d;d=null;clearTimeout(q.t);if(!q.mv&&!q.done&&!(v.timeStamp-q.e.timeStamp>=480&&dc3Tap(v,true)))dc3Tap(v);},true);addEventListener('pointercancel',()=>{if(d)clearTimeout(d.t);d=null;},true);
  addEventListener('keydown',v=>{if(!DC3.on||PLACE.on||v.ctrlKey&&v.code!=='KeyZ'||v.metaKey||/^F\d/.test(v.code))return;const c=v.code;if(c==='Escape'){if(DC3.trying)dc3Drop();else if(DC3.sel||DC3.pat){DC3.sel=DC3.pat=null;dc3Paint();}else dc3Close();}else if(c==='KeyZ')dc3Undo();else if(c==='KeyN')e.querySelector('.ni').click();else if(c==='KeyR'&&DC3.sel&&DC3.sel.p)dc3Move(1);else if(sto3Nav(e,v)){}else if(c==='Enter'||c==='Space'||c==='Tab')return;v.stopImmediatePropagation();v.preventDefault();},true);
  addEventListener('resize',()=>{if(DC3.on)setTimeout(()=>{DC3.lim=dc3Cam();cine.cam.x=DC3.lim.x;cine.cam.z=DC3.lim.z;},120);});
  $('btnDecor').addEventListener('click',v=>{v.stopImmediatePropagation();dc3Open();},true);
  let was=null;setInterval(()=>{const c=dc3Can();document.body.classList.toggle('dc3can',c);document.body.classList.toggle('dc3not',!c);if(DC3.on){const p=PLACE.on;if(p!==was){was=p;dc3Paint();}dc3Did();}},200);}
// "You are standing there": you're not, you've stepped out of the picture
{const _v=placeValid;placeValid=function(){if(!DC3.on)return _v.apply(this,arguments);const x=P.x;P.x=1e5;try{return _v.apply(this,arguments);}finally{P.x=x;}};}
// after dark, for a look: the hour only as far as the picture goes, and without the light in your hand
{const _r=render;render=function(){if(!DC3.on)return _r.apply(this,arguments);const h=S.hour,sp=sputT;sputT=1;if(DC3.night)S.hour=22.4;else if(S.hour>18||S.hour<7)S.hour=12;try{return _r.apply(this,arguments);}finally{S.hour=h;sputT=sp;}};}
// the grid over the floor, and where a tap would go
{const _d=lifeDrawables;lifeDrawables=function(D){_d.apply(this,arguments);if(!DC3.on)return;const R=S.room?ROOMS[S.room]:null,t=performance.now();
  if(R)D.push({z:R.oz-9,mind:1,draw(){ctx2.fillStyle='rgba(255,236,190,.09)';const X=Math.round(sx(R.ox)),Y=Math.round(sz(R.oz));for(let i=0;i<=R.w*2;i++)ctx2.fillRect(X+i*16,Y,1,R.d*PPM-10);for(let j=0;j<R.d*2;j++)ctx2.fillRect(X,Y+j*16,R.w*PPM,1);}});
  const box=(x,y,w,h)=>{const a=.45+.3*Math.sin(t/260);ctx2.strokeStyle=`rgba(255,224,138,${a})`;ctx2.lineWidth=1;ctx2.strokeRect(Math.round(x)+.5,Math.round(y)+.5,Math.round(w)-1,Math.round(h)-1);};
  D.push({z:1e4,mind:1,draw(){const A=DC3.pat,s=DC3.sel;if(R&&A&&A.kind==='paper'){const n=dc3N(S.room),Y=sz(R.oz)-(SPR[R.baseShell||R.shell]||{top:100}).top;for(let i=0;i<n;i++)box(sx(R.ox+R.w*i/n)+1,Y+9,R.w*PPM/n-2,58);}else if(R&&A&&A.kind==='win'&&A.id!=='mcloth'&&A.id!=='dbell')for(const x of nt3Wins(S.room))box(sx(R.ox+x)-23,sz(R.oz)-87,46,54);else if(R&&A&&A.id==='mcloth'){const m=nt3Mirror(S.room);if(m)box(sx(m.x)-14,sz(m.z)-32,28,36);}
    if(s&&s.o){const m=SPR[s.o.spr];if(m)box(sx(s.o.x)-m.ax-2,sz(s.o.z)-m.ay-2,m.fw+4,m.fh+4);}else if(s&&s.w!=null)box(sx(R.ox+nt3Wins(S.room)[s.w])-23,sz(R.oz)-87,46,54);}});};}
{const _lg=loadGame;loadGame=function(){const r=_lg.apply(this,arguments);try{dc3Out();setTimeout(dc3Out,2500);}catch(e){console.error('decorate',e);}return r;};}
}
/* ================= chapter 2, "Eleven foot four" (docs/script/CH02.md, ch2_nell_mend): Nell mends the house, and Decorate opens. nt3S().mend = {s,n}
   s 0 she measures your wall (from day 4, every other morning)  1 twenty planks by the ladder  2 she works, two nights  3 the scaffold's down
   4 put something on the wall  5 done. Notices: house {k:'mend', s}. It never gets worse for waiting ================= */
const NM3={at:[2.5,-8.55],pile:[5.15,-8.75],lad:[4.45,-9.2],n:20};
function nm3S(){const s=nt3S();if(!s.mend)s.mend={s:0,n:0};return s.mend;}
const nm3Story=()=>typeof st3Has==='function'&&st3Has();
const nm3Here=()=>{const m=nm3S();return S.hour>=(m.s===3?6:7)&&S.hour<17.5&&(m.s===0?S.day>=4&&S.day%2===0&&(!nm3Story()||st3Is('ch2'))&&houseTier()<1:m.s===3);};
function nm3Go(n){const m=nm3S();m.s=n;v3Tell('house',{k:'mend',s:n});try{saveGame(true);}catch(e){}}
function nm3Put(){const n=npcById('nell');if(!n)return;if(nm3Here()&&!S.room&&(!S.bound)){if(nm3Story()){if(!ST3.cast.nell)st3Put('nell',NM3.at[0],NM3.at[1],'N',{n3:1});}else{n.x=NM3.at[0];n.z=NM3.at[1];n.vis=true;n.loc='v3';n.route=null;}NM3.on=true;}
  else if(NM3.on){NM3.on=false;if(nm3Story()){if(ST3.cast.nell&&ST3.cast.nell.n3)st3Off('nell');}else{n.loc=null;n.target=null;}}}
// what she says: her lines in the script, as written
function nm3Talk(n){if(!NM3.on||!n||!n.def||n.def.id!=='nell'||S.room||typeof tk3Say!=='function')return false;const m=nm3S(),w='nell';faceTo(n.x,n.z);n.dir=dirOf(P.x-n.x,P.z-n.z);
  if(m.s===0){tk3Say([{t:'Her tape’s along your wall.'},{w,t:'“Eleven foot four. Eleven foot four. Hold that end.”'},{c:[['“Good morning.”',[{w,t:'“Is it? Hold it higher.”',x:'happy'}]],['“Why are you measuring my house?”',[{w,t:'“Because it was eleven foot four last year as well. I like to be sure.”'}]]]},
      {w,t:'“He paid me for this roof in September. Then he wouldn’t let me on it. After the Harvest, he said.”'},{w,t:'“Well, it leaks now. Twenty planks. Twenty. I’ll start tomorrow.”',x:'happy'}],()=>{nm3Go(1);SFX.page&&SFX.page();});return true;}
  if(m.s===3){tk3Say([{w,t:'“There. Now it’s a house. Put your things where you like them.”',x:'happy'},{w,t:'“Shingles by your chimney are worn down. Smooth. Like a doorstep gets.”',x:'think'},{t:'She winds in the tape.'},{w,t:'“Crows, I expect. Heavy ones.”',x:'think'}],()=>{nt3S().deco=1;if(sto3Fits('N:calendar')){sto3Give('N:calendar',1);syncSlots();renderHotbar();}nm3Go(4);
      toast('There was a calendar behind the old paper. It’s in your bag.',3);});return true;}return false;}
function nm3Stack(){const m=nm3S(),left=NM3.n-m.n,a=Math.min(left,inv('plank'));if(a)takeInv('plank',a);const b=a<left?sto3Take('plank',left-a):0,k=a+b;if(!k){SFX.deny();toast('You’ve no planks. Grandpa’s workbench saws them: set some going.',2.6);return;}
  m.n+=k;startAnim&&startAnim('grab',.35,null,()=>{});for(let i=0;i<Math.min(3,k);i++)setTimeout(()=>SFX.thud&&SFX.thud(0,.3),i*110);burst(NM3.pile[0],NM3.pile[1]-.2,8,'#c8a070',1,.5,2);syncSlots();
  if(m.n<NM3.n){toast(`${m.n} of ${NM3.n}.`,1.4);return;}S.house.build={tier:1,done:S.day+2};nm3Go(2);toast('Twenty. She’ll start in the morning.',2.6);}
// is there something on a wall: a thing hung there, a pair of curtains, or a paper you chose
const nm3Hung=()=>sto3Things().some(T=>T.room==='cabin'&&STO3_DEF[T.k]&&STO3_DEF[T.k].wall)||dc3Walls('cabin').some(p=>p!=='orig')||nt3Has('cabin','c')||nt3Has('cabin','s');
// a rebuilt room has a few more of its own things in it: anything of yours they'd stand on steps aside. Nothing is lost
function nm3Fit(){const R=ROOMS.cabin;for(const T of sto3Things()){const d=STO3_DEF[T.k];if(T.room!=='cabin'||!d||d.wall||d.flat||!STO3.made.has(T.id))continue;sto3Unbuild(T);const [w,dd]=d.fp,bad=(x,z)=>x-w/2<R.ox+.15||x+w/2>R.ox+R.w-.15||z-dd<R.oz+.45||z>R.oz+R.d-.3||Math.abs(x-R.ox-R.door)<1&&z>R.oz+R.d-1.4||rects.some(r=>r.x1>x-w/2+.05&&r.x0<x+w/2-.05&&r.z1>z-dd+.05&&r.z0<z-.05);
    if(bad(T.x,T.z)){let b=null,bd=1e9;for(let i=1;i<R.w*4;i++)for(let j=2;j<R.d*4;j++){const x=R.ox+i/4,z=R.oz+j/4,q=Math.hypot(x-T.x,z-T.z);if(q<bd&&!bad(x,z)){bd=q;b=[x,z];}}if(b){T.x=b[0];T.z=b[1];}}sto3Build(T);}dc3Glow();}
if(V3.on){
DC3_NELL[0]='“Put your things where you like them.”';
setInterval(()=>{try{if(S.mode!=='play'||S.paused)return;nm3Put();const m=nm3S();if(m.s===2&&!S.house.build&&houseTier()>=1)nm3Go(3);if(m.s<3&&houseTier()>=1&&!S.house.build&&m.s!==2)m.s=5;
    if(m.s===4&&!DC3.on&&nm3Hung()){nm3Go(5);try{addFriend('nell',60);}catch(e){}SFX.harvest&&SFX.harvest();toast('It’s your house now. Nell’s counter will do the rest, when you want it.',3.2);}}catch(e){if(!NM3.err){NM3.err=1;console.error('mend',e);}}},400);
{const _t=talk;talk=function(n){return nm3Talk(n)||_t.apply(this,arguments);};}
// her note on the table is today's: here she tells you herself
{const _o=openNote;openNote=function(h2){if(nm3S().s>=2&&typeof h2==='string'&&h2.includes(HOUSE_TIERS[1].done))return;return _o.apply(this,arguments);};}
{const _h=houseApply;houseApply=function(){const r=_h.apply(this,arguments);try{nm3Fit();}catch(e){console.error('mend',e);}return r;};}
{const _r=houseRow;houseRow=function(){const r=_r.apply(this,arguments);if(houseTier()>=1||S.house.build)return r;return {k:'house',name:'The farmhouse: mend it',desc:nm3S().s===1?`She’s waiting on the planks. ${nm3S().n} of ${NM3.n}.`:'“I’ll come and measure it first,” she says. “Measure it first.”',price:0,can:false,btn:'Later',why:'Nell comes by your yard in the morning.'};};}
interact.unshift({x:NM3.pile[0],z:NM3.pile[1]+.3,r:1.3,v3:1,on:()=>!S.room&&nm3S().s===1,label:()=>`Stack the planks (${nm3S().n} of ${NM3.n})`,ok:()=>true,act:nm3Stack});
if(typeof ST3_CH2!=='undefined'){const _c=ST3_CH2;ST3_CH2=()=>{const m=nm3S(),to=(q,rm)=>typeof st3To==='function'?st3To({x:q[0],z:q[1]},rm):{x:q[0],z:q[1]};
  if(m.s===1)return ['Eleven foot four',`Twenty planks for Nell. Stack them by the ladder. (${m.n} of ${NM3.n})`,to(NM3.pile)];if(m.s===2)return ['Eleven foot four','Let Nell work. The order book says who else is waiting.',null];if(m.s===3&&NM3.on)return ['Eleven foot four','The scaffold’s down. See what Nell says.',to(NM3.at)];
  if(m.s===4)return ['Eleven foot four','Put something on the wall. Decorate, in the house.',to([ROOMS.cabin.ox+3,ROOMS.cabin.oz+2],'cabin')];return _c();};}
// ---------------------------------------------------------------- the ladder, the planks as you stack them, and the scaffold while she works (drawn here until the art comes)
{const _d=lifeDrawables;lifeDrawables=function(D){_d.apply(this,arguments);if(S.room||S.mode==='title')return;const m=nm3S(),B=S.house&&S.house.build;if(!(m.s===1||m.s===2&&B)||!onScreen(3,-9,260))return;const F=(x,y,w,h,c)=>{ctx2.fillStyle=c;ctx2.fillRect(x|0,y|0,w,h);};
  D.push({z:NM3.pile[1],mind:1,draw(){const X=Math.round(sx(NM3.pile[0]))-22,Y=Math.round(sz(NM3.pile[1]));F(X-1,Y-2,46,3,'rgba(20,12,6,.35)');for(let i=0;i<m.n;i++){const r=i>>2,c=i%4,x=X+c*11+(r%2?1:0),y=Y-4-r*4;F(x,y,11,4,NT3_K);F(x+1,y,9,3,i%3?'#b8824a':'#a8733e');F(x+1,y,9,1,'#d8a868');F(x+3+(i*3)%4,y+1,3,1,'#8a5a30');}if(!m.n)for(let i=0;i<2;i++){F(X+6+i*24,Y-3,7,4,NT3_K);F(X+7+i*24,Y-3,5,3,NT3_A);}}});
  D.push({z:NM3.lad[1]+.02,mind:1,draw(){const X=Math.round(sx(NM3.lad[0])),Y=Math.round(sz(NM3.lad[1])),H=118,px=(y,o)=>X+o-Math.round(y*.1);for(let y=0;y<H;y+=2)for(const o of [0,13]){F(px(y,o)-1,Y-y-2,5,2,NT3_K);F(px(y,o),Y-y-2,3,2,NT3_B);}for(let y=8;y<H-4;y+=10){F(px(y,3),Y-y-1,11,4,NT3_K);F(px(y,3),Y-y,11,2,'#c89a5c');}}});
  if(m.s===2&&B&&S.day>B.done-2)D.push({z:-9.32,mind:1,draw(){const X0=Math.round(sx(1.15)),X1=Math.round(sx(4.35)),Y=Math.round(sz(-9.25)),H=146;for(let i=0;i<4;i++){const x=Math.round(X0+(X1-X0)*i/3);F(x-2,Y-H,6,H,NT3_K);F(x-1,Y-H,4,H,NT3_A);F(x-1,Y-H,1,H,NT3_B);}
    for(const y of [Y-62,Y-116]){F(X0-7,y-1,X1-X0+16,7,NT3_K);F(X0-6,y,X1-X0+14,5,NT3_B);F(X0-6,y,X1-X0+14,1,'#e0b478');for(let x=X0+8;x<X1;x+=22)F(x,y,1,5,NT3_C);}for(let s=0;s<54;s++){F(X0+2+s*.55,Y-62-s,2,2,NT3_C);F(X1-2-s*.55,Y-62-s,2,2,NT3_C);}}});};}
v3Part('night');}
