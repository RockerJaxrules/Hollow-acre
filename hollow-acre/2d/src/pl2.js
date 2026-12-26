/* ================= the player sheet v2 (tools/art2x/PIPELINE.md §10), only with ?hd=1. The clips, their timings, hit frames and
   hand points come from the data (index.json's pl2, which hd_index.py copies from pl2.json); every clip is drawn in all four facings,
   and a tool is drawn frame by frame from its own sheet, its back part behind the body and its front part in front.
   A look is drawn from v2 only where every layer it wears has a v2 sheet with the clip being drawn (?pl2=1 forces it and leaves out
   the layers not drawn yet, so the bodies can be judged in the game before the clothes are redrawn). Anywhere else, and while a
   sheet loads or a group is composed, today's path draws, and without ?hd=1 none of this runs. ================= */
const PL2={force:false,built:new Map(),pend:{},tools:new Map(),grp:new Map(),peers:{},ph:0,hurt:null,rel:null,cur:null,hand:null,front:null,jolted:null,trace:null,log:null};
try{PL2.force=new URLSearchParams(location.search).get('pl2')==='1';}catch(e){}
const PL2_R0=200;   // the row numbers the composer is given for a v2 clip's four rows (it keeps each row's facing in WD_ROWDIR)
// (each 1x-sized quarter's compose also names its 2x pixel phase, q, and the clip, so a pattern tile can be laid at v2's own pixels from the
// frame's torso origin: src/clothes2.js gives the composer o.tile2, CLOTHES2.md batch 7)
const PL2_ANIM={hoe:'hoe',pick:'pick',axe:'axe',water:'can',plant:'reach',grab:'reach',slash:'reach',scythe:'reach'};
const PL2_WPN={club:1,sickle:1,machete:1,blade:1};   // the weapons, drawn on the one-handed strike clip
function pl2D(){const d=HD.on&&HD.k>1?HD.pl2:null;return d&&d.clips&&d.groups&&d.sheets&&d.facings?d:null;}
const pl2Src=e=>e.pack&&e.pack.src?e.pack.src:e.src;
const pl2Body=w=>wdBodyOf(w)||'m';
// ---- timing: a loop plays its ms; a one-shot is scaled to the game's dur, all frames alike
const pl2Tot=C=>C._t||(C._t=C.ms.reduce((a,b)=>a+b,0));
function pl2At(C,ms){for(let i=0;i<C.n;i++){ms-=C.ms[i];if(ms<0)return i;}return C.n-1;}
function pl2Once(C,k){return pl2At(C,Math.max(0,Math.min(.9999,k))*pl2Tot(C));}
function pl2Loop(C,s){const T=pl2Tot(C),n=Math.floor(s*1000/T),f=pl2At(C,s*1000-n*T);return C.blink!=null&&f===C.blink&&n%3?0:f;}   // (the blink one loop in three)
function pl2HitK(C){if(C.hit==null)return null;let t=0;for(let i=0;i<C.hit;i++)t+=C.ms[i];return t/pl2Tot(C);}
// ---- which layers a look wears, and which have v2 art
function pl2Layers(w){const out=[],seen=new Set();for(const L of wdLayers(w,'')){if(L.kind==='toolf'||seen.has(L.name))continue;seen.add(L.name);
    const raw=L.kind==='under'&&L.e?L.e.layer+'_u':L.e&&L.e.layer?L.e.layer:L.name;out.push({L,id:raw.replace(/^pl_/,'')});}return out;}
// a hairstyle or beard with no v2 sheet of its own yet is drawn from the v2 sheets of the style it stands for in older builds (its item's legacy:
// the undercut the short cut's, the mutton chops the full beard's), group by group, until spr/hd/index.json lists its own sheet: then that one
// (keyed on what the index lists, so the real sheets take over with no change here)
const PL2_LEG={hair:'style',beard:'beard'};
function pl2Stand(L,g,bd){const k=PL2_LEG[L.kind],e=L.e,id=k&&e&&e.legacy&&e.legacy[k];if(!id||id===e.id||typeof wdItem!=='function')return null;
  const s=wdItem(L.kind,id);if(!s||!s.layer)return null;const n='pl2_'+s.layer.replace(/^pl_/,'')+(g==='move'?'':'_'+g)+'_'+bd;return pl2D().sheets[n]?n:null;}
function pl2Group(w,g){const d=pl2D(),bd=pl2Body(w),k=wdSig(w)+'|'+bd+'|'+g;let G=PL2.grp.get(k);if(G)return G;G={hl:[],all:true,bad:false};
  for(const {L,id} of pl2Layers(w)){let n='pl2_'+id+(g==='move'?'':'_'+g)+'_'+bd,e=d.sheets[n];if(!e){const s=pl2Stand(L,g,bd);if(s){n=s;e=d.sheets[s];}}
    if(e&&HD.bad[pl2Src(e)])G.bad=true;
    if(e&&e.group===g&&!HD.bad[pl2Src(e)])G.hl.push({name:L.name,n,e,base:L.kind==='base'});else G.all=false;}
  if(PL2.grp.size>64)PL2.grp.clear();PL2.grp.set(k,G);return G;}
// a look one of whose v2 sheets would not load: today's real 1x player, whole (every clip), as without ?hd=1, until it is asked for again
function pl2Bad(w){const d=pl2D();return !!d&&Object.keys(d.groups).some(g=>pl2Group(w,g).bad);}
// drawn from v2: every layer has the clip (forced: the body has it)
function pl2Ok(w,c){const d=pl2D(),C=d&&d.clips[c];if(!C||!w)return false;const G=pl2Group(w,C.group);if(!G.hl.length)return false;
  return PL2.force?G.hl.some(x=>x.base&&x.e.clips.includes(c)):G.all&&G.hl.every(x=>x.e.clips.includes(c))&&!pl2Bad(w);}
// ---- the face on v2 frames (PIPELINE.md 10.3). pl2.json gives each frame's face points: the eye line's middle, each eye's middle
// and the mouth's (none facing N). While a group's base is composed, the eye boxes and the mouth are found in the base's own pixels
// around those points (the eyes are drawn in the eye ramp, the mouth in the skin's step 1), as the 2x path reads its face (wdFace2);
// a frame whose eyes don't show there (a blink, a hand over the face) keeps its points and is drawn shut. From them: the face items'
// anchor (as wdAnc2 does, onto the 1x face of the same facing), the fear face (fear378.js), the breath. Kept per body, clip, facing
// and frame (PL2.face); the across and down spacing per body, from the idle frame facing you (PL2.scale).
PL2.face=new Map();PL2.scale={};PL2.ref={};
function pl2Feat(a,W2,fx,fy,face,front){const d=pl2D(),FW=d.frame.fw,FH=d.frame.fh,E=new Set(lookRamp(LOOK_BASE.eye).map(wdKey));
  const ex=face.eyes&&face.eyes.length?face.eyes:[face.eye],xs=ex.map(q=>q[0]);let e2=null,m2=null;
  const wx0=Math.max(0,Math.floor(Math.min(...xs)-8)),wx1=Math.min(FW-1,Math.ceil(Math.max(...xs)+8)),wy0=Math.max(0,Math.floor(face.eye[1]-7)),wy1=Math.min(FH-1,Math.ceil(face.eye[1]+7));
  const cols=new Map();let y0=1e9,y1=-1;
  for(let y=wy0;y<=wy1;y++)for(let x=wx0;x<=wx1;x++){const i=((fy+y)*W2+fx+x)*4;if(a[i+3]&&E.has((a[i]<<16)|(a[i+1]<<8)|a[i+2])){const b=cols.get(x)||[1e9,-1];b[0]=Math.min(b[0],y);b[1]=Math.max(b[1],y);cols.set(x,b);y0=Math.min(y0,y);y1=Math.max(y1,y);}}
  if(cols.size){const xk=[...cols.keys()].sort((p,q)=>p-q),boxes=[];for(const x of xk){const b=boxes[boxes.length-1],v=cols.get(x);if(b&&x-b.x1<=4){b.x1=x;b.y0=Math.min(b.y0,v[0]);b.y1=Math.max(b.y1,v[1]);}else boxes.push({x0:x,x1:x,y0:v[0],y1:v[1]});}
    if(!front||boxes.length>=2)e2={x0:xk[0],x1:xk[xk.length-1],y0,y1,boxes};}   // (facing you, both eyes or neither)
  if(front&&face.mouth){const SK=new Set([wdKey(lookRamp(LOOK_BASE.skin)[1]),wdKey(wdRamp2(LOOK_BASE.skin,'skin')[1])]);let n=0,sy=0,mx0=1e9,mx1=-1;
    for(let y=Math.max(0,Math.floor(face.mouth[1]-3));y<=Math.min(FH-1,Math.ceil(face.mouth[1]+3));y++)for(let x=Math.max(0,Math.floor(face.mouth[0]-6));x<=Math.min(FW-1,Math.ceil(face.mouth[0]+6));x++){
      const i=((fy+y)*W2+fx+x)*4;if(a[i+3]&&SK.has((a[i]<<16)|(a[i+1]<<8)|a[i+2])){n++;sy+=y;mx0=Math.min(mx0,x);mx1=Math.max(mx1,x);}}
    if(n)m2={y:sy/n,x0:mx0,x1:mx1};}
  return {e2,m2,front,face};}
