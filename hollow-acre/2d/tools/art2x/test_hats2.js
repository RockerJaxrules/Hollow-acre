/* The v2 hats' test (tools/art2x/HATS2.md, src/hats2.js), with the installed sheets in spr/hd. Opens a readable build and checks:
   - without ?hd=1: nothing changes (today's hats keep the flag hatTop and their first picks; src/hats2.js does not run);
   - with ?hd=1: the installed hats (the sample's four, batch 1's beret, chef's hat, beanie, watch cap, slouch beanie and fur hat, batch 2's cap,
     trucker cap, backward cap, peaked cap, newsboy and flat cap, batch 3's bucket hat, boater, fedora, bowler, alpine hat and tricorn, batch 4's hard hat, sack hood, balaclava, miner's helmet, hood, earmuffs and deerstalker: all 29) have v2 sheets
     for both bodies and their first picks (the beret offers its band's second colour, the knits their cuffs'); worn on the default look,
     each is drawn from
     v2 (the move group composed), with no #ff00ff pixel left in the composed sheet (the hat's own cut is read, not painted: hatTop
     dropped while a v2 compose runs) and the hat's first pick showing (the straw's felt in the hat colour: bk.hatColor 'hat');
   - the brow's shade (the cap, the trucker cap): the hat layer's see-through px facing S, each composed as the shade blended over what the
     look without a hat has there (wdComposeRows' soft shadow), never painted solid;
   - the painted tool's grade (HATS2.md ruling 2): a low hat (the cowboy's) paints the axe in front of it at the wind-ups facing N,
     its iron in TOOL_PAL's keys. With a copper axe and with a steel axe, every painted iron pixel of the hat layer in the axe group
     shows, in the composed sheet, the same colour as the tool sheet's own metal (regraded by pl2Tool) at the same frame and place;
     the two grades are composed apart; a hat that is not low (the top hat) gets no regrade;
   - the coverings (the sack hood, the balaclava, the hood): worn with a beard the composed sheet is the same as without it (a beard shows without a hat);
   - no page errors.
   Usage: node test_hats2.js <url of the build>      PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium}=require('playwright');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html';
let fails=0;const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info):''));};
const HATS=['cowboy','witch','top','straw','beret','toque','beanie','watchcap','slouch','furhat','cap','trucker','backcap','peaked','flatcap','newsboy','fedora','bowler','tricorn','bucket','boater','alpine','hardhat','sackhood','balaclava','minerhat','hood','earmuffs','deerstalker'],DEF={cowboy:{hat:'#3a2416',hat2:'#d8ccb0'},witch:{hat:'#2a2236',hat2:'#7a4a98'},top:{hat:'#1c1a20',hat2:'#a83030'},straw:{hat:'#e8cc76',hat2:'#7a3a2a'},
  beret:{hat:'#2a2a3a',hat2:'#e8e2d4'},toque:{hat:'#cfc8b8'},beanie:{hat:'#381418',hat2:'#9a5a58'},watchcap:{hat:'#1c2638',hat2:'#5a7088'},slouch:{hat:'#2c2440',hat2:'#5e4a82'},furhat:{hat:'#363230',hat2:'#7a6e60'},
    cap:{hat:'#4a1c1c',hat2:'#d8d0c0'},trucker:{hat:'#1c2636',hat2:'#d8d0c0',metal:'#9a9aa2'},backcap:{hat:'#22382a',hat2:'#d8d0c0',metal:'#9a9aa2'},peaked:{hat:'#2e3448',hat2:'#1e1c22',metal:'#c8a040'},flatcap:{hat:'#3a3e38',hat2:'#9a8e78'},
    newsboy:{hat:'#3a3838',hat2:'#9a8e78'},fedora:{hat:'#342e2a',hat2:'#8a7a62'},bowler:{hat:'#1e1c22',hat2:'#6a6070'},tricorn:{hat:'#1e1c22',metal:'#c8a040'},
    bucket:{hat:'#7a7458',hat2:'#c8bc9c'},boater:{hat:'#c8a860',hat2:'#2a2a3a'},alpine:{hat:'#2c3824',hat2:'#9a4430'},hardhat:{hat:'#b8902c'},sackhood:{hat:'#a08a60',hat2:'#5a4028'},balaclava:{hat:'#2a2a2e'},
    minerhat:{hat:'#3e4a3a',hat2:'#2a2a2e',metal:'#8a8a90'},hood:{hat:'#4a4458'},earmuffs:{hat:'#d0a8a0',hat2:'#4a3a40'},deerstalker:{hat:'#9a8a68',hat2:'#5a4a38'}},
  TODAY={cowboy:1,witch:1,top:1,straw:1,beret:1,beanie:1,cap:1,flatcap:1,bucket:1},SLOT2=['beret','beanie','watchcap','slouch','furhat','cap','backcap','flatcap','newsboy','bucket'],ART_OFF={toque:{hat:'#cfc8b8'},watchcap:{hat:'#3a5a7a'},slouch:{hat:'#6a5a8a'},furhat:{hat:'#3a2e28',hat2:'#5a4030'},
    trucker:{hat:'#3a4e7a',hat2:'#d8d0c0'},backcap:{hat:'#2e4a3a',metal:'#9a9aa2'},peaked:{hat:'#2e3448',hat2:'#1e1c22'},
    newsboy:{hat:'#3a3838'},fedora:{hat:'#4a4038',hat2:'#1e1a18'},bowler:{hat:'#26232a',hat2:'#3a3440'},tricorn:{hat:'#26242c'},boater:{hat:'#c8a860',hat2:'#2a2a3a'},alpine:{hat:'#4a5a3a',hat2:'#8a3a2a'},hardhat:{hat:'#9a7a34'},sackhood:{hat:'#a08a60',hat2:'#5a4028'},balaclava:{hat:'#2a2a2e'},
    minerhat:{hat:'#3e4a3a',hat2:'#2a2a2e',metal:'#8a8a90'},hood:{hat:'#4a4458'},earmuffs:{hat:'#b8b0a0',hat2:'#4a4a52'},deerstalker:{hat:'#9a8a68',hat2:'#5a4a38'}},
  ART_SLOTS={trucker:['hat','hat2','metal'],backcap:['hat','metal'],peaked:['hat','hat2','metal'],fedora:['hat','hat2'],bowler:['hat','hat2'],tricorn:['hat','metal'],boater:['hat','hat2'],alpine:['hat','hat2'],sackhood:['hat','hat2'],minerhat:['hat','hat2','metal'],earmuffs:['hat','hat2'],deerstalker:['hat','hat2']};   // (the deerstalker locked, Dec 12: no hat is left without v2 art)
const same=(a,b)=>JSON.stringify(Object.entries(a||{}).sort())===JSON.stringify(Object.entries(b||{}).sort());   // (an item's def merged with a first pick keeps the art def's key order)   // (TODAY: today's 9 carry hatTop; the chef's hat, the watch cap and the slouch are art hats: ART_OFF their art defs, flag off)
async function open(b,q){const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
  await pg.goto(url+(q?(url.includes('?')?'&':'?')+q:''),{timeout:120000});
  await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});
  await pg.waitForTimeout(800);const ev=c=>pg.evaluate(c=>__game.ev(c),c);await ev(`S.hour=11;1`);return {ctx,pg,errs,ev};}
const until=(ev,cond,ms)=>ev(`(async()=>{const t0=performance.now();while(performance.now()-t0<${ms||30000}){if(${cond})return true;await new Promise(r=>setTimeout(r,100));}return false;})()`);
(async()=>{const b=await chromium.launch();
  // ---- the flag off: today's hats
  {const A=await open(b,'');
    const r=JSON.parse(await A.ev(`JSON.stringify({h2:typeof window.__h2,hats:(WD.cats.hat||[]).filter(e=>['cowboy','witch','top','straw','beret','beanie','cap','flatcap','bucket'].includes(e.id)).map(e=>({id:e.id,top:(e.flags||[]).includes('hatTop'),def:e.def||null,slots:e.slots})),
      toque:(x=>x?{def:x.def,flags:x.flags}:null)((WD.cats.hat||[]).find(e=>e.id==='toque')),
      art:${JSON.stringify(Object.keys(ART_OFF))}.map(id=>(x=>x?{id,def:x.def,flags:x.flags,slots:x.slots}:{id})((WD.cats.hat||[]).find(e=>e.id===id)))})`));
    ok('flag off: src/hats2.js does not run',r.h2==='undefined',r.h2);
    ok('flag off: today\'s hats keep hatTop and their first picks',r.hats.length===9&&r.hats.every(h=>h.top)&&JSON.stringify(r.hats.find(h=>h.id==='witch').def)===JSON.stringify({hat:'#2a2236',hat2:'#602e78'})&&r.hats.find(h=>h.id==='cowboy').def===null,r.hats);
    ok('flag off: the beret keeps its one slot and no first pick; the chef\'s hat its art def',JSON.stringify(r.hats.find(h=>h.id==='beret').slots)===JSON.stringify(['hat'])&&r.hats.find(h=>h.id==='beret').def===null&&r.toque&&JSON.stringify(r.toque.def)===JSON.stringify({hat:'#cfc8b8'})&&!r.toque.flags.includes('hatTop'),r);
    ok('flag off: the beanie keeps its one slot and no first pick; the watch cap, the slouch and the fur hat their art defs and one slot, no hatTop',JSON.stringify(r.hats.find(h=>h.id==='beanie').slots)===JSON.stringify(['hat'])&&r.hats.find(h=>h.id==='beanie').def===null&&
      r.art.every(a=>a.def&&same(a.def,ART_OFF[a.id])&&JSON.stringify(a.slots)===JSON.stringify(ART_SLOTS[a.id]||['hat'])&&!(a.flags||[]).includes('hatTop')),r.art);
    ok('flag off: today\'s cap, flat cap and bucket hat keep their one slot and no first pick; the art caps, the boater and the alpine hat their art defs and slots',['cap','flatcap','bucket'].every(id=>{const h=r.hats.find(x=>x.id===id);return h&&h.def===null&&JSON.stringify(h.slots)===JSON.stringify(['hat']);}),r.hats.filter(h=>h.id==='cap'||h.id==='flatcap'||h.id==='bucket'));
    ok('flag off: no page errors',A.errs.length===0,A.errs);await A.ctx.close();}
  // ---- the flag on
  const V=await open(b,'hd=1');
  ok('v2 data read from the index (?hd=1)',await until(V.ev,`!!(window.__pl2&&__pl2.on())`));
  let r=JSON.parse(await V.ev(`JSON.stringify(${JSON.stringify(HATS)}.map(id=>({id,m:__h2.v2Of(id,'m'),f:__h2.v2Of(id,'f'),def:(WD.by['hat:'+id]||{}).def||null,top:((WD.by['hat:'+id]||{}).flags||[]).includes('hatTop'),slots:(WD.by['hat:'+id]||{}).slots})))`));
  ok('the installed hats have v2 sheets for both bodies (the sample\'s four, batch 1\'s six, batch 2\'s six, batch 3\'s six, batch 4\'s seven)',r.length===29&&r.every(h=>h.m&&h.f),r.filter(h=>!(h.m&&h.f)));
  {const all=JSON.parse(await V.ev(`JSON.stringify((WD.cats.hat||[]).filter(e=>e&&e.id).map(e=>({id:e.id,m:__h2.v2Of(e.id,'m'),f:__h2.v2Of(e.id,'f')})))`));
    ok('every hat the maker offers (WD.cats.hat: '+all.length+') has v2 sheets for both bodies, and the test lists all of them',all.length===29&&all.every(h=>h.m&&h.f)&&all.every(h=>HATS.includes(h.id)),all.filter(h=>!(h.m&&h.f)||!HATS.includes(h.id)));}
  ok('their first picks (flag on); today\'s hats keep hatTop on the item (dropped only inside a v2 compose), the art hats have none',HATS.every(id=>{const h=r.find(x=>x.id===id);return h&&h.top===!!TODAY[id]&&same(h.def,Object.assign({},ART_OFF[id]||{},DEF[id]));}),r);
  ok('flag on: the beret offers its band\'s second colour, the knits their cuffs\', the cap, the backward cap and the flat cap their piping\'s and lining\'s, the bucket its binding\'s',SLOT2.every(id=>(r.find(h=>h.id===id).slots||[]).includes('hat2')),r.filter(h=>SLOT2.includes(h.id)));
  for(const id of HATS){
    await V.ev(`(()=>{const w=S.look.w;w.it.hat=${JSON.stringify(id)};Object.assign(w.c=w.c||{},${JSON.stringify(DEF[id])});applyLook();return 1;})()`);
    const drawn=await until(V.ev,`__pl2.ok('idle')&&!!pl2Get('farmer',S.look.w,'move')&&(B=>B&&B.sig===wdSig(S.look.w)+pl2Body(S.look.w))(PL2.built.get('farmer|move'))`,60000);   // (pl2Get keeps the look before while the new one composes)
    r=JSON.parse(await V.ev(`(()=>{const c=pl2Get('farmer',S.look.w,'move');if(!c)return JSON.stringify({c:false});const d=pl2D(),F=d.frame,C=d.clips.idle,fi=d.facings.indexOf('S');
      const px=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let mag=0;for(let i=0;i<px.length;i+=4)if(px[i+3]&&px[i]===255&&px[i+1]===0&&px[i+2]===255)mag++;
      const R=new Set(wdRamp2(${JSON.stringify(DEF[id].hat)},'cloth').slice(1).map(q=>wdKey(q)));const fr=c.getContext('2d').getImageData(0,(C.row+fi)*F.fh,F.fw,F.fh).data;let hat=0;
      for(let i=0;i<fr.length;i+=4)if(fr[i+3]&&R.has((fr[i]<<16)|(fr[i+1]<<8)|fr[i+2]))hat++;
      return JSON.stringify({c:true,w:c.width,h:c.height,mag,hat,ok:__pl2.ok('idle'),layers:pl2Layers(S.look.w).map(x=>x.id)});})()`));
    ok(id+': worn on the default look, drawn from v2 (the move group composed)',drawn&&r.c&&r.ok&&r.layers.includes('hat_'+id),r);
    ok(id+': no #ff00ff pixel in the composed sheet (the hat\'s own cut read, hatTop dropped in the v2 compose)',r.c&&r.mag===0,r.mag);
    ok(id+': its first pick shows (the idle frame facing S)',r.c&&r.hat>=40,r.hat);}
  // ---- the painted tool's grade (the cowboy, a low hat): the axe group, facing N
  const GRADE=async(gr,hid)=>JSON.parse(await V.ev(`(async()=>{if(!window.__tg0)window.__tg0=toolGrade;toolGrade=k=>k==='axe'?${JSON.stringify(gr)}:window.__tg0(k);
    const w=S.look.w,bd=pl2Body(w),d=pl2D(),F=d.frame,TF=d.tool,C=d.clips.axe,fi=d.facings.indexOf('N');let c=null,T=null;
    const fresh=()=>{const B=PL2.built.get('farmer|h2'+pl2Grade('axe')+'|axe');return B&&B.sig===wdSig(w)+pl2Body(w);};   // (pl2Get keeps the look before while a changed one composes)
    for(let i=0;i<300&&!(c&&T&&fresh());i++){c=pl2Get('farmer',w,'axe');T=pl2Tool('axe',bd,pl2Grade('axe'));if(!(c&&T&&fresh()))await new Promise(r=>setTimeout(r,100));}
    c=pl2Get('farmer',w,'axe');T=pl2Tool('axe',bd,pl2Grade('axe'));   // (this look's own build: the c fetched before the last wait can be the one before)
    if(!c||!T||!fresh())return JSON.stringify({c:!!c,T:!!T,fresh:fresh()});
    const e=d.sheets['pl2_hat_'+${JSON.stringify(hid||'cowboy')}+'_axe_'+bd],src=pl2Src(e);for(let i=0;i<100&&!HD.img[src];i++){await hdNeed([src]);if(!HD.img[src])await new Promise(r=>setTimeout(r,100));}const im=HD.img[src];if(!im)return JSON.stringify({im:false,src});
    const s=document.createElement('canvas');s.width=C.n*F.fw;s.height=F.fh;const g=s.getContext('2d',{willReadFrequently:true});pl2Row(g,im,e,C.row+fi,C.n,F.fw,F.fh,0,0);
    const L=g.getImageData(0,0,s.width,s.height).data,CP=c.getContext('2d').getImageData(0,(C.row+fi)*F.fh,C.n*F.fw,F.fh).data,TP=(T.full?T.full():T).getContext('2d').getImageData(0,fi*TF.fh,C.n*TF.fw,TF.fh).data;
    const iron=['s','b','m','l','e'].map(k=>wdKey(TOOL_PAL[k])),to=__h2.metal(pl2Grade('axe')),dx=TF.ax-F.ax,dy=TF.ay-F.ay;let n=0,same=0,tool=0,plain=0;const bad=[];
    for(let f=0;f<C.n;f++)for(let y=0;y<F.fh;y++)for(let x=0;x<F.fw;x++){const i=(y*s.width+f*F.fw+x)*4;if(L[i+3]!==255)continue;const k=iron.indexOf((L[i]<<16)|(L[i+1]<<8)|L[i+2]);if(k<0)continue;n++;
      const cv=[CP[i],CP[i+1],CP[i+2]],tx=f*TF.fw+x+dx,ty=y+dy,j=(ty*C.n*TF.fw+tx)*4,tv=[TP[j],TP[j+1],TP[j+2]];
      if(cv+''===to[k]+'')same++;if(cv+''===tv+'')tool++;else if(bad.length<4)bad.push({f,x,y,cv,tv,want:to[k]});if(wdKey(cv)===iron[k])plain++;}
    return JSON.stringify({grade:pl2Grade('axe'),n,same,tool,plain,bad,keys:__pl2.built().map(x=>x.k).filter(k=>k.includes('axe'))});})()`));
  await V.ev(`(()=>{const w=S.look.w;w.it.hat='cowboy';Object.assign(w.c,${JSON.stringify(DEF.cowboy)});applyLook();return 1;})()`);
  const cu=await GRADE('copper'),st=await GRADE('steel');
  ok('copper axe: every painted iron px of the cowboy\'s axe layer shows the grade\'s metal in the composed sheet',cu.n>0&&cu.same===cu.n&&cu.plain===0,cu);
  ok('copper axe: the same colour as the tool sheet\'s own metal at the same frame and place',cu.n>0&&cu.tool===cu.n,cu.bad);
  ok('steel axe: the same, in steel (the two grades composed apart)',st.n>0&&st.same===st.n&&st.tool===st.n&&st.keys.some(k=>k.includes('h2steel'))&&cu.keys.some(k=>k.includes('h2copper')),st);
  await V.ev(`(()=>{const w=S.look.w;w.it.hat='beret';Object.assign(w.c,${JSON.stringify(DEF.beret)});applyLook();return 1;})()`);
  const bg=await GRADE('copper','beret');
  ok('the beret (batch 1, a low hat): with a copper axe every painted iron px of its axe layer shows the grade\'s metal, the tool sheet\'s own colour',bg.n>0&&bg.same===bg.n&&bg.tool===bg.n&&bg.plain===0,bg);
  await V.ev(`(()=>{const w=S.look.w;w.it.hat='cowboy';Object.assign(w.c,${JSON.stringify(DEF.cowboy)});applyLook();return 1;})()`);
  r=JSON.parse(await V.ev(`(()=>{const w=JSON.parse(JSON.stringify(S.look.w));w.it.hat='top';const a=__h2.low(w,'axe');w.it.hat='beret';const be=__h2.low(w,'pick');w.it.hat='toque';const tq=__h2.low(w,'hoe');
    w.it.hat='beanie';const bn=__h2.low(w,'axe');w.it.hat='watchcap';const wc=__h2.low(w,'pick');w.it.hat='slouch';const sl=__h2.low(w,'hoe');w.it.hat='furhat';const fu=__h2.low(w,'axe');w.it.hat='cowboy';return JSON.stringify({top:a,beret:be,toque:tq,beanie:bn,watchcap:wc,slouch:sl,furhat:fu,cowboy:__h2.low(w,'axe'),move:__h2.low(w,'move')});})()`));
  ok('the regrade only for a low hat on the axe, pick and hoe groups (the cowboy, the beret, the chef\'s hat, the knits; the top hat none, the move group none)',r.top===null&&r.cowboy==='axe'&&r.beret==='pick'&&r.toque==='hoe'&&r.beanie==='axe'&&r.watchcap==='pick'&&r.slouch==='hoe'&&r.furhat==='axe'&&r.move===null,r);
  r=JSON.parse(await V.ev(`(()=>{const w=JSON.parse(JSON.stringify(S.look.w));const o={};for(const [id,g] of [['cap','axe'],['trucker','pick'],['backcap','hoe'],['peaked','axe'],['flatcap','pick'],['newsboy','axe'],['fedora','pick'],['bowler','hoe'],['tricorn','axe'],['bucket','pick'],['boater','hoe'],['alpine','axe'],['hardhat','axe'],['sackhood','pick'],['balaclava','hoe'],['minerhat','axe'],['hood','pick'],['earmuffs','hoe'],['deerstalker','axe']]){w.it.hat=id;o[id]=__h2.low(w,g);}return JSON.stringify(o);})()`));
  ok('the regrade for the caps, the newsboy, batch 3 and batch 4\'s seven on the axe, pick and hoe groups',r.cap==='axe'&&r.trucker==='pick'&&r.backcap==='hoe'&&r.peaked==='axe'&&r.flatcap==='pick'&&r.newsboy==='axe'&&r.fedora==='pick'&&r.bowler==='hoe'&&r.tricorn==='axe'&&r.bucket==='pick'&&r.boater==='hoe'&&r.alpine==='axe'&&r.hardhat==='axe'&&r.sackhood==='pick'&&r.balaclava==='hoe'&&r.minerhat==='axe'&&r.hood==='pick'&&r.earmuffs==='hoe'&&r.deerstalker==='axe',r);
  await V.ev(`(()=>{const w=S.look.w;w.it.hat='cap';Object.assign(w.c,${JSON.stringify(DEF.cap)});applyLook();return 1;})()`);
  const cg=await GRADE('copper','cap');
  ok('the cap (batch 2, a low hat): with a copper axe every painted iron px of its axe layer shows the grade\'s metal, the tool sheet\'s own colour',cg.n>0&&cg.same===cg.n&&cg.tool===cg.n&&cg.plain===0,cg);
  await V.ev(`(()=>{const w=S.look.w;w.it.hat='bucket';Object.assign(w.c,${JSON.stringify(DEF.bucket)});applyLook();return 1;})()`);
  const kg=await GRADE('copper','bucket');
  ok('the bucket hat (batch 3, a low hat): with a copper axe every painted iron px of its axe layer shows the grade\'s metal, the tool sheet\'s own colour',kg.n>0&&kg.same===kg.n&&kg.tool===kg.n&&kg.plain===0,kg);
  // ---- the brow's shade: the hat layer's see-through px facing S, composed over what the look without a hat has there
  const SHADE=async hid=>{await V.ev(`(()=>{const w=S.look.w;w.it.hat=${JSON.stringify(hid)};Object.assign(w.c,${JSON.stringify(DEF[hid])});applyLook();return 1;})()`);
    const fr=async()=>{await until(V.ev,`__pl2.ok('idle')&&!!pl2Get('farmer',S.look.w,'move')&&(B=>B&&B.sig===wdSig(S.look.w)+pl2Body(S.look.w))(PL2.built.get('farmer|move'))`,60000);
      return JSON.parse(await V.ev(`(()=>{const c=pl2Get('farmer',S.look.w,'move'),d=pl2D(),F=d.frame,C=d.clips.idle,fi=d.facings.indexOf('S');return JSON.stringify(Array.from(c.getContext('2d').getImageData(0,(C.row+fi)*F.fh,F.fw,F.fh).data));})()`));};
    const L=JSON.parse(await V.ev(`(async()=>{const w=S.look.w,bd=pl2Body(w),d=pl2D(),F=d.frame,C=d.clips.idle,fi=d.facings.indexOf('S'),e=d.sheets['pl2_hat_'+${JSON.stringify(hid)}+'_'+bd],src=pl2Src(e);
      for(let i=0;i<100&&!HD.img[src];i++){await hdNeed([src]);if(!HD.img[src])await new Promise(r=>setTimeout(r,100));}const im=HD.img[src];if(!im)return JSON.stringify({im:false});
      const s=document.createElement('canvas');s.width=F.fw;s.height=F.fh;const g=s.getContext('2d',{willReadFrequently:true});pl2Row(g,im,e,C.row+fi,1,F.fw,F.fh,0,0);
      const a=g.getImageData(0,0,F.fw,F.fh).data,pts=[];for(let i=0;i<a.length;i+=4)if(a[i+3]>0&&a[i+3]<255)pts.push([i,a[i],a[i+1],a[i+2],a[i+3]]);return JSON.stringify({pts});})()`));
    const c1=await fr();await V.ev(`(()=>{delete S.look.w.it.hat;applyLook();return 1;})()`);const c0=await fr();
    let n=0,good=0,dark=0;const bad=[];for(const [i,r_,g_,b_,a_] of (L.pts||[])){n++;const ex=[r_,g_,b_].map((v,k)=>Math.round((v*a_+c0[i+k]*(255-a_))/255));
      const d=Math.max(...ex.map((v,k)=>Math.abs(v-c1[i+k])));if(d<=4&&c1[i+3]===255)good++;else if(bad.length<4)bad.push({i,ex,got:c1.slice(i,i+4),under:c0.slice(i,i+4)});
      if(c1[i]+c1[i+1]+c1[i+2]<c0[i]+c0[i+1]+c0[i+2])dark++;}
    return {n,good,dark,bad};};
  for(const hid of ['cap','trucker']){const sr=await SHADE(hid);
    ok(hid+': facing S the bill\'s see-through shade on the brow, each px the shade blended over what the hatless look has there (darker, never painted solid)',sr.n>=10&&sr.good===sr.n&&sr.dark===sr.n,sr);}
  // ---- the coverings (batch 4): every hair and beard px hidden under them (their sheets cut the whole cell but the covering)
  const COMP=async(hid,beard)=>{await V.ev(`(()=>{const w=S.look.w;if(${JSON.stringify(hid)})w.it.hat=${JSON.stringify(hid)};else delete w.it.hat;if(${JSON.stringify(hid)})Object.assign(w.c,${JSON.stringify(DEF[hid]||{})});
      if(${JSON.stringify(beard)})w.it.beard=${JSON.stringify(beard)};else delete w.it.beard;applyLook();return 1;})()`);
    await until(V.ev,`__pl2.ok('idle')&&!!pl2Get('farmer',S.look.w,'move')&&(B=>B&&B.sig===wdSig(S.look.w)+pl2Body(S.look.w))(PL2.built.get('farmer|move'))`,60000);
    return await V.ev(`(()=>{const c=pl2Get('farmer',S.look.w,'move');const px=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let h=0;for(let i=0;i<px.length;i+=4)h=(Math.imul(h,31)+px[i]+px[i+1]*7+px[i+2]*13+px[i+3]*17)>>>0;return h;})()`);};
  const nb0=await COMP('',''),nb1=await COMP('','full');
  ok('a beard shows on v2 without a hat (the coverings\' test can fail)',nb0!==nb1,[nb0,nb1]);
  for(const hid of ['sackhood','balaclava','hood']){const a=await COMP(hid,'full'),z=await COMP(hid,'');
    ok(hid+': worn with a beard, the composed move sheet is the same as without it (no beard px shows under the covering)',a===z,[a,z]);}
  await COMP('cowboy','');
  ok('flag on: no page errors',V.errs.length===0,V.errs);
  await V.ctx.close();await b.close();
  console.log(fails?`${fails} FAIL`:'ALL PASS');process.exit(fails?1:0);})().catch(e=>{console.error(e);process.exit(1);});
