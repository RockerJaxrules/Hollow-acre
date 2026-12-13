/* Tool sheets built on first use, and friends in 2x (flag on). Opens a readable build with ?hd=1 and checks:
   - a new look builds only its walking sheet; a tool's swing sheet is built the first time that tool is drawn, its 1x sheet drawn until
     then (so nothing blanks);
   - three friends on screen (three looks, both bodies, 2x hair) are each composed in 2x and drawn from it;
   - a friend who leaves the screen is let go a few seconds later, and their composed sheets with them;
   - memory: the composed sheets held for you alone, with the three friends on screen, and after they leave; the peak while composing.
   Usage: node test_peers2x.js <url of the build> [outdir]       PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html',OUT=process.argv[3]||null;if(OUT)fs.mkdirSync(OUT,{recursive:true});
let fails=0;const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info):''));};
const MB=b=>+(b/1048576).toFixed(1);
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
  await pg.goto(url+(url.includes('?')?'&':'?')+'hd=1',{timeout:120000});
  await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});
  await pg.waitForFunction(()=>__game.ev('!!HD.spr.farmer'),null,{timeout:30000}).catch(()=>{});await pg.waitForTimeout(800);
  const ev=c=>pg.evaluate(c=>__game.ev(c),c);
  const held=`(()=>{let comp=0;const seen=new Set();for(const [k,im] of Object.entries(HD.img))if(k.startsWith('hd:')&&im&&!seen.has(im)){seen.add(im);comp+=im.width*im.height*4;}for(const f of Object.values(HD.fist))if(f&&f.c&&!seen.has(f.c)){seen.add(f.c);comp+=f.c.width*f.c.height*4;}
    let layers=0;for(const h of Object.values(HD.spr))if(h.layer&&HD.img[h.src])layers+=HD.img[h.src].width*HD.img[h.src].height*4;return {comp,layers,peak:HD.peak||0,ph:WDH.phPeak||0};})()`;
  // ---- tool sheets on first use (today's 2x path, PIPELINE.md §8: checked with the player sheet v2 set aside, as test_hd does, since with it on the
  // player is never drawn from these sheets: V2_PLAYER_QA.md B1)
  let r=await ev(`(async()=>{S.hour=11;S.paused=false;const P2=HD.pl2;HD.pl2=null;const before=['_hoe','_can','_pick','_axe','_rod'].map(t=>!!HD.spr['farmer'+t]);
    const m=SPR.farmer_hoe;ctx2.fillStyle='#ff00ff';ctx2.fillRect(150,80,60,80);drawSpr('farmer_hoe',180,150,'thrust','S',3);   /* the first draw: the 1x sheet, and the 2x one asked for */
    const first=ctx2.getImageData((180-m.ax)*HD.k,(150-m.ay)*HD.k,m.fw*HD.k,m.fh*HD.k).data;let drawn=0;for(let i=0;i<first.length;i+=4)if(!(first[i]===255&&first[i+1]===0&&first[i+2]===255))drawn++;
    await wdHDReady();await new Promise(r=>setTimeout(r,300));HD.pl2=P2;return {before,drawn,after:!!HD.spr.farmer_hoe,fist:!!HD.fist.farmer_hoe,others:['_can','_pick','_axe','_rod'].map(t=>!!HD.spr['farmer'+t])};})()`);
  ok('a new look builds only its walking sheet in 2x',r.before.every(v=>!v),r.before);
  ok('first use of a tool: drawn from its 1x sheet at once, its 2x sheet built for the next frames',r.drawn>500&&r.after&&r.fist&&r.others.every(v=>!v),r);
  const mine=await ev(held);
  // ---- three friends on screen
  r=await ev(`(async()=>{const looks=[];const pick=(id)=>WD.reg.find(e=>e.pos==='hair'&&e.layer==='pl_hair_'+id)||WD.reg.find(e=>e.pos==='hair'&&e.layer&&HD.spr[e.layer]);
    for(const [hair,body,g] of [['bangs','f','w'],['spiky','m','m'],['curly','f','t']]){const w=JSON.parse(JSON.stringify(S.look.w));const h=pick(hair);if(h)w.it.hair=h.id;w.c.hair=['#9a5a2a','#14100e','#d8c27a'][looks.length];
      const lk=Object.assign({},lookMini(),{w:wdEnc(w),body,gender:g});looks.push(lk);await peerSprite(lk);}
    CO.peers=looks.map((lk,i)=>({peer:'t'+i,presence:{n:['Robin','Sam','Kit'][i],x:P.x-2+i*2,z:P.z+1.2,lk,day:2,r:S.room||'',d:'S',c:'idle'},updatedAt:Date.now()}));
    const names=looks.map(lk=>peerName(lk,''));window.__T={looks,names};
    const t0=performance.now();while(performance.now()-t0<15000){await new Promise(r=>setTimeout(r,200));if(names.every(n=>HD.spr[n]&&HD.img['hd:'+n]))break;}
    await new Promise(r=>setTimeout(r,600));return {names,built:names.map(n=>!!(HD.spr[n]&&HD.img['hd:'+n])),bodies:names.map(n=>WDH.peers[n]&&WDH.peers[n].w&&WDH.peers[n].w.body)};})()`);
  ok('three friends on screen are each composed in 2x',r.names.every(n=>/^peer/.test(n))&&r.built.every(v=>v),r);
  // drawn from their 2x sheets: a friend's frame on the view has detail finer than a game pixel
  const d=await ev(`(()=>{const n=__T.names[0],m=SPR[n],X=200,Y=150,k=HD.k;ctx2.fillStyle='#ff00ff';ctx2.fillRect(X-40,Y-80,80,100);drawSpr(n,X,Y,'idle','S',0);const a=ctx2.getImageData((X-m.ax)*k,(Y-m.ay)*k,m.fw*k,m.fh*k).data,W=m.fw*k;
    let fine=0;for(let y=0;y<m.fh;y++)for(let x=0;x<m.fw;x++){const i=((2*y)*W+2*x)*4;for(const j of [i+4,i+W*4,i+W*4+4])if(a[j]!==a[i]||a[j+1]!==a[i+1]||a[j+2]!==a[i+2]){fine++;break;}}return fine;})()`);
  ok('a friend is drawn from their 2x sheet',d>50,{finerThanAGamePixel:d});
  if(OUT){await pg.waitForTimeout(400);await pg.screenshot({path:path.join(OUT,'friends_2x.png')});}
  const three=await ev(held);
  // ---- they leave the screen: let go
  await ev(`CO.peers.forEach(p=>{p.presence.x+=200;});1`);await pg.waitForTimeout(4500);
  r=await ev(`({left:__T.names.map(n=>!!HD.spr[n]||!!HD.img['hd:'+n]),peers:Object.keys(WDH.peers).length})`);
  ok('friends who leave the screen are let go',r.left.every(v=>!v)&&r.peers===0,r);
  const gone=await ev(held);
  console.log(`memory (2x, decoded): you alone ${MB(mine.comp)} MB composed; with three friends on screen ${MB(three.comp)} MB; after they leave ${MB(gone.comp)} MB; layer sheets held ${MB(three.layers)} MB; peak while composing ${MB(three.peak)} MB of sheets plus ${MB(three.ph)} MB of row copies`);
  ok('no page errors',errs.length===0,errs.slice(0,3));
  await b.close();console.log(fails?`${fails} FAILED`:'ALL PASS');process.exit(fails?1:0);})();
