/* The reset art's hookup (src/sh1.js, tools/art2x/reset/P1_ROLLOUT.md §4). Opens a readable build and checks:
   - without ?sh=1: nothing is asked of spr/sh, no wrapper is installed, and the player's sheets are today's;
   - with ?sh=1: the index and her body's data load;
   - THE LOCK CHECK: her sample look (base, bob, blouse, trousers, apron, riding boots at the sample's own colours) on the female
     body, composed by the game's own composer (wdComposeRows, in the page), gives every installed cell its locked frame with 0 px
     different, on the walking sheet and on all five tool sheets. The cells and their locks come from reset/sheet.py's own lock
     table (`sheet.py installed`): her idle at rest and the blink (N: frame 3 = frame 0) in all four facings, with frames 1-2 her
     frame 0 held (the breath hasn't passed), walk col 0 (= idle), walk N W S E 1-8, run N W S E 1-8, slash N W S E 0-5 (S and N: the stand-ins of locked/slash_S_r1 and slash_N_r1);
   - THE CELL COUNTS: the plan draws exactly those cells (idle 4, walk 9, run 8 and slash 6 a facing, nothing else), and the
     index lists them on each of her six walking sheets and nothing on her 30 tool sheets;
   - THE COMPLETE-ROW RULE (src/sh1.js shNeed): a row (a clip in one facing) is the reset art only when every frame the game plays in
     it is installed; no row of any of the six sheets mixes the two styles (each played frame of a reset row differs from today's,
     each of any other row is today's, pixel for pixel; the run's unplayed col 0 is today's); with one frame taken from one layer's
     index (the hair's walk S 5) the walk S row is today's, whole, while idle S stays new; with the breath taken out of the index the
     idle S row is today's, whole (never new rest, today's breath, new blink), while walk S, which shares its col 0, stays new;
   - the whole-look fallback: a look with one layer that has no reset sheet (a hair with none, the first of the maker's list, so the check can't go stale) is today's, whole; the male body (it has no sheet
     of her bob, blouse or apron) wearing her costume is today's, whole;
   - shforce: that look with the missing layer left out (her frames without the hair);
   - recolouring: at the first picks the art draws as drawn (the lock check); another bodice colour changes only the bodice's
     keyed pixels, never the outline;
   - a second hair colour or a pattern keeps the look today's (the reset keys don't draw them yet);
   - the anchors: a reset frame's are the body's own (body_f.json), every other frame's today's; the HUD face is cut from the
     reset frame at the body's anchor; the sprite's fear face is not painted on a reset frame;
   - a friend: a female friend in her look gets the reset frames; a male one gets today's;
   - no page errors;
   - THE TOOLS PER FRAME (P1 B4, P1_ROLLOUT §4.4 item 4: her axe swing E and W, locked at round 4, and each tool lock installed after
     it). The cells and their locks come from sheet.py's lock folders (`sheet.py installed --tools`), for the tools whose per-frame
     sheets the index lists (a lock not installed yet is noted, not drawn):
     - THE TOOL LOCK CHECK: her look's tool sheet, composed by the game's composer, then drawn as the game draws a swing (toolOverlay
       back, the body, toolOverlay front, fistOverlay) at iron (the colours the art is drawn in), gives each of the composed locks
       (back part, body, front part, smear on its z) with 0 px different, and its body cells their body locks; at each tool's own
       first grade (TOOL_TIER: the axe and the pick iron, the hoe rust, the can tin) only its metal keys differ, each at that grade's
       colour;
     - THE RECOLOUR: at steel and at glass (each tool at its own level for it: the can's by its capacity) only the metal keys' pixels
       change, each to that grade's colour of its key; the haft's lit edge h, the wood, the outline and every other fixed colour the
       index lists (the hoe's clods, furrow and pale smear; the can's rose greys) never;
     - S AND N FALL BACK WHOLE: their rows are today's body, today's stamp and today's fists, pixel for pixel (the stamp path's own
       output), and so is every frame of every tool with no lock installed; the grip tables are today's;
     - NO ROW MIXES STYLES: every frame of E and W is drawn per frame (the drawn tool, no fists: the fists canvas is empty there);
       with one frame taken from the smear sheet's index (E 5) the whole E row is today's (body, stamp, fists), while W stays per frame;
     - THE TIP FEEDS hitFx: a swing facing E and W in the world, at its strike and the frame after (5 and 6), throws the chips from
       the drawn edge (body_f.json's tip, inside her cell), not today's reach into the next tile; the axe and the pick throw them, the
       hoe, whose drawn frames carry their own clods, trough and lip, throws none over them, while its S row (today's) throws today's;
     - THE HOE STILL TILLS: her drawn swing facing E at a free square of soil (the game's own doTill, at its own pace) tills it at the
       strike, and hitFx is fed the drawn tip and throws nothing over the drawn clods;
     - THE CAN'S WATER (the engine's stream, src/toolfx.js waterStream): on each pour frame (3-6) E and W, drawn as the game draws a
       watering (toolOverlay back and the water from the tip it returns, the body, toolOverlay front and the water, fistOverlay), the
       frame is its composed lock at the can's grade with the stream drawn once, last, from the lock's tip (the rose's mouth), as
       judge.py drew it for the critics; in the world (the game's own doWater at a sown square in front, facing E and W) the stream
       is drawn once a frame, after the front part, from the drawn tip to the square in front, the square is watered, and hitFx is
       never called for the can;
     - THE ROD'S SHAFT (the rod has no metal grade: its shaft goes by the rod's own level, S.rod, through toolfx.js ROD_COL, as today's
       drawRod): at each of the four rods (bamboo as drawn, ash, greenheart, Hollow-glass) every rod frame E and W is its composed lock
       with the shaft's two colours (the index's "shaft") at ROD_COL's pair for that rod, 0 px; only the shaft's pixels change, the
       grip's charcoal, the reel's greys and the outline never; her bob takes its own _rod sheet (her hair on her head through the
       drawn rows);
     - THE ROD IN PLAY: the game's own fishing (fishAct) at the pond's edge facing E and W: the power meter shows 1-3 by the power,
       the throw 4, 5, 6 from the release then the hold 7, a bite flicks 6/7, the fight 5/6; each a row drawn per frame, never frame 0,
       and the line and float leave the drawn tip (fishDraw is given her cell's origin + body_f.json's tip, every frame); the cast
       lands, the bite comes and the strike starts the fight;
     - the anchors of her per-frame rows are body_f.json's tools (every other tool row today's); a female friend in her look swings
       the drawn tool too (0 px); the maker's figure draws it with no fists;
     - THE AXE FACING S AND N (locked at rounds 4 and 5, drawn for a stump at one spot): their bite (the cut and the chips) is its own
       part, pl_tool_axe_bite_f: with it the 16 frames are their composed locks (0 px), without it they differ exactly by the bite
       sheet's pixels on S and N 5-6 and nowhere else; one frame taken from the bite sheet's index makes the whole S row today's;
       the game's own chop (a felled maple's stump, makeDebris, its act) walks her to the spot (facing S the stump's base 15 px
       under her feet on her column, facing N 16 px west of its centre line and 17 px north), faces her the way the row was drawn
       and plays it per frame; facing S the stump draws after her and her front part, bite and smear again after it on 5-6, facing
       N the stump first; the game's world canvas then holds judge.py's own stump view, 0 px, on every frame (stump_views.py, from
       the locks); hitFx throws no chips over the drawn bite (SH_OWNHIT) and throws them, from the drawn tip, at a stump the bite
       doesn't fit (another sprite: no bite, the same spot and draw-over) and with no stump; facing E today's walk-in and no bite;
       facing S her spot is inside the stump's collision circle, so walking off she moves on smoothly (never pushed) and walking
       into it she stays on the spot (never closer); with the flag off the chop stops her at today's spot;
   - HIM (tools/art2x/reset/him.py): a new game driven at once is the male body in his own costume (body_m.json's look), saved so; every
     frame his sheets draw (idle and walk in four facings, the run when it is drawn) through the game's composer is the drawn frame, 0 px
     (`him.py truth`); the five tools' swings in four facings are the drawn frames
     (`him.py swings`); on all six sheets every other row is today's, whole, no row mixes; another tee colour changes only the tee's
     keyed pixels; the anchors are body_m.json's; a male friend in his look gets his frames; no page errors;
   - THE DEFAULT LOOK (P1_ROLLOUT §5.6): in a new game's maker the male body opens in his sample costume; picking Female puts on her sample
     costume (no undo step), and the maker's figure draws her reset frames (idle S's four frames and walk S's nine, 0 px from their
     locks); back on Male, untouched, it is his costume again; Drive keeps her look in the look and the save and the world draws it;
     a look you changed is never swapped, nor is the wardrobe's of a game in play, nor a save on Continue; an index that comes in after
     the maker opened still puts
     her costume on; without ?sh=1 picking Female changes nothing and the figure is today's;
   - MEMORY: only the sheets with a frame to compose are fetched and decoded (her 6 walking sheets, and for each per-frame tool its 6
     sheets and its 3 per-frame sheets; none of her empty tool sheets); each is let go once no compose has read it for 3 s, while her
     look still draws (the tool from its kept copies) and its HUD face is read back from the installed sheet with nothing fetched or
     decoded; a look changed after that decodes them again from the kept files, with no download.
   Usage: node test_sh1.js <url of the build> [outdir]       PASS/FAIL/SKIP per check; exit code 1 on any FAIL.
   SH1_PART=<letters>: only those parts, each on a page of its own, so several short runs side by side make the whole test (none of them
   longer than a few minutes): a the flag off, the locks, the counts, the rows; e the fallback, the colours, the anchors, the friends; b the tools
   per frame against their locks, the metal; f the rows of the tools, the tip, the till; g the can's water, the rod, the swing's anchors; c the axe at
   its stump; h the male player; d the default look and memory. Without it all of them, one after the other.
   SH1_SHARE=<i>/<n>: of the male player's cuts and costumes only every n-th, from the i-th on: 1/4, 2/4, 3/4 and 4/4 together are all of them. */
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const zlib=require('zlib');
const url=(process.argv[2]||'http://localhost:8766/test2d_rel367.html').replace(/\?.*$/,''),OUT=process.argv[3]||null;if(OUT)fs.mkdirSync(OUT,{recursive:true});
const PART=process.env.SH1_PART||'',part=p=>!PART||PART.includes(p);
const SHARE=(process.env.SH1_SHARE||'1/1').split('/').map(Number),mine=(_,i)=>i%SHARE[1]===SHARE[0]-1;if(!(SHARE[0]>=1&&SHARE[0]<=SHARE[1]))throw new Error('SH1_SHARE=<i>/<n>');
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
// her riding boots are worn over her trousers since those frames passed: the shaft's pixels (`tallboot.py expect`: {lock: [[x, y, r, g, b], ..]}) are laid
// on each lock as it is read, so every lock check below also holds the boots' order and their shafts
const TALLB=JSON.parse(require('child_process').execFileSync('python3',['-I',path.join(__dirname,'reset','tallboot.py'),'expect'],{encoding:'utf8',maxBuffer:1<<26}));
const lockPng=f=>{const K=png(path.join(__dirname,'reset',f));for(const [x,y,r,g,b] of TALLB[f]||[])K.d.splice((y*K.w+x)*4,4,r,g,b,255);return K;};
const PNGS={},CELLS=INST.map(([row,col,name,lock,held])=>[name+(held?' (held)':'')+' r'+row+'c'+col,row,col,PNGS[lock]||(PNGS[lock]=lockPng(lock)),name]);
// her tool locks as installed (`sheet.py installed --tools`: [tool group, facing, row, col, body lock, composed lock, tip, smear z])
const INST_T=JSON.parse(require('child_process').execFileSync('python3',['-I',path.join(__dirname,'reset','sheet.py'),'installed','--tools','--body','f'],{encoding:'utf8',maxBuffer:1<<26}));
// the tools the index installs per frame (spr/sh/index.json: a whole back/front/smear set of hers); a lock sheet.py holds that the index
// doesn't list yet is noted (installed later), never drawn
const IDX=JSON.parse(fs.readFileSync(path.join(__dirname,'..','..','spr','sh','index.json'),'utf8')).pl||{};
const KINDS=[...new Set(INST_T.map(c=>c[0].slice(1)))].filter(k=>['back','front','smear'].every(p=>IDX[`pl_tool_${k}_${p}_f`])).sort();
// (the tools whose tip feeds hitFx: the can's starts the engine's water instead, the rod's its line, and main.js calls no hitFx for them)
const HITK=KINDS.filter(k=>k!=='can'&&k!=='rod');
// (the tools with a metal grade, TOOL_TIER: the rod has none, its shaft goes by the rod's own level)
const METALK=KINDS.filter(k=>k!=='rod');
const TLATE=[...new Set(INST_T.filter(c=>!KINDS.includes(c[0].slice(1))).map(c=>c[0].slice(1)+' '+c[1]))];
const TCELLS=INST_T.filter(c=>KINDS.includes(c[0].slice(1))).map(([t,f,row,col,body,comp,tip,z])=>{const K=lockPng(comp);return {t,f,row,col,tip,z,body:lockPng(body).d,comp:K.d,cw:K.w,ch:K.h};});   // (cw, ch: the lock's own cell, a tool kind's wider or taller one: sheet.py, index.json "cell")
// (the tools drawn facing S and N too: their thrust rows 12 and 14 are installed beside E's and W's)
const SNK=['axe','can'].filter(k=>KINDS.includes(k)),SNT=SNK.map(k=>'the '+k).join(' and ');
const TROWS={};for(const c of TCELLS)(TROWS[c.t]=TROWS[c.t]||[]).includes(c.row)||TROWS[c.t].push(c.row);
// (P1 B4 axe S and N) a kind's per-frame parts: back, front, smear and, where the index lists one, its bite (the axe's: drawn only on
// the stump it was painted for); her body's data (the axe's target, over and bite)
const TPARTS=k=>['back','front','smear'].concat(IDX[`pl_tool_${k}_bite_f`]?['bite']:[]),NPF=KINDS.reduce((n,k)=>n+TPARTS(k).length,0);
const BODY=JSON.parse(fs.readFileSync(path.join(__dirname,'..','..','spr','sh','pl','body_f.json'),'utf8'));
const BITEPNG=IDX.pl_tool_axe_bite_f?png(path.join(__dirname,'..','..','spr','sh','pl','pl_tool_axe_bite_f.png')):null;
// a composed axe S or N lock as drawn with no target: the bite sheet's pixels of that cell taken off (facing S the bite lay over the
// body, so the body shows there; facing N the body lay over the bite, so nothing does); every other cell its composed lock
const noBite=c=>{if(!BITEPNG||c.t!=='_axe'||!'SN'.includes(c.f))return c.comp;const o=c.comp.slice(),B=BITEPNG.d,BW=BITEPNG.w;
  for(let y=0;y<64;y++)for(let x=0;x<48;x++){const j=(((c.row-12)*64+y)*BW+c.col*48+x)*4,i=(y*48+x)*4;if(!B[j+3]||!o[i+3]||o[i]!==B[j]||o[i+1]!==B[j+1]||o[i+2]!==B[j+2])continue;
    for(let q=0;q<4;q++)o[i+q]=c.f==='S'?c.body[i+q]:0;}return o;};
// the tool's key colours (TOOL_PAL's letters, as drawn) and the colours that never recolour: the haft's lit edge, the outline and every
// fixed colour the index lists for her per-frame tool sheets (the hoe's clods c d, furrow u and smear p q)
const TKEY={D:'#54341c',M:'#7c522e',L:'#b07e4c',s:'#3c404c',b:'#5c6270',m:'#969caa',l:'#ccd2de',e:'#f4f8fc'},
  TFIX=[...new Set(['#cc9e62','#2e1a01',...Object.entries(IDX).filter(([n])=>/^pl_tool_[a-z]+_(back|front|smear)_f$/.test(n)).flatMap(([,e])=>e.fixed||[])])];
// a composed lock as the game shows it at a grade: each metal key's pixel at the grade's colour of its key (pal: key -> hex, as PALS
// gives it), every other pixel as drawn. The axe and the pick start at iron, which changes no key; the hoe has no iron grade
// (TOOL_TIER: rust, copper, steel, glass), so in the world its blade always shows its grade, as today's stamped hoe does
const TKEYOF=Object.fromEntries(Object.entries(TKEY).map(([k,h])=>[h,k]));
const atGrade=(d,pal)=>{const o=d.slice();for(let i=0;i<o.length;i+=4){if(!o[i+3])continue;const k=TKEYOF['#'+[o[i],o[i+1],o[i+2]].map(v=>v.toString(16).padStart(2,'0')).join('')];
  if(k&&pal[k]){const h=pal[k];o[i]=parseInt(h.slice(1,3),16);o[i+1]=parseInt(h.slice(3,5),16);o[i+2]=parseInt(h.slice(5,7),16);}}return o;};
// the rod's shaft: its two colours as drawn (the index's "shaft": the lit edge, the dark side) and toolfx.js ROD_COL (read here from the
// source): a composed rod lock as the game shows it for a rod level, the lit edge at that rod's light, the dark side at its dark
const ROD_COL=JSON.parse(/const ROD_COL=(\[.*?\]);/.exec(fs.readFileSync(path.join(__dirname,'..','..','src','toolfx.js'),'utf8'))[1]);
const SHAFT=(IDX.pl_tool_rod_front_f||{}).shaft||null;
const atRod=(d,lv)=>{const o=d.slice(),P=ROD_COL[lv-1];for(let i=0;i<o.length;i+=4){if(!o[i+3])continue;const j=SHAFT.indexOf(hx(o,i));if(j>=0)[o[i],o[i+1],o[i+2]]=P[j];}return o;};
// in the page: each kind's grade now (toolGrade), its first (TOOL_TIER) and its palette (TOOL_PAL with that grade's METAL over it), as hex
const PALS=ks=>`(()=>{const H=c=>'#'+c.map(v=>v.toString(16).padStart(2,'0')).join('');return Object.fromEntries(${JSON.stringify(ks)}.map(k=>{const g=toolGrade(k),p=Object.assign({},TOOL_PAL,METAL[g]||{});
  return [k,{g,first:TOOL_TIER[k]?TOOL_TIER[k][0]:'iron',pal:Object.fromEntries(Object.keys(p).map(x=>[x,H(p[x])]))}];}));})()`;
