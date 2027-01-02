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
  // (the tool groups made ahead in idle time, V2_PLAYER_QA.md B1, are paused: the checks collect every compose's plan through C2_DBG3 and read
  // them as the move group's)
  await pg.waitForTimeout(800);const ev=c=>pg.evaluate(c=>__game.ev(c),c);await ev(`S.hour=11;PL2.noPre=true;1`);return {ctx,pg,errs,ev};}
// (in the page) build a group with the look's current pattern, and copy its pixels out
const BUILD=`async function build(g){const w=S.look.w,t0=performance.now();while(performance.now()-t0<60000){const B=PL2.built.get('farmer|'+g);
    if(B&&B.sig===wdSig(w)+pl2Body(w)){const c=B.c,x=c.getContext('2d').getImageData(0,0,c.width,c.height).data;return {w:c.width,h:c.height,px:x};}
    pl2Get('farmer',w,g);await new Promise(r=>setTimeout(r,150));}return null;}`;
// (round 3's verdict: plaid and stripes shipped with ?hd=1) in the page with ?hd=1 alone: the default plaid shirt and striped trousers compose
// through round 3's plan and the dots do not; no navy band runs 4+ px along the silhouette beside its outline (the critic: side on the back
// strip read 4-5 px dark; can-fail C2_HUG_OFF); and a crossing of the plaid is darker than the band beside it (t364)
function R3SHIP(hugOff){return (async()=>{
  async function build(g){const w=S.look.w,t0=performance.now();while(performance.now()-t0<60000){const B=PL2.built.get('farmer|'+g);
      if(B&&B.sig===wdSig(w)+pl2Body(w)){const c=B.c,x=c.getContext('2d').getImageData(0,0,c.width,c.height).data;return {w:c.width,h:c.height,px:x};}
      pl2Get('farmer',w,g);await new Promise(r=>setTimeout(r,150));}return null;}
  const w=S.look.w,d=pl2D(),F=d.frame,fw=F.fw,fh=F.fh,sv={top:w.pat.top,bottom:w.pat.bottom},out={plans:{},runs:0,walkSide:0,longest:0,where:[],cross:[0,0]};
  const hx=c=>(c[0]<<16)|(c[1]<<8)|c[2],NV=new Set(wdRamp2('#2a3048','cloth').slice(1).map(hx)),OL=hx(wdRamp2(wdColD(w,'top'),'cloth')[0]);
  window.C2_HUG_OFF=hugOff?1:0;
  for(const [t,bt] of [['dots',''],['plaid','stripes']]){window.C2_DBG3=[];w.pat.top=t;w.pat.bottom=bt;PL2.built.delete('farmer|move');const D=await build('move');
    const pl=window.C2_DBG3;window.C2_DBG3=null;out.plans[t+'/'+bt]=[...new Set(pl.map(p=>p.name))];if(t!=='plaid'||!D)continue;
    for(const cn of ['idle','walk','run']){const C=d.clips[cn];for(let k=0;k<d.facings.length;k++)for(let f=0;f<C.n;f++){
      const at=(x,y)=>x<0||y<0||x>=fw||y>=fh?-1:(((C.row+k)*fh+y)*D.w+f*fw+x)*4,col=i=>i<0?-1:D.px[i+3]?hx([D.px[i],D.px[i+1],D.px[i+2]]):-2;
      const edge=(x,y)=>{const i=at(x,y);if(col(i)!==OL)return false;return [[1,0],[-1,0],[0,1],[0,-1]].some(([a,b])=>col(at(x+a,y+b))===-2);};   // (the shirt's outline beside the background)
      const hug=new Uint8Array(fw*fh);for(let y=0;y<fh;y++)for(let x=0;x<fw;x++){if(!NV.has(col(at(x,y))))continue;if([[1,0],[-1,0],[0,1],[0,-1]].some(([a,b])=>edge(x+a,y+b)))hug[y*fw+x]=1;}
      const seen=new Uint8Array(fw*fh);for(let i=0;i<fw*fh;i++){if(!hug[i]||seen[i])continue;let n=0;const st=[i];seen[i]=1;
        while(st.length){const j=st.pop();n++;const x=j%fw,y=(j/fw)|0;for(let b=-1;b<=1;b++)for(let a=-1;a<=1;a++){const xx=x+a,yy=y+b;if(xx<0||yy<0||xx>=fw||yy>=fh)continue;const q=yy*fw+xx;if(hug[q]&&!seen[q]){seen[q]=1;st.push(q);}}}
        if(n>=4){out.runs++;if(cn==='walk'&&/[EW]/.test(d.facings[k]))out.walkSide++;if(out.where.length<6)out.where.push(`${cn} ${d.facings[k]}${f}: ${n} px`);}out.longest=Math.max(out.longest,n);}}}
    // the crossings: each '4' of the plan on the torso beside a '2', both shown in the composite, lighter cloth only (the shade's step clamps)
    for(const P of pl){if(P.kind!=='top'||P.clip!=='idle')continue;const C=d.clips.idle,k=d.facings.indexOf(P.dir);P.frames.forEach((Fr,f)=>{if(!Fr)return;
      for(let i=0;i<fw*fh;i++){if(Fr.ch[i]!==52||Fr.part[i]!==0)continue;const x=i%fw,y=(i/fw)|0,j=(((C.row+k)*fh+y)*D.w+f*fw+x)*4,L=(D.px[j]*299+D.px[j+1]*587+D.px[j+2]*114)/1000;
        for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]]){const q=(y+b)*fw+x+a;if(Fr.ch[q]!==50||Fr.part[q]!==0)continue;const jj=(((C.row+k)*fh+y+b)*D.w+f*fw+x+a)*4,LB=(D.px[jj]*299+D.px[jj+1]*587+D.px[jj+2]*114)/1000;
          if(LB<40)continue;out.cross[1]++;if(L<LB-8)out.cross[0]++;break;}}});}}
  window.C2_HUG_OFF=0;w.pat.top=sv.top;w.pat.bottom=sv.bottom;PL2.built.delete('farmer|move');return JSON.stringify(out);})();}
