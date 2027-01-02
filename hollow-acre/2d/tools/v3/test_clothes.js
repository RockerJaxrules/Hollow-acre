/* Every piece of every list of the maker and the wardrobe (decision 219), put on him and on her and looked at from four sides:
     node tools/v3/test_clothes.js <url of the build, no query> [her|him] [list] [hat|top|...: only that list, half a minute]
   A piece that is offered must show something, be drawn new, look like no other piece of its list, and no underclothes may show past it in any frame.
   A hat's sheet holds two marks no screen may ever show, #00ffff (the shade under its brim) and #ff00ff (the hair it cuts): with every hat on they are looked for in the
   maker's picture, in all its tiles and in every sheet of the figure in the world.
   What isn't drawn must not be offered (136); "list" prints those too, so that what is left to draw can be read off. */
const {chromium}=require('playwright');const [,,BASE,...A]=process.argv,WHO=A.find(a=>/^(her|him)$/.test(a)),LIST=A.includes('list'),ONE=A.find(a=>!/^(her|him|list)$/.test(a));let bad=0,n=0;const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const ok=(w,v,got)=>{n++;if(!v)bad++;console.log((v?'ok   ':'FAIL ')+w+(v?'':'  '+(Array.isArray(got)?got.join('; '):JSON.stringify(got)).slice(0,1200)));};
// the worn look's own sheet: the four standing figures as one number, and how many frames show underclothes
const SEEN=`(()=>{const im=IMG[SPR.farmer.src],c=document.createElement('canvas');c.width=432;c.height=20*64;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(im,0,0);
 let h=5381;const q=x.getImageData(0,8*64,48,256).data;for(let i=0;i<q.length;i+=4)h=(Math.imul(h,33)^(q[i+3]>127?q[i]<<16|q[i+1]<<8|q[i+2]:0))|0;
 const d=x.getImageData(0,0,432,20*64).data,U=new Set([0x3e3345,0x5c4852,0x745e5a,0x877761]),F={};let t=0;for(let i=0;i<d.length;i+=4)if(d[i+3]>127&&U.has(d[i]<<16|d[i+1]<<8|d[i+2])){const p=i/4,k=(p/432/64|0)+'.'+((p%432)/48|0);F[k]=(F[k]||0)+1;t++;}
 return JSON.stringify([h,t,Object.entries(F).slice(0,4).map(e=>e.join(':'))]);})()`;
// where a hat's marks are seen: which=pv the maker's big picture, th its tiles, w the figure's own sheets (walking, tools, things in the hands, the ladder and Max)
const MARKS=which=>`(()=>{const at={},c=document.createElement('canvas'),look=(n,im)=>{if(!im||!im.width)return;c.width=im.width;c.height=im.height;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(im,0,0);const d=x.getImageData(0,0,c.width,c.height).data;
  for(let i=0;i<d.length;i+=4)if(d[i+3]&&d[i+2]===255&&(d[i]===0&&d[i+1]===255||d[i]===255&&d[i+1]===0))at[n]=(at[n]||0)+1;};
  ${which==='pv'?"look('picture',document.getElementById('cPrev'));":which==='th'?"for(const t of document.querySelectorAll('canvas[data-th^=\"hat:\"]'))look('tile '+t.dataset.th,t);":
    "const K=new Set(Object.keys(SPR).filter(k=>/^farmer/.test(k)).map(k=>SPR[k].src));for(const k of [...K,...Object.keys(IMG).filter(k=>/^(hn|al):/.test(k))])look('world '+k.slice(0,40),IMG[k]);"}
  return JSON.stringify(Object.entries(at).map(e=>e.join(': ')));})()`;
