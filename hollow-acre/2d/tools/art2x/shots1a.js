/* Phase 1a in-game check: the player's 2x base body drawn by the game itself (?hd=1): the character maker composes the
   sheets from the layers, recolours them, and drawSpr lays each frame into the 2x view. Captures every clip and facing
   (the plain body: no hair, clothes or shoes), the tool swings, a darker skin tone, and the world by day and by night on a
   desktop and a phone.
   Usage: node shots1a.js <url of the test build> <out dir>  */
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const url = process.argv[2] || 'http://localhost:8766/test2d_rel367.html', OUT = process.argv[3] || 'shots1a';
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
  return {ctx, pg, errs, ev: c => pg.evaluate(c => __game.ev(c), c)};
}
const save = (file, dataUrl) => fs.writeFileSync(path.join(OUT, file), Buffer.from(dataUrl.split(',')[1], 'base64'));
// draw a block of frames with the game's drawSpr into the 2x view, read it back as a PNG
const grid = (name, clip, dirs, n, bg) => `(()=>{S.paused=true;const k=HD.k,m=SPR['${name}'];const dirs=${JSON.stringify(dirs)};
  const G=24,Wd=${n}*m.fw,Hd=dirs.length*(m.fh+G);ctx2.setTransform(k,0,0,k,0,0);ctx2.fillStyle='${bg}';ctx2.fillRect(0,0,Wd,Hd);
  dirs.forEach((d,j)=>{for(let f=0;f<${n};f++){const ox=f*m.fw,oy=j*(m.fh+G)+G,T='${clip}'==='thrust'&&m.tool;let tb=null;if(T)tb=toolOverlay(ctx2,'${name}',d,f,ox,oy,'back');drawSpr('${name}',ox+m.ax,oy+m.ay,'${clip}',d,f);if(T){const tf=toolOverlay(ctx2,'${name}',d,f,ox,oy,'front');fistOverlay(ctx2,'${name}',d,f,ox,oy);try{hitFx(ctx2,m.toolKind,tf||tb,f);}catch(e){}}}});
  const c=document.createElement('canvas');c.width=Wd*k;c.height=Hd*k;c.getContext('2d').drawImage(view,0,0,Wd*k,Hd*k,0,0,Wd*k,Hd*k);
  return c.toDataURL();})()`;
