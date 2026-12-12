/* The pattern tiles on the player sheet v2 (CLOTHES2.md batch 7; src/clothes2.js, pl2.js, wardrobe378.js's tile path), with ?hd=1 and the
   real v2 sheets. Before the fix the tile on a v2 frame hung fixed to the FRAME (the default look's plaid stood still while the body bobbed)
   and each tile pixel was a 2x2 block. The check lays a diagnostic tile on the default look's shirt (sparse single pixels in the pattern
   colour, '2' where (3x + 5y) mod 7 is 0, so no two are side by side and any slip shows) and composes the move group (and the axe group)
   with it and with the plain shirt. In every frame of idle, walk and run (and the axe), all four facings, each pixel that changed must lie
   where the tile laid at the 2x frame's own pixels from that frame's torso origin (c2TorsoAt) puts a '2' (precision), and each shirt pixel
   where it puts one must have changed (recall; counted on the shirt's steps whose pattern colour differs from it). Can-fail: the same frames read against the origin moved 1 px must fail.
   It also checks that the default look draws from v2 with its plaid, and that without ?hd=1 the hook is absent.
   (Batch 7 round 2) The tile is laid PER PART: the check lays the tile on the shirt and the trousers and reads every changed pixel against its
   own part's anchor (the torso, each sleeve from its shoulder, each trouser leg from its hip), recomputed here from the frame's bone table;
   its can-fail reads the trouser legs against the torso origin alone (round 1's sliding legs). A pixel beside an outline, skin or another
   slot stays plain (a garment's marks show through), so the recall is counted on the cloth whose 4-neighbours are the same cloth.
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
  // (batch 7 round 2) the diagnostic tile on the shirt AND the trousers; each changed pixel is read against ITS PART's anchor, recomputed here from
  // the frame's bone table (c2TileMap(...).bones, the rig's joints: clothes2.py bones) with this test's own copy of the rule: the torso from the
  // torso's origin (her top a row down under the bust, the bottom a row down), each sleeve from its shoulder along the arm, each trouser leg
  // from its hip along the leg. Precision per part, and the can-fail: the same frames read against the torso origin alone (round 1's sliding legs)
  const r=JSON.parse(await A.ev(`(async()=>{${BUILD}
    const w=S.look.w,d=pl2D(),bd=pl2Body(w),F=d.frame,rows=[];for(let y=0;y<16;y++){let s='';for(let x=0;x<16;x++)s+=((3*x+5*y)%7===0)?'2':'.';rows.push(s);}
    WD_TILE.__diag={label:'diag',rows};const hx=c=>(c[0]<<16)|(c[1]<<8)|c[2];
    const ramps=(k,pk)=>{const RR=wdRamp2(wdColD(w,k),'cloth'),c=wdCol(w,pk),PR=c?wdRamp2(c,'cloth'):wdShift2(RR,2);return new Set(RR.map((q,i)=>i>=1&&hx(q)!==hx(PR[i])?hx(q):-1));};
    const RT=ramps('top','toppat'),RB=ramps('bottom','bottompat');
    const segD=(x,y,a,b)=>{const dx=b[0]-a[0],dy=b[1]-a[1],L2=dx*dx+dy*dy||1,t=Math.max(0,Math.min(1,((x-a[0])*dx+(y-a[1])*dy)/L2)),ex=a[0]+t*dx-x,ey=a[1]+t*dy-y;return Math.sqrt(ex*ex+ey*ey);};
    const limbAt=(X,Y,s,e,wr,lower,sh)=>{const o=lower?e:s,q=lower?wr:e,ln=lower?Math.hypot(e[0]-s[0],e[1]-s[1]):0,L=Math.hypot(q[0]-o[0],q[1]-o[1])||1,dx=(q[0]-o[0])/L,dy=(q[1]-o[1])/L,px=X-o[0],py=Y-o[1];return [Math.round(px*dy-py*dx)+sh[0],Math.round(px*dx+py*dy+ln)+sh[1]];};
    const place=(B,T,X,Y,kind)=>{const lim=o=>({s:[B[o],B[o+1]],e:[B[o+2],B[o+3]],w:[B[o+4],B[o+5]],front:B[o+6]>0}),tb=B.slice(28,32),inT=X>=tb[0]-0.5&&X<=tb[2]+0.5&&Y>=tb[1]-0.5&&Y<=tb[3]+0.5;
      const pick=(set,R)=>{let best=null;for(const a of set){if(!a.front&&inT)continue;const d1=segD(X,Y,a.s,a.e),d2=segD(X,Y,a.e,a.w),dd=Math.min(d1,d2);if(dd<=R&&(!best||dd<best.d))best={d:dd,a,lower:d2<d1};}return best;};
      if(kind==='top'){const b=pick([lim(0),lim(7)],4.5);if(b)return ['arm',limbAt(X,Y,b.a.s,b.a.e,b.a.w,b.lower,[3,5])];}
      if(kind==='bottom'&&!inT){const b=pick([lim(14),lim(21)],5.5);if(b)return ['leg',limbAt(X,Y,b.a.s,b.a.e,b.a.w,b.lower,[0,3])];}
      let ty=Y-T[1];if(B[32]>0&&kind==='top'&&Y>B[32])ty-=1;if(kind==='bottom')ty+=1;return ['torso',[X-T[0],ty]];};
    const res={};for(const g of ['move','axe']){w.pat.top='__diag';w.pat.bottom='__diag';const D=await build(g);w.pat.top='';w.pat.bottom='';const P=await build(g);w.pat.top='plaid';delete w.pat.bottom;if(!D||!P){res[g]='not built';continue;}
      for(const cn of d.groups[g]){const C=d.clips[cn];if(!['idle','walk','run','axe'].includes(cn))continue;
        for(let k=0;k<d.facings.length;k++){const dir=d.facings[k];for(let f=0;f<C.n;f++){const T=c2TorsoAt(bd,cn,dir,f),M=c2TileMap(bd,cn,dir,f);if(!T||!M){res[cn+' '+dir+f]='no origin';continue;}const B=M.bones;
          const st={torso:[0,0,0,0],arm:[0,0,0,0],leg:[0,0,0,0],can:[0,0]};   // [changed, changed on its part's 2, cloth on a 2, of those changed]; can: [leg px changed, on the torso origin's 2]
          for(let y=0;y<F.fh;y++)for(let x=0;x<F.fw;x++){const i=(((C.row+k)*F.fh+y)*D.w+f*F.fw+x)*4,dd=D.px[i]!==P.px[i]||D.px[i+1]!==P.px[i+1]||D.px[i+2]!==P.px[i+2];
            const key=(P.px[i]<<16)|(P.px[i+1]<<8)|P.px[i+2],kind=P.px[i+3]===255?(RT.has(key)?'top':RB.has(key)?'bottom':null):null;if(!kind)continue;
            const [part,t]=place(B,T,x,y,kind),e=rows[((t[1]%16)+16)%16][((t[0]%16)+16)%16]==='2',S_=st[part];
            const kin=(xx,yy)=>{const j=(((C.row+k)*F.fh+yy)*D.w+f*F.fw+xx)*4,q=(P.px[j]<<16)|(P.px[j+1]<<8)|P.px[j+2];return P.px[j+3]===255&&(kind==='top'?RT:RB).has(q);};
            const elig=x>0&&y>0&&x<F.fw-1&&y<F.fh-1&&kin(x-1,y)&&kin(x+1,y)&&kin(x,y-1)&&kin(x,y+1);   // (its 4-neighbours the same cloth: the engine's rule lets the pattern change it)
            if(dd){S_[0]++;if(e)S_[1]++;}if(e&&elig){S_[2]++;if(dd)S_[3]++;}
            if(part==='leg'&&dd){st.can[0]++;if(rows[(((y-T[1]+1)%16)+16)%16][(((x-T[0])%16)+16)%16]==='2')st.can[1]++;}}
          res[cn+' '+dir+f]=st;}}}}
    delete WD_TILE.__diag;return JSON.stringify(res);})()`));
  const bad=[],can=[];let n=0;const tot={torso:[0,0,0,0],arm:[0,0,0,0],leg:[0,0,0,0]},cl=[0,0];
  for(const [k,st] of Object.entries(r)){if(typeof st!=='object'){bad.push(k+': '+st);continue;}n++;
    for(const p of ['torso','arm','leg']){const a=st[p];for(let j=0;j<4;j++)tot[p][j]+=a[j];if(a[0]>=4&&a[1]/a[0]<0.99)bad.push(`${k} ${p}: ${a[1]}/${a[0]} changed px on its part's 2`);}
    cl[0]+=st.can[0];cl[1]+=st.can[1];if(k.startsWith('walk')&&st.can[0]>=6&&st.can[1]/st.can[0]>=0.5)can.push(`${k}: ${st.can[1]}/${st.can[0]}`);}
  const recall=p=>tot[p][2]?tot[p][3]/tot[p][2]:0;
  ok('each part\'s tile is laid from its own anchor (the torso, each sleeve from its shoulder, each trouser leg from its hip; idle, walk, run, the axe; S W N E): every changed pixel on its part\'s 2',n>=100&&!bad.length&&tot.leg[0]>200&&tot.arm[0]>100,{frames:n,changed:{torso:tot.torso[0],arm:tot.arm[0],leg:tot.leg[0]},bad:bad.slice(0,6)});
  ok('the pattern reaches the cloth: of the cloth px on a 2 whose 4-neighbours are the same cloth, 95%+ changed per part (a px beside an outline, skin or another slot stays plain, so a garment\'s marks show)',recall('torso')>=0.95&&recall('arm')>=0.95&&recall('leg')>=0.95,{torso:recall('torso').toFixed(2),arm:recall('arm').toFixed(2),leg:recall('leg').toFixed(2)});
  ok('can-fail: the trouser legs read against the torso origin alone (round 1, the plaid sliding over the swinging legs) fail on the walk (precision under 0.5 in every walk frame)',can.length===0&&cl[0]>200,{legPx:cl[0],passing:can.slice(0,4)});
  ok('no page errors (?hd=1)',!A.errs.length,A.errs.slice(0,3));await A.ctx.close();
  const O=await open(b,'');
  const off=JSON.parse(await O.ev(`JSON.stringify({hook:typeof c2TorsoAt,pl2:!!(window.HD&&HD.pl2&&HD.on)})`));
  ok('without ?hd=1 the hook is absent and v2 is off (today\'s path)',off.hook==='undefined'&&!off.pl2,off);
  ok('no page errors (flag off)',!O.errs.length,O.errs.slice(0,3));await O.ctx.close();
  await b.close();console.log(fails?`${fails} FAILED`:'ALL PASS');process.exit(fails?1:0);})();
