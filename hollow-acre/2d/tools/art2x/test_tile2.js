/* The pattern tiles on the player sheet v2 (CLOTHES2.md batch 7; src/clothes2.js, pl2.js, wardrobe378.js's tile path), with ?hd=1 and the
   real v2 sheets. Before the fix the tile on a v2 frame hung fixed to the FRAME (the default look's plaid stood still while the body bobbed)
   and each tile pixel was a 2x2 block. The check lays a diagnostic tile on the default look's shirt (sparse single pixels in the pattern
   colour, '2' where (3x + 5y) mod 7 is 0, so no two are side by side and any slip shows) and composes the move group (and the axe group)
   with it and with the plain shirt. In every frame of idle, walk and run (and the axe), all four facings, each pixel that changed must lie
   where the tile laid at the 2x frame's own pixels from that frame's torso origin (c2TorsoAt) puts a '2' (precision), and each shirt pixel
   where it puts one must have changed (recall; counted on the shirt's steps whose pattern colour differs from it). Can-fail: the same frames read against the origin moved 1 px must fail.
   It also checks that the default look draws from v2 with its plaid, and that without ?hd=1 the hook is absent.
   Usage: node test_tile2.js <url of the build>      PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium}=require('playwright');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html';
let fails=0;const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info):''));};
async function open(b,q){const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
  await pg.goto(url+(q?(url.includes('?')?'&':'?')+q:''),{timeout:120000});
  await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});
  await pg.waitForTimeout(800);const ev=c=>pg.evaluate(c=>__game.ev(c),c);await ev(`S.hour=11;1`);return {ctx,pg,errs,ev};}
// (in the page) build a group with the look's current pattern, and copy its pixels out
const BUILD=`async function build(g){const w=S.look.w,t0=performance.now();while(performance.now()-t0<60000){const B=PL2.built.get('farmer|'+g);
    if(B&&B.sig===wdSig(w)+pl2Body(w)){const c=B.c,x=c.getContext('2d').getImageData(0,0,c.width,c.height).data;return {w:c.width,h:c.height,px:x};}
    pl2Get('farmer',w,g);await new Promise(r=>setTimeout(r,150));}return null;}`;
(async()=>{const b=await chromium.launch();
  const A=await open(b,'hd=1');
  const look=JSON.parse(await A.ev(`JSON.stringify({top:S.look.w.it.top,pat:S.look.w.pat.top,ok:pl2Ok(S.look.w,'walk'),hook:typeof c2TorsoAt==='function',bd:pl2Body(S.look.w)})`));
  ok('the default look wears the plaid shirt and draws from v2 with ?hd=1 alone',look.top==='shirt'&&look.pat==='plaid'&&look.ok&&look.hook,look);
  const r=JSON.parse(await A.ev(`(async()=>{${BUILD}
    const w=S.look.w,d=pl2D(),bd=pl2Body(w),F=d.frame,rows=[];for(let y=0;y<16;y++){let s='';for(let x=0;x<16;x++)s+=((3*x+5*y)%7===0)?'2':'.';rows.push(s);}
    WD_TILE.__diag={label:'diag',rows};const RR=wdRamp2(wdColD(w,'top'),'cloth'),pk=wdCol(w,'toppat'),PR=pk?wdRamp2(pk,'cloth'):wdShift2(RR,2),hx=c=>(c[0]<<16)|(c[1]<<8)|c[2];
    const R=new Set(RR.map((c,k)=>k>=1&&hx(c)!==hx(PR[k])?hx(c):-1));   // (a shirt step whose pattern colour differs: at a clamped end of the pattern ramp a 2 cannot change)
    const res={};for(const g of ['move','axe']){w.pat.top='__diag';const D=await build(g);w.pat.top='';const P=await build(g);w.pat.top='plaid';if(!D||!P){res[g]='not built';continue;}
      for(const cn of d.groups[g]){const C=d.clips[cn];if(!['idle','walk','run','axe'].includes(cn))continue;
        for(let k=0;k<d.facings.length;k++){const dir=d.facings[k];for(let f=0;f<C.n;f++){const T=c2TorsoAt(bd,cn,dir,f);if(!T){res[cn+' '+dir+f]='no origin';continue;}
          const st=[0,0,0,0,0,0,0,0];   // [diff, diff at a 2, shirt at a 2, of those diff; and the same with the origin moved 1 px]
          for(let y=0;y<F.fh;y++)for(let x=0;x<F.fw;x++){const i=(((C.row+k)*F.fh+y)*D.w+f*F.fw+x)*4,dd=D.px[i]!==P.px[i]||D.px[i+1]!==P.px[i+1]||D.px[i+2]!==P.px[i+2];
            const sh=P.px[i+3]===255&&R.has((P.px[i]<<16)|(P.px[i+1]<<8)|P.px[i+2]);
            for(const [o,dx] of [[0,0],[4,1]]){const e=rows[(((y-T[1])%16)+16)%16][(((x-T[0]-dx)%16)+16)%16]==='2';
              if(dd){st[o]++;if(e)st[o+1]++;}if(sh&&e){st[o+2]++;if(dd)st[o+3]++;}}}
          res[cn+' '+dir+f]=st;}}}}
    delete WD_TILE.__diag;return JSON.stringify(res);})()`));
  const bad=[],can=[];let n=0;
  for(const [k,st] of Object.entries(r)){if(!Array.isArray(st)){bad.push(k+': '+st);continue;}n++;
    const prec=st[0]?st[1]/st[0]:0,rec=st[2]?st[3]/st[2]:1,prec1=st[4]?st[5]/st[4]:0;
    if(!(st[0]>=4&&prec>=0.99&&rec>=0.95))bad.push(`${k}: ${st[1]}/${st[0]} changed px on a 2, ${st[3]}/${st[2]} shirt px on a 2 changed`);
    if(prec1>=0.5)can.push(`${k}: ${prec1.toFixed(2)}`);}
  ok('the tile is laid at v2\'s own pixels from each frame\'s torso origin (idle, walk, run, the axe; S W N E): every changed pixel on a 2 and 95%+ of the shirt\'s 2s changed',n>=100&&!bad.length,{frames:n,bad:bad.slice(0,6)});
  ok('can-fail: read against the origin moved 1 px, the frames fail (precision under 0.5)',n>=100&&can.length===0,{frames:n,passing:can.slice(0,4)});
  ok('no page errors (?hd=1)',!A.errs.length,A.errs.slice(0,3));await A.ctx.close();
  const O=await open(b,'');
  const off=JSON.parse(await O.ev(`JSON.stringify({hook:typeof c2TorsoAt,pl2:!!(window.HD&&HD.pl2&&HD.on)})`));
  ok('without ?hd=1 the hook is absent and v2 is off (today\'s path)',off.hook==='undefined'&&!off.pl2,off);
  ok('no page errors (flag off)',!O.errs.length,O.errs.slice(0,3));await O.ctx.close();
  await b.close();console.log(fails?`${fails} FAILED`:'ALL PASS');process.exit(fails?1:0);})();
