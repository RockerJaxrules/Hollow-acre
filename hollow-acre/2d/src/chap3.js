/* ================= the chapter engine, behind ?v3=1 (docs/V3_BUILD.md; docs/script/): it plays the written script, chapter by chapter.
   Nothing about any one chapter is in here. A chapter is one file, spr/v3/script/chNN.json, fetched when it's near, which
   tools/v3/mkscript.py makes from docs/script/CHxx.json (the words) and docs/script/CHxx.q.json (quests, places, hours: checked by hand).
   A QUEST: {id, main, gate, keep (the line in the order book it crosses off), mine (what you write down after), wait {person: block},
   later {person: block}, knock (who turns up at your gate if you leave it), steps:[...]}. A STEP is one of
     talk  {who, h, need, take}      go {at, r}          use {at, n, label, anim, each, real, tells}     until {is}  (idle: nothing to do but come back)
     game  {scene, steps, low}  a making game            away {at, n}  they come while your back's turned       tug {at}  the third tug
   and any of: g (the goal line), h (the hours it can be done in), if, skip, alt, tell, play (a block of the script), say, fx (what it gives), short {g, at} (what the line says while something's lacking).
   A CONDITION is an object, all of which must hold (CP3_C); a list of them, any. A PLACE is [place, mark, dx, dz], {r: room, spr|x,z} or
   {is: name} (CP3_AT); a step's 'at' can be several, or {row:[place, mark, n]}: mark1 to markN. Only words and numbers are data; what a word means is here.
   Calls:   cp3Is(cond)   st3Is('<quest id>') it's open   st3Done('<quest id>') it's done   cp3F(flag)
   Notices: chapter {n}   quest {id, phase:'open'|'step'|'done', i}      It hears: house {k, step} (night3.js; the condition {house:[k,n]})
   Scenes: a block of the script plays through cut3.js when a staged scene of its id exists, and in the talk box when none does. ================= */
const CP3={D:{},ld:{},J:{},uses:{},pos:new Map(),props:[],put:{},g:['','',null],t:0,busy:false,tug:null,away:0,kn:null,wait:null,dog:null,fl:0,gt:0};
const CP3_X={n:'neutral',w:'happy',l:'happy',o:'think',a:'scared',c:'angry'};   // the script's six faces, on today's portraits
function cp3S(){const V=v3S();if(!V.chap||typeof V.chap!=='object')V.chap={v:1,ch:0};const s=V.chap;for(const k of ['q','f','done','seen','jobs'])if(!s[k]||typeof s[k]!=='object')s[k]={};return s;}
const cp3Ch=()=>V3.on&&S.v3&&S.v3.chap?S.v3.chap.ch|0:0;
const cp3On=()=>cp3Ch()>=2&&st3Has();
const cp3D=()=>CP3.D[cp3Ch()]||null;
// the chapter you're in, and behind it the ones an open errand came along from (s.back): its words and its people are theirs
const cp3Ds=()=>{const D=cp3D();return D?[D,...(cp3S().back||[]).map(c=>CP3.D[c]).filter(x=>x&&x!==D)]:[];};
const cp3B=id=>{const D=cp3Ds().find(D=>D.b[id]);return D?D.b[id]:null;};
// what an earlier chapter puts in the world is there only while it belongs to an errand that's still open
const cp3Theirs=(D,k)=>D===cp3D()?D[k]||[]:(D[k]||[]).filter(o=>{const j=o._j||(o._j=JSON.stringify(o));return Object.entries(cp3S().q).some(([id,t])=>t.c===D.ch&&j.includes('"'+id+'"'));});
const cp3F=k=>cp3Ch()?S.v3.chap.f[k]:0;
const cp3Arr=v=>Array.isArray(v)?v:[v];

// ---------------------------------------------------------------- a chapter's file: fetched once, tried again if the line was down
function cp3Load(n){if(CP3.D[n]||CP3.ld[n]||n<2||n>14)return;CP3.ld[n]=1;
  fetch('spr/v3/script/ch'+String(n).padStart(2,'0')+'.json?b='+BUILD_ID).then(r=>{if(!r.ok)throw new Error('ch'+n+': '+r.status);return r.json();}).then(d=>{CP3.D[n]=d;cp3Arrive(d);})
    .catch(e=>{console.warn('chapter file',e);setTimeout(()=>{CP3.ld[n]=0;},6000);});}
// what the story gives you takes no room in the bag: it has a page in the book (cp3Things, for gifts3.js). That's a table's `items`, but not what the game had
// already, nor what the table calls "bag" in a fourth word: things you can gather more of
const CP3_KEPT=new Set(['watch3']),cp3Things=()=>[...CP3_KEPT].filter(k=>ITEMS[k]&&inv(k)>0).map(k=>Object.assign({id:k,n:inv(k)},ITEMS[k]));
function cp3Arrive(d){for(const k in d.items||{}){const [name,icon,desc,bag]=d.items[k];if(!ITEMS[k]){ITEMS[k]={name,icon,desc};if(!bag)CP3_KEPT.add(k);}}if(S.mode==='play')syncSlots();
  for(const k in d.odd||{})TK3_ODD[k]=d.odd[k];for(const q of d.q||[])cp3Hang(q);
  for(const L of d.looks||[])st3Use({at:()=>cp3Pos(L.at),r:1.5,on:()=>cp3Ch()===d.ch&&!CP3.busy&&!ST3.busy&&cp3Here(L.at)&&cp3Is(L.if),label:()=>L.label,act(){if(L.call){CP3_FX[L.call]();return;}const k='look_'+JSON.stringify(L.at),s=cp3S(),R=L.lines&&d.b[L.lines]&&d.b[L.lines][2],i=s.seen[k]|0;s.seen[k]=i+1;
      if(R){cp3Say(cp3Rows([...(L.say&&!i?[['',L.say]]:[]),R[Math.min(i,R.length-1)]]));return;}cp3Say(cp3Rows(L.play||[['',L.say]]),null,true);}});}
// what a quest's steps put in the world to be used: one touch for each spot, on only while it is that step
function cp3Hang(q){const u=q.id+(q.c||'');if(CP3.uses[u])return;CP3.uses[u]=1;q.steps.forEach((p,i)=>{if(!/^(use|game|tug)$/.test(p.do))return;const L=cp3Spots(p);
  L.forEach((at,k)=>st3Use({cp3:q.id,at:()=>cp3Can(q,p,i,k)?cp3Pos(at):null,r:p.do==='tug'?1.9:1.5,on:()=>cp3Can(q,p,i,k),label:()=>p.do==='tug'?(CP3.tug?'Pull':'Cast out'):Array.isArray(p.label)?p.label[(cp3S().q[q.id].n||0)%p.label.length]:p.label,act(){cp3Touch(q,p,k);}}));});}
// a step's spots. {row:[place,mark,n]} is the place's marks mark1 to markN, so where they are is said once, by the place itself
const cp3Spots=p=>{const a=p.at;if(a&&a.row)return p._L||(p._L=Array.from({length:a.row[2]},(_,i)=>[a.row[0],a.row[1]+(i+1)]));return Array.isArray(a)&&a[0]&&typeof a[0]==='object'?a:[a];};
function cp3Can(q,p,i,k){if(CP3.busy||ST3.busy||!cp3Ch())return false;const st=S.v3.chap.q[q.id];if(!st||st.i!==i||(q.c&&q.c!==(st.c||cp3Ch()))||!cp3Hr(p.h)||!cp3Is(p.if,q))return false;const L=cp3Spots(p);
  if(L.length>1&&(p.n>L.length?st.n%L.length!==k:st.m>>k&1))return false;return cp3Here(L[k]);}

// ---------------------------------------------------------------- the conditions
const cp3Hr=h=>!h||(Array.isArray(h[0])?h.some(q=>S.hour>=q[0]&&S.hour<q[1]):S.hour>=h[0]&&S.hour<h[1]);
const cp3Has=(k,n)=>k==='P:'?S.basket.length>=n:bn3InBag(k)>=n;
const cp3HasAll=o=>!o||Object.keys(o).every(k=>cp3Has(k,o[k]));
// what a step wants: in your bag, or handed over already. A thing this errand gave you itself (or marked one:1, there's only the one) that's neither
// in the bag nor in a chest can't be got again: an old save closed in the middle of the talk lost it, or it was sold. It counts as given
const cp3Chest=k=>sto3S().things.reduce((n,T)=>n+(T.s||[]).reduce((m,q)=>m+(q&&q.key===k?q.n:0),0),0);
const cp3Given=(q,p,k)=>{const st=cp3S().q[q.id];return !!st&&!!p.take&&k in p.take&&k[0]==='I'&&(!!p.one||q.steps.slice(0,st.i).some(x=>[x.fx&&x.fx.give,x.each].some(g=>g&&g[k])))&&bn3InBag(k)+cp3Chest(k)<p.need[k];};
const cp3Need=(q,p)=>!p.need||Object.keys(p.need).every(k=>cp3Has(k,p.need[k])||cp3Given(q,p,k));
// the things a step still lacks: [key, how many you have, how many it wants]
const cp3Lacks=e=>[e.p.need,e.p.has].flatMap((o,j)=>Object.keys(o||{}).filter(k=>!cp3Has(k,o[k])&&!(j===0&&cp3Given(e.q,e.p,k))).map(k=>[k,k==='P:'?S.basket.length:bn3InBag(k),o[k]])).filter((a,i,L)=>L.findIndex(b=>b[0]===a[0])===i);
const cp3Base=()=>({gifts:S.giftsTotal|0,fish:S.fishCaught|0,furn:(S.furnPlaced||[]).length});
const cp3Kept=()=>{const k=st3S().kept,D=cp3D();return (D&&D.kept||Object.keys(k)).filter(i=>k[i]).length;};
const CP3_C={any:(v,q)=>v.some(c=>cp3Is(c,q)),all:(v,q)=>v.every(c=>cp3Is(c,q)),not:(v,q)=>!cp3Is(v,q),
  done:v=>cp3Arr(v).every(i=>cp3S().done[i]),begun:v=>v.some(i=>cp3S().done[i]||(cp3S().q[i]&&cp3S().q[i].i>0)),
  past:([i,n])=>!!cp3S().done[i]||!!(cp3S().q[i]&&cp3S().q[i].i>=n),step:([i,a,b])=>{const t=cp3S().q[i];return !!t&&t.i>=a&&t.i<=(b===undefined?a:b);},
  after:(v,q)=>Array.isArray(v)?!!cp3S().done[v[0]]&&S.day>=cp3S().done[v[0]]+v[1]:!!q&&!!cp3S().q[q.id]&&S.day>=cp3S().q[q.id].d+v,
  since:([k,n])=>!!cp3S().f['@'+k]&&S.day>=cp3S().f['@'+k]+n,day:([a,b])=>S.day>=a&&S.day<=(b||1e9),h:v=>cp3Hr(v),item:o=>cp3HasAll(o),flag:v=>cp3Arr(v).every(k=>!!cp3F(k)),no:v=>!cp3F(v),
  ripe:v=>tiles.some(t=>t.crop&&t.crop.type===v&&t.crop.stage>=3),kept:n=>cp3Kept()>=n,seen:v=>!!cp3S().seen[v],thing:([k,n])=>sto3S().things.filter(t=>t.k===k).length>=n,
  more:(o,q)=>{const t=q&&cp3S().q[q.id],b=t&&t.b||{},c=cp3Base();return Object.keys(o).every(k=>c[k]-(b[k]|0)>=o[k]);},
  near:([at,r])=>{const p=cp3Pos(at);return !!p&&cp3Here(at)&&st3Near(p,r);},out:v=>!S.room===!!v,room:v=>S.room===v,bench:v=>!!(S.benches&&S.benches[v]),house:([k,n])=>cp3House(k)>=n,ship:n=>(S.shipped|0)>=n,mday:([a,b])=>dayOfMonth()>=a&&dayOfMonth()<=(b===undefined?a:b),
  gift:([id,w])=>{if(typeof gf3S!=='function')return false;const g=gf3S(),c=gf3Cur(),me=!!c&&c.id===id,home=!!g.done[id];return home||(w==='left'?me:w==='taken'?me&&!!g.cur.got:false);},
  lastoil:()=>{const L=kp3S().lamp;return !cp3F('sitter')&&!S.room&&Math.hypot(P.x+4,P.z+8)>70&&L.oil<=12/cp3Slower();},
  trip:([a,b])=>{const d=cp3S().trip||0;return d>=a&&(b===undefined||d<=b);},
  love:()=>Object.values(S.rom||{}).some(r=>r&&(r.dating||r.wedding||r.married)),nomark:([k,m])=>!(PLACE_MARKS[k]||{})[m],is:v=>{const f=CP3_IS[v];if(!f){if(!CP3.no)CP3.no={};if(!CP3.no[v]){CP3.no[v]=1;console.warn('chap3: no such word: '+v);}return false;}return !!f();}};
