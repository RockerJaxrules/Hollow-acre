/* ================= the new valley's ground, ?v3=1 only (docs/V3_BUILD.md; tools/art2x/world/LAYOUT_PLAN_V3.md). The approved valley is data
   (tools/art2x/world/w1v3_world.py: levels, water, roads, districts, woods), copied here in its own paces and moved by T3.X, T3.Z so Grandpa's
   farmhouse stands at (0,-9.4). It is laid once onto a grid, one number for every pace of the valley, and everything else asks the grid:
   - what is underfoot (LAYERS and terr, which the footsteps, the crops and the townsfolk's paths already ask);
   - the picture of the ground, painted 8 x 8 paces at a time as you come near, each district in its own colours;
   - what stops you: water, a rock face, the edge of a drop. A road, a ramp or a stair that crosses a drop lets you through.
   With the switch off this file defines its names and touches nothing.
     t3Lev(x,z)   the level there (-2 to 3)        t3Way(x,z)   the kind of road (T3W), 0 for none
     t3Dist(x,z)  the district's name              t3Stop(x,z)  true where the ground itself stops you (water, a face)
     t3Free(x,z,m) open ground with m paces clear of roads, water and faces      t3Redo()  paint the ground again (a bridge mended)
   ================= */
const T3={on:V3.on,X:-282,Z:-309.4,W:600,H:640,x0:-292,z0:-320,w:622,h:662,FACE:1.55,pass:[],ready:false};
const T3W={path:1,lane:2,gravel:3,walk:4,cobble:5,yard:6,tar:7,stair:8,board:9,rail:10,field:11};
const t3I=(x,z)=>{const i=Math.round(x)-T3.x0,j=Math.round(z)-T3.z0;return (i<0||j<0||i>=T3.w||j>=T3.h)?-1:j*T3.w+i;};
// ---------------------------------------------------------------- the plan (its own paces: x east 0-600, y south 0-640)
function t3Blob(cx,cy,rx,ry,seed,n,wob){n=n||28;wob=wob||.16;seed=seed||0;const o=[];for(let k=0;k<n;k++){const a=2*Math.PI*k/n,r=1+wob*Math.sin(a*3+seed)+wob*.6*Math.sin(a*5+seed*2.3)+wob*.3*Math.sin(a*9+seed*1.7);o.push([cx+Math.cos(a)*rx*r,cy+Math.sin(a)*ry*r]);}return o;}
function t3Rough(P,amp,seed,step){step=step||7;const o=[],n=P.length;for(let i=0;i<n;i++){const [x0,y0]=P[i],[x1,y1]=P[(i+1)%n],L=Math.hypot(x1-x0,y1-y0),k=Math.max(1,Math.floor(L/step)),nx=L?-(y1-y0)/L:0,ny=L?(x1-x0)/L:0;
  for(let j=0;j<k;j++){const t=j/k,x=x0+(x1-x0)*t,y=y0+(y1-y0)*t;let d=(Math.sin(x*.061+seed)+Math.sin(y*.053+seed*1.7))*.5*amp+(Math.sin(x*.19+y*.07+seed*2.9)+Math.sin(y*.17-x*.05+seed))*.25*amp;if(j===0)d*=.3;o.push([x+nx*d,y+ny*d]);}}return o;}
const t3Pl=s=>s.trim().split(/\s+/).map(q=>q.split(',').map(Number));
function t3Plan(){const FL=t3Pl('56,140 100,96 170,84 214,98 236,120 290,126 350,124 410,122 448,104 500,86 548,104 570,150 574,220 566,300 576,380 566,460 574,530 548,590 470,606 380,598 300,612 210,600 120,598 64,566 34,500 30,420 42,350 30,280 36,200');
  const all=t3Pl('0,0 600,0 600,640 0,640'),B_=t3Blob,R_=t3Rough,Q=t3Pl;
  let LV=[[3,all],
    [2,Q('46,150 96,104 170,94 210,108 228,130 300,136 420,132 452,114 504,98 544,116 562,156 566,226 558,300 568,380 558,460 566,528 540,580 468,596 380,588 300,600 210,590 124,588 74,558 44,500 40,420 52,350 40,280 46,206')],
    [0,Q('84,190 130,150 190,150 240,150 300,150 380,146 452,140 510,132 540,160 548,230 540,300 548,380 536,460 540,520 516,566 450,574 380,566 300,576 210,566 130,560 90,530 70,470 70,410 80,350 70,290 76,236')],
    [2,Q('60,120 180,110 214,128 200,190 150,220 100,230 64,210')],[2,Q('452,120 548,112 556,170 520,200 470,190')],
    [1,B_(290,307,7,4.5,.6),'soft'],
    [1,Q('410,252 470,248 478,272 450,286 414,282')],[1,Q('150,300 210,296 232,330 214,372 160,380 138,344')],[1,Q('470,440 548,430 560,470 548,560 520,572 486,520')],
    [-1,Q('502,196 544,192 552,250 540,300 506,304 494,250')],[-1,Q('150,520 260,506 380,512 470,540 500,570 380,572 260,578 150,566')],
    [-1,B_(196,540,26,18,1.1)],[-2,B_(198,544,16,10,1.1)],[1,B_(330,150,26,15,2.2)],[0,B_(330,153,19,11,2.2)],[-1,B_(330,155,12,7,2.2)],[-2,B_(330,157,6,4,2.2)]];
  LV=LV.map((q,i)=>[q[0],i<3||i===5?q[1]:R_(q[1],5.5,i*1.3),q[2]]);LV[1][1]=R_(LV[1][1],7,1.1);LV[2][1]=R_(LV[2][1],7,2.3);
  const RV='330,40,1.4 336,60,1.6 348,80,1.8 364,100,2 376,116,2.4 380,128,3.4 386,140,3 398,160,2.8 418,180,2.9 440,200,3 462,222,3.1 478,248,3.2 488,276,3.3 492,304,3.4 494,330,3.5 496,352,3.6 500,378,3.7 504,404,3.9 508,426,4.4';
  const ST=['520,568,1.4 480,572,1.5 420,560,1.5 360,552,1.5 300,548,1.4 250,548,1.3 214,546,1.2','148,26,.9 150,60,1 148,110,1.1 150,150,1.1 166,190,1.2 190,230,1.2 226,262,1.2 262,274,1.2 330,274,1.3 384,297,1.3 420,294,1.3 452,296,1.4 478,306,1.5 492,316,1.6','526,210,1 516,240,1.1 508,266,1.2 494,290,1.3'];
  const LK=[Q('470,422 502,416 540,420 556,450 552,494 540,530 528,556 500,560 472,540 458,500 450,460'),B_(383,136,10,5.5,.2),B_(330,34,6,4,.4),B_(408,374,12,7,1.7),B_(330,157,5,3,2.2)];
  const IS=[B_(520,470,7,5,2.6),B_(490,500,4,3,3.9),B_(534,512,5,3.5,1.2)];
  let DI=[['meadow',all],['rim',all],['valley',FL],['birch',Q('56,140 100,96 170,84 214,100 236,140 220,200 170,236 110,240 66,216')],['ash',Q('214,0 452,0 448,104 410,122 350,124 290,126 236,118 214,96')],
    ['pine',Q('448,104 500,86 548,104 570,150 560,196 520,206 470,196 452,140')],['quarry',Q('290,128 376,128 372,176 330,182 296,170')],['farm',Q('230,252 290,246 330,262 334,298 318,312 290,338 250,336 228,300')],
    ['acre',B_(290,307,10,6.5,.6)],['corn',Q('306,300 330,280 326,220 340,196 374,184 404,196 418,236 410,262 396,300 378,334 340,344 310,336')],['town',Q('388,250 476,244 486,300 480,352 440,386 392,386 380,330 396,300')],
    ['wickham',Q('498,318 546,314 556,360 530,384 500,380')],['fen',Q('496,186 548,186 558,250 548,310 500,310 488,250')],['drowned',Q('440,400 560,404 570,470 558,572 480,580 444,520')],
    ['dry',Q('30,260 110,250 160,270 150,340 100,380 40,384')],['orchard',Q('330,350 380,346 392,400 350,420 322,396')],['rot',Q('130,470 230,452 262,500 240,560 170,572 120,536')],['lowfield',Q('240,506 380,506 470,530 500,572 380,578 262,582 240,560')]];
  DI=DI.map((q,i)=>[q[0],/meadow|rim|valley|acre/.test(q[0])?q[1]:R_(q[1],q[0]==='corn'?5:11,i*2.1)]);DI[2][1]=R_(FL,6,4.4);
  // the woods: what grows there, where, how thickly
  const WD=[['pine olive russet pine pine',all,.92],['birch birch birchgold birch birchgold',Q('56,140 100,96 170,84 214,100 232,140 216,196 170,230 110,236 66,212'),.9],['burnt burnt burnt dead pine',Q('214,0 452,0 446,100 410,118 350,118 290,120 236,112 214,94'),.32],
    ['pine pine pine pine',Q('448,104 500,86 548,104 568,150 556,192 520,200 470,190 454,140'),.92],['russet olive russet pine olive',Q('200,230 236,246 232,300 220,330 196,300'),.75],['dead dead willow dead bush',Q('496,186 548,186 558,250 548,310 500,310 488,250'),.26],
    ['rot dead rot dead olive',Q('130,470 230,452 262,500 240,560 170,572 120,536'),.62],['apple apple apple dead apple',Q('330,350 380,346 392,400 350,420 322,396'),.34],['russet olive russet pine',Q('80,400 160,390 230,420 240,460 130,470 80,450'),.7],
    ['olive russet pine',Q('420,400 450,420 448,480 424,500 400,470'),.5],['olive russet willow',Q('540,380 566,380 570,470 560,540 546,520 548,440'),.6]].map((q,i)=>[q[0].split(' '),i===0?q[1]:R_(q[1],10,i*1.9),q[2]]);
  // the ways. Route 9 keeps the plan's line but bows round Pruitt's garage and runs straight past the shops, so every shop front meets the
  // pavement; the stair up Church Hill climbs from the end of its lane, and the bounds path keeps clear of the farmhouse's step
  const RD=[['road','0,330 24,328 40,318 56,330 44,344 66,352 100,346 140,344 180,350 230,352 262,320 280,317 300,317.4 320,322 350,338 364,343 377,343 385,338.6 391,334.6 396,333.9 440,333.9 470,333.9 476,333.4'],
    ['lane','278,303 276,310 278,316.6'],['path','282,312.6 290,314 298,312.6 300.4,307 298.4,301.4 290,299.9 285,300.6 281,303.6 280.4,308 282,312.6'],
    ['lane','262,320 256,300 264,262 300,240 326,200 360,184 380,170'],['lane','391,332 391,312 402,292 420,262 440,228 460,206'],['lane','320,322 330,380 360,420 400,440 440,424 462,420'],
    ['lane','230,352 200,400 190,450 200,500 240,520 300,528 380,530 440,520 470,540'],['lane','180,350 150,300 130,250 130,200'],['stair','380,170 392,156 398,140 402,126 396,114 400,100'],
    ['path','400,100 380,86 350,74 330,60 320,44'],['path','350,74 300,80 270,92 300,112'],['road','476,333.4 480,336.6 485,340.8 489.8,342.4'],['bridge','489.8,342.4 501.2,344.2'],['lane','499.6,344 506,345 520,346 536,348 548,350'],['lane','530,346 534,320 539.8,313 540,303'],
    ['board','526.4,304.6 525.4,299 520,270 530,244 523,229 516.6,224.4 516,222.3'],['lane','533,322 526.4,304.6'],['lane','548,350 556,330 560,300'],['stair','560,300 572,280 566,262 580,246'],
    ['lane','412,334 412,352 420,364 427,369 436,372'],['lane','446,334 448,356 436,372'],['lane','428,334 429,310 431,294 433,289'],['stair','433,289 434,280'],['path','434,280 440,277.4 446,275.6 452,274.9 460.4,274.8 470.8,274.9'],['path','434,280 424,279.6'],
    ['rail','30,120 80,60 160,40 230,30 300,20 380,22 450,30 520,40 575,80 586,160 584,260 586,360 588,460 582,560 540,618 460,626 380,622 300,628 210,624 120,620 50,590 16,500 12,420 14,330 12,240 16,170 30,120'],['rail','588,560 600,580'],
    // the farm's own: the yard to the field, the hen barn and the shed
    ['lane','380,170 366,176 350,172 340,164 337,159'],['path','340,164 326,152 314,142'],['path','130,200 146,184 168,170 192,158 204,146'],['path','340,398 350,394 362,390'],['path','240,520 222,530 206,538 199,545'],['lane','530,309.8 534,311.6 540,311.6'],['path','180,350 172,342 170,336'],
    ['path','277,301.6 270.5,298.8 261.6,297.8 258.2,292 256,288'],['path','290,299.9 296,299'],['path','571,575 563,573.4 545,570 527,567 513,566.6'],
    // two planks over the stream at the corn's edge, where the walk of the bounds goes along the hooks
    ['path','326.5,280 327.5,276 327.5,271 327,267']].map(q=>[q[0],Q(q[1])]);
  return {FL,LV,RV:Q(RV),ST:ST.map(Q),LK,IS,DI,WD,RD};}
