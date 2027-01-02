/* ================= the next step (OWNER_QUEUE 204, 206, 207), behind ?v3=1: what the goal line says, and the place under it.
   Every open errand has one next step at any moment, and this file says it whole: what to do (the chapter table's line, with what's left of it), where that is right
   now (a person where they are now, a thing where it stands, indoors the door), who, and till when. The arrow (arrow3.js), the marker, the map and the order
   book all read it from here.
     qs3Next(e)     e from cp3Open(): {g: the line, w: {x,z,room}, tail: where and when in words, st: 'now'|'later'|'tomorrow'|'lack'|'idle', who, d: paces}
     qs3Get(key)    where a thing comes from when it isn't in the bag: [what to do, a place]
     qs3Where(w)    a place in words: ['at the garage','west end of town', what a line says when it has named it already]
   One errand can be picked in the order book and is followed till it's done; else the most urgent: what's only today, then the story, the nearest first. ================= */
const QS3={on:V3.on,L:null};
// the valley's places: where you are at one, which side of it that is, and the words that name it already
const QS3_PL={farmhouse:['at your house','your farm',/\b(home|your (house|door|step|porch|window|table|stove|bed|front door)|cabin)\b/i],farm_yard:['in your yard','your farm',/\b(home|your (yard|barn|shed)|woodpile|the barn|the shed|workbench|farm bench|stump|shipping box)\b/i],
  farm_field:['in your field','your farm',/\b(field|turnips|squares)\b/i],farm_lane:['at your gate','your farm',/\b(your gate|your sign|home)\b/i],the_acre:['at the low fence, past your field','your farm',/\b(stone|stones|low fence|post)\b/i],bounds_path:['by the eight stones','your farm',/\bstones?\b/i],
  churchyard:['in the churchyard','on the hill, north of town',/\b(churchyard|the grave)\b/i],church:['at the church','on the hill, north of town',/\bchurch\b/i],parsonage:['at the parsonage','on the hill, north of town',/\bparsonage\b/i],
  coyle_store:['at Coyle’s store','middle of town',/\b(Coyle|store|till|corkboard)\b/i],coyle_home:['behind Coyle’s store','middle of town',/\bCoyle/i],agnes_house:['at Agnes’s house','west end of town, past the garage',/\bAgnes’s (house|porch|door)\b/i],
  post:['at the post office','middle of town, past Coyle’s',/\bpost office\b/i],sheriff:['at the sheriff’s office','middle of town, by the square',/\bsheriff’s office\b/i],garage:['at the garage','west end of town',/\bgarage\b/i],feed:['at Bell’s Feed','east end of town',/\bBell’s\b/i],
  forge:['at the forge','south side of town',/\bforge\b/i],square:['on the square','middle of town',/\b(square|fountain|green)\b/i],school:['at the school','south-east of town',/\bschool\b/i],nell_yard:['at Nell’s yard','south side of town, past the square',/\bNell’s yard\b/i],
  route9_w:['on Route 9','far out west',/\bRoute 9\b/i],pine_rest:['at the Pine Rest','far out west, on Route 9',/\bPine Rest\b/i],bridge:['at the river','east of town',/\b(river|bridge)\b/i],wickham:['in Wickham','over the bridge, east',/\bWickham\b/i],greyfield:['at Greyfield','over the bridge, up the north road',/\bGreyfield\b/i],
  fen:['at the Fen','over the bridge, north of Wickham',/\bFen\b/],black_lake:['at the Black Lake','far south-east',/\b(Black Lake|the lake|ferry)\b/i],drowned:['at the drowned road','south-east, by the Black Lake',/\bdrowned\b/i],falls_stair:['at the stair by the falls','far up north',/\b(stair|falls)\b/i],
  quarry:['at the quarry','far up north, past the corn',/\bquarry\b/i],old_marrow:['in Old Marrow','far up north, above the falls',/\bOld Marrow\b/i],rim_road:['on the rim road','far up in the north-east',/\brim road\b/i],marrow_halt:['at Marrow Halt','on the rim, far north-east',/\bMarrow Halt\b/i],
  rim_line:['on the rim line','the far north',/\brim\b/i],unlit_halt:['at the unlit halt','far down south',/\bhalt\b/i],orchard:['at Quill Orchard','south-west of town',/\borchard\b/i],mill:['at the mill','north side of town',/\bmill\b/i],della_house:['at the mill house','north side of town',/\bmill\b/i],
  pond:['at the pond','south of town',/\bpond\b/i],deep_corn:['at the edge of the corn','north of the road',/\bcorn\b/i]};
