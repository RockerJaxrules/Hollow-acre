/* ================= the redrawn creatures, behind ?v3=1 (docs/V3_BUILD.md; drawn in tools/art2x/reset/creatures_f.py, put together in
   creatures_clips.py): the Hollow (on its post, standing, walking), the crows, the hens, and Tuck, Grandpa's dog. Stand-ins until they pass their critics.
   Their pictures are loose files in spr/v3/creatures/, written with the table below by `python3 -I creatures_clips.py install`; nothing
   here says where a drawing is by hand. Each creature's pictures go in together or not at all: until then, or if one is missing, it is
   today's, whole. The hunt is src/keep3.js's: this file only gives it pictures and light, through the names it already calls. It never
   sees a body change while it can be looked at, so the pictures wait for a moment when nothing of it is on the screen. The switch off: no
   request, nothing wrapped. ================= */
/* made by tools/art2x/reset/creatures_clips.py install */ const CRT3_T={"candle":{"1/0":[-22,-137,0],"1/1":[-22,-138,0],"1/2":[-22,-139,0],"1/3":[-22,-138,0],"1/4":[-22,-137,0],"1/5":[-22,-138,0],"1/6":[-22,-139,0],"1/7":[-22,-138,0],"5/0":[-15,-138,0],"17/0":[-22,-138,0],"5/1":[-15,-138,0],"17/1":[-22,-137,0],"5/2":[-16,-137,0],"17/2":[-22,-137,0],"5/3":[-17,-136,0],"17/3":[-22,-138,0],"2/0":[-1,-132,1],"2/1":[-1,-133,1],"2/2":[0,-134,1],"2/3":[1,-133,1],"2/4":[1,-132,1],"2/5":[1,-133,1],"2/6":[0,-134,1],"2/7":[-1,-133,1],"6/0":[0,-134,1],"18/0":[-4,-126,1],"6/1":[0,-134,1],"18/1":[-4,-125,1],"6/2":[0,-134,1],"18/2":[-4,-125,1],"6/3":[-1,-134,1],"18/3":[-4,-126,1],"3/0":[22,-137,2],"3/1":[22,-138,2],"3/2":[22,-139,2],"3/3":[22,-138,2],"3/4":[22,-137,2],"3/5":[22,-138,2],"3/6":[22,-139,2],"3/7":[22,-138,2],"7/0":[15,-138,2],"19/0":[22,-138,2],"7/1":[15,-138,2],"19/1":[22,-137,2],"7/2":[16,-137,2],"19/2":[22,-137,2],"7/3":[17,-136,2],"19/3":[22,-138,2],"9/0":[-1,-134,1],"9/1":[-1,-134,1],"9/3":[-16,-144,0],"9/4":[16,-144,2],"9/5":[-10,-138,0],"9/6":[10,-138,2],"9/7":[-1,-134,1],"10/5":[-1,-134,1],"10/6":[0,-134,1]},"lights":{"candle":[[22,[255,128,44],0.85],[26,[255,128,44],0.85],[22,[255,128,44],0.85]],"spill":[[13,34,13,[255,116,40],0.38],[0,28,17,[255,116,40],0.42],[-13,34,13,[255,116,40],0.38]],"claw":[-27,-66,34,[255,158,92],1],"body":[[[-3,-84,32,[255,158,92],0.8],[-4,-42,26,[255,158,92],1]],[[0,-84,38,[255,158,92],0.85],[-29,-42,24,[255,158,92],1],[29,-42,24,[255,158,92],0.85]],[[3,-84,32,[255,158,92],0.8],[4,-42,26,[255,158,92],1]]],"near":[[1.5,1],[3,0.72],[5.5,0.22],[9,0]],"heat":[[1.5,1.3,[1,1,1]],[3,1.12,[1,0.96,0.86]],[5.5,0.72,[0.9,0.6,0.34]],[9,0.42,[0.62,0.32,0.14]]]},"post":["S","L","N","NW","NE","SW","SE","T"],"crow":["perch","peck","look","fly0","fly1","fly2","lean","hop","crouch","push"],"tuck":{"stand":{"ms":[900,900],"px":0,"row":{"S":[0,2],"E":[1,2],"W":[2,2],"N":[3,2]}},"tail":{"ms":[160,130,160,130],"px":0,"row":{"E":[4,4],"W":[5,4],"N":[6,4]}},"walk":{"ms":[120,120,120,120,120,120,120,120],"px":2,"row":{"E":[7,8,2],"W":[8,8,2],"S":[9,8,2],"N":[10,8,2]}},"trot":{"ms":[90,90,90,90,90,90],"px":6,"row":{"E":[11,6],"W":[12,6]}},"sit":{"ms":[160,160,1200,1200],"px":0,"row":{"E":[13,4],"W":[14,4],"S":[15,3]}},"lie":{"ms":[240,180,240,1600,1500],"px":0,"row":{"E":[16,5],"W":[17,5],"S":[18,5]}},"eat":{"ms":[220,180,220,180,150,700,260,150],"px":0,"row":{"E":[19,8],"W":[20,8]}},"lean":{"ms":[220,220,1800,1500],"px":0,"row":{"E":[21,4],"W":[22,4]}},"bowl":{"ms":[1000],"px":0,"row":{"E":[23,1],"W":[24,1]}},"empty":{"ms":[1000],"px":0,"row":{"E":[25,1],"W":[26,1]}},"watch":{"ms":[1600,1500],"px":0,"row":{"E":[27,2],"W":[28,2],"S":[29,2]}},"leaf":{"ms":[900,900],"px":0,"row":{"S":[30,2],"E":[31,2],"W":[32,2],"N":[33,2]}},"wary":{"ms":[1100,900],"px":0,"row":{"E":[34,2],"W":[35,2],"N":[36,2]}},"back":{"ms":[120,120,120,120,120,120,120,120],"px":2,"row":{"E":[37,8,2],"W":[38,8,2],"N":[39,8,2]}},"thump":{"ms":[460,300],"px":0,"row":{"E":[40,2],"W":[41,2]}},"dig":{"ms":[120,120,120,120,120,120,700],"px":0,"row":{"E":[42,7],"W":[43,7]}},"growl":{"ms":[200,140],"px":0,"row":{"E":[44,2],"W":[45,2],"S":[46,2],"N":[47,2]}},"leafwalk":{"ms":[120,120,120,120,120,120,120,120],"px":2,"row":{"S":[48,8,2],"E":[49,8,2],"W":[50,8,2],"N":[51,8,2]}}},"tag":[[[24,29],[24,29]],[[32,28],[32,28]],[[16,28],[16,28]],[0,0],[[32,28],[32,28],[32,28],[32,28]],[[16,28],[16,28],[16,28],[16,28]],[0,0,0,0],[[32,28],[32,28],[32,28],[32,28],[32,28],[32,28],[32,28],[32,28]],[[16,28],[16,28],[16,28],[16,28],[16,28],[16,28],[16,28],[16,28]],[[24,29],[24,29],[24,28],[24,28],[24,29],[24,29],[24,28],[24,28]],[0,0,0,0,0,0,0,0],[[32,28],[32,29],[32,27],[32,28],[32,29],[32,27]],[[16,28],[16,29],[16,27],[16,28],[16,29],[16,27]],[[32,28],[31,28],[29,25],[29,25]],[[16,28],[17,28],[19,25],[19,25]],[[24,29],[24,24],[24,24]],[[29,25],[29,29],[32,34],[24,35],[24,35]],[[19,25],[19,29],[16,34],[24,35],[24,35]],[[24,24],[24,28],[17,32],[30,31],[30,31]],[[31,33],[31,35],[31,33],[31,35],[31,32],[32,28],[32,28],[31,32]],[[17,33],[17,35],[17,33],[17,35],[17,32],[16,28],[16,28],[17,32]],[[24,24],[24,24],[28,26],[28,26]],[[24,24],[24,24],[20,26],[20,26]],[0],[0],[0],[0],[[32,34,36,23],[32,34,36,23]],[[16,34,11,23],[16,34,11,23]],[[17,34,14,22,20,22],[17,34,14,22,20,22]],[[24,29],[24,29]],[[32,28],[32,28]],[[16,28],[16,28]],[0,0],[[28,31],[28,31]],[[19,31],[19,31]],[0,0],[[31,32],[30,31],[30,32],[30,32],[30,31],[30,31],[31,32],[31,32]],[[17,32],[17,31],[17,32],[17,32],[17,31],[17,31],[17,32],[17,32]],[0,0,0,0,0,0,0,0],[[24,35],[24,35]],[[24,35],[24,35]],[[32,34],[32,34],[32,34],[32,34],[32,34],[32,34],[32,34]],[[16,34],[16,34],[16,34],[16,34],[16,34],[16,34],[16,34]],[[31,32],[31,32]],[[17,32],[17,32]],[0,0],[0,0],[[24,29],[24,29],0,0,[24,29],[24,29],0,0],[[32,28],[32,28],[32,28],[32,28],[32,28],[32,28],[32,28],[32,28]],[[16,28],[16,28],[16,28],[16,28],[16,28],[16,28],[16,28],[16,28]],[0,0,0,0,0,0,0,0]],"hen":{"coats":["white","russet","grey"],"px":3,"clip":{"stand":{"ms":[1600,260],"row":{"E":[0,2],"W":[1,2],"S":[2,2],"N":[3,2]}},"walk":{"ms":[110,110,110,110],"row":{"E":[4,4],"W":[5,4],"S":[6,4],"N":[7,4]}},"peck":{"ms":[260,70,140,90,240],"row":{"E":[8,5],"W":[9,5]}},"caught":{"ms":[1000],"row":{"E":[10,1],"W":[11,1],"S":[12,1]}},"roost":{"ms":[1500,1300],"row":{"E":[13,2],"W":[14,2],"S":[15,2]}}},"rows":16},"cow":{"coats":["pied","tan"],"px":2,"clip":{"stand":{"ms":[1300,240,240,240,110,110,200,120,120],"row":{"E":[0,9],"W":[1,9]}},"look":{"ms":[2200,150,500,150],"row":{"E":[2,4],"W":[3,4]}},"graze":{"ms":[460,110,170,130],"row":{"E":[4,4],"W":[5,4]}},"walk":{"ms":[150,150,150,150,150,150,150,150],"row":{"E":[6,8],"W":[7,8]}},"lie":{"ms":[1500,260,260,260],"row":{"E":[8,4],"W":[9,4]}},"lielook":{"ms":[2400,150],"row":{"E":[10,2],"W":[11,2]}}},"rows":12},"goat":{"coats":["belled","bare"],"px":2,"clip":{"stand":{"ms":[1100,190,190,190,700,110,110,110],"row":{"E":[0,8],"W":[1,8]}},"look":{"ms":[2600,130,900,130],"row":{"E":[2,4],"W":[3,4]}},"bleat":{"ms":[420,260,500],"row":{"E":[4,3],"W":[5,3]}},"graze":{"ms":[380,90,150],"row":{"E":[6,3],"W":[7,3]}},"walk":{"ms":[130,130,130,130,130,130,130,130],"row":{"E":[8,8],"W":[9,8]}},"lie":{"ms":[1300,210,210,210],"row":{"E":[10,4],"W":[11,4]}},"lielook":{"ms":[2600,130],"row":{"E":[12,2],"W":[13,2]}}},"rows":14},"sheep":{"coats":["white","brown"],"px":2,"clip":{"stand":{"ms":[1500,230,230,230,900,120,120,120],"row":{"E":[0,8],"W":[1,8]}},"look":{"ms":[2800,140],"row":{"E":[2,2],"W":[3,2]}},"graze":{"ms":[360,90,140],"row":{"E":[4,3],"W":[5,3]}},"walk":{"ms":[140,140,140,140,140,140,140,140],"row":{"E":[6,8],"W":[7,8]}},"lie":{"ms":[1700,250,250,250],"row":{"E":[8,4],"W":[9,4]}},"lielook":{"ms":[3000,140],"row":{"E":[10,2],"W":[11,2]}}},"rows":12},"horse":{"coats":["plain","ribbons"],"px":2,"clip":{"stand":{"ms":[1900,130,900,100,170,100,1300,700],"row":{"E":[0,8],"W":[1,8]}},"look":{"ms":[2600,140,900,140],"row":{"E":[2,4],"W":[3,4]}},"graze":{"ms":[520,120,190,140],"row":{"E":[4,4],"W":[5,4]}},"uneasy":{"ms":[620,90,150,90,420,360],"row":{"E":[6,6],"W":[7,6]}},"walk":{"ms":[140,140,140,140,140,140,140,140],"row":{"E":[8,8],"W":[9,8]}}},"rows":10},"doe":{"coats":["plain"],"px":3,"clip":{"stand":{"ms":[1500,170,800,600],"row":{"E":[0,4],"W":[1,4]}},"look":{"ms":[1700,160,700,160],"row":{"E":[2,4],"W":[3,4]}},"graze":{"ms":[480,110,180,120],"row":{"E":[4,4],"W":[5,4]}},"alarm":{"ms":[420,150,130],"row":{"E":[6,3],"W":[7,3]}},"walk":{"ms":[110,110,110,110,110,110,110,110],"row":{"E":[8,8],"W":[9,8]}},"run":{"ms":[80,80,80,80,80,80],"row":{"E":[10,6],"W":[11,6]},"px":18},"front":{"ms":[2100,170,1200,900],"row":{"S":[12,4]}}},"rows":13},"stag":{"coats":["plain"],"px":3,"clip":{"stand":{"ms":[1500,170,800,600],"row":{"E":[0,4],"W":[1,4]}},"look":{"ms":[1700,160,700,160],"row":{"E":[2,4],"W":[3,4]}},"graze":{"ms":[480,110,180,120],"row":{"E":[4,4],"W":[5,4]}},"alarm":{"ms":[420,150,130],"row":{"E":[6,3],"W":[7,3]}},"walk":{"ms":[110,110,110,110,110,110,110,110],"row":{"E":[8,8],"W":[9,8]}},"run":{"ms":[80,80,80,80,80,80],"row":{"E":[10,6],"W":[11,6]},"px":18},"front":{"ms":[2100,170,1200,900],"row":{"S":[12,4]}}},"rows":13}}; /* end */
const CRT3={on:{},cv:new Map(),burn:null,burnK:''};   // on: whose pictures are in; cv: cells cut out of the sheets
const CRT3_FILES={hollow:['hollow','hollow_lit','scarecrow'],crow:['crow'],tuck:['tuck','tuck_night']};
const crt3Src=f=>'spr/v3/creatures/'+f+'.png';
// a cell of a sheet as a canvas of its own (flip: mirrored)
function crt3Cut(f,w,h,col,row,flip){const key=[f,col,row,flip?1:0].join();let c=CRT3.cv.get(key);if(c)return c;c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');if(flip){g.translate(w,0);g.scale(-1,1);}
  g.drawImage(IMG[crt3Src(f)],col*w,row*h,w,h,0,0,w,h);CRT3.cv.set(key,c);return c;}

