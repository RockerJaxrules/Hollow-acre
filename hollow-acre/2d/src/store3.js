/* ================= the rebuild (?v3=1): storage you can really use, and the things you carry and set down (docs/SYSTEMS_V2.md §10).
   - A THING is something you make, carry and place: a chest here, a lamp or a lamp post in night3.js. It rides in the bag as N:<kind>,
     its outline shows when you hold it where it can go, and it's kept in v3S().store.things.
   - A CHEST holds stacks: anything in the bag but your tools. Tap a stack to send it across; Put away fills the stacks a chest already
     has; Take all; Sort; a name and a colour. A larder takes food, a seed cabinet seeds.
   - Every chest on the farm counts for the benches: sto3Count(item), sto3Take(item,n) (docs/V3_BUILD.md), sto3Pull(key,n) into the bag.
   Items are named the way the bag names them: I:wood, P:turnip (a crop), S:corn (seeds), F:chair, K:farm (a bench), N:chest. A bare
   name (wood, turnip) is the material, or the crop. ================= */
const STO3={open:null,step:'all',made:new Map(),el:null,ready:false};
const STO3_DEF={
  chest:{name:'Chest',spr:'in_hopechest',fp:[1.25,.5],cap:24,desc:'Holds 24 stacks. The benches take from it by themselves.'},
  bigchest:{name:'Big chest',spr:'in_trapchest',fp:[1.2,.5],cap:36,desc:'Banded at the forge. Holds 36 stacks.'},
  larder:{name:'Larder',spr:'in_cabinet',fp:[1.35,.45],cap:24,only:'food',desc:'Food and crops only. Holds 24 stacks.'},
  dresser:{name:'Dresser',spr:'in_dresser',fp:[1.7,.45],cap:12,desc:'Holds 12 stacks of anything.'},
  seedcab:{name:'Seed cabinet',spr:'in_shelf_jars',fp:[1.5,.42],cap:24,only:'seed',desc:'Seeds only, every drawer labelled.'}};
const STO3_COL=[['natural','#a06c38','Plain'],['walnut','#573521','Walnut'],['white','#e2ded4','White'],['sage','#6d8355','Sage'],['red','#913b31','Red']];
function sto3S(){const V=v3S();if(!V.store||typeof V.store!=='object')V.store={};const s=V.store;if(!s.bag)s.bag={};if(!Array.isArray(s.things))s.things=[];if(!s.n)s.n=1;return s;}
const sto3Things=()=>V3.on?sto3S().things:[];
const sto3Boxes=()=>sto3Things().filter(t=>STO3_DEF[t.k]&&STO3_DEF[t.k].cap);
// ---- the names of things: a bare name is a material, else a crop
function sto3Key(item){const k=String(item||'');return k.includes(':')?k:ITEMS[k]?'I:'+k:'P:'+k;}
const sto3Id=key=>key.slice(key.indexOf(':')+1);
const sto3Have=key=>{const it=itemInfo(key);return it&&!it.tool?it.qty|0:0;};
// room for a thing in the bag: a stack of it is there already, or a slot is free
function sto3Fits(key){syncSlots();return S.slots.indexOf(key)>=0||S.slots.some((q,i)=>!q&&i<S.bagSize);}
// ---- out of the bag, and into it. A load carries what makes it itself: what a crop is worth, how well a thing was made
function sto3Out(key,n){const id=sto3Id(key),t=key[0],L={key,n:0};n=Math.min(n,sto3Have(key));if(n<=0)return L;
  if(t==='I'){let left=n;if(typeof iqTrim==='function')iqTrim(id);const g=(S.iq&&S.iq[id])||[0,0,0,0],q=[0,0,0,0];
    const plain=Math.max(0,inv(id)-g[1]-g[2]-g[3]);let m=Math.min(left,plain);left-=m;q[0]=m;g[0]=Math.max(0,g[0]-m);
    for(let s=1;s<4&&left>0;s++){m=Math.min(left,g[s]);g[s]-=m;q[s]=m;left-=m;}
    S.inv[id]=Math.max(0,inv(id)-n);if(typeof iqTrim==='function')iqTrim(id);L.n=n;if(q[1]+q[2]+q[3])L.q=q;}
  else if(t==='P'){L.b=[];for(let i=S.basket.length-1;i>=0&&L.b.length<n;i--)if(S.basket[i].kind===id)L.b.push(S.basket.splice(i,1)[0]);L.n=L.b.length;}
  else if(t==='S'){S.seeds[id]-=n;L.n=n;}
  else{const A=t==='F'?S.furnBag:t==='K'?S.benchBag:null;
    if(A){for(let i=A.length-1;i>=0&&L.n<n;i--)if(A[i]===id){A.splice(i,1);L.n++;}}
    else if(t==='N'){const b=sto3S().bag;b[id]-=n;if(b[id]<=0)delete b[id];L.n=n;}}
  return L;}