// a way goes over a stream in one straight run, so its planks lie side by side; each crossing is kept in T3.brs (a: where the planks begin, b: where they end)
function t3Over(P,kd){if(kd!=='lane'&&kd!=='path'&&kd!=='stair')return P;const S=[];for(let i=0;i+1<P.length;i++){const a=P[i],b=P[i+1],L=Math.hypot(b[0]-a[0],b[1]-a[1]),n=Math.max(1,Math.ceil(L*4));for(let j=0;j<n;j++)S.push([a[0]+(b[0]-a[0])*j/n,a[1]+(b[1]-a[1])*j/n,j===0]);}S.push([...P[P.length-1],true]);
  const wet=q=>{const w=t3At(T3.wat,q[0],q[1],0);return w===1||w===3;},R=[];for(let i=0;i<S.length;i++)if(wet(S[i])){let j=i;while(j+1<S.length&&(wet(S[j+1])||S.slice(j+1,j+9).some(wet)))j++;R.push([i,j]);i=j;}
  if(!R.length)return P;const o=[];let at=0;for(const [i,j] of R){const A=Math.max(0,i-9),B=Math.min(S.length-1,j+9);if(j-i>60){continue;}for(let k=at;k<A;k++)if(S[k][2])o.push([S[k][0],S[k][1]]);const a=S[A],b=S[B],L=Math.hypot(b[0]-a[0],b[1]-a[1])||1,ux=(b[0]-a[0])/L,uz=(b[1]-a[1])/L,hw=T3HW[kd]+.02;o.push([a[0],a[1]],[b[0],b[1]]);
    // the planks reach a step past the water on both banks, at the edges of the deck too
    let s0=L,s1=0;for(let s=0;s<=L;s+=.1)for(const q of [-hw,-hw/2,0,hw/2,hw])if(t3Bi(a[0]+ux*s-uz*q,a[1]+uz*s+ux*q,k=>t3C(6,k,T3.wat[k]))>=.44){s0=Math.min(s0,s);s1=Math.max(s1,s);}if(s1>=s0){s0=Math.max(0,s0-.5);s1=Math.min(L,s1+.5);T3.brs.push({a:[a[0]+ux*s0,a[1]+uz*s0],b:[a[0]+ux*s1,a[1]+uz*s1],hw,kd});}at=B+1;}
  for(let k=at;k<S.length;k++)if(S[k][2])o.push([S[k][0],S[k][1]]);return o;}
// ---------------------------------------------------------------- the grid
const t3G=p=>p.map(q=>[q[0]+T3.X,q[1]+T3.Z]);   // the plan's paces to the game's
function t3Rows(P,fn){let a=1e9,b=-1e9;for(const p of P){a=Math.min(a,p[1]);b=Math.max(b,p[1]);}   // every whole pace inside a polygon, a row at a time
  for(let j=Math.max(0,Math.ceil(a)-T3.z0);j<=Math.min(T3.h-1,Math.floor(b)-T3.z0);j++){const z=j+T3.z0+1e-4,xs=[];for(let i=0,n=P.length;i<n;i++){const p=P[i],q=P[(i+1)%n];if((p[1]>z)!==(q[1]>z))xs.push(p[0]+(z-p[1])/(q[1]-p[1])*(q[0]-p[0]));}
    xs.sort((m,n)=>m-n);for(let k=0;k+1<xs.length;k+=2)for(let i=Math.max(0,Math.ceil(xs[k])-T3.x0),e=Math.min(T3.w-1,Math.floor(xs[k+1])-T3.x0);i<=e;i++)fn(j*T3.w+i);}}
function t3Line(P,m,fn){for(let i=0;i+1<P.length;i++){const p=P[i],q=P[i+1],x0=Math.floor(Math.min(p[0],q[0])-m),x1=Math.ceil(Math.max(p[0],q[0])+m),z0=Math.floor(Math.min(p[1],q[1])-m),z1=Math.ceil(Math.max(p[1],q[1])+m);
    for(let z=z0;z<=z1;z++)for(let x=x0;x<=x1;x++){const k=t3I(x,z);if(k<0)continue;const d=segDist(x,z,p[0],p[1],q[0],q[1]);if(d<=m)fn(k,d,x,z,i);}}}
// a long straight run between two of the plan's points wanders a little, less toward its ends, so no lane is ruled
function t3Wander(P,amp,seed){const o=[];for(let i=0;i+1<P.length;i++){const [x0,z0]=P[i],[x1,z1]=P[i+1],L=Math.hypot(x1-x0,z1-z0),n=Math.max(1,Math.round(L/4)),nx=-(z1-z0)/(L||1),nz=(x1-x0)/(L||1);
    for(let k=0;k<n;k++){const t=k/n,s=Math.sin(Math.PI*t),d=L<14?0:(fbm((x0+(x1-x0)*t)*.07+seed,(z0+(z1-z0)*t)*.07)-.5)*2*amp*s;o.push([x0+(x1-x0)*t+nx*d,z0+(z1-z0)*t+nz*d]);}}o.push(P[P.length-1]);return o;}
// how far each pace lies inside (+) or outside (-) the edge of a layer of ground, in 32nds of a pace (-128: no edge near). Read between the
// paces it gives a line that runs true at any slant, and the picture, the feet and the map's check all read the same one
const t3Sd=(l,k,v)=>{const A=T3.sd[l],q=v<-3.9?-125:v>3.9?125:Math.round(v*32);if(q>A[k])A[k]=q;};
const t3C=(l,k,on)=>{const v=T3.sd[l][k];return on?(v>=0&&v<16?.5+v/32:1):v===0?.49:(v>-16&&v<0?.5+v/32:0);};
const T3OF=[0,1,1,5,3,2,1,4,2,1,1,1];   // the layer a kind of way is drawn on (by T3W)
// all the ways together at a pace, and at any spot
function t3Any(k){const s=T3.sd,v=Math.max(s[1][k],s[2][k],s[3][k],s[4][k],s[5][k]);return T3.way[k]?(v>=0&&v<16?.5+v/32:1):v===0?.49:(v>-16&&v<0?.5+v/32:0);}
function t3Bi(x,z,fn){const x0=Math.floor(x),z0=Math.floor(z),k=t3I(x0,z0);if(k<0||x0-T3.x0>=T3.w-1||z0-T3.z0>=T3.h-1)return 0;const u=x-x0,v=z-z0;return fn(k)*(1-u)*(1-v)+fn(k+1)*u*(1-v)+fn(k+T3.w)*(1-u)*v+fn(k+T3.w+1)*u*v;}
const t3OnWay=(x,z)=>t3Bi(x,z,t3Any);
const T3HW={bridge:1.9,road:1.75,lane:1.15,path:.8,stair:1.25,board:1.2,rail:1.4};
function t3Build(){if(T3.ready)return;const n=T3.w*T3.h,D=T3.plan=t3Plan();T3.lev=new Int8Array(n).fill(3);T3.way=new Uint8Array(n);T3.dis=new Uint8Array(n);T3.wat=new Uint8Array(n);T3.wood=new Uint8Array(n);T3.can=new Uint8Array(n);T3.soft=new Uint8Array(n);T3.sd=[0,1,2,3,4,5,6].map(()=>new Int8Array(n).fill(-128));T3.ld=new Int8Array(n).fill(64);T3.under=new Uint8Array(n);T3.brs=[];
  const ring=P=>{const G=t3G(P);return G.concat([G[0]]);},near=(P,m,fn)=>{const M=new Map();t3Line(ring(P),m,(k,d)=>{const e=M.get(k);if(e===undefined||d<e)M.set(k,d);});const IN=new Set();t3Rows(t3G(P),k=>{if(M.has(k))IN.add(k);});for(const [k,d] of M)fn(k,IN.has(k)?d:-d);};   // (the distance to a shape's edge, + inside it)
  const drop=(P,v)=>t3Line(P,1.2,(k,d)=>{const q=Math.round(d*32);if(q<T3.ld[k])T3.ld[k]=q;});
  for(const [lv,P,s] of D.LV){t3Rows(t3G(P),k=>{T3.lev[k]=lv;T3.soft[k]=s?1:0;});drop(ring(P));}
  T3.dn=D.DI.map(q=>q[0]);D.DI.forEach(([,P],i)=>t3Rows(t3G(P),k=>{T3.dis[k]=i;}));
  D.WD.forEach(([,P],i)=>t3Rows(t3G(P),k=>{T3.wood[k]=i+1;}));t3Rows(t3G(D.FL),k=>{if(T3.wood[k]===1)T3.wood[k]=0;});   // the rim's woods stop at the valley floor
  {const w=T3.wood.slice(),q=T3.w;for(let j=5;j<T3.h-5;j++)for(let i=5;i<q-5;i++){const k=j*q+i;if(w[k]===w[k-5]&&w[k]===w[k+5]&&w[k]===w[k-5*q]&&w[k]===w[k+5*q])continue;T3.wood[k]=w[k+Math.round((fbm(i*.19+3,j*.19)-.5)*9)+q*Math.round((fbm(i*.19,j*.19+7)-.5)*9)];}}   // and no wood ends in a straight line
  // water: the river and its streams, the lakes less their islands
  const wet=(P,v)=>{for(let i=0;i+1<P.length;i++){const a=P[i],b=P[i+1],m=Math.max(a[2],b[2]);t3Line([[a[0]+T3.X,a[1]+T3.Z],[b[0]+T3.X,b[1]+T3.Z]],m+2.6,(k,d,x,z)=>{const L=Math.hypot(b[0]-a[0],b[1]-a[1])||1,t=clamp(((x-T3.X-a[0])*(b[0]-a[0])+(z-T3.Z-a[1])*(b[1]-a[1]))/(L*L),0,1),w=a[2]+(b[2]-a[2])*t+(fbm(x*.35,z*.35)-.5)*.9;if(d<w)T3.wat[k]=v;t3Sd(6,k,w-d);});}};
  wet(D.RV,1);for(const s of D.ST)wet(s,1);D.LK.forEach((P,i)=>{t3Rows(t3G(P),k=>{T3.wat[k]=i===0?2:1;});near(P,2,(k,d)=>t3Sd(6,k,d));});for(const P of D.IS){t3Rows(t3G(P),k=>{T3.wat[k]=0;});near(P,2,(k,d)=>{T3.sd[6][k]=Math.min(T3.sd[6][k]===-128?127:T3.sd[6][k],Math.round(-d*32));});}
  t3Rows(t3G(D.LK[0]).map(p=>{const cx=226,cz=182,dx=p[0]-cx,dz=p[1]-cz,l=Math.hypot(dx,dz)||1;return [p[0]+dx/l*2.4,p[1]+dz/l*2.4];}),k=>{T3.lev[k]=0;T3.soft[k]=0;});{drop(t3G(D.LK[0]).map(p=>{const dx=p[0]-226,dz=p[1]-182,l=Math.hypot(dx,dz)||1;return [p[0]+dx/l*2.4,p[1]+dz/l*2.4];}).concat([(p=>{const dx=p[0]-226,dz=p[1]-182,l=Math.hypot(dx,dz)||1;return [p[0]+dx/l*2.4,p[1]+dz/l*2.4];})(t3G(D.LK[0])[0])]));}
  {const f=T3.dn.indexOf('fen');for(let j=0;j<T3.h;j++)for(let i=0;i<T3.w;i++){const k=j*T3.w+i;if(T3.dis[k]===f&&!T3.wat[k]&&T3.lev[k]<0){const q=fbm(i*.12+3,j*.12+8)-.53;if(q>0)T3.wat[k]=3;t3Sd(6,k,q*13);}}}   // the Fen's black pools
  // the ways, each the kind of ground it is walked on; a pace either side of a way that crosses a drop is a way through it (T3.can)
  T3.ways=D.RD.map(([k,P],i)=>[k,k==='rail'||i===2?t3G(P):k==='road'?t3Wander(t3G(P.slice(0,11)),1.4,i*3.7).concat(t3G(P.slice(11))):t3Over(t3Wander(t3G(P),1.5,i*3.7),k)]);
  const set=(k,v,o)=>{const w=T3.way[k];if(!w||o>=(T3ORD[w]||0))T3.way[k]=v;};
  for(const [kd,P] of T3.ways){const hw=T3HW[kd],v={road:T3W.tar,lane:T3W.lane,path:T3W.path,stair:T3W.stair,board:T3W.board,bridge:T3W.board,rail:T3W.rail}[kd];
    t3Line(P,hw+2.8,(k,d,x,z)=>{if(kd!=='road'&&T3.wat[k]&&T3.wat[k]!==2&&d<hw+.4)T3.under[k]=1;const j=kd==='road'||kd==='board'||kd==='bridge'||kd==='stair'?0:(fbm(x*.7,z*.7)-.5)*.7;
      t3Sd(T3OF[v],k,hw+j-d);if(kd==='rail')t3Sd(5,k,hw+j-d);if(kd==='road'){const e=hw+1.05+(x>107&&x<194&&z<32?0:(fbm(x*.5+7,z*.5)-.5)*.5)-d;t3Sd(5,k,e);t3Sd(3,k,e);t3Sd(1,k,e);}
      if(d<hw+j)set(k,v,T3ORD[v]);else if(kd==='road'&&T3.sd[5][k]>=0&&d<hw+1.4)set(k,x>107&&x<194&&z<32?T3W.walk:T3W.gravel,T3ORD[T3W.gravel]);
      if(kd!=='rail'&&d<hw+(kd==='road'?2.6:kd==='lane'?1.3:.75))T3.can[k]=1;});}
  {const c=T3.can.slice();for(let k=3;k<n-3;k++)if(!c[k]&&c[k-1]&&(c[k+1]||c[k+2]||c[k+3]))for(let q=0;q<3&&!c[k+q];q++)T3.can[k+q]=1;}   // (no stub of a face left standing between two parts of one ramp)
  // a road, a lane or a footbridge crosses a stream dry; the boards cross the river and the pools
  for(let k=0;k<n;k++)if(T3.wat[k]){const w=T3.way[k];if(w&&w!==T3W.rail&&!(T3.wat[k]===2)){T3.dry=T3.dry||new Uint8Array(n);T3.dry[k]=1;}}
  // the planks themselves, a quarter pace at a time: a slanting footbridge carries you over all of its width, not only over the whole paces under it
  T3.deck=new Set();for(const {a,b,hw} of T3.brs)t3Plank(a,b,hw,1);
  for(const [kd,P] of T3.ways){if(kd!=='board')continue;const hw=T3HW[kd]+.1;for(let i=0;i+1<P.length;i++){const a=P[i],b=P[i+1],L=Math.hypot(b[0]-a[0],b[1]-a[1]);if(!L)continue;const ux=(b[0]-a[0])/L,uz=(b[1]-a[1])/L;
    for(let s=0;s<L;s+=.2){const x=a[0]+ux*s,z=a[1]+uz*s,w=t3At(T3.wat,x,z,0)||t3At(T3.wat,x+ux,z+uz,0)||t3At(T3.wat,x-ux,z-uz,0);if(w!==1&&w!==3)continue;for(let q=-hw;q<=hw;q+=.2)T3.deck.add(t3DK(x-uz*q,z+ux*q));}}}
  T3.ready=true;}
