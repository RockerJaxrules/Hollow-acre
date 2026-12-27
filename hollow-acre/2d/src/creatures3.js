/* ================= the redrawn creatures, behind ?v3=1 (docs/V3_BUILD.md; drawn in tools/art2x/reset/creatures_f.py, put together in
   creatures_clips.py): the Hollow (on its post, standing, walking), the crows, the hens, and Tuck, Grandpa's dog. Stand-ins until they pass their critics.
   Their pictures are loose files in spr/v3/creatures/, written with the table below by `python3 -I creatures_clips.py install`; nothing
   here says where a drawing is by hand. Each creature's pictures go in together or not at all: until then, or if one is missing, it is
   today's, whole. The hunt is src/keep3.js's: this file only gives it pictures and light, through the names it already calls. It never
   sees a body change while it can be looked at, so the pictures wait for a moment when nothing of it is on the screen. The switch off: no
   request, nothing wrapped. ================= */
/* made by tools/art2x/reset/creatures_clips.py install */ const CRT3_T={"candle":{"1/0":[-22,-137,0],"1/1":[-22,-138,0],"1/2":[-22,-139,0],"1/3":[-22,-138,0],"1/4":[-22,-137,0],"1/5":[-22,-138,0],"1/6":[-22,-139,0],"1/7":[-22,-138,0],"5/0":[-15,-138,0],"17/0":[-22,-138,0],"5/1":[-15,-138,0],"17/1":[-22,-137,0],"5/2":[-16,-137,0],"17/2":[-22,-137,0],"5/3":[-17,-136,0],"17/3":[-22,-138,0],"2/0":[-1,-132,1],"2/1":[-1,-133,1],"2/2":[0,-134,1],"2/3":[1,-133,1],"2/4":[1,-132,1],"2/5":[1,-133,1],"2/6":[0,-134,1],"2/7":[-1,-133,1],"6/0":[0,-134,1],"18/0":[-4,-126,1],"6/1":[0,-134,1],"18/1":[-4,-125,1],"6/2":[0,-134,1],"18/2":[-4,-125,1],"6/3":[-1,-134,1],"18/3":[-4,-126,1],"3/0":[22,-137,2],"3/1":[22,-138,2],"3/2":[22,-139,2],"3/3":[22,-138,2],"3/4":[22,-137,2],"3/5":[22,-138,2],"3/6":[22,-139,2],"3/7":[22,-138,2],"7/0":[15,-138,2],"19/0":[22,-138,2],"7/1":[15,-138,2],"19/1":[22,-137,2],"7/2":[16,-137,2],"19/2":[22,-137,2],"7/3":[17,-136,2],"19/3":[22,-138,2],"9/0":[-1,-134,1],"9/1":[-1,-134,1],"9/3":[-16,-144,0],"9/4":[16,-144,2],"9/5":[-10,-138,0],"9/6":[10,-138,2],"9/7":[-1,-134,1],"10/5":[-1,-134,1],"10/6":[0,-134,1]},"lights":{"candle":[[22,[255,128,44],0.85],[26,[255,128,44],0.85],[22,[255,128,44],0.85]],"spill":[[13,34,13,[255,116,40],0.38],[0,28,17,[255,116,40],0.42],[-13,34,13,[255,116,40],0.38]],"claw":[-27,-66,34,[255,158,92],1],"body":[[[-3,-84,32,[255,158,92],0.8],[-4,-42,26,[255,158,92],1]],[[0,-84,38,[255,158,92],0.85],[-29,-42,24,[255,158,92],1],[29,-42,24,[255,158,92],0.85]],[[3,-84,32,[255,158,92],0.8],[4,-42,26,[255,158,92],1]]],"near":[[1.5,1],[3,0.72],[5.5,0.22],[9,0]],"heat":[[1.5,1.3,[1,1,1]],[3,1.12,[1,0.96,0.86]],[5.5,0.72,[0.9,0.6,0.34]],[9,0.42,[0.62,0.32,0.14]]]},"post":["S","L","N","NW","NE","SW","SE","T"],"crow":["perch","peck","look","fly0","fly1","fly2","lean","hop","crouch","push"],"tuck":{"stand":{"ms":[900,900],"px":0,"row":{"S":[0,2],"E":[1,2],"W":[2,2],"N":[3,2]}},"tail":{"ms":[160,130,160,130],"px":0,"row":{"E":[4,4],"W":[5,4],"N":[6,4]}},"walk":{"ms":[120,120,120,120,120,120,120,120],"px":2,"row":{"E":[7,8,2],"W":[8,8,2],"S":[9,8,2],"N":[10,8,2]}},"trot":{"ms":[90,90,90,90,90,90],"px":6,"row":{"E":[11,6],"W":[12,6]}},"sit":{"ms":[160,160,1200,1200],"px":0,"row":{"E":[13,4],"W":[14,4],"S":[15,3]}},"lie":{"ms":[240,180,240,1600,1500],"px":0,"row":{"E":[16,5],"W":[17,5],"S":[18,5]}},"eat":{"ms":[220,180,220,180,150,700,260,150],"px":0,"row":{"E":[19,8],"W":[20,8]}},"lean":{"ms":[220,220,1800,1500],"px":0,"row":{"E":[21,4],"W":[22,4]}},"bowl":{"ms":[1000],"px":0,"row":{"E":[23,1],"W":[24,1]}},"empty":{"ms":[1000],"px":0,"row":{"E":[25,1],"W":[26,1]}},"watch":{"ms":[1600,1500],"px":0,"row":{"E":[27,2],"W":[28,2],"S":[29,2]}},"leaf":{"ms":[900,900],"px":0,"row":{"S":[30,2],"E":[31,2],"W":[32,2],"N":[33,2]}},"wary":{"ms":[1100,900],"px":0,"row":{"E":[34,2],"W":[35,2],"N":[36,2]}},"back":{"ms":[120,120,120,120,120,120,120,120],"px":2,"row":{"E":[37,8,2],"W":[38,8,2],"N":[39,8,2]}},"thump":{"ms":[460,300],"px":0,"row":{"E":[40,2],"W":[41,2]}},"dig":{"ms":[120,120,120,120,120,120,700],"px":0,"row":{"E":[42,7],"W":[43,7]}},"growl":{"ms":[200,140],"px":0,"row":{"E":[44,2],"W":[45,2],"S":[46,2],"N":[47,2]}},"leafwalk":{"ms":[120,120,120,120,120,120,120,120],"px":2,"row":{"S":[48,8,2],"E":[49,8,2],"W":[50,8,2],"N":[51,8,2]}}},"tag":[[[24,29],[24,29]],[[32,28],[32,28]],[[16,28],[16,28]],[0,0],[[32,28],[32,28],[32,28],[32,28]],[[16,28],[16,28],[16,28],[16,28]],[0,0,0,0],[[32,28],[32,28],[32,28],[32,28],[32,28],[32,28],[32,28],[32,28]],[[16,28],[16,28],[16,28],[16,28],[16,28],[16,28],[16,28],[16,28]],[[24,29],[24,29],[24,28],[24,28],[24,29],[24,29],[24,28],[24,28]],[0,0,0,0,0,0,0,0],[[32,28],[32,29],[32,27],[32,28],[32,29],[32,27]],[[16,28],[16,29],[16,27],[16,28],[16,29],[16,27]],[[32,28],[31,28],[29,25],[29,25]],[[16,28],[17,28],[19,25],[19,25]],[[24,29],[24,24],[24,24]],[[29,25],[29,29],[32,34],[24,35],[24,35]],[[19,25],[19,29],[16,34],[24,35],[24,35]],[[24,24],[24,28],[17,32],0,0],[[26,33],[26,35],[26,33],[26,35],[27,32],[32,28],[32,28],[27,32]],[[22,33],[22,35],[22,33],[22,35],[21,32],[16,28],[16,28],[21,32]],[[24,24],[24,24],[28,26],[28,26]],[[24,24],[24,24],[20,26],[20,26]],[0],[0],[0],[0],[[32,34,36,23],[32,34,36,23]],[[16,34,11,23],[16,34,11,23]],[[17,34,14,22,20,22],[17,34,14,22,20,22]],[[24,29],[24,29]],[[32,28],[32,28]],[[16,28],[16,28]],[0,0],[[28,31],[28,31]],[[19,31],[19,31]],[0,0],[[31,32],[30,31],[30,32],[30,32],[30,31],[30,31],[31,32],[31,32]],[[17,32],[17,31],[17,32],[17,32],[17,31],[17,31],[17,32],[17,32]],[0,0,0,0,0,0,0,0],[[24,35],[24,35]],[[24,35],[24,35]],[[32,34],[32,34],[32,34],[32,34],[32,34],[32,34],[32,34]],[[16,34],[16,34],[16,34],[16,34],[16,34],[16,34],[16,34]],[[31,32],[31,32]],[[17,32],[17,32]],[0,0],[0,0],[[24,29],[24,29],0,0,[24,29],[24,29],0,0],[[32,28],[32,28],[32,28],[32,28],[32,28],[32,28],[32,28],[32,28]],[[16,28],[16,28],[16,28],[16,28],[16,28],[16,28],[16,28],[16,28]],[0,0,0,0,0,0,0,0]],"hen":{"coats":["white","russet","grey"],"px":3,"clip":{"stand":{"ms":[1600,260],"row":{"E":[0,2],"W":[1,2],"S":[2,2],"N":[3,2]}},"walk":{"ms":[110,110,110,110],"row":{"E":[4,4],"W":[5,4],"S":[6,4],"N":[7,4]}},"peck":{"ms":[260,70,140,90,240],"row":{"E":[8,5],"W":[9,5]}},"caught":{"ms":[1000],"row":{"E":[10,1],"W":[11,1],"S":[12,1]}},"roost":{"ms":[1500,1300],"row":{"E":[13,2],"W":[14,2],"S":[15,2]}}},"rows":16},"cow":{"coats":["pied","tan"],"px":2,"clip":{"stand":{"ms":[1300,240,240,240,110,110,200,120,120],"row":{"E":[0,9],"W":[1,9]}},"look":{"ms":[2200,150,500,150],"row":{"E":[2,4],"W":[3,4]}},"graze":{"ms":[460,110,170,130],"row":{"E":[4,4],"W":[5,4]}},"walk":{"ms":[150,150,150,150,150,150,150,150],"row":{"E":[6,8],"W":[7,8]}},"lie":{"ms":[1500,260,260,260],"row":{"E":[8,4],"W":[9,4]}},"lielook":{"ms":[2400,150],"row":{"E":[10,2],"W":[11,2]}}},"rows":12},"goat":{"coats":["belled","bare"],"px":2,"clip":{"stand":{"ms":[1100,190,190,190,700,110,110,110],"row":{"E":[0,8],"W":[1,8]}},"look":{"ms":[2600,130,900,130],"row":{"E":[2,4],"W":[3,4]}},"bleat":{"ms":[420,260,500],"row":{"E":[4,3],"W":[5,3]}},"graze":{"ms":[380,90,150],"row":{"E":[6,3],"W":[7,3]}},"walk":{"ms":[130,130,130,130,130,130,130,130],"row":{"E":[8,8],"W":[9,8]}},"lie":{"ms":[1300,210,210,210],"row":{"E":[10,4],"W":[11,4]}},"lielook":{"ms":[2600,130],"row":{"E":[12,2],"W":[13,2]}}},"rows":14},"sheep":{"coats":["white","brown"],"px":2,"clip":{"stand":{"ms":[1500,230,230,230,900,120,120,120],"row":{"E":[0,8],"W":[1,8]}},"look":{"ms":[2800,140],"row":{"E":[2,2],"W":[3,2]}},"graze":{"ms":[360,90,140],"row":{"E":[4,3],"W":[5,3]}},"walk":{"ms":[140,140,140,140,140,140,140,140],"row":{"E":[6,8],"W":[7,8]}},"lie":{"ms":[1700,250,250,250],"row":{"E":[8,4],"W":[9,4]}},"lielook":{"ms":[3000,140],"row":{"E":[10,2],"W":[11,2]}}},"rows":12},"horse":{"coats":["plain","ribbons"],"px":2,"clip":{"stand":{"ms":[1900,130,900,100,170,100,1300,700],"row":{"E":[0,8],"W":[1,8]}},"look":{"ms":[2600,140,900,140],"row":{"E":[2,4],"W":[3,4]}},"graze":{"ms":[520,120,190,140],"row":{"E":[4,4],"W":[5,4]}},"uneasy":{"ms":[620,90,150,90,420,360],"row":{"E":[6,6],"W":[7,6]}},"walk":{"ms":[140,140,140,140,140,140,140,140],"row":{"E":[8,8],"W":[9,8]}}},"rows":10},"doe":{"coats":["plain"],"px":3,"clip":{"stand":{"ms":[1500,170,800,600],"row":{"E":[0,4],"W":[1,4]}},"look":{"ms":[1700,160,700,160],"row":{"E":[2,4],"W":[3,4]}},"graze":{"ms":[480,110,180,120],"row":{"E":[4,4],"W":[5,4]}},"alarm":{"ms":[420,150,130],"row":{"E":[6,3],"W":[7,3]}},"walk":{"ms":[110,110,110,110,110,110,110,110],"row":{"E":[8,8],"W":[9,8]}},"run":{"ms":[80,80,80,80,80,80],"row":{"E":[10,6],"W":[11,6]},"px":18},"front":{"ms":[2100,170,1200,900],"row":{"S":[12,4]}}},"rows":13},"stag":{"coats":["plain"],"px":3,"clip":{"stand":{"ms":[1500,170,800,600],"row":{"E":[0,4],"W":[1,4]}},"look":{"ms":[1700,160,700,160],"row":{"E":[2,4],"W":[3,4]}},"graze":{"ms":[480,110,180,120],"row":{"E":[4,4],"W":[5,4]}},"alarm":{"ms":[420,150,130],"row":{"E":[6,3],"W":[7,3]}},"walk":{"ms":[110,110,110,110,110,110,110,110],"row":{"E":[8,8],"W":[9,8]}},"run":{"ms":[80,80,80,80,80,80],"row":{"E":[10,6],"W":[11,6]},"px":18},"front":{"ms":[2100,170,1200,900],"row":{"S":[12,4]}}},"rows":13},"rabbit":{"coats":["plain"],"px":4,"clip":{"stand":{"ms":[1700,160,900,700],"row":{"E":[0,4],"W":[1,4]}},"look":{"ms":[1600],"row":{"E":[2,1],"W":[3,1]}},"graze":{"ms":[260,150,130,170],"row":{"E":[4,4],"W":[5,4]}},"low":{"ms":[1500],"row":{"E":[6,1],"W":[7,1]}},"front":{"ms":[1500],"row":{"S":[8,1],"N":[9,1]}},"walk":{"ms":[80,80,80,80,80],"row":{"E":[10,5],"W":[11,5]}},"run":{"ms":[66,66,66,66],"row":{"E":[12,4],"W":[13,4]},"px":12}},"cell":[30,24,14,21],"rows":14},"robin":{"coats":["plain"],"px":2,"clip":{"stand":{"ms":[1100,700,500,260],"row":{"E":[0,4],"W":[1,4]}},"graze":{"ms":[90,150,90,420],"row":{"E":[2,4],"W":[3,4]}},"walk":{"ms":[70,70,70,70],"row":{"E":[4,4],"W":[5,4]}},"front":{"ms":[1000],"row":{"S":[6,1]}},"run":{"ms":[60,45,60,45],"row":{"E":[7,4],"W":[8,4]},"px":9}},"cell":[24,22,12,18],"rows":9},"drake":{"coats":["plain"],"px":2,"clip":{"stand":{"ms":[700,700],"row":{"E":[0,2],"W":[1,2]}},"look":{"ms":[700,700],"row":{"E":[2,2],"W":[3,2]}},"walk":{"ms":[150,150,150,150],"row":{"E":[4,4],"W":[5,4]}},"graze":{"ms":[420,420],"row":{"E":[6,2],"W":[7,2]}},"sleep":{"ms":[1300,1300],"row":{"E":[8,2],"W":[9,2]}},"front":{"ms":[700,700],"row":{"S":[10,2]}}},"cell":[30,22,14,18],"rows":11},"mallard":{"coats":["plain"],"px":2,"clip":{"stand":{"ms":[700,700],"row":{"E":[0,2],"W":[1,2]}},"look":{"ms":[700,700],"row":{"E":[2,2],"W":[3,2]}},"walk":{"ms":[150,150,150,150],"row":{"E":[4,4],"W":[5,4]}},"graze":{"ms":[420,420],"row":{"E":[6,2],"W":[7,2]}},"sleep":{"ms":[1300,1300],"row":{"E":[8,2],"W":[9,2]}},"front":{"ms":[700,700],"row":{"S":[10,2]}}},"cell":[30,22,14,18],"rows":11},"squirrel":{"coats":["plain"],"px":8,"clip":{"stand":{"ms":[900,130,130,160],"row":{"E":[0,4],"W":[1,4]}},"graze":{"ms":[170,130],"row":{"E":[2,2],"W":[3,2]}},"front":{"ms":[900],"row":{"S":[4,1]}},"walk":{"ms":[60,60,60,60],"row":{"E":[5,4],"W":[6,4]}},"climb":{"ms":[80,80],"row":{"N":[7,2]},"px":3}},"cell":[24,24,12,21],"rows":8},"butterfly":{"coats":["orange","white","blue"],"px":0,"clip":{"fly":{"ms":[90,50,90,50],"row":{"E":[0,4],"W":[1,4]}},"rest":{"ms":[700,420],"row":{"E":[2,2],"W":[3,2]}}},"cell":[12,12,5,6],"rows":4},"fox":{"coats":["plain"],"px":5,"clip":{"stand":{"ms":[1200,500,300,300],"row":{"E":[0,4],"W":[1,4]}},"look":{"ms":[1600,500],"row":{"E":[2,2],"W":[3,2]}},"sit":{"ms":[1500,500],"row":{"E":[4,2],"W":[5,2]}},"half":{"ms":[220],"row":{"E":[6,1],"W":[7,1]}},"sitlook":{"ms":[1900,500],"row":{"E":[8,2],"W":[9,2]}},"front":{"ms":[1200],"row":{"S":[10,1]}},"walk":{"ms":[85,85,85,85,85,85],"row":{"E":[11,6],"W":[12,6]}},"run":{"ms":[75,75,75,75],"row":{"E":[13,4],"W":[14,4]},"px":18}},"cell":[44,32,22,29],"rows":15},"cat":{"coats":["plain"],"px":0,"clip":{"stand":{"ms":[1700,1500],"row":{"E":[0,2],"W":[1,2]}},"rise":{"ms":[160,200,260,300],"row":{"E":[2,4],"W":[3,4]}},"down":{"ms":[300,260,200,160],"row":{"E":[4,4],"W":[5,4]}},"look":{"ms":[2100,170,900,420],"row":{"E":[6,4],"W":[7,4]}},"wash":{"ms":[230,260,200,260],"row":{"E":[8,4],"W":[9,4]}}},"cell":[40,28,20,25],"rows":10}}; /* end */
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

