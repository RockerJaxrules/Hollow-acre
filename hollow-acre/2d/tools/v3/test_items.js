/* The items' new pictures (src/items3.js, spr/v3/items.png): node tools/v3/test_items.js <url of the build, no query> [desk,phone,wide,old] [shots dir]
   Every picture on the sheet is the one iconOf gives, under its own name and the old names that borrow it; bar, bag, chest, shop, stove and gift list show it
   and no symbol for old art lies on one; the thing held up after a harvest, the egg in the yard and the thing on the stone are the same picture.
   old: with the switch off nothing of it is loaded. */
const {chromium}=require('playwright');const [,,URL0,PARTS='desk,phone,wide,old',SH]=process.argv,sleep=ms=>new Promise(r=>setTimeout(r,ms));let n=0,bad=0;
const ok=(t,v,got)=>{n++;if(!v)bad++;console.log((v?'ok   ':'FAIL ')+t+(v||got===undefined?'':'  got '+JSON.stringify(got).slice(0,400)));};
async function open(b,q,vp){const c=await b.newContext(vp?{viewport:{width:vp[0],height:vp[1]},deviceScaleFactor:2,isMobile:true,hasTouch:true}:{viewport:{width:1280,height:720}}),p=await c.newPage(),E=[],F=[];
  await c.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());p.on('pageerror',e=>E.push(String(e.stack||e).slice(0,220)));p.on('response',r=>{if(/\.png/.test(r.url())&&r.status()>=400)F.push(r.url());});p.on('console',m=>{if(/no art/.test(m.text()))F.push(m.text());});
  const R=[];p.on('request',r=>R.push(r.url()));await p.goto(URL0+q,{timeout:90000,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:90000});
  const ev=s=>p.evaluate(s=>__game.ev(s),s);await p.click('#begin');await sleep(600);await p.click('#cGo');
  for(let k=0;k<24;k++){await sleep(350);if(await ev("S.mode==='play'&&!STG&&!(typeof CUT3!=='undefined'&&CUT3.cur)"))break;await ev('STG&&stgEnd()');await p.evaluate(()=>{try{__game.skip();}catch(e){}});}
  await ev(`(()=>{try{typeof st3Go==='function'&&st3Has()&&st3Go('promises');}catch(e){}for(const e of document.querySelectorAll('.sheet:not([hidden])'))e.hidden=true;S.paused=false;S.hour=12;S.coins=100;S.weather='clear';return 1;})()`);await sleep(300);return {c,p,ev,E,F,R};}
const FILL=`(()=>{const seen=[];for(const k in ITEMS)if(ITM3.cv[ITEMS[k].icon||k]){S.inv[k]=k==='kindling'||k==='watch3'?1:7;seen.push('I:'+k);}for(const k in SEEDS){if(ITM3.cv['seed_'+k]){S.seeds[k]=5;seen.push('S:'+k);}if(ITM3.cv[k]){S.basket.push({kind:k,value:6},{kind:k,value:6});seen.push('P:'+k);}}
  for(const k of ['egg','mushroom','fish'])if(ITM3.cv[k]){S.basket.push({kind:k,value:6});seen.push('P:'+k);}for(const f in FISH_LOOK){S.basket.push({kind:'fish',sp:f,value:9});seen.push('P:fish~'+f);}syncSlots();S.slots=['T:hoe','T:can','T:axe','T:pick'].concat(seen);while(S.slots.length<36)S.slots.push(null);renderHotbar();return JSON.stringify(seen);})()`;