// the 1x face of the same facing (the idle frame): its anchor and its eyes and mouth, which the face items are drawn against
function pl2Ref(bd,dir){const k=bd+'|'+dir;if(PL2.ref[k])return PL2.ref[k];const w=wdCtxW(),BL=w&&wdLayers(w,'').find(L=>L.kind==='base'),r=SPR.farmer&&SPR.farmer.clips&&SPR.farmer.clips.idle&&SPR.farmer.clips.idle[dir];
  if(!BL||!r)return null;const F=wdFace2(BL,'',r[0])[0];if(!F||!F.e1||!F.B)return null;return PL2.ref[k]={B:F.B,e1:F.e1,m1:F.m1};}
const pl2Clamp=v=>Math.max(1,Math.min(2,v));
// the face items' anchor for a v2 frame: [x, y, sx, sy] in the frame (wardrobe378 wdAnc2's form), from the eyes found or, shut, the points
function pl2Anc(F,R,sc){const [sx,sy0]=sc,e1=R.e1,B=R.B,e2=F.e2,face=F.face;
  if(e2){const sy=F.m2&&R.m1&&R.m1.y>e1.y0?pl2Clamp((F.m2.y-e2.y0)/(R.m1.y-e1.y0)):sy0;
    return [F.front?(e2.x0+e2.x1+1)/2-1-sx/2+sx*(B[0]+1-(e1.x0+e1.x1+1)/2):e2.x0-sx*(e1.x0-B[0]),e2.y0-sy*(e1.y0-B[1]),sx,sy];}
  const ex=F.front?face.eye[0]:((face.eyes&&face.eyes[0])||face.eye)[0],cx1=(e1.x0+e1.x1+1)/2,cy1=(e1.y0+e1.y1+1)/2;
  return [ex-1-sx*(cx1-.5-B[0]),face.eye[1]-1-sy0*(cy1-.5-B[1]),sx,sy0];}
const pl2FaceKey=(bd,clip,dir,f)=>bd+'|'+clip+'|'+dir+'|'+f;
// ---- composing: a look's sheet for one group, built the first time it is wanted (its layer sheets fetched, composed, let go).
// Each clip's four rows go through wardrobe378's composer (the slot recolouring, the dyes, the hat's cut), split into their
// four pixel phases as the 2x path does. The face items go on the base (on its v2 anchors, above), under what's drawn over it.
// fresh: only this look's own build (a swing never starts on the build before, W1); without it, while a changed look is composed the one
// before stays (no flash of today's art). The sheets are held until the compose is done (hdHold: B2), and a compose is cached only when every
// one of them is in; otherwise nothing is kept and the next call composes it again
function pl2Get(who,w,g,fresh){const G=pl2Group(w,g);if(!G.hl.length)return null;const key=who+'|'+g,sig=wdSig(w)+pl2Body(w),names=G.hl.map(x=>x.n).join();
  const B=PL2.built.get(key);if(B&&B.sig===sig&&B.names===names)return B.c;
  const pk=sig+'|'+names,was=B&&!fresh?B.c:null;if(PL2.pend[key]===pk)return was;PL2.pend[key]=pk;
  const srcs=[...new Set(G.hl.map(x=>pl2Src(x.e)))];
  hdHold(srcs).then(()=>{try{if(PL2.pend[key]!==pk)return;delete PL2.pend[key];
      if(srcs.some(s=>HD.bad[s])){PL2.grp.clear();return;}   // (a sheet that won't load: the look is planned again without it)
      if(srcs.some(s=>!(HD.img[s]&&HD.img[s].width)))return;
      try{const c=pl2Compose(w,g,G.hl);if(c)PL2.built.set(key,{sig,names,c});}catch(e){console.error&&console.error('pl2',e);}}
    finally{hdDrop(srcs,WDH.keep);}});
  return was;}
// a row of a v2 sheet, whole (a packed copy put back frame by frame), drawn at (dx,dy)
function pl2Row(g,im,e,r,n,FW,FH,dx,dy){if(e.pack&&e.pack.box){const b=e.pack.box[r];if(!b)return;const [x0,y0,w,h,ay]=b;for(let f=0;f<n;f++)g.drawImage(im,f*w,ay,w,h,dx+f*FW+x0,dy+y0,w,h);}
  else g.drawImage(im,0,r*FH,n*FW,FH,dx,dy,n*FW,FH);}
