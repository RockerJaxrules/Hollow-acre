/* Phase 1b in-game check: the player's 2x hair drawn by the game itself (?hd=1). The character maker composes the base body and
   the hair (no clothes, so the hair is judged on the bare 2x body), recolours it, and drawSpr lays each frame into the 2x view.
   Captures, per body and style: idle and walk in every facing, the hoe (the plain sheet's swing rows) and the axe (the hair's
   own tool sheet); the world by day and at night around the player; every hair colour and every second-colour dye; a phone.
   Usage: node shots1b.js <url of the test build> <out dir> <style,style,...> */
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const url = process.argv[2] || 'http://localhost:8766/test2d_rel367.html', OUT = process.argv[3] || 'shots1b';
const STYLES = (process.argv[4] || 'short').split(',');
fs.mkdirSync(OUT, {recursive: true});
const hd = url + (url.includes('?') ? '&' : '?') + 'hd=1';
async function open(b, opt) {
  const ctx = await b.newContext(opt);
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/, r => r.abort());
  const pg = await ctx.newPage(); const errs = []; pg.on('pageerror', e => errs.push(String(e.message).slice(0, 200)));
  await pg.goto(hd, {timeout: 120000});
  await pg.waitForFunction(() => window.__game && __game.S && __game.S.mode === 'title' && !document.getElementById('loadScr'), null, {timeout: 150000});
  await pg.click('#begin'); await pg.waitForTimeout(700); await pg.click('#cGo'); await pg.waitForTimeout(900);
  await pg.evaluate(() => { try { __game.skip(); } catch (e) {} });
  await pg.waitForFunction(() => __game.ev('!!(HD.spr.farmer&&HD.img["hd:farmer"])'), null, {timeout: 30000}).catch(() => {});
  await pg.waitForTimeout(600);
  const ev = c => pg.evaluate(c => __game.ev(c), c);
  // the body and the hair only
  await ev(`(()=>{if(!window.__wdl){window.__wdl=wdLayers;wdLayers=function(w,t){return window.__wdl(w,t).filter(x=>x.kind==='base'||x.kind==='hair'||x.kind==='toolf');};}return 1;})()`);
  return {ctx, pg, errs, ev};
}
const save = (file, dataUrl) => fs.writeFileSync(path.join(OUT, file), Buffer.from(dataUrl.split(',')[1], 'base64'));
const grid = (name, clip, dirs, n, bg) => `(()=>{S.paused=true;const k=HD.k,m=SPR['${name}'];const dirs=${JSON.stringify(dirs)};
  const G=24,Wd=${n}*m.fw,Hd=dirs.length*(m.fh+G);ctx2.setTransform(k,0,0,k,0,0);ctx2.fillStyle='${bg}';ctx2.fillRect(0,0,Wd,Hd);
  dirs.forEach((d,j)=>{for(let f=0;f<${n};f++){const ox=f*m.fw,oy=j*(m.fh+G)+G,T='${clip}'==='thrust'&&m.tool;let tb=null;if(T)tb=toolOverlay(ctx2,'${name}',d,f,ox,oy,'back');drawSpr('${name}',ox+m.ax,oy+m.ay,'${clip}',d,f);if(T){toolOverlay(ctx2,'${name}',d,f,ox,oy,'front');fistOverlay(ctx2,'${name}',d,f,ox,oy);}}});
  const c=document.createElement('canvas');c.width=Wd*k;c.height=Hd*k;c.getContext('2d').drawImage(view,0,0,Wd*k,Hd*k,0,0,Wd*k,Hd*k);
  return c.toDataURL();})()`;
