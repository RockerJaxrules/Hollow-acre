/* ================= P1g clothes on the player sheet v2 (tools/art2x/CLOTHES2.md), only with ?hd=1. The new wardrobe items, which exist
   only as v2 art (spr/hd/pl2_<layer>[_<group>]_<m|f>, drawn by pl2.js): the crop top, the low-cut top and its cleavage option, the
   mini skirt and the short shorts; and the normal shorts' first pick, redrawn with them. The maker offers them in Tops and Bottoms;
   on the Tops tab a "Low-cut neckline" row toggles the cleavage (the option is its own layer, pl2_top_lowcut_cl). Today's path
   has no art of the new items, so while their v2 sheets load (or wherever a look can't be drawn from v2) the nearest of today's
   pieces stands in for each: the tank top, the skirt, the shorts. Without ?hd=1 none of this runs and the wardrobe and the maker
   are exactly as they were. The shoes, the everyday tops and the bottoms get their first picks here as their v2 art is installed (SHOE_DEF,
   TOP_DEF, BOTTOM_DEF, OUTER_DEF). ================= */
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
  // the skirts hang OVER tall boots (batch 3 round 2): with a bottom tagged overBoots worn, a tall boot keeps its slot's place under
  // it, so the skirt's hem falls over the boot's top. (Their v2 layers, when installed, carry no bared skin a boot's top could lie under)
  const OVERBOOT={skirt:1,pleated:1,longskirt:1};
  for(const r of A)if(r&&r.cat==='bottom'&&OVERBOOT[r.id]&&!(r.flags||[]).includes('overBoots'))r.flags=(r.flags||[]).concat('overBoots');
  // the long one-pieces and coats (batch 4) are tagged overBoots too: their layers carry no bared skin a boot's top could lie under. The
  // order needs nothing more: tallOrder tests only the BOTTOM's tag, so over trousers a tall boot goes right after them (the trousers tuck
  // in) and the coat is drawn over the boot; with a one-piece (no bottom) the boot keeps its place under it. Tested so on a top or outer,
  // the boot would sit under the trousers and show as an ankle shoe below the hem (the batch 4 critic, on the judge sheets)
  const OVERBOOT_LONG={top:{nightgown:1,robe:1,pinafore:1},outer:{trench:1,raincoat:1,longcoat:1}};
  for(const r of A)if(r&&OVERBOOT_LONG[r.cat]&&OVERBOOT_LONG[r.cat][r.id]&&!(r.flags||[]).includes('overBoots'))r.flags=(r.flags||[]).concat('overBoots');
  // the everyday tops' first picks (rollout batch 2: each tested on the night plate against the default skin and hair), only the tops
  // with v2 art installed. Today's tee, long tee, turtleneck, tank and polo had no def (they kept the look's top colour)
  const TOP_DEF={tee:{top:'#3e5230'},longtee:{top:'#eae5da'},turtleneck:{top:'#58585c'},tank:{top:'#222226'},polo:{top:'#24484a'},
    blouse:{top:'#7a4a5a',top2:'#eae5da'},uniform:{top:'#5a6440',top2:'#2a2018',metal:'#b89a4a'},
    sweater:{top:'#9a4434'},western:{top:'#8a4a2a',top2:'#a8865a',metal:'#d8d0c0'},raglan:{top:'#4a1a1e',top2:'#726a60'},
    // the one-pieces (batch 4): the dress a deep wine (its held highlight lines read on it), the robe near-black with gold, the pinafore
    // over a dark blouse (the area of a pale blouse sat on the skin's value at night)
    dress:{top:'#3a1a2a'},nightgown:{top:'#4a5a6a'},robe:{top:'#2e1e26',top2:'#c8a860'},pinafore:{top:'#2a3a5a',top2:'#2a2228'}};
  for(const r of A)if(r&&r.cat==='top'&&TOP_DEF[r.id])r.def=Object.assign({},r.def,TOP_DEF[r.id]);
  // the outers' first picks (batch 4, each tested on the night plate over the default top and trousers), only those with v2 art installed.
  // The wardrobe's pale defaults (the trench's, the raincoat's) fell under the night gap; the puffer a step lighter red clears the hair
  // by value from behind, the peacoat a mid navy (its near-black back sat on the hair's value)
  const OUTER_DEF={jacket:{outer:'#5a2626'},vest:{outer:'#4a3a2a'},overalls:{outer:'#28324e'},barncoat:{outer:'#6a4a2a',outer2:'#2a1e16'},
    puffer:{outer:'#a8442e'},trench:{outer:'#8a7450',outer2:'#5a4830',metal:'#b89a4a'},peacoat:{outer:'#3a4258',metal:'#b89a4a'},raincoat:{outer:'#9a7a24'},
    // batch 4 round 2 (locked): the shawl a deep brick wine with tan stripes (its tassels are its own colour), the long coat a dark brown, the
    // cardigan a moss (round 2's dusty red matched the bomber), the open shirt the off-white limit (#e8eaec was the brightest mass on screen),
    // the apron a step lighter leather with a lit edge
    shawl:{outer:'#5a2a2a',outer2:'#d0c0a0'},longcoat:{outer:'#4a3a30'},cardigan:{outer:'#5e6232'},openshirt:{outer:'#eae5da'},apron:{outer:'#4a3a2e'}};
  for(const r of A)if(r&&r.cat==='outer'&&OUTER_DEF[r.id])r.def=Object.assign({},r.def,OUTER_DEF[r.id]);
  // the bottoms' first picks (rollout batch 3), only those with v2 art installed: the work trousers' knee patches a tan duck (their v2
  // patches are filled with a lit top edge; on today's dark #3a3a28 they read as a dark smudge)
  // the knee, pleated and long skirts are dark (bare legs at night put every mid value on the skin's value)
  const BOTTOM_DEF={worktrousers:{bottom:'#5a5a3a',bottom2:'#8a7a50'},skirt:{bottom:'#2e2228'},pleated:{bottom:'#2a2030'},longskirt:{bottom:'#2e2e3e'}};
  for(const r of A)if(r&&r.cat==='bottom'&&BOTTOM_DEF[r.id])r.def=Object.assign({},r.def,BOTTOM_DEF[r.id]);
  // the socks' first pick, a dark navy (the slot's cream is the pale skin's value by moonlight), only the kinds with v2 sheets installed.
  // The sock items are the wardrobe's own (wardrobe378.js), not the art's
  const SOCK_DEF={ankle:{socks:'#1e2434'},crew:{socks:'#1e2434'},knee:{socks:'#1e2434'}};
  if(typeof WD!=='undefined'&&WD.cats)for(const e of (WD.cats.socks||[]))if(e&&SOCK_DEF[e.id])e.def=Object.assign({},e.def,SOCK_DEF[e.id]);
  // the glasses and accessories (batch 6: the 17 approved, installed with their v2 sheets). The v2 path maps their frame, lens, ear, neck,
  // headacc and gem keys to the look's colours or the slot's default, never to today's fixed colours (WD_FIX), so the legacy pieces get
  // today's colours as their first picks (the coordinator's ruling); the bandana a deep oxblood and the choker a wine velvet with a gold
  // gem, each chosen on the night plate. The art glasses, the flower crown and the cloth mask keep the wardrobe's own defs
  const ACC_DEF={round:{frame:'#403a46',lens:'#c4d4e0'},square:{frame:'#403a46',lens:'#c4d4e0'},shades:{frame:'#221e26',lens:'#141016'},
    earrings:{ear:'#e6be46'},bandana:{neck:'#5e221e'},necklace:{neck:'#c8a84a',gem:'#5ab0c8'},choker:{neck:'#7a2a44',gem:'#e0b84a'},bow:{headacc:'#c83a5a'},
    // batch 6 round 2 (locked): the legacy monocle today's fixed colours; the porcelain a cooler white with deeper lips (the warm cream read as
    // pale skin); the backpack a rust canvas (the olive merged with the green tee). The rest keep the wardrobe's defs
    monocle:{metal:'#d6b052',lens:'#c8d6e2'}};
  if(typeof WD!=='undefined'&&WD.cats)for(const c of ['glasses','neck','ear','headacc'])for(const e of (WD.cats[c]||[]))if(e&&ACC_DEF[e.id])e.def=Object.assign({},e.def,ACC_DEF[e.id]);
  // the art's own accessories (wardrobe_acc378.js) take theirs on the art entries, in the art's slot names, before wdArt registers them
  const ART_ACC_DEF={porcelain:{acc:'#d6dad8',acc2:'#7a2a32'},backpack:{acc:'#7a3a22'}};
  for(const r of A)if(r&&r.cat==='acc'&&ART_ACC_DEF[r.id])r.def=Object.assign({},r.def,ART_ACC_DEF[r.id]);
  if(typeof wdArt==='function')wdArt();
  // the maker: the Top grid leaves the cleavage option out; a neckline row under it toggles it while a low-cut top is worn
  if(typeof WDU_TABS!=='undefined'){const T=WDU_TABS.find(t=>t[0]==='tops');
    if(T){const top=T[2].find(s=>s.pos==='top');if(top&&!top.notag)top.notag='clv';
      if(!T[2].some(s=>s.tag==='lowcut'))T[2].splice(T[2].indexOf(top)+1,0,{pos:'top',tag:'lowcut',t:'Low-cut neckline',cols:[],when:'lowcut'});}}
  // (the neckline row is empty, so not drawn, unless a low-cut top is worn)
  // the order: a list of layers (each L, or {L}) with an overBottom boot moved to right after the bottom, unless the bottom is overBoots
  const flagged=(x,f)=>{const L=x.L||x;return L&&L.e&&(L.e.flags||[]).includes(f);},kind=x=>(x.L||x).kind;
  const tallOrder=out=>{const i=out.findIndex(x=>kind(x)==='shoes'&&flagged(x,'overBottom'));if(i<0)return out;
    let j=-1;out.forEach((x,k)=>{if(kind(x)==='bottom')j=k;});if(j<i||flagged(out[j],'overBoots'))return out;
    const o=out.slice(),[t]=o.splice(i,1);o.splice(j,0,t);return o;};
  // the socks as their own v2 layers (batch 3, the coordinator's ruling). Today a sock is no layer (v:'none'): wardrobe378 recolours
  // the base's ankle, shin and knee bands, which on the v2 base are a few-pixel ankle band and a ragged knee top. Where a sock item's
  // v2 sheet exists (pl2_socks_<id>_<m|f>), the v2 path draws it as a layer at the socks' depth (WD_Z.socks, under the shoes), drawn in
  // the ankle band's keys (which wdMaps2 maps to the socks' colour), and the base keeps its leg bands as skin under it. Without the
  // sheet nothing changes
  const sockOf=w=>{const s=w&&w.it&&w.it.socks&&typeof wdGet==='function'?wdGet(w,'socks'):null;if(!s||typeof pl2D!=='function')return null;
    const d=pl2D(),bd=typeof pl2Body==='function'?pl2Body(w):'m';if(!d||!d.sheets||!d.sheets['pl2_socks_'+s.id+'_'+bd])return null;
    return {e:s,name:'pl_socks_'+s.id,z:(typeof WD_Z!=='undefined'&&WD_Z.socks)||18,kind:'socks',m:{src:'pl2_socks_'+s.id}};};
  const withSock=(out,w,wrap)=>{const L=sockOf(w);if(!L||out.some(x=>(x.L||x).kind==='socks'))return out;const o=out.slice(),e=wrap?{L,id:'socks_'+L.e.id}:L;
    let k=o.findIndex(x=>((x.L||x).z||0)>L.z);if(k<0)k=o.length;o.splice(k,0,e);return o;};
  if(typeof pl2Layers==='function'){const pl=pl2Layers;pl2Layers=function(w){return tallOrder(withSock(pl(w),w,true));};}
  // (batch 7) the pattern tiles locked to the torso on v2. wardrobe378's tile path indexed the 16 px tile from the 1x anchor table, which has no
  // rows for v2 frames: on v2 the tile hung fixed to the FRAME (the default look's plaid stood still while the body bobbed 2 px) and each tile
  // pixel was a 2x2 block. While a v2 compose runs, the composer is given o.tile2: each frame's torso origin in 2x frame pixels (the top-left
  // of the rig's torso, a rigid point, offset to the torso's middle at idle), generated by tools/art2x/clothes2.py torso; the tile is laid at
  // v2's own pixels from it (pl2.js names each quarter's 2x phase and the clip). Today's path never passes o.tile2
  const C2_TORSO=/*TORSO*/{"o":{"f":{"idle":[35,75,35,74,35,74,35,75,39,75,39,74,39,74,39,75,35,75,35,74,35,74,35,75,41,75,41,74,41,74,41,75],"walk":[35,76,35,77,35,75,35,74,35,76,34,77,34,75,34,74,39,76,39,77,39,75,39,74,39,76,39,77,39,75,39,74,35,76,35,77,35,75,35,74,35,76,34,77,34,75,34,74,41,76,41,77,41,75,41,74,41,76,41,77,41,75,41,74],"run":[35,76,35,78,35,75,34,76,34,78,35,75,37,76,37,78,37,75,37,76,37,78,37,75,35,76,35,78,35,75,34,76,34,78,35,75,41,76,41,78,41,75,41,76,41,78,41,75],"reach":[35,76,35,80,35,95,36,100,35,82,35,76,38,76,36,78,26,89,26,92,34,80,38,76,35,76,35,78,35,87,35,90,35,79,35,76,42,76,41,78,46,89,45,92,41,80,41,76],"hurt":[35,72,35,73,35,80,35,77,41,74,41,75,37,81,39,77,35,72,35,74,35,78,35,77,39,74,39,75,41,81,41,77],"sit":[35,83,35,82,35,82,35,83,39,83,39,82,39,82,39,83,35,83,35,82,35,82,35,83,41,83,41,82,41,82,41,83],"spellcast":[35,75,35,76,35,79,35,73,34,76,32,77,39,75,39,76,38,78,39,74,38,76,36,76,35,75,35,76,35,78,35,73,35,75,34,76,41,75,41,76,41,78,41,74,41,76,42,76],"axe":[35,76,35,77,35,72,35,74,35,76,35,82,35,83,35,77,39,76,40,77,41,74,40,74,37,76,40,77,40,78,38,77,35,76,35,74,35,72,35,72,35,77,35,80,35,81,35,77,41,76,40,77,38,74,40,74,43,76,36,77,36,78,42,77],"can":[35,75,33,76,33,77,33,76,35,75,39,75,36,75,36,76,36,75,39,75,35,75,35,75,35,76,35,75,35,75,41,75,41,75,41,76,41,75,41,75],"strike":[35,76,33,73,34,75,35,77,34,80,35,80,39,76,40,74,39,75,37,76,37,77,36,78,35,76,35,73,36,75,33,76,33,77,33,78,41,76,40,74,41,75,42,76,41,77,41,78],"pick":[35,76,35,77,35,72,35,74,35,76,35,82,35,83,35,77,39,76,40,77,41,74,40,74,37,76,40,77,40,78,38,77,35,76,35,74,35,72,35,72,35,77,35,82,35,81,35,77,41,76,40,77,38,74,40,74,43,76,36,77,36,78,42,77],"hoe":[35,76,35,77,35,72,35,73,35,76,35,83,35,81,39,76,40,77,40,74,39,74,37,76,37,81,40,79,36,76,35,77,31,70,35,72,35,76,36,86,36,78,41,76,40,77,39,74,40,74,43,76,38,81,35,79],"rod":[35,75,35,76,33,74,32,73,36,77,34,77,36,76,35,76,35,75,39,75,40,76,40,75,41,74,36,76,39,77,38,76,42,76,42,75,35,75,35,76,35,73,35,73,34,76,32,77,34,76,35,77,35,75,41,75,40,76,40,75,38,74,43,76,39,77,41,76,38,76,38,75]},"m":{"idle":[32,75,32,74,32,74,32,75,41,75,41,74,41,74,41,75,32,75,32,74,32,74,32,75,40,75,40,74,40,74,40,75],"walk":[32,76,33,77,33,75,33,74,32,76,31,77,31,75,31,74,41,76,41,77,41,75,41,74,41,76,41,77,41,75,41,74,32,76,33,77,33,75,33,74,32,76,31,77,31,75,31,74,40,76,40,77,40,75,40,74,40,76,40,77,40,75,40,74],"run":[33,76,33,78,32,75,31,76,31,78,32,75,38,76,38,78,38,75,38,76,38,78,38,75,33,76,33,78,32,75,31,76,31,78,32,75,41,76,41,78,41,75,41,76,41,78,41,75],"reach":[32,76,32,80,32,95,33,100,32,82,32,76,40,76,37,78,26,88,25,91,34,80,40,76,32,76,32,78,32,87,32,90,32,79,32,76,41,76,41,78,46,88,45,91,41,80,41,76],"hurt":[32,72,32,73,32,80,32,77,43,74,43,75,39,81,41,77,32,72,32,74,32,78,32,77,38,74,38,75,41,81,40,77],"sit":[32,83,32,82,32,82,32,83,41,83,41,82,41,82,41,83,32,83,32,82,32,82,32,83,40,83,40,82,40,82,40,83],"spellcast":[32,75,32,76,32,79,32,73,31,76,29,77,41,75,41,76,39,78,41,74,39,76,38,76,32,75,32,76,32,78,32,73,33,75,34,76,40,75,40,76,41,78,40,74,41,76,42,76],"axe":[32,76,32,77,32,72,32,74,32,76,32,82,32,83,32,77,41,76,42,77,42,73,42,74,39,76,41,77,41,78,39,77,32,76,32,74,32,72,32,72,32,77,32,80,32,81,32,77,40,76,39,77,37,73,39,74,42,76,36,77,36,78,41,77],"can":[32,75,30,76,30,77,30,76,32,75,41,75,37,75,37,76,37,75,41,75,32,75,34,75,34,76,34,75,32,75,40,75,41,75,41,76,41,75,40,75],"strike":[32,76,30,73,31,75,34,77,34,80,33,80,41,76,42,74,41,75,38,76,38,77,38,78,32,76,34,73,33,75,30,76,30,77,30,78,40,76,39,74,40,75,42,76,41,77,41,78],"pick":[32,76,32,77,32,72,32,74,32,76,32,82,32,83,32,77,41,76,42,77,42,73,42,74,39,76,41,77,41,78,39,77,32,76,32,74,32,72,32,72,32,77,32,82,32,81,32,77,40,76,39,77,37,73,39,74,42,76,36,77,36,78,41,77],"hoe":[32,76,32,77,32,72,32,73,32,76,32,83,32,81,41,76,42,77,42,74,41,74,39,76,38,80,41,79,35,76,32,77,28,70,32,72,32,76,36,86,34,78,40,76,39,77,39,74,39,74,42,76,38,80,35,79],"rod":[32,75,32,76,30,74,29,73,33,77,34,77,33,76,32,76,32,75,41,75,42,76,42,75,42,73,37,76,40,77,40,76,44,76,44,75,32,75,32,76,34,73,35,73,31,76,29,77,31,76,32,77,32,75,40,75,39,76,39,75,37,73,43,76,39,77,41,76,37,76,37,75]}},"ox":{"f":{"S":13,"W":8,"N":13,"E":8},"m":{"S":16,"W":8,"N":16,"E":8}}}/*/TORSO*/;
  const torsoAt=(bd,clip,dir,col)=>{const T=C2_TORSO&&C2_TORSO.o[bd],v=T&&T[clip],d=typeof pl2D==='function'?pl2D():null,C=d&&d.clips[clip],k=d?d.facings.indexOf(dir):-1;
    if(!v||!C||k<0||col>=C.n)return null;const i=(k*C.n+col)*2;return v[i+1]===undefined?null:[v[i]+((C2_TORSO.ox[bd]||{})[dir]||0),v[i+1]];};
  window.c2TorsoAt=torsoAt;   // (test_tile2)
  // (the fix, batch 3 round 2) the v2 composer (pl2Compose) draws through wardrobe378's wdComposeRows, which walks wdLayers' order
  // (each item's z), not pl2Layers': reordering pl2Layers alone left tall boots UNDER the bottoms in the game. So while a v2 compose
  // runs (wdComposeRows with o.v2), wdLayers gives the same order. Today's path (no o.v2) keeps its order
  let v2c=0;
  if(typeof wdComposeRows==='function'&&typeof wdLayers==='function'){const wc=wdComposeRows,wl=wdLayers;
    wdComposeRows=function(w,tool,r0,r1,out,fo,o){if(!(o&&o.v2))return wc.apply(this,arguments);v2c++;
      if(o.clip&&o.q&&!o.tile2){const bd=typeof pl2Body==='function'?pl2Body(w):'m';o=Object.assign({},o,{tile2:(row,col)=>torsoAt(bd,o.clip,WD_ROWDIR[row],col)});}
      try{return wc.call(this,w,tool,r0,r1,out,fo,o);}finally{v2c--;}};
    wdLayers=function(w,tool){const out=wl(w,tool);return v2c?tallOrder(withSock(out,w,false)):out;};
    window.c2V2Order=w=>{v2c++;try{return wdLayers(w,'').map(L=>L.kind);}finally{v2c--;}};}   // (test_pl2: the order a v2 compose uses)
  // (the socks) while a v2 compose draws a sock layer, every other layer is mapped as if no sock were worn: the base's leg bands stay
  // skin under the sock (the sock layer's own map keeps them, so its ankle keys take the socks' colour)
  if(typeof wdMaps2==='function'){const wm=wdMaps2;wdMaps2=function(w,L){if(!v2c||!L||L.kind==='socks'||!sockOf(w))return wm(w,L);
    const w2=Object.assign({},w,{it:Object.assign({},w.it)});delete w2.it.socks;return wm(w2,L);};
    window.c2SockOf=w=>{const L=sockOf(w);return L?L.name:null;};window.c2V2Map=(w,L)=>{v2c++;try{return wdMaps2(w,L);}finally{v2c--;}};}   // (test_pl2)
  if(typeof wduItems==='function'){const wi=wduItems;wduItems=sec=>{if(sec&&sec.when==='lowcut'){const t=S.look&&S.look.w&&S.look.w.it.top;if(t!=='lowcut'&&t!=='lowcut_cl')return [];}return wi(sec);};}
})();
