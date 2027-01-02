/* Agnes's porch is the same place in play and in every scene that stands on it (src/porch3.js, the owner's decision 209).
     node tools/v3/test_porch.js <url of the build>
   Fails when
     - the wood box, the lamp on the rail, the oil table or her outhouse isn't there by day, by night or while she's away
     - her door is open with nobody on the porch, or shut behind her while she's out on it
     - in the first second of a scene anything on the porch stands other than it did a moment before in play, or anything changes as it ends (but for what was
       done in it: the box filled, the bottles taken)
     - a scene leaves you somewhere one can't stand, or brings things of its own on to the porch again */
const [,,U]=process.argv,sleep=ms=>new Promise(r=>setTimeout(r,ms)),bad=[];const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch(),c=await b.newContext({viewport:{width:960,height:600}});await c.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());const p=await c.newPage(),E=[],ev=s=>p.evaluate(s=>__game.ev(s),s);p.on('pageerror',e=>E.push(String(e).slice(0,160)));
  await p.goto(U.replace(/\?.*/,'')+'?v3=1&sh=1',{timeout:120000,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:180000});
  await ev("document.querySelector('#begin').click()");await sleep(700);await ev("document.querySelector('#cGo').click()");for(let k=0;k<80;k++){await sleep(200);if(await ev("S.mode==='play'&&!STG&&!CUT3.cur"))break;await ev('STG&&stgEnd()');await p.evaluate(()=>{try{__game.skip();}catch(e){}});}
  const quiet=async()=>{for(let i=0;i<60&&await ev('CUT3.cur?1:0');i++){await ev('cut3End(true);1');await sleep(150);}};
  await ev("st3Go('promises');cp3Chapter(2);window.__h=10;setInterval(()=>{S.hour=window.__h;S.energy=100;P.hp=100;},50);1");await sleep(900);await quiet();
  const st=async()=>JSON.parse(await ev("JSON.stringify({s:PO3.st,up:['box','lamp','table'].every(k=>!PO3.o[k].hide),door:!PO3.o.door.hide,oil:!PO3.o.oil.hide,oh:OBJ.some(o=>o.spr==='v3_outhouse'&&!o.hide)})"));
  const go=async(x,z,h)=>{await ev(`S.room=null;S.mode='play';S.paused=false;P.x=${x};P.z=${z};window.__h=${h};1`);await sleep(900);},her=on=>ev(on?"st3Put('agnes',103,21.7,'S',{fix:1});1":"st3Off('agnes');(n=>{n.x=150;n.z=40;})(npcById('agnes'));ST3.only=true;1");
  const all=(q,w)=>{if(!q.up||!q.oh)bad.push(w+': something of her yard is missing '+JSON.stringify(q));};
  await her(0);for(const h of [8,13,19,23]){await go(104,24,h);const q=await st();all(q,'at '+h);if(q.door)bad.push(`at ${h} her door is open and she isn't there`);}
  for(const [h,w] of [[9,'eve'],[13,'day'],[17,'eve']]){await go(150,24,h);await her(1);await sleep(500);await go(104,24,h);const q=await st();all(q,'with her, at '+h);if(!q.door||q.s.leaf!==w)bad.push(`at ${h} she's out and the door behind her is ${q.s.leaf||'shut'}, not ${w}`);}
  const done={ch2_10f_lamps:q=>{q.box='full';},'ch2_10f_lamps/2':q=>{q.oil=false;}};
  for(const [id,h,pre] of [['ch2_10f_lamps',17.2,'cp3S().q.ch2_promise_agnes={i:1,n:0,m:0,c:2,d:S.day}'],['ch2_10f_lamps/2',17.7,'Object.assign(cp3S().q.ch2_promise_agnes,{i:2,n:3})'],['ch3_14_keeping',14,'delete cp3S().q.ch2_promise_agnes;cp3S().done.ch2_promise_agnes=S.day;cp3S().q.ch3_keeping={i:0,n:0,c:3}'],['after_harvest',12,"delete cp3S().q.ch3_keeping"]]){
    await ev(pre+';1');await go(150,24,h);await go(103.4,23,h);const a=(await st()).s;
    await ev(`window.__dn=0;cut3Play('${id}',()=>{window.__dn=1;${id==='ch2_10f_lamps'?'cp3S().q.ch2_promise_agnes.i=2;':id==='ch2_10f_lamps/2'?'delete cp3S().q.ch2_promise_agnes;cp3S().done.ch2_promise_agnes=S.day;':''}});1`);for(let i=0;i<80&&await ev("CUT3.cur&&CUT3.cur.phase==='in'?1:0");i++)await sleep(50);await sleep(500);const f=(await st()).s;
    if(JSON.stringify(a)!==JSON.stringify(f))bad.push(`${id}: as it begins ${JSON.stringify(f)}, in play ${JSON.stringify(a)}`);const own=await ev("CUT3.cur?CUT3.cur.fx.map(q=>q.key||'').filter(k=>/kbox|lamprail|oil2|agdoor/.test(k)).join():''");if(own)bad.push(id+': brings its own '+own);
    let l=f;for(let i=0;i<500&&!await ev('window.__dn?1:0');i++){if(await ev("CUT3.cur&&CUT3.cur.phase==='play'?1:0"))l=(await st()).s;await ev('(CUT3.speed=3,cut3Next(),1)').catch(()=>{});await sleep(90);}await sleep(700);const z=(await st()).s,want=Object.assign({},a);if(done[id])done[id](want);
    for(const k of ['box','oil','table'])if(l[k]!==want[k])bad.push(`${id}: at its end ${k} is ${l[k]}, not ${want[k]}`);for(const k of ['box','lamp','oil','table','leaf'])if(l[k]!==z[k])bad.push(`${id}: ${k} jumps from ${l[k]} to ${z[k]} as it closes`);
    const at=JSON.parse(await ev("JSON.stringify((()=>{const q={x:P.x,z:P.z};collide(q,.22);return [Math.hypot(q.x-P.x,q.z-P.z),P.x,P.z];})())"));if(at[0]>.12)bad.push(`${id} leaves you in something: ${at}`);await ev('CUT3.speed=1;1');}
  if(await ev('PO3.err||0'))bad.push('porch3.js stumbled');if(E.length)bad.push('errors on the page: '+[...new Set(E)].slice(0,3).join(' | '));
  for(const s of bad)console.log('FAIL '+s);console.log(bad.length?`FAIL: ${bad.length}`:'ok: her porch is one place, in play and in four scenes');await b.close();process.exit(bad.length?1:0);
})().catch(e=>{console.log('stopped: '+String(e).slice(0,300));process.exit(1);});
