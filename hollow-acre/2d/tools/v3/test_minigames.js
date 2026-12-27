/* The minigames that went and the ones that stayed (docs/MINIGAMES_V3.md), through the real screens of a new farm.
   Usage: node tools/v3/test_minigames.js <url of the build, no query> [benches|stays|days|forge|old] [shots dir]     no part: all of them
   benches: every bench makes one of every kind, by the button a player presses, and no game opens; stars come from practice
   stays:   every game that stayed opens at its own place: the saw, the dough, Ezra's block (and Ezra instead), the errands' own, a fish on the line
   days:    the 7th, 14th, 21st and 28th: nothing of the old fair can be touched, and the dance is a dance
   forge:   Gideon's anvil and the errands' bellows (src/smith3.js), played by a simple hand
   old:     with the switch off, every recipe still has its own game, and the old booths open */
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [,,URL0,ONLY='',SHOTS='']=process.argv;let n=0,bad=0;const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const ok=(t,v,got)=>{n++;if(!v)bad++;console.log((v?'ok   ':'FAIL ')+t+(v||got===undefined?'':'  got '+JSON.stringify(got).slice(0,600)));return v;};
async function open(b,q){const c=await b.newContext({viewport:{width:1100,height:640}}),p=await c.newPage(),E=[];await c.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  p.on('pageerror',e=>E.push(String(e.stack||e).slice(0,260)));p.on('console',m=>{if(m.type()==='error'&&!/Failed to load|net::ERR|favicon|WebSocket/.test(m.text()))E.push('console: '+m.text().slice(0,260));});
  await p.goto(URL0+q,{timeout:180000,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:180000});
  const ev=s=>p.evaluate(s=>__game.ev(s),s),J=async s=>JSON.parse(await ev(`JSON.stringify(${s})`)),till=async(s,ms=9000)=>{const t=Date.now();while(Date.now()-t<ms){if(await ev(s).catch(()=>false))return true;await sleep(120);}return false;};
  const calm=async()=>{for(let k=0;k<30;k++){await sleep(300);if(await ev("S.mode==='play'&&!STG&&!(typeof CUT3!=='undefined'&&CUT3.cur)"))break;await ev('STG&&stgEnd()');await p.evaluate(()=>{try{__game.skip();}catch(e){}});}
    await ev("(()=>{for(const e of document.querySelectorAll('.sheet:not([hidden])'))e.hidden=true;S.paused=false;if(!STG&&cine&&cine.stage)cine=null;return 1;})()");};
  await p.click('#begin');await sleep(600);await p.click('#cGo');await calm();if(q){await ev("st3Has()&&st3Go('promises')");await calm();}
  return {c,p,ev,J,E,till,calm,shot:async k=>{if(SHOTS)await p.screenshot({path:SHOTS+'/mini_'+k+'.png'});}};}
// what a recipe wants, put into the hand; and the bag emptied before it
const FILL=`window.__fill=needs=>{for(const k in S.inv)S.inv[k]=0;S.basket.length=0;S.iq={};S.seeds={};sto3S().bag={};S.furnBag=[];S.benchBag=[];S.slots=new Array(36).fill(null);S.bagSize=36;S.coins=9999;S.energy=100;
  for(const [k,m] of needs){const id=k.slice(2),t=k[0];if(t==='I')addInv(id,m);else if(t==='P'){const [kind,sp]=id.split('~');for(let i=0;i<m;i++)S.basket.push({kind,sp,value:5});}else if(t==='S')S.seeds[id]=(S.seeds[id]||0)+m;else sto3Give(k,m);}syncSlots();};
  for(const k in RECIPE_LV)delete RECIPE_LV[k];{const s=bn3S();s.leg=1;for(const b in BN3_WHO)s.know[b]=1;}S.coop=1;HENS.length||(S.henN=3,henSync());S.cows=2;1`;