// how far a job on the house has got (Nell's mending is night3.js's own; it tells us by notice)
const cp3House=k=>Math.max((cp3S().house||{})[k]|0,k==='mend'&&typeof nm3S==='function'?nm3S().s|0:0);
const CP3_IS={nell:()=>typeof NM3!=='undefined'&&!!NM3.on,bench:()=>bn3Stands(),stones:()=>kp3Bn()>=8,walked:()=>!!kp3S().seen.walk,nearer:()=>(kp3S().near|0)>0};
function cp3Is(c,q){if(!c)return true;if(Array.isArray(c))return c.some(x=>cp3Is(x,q));for(const k in c){const f=CP3_C[k];if(!f||!f(c[k],q))return false;}return true;}

// ---------------------------------------------------------------- places
const CP3_AT={forgebench:()=>S.benches&&S.benches.furnace&&bn3Pos('furnace')||CP3_AT.farmbench(),farmbench:()=>S.benches&&S.benches.farm&&bn3Pos('farm')||bn3Spot(),nell:()=>({x:NM3.at[0],z:NM3.at[1]}),planks:()=>bn3InBag('I:plank')||cp3House('mend')===1&&nm3S().n>0?{x:NM3.pile[0],z:NM3.pile[1]+.3}:bn3Spot(),wall:()=>st3Rm('cabin',3,2),
  bench:()=>bn3Spot(),stone:()=>{const L=kp3Stones(),B=kp3B().m|0;return L.find((q,i)=>!(B>>i&1))||L[7];},backdoor:()=>st3Rm('cabin',2.3,.8),tuck:()=>st3Rm('shop_feed',6.2,7.7),
  ripe:()=>{let b=null,d=1e9;for(const t of tiles)if(t.crop&&!t.gh&&t.crop.stage>=3){const e=Math.hypot(t.x-P.x,t.z-P.z);if(e<d){d=e;b=t;}}return b?{x:b.x,z:b.z}:null;},
  job:()=>{for(const e of cp3Open())if(e.q.job)return cp3Where(e);return cp3Pos({r:'store',mark:['coyle_store','in_board']});}};
const CP3_RM={wall:'cabin',backdoor:'cabin',tuck:'shop_feed'};
const cp3Room=at=>!at||Array.isArray(at)?null:at.is?CP3_RM[at.is]||(at.is==='job'?'store':null):at.r||null;
const cp3Here=at=>(S.room||null)===cp3Room(at);
function cp3Pos(at){if(!at)return null;if(at.is){const f=CP3_AT[at.is];return f?f():null;}const k=JSON.stringify(at),c=CP3.pos.get(k),now=performance.now();if(c&&now-c.t<2000)return c.p;let p=null;
  if(Array.isArray(at))p=st3At(at[0],st3Mark(at[0],at[1])?at[1]:'',0,0);else if(at.mark)p=st3Mark(at.mark[0],at.mark[1])?st3At(at.mark[0],at.mark[1]):null;else if(at.spr){const o=st3Obj(at.r,at.spr);p=o&&{x:o.x+(at.dx||0),z:o.z+(at.dz||0)};}
  if(!p&&!Array.isArray(at)&&ROOMS[at.r])p=st3Rm(at.r,at.x===undefined?ROOMS[at.r].w/2:at.x,at.z===undefined?ROOMS[at.r].d/2:at.z);
  if(p&&Array.isArray(at)&&(at[2]||at[3]))p={x:p.x+(at[2]||0),z:p.z+(at[3]||0)};CP3.pos.set(k,{t:now,p});return p;}
// where a person is now: in a room of the town, or out of doors
function cp3Who(id){const n=npcById(id);if(!n)return null;if(n.loc==='in'||n.x>900)for(const k in ROOMS){const R=ROOMS[k];if(n.x>=R.ox-.6&&n.x<=R.ox+R.w+.6&&n.z>=R.oz-.6&&n.z<=R.oz+R.d+.6)return {x:n.x,z:n.z,room:k,sp:1};}return {x:n.x,z:n.z,room:null,sp:1};}
// where a step wants you: the spot nearest you that's still to do
function cp3Where(e){const p=e.p,st=e.st;if(p.do==='talk'){if(p.at&&!ST3.cast[p.who]){const q=cp3Pos(p.at);return q&&{x:q.x,z:q.z,room:cp3Room(p.at)};}return cp3Who(p.who);}
  const L=cp3Spots(p);let b=null,bd=1e9;L.forEach((at,k)=>{if(!at||(L.length>1&&(p.n>L.length?st.n%L.length!==k:st.m>>k&1)))return;const q=cp3Pos(at);if(!q)return;const d=Math.hypot(q.x-P.x,q.z-P.z);if(d<bd){bd=d;b={x:q.x,z:q.z,room:cp3Room(at)};}});return b;}
const cp3Mark=w=>w&&w.room&&S.room!==w.room&&cp3Car(S.room)>=0&&cp3Car(w.room)>=0?Object.assign(cp3End(S.room,cp3Car(w.room)<cp3Car(S.room)?1:-1),{sp:1}):w?(w.room||S.room?Object.assign({},st3To(w,w.room),(S.room||null)===w.room?{sp:w.sp}:{}):w):null;
const cp3Far=w=>{if(!w)return 0;const at=(r,x,z)=>r&&ROOMS[r]&&ROOMS[r].out?[ROOMS[r].out.x,ROOMS[r].out.z]:[x,z],a=at(S.room,P.x,P.z),b=at(w.room,w.x,w.z);return Math.hypot(a[0]-b[0],a[1]-b[1]);};

// ---------------------------------------------------------------- the quests: which are open, and what each wants next
function cp3Jobs(){const s=cp3S(),o=[];for(const k in s.jobs){const c=(s.q['job_'+k]||{}).c||s.ch,D=CP3.D[c];if(!D||!D.jobs||!D.jobs[k])continue;let q=CP3.J[c+k];if(!q){const J=D.jobs[k],n=npcById(k);q=CP3.J[c+k]={id:'job_'+k,job:k,c,t:(n?n.def.name.split(' ')[0]:k)+'’s notice',
      steps:J.steps.concat([{do:'use',at:{r:'store',mark:['coyle_store','in_board']},h:[7,19.5],label:'Put the pin back',g:'Put the pin back in Caitlyn’s board.',sfx:'thud',say:'The same hole.',fx:{coins:J.pay,flag:['job1'],call:'pin'}}])};cp3Hang(q);}o.push(q);}return o;}
const cp3All=()=>{const D=cp3D(),Q=cp3S().q;return D?(D.q||[]).concat(...cp3Ds().slice(1).map(B=>(B.q||[]).filter(q=>Q[q.id])),cp3Jobs()):[];};
function cp3Open(){const s=cp3S(),o=[];for(const q of cp3All()){const st=s.q[q.id];if(st&&q.steps[st.i])o.push({q,st,p:q.steps[st.i]});}return o;}
function cp3Gates(){const s=cp3S();for(const q of cp3All()){if(q.until&&s.q[q.id]&&!cp3Is(q.until,q)){delete s.q[q.id];s.done[q.id]=S.day;CP3.gt=0;continue;}
    if(s.q[q.id]||s.done[q.id]||(q.until&&!cp3Is(q.until,q))||!cp3Is(q.gate,q))continue;s.q[q.id]={i:0,n:0,m:0,d:S.day,c:s.ch,b:cp3Base()};CP3.gt=0;v3Tell('quest',{id:q.id,phase:'open',i:0});}}
const cp3Main=e=>!!e.q.main&&!e.p.opt&&(!e.st.c||e.st.c===cp3Ch());   // (one that came along from an earlier chapter waits its turn behind this one's)
// it can be done now: the hour's right, you have what it wants, and it isn't only waiting for the morning
// ('has' is what a job at the bench is made of: the line doesn't send you there without it)
const cp3Doable=e=>!e.p.idle&&cp3Hr(e.p.h)&&cp3Is(e.p.if,e.q)&&cp3Need(e.q,e.p)&&cp3HasAll(e.p.has);
const cp3Hs=e=>e.p.h?Array.isArray(e.p.h[0])?e.p.h:[e.p.h]:[];
const cp3Fill=(e)=>String(e.p.g||e.q.t||'').replace(/\{n\}/g,()=>e.p.count==='stones'?kp3Bn():e.p.count==='planks'?nm3S().n:e.p.count==='ship'?S.shipped|0:e.p.count?bn3InBag(e.p.count):e.st.n||0);
const cp3Dry=()=>tiles.filter(t=>t.crop&&!t.gh&&!t.crop.watered&&t.crop.stage<3);
const cp3Near=(L,x,z)=>L.reduce((b,t)=>!b||Math.hypot(t.x-x,t.z-z)<Math.hypot(b.x-x,b.z-z)?t:b,null);
function cp3Water(){const L=cp3Dry();if(!L.length||!(st3S().tools||{}).can)return null;const t=cp3Near(L,P.x,P.z);
  if(S.water<=0)return ['The field','The can’s empty. Fill it at the well.',st3To({x:wellPos.x,z:wellPos.z+.6})];return ['The field',`${ST3_HOW.tool('can')} what’s dry. ${L.length} to water.`,st3To({x:t.x,z:t.z})];}