// ================= the Hollow. Its sheet keeps today's rows (walk 0-3, standing 4-7, close 16-19, in the order N W S E), so whoever reads it by row finds it
// where a post pose is: v as src/keep3.js asks (S L N NW NE SW SE; T, its head right round, for a scene; f+N W S E standing free), lit: the candle in its head
function crt3Post(v,lit){if(v[0]==='f'){const r='NWSE'.indexOf(v[1]);return lit?[4+r,0]:[10,r];}const i=CRT3_T.post.indexOf(v);return [lit?9:8,i<0?1:i];}
function crt3HollowIn(){const src=crt3Src('hollow'),R=(a,n)=>({N:[a,n],W:[a+1,n],S:[a+2,n],E:[a+3,n]}),up=R(4,1),near=R(16,4);
  // it stands dead still: idle is one frame. The little it can do for a scene is 'creak'. A pose nobody has redrawn is its standing one
  Object.assign(SPR.hollow,{src,fw:96,fh:176,ax:48,ay:171,clips:{walk:R(0,8),idle:up,creak:R(4,4),lunge:near,thrust:near,slash:near,crawl:up,sit:up,scream:up,spellcast:up,hurt:{S:[6,1]}}});
  delete SPR.scarecrow.px;Object.assign(SPR.scarecrow,{src:crt3Src('scarecrow'),fw:96,fh:176,ax:48,ay:171});CRT3.on.hollow=1;
  // whatever was cut out of the old ones is forgotten
  const drop=(m,re)=>{for(const k of [...m.keys()])if(re.test(k))m.delete(k);};
  if(typeof KP3!=='undefined')drop(KP3.art,/^(crow|post$|lit)/);
  // where things are on the new drawing, for what the hunt draws itself: the glints of its eyes, the crows' feet on the bar (the third's on its head: CRT3_CROWN)
  if(typeof KP3_ART!=='undefined'){Object.assign(KP3_ART.head,{0:[0,146],1:[-15,138],2:[0,134],3:[15,138]});Object.assign(KP3_ART,{near:[132,1.67],bar:[[0,-31,96],[1,25,96],[2,-1,149]]});}
  if(typeof CUT3_TINT!=='undefined')drop(CUT3_TINT,/^(hollow|scarecrow),/);if(typeof CUT3_POST!=='undefined')for(const k of Object.keys(CUT3_POST))delete CUT3_POST[k];
  for(const k of Object.keys(SILF))if(/^(hollow|scarecrow)/.test(k))delete SILF[k];if(typeof S98!=='undefined')S98.scareWet=null;}