const PART={};
PART.benches=async b=>{const G=await open(b,'?v3=1&sh=1'),{ev,J}=G;await ev(FILL);
  await ev(`(()=>{window.__told=[];v3On('craft',e=>__told.push(e.v+':'+e.k));window.__mg=[];const m=mg4Run,c=craftGame;mg4Run=function(d,n){__mg.push('mg4 '+n);return m.apply(this,arguments);};craftGame=function(t,r){__mg.push('craft '+r.name);return c.apply(this,arguments);};return 1;})()`);
  const R=await J(`(()=>{const o=[];for(const b in BN3_B)if(!BN3_B[b].by)for(const [t,vs,f] of BN3_B[b].tabs)for(const v of vs)for(const r of vendors[v].rows())if(!f||f(r))o.push([b,v,r.k,r.name]);for(const r of vendors.craft.rows())if(!o.some(x=>x[1]==='craft'&&x[2]===r.k))o.push(['work','craft',r.k,r.name]);return o;})()`);
  ok('about a hundred recipes on eleven benches',R.length>95&&new Set(R.map(r=>r[0])).size===11,[R.length,[...new Set(R.map(r=>r[0]))]]);
  // each one: its materials, its bench, its card, the one button, the hours, and off the bench
  const out=await ev(`(async()=>{const R=${JSON.stringify(R)},out=[],btn=id=>{const b=$(id);return b&&!b.disabled?b:null;},day0=S.day;for(const [b,v,k,name] of R){const key=v+':'+k,e={key};out.push(e);try{
      S.day=day0;S.hour=9;nt3S().fire=0;bn3S().q={};bn3S().shelf={};if(b==='butcher')continue;delete S.benches[k];const row0=vendors[v].rows().find(r=>r.k===k);if(!row0){e.bad='no row';continue;}__fill(bn3Needs(v,row0));
      const tab=BN3_B[b].tabs.findIndex(t=>t[1].includes(v)&&(!t[2]||t[2](row0)));__told.length=0;bn3Open(b);if(tab>0)BN3.el.querySelector('[data-t="'+tab+'"]').click();const c=BN3.el.querySelector('[data-k="'+key+'"]');if(!c){e.bad='no card';continue;}c.click();
      const st=BN3.cur().s;if(st.st!=='ok'){e.bad=st.st+': '+st.why;continue;}e.hand=!!$('bn3Hand');e.once=!/on the bench/.test($('bn3Side').textContent);const g=btn('bn3Go');if(!g){e.bad=e.hand?'':'no button';e.only=1;continue;}
      e.words=$('bn3Side').textContent;g.click();if(MG4.on||CG.on||BN3.busy){e.bad='a game opened';continue;}if(!e.once){if(!bn3Q(b).length){e.bad='nothing on the bench';continue;}bn3Close();S.hour+=12;if(!bn3Any(b)){e.bad='not done after twelve hours';continue;}bn3Use(b);}
      if(!__told.includes(key))e.bad='nothing was made';}catch(x){e.bad=String(x).slice(0,90);}finally{if(BN3.open)bn3Close();}}
    S.day=day0;S.hour=9;return JSON.stringify(out);})()`).then(JSON.parse);
  const wrong=out.filter(e=>e.bad),did=out.filter(e=>!e.bad&&!e.only&&e.words);ok(`every bench makes one of every kind (${did.length} of ${out.length})`,!wrong.length&&did.length>=out.length-3,wrong);
  ok('and no game opened for any of them',!(await J('__mg')).length&&!await ev('MG4.on||CG.on'),await J('__mg'));
  const hand=out.filter(e=>e.hand).map(e=>e.key).sort();ok('"By hand" is there for the saw and the dough only','b_work:chest,b_work:plank,cook:carrot_cake,cook:cornbread,cook:pie'===hand.join(),hand);
  ok('nowhere else does the bench speak of doing it by hand',!did.some(e=>!e.hand&&/by hand|do it well/i.test(e.words)),did.filter(e=>!e.hand&&/by hand|do it well/i.test(e.words)).map(e=>e.key));
  // practice
  const P=await J(`(()=>{const o=[];bn3S().made={};const go=n=>{__fill([['I:fiber',6*n]]);bn3Open('armor');BN3.el.querySelector('[data-k="b_sew:cloth"]').click();const w=$('bn3Side').querySelector('.big small').textContent;BN3.n=n;$('bn3Go').click();bn3Close();S.hour=9;S.day++;S.hour=20;bn3Use('armor');return [w.replace(/[^★]/g,'').length,(S.iq.cloth||[]).slice(),inv('cloth')];};o.push(go(1),go(4),go(1),go(14),go(1));S.day=${await ev('S.day')};return o;})()`);
  ok('the first five are one star, then two, from the twentieth three, and the card says so',JSON.stringify(P.map(x=>x[0]))==='[1,1,2,2,3]'&&P[0][1][1]===1&&P[1][1][1]===4&&P[2][1][2]===1&&P[3][1][2]===13&&P[3][1][3]===1&&P[4][1][3]===1,P);
  ok('no page error',!G.E.length,G.E);await G.c.close();};
