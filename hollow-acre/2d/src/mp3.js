/* ================= playing together, the rebuild's own part (?v3=1, decision 211). What the older files do for co-op (net, coop, host, the mp files)
   goes on; what the new game does differently is said here.
   1. The friends' cabins on Homestead Lane are out. Nobody is given one, none is built, and neither are their plots, bins, letters and steps. A world
      made with them goes on without: what stood in a cabin comes into the host's bag, what grew on a plot comes back as seed, who lived where is kept
      (S.world.had) for the rooms of the farmhouse, and until those are there everybody sleeps in the farmhouse, as the rule "Everyone in Grandpa's" had it.
   2. "Make a world for friends" on the title makes one again: the new story has a beginning of its own, and the rules picked before it were lost there. ================= */
const MP3={back:null};
// a cabin's room, by where a thing stands in it (each has forty paces of the map to itself)
const mp3In=p=>{if(p&&/^fcab\d/.test(p.room||''))return true;for(let i=0;i<FH_SPOTS.length;i++){const R=ROOMS['fcab'+i];if(p&&R&&p.x>R.ox-1&&p.x<R.ox+20&&Math.abs(p.z-R.oz-6)<12)return true;}return false;};
// a save, or a farm a host sends: the cabins are taken out of it before anything is built from it
function mp3Out(d){const s=d&&d.S,w=s&&s.world;if(!w||typeof w!=='object'||w.cabins!=='own')return null;const B={furn:0,seed:0};
  w.cabins='shared';w.had={slots:w.slots||{},homes:w.homes||{}};w.slots={};
  const h={};for(const n in w.homes||{})if(w.homes[n]==='cabin')h[n]='cabin';w.homes=h;
  if(Array.isArray(s.furnPlaced)){const L=s.furnPlaced.filter(mp3In);if(L.length){s.furnPlaced=s.furnPlaced.filter(p=>!L.includes(p));s.furnBag=(s.furnBag||[]).concat(L.map(p=>p.k));B.furn+=L.length;}}
  const T=s.v3&&s.v3.store;if(T&&Array.isArray(T.things)){T.bag=T.bag||{};for(const q of T.things.filter(mp3In)){T.bag[q.k]=(T.bag[q.k]||0)+1;B.furn++;s.inv=s.inv||{};s.seeds=s.seeds||{};
      for(const c of q.s||[])if(c&&c.key){const k=c.key.slice(2),n=c.n|0;if(c.key[0]==='S')s.seeds[k]=(s.seeds[k]||0)+n;else if(c.key[0]==='N')T.bag[k]=(T.bag[k]||0)+n;else if(c.key[0]==='P')s.basket=(s.basket||[]).concat(Array(n).fill(k));else if(c.key[0]==='F')s.furnBag=(s.furnBag||[]).concat(Array(n).fill(k));else s.inv[k]=(s.inv[k]||0)+n;}}
    T.things=T.things.filter(q=>!mp3In(q));}
  for(const k in d.land||{})if(/^home\d+$/.test(k)){s.seeds=s.seeds||{};for(const a of d.land[k]||[])if(a&&a[3]&&a[3].type){s.seeds[a[3].type]=(s.seeds[a[3].type]||0)+1;B.seed++;}delete d.land[k];}
  delete s.fhh;if(d.mid&&/^fcab/.test(d.mid.room||''))d.mid=null;return B;}
if(V3.on){
  {const _l=loadGame;loadGame=function(d){let B=null;try{B=mp3Out(d);}catch(e){console.error('mp3',e);}const r=_l.apply(this,arguments);
      if(B){delete S.fhh;S.world.slots=d.S.world.slots;S.world.homes=d.S.world.homes;   // (what is loaded is laid over what is there)
        if(HOST.role!=='guest')setTimeout(()=>toast('The cabins on Homestead Lane are gone. Friends stay with you in the farmhouse.'+(B.furn?' What stood in them is in your bag.':'')+(B.seed?' What grew beside them came back as seed.':''),6),1600);}return r;};}
  fhPlace=async function(){};
  // (asked for by every way in: the rules of a new world, a host's word, a farm sent. A host who hasn't the newest version yet may still say "a cabin each")
  fhPlaceAll=function(){try{mp3Out({S});}catch(e){}};
  {const _b=mpBegin;mpBegin=function(rules){return _b.call(this,Object.assign({},rules,{cabins:'shared'}));};}
  // the title's way in: the story starts, then the world is made by the rules picked for it
  v3On('newgame',()=>{const r=MPW_NEW;if(!r)return;MPW_NEW=null;setTimeout(()=>{mpBegin(r);MPW_HOST.want=true;},0);});
  // (three boxes of rules now, the third across both columns, and none past the frame)
  {const c=document.createElement('style');c.textContent='#mpScr .mrow{box-sizing:border-box;min-width:0}#mpScr .mrow:last-child:nth-child(odd){grid-column:1/-1}';document.head.appendChild(c);}
  // ---- what is said about them
  const say3=[['Everyone in Grandpa’s cabin','Everyone in the farmhouse'],['(cabins, money, together','(money, together'],['Room for three friends: a cabin each, if you chose cabins.','Room for three friends.']];
  const words=b=>{if(!b)return;const W=document.createTreeWalker(b,NodeFilter.SHOW_TEXT);for(let n;(n=W.nextNode());)for(const [a,c] of say3)if(n.nodeValue.includes(a))n.nodeValue=n.nodeValue.replace(a,c);};
  {const _r=renderCoop;renderCoop=function(){const r=_r.apply(this,arguments);try{words($('bagBody'));}catch(e){}return r;};}
  {const e=$('mpScr');if(e)new MutationObserver(()=>{const c=e.querySelector('.mrow [data-k="cabins"]');if(c)c.closest('.mrow').remove();words(e);}).observe(e,{childList:true,subtree:true});}
}
v3Part('mp3');
