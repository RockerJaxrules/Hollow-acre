/* Boot memory and download of the 2x art. For a phone (390x844, 3 screen pixels per CSS pixel, a mobile browser) and a desktop
   (1280x720), with ?hd=1 off and on: it starts a game, waits for the art to settle, then reports
   - the bytes of 2x art downloaded (spr/hd/*), and how many sheets;
   - the 2x pixels held decoded (sheets, the player's composed sheets, and the composer's working copies), counted by the game;
   - the browser's own memory: the page's renderer processes' proportional set size (PSS) and the JS heap.
   Usage: node memhd.js <url of a readable build> [settle seconds]       */
const {chromium,devices}=require('playwright');const {execSync}=require('child_process');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html',SETTLE=+(process.argv[3]||8);
const PH=Object.assign({},devices['iPhone 13'],{viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true});
// the renderer processes of this run's browser (its descendants), their proportional set size (PSS: shared pages split between processes)
const fs=require('fs');const kids=root=>{const par={};for(const p of fs.readdirSync('/proc').filter(x=>/^\d+$/.test(x))){try{const s=fs.readFileSync('/proc/'+p+'/stat','utf8');par[p]=s.slice(s.lastIndexOf(')')+2).split(' ')[1];}catch(e){}}
  const out=[];const walk=q=>{for(const [p,pp] of Object.entries(par))if(pp===q){out.push(p);walk(p);}};walk(String(root));return out;};
const pss=root=>{let kb=0;for(const p of kids(root)){try{if(!/--type=renderer/.test(fs.readFileSync('/proc/'+p+'/cmdline','utf8')))continue;const m=/^Pss:\s+(\d+)/m.exec(fs.readFileSync('/proc/'+p+'/smaps_rollup','utf8'));if(m)kb+=+m[1];}catch(e){}}return kb;};
const MB=b=>(b/1048576).toFixed(1)+' MB';
(async()=>{for(const [name,opt] of [['phone 390x844',PH],['desktop 1280x720',{viewport:{width:1280,height:720},deviceScaleFactor:1}]])for(const hd of [0,1]){
    const srv=await chromium.launchServer();const b=await chromium.connect(srv.wsEndpoint());const ctx=await b.newContext(opt);await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
    const pg=await ctx.newPage();let bytes=0,n=0;pg.on('response',async r=>{if(!/\/spr\/hd\/.*\.png/.test(r.url()))return;try{const bb=await r.body();bytes+=bb.length;n++;}catch(e){}});
    await pg.goto(url+(hd?(url.includes('?')?'&':'?')+'hd=1':''),{timeout:120000});
    await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
    await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});
    await pg.waitForTimeout(SETTLE*1000);
    const st=await pg.evaluate(()=>__game.ev(`(()=>{let sheets=0,ns=0,comp=0,work=0;try{for(const [k,im] of Object.entries(HD.img)){if(!im)continue;const b=(im.width||0)*(im.height||0)*4;if(k.startsWith('hd:'))comp+=b;else{sheets+=b;ns++;}}
      for(const f of Object.values(HD.fist||{}))if(f&&f.c)comp+=f.c.width*f.c.height*4;
      if(typeof WDH!=='undefined')for(const P of WDH.ph.values()){for(const p of P)work+=p.__px.length;if(P.s)work+=P.s.length;}}catch(e){}
      return {phPeak:typeof WDH!=='undefined'?WDH.phPeak:0,peak:HD.peak||sheets,sheets,ns,comp,work,index:Object.keys(HD.spr).filter(k=>!k.startsWith('farmer')).length,heap:performance.memory?performance.memory.usedJSHeapSize:0,farmer:!!HD.spr.farmer};})()`));
    const r=pss(srv.process().pid);
    console.log(`${name.padEnd(17)} hd=${hd}: download ${MB(bytes)} (${n} sheets); decoded 2x sheets ${MB(st.sheets)} (${st.ns} of ${st.index} listed, at most ${MB(st.peak)} while composing, plus ${MB(st.phPeak)} of the composer's row copies); player composed ${MB(st.comp)}; composer copies ${MB(st.work)}; renderer PSS ${MB(r*1024)}; JS heap ${MB(st.heap)}; player 2x ${st.farmer}`);
    await b.close();await srv.close();}})();