PART.stays=async b=>{const G=await open(b,'?v3=1&sh=1'),{p,ev,J,till}=G;await ev(FILL);
  const byHand=async(what,bench,key,step)=>{await ev(`(()=>{S.hour=9;bn3S().q={};const [v,k]='${key}'.split(':');bn3S().leg=k==='leg'?0:1;__fill(bn3Needs(v,vendors[v].rows().find(r=>r.k===k)));bn3Open('${bench}');BN3.el.querySelector('[data-k="${key}"]').click();return 1;})()`);
    await p.click('#bn3Hand');const on=await till('MG4.on',6000),w=on&&await ev('CG2_NOW');await sleep(900);const s=await ev('document.getElementById("mg4T").textContent');if(what)await G.shot(what);await p.click('#mg4Skip');const end=await till('!BN3.busy&&!MG4.on',8000);
    ok(`${s}: its one step is ${step}, and it's made`,on&&end&&await ev(`(()=>{const d=MG4R['${key}'];return d.steps.length===1&&d.steps[0].k==='${step}';})()`),[on,w,end]);await ev('BN3.open&&bn3Close()');};
  await byHand('saw','work','b_work:plank','saw');await byHand('','work','b_work:chest','saw');await byHand('','work','b_work:leg','saw');await byHand('dough','stove','cook:pie','roll');await byHand('','stove','cook:cornbread','roll');
  // the block: asked once, then by yourself, then by Ezra
  const block=`(()=>{SET7.butcher='self';S.coop=1;S.henN=3;henSync();bn3S().leg=1;S.benches.butcher=true;__fill([]);bn3Open('butcher');BN3.el.querySelector('[data-k="b_butcher:hen"]').click();return 1;})()`;
  await ev('SET7.butchAsked=false');await ev(block);await p.click('#bn3Hand');ok('the block asks first who does it',await till("!!$('bn3Self')&&!!$('bn3Ezra')&&!BN3.busy",3000));await G.shot('block');
  await p.click('#bn3Self');ok('yourself: the block opens',await till('BN3.busy&&(MG4.on||CG.on)',6000));await p.click('#mg4Skip').catch(()=>{});ok('and ends, and the bench is free again',await till('!BN3.busy',9000));await ev('BN3.open&&bn3Close()');
  await ev("(SET7.butcher='ezra',S.coop=1,S.henN=3,henSync(),S.bgParcel=[])");await ev(block.replace("SET7.butcher='self';",''));await p.click('#bn3Hand');ok('Ezra: she goes, the parcel comes tomorrow, nothing is stuck',await till("S.bgParcel.length===1&&!BN3.busy&&!MG4.on",4000),await J('[S.bgParcel,BN3.busy]'));await ev("(BN3.open&&bn3Close(),set7('butcher','self'),1)");
  // the errands' own: every step of the script that asks for a game has one that exists, or the new one in its place
  const T=[];for(const f of fs.readdirSync(path.join(__dirname,'../../docs/script')).filter(f=>/^CH\d+\.q\.json$/.test(f)))JSON.parse(fs.readFileSync(path.join(__dirname,'../../docs/script',f))).quests.forEach(q=>q.steps.forEach(s=>{if(s.do==='game')T.push([q.id,s.steps.map(x=>x.k)]);}));
  ok(`the script's own games (${T.map(t=>t[0]).join(', ')}) are all here`,T.length>=3&&await ev(`${JSON.stringify(T)}.every(t=>t[1].every(k=>!!S4[k]))`),T);
  // a fish
  await ev(`(()=>{st3S().tools.rod=1;S.rod=1;S.hour=10;S.room=null;__fill([]);const s=S.slots.findIndex(x=>x);for(const e of document.querySelectorAll('.sheet:not([hidden])'))e.hidden=true;S.paused=false;return 1;})()`);
  const w=await J(`(()=>{const q=PL.pond||[60,20],c=[];for(let r=0;r<16;r+=.5)for(let a=0;a<24;a++){const x=fishSpot.x+Math.cos(a/24*6.283)*r,z=fishSpot.z+Math.sin(a/24*6.283)*r;if(waterAt(x,z))continue;const p={x,z};collide(p,.3);if(Math.hypot(p.x-x,p.z-z)>.02)continue;for(const [d,fx,fz] of [['S',0,1],['N',0,-1],['E',1,0],['W',-1,0]])if(waterAt(x+fx*1.6,z+fz*1.6)&&waterAt(x+fx*1.2,z+fz*1.2))return [x,z,d,fx,fz];}return null;})()`);
  if(ok('there is water to stand by',!!w)){await ev(`(P.x=${w[0]},P.z=${w[1]},P.dir='${w[2]}',P.fx=${w[3]},P.fz=${w[4]},P.anim=null,camT.x=P.x,camT.z=P.z,1)`);await sleep(500);await ev('fishAct()');await sleep(600);await ev('fishAct()');
    ok('the line goes out',await till("/wait|bite/.test(fish.state)",9000),await J('[fish.state,S.mode,S.paused]'));let on=false;for(let k=0;k<200&&!on;k++){if(await ev("fish.state==='bite'"))await ev('fishAct()');await sleep(120);on=await ev('MG.on');}ok('something takes it, and the bite begins',on,await J('[fish.state,fish.t]'));await G.shot('fish');}
  ok('no page error',!G.E.length,G.E);await G.c.close();};