function cp3Plant(){if(tiles.some(t=>t.crop)||cp3F('picked')||!(S.seeds.turnip>0)||!(st3S().tools||{}).hoe)return null;const g=ST3_BY.grow&&ST3_BY.grow.goal();return g&&g[2]?['The field',g[1],g[2]]:null;}
// the touch the marker stands on, if you're near enough: the lamp, the bed, the chair, the bellows
function cp3Goalward(c){const g=CP3.g[2],d=g&&Math.hypot(P.x-g.x,P.z-g.z);if(!g||d>1.95)return c;let best=null,bd=.6;for(const it of interact){if(it.npc!==undefined||!it.label||(!it.v3&&!S.room)||(it.on&&!it.on()))continue;const q=Math.hypot(it.x-g.x,it.z-g.z)+(it.v3||it.label()==='Sleep'?0:.3);if(q<bd){bd=q;best=it;}}
  return best?{label:best.label(),ok:best.ok(),act:()=>best.act()}:c;}
// the goal's indoors and you're at its door: a press is the door, though somebody's standing on the step
function cp3Doorward(c){const e=CP3.cur,w=!S.room&&e&&(!c||c.label==='Talk')?cp3Where(e):null,o=w&&w.room&&ROOMS[w.room]&&ROOMS[w.room].out,g=CP3.g[2];if(!o||!g||Math.hypot(P.x-g.x,P.z-g.z)>1.95||Math.hypot(g.x-o.x,g.z-o.z)>2.2)return c;
  let best=null,bd=2.2;for(const it of interact){if(it.npc!==undefined||!it.label||(it.on&&!it.on())||!/^(Knock|Enter|Door|Go in|Read note)$/.test(it.label()))continue;const d=Math.hypot(it.x-g.x,it.z-g.z);if(d<bd){bd=d;best=it;}}return best?{label:best.label(),ok:best.ok(),act:()=>best.act()}:c;}
// ---- the one line, and the one marker
function cp3Goal(){const D=cp3D();if(!D||!cp3S().start)return ['Grandpa’s promises','',null];const s=cp3S(),k=CP3.kn;CP3.wait=null;
  if(k&&!S.room&&st3Near(k.p,45)||k&&S.room==='cabin'){const n=npcById(k.who);return [k.q.t,`${n?n.def.name.split(' ')[0]:'Somebody'}’s outside. See what they want.`,st3To(k.p)];}
  const O=cp3Open(),line=e=>{s.cur=e.q.id;CP3.cur=e;return [e.q.t,cp3Fill(e)+(e.p.book?st3Pad()||TOUCH?' It’s in the menu.':' Press J.':''),e.p.do==='until'&&!e.p.at?null:cp3Mark(cp3Where(e))];};CP3.cur=null;
  // what it wants isn't in your bag: its own line and what you have so far, or the table's `short` {g, at}: {n} is how many you have. No mark unless the table gives one
  const lack=(e,L)=>{const sh=e.p.short||{},q=sh.at&&cp3Pos(sh.at),nm=k=>k==='P:'?'Things you’ve grown':(itemInfo(k)||{}).name||k.slice(2);CP3.wait={h:18};
    return [e.q.t,sh.g?sh.g.replace(/\{n\}/g,L[0][1]):cp3Fill(e)+' '+(L.length>1||e.p.do==='make'?L.map(([k,n,m])=>`${nm(k)}: ${n} of ${m}.`).join(' '):L[0][2]===1?'You haven’t got it yet.':`You have ${L[0][1]}.`),q?cp3Mark({x:q.x,z:q.z,room:cp3Room(sh.at)}):null];};
  const f=O.find(e=>e.q.first);if(f)return line(f);
  if(s.pin){const e=O.find(e=>e.q.id===s.pin);if(e&&!e.p.idle&&cp3Is(e.p.if,e.q)){const L=cp3Lacks(e);if(L.length&&e.p.do!=='make')return lack(e,L);if(cp3Hr(e.p.h))return line(e);}}   // picked in the book: that, whatever else there is
  // is there time: to get there before they've gone home (about an hour for ninety paces), and for what's far, to be back before it's dark.
  // After that only what's for the night, or what's right in front of you
  const night=!s.trip&&(S.hour>=18.8||S.hour<5),far=e=>{const w=cp3Where(e);e._x=w?w.room&&ROOMS[w.room]&&ROOMS[w.room].out?ROOMS[w.room].out.x:w.x:0;return e._f=cp3Far(w);},time=e=>{const d=far(e);if(e.q.night||d<12)return true;const h=cp3Hs(e).find(h=>S.hour>=h[0]&&S.hour<h[1]);if(h&&S.hour+d/90>h[1]-.2)return false;return h&&h[1]>=20||S.hour<(d>45&&e._x>40?17.4:18.8)&&S.hour>=5;};
  const can=O.filter(e=>cp3Doable(e)&&time(e)),by=L=>L.sort((a,b)=>a._f-b._f)[0],near=by(can.filter(cp3Main));let cur=can.find(e=>e.q.id===s.cur&&cp3Main(e));
  if(cur&&near!==cur&&cur._f>60&&near._f<45)cur=null;   // what's near first, before the long walk
  const home=!S.room&&Math.hypot(P.x+25,P.z+26)<45||S.room==='cabin',field=!s.trip&&!night&&(cp3Plant()||cp3Water());if(field&&home&&S.hour<12&&!(cur&&cur._f<45))return field;   // and the field first of a morning
  if(cur||near)return line(cur||near);if(field)return field;const o=!night&&by(can.filter(e=>!e.p.opt));if(o)return line(o);
  // something later today: the time can be let go by on the porch
  let w=null;for(const e of O.filter(cp3Main))for(const h of cp3Hs(e))if(!e.p.idle&&h[0]>S.hour&&(!w||h[0]<w.h)&&cp3Is(e.p.if,e.q)&&cp3Need(e.q,e.p))w={h:h[0],e};
  if(w&&!night&&S.hour>5){CP3.wait=w;const e=w.e,at=cp3Pos(cp3Spots(e.p)[0]);return [e.q.t,`${cp3Fill(e)} Sit a while first.`,s.trip?cp3Mark(cp3Where(e)):st3To(st3At('farmhouse','chair',-1.2,-9.4))];}
  if(!night&&S.hour<17.4)for(const m of [1,0]){const L=O.filter(e=>!!cp3Main(e)===!!m&&!e.p.idle&&!e.p.opt&&cp3Is(e.p.if,e.q)&&cp3Lacks(e).length);L.forEach(far);const e=by(L);if(e)return lack(e,cp3Lacks(e));}
  if(s.trip)return [D.t||'','',null];
  if(!night&&S.hour>=17.4&&S.hour<18&&st3Lit()){CP3.wait={h:18.9};return ['Evening','That’s the day. Sit a while, or turn in.',st3To(st3At('farmhouse','chair',-1.2,-9.4))];}
  if(night||S.hour>=17.4)return st3Lit()?['Night','That’s the day. Go to bed.',st3To(st3Bed(),'cabin')]:['Night','Light the lamp in the window.',st3To(st3LampAt(),'cabin')];
  if(!(D.q||[]).length)return ['Hollow Acre','The day’s yours.',null];
  CP3.wait={h:18};return [D.t||'Grandpa’s promises',D.idle&&D.ch>2?D.idle+' You could sit on the porch.':'Nothing more today. The day’s yours, or you could sit on the porch.',st3To(st3At('farmhouse','chair',-1.2,-9.4))];}

// ---------------------------------------------------------------- the script's rows, in the talk box
function cp3Rows(R){const o=[];let ev=null;for(const r of R||[]){let L;if(r[0]==='!'){ev=r[1]+':'+r[2];continue;}if(r[0]==='?')L={c:r[1].map(([a,B])=>[a,cp3Rows(B)])};
    else if(r[0]==='')L={t:r[1]};else if(r[0]==='all')L={t:'Everyone: '+r[2]};else L={w:r[0],t:r[2],x:CP3_X[r[1]]||'neutral'};if(ev){L.ev=ev;ev=null;}o.push(L);}return o;}
function cp3Ev(e){const [k,v]=String(e).split(':');if(k==='flag'){cp3S().f[v]=S.day;}else if(k==='sfx'){SFX[v]&&SFX[v]();}else if(k==='call'&&CP3_FX[v])CP3_FX[v]();}
function cp3Say(L,done,scene){const end=()=>{CP3.busy=false;done&&done();};if(!L.length){end();return;}CP3.busy=true;tk3Say(L,end,{scene:!!scene,on:cp3Ev});}
// a block by its id ('id/2' is what comes after the part that's played by hand), or rows as they stand
function cp3Play(ref,done){if(Array.isArray(ref)){cp3Say(cp3Rows(ref),done,true);return;}const [id,n]=String(ref).split('/'),b=cp3B(id);
  if(v3Has('cut3')&&CUT3.scenes[ref]){CP3.busy=ST3.busy=true;let over=false;const end=()=>{if(over)return;over=true;CP3.busy=ST3.busy=false;done&&done();};v3Tell('scene',{id:ref,phase:'start'});let ok=false;try{ok=cut3Play(ref,end);}catch(e){console.error(e);}if(ok!==false)return;over=true;CP3.busy=ST3.busy=false;}
  if(!b){console.warn('no block '+ref);done&&done();return;}cp3Say(cp3Rows(b[0]==='s'?b[2][(n||1)-1]:b[2]),done,b[0]==='s');}

