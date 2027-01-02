/* The first look at her: after Drive, after Skip the opening and after Continue, and when the story changes her clothes, no frame of play may
   show her in her old art. The reset sheets are slow to arrive from the first (--slow ms each), as on a phone; then they never come at all, and nobody may be
   kept waiting for long.   node test_first.js <url with ?v3=1&sh=1> [--mobile] [--slow 2500] [--shots <dir>] */
const {chromium}=require('playwright');const A=process.argv,has=k=>A.includes(k),val=(k,d)=>has(k)?A[A.indexOf(k)+1]:d;
const url=A[2],MOB=has('--mobile'),SLOW=+val('--slow','3000'),SH=val('--shots','');
(async()=>{const br=await chromium.launch(),bad=[],errs=[];let waits=0;const go=async(name,block,run)=>{
    const ctx=await br.newContext(MOB?{viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true}:{viewport:{width:1280,height:720}});await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
    let slow=0;await ctx.route(/spr\/sh\/pl\/.*\.png/,async r=>{if(block)return r.abort();if(slow)await new Promise(q=>setTimeout(q,slow));return r.continue();});
    const pg=await ctx.newPage();pg.on('pageerror',e=>errs.push(name+': '+String(e.stack||e.message).slice(0,240)));const ev=c=>pg.evaluate(c=>__game.ev(c),c);
    const boot=async()=>{await pg.goto(url,{timeout:120000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:120000});
      // every frame of play that can be seen: is the sheet she is drawn from one that has her reset frames on it?
      await ev(`(()=>{const W=window.__w={n:0,old:0,first:'',wait:0,t0:0};const f=()=>{requestAnimationFrame(f);const c=$('st3wait');if(c&&!c.style.opacity){if(!W.t0)W.t0=performance.now();W.wait=performance.now()-W.t0;return;}if(S.mode!=='play'||!st3Has()||(typeof CUT3!=='undefined'&&CUT3.cur)||!$('title').hidden)return;
        let p=null;try{p=shPlan(st3Worn(st3Dark()));}catch(e){}const ok=!p||SH.cvP.has(IMG[SPR.farmer.src]);W.n++;if(!ok)W.old++;if(!W.first)W.first=(p?'new art to show':'no new art for this look')+', '+(ok?'shown':'NOT shown')+', '+(ST3.dark?'in black':'in the look picked');};requestAnimationFrame(f);return 1;})()`);};
    const press=s=>MOB?pg.tap(s):pg.click(s);const maker=async()=>{await press('#begin');await pg.waitForTimeout(400);for(let i=0;i<60&&await ev(`$('creator').hidden`);i++){await pg.keyboard.down('Escape');await pg.waitForTimeout(700);await pg.keyboard.up('Escape');}};
    const drop=()=>ev(`(()=>{for(const k in SH.spr){const s=SH.spr[k].src;delete IMG[s];if(HD.img)delete HD.img[s];}return 1;})()`);   // (as sh1.js lets them go)
    const seen=async(what,most)=>{for(let i=0;i<240&&await ev('__w.n')<25;i++)await pg.waitForTimeout(100);if(SH)await pg.screenshot({path:SH+'/first_'+(MOB?'p_':'d_')+name+'_'+what+'.png'});const w=JSON.parse(await ev('JSON.stringify(Object.assign({by:ST3.waited||null},__w))'));if(w.by)w.wait=w.by[0];await ev('ST3.waited=null');waits+=w.wait;
      console.log(`${name} ${what}: ${w.first||'no frame of play'}; waited ${(w.wait/1000).toFixed(1)} s${w.by?' ('+w.by[1]+')':''}; ${w.old} of ${w.n} frames in the old art`);if(!w.n)bad.push(name+' '+what+': never came to play');if(w.old&&!block)bad.push(name+' '+what+': '+w.old+' frames in the old art'+(w.by&&w.by[1]==='limit'?' (the sheets took longer than the limit: a slower machine than this test is for, or --slow too high)':''));if(w.wait>(w.by&&w.by[1]==='ready'?Math.max(most,21000):most))bad.push(name+' '+what+': waited '+w.wait);await ev('Object.assign(__w,{n:0,old:0,first:"",wait:0,t0:0})');};
    await run({pg,ev,boot,press,maker,drop,seen,slow:v=>slow=v});await ctx.close();};
  const skip=async t=>{await t.pg.evaluate(()=>document.getElementById('st3Skip').scrollIntoView());await t.press('#st3Skip');};
  // Skip the opening, then Continue
  await go('skip',false,async t=>{t.slow(SLOW);await t.boot();await t.maker();await skip(t);await t.press('#cGo');await t.seen('start',7500);await t.ev('flushSave&&flushSave()');await t.boot();await t.press('#cont');await t.seen('continue',7500);});
  // Drive, with the drive in skipped at once, then home: out of the black at the cabin door
  await go('drive',false,async t=>{t.slow(SLOW);await t.boot();await t.maker();await t.press('#cGo');for(let i=0;i<120&&!await t.ev('__w.n');i++){await t.ev('typeof CUT3!=="undefined"&&CUT3.cur?(cut3Skip(),1):0');await t.pg.waitForTimeout(150);}await t.seen('start',7500);
    await t.ev(`(()=>{if(TK3.on)tk3End();const d=ST3_P.door();P.x=d.x;P.z=d.z+1.4;st3Go('house');return 1;})()`);await t.pg.waitForTimeout(600);await t.drop();await t.ev('Object.assign(__w,{n:0,old:0,first:""});WD.sheets.clear();st3S().f.coat=1');
    for(let i=0;i<80&&await t.ev('!!ST3.dark');i++)await t.pg.waitForTimeout(100);if(await t.ev('!!ST3.dark'))bad.push('she never took the black off');await t.seen('coat off',0);});
  // the sheets never come
  if(!waits)bad.push('nothing was slow enough to wait for: this proves nothing, raise --slow');
  await go('blocked',true,async t=>{await t.boot();await t.maker();await skip(t);await t.press('#cGo');await t.seen('start',7500);});
  console.log(bad.length||errs.length?'FAIL':'PASS',MOB?'phone':'desktop','\nbad',JSON.stringify(bad),'\nerrs',JSON.stringify([...new Set(errs)].slice(0,5)));await br.close();process.exit(bad.length||errs.length?1:0);})();