(async()=>{const b=await chromium.launch(),c=await b.newContext({viewport:{width:1280,height:720},serviceWorkers:'block'});await c.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const p=await c.newPage(),E=[];p.on('pageerror',e=>E.push(String(e.stack||e).slice(0,240)));await p.goto(BASE+'?v3=1&sh=1',{timeout:90000,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:120000});
  const ev=s=>p.evaluate(s=>__game.ev(s),s),till=async s=>{for(let i=0;i<80;i++){if(await ev(s))return true;await sleep(100);}return false;};await p.click('#begin');await till("WDU.on&&SH.idx&&MK3.stand");await sleep(700);
  const wear=async set=>{await ev(`(${set},wdSync(),applyLook(),1)`);await till('(()=>{const p=shPlan(S.look.w);return !!p&&shReady(p)&&!SH.pend;})()');await ev('(applyLook(),1)');await sleep(20);return JSON.parse(await ev(SEEN));};
  for(const bd of ['f','m']){const who=bd==='f'?'her':'him';if(WHO&&WHO!==who)continue;const start=`S.look.w=shSampleLook('${bd}')`;await ev(`(gdSet('${bd==='f'?'w':'m'}','${bd}'),${start},wdSync(),1)`);await sleep(400);
    const cats=JSON.parse(await ev("JSON.stringify(Object.entries(WD.cats).filter(([k,L])=>Array.isArray(L)&&k!=='base'"+(ONE?`&&k==='${ONE}'`:'')+").map(([k,L])=>[k,L.map(e=>e.id)]))")),base=await wear(start),none=[],same=[],under=[],off=[],mark=[];let worn=0,hats=0,tiles=0;
    for(const [k,L] of cats){const by=new Map(),empty=/^(top|bottom|shoes|hair)$/.test(k)?null:(await wear(`${start},delete S.look.w.it['${k}']`))[0];
      for(const id of L){if(!await ev(`sh1Has('${bd}','${k}','${id}')`)){off.push(k+':'+id);continue;}
        // (a piece with no colour of its own takes the one worn before: every piece of a list is put on over the same look)
        const [h,t,f]=await wear(`${start},S.look.w.it['${k}']='${id}'`);worn++;if(empty!==null&&h===empty&&!/^(none|bald)$/.test(id))none.push(k+':'+id);if(by.has(h))same.push(`${k}:${id} = ${by.get(h)}`);else by.set(h,id);if(t>base[1])under.push(`${k}:${id} ${f}`);
        if(k==='hat'){hats++;await ev("(WDU.tab='head',wduChanged(true),1)");await sleep(350);for(const q of ['pv','w'])for(const m of JSON.parse(await ev(MARKS(q))))mark.push(id+' '+m);}}
      if(k==='hat'){tiles=await ev(`document.querySelectorAll('canvas[data-th^="hat:"]').length`);for(let i=0;i<tiles;i+=4){await ev(`(document.querySelectorAll('canvas[data-th^="hat:"]')[${i}].scrollIntoView({block:'center'}),wduThumbsAll(),1)`);await sleep(250);await till('!WDU.q.length');}
        mark.push(...JSON.parse(await ev(MARKS('th'))));}}
    console.log(`     ${who}: ${worn} pieces can be worn, ${off.length} are not drawn and not offered`);if(LIST){const g={};for(const o of off){const [k,i]=o.split(':');(g[k]=g[k]||[]).push(i);}for(const k in g)console.log(`       ${k}: ${g[k].join(' ')}`);}
    if(!ONE||ONE==='hat')ok(`${who}: no mark of a hat's sheet is on a screen (${hats} hats, ${tiles} tiles)`,hats>0&&tiles>0&&!mark.length,mark.length?mark:[hats,tiles]);
    ok(who+': every piece shows something',!none.length,none);ok(who+': no two pieces of a list look the same',!same.length,same);ok(who+': no underclothes past a garment in any frame',!base[1]&&!under.length,[`start ${base[1]} ${base[2]}`,...under]);}
  ok('no errors',!E.length,E);await b.close();console.log(bad?`${bad} of ${n} FAILED`:`${n} passed`);process.exit(bad?1:0);})().catch(e=>{console.log('FAIL stopped: '+String(e.stack||e).slice(0,400));process.exit(1);});