// ================= the small ones, in place of wildlife.js's (tools/art2x/reset/creatures_w.py): rabbits, robins, ducks, squirrels, a fox. wildlife.js still says when they
// come and where; what would come in sight is left out, and nobody is taken away in sight. They turn by way of the front, gather speed and lose it, and stop where a foot is
// down. A rabbit goes in bounds and zigzags when it is chased; a flock of robins goes up together and over the trees; the ducks stay on their water, tip up to feed and sleep
// with their heads in their feathers; a squirrel runs for its tree and up it, behind the leaves; the fox crosses, sits down to look at you, and goes on
const SMALL3={rabbit:['rabbit3','rabbit',6,2,8],bird:['robin3','robin',9,0,4],duck:['duck3','drake',5,4,0],squirrel:['squirrel3','squirrel',4,0,7],fox:['fox3','fox',1,1,17]};   // its kind, whose pictures, how many by day and by night, half its shadow
const SMALL3_OUT={dabble:1,climb:1,wash:1};   // these wait until they are drawn anew: the ducks don't tip up, the squirrel runs off over the ground, the cat doesn't wash. Take a name out and it plays again
const small3Draw=(who,X,Y,clip,dir,t,o)=>{const T=CRT3_T[who];return !!T&&herd3Draw(who,...T.cell,X,Y,clip,dir,t,o);};
function small3In(a,kind){const q=SMALL3[kind],i=a.dir>0?'E':'W';return Object.assign(a,{kind:q[0],old:kind,who:a.spr==='wild_hen'?'mallard':q[1],spr:q[0],d:i,to:i,st:kind==='fox'?'go':'sit',v:0,hz:0,g:0,w:.5+rand()*3,turn:0,ph:rand()*9,stuck:0,tries:0,h:0,hx:a.x,hz0:a.z},kind==='fox'?{way:small3Way(P.x-a.x),d:small3Way(P.x-a.x),to:small3Way(P.x-a.x),hz:clamp((P.z-a.z+(rand()-.5)*9)/18,-.4,.4)}:null);}
const small3Way=dx=>dx>=0?'E':'W',small3Fast=()=>typeof HZ!=='undefined'&&(HZ.pspd||0)>4.6;
// turning, by way of the front. true: it is still at it
function small3Turn(a,dt,s){if(a.turn>0){a.turn-=dt;if(a.turn<=0){a.turn=0;a.d=a.to;}return true;}if(a.to!==a.d&&!a.v){a.turn=s;return true;}return false;}
// a step over the ground, with the ground's leave: up, down: how fast its speed may change; to stop it goes on until the clip is at the frame `end`, where a foot is down
// what is running looks ahead as far as it needs to stop: round what stands there, and if there is no way round, slowly up to it
const small3Free=(a,s,l,hz)=>[l,l/2].every(q=>{const x=a.x+s*q,z=a.z+hz*q,p={x,z};if(LAYERS.water(x,z))return false;collide(p,.2);return Math.hypot(p.x-x,p.z-z)<.05;});
const small3Wet=(x,z,s)=>LAYERS.water(x+s*.7,z-.2)&&LAYERS.water(x+s*.7,z+.3)&&LAYERS.water(x,z+.3)&&LAYERS.water(x,z);   // room for a duck that swims this way
function small3Go(a,dt,goal,up,down,clip,end){const T=CRT3_T[a.who],q=T.clip[clip],px=clip==='walk'?T.px:q.px,was=a.v;if(a.to!==a.d)goal=0;
  if(goal>1.1&&a.kind!=='duck3'){const s=a.d==='E'?1:-1,l=.6+was*was/(2*down);if(!small3Free(a,s,l,a.hz)){const z=[.35,-.35,.7,-.7,1.05,-1.05].map(k=>a.hz+k).find(k=>Math.abs(k)<1.3&&small3Free(a,s,l,k));if(z===undefined)goal=1.1;else a.hz=z;}}
  // a duck sees the bank coming: it bears off along it while there is water that way, and is slow by the time it is there if there isn't (it used to stop dead against it)
  if(goal&&a.kind==='duck3'&&was>.4){const s=a.d==='E'?1:-1,l=.5+was*was/(2*down),free=h=>{for(let q=.08;q<l;q+=.24)if(!small3Wet(a.x+s*q,a.z+h*q,s))return false;return true;};
    if(!free(a.hz)){const z=[.3,-.3,.6,-.6,.9,-.9].map(k=>a.hz+k).find(k=>Math.abs(k)<.9&&free(k));if(z===undefined)goal=.3;else a.hz=z;}}
  a.v+=clamp(goal-a.v,-down*dt,up*dt);
  if(!goal&&was&&end!==undefined){const low=clip==='run'?1.6:a.kind==='fox3'?.95:.6,n=q.row.E[1];a.v=Math.max(a.v,Math.min(was,low));if(was<=low&&Math.floor(a.g*PPM/px)%(a.kind==='fox3'?n/2:n)===end)a.v=0;}else if(!goal&&a.v<.03)a.v=0;
  if(!a.v)return true;const wet=a.kind==='duck3',s=a.d==='E'?1:-1,c=a.v*dt/Math.hypot(1,a.hz),nx=a.x+s*c,nz=a.z+a.hz*c,p={x:nx,z:nz};
  let ok=wet?small3Wet(nx,nz,s):!LAYERS.water(nx,nz);if(ok&&!wet){collide(p,.2);ok=Math.hypot(p.x-nx,p.z-nz)<c*.6;}
  if(ok){a.stuck=0;a.g+=Math.abs(p.x-a.x);a.x=p.x;a.z=p.z;return true;}
  a.stuck+=dt;if(a.stuck>.08){a.stuck=0;a.hz=a.hz>0?-.6:.6;if(++a.tries>2){a.tries=0;a.v=0;a.to=a.d==='E'?'W':'E';}}return false;}
