/* Regression checks for the fixes from the careless-player bot's report (hollow-acre/IDIOT_BOT_REPORT.md), one section each:
   1. New game over a saved farm asks first (naming the farm, Cancel chosen, Esc cancels), keeps the replaced farm, and the title
      offers "Restore previous farm" until the next morning save;
   2. Sound off and on again (five times): every sound effect plays with no error, the volume buses on the new audio context;
   3. a key let go while the code box is open isn't left held; the box's Cancel doesn't leave the game paused; nothing stays held
      when the window loses the keyboard.
   Usage: node test_idiot_fixes.js <url of a readable build> [only: 1,2,...]     PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium,devices}=require('playwright');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html',ONLY=process.argv[3]?new Set(process.argv[3].split(',')):null;
let fails=0;const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info).slice(0,300):''));};
const W=ms=>new Promise(r=>setTimeout(r,ms));
async function page(b,o){o=o||{};const ctx=o.ctx||await b.newContext(o.phone?{...devices['iPhone 13']}:{viewport:{width:1280,height:720},deviceScaleFactor:1});
  await ctx.route(/fonts\.googleapis|nostr|relay\.|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
  const ev=c=>pg.evaluate(c=>{try{return __game.ev(c);}catch(e){return {__err:e.message};}},c);
  const title=async()=>{await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});await W(400);};
  await pg.goto(url,{timeout:120000});await title();return {ctx,pg,errs,ev,title};}
// a new game, the quick way (the drive skipped), standing on the farm in the morning
async function start(P,name){await P.pg.evaluate(()=>document.getElementById('begin').click());await W(500);
  if(name!=null)await P.pg.fill('#cName',name);await P.pg.evaluate(()=>document.getElementById('cGo').click());await W(900);
  await P.pg.evaluate(()=>__game.skip());await W(1200);await P.ev('S.tut&&(S.tut.off=true);S.paused=false;S.hour=10;1');}
const vis=(P,sel)=>P.pg.evaluate(s=>{const e=document.querySelector(s);return !!(e&&e.offsetParent!==null&&!e.hidden);},sel);

(async()=>{const b=await chromium.launch();const run=n=>!ONLY||ONLY.has(String(n));
  // ---------------------------------------------------------------- 1. New game over a saved farm
  if(run(1)){const P=await page(b);await P.pg.evaluate(()=>localStorage.clear());await P.pg.reload();await P.title();
    await start(P,'<b>Ro</b>');await P.ev('S.readLetter=true;S.foundCabin=true;S.day=4;S.coins=77;saveGame(true);1');
    const key=await P.ev('SAVE_KEY');await P.pg.reload();await P.title();const old=await P.pg.evaluate(k=>localStorage.getItem(k),key);   // (as saved on the way out)
    ok('1 the title offers Continue and New game',await vis(P,'#cont')&&/New game/.test(await P.pg.evaluate(()=>document.getElementById('begin').textContent)));
    const ask=async()=>{await P.pg.click('#begin');await W(400);return P.pg.evaluate(()=>{const d=document.getElementById('askFirst');return d?{text:d.innerText,focus:document.activeElement&&document.activeElement.id,html:d.innerHTML}:null;});};
    let a=await ask();
    ok('1 New game asks first, naming the farm it replaces (day 4) and its name as text',!!a&&/replace your farm/i.test(a.text)&&/day 4/.test(a.text)&&a.text.includes('<b>Ro</b>')&&!/<b>Ro<\/b>/.test(a.html),a&&a.text);
    ok('1 Cancel is the one already chosen',a&&a.focus==='askNo',a&&a.focus);
    ok('1 the creator is not open while it asks',!(await vis(P,'#creator')));
    await P.pg.keyboard.press('Escape');await W(300);
    ok('1 Esc cancels: no box, no creator, the farm untouched',!(await vis(P,'#askFirst'))&&!(await vis(P,'#creator'))&&await P.pg.evaluate(k=>localStorage.getItem(k),key)===old);
    a=await ask();await P.pg.keyboard.press('Enter');await W(300);
    ok('1 Enter takes the chosen Cancel',!(await vis(P,'#askFirst'))&&!(await vis(P,'#creator')));
    a=await ask();await P.pg.click('#askYes');await W(500);
    ok('1 yes opens the creator and keeps the old farm one step back',await vis(P,'#creator')&&await P.pg.evaluate(k=>localStorage.getItem(k+'_prev'),key)===old);
    await P.pg.fill('#cName','Sam');await P.pg.evaluate(()=>document.getElementById('cGo').click());await W(900);await P.pg.evaluate(()=>__game.skip());await W(1200);
    await P.ev('S.tut&&(S.tut.off=true);S.readLetter=true;S.paused=false;saveGame(true);1');
    await P.pg.reload();await P.title();
    const rt=await P.pg.evaluate(()=>{const r=document.getElementById('ngRestore');return r&&r.offsetParent!==null?r.textContent:null;});
    ok('1 the title offers "Restore previous farm" with its day',/Restore previous farm · Day 4/.test(rt||''),rt);
    await P.pg.click('#ngRestore');await W(400);const ra=await P.pg.evaluate(()=>{const d=document.getElementById('askFirst');return d?d.innerText:null;});
    ok('1 restoring asks first too',/previous farm/i.test(ra||''),ra);
    await P.pg.click('#askYes');await W(800);await P.title();
    const ct=await P.pg.evaluate(()=>{const c=document.getElementById('cont');return c?c.textContent:null;});const now=await P.pg.evaluate(k=>localStorage.getItem(k),key);
    ok('1 after restoring, Continue is the old farm (day 4) and the new one is kept in its place',now===old&&/Day 4/.test(ct||'')&&!!(await P.pg.evaluate(k=>localStorage.getItem(k+'_prev'),key)),ct);
    // the next morning save of the farm in play lets the other one go
    await P.pg.click('#cont');await P.pg.waitForFunction(()=>__game.S.mode==='play',null,{timeout:20000});await W(800);await P.ev('S.paused=false;newDay();1');
    ok('1 the farm kept back is let go at the next morning save',await P.pg.waitForFunction(k=>localStorage.getItem(k+'_prev')===null&&localStorage.getItem(k+'_prev_morning')===null,key,{timeout:6000}).then(()=>true).catch(()=>false));
    ok('1 no page errors',P.errs.length===0,P.errs);await P.ctx.close();}
  // ---------------------------------------------------------------- 2. Sound off and on, five times
  if(run(2)){const P=await page(b);await start(P);await P.ev('try{SFX.coin();}catch(e){}1');await W(700);
    for(let i=0;i<5;i++){await P.ev("sndSet('off');1");await W(250);await P.ev("sndSet('on');1");await W(350);}
    const names=await P.ev('Object.keys(SFX)');const bad=[];
    for(const k of names){const r=await P.ev(`(()=>{try{SFX[${JSON.stringify(k)}](.3,.4);return null;}catch(e){return e.message;}})()`);if(r)bad.push(k+': '+r);}await W(800);
    ok(`2 after Sound off and on five times, all ${names.length} sound effects play with no error`,bad.length===0,bad.slice(0,3));
    const bus=await P.ev('["b7Music","b7Fx","b7Amb","b7Ui"].every(k=>A[k]&&A[k].context===A.ctx)&&A_out().context===A.ctx');
    ok('2 the volume buses are on the new audio context',bus===true,bus);
    ok('2 no page errors',P.errs.length===0,P.errs);await P.ctx.close();}
  // ---------------------------------------------------------------- 3. Keys and the code box
  if(run(3)){const P=await page(b);await start(P);const pos=()=>P.ev('[P.x,P.z]');
    // walking east, T opens the code box, let go in the box, Esc
    await P.pg.keyboard.down('KeyD');await W(400);await P.pg.keyboard.press('KeyT');await W(300);
    const inBox=await P.pg.evaluate(()=>document.activeElement&&document.activeElement.id);await P.pg.keyboard.up('KeyD');await W(150);await P.pg.keyboard.press('Escape');await W(300);
    let a=await pos();await W(1200);let c=await pos();
    ok('3 a key let go in the code box is let go: the player stands still after Esc',inBox==='cheatIn'&&Math.hypot(c[0]-a[0],c[1]-a[1])<.05&&(await P.ev('!!keys.KeyD'))===false,{inBox,moved:Math.hypot(c[0]-a[0],c[1]-a[1])});
    // the same, closed with the box's own Cancel
    await P.pg.keyboard.down('KeyD');await W(300);await P.pg.keyboard.press('KeyT');await W(300);await P.pg.keyboard.up('KeyD');await W(100);
    const cc=await P.pg.evaluate(()=>{const b=document.getElementById('u37cc');if(b&&b.offsetParent!==null){b.click();return true;}return false;});await W(300);
    a=await pos();await W(1000);c=await pos();const st=await P.ev('[S.paused,!!keys.KeyD]');
    ok('3 the code box\'s Cancel lets go of the keys and doesn\'t leave the game paused',cc&&Math.hypot(c[0]-a[0],c[1]-a[1])<.05&&st[0]===false&&st[1]===false,{cc,st});
    // held while the window loses the keyboard
    await P.pg.keyboard.down('KeyD');await W(200);await P.pg.evaluate(()=>window.dispatchEvent(new Event('blur')));await W(100);
    ok('3 nothing stays held when the window loses the keyboard',(await P.ev('!!keys.KeyD'))===false);await P.pg.keyboard.up('KeyD');
    ok('3 walking still works',await (async()=>{const p0=await pos();await P.pg.keyboard.down('KeyD');await W(400);await P.pg.keyboard.up('KeyD');const p1=await pos();return Math.hypot(p1[0]-p0[0],p1[1]-p0[1])>.3;})());
    ok('3 no page errors',P.errs.length===0,P.errs);await P.ctx.close();}
  await b.close();console.log(fails?`${fails} FAILED`:'ALL PASS');process.exit(fails?1:0);})().catch(e=>{console.error(e);process.exit(1);});
