/* ================= the rebuild (?v3=1): the benches and their one screen (docs/SYSTEMS_V2.md §2-5 and §11.1).
   - A BENCH is a person's trade: Grandpa's workbench, the stove, Ezra's farm bench, Gideon's forge (bars, fittings, blades), Nell's
     carpenter's bench, Agnes's lamp bench, Iris's sewing table. The screen: recipe cards with tabs, a search and "can make" first; what
     the picked one needs and where it is; then Set it going (the bench works by itself in game time, three at a time, and keeps what's done
     until you touch it), or, for what needs no bench, Make it (done at once).
   - BY HAND only where a game stayed (BN3_PLAY; docs/MINIGAMES_V3.md): sawing at Grandpa's bench, dough at the stove, Ezra's block. Done now, and as
     good as you did it. Everywhere else a thing gets better with practice (bn3Stars): how many of it you've made.
   - Everything it needs comes from the bag first, then from any chest on the farm (store3.js).
   - Calls: bn3Teach(id) opens a bench ('farm','furnace','lamp','furn','armor'), bn3Knows(id), bn3Stands() (Grandpa's bench has its leg),
     bn3New(vendor,def) adds a recipe. Notices: craft {item,n,by}, lesson {id}.
   A making runs on a tray of its own (bn3Run): only its ingredients are on it, so whatever is on it afterwards is what was made. ================= */
const BN3={open:null,v:'',k:'',n:1,tab:0,q:'',can:false,az:false,busy:false,run:false,away:false,img:{},rows:[],extra:'',quality:0,R:{}};
const BN3_SLOTS=3;
const BN3_B={
  work:{name:'Grandpa’s workbench',sub:'“Measure once, swear twice.”',art:'in_bench',tabs:[['Workshop',['b_work','craft']],['Benches',['b_kit']]]},
  stove:{name:'The stove',who:'ida',sub:'“Taste it. Then decide what it wants.”',art:'in_stove',tabs:[['Food',['cook'],r=>!/^dye_/.test(r.k)],['Dyes',['cook'],r=>/^dye_/.test(r.k)]]},
  farm:{name:'Farm bench',who:'ezra',sub:'“Nobody in this valley makes scarecrows.”',art:'bench_farm',tabs:[['',['b_farm']]]},
  furnace:{name:'The forge',who:'gideon',sub:'“Leave it. Tuesday.”',art:'furnace',tabs:[['Metal',['b_furnace']],['Fittings',['b_forge']],['Blades',['b_weapon']]]},
  furn:{name:'Carpenter’s bench',who:'nell',sub:'“Measure twice. Three times if it’s a box.”',art:'bench_furn',tabs:[['Furniture',['b_furn']],['Fittings',['b_carp']]]},
  lamp:{name:'Lamp bench',who:'agnes',sub:'“The lamp gets changed. The light doesn’t.”',art:'bench_press',tabs:[['',['b_lamp']]]},
  armor:{name:'Sewing table',who:'iris',sub:'“You’ve no curtains. I could see you eating toast from the road.”',art:'in_sewmachine',tabs:[['Cloth',['b_sew']],['Clothes',['b_armor']]]},
  brew:{name:'Brew kettle',who:'hollis',sub:'Crack it, mash it, boil it. Then a keg.',art:'bench_brew',tabs:[['',['b_brew']]]},
  press:{name:'Fruit press',who:'hollis',sub:'The oak is stained purple to the grain.',art:'bench_press',tabs:[['',['b_press']]]},
  still:{name:'Copper still',who:'hollis',sub:'Keep it just under the boil.',art:'bench_still',tabs:[['',['b_still']]]},
  butcher:{name:'Butcher’s block',who:'ezra',sub:'“Treat ’em kind. Right to the end.”',art:'bench_butcher',tabs:[['',['b_butcher']]]}};
const BN3_OF={};for(const b in BN3_B)for(const [,vs] of BN3_B[b].tabs)for(const v of vs)BN3_OF[v]=b;
// who hands each bench over; [person, their name, the first day they'll do it if the story hasn't by then, the kit is a present]
const BN3_WHO={farm:['ezra','Ezra',2],furnace:['gideon','Gideon',2],lamp:['agnes','Agnes',4,1],furn:['nell','Nell',4,1],armor:['iris','Iris',4,1],butcher:['ezra','Ezra',4],brew:['hollis','Hollis',8],press:['hollis','Hollis',8],still:['hollis','Hollis',8]};
// how long one takes when the bench does it by itself, in hours
const BN3_H={cook:.5,craft:.5,b_furnace:1,b_weapon:3,b_armor:3,b_furn:3,b_farm:1,b_brew:2,b_press:1,b_still:3,'b_furn:piano':8,'b_furn:clock':4,'b_furn:rug':2,'b_furn:candles':1,'b_furn:pumpkin':1,'b_furn:chair':2,'b_furn:shelf':2,'b_furnace:ch':.5};
// what you can still do with your own hands, and what that's called
const BN3_PLAY={'b_work:leg':'saw','b_work:plank':'saw','b_work:chest':'saw','cook:pie':'knead','cook:cornbread':'knead','cook:carrot_cake':'knead','b_butcher:hen':'butcher','b_butcher:cow':'butcher'};
const bn3Play=(key,b)=>{const B=BN3_B[b||BN3.open];return B&&B.by?B.by[key]:BN3_PLAY[key];};   // (by: a place where everything is made by hand, as at Gideon's anvil: smith3.js)
const BN3_ONE=new Set(['b_weapon','b_armor','b_butcher']),BN3_HAND=new Set(['b_butcher']);
const BN3_FROM={wood:'Trees, stumps and the woodpile',stone:'Rocks, and the quarry',fiber:'Weeds and long grass',copper:'The quarry',iron:'Deeper in the quarry',coal:'The quarry, or burn wood at the forge',plank:'Grandpa’s workbench',nails:'The forge, or Coyle’s',
  copper_bar:'The forge',iron_bar:'The forge',lamp_oil:'The lamp bench, or Coyle’s',candle:'The lamp bench',cloth:'The sewing table',rope:'Grandpa’s workbench',egg:'The hen house',milk:'The cows',mushroom:'The woods',fish:'Any water',butter:'The stove',hide:'The butcher’s block',beef:'The butcher’s block',poultry:'The butcher’s block',mc_flour:'Coyle’s'};
const BN3_NAME={'b_farm:spr':'sprinkler'};
function bn3S(){const V=v3S();if(!V.bench||typeof V.bench!=='object')V.bench={};const s=V.bench;for(const k of ['q','shelf','know','seen','made'])if(!s[k]||typeof s[k]!=='object')s[k]={};if(!s.n)s.n=1;return s;}
const bn3Now=()=>S.day*24+S.hour;
const bn3Stands=()=>!V3.on||!!bn3S().leg;
const bn3Knows=id=>!BN3_WHO[id]||!!bn3S().know[id]||!!(S.benches&&S.benches[id]);
const bn3Hm=h=>{const m=Math.max(5,Math.round(h*12)*5);return m<60?m+' min':(m/60|0)+' h'+(m%60?' '+m%60+' min':'');};
const bn3Now1=(v,r)=>BN3.away||!!(BN3_B[BN3.open]&&BN3_B[BN3.open].by)||BN3_HAND.has(v)||!!(r.d3&&r.d3.hand)||r.price>0;   // done at once, whoever does it
// practice: the first five of a thing come out one star, the next two, from the twentieth three. Only what has a price has stars (quality.js)
const bn3Star=n=>n>=19?3:n>=5?2:1,bn3Stars=(v,k)=>bn3Star(bn3S().made[v+':'+k]|0);
const bn3Graded=(v,r)=>{const o=r.d3&&r.d3.out,id=o?(o[0][0]==='I'?o[0].slice(2):''):({cb:'copper_bar',ib:'iron_bar',ch:'coal'})[r.k]||r.k;return !!id&&!!ITEMS[id]&&sellPrice(id)>0;};
const bn3Hours=(v,r)=>r.d3&&r.d3.h||BN3_H[v+':'+r.k]||(/^dye_/.test(r.k)?1:BN3_H[v])||1;
// ---------------------------------------------------------------- what a recipe needs, by the names store3.js uses
function bn3Needs(v,r){const o=[];if(r.n3){for(const k in r.n3)o.push([k,r.n3[k]]);return o;}
  if(r.need)for(const k in r.need)o.push(['I:'+k,r.need[k]]);
  if(v==='cook'){const rc=RECIPES.find(x=>x[0]===r.k);if(rc)for(const k in rc[1])o.push(['P:'+k,rc[1][k]]);
    if(/^dye_/.test(r.k)&&typeof DYE!=='undefined'){const D=DYE[r.k.slice(4)];if(D&&D.from&&!(r.produce&&r.produce[D.from]))o.push(['P:'+D.from,D.n]);else if(D&&D.item&&!(r.need&&r.need[D.item]))o.push(['I:'+D.item,D.n||1]);}}
  if(r.k==='ts')o.push(['P:turnip',1]);if(r.k==='ps'||(v==='b_furn'&&r.k==='pumpkin'))o.push(['P:pumpkin',1]);
  if(r.produce)for(const k in r.produce)o.push(['P:'+k,r.produce[k]]);return o;}
