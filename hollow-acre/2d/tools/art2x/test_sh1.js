/* The reset art's hookup (src/sh1.js, tools/art2x/reset/P1_ROLLOUT.md §4). Opens a readable build and checks:
   - without ?sh=1: nothing is asked of spr/sh, no wrapper is installed, and the player's sheets are today's;
   - with ?sh=1: the index and her body's data load;
   - THE LOCK CHECK: her sample look (base, bob, blouse, trousers, apron, riding boots at the sample's own colours) on the female
     body, composed by the game's own composer (wdComposeRows, in the page), gives every installed cell its locked frame with 0 px
     different, on the walking sheet and on all five tool sheets. The cells and their locks come from reset/sheet.py's own lock
     table (`sheet.py installed`): her idle at rest and the blink (N: frame 3 = frame 0) in all four facings, with frames 1-2 her
     frame 0 held (the breath hasn't passed), walk col 0 (= idle), walk N W S E 1-8, run N W S E 1-8, slash E and W 0-5;
   - THE CELL COUNTS: the plan draws exactly those cells (idle 4, walk 9 and run 8 a facing, slash E and W 6, nothing else), and the
     index lists them on each of her six walking sheets and nothing on her 30 tool sheets;
   - THE COMPLETE-ROW RULE (src/sh1.js shNeed): a row (a clip in one facing) is the reset art only when every frame the game plays in
     it is installed; no row of any of the six sheets mixes the two styles (each played frame of a reset row differs from today's,
     each of any other row is today's, pixel for pixel; the run's unplayed col 0 is today's); with one frame taken from one layer's
     index (the hair's walk S 5) the walk S row is today's, whole, while idle S stays new; with the breath taken out of the index the
     idle S row is today's, whole (never new rest, today's breath, new blink), while walk S, which shares its col 0, stays new;
   - the whole-look fallback: a look with one layer that has no reset sheet (long hair) is today's, whole; the male body (no reset
     sheets) wearing her costume is today's, whole;
   - shforce: that look with the missing layer left out (her frames without the hair);
   - recolouring: at the first picks the art draws as drawn (the lock check); another bodice colour changes only the bodice's
     keyed pixels, never the outline;
   - a second hair colour or a pattern keeps the look today's (the reset keys don't draw them yet);
   - the anchors: a reset frame's are the body's own (body_f.json), every other frame's today's; the HUD face is cut from the
     reset frame at the body's anchor; the sprite's fear face is not painted on a reset frame;
   - a friend: a female friend in her look gets the reset frames; a male one gets today's;
   - no page errors. Tools per frame (B4) are not drawn yet: that check is skipped and says so;
   - THE DEFAULT LOOK (P1_ROLLOUT §5.6): in a new game's maker the male body opens in today's default; picking Female puts on her sample
     costume (no undo step), and the maker's figure draws her reset frames (idle S's four frames and walk S's nine, 0 px from their
     locks); back on Male, untouched, it is today's default again; Drive keeps her look in the look and the save and the world draws it;
     a look you changed is never swapped, nor is the wardrobe's of a game in play, nor a save on Continue; an index that comes in after
     the maker opened still puts
     her costume on; without ?sh=1 picking Female changes nothing and the figure is today's;
   - MEMORY: only the sheets with a frame to compose are fetched and decoded (her 6 walking sheets, none of her 30 empty tool sheets);
     each is let go once no compose has read it for 3 s, while her look still draws and its HUD face is read back from the installed
     sheet with nothing fetched or decoded; a look changed after that decodes them again from the kept files, with no download.
   Usage: node test_sh1.js <url of the build> [outdir]       PASS/FAIL/SKIP per check; exit code 1 on any FAIL. */
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const zlib=require('zlib');
const url=(process.argv[2]||'http://localhost:8766/test2d_rel367.html').replace(/\?.*$/,''),OUT=process.argv[3]||null;if(OUT)fs.mkdirSync(OUT,{recursive:true});
let fails=0;const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info).slice(0,700):''));};
const skip=(name,why)=>console.log('SKIP '+name+'  '+why);
const W=ms=>new Promise(r=>setTimeout(r,ms));
// a PNG (8-bit RGBA, not interlaced: how the locked frames are saved) decoded here in node, so the truth never passes through the browser
function png(file){const b=fs.readFileSync(file);let p=8,w=0,h=0,ct=0,bd=0;const idat=[];
  while(p<b.length){const n=b.readUInt32BE(p),t=b.toString('ascii',p+4,p+8),d=b.subarray(p+8,p+8+n);p+=12+n;
    if(t==='IHDR'){w=d.readUInt32BE(0);h=d.readUInt32BE(4);bd=d[8];ct=d[9];if(d[12])throw new Error(file+': interlaced');}else if(t==='IDAT')idat.push(d);else if(t==='IEND')break;}
  if(bd!==8||(ct!==6&&ct!==2))throw new Error(file+': not 8-bit RGB(A)');const ch=ct===6?4:3,raw=zlib.inflateSync(Buffer.concat(idat)),st=w*ch,out=Buffer.alloc(w*h*4);let prev=Buffer.alloc(st);
  for(let y=0;y<h;y++){const f=raw[y*(st+1)],line=Buffer.from(raw.subarray(y*(st+1)+1,(y+1)*(st+1)));
    for(let i=0;i<st;i++){const a=i>=ch?line[i-ch]:0,u=prev[i],c=i>=ch?prev[i-ch]:0;let v=line[i];
      if(f===1)v+=a;else if(f===2)v+=u;else if(f===3)v+=(a+u)>>1;else if(f===4){const q=a+u-c,pa=Math.abs(q-a),pb=Math.abs(q-u),pc=Math.abs(q-c);v+=pa<=pb&&pa<=pc?a:pb<=pc?u:c;}line[i]=v&255;}
    for(let x=0;x<w;x++){const o=(y*w+x)*4;out[o]=line[x*ch];out[o+1]=line[x*ch+1];out[o+2]=line[x*ch+2];out[o+3]=ch===4?line[x*ch+3]:255;}prev=line;}
  return {w,h,d:[...out]};}
