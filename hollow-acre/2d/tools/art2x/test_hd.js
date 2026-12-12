/* The 2x art path's test (flag on). Opens a readable build with ?hd=1 and checks, with the placeholder 2x body layer in spr/hd:
   - the view canvas has 2 pixels per game pixel at every world zoom, resolution and interface size where a game pixel covers 2 or
     more screen pixels (phone and desktop), and 1 where it covers fewer (then the 1x art is drawn);
   - the player's rows are composed at 2x wherever a layer of the look has 2x art (the other layers doubled), recoloured like the 1x sheet;
   - a 2x frame is laid in pixel for pixel (no blur) over exactly the 1x frame's box; a row with no 2x art falls back to the 1x art;
   - the world plays, walks and goes through night and the screen effects that read the view back, with no page errors.
   Usage: node test_hd.js <url of the build> [outdir for screenshots]       Prints PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html',OUT=process.argv[3]||null;if(OUT)fs.mkdirSync(OUT,{recursive:true});
const hd=url+(url.includes('?')?'&':'?')+'hd=1';let fails=0;
const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info):''));};
async function open(b,opt){const ctx=await b.newContext(opt);await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
  await pg.goto(hd,{timeout:120000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});
  await pg.waitForFunction(()=>__game.ev('!!(HD.spr.farmer&&HD.img["hd:farmer"])'),null,{timeout:30000}).catch(()=>{});await pg.waitForTimeout(600);
  const ev=c=>pg.evaluate(c=>__game.ev(c),c);return {ctx,pg,errs,ev};}
(async()=>{const b=await chromium.launch();
  // ---- desktop 1280x720: scale 2
  const D=await open(b,{viewport:{width:1280,height:720},deviceScaleFactor:1});
  let r=await D.ev(`({on:HD.on,k:HD.k,SCALE,VW,VH,w:view.width,h:view.height,rows:HD.spr.farmer&&Object.keys(HD.spr.farmer.rowmap).map(Number),cw:HD.img['hd:farmer']&&HD.img['hd:farmer'].width,ch:HD.img['hd:farmer']&&HD.img['hd:farmer'].height,css:view.style.width})`);
  ok('desktop: 2 view pixels per game pixel',r.on&&r.k===2&&r.w===r.VW*2&&r.h===r.VH*2&&r.css==='1280px',r);
  const want=await D.ev(`JSON.stringify([...new Set(wdLayers(S.look.w,'').flatMap(L=>{const b=wdBodyOf(S.look.w),n=b&&HD.spr[L.name+'_'+b]?L.name+'_'+b:L.name;return HD.spr[n]?HD.spr[n].rows:[];}))].sort((a,b)=>a-b))`);
  ok('player composed at 2x in every row a 2x layer has',JSON.stringify(r.rows)===want&&r.cw===864&&r.ch===128*r.rows.length,{rows:r.rows.length,want:JSON.parse(want).length,w:r.cw,h:r.ch});
  // draw one frame by itself on a flat colour, read it back in view pixels and compare with the sheets. These are today's 2x path's
  // checks: the player sheet v2 is set aside while they run (since P1g batch 2 the default look has v2 art, and drawSpr would hand
  // the farmer to pl2.js)
  r=await D.ev(`(async()=>{const X=200,Y=150,k=HD.k,m=SPR.farmer;S.paused=true;const P2=HD.pl2;HD.pl2=null;
    const shot=(clip,f)=>{ctx2.fillStyle='#ff00ff';ctx2.fillRect(X-40,Y-80,80,100);drawSpr('farmer',X,Y,clip,'S',f);return ctx2.getImageData((X-m.ax)*k,(Y-m.ay)*k,m.fw*k,m.fh*k).data;};
    const box=d=>{let x0=1e9,y0=1e9,x1=-1,y1=-1;const W=m.fw*k;for(let i=0;i<d.length;i+=4){if(d[i]===255&&d[i+1]===0&&d[i+2]===255)continue;const p=i>>2,x=p%W,y=(p/W)|0;x0=Math.min(x0,x);y0=Math.min(y0,y);x1=Math.max(x1,x);y1=Math.max(y1,y);}return [x0,y0,x1,y1];};
    const blocks=d=>{const W=m.fw*k;let n=0;for(let y=0;y<m.fh;y++)for(let x=0;x<m.fw;x++){const i=((2*y)*W+2*x)*4;for(const j of [i+4,i+W*4,i+W*4+4])if(d[j]!==d[i]||d[j+1]!==d[i+1]||d[j+2]!==d[i+2]){n++;break;}}return n;};
    const a=shot('idle',1);const H=HD.img['hd:farmer'].getContext('2d').getImageData(96,HD.spr.farmer.rowmap[10]*128,96,128).data;let same=0,diff=0;
    for(let i=0;i<a.length;i+=4){const exp=H[i+3]===255?[H[i],H[i+1],H[i+2]]:H[i+3]===0?[255,0,255]:null;if(!exp)continue;if(a[i]===exp[0]&&a[i+1]===exp[1]&&a[i+2]===exp[2])same++;else diff++;}
    const hdBox=box(a),hdBlocks=blocks(a);const s=HD.spr.farmer;delete HD.spr.farmer;const b1=shot('idle',1);HD.spr.farmer=s;const oneBox=box(b1),oneBlocks=blocks(b1);
    const rm=HD.spr.farmer.rowmap,keep=rm[2];delete rm[2];const w=shot('walk',2),walkBlocks=blocks(w);if(keep!==undefined)rm[2]=keep;
    // the character maker's colours reach it: with a dark skin chosen, none of the layer's own light skin tones are left
    const B=new Set(lookRamp(LOOK_BASE.skin).map(c=>c[0]<<16|c[1]<<8|c[2]));   // the skin ramp the layers are drawn in
    const skinPx=()=>{const Q=HD.img['hd:farmer'].getContext('2d').getImageData(0,0,864,512).data;let n=0;for(let i=0;i<Q.length;i+=4)if(Q[i+3]===255&&B.has(Q[i]<<16|Q[i+1]<<8|Q[i+2]))n++;return n;};
    const before=skinPx(),was=S.look.w.c.skin;S.look.w.c.skin='#5e3a26';applyLook();await wdHDReady();const after=skinPx();S.look.w.c.skin=was;applyLook();await wdHDReady();const back=skinPx();
    HD.pl2=P2;S.paused=false;return {same,diff,hdBox,oneBox,hdBlocks,oneBlocks,walkBlocks,before,after,back};})()`);
  ok('2x frame laid in pixel for pixel, no blur',r.diff===0&&r.same>12000,{same:r.same,diff:r.diff});
  ok('2x frame stands where the 1x frame does: inside its box, feet on the same row',r.hdBox[0]>=0&&r.hdBox[1]>=0&&r.hdBox[2]<96&&Math.abs(r.hdBox[3]-r.oneBox[3])<=2,{hd:r.hdBox,x1:r.oneBox});
  ok('2x frame has detail finer than a game pixel',r.hdBlocks>10&&r.oneBlocks===0,{hd:r.hdBlocks,x1:r.oneBlocks});
  ok('a row without 2x art falls back to the 1x art',r.walkBlocks===0,{walk:r.walkBlocks});
  ok('2x sheet recoloured by the character maker (skin)',r.before>1000&&r.after===0&&r.back===r.before,{before:r.before,dark:r.after,back:r.back});
  if(OUT)await D.pg.screenshot({path:path.join(OUT,'hd_desktop.png')});
  // ---- every world zoom, resolution and interface size the display menu offers, at 1920x1080 (scales 2, 3 and 4)
  await D.pg.setViewportSize({width:1920,height:1080});await D.pg.waitForTimeout(500);const rows=[];
  for(const [z,res,ui] of [['normal','auto',1],['closer','auto',1],['wider','auto',1],['normal','1280x720',1],['normal','1600x900',1],['normal','auto',1.6],['wider','1280x720',.7]]){
    rows.push(await D.ev(`(()=>{DISP.zoom='${z}';DISP.res='${res}';DISP.ui=${ui};dispApply();render(0.016,performance.now());return {z:'${z}',res:'${res}',ui:${ui},SCALE,k:HD.k,ok:view.width===VW*HD.k&&view.height===VH*HD.k&&ctx2.getTransform().a===HD.k};})()`));}
  ok('every zoom/resolution/interface size: k=2 where SCALE>=2, view sized k per game pixel',rows.every(x=>x.ok&&x.k===(x.SCALE>=2?2:1)),rows.map(x=>`${x.z}/${x.res}/ui${x.ui}:S${x.SCALE}k${x.k}`));
  await D.ev(`DISP.zoom='normal';DISP.res='auto';DISP.ui=1;dispApply();1`);
  // ---- a small window: a game pixel is one screen pixel, so the view stays 1x and the 1x art is drawn
  await D.pg.setViewportSize({width:520,height:400});await D.pg.waitForTimeout(500);
  r=await D.ev(`({SCALE,k:HD.k,w:view.width,VW})`);ok('scale 1: view stays 1x',r.SCALE===1&&r.k===1&&r.w===r.VW,r);
  await D.pg.setViewportSize({width:1280,height:720});await D.pg.waitForTimeout(500);
  // ---- play: walk about, night (the moonlight reads the view back), the mind's double vision and tearing, a dying mind's colour
  await D.ev(`S.hour=12;1`);for(const k of ['KeyD','KeyS','KeyA','KeyW']){await D.pg.keyboard.down(k);await D.pg.waitForTimeout(500);await D.pg.keyboard.up(k);}
  await D.ev(`S.hour=23.5;1`);await D.pg.waitForTimeout(1200);if(OUT)await D.pg.screenshot({path:path.join(OUT,'hd_night.png')});
  await D.ev(`M.v=8;M.tearT=2;1`);await D.pg.waitForTimeout(800);await D.ev(`M.v=100;M.tearT=0;S.hour=12;1`);
  r=await D.ev(`({k:HD.k,a:ctx2.getTransform().a})`);ok('desktop plays with no page errors',D.errs.length===0&&r.a===2,{errs:D.errs.slice(0,3),t:r.a});
  await D.ctx.close();
  // ---- phone 390x844 (3 screen pixels per CSS pixel): scale 3, the odd case
  const M=await open(b,{viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true});
  r=await M.ev(`({SCALE,k:HD.k,w:view.width,h:view.height,VW,VH,rows:HD.spr.farmer&&Object.keys(HD.spr.farmer.rowmap).length})`);
  ok('phone: scale 3, 2 view pixels per game pixel, player at 2x',r.SCALE===3&&r.k===2&&r.w===r.VW*2&&r.h===r.VH*2&&r.rows>0,r);
  await M.pg.waitForTimeout(1500);if(OUT)await M.pg.screenshot({path:path.join(OUT,'hd_phone.png')});
  ok('phone plays with no page errors',M.errs.length===0,M.errs.slice(0,3));
  await b.close();console.log(fails?`${fails} FAILED`:'ALL PASS');process.exit(fails?1:0);})();