// away from you: which way, and how much up or down the screen
function small3Away(a){const dx=a.x-P.x,dz=a.z-P.z;a.to=Math.abs(dx)<.7?a.d:small3Way(dx);a.hz=clamp(dz/Math.max(Math.abs(dx),1.5),-.5,.5);a.tries=a.stuck=0;}
function rabbit3Step(a,dt){const d=wFar(a.x,a.z),fast=small3Fast(),seen=onScreen(a.x,a.z,40);a.w-=dt;a.ph+=dt;
  if(a.st!=='flee'&&a.st!=='bolt'&&d<(fast?8:4.6)){a.st='bolt';small3Away(a);a.hz0=a.hz;}
  if(a.st==='bolt'&&a.to===a.d&&!(a.turn>0)){a.st='flee';a.g=0;a.w=.45;}
  if(small3Turn(a,dt,.12))return;
  if(a.st==='bolt'){small3Go(a,dt,0,9,14,'walk',1);return;}   // it finishes its hop, turns and is off
  if(a.st==='flee'){if(a.w<=0){a.w=.35+rand()*.4;if(d<9){const z=a.hz;small3Away(a);a.hz0=a.hz;a.hz=z;}a.hz=clamp(a.hz0*.6+(a.hz>a.hz0*.6?-1:1)*(.2+rand()*.35),-.6,.6);}
    if(!seen&&d>17&&Math.floor(a.g*PPM/CRT3_T.rabbit.clip.run.px)%4===3){a.st='hop';a.n=2;a.g=0;a.hx=a.x;a.hz0=a.z;return;}
    if(a.to!==a.d){small3Go(a,dt,0,9,24,'run',3);return;}small3Go(a,dt,5.6,26,20,'run');return;}
  if(a.st==='hop'){const T=CRT3_T.rabbit,L=T.px*5/PPM;if(a.w>0&&!a.v)return;const more=a.g<L*.999+T.px/PPM;small3Go(a,dt,more?1.45:0,16,9,'walk',1);
    if(!a.v&&!more){a.g=T.px/PPM;if(--a.n<=0){a.st=rand()<.65?'graze':'sit';a.w=1.2+rand()*4;a.ph=0;}else a.w=.08+rand()*rand()*.6;}return;}
  if(d<(fast?12:7.5)){if(a.st!=='freeze'){a.st='freeze';a.ph=0;}a.w=.8+rand();return;}
  if(a.w<=0){const r=rand();if(r<.55){a.st='hop';a.n=1+(rand()*3|0);a.g=CRT3_T.rabbit.px/PPM;a.to=Math.abs(a.x-a.hx)>6?small3Way(a.hx-a.x):rand()<.72?a.d:a.d==='E'?'W':'E';a.hz=(rand()-.5)*1.1;a.w=0;}else{a.st=r<.85?'graze':'sit';a.w=1.5+rand()*4;a.ph=rand();}}}