function pl2Compose(w,g,hl){const d=pl2D(),F=d.frame,nF=d.facings.length,CL=d.groups[g].map(c=>d.clips[c]).filter(Boolean);
  if(F.fw!==WD_FW*2||F.fh!==WD_FH*2||!CL.length)return null;
  const ncol=Math.max(...CL.map(C=>C.n)),nrow=Math.max(...CL.map(C=>C.row+nF)),c=wdCanvas(ncol*F.fw,nrow*F.fh),cg=c.getContext('2d');
  const W=ncol*WD_FW,H=nF*WD_FH,W2=W*2,H2=H*2,scr=wdCanvas(W2,H2),sg=scr.getContext('2d',{willReadFrequently:true});
  WDH.ctx={w};const bd=pl2Body(w),items=WDF_ORDER.some(p=>w.it[p]&&WDF[p+':'+w.it[p]]),bi=wdLayers(w,'').findIndex(L=>L.kind==='base');
  const weave=(A,O,q)=>{const dx=q&1,dy=q>>1;for(let y=0;y<H;y++)for(let X=0;X<W;X++){const i=(y*W+X)*4,j=((y*2+dy)*W2+X*2+dx)*4;O[j]=A[i];O[j+1]=A[i+1];O[j+2]=A[i+2];O[j+3]=A[i+3];}};
  const unweave=(O,A,q)=>{const dx=q&1,dy=q>>1;for(let y=0;y<H;y++)for(let X=0;X<W;X++){const i=(y*W+X)*4,j=((y*2+dy)*W2+X*2+dx)*4;A[i]=O[j];A[i+1]=O[j+1];A[i+2]=O[j+2];A[i+3]=O[j+3];}};
  try{for(const cn of d.groups[g]){const C=d.clips[cn];if(!C)continue;const src=[{},{},{},{}],full={};let base=null;   // (full: each layer's clip at v2's own pixels, for the v2 tile path's neighbour tests, batch 7 round 2)
      for(const x of hl){if(!x.e.clips.includes(cn))continue;const im=HD.img[pl2Src(x.e)];if(!im||!im.width)continue;
        sg.clearRect(0,0,W2,H2);for(let i=0;i<nF;i++)pl2Row(sg,im,x.e,C.row+i,C.n,F.fw,F.fh,0,i*F.fh);
        const s=sg.getImageData(0,0,W2,H2).data;if(x.base)base=s.slice();full[x.name]=s;
        for(let q=0;q<4;q++){const dx=q&1,dy=q>>1,o=new Uint8ClampedArray(W*H*4);
          for(let y=0;y<H;y++)for(let X=0;X<W;X++){const i=((y*2+dy)*W2+X*2+dx)*4,j=(y*W+X)*4;o[j]=s[i];o[j+1]=s[i+1];o[j+2]=s[i+2];o[j+3]=s[i+3];}
          src[q][x.name]={im:{width:W,height:H,__px:o},sx:0,sy:0};}}
      for(let i=0;i<nF;i++)WD_ROWDIR[PL2_R0+i]=d.facings[i];
      // the face read from the base, frame by frame, around its points
      if(base)for(let i=0;i<nF;i++){const dir=d.facings[i];for(let f=0;f<C.n;f++){const pt=pl2Pt(bd,cn,dir,f),face=pt&&pt.face;if(!face||!face.eye)continue;
          const Fe=pl2Feat(base,W2,f*F.fw,i*F.fh,face,dir==='S');PL2.face.set(pl2FaceKey(bd,cn,dir,f),Fe);
          if(cn==='idle'&&dir==='S'&&f===0&&Fe.e2){const R=pl2Ref(bd,'S');if(R){const e1=R.e1,e2=Fe.e2;PL2.scale[bd]=[pl2Clamp((e2.x1-e2.x0+1)/(e1.x1-e1.x0+1)),Fe.m2&&R.m1?pl2Clamp((Fe.m2.y-e2.y0)/Math.max(1,R.m1.y-e1.y0)):2];}}}}
      const out=new ImageData(W2,H2);
      if(items&&base&&bi>=0){
        // the body and what lies under it; the face painted on it at 2x on its v2 anchors; then the rest over it
        const A4=[0,1,2,3].map(()=>new Uint8ClampedArray(W*H*4));
        for(let q=0;q<4;q++){wdComposeRows(w,'',PL2_R0,PL2_R0+nF,A4[q],null,{w:W,src:src[q],full,noFace:true,v2:true,q:[q&1,q>>1],clip:cn,lay:(L,li)=>li<=bi});weave(A4[q],out.data,q);}
        const sc=PL2.scale[bd]||[2,2],at=(row,col)=>{const dir=d.facings[row-PL2_R0],Fe=col<C.n&&PL2.face.get(pl2FaceKey(bd,cn,dir,col)),R=Fe&&pl2Ref(bd,dir);return Fe&&R?{Fe,R}:null;};
        WD.facePass(w,'',PL2_R0,PL2_R0+nF,base,out.data,W2,0,{k:2,v2:true,a1:(row,col)=>{const q=at(row,col);return q?[q.R.B[0],q.R.B[1],q.Fe.e2?0:1,q.R.B[3]]:null;},
          anc:(row,col)=>{const q=at(row,col);return q?pl2Anc(q.Fe,q.R,sc):null;}});
        for(let q=0;q<4;q++){unweave(out.data,A4[q],q);wdComposeRows(w,'',PL2_R0,PL2_R0+nF,A4[q],null,{w:W,src:src[q],full,noFace:true,v2:true,q:[q&1,q>>1],clip:cn,lay:(L,li)=>li>bi});weave(A4[q],out.data,q);}}
      else for(let q=0;q<4;q++){const A=new Uint8ClampedArray(W*H*4);wdComposeRows(w,'',PL2_R0,PL2_R0+nF,A,null,{w:W,src:src[q],full,noFace:true,v2:true,q:[q&1,q>>1],clip:cn});weave(A,out.data,q);}
      cg.putImageData(out,0,C.row*F.fh);}}
  finally{WDH.ctx=null;}
  return c;}
// ---- the tools: one sheet per kind and body, the metal drawn in TOOL_PAL's five iron steps and swapped for the grade's (toolfx.js
// METAL_V2, iron's too) by exact colour (the wood, the smear, the slit and the chips are drawn in their own colours, so nothing is stamped
// or rotated at runtime)
function pl2Grade(kind){return kind==='rod'?'rod'+(S.rod||1):WEAPON_GRADE[kind]||toolGrade(kind);}
// A tool's sheet is kept packed, as its file is (hd_index.py: each row's frames cropped to one box and laid side by side), so a tool costs about
// a tenth of a whole sheet (0.1-1 MB against 7-12 MB) and every tool can be ready before it is first used (B1); pl2ToolPart lays a frame's box
// back in its place. A sheet with no packed copy is put back whole
function pl2Tool(kind,bd,grade){const d=pl2D(),n='pl2_tool_'+kind+'_'+bd,e=d&&d.sheets[n];if(!e||!d.clips[e.clip])return null;const key=n+'|'+grade;let T=PL2.tools.get(key);if(T)return T;
  const src=pl2Src(e),im=HD.img[src];if(!im||!im.width){if(!HD.bad[src])hdNeed([src]);return null;}
  const C=d.clips[e.clip],TF=d.tool,nF=d.facings.length,box=e.pack&&e.pack.box&&src===e.pack.src?e.pack.box:null;
  const c=box?wdCanvas(im.width,im.height):wdCanvas(C.n*TF.fw,2*nF*TF.fh),g=c.getContext('2d',{willReadFrequently:true});
  if(box)g.drawImage(im,0,0);else for(let r=0;r<2*nF;r++)pl2Row(g,im,e,r,C.n,TF.fw,TF.fh,0,r*TF.fh);
  const M=METAL_V2[grade]||Object.assign({},METAL[grade]||{},METAL2[grade]||{}),to=kind==='rod'?ROD_RAMP(S.rod||1):M.s?[M.s,M.b,M.m,M.l,M.e]:null;
  if(to){const map=new Map(['s','b','m','l','e'].map((k,i)=>[wdKey(TOOL_PAL[k]),to[i]]));const D=g.getImageData(0,0,c.width,c.height),px=D.data;
    for(let i=0;i<px.length;i+=4){if(!px[i+3])continue;const v=map.get((px[i]<<16)|(px[i+1]<<8)|px[i+2]);if(v){px[i]=v[0];px[i+1]=v[1];px[i+2]=v[2];}}g.putImageData(D,0,0);}
  c.box=box;c.n=C.n;
  // (the whole sheet, frame by frame in its cells, for the tests: built on request, never kept)
  c.full=()=>{if(!box)return c;const o=wdCanvas(C.n*TF.fw,2*nF*TF.fh),og=o.getContext('2d');for(let r=0;r<2*nF;r++)pl2Row(og,c,{pack:{box}},r,C.n,TF.fw,TF.fh,0,r*TF.fh);return o;};
  if(PL2.tools.size>12)PL2.tools.delete(PL2.tools.keys().next().value);PL2.tools.set(key,c);
  hdFree(src);   // (its file is kept by hdNeed: a new grade decodes it again)
  return c;}
// one part of a tool frame, at the player's anchor
function pl2ToolPart(c,fi,f,part,X,Y){const d=pl2D(),T=d.tool,r=(part==='front'?d.facings.length:0)+fi,x=Math.round(X-T.ax/2),y=Math.round(Y-T.ay/2);
  if(c.box){const b=c.box[r];if(!b||!b[2]||!b[3])return;const [x0,y0,w,h,ay]=b;ctx2.drawImage(c,f*w,ay,w,h,x+x0/2,y+y0/2,w/2,h/2);return;}
  ctx2.drawImage(c,f*T.fw,r*T.fh,T.fw,T.fh,x,y,T.fw/2,T.fh/2);}
// the data's points for a frame (hands, grip, tip, depth), in the body frame's pixels
function pl2Pt(bd,clip,dir,f){const d=pl2D(),P_=d&&d.points&&d.points[bd],L=P_&&P_[clip]&&P_[clip][dir];return L&&L[f]||null;}
// the one-handed strike carries every weapon: a frame's "tips" {weapon:[x,y]} and "depths" {weapon:part} give each its own business end
// and the part its art is in (the club keeps "tip" and "depth"). A weapon's own tip is where its hit lands (PL2.tip); its own depth
// says which of its sheet's parts to draw. Frames without them read as before: the tool's tip, and both parts drawn.
function pl2TipOf(pt,kind){return pt?(kind&&pt.tips&&pt.tips[kind])||pt.tip||null:null;}
function pl2Parts(pt,kind){const dp=kind&&pt&&pt.depths&&pt.depths[kind]!=null?pt.depths[kind]:null;if(dp==null)return {back:true,front:true};
  return {back:dp==='back'||dp==='both',front:dp==='front'||dp==='both'};}