// (round 3, in the page) the marks rule: the diagnostic tile on the default shirt and trousers, the move group composed plain, with the tile, and with
// the tile under round 2's rule (C2_MARKS_R2: the can-fail); each changed px read against its part's anchor, and the px beside an edge, a detail,
// skin and the placket counted
function R3MARKS(){return (async()=>{
  async function build(g){const w=S.look.w,t0=performance.now();while(performance.now()-t0<60000){const B=PL2.built.get('farmer|'+g);
      if(B&&B.sig===wdSig(w)+pl2Body(w)){const c=B.c,x=c.getContext('2d').getImageData(0,0,c.width,c.height).data;return {w:c.width,h:c.height,px:x};}
      pl2Get('farmer',w,g);await new Promise(r=>setTimeout(r,150));}return null;}
  const segD=(x,y,a,b)=>{const dx=b[0]-a[0],dy=b[1]-a[1],L2=dx*dx+dy*dy||1,t=Math.max(0,Math.min(1,((x-a[0])*dx+(y-a[1])*dy)/L2)),ex=a[0]+t*dx-x,ey=a[1]+t*dy-y;return Math.sqrt(ex*ex+ey*ey);};
  const limbAt=(X,Y,s,e,wr,lower,sh)=>{const o=lower?e:s,q=lower?wr:e,ln=lower?Math.hypot(e[0]-s[0],e[1]-s[1]):0,L=Math.hypot(q[0]-o[0],q[1]-o[1])||1,dx=(q[0]-o[0])/L,dy=(q[1]-o[1])/L,px=X-o[0],py=Y-o[1];return [Math.round(px*dy-py*dx)+sh[0],Math.round(px*dx+py*dy+ln)+sh[1]];};
  const w=S.look.w,d=pl2D(),bd=pl2Body(w),F=d.frame,fw=F.fw,fh=F.fh,rows=[];for(let y=0;y<16;y++){let s='';for(let x=0;x<16;x++)s+=((3*x+5*y)%7===0)?'2':'.';rows.push(s);}
  WD_TILE.__diag={label:'diag',rows};const hx=c=>(c[0]<<16)|(c[1]<<8)|c[2],keys=k=>new Set(wdRamp2(wdColD(w,k),'cloth').slice(1).map(hx)),KT=keys('top'),KB=keys('bottom');
  // (the steps where the pattern colour differs from the cloth's: the Auto pattern ramp clamps at the deep step)
  const diff=(k,pk)=>{const RR=wdRamp2(wdColD(w,k),'cloth'),c=wdCol(w,pk),PR=c?wdRamp2(c,'cloth'):wdShift2(RR,2);return new Set(RR.map((q,i)=>i>=1&&hx(q)!==hx(PR[i])?hx(q):-1));},DT=diff('top','toppat'),DB=diff('bottom','botpat');
  const sv={top:w.pat.top,bottom:w.pat.bottom},put=(t,b)=>{w.pat.top=t;w.pat.bottom=b;PL2.built.delete('farmer|move');};
  put('','');const P=await build('move');window.C2_DBG3=[];put('__diag','__diag');const D=await build('move');const plans=window.C2_DBG3;window.C2_DBG3=null;
  window.C2_MARKS_R2=1;put('__diag','__diag');const D2=await build('move');window.C2_MARKS_R2=0;put(sv.top,sv.bottom);delete WD_TILE.__diag;
  if(!P||!D||!D2||!plans.length)return JSON.stringify({err:'not built',plans:plans.length});
  const out={n:0,changed:0,rest:0,bad:[],edge:[0,0],edgeR2:[0,0],det:[0,0],pk:[0,0],restShoulder:0},N4=[[1,0],[-1,0],[0,1],[0,-1]];
  for(const pl of plans){const kind=pl.kind,K=kind==='top'?KT:KB,C=d.clips[pl.clip],k=d.facings.indexOf(pl.dir);if(!C||k<0)continue;
    pl.frames.forEach((Fr,f)=>{if(!Fr)return;const T=c2TorsoAt(bd,pl.clip,pl.dir,f),M=c2TileMap(bd,pl.clip,pl.dir,f);if(!T||!M)return;const B=M.bones;out.n++;
      const lim=o=>({s:[B[o],B[o+1]],e:[B[o+2],B[o+3]],w:[B[o+4],B[o+5]]}),LM=kind==='bottom'?[lim(14),lim(21)].map(a=>Object.assign(a,{sh:[0,3]})):[lim(0),lim(7)].map(a=>Object.assign(a,{sh:[3,5]}));
      const two=i=>{const x=i%fw,y=(i/fw)|0,p=Fr.part[i];let t;if(p>0){const A=LM[p-1];t=limbAt(x,y,A.s,A.e,A.w,segD(x,y,A.e,A.w)<segD(x,y,A.s,A.e),A.sh);}
        else t=[x-T[0],y-T[1]-(B[32]>0&&kind!=='bottom'&&y>B[32]?1:0)+(kind==='bottom'?1:0)];return rows[((t[1]%16)+16)%16][((t[0]%16)+16)%16]==='2';};
      const at=(x,y)=>x<0||y<0||x>=fw||y>=fh?-1:y*fw+x,cl=i=>i<0?0:Fr.cls[i];
      const det=i=>{const x=i%fw,y=(i/fw)|0,nb=N4.map(([a,c])=>at(x+a,y+c));if(nb.some(j=>cl(j)===3||cl(j)===4))return true;if(nb.some(j=>cl(j)===0))return false;
        const same=(a,c)=>cl(a)===1&&cl(c)===1&&Fr.part[a]===Fr.part[c];return same(nb[0],nb[1])||same(nb[2],nb[3]);};
      for(let i=0;i<fw*fh;i++){if(Fr.cls[i]!==1)continue;const x=i%fw,y=(i/fw)|0,ci=(((C.row+k)*fh+y)*D.w+f*fw+x)*4;
        if(P.px[ci+3]!==255||!K.has((P.px[ci]<<16)|(P.px[ci+1]<<8)|P.px[ci+2]))continue;   // (shown in the composite: no later layer over it)
        const ch=D.px[ci]!==P.px[ci]||D.px[ci+1]!==P.px[ci+1]||D.px[ci+2]!==P.px[ci+2],ch2=D2.px[ci]!==P.px[ci]||D2.px[ci+1]!==P.px[ci+1]||D2.px[ci+2]!==P.px[ci+2],t2=two(i);
        if(Fr.rest[i]){out.rest++;const A=LM[Fr.part[i]-1];if(A&&Math.hypot(x-A.s[0],y-A.s[1])<=4.5+1.5)out.restShoulder++;}
        if(ch){out.changed++;if(!Fr.rest[i]&&!t2&&out.bad.length<20)out.bad.push(`${pl.name} ${pl.clip} ${pl.dir}${f} (${x},${y}) part ${Fr.part[i]}`);}
        const nb=N4.map(([a,c])=>at(x+a,y+c)),skin=nb.some(j=>cl(j)===0||cl(j)===3||cl(j)===4),seam=nb.some(j=>cl(j)===1&&Fr.part[j]!==Fr.part[i]);
        if(nb.some(j=>cl(j)===3||cl(j)===4)){out.det[1]++;if(ch&&!Fr.rest[i])out.det[0]++;}
        if(Fr.zone[i]&&kind==='top'&&pl.dir==='S'){out.pk[1]++;if(ch)out.pk[0]++;}
        const edge=!skin&&!seam&&!Fr.zone[i]&&nb.some(j=>cl(j)===2)&&!nb.some(j=>cl(j)===2&&det(j));
        if(edge&&t2&&!Fr.rest[i]&&(kind==='top'?DT:DB).has((P.px[ci]<<16)|(P.px[ci+1]<<8)|P.px[ci+2])){out.edge[1]++;if(ch)out.edge[0]++;out.edgeR2[1]++;if(ch2)out.edgeR2[0]++;}}});}
  return JSON.stringify(out);})();}
