/* ================= only what is drawn can be worn, behind ?v3=1&sh=1 (the owner's decisions 102 and 136). One piece without a new sheet used to turn the
   whole figure into the old one (sh1.js, the complete-row rule). Now:
   sh1Miss(body,slot,id)  what a piece still lacks on that body: 'standing', 'walk', 'run', 'act', 'hoe', 'can', 'pick', 'axe', 'rod', each with its facings
   sh1Has(body,slot,id)   it lacks nothing. slot is the wardrobe's, or 'pat:top' and so on for a pattern
   It is sh1.js's own question (shPlan) put to the body's starting look with that one piece changed, and the rows that count are those the starting look has. So there is
   no list to keep: when a sheet comes into spr/sh/index.json, its piece comes alive.
   In the maker and the wardrobe a piece that isn't drawn stays, grey, with "Not drawn yet", and can't be picked; "Random" leaves it out.
   A look that already wears one (an old save, a saved outfit, the other body) is drawn with the body's starting piece in its place, in the look's own colour
   (sh1Drawn). The look itself, and so the save, is never changed.
   Makeup and marks have no sheet of their own, they are painted on the face. D3_BLANK names the ones that leave not one pixel on the new face yet: they are grey as
   well. When a mark of its own comes for the new face (SH.face) its piece comes alive; tools/v3/test_drawn.js checks that every one offered shows. ================= */
