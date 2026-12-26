/* The reset art's memory (src/sh1.js, P1_ROLLOUT §4.6 "Also"): memhd.js's twin for ?sh=1. For a phone (390x844, 3 screen pixels per
   CSS pixel, a mobile browser) and a desktop (1280x720), without the flag and with it, it starts a new game in her sample costume (picking
   Female in the maker; on a build without the default look it is put on there), waits until the world draws her reset frames, then reports
   - the reset sheets downloaded (spr/sh/pl/*.png): how many and their bytes;
   - the reset sheets decoded: the most held at once (HD.peak: every reset sheet is decoded through the 2x loader), how many were decoded,
     and what is still held once composed, then again after <settle> seconds (and how many sheets were let go);
   - the per-frame tool sheets' kept copies (P1 B4: src/sh1.js SH.tc, each tool part's copy and its one grade recolour, if any);
   - the browser's own memory after settling and a garbage collection: the renderer processes' proportional set size (PSS) and the JS heap.
   Usage: node memsh.js <url of a readable build> [settle seconds]       */
const {chromium,devices}=require('playwright');const fs=require('fs');
const url=(process.argv[2]||'http://localhost:8766/test2d_rel367.html').replace(/\?.*$/,''),SETTLE=+(process.argv[3]||8);
const PH=Object.assign({},devices['iPhone 13'],{viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true});
// the renderer processes of this run's browser (its descendants), their proportional set size (shared pages split between processes)
const kids=root=>{const par={};for(const p of fs.readdirSync('/proc').filter(x=>/^\d+$/.test(x))){try{const s=fs.readFileSync('/proc/'+p+'/stat','utf8');par[p]=s.slice(s.lastIndexOf(')')+2).split(' ')[1];}catch(e){}}
  const out=[];const walk=q=>{for(const [p,pp] of Object.entries(par))if(pp===q){out.push(p);walk(p);}};walk(String(root));return out;};
const pss=root=>{let kb=0;for(const p of kids(root)){try{if(!/--type=renderer/.test(fs.readFileSync('/proc/'+p+'/cmdline','utf8')))continue;const m=/^Pss:\s+(\d+)/m.exec(fs.readFileSync('/proc/'+p+'/smaps_rollup','utf8'));if(m)kb+=+m[1];}catch(e){}}return kb;};
const MB=b=>(b/1048576).toFixed(1)+' MB';
// the reset sheets decoded right now (the 2x loader's own images under spr/sh, and any the game's image table still points at)
const HELD=`(()=>{let b=0,n=0;const seen=new Set();for(const [k,im] of Object.entries(HD.img))if(k.startsWith('spr/sh/')&&im&&im.width){seen.add(im);b+=im.width*im.height*4;n++;}
  for(const [k,im] of Object.entries(IMG))if(k.startsWith('spr/sh/')&&im&&im.width&&!seen.has(im)){b+=im.width*im.height*4;n++;}return {b,n};})()`;
(async()=>{for(const [name,opt] of [['phone 390x844',PH],['desktop 1280x720',{viewport:{width:1280,height:720},deviceScaleFactor:1}]])for(const sh of [0,1]){
    const srv=await chromium.launchServer({args:['--js-flags=--expose-gc']});const b=await chromium.connect(srv.wsEndpoint());const ctx=await b.newContext(opt);await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
    const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,160)));let bytes=0,n=0;const files=[];
    pg.on('response',async r=>{if(!/\/spr\/sh\/pl\/.*\.png/.test(r.url()))return;try{const bb=await r.body();bytes+=bb.length;n++;files.push(r.url().replace(/^.*\/pl\/|\?.*$/g,''));}catch(e){}});
    await pg.goto(url+(sh?'?sh=1':''),{timeout:120000});
    await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
    const ev=c=>pg.evaluate(c=>__game.ev(c),c);
    if(sh)await ev(`(async()=>{for(let k=0;k<100&&!SH.idx;k++)await new Promise(r=>setTimeout(r,100));return 1;})()`);
    await pg.click('#begin');await pg.waitForTimeout(900);await pg.evaluate(()=>{const b=document.querySelector('#wdRoot [data-bd="f"]');if(b)b.click();});await pg.waitForTimeout(300);
    const put=sh?await ev(`(()=>{const h=shSampleLook('f');if(h&&wdEnc(S.look.w)!==wdEnc(h)){S.look.w=h;wdSync();return 'put on';}return 'the default';})()`):'-';
    await pg.evaluate(()=>document.getElementById('cGo').click());await pg.waitForTimeout(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});
    let st={};
    if(sh){st=await ev(`(async()=>{const t0=performance.now();while(performance.now()-t0<30000&&!(SH.pl&&!SH.pend))await new Promise(r=>setTimeout(r,50));
      return {drawn:!!SH.pl,ms:Math.round(performance.now()-t0),composed:${HELD}};})()`);}
    await pg.waitForTimeout(SETTLE*1000);await pg.evaluate(()=>{try{gc();}catch(e){}});await pg.waitForTimeout(500);   // (a collection first, so the heaps compare)
    const late=await ev(`({held:typeof SH!=='undefined'&&SH.on?${HELD}:{b:0,n:0},peak:HD.peak||0,freed:typeof SH!=='undefined'?SH.freed||0:0,drawn:typeof SH!=='undefined'&&!!SH.pl,heap:performance.memory?performance.memory.usedJSHeapSize:0,
      tc:typeof SH!=='undefined'&&SH.tc?[...SH.tc.values()].reduce((a,E)=>({n:a.n+1+(E.gc?1:0),b:a.b+E.c.width*E.c.height*4+(E.gc?E.gc.width*E.gc.height*4:0)}),{n:0,b:0}):{n:0,b:0}})`);
    const r=pss(srv.process().pid);
    console.log(`${name.padEnd(17)} sh=${sh}: `+(sh?`her look (${put}) drawn ${st.drawn&&late.drawn}; download ${n} reset sheets, ${(bytes/1024).toFixed(1)} KB; decoded at most ${MB(late.peak)}; held once composed ${MB(st.composed.b)} (${st.composed.n} sheets), after ${SETTLE} s ${MB(late.held.b)} (${late.held.n} sheets, ${late.freed} let go); tool copies kept ${MB(late.tc.b)} (${late.tc.n}); `:'')+
      `renderer PSS ${MB(r*1024)}; JS heap ${MB(late.heap)}`+(errs.length?'; ERRORS '+JSON.stringify(errs.slice(0,2)):''));
    if(sh&&process.env.MEMSH_FILES)console.log('  files: '+files.sort().join(' '));
    await b.close();await srv.close();}})();
