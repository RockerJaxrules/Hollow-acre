/* ================= the character maker and the wardrobe with the player sheet v2 (tools/art2x/V2_UI.md), only with ?hd=1. The figure you
   turn and set walking, every item's thumbnail (the maker's and the wardrobe's tabs, the saved outfits, the photo maker's two pictures)
   are drawn from the same v2 sheets the world draws you with (pl2.js), so what you choose is what you get after Drive: both bodies, the
   new tops and bottoms as themselves, every hairstyle, hat and face item. They are composed the way pl2Compose composes a look (the same
   layers, sheets, rows and composer options; its passes: the body, the face items painted on it, then everything over it), but only
   the frames shown: one frame for a thumbnail (the idle facing you, cropped to its part, at a whole number of screen pixels per pixel),
   one clip in one facing for the figure. Cheap enough for a phone:
   - each layer's rows, once read from its sheet, are kept (the sheet's own pixels, whatever the look), so a sheet is loaded once and
     can go, and a colour change needs no sheet at all;
   - the layers under the item a tile changes (the body, the trousers, the plaid shirt under every hairstyle) are composed once and kept,
     keyed by everything they depend on (a compose split at a layer is pl2Compose's own split between its passes, so it is the same);
   - every picture is kept by its look's signature, and drawn only as its tile scrolls in (wardui378's queue).
   A look v2 can't draw (pl2Ok, as the world decides) keeps today's picture, and so does a window too small for v2 (HD.k 1). The Tops
   tab's "Low-cut neckline" row, and any section that comes or goes with what you wear or your body, shows up at once (V2_PLAYER_QA W6).
   Without ?hd=1 none of this runs: the maker is exactly today's. ================= */