// ---------------------------------------------------------------- a step done: what's handed over, what's said, what it gives, and on to the next
function cp3Take(o){for(const k in o||{}){if(k==='P:'){S.basket.sort((a,b)=>(b.value||0)-(a.value||0)).splice(0,o[k]);syncSlots();}else sto3Out(k,o[k]);}syncSlots();}
function cp3Give(o){for(const k in o||{}){if(k==='P:fish')for(let i=0;i<o[k];i++){S.basket.push({kind:'fish',value:12});S.fishCaught=(S.fishCaught||0)+1;}else sto3Give(k,o[k]);}syncSlots();try{renderHotbar();}catch(e){}}
function cp3Fx(f,q){if(!f)return;const s=cp3S();if(f.days)cp3Gone(f.days);for(const k of f.flag||[])s.f[k]=S.day;if(f.mark)s.f['@'+f.mark]=S.day;if(f.coins){S.coins+=f.coins;SFX.coin&&SFX.coin();}if(f.energy)S.energy=S.energyMax;if(f.give)cp3Give(f.give);
  for(const k in f.heart||{})try{addFriend(k,f.heart[k]);}catch(e){}if(f.teach)bn3Teach(f.teach);if(f.odd)st3Odd(f.odd);if(f.fear)try{fearAdd(f.fear,'dark');}catch(e){}if(f.kept)cp3Keep(q);if(f.call&&CP3_FX[f.call])CP3_FX[f.call](q);if(f.names)s.names=f.names;if(f.date!==undefined){s.date=Math.max(0,f.date);if(f.date<0)s.d0=S.day+1;}for(const k in f.open||{})k==='bridge'?val3Bridge(f.open[k]):val3Open(k);
  if(f.trip!==undefined)s.trip=f.trip;
  if(f.sleep)cp3Sleep(f.sleep);else if(f.hour)cp3Clk(f.hour,f);if(f.to&&!f.sleep)cp3Goto(f.to,f.card||f.chapter);if(f.say)st3Say(f.say,3);try{updateHud();}catch(e){}if(f.card){if(s.page)s.page=2;else cp3Card();}if(f.chapter)setTimeout(()=>cp3Chapter(f.chapter),60);}
function cp3Keep(q){if(q&&q.keep&&!st3S().kept[q.keep]){st3S().kept[q.keep]=S.day;SFX.page&&SFX.page();}}
// to another place, or into a room: in the dark, never in sight
function cp3Goto(at,now){const p=cp3Pos(at),go=()=>{S.room=cp3Room(at);P.x=p.x;P.z=p.z;P.anim=null;CP3.gt=0;};if(!p)return;if(now||typeof wk3Dark==='function'&&wk3Dark()){go();fade(1);setTimeout(()=>fade(0),260);return;}
  S.mode='trans';fade(1);setTimeout(()=>{go();S.mode='play';fade(0);},900);}
// days you're away for: the valley goes on without you, and it's looked after. Watered, fed, what's ripe picked and laid by, the lamp lit each evening (but the last)
function cp3Gone(n){const h=S.hour,m=S.mode,r=S.room,x=P.x,z=P.z;S.mode='trans';ST3.hush=performance.now()+6000;for(let i=0;i<n;i++){for(const t of tiles){const c=t.crop;if(!c||t.gh)continue;if(c.stage>=3){S.basket.push({kind:c.type,value:SEEDS[c.type].sell});t.crop=null;}else{c.watered=true;t.wet=true;}}
    const L=kp3S().lamp;kp3SetLit(i<n-1?1:0,true);L.oil=i<n-1?KP3_FULL:0;S.hour=22;newDay(`Day ${S.day+1}.`);}
  S.hour=h;S.mode=m;S.room=r;P.x=x;P.z=z;S.energy=S.energyMax;CP3.gt=0;syncSlots();try{updateHud();}catch(e){}}
// aboard the train the table keeps the day: the clock stands at half past nine till you draw your curtain, and at two till it's light. No day turns, nobody rings a bell
function cp3Aboard(){const t=cp3S().trip;if(!t)return;const cap=t%1?25.9:21.5;if(S.hour>cap)S.hour=cap;S.bellRung=S.dusk=true;
  if(typeof N9C_UOF!=='undefined')for(const [k] of cp3Cars()){const u=N9C_UOF[k];if(!u)continue;if(!ROOMS[k]){if(!N9K.kitReady){n9cKitFetch();break;}n9cBuild(u);}n9cShellTick(u);}}   // (the cars n9consist.js puts together by itself are asked for as you come aboard)
// its cars, from the front: a table's `cars` [[room, name], ...]. You go from one to the next by the doors at their ends; the front is to the right
// the clock goes on to an hour, never back to one. Back to an early hour is the next morning: after a night, or days away
function cp3Clk(h,f){if(h>=S.hour||h<9&&(S.hour>=17||f&&(f.days||f.trip!==undefined)))S.hour=h;}
const cp3Cars=()=>{const D=cp3D();return (D&&D.cars)||[];},cp3Car=k=>cp3Cars().findIndex(c=>c[0]===k);
const cp3Beyond=d=>{const i=cp3Car(S.room),c=i>=0&&cp3Cars()[i-d];return c&&ROOMS[c[0]]?c:null;};
const cp3End=(k,d)=>{const R=ROOMS[k];return {x:d>0?R.ox+R.w-.75:R.ox+.75,z:R.oz+1.8};};   // d 1: the end nearer the front
// a night somewhere else: the day turns, and you wake where you lay down
function cp3Sleep(at){S.mode='trans';fade(1);setTimeout(()=>{newDay(`Day ${S.day+1}.`);const p=cp3Pos(at);S.room=null;P.x=p.x;P.z=p.z;P.dir='S';P.fx=0;P.fz=1;P.anim=null;S.hour=6.3;CP3.gt=0;fade(0);S.mode='play';setTimeout(st3Save,300);},1300);}
// how much longer the window lamp goes on one fill: brass, two nights; the storm glass, three (keep3.js burns it by this)
const cp3Slower=()=>cp3F('storm')?3:cp3F('brass')?2:1;
// somebody sees to the lamp when you're away for the night
function cp3Sits(){const L=kp3S().lamp;if(!cp3F('sitter')||L.lit||S.hour<18.2||S.hour>=26||S.room==='cabin'||Math.hypot(P.x+4,P.z+8)<70)return;if(S.room&&ROOMS[S.room]&&ROOMS[S.room].out&&Math.hypot(ROOMS[S.room].out.x+4,ROOMS[S.room].out.z+8)<70)return;L.oil=KP3_FULL;kp3SetLit(1,true);cp3S().sat=S.day;}
function cp3Do(q,p,tell){if(CP3.busy)return;const D=cp3D(),st=cp3S().q[q.id];if(!st)return;CP3.busy=true;CP3.tug=null;   // what it takes is taken in the same breath as the step moves on: closed in the middle of the talk, the game has saved neither
  let ref=p.play;if(p.alt&&cp3Is(p.alt[0],q))ref=p.alt[1];const L=[];if(p.before&&cp3Is(p.before[0],q))L.push(d=>cp3Play(p.before[1],d));if(p.fade)L.push(d=>{fade(1);setTimeout(d,500);});tell=tell||p.tell;if(tell)L.push(d=>cp3Say(tell.map(t=>({t})),d,true));
  if(ref)L.push(d=>cp3Play(ref,d));if(p.then)L.push(d=>CP3_FX[p.then](d));L.push(d=>{if(p.say)st3Say(p.say,3);cp3Take(p.take);cp3Next(q);if(p.fade)fade(0);d();});
  const run=()=>{const f=L.shift();if(f){CP3.busy=true;f(run);}else CP3.busy=false;};run();}
function cp3Next(q){const s=cp3S(),st=s.q[q.id];if(!st)return;const p=q.steps[st.i];cp3Fx(p&&p.fx,q);if(!s.q[q.id])return;cp3At(q,st.i+1);}
function cp3At(q,i){const s=cp3S(),st=s.q[q.id];Object.assign(st,{i,n:0,m:0,d:S.day,b:cp3Base()});CP3.gt=0;CP3.away=0;CP3.tug=null;
  if(i>=q.steps.length){delete s.q[q.id];if(!q.job)s.done[q.id]=S.day;if(s.cur===q.id)s.cur='';if(s.pin===q.id)s.pin='';cp3Keep(q);v3Tell('quest',{id:q.id,phase:'done',i});cp3Gates();}else{v3Tell('quest',{id:q.id,phase:'step',i});if(q.steps[i].skip&&cp3Is(q.steps[i].skip,q)){cp3At(q,i+1);return;}}
  setTimeout(st3Save,300);}
// a real game in the place of a `use` step's presses: real:"fair_toss". Whoever builds it puts it here, CP3_REAL.fair_toss=(done,{q,i})=>{...}, and ends it with
// done('miss'|'fair'|'good'): the whole step's done, and tells[...] is what's said, else tell. done() with nothing: they left it, the step stands. Until it's here, the presses are
const CP3_REAL={};
function cp3Touch(q,p,k){const s=cp3S(),st=s.q[q.id];if(!st||CP3.busy)return;if(!cp3Need(q,p)){const n=Object.keys(p.need).find(x=>!cp3Has(x,p.need[x])),w=n==='P:'?'things you’ve grown':bn3Look(n).name.toLowerCase();st3Say(`Not yet. That wants ${p.need[n]} × ${w}, and you’ve ${n==='P:'?S.basket.length:bn3InBag(n)}.`,2.6);SFX.deny&&SFX.deny();return;}
  s.cur=q.id;if(p.do==='tug'){cp3Tug(q,p);return;}
  if(p.do==='game'){CP3.busy=true;mg4Run({scene:p.scene,steps:p.steps,reveal:m4ico(p.icon||'wood')},p.name,sc=>{CP3.busy=false;if(sc<.35&&p.low&&(st.n=(st.n||0)+1)<3){cp3Say(cp3Rows(p.low));return;}cp3Do(q,p);},p.icon);return;}
  if(p.real&&CP3_REAL[p.real]){let over=false;CP3.busy=true;try{CP3_REAL[p.real](x=>{if(over)return;over=true;CP3.busy=false;CP3.gt=0;if(s.q[q.id]===st&&/^(miss|fair|good)$/.test(x))cp3Do(q,p,(p.tells||{})[x]);},{q:q.id,i:st.i});return;}catch(e){console.error('chap3 '+p.real,e);over=true;CP3.busy=false;}}
  const go=()=>{if(s.q[q.id]!==st)return;if(p.till>S.hour)S.hour+=(p.till-S.hour)/Math.max(1,(p.n||1)-st.n);st.n+=p.by||1;   // (till: a day's work takes the day: with every piece of it the clock goes on, and it stays there)
    st.m|=1<<k;if(p.by&&k)st.n=Math.min(st.n,p.n);if(p.sfx&&SFX[p.sfx])p.sfx==='thud'?SFX.thud(0,.3):SFX[p.sfx]();cp3Give(p.each);const at=cp3Pos(cp3Spots(p)[k]);if(at&&p.anim)burst(at.x,at.z-.1,8,'#c8a468',1,.7,2);CP3.gt=0;if(st.n>=(p.n||1))cp3Do(q,p);};
  const at=cp3Pos(cp3Spots(p)[k]);if(at)faceTo(at.x,at.z);if(p.anim)startAnim(p.anim,.7,at,go);else go();}
// the third tug: the first two are only manners
function cp3Tug(q,p){const T=CP3.tug;if(!T){const a=cp3Pos(cp3Spots(p)[0]);CP3.tug={q,p,n:0,t:0,at:1.6+Math.random()*1.4,x:a.x+2.6,z:a.z+1.2};SFX.splash&&SFX.splash(.4);st3Say('Out past the lilies.',1.6);return;}
  if(T.n>=3){CP3.tug=null;SFX.splash&&SFX.splash();burst(T.x,T.z,16,'#9fc0e0',2,.7,3);cp3Do(q,p);return;}CP3.tug=null;st3Say(T.n?'Too soon. It’s gone.':'Nothing on it yet.',1.8);if(T.n&&p.low)cp3Say(cp3Rows(p.low));}