const D3_BLANK=/^(shadow|blush|mole|scar|tattoo|socks|hand|wrist):|^brows:none$|^paint:(grin|tears|mask|half)$/;
const D3={ver:-1,has:new Map(),look:new Map(),raw:0,rnd:false,at:'',words:'Not drawn yet'};
let sh1Has=()=>true,sh1Miss=()=>[],sh1Rows=()=>[],sh1Drawn=w=>w;
if(V3.on&&typeof SH!=='undefined'&&SH.on&&SH.base&&SH.base.wdLayers){
const D3_ROWS=[['walk',0],['run',4],['standing',8],['act',16]],D3_DIR=['N','W','S','E'],D3_NAKED={top:'shirt',hair:'short'};   // (what wdGet draws when a look names no top or no hair)
D3.fresh=()=>{if(D3.ver!==SH.ver){D3.ver=SH.ver;D3.has.clear();D3.look.clear();}return SH.idx;};
D3.plan=w=>{D3.raw++;try{return shPlan(w);}finally{D3.raw--;}};
D3.start=bd=>{const s=shSampleLook(bd);if(s){s.body=bd;s.pat=s.pat||{};s.c=s.c||{};}return s;};
// the rows that count on a body: every one its starting look draws whole
sh1Rows=function(bd){D3.fresh();const k='rows|'+bd;let R=D3.has.get(k);if(R)return R;R=[];const s=D3.start(bd),P=s&&D3.plan(s);
  if(P){for(const [n,r0] of D3_ROWS)for(let i=0;i<4;i++)if(P.per[''][r0+i])R.push([n,'',r0+i,D3_DIR[i]]);for(const t of SH_TOOLS)if(t)for(let i=0;i<4;i++)if(P.per[t][12+i])R.push([t.slice(1),t,12+i,D3_DIR[i]]);}
  D3.has.set(k,R);return R;};
sh1Miss=function(bd,pos,id){if(!D3.fresh()||!id)return [];const k=bd+'|'+pos+'|'+id;let m=D3.has.get(k);if(m)return m;m=[];const s=D3.start(bd),R=sh1Rows(bd);
  if(D3_BLANK.test(pos+':'+id)&&!(SH.face&&SH.face[pos+':'+id])){m.push('face');D3.has.set(k,m);return m;}
  if(s&&R.length){if(pos.startsWith('pat:'))s.pat[pos.slice(4)]=id;else s.it[pos]=id;const P=D3.plan(s);for(const [n,t,r,d] of R)if(!(P&&P.per[t]&&P.per[t][r]))m.push(n+' '+d);}
  D3.has.set(k,m);return m;};
sh1Has=function(bd,pos,id){return !sh1Miss(bd,pos,id).length;};
// a look as it is drawn: the same one if all of it is, else a copy
sh1Drawn=function(w){if(!w||!w.it||D3.raw||!D3.fresh())return w;const bd=wdBodyOf(w)||'m',k=bd+JSON.stringify([w.it,w.pat]);let F=D3.look.get(k);
  if(F===undefined){F=null;const s=D3.start(bd),it=Object.assign({},w.it),pat={};let ch=!s?0:1,n=0;
    if(s){for(const p in D3_NAKED)if(!it[p])it[p]=D3_NAKED[p];
      const one=wdItem('top',it.top),whole=!!(one&&(one.flags.includes('onepiece')||one.flags.includes('legacyBody')));
      for(const p of Object.keys(it))if(it[p]&&!sh1Has(bd,p,it[p])){n++;if(s.it[p])it[p]=s.it[p];else delete it[p];if(p==='top'&&whole)for(const q of ['bottom','shoes'])if(!it[q]&&s.it[q])it[q]=s.it[q];}
      for(const g in w.pat||{})if(w.pat[g]){if(sh1Has(bd,'pat:'+g,w.pat[g]))pat[g]=w.pat[g];else n++;}}
    if(ch&&n)F={it,pat,bd};if(D3.look.size>300)D3.look.clear();D3.look.set(k,F);}
  return F?Object.assign({},w,{it:Object.assign({},F.it),pat:Object.assign({},F.pat),body:F.bd}):w;};
// every figure of the player's kind is put together from these two (yours, a friend's, the maker's, a saved outfit's)
{const _l=SH.base.wdLayers;SH.base.wdLayers=function(w,tool){return _l.call(this,sh1Drawn(w),tool);};const _p=shPlan;shPlan=function(w){return _p.call(this,sh1Drawn(w));};}
// ---- the maker and the wardrobe
if(typeof wduRender==='function'&&typeof WDU!=='undefined'){
  const bd=()=>wdBodyOf(S.look.w)||'m',slot=b=>b.dataset.pat?'pat:'+b.dataset.pat:b.dataset.pos;
  const grey=()=>{const P=$('wdPanel');if(!P||!SH.idx)return;for(const G of P.querySelectorAll('.wdG')){const L=[...G.querySelectorAll('.wdi')],off=L.filter(b=>b.dataset.id&&!sh1Has(bd(),slot(b),b.dataset.id));if(!off.length)continue;
      for(const b of off){b.classList.add('nd');b.disabled=true;b.title=D3.words;const t=b.querySelector('.wdT');if(t)t.innerHTML=`<i>${D3.words}</i>`;G.appendChild(b);}   // (what can be worn comes first)
      const n=G.parentElement.querySelector('.wdN'),all=L.filter(b=>b.dataset.id).length;if(n)n.textContent=`${all-off.length} of ${all} drawn`;}};
  {const _r=wduRender;wduRender=function(){const r=_r.apply(this,arguments);D3.at=SH.ver+'|'+S.look.body;try{grey();}catch(e){console.error&&console.error('drawn',e);}return r;};}
  {const _v=wduPreview;wduPreview=function(){if(WDU.on&&D3.at!==SH.ver+'|'+S.look.body)wduRender(true);return _v.apply(this,arguments);};}   // (the sheets' list has come, or the other body)
  {const _s=wduSet;wduSet=function(pos,id){if(id&&!sh1Has(bd(),pos,id))return;return _s.apply(this,arguments);};const _p=wduSetPat;wduSetPat=function(g,id){if(id&&!sh1Has(bd(),'pat:'+g,id))return;return _p.apply(this,arguments);};}
  {const _r=wduRandom,_u=wduPush;wduPush=function(){if(D3.rnd){const w=S.look.w;for(const g in w.pat)if(w.pat[g]&&!sh1Has(bd(),'pat:'+g,w.pat[g]))delete w.pat[g];}return _u.apply(this,arguments);};
    wduRandom=function(){const C=WD.cats,own={},b=bd();if(!SH.idx)return _r.apply(this,arguments);for(const p in C)if(Array.isArray(C[p])){own[p]=C[p];C[p]=C[p].filter(e=>sh1Has(b,p,e.id));}D3.rnd=true;
      const w=S.look.w;for(const p in own)if(own[p].length&&!C[p].length&&w.it[p]&&/^(top|bottom|shoes|hair)$/.test(p)){const s=D3.start(b);if(s&&s.it[p])w.it[p]=s.it[p];}
      try{return _r.apply(this,arguments);}finally{D3.rnd=false;for(const p in own)C[p]=own[p];}};}
  const c=document.createElement('style');c.textContent=`.wdr .wdi.nd,.wdr .wdi.nd:hover{background:#2b2722;color:#a39a8c;box-shadow:inset 0 0 0 1px #4a443c;cursor:not-allowed;opacity:1;filter:none}
.wdr .wdi.nd.on{box-shadow:inset 0 0 0 2px #8a7f6e}.wdr .wdi.nd .wdT{display:flex;align-items:center;justify-content:center;background:none}.wdr .wdi.nd .wdT i{font-style:normal;font-size:12px;line-height:1.25;text-align:center;color:#a39a8c;max-width:72px}`;document.head.appendChild(c);
}
}
v3Part('drawn');