// rooms whose place is another one's door, or that have a name of their own
const QS3_RM={cabin:'farmhouse',greenhouse:'farm_yard',mine:'quarry',hall:['at the town hall','middle of town, by the square',/\btown hall\b/i],tavern:['at the Lamplighter','between your farm and town',/\bLamplighter\b/i],home_otto:['in the bait shop','south of town, by the pond',/\bOtto’s\b/i],shop_bait:['in the bait shop','south of town, by the pond',/\bbait\b/i],
  home_harlow:['at the Lantern Inn','Wickham, over the bridge',/\b(inn|Lantern Inn)\b/i],home_quinn:['in Wickham Chapel','Wickham, over the bridge',/\bchapel\b/i],home_dunn:['in the sheriff’s house','middle of town, by the square',/\bsheriff/i],home_cora:['at Cora’s house','east end of town',/\bCora’s house\b/i],
  home_june:['in the post office','middle of town, past Coyle’s',/\bpost office\b/i],home_vale:['upstairs at the post office','middle of town, past Coyle’s',/\bpost office\b/i],home_silas:['at Silas’s house','north side of town',/\bSilas’s house\b/i],home_ward:['in the schoolhouse','middle of town',/\bschool/i],home_lusk:['at the gas station','far out west, on Route 9',/\bgas station\b/i],priv_lusk:['at the gas station','far out west, on Route 9',/\bgas station\b/i],
  shop_feed:['in Bell’s Feed','east end of town',/\bBell’s\b/i],shop_forge:['in the forge','south side of town',/\bforge\b/i],store:['in Coyle’s store','middle of town',/\b(Coyle|store|till|corkboard)/i],home_pike:['at Nan’s house','by the Black Lake, far south-east',/\b(Nan’s|ferry)\b/i],home_quill:'orchard',home_fenn:'mill',home_thorne:['in Maud’s hut','the quarry, far up north',/\b(quarry|hut)\b/i],home_hale:'parsonage',home_agnes:'agnes_house'};
CP3_AT.me=()=>null;CP3_AT.anyone=()=>{let b=null,d=1e9;for(const n of npcs){if(n.vis===false||(n.loc==='in')!==!!S.room||!PEOPLE[n.def.id])continue;const e=Math.hypot(n.x-P.x,n.z-P.z);if(e<d){d=e;b=n;}}return b?{x:b.x,z:b.z}:ST3_P.store();};
for(const k of ['me','anyone'])Object.defineProperty(CP3_RM,k,{enumerable:true,get:()=>S.room||undefined});
const qs3Cap=s=>s?s[0].toUpperCase()+s.slice(1):'';
const QS3_NM={hale:'Pastor Hale',dunn:'Sheriff Dunn',lyle:'Dr. Ashby',quinn:'Brother Quinn',pip:'Everett',mae:'Caitlyn'};
const qs3Name=id=>{const n=npcById(id);return QS3_NM[id]||(n?n.def.name.split(' ')[0]:'');};
// the place a spot out of doors belongs to: the nearest mark of any. Past a dozen paces it's only near it
function qs3Spot(x,z){if(!QS3.M){QS3.M=[];for(const k in PLACE_MARKS)if(QS3_PL[k]&&k!=='bounds_path'&&k!=='the_acre')for(const m in PLACE_MARKS[k]){const q=PLACE_MARKS[k][m];if(Array.isArray(q)&&q[0]<600&&isFinite(q[1]))QS3.M.push([k,q[0],q[1]]);}}
  let b=null,d=1e9;for(const q of QS3.M){const e=Math.hypot(q[1]-x,q[2]-z);if(e<d){d=e;b=q[0];}}return b?[b,d]:null;}
function qs3Where(w){if(!w)return null;const R=w.room&&ROOMS[w.room];if(R){const o=QS3_RM[w.room];if(Array.isArray(o))return o;if(o)return QS3_PL[o];const nm=String(R.name||'').replace(/^(The|A) /,'the ');const s=R.out&&R.out.x<600&&!/^(n9|w79|rg_)/.test(w.room)&&qs3Spot(R.out.x,R.out.z);
    return [(/ car$|coach|Sleeper|Cabin [SF]\d/.test(nm)?'in ':'in ')+nm,s&&s[1]<20?QS3_PL[s[0]][1]:'',null];}
  const s=qs3Spot(w.x,w.z);if(!s)return null;const p=QS3_PL[s[0]];return s[1]<14||p[1]==='your farm'&&s[1]<30?p:['near '+p[0].replace(/^(at|in|on|by) (the edge of )?/,''),p[1],p[2]];}