async function setLook(D, js) {
  await D.ev(`(()=>{const w=S.look.w;${js};applyLook();return 1;})()`);
  await D.pg.waitForFunction(() => __game.ev('!WD.pend||!WD.pend.__busy'), null, {timeout: 5000}).catch(() => {});
  await D.pg.waitForTimeout(450);
}
const BG = '#4e4a34';
(async () => {
  const b = await chromium.launch();
  const D = await open(b, {viewport: {width: 1280, height: 720}, deviceScaleFactor: 1});
  const WORLD_ONLY = !!process.env.WORLD_ONLY;
  for (const body of WORLD_ONLY ? [] : ['m', 'f']) {
    for (const st of STYLES) {
      await setLook(D, `S.look.body='${body}';delete w.it.dye;delete w.c.hair;w.it.hair='${st}'`);
      const rows = await D.ev(`(()=>{const h=HD.spr.farmer;return h?Object.keys(h.rowmap).length:0})()`);
      save(`idle_${body}_${st}.png`, await D.ev(grid('farmer', 'idle', ['S', 'W', 'N', 'E'], 1, BG)));
      save(`walk_${body}_${st}.png`, await D.ev(grid('farmer', 'walk', ['N', 'W', 'S', 'E'], 9, BG)));
      save(`hoe_${body}_${st}.png`, await D.ev(grid('farmer_hoe', 'thrust', ['N', 'W', 'S', 'E'], 8, BG)));
      save(`axe_${body}_${st}.png`, await D.ev(grid('farmer_axe', 'thrust', ['N', 'W', 'S', 'E'], 8, BG)));
      console.log(body, st, 'rows at 2x:', rows);
    }
  }
  // every hair colour (the creator's swatches) and every dye, on two styles per body
  const COLS = await D.ev('LOOK_OPTS.hair');
  const DYES = ['tips', 'ombre', 'roots', 'streak', 'highlights', 'under', 'split', 'fringe'];
  for (const body of WORLD_ONLY ? [] : ['m', 'f']) for (const st of [STYLES[0], STYLES[Math.min(3, STYLES.length - 1)]]) {
    for (let i = 0; i < COLS.length; i++) {
      await setLook(D, `S.look.body='${body}';w.it.hair='${st}';delete w.it.dye;w.c.hair='${COLS[i]}'`);
      save(`col_${body}_${st}_${i}.png`, await D.ev(grid('farmer', 'idle', ['S', 'W', 'N', 'E'], 1, BG)));
    }
    for (const dy of DYES) {
      await setLook(D, `S.look.body='${body}';w.it.hair='${st}';w.c.hair='#3a2416';w.it.dye='${dy}';w.c.hair2='#d8a24a'`);
      save(`dye_${body}_${st}_${dy}.png`, await D.ev(grid('farmer', 'idle', ['S', 'W', 'N', 'E'], 1, BG)));
    }
  }
  // the world, day and night, around the player
  await D.ev(`(()=>{S.paused=false;window.__p0={x:P.x,z:P.z};return 1;})()`);
  for (const body of ['m', 'f']) for (const st of STYLES) {
    await setLook(D, `S.look.body='${body}';delete w.it.dye;delete w.c.hair;w.it.hair='${st}';P.x=__p0.x;P.z=__p0.z;P.dir='S';P.clip='idle'`);
    await D.ev(`S.hour=12;1`); await D.pg.waitForTimeout(500);
    await D.pg.screenshot({path: path.join(OUT, `day_${body}_${st}.png`), clip: {x: 588, y: 336, width: 104, height: 124}});
    await D.ev(`S.hour=22.5;P.x=__p0.x;P.z=__p0.z;P.dir='S';1`); await D.pg.waitForTimeout(900);
    await D.pg.screenshot({path: path.join(OUT, `night_${body}_${st}.png`), clip: {x: 588, y: 336, width: 104, height: 124}});
    await D.ev(`S.hour=22.5;P.x=__p0.x;P.z=__p0.z;P.dir='N';1`); await D.pg.waitForTimeout(500);
    await D.pg.screenshot({path: path.join(OUT, `nightN_${body}_${st}.png`), clip: {x: 588, y: 336, width: 104, height: 124}});
    // moonlight only: a full moon on a clear night, the lantern dry (its oil at 0) and the eyes adjusted; then all put back
    await D.ev(`(()=>{if(!window.__dom){window.__dom=typeof dayOfMonth==='function'?dayOfMonth:null;window.__rain=typeof rainDay==='function'?rainDay:null;}try{dayOfMonth=()=>14;rainDay=()=>false;}catch(e){}S.storm=false;window.__fuel=S.fuel;S.fuel=0;S.hour=22.5;P.x=__p0.x;P.z=__p0.z;P.dir='S';return 1;})()`); await D.pg.waitForTimeout(7000);
    await D.pg.screenshot({path: path.join(OUT, `moon_${body}_${st}.png`), clip: {x: 588, y: 336, width: 104, height: 124}});
    await D.ev(`(()=>{S.fuel=window.__fuel||1;try{if(window.__dom)dayOfMonth=window.__dom;if(window.__rain)rainDay=window.__rain;}catch(e){}return 1;})()`);
  }
  await D.pg.screenshot({path: path.join(OUT, 'world_night_desktop.png')});
  await D.ev(`S.hour=12;1`); await D.pg.waitForTimeout(600); await D.pg.screenshot({path: path.join(OUT, 'world_day_desktop.png')});
  console.log('desktop errors:', JSON.stringify(D.errs.slice(0, 3)));
  await D.ctx.close();
  const P = await open(b, {viewport: {width: 390, height: 844}, deviceScaleFactor: 3, isMobile: true, hasTouch: true});
  for (const body of ['m', 'f']) {
    await setLook(P, `S.look.body='${body}';w.it.hair='${STYLES[Math.min(3, STYLES.length - 1)]}';S.hour=12;S.paused=false`); await P.pg.waitForTimeout(700);
    await P.pg.screenshot({path: path.join(OUT, `world_day_phone_${body}.png`)});
    await P.ev(`S.hour=23.5;1`); await P.pg.waitForTimeout(1300); await P.pg.screenshot({path: path.join(OUT, `world_night_phone_${body}.png`)});
  }
  console.log('phone errors:', JSON.stringify(P.errs.slice(0, 3)), 'k', await P.ev('HD.k'), 'SCALE', await P.ev('SCALE'));
  await P.ctx.close(); await b.close();
})();
