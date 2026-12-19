/* The HUD portrait v2 (src/hudface2.js, tools/art2x/HUD2.md): the face beside the clock, cut from the player sheet v2. Opens a readable
   build and checks:
   - flag off: the module is not there and the box keeps today's 19x16 face;
   - flag on, for LOOKS on both bodies (hairstyles, hats, a beard, glasses, face items, a second eye colour, three skin tones): the box's
     calm face is the world sprite's own idle frame facing you (the composed v2 sheet the world draws), cropped, pixel for pixel, so the
     portrait never drifts from the player;
   - each fear tier (calm, uneasy, scared, terrified, breaking) differs from every other by at least MIN px at the box's own size (1x);
   - a tier never changes what the over pass draws whole (the hair, hat, glasses, beard), except where its brows go over a fringe or brim;
   - the glance's two sides differ, the blink differs from calm, the blink while scared (a wince) differs from the plain blink;
   - a look the world still draws from today's path keeps today's 19x16 face, and the box comes back to v2 with a v2 look;
   - in play, terrified at night, the box is v2; no page errors.
   Usage: node test_hud2.js <url of the build> [outdir for pictures]       PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html',OUT=process.argv[3]||null;if(OUT)fs.mkdirSync(OUT,{recursive:true});
let fails=0;const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info):''));};
const MIN=40,DIST=24;   // px that differ by more than DIST in a channel, of the box's 57x48
const LOOKS=[
  ['default',{}],
  ['long hair, cowboy hat',{it:{hair:'long',hat:'cowboy'},c:{hair:'#9a5a2a',hat:'#6a4a2e'}}],
  ['full beard, round glasses',{it:{beard:'full',glasses:'round'},c:{hair:'#3a2416',beard:'#3a2416'}}],
  ['dark skin, afro',{it:{hair:'afro'},c:{skin:'#5e3a26',hair:'#14100e',eye:'#4a3020'}}],
  ['bob, face items, two eye colours',{it:{hair:'bob',brows:'arched',lips:'full',liner:'wing'},c:{skin:'#d49a70',eye:'#3a6a3a',eye2:'#6a3a7a',lip:'#a02a3a'}}],
  ['buzz, shaved brows, goatee',{it:{hair:'buzz',brows:'none',beard:'goatee'},c:{skin:'#f6d8c0'}}],
  ['pigtails, beanie',{it:{hair:'pigtails',hat:'beanie'},c:{hair:'#d8c27a',hat:'#3a4a6a'}}]];
const open=async(b,q)=>{const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
  await pg.goto(url+(q?(url.includes('?')?'&':'?')+q:''),{timeout:120000});
  await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});
  await pg.waitForTimeout(600);return {ctx,pg,errs,ev:c=>pg.evaluate(c=>__game.ev(c),c)};};
(async()=>{const b=await chromium.launch();
  // ---- flag off: today's HUD face, untouched
  {const P=await open(b,'');await P.ev(`S.hour=11;__fear.set(0);1`);await P.pg.waitForTimeout(1200);
    const r=JSON.parse(await P.ev(`(()=>{const cv=FEAR.cv;let n=0;if(cv){const d=cv.getContext('2d').getImageData(0,0,cv.width,cv.height).data;for(let i=3;i<d.length;i+=4)if(d[i])n++;}
      return JSON.stringify({mod:typeof __h2f,hd:HD.on,cv:cv&&[cv.width,cv.height],opaque:n});})()`));
    ok('flag off: no portrait v2, the box keeps today\'s 19x16 face',r.mod==='undefined'&&!r.hd&&r.cv&&r.cv[0]===19&&r.cv[1]===16&&r.opaque>200,r);
    ok('flag off: no page errors',P.errs.length===0,P.errs.slice(0,3));await P.ctx.close();}
  // ---- flag on
  const P=await open(b,'hd=1');const ev=P.ev;
  const apply=L=>ev(`(()=>{const w=S.look.w;w.it=Object.assign({hair:'short',top:'shirt',bottom:'trousers',shoes:'shoes'},${JSON.stringify(L.it||{})});
    w.c=Object.assign({},w.c,{skin:'#e8b48c',hair:'#6a4224',eye:'#3a5a7a'},${JSON.stringify(L.c||{})});applyLook();return 1;})()`);
  const ready=()=>ev(`(async()=>{const t0=performance.now();while(performance.now()-t0<30000){const s=wdSig(S.look.w)+pl2Body(S.look.w),B=PL2.built.get('farmer|move');
    if(B&&B.sig===s&&(__h2f.st().sig===s||!pl2Ok(S.look.w,'idle')))return true;pl2Get('farmer',S.look.w,'move');await new Promise(r=>setTimeout(r,200));}return false;})()`);
  const pics={};let matched=0,cases=0;const worst={tier:1e9,pair:''};
  for(const [name,L] of LOOKS)for(const bd of ['m','f']){
    await ev(`gdSet('${bd}','${bd}');1`);await apply(L);const rd=await ready();
    const r=JSON.parse(await ev(`(()=>{const st=__h2f.st();if(!st.live)return JSON.stringify({live:false,st});
      const cv=FEAR.cv,get=()=>Array.from(cv.getContext('2d').getImageData(0,0,cv.width,cv.height).data);const base={blink:false,glance:0,tear:false,sweat:false,shake:0};
      const draw=(t,o,k)=>{fearFaceDraw(t,Object.assign({},base,o),'t2h'+k);return get();};
      const calm=draw(0,{},'c'),T=[calm,draw(1,{glance:1},'1'),draw(2,{},'2'),draw(3,{sweat:true},'3'),draw(4,{},'4')],uL=draw(1,{glance:-1},'1l'),bl=draw(0,{blink:true},'b0'),bs=draw(2,{blink:true},'b2');
      const W=cv.width,H=cv.height;
      // the world sprite: the composed v2 sheet's idle facing you, frame 0, over the box's backdrop
      const B=PL2.built.get('farmer|move').c,c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');g.fillStyle='#3a2a1e';g.fillRect(0,0,W,H);
      const [x0,y0]=st.crop;g.drawImage(B,x0,y0,W,H,0,0,W,H);const wd=g.getImageData(0,0,W,H).data;
      let drift=0;for(let y=1;y<H;y++)for(let x=1;x<W;x++){const i=(y*W+x)*4;if(Math.max(Math.abs(wd[i]-calm[i]),Math.abs(wd[i+1]-calm[i+1]),Math.abs(wd[i+2]-calm[i+2]))>2)drift++;}
      const diff=(a,b2)=>{let n=0;for(let i=0;i<a.length;i+=4)if(Math.max(Math.abs(a[i]-b2[i]),Math.abs(a[i+1]-b2[i+1]),Math.abs(a[i+2]-b2[i+2]))>${DIST})n++;return n;};
      const pairs={};for(let a=0;a<5;a++)for(let k=a+1;k<5;k++)pairs[a+'-'+k]=diff(T[a],T[k]);
      // a tier leaves the over pass alone where it covers the frame whole, but for its own brows over a fringe or brim
      const over=[];let cmp=0;for(let t=1;t<=4;t++){const m=__h2f.mask(t);let n=0;for(let y=1;y<H;y++)for(let x=1;x<W;x++){const j=y*W+x,i=j*4;if(m[j]!==1)continue;cmp++;
        if(Math.max(Math.abs(T[t][i]-calm[i]),Math.abs(T[t][i+1]-calm[i+1]),Math.abs(T[t][i+2]-calm[i+2]))>2)n++;}over.push(n);}
      const pic=document.createElement('canvas');pic.width=W*5+8;pic.height=H;const pg2=pic.getContext('2d');
      T.forEach((d,t)=>{const id=new ImageData(new Uint8ClampedArray(d),W,H);pg2.putImageData(id,t*(W+2),0);});
      return JSON.stringify({live:true,st,cv:[W,H],drift,pairs,over,cmp,glance:diff(uL,T[1]),blink:diff(bl,calm),wince:diff(bs,bl),pic:pic.toDataURL()});})()`));
    cases++;const tag=`${name}, ${bd==='m'?'male':'female'}`;
    if(!r.live){ok(`${tag}: drawn from v2`,false,{ready:rd,st:r.st});continue;}
    if(r.drift===0)matched++;else ok(`${tag}: the calm face is the world sprite's own frame`,false,{drift:r.drift});
    const pmin=Math.min(...Object.values(r.pairs));if(pmin<worst.tier){worst.tier=pmin;worst.pair=tag+' '+Object.entries(r.pairs).find(([k,v])=>v===pmin)[0];}
    ok(`${tag}: the five tiers differ from each other by ${MIN}+ px at 1x`,r.cv[0]===57&&r.cv[1]===48&&pmin>=MIN,r.pairs);
    ok(`${tag}: no tier changes the hair, hat, glasses or beard (but its brows over them)`,r.cmp>=400&&r.over.every(v=>v===0),{changed:r.over,compared:r.cmp});
    ok(`${tag}: the glance's two sides, the blink and the wince each show`,r.glance>=MIN/2&&r.blink>=MIN/2&&r.wince>=MIN,{glance:r.glance,blink:r.blink,wince:r.wince});
    pics[`${name.replace(/[^a-z]+/gi,'_')}_${bd}`]=r.pic;}
  ok(`the calm face is the world sprite's own frame, pixel for pixel (${matched} of ${cases} looks and bodies)`,matched===cases&&cases===LOOKS.length*2);
  console.log('  closest two tiers:',worst.tier,'px,',worst.pair);
  // ---- a look the world draws from today's path keeps today's face; back to v2 after
  // (the undercut has no v2 sheets of its own and is drawn from the short cut's, V2_PLAYER_QA.md B1; today's path is now a look one of whose v2 sheets
  // won't load, HD.bad, which makes the world draw you from today's 1x art, whole)
  await ev(`gdSet('m','m');1`);await apply({it:{hair:'undercut'}});await ready();
  let r=JSON.parse(await ev(`(()=>{fearFaceDraw(0,{blink:false,glance:0,tear:false,sweat:false,shake:0},'cut');return JSON.stringify({ok2:pl2Ok(S.look.w,'idle'),live:__h2f.st().live,cv:[FEAR.cv.width,FEAR.cv.height]});})()`));
  ok('the undercut (drawn from v2 with the short cut\'s sheets) shows the v2 face',r.ok2&&r.live&&r.cv[0]===57&&r.cv[1]===48,r);
  await apply({});await ready();
  r=JSON.parse(await ev(`(()=>{const w=S.look.w,e=pl2Group(w,'move').hl.find(x=>/hair/.test(x.n)),src=pl2Src(e.e);HD.bad[src]=performance.now();PL2.grp.clear();
    fearFaceDraw(0,{blink:false,glance:0,tear:false,sweat:false,shake:0},'old');const o={ok2:pl2Ok(w,'idle'),live:__h2f.st().live,cv:[FEAR.cv.width,FEAR.cv.height]};delete HD.bad[src];PL2.grp.clear();return JSON.stringify(o);})()`));
  ok('a look not drawn from v2 (a v2 sheet that won\'t load) keeps today\'s 19x16 face',!r.ok2&&!r.live&&r.cv[0]===19&&r.cv[1]===16,r);
  await ready();
  r=JSON.parse(await ev(`(()=>{fearFaceDraw(0,{blink:false,glance:0,tear:false,sweat:false,shake:0},'back');return JSON.stringify({live:__h2f.st().live,cv:[FEAR.cv.width,FEAR.cv.height]});})()`));
  ok('and the box comes back to v2 with a v2 look',r.live&&r.cv[0]===57&&r.cv[1]===48,r);
  // ---- in play: terrified at night
  await ev(`S.hour=23;__fear.set(95);FEAR.faceKey='';1`);await P.pg.waitForTimeout(2500);
  r=JSON.parse(await ev(`JSON.stringify({cv:[FEAR.cv.width,FEAR.cv.height],tier:fearTier()})`));await ev(`__fear.set(0);S.hour=11;1`);await P.pg.waitForTimeout(400);
  ok('in play, terrified at night: the box is the portrait v2',r.cv[0]===57&&r.cv[1]===48&&r.tier===4,r);
  ok('no page errors (flag on)',P.errs.length===0,P.errs.slice(0,3));
  if(OUT)for(const [k,v] of Object.entries(pics))fs.writeFileSync(path.join(OUT,`tiers_${k}.png`),Buffer.from(v.split(',')[1],'base64'));
  await b.close();console.log(fails?`${fails} FAILED`:'ALL PASS');process.exit(fails?1:0);})();