// where a crow stands on its head, by how the head is turned: on the crown, clear of the stem
const CRT3_CROWN={S:[-1,149],L:[-7,154],N:[-7,148],NW:[-4,154],NE:[5,154],SW:[7,155],SE:[-8,155]};
// is any of it on the screen now? Then its new pictures wait
const crt3Seen=()=>typeof KP3!=='undefined'&&S.mode!=='title'&&(KP3.a>0||KP3.wa>0||!!cine);

// how the candle burns at a distance: a dull ember where it stands off, a fire close to you. [the lights' strength, the face's own colour]
function crt3Heat(d){const H=CRT3_T.lights.heat;let i=0;while(i<H.length-2&&d>H[i+1][0])i++;const a=H[i],b=H[i+1],u=clamp((d-a[0])/(b[0]-a[0]),0,1),m=(p,q)=>p+(q-p)*u;return [m(a[1],b[1]),a[2].map((v,k)=>m(v,b[2][k]))];}
// the lit holes of a cell over the dark, at the colour of that heat
function crt3Burn(row,col,x,z,a){if(!CRT3_T.candle[row+'/'+col]||a<=0)return;const t=crt3Heat(Math.hypot(P.x-x,P.z-z))[1].map(v=>Math.round(v*51)*5),k=[row,col,t].join();
  let c=CRT3.burn;if(!c){c=CRT3.burn=document.createElement('canvas');c.width=96;c.height=96;}
  if(CRT3.burnK!==k){CRT3.burnK=k;const g=c.getContext('2d'),im=IMG[crt3Src('hollow_lit')],put=()=>g.drawImage(im,col*96,row*176,96,96,0,0,96,96);g.globalCompositeOperation='source-over';g.clearRect(0,0,96,96);put();
    g.globalCompositeOperation='multiply';g.fillStyle='rgb('+t+')';g.fillRect(0,0,96,96);g.globalCompositeOperation='destination-in';put();}
  ctx2.save();ctx2.globalAlpha=clamp(a,0,1);ctx2.drawImage(c,Math.round(sx(x))-48,Math.round(sz(z))-171);ctx2.restore();}