const truth=(row,col)=>{const c=CELLS.find(c=>c[1]===row&&c[2]===col);return c&&c[3].d;};
// today's clip table (spr/lpc/farmer.json): row -> [clip, facing]; and the cells her install should hold, a clip and facing at a time
const CLIPS=JSON.parse(fs.readFileSync(path.join(__dirname,'..','..','spr','lpc','farmer.json'),'utf8')).clips,ROWOF={};
for(const [c,F] of Object.entries(CLIPS))for(const [f,[r]] of Object.entries(F))ROWOF[r]=c+' '+f;
const WANT={};for(const r in ROWOF)WANT[ROWOF[r]]=0;for(const f of 'NWSE'){WANT['idle '+f]=4;WANT['walk '+f]=9;WANT['run '+f]=8;WANT['slash '+f]=6;}
async function page(b,q){const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  await ctx.addInitScript(()=>{window.WebSocket=function(){return {readyState:0,send(){},close(){},addEventListener(){},removeEventListener(){}};};});
  const pg=await ctx.newPage();const errs=[],reqs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));pg.on('request',r=>{const u=r.url();if(/spr\/sh\/|sh1/.test(u))reqs.push(u.replace(/^.*?:\d+\//,''));});
  await pg.goto(url+q,{timeout:120000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await pg.click('#begin');await W(800);await pg.evaluate(()=>document.getElementById('cGo').click());await W(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});await W(1500);
  return {ctx,pg,errs,reqs,ev:c=>pg.evaluate(c=>__game.ev(c),c)};}
// in the page: helpers to set a look, wait for its sheets, and read frames
const HELP=`window.__sh=window.__sh||{
  set(w,body){S.look.w=w;S.look.body=body;applyLook();},
  // a tool's level (its grade, toolGrade): the can's goes by its capacity (econ.js toolLv: S.waterMax 10, 20, 30, 40), the rod's is S.rod
  // (no metal grade: its shaft goes by it, through ROD_COL), every other by S.tools
  lv(k,n){if(k==='can')S.waterMax=[10,20,30,40][n-1];else if(k==='rod')S.rod=n;else{S.tools=Object.assign({},S.tools||{});S.tools[k]=n;}},
  async ready(want){for(let k=0;k<200;k++){await new Promise(r=>setTimeout(r,100));const im=IMG[SPR.farmer.src];if(im&&im.getContext&&WD.applied===wdSig(S.look.w)&&!wdNeed(S.look.w,WD_TOOLS).length&&!SH.pend&&(!want||SH.pl))return true;}return false;},
  frame(c,row,col){const d=c.getContext('2d').getImageData(col*48,row*64,48,64).data;return Array.from(d);},
  today(w,tool){return SH.base.wdSheets(w,[tool||''])[tool||''].c;},
  her(){return shSampleLook('f');}};1`;
// a swing frame drawn as the game draws it (src/main.js d.player: toolOverlay back, the body, toolOverlay front, fistOverlay), on a 96x96
// canvas with the cell at (24,16) so today's stamps' reach past the cell shows; base: today's own toolOverlay and fistOverlay (sh1's kept ones)
// (o: toolOverlay's options, {grade} to draw at a grade other than the tool's own)
const SWING=`((nm,d,f,base,o)=>{const c=document.createElement('canvas');c.width=96;c.height=96;const g=c.getContext('2d');const m=SPR[nm],cl=o&&o.clip,row=m.clips[cl||'thrust'][d][0],ox=24,oy=16;   // (o.clip: 'low' or 'tall', his axe's and pick's other swings)
   
    const TO=base?SH.base.toolOverlay:toolOverlay,FO=base?SH.base.fistOverlay:fistOverlay;const t1=TO(g,nm,d,f,ox,oy,'back',o);g.drawImage(IMG[m.src],f*48,row*64,48,64,ox,oy,48,64);
    const t2=TO(g,nm,d,f,ox,oy,'front',o);FO(g,nm,d,f,ox,oy,cl);const tip=t2||t1;return {px:Array.from(g.getImageData(0,0,96,96).data),tip:tip&&[tip[0]-ox,tip[1]-oy],at:!!shToolAt(nm,d,f,cl)};})`;
const cell96=(px,cw=48,ch=64)=>{const o=[],x0=24-((cw-48)>>1);for(let y=16;y<16+ch;y++)for(let x=x0;x<x0+cw;x++){const i=(y*96+x)*4;o.push(px[i],px[i+1],px[i+2],px[i+3]);}return o;};   // (cw, ch: a tool kind's own cell, the same columns more on each side, rows more at the bottom)
const out96=(px,cw=48,ch=64)=>{let n=0;const x0=24-((cw-48)>>1);for(let y=0;y<96;y++)for(let x=0;x<96;x++)if((x<x0||x>=x0+cw||y<16||y>=16+ch)&&px[(y*96+x)*4+3])n++;return n;};
const hx=(d,i)=>'#'+[d[i],d[i+1],d[i+2]].map(v=>v.toString(16).padStart(2,'0')).join('');
const cmp=(a,b)=>{let d=0;for(let i=0;i<a.length;i+=4){const ta=a[i+3]===0,tb=b[i+3]===0;if(ta&&tb)continue;if(ta!==tb||a[i]!==b[i]||a[i+1]!==b[i+1]||a[i+2]!==b[i+2]||a[i+3]!==b[i+3])d++;}return d;};
// ---- the default look (P1_ROLLOUT §5.6): a page at the title, ready for New game (held: a promise spr/sh/index.json waits for)
async function maker(b,q,held){const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  if(held)await ctx.route(/spr\/sh\/index\.json/,async r=>{await held;try{await r.continue();}catch(e){}});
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
  him(){return wdEnc(shSampleLook('m'));},
  st(){return {on:WDU.on,edit:WDU.edit,b:S.look.body,enc:wdEnc(S.look.w),hist:WDU.hist.length,undo:!!($('wdUndo')&&$('wdUndo').disabled)};},
  async fig(clip,dir){WDU.anim=WDU_ANIM.findIndex(a=>a[2]===clip&&!a[1]);WDU.dir=WDU_DIRS.indexOf(dir);WDU.pvKey='';const P=()=>SH.on?shPlan(S.look.w):null;
    for(let k=0;k<200;k++){await new Promise(r=>setTimeout(r,100));if(WDU.pvKey&&!SH.pend&&(!P()||shReady(P())))break;}
    WDU.pvKey='';for(let k=0;k<100&&!WDU.pvKey;k++)await new Promise(r=>setTimeout(r,50));   // (composed once more, with everything in)
    return {row:WDU.pvRow,px:Array.from(WDU.pvc.getContext('2d').getImageData(0,0,48*9,64).data)};},
  // the figure working a tool, facing dir: each frame drawn as wardui378's wduPreview draws it (inside it: SH.pv), its shadow left out
  async figT(tool,dir,n){WDU.anim=WDU_ANIM.findIndex(a=>a[1]===tool&&a[2]==='thrust');WDU.dir=WDU_DIRS.indexOf(dir);WDU.pvKey='';const P=()=>SH.on?shPlan(S.look.w):null;
    for(let k=0;k<200;k++){await new Promise(r=>setTimeout(r,100));if(WDU.pvKey&&!SH.pend&&(!P()||shReady(P())))break;}
    WDU.pvKey='';for(let k=0;k<100&&!WDU.pvKey;k++)await new Promise(r=>setTimeout(r,50));
    const nm='farmer'+tool,m=SPR[nm],out=[];SH.pv=true;try{for(let fr=0;fr<n;fr++){const c=document.createElement('canvas');c.width=48;c.height=64;const g=c.getContext('2d');
      toolOverlay(g,nm,dir,fr,0,0,'back');g.drawImage(WDU.pvc,fr*48,0,48,64,0,0,48,64);toolOverlay(g,nm,dir,fr,0,0,'front');const T=m.tool&&m.tool[dir]&&m.tool[dir][fr];if(T&&!T[4])g.drawImage(WDU.pvf,fr*48,0,48,64,0,0,48,64);
      out.push(Array.from(g.getImageData(0,0,48,64).data));}}finally{SH.pv=false;}return {row:WDU.pvRow,pvc:SH.pvc&&[SH.pvc.t,SH.pvc.row],o:out};}};1`;
// her steps on open ground: a key held for so many ticks (let go on frame `rel`, or a round wall `wall` m ahead; hz: finer ticks), every tick's frame and ground
const GAIT=(key,shift,ticks,rel,wall,hz=60)=>`(()=>{const free=(x,z)=>{const p={x,z};collide(p,.4);return Math.abs(p.x-x)+Math.abs(p.z-z)<1e-6;};   // (the game's own collide)
  const dx={KeyD:1,KeyA:-1}['${key}']|0,dz={KeyS:1,KeyW:-1}['${key}']|0,run=${shift?1:0},far=${ticks}/${hz}*5+1;let at=window.__gaitAt&&window.__gaitAt['${key}'+run]||null;
  for(let r=3;r<34&&!at;r+=.5)for(let a=0;a<6.28&&!at;a+=.15){const x=Math.cos(a)*r,z=Math.sin(a)*r-4;let k=0;while(k<=far&&free(x+dx*k,z+dz*k)&&(typeof inCorn!=='function'||!inCorn(x+dx*k,z+dz*k)))k+=.2;if(k>far)at=[x,z];}
  if(!at)return null;(window.__gaitAt=window.__gaitAt||{})['${key}'+run]=at;const K=Object.assign({},keys);for(const k in keys)keys[k]=false;S.energy=100;P.anim=null;P.walkTo=null;P.x=at[0];P.z=at[1];for(let i=0;i<20;i++)update(1/60);P.x=at[0];P.z=at[1];
  const c=${wall||0}?{x:at[0]+dx*${wall||0},z:at[1]+dz*${wall||0},r:.3}:null;if(c)circles.push(c);const log=[],one=()=>{const x=P.x,z=P.z;update(1/${hz});const clip=P.clip==='walk'?(P.spd>3.6?'run':'walk'):P.clip;
    return {clip,f:clip==='idle'?0:frameOf('farmer',clip,P.t),px:Math.max(Math.abs(P.x-x),Math.abs(P.z-z))*PPM};};
  keys['${key}']=true;if(run)keys.ShiftLeft=true;let stop=null,still=0,end=null;const n0=${rel||0}?26:1e9;for(let i=0;i<${ticks};i++){const e=end=one();if(e.clip!=='idle')log.push(e);still=e.px<.02&&e.clip==='idle'?still+1:0;if(i>=n0&&e.f===${rel||0})break;}
  if(${rel||0}){for(const k in keys)keys[k]=false;let last=end.f,t=0,e=end;const shut=()=>typeof SH.step==='object'&&SH.step.close>0;while(t<40){e=one();t++;if(e.clip==='idle')break;if(!shut())last=e.f;}stop={last,ticks:t,idle:e.clip==='idle'};}
  for(const k in keys)keys[k]=false;Object.assign(keys,K);if(c)circles.splice(circles.indexOf(c),1);const g=Math.hypot(P.x-at[0],P.z-at[1]);
  return {step:!!SH.step,log,stop,still,end,gone:g,v:log.slice(5,-5).reduce((a,e)=>a+e.px,0)/PPM/(Math.max(1,log.length-10)/${hz}),table:typeof SH_GAIT==='object'&&SH.pl?SH_GAIT[SH.pl.bd]:null};})()`;
const cut=(px,col)=>{const o=[];for(let y=0;y<64;y++)for(let x=0;x<48;x++){const i=(y*432+col*48+x)*4;o.push(px[i],px[i+1],px[i+2],px[i+3]);}return o;};
(async()=>{const b=await chromium.launch();
  const ROWS=`((w,tools)=>{const res={};for(const t of tools){const T=__sh.today(w,t),I=IMG[SPR['farmer'+t].src],o=res[t||'walk']={newRows:[],todayRows:[],mixed:[],unplayed:0};
      const fr=(c,row,col)=>c.getContext('2d').getImageData(col*48,row*64,48,64).data;
      for(let row=0;row<29;row++){const own=SH.pl&&shOwnIn(SH.pl,t,row),need=shNeed(own?12+row%4:row),extra=own&&(row<12||row>=16);let cov=0,diff=0,n=0;
        for(let col=0;col<9;col++){const a=fr(I,row,col),b=fr(T,row,col);let d=false;for(let i=0;i<a.length;i++)if(a[i]!==b[i]){d=true;break;}
          if(!(need>>col&1)){if(extra?a.some(v=>v):d)o.unplayed++;continue;}n++;if(SH.pl&&shCov(SH.pl,t,row,col))cov++;if(d)diff++;}
        if(cov===n&&diff===n)o.newRows.push(row);else if(cov===0&&diff===0)o.todayRows.push(row);else o.mixed.push([row,cov,diff,n]);}}return res;})`;
  // ---- flag off
  if(part('a')){const A=await page(b,'');const r=await A.ev(`({on:SH.on,wrapped:!!(SH.base.wdLayers||SH.base.toolOverlay||SH.base.fistOverlay||SH.base.startAnim||SH.base.collide),idx:SH.idx,spr:Object.keys(SH.spr).length})`);
    ok('flag off: the module does nothing (no wrapper, no index)',r.on===false&&!r.wrapped&&!r.idx&&r.spr===0,r);
    await A.ev(HELP);await A.ev(`__sh.set(__sh.her()||{v:1,it:{hair:'bob',top:'blouse',bottom:'trousers',outer:'apron',shoes:'ridingboots'},pat:{},c:{}},'f');1`);await A.ev('__sh.ready()');await W(800);
    // the chop at a stump from the north with the flag off: today's walk-in (0.34 m outside the stump's circle), facing S
    const c=await A.ev(`(async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));const openAt=(x,z)=>!circles.some(c=>Math.hypot(c.x-x,c.z-z)<2)&&!rects.some(q=>x>q.x0-2&&x<q.x1+2&&z>q.z0-2&&z<q.z1+2)&&!OBJ.some(o=>!o.hide&&o.kind!=='deco'&&o.kind!=='flat'&&Math.hypot(o.x-x,o.z-z)<2.2)&&!tileAt(Math.floor(x-FIELD.x0),Math.floor(z-FIELD.z0));
      let at=null;for(let r=4;r<40&&!at;r+=.5)for(let a=0;a<6.28&&!at;a+=.2){const x=Math.round(Math.cos(a)*r*4)/4,z=Math.round((-4+Math.sin(a)*r)*4)/4;if(openAt(x,z))at=[x,z];}if(!at)return null;
      const o=makeDebris('stump_of_maple_orange',at[0],at[1]),it=interact[interact.length-1];__game.tp(at[0],at[1]-1.1);await sl(700);faceTo(o.x,o.z);S.energy=100;it.act();
      for(let k=0;k<80&&!P.anim;k++)await sl(20);const r={dir:P.dir,colD:+Math.hypot(P.x-o.col.x,P.z-o.col.z).toFixed(3),want:o.col.r+.34,px:Math.round(o.z*PPM)-Math.round(P.z*PPM)};for(let k=0;k<60&&P.anim;k++)await sl(20);
      o.hide=true;const k=circles.indexOf(o.col);if(k>=0)circles.splice(k,1);return r;})()`);
    ok('flag off: the chop at a stump from the north stops her where today\'s game does (0.34 m outside its circle, game.js), facing S',!!c&&c.dir==='S'&&Math.abs(c.colD-c.want)<.05,c);
    const g=await A.ev(GAIT('KeyD',0,60));ok('flag off: today\'s pace (3 a second) and today\'s clock for the steps',!!g&&!g.step&&Math.abs(g.gone-3)<.12&&g.log.length>4&&new Set(g.log.map(e=>e.clip)).size===1,g&&{step:g.step,gone:g.gone});
    ok('flag off: nothing asked of spr/sh, even for her look',A.reqs.length===0,A.reqs);ok('flag off: no page errors',A.errs.length===0,A.errs);await A.ctx.close();}
  // ---- flag on
  if([...'aebfgc'].some(part)){const A=await page(b,'?sh=1');await A.ev(HELP);
  let r=await A.ev(`(async()=>{for(let k=0;k<100&&!SH.idx;k++)await new Promise(r=>setTimeout(r,100));return {on:SH.on,idx:SH.idx,n:Object.keys(SH.spr).length,body:Object.keys(SH.body),look:shSampleLook('f')};})()`);
  ok('flag on: the index and body_f load',r.on&&r.idx&&r.n>0&&r.body.includes('f')&&!!r.look,{n:r.n,body:r.body,look:r.look&&r.look.it});
  await A.ev(`__sh.set(__sh.her(),'f');1`);const rd=await A.ev('__sh.ready(true)');
  r=await A.ev(`({pl:!!SH.pl,bd:SH.pl&&SH.pl.bd,layers:wdLayers(S.look.w,'').map(l=>l.name)})`);ok('her look on the female body takes the reset path',rd&&r.pl&&r.bd==='f',r);
  if(part('a')){
  // HER FEET HOLD THE GROUND (SH_GAIT; feet_track.py measures the drawn foot, HOLD is the px it goes a frame while it stands): the ground each drawn
  // frame carries in the running game, the first frame out of standing, a turn, a wall, and letting go on every frame
  for(const bd of ['f','m']){const HOLD={walk:{E:4,W:4,S:2,N:2},run:{E:4,W:4,S:3,N:3}},who=bd==='f'?'her':'his',they=bd==='f'?'she':'he';
    if(bd==='m'){if(!await A.ev(`!!shSampleLook('m')`)){console.log('  (his sheets are not installed: his steps are not measured)');break;}
      await A.ev(`__sh.set(shSampleLook('m'),'m');1`);ok('his look takes the reset path for the steps',await A.ev('__sh.ready(true)')&&await A.ev(`!!SH.pl&&SH.pl.bd==='m'`),{});}
    const KEY={E:'KeyD',W:'KeyA',S:'KeyS',N:'KeyW'},out={},bad=[];
    for(const c of ['walk','run'])for(const d of 'EWSN'){const g=await A.ev(GAIT(KEY[d],c==='run',600,0,0,240));if(!g){bad.push(c+d+' no open ground');continue;}
      const L=g.log.filter(e=>e.clip===c),runs=[];L.forEach(e=>{const q=runs[runs.length-1];if(q&&q.f===e.f)q.px+=e.px;else runs.push({f:e.f,px:e.px});});const mid=runs.slice(1,-1),m4=[0,1,2,3].map(k=>{const q=mid.filter(e=>(e.f-1)%4===k);return q.reduce((a,e)=>a+e.px,0)/q.length;});
      const T=g.table[c],slip=Math.max(...[0,1].map(k=>Math.abs(m4[k]-HOLD[c][d])));out[c+d]={pace:+(g.v).toFixed(2),px:m4.map(v=>+v.toFixed(1)),first:runs[0].f,slip:+slip.toFixed(1)};
      if(Math.abs(g.v-T.pace)>.05||m4.some((v,k)=>Math.abs(v-T.px[d][k])>.6)||!T.pass.includes(runs[0].f)||slip>=('EW'.includes(d)?1:1.6)||mid.some((e,i)=>i&&e.f!==mid[i-1].f%8+1))bad.push(c+d);}
    console.log('  '+who+' feet and the ground, px a drawn frame: '+JSON.stringify(out));
    ok(who+' feet hold the ground in all four facings: the frames come by the distance, in order, from a passing frame; facing E and W the planted foot stays within 1 px a frame of its ground, walk and run (S and N: within 1.6)',bad.length===0&&Object.keys(out).length===8,{bad,out});
    const stops=[];for(const c of ['walk','run'])for(let k=1;k<=8;k++){const g=await A.ev(GAIT('KeyD',c==='run',90,k));stops.push(g&&g.stop?{c,k,last:g.stop.last,ticks:g.stop.ticks,idle:g.stop.idle,end:g.table[c].end.includes(g.stop.last)}:{c,k});}
    ok('letting go on any frame: '+they+' finishes the step to a frame with both feet down or the passing one, closes them and stands (a quarter of a second at the most)',stops.every(q=>q.idle&&q.end&&q.ticks<=15),stops.filter(q=>!(q.idle&&q.end&&q.ticks<=15)));
    const w=await A.ev(GAIT('KeyD',0,150,0,1.2));ok('against a wall '+they+' stands and never walks on the spot',!!w&&w.log.length>5&&w.end.clip==='idle'&&w.still>30,w&&{end:w.end,still:w.still});
    {const g=await A.ev(`(()=>{const q=SH.pl.per[''],k=q[3];q[3]=0;try{return ${GAIT('KeyD',0,600,0,0,240)};}finally{q[3]=k;}})()`),n=g&&g.log.filter((e,i)=>i&&e.f!==g.log[i-1].f).length,px=g&&g.log.reduce((a,e)=>a+e.px,0)/n;
      ok('a row the plan leaves to today\'s sheets goes by the distance at today\'s rate (5.6 px a frame)',!!g&&Math.abs(px-96/17)<.5,{px});}
    await A.ev(`__sh.set(__sh.her(),'f');1`);await A.ev('__sh.ready(true)');}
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
      const HER=k=>/^pl_(base|bottom_trousers|hair_bob|outer_apron|shoes_ridingboots|top_blouse)_/.test(k);   // (her costume's own sheets: garments, hair and hats list their own rows)
      const walk=Object.keys(SH.spr).filter(k=>HER(k)&&/_f$/.test(k)&&!/_(hoe|can|pick|axe|rod)_f$/.test(k)&&!/^pl_tool_/.test(k)),tsh=Object.keys(SH.spr).filter(k=>HER(k)&&/_(hoe|can|pick|axe|rod)_f$/.test(k));
      const pft=Object.keys(SH.spr).filter(k=>/^pl_tool_.*_f$/.test(k));   // (hers: the index lists his too, pl_tool_*_m, which part h measures)
      return {rows,tools,walk:walk.map(k=>[k,JSON.stringify(SH.spr[k].frames)]),tsh:tsh.length,tdraw:tsh.filter(k=>Object.values(SH.spr[k].frames).some(m=>m)).map(k=>k+' '+JSON.stringify(SH.spr[k].frames)),
        pft:pft.map(k=>k+' '+JSON.stringify(SH.spr[k].frames)+' '+SH.spr[k].kind+'/'+SH.spr[k].part+(SH.spr[k].z?' z':''))};})()`);
  {const got={},inst={},mask={};for(const k in WANT)got[k]=inst[k]=0;
    for(const [row,m] of Object.entries(r.rows)){let c=0;for(let x=m;x;x>>=1)c+=x&1;got[ROWOF[row]]+=c;if(m)mask[row]=m;}
    for(const [row] of INST)inst[ROWOF[row]]++;const im={};for(const [row,col] of INST)im[row]=(im[row]|0)|1<<col;
    const same=JSON.stringify(Object.keys(WANT).map(k=>[k,got[k],inst[k],WANT[k]]).filter(([,a,b,c])=>a!==c||b!==c));
    console.log('  cells per clip and facing: '+Object.entries(got).filter(([,n])=>n).map(([k,n])=>k+' '+n).join(', ')+'; every other clip 0');
    const rowsOK=KINDS.every(k=>JSON.stringify(TROWS['_'+k].slice().sort())===(SNK.includes(k)?'[12,13,14,15]':'[13,15]'));
    ok(`CELL COUNTS: her plan draws ${Object.values(got).reduce((a,b)=>a+b,0)} cells on the walking sheet, the install's ${INST.length} (idle 4, walk 9, run 8, slash 6 a facing; thrust, hurt, spellcast and sit 0); on the tools' own rows only her per-frame tools' E and W, and S and N of ${SNT} (${KINDS.join(', ')}: 8 a row, ${TCELLS.length} in sheet.py's tool install)`,
      same==='[]'&&INST.length===108&&JSON.stringify(r.tools)===JSON.stringify(Object.fromEntries(['_hoe','_can','_pick','_axe','_rod'].map(t=>[t,TCELLS.filter(c=>c.t===t).length])))&&TCELLS.length===16*(KINDS.length+SNK.length)&&rowsOK,{mismatch:same,tools:r.tools,rows:TROWS});
    const wm=JSON.stringify(Object.fromEntries(Object.entries(im).map(([k,v])=>[k,v]).sort((a,b)=>a[0]-b[0])));
    const LAYS=['pl_base','pl_bottom_trousers','pl_hair_bob','pl_outer_apron','pl_shoes_ridingboots','pl_top_blouse'],TJ=k=>JSON.stringify(Object.fromEntries(TROWS['_'+k].slice().sort((a,b)=>a-b).map(r=>[r,255])));
    const AXE=KINDS.flatMap(k=>LAYS.map(n=>`${n}_${k}_f ${TJ(k)}`)).sort().join();
    ok(`CELL COUNTS: the index lists exactly her installed cells on each of her 6 walking sheets; of her 30 tool sheets only her ${6*KINDS.length} sheets of ${KINDS.join(' and ')} list anything (E and W, S and N of ${SNT} too, frames 0-7), and her ${NPF} per-frame tool sheets (back, front, smear; the axe's bite) list the same`,
      r.walk.length===6&&r.walk.every(([,f])=>JSON.stringify(Object.fromEntries(Object.entries(JSON.parse(f)).filter(([,v])=>v).sort((a,b)=>a[0]-b[0])))===wm)&&r.tsh===30&&r.tdraw.sort().join()===AXE&&
      r.pft.sort().join()===KINDS.flatMap(k=>TPARTS(k).map(p=>`pl_tool_${k}_${p}_f ${TJ(k)} ${k}/${p}`+(p==='smear'||p==='bite'?' z':''))).sort().join()&&NPF===3*KINDS.length+1,
      {walk:r.walk.map(([k,f])=>k+' '+f).slice(0,2),toolSheets:r.tsh,toolSheetsDrawing:r.tdraw,perFrame:r.pft});}
  // THE COMPLETE-ROW RULE: shNeed is the clip table's frames a row, the run's col 0 left out
  r=await A.ev(`Array.from({length:29},(_,r)=>shNeed(r))`);
  {const want=Array.from({length:29},(_,row)=>{const [c]=ROWOF[row].split(' ');const n=CLIPS[c][ROWOF[row].split(' ')[1]][1];return ((1<<n)-1)&~(c==='run'?1:0);});
    ok('complete-row rule: a row\'s frames are the clip table\'s (walk 9, run 1-8, idle 4, thrust 8, slash 6, hurt 6, spellcast 7, sit 4)',JSON.stringify(r)===JSON.stringify(want),{got:r,want});}
  // (ROWS, above) no row of any of the six sheets mixes the two styles: a row's played frames are all reset frames (each differing from today's) or all
  // today's (each pixel for pixel); the frames no clip plays (the run's col 0, a row's cols past its clip) are today's
  r=await A.ev(`${ROWS}(S.look.w,['','_hoe','_can','_pick','_axe','_rod'])`);
  {const NEW=[0,1,2,3,4,5,6,7,8,9,10,11,16,17,18,19];
    const good=Object.entries(r).every(([k,o])=>{const N=[...NEW,...(TROWS[k]||[])].sort((a,b)=>a-b);return JSON.stringify(o.newRows)===JSON.stringify(N)&&o.mixed.length===0&&o.unplayed===0&&o.todayRows.length===29-N.length;});
    ok('NO MIXED ROW: on all six sheets every row is her reset art in every played frame (walk, run, idle, slash N W S E; the thrust E and W on the sheets of her per-frame tools) or today\'s in every frame (the thrust elsewhere and their S and N, hurt, spellcast, sit); the run\'s unplayed col 0 is today\'s',
      good,Object.fromEntries(Object.entries(r).map(([k,o])=>[k,{newRows:o.newRows.map(x=>ROWOF[x]).join(','),today:o.todayRows.length,mixed:o.mixed,unplayed:o.unplayed}])));}
  // an incomplete row is today's, whole: (a) one frame taken from one layer's index (the hair's walk S frame 5); (b) the idle's breath taken
  // out of the base's index (idle S as rest and blink only): never new rest, today's breath, new blink. Then the index put back
  const CUT=(sheet,row,keep)=>`(async()=>{const s=SH.spr['${sheet}'],was=s.frames[${row}];s.frames[${row}]=was&${keep};SH.plans.clear();WD.sheets.clear();applyLook();await __sh.ready(true);
      const o=${ROWS}(S.look.w,['']).walk,res={newRows:o.newRows,mixed:o.mixed,cov:[0,1,2,3,4,5,6,7,8].filter(c=>shCov(SH.pl,'',${row},c)),anc:JSON.stringify(wdAnchor('',${row},0))===JSON.stringify(SH.base.wdAnchor('',${row},0))};
      s.frames[${row}]=was;SH.plans.clear();WD.sheets.clear();applyLook();await __sh.ready(true);return res;})()`;
  {const a=await A.ev(CUT('pl_hair_bob_f',2,511&~(1<<5))),b2=await A.ev(CUT('pl_base_f',10,1|8));
    const back=await A.ev(`${ROWS}(S.look.w,['']).walk`);
    ok('complete-row rule: the hair\'s index without walk S frame 5 makes walk S today\'s, whole (all 9 frames, its anchors too), and only it: idle S stays new',
      !a.newRows.includes(2)&&a.newRows.includes(10)&&a.newRows.length===15&&a.mixed.length===0&&a.cov.length===0&&a.anc,a);
    ok('complete-row rule: the base\'s index with idle S as rest and blink only makes idle S today\'s, whole (never new rest, today\'s breath, new blink); walk S, which shares its col 0, stays new',
      !b2.newRows.includes(10)&&b2.newRows.includes(2)&&b2.newRows.length===15&&b2.mixed.length===0&&b2.cov.length===0&&b2.anc,b2);
    ok('complete-row rule: with the index put back her rows are new again',back.newRows.length===16&&back.mixed.length===0,{newRows:back.newRows});}
  }   // (part a)
  if(part('e')){
  // the whole-look fallback
  r=await A.ev(`(async()=>{const out={};const whole=(w,bd)=>{const T=__sh.today(w,''),I=IMG[SPR.farmer.src];const a=T.getContext('2d').getImageData(0,0,432,1856).data,b=I.getContext('2d').getImageData(0,0,432,1856).data;let d=0;for(let i=0;i<a.length;i++)if(a[i]!==b[i])d++;return d;};
    let w=__sh.her();out.oldhair=LOOK_OPTS.style.map(x=>x[0]).find(id=>id!=='bald'&&!SH.spr['pl_hair_'+id+'_f'])||null;if(out.oldhair){w.it.hair=out.oldhair;__sh.set(w,'f');await __sh.ready();out.longhair={plan:!!shPlan(w),pl:!!SH.pl,diff:whole(w,'f')};}
    w=__sh.her();__sh.set(w,'m');await __sh.ready();out.male={plan:!!shPlan(S.look.w),pl:!!SH.pl,diff:whole(S.look.w,'m')};
    w=__sh.her();w.it.dye='tips';__sh.set(w,'f');await __sh.ready();out.dye={plan:!!shPlan(w),diff:whole(w,'f')};
    w=__sh.her();w.pat={top:'plaid'};__sh.set(w,'f');await __sh.ready();out.pattern={plan:!!shPlan(w),diff:whole(w,'f')};return out;})()`);
  ok('whole-look fallback: one layer with no reset sheet (a hair today\'s sheets still draw, the first of the maker\'s list) draws today\'s sheet, whole',!r.oldhair||(!r.longhair.plan&&!r.longhair.pl&&r.longhair.diff===0),r.oldhair?Object.assign({hair:r.oldhair},r.longhair):{skipped:'every hair has a reset sheet'});
  ok('whole-look fallback: the male body (no sheet of her costume) in her costume draws today\'s, whole',!r.male.plan&&!r.male.pl&&r.male.diff===0,r.male);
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
  {const F=await page(b,'?sh=1&shforce=1');await F.ev(HELP);await F.ev(`(async()=>{for(let k=0;k<100&&!SH.idx;k++)await new Promise(r=>setTimeout(r,100));const w=shSampleLook('f');w.it.hair=LOOK_OPTS.style.map(x=>x[0]).find(id=>id!=='bald'&&!SH.spr['pl_hair_'+id+'_f'])||'wavy';__sh.set(w,'f');})()`);
    const ok2=await F.ev('__sh.ready(true)');const fr=await F.ev(`__sh.frame(IMG[SPR.farmer.src],10,0)`);
    const hair=await F.ev(`(async()=>{await hdNeed([SH.spr.pl_hair_bob_f.src]);const im=HD.img[SH.spr.pl_hair_bob_f.src];const c=document.createElement('canvas');c.width=48;c.height=64;c.getContext('2d').drawImage(im,0,10*64,48,64,0,0,48,64);return Array.from(c.getContext('2d').getImageData(0,0,48,64).data);})()`);
    // (outside her hair the lock's pixels; under it her bald head, neck and shoulders whole: no pixel lost inside her head's row span)
    const tr=truth(10,0).slice(),f2=fr.slice();let under=0,holes=0;for(let i=0;i<hair.length;i+=4)if(hair[i+3]){if(fr[i+3])under++;tr[i]=tr[i+1]=tr[i+2]=tr[i+3]=0;f2[i]=f2[i+1]=f2[i+2]=f2[i+3]=0;}
    for(let y=16;y<38;y++){const xs=[];for(let x=0;x<48;x++)if(fr[(y*48+x)*4+3])xs.push(x);if(xs.length&&y<34)holes+=xs[xs.length-1]-xs[0]+1-xs.length;}
    ok('shforce: a look with a layer missing draws the reset frames without it (her idle S without the hair: the lock\'s pixels outside it, 0 px; her bald head whole under it)',ok2&&cmp(f2,tr)===0&&under>100&&holes===0,{ready:ok2,diff:cmp(f2,tr),under,holes});
    ok('shforce: no page errors',F.errs.length===0,F.errs);await F.ctx.close();}
  // the anchors, the HUD face, the sprite's fear face
  await A.ev(`(()=>{const w=__sh.her();__sh.set(w,'f');})()`);await A.ev('__sh.ready(true)');await W(1200);
  r=await A.ev(`(()=>{const B=SH.body.f.anc,J=JSON.stringify,mine=[[10,0],[10,1],[3,4],[6,2],[5,8],[9,3],[17,2],[19,5],[18,2],[16,1]],today=[[27,1],[20,0],[14,3]];
      return {mine:mine.map(([r,c])=>[r,c,J(wdAnchor('',r,c))===J(B[r][c])]),held:J(B[10][1])===J(B[10][0])&&J(B[10][2])===J(B[10][0]),today:today.map(([r,c])=>[r,c,J(wdAnchor('',r,c))===J(SH.base.wdAnchor('',r,c))&&!(B[r]&&B[r][c])])};})()`);
  ok('anchors: a reset frame\'s are body_f\'s (idle, the held breath as frame 0\'s, walk, run, slash N W S E), every other frame\'s today\'s (sit, hurt, the thrust)',
    r.mine.every(x=>x[2])&&r.held&&r.today.every(x=>x[2]),r);
  // the act rows' hand (sh1.js SH_ACT): where the row is her own drawing and its table is typed (facing S and N), the seed handful's point is
  // her own fist, its box lying on her hand in the locked frame; facing E and W (no table) the game keeps today's points
  r=await A.ev(`(()=>{const d0=P.dir,o={};for(const d of 'NSEW'){P.dir=d;o[d]=[0,1,2,3,4,5].map(f=>SH.actBox(f));}P.dir=d0;return {o,act:SH.act.f};})()`);
  {const J=JSON.stringify,skin=new Set(['252,196,156','222,126,110','133,56,58','254,220,167']),bad=[];
    for(const [row,d] of [[16,'N'],[18,'S']])for(let f=0;f<6;f++){const b=r.act[row][f],L=CELLS.find(c=>c[1]===row&&c[2]===f);let n=0;
      if(L){const px=L[3].d;for(let y=b[1];y<=b[3];y++)for(let x=b[0];x<=b[2];x++){const i=(y*48+x)*4;if(px[i+3]&&skin.has(px[i]+','+px[i+1]+','+px[i+2]))n++;}}
      if(!L||n<3||J(r.o[d][f])!==J(b))bad.push([d,f,n,r.o[d][f]]);}
    ok('THE ACT HAND: facing S and N the seed\'s hand point is her own fist in all six frames (SH.act: each box on 3 or more skin pixels of its locked frame); facing E and W, no table typed, today\'s points',
      bad.length===0&&r.o.E.every(x=>x===null)&&r.o.W.every(x=>x===null),{bad,E:r.o.E,W:r.o.W});}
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
  }   // (part e)
  // ---- THE TOOLS PER FRAME (P1 B4): her swings E and W drawn per frame from her locks (each tool the index installs); S and N today's
  if(TLATE.length)console.log('  note: locked in sheet.py, not installed in spr/sh yet: '+TLATE.join(', '));
  await A.ev(`(()=>{const w=__sh.her();__sh.set(w,'f');for(const k of ${JSON.stringify(KINDS)})__sh.lv(k,1);return 1;})()`);await A.ev('__sh.ready(true)');
  const TC=JSON.stringify(TCELLS.map(c=>['farmer'+c.t,c.f,c.col]));
  if(part('b')){
  {// THE TOOL LOCK CHECK: the game's composer (each tool's own sheet) and its swing drawing, against the composed locks: at iron (the
   // colours the art is drawn in) as drawn, and at each tool's own first grade (the axe and the pick iron; the hoe rust; the can tin) with
   // the metal keys at that grade's colours and every other pixel as drawn
    // (the axe S and N: their bite forced on, as on the chop at its stump; THE BITE below draws them without it)
    const res=await A.ev(`(()=>{const o=[],iron=[];for(const [nm,d,f] of ${TC}){o.push(${SWING}(nm,d,f,false,{bite:true}));iron.push(${SWING}(nm,d,f,false,{grade:'iron',bite:true}).px);}return {G:${PALS(KINDS)},o,iron,tc:[...SH.tc.keys()].filter(k=>/_f\\.png$/.test(k)).length,tm:[...SH.tc.keys()].filter(k=>/_m\\.png$/.test(k)).length};})()`);
    const body=await A.ev(`${JSON.stringify(TCELLS.map(c=>['farmer'+c.t,c.row,c.col]))}.map(([nm,r,c])=>__sh.frame(IMG[SPR[nm].src],r,c))`);
    let worst=0,wi=0,wb=0,out=0,tips=0,at=0;const bad=[];
    TCELLS.forEach((c,i)=>{const R=res.o[i],G=res.G[c.t.slice(1)],d=cmp(cell96(R.px,c.cw,c.ch),atGrade(c.comp,G.pal)),di=cmp(cell96(res.iron[i],c.cw,c.ch),c.comp),db=cmp(body[i],c.body),o=out96(R.px,c.cw,c.ch)+out96(res.iron[i],c.cw,c.ch),tp=JSON.stringify(R.tip)===JSON.stringify(c.tip);
      worst=Math.max(worst,d);wi=Math.max(wi,di);wb=Math.max(wb,db);out+=o;tips+=tp;at+=R.at;if(d||di||db||o||!tp||!R.at)bad.push(`${c.t} ${c.f}${c.col}: ${d} px at ${G.g}, ${di} at iron, body ${db}, ${o} outside, tip ${JSON.stringify(R.tip)} (${JSON.stringify(c.tip)})`);});
    const gs=KINDS.map(k=>k+' '+res.G[k].g).join(', ');
    ok(`TOOL LOCK: her ${KINDS.join(' and ')} swing E and W (and S and N of ${SNT}, the axe with its bite) through the game's composer and its swing drawing (toolOverlay back, the body, toolOverlay front, fistOverlay) gives each of the ${TCELLS.length} composed locks (back part, body, front part, smear on its z) with 0 px different, at iron as drawn and at each tool's first grade (${gs}) with only its metal keys at that grade; each tool sheet's body cells their body locks; nothing drawn outside her cell`,
      KINDS.every(k=>res.G[k].g===res.G[k].first)&&KINDS.includes('axe')&&TCELLS.length===16*(KINDS.length+SNK.length)&&worst===0&&wi===0&&wb===0&&out===0&&bad.length===0,{grade:gs,worst,iron:wi,body:wb,outside:out,bad:bad.slice(0,6)});
    ok(`TOOL LOCK: every frame of E and W (the axe's S and N too) is drawn per frame and returns the drawn tip (body_f.json tools, sheet.py's lock data); the per-frame sheets are kept as ${NPF} copies (hers: the new game begins as him, his own may lie beside them)`,
      at===TCELLS.length&&tips===TCELLS.length&&res.tc===NPF,{perFrame:at,tips,copies:res.tc,his:res.tm});
    // THE BITE (the axe S and N): drawn with no target (the default: the maker's figure, a friend, a swing at no stump), each axe frame
    // differs from it drawn with the bite exactly at the bite sheet's opaque pixels of that cell (its kept copy), on S and N 5-6 only
    {const r=await A.ev(`(()=>{const B=SH.spr.pl_tool_axe_bite_f,E=B&&SH.tc.get(B.src),o=[];if(!E)return null;const bc=E.c.getContext('2d');
        for(const d of ['N','W','S','E'])for(let f=0;f<8;f++){const a=${SWING}('farmer_axe',d,f,false,{bite:false}).px,b=${SWING}('farmer_axe',d,f,false,{bite:true}).px,row=SPR.farmer_axe.clips.thrust[d][0],m=bc.getImageData(f*48,(row-12)*64,48,64).data;
          // (a bite pixel the 'top' smear lies over is the smear's in both: covered)
          let diff=0,bite=0,miss=0,cov=0;for(let y=0;y<64;y++)for(let x=0;x<48;x++){const i=((y+16)*96+x+24)*4,j=(y*48+x)*4,dd=a[i]!==b[i]||a[i+1]!==b[i+1]||a[i+2]!==b[i+2]||a[i+3]!==b[i+3];
            if(dd)diff++;if(m[j+3]){bite++;if(!dd)cov++;else if(!(b[i]===m[j]&&b[i+1]===m[j+1]&&b[i+2]===m[j+2]))miss++;}else if(dd)miss++;}o.push([d,f,diff,bite,miss,cov]);}return o;})()`);
      const on=r&&r.filter(x=>x[2]||x[3]).map(x=>x[0]+x[1]),bad=r&&r.filter(x=>x[4]||x[2]!==x[3]-x[5]||x[5]>x[3]/2);
      ok('THE BITE: the axe\'s S and N frames drawn with no target differ from their composed locks exactly by the bite sheet\'s pixels, on S and N 5-6 only (the head and the haft never), and with it are the locks (above)',
        !!r&&on.sort().join()==='N5,N6,S5,S6'&&bad.length===0&&r.filter(x=>x[2]).every(x=>x[2]>20),{on,bad:bad&&bad.slice(0,4),px:r&&r.filter(x=>x[3]).map(x=>x[0]+x[1]+' '+x[2]+' of '+x[3]+(x[5]?' ('+x[5]+' under the smear)':''))});}
    if(OUT)for(const k of KINDS){const sh=await A.ev(`(()=>{const c=document.createElement('canvas');c.width=96*8;c.height=96*4;const g=c.getContext('2d');['E','W','S','N'].forEach((d,i)=>{for(let f=0;f<8;f++){const R=${SWING}('farmer_${k}',d,f);g.putImageData(new ImageData(new Uint8ClampedArray(R.px),96,96),f*96,i*96);}});return c.toDataURL();})()`);
      fs.writeFileSync(path.join(OUT,`her_${k}_swing.png`),Buffer.from(sh.split(',')[1],'base64'));}}
  {// THE RECOLOUR: by the metal grade through TOOL_PAL's keys; the haft's lit edge, the wood, the outline and the fixed colours never.
   // Each tool at the level that gives it that grade (TOOL_TIER: the axe's and the pick's steel is their 2nd, the hoe's and the can's
   // their 3rd; the can's level is its capacity, __sh.lv). The tools with a metal grade only: the rod's shaft goes by its level (below)
    const TCM=TCELLS.filter(c=>METALK.includes(c.t.slice(1))),TCMJ=JSON.stringify(TCM.map(c=>['farmer'+c.t,c.f,c.col]));
    for(const grade of ['steel','glass']){
      const r=await A.ev(`(()=>{for(const k of ${JSON.stringify(METALK)})__sh.lv(k,TOOL_TIER[k].indexOf('${grade}')+1);const gs=${JSON.stringify(METALK)}.map(k=>toolGrade(k)),g=gs[0],pal=Object.assign({},TOOL_PAL,METAL[g]||{}),o=[];for(const [nm,d,f] of ${TCMJ})o.push(${SWING}(nm,d,f,false,{bite:true}).px);
        return {g,gs,pal:Object.fromEntries(Object.keys(pal).map(k=>[k,'#'+pal[k].map(v=>v.toString(16).padStart(2,'0')).join('')])),o};})()`);
      const KEYOF=Object.fromEntries(Object.entries(TKEY).map(([k,h])=>[h,k]));let changed=0,wrong=0,stray=0,fixedSeen=0,fixedChanged=0;const per={};
      TCM.forEach((c,i)=>{const got=cell96(r.o[i],c.cw,c.ch);for(let p=0;p<got.length;p+=4){if(!c.comp[p+3])continue;const a=hx(c.comp,p),g=hx(got,p);const k=KEYOF[a];
        if(TFIX.includes(a)){fixedSeen++;if(g!==a)fixedChanged++;}
        if(k){if(g!==r.pal[k])wrong++;else if(g!==a){changed++;per[k]=(per[k]||0)+1;}}else if(g!==a)stray++;}});
      ok(`RECOLOUR at ${grade}: only the metal keys' pixels change, each to ${grade}'s colour of its key; the haft's lit edge h, the wood, the outline and the fixed colours (${TFIX.length}) never (and no body pixel) (${METALK.join(', ')})`,
        r.gs.every(g=>g===grade)&&changed>100*METALK.length&&wrong===0&&stray===0&&fixedChanged===0&&fixedSeen>500*METALK.length&&!per.M&&!per.D&&!per.L,{grade:r.gs,changed,perKey:per,wrong,stray,fixedSeen,fixedChanged});}
    await A.ev(`(()=>{for(const k of ${JSON.stringify(KINDS)})__sh.lv(k,1);return 1;})()`);}
  }   // (part b)
  if(part('f')){
  {// S AND N FALL BACK WHOLE, and every tool row with no lock installed: today's stamp, today's fists (the stamp path's own drawing); the grip tables today's
    const r=await A.ev(`(async()=>{const inst=${JSON.stringify(TROWS)},o={diff:0,at:0,n:0,fistsInst:0,fistsToday:0,fistsTodayN:0,fistsAny:0,grip:{}};
      for(const t of ['_hoe','_can','_pick','_axe','_rod']){const nm='farmer'+t,m=SPR[nm];for(const d of ['N','W','S','E']){if(inst[t]&&inst[t].includes(m.clips.thrust[d][0]))continue;
        for(let f=0;f<8;f++){const a=${SWING}(nm,d,f),b=${SWING}(nm,d,f,true);if(a.px.join()!==b.px.join())o.diff++;if(a.at)o.at++;o.n++;}}
        const F=FISTS[nm];if(!F)continue;const T=SH.base.wdSheets(S.look.w,[t])[t].f,cell=(c,r,k)=>Array.from(c.getContext('2d').getImageData(k*48,r*64,48,64).data);
        for(let r=12;r<16;r++)for(let k=0;k<8;k++){const a=cell(F,r,k);const any=a.some((v,i)=>i%4===3&&v);if(inst[t]&&inst[t].includes(r)){if(any)o.fistsInst++;}else{o.fistsTodayN++;if(a.join()===cell(T,r,k).join())o.fistsToday++;if(any)o.fistsAny++;}}
        o.grip[t]=JSON.stringify(m.tool);}return o;})()`);
    let grip=true;for(const t of ['_hoe','_can','_pick','_axe','_rod']){const g=JSON.stringify(JSON.parse(fs.readFileSync(path.join(__dirname,'..','..','spr','lpc','farmer'+t+'.json'),'utf8')).tool);if(r.grip[t]!==g)grip=false;}
    const notyet=['hoe','can','pick','rod'].filter(k=>!KINDS.includes(k));
    ok(`S AND N FALL BACK WHOLE: every tool row with no lock installed (S and N of the ${KINDS.filter(k=>!SNK.includes(k)).join(' and ')}${notyet.length?', every row of the '+notyet.join(', '):''}) draws today's stamp and fists, the stamp path's own drawing pixel for pixel, its fists canvas today's (their body rows today's above)`,
      r.diff===0&&r.at===0&&r.n===5*4*8-TCELLS.length&&r.fistsToday===r.fistsTodayN&&r.fistsAny>0,{n:r.n,diff:r.diff,perFrame:r.at,fists:[r.fistsToday,r.fistsTodayN,r.fistsAny]});
    ok('no fists over a row drawn per frame (her drawn fists hold the drawn haft): the fists canvas is empty there; the grip tables (farmer_<tool>.json tool) are today\'s',r.fistsInst===0&&grip,{fistsOnPerFrameRows:r.fistsInst,grip});}
  {// NO ROW MIXES STYLES: one frame taken from the axe smear sheet's index (E 5) makes the whole axe E row today's (body, stamp, fists); W stays per frame
    const r=await A.ev(`(async()=>{const s=SH.spr.pl_tool_axe_smear_f,was=s.frames[15];s.frames[15]=was&~(1<<5);SH.plans.clear();WD.sheets.clear();applyLook();await __sh.ready(true);
      const T=__sh.today(S.look.w,'_axe'),I=IMG[SPR.farmer_axe.src],fr=(c,r,k)=>Array.from(c.getContext('2d').getImageData(k*48,r*64,48,64).data).join();
      const o={per:[SH.pl.per._axe[13],SH.pl.per._axe[15]],eBody:0,eAt:0,eStamp:0,wAt:0,eFists:0};const TF=SH.base.wdSheets(S.look.w,['_axe'])._axe.f;
      for(let f=0;f<8;f++){if(fr(I,15,f)===fr(T,15,f))o.eBody++;const a=${SWING}('farmer_axe','E',f),b=${SWING}('farmer_axe','E',f,true);if(a.at)o.eAt++;if(a.px.join()===b.px.join())o.eStamp++;
        if(${SWING}('farmer_axe','W',f).at)o.wAt++;if(fr(FISTS.farmer_axe,15,f)===fr(TF,15,f))o.eFists++;}
      s.frames[15]=was;SH.plans.clear();WD.sheets.clear();applyLook();await __sh.ready(true);o.back=[SH.pl.per._axe[13],SH.pl.per._axe[15],${SWING}('farmer_axe','E',5).at];return o;})()`);
    ok('NO ROW MIXES STYLES: the axe smear sheet\'s index without E 5 makes her whole axe E row today\'s (its 8 bodies, stamps and fists), while W stays drawn per frame; with the index put back E is per frame again',
      r.per[0]===255&&r.per[1]===0&&r.eBody===8&&r.eAt===0&&r.eStamp===8&&r.eFists===8&&r.wAt===8&&r.back[0]===255&&r.back[1]===255&&r.back[2],r);}
  {// (the axe S and N) the bite is part of the set: one frame taken from the bite sheet's index (S 5) makes the whole axe S row today's
   // (its 8 bodies and stamps), while N, E and W stay drawn per frame
    const r=await A.ev(`(async()=>{const s=SH.spr.pl_tool_axe_bite_f;if(!s)return null;const was=s.frames[14];s.frames[14]=was&~(1<<5);SH.plans.clear();WD.sheets.clear();applyLook();await __sh.ready(true);
      const T=__sh.today(S.look.w,'_axe'),I=IMG[SPR.farmer_axe.src],fr=(c,r,k)=>Array.from(c.getContext('2d').getImageData(k*48,r*64,48,64).data).join();
      const o={per:[12,13,14,15].map(r=>SH.pl.per._axe[r]),sBody:0,sStamp:0,sAt:0,nAt:0};
      for(let f=0;f<8;f++){if(fr(I,14,f)===fr(T,14,f))o.sBody++;const a=${SWING}('farmer_axe','S',f),b=${SWING}('farmer_axe','S',f,true);if(a.at)o.sAt++;if(a.px.join()===b.px.join())o.sStamp++;if(${SWING}('farmer_axe','N',f).at)o.nAt++;}
      s.frames[14]=was;SH.plans.clear();WD.sheets.clear();applyLook();await __sh.ready(true);o.back=[12,13,14,15].map(r=>SH.pl.per._axe[r]);return o;})()`);
    ok('NO ROW MIXES STYLES: the axe bite sheet\'s index without S 5 makes her whole axe S row today\'s (its 8 bodies and stamps), while N, E and W stay drawn per frame; with the index put back S is per frame again',
      !!r&&r.per.join()==='255,255,0,255'&&r.sBody===8&&r.sStamp===8&&r.sAt===0&&r.nAt===8&&r.back.join()==='255,255,255,255',r);}
  {// THE TIP FEEDS hitFx: a swing in the world, facing E and W, at its strike (frame 5) and the frame after (6); and what hitFx draws from
   // it (drew: its opaque px on a clear canvas the world's size): the axe's and the pick's chips; none over the hoe's drawn clods, while
   // the hoe facing S (a row of today's) throws today's clods from today's tip. (Not the can: its tip starts the water, below)
    const r=await A.ev(`(async()=>{const _h=hitFx,_d=drawSpr,calls=[];let org=null;const sl=ms=>new Promise(r=>setTimeout(r,ms));
      const drew=(kind,tip,f)=>{const c=document.createElement('canvas');c.width=VW;c.height=VH;const g=c.getContext('2d');_h(g,kind,tip,f);const d=g.getImageData(0,0,VW,VH).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i])n++;return n;};
      hitFx=function(g,kind,tip,f){calls.push({kind,tip:tip&&tip.slice(),f,org:org&&org.slice(),drew:drew(kind,tip,f)});return _h.apply(this,arguments);};
      drawSpr=function(nm,x,y){if(/^farmer_/.test(nm))org=[Math.round(x-SPR[nm].ax),Math.round(y-SPR[nm].ay)];return _d.apply(this,arguments);};
      const out={},today={};try{for(const kind of ${JSON.stringify(HITK)})for(const d of (kind==='axe'?['E','W','S','N']:['E','W']))for(const [k,f] of [[.6,5],[.8,6]]){calls.length=0;P.dir=d;P.anim={clip:kind,dur:100,t:k*100,fired:false,tgt:null};await sl(350);
          const c=calls.filter(c=>c.kind===kind&&c.f===f);const last=c[c.length-1]||null;let today=null;
          if(last&&last.org){const dc=document.createElement('canvas').getContext('2d');const t1=SH.base.toolOverlay(dc,'farmer_'+kind,d,f,last.org[0],last.org[1],'back'),t2=SH.base.toolOverlay(dc,'farmer_'+kind,d,f,last.org[0],last.org[1],'front');today=t2||t1;}
          out[kind+' '+d+f]={n:c.length,tip:last&&last.tip&&[last.tip[0]-last.org[0],last.tip[1]-last.org[1]],today:today&&last&&[+(today[0]-last.org[0]).toFixed(1),+(today[1]-last.org[1]).toFixed(1)],drew:last&&last.drew};}
        if(${JSON.stringify(KINDS)}.includes('hoe'))for(const [k,f] of [[.6,5],[.8,6]]){calls.length=0;P.dir='S';P.anim={clip:'hoe',dur:100,t:k*100,fired:false,tgt:null};await sl(350);
          const c=calls.filter(c=>c.kind==='hoe'&&c.f===f),last=c[c.length-1]||null;today['hoe S'+f]={n:c.length,at:!!shToolAt('farmer_hoe','S',f),drew:last&&last.drew};}}
      finally{P.anim=null;hitFx=_h;drawSpr=_d;}return {out,today};})()`);
    const R=r.out,want={};for(const c of TCELLS)if((c.col===5||c.col===6)&&HITK.includes(c.t.slice(1)))want[c.t.slice(1)+' '+c.f+c.col]=c.tip;
    const good=Object.keys(want).every(k=>R[k]&&R[k].n>0&&JSON.stringify(R[k].tip)===JSON.stringify(want[k])&&R[k].tip[0]>=0&&R[k].tip[0]<48&&R[k].tip[1]>=0&&R[k].tip[1]<64);
    const reach=Object.keys(want).map(k=>R[k]&&R[k].today?Math.round(Math.hypot(R[k].today[0]-R[k].tip[0],R[k].today[1]-R[k].tip[1])):null);
    ok(`THE TIP FEEDS hitFx: a ${HITK.join(' and ')} swing in the world facing E and W (the axe S and N too) feeds hitFx at its strike and the frame after from the drawn edge (body_f.json's tip, inside her cell), not today's reach`,
      good&&Object.keys(R).length===4*HITK.length+(HITK.includes('axe')?4:0)&&reach.every(d=>d>=6),{got:R,want,todayFurtherBy:reach});
    const own=Object.keys(R).filter(k=>k.startsWith('hoe ')),chips=Object.keys(R).filter(k=>!k.startsWith('hoe '));
    ok(`THE DRAWN HOE'S HIT: the ${HITK.filter(k=>k!=='hoe').join(' and ')} throw their chips from the drawn edge (the axe's S and N with no stump to bite, so no bite drawn); on her drawn hoe rows (E and W, 5 and 6) hitFx throws none of HIT_FX.hoe's clods over the drawn clods, trough and lip; the hoe's S row (today's) throws today's clods`,
      KINDS.includes('hoe')&&own.length===4&&own.every(k=>R[k].drew===0)&&chips.length>0&&chips.every(k=>R[k].drew>0)&&['hoe S5','hoe S6'].every(k=>r.today[k]&&r.today[k].n>0&&!r.today[k].at&&r.today[k].drew>0),
      {drew:Object.fromEntries(Object.entries(R).map(([k,v])=>[k,v.drew])),today:r.today});}
  if(KINDS.includes('hoe')){// THE HOE STILL TILLS: the game's own action (doTill, at its own pace) facing E at a free square of soil
    const r=await A.ev(`(async()=>{const free=t=>t&&!t.gh&&!t.tilled&&!t.crop&&!(t.debris&&!t.debris.hide);const t=tiles.find(t=>free(t)&&free(tileAt(t.i-1,t.j)));if(!t)return null;
      const _h=hitFx,got=[],x0=P.x,z0=P.z;__game.tp(t.x-1,t.z);await new Promise(r=>setTimeout(r,1500));
      hitFx=function(g,kind,tip,f){const c=document.createElement('canvas');c.width=VW;c.height=VH;const cg=c.getContext('2d');_h(cg,kind,tip,f);const d=cg.getImageData(0,0,VW,VH).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i])n++;
        got.push([kind,f,n,!!(tip&&SH.own.has(tip))]);return _h.apply(this,arguments);};
      try{const was=t.tilled;doTill(t);const dir=P.dir;await new Promise(r=>setTimeout(r,1300));return {sq:[t.i,t.j],was,tilled:t.tilled,dir,at:[5,6].map(f=>!!shToolAt('farmer_hoe','E',f)),got};}
      finally{hitFx=_h;P.anim=null;t.tilled=false;__game.tp(x0,z0);}})()`);
    ok('THE HOE STILL TILLS: her drawn swing facing E at a free square of soil (the game\'s own doTill, at its own pace) tills the square at the strike; hitFx is fed the drawn tip on 5 and 6 and throws nothing over the drawn clods',
      !!r&&r.was===false&&r.tilled===true&&r.dir==='E'&&r.at.every(x=>x)&&[5,6].every(f=>r.got.some(g=>g[0]==='hoe'&&g[1]===f&&g[3]))&&r.got.every(g=>g[2]===0),r);}
  }   // (part f)
  if(part('g')){
  if(KINDS.includes('can')){// THE CAN'S WATER (the engine's stream from the drawn tip). (a) Each pour frame (3-6) E and W drawn as the game draws a
   // watering (src/main.js d.player: toolOverlay back and, where it returns a tip, the water from it; the body; toolOverlay front and the
   // water; fistOverlay), the water aimed as the game aims it side on with no target square (0.9 m ahead, 0.1 m down, +4 px: judge.py
   // can_water_to), against the frame judge.py drew for the critics: the composed lock at the can's grade, the stream drawn over it once,
   // from the lock's tip (the rose's mouth), by the game's own waterStream, at the same moment of its flow
    const PO=TCELLS.filter(c=>c.t==='_can'&&'EW'.includes(c.f)&&c.col>=3&&c.col<=6),G=await A.ev(PALS(['can']));
    const r=await A.ev(`(()=>{const out=[];for(const [d,f,tip,lock] of ${JSON.stringify(PO.map(c=>[c.f,c.col,c.tip,atGrade(c.comp,G.can.pal)]))}){
        const nm='farmer_can',m=SPR[nm],row=m.clips.thrust[d][0],ox=48,oy=16,wt=.4+f*.15,to=[ox+24+(d==='E'?29:-29),oy+67],calls=[];
        const c=document.createElement('canvas');c.width=144;c.height=112;const g=c.getContext('2d');const ws=t=>{calls.push([t[0]-ox,t[1]-oy]);waterStream(g,t,to,wt);};
        const t1=toolOverlay(g,nm,d,f,ox,oy,'back');if(t1)ws(t1);g.drawImage(IMG[m.src],f*48,row*64,48,64,ox,oy,48,64);const t2=toolOverlay(g,nm,d,f,ox,oy,'front');if(t2)ws(t2);fistOverlay(g,nm,d,f,ox,oy);
        const e=document.createElement('canvas');e.width=144;e.height=112;const eg=e.getContext('2d');eg.putImageData(new ImageData(new Uint8ClampedArray(lock),48,64),ox,oy);waterStream(eg,[ox+tip[0],oy+tip[1]],to,wt);
        const a=g.getImageData(0,0,144,112).data,b=eg.getImageData(0,0,144,112).data;let diff=0,water=0;for(let i=0;i<a.length;i+=4){if(a[i]!==b[i]||a[i+1]!==b[i+1]||a[i+2]!==b[i+2]||a[i+3]!==b[i+3])diff++;
          const x=(i/4)%144,y=(i/4)/144|0;if(b[i+3]&&(x<ox||x>=ox+48||y<oy||y>=oy+64))water++;}
        out.push({d,f,diff,calls,back:!!t1,water,at:!!shToolAt(nm,d,f)});}return out;})()`);
    ok(`THE CAN'S WATER: each pour frame (3-6) E and W drawn as the game draws a watering is the composed lock at the can's grade (${G.can.g}) with the engine's stream drawn once, over it, from the drawn tip (the rose's mouth): judge.py's frame, 0 px`,
      r.length===8&&r.every((o,i)=>o.at&&o.diff===0&&!o.back&&o.calls.length===1&&JSON.stringify(o.calls[0])===JSON.stringify(PO[i].tip)&&o.water>10),r.map(o=>[o.d+o.f,o.diff,o.calls,o.back,o.water]));
    // (the can S and N, a stand-in) THE CAN'S OWN CELL AND THE ROW'S OWN WATER. The can's per-frame sheets are 64 px a cell (index.json "cell"), so
    // her S and N frames reach past her 48 columns: each frame drawn as the game draws a watering is its composed lock (64x64, 8 columns left of her
    // frame) at the can's grade. On the pour frames the stream starts at the drawn tip and ends where body_f.json's table says from it ("stream";
    // a null row is the game's own aim), with the weight the table gives the frame ("water"): 'full' the engine's own stream to that end, 0 px;
    // 'first' some water, none of it landed; 'last' the puddle's line where it landed and less water than the full stream; no stream on the others
    {const SN=TCELLS.filter(c=>c.t==='_can'&&'SN'.includes(c.f)),TS=BODY.tools&&BODY.tools._can||{};
      if(SN.length){const r=await A.ev(`(()=>{const out=[];for(const [d,f,tip,lock,cw,st,ph] of ${JSON.stringify(SN.map(c=>[c.f,c.col,c.tip,atGrade(c.comp,G.can.pal),c.cw,(TS.stream||{})[c.row]||null,((TS.water||{})[c.row]||[])[c.col]||null]))}){
          const nm='farmer_can',m=SPR[nm],row=m.clips.thrust[d][0],ox=48,oy=16,wt=.4+f*.15,to=[ox+27,oy+82],ex=(cw-48)>>1,pour=f>=3&&f<=6;let n=0;
          const c=document.createElement('canvas');c.width=160;c.height=128;const g=c.getContext('2d');
          toolOverlay(g,nm,d,f,ox,oy,'back');g.drawImage(IMG[m.src],f*48,row*64,48,64,ox,oy,48,64);const t2=toolOverlay(g,nm,d,f,ox,oy,'front');fistOverlay(g,nm,d,f,ox,oy);
          if(t2&&pour){n++;waterStream(g,t2,d==='N'?[t2[0]+3,t2[1]+6]:to,wt);}
          const L=()=>{const e=document.createElement('canvas');e.width=160;e.height=128;const eg=e.getContext('2d');eg.putImageData(new ImageData(new Uint8ClampedArray(lock),cw,64),ox-ex,oy);return eg;};
          const end=st?[ox+tip[0]+st[0],st[1]==null?to[1]:oy+tip[1]+st[1]]:null,e0=L(),e1=L();if(end)SH.base.waterStream(e1,[ox+tip[0],oy+tip[1]],end,wt);
          const a=g.getImageData(0,0,160,128).data,b0=e0.getImageData(0,0,160,128).data,b1=e1.getImageData(0,0,160,128).data;let d0=0,d1=0,full=0,landed=0,wide=0,pool=0;
          for(let i=0;i<a.length;i+=4){const x=(i/4)%160,y=(i/4)/160|0,ne=(p,q)=>p[i]!==q[i]||p[i+1]!==q[i+1]||p[i+2]!==q[i+2]||p[i+3]!==q[i+3];
            if(ne(a,b0)){d0++;if(end&&y>=end[1]-1)landed++;}if(ne(a,b1))d1++;if(ne(b1,b0))full++;if(b0[i+3]&&(x<ox||x>=ox+48))wide++;}
          if(end){const q=g.getImageData(end[0],end[1]+1,1,1).data;pool=q[0]===168&&q[1]===212&&q[2]===240?1:0;}
          out.push({d,f,ph,d0,d1,full,landed,wide,pool,n,sh:!!(t2&&t2.sh),tip:t2&&[t2[0]-ox,t2[1]-oy]});}return out;})()`);
        const good=o=>JSON.stringify(o.tip)===JSON.stringify(SN.find(c=>c.f===o.d&&c.col===o.f).tip)&&(o.f<3||o.f>6?o.d0===0&&o.n===0&&!o.ph:
          o.sh&&o.n===1&&(o.ph==='full'?o.d1===0&&o.d0>10:o.ph==='first'?o.d0>3&&o.landed===0&&o.d0<o.full:o.ph==='last'?o.d0>3&&o.pool===1&&o.d0<o.full:false));
        ok(`THE CAN'S OWN CELL AND WATER (S and N, a stand-in): its sheets are 64 px a cell; each of the ${SN.length} frames drawn as the game draws a watering is its composed lock (64x64, 8 columns left of her frame) at the can's grade (${G.can.g}), reaching past her 48 columns in both facings; on the pour frames the stream starts at the drawn tip and ends where body_f.json's table says, 'first' with nothing landed, 'full' the engine's own stream to that end (0 px), 'last' the puddle's line and less water; none on the other frames`,
          r.length===16&&r.every(good)&&['S','N'].every(d=>r.some(o=>o.d===d&&o.wide>0))&&!!IDX.pl_tool_can_front_f&&JSON.stringify(IDX.pl_tool_can_front_f.cell)==='[64,64]',r.map(o=>[o.d+o.f,o.ph,o.d0,o.d1,o.full,o.landed,o.pool,o.wide,o.n]));}}
    // (b) in the world: the game's own watering (doWater, at its own pace) facing E and W at a sown square in front: each frame drawn, the
    // stream once on each pour frame, after the front part, from the drawn tip (her cell's origin + body_f.json's tip) to the square in
    // front as the game aims it; none on the frames that don't pour; the square watered at the fire; hitFx never called for the can
    const w=await A.ev(`(async()=>{const out={},free=t=>t&&!t.gh&&!t.tilled&&!t.crop&&!(t.debris&&!t.debris.hide),x0=P.x,z0=P.z,_w=waterStream,_o=toolOverlay,_d=drawSpr,_h=hitFx;let log=null,tg=null,org=null;
      waterStream=function(g,from,to,t){if(log&&g===ctx2)log.push(['water',from&&[from[0]-org[0],from[1]-org[1]],JSON.stringify(to)===JSON.stringify([sx(tg.x),sz(tg.z)+4])]);return _w.apply(this,arguments);};
      toolOverlay=function(g,nm,dir,f,ox,oy,layer){const r=_o.apply(this,arguments);if(log&&g===ctx2&&nm==='farmer_can')log.push(['tool',layer,f]);return r;};
      drawSpr=function(nm,x,y){if(nm==='farmer_can'){org=[Math.round(x-SPR[nm].ax),Math.round(y-SPR[nm].ay)];if(log)log.push(['body']);}return _d.apply(this,arguments);};
      hitFx=function(g,kind){if(log&&kind==='can')log.push(['hitFx']);return _h.apply(this,arguments);};
      try{for(const d of ['E','W']){const sg=d==='E'?-1:1,t=tiles.find(t=>free(t)&&free(tileAt(t.i+sg,t.j)));if(!t){out[d]=null;continue;}
          __game.tp(t.x+sg*.95,t.z);await new Promise(r=>setTimeout(r,1200));t.tilled=true;t.crop={type:Object.keys(SEEDS)[0],stage:1,growth:1,watered:false,pop:1};S.water=Math.max(S.water||0,5);tg=t;
          log=[];doWater(t);const dir=P.dir;for(let k=0;k<40&&P.anim;k++)await new Promise(r=>setTimeout(r,50));const L=log;log=null;
          // each draw: from its back part to the next; its frame, its water calls and where they came in it
          const draws=[];let cur=null;for(const e of L){if(e[0]==='tool'&&e[1]==='back'){cur={f:e[2],seq:[]};draws.push(cur);}if(cur)cur.seq.push(e);}
          const fr={};for(const D of draws){const o=fr[D.f]=fr[D.f]||{n:0,w:[],bad:0};o.n++;const seq=D.seq.map(e=>e[0]==='tool'?e[1]:e[0]),ws=D.seq.filter(e=>e[0]==='water');
            for(const e of ws)o.w.push(JSON.stringify(e[1])+(e[2]?'':' (aimed elsewhere)'));const pour=D.f>=3&&D.f<=6;
            if(pour?!(ws.length===1&&seq.join()==='back,body,front,water'):ws.length)o.bad++;}
          for(const k in fr)fr[k].w=[...new Set(fr[k].w)];
          out[d]={sq:[t.i,t.j],dir,watered:!!(t.crop&&t.crop.watered),frames:fr,hitFx:L.filter(e=>e[0]==='hitFx').length,at:[3,4,5,6].map(f=>!!shToolAt('farmer_can',d,f))};
          t.crop=null;t.tilled=false;}}
      finally{waterStream=_w;toolOverlay=_o;drawSpr=_d;hitFx=_h;P.anim=null;__game.tp(x0,z0);}return out;})()`);
    const tipOf=(d,f)=>JSON.stringify((TCELLS.find(c=>c.t==='_can'&&c.f===d&&c.col===f)||{}).tip);
    const wgood=['E','W'].every(d=>{const o=w[d];if(!o||o.dir!==d||!o.watered||o.hitFx||!o.at.every(x=>x))return false;
      return [0,1,2,3,4,5,6,7].every(f=>{const F=o.frames[f];if(!F)return false;return F.bad===0&&(f>=3&&f<=6?F.w.length===1&&F.w[0]===tipOf(d,f):F.w.length===0);});});
    ok('THE CAN STILL WATERS: the game\'s own watering (doWater) facing E and W at a sown square in front draws her can per frame, the stream once on each pour frame (3-6), after the front part, from the drawn tip (body_f.json\'s, the rose\'s mouth) to the square in front as the game aims it, none on the other frames; the square is watered; hitFx never runs for the can',
      wgood,w);}
  if(KINDS.includes('rod')){// THE ROD'S SHAFT: at each rod (S.rod 1-4: bamboo as drawn, ash, greenheart, Hollow-glass) every rod frame E and W drawn as the
   // game draws it is its composed lock with the shaft's two colours at ROD_COL's pair for that rod (0 px); only the shaft's pixels change from
   // the bamboo (the grip's charcoal, the reel's greys, the outline never); her bob wears its own _rod sheet (the moved head's hair)
    const RC=TCELLS.filter(c=>c.t==='_rod'),RJ=JSON.stringify(RC.map(c=>[c.f,c.col])),res={};let bam=null;
    for(const lv of [1,2,3,4]){const r=await A.ev(`(()=>{S.rod=${lv};const o=${RJ}.map(([d,f])=>{const R=${SWING}('farmer_rod',d,f);return {px:R.px,at:R.at,tip:R.tip};});S.rod=1;return o;})()`);
      let worst=0,out=0,at=0,tips=0,shaft=0,other=0,lit=null;
      RC.forEach((c,i)=>{const got=cell96(r[i].px);worst=Math.max(worst,cmp(got,atRod(c.comp,lv)));out+=out96(r[i].px);at+=r[i].at;tips+=JSON.stringify(r[i].tip)===JSON.stringify(c.tip);
        if(bam)for(let p=0;p<got.length;p+=4){if(!c.comp[p+3])continue;const s=SHAFT.includes(hx(c.comp,p)),ch=hx(got,p)!==hx(bam[i],p);if(ch&&s)shaft++;else if(ch)other++;if(s&&hx(c.comp,p)===SHAFT[0])lit=hx(got,p);}});
      if(lv===1)bam=RC.map((c,i)=>cell96(r[i].px));
      res[lv]={worst,out,at,tips,shaft,other,lit,pair:ROD_COL[lv-1]};}
    const nshaft=RC.reduce((n,c)=>{let k=0;for(let p=0;p<c.comp.length;p+=4)if(c.comp[p+3]&&SHAFT.includes(hx(c.comp,p)))k++;return n+k;},0);
    const hair=await A.ev(`SH.base.wdLayers(S.look.w,'_rod').filter(l=>l.kind!=='toolf').map(l=>shNameOf(l,'_rod','f'))`);
    ok(`THE ROD'S SHAFT: at each rod (bamboo as drawn, ash, greenheart, Hollow-glass: S.rod through ROD_COL) her ${RC.length} rod frames E and W are their composed locks with the shaft ("shaft" ${JSON.stringify(SHAFT)}) at that rod's pair, 0 px, each drawn per frame with its tip; only the shaft's ${nshaft} px change from the bamboo, the grip, the reel and the outline never; nothing outside her cell`,
      !!SHAFT&&RC.length===16&&[1,2,3,4].every(lv=>{const o=res[lv];return o.worst===0&&o.out===0&&o.at===RC.length&&o.tips===RC.length&&o.other===0&&(lv===1||o.shaft===nshaft);}),res);
    ok('THE ROD\'S HEAD ITEMS: under the flag her bob takes its own _rod sheet for the rod\'s rows (her hair on her moved head, the composed locks above 0 px)',hair.includes('pl_hair_bob_rod_f'),hair);
    // THE ROD IN PLAY: the game's own fishing at the pond's edge, facing E and W. Each world draw of her rod frame is logged (the frame, drawn per
    // frame or not, the fishing's state and power) with the tip fishDraw was given, relative to her cell's origin
    const w=await A.ev(`(async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms)),out={},x0=P.x,z0=P.z,_d=drawSpr,_f=fishDraw,_u=update;let log=null,org=null,pin=null;
      drawSpr=function(nm,x,y,clip,dir,f){if(nm==='farmer_rod'&&log){org=[Math.round(x-SPR[nm].ax),Math.round(y-SPR[nm].ay)];log.push({t:performance.now(),ct:+ROD.castT.toFixed(3),f:f|0,dir,at:!!shToolAt('farmer_rod',dir,f|0),st:fish.state,mg:MG.on,pw:fish.power});}return _d.apply(this,arguments);};
      fishDraw=function(g,tip,X,Y,t){if(log&&g===ctx2&&log.length){const e=log[log.length-1];e.from=tip&&[tip[0]-org[0],tip[1]-org[1]];}return _f.apply(this,arguments);};
      update=function(dt){_u(dt);if(pin!==null&&fish.state==='power'){fish.t=Math.acos(1-2*pin)/3.0;fish.power=pin;}};
      try{__game.setHour(11);for(const d of ['E','W']){const sg=d==='E'?1:-1;let x=pond.x-sg*(pond.r+3),z=pond.z,spot=null;
          for(let i=0;i<80;i++,x+=sg*.1){if(!waterAt(x,z)&&waterAt(x+sg*1.1,z)&&waterAt(x+sg*2.4,z)){spot=[x-sg*.15,z];break;}}
          if(!spot){out[d]=null;continue;}__game.tp(spot[0],spot[1]);await sl(1200);faceTo(P.x+sg*3,P.z);S.energy=Math.max(S.energy||0,90);const o=out[d]={};
          // the power meter: 1-3 by the power, up and down
          log=[];fishAct();o.started=fish.state;for(const p of [.1,.5,.9,.5,.1]){pin=p;await sl(250);}o.power=log;
          // let go near the top: the throw, 4-5-6 for 120 ms each from the release, then the hold, 7
          pin=.97;await sl(150);pin=null;log=[];const t0=performance.now();fishAct();o.cast=fish.state;await sl(900);o.throw=log.map(e=>Object.assign(e,{t:Math.round(e.t-t0)}));
          // the float lands; no more nibbles, and it takes: the bite flicks 6 and 7
          for(let k=0;k<60&&!F2.landed;k++)await sl(50);o.landed=F2.landed;fish.nib=0;fish.t=Math.min(fish.t,.05);for(let k=0;k<60&&fish.state!=='bite';k++)await sl(50);
          o.bit=fish.state;log=[];for(let k=0;k<60&&fish.state==='bite'&&new Set(log.map(e=>e.f)).size<2;k++)await sl(15);o.bite=log;
          // the strike starts the fight (the catch bar; the game pauses under it and the world is still drawn): 5 and 6
          log=[];fishAct();o.fight=MG.on;await sl(600);o.mg=log;log=null;endMG(false);S.paused=false;await sl(300);o.after={state:fish.state,mg:MG.on,rf:rodFrame()};}}
      finally{drawSpr=_d;fishDraw=_f;update=_u;log=null;pin=null;try{if(MG.on)endMG(false);}catch(e){}S.paused=false;fish.state='off';__game.tp(x0,z0);}return out;})()`);
    const tipR=(d,f)=>JSON.stringify((RC.find(c=>c.f===d&&c.col===f)||{}).tip);
    const sum={},bad=[];
    const good=['E','W'].every(d=>{const o=w[d];if(!o)return false;const all=[...o.power,...o.throw,...o.bite,...o.mg],fs_=L=>[...new Set(L.map(e=>e.f))].sort();
      const per=all.filter(e=>!(e.at&&e.dir===d&&JSON.stringify(e.from)===tipR(d,e.f)&&e.f!==0));if(per.length)bad.push(d+': '+JSON.stringify(per.slice(0,3)));
      const pw=o.power.every(e=>e.st==='power'&&e.f===1+Math.min(2,Math.floor(e.pw*3)));
      // the throw: 4, 5, 6 in order, each for its 120 ms of the game's clock from the release (ROD.castT), then 7
      const th=o.throw.map(e=>e.f),first7=o.throw.findIndex(e=>e.f===7),ord=th.every((f,i)=>!i||f>=th[i-1]),
        win=o.throw.every(e=>e.f===(e.ct<.36?4+Math.min(2,Math.floor(e.ct/.12)):7))&&first7>0;
      sum[d]={power:fs_(o.power).join(''),throw:th.filter((f,i)=>!i||f!==th[i-1]).join('')+' (7 at '+(first7>0?o.throw[first7].t:'-')+' ms)',bite:fs_(o.bite).join(''),fight:fs_(o.mg).join(''),
        drawn:all.length,perFrameWithDrawnTip:all.length-per.length,cast:o.cast,landed:o.landed,bit:o.bit,fight_:o.fight,after:o.after};
      return o.started==='power'&&pw&&fs_(o.power).join()==='1,2,3'&&ord&&win&&fs_(o.throw).join()==='4,5,6,7'&&o.cast==='wait'&&o.landed&&o.bit==='bite'&&fs_(o.bite).join()==='6,7'&&o.bite.every(e=>e.st==='bite')&&
        o.fight&&fs_(o.mg).join()==='5,6'&&o.mg.every(e=>e.mg)&&per.length===0&&o.after.state==='off'&&!o.after.mg&&o.after.rf===-1;});
    ok('THE ROD IN PLAY: the game\'s own fishing at the pond\'s edge facing E and W shows her drawn rod rows exactly where the fishing drives them (the power meter 1-3 by the power; the throw 4, 5, 6 from the release then the hold 7; a bite 6/7; the fight 5/6; never frame 0), every frame drawn per frame, and fishDraw\'s line and float start at the drawn tip (her cell + body_f.json\'s tip); the cast lands, the bite comes, the strike starts the fight',
      good,{sum,bad});}
  {// (the axe S and N) the swing moves her head: her bob takes its own _axe sheet, whose rows 12 and 14 hold the swing's moved head (the
   // composed locks above, 0 px, are her hair on her head through every drawn S and N frame)
    const r=await A.ev(`({names:SH.base.wdLayers(S.look.w,'_axe').filter(l=>l.kind!=='toolf').map(l=>shNameOf(l,'_axe','f')),rows:SH.spr.pl_hair_bob_axe_f&&SH.spr.pl_hair_bob_axe_f.frames})`);
    ok('THE AXE\'S HEAD ITEMS: under the flag her bob takes its own _axe sheet, which draws the S and N rows (12, 14) whole as well as E and W',r.names.includes('pl_hair_bob_axe_f')&&r.rows&&[12,13,14,15].every(k=>r.rows[k]===255),r);}
  {// the anchors of her per-frame rows, and a female friend in her look
    let r=await A.ev(`(()=>{const inst=${JSON.stringify(TROWS)},B=SH.body.f.tools,J=JSON.stringify;let mine=0,today=0;
      for(const t of ['_hoe','_can','_pick','_axe','_rod'])for(let row=12;row<16;row++)for(let c=0;c<8;c++){if(inst[t]&&inst[t].includes(row))mine+=J(wdAnchor(t,row,c))===J(B[t].anc[row][c]);else today+=J(wdAnchor(t,row,c))===J(SH.base.wdAnchor(t,row,c));}return {mine,today};})()`);
    ok('anchors: her per-frame tool rows take body_f.json\'s tools anchors; every other row of the hoe, the can, the pick, the axe and the rod today\'s',r.mine===TCELLS.length&&r.today===5*32-TCELLS.length,r);
    r=await A.ev(`(async()=>{const L=Object.assign({},lookMini(),{w:wdEnc(shSampleLook('f')),body:'f'}),k=lookKey(L);delete CO.sprites[k];let n=null;
      for(let i=0;i<80;i++){n=await peerSprite(L);if(n&&n!=='pending'&&IMG['mem:'+n+'_axe']&&SH.pend===null)break;await new Promise(r=>setTimeout(r,100));delete CO.sprites[k];}
      const o=[];for(const [nm,d,f] of ${TC})o.push(${SWING}(n+nm.slice(6),d,f,false,{bite:true}));return {n,o,G:${PALS(KINDS)}};})()`);
    let worst=0,at=0;TCELLS.forEach((c,i)=>{worst=Math.max(worst,cmp(cell96(r.o[i].px,c.cw,c.ch),atGrade(c.comp,r.G[c.t.slice(1)].pal))+out96(r.o[i].px,c.cw,c.ch));at+=r.o[i].at;});
    ok(`a female friend in her look swings the drawn ${KINDS.join(' and ')} too (E and W, S and N of ${SNT}, the axe with the bite forced, the ${TCELLS.length} composed locks at each tool's grade, 0 px; her fists left out)`,worst===0&&at===TCELLS.length,{n:r.n,worst,perFrame:at});
    // a friend's swing in the world never draws the bite (only her own chop at its stump does): S and N 5-6 are the locks with no bite
    {const fn=r.n,SN=TCELLS.filter(c=>c.t==='_axe'&&'SN'.includes(c.f)&&(c.col===5||c.col===6));
      const q=await A.ev(`${JSON.stringify(SN.map(c=>[c.f,c.col]))}.map(([d,f])=>${SWING}(${JSON.stringify(fn)}+'_axe',d,f).px)`);let w=0;SN.forEach((c,i)=>{w=Math.max(w,cmp(cell96(q[i]),noBite(c)));});
      ok('a friend\'s axe S and N hits in the world draw no bite (no target: the locks without the bite sheet\'s pixels, 0 px)',SN.length===4&&w===0&&SN.every(c=>cmp(noBite(c),c.comp)>20),{n:fn,worst:w});}}
  }   // (part g)
  if(part('c')){
  if(KINDS.includes('axe')&&BODY.tools&&BODY.tools._axe&&BODY.tools._axe.target){// ---- THE AXE AT ITS STUMP (S and N): the game's own chop at a stump
   // (makeDebris: a farm stump with its collision circle and its Chop act, here in the felled maple's sprite the bite was painted on),
   // from a step away in the facing's direction; every world draw of her swing logged (the draws' order a frame, her spot against the
   // stump's anchor in the world's pixels, the bite, hitFx), and the world canvas cut at each frame right after the last draw judge.py
   // drew in its stump view (facing S the draw over the stump, facing N her front part), against that view (stump_views.py, from the
   // locks), at every pixel it draws
    const SV=JSON.parse(require('child_process').execFileSync('python3',['-I',path.join(__dirname,'reset','stump_views.py'),'--body','f'],{encoding:'utf8',maxBuffer:1<<28}));
    const view=(f,k)=>SV.find(v=>v[0]===f&&v[1]===k);
    const CHOP=`(async(spr,from)=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));__game.setHour&&__game.setHour(11);
      // open ground near the farm: no collision shape or object within 2 m, no water, not the field
      const openAt=(x,z)=>!circles.some(c=>Math.hypot(c.x-x,c.z-z)<2)&&!rects.some(q=>x>q.x0-2&&x<q.x1+2&&z>q.z0-2&&z<q.z1+2)&&!OBJ.some(o=>!o.hide&&o.kind!=='deco'&&o.kind!=='flat'&&Math.hypot(o.x-x,o.z-z)<2.2)
        &&!(typeof waterAt==='function'&&(waterAt(x,z)||waterAt(x,z-1.5)||waterAt(x,z+1.5)||waterAt(x-1.5,z)||waterAt(x+1.5,z)))&&!tileAt(Math.floor(x-FIELD.x0),Math.floor(z-FIELD.z0));
      let at=null;for(let r=4;r<40&&!at;r+=.5)for(let a=0;a<6.28&&!at;a+=.2){const x=Math.round(Math.cos(a)*r*4)/4,z=Math.round((-4+Math.sin(a)*r)*4)/4;if(openAt(x,z))at=[x,z];}if(!at)return null;
      const o=makeDebris(spr,at[0],at[1]),it=interact[interact.length-1];window.__stump=o;const off={N:[0,-1.1],S:[0,1.1],W:[-1.1,0]}[from];
      __game.tp(at[0]+off[0],at[1]+off[1]);await sl(700);faceTo(o.x,o.z);S.energy=100;
      const log=[],snaps={},_d=drawSpr,_t=toolOverlay,_h=hitFx,_ld=lifeDrawables;let cur=null;
      const snap=(w,h)=>{const L=SH.last;if(!L||!cur||snaps[cur.f])return;snaps[cur.f]=Array.from(ctx2.getImageData(L.ox-8,L.oy-8,w,h).data);};
      lifeDrawables=function(D,t){log.push(['frame']);const r=_ld.apply(this,arguments);for(const d of D)if(d.mind&&Math.abs(d.z-(o.z+1e-6))<1e-9){const dr=d.draw;
        d.draw=function(){const q=dr.apply(this,arguments);log.push(['over']);if(cur&&cur.dir==='S')snap(64,108);return q;};}return r;};
      drawSpr=function(nm,x,y,clip,dir,f){if(nm==='farmer_axe'){cur={f:f|0,dir,at:!!shToolAt('farmer_axe',dir,f|0),spot:(Math.round(o.x*PPM)-Math.round(P.x*PPM))+','+(Math.round(o.z*PPM)-Math.round(P.z*PPM))+' '+dir};log.push(['body',cur]);}
        if(nm===o.spr)log.push(['stump']);return _d.apply(this,arguments);};
      toolOverlay=function(g,nm,dir,f,ox,oy,layer){const r=_t.apply(this,arguments);if(g===ctx2&&nm==='farmer_axe'){log.push([layer,!!(SH.last&&SH.last.bite)]);if(layer==='front'&&cur&&cur.dir==='N')snap(74,80);}return r;};
      hitFx=function(g,kind,tip,f){const c=document.createElement('canvas');c.width=VW;c.height=VH;_h(c.getContext('2d'),kind,tip,f);const d=c.getContext('2d').getImageData(0,0,VW,VH).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i])n++;
        log.push(['hitFx',f,n,tip&&SH.last?[tip[0]-SH.last.ox,tip[1]-SH.last.oy]:null]);return _h.apply(this,arguments);};
      const from0=[+(P.x-o.x).toFixed(2),+(P.z-o.z).toFixed(2)];
      try{it.act();for(let k=0;k<150&&!(P.anim&&P.anim.t>P.anim.dur*.97);k++)await sl(20);for(let k=0;k<40&&P.anim;k++)await sl(20);}
      finally{drawSpr=_d;toolOverlay=_t;hitFx=_h;lifeDrawables=_ld;}
      const F={};let seq=[],m=null;const flush=()=>{if(m){const e=F[m.f]=F[m.f]||{seq:[],spot:[],at:true,bite:[],hit:[]};const q=seq.join(' ');if(!e.seq.includes(q))e.seq.push(q);
          if(!e.spot.includes(m.spot))e.spot.push(m.spot);e.at=e.at&&m.at;}seq=[];m=null;};
      // (a frame's draws from its marker: her back part comes before her body, so the frame is named by the body drawn in it)
      for(const e of log){if(e[0]==='frame'){flush();continue;}if(e[0]==='body')m=e[1];
        seq.push(e[0]==='body'?'body':e[0]==='hitFx'?'hitFx':e[0]);if((e[0]==='front'||e[0]==='back')&&m){const E=F[m.f]=F[m.f]||{seq:[],spot:[],at:true,bite:[],hit:[]};if(!E.bite.includes(e[1]))E.bite.push(e[1]);}
        if(e[0]==='hitFx'&&m){const E=F[m.f]=F[m.f]||{seq:[],spot:[],at:true,bite:[],hit:[]};E.hit.push(e[2]);E.tip=e[3];}}flush();
      const col=o.col;return {spr:o.spr,from0,dir:P.dir,end:[Math.round(o.x*PPM)-Math.round(P.x*PPM),Math.round(o.z*PPM)-Math.round(P.z*PPM)],colD:+Math.hypot(P.x-col.x,P.z-col.z).toFixed(3),colR:col.r,
        chop:!!SH.chop&&SH.chop.o===o,relax:!!SH.relax,F,snaps};})`;
    const clean=`(()=>{const o=window.__stump;if(o){o.hide=true;const k=circles.indexOf(o.col);if(k>=0)circles.splice(k,1);}window.__stump=null;SH.chop=null;return 1;})()`;
    await A.ev(`(()=>{const w=__sh.her();__sh.set(w,'f');__sh.lv('axe',1);return 1;})()`);await A.ev('__sh.ready(true)');
    const T=BODY.tools._axe,res={};
    for(const [k,spr,from] of [['S','stump_of_maple_orange','N'],['N','stump_of_maple_orange','S'],['S other','stump_oak','N'],['E','stump_of_maple_orange','W']]){
      res[k]=await A.ev(`${CHOP}(${JSON.stringify(spr)},${JSON.stringify(from)})`);
      if(k==='S'&&res[k]){// facing S her spot is inside the stump's collision circle: walking off north she moves on smoothly (never pushed), then the
        // circle is whole again; walking back into the stump she stays on the spot (never closer, never pushed out)
        res.relax=await A.ev(`(async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms)),o=window.__stump,into=[],zs=[P.z];
          for(let i=0;i<6;i++){P.walkTo={x:P.x,z:P.z+.08,t:0};await sl(60);into.push(Math.round(o.z*PPM)-Math.round(P.z*PPM));}   // (into the stump: south)
          for(let i=0;i<16;i++){P.walkTo={x:P.x,z:P.z-.06,t:0};await sl(60);zs.push(P.z);}P.walkTo=null;   // (off north)
          return {into,steps:zs.slice(1).map((z,i)=>+(z-zs[i]).toFixed(3)),cleared:!SH.relax,off:+Math.hypot(P.x-o.col.x,P.z-o.col.z).toFixed(3),r:o.col.r};})()`);}
      await A.ev(clean);}
    // the pixel truth: each frame's cut against judge.py's stump view, at every pixel the view draws (it has no ground)
    const pix=(r,f)=>{if(!r)return null;const o={};for(const [k,px] of Object.entries(r.snaps)){const v=view(f,+k);if(!v)continue;let d=0,n=0;const W=v[2];
        for(let i=0;i<v[5].length;i+=4){if(!v[5][i+3])continue;n++;if(px[i]!==v[5][i]||px[i+1]!==v[5][i+1]||px[i+2]!==v[5][i+2])d++;}o[k]=[d,n];}return o;};
    const seqOK=(r,want,frames)=>frames.every(f=>r.F[f]&&r.F[f].seq.length&&r.F[f].seq.every(q=>q===want));
    const ALL=[0,1,2,3,4,5,6,7];
    for(const f of ['S','N']){const r=res[f],P_=pix(r,f),at=T.target[String(f==='S'?14:12)];
      const spot=r&&ALL.every(k=>r.F[k]&&r.F[k].spot.join()===at.join()+' '+f&&r.F[k].at),order=r&&seqOK(r,f==='S'?'back body front hitFx stump over':'stump back body front hitFx',ALL);
      const px=P_&&ALL.every(k=>P_[k]&&P_[k][0]===0&&P_[k][1]>400),bite=r&&ALL.every(k=>r.F[k].bite.join()==='true'),hit=r&&[5,6].every(k=>r.F[k].hit.length&&r.F[k].hit.every(n=>n===0));
      ok(f==='S'?'THE AXE AT ITS STUMP, FACING S: the game\'s own chop at a felled maple\'s stump from the north walks her in to the spot it was drawn for (the stump\'s base 15 px under her feet, on her anchor\'s column), faces her S and plays the drawn row per frame; the stump draws after her and her front part, bite and smear again after it (on 5-6: body_f.json over); the world canvas is judge.py\'s stump view on every frame, 0 px; hitFx throws no chips over the drawn bite'
                 :'THE AXE AT ITS STUMP, FACING N: the game\'s own chop at a felled maple\'s stump from the south walks her to the spot it was drawn for (16 px west of its centre line, its base 17 px north of her feet), faces her N and plays the drawn row per frame; the stump draws first, behind her, with no draw over it; the world canvas is judge.py\'s stump view on every frame, 0 px; the bite drawn with the back part; hitFx throws no chips over it',
        !!r&&r.dir===f&&r.end.join()===at.join()&&r.chop&&spot&&order&&px&&bite&&hit&&(f==='S'?r.relax:!r.relax),
        r&&{from:r.from0,end:r.end,dir:r.dir,colD:r.colD,chop:r.chop,relax:r.relax,spot,order,px:P_,bite,hit,seq:Object.fromEntries(ALL.map(k=>[k,r.F[k]&&r.F[k].seq]))});}
    {const r=res['S other'];
      ok('THE AXE AT ANOTHER STUMP, FACING S: a stump the bite doesn\'t fit (stump_oak) takes the same spot (15 px) and the same draw over it on 5-6, with no bite drawn; hitFx throws its chips on 5-6 from the drawn tip',
        !!r&&r.dir==='S'&&r.end.join()==='0,15'&&r.chop&&seqOK(r,'back body front hitFx stump over',ALL)&&ALL.every(k=>r.F[k].bite.join()==='false')&&[5,6].every(k=>r.F[k].hit.some(n=>n>0)&&JSON.stringify(r.F[k].tip)==='[25,62]'),
        r&&{end:r.end,dir:r.dir,hit:[5,6].map(k=>r.F[k]&&[r.F[k].hit,r.F[k].tip]),bite:ALL.map(k=>r.F[k]&&r.F[k].bite.join())});}
    {const r=res.E,R=res.relax;
      ok('THE AXE AT ITS STUMP, FACING E: today\'s walk-in (0.34 m outside the stump\'s circle, game.js), no spot of the S/N rows, no bite and no draw over it; hitFx throws its chips on 5-6',
        !!r&&r.dir==='E'&&!r.chop&&Math.abs(r.colD-(r.colR+.34))<.05&&ALL.every(k=>r.F[k]&&r.F[k].at&&r.F[k].bite.join()==='false'&&r.F[k].seq.every(q=>!/over/.test(q)))&&[5,6].every(k=>r.F[k].hit.some(n=>n>0)),
        r&&{colD:r.colD,want:r.colR+.34,dir:r.dir,chop:r.chop,hit:[5,6].map(k=>r.F[k]&&r.F[k].hit)});
      ok('THE STUMP\'S CIRCLE, FACING S: from her spot inside it, walking into the stump she stays on the spot (15 px, never closer, never pushed out); walking off she moves on smoothly (every step the walk\'s own 0.06 m at most: a push out of the circle would add to it), and once outside it the circle is whole again',
        !!R&&R.into.every(d=>d===15)&&R.steps.every(d=>d<-.03&&d>=-.065)&&R.cleared&&R.off>=R.r+.3-1e-3,R);}}
  ok('flag on: only spr/sh files requested, each under spr/sh/',A.reqs.every(u=>/^spr\/sh\//.test(u))&&A.reqs.length>0,A.reqs.slice(0,6));
  ok('flag on: no page errors',A.errs.length===0,A.errs);
  }   // (part c)
  await A.ctx.close();}
  if(part('h')){
  // ---- HIM: his own sheets (tools/art2x/reset/him.py writes them; `truth`: its finished frames on one sheet, `cells`: where they lie)
  {const HP=path.join(__dirname,'reset','him.py'),tf=path.join(require('os').tmpdir(),'him_truth_'+process.pid+'.png'),py=a=>require('child_process').execFileSync('python3',['-I',HP,...a],{encoding:'utf8',maxBuffer:1<<26});
    py(['truth',tf]);const TH=png(tf);fs.unlinkSync(tf);const TR={},HC=JSON.parse(py(['cells'])),HR=[...new Set(HC.map(c=>c[0]))].sort((a,b)=>a-b);
    const tr=(row,col)=>{const o=[];for(let y=0;y<64;y++)for(let x=0;x<48;x++){const i=((row*64+y)*TH.w+col*48+x)*4;o.push(TH.d[i],TH.d[i+1],TH.d[i+2],TH.d[i+3]);}return o;};
    // (a page grows with every look it composes until the machine runs out of memory: his cuts and garments go on fresh ones)
    const errs=[],open=async()=>{const q=await page(b,'?sh=1');await q.ev(HELP);await q.ev(`(async()=>{for(let k=0;k<100&&!SH.idx;k++)await new Promise(r=>setTimeout(r,100));return 1;})()`);return q;};
    let H=await open(),nth=0;const fresh=async()=>{errs.push(...H.errs);await H.ctx.close();H=await open();};
    let r=await H.ev(`(()=>{saveGame();const sv=readSave().S.look;return {b:S.look.body,his:wdEnc(S.look.w)===wdEnc(shSampleLook('m')),saved:sv.body==='m'&&wdEnc(wdClean(sv.w))===wdEnc(shSampleLook('m'))};})()`);
    ok('HIM: a new game driven at once is the male body in his own costume, saved so',r.b==='m'&&r.his&&r.saved,r);
    await H.ev(`__sh.set(shSampleLook('m'),'m')`);const rd=await H.ev('__sh.ready(true)');
    const fr=await H.ev(`${JSON.stringify(HC.map(c=>[c[0],c[1]]))}.map(([r,c])=>__sh.frame(IMG[SPR.farmer.src],r,c))`);
    {const bad=[];HC.forEach(([row,col,n],i)=>{const d=cmp(fr[i],tr(row,col));if(d)bad.push([n,d]);});ok(`HIM: each of the ${HC.length} frames his sheets draw, through the game's composer, is the drawn frame (0 px)`,rd&&!bad.length&&HC.length>=52,bad.slice(0,8));}
    // his swings: every frame of the five tools, four facings, through the game's composer and its swing drawing, is the drawn frame at iron
    // (his cells are SH_H rows tall: the hoe facing us reaches below his soles; his can gives the engine no tip, its water is shPour's)
    const SH_H=88,SWH=SWING.replace('c.height=96','c.height=104').replace('0,0,96,96','0,0,96,104'),cut96=px=>px.slice(16*96*4,(16+SH_H)*96*4),
      some=async L=>{const o=[];for(let i=0;i<L.length;i+=64)o.push(...await H.ev(`${JSON.stringify(L.slice(i,i+64))}.map(([nm,d,f,clip])=>${SWH}(nm,d,f,false,{grade:'iron',bite:true,clip:clip||undefined}))`));return o;};   // (256 pictures at once are more than a page gives back)
    const HT=await H.ev(`Object.fromEntries(Object.entries(SH.body.m.tools).map(([k,T])=>[k.slice(1),{ms:!!T.ms,pour:!!T.pour}]))`),POURS=HT.can.pour,FARM=['hoe','can'].filter(k=>HT[k].ms);
    {const sf=path.join(require('os').tmpdir(),'him_swings_'+process.pid+'.png'),SW=JSON.parse(py(['swings',sf])),TS=png(sf);fs.unlinkSync(sf);
      const C=SW.flatMap(([t,f,row,tips],n)=>tips.map((tip,k)=>({t:'_'+t.split('_')[0],cl:t.split('_')[1],f,row,n,k,tip}))),got=await some(C.map(c=>['farmer'+c.t,c.f,c.k,c.cl])),bad=[];
      C.forEach((c,i)=>{const o=[];for(let y=0;y<SH_H;y++)for(let x=0;x<96;x++){const q=((c.n*SH_H+y)*TS.w+c.k*96+x)*4;o.push(TS.d[q],TS.d[q+1],TS.d[q+2],TS.d[q+3]);}
        const px=got[i].px,d=cmp(cut96(px),o),out=px.filter((v,q)=>q%4===3&&v&&q<16*96*4).length,tp=POURS&&c.t==='_can'?got[i].tip===null:JSON.stringify(got[i].tip)===JSON.stringify(c.tip);if(d||out||!tp||!got[i].at)bad.push([c.t+(c.cl||'')+' '+c.f+c.k,d,out,got[i].tip,c.tip]);});
      for(const c of C)(TR[c.t]=TR[c.t]||new Set()).add(c.row);
      ok(`HIM: his ${SW.length} swings (${[...new Set(SW.map(q=>q[0]))].join(', ')}, a row a facing) are the drawn frames, the tool in his own hands: ${C.length} frames, 0 px, the tips the drawn ones, nothing outside the cell`,!bad.length&&SW.length===32&&C.length===256,bad.slice(0,8));}
    r=await H.ev(`${ROWS}(S.look.w,['','_hoe','_can','_pick','_axe','_rod'])`);
    ok('HIM: on all six sheets every row is his own in every played frame or today\'s in every frame, none mixed; new: '+HR.map(x=>ROWOF[x]).join(', ')+', and the four rows of each of his tools',
      Object.entries(r).every(([k,o])=>{const N=[...new Set([...HR,...(TR[k]||[])])].sort((a,b)=>a-b);return JSON.stringify(o.newRows)===JSON.stringify(N)&&!o.mixed.length&&!o.unplayed&&o.todayRows.length===29-N.length;}),r);
    r=await H.ev(`(()=>{const B=SH.body.m,J=JSON.stringify;return ${JSON.stringify(HC)}.filter(([r,c])=>J(wdAnchor('',r,c))!==J(B.anc[r][c]))})()`);ok('HIM: the anchors of his frames are body_m.json\'s',!r.length,r);
    r=await H.ev(`(()=>{const d0=P.dir,o={};for(const d of 'NWSE'){P.dir=d;o[d]=[0,1,2,3,4,5].map(f=>SH.actBox(f));}P.dir=d0;return o;})()`);
    {const bad=[],skin=new Set(['#fcc49c','#de7e6e','#85383a','#fedca7']);for(const [row,d] of [[16,'N'],[17,'W'],[18,'S'],[19,'E']])for(let f=0;f<6;f++){const b=r[d][f],a=tr(row,f);let n=0;if(b)for(let y=b[1];y<=b[3];y++)for(let x=b[0];x<=b[2];x++){const i=(y*48+x)*4;if(a[i+3]&&skin.has(hx(a,i)))n++;}if(n<3)bad.push([d,f,n,b]);}
      ok('HIM: sowing and picking up, the seed\'s hand point is his own hand in all six frames of the four facings (each box on 3 or more skin pixels)',!bad.length,bad);}
    // THE FARM TOOLS LAND ON THE SQUARE IN FRONT (OWNER_QUEUE 142, 148): the game's own doTill and doWater at a square before him, from every
    // facing, from right before it, from both sides and from too near and too far, a sixtieth of a second at a time. He steps to the spot in
    // .18 s at most, facing the square; the hoe's drawn blade then stands within the square's middle third and the square is tilled as the arc
    // begins; the water's foot is on the plant's middle and the square goes wet while it runs; a second go at once is at the same square
    {let arms='';try{py(['arms']);}catch(e){arms=String(e.stdout||e).slice(0,400);}ok('HIM: no arm of his in any frame of the hoe and the can is longer or thicker than his own (reset/ruler.py)',!arms,arms);}
    // a square with nothing on the ground round it (a rock beside it: the next lines)
    const CLEAR="const ROCKS=circles.filter(c=>Math.hypot(c.x-t.x,c.z-t.z)<3.2);for(const c of ROCKS)circles.splice(circles.indexOf(c),1);";
    r=await H.ev(`(()=>{const K=Object.assign({},keys),keep=[P.x,P.z,P.dir,S.energy,S.water,P.fx,P.fz],out=[],t=tiles.find(q=>q.i===4&&q.j===4),was=[t.tilled,t.crop];for(const k in keys)keys[k]=false;P.walkTo=null;${CLEAR}
      const V={N:[0,-1],S:[0,1],E:[1,0],W:[-1,0]},T=k=>SH.body.m.tools[k],ROW={N:12,W:13,S:14,E:15},same=()=>targetTile()===t;
      try{for(const tool of ${JSON.stringify(FARM)})for(const d of 'SNEW')for(const [far,off] of [[.8,0],[1.05,.2],[.8,-.3],[.6,.15],[1.2,0]]){
        const [vx,vz]=V[d],F=T('_'+tool),row=ROW[d],hoe=tool==='hoe';S.energy=100;S.water=9;P.anim=null;P.dir=d;P.fx=vx;P.fz=vz;P.x=t.x-vx*far+vz*off;P.z=t.z-vz*far+vx*off;t.tilled=!hoe;t.crop=hoe?null:{type:'turnip',stage:1,growth:0,watered:false,pop:1};
        const x0=P.x,z0=P.z;let ms=0,hit=0,step=0,end=0,walked=0,at=null,face=1;hoe?doTill(t):doWater(t);for(let i=0;i<120&&P.walkTo&&!P.anim;i++){update(1/60);walked=1;}   // (from too far off he walks there first)
        for(let i=0;i<120&&P.anim;i++){const a=P.anim,q=shTimes(hoe?'farmer_hoe':'farmer_can',P.dir,a);if(q&&q[0]==='walk'){walked++;step=ms+1000/60;}else if(!at&&a.t>(a.pre||0)+.07)at=[P.x,P.z];if(P.dir!==d)face=0;update(1/60);ms+=1000/60;if(!hit&&(hoe?t.tilled:t.crop&&t.crop.watered))hit=ms;}end=ms;
        const px=v=>Math.round(v*PPM*10)/10,fx=px(P.x-t.x),fz=px(P.z-t.z);let land;
        if(hoe){const q=F.tip[row][5];land=[fx+q[0]-24,fz+q[1]-60];}else{const c=document.createElement('canvas');c.width=c.height=200;const g=c.getContext('2d');const a={clip:'water',t:.24+.3,pre:0,dur:1},X=100+Math.round(fx),Y=100+Math.round(fz);shPour(g,'farmer_can',d,a,X,Y,100,100,false);
          const D=g.getImageData(0,0,200,200).data;let n=0,sx0=0,low=0;for(let y=0;y<200;y++)for(let x=0;x<200;x++)if(D[(y*200+x)*4+3]&&Math.abs(y-97)<=2&&Math.abs(x-100)<=6){n++;sx0+=x-100;low=Math.max(low,y-100);}land=[n?Math.round(sx0/n*10)/10:99,low];}
        out.push({k:tool+' '+d+' '+far+'/'+off,land,fx,fz,stand:F.stand[row],step:Math.round(step),hit:Math.round(hit),want:Math.round(step+F.hit),end:Math.round(end),total:F.ms.reduce((a,b)=>a+b,0),moved:Math.hypot(P.x-x0,P.z-z0)>2/PPM,walked,face,same:same(),kept:!at||Math.hypot(at[0]-P.x,at[1]-P.z)<1e-6});}}
      finally{circles.push(...ROCKS);Object.assign(keys,K);t.tilled=was[0];t.crop=was[1];P.anim=null;[P.x,P.z,P.dir,S.energy,S.water,P.fx,P.fz]=keep;}return out;})()`);
    {const M=16/3+.05,bad=r.filter(q=>Math.abs(q.land[0])>M||Math.abs(q.land[1])>M),st=r.filter(q=>q.step>184||q.moved&&!q.walked||!q.kept||!q.face||Math.abs(q.fx-q.stand[0])>.6||Math.abs(q.fz-q.stand[1])>.6),tm=r.filter(q=>Math.abs(q.hit-q.want)>34||Math.abs(q.end-q.step-q.total)>34);
      ok(`HIM: the ${FARM.join(' and the ')} land in the middle third of the square in front (5.3 px), ${r.length} tries, four facings, five places each`,r.length===20*FARM.length&&FARM.length>0&&!bad.length,bad.length?bad.slice(0,5):r.filter((q,i)=>i%5===0).map(q=>[q.k,q.land]));
      ok('HIM: he steps to the spot in .18 s at most, walking, facing the square, and stands still while the tool works',!st.length,st.slice(0,4));
      ok('HIM: the square changes at the moment the drawing says (the hoe: as the arc begins; the can: while the water runs), and the swing lasts its own frames\' time',!tm.length,tm.slice(0,4));
      ok('HIM: after it the square he works at next is the same one',r.every(q=>q.same),r.filter(q=>!q.same).map(q=>q.k));}
    // A ROCK BESIDE THE SQUARE: on the side he stands on, one side in turn, then on all four; the hoe, the can on a crop, the can on bare tilled
    // soil. He walks round to the free side with the shortest way, at his own pace, the square stays marked, the tool lands on it; with no free
    // side nothing is swung or spent, and the game says so
    r=await H.ev(`(async()=>{const K=Object.assign({},keys),keep=[P.x,P.z,P.dir,S.energy,S.water,P.fx,P.fz,S.held],out=[],t=tiles.find(q=>q.i===4&&q.j===4),was=[t.tilled,t.crop,t.wet];for(const k in keys)keys[k]=false;P.walkTo=null;${CLEAR}
      const V={N:[0,-1],S:[0,1],E:[1,0],W:[-1,0]},ROW={N:12,W:13,S:14,E:15},px=v=>Math.round(v*PPM*10)/10,_to=toast,_cc=heldKind;let said=[];toast=function(m){said.push(m);return _to.apply(this,arguments);};
      try{for(const tool of ['hoe','can','soil'])for(const d of ['S','N','E','W','all']){const f=d==='all'?'S':d,[vx,vz]=V[f],nm=tool==='hoe'?'farmer_hoe':'farmer_can',T=SH.body.m.tools[tool==='hoe'?'_hoe':'_can'];
        const own=(d==='all'?['S','N','E','W']:[d]).map(q=>({x:t.x+T.stand[ROW[q]][0]/PPM*1.3,z:t.z+T.stand[ROW[q]][1]/PPM*1.3,r:.3}));circles.push(...own);S.energy=100;S.water=9;P.anim=null;SH.work=null;P.dir=f;P.fx=vx;P.fz=vz;
        P.x=t.x-vx*2.1+vz*.1;P.z=t.z-vz*2.1+vx*.1;   // (clear of the rock)
        t.tilled=tool!=='hoe';t.wet=false;t.crop=tool==='can'?{type:'turnip',stage:1,growth:0,watered:false,pop:1}:null;said=[];heldKind=()=>tool==='hoe'?'hoe':'can';
        const w0=S.water,x0=P.x,z0=P.z;(tool==='hoe'?doTill:tool==='can'?doWater:waterSoil)(t);let fast=0,mark=1,way=0,ms=0,sw=0,at=null,push=0;
        for(let i=0;i<420&&(P.anim||P.walkTo);i++){const x=P.x,z=P.z,an=!!P.anim;update(1/60);const m=Math.hypot(P.x-x,P.z-z);if(an){if(!at)at=[P.x,P.z,P.dir,way];}else{way+=m;fast=Math.max(fast,m*60);}ms+=1000/60;if(P.anim||P.walkTo){sw=sw||(P.anim?1:0);computeContext();if(hlTile!==t)mark=0;}}
        const done=tool==='hoe'?t.tilled:tool==='can'?!!(t.crop&&t.crop.watered):!!t.wet,F=T.stand[ROW[P.dir]],fx=px(P.x-t.x),fz=px(P.z-t.z),tip=tool==='hoe'?T.tip[ROW[P.dir]][5]:null;
        const lens=['S','N','E','W'].map(q=>{const s={x:t.x+T.stand[ROW[q]][0]/PPM,z:t.z+T.stand[ROW[q]][1]/PPM};if(!shFree(s))return [q,null];const R=tapRoute(x0,z0,s.x,s.z);let n=0,a=x0,b=z0;if(R)for(const c of R){n+=Math.hypot(c[0]-a,c[1]-b);[a,b]=c;}return [q,R?Math.round(n*100)/100:null];});
        out.push({k:tool+' rock '+d,dir:P.dir,off:[fx-F[0],fz-F[1]],land:tip?[fx+tip[0]-24,fz+tip[1]-60]:[0,0],done,sw,fast:Math.round(fast*100)/100,mark,way:Math.round(way*100)/100,lens,said:said.slice(),spent:100-S.energy+(w0-S.water),moved:px(Math.hypot(P.x-x0,P.z-z0)),same:targetTile()===t});
        for(const c of own)circles.splice(circles.indexOf(c),1);}}
      finally{toast=_to;heldKind=_cc;circles.push(...ROCKS);Object.assign(keys,K);t.tilled=was[0];t.crop=was[1];t.wet=was[2];P.anim=null;P.walkTo=null;SH.work=null;[P.x,P.z,P.dir,S.energy,S.water,P.fx,P.fz]=keep;}return out;})()`);
    {const one=r.filter(q=>!/all$/.test(q.k)),all=r.filter(q=>/all$/.test(q.k)),bad=one.filter(q=>{const L=q.lens.filter(l=>l[1]!=null),m=Math.min(...L.map(l=>l[1])),me=(L.find(l=>l[0]===q.dir)||[])[1];return !q.done||q.dir===q.k.slice(-1)||me==null||me>m+.02||q.fast>3.05||!q.mark||!q.same||q.said.length||Math.abs(q.off[0])>.6||Math.abs(q.off[1])>.6||Math.abs(q.land[0])>5.4||Math.abs(q.land[1])>5.4;});
      ok('HIM: a rock on his side of the square, each side in turn, the hoe, the can on a crop and on bare soil: he walks at his own pace to the free side with the shortest way, the square stays marked and the tool lands on it',one.length===12&&!bad.length,bad.length?bad.slice(0,3):one.map(q=>[q.k,q.dir,q.way]));
      const b2=all.filter(q=>q.done||q.sw||q.spent||q.moved||q.said.length!==1||!/get there/.test(q.said[0]));ok('HIM: rocks on all four sides: no swing, nothing spent, and the game says he can\'t get there',all.length===3&&!b2.length,b2);}
    // THE AXE AND THE PICK AT WHAT THEY STRIKE (OWNER_QUEUE 142, 148, 152): the game's own acts at a standing tree, a stump, the chopping block, a
    // twig, a rock, an ore and a tilled square; from the side he faces, then with a rock on that side, then with rocks on all four. He goes to the
    // spot the swing is drawn for (a tree: by its trunk's width), swings the row of the thing's height, the head's edge is on the thing's own drawn
    // pixels at the blow, the chips start there and fly back from the edge, and the energy is spent once, or not at all when no side is free
    await fresh();await H.ev(`__sh.set(shSampleLook('m'),'m')`);await H.ev('__sh.ready(true)');
    r=await H.ev(`(async()=>{const K=Object.assign({},keys),keep=[P.x,P.z,P.dir,S.energy,P.fx,P.fz],out=[],px=v=>Math.round(v*PPM*10)/10,_to=toast,_hk=heldKind;let said=[],hold='axe';for(const k in keys)keys[k]=false;P.walkTo=null;toast=function(m){said.push(m);return _to.apply(this,arguments);};heldKind=()=>hold;
      const t0=tiles.find(q=>q.i===4&&q.j===4),was=[t0.tilled,t0.crop],ALL=circles.splice(0),RE=rects.splice(0),IT=interact.splice(0),OB=OBJ.splice(0),X=t0.x,Z=t0.z,V={N:[0,-1],S:[0,1],E:[1,0],W:[-1,0]};
      const DIRTY=()=>{if(typeof CGRID!=='undefined'&&CGRID)CGRID.dirty=true;},BL='spr/v3/chopping_block.png';if(!IMG[BL])await new Promise(r=>{const im=new Image();im.onload=()=>{IMG[BL]=im;r();};im.onerror=r;im.src=BL;});   // (its picture comes with the valley, ?v3=1)
      const MK={tree:()=>{circles.push({x:X,z:Z-.1,r:.35});const o=obj('maple_green',X,Z,{kind:'tree'});treeChop();return o;},stump:()=>{const o=makeDebris('stump_maple',X,Z,null);o.spr=makeStump('maple_green');return o;},rock:()=>makeDebris('rock_0',X,Z,null),twig:()=>makeDebris('twig',X,Z,null),
        ore:()=>{const o=makeDebris('rock_0',X,Z,null);o.spr='ore_iron';return o;},block:()=>{SPR.v3_chopping_block=SPR.v3_chopping_block||{src:BL,fw:56,fh:50,ax:22,ay:45};const o=obj('v3_chopping_block',X,Z,{kind:'prop'});o.block=1;interact.push({x:X,z:Z,r:1,hew:o,label:()=>'Chop',act:function(){if(shGo('axe',o,()=>this.act(),0))return;startAnim('axe',.72,null,()=>burst(o.x,o.z-.2,12,'#d8a860',1.4,.9,2));}});return o;},tile:()=>{t0.tilled=true;t0.crop=null;return t0;}};
      const SWN={tree:['axe','tall',16],stump:['axe','low',4],block:['axe','low',4],twig:['axe','',12],rock:['pick','low',4],ore:['pick','low',4],tile:['pick','',12]},RI={N:0,W:1,S:2,E:3};
      try{for(const k in MK)for(const [d,bl] of [...'SNEW'].flatMap(d=>[[d,''],[d,'own']]).concat([['S','all']])){if(k==='twig'&&typeof F3C==='undefined'&&0)continue;
        circles.length=interact.length=OBJ.length=0;parts.length=0;const o=MK[k](),[tool,sw,b0]=SWN[k],F=q=>shFarmT('farmer_'+tool,q,sw),T=SH.body.m.tools['_'+tool],sp=q=>shSpot(F(q),o,q);hold=tool;SH.at=null;SH.work=null;SH.went=null;P.anim=null;
        const it=interact[interact.length-1];if(k==='twig')it.act=function(){if(P.anim||shGo('axe',o,()=>it.act(),axeCost())||!spend(axeCost()))return;faceTo(o.x,o.z);startAnim('axe',.5,null,()=>{burst(o.x,o.z,8,'#8a6a45',1,.45,2);o.hide=true;});};
        const act=k==='tile'?()=>untill(o):()=>it.act(),bs=(bl==='all'?[...'SNEW']:bl?[d]:[]).map(q=>{const s=sp(q);return {x:o.x+(s.x-o.x)*1.25,z:o.z+(s.z-o.z)*1.25,r:.3};});circles.push(...bs);DIRTY();
        const [vx,vz]=V[d],s=sp(d);P.dir=d;P.fx=vx;P.fz=vz;P.x=s.x-vx*(bl?1.1:.25)+vz*.05;P.z=s.z-vz*(bl?1.1:.25)+vx*.05;S.energy=100;said=[];const e0=S.energy,x0=P.x,z0=P.z;let ms=0,hit=0,st=0,fast=0,sws=0,chips=null,n0=0,row=null,own=1;
        act();for(let i=0;i<500&&(P.anim||P.walkTo);i++){const x=P.x,z=P.z,an=P.anim,pn=parts.length;update(1/60);const m=Math.hypot(P.x-x,P.z-z);if(!an)fast=Math.max(fast,m*60);
          if(an){sws=1;const q=shTimes('farmer_'+tool,P.dir,an);if(q&&q[0]!=='walk'){if(!st)st=ms;row=SPR['farmer_'+tool].clips[q[0]][P.dir][0];}ms+=1000/60;const N=chips?[]:parts.slice(pn).filter(p=>p.size<=2&&Math.hypot(p.x-P.x,p.z-P.z)<2.5);if(N.length){hit=ms;chips=[N.length,Math.max(...N.map(p=>Math.abs(p.x-N[0].x))),px(N[0].x-P.x),px(N[0].z-P.z-(N[0].y||0)),N.map(p=>p.vx)];}}}
        const fx=px(P.x-o.x),fz=px(P.z-o.z),tip=T.tip[b0+RI[P.dir]][4],lx=Math.round(fx+tip[0]-24),lz=Math.round(fz+tip[1]-60);
        // (how far the edge is from the nearest pixel the thing itself draws; the square: from its middle)
        let gap=0;if(k==='tile')gap=Math.max(Math.abs(lx),Math.abs(lz));else{const m=SPR[o.spr],c=document.createElement('canvas');c.width=m.fw;c.height=m.fh;const g=c.getContext('2d');g.drawImage(IMG[m.src],0,0,m.fw,m.fh,0,0,m.fw,m.fh);const D=g.getImageData(0,0,m.fw,m.fh).data;gap=99;
          for(let y=0;y<m.fh;y++)for(let x=0;x<m.fw;x++)if(D[(y*m.fw+x)*4+3]>128)gap=Math.min(gap,Math.hypot(x-m.ax-lx,y-m.ay-lz));}
        const sq=sp(P.dir);out.push({k:k+' '+d+(bl?' '+bl:''),dir:P.dir,off:[px(P.x-sq.x),px(P.z-sq.z)],row,want:b0+RI[P.dir],gap:Math.round(gap*10)/10,land:[lx,lz],sws,spent:e0-S.energy,cost:k==='block'?0:k==='tile'?null:tool==='axe'?axeCost():pickCost(),hit:Math.round(hit-st),at:T.hit,fast:Math.round(fast*100)/100,chips,tip:[tip[0]-24,tip[1]-60],said:said.slice(),moved:px(Math.hypot(P.x-x0,P.z-z0)),again:k==='tile'||o.hide?null:!!(shSame()&&frontTarget()&&frontTarget().it===it)});}}
      finally{toast=_to;heldKind=_hk;for(const [A,B] of [[circles,ALL],[rects,RE],[interact,IT],[OBJ,OB]]){A.length=0;A.push(...B);}DIRTY();Object.assign(keys,K);t0.tilled=was[0];t0.crop=was[1];P.anim=null;P.walkTo=null;SH.work=null;SH.at=null;parts.length=0;[P.x,P.z,P.dir,S.energy,P.fx,P.fz]=keep;}return out;})()`);
    {const all=r.filter(q=>/ all$/.test(q.k)),one=r.filter(q=>!/ all$/.test(q.k)),sh=q=>[q.k,q.dir,q.off,q.row,q.want,q.gap,q.land,q.spent,q.hit,q.said],F=(L,f)=>L.filter(f).slice(0,5).map(sh);
      const b1=F(one,q=>!q.sws||q.row!==q.want||Math.abs(q.off[0])>.6||Math.abs(q.off[1])>.6||q.said.length||(/own$/.test(q.k)?q.dir===q.k.split(' ')[1]:q.dir!==q.k.split(' ')[1])||q.fast>3.05);
      ok('HIM: the axe and the pick at a tree, a stump, the chopping block, a twig, a rock, an ore and a tilled square, from every side, and with a rock on that side: he walks at his own pace to a free side, stands where the swing is drawn for and swings the row of its height',one.length===56&&!b1.length,b1);
      const b2=F(one,q=>q.gap>(/^tile/.test(q.k)?5.4:/^rock/.test(q.k)?3:1.5));ok('HIM: at the blow the edge is on the thing\'s own drawn pixels (1.5 px; the smallest rock, 13 px high: 3 px; the square: its middle third)',!b2.length,b2.length?b2:one.filter(q=>!/own/.test(q.k)).map(q=>[q.k,q.gap]));
      const b3=F(one,q=>q.cost!=null&&q.spent!==q.cost||q.cost==null&&q.spent>10||Math.abs(q.hit-q.at)>34);ok('HIM: the energy is spent once, and the thing is struck when the drawing strikes it',!b3.length,b3);
      const b4=one.filter(q=>q.chips&&(!q.chips[0]||q.chips[1]>.01||Math.abs(q.chips[2]-q.tip[0])>.6||Math.abs(q.chips[3]-q.tip[1])>1.2||/[EW]/.test(q.dir)&&q.chips[4].filter(v=>v*(q.dir==='E'?-1:1)>0).length<q.chips[4].length*.6)).map(q=>[q.k,q.dir,q.chips.slice(0,4),q.tip]);ok('HIM: the chips start at the edge and fly back from it',one.filter(q=>q.chips).length>=48&&!b4.length,b4.length?b4.slice(0,4):one.filter(q=>!q.chips).map(q=>q.k));
      const b5=one.filter(q=>q.again===false).map(q=>[q.k,q.dir]);ok('HIM: after the blow the same thing is still the one in front of him',!b5.length,b5.slice(0,6));
      const b6=all.filter(q=>q.sws||q.spent||q.moved||q.said.length!==1||!/get there/.test(q.said[0]));ok('HIM: rocks on all four sides of it: no swing, nothing spent, and the game says he can\'t get there',all.length===7&&!b6.length,b6.map(sh));}
    // his other cuts (him.py CUTS): each on all six sheets his own in every played frame, the frames and the swings the drawn ones
    for(const cut of py(['cuts']).trim().split(' ').slice(1).filter(mine)){if(nth++%3===0)await fresh();
      py(['truth',tf,cut]);const TC=png(tf);fs.unlinkSync(tf);const tc=(row,col)=>{const o=[];for(let y=0;y<64;y++)for(let x=0;x<48;x++){const i=((row*64+y)*TC.w+col*48+x)*4;o.push(TC.d[i],TC.d[i+1],TC.d[i+2],TC.d[i+3]);}return o;};
      await H.ev(`(()=>{const w=shSampleLook('m');w.it.hair='${cut}';__sh.set(w,'m');})()`);const rd=await H.ev('__sh.ready(true)'),bad=[];
      const fc=await H.ev(`${JSON.stringify(HC.map(c=>[c[0],c[1]]))}.map(([r,c])=>__sh.frame(IMG[SPR.farmer.src],r,c))`);HC.forEach(([row,col,n],i)=>{const d=cmp(fc[i],tc(row,col));if(d)bad.push([n,d]);});
      ok(`HIM, hair ${cut}: each of the ${HC.length} frames through the game's composer is the drawn frame (0 px)`,rd&&!bad.length,bad.slice(0,8));
      {py(['swings',tf,cut]);const TS=png(tf);fs.unlinkSync(tf);const sb=[];let n=0;const C=[];for(const t of ['hoe','can','axe','axe_low','axe_tall','pick','pick_low','rod'])for(const f of 'NWSE'){for(let k=0;k<8;k++)C.push([t,f,k,n]);n++;}
        const got=await some(C.map(([t,d,f])=>['farmer_'+t.split('_')[0],d,f,t.split('_')[1]]));
        C.forEach(([t,f,k,j],i)=>{const o=[];for(let y=0;y<SH_H;y++)for(let x=0;x<96;x++){const q=((j*SH_H+y)*TS.w+k*96+x)*4;o.push(TS.d[q],TS.d[q+1],TS.d[q+2],TS.d[q+3]);}const d=cmp(cut96(got[i].px),o);if(d||!got[i].at)sb.push([t+' '+f+k,d]);});
        ok(`HIM, hair ${cut}: his ${C.length} working frames with the tool are the drawn ones (0 px)`,!sb.length&&C.length===256&&TS.h===32*SH_H,sb.slice(0,8));}
    }
    // every cut of his with every garment he has a sheet of, one at a time and all that go together: on all six sheets each row that is his in
    // his own costume is his here too, none is today's, none mixed
    {const own=['tee','trousers','shoes'],G=Object.keys(IDX).map(n=>/^pl_(top|bottom|outer|shoes)_([a-z]+)_m$/.exec(n)).filter(m=>m&&!own.includes(m[2])).map(m=>[m[1],m[2]]),CU=py(['cuts']).trim().split(' '),has=(p,i)=>G.some(g=>g[0]===p&&g[1]===i);
      const FULL=[{}];if(has('outer','jacket'))FULL.push({top:'shirt',bottom:'worktrousers',outer:'jacket'},{top:'shirt',outer:'overalls'});else if(has('top','shirt'))FULL.push({top:'shirt'});
      const wear=(it,cut)=>`(()=>{const w=shSampleLook('m');w.it.hair='${cut}';Object.assign(w.it,${JSON.stringify(it)});return w;})()`;
      // pixel by pixel: every cut in his own costume and fully dressed, and each garment alone
      for(const [it,cut] of [...FULL.flatMap(it=>CU.map(c=>[it,c])),...G.map(([p,i])=>[{[p]:i},CU[0]])].filter(mine)){if(nth++%10===0)await fresh();
        await H.ev(`__sh.set(${wear(it,cut)},'m')`);const rd=await H.ev('__sh.ready(true)');
        const q=await H.ev(`${ROWS}(S.look.w,['','_hoe','_can','_pick','_axe','_rod'])`);
        ok(`HIM, hair ${cut}, ${Object.values(it).join(' and ')||'tee'}: on all six sheets the rows are his as in his own costume, none old, none mixed`,rd&&Object.entries(q).every(([k,o])=>{const N=[...new Set([...HR,...(TR[k]||[])])].sort((a,b)=>a-b);return JSON.stringify(o.newRows)===JSON.stringify(N)&&!o.mixed.length&&!o.unplayed;}),q);}
      // and by the plan, every cut with every garment: the same rows and frames as his own costume
      const pl=await H.ev(`(()=>{const J=w=>{const P=shPlan(w);return P&&JSON.stringify(P.per);},own=J(shSampleLook('m')),bad=[];let n=0;${JSON.stringify(G)}.forEach(([p,i])=>${JSON.stringify(CU)}.forEach(c=>{const w=shSampleLook('m');w.it.hair=c;w.it[p]=i;n++;if(J(w)!==own)bad.push([c,i]);}));return {n,bad};})()`);
      ok(`HIM: each of his ${CU.length} cuts with each of his ${G.length} other garments is his own art in every frame of his own costume`,pl.n===CU.length*G.length&&!pl.bad.length,pl);}
    // his shirt's own colours are new (the sheet's `was` holds the old): a saved game that wears it in its brick, or with no colour of its own, is brick again
    // out of the save, to the letter; only a look that asks for the new colour has it
    {const K=await H.ev("SH.spr.pl_top_shirt_m.keys.top"),old=K.was||[],now=K.steps.map(q=>q[0]),got={};for(const [n,c] of [['brick',old[now.indexOf(K.first)]],['none',null],['new',K.first]]){
      await H.ev(`(()=>{const w=shSampleLook('m');w.it.top='shirt';${c?`w.c.top='${c}'`:'delete w.c.top'};__sh.set(w,'m');saveGame();const L=readSave().S.look;window.__sv=wdEnc(wdClean(L.w))===wdEnc(w);S.look=L;__sh.set(L.w,L.body);})()`);
      await H.ev('__sh.ready(true)');const q=await H.ev(`({px:__sh.frame(IMG[SPR.farmer.src],10,0),same:window.__sv})`),m=[0,0];for(let i=0;i<q.px.length;i+=4)if(q.px[i+3]){const h=hx(q.px,i);if(old.includes(h))m[0]++;if(now.includes(h))m[1]++;}got[n]=[...m,q.same];}
      const v=Object.values(got);ok('HIM: a saved game that wears the shirt in its old brick, or with no colour, keeps the brick; the new colour comes only when it is asked for',old.length===4&&v.length===3&&v.every(q=>q[2])&&v[0][0]>40&&!v[0][1]&&v[1][0]===v[0][0]&&!v[1][1]&&v[2][1]>40&&!v[2][0],got);}
    // his own first colours (SH_HIS in src/sh1.js): the raglan picked for him is light with dark sleeves; picked for her it has the wardrobe's, as every saved look keeps its own
    r=await H.ev(`(()=>{const o={def:Object.assign({},wdItem('top','raglan').def),his:SH_HIS.top.raglan};for(const b of ['m','f']){__sh.set(shSampleLook(b),b);wduOpen(true);wduSet('top','raglan');o[b]={top:S.look.w.c.top,top2:S.look.w.c.top2};wduCancel();}
      const w=shSampleLook('m');w.it.top='raglan';Object.assign(w.c,o.def);__sh.set(w,'m');saveGame();const L=readSave().S.look;o.kept=wdEnc(wdClean(L.w))===wdEnc(w);o.left=JSON.stringify(wdItem('top','raglan').def)===JSON.stringify(o.def);return o;})()`);
    ok('HIM: the raglan picked for him comes in his own first colours, for her in the wardrobe\'s; a saved one keeps what it had',['top','top2'].every(k=>r.m[k]===r.his[k]&&r.f[k]===r.def[k]&&r.his[k]!==r.def[k])&&r.kept&&r.left,r);
    await H.ev(`(()=>{const w=shSampleLook('m');w.c.top='#8a3a30';__sh.set(w,'m');})()`);await H.ev('__sh.ready(true)');
    r=await H.ev(`({px:__sh.frame(IMG[SPR.farmer.src],10,0),top:SH.spr.pl_top_tee_m.keys.top.steps.map(x=>x[0])})`);
    {const a=tr(10,0);let ch=0,stray=0;for(let i=0;i<a.length;i+=4){if(!a[i+3])continue;const p=hx(a,i),q=hx(r.px,i);if(p!==q){ch++;if(!r.top.includes(p))stray++;}}ok('HIM: another tee colour changes only the tee\'s keyed pixels',ch>40&&!stray,{changed:ch,stray});}
    r=await H.ev(`(async()=>{const L=Object.assign({},lookMini(),{w:wdEnc(shSampleLook('m')),body:'m'}),k=lookKey(L);delete CO.sprites[k];let n=null;for(let i=0;i<80;i++){n=await peerSprite(L);if(n&&n!=='pending'&&IMG['mem:'+n]&&SH.pend===null)break;await new Promise(r=>setTimeout(r,100));delete CO.sprites[k];}
      return Array.from(IMG['mem:'+n].getContext('2d').getImageData(48,2*64,48,64).data);})()`);
    ok('HIM: a male friend in his look gets his own frames (walk S 1, 0 px)',cmp(r,tr(2,1))===0,cmp(r,tr(2,1)));
    errs.push(...H.errs);ok('HIM: no page errors',errs.length===0,errs);await H.ctx.close();}
  }   // (part h)
  if(part('d')){
  // ---- THE DEFAULT LOOK (P1_ROLLOUT §5.6): her sample costume on the female body in a new game's maker, his on the male body
  {const M=await maker(b,'?sh=1');await M.ev(HELP);await M.ev(`(async()=>{for(let k=0;k<100&&!SH.idx;k++)await new Promise(r=>setTimeout(r,100));return 1;})()`);await M.begin();
    let r=await M.ev(`({st:__mk.st(),him:__mk.him(),def:__mk.def()})`);
    ok('default look: a new game\'s maker opens on the male body in his sample costume',r.st.on&&!r.st.edit&&r.st.b==='m'&&r.st.enc===r.him&&r.him!==r.def,r.st);
    await M.pg.click('#wdRoot [data-bd="f"]');await W(300);r=await M.ev(`({st:__mk.st(),her:__mk.her()})`);
    ok('default look: picking Female puts on her sample costume, with no undo step',r.st.b==='f'&&r.st.enc===r.her&&r.st.hist===1&&r.st.undo,r.st);
    // the figure: idle S (its 4 frames, a frame at a time) and walk S (its 9 frames: the row at once), against her locks
    {const idle=await M.ev(`__mk.fig('idle','S')`),walk=await M.ev(`__mk.fig('walk','S')`);
      let dI=idle.row===10?0:-1,nI=0,dW=walk.row===2?0:-1,nW=0;
      if(dI===0)for(const [,row,col,t] of CELLS)if(row===10){dI+=cmp(cut(idle.px,col),t.d);nI++;}
      if(dW===0)for(const [,row,col,t] of CELLS)if(row===2){dW+=cmp(cut(walk.px,col),t.d);nW++;}
      ok(`default look: the maker's figure draws her reset frames (the ${nI} idle S frames and the ${nW} walk S frames, 0 px from their locks)`,dI===0&&dW===0&&nI===4&&nW===9,{idle:dI,walk:dW,frames:[nI,nW],rows:[idle.row,walk.row]});}
    // the figure working the axe, facing E and W: her drawn swing (the 8 composed locks each, 0 px), no fists over it
    {let worst=0,n=0;const rows=[],G=await M.ev(PALS(KINDS));for(const k of KINDS)for(const d of ['E','W']){const F=await M.ev(`__mk.figT('_${k}','${d}',8)`);rows.push(F.row+' '+JSON.stringify(F.pvc));
        for(const c of TCELLS)if(c.t==='_'+k&&c.f===d){worst=Math.max(worst,cmp(F.o[c.col],atGrade(c.comp,G[k].pal)));n++;}}
      ok(`default look: the maker's figure working the ${KINDS.join(' and ')} draws her drawn swing (E and W, the ${TCELLS.filter(c=>'EW'.includes(c.f)).length} composed locks at each tool's grade, 0 px; no fists)`,
        worst===0&&n===TCELLS.filter(c=>'EW'.includes(c.f)).length&&rows.join()===KINDS.map(k=>`15 ["_${k}",15],13 ["_${k}",13]`).join(),{worst,frames:n,rows});}
    // the figure working the axe facing S and N: her drawn swing as the world draws it with no target (no bite: the composed locks
    // without the bite sheet's pixels), 0 px
    {let worst=0,n=0;const rows=[];for(const d of ['S','N']){const F=await M.ev(`__mk.figT('_axe','${d}',8)`);rows.push(F.row+' '+JSON.stringify(F.pvc));
        for(const c of TCELLS)if(c.t==='_axe'&&c.f===d){worst=Math.max(worst,cmp(F.o[c.col],noBite(c)));n++;}}
      ok('default look: the maker\'s figure working the axe facing S and N draws her drawn swing with no bite (the composed locks without the bite sheet\'s pixels, 16 frames, 0 px; no fists)',worst===0&&n===16&&rows.join()==='14 ["_axe",14],12 ["_axe",12]',{worst,frames:n,rows});}
    await M.pg.click('#wdRoot [data-bd="m"]');await W(300);r=await M.ev(`({st:__mk.st(),def:__mk.him()})`);
    ok('default look: back on Male, untouched, it is his costume again',r.st.b==='m'&&r.st.enc===r.def&&r.st.hist===1,r.st);
    // a look you changed: picking the body leaves it alone
    r=await M.ev(`(()=>{wduSet('hair','wavy');const a=__mk.st();document.querySelector('#wdRoot [data-bd="f"]').click();const b=__mk.st();wduUndo();document.querySelector('#wdRoot [data-bd="m"]').click();return {a,b,def:__mk.him(),c:__mk.st()};})()`);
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
    await M.pg.reload({timeout:120000});await M.title();await M.ev(`(async()=>{for(let k=0;k<100&&!SH.idx;k++)await new Promise(r=>setTimeout(r,100));return 1;})()`);await M.pg.click('#cont');await W(2600);
    r=await M.ev(`({b:S.look.body,enc:wdEnc(S.look.w),def:__mk.def(),maker:WDU.on,mode:S.mode,saved:wdEnc(wdClean(readSave().S.look.w))})`);
    ok('default look: a save is never changed (today\'s default on the female body is still today\'s on Continue)',r.b==='f'&&r.enc===r.def&&r.saved===r.def&&!r.maker,{b:r.b,same:r.enc===r.def,saved:r.saved===r.def,maker:r.maker,mode:r.mode});
    ok('default look: no page errors',M.errs.length===0,M.errs);await M.ctx.close();}
  // the index in after the maker opened (Female already picked): her costume still goes on
  {let letIn;const M=await maker(b,'?sh=1',new Promise(r=>letIn=r));await M.begin();   // (the index is held until the maker is open and read)
    await M.pg.click('#wdRoot [data-bd="f"]');await W(200);
    const r=await M.ev(`({idx:SH.idx,st:__mk.st(),def:__mk.def()})`);letIn();
    const r2=await M.ev(`(async()=>{for(let k=0;k<450&&!SH.idx;k++)await new Promise(r=>setTimeout(r,100));await new Promise(r=>setTimeout(r,300));return {idx:SH.idx,st:__mk.st(),her:__mk.her()};})()`);
    ok('default look: an index that comes in after the maker opened still puts her costume on',!r.idx&&r.st.b==='f'&&r.st.enc===r.def&&r2.idx&&r2.st.enc===r2.her&&r2.st.hist===1,
      {before:{idx:r.idx,today:r.st.enc===r.def},after:{idx:r2.idx,hers:r2.st.enc===r2.her,hist:r2.st.hist}});
    ok('default look (index late): no page errors',M.errs.length===0,M.errs);await M.ctx.close();}
  // ---- MEMORY: only the sheets with a frame to compose are fetched and decoded; each is let go once no compose has read it for a while
  {const M=await maker(b,'?sh=1');await M.ev(HELP);await M.ev(`(async()=>{for(let k=0;k<100&&!SH.idx;k++)await new Promise(r=>setTimeout(r,100));
      window.__held=()=>Object.keys(HD.img).filter(k=>k.startsWith('spr/sh/pl/')).length+Object.keys(IMG).filter(k=>k.startsWith('spr/sh/pl/')&&!HD.img[k]).length;return 1;})()`);
    // (the maker opens on the male body, in his own costume, so his sheets come first: they are let go, all of them, before she is picked, and
    // from there on the peak and the copies are hers alone. Before he had sheets nothing was decoded ahead of hers)
    await M.begin();const his=await M.ev(`(async()=>{for(let k=0;k<100&&!(SH.pl&&SH.pl.bd==='m'&&!SH.pend);k++)await new Promise(r=>setTimeout(r,100));const most=__held();for(let k=0,q=0;k<300&&q<20;k++){q=__held()||SH.pend?0:q+1;await new Promise(r=>setTimeout(r,100));}   /* (all let go, and for two seconds: on a busy machine a late hair card of his fetched one more sheet after the first quiet moment) */
      
      const o={most,held:__held(),got:HD.got};HD.peak=HD.got;return o;})()`);
    ok('memory: the maker opens on him in his own sheets, and each is let go once no compose has read it for a while',his.most>0&&his.held===0&&his.got===0,his);
    await M.pg.click('#wdRoot [data-bd="f"]');await W(300);await M.pg.click('#cGo');await W(900);await M.ev('try{__game.skip()}catch(e){};1');
    const LAY=['pl_base','pl_bottom_trousers','pl_hair_bob','pl_outer_apron','pl_shoes_ridingboots','pl_top_blouse'];
    const WALK=[...LAY.map(n=>n+'_f.png'),...KINDS.flatMap(k=>[...LAY.map(n=>`${n}_${k}_f.png`),...TPARTS(k).map(p=>`pl_tool_${k}_${p}_f.png`)])].sort().join(),NS=6+6*KINDS.length+NPF;
    // (the maker's hair cards show each cut on her, sh1.js: a card draws from a small copy of the cut's idle cell. So a cut's walking sheet may be asked
    // for too, once, and only by the cards that came to be drawn before the maker was left; `beyond`: what was asked for beside her own sheets)
    const CARDS=Object.keys(IDX).filter(n=>/^pl_hair_[a-z]+_f$/.test(n)&&n!=='pl_hair_bob_f').map(n=>n+'.png');
    const beyond=()=>{const q=pngs();for(const n of WALK.split(',')){const i=q.indexOf(n);if(i<0)return ['MISSING '+n];q.splice(i,1);}return q;},only=()=>{const q=beyond();return q.every(n=>CARDS.includes(n))&&new Set(q).size===q.length;};
    const pngs=()=>M.reqs.filter(u=>/\/pl\/.*\.png/.test(u)).map(u=>u.replace(/^.*\/|\?.*$/g,'')).filter(n=>!/_m\.png$/.test(n)).sort();   // (his own sheets left out: the new game began in his costume; and spr/sh/icons.png, the five tools' icons, which stay)
    // (the most they may hold at once, from the index: 6 walking sheets, 6 of 256 rows a tool, and each per-frame sheet by its own cell: the
    // can's is 64 px wide, so its three sheets are 576 px, not 432)
    const MOST=4*(6*432*1856+6*KINDS.length*432*256+KINDS.flatMap(k=>TPARTS(k).map(p=>(IDX[`pl_tool_${k}_${p}_f`]||{}).cell||[48,64])).reduce((n,[w,h])=>n+9*w*4*h,0));
    let r=await M.ev(`(async()=>{const ok=await __sh.ready(true);return {ok,srcs:SH.pl.srcs.map(s=>s.replace(/^.*\\//,'')).sort().join(),peak:HD.peak,held:__held(),tools:Object.keys(SH.spr).filter(n=>/^pl_(base|bottom_trousers|hair_bob|outer_apron|shoes_ridingboots|top_blouse)_(hoe|can|pick|axe|rod)_f$/.test(n)).length,copies:[...SH.tc.keys()].filter(k=>/_f\\.png$/.test(k)).length};})()`);
    ok(`memory: only the sheets with a frame to compose are fetched and decoded (her 6 walking sheets, and for each per-frame tool, ${KINDS.join(' and ')}, its 6 sheets and its per-frame sheets, ${NPF} in all with the axe's bite; beside them only cuts' walking sheets for the maker's hair cards, once each; none of her ${30-6*KINDS.length} empty tool sheets), the per-frame sheets copied once (${NPF})`,
      r.ok&&only()&&r.srcs===WALK&&r.tools===30&&r.peak<=MOST&&r.copies===NPF,{peakMB:+(r.peak/1048576).toFixed(1),mostMB:+(MOST/1048576).toFixed(1),held:r.held,copies:r.copies,toolSheetsListed:r.tools,fetched:pngs().length,beyond:beyond(),plan:r.srcs});
    // once no compose has read them for 3 s they are let go; her look still draws, and the HUD face is read back from the installed sheet
    r=await M.ev(`(async()=>{const t0=performance.now();while(performance.now()-t0<15000&&__held())await new Promise(r=>setTimeout(r,200));const ms=Math.round(performance.now()-t0),held=__held(),freed=SH.freed;
      FEAR.faces.clear();FEAR.faceKey=null;const got=HD.got;fearFaceDraw(0,{blink:false,glance:0,tear:false,sweat:false,shake:0},'mem');
      const A=wdAnchor('',10,0),d=FEAR.cv.getContext('2d').getImageData(0,0,19,16).data,c=document.createElement('canvas');c.width=19;c.height=16;c.getContext('2d').drawImage(IMG[SPR.farmer.src],A[0]-9,10*64+A[1]-6,19,16,0,0,19,16);
      const e=c.getContext('2d').getImageData(0,0,19,16).data;let same=0,n=0;for(let i=0;i<d.length;i+=4){if(!e[i+3])continue;n++;if(d[i]===e[i]&&d[i+1]===e[i+1]&&d[i+2]===e[i+2])same++;}
      const sw=${SWING}('farmer_axe','E',5);
      return {ms,held,freed,pend:!!SH.pend,decoded:HD.got-got,pl:!!SH.pl,face:[same,n],frame:__sh.frame(IMG[SPR.farmer.src],10,0),swing:sw.px,at:sw.at,decoded2:HD.got-got};})()`);
    {const d=cmp(r.frame,truth(10,0)),T=TCELLS.find(c=>c.f==='E'&&c.col===5),ds=cmp(cell96(r.swing),T.comp);delete r.frame;delete r.swing;
      ok('memory: each sheet is let go once no compose has read it for 3 s; her look still draws (her axe swing from its kept copies), and its HUD face comes from the installed sheet with nothing fetched or decoded',
        r.held===0&&r.freed>=NS&&r.pl&&d===0&&ds===0&&r.at&&!r.pend&&r.decoded===0&&r.decoded2===0&&r.face[1]>150&&r.face[0]/r.face[1]>0.9,Object.assign({idleS:d,axeE5:ds},r));}
    // a look change after that: the sheets decoded again from the files the 2x loader keeps (no download), and the new look drawn from them
    r=await M.ev(`(async()=>{const w=__sh.her();w.c.top='#2a6a4a';__sh.set(w,'f');const ok=await __sh.ready(true);return {ok,pl:!!SH.pl,held:__held(),cov:SH.pl&&shCov(SH.pl,'',10,0)};})()`);
    ok('memory: a look changed after they were let go decodes them again from the kept files (no download) and draws its reset frames',r.ok&&r.pl&&r.cov&&r.held===NS&&only(),Object.assign({fetched:pngs().length,beyond:beyond()},r));
    ok('memory: no page errors',M.errs.length===0,M.errs);await M.ctx.close();}
  // without ?sh=1: picking Female changes nothing, the figure is today's, nothing asked of spr/sh
  {const M=await maker(b,'');await M.begin();const a=await M.ev(`__mk.st()`);await M.pg.click('#wdRoot [data-bd="f"]');await W(300);
    const r=await M.ev(`({st:__mk.st(),def:__mk.def()})`),fig=await M.ev(`__mk.fig('idle','S')`),today=await M.ev(`Array.from(wdFrame(S.look.w,'',10,0).data)`);
    const d=fig.row===10?cmp(cut(fig.px,0),today):-1;
    ok('default look, flag off: picking Female in a new game\'s maker changes nothing, the figure is today\'s, nothing asked of spr/sh',
      a.enc===r.def&&r.st.b==='f'&&r.st.enc===r.def&&d===0&&M.reqs.length===0&&M.errs.length===0,{before:a.enc===r.def,after:r.st.enc===r.def,figure:d,reqs:M.reqs,errs:M.errs});
    await M.ctx.close();}
  }   // (part d)
  await b.close();console.log(fails?fails+' FAILED':'ALL PASS');process.exit(fails?1:0);})().catch(e=>{console.error(e);process.exit(1);});