// ---- where a person is right now. One who is to come to your farm is waited for there
function qs3Who(p){const c=ST3.cast[p.who],n=npcById(p.who);if(p.at&&!c){const q=cp3Pos(p.at),r=cp3Room(p.at),farm=Array.isArray(p.at)&&/^farm/.test(p.at[0]);if(farm||!n||n.vis===false||!cp3Hr(p.h)||r)return q&&{x:q.x,z:q.z,room:r};}
  const w=cp3Who(p.who);if(w&&n&&(n.vis!==false||w.room)&&isFinite(w.x)&&(w.room||w.x<600))return w;if(p.at){const q=cp3Pos(p.at);if(q)return {x:q.x,z:q.z,room:cp3Room(p.at)};}
  return w&&isFinite(w.x)&&w.x<9000?w:null;}
{const _w=cp3Where;cp3Where=function(e){if(QS3.on&&e.p.do==='talk'){const w=qs3Who(e.p);if(w)return w;}const w=_w.apply(this,arguments);return w&&isFinite(w.x)&&isFinite(w.z)?w:null;};}

// a room without a door of its own on the valley (Greyfield's) is got to by its house's; a bench that's still in the bag is for where you are
const qs3Mark=w=>{const m=cp3Mark(w),r=w&&w.room||'';if(!/^rg_/.test(r)||S.room===r||m&&isFinite(m.x)&&Math.abs(m.x)<600)return m;return S.room?cp3Mark({room:null,x:PLACE_MARKS.greyfield.door[0],z:PLACE_MARKS.greyfield.door[1]}):st3At('greyfield','door');};
// ---- where things come from: [what to do, a place]
const qs3Nigh=re=>{let b=null,d=1e9;for(const it of interact){if(it.npc!==undefined||!it.label||it.x>600||!isFinite(it.x))continue;const e=Math.hypot(it.x-P.x,it.z-P.z);if(e>=d)continue;let l='';try{if(it.on&&!it.on())continue;l=it.label();}catch(x){continue;}if(re.test(l)){d=e;b=it;}}return b?{x:b.x,z:b.z,any:1}:null;};
const qs3M=(k,m,r)=>{const p=st3At(k,m,0,0);return Object.assign(p,r?{room:r}:{});};
const qs3Field=()=>CP3_AT.ripe()||(()=>{const n=st3Nine()[4];return n?{x:n.x,z:n.z}:qs3M('farm_field','gate');})();
const qs3At=(b)=>S.benches&&S.benches[b]&&bn3Pos(b)||null;
const qs3Bin=k=>bn3InBag(k)>0||cp3Chest(k)>0;
function qs3Get(k){const from=(b,nm,kit)=>{const p=qs3At(b);return p?[nm,p]:[`${kit} Its kit is made at Grandpa’s workbench.`,bn3Spot()];};
  switch(k){
    case 'I:wood':return ['Chop a tree, or a stump. Any will do.',qs3Nigh(/^Chop$/)||qs3M('farm_yard','woodpile')];
    case 'I:plank':return qs3Bin('I:wood')?['Saw them at Grandpa’s workbench, in your yard.',bn3Spot()]:['Chop wood first, any tree. Then saw it at Grandpa’s workbench.',qs3Nigh(/^Chop$/)||qs3M('farm_yard','woodpile')];
    case 'I:stone':return ['Break rocks with the pick.',qs3Nigh(/^Break$/)||qs3M('quarry','floor')];
    case 'I:fiber':return ['Pull weeds and long grass.',qs3Nigh(/^Pull$/)||qs3M('farm_field','gate')];
    case 'I:copper':return ['Dig copper at the quarry, far up north.',qs3M('quarry','copper')];case 'I:iron':return ['Dig iron at the quarry, far up north.',qs3M('quarry','iron')];
    case 'I:copper_bar':case 'I:iron_bar':{const m=k==='I:copper_bar'?'copper':'iron';return qs3Bin('I:'+m)?from('furnace','Melt the ore at your forge.','You need a forge to melt the ore.'):[`Dig ${m} at the quarry, far up north. Then melt it at a forge.`,qs3M('quarry',m)];}
    case 'I:nails':return ['Buy them at Coyle’s store.',Object.assign(ST3_P.store(),{room:null})];case 'I:lamp_oil':return qs3At('lamp')&&qs3Bin('I:sunseed')?['Press it at your lamp bench.',qs3At('lamp')]:['Buy it at Coyle’s store.',ST3_P.store()];
    case 'I:cloth':return qs3Bin('I:fiber')?from('armor','Weave it at your sewing table.','You need a sewing table for it.'):['Flax first: pull weeds and long grass. Then weave it at your sewing table.',qs3Nigh(/^Pull$/)||qs3M('farm_field','gate')];
    case 'I:rope':return qs3Bin('I:fiber')?['Twist it at Grandpa’s workbench.',bn3Spot()]:['Flax first: pull weeds and long grass. Then twist it at Grandpa’s workbench.',qs3Nigh(/^Pull$/)||qs3M('farm_field','gate')];
    case 'I:worms':return ['Help Silas with his wall. He gives worms for it.',qs3M('churchyard','silas')];
    case 'I:kindling':return ['Split it on the stump in your yard.',qs3M('farm_yard','stump')];
    case 'P:egg':return ['Take eggs from your hens, in the barn. One a day each.',lm3Egg&&lm3Egg()||qs3M('farm_yard','barn')];
    case 'P:fish':return ['Catch them off Otto’s dock, at the pond.',qs3M('pond','dock_end')];
    case 'P:':return ['Pick what’s ripe in your field. Eggs and fish count too.',CP3_AT.ripe()||(typeof lm3Egg==='function'&&lm3Egg())||qs3Field()];}
  if(k[0]==='P'){const c=k.slice(2),n=(PRODUCE_NAMES&&PRODUCE_NAMES[c])||c,t=tiles.some(t=>t.crop&&t.crop.type===c&&t.crop.stage>=3),g=tiles.some(t=>t.crop&&t.crop.type===c);return [t?'Pick them, they’re ripe in your field.':g?'Water them every day till they’re ripe, in your field.':`Buy the seed at Coyle’s store. Sow it in your field.`,t||g?qs3Field():ST3_P.store()];}
  return null;}