// and its light in the dark round it: the face, the collar under it
function crt3Glow(row,col,x,z,a){const q=CRT3_T.candle[row+'/'+col];if(!q||a<=0)return;const T=CRT3_T.lights,k=a*crt3Heat(Math.hypot(P.x-x,P.z-z))[0],X=sx(x)+q[0],Y=sz(z)+q[1],c=T.candle[q[2]],s=T.spill[q[2]];
  glowAt(X,Y,c[0],c[1],Math.min(1,c[2]*k));glowAt(X+s[0],Y+s[1],s[2],s[3],Math.min(1,s[4]*k));
  // close to, it runs down the front of it as well: the chest and each hand, or the claw it holds out
  const n=a*crt3Near(Math.hypot(P.x-x,P.z-z));if(n>0)T.body[q[2]].forEach((b,i)=>{if(i===1&&T.claw&&row===18)b=T.claw;glowAt(sx(x)+b[0],sz(z)+b[1],b[2],b[3],Math.min(1,b[4]*n));});}
function crt3Near(d){const N=CRT3_T.lights.near;if(d<=N[0][0])return N[0][1];for(let i=1;i<N.length;i++)if(d<N[i][0])return N[i-1][1]+(N[i][1]-N[i-1][1])*(d-N[i-1][0])/(N[i][0]-N[i-1][0]);return N[N.length-1][1];}

// ================= Tuck, for whoever places him (a chapter): this file puts him nowhere. dir N W S E; t: seconds since the clip began, or for walk, trot,
// leafwalk and back (growling, a step at a time backward) the metres he has covered, so his paws keep to the ground. o: {ctx, alpha, back: sitting, lying down or leaning played backwards, to get up}.
// Clips: stand, tail, walk, trot, sit, lie (asleep), watch (lying, his eyes open), growl, eat (the bowl is in the picture), lean. A facing that
// isn't drawn is the nearest that is. 'bowl' and 'empty' are the tin bowl by itself, drawn from HIS feet: where it stands before he comes to it and
// after he's gone. TUCK3_AT, px to the right of his feet (to the left when dir is W): the middle of the bowl, and the feet of whoever he leans on;
// lean E is against somebody at his right on the screen, and he is drawn after them
const tuck3Has=()=>!!CRT3.on.tuck;
const TUCK3_ELSE={trot:'walk',sit:'stand',growl:'stand',tail:'stand'},TUCK3_AT={bowl:16,lean:22},TUCK3_TAG=[];
// how long he takes to sit, lie down or lean, in seconds
function tuck3Len(clip){const q=CRT3_T.tuck[clip];return q&&(clip==='sit'||clip==='lie'||clip==='lean')?q.ms.slice(0,-2).reduce((a,b)=>a+b,0)/1000:0;}
function tuck3Frame(clip,dir,t,back){const T=CRT3_T.tuck;let q=T[clip]||T.stand;if(!q.row[dir]){if(T[clip]&&!TUCK3_ELSE[clip])dir='E';else if(clip==='growl'&&dir!=='N')dir='S';else q=T[TUCK3_ELSE[clip]]||T.stand;}const r=q.row[dir],n=r[1];t=Math.max(0,t||0);
  if(q.px)return [r[0],Math.floor(t*PPM/(r[2]||q.px))%n];
  // down, then breathing; or loops
  const ms=q.ms.slice(q.ms.length-n),down=q===T.sit||q===T.lie||q===T.lean;let u=t*1000;
  if(down&&back){for(let i=n-2;i>0;i--){u-=ms[i-1];if(u<0)return [r[0],i-1];}return [r[0],0];}
  if(down){for(let i=0;i<n-2;i++){u-=ms[i];if(u<0)return [r[0],i];}return [r[0],n-2+(u%(ms[n-2]+ms[n-1])<ms[n-2]?0:1)];}
  u%=ms.reduce((a,b)=>a+b,0);for(let i=0;i<n;i++){u-=ms[i];if(u<0)return [r[0],i];}return [r[0],0];}