const bn3Is=(key,want)=>key===want||(want[0]==='P'&&key.startsWith(want+'~'));   // 'fish' is any fish
const bn3InBag=key=>{const id=sto3Id(key),t=key[0];return t==='I'?inv(id):t==='P'?basketCount(id):t==='S'?(S.seeds[id]|0):sto3Have(key);};
function bn3InChests(key){const o=[];for(const T of sto3Boxes()){let n=0;for(const q of T.s||[])if(q&&bn3Is(q.key,key))n+=q.n;if(n)o.push([sto3Name(T),n]);}return o;}
const bn3Have=key=>bn3InBag(key)+bn3InChests(key).reduce((a,q)=>a+q[1],0);
function bn3Look(key){const id=sto3Id(key),t=key[0];if(t==='I'){const d=ITEMS[id]||{name:id};return {name:d.name,icon:d.icon||id};}if(t==='P')return {name:(PRODUCE_NAMES&&PRODUCE_NAMES[id])||id,icon:id};
  if(t==='N'){const d=STO3_DEF[id]||{name:id};return {name:d.name,icon:d.icon||d.spr};}const it=itemInfo(key);return it?{name:it.name,icon:it.icon}:{name:id+(t==='S'?' seeds':''),icon:t==='S'?'seed_'+id:id};}
// the rows as they'd be with every chest's things in the bag
function bn3View(fn){const o={inv:S.inv,basket:S.basket,seeds:S.seeds,slots:S.slots};S.inv=Object.assign({},S.inv);S.basket=S.basket.slice();S.seeds=Object.assign({},S.seeds);S.slots=S.slots.slice();
  for(const T of sto3Boxes())for(const q of T.s||[]){if(!q)continue;const id=sto3Id(q.key),t=q.key[0];if(t==='I')S.inv[id]=(S.inv[id]||0)+q.n;else if(t==='S')S.seeds[id]=(S.seeds[id]||0)+q.n;else if(t==='P'){const [kind,sp]=id.split('~');for(let i=0;i<q.n;i++)S.basket.push((q.b||[])[i]||{kind,sp,value:1});}}
  try{return fn();}finally{Object.assign(S,o);}}
// one recipe's state: {st:'ok'|'need'|'lock'|'done', why, needs:[[key,n,have]], max}
function bn3State(v,r){const needs=bn3Needs(v,r).map(([k,n])=>[k,n,bn3Have(k)]),miss=needs.filter(q=>q[2]<q[1]),one=BN3_ONE.has(v)||(r.d3&&r.d3.one),o={needs,max:0,one};
  if(r.lock3){o.st='lock';o.why=r.lock3;return o;}if(r.locked){o.st='lock';o.why=`${skName(r.locked[0])} level ${r.locked[1]}`;return o;}
  o.max=Math.min(one?1:20,...needs.map(q=>Math.floor(q[2]/q[1])));if(!needs.length)o.max=one?1:20;if(v==='b_farm'&&r.k==='spr')o.max=Math.min(o.max,4-(S.sprinklers||0)-bn3Queued(v,r.k));
  if(one&&bn3Queued(v,r.k)){o.st='done';o.why='On the bench now';return o;}
  if(miss.length){o.st='need';o.why='Needs '+(miss[0][1]-miss[0][2])+' '+bn3Look(miss[0][0]).name.toLowerCase();return o;}
  if(!r.can||o.max<1){o.st='done';o.why=r.why3||(typeof u37Why==='function'&&u37Why(v,r))||'Not now';o.max=0;return o;}
  if(r.price&&S.coins<r.price){o.st='need';o.why=`${r.price} coins`;return o;}o.st='ok';return o;}
const bn3Icon=(v,r)=>r.d3&&r.d3.icon||craftIcon(v,r);
// ---------------------------------------------------------------- paying: the bag first (the plainest, the cheapest), then the chests
function bn3Pay(needs){const out=[];for(const [key,n] of needs){let left=n;const id=sto3Id(key);
    if(key[0]==='P'){const A=S.basket.filter(b=>bMatch(b,id)).sort((a,b)=>(a.value||0)-(b.value||0)).slice(0,left);for(const b of A){S.basket.splice(S.basket.indexOf(b),1);out.push({key:'P:'+b.kind+(b.sp?'~'+b.sp:''),n:1,b:[b]});}left-=A.length;}
    else{const L=sto3Out(key,left);if(L.n)out.push(L);left-=L.n;}
    for(const T of sto3Boxes())for(let i=0;i<(T.s||[]).length&&left>0;i++){const q=T.s[i];if(q&&bn3Is(q.key,key)){const L=sto3Lift(T,i,left);left-=L.n;out.push(L);}}}
  syncSlots();return out;}
// ---------------------------------------------------------------- making n of a recipe on a tray of its own: the loads that come off it
function bn3Run(v,k,q,pieces,by){const F=['inv','basket','seeds','iq','furnBag','benchBag','slots'],R={},bag=sto3S().bag,tw=toast,ws=window.setTimeout,sf={},words=[];let made=0;for(const f of F)R[f]=S[f];
  const zero=o=>{const r={};for(const i in o)r[i]=0;return r;};S.inv=zero(R.inv);S.basket=[];S.seeds=zero(R.seeds);S.iq={};S.furnBag=[];S.benchBag=[];S.slots=new Array(Math.max(36,R.slots.length)).fill(null);sto3S().bag={};
  toast=t=>{words.push(String(t));};window.setTimeout=(f,ms,...a)=>ws(()=>{const t=toast;toast=()=>{};try{if(typeof f==='function')f(...a);}finally{toast=t;}},ms);for(const n in SFX){sf[n]=SFX[n];SFX[n]=()=>{};}
  BN3.run=true;BN3.quality=q;BN3.extra='';const out=[];
  try{for(const p of pieces)for(const L of p)sto3In(L);
    for(let i=0;i<pieces.length;i++){const r=vendors[v].rows().find(x=>x.k===k);if(!r||!r.can)break;finishCraft(v,r,q);made++;}
    for(const i in S.inv)if(S.inv[i]>0){const L={key:'I:'+i,n:S.inv[i]},g=S.iq[i];if(g&&g[1]+g[2]+g[3])L.q=g.slice(0,4);out.push(L);}
    const P={};for(const b of S.basket){const key='P:'+b.kind+(b.sp?'~'+b.sp:'');(P[key]||(P[key]={key,n:0,b:[]})).b.push(b);P[key].n++;}out.push(...Object.values(P));
    for(const i in S.seeds)if(S.seeds[i]>0)out.push({key:'S:'+i,n:S.seeds[i]});for(const [t,A] of [['F',S.furnBag],['K',S.benchBag]]){const c={};for(const i of A)c[i]=(c[i]||0)+1;for(const i in c)out.push({key:t+':'+i,n:c[i]});}
    const b=sto3S().bag;for(const i in b)if(b[i]>0)out.push({key:'N:'+i,n:b[i]});
  }finally{Object.assign(S,R);sto3S().bag=bag;toast=tw;window.setTimeout=ws;for(const n in sf)SFX[n]=sf[n];BN3.run=false;syncSlots();}
  // at a bench, how good it is comes from how many you've made
  const T=bn3S().made,K=v+':'+k,was=T[K]|0;if(by!=='hand')for(const L of out){const id=sto3Id(L.key);if(L.key[0]!=='I'||!L.q||!(sellPrice(id)>0))continue;L.q=[0,0,0,0];for(let i=0;i<L.n;i++)L.q[bn3Star(was+Math.floor(i*made/L.n))]++;}
  T[K]=was+made;
  let bonus=BN3.extra;for(const w of words){const m=/(Enough for two\.|A spare one[^.]*\.|Not a scrap wasted[^.]*\.)/.exec(w);if(m){bonus=m[1];break;}}
  if(made){const d=BN3.R[v]&&BN3.R[v].find(x=>x.k===k),L=out.find(l=>d&&d.out&&l.key===d.out[0])||out.find(l=>l.key==='I:'+k)||null;
    v3Tell('craft',{item:d&&d.item||BN3_NAME[v+':'+k]||(L?sto3Id(L.key):k),n:L?L.n:made,k,v,by:by||'bench'});}
  return {made,out,bonus,star:bn3Star(was+Math.max(0,made-1)),up:made&&bn3Star(was+made)>bn3Star(was)&&out.some(L=>L.q)?bn3Star(was+made):0};}