// the engine's drawSpr hands a v2 pose here: {clip,f,c (the composed sheet)}; false draws today's art
function pl2Blit(p,x,y,dir,o){if(o.ctx&&o.ctx!==ctx2)return false;const d=pl2D(),C=d&&p&&p.c&&d.clips[p.clip];if(!C)return false;const fi=d.facings.indexOf(dir),F=d.frame;if(fi<0)return false;
  if(o.alpha!==undefined)ctx2.globalAlpha=o.alpha;
  ctx2.drawImage(p.c,p.f*F.fw,(C.row+fi)*F.fh,F.fw,F.fh,Math.round(x-F.ax/2),Math.round(y-F.ay/2),F.fw/2,F.fh/2);
  if(o.alpha!==undefined)ctx2.globalAlpha=1;return true;}
// ---- the fishing rod: its phases from the state of the line
function pl2RodCode(){if(typeof fish==='undefined')return -1;const mg=typeof MG!=='undefined'&&MG.on;if(fish.state==='off'&&!mg)return -1;
  if(fish.state==='power')return Math.min(2,Math.floor((fish.power||0)*3));
  if(mg)return 40;const d=pl2D(),C=d&&d.clips.rod,ph=C&&C.phases,ct=(typeof ROD!=='undefined'?ROD.castT:9)*1000;
  const cast=ph?ph.cast.map(f=>C.ms[f]):[70,160];let u=ct;for(let i=0;i<cast.length;i++){u-=cast[i];if(u<0)return 10+i;}
  return fish.state==='bite'?30:20;}
// (a code, so a friend's rod can be drawn from it: 0-2 the power, 10+ the cast, 20 the wait, 30 a bite, 40 reeling in)
function pl2RodFrame(code){const d=pl2D(),C=d&&d.clips.rod,ph=C&&C.phases;if(!ph||code<0)return -1;const now=performance.now(),alt=L=>L[Math.floor(now/(C.ms[L[0]]||100))%L.length];
  if(code<10)return ph.power[Math.min(ph.power.length-1,code)];if(code<20)return ph.cast[Math.min(ph.cast.length-1,code-10)];
  if(code===30)return alt(ph.bite);if(code===40)return alt(ph.reel);return ph.wait[0];}
// ---- a swing starts (game.js's startAnim): which clip, when it lands, and what it lands on. Its group must be this look's own build (never
// the build before a look change, W1) with its tool's art in. If it isn't yet (the tool groups are composed ahead in idle time, below, so this
// is rare: a swing in the first moments after a load or a look change), the swing is held at its start while the group composes, up to
// PL2_HOLD ms, the v2 move group's idle standing in; then it plays whole. Past that it runs on today's timing, still from the v2 idle, and
// takes up its own frames as soon as they are in. Never the 2x hybrid (B1). Only while the move group itself isn't composed yet (the first
// moments of a game) is a swing today's real 1x art, start to end, as the player is then.
const PL2_HOLD=500;
function pl2Start(a){try{const d=pl2D();if(!d||!a||!S.look||!S.look.w)return;let clip=PL2_ANIM[a.clip],kind=null;if(!clip)return;
    if(a.clip==='axe'&&P.weaponSwing&&performance.now()<(P.weaponSwingT||0)&&PL2_WPN[P.weaponSwing]){clip='strike';kind=P.weaponSwing;}
    const C=d.clips[clip];if(!C)return;if(C.tool&&!kind)kind=clip;const w=S.look.w,A=a.pl2={clip,kind,v2:false};
    if(!pl2Ok(w,clip))return;if(pl2Go(a,true))return;
    if(pl2Get('farmer',w,'move'))A.hold=performance.now();}catch(e){}}
// the swing's group and tool ready for this look: it is drawn from v2 from here (at its start: the action fires when the hit frame starts)
function pl2Go(a,start){const A=a&&a.pl2,d=pl2D(),w=S.look&&S.look.w;if(!A||!d||!w)return false;const C=d.clips[A.clip];if(!C)return false;
  const c=pl2Get('farmer',w,C.group,true),T=A.kind?pl2Tool(A.kind,pl2Body(w),pl2Grade(A.kind)):true;if(!c||!T&&!PL2.force)return false;
  A.v2=true;A.hold=null;A.late=false;A.hitK=pl2HitK(C);if(start&&A.hitK!=null&&!a.step&&!a.fired)a.fireAt=A.hitK;
  A.tg=pl2Target(a,A.clip);return true;}
// what a swing lands on: the thing in front (the axe's stump, the pick's rock: it jolts on the jolt frames) or the mob being struck
function pl2Target(a,clip){if(clip==='strike'){const m=typeof mobAhead==='function'?mobAhead():null;return m?{z:m.z}:null;}
  if(clip!=='axe'&&clip!=='pick')return null;const t=a.tgt;if(t)return t.spr&&t.col&&typeof t.z==='number'?{o:t,z:t.z}:null;
  let best=null,bd=1.8;for(const o of OBJ){if(!o.col||o.hide)continue;const dx=o.col.x-P.x,dz=o.col.z-P.z,dd=Math.hypot(dx,dz);if(dd>bd||dd<.01)continue;if((dx*P.fx+dz*P.fz)/dd<.6)continue;best=o;bd=dd;}
  return best?{o:best,z:best.z}:null;}
// ---- the player
function pl2PlayerPose(){const d=pl2D(),w=S.look&&S.look.w;if(!d||!w)return null;const now=performance.now(),a=P.anim;let clip,f,kind=null;
  const H=d.clips.hurt,hold=H?(H.hold!=null?H.hold:H.n-1):0;
  if(S.mode==='scare'&&H){if(PL2.hurt==null)PL2.hurt=now;PL2.rel=null;clip='hurt';f=Math.min(hold,pl2At(H,now-PL2.hurt));}   // held while the scare lasts
  else if(PL2.hurt!=null&&H&&!(PL2.rel!=null&&now-PL2.rel>2000)){if(PL2.rel==null)PL2.rel=now;let u=now-PL2.rel,g=hold+1;while(g<H.n&&u>=H.ms[g]){u-=H.ms[g];g++;}
    if(g<H.n){clip='hurt';f=g;}else PL2.hurt=PL2.rel=null;}   // and let go
  else PL2.hurt=PL2.rel=null;
  if(!clip){if(a){const A=a.pl2;if(!A)return null;
      if(!A.v2&&(A.hold!=null||A.late)&&!pl2Go(a,A.hold!=null)){clip='idle';f=0;}   // (its group still composing: the v2 idle stands in)
      else if(!A.v2)return null;
      else{clip=A.clip;kind=A.kind;const C=d.clips[clip];
      if(a.step&&a.clip==='grab'){const r=grabFrame(a.step,a.t/a.dur);if(r[0]==='walk'){clip='walk';f=Math.max(0,r[1]-1);}else f=r[1];}   // (stepping in and out, then the reach 1:1)
      else f=pl2Once(C,a.t/a.dur);}}
    else{const rc=pl2RodCode();if(rc>=0&&d.clips.rod){clip='rod';kind='rod';f=pl2RodFrame(rc);}
      else if(P.clip==='walk'){clip=P.spd>3.6?'run':'walk';const C=d.clips[clip];f=C?Math.floor(PL2.ph*C.n)%C.n:0;}
      else if(P.clip==='sit'){clip='sit';f=d.clips.sit?pl2Loop(d.clips.sit,P.t):0;}
      else{clip='idle';f=d.clips.idle?pl2Loop(d.clips.idle,now/1000):0;}}}
  let C=d.clips[clip];if(!C||!pl2Ok(w,clip))return null;let c=pl2Get('farmer',w,C.group),T=null;
  if(c&&C.tool){T=pl2Tool(kind||clip,pl2Body(w),pl2Grade(kind||clip));if(!T&&!PL2.force)c=null;}
  if(!c&&C.group!=='move'&&pl2Ok(w,'idle')){clip='idle';f=0;kind=null;T=null;C=d.clips.idle;c=pl2Get('farmer',w,'move');}   // (a group or its tool still coming: the v2 idle)
  if(!c)return null;
  return {clip,f:Math.max(0,Math.min(C.n-1,f|0)),dir:P.dir,c,T,kind};}
