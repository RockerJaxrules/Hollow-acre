/* Walks a chapter's quest table from its first quest to its last, without a browser: the table (docs/script/CHxx.q.json, joined by mkscript.py) is played by the
   chapter engine's own code (src/chap3.js) in a world of stand-ins, where every made thing can be made and nobody gets lost.
     node tools/v3/walk_quests.js [CH02 CH04 ...] [--today] [--v]
   Four players walk each chapter:
     all     does everything, and leaves the chapter's last errand till the rest are done
     main    does only what the main line asks, and picks the second answer every time
     late    leaves every errand six days, so whoever would come knocking does
     has     has already got, made and seen everything there is, the day the chapter opens
   and each is saved and loaded again after every single step, and in the middle of every scene, and has to come back to the same errand.
   It fails on: a quest nobody gives, a gate that can never open, a step that can't be done, an errand that goes round in a circle, a chapter that doesn't end,
   a word, block, person, room, mark, item or lesson that isn't there, and a word a builder still has to put in that docs/script/NEEDS.md doesn't list.
   Words that are in NEEDS.md are taken as built. --today leaves them out, and says where the main line stops as the game is now.
   It says, without failing: a story thing that would stop an errand if it were lost, a window of under an hour, a beat or a person's place that never comes up,
   and which errands a player who doesn't hurry would lose when the chapter turns. */
const fs=require('fs'),path=require('path'),vm=require('vm'),{execFileSync}=require('child_process');
const R=path.join(__dirname,'..','..'),SRC=path.join(R,'src'),A=process.argv.slice(2),TODAY=A.includes('--today'),V=A.includes('--v');
const read=f=>fs.readFileSync(path.join(SRC,f),'utf8'),files=fs.readdirSync(SRC).filter(f=>f.endsWith('.js')),ALL=files.map(f=>[f,read(f)]);
const NEEDS=fs.existsSync(path.join(R,'docs/script/NEEDS.md'))?fs.readFileSync(path.join(R,'docs/script/NEEDS.md'),'utf8'):'';
const chapters=A.filter(a=>!a.startsWith('--')),NAMES=chapters.length?chapters:fs.readdirSync(path.join(R,'docs/script')).filter(f=>/^[A-Z]+\d*\.q\.json$/.test(f)).map(f=>f.slice(0,-7)).sort((a,b)=>/^CH/.test(b)-/^CH/.test(a)||(a==='EPILOGUE')-(b==='EPILOGUE')||(a<b?-1:1));
const table=n=>{try{return JSON.parse(execFileSync('python3',['-c',`import sys,json;sys.path.insert(0,${JSON.stringify(__dirname)});import mkscript as m;print(json.dumps(m.build(${JSON.stringify(n)},m.index()),ensure_ascii=False))`],{encoding:'utf8',maxBuffer:1<<26,stdio:['ignore','pipe','pipe']}));}
  catch(e){return {err:String(e.stderr||e).trim().split('\n').slice(-12).join('\n    ')};}};
const uniq=L=>[...new Set(L)],arr=v=>Array.isArray(v)?v:[v];