function robin3Step(a,dt){const d=wFar(a.x,a.z);a.w-=dt;a.ph+=dt;
  if(a.st==='up'){if(a.w>0)return;if(a.turn>0){small3Turn(a,dt,.08);return;}if(a.to!==a.d){a.v=0;small3Turn(a,dt,.08);return;}
    a.fl=(a.fl||0)+dt;a.v=Math.min(8.5,a.v+13*dt);const s=a.d==='E'?1:-1,c=a.v*dt/Math.hypot(1,a.hz);a.x+=s*c;a.z+=a.hz*c;a.h+=dt*Math.min(80,28+a.fl*70);if(!onScreen(a.x,a.z-a.h/PPM,30)&&!onScreen(a.x,a.z,20))a.st='gone';return;}
  if(d<(small3Fast()?7:4.2)){for(const b of WILD)if(b.kind==='robin3'&&b.flock===a.flock&&b.st!=='up'){small3Away(b);b.hz=clamp(b.hz-.35,-.8,.3);b.st='up';b.w=b===a?0:.04+rand()*.28;}if(onScreen(a.x,a.z,60))wSnd.flutter();return;}
  if(small3Turn(a,dt,.09))return;
  if(a.st==='run'){small3Go(a,dt,a.w>0?1.15:0,9,9,'walk',0);if(!a.v&&a.w<=0){a.st=rand()<.6?'peck':'sit';a.w=.5+rand()*1.6;a.ph=0;}return;}
  if(a.w<=0){const r=rand();if(r<.5){a.st='run';a.w=.25+rand()*.7;a.g=0;a.to=Math.abs(a.x-a.hx)>2.6?small3Way(a.hx-a.x):rand()<.6?a.d:a.d==='E'?'W':'E';a.hz=Math.abs(a.z-a.hz0)>1.6?Math.sign(a.hz0-a.z)*.5:(rand()-.5)*.8;}else{a.st=r<.8?'peck':'sit';a.w=.6+rand()*1.8;a.ph=0;}}}