function t3Plank(a,b,hw,on){const L=Math.hypot(b[0]-a[0],b[1]-a[1]),ux=(b[0]-a[0])/L,uz=(b[1]-a[1])/L;for(let s=0;s<=L;s+=.2)for(let q=-hw-.05;q<=hw+.05;q+=.2)T3.deck[on?'add':'delete'](t3DK(a[0]+ux*s-uz*q,a[1]+uz*s+ux*q));}   // planks to walk on, or taken up
const t3DK=(x,z)=>Math.round((x-T3.x0)*4)*8192+Math.round((z-T3.z0)*4);
const T3ORD=[0,1,2,3,4,5,2,8,6,7,2,3];   // which way wins where two meet (by T3W)
const t3At=(g,x,z,d)=>{const k=t3I(x,z);return k<0?d:g[k];};
const t3Lev=(x,z)=>t3At(T3.lev,x,z,3),t3Way=(x,z)=>t3At(T3.way,x,z,0),t3Dist=(x,z)=>{const k=t3I(x,z);return k<0?'rim':T3.dn[T3.dis[k]];};
const t3Wet=(x,z)=>{const k=t3I(x,z);return k<0?0:(T3.dry&&T3.dry[k]?0:T3.wat[k]);};
// paint a patch of ground a kind of way (the square's cobbles, a yard), before the grid is read by anything else
function t3Patch(x0,z0,x1,z1,v,rag){const hx=(x1-x0)/2,hz=(z1-z0)/2,cx=x0+hx,cz=z0+hz,r=rag?Math.min(hx*.8,hz*.8,rag>.4?2.2:.9):0,l=T3OF[v];for(let z=Math.floor(z0-2);z<=Math.ceil(z1+2);z++)for(let x=Math.floor(x0-2);x<=Math.ceil(x1+2);x++){const k=t3I(x,z);if(k<0)continue;
    const qx=Math.abs(x-cx)-hx+r,qz=Math.abs(z-cz)-hz+r,d=Math.hypot(Math.max(qx,0),Math.max(qz,0))+Math.min(Math.max(qx,qz),0)-r+(rag?(fbm(x*.6,z*.6)-.5)*rag*2:-.01);if((T3ORD[T3.way[k]]||0)>Math.max(3,T3ORD[v]||0))continue;t3Sd(l,k,-d);if(l===5)t3Sd(1,k,-d);if(d<=0)T3.way[k]=v;}}
// a piece of ground made level and dry (a yard, a house's plot), with a rounded, wandering edge
function t3Level(x0,z0,x1,z1,lv){const hx=(x1-x0)/2,hz=(z1-z0)/2,cx=x0+hx,cz=z0+hz,r=2.6;for(let z=Math.floor(z0-3);z<=Math.ceil(z1+3);z++)for(let x=Math.floor(x0-3);x<=Math.ceil(x1+3);x++){const k=t3I(x,z);if(k<0)continue;const qx=Math.abs(x-cx)-hx+r,qz=Math.abs(z-cz)-hz+r,d=Math.hypot(Math.max(qx,0),Math.max(qz,0))+Math.min(Math.max(qx,qz),0)-r+(fbm(x*.4,z*.4)-.5)*1.1;
    T3.ld[k]=Math.min(64,Math.round(Math.abs(d)*32));if(d<=0){T3.lev[k]=lv;T3.soft[k]=0;}if(d<=1){if(d<=0&&!T3.way[k])T3.wat[k]=0;const v=Math.round(d*32);if(T3.sd[6][k]>v)T3.sd[6][k]=T3.wat[k]?Math.max(1,v):Math.min(-1,v);}}}
// a way laid by hand along points, hw to each side, where nothing lies yet
function t3Lay(P,v,hw,rag){const l=T3OF[v];t3Line(P,hw+2,(k,d,x,z)=>{const e=hw+(fbm(x*.7,z*.7)-.5)*(rag===undefined?.6:rag)-d;if(T3.wat[k])return;t3Sd(l,k,e);if(e>=0&&!T3.way[k])T3.way[k]=v;});}
// how much of the ground round a point is of a kind, smoothly between the grid's paces (the picture's edges and the feet agree)
function t3Mix(x,z,fn){const x0=Math.floor(x),z0=Math.floor(z),u=x-x0,v=z-z0;return (fn(x0,z0)?1:0)*(1-u)*(1-v)+(fn(x0+1,z0)?1:0)*u*(1-v)+(fn(x0,z0+1)?1:0)*(1-u)*v+(fn(x0+1,z0+1)?1:0)*u*v;}
const t3Wc=k=>t3C(6,k,T3.wat[k]&&(T3.under[k]||!(T3.dry&&T3.dry[k])));
const t3InWet=(x,z)=>t3Bi(x,z,t3Wc)>=.5&&!(T3.deck&&T3.deck.has(t3DK(x,z)));
// a drop's face hangs below the high ground's edge, T3.FACE paces for each level; you can't stand on it, nor step off its lip
const t3Lc=(i,l)=>{const h=i<0?.5:Math.min(.5,T3.ld[i]/32);return k=>l>=k?.5+h:.5-h;};   // (a pace's share in the ground at least k high, by its distance to the drop)
function t3Lv(x,z){const x0=Math.floor(x),z0=Math.floor(z),u=x-x0,v=z-z0,a=t3Lev(x0,z0),b=t3Lev(x0+1,z0),c=t3Lev(x0,z0+1),d=t3Lev(x0+1,z0+1);if(a===b&&a===c&&a===d)return a;
  const e=(q,i,j)=>t3Lc(t3I(x0+i,z0+j),q);let r=-2;for(let k=-1;k<=3;k++){const m=e(a,0,0)(k)*(1-u)*(1-v)+e(b,1,0)(k)*u*(1-v)+e(c,0,1)(k)*(1-u)*v+e(d,1,1)(k)*u*v;if(m>=.5)r=k;}return r;}
const t3Soft=(x,z)=>t3At(T3.soft,x,z,0)||t3At(T3.soft,x-1,z,0)||t3At(T3.soft,x+1,z,0)||t3At(T3.soft,x,z-1,0)||t3At(T3.soft,x,z-2,0)||t3At(T3.soft,x,z+1,0);
const t3Cn=(x,z)=>t3At(T3.can,x,z,0);   // (a ramp: no face hangs there, nor to be bumped into)
function t3Face(x,z){const h=t3Lv(x,z);for(let k=.25;k<=T3.FACE*3+.1;k+=.5){const u=t3Lv(x,z-k);if(u>h&&k<=(u-h)*T3.FACE)return !(t3Cn(x,z-k)||t3Cn(x,z-k+.5));}return t3Lv(x-.35,z)!==h&&!t3Cn(x-.35,z)||t3Lv(x+.35,z)!==h&&!t3Cn(x+.35,z)||t3Lv(x,z+.35)!==h&&!t3Cn(x,z+.35);}
function t3Rock(x,z){const k=t3I(x,z);if(k<0)return true;const a=T3.lev[k];   // (most of the valley is level: look closely only near a drop)
  let near=false;for(let dz=-5;dz<=1&&!near;dz++)for(let dx=-1;dx<=1;dx++){const q=t3I(x+dx,z+dz);if(q>=0&&T3.lev[q]!==a){near=true;break;}}
  return near&&!T3.can[k]&&!t3Soft(x,z)&&t3Face(x,z);}
const t3Stop=(x,z)=>t3InWet(x,z)||t3Rock(x,z);
function t3Free(x,z,m){m=m||0;const r=Math.ceil(m);for(let dz=-r;dz<=r;dz++)for(let dx=-r;dx<=r;dx++){if(Math.hypot(dx,dz)>m+.6)continue;const k=t3I(x+dx,z+dz);if(k<0||T3.way[k]||T3.wat[k])return false;}return !t3Rock(x,z)&&!t3Rock(x,z+.6);}
// ---------------------------------------------------------------- the ground's colours, district by district: the grass and the forest floor of
// today's textures, taken toward each district's own hue (how much of red, green and blue)
const T3TINT={meadow:[1,1,1],valley:[1,1,1],farm:[1,1,1],acre:[1,1,1],corn:[1.02,.98,.92],town:[1,1,1],wickham:[.9,.99,1.04],birch:[1.12,1.04,.84],ash:[.86,.79,1.12],pine:[.76,.87,.98],quarry:[1.02,.98,1.16],
  fen:[.74,.86,1.2],drowned:[.86,.97,1.06],dry:[1.2,1.07,.86],orchard:[1.08,1.03,.9],rot:[1.02,.84,.88],lowfield:[1.26,1.11,.84],rim:[.82,.9,1]};