const LAB=`(()=>{const o=[];for(const i of interact){try{if(i.on&&!i.on())continue;const l=i.label?i.label():'';if(/ring toss|crow shoot|ring the bell|bob for|prize|your table|carve|carving|weigh|the scale|cards|tent|dance|market stall/i.test(l))o.push(l);}catch(e){}}return o;})()`;
PART.days=async b=>{const G=await open(b,'?v3=1&sh=1'),{ev,J,till}=G;const at=async(d,h)=>{await ev(`(S.day=${d},S.hour=${h},S.room=null,fDress(),1)`);await sleep(700);return J(LAB);};
  let L=await at(7,12);ok('the 7th: the market’s stall, and none of the old games',L.join()==='Market stall',L);L=await at(14,12);ok('the 14th: nothing of the old weigh-in',!L.length,L);
  L=await at(28,12);ok('the 28th: no old booth can be played',!L.length,L);ok('and no old game starts, whoever asks',await ev("(f2Play('bell'),fToss(),!MG4.on&&!$('fGame'))"));ok('no tickets on the screen',await ev("!$('f2Chip')||getComputedStyle($('f2Chip')).display==='none'"));
  for(const [d,h] of [[7,14.5],[14,15.8]]){await ev(`(()=>{S.day=${d};S.hour=${h};const n=npcById('hale');n.vis=true;P.x=n.x;P.z=n.z+1;return 1;})()`);await sleep(600);const l=await ev("(()=>{const c=computeContext();return c?c.label:'';})()");ok(`Hale, the ${d}th: no old judging`,!/^Hale: /.test(l),l);}
  L=await at(21,17.2);ok('the 21st: you can ask for a dance',L.join()==='Ask someone to dance',L);const h0=await ev("(addFriend('mae',500),hearts('mae'))");await ev("fRhythm('mae')");await sleep(300);ok('and you dance, without a game',await ev("!$('fGame')&&!S.paused&&!!S.fest['dance'+S.day]"),h0);
  ok('no page error',!G.E.length,G.E);await G.c.close();};
