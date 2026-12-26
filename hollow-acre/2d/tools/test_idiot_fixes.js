/* Regression checks for the fixes from the careless-player bot's report (hollow-acre/IDIOT_BOT_REPORT.md), one section each:
   1. New game over a saved farm asks first (naming the farm, Cancel chosen, Esc cancels), keeps the replaced farm, and the title
      offers "Restore previous farm" until the next morning save;
   2. Sound off and on again (five times): every sound effect plays with no error, the volume buses on the new audio context;
   3. a key let go while the code box is open isn't left held; the box's Cancel doesn't leave the game paused; nothing stays held
      when the window loses the keyboard;
   4. the No. 9 test row asks before boarding (Esc and Cancel leave you on the farm) and the goal bar is the trip's aboard;
   5. on a farm shared from Together (hostStart) the No. 9 is closed to the host and the farmhand, and a farmhand who quits gets
      back in;
   6. a host who quits and continues is hosting again under the same code, and the farmhand comes back; a farmhand who went home
      meanwhile is named to the host;
   7. a game left in the first minutes (before the farm's letter) has a save, and Continue goes on from it;
   8. Esc closes the wardrobe as its Cancel does;
   9. with a panel open the world's keys do nothing (a farmhand's X behind the menu opened the shipping bin);
   10. a farmhand with no farm of their own gets "Continue · <host>'s farm" on the title, and it takes them back in;
   11. on a shared farm, the host's first lesson ("Sell") is done when the farmhand ships the first crop.
   Two players are linked by a relay through this script (each in its own browser context, as on two devices).
   Usage: node test_idiot_fixes.js <url of a readable build> [only: 1,2,...]     PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium,devices}=require('playwright');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html',ONLY=process.argv[3]?new Set(process.argv[3].split(',')):null;
let fails=0;const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info).slice(0,300):''));};
const W=ms=>new Promise(r=>setTimeout(r,ms));
// the two-player relay (as idiot_bot.js): a page that reloads or closes drops its connections, and the other notices
const relayNet=()=>{const id=[...crypto.getRandomValues(new Uint8Array(4))].map(b=>b.toString(16).padStart(2,'0')).join('');const rooms={};
  window.__relayIn=m=>{const h=rooms[m.ch];if(h)h(m);};const post=m=>{try{window.__relayOut(m);}catch(e){}};
  window.HollowNet={selfId:id,joinRoom(cfg,name){const ch='net-'+cfg.appId+'-'+name;const acts={},join=[],leave=[],known=new Set();
    rooms[ch]=m=>{if(m.from===id)return;if(m.t==='hello'||m.t==='ack'){if(!known.has(m.from)){known.add(m.from);join.forEach(f=>f(m.from));}if(m.t==='hello')post({ch,t:'ack',from:id});}
      else if(m.t==='bye'){if(known.delete(m.from))leave.forEach(f=>f(m.from));}else if(m.t==='d'&&(!m.to||m.to===id))(acts[m.a]||[]).forEach(f=>f(m.d,m.from));};
    setTimeout(()=>post({ch,t:'hello',from:id}),50);
    const R={makeAction(a,c){if(c&&c.onMessage)(acts[a]=acts[a]||[]).push((d,from)=>c.onMessage(d,{peerId:from}));return {send:(d,o)=>{post({ch,t:'d',a,d,to:(o&&o.target)||null,from:id});return Promise.resolve();}};},
      onPeerJoin:null,onPeerLeave:null,leave(){post({ch,t:'bye',from:id});delete rooms[ch];return Promise.resolve();},getPeers(){return {};}};
    join.push(p=>R.onPeerJoin&&R.onPeerJoin(p));leave.push(p=>R.onPeerLeave&&R.onPeerLeave(p));return R;}};};
async function pair(b){const hub=[];const mk=async tag=>{const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});const Q={tag,ctx,net:{id:null,rooms:new Set()}};
    const send=(m,from)=>{for(const o of hub)if(o!==from&&o.pg)o.pg.evaluate(x=>{try{window.__relayIn&&window.__relayIn(x);}catch(e){}},m).catch(()=>{});};
    await ctx.exposeBinding('__relayOut',(s,m)=>{if(m&&m.t==='hello'){Q.net.id=m.from;Q.net.rooms.add(m.ch);}send(m,Q);});await ctx.addInitScript(relayNet);
    Q.gone=()=>{if(Q.net.id)for(const ch of Q.net.rooms)send({ch,t:'bye',from:Q.net.id},Q);Q.net.rooms.clear();Q.net.id=null;};hub.push(Q);
    const P=await page(b,{ctx});P.pg.on('framenavigated',f=>{if(f===P.pg.mainFrame())Q.gone();});P.pg.on('close',()=>Q.gone());Q.pg=P.pg;return Object.assign(P,{Q});};
  const A=await mk('host'),B=await mk('guest');return {A,B};}
// host a farm (A) and join it from a farm-less farmhand (B)
async function share(A,B){await start(A,'Hana');await A.ev('S.readLetter=true;S.foundCabin=true;saveGame(true);hostStart()');await W(1500);const code=await A.ev('HOST.code');
  await B.ev(`hostJoin(${JSON.stringify(code)})`);await W(600);await B.title();
  await B.pg.evaluate(()=>{const x=[...document.querySelectorAll('#title button')].find(b=>/^Join farm/.test(b.textContent));x&&x.click();});await W(700);
  // (someone new to the valley makes their character first: the wardrobe, then "Join the farm")
  if(await vis(B,'#creator')){await B.pg.fill('#cName','Jo');await B.pg.click('#cGo');}
  await B.pg.waitForFunction(()=>__game.S.mode==='play'&&__game.ev('HOST.joined'),null,{timeout:25000}).catch(()=>{});await W(1500);return code;}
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
  // ---------------------------------------------------------------- 4. The No. 9 test row
  if(run(4)){const P=await page(b);await start(P);await P.ev("S.readLetter=true;S.foundCabin=true;1");
    const openRow=async()=>{await P.ev("openBag('settings');1");await W(500);return P.pg.evaluate(()=>{const r=document.getElementById('n9tRideBtn');if(r&&r.offsetParent!==null){r.click();return true;}return false;});};
    let r=await openRow();await W(300);let a=await P.pg.evaluate(()=>{const d=document.getElementById('askFirst');return d?{text:d.innerText,focus:document.activeElement&&document.activeElement.id}:null;});
    ok('4 the test row asks before boarding, saying the porter keeps the tools and the farm waits 6 days',r&&!!a&&/porter keeps your tools/.test(a.text)&&/6 days/.test(a.text)&&a.focus==='askNo',a);
    await P.pg.keyboard.press('Escape');await W(400);ok('4 Esc leaves you on the farm',(await P.ev('!!n9jTrip()'))===false);
    await P.ev("try{m66Close()}catch(e){$('bag').hidden=true}S.paused=false;1");await W(300);
    await openRow();await W(300);await P.pg.click('#askNo');await W(400);ok('4 Cancel leaves you on the farm',(await P.ev('!!n9jTrip()'))===false);
    await P.ev("try{m66Close()}catch(e){$('bag').hidden=true}S.paused=false;1");await W(300);
    await openRow();await W(300);await P.pg.click('#askYes');await W(1500);
    const o=await P.ev('JSON.stringify(objective().slice(0,2))');const bar=await P.pg.evaluate(()=>document.getElementById('objective').innerText);
    ok('4 Board boards, and the goal bar is the trip\'s, not the farm\'s',(await P.ev('!!n9jTrip()'))===true&&/No\. 9/.test(o)&&/aboard/i.test(o)&&!/Farm|Plant|Sell|Water/.test(bar.split('\n')[0]||''),{o,bar:bar.slice(0,120)});
    ok('4 no page errors',P.errs.length===0,P.errs);await P.ctx.close();}
  // ---------------------------------------------------------------- 5, 6, 9, 10. Two players on a shared farm
  if(run(5)||run(6)||run(9)||run(10)||run(11)){const {A,B}=await pair(b);const code=await share(A,B);
    ok('5 the farmhand is on the host\'s farm',(await B.ev('HOST.role+" "+HOST.joined'))==='guest true',await B.ev('HOST.role+" "+HOST.joined'));
    if(run(5)){const c=[await A.ev('n9tCan()'),await B.ev('n9tCan()'),await A.ev('n9jBoard({})'),await B.ev('n9jBoard({})')];
      ok('5 the No. 9 is closed on a shared farm, to the host and the farmhand',c.every(x=>x===false)&&(await A.ev('!!n9jTrip()'))===false&&(await B.ev('!!n9jTrip()'))===false,c);
      await B.ev("openBag('settings');1");await W(500);ok('5 the farmhand\'s Settings have no test ride row',!(await B.pg.evaluate(()=>{const r=document.getElementById('n9tRideBtn');return !!(r&&r.offsetParent!==null);})));
      await B.ev("try{m66Close()}catch(e){$('bag').hidden=true}S.paused=false;1");}
    if(run(9)){// (Caitlyn's greeting plays for someone new to the farm: let it end first)
      for(let i=0;i<30&&(await B.ev('S.mode'))!=='play';i++){await B.pg.keyboard.press('Space');await B.pg.evaluate(()=>{const s=document.getElementById('scene');s&&s.click();});await W(500);}
      await B.ev('try{if(typeof STG!=="undefined"&&STG&&typeof stgEnd==="function")stgEnd();}catch(e){}if(S.mode!=="play")S.mode="play";S.paused=false;1');await W(300);
      await B.ev('S.basket.push({kind:"turnip",value:5});1');await B.ev(`(()=>{P.x=binPos.x;P.z=binPos.z+.9;P.fx=0;P.fz=-1;P.dir='N';return 1;})()`);await W(300);
      // (the menu opened as a player opens it: B, or the Menu button; tried until it's up)
      let before=false;for(let i=0;i<4&&!before;i++){if(i%2)await B.pg.evaluate(()=>{const m=document.getElementById('btnBag');m&&m.offsetParent!==null&&m.click();});else await B.pg.keyboard.press('KeyB');
        await W(500);before=await B.pg.evaluate(()=>!document.getElementById('bag').hidden);if(!before){await B.pg.keyboard.press('Escape');await B.ev('S.paused=false;1');await W(300);}}
      for(const k of ['KeyX','Space','KeyC'])await B.pg.keyboard.press(k);await W(600);
      const sb=await B.pg.evaluate(()=>{const e=document.getElementById('shipBin');return !!(e&&!e.hidden&&e.offsetParent!==null);});
      ok('9 with the menu open, the farmhand\'s X, Space and C don\'t open the shipping bin behind it',before&&!sb,{before,sb});
      await B.pg.keyboard.press('Escape');await W(400);await B.pg.keyboard.press('KeyX');await W(600);
      ok('9 with the menu closed, X at the bin works as before',await B.pg.evaluate(()=>{const e=document.getElementById('shipBin');return !!(e&&!e.hidden&&e.offsetParent!==null);})||(await B.ev('S.basket.length'))===0);
      await B.ev("try{$('sbDone')&&$('sbDone').click()}catch(e){}S.paused=false;1");await W(300);}
    if(run(11)){await A.ev('S.foundCabin=S.readLetter=S.everTilled=S.everPlanted=S.everWatered=true;S.shipped=0;S.ship=[];1');await W(800);const g0=await A.ev('objective()[0]');
      // (let Caitlyn's greeting end for the farmhand; then a turnip into the bin, as a click on it in the bin does)
      for(let i=0;i<30&&(await B.ev('S.mode'))!=='play';i++){await B.pg.keyboard.press('Space');await B.pg.evaluate(()=>{const s=document.getElementById('scene');s&&s.click();});await W(500);}
      await B.ev('S.basket.push({kind:"turnip",value:5});shipPut("P","turnip");1');
      const done=await A.pg.waitForFunction(()=>__game.ev('S.shipped>=1&&objective()[0]!=="Sell"'),null,{timeout:15000}).then(()=>true).catch(()=>false);
      ok('11 the farmhand ships the first crop and the host\'s "Sell" is done',g0==='Sell'&&done,{before:g0,after:await A.ev('objective()[0]'),shipped:await A.ev('S.shipped'),bin:await A.ev('S.ship.length')});}
    if(run(6)){// the host quits and continues
      await A.pg.reload();await A.title();await A.pg.evaluate(()=>document.getElementById('cont').click());
      const back=await B.pg.waitForFunction(()=>__game.ev('HOST.joined&&HOST.role==="guest"&&!IDN.wait&&others().length>0'),null,{timeout:40000}).then(()=>true).catch(()=>false);
      const hr=await A.ev('HOST.role+" "+HOST.code');
      ok('6 a host who quits and continues is hosting again under the same code',hr==='host '+code,hr);
      ok('6 the farmhand who waited is back on the farm',back,await B.ev('HOST.role+" "+HOST.joined+" waiting "+!!IDN.wait'));
      // the farmhand goes home while the farm is closed: the host is told when it opens again
      await A.pg.reload();await A.title();await B.ctx.close();await W(500);await A.pg.evaluate(()=>document.getElementById('cont').click());
      const told=await A.pg.waitForFunction(()=>/didn’t come back/.test(document.getElementById('toast').textContent),null,{timeout:45000}).then(()=>true).catch(()=>false);
      ok('6 a farmhand who went home meanwhile is named to the host',told,await A.pg.evaluate(()=>document.getElementById('toast').textContent));}
    else if(run(10)){// a farmhand with no farm of their own quits: Continue on the title takes them back to the host's farm
      await B.pg.reload();await B.title();const ct=await B.pg.evaluate(()=>{const c=document.getElementById('contFarm');return c&&c.offsetParent!==null?c.textContent:null;});
      ok('10 a farmhand with no farm of their own gets "Continue · <host>\'s farm"',/Continue · Hana’s farm/.test(ct||''),ct);
      await B.pg.click('#contFarm');await W(800);await B.title();
      const back=await B.pg.waitForFunction(()=>__game.ev('HOST.role==="guest"&&HOST.joined===true'),null,{timeout:30000}).then(()=>true).catch(()=>false);
      ok('5,10 and it takes them back onto the farm',back,await B.ev('HOST.role+" "+HOST.joined'));}
    ok('5-10 no page errors (host)',A.errs.length===0,A.errs);ok('5-10 no page errors (farmhand)',B.errs.length===0,B.errs);
    for(const Q of [A,B])try{await Q.ctx.close();}catch(e){}}
  // ---------------------------------------------------------------- 7. Leaving in the first minutes
  if(run(7)){const P=await page(b);await P.pg.evaluate(()=>localStorage.clear());await P.pg.reload();await P.title();await start(P,'Early');
    await P.pg.keyboard.down('KeyD');await W(600);await P.pg.keyboard.up('KeyD');const was=await P.ev('[S.readLetter,+P.x.toFixed(1)]');
    await P.pg.reload();await P.title();const ct=await P.pg.evaluate(()=>{const c=document.getElementById('cont');return c&&c.offsetParent!==null?c.textContent:null;});
    ok('7 a game left before the farm\'s letter has a save: the title offers Continue',was[0]===false&&!!ct,{was,ct});
    if(ct){await P.pg.click('#cont');await P.pg.waitForFunction(()=>__game.S.mode==='play',null,{timeout:20000}).catch(()=>{});await W(1200);
      const st=await P.ev('JSON.stringify({obj:objective()[0],x:+P.x.toFixed(1),name:S.look.name,mode:S.mode})');
      ok('7 Continue goes on from it: the same player, where they were, the goal still to reach the farm',/"name":"Early"/.test(st)&&/Stranded|The farm/.test(st),st);}
    ok('7 no page errors',P.errs.length===0,P.errs);await P.ctx.close();}
  // ---------------------------------------------------------------- 8. Esc and the wardrobe
  if(run(8)){const P=await page(b);await start(P,'Wren');await P.ev('openWardrobe();1');await W(600);await P.pg.click('#cName');await P.pg.keyboard.type('zz');
    const open=await vis(P,'#creator');await P.pg.keyboard.press('Escape');await W(400);
    ok('8 Esc closes the wardrobe as Cancel does (nothing kept, the game going again)',open&&!(await vis(P,'#creator'))&&(await P.ev('S.paused'))===false&&(await P.ev('S.look.name'))==='Wren');
    ok('8 no page errors',P.errs.length===0,P.errs);await P.ctx.close();}
  await b.close();console.log(fails?`${fails} FAILED`:'ALL PASS');process.exit(fails?1:0);})().catch(e=>{console.error(e);process.exit(1);});