const T3WET={1:[1,1,1],2:[.62,.6,1.02],3:[.42,.46,.5]};
const t3Black=()=>{if(!T3.blk){const c=document.createElement('canvas');c.width=CH;c.height=CH;const g=c.getContext('2d');g.fillStyle='#0a090c';g.fillRect(0,0,CH,CH);T3.blk=c;}return T3.blk;};
const t3Lum=(r,g,b)=>r*.3+g*.59+b*.11;
const T3LAY=[0,1,2,5,3,4,6];   // the order the kinds of ground lie in: the shoulder's gravel under the pavement and the tar
// ---- the farm's own ground (the yard's new art: one flat tone of grass, one of trodden earth, and all the life strewn over it by where it lies,
// always the same for the same spot). T3N.at(x,z): how much of it there is here, 0 (today's ground) to 1
const T3N={at:null,ok:false,G:[128,132,63],G1:[119,124,61],G2:[136,138,70],lines:[],leaf:[]};
// the town's paving (tiles of T3T px that repeat without a seam: tools/v3/tiles3.py): setts, slabs and tar by layer. T3N.worn: where a century of feet has
// smoothed the square, [points, half width] in paces
const T3T=384,T3KB=[[176,169,155],[157,150,139],[103,97,96],[77,72,73],[47,45,53]];T3N.tx=null;T3N.worn=[];
function t3Pave(){const o={};for(const [i,n] of [[2,'setts'],[3,'walk'],[4,'tar']]){const im=SPR['v3_tex_'+n]&&IMG[SPR['v3_tex_'+n].src];if(!im)return;const c=document.createElement('canvas');c.width=c.height=T3T;const q=c.getContext('2d');q.drawImage(im,0,0);o[i]=q.getImageData(0,0,T3T,T3T).data;}T3N.tx=o;}
const t3Vn=(x,y)=>{const a=Math.floor(x),b=Math.floor(y),u=x-a,v=y-b,p=u*u*(3-2*u),q=v*v*(3-2*v);return (hash(a,b)*(1-p)+hash(a+1,b)*p)*(1-q)+(hash(a,b+1)*(1-p)+hash(a+1,b+1)*p)*q;};
const t3Hard=(x,z)=>{const w=t3Way(x,z);return w===7||w===4||w===5||w===8;};
const t3Bare=w=>w===1||w===2||w===6||w===10||w===11;
const t3Wob=(wx,wy)=>(t3Vn(wx/15+31,wy/15)-.5)*.42+(t3Vn(wx/4,wy/4+9)-.5)*.06;
const t3Dirt=(wx,wy)=>{const s=t3Bi(wx/32,wy/32,t3Any);return s>.999?1:s<.001?0:s+t3Wob(wx+31,wy);};
// how thick the grass stands (over .62 it is a drift), and where the field turns drier: slow noises, read every 8 px and eased between
const t3Thick=(wx,wy)=>(t3Vn(wx/74+3,wy/74+8)-.5)*1.5+.55*(t3Vn(wx/30,wy/30+40)-.5)*1.5;
function t3Slow(X0,Y0,S){const n=(S>>3)+3,A=new Float32Array(n*n),B2=new Float32Array(n*n);for(let j=0;j<n;j++)for(let i=0;i<n;i++){const x=X0+(i-1)*8,y=Y0+(j-1)*8;A[j*n+i]=t3Thick(x,y);B2[j*n+i]=(t3Vn(x/92+60,y/92+7)-.5)*1.3+.45*(t3Vn(x/34+11,y/34)-.5)+.22*(t3Vn(x/9,y/9+70)-.5);}
  const at=(F,x,y)=>{const u=(x-X0)/8+1,v=(y-Y0)/8+1,a=Math.max(0,Math.min(n-2,u|0)),b=Math.max(0,Math.min(n-2,v|0)),p=u-a,q=v-b,k=b*n+a;return (F[k]*(1-p)+F[k+1]*p)*(1-q)+(F[k+n]*(1-p)+F[k+n+1]*p)*q;};return {A,D:B2,at};}
// the grass clumps in a district's own hue, coloured once
const T3TU={};
function t3Tu(d,im){const c=T3TINT[d]||T3TINT.valley;if(c[0]===1&&c[1]===1&&c[2]===1)return im;if(T3TU[d])return T3TU[d];const k=document.createElement('canvas');k.width=im.width;k.height=im.height;const g=k.getContext('2d');g.drawImage(im,0,0);const D=g.getImageData(0,0,k.width,k.height),a=D.data;for(let i=0;i<a.length;i+=4)for(let q=0;q<3;q++)a[i+q]=Math.min(255,a[i+q]*c[q]);g.putImageData(D,0,0);return T3TU[d]=k;}
function t3Strew(g,x0,z0,N){let any=false;for(let j=0;j<=N&&!any;j+=2)for(let i=0;i<=N;i+=2)if(T3N.at(x0+i,z0+j)>.1){any=true;break;}if(!any)return;
  const im=n=>SPR['v3_'+n]&&IMG[SPR['v3_'+n].src],tu=im('clumps'),st=im('stones'),lf=im('leaves');if(!tu)return;const X0=x0*32,Y0=z0*32,S=N*32,put=[];
  // per pace: 1 a trodden way close by, 2 a drop or water close by, 4 the old field; so most of the grass is strewn without looking closely
  const PM=N+4,pc=new Uint8Array(PM*PM).fill(255),near=(wx,wy)=>{const X=Math.floor(wx/32),Z=Math.floor(wy/32),i=X-x0+1,j=Z-z0+1;if(i<0||j<0||i>=PM||j>=PM)return 3;const q=j*PM+i;if(pc[q]===255){let v=0;const l=t3Lev(X,Z);for(let b=-5;b<=2;b++)for(let a=-1;a<=2;a++){const k=t3I(X+a,Z+b);if(k<0){v|=2;continue;}if(b>=-1&&T3.way[k])v|=T3.way[k]===11?5:1;if(T3.lev[k]!==l||T3.wat[k])v|=2;}if(LAYERS.dark(X,Z))v|=8;pc[q]=v;}return pc[q];};   // (8: under the trees)
  const wild=(wx,wy)=>t3Way(Math.round(wx/32),Math.round(wy/32))===11,ok=(wx,wy)=>{const x=wx/32,z=wy/32;const w=near(wx,wy);return (!(w&1)||t3Dirt(wx,wy)<.5||wild(wx,wy))&&(!(w&2)||!t3InWet(x,z)&&!t3Rock(x,z));};
  // ruts: one cart, two wheels, that wander and bite and let go together; a lit lip here and there on the side the light comes from
  for(const [kd,P] of T3.ways){if(kd!=='lane')continue;let run=0;for(let i=0;i+1<P.length;i++){const a=P[i],b=P[i+1],L=Math.hypot(b[0]-a[0],b[1]-a[1])*32,r0=run;run+=L;if(Math.max(a[0],b[0])<x0-2||Math.min(a[0],b[0])>x0+N+2||Math.max(a[1],b[1])<z0-2||Math.min(a[1],b[1])>z0+N+2)continue;const ux=(b[0]-a[0])*32/L,uz=(b[1]-a[1])*32/L,up=Math.abs(uz)>Math.abs(ux);
      for(let s=0;s<L;s+=.8){const t=r0+s,w0=4.2*Math.sin(t*.031)+2.6*Math.sin(t*.071+1)+1.1*Math.sin(t*.19),e=Math.max(0,Math.min(1,.62+.46*Math.sin(t*.043+.4)+.26*Math.sin(t*.11+2)));if(e<.14)continue;
        for(const sd of [-1,1]){const o=sd*9.5+w0,wx=Math.round(a[0]*32+ux*s-uz*o),wy=Math.round(a[1]*32+uz*s+ux*o);if(wx<X0-4||wy<Y0-4||wx>X0+S+4||wy>Y0+S+4||T3N.at(wx/32,wy/32)<.6||t3Hard(Math.round(wx/32),Math.round(wy/32))||t3Dirt(wx,wy)<.6)continue;
          const w=Math.max(1,Math.round(3.4*e+.6*Math.sin(t*.5+sd))),h=w>>1,bar=(c,q,n)=>{g.fillStyle=c;up?g.fillRect(wx-X0-h+q,wy-Y0,n,1):g.fillRect(wx-X0,wy-Y0-h+q,1,n);};
          bar('#a3825f',0,w);if(w>2&&t3Vn(wx/7,wy/7+52)>.36)bar('#937252',1,w-2);if(e>.55&&t3Vn(wx/8+51,wy/8)>.56)bar('#d2b690',w,1);}}}}
  // the grass, in clumps of four sizes that lean every way: thick where the slow noises run high, along the banks of paths and the feet of fences, a sprig here and
  // there in the open; they stand off from each other by their size, and are laid by row
  const CX=9,CY=6;for(let b=Math.floor((Y0-4)/CY);b*CY<Y0+S+26;b++)for(let a=Math.floor((X0-22)/CX);a*CX<X0+S+22;a++){const h=hash(a*3+1,b*5+2),wx=a*CX+(hash(a,b+77)*8|0),wy=b*CY+(hash(a+51,b)*6|0),W=T3N.at(wx/32,wy/32);if(W<.3||hash(a*7,b*3)>W*1.25-.2)continue;
    let v=Math.max(0,Math.min(1,(t3Thick(wx,wy)-.13)*3));const nr=near(wx,wy);
    if(v<.75&&t3Vn(wx/26+90,wy/26)>.4){let e=0;if(nr&1)for(const [dx,dy] of [[0,-10],[0,9],[10,0],[-10,0]])if(t3Dirt(wx+dx,wy+dy)>=.5){e=.62;break;}if(!e)for(const l of T3N.lines)if(wx>l[0]*32-9&&wx<l[2]*32+9&&wy>l[1]*32-7&&wy<l[3]*32+8){e=.7;break;}v=Math.max(v,e);}
    const old=nr&4&&wild(wx,wy);if(old)v*=.45;if(nr&8)v*=.42;   // an old field: weeds come up through it in patches
    const q=hash(a+9,b+13);let z;if(v>.75){z=q<.3?1:q<.76?2:3;if(h>(z===3?.4:z===2?.62:.8))continue;}else if(v>.3){z=q<.34?0:q<.82?1:2;if(h>v*.55)continue;}else{z=q<.55?0:1;if(h>(old?.012:.02))continue;}
    if(!ok(wx,wy))continue;const dr=hash(b+4,a+31)<.075?4:-1;put.push([wy,wx,dr<0||z<1?z:4,(hash(a+17,b+5)*16|0)%16]);}
  // and sprigs between the two ruts of a lane
  for(const [kd,P] of T3.ways){if(kd!=='lane')continue;for(let i=0;i+1<P.length;i++){const a=P[i],b=P[i+1];if(Math.max(a[0],b[0])<x0-2||Math.min(a[0],b[0])>x0+N+2||Math.max(a[1],b[1])<z0-2||Math.min(a[1],b[1])>z0+N+2)continue;const L=Math.hypot(b[0]-a[0],b[1]-a[1])*32,ux=(b[0]-a[0])*32/L,uz=(b[1]-a[1])*32/L;
      for(let s=4;s<L;s+=7){const cx=a[0]*32+ux*s,cy=a[1]*32+uz*s,h=hash(cx|0,cy|0);if(h>.62||t3Hard(Math.round(cx/32),Math.round(cy/32))||t3Vn(cx/40+4,cy/40)<.42||T3N.at(cx/32,cy/32)<.6||t3Dirt(cx,cy)<.8)continue;put.push([cy+(h*7|0)-2,cx-uz*((h*23)%6-3)|0,h<.3?0:1,(h*97|0)%16]);}}}
  put.sort((m,n)=>m[0]-n[0]);for(const [wy,wx,c,d] of put)g.drawImage(t3Tu(t3Dist(wx/32,wy/32),tu),d*40,c*26,40,26,wx-X0-20,(wy|0)-Y0-23,40,26);
  // stones: here and there a big one with its crumbs on the bank of a path, never in a row
  if(st)for(let b=Math.floor((Y0-20)/92);b*92<Y0+S+20;b++)for(let a=Math.floor((X0-20)/92);a*92<X0+S+20;a++){if(hash(a*5+3,b*7+1)>.62)continue;for(let t=0;t<12;t++){const wx=a*92+hash(a+t*3,b)*92|0,wy=b*92+hash(a,b+t*5)*92|0;if(T3N.at(wx/32,wy/32)<.6||!(near(wx,wy)&1))continue;const f=t3Dirt(wx,wy);if(f<.52||f>.74&&!(f===1&&t<4&&wild(wx,wy))||t3Hard(Math.round(wx/32),Math.round(wy/32)))continue;
        const ks=[[0,5,6],[2,4],[1,3,6],[4,5],[2,1,5],[3,6],[1,5]][(hash(a+8,b+8)*7|0)%7],tn=(hash(a,b+3)*3|0)%3,sd=hash(b,a)<.5?1:-1;ks.forEach((k,i)=>g.drawImage(st,k*11,(i<2?tn:(tn+1)%3)*8,11,8,wx-X0-5+Math.round(i*(5+hash(k,a)*3)*sd),wy-Y0-4+(i?(hash(b,k)*6|0)-2:0),11,8));break;}}
  // under the trees: old leaves in drifts, and in the pines needles
  if(lf)for(let Z=z0-1;Z<=z0+N;Z++)for(let X=x0-1;X<=x0+N;X++){const k=t3I(X,Z);if(k<0||!T3.wood[k]||T3.way[k]||T3.wat[k]||!LAYERS.dark(X,Z))continue;const D=t3Dist(X,Z),dr=fbm(X*.16+40,Z*.16+17),pine=D==='pine'||D==='rim',n=dr>.62?7:dr>.52?4:dr>.44?2:hash(X,Z+5)<.3?1:0;
    for(let q=0;q<n;q++){const wx=(X+hash(X*3+q,Z*7+1))*32|0,wy=(Z+hash(X*5+1,Z*3+q))*32|0;if(t3Rock(wx/32,wy/32)||t3InWet(wx/32,wy/32))continue;const h=hash(wx,wy+q);
      if(pine||D==='ash'){g.fillStyle=D==='ash'?(h<.5?'#4c4650':'#6b6470'):h<.4?'#6e4a2c':h<.75?'#55391f':'#8a6238';const x=wx-X0,y=wy-Y0;if(h<.5){g.fillRect(x,y,2,1);g.fillRect(x+2,y-1,2,1);}else{g.fillRect(x,y,2,1);g.fillRect(x+1,y+1,3,1);}continue;}
      g.drawImage(lf,(h<.12?(hash(wx,q)*2|0):2+(hash(wx,q)*3|0))*7,(hash(wy,q)*3|0)*6,7,6,wx-X0-3,wy-Y0-3,7,6);}}
  // leaves: thick under the oaks and blown against things
  if(lf)for(const [x,z,rx,rz,n,sd] of T3N.leaf){if(x+rx<x0||x-rx>x0+N||z+rz<z0||z-rz>z0+N)continue;for(let k=0;k<n;k++){const an=hash(k*3+sd,sd)*6.283,r=Math.pow(hash(sd,k*7+3),.62),wx=(x+Math.cos(an)*rx*r)*32|0,wy=(z+Math.sin(an)*rz*r)*32|0;if(wx<X0-8||wx>X0+S+8||wy<Y0-8||wy>Y0+S+8||t3Rock(wx/32,wy/32)||t3InWet(wx/32,wy/32))continue;
      g.drawImage(lf,(r<.6?(hash(k,sd+5)*3|0):2+(hash(k,sd+5)*3|0))*7,(hash(k+4,sd)*3|0)*6,7,6,wx-X0-3,wy-Y0-3,7,6);}}}