function duck3Step(a,dt){const d=wFar(a.x,a.z),night=isNight();a.w-=dt;a.ph+=dt;
  if(d<(night?2.6:3.8)&&a.st!=='off'){small3Away(a);a.st='off';a.w=2.5;if(onScreen(a.x,a.z,40))wSnd.quack();}
  if(small3Turn(a,dt,.34))return;
  if(a.st==='off'){small3Go(a,dt,a.w>0?1.7:0,1.6,1.1,'walk');if(!a.v&&a.w<=0){a.st='sit';a.w=1+rand()*2;}return;}
  if(a.st==='swim'){small3Go(a,dt,a.w>0?.5:0,.45,.35,'walk');if(!a.v&&a.w<=0){a.st=rand()<.4&&!night&&!SMALL3_OUT.dabble?'dabble':'sit';a.w=1.6+rand()*3;a.ph=0;}return;}
  if(a.st==='sleep'){if(!night&&a.w<=0){a.st='sit';a.w=1+rand();}return;}
  if(a.w<=0){if(night){a.st='sleep';a.w=3+rand()*6;a.ph=0;return;}a.st='swim';a.w=2+rand()*4;const far=Math.abs(a.x-a.hx)>2.6;a.to=far?small3Way(a.hx-a.x):rand()<.7?a.d:a.d==='E'?'W':'E';a.hz=Math.abs(a.z-a.hz0)>1.1?Math.sign(a.hz0-a.z)*.4:(rand()-.5)*.5;if(rand()<.12&&onScreen(a.x,a.z,40))wSnd.quack();}}