// into the bag; what won't fit waits on the bench
function bn3Give(b,loads){const left=[],got=[];for(const L of loads){if(sto3Fits(L.key)){sto3In(L);got.push(L);}else left.push(L);}const s=bn3S();if(left.length)s.shelf[b]=(s.shelf[b]||[]).concat(left);updateHud&&updateHud();if(typeof renderHotbar==='function')renderHotbar();return {got,left};}
const bn3Words=A=>A.map(L=>bn3Look(L.key).name+(L.n>1?' ×'+L.n:'')).join(', ');
// ---------------------------------------------------------------- the queue: one after another, three to a bench. {id,v,k,name,icon,n,s,per,p:[loads of each piece]}
const bn3Q=b=>bn3S().q[b]||(bn3S().q[b]=[]);
const bn3Shelf=b=>bn3S().shelf[b]||[];
const bn3Queued=(v,k)=>bn3Q(BN3_OF[v]).filter(e=>e.v===v&&e.k===k).reduce((a,e)=>a+e.n,0);
const bn3Ready=e=>Math.max(0,Math.min(e.n,Math.floor((bn3Now()-e.s)/e.per+1e-6)));
const bn3Left=e=>e.s+e.per*e.n-bn3Now();
const bn3Any=b=>bn3Shelf(b).length>0||bn3Q(b).some(e=>bn3Ready(e)>0);
function bn3Start(v,r,n){const b=BN3_OF[v],Q=bn3Q(b);if(Q.length>=BN3_SLOTS)return false;const p=[],needs=bn3View(()=>bn3Needs(v,vendors[v].rows().find(x=>x.k===r.k)));for(let i=0;i<n;i++)p.push(bn3Pay(needs));
  const l=Q[Q.length-1],s=Math.max(bn3Now(),l?l.s+l.per*l.n:0);Q.push({id:bn3S().n++,v,k:r.k,name:r.name,icon:bn3Icon(v,r),n,s,per:bn3Hours(v,r),p});return true;}
// everything that's done comes off at once (or one job's worth)
function bn3Collect(b,id){const s=bn3S(),Q=bn3Q(b),got=[];let left=0,up=0;const old=bn3Shelf(b);if(old.length&&!id){delete s.shelf[b];const g=bn3Give(b,old);got.push(...g.got);left+=g.left.length;}
  for(const e of Q.slice()){if(id&&e.id!==id)continue;const n=bn3Ready(e);if(!n)continue;const P=e.p.splice(0,n);e.n-=n;e.s+=n*e.per;if(e.n<=0)Q.splice(Q.indexOf(e),1);
    const r=bn3Run(e.v,e.k,.5,P),g=bn3Give(b,r.out);up=r.up||up;got.push(...g.got);left+=g.left.length;if(!r.out.length&&r.made)got.push({key:'I:none',n:1,name:e.name});}
  const m={};for(const L of got){const n=L.name||bn3Look(L.key).name;m[n]=(m[n]||0)+L.n;}const txt=Object.keys(m).map(n=>n+(m[n]>1?' ×'+m[n]:'')).join(', ');
  if(txt||left)toast((txt?txt+'.':'')+(up?` You’ve the knack of it: ${'★'.repeat(up)} from now on.`:'')+(left?(txt?' ':'')+'Your bag is full: the rest waits on the bench.':''),2.4);
  if(txt){SFX.harvest&&SFX.harvest();A.tone&&A.tone(523,.12,'triangle',.05,{slide:784});const p=bn3Pos(b);if(p){burst(p.x,p.z-.3,14,'#ffe0a0',1.3,.6,2);}}else if(left)SFX.deny();return !!txt||left>0;}
function bn3Cancel(b,id){const Q=bn3Q(b),i=Q.findIndex(e=>e.id===id);if(i<0)return;if(bn3Ready(Q[i]))bn3Collect(b,id);const j=Q.findIndex(e=>e.id===id);if(j<0)return;const e=Q[j];Q.splice(j,1);bn3Give(b,e.p.flat());
  let t=j?Q[j-1].s+Q[j-1].per*Q[j-1].n:bn3Now();for(let k=j;k<Q.length;k++){Q[k].s=Math.max(bn3Now(),t);t=Q[k].s+Q[k].per*Q[k].n;}SFX.page&&SFX.page();}
// ---------------------------------------------------------------- where a bench is, and touching it
function bn3Pos(b){if(b==='stove'){const it=BN3.stove&&interact.includes(BN3.stove)?BN3.stove:interact.find(i=>{try{return i.label&&i.label()==='Cook';}catch(e){return false;}});BN3.stove=it||null;return it?{x:it.x,z:it.z-.5,room:ROOMS.cabin&&it.x>=ROOMS.cabin.ox-1?'in':null,h:52}:null;}
  const p=BENCH_POS[b];return p&&S.benches[b]?{x:p.x,z:p.z,h:(SPR[(BN3_B[b]||{}).art]||{fh:60}).fh}:null;}
function bn3Use(b){if(bn3Any(b)){bn3Collect(b);return;}bn3Open(b);}
const bn3Label=b=>bn3Any(b)?'Collect':b==='work'?'Workbench':b==='furnace'?'Forge':BN3_B[b].name;
// ---------------------------------------------------------------- opening a bench: what the story does, or its person when you ask
function bn3Teach(id,quiet){if(!BN3_WHO[id]||bn3S().know[id])return false;bn3S().know[id]=1;const w=BN3_WHO[id],nm=BN3_B[id].name.toLowerCase().replace(/^the /,'');
  if(w[3]&&!S.benches[id]&&!S.benchBag.includes(id)){S.benchBuilt[id]=true;bn3Give('work',[{key:'K:'+id,n:1}]);if(!quiet)toast(`${w[1]} gives you a ${nm}. Hold it and set it down on the farm.`,3.4);}
  else if(!quiet)toast(`${w[1]} shows you how a ${nm} goes together. Build it at Grandpa’s workbench.`,3.4);
  SFX.note&&SFX.note(659,.05);v3Tell('lesson',{id:'bench_'+id});return true;}
// asked face to face, once the day has come and the story hasn't done it first
function bn3Ask(id){const s=bn3S();if(id==='hollis'&&inv('jack')>0){takeInv('jack',1);addInv('nails',30);SFX.coin&&SFX.coin();toast('Hollis turns his jack over twice. He gives you a tin of 30 nails for it.',3.2);v3Tell('lesson',{id:'workbench'});return true;}
  if(s.story)return false;for(const b in BN3_WHO){const w=BN3_WHO[b];if(w[0]===id&&S.day>=w[2]&&!bn3Knows(b))return bn3Teach(b);}return false;}
// ---------------------------------------------------------------- adding recipes: {k,name,desc,icon,n:{key:n},out:[key,n],h,sp (a good one leaves a spare),one:()=>had already,hand,on:()=>shown,lock:()=>why not yet,fx(),item}
function bn3New(v,d){(BN3.R[v]||(BN3.R[v]=[])).push(d);if(d.icon)CRAFT_ICON[d.k]=d.icon;if(d.mg){CG3_RECIPES[v+':'+d.k]={};MG4R[v+':'+d.k]={scene:d.mg[0],reveal:m4ico(d.icon||d.k),steps:d.mg.slice(1)};}}
function bn3Row(v,d){const l=d.lock&&d.lock(),had=d.one&&d.one();return {k:d.k,name:d.name,desc:d.desc,price:0,can:!had&&!l,lock3:l||undefined,why3:had?(typeof had==='string'?had:'You have one'):undefined,n3:d.n,d3:d,btn:'Make',
    buy(){for(const k in d.n)sto3Out(k,d.n[k]);if(d.out){let n=d.out[1]||1;if(d.sp&&BN3.quality>=.67&&rand()<(BN3.quality>=.95?.75:.4)){n+=d.sp===true?1:d.sp;BN3.extra='And a spare.';}sto3Give(d.out[0],n);}if(d.fx)d.fx();}};}