const qs3Thing=(k,n)=>{if(k==='P:')return 'things you’ve grown';let t=String((itemInfo(k)||{}).name||bn3Look(k).name||'').toLowerCase();if(k==='I:fiber')t='flax';return n>1&&/(turnip|pumpkin|egg|bar|plank|log|nail|carrot|potato|slate|stamp|worm|apple)$/.test(t)?t+(/o$/.test(t)?'es':'s'):t;};
// ---- one errand's next step, whole
function qs3Tail(e,w,g){const p=e.p;if(p.at&&p.at.is==='me')return '';const H=cp3Hs(e),h=S.hour,L=qs3Where(w),now=H.find(q=>h>=q[0]&&h<q[1]),next=H.filter(q=>q[0]>h).sort((a,b)=>a[0]-b[0])[0];
  let t=!H.length?'':now?(now[1]<22&&now[1]-h<9?`till ${cp3Clock(now[1])}`:''):next?`from ${cp3Clock(next[0])}`:`tomorrow, from ${cp3Clock(Math.min(...H.map(q=>q[0])))}`;
  if(next&&!now&&next[0]>=17&&/after dark|dusk|evening|tonight/i.test(g))t='';
  const near=w&&(w.room||null)===(S.room||null)&&Math.hypot(w.x-P.x,w.z-P.z)<9;if(near||!L)return t?qs3Cap(t)+'.':'';
  const said=L[2]&&L[2].test(g),who=p.do==='talk'&&!(p.at&&!ST3.cast[p.who]&&/^farm/.test(p.at[0]))?qs3Name(p.who):'',side=L[1]==='your farm'?'':L[1];
  const own=who&&L[0].includes(who+'’s'),a=who&&(now||!H.length)?`${who} is ${own?'at home':L[0]}`:said?'':L[0],r=[a,side,t].filter(Boolean).join(', ');return r?qs3Cap(r)+'.':'';}
// what the step wants is being made, or lies ready: on the bench it was set going on. [the line, the bench's place]
function qs3Bench(e){const p=e.p,K={},put=o=>{for(const k in o||{})if(k[0]==='I'&&!cp3Has(k,o[k]))K[sto3Id(k)]=1;};put(p.need);const is=p.is;if(is){for(const o of [is,...is.any||[]]){put(o.item);if(o.thing)K[o.thing[0]]=2;if(o.bench)K[o.bench]=2;}}if(!Object.keys(K).length)return null;
  // made and in the bag: what's left is to set it down
  if(!/in your bag/.test(cp3Fill(e)))for(const k in K)if(K[k]===2&&(bn3InBag('K:'+k)>0||S.benchBag.includes(k)||bn3InBag('N:'+k)>0)){const t=qs3Thing((bn3InBag('N:'+k)>0?'N:':'K:')+k,1),where=k==='rattle'?'by the turnips, in your field':k==='chest'?'where you want it, at home':'in your yard';return [`Set the ${t} down ${where}. It’s in your bag.`,k==='rattle'?Object.assign({room:null},qs3Field()):Object.assign({room:null},qs3M('farm_yard','view'))];}
  const B=bn3S().q;for(const b in B)for(const q of B[b])if(K[q.k]){const c=b==='work'?cp3Pos({is:'bench'}):S.benches&&S.benches[b],nm=b==='work'?'Grandpa’s workbench':'the bench',t=q.name[0].toLowerCase()+q.name.slice(1),many=/[^s]s$/.test(t)||q.n>1,d=bn3Ready(q)>=q.n;
    return [d?`Take the ${t} from ${nm}. ${many?'They’re':'It’s'} done.`:(h=>`Wait for the ${t} on ${nm}. ${h>=24?'Done tomorrow':h-S.hour<.09?'Nearly done':'Done by '+cp3Clock(Math.ceil(h*4-.01)/4)}.`)(S.hour+bn3Left(q)),c&&isFinite(c.x)?{x:c.x,z:c.z,room:null}:null];}return null;}
