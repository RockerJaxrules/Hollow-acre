/* Nothing old stands in the new valley that we don't know of, and nothing stands there without a line in the list (the owner's decisions 215, 217).
     node tools/v3/test_world.js <url of the build> [place ...]
   The list is docs/WORLD_LIST.md and tools/v3/world_things.json, both written by tools/v3/objects.js. Fails when
     - something not hidden stands anywhere under an old picture that isn't among the old ones we know of at that place (world_things.json, old)
     - something set down by hand stands at a place where the list has no such thing, or more of them than it has; or a plant grows that the list doesn't know anywhere
       (run objects.js again and look at what came)
     - one of the places named (or the store, its back, the yard and the square when none is) shows, gone to at noon, an old picture we don't know of there */
const fs=require('fs'),{DUMP,SKIP,THINGS}=require('./objects.js');const [,,U,...PL]=process.argv,sleep=ms=>new Promise(r=>setTimeout(r,ms)),T=JSON.parse(fs.readFileSync(THINGS,'utf8')),bad=[],warn=[];
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch(),c=await b.newContext({viewport:{width:1280,height:720}});await c.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());const p=await c.newPage(),E=[];p.on('pageerror',e=>E.push(String(e.stack||e).slice(0,200)));const ev=s=>p.evaluate(s=>__game.ev(s),s),T0=Date.now();
  await p.goto(U.replace(/\?.*/,'')+'?v3=1&sh=1',{timeout:120000,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr')&&__game.ev('!!MK3.stand'),null,{timeout:120000});
  await p.click('#begin');await sleep(700);await p.click('#cGo');for(let k=0;k<80;k++){await sleep(250);if(await ev("S.mode==='play'&&!STG&&!CUT3.cur"))break;await ev('STG&&stgEnd()');await p.evaluate(()=>{try{__game.skip();}catch(e){}});}
  const clear=()=>ev(`(()=>{try{st3Has()&&!st3Is('ch2')&&st3Go('promises');}catch(e){}for(const e of document.querySelectorAll('.sheet:not([hidden])'))e.hidden=true;S.paused=false;P.hp=100;S.energy=100;if(!STG&&!CUT3.cur)cine=null;if(S.mode!=='play'&&S.mode!=='cine')S.mode='play';return 1;})()`);await clear();await clear();await sleep(1500);
  const D=JSON.parse(await ev(DUMP)),G=new Map();for(const o of D.out){const k=o.w+'|'+o.s;const e=G.get(k)||{w:o.w,s:o.s,k:o.k,f:o.f,n:0,up:0,at:[o.x,o.z]};e.n++;if(!o.hide)e.up++;G.set(k,e);}
  const GROWS=/^(v3p_|leaves_|tuft|grass)/,known=new Set(Object.values(T.things).flatMap(q=>Object.keys(q)));   // (what grows is sown by the game: how much stands where may change)
  for(const e of G.values()){if(e.k==='old'&&e.up&&e.w!=='put away'&&!(T.old[e.f]||[]).includes(e.w))bad.push(`old picture, not on the list: ${e.s} (${e.f}) at ${e.w} ${e.at}`);if(e.k==='none')bad.push(`no picture: ${e.s} at ${e.w} ${e.at}`);
    if(GROWS.test(e.s)){if(!known.has(e.s))bad.push(`no entry in the list: ${e.s} at ${e.w} ${e.at}`);continue;}const n=(T.things[e.w]||{})[e.s];if(n===undefined)bad.push(`no entry in the list: ${e.s} at ${e.w} ${e.at}`);else if(e.n>n)bad.push(`${e.n} of ${e.s} at ${e.w}, the list has ${n}`);}
  for(const w in T.things)for(const s in T.things[w])if(!GROWS.test(s)&&!G.has(w+'|'+s))warn.push(w+' '+s);
  await ev("MK3.log=new Map();window.__h=12;setInterval(()=>{S.hour=window.__h;},50);1");
  const M=JSON.parse(await ev("JSON.stringify(PLACES)")),go=PL.length?PL:['coyle_store','store_back','farm_yard','square','room store'].filter(k=>/^room /.test(k)||M[k]||k==='store_back');
  for(const k of go){await ev("MK3.tag='-'");await clear();if(/^room /.test(k)){await ev(`(enterRoom('${k.slice(5)}'),1)`);await sleep(700);}else{const q=k==='store_back'?[116,13]:M[k];await ev(`(S.room=null,P.x=${q[0]},P.z=${q[1]}+2,camT.x=P.x,camT.z=P.z,1)`);}await ev(`(MK3.log.clear(),MK3.tag='${k}',MK3.f0=FRAME_NO,1)`);for(let i=0;i<60;i++){await sleep(80);if(await ev('FRAME_NO-MK3.f0>=16'))break;}
    for(const [id,e] of JSON.parse(await ev("JSON.stringify([...MK3.log])")))if(e.k==='o'&&!T.old[id]&&!SKIP.test(id)&&!/^lpc\/pl\//.test(id))bad.push(`${k} draws an old picture that isn't on the list: ${id}`);}
  if(E.length)bad.push('errors on the page: '+[...new Set(E)].slice(0,3).join(' | '));
  for(const s of bad.slice(0,40))console.log('FAIL '+s);if(bad.length>40)console.log(`  and ${bad.length-40} more`);if(warn.length)console.log(`(in the list, not standing now: ${warn.length}: ${warn.slice(0,6).join(', ')})`);
  console.log(`${bad.length?'FAIL':'ok'}: ${D.out.length} things at ${new Set(D.out.map(o=>o.w)).size} places, ${Object.keys(T.old).length} old pictures known, ${go.length} places gone to, ${Math.round((Date.now()-T0)/1000)} s`);await b.close();process.exit(bad.length?1:0);
})().catch(e=>{console.log('stopped: '+String(e).slice(0,300));process.exit(1);});