// how high a tree's leaves begin over its foot, px, and those leaves by themselves: what a squirrel goes up behind
const SQ3={};function squirrel3Crown(e){const k=(e.p3||e.spr);if(SQ3[k]!==undefined)return SQ3[k];const m=SPR[k],im=m&&IMG[m.src];if(!im||!im.width)return null;const c=document.createElement('canvas');c.width=m.fw;c.height=m.fh;const g=c.getContext('2d');g.drawImage(im,0,0,m.fw,m.fh,0,0,m.fw,m.fh);
  const D=g.getImageData(0,0,m.fw,m.fh).data,x0=Math.round(m.ax),y0=Math.min(m.fh-1,Math.round(m.ay));let y=y0-6,x=x0;for(;y>4;y--){let l=x0,r=x0;while(l>0&&D[(y*m.fw+l-1)*4+3]>60)l--;while(r<m.fw-1&&D[(y*m.fw+r+1)*4+3]>60)r++;if(r-l>44)break;x=(l+r)/2;}
  const h=y0-y;if(h<14||h>120)return SQ3[k]=0;g.clearRect(0,y+4,m.fw,m.fh);return SQ3[k]={c,h,dx:Math.round(x-x0),ax:m.ax,ay:m.ay};}
function squirrel3Step(a,dt){const d=wFar(a.x,a.z),fast=small3Fast(),seen=onScreen(a.x,a.z,40),C=squirrel3Crown(a.tree);a.w-=dt;a.ph+=dt;
  if(a.st==='climb'){a.v=Math.min(2.6,a.v+9*dt);a.h+=a.v*dt*PPM;a.g+=a.v*dt;if(a.h>(C?C.h:60)+26)a.st='gone';return;}   // all of it is behind the leaves
  if(a.st!=='dash'&&a.st!=='flee'&&d<(fast?7:4.5)){a.st=SMALL3_OUT.climb?'flee':'dash';if(a.st==='flee')small3Away(a);if(seen)wSnd.squeak();}
  if(a.st==='flee'){if(a.to!==a.d&&a.v){small3Go(a,dt,0,14,20,'walk');return;}if(small3Turn(a,dt,.1))return;small3Go(a,dt,5.4,20,14,'walk');if(!seen&&d>16)a.st='gone';return;}
  const X=a.tree.x+(C?C.dx/PPM:0),Z=a.tree.z+.1;
  if(a.st==='dash'){const dx=X-a.x,dz=Z-a.z,q=Math.hypot(dx,dz);if(Math.abs(dx)>.12)a.to=small3Way(dx);if(a.to!==a.d&&a.v){a.v=Math.max(0,a.v-26*dt);}if(small3Turn(a,dt,.1))return;
    a.v=Math.min(5.4,a.v+22*dt,2.4+5*q);const c=a.v*dt;if(q<=c+.02){a.x=X;a.z=Z;a.st='climb';a.g=0;a.v=Math.min(a.v,2.4);a.h=2;return;}a.x+=dx/q*c;a.z+=dz/q*c;a.g+=c;return;}
  if(small3Turn(a,dt,.12))return;
  if(a.st==='run'){small3Go(a,dt,a.w>0?2.6:0,14,14,'walk',0);if(!a.v&&a.w<=0){a.st=rand()<.7?'nut':'sit';a.w=1.4+rand()*3;a.ph=0;}return;}
  if(d<9&&!a.v){if(a.st!=='sit'){a.st='sit';a.ph=0;}a.w=Math.max(a.w,.6);return;}
  if(a.w<=0){if(rand()<.6){a.st='run';a.w=.3+rand()*.6;a.g=0;const far=Math.abs(a.x-X)>2.4;a.to=far?small3Way(X-a.x):rand()<.6?a.d:a.d==='E'?'W':'E';a.hz=a.z<Z+.5?.35:a.z>Z+2?-.5:(rand()-.5)*.7;}else{a.st='nut';a.w=1.5+rand()*3;a.ph=0;}}}