// after dark his collar goes over to tan leather and bright brass, or the moon would turn it into a dark red mark at his throat. o.night: how dark, 0 to 1
// (the game's own night unless a scene says so); the light pass then puts a pinpoint of warm light on the tag,
// and a fainter one on each eye when he's on watch: asleep and watching are told apart in the dark
function tuck3Draw(X,Y,clip,dir,t,o){if(!CRT3.on.tuck)return false;o=o||{};const g=o.ctx||ctx2,[r,f]=tuck3Frame(clip,dir||'S',t,o.back),a0=o.alpha===undefined?g.globalAlpha:1,a=o.alpha===undefined?a0:o.alpha,k=o.night===undefined?(cine?0:nightK):o.night,x=Math.round(X)-24,y=Math.round(Y)-37;
  g.globalAlpha=a;g.drawImage(IMG[crt3Src('tuck')],f*48,r*40,48,40,x,y,48,40);if(k>.02){g.globalAlpha=a*k;g.drawImage(IMG[crt3Src('tuck_night')],f*48,r*40,48,40,x,y,48,40);const q=CRT3_T.tag[r][f];if(q&&g===ctx2&&TUCK3_TAG.length<20)for(let i=0;i<q.length;i+=2)TUCK3_TAG.push([x+q[i],y+q[i+1],i?3:4,a*(i?.7:.4)]);}
  g.globalAlpha=a0;return true;}

// ================= the hens: one drawing in three coats (o.coat 0 white, 1 russet, 2 grey). Clips: stand, walk (t: the metres she has covered), peck (side on),
// roost (side on or facing us), and caught: stopped mid-step, one foot up, her face to you; caught going away, she stands side on. For the script's hens, that come only when
// your back is turned. A chapter that wants one of the yard's hens like that sets h.caught on her in HENS and takes it off again
function hen3Draw(X,Y,clip,dir,t,o){return herd3Draw('hen',24,22,12,20,X,Y,clip,dir,t,o);}
function herd3Draw(who,w,h,ax,ay,X,Y,clip,dir,t,o){if(!CRT3.on[who])return false;o=o||{};const g=o.ctx||ctx2,T=CRT3_T[who],q=T.clip[clip]||T.clip.stand,r=q.row[dir]||q.row[dir==='N'&&q.row.S&&clip!=='caught'?'S':'E'],n=r[1],k=((o.coat|0)%T.coats.length+T.coats.length)%T.coats.length;let f=0;t=Math.max(0,t||0);
  const px=q===T.clip.walk?T.px:q.px;if(px)f=Math.floor(t*PPM/px)%n;else{let u=t*1000%q.ms.slice(0,n).reduce((a,b)=>a+b,0);while(f<n-1&&(u-=q.ms[f])>=0)f++;}
  const a0=g.globalAlpha;if(o.alpha!==undefined)g.globalAlpha=o.alpha;g.drawImage(IMG[crt3Src(who)],f*w,(r[0]+k*T.rows)*h,w,h,Math.round(X)-(r===q.row.W?w-ax:ax),Math.round(Y)-ay,w,h);g.globalAlpha=a0;return true;}
// the yard's own hens (life.js, world379b.js) and a scene's: whoever draws today's hen gets this one, facing the way she goes, always in her own coat
function hen3For(x,y,f,o){const t=performance.now()/1000,i=o.ctx?-1:HENS.findIndex(h=>Math.round(sx(h.x))===Math.round(x)&&Math.round(sz(h.z))===Math.round(y)),h=HENS[i],side=o.flip?'W':'E',g=o.ctx||ctx2;
  g.fillStyle='rgba(20,14,22,.27)';g.beginPath();g.ellipse(Math.round(x),Math.round(y),7,2.5,0,0,Math.PI*2);g.fill();
  if(!h)return hen3Draw(x,y,f===2?'peck':'stand',side,t,{ctx:o.ctx,coat:0});
  const c=h.c3=h.c3||{x:h.x,z:h.z,g:0,d:side,at:0},dx=h.x-c.x,dz=h.z-c.z,d=Math.hypot(dx,dz);c.x=h.x;c.z=h.z;
  if(d>1e-5&&d<1){c.g+=d;c.at=t;c.d=Math.abs(dz)>Math.abs(dx)*1.25?(dz>0?'S':'N'):dx>0?'E':'W';if(c.d==='E'||c.d==='W')c.s=c.d;}
  hen3Draw(x,y,h.caught?'caught':f===2?'peck':t-c.at<.12?'walk':'stand',f===2&&!h.caught?side:h.caught&&c.d==='N'?c.s||side:c.d,t-c.at<.12&&f!==2&&!h.caught?c.g:t+i*.7,{coat:i});}