function qs3Next(e){const p=e.p,q=e.q,st=e.st,H=cp3Hs(e);let g=cp3Fill(e),w=null,k='now';
  // Grandpa's workbench stands on Hollis's jack till its leg is made: nothing can be built on it, so that comes first
  if(p.at&&p.at.is==='bench'&&q.id!=='ch2_promise_hollis'&&!bn3Stands()){const h=cp3Open().find(x=>x.q.id==='ch2_promise_hollis');if(h){const n=qs3Next(h),t='The bench needs its leg first. '+n.g;if(!h.p.idle)return Object.assign({},n,{g:t.split(/\s+/).length>20?n.g:t});}}
  if(p.idle){const n=q.steps[st.i+1];if(n){const E={q,st:{i:st.i+1,n:0,m:0,d:st.d,c:st.c},p:n};w=cp3Where(E);}k='idle';}
  else{const L=cp3Lacks(e);if(L.length){k='lack';const sh=p.short||{},l=L[0],nm=qs3Thing(l[0],l[2]),f=qs3Get(l[0]);
      if(sh.g)g=sh.g.replace(/\{n\}/g,l[1]);else{const c=L.length>1?L.map(([a,n,m])=>`${qs3Cap(qs3Thing(a,m))}: ${n} of ${m}.`).join(' '):l[2]>1?`You have ${l[1]} of ${l[2]} ${nm}.`:'You haven’t got it yet.';const W=t=>t.split(/\s+/).length,c1=L.length>1?`${qs3Cap(nm)}: ${l[1]} of ${l[2]}.`:c,f0=f&&f[0].replace(/([.!?]) .*/,'$1');g=[`${g} ${c}${f?' '+f[0]:''}`,f&&f[0]+' '+c,f&&f0+' '+c,f&&f0+' '+c1,`${g} ${c1}`].find(t=>t&&W(t)<=20)||g;}
      const a=sh.at&&cp3Pos(sh.at);w=a?{x:a.x,z:a.z,room:cp3Room(sh.at)}:f&&f[1]?{x:f[1].x,z:f[1].z,room:f[1].room||null,any:f[1].any}:cp3Where(e);}
    else w=cp3Where(e);
    const B=qs3Bench(e);if(B){g=B[0];w=B[1]||w;}
    if(!w&&p.at&&/^rg_/.test(p.at.r||''))w=Object.assign({room:null},qs3M('greyfield','door'));
    if(!w&&p.at&&p.at.is==='lampbench')w=Object.assign({room:null},qs3M('farm_yard','view'));if(!w&&p.at&&p.at.is==='ripe')w=Object.assign({room:null},qs3Field());
    if(B&&/^Wait /.test(B[0]))w=null;   // (waited for anywhere)
    if(!w&&/\bat home\b/.test(g)&&!(S.room==='cabin'))w=Object.assign({room:null},ST3_P.door());
    if(k==='now'&&H.length&&!cp3Hr(p.h))k=H.some(h=>h[0]>S.hour)?'later':'tomorrow';if(k==='now'&&p.if&&!cp3Is(p.if,q)&&p.if.after)k='tomorrow';}
  const tail=k==='lack'||k==='idle'?(k==='lack'&&w&&!w.any?(()=>{const L=qs3Where(w);return L&&!(L[2]&&L[2].test(g))&&L[1]!=='your farm'?qs3Cap(L[0])+', '+L[1]+'.':'';})():''):qs3Tail(e,w,g);
  return {g,w,tail,st:k,who:p.do==='talk'?p.who:null,d:w?Math.round(cp3Far(w)):0};}

// ================================================================ the page in the order book: the story, people, the farm and the town; then what's done
// whose errand it is: the one it's kept for, or the first who talks about it, or whoever pinned the notice
function qs3Asker(q){if(q.job)return q.job;if(q.keep)return q.keep;const p=q.steps.find(p=>p.do==='talk');return p&&npcById(p.who)?p.who:null;}
const QS3_TOWN=/_(market|corkboard|weigh_in|fair|lantern_dance|nell_mend|nell_kitchen|first_chest|sprinkler|lamp_bench|posts_and_bells|car_\d|land_office|letter_june|slate|lanterns)$/;
const qs3Kind=e=>cp3Main(e)?0:e.q.job||e.q.until||QS3_TOWN.test(e.q.id)||!qs3Asker(e.q)?2:1;
// until when: the end of a day's thing, the three days of a notice, the Saturday that was promised
function qs3Due(e){const q=e.q,s=cp3S();if(q.job){const n=s.jobs[q.job]+3-S.day;return n<=0?'Today is the last day.':n===1?'By tomorrow.':`${n} days left.`;}if(q.until&&q.gate&&(q.gate.day||q.gate.mday))return 'Today only.';
  if(q.id==='ch2_promise_caitlyn'&&e.st.i<2)return S.day<7?'By Saturday.':'';return '';}