function fox3Step(a,dt){const d=wFar(a.x,a.z),seen=onScreen(a.x,a.z,50);a.w-=dt;a.ph+=dt;
  if(a.st!=='flee'&&d<(small3Fast()?9:6)){a.st='flee';small3Away(a);a.way=a.to;}
  if(a.st==='flee'){if(a.to!==a.d&&a.v){small3Go(a,dt,0,12,16,a.v>3?'run':'walk');return;}if(small3Turn(a,dt,.16))return;small3Go(a,dt,7.2,13,13,a.v>3?'run':'walk');if(!seen&&d>16)a.st='gone';return;}
  if(small3Turn(a,dt,.2))return;
  if(a.st==='go'){const stop=!a.looked&&seen&&onScreen(a.x,a.z,-60)&&d<12;small3Go(a,dt,stop?0:2.2,3.4,4.2,'walk',stop?1:undefined);if(stop&&!a.v){a.looked=1;a.st='halt';a.w=.7;a.ph=0;}if(!seen&&d>21&&a.w<=0)a.st='gone';return;}
  if(a.w<=0){if(a.st==='halt'){a.st='down';a.w=.22;}else if(a.st==='down'){a.st='sit';a.w=1.6+rand()*2;a.ph=0;}else if(a.st==='sit'){a.st='stare';a.w=2.5+rand()*3;a.ph=0;}else if(a.st==='stare'){a.st='rise';a.w=.22;}else{a.st='go';a.w=2;a.g=5/PPM;}}}
const SMALL3_STEP={rabbit3:rabbit3Step,robin3:robin3Step,duck3:duck3Step,squirrel3:squirrel3Step,fox3:fox3Step};
function small3Clip(a){const k=a.kind;if(a.turn>0)return ['front','S',a.ph];if(a.st==='climb')return ['climb','N',a.g];if(a.st==='up')return a.w>0||!a.fl?['stand',a.d,0]:['run',a.d,a.fl*7.5];
  if(a.v>0)return [(k==='rabbit3'&&a.st==='flee')||(k==='fox3'&&a.v>3)?'run':'walk',a.d,a.g];
  const c={graze:'graze',peck:'graze',dabble:'graze',nut:'graze',sleep:'sleep',halt:'look',down:'half',rise:'half',stare:'sitlook'}[a.st]||(k==='fox3'&&a.st==='sit'?'sit':k==='rabbit3'&&a.st==='hop'?'low':k==='duck3'&&wFar(a.x,a.z)<6&&!isNight()?'look':'stand');return [c,a.d,a.ph];}
function small3Show(a){const X=Math.round(sx(a.x)),Y=Math.round(sz(a.z)),[c,f,t]=small3Clip(a),h=Math.round(a.h||0),g=ctx2;
  if(a.kind==='duck3'){if(a.v>.2){const s=a.d==='E'?-1:1,k=Math.floor(a.g*PPM/3)%4;g.fillStyle='rgba(196,218,228,.5)';for(let i=0;i<3;i++){const n=14+i*6+k;g.fillRect(X+(s<0?-n-4:n),Y-1-i,4-i,1);g.fillRect(X+(s<0?-n-4:n),Y+2+i,4-i,1);}}
    small3Draw(a.who,X,Y,c,f,t);return;}
  if(a.st==='climb'){const C=squirrel3Crown(a.tree);if(!C||h<C.h-24){small3Draw('squirrel',X,Y-h,c,f,t);return;}
    const k=SQ3.cv=SQ3.cv||document.createElement('canvas'),q=CRT3_T.squirrel.cell;k.width=q[0];k.height=q[1];const kg=k.getContext('2d');small3Draw('squirrel',q[2],q[3],c,f,t,{ctx:kg});kg.globalCompositeOperation='destination-out';
    kg.drawImage(C.c,q[2]-X+Math.round(sx(a.tree.x)-C.ax),q[3]-(Y-h)+Math.round(sz(a.tree.z)-C.ay));kg.globalCompositeOperation='source-over';g.drawImage(k,X-q[2],Y-h-q[3]);return;}
  const low=/^(sit|sitlook|half)$/.test(c)&&a.kind==='fox3',w=SMALL3[a.old][4]*(h?Math.max(.4,1-h/90):low?.8:1);g.fillStyle=h?'rgba(20,14,22,.18)':'rgba(20,14,22,.27)';g.beginPath();g.ellipse(X-(low?a.d==='E'?4:-4:0),Y-1,w,Math.max(1.4,w*.27),0,0,Math.PI*2);g.fill();small3Draw(a.who,X,Y-h,c,f,t);}