// the water from the can's spout to the square
function pl2WaterTo(bd,dir,ox,oy,x,z,tg){const d=pl2D(),q=d.target&&d.target.can&&d.target.can[dir];if(q)return [ox+q[0]/2,oy+q[1]/2];
  const wx=tg?tg.x:x+(DIRV[dir]||DIRV.S)[0]*.9,wz=tg?tg.z:z+(DIRV[dir]||DIRV.S)[1]*.9+.1;return dir==='N'?[sx(x)+15,sz(z)-36]:dir==='S'?[sx(wx)+3,sz(wz)-3]:[sx(wx),sz(wz)+4];}
// main.js's player branch hands over here once it has worked out today's frame (nm, clip, f: P._fr, which the shadow, the
// reflection and anything else reading the player keep using). True: drawn from v2. The order: the tool's back part, the player,
// the tool's front part; facing S, W or E with something to land on, the front part waits until that thing is drawn.
function pl2DrawPlayer(X,Y,t,nm,clip1,f1){PL2.hand=null;PL2.front=null;PL2.cur=null;PL2.skip=null;let p=null;try{p=pl2PlayerPose();}catch(e){}
  const d=pl2D(),C=p&&d.clips[p.clip],fi=p?d.facings.indexOf(p.dir):-1;if(!C||fi<0){PL2.skip=nm;return false;}   /* (today's draw follows: it stays today's, whole) */const bd=pl2Body(S.look.w),pt=pl2Pt(bd,p.clip,p.dir,p.f),F=d.frame;
  const ox=Math.round(X-F.ax/2),oy=Math.round(Y-F.ay/2),at=q=>[ox+q[0]/2,oy+q[1]/2],tq=pl2TipOf(pt,p.kind),tip=tq?at(tq):null,parts=pl2Parts(pt,p.kind);
  PL2.cur=p;PL2.hand={fr:FRAME_NO,X,Y,dir:p.dir,h:pt&&pt.hand?pt.hand.map(at):null,F};PL2.tip={fr:FRAME_NO,at:tip,kind:p.kind||p.clip,f:p.f};
  const tr=PL2.trace,a=P.anim,A=a&&a.pl2&&a.pl2.v2?a.pl2:null,tool=p.T&&!window.NO_TOOL_DRAW;
  if(PL2.log){PL2.log.push({fno:FRAME_NO,clip:p.clip,f:p.f,dir:p.dir,k:a?a.t/a.dur:null,fired:a?!!a.fired:null});if(PL2.log.length>400)PL2.log.shift();}
  const pour=p.clip==='can'&&tip&&(C.pour||[1,2,3]).includes(p.f),wto=pour?pl2WaterTo(bd,p.dir,ox,oy,P.x,P.z,a&&a.tgt):null,wt=t+p.f*.15;
  if(tool&&parts.back){pl2ToolPart(p.T,fi,p.f,'back',X,Y);tr&&tr.push('tool-back');if(pour&&p.dir==='N')waterStream(ctx2,tip,wto,wt);}
  grabSet(X,Y,f1|0,false);plantFx(X,Y,f1|0,false);
  drawSpr(nm,X,Y,clip1,p.dir,f1||0,{pl2:p});tr&&tr.push('body');
  grabSet(X,Y,f1|0,true);plantFx(X,Y,f1|0,true);
  if(typeof lanternDraw==='function')pl2Hip(()=>lanternDraw(ctx2,p.clip==='hurt'?'hurt':p.clip==='sit'?'sit':clip1,t));
  if(tool&&parts.front){const front=()=>{pl2ToolPart(p.T,fi,p.f,'front',X,Y);tr&&tr.push('tool-front');if(pour&&p.dir!=='N')waterStream(ctx2,tip,wto,wt);};
    if(A&&A.tg&&p.dir!=='N')PL2.front={fr:FRAME_NO,fn:front};else front();}
  fishDraw(ctx2,p.clip==='rod'?tip:null,X,Y,t);
  return true;}
// the hands the data gives (plantFx and grabSet read them through handAt), and the lantern on the left hand
{const _ha=handAt;handAt=function(X,Y,f,which){const h=PL2.hand;if(h&&h.h&&h.fr===FRAME_NO&&h.X===X&&h.Y===Y){const q=h.h[which===1?1:0];return [q[0],q[1]];}return _ha.apply(this,arguments);};}
// (the seeds leave the hand on the reach's hit frame, and the crop comes up when they land)
{const _pf=plantFx;plantFx=function(X,Y,f,front){const a=P.anim,A=a&&a.pl2,h=PL2.hand;if(!(A&&A.v2&&A.hitK!=null&&h&&h.fr===FRAME_NO))return _pf.apply(this,arguments);
  const t0=a.t;a.t=t0-(A.hitK-.42)*a.dur;try{return _pf.apply(this,arguments);}finally{a.t=t0;}};}
{const _dp=doPlant;doPlant=function(t){const r=_dp.apply(this,arguments);const a=P.anim,A=a&&a.pl2;if(A&&A.v2&&a.clip==='plant'&&A.hitK!=null&&a.fireAt===.78)a.fireAt=Math.min(.95,.78+A.hitK-.42);return r;};}
// (W2) only the one-handed clips carry the lantern in the hand. In a two-handed swing (the axe, the pick, the hoe, the rod) both hands are on
// the haft, so it stays on its belt hook, which rides the torso's lower edge as the body bends (the bone table's torso box, clothes2.js: the
// hook's own place on the idle frame's box, at the frame's box)
const PL2_ONEHAND={idle:1,walk:1,run:1,can:1,strike:1,reach:1};
function pl2Belt(p,dir,hook){if(!p||typeof c2Bones!=='function')return null;const bd=pl2Body(S.look.w),B=c2Bones(bd,p.clip,dir,p.f),I=c2Bones(bd,'idle',dir,0);if(!B||!I)return null;
  const ib=I.slice(28,32),nb=B.slice(28,32),r=(hook[0]*2+pl2D().frame.ax-ib[0])/Math.max(1,ib[2]-ib[0]);
  return [Math.round((nb[0]+r*(nb[2]-nb[0])-(ib[0]+r*(ib[2]-ib[0])))/2),Math.round((nb[3]-ib[3])/2)];}
function pl2Hip(fn){const h=PL2.hand;if(!h||!h.h||h.fr<FRAME_NO-1||h.dir!==P.dir||typeof LANTERN_HIP==='undefined')return fn();const dir=h.dir,p=PL2.cur;
  const LH=typeof LI_HAND!=='undefined'?LI_HAND:null,a=LANTERN_HIP[dir],b=LH&&LH[dir];
  if(!p||PL2_ONEHAND[p.clip]){LANTERN_HIP[dir]=[h.h[1][0]-h.X,h.h[1][1]-h.Y];if(LH)LH[dir]=[h.h[0][0]-h.X,h.h[0][1]-h.Y];}
  else{const k=a&&pl2Belt(p,dir,a);if(k)LANTERN_HIP[dir]=[a[0]+k[0],a[1]+k[1]];}
  try{return fn();}finally{LANTERN_HIP[dir]=a;if(LH)LH[dir]=b;}}
{const _lp=lanternPos;lanternPos=function(){return pl2Hip(()=>_lp.apply(this,arguments));};}
// for the gore and anything else that pins something to the body: a v2 pose that isn't standing, walking or sitting
function pl2Busy(){const p=PL2.cur,h=PL2.hand;return !!(p&&h&&h.fr>=FRAME_NO-1&&!/^(idle|walk|run|sit)$/.test(p.clip));}
// the gore wound on a v2 frame (gore.js): how far the gash, drawn for today's frame around (X-0.5, Y-16) game pixels, moves to sit on
// this frame's torso.wound (pl2.json; on the back facing N), so it rides the body's bob, bend and swing. null: not drawn from v2 this
// frame; false: a v2 frame with no wound point (then no wound, as before)
function pl2Wound(){const p=PL2.cur,h=PL2.hand;if(!p||!h||h.fr<FRAME_NO-1)return null;const d=pl2D();if(!d)return null;
  const pt=pl2Pt(pl2Body(S.look.w),p.clip,p.dir,p.f),q=pt&&pt.torso&&pt.torso.wound;if(!q)return false;const F=d.frame,fl=p.dir==='W'?-1:1;
  return [(q[0]-F.ax)/2+.5*fl,(q[1]-F.ay)/2+16];}