function cp3TugTick(dt){const T=CP3.tug;if(!T)return;if(!st3Near(cp3Pos(cp3Spots(T.p)[0]),3.4)){CP3.tug=null;return;}T.t+=dt;if(T.t<T.at)return;
  if(T.n>=3){CP3.tug=null;st3Say('It lets go.',1.6);return;}T.n++;T.t=0;T.at=T.n>=3?2.6:1.5+Math.random()*1.6;T.dip=.5;SFX.splash&&SFX.splash(.25);burst(T.x,T.z,6,'#bcd4e8',.8,.5,2);st3Say(['','A tug.','Another.','The third. Pull!'][T.n],T.n>=3?2.4:1.2);}

// ---------------------------------------------------------------- the few things that can't be said in a table. fx.call and events ask for them by name
const CP3_FX={
  hens0(){S.henN=0;try{henSync();}catch(e){}},hens(){S.henN=3;try{henSync();}catch(e){}},
  hen(){const p=st3At('farm_yard','barn');HENS.push({x:p.x+(Math.random()-.5)*2,z:p.z+1.4+Math.random(),tx:10,tz:-2,t:Math.random()*5,wait:1,peck:1,flip:Math.random()<.5});S.henN=HENS.length;if(A.ok)for(const [t,f] of [[0,620],[.13,560],[.3,760]])A.tone(f,.07,'triangle',.05,{delay:t,slide:f*.6});},
  brass(){cp3S().f.brass=S.day;},storm(){cp3S().f.storm=S.day;},hearth(){cp3S().f.hearth=S.day;},sitter(){cp3S().f.sitter=cp3S().f.sitter||S.day;},
  rod(){st3S().tools.rod=1;S.rod=S.rod||1;try{syncSlots();renderHotbar();}catch(e){}},
  pond(){CP3.fl=performance.now();},
  dusk_save(){cp3DuskSave();},ending(){cp3S().page=1;cp3Ending();},
  board(){cp3Board();},pin(q){const s=cp3S();delete s.jobs[q.job];s.seen['job_'+q.job]=S.day;},
  // the morning it's at the door. The Keeper's part has the picture of it (keep3.js) for as long as nobody has staged the scene
  bdoor(done){const next=()=>cp3Play('ch2_13_back_door/2',done);if(typeof kp3BackDoor!=='function'||CUT3.scenes.ch2_13_back_door){next();return;}const k=kp3S();k.seen.bdoor=0;k.bdoor=S.day-1;kp3BackDoor();const w=setInterval(()=>{if(S.mode!=='play')return;clearInterval(w);next();},200);}};
// ---- an ending's last page, over black: back to the dusk it all hangs on, on with what comes after, or the title. It stands until it's answered, a reload or not.
// That dusk is a save of its own: written once for a farm, never over itself. `farm` tells whose it is, `ends` which endings you've seen from it
const CP3_DUSK=()=>SAVE_KEY+'_dusk';
function cp3Dusk(){try{const d=JSON.parse(localStorage.getItem(CP3_DUSK())||'null'),f=cp3S().farm;return d&&d.v===1&&f&&d.S.v3.chap.farm===f?d:null;}catch(e){return null;}}
function cp3DuskSave(){const s=cp3S();if(HOST.role==='guest'||cp3Dusk())return;s.farm=s.farm||Date.now().toString(36)+Math.random().toString(36).slice(2,6);try{localStorage.setItem(CP3_DUSK(),JSON.stringify(saveData(true)));savedMark('Harvest Night, dusk: saved');}catch(e){console.error(e);}}
function cp3Ending(){const s=cp3S();if(!s.page||$('cp3End'))return;const d=cp3Dusk(),el=document.createElement('div');el.id='cp3End';el.setAttribute('role','dialog');el.setAttribute('aria-label','The end of the story');S.paused=true;
  el.style.cssText='position:fixed;inset:0;z-index:4100;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;background:#000;padding:24px';
  const B=(t,f)=>{const b=document.createElement('button');b.className='begin';b.textContent=t;b.style.cssText='margin:0;min-width:min(340px,86vw)';b.onclick=()=>{for(const x of el.children)x.disabled=true;f();};el.appendChild(b);return b;},again=k=>{S.mode='trans';if(k)try{sessionStorage.setItem('cp3Dusk','1');}catch(e){}location.reload();};
  if(d)B('Go back to Harvest Night, dusk',()=>{d.S.v3.chap.ends=[...new Set([].concat(s.ends||[],d.S.v3.chap.ends||[],S.end||[]))];localStorage.setItem(SAVE_KEY,JSON.stringify(d));again(1);});
  B('Go on',()=>{const c=s.page;s.page=0;S.paused=false;el.remove();if(c===2)cp3Card();setTimeout(st3Save,300);});
  B('Title',()=>{S.paused=false;st3Save();saveGame(true);again();});
  $('app').appendChild(el);el.firstChild.focus();}
{let f=null;try{f=sessionStorage.getItem('cp3Dusk');sessionStorage.removeItem('cp3Dusk');}catch(e){}if(f){const go=()=>{const b=$('cont');if($('loadScr')||S.mode!=='title'||!b){setTimeout(go,250);return;}b.click();};setTimeout(go,300);}}
// ---- the chapter's end: its card (unless the staged scene named after it has shown it already), and the next one's file
function cp3Card(){const s=cp3S(),D=cp3D(),n=s.ch+1;const c=D.card||[String(s.ch),D.t];if(!(c[2]&&CUT3.scenes[c[2]]))setTimeout(()=>st3Card(c[0],c[1]),600);s.end=s.end||{};s.end[s.ch]=S.day;setTimeout(()=>cp3Chapter(n),50);}
// what's still open goes with you, and so does a notice you've taken down
function cp3Chapter(n){const s=cp3S(),o=s.ch;for(const id in s.q){const t=s.q[id];if(!t.c)t.c=o||n;}s.ch=n;s.back=[...new Set(Object.values(s.q).map(t=>t.c).concat(o||[]))].filter(c=>c>=2&&c!==n);s.cur='';if(!s.q[s.pin])s.pin='';CP3.gt=0;CP3.kn=null;s.start=0;cp3Load(n);v3Tell('chapter',{n});setTimeout(st3Save,700);}

// ---------------------------------------------------------------- talking: a quest's own words, then what they say after it, then a line while they wait, then their day
function cp3Talk(n){const D=cp3D();if(!D||CP3.busy)return false;const id=n.def.id,s=cp3S(),K=CP3.kn;if(K&&K.who===id){cp3Knocked();return true;}const O=cp3Open().sort((a,b)=>(b.q.id===s.cur)-(a.q.id===s.cur));
  const ev=p=>{const H=cp3Hs({p});return !H.length||H.some(h=>S.hour>=h[0]-.01&&S.hour<h[1]);};   // what's said of an evening isn't said at noon
  for(const e of O)if(e.p.do==='talk'&&e.p.who===id&&(ev(e.p)||!e.q.night)&&cp3Is(e.p.if,e.q)&&cp3Need(e.q,e.p)){s.cur=e.q.id;cp3Do(e.q,e.p);return true;}
  for(const q of [].concat(...cp3Ds().map(D=>D.q||[]))){const k='L_'+q.id+'_'+id;if(q.later&&q.later[id]&&s.done[q.id]&&!s.seen[k]){s.seen[k]=S.day;cp3Play(q.later[id]);return true;}}
  for(const e of O){const w=e.q.wait&&e.q.wait[id],R=w&&cp3B(w)&&cp3B(w)[2].filter(r=>r[0]===id);if(!R||!R.length)continue;const k='W_'+w+'_'+id,i=s.seen[k]|0;if(i<R.length){s.seen[k]=i+1;cp3Say(cp3Rows([R[i]]));return true;}}
  return cp3Own(n);}
// ---- everyday talk (the script's own lines, by the column they're in): what fits this hour and hasn't been heard yet
function cp3When(id){const D=cp3D(),s=cp3S(),o=[];if(!S.room&&(S.hour>=19.8||S.hour<5))return ['dark'];if(typeof raining==='function'&&raining())o.push('rain');for(const t in D.when||{})if(cp3Is(D.when[t]))o.push(t);
  const q=(D.q||[]).find(x=>x.keep===id);if(q?st3S().kept[id]:cp3Kept()>=4)o.push('kept');if(typeof seasonNow==='function'&&D.ch>12)o.push(seasonNow());if(S.hour<12)o.push('morning');if(S.hour>=17)o.push('evening');o.push('day');return o;}
function cp3Own(n){const D=cp3D(),id=n.def.id,L=D.o[id];if(!L)return false;const s=cp3S(),k='O'+D.ch+'_'+id;let b=s.seen[k]|0,r=null;const W=cp3When(id);
  for(const t of W){const i=L.findIndex((x,j)=>x[0]===t&&!(b>>j&1));if(i>=0){r=L[i];b|=1<<i;break;}}
  if(!r){const A=L.filter(x=>W.includes(x[0]));if(!A.length)return false;const T=s.seen[k+'n']|0;s.seen[k+'n']=T+1;r=A[(T+S.day)%A.length];}s.seen[k]=b;
  const q=[{w:id,t:r[2],x:CP3_X[r[1]]}],C=[];if(id==='mae'&&S.room==='store')C.push(['“Let me see the shelves.”',()=>openShop('mae')]);
  if(cp3F('gifts')&&W[0]!=='dark'&&S.gifted[id]!==S.day&&typeof giftKeys==='function'&&giftKeys().length&&PEOPLE[id])C.push(['“I brought you something.”',()=>cp3Gift(n)]);if(C.length)q.push({c:C.concat([['“Just saying hello.”',[]]])});
  tk3Say(q);try{S.talkedToday=S.talkedToday||{};if(!S.talkedToday[id]){S.talkedToday[id]=1;addFriend(id,12);}}catch(e){}return true;}
function cp3Gift(n){S.paused=true;talkingTo=n;$('talkName').textContent=n.def.name;$('talkRole').textContent=n.def.role||'';$('talkTrade').hidden=true;$('talk').hidden=false;openGift(n);}

