/* The smoke test: open a readable (non-mangled) build, wait for the title, start a new game, skip the intro, play two seconds
   and print one line: state [<people placed>, <in play>, <the world is drawn>] and every page error, e.g.
     state [32,true,true] ERR []
   Two runs of the same build print the same line; a release prints the same line as the build before it.
   Usage: node smoke.js <url of the build> [w h] [--mobile]      (needs playwright; the build served over http)
   Extra query flags go on the url, e.g. ...test2d.html?hd=1 */
const {chromium}=require('playwright');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html';
const nums=process.argv.slice(3).filter(a=>/^\d+$/.test(a)).map(Number),W=nums[0]||1280,H=nums[1]||720,MOB=process.argv.includes('--mobile');
(async()=>{const b=await chromium.launch();
  const ctx=await b.newContext(MOB?{viewport:{width:W,height:H},deviceScaleFactor:3,isMobile:true,hasTouch:true}:{viewport:{width:W,height:H},deviceScaleFactor:1});
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage();const errs=[];
  pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
  pg.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|net::ERR|favicon|fonts\.g|WebSocket/.test(m.text()))errs.push('console: '+m.text().slice(0,200));});
  await pg.goto(url,{timeout:120000});
  await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);
  await pg.evaluate(()=>{try{__game.skip();}catch(e){}});
  // (after the skip the fade takes as long as the machine needs: asked again until the game is in play and drawn, 25 s at most; what is printed is the last answer)
  let st;for(let i=0;i<50;i++){await pg.waitForTimeout(500);st=await pg.evaluate(()=>__game.ev(`(()=>{const d=ctx2.getImageData(0,0,view.width,view.height).data;const seen=new Set();for(let i=0;i<d.length;i+=4*97)seen.add(d[i]<<16|d[i+1]<<8|d[i+2]);
    return [npcs.length,S.mode==='play',seen.size>20];})()`));if(st[0]&&st[1]&&st[2]&&i>2)break;}
  console.log('state',JSON.stringify(st),'ERR',JSON.stringify(errs));await b.close();})();