function sto3In(L){if(!L||L.n<=0)return;const id=sto3Id(L.key),t=L.key[0];
  if(t==='I'){addInv(id,L.n);if(L.q&&typeof iqAdd==='function')for(let s=1;s<4;s++)if(L.q[s])iqAdd(id,s,L.q[s]);}
  else if(t==='P'){const b=L.b||[];for(let i=0;i<L.n;i++)S.basket.push(b[i]||{kind:id,value:(SEEDS[id]&&SEEDS[id].sell)||1});}
  else if(t==='S')S.seeds[id]=(S.seeds[id]||0)+L.n;
  else if(t==='F')for(let i=0;i<L.n;i++)S.furnBag.push(id);
  else if(t==='K')for(let i=0;i<L.n;i++)S.benchBag.push(id);
  else if(t==='N'){const b=sto3S().bag;b[id]=(b[id]||0)+L.n;}
  syncSlots();}
const sto3Give=(key,n)=>sto3In({key,n:n||1});
// ---- a box's stacks
function sto3Takes(T,key){const d=STO3_DEF[T.k];if(!d||!d.cap||key[0]==='T')return false;if(!d.only)return true;const id=sto3Id(key);
  if(d.only==='seed')return key[0]==='S';return key[0]==='P'||(key[0]==='I'&&!!(ITEMS[id]&&ITEMS[id].food));}
const sto3Slot=(T,key)=>(T.s||(T.s=[])).findIndex(q=>q&&q.key===key);
const sto3Used=T=>(T.s||[]).filter(Boolean).length;
const sto3Free=(T,key)=>sto3Slot(T,key)>=0||sto3Used(T)<STO3_DEF[T.k].cap;
function sto3PutLoad(T,L){if(!L||L.n<=0||!sto3Takes(T,L.key)||!sto3Free(T,L.key))return false;let i=sto3Slot(T,L.key);
  if(i<0){i=T.s.findIndex(q=>!q);if(i<0)i=T.s.length;T.s[i]={key:L.key,n:0};}const q=T.s[i];q.n+=L.n;
  if(L.b)q.b=(q.b||[]).concat(L.b);if(L.q)q.q=[0,1,2,3].map(s=>((q.q||[])[s]||0)+(L.q[s]||0));return true;}
// n out of one stack: the plainest first
function sto3Lift(T,i,n){const q=(T.s||[])[i];if(!q)return {key:'I:none',n:0};n=Math.min(n,q.n);const L={key:q.key,n};if(q.b)L.b=q.b.splice(0,n);
  if(q.q){let left=n;const g=q.q,plain=Math.max(0,q.n-g[1]-g[2]-g[3]);let m=Math.min(left,plain);left-=m;const o=[m,0,0,0];
    for(let s=1;s<4&&left>0;s++){m=Math.min(left,g[s]);g[s]-=m;o[s]=m;left-=m;}if(o[1]+o[2]+o[3])L.q=o;if(!(g[1]+g[2]+g[3]))delete q.q;}
  q.n-=n;if(q.n<=0)T.s[i]=null;return L;}
// ---- the calls the rest of the rebuild uses
function sto3Count(item){if(!V3.on)return 0;const key=sto3Key(item);let n=0;for(const T of sto3Boxes())for(const q of T.s||[])if(q&&q.key===key)n+=q.n;return n;}
// where it is: [{name,n}] for a card ("5 in Chest")
function sto3Where(item){const key=sto3Key(item),out=[];for(const T of sto3Boxes()){let n=0;for(const q of T.s||[])if(q&&q.key===key)n+=q.n;if(n)out.push({name:sto3Name(T),n});}return out;}
function sto3Loads(key,n){const out=[];for(const T of sto3Boxes()){for(let i=0;i<(T.s||[]).length&&n>0;i++){const q=T.s[i];if(!q||q.key!==key)continue;const L=sto3Lift(T,i,n);n-=L.n;out.push(L);}}if(out.length)sto3Dirty();return out;}
function sto3Take(item,n){if(!V3.on)return 0;return sto3Loads(sto3Key(item),n==null?1:n).reduce((a,L)=>a+L.n,0);}
function sto3Pull(key,n){const L=sto3Loads(key,n);for(const q of L)sto3In(q);return L.reduce((a,q)=>a+q.n,0);}
// a load that has nowhere else to go (a job whose maker's bag is full, a guest who left): the first chest with room
function sto3Stow(L){for(const T of sto3Boxes())if(sto3Takes(T,L.key)&&sto3PutLoad(T,L)){sto3Dirty();return T;}return null;}
const sto3Name=T=>T.name||STO3_DEF[T.k].name;
let sto3Dirty=function(){if(STO3.open)sto3Paint();};

