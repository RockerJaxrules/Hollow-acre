/* Frame time with the 2x path off and on. For each screen (a phone: 390x844 at 3 screen pixels per CSS pixel, a mobile browser,
   with the CPU slowed 4x like a mid-range phone and not slowed; desktops at 1280x720 and 1920x1080), it starts a game, stands on the farm by day and then
   at night, and measures for a few seconds: the time between frames (what the player feels) and the time the game's render()
   takes, each as a mean and a 95th percentile, in milliseconds.
   Usage: node perf.js <url of a readable build> [seconds per measure] [only screens whose name has this]      Prints one line per screen, mode and time of day. */
const {chromium,devices}=require('playwright');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html',SECS=+(process.argv[3]||5);
const PH=Object.assign({},devices['iPhone 13'],{viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true});
const SCREENS=[['phone 390x844 cpu/4',PH,4],['phone 390x844',PH,1],['desktop 1280x720',{viewport:{width:1280,height:720},deviceScaleFactor:1},1],['desktop 1920x1080',{viewport:{width:1920,height:1080},deviceScaleFactor:1},1]];
const q=(a,p)=>{const s=[...a].sort((x,y)=>x-y);return s[Math.min(s.length-1,Math.floor(s.length*p))]||0;},mean=a=>a.reduce((x,y)=>x+y,0)/Math.max(1,a.length);
(async()=>{const b=await chromium.launch();
  for(const [name,opt,cpu] of SCREENS.filter(x=>!process.argv[4]||x[0].includes(process.argv[4])))for(const hd of [0,1]){const ctx=await b.newContext(opt);await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
    const pg=await ctx.newPage();await pg.goto(url+(hd?(url.includes('?')?'&':'?')+'hd=1':''),{timeout:120000});
    await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
    await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});await pg.waitForTimeout(2500);
    const cdp=await ctx.newCDPSession(pg);if(cpu>1)await cdp.send('Emulation.setCPUThrottlingRate',{rate:cpu});
    for(const hour of [12,23]){await pg.evaluate(h=>__game.ev(`S.hour=${h};S.paused=false;window.__T={r:[],f:[]};if(!window.__wrapped){window.__wrapped=1;const _r=render;render=function(){const t=performance.now();const v=_r.apply(this,arguments);__T.r.push(performance.now()-t);return v;};}1`),hour);
      await pg.waitForTimeout(1000);
      const res=await pg.evaluate(secs=>new Promise(res=>{__T.r=[];const f=[];let last=0;const t0=performance.now();const step=now=>{if(last)f.push(now-last);last=now;if(now-t0<secs*1000)requestAnimationFrame(step);else res({f,r:__T.r.slice()});};requestAnimationFrame(step);}),SECS);
      const st=await pg.evaluate(()=>__game.ev('({SCALE,k:HD.k,w:view.width,h:view.height})'));
      console.log(`${name.padEnd(20)} hd=${hd} ${hour===12?'day  ':'night'} SCALE ${st.SCALE} view ${st.w}x${st.h}: frame ${mean(res.f).toFixed(1)} ms (p95 ${q(res.f,.95).toFixed(1)}), ${(1000/mean(res.f)).toFixed(0)} fps; render ${mean(res.r).toFixed(2)} ms (p95 ${q(res.r,.95).toFixed(2)})`);}
    await ctx.close();}
  await b.close();})();
