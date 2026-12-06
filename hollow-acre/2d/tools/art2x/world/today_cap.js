/* today_cap.js: captures TODAY's tilled squares from the running game (soilTile, exactly as the game paints them) for the
   W0 side by side, and two in-game shots of today's farm. Usage (from this folder, a test build served on 8766):
   node today_cap.js '<json list of [i,j,up,dn,lf,rt,wet]>'   -> today_soil/<i>_<j>.png */
const {chromium} = require('playwright'); const fs = require('fs');
const url = 'http://localhost:8766/test2d_rel367.html?hd=1';
const tiles = JSON.parse(process.argv[2]);   // [[i,j,up,dn,lf,rt,wet],...]
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({viewport: {width: 1280, height: 720}, deviceScaleFactor: 1});
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/, r => r.abort());
  const pg = await ctx.newPage(); pg.on('pageerror', e => console.log('ERR', String(e.message).slice(0,200)));
  await pg.goto(url, {timeout: 120000});
  await pg.waitForFunction(() => window.__game && __game.S && __game.S.mode === 'title' && !document.getElementById('loadScr'), null, {timeout: 150000});
  await pg.click('#begin'); await pg.waitForTimeout(700); await pg.click('#cGo'); await pg.waitForTimeout(900);
  await pg.evaluate(() => { try { __game.skip(); } catch (e) {} });
  await pg.waitForTimeout(1500);
  fs.mkdirSync('today_soil', {recursive: true});
  for (const [i,j,up,dn,lf,rt,wet] of tiles) {
    const d = await pg.evaluate(a => __game.ev(`(()=>{const c=soilTile(${a.join(',')});return c.toDataURL();})()`), [i,j,!!up,!!dn,!!lf,!!rt,!!wet]);
    fs.writeFileSync(`today_soil/${i}_${j}.png`, Buffer.from(d.split(',')[1], 'base64'));
  }
  // today's farm in the game: by the cabin, noon, the HUD hidden
  await pg.evaluate(() => __game.ev(`(()=>{P.x=2.5;P.z=-4.2;P.dir='S';S.hour=12;S.paused=false;for(const e of document.querySelectorAll('body > div'))if(e.id!=='game'&&!e.querySelector('canvas'))e.style.visibility='hidden';return 1;})()`));
  await pg.waitForTimeout(2500);
  await pg.screenshot({path: 'today_ingame_day.png'});
  await pg.evaluate(() => __game.ev(`S.hour=22.5;1`));
  await pg.waitForTimeout(3500);
  await pg.screenshot({path: 'today_ingame_night.png'});
  await b.close();
})();