// (W5) the wound itself on a v2 frame, with ?hd=1: hard-edged 1 px rects at v2's own pixels (never a stroke: no anti-aliasing, DESIGN_GUIDE §9),
// the gash laid diagonally on the frame's torso.wound (pl2.json), sized from the frame's torso box (the bone table, clothes2.js; without one, the
// 1x gash's size), the cloth soaking under it and a run to the belt, all of it clipped to the torso: inside its box and on the frame's own
// inner pixels, so it never stands out past a narrow side-on chest nor over an outline. k: how badly you bleed (0-1). False: no
// v2 frame to draw it on (gore.js then draws today's gash)
const PL2_WMASK=new WeakMap();   // (per composed sheet, so a mask goes with its sheet)
function pl2WoundMask(p,bd,box){const d=pl2D(),F=d.frame,C=d.clips[p.clip],fi=d.facings.indexOf(p.dir),key=p.clip+'|'+p.dir+'|'+p.f+'|'+bd;let M=PL2_WMASK.get(p.c);
  if(!M){M=new Map();PL2_WMASK.set(p.c,M);}let m=M.get(key);if(m)return m;
  const a=p.c.getContext('2d').getImageData(p.f*F.fw,(C.row+fi)*F.fh,F.fw,F.fh).data,op=(x,y)=>x>=0&&y>=0&&x<F.fw&&y<F.fh&&a[(y*F.fw+x)*4+3]===255;
  // (the body's inner pixels only: never an outline, the silhouette's or a line inside it, so the blood lies on the cloth between the lines)
  m=new Uint8Array(F.fw*F.fh);for(let y=Math.max(0,Math.floor(box[1]));y<=Math.min(F.fh-1,Math.ceil(box[3]));y++)for(let x=Math.max(0,Math.floor(box[0]));x<=Math.min(F.fw-1,Math.ceil(box[2]));x++){
    const i=(y*F.fw+x)*4;if(!op(x,y)||!op(x-1,y)||!op(x+1,y)||!op(x,y-1)||!op(x,y+1))continue;if(.299*a[i]+.587*a[i+1]+.114*a[i+2]<48)continue;m[y*F.fw+x]=1;}
  if(M.size>96)M.clear();M.set(key,m);return m;}
function pl2WoundDraw(k,t){const p=PL2.cur,h=PL2.hand,d=pl2D();if(!p||!p.c||!h||h.fr<FRAME_NO-1||!d)return false;const bd=pl2Body(S.look.w),pt=pl2Pt(bd,p.clip,p.dir,p.f),q=pt&&pt.torso&&pt.torso.wound;if(!q)return false;
  const F=d.frame,B=typeof c2Bones==='function'?c2Bones(bd,p.clip,p.dir,p.f):null,box=B?B.slice(28,32):[q[0]-12,q[1]-12,q[0]+12,q[1]+12],m=pl2WoundMask(p,bd,box);
  const fl=p.dir==='W'?-1:1,gw=Math.max(4,Math.min(18,Math.round((box[2]-box[0])*.7))),gh=Math.max(6,Math.min(20,Math.round((box[3]-box[1])*.75)));
  const x0=Math.round(q[0]-fl*gw/2),y0=Math.round(q[1]-gh/2),x1=Math.round(q[0]+fl*gw/2),y1=Math.round(q[1]+gh/2),n=Math.max(Math.abs(x1-x0),Math.abs(y1-y0),1);
  const D=new ImageData(F.fw,F.fh),o=D.data,put=(x,y,w,hh,c)=>{for(let yy=y;yy<y+hh;yy++)for(let xx=x;xx<x+w;xx++){if(xx<0||yy<0||xx>=F.fw||yy>=F.fh||!m[yy*F.fw+xx])continue;const i=(yy*F.fw+xx)*4;o[i]=c[0];o[i+1]=c[1];o[i+2]=c[2];o[i+3]=255;}};
  const at=s=>[Math.round(x0+(x1-x0)*s/n),Math.round(y0+(y1-y0)*s/n)];
  // the cloth soaking under it, then runs toward the belt (longer the worse you bleed)
  for(let i=0;i<5;i++){const [x,y]=at(Math.round(n*i/4));put(x-2,y+2,5,2+Math.round(k*4*((i*7)%3)),[86,8,6]);}
  for(let s=0;s<=n;s++){const [x,y]=at(s);put(x-2,y-2,4,4,[58,4,2]);}   // the gash's dark edge
  const core=p.dir==='N'?[106,8,6]:[154,14,10];for(let s=0;s<=n;s++){const [x,y]=at(s);put(x-1,y-1,2,2,core);}   // and its wet line
  const dr=(t*1.3)%1;put(x1-1,y1+2,2,4+Math.round(k*6),[138,10,8]);if(k>.4)put(x1-1,y1+8+Math.round(dr*14),2,4,[138,10,8]);
  const cv=PL2.wcv||(PL2.wcv=wdCanvas(F.fw,F.fh));cv.getContext('2d').putImageData(D,0,0);
  ctx2.drawImage(cv,0,0,F.fw,F.fh,Math.round(h.X-F.ax/2),Math.round(h.Y-F.ay/2),F.fw/2,F.fh/2);return true;}
// ---- the front part after the target, and the target's jolt (main.js draws an object o.jolt2 px lower)
{const _ld=lifeDrawables;lifeDrawables=function(D,t){_ld.apply(this,arguments);try{const a=P.anim,A=a&&a.pl2&&a.pl2.v2?a.pl2:null,d=pl2D();
    const o=A&&A.tg&&A.tg.o,C=d&&A&&d.clips[A.clip];if(PL2.jolted&&PL2.jolted!==o){PL2.jolted.jolt2=0;PL2.jolted=null;}
    if(o&&C){const f=pl2Once(C,a.t/a.dur);o.jolt2=C.jolt&&C.jolt.includes(f)?1:0;PL2.jolted=o;}
    if(A&&A.tg&&P.dir!=='N')D.push({z:Math.max(P.z,A.tg.z)+.001,mind:1,draw(){const F=PL2.front;PL2.front=null;if(F&&F.fr===FRAME_NO)F.fn();}});}catch(e){}};}
// ---- walking: the walk and the run play their own ms whatever the speed, and keep their phase from one to the other
{const _u=update;update=function(dt){
  // (B1) a swing held at its start while its group composes: its clock stays at 0 (so nothing fires) until the group is in or PL2_HOLD passes
  try{const a=P.anim,A=a&&a.pl2;if(A&&A.hold!=null&&!A.v2&&!pl2Go(a,true)){if(performance.now()-A.hold<PL2_HOLD)a.t=Math.max(0,a.t-(dt||0));else{A.hold=null;A.late=true;}}}catch(e){}
  _u(dt);try{const d=pl2D();if(!d)return;if(P.clip==='walk'&&!P.anim){const C=d.clips[P.spd>3.6?'run':'walk'];if(C)PL2.ph=(PL2.ph+dt*1000/pl2Tot(C))%1;}else PL2.ph=0;}catch(e){}};}