const T3EASE=[[0,0],[-1.6,-.7],[1.6,.7],[.7,-1.6],[-.7,1.6],[-3,1],[3,-1],[1,3],[-1,-3]];   // one district's hue runs into the next over a few paces
function t3Ground(g,x0,z0,N){const tg=texData('grass');if(!tg)return null;const TX=['forest','dirt','stone','walk','tar','gravel','water'],tl=TX.map(texData),NL=7,M=N+1;
  // each pace corner: its layers, its tint
  const corner=TX.map(()=>new Float32Array(M*M)),tn=new Float32Array(M*M*3),wt=new Uint8Array(M*M);let anyRoad=false,anyA=0;
  for(let j=0;j<M;j++)for(let i=0;i<M;i++){const x=x0+i,z=z0+j,o=j*M+i,w=t3Way(x,z);
    const k=t3I(x,z);if(LAYERS.dark(x,z))corner[0][o]=1;if(k<0)continue;
    // two kinds of way meet over trodden earth, so no grass shows between them
    const D1=w===1||w===2||w===6||w===10||w===11,town=x>107&&x<194&&z<32,un=T3.under[k],join=w>=3&&!D1&&(w===3||w===7||[1,-1,T3.w,-T3.w].some(q=>{const v=T3.way[k+q];return v===1||v===2||v===6;}));
    corner[1][o]=un?0:D1||join?(w===7||D1&&T3.way[k-1]>2&&T3.way[k+1]>2?1:t3C(1,k,1)):t3C(1,k,0);corner[2][o]=t3C(2,k,w===5||w===8);corner[4][o]=t3C(4,k,w===7);if(w===7)anyRoad=true;
    corner[3][o]=w===7?(town?1:0):w===4?t3C(3,k,1):town?t3C(3,k,0):0;corner[5][o]=w===7?(town?0:1):w===3||w===10||t3Dist(x,z)==='quarry'&&fbm(x*.21+4,z*.21)>.4?t3C(5,k,1):town?0:t3C(5,k,0);
    corner[6][o]=t3Wc(k);if(T3.wat[k]&&corner[6][o]||un)wt[o]=T3.wat[k];if(corner[6][o]>0)anyA=1;
    const ax=x+(fbm(x*.23+9,z*.23)-.5)*7,az=z+(fbm(x*.23,z*.23+5)-.5)*7,c=[0,0,0];for(const [a,b] of T3EASE){const q=T3TINT[t3Dist(ax+a,az+b)]||T3TINT.valley;c[0]+=q[0]/9;c[1]+=q[1]/9;c[2]+=q[2]/9;}const v=.97+fbm(x*.09+31,z*.09)*.06;tn[o*3]=c[0]*v;tn[o*3+1]=c[1]*v;tn[o*3+2]=c[2]*v;}
  // Route 9's middle line, only where its tar runs through this square
  const zw=new Float32Array(M*M);let zn=0;if(T3N.ok)for(let o=0;o<M*M;o++){zw[o]=T3N.at(x0+o%M,z0+((o/M)|0));if(zw[o]>zn)zn=zw[o];}
  const mid=[];if(anyRoad)for(const [kd,P,L] of T3.ways)if(kd==='road'){let s=0;for(let i=0;i+1<P.length;i++){const a=P[i],b=P[i+1],l=Math.hypot(b[0]-a[0],b[1]-a[1]);if(Math.max(a[0],b[0])>x0-3&&Math.min(a[0],b[0])<x0+N+3&&Math.max(a[1],b[1])>z0-3&&Math.min(a[1],b[1])<z0+N+3)mid.push([a[0],a[1],b[0],b[1],s,l]);s+=l;}}
  const NX=T3N.tx,bn=NX&&new Float32Array(M*M),worn=[];if(NX){for(let o=0;o<M*M;o++)bn[o]=.9+.2*t3Vn((x0+o%M)/3.4+7,(z0+((o/M)|0))/2.6+2);
    for(const [P,h] of T3N.worn)for(let i=0;i+1<P.length;i++){const a=P[i],b=P[i+1];if(Math.max(a[0],b[0])>x0-2&&Math.min(a[0],b[0])<x0+N+2&&Math.max(a[1],b[1])>z0-2&&Math.min(a[1],b[1])<z0+N+2)worn.push([a[0],a[1],b[0]-a[0],b[1]-a[1],(b[0]-a[0])**2+(b[1]-a[1])**2,h]);}}
  // the far bank of the water: how many pixels of water lie above this one in its column (counted from a little above this square)
  const run=anyA?new Int16Array(CH):null;if(run)for(let px=0;px<CH;px++){const wx=x0*32+px;for(let r=1;r<=18;r++){const wy=z0*32-r;if(t3Bi(wx/32,wy/32,t3Wc)+t3Wob(wx+31,wy)*.7>=.5)run[px]++;else break;}}
  let slP=-1,slR=-1,slC=null;const X00=x0*32,SL=zn?t3Slow(X00,z0*32,CH):null;const id=g.createImageData(CH,CH),D=id.data,wm=new Uint8Array(CH*CH);let anyW=0;
  for(let py=0;py<CH;py++){const j=py>>5,v=((py&31)+.5)/32,wy=z0*32+py,ty=((wy%TP)+TP)%TP;
    for(let px=0;px<CH;px++){const i=px>>5,u=((px&31)+.5)/32,wx=x0*32+px,tx=((wx%TP)+TP)%TP,q=j*M+i;let top=-1,edge=1,gx=0,gy=0,wf=0,bank=0;
      const w00=(1-u)*(1-v),w10=u*(1-v),w01=(1-u)*v,w11=u*v,ZW=zn?zw[q]*w00+zw[q+1]*w10+zw[q+M]*w01+zw[q+M+1]*w11:0;
      for(let li=0;li<NL;li++){const l=T3LAY[li],c=corner[l],a=c[q],b=c[q+1],e=c[q+M],d=c[q+M+1],s4=a+b+e+d;if(!s4)continue;if(s4===4){top=l;edge=1;continue;}
        const f=a*w00+b*w10+e*w01+d*w11+(l===3||l===4?0:l===6?t3Wob(wx,wy)*.7:t3Wob(wx+31,wy)*(l===5?.55:1));if(l===6)wf=f;if(f>=.5){top=l;edge=f-.5;gy=(e+d)-(a+b);gx=(b+d)-(a+e);}}
      if(edge<1){const nl=Math.hypot(gx,gy)||1;gy=nl<.4||Math.abs(gy)/nl<.4?0:gy;gx=nl<.4||Math.abs(gx)/nl<.4?0:gx;}   // (flat in the middle of a narrow path: no edge there)
      const o=(py*CH+px)*4,ti=(ty*TP+tx)*4,pv=NX&&top>1&&NX[top],T=pv||(top<0?tg:(tl[top]||tg)),tp=pv?(((wy%T3T)+T3T)%T3T*T3T+((wx%T3T)+T3T)%T3T)*4:ti;let r=T[tp],gg=T[tp+1],bb=T[tp+2],kr=tn[q*3]*w00+tn[q*3+3]*w10+tn[(q+M)*3]*w01+tn[(q+M)*3+3]*w11,kg=tn[q*3+1]*w00+tn[q*3+4]*w10+tn[(q+M)*3+1]*w01+tn[(q+M)*3+4]*w11,kb=tn[q*3+2]*w00+tn[q*3+5]*w10+tn[(q+M)*3+2]*w01+tn[(q+M)*3+5]*w11;
      if(top===6){kr=kg=kb=0;let ws=0;for(const [e,ww] of [[wt[q],w00],[wt[q+1],w10],[wt[q+M],w01],[wt[q+M+1],w11]]){if(!e||!ww)continue;const t=T3WET[e];kr+=t[0]*ww;kg+=t[1]*ww;kb+=t[2]*ww;ws+=ww;}if(ws){kr/=ws;kg/=ws;kb/=ws;}else kr=kg=kb=1;}
      else if(top>0){kr=1+(kr-1)*(top===5?.55:.22);kg=1+(kg-1)*(top===5?.55:.22);kb=1+(kb-1)*(top===5?.55:.22);}
      if(pv){kr=kg=kb=bn[q]*w00+bn[q+1]*w10+bn[q+M]*w01+bn[q+M+1]*w11;let c=null;
        if(top===2){for(const m of worn){const X=wx/32-m[0],Z=wy/32-m[1],t=Math.max(0,Math.min(1,(X*m[2]+Z*m[3])/(m[4]||1))),d=Math.hypot(X-m[2]*t,Z-m[3]*t);if(d<m[5]*1.4){const k=1.4-d/m[5]+(t3Vn(wx/24,wy/24+3)-.5)*.8+(t3Vn(wx/6,wy/6)-.5)*.3;if(k>.45){const e=k>.95?.6:k>.7?.46:.24;r+=(132-r)*e;gg+=(125-gg)*e;bb+=(116-bb)*e;break;}}}}
        if(edge<1){const E=edge*32;
          if(top===4){if(corner[3][q]+corner[3][q+1]+corner[3][q+M]+corner[3][q+M+1]>1.2){const jt=Math.abs(gy)>=Math.abs(gx)?(wx+(gy<0?11:0))%62<1:wy%62<1;c=gy>0?(E<3?T3KB[jt?3:0]:E<6?T3KB[jt?3:2]:E<8?T3KB[4]:null):E<6?T3KB[jt?2:1]:null;}else if(E<2)c=T3KB[4];}   // the kerb: a lit top, a face in shade, the gutter
          else if(ZW>.5){if(E<1+3.4*hash(wx>>1,(wy>>5)+77)&&hash(wx>>1,wy>>2)<.72)c=hash(wx,5)<.4?[100,107,56]:hash(wx,9)<.3?T3N.G2:T3N.G;else if(E<4.6&&gy>0&&top===2){r*=.84;gg*=.84;bb*=.86;}}
          else if(top===2&&E<2.2)c=GPAL.stone[1];
          else if(top===3&&E<1.6)c=GPAL.dirt[0];}
        if(c){r=c[0];gg=c[1];bb=c[2];kr=kg=kb=1;}}
      else if(top>=0&&(edge<1||top===6)){
        if(top===1||top===2||top===5){if(edge<.07){const c=top===1?GPAL.dirt[1]:GPAL.stone[1];r=c[0];gg=c[1];bb=c[2];if(hash(wx,wy)>.62&&gy<=0){r=tg[ti]*kr;gg=tg[ti+1]*kg;bb=tg[ti+2]*kb;}}
          else if(edge<.17&&gy>0){r*=.74;gg*=.74;bb*=.74;}else if(edge<.13&&gx>0){r*=.84;gg*=.84;bb*=.84;}else if(edge<.12&&gy<0){r*=1.1;gg*=1.1;bb*=1.08;}}
        else if(top===6&&run){   // the bank: on the far side you look at a cut of earth under a lip of turf, on the near side the turf hangs over the water
          const u=run[px],hb=(t3Vn(wx/26,wy>>7)*5|0)+8,E=edge+(hash(wx>>1,5)-.5)*.03;let c=null;
          if(u<hb){const t=u/hb;c=t<.14?[74,82,43]:t<.26?[56,41,30]:t<.52?(t3Vn(wx/6,wy/3+9)>.6?[107,79,53]:[93,68,46]):t<.8?(t3Vn(wx/5+3,wy/2)>.62?[85,61,43]:[73,53,39]):[50,38,33];bank=9;}
          else if(u<hb+2){c=[122,162,178];bank=9;}else if(E<.05){c=u%3?[62,68,39]:[74,82,43];bank=9;}else if(E<.1){c=hash(wx>>2,wy>>1)<.7?[104,148,166]:null;bank=9;}else if(u<hb+7){r*=.62;gg*=.66;bb*=.74;}
          if(c){r=c[0];gg=c[1];bb=c[2];kr=1+(tn[q*3]-1)*.4;kg=1+(tn[q*3+1]-1)*.4;kb=1+(tn[q*3+2]-1)*.4;}}
        else if(top===4){if(edge<.045&&corner[3][q]+corner[3][q+1]+corner[3][q+M]+corner[3][q+M+1]>1.2){const c=GPAL.curb[gy<0?0:1];r=c[0];gg=c[1];bb=c[2];}else if(edge<.085){const c=GPAL.gutter;r=c[0];gg=c[1];bb=c[2];}}
        else if(top===3){if(edge<.05){const c=GPAL.dirt[0];r=c[0];gg=c[1];bb=c[2];}else if(edge<.1&&gy>0){r*=.82;gg*=.82;bb*=.82;}}
        else if(top===0&&edge<.09){if(hash(wx,wy)<1-edge/.09){r=tg[ti];gg=tg[ti+1];bb=tg[ti+2];}else if(edge<.03){r*=.86;gg*=.86;bb*=.86;}}}
      if(top===4&&mid.length){const X=wx/32,Z=wy/32;for(const m of mid){const dx=m[2]-m[0],dz=m[3]-m[1],t=((X-m[0])*dx+(Z-m[1])*dz)/(m[5]*m[5]||1);if(t<0||t>1)continue;const off=Math.abs((X-m[0])*dz-(Z-m[1])*dx)/m[5];if(pv&&edge>.3&&off>.3&&off<1.8){const u=off+(t3Vn(wx/70,wy/40)-.5)*.3;if(Math.abs(u-.62)<.15||Math.abs(u-1.36)<.15){const e=t3Vn(wx/46+9,wy/7)>.55?.5:.26;r+=(98-r)*e;gg+=(94-gg)*e;bb+=(96-bb)*e;}}   // (the wheels' two paths, a shade lighter)
        if(off<.055&&(((m[4]+t*m[5])*32)%96)<50&&hash(wx>>1,wy>>1)>.14){const c=pv?[182,156,84]:GPAL.line,k=.78+hash(wx>>1,wy)*.22;r=c[0]*k;gg=c[1]*k;bb=c[2]*k;}break;}}
      if(ZW>.5&&top===5){const v=t3Vn(wx/21+8,wy/15)+(t3Vn(wx/5,wy/5+3)-.5)*.3,p=hash(wx>>1,wy>>1),h=hash((wx+1)>>1,(wy+(wx>>2&1))>>1);let c=v>.62?[148,139,122]:v<.34?[122,113,100]:[136,127,112];if(p>.955)c=[156,147,130];else if(h<.028)c=[108,100,88];
        if(edge<.04)c=[104,92,72];else if(edge<.1&&gy>0)c=[112,102,86];if(edge<.07*hash(wx>>1,9)+.02&&gy<=0&&hash(wx>>1,wy>>2)<.6)c=T3N.G;r=c[0];gg=c[1];bb=c[2];kr=1+(tn[q*3]-1)*.7;kg=1+(tn[q*3+1]-1)*.7;kb=1+(tn[q*3+2]-1)*.7;}
      if(ZW>0&&top<2){let c=T3N.G;const fw=top===1&&t3Way(x0+i,z0+j)===11;if(top===1){const e=edge;c=e<.09&&gy>0?(e<.035&&hash(wx>>1,wy>>1)<.34?[76,85,51]:[115,86,63]):e<.03&&gy<0?[210,182,144]:e<.028?[147,114,82]:e>.16&&t3Vn(wx/27+5,wy/19+2)+(t3Vn(wx/5,wy/5)-.5)*.08>(fw?.8:.66)?[192,160,124]:[178,144,106];
          if(gy<0&&e<.05+.09*hash(wx>>1,77)&&hash(wx>>1,wy>>5)<.5)c=hash(wx,5)<.5?[100,107,56]:T3N.G;}
        else{if(px>>1!==slP||py!==slR){slP=px>>1;slR=py;const bl=hash(wx>>1,wy>>4)*9;slC=SL.at(SL.A,wx,wy+bl)>.33?T3N.G1:SL.at(SL.D,wx,wy+bl*.8)>.09?T3N.G2:T3N.G;}c=slC;if(top===0){const u=t3Vn(wx/38+17,wy/26)+(t3Vn(wx/7,wy/5+61)-.5)*.34,e=Math.min(1,edge*3.2)*(u>.34?1:u>.24?.6:.25);const m=u>.68?[112,92,57]:u>.5?[102,87,53]:[93,86,51];c=[c[0]+(m[0]-c[0])*e,c[1]+(m[1]-c[1])*e,c[2]+(m[2]-c[2])*e];}}   // (under the trees the grass gives way to old leaves and bare earth)  (blades: each pair of columns ends a little higher or lower)
        const k=ZW>=1?1:ZW*ZW*(3-2*ZW);if(wf>.18&&top<2){const e=wf+(t3Vn(wx/9+4,wy/7)-.5)*.2;if(e>.3){const m=e>.44?[88,68,48]:e>.38?[106,84,58]:[121,103,63],t=e>.36?1:.55;c=[c[0]+(m[0]-c[0])*t,c[1]+(m[1]-c[1])*t,c[2]+(m[2]-c[2])*t];}}   // wet earth along the water
        const h=top===1?.5:1;r=(r*(1-k)+c[0]*k)*(1+(kr-1)*h);gg=(gg*(1-k)+c[1]*k)*(1+(kg-1)*h);bb=(bb*(1-k)+c[2]*k)*(1+(kb-1)*h);kr=kg=kb=1;}
      if(run)run[px]=top===6?run[px]+1:0;
      if(top===6&&!bank){wm[py*CH+px]=1;anyW=1;}
      D[o]=Math.min(255,r*kr);D[o+1]=Math.min(255,gg*kg);D[o+2]=Math.min(255,bb*kb);D[o+3]=255;}}
  if(zn)for(let k=0;k<2600;k++){const a=k*7+x0*131,b=k*3+z0*57,px=hash(a,b)*CH|0,py=hash(b+5,a+9)*CH|0,q=(py>>5)*M+(px>>5);if(zw[q]<1||corner[1][q]+corner[1][q+1]+corner[1][q+M]+corner[1][q+M+1]>.4||corner[6][q]+corner[6][q+1]+corner[6][q+M]+corner[6][q+M+1]>.2||corner[0][q]||corner[2][q]||corner[3][q]+corner[3][q+1]+corner[3][q+M]+corner[3][q+M+1]||corner[4][q]||corner[5][q])continue;const v=SL.at(SL.D,X00+px,z0*32+py)-SL.at(SL.A,X00+px,z0*32+py)*.6;if(hash(a+3,b+1)>Math.min(.8,Math.max(.05,Math.abs(v)*2.6-.1)))continue;
    const c=v>0?[138,140,69]:hash(b,a)<.6?[121,126,60]:[124,129,61],L=2+(hash(a+1,b)*4|0),dx=hash(a,b+7)-.5;for(let i=0;i<L&&py-i>=0;i++){const X=Math.max(0,Math.min(CH-1,Math.round(px+dx*i))),o=((py-i)*CH+X)*4;D[o]=c[0]*tn[q*3];D[o+1]=c[1]*tn[q*3+1];D[o+2]=c[2]*tn[q*3+2];}}
  t3Relief(D,x0,z0,N,wm);g.putImageData(id,0,0);if(!anyW)return null;
  const mc=document.createElement('canvas');mc.width=CH;mc.height=CH;const mg=mc.getContext('2d'),md=mg.createImageData(CH,CH);for(let i=0;i<CH*CH;i++)if(wm[i])md.data[i*4+3]=255;mg.putImageData(md,0,0);return mc;}