// ================= the cow: one drawing in two coats (o.coat 0 pied, 1 tan), side on both ways. Clips: stand (she chews), look (round at you), graze (or drinks), walk (t:
// the metres she has covered), lie, lielook. The cows standing about (shops.js, world379b.js, valley3.js) change by themselves: they walk the way they go, graze and stand by turns, and
// look round at you when you come close. A chapter that wants one still or lying sets clip3 on her object (e.clip3='lie') and takes it off again
function cow3Draw(X,Y,clip,dir,t,o){return herd3Draw('cow',80,56,31,50,X,Y,clip,dir,t,o);}
// every cow standing about: the old pen's, the farm's own, and the ones the valley sets down (valley3.js)
let _cow3L=null,_cow3N=-1;function cow3All(){const n=OBJ.length+COWS.length*1e5+FARM_COWS.length*1e7;if(n!==_cow3N){_cow3N=n;_cow3L=[...new Set(COWS.map(c=>c.e).concat(FARM_COWS,OBJ.filter(e=>/^cow_[12]$/.test(e.spr))))];}return _cow3L;}
function cow3For(name,x,y,o){const L=cow3All(),i=o.ctx?-1:L.findIndex(e=>Math.round(sx(e.x))===Math.round(x)&&Math.round(sz(e.z))===Math.round(y)),e=L[i],coat=name==='cow_2'?1:0;
  herd3Live('cow',e||null,x,y,(i+1)*4.7+(e?0:Math.abs(name.length+coat*3)),{ctx:o.ctx,coat,alpha:o.alpha,flip:o.flip});}
// ---- the goat (o.coat 0 with her bell, 1 without it) and the sheep (0 white, 1 brown): the cow's clips, and the goat's bleat as well. Nobody has put them anywhere yet
const HERD3={cow:[25,4.5],goat:[16,3.4],sheep:[16,3.4],horse:[24,4.6]};   // the shadow under four hooves
function goat3Draw(X,Y,clip,dir,t,o){return herd3Draw('goat',56,48,22,44,X,Y,clip,dir,t,o);}
function sheep3Draw(X,Y,clip,dir,t,o){return herd3Draw('sheep',56,46,21,42,X,Y,clip,dir,t,o);}
// ---- Ezra's horse, a bay mare (o.coat 0; 1: ribbons in her mane, the last evening). The cow's clips but for lying down, and 'uneasy': ears back, head up, lashing her tail, for the river and the pond
function horse3Draw(X,Y,clip,dir,t,o){return herd3Draw('horse',96,72,34,66,X,Y,clip,dir,t,o);}
// an animal going about its day: it walks the way it goes, grazes and stands by turns, and looks round at you when you come close; e.clip3 holds it to one clip
function herd3Live(who,e,x,y,ph,o){if(!CRT3.on[who])return false;const t=performance.now()/1000,g=o.ctx||ctx2,p=t+ph,R=HERD3[who],draw=who==='cow'?cow3Draw:who==='goat'?goat3Draw:who==='horse'?horse3Draw:sheep3Draw;
  g.fillStyle='rgba(20,14,22,.27)';g.beginPath();g.ellipse(Math.round(x),Math.round(y)-1,R[0],R[1],0,0,Math.PI*2);g.fill();
  const c=e?(e.c3=e.c3||{x:e.x,z:e.z,g:0,d:e.flip?'E':'W',at:-9}):{d:o.flip?'E':'W',g:0,at:-9},near=!o.ctx&&Math.hypot(sx(P.x)-x,sz(P.z)-y)<2.6*PPM;   // (today's cow faces W)
  if(e){const dx=e.x-c.x,dz=e.z-c.z,d=Math.hypot(dx,dz);c.x=e.x;c.z=e.z;if(d>1e-5&&d<1){c.g+=d;c.at=t;if(Math.abs(dx)>1e-5)c.d=dx>0?'E':'W';}}
  const go=t-c.at<.15,clip=e&&e.clip3||(go?'walk':near?'look':p%17<9?'graze':'stand');draw(x,y,clip,c.d,clip==='walk'?c.g:p,{ctx:o.ctx,coat:o.coat,alpha:o.alpha});return true;}
// for a chapter: beast3('goat'|'sheep'|'cow'|'horse',e) draws the animal e={x,z,coat,flip,clip3} where it stands, its shadow with it. Push it with the other drawables, by its z
function beast3(who,e,o){return herd3Live(who,e,sx(e.x),sz(e.z),(e.ph===undefined?(e.ph=((e.x*7.3+e.z*3.1)%17+17)%17):e.ph),Object.assign({coat:e.coat|0},o));}

