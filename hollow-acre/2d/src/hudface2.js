/* ================= the HUD portrait v2 (tools/art2x/HUD2.md), only with ?hd=1. The face beside the clock (fear378.js: your own face over
   the fear bar) is cut from the same player sheet v2 the world draws you with (pl2.js), so it never drifts from your sprite: every
   hairstyle, beard, hat, pair of glasses, accessory, dye, skin tone, eye colour and face item, on both bodies. When the look's move
   group is composed, the idle frames facing you are composed once more in two passes, as pl2Compose does: under (the body and the face
   items painted on it) and over (everything drawn after the body: the beard, the hair, the glasses, the hat). The fear faces are drawn
   on the under pass by hand-placed grids (H2F_ART: brows, lids, eyes, mouth, tears, sweat, pallor), so whatever the look wears over
   the face lies over the expression, as on the sprite (only a tier's brows go over a fringe or brim, so they read). The blink is the
   idle's own drawn blink (frame 3). The portrait shows the whole head at the art's own size (one v2 pixel per css pixel: exact at every
   device pixel ratio), in today's box. A look the world still draws from today's path keeps today's face. ================= */
(function(){if(typeof HD==='undefined'||!HD.on||typeof pl2Compose!=='function'||typeof fearFaceDraw!=='function'||typeof wdComposeRows!=='function')return;
const H2F={sig:'',bd:'m',U:null,O:null,base:null,W2:0,cols:null,cache:new Map(),on:false,n:0};
const H2F_CROP={w:57,h:48};   // the box (fear378.js: 57x48 css px), one v2 pixel each
// ---- the fear faces, hand-placed on idle S frame 0 of each body (frame pixels). Tiers 1-4: uneasy (the brows' inner ends up, the irises
// slide to one side, the mouth slants down to that side), scared (the brows up, white over the iris, a clenched grimace whose corners
// drop), terrified (the brows high, small irises in white all round, the mouth open over the teeth, sweat), breaking (the brows' inner
// ends up and the outer ends down, the lids tilted, tears, the mouth open with its corners down). Where a fringe or a brim lies over a
// tier's brows they are drawn over it in the hair's outline colour, so each tier moves the brows 2-4 px that no hair hides (the HUD
// portrait's rule, not the sprite's). Pallor keeps the skin's hue (h2fPaleC). The blink is the idle's own shut eyes (frame 3), with the
// tier's brows and mouth; from scared on it is a squeezed wince with a crease (b2-b4). brow and eye: the screen's left eye, mirrored for
// the right (x' = 95 - x); t1l and t1r look to the screen's left and right (the right eye takes the other one mirrored). Letters: . keep,
// s the bare skin under the face (from the body's own skin), c/d/q the skin's base, shadow and deep steps, B the brow, F the lash, W K the
// white and its shade, G the glint, P D J I L the eye's pupil and iris (dark to light), T t a tear, R the lip (the mouth's own colour,
// lipstick too), M the open mouth, E e the teeth.
/*ART>*/const H2F_ART={
 "m":{
  "brow":{"x0":33,"y0":43,
   "t1":["............", "............", "............", "........BB..", "......BBB...", "...BBBBsss..", "...BBBss....", "............"],
   "t2":["............", "........BB..", ".....BBBB...", "...BBBB.....", "...BB.......", "...sssssss..", "...sssss....", "............"],
   "t3":["........BB..", ".....BBBB...", "....BB......", "...BB.......", "............", "...sssssss..", "...sssss....", "............"],
   "t4":["............", "............", "........BB..", ".......BB...", "......BB....", "...ssBBsss..", "...BBBss....", "..BB........"]},
  "eye":{"x0":33,"y0":50,
   "t1r":["............", "............", "............", "...FWWDGGF..", "....WWDGGP..", "....WWDPPI..", "....KWIPPI..", ".....sLIL..."],
   "t1l":["............", "............", "............", "...FDGGPWF..", "....DGGPWK..", "....DPPIWK..", "....IPPIK...", "....LILs...."],
   "t2":["............", "....FFFFF...", "...FWWWWWF..", "...sWDGGPK.."],
   "t3":["....FFFFF...", "...FWWWWWF..", "....WDGPWK..", "...sWDPPWK..", "....WIPIWK..", "....KLILWs..", "....KWWWK...", ".....ddd...."],
   "t4":["............", ".......FF...", "....FFFWWF..", "...FWDGGPK..", "............", "............", "............", "....TtTTT...", "....T......."],
   "tear":["............", "............", "............", "............", "............", "............", "............", "............", "....T.......", "....T.......", "....t.......", "....T......."],
   "b2":["............", "............", "............", "...FF.......", ".....FF.....", "...s...FFF..", "....sFFss...", "...FF.......", "............", "....ddd....."],
   "b3":["............", "............", "............", "...FF.......", ".....FF.....", "...s...FFF..", "....sFFss...", "...FF.......", "............", "....ddd....."],
   "b4":["............", "............", "............", "...FF.......", ".....FF.....", "...s...FFF..", "....sFFss...", "...FF.......", "............", "....ddd....."]},
  "mouth":{"x0":42,"y0":60,
   "t1r":["", "", "", "", "....RRRss....", ".......RRR..."],
   "t1l":["", "", "", "", "....ssRRR....", "...RRR......."],
   "t2":["", "", "", "....RRRRR....", "...MEEEEEM...", "..RMeeeeeMR..", "..R.RRRRR.R.."],
   "t3":["", "", "", "....RRRRR....", "...MEEEEEM...", "...MMMMMMM...", "....RRRRR...."],
   "t4":["", "", "", ".....RRR.....", "....MEEEM....", "...MMMMMMM...", "..RMMMMMMMR.."]},
  "sweat":[[61, 49, "t"], [60, 50, "t"], [61, 50, "T"], [60, 51, "T"], [61, 51, "T"]]},
 "f":{
  "brow":{"x0":33,"y0":43,
   "t1":["............", "............", "............", "........B...", "......BB....", ".....Bss....", "....B...s...", "............"],
   "t2":["............", "........B...", ".......B....", ".....BB.....", "....B.......", ".....sss....", "....s...s...", "............"],
   "t3":["......BBB...", ".....B......", "....B.......", "............", "............", ".....sss....", "....s...s...", "............"],
   "t4":["............", "............", "........B...", ".......B....", "......B.....", ".....Bss....", "....B...s...", "...B........"]},
  "eye":{"x0":33,"y0":50,
   "t1r":["............", "............", "....WWDIIF..", "....WWDGGF..", "....WWDGGP..", "....WWDPPI..", "....KWIPPI..", ".....sLIL..."],
   "t1l":["............", "............", "....DIIIWF..", "....DGGPWF..", "....DGGPWK..", "....DPPIWK..", "....IPPIK...", "....LILs...."],
   "t2":["...FFFFFFF..", "..F.WWWWWF..", "..s.WDIIIF.."],
   "t3":["...FFFFFFF..", "..F.WWWWWF..", "..s.WDGPWF..", "....WDPPWK..", "....WIPIWK..", "....KLILWs..", "....KWWWK...", ".....ddd...."],
   "t4":["........FF..", "...FFFFWWF..", "..F.WDIIIK..", "............", "............", "............", "............", "....TtTTT...", "....T......."],
   "tear":["............", "............", "............", "............", "............", "............", "............", "............", "....T.......", "....T.......", "....t.......", "....T......."],
   "b2":["............", "............", "...FF.......", ".....FF.....", "..ss...FFF..", "....sFFsss..", "...FF.......", "............", "....ddd....."],
   "b3":["............", "............", "...FF.......", ".....FF.....", "..ss...FFF..", "....sFFsss..", "...FF.......", "............", "....ddd....."],
   "b4":["............", "............", "...FF.......", ".....FF.....", "..ss...FFF..", "....sFFsss..", "...FF.......", "............", "....ddd....."]},
  "mouth":{"x0":42,"y0":60,
   "t1r":["", "", "", "", "....RRRss....", ".....ddRRR..."],
   "t1l":["", "", "", "", "....ssRRR....", "...RRRdd....."],
   "t2":["", "", "", "....RRRRR....", "...MEEEEEM...", "..RMeeeeeMR..", "..R.RRRRR.R..", ".....ddd....."],
   "t3":["", "", "", "....RRRRR....", "...MEEEEEM...", "...MMMMMMM...", "....RRRRR....", ".....ddd....."],
   "t4":["", "", "", ".....RRR.....", "....MEEEM....", "...MMMMMMM...", "..RMMMMMMMR..", "....sdddds..."]},
  "sweat":[[61, 49, "t"], [60, 50, "t"], [61, 50, "T"], [60, 51, "T"], [61, 51, "T"]]},
 "pale":[0, 0, 0, 0.22, 0.32],"mirror":95}/*<ART*/;
// ---- composing: the idle row facing you, every frame, in two passes (pl2Compose's order and options)
function h2fBuild(w,hl){const d=pl2D(),C=d&&d.clips.idle;if(!C)return;const F=d.frame,fi=d.facings.indexOf('S');if(fi<0||F.fw!==WD_FW*2||F.fh!==WD_FH*2)return;
  const bd=pl2Body(w),W=C.n*WD_FW,H=WD_FH,W2=W*2,H2=H*2,scr=wdCanvas(W2,H2),sg=scr.getContext('2d',{willReadFrequently:true});
  const src=[{},{},{},{}],full={};let base=null;
  for(const x of hl){if(!x.e.clips.includes('idle'))continue;const im=HD.img[pl2Src(x.e)];if(!im||!im.width)continue;
    sg.clearRect(0,0,W2,H2);pl2Row(sg,im,x.e,C.row+fi,C.n,F.fw,F.fh,0,0);const s=sg.getImageData(0,0,W2,H2).data;if(x.base)base=s.slice();full[x.name]=s;
    for(let q=0;q<4;q++){const dx=q&1,dy=q>>1,o=new Uint8ClampedArray(W*H*4);
      for(let y=0;y<H;y++)for(let X=0;X<W;X++){const i=((y*2+dy)*W2+X*2+dx)*4,j=(y*W+X)*4;o[j]=s[i];o[j+1]=s[i+1];o[j+2]=s[i+2];o[j+3]=s[i+3];}
      src[q][x.name]={im:{width:W,height:H,__px:o},sx:0,sy:0};}}
  if(!base)return;
  const weave=(A,O,q)=>{const dx=q&1,dy=q>>1;for(let y=0;y<H;y++)for(let X=0;X<W;X++){const i=(y*W+X)*4,j=((y*2+dy)*W2+X*2+dx)*4;O[j]=A[i];O[j+1]=A[i+1];O[j+2]=A[i+2];O[j+3]=A[i+3];}};
  const R0=PL2_R0+fi;WD_ROWDIR[R0]='S';const bi=wdLayers(w,'').findIndex(L=>L.kind==='base');const U=new ImageData(W2,H2),O=new ImageData(W2,H2);
  WDH.ctx={w};
  try{const opt=(q,lay)=>({w:W,src:src[q],full,noFace:true,v2:true,q:[q&1,q>>1],clip:'idle',lay});
    for(let q=0;q<4;q++){const A=new Uint8ClampedArray(W*H*4);wdComposeRows(w,'',R0,R0+1,A,null,opt(q,(L,li)=>li<=bi));weave(A,U.data,q);}
    const items=WDF_ORDER.some(p=>w.it[p]&&WDF[p+':'+w.it[p]]);
    if(items){const sc=PL2.scale[bd]||[2,2],at=(row,col)=>{const Fe=col<C.n&&PL2.face.get(pl2FaceKey(bd,'idle','S',col)),R=Fe&&pl2Ref(bd,'S');return Fe&&R?{Fe,R}:null;};
      WD.facePass(w,'',R0,R0+1,base,U.data,W2,0,{k:2,v2:true,a1:(row,col)=>{const q=at(row,col);return q?[q.R.B[0],q.R.B[1],q.Fe.e2?0:1,q.R.B[3]]:null;},
        anc:(row,col)=>{const q=at(row,col);return q?pl2Anc(q.Fe,q.R,sc):null;}});}
    for(let q=0;q<4;q++){const A=new Uint8ClampedArray(W*H*4);wdComposeRows(w,'',R0,R0+1,A,null,opt(q,(L,li)=>li>bi));weave(A,O.data,q);}}
  finally{WDH.ctx=null;}
  H2F.sig=wdSig(w)+bd;H2F.bd=bd;H2F.U=U;H2F.O=O;H2F.base=base;H2F.W2=W2;H2F.cols=h2fCols(w);H2F.cache.clear();H2F.n++;
  try{FEAR.faceKey='';}catch(e){}}   // (the box draws it at once)
// the colours the grids name, for this look: the base's own keys mapped as the composer maps them (wdMaps2), the fixed ones as drawn
const H2F_KEY={P:'#0c0d25',D:'#192344',J:'#273d60',I:'#3a5a7a',L:'#5a8598',B:'#2e1d14',s0:'#2b0e0c',s1:'#9c4838',s2:'#ca6e56',s3:'#eea078',s4:'#fac49a',s5:'#ffdcb8'};
const H2F_FIX={F:[26,10,12],W:[244,238,228],K:[207,196,184],G:[255,255,255],T:[150,198,232],t:[214,236,246],E:[234,228,214],e:[196,186,170]};
function h2fCols(w){const L=wdLayers(w,'').find(x=>x.kind==='base');let M=new Map(),D=new Map();try{const r=wdMaps2(w,L);M=r.M;D=r.D;}catch(e){}
  const hx=s=>[parseInt(s.slice(1,3),16),parseInt(s.slice(3,5),16),parseInt(s.slice(5,7),16)];
  const out={L:{},R:{}};for(const side of ['L','R'])for(const k in H2F_KEY){const c=hx(H2F_KEY[k]),key=(c[0]<<16)|(c[1]<<8)|c[2],d=D.get(key);
    out[side][k]=d&&d[0]==='eye2'?(side==='R'?d[2]:d[1]):M.get(key)||c;}
  try{out.HO=wdRamp2(wdColD(w,'hair'),'hair')[0];}catch(e){out.HO=[26,14,10];}
  out.noBrow=w.it.brows==='none';return out;}
// ---- painting a fear face: the grids on the under pass of frame 0 (frame 3 shut), the pallor, then the over pass on top
const H2F_MOUTH=[58,24,28],H2F_BG='#3a2a1e',H2F_EDGE='#24180f';
const h2fHex=s=>(parseInt(s.slice(1,3),16)<<16)|(parseInt(s.slice(3,5),16)<<8)|parseInt(s.slice(5,7),16);
const H2F_SKEY=new Map(['s0','s1','s2','s3','s4','s5'].map(k=>[h2fHex(H2F_KEY[k]),k])),H2F_BARE=new Set(['s2','s3','s4','s5']);
const h2fLum=c=>.299*c[0]+.587*c[1]+.114*c[2];
// the pallor: the skin keeps its own hue; its colour drains (saturation x 1-1.1k) and its value lifts less the darker it is, so dark skin
// stays the same brown, only paler (a mix toward grey read as another skin tone)
function h2fPale(d,cols,k){const sk=new Map(['s1','s2','s3','s4','s5'].map(s=>{const v=cols.L[s];return [(v[0]<<16)|(v[1]<<8)|v[2],h2fPaleC(v,k)];}));
  for(let i=0;i<d.length;i+=4){const p=d[i+3]===255&&sk.get((d[i]<<16)|(d[i+1]<<8)|d[i+2]);if(p){d[i]=p[0];d[i+1]=p[1];d[i+2]=p[2];}}}
function h2fPaleC(c,k){const r=c[0]/255,g=c[1]/255,b=c[2]/255,mx=Math.max(r,g,b),mn=Math.min(r,g,b);let L=(mx+mn)/2;const dd=mx-mn;let h=0,S=0;
  if(dd){S=dd/(1-Math.abs(2*L-1));h=mx===r?(((g-b)/dd)%6+6)%6:mx===g?(b-r)/dd+2:(r-g)/dd+4;}
  S*=1-1.1*k;L+=(0.95-L)*k*L;const C=(1-Math.abs(2*L-1))*S,X=C*(1-Math.abs(h%2-1)),m=L-C/2;
  const q=[[C,X,0],[X,C,0],[0,C,X],[0,X,C],[X,0,C],[C,0,X]][Math.floor(h)%6];return q.map(v=>Math.min(255,Math.max(0,Math.round((v+m)*255))));}
// the bare skin under a feature: the base's own skin step there, else the nearest below it in that column, else above (so a lifted brow
// leaves the step under it, never the lit forehead's)
function h2fBareKey(f,x,y){const B=H2F.base,W2=H2F.W2,k=yy=>{if(yy<0||yy>127)return null;const i=(yy*W2+f*96+x)*4;return B[i+3]?H2F_SKEY.get((B[i]<<16)|(B[i+1]<<8)|B[i+2])||null:null;};
  let v=k(y);if(H2F_BARE.has(v))return v;for(let d=1;d<9;d++){v=k(y+d);if(H2F_BARE.has(v))return v;}for(let d=1;d<9;d++){v=k(y-d);if(H2F_BARE.has(v))return v;}return 's3';}
function h2fFace(t,o){const blink=!!o.blink,gl=o.glance<0?-1:1,key=[H2F.n,t,blink?1:0,t===1?gl:0,t===4&&o.tear?1:0,t===3&&o.sweat?1:0].join('|');let c=H2F.cache.get(key);if(c)return c;
  const f=blink?3:0,A=H2F_ART[H2F.bd]||H2F_ART.m,W2=H2F.W2,cols=H2F.cols,D=new ImageData(96,128),d=D.data,U=H2F.U.data;let pk=0;
  for(let y=0;y<128;y++){const i=(y*W2+f*96)*4;d.set(U.subarray(i,i+96*4),y*96*4);}
  const lip=(()=>{const i=(64*W2+48)*4;return [U[i],U[i+1],U[i+2]];})();
  const colour=(ch,x,y,side)=>{const C=cols[side];
    if(ch==='s'||ch==='B'&&cols.noBrow)return C[h2fBareKey(f,x,y)];if(ch==='B'||'PDJIL'.includes(ch))return C[ch];
    if(ch==='c')return C.s3;if(ch==='d')return C.s2;if(ch==='q')return C.s1;if(ch==='R')return lip;
    if(ch==='M'){const b=C[h2fBareKey(f,x,y)];let m=H2F_MOUTH;for(let n=0;n<14&&h2fLum(b)-h2fLum(m)<40;n++)m=m.map(v=>Math.round(v*.8));return m;}
    return H2F_FIX[ch];};
  const put=(g,x0,y0,mir,side)=>{if(!g)return;for(let r=0;r<g.length;r++){const row=g[r];for(let k=0;k<row.length;k++){const ch=row[k];if(ch==='.')continue;
      let x=x0+k;const y=y0+r;if(mir)x=H2F_ART.mirror-x;if(x<0||x>95||y<0||y>127)continue;const c=colour(ch,x,y,side);if(!c)continue;const i=(y*96+x)*4;d[i]=c[0];d[i+1]=c[1];d[i+2]=c[2];d[i+3]=255;}}};
  if(t>0){const br=A.brow,g=br[t===1?'t1':'t'+t];put(g,br.x0,br.y0,false,'L');put(g,br.x0,br.y0,true,'R');
    if(blink&&t>=2){const ey=A.eye,g2=ey['b'+t];put(g2,ey.x0,ey.y0,false,'L');put(g2,ey.x0,ey.y0,true,'R');}   // (the wince: squeezed shut, a crease)
    if(!blink){const ey=A.eye,[a,b]=t===1?(gl>0?['t1r','t1l']:['t1l','t1r']):['t'+t,'t'+t];put(ey[a],ey.x0,ey.y0,false,'L');put(ey[b],ey.x0,ey.y0,true,'R');
      if(t===4&&o.tear){put(ey.tear,ey.x0,ey.y0,false,'L');put(ey.tear,ey.x0,ey.y0,true,'R');}}
    const mo=A.mouth;put(mo[t===1?(gl>0?'t1r':'t1l'):'t'+t],mo.x0,mo.y0,false,'L');
    if(t===3&&o.sweat)for(const [x,y,ch] of A.sweat){const i=(y*96+x)*4,cc=H2F_FIX[ch];d[i]=cc[0];d[i+1]=cc[1];d[i+2]=cc[2];d[i+3]=255;}
    pk=H2F_ART.pale[t]||0;if(pk)h2fPale(d,cols,pk);}
  c=wdCanvas(96,128);const g=c.getContext('2d');g.putImageData(D,0,0);
  // (the over pass's own skin, the hair's shadow on the brow and the skin between its locks, goes pale with the rest)
  const OF=new ImageData(96,128),od=OF.data,Ou=H2F.O.data;for(let y=0;y<128;y++){const i=(y*W2+f*96)*4;od.set(Ou.subarray(i,i+96*4),y*96*4);}if(pk)h2fPale(od,cols,pk);
  const oc=wdCanvas(96,128);oc.getContext('2d').putImageData(OF,0,0);g.drawImage(oc,0,0);
  // the brows where a fringe or a brim lies over them: drawn over it in the hair's outline colour, so the brows' movement shows
  if(t>0&&!cols.noBrow){const br=A.brow,bg=br[t===1?'t1':'t'+t],Od=H2F.O.data,ho=cols.HO;g.fillStyle='rgb('+ho[0]+','+ho[1]+','+ho[2]+')';
    for(let r=0;r<bg.length;r++)for(let k=0;k<bg[r].length;k++){if(bg[r][k]!=='B')continue;const y=br.y0+r;
      for(const x of [br.x0+k,H2F_ART.mirror-(br.x0+k)])if(Od[(y*W2+f*96+x)*4+3])g.fillRect(x,y,1,1);}}
  if(H2F.cache.size>24)H2F.cache.clear();H2F.cache.set(key,c);return c;}
// the crop: the face's axis in the middle, 8 rows under the mouth at the bottom (the chin and the neck; pl2.json's points: the eye line and the
// mouth), so the tallest crowns (the afro, hats) clear the box's top
function h2fCrop(){const p=pl2Pt(H2F.bd,'idle','S',0),fc=p&&p.face;const ex=fc&&fc.eye?fc.eye[0]:48,my=fc&&fc.mouth?fc.mouth[1]:64.5;
  return [Math.floor(ex)-29,Math.floor(my)+8-(H2F_CROP.h-1)];}
// the portrait in the box: drawn from v2 while the world draws you from v2, today's face otherwise. The build it is cut from is the one the
// world draws (while a changed look composes the world keeps the build before, and so does the box); a look whose v2 sheets would not load is
// today's 1x player in the world and today's face here (pl2Ok)
function h2fOn(){const w=S.look&&S.look.w,B=typeof PL2!=='undefined'&&PL2.built.get('farmer|move');return !!(w&&H2F.U&&pl2D()&&B&&H2F.sig===B.sig&&pl2Ok(w,'idle'));}
// (fear378 draws the face again only when its key changes: a blink, the tier, the look) the box changes with the sprite, in the same frame, when
// the world goes from v2 to today's art or back (the window crossing into SCALE 1 or out of it; a look's v2 build coming in)
if(typeof fearHud==='function'){const _fh=fearHud;fearHud=function(){try{if(FEAR.cv&&h2fOn()!==H2F.on)FEAR.faceKey='';}catch(e){}return _fh.apply(this,arguments);};}
{const _fd=fearFaceDraw;fearFaceDraw=function(t,o,key){const cv=FEAR.cv;if(!cv)return _fd.apply(this,arguments);
  if(!h2fOn()){if(H2F.on){H2F.on=false;cv.width=19;cv.height=16;FEAR.faceKey='';}return _fd.apply(this,arguments);}
  if(!H2F.on||cv.width!==H2F_CROP.w){H2F.on=true;cv.width=H2F_CROP.w;cv.height=H2F_CROP.h;}
  let c;try{c=h2fFace(t,o||{});}catch(e){H2F.on=false;cv.width=19;cv.height=16;return _fd.apply(this,arguments);}
  const g=cv.getContext('2d'),[x0,y0]=h2fCrop(),W=H2F_CROP.w,H=H2F_CROP.h;g.imageSmoothingEnabled=false;
  g.fillStyle=H2F_BG;g.fillRect(0,0,W,H);g.fillStyle=H2F_EDGE;g.fillRect(0,0,W,1);g.fillRect(0,0,1,H);
  g.drawImage(c,x0-(o&&o.shake||0)*2,y0,W,H,0,0,W,H);FEAR.faceKey=key;};}
{const _pc=pl2Compose;pl2Compose=function(w,g,hl){const c=_pc.apply(this,arguments);
  if(c&&g==='move')try{const me=S.look&&S.look.w;if(me&&wdSig(w)+pl2Body(w)===wdSig(me)+pl2Body(me))h2fBuild(w,hl);}catch(e){console.error&&console.error('h2f',e);}
  return c;};}
// ---- for the tests and the judge sheets
window.__h2f={st:()=>({sig:H2F.sig,bd:H2F.bd,n:H2F.n,on:H2F.on,has:!!H2F.U,live:h2fOn(),crop:H2F.U?h2fCrop():null}),
  face:(t,o)=>H2F.U?h2fFace(t,o||{}).toDataURL():null,
  // the box's pixels: 1 where the over pass (hair, hat, glasses, beard) covers frame 0 whole, 3 where it is see-through, 4 its own skin
  // (it goes pale with the face), 2 where tier t's brows are drawn over it
  mask:t=>{if(!H2F.U)return null;const SK=new Set(['s1','s2','s3','s4','s5'].map(k=>{const v=H2F.cols.L[k];return (v[0]<<16)|(v[1]<<8)|v[2];}));const [x0,y0]=h2fCrop(),W=H2F_CROP.w,H=H2F_CROP.h,m=new Array(W*H).fill(0),Od=H2F.O.data,A=H2F_ART[H2F.bd]||H2F_ART.m;
    for(let y=0;y<H;y++)for(let x=0;x<W;x++){const X=x0+x,Y=y0+y;if(X>=0&&X<96&&Y>=0&&Y<128){const i=(Y*H2F.W2+X)*4,al=Od[i+3];if(al)m[y*W+x]=al<255?3:SK.has((Od[i]<<16)|(Od[i+1]<<8)|Od[i+2])?4:1;}}
    const bg=t>0&&A.brow[t===1?'t1':'t'+t];if(bg&&!H2F.cols.noBrow)for(let r=0;r<bg.length;r++)for(let k=0;k<bg[r].length;k++)if(bg[r][k]==='B')
      for(const X of [A.brow.x0+k,H2F_ART.mirror-(A.brow.x0+k)]){const x=X-x0,y=A.brow.y0+r-y0;if(x>=0&&x<W&&y>=0&&y<H&&m[y*W+x])m[y*W+x]=2;}
    return m;},
  dump:()=>{if(!H2F.U)return null;const cv=(D)=>{const c=wdCanvas(D.width,D.height);c.getContext('2d').putImageData(D,0,0);return c.toDataURL();};
    const B=new ImageData(new Uint8ClampedArray(H2F.base),H2F.W2,H2F.U.height);return {U:cv(H2F.U),O:cv(H2F.O),B:cv(B),cols:H2F.cols,bd:H2F.bd};}};
})();