// a simple hand at the forge: holds till the iron's the right colour, lets go, and strikes when a thick place comes
const HAND=`(()=>{const K=t=>dispatchEvent(new KeyboardEvent(t,{code:'Space',bubbles:true,cancelable:true})),f=()=>{const G=SM3.on;if(!G)return;
  if(G.ph==='fire'){const [a,b]=G.kind==='work'?[.62,.7]:[.79,.8];if(!G.held&&G.t>.4&&G.heat<a)K('keydown');else if(G.held&&G.heat>b)K('keyup');}
  else if(G.ph==='strike'&&!G.held&&!G.sw&&!G.struck&&G.cur&&G.cur.h>.12&&G.bt<.3)K('keydown');else if(G.held)K('keyup');requestAnimationFrame(f);};f();return 1;})()`;
PART.forge=async b=>{const G=await open(b,'?v3=1&sh=1'),{p,ev,J,till}=G;await ev(FILL);await ev("(window.__told=[],v3On('craft',e=>__told.push(e.v+':'+e.k)),1)");
  await ev("(()=>{const R=ROOMS.shop_forge,n=npcById('gideon');S.hour=10;S.room='shop_forge';P.x=R.ox+3;P.z=R.oz+4.7;P.dir='N';P.fx=0;P.fz=-1;n.room='shop_forge';n.vis=true;n.x=R.ox+4.4;n.z=R.oz+3.6;bn3S().know={};if(S.benches)delete S.benches.furnace;return 1;})()");await sleep(300);
  const near="(()=>{const c=computeContext();return c?c.label:'';})()";ok('before he has taught you, the anvil is his',!/Work at the anvil/.test(await ev(near)));await ev('bn3S().know.furnace=1');await sleep(200);ok('then you can work at it',await till(near+"==='Work at the anvil'",3000),await ev(near));
  const things=await J('Object.keys(SM3.K)');ok('nine things to strike, and each is one the benches know',things.length===9&&await ev("Object.keys(SM3.K).every(k=>{const [v,r]=k.split(':');return vendors[v].rows().some(x=>x.k===r);})"),things);
  const pick=async key=>{await ev(`(()=>{const [v,k]='${key}'.split(':');__fill(bn3Needs(v,vendors[v].rows().find(r=>r.k===k)));computeContext().act();return 1;})()`);await till("BN3.open==='anvil'",3000);if(/weapon/.test(key))await p.click('#bn3Tabs [data-t="1"]');await p.click(`#bn3Grid [data-k="${key}"]`);};
  await pick('b_forge:nails');ok('one button there: strike it yourself',await ev("!!$('bn3Hand')&&!$('bn3Go')&&/Strike it yourself/.test($('bn3Hand').textContent)"));await p.click('#bn3Hand');ok('no window: the forge itself, and the panel out of the way',await till("SM3.on&&BN3.el.hidden&&!$('sm3').hidden",3000));
  ok('you at the chain, Gideon at the fire',await till("P.dir==='N'&&npcById('gideon').dir==='N'",3000));await G.shot('forge_fire');await ev(HAND);ok('he takes it to the anvil, and you face each other over it',await till("SM3.on&&SM3.on.ph==='strike'&&P.dir==='E'&&npcById('gideon').dir==='W'",20000));await G.shot('forge_strike');
  ok('the nails are made, and the panel is back',await till("!SM3.on&&BN3.open==='anvil'&&!BN3.el.hidden&&inv('nails')>=20&&!BN3.busy",40000),await J("[inv('nails'),!!SM3.on,BN3.open]"));ok('struck well, they have their stars',await ev("(S.iq.nails||[]).slice(2).reduce((a,b)=>a+b,0)>=20"),await J('S.iq.nails'));
  const at=await J("[P.x-ROOMS.shop_forge.ox,P.z-ROOMS.shop_forge.oz]");ok('the picture is the size it was, and you can walk on',await ev("!view.style.transform&&!document.body.classList.contains('sm3')&&!MG4.on"),at);await ev('BN3.open&&bn3Close()');await sleep(200);ok('the day goes on',await ev('!S.paused&&!P.anim'));
  await ev("(P.x=ROOMS.shop_forge.ox+3,P.z=ROOMS.shop_forge.oz+4.7,1)");await sleep(300);await pick('b_weapon:sickle');await p.click('#bn3Hand');await till('!!SM3.on',3000);await sleep(400);await p.click('#sm3Out');ok('let him finish: it’s made all the same',await till("!SM3.on&&!BN3.busy&&__told.includes('b_weapon:sickle')",5000),await J('__told'));await ev('BN3.open&&bn3Close()');
  for(const [nm,what] of [['The bellows','he hammers at his own work'],['The lamp glass','he turns the glass']]){await ev(`(()=>{window.__q=-1;mg4Run({scene:'forge',steps:[{k:'bellows',band:[.5,.82]}]},'${nm}',q=>{window.__q=q;});return 1;})()`);const on=await ev("!!SM3.on&&SM3.on.kind==='work'");await ev(HAND);await sleep(2500);await G.shot(nm.replace(/ /g,'_'));ok(`${nm}: the errand has the new chain, ${what}, and a steady hand does it well`,on&&await till('!SM3.on&&__q>=.6&&!S.paused',30000),await J('[__q,!!SM3.on]'));}
  await ev("(()=>{window.__q=-1;mg4Run({scene:'forge',steps:[{k:'bellows',band:[.55,.82]}]},'The bellows',q=>{window.__q=q;});return 1;})()");ok('nobody at the chain: the coals go down, and he says so in the end',await till('!SM3.on&&__q>=0&&__q<.35',30000),await ev('__q'));
  ok('no page error',!G.E.length,G.E);await G.c.close();};