// ---- anything else that draws the player's sheet ('farmer': the double, asleep in bed, on the tractor, the fallen body on the
// train) or a friend's: today's clip and frame read as the v2 clip that stands for it, where the look has it
function pl2Map(who,clip,f){const d=pl2D();if(!d)return null;const w=who==='farmer'?S.look&&S.look.w:PL2.peers[who]&&PL2.peers[who].w;if(!w)return null;f=f|0;let c2,f2;
  const n=c=>d.clips[c]?d.clips[c].n:1;
  switch(clip){case 'walk':if(f<=0){c2='idle';f2=0;}else{c2='walk';f2=f-1;}break;
    case 'run':c2='run';f2=Math.floor(Math.max(0,f-1)*n('run')/8);break;
    case 'idle':case 'sit':c2=clip;f2=f;break;
    case 'hurt':c2='hurt';f2=Math.floor(f*n('hurt')/6);break;
    case 'slash':c2='reach';f2=f;break;
    case 'spellcast':c2='spellcast';f2=Math.floor(f*n('spellcast')/7);break;
    default:return null;}
  const C=d.clips[c2];if(!C||!pl2Ok(w,c2))return null;const c=pl2Get(who,w,C.group);return c?{clip:c2,f:Math.max(0,Math.min(C.n-1,f2)),c}:null;}
// (B1) wherever v2 doesn't draw you or a friend, the draw is today's real 1x player, whole, as without ?hd=1: never the 2x hybrid (§5's adult
// 2x body under today's hair and clothes doubled, which can't fit it). For that draw the hybrid's sheets, fists and lazy builds are kept out of
// sight (fear378's face patch and toolfx's fists read the same entries), so drawSpr and the fists fall through to the 1x art
const PL2_ME=/^(farmer|peer\d+)(_(hoe|can|pick|axe|rod))?$/;
function pl2Plain(name,fn){const s=HD.spr[name],l=HD.lazy[name],f=HD.fist[name];if(s)delete HD.spr[name];if(l)delete HD.lazy[name];if(f)delete HD.fist[name];
  try{return fn();}finally{if(s)HD.spr[name]=s;if(l)HD.lazy[name]=l;if(f)HD.fist[name]=f;}}
const pl2Me=name=>HD.k>1&&typeof name==='string'&&PL2_ME.test(name)&&!!pl2D();
// (follow-up 2) so wardrobe378's 2x hybrid (wdHD: about 12 MB a player, one 1-1.5 s task on a phone slowed 4x at the title, in New game and
// at every look change) isn't built where the player sheet v2's data is in: it would never be drawn (pl2Me keeps it out of sight wherever v2
// is, at any HD.k). Without v2's data (an index without pl2) it is built and drawn as before; any built before the index was read is let go
// once it is
const pl2Data=()=>{const d=HD.pl2;return !!(d&&d.clips&&d.groups&&d.sheets&&d.facings);};
if(HD.on&&typeof wdHD==='function'){const _wh=wdHD;wdHD=function(){if(pl2Data())return;return _wh.apply(this,arguments);};}
if(HD.on){const t=setInterval(()=>{if(HD.pl2===undefined)return;clearInterval(t);if(!pl2Data())return;
  for(const n of Object.keys(HD.spr))if(PL2_ME.test(n)){const h=HD.spr[n];delete HD.spr[n];if(h&&h.src&&h.src.startsWith('hd:'))delete HD.img[h.src];}
  for(const n of Object.keys(HD.lazy))if(PL2_ME.test(n))delete HD.lazy[n];for(const n of Object.keys(HD.fist))if(PL2_ME.test(n))delete HD.fist[n];
  if(typeof WDH!=='undefined'&&WDH.sheets)WDH.sheets.clear();},500);}
{const _ds=drawSpr;drawSpr=function(name,x,y,clip,dir,frame,o){
  if(PL2.skip&&name===PL2.skip)PL2.skip=null;
  else if(HD.k>1&&HD.pl2&&typeof name==='string'&&(name==='farmer'||name.startsWith('peer')&&PL2.peers[name])&&!(o&&(o.pl2||o.flip||(o.ctx&&o.ctx!==ctx2)||(o.scale&&o.scale!==1)))){
    const p=pl2Map(name,clip,frame);if(p)return _ds.call(this,name,x,y,clip,dir,frame,Object.assign({},o,{pl2:p}));}
  if(PL2.trace){const a=P.anim,o2=a&&a.pl2&&a.pl2.tg&&a.pl2.tg.o;if(o2&&name===o2.spr&&Math.abs(x-sx(o2.x))<.5)PL2.trace.push(['target',Math.round(y-sz(o2.z)+(o2.lift||0))]);}
  if(pl2Me(name)){const A=arguments;return pl2Plain(name,()=>_ds.apply(this,A));}
  return _ds.apply(this,arguments);};}
if(typeof fistOverlay==='function'){const _fo=fistOverlay;fistOverlay=function(g,nm){if(pl2Me(nm)){const A=arguments;return pl2Plain(nm,()=>_fo.apply(this,A));}return _fo.apply(this,arguments);};}
// your v2 frame for a still picture (the cabin mirror's close-up, W3): today's clip and frame read as pl2Map reads them, from the build the world
// draws; null where the world draws you from today's art. fw and fh are the 1x frame's, k the pixels per game pixel, bd the body (its points)
function pl2Frame(clip,dir,f){if(HD.k<2)return null;const p=pl2Map('farmer',clip,f),d=pl2D();if(!p||!d)return null;const C=d.clips[p.clip],fi=d.facings.indexOf(dir);if(!C||fi<0)return null;
  return {im:p.c,sx:p.f*d.frame.fw,sy:(C.row+fi)*d.frame.fh,fw:d.frame.fw/2,fh:d.frame.fh/2,k:2,clip:p.clip,f:p.f,dir,bd:pl2Body(S.look.w)};}
// the water's reflection (W4): the pose to mirror, the one the world draws you in (T 0: copying you, PL2.cur) or, lagging behind (T 1+), the
// trail's walk frame, read as pl2Map reads it; drawn on g, a sheet at the view's 2x pixels (mind.js)
function pl2ReflPose(T,dir,walkF){const d=pl2D();if(!d||HD.k<2)return null;if(T===0){const p=PL2.cur,h=PL2.hand;return p&&h&&h.fr>=FRAME_NO-1?{clip:p.clip,f:p.f,c:p.c,dir:p.dir}:null;}
  const p=pl2Map('farmer','walk',walkF);return p?Object.assign(p,{dir}):null;}
function pl2ReflDraw(g,p,X,Y){const d=pl2D(),C=d&&d.clips[p.clip],fi=d?d.facings.indexOf(p.dir):-1,F=d&&d.frame;if(!C||fi<0)return false;
  g.drawImage(p.c,p.f*F.fw,(C.row+fi)*F.fh,F.fw,F.fh,Math.round(X-F.ax/2),Math.round(Y-F.ay/2),F.fw/2,F.fh/2);return true;}