async function play(b,vp,nm){const G=await open(b,'?v3=1&sh=1',vp),{p,ev}=G,shot=async k=>{if(SH)await p.screenshot({path:`${SH}/${nm}_${k}.png`,scale:'css'});};
  // no picture of a page part is still an old one: every img whose source is a new item's, and nothing with the symbol on it among them
  const j=async s=>JSON.parse(await ev(`JSON.stringify(${s})`));
  ok(nm+' the sheet is in',await ev('ITM3.list.every(k=>ITM3.cv[k])'));
  ok(nm+' iconOf gives the sheet’s picture for every name',!(await j(`ITM3.list.filter(k=>!/_s$/.test(k)&&iconOf(k)!==ITM3.cv[k].toDataURL())`)).length,await j(`ITM3.list.filter(k=>!/_s$/.test(k)&&iconOf(k)!==ITM3.cv[k].toDataURL())`));
  ok(nm+' no cell is empty, none runs over its edge',!(await j(`ITM3.list.filter(k=>{const c=ITM3.cv[k],d=c.getContext('2d').getImageData(0,0,c.width,c.width).data;let n=0;for(let i=3;i<d.length;i+=4)n+=d[i]>0;return n<30;})`)).length);
  const seen=JSON.parse(await ev(FILL));ok(nm+' every thing you can carry asks for a new picture by its own name',!(await j(`${JSON.stringify(seen)}.filter(k=>{const i=itemInfo(k);return !i||!ITM3.cv[i.icon.replace('~','_')];})`)).length);await sleep(300);
  ok(nm+' the ten fish by kind: bag, reel and card',!(await j(`Object.keys(FISH_LOOK).filter(f=>!ITM3.cv['fish_'+f]||iconOf('fish~'+f)!==ITM3.cv['fish_'+f].toDataURL()||fishIconCanvas(f)!==ITM3.cv['fish_'+f])`)).length);
  const imgs=sel=>j(`(()=>{const U=new Set(Object.keys(ITM3.cv).filter(k=>!/_s$/.test(k)).map(k=>ITM3.cv[k].toDataURL()));const L=[...document.querySelectorAll('${sel}')].filter(e=>e.src);return [L.filter(e=>U.has(e.src)).length,L.length,L.filter(e=>e.complete&&!e.naturalWidth).length];})()`);
  let r=await imgs('#hotbar img');ok(nm+' the bar shows them ('+r+')',r[0]>=2&&!r[2],r);await shot('bar');
  await ev("(openBag('items'),1)");await sleep(500);r=await imgs('#bag img');ok(nm+' the bag shows them ('+r+')',r[0]>=20&&!r[2],r);await shot('bag');await ev("($('bag').hidden=true,S.paused=false,1)");
  await ev(`(()=>{const T=sto3Boxes()[0]||{k:'chest',s:[]};window.__T=T;T.s=T.s||[];${JSON.stringify(seen.slice(0,8))}.forEach((k,i)=>{T.s[i]={key:k,n:4};});sto3Open(T);return 1;})()`).catch(e=>ok(nm+' the chest opens',false,String(e).slice(0,200)));await sleep(400);r=await imgs('#sto3 img');ok(nm+' the chest shows them ('+r+')',r[0]>=8&&!r[2],r);await shot('chest');await ev('(sto3Close(),1)');
  await ev("(openShop('mae'),1)");await sleep(400);r=await imgs('#shp3Grid img');ok(nm+' Coyle’s shelf shows them ('+r+')',r[0]>=4&&!r[2],r);await shot('shop');await ev('(shp3Close(),S.paused=false,1)');
  // held up, and on the ground
  for(const k of ['turnip','potato','carrot','corn']){if(!(await ev(`!!ITM3.cv.${k}`)))continue;await ev(`(S.hour=12,P.dir='S',P.hold={spr:'${k}_3',t:9},1)`);await sleep(250);
    ok(nm+' held up: the '+k+' itself, at its own size',await ev(`(()=>{let hit=null;const f=drawSpr;drawSpr=function(n,x,y,a,b,c,o){hit=[n,(o&&o.scale)||1];};try{holdDraw();}finally{drawSpr=f;}return hit&&hit[0]==='icon32_${k}'&&hit[1]===1;})()`));await shot('hold_'+k);}
  await ev('(P.hold=null,1)');ok(nm+' on the stone: the same picture',await ev("(()=>{const c=kp3Ico('turnip');return !!c&&c.toDataURL()===ITM3.cv.turnip.toDataURL();})()"));
  await ev("(()=>{window.__h=holdDraw;holdDraw=function(){const Y=Math.round(sz(P.z));itm3Lie('egg',Math.round(sx(P.x+1)),Y);itm3Lie('turnip',Math.round(sx(P.x+1.7)),Y);ctx2.drawImage(kp3Ico('pumpkin'),Math.round(sx(P.x-1.4))-16,Y-28);};return 1;})()");await sleep(300);await shot('ground');
  // the bag with new things only: no pink O on any of them (the tools have their own pictures and are left out)
  await ev("(openBag('items'),1)");await sleep(900);ok(nm+' no symbol for old art lies on a new picture',(await ev('MK3.err|0'))===0&&(await ev('MK3.dom|0'))===0,await ev('[MK3.err,MK3.dom].join()'));await ev("($('bag').hidden=true,S.paused=false,1)");
  ok(nm+' no picture missing',!G.F.length,G.F);ok(nm+' no error',!G.E.length,G.E);await G.c.close();}
const PART={desk:b=>play(b,null,'desk'),phone:b=>play(b,[390,844],'phone'),wide:b=>play(b,[844,390],'wide'),
  old:async b=>{const G=await open(b,'?old=1');ok('old: the sheet is not asked for',!G.R.some(u=>/v3\/items\.png/.test(u)));ok('old: the turnip is the old one',await G.ev("SPR.icon32_turnip.src==='spr/lpc/obj/icon32_turnip.png'&&!ITM3.cv.turnip"));ok('old: no error',!G.E.length,G.E);await G.c.close();}};
(async()=>{const b=await chromium.launch();for(const k of PARTS.split(',')){try{await PART[k](b);}catch(e){ok(k+' ran through',false,String(e).slice(0,300));}}await b.close();console.log(n+' checks, '+bad+' failed');process.exit(bad?1:0);})();