(function(){if(typeof HD==='undefined'||!HD.on)return;
  if([typeof pl2Compose,typeof pl2Group,typeof pl2Ok,typeof pl2Row,typeof pl2Feat,typeof pl2Ref,typeof pl2Anc,typeof pl2Tool,typeof wdComposeRows,typeof wduThumb,typeof wduPreview,typeof wduSet,typeof wduSetPat,
    typeof wduSlotDraw,typeof wduIdMark,typeof wduItems,typeof wduRender,typeof wduChanged,typeof wduOpen,typeof wduClose,typeof phDraw,typeof phClose].some(t=>t!=='function')||typeof PH==='undefined'){console.warn&&console.warn('wardui2: missing a function');return;}
const WU2={req:new Map(),pend:new Set(),gone:new Set(),q:[],qp:0,ql:[],fly:0,flyL:0,plan:null,planSig:'',at:0,title:false,titleDone:false,tbd:'',use:new Map(),raw:new Map(),rawN:0,pre:new Map(),preN:0,ord:new Map(),rows:new Map(),th:new Map(),sc:{},wait:new Set(),
  scr:null,pv:null,bd:'',last:'',id:0,n:0,ms:0,hit:0,shape:'',vary:null,css:null,rule:new Set(),z:1,zt:0};
// the parts of the v2 frame (96x128, idle facing you) each kind of thumbnail shows, [x, y, w, h]: the head for hair, hats and what's
// worn on the head; the face close for beards, glasses and the face items; the torso for tops; the legs for bottoms; and so on
// (from every item's own extent in that frame, both bodies: the hair within x 21-74 and from y 24, the hats from y 4, the tops x 26-70 from
// y 69 (the chin ends at 70), the bottoms from y 94, the glasses y 46-74). A bag is seen from behind (facing N), where it is worn. The Tops tab's
// "Low-cut neckline" row is the scoop close up at 4x: the cleavage option is one 1 px line, 4 px long (CLOTHES2.md)
const WU2_CROP={hair:[0,10,96,80],dye:[0,10,96,80],hat:[0,0,96,80],headacc:[0,6,96,80],mask:[24,38,48,40],beard:[24,40,48,40],glasses:[24,38,48,40],ear:[24,42,48,32],
  top:[24,71,48,40],outer:[24,71,48,40],bottom:[24,88,48,40],shoes:[24,100,48,24],socks:[24,92,48,32],neck:[24,56,48,36],waist:[24,80,48,28],back:[24,64,48,40],wrist:[24,84,48,28],hand:[24,84,48,28],
  brows:[32,40,32,24],eyes:[32,44,32,22],liner:[32,44,32,22],shadow:[32,42,32,24],lips:[36,56,24,16],blush:[28,48,40,24],freckles:[28,48,40,24],mole:[24,40,48,36],scar:[24,40,48,36],
  paint:[24,32,48,40],tattoo:[16,40,64,64],pnose:[36,50,24,18],pbrow:[32,40,32,24],plip:[36,56,24,16],pat_top:[24,71,48,40],pat_bottom:[24,88,48,40],pat_outer:[24,71,48,40],
  neckline:[36,70,24,20]};
const WU2_DIR={back:'N'};
const WU2_TOOL={_hoe:'hoe',_can:'can',_axe:'axe',_pick:'pick',_rod:'rod'};
// what a change of one item can touch besides its own layers: nothing, or the hair and beard (a hat's or a head piece's cut), or the hair (a
// dye). An item not listed (gloves and cuffs recolour the body's hands, socks its legs, the face items paint the face) keeps nothing below it
const WU2_VARY={hair:[],beard:[],top:[],bottom:[],outer:[],shoes:[],glasses:[],neck:[],ear:[],waist:[],back:[],hat:['hair','beard'],headacc:['hair','beard'],dye:['hair']};
// a copy of a look to compose, with its body (a copy of S.look.w has none of its own: wdBodyOf reads S.look.body only for S.look.w itself)
function wu2W(w0,bd){return {v:1,it:Object.assign({},w0.it),pat:Object.assign({},w0.pat),c:Object.assign({},w0.c),body:bd==='f'||bd==='m'?bd:wdBodyOf(w0)||'m'};}
// ---- the layer sheets: each asked for once and held (the engine's hdHold where it counts holds, else hdNeed); true when all are in. Asked for
// a few at a time, the look's own first (every picture needs them), then in the order the pictures want them (the queue draws the ones on
// screen first): forty at once kept the body's sheets waiting a second behind the hairstyles'. Kept while the screen is open: the look's
// own, and the others most recently used up to WU2_KEEP bytes; all let go when it closes (hdDrop, as many times as held)
const WU2_KEEP=24<<20,WU2_FLY=8;
// (only through the engine's counts: a sheet is never freed here; without hdHold, as in an older engine, it is asked for and never let go)
const wu2Hold=L=>typeof hdHold==='function'?hdHold(L):hdNeed(L),wu2Drop=s=>{if(typeof hdDrop==='function')hdDrop([s]);};
// (low: read ahead, below: its own queue, four at a time, only while nothing the screen wants is waiting; asked for by the screen, it moves up)
function wu2Have(srcs,low){let ok=true,pin=null;const now=performance.now();
  for(const s of srcs){WU2.use.set(s,now);WU2.gone.delete(s);if(HD.img[s]&&HD.img[s].width)continue;ok=false;if(HD.bad[s])continue;
    if(WU2.pend.has(s)){const i=low?-1:WU2.ql.indexOf(s);if(i>=0){WU2.ql.splice(i,1);WU2.q.push(s);}continue;}
    WU2.pend.add(s);if(!pin)pin=wu2Pinned();if(pin.has(s))WU2.q.splice(WU2.qp++,0,s);else if(low)WU2.ql.push(s);else WU2.q.push(s);}
  wu2Pump();return ok;}
function wu2Pump(){for(;;){let s,low=false;if(WU2.fly>=WU2_FLY)break;if(WU2.q.length){s=WU2.q.shift();WU2.qp=Math.max(0,WU2.qp-1);}else if(WU2.ql.length&&WU2.flyL<4){s=WU2.ql.shift();low=true;}else break;
    if(HD.img[s]&&HD.img[s].width){WU2.pend.delete(s);continue;}
    WU2.fly++;if(low)WU2.flyL++;WU2.req.set(s,(WU2.req.get(s)||0)+1);const done=()=>{WU2.fly--;if(low)WU2.flyL--;WU2.pend.delete(s);if(WU2.gone.has(s)){WU2.gone.delete(s);wu2Let(s);}wu2Pump();wu2Kick();};wu2Hold([s]).then(done,done);}}
function wu2Let(s){const k=WU2.req.get(s)||0;for(let i=0;i<k;i++)wu2Drop(s);WU2.req.delete(s);WU2.use.delete(s);}
// what to draw again once sheets are in (each picture still waiting put itself here)
function wu2Kick(){if(WU2.kt||!WDU.on&&!PH.el&&!WU2.title)return;WU2.kt=requestAnimationFrame(()=>{WU2.kt=0;if(!WDU.on&&!PH.el&&!WU2.title)return;wu2Trim();wu2Ahead();const L=[...WU2.wait];WU2.wait.clear();
  for(const f of L)try{f();}catch(e){console.error&&console.error('wu2',e);}});}   // (once a frame, however many sheets came in)
function wu2Pinned(){const s=new Set();try{const w=S.look&&S.look.w;if(w&&pl2D())for(const g of ['move',WU2.pv&&WU2.pv.g])if(g)for(const x of pl2Group(w,g).hl)s.add(pl2Src(x.e));}catch(e){}return s;}
// over the budget, the least recently used sheets not used for 3 s go (never the look's own; one that wouldn't load goes at once)
function wu2Trim(){const pin=wu2Pinned(),now=performance.now(),L=[];let n=0;
  for(const s of [...WU2.req.keys()]){if(WU2.pend.has(s)||pin.has(s))continue;const im=HD.img[s];if(!im||!im.width){wu2Let(s);continue;}n+=im.width*im.height*4;if(now-(WU2.use.get(s)||0)>3000)L.push(s);}
  if(n<=WU2_KEEP)return;L.sort((a,b)=>(WU2.use.get(a)||0)-(WU2.use.get(b)||0));
  for(const s of L){if(n<=WU2_KEEP)break;const im=HD.img[s];n-=im.width*im.height*4;wu2Let(s);}}
// the screen closed: every sheet it holds is let go (one still loading as soon as it is in), and the kept rows and composes with them
function wu2Release(){for(const s of WU2.q.concat(WU2.ql))WU2.pend.delete(s);WU2.q.length=0;WU2.ql.length=0;WU2.qp=0;WU2.plan=null;
  while(WU2.th.size>200)WU2.th.delete(WU2.th.keys().next().value);   // (the thumbnails stay, a few hundred small canvases: the wardrobe opened again on the same look draws at once)
  for(const s of [...WU2.req.keys()])if(WU2.pend.has(s))WU2.gone.add(s);else wu2Let(s);WU2.rows.clear();WU2.wait.clear();WU2.pv=null;
  WU2.raw.clear();WU2.rawN=0;WU2.pre.clear();WU2.preN=0;WU2.ord.clear();}
// ---- a layer's rows: frames [0, n) of one clip in one facing, read from its sheet as pl2Compose reads them (whole, at v2's pixels, and
// split into the four 1x-sized pixel phases the composer takes), kept by sheet and row (they are the sheet's own pixels, whatever the look)
const WU2_RAW=24<<20,WU2_PRE=16<<20;
function wu2Raw(x,C,fi,n,F){const k=pl2Src(x.e)+'|'+x.n+'|'+(C.row+fi)+'|'+n;let R=WU2.raw.get(k);if(R){WU2.raw.delete(k);WU2.raw.set(k,R);return R;}
  const im=HD.img[pl2Src(x.e)];if(!im||!im.width)return null;const W=n*WD_FW,H=WD_FH,W2=W*2,H2=H*2;
  if(!WU2.scr||WU2.scr.width<W2)WU2.scr=wdCanvas(Math.max(W2,768),H2);const sg=WU2.scr.getContext('2d',{willReadFrequently:true});
  sg.clearRect(0,0,W2,H2);pl2Row(sg,im,x.e,C.row+fi,n,F.fw,F.fh,0,0);const s=sg.getImageData(0,0,W2,H2).data,q=[];
  for(let p=0;p<4;p++){const dx=p&1,dy=p>>1,o=new Uint8ClampedArray(W*H*4);
    for(let y=0;y<H;y++)for(let X=0;X<W;X++){const i=((y*2+dy)*W2+X*2+dx)*4,j=(y*W+X)*4;o[j]=s[i];o[j+1]=s[i+1];o[j+2]=s[i+2];o[j+3]=s[i+3];}q.push({width:W,height:H,__px:o});}
  R={full:s,q,b:s.length*2};WU2.raw.set(k,R);WU2.rawN+=R.b;
  while(WU2.rawN>WU2_RAW&&WU2.raw.size>1){const [k0,R0]=WU2.raw.entries().next().value;WU2.raw.delete(k0);WU2.rawN-=R0.b;}return R;}
// the layers in the order wdComposeRows lays them in a v2 compose (clothes2.js and hats2.js reorder them there), read with a call that lays none
function wu2Order(w,R0,W,clip){const k=wdSig(w);let L=WU2.ord.get(k);if(L)return L;
  wdComposeRows(w,'',R0,R0+1,new Uint8ClampedArray(4),null,{w:W,src:{},full:{},noFace:true,v2:true,q:[0,0],clip,lay:(x,li,ls)=>{L=ls;return false;}});
  L=(L||[]).map(x=>({name:x.name,kind:x.kind,e:x.e,rows:x.rows}));if(WU2.ord.size>200)WU2.ord.clear();WU2.ord.set(k,L);return L;}
// ---- composing: frames [0, n) of one clip in one facing, as pl2Compose composes them: the same layers and sheets (pl2Group), the face read
// from the base frame by frame, then the composer's passes over the four pixel phases (the layers up to the body; the face items on it;
// the layers over it). vary: the item (or 'pat:<garment>') this picture changes from its neighbours': the layers under it are composed
// once and kept (WU2.pre), keyed by everything they depend on (the look without that item, its colours and patterns, the body, the
// layers themselves), and the compose goes on from there. An ImageData of n v2 frames side by side, or null while a sheet loads (never
// composed with a layer missing)
const wu2Weave=(A,O,q,W,H)=>{const dx=q&1,dy=q>>1,W2=W*2;for(let y=0;y<H;y++)for(let X=0;X<W;X++){const i=(y*W+X)*4,j=((y*2+dy)*W2+X*2+dx)*4;O[j]=A[i];O[j+1]=A[i+1];O[j+2]=A[i+2];O[j+3]=A[i+3];}};
const wu2Unweave=(O,A,q,W,H)=>{const dx=q&1,dy=q>>1,W2=W*2;for(let y=0;y<H;y++)for(let X=0;X<W;X++){const i=(y*W+X)*4,j=((y*2+dy)*W2+X*2+dx)*4;A[i]=O[j];A[i+1]=O[j+1];A[i+2]=O[j+2];A[i+3]=O[j+3];}};
function wu2Hl(w,clip){const d=pl2D(),C=d&&d.clips[clip];if(!C)return null;return pl2Group(w,C.group).hl.filter(x=>x.e.clips.includes(clip));}
function wu2Rows(w,clip,dir,n,vary,low){const d=pl2D(),C=d&&d.clips[clip],fi=d?d.facings.indexOf(dir):-1;if(!C||fi<0)return null;n=Math.max(1,Math.min(C.n,n||C.n));
  const F=d.frame;if(F.fw!==WD_FW*2||F.fh!==WD_FH*2)return null;const hl=wu2Hl(w,clip);if(!hl||!hl.length)return null;
  const R={},miss=[];for(const x of hl){const r=wu2Raw(x,C,fi,n,F);if(r)R[x.name]=r;else miss.push(pl2Src(x.e));}
  if(miss.length){if(low===2||!wu2Have([...new Set(miss)],low))return null;   // (2: read ahead with sheets enough on their way: only what needs none)
    for(const x of hl)if(!R[x.name]&&!(R[x.name]=wu2Raw(x,C,fi,n,F)))return null;}
  const bd=pl2Body(w),items=WDF_ORDER.some(p=>w.it[p]&&WDF[p+':'+w.it[p]]);
  // the face items are laid out by the body's spacing, read from its idle frame facing you (pl2Compose's PL2.scale): read it first
  if(items&&!WU2.sc[bd]&&!PL2.scale[bd]&&!(clip==='idle'&&dir==='S')&&!wu2Rows(w,'idle','S',1))return null;
  const t0=performance.now(),W=n*WD_FW,H=WD_FH,W2=W*2,H2=H*2,R0=PL2_R0+fi;WD_ROWDIR[R0]=dir;
  // (a fresh copy of each layer's whole pixels per compose: clothes2.js keeps a pattern's plan by that array)
  const src=[{},{},{},{}],full={};let base=null;
  for(const x of hl){const r=R[x.name];for(let q=0;q<4;q++)src[q][x.name]={im:r.q[q],sx:0,sy:0};full[x.name]=r.full.slice();if(x.base)base=r.full.slice();}
  const out=new ImageData(W2,H2),o=out.data;WDH.ctx={w};
  try{const fe=new Map();
    if(base)for(let f=0;f<n;f++){const pt=pl2Pt(bd,clip,dir,f),face=pt&&pt.face;if(!face||!face.eye)continue;const Fe=pl2Feat(base,W2,f*F.fw,0,face,dir==='S');fe.set(f,Fe);
      if(clip==='idle'&&dir==='S'&&f===0&&Fe.e2&&!WU2.sc[bd]){const Rf=pl2Ref(bd,'S');if(Rf){const e1=Rf.e1,e2=Fe.e2;
        WU2.sc[bd]=[pl2Clamp((e2.x1-e2.x0+1)/(e1.x1-e1.x0+1)),Fe.m2&&Rf.m1?pl2Clamp((Fe.m2.y-e2.y0)/Math.max(1,Rf.m1.y-e1.y0)):2];}}}
    const LL=wu2Order(w,R0,W,clip),bi=wdLayers(w,'').findIndex(L=>L.kind==='base'),fp=items&&base&&bi>=0,A=[0,1,2,3].map(()=>new Uint8ClampedArray(W*H*4));
    // one pass: the layers lo <= li < hi laid over what is there
    const pass=(lo,hi)=>{if(lo>=hi)return;for(let q=0;q<4;q++){wu2Unweave(o,A[q],q,W,H);wdComposeRows(w,'',R0,R0+1,A[q],null,{w:W,src:src[q],full,noFace:true,v2:true,q:[q&1,q>>1],clip,lay:(L,li)=>li>=lo&&li<hi});wu2Weave(A[q],o,q,W,H);}};
    const face=()=>{const sc=WU2.sc[bd]||PL2.scale[bd]||[2,2],at=(row,col)=>{const Fe=col<n&&fe.get(col),Rf=Fe&&pl2Ref(bd,dir);return Fe&&Rf?{Fe,R:Rf}:null;};
      WD.facePass(w,'',R0,R0+1,base,o,W2,0,{k:2,v2:true,a1:(row,col)=>{const q=at(row,col);return q?[q.R.B[0],q.R.B[1],q.Fe.e2?0:1,q.R.B[3]]:null;},anc:(row,col)=>{const q=at(row,col);return q?pl2Anc(q.Fe,q.R,sc):null;}});};
    // the layers [0, hi): up to the body, the face, then over it (pl2Compose's passes)
    const upTo=(lo,hi)=>{if(fp){if(lo<=bi){pass(lo,Math.min(hi,bi+1));if(hi>bi)face();}pass(Math.max(lo,bi+1),hi);}else pass(lo,hi);};
    let p=0;const vk=vary&&(vary.startsWith('pat:')?vary.slice(4):vary),V=vk&&WU2_VARY[vk];
    if(V){const own=L=>L.kind===vk||!!(L.e&&wdPos(L.e)===vk),ix=f=>{const i=LL.findIndex(f);return i<0?LL.length:i;};p=Math.min(ix(own),...V.map(k=>ix(L=>L.kind===k)));}
    let key=null,P=null;
    if(p>0){const it=Object.assign({},w.it),pat=Object.assign({},w.pat);if(vary.startsWith('pat:'))delete pat[vk];else delete it[vk];
      const sh=new Map(hl.map(x=>[x.name,x.n]));   // (each layer's own sheet: a body's, or the one a style stands in with: pl2.js pl2Stand)
      key=[bd,clip,dir,n,w.h2g||'',p,LL.slice(0,p).map(L=>L.name+'='+(sh.get(L.name)||'')+'/'+L.kind+'/'+(L.rows==null?'':L.rows)).join(),JSON.stringify(it),JSON.stringify(pat),JSON.stringify(w.c)].join('|');
      P=WU2.pre.get(key);}
    if(P){o.set(P.o);WU2.pre.delete(key);WU2.pre.set(key,P);WU2.hit++;}
    else if(p>0){upTo(0,p);P={o:o.slice()};WU2.pre.set(key,P);WU2.preN+=P.o.length;while(WU2.preN>WU2_PRE&&WU2.pre.size>1){const [k0,P0]=WU2.pre.entries().next().value;WU2.pre.delete(k0);WU2.preN-=P0.o.length;}}
    upTo(p,LL.length);}
  finally{WDH.ctx=null;}
  WU2.n++;WU2.ms+=performance.now()-t0;return out;}
// the look as a tool's group composes it: a low hat carries the tool, regraded to its grade (hats2.js keeps that sheet per grade)
// (the copy carries the body: S.look.body is read only off S.look.w itself, and a copy without it composes the male body, V2_PLAYER_QA B3)
function wu2ToolW(w,g){try{return window.__h2&&__h2.low(w,g)?Object.assign({},w,{h2g:pl2Grade(g),body:pl2Body(w)}):w;}catch(e){return w;}}
// ---- whole pixels on the screen: the maker is zoomed by the interface size (#creator's zoom, --tu: 1.16 on a 1280x720 desktop) and a
// phone's pixel ratio is often 2.625, so a picture gets the largest whole number of DEVICE pixels per v2 pixel that fits its box, in css px
// (zoom x ratio), never a stretch by 2.3 that makes every third column wider. Its size is a rule in a style sheet of its own, keyed by a
// data attribute, not an inline style (the popup guard, settings367's pop7Fit, measures the page again on every style change)
function wu2Z(){const t=performance.now();if(WU2.zt&&t-WU2.zt<400)return WU2.z;let z=1;try{z=parseFloat(getComputedStyle($('creator')).zoom)||1;}catch(e){}
  const v=z*(window.devicePixelRatio||1);WU2.zt=t;if(v!==WU2.z){WU2.z=v;wu2Css(true);}return v;}
function wu2Fit(cw,ch,bw,bh){const z=wu2Z(),k=Math.max(1,Math.floor(Math.min(bw*z/cw,bh*z/ch)+1e-6)),r=v=>Math.round(v*1e4)/1e4;return [r(cw*k/z),r(ch*k/z),k];}
function wu2Css(reset){if(!WU2.css){WU2.css=document.createElement('style');WU2.css.id='wu2css';document.head.appendChild(WU2.css);}
  if(reset){WU2.rule.clear();const sh=WU2.css.sheet;while(sh&&sh.cssRules.length)sh.deleteRule(0);}return WU2.css.sheet;}
// a canvas of cw x ch v2 px in a box of bw x bh css px; pad: [top/bottom, left/right] the box keeps around it (the figure's frame)
function wu2Size(cv,cw,ch,bw,bh,pad){const [w,h]=wu2Fit(cw,ch,bw,bh),k=cw+'x'+ch+'_'+bw+'x'+bh+(pad?'_'+pad.join('x'):'')+'@'+WU2.z;
  if(!WU2.rule.has(k)){const sh=wu2Css(false),r=v=>Math.round(v*1e4)/1e4;WU2.rule.add(k);
    try{sh.insertRule(`#creator#creator#creator canvas[data-wu2="${k}"]{width:${w}px!important;height:${h}px!important${pad?`;padding:${r(pad[0]+(bh-h)/2)}px ${r(pad[1]+(bw-w)/2)}px!important`:''}}`,sh.cssRules.length);}catch(e){}}
  if(cv.dataset.ws){delete cv.dataset.ws;cv.style.removeProperty('width');cv.style.removeProperty('height');}   // (today's thumbnail sizes itself inline)
  if(cv.dataset.wu2!==k)cv.dataset.wu2=k;}
function wu2Unsize(cv,w,h){if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h;}if(cv.dataset.wu2)delete cv.dataset.wu2;}
function wu2Put(cv,c,bw,bh){if(cv.width!==c.width||cv.height!==c.height){cv.width=c.width;cv.height=c.height;}const g=cv.getContext('2d');g.imageSmoothingEnabled=false;g.clearRect(0,0,cv.width,cv.height);g.drawImage(c,0,0);wu2Size(cv,c.width,c.height,bw,bh);}
// ---- the thumbnails: the idle frame facing you with the item on, its part cropped; kept by signature
const wu2Dots=w=>['top','bottom','outer'].some(g=>w.pat&&w.pat[g]==='dots');   // (the dots are decided across a clip's frames: clothes2.js dots3)
function wu2Tile(w,kind,vary,low){const cr=WU2_CROP[kind]||WU2_CROP.hair,dir=WU2_DIR[kind]||'S',key=wdSig(w)+'|'+dir+cr.join(',');let c=WU2.th.get(key);if(c){WU2.th.delete(key);WU2.th.set(key,c);return c;}
  const D=wu2Rows(w,'idle',dir,wu2Dots(w)?4:1,vary,low);if(!D)return null;c=wdCanvas(cr[2],cr[3]);c.getContext('2d').putImageData(D,-cr[0],-cr[1],cr[0],cr[1],cr[2],cr[3]);
  WU2.th.set(key,c);if(WU2.th.size>480)WU2.th.delete(WU2.th.keys().next().value);return c;}
// the look a tile shows: yours with its item (or pattern) on, as wduThumb builds it; vary: what it changes
function wu2TileW(t){const P=t.split(':'),w=wu2W(S.look.w,S.look.body||WU2.tbd);let kind,vary;
  if(P[0]==='pat'){w.pat[P[1]]=P[2];if(!P[2])delete w.pat[P[1]];kind='pat_'+P[1];vary='pat:'+P[1];}
  else{const pos=P[0],id=P[1],e=id?wdItem(pos,id):null;if(id)w.it[pos]=id;else delete w.it[pos];if(pos==='socks'&&!wdLegacyBody(w)&&wdItem('bottom','shorts'))w.it.bottom='shorts';
    if(e&&e.def)for(const k in e.def)w.c[k]=e.def[k];kind=pos==='headacc'&&e&&e.tags.includes('mask')?'mask':pos;vary=pos;}
  return {w,kind,vary};}
{const _th=wduThumb;wduThumb=function(cv){if(!pl2D())return _th.apply(this,arguments);const t=cv.dataset.th;if(!t)return true;let {w,kind,vary}=wu2TileW(t);
  const sec=cv.closest('.wdSec'),S0=sec&&wduTab()[2][+sec.dataset.si];if(S0&&S0.when==='lowcut')kind='neckline';
  if(!pl2Ok(w,'idle')){const c=WDU_CROP[kind.startsWith('pat_')?'pat':kind==='mask'?'headacc':kind==='neckline'?'top':kind]||WDU_CROP.hair;wu2Unsize(cv,c[2],c[3]);return _th.apply(this,arguments);}   // (today's thumbnail, as the world draws such a look)
  const c=wu2Tile(w,kind,vary);if(!c){WU2.wait.add(wduThumbsAll);return false;}
  wu2Put(cv,c,96,80);cv.dataset.ok=wduSig();return true;};}   // (the box: .wdT, 96x80)
// the body isn't in wduSig (the thumbnails' mark): a new body draws every thumbnail again, and the tab's sections where they change
{const _im=wduIdMark;wduIdMark=function(){const r=_im.apply(this,arguments);if(WDU.on&&S.look.body!==WU2.bd){WU2.bd=S.look.body;let re=false;try{re=wu2Shape()!==WU2.shape;}catch(e){}
    if(re)wduRender(true);else{const P=$('wdPanel');if(P)for(const c of P.querySelectorAll('canvas[data-th]'))delete c.dataset.ok;wduThumbsAll();}}return r;};}
// the cleavage option draws nothing on the male body (CLOTHES2.md: female body only): there the neckline row, two identical pictures, isn't offered
{const _wi=wduItems;wduItems=function(sec){if(sec&&sec.when==='lowcut'&&wdBodyOf(S.look.w)==='m')return [];return _wi.apply(this,arguments);};}
// what you changed last: the figure keeps the layers under it while you try that section's items one after another
{const _s=wduSet;wduSet=function(pos){WU2.vary=pos;return _s.apply(this,arguments);};}
{const _s=wduSetPat;wduSetPat=function(g){WU2.vary='pat:'+g;return _s.apply(this,arguments);};}
// ---- the figure: the clip and facing you chose, one row composed at a time for this look, drawn at the v2 frame's own size (the
// canvas is 96x128 in today's box), the tool's back part behind and its front part in front
function wu2PvClip(){const [,tool,clip]=WDU_ANIM[WDU.anim];return tool?WU2_TOOL[tool]:clip==='idle'||clip==='run'?clip:'walk';}
// one clip's row in one facing (n frames) for the figure, kept; make: compose it now if it isn't kept
function wu2Row(w,clip,dir,n,make){const C=pl2D().clips[clip],w2=C.tool?wu2ToolW(w,C.group):w,key=wdSig(w2)+'|'+(w2.h2g||'')+'|'+clip+'|'+dir+'|'+n;let r=WU2.rows.get(key);
  if(r){WU2.rows.delete(key);WU2.rows.set(key,r);return r;}if(!make)return null;const D=wu2Rows(w2,clip,dir,n,WU2.vary);if(!D)return null;r=wdCanvas(D.width,D.height);r.getContext('2d').putImageData(D,0,0);r.__id=++WU2.id;
  WU2.rows.set(key,r);if(WU2.rows.size>16)WU2.rows.delete(WU2.rows.keys().next().value);return r;}
function wu2Shadow(g){g.fillStyle='rgba(10,14,8,.35)';for(let y=-4;y<=4;y++){const h=Math.floor(16*Math.sqrt(Math.max(0,1-(y/4.4)*(y/4.4))));if(h>0)g.fillRect(48-h,120+y,h*2,1);}}
// the figure's box (wardui378: 192x256 inside 6/26 px of padding; a phone upright 96x128 in 4/8, on its side 96x128 in 2/4): the canvas at
// whole device pixels, the padding taking up the rest, so the framed box keeps today's size
function wu2PvFit(cv){const up=matchMedia('(max-width:640px)').matches,side=!up&&matchMedia('(max-height:520px) and (min-width:641px)').matches;
  wu2Size(cv,96,128,up||side?96:192,up||side?128:256,up?[4,8]:side?[2,4]:[6,26]);}
// true: drawn from v2 (or its sheets still loading: the last frame stays); false: this look and clip are drawn from today's path. A new look or
// facing shows at once standing (the idle's first frame in that facing: one frame, on the layers the tiles keep), and the clip's whole row is
// composed when the page is idle (a walk is 8 frames: 0.4 s on a phone slowed 4x, which held up the thumbnails and every click)
function wu2PvDraw(now,cv){const d=pl2D(),w=S.look.w,clip=wu2PvClip(),C=d.clips[clip],dir=WDU_DIRS[WDU.dir];if(!C||!pl2Ok(w,clip))return false;
  const bd=pl2Body(w);let kind=C.tool?clip:null;WU2.pv={g:C.group};
  if(cv.width!==96||cv.height!==128){cv.width=96;cv.height=128;WU2.last='';}wu2PvFit(cv);
  let r=wu2Row(w,clip,dir,C.n,false),still=false;
  if(!r){const job=wdSig(w)+'|'+clip+'|'+dir;if(WU2.job!==job){WU2.job=job;const run=()=>{if(WU2.job!==job||!WDU.on)return;WU2.job=null;try{if(pl2D()&&clip===wu2PvClip()&&dir===WDU_DIRS[WDU.dir]&&wdSig(S.look.w)+'|'+clip+'|'+dir===job)wu2Row(S.look.w,clip,dir,C.n,true);}catch(e){}};
      if(typeof requestIdleCallback==='function')requestIdleCallback(run,{timeout:300});else setTimeout(run,80);}
    if(!pl2Ok(w,'idle'))return true;r=wu2Row(w,'idle',dir,wu2Dots(w)?4:1,true);if(!r)return true;still=true;kind=null;}
  let T=null;if(kind){T=pl2Tool(kind,bd,pl2Grade(kind));if(!T&&!PL2.force)return true;}
  const f=still?0:C.loop?pl2Loop(C,now/1000):pl2At(C,now%pl2Tot(C)),dk=r.__id+'|'+f+'|'+(T?1:0);if(WU2.last===dk)return true;WU2.last=dk;
  const g=cv.getContext('2d');g.imageSmoothingEnabled=false;g.clearRect(0,0,96,128);wu2Shadow(g);
  const fi=d.facings.indexOf(dir),F=d.frame,parts=kind?pl2Parts(pl2Pt(bd,clip,dir,f),kind):{};
  if(T&&parts.back)wu2ToolPart(g,T,fi,f);
  g.drawImage(r,f*F.fw,0,F.fw,F.fh,0,0,F.fw,F.fh);
  if(T&&parts.front)wu2ToolPart(g,T,d.facings.length+fi,f);
  return true;}
// one part of a tool frame on the figure's canvas, at the body's anchor (pl2ToolPart's placement at the v2 frame's own size; a packed tool
// canvas, pl2Tool's c.box, holds each row's frames in one box)
function wu2ToolPart(g,T,r,f){const d=pl2D(),TF=d.tool,F=d.frame,x=F.ax-TF.ax,y=F.ay-TF.ay;
  if(T.box){const b=T.box[r];if(!b||!b[2]||!b[3])return;const [x0,y0,w,h,ay]=b;g.drawImage(T,f*w,ay,w,h,x+x0,y+y0,w,h);return;}
  g.drawImage(T,f*TF.fw,r*TF.fh,TF.fw,TF.fh,x,y,TF.fw,TF.fh);}
{const _pv=wduPreview;wduPreview=function(now){if(!WDU.on)return;const cv=$('cPrev');let ok=false;
  if(cv&&pl2D())try{ok=wu2PvDraw(now,cv);}catch(e){console.error&&console.error('wu2',e);}
  if(ok){requestAnimationFrame(wduPreview);return;}
  WU2.pv=null;if(cv){if(cv.dataset.wu2)delete cv.dataset.wu2;if(cv.width!==48||cv.height!==64){cv.width=48;cv.height=64;WDU.pvLast='';}}return _pv.apply(this,arguments);};}
// ---- the saved outfits: each slot's figure from v2 (wardui378's box: 72x96)
{const _sd=wduSlotDraw;wduSlotDraw=function(cv,w){const w2=pl2D()&&wu2W(w,S.look.body);if(!w2||!pl2Ok(w2,'idle')){wu2Unsize(cv,48,64);return _sd.apply(this,arguments);}
  const D=wu2Rows(w2,'idle','S',wu2Dots(w2)?4:1);if(!D){WU2.wait.add(()=>{if(cv.isConnected)wduSlotDraw(cv,w);});return;}
  const c=wdCanvas(96,128),g=c.getContext('2d'),f=wdCanvas(96,128);wu2Shadow(g);f.getContext('2d').putImageData(D,0,0,0,0,96,128);g.drawImage(f,0,0);wu2Put(cv,c,96,128);};}
// ---- the photo maker's two pictures, the head close up and the whole figure, from v2
{const _pd=phDraw;phDraw=function(el,w){const w2=pl2D()&&wu2W(w,S.look.body);
  if(!w2||!pl2Ok(w2,'idle')){for(const [id,a,b] of [['#phPrev',32,32],['#phBody',48,64]]){const c=el.querySelector(id);if(c)wu2Unsize(c,a,b);}return _pd.apply(this,arguments);}
  const D=wu2Rows(w2,'idle','S',wu2Dots(w2)?4:1);if(!D){WU2.wait.add(()=>{if(PH.el===el&&PH.C&&wdEnc(phLook(PH.C,PH.pick))===wdEnc(w))phDraw(el,w);});return;}
  const f=wdCanvas(96,128);f.getContext('2d').putImageData(D,0,0,0,0,96,128);const sm=matchMedia('(max-width:520px)').matches;   // (photo381's boxes: 160 and 120x160, on a phone 96 and 72x96)
  const cv=el.querySelector('#phPrev');if(cv){const h=wdCanvas(64,64);h.getContext('2d').drawImage(f,16,20,64,64,0,0,64,64);wu2Put(cv,h,sm?96:160,sm?96:160);}
  const bv=el.querySelector('#phBody');if(bv){const b=wdCanvas(96,128),g=b.getContext('2d');wu2Shadow(g);g.drawImage(f,0,0);wu2Put(bv,b,sm?72:120,sm?96:160);}};}
// ---- reading ahead: once the screen is open and has drawn what it shows, every other tab's tiles are composed in idle time, their sheets asked
// for below anything the screen wants (four at a time) and let go as soon as the tile is made (its rows are kept), so a tab's first open is
// drawing only. At the title the Hair and Tops tabs are read ahead the same way, for the maker New game opens on, with the body it will give you; a saved
// game continued instead lets all of it go. The tiles are the ones wardui378 will draw (its own section HTML)
const WU2_AHEAD=['hair','tops','bottoms','head','outer','shoes','face','makeup','eyewear','jewel','acc'];
function wu2Plan(){const out=[],cur=WU2.title?null:WDU.tab;for(const id of WU2.title?['hair','tops']:WU2_AHEAD){if(id===cur)continue;const t=WDU_TABS.find(x=>x[0]===id);if(!t||!wduTabShown(t))continue;
    t[2].forEach((sec,i)=>{for(const m of wduSecHtml(sec,i,false).matchAll(/data-th="([^"]+)"/g))out.push([m[1],sec.when==='lowcut']);});}return out;}
function wu2Ahead(){if(WU2.at||!(WDU.on||WU2.title)||!pl2D())return;const go=dl=>{WU2.at=0;try{wu2AheadRun(dl);}catch(e){console.error&&console.error('wu2',e);}};
  WU2.at=typeof requestIdleCallback==='function'?requestIdleCallback(go,{timeout:1500}):setTimeout(go,150);}
// a read-ahead tile's own sheets, once it is made: let go (not the look's own)
function wu2Lets(w){const pin=wu2Pinned();for(const x of wu2Hl(w,'idle')||[]){const s=pl2Src(x.e);if(!pin.has(s)&&WU2.req.has(s)&&!WU2.pend.has(s))wu2Let(s);}}
function wu2AheadRun(dl){if(!(WDU.on||WU2.title)||!pl2D()||!S.look||!S.look.w)return;
  if(WDU.on&&(WDU.q.length||WDU.qt||WU2.q.length||WU2.job)){wu2Ahead();return;}   // (the screen's own tiles and figure first)
  const sig=wduSig()+'|'+(S.look.body||WU2.tbd)+'|'+(WU2.title?'t':WDU.tab);if(!WU2.plan||WU2.planSig!==sig){WU2.planSig=sig;WU2.plan=wu2Plan();}
  const t0=performance.now(),left=()=>dl&&dl.timeRemaining?dl.timeRemaining():10-(performance.now()-t0);let tries=WU2.plan.length;
  while(WU2.plan.length&&tries-->0&&left()>4){const [t,neck]=WU2.plan[0];let {w,kind,vary}=wu2TileW(t);if(neck)kind='neckline';
    if(!pl2Ok(w,'idle')){WU2.plan.shift();continue;}
    const busy=WU2.ql.length+WU2.flyL>=6,c=wu2Tile(w,kind,vary,busy?2:true);
    if(c){WU2.plan.shift();wu2Lets(w);continue;}
    WU2.plan.push(WU2.plan.shift());}
  if(WU2.plan.length)wu2Ahead();else if(WU2.title)WU2.titleDone=true;}
// the title: the Hair and Tops tabs ahead of New game; a game started without the maker lets it go
setInterval(()=>{try{if(WDU.on||PH.el)return;const t=S.mode==='title';
  if(t&&!WU2.title&&!WU2.titleDone&&pl2D()&&S.look&&S.look.w&&typeof gdOf==='function'&&typeof bdOf==='function'){const g=gdOf(S.look)||(typeof gdSuggest==='function'?gdSuggest(S.look):'');
    WU2.tbd=bdOf(S.look)||(g==='w'?'f':'m');WU2.title=true;wu2Ahead();}
  else if(!t&&(WU2.title||WU2.titleDone)){WU2.title=false;WU2.titleDone=false;WU2.tbd='';wu2Release();WU2.th.clear();}}catch(e){}},1000);
// ---- W6: a section that comes or goes with what you wear (the neckline row with a low-cut top, a pattern grid with a top that takes one)
// or with your body appears at once: the tab is drawn again, where it was scrolled to
function wu2Shape(){const t=wduTab(),w=S.look.w,lb=wdLegacyBody(w);return (S.look.body||'')+'#'+t[2].map(s=>{
  if(s.pos){let it=wduItems(s);if(s.pos==='top'&&!lb)it=it.filter(e=>!e.flags.includes('legacyBody'));return s.pos+(lb&&/^(bottom|outer|shoes)$/.test(s.pos)?'!':':')+it.map(e=>e.id).join(',');}
  if(s.pat){const it=wdGet(w,s.pat);return 'pat:'+(s.pat==='top'&&lb?!!(it&&it.slots.includes('toppat')):!!(it&&!it.flags.includes('legacyBody')&&it.flags.includes('pattern')));}
  return '';}).join('|');}
{const _r=wduRender;wduRender=function(){const r=_r.apply(this,arguments);try{WU2.shape=wu2Shape();}catch(e){}wu2Ahead();return r;};}
{const _ch=wduChanged;wduChanged=function(full){const r=_ch.apply(this,arguments);if(!full&&WDU.on)try{if(wu2Shape()!==WU2.shape)wduRender(true);}catch(e){}wu2Ahead();return r;};}
// ---- opening and closing: the sheets and kept rows are let go with the screen
{const _o=wduOpen;wduOpen=function(){WU2.title=false;WU2.titleDone=false;WU2.tbd='';const r=_o.apply(this,arguments);WU2.bd=S.look.body;WU2.plan=null;wu2Ahead();return r;};}
{const _c=wduClose;wduClose=function(){const r=_c.apply(this,arguments);if(!PH.el)wu2Release();return r;};}
{const _pc=phClose;phClose=function(){const r=_pc.apply(this,arguments);if(!WDU.on)wu2Release();return r;};}
// (a resize can change the interface zoom or leave v2: every picture is drawn again, from its kept copy)
{let rt=0;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(()=>{WU2.zt=0;const P=$('wdPanel');if(!WDU.on||!P)return;
  for(const c of P.querySelectorAll('canvas[data-th]'))delete c.dataset.ok;WDU.pvLast='';WU2.last='';wduThumbsAll();},150);});}
// ---- for the tests (test_wardui2.js) and the judge sheets
window.__wu2={rows:(w,clip,dir,n,vary)=>{const D=wu2Rows(w,clip,dir,n,vary);if(!D)return null;const c=wdCanvas(D.width,D.height);c.getContext('2d').putImageData(D,0,0);return c;},
  tileW:t=>wu2TileW(t),toolW:(w,g)=>wu2ToolW(w,g),tile:(w,kind,vary)=>wu2Tile(w,kind,vary),crop:WU2_CROP,w:wu2W,release:wu2Release,shape:()=>wu2Shape(),fit:wu2Fit,
  clear:()=>{WU2.th.clear();WU2.rows.clear();WU2.pre.clear();WU2.preN=0;WU2.raw.clear();WU2.rawN=0;WU2.ord.clear();},
  st:()=>({plan:WU2.plan?WU2.plan.length:-1,title:WU2.title,titleDone:WU2.titleDone,ql:WU2.ql.length,n:WU2.n,ms:WU2.ms,hit:WU2.hit,th:WU2.th.size,rows:WU2.rows.size,pre:WU2.pre.size,preMB:WU2.preN/1048576,raw:WU2.raw.size,rawMB:WU2.rawN/1048576,req:WU2.req.size,pend:WU2.pend.size,wait:WU2.wait.size,sc:WU2.sc,
    bytes:[...WU2.req.keys()].reduce((a,s)=>a+(HD.img[s]?HD.img[s].width*HD.img[s].height*4:0),0)})};
})();
