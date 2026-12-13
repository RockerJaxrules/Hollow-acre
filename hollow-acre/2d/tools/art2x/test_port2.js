/* The chat portraits v2 (src/port2.js, tools/art2x/PORT2.md): a bust for each id spr/hd/port2/port2.json lists, standing on the talk box,
   behind ?hd=1 only. The committed list is DORMANT (no ids) until the owner approves the art, so the engine is checked against a fixture:
   test sheets drawn here at run time (a figure per cell, a different colour and pattern per face and variant) and a list naming them,
   served in place of spr/hd/port2/ by the browser's request routing; nothing of the fixture is in the build. Opens a readable build and checks:
   - the committed list (no fixture), flag on: it names no one, and today's portrait is drawn pixel for pixel at 128x128;
   - flag off: no v2 list is read, the talk canvas stays 128x128 with no inline size, today's portrait is drawn pixel for pixel (Caitlyn,
     Everett, Gideon, a fallback man), and no page errors;
   - flag on: the list is read; talking to a listed id shows its v2 cell in the talk box, pixel for pixel from its sheet (the face, and
     the night row at night), at whole device px per art px (1 on a 1280x720 desktop); a face not drawn yet falls back to one that is
     (laugh to happy, cry to neutral, surprised to scared); today's live blink and mouth (portlive378) never paint on it;
   - an id without a v2 portrait keeps today's portrait, size and frame in the same box, and back to v2 after;
   - a small canvas (the social list, a scene) gets the v2 head and shoulders without errors;
   - phone 390x844: the bust stands on the box inside the screen, never over the words or the buttons, 2 device px per art px; the
     box's text and buttons stay inside the box; no page errors.
   Usage: node test_port2.js <url of the build> [outdir for pictures]       PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html',OUT=process.argv[3]||null;if(OUT)fs.mkdirSync(OUT,{recursive:true});
let fails=0;const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info):''));};
// the fixture: three sheets (176x224 cells, 3 faces x day, night, wet), every pixel opaque or clear, so a cell compares exactly
const FX_IDS=['mae','pip','gideon'],FX_EX=['neutral','happy','scared'],FX={list:null,png:{}};
const makeFixture=async b=>{const pg=await b.newPage();
  const urls=await pg.evaluate(([ids,nex])=>{const out={};ids.forEach((id,k)=>{const W=176,H=224,c=document.createElement('canvas');c.width=W*nex;c.height=H*3;const g=c.getContext('2d');
    const im=g.createImageData(c.width,c.height),d=im.data;
    for(let i=0;i<3;i++)for(let j=0;j<nex;j++)for(let y=0;y<H;y++)for(let x=0;x<W;x++){
      const head=((x-88)/42)**2+((y-66)/50)**2<=1,body=y>=104&&Math.abs(x-88)<=74-Math.max(0,118-y),ink=head||body;if(!ink)continue;
      const t=((x>>2)*7+(y>>2)*13+j*5+i*3+k)%5,o=4*((i*H+y)*c.width+j*W+x);
      d[o]=(40+k*70+t*9)&255;d[o+1]=(60+j*60+t*7)&255;d[o+2]=(50+i*70+(head?40:0))&255;d[o+3]=255;}
    g.putImageData(im,0,0);out[id]=c.toDataURL('image/png').split(',')[1];});return out;},[FX_IDS,FX_EX.length]);
  await pg.close();
  FX.list={v:1,cw:176,ch:224,vars:['day','night','wet'],crop_y:2,ids:{},note:'test fixture (test_port2.js)'};
  for(const id of FX_IDS){FX.png[id]=Buffer.from(urls[id],'base64');FX.list.ids[id]={src:'spr/hd/port2/_fx_'+id+'.png',expr:FX_EX.slice()};}};
const open=async(b,q,mob,fx)=>{const ctx=await b.newContext(mob?{viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true}:{viewport:{width:1280,height:720},deviceScaleFactor:1});
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  if(fx){await ctx.route(/spr\/hd\/port2\/port2\.json/,r=>r.fulfill({status:200,contentType:'application/json',body:JSON.stringify(FX.list)}));
    await ctx.route(/spr\/hd\/port2\/_fx_(\w+)\.png/,r=>{const id=/_fx_(\w+)\.png/.exec(r.request().url())[1];r.fulfill({status:200,contentType:'image/png',body:FX.png[id]});});}
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
  await pg.goto(url+(q?(url.includes('?')?'&':'?')+q:''),{timeout:120000});
  await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});
  await pg.waitForTimeout(600);const ev=c=>pg.evaluate(c=>__game.ev(c),c);await ev(`S.tut.off=true;S.room=null;S.hour=12;S.storm=false;1`);return {ctx,pg,errs,ev};};
// talk to someone; returns once the talk box shows them
const talkTo=(ev,id)=>ev(`(()=>{$('talk').hidden=true;const n=npcById('${id}');n.room=null;n.loc='out';P.x=n.x;P.z=n.z+1.2;talk(n);return 1;})()`);
// the talk canvas's pixels and its v2 cell from the sheet, compared
const CMP=`(id,face,v)=>{const cv=document.querySelector('#talkPortrait canvas');const W=cv.width,H=cv.height;const a=cv.getContext('2d').getImageData(0,0,W,H).data;
  const L=__pt2.st();const e=window.__pt2list.ids[id];const col=e.expr.indexOf(face),row=window.__pt2list.vars.indexOf(v);
  const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');g.drawImage(window.__pt2img[id],col*W,row*H,W,H,0,0,W,H);const b=g.getImageData(0,0,W,H).data;
  let d=0,n=0;for(let i=0;i<a.length;i+=4){if(b[i+3])n++;if(Math.abs(a[i]-b[i])+Math.abs(a[i+1]-b[i+1])+Math.abs(a[i+2]-b[i+2])+Math.abs(a[i+3]-b[i+3])>0)d++;}return {W,H,d,n};}`;
// today's portrait in the talk box for four ids, beside PORTHD's own cell drawn the same way: the differing bytes
const TODAY=`(()=>{const out={hd:HD.on,pt2:typeof PT2!=='undefined'?PT2.on:null,cases:[]};
      for(const id of ['mae','pip','gideon','hale']){const n=npcById(id);if(!n)continue;$('talk').hidden=true;n.room=null;n.loc='out';P.x=n.x;P.z=n.z+1.2;talk(n);
        const cv=document.querySelector('#talkPortrait canvas');drawPortrait(cv,id,'neutral');const a=cv.getContext('2d').getImageData(0,0,cv.width,cv.height).data;
        const c=document.createElement('canvas');c.width=cv.width;c.height=cv.height;const g=c.getContext('2d');g.imageSmoothingEnabled=false;
        const rk=PORTHD.row[id],pw=PORTRAITS_HD.pw,ph=PORTRAITS_HD.ph,s=Math.min(c.width/pw,c.height/ph);g.drawImage(PORTHD.imgs.day,0,rk*ph,pw,ph,(c.width-pw*s)/2,c.height-ph*s,pw*s,ph*s);
        const bb=g.getImageData(0,0,c.width,c.height).data;let d=0;for(let i=0;i<a.length;i++)if(a[i]!==bb[i])d++;
        out.cases.push({id,size:[cv.width,cv.height],inline:cv.getAttribute('style')||'',cls:cv.parentElement.className,d});}return JSON.stringify(out);})()`;
(async()=>{const b=await chromium.launch();
  await makeFixture(b);
  // ---- the committed list, flag on: dormant, nobody gets a v2 portrait
  {const P=await open(b,'hd=1');const ev=P.ev;
    await ev(`(async()=>{const t0=performance.now();while(!(typeof PT2!=='undefined'&&PT2.on)&&performance.now()-t0<15000)await new Promise(r=>setTimeout(r,100));return 1;})()`);
    const st=JSON.parse(await ev(`JSON.stringify(__pt2.st())`));
    ok('the committed list (flag on): read, and it names no one (dormant until the art is approved)',st.on&&st.ids.length===0,st);
    const r=JSON.parse(await ev(TODAY));
    ok('the committed list (flag on): the talk canvas stays 128x128, today\'s portrait pixel for pixel',r.cases.length===4&&r.cases.every(c=>c.size[0]===128&&c.size[1]===128&&!c.inline&&!/p2/.test(c.cls)&&c.d===0),r.cases);
    ok('the committed list (flag on): no page errors',P.errs.length===0,P.errs.slice(0,3));await P.ctx.close();}
  // ---- flag off: today's portrait, untouched
  {const P=await open(b,'',false,true);const ev=P.ev;
    const r=JSON.parse(await ev(TODAY));
    ok('flag off: no v2 list is read',!r.hd&&r.pt2===false,{hd:r.hd,pt2:r.pt2});
    ok('flag off: the talk canvas stays 128x128, no inline size, today\'s portrait pixel for pixel',r.cases.length===4&&r.cases.every(c=>c.size[0]===128&&c.size[1]===128&&!c.inline&&!/p2/.test(c.cls)&&c.d===0),r.cases);
    ok('flag off: no page errors',P.errs.length===0,P.errs.slice(0,3));await P.ctx.close();}
  // ---- flag on, desktop
  const P=await open(b,'hd=1',false,true);const ev=P.ev;
  await ev(`(async()=>{const t0=performance.now();while(!(typeof PT2!=='undefined'&&PT2.on)&&performance.now()-t0<15000)await new Promise(r=>setTimeout(r,100));return 1;})()`);
  const st=JSON.parse(await ev(`JSON.stringify(__pt2.st())`));
  ok('flag on (fixture): the v2 list is read (the fixture ids)',st.on&&['mae','pip','gideon'].every(i=>st.ids.includes(i)),st);
  // expose the list and loaded sheets to the comparisons
  await ev(`(window.__pt2list=PT2.list,window.__pt2img=PT2.img,1)`);
  const shot=async n=>{if(OUT)await P.pg.screenshot({path:path.join(OUT,n+'.png')});};
  for(const id of ['mae','pip','gideon']){
    await talkTo(ev,id);
    await ev(`(async()=>{const t0=performance.now();while(!PT2.img['${id}']&&performance.now()-t0<10000)await new Promise(r=>setTimeout(r,60));return 1;})()`);
    await P.pg.waitForTimeout(300);
    const r=JSON.parse(await ev(`(()=>{const cv=document.querySelector('#talkPortrait canvas');drawPortrait(cv,'${id}','neutral');const cmp=(${CMP})('${id}','neutral','day');
      const r=cv.getBoundingClientRect();return JSON.stringify(Object.assign(cmp,{m:cv.dataset.p2m,dev:[r.width*devicePixelRatio,r.height*devicePixelRatio],cls:cv.parentElement.className,live:PLV.live.has(cv)}));})()`));
    ok(`${id}: the talk box shows the v2 cell, pixel for pixel`,r.W===176&&r.H===224&&r.d===0&&r.n>3000,r);
    ok(`${id}: whole device px per art px on a 1280x720 desktop (1)`,r.m==='1'&&Math.abs(r.dev[0]-176)<.6&&Math.abs(r.dev[1]-224)<.6,r);
    ok(`${id}: today's live blink and mouth are not on it`,!r.live,r);
    await P.pg.waitForTimeout(1500);
    const r2=JSON.parse(await ev(`(()=>JSON.stringify((${CMP})('${id}','neutral','day')))()`));
    ok(`${id}: 1.5 s later still the v2 cell (nothing painted over it)`,r2.d===0,r2);
    await shot('desk_'+id);}
  // faces not drawn yet fall back; night uses the night row
  const fb=JSON.parse(await ev(`(()=>{const out={};const cv=document.querySelector('#talkPortrait canvas');
    for(const [e,want] of [['laugh','happy'],['cry','scared'],['sad','neutral'],['surprised','scared'],['wrong','scared'],['love','happy'],['think','neutral'],['scared','scared']]){
      drawPortrait(cv,'mae',e);out[e]=[__pt2.expr('mae',e),(${CMP})('mae',want,'day').d];}return JSON.stringify(out);})()`));
  ok('a face not drawn yet falls back to a drawn one (laugh to happy, surprised to scared...)',Object.entries(fb).every(([e,[x,d]])=>d===0),fb);
  const nt=JSON.parse(await ev(`(()=>{S.hour=22;S.room=null;const cv=document.querySelector('#talkPortrait canvas');drawPortrait(cv,'mae','neutral');const v=portraitVariant();const c=(${CMP})('mae','neutral','night');S.hour=12;return JSON.stringify({v,d:c.d});})()`));
  ok('at night the night row is drawn',nt.v==='night'&&nt.d===0,nt);
  // an id without v2 keeps today's portrait, its size and frame; then back to v2
  await talkTo(ev,'hale');await P.pg.waitForTimeout(300);
  const h=JSON.parse(await ev(`(()=>{const cv=document.querySelector('#talkPortrait canvas');drawPortrait(cv,'hale','neutral');return JSON.stringify({size:[cv.width,cv.height],inline:cv.getAttribute('style')||'',cls:cv.parentElement.className,css:getComputedStyle(cv).width,live:PLV.live.has(cv)});})()`));
  ok('an id without v2 (hale) keeps today\'s 128 px portrait in the box',h.size[0]===128&&h.size[1]===128&&!h.inline&&!/p2/.test(h.cls)&&h.css==='128px',h);
  await shot('desk_hale');
  await talkTo(ev,'mae');await P.pg.waitForTimeout(300);
  const back=JSON.parse(await ev(`(()=>{const cv=document.querySelector('#talkPortrait canvas');drawPortrait(cv,'mae','happy');return JSON.stringify((${CMP})('mae','happy','day'));})()`));
  ok('back to v2 after (mae happy)',back.W===176&&back.d===0,back);
  const small=JSON.parse(await ev(`(()=>{const out=[];for(const n of [64,112,128]){const c=document.createElement('canvas');c.width=c.height=n;const r=drawPortrait(c,'gideon','neutral');
    const d=c.getContext('2d').getImageData(0,0,n,n).data;let k=0;for(let i=3;i<d.length;i+=4)if(d[i])k++;out.push([n,r,k]);}return JSON.stringify(out);})()`));
  ok('a small canvas (64, 112, 128) gets the v2 head and shoulders',small.every(([n,r,k])=>r&&k>n*n*.25),small);
  ok('flag on, desktop: no page errors',P.errs.length===0,P.errs.slice(0,3));await P.ctx.close();
  // ---- the phone, 390x844
  {const Q=await open(b,'hd=1',true,true);const ev2=Q.ev;
    await ev2(`(async()=>{const t0=performance.now();while(!(typeof PT2!=='undefined'&&PT2.on)&&performance.now()-t0<15000)await new Promise(r=>setTimeout(r,100));return 1;})()`);
    for(const id of ['mae','pip','gideon']){
      await talkTo(ev2,id);
      await ev2(`(async()=>{const t0=performance.now();while(!PT2.img['${id}']&&performance.now()-t0<10000)await new Promise(r=>setTimeout(r,60));return 1;})()`);
      await Q.pg.waitForTimeout(2600);
      const r=JSON.parse(await ev2(`(()=>{const R=e=>{const r=e.getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom,w:r.width,h:r.height};};
        const cv=document.querySelector('#talkPortrait canvas'),t=$('talk');const T=R(t),C=R(cv),Ln=R($('talkLine')),A=R(document.querySelector('#talk .acts')),N=R($('talkName'));
        const over=(a,b)=>a.l<b.r-.5&&a.r>b.l+.5&&a.t<b.b-.5&&a.b>b.t+.5;
        const out=[...t.querySelectorAll('#talkName,#talkLine,.acts,.acts button')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.right>T.r+1||r.left<T.l-1||r.bottom>T.b+1);}).map(e=>e.id||e.className);
        return JSON.stringify({m:cv.dataset.p2m,dev:[C.w*devicePixelRatio,C.h*devicePixelRatio],C,T,inScreen:C.l>=0&&C.t>=0&&C.r<=innerWidth&&C.b<=innerHeight&&T.t>=0&&T.b<=innerHeight,
          onWords:over(C,Ln)||over(C,A)||over(C,N),out,font:parseFloat(getComputedStyle($('talkLine')).fontSize)});})()`));
      ok(`phone ${id}: 2 device px per art px`,r.m==='2'&&Math.abs(r.dev[0]-352)<1&&Math.abs(r.dev[1]-448)<1,{m:r.m,dev:r.dev});
      ok(`phone ${id}: the bust and the box inside the screen, the bust never over the words or buttons`,r.inScreen&&!r.onWords,{C:r.C,T:r.T});
      ok(`phone ${id}: the box's text and buttons stay inside it, the words at 15 px`,r.out.length===0&&r.font>=15,{out:r.out,font:r.font});
      const vis=JSON.parse(await ev2(`(()=>{const box=$('talkPortrait');const v1=!$('talk').contains(box)&&getComputedStyle(box).visibility==='visible'&&getComputedStyle(box).display!=='none';
        return JSON.stringify({outside:!$('talk').contains(box),v1});})()`));
      ok(`phone ${id}: the bust stands outside the box's scrolling (never clipped) and shows`,vis.outside&&vis.v1,vis);
      if(OUT)await Q.pg.screenshot({path:path.join(OUT,'phone_'+id+'.png')});}
    const hid=JSON.parse(await ev2(`(()=>{$('talk').hidden=true;const box=$('talkPortrait');return JSON.stringify({vis:getComputedStyle(box).visibility});})()`));
    await Q.pg.waitForTimeout(100);
    const hid2=JSON.parse(await ev2(`JSON.stringify({vis:getComputedStyle($('talkPortrait')).visibility})`));
    ok('phone: the bust hides with the talk box',hid2.vis==='hidden',hid2);
    ok('phone: no page errors',Q.errs.length===0,Q.errs.slice(0,3));await Q.ctx.close();}
  await b.close();
  console.log(fails?fails+' FAILED':'ALL PASS');process.exit(fails?1:0);})();
