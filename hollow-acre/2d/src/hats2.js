/* ================= P1h hats on the player sheet v2 (tools/art2x/HATS2.md), only with ?hd=1. A hat whose v2 sheets are installed
   (spr/hd/pl2_hat_<id>[_<group>]_<m|f>, drawn by tools/art2x/hats2.py) is drawn from them by pl2.js like any other layer. Here:
   - while a v2 compose runs, such a hat drops today's flag hatTop: with it the composer cuts the hair by the hat's top row and would
     paint the v2 sheet's own cut (#ff00ff) as colour; without it the composer reads that cut. A v2 straw's felt is drawn in the hat
     colour's keys (today's straw art is drawn in the band's, so the composer maps it from hat2): it gets bk.hatColor 'hat' (the straw
     installed with the lock, Dec 12);
   - the first picks of the hats with v2 art installed (HAT_DEF), each chosen on the night plate; today's beret is drawn with a band
     in the second colour and the knits (the beanie, the watch cap, the slouch beanie) with a folded cuff in it, so they offer that slot
     (only with ?hd=1);
   - the caps (batch 2: the cap, the trucker cap, the cap worn backward, the peaked cap, the flat cap) offer a second colour where their
     items have none (the sporty caps' piping, the flat cap's lining); facing S the cap's and the trucker's bills lay a see-through row of
     shade on the brow, which the composer blends over whatever is beneath (wdComposeRows: "a brim's soft shadow");
   - the bucket hat (today's, one colour) offers a second colour for its brim's binding (only with ?hd=1);
   - the sack hood, the balaclava and the hood cover the head: their sheets cut every px of the cell they do not draw, so no hair and no beard shows;
   - a low hat (the cowboy's, the straw's, the beret's, the chef's hat's, the beanie's, the watch cap's, the slouch beanie's, the fur hat's, the caps', the newsboy's, the fedora's, the bowler's, the tricorn's, the bucket's, the boater's, the alpine hat's, the hard hat's, the sack hood's, the balaclava's, the miner's helmet's, the hood's, the earmuffs', the deerstalker's) carries the axe, the pick and the hoe IN FRONT of it at their wind-ups facing N (HATS2.md),
     painted from the shared tool sheet with its iron in TOOL_PAL's keys. On those groups the composer regrades them to the tool's grade
     (as pl2Tool does with the tool's own sheet), and the composed group sheet is kept per grade.
   Without ?hd=1 none of this runs, and today's hats and the maker are exactly as they were. ================= */