if(V3.on){
const PK=(k,name,sub)=>{BN3.R[k]=BN3.R[k]||[];vendors[k]={name,sub,rows:()=>BN3.R[k].filter(d=>!d.on||d.on()).map(d=>bn3Row(k,d))};CRAFT_VENDORS.add(k);};
for(const k of ['b_work','b_kit','b_forge','b_carp','b_lamp','b_sew'])PK(k,BN3_B[BN3_OF[k]].name,'');
CRAFT_VENDORS.add('b_butcher');
Object.assign(ITEMS,{nails:{name:'Nails',icon:'nails3',sell:1,desc:'Cut nails, a bit crooked. They hold.'},lamp_oil:{name:'Lamp oil',icon:'oil3',sell:9,desc:'A jar. It fills a lamp for the night, or your lantern when it runs dry.'},
  candle:{name:'Candle',icon:'candle3',sell:5,desc:'Tallow, hand dipped. It burns two nights.'},cloth:{name:'Cloth',icon:'cloth3',sell:7,desc:'A bolt of plain cloth, woven tight.'},
  jack:{name:'Hollis’s jack',icon:'jack3',desc:'Stamped H. PRUITT. It has been holding up Grandpa’s workbench. He’ll want it back.'},old_leg:{name:'Old bench leg',icon:'leg3',desc:'Broken at the knee. Thirty notches down one side. The last few are crooked.'}});
if(typeof cicoMake==='function'){
  cicoMake('nails3',p=>{for(const [x,y] of [[6,9],[12,5],[18,10],[23,6]]){p(x-2,y,6,2,'#a8b2bc');p(x-2,y+2,6,1,'#4a525c');p(x,y+3,2,14,'#7a8490');p(x,y+3,1,14,'#c4ccd4');p(x,y+17,1,3,'#5a626c');}});
  cicoMake('oil3',p=>{p(12,3,8,3,'#8a5a2a');p(12,3,8,1,'#c08a4a');p(13,6,6,3,'#b8d0c8');p(9,9,14,19,'#6a8a84');p(10,10,12,17,'#a8c4bc');p(10,14,12,13,'#d89a2a');p(10,14,12,2,'#f4cc60');p(11,10,2,16,'#f0f8f0');p(18,17,3,8,'#b0741a');p(9,28,14,1,'#3e544e');});
  cicoMake('candle3',p=>{p(15,3,2,3,'#ffe08a');p(14,5,4,4,'#f0a040');p(15,6,2,3,'#fff4c6');p(15,9,1,2,'#2a1a10');p(12,11,8,15,'#efe4c4');p(12,11,2,15,'#fffaea');p(18,12,2,14,'#c8b88c');p(11,13,2,5,'#efe4c4');p(8,26,16,3,'#8a6a2a');p(8,26,16,1,'#d8b45a');});
  cicoMake('cloth3',p=>{p(5,9,22,14,'#b8ac94');p(5,9,22,3,'#e4dac4');p(5,14,22,1,'#94886e');p(5,18,22,1,'#94886e');p(5,22,22,2,'#7a6e56');p(23,9,4,14,'#d0c4aa');p(24,11,2,10,'#94886e');p(5,9,1,14,'#f4ecd8');});
  cicoMake('jack3',p=>{p(5,24,22,4,'#4a2a22');p(5,24,22,1,'#a84a34');p(11,11,10,13,'#8a3626');p(11,11,3,13,'#c05a3e');p(18,11,3,13,'#5e2218');p(13,4,6,7,'#8a949e');p(13,4,2,7,'#c8d0d8');p(10,3,12,2,'#5a626c');p(21,15,8,2,'#7a8490');p(27,13,2,6,'#5a626c');});
  cicoMake('leg3',p=>{for(let i=0;i<22;i++){p(8+(i*.55|0),4+i,7,1,i%5===4?'#5a3618':'#8a5a30');p(8+(i*.55|0),4+i,2,1,'#b8824a');if(i%3===1)p(8+(i*.55|0),4+i,3,1,'#3a200e');}p(19,26,7,2,'#4a2a12');p(21,28,3,1,'#4a2a12');});}
// ---------------------------------------------------------------- the benches themselves: today's list, folded into the trades
{const at=k=>BENCHES.findIndex(b=>b[0]===k),w=at('weapon');if(w>=0)BENCHES.splice(w,1);
  const set=(k,spr,need,desc)=>{const i=at(k),e=[k,spr,BN3_B[k].name.replace(/^The f/,'F'),need,desc];if(i<0)BENCHES.push(e);else Object.assign(BENCHES[i],e);};
  set('work','in_bench',{},'It was his. Everything else on the farm starts on it.');set('farm','bench_farm',{plank:4,nails:10},'Feed, seed trays, sprinklers and crow rattles.');
  set('furnace','furnace',{stone:25,plank:4},'Bars, nails, hinges, lamp posts and bells.');set('furn','bench_furn',{plank:10,nails:10},'Furniture, shutters and cupboards.');
  set('armor','in_sewmachine',{plank:6,nails:8},'Cloth, curtains, mirror cloths and coats.');set('lamp','bench_press',{plank:6,nails:8},'Seeds into oil. Oil into light.');
  Object.assign(BENCH_FP,{work:[2.3,.6],lamp:[1.7,.6],armor:[1.2,.5]});for(const b in BN3_B)if(b!=='stove')CRAFT_ART['b_'+b]=BN3_B[b].art;}
RECIPE_WHERE.b_weapon=RECIPE_WHERE.b_furnace='the forge';RECIPE_WHERE.b_armor='the sewing table';RECIPE_WHERE.b_furn='the carpenter’s bench';
{const _p=vendors.plans.rows;vendors.plans.rows=()=>_p().filter(r=>!/^bench_/.test(r.k||''));}
const plank=o=>{if(o.need&&o.need.wood){o.need=Object.assign({},o.need);o.need.plank=(o.need.plank||0)+o.need.wood;delete o.need.wood;}return o;};
{const _f=vendors.b_furn.rows;vendors.b_furn.rows=()=>_f().map(plank).map(r=>{if(/^Made here, placed/.test(r.desc||''))r.desc='For the house. '+((r.desc.match(/You have \d+\./)||[''])[0]);return r;});}
{const _c=vendors.craft.rows;vendors.craft.rows=()=>_c().filter(r=>!/^(sprinkler|scare|candle|chest)$/.test(r.k)).map(r=>r.k==='flask'?Object.assign(r,{name:'Rough lamp oil',desc:'Smoky, but it burns. One jar.',buy(){addInv('lamp_oil');}}):r);}
CRAFT_ICON.flask='oil3';
{const _b=vendors.b_farm.rows;vendors.b_farm.rows=()=>_b().filter(r=>r.k!=='charm').map(r=>{r.name=r.name.replace('Grapes seeds','Grape seeds');return r;});}
{const _a=vendors.b_armor.rows;vendors.b_armor.rows=()=>_a().map(r=>{if(r.need&&r.need.fiber){const n=Object.assign({},r.need,{cloth:Math.ceil(r.need.fiber/3)});delete n.fiber;delete n.wood;r.need=n;}return r;});}
// ---- Coyle's keeps nails and oil by the jar
if(vendors.mae){const _m=vendors.mae.rows;vendors.mae.rows=()=>_m().filter(r=>r.k!=='oil').concat([{k:'oil3',name:'Lamp oil, a jar',desc:`For a lamp, or your lantern. You have ${bn3Have('I:lamp_oil')}.`,price:12,can:true,btn:'Buy',buy(){addInv('lamp_oil');}},
  {k:'nails3',name:'Nails, a tin of 20',desc:`You have ${bn3Have('I:nails')}.`,price:15,can:true,btn:'Buy',buy(){addInv('nails',20);}}]);Object.assign(CRAFT_ICON,{oil3:'oil3',nails3:'nails3'});}
// ---------------------------------------------------------------- the recipes of step one: planks, the leg, chests, the kits
const leg=()=>bn3Stands()?'':'The bench needs its leg first';
bn3New('b_work',{k:'leg',name:'A new bench leg',desc:'The workbench is standing on a car jack. Cut it a fourth leg and kick it in.',icon:'leg3',n:{'I:plank':2},hand:1,on:()=>!bn3Stands(),fx(){bn3S().leg=1;addInv('jack');addInv('old_leg');BN3.extra='It drops a finger’s width, and stands.';},mg:['workshop',{k:'saw',t:'Cut it to length',n:5,wood:CA_P.oak}]});
bn3New('b_work',{k:'plank',name:'Planks',desc:'Two from every log. Nearly everything starts here.',icon:'plank3',n:{'I:wood':1},out:['I:plank',2],h:.25,sp:true,mg:['workshop',{k:'saw',t:'Saw along the line',n:6,wood:CA_P.oak}]});
bn3New('b_work',{k:'chest',name:'Chest',desc:'Holds 24 stacks, and every bench can take from it.',icon:'in_hopechest',n:{'I:plank':6},out:['N:chest',1],h:2,lock:leg,mg:['workshop',{k:'saw',t:'Cut the sides',n:5,wood:CA_P.oak}]});
for(const [k,,name,need] of BENCHES){if(k==='work')continue;const w=BN3_WHO[k]||['hollis','Hollis',1],n={};for(const i in need)n['I:'+(i==='wood'?'plank':i)]=need[i];
  bn3New('b_kit',{k,name:name[0].toUpperCase()+name.slice(1),desc:(BENCHES.find(b=>b[0]===k)||[])[4]||'',icon:BN3_B[k].art,n,out:['K:'+k,1],h:2,item:'bench_'+k,one:()=>(S.benches[k]||S.benchBag.includes(k)||sto3Count('K:'+k)>0)&&'You have one',lock:()=>leg()||(bn3Knows(k)?'':w[3]?`${w[1]} has one for you`:`Ask ${w[1]}`),fx(){S.benchBuilt[k]=true;}});}
bn3New('b_forge',{k:'nails',name:'Nails ×20',desc:'Cut from one bar.',icon:'nails3',n:{'I:iron_bar':1},out:['I:nails',20],h:.5,sp:5});
bn3New('b_forge',{k:'bigchest',name:'Big chest',desc:'A chest banded with iron. It holds 36 stacks.',icon:'in_trapchest',n:{'N:chest':1,'I:iron_bar':2},out:['N:bigchest',1],h:2});
for(const [k,p,n,d] of [['larder',12,8,'Food and crops only: 24 stacks. The stove takes from it.'],['dresser',10,6,'Holds 12 stacks of anything, and looks well in a room.'],['seedcab',10,8,'Seeds only: 24 drawers.']])
  bn3New('b_carp',{k,name:STO3_DEF[k].name,desc:d,icon:STO3_DEF[k].spr,n:{'I:plank':p,'I:nails':n},out:['N:'+k,1],h:3});
bn3New('b_sew',{k:'cloth',name:'Cloth',desc:'Woven on the loom at the end of the table.',icon:'cloth3',n:{'I:fiber':6},out:['I:cloth',1],h:1,sp:true});
for(const [s,n] of [['pumpkin',6],['corn',8]])if(SEEDS[s])bn3New('b_lamp',{k:'oil_'+s,name:'Lamp oil, from '+s,desc:`Pressed from ${s} seeds. One jar.`,icon:'oil3',item:'lamp_oil',n:{['S:'+s]:n},out:['I:lamp_oil',1],h:1,sp:true});
bn3New('b_lamp',{k:'candle',name:'Candles ×2',desc:'Tallow on a wick. Two nights in each.',icon:'candle3',n:{'I:fiber':3,'I:coal':1},out:['I:candle',2],h:1,sp:true});
// ---- of the baking, the dough is what's left for your hands (Ida, chapter 2); the stove does the rest
for(const k of ['cook:pie','cook:cornbread','cook:carrot_cake'])if(MG4R[k])MG4R[k]=Object.assign({},MG4R[k],{steps:[{k:'roll',t:'Knead it like you’re angry'}]});
// ---------------------------------------------------------------- the old screen is gone: every way in leads here
openCraft=function(v){const b=BN3_OF[v];if(!b)return;if(v==='craft')bn3Open('work',{away:!bn3Near('work')});else if(bn3Any(b))bn3Collect(b);else bn3Open(b,{v});};
renderCraft=function(){if(!BN3.run&&BN3.open&&!BN3.busy)bn3Paint();};
{const _p=placeBench;placeBench=function(k){const r=_p.apply(this,arguments);const m=BENCH_MADE[k];if(m&&BN3_B[k])for(const it of m.its){it.label=()=>bn3Label(k);it.act=()=>bn3Use(k);it.on=()=>!S.room&&(k!=='work'||bn3WorkOn());}return r;};}
// a person who teaches: they show you after you've talked
{const ask=id=>setTimeout(()=>{try{bn3Ask(id);}catch(e){console.error('bench3',e);}},400);
  const _t=talk;talk=function(n){const r=_t.apply(this,arguments);BN3.ask=n&&n.def&&n.def.id;return r;};
  setInterval(()=>{if(BN3.ask&&S.mode==='play'&&!S.paused){const id=BN3.ask;BN3.ask=null;ask(id);}},300);}
}
const bn3Near=b=>{const p=bn3Pos(b);return !!p&&!S.room&&Math.hypot(p.x-P.x,p.z-P.z)<3;};
// on the first evening the bench is only somewhere to put a lamp; it's yours from the next morning
const bn3WorkOn=()=>typeof st3Done!=='function'||S.day>=2||st3Done('day2');
function bn3Spot(){const M=typeof PLACE_MARKS!=='undefined'&&PLACE_MARKS.farm_yard;if(M&&M.bench)return {x:M.bench[0],z:M.bench[1]};if(M&&M.shed)return {x:M.shed[0]-3.3,z:M.shed[1]-.1};return benchSpot(0);}
function bn3Boot(){if(S.benches.work||S.benchBag.includes('work')||sto3Count('K:work'))return;const p=bn3Spot();S.benches.work=true;S.benchBuilt.work=true;placeBench('work',p.x,p.z);}
if(V3.on){
{const _lg=loadGame;loadGame=function(){const r=_lg.apply(this,arguments);BN3.booted=0;return r;};}
// ---- every half second: the bench in its place, a jar into the empty lantern, and a soft bell when a job is done
setInterval(()=>{try{if(S.mode!=='play')return;if(!BN3.booted){bn3Boot();BN3.booted=1;}if(S.paused)return;
    if(S.fuel<12&&S.flasks<1&&isNight()){if(inv('lamp_oil')>0){takeInv('lamp_oil',1);S.flasks=1;}else if(!S.room&&sto3Count('lamp_oil')&&Math.hypot(P.x-doorPos.x,P.z-doorPos.z)<14){sto3Take('lamp_oil',1);S.flasks=1;}}
    for(const b in bn3S().q)for(const e of bn3Q(b)){if(e.told||bn3Ready(e)<e.n)continue;e.told=1;const p=bn3Pos(b);if(A.tone){A.tone(880,.5,'sine',.045);A.tone(1318,.7,'sine',.03);}toast(`${e.name}${e.n>1&&!/×/.test(e.name)?' ×'+e.n:''}: done, at the ${BN3_B[b].name.toLowerCase().replace(/^(the|grandpa’s) /,'')}.`,2);}
  }catch(e){if(!BN3.err){BN3.err=1;console.error('bench3',e);}}},500);
// ---------------------------------------------------------------- over the bench in the world: what's on it, how far along, how long to go
{const _d=lifeDrawables;lifeDrawables=function(D,t){_d.apply(this,arguments);if(S.mode!=='play'||STG)return;const s=bn3S();
  for(const b in BN3_B){const Q=s.q[b]||[],sh=bn3Shelf(b);if(!Q.length&&!sh.length)continue;const p=bn3Pos(b);if(!p||(p.room?!S.room:!!S.room)||!onScreen(p.x,p.z,40))continue;
    const e=Q[0],rd=bn3Any(b),ic=sh.length?bn3Look(sh[0].key).icon:e.icon,im=BN3.img[ic]||(BN3.img[ic]=Object.assign(new Image(),{src:iconOf(ic)})),near=Math.hypot(p.x-P.x,p.z-P.z)<5;
    D.push({z:1e6-1,mind:1,draw(){nightUI(()=>{const g=ctx2,W=30,X=Math.round(sx(p.x))-W/2,Y=Math.round(sz(p.z))-p.h-34+(rd?Math.round(Math.sin(t*4)*2):0),R=(x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(x,y,w,h);};
      R(X-1,Y-1,W+2,32,'#140a04');R(X,Y,W,30,rd?'#f0a040':'#8a5a2a');R(X+2,Y+2,W-4,26,rd?'#5a3a1a':'#2e1c0e');R(X+W/2-3,Y+30,6,3,rd?'#f0a040':'#8a5a2a');
      if(im.complete&&im.naturalWidth){const q=g.imageSmoothingEnabled;g.imageSmoothingEnabled=false;g.drawImage(im,X+4,Y+(rd?3:1),22,22);g.imageSmoothingEnabled=q;}
      if(!rd){const f=Math.max(0,Math.min(1,1-((e.s+e.per-bn3Now())/e.per)));R(X+4,Y+24,22,3,'#140a04');R(X+4,Y+24,Math.max(1,Math.round(22*f)),3,'#9ccf6a');}
      if(near||rd){const n=rd?Q.reduce((a,q)=>a+bn3Ready(q),0)+sh.reduce((a,q)=>a+q.n,0):0,tx=rd?(n>1?'×'+n:''):bn3Hm(Math.max(0,bn3Left(Q[Q.length-1])));if(tx){g.font='9px "Hollow Pixel",monospace';g.textAlign='center';g.textBaseline='alphabetic';const w=Math.ceil(g.measureText(tx).width)+6;R(X+W/2-w/2,Y-14,w,12,'rgba(20,10,4,.85)');g.fillStyle=rd?'#ffe08a':'#f4ecd8';g.fillText(tx,X+W/2,Y-5);g.textAlign='left';}}});}});}};}
// ---------------------------------------------------------------- the screen
{const css=document.createElement('style');css.textContent=`
#bn3{width:min(880px,95vw)!important;height:min(560px,calc(100dvh - 24px))}#bn3 .p3h canvas{image-rendering:pixelated;flex:none}#bn3Pic{width:52px;height:52px;background:radial-gradient(#4a3020,#2a1a0e 72%);box-shadow:inset 0 0 0 2px #1a0e06}#bn3Who{width:48px;height:48px;margin-left:auto;background:#2a1a0e;box-shadow:0 0 0 2px #8a5a2a}
#bn3Sub{font-size:13px;color:var(--dim);line-height:1.25}#bn3 .hd{min-width:0}
#bn3 .bar{flex:none;display:flex;gap:6px;align-items:center;margin-bottom:8px;min-width:0}#bn3 .bar .tabs{display:flex;gap:4px;margin:0;border:0;padding:0;flex:none}#bn3 .bar .k3{min-height:34px;padding:4px 10px;font-size:13px}
#bn3Find{flex:1 1 60px;min-width:0;min-height:34px;box-sizing:border-box;background:#20140a;border:0;box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 3px #5a3a1e;color:var(--bone);font:inherit;font-size:14px;padding:4px 10px}#bn3Find::placeholder{color:#a08a6c}
#bn3 .two{flex:1 1 auto;min-height:0;display:grid;grid-template-columns:minmax(0,1fr) 290px;gap:12px}#bn3Grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(88px,1fr));grid-auto-rows:min-content;gap:5px;padding:2px}
#bn3 .c3{position:relative;display:flex;flex-direction:column;align-items:center;gap:3px;min-height:82px;min-width:0;padding:8px 5px 6px;border:0;background:#3a2412;box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 3px #6c4424;font-size:12px;line-height:1.15;text-align:center;touch-action:pan-y}
#bn3 .c3 img{width:40px;height:40px;object-fit:contain;image-rendering:pixelated}#bn3 .c3 span{overflow-wrap:anywhere}#bn3 .c3.need,#bn3 .c3.done{color:#b8a488}#bn3 .c3.need img,#bn3 .c3.done img{opacity:.62}#bn3 .c3.lock{color:#8c7a62;background:#2a1a0e}#bn3 .c3.lock img{filter:grayscale(1) brightness(.55)}
#bn3 .c3.ok::before{content:'';position:absolute;right:7px;top:7px;width:8px;height:8px;background:#9ccf6a;box-shadow:0 0 0 2px #1a0e06}#bn3 .c3 em{position:absolute;left:5px;top:5px;font-style:normal;font-size:11px;color:#1a0e06;background:#f0a040;padding:1px 4px}
#bn3 .c3.on{box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 4px #ffd27a;background:#5a3a1a}#bn3 .c3:hover{filter:brightness(1.12)}#bn3 .none{grid-column:1/-1;color:var(--dim);font-size:14px;padding:18px 8px;text-align:center}
#bn3Side{background:rgba(0,0,0,.24);box-shadow:inset 0 0 0 2px #1a0e06;padding:12px;display:flex;flex-direction:column;gap:8px;box-sizing:border-box;position:relative}#bn3Side .big{display:flex;gap:10px;align-items:center}#bn3Side .big img{width:60px;height:60px;object-fit:contain;image-rendering:pixelated;background:rgba(0,0,0,.28);flex:none}
#bn3Side h3{margin:0;font-family:var(--font-display);font-weight:400;font-size:18px;line-height:1.1;color:var(--ember)}#bn3Side .big small,#bn3Side p{color:var(--bone);font-size:13px;line-height:1.35;margin:0}#bn3Side .big small{color:var(--dim)}
#bn3Side .nd{display:flex;align-items:center;gap:8px;font-size:14px;line-height:1.15}#bn3Side .nd img{width:26px;height:26px;image-rendering:pixelated;flex:none}#bn3Side .nd span{flex:1;min-width:0}#bn3Side .nd small{display:block;font-size:12px;color:#b8a488}#bn3Side .nd b{font-weight:400;color:#a6db78;font-variant-numeric:tabular-nums}#bn3Side .nd.n b{color:#ff9474}
#bn3Side .how{margin-top:auto;display:flex;flex-direction:column;gap:6px}#bn3Side .qty{display:flex;align-items:center;gap:6px;font-size:15px}#bn3Side .qty b{min-width:30px;text-align:center;font-weight:400}#bn3Side .qty .k3{min-width:40px;padding:4px 8px}
#bn3 .do{min-height:50px;padding:6px 12px;text-align:left;font-size:16px;line-height:1.15}#bn3 .do small{display:block;font-size:12px;color:#d8c4a0}#bn3 .do.hot:not(:disabled){background:#9a5a1e;box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 4px #ffc060}#bn3 .do.hot small{color:#ffe8c0}#bn3Side .why{font-size:14px;color:#ffb48a}
#bn3Q{flex:1 1 100%;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}#bn3Q .q3{position:relative;display:flex;align-items:center;gap:8px;min-height:46px;min-width:0;padding:4px 8px;border:0;background:#2a1a0e;box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 3px #5a3a1e;font-size:13px;text-align:left;line-height:1.15;overflow:hidden}#bn3Q .q3.e{color:#8c7a62;justify-content:center}
#bn3Q .q3 img{width:30px;height:30px;object-fit:contain;image-rendering:pixelated;flex:none}#bn3Q .q3 span{min-width:0;overflow:hidden;text-overflow:ellipsis}#bn3Q .q3 small{display:block;color:#c8b48c;font-size:12px}#bn3Q .q3 i{position:absolute;left:3px;bottom:3px;height:3px;background:#9ccf6a}#bn3Q .q3.done{background:#5a3a14;box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 4px #ffc060}#bn3Q .q3.new{animation:bn3in .3s steps(5)}@keyframes bn3in{0%{transform:translateY(14px);opacity:0}100%{transform:none;opacity:1}}
#bn3Pop{position:absolute;inset:0;display:none;flex-direction:column;align-items:center;justify-content:center;gap:6px;background:rgba(26,14,6,.94);text-align:center;z-index:2;padding:10px;box-sizing:border-box;cursor:pointer}#bn3Pop.on{display:flex}#bn3Pop img{width:96px;height:96px;object-fit:contain;image-rendering:pixelated;animation:bn3pop .42s steps(8)}@keyframes bn3pop{0%{transform:scale(.2)}55%{transform:scale(1.25)}80%{transform:scale(.94)}100%{transform:none}}#bn3Pop h3{color:#ffd27a;font-size:20px}#bn3Pop .st{color:#ffd27a;font-size:20px;letter-spacing:4px}#bn3Pop p{font-size:14px}
#bn3Back{display:none}
@media (max-width:680px){#bn3 h2{font-size:19px!important}#bn3Sub{font-size:12px}#bn3{height:calc(100dvh - 24px)}#bn3 .two{grid-template-columns:minmax(0,1fr)}#bn3Side{display:none}#bn3.pick #bn3Side{display:flex}#bn3.pick #bn3Grid,#bn3.pick .bar{display:none}#bn3.pick #bn3Back{display:inline-block}#bn3 .bar{flex-wrap:wrap}#bn3 .bar .tabs{flex:1 1 100%}#bn3 .bar .tabs .k3{flex:1}#bn3 .p3f .k3{flex:1}#bn3Q .q3 img{width:26px;height:26px}#bn3Q .q3{padding:4px 6px;font-size:12px;gap:5px}#bn3 .c3{min-height:88px}}
@media (max-height:460px){#bn3{height:calc(100dvh - 12px)}#bn3Pic,#bn3Who,#bn3Sub{display:none}#bn3 .p3h{margin-bottom:2px}#bn3 .bar{margin-bottom:4px}#bn3 .p3f{flex-wrap:nowrap}#bn3Q{flex:1 1 auto}#bn3Q .q3{min-height:40px}#bn3Side{padding:8px;gap:5px}#bn3Side .big img{width:40px;height:40px}}
@media (prefers-reduced-motion:reduce){#bn3Pop img,#bn3Q .q3.new{animation:none}}`;document.head.appendChild(css);
  const el=document.createElement('div');el.className='sheet p3';el.id='bn3';el.hidden=true;el.setAttribute('role','dialog');el.setAttribute('aria-label','Workbench');BN3.el=el;
  el.innerHTML=`<div class="p3h"><canvas id="bn3Pic" width="52" height="52"></canvas><div class="hd"><h2 id="bn3Name"></h2><div id="bn3Sub"></div></div><canvas id="bn3Who" width="64" height="64"></canvas></div>
    <div class="bar"><div class="tabs" id="bn3Tabs"></div><input id="bn3Find" placeholder="Search" aria-label="Search recipes" maxlength="20" autocomplete="off" spellcheck="false"><button class="k3" id="bn3Can" aria-pressed="false">Can make</button><button class="k3" id="bn3Az" aria-pressed="false">A–Z</button></div>
    <div class="two"><div class="p3b" id="bn3Grid"></div><div class="p3b" id="bn3Side"></div></div>
    <div class="p3f"><div id="bn3Q"></div><button class="k3" id="bn3Back">Back</button><span class="sp"></span><button class="k3" id="bn3Lift">Move it</button><button class="k3" id="bn3Close">Close</button></div>`;document.body.appendChild(el);
  const rowsNow=()=>bn3View(()=>{const B=BN3_B[BN3.open],vs=BN3.away?['craft']:B.tabs[BN3.tab][1],f=!BN3.away&&B.tabs[BN3.tab][2],o=[];for(const v of vs)for(const r of vendors[v].rows())if(!f||f(r))o.push({v,r,s:null});for(const x of o)x.key=x.v+':'+x.r.k;return o;});
  const cur=()=>BN3.rows.find(x=>x.key===BN3.k);
  BN3.cur=cur;
  const html=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const desc=r=>String(r.desc||'').replace(/\s*(Needs|Burns) .*$/,'').replace(/^Learned at [^.]*\. ?/,'');
  const order={ok:0,need:1,done:2,lock:3};
  BN3.paint=()=>{const b=BN3.open;if(!b)return;const B=BN3_B[b],seen=bn3S().seen;setTxt($('bn3Sub'),BN3.away?'What you can make with nothing but your hands.':b==='work'&&!bn3Stands()?'It’s a leg short. A car jack is holding it up.':B.sub);BN3.rows=rowsNow();for(const x of BN3.rows)x.s=bn3State(x.v,x.r);
    const ae=document.activeElement,fk=ae&&ae.dataset&&el.contains(ae)?(ae.dataset.k?'[data-k="'+ae.dataset.k+'"]':ae.id?'#'+ae.id:''):'';
    const q=BN3.q.toLowerCase();let L=BN3.rows.filter(x=>(!q||x.r.name.toLowerCase().includes(q))&&(!BN3.can||x.s.st==='ok'));
    L=L.map((x,i)=>[x,i]).sort((a,c)=>BN3.az?a[0].r.name.localeCompare(c[0].r.name):(order[a[0].s.st]-order[c[0].s.st])||(a[1]-c[1])).map(x=>x[0]);
    if(!cur()||!L.includes(cur())){const f=L[0];BN3.k=f?f.key:'';BN3.n=1;}
    $('bn3Grid').innerHTML=L.map(x=>`<button class="c3 ${x.s.st}${x.key===BN3.k?' on':''}" data-k="${x.key}"><img src="${iconOf(bn3Icon(x.v,x.r))}" alt=""><span>${html(x.r.name)}</span>${BN3.fresh&&x.s.st!=='lock'&&!seen[x.key]?'<em>new</em>':''}</button>`).join('')||`<div class="none">${BN3.can?'Nothing to make with what you have yet.':'Nothing by that name here.'}</div>`;
    $('bn3Tabs').innerHTML=!BN3.away&&B.tabs.length>1?B.tabs.map((t,i)=>`<button class="k3${i===BN3.tab?' on':''}" data-t="${i}">${t[0]}</button>`).join(''):'';$('bn3Tabs').style.display=!BN3.away&&B.tabs.length>1?'':'none';
    $('bn3Can').classList.toggle('on',BN3.can);$('bn3Can').setAttribute('aria-pressed',BN3.can);$('bn3Az').classList.toggle('on',BN3.az);$('bn3Az').setAttribute('aria-pressed',BN3.az);
    side();queue();const f=fk&&el.querySelector(fk);if(f&&document.activeElement!==f)f.focus({preventScroll:true});};
  const side=()=>{const x=cur(),E=$('bn3Side');if(!x){E.innerHTML='';return;}const {v,r,s}=x,h=bn3Hours(v,r),Q=bn3Q(BN3.open),now=bn3Now1(v,r),play=bn3Play(x.key),gr=play!=='butcher'&&bn3Graded(v,r);if(BN3.asks&&BN3.asks!==x.key)BN3.asks='';BN3.n=Math.max(1,Math.min(BN3.n,Math.max(1,s.max)));const n=BN3.n,ok=s.st==='ok',l=Q[Q.length-1],wait=l?Math.max(0,l.s+l.per*l.n-bn3Now()):0;
    const nd=s.needs.map(([key,m,have])=>{const k=bn3Look(key),miss=have<m*n,bag=bn3InBag(key),ch=bn3InChests(key),id=sto3Id(key);const where=[];if(bag&&ch.length)where.push(bag+' in your bag');for(const [nm,c] of ch.slice(0,2))where.push(`${c} in ${html(nm)}`);
      const sub=miss?(BN3_FROM[id]||(key[0]==='P'?'Your field':key[0]==='S'?'Coyle’s, or save your own':key[0]==='N'?'Grandpa’s workbench':'')):where.join(', ');return `<div class="nd${miss?' n':''}"><img src="${iconOf(k.icon)}" alt=""><span>${html(k.name)}${sub?`<small>${sub}</small>`:''}</span><b>${have}/${m*n}</b></div>`;}).join('');
    if(BN3.asks===x.key){E.innerHTML=`<div class="big"><img src="${iconOf(bn3Icon(v,r))}" alt=""><div><h3>Who does it?</h3></div></div><p>You can do it yourself, here at the block, and see all of it. Or Ezra takes her away, and the meat comes back in the morning, wrapped, a little less of it.</p>
      <div class="how"><button class="k3 do" id="bn3Self">Do it yourself</button><button class="k3 do hot" id="bn3Ezra">Leave it to Ezra</button><p>You can change this in Settings, Gameplay.</p></div><div id="bn3Pop"></div>`;return;}
    E.innerHTML=`<div class="big"><img src="${iconOf(bn3Icon(v,r))}" alt=""><div><h3>${html(r.name)}</h3>${s.st==='lock'?'':`<small>${v==='b_butcher'?'At the block':play==='forge'?'At the anvil, with Gideon':now?'Done at once':bn3Hm(h)+' on the bench'}${gr?` · <span aria-label="${['','one star','two stars','three stars'][bn3Stars(v,r.k)]}">${'★'.repeat(bn3Stars(v,r.k))}</span>`:''}</small>`}</div></div><p>${desc(r)}</p>${s.st==='lock'?'':`<div style="display:flex;flex-direction:column;gap:6px">${nd}${r.price?`<div class="nd${S.coins<r.price?' n':''}"><span>Coins</span><b>${S.coins}/${r.price}</b></div>`:''}</div>`}
      <div class="how">${ok?(s.max>1?`<div class="qty"><button class="k3" id="bn3Less" aria-label="Fewer"${n<2?' disabled':''}>−</button><b>${n}</b><button class="k3" id="bn3More" aria-label="More"${n>=s.max?' disabled':''}>+</button><button class="k3" id="bn3Max"${n>=s.max?' disabled':''}>Max</button></div>`:'')+(play?`<button class="k3 do hot" id="bn3Hand">${v==='b_butcher'?r.btn:play==='forge'?'Strike it yourself':'By hand'}<small>${gr?'Done now. Do it well: more stars, and maybe a spare.':'Done now.'}</small></button>`:'')+(now?(play?'':`<button class="k3 do hot" id="bn3Go">Make it<small>Done now</small></button>`):`<button class="k3 do${play?'':' hot'}" id="bn3Go"${Q.length>=BN3_SLOTS?' disabled':''}>Set it going<small>${Q.length>=BN3_SLOTS?'The bench is full':'Ready in '+bn3Hm(wait+h*n)}</small></button>`):`<div class="why">${html(s.why)}${s.st==='need'||s.st==='lock'?'.':'.'}</div>`}</div><div id="bn3Pop"></div>`;};
  const queue=()=>{const b=BN3.open,Q=bn3Q(b),sh=bn3Shelf(b);if(BN3.away){$('bn3Q').style.display='none';return;}$('bn3Q').style.display='';let o=sh.length?`<button class="q3 done" data-q="0"><img src="${iconOf(bn3Look(sh[0].key).icon)}" alt=""><span>${html(bn3Look(sh[0].key).name)}<small>Bag was full. Take it</small></span></button>`:'';
    for(let i=0;i<Math.max(BN3_SLOTS-(sh.length?1:0),Q.length);i++){const e=Q[i];if(!e){o+=`<div class="q3 e">Empty</div>`;continue;}const rd=bn3Ready(e),go=e.s<=bn3Now(),f=go?Math.min(1,(bn3Now()-e.s)/(e.per*e.n)):0;
      o+=`<button class="q3${rd>=e.n?' done':''}${e.id===BN3.newest?' new':''}" data-q="${e.id}" title="${rd?'Take it':'Stop it'}"><img src="${iconOf(e.icon)}" alt=""><span>${html(e.name)}${e.n>1?' ×'+e.n:''}<small>${rd>=e.n?'Done. Take it':rd?rd+' done, '+bn3Hm(bn3Left(e))+' left':go?bn3Hm(bn3Left(e))+' left':'Next'}</small></span>${f>0&&rd<e.n?`<i style="width:calc(${(f*100).toFixed(1)}% - 6px)"></i>`:''}</button>`;}
    $('bn3Q').innerHTML=o;BN3.newest=0;const k=b,can=k!=='stove'&&S.benches[k]&&BENCH_MADE[k]&&!S.room&&!BN3.away;$('bn3Lift').style.display=can?'':'none';$('bn3Lift').disabled=Q.length>0||sh.length>0;};
  BN3.pop=(r,q,st0)=>{const P2=$('bn3Pop');if(!P2)return;const st=st0===undefined?qStars(q):st0,w=st0!==undefined?'There':q>=.95?'Perfect':q>=.67?'Good work':q>=.34?'It’ll do':'Rough, but it holds',L=r.out[0];P2.innerHTML=`<img src="${BN3.popIcon}" alt=""><h3>${w}</h3>${st?`<div class="st" aria-hidden="true">${'★'.repeat(st)}</div>`:''}<p>${html(r.txt||'')}</p>${r.bonus?`<p style="color:#a6db78">${html(r.bonus)}</p>`:''}${r.left?'<p style="color:#ffb48a">Your bag is full. It’s on the bench.</p>':''}`;P2.classList.add('on');
    SFX.coin&&SFX.coin();if(A.tone){[523,659,784].slice(0,1+Math.min(2,st+1)).forEach((f,i)=>setTimeout(()=>A.tone(f,.22,'triangle',.05),i*85));}clearTimeout(BN3.pt);BN3.pt=setTimeout(()=>P2.classList.remove('on'),1900);P2.onclick=()=>P2.classList.remove('on');};
  // ---- the two ways to make it
  BN3.hand=()=>{const x=cur();if(!x||x.s.st!=='ok'||BN3.busy)return;const {v,r}=x,n=BN3.n,b=BN3.open;const play=bn3Play(x.key);if(!play)return;
    if(play==='butcher'&&typeof BG71!=='undefined'){if(!SET7.butchAsked){BN3.asks=x.key;bn3Paint();return;}if(BG71.ezra()){BG71.go(r);return;}}   // (his own panel for this was the old screen's)
    BN3.busy=true;CR.v=v;BN3.popIcon=iconOf(bn3Icon(v,r));
    const made=q=>{BN3.busy=false;if(BN3.el)BN3.el.hidden=false;S.paused=!!BN3.open||S.paused;const row=bn3View(()=>vendors[v].rows().find(y=>y.k===r.k));if(!row)return;const needs=bn3View(()=>bn3Needs(v,row)),P2=[];for(let i=0;i<n;i++){if(!needs.every(([k,m])=>bn3Have(k)>=m))break;P2.push(bn3Pay(needs));}
      const o=bn3Run(v,r.k,q,P2,'hand'),g=bn3Give(b,o.out);o.left=g.left.length;o.txt=o.out.length?bn3Words(o.out):r.name;if(BN3.open){bn3Paint();BN3.pop(o,q);}};
    if(play==='forge'){if(sm3Make(v,r,made))BN3.el.hidden=true;else BN3.busy=false;}else craftGame(CRAFT_GAME(v),r,made);};
  // what needs no bench is done at once
  BN3.once=x=>{const {v,r}=x,b=BN3.open,needs=bn3View(()=>bn3Needs(v,vendors[v].rows().find(y=>y.k===r.k))),P2=[],gr=bn3Graded(v,r);for(let i=0;i<BN3.n;i++){if(!needs.every(([k,m])=>bn3Have(k)>=m))break;P2.push(bn3Pay(needs));}
    BN3.popIcon=iconOf(bn3Icon(v,r));const o=bn3Run(v,r.k,.5,P2),g=bn3Give(b,o.out);o.left=g.left.length;o.txt=o.out.length?bn3Words(o.out):r.name;SFX.thud&&SFX.thud(0,.2);bn3Paint();BN3.pop(o,.5,gr?o.star:0);};
  BN3.go=()=>{const x=cur();if(!x||x.s.st!=='ok')return;if(bn3Now1(x.v,x.r)){if(!bn3Play(x.key))BN3.once(x);return;}if(!bn3Start(x.v,x.r,BN3.n))return;const Q=bn3Q(BN3.open);BN3.newest=Q[Q.length-1].id;BN3.n=1;SFX.thud&&SFX.thud(0,.3);A.tone&&A.tone(330,.16,'triangle',.05,{slide:494});bn3Paint();updateHud&&updateHud();if(typeof renderHotbar==='function')renderHotbar();};
  // ---- clicks
  el.addEventListener('click',e=>{const t=e.target.closest&&e.target.closest('button');if(!t||t.disabled||BN3.busy)return;const d=t.dataset;
    if(d.k){if(BN3.k===d.k&&el.classList.contains('pick')){}else if(BN3.k!==d.k)BN3.n=1;BN3.k=d.k;SFX.click&&SFX.click();el.classList.add('pick');bn3Paint();$('bn3Side').scrollTop=0;}
    else if(d.t){BN3.tab=+d.t;BN3.k='';SFX.page&&SFX.page();bn3Paint();$('bn3Grid').scrollTop=0;}
    else if(d.q!==undefined){const id=+d.q,b=BN3.open,E=bn3Q(b).find(q=>q.id===id);if(!id||(E&&bn3Ready(E)))bn3Collect(b,id||undefined);else if(E){if(BN3.stop===id&&performance.now()-BN3.stopT<2600){bn3Cancel(b,id);BN3.stop=0;}else{BN3.stop=id;BN3.stopT=performance.now();t.querySelector('small').textContent='Tap again to stop it';SFX.page&&SFX.page();return;}}bn3Paint();}
    else if(t.id==='bn3Hand')BN3.hand();else if(t.id==='bn3Self'||t.id==='bn3Ezra'){SET7.butchAsked=true;set7Save();set7('butcher',t.id==='bn3Self'?'self':'ezra');BN3.asks='';BN3.hand();if(BN3.open&&!BN3.busy)bn3Paint();}else if(t.id==='bn3Go')BN3.go();
    else if(t.id==='bn3Less'||t.id==='bn3More'||t.id==='bn3Max'){const m=cur().s.max;BN3.n=t.id==='bn3Max'?m:Math.max(1,Math.min(m,BN3.n+(t.id==='bn3More'?1:-1)));SFX.click&&SFX.click();side();const f=$(t.id);if(f&&!f.disabled)f.focus({preventScroll:true});}
    else if(t.id==='bn3Can'){BN3.can=!BN3.can;bn3Paint();}else if(t.id==='bn3Az'){BN3.az=!BN3.az;bn3Paint();}else if(t.id==='bn3Back'){el.classList.remove('pick');}
    else if(t.id==='bn3Lift'){const k=BN3.open;if(!sto3Fits('K:'+k)){sto3Full();return;}if(liftBench(k)){bn3Close();syncSlots();holdItem('K:'+k);renderHotbar();SFX.thud&&SFX.thud(0,.3);}}else if(t.id==='bn3Close')bn3Close();});
  const find=$('bn3Find');find.addEventListener('input',()=>{BN3.q=find.value.trim();bn3Paint();});find.addEventListener('keydown',e=>{e.stopPropagation();if(e.key==='Enter'||e.key==='Escape'){find.blur();e.preventDefault();}});
  addEventListener('keydown',e=>{const c=e.code;if(el.hidden||BN3.busy||(document.activeElement===find&&c!=='ArrowDown'))return;if(/^(F\d+)$/.test(c)||e.ctrlKey||e.metaKey)return;const hit=id=>{const b=$(id);if(b&&!b.disabled&&b.offsetParent)b.click();};
    if(c==='Escape'||c==='Tab'||c==='KeyE'||c==='KeyX'){if(el.classList.contains('pick')&&$('bn3Back').offsetParent)el.classList.remove('pick');else bn3Close();}
    else if(c==='KeyH')hit('bn3Hand');else if(c==='KeyG')hit('bn3Go');else if(c==='Slash'||c==='KeyF')find.focus();else if(c==='Equal'||c==='NumpadAdd')hit('bn3More');else if(c==='Minus'||c==='NumpadSubtract')hit('bn3Less');
    else if(c==='KeyQ'||c==='BracketRight'){const T=BN3_B[BN3.open].tabs.length;if(T>1&&!BN3.away){BN3.tab=(BN3.tab+1)%T;BN3.k='';bn3Paint();}}
    else if(sto3Nav(el,e)){}else if(c==='Enter'||c==='Space'){const a=document.activeElement;if(a&&el.contains(a)&&a.click)a.click();}else return;e.preventDefault();e.stopImmediatePropagation();},true);
}
}
function bn3Paint(){if(BN3.paint)BN3.paint();}
function bn3Open(b,o){o=o||{};const B=BN3_B[b];if(!B)return;const s=bn3S(),el=BN3.el;BN3.open=b;BN3.away=!!o.away;BN3.k='';BN3.n=1;BN3.q='';BN3.asks='';BN3.can=false;BN3.stop=0;$('bn3Find').value='';BN3.tab=o.v?Math.max(0,B.tabs.findIndex(t=>t[1].includes(o.v))):0;S.paused=true;
  const all=B.tabs.flatMap(t=>t[1]);BN3.fresh=Object.keys(s.seen).some(k=>all.includes(k.split(':')[0]));
  setTxt($('bn3Name'),BN3.away?'Bare hands':B.name);
  const cv=$('bn3Pic'),g=cv.getContext('2d'),m=SPR[B.art],im=m&&IMG[m.src];g.imageSmoothingEnabled=false;g.clearRect(0,0,52,52);if(im){const k=Math.min(46/m.fw,46/m.fh),w=m.fw*k,h=m.fh*k;g.drawImage(im,0,0,m.fw,m.fh,(52-w)/2,(52-h)/2,w,h);}
  const wc=$('bn3Who');wc.style.display=B.who&&!BN3.away?'':'none';if(B.who&&!BN3.away)try{headIcon(B.who,wc);}catch(e){wc.style.display='none';}
  el.classList.remove('pick');el.hidden=false;bn3Paint();$('bn3Grid').scrollTop=0;SFX.thud&&SFX.thud(0,.16);v3Tell('bench',{id:b});}
function bn3Close(){if(!BN3.open)return;const s=bn3S();for(const x of BN3.rows)if(x.s&&x.s.st!=='lock')s.seen[x.key]=1;BN3.open=null;BN3.el.hidden=true;S.paused=false;const a=document.activeElement;if(a&&a.blur)a.blur();}
if(V3.on)v3Part('bench');