// her installed cells and their locks, from reset/sheet.py's own lock table (`sheet.py installed`: [row, col, frame, its lock, held]):
// every locked frame at its cells (walk col 0 is idle col 0), her idle frame 0 held over the breath's cells 1-2
const INST=JSON.parse(require('child_process').execFileSync('python3',['-I',path.join(__dirname,'reset','sheet.py'),'installed','--body','f'],{encoding:'utf8',maxBuffer:1<<26}));
const PNGS={},CELLS=INST.map(([row,col,name,lock,held])=>[name+(held?' (held)':'')+' r'+row+'c'+col,row,col,PNGS[lock]||(PNGS[lock]=png(path.join(__dirname,'reset',lock))),name]);
const truth=(row,col)=>{const c=CELLS.find(c=>c[1]===row&&c[2]===col);return c&&c[3].d;};
// today's clip table (spr/lpc/farmer.json): row -> [clip, facing]; and the cells her install should hold, a clip and facing at a time
const CLIPS=JSON.parse(fs.readFileSync(path.join(__dirname,'..','..','spr','lpc','farmer.json'),'utf8')).clips,ROWOF={};
for(const [c,F] of Object.entries(CLIPS))for(const [f,[r]] of Object.entries(F))ROWOF[r]=c+' '+f;
const WANT={};for(const r in ROWOF)WANT[ROWOF[r]]=0;for(const f of 'NWSE'){WANT['idle '+f]=4;WANT['walk '+f]=9;WANT['run '+f]=8;}WANT['slash E']=WANT['slash W']=6;
async function page(b,q){const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  await ctx.addInitScript(()=>{window.WebSocket=function(){return {readyState:0,send(){},close(){},addEventListener(){},removeEventListener(){}};};});
  const pg=await ctx.newPage();const errs=[],reqs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));pg.on('request',r=>{const u=r.url();if(/spr\/sh\/|sh1/.test(u))reqs.push(u.replace(/^.*?:\d+\//,''));});
  await pg.goto(url+q,{timeout:120000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await pg.click('#begin');await W(800);await pg.evaluate(()=>document.getElementById('cGo').click());await W(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});await W(1500);
  return {ctx,pg,errs,reqs,ev:c=>pg.evaluate(c=>__game.ev(c),c)};}
// in the page: helpers to set a look, wait for its sheets, and read frames
const HELP=`window.__sh=window.__sh||{
  set(w,body){S.look.w=w;S.look.body=body;applyLook();},
  async ready(want){for(let k=0;k<200;k++){await new Promise(r=>setTimeout(r,100));const im=IMG[SPR.farmer.src];if(im&&im.getContext&&WD.applied===wdSig(S.look.w)&&!wdNeed(S.look.w,WD_TOOLS).length&&!SH.pend&&(!want||SH.pl))return true;}return false;},
  frame(c,row,col){const d=c.getContext('2d').getImageData(col*48,row*64,48,64).data;return Array.from(d);},
  today(w,tool){return SH.base.wdSheets(w,[tool||''])[tool||''].c;},
  her(){return shSampleLook('f');}};1`;
const cmp=(a,b)=>{let d=0;for(let i=0;i<a.length;i+=4){const ta=a[i+3]===0,tb=b[i+3]===0;if(ta&&tb)continue;if(ta!==tb||a[i]!==b[i]||a[i+1]!==b[i+1]||a[i+2]!==b[i+2]||a[i+3]!==b[i+3])d++;}return d;};
// ---- the default look (P1_ROLLOUT §5.6): a page at the title, ready for New game (delay: spr/sh/index.json held back that many ms)
async function maker(b,q,delay){const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  if(delay)await ctx.route(/spr\/sh\/index\.json/,async r=>{await W(delay);try{await r.continue();}catch(e){}});
  await ctx.addInitScript(()=>{window.WebSocket=function(){return {readyState:0,send(){},close(){},addEventListener(){},removeEventListener(){}};};});
  const pg=await ctx.newPage();const errs=[],reqs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));pg.on('request',r=>{const u=r.url();if(/spr\/sh\/|sh1/.test(u))reqs.push(u.replace(/^.*?:\d+\//,''));});
  const title=async()=>{await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});await pg.evaluate(c=>__game.ev(c),MK);};
  await pg.goto(url+q,{timeout:120000});await title();
  return {ctx,pg,errs,reqs,ev:c=>pg.evaluate(c=>__game.ev(c),c),title,begin:async()=>{await pg.click('#begin');await W(900);}};}
// in the page: today's default look (the boot's own path: the old keys' defaults migrated, then split), hers, the maker's state, and the
// maker's figure (wardui378's WDU.pvc: the row it shows, composed for the look) in a clip and facing once every sheet it asks for is in
const MK=`window.__mk=window.__mk||{
  def(){const o=wdMigrate(Object.assign({},LOOK_DEF));wdSplit(o);return wdEnc(o);},
  her(){return wdEnc(shSampleLook('f'));},
  st(){return {on:WDU.on,edit:WDU.edit,b:S.look.body,enc:wdEnc(S.look.w),hist:WDU.hist.length,undo:!!($('wdUndo')&&$('wdUndo').disabled)};},
  async fig(clip,dir){WDU.anim=WDU_ANIM.findIndex(a=>a[2]===clip&&!a[1]);WDU.dir=WDU_DIRS.indexOf(dir);WDU.pvKey='';const P=()=>SH.on?shPlan(S.look.w):null;
    for(let k=0;k<200;k++){await new Promise(r=>setTimeout(r,100));if(WDU.pvKey&&!SH.pend&&(!P()||shReady(P())))break;}
    WDU.pvKey='';for(let k=0;k<100&&!WDU.pvKey;k++)await new Promise(r=>setTimeout(r,50));   // (composed once more, with everything in)
    return {row:WDU.pvRow,px:Array.from(WDU.pvc.getContext('2d').getImageData(0,0,48*9,64).data)};}};1`;
const cut=(px,col)=>{const o=[];for(let y=0;y<64;y++)for(let x=0;x<48;x++){const i=(y*432+col*48+x)*4;o.push(px[i],px[i+1],px[i+2],px[i+3]);}return o;};
(async()=>{const b=await chromium.launch();
  // ---- flag off
  {const A=await page(b,'');const r=await A.ev(`({on:SH.on,wrapped:!!SH.base.wdLayers,idx:SH.idx,spr:Object.keys(SH.spr).length})`);
    ok('flag off: the module does nothing (no wrapper, no index)',r.on===false&&!r.wrapped&&!r.idx&&r.spr===0,r);
    await A.ev(HELP);await A.ev(`__sh.set(__sh.her()||{v:1,it:{hair:'bob',top:'blouse',bottom:'trousers',outer:'apron',shoes:'ridingboots'},pat:{},c:{}},'f');1`);await A.ev('__sh.ready()');await W(800);
    ok('flag off: nothing asked of spr/sh, even for her look',A.reqs.length===0,A.reqs);ok('flag off: no page errors',A.errs.length===0,A.errs);await A.ctx.close();}
  // ---- flag on
  const A=await page(b,'?sh=1');await A.ev(HELP);
  let r=await A.ev(`(async()=>{for(let k=0;k<100&&!SH.idx;k++)await new Promise(r=>setTimeout(r,100));return {on:SH.on,idx:SH.idx,n:Object.keys(SH.spr).length,body:Object.keys(SH.body),look:shSampleLook('f')};})()`);
  ok('flag on: the index and body_f load',r.on&&r.idx&&r.n>0&&r.body.includes('f')&&!!r.look,{n:r.n,body:r.body,look:r.look&&r.look.it});
  await A.ev(`__sh.set(__sh.her(),'f');1`);const rd=await A.ev('__sh.ready(true)');
  r=await A.ev(`({pl:!!SH.pl,bd:SH.pl&&SH.pl.bd,layers:wdLayers(S.look.w,'').map(l=>l.name)})`);ok('her look on the female body takes the reset path',rd&&r.pl&&r.bd==='f',r);
  // THE LOCK CHECK: every installed cell on the walking sheet and the five tool sheets (a held cell against its frame 0's lock)
  const tools=['','_hoe','_can','_pick','_axe','_rod'],per={},bad=[];let worst=0;
  for(const t of tools)for(const [nm,row,col,tr,fn] of CELLS){const fr=await A.ev(`__sh.frame(IMG[SPR['farmer${t}'].src],${row},${col})`);const d=cmp(fr,tr.d);worst=Math.max(worst,d);
    const k=(t||'walk')+' '+ROWOF[row];per[k]=(per[k]||0)+1;if(d)bad.push(`${t||'walk'} ${nm}: ${d}`);}
  console.log('  lock check, cells per sheet and clip:\n    '+Object.entries(per).map(([k,n])=>k+' '+n).join(', '));
  ok(`LOCK: her layers through the game's composer give each of her ${CELLS.length} installed cells its locked frame (${new Set(INST.map(c=>c[2])).size} locks, ${INST.filter(c=>c[4]).length} cells held) with 0 px different, on all six sheets`,worst===0&&CELLS.length>0,{worst,bad:bad.slice(0,8)});
  if(OUT){await A.ev(`(()=>{const c=IMG[SPR.farmer.src];window.__png=c.toDataURL();})()`);const u=await A.ev('window.__png');fs.writeFileSync(path.join(OUT,'her_sheet.png'),Buffer.from(u.split(',')[1],'base64'));}
  // THE CELL COUNTS: the plan's cells per clip and facing, against her install (sheet.py) and the counts this install should have; the
  // index lists them on every walking sheet and nothing on any tool sheet
  r=await A.ev(`(()=>{const P=SH.pl,n=m=>{let k=0;for(;m;m>>=1)k+=m&1;return k;},rows={},tools={};for(let r=0;r<29;r++)rows[r]=P.per[''][r]|0;
      for(const t of ['_hoe','_can','_pick','_axe','_rod'])for(let r=12;r<16;r++)tools[t]=(tools[t]|0)+n(P.per[t][r]|0);
      const walk=Object.keys(SH.spr).filter(k=>/_f$/.test(k)&&!/_(hoe|can|pick|axe|rod)_f$/.test(k)),tsh=Object.keys(SH.spr).filter(k=>/_(hoe|can|pick|axe|rod)_f$/.test(k));
      return {rows,tools,walk:walk.map(k=>[k,JSON.stringify(SH.spr[k].frames)]),tsh:tsh.length,tdraw:tsh.filter(k=>Object.values(SH.spr[k].frames).some(m=>m)).length};})()`);
  {const got={},inst={},mask={};for(const k in WANT)got[k]=inst[k]=0;
    for(const [row,m] of Object.entries(r.rows)){let c=0;for(let x=m;x;x>>=1)c+=x&1;got[ROWOF[row]]+=c;if(m)mask[row]=m;}
    for(const [row] of INST)inst[ROWOF[row]]++;const im={};for(const [row,col] of INST)im[row]=(im[row]|0)|1<<col;
    const same=JSON.stringify(Object.keys(WANT).map(k=>[k,got[k],inst[k],WANT[k]]).filter(([,a,b,c])=>a!==c||b!==c));
    console.log('  cells per clip and facing: '+Object.entries(got).filter(([,n])=>n).map(([k,n])=>k+' '+n).join(', ')+'; every other clip 0');
    ok(`CELL COUNTS: her plan draws ${Object.values(got).reduce((a,b)=>a+b,0)} cells, the install's ${INST.length} (idle 4, walk 9, run 8 a facing; slash E and W 6; thrust, slash S and N, hurt, spellcast and sit 0), none on a tool's own rows`,
      same==='[]'&&INST.length===96&&Object.values(r.tools).every(v=>v===0),{mismatch:same,tools:r.tools});
    const wm=JSON.stringify(Object.fromEntries(Object.entries(im).map(([k,v])=>[k,v]).sort((a,b)=>a[0]-b[0])));
    ok('CELL COUNTS: the index lists exactly her installed cells on each of her 6 walking sheets, and nothing on her 30 tool sheets',
      r.walk.length===6&&r.walk.every(([,f])=>JSON.stringify(Object.fromEntries(Object.entries(JSON.parse(f)).filter(([,v])=>v).sort((a,b)=>a[0]-b[0])))===wm)&&r.tsh===30&&r.tdraw===0,
      {walk:r.walk.map(([k,f])=>k+' '+f).slice(0,2),toolSheets:r.tsh,toolSheetsDrawing:r.tdraw});}
  // THE COMPLETE-ROW RULE: shNeed is the clip table's frames a row, the run's col 0 left out
  r=await A.ev(`Array.from({length:29},(_,r)=>shNeed(r))`);
  {const want=Array.from({length:29},(_,row)=>{const [c]=ROWOF[row].split(' ');const n=CLIPS[c][ROWOF[row].split(' ')[1]][1];return ((1<<n)-1)&~(c==='run'?1:0);});
    ok('complete-row rule: a row\'s frames are the clip table\'s (walk 9, run 1-8, idle 4, thrust 8, slash 6, hurt 6, spellcast 7, sit 4)',JSON.stringify(r)===JSON.stringify(want),{got:r,want});}
  // no row of any of the six sheets mixes the two styles: a row's played frames are all reset frames (each differing from today's) or all
  // today's (each pixel for pixel); the frames no clip plays (the run's col 0, a row's cols past its clip) are today's
  const ROWS=`((w,tools)=>{const res={};for(const t of tools){const T=__sh.today(w,t),I=IMG[SPR['farmer'+t].src],o=res[t||'walk']={newRows:[],todayRows:[],mixed:[],unplayed:0};
      const fr=(c,row,col)=>c.getContext('2d').getImageData(col*48,row*64,48,64).data;
      for(let row=0;row<29;row++){const need=shNeed(row);let cov=0,diff=0,n=0;
        for(let col=0;col<9;col++){const a=fr(I,row,col),b=fr(T,row,col);let d=false;for(let i=0;i<a.length;i++)if(a[i]!==b[i]){d=true;break;}
          if(!(need>>col&1)){if(d)o.unplayed++;continue;}n++;if(SH.pl&&shCov(SH.pl,t,row,col))cov++;if(d)diff++;}
        if(cov===n&&diff===n)o.newRows.push(row);else if(cov===0&&diff===0)o.todayRows.push(row);else o.mixed.push([row,cov,diff,n]);}}return res;})`;
  r=await A.ev(`${ROWS}(S.look.w,['','_hoe','_can','_pick','_axe','_rod'])`);
  {const NEW=[0,1,2,3,4,5,6,7,8,9,10,11,17,19];const good=Object.values(r).every(o=>JSON.stringify(o.newRows)===JSON.stringify(NEW)&&o.mixed.length===0&&o.unplayed===0&&o.todayRows.length===29-NEW.length);
    ok('NO MIXED ROW: on all six sheets every row is her reset art in every played frame (walk, run, idle N W S E; slash E, W) or today\'s in every frame (the thrust, slash S and N, hurt, spellcast, sit); the run\'s unplayed col 0 is today\'s',
      good,Object.fromEntries(Object.entries(r).map(([k,o])=>[k,{newRows:o.newRows.map(x=>ROWOF[x]).join(','),today:o.todayRows.length,mixed:o.mixed,unplayed:o.unplayed}])));}
  // an incomplete row is today's, whole: (a) one frame taken from one layer's index (the hair's walk S frame 5); (b) the idle's breath taken
  // out of the base's index (idle S as rest and blink only): never new rest, today's breath, new blink. Then the index put back
  const CUT=(sheet,row,keep)=>`(async()=>{const s=SH.spr['${sheet}'],was=s.frames[${row}];s.frames[${row}]=was&${keep};SH.plans.clear();WD.sheets.clear();applyLook();await __sh.ready(true);
      const o=${ROWS}(S.look.w,['']).walk,res={newRows:o.newRows,mixed:o.mixed,cov:[0,1,2,3,4,5,6,7,8].filter(c=>shCov(SH.pl,'',${row},c)),anc:JSON.stringify(wdAnchor('',${row},0))===JSON.stringify(SH.base.wdAnchor('',${row},0))};
      s.frames[${row}]=was;SH.plans.clear();WD.sheets.clear();applyLook();await __sh.ready(true);return res;})()`;
  {const a=await A.ev(CUT('pl_hair_bob_f',2,511&~(1<<5))),b2=await A.ev(CUT('pl_base_f',10,1|8));
    const back=await A.ev(`${ROWS}(S.look.w,['']).walk`);
    ok('complete-row rule: the hair\'s index without walk S frame 5 makes walk S today\'s, whole (all 9 frames, its anchors too), and only it: idle S stays new',
      !a.newRows.includes(2)&&a.newRows.includes(10)&&a.newRows.length===13&&a.mixed.length===0&&a.cov.length===0&&a.anc,a);
    ok('complete-row rule: the base\'s index with idle S as rest and blink only makes idle S today\'s, whole (never new rest, today\'s breath, new blink); walk S, which shares its col 0, stays new',
      !b2.newRows.includes(10)&&b2.newRows.includes(2)&&b2.newRows.length===13&&b2.mixed.length===0&&b2.cov.length===0&&b2.anc,b2);
    ok('complete-row rule: with the index put back her rows are new again',back.newRows.length===14&&back.mixed.length===0,{newRows:back.newRows});}
  // the whole-look fallback
  r=await A.ev(`(async()=>{const out={};const whole=(w,bd)=>{const T=__sh.today(w,''),I=IMG[SPR.farmer.src];const a=T.getContext('2d').getImageData(0,0,432,1856).data,b=I.getContext('2d').getImageData(0,0,432,1856).data;let d=0;for(let i=0;i<a.length;i++)if(a[i]!==b[i])d++;return d;};
    let w=__sh.her();w.it.hair='long';__sh.set(w,'f');await __sh.ready();out.longhair={plan:!!shPlan(w),pl:!!SH.pl,diff:whole(w,'f')};
    w=__sh.her();__sh.set(w,'m');await __sh.ready();out.male={plan:!!shPlan(S.look.w),pl:!!SH.pl,diff:whole(S.look.w,'m')};
    w=__sh.her();w.it.dye='tips';__sh.set(w,'f');await __sh.ready();out.dye={plan:!!shPlan(w),diff:whole(w,'f')};
    w=__sh.her();w.pat={top:'plaid'};__sh.set(w,'f');await __sh.ready();out.pattern={plan:!!shPlan(w),diff:whole(w,'f')};return out;})()`);
  ok('whole-look fallback: one layer with no reset sheet (long hair) draws today\'s sheet, whole',!r.longhair.plan&&!r.longhair.pl&&r.longhair.diff===0,r.longhair);
  ok('whole-look fallback: the male body (no reset sheets) in her costume draws today\'s, whole',!r.male.plan&&!r.male.pl&&r.male.diff===0,r.male);
  ok('a second hair colour or a pattern keeps the look today\'s, whole',!r.dye.plan&&r.dye.diff===0&&!r.pattern.plan&&r.pattern.diff===0,{dye:r.dye,pattern:r.pattern});
  // recolouring: another bodice colour changes only the bodice's keyed pixels, never the outline
  await A.ev(`(()=>{const w=__sh.her();__sh.set(w,'f');})()`);await A.ev('__sh.ready(true)');
  const base=await A.ev(`__sh.frame(IMG[SPR.farmer.src],10,0)`);
  await A.ev(`(()=>{const w=__sh.her();w.c.top='#2a6a4a';__sh.set(w,'f');})()`);await A.ev('__sh.ready(true)');
  const rec=await A.ev(`__sh.frame(IMG[SPR.farmer.src],10,0)`);
  const keys=await A.ev(`(()=>{const s=SH.spr.pl_top_blouse_f.keys.top.steps.map(x=>x[0]);return {top:s,outline:SH.spr.pl_top_blouse_f.keys&&'#2e1a01'};})()`);
  {const hx=(d,i)=>'#'+[d[i],d[i+1],d[i+2]].map(v=>v.toString(16).padStart(2,'0')).join('');let ch=0,stray=0,ol=0;
    for(let i=0;i<base.length;i+=4){if(!base[i+3])continue;const a=hx(base,i),c=hx(rec,i);if(a!==c){ch++;if(!keys.top.includes(a))stray++;}if(a==='#2e1a01'&&c!==a)ol++;}
    ok('recolour: another bodice colour changes only the bodice\'s keyed pixels (the outline never)',ch>20&&stray===0&&ol===0,{changed:ch,stray,outline:ol});}
  // shforce: the missing layer is left out
  {const F=await page(b,'?sh=1&shforce=1');await F.ev(HELP);await F.ev(`(async()=>{for(let k=0;k<100&&!SH.idx;k++)await new Promise(r=>setTimeout(r,100));const w=shSampleLook('f');w.it.hair='long';__sh.set(w,'f');})()`);
    const ok2=await F.ev('__sh.ready(true)');const fr=await F.ev(`__sh.frame(IMG[SPR.farmer.src],10,0)`);
    const hair=await F.ev(`(async()=>{await hdNeed([SH.spr.pl_hair_bob_f.src]);const im=HD.img[SH.spr.pl_hair_bob_f.src];const c=document.createElement('canvas');c.width=48;c.height=64;c.getContext('2d').drawImage(im,0,10*64,48,64,0,0,48,64);return Array.from(c.getContext('2d').getImageData(0,0,48,64).data);})()`);
    const tr=truth(10,0).slice();for(let i=0;i<hair.length;i+=4)if(hair[i+3])tr[i]=tr[i+1]=tr[i+2]=tr[i+3]=0;
    ok('shforce: a look with a layer missing draws the reset frames without it (her idle S without the hair, 0 px)',ok2&&cmp(fr,tr)===0,{ready:ok2,diff:cmp(fr,tr)});
    ok('shforce: no page errors',F.errs.length===0,F.errs);await F.ctx.close();}
  // the anchors, the HUD face, the sprite's fear face
  await A.ev(`(()=>{const w=__sh.her();__sh.set(w,'f');})()`);await A.ev('__sh.ready(true)');await W(1200);
  r=await A.ev(`(()=>{const B=SH.body.f.anc,J=JSON.stringify,mine=[[10,0],[10,1],[3,4],[6,2],[5,8],[9,3],[17,2],[19,5]],today=[[18,2],[16,1],[27,1],[20,0],[14,3]];
      return {mine:mine.map(([r,c])=>[r,c,J(wdAnchor('',r,c))===J(B[r][c])]),held:J(B[10][1])===J(B[10][0])&&J(B[10][2])===J(B[10][0]),today:today.map(([r,c])=>[r,c,J(wdAnchor('',r,c))===J(SH.base.wdAnchor('',r,c))&&!(B[r]&&B[r][c])])};})()`);
  ok('anchors: a reset frame\'s are body_f\'s (idle, the held breath as frame 0\'s, walk, run, slash E and W), every other frame\'s today\'s (slash S and N, sit, hurt, the thrust)',
    r.mine.every(x=>x[2])&&r.held&&r.today.every(x=>x[2]),r);
  r=await A.ev(`(()=>{const A=wdAnchor('',10,0);FEAR.faceKey=null;FEAR.faces.clear();fearFaceDraw(0,{blink:false,glance:0,tear:false,sweat:false,shake:0},'t');const g=FEAR.cv.getContext('2d'),d=g.getImageData(0,0,19,16).data;
    const c=document.createElement('canvas');c.width=19;c.height=16;c.getContext('2d').drawImage(IMG[SPR.farmer.src],A[0]-9,10*64+A[1]-6,19,16,0,0,19,16);const e=c.getContext('2d').getImageData(0,0,19,16).data;let same=0,n=0;
    for(let i=0;i<d.length;i+=4){if(!e[i+3])continue;n++;if(d[i]===e[i]&&d[i+1]===e[i+1]&&d[i+2]===e[i+2])same++;}return {A,same,n};})()`);
  ok('HUD face: cut from her reset idle S frame at body_f\'s anchor',r.n>150&&r.same/r.n>0.9,r);
  r=await A.ev(`({reset:fearSprFace('farmer',10,0,'S',{tier:3,glance:0,tear:false,sweat:true}),today:fearSprFace('farmer',27,1,'S',{tier:3,glance:0,tear:false,sweat:true})!==undefined})`);
  ok('the sprite\'s fear face is not painted on a reset frame (its painters read today\'s face)',r.reset===null,r);
  // a friend of each body in her costume
  r=await A.ev(`(async()=>{const out={};const L=b=>Object.assign({},lookMini(),{w:wdEnc(shSampleLook('f')),body:b});
    for(const b of ['f','m']){const k=lookKey(L(b));delete CO.sprites[k];let n=null;for(let i=0;i<80;i++){n=await peerSprite(L(b));if(n&&n!=='pending'&&IMG['mem:'+n]&&SH.pend===null)break;await new Promise(r=>setTimeout(r,100));delete CO.sprites[k];}
      const c=IMG['mem:'+n];out[b]={n,frame:c?Array.from(c.getContext('2d').getImageData(48,2*64,48,64).data):null};}return out;})()`);
  {const T=truth(2,1);ok('a female friend in her look gets her reset frames (walk S 1, 0 px)',r.f.frame&&cmp(r.f.frame,T)===0,{n:r.f.n,diff:r.f.frame&&cmp(r.f.frame,T)});
    ok('a male friend in her look gets today\'s frames',r.m.frame&&cmp(r.m.frame,T)>100,{n:r.m.n,diff:r.m.frame&&cmp(r.m.frame,T)});}
  skip('tools per frame, with their tips','no reset tool art yet (P1 B4); today\'s stamped tools draw over every frame');
  ok('flag on: only spr/sh files requested, each under spr/sh/',A.reqs.every(u=>/^spr\/sh\//.test(u))&&A.reqs.length>0,A.reqs.slice(0,6));
  ok('flag on: no page errors',A.errs.length===0,A.errs);
  await A.ctx.close();
  // ---- THE DEFAULT LOOK (P1_ROLLOUT §5.6): her sample costume on the female body in a new game's maker; the male body's stays today's
  {const M=await maker(b,'?sh=1');await M.ev(HELP);await M.ev(`(async()=>{for(let k=0;k<100&&!SH.idx;k++)await new Promise(r=>setTimeout(r,100));return 1;})()`);await M.begin();
    let r=await M.ev(`({st:__mk.st(),def:__mk.def()})`);
    ok('default look: a new game\'s maker opens on the male body in today\'s default look',r.st.on&&!r.st.edit&&r.st.b==='m'&&r.st.enc===r.def,r.st);
    await M.pg.click('#wdRoot [data-bd="f"]');await W(300);r=await M.ev(`({st:__mk.st(),her:__mk.her()})`);
    ok('default look: picking Female puts on her sample costume, with no undo step',r.st.b==='f'&&r.st.enc===r.her&&r.st.hist===1&&r.st.undo,r.st);
    // the figure: idle S (its 4 frames, a frame at a time) and walk S (its 9 frames: the row at once), against her locks
    {const idle=await M.ev(`__mk.fig('idle','S')`),walk=await M.ev(`__mk.fig('walk','S')`);
      let dI=idle.row===10?0:-1,nI=0,dW=walk.row===2?0:-1,nW=0;
      if(dI===0)for(const [,row,col,t] of CELLS)if(row===10){dI+=cmp(cut(idle.px,col),t.d);nI++;}
      if(dW===0)for(const [,row,col,t] of CELLS)if(row===2){dW+=cmp(cut(walk.px,col),t.d);nW++;}
      ok(`default look: the maker's figure draws her reset frames (the ${nI} idle S frames and the ${nW} walk S frames, 0 px from their locks)`,dI===0&&dW===0&&nI===4&&nW===9,{idle:dI,walk:dW,frames:[nI,nW],rows:[idle.row,walk.row]});}
    await M.pg.click('#wdRoot [data-bd="m"]');await W(300);r=await M.ev(`({st:__mk.st(),def:__mk.def()})`);
    ok('default look: back on Male, untouched, it is today\'s default again',r.st.b==='m'&&r.st.enc===r.def&&r.st.hist===1,r.st);
    // a look you changed: picking the body leaves it alone
    r=await M.ev(`(()=>{wduSet('hair','long');const a=__mk.st();document.querySelector('#wdRoot [data-bd="f"]').click();const b=__mk.st();wduUndo();document.querySelector('#wdRoot [data-bd="m"]').click();return {a,b,def:__mk.def(),c:__mk.st()};})()`);
    ok('default look: a look you changed is never swapped when the body is picked',r.a.enc!==r.def&&r.b.b==='f'&&r.b.enc===r.a.enc&&r.c.enc===r.def,{changed:r.a.enc,afterFemale:r.b.enc,undoneOnMale:r.c.enc===r.def});
    // Drive in her look: the look, the stored look and the save keep it, and the world draws her reset frames
    await M.pg.click('#wdRoot [data-bd="f"]');await W(300);await M.pg.click('#cGo');await W(900);await M.ev('try{__game.skip()}catch(e){};1');await W(1500);
    r=await M.ev(`(async()=>{await __sh.ready(true);const st=JSON.parse(localStorage.getItem('hollowLook'+ACCT_SUFFIX)||'{}');saveGame();const sv=readSave().S.look;
      return {enc:wdEnc(S.look.w),b:S.look.body,her:__mk.her(),stored:st.w?wdEnc(wdClean(st.w)):null,storedB:st.body,saved:sv.w?wdEnc(wdClean(sv.w)):null,savedB:sv.body,pl:SH.pl&&SH.pl.bd,frame:__sh.frame(IMG[SPR.farmer.src],10,0)};})()`);
    {const d=cmp(r.frame,truth(10,0));delete r.frame;
      ok('default look: Drive keeps her look on the female body (the look, the stored look, the save) and the world draws her reset frames',
        r.b==='f'&&r.enc===r.her&&r.stored===r.her&&r.storedB==='f'&&r.saved===r.her&&r.savedB==='f'&&r.pl==='f'&&d===0,Object.assign({idleS:d},r,{her:undefined}));}
    // the wardrobe of a game in play never swaps it
    r=await M.ev(`(()=>{wduOpen(true);const a=__mk.st();document.querySelector('#wdRoot [data-bd="m"]').click();const b=__mk.st();wduCancel();return {a,b,her:__mk.her(),after:[S.look.body,wdEnc(S.look.w)]};})()`);
    ok('default look: the wardrobe of a game in play never swaps it (her look picked onto Male stays hers)',r.a.edit&&r.b.b==='m'&&r.b.enc===r.her&&r.after[0]==='f'&&r.after[1]===r.her,{edit:r.a.edit,b:r.b.b,same:r.b.enc===r.her,after:r.after[0]});
    // a save: today's default on the female body is kept as it is on Continue
    await M.ev(`(()=>{S.look.w=wdMigrate(Object.assign({},LOOK_DEF));S.look.body='f';wdSave();saveGame();return 1;})()`);
    await M.pg.reload();await M.title();await M.ev(`(async()=>{for(let k=0;k<100&&!SH.idx;k++)await new Promise(r=>setTimeout(r,100));return 1;})()`);await M.pg.click('#cont');await W(2600);
    r=await M.ev(`({b:S.look.body,enc:wdEnc(S.look.w),def:__mk.def(),maker:WDU.on,mode:S.mode,saved:wdEnc(wdClean(readSave().S.look.w))})`);
    ok('default look: a save is never changed (today\'s default on the female body is still today\'s on Continue)',r.b==='f'&&r.enc===r.def&&r.saved===r.def&&!r.maker,{b:r.b,same:r.enc===r.def,saved:r.saved===r.def,maker:r.maker,mode:r.mode});
    ok('default look: no page errors',M.errs.length===0,M.errs);await M.ctx.close();}
  // the index in after the maker opened (Female already picked): her costume still goes on
  {const M=await maker(b,'?sh=1',7000);await M.begin();await M.pg.click('#wdRoot [data-bd="f"]');await W(200);
    const r=await M.ev(`({idx:SH.idx,st:__mk.st(),def:__mk.def()})`);
    const r2=await M.ev(`(async()=>{for(let k=0;k<200&&!SH.idx;k++)await new Promise(r=>setTimeout(r,100));await new Promise(r=>setTimeout(r,300));return {idx:SH.idx,st:__mk.st(),her:__mk.her()};})()`);
    ok('default look: an index that comes in after the maker opened still puts her costume on',!r.idx&&r.st.b==='f'&&r.st.enc===r.def&&r2.idx&&r2.st.enc===r2.her&&r2.st.hist===1,
      {before:{idx:r.idx,today:r.st.enc===r.def},after:{idx:r2.idx,hers:r2.st.enc===r2.her,hist:r2.st.hist}});
    ok('default look (index late): no page errors',M.errs.length===0,M.errs);await M.ctx.close();}
  // ---- MEMORY: only the sheets with a frame to compose are fetched and decoded; each is let go once no compose has read it for a while
  {const M=await maker(b,'?sh=1');await M.ev(HELP);await M.ev(`(async()=>{for(let k=0;k<100&&!SH.idx;k++)await new Promise(r=>setTimeout(r,100));
      window.__held=()=>Object.keys(HD.img).filter(k=>k.startsWith('spr/sh/')).length+Object.keys(IMG).filter(k=>k.startsWith('spr/sh/')&&!HD.img[k]).length;return 1;})()`);
    await M.begin();await M.pg.click('#wdRoot [data-bd="f"]');await W(300);await M.pg.click('#cGo');await W(900);await M.ev('try{__game.skip()}catch(e){};1');
    const WALK=['pl_base_f','pl_bottom_trousers_f','pl_hair_bob_f','pl_outer_apron_f','pl_shoes_ridingboots_f','pl_top_blouse_f'].map(n=>n+'.png').join();
    const pngs=()=>M.reqs.filter(u=>/\.png/.test(u)).map(u=>u.replace(/^.*\/|\?.*$/g,'')).sort();
    let r=await M.ev(`(async()=>{const ok=await __sh.ready(true);return {ok,srcs:SH.pl.srcs.map(s=>s.replace(/^.*\\//,'')).sort().join(),peak:HD.peak,held:__held(),tools:Object.keys(SH.spr).filter(n=>/_(hoe|can|pick|axe|rod)_f$/.test(n)).length};})()`);
    ok('memory: only the sheets with a frame to compose are fetched and decoded (her 6 walking sheets, none of her 30 empty tool sheets)',
      r.ok&&pngs().join()===WALK&&r.srcs===WALK&&r.tools===30&&r.peak<=6*432*1856*4,{fetched:pngs(),plan:r.srcs,toolSheetsListed:r.tools,peakMB:+(r.peak/1048576).toFixed(1),held:r.held});
    // once no compose has read them for 3 s they are let go; her look still draws, and the HUD face is read back from the installed sheet
    r=await M.ev(`(async()=>{const t0=performance.now();while(performance.now()-t0<15000&&__held())await new Promise(r=>setTimeout(r,200));const ms=Math.round(performance.now()-t0),held=__held(),freed=SH.freed;
      FEAR.faces.clear();FEAR.faceKey=null;const got=HD.got;fearFaceDraw(0,{blink:false,glance:0,tear:false,sweat:false,shake:0},'mem');
      const A=wdAnchor('',10,0),d=FEAR.cv.getContext('2d').getImageData(0,0,19,16).data,c=document.createElement('canvas');c.width=19;c.height=16;c.getContext('2d').drawImage(IMG[SPR.farmer.src],A[0]-9,10*64+A[1]-6,19,16,0,0,19,16);
      const e=c.getContext('2d').getImageData(0,0,19,16).data;let same=0,n=0;for(let i=0;i<d.length;i+=4){if(!e[i+3])continue;n++;if(d[i]===e[i]&&d[i+1]===e[i+1]&&d[i+2]===e[i+2])same++;}
      return {ms,held,freed,pend:!!SH.pend,decoded:HD.got-got,pl:!!SH.pl,face:[same,n],frame:__sh.frame(IMG[SPR.farmer.src],10,0)};})()`);
    {const d=cmp(r.frame,truth(10,0));delete r.frame;
      ok('memory: each sheet is let go once no compose has read it for 3 s; her look still draws, and its HUD face comes from the installed sheet with nothing fetched or decoded',
        r.held===0&&r.freed>=6&&r.pl&&d===0&&!r.pend&&r.decoded===0&&r.face[1]>150&&r.face[0]/r.face[1]>0.9,Object.assign({idleS:d},r));}
    // a look change after that: the sheets decoded again from the files the 2x loader keeps (no download), and the new look drawn from them
    r=await M.ev(`(async()=>{const w=__sh.her();w.c.top='#2a6a4a';__sh.set(w,'f');const ok=await __sh.ready(true);return {ok,pl:!!SH.pl,held:__held(),cov:SH.pl&&shCov(SH.pl,'',10,0)};})()`);
    ok('memory: a look changed after they were let go decodes them again from the kept files (no download) and draws its reset frames',r.ok&&r.pl&&r.cov&&r.held===6&&pngs().join()===WALK,Object.assign({fetched:pngs().length},r));
    ok('memory: no page errors',M.errs.length===0,M.errs);await M.ctx.close();}
  // without ?sh=1: picking Female changes nothing, the figure is today's, nothing asked of spr/sh
  {const M=await maker(b,'');await M.begin();const a=await M.ev(`__mk.st()`);await M.pg.click('#wdRoot [data-bd="f"]');await W(300);
    const r=await M.ev(`({st:__mk.st(),def:__mk.def()})`),fig=await M.ev(`__mk.fig('idle','S')`),today=await M.ev(`Array.from(wdFrame(S.look.w,'',10,0).data)`);
    const d=fig.row===10?cmp(cut(fig.px,0),today):-1;
    ok('default look, flag off: picking Female in a new game\'s maker changes nothing, the figure is today\'s, nothing asked of spr/sh',
      a.enc===r.def&&r.st.b==='f'&&r.st.enc===r.def&&d===0&&M.reqs.length===0&&M.errs.length===0,{before:a.enc===r.def,after:r.st.enc===r.def,figure:d,reqs:M.reqs,errs:M.errs});
    await M.ctx.close();}
  await b.close();console.log(fails?fails+' FAILED':'ALL PASS');process.exit(fails?1:0);})().catch(e=>{console.error(e);process.exit(1);});