// ---------------------------------------------------------------- the order book: what's open, each to be followed at a touch; and what you wrote down after
const CP3_CSS='#noteText .cp3q{display:block;width:100%;box-sizing:border-box;text-align:left;font:inherit;color:#2a1a0e;background:rgba(184,90,26,.1);border:0;border-left:3px solid #b8824a;padding:7px 10px;margin:4px 0;min-height:42px;cursor:pointer}#noteText .cp3q.on{border-left-color:#b8371a;background:rgba(184,90,26,.24)}#noteText .cp3q small{display:block;opacity:.75;font-size:.86em}#noteText .cp3q:focus-visible,#noteText .cp3q:hover{outline:2px solid #b85a1a}';
const cp3Esc=t=>tk3Fill(String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;'));
const cp3Clock=h=>{const f=Math.floor(h),m=Math.round((h-f)*60),q=f%12||12;return q+(m?':'+String(m).padStart(2,'0'):'')+(f<12?' am':' pm');};
function cp3BookHtml(h){const D=cp3D(),s=cp3S();if(!D)return h;const O=cp3Open(),hr=e=>{const H=e.p.h&&!cp3Hr(e.p.h)?Array.isArray(e.p.h[0])?e.p.h:[e.p.h]:null;return H?` (${H.map(x=>cp3Clock(x[0])+' to '+cp3Clock(x[1])).join(', or ')})`:'';},B=e=>`<button type="button" class="cp3q${s.cur===e.q.id?' on':''}" data-cp3="${e.q.id}">${cp3Esc(e.q.t)}<small>${cp3Esc(cp3Fill(e)+hr(e))}</small></button>`;
  const m=O.filter(cp3Main),o=O.filter(e=>!cp3Main(e)),mine=(D.q||[]).filter(q=>s.done[q.id]&&q.mine).map(q=>`<p class="mine">${cp3Esc(q.mine)}</p>`).join('');
  const top=(m.length?'<h4>To do</h4>'+m.map(B).join(''):'')+(o.length?'<h4>If you’ve time</h4>'+o.map(B).join(''):'');
  h=h.replace(/<p class="now">[\s\S]*?<\/p>/,'').replace('<h4>In his hand</h4>',()=>top+'<h4>In his hand</h4>');if(mine)h=/<h4>Things that/.test(h)?h.replace('<h4>Things that',()=>'<h4>Since then</h4>'+mine+'<h4>Things that'):h.replace(/<\/div>$/,()=>'<h4>Since then</h4>'+mine+'</div>');return h;}
// ---- Caitlyn's corkboard: three notices a day, three days to do each
function cp3Notices(){const D=cp3D(),s=cp3S(),K=Object.keys(D.jobs||{}).filter(k=>cp3Is(D.jobs[k].if)&&!s.jobs[k]&&!(s.seen['job_'+k]>S.day-3)),o=[];for(let i=0;i<K.length&&o.length<3;i++){const k=K[(S.day*3+i)%K.length];if(!o.includes(k))o.push(k);}return o;}
function cp3Board(){const D=cp3D(),s=cp3S(),L=cp3Notices(),n=Object.keys(s.jobs).length,nm=k=>{const q=npcById(k);return q?q.def.name.split(' ')[0]:k;};SFX.page&&SFX.page();
  openNote('<div class="bk3"><h3>Caitlyn’s corkboard</h3><p>Under the notices the cork is thick with old paper.</p>'+(n?`<p class="now">${n===1?'You have one notice down.':`You have ${n} notices down.`} Put the pins back when they’re done.</p>`:'')+(n<3?L:[]).map(k=>`<button type="button" class="cp3q" data-cp3job="${k}">${cp3Esc(D.jobs[k].say)}<small>${nm(k)}. ${D.jobs[k].pay} coins.</small></button>`).join('')+'</div>','Leave it');}
function cp3Click(e){const b=e.target&&e.target.closest&&e.target.closest('[data-cp3],[data-cp3job]');if(!b||!cp3On())return;const s=cp3S();if(b.dataset.cp3job){const k=b.dataset.cp3job;s.jobs[k]=S.day;cp3Gates();s.cur=s.pin='job_'+k;}else s.cur=s.pin=b.dataset.cp3;CP3.gt=0;SFX.page&&SFX.page();$('noteClose').click();}

// ---------------------------------------------------------------- who's where: the chapter's hours, the people it stands somewhere, and whoever's come to your gate
function cp3Want(n){const D=cp3D(),id=n&&n.def&&n.def.id;if(!D||!id)return null;const G=D.gather;if(G&&(!G.who||G.who.includes(id))&&cp3Is(G.if))return G.key;for(const [a,b,k] of (D.hours&&D.hours[id])||[])if(S.hour>=a&&S.hour<b)return k;return null;}
function cp3Cast(){const want={};for(const c of [].concat(...cp3Ds().map(D=>cp3Theirs(D,'cast')))){if(!cp3Is(c.if))continue;const L=cp3Arr(c.who),m=c.thin?c.thin[Math.min(c.thin.length-1,kp3Bn())]:L.length;L.forEach((id,i)=>{if(i<m&&!want[id])want[id]=[c,i];});}
  if(CP3.kn)want[CP3.kn.who]=null;
  // another row than the one that put them there: they go on to that one's place
  for(const id in want){if(!want[id])continue;const [c,i]=want[id],k=JSON.stringify([c.at,c.dir||'S',c.lamp||0,Array.isArray(c.who)?i:0]);if(ST3.cast[id]&&(!CP3.put[id]||CP3.put[id]===k))continue;const p=Array.isArray(c.who)?st3At(c.at[0],c.at[1]+(i+1)):cp3Pos(c.at);if(p&&cp3Put(id,p.x,p.z,c.dir||'S',{lamp:c.lamp?2:0}))CP3.put[id]=k;}
  for(const id in CP3.put)if(!(id in want)){delete CP3.put[id];if(ST3.cast[id])cp3Off(id);}}
function cp3Knock(){const D=cp3D(),s=cp3S(),K=CP3.kn;if(K){if(K.gone||!s.q[K.q.id]||!cp3Hr(K.k.h)){const c=ST3.cast[K.who];CP3.kn=null;if(c){const r=st3At('farm_lane','road');st3Walk(K.who,r.x+4,r.z+7,{away:true,fix:1});}}return;}
  if(!D||S.mode!=='play'||CP3.busy)return;for(const q of cp3All()){const k=q.knock,st=s.q[q.id];if(!k||!st||!cp3Hr(k.h)||(k.day&&S.day<k.day)||(k.since&&!cp3Is({since:k.since}))||(k.step!==undefined&&st.i!==k.step)||(k.again?s.seen['K_'+q.id]===S.day:s.seen['K_'+q.id])||ST3.cast[k.who])continue;
    const p=cp3Pos(k.at);CP3.kn={q,k,who:k.who,p,far:1};if(!cp3Put(k.who,p.x,p.z,'S',{done:()=>{if(CP3.kn&&CP3.kn.who===k.who){CP3.kn.far=0;cp3Knocks();}}})){CP3.kn=null;continue;}return;}}
function cp3Knocks(){if(S.room==='cabin')for(let i=0;i<3;i++)setTimeout(()=>SFX.thud(0,.22),i*230);}
function cp3Knocked(){const K=CP3.kn,s=cp3S();if(!K||K.gone)return;K.gone=1;cp3Play(K.k.play,()=>{s.seen['K_'+K.q.id]=S.day;cp3Fx(K.k.fx,K.q);if(K.k.to!==undefined&&s.q[K.q.id])cp3At(K.q,K.k.to);CP3.gt=0;});}

// ---------------------------------------------------------------- Max: a few paces behind you, never in the corn, nor over the low fence by dark
// He goes in your own steps, at your pace: how far he is behind sets how fast he goes, and that changes gently, so he never stops and starts while you walk
function cp3Dog(dt){if(!cp3F('tuck')){CP3.dog=null;return;}let d=CP3.dog;const room=S.room||null,stay=!!d&&!room&&!d.room&&((typeof KP3!=='undefined'&&!!KP3.walk)||t3Dist(P.x,P.z)==='corn');
  if(stay){d.tr.length=0;d.mv=0;d.v=0;d.s=Math.min(9,Math.max(1.5,d.s+dt));d.d=P.x<d.x?-1:1;return;}   // he sits down on this side of it, and waits
  if(!d||d.room!==room||Math.hypot(d.x-P.x,d.z-P.z)>26)d=CP3.dog={x:P.x-P.fx*1.2,z:P.z-P.fz*1.2,room,tr:[],d:1,s:0,mv:0,v:0,hx:0,hz:0};
  const T=d.tr,H=Math.hypot,l=T[T.length-1];if(!l||H(l[0]-P.x,l[1]-P.z)>.4)T.push([P.x,P.z]);
  for(let i=T.length-1;i>0;i--)if(H(T[i][0]-d.x,T[i][1]-d.z)<.5){T.splice(0,i);break;}   // you came back past him: he turns round, and doesn't walk the loop
  let L=0,x=d.x,z=d.z;for(const q of T){L+=H(q[0]-x,q[1]-z);x=q[0];z=q[1];}L+=H(P.x-x,P.z-z);
  const F=room?1.3:2.7,on=d.v>0,want=L>F+(on?0:.45)?Math.min(8,Math.max(1.1,(L-F)*(room?3.4:2.6))):0;
  d.v+=(want-d.v)*Math.min(1,dt*(want>d.v?6:9));if(!want&&d.v<.6)d.v=0;
  let r=d.v*dt,mx=0,mz=0;while(r>1e-6&&T.length){const q=T[0],dx=q[0]-d.x,dz=q[1]-d.z,D=H(dx,dz),k=D<=r?1:r/D;d.x+=dx*k;d.z+=dz*k;mx+=dx*k;mz+=dz*k;r-=D*k;if(k===1)T.shift();else break;}
  if(d.v>0){const k=Math.min(1,dt*12);d.hx=(d.hx||0)+(mx/dt-(d.hx||0))*k;d.hz=(d.hz||0)+(mz/dt-(d.hz||0))*k;const ax=Math.abs(d.hx),az=Math.abs(d.hz),side=d.f==='E'||d.f==='W'||!d.f;   // he looks another way only once he goes another way
    if(ax+az>.2){if(ax>=az*(side?.75:1.3)){d.f=d.hx<0?'W':'E';d.d=d.hx<0?-1:1;}else d.f=d.hz<0?'N':'S';}d.fast=d.v>(d.fast?3.1:3.9);d.w=(d.w||0)+H(mx,mz);d.s=0;}else{d.hx=d.hz=0;d.s+=dt;}d.mv=d.v>0?1:0;}
// his own pictures come from creatures3.js (tuck3Draw)
function cp3DogDraw(X,Y,o){if(typeof tuck3Has==='function'&&tuck3Has()){const side=o.d<0?'W':'E',a=o.act&&(performance.now()-o.act[1])/1000;if(a>=0&&a<3&&!o.mv)tuck3Draw(X,Y,o.act[0],'S',a,{ctx:ctx2});else if(o.mv)tuck3Draw(X,Y,o.fast?'trot':'walk',o.f||side,o.w||0,{ctx:ctx2});else if(o.lie)tuck3Draw(X,Y,'lie',side,o.s===undefined?99:o.s-14,{ctx:ctx2});
    else if(o.sit)tuck3Draw(X,Y,'sit',o.f||side,o.s-1.4,{ctx:ctx2});else tuck3Draw(X,Y,'stand',o.f||side,performance.now()/1000,{ctx:ctx2});return;}
  }   // (not in yet: he isn’t drawn, and no other dog ever is)

// a big animal the table stands somewhere: a prop with beast:"horse" (goat, sheep, cow), and flip (faces E), coat, clip ("uneasy"). creatures3.js draws it and lets it live
function cp3Beast(p,o,D){if(typeof beast3!=='function'||(S.room||null)!==cp3Room(o.at)||!onScreen(p.x,p.z,160))return;const k=JSON.stringify([o.beast,o.at]),e=(CP3.bs=CP3.bs||{})[k]||(CP3.bs[k]={});e.x=p.x;e.z=p.z;e.flip=o.flip?1:0;e.coat=o.coat|0;if(o.clip)e.clip3=o.clip;else delete e.clip3;D.push({z:p.z,mind:1,draw(){beast3(o.beast,e);}});}
// ---------------------------------------------------------------- every half second or so: gates, steps that finish by themselves, people, props, the night's small wrong things
function cp3Slow(){const s=cp3S();if(ST3.b&&ST3.b.id==='promises'&&!s.ch){cp3Chapter(2);}if(st3Is('road')||s.ch)cp3Load(s.ch||2);for(const c of s.back||[])cp3Load(c);const D=cp3D();if(!D)return;cp3Sits();
  if(CP3.fch!==s.ch){CP3.fch=s.ch;for(const k in D.fests||{})if(FESTS[k])Object.assign(FESTS[k],D.fests[k]);}
  if(s.page&&!CP3.busy)cp3Ending();
  if(!s.start){s.start=1;cp3Fx(D.start);}cp3Gates();cp3Knock();cp3Cast();const O=cp3Open();if((D.q||[]).length&&O.filter(cp3Main).length<=3)cp3Load(s.ch+1);
  for(const id in s.jobs)if(S.day>s.jobs[id]+3){delete s.jobs[id];delete s.q['job_'+id];}
  if(!CP3.busy&&!ST3.busy&&S.mode==='play'&&!S.paused&&!TK3.on)for(const {q,p,st} of O){if(p.skip&&cp3Is(p.skip,q)){cp3At(q,st.i+1);break;}if(/^(use|away)$/.test(p.do)&&st.n>=(p.n||1)){cp3Do(q,p);break;}   // every touch made, and closed before its words were said
    if(p.do==='until'&&cp3Is(p.is,q)){cp3Do(q,p);break;}if(p.do==='go'&&cp3Hr(p.h)&&cp3Here(p.at)&&st3Near(cp3Pos(p.at),p.r||3)){cp3Do(q,p);break;}}
  if(CP3.kn&&!CP3.kn.gone&&!CP3.kn.far&&!S.room&&!CP3.busy&&st3Near(CP3.kn.p,2.8))cp3Knocked();
  if(O.some(e=>e.q.wake||e.q.steps.some(p=>p.is&&p.is.is==='walked'))){const k=kp3S();k.seen.bdoor=k.seen.bdoor||-1;}   // the back door is the script's: keep3 doesn't play it by itself
  CP3.props=[].concat(...cp3Ds().map(D=>cp3Theirs(D,'props'))).filter(o=>o.spot?(s.q[o.spot[0]]?s.q[o.spot[0]].i<o.spot[1]||(s.q[o.spot[0]].i===o.spot[1]&&!(s.q[o.spot[0]].m>>o.spot[2]&1)):!s.done[o.spot[0]]):cp3Is(o.if)).filter(o=>cp3Here(o.at)).map(o=>Object.assign({o},cp3Pos(o.at)));
  if(!CP3.busy&&!TK3.on&&S.mode==='play')(D.beats||[]).forEach((b,i)=>{const k='B'+D.ch+'_'+i;if((b.daily?s.seen[k]===S.day:s.seen[k])||!cp3Is(b.if)||!cp3Is(b.only))return;s.seen[k]=S.day;if(b.dog&&CP3.dog)setTimeout(()=>{if(CP3.dog)CP3.dog.act=[b.dog,performance.now()];},4200*((b.say||[]).length-1));if(b.sfx)b.sfx==='thud'?SFX.thud(0,.3):SFX[b.sfx]&&SFX[b.sfx](0);(b.say||[]).forEach((t,j)=>setTimeout(()=>st3Say(t,4),j*4200));});}
function cp3Tick(dt){if(CUT3.cur)return;   // a staged scene moves everybody itself
  cp3Aboard();
  CP3.t-=dt;if(CP3.t<=0){CP3.t=.35;try{cp3Slow();}catch(e){if(!CP3.err){CP3.err=1;console.error('chap3',e);}}}cp3Dog(dt);cp3TugTick(dt);const C=CP3.cur;if(!C||S.mode!=='play'||CP3.busy||S.paused)return;
  // the hour waits for you while you're at it: at the hour it has to be, or at the one it was when you came
  if(C.p.hold&&S.hour>C.p.hold&&S.hour<C.p.hold+2)S.hour=Math.max(C.p.hold,Math.min(S.hour,CP3.hold&&CP3.hold[0]===C.p?CP3.hold[1]:S.hour));CP3.hold=[C.p,S.hour];
  // they come while your back's turned: anywhere near, as long as you aren't looking at the place. A glance back only makes them wait, it takes nothing away
  if(C.p.do==='away'&&!S.room){const a=cp3Pos(C.p.at),d=Math.max(.01,Math.hypot(a.x-P.x,a.z-P.z)),st=C.st,K=CP3.eye=CP3.eye||{t:0,q:0},look=((a.x-P.x)*P.fx+(a.z-P.z)*P.fz)/d>.5;K.q-=dt;
    const hint=(t,s)=>{K.t+=dt;if(K.t>s&&K.q<=0){K.t=0;K.q=9;st3Say(t,3);}};
    if(d>14){if(d<45)hint(C.p.far||'Too far off. Nobody comes out for that.',2.5);}else if(look)hint(C.p.look||'They’ve stopped. They’re looking at you.',2.2);
    else{K.t=0;CP3.away+=dt;if(CP3.away>(st.n?1.6:1.2)){CP3.away=0;st.n++;CP3.gt=0;if(C.p.call)CP3_FX[C.p.call](C.q);if(st.n>=C.p.n)cp3Do(C.q,C.p);else if(C.p.each1)st3Say(C.p.each1[(st.n-1)%C.p.each1.length],2.4);}}}}
// ---- what you've grown: it grows overnight, and only if it had water that day. A turnip is up on the fourth morning
const cp3Days=c=>Math.max(2,Math.ceil(((SEEDS[c.type]||{}).grow||12)/3));
function cp3Still(){for(const t of tiles){const c=t.crop;if(!c||t.gh||c.stage>=3)continue;if(c._g===undefined||c.growth-c._g>3||c.growth<c._g)c._g=c.growth;else c.growth=c._g;}}
function cp3Grow(L){for(const c of L){if(c.stage>=3||!SEEDS[c.type])continue;const g=SEEDS[c.type].grow;c.growth=(c._g===undefined?c.growth:c._g)+3*g/cp3Days(c);c._g=c.growth;c.stage=Math.min(3,Math.floor(c.growth/g+1e-6));}}

if(V3.on){
  {const kept=k=>k.startsWith('I:')&&CP3_KEPT.has(k.slice(2)),_a=allItemKeys;allItemKeys=function(){const L=_a.apply(this,arguments);return st3Has()?L.filter(k=>!kept(k)):L;};const _f=sto3Fits;sto3Fits=function(k){return st3Has()&&kept(k)||_f.apply(this,arguments);};}
  {const _i=st3Is;st3Is=function(k){return _i(k)||(cp3Ch()>=2&&!!S.v3.chap.q[k]);};}
  {const _d=st3Done;st3Done=function(k){if(_d(k))return true;const n=cp3Ch();if(!n)return false;return !!S.v3.chap.done[k]||(k==='ch2'&&n>2);};}
  // with a chapter's data here the engine finds its own way out of rooms and says what's next; without it (it couldn't be fetched) story3's own days go on
  {const _r=ST3_ROOMS.promises||[];ST3_ROOMS.promises={includes:k=>!!cp3D()||_r.includes(k)};}
  {const _c=ST3_CH2;ST3_CH2=()=>{if(!cp3D())return _c();const now=performance.now();if(now-CP3.gt>240){CP3.gt=now;CP3.g=cp3Goal();}return CP3.g;};}
  {const _t=st3Talk;st3Talk=function(n){return _t(n)||(cp3On()&&cp3Talk(n));};}
  {const _b=st3Book;st3Book=function(){const r=_b.apply(this,arguments);if(cp3On()){cp3S().seen.book=S.day;CP3.gt=0;}return r;};}
  {const _h=tk3BookHtml;tk3BookHtml=function(){const h=_h.apply(this,arguments);return cp3On()?cp3BookHtml(h):h;};}
  {const _g=giftKeys;giftKeys=function(){const L=_g.apply(this,arguments),D=cp3On()&&cp3D();if(!D)return L;const s=cp3S(),no=new Set();for(const q of (D.q||[]).concat(cp3All().filter(q=>s.q[q.id])))if(!s.done[q.id])q.steps.forEach((p,i)=>{if(i>=(s.q[q.id]?s.q[q.id].i:0))for(const k in p.take||{})if(k[0]==='I')no.add(k);});return L.filter(k=>!no.has(k));};}   // what an errand still needs isn't offered as a present
  {const _w=wantFor;wantFor=function(n){return cp3Ch()>=2&&cp3Want(n)||_w.apply(this,arguments);};}
  {const _s=spend;spend=function(n){return _s.call(this,cp3F('sharp')?n*.85:n);};}
  {const _n=newDay;newDay=function(){const L=[];for(const t of tiles)if(t.crop&&!t.gh&&t.crop.watered)L.push(t.crop);const r=_n.apply(this,arguments);try{cp3Grow(L);}catch(e){console.error('chap3',e);}return r;};}
  {let t=0;const _u=update;update=function(dt){const r=_u.apply(this,arguments);if((t-=dt)<=0){t=.5;cp3Still();}if(st3Has()&&ST3.b&&S.mode!=='title')cp3Tick(dt);return r;};}
  // a lesson the script gives is given when the script gives it, not at the first hello
  if(typeof bn3Ask==='function'){const _a=bn3Ask;bn3Ask=function(id){const D=cp3On()&&cp3D(),s=D&&cp3S();if(D&&id!=='hollis')for(const q of D.q||[])if(!s.done[q.id])for(const p of q.steps)if(p.fx&&p.fx.teach&&BN3_WHO[p.fx.teach]&&BN3_WHO[p.fx.teach][0]===id&&!bn3Knows(p.fx.teach))return false;return _a.apply(this,arguments);};}
  v3On('house',d=>{if(!d||!S.v3||!S.v3.chap)return;const s=cp3S();(s.house=s.house||{})[d.k]=Math.max(s.house[d.k]|0,d.step===undefined?1:d.step|0);CP3.gt=0;});
  // Nell's two talks are night3.js's own; the words are the script's
  if(typeof nm3Talk==='function'){const _m=nm3Talk;nm3Talk=function(n){const D=cp3On()&&cp3D(),b=D&&D.mend&&D.b[D.mend[nm3S().s===3?1:0]];if(!b||CP3.busy)return b?false:_m.apply(this,arguments);const _t=tk3Say;tk3Say=function(q,done,o){return _t(cp3Rows(b[2][0]),done,o);};try{return _m.apply(this,arguments);}finally{tk3Say=_t;}};}
  // a tap on the marker is the errand's own touch, whatever else stands there: 'look under the bench' opened the bench, every time
  {const _t=tapTarget;tapTarget=function(wx,wz){const T=_t.apply(this,arguments),e=CP3.cur;if(!e||!cp3Ch()||S.mode!=='play'||CP3.busy||T&&(T.kind==='mob'||T.kind==='item'&&T.it.cp3))return T;
      let it=null,bd=T&&(T.kind==='tile'||T.it&&T.it.npc!==undefined)?.6:1;for(const q of interact){if(q.cp3!==e.q.id||!q.on())continue;const up=(q.z-.3)-wz,d=Math.hypot(q.x-wx,up>0?up*.55:up);if(d<bd){bd=d;it=q;}}
      return it?{kind:'item',it,x:it.x,z:it.z,r:Math.min(1.1,(it.r||1)*.8),reach:(it.r||1)+.3}:T;};}
  // the farm waits while a question's on the screen: X pressed again at the bed slept through the night with the question still up, and it lay over the morning
  {const _q=askFirst;askFirst=function(h,yes,no,a,b){if(S.mode!=='play')return _q.apply(this,arguments);if(!$('askFirst'))CP3.askP=S.paused;S.paused=true;const back=f=>()=>{S.paused=CP3.askP;if(f)f();};return _q.call(this,h,yes,no,back(a),back(b));};}
  // the errand's indoors: that door lets you in, whether or not whoever lives there has got home yet (till eight, when nobody opens)
  for(const it of interact){let l='';try{l=typeof it.label==='function'?it.label():'';}catch(e){}if(l!=='Knock')continue;const _a=it.act;
    it.act=function(){const e=cp3Ch()&&CP3.cur,w=e&&S.hour<20&&cp3Hr(e.p.h)?cp3Where(e):null,o=w&&w.room&&ROOMS[w.room]&&ROOMS[w.room].out;if(o&&!S.room&&Math.hypot(o.x-it.x,o.z-it.z)<2){enterRoom(w.room);return;}return _a.apply(this,arguments);};}
  // what the goal line asks for comes first, whichever way you face: the bellows, and not "Look" at the wall behind them
  {const _c=computeContext;computeContext=function(){const c=_c.apply(this,arguments);if(!cp3Ch()||S.mode!=='play'||CP3.busy||ST3.busy||(typeof PLACE!=='undefined'&&PLACE.on))return c;const e=CP3.cur;
    if(e&&e.p.do==='talk'&&c){const n=npcById(e.p.who),t=cp3Who(e.p.who);if(n&&n.vis!==false&&t&&(t.room||null)===(S.room||null)&&st3Near(t,1.8))return {label:'Talk',ok:true,act:()=>talk(n)};return cp3Doorward(c);}   // two of them at one spot, or a counter between you: the one you came for
    return cp3Doorward(cp3Goalward(c));};}
  v3On('dawn',()=>{if(!cp3On())return;CP3.gt=0;try{cp3Gates();}catch(e){}const e=cp3D()&&cp3Open().find(e=>e.p.wake||(e.q.wake&&e.st.i===0));if(!e)return;const b=st3Bed();S.room='cabin';P.x=b.x+1.1;P.z=b.z;P.dir='S';S.hour=typeof e.p.wake==='number'?e.p.wake:6.3;cp3S().cur=e.q.id;});
  for(const d of [1,-1])st3Use({at:()=>cp3Beyond(d)?cp3End(S.room,d):null,r:1.2,on:()=>cp3On()&&!CP3.busy&&!ST3.busy&&!!cp3Beyond(d),label:()=>'To '+cp3Beyond(d)[1],
    act(){const k=cp3Beyond(d)[0];S.mode='trans';fade(1);SFX.thud&&SFX.thud(0,.2);setTimeout(()=>{const p=cp3End(k,-d);S.room=k;P.x=p.x+d*.9;P.z=p.z;P.fx=d;P.fz=0;P.dir=d>0?'E':'W';P.anim=null;CP3.gt=0;S.mode='play';fade(0);},420);}});
  // the chair on the porch: let the time go by, till whatever's next
  st3Use({at:()=>st3At('farmhouse','chair',-1.2,-9.4),r:1.3,on:()=>cp3On()&&!S.room&&!CP3.busy&&!ST3.busy&&S.hour>=6&&S.hour<20,label:()=>'Sit a while',act(){const to=CP3.wait?Math.max(CP3.wait.h+.02,S.hour+.2):S.hour+1;S.mode='trans';fade(1);setTimeout(()=>{S.hour=Math.min(20,to);S.mode='play';fade(0);CP3.gt=0;st3Say('You sit a while. The hill doesn’t do anything.',2.4);},700);}});
  document.addEventListener('click',cp3Click);{const c=document.createElement('style');c.textContent=CP3_CSS;document.head.appendChild(c);}
  // ---- what the chapter puts in the world, the dog, the float on the water, and the lanterns people have stood on the ground beside them
  {const _l=lifeDrawables;lifeDrawables=function(D,t){_l.apply(this,arguments);if(!cp3Ch()||S.mode==='title')return;
      for(const p of CP3.props){const o=p.o;if(o.beast){cp3Beast(p,o,D);continue;}if(!SPR[o.spr]||!onScreen(p.x,p.z,120)||(S.room||null)!==cp3Room(o.at))continue;D.push({z:p.z,mind:1,draw(){const X=sx(p.x),Y=sz(p.z);if(!o.dy)shadow(X,Y,8);drawSpr(o.spr,X,Y+(o.dy||0));if(o.bed){const x=Math.round(X),y=Math.round(Y);ctx2.fillStyle='#2a1a2a';ctx2.fillRect(x-10,y-7,20,8);ctx2.fillStyle='#8a4a52';ctx2.fillRect(x-9,y-6,18,6);ctx2.fillStyle='#b8747a';for(let i=0;i<4;i++)ctx2.fillRect(x-8+i*5,y-6,2,6);}}});}
      const d=!CUT3.cur&&CP3.dog;if(d&&onScreen(d.x,d.z,30))D.push({z:d.z,mind:1,draw(){const m=d.mv&&d.room===(S.room||null),X=m?sx(P.x)+Math.round((d.x-P.x)*PPM):sx(d.x),Z=m?sz(P.z)+Math.round((d.z-P.z)*PPM):sz(d.z);   // on the move he is placed from you, as the view is: two roundings against each other would make him tremble
        shadow(X,Z,9);cp3DogDraw(X,Z,{act:d.act,d:d.d,f:d.f,fast:d.fast,s:d.s,mv:d.mv,w:d.w||0,sit:d.s>1.4&&d.s<14,lie:d.s>=14});}});
      const D2=cp3D();if(D2&&D2.dog&&S.room===cp3Room(D2.dog)&&!cp3F('tuck')&&!CUT3.cur){const p=cp3Pos(D2.dog);D.push({z:p.z-.3,mind:1,draw(){cp3DogDraw(sx(p.x),sz(p.z)-8,{d:-1,lie:1});}});}
      if(S.room==='cabin'&&D2){const p=CP3_AT.backdoor();if(cp3Open().some(e=>e.p.at&&e.p.at.is==='backdoor'))D.push({z:p.z-1.2,mind:1,draw(){const X=Math.round(sx(p.x)),Y=Math.round(sz(p.z-.75));ctx2.fillStyle='#140c08';ctx2.fillRect(X-14,Y-52,28,53);ctx2.fillStyle='#5a3a22';ctx2.fillRect(X-12,Y-50,24,50);ctx2.fillStyle='#3e2716';for(let i=0;i<3;i++)ctx2.fillRect(X-6+i*6,Y-50,1,50);ctx2.fillStyle='#c8a050';ctx2.fillRect(X+7,Y-26,3,3);ctx2.fillStyle='#d8dce0';ctx2.fillRect(X-12,Y-1,24,2);ctx2.fillStyle='#140c08';ctx2.fillRect(X-6,Y-1,3,2);ctx2.fillRect(X+3,Y-1,3,2);}});}
      const T=CP3.tug;if(T){T.dip=Math.max(0,(T.dip||0)-1/60);D.push({z:T.z,mind:1,draw(){const X=Math.round(sx(T.x)),Y=Math.round(sz(T.z)+(T.dip>0?3:Math.sin(t*3)));ctx2.fillStyle='#e8e0d0';ctx2.fillRect(X-2,Y-2,4,3);ctx2.fillStyle='#c03a2a';ctx2.fillRect(X-2,Y-5,4,3);}});}
      if(!CUT3.cur)for(const id in ST3.cast){const c=ST3.cast[id];if(c.lamp===2&&!c.go&&onScreen(c.x,c.z,40))D.push({z:c.z+.12,mind:1,draw(){drawSpr('t_lamp',sx(c.x)+(c.dir==='W'?-17:17),sz(c.z)+4);}});}
      // one frame of something behind you in the water, and never two
      if(CP3.fl){CP3.fl=0;const X=Math.round(sx(P.x)),Y=Math.round(sz(P.z));D.push({z:1e6-2,mind:1,draw(){ctx2.fillStyle='rgba(6,8,10,.8)';ctx2.fillRect(X-4,Y+16,8,54);ctx2.fillRect(X-12,Y+26,24,3);ctx2.beginPath();ctx2.ellipse(X,Y+76,9,7,0,0,7);ctx2.fill();}});}};}
  {const _l=lifeLight;lifeLight=function(t,L){_l.apply(this,arguments);if(!cp3Ch()||S.room||L<.06||CUT3.cur)return;for(const id in ST3.cast){const c=ST3.cast[id];if(c.lamp===2&&!c.go&&onScreen(c.x,c.z,70))glowAt(sx(c.x)+(c.dir==='W'?-17:17),sz(c.z)-4,44+Math.sin(t*8+c.x)*2,[255,190,110],.8*L);}};}
  v3Part('chap3');window.__cp3={S:cp3S,D:cp3D,open:()=>cp3Open().map(e=>e.q.id+':'+e.st.i+(cp3Doable(e)?'':'-')),X:CP3,go:(id,i)=>{const q=cp3All().find(x=>x.id===id);cp3S().q[id]=cp3S().q[id]||{};delete cp3S().done[id];cp3At(q,i||0);}};}