(function(){if(typeof HD==='undefined'||!HD.on||typeof wdAdd!=='function')return;
  // the first picks (only the hats with v2 art installed); the witch's buckle keeps the look's metal (her hat offers no metal slot)
  // (batch 1, Dec 12: the beret and the chef's hat locked; the chef's hat is an art hat, its entry already in WD.cats via wdArt; then the beanie,
  // the watch cap and the slouch beanie, their folded cuffs in the second colour: the watch cap and the slouch are art hats too; then the fur hat,
  // an art hat whose roll is drawn in the second colour)
  const HAT_DEF={cowboy:{hat:'#3a2416',hat2:'#d8ccb0'},witch:{hat:'#2a2236',hat2:'#7a4a98'},top:{hat:'#1c1a20',hat2:'#a83030'},straw:{hat:'#e8cc76',hat2:'#7a3a2a'},
    beret:{hat:'#2a2a3a',hat2:'#e8e2d4'},toque:{hat:'#cfc8b8'},beanie:{hat:'#381418',hat2:'#9a5a58'},watchcap:{hat:'#1c2638',hat2:'#5a7088'},slouch:{hat:'#2c2440',hat2:'#5e4a82'},furhat:{hat:'#363230',hat2:'#7a6e60'},
    cap:{hat:'#4a1c1c',hat2:'#d8d0c0'},trucker:{hat:'#1c2636',hat2:'#d8d0c0',metal:'#9a9aa2'},backcap:{hat:'#22382a',hat2:'#d8d0c0',metal:'#9a9aa2'},peaked:{hat:'#2e3448',hat2:'#1e1c22',metal:'#c8a040'},flatcap:{hat:'#3a3e38',hat2:'#9a8e78'},
    newsboy:{hat:'#3a3838',hat2:'#9a8e78'},fedora:{hat:'#342e2a',hat2:'#8a7a62'},bowler:{hat:'#1e1c22',hat2:'#6a6070'},tricorn:{hat:'#1e1c22',metal:'#c8a040'},
    bucket:{hat:'#7a7458',hat2:'#c8bc9c'},boater:{hat:'#c8a860',hat2:'#2a2a3a'},alpine:{hat:'#2c3824',hat2:'#9a4430'},
    hardhat:{hat:'#b8902c'},sackhood:{hat:'#a08a60',hat2:'#5a4028'},balaclava:{hat:'#2a2a2e'},
    minerhat:{hat:'#3e4a3a',hat2:'#2a2a2e',metal:'#8a8a90'},hood:{hat:'#4a4458'},earmuffs:{hat:'#d0a8a0',hat2:'#4a3a40'},deerstalker:{hat:'#9a8a68',hat2:'#5a4a38'}};
  // (the deerstalker locked, Dec 12, the last of the 29: an art hat, a khaki tweed with its ear flaps tied up in a brown bow; with it every hat the
  // maker offers has v2 art)
  // (batch 4 round 3 locked, Dec 12: the miner's helmet, the hood and the earmuffs, art hats; the hood covers the head as the sack hood does; the
  // earmuffs carry no cut at all (no #ff00ff in their sheets: the band and the muffs lie over the hair), their first pick a dusty rose fluff)
  // (batch 4, Dec 12: the hard hat, the sack hood and the balaclava, art hats; the two coverings' sheets cut the whole cell (#ff00ff) but the
  // covering, so the composer hides every hair and beard px under them; their items carry hairCut, no hatTop)
  // (batch 3 locked, Dec 12: the bucket hat is today's, its brim's binding drawn in the second colour; the boater and the alpine hat are art hats)
  // (Dec 12: the newsboy cap, the fedora, the bowler and the tricorn; all four art hats; the newsboy's item offers no second colour, its lining is drawn in it)
  // (batch 2, Dec 12: the caps; the trucker, the backward cap and the peaked cap are art hats whose items offer the metal slot: their snaps, buckle,
  // badge and buttons; the cap and the flat cap are today's, hatTop dropped in a v2 compose as the others)
  const SLOT2={beret:1,beanie:1,watchcap:1,slouch:1,furhat:1,cap:1,backcap:1,flatcap:1,newsboy:1,bucket:1};   // the hats whose v2 art adds a second colour their items do not offer (the beret's band, the knits' cuffs, the caps' piping and lining, the bucket's binding)
  if(typeof WD!=='undefined'&&WD.cats)for(const e of (WD.cats.hat||[])){if(!e)continue;if(HAT_DEF[e.id])e.def=Object.assign({},e.def,HAT_DEF[e.id]);
    if(SLOT2[e.id]&&!(e.slots||[]).includes('hat2'))e.slots=(e.slots||[]).concat('hat2');}
  const LOW={cowboy:1,straw:1,beret:1,toque:1,beanie:1,watchcap:1,slouch:1,furhat:1,cap:1,trucker:1,backcap:1,peaked:1,flatcap:1,newsboy:1,fedora:1,bowler:1,tricorn:1,bucket:1,boater:1,alpine:1,hardhat:1,sackhood:1,balaclava:1,minerhat:1,hood:1,earmuffs:1,deerstalker:1},TOOLG={axe:1,pick:1,hoe:1};
  const v2Of=(e,bd)=>{if(!e||typeof pl2D!=='function')return false;const d=pl2D();return !!(d&&d.sheets&&d.sheets['pl2_hat_'+e.id+'_'+bd]);};
  // ---- the v2 compose: the hat's own cut, and the straw's keys
  let h2c=0;const E2=new WeakMap();
  const e2Of=e=>{let x=E2.get(e);if(!x){x=Object.assign({},e,{flags:(e.flags||[]).filter(f=>f!=='hatTop')},e.id==='straw'?{bk:Object.assign({},e.bk,{hatColor:'hat'})}:{});E2.set(e,x);}return x;};
  if(typeof wdComposeRows==='function'&&typeof wdLayers==='function'){const wc=wdComposeRows,wl=wdLayers;
    wdComposeRows=function(w,tool,r0,r1,out,fo,o){if(!(o&&o.v2))return wc.apply(this,arguments);h2c++;try{return wc.apply(this,arguments);}finally{h2c--;}};
    wdLayers=function(w,tool){const out=wl.apply(this,arguments);if(!h2c)return out;const bd=(typeof wdBodyOf==='function'&&wdBodyOf(w))||'m';
      return out.map(L=>L&&L.kind==='hat'&&L.e&&v2Of(L.e,bd)?Object.assign({},L,{e:e2Of(L.e)}):L);};}
  // ---- a low hat's painted tool: the iron keys regraded on the axe, pick and hoe groups, the composed sheet kept per grade
  const lowTool=(w,g)=>{if(!TOOLG[g]||!w||!w.it||typeof wdGet!=='function'||typeof pl2Body!=='function')return null;const e=wdGet(w,'hat');return e&&LOW[e.id]&&v2Of(e,pl2Body(w))?g:null;};
  const metalOf=gr=>{const M=(typeof METAL_V2!=='undefined'&&METAL_V2[gr])||Object.assign({},(typeof METAL!=='undefined'&&METAL[gr])||{},(typeof METAL2!=='undefined'&&METAL2[gr])||{});return M.s?[M.s,M.b,M.m,M.l,M.e]:null;};
  if(typeof pl2Get==='function'&&typeof pl2Grade==='function'){const pg=pl2Get;
    pl2Get=function(who,w,g,fresh){const k=lowTool(w,g);if(!k)return pg.apply(this,arguments);const gr=pl2Grade(k);
      return pg.call(this,who+'|h2'+gr,Object.assign({},w,{h2g:gr,body:wdBodyOf(w)}),g,fresh);};}   // (the key 'who|h2<grade>|group'; the look's copy carries the grade to the compose, and the body: S.look.body is read only off S.look.w itself, so a copy without it composed the male body, B3)
  if(typeof wdMaps2==='function'&&typeof TOOL_PAL!=='undefined'){const wm=wdMaps2,RG=new WeakMap();
    wdMaps2=function(w,L){const r=wm.apply(this,arguments),gr=w&&w.h2g;if(!gr||!r||!L||L.kind!=='hat')return r;
      let by=RG.get(r);if(!by){by={};RG.set(r,by);}if(by[gr])return by[gr];const to=metalOf(gr);if(!to)return r;
      const M=new Map(r.M);['s','b','m','l','e'].forEach((k,i)=>M.set(wdKey(TOOL_PAL[k]),to[i]));return by[gr]={M,D:r.D};};}
  window.__h2={v2Of:(id,bd)=>v2Of({id},bd||'m'),low:(w,g)=>lowTool(w,g),metal:metalOf};   // (test_hats2.js)
})();
