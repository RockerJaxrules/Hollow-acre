/* Her garments in the game (P1 B5 in motion, ?sh=1): garment_motion.py's sheets through the game's own composer.
   - every mix of the garments with her blouse and trousers, over her boots, in the colours they are drawn in: each frame of the rows
     they draw is the frame garment_motion.py composes, 0 px;
   - every other row is today's, whole (the complete-row rule), on the walking sheet and the five tool sheets;
   - three more sets of colours: the same frames, each drawn colour of a slot going to one colour of the look, no pixel gained or lost;
   - no underclothes colour in any frame;
   - a garment with no reset sheet still drops the whole look to today's;
   - the maker's figure shows the same frames; walking and running in the world draw from the same rows;
   - no page errors.
   Usage: node test_garments.js <build url> [outdir]; exit 1 on a failure. Run it on the gate build (P1_ROLLOUT.md) */
const {chromium}=require('playwright');const fs=require('fs'),path=require('path'),zlib=require('zlib');
const url=(process.argv[2]||'http://localhost:8766/test2d_rel367.html').replace(/\?.*$/,''),OUT=process.argv[3]||null;if(OUT)fs.mkdirSync(OUT,{recursive:true});
const EX=JSON.parse(require('child_process').execFileSync('python3',['-I',path.join(__dirname,'garment_motion.py'),'expect'],{encoding:'utf8',maxBuffer:1<<28}));
const W=ms=>new Promise(r=>setTimeout(r,ms));let bad=0,n=0;const ok=(t,v,x)=>{n++;if(!v)bad++;console.log((v?'PASS ':'FAIL ')+t+(v||x===undefined?'':' '+JSON.stringify(x).slice(0,900)));};
const TOOLS=['','_hoe','_can','_pick','_axe','_rod'],UNDER=EX.under.map(h=>parseInt(h.slice(1),16));
const SETS=[{top:'#b04a4a',top2:'#4a6ab8',bottom:'#8a7a58',shoes:'#7a4a2c',skin:'#8a5a3c',hair:'#e0b860'},{top:'#e8e0d0',top2:'#2c2c34',bottom:'#2a2a30',shoes:'#c0a070',skin:'#f4d8c4',hair:'#2a2024'},{top:'#2e2a3a',top2:'#b89a4a',bottom:'#b86a8a',shoes:'#39373c',skin:'#5e3a28',hair:'#7a4ab8'}];
const px=(d,i)=>d[i+3]?(d[i]<<16|d[i+1]<<8|d[i+2]):-1;
const cell=(b,w,row,col,r0)=>{const o=new Int32Array(3072);for(let y=0;y<64;y++)for(let x=0;x<48;x++)o[y*48+x]=px(b,(((row-(r0||0))*64+y)*w+col*48+x)*4);return o;};
const diff=(a,b)=>{let d=0;for(let i=0;i<a.length;i++)if(a[i]!==b[i])d++;return d;};
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  await ctx.addInitScript(()=>{window.WebSocket=function(){return {readyState:0,send(){},close(){},addEventListener(){},removeEventListener(){}};};});
  const pg=await ctx.newPage(),errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));const ev=c=>pg.evaluate(c=>__game.ev(c),c);
  await pg.goto(url+'?sh=1',{timeout:120000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await pg.click('#begin');await W(900);
  await ev(`window.__gt={
    async look(top,bottom,c){const w=shSampleLook('f');delete w.it.outer;w.it.top=top;w.it.bottom=bottom;Object.assign(w.c,c);S.look.w=w;S.look.body='f';applyLook();
      for(let k=0;k<300;k++){await new Promise(r=>setTimeout(r,60));const im=IMG[SPR.farmer.src];if(im&&im.getContext&&WD.applied===wdSig(S.look.w)&&!wdNeed(S.look.w,WD_TOOLS).length&&!SH.pend)return !!SH.pl;}return null;},
    b64(c){const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let s='';for(let i=0;i<d.length;i+=32768)s+=String.fromCharCode.apply(null,d.subarray(i,i+32768));return [c.width,btoa(s)];},
    sheet(t){return this.b64(IMG[SPR['farmer'+t].src]);},
    today(t){return this.b64(SH.base.wdSheets(S.look.w,[t])[t].c);}};1`);
  for(let k=0;k<100&&!(await ev('!!SH.idx'));k++)await W(100);
  const buf=r=>[r[0],Buffer.from(r[1],'base64')];const drawn={};let cells=0,off=[],back=[],same=[],under=0,notpl=[],rows=0;
  for(const L of EX.looks){const k=L.top+'+'+L.bottom,own=L.top==='blouse'&&L.bottom==='trousers';const pl=await ev(`__gt.look('${L.top}','${L.bottom}',${JSON.stringify(L.first)})`);if(!pl)notpl.push([k,pl]);
    const [w,s]=buf(await ev(`__gt.sheet('')`));drawn[k]={};
    for(const [c,z] of Object.entries(L.cells)){const [r,q]=c.split('_').map(Number),want=cell(zlib.inflateSync(Buffer.from(z,'base64')),48,0,0),got=cell(s,w,r,q);const d=diff(want,got);cells++;if(d)off.push(k+' '+c+': '+d);drawn[k][c]=got;for(const v of got)if(UNDER.includes(v))under++;}
    if(!own)for(const t of TOOLS){const [tw,td]=buf(await ev(`__gt.today('${t}')`)),[gw,gd]=t?buf(await ev(`__gt.sheet('${t}')`)):[w,s];const H=gd.length/gw/256;
      for(let r=0;r<H;r++){const mine=EX.rows.includes(r);if(!t&&mine)continue;let d=0;for(let q=0;q<9;q++)d+=diff(cell(gd,gw,r,q),mine?cell(s,w,r,q):cell(td,tw,r,q));if(mine){if(d)same.push(k+' '+t+' row '+r+': '+d);continue;}rows++;if(d)back.push(k+' '+(t||'walk')+' row '+r+': '+d);}}
  }
  ok(`${EX.looks.length} mixes take the reset path`,!notpl.length,notpl);
  ok(`${cells} frames (rows ${EX.rows.join(', ')}) are the frames as drawn, 0 px`,cells>0&&!off.length,off.slice(0,8));
  ok(`every other row is today's, whole (${rows} rows on the six sheets)`,rows>0&&!back.length,back.slice(0,8));
  ok('a tool sheet\'s own copy of the garments\' rows is the walking sheet\'s',!same.length,same.slice(0,8));
  // recoloured: the same pixels, each colour of the drawn frame going to one colour within its look (a colour two slots share may split)
  let gain=0,split=[],moved=0;for(let i=0;i<SETS.length;i++)for(const L of EX.looks){const k=L.top+'+'+L.bottom;await ev(`__gt.look('${L.top}','${L.bottom}',${JSON.stringify(SETS[i])})`);const [w,s]=buf(await ev(`__gt.sheet('')`));const M=new Map();
    for(const c of Object.keys(L.cells)){const [r,q]=c.split('_').map(Number),got=cell(s,w,r,q),d=drawn[k][c];for(let j=0;j<3072;j++){if((d[j]<0)!==(got[j]<0))gain++;if(d[j]<0)continue;if(d[j]!==got[j])moved++;let m=M.get(d[j]);if(!m)M.set(d[j],m=new Map());m.set(got[j],(m.get(got[j])||0)+1);if(UNDER.includes(got[j]))under++;}}
    for(const [a,m] of M)if(m.size>1)split.push([i,k,'#'+a.toString(16).padStart(6,'0'),[...m].map(([v,x])=>'#'+v.toString(16).padStart(6,'0')+' '+x)]);
    if(OUT){const u=await ev(`IMG[SPR.farmer.src].toDataURL()`);fs.writeFileSync(path.join(OUT,`set${i}_${L.top}_${L.bottom}.png`),Buffer.from(u.split(',')[1],'base64'));}}
  ok(`${SETS.length} more sets of colours: no pixel gained or lost, the colours move`,gain===0&&moved>0,{gain,moved});
  ok('each drawn colour goes to one colour of the look',!split.length,split.slice(0,6));
  ok('no underclothes colour in any frame',under===0,under);
  {const pl=await ev(`__gt.look('dress','trousers',{})`),[w,s]=buf(await ev(`__gt.sheet('')`)),[tw,td]=buf(await ev(`__gt.today('')`));ok('a garment with no reset sheet drops the whole look to today\'s',pl===false&&s.equals(td)&&w===tw,pl);}
  // the maker's figure
  const fig=async(clip,dir)=>ev(`(async()=>{WDU.anim=WDU_ANIM.findIndex(a=>a[2]==='${clip}'&&!a[1]);WDU.dir=WDU_DIRS.indexOf('${dir}');WDU.pvKey='';const P=()=>shPlan(S.look.w);for(let k=0;k<200;k++){await new Promise(r=>setTimeout(r,60));if(WDU.pvKey&&!SH.pend&&(!P()||shReady(P())))break;}
    WDU.pvKey='';for(let k=0;k<100&&!WDU.pvKey;k++)await new Promise(r=>setTimeout(r,50));const c=document.createElement('canvas');c.width=432;c.height=64;c.getContext('2d').drawImage(WDU.pvc,0,0);return [WDU.pvRow].concat(__gt.b64(c));})()`);
  const mk=[];let fc=0;for(const [t,bt] of [['tee','shorts'],['shirt','trousers'],['sweater','skirt'],['hoodie','shorts'],['blouse','skirt'],['tee','skirt']]){const L=EX.looks.find(l=>l.top===t&&l.bottom===bt);await ev(`__gt.look('${t}','${bt}',${JSON.stringify(L.first)})`);
    for(const clip of ['walk','idle','run'])for(const f of ['S','E','N','W']){const [r,w,d]=await fig(clip,f);const B=Buffer.from(d,'base64');if(!EX.rows.includes(r)){mk.push([t,clip,f,'row '+r]);continue;}
      for(let q=0;q<9;q++){const want=drawn[t+'+'+bt][r+'_'+q];if(!want)continue;fc++;const e=diff(want,cell(B,w,0,q));if(e)mk.push([t+'+'+bt,clip,f,q,e]);}}
    if(OUT){await fig('walk','S');await W(300);await pg.screenshot({path:path.join(OUT,`maker_${t}_${bt}.png`)});}}
  ok(`the maker's figure shows the same frames (${fc})`,fc>0&&!mk.length,mk.slice(0,6));
  // in the world: walking each way draws from the installed rows
  await pg.evaluate(()=>document.getElementById('cGo').click());await W(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});await W(1500);
  await ev(`__gt.look('sweater','skirt',{})`);await ev(`(()=>{const o=CanvasRenderingContext2D.prototype.drawImage;window.__rows={};CanvasRenderingContext2D.prototype.drawImage=function(im,sx,sy,sw,sh){if(arguments.length===9&&im===IMG[SPR.farmer.src]&&sw===48&&sh===64){const k=sy/64;__rows[k]=(__rows[k]||0)|1<<(sx/48);}return o.apply(this,arguments);};})();1`);
  const world={};for(const [key,f] of [['s','S'],['d','E'],['w','N'],['a','W']]){for(const slow of [1,0]){await ev('window.__rows={};1');if(!slow)await pg.keyboard.down('Shift');await pg.keyboard.down(key);await W(1500);
      if(OUT&&slow)await pg.screenshot({path:path.join(OUT,'world_'+f+'.png')});await pg.keyboard.up(key);if(!slow)await pg.keyboard.up('Shift');await W(300);world[f+(slow?'':'_run')]=await ev('JSON.stringify([__rows,P.dir,+P.spd.toFixed(2)])');}}
  console.log('  rows drawn in the world: '+JSON.stringify(world));
  const WR={N:0,W:1,S:2,E:3};ok('walking, running and standing in the world draw from rows the garments have',Object.entries(world).every(([f,v])=>!!JSON.parse(v)[0][WR[f[0]]+(f.endsWith('_run')?4:0)]),world);
  ok('no page errors',!errs.length,errs);
  await b.close();console.log(bad?`${bad} of ${n} FAILED`:`all ${n} passed`);process.exit(bad?1:0);})();