// ---------------------------------------------------------------- the drops: a rock face under each south edge, a grass lip on it, its shade at its foot; a
// dark lip and a shadow along the other sides. The Acre's is a low turf bank. Where a stair climbs a face its treads are cut into it;
// a lane or the road goes through on a ramp of its own ground.
const T3ROCK={quarry:[1.35,1.3,1.22],ash:[.72,.68,.74],birch:[1.1,1.05,.95],pine:[.82,.92,.98],fen:[.7,.82,.85],rot:[1.05,.78,.7],lowfield:[1.15,1,.8],dry:[1.2,1.02,.82],drowned:[.8,.88,1],town:[1.05,1,.95]};
let _t3Cliff=null;function t3Cliff(){if(_t3Cliff)return _t3Cliff;const m=SPR.cliff,im=m&&IMG[m.src];if(!im)return null;const c=document.createElement('canvas');c.width=64;c.height=60;const q=c.getContext('2d');q.drawImage(im,0,0,64,60,0,0,64,60);return _t3Cliff=q.getImageData(0,0,64,60).data;}
function t3Relief(D,x0,z0,N,wm){let lo=9,hi=-9;for(let z=z0-6;z<=z0+N+2;z++)for(let x=x0-1;x<=x0+N+1;x++){const l=t3Lev(x,z);if(l<lo)lo=l;if(l>hi)hi=l;}if(lo===hi)return;const C=t3Cliff();if(!C)return;
  const UP=6*32,H=CH+UP+34,MG=26,W=CH+MG*2,L=new Int8Array(W*H).fill(lo),M=N+3,Z0=z0-6,X0=x0;   // (26 px either side, so a side edge and its shadow are found at the square's own edge)
  // the level of every pixel, its edge wandering like the grass's
  const cn=(x,z)=>t3Lev(x,z);
  for(let j=Math.floor(0);j<H/32;j++)for(let i=-1;i<=N;i++){const x=X0+i,z=Z0+j,a=cn(x,z),b=cn(x+1,z),c=cn(x,z+1),d=cn(x+1,z+1),same=a===b&&a===c&&a===d;
    for(let v=0;v<32;v++){const py=j*32+v;if(py>=H)break;for(let u=0;u<32;u++){const px=i*32+u+MG;if(px<0||px>=W)continue;if(same){L[py*W+px]=a;continue;}
        const fu=(u+.5)/32,fv=(v+.5)/32,nz=(jnoise(x*32+u+411,z*32+v+77)-.5)*.3;let r=lo;const A=t3I(x,z),ha=A<0?.5:Math.min(.5,T3.ld[A]/32),hb=A<0?.5:Math.min(.5,T3.ld[A+1]/32),hc=A<0?.5:Math.min(.5,(T3.ld[A+T3.w]??16)/32),hd=A<0?.5:Math.min(.5,(T3.ld[A+T3.w+1]??16)/32);for(let k=lo+1;k<=hi;k++){const m=(a>=k?.5+ha:.5-ha)*(1-fu)*(1-fv)+(b>=k?.5+hb:.5-hb)*fu*(1-fv)+(c>=k?.5+hc:.5-hc)*(1-fu)*fv+(d>=k?.5+hd:.5-hd)*fu*fv+nz;if(m>=.5)r=k;}L[py*W+px]=r;}}}
  const P1=(px,py,r,g,b)=>{const o=(py*CH+px)*4;D[o]=r;D[o+1]=g;D[o+2]=b;},mul=(px,py,k)=>{const o=(py*CH+px)*4;D[o]*=k;D[o+1]*=k;D[o+2]*=k;};
  // a way that goes over the edge makes a ramp of it, one that runs along above it doesn't; and between two parts of one ramp no stub of a face is left standing
  const cnv=(x,z)=>t3At(T3.can,x,z-1,0)||t3At(T3.can,x,z,0)||t3At(T3.can,x,z+1.2,0),cross=(x,z)=>{for(let d=-3;d<=3;d++){let v=9;for(let e=-3;e<=3;e++){const k=t3I(x+d,z+e);if(k<0||!T3.can[k])continue;if(v===9)v=T3.lev[k];else if(v!==T3.lev[k])return 1;}}return 0;},
    ramp=(x,z)=>{let n=cnv(x,z)?3:0;for(let l=.25;l<1.6&&!n;l+=.25)if(cnv(x-l,z))n=1;if(n===1)for(let r=.25;r<1.6&&n<3;r+=.25)if(cnv(x+r,z))n=3;return n===3&&cross(x,z);};
  const wide=(X,y0)=>{let n=1,ya=y0,yb=y0;for(const d of [-1,1]){let y=y0;for(let q=1;q<=24;q++){const Q=X+d*q;if(Q<0||Q>=W)break;let f=0;for(let e=0;e<=9&&!f;e++)for(const t of e?[y+e,y-e]:[y])if(t>0&&t<H&&L[(t-1)*W+Q]>L[t*W+Q]){f=1;y=t;break;}if(!f)break;n++;ya=Math.min(ya,y);yb=Math.max(yb,y);}}return n>24&&yb-ya<n*2.7;},
    kept=(X,y)=>[-1,1].every(d=>{for(let q=1;q<=9;q++){const Q=X+d*q;if(Q<0||Q>=W)return true;for(let e=0;e<=4+3*q;e++)for(const t of e?[y+e,y-e]:[y])if(t>0&&t<H&&L[(t-1)*W+Q]>L[t*W+Q]&&wide(Q,t))return true;}return false;});   // (a few columns between two pieces of a face belong to it)
  const FM=new Uint8Array(CH*CH);   // where a face is drawn: the sides' shade keeps off it
  for(let px=0;px<CH;px++){const X=px+MG;let face=0,len=0,top=0,sft=0,way=0,stp=0,rk=null,fall=0;
    for(let py=1;py<H;py++){const a=L[(py-1)*W+X],b=L[py*W+X],sy=py-UP;
      if(b>a){face=0;const wx=x0+px/32,wz=z0+sy/32;if(!t3At(T3.can,wx,wz,0)){const sf=t3Soft(wx,wz),n=sf?5:12;for(let q=1;q<=n;q++){const y=sy-q;if(y>=0&&y<CH)mul(px,y,1-(sf?.08:.15)*(1-q/(n+1)));}   // (its shadow on the low ground behind it)
          for(let q=0;q<4;q++){const y=sy+q;if(y>=0&&y<CH)mul(px,y,q===3?1.02:1.06);}}}
      if(b<a){const wx=x0+px/32,wz=Z0+py/32;sft=t3Soft(wx,wz-.5)?1:0;
        // (the edge wanders about the middle between two rows of paces: look up the row above it and the row below, or the answer flips from one column to the next)
        const zu=wz-.5,zd=wz+.5,st8=(x,z)=>t3Way(x,z)===8,cn_=ramp(wx,wz);way=0;if(cn_){way=1;for(let u=0;u<=1.5&&way===1;u+=.5)if([zu-1,zu,zd,zd+1].some(z=>st8(wx-u,z)||st8(wx+u,z)))way=2;}   // (steps over the whole width of the ramp)
       
        if(sft&&way<2)way=0;len=Math.round((a-b)*(sft?.62:T3.FACE)*32);face=len;top=py;stp=0;rk=T3ROCK[t3Dist(wx,wz-1)]||[1,1,1];fall=t3At(T3.wat,wx,wz-1,0)&&t3At(T3.wat,wx,wz+len/32+.4,0)?1:0;
        if(way!==2&&!fall&&!wide(X,py)&&!kept(X,py))face=len=0;}   // (where the edge runs nearly straight down the picture there is no face to see, only its side)
      if(face>0){const k=py-top;face--;if(sy>=0&&sy<CH){FM[sy*CH+px]=1;const wx=x0*32+px,sc=((wx%64)+64)%64;
          if(fall){const u=hash(wx>>1,3),v=hash(wx>>1,(py-(u*40|0))>>3),q=k<3?1.5:k>len-9?1.25+hash(wx,py)*.4:.72+u*.34+(v>.7?.34:0);P1(px,sy,Math.min(255,104*q),Math.min(255,158*q),Math.min(255,196*q));wm[sy*CH+px]=0;}
          else if(way===2){const t=(((z0*32+sy)%7)+7)%7,c=t<4?[150,142,132]:t===4?[112,104,98]:[62,56,58],n=.9+hash(wx>>2,py>>1)*.16;P1(px,sy,c[0]*n,c[1]*n,c[2]*n);wm[sy*CH+px]=0;}
          else if(way===1){mul(px,sy,.8+.2*k/len);}
          else if(sft){const j=hash(wx>>1,7)*4;mul(px,sy,k<2+j*.6?1.09:.9-.16*Math.min(1,(k-j)/(len-3)));}
          else{let row=k<8?k:(face<52?60-1-face:8+((k-8)%36));row=Math.max(0,Math.min(59,row));const o=(row*64+sc)*4,lip=k<8;if(C[o+3]>40){const q=lip?[1,1,1]:rk;if(lip&&C[o+1]>C[o]+4&&T3N.ok&&T3N.at(wx/32,z0+sy/32)>.5){const l=(C[o]+C[o+1]*2+C[o+2])/4/104,g=T3N.G;P1(px,sy,Math.min(158,g[0]*l),Math.min(162,g[1]*l),Math.min(92,g[2]*l));wm[sy*CH+px]=0;continue;}P1(px,sy,Math.min(255,C[o]*q[0]),Math.min(255,C[o+1]*q[1]),Math.min(255,C[o+2]*q[2]));wm[sy*CH+px]=0;}}}
        if(face===0)stp=way===1||sft?3:9;}
      else if(stp>0){if(sy>=0&&sy<CH)mul(px,sy,1-.05*stp);stp--;}}}
  // the sides: a slope of turf half a pace wide. It lies in shade, deeper where it falls to the east, away from the light;
  // the high ground ends in a lit lip. Its width wanders, a clump at a time
  for(let py=0;py<CH;py++){const Y=(py+UP)*W,wy=z0*32+py;for(let px=0;px<CH;px++){const X=px+MG,h=L[Y+X];if(FM[py*CH+px])continue;const wx=x0*32+px,w=Math.min(24,15+t3Vn(wx/90+7,wy/21)*8+(t3Vn(wx/5,wy/4)-.5)*7);let e=0,o=0;for(let q=1;q<=w+2&&!e&&!o;q++){if(q<=w&&L[Y+X-q]>h)e=q;else if(L[Y+X+q]>h)o=q;}let lip=0;
      if(!e&&!o)for(let q=1;q<=3;q++)if(L[Y+X-q]<h||L[Y+X+q]<h){lip=q;break;}if(!e&&!o&&!lip)continue;const X_=x0+px/32,Z_=z0+py/32;if(t3At(T3.can,X_,Z_,0))continue;const soft=t3Soft(X_,Z_)?.85:1;
      let k=soft;for(const [d,m] of [[.35,.25],[.8,.5],[1.3,.75]])if(t3At(T3.can,X_,Z_+d,0)){k*=m;break;}if(e||o){const q=(e||o)+(hash(wx>>1,wy>>2)-.5)*3;mul(px,py,1-(q<w*.5?.27:q<w*.82?.17:.08)*(e?1.1:.85)*k);}else mul(px,py,lip===3?1.03:1.09);}}}
