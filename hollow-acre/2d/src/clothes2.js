/* ================= P1g clothes on the player sheet v2 (tools/art2x/CLOTHES2.md), only with ?hd=1. The new wardrobe items, which exist
   only as v2 art (spr/hd/pl2_<layer>[_<group>]_<m|f>, drawn by pl2.js): the crop top, the low-cut top and its cleavage option, the
   mini skirt and the short shorts; and the normal shorts' first pick, redrawn with them. The maker offers them in Tops and Bottoms;
   on the Tops tab a "Low-cut neckline" row toggles the cleavage (the option is its own layer, pl2_top_lowcut_cl). Today's path
   has no art of the new items, so while their v2 sheets load (or wherever a look can't be drawn from v2) the nearest of today's
   pieces stands in for each: the tank top, the skirt, the shorts. Without ?hd=1 none of this runs and the wardrobe and the maker
   are exactly as they were. The shoes, the everyday tops and the bottoms get their first picks here as their v2 art is installed (SHOE_DEF,
   TOP_DEF, BOTTOM_DEF). ================= */
(function(){if(typeof HD==='undefined'||!HD.on||typeof wdAdd!=='function')return;
  // today's stand-ins: every sheet of the stand-in (each body, each tool) under the new layer's name
  const STAND={pl_top_crop:'pl_top_tank',pl_top_lowcut:'pl_top_tank',pl_top_lowcut_cl:'pl_top_tank',pl_bottom_miniskirt:'pl_bottom_skirt',pl_bottom_shortshorts:'pl_bottom_shorts'};
  for(const n in STAND){const s=STAND[n];for(const k of Object.keys(SPR))if((k===s||k.startsWith(s+'_'))&&!SPR[n+k.slice(s.length)])SPR[n+k.slice(s.length)]=SPR[k];}
  // the items, first picks as judged (CLOTHES2.md: each chosen on the night plate). The cleavage option is tagged 'clv', so the Top
  // grid shows the plain low-cut top only; both show in the neckline row
  const A=window.WARDROBE_ART=(window.WARDROBE_ART||[]);
  A.push({id:'crop',cat:'top',label:'Crop top',slots:['top'],v:'body',tags:['summer'],def:{top:'#3c5a36'}},
    {id:'lowcut',cat:'top',label:'Low-cut top',slots:['top'],v:'body',tags:['summer','lowcut'],def:{top:'#6e2434'}},
    {id:'lowcut_cl',cat:'top',label:'Low-cut cleavage',slots:['top'],v:'body',tags:['summer','lowcut','clv'],def:{top:'#6e2434'}},
    {id:'miniskirt',cat:'bottom',label:'Mini skirt',slots:['bottom'],v:'body',tags:['skirt','summer'],def:{bottom:'#3e1c34'}},
    {id:'shortshorts',cat:'bottom',label:'Short shorts',slots:['bottom'],v:'body',tags:['summer'],def:{bottom:'#363c22'}});
  // the normal shorts' first pick: their v2 art is drawn in one colour (its old two-tone default fell under the night plate's gap)
  for(const r of A)if(r&&r.id==='shorts'&&r.cat==='bottom')r.def=Object.assign({},r.def,{bottom:'#30364a'});
  // the shoes' first picks (rollout batch 1, each tested on the night plate against bare legs): only the kinds with v2 art installed
  const SHOE_DEF={shoes:{shoes:'#2e1e14'},sneakers:{shoes:'#3a1e24',shoes2:'#a89c80'},wellies:{shoes:'#1c3022',shoes2:'#a8b8a8'},ridingboots:{shoes:'#30241e',shoes2:'#56442f'}};
  for(const r of A)if(r&&r.cat==='shoes'&&SHOE_DEF[r.id])r.def=Object.assign({},r.def,SHOE_DEF[r.id]);
  // the welly's rubber sheen is drawn in the second colour (its v2 art), so the maker offers that slot on wellies (only with ?hd=1)
  for(const r of A)if(r&&r.cat==='shoes'&&r.id==='wellies'&&!(r.slots||[]).includes('shoes2'))r.slots=(r.slots||[]).concat('shoes2');
  // tall boots over the bottoms (CLOTHES2.md, shoes round 2; the coordinator's ruling): per item, tagged overBottom. On the player
  // sheet v2 such a boot is composed right after the bottom (trousers tuck into it, and a shorts' bared skin never paints over its
  // top), still under the top, a one-piece and the outerwear. Low shoes and sneakers stay under the bottoms. Today's path (wdLayers)
  // keeps its order
  const TALL={wellies:1,ridingboots:1};
  for(const r of A)if(r&&r.cat==='shoes'&&TALL[r.id]&&!(r.flags||[]).includes('overBottom'))r.flags=(r.flags||[]).concat('overBottom');
  // the everyday tops' first picks (rollout batch 2: each tested on the night plate against the default skin and hair), only the tops
  // with v2 art installed. Today's tee, long tee, turtleneck, tank and polo had no def (they kept the look's top colour)
  const TOP_DEF={tee:{top:'#3e5230'},longtee:{top:'#eae5da'},turtleneck:{top:'#58585c'},tank:{top:'#222226'},polo:{top:'#24484a'},
    blouse:{top:'#7a4a5a',top2:'#eae5da'},uniform:{top:'#5a6440',top2:'#2a2018',metal:'#b89a4a'},
    sweater:{top:'#9a4434'},western:{top:'#8a4a2a',top2:'#a8865a',metal:'#d8d0c0'},raglan:{top:'#4a1a1e',top2:'#726a60'}};
  for(const r of A)if(r&&r.cat==='top'&&TOP_DEF[r.id])r.def=Object.assign({},r.def,TOP_DEF[r.id]);
  // the bottoms' first picks (rollout batch 3), only those with v2 art installed: the work trousers' knee patches a tan duck (their v2
  // patches are filled with a lit top edge; on today's dark #3a3a28 they read as a dark smudge)
  const BOTTOM_DEF={worktrousers:{bottom:'#5a5a3a',bottom2:'#8a7a50'}};
  for(const r of A)if(r&&r.cat==='bottom'&&BOTTOM_DEF[r.id])r.def=Object.assign({},r.def,BOTTOM_DEF[r.id]);
  if(typeof wdArt==='function')wdArt();
  // the maker: the Top grid leaves the cleavage option out; a neckline row under it toggles it while a low-cut top is worn
  if(typeof WDU_TABS!=='undefined'){const T=WDU_TABS.find(t=>t[0]==='tops');
    if(T){const top=T[2].find(s=>s.pos==='top');if(top&&!top.notag)top.notag='clv';
      if(!T[2].some(s=>s.tag==='lowcut'))T[2].splice(T[2].indexOf(top)+1,0,{pos:'top',tag:'lowcut',t:'Low-cut neckline',cols:[],when:'lowcut'});}}
  // (the neckline row is empty, so not drawn, unless a low-cut top is worn)
  if(typeof pl2Layers==='function'){const pl=pl2Layers;pl2Layers=function(w){const out=pl(w);
    const i=out.findIndex(x=>x.L&&x.L.kind==='shoes'&&x.L.e&&(x.L.e.flags||[]).includes('overBottom'));if(i<0)return out;
    let j=-1;out.forEach((x,k)=>{if(x.L&&x.L.kind==='bottom')j=k;});if(j<i)return out;
    const [t]=out.splice(i,1);out.splice(j,0,t);return out;};}
  if(typeof wduItems==='function'){const wi=wduItems;wduItems=sec=>{if(sec&&sec.when==='lowcut'){const t=S.look&&S.look.w&&S.look.w.it.top;if(t!=='lowcut'&&t!=='lowcut_cl')return [];}return wi(sec);};}
})();
