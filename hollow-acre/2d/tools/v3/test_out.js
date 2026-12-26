/* What is taken out of the new game stays out (src/out3.js; docs/OLD_SYSTEMS.md, "remove"): node tools/v3/test_out.js <url of the build, no query>
   With the switch: hands in an old save are neither paid nor seen, the farm book can't hire, no seed box, no pigeons on the square; a friend's cabin
   still goes up on Homestead Lane. Without it the hands work as before. */
const {chromium}=require('playwright');const U=process.argv[2],sleep=ms=>new Promise(r=>setTimeout(r,ms));let n=0,bad=0;
const ok=(t,v,got)=>{n++;if(!v)bad++;console.log((v?'ok   ':'FAIL ')+t+(v||got===undefined?'':'  got '+JSON.stringify(got).slice(0,300)));};
(async()=>{const b=await chromium.launch();for(const q of ['?v3=1&sh=1','?sh=0']){const v3=/v3/.test(q),p=await (await b.newContext({viewport:{width:1280,height:720}})).newPage(),E=[];p.on('pageerror',e=>E.push(String(e.stack||e).slice(0,220)));
  await p.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());const ev=s=>p.evaluate(s=>__game.ev(s),s),js=async s=>JSON.parse(await ev('JSON.stringify('+s+')'));
  await p.goto(U+q,{timeout:90000,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:90000});await p.click('#begin');await sleep(600);await p.click('#cGo');
  for(let k=0;k<24;k++){await sleep(350);if(await ev("S.mode==='play'&&!STG&&!(typeof CUT3!=='undefined'&&CUT3.cur)"))break;await ev('STG&&stgEnd()');await p.evaluate(()=>{try{__game.skip();}catch(e){}});}
  await ev("(()=>{try{typeof st3Go==='function'&&st3Has()&&st3Go('promises');}catch(e){}S.paused=false;S.hour=9;return 1;})()");const T=v3?'new game: ':'old game: ';
  const h=await js(`(()=>{S.coins=500;S.emp=S.emp||{};S.emp.hands=['dell','kettle','merritt','hannah'];for(const t of tiles.slice(0,12)){t.tilled=true;}S.seeds.turnip=30;handBox().seeds.turnip=20;S.emp.hands=['dell','kettle','merritt','hannah'];empMorning();S.hour=9;const D=[];lifeDrawables(D,1);return {c:S.coins,h:EMP().hands.length,r:Object.keys((EMP().h33||{}).routes||{}).length};})()`);
  if(v3)ok(T+'four hands in the save: nobody is paid, nobody works',h.c===500&&h.h===0&&h.r===0,h);else ok(T+'the hands are paid and work',h.c<500&&h.h===4,h);
  await ev("empOpen('hands')");await sleep(120);const B=await js("[...document.querySelectorAll('#noteText [data-emtab]')].map(b=>b.dataset.emtab)"),hire=await ev("document.querySelectorAll('#noteText [data-emhire],#noteText [data-emfire]').length");await ev("($('note').hidden=true,S.paused=false,1)");
  if(v3)ok(T+'the farm book has no Hands and no Fields, and nobody to hire',!B.includes('hands')&&!B.includes('fields')&&B.includes('land')&&hire===0,[B,hire]);else ok(T+'the farm book hires',B.includes('hands')&&hire>0,[B,hire]);
  const x=await js("({box:OBJ.filter(o=>o.handbox&&!o.hide).length,open:interact.filter(q=>/handBoxOpen/.test(String(q.act))).length})");ok(T+(v3?'no seed box':'the seed box stands'),v3?x.box===0&&x.open===0:x.box===1&&x.open===1,x);
  const a=await ev("(AMBS.pigeons.length=0,ambFlock(AMBS.pigeons,9,48,-4.6,9,4,'pigeon'),AMBS.pigeons.length)"),c=await ev("(()=>{const L=[];ambFlock(L,3,0,0,4,4,'crow');return L.length;})()");ok(T+(v3?'no pigeons, the crows stay':'nine pigeons'),v3?a===0&&c===3:a===9,[a,c]);
  const f=await js("({n:typeof FH_SPOTS!=='undefined'?FH_SPOTS.length:0,place:typeof fhPlace,mine:typeof fhBin})");ok(T+'the friends’ cabins are still there to go up',f.n>0&&f.place==='function'&&f.mine==='function',f);
  await sleep(400);ok(T+'no error',!E.length,E);await p.close();}
  await b.close();console.log(`${n-bad}/${n} passed`);process.exit(bad?1:0);})().catch(e=>{console.log('stopped: '+String(e).slice(0,300));process.exit(1);});