(async () => {
  const b = await chromium.launch();
  const D = await open(b, {viewport: {width: 1280, height: 720}, deviceScaleFactor: 1});
  const look = await D.ev(`(()=>{const w=S.look.w;const was=JSON.stringify(w.it);w.it.hair='bald';if(!window.__wdl){window.__wdl=wdLayers;wdLayers=function(w,t){return window.__wdl(w,t).filter(x=>x.kind==='base'||x.kind==='toolf');};}applyLook();return {was,hdRows:HD.spr.farmer&&Object.keys(HD.spr.farmer.rowmap).length,k:HD.k};})()`);
  console.log('look cleared (body only):', JSON.stringify(look));
  await D.pg.waitForTimeout(800);
  const clips = [['walk', 9], ['run', 9], ['idle', 4], ['thrust', 8], ['slash', 6], ['spellcast', 7], ['sit', 4]];
  for (const [clip, n] of clips) save(`body_${clip}.png`, await D.ev(grid('farmer', clip, ['N', 'W', 'S', 'E'], n, '#4e4a34')));
  save('body_hurt.png', await D.ev(grid('farmer', 'hurt', ['S'], 6, '#4e4a34')));
  for (const t of ['axe', 'hoe', 'pick', 'can', 'rod']) {
    const ok = await D.ev(`!!SPR['farmer_${t}']`);
    if (ok) save(`tool_${t}.png`, await D.ev(grid('farmer_' + t, 'thrust', ['N', 'W', 'S', 'E'], 8, '#4e4a34')));
  }
  // every upgrade grade: the W swing and the toolbar icon (the can's grade follows its capacity, the rod's its level)
  const tiers = {axe: 3, pick: 3, hoe: 4, can: 4, rod: 4};
  for (const t in tiers) for (let lv = 1; lv <= tiers[t]; lv++) {
    const set = t === 'can' ? `S.waterMax=${[10, 20, 30, 40][lv - 1]};` : t === 'rod' ? `S.rod=${lv};` : t === 'hoe' ? `S.hoe=${lv};S.tools=S.tools||{};S.tools.hoe=${lv};` : `S.tools=S.tools||{};S.tools.${t}=${lv};`;
    await D.ev(`(()=>{${set}for(const k in GRADE_ICON)delete GRADE_ICON[k];return 1;})()`);
    save(`grade_${t}_${lv}.png`, await D.ev(grid('farmer_' + t, 'thrust', ['W', 'S'], 8, '#4e4a34')));
    save(`icon_${t}_${lv}.png`, await D.ev(`iconOf('${t}')`));
  }
  await D.ev(`(()=>{S.tools={};S.hoe=1;S.rod=1;S.waterMax=10;for(const k in GRADE_ICON)delete GRADE_ICON[k];return 1;})()`);
  // the weapons in a strike (the axe swing, the weapon you carry), and their toolbar icons
  for (const w of ['club', 'sickle', 'machete', 'blade']) {
    await D.ev(`(()=>{P.weaponSwing='${w}';P.weaponSwingT=performance.now()+1e9;return 1;})()`);
    save(`weapon_${w}.png`, await D.ev(grid('farmer_axe', 'thrust', ['N', 'W', 'S', 'E'], 8, '#4e4a34')));
    save(`icon_${w}.png`, await D.ev(`iconOf('${w === 'blade' ? 'blade' : 'it_' + w}')`));
  }
  await D.ev(`(()=>{P.weaponSwing=null;return 1;})()`);
  // the fishing line (slack and taut) and the float, in the 2x view
  save('fishing.png', await D.ev(`(()=>{S.paused=true;const k=HD.k;ctx2.setTransform(k,0,0,k,0,0);ctx2.fillStyle='#2e4a5a';ctx2.fillRect(0,0,160,70);ctx2.fillStyle='#4e4a34';ctx2.fillRect(0,0,160,26);
    fishLine(ctx2,[14,10],[70,44],false,0);fishFloat(ctx2,70,48,0,false);fishLine(ctx2,[90,10],[146,44],true,0);fishFloat(ctx2,146,48,2,false);fishFloat(ctx2,40,62,0,true);
    const c=document.createElement('canvas');c.width=160*k;c.height=70*k;c.getContext('2d').drawImage(view,0,0,160*k,70*k,0,0,160*k,70*k);return c.toDataURL();})()`));
  // recolouring: a darker skin from the character maker
  await D.ev(`(()=>{S.look.w.c.skin='#8a5434';applyLook();return 1;})()`); await D.pg.waitForTimeout(500);
  save('body_skin_dark_idle.png', await D.ev(grid('farmer', 'idle', ['N', 'W', 'S', 'E'], 4, '#4e4a34')));
  for (const [clip, n] of clips) save(`dark_${clip}.png`, await D.ev(grid('farmer', clip, ['N', 'W', 'S', 'E'], n, '#4e4a34')));
  save('dark_hurt.png', await D.ev(grid('farmer', 'hurt', ['S'], 6, '#4e4a34')));
  for (const t of ['axe', 'hoe', 'pick', 'can', 'rod']) save(`dark_tool_${t}.png`, await D.ev(grid('farmer_' + t, 'thrust', ['N', 'W', 'S', 'E'], 8, '#4e4a34')));
  await D.ev(`(()=>{S.look.w.c.skin='#f6d8c0';applyLook();return 1;})()`); await D.pg.waitForTimeout(500);
  save('body_skin_pale_idle.png', await D.ev(grid('farmer', 'idle', ['N', 'W', 'S', 'E'], 4, '#4e4a34')));
  await D.ev(`(()=>{delete S.look.w.c.skin;applyLook();S.paused=false;return 1;})()`); await D.pg.waitForTimeout(500);
  // the world: day and night, desktop
  await D.ev(`S.hour=12;1`);
  for (const k of ['KeyD', 'KeyS']) { await D.pg.keyboard.down(k); await D.pg.waitForTimeout(400); await D.pg.keyboard.up(k); }
  await D.pg.waitForTimeout(700); await D.pg.screenshot({path: path.join(OUT, 'world_day_desktop.png')});
  await D.ev(`S.hour=23.5;1`); await D.pg.waitForTimeout(1500); await D.pg.screenshot({path: path.join(OUT, 'world_night_desktop.png')});
  const pos = await D.ev(`(()=>{const p=S.p||S.player||{};return {x:p.x,y:p.y,cam:typeof cam!=='undefined'?cam:null,SCALE,VW,VH}})()`);
  fs.writeFileSync(path.join(OUT, 'pos.json'), JSON.stringify(pos));
  console.log('desktop errors:', JSON.stringify(D.errs.slice(0, 3)));
  await D.ctx.close();
  // phone 390x844 (scale 3: the odd case)
  const P = await open(b, {viewport: {width: 390, height: 844}, deviceScaleFactor: 3, isMobile: true, hasTouch: true});
  await P.ev(`(()=>{S.look.w.it.hair='bald';if(!window.__wdl){window.__wdl=wdLayers;wdLayers=function(w,t){return window.__wdl(w,t).filter(x=>x.kind==='base'||x.kind==='toolf');};}applyLook();S.hour=12;return 1;})()`); await P.pg.waitForTimeout(900);
  await P.pg.screenshot({path: path.join(OUT, 'world_day_phone.png')});
  await P.ev(`S.hour=23.5;1`); await P.pg.waitForTimeout(1500); await P.pg.screenshot({path: path.join(OUT, 'world_night_phone.png')});
  console.log('phone errors:', JSON.stringify(P.errs.slice(0, 3)), 'k', await P.ev('HD.k'), 'SCALE', await P.ev('SCALE'));
  await P.ctx.close(); await b.close();
})();