const qs3Paces=d=>d<9?'Right here.':`${Math.max(10,Math.round(d/10)*10)} paces.`;
function qs3Button(e,cur){const n=qs3Next(e),who=qs3Asker(e.q),esc=cp3Esc,wait=n.st==='idle'||n.st==='tomorrow',L=qs3Where(n.w),near=n.w&&(n.w.room||null)===(S.room||null)&&n.d<9;
  const a=[n.tail||(L&&!near?qs3Cap(L[0])+(L[1]&&L[1]!=='your farm'?', '+L[1]:'')+'.':''),qs3Due(e)].filter(Boolean).join(' ');
  return `<button type="button" class="cp3q${cur?' on':''}${wait?' wait':''}" data-cp3="${e.q.id}"${wait?' data-wait="1"':''}>${who?`<i class="qs3i"><canvas data-who="${who}"></canvas></i>`:'<i class="qs3i no"></i>'}<span class="qs3t"><b>${esc(e.q.t)}</b><em>${cur?'Following':wait?n.st==='tomorrow'?'Tomorrow':'Waiting':n.w?qs3Paces(n.d):''}</em></span><small>${esc(n.g)}</small>${a||who?`<small class="qs3s">${esc([who&&!a.startsWith(qs3Name(who))?'For '+qs3Name(who)+'.':'',a].filter(Boolean).join(' '))}</small>`:''}</button>`;}
function qs3Page(h){const D=cp3D(),s=cp3S();if(!D)return h;const g=ST3.goal(),O=cp3Open().filter(e=>!e.p.book&&!(e.p.is&&!Object.keys(e.p.is).length)),cur=O.find(e=>e.q.id===s.cur&&g&&g[0]===e.q.t),K=[[],[],[]];
  for(const e of O)K[qs3Kind(e)].push(e);for(const L of K)L.sort((a,b)=>(b===cur)-(a===cur)||(a.p.idle?1:0)-(b.p.idle?1:0)||cp3Far(cp3Where(a))-cp3Far(cp3Where(b)));
  const sec=(t,L)=>L.length?`<h4>${t}</h4>${L.map(e=>qs3Button(e,e===cur)).join('')}`:'',auto=`<button type="button" class="cp3q qs3auto${s.pin?'':' on'}" data-cp3="">${s.pin?'Let the book choose again: what’s most urgent comes first.':'What’s most urgent comes first. Touch another to follow that one.'}</button>`;
  const now=O.length?auto:`<p>${cp3Esc(g[1]||'')}</p>`,top=now+sec('The story',K[0])+sec('People',K[1])+sec('The farm and the town',K[2]);
  // what's done: crossed off in his hand, and what you wrote down after
  const mine=(D.q||[]).concat(...cp3Ds().slice(1).map(d=>d.q||[])).filter(q=>s.done[q.id]).map(q=>`<p class="mine"><s>${cp3Esc(q.t)}</s>${q.mine?' '+cp3Esc(q.mine):''}</p>`),m=/<h4>In his hand<\/h4>([\s\S]*?)(?=<h4>|<\/div>$)/.exec(h),his=m?m[0]:'',rest=h.replace(/<p class="now">[\s\S]*?<\/p>/,'').replace(his,'');
  const done=`<details class="qs3d"><summary>Done${mine.length?' ('+mine.length+')':''}, and what he wrote</summary>${mine.join('')}${his}</details>`,i=rest.indexOf('<h4>');
  return i<0?rest.replace(/<\/div>$/,()=>top+done+'</div>'):rest.slice(0,i)+top+rest.slice(i).replace(/<\/div>$/,()=>done+'</div>');}
