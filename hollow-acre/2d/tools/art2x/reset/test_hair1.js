/* Her hairstyles in the game (P1 B6, ?sh=1): hair_install.py's sheets through the game's own composer.
   - each installed style (hair_f.INSTALL, under its maker's id), her bob and no hair at all (her bald head's sheet held back), on her sample costume in the colours
     they are drawn in: every installed cell of the walking sheet and of the five tool sheets is the cell hair_install.py composes from
     the installed layers by depth, 0 px; the look takes the reset path;
   - every other row is today's, whole (the complete-row rule);
   - every hair colour the maker offers, on every style: no pixel gained or lost, nothing outside the style's own pixels changes, and
     each drawn hair colour goes to one colour of the look;
   - a style with no reset sheet still drops the whole look to today's;
   - the maker's figure shows the same frames for every clip it offers whose row is installed (idle, walk, run, the tools' swings);
   - the maker's cards: what each style's card shows is noted (today's art or the reset frame);
   - walking and standing in the world draw from the installed rows;
   - no page errors.
   Usage: node test_hair1.js <build url> [outdir]; HAIR_EXPECT=<file> reads hair_install.py expect's JSON from a file (it is slow);
   exit 1 on a failure. Run it on the gate build (P1_ROLLOUT.md) */
const {chromium}=require('playwright');const fs=require('fs'),path=require('path'),zlib=require('zlib');
const url=(process.argv[2]||'http://localhost:8766/test2d_rel367.html').replace(/\?.*$/,''),OUT=process.argv[3]||null;if(OUT)fs.mkdirSync(OUT,{recursive:true});
const EX=JSON.parse(process.env.HAIR_EXPECT?fs.readFileSync(process.env.HAIR_EXPECT,'utf8'):require('child_process').execFileSync('python3',['-I',path.join(__dirname,'hair_install.py'),'expect'],{encoding:'utf8',maxBuffer:1<<28}));
const W=ms=>new Promise(r=>setTimeout(r,ms));let bad=0,n=0;const ok=(t,v,x)=>{n++;if(!v)bad++;console.log((v?'PASS ':'FAIL ')+t+(v||x===undefined?'':' '+JSON.stringify(x).slice(0,900)));};
const TOOLS=['','_hoe','_can','_pick','_axe','_rod'];
const px=(d,i)=>d[i+3]?(d[i]<<16|d[i+1]<<8|d[i+2]):-1;
const cell=(b,w,row,col,r0)=>{const o=new Int32Array(3072);for(let y=0;y<64;y++)for(let x=0;x<48;x++)o[y*48+x]=px(b,(((row-(r0||0))*64+y)*w+col*48+x)*4);return o;};
const diff=(a,b)=>{let d=0;for(let i=0;i<a.length;i++)if(a[i]!==b[i])d++;return d;};
const want=z=>cell(zlib.inflateSync(Buffer.from(z,'base64')),48,0,0);
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  await ctx.addInitScript(()=>{window.WebSocket=function(){return {readyState:0,send(){},close(){},addEventListener(){},removeEventListener(){}};};});
  const pg=await ctx.newPage(),errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));const ev=c=>pg.evaluate(c=>__game.ev(c),c);
  await pg.goto(url+'?sh=1',{timeout:120000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await pg.click('#begin');await W(900);
  await ev(`window.__ht={
    // 'none': no hair at all, what every style is laid over. Bald has a sheet of its own (her brows, her head without her bob's shadow), so that one is
    // held back for it (a look without a hair id would be Swept), and the composed sheets kept by the look's name are dropped on the way in and out
    async look(hair,c){const w=shSampleLook('f'),none=hair==='none',k='pl_hair_bald_f';w.it.hair=none?'bald':hair;
      if(none!==!!this.held){if(none){this.held=SH.spr[k]||1;delete SH.spr[k];}else{if(this.held!==1)SH.spr[k]=this.held;this.held=null;}SH.ver++;SH.plans.clear();WD.sheets.clear();WD.applied=null;}Object.assign(w.c,c||{});S.look.w=w;S.look.body='f';applyLook();
      for(let k=0;k<300;k++){await new Promise(r=>setTimeout(r,60));const im=IMG[SPR.farmer.src];if(im&&im.getContext&&WD.applied===wdSig(S.look.w)&&!wdNeed(S.look.w,WD_TOOLS).length&&!SH.pend)return !!SH.pl;}return null;},
    b64(c){const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let s='';for(let i=0;i<d.length;i+=32768)s+=String.fromCharCode.apply(null,d.subarray(i,i+32768));return [c.width,btoa(s)];},
    sheet(t){return this.b64(IMG[SPR['farmer'+t].src]);},
    today(t){return this.b64(SH.base.wdSheets(S.look.w,[t])[t].c);}};1`);
  for(let k=0;k<100&&!(await ev('!!SH.idx'));k++)await W(100);
  const buf=r=>[r[0],Buffer.from(r[1],'base64')];
  const LOOKS=[['bob',EX.bob],['none',EX.bald]].concat(EX.styles.map(s=>[s.id,s.cells]));
  const drawn={},notpl=[],off=[],back=[];let cells=0,rows=0;
  for(const [id,C] of LOOKS){const pl=await ev(`__ht.look('${id}')`);if(!pl)notpl.push([id,pl]);drawn[id]={};
    let walk=null;
    for(const t of TOOLS){const [w,s]=buf(await ev(`__ht.sheet('${t}')`)),[tw,td]=buf(await ev(`__ht.today('${t}')`)),H=s.length/w/256,mine={};if(!t)walk=[w,s];
      // a composed sheet is the whole sheet: a tool's own cells are its rows 12-15, its other rows the walking sheet's
      for(const [c,z] of Object.entries(C[t]||{})){const [r,q]=c.split('_').map(Number),got=cell(s,w,r,q);cells++;const d=diff(want(z),got);if(d)off.push(id+t+' '+c+': '+d);drawn[id][t+c]=got;mine[r]=1;}
      for(let r=0;r<H;r++){if(mine[r])continue;const inWalk=t&&Object.keys(C['']).some(c=>+c.split('_')[0]===r)&&!(r>=12&&r<16);rows++;let d=0;
        for(let q=0;q<9;q++)d+=diff(cell(s,w,r,q),inWalk?cell(walk[1],walk[0],r,q):cell(td,tw,r,q));if(d)back.push(id+t+' row '+r+(inWalk?' (the walking sheet\'s)':'')+': '+d);}}
    if(OUT){const u=await ev(`IMG[SPR.farmer.src].toDataURL()`);fs.writeFileSync(path.join(OUT,`sheet_${id}.png`),Buffer.from(u.split(',')[1],'base64'));}}
  ok(`${LOOKS.map(l=>l[0]).join(', ')}: each takes the reset path`,!notpl.length,notpl);
  ok(`${cells} installed cells (the walking sheet and the five tool sheets) are the cells as composed by depth, 0 px`,cells>0&&!off.length,off.slice(0,8));
  ok(`every other row is today's, whole, or on a tool sheet the walking sheet's (${rows} rows)`,rows>0&&!back.length,back.slice(0,8));
  // every hair colour the maker offers
  const cols=JSON.parse(await ev('JSON.stringify(LOOK_OPTS.hair)'));let gain=0,moved=0,out=0;const split=[],same=[];
  for(const S_ of EX.styles){const id=S_.id;for(const col of cols){await ev(`__ht.look('${id}',{hair:'${col}'})`);const [w,s]=buf(await ev(`__ht.sheet('')`));const M=new Map();let mv=0;
      for(const c of Object.keys(S_.cells[''])){const [r,q]=c.split('_').map(Number),got=cell(s,w,r,q),d=drawn[id][c],bd=drawn.none[c];
        for(let j=0;j<3072;j++){if((d[j]<0)!==(got[j]<0))gain++;if(d[j]<0)continue;if(d[j]!==got[j]){mv++;if(d[j]===bd[j])out++;}if(d[j]!==bd[j]){let m=M.get(d[j]);if(!m)M.set(d[j],m=new Map());m.set(got[j],(m.get(got[j])||0)+1);}}}
      moved+=mv;if(!mv)same.push(id+' '+col);for(const [a,m] of M)if(m.size>1)split.push([id,col,'#'+a.toString(16).padStart(6,'0'),[...m].map(([v,x])=>'#'+v.toString(16).padStart(6,'0')+' '+x)]);
      if(OUT){const u=await ev(`IMG[SPR.farmer.src].toDataURL()`);fs.writeFileSync(path.join(OUT,`colour_${id}_${col.slice(1)}.png`),Buffer.from(u.split(',')[1],'base64'));}}}
  ok(`${cols.length} hair colours on ${EX.styles.length} styles: no pixel gained or lost, the hair's colours move`,gain===0&&moved>0,{gain,moved});
  ok('a hair colour changes nothing outside the style\'s own pixels',out===0,out);
  ok('each drawn hair colour goes to one colour of the look',!split.length,split.slice(0,6));
  console.log('  colours that draw the art as drawn: '+JSON.stringify(same));
  // (a hair with no reset sheet is picked from the maker's own list, so this can't go stale as styles are installed)
  {const old=await ev(`LOOK_OPTS.style.map(x=>x[0]).find(id=>id!=='bald'&&!SH.spr['pl_hair_'+id+'_f'])||''`);
    if(!old)ok('a style with no reset sheet drops the whole look to today\'s (skipped: every hair has a reset sheet)',true,'');
    else{const pl=await ev(`__ht.look('${old}')`),[w,s]=buf(await ev(`__ht.sheet('')`)),[tw,td]=buf(await ev(`__ht.today('')`));ok(`a style with no reset sheet (${old}) drops the whole look to today's`,pl===false&&s.equals(td)&&w===tw,pl);}}
  // the skin a style lays over what her bob shaded (hair_f.UNDER_SKIN, in the style's own sheet under a skin key) follows the skin colour as the base's skin does
  {const STEPS=[0x85383a,0xde7e6e,0xfcc49c,0xfedca7];let n=0,bad=0;
    for(const sk of ['#f6d8c0','#5e3a26']){await ev(`__ht.look('none',{skin:'${sk}'})`);const [bw,bs]=buf(await ev(`__ht.sheet('')`));const M=new Map();
      for(const c of Object.keys(EX.bald[''])){const [r,q]=c.split('_').map(Number),got=cell(bs,bw,r,q),bd=drawn.none[c];for(let j=0;j<3072;j++)if(STEPS.includes(bd[j]))M.set(bd[j],got[j]);}
      for(const S_ of EX.styles){const id=S_.id;await ev(`__ht.look('${id}',{skin:'${sk}'})`);const [w,s]=buf(await ev(`__ht.sheet('')`));
        for(const c of Object.keys(S_.cells[''])){const [r,q]=c.split('_').map(Number),got=cell(s,w,r,q),d=drawn[id][c],bd=drawn.none[c];
          for(let j=0;j<3072;j++)if(d[j]!==bd[j]&&STEPS.includes(d[j])){n++;if(got[j]!==M.get(d[j]))bad++;}}}}
    ok('the skin a short style lays over what her bob shaded takes the skin colour as the base does (the palest and the deepest skin)',n>0&&bad===0,{pixels:n,bad});}
  // the maker's figure: every clip it offers, every facing
  const anim=JSON.parse(await ev('JSON.stringify(WDU_ANIM.map(a=>[a[0],a[1],a[2]]))'));
  const fig=async(i,dir)=>ev(`(async()=>{WDU.anim=${i};WDU.dir=WDU_DIRS.indexOf('${dir}');WDU.pvKey='';const P=()=>shPlan(S.look.w);for(let k=0;k<200;k++){await new Promise(r=>setTimeout(r,60));if(WDU.pvKey&&!SH.pend&&(!P()||shReady(P())))break;}
    WDU.pvKey='';for(let k=0;k<100&&!WDU.pvKey;k++)await new Promise(r=>setTimeout(r,50));const c=document.createElement('canvas');c.width=432;c.height=64;c.getContext('2d').drawImage(WDU.pvc,0,0);return [WDU.pvRow].concat(__ht.b64(c));})()`);
  const mk=[],seen={};let fc=0;
  for(const S_ of EX.styles){const id=S_.id;await ev(`__ht.look('${id}')`);
    for(let i=0;i<anim.length;i++)for(const f of ['S','E','N','W']){const t=anim[i][1]||'',[r,w,d]=await fig(i,f);const B=Buffer.from(d,'base64');let hit=0;
      for(let q=0;q<9;q++){const wd=drawn[id][t+r+'_'+q]||(!t||r<12||r>15?drawn[id][r+'_'+q]:null);if(!wd)continue;hit++;fc++;const e=diff(wd,cell(B,w,0,q));if(e)mk.push([id,anim[i][0],f,q,e]);}
      seen[anim[i][0]+(hit?'':' (today\'s)')]=1;}
    if(OUT){await fig(0,'S');await W(300);await pg.screenshot({path:path.join(OUT,`maker_${id}.png`)});}}
  ok(`the maker's figure shows the same frames (${fc})`,fc>0&&!mk.length,mk.slice(0,6));
  console.log('  the maker\'s clips: '+Object.keys(seen).join(', '));
  // the maker's cards: what each style's card shows
  {const r=JSON.parse(await ev(`(()=>{const out={crop:WDU_CROP.hair,cards:{}};const P=document.getElementById('wdPanel');for(const id of ${JSON.stringify(EX.styles.map(s=>s.id))}){const cv=P&&P.querySelector('canvas[data-th="hair:'+id+'"]');out.cards[id]=cv&&cv.dataset.ok?__ht.b64(cv):null;}return JSON.stringify(out);})()`));
    const [cx,cy,cw,chh]=r.crop,note={};
    for(const S_ of EX.styles){const c=r.cards[S_.id];if(!c){note[S_.id]='no card drawn';continue;}const B=Buffer.from(c[1],'base64'),wd=drawn[S_.id]['10_0'];let d=0;
      for(let y=0;y<chh;y++)for(let x=0;x<cw;x++)if(px(B,(y*c[0]+x)*4)!==wd[(cy+y)*48+cx+x])d++;note[S_.id]=d?'not the reset frame ('+d+' px of '+cw*chh+' differ: today\'s art)':'the reset frame';}
    console.log('  the maker\'s hair cards (each style drawn on her as she was when the list was built): '+JSON.stringify(note));
    if(OUT)await pg.screenshot({path:path.join(OUT,'maker_cards.png')});}
  // in the world: walking and running each way draw from the installed rows
  await pg.evaluate(()=>document.getElementById('cGo').click());await W(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});await W(1500);
  await ev(`__ht.look('${EX.styles[0].id}')`);await ev(`(()=>{const o=CanvasRenderingContext2D.prototype.drawImage;window.__rows={};CanvasRenderingContext2D.prototype.drawImage=function(im,sx,sy,sw,sh){if(arguments.length===9&&im===IMG[SPR.farmer.src]&&sw===48&&sh===64){const k=sy/64;__rows[k]=(__rows[k]||0)|1<<(sx/48);}return o.apply(this,arguments);};})();1`);
  const world={};for(const [key,f] of [['s','S'],['d','E'],['w','N'],['a','W']]){await ev('window.__rows={};1');await pg.keyboard.down(key);await W(1500);if(OUT)await pg.screenshot({path:path.join(OUT,'world_'+f+'.png')});await pg.keyboard.up(key);await W(300);world[f]=await ev('JSON.stringify([__rows,P.dir,+P.spd.toFixed(2)])');}
  console.log('  rows drawn in the world: '+JSON.stringify(world));
  const WR={N:0,W:1,S:2,E:3},inst=new Set(Object.keys(EX.styles[0].cells['']).map(c=>+c.split('_')[0]));
  ok('walking and standing in the world draw only from rows the style has',Object.entries(world).every(([f,v])=>{const [r]=JSON.parse(v);const ks=Object.keys(r).map(Number);return ks.length&&(r[WR[f]]||r[WR[f]+4])&&ks.every(k=>inst.has(k));}),world);
  ok('no page errors',!errs.length,errs);
  await b.close();console.log(bad?`${bad} of ${n} FAILED`:`all ${n} passed`);process.exit(bad?1:0);})();
