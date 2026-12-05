/* 1a-TOOLS round 2 captures (?hd=1): every swing in WIDE cells (no tool spills into the next frame), with its target on the
   square in front (axe: a stump and a tree, pick: a rock, hoe: soil, can: soil to water), the weapons' strikes, and swings at
   night by the lantern. Usage: node shots_tools2.js <url> <out dir> */
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const url = process.argv[2] || 'http://localhost:8766/test2d_rel367.html', OUT = process.argv[3] || 'shots_tools2';
fs.mkdirSync(OUT, {recursive: true});
const hd = url + (url.includes('?') ? '&' : '?') + 'hd=1';
const save = (file, dataUrl) => fs.writeFileSync(path.join(OUT, file), Buffer.from(dataUrl.split(',')[1], 'base64'));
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
// one facing's swing, 8 frames, each in a cell 144 x 120 game px with the target on the square in front
const path_ = (name, dir, target, bg, f0 = 0) => `(()=>{S.paused=true;const k=HD.k,m=SPR['${name}'];const CW=144,CH=120,n=4,F0=${f0};
  ctx2.setTransform(k,0,0,k,0,0);ctx2.fillStyle='${bg}';ctx2.fillRect(0,0,CW*n,CH);
  for(let i=0;i<n;i++){const f=F0+i,px=i*CW+CW/2,py=CH-22,ox=px-m.ax,oy=py-m.ay;
    const tx=px+({W:-32,E:32,N:0,S:0}['${dir}']),ty=py+({W:0,E:0,N:-26,S:24}['${dir}']);
    const tgt=()=>{${target}};
    if('${dir}'!=='S')tgt();
    const tb=m.tool?toolOverlay(ctx2,'${name}','${dir}',f,ox,oy,'back'):null;drawSpr('${name}',px,py,'thrust','${dir}',f);
    let tf=null;if(m.tool){tf=toolOverlay(ctx2,'${name}','${dir}',f,ox,oy,'front');fistOverlay(ctx2,'${name}','${dir}',f,ox,oy);try{hitFx(ctx2,m.toolKind,tf||tb,f);}catch(e){}}
    if('${dir}'==='S')tgt();
    ctx2.fillStyle='rgba(0,0,0,.35)';ctx2.fillRect(i*CW+CW-1,0,1,CH);}
  const c=document.createElement('canvas');c.width=CW*n*k;c.height=CH*k;c.getContext('2d').drawImage(view,0,0,CW*n*k,CH*k,0,0,CW*n*k,CH*k);S.paused=false;return c.toDataURL();})()`;
async function row(D, file, name, dir, target) {
  const a = await D.ev(path_(name, dir, target, '#4e4a34', 0)), b2 = await D.ev(path_(name, dir, target, '#4e4a34', 4));
  save(file.replace('.png', '_a.png'), a); save(file.replace('.png', '_b.png'), b2);
}
const T = {
  axe: `drawSpr('stump_oak',tx,ty+2,'','',0);`,
  axetree: `drawSpr('tree_green',tx+({W:-6,E:6,N:0,S:0}[arguments[0]]||0),ty+2,'','',0);`,
  pick: `drawSpr('rock_1',tx,ty+2,'','',0);`,
  hoe: `ctx2.fillStyle='#3a2a1c';ctx2.fillRect(tx-14,ty-8,28,16);ctx2.fillStyle='#4e3826';ctx2.fillRect(tx-12,ty-6,24,4);`,
  can: `ctx2.fillStyle='#3a2a1c';ctx2.fillRect(tx-14,ty-8,28,16);ctx2.fillStyle='#2a1e14';ctx2.fillRect(tx-10,ty-4,20,8);`,
  rod: `ctx2.fillStyle='#2e4a5a';ctx2.fillRect(tx-40,ty-14,80,40);`,
};
(async () => {
  const b = await chromium.launch();
  const D = await open(b, {viewport: {width: 1280, height: 720}, deviceScaleFactor: 1});
  await D.ev(`(()=>{S.look.w.it.hair='bald';if(!window.__wdl){window.__wdl=wdLayers;wdLayers=function(w,t){return window.__wdl(w,t).filter(x=>x.kind==='base'||x.kind==='toolf');};}applyLook();return 1;})()`);
  await D.pg.waitForTimeout(900);
  for (const t of ['axe', 'pick', 'hoe', 'can', 'rod']) for (const d of ['W', 'E', 'S', 'N'])
    await row(D, `path_${t}_${d}.png`, 'farmer_' + t, d, T[t]);
  for (const d of ['W', 'E']) await row(D, `path_axetree_${d}.png`, 'farmer_axe', d, T.axetree.replace('arguments[0]', `'${d}'`));
  for (const w of ['club', 'sickle', 'machete', 'blade']) {
    await D.ev(`(()=>{P.weaponSwing='${w}';P.weaponSwingT=performance.now()+1e9;return 1;})()`);
    for (const d of ['W', 'S']) await row(D, `strike_${w}_${d}.png`, 'farmer_axe', d, '');
  }
  await D.ev(`(()=>{P.weaponSwing=null;return 1;})()`);
  // the pick's wind-up (frame 1) in every grade, both sides
  for (let lv = 1; lv <= 3; lv++) {
    await D.ev(`(()=>{S.tools=S.tools||{};S.tools.pick=${lv};return 1;})()`);
    for (const d of ['W', 'E']) save(`pickgrade_${lv}_${d}.png`, await D.ev(path_('farmer_pick', d, T.pick, '#4e4a34', 0)));
  }
  await D.ev(`(()=>{S.tools={};return 1;})()`);
  // night: real swings in the world by the lantern (the moonlight and the light map as the game draws them)
  await D.ev(`(()=>{S.paused=false;S.hour=23.5;return 1;})()`); await D.pg.waitForTimeout(1500);
  for (const t of ['axe', 'hoe', 'pick']) {
    for (let i = 0; i < 4; i++) {
      await D.ev(`(()=>{try{P.anim=null;startAnim('${t}',.9,null,()=>{});}catch(e){}return 1;})()`);
      await D.pg.waitForTimeout(150 + i * 170);
      await D.pg.screenshot({path: path.join(OUT, `night_${t}_${i}.png`), clip: {x: 520, y: 230, width: 240, height: 220}});
      await D.pg.waitForTimeout(700);
    }
  }
  console.log('errors:', JSON.stringify(D.errs.slice(0, 3)));
  await D.ctx.close(); await b.close();
})();