const QS3_CSS=`#noteText .cp3q{position:relative}#noteText .qs3i{float:left;width:64px;height:64px;margin:2px 10px 0 0;display:block}#noteText .qs3i canvas{width:64px;height:64px;display:block;image-rendering:pixelated}#noteText .qs3i.no{width:0;margin-right:0}#noteText .qs3t{display:flex;gap:8px;align-items:baseline}#noteText .qs3t b{flex:1 1 auto;font-weight:400}#noteText .qs3t em{flex:none;font-style:normal;color:#8d7350!important;white-space:nowrap}#noteText .cp3q.on .qs3t em{color:#a23a30!important}
#noteText .cp3q small{overflow:hidden}#noteText .cp3q small.qs3s{color:#8a6a45!important;margin-top:0!important}#noteText .cp3q.wait :is(b,small){color:#8d7350!important}#noteText .qs3auto{min-height:36px!important;color:#3a2420!important}#noteText .qs3d{margin-top:14px;border-top:1px solid #b89a6c}#noteText .qs3d summary{cursor:pointer;min-height:44px;line-height:44px;color:#a23a30!important}#noteText .qs3d summary:focus-visible{outline:2px solid #a23a30}`;
function qs3Faces(){for(const c of document.querySelectorAll('#noteText canvas[data-who]')){const id=c.dataset.who;delete c.dataset.who;try{if(typeof SK3!=='undefined'&&SK3.port)SK3.port(c,id,64,64);}catch(e){console.warn('quest3',e);}}}
// ---- the one line, and the one place. [title, line, place, 0, where and when]
// what's done anywhere (reading the book, waiting) has no place, and then there's no marker and no arrow. The porch has its own only where the line says so
const qs3Chair=g=>/\bon (the|your) porch\b/.test(g)&&!/any bench/.test(g)?st3To(st3At('farmhouse','chair',-1.2,-9.4)):null;
function qs3Row(e,n){const s=cp3S();s.cur=e.q.id;CP3.cur=n.st==='lack'?null:e;CP3.wait=null;if(n.st==='later'){const h=cp3Hs(e).filter(h=>h[0]>S.hour).sort((a,b)=>a[0]-b[0])[0];CP3.wait={h:h[0],e};}else if(n.st==='lack')CP3.wait={h:18};
  return [e.q.t,n.g,n.st==='idle'?null:qs3Mark(n.w)||qs3Chair(n.g),0,n.tail];}