// ================= the deer, in place of wildlife.js's: a doe, and a stag, who is the doe with antlers. wildlife.js still says when they come and where, out of sight;
// from there on they are these. Clips: stand, look (round at you), graze, alarm (white tail up, stamping), walk and run (t: the metres covered), front ('S': facing you).
// Side on they go E or W, a little up or down the screen, never straight up it. They gather speed and lose it, and turn round by way of the front. The one that watches you
// in the dark stands facing you; come close and she turns and walks off into it. Nobody is taken away in sight
function doe3Draw(X,Y,clip,dir,t,o){return herd3Draw('doe',72,80,28,76,X,Y,clip,dir,t,o);}
function stag3Draw(X,Y,clip,dir,t,o){return herd3Draw('stag',72,80,28,76,X,Y,clip,dir,t,o);}
const DEER3={walk:.85,run:6.8,turn:.17};
function deer3In(a,watch){return Object.assign(a,{kind:'deer3',who:a.spr==='wild_stag'?'stag':'doe',spr:'deer3',d:a.dir>0?'E':'W',to:a.dir>0?'E':'W',st:watch?'watch':'graze',watch:false,v:0,hz:0,g:0,w:watch?40:1+rand()*4,turn:0,ph:rand()*9,stuck:0,tries:0});}
function deer3Off(a,st,late){const dx=a.x-P.x,dz=a.z-P.z;a.w=late||0;if(a.st==='watch')a.d=dx>=0?'E':'W';a.st=st;a.to=Math.abs(dx)<1.2?a.d:dx>=0?'E':'W';a.hz=clamp(dz/Math.max(Math.abs(dx),1.5),-.55,.55)*(st==='flee'?1:.5);a.stuck=a.tries=0;}
function deer3Step(a,dt){const d=wFar(a.x,a.z),fast=typeof HZ!=='undefined'&&(HZ.pspd||0)>4.6,seen=onScreen(a.x,a.z,60);a.w-=dt;a.ph+=dt;
  if(a.turn>0){a.turn-=dt;if(a.turn<=0){a.turn=0;a.d=a.to;}return;}
  if(a.st==='watch'){if(d<7||a.w<=0||!isNight())deer3Off(a,'leave');return;}
  if(a.st==='leave'){if(d<3.5)deer3Off(a,'flee');else if(!seen&&d>14){a.st='gone';return;}}
  else if(a.st==='flee'){if(!seen&&d>24&&a.v>0){a.st='graze';a.w=2+rand()*3;}}
  else if(d<(fast?11:6.5)){deer3Off(a,'flee');if(seen)wSnd.snort();for(const b of WILD)if(b!==a&&b.kind==='deer3'&&!/flee|leave|watch|gone/.test(b.st)&&Math.hypot(b.x-a.x,b.z-a.z)<6)deer3Off(b,'flee',.06+rand()*.3);}
  else if(d<9){if(a.st!=='alarm'){a.st='alarm';a.ph=0;}}
  else if(d<12){if(a.st!=='alert'){a.st='alert';a.w=1+rand()*1.8;a.ph=0;}}
  else if(a.w<=0){if(a.st==='walk'||a.st==='alert'||a.st==='alarm'){a.st=rand()<.75?'graze':'stand';a.w=2+rand()*5;a.ph=rand()*4;}
    else{a.st='walk';a.w=2+rand()*3;a.to=rand()<.7?a.d:a.d==='E'?'W':'E';a.hz=(rand()-.5)*.5;}}
  const run=a.st==='flee',goal=a.to!==a.d||run&&a.w>0?0:run?DEER3.run:a.st==='walk'||a.st==='leave'?DEER3.walk:0,was=a.v;
  a.v+=clamp(goal-a.v,-(was>1.6?13:2.6)*dt,(run?15:1.8)*dt);if(a.v<.03&&!goal)a.v=0;
  if(a.to!==a.d&&!a.v){a.turn=DEER3.turn;return;}
  if(was<=1.6&&a.v>1.6)a.g=3*18/PPM;else if(!was&&a.v)a.g=0;   // she's off with a push
  if(!a.v)return;
  const s=a.d==='E'?1:-1,c=a.v*dt/Math.hypot(1,a.hz),nx=a.x+s*c,nz=a.z+a.hz*c,p={x:nx,z:nz};let ok=!LAYERS.water(nx,nz);if(ok){collide(p,.25);ok=Math.hypot(p.x-nx,p.z-nz)<c*.6;}
  if(ok){a.stuck=0;a.g+=Math.abs(p.x-a.x);a.x=p.x;a.z=p.z;return;}
  a.stuck+=dt;if(a.stuck>.08){a.stuck=0;a.hz=a.hz>0?-.6:.6;if(++a.tries>2){a.tries=0;a.to=a.d==='E'?'W':'E';}}}   // round it, or back
function deer3Clip(a){return a.turn>0||a.st==='watch'?['front','S',a.ph]:a.v>1.6?['run',a.d,a.g]:a.v>0?['walk',a.d,a.g]:[a.st==='graze'?'graze':a.st==='alert'?'look':a.st==='alarm'||a.st==='flee'?'alarm':'stand',a.d,a.ph];}
function deer3Go(){
  {const _s=wSpawn;wSpawn=function(kind){if(kind!=='deer'||!CRT3.on.doe||!CRT3.on.stag)return _s.apply(this,arguments);if(WILD.filter(a=>a.kind==='deer3').length>=(isNight()?1:5))return false;
    const i=WILD.length,r=_s.apply(this,arguments);for(const a of WILD.slice(i))deer3In(a);return r;};}
  {const _w=wWatcher;wWatcher=function(){if(!CRT3.on.doe)return _w.apply(this,arguments);if(WILD.some(a=>a.st==='watch'))return false;const i=WILD.length,r=_w.apply(this,arguments);for(const a of WILD.slice(i))deer3In(a,1);return r;};}
  {const _u=wildUpdate;wildUpdate=function(dt){_u.apply(this,arguments);if(S.room||S.mode!=='play'||S.paused)return;for(const a of WILD)if(a.kind==='deer3'&&a.st!=='gone')deer3Step(a,dt);};}
  {const _d=lifeDrawables;lifeDrawables=function(D){_d.apply(this,arguments);if(S.room)return;for(const a of WILD)if(a.kind==='deer3'&&a.st!=='gone'&&onScreen(a.x,a.z,80))D.push({z:a.z,mind:1,draw(){const X=sx(a.x),Y=sz(a.z),[c,f,t]=deer3Clip(a);
    ctx2.fillStyle='rgba(20,14,22,.27)';ctx2.beginPath();ctx2.ellipse(Math.round(X),Math.round(Y)-1,c==='front'?9:16,3.4,0,0,Math.PI*2);ctx2.fill();(a.who==='stag'?stag3Draw:doe3Draw)(X,Y,c,f,t);}});};}
  // a scene that draws today's deer (main.js) gets this one
  {const _s=drawSpr;drawSpr=function(name,x,y,clip,dir,f,o){const w=name==='wild_doe'?'doe':name==='wild_stag'?'stag':'';if(!w||!CRT3.on[w])return _s.apply(this,arguments);o=o||{};
    const c=clip==='walk'||clip==='run'||clip==='graze'?clip:'stand',t=(f||0)*(c==='run'?18:3)/PPM;(w==='stag'?stag3Draw:doe3Draw)(x,y,c,o.flip?'W':'E',c==='graze'?(f||0)*.3:t,{ctx:o.ctx,alpha:o.alpha});};}
  {const _l=lifeLight;lifeLight=function(t,L){const r=_l.apply(this,arguments);if(!S.room&&L>=.3)for(const a of WILD)if(a.kind==='deer3'&&a.st==='watch'&&onScreen(a.x,a.z,40)){const X=Math.round(sx(a.x)),Y=Math.round(sz(a.z))-43;glowAt(X-3,Y,5,[255,250,210],.9*L);glowAt(X+4,Y,5,[255,250,210],.8*L);}return r;};}
}