// ---------------------------------------------------------------- one square of ground, with what lies on it
let _t3Feet=null;
function t3Chunk(cx,cz){const k=cx+','+cz;let c=chunks.get(k);if(c){if(c.used!==FRAME_NO){c.used=FRAME_NO;chunks.delete(k);chunks.set(k,c);}return c;}
  c=document.createElement('canvas');c.width=CH;c.height=CH;const g=c.getContext('2d',{willReadFrequently:false});g.imageSmoothingEnabled=false;const N=CH/32,x0=cx*N,z0=cz*N;c.wm=t3Ground(g,x0,z0,N);
  const im=n=>SPR[n]&&IMG[SPR[n].src],lit=im('litter'),grit=im('dirt_grit'),dec=im('decor'),rock=(x,z)=>t3Lv(x,z)!==t3Lv(x,z-1.6)||t3Lv(x,z)!==t3Lv(x,z-3.4);
  if(lit){const cw=SPR.litter.fw,ch=SPR.litter.fh;for(let j=-2;j<N+2;j++)for(let i=-2;i<N+2;i++){const X=x0+i,Z=z0+j;if(!LAYERS.dark(X,Z)||T3N.ok&&T3N.at(X,Z)>.5||t3Way(X,Z)||t3Wet(X,Z)||t3Way(X+1,Z)||t3Way(X-1,Z))continue;const h=hash(X*13+5,Z*7+11),dr=fbm(X*.16+40,Z*.16+17),p=dr>.64?.62:dr>.55?.46:dr>.47?.3:.06;if(h>p||rock(X,Z))continue;
      const d=t3Dist(X,Z);if(d==='ash'||d==='fen')continue;const r=hash(X+31,Z+17),q=hash(X*3+1,Z*5+2),pk=(a,n)=>a+((q*n)|0)%n,leafy=d!=='pine'&&d!=='rim';
      const v=dr>.6&&leafy?(r<.45?pk(29,4):r<.8?pk(6,4):r<.9?pk(18,3):pk(23,3)):dr>.5&&leafy?(r<.4?pk(10,4):r<.65?pk(14,4):r<.85?pk(0,6):pk(18,3)):(r<.4?pk(26,3):r<.7?pk(23,3):r<.85?pk(18,3):pk(21,2));
      g.drawImage(lit,v*cw,0,cw,ch,i*32+4+((hash(X,Z+3)*24)|0)-(cw>>1),j*32+4+((hash(X+5,Z)*24)|0)-(ch>>1),cw,ch);}}
  if(grit){const gw=SPR.dirt_grit.fw,gh=SPR.dirt_grit.fh,nc=Math.round(grit.width/gw);for(let j=-1;j<N+1;j++)for(let i=-1;i<N+1;i++){const X=x0+i,Z=z0+j,w=t3Way(X,Z);if(w!==1&&w!==2&&w!==6||T3N.ok&&T3N.at(X,Z)>.5)continue;const h=hash(X*11+3,Z*13+7),nr=!t3Way(X+1,Z)||!t3Way(X-1,Z)||!t3Way(X,Z+1)||!t3Way(X,Z-1);if(h>(nr?.34:.07))continue;
      g.drawImage(grit,((hash(X+19,Z+23)*nc)|0)*gw,0,gw,gh,i*32+((hash(X,Z+31)*22)|0)-(gw>>1),j*32+((hash(X+37,Z)*22)|0)-(gh>>1),gw,gh);}}
  if(dec){for(let j=0;j<N;j++)for(let i=0;i<N;i++){const X=x0+i,Z=z0+j;if(T3N.ok&&T3N.at(X,Z)>.45||t3Way(X,Z)||t3Way(X+1,Z)||t3Way(X,Z+1)||t3Way(X+1,Z+1)||t3Wet(X,Z)||t3Wet(X+1,Z+1)||t3Wet(X+1,Z)||t3Wet(X,Z+1)||LAYERS.dark(X,Z)||rock(X,Z)||rock(X,Z+1))continue;
      const h=hash(X*7+3,Z*5+1),nr=t3Way(X-1,Z)||t3Way(X+2,Z)||t3Way(X,Z-1)||t3Way(X,Z+2)||LAYERS.dark(X,Z+2)||LAYERS.dark(X+2,Z),dn=t3Dist(X,Z);if(dn==='ash'&&h<.9||h<(nr?.62:dn==='town'?.86:.8))continue;
      const r=hash(X+2,Z+9),v=r<.45?(r*6.6|0)%3:r<.62?3+(r*10|0)%2:r<.82&&dn!=='fen'&&dn!=='rot'?5+(r*10|0)%2:7;g.drawImage(dec,v*16,0,16,16,i*32+((hash(X,Z+3)*16)|0),j*32+((hash(X+5,Z)*16)|0),16,16);}}
  if(T3N.ok)t3Strew(g,x0,z0,N);
  t3Rails(g,x0,z0,N);t3Decks(g,c,x0,z0,N);for(const f of T3.paint||[])try{f(g,x0,z0,N,c);}catch(e){}
  chunkKeep(k,c);return c;}
// the No. 9's line on the rim: sleepers square to it, two rails
function t3Rails(g,x0,z0,N){for(const [kd,P] of T3.ways){if(kd!=='rail')continue;for(let i=0;i+1<P.length;i++){const a=P[i],b=P[i+1];if(Math.max(a[0],b[0])<x0-2||Math.min(a[0],b[0])>x0+N+2||Math.max(a[1],b[1])<z0-2||Math.min(a[1],b[1])>z0+N+2)continue;const L=Math.hypot(b[0]-a[0],b[1]-a[1]),ux=(b[0]-a[0])/L,uz=(b[1]-a[1])/L;
      for(let s=0;s<L;s+=.42){const x=a[0]+ux*s,z=a[1]+uz*s;if(x<x0-2||x>x0+N+2||z<z0-2||z>z0+N+2)continue;const n=.8+hash(s*50|0,i)*.3;g.strokeStyle=`rgb(${74*n|0},${54*n|0},${40*n|0})`;g.lineWidth=5;g.beginPath();g.moveTo((x-uz*.85-x0)*32,(z+ux*.85-z0)*32);g.lineTo((x+uz*.85-x0)*32,(z-ux*.85-z0)*32);g.stroke();}
      for(const sd of [-1,1])for(const [w,col] of [[4,'#241e22'],[2,'#a8a6ac']]){g.strokeStyle=col;g.lineWidth=w;g.beginPath();g.moveTo((a[0]-uz*.5*sd-x0)*32,(a[1]+ux*.5*sd-z0)*32);g.lineTo((b[0]-uz*.5*sd-x0)*32,(b[1]+ux*.5*sd-z0)*32);g.stroke();}}}}