// (round 3, in the page) the dots: the default shirt and trousers in dots, each body, the move group and the axe; a dot shown in a frame must still
// show in the next frame of its clip (the looping clips wrap) unless its place there is covered: under another layer, or within its radius of the bone of
// a part in front of its own (a front arm over the torso; another limb over a limb), its radius as the engine's (the sleeve's widest reach). r2: round 2's rule for the can-fail (C2_DOTS_R2)
function R3DOTS(r2,r3,r4){return (async()=>{
  async function build(g){const w=S.look.w,t0=performance.now();while(performance.now()-t0<60000){const B=PL2.built.get('farmer|'+g);
      if(B&&B.sig===wdSig(w)+pl2Body(w)){const c=B.c,x=c.getContext('2d').getImageData(0,0,c.width,c.height).data;return {w:c.width,h:c.height,px:x};}
      pl2Get('farmer',w,g);await new Promise(r=>setTimeout(r,150));}return null;}
  const segD=(x,y,a,b)=>{const dx=b[0]-a[0],dy=b[1]-a[1],L2=dx*dx+dy*dy||1,t=Math.max(0,Math.min(1,((x-a[0])*dx+(y-a[1])*dy)/L2)),ex=a[0]+t*dx-x,ey=a[1]+t*dy-y;return Math.sqrt(ex*ex+ey*ey);};
  const limbAt=(X,Y,s,e,wr,lower,sh)=>{const o=lower?e:s,q=lower?wr:e,ln=lower?Math.hypot(e[0]-s[0],e[1]-s[1]):0,L=Math.hypot(q[0]-o[0],q[1]-o[1])||1,dx=(q[0]-o[0])/L,dy=(q[1]-o[1])/L,px=X-o[0],py=Y-o[1];return [Math.round(px*dy-py*dx)+sh[0],Math.round(px*dx+py*dy+ln)+sh[1]];};
  const w=S.look.w,d=pl2D(),F=d.frame,fw=F.fw,fh=F.fh,sv={top:w.pat.top,bottom:w.pat.bottom,body:w.body};
  const keys=k=>new Set(wdRamp2(wdColD(w,k),'cloth').slice(1).map(c=>(c[0]<<16)|(c[1]<<8)|c[2]));const KT=keys('top'),KB=keys('bottom');
  const DOT=["oo......oo......","oo......oo......","................","................","....oo......oo..","....oo......oo..","................","................","oo......oo......","oo......oo......","................","................","....oo......oo..","....oo......oo..","................","................"];
  const isO=(u,v)=>DOT[((v%16)+16)%16][((u%16)+16)%16]==='o',res={pairs:0,cells:0,fail:[],iso:[],per:{},side:{},shape:[0,0],shapeBad:[]};window.C2_DOTS_R2=r2?1:0;window.C2_DOTS_R3=r3?1:0;window.C2_DOTS_R4=r4?1:0;window.C2_DOTS_ISO1=r3?{clip:'walk',dir:'E',bd:'m',f:4}:null;
  // (the lock) a sleeve's or a leg's dots, this test's copy: upright 2x2 stamps on the bone every 5 px from 3.5 px under the joint (a leg: two
  // half-dropped columns 1.5 px either side, the second from 6.5 px); a dot is the one whose place on the bone lies nearest
  const bonePt=(A,al)=>{const Lu=Math.hypot(A.e[0]-A.s[0],A.e[1]-A.s[1]),lo=al>Lu,o=lo?A.e:A.s,q=lo?A.w:A.e,L=Math.hypot(q[0]-o[0],q[1]-o[1])||1,ux=(q[0]-o[0])/L,uy=(q[1]-o[1])/L,t=lo?al-Lu:al;return [o[0]+ux*t,o[1]+uy*t,ux,uy];};
  const alAc=(A,x,y)=>{const Lu=Math.hypot(A.e[0]-A.s[0],A.e[1]-A.s[1]),pr=(o,q)=>{const L=Math.hypot(q[0]-o[0],q[1]-o[1])||1,ux=(q[0]-o[0])/L,uy=(q[1]-o[1])/L;return [(x-o[0])*ux+(y-o[1])*uy,(x-o[0])*uy-(y-o[1])*ux];};
    const lo=segD(x,y,A.e,A.w)<segD(x,y,A.s,A.e),r=lo?pr(A.e,A.w):pr(A.s,A.e);return [lo?Lu+r[0]:r[0],r[1]];};
  const LK2=(A,x,y)=>{const [al,ac]=alAc(A,x+0.5,y+0.5),col=A.arm?0:ac<0?0:1,b0=A.arm||!col?3.5:6.5;return 'S|'+col+'|'+Math.round((al-b0)/5);};
  for(const body of ['m','f']){gdSet(body,body);w.body=body;if(typeof applyLook==='function')applyLook();const bd=pl2Body(w);
    for(const g of ['move','axe']){w.pat.top='';w.pat.bottom='';PL2.built.delete('farmer|'+g);const P=await build(g);w.pat.top='dots';w.pat.bottom='dots';PL2.built.delete('farmer|'+g);const D=await build(g);
      if(!P||!D)return JSON.stringify({err:'not built',body,g});
      for(const cn of d.groups[g]){const C=d.clips[cn],loop=/^(idle|walk|run)$/.test(cn);if(!C)continue;
        for(let k=0;k<d.facings.length;k++){const dir=d.facings[k],fr=[];
          const BB=[...Array(C.n).keys()].map(f=>{const M=c2TileMap(bd,cn,dir,f);return M?M.bones:null;}),cnt=[0,0];BB.forEach(b=>{if(b){if(b[6]>0)cnt[0]++;if(b[13]>0)cnt[1]++;}});
          const nearA=/[WE]/.test(dir)&&!r4&&!r3&&!r2?(cnt[0]>=cnt[1]?0:1):-1,armOn=[0,1].map(a=>a===nearA||BB.every(b=>!b||b[a?13:6]>0));
          for(let f=0;f<C.n;f++){const T=c2TorsoAt(bd,cn,dir,f),M=c2TileMap(bd,cn,dir,f);if(!T||!M){fr.push(null);continue;}const B=M.bones;
            const lim=(o,sh,arm)=>({s:[B[o],B[o+1]],e:[B[o+2],B[o+3]],w:[B[o+4],B[o+5]],front:B[o+6]>0,sh,arm}),tb=B.slice(28,32);
            const parts={top:{LM:[lim(0,[3,5],1),lim(7,[3,5],1)],tv:y=>y-T[1]-(B[32]>0&&y>B[32]?1:0)},bottom:{LM:[lim(14,[0,3],0),lim(21,[0,3],0)],tv:y=>y-T[1]+1}};
            const at=(x,y)=>(((C.row+k)*fh+y)*D.w+f*fw+x)*4,kind=i=>{const q=(P.px[i]<<16)|(P.px[i+1]<<8)|P.px[i+2];return P.px[i+3]!==255?null:KT.has(q)?'top':KB.has(q)?'bottom':null;};
            const dots=new Map(),sp=new Map();   // cell -> px shown; a limb dot's px
            const cellOf=(kd,x,y)=>{const Pt=parts[kd],ld=Pt.LM.map(A=>Math.min(segD(x,y,A.s,A.e),segD(x,y,A.e,A.w)));
              const inB=x>=tb[0]-0.5&&x<=tb[2]+0.5&&y>=tb[1]-0.5&&y<=tb[3]+0.5,el=A=>A.arm?(A.front||!inB):!inB;   // (a limb only where the engine lets it: a back arm outside the torso's box, a leg under it)
              const tryL=()=>{let best=-1;Pt.LM.forEach((A,a)=>{if((el(A)||A.arm)&&ld[a]<=(A.arm?3:4.5)&&(best<0||ld[a]<ld[best]))best=a;});
                return best<0?null:kd+'|'+(best+1)+'|'+LK2(Pt.LM[best],x,y);};
              const tryT=()=>{const u=x-T[0],v=Pt.tv(y);return isO(u,v)?kd+'|0|'+Math.floor(u/2)+'|'+Math.floor(v/2):null;};
              const nearL=Pt.LM.some((A,a)=>(el(A)||A.arm)&&ld[a]<=(A.arm?3:4.5));return nearL?(tryL()||tryT()):tryT();};
            // the dots: clusters of changed px (8-connected); a cluster near the bone of an arm that carries its own dots, or of a leg, is that limb's
            // dot (its place on the bone names it), any other is the torso's (its tile names it)
            const chg=new Uint8Array(fw*fh);for(let y=0;y<fh;y++)for(let x=0;x<fw;x++){const i=at(x,y);if(kind(i)&&(D.px[i]!==P.px[i]||D.px[i+1]!==P.px[i+1]||D.px[i+2]!==P.px[i+2]))chg[y*fw+x]=1;}
            for(let j0=0;j0<fw*fh;j0++){if(chg[j0]!==1)continue;const q=[],st=[j0];chg[j0]=2;while(st.length){const j=st.pop(),x=j%fw,y=(j/fw)|0;q.push([x,y]);
                for(let b2=-1;b2<=1;b2++)for(let a2=-1;a2<=1;a2++){const xx=x+a2,yy=y+b2;if(xx<0||yy<0||xx>=fw||yy>=fh)continue;const jj=yy*fw+xx;if(chg[jj]===1){chg[jj]=2;st.push(jj);}}}
              const kd=kind(at(q[0][0],q[0][1])),Pt=parts[kd],cx=q.reduce((t,v)=>t+v[0],0)/q.length,cy=q.reduce((t,v)=>t+v[1],0)/q.length;let best=-1,bdist=1e9;
              const inB=cx>=tb[0]-0.5&&cx<=tb[2]+0.5&&cy>=tb[1]-0.5&&cy<=tb[3]+0.5;
              Pt.LM.forEach((A,a)=>{const on=A.arm?armOn[a]:!inB;const dd=Math.min(segD(cx,cy,A.s,A.e),segD(cx,cy,A.e,A.w));if(on&&dd<=(A.arm?3:4.5)&&dd<bdist){bdist=dd;best=a;}});
              let c=null;if(best>=0&&!r2&&!r3)c=kd+'|'+(best+1)+'|'+LK2(Pt.LM[best],cx-0.5,cy-0.5);
              else{for(const [x,y] of q){const u=x-T[0],v=Pt.tv(y);if(isO(u,v)){c=kd+'|0|'+Math.floor(u/2)+'|'+Math.floor(v/2);break;}}if(!c&&best>=0)c=kd+'|'+(best+1)+'|'+LK2(Pt.LM[best],cx-0.5,cy-0.5);}
              if(!c)continue;dots.set(c,(dots.get(c)||0)+q.length);if(c.includes('|S|')){const xs=q.map(v=>v[0]),ys=q.map(v=>v[1]),sq=q.length===4&&Math.max(...xs)-Math.min(...xs)===1&&Math.max(...ys)-Math.min(...ys)===1;
                if(!(c.startsWith('bottom|')&&q.length<4)){res.shape[sq?0:1]++;if(!sq&&res.shapeBad.length<400)res.shapeBad.push(`${body} ${g} ${cn} ${dir}${f} ${c} (${q.length} px)`);}}}
            // a cell's footprint in this frame, and whether each of its px is open (this garment's cloth, nothing in front of the cell's part)
            const foot=c=>{const [kd,ps,cu,cv]=c.split('|'),p=+ps,Pt=parts[kd],o=[],lc=cu+'|'+cv;
              if(p===0){for(let y=0;y<fh;y++){const v=Pt.tv(y);if(Math.floor(v/2)!==+cv)continue;for(const dx of [0,1]){const x=T[0]+2*+cu+dx;if(x>=0&&x<fw)o.push([x,y]);}}}
              else{const A=Pt.LM[p-1],[,col,nn]=lc.split('|').slice(0),cl=+cv.split('|')[0],n=+c.split('|').pop(),b0=A.arm||!cl?3.5:6.5,ac=A.arm?0:cl?1.5:-1.5;
                const [bx,by,ux,uy]=bonePt(A,b0+5*n),cx=Math.round(bx+uy*ac),cy=Math.round(by-ux*ac);   // (its place on the bone, a 5x5 box round it: the stamp and its pixel of give)
                for(let y=cy-2;y<=cy+2;y++)for(let x=cx-2;x<=cx+2;x++)if(x>=0&&y>=0&&x<fw&&y<fh)o.push([x,y]);}
              return o.map(([x,y])=>{const i=at(x,y),shown=kind(i)===kd&&(D.px[i]!==P.px[i]||D.px[i+1]!==P.px[i+1]||D.px[i+2]!==P.px[i+2]);
                let open=kind(i)===kd;if(open){const ld=Pt.LM.map(A=>Math.min(segD(x,y,A.s,A.e),segD(x,y,A.e,A.w)));
                  if(p===0)open=!Pt.LM.some((A,a)=>A.arm&&A.front&&ld[a]<=4.5);
                  else{const me=Pt.LM[p-1];open=!Pt.LM.some((A,a)=>a!==p-1&&ld[a]<=(A.arm?4.5:5.5))&&!(me.arm&&!me.front&&x>=tb[0]&&x<=tb[2]&&y>=tb[1]&&y<=tb[3]&&ld[p-1]>3.5);}}
                return {shown,open};});};
            fr.push({dots,foot});}
          const has=(F2,c)=>F2&&(F2.dots.has(c)||c.includes('|S|')&&F2.foot(c).some(q=>q.shown));   // (a limb's dot: shown anywhere in the box at its place)
          for(let f=0;f<C.n;f++){const A=fr[f];if(!A)continue;const pr=f>0?f-1:loop?C.n-1:-1,nx=f<C.n-1?f+1:loop?0:-1;
            for(const c of A.dots.keys())if(!(pr>=0&&pr!==f&&has(fr[pr],c))&&!(nx>=0&&nx!==f&&has(fr[nx],c)))res.iso.push(`${body} ${g} ${cn} ${dir}${f} ${c}`);
            if(/^(idle|walk|run)$/.test(cn)&&/[WE]/.test(dir)){const k2=body+' '+cn+' '+dir,cnt=[...A.dots.keys()].filter(c=>c.startsWith('top|')).length;res.side[k2]=Math.min(res.side[k2]===undefined?99:res.side[k2],cnt);}}
          let shown=0;for(let f=0;f<C.n;f++){const A=fr[f];if(!A)continue;shown+=A.dots.size;const g2=f+1<C.n?f+1:loop?0:-1;if(g2<0||g2===f||!fr[g2])continue;
            for(const c of A.dots.keys()){res.pairs++;const ft=fr[g2].foot(c);if(ft.some(q=>q.shown))continue;if(ft.filter(q=>q.open).length>=2)res.fail.push(`${body} ${g} ${cn} ${dir}${f}->${g2} ${c}`);}}
          res.cells+=shown;res.per[dir]=(res.per[dir]||0)+shown;}}}}
  window.C2_DOTS_R2=0;window.C2_DOTS_R3=0;window.C2_DOTS_R4=0;window.C2_DOTS_ISO1=null;gdSet(sv.body,sv.body);w.body=sv.body;w.pat.top=sv.top;w.pat.bottom=sv.bottom;if(typeof applyLook==='function')applyLook();
  return JSON.stringify(res);})();}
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
  const sh=JSON.parse(await A.ev(`(${R3SHIP.toString()})(false)`)),sc=JSON.parse(await A.ev(`(${R3SHIP.toString()})(true)`));
  ok('shipped with ?hd=1 alone: the plaid shirt, the striped trousers and the dotted shirt compose through round 3\'s plan (the marks rule; the dots locked at 6)',(sh.plans['plaid/stripes']||[]).includes('pl_top_shirt')&&(sh.plans['plaid/stripes']||[]).includes('pl_bottom_trousers')&&(sh.plans['dots/']||[]).includes('pl_top_shirt'),sh.plans);
  ok('shipped plaid: no navy band runs 4+ px along the silhouette beside its outline (idle, walk, run, S W N E: the back edge never reads 4-5 px dark)',sh.runs===0&&sh.longest>=1,{runs:sh.runs,longest:sh.longest,where:sh.where});
  ok('can-fail: with the 1 px gap off (C2_HUG_OFF) the band runs along the outline (the walk side on)',sc.runs>=3&&sc.walkSide>=1,{runs:sc.runs,walkSideOn:sc.walkSide,where:sc.where});
  ok('shipped plaid: a crossing is darker than the band beside it, 90%+ (idle S W N E, the lit cloth; t364)',sh.cross[1]>=40&&sh.cross[0]/sh.cross[1]>=0.9,{cross:sh.cross});
  ok('no page errors (?hd=1)',!A.errs.length,A.errs.slice(0,3));await A.ctx.close();
  // (batch 7 round 3, with ?pat2=1: the round 2 tiles, the marks rule and the dots, until the coordinator ships them) read from the game's own
  // composites. Which part a pixel belongs to is the engine's call (src/clothes2.js: the cloth joined to each limb's bone, the debug list
  // C2_DBG3); its place in that part's tile is recomputed here from the bone table, as above
  const Q=await open(b,'hd=1&pat2=1');
  const m=JSON.parse(await Q.ev(`(${R3MARKS.toString()})()`));
  if(m.err)ok('round 3: the marks composites built',false,m);else{
    ok('round 3 marks: every changed pixel lies on its part\'s 2 laid from that part\'s own anchor (or is a front arm\'s outline drawn back), shirt and trousers, the move group S W N E',m.n>=150&&m.bad.length===0&&m.changed>3000,{frames:m.n,changed:m.changed,restored:m.rest,bad:m.bad.slice(0,6)});
    ok('round 3 marks: the bands run out to the outline: of the cloth px beside the silhouette, the hem or an arm\'s contour that the tile marks, 95%+ changed (round 2 left them all plain: the rim)',m.edge[1]>=300&&m.edge[0]/m.edge[1]>=0.95,{edge:m.edge,share:(m.edge[0]/Math.max(1,m.edge[1])).toFixed(3)});
    ok('round 3 marks: plain beside skin and another slot, and in the placket band facing S (the buttons read); a restored outline never at the shoulder',m.det[0]===0&&m.det[1]>=200&&m.pk[0]===0&&m.pk[1]>=200&&m.restShoulder===0,{besideSkinOrSlot:m.det,placket:m.pk,restShoulder:m.restShoulder});
    ok('round 3 marks can-fail: round 2\'s rule (every px beside an outline plain) fails the outline share (under 0.5)',m.edgeR2[1]>=300&&m.edgeR2[0]/m.edgeR2[1]<0.5,{edgeR2:m.edgeR2});}
  const dt=JSON.parse(await Q.ev(`(${R3DOTS.toString()})(false,false,false)`));
  if(dt.err)ok('round 3: the dots composites built',false,dt);else{
    ok('round 3 dots: no dot comes and goes: a dot shown in a frame of a clip still shows in the next unless what lies in front covers it (shirt and trousers, both bodies, the move group and the axe, S W N E)',dt.pairs>=500&&dt.fail.length===0&&dt.cells>=500,{pairs:dt.pairs,dotsShown:dt.cells,perFacing:dt.per,fail:dt.fail.slice(0,6)});
    ok('round 4 dots: no dot shows in one isolated frame (neither frame beside it shows it; the walk, run and idle wrap), though nothing covers it',dt.iso.length===0,{isolated:dt.iso.length,first:dt.iso.slice(0,6)});
    ok('dots (the lock): side on every frame of the idle, the walk and the run shows 2 or more dots on the shirt (the near sleeve\'s own), both bodies, W and E',Object.keys(dt.side).length===12&&Object.values(dt.side).every(v=>v>=2),dt.side);
    ok('dots (the lock): every sleeve dot (and every whole trouser-leg dot) is an upright 2x2 in every frame: its shape never changes as the limb swings',dt.shape[0]>=300&&dt.shape[1]===0,{square:dt.shape[0],other:dt.shape[1],first:dt.shapeBad.slice(0,4)});
    const d4=JSON.parse(await Q.ev(`(${R3DOTS.toString()})(false,false,true)`));
    ok('dots (the lock) can-fail: round 4\'s dots, laid through the rotated sleeve, change shape (his walk E 3-5: a slash)',d4.shapeBad.some(x=>/^m move walk E[345] /.test(x)),{other:d4.shape[1],walkE:d4.shapeBad.filter(x=>/^m move walk E[345] /.test(x)).slice(0,4)});
    const d3=JSON.parse(await Q.ev(`(${R3DOTS.toString()})(false,true,false)`));
    ok('round 4 dots can-fail: round 3\'s dots with his walk E frame 4\'s dots hidden in frames 3 and 5 (the critic\'s flicker, shown in that frame only) count as isolated',d3.iso.some(x=>/^m move walk E4 /.test(x)),{isolated:d3.iso.length,walkE4:d3.iso.filter(x=>/^m move walk E4 /.test(x)),side:d3.side});
    const dc=JSON.parse(await Q.ev(`(${R3DOTS.toString()})(true,false,false)`));
    ok('round 3 dots can-fail: round 2\'s rule (each frame decided alone, the arm an edge in the 2 px margin) blinks (walk E: the hip dot)',dc.fail.length>=3&&dc.fail.some(x=>/ walk [EW]/.test(x)),{fail:dc.fail.length,walkSideOn:dc.fail.filter(x=>/ walk [EW]/.test(x)).slice(0,4),first:dc.fail.slice(0,3)});}
  ok('no page errors (?hd=1&pat2=1)',!Q.errs.length,Q.errs.slice(0,3));await Q.ctx.close();
  const O=await open(b,'');
  const off=JSON.parse(await O.ev(`JSON.stringify({hook:typeof c2TorsoAt,pl2:!!(window.HD&&HD.pl2&&HD.on)})`));
  ok('without ?hd=1 the hook is absent and v2 is off (today\'s path)',off.hook==='undefined'&&!off.pl2,off);
  ok('no page errors (flag off)',!O.errs.length,O.errs.slice(0,3));await O.ctx.close();
  await b.close();console.log(fails?`${fails} FAILED`:'ALL PASS');process.exit(fails?1:0);})();