function crt3Load(who){const L=CRT3_FILES[who];let left=L.length;
  const all=()=>{if(who==='hollow'){if(!SPR.hollow||!SPR.scarecrow)return;if(crt3Seen()){setTimeout(all,300);return;}crt3HollowIn();}else CRT3.on[who]=1;};
  for(const f of L){const src=crt3Src(f),im=new Image();im.onload=()=>{IMG[src]=im;if(!--left)all();};
    im.onerror=()=>{if(typeof PACK!=='undefined'&&PACK[src]&&im.src!==PACK[src]){im.src=PACK[src];return;}console.warn('no art: '+src);};im.src=src+'?b='+BUILD_ID;}}
if(V3.on){
  if(typeof kp3CrowCv==='function'){
    {const _c=kp3CrowCv;kp3CrowCv=function(v,lit){if(!CRT3.on.hollow)return _c.apply(this,arguments);const key='crow'+v+(lit?1:0);let c=KP3.art.get(key);if(!c){const q=crt3Post(v,lit);KP3.art.set(key,c=crt3Cut('hollow',96,176,q[1],q[0]));}if(CRT3_CROWN[v]&&typeof KP3_ART!=='undefined')KP3_ART.bar[2]=[2,...CRT3_CROWN[v]];return c;};}
    {const _p=kp3PostCv;kp3PostCv=function(){return CRT3.on.hollow?crt3Cut('hollow',96,176,4,10):_p.apply(this,arguments);};}
    {const _k=kp3Candle;kp3Candle=function(){if(!CRT3.on.hollow)return _k.apply(this,arguments);if(S.room)return;const W=KP3.w,t=performance.now()/1000,a=(.82+.1*Math.sin(t*9.3)+.08*Math.sin(t*15.1))*clamp(nightK*1.6+.25,0,1);
      if(W&&KP3.wa>0)crt3Burn(W.row,W.f,W.x,W.z,KP3.wa*a);if(KP3.lit&&KP3.a>0&&KP3.at){const q=crt3Post(KP3.face||'S',1);crt3Burn(q[0],q[1],KP3.at.x,KP3.at.z,KP3.a*a);}};}
    // on the light layer: its own candle in place of the hunt's round glow. What the hunt shows of it when it can't be seen (the glint of its eyes, its sticks) stays the hunt's
    {const _h=kp3HuntLight;kp3HuntLight=function(t,L){if(!CRT3.on.hollow)return _h.apply(this,arguments);const W=KP3.w,a=L*(.86+.09*Math.sin(t*9.3)+.05*Math.sin(t*15.1)),lit=KP3.lit;
      if(lit&&KP3.a>0&&KP3.at){const q=crt3Post(KP3.face||'S',1);crt3Glow(q[0],q[1],KP3.at.x,KP3.at.z,a*KP3.a);}
      if(!W)return;if(KP3.wa>0){crt3Glow(W.row,W.f,W.x,W.z,a*KP3.wa);glowAt(sx(W.x),sz(W.z)-60,70,[120,96,150],.16*L*KP3.wa);return;}
      KP3.lit=0;try{_h.apply(this,arguments);}finally{KP3.lit=lit;}};}
  }
  if(typeof cut3PostCv==='function'){const _c=cut3PostCv;cut3PostCv=function(v){if(!CRT3.on.hollow)return _c.apply(this,arguments);const [r,c]=crt3Post(v==='W'?'NW':v);return crt3Cut('hollow',96,176,c,r);};}
  // the crows, wherever crows.js draws one. Looking back, the bill is at the tail's end: so that it still points the way it was asked to, the bird is turned round
  {const _c=crwCanvas;crwCanvas=function(pose,flip){const i=CRT3.on.crow?CRT3_T.crow.indexOf(pose):-1;return i<0?_c.apply(this,arguments):crt3Cut('crow',24,20,i,0,flip);};}
  // you come within a few paces: it crouches with its back to you; off it goes: the first inches with its wings half open
  {const _d=crwDraw;crwDraw=function(X,Y,pose,dir,h,...r){if(CRT3.on.crow){const px=X-sx(P.x);if(pose==='look')dir=-dir;else if(h>0&&h<5&&/^fly/.test(pose))pose='push';
    else if(!(h>0)&&(pose==='perch'||pose==='peck')&&!S.room&&Math.hypot(px,Y-sz(P.z))<3.8*PPM){pose='crouch';dir=px>=0?1:-1;}}return _d.call(this,X,Y,pose,dir,h,...r);};}
  {const _l=lifeLight;lifeLight=function(t,L){const r=_l.apply(this,arguments);for(const q of TUCK3_TAG)glowAt(q[0],q[1],q[2],[255,196,104],L*q[3]);TUCK3_TAG.length=0;return r;};}
  // (the hens: only once their pictures are installed, which puts them in the table; until then today's)
  if(CRT3_T.hen){CRT3_FILES.hen=['hen'];const _s=drawSpr;drawSpr=function(name,x,y,clip,dir,f,o){if(name==='chicken'&&CRT3.on.hen)return hen3For(x,y,f,o||{});return _s.apply(this,arguments);};}
  for(const w of ['goat','sheep','horse','doe','stag'])if(CRT3_T[w])CRT3_FILES[w]=[w];
  if(CRT3_T.doe&&typeof WILD!=='undefined')deer3Go();
  if(CRT3_T.cow){CRT3_FILES.cow=['cow'];const _s=drawSpr;drawSpr=function(name,x,y,clip,dir,f,o){if((name==='cow_1'||name==='cow_2')&&CRT3.on.cow)return cow3For(name,x,y,o||{});return _s.apply(this,arguments);};}
  for(const who of Object.keys(CRT3_FILES))crt3Load(who);
  v3Part('creatures3');
}