// ---------------------------------------------------------------- what the game has, read out of its source
const MARKS={},PLACE=new Set();
for(const m of read('place2.js').matchAll(/(\w+):\[-?[\d.]+,-?[\d.]+\]/g))PLACE.add(m[1]);
for(const [,s] of ALL)for(const part of s.split('v3Marks(').slice(1)){const id=(part.match(/^'(\w+)'/)||[])[1];if(!id)continue;PLACE.add(id);const M=MARKS[id]=MARKS[id]||new Set(),t=part.split('\n').slice(0,12).join('\n');
  const V=(part.match(/^'\w+',(\w+)\)/)||[])[1];if(V)for(const m of s.matchAll(new RegExp('\\b'+V+"\\['(\\w+)'\\+\\(?i",'g')))M.add(m[1]+'#');   /* marks named by a counter: K['knock'+(i+1)] */
  for(const m of t.matchAll(/(?:get )?(\w+)(?:\(\)\{|:\[|:v3Cy|:val3|:G\b)/g))M.add(m[1]);for(const m of t.matchAll(/val3Named\('(\w+)'/g))M.add(m[1]+'#');}
for(const m of read('valley3.js').matchAll(/Object\.assign\(PLACES,\{([^}]*)\}/g))for(const k of m[1].matchAll(/(\w+):\[/g))PLACE.add(k[1]);for(const m of read('valley3.js').matchAll(/PLACES\.(\w+)=/g))PLACE.add(m[1]);
for(const k of ['mill','della_house'])MARKS[k]=new Set([...(MARKS[k]||[]),'door','step','view']);
for(let i=1;i<=40;i++)(MARKS.deep_corn=MARKS.deep_corn||new Set()).add('hook'+i);
const hasMark=(p,m)=>!!MARKS[p]&&(MARKS[p].has(m)||(/\d+$/.test(m)&&MARKS[p].has(m.replace(/\d+$/,'')+'#')));
const ROOMS=new Set(),FURN={};
for(const [,s] of ALL){for(const m of s.matchAll(/ROOMS\.(\w+)\s*=/g))ROOMS.add(m[1]);for(const m of s.matchAll(/\b((?:home|back|cellar)_\w+)['"]?\s*[:,]\s*(?:\{|Object\.assign|HROOM|')/g))ROOMS.add(m[1]);for(const m of s.matchAll(/mk\('(\w+)'/g))ROOMS.add(m[1]);for(const m of s.matchAll(/room:'(\w+)'/g))ROOMS.add(m[1]);for(const m of s.matchAll(/\bca[rb]\('(n9n_\w+)'/g))ROOMS.add(m[1]);}
for(let u=1;u<=190;u++)ROOMS.add('n9n_u'+u);   // the No. 9's cars, made when you come to them
for(const m of read('interior.js').matchAll(/^\s*(\w+):\{ox:/gm))ROOMS.add(m[1]);
const SPRS=new Set();for(const [,s] of ALL)for(const m of s.matchAll(/['"\s,{(]((?:in|f2|rg|wk|it|v3|n3|st37|g)_\w+|[a-z]+(?:_[a-z0-9]+)*)['"]/g))SPRS.add(m[1]);
try{for(const f of fs.readdirSync(path.join(R,'spr')))SPRS.add(f.replace(/\.\w+$/,''));}catch(e){}
for(const f of ['spr/lpc/objects.json'])try{for(const k of Object.keys(JSON.parse(fs.readFileSync(path.join(R,f)))))SPRS.add(k);}catch(e){}
const PEOPLE=new Set(['crowd','all']);for(const [,s] of ALL)for(const m of s.matchAll(/\{\s*id:'(\w+)',\s*name:/g))PEOPLE.add(m[1]);for(const m of read('town.js').matchAll(/^\s*(\w+):\{home:/gm))PEOPLE.add(m[1]);
const ITEMS=new Set();for(const [,s] of ALL){for(const m of s.matchAll(/const ITEMS\s*=\s*\{([\s\S]*?)\n\};/g))for(const k of m[1].matchAll(/(?:^|[{,\n])\s*(\w+):\{/g))ITEMS.add(k[1]);for(const m of s.matchAll(/ITEMS\.(\w+)\s*=/g))ITEMS.add(m[1]);for(const m of s.matchAll(/Object\.assign\(ITEMS,\s*\{([\s\S]*?)\}\);/g))for(const k of m[1].matchAll(/(?:^|[{,\n])\s*(\w+):\{/g))ITEMS.add(k[1]);}
const THINGS=new Set();for(const f of ['store3.js','night3.js','bench3.js']){const s=read(f);for(const m of s.matchAll(/STO3_DEF\s*[=,]\s*\{?([\s\S]*?)\n\s*\}/g))for(const k of m[1].matchAll(/(?:^|[{,\n])\s*(\w+):(?:\{|lampdef)/g))THINGS.add(k[1]);}
const SFXN=new Set(),A0=read('audio.js');{const i=A0.indexOf('const SFX');for(const m of A0.slice(i,i+16000).matchAll(/(?:^|[,{\n])\s*(\w+)\s*(?:\([^)]*\)\s*\{|:\s*(?:\(|function|\w+=>))/g))SFXN.add(m[1]);for(const [,s] of ALL)for(const m of s.matchAll(/SFX\.(\w+)\s*=/g))SFXN.add(m[1]);}
// what a part of the game hands over by itself
const CODE=new Set();for(const [f,s] of ALL)if(/3\.js$|^ch\d\d/.test(f))for(const m of s.matchAll(/(?:sto3Give|addInv)\(\s*'(?:I:)?(\w+)'/g))CODE.add('I:'+m[1]);
const LESSONS=new Set((read('bench3.js').match(/const BN3_WHO=\{(.*?)\};/s)||['',''])[1].match(/(\w+):\[/g).map(s=>s.slice(0,-2)));
const SCENEK=new Set();for(const [f,s] of ALL)if(/^mg4|craftgames|mg365/.test(f))for(const m of s.matchAll(/(?:case |k===?|k:|\b)'(\w+)'|^\s*(\w+)[:(]/gm))SCENEK.add(m[1]||m[2]);
const CHAP=read('chap3.js'),FXK=new Set([...((CHAP.match(/function cp3Fx\([\s\S]*?\nfunction/)||[''])[0]).matchAll(/\bf\.(\w+)/g)].map(m=>m[1]));
// what stands behind a gate of the valley: [what has to be open, how far]
const BEHIND={wickham:['bridge',3],fen:['bridge',3],greyfield:['greyfield',1],old_marrow:['stair',1],rim_road:['rim',1],marrow_halt:['rim',1],unlit_halt:['rim',1],rim_line:['stair',1]};
const NOTGATED={old_marrow:['lookout','tower'],greyfield:['gate','boards'],rim_road:['gate','stand','view']};
const W0ROOMS=[...ROOMS];
// anything a farm can make, grow, find or buy: there's always another. The rest is the story's own, and there's only one
const COMMON=/^(P:|S:|I:(wood|stone|fiber|copper|iron|coal|plank|nails|copper_bar|iron_bar|lamp_oil|candle|cloth|rope|kindling|limestone|worms|bait|bread|flour|mc_flour|stamps|taper|milk|egg|moss|windfall)$)/;

let bad=0,notes=0;const out=[],fail=(c,t)=>{bad++;out.push('  FAIL '+c+': '+t);},note=(c,t)=>{notes++;out.push('  note '+c+': '+t);};

// ---------------------------------------------------------------- the engine, in a world of stand-ins
function world(D,who,done,opt){
  const Q=[],log=[],facts={},W={log,facts,newc:new Set(),items:{},asked:null,unknown:new Set(),calls:new Set(),fxs:new Set()};
  const ctx=vm.createContext({console:{log(){},warn(t,e){log.push('warn '+t+(e?' '+e:''));},error(t,e){log.push('error '+t+' '+(e&&e.message||e||''));}},Math,JSON,Object,Array,String,Number,Map,Set,Promise,RegExp,Error,isNaN,performance,
    setTimeout:f=>{Q.push(f);return Q.length;},clearTimeout(){},setInterval:()=>0,clearInterval(){},fetch:()=>new Promise(()=>{}),BUILD_ID:'walk',TOUCH:false,document:{addEventListener(){},createElement:()=>({style:{}}),head:{appendChild(){}},querySelectorAll:()=>[]}});
  ctx.window=ctx;ctx.W=W;ctx.Q=Q;
  const run=s=>vm.runInContext(s,ctx);
  run(`const V3={on:false};var S={day:1,hour:6.3,room:null,mode:'play',basket:[],inv:{},seeds:{},slots:[],coins:0,energy:9,energyMax:9,q:{},benches:{},furnPlaced:[],fishCaught:0,giftsTotal:0,shipped:0,gifted:{},v3:{}};
    var ST3={cast:{},busy:false,b:{id:'promises'}},TK3={on:false},TK3_ODD={},CUT3={scenes:{},cur:null},ROOMS={},ITEMS={},FESTS={},SEEDS={},SPR={},PLACES={},PLACE_MARKS={},P={x:0,z:0,fx:0,fz:1},KP3={},NM3={on:false,at:[0,0],pile:[0,0]},interact=[],tiles=[],ST3_ROOMS={},ST3_BY={},PEOPLE={};
    var SFX=new Proxy({},{get:(o,k)=>()=>{},has:()=>true}),nop=()=>{},npcs=[],LIFE={},talkingTo=null;
    function v3S(){return S.v3;}function st3Has(){return true;}function st3S(){const v=v3S();v.story=v.story||{kept:{},tools:{}};return v.story;}function st3Is(){return false;}function st3Done(){return false;}
    function kp3S(){const v=v3S();v.keep=v.keep||{seen:{},near:0,kept:0,lamp:{lit:0,oil:9}};return v.keep;}function nm3S(){const v=v3S();v.nell=v.nell||{s:0,n:0};return v.nell;}function sto3S(){const v=v3S();v.store=v.store||{things:[]};return v.store;}
    function kp3Bn(){return 0;}function kp3B(){return {};}function kp3Stones(){return [{x:9,z:9}];}function bn3Stands(){return !!W.facts.bench;}function bn3Spot(){return {x:1,z:1};}function bn3Pos(){return {x:1,z:1};}function bn3Teach(k){W.taught=W.taught||{};W.taught[k]=1;}
    function bn3InBag(k){return W.items[k]|0;}function bn3Look(k){return {name:k};}function sto3Give(k,n){W.items[k]=(W.items[k]|0)+n;}function sto3Out(k,n){W.items[k]=Math.max(0,(W.items[k]|0)-n);}
    function v3Tell(k,d){W.log.push('tell '+k+' '+JSON.stringify(d));}function v3On(){}function v3Has(){return false;}function v3Part(){}function cut3Play(){return false;}
    function st3Save(){}function st3Say(t){W.said=t;}function st3Odd(k){if(!TK3_ODD[k])W.unknown.add('odd '+k);}function st3Card(a,b){W.log.push('card '+a+' '+b);}function st3Use(o){}function st3To(p,r){return {x:p.x,z:p.z,room:r||null};}function st3Pad(){return false;}function st3Lit(){return true;}
    function st3Near(p,r){return !!p&&Math.hypot(p.x-P.x,p.z-P.z)<=r;}function st3Mark(){return true;}function v3At(){return {x:0,z:0};}function npcById(id){let n=npcs.find(n=>n.def.id===id);if(!n)npcs.push(n={x:0,z:0,def:{id,name:id},vis:true});return n;}
    var spots={},spotN=0;const spot=k=>spots[k]||(spots[k]={x:(++spotN)*40,z:0});function st3At(p,m){const q=spot(p+'.'+(m||''));return {x:q.x,z:q.z};}function st3Rm(r){return spot('room.'+r);}function st3Obj(r,s){const q=spot('room.'+r+'.'+s);return {x:q.x,z:q.z};}
    function st3Bed(){return spot('room.cabin.in_bed');}function st3LampAt(){return spot('room.cabin.lamp');}function st3Put(id,x,z){ST3.cast[id]={x,z};const n=npcById(id);n.x=x;n.z=z;return ST3.cast[id];}function st3Off(id){delete ST3.cast[id];}function st3Walk(id){st3Off(id);}
    function fade(){}function faceTo(){}function burst(){}function startAnim(a,t,at,f){f&&f();}function addFriend(k,n){W.hearts=W.hearts||{};W.hearts[k]=(W.hearts[k]||0)+n;}function fearAdd(){}function updateHud(){}function syncSlots(){}function renderHotbar(){}function mg4Run(o,n,cb){cb(W.fail?.1:1);}const m4ico=k=>k;function henSync(){}
    function tk3Fill(t){return t;}function tk3Say(L,end,o){if(W.mid)W.mid();const go=L=>{for(const r of L){if(r.ev&&o&&o.on)o.on(r.ev);if(r.c)go((r.c.find(c=>W.want&&/"ev":"flag:/.test(JSON.stringify(c)))||r.c[W.second?r.c.length-1:0]||[])[1]||[]);}};go(L);end&&end();}
    function openNote(){}function raining(){return false;}function toast(){}var HENS=[];const lamps=[];function kp3BackDoor(){}function cp3Put(id,x,z,d,o){const c=ST3.cast[id]={x:0,z:0};if(o&&o.done)o.done(c);return c;}function cp3Off(id){delete ST3.cast[id];}function kp3LampAt(){return spot('room.cabin.lamp');}function kp3Ch(){return cp3Ch();}
    function dayOfMonth(){return (S.day-1)%31+1;}function newDay(){S.day++;}function val3Open(){}function val3Bridge(){}function kp3SetLit(){}var KP3_FULL=1;`);
  run(CHAP);for(const f of files)if(/^ch\d\d\.js$/.test(f))try{run(read(f));}catch(e){log.push('error '+f+' '+e.message);}
  // what the parts of the game say about themselves, and what a builder will add, are facts here: false until the player goes and does it
  W.has={is:run('Object.keys(CP3_IS)'),c:run('Object.keys(CP3_C)'),at:run('Object.keys(CP3_AT)'),fx:run('Object.keys(CP3_FX)')};
  run(`V3.on=true;for(const k in CP3_IS)CP3_IS[k]=()=>!!W.facts['is.'+k];for(const k in CP3_AT)CP3_AT[k]=()=>spot('is.'+k);for(const k in CP3_RM){const v=CP3_RM[k];delete CP3_RM[k];CP3_RM[k]=typeof v==='string'?v:null;}for(const k in CP3_FX){const f=CP3_FX[k];CP3_FX[k]=k==='pin'?f:function(d){W.calls.add(k);if(typeof d==='function')d();};}
    CP3_C.ripe=v=>!!W.facts['ripe.'+v];CP3_C.more=o=>Object.keys(o).every(k=>W.facts['more.'+k+'.'+cp3S().start+'.'+o[k]]);CP3_C.house=([k,n])=>(W.facts['house.'+k]|0)>=n;CP3_C.thing=([k,n])=>(W.facts['thing.'+k]|0)>=n;CP3_C.bench=v=>!!W.facts['bench.'+v];CP3_C.kept=n=>cp3Kept()>=n;`);
  // the calendar, the presents, the train: the engine asks other parts of the game about these, and here they are facts too
  W.eng=new Set(['mday','trip','gift','lastoil','love'].filter(k=>W.has.c.includes(k)));for(const k of W.eng){W.newc.add(k);run(`CP3_C[${JSON.stringify(k)}]=${NEWC[k]||`v=>typeof v==='number'?(W.facts[${JSON.stringify(k)}]||0)>=v:!!W.facts[${JSON.stringify(k)}+'.'+JSON.stringify(v)]`}`);}
  // the train's own calendar: the table sets it (until chap3.js does, it's done here)
  run(`{const _f=cp3Fx;cp3Fx=function(f,q){_f(f,q);if(f&&f.trip!==undefined)cp3S().trip=f.trip;};}`);
  W.S=()=>run('S');W.fill=n=>{const b=W.S().basket;while(b.length<n)b.push({kind:'turnip',value:1});};W.run=run;W.ctx=ctx;W.flush=()=>{let n=0;while(Q.length&&n++<9999)Q.shift()();};
  W.facts['is.bench']=W.facts.bench=D.ch>2?1:0;W.second=who==='main';
  for(const r of W0ROOMS)run(`ROOMS[${JSON.stringify(r)}]={w:10,d:8,ox:0,oz:0,out:{x:0,z:0}}`);
  for(const id of done)run(`cp3S().done[${JSON.stringify(id)}]=${opt.day-1}`);
  ctx.__D=D;ctx.__day=opt.day;run(`S.day=__day;S.hour=6.3;cp3S().ch=${D.ch};for(const k of ${JSON.stringify(opt.flags)})S.v3.chap.f[k]=1;CP3.D[${D.ch}]=__D;for(const k in __D.odd||{})TK3_ODD[k]=__D.odd[k];`);
  return W;}

// a condition the player can go and make true: made, grown, built, seen to. True if it holds afterwards
// words still to be built that mean the calendar, and can't be hurried
const NEWC={mday:'([a,b])=>{const d=(S.day-1)%31+1;return d>=a&&d<=b;}',
  trip:'([a,b])=>{const t=cp3S().trip||0;return t>=a&&(b===undefined||t<=b);}'};
const TIME=new Set(['mday','trip','day','h','after','since','out','room']);
function make(W,c,q,built){if(!c)return true;if(Array.isArray(c))return c.some(x=>make(W,x,q,built));let ok=true;
  for(const k in c){const v=c[k];W.ctx.__c={[k]:v};W.ctx.__q=q;const has=W.has.c.includes(k);if(has&&W.run('cp3Is(__c,__q)'))continue;
    if(k==='any'){ok=v.some(x=>make(W,x,q,built))&&ok;continue;}if(k==='all'){ok=v.every(x=>make(W,x,q,built))&&ok;continue;}
    if(k==='is'){W.facts['is.'+v]=1;if(!W.has.is.includes(v)){W.unknown.add('is '+v);if(!built(v)){ok=false;continue;}W.run(`CP3_IS[${JSON.stringify(v)}]=()=>1`);}continue;}
    if(k==='item'){for(const i in v){if(COMMON.test(i)||CODE.has(i))W.items[i]=Math.max(W.items[i]|0,v[i]);else if((W.items[i]|0)<v[i])ok=false;if(i==='P:')W.fill(v[i]);}continue;}
    if(k==='ripe'){W.facts['ripe.'+v]=1;continue;}if(k==='thing'||k==='house'){W.facts[k+'.'+v[0]]=Math.max(W.facts[k+'.'+v[0]]|0,v[1]);continue;}if(k==='bench'){W.facts['bench.'+v]=1;continue;}
    if(k==='more'){for(const j in v)W.facts['more.'+j+'.'+W.run('cp3S().start')+'.'+v[j]]=1;continue;}if(k==='near'){W.run(`(()=>{const p=cp3Pos(__c.near[0]);S.room=cp3Room(__c.near[0]);P.x=p.x;P.z=p.z;})()`);continue;}
    if(k==='ship'&&has&&!W.newc.has(k)){W.run('S.shipped=Math.max(S.shipped|0,__c.ship)');continue;}
    if(k==='seen'){W.run(`cp3S().seen[__c.seen]=S.day`);continue;}
    if(!has||W.newc.has(k)){if(!W.eng.has(k)){W.unknown.add('word '+k);if(!built(k)){ok=false;continue;}}if(!has){W.newc.add(k);W.has.c.push(k);W.run(`CP3_C[${JSON.stringify(k)}]=${NEWC[k]||`v=>typeof v==='number'?(W.facts[${JSON.stringify(k)}]||0)>=v:!!W.facts[${JSON.stringify(k)}+'.'+JSON.stringify(v)]`}`);if(W.run('cp3Is(__c,__q)'))continue;}
      if(NEWC[k]){ok=false;continue;}if(typeof v==='number')W.facts[k]=Math.max(W.facts[k]|0,v);else W.facts[k+'.'+JSON.stringify(v)]=1;continue;}
    ok=false;}
  return ok;}
const words=(x,f,p='')=>{if(Array.isArray(x))x.forEach(v=>words(v,f,p));else if(x&&typeof x==='object')for(const k in x){f(k,x[k],p,x);words(x[k],f,k);}};

// a condition without the parts that say where you're standing
const loose=c=>Array.isArray(c)?c.map(loose):c&&typeof c==='object'?Object.fromEntries(Object.entries(c).filter(([k])=>!['near','out','room'].includes(k)).map(([k,v])=>[k,k==='any'||k==='all'||k==='not'?loose(v):v])):c;
function play(D,who,prev,o){const done=who==='main'?prev.main:prev.all,W=world(D,who,done,{day:o.day,flags:prev.flags});{const S0=W.S();S0.v3.val={bridge:0,open:{}};for(const g in prev.open||{})if(g==='bridge')S0.v3.val.bridge=prev.open[g];else S0.v3.val.open[g]=1;}   /* what earlier chapters opened is open */
  const built=w=>!TODAY&&(o.need(w)),R_={end:0,stuck:'',opened:{},closed:{},seen:{},lost:[],reload:0,at:{},mid:new Set(),W},S=()=>W.S(),run=W.run,byId={};for(const q of D.q)byId[q.id]=q;
  if(o.want){W.want=o.want;for(const i of prev.items)W.items['I:'+i]=Math.max(W.items['I:'+i]|0,1);}
  const slow=()=>{const at=W.log.length;run('CP3.err=0;try{cp3Slow();}catch(e){W.err=String(e.message);}');W.flush();if(W.err){const e=W.err;W.err='';if(!R_.err){R_.err=e;fail(D.ch+' '+who,'the engine throws: '+e);}}};
  if(who==='has'){for(const q of D.q)for(const s of q.steps){for(const g of [s.need,s.has,s.each])for(const k in g||{})if(COMMON.test(k))W.items[k]=Math.max(W.items[k]|0,99);for(const c of [s.skip,s.is])if(c)words({c},(k,v)=>{if(k==='is'||k==='bench'||k==='ripe'||k==='thing'||k==='house')if(k!=='house')make(W,{[k]:v},q,built);});}W.fill(30);}
  const main=q=>!!q.main,opens={},wait={},N=o.days+(who==='late'?7*D.q.filter(q=>q.main).reduce((n,q)=>n+q.steps.length,0):0),first=o.day,count={};let chapter=0;
  const open=()=>run('cp3Open().map(e=>[e.q.id,e.st.i,JSON.stringify(e.st)])');const quest=id=>byId[id]||(W.ctx.__i=id,run('cp3All().find(q=>q.id===__i)'));
  // a save, and the page loaded again: the same errands, at the same steps
  const reload=()=>{const a=JSON.stringify(open().map(e=>e.slice(0,2)));W.ctx.__s=JSON.stringify(S());run('S=JSON.parse(__s);CP3.busy=false;CP3.tug=null;CP3.cur=null;CP3.away=0;CP3.kn=null;ST3.cast={};CP3.put={};CP3.pos.clear();');const b=JSON.stringify(open().map(e=>e.slice(0,2)));if(a!==b){fail(D.ch+' '+who,'a save comes back to something else: '+a+' -> '+b);}R_.reload++;};
  const place=(at,q)=>{if(!at||!Array.isArray(at)||!BEHIND[at[0]]||(NOTGATED[at[0]]||[]).includes(at[1]))return '';const [g,n]=BEHIND[at[0]];const V=(S().v3.val||{}),h=g==='bridge'?V.bridge|0:(V.open||{})[g]|0;if(h>=n)return '';const f=D.b?.[0],near=run('W.at');if(near===at[0])return '';return `${at[0]} is behind the ${g}, and nothing has opened it`;};
  const fx=q=>{};
  for(let day=first;day<first+N&&!chapter;day++){
    if(day>first+2)for(const q of D.q)if(!run(`!!(cp3S().q[${JSON.stringify(q.id)}]||cp3S().done[${JSON.stringify(q.id)}])`)&&(who!=='main'||q.main))make(W,q.gate,q,built);
    for(let h=6.25;h<26&&!chapter;h+=.25){S().hour=h>=24?h-24:h;if(h===6.25){S().room='cabin';run("(()=>{const b=st3Bed();P.x=b.x;P.z=b.z;})()");
        W.ctx.__h=0;run("cp3Gates();(()=>{const e=cp3Open().find(e=>e.p.wake||(e.q.wake&&e.st.i===0));if(e){S.room='cabin';S.hour=typeof e.p.wake==='number'?e.p.wake:6.3;cp3S().cur=e.q.id;}})()");}
      if(who!=='main'&&D.jobs&&h===10.25&&run("!!(cp3F('board')||cp3S().ch>2)"))run('for(const k of cp3Notices())if(Object.keys(cp3S().jobs).length<3)cp3S().jobs[k]=S.day;cp3Gates()');
      let guard=0,again=true;while(again&&guard++<60&&!chapter){again=false;const before=open();slow();if(run('cp3S().ch')!==D.ch){chapter=day;break;}
        // somebody at the gate
        const kn=run('CP3.kn&&!CP3.kn.gone?CP3.kn.q.id:""');if(kn&&(main(byId[kn])||who!=='main')){const i0=run(`(cp3S().q[${JSON.stringify(kn)}]||{}).i`);run('cp3Knocked()');W.flush();R_.seen['knock '+kn]=1;const i1=run(`(cp3S().q[${JSON.stringify(kn)}]||{i:99}).i`);if(i1<i0)fail(D.ch+' '+kn,'the knock takes it back a step, '+i0+' to '+i1);run('CP3.kn=null');again=true;reload();}
        for(const [k,L] of [['beats',D.beats||[]],['cast',D.cast||[]],['props',D.props||[]],['looks',D.looks||[]]])L.forEach((b,i)=>{if(R_.seen[k+i])return;W.ctx.__c=loose(b.if);if(b.spot?1:run('cp3Is(__c)'))R_.seen[k+i]=1;});for(const t in D.when||{}){W.ctx.__c=D.when[t];if(!R_.seen['when '+t]&&run('cp3Is(__c)'))R_.seen['when '+t]=1;}
        if(o.want)for(const L of D.looks||[])if(JSON.stringify(L.play||'').includes('"flag","'+o.want+'"')){W.ctx.__c=L.if;W.ctx.__a=L.at;W.ctx.__r=L.play;if(!run('!!cp3F('+JSON.stringify(o.want)+')')&&run('(()=>{S.room=cp3Room(__a);const p=cp3Pos(__a);P.x=p.x;P.z=p.z;return cp3Is(__c);})()')){run('cp3Say(cp3Rows(__r),null,true)');W.flush();R_.turned=1;again=true;}}
        for(const [id,i] of open()){const q=quest(id);if(!q||run(`(cp3S().q[${JSON.stringify(id)}]||{i:-1}).i`)!==i)continue;const p=q.steps[i],key=id+':'+i;R_.opened[id]=R_.opened[id]||day;wait[key]=wait[key]||day;R_.at[id]=i;if(!p)continue;
          if(who==='main'&&!main(q))continue;if(who==='late'&&!R_.lateSkip&&day<wait[key]+6)continue;if(p.opt&&who!=='all'&&who!=='turn')continue;
          // the chapter's last errand waits for the rest, for whoever wants it all
          if(who==='all'&&o.last&&id===o.last&&i===q.steps.length-1&&day<first+N-12&&D.q.some(x=>x.id!==id&&!run(`!!cp3S().done[${JSON.stringify(x.id)}]`)))continue;
          W.ctx.__p=p;W.ctx.__q=q;if(!run('cp3Hr(__p.h)')||(p.do!=='until'&&!run('cp3Is(__p.if,__q)')))continue;
          for(const g of [p.need,p.has])for(const n in g||{}){if(n==='P:')W.fill(g[n]);else if((W.items[n]|0)<g[n]&&(COMMON.test(n)||CODE.has(n)))W.items[n]=g[n];}
          const spots=run('cp3Spots(__p)'),b4=spots.map(a=>place(a,q)).find(Boolean);if(b4&&!TODAY){if(!count['at'+key]){count['at'+key]=1;fail(D.ch+' '+key,b4);}}
          // the game closed in the middle of what's being said, and opened again: it can still be done
          let snap=null;W.mid=()=>{snap=snap||[JSON.stringify(S()),JSON.stringify(W.items)];};
          const st0=run(`JSON.stringify([cp3S().q[__q.id].i,cp3S().q[__q.id].n,cp3S().q[__q.id].m])`);
          if(p.do==='talk'){run(`ST3.cast[__p.who]=ST3.cast[__p.who]||null;if(!ST3.cast[__p.who])delete ST3.cast[__p.who];cp3S().cur=__q.id;cp3Need(__q,__p)&&cp3Do(__q,__p)`);}
          else if(p.do==='use'||p.do==='game')run(`(()=>{const L=cp3Spots(__p);for(let k=0;k<L.length;k++){S.room=cp3Room(L[k]);const p=cp3Pos(L[k]);if(p){P.x=p.x;P.z=p.z;}if(cp3Can(__q,__p,${i},k)){cp3Touch(__q,__p,k);return;}}})()`);
          else if(p.do==='tug'||p.do==='away')run('cp3Need(__q,__p)&&cp3Do(__q,__p)');
          else if(p.do==='go')run('(()=>{const p=cp3Pos(__p.at);S.room=cp3Room(__p.at);if(p){P.x=p.x;P.z=p.z;}})()');
          else if(p.do==='until'){if(o.last0===id&&p.is&&p.is.is&&day<first+14&&D.q.some(x=>x.main&&x.id!==id&&!run(`!!cp3S().done[${JSON.stringify(x.id)}]`)))continue;   // what the game's own code says yes to, in the chapter's last errand: not before the rest
            if(!make(W,p.is,q,built)&&V&&!count['w'+key]){count['w'+key]=1;}}
          else fail(D.ch+' '+key,'a kind of step the engine doesn’t have: '+p.do);
          W.mid=null;W.flush();if(snap&&!count['m'+key]&&!q.job){count['m'+key]=1;const now=[JSON.stringify(S()),JSON.stringify(W.items)],load=a=>{W.ctx.__s=a[0];W.items=JSON.parse(a[1]);run('S=JSON.parse(__s);CP3.busy=false;CP3.tug=null');};load(snap);
            for(const n in p.need||{})if(!(p.one&&p.take&&n in p.take)&&!COMMON.test(n)&&(W.items[n]|0)<p.need[n])R_.mid.add(`${key} (“${(D.items||{})[n.slice(2)]?D.items[n.slice(2)][0]:n.slice(2)}” has been taken already)`);
            if(p.do==='use'&&run(`!!cp3S().q[__q.id]&&cp3S().q[__q.id].i===${i}&&!cp3Spots(__p).some((a,k)=>{S.room=cp3Room(a);return cp3Can(__q,__p,${i},k);})`))R_.mid.add(key+' (every spot has been used, and none is left to touch)');load(now);}
          if(p.do==='go'||p.do==='until')slow();const V_=S().v3.val=S().v3.val||{open:{},bridge:0},f=p.fx&&p.fx.open;
          const st1=run(`cp3S().q[__q.id]?JSON.stringify([cp3S().q[__q.id].i,cp3S().q[__q.id].n,cp3S().q[__q.id].m]):'done'`);
          if(st1!==st0){const n=count[key+st1]=(count[key+st1]||0)+1;if(n>40&&!/^job_/.test(key)){fail(D.ch+' '+key,'it goes round in a circle');return R_;}if(f&&!TODAY)for(const g in f)if(g==='bridge')V_.bridge=Math.max(V_.bridge|0,f[g]);else V_.open[g]=1;again=true;if(V)console.log('     ',who,'day',day,'at',(S().hour).toFixed(2),key,'->',st1);reload();if(run('cp3S().ch')!==D.ch){chapter=day;break;}}}}}
    if(chapter)break;run('S.day++');R_.lastOpen=open().map(e=>e[0]+':'+e[1]);}
  R_.done=run('Object.keys(cp3S().done)');R_.flags=run('Object.keys(cp3S().f)');R_.end=chapter;R_.lastDay=S().day;R_.kept=run('Object.keys(st3S().kept)');return R_;}

// ---------------------------------------------------------------- after Harvest Night: which way you went decides what there is, so each way is walked by itself
function roads(D,c,prev,o){const OTHER=['keeper','burning','train12'],seen={},look=r=>{for(const k in r.seen)seen[k]=1;},ids=D.q.map(q=>q.id);
  const go=(name,flag,whos,want)=>{for(const who of whos){const p=Object.assign({},prev,{flags:prev.flags.filter(f=>!OTHER.includes(f)||f===flag),all:flag?prev.all.filter(x=>x!=='ch12_tea'):prev.all,main:flag?prev.main.filter(x=>x!=='ch12_tea'):prev.main});
      const r=play(D,who,p,Object.assign({},o,{last:'',last0:'',want:D.ch>13&&!flag&&who==='turn'?'letter40':''})),d=new Set(r.done),need=want(who),no=need.filter(x=>!d.has(x)),extra=ids.filter(x=>r.opened[x]&&!need.includes(x)&&!(byWho(x,who)));look(r);
      for(const l of uniq(r.W.log.filter(x=>/^(warn|error)/.test(x))))fail(c,name+' '+who+': '+l);if(r.mid.size)fail(c,'closed in the middle of the scene, and opened again, these can’t be finished: '+[...r.mid].join(', '));
      if(no.length)fail(c,`${name}, ${who}: never finished: ${no.join(', ')}`);if(extra.length)fail(c,`${name}, ${who}: this is given too, and it shouldn’t be: ${extra.join(', ')}`);
      if(!no.length)out.push(`  ok   ${name.padEnd(9)} ${who.padEnd(5)} ${need.length} errands done, saved and loaded ${r.reload} times${r.end?', and the page turns':''}`);}};
  const byWho=(x,who)=>who!=='all'&&!D.q.find(q=>q.id===x).main;
  if(D.ch===13){go('home','',['all','late'],()=>['end_harvest_home']);for(const [f,id] of [['keeper','end_keeper'],['burning','end_burning'],['train12','end_last_train']])go(f,f,['all','late'],()=>[id]);}
  else{const main=D.q.filter(q=>q.main).map(q=>q.id);go('home','',['all'],()=>ids.filter(x=>x!=='ep_letter_in'));go('home','',['main','late'],()=>main);go('home','',['turn'],()=>ids);for(const f of ['burning','train12'])go(f,f,['all'],()=>['ep_letter_in']);}
  for(const [k,L] of [['beats',D.beats||[]],['cast',D.cast||[]],['props',D.props||[]],['looks',D.looks||[]]])L.forEach((x,i)=>{if(!seen[k+i])note(c,`${k} ${i+1} never comes up: ${JSON.stringify(x.if||x.label||x.say).slice(0,140)}`);});for(const t in D.when||{})if(!seen['when '+t])note(c,`nobody ever says the everyday lines marked “${t}”`);}

// ---------------------------------------------------------------- a chapter
function chapter(name,prev){const D=table(name),c=name;if(D.err){fail(c,'mkscript will not have it:\n    '+D.err);return null;}if(!D.q.length){note(c,'no table yet');return null;}
  const miss=new Set(),need=(kind,w,where)=>{const k=kind+' '+w;const listed=new RegExp('`'+w.replace(/[^\w:.]/g,'.')+'`').test(NEEDS);if(!listed&&!miss.has(k)){miss.add(k);fail(c,`${where}: no ${kind} “${w}” in the game, and it isn’t in NEEDS.md`);}else if(listed)miss.add(k);return listed;};
  const never={},W0=world(D,'x',[],{day:9,flags:[]}),given={},sets=new Set([...prev.flags]),marksSet=new Set(prev.marks);
  for(const [f,s] of ALL)if(/^(chap3|ch\d\d|keep3|gifts3|night3|story3|bench3)\.js$/.test(f)){for(const m of s.matchAll(/\bf\.(\w+)\s*=/g))sets.add(m[1]);for(const m of s.matchAll(/flag:\['(\w+)'\]/g))sets.add(m[1]);for(const m of s.matchAll(/f\['@(\w+)'\]\s*=/g))marksSet.add(m[1]);}
  words(D,(k,v)=>{if(k==='flag'&&Array.isArray(v))v.forEach(x=>sets.add(x));if(k==='mark'&&typeof v==='string')marksSet.add(v);if(k==='give'||k==='each')for(const i in v)given[i]=1;});
  const rowsOf=x=>{if(Array.isArray(x)){if(Array.isArray(x[x.length-1])&&x[x.length-1][0]==='!')fail(c,`“${x[x.length-1].slice(1).join(' ')}” is the last row of what’s said, and the engine only does it with the row after it`);if(x[0]==='!'&&x[1]==='flag')sets.add(x[2]);x.forEach(rowsOf);}else if(x&&typeof x==='object')Object.values(x).forEach(rowsOf);};rowsOf(D);
  const chk=(where,o)=>words(o,(k,v,p,x)=>{
    if(k==='at'&&Array.isArray(x.who)&&Array.isArray(v)){spotChk(where,[v[0],v[1]+'1']);return;}
    if(k==='is'&&typeof v==='string'){if(p==='at'||(x.is===v&&Object.keys(x).length===1&&!W0.has.is.includes(v)&&W0.has.at.includes(v)))return;if(p==='dog')return;if(!W0.has.is.includes(v)){if(p==='near'||p==='at2')return;if(need('fact',v,where))fail(c,`${where}: the fact “${v}” isn’t in the game yet, and the engine stops dead on one it doesn’t know. Say it as a condition of its own until it is`);}}
    if(k==='at')for(const a of Array.isArray(v)&&Array.isArray(v[0])?v:[v])spotChk(where,a);
    if(k==='near'&&Array.isArray(v))spotChk(where,v[0]);
    if(k==='who'&&typeof v!=='object'&&!PEOPLE.has(v))need('person',v,where);
    if(k==='call'&&!W0.has.fx.includes(v))need('call',v,where);if(k==='then'&&!W0.has.fx.includes(v))fail(c,`${where}: nothing called “${v}” to do then, and the engine would hang on it`);
    if(k==='sfx'&&!SFXN.has(v))need('sound',v,where);if(k==='teach'&&!LESSONS.has(v))fail(c,`${where}: no lesson “${v}”`);
    if(k==='spr'&&!SPRS.has(v))need('picture',v,where);if(k==='count'&&!['stones','planks'].includes(v)&&!/^[PIS]:/.test(v))need('count',v,where);
    if((k==='flag'||k==='no'))for(const f of arr(v))if(typeof f==='string'&&k==='flag'&&!Array.isArray(v)&&!sets.has(f))(never[f]=never[f]||new Set()).add(where);
    if(k==='since'&&Array.isArray(v)&&!marksSet.has(v[0]))fail(c,`${where}: it counts from “${v[0]}”, and nothing ever marks that`);
    if(k==='thing'&&!THINGS.has(v[0]))need('thing',v[0],where);
    if((k==='need'||k==='take'||k==='give'||k==='each'||k==='has')&&v&&typeof v==='object')for(const i in v){const id=i.slice(2);if(i[0]==='I'&&!ITEMS.has(id)&&!(D.items||{})[id]&&!prev.items.has(id))need('item',id,where);}});
  const spotChk=(where,a)=>{if(!a)return;if(a.row){if(!hasMark(a.row[0],a.row[1]+'1'))need('mark',a.row[0]+'.'+a.row[1],where);return;}if(a.is){if(!W0.has.at.includes(a.is))need('spot',a.is,where);return;}
    if(Array.isArray(a)){if(!PLACE.has(a[0]))need('place',a[0],where);else if(a[1]&&!hasMark(a[0],a[1]))need('mark',a[0]+'.'+a[1],where);return;}if(a.r&&!ROOMS.has(a.r))need('room',a.r,where);if(a.mark&&!hasMark(a.mark[0],a.mark[1]))need('mark',a.mark.join('.'),where);if(a.spr&&!SPRS.has(a.spr))need('picture',a.spr,where);};
  const condChk=(where,x)=>{const go=v=>{if(Array.isArray(v)){v.forEach(go);return;}if(!v||typeof v!=='object')return;for(const k in v){if(!W0.has.c.includes(k))need('word',k,where);if(k==='any'||k==='all'||k==='not')go(v[k]);}};go(x);};
  for(const q of D.q){chk(q.id,q);condChk(q.id,q.gate);if(q.until)condChk(q.id,q.until);if(q.knock)for(const k in q.knock)if(!['day','h','who','at','play','to','fx','step','again','since'].includes(k))fail(c,`${q.id}: a knock has no “${k}”`);
    if(!q.steps||!q.steps.length)fail(c,q.id+': no steps');q.steps.forEach((s,i)=>{const w=q.id+':'+i;condChk(w,s.if);condChk(w,s.skip);condChk(w,s.is);condChk(w,s.alt&&s.alt[0]);condChk(w,s.before&&s.before[0]);
      if(s.do!=='until'&&!s.g)note(c,w+' has no goal line');if(s.do==='until'&&!s.idle&&!s.g)note(c,w+' has no goal line');if(s.do==='use'&&!s.label)fail(c,w+' is a thing to touch with no label');if((s.do==='use'||s.do==='go'||s.do==='game'||s.do==='away'||s.do==='tug')&&!s.at)fail(c,w+' has no place');if(s.do==='go'&&s.if)fail(c,w+': the engine doesn’t look at “if” on a “go”');
      for(const k in s.fx||{})if(!FXK.has(k)&&k!=='open')need('gift word',k,w);if(s.fx&&s.fx.open)need('gift word','open',w);
      for(const h of s.h?(Array.isArray(s.h[0])?s.h:[s.h]):[])if(h[1]-h[0]<1)note(c,`${w} can only be done for ${Math.round((h[1]-h[0])*60)} minutes of the day`);
      for(const n in s.need||{})if(!COMMON.test(n)&&!s.skip&&!s.one&&!(n in(s.take||{})&&q.steps.slice(0,q.steps.indexOf(s)).some(x=>[x.fx&&x.fx.give,x.each].some(g=>g&&g[n]))))note(c,`${w} asks for “${(D.items||{})[n.slice(2)]?D.items[n.slice(2)][0]:n}”, and there’s only one: lost, sold or given away, the errand stops there`);
      if(s.do==='game')for(const g of s.steps||[])if(!SCENEK.has(g.k))need('making step',g.k,w);});}
  for(const k in D.jobs||{}){chk('the notice of '+k,D.jobs[k]);condChk('the notice of '+k,D.jobs[k].if);if(!PEOPLE.has(k))need('person',k,'the corkboard');for(const s of D.jobs[k].steps)for(const n in s.need||{})if(!COMMON.test(n)&&!given[n])fail(c,`the notice of ${k} asks for “${n}”, and nobody gives it`);}
  for(const k of ['cast','props','looks','beats']){(D[k]||[]).forEach((x,i)=>{chk(k+' '+(i+1),x);condChk(k+' '+(i+1),x.if);condChk(k+' '+(i+1),x.only);});}for(const t in D.when||{})condChk('when '+t,D.when[t]);
  for(const p in D.hours||{})if(!PEOPLE.has(p))need('person',p,'the hours');
  for(const f in never)fail(c,`nothing ever sets “${f}”, and these wait for it: ${[...never[f]].join(', ')}`);
  // the walks
  const o={day:prev.day,days:75,need:w=>{const k=[...miss].some(m=>m.endsWith(' '+w));return k||new RegExp('`'+w+'`').test(NEEDS);},last0:(D.q.find(q=>q.steps.some(s=>s.fx&&s.fx.card))||{}).id,last:(D.q.find(q=>q.steps.some(s=>s.fx&&s.fx.card))||{}).id};
  if(D.ch>12){roads(D,c,prev,o);if(miss.size)out.push('  waits for builders: '+[...miss].join(', '));
    return {open:prev.open,all:uniq([...prev.all,...D.q.map(q=>q.id)]),main:uniq([...prev.main,...D.q.filter(q=>q.main).map(q=>q.id)]),flags:[...new Set([...prev.flags,...sets])],marks:[...marksSet],items:new Set([...prev.items,...Object.keys(D.items||{})]),day:prev.day+1};}
  if(!o.last)fail(c,'nothing in it turns to the next chapter (fx.card)');
  const flagsIn=x=>{const f=[];words({x},(k,v)=>{if(k==='flag')f.push(...arr(v));});return f;},turned=[],ungiven=[],title=id=>{const q=D.q.find(q=>q.id===id);return id+(q&&q.main?'':' (optional)');},res={};
  for(const who of ['all','main','late','has']){const r=res[who]=play(D,who,prev,o),d=new Set(r.done);
    if(!r.end)fail(c,`${who}: the chapter never ends. Still open: ${(r.lastOpen||[]).filter(x=>!x.startsWith('job_')).map(x=>{const q=D.q.find(q=>q.id===x.split(':')[0]);return q&&(q.main||who==='all')?x:0;}).filter(Boolean).join(', ')||'nothing'}; never opened: ${D.q.filter(q=>q.main&&!r.opened[q.id]&&!d.has(q.id)).map(q=>q.id).join(', ')||'none'}`);
    if(r.end)out.push(`  ok   ${who.padEnd(5)} ${r.end-prev.day} days, ${D.q.filter(q=>d.has(q.id)).length} of ${D.q.length} errands done, saved and loaded ${r.reload} times`);
    for(const l of uniq(r.W.log.filter(x=>/^(warn|error)/.test(x))))fail(c,who+': '+l);
    if(who==='all'){for(const q of D.q)if(!r.opened[q.id]&&!d.has(q.id))ungiven.push(title(q.id));else if(!d.has(q.id))fail(c,title(q.id)+': it can’t be finished. It stops at step '+((r.lastOpen||[]).find(x=>x.startsWith(q.id+':'))||'?').split(':')[1]);}
    if(who==='all')for(const q of D.q)if(ungiven.includes(title(q.id)))for(const f of flagsIn(q.gate))if((D.looks||[]).some(L=>JSON.stringify(L.play||'').includes('"flag","'+f+'"'))){
      const t=play(D,'turn',prev,Object.assign({},o,{want:f,last:''}));for(const l of uniq(t.W.log.filter(x=>/^(warn|error)/.test(x))))fail(c,f+': '+l);
      if(t.end&&t.done.includes(q.id)){out.push(`  ok   ${f.padEnd(8)} a player who goes looking for it gets it, through ${q.id}`);if(ungiven.includes(title(q.id)))turned.push(title(q.id));}else fail(c,`${f}: ${q.id} never comes, for somebody who goes looking for it${t.turned?'':' (what asks for it never comes up)'}`);D.looks.forEach((x,i)=>{if(t.seen['looks'+i])res.all.seen['looks'+i]=1;});}
    for(const x of turned)if(ungiven.includes(x))ungiven.splice(ungiven.indexOf(x),1);
    if(who==='all'&&ungiven.length)fail(c,'nobody ever gives these, their gates never open: '+ungiven.join(', '));
    if(who==='main')for(const q of D.q)if(q.main&&!d.has(q.id)&&r.end&&!(q.steps[r.at[q.id]]||{}).opt)fail(c,q.id+': the chapter ends without it, for whoever does only the main line');}
  const mids=uniq(['all','main','late','has'].flatMap(w=>[...res[w].mid]));if(mids.length)fail(c,'closed in the middle of the scene, and opened again, these can’t be finished: '+mids.join(', '));
  const quick=play(D,'quick',prev,Object.assign({},o,{last:''})),qd=new Set(quick.done),lost=D.q.filter(q=>!qd.has(q.id)&&!turned.includes(title(q.id))&&!(q.id in quick.at)&&!(q.steps[quick.at[q.id]]||{}).opt)   /* the ones that are open go along when the card comes */
    .map(q=>q.id);
  if(lost.length)note(c,`a player who does everything as it comes still loses ${lost.length} when the chapter turns: ${lost.join(', ')}`);
  for(const [k,L] of [['beats',D.beats||[]],['cast',D.cast||[]],['props',D.props||[]],['looks',D.looks||[]]])L.forEach((x,i)=>{if(x.if&&x.if.no&&prev.flags.has?.(x.if.no)||[...prev.flags].includes(x.if&&x.if.no))return;   /* for a player who never did something in an earlier chapter: these four all have */if(!['all','main','late','has'].some(w=>res[w].seen[k+i]))note(c,`${k} ${i+1} never comes up: ${JSON.stringify(x.if||x.say||x.label||x.spr).slice(0,140)}`);});
  for(const t in D.when||{})if(!['all','main','late','has'].some(w=>res[w].seen['when '+t]))note(c,`nobody ever says the everyday lines marked “${t}”`);
  for(const q of D.q)if(q.knock&&!res.late.seen['knock '+q.id])note(c,`${q.id}: nobody ever comes to knock, for a player who leaves it`);
  if(miss.size)out.push('  waits for builders: '+[...miss].join(', '));
  const all=res.all,flags=new Set([...prev.flags,...all.flags.filter(f=>!f.startsWith('@')),...sets]);
  const wide=Object.assign({},prev.open);words(D.q,(k,v)=>{if(k==='open'&&v&&typeof v==='object')Object.assign(wide,v);});
  return {open:wide,all:uniq([...prev.all,...all.done]),main:uniq([...prev.main,...res.main.done]),flags:[...flags],marks:[...marksSet],items:new Set([...prev.items,...Object.keys(D.items||{})]),day:prev.day+Math.max(5,Math.min(9,quick.end?quick.end-prev.day:7))};}

let prev={open:{},all:[],main:[],flags:[],marks:[],items:new Set(),day:2};
// what comes before the first one asked for is taken as played, so its gates have something to stand on
const every=['CH02','CH03','CH04','CH05','CH06','CH07','CH08','CH09','CH10','CH11','CH12','ENDINGS','EPILOGUE'];
for(const n of every.slice(0,Math.max(...NAMES.map(n=>every.indexOf(n)))+1)){const ask=NAMES.includes(n);
  if(!ask){const D=table(n);if(D.err||!D.q.length)continue;prev={open:prev.open,all:prev.all.concat(D.q.map(q=>q.id)),main:prev.main.concat(D.q.filter(q=>q.main).map(q=>q.id)),flags:prev.flags,marks:prev.marks,items:new Set([...prev.items,...Object.keys(D.items||{})]),day:prev.day+7};
    words(D.q,(k,v)=>{if(k==='open'&&v&&typeof v==='object')Object.assign(prev.open,v);});words(D,(k,v)=>{if(k==='flag'&&Array.isArray(v))prev.flags.push(...v);if(k==='mark'&&typeof v==='string')prev.marks.push(v);});for(const m of JSON.stringify(D).matchAll(/\["!","flag","(\w+)"\]/g))prev.flags.push(m[1]);continue;}
  out.push(`${n}${TODAY?', as the game is today':''}`);const r=chapter(n,prev);if(r)prev=r;}
console.log(out.join('\n'));console.log(bad?`${bad} to put right, ${notes} to know about`:`All of it can be played from first to last. ${notes} to know about`);process.exit(bad?1:0);
