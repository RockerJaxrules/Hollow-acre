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
function R3DOTS(r2,r3){return (async()=>{
  async function build(g){const w=S.look.w,t0=performance.now();while(performance.now()-t0<60000){const B=PL2.built.get('farmer|'+g);
      if(B&&B.sig===wdSig(w)+pl2Body(w)){const c=B.c,x=c.getContext('2d').getImageData(0,0,c.width,c.height).data;return {w:c.width,h:c.height,px:x};}
      pl2Get('farmer',w,g);await new Promise(r=>setTimeout(r,150));}return null;}
  const segD=(x,y,a,b)=>{const dx=b[0]-a[0],dy=b[1]-a[1],L2=dx*dx+dy*dy||1,t=Math.max(0,Math.min(1,((x-a[0])*dx+(y-a[1])*dy)/L2)),ex=a[0]+t*dx-x,ey=a[1]+t*dy-y;return Math.sqrt(ex*ex+ey*ey);};
  const limbAt=(X,Y,s,e,wr,lower,sh)=>{const o=lower?e:s,q=lower?wr:e,ln=lower?Math.hypot(e[0]-s[0],e[1]-s[1]):0,L=Math.hypot(q[0]-o[0],q[1]-o[1])||1,dx=(q[0]-o[0])/L,dy=(q[1]-o[1])/L,px=X-o[0],py=Y-o[1];return [Math.round(px*dy-py*dx)+sh[0],Math.round(px*dx+py*dy+ln)+sh[1]];};
  const w=S.look.w,d=pl2D(),F=d.frame,fw=F.fw,fh=F.fh,sv={top:w.pat.top,bottom:w.pat.bottom,body:w.body};
  const keys=k=>new Set(wdRamp2(wdColD(w,k),'cloth').slice(1).map(c=>(c[0]<<16)|(c[1]<<8)|c[2]));const KT=keys('top'),KB=keys('bottom');
  const DOT=["oo......oo......","oo......oo......","................","................","....oo......oo..","....oo......oo..","................","................","oo......oo......","oo......oo......","................","................","....oo......oo..","....oo......oo..","................","................"];
  const isO=(u,v)=>DOT[((v%16)+16)%16][((u%16)+16)%16]==='o',res={pairs:0,cells:0,fail:[],iso:[],per:{},side:{}};window.C2_DOTS_R2=r2?1:0;window.C2_DOTS_R3=r3?1:0;window.C2_DOTS_ISO1=r3?{clip:'walk',dir:'E',bd:'m',f:4}:null;
  // (round 4) a sleeve's or a leg's own layout, this test's copy: one column of 2x2 dots on the bone, every 6 px along from 3 px under the joint
  const LK=(A,t)=>{const a=t[0]-A.sh[0],m=t[1]-A.sh[1]-3;return (a===-1||a===0)&&((m%6)+6)%6<=1?'L|'+Math.floor(m/6):null;};
  for(const body of ['m','f']){gdSet(body,body);w.body=body;if(typeof applyLook==='function')applyLook();const bd=pl2Body(w);
    for(const g of ['move','axe']){w.pat.top='';w.pat.bottom='';PL2.built.delete('farmer|'+g);const P=await build(g);w.pat.top='dots';w.pat.bottom='dots';PL2.built.delete('farmer|'+g);const D=await build(g);
      if(!P||!D)return JSON.stringify({err:'not built',body,g});
      for(const cn of d.groups[g]){const C=d.clips[cn],loop=/^(idle|walk|run)$/.test(cn);if(!C)continue;
        for(let k=0;k<d.facings.length;k++){const dir=d.facings[k],fr=[];
          for(let f=0;f<C.n;f++){const T=c2TorsoAt(bd,cn,dir,f),M=c2TileMap(bd,cn,dir,f);if(!T||!M){fr.push(null);continue;}const B=M.bones;
            const lim=(o,sh,arm)=>({s:[B[o],B[o+1]],e:[B[o+2],B[o+3]],w:[B[o+4],B[o+5]],front:B[o+6]>0,sh,arm}),tb=B.slice(28,32);
            const parts={top:{LM:[lim(0,[3,5],1),lim(7,[3,5],1)],tv:y=>y-T[1]-(B[32]>0&&y>B[32]?1:0)},bottom:{LM:[lim(14,[0,3],0),lim(21,[0,3],0)],tv:y=>y-T[1]+1}};
            const at=(x,y)=>(((C.row+k)*fh+y)*D.w+f*fw+x)*4,kind=i=>{const q=(P.px[i]<<16)|(P.px[i+1]<<8)|P.px[i+2];return P.px[i+3]!==255?null:KT.has(q)?'top':KB.has(q)?'bottom':null;};
            const dots=new Map();   // cell -> px shown
            const cellOf=(kd,x,y)=>{const Pt=parts[kd],ld=Pt.LM.map(A=>Math.min(segD(x,y,A.s,A.e),segD(x,y,A.e,A.w)));
              const inB=x>=tb[0]-0.5&&x<=tb[2]+0.5&&y>=tb[1]-0.5&&y<=tb[3]+0.5,el=A=>A.arm?(A.front||!inB):!inB;   // (a limb only where the engine lets it: a back arm outside the torso's box, a leg under it)
              const tryL=()=>{let best=-1;Pt.LM.forEach((A,a)=>{if(el(A)&&ld[a]<=(A.arm?4.5:5.5)){const t=limbAt(x,y,A.s,A.e,A.w,segD(x,y,A.e,A.w)<segD(x,y,A.s,A.e),A.sh);if(LK(A,t)&&(best<0||ld[a]<ld[best]))best=a;}});
                if(best<0)return null;const A=Pt.LM[best],t=limbAt(x,y,A.s,A.e,A.w,segD(x,y,A.e,A.w)<segD(x,y,A.s,A.e),A.sh);return kd+'|'+(best+1)+'|'+LK(A,t);};
              const tryT=()=>{const u=x-T[0],v=Pt.tv(y);return isO(u,v)?kd+'|0|'+Math.floor(u/2)+'|'+Math.floor(v/2):null;};
              const nearL=Pt.LM.some((A,a)=>el(A)&&ld[a]<=(A.arm?3.5:4.5));return nearL?(tryL()||tryT()):(tryT()||tryL());};
            for(let y=0;y<fh;y++)for(let x=0;x<fw;x++){const i=at(x,y),kd=kind(i);if(!kd)continue;if(D.px[i]===P.px[i]&&D.px[i+1]===P.px[i+1]&&D.px[i+2]===P.px[i+2])continue;
              const c=cellOf(kd,x,y);if(c)dots.set(c,(dots.get(c)||0)+1);}
            // a cell's footprint in this frame, and whether each of its px is open (this garment's cloth, nothing in front of the cell's part)
            const foot=c=>{const [kd,ps,cu,cv]=c.split('|'),p=+ps,Pt=parts[kd],o=[],lc=cu+'|'+cv;
              if(p===0){for(let y=0;y<fh;y++){const v=Pt.tv(y);if(Math.floor(v/2)!==+cv)continue;for(const dx of [0,1]){const x=T[0]+2*+cu+dx;if(x>=0&&x<fw)o.push([x,y]);}}}
              else{const A=Pt.LM[p-1];for(let y=0;y<fh;y++)for(let x=0;x<fw;x++){const d1=segD(x,y,A.s,A.e),d2=segD(x,y,A.e,A.w);if(Math.min(d1,d2)>(A.arm?4.5:5.5)+3)continue;
                const t=limbAt(x,y,A.s,A.e,A.w,d2<d1,A.sh);if(LK(A,t)===lc)o.push([x,y]);}}
              return o.map(([x,y])=>{const i=at(x,y),shown=kind(i)===kd&&(D.px[i]!==P.px[i]||D.px[i+1]!==P.px[i+1]||D.px[i+2]!==P.px[i+2]);
                let open=kind(i)===kd;if(open){const ld=Pt.LM.map(A=>Math.min(segD(x,y,A.s,A.e),segD(x,y,A.e,A.w)));
                  if(p===0)open=!Pt.LM.some((A,a)=>A.arm&&A.front&&ld[a]<=4.5);
                  else{const me=Pt.LM[p-1];open=!Pt.LM.some((A,a)=>a!==p-1&&ld[a]<=(A.arm?4.5:5.5))&&!(me.arm&&!me.front&&x>=tb[0]&&x<=tb[2]&&y>=tb[1]&&y<=tb[3]&&ld[p-1]>3.5);}}
                return {shown,open};});};
            fr.push({dots,foot});}
          for(let f=0;f<C.n;f++){const A=fr[f];if(!A)continue;const pr=f>0?f-1:loop?C.n-1:-1,nx=f<C.n-1?f+1:loop?0:-1;
            for(const c of A.dots.keys())if(!(pr>=0&&pr!==f&&fr[pr]&&fr[pr].dots.has(c))&&!(nx>=0&&nx!==f&&fr[nx]&&fr[nx].dots.has(c)))res.iso.push(`${body} ${g} ${cn} ${dir}${f} ${c}`);
            if(cn==='idle'&&/[WE]/.test(dir)){const k2=body+' '+dir,cnt=[...A.dots.keys()].filter(c=>c.startsWith('top|')).length;res.side[k2]=Math.min(res.side[k2]===undefined?99:res.side[k2],cnt);}}
          let shown=0;for(let f=0;f<C.n;f++){const A=fr[f];if(!A)continue;shown+=A.dots.size;const g2=f+1<C.n?f+1:loop?0:-1;if(g2<0||g2===f||!fr[g2])continue;
            for(const c of A.dots.keys()){res.pairs++;const ft=fr[g2].foot(c);if(ft.some(q=>q.shown))continue;if(ft.filter(q=>q.open).length>=2)res.fail.push(`${body} ${g} ${cn} ${dir}${f}->${g2} ${c}`);}}
          res.cells+=shown;res.per[dir]=(res.per[dir]||0)+shown;}}}}
  window.C2_DOTS_R2=0;window.C2_DOTS_R3=0;window.C2_DOTS_ISO1=null;gdSet(sv.body,sv.body);w.body=sv.body;w.pat.top=sv.top;w.pat.bottom=sv.bottom;if(typeof applyLook==='function')applyLook();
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
  ok('shipped with ?hd=1 alone: the plaid shirt and the striped trousers compose through round 3\'s plan (the marks rule), the dots do not (round 4 behind ?pat2=1)',(sh.plans['plaid/stripes']||[]).includes('pl_top_shirt')&&(sh.plans['plaid/stripes']||[]).includes('pl_bottom_trousers')&&(sh.plans['dots/']||[]).length===0,sh.plans);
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
  const dt=JSON.parse(await Q.ev(`(${R3DOTS.toString()})(false,false)`));
  if(dt.err)ok('round 3: the dots composites built',false,dt);else{
    ok('round 3 dots: no dot comes and goes: a dot shown in a frame of a clip still shows in the next unless what lies in front covers it (shirt and trousers, both bodies, the move group and the axe, S W N E)',dt.pairs>=500&&dt.fail.length===0&&dt.cells>=500,{pairs:dt.pairs,dotsShown:dt.cells,perFacing:dt.per,fail:dt.fail.slice(0,6)});
    ok('round 4 dots: no dot shows in one isolated frame (neither frame beside it shows it; the walk, run and idle wrap), though nothing covers it',dt.iso.length===0,{isolated:dt.iso.length,first:dt.iso.slice(0,6)});
    ok('round 4 dots: side on at idle every frame shows 2 or more dots on the shirt (the near sleeve\'s own column), both bodies, W and E',Object.keys(dt.side).length===4&&Object.values(dt.side).every(v=>v>=2),dt.side);
    const d3=JSON.parse(await Q.ev(`(${R3DOTS.toString()})(false,true)`));
    ok('round 4 dots can-fail: round 3\'s dots with his walk E frame 4\'s dots hidden in frames 3 and 5 (the critic\'s flicker, shown in that frame only) count as isolated',d3.iso.some(x=>/^m move walk E4 /.test(x)),{isolated:d3.iso.length,walkE4:d3.iso.filter(x=>/^m move walk E4 /.test(x)),side:d3.side});
    const dc=JSON.parse(await Q.ev(`(${R3DOTS.toString()})(true,false)`));
    ok('round 3 dots can-fail: round 2\'s rule (each frame decided alone, the arm an edge in the 2 px margin) blinks (walk E: the hip dot)',dc.fail.length>=3&&dc.fail.some(x=>/ walk [EW]/.test(x)),{fail:dc.fail.length,walkSideOn:dc.fail.filter(x=>/ walk [EW]/.test(x)).slice(0,4),first:dc.fail.slice(0,3)});}
  ok('no page errors (?hd=1&pat2=1)',!Q.errs.length,Q.errs.slice(0,3));await Q.ctx.close();
  const O=await open(b,'');
  const off=JSON.parse(await O.ev(`JSON.stringify({hook:typeof c2TorsoAt,pl2:!!(window.HD&&HD.pl2&&HD.on)})`));
  ok('without ?hd=1 the hook is absent and v2 is off (today\'s path)',off.hook==='undefined'&&!off.pl2,off);
  ok('no page errors (flag off)',!O.errs.length,O.errs.slice(0,3));await O.ctx.close();
  await b.close();console.log(fails?`${fails} FAILED`:'ALL PASS');process.exit(fails?1:0);})();
