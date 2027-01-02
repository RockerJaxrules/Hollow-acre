/* The braided beard's tie colour (P1f beards 2, PIPELINE 10.6c): a beard layer's acc base is its tie, and the wardrobe offers it as the
   head piece colour (wardrobe378 wdArt's key: a hair or beard item's 'acc' slot is 'headacc'). With ?hd=1 the v2 colour map (wdMaps2) sends
   it there, as it does a hair layer's tie; today's 1x path (wdMaps, flag off and on) keeps sending it to the neck colour, so the 1x braided
   beard keeps its colours. Checks, in a look with the braided beard, a red head piece and a blue neck colour:
   - ?hd=1: wdMaps2 maps the acc base's every v2 key of a BEARD layer to the head piece's v2 ramp (not the neck's), as a HAIR layer's;
   - can-fail: a TOP layer's acc base still goes to the neck colour in wdMaps2 (the change is the beard's alone);
   - flag off and ?hd=1: wdMaps (today's) maps a beard layer's acc base to the neck colour's ramp, unchanged;
   - no page errors.
   Usage: node test_beardtie2.js <url of the build>      PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium}=require('playwright');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html';
let fails=0;const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info).slice(0,600):''));};
async function open(b,q){const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
  await pg.goto(url+(q?(url.includes('?')?'&':'?')+q:''),{timeout:120000});
  await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});
  await pg.waitForTimeout(500);return {ctx,pg,errs,ev:c=>pg.evaluate(c=>__game.ev(c),c)};}
// in the page: the look with the braided beard, and what each map makes of the acc base
const PROBE=`(()=>{const w=JSON.parse(JSON.stringify(S.look.w));w.it.beard='braided';w.c=w.c||{};w.c.headacc='#c02828';w.c.neck='#2848c0';
  const e=wdItem('beard','braided');if(!e)return {err:'no braided beard'};const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);const out={};
  const v1=wdMaps(w,{e,kind:'beard'},false).M,A=lookRamp(LOOK_BASE.acc),N1=wdRamp('#2848c0');let n1=0;for(let i=0;i<5;i++)if(same(v1.get(wdKey(A[i])),N1[i]))n1++;out.v1neck=n1;
  if(typeof wdMaps2==='function'&&typeof wdKeys2==='function'){const K=wdKeys2(LOOK_BASE.acc,'cloth'),HA=wdRamp2('#c02828','cloth'),NE=wdRamp2('#2848c0','cloth');
    const cnt=(M,R)=>K.filter(([k,i])=>same(M.get(k),R[i])).length;out.keys=K.length;
    const mb=wdMaps2(w,{e,kind:'beard'}).M,mh=wdMaps2(w,{e:wdItem('hair','short'),kind:'hair'}).M,mt=wdMaps2(w,{e:wdGet(w,'top'),kind:'top'}).M;
    out.beardHead=cnt(mb,HA);out.beardNeck=cnt(mb,NE);out.hairHead=cnt(mh,HA);out.topNeck=cnt(mt,NE);}
  return out;})()`;
(async()=>{const b=await chromium.launch();
  for(const q of ['','hd=1']){const T=await open(b,q);const r=await T.ev(PROBE);const tag=q?'?hd=1':'flag off';
    ok(`${tag}: today's map (wdMaps) sends a beard layer's acc base to the neck colour, all 5 steps (the 1x braided beard unchanged)`,!r.err&&r.v1neck===5,r);
    if(q){ok('?hd=1: the v2 map (wdMaps2) sends a beard layer\'s acc base (its tie) to the head piece colour, every v2 key',r.keys>0&&r.beardHead===r.keys&&r.beardNeck<r.keys,r);
      ok('?hd=1: a hair layer\'s acc base goes to the head piece colour too (the tied styles\' tie)',r.keys>0&&r.hairHead===r.keys,r);
      ok('?hd=1 can-fail: a top layer\'s acc base still goes to the neck colour (the change is the beard\'s alone)',r.keys>0&&r.topNeck===r.keys,r);}
    ok(`${tag}: no page errors`,T.errs.length===0,T.errs);await T.ctx.close();}
  await b.close();console.log(fails?`${fails} FAIL`:'ALL PASS');process.exit(fails?1:0);})();