function small3Go3(){
  {const _s=wSpawn;wSpawn=function(kind){const q=SMALL3[kind];if(!q||!CRT3.on[q[1]]||kind==='duck'&&!CRT3.on.mallard)return _s.apply(this,arguments);if(WILD.filter(a=>a.kind===q[0]).length>=(isNight()?q[3]:q[2]))return false;
    const i=WILD.length;_s.apply(this,arguments);let n=0;for(const a of WILD.splice(i))if(!onScreen(a.x,a.z,48)&&(kind!=='squirrel'||squirrel3Crown(a.tree))){WILD.push(small3In(a,kind));n++;}return n>0;};}
  {const _u=wildUpdate;wildUpdate=function(dt){_u.apply(this,arguments);if(S.room||S.mode!=='play'||S.paused)return;for(const a of WILD){const f=SMALL3_STEP[a.kind];if(f&&a.st!=='gone')f(a,dt);}};}
  {const _d=lifeDrawables;lifeDrawables=function(D){_d.apply(this,arguments);if(S.room)return;for(const a of WILD)if(SMALL3_STEP[a.kind]&&a.st!=='gone'&&onScreen(a.x,a.z-(a.h||0)/PPM,60))D.push({z:a.st==='climb'?a.tree.z+.02:a.z,mind:1,draw(){small3Show(a);}});};}
}
// ---- the butterflies keep life.js's path. They come while you aren't looking at the place, and toward evening they flutter up and away; none goes out like a light
const FLY3=[];
function fly3Step(dt){const day=!isNight()&&nightAmt<.3;FLIES.forEach((f,i)=>{const q=FLY3[i]=FLY3[i]||{st:'off',h:0,x:0,v:0};if(q.st==='off'){if(day&&!onScreen(f.x,f.z,30))Object.assign(q,{st:'in',h:0,x:0,v:0});}
  else if(q.st==='in'){if(!day)q.st='away';}else{q.v=Math.min(1,q.v+dt*.8);q.h+=q.v*46*dt;q.x+=q.v*(i%2?30:-30)*dt;if(!onScreen(f.x+q.x/PPM,f.z-(q.h+22)/PPM,20))q.st='off';}});}
function fly3Go(){
  {const _u=lifeUpdate;lifeUpdate=function(dt){_u.apply(this,arguments);if(!S.room)fly3Step(dt);};}
  {const _d=lifeDrawables;lifeDrawables=function(D,t){_d.apply(this,arguments);if(S.room||!CRT3.on.butterfly)return;FLIES.forEach((f,i)=>{const q=FLY3[i];if(q&&q.st!=='off')D.push({z:f.z+.5,mind:1,draw(){small3Draw('butterfly',sx(f.x)+q.x,sz(f.z)-22-Math.round(Math.abs(Math.sin(f.ph*3))*6+q.h),'fly','E',t+i*.13,{coat:i});}});});};}
}
// ---- the shops' cat, wherever a room draws today's: asleep on the floor; it puts its head up when you come near, looks at you, washes a paw, and goes back to sleep
const CAT3={};
function cat3For(x,y,o){const t=performance.now()/1000,g=o.ctx||ctx2,k=(S.room||'')+'',c=CAT3[k]=CAT3[k]||{st:'stand',at:t,w:8+Math.random()*10},near=!o.ctx&&Math.hypot(sx(P.x)-x,sz(P.z)-y)<2.4*PPM,on=()=>t-c.at,to=(st,w)=>{c.st=st;c.at=t;c.w=w;};
  const len=q=>CRT3_T.cat.clip[q].ms.reduce((a,b)=>a+b,0)/1000-.02;if(on()>3600)to('stand',9);
  if(c.st==='stand'){if(on()>(near?1.2:c.w))to('rise',len('rise'));}else if(c.st==='rise'){if(on()>c.w)to('look',2.6+Math.random()*3);}else if(c.st==='look'){if(on()>c.w)Math.random()<.5&&!SMALL3_OUT.wash?to('wash',len('wash')*(2+(Math.random()*3|0))):near?to('look',3):to('down',len('down'));}
  else if(c.st==='wash'){if(on()>c.w)to('look',1.5+Math.random()*2);}else if(on()>c.w)to('stand',10+Math.random()*16);
  g.fillStyle='rgba(20,14,22,.27)';g.beginPath();g.ellipse(Math.round(x),Math.round(y)-1,16,3.2,0,0,Math.PI*2);g.fill();return small3Draw('cat',x,y,c.st,'E',on(),{ctx:o.ctx,alpha:o.alpha});}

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
  for(const w of ['rabbit','robin','drake','mallard','squirrel','fox','butterfly','cat'])if(CRT3_T[w])CRT3_FILES[w]=[w];
  if(CRT3_T.rabbit&&typeof WILD!=='undefined')small3Go3();
  if(CRT3_T.butterfly&&typeof FLIES!=='undefined')fly3Go();
  if(CRT3_T.cat){const _s=drawSpr;drawSpr=function(name,x,y,clip,dir,f,o){if(name==='in_cat'&&CRT3.on.cat)return cat3For(x,y,o||{});if(name==='butterfly'&&CRT3.on.butterfly)return;return _s.apply(this,arguments);};}
  if(CRT3_T.cow){CRT3_FILES.cow=['cow'];const _s=drawSpr;drawSpr=function(name,x,y,clip,dir,f,o){if((name==='cow_1'||name==='cow_2')&&CRT3.on.cow)return cow3For(name,x,y,o||{});return _s.apply(this,arguments);};}
  for(const who of Object.keys(CRT3_FILES))crt3Load(who);
  v3Part('creatures3');
}