// ---- friends: drawn from v2 the same way (their walk's phase and their swings from what they send: coop.js)
function pl2DrawPeer(X,Y,x,z,look,dir,clip,t,label,alpha,rs){const d=pl2D();if(!d||!look||typeof look!=='object'||typeof peerName!=='function')return false;
  const nm=peerName(look,'');if(!nm||!nm.startsWith('peer'))return false;   // (until a friend's own sheets are made, today's path draws them)
  const Q=PL2.peers[nm]||(PL2.peers[nm]={});Q.seen=performance.now();const k=lookKey(look);if(Q.k!==k){Q.k=k;const w=wdSplit(wdFromLook(look));w.body=bdOf(look);Q.w=w;}
  const w=Q.w,a=rs&&rs.anim,now=performance.now();let c2,f2,kind=null;
  if(a){c2=PL2_ANIM[a.clip];if(!c2||!d.clips[c2])return false;if(c2==='axe'&&a.k2&&PL2_WPN[a.k2]&&d.clips.strike){c2='strike';kind=a.k2;}else if(d.clips[c2].tool)kind=c2;
    dir=a.dir||dir;f2=pl2Once(d.clips[c2],a.t/a.dur);}
  else if(rs&&rs.r2>=0&&d.clips.rod){c2='rod';kind='rod';f2=pl2RodFrame(rs.r2);}
  else if(rs?rs.spd>.35:clip==='walk'){c2=rs&&rs.spd>3.6?'run':'walk';const C=d.clips[c2];f2=C?Math.floor((rs&&rs.ph2||0)*C.n)%C.n:0;}
  else{c2='idle';f2=d.clips.idle?pl2Loop(d.clips.idle,now/1000+String(label||'').length*.37):0;}
  let C=d.clips[c2];const fi=d.facings.indexOf(dir);if(!C||fi<0||!pl2Ok(w,c2))return false;let c=pl2Get(nm,w,C.group);
  const bd=pl2Body(w);let T=null;if(c&&C.tool&&alpha==null){T=pl2Tool(kind,bd,pl2Grade(kind));if(!T&&!PL2.force)c=null;}
  // (a friend's tool group is composed the first time they use it: meanwhile their v2 idle stands in, never the 2x hybrid)
  if(!c&&C.group!=='move'&&pl2Ok(w,'idle')){c2='idle';f2=0;kind=null;T=null;C=d.clips.idle;c=pl2Get(nm,w,'move');}
  if(!c)return false;
  const f=Math.max(0,Math.min(C.n-1,f2|0)),pt=pl2Pt(bd,c2,dir,f),F=d.frame,ox=Math.round(X-F.ax/2),oy=Math.round(Y-F.ay/2),tq=pl2TipOf(pt,kind),tip=tq?[ox+tq[0]/2,oy+tq[1]/2]:null,parts=pl2Parts(pt,kind);
  const one={walk:['walk',f+1],run:['run',1+Math.floor(f*8/C.n)],idle:['idle',f],sit:['sit',f],reach:['slash',f]}[c2]||['idle',0];
  if(typeof footShadow==='function')footShadow([nm,one[0],dir,one[1]],X,Y);else shadow(X,Y,9);
  const pour=c2==='can'&&tip&&(C.pour||[1,2,3]).includes(f),wto=pour?pl2WaterTo(bd,dir,ox,oy,x,z,null):null;
  if(T&&parts.back){pl2ToolPart(T,fi,f,'back',X,Y);if(pour&&dir==='N')waterStream(ctx2,tip,wto,t);}
  drawSpr(nm,X,Y,one[0],dir,one[1],Object.assign({pl2:{clip:c2,f,c}},alpha!=null?{alpha}:{}));
  if(T&&parts.front){pl2ToolPart(T,fi,f,'front',X,Y);if(pour&&dir!=='N')waterStream(ctx2,tip,wto,t);}
  return true;}
{const _ps=peerStep;peerStep=function(p,dt){const r=_ps.apply(this,arguments);try{const q=p.presence,d=pl2D();r.r2=typeof q.r2==='number'?q.r2:-1;
    if(r.anim&&q.an&&q.an.k2&&!r.anim.k2)r.anim.k2=String(q.an.k2);
    if(d&&r.spd>.35){const C=d.clips[r.spd>3.6?'run':'walk'];if(C)r.ph2=((r.ph2||0)+dt*1000/pl2Tot(C))%1;}else r.ph2=0;}catch(e){}return r;};}
setInterval(()=>{const now=performance.now();for(const [nm,Q] of Object.entries(PL2.peers))if(!(now-(Q.seen||0)<3000)){for(const k of [...PL2.built.keys()])if(k.startsWith(nm+'|'))PL2.built.delete(k);delete PL2.peers[nm];}},1000);
// ---- (B1) your tool groups composed ahead, so a swing finds its group ready. Once your move group is built for the look (at load, after each
// look change), the others follow one at a time, each with its tool's (packed) sheet: the hotbar's first (hoe, can, pick, axe), then the rod
// once you have one, then the weapon you carry (the strike group and that weapon's sheet). A compose is one long task (measured on a fresh game:
// 45-145 ms a group at full speed, 140-430 ms with the CPU slowed 4x as on a phone), so they start only while you stand still, with nothing else
// composing, or 3 s after the move group if you never stop. The cost held for you (the default look, measured): the move group 10.5 MB, the six
// tool groups 8 MB in all (0.9-1.7 MB each: 96x128 frames, 4 facings), the five tools' packed sheets 3.4 MB (whole they were 49 MB: 7-12 MB each).
// A low hat's tool groups are kept per grade; only the current grade is made ahead. Friends are not composed ahead (each would hold about 19 MB
// more): a friend's tool group comes on first use, their v2 idle standing in meanwhile. Builds of a look you no longer wear are let go here
PL2.preAt=0;PL2.preSig='';
function pl2PreList(){const L=[['hoe','hoe'],['can','can'],['pick','pick'],['axe','axe']];if(S.rod)L.push(['rod','rod']);
  const wp=S.gear&&S.gear.weapon;if(wp&&PL2_WPN[wp])L.push(['strike',wp]);return L;}
// (PL2.noPre: the tests' first swing with nothing made ahead)
function pl2Pre(){const d=pl2D(),w=S.look&&S.look.w;if(!d||!w||S.mode==='title'||PL2.noPre)return;const sig=wdSig(w)+pl2Body(w),B=PL2.built.get('farmer|move'),now=performance.now();
  if(!B||B.sig!==sig){PL2.preSig='';return;}if(PL2.preSig!==sig){PL2.preSig=sig;PL2.preAt=now;}
  if(!P.anim)for(const [k,b] of [...PL2.built])if(k.startsWith('farmer|')&&(b.sig!==sig||/^farmer\|h2/.test(k)&&!k.startsWith('farmer|h2'+pl2Grade(k.split('|')[2])+'|')))PL2.built.delete(k);
  if(Object.keys(PL2.pend).some(k=>k.startsWith('farmer|')))return;   // (one compose at a time)
  const still=!P.anim&&!(P.clip==='walk'&&P.spd>.05);if(!still&&now-PL2.preAt<3000)return;
  for(const [clip,kind] of pl2PreList()){const C=d.clips[clip];if(!C||!pl2Ok(w,clip))continue;if(!pl2Get('farmer',w,C.group,true))return;
    if(!pl2Tool(kind,pl2Body(w),pl2Grade(kind))&&!PL2.force){const e=d.sheets['pl2_tool_'+kind+'_'+pl2Body(w)];if(e&&!HD.bad[pl2Src(e)])return;}}}
setInterval(()=>{try{pl2Pre();}catch(e){}},250);
// a v2 sheet that would not load (HD.bad: you are then today's 1x player, whole) is asked for again after 20 s
setInterval(()=>{try{if(!HD.on)return;const now=performance.now();let any=false;for(const s in HD.bad)if(/\/pl2_/.test(s)&&now-HD.bad[s]>20000){delete HD.bad[s];any=true;}if(any)PL2.grp.clear();}catch(e){}},5000);
// for tests: the state, and a log of what the player showed each frame
window.__pl2={on:()=>!!pl2D(),force:()=>PL2.force,cur:()=>PL2.cur&&{clip:PL2.cur.clip,f:PL2.cur.f,dir:PL2.cur.dir,tool:!!PL2.cur.T},
  built:()=>[...PL2.built.entries()].map(([k,v])=>({k,w:v.c.width,h:v.c.height})),ok:c=>!!(S.look&&pl2Ok(S.look.w,c)),
  trace:on=>{const r=PL2.trace;PL2.trace=on?[]:null;return r;},log:on=>{const r=PL2.log;PL2.log=on?[]:null;return r;},
  swing:()=>{const A=P.anim&&P.anim.pl2;return A?{clip:A.clip,v2:!!A.v2,hold:A.hold!=null,late:!!A.late}:null;},pre:()=>pl2PreList().map(x=>x.join(':')),
  fresh:g=>!!(S.look&&pl2Get('farmer',S.look.w,g,true))};
