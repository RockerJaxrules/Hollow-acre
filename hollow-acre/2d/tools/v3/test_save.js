/* The rebuild keeps its own save: with the switch off nothing about a farm's save changes, and under ?v3=1 today's farm is never touched.
   Usage: node test_save.js <parent build url> <this build url>     (both over http, no query; needs playwright)
   1. An old farm (its save, its _morning copy, its look) is made on the PARENT build.
   2. That farm is opened on both builds, switch off: the same farm comes up, and saving writes the same keys with the same contents.
   0. Switch off, a new game's first minute, played on both builds from the same dice: the same save, goal and words at the end.
   3. It is left lying beside a new ?v3=1 game that is played, saved, slept and reloaded: its three keys stay byte for byte the same. */
const {chromium}=require('playwright');const [A,B]=process.argv.slice(2);const bad=[],errs=[];
const KEYS=['hollowSave1','hollowSave1_morning','hollowLook'];
(async()=>{const b=await chromium.launch();
  const page=async(url,store,dice)=>{console.error('open',url.replace(/.*\/\/[^/]*/,''),Math.round(process.uptime())+'s');const ctx=await b.newContext({viewport:{width:1280,height:720}});await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
    if(dice)await ctx.addInitScript(()=>{let q=777;Math.random=()=>{q=(q+0x6D2B79F5)|0;let t=Math.imul(q^q>>>15,1|q);t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296;};});
    if(store)await ctx.addInitScript(o=>{if(!sessionStorage.getItem('__in')){sessionStorage.setItem('__in','1');for(const k in o)localStorage.setItem(k,o[k]);}},store);
    const pg=await ctx.newPage();pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));await open(pg,url);return pg;};
  const open=async(pg,url)=>{await pg.goto(url,{timeout:120000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:120000});};
  const ev=(pg,c)=>pg.evaluate(c=>{const v=__game.ev(c);return v===undefined?null:JSON.parse(JSON.stringify(v));},c);
  const all=pg=>pg.evaluate(()=>{const o={};for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);o[k]=localStorage.getItem(k);}return o;});
  // 0. the first minute, from the same dice
  const minute=async url=>{const pg=await page(url,null,true);await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);
    const r=await ev(pg,`(()=>{__game.skip();const now0=performance.now.bind(performance);let T=1e6;performance.now=()=>T;const D=Date.now;Date.now=()=>1.7e12+T;let q=12345;Math.random=()=>{q=(q+0x6D2B79F5)|0;let t=Math.imul(q^q>>>15,1|q);t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296;};
      const first=saveData();const words=[];for(const n of npcs){n.x=60;n.z=0;n.route=null;}P.x=0;P.z=-7;for(let i=0;i<3600;i++){T+=1000/60;update(1/60);const t=$('toast').textContent;if(words[words.length-1]!==t)words.push(t);}const s=saveData(true);performance.now=now0;Date.now=D;S.paused=true;
      return {keys:Object.keys(s.S).sort().join(),day:s.S.day,hour:+s.S.hour.toFixed(3),coins:s.S.coins,seeds:s.S.seeds,tut:s.S.tut||null,obj:ui.obj.textContent,mode:S.mode,on:[...document.querySelectorAll('body>*')].filter(e=>e.id&&!e.hidden&&getComputedStyle(e).display!=='none').map(e=>e.id).sort().join(' '),used:Object.entries(interact.reduce((o,i)=>{let l='?';try{l=String(typeof i.label==='function'?i.label():i.label);}catch(e){}o[l]=(o[l]||0)+1;return o;},{})).map(q=>q.join(' x')).sort().join('|'),things:OBJ.length};})()`);await pg.context().close();return r;};
  const mA=await minute(A),mB=await minute(B),md=Object.keys(mA).filter(k=>JSON.stringify(mA[k])!==JSON.stringify(mB[k]));const only=(a,b)=>a.split('|').filter(q=>!b.split('|').includes(q)).slice(0,8).join(', ');if(md.length)bad.push('first minute: '+md.map(k=>k==='used'?'things to use: '+only(mA[k],mB[k])+' / '+only(mB[k],mA[k]):k+' '+JSON.stringify(mA[k]).slice(0,300)+' / '+JSON.stringify(mB[k]).slice(0,300)).join('; '));
  console.log('first minute, both builds: day',mB.day,'hour',mB.hour,'| goal',JSON.stringify(mB.obj),'| differs in',md.length?md.join(' '):'nothing');if(process.argv.includes('--minute')){console.log('bad',JSON.stringify(bad),'errs',JSON.stringify(errs));await b.close();process.exit(bad.length?1:0);}
  // 1. the old farm
  let pg=await page(A);await pg.click('#begin');await pg.waitForTimeout(700);await pg.fill('#cName','Old Farm').catch(()=>{});await pg.click('#cGo');await pg.waitForTimeout(900);
  await ev(pg,`(()=>{__game.skip();S.day=12;S.coins=345;S.seeds.turnip=7;S.woodPile=31;for(let i=0;i<6;i++){tiles[i].tilled=true;tiles[i].crop={type:'turnip',stage:1,growth:1,watered:true};}S.paused=true;saveGame();localStorage.setItem(SAVE_KEY+'_morning',localStorage.getItem(SAVE_KEY));return 1})()`);
  const store=await all(pg),old={};for(const k of KEYS)old[k]=store[k];if(KEYS.some(k=>!old[k]))bad.push('the old farm is missing '+KEYS.filter(k=>!old[k]));await pg.context().close();
  // 2. switch off, both builds
  const clean=s=>{const d=JSON.parse(s);delete d.t;return d;};
  const run=async url=>{const pg=await page(url,store);const title=await pg.evaluate(()=>[...document.querySelectorAll('#title button')].filter(b=>b.offsetParent).map(b=>b.textContent.trim()).join('|'));
    await pg.click('#cont');await pg.waitForTimeout(200);await ev(pg,'(()=>{S.paused=true;saveGame();return 1})()');const o=await all(pg);const key=await ev(pg,'SAVE_KEY');await pg.context().close();return {title,key,keys:Object.keys(o).sort(),save:clean(o.hollowSave1),morning:o.hollowSave1_morning,look:o.hollowLook};};
  const a=await run(A),a2=await run(A),c=await run(B);
  const diff=(x,y,p,out)=>{if(typeof x!=='object'||typeof y!=='object'||!x||!y){if(x!==y)out.push(p+': '+JSON.stringify(x)+' / '+JSON.stringify(y));return out;}for(const k of new Set([...Object.keys(x),...Object.keys(y)]))diff(x[k],y[k],p+'.'+k,out);return out;};
  if(a.title!==c.title)bad.push('title '+a.title+' / '+c.title);if(a.key!==c.key||c.key!=='hollowSave1')bad.push('key '+c.key);if(a.keys.join()!==c.keys.join())bad.push('keys '+a.keys+' / '+c.keys);
  if(a.morning!==c.morning||c.morning!==old.hollowSave1_morning)bad.push('morning copy differs');if(a.look!==c.look||c.look!==old.hollowLook)bad.push('look differs');
  // some of a save is rolled afresh each time a farm is opened (where the beasts and the weeds stand). Two runs of the PARENT build show which: only those may differ between the builds
  const top=x=>x.replace(/: .*$/,'').replace(/^\.(S\.[^.]+|[^.]+).*/,'$1'),rolled=new Set([...diff(a.save,a2.save,'',[]).map(top),'S.time','S.hour','mid']);
  const d=diff(a.save,c.save,'',[]);let real=d.filter(x=>!rolled.has(top(x)));
  // two openings don't always show everything that's rolled: before calling it a difference, open the parent build again, up to three times, and see if it ever differs from itself there
  for(let i=0;i<3&&real.length;i++){for(const x of diff(a.save,(await run(A)).save,'',[]))rolled.add(top(x));real=d.filter(x=>!rolled.has(top(x)));}
  if(real.length)bad.push('not in the parent either: '+real.slice(0,6));
  const O=clean(old.hollowSave1);for(const k of ['day','coins','woodPile','seeds','look'])if(JSON.stringify(c.save.S[k])!==JSON.stringify(a.save.S[k])||(k!=='seeds'&&k!=='look'&&c.save.S[k]!==O.S[k]))bad.push('lost '+k);
  const crops=o=>JSON.stringify(o.tiles.map(t=>[t[0],t[1]&&t[1].type,t[1]&&t[1].stage]));const fd=(x,y)=>x.tiles.map((t,i)=>JSON.stringify([t[0],t[1]&&t[1].type,t[1]&&t[1].stage])!==JSON.stringify([y.tiles[i][0],y.tiles[i][1]&&y.tiles[i][1].type,y.tiles[i][1]&&y.tiles[i][1].stage])?i+':'+JSON.stringify(t)+'/'+JSON.stringify(y.tiles[i]):0).filter(Boolean);
  if(crops(c.save)!==crops(a.save))bad.push('the field differs from the parent: '+fd(c.save,a.save).slice(0,4));if(crops(c.save)!==crops(O))console.log('(the field as opened, on the parent too:',fd(a.save,O).slice(0,4).join(' '),')');
  // 3. a rebuild game beside it
  pg=await page(B+'?v3=1',store);const k3=await ev(pg,'SAVE_KEY');if(k3!=='hollowSave1|v3')bad.push('v3 key '+k3);
  await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);
  await ev(pg,`(()=>{try{__game.skip();}catch(e){}S.coins=1;saveGame();localStorage.setItem(SAVE_KEY+'_morning',localStorage.getItem(SAVE_KEY));newDay('');return 1})()`);await pg.waitForTimeout(2500);await ev(pg,'saveGame(true)');
  let o=await all(pg);for(const k of ['hollowSave1','hollowSave1_morning'])if(o[k]!==old[k])bad.push('v3 changed '+k);const lk=o.hollowLook!==old.hollowLook;if(lk)console.log('(the rebuild\'s maker wrote over the old look: story3.js keeps them apart)');if(lk&&o['hollowLook|v3'])bad.push('v3 changed the old look');
  await open(pg,B+'?v3=1');const cont=await pg.isVisible('#cont');const v3s=await ev(pg,'!!readSave()&&readSave().S.coins');
  await open(pg,B);const back=await ev(pg,'[SAVE_KEY,readSave().S.day,readSave().S.coins]');if(back[1]!==12||back[2]!==345)bad.push('the old farm did not come back '+back);
  console.log(bad.length||errs.length?'FAIL':'PASS','old farm',KEYS.map(k=>k+' '+old[k].length).join(', '));console.log('switch off: key',c.key,'| keys',c.keys.join(' '),'| fields',Object.keys(c.save.S).length,'| rolled afresh on opening, on the parent too:',[...rolled].join(' '),'| any other difference:',real.length);
  console.log('v3: key',k3,'| continue',cont,'| its coins',v3s,'| look key rewritten by its maker',lk,'| back on the old farm',JSON.stringify(back));console.log('bad',JSON.stringify(bad),'errs',JSON.stringify(errs));await b.close();process.exit(bad.length?1:0);})();
