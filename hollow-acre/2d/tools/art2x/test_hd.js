/* The 2x art path's test (flag on). Opens a readable build with ?hd=1 and checks, with the player sheet v2's data in spr/hd:
   - the view canvas has 2 pixels per game pixel at every world zoom, resolution and interface size where a game pixel covers 2 or
     more screen pixels (phone and desktop), and 1 where it covers fewer (then the 1x art is drawn);
   - the player is drawn from the player sheet v2 (pl2.js): the look's move group composed from every layer's v2 sheet for its body, and
     recoloured like the 1x sheet;
   - a v2 frame is laid in pixel for pixel (no blur) over exactly the 1x frame's box; a pose v2 has no clip for is today's 1x art, whole;
   - wardrobe378's old 2x hybrid (wdHD) is never built while v2's data is in: not at New game, not after a look change (V2_UI.md, follow-up 2);
   - the world plays, walks and goes through night and the screen effects that read the view back, with no page errors.
   Usage: node test_hd.js <url of the build> [outdir for screenshots]       Prints PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html',OUT=process.argv[3]||null;if(OUT)fs.mkdirSync(OUT,{recursive:true});
const hd=url+(url.includes('?')?'&':'?')+'hd=1';let fails=0;
const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info):''));};
// the look's v2 move group is built for the look and body the world draws
const BUILT=`(()=>{const w=S.look&&S.look.w,B=w&&PL2.built.get('farmer|move');return !!(B&&B.sig===wdSig(w)+pl2Body(w));})()`;
// counts every build of the 2x hybrid and every file it would fetch, from the title on (set before New game)
const SPY=`(()=>{if(window.__hyb)return 1;window.__hyb={build:0,need:[]};const _b=wdHDBuild;wdHDBuild=function(){__hyb.build++;return _b.apply(this,arguments);};
  const _n=hdNeed;hdNeed=function(L){for(const s of L||[])__hyb.need.push(s);return _n.apply(this,arguments);};return 1;})()`;
// what the hybrid has left: its builds, its sheets (hd:farmer...), its lazy tool builds and fists, and the legacy 2x layer files it fetches
const HYB=`(()=>{const lay=new Set(Object.values(HD.spr).filter(h=>h.layer).flatMap(h=>[h.src,hdSrcOf(h)]));
  return {builds:__hyb.build,fetched:[...new Set(__hyb.need.filter(s=>lay.has(s)))].length,sheets:Object.keys(HD.img).filter(k=>k.startsWith('hd:')).length,
    names:Object.keys(HD.spr).concat(Object.keys(HD.lazy),Object.keys(HD.fist)).filter(n=>PL2_ME.test(n)).length,kept:WDH.sheets.size,
    v2:!!pl2D(),wouldUse:wdHDPlan(S.look.w,'').length};})()`;
async function open(b,opt){const ctx=await b.newContext(opt);await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
  await pg.goto(hd,{timeout:120000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  const ev=c=>pg.evaluate(c=>__game.ev(c),c);await ev(SPY);
  await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});
  await pg.waitForFunction(c=>__game.ev(c),BUILT,{timeout:30000}).catch(()=>{});await pg.waitForTimeout(600);
  return {ctx,pg,errs,ev};}
(async()=>{const b=await chromium.launch();
  // ---- desktop 1280x720: scale 2
  const D=await open(b,{viewport:{width:1280,height:720},deviceScaleFactor:1});
  let r=await D.ev(`({on:HD.on,k:HD.k,SCALE,VW,VH,w:view.width,h:view.height,css:view.style.width})`);
  ok('desktop: 2 view pixels per game pixel',r.on&&r.k===2&&r.w===r.VW*2&&r.h===r.VH*2&&r.css==='1280px',r);
  // the move group: built for this look and body, from each layer's own v2 sheet, at the data's frame size and clip rows
  r=await D.ev(`(()=>{const d=pl2D(),w=S.look.w,G=pl2Group(w,'move'),B=PL2.built.get('farmer|move'),CL=d.groups.move.map(c=>d.clips[c]).filter(Boolean),bd=pl2Body(w);
    return {built:${BUILT},all:G.all,hl:G.hl.map(x=>x.n),own:G.hl.every(x=>x.n.endsWith('_'+bd)&&x.e.body===bd&&x.e.group==='move'),
      names:!!B&&B.names===G.hl.map(x=>x.n).join(),w:B&&B.c.width,h:B&&B.c.height,ww:Math.max(...CL.map(C=>C.n))*d.frame.fw,wh:Math.max(...CL.map(C=>C.row+d.facings.length))*d.frame.fh,cur:__pl2.cur()};})()`);
  ok('player drawn from the player sheet v2: the move group composed for this look and body from every layer\'s v2 sheet',
    r.built&&r.all&&r.hl.length>=4&&r.own&&r.names&&r.w===r.ww&&r.h===r.wh&&!!r.cur,r);
  // ---- no 2x hybrid: the old composer never ran from the title on, nor after a change of hair and body (it would have: wouldUse > 0)
  const h0=await D.ev(HYB);
  r=await D.ev(`(async()=>{const w=S.look.w,keep=JSON.stringify(w),kb=S.look.body,hair=WD.reg.find(e=>e.pos==='hair'&&e.layer&&e.id!==w.it.hair&&HD.spr[e.layer]);
    w.it.hair=hair.id;S.look.body=S.look.body==='f'?'m':'f';applyLook();const t0=performance.now();while(performance.now()-t0<20000&&!${BUILT})await new Promise(r=>setTimeout(r,100));
    await wdHDReady();await new Promise(r=>setTimeout(r,1500));const built=${BUILT},sig=PL2.built.get('farmer|move').sig,out=${HYB};
    Object.assign(w,JSON.parse(keep));S.look.body=kb;applyLook();return Object.assign(out,{built,sig,hair:hair.id});})()`);
  ok('with v2\'s data in, wardrobe378\'s 2x hybrid is never built: New game, then a look change (hair and body)',
    [h0,r].every(x=>x.v2&&x.wouldUse>0&&x.builds===0&&x.fetched===0&&x.sheets===0&&x.names===0&&x.kept===0)&&r.built,{newGame:h0,lookChange:r});
  await D.pg.waitForFunction(c=>__game.ev(c),BUILT,{timeout:30000}).catch(()=>{});
  // draw one frame by itself on a flat colour, read it back in view pixels and compare with the v2 sheet and with today's 1x art
  r=await D.ev(`(async()=>{const X=200,Y=150,k=HD.k,m=SPR.farmer,d=pl2D(),F=d.frame,C=d.clips.idle,fi=d.facings.indexOf('S');S.paused=true;PL2.skip=null;
    const B=PL2.built.get('farmer|move').c,ox=Math.round(X-F.ax/2),oy=Math.round(Y-F.ay/2);
    const shot=(clip,f)=>{ctx2.fillStyle='#ff00ff';ctx2.fillRect(X-40,Y-80,80,100);drawSpr('farmer',X,Y,clip,'S',f);return ctx2.getImageData((X-m.ax)*k,(Y-m.ay)*k,m.fw*k,m.fh*k).data;};
    const box=d=>{let x0=1e9,y0=1e9,x1=-1,y1=-1;const W=m.fw*k;for(let i=0;i<d.length;i+=4){if(d[i]===255&&d[i+1]===0&&d[i+2]===255)continue;const p=i>>2,x=p%W,y=(p/W)|0;x0=Math.min(x0,x);y0=Math.min(y0,y);x1=Math.max(x1,x);y1=Math.max(y1,y);}return [x0,y0,x1,y1];};
    const blocks=d=>{const W=m.fw*k;let n=0;for(let y=0;y<m.fh;y++)for(let x=0;x<m.fw;x++){const i=((2*y)*W+2*x)*4;for(const j of [i+4,i+W*4,i+W*4+4])if(d[j]!==d[i]||d[j+1]!==d[i+1]||d[j+2]!==d[i+2]){n++;break;}}return n;};
    const drawn=d=>{let n=0;for(let i=0;i<d.length;i+=4)if(!(d[i]===255&&d[i+1]===0&&d[i+2]===255))n++;return n;};
    // (today's idle frame 1 is v2's idle frame 1: pl2Map)
    const a=shot('idle',1),H=B.getContext('2d').getImageData(1*F.fw,(C.row+fi)*F.fh,F.fw,F.fh).data,at=[(ox-(X-m.ax))*k,(oy-(Y-m.ay))*k];let same=0,diff=0;
    for(let y=0;y<F.fh;y++)for(let x=0;x<F.fw;x++){const vx=x+at[0],vy=y+at[1];if(vx<0||vy<0||vx>=m.fw*k||vy>=m.fh*k){if(H[(y*F.fw+x)*4+3])diff++;continue;}
      const i=(vy*m.fw*k+vx)*4,j=(y*F.fw+x)*4,exp=H[j+3]===255?[H[j],H[j+1],H[j+2]]:H[j+3]===0?[255,0,255]:null;if(!exp)continue;if(a[i]===exp[0]&&a[i+1]===exp[1]&&a[i+2]===exp[2])same++;else diff++;}
    const hdBox=box(a),hdBlocks=blocks(a);const P2=HD.pl2;HD.pl2=null;const b1=shot('idle',1);HD.pl2=P2;const oneBox=box(b1),oneBlocks=blocks(b1);
    // a pose v2 has no clip for (today's thrust): today's 1x art, whole
    PL2.skip=null;const t=shot('thrust',2),thrustBlocks=blocks(t),thrustDrawn=drawn(t);
    // the character maker's colours reach it: with a dark skin chosen, none of the default skin's tones are left in the idle rows
    const SK=new Set(lookRamp(LOOK_BASE.skin).concat(wdRamp2(LOOK_BASE.skin,'skin')).map(c=>c[0]<<16|c[1]<<8|c[2])),w=S.look.w;
    const fresh=async()=>{applyLook();const t0=performance.now();while(performance.now()-t0<20000){const c=pl2Get('farmer',w,'move',true);if(c&&${BUILT})return c;await new Promise(r=>setTimeout(r,50));}return null;};
    const skinPx=c=>{if(!c)return -1;const Q=c.getContext('2d').getImageData(0,C.row*F.fh,c.width,d.facings.length*F.fh).data;let n=0;for(let i=0;i<Q.length;i+=4)if(Q[i+3]===255&&SK.has(Q[i]<<16|Q[i+1]<<8|Q[i+2]))n++;return n;};
    const was=w.c.skin,before=skinPx(await fresh());w.c.skin='#5e3a26';const after=skinPx(await fresh());w.c.skin=was;const back=skinPx(await fresh());
    S.paused=false;return {same,diff,hdBox,oneBox,hdBlocks,oneBlocks,thrustBlocks,thrustDrawn,before,after,back,skin:was};})()`);
  ok('v2 frame laid in pixel for pixel, no blur',r.diff===0&&r.same>12000,{same:r.same,diff:r.diff});
  ok('v2 frame stands where the 1x frame does: inside its box, feet on the same row',r.hdBox[0]>=0&&r.hdBox[1]>=0&&r.hdBox[2]<96&&Math.abs(r.hdBox[3]-r.oneBox[3])<=2,{v2:r.hdBox,x1:r.oneBox});
  ok('v2 frame has detail finer than a game pixel',r.hdBlocks>10&&r.oneBlocks===0,{v2:r.hdBlocks,x1:r.oneBlocks});
  ok('a pose v2 has no clip for is today\'s 1x art, whole',r.thrustBlocks===0&&r.thrustDrawn>500,{blocks:r.thrustBlocks,drawn:r.thrustDrawn});
  ok('v2 sheet recoloured by the character maker (skin)',r.before>1000&&r.after===0&&r.back===r.before,{before:r.before,dark:r.after,back:r.back});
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
  await M.pg.waitForTimeout(500);
  r=await M.ev(`({SCALE,k:HD.k,w:view.width,h:view.height,VW,VH,v2:${BUILT},cur:__pl2.cur(),hyb:${HYB}})`);
  ok('phone: scale 3, 2 view pixels per game pixel, player drawn from v2, no 2x hybrid',r.SCALE===3&&r.k===2&&r.w===r.VW*2&&r.h===r.VH*2&&r.v2&&!!r.cur&&r.hyb.builds===0&&r.hyb.sheets===0,r);
  await M.pg.waitForTimeout(1500);if(OUT)await M.pg.screenshot({path:path.join(OUT,'hd_phone.png')});
  ok('phone plays with no page errors',M.errs.length===0,M.errs.slice(0,3));
  await b.close();console.log(fails?`${fails} FAILED`:'ALL PASS');process.exit(fails?1:0);})();