// planks where a way crosses water: across a stream a footbridge as wide as its lane, and the boardwalk's own boards
function t3Decks(g,c,x0,z0,N){let any=false;for(let j=-1;j<=N;j++)for(let i=-1;i<=N;i++){const k=t3I(x0+i,z0+j);if(k>=0&&(T3.under[k]||(T3.dry&&T3.dry[k])||T3.way[k]===T3W.board))any=true;}if(!any&&!T3.brs.some(({a,b})=>Math.max(a[0],b[0])>x0-3&&Math.min(a[0],b[0])<x0+N+3&&Math.max(a[1],b[1])>z0-3&&Math.min(a[1],b[1])<z0+N+3))return;
  const wg=c.wm&&c.wm.getContext('2d'),ends=[];
  for(const B_ of (T3.brs||[]).concat(T3.ways.filter(w=>w[0]==='bridge').map(w=>({a:w[1][0],b:w[1][w[1].length-1],hw:T3HW.bridge,big:1})))){const {a,b,hw,big}=B_;if(Math.max(a[0],b[0])<x0-3||Math.min(a[0],b[0])>x0+N+3||Math.max(a[1],b[1])<z0-3||Math.min(a[1],b[1])>z0+N+3)continue;const L=Math.hypot(b[0]-a[0],b[1]-a[1]),ux=(b[0]-a[0])/L,uz=(b[1]-a[1])/L,n=Math.round(L*4),at=(s,q)=>[(a[0]+ux*s-uz*q-x0)*32,(a[1]+uz*s+ux*q-z0)*32],ln=(o,w,col,p,q)=>{o.strokeStyle=col;o.lineWidth=w;o.beginPath();o.moveTo(p[0],p[1]);o.lineTo(q[0],q[1]);o.stroke();};
    const runs=[];if(big&&T3.gone){let s0=0;for(let i=0;i<=n;i++){const s=i*L/n,out=i<n&&T3.gone(a[0]+ux*(s+.1),a[1]+uz*(s+.1));if(out){if(s0>=0&&s>s0)runs.push([s0,s]);s0=-1;}else if(s0<0)s0=s;}if(s0>=0)runs.push([s0,L]);}else runs.push([0,L]);   // (what stands of it)
    for(const [p,q] of runs)ln(g,hw*64+10,'rgba(14,18,30,.42)',[at(p,0)[0]+3,at(p,0)[1]+7],[at(q,0)[0]+3,at(q,0)[1]+7]);   // (its shadow on the water)
    for(let i=0;i<n;i++){const s=(i+.5)*L/n,h=hash(i+3,(a[0]*7|0)+11),k=(.8+h*.26)*(i%7===4?.84:1),w=L/n*32,e=(hash(i,5)-.5)*.1,R=runs.find(r=>s>r[0]&&s<r[1]);if(!R)continue;
      let q0=-hw-e,q1=hw+e,t=0;if(big&&runs.length>1){const m=R[0]===0?R[1]-s:s-R[0];if(m<.85){const c=hash(i,21)*hw*1.3;if(hash(i,33)<.5)q0+=c;else q1-=c;t=(hash(i,9)-.5)*.26;}}   // (at the break the planks are snapped, and hang askew)
      const P=at(s-t,q0),Q=at(s+t,q1);ln(g,w+1,'#2b1e18',P,Q);ln(g,w-1.4,`rgb(${116*k|0},${84*k|0},${56*k|0})`,P,Q);ln(g,1,`rgba(214,176,124,${.12+h*.16})`,at(s-t-w/96,q0),at(s+t-w/96,q1));}
    for(const [p,q] of runs)for(const sd of [-1,1]){const p1=p>0?p+.2:.1,q1=q<L?q-.2:L-.1;ln(g,5,'#2b1e18',at(p1,sd*hw),at(q1,sd*hw));ln(g,3,'#8a6442',at(p1,sd*hw),at(q1,sd*hw));}
    if(wg){wg.globalCompositeOperation='destination-out';for(const [p,q] of runs)ln(wg,hw*64+4,'#000',at(p,0),at(q,0));wg.globalCompositeOperation='source-over';}ends.push([a[0],a[1],ux,uz,hw],[b[0],b[1],ux,uz,hw]);}
  for(const [kd,P] of T3.ways){if(kd!=='board')continue;const hw=T3HW[kd]+.12;for(let i=0;i+1<P.length;i++){const a=P[i],b=P[i+1];{if(i===0)ends.push([a[0],a[1],(b[0]-a[0])/(Math.hypot(b[0]-a[0],b[1]-a[1])||1),(b[1]-a[1])/(Math.hypot(b[0]-a[0],b[1]-a[1])||1),hw]);if(i===P.length-2)ends.push([b[0],b[1],(b[0]-a[0])/(Math.hypot(b[0]-a[0],b[1]-a[1])||1),(b[1]-a[1])/(Math.hypot(b[0]-a[0],b[1]-a[1])||1),hw]);}if(Math.max(a[0],b[0])<x0-3||Math.min(a[0],b[0])>x0+N+3||Math.max(a[1],b[1])<z0-3||Math.min(a[1],b[1])>z0+N+3)continue;const L=Math.hypot(b[0]-a[0],b[1]-a[1]),ux=(b[0]-a[0])/L,uz=(b[1]-a[1])/L;
      for(let s=0;s<L;s+=.25){const x=a[0]+ux*s,z=a[1]+uz*s;const n=.78+hash((s*4)|0,i+7)*.3,dk=((s*4)|0)%9===4?.8:1;
        const q=(w,col,o)=>{o.strokeStyle=col;o.lineWidth=w;o.beginPath();o.moveTo((x-uz*hw-x0)*32,(z+ux*hw-z0)*32);o.lineTo((x+uz*hw-x0)*32,(z-ux*hw-z0)*32);o.stroke();};
        q(9,`rgb(${44},${30},${22})`,g);q(6.5,`rgb(${112*n*dk|0},${80*n*dk|0},${52*n*dk|0})`,g);if(wg){wg.globalCompositeOperation='destination-out';q(10,'#000',wg);wg.globalCompositeOperation='source-over';}}}}
  for(const e of ends)if(e[0]>x0-3&&e[0]<x0+N+3&&e[1]>z0-3&&e[1]<z0+N+3)t3Sill(g,e[0],e[1],e[2],e[3],e[4],x0,z0);}
// a footbridge (or a boardwalk's end): the sill it rests on, two short posts, and the beams along its sides
function t3Sill(g,x,z,ux,uz,hw,x0,z0){const X=(x-x0)*32,Y=(z-z0)*32,L=(w,col,o,e)=>{g.strokeStyle=col;g.lineWidth=w;g.beginPath();g.moveTo(X+ux*o-(-uz)*0+(-uz)*(hw*32+e),Y+uz*o+ux*(hw*32+e));g.lineTo(X+ux*o-(-uz)*(hw*32+e),Y+uz*o-ux*(hw*32+e));g.stroke();};
  L(12,'#2a1d17',0,3);L(9,'#6d4c33',0,2);L(3,'#8f6845',-2,2);for(const sd of [-1,1]){const px=Math.round(X-uz*sd*(hw*32+2)),py=Math.round(Y+ux*sd*(hw*32+2));g.fillStyle='rgba(20,16,22,.3)';g.fillRect(px-2,py+1,9,4);g.fillStyle='#2a1d17';g.fillRect(px-4,py-14,8,18);g.fillStyle='#7d5838';g.fillRect(px-3,py-13,6,16);g.fillStyle='#a57c50';g.fillRect(px-3,py-13,2,16);g.fillStyle='#b98f60';g.fillRect(px-3,py-13,6,2);}}
function t3Redo(){chunks.clear();}
// ---------------------------------------------------------------- the switch: the game asks the new ground from here on
if(T3.on){t3Build();
  LAYERS.water=(x,z)=>t3Wet(x,z)>0;LAYERS.tar=(x,z)=>t3Way(x,z)===7;LAYERS.walk=(x,z)=>t3Way(x,z)===4;LAYERS.gravel=(x,z)=>t3Way(x,z)===3;LAYERS.stone=(x,z)=>{const w=t3Way(x,z);return w===4||w===5||w===7||w===8;};
  LAYERS.dirt=(x,z)=>{const w=t3Way(x,z);return w===1||w===2||w===3||w===6||w===10||w===11;};
  LAYERS.dark=(x,z)=>{const k=t3I(x,z);if(k<0)return true;const w=T3.wood[k];if(!w)return false;const d=T3.plan.WD[w-1][2];return d>=.5&&fbm(x*.17+70,z*.17)>(d>.8?.3:.42);};
  terr=function(x,z){if(t3Wet(x,z))return 'water';if(LAYERS.stone(x,z))return 'stone';if(LAYERS.dirt(x,z))return 'dirt';return 'grass';};
  B.x0=-282;B.x1=318;B.z0=-309;B.z1=330;
  const _ch=chunk;chunk=function(cx,cz){if(S.room||cx*(CH/32)>=600)return t3Black();return t3Chunk(cx,cz);};T3.oldChunk=_ch;
  // what stops you: today's circles, boxes and lines, then the ground itself (t3Stop); the old valley's ponds and creeks no longer do.
  // Pushed off the water or a face, you are put back on the nearest open ground, toward where you came from when that is as near
  collide=function(p,r){const A=cgNear(p.x,p.z,r+1.2);
    for(const c of A.c){const dx=p.x-c.x,dz=p.z-c.z,d=Math.hypot(dx,dz),m=c.r+r;if(d<m&&d>1e-5){p.x=c.x+dx/d*m;p.z=c.z+dz/d*m;}}
    for(const q of A.r){const cx=clamp(p.x,q.x0,q.x1),cz=clamp(p.z,q.z0,q.z1),dx=p.x-cx,dz=p.z-cz,d=Math.hypot(dx,dz);if(d<r){if(d>1e-5){p.x=cx+dx/d*r;p.z=cz+dz/d*r;}else{const l=p.x-q.x0,rr=q.x1-p.x,t=p.z-q.z0,bb=q.z1-p.z,mn=Math.min(l,rr,t,bb);if(mn===l)p.x=q.x0-r;else if(mn===rr)p.x=q.x1+r;else if(mn===t)p.z=q.z0-r;else p.z=q.z1+r;}}}
    for(const s of A.s){const dx=s.x2-s.x1,dz=s.z2-s.z1,L=dx*dx+dz*dz||1,t=clamp(((p.x-s.x1)*dx+(p.z-s.z1)*dz)/L,0,1),cx=s.x1+dx*t,cz=s.z1+dz*t,ex=p.x-cx,ez=p.z-cz,d=Math.hypot(ex,ez),m=s.r+r;if(d<m&&d>1e-5){p.x=cx+ex/d*m;p.z=cz+ez/d*m;}}
    if(p.x>=600)return;p.x=clamp(p.x,-281,317);p.z=clamp(p.z,-308,329);
    if(!t3Stop(p.x,p.z)){p._t3x=p.x;p._t3z=p.z;return;}
    const lx=p._t3x,lz=p._t3z;if(lx!==undefined&&Math.hypot(lx-p.x,lz-p.z)<.7){if(!t3Stop(p.x,lz)){p.z=lz;return;}if(!t3Stop(lx,p.z)){p.x=lx;return;}p.x=lx;p.z=lz;return;}
    for(let rr=.25;rr<7;rr+=.25)for(let a=0;a<16;a++){const x=p.x+Math.cos(a/8*Math.PI)*rr,z=p.z+Math.sin(a/8*Math.PI)*rr;if(!t3Stop(x,z)){p.x=x;p.z=z;p._t3x=x;p._t3z=z;return;}}};
  if(typeof SH!=='undefined'){const _co=collide;SH.base&&(SH.base.collide=_co);   // (sh1.js lets her stand closer to the one trunk she is cutting: the same rule over the new ground)
    collide=function(p,r){const X=SH.relax;if(p!==P||!X)return _co.apply(this,arguments);const c=X.c,d=Math.hypot(p.x-c.x,p.z-c.z);if(!X.done&&P.walkTo!==X.w)X.done=true;if(X.o.hide||X.done&&d>=X.r0+r-1e-6){SH.relax=null;return _co.apply(this,arguments);}
      const was=c.r;c.r=Math.min(X.r0,Math.max(0,X.d-r-1e-4));try{return _co.apply(this,arguments);}finally{c.r=was;}};}
  v3Part('terrain');}