if(QS3.on){
  const _g=cp3Goal;cp3Goal=function(){const D=cp3D(),s=cp3S(),book=D&&s.start?cp3Open().find(e=>e.p.book):null;
    if(!D||!s.start||CP3.kn)return _g.apply(this,arguments);
    const O=cp3Open().filter(e=>!e.p.book),hint=r=>{const n=O.filter(x=>x.q.keep).length;if(book&&r&&n>1&&!/order book/.test(r[1]))r[1]+=` ${n} of Grandpa’s promises are in the order book.${st3Pad()||TOUCH?' It’s in the menu.':' Press J.'}`;return r;};
    // the one picked in the book, as long as there's something to be done for it today
    if(s.pin){const e=O.find(e=>e.q.id===s.pin);if(e&&!e.p.idle&&(!e.p.if||cp3Is(e.p.if,e.q)||e.p.do==='until')){const n=qs3Next(e);if(n.st==='now'||n.st==='later'||n.st==='lack'&&S.hour<18.5)return hint(qs3Row(e,n));}}
    // what's only today, while there's time to get there
    if(!s.trip)for(const e of O){if(!e.q.until||e.q.night||!(e.q.gate&&(e.q.gate.day||e.q.gate.mday)))continue;const n=qs3Next(e),H=cp3Hs(e),h=H.find(h=>S.hour<h[1]);if(h&&n.st==='now'&&S.hour+n.d/90<h[1]-.2)return hint(qs3Row(e,n));}
    const r=_g.apply(this,arguments);if(!r)return r;const e=CP3.cur||O.find(x=>x.q.id===s.cur&&x.q.t===r[0]);
    if(e&&!e.p.book&&r[0]===e.q.t){const n=qs3Next(e);if(CP3.cur)return hint(qs3Row(e,n));
      if(CP3.wait&&CP3.wait.e===e)return hint([r[0],n.g+(n.d>60?' Sit on any bench till then, or on your porch.':''),n.d>60||!n.w?null:qs3Mark(n.w),0,n.tail]);}
    // an errand that lacks something: what to get, and where that is
    if(!r[2]){const f=O.find(x=>x.q.t===r[0])||(s.trip&&O.filter(x=>!x.p.idle).sort((a,b)=>cp3Main(b)-cp3Main(a))[0]);if(f){const n=qs3Next(f),w=CP3.wait,o=qs3Row(f,n);CP3.wait=CP3.wait||w;return hint(o);}}
    if(!r[1]&&O.length)r[1]=qs3Next(O[0]).g;return hint(r);};
  // the line on the screen: the goal, and under it where that is and till when
  {const _o=objective;objective=function(){const r=_o.apply(this,arguments);if(!st3Has()||!ST3.b||SET7.v3prompts===false)return r;const g=ST3.goal();return g[4]?[r[0],`${r[1]} <small class="qs3w">${cp3Esc(g[4])}</small>`,r[2]]:r;};}
  {const c=document.createElement('style');c.textContent='@keyframes qs3tick{50%{opacity:.25}}.qs3tick{animation:qs3tick .5s steps(2) 6}#objective .qs3w{display:block;font-size:inherit;opacity:.72;margin-top:1px}';document.head.appendChild(c);}
  // waiting: on any bench the day goes by till it's the hour the errand is for, as long as you stay sitting. And the clock shows it whenever a scene has taken it along
  {let h0=0,d0=0,on=0,tk=0;const _u=update;update=function(dt){const r=_u.apply(this,arguments);if(!st3Has()||S.mode!=='play'||S.paused)return r;const w=CP3.wait,sit=P.sit;
    if(sit&&w&&w.e&&sit.t>1.2&&!CP3.busy&&!ST3.busy&&!TK3.on&&!CUT3.cur&&!cp3S().trip&&S.hour<w.h){if(!on){on=1;st3Say('You sit. The day goes by.',2.4);}S.hour=Math.min(w.h+.02,S.hour+dt*.6);CP3.gt=0;h0=S.hour;if(S.hour>=w.h)st3Say(`It’s ${cp3Clock(w.h)}.`,2.6);}else if(!sit)on=0;
    if(d0===S.day&&h0&&S.hour-h0>.2){tk=3;ui.time.classList.add('qs3tick');}h0=S.hour;d0=S.day;if(tk>0&&(tk-=dt)<=0)ui.time.classList.remove('qs3tick');return r;};}
  cp3BookHtml=qs3Page;{const c=document.createElement('style');c.textContent=QS3_CSS;document.head.appendChild(c);}
  {const _n=openNote;openNote=function(){const r=_n.apply(this,arguments);qs3Faces();return r;};}
  // the strip inside your field's fence is farm too: a rattle stands by the crops (not on the beds, not in the gate), by the same rules as the yard
  {const _pv=placeValid;placeValid=function(x,z){const r=_pv.apply(this,arguments),sp=PLACE.spec;if(r!=='Off the farm.'||!sp||sp.room||S.room)return r;
    const F=FIELD,x0=x-sp.w/2,x1=x+sp.w/2,z0=z-sp.d,z1=z,hit=(a,b,c,d)=>c>x0+.03&&a<x1-.03&&d>z0+.03&&b<z1-.03,G=st3At('farm_field','gate');
    if(x0<F.x0-.8||x1>F.x0+27.2||z0<F.z0-.8||z1>F.z0+13.2)return r;
    if(x1>F.x0-.1&&x0<F.x0+F.w+.1&&z1>F.z0-.1&&z0<F.z0+F.h+.1)return 'Not in the field.';
    if(G&&Math.abs(G.x-x)<1+sp.w/2&&Math.abs(G.z-z)<1.4)return 'That blocks the gate.';
    for(const q of rects)if(hit(q.x0,q.z0,q.x1,q.z1))return 'Something is in the way.';
    for(const c of circles)if(c.x+c.r>x0&&c.x-c.r<x1&&c.z+c.r>z0&&c.z-c.r<z1)return 'Something is in the way.';
    for(const s of segs){const n=Math.max(2,Math.ceil(Math.hypot(s.x2-s.x1,s.z2-s.z1)/.1)),w=s.r||.15;for(let i=0;i<=n;i++){const px=s.x1+(s.x2-s.x1)*i/n,pz=s.z1+(s.z2-s.z1)*i/n;if(px>x0-w&&px<x1+w&&pz>z0-w&&pz<z1+w)return 'A fence is in the way.';}}
    for(const o of OBJ){if(o.hide||['deco','anim','grass','flat'].includes(o.kind))continue;const m=SPR[o.spr],f=m&&m.foot&&(m.foot[0]||m.foot[2])?m.foot:null,w=Math.min(.34,Math.max(.12,(m?m.fw:20)/PPM*.3));if(hit(o.x+(f?f[0]:-w),o.z+(f?f[1]:-.3),o.x+(f?f[2]:w),o.z+(f?f[3]:.02)))return 'Something is in the way.';}
    return sp.w>=.7&&Math.hypot(P.x-x,P.z-(z-sp.d/2))<Math.max(sp.w,sp.d)*.45?'You are standing there.':null;};}
  if(typeof AR3!=='undefined'&&AR3.place){const _a=AR3.place;AR3.place=()=>{const g=ST3.goal()[2];return g&&st3ToBed(g)?null:_a();};}
  v3Part('quest3');window.__qs3={next:id=>{const e=cp3Open().find(e=>e.q.id===id);return e&&qs3Next(e);},where:qs3Where};
}
