/* Today's 14 one-piece outfits (src/custom.js LOOK_OPTS.outfit) on the player sheet v2 (CLOTHES2.md batch 8), with ?hd=1 and the real v2 sheets.
   An old save carries only `outfit` (and its colours and pattern). wardrobe378's wdMigrate and wdSplit turn it into its v2 parts through
   WARDROBE_OUTFIT_MAP (wardrobe_body378.js): a top, a bottom, an outer, a one-piece, shoes. For every outfit, from an old save's look with the
   default options (short hair, no hat, glasses or accessory) and the default pattern, the check:
   - migrates and splits it as the game does on load, and lists the parts it became;
   - finds a v2 sheet for EVERY layer it wears, in every group (move and each tool), for both bodies: no missing layer (pl2Group's own lookup);
   - composes the move group from v2 (pl2Get) and gets the built sheet;
   - keeps the old look's colours where they now live (the top, bottom and outer; the open shirt's and the overalls' swaps).
   Can-fail: with one piece's v2 sheet taken out of the table (the jacket's, him), the old jacket outfit must report it missing.
   Without ?hd=1 the old save keeps today's one-piece path (no v2 table at all).
   Usage: node test_outfit2.js <url of the build>      PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium}=require('playwright');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html';
let fails=0;const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info):''));};
async function open(b,q){const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
  await pg.goto(url+(q?(url.includes('?')?'&':'?')+q:''),{timeout:120000});
  await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});
  await pg.waitForTimeout(800);const ev=c=>pg.evaluate(c=>__game.ev(c),c);return {ctx,pg,errs,ev};}
// (in the page) an old save's look for one outfit, migrated and split as on load; per body, the layers and every group's missing sheets
const PROBE=`(id,stand)=>{const D0=pl2D(),SN='pl2_outer_jacket_m',keep=D0.sheets[SN];if(stand){delete D0.sheets[SN];PL2.grp.clear();}
  try{const L=Object.assign({},LOOK_DEF,{outfit:id,shirt:'#7a2a2a',pants:'#2a3a5a',extra:'#5a6a2a'}),w=wdMigrate(L);wdSplit(w);const d=pl2D(),res={it:Object.assign({},w.it),c:{top:w.c.top,bottom:w.c.bottom,outer:w.c.outer},pat:Object.assign({},w.pat),bodies:{}};
    for(const bd of ['m','f']){w.body=bd;const ids=pl2Layers(w).map(x=>x.id),miss=[];
      for(const g of Object.keys(d.groups))for(const x of ids){const n='pl2_'+x+(g==='move'?'':'_'+g)+'_'+bd;if(!d.sheets[n])miss.push(n);}
      res.bodies[bd]={ids,miss,ok:Object.keys(d.groups).every(g=>pl2Ok(w,d.groups[g][0]))};}
    return res;}finally{if(stand){D0.sheets[SN]=keep;PL2.grp.clear();}}}`;
(async()=>{const b=await chromium.launch();
  const A=await open(b,'hd=1');
  const outs=JSON.parse(await A.ev(`JSON.stringify(LOOK_OPTS.outfit.map(o=>o[0]))`));
  ok('the maker offers the 14 legacy one-piece outfits',outs.length===14,outs);
  const all={};for(const id of outs)all[id]=JSON.parse(await A.ev(`JSON.stringify((${PROBE})(${JSON.stringify(id)},false))`));
  const bad=[];for(const id of outs)for(const bd of ['m','f']){const r=all[id].bodies[bd];if(r.miss.length||!r.ok)bad.push(`${id} ${bd}: ${r.miss.slice(0,3).join(', ')}${r.ok?'':' (pl2Ok false)'}`);}
  ok('every legacy outfit composes from v2 with no missing layer: every layer it wears has a v2 sheet in every group (move and each tool), both bodies',bad.length===0,{bad:bad.slice(0,6),parts:Object.fromEntries(outs.map(id=>[id,all[id].bodies.m.ids.filter(x=>x!=='base').join(' ')]))});
  const split=outs.filter(id=>{const it=all[id].it,t=it.top;return !t||t===id&&!['tee','shirt','hoodie','sweater','tank','turtleneck','dress'].includes(id);});
  ok('each outfit becomes its parts (no legacy one-piece body left: the outer pieces become a top under an outer, the skirt a top over a skirt)',split.length===0,{left:split});
  // the colours where they now live: the top keeps the shirt colour, the bottom the trousers', the outer the jacket's; the open shirt is the outer
  // over a tee (its colours swapped), the overalls' bib and legs the outer in the trousers' colour
  const col=[];const C=id=>all[id].c;
  if(C('jacket').top!=='#7a2a2a'||C('jacket').outer!=='#5a6a2a'||C('jacket').bottom!=='#2a3a5a')col.push('jacket '+JSON.stringify(C('jacket')));
  if(C('openshirt').outer!=='#7a2a2a'||C('openshirt').top!=='#5a6a2a')col.push('openshirt '+JSON.stringify(C('openshirt')));
  if(C('overalls').outer!=='#2a3a5a')col.push('overalls '+JSON.stringify(C('overalls')));
  if(C('skirt').bottom!=='#2a3a5a')col.push('skirt '+JSON.stringify(C('skirt')));
  ok('the old look\'s colours live where the parts now are (jacket, open shirt swap, overalls, skirt)',col.length===0,col);
  // a compose from v2: the move group built for three outfits (an outer, a one-piece, a skirt)
  const built=JSON.parse(await A.ev(`(async()=>{const out={};for(const id of ['overalls','dress','skirt']){const L=Object.assign({},LOOK_DEF,{outfit:id}),w=wdMigrate(L);wdSplit(w);w.body='m';
      const t0=performance.now();let B=null;while(performance.now()-t0<60000){B=PL2.built.get('farmer|move');if(B&&B.sig===wdSig(w)+pl2Body(w))break;B=null;pl2Get('farmer',w,'move');await new Promise(r=>setTimeout(r,150));}
      out[id]=B?[B.c.width,B.c.height]:null;}return JSON.stringify(out);})()`));
  ok('the move group composes from v2 for an outer (overalls), a one-piece (dress) and a skirt',Object.values(built).every(x=>x&&x[0]===768),built);
  const cf=JSON.parse(await A.ev(`JSON.stringify((${PROBE})('jacket',true))`));
  ok('can-fail: with the jacket\'s v2 sheet taken out of the table, the old jacket outfit reports it missing',cf.bodies.m.miss.length>0&&!cf.bodies.m.ok,{miss:cf.bodies.m.miss.slice(0,2)});
  ok('no page errors (?hd=1)',!A.errs.length,A.errs.slice(0,3));await A.ctx.close();
  const O=await open(b,'');
  const off=JSON.parse(await O.ev(`JSON.stringify({pl2:!!(window.HD&&HD.pl2&&HD.on)})`));
  ok('without ?hd=1 v2 is off (an old save keeps today\'s path)',!off.pl2,off);
  ok('no page errors (flag off)',!O.errs.length,O.errs.slice(0,3));await O.ctx.close();
  await b.close();console.log(fails?`${fails} FAILED`:'ALL PASS');process.exit(fails?1:0);})();