if(V3.on){
Object.assign(ITEMS,{plank:{name:'Planks',icon:'plank3',sell:2,desc:'Sawn at Grandpa’s workbench. Furniture, shutters and chests start here.'}});
if(typeof cicoMake==='function')cicoMake('plank3',(p,poly)=>{for(const [y,a,b,c] of [[7,'#c89a5e','#a8763e','#6c401f'],[14,'#d8ae72','#b6824a','#7a4a24'],[21,'#bc8c52','#9a6a36','#5e3818']]){
  p(4,y,24,6,b);p(4,y,24,2,a);p(4,y+5,24,1,c);p(4,y,2,6,a);p(9,y+3,6,1,c);p(18,y+2,5,1,c);p(26,y,2,6,c);}});
// the first chest is made by hand, from the bag's Craft page
CRAFT.push(['chest','Chest',{wood:12},'Holds 24 stacks. Set it down anywhere on the farm or at home.',()=>sto3Give('N:chest',1)]);CRAFT_ICON.chest='in_hopechest';
// ---------------------------------------------------------------- a thing in the bag
{const _ii=itemInfo;itemInfo=function(key){if(!key||key[0]!=='N'||key[1]!==':')return _ii.apply(this,arguments);const id=key.slice(2),d=STO3_DEF[id];if(!d)return null;
    return {key,type:'K',id:'n3:'+id,name:d.name,desc:d.desc+(d.hold?' '+d.hold:' Hold it to set it down.'),icon:d.icon||d.spr,qty:sto3S().bag[id]||0};};}
{const _ak=allItemKeys;allItemKeys=function(){const ks=_ak.apply(this,arguments),b=sto3S().bag;for(const k in b)if(b[k]>0&&STO3_DEF[k])ks.push('N:'+k);return ks;};}
// where a kind may stand: in your own rooms, out on the farm, or both. '' when it's fine here
}
function sto3Here(d){const home=S.room&&((typeof decMine==='function'&&decMine())||String(S.room).startsWith('cabin'));
  if(S.room&&!home)return 'Not in here.';if(d.at==='in'&&!S.room)return 'That goes in the house.';if(d.at==='out'&&S.room)return 'That goes outside.';return '';}
if(V3.on){
// (the bag's own words for a bench don't fit a lamp: "take it out onto the farm")
{const quiet=f=>function(a){const key=typeof a==='string'?a:S.slots[a];if(!key||key[0]!=='N')return f.apply(this,arguments);const t=toast;toast=function(){};let r;try{r=f.apply(this,arguments);}finally{toast=t;}
    const d=STO3_DEF[sto3Id(key)];if(d&&S.mode==='play'&&!S.paused){const no=d.fix?'':sto3Here(d);toast(no||d.name+(d.hold?'. '+d.hold:''),1.6);}return r;};
  slotUse=quiet(slotUse);holdItem=quiet(holdItem);}
// ---------------------------------------------------------------- holding one: the outline, then set down
}
function sto3Hold(k,key){const d=STO3_DEF[k],T={k,rot:'S'};const [w,dd]=d.fp;
  startPlace({spr:d.spr,w,d:dd,room:S.room||undefined,name:d.name.toLowerCase(),held:key,wall:d.wall,n3:k,_cg3:1,cancel(){},
    done(x,z){const L=sto3Out(key,1);if(!L.n)return;const T2=Object.assign({id:sto3S().n++,x,z,room:S.room||null},T,{rot:undefined});if(d.cap)T2.s=[];if(d.init)d.init(T2);
      sto3S().things.push(T2);sto3Build(T2,true);SFX.thud&&SFX.thud(0,.3);v3Tell('placed',{k,x,z,room:T2.room});syncSlots();}});}