PART.old=async b=>{const G=await open(b,''),{p,ev,J,till}=G;
  const R=await J(`(()=>{const o=[];for(const v of CRAFT_VENDORS)for(const r of vendors[v].rows())if(!CG3_RECIPES[v+':'+r.k]&&!CG2_STEPS[v+':'+r.k]&&!MG4R[v+':'+r.k])o.push(v+':'+r.k);return [CRAFT_VENDORS.size,o,MG4R['cook:pie'].steps.map(s=>s.k).join()];})()`);
  ok('the old game: every recipe still has its own game',R[0]>=9&&!R[1].length&&R[2]==='roll,pour,crimp,bake',R);
  await ev("(S.day=28,S.hour=12,S.room=null,S.coins=100,1)");await sleep(500);const L=await J(LAB);ok('its booths are up on the 28th',L.some(l=>/Ring toss/.test(l))&&L.some(l=>/bell/.test(l))&&L.some(l=>/Crow shoot/.test(l)),L);
  await ev("f2Play('bell')");ok('and can be played',await till('MG4.on',4000));ok('nothing of the new game runs',await ev("!V3.on&&OUT3.games===0"));ok('no page error',!G.E.length,G.E);await G.c.close();};
(async()=>{const b=await chromium.launch();for(const k of ONLY?ONLY.split(','):Object.keys(PART)){console.log('-- '+k);const t=Date.now();try{await PART[k](b);}catch(e){ok(k+' ran to its end',false,String(e.stack||e).slice(0,500));}console.log(`   ${((Date.now()-t)/1000).toFixed(0)} s`);}
  await b.close();console.log(`${n-bad} of ${n} passed`);process.exit(bad?1:0);})();