if(V3.on){
setInterval(()=>{try{if(S.mode!=='play'||S.paused||PLACE.on)return;const it=selectedItem(),key=it&&it.key;if(!key||key[0]!=='N'||it.qty<=0||HELD.skip===key)return;
    const k=sto3Id(key),d=STO3_DEF[k];if(!d||d.fix||sto3Here(d))return;sto3Hold(k,key);}catch(e){}},150);
// a wall piece keeps to the back wall, at its own height, clear of the others
{const _ps=placeSpot;placeSpot=function(){const sp=PLACE.spec;if(!PLACE.on||!sp||!sp.wall||!sp.room)return _ps.apply(this,arguments);const R=ROOMS[sp.room];
    const x=PLACE.manual&&PLACE.x!=null?PLACE.x:P.x;return [clamp(Math.round(x*8)/8,R.ox+.5,R.ox+R.w-.5),R.oz-.45];};}
{const _pv=placeValid;placeValid=function(x,z){const sp=PLACE.spec;if(!sp||!sp.n3)return _pv.apply(this,arguments);
    if(sp.wall&&sp.room){if(S.room!==sp.room)return 'Take it inside first.';
      for(const T of sto3Things())if(T.room===sp.room&&STO3_DEF[T.k].wall&&Math.abs(T.x-x)<.7)return 'Something is hanging there.';return null;}
    const r=_pv.apply(this,arguments);return r==='You are standing there.'&&sp.w<.7?null:r;};}
// ---------------------------------------------------------------- a thing in the world: its picture, its footprint, what touching it does
}
function sto3Spr(T){const d=STO3_DEF[T.k];return T.col&&T.col!=='natural'&&typeof finishSpr==='function'?finishSpr(d.spr,T.col):d.spr;}
function sto3Build(T,fresh){const d=STO3_DEF[T.k];if(!d)return null;sto3Unbuild(T);const spr=sto3Spr(T);
  const o=obj(spr,T.x,T.z,{kind:d.wall||d.flat?'flat':'furn',room:T.room||undefined,night:d.night||null});o.n3=T.id;const M={T,o,rects:[],its:[]};
  if(!d.wall&&!d.flat){const [w,dd]=d.fp;addRect(T.x-w/2,T.z-dd,T.x+w/2,T.z-.02);M.rects.push(rects[rects.length-1]);}
  const it={x:T.x,z:T.z+(d.wall?1:.35),r:d.r||1.15,n3:T.id,on:()=>(S.room||null)===(T.room||null)&&!PLACE.on,label:()=>d.label?d.label(T):'Open',ok:()=>!d.can||d.can(T),act(){d.use?d.use(T):sto3Open(T);}};
  interact.push(it);M.its.push(it);STO3.made.set(T.id,M);if(fresh)burst(T.x,T.z-.2,10,'#c8a070',1.1,.5,2);return M;}
function sto3Unbuild(T){const M=STO3.made.get(T.id);if(!M)return;M.o.hide=true;let i=OBJ.indexOf(M.o);if(i>=0)OBJ.splice(i,1);
  for(const r of M.rects){i=rects.indexOf(r);if(i>=0)rects.splice(i,1);}for(const q of M.its){i=interact.indexOf(q);if(i>=0)interact.splice(i,1);}STO3.made.delete(T.id);}
function sto3Remove(T){sto3Unbuild(T);const A=sto3S().things,i=A.indexOf(T);if(i>=0)A.splice(i,1);}
// back into the bag: an empty chest, or anything else as it is
function sto3PickUp(T){const d=STO3_DEF[T.k],key='N:'+T.k;if(d.cap&&sto3Used(T)){toast('Empty it first.',1.6);SFX.deny();return false;}if(!sto3Fits(key)){sto3Full();return false;}
  if(d.lift)d.lift(T);sto3Remove(T);sto3Give(key,1);SFX.page&&SFX.page();return true;}
const sto3Full=()=>{toast('Your bag is full.',1.6);SFX.deny();};
function sto3Boot(){for(const M of [...STO3.made.values()])sto3Unbuild(M.T);sto3S().things=sto3S().things.filter(T=>T&&STO3_DEF[T.k]&&isFinite(T.x)&&isFinite(T.z));for(const T of sto3S().things)sto3Build(T);STO3.ready=true;v3Tell('things');}
if(V3.on){
{const _lg=loadGame;loadGame=function(){const r=_lg.apply(this,arguments);try{sto3Boot();}catch(e){console.error('store3',e);}return r;};}

// ---------------------------------------------------------------- the two panels of the rebuild share a look, and the arrow keys
{const css=document.createElement('style');css.textContent=`
.p3{width:min(760px,94vw)!important;padding:14px 16px 12px!important;box-sizing:border-box}
.p3:not([hidden]){display:flex!important;flex-direction:column!important;overflow:hidden!important}
.p3 .p3h{flex:none;display:flex;align-items:center;gap:10px;margin-bottom:8px;min-width:0}.p3 h2{margin:0!important;font-size:20px;line-height:1.1}
.p3 .p3b{flex:1 1 auto;min-height:0;overflow:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch}
.p3 .p3f{flex:none;display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin-top:8px}.p3 .p3f .sp{flex:1}
.p3 button{font:inherit;color:var(--bone);cursor:pointer;touch-action:manipulation}.p3 .k3{min-height:40px;padding:6px 12px;font-size:14px;border:0;background:#4a2e18;box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 4px #8a5a2a}
.p3 .k3.on{background:#8a5a2a;box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 4px #f0a040}.p3 .k3:disabled{opacity:.45;cursor:default}.p3 .k3:hover:not(:disabled){filter:brightness(1.15)}
.p3 button:focus-visible{outline:2px solid #ffe08a;outline-offset:-2px}
#sto3 .cols{display:grid;grid-template-columns:1fr 1fr;gap:14px}#sto3 h3{margin:0 0 5px;font-family:var(--font-display);font-weight:400;font-size:15px;color:var(--ember);display:flex;justify-content:space-between}#sto3 h3 small{color:var(--dim);font-size:12px}
#sto3 .g{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:3px;user-select:none}
#sto3 .s{position:relative;aspect-ratio:1;min-width:0;padding:0;border:0;background:#c8955a;box-shadow:inset 0 0 0 2px #5a3418,inset 2px 2px 0 2px #e8b878;touch-action:pan-y}
#sto3 .s:disabled{cursor:default}#sto3 .s.no:disabled img{opacity:.35}#sto3 .s.e{background:#a87c4c;box-shadow:inset 0 0 0 2px #5a3418}#sto3 .s img{position:absolute;inset:8%;width:84%;height:84%;image-rendering:pixelated;pointer-events:none}
#sto3 .s b{position:absolute;right:3px;bottom:2px;font:12px/1 'Hollow Pixel',monospace;color:#fff4dc;text-shadow:1px 1px 0 #2a1608,-1px 0 0 #2a1608,0 -1px 0 #2a1608;pointer-events:none}
#sto3 .s.pop img{animation:p3pop .22s steps(4)}@keyframes p3pop{0%{transform:scale(.5)}60%{transform:scale(1.2)}100%{transform:none}}
#sto3 .g.over{outline:2px solid #ffe08a}#sto3Name{background:none;border:0;border-bottom:2px dotted #8a5a2a;color:var(--ember);font:inherit;font-size:20px;font-family:var(--font-display);min-width:0;width:11em;padding:2px 0}
#sto3 .dots{display:flex;gap:4px;margin-left:auto}#sto3 .dots button{width:30px;height:30px;padding:0;border:0;box-shadow:inset 0 0 0 2px #1a0e06}#sto3 .dots button.on{box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 4px #ffe08a}
#sto3Say{flex:none;min-height:18px;margin-top:6px;font-size:13px;color:var(--dim)}#sto3Say b{color:var(--bone);font-weight:400}
#sto3Ghost{position:fixed;z-index:200;width:44px;height:44px;image-rendering:pixelated;pointer-events:none;transform:translate(-50%,-50%)}
@media (max-width:620px){#sto3 .cols{grid-template-columns:1fr;gap:8px}.p3{padding:12px!important;width:calc(100vw - 16px)!important}.p3 .p3f .sp{display:none}#sto3 .p3f .k3{flex:1 1 auto;padding:6px 8px}#sto3Name{width:8em}#sto3 .dots button{width:32px;height:32px}}
@media (max-height:460px){.p3 .p3h{margin-bottom:4px}.p3 h2,#sto3Name{font-size:17px}#sto3Say{min-height:0;margin-top:3px}.p3 .p3f{margin-top:4px}#sto3 .g{grid-template-columns:repeat(8,minmax(0,1fr))}}
body.buildmode #tut,body:has(.p3:not([hidden])) #tut,body:has(.p3:not([hidden])) #hud,body:has(.p3:not([hidden])) :is(#btnBag,#hotbar,#btnUse,#btnAct,#joy,#bars,#btnDecor,#lesson){visibility:hidden!important}`;document.head.appendChild(css);
  for(const id of ['sto3','bn3']){if(typeof PANELS!=='undefined')PANELS.push(id);if(typeof PL37!=='undefined')PL37.modal.push(id);if(typeof U37_MODAL_IDS!=='undefined')U37_MODAL_IDS.push(id);}}
}
// the arrow keys move between the buttons of a panel, by where they are
function sto3Nav(root,e){const d={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[e.code];if(!d)return false;const ae=document.activeElement;
  if(ae&&ae.tagName==='INPUT'&&d[0])return false;const A=[...root.querySelectorAll('button:not(:disabled),input')].filter(b=>b.offsetParent!==null);if(!A.length)return false;
  if(!ae||!root.contains(ae)||ae===root){(A.find(b=>b.closest('.p3b'))||A.find(b=>b.tagName!=='INPUT')||A[0]).focus();return true;}const r=ae.getBoundingClientRect(),cx=r.left+r.width/2,cy=r.top+r.height/2;let best=null,bs=1e9;
  for(const b of A){if(b===ae)continue;const q=b.getBoundingClientRect(),x=q.left+q.width/2-cx,y=q.top+q.height/2-cy,f=x*d[0]+y*d[1],o=Math.abs(x*d[1])+Math.abs(y*d[0]);if(f<4)continue;const s=f+o*2.2;if(s<bs){bs=s;best=b;}}
  if(best){best.focus({preventScroll:true});best.scrollIntoView({block:'nearest'});}return true;}
if(V3.on){

// ---------------------------------------------------------------- the storage screen
{const el=document.createElement('div');el.className='sheet p3';el.id='sto3';el.hidden=true;el.setAttribute('role','dialog');el.setAttribute('aria-label','Storage');
  el.innerHTML=`<div class="p3h"><input id="sto3Name" maxlength="18" aria-label="Name this chest" autocomplete="off" spellcheck="false"><div class="dots" id="sto3Col">${STO3_COL.map(([k,c,n])=>`<button data-c="${k}" style="background:${c}" aria-label="${n}" title="${n}"></button>`).join('')}</div></div>
    <div class="p3b"><div class="cols"><div><h3><span>In here</span><small id="sto3N"></small></h3><div class="g" id="sto3Box"></div></div><div><h3><span>Your bag</span><small id="sto3M"></small></h3><div class="g" id="sto3Bag"></div></div></div></div>
    <div id="sto3Say"></div>
    <div class="p3f"><button class="k3 hot" id="sto3Put">Put away</button><button class="k3" id="sto3All">Take all</button><button class="k3" id="sto3Sort">Sort</button><button class="k3" id="sto3Step"></button><span class="sp"></span><button class="k3" id="sto3Lift">Pick up</button><button class="k3" id="sto3Close">Close</button></div>`;
  document.body.appendChild(el);STO3.el=el;
  const mk=(g,n,box)=>{while(g.children.length>n)g.lastChild.remove();while(g.children.length<n){const b=document.createElement('button');b.className='s e';b.dataset.i=g.children.length;b.dataset.box=box;b.innerHTML='<img alt="" hidden><b></b>';g.appendChild(b);}};
  const cell=(b,it,n,no)=>{const im=b.firstChild,sig=it?it.key+'|'+n+'|'+no:'';if(b._s===sig)return;const was=b._k,wn=b._n||0;b._s=sig;b._k=it?it.key:'';b._n=it?n:0;b.classList.toggle('e',!it);b.classList.toggle('no',!!no);b.disabled=!it||!!no;
    if(it){im.src=iconOf(it.icon);im.hidden=false;b.setAttribute('aria-label',it.name+(n>1?' ×'+n:''));b.lastChild.textContent=n>1?n:'';if(STO3.live&&(was!==it.key||n>wn)){b.classList.remove('pop');void b.offsetWidth;b.classList.add('pop');}}
    else{im.hidden=true;im.removeAttribute('src');b.setAttribute('aria-label','empty');b.lastChild.textContent='';}};
  STO3.paint=()=>{const T=STO3.open;if(!T)return;const d=STO3_DEF[T.k];syncSlots();mk($('sto3Box'),d.cap,1);mk($('sto3Bag'),S.bagSize,0);let any=0,match=0;
    [...$('sto3Box').children].forEach((b,i)=>{const q=(T.s||[])[i];cell(b,q?itemInfo(q.key)||{key:q.key,name:sto3Id(q.key),icon:sto3Id(q.key)}:null,q?q.n:0);if(q)any++;});
    [...$('sto3Bag').children].forEach((b,i)=>{const it=itemInfo(S.slots[i]),can=it&&!it.tool&&sto3Takes(T,it.key);cell(b,it,it?it.qty:0,it&&!can);if(can&&sto3Slot(T,it.key)>=0)match++;});
    setTxt($('sto3N'),any+' / '+d.cap);setTxt($('sto3M'),S.slots.slice(0,S.bagSize).filter(Boolean).length+' / '+S.bagSize);
    $('sto3Put').disabled=!match;$('sto3All').disabled=!any;$('sto3Sort').disabled=any<2;$('sto3Lift').disabled=any>0;setTxt($('sto3Step'),{all:'Move: all',half:'Move: half',one:'Move: 1'}[STO3.step]);
    for(const b of $('sto3Col').children)b.classList.toggle('on',(T.col||'natural')===b.dataset.c);};
  const say=h=>{$('sto3Say').innerHTML=h;};
  STO3.say=()=>say(matchMedia('(pointer:fine)').matches?'Click a stack to send it across. Shift-click sends one.':'Tap a stack to send it across.');
  // one stack across: all of it, half, or one
  const amount=(n,one)=>one||STO3.step==='one'?1:STO3.step==='half'?Math.ceil(n/2):n;
  STO3.move=(box,i,one)=>{const T=STO3.open;if(!T)return false;
    if(box){const q=(T.s||[])[i];if(!q)return false;const nm=(itemInfo(q.key)||{name:sto3Id(q.key)}).name;if(!sto3Fits(q.key)){say('<b>Your bag is full.</b>');SFX.deny();return false;}const L=sto3Lift(T,i,amount(q.n,one));sto3In(L);say(`<b>${nm}${L.n>1?' ×'+L.n:''}</b> to your bag.`);}
    else{const it=itemInfo(S.slots[i]);if(!it||it.tool||!sto3Takes(T,it.key))return false;if(!sto3Free(T,it.key)){say(`<b>${askEsc(sto3Name(T))} is full.</b>`);SFX.deny();return false;}
      const L=sto3Out(it.key,amount(it.qty,one));sto3PutLoad(T,L);say(`<b>${it.name}${L.n>1?' ×'+L.n:''}</b> put away.`);}
    SFX.plant&&SFX.plant();sto3Moved();return true;};
  const Q={};
  // everything this box already has a stack of
  Q.put=()=>{const T=STO3.open;let n=0;syncSlots();for(const k of S.slots.slice(0,S.bagSize)){if(!k||k[0]==='T'||sto3Slot(T,k)<0)continue;const L=sto3Out(k,1e9);if(L.n){sto3PutLoad(T,L);n+=L.n;}}
    if(n){say(`<b>${n}</b> put away.`);SFX.harvest();}else{say('Nothing in your bag matches this chest.');SFX.deny();}sto3Moved();};
  Q.all=()=>{const T=STO3.open;let n=0,left=0;for(let i=0;i<(T.s||[]).length;i++){const q=T.s[i];if(!q)continue;if(!sto3Fits(q.key)){left++;continue;}n+=q.n;sto3In(sto3Lift(T,i,q.n));}
    if(n)SFX.harvest();else SFX.deny();say(left?`<b>Your bag is full.</b> ${left} stack${left>1?'s':''} left in here.`:`<b>${n}</b> taken.`);sto3Moved();};
  Q.sort=()=>{const T=STO3.open,o={S:0,P:1,I:2,F:3,K:4,N:5};const nm=q=>(itemInfo(q.key)||{name:q.key}).name;T.s=(T.s||[]).filter(Boolean).sort((a,b)=>(o[a.key[0]]-o[b.key[0]])||nm(a).localeCompare(nm(b)));SFX.page();sto3Moved();};
  Q.step=()=>{STO3.step={all:'half',half:'one',one:'all'}[STO3.step];SFX.click&&SFX.click();sto3Paint();};
  Q.lift=()=>{const T=STO3.open;const key='N:'+T.k;if(sto3PickUp(T)){sto3Close();holdItem(key);}};STO3.q=Q;
  for(const [id,f] of [['sto3Put','put'],['sto3All','all'],['sto3Sort','sort'],['sto3Step','step'],['sto3Lift','lift']])$(id).addEventListener('click',()=>Q[f]());
  $('sto3Close').addEventListener('click',()=>sto3Close());
  $('sto3Col').addEventListener('click',e=>{const b=e.target.closest('button'),T=STO3.open;if(!b||!T)return;T.col=b.dataset.c;const M=STO3.made.get(T.id);if(M)M.o.spr=sto3Spr(T);SFX.page();sto3Paint();});
  const nm=$('sto3Name');nm.addEventListener('input',()=>{const T=STO3.open;if(T)T.name=nm.value.replace(/[<>]/g,'').trim()||undefined;});nm.addEventListener('keydown',e=>{e.stopPropagation();if(e.key==='Enter'||e.key==='Escape')nm.blur();});
  // a tap sends a stack across; so does dragging it over (a click from the keyboard or a pad comes through as a click)
  let dr=null,skip=0;const over=(e,box)=>{const r=$(box?'sto3Bag':'sto3Box').getBoundingClientRect();return e.clientX>=r.left&&e.clientX<=r.right&&e.clientY>=r.top&&e.clientY<=r.bottom;};
  const drop=()=>{const g=$('sto3Ghost');if(g)g.remove();$('sto3Box').classList.remove('over');$('sto3Bag').classList.remove('over');dr=null;};
  el.addEventListener('pointerdown',e=>{const b=e.target.closest&&e.target.closest('.s');if(!b||b.disabled||e.pointerType!=='mouse')return;dr={b,x:e.clientX,y:e.clientY,id:e.pointerId,on:false};});
  addEventListener('pointermove',e=>{if(!dr||e.pointerId!==dr.id)return;if(!dr.on&&Math.hypot(e.clientX-dr.x,e.clientY-dr.y)>8){dr.on=true;const g=document.createElement('img');g.id='sto3Ghost';g.src=dr.b.firstChild.src;document.body.appendChild(g);}
    if(dr.on){const g=$('sto3Ghost');g.style.left=e.clientX+'px';g.style.top=e.clientY+'px';const box=dr.b.dataset.box==='1';$(box?'sto3Bag':'sto3Box').classList.toggle('over',over(e,box));}});
  addEventListener('pointerup',e=>{if(!dr||e.pointerId!==dr.id)return;const d=dr,on=d.on,box=d.b.dataset.box==='1',hit=on&&over(e,box);drop();if(on){skip=performance.now();if(hit)STO3.move(box,+d.b.dataset.i,e.shiftKey);}});
  addEventListener('pointercancel',()=>{if(dr)drop();});
  el.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('.s');if(!b||b.disabled||performance.now()-skip<60)return;STO3.move(b.dataset.box==='1',+b.dataset.i,e.shiftKey);});
  addEventListener('keydown',e=>{const c=e.code;if(el.hidden||(document.activeElement===nm&&c!=='ArrowDown'))return;if(/^(F\d+)$/.test(c)||e.ctrlKey||e.metaKey)return;
    if(c==='Escape'||c==='Tab'||c==='KeyE'||c==='KeyX'){sto3Close();}else if(c==='KeyQ'){if(!$('sto3Put').disabled)Q.put();}else if(c==='KeyT'){if(!$('sto3All').disabled)Q.all();}else if(c==='KeyR'){if(!$('sto3Sort').disabled)Q.sort();}
    else if(sto3Nav(el,e)){}else if(c==='Enter'||c==='Space'){const a=document.activeElement;if(a&&el.contains(a)&&a.click)a.click();}else return;e.preventDefault();e.stopImmediatePropagation();},true);}
}
function sto3Paint(){STO3.paint();}
function sto3Moved(){sto3Paint();updateHud&&updateHud();if(typeof renderHotbar==='function')renderHotbar();v3Tell('store');}
function sto3Open(T){STO3.open=T;STO3.live=false;S.paused=true;$('sto3Name').value=sto3Name(T);STO3.say();STO3.el.hidden=false;sto3Paint();STO3.live=true;STO3.el.querySelector('.p3b').scrollTop=0;
  SFX.thud&&SFX.thud(0,.18);A.tone&&A.tone(210,.22,'triangle',.05,{slide:330});const M=STO3.made.get(T.id);if(M)burst(T.x,T.z-.3,5,'#e8d0a0',.6,.5,1);v3Tell('chest',{k:T.k,id:T.id});}
function sto3Close(){if(!STO3.open)return;STO3.open=null;STO3.el.hidden=true;S.paused=false;SFX.thud&&SFX.thud(0,.22);const a=document.activeElement;if(a&&a.blur)a.blur();}
if(V3.on)v3Part('store');
