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
    ['rail','30,120 80,60 160,40 230,30 300,20 380,22 450,30 520,40 575,80 586,160 584,260 586,360 588,460 582,560 540,618 460,626 380,622 300,628 210,624 120,620 50,590 16,500 12,420 14,330 12,240 16,170 30,120'],['rail','584.4,520 585.6,541 589,561 600,580'],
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
  T3.ways=D.RD.map(([k,P],i)=>[k,k==='rail'?t3Bend(t3G(P),9):i===2?t3G(P):k==='road'?t3Wander(t3G(P.slice(0,11)),1.4,i*3.7).concat(t3G(P.slice(11))):t3Over(t3Wander(t3G(P),1.5,i*3.7),k)]);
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
  fen:[.74,.86,1.2],drowned:[.86,.97,1.06],dry:[1.2,1.07,.86],orchard:[1.08,1.03,.9],rot:[1.02,.84,.88],lowfield:[1.2,1.09,.88],rim:[.82,.9,1]};
const T3WET={1:[1,1,1],2:[.62,.6,1.02],3:[.42,.46,.5]};
const t3Black=()=>{if(!T3.blk){const c=document.createElement('canvas');c.width=CH;c.height=CH;const g=c.getContext('2d');g.fillStyle='#0a090c';g.fillRect(0,0,CH,CH);T3.blk=c;}return T3.blk;};
const t3Lum=(r,g,b)=>r*.3+g*.59+b*.11;
const T3LAY=[0,1,2,5,3,4,6];   // the order the kinds of ground lie in: the shoulder's gravel under the pavement and the tar
// ---- the farm's own ground (the yard's new art: one flat tone of grass, one of trodden earth, and all the life strewn over it by where it lies,
// always the same for the same spot). T3N.at(x,z): how much of it there is here, 0 (today's ground) to 1
const T3N={at:null,ok:false,G:[117,135,64],G1:[100,122,70],G2:[133,148,71],lines:[],leaf:[]};
// the town's paving (tiles of T3T px that repeat without a seam: tools/v3/tiles3.py): setts, slabs and tar by layer. T3N.worn: where a century of feet has
// smoothed the square, [points, half width] in paces
const T3T=384,T3KB=[[176,169,155],[157,150,139],[103,97,96],[77,72,73],[47,45,53]];T3N.tx=null;T3N.worn=[];
function t3Pave(){const o={};for(const [i,n] of [[2,'setts'],[3,'walk'],[4,'tar']]){const im=SPR['v3_tex_'+n]&&IMG[SPR['v3_tex_'+n].src];if(!im)return;const c=document.createElement('canvas');c.width=c.height=T3T;const q=c.getContext('2d');q.drawImage(im,0,0);o[i]=q.getImageData(0,0,T3T,T3T).data;}T3N.tx=o;}
const t3Vn=(x,y)=>{const a=Math.floor(x),b=Math.floor(y),u=x-a,v=y-b,p=u*u*(3-2*u),q=v*v*(3-2*v);return (hash(a,b)*(1-p)+hash(a+1,b)*p)*(1-q)+(hash(a,b+1)*(1-p)+hash(a+1,b+1)*p)*q;};
const t3Hard=(x,z)=>{const w=t3Way(x,z);return w===7||w===4||w===5||w===8;};
const t3Bare=w=>w===1||w===2||w===6||w===10||w===11;
const t3Wob=(wx,wy)=>(t3Vn(wx/15+31,wy/15)-.5)*.42+(t3Vn(wx/4,wy/4+9)-.5)*.06;
const t3Dirt=(wx,wy)=>{const s=t3Bi(wx/32,wy/32,t3Any);return s>.999?1:s<.001?0:s+t3Wob(wx+31,wy);};
// ---- the ground, drawn (tools/v3/ground3.py): two big pictures that repeat without a seam, g_grass and g_dirt, four close tones each in large quiet
// shapes, and one sheet of drawn clusters, g_bits, laid over them where a fixed seed says: always the same on the same spot. T3G.S: where a kind of cluster
// lies on the sheet [y, cell width, height, its foot x, y, how many, how many a row]; T3G.K: what a colour of the sheet stands for: 0 grass (takes the
// district's hue), 1 shade on what lies there, 2 earth, 3 its own colour. Code 1 is the ground's own tone at that spot, so a blade grows out of the turf unseen
const T3G={S:{tuft:[0,56,36,28,20,24,10],fan:[108,34,26,17,21,10,16],sprig:[134,22,18,11,16,18,25],blades:[152,30,16,15,9,24,18],weed:[184,12,12,6,10,8,46],comma:[196,8,6,4,3,20,70],hang:[202,24,15,12,3,28,23],stand:[232,24,15,12,11,28,23],west:[262,13,24,3,12,24,43],east:[286,13,24,9,12,24,43],leaf:[310,7,6,3,3,9,80],leaves:[316,30,20,15,10,8,18],stones:[336,22,13,11,7,12,25],spill:[349,26,14,13,1,14,21],earth:[363,30,16,15,8,18,18],litter:[379,36,20,18,10,12,15],moss:[399,30,18,15,9,8,18],twig:[417,30,16,15,9,9,18],needle:[433,30,16,15,8,9,18],shroom:[449,10,8,4,7,4,56]},
  K:[null,[0,117,135,64],[0,89,114,67],[0,68,94,62],[0,138,151,76],[0,170,156,90],[1,.8,.8,.84],[2,160,126,92],[2,139,106,78],[2,190,157,119],[3,142,82,50],[3,166,104,56],[3,182,142,76],[3,108,74,50],[3,156,150,140],[3,124,117,112],[3,88,81,82],[3,196,188,160],[4,178,144,106],[3,158,142,172],[0,112,126,70],[0,98,108,54],[0,76,88,48],[0,80,72,50],[0,124,102,64],[0,84,60,44],[0,142,112,76],[0,124,78,48],[2,164,154,135],[2,110,101,89]],
  SH:[[117,135,64],[89,114,67],[68,94,62],[138,151,76],[170,156,90],[0,0,0],[160,126,92],[139,106,78],[190,157,119],[142,82,50],[166,104,56],[182,142,76],[108,74,50],[156,150,140],[124,117,112],[88,81,82],[196,188,160],[178,144,106],[158,142,172],[112,126,70],[98,108,54],[76,88,48],[80,72,50],[124,102,64],[84,60,44],[142,112,76],[124,78,48],[164,154,135],[110,101,89]],
  GR:[[117,135,64],[100,122,70],[133,148,71],[88,111,72]],DI:[[178,144,106],[167,134,98],[189,156,118],[155,122,89]],WO:[[98,88,56],[84,77,52],[112,94,60],[88,97,54]],WS:[97,117,69],
  BK:[[70,52,44],[96,70,51],[121,90,62],[145,112,79],[62,56,58],[92,87,84],[124,117,109],[156,149,136],[84,58,44],[138,104,72]],GT:[[134,125,110],[125,116,102],[142,133,117],[161,151,133],[144,135,121],[108,100,89]],gn:768,dn:512,gr:null,di:null,bt:null,bw:0,lf:null,gt:null,wo:null,bk:null};
// the pictures read once, as numbers: the nearest of the known colours, so a browser that shifts a colour by one doesn't matter
function t3GArt(){if(T3G.bt)return true;const rd=(n,P,o)=>{const im=IMG['spr/v3/'+n+'.png'];if(!im||!im.width)return null;const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const q=c.getContext('2d',{willReadFrequently:true});q.drawImage(im,0,0);const a=q.getImageData(0,0,c.width,c.height).data,O=new Uint8Array(c.width*c.height),M=new Map();
    for(let i=0;i<O.length;i++){const k=i*4;if(a[k+3]<128)continue;if(!P){O[i]=a[k];continue;}const v=a[k]<<16|a[k+1]<<8|a[k+2];let b=M.get(v);if(b===undefined){let e=1e9;P.forEach((p,j)=>{const d=Math.abs(p[0]-a[k])+Math.abs(p[1]-a[k+1])+Math.abs(p[2]-a[k+2]);if(d<e){e=d;b=j;}});M.set(v,b);}O[i]=b+o;}return [O,c.width];};
  const a=rd('g_grass',T3G.GR,0),b=rd('g_dirt',T3G.DI,0),c=rd('g_bits',T3G.SH,1),d=rd('g_leaf',null),e=rd('g_grit',T3G.GT,0),f=rd('g_wood',T3G.WO,0),h=rd('g_bank',T3G.BK,0);if(!a||!b||!c||!d||!e||!f||!h)return false;T3G.lf=d[0];T3G.gt=e[0];T3G.wo=f[0];T3G.bk=h[0];T3G.gr=a[0];T3G.gn=a[1];T3G.di=b[0];T3G.dn=b[1];T3G.bt=c[0];T3G.bw=c[1];return true;}
const t3Md=(a,n)=>((a%n)+n)%n;
// how the edge of trodden earth wanders: long bays, and scallops of a few pixels on them (the noise is turned, so no bay stands square to the picture)
const t3Bay=(wx,wy)=>(t3Vn((wx*.83+wy*.56)/34+31,(wy*.83-wx*.56)/34)-.5)*.46+(t3Vn((wx*.6-wy*.8)/13+5,(wy*.6+wx*.8)/13+9)-.5)*.28+(t3Cr(wx,wy)-.5)*.07;
// where the grass stands thicker: slow, turned, never a box
const t3Thick=(wx,wy)=>t3Vn((wx*.8+wy*.6)/150+3,(wy*.8-wx*.6)/110+8)*.7+t3Vn((wx*.5-wy*.87)/52,(wy*.5+wx*.87)/52+40)*.3;
// under the trees: old leaves in drifts, and in the pines needles; and the leaves the oaks have let fall
function t3Strew(g,x0,z0,N){const im=n=>SPR['v3_'+n]&&IMG[SPR['v3_'+n].src],lf=im('leaves'),X0=x0*32,Y0=z0*32,S=N*32;if(!lf)return;
  for(let Z=z0-1;Z<=z0+N;Z++)for(let X=x0-1;X<=x0+N;X++){const k=t3I(X,Z);if(k<0||!T3.wood[k]||T3.way[k]||T3.wat[k]||!LAYERS.dark(X,Z))continue;const D=t3Dist(X,Z),dr=fbm(X*.16+40,Z*.16+17),pine=D==='pine'||D==='rim',n=pine||D==='ash'?0:dr>.62?4:dr>.52?2:hash(X,Z+5)<.4?1:0;
    for(let q=0;q<n;q++){const wx=(X+hash(X*3+q,Z*7+1))*32|0,wy=(Z+hash(X*5+1,Z*3+q))*32|0;if(t3Rock(wx/32,wy/32)||t3InWet(wx/32,wy/32))continue;const h=hash(wx,wy+q);
      g.drawImage(lf,(h<.12?(hash(wx,q)*2|0):2+(hash(wx,q)*3|0))*7,(hash(wy,q)*3|0)*6,7,6,wx-X0-3,wy-Y0-3,7,6);}}}
// one district's hue runs into the next over a dozen paces: the mean of what lies round about, kept for every fourth pace and eased between
const T3HU=new Map();function t3Node(a,b){const k=a*4096+b;let c=T3HU.get(k);if(c)return c;c=[0,0,0];let n=0;for(let j=-3;j<=3;j++)for(let i=-3;i<=3;i++){const w=1/(1+(i*i+j*j)*.16),q=T3TINT[t3Dist(a*4+i*2.3+(hash(a+i,b*7+j)-.5)*2,b*4+j*2.3+(hash(a*5+i,b+j)-.5)*2)]||T3TINT.valley;c[0]+=q[0]*w;c[1]+=q[1]*w;c[2]+=q[2]*w;n+=w;}c=[c[0]/n,c[1]/n,c[2]/n];T3HU.set(k,c);return c;}
function t3Hue(x,z){const X=x/4,Y=z/4,a=Math.floor(X),b=Math.floor(Y),u=X-a,v=Y-b,p=t3Node(a,b),q=t3Node(a+1,b),r=t3Node(a,b+1),s=t3Node(a+1,b+1),m=k=>(p[k]*(1-u)+q[k]*u)*(1-v)+(r[k]*(1-u)+s[k]*u)*v;return [m(0),m(1),m(2)];}
// the drawn dashes a shape fades out in (g_leaf): every dash has one number, 0 to 1
const t3Lf=(wx,wy)=>T3G.lf[(wy&255)<<8|wx&255]/256,t3Cr=(wx,wy)=>T3G.lf[65536+((wy&255)<<8|wx&255)]/256;   // (and the crumbs bare earth ends in)
// the turf's own tone at a pixel into T (red, green, blue): the big picture; under the trees (top 0) old leaves and mould, with moss and drifts as slow noises
// have them, each ending in drawn dashes; close to the wood (edge below 0: how far) the grass lies in a step of shade
function t3Turf(T,wx,wy,top,edge){let c;if(top===0)c=T3G.WO[T3G.wo[(wy&511)<<9|wx&511]];else if(edge<0&&edge>-.3&&t3Lf(wx+90,wy+31)<1+edge*3.6)c=T3G.WS;else{const gn=T3G.gn;c=T3G.GR[T3G.gr[t3Md(wy,gn)*gn+t3Md(wx,gn)]];}T[0]=c[0];T[1]=c[1];T[2]=c[2];}
// trodden earth: the picture's tones, and damp in crumbs along its edges (E: how many pixels off the edge)
function t3Soil(wx,wy,E){const dn=T3G.dn,k=T3G.di[t3Md(wy,dn)*dn+t3Md(wx,dn)];return T3G.DI[k!==3&&E<11&&t3Cr(wx+77,wy+19)*13>E+2.5?1:k===2&&E<9?0:k];}
// gravel, a road's shoulder (g_grit); its far rim lies in the turf's shade
function t3Grit(wx,wy,edge,gy){const E=edge*32;if(gy>0&&E<2.6)return E<1.1?T3G.GT[5]:[118,110,97];return T3G.GT[T3G.gt[(wy&255)<<8|wx&255]];}
function t3Ground(g,x0,z0,N){if(!t3GArt())return null;const tl=[null,null,texData('stone'),texData('walk'),texData('tar'),null,texData('water')],NL=7,M=N+3,MG=32,Z=CH+MG*2,X00=x0*32,Y00=z0*32,GR=T3G.gr,DI=T3G.di,gn=T3G.gn,dn=T3G.dn;
  // each pace corner, one pace more on every side: its layers, its tint
  const corner=Array.from({length:NL},()=>new Float32Array(M*M)),tn=new Float32Array(M*M*3),wt=new Uint8Array(M*M),dw=new Uint8Array(M*M);let anyRoad=false,anyA=0,anyD=0,anyG=0,anyF=0;
  const raw=(x,z)=>{const k=t3I(x,z);if(k<0)return 0;const w=T3.way[k],D1=w===1||w===2||w===6||w===10||w===11,un=T3.under[k],join=w>=3&&!D1&&(w===3||w===7||[1,-1,T3.w,-T3.w].some(q=>{const v=T3.way[k+q];return v===1||v===2||v===6;}));return un?0:D1||join?(w===7||D1&&T3.way[k-1]>2&&T3.way[k+1]>2?1:t3C(1,k,1)):t3C(1,k,0);},
    RW=new Float32Array((M+2)*(M+2));for(let j=0;j<M+2;j++)for(let i=0;i<M+2;i++)RW[j*(M+2)+i]=raw(x0+i-2,z0+j-2);
  const DW=new Uint8Array((M+2)*(M+2));for(let j=0;j<M+2;j++)for(let i=0;i<M+2;i++)DW[j*(M+2)+i]=LAYERS.dark(x0+i-2,z0+j-2)?1:0;
  const wood=(i,j)=>{const o=(j+1)*(M+2)+i+1,m=M+2,c=DW[o],s=c*.28+(DW[o-1]+DW[o+1]+DW[o-m]+DW[o+m])*.12+(DW[o-m-1]+DW[o-m+1]+DW[o+m-1]+DW[o+m+1])*.06;return s>.99?1:s;};
  const soft=(i,j)=>{const o=(j+1)*(M+2)+i+1,m=M+2,c=RW[o],n=RW[o-1]+RW[o+1]+RW[o-m]+RW[o+m],d=RW[o-m-1]+RW[o-m+1]+RW[o+m-1]+RW[o+m+1];if(c===1&&n===4||c===0&&n===0)return c;const v=c*.36+n*.12+d*.04;return c>.8?Math.max(v,.9):c>=.5?Math.max(v,.53):Math.min(v,.47);};
  for(let j=0;j<M;j++)for(let i=0;i<M;i++){const x=x0+i-1,z=z0+j-1,o=j*M+i,w=t3Way(x,z);
    const k=t3I(x,z);{const v=wood(i,j);if(v>0){corner[0][o]=v;anyF=1;}}if(k<0)continue;
    // (two kinds of way meet over trodden earth, so no grass shows between them: raw above)
    const D1=w===1||w===2||w===6||w===10||w===11,town=x>107&&x<194&&z<32,un=T3.under[k];
    dw[o]=D1?1:0;corner[1][o]=soft(i,j);corner[2][o]=t3C(2,k,w===5||w===8);corner[4][o]=t3C(4,k,w===7);if(w===7)anyRoad=true;
    corner[3][o]=w===7?(town?1:0):w===4?t3C(3,k,1):town?t3C(3,k,0):0;corner[5][o]=w===7?(town?0:1):w===3||w===10||t3Dist(x,z)==='quarry'&&fbm(x*.21+4,z*.21)>.4?t3C(5,k,1):town?0:t3C(5,k,0);
    corner[6][o]=t3Wc(k);if(T3.wat[k]&&corner[6][o]||un)wt[o]=T3.wat[k];if(corner[6][o]>0)anyA=1;if(corner[1][o]>0)anyD=1;if(corner[5][o]>0)anyG=1;
    const c=t3Hue(x,z),v=.97+fbm(x*.09+31,z*.09)*.06;tn[o*3]=c[0]*v;tn[o*3+1]=c[1]*v;tn[o*3+2]=c[2]*v;}
  // which kind of ground lies on top at every pixel, 32 px beyond the square too (what hangs over an edge there reaches in), and how far its edge is
  const TP_=new Int8Array(Z*Z).fill(-1),ED=new Float32Array(Z*Z).fill(1),GX=new Float32Array(Z*Z),WD=anyF?new Float32Array(Z*Z):null,GY=new Float32Array(Z*Z),WF=anyA?new Float32Array(Z*Z):null;
  for(let j=0;j<M-1;j++)for(let i=0;i<M-1;i++){const q=j*M+i,c5=corner[5],no1=c5[q]+c5[q+1]+c5[q+M]+c5[q+M+1]>0&&!(dw[q]+dw[q+1]+dw[q+M]+dw[q+M+1]);let base=-1,mix=0;for(let li=0;li<NL;li++){const l=T3LAY[li],c=corner[l],s4=c[q]+c[q+1]+c[q+M]+c[q+M+1];if(!s4||l===1&&no1)continue;if(s4===4){base=l;mix=0;}else mix=1;}
    if(!mix){if(base>=0||anyA)for(let v=0;v<32;v++)for(let o=(j*32+v)*Z+i*32,e=o+32;o<e;o++){TP_[o]=base;if(WF&&base===6)WF[o]=1;}continue;}
    for(let py=0;py<32;py++)for(let px=0;px<32;px++){const u=(px+.5)/32,v=(py+.5)/32,wx=X00+(i-1)*32+px,wy=Y00+(j-1)*32+py,w00=(1-u)*(1-v),w10=u*(1-v),w01=(1-u)*v,w11=u*v,o=(j*32+py)*Z+i*32+px;let top=-1,edge=1,gx=0,gy=0;
      for(let li=0;li<NL;li++){const l=T3LAY[li],c=corner[l],a=c[q],b=c[q+1],e=c[q+M],d=c[q+M+1],s4=a+b+e+d;if(!s4||l===1&&no1)continue;if(s4===4){top=l;edge=1;continue;}
        const f=a*w00+b*w10+e*w01+d*w11+(l===3||l===4?0:l===6?t3Wob(wx,wy)*.7:l===1?t3Bay(wx,wy):l===5?t3Wob(wx+31,wy)*.7+(t3Cr(wx,wy)-.5)*.16:t3Wob(wx+31,wy));if(l===6)WF[o]=f;if(l===0){WD[o]=f-.5;if(f<.5+(t3Lf(wx,wy)-.5)*.2)continue;}if(f>=.5||l===0){top=l;edge=f-.5;gy=(e+d)-(a+b);gx=(b+d)-(a+e);}}
      if(edge<1){const nl=Math.hypot(gx,gy)||1;gy=nl<.4||Math.abs(gy)/nl<.4?0:gy;gx=nl<.4||Math.abs(gx)/nl<.4?0:gx;}   // (flat in the middle of a narrow path: no edge there)
      TP_[o]=top;ED[o]=edge;GX[o]=gx;GY[o]=gy;}}
  const NX=T3N.tx,bn=NX&&new Float32Array(M*M),worn=[],mid=[];if(NX){for(let o=0;o<M*M;o++)bn[o]=.9+.2*t3Vn((x0-1+o%M)/3.4+7,(z0-1+((o/M)|0))/2.6+2);
    for(const [P,h] of T3N.worn)for(let i=0;i+1<P.length;i++){const a=P[i],b=P[i+1];if(Math.max(a[0],b[0])>x0-2&&Math.min(a[0],b[0])<x0+N+2&&Math.max(a[1],b[1])>z0-2&&Math.min(a[1],b[1])<z0+N+2)worn.push([a[0],a[1],b[0]-a[0],b[1]-a[1],(b[0]-a[0])**2+(b[1]-a[1])**2,h]);}}
  // Route 9's middle line, only where its tar runs through this square
  if(anyRoad)for(const [kd,P,L] of T3.ways)if(kd==='road'){let s=0;for(let i=0;i+1<P.length;i++){const a=P[i],b=P[i+1],l=Math.hypot(b[0]-a[0],b[1]-a[1]);if(Math.max(a[0],b[0])>x0-3&&Math.min(a[0],b[0])<x0+N+3&&Math.max(a[1],b[1])>z0-3&&Math.min(a[1],b[1])<z0+N+3)mid.push([a[0],a[1],b[0],b[1],s,l]);s+=l;}}
  // the far bank of the water: how many pixels of water lie above this one in its column (counted from a little above this square)
  const run=anyA?new Int16Array(CH):null;if(run)for(let px=0;px<CH;px++)for(let r=1;r<=18;r++){if(TP_[(MG-r)*Z+px+MG]===6)run[px]++;else break;}
  const id=g.createImageData(CH,CH),D=id.data,wm=new Uint8Array(CH*CH);let anyW=0;
  const T=[0,0,0],turf=(wx,wy,top,edge)=>t3Turf(T,wx,wy,top,edge),
    KT=[1,1,1],tint=(px,py,h)=>{const i=(px>>5)+1,j=(py>>5)+1,u=((px&31)+.5)/32,v=((py&31)+.5)/32,q=(j*M+i)*3,m=M*3,a=(1-u)*(1-v),b=u*(1-v),c=(1-u)*v,d=u*v;for(let k=0;k<3;k++)KT[k]=1+(tn[q+k]*a+tn[q+3+k]*b+tn[q+m+k]*c+tn[q+m+3+k]*d-1)*h;};
  for(let py=0;py<CH;py++){const wy=Y00+py,ty=t3Md(wy,TP);
    for(let px=0;px<CH;px++){const wx=X00+px,O=(py+MG)*Z+px+MG,top=TP_[O],edge=ED[O],gx=GX[O],gy=GY[O],o=(py*CH+px)*4;let r,gg,bb;
      if(top<2){let h=1;if(top===1){const c=t3Soil(wx,wy,edge<1?edge*32:99);r=c[0];gg=c[1];bb=c[2];h=.5;const E=edge*32;if(E<4&&edge<1){if(gy>0){const c=E<1.1?T3G.K[8]:E<2.6?T3G.K[7]:null;if(c){r=c[1];gg=c[2];bb=c[3];}}else if(gx>0&&E<2.4||gy<0&&E<.7){const c=T3G.K[gx>0&&E<1.1?8:7];r=c[1];gg=c[2];bb=c[3];}}}
        else{turf(wx,wy,top,top<0?WD&&WD[O]?WD[O]:1:edge);r=T[0];gg=T[1];bb=T[2];}
        const wf=WF?WF[O]:0;if(wf>.18){const e=wf+(t3Vn(wx/9+4,wy/7)-.5)*.2;if(e>.3){const m=e>.44?[88,68,48]:e>.38?[106,84,58]:[121,103,63],t=e>.36?1:.55;r+=(m[0]-r)*t;gg+=(m[1]-gg)*t;bb+=(m[2]-bb)*t;}}   // wet earth along the water
        tint(px,py,h);if(run)run[px]=0;D[o]=Math.min(255,r*KT[0]);D[o+1]=Math.min(255,gg*KT[1]);D[o+2]=Math.min(255,bb*KT[2]);D[o+3]=255;continue;}
      const q=((py>>5)+1)*M+(px>>5)+1,u=((px&31)+.5)/32,v=((py&31)+.5)/32,w00=(1-u)*(1-v),w10=u*(1-v),w01=(1-u)*v,w11=u*v;let bank=0,kr=1,kg=1,kb=1;
      if(top===5){const c=t3Grit(wx,wy,edge,O>4*Z&&TP_[O-4*Z]<1?gy:0);tint(px,py,.7);if(run)run[px]=0;D[o]=Math.min(255,c[0]*KT[0]);D[o+1]=Math.min(255,c[1]*KT[1]);D[o+2]=Math.min(255,c[2]*KT[2]);D[o+3]=255;continue;}
      const pv=NX&&NX[top],tx=pv||tl[top];if(!tx)continue;const tp=pv?(t3Md(wy,T3T)*T3T+t3Md(wx,T3T))*4:(ty*TP+t3Md(wx,TP))*4;r=tx[tp];gg=tx[tp+1];bb=tx[tp+2];
      if(top===6){kr=kg=kb=0;let ws=0;for(const [e,ww] of [[wt[q],w00],[wt[q+1],w10],[wt[q+M],w01],[wt[q+M+1],w11]]){if(!e||!ww)continue;const t=T3WET[e];kr+=t[0]*ww;kg+=t[1]*ww;kb+=t[2]*ww;ws+=ww;}if(ws){kr/=ws;kg/=ws;kb/=ws;}else kr=kg=kb=1;
        if(run){   // the bank: on the far side you look at a cut of earth under a lip of turf, on the near side the turf hangs over the water
          const u=run[px],hb=(t3Vn(wx/26,wy>>7)*5|0)+8,E=edge+(hash(wx>>1,5)-.5)*.03;let c=null;
          if(u<hb){const t=u/hb;c=t<.14?[74,82,43]:t<.26?[56,41,30]:t<.52?(t3Vn(wx/6,wy/3+9)>.6?[107,79,53]:[93,68,46]):t<.8?(t3Vn(wx/5+3,wy/2)>.62?[85,61,43]:[73,53,39]):[50,38,33];bank=9;}
          else if(u<hb+2){c=[122,162,178];bank=9;}else if(E<.05){c=u%3?[62,68,39]:[74,82,43];bank=9;}else if(E<.1){c=hash(wx>>2,wy>>1)<.7?[104,148,166]:null;bank=9;}else if(u<hb+7){r*=.62;gg*=.66;bb*=.74;}
          if(c){r=c[0];gg=c[1];bb=c[2];tint(px,py,.4);kr=KT[0];kg=KT[1];kb=KT[2];}}}
      else{if(pv)kr=kg=kb=bn[q]*w00+bn[q+1]*w10+bn[q+M]*w01+bn[q+M+1]*w11;let c=null;
        if(top===2){for(const m of worn){const X=wx/32-m[0],Z=wy/32-m[1],t=Math.max(0,Math.min(1,(X*m[2]+Z*m[3])/(m[4]||1))),d=Math.hypot(X-m[2]*t,Z-m[3]*t);if(d<m[5]*1.4){const k=1.4-d/m[5]+(t3Vn(wx/24,wy/24+3)-.5)*.8+(t3Vn(wx/6,wy/6)-.5)*.3;if(k>.45){const e=k>.95?.6:k>.7?.46:.24;r+=(132-r)*e;gg+=(125-gg)*e;bb+=(116-bb)*e;break;}}}}
        if(edge<1){const E=edge*32;
          if(top===4){if(corner[3][q]+corner[3][q+1]+corner[3][q+M]+corner[3][q+M+1]>1.2){const jt=Math.abs(gy)>=Math.abs(gx)?(wx+(gy<0?11:0))%62<1:wy%62<1;c=gy>0?(E<3?T3KB[jt?3:0]:E<6?T3KB[jt?3:2]:E<8?T3KB[4]:null):E<6?T3KB[jt?2:1]:null;}else if(E<2)c=T3KB[4];}   // the kerb: a lit top, a face in shade, the gutter
          else{if(E<1+3.4*hash(wx>>1,(wy>>5)+77)&&hash(wx>>1,wy>>2)<.72)c=hash(wx,5)<.4?[100,107,56]:hash(wx,9)<.3?T3N.G2:T3N.G;else if(E<4.6&&gy>0&&top===2){r*=.84;gg*=.84;bb*=.86;}}}
        if(c){r=c[0];gg=c[1];bb=c[2];kr=kg=kb=1;}}
      if(top===4&&mid.length){const X=wx/32,Z=wy/32;for(const m of mid){const dx=m[2]-m[0],dz=m[3]-m[1],t=((X-m[0])*dx+(Z-m[1])*dz)/(m[5]*m[5]||1);if(t<0||t>1)continue;const off=Math.abs((X-m[0])*dz-(Z-m[1])*dx)/m[5];if(pv&&edge>.3&&off>.3&&off<1.8){const u=off+(t3Vn(wx/70,wy/40)-.5)*.3;if(Math.abs(u-.62)<.15||Math.abs(u-1.36)<.15){const e=t3Vn(wx/46+9,wy/7)>.55?.5:.26;r+=(98-r)*e;gg+=(94-gg)*e;bb+=(96-bb)*e;}}   // (the wheels' two paths, a shade lighter)
        if(off<.055&&(((m[4]+t*m[5])*32)%96)<50&&hash(wx>>1,wy>>1)>.14){const c=pv?[182,156,84]:GPAL.line,k=.78+hash(wx>>1,wy)*.22;r=c[0]*k;gg=c[1]*k;bb=c[2]*k;}break;}}
      if(run)run[px]=top===6?run[px]+1:0;
      if(top===6&&!bank){wm[py*CH+px]=1;anyW=1;}
      D[o]=Math.min(255,r*kr);D[o+1]=Math.min(255,gg*kg);D[o+2]=Math.min(255,bb*kb);D[o+3]=255;}}
  t3Relief(D,x0,z0,N,wm,t3Bits(D,x0,z0,N,{TP_,ED,Z,MG,T,KT,turf,tint,anyD,anyG,anyF}));g.putImageData(id,0,0);if(!anyW)return null;
  const mc=document.createElement('canvas');mc.width=CH;mc.height=CH;const mg=mc.getContext('2d'),md=mg.createImageData(CH,CH);for(let i=0;i<CH*CH;i++)if(wm[i])md.data[i*4+3]=255;mg.putImageData(md,0,0);return mc;}
// two kinds of clump: a patch where the turf stands thick, long grass bent out of one foot
const t3Clump=(a,b)=>{const h=hash(a*19+7,b*23+5),k=h<.5?'tuft':'fan';return [k,t3Md(a*7+b*11+(hash(a+17,b+5)*3|0),T3G.S[k][5])];};
// a piece of fringe: short blades along one stretch of the edge, long ones along the next
const t3Frg=(kind,wx,wy,h)=>{const n=T3G.S[kind][5];return Math.max(0,Math.min(n-1,((t3Vn((wx+wy*.4)/38+90,(wy-wx*.4)/38+11)*1.7-.42+(h-.5)*.3)*n)|0));};
const t3Pick=(kind,h)=>(h*T3G.S[kind][5]|0)%T3G.S[kind][5];
// the hand that lays a cluster on a picture of W by H pixels whose corner is X0,Y0. Q: what lies where (TP_, its rows Z long, MG pixels more on every side),
// the turf's tone, the hue. on: where it may lie, 1 earth only, 2 turf only, 0 anywhere but stone, tar and water
function t3Hand(D,W,H,X0,Y0,Q){const {TP_,ED,Z,MG,T,KT,turf,tint}=Q,B=T3G.bt,BW=T3G.bw,K=T3G.K,DI=T3G.di,dn=T3G.dn;
  return (kind,n,wx,wy,on,sh)=>{const s=T3G.S[kind],bx=(n%s[6])*s[1],by=s[0]+((n/s[6])|0)*s[2],lx=wx-X0-s[3],ly=wy-Y0-s[4];if(lx>=W+9||ly>=H+9||lx+s[1]<=-9||ly+s[2]<=-9)return;const up=kind==='hang'||kind==='stand';
    if(sh){const O=[];for(let k=0;k<(up?s[1]:s[2]);k++)O.push(sh(up?lx+X0+k:ly+Y0+k));for(let j=0;j<s[2];j++)for(let i=0;i<s[1];i++){const c=B[(by+j)*BW+bx+i],d=c?O[up?i:j]:null;if(d!=null)dot(c,lx+i+(up?0:d),ly+j+(up?d:0),on);}return;}
    for(let j=Math.max(0,-ly);j<s[2]&&ly+j<H;j++)for(let i=Math.max(0,-lx);i<s[1]&&lx+i<W;i++){const c=B[(by+j)*BW+bx+i];if(c)dot(c,lx+i,ly+j,on);}};
  function dot(c,px,py,on){if(px<0||py<0||px>=W||py>=H)return;const O=(py+MG)*Z+px+MG,t=TP_[O];if(t>1&&t!==5||on===1&&t!==1||on===2&&t>0)return;const k=K[c],o=(py*W+px)*4;let r,g,b,h=1;
      if(k[0]===1){D[o]*=k[1];D[o+1]*=k[2];D[o+2]*=k[3];return;}if(k[0]===3){D[o]=k[1];D[o+1]=k[2];D[o+2]=k[3];return;}
      if(c===1){turf(X0+px,Y0+py,t===0?0:-1,1);r=T[0];g=T[1];b=T[2];}else if(k[0]===4){const e=T3G.DI[DI[t3Md(Y0+py,dn)*dn+t3Md(X0+px,dn)]];r=e[0];g=e[1];b=e[2];h=.5;}else{r=k[1];g=k[2];b=k[3];if(k[0])h=.5;}
      tint(px,py,h);D[o]=Math.min(255,r*KT[0]);D[o+1]=Math.min(255,g*KT[1]);D[o+2]=Math.min(255,b*KT[2]);}}
// the turf's edge: a piece of drawn fringe every few pixels along it, whichever way it faces; here and there the bare earth just ends
const T3NR=[0,1,-1,2,-2,3,-3,4,-4,5,-5,6,-6,7,-7,8,-8];
function t3Edge(at,X0,Y0,W,H,put){const gr=t=>t===-1||t===0,ba=t=>t===1||t===5,gap=(wx,wy,k=.3)=>t3Vn((wx+wy*.6)/23+70,(wy-wx*.6)/23)<k,
      hg=y=>x=>{for(const d of T3NR)if(ba(at(x,y+d))&&gr(at(x,y+d-1))&&gr(at(x,y+d-3)))return d;return null;},st=y=>x=>{for(const d of T3NR)if(ba(at(x,y+d))&&gr(at(x,y+d+1))&&gr(at(x,y+d+3)))return d;return null;},
      ws=x=>y=>{for(const d of T3NR)if(ba(at(x+d,y))&&gr(at(x+d-1,y))&&gr(at(x+d-3,y)))return d;return null;},es=x=>y=>{for(const d of T3NR)if(ba(at(x+d,y))&&gr(at(x+d+1,y))&&gr(at(x+d+3,y)))return d;return null;};
    for(let a=Math.floor((X0-20)/11);a*11<X0+W+20;a++){const wx=a*11+(hash(a,31)*8|0);let p=at(wx,Y0-20);for(let wy=Y0-19;wy<Y0+H+20;wy++){const t=at(wx,wy);if(gr(p)&&ba(t)&&!gap(wx,wy)&&gr(at(wx,wy-4)))put.push([wy-40,wx,'hang',t3Frg('hang',wx,wy,hash(wx,wy>>2)),wy,hg(wy)]);
        else if(ba(p)&&gr(t)&&!gap(wx,wy,.62)&&gr(at(wx,wy+4)))put.push([wy+2,wx,'stand',t3Frg('stand',wx,wy,hash(wx+3,wy>>2)),wy-1,st(wy-1)]);p=t;}}
    for(let b=Math.floor((Y0-20)/12);b*12<Y0+H+20;b++){const wy=b*12+(hash(b,57)*8|0);let p=at(X0-20,wy);for(let wx=X0-19;wx<X0+W+20;wx++){const t=at(wx,wy);if(gr(p)&&ba(t)&&!gap(wx,wy)&&gr(at(wx-4,wy)))put.push([wy,wx,'west',t3Frg('west',wx,wy,hash(wx>>2,wy)),wy,ws(wx)]);
        else if(ba(p)&&gr(t)&&!gap(wx,wy,.3)&&gr(at(wx+4,wy)))put.push([wy,wx,'east',t3Frg('east',wx,wy,hash(wx>>2,wy+3)),wy,es(wx-1)]);p=t;}}}
// one cluster as a small picture of its own, for whoever draws with drawImage: [canvas, foot x, y]
const T3PC={};function t3Pic(kind,n){if(!t3GArt())return null;const k=kind+n;if(T3PC[k])return T3PC[k];const s=T3G.S[kind],c=document.createElement('canvas');c.width=s[1];c.height=s[2];const D=new Uint8ClampedArray(s[1]*s[2]*4),q=c.getContext('2d'),id=q.getImageData(0,0,s[1],s[2]),bx=(n%s[6])*s[1],by=s[0]+((n/s[6])|0)*s[2];
  for(let j=0;j<s[2];j++)for(let i=0;i<s[1];i++){const v=T3G.bt[(by+j)*T3G.bw+bx+i],o=(j*s[1]+i)*4,p=T3G.K[v];if(!v)continue;if(p[0]===1){D[o]=30;D[o+1]=24;D[o+2]=20;D[o+3]=56;}else{D[o]=p[1];D[o+1]=p[2];D[o+2]=p[3];D[o+3]=255;}}id.data.set(D);q.putImageData(id,0,0);return T3PC[k]=[c,s[3],s[4]];}
// the ground of a scene's set, from the same art: B0 the base, layers [picture, f(x,z), how much its edge wanders, a shade round it] as cut3Ground has them
const T3SK={grass:-1,grass_gold:-1,dirt:1,mud:1,forest:0,gravel:5,tar:4};
function t3Set(D,W,H,X0,Y0,B0,layers,V,gw){if(!t3GArt())return false;const L=layers.map(l=>T3SK[l[0]]),b0=T3SK[B0],ZW=W,TP_=new Int8Array(W*H).fill(2),ED=new Float32Array(W*H).fill(1),T=[0,0,0],KT=[1,1,1];if(b0===undefined)return false;
  const turf=(wx,wy,top,edge)=>t3Turf(T,wx,wy,top,edge),tar=T3N.tx&&T3N.tx[4],tint=()=>{};   // (a set has no district: the hue is the farm's own)
  for(let y=0;y<H;y++){const j=y>>3,v=(y&7)/8;for(let x=0;x<W;x++){const i=x>>3,u=(x&7)/8,o=y*W+x,q=j*gw+i;let t=b0,e=1,mine=1,k=1;const n=t3Bay(X0+x,Y0+y);
      let wd=1;for(let l=0;l<V.length;l++){const a=V[l],w=layers[l][2];let f=(a[q]*(1-u)+a[q+1]*u)*(1-v)+(a[q+gw]*(1-u)+a[q+gw+1]*u)*v+(w===0?0:n*(w||1));if(L[l]===0){wd=f>-.3?Math.min(f-.001,-.001):1;f+=(t3Lf(X0+x,Y0+y)-.5)*.6;}if(f>0){if(L[l]===undefined){mine=0;}else{mine=1;t=L[l];e=f;}}else if(f>-.05&&layers[l][3]&&L[l]>0)k=.86;}
      ED[o]=e;if(!mine)continue;TP_[o]=t;const p=o*4;if(t===1){const c=t3Soil(X0+x,Y0+y,e*32);D[p]=c[0]*k;D[p+1]=c[1]*k;D[p+2]=c[2]*k;}else if(t===5||t===4){const c=t===5?t3Grit(X0+x,Y0+y,e,0):e<.06?T3KB[4]:tar?tar.subarray((t3Md(Y0+y,T3T)*T3T+t3Md(X0+x,T3T))*4):[74,71,75];D[p]=c[0];D[p+1]=c[1];D[p+2]=c[2];}else{turf(X0+x,Y0+y,t,t<0?wd:1);D[p]=T[0]*k;D[p+1]=T[1]*k;D[p+2]=T[2]*k;}D[p+3]=255;}}
  const at=(wx,wy)=>{const x=wx-X0,y=wy-Y0;return x<0||y<0||x>=W||y>=H?9:TP_[y*W+x];},put=[],lay=t3Hand(D,W,H,X0,Y0,{TP_,ED,Z:ZW,MG:0,T,KT,turf,tint});t3Edge(at,X0,Y0,W,H,put);
  for(let b=0;b*40<H;b++)for(let a=0;a*58<W;a++){const wx=X0+a*58+hash(a,b+77)*40|0,wy=Y0+b*40+hash(a+51,b)*28|0,h=hash(a*3+1,b*5+2);if([[0,0],[-26,0],[26,0],[0,-14],[0,14]].some(([x,y])=>at(wx+x,wy+y)!==-1))continue;if(h<.16){const c=t3Clump(a,b);put.push([wy-30,wx,c[0],c[1],wy]);}else if(h<.42)put.push([wy,wx,'sprig',t3Pick('sprig',(h-.16)*3.8),wy]);else if(h<.8)put.push([wy-20,wx,'blades',t3Pick('blades',(h-.42)*2.6),wy]);else if(h<.83)put.push([wy,wx,'weed',t3Pick('weed',(h-.8)*33),wy]);}
  for(let b=0;b*46<H;b++)for(let a=0;a*62<W;a++){const wx=X0+a*62+hash(a,b+7)*56|0,wy=Y0+b*46+hash(a+9,b)*40|0;if(hash(a*5+1,b*7+3)<.62&&[0,-12,12].every(x=>at(wx+x,wy)===1))lay('earth',t3Pick('earth',hash(a+3,b+5)),wx,wy,1);}
  put.sort((m,n)=>m[0]-n[0]||m[1]-n[1]);for(const [,wx,k,n,wy,sh] of put)lay(k,n,wx,wy,k==='tuft'||k==='fan'||k==='blades'?2:0,sh);return true;}
// what is drawn over the tones, written straight into the square's pixels: marks and ruts in the earth, the turf's fringe over every edge of a path, thick
// patches, sprigs, leaves, stones. Everything is chosen by its place in the valley alone, so two squares agree about what lies across their border
function t3Bits(D,x0,z0,N,Q){const {TP_,ED,Z,MG,KT,tint}=Q,X0=x0*32,Y0=z0*32,S=N*32;
  const at=(wx,wy)=>{const x=wx-X0+MG,y=wy-Y0+MG;return x<0||y<0||x>=Z||y>=Z?9:TP_[y*Z+x];};   // (9: too far out to know)
  const lay=t3Hand(D,S,S,X0,Y0,Q);
  const pick=t3Pick,put=[];
  // per pace: 1 a trodden way close by, 2 a drop or water close by, 4 the old field, 8 under the trees; so most of the grass is strewn without looking closely
  const PM=N+6,pc=new Uint8Array(PM*PM).fill(255),near=(wx,wy)=>{const X=Math.floor(wx/32),Z_=Math.floor(wy/32),i=X-x0+2,j=Z_-z0+2;if(i<0||j<0||i>=PM||j>=PM)return 3;const q=j*PM+i;if(pc[q]===255){let v=0;const l=t3Lev(X,Z_);for(let b=-5;b<=2;b++)for(let a=-1;a<=2;a++){const k=t3I(X+a,Z_+b);if(k<0){v|=2;continue;}if(b>=-1&&T3.way[k])v|=T3.way[k]===11?5:1;if(T3.lev[k]!==l||T3.wat[k])v|=2;}if(LAYERS.dark(X,Z_))v|=8;pc[q]=v;}return pc[q];},
    wild=(wx,wy)=>t3Way(Math.round(wx/32),Math.round(wy/32))===11,firm=(wx,wy)=>!(near(wx,wy)&2)||!t3InWet(wx/32,wy/32)&&!t3Rock(wx/32,wy/32);
  if(Q.anyD){
    // marks in the earth, few and far between, none in a cart's track
    const cart=(x,y)=>T3.ways.some(([k,P])=>k==='lane'&&P.some((a,i)=>{const b=P[i+1];if(!b)return false;const dx=b[0]-a[0],dz=b[1]-a[1],t=Math.max(0,Math.min(1,((x/32-a[0])*dx+(y/32-a[1])*dz)/(dx*dx+dz*dz||1)));return Math.hypot(x/32-a[0]-dx*t,y/32-a[1]-dz*t)<1.1;}));
    for(let b=Math.floor((Y0-20)/46);b*46<Y0+S+20;b++)for(let a=Math.floor((X0-20)/62);a*62<X0+S+20;a++){const h=hash(a*5+1,b*7+3);if(h>.62)continue;const wx=a*62+hash(a,b+7)*56|0,wy=b*46+hash(a+9,b)*40|0;if(at(wx,wy)!==1||at(wx-8,wy)!==1||at(wx+8,wy)!==1||t3Hard(Math.round(wx/32),Math.round(wy/32))||cart(wx,wy))continue;lay('earth',pick('earth',hash(a+3,b+5)),wx,wy,1);}
    // ruts: one cart, two wheels, that wander and bite and let go together: a shallow groove, its far wall in shade, a lit lip here and there
    for(const [kd,P] of T3.ways){if(kd!=='lane')continue;let run=0,all=0;for(let i=0;i+1<P.length;i++)all+=Math.hypot(P[i+1][0]-P[i][0],P[i+1][1]-P[i][1])*32;for(let i=0;i+1<P.length;i++){const a=P[i],b=P[i+1],L=Math.hypot(b[0]-a[0],b[1]-a[1])*32,r0=run;run+=L;if(Math.max(a[0],b[0])<x0-2||Math.min(a[0],b[0])>x0+N+2||Math.max(a[1],b[1])<z0-2||Math.min(a[1],b[1])>z0+N+2)continue;const ux=(b[0]-a[0])*32/L,uz=(b[1]-a[1])*32/L,up=Math.abs(uz)>Math.abs(ux);
        for(let s=0;s<L;s+=.8){const t=r0+s,w0=3.6*Math.sin(t*.031)+2.2*Math.sin(t*.071+1);
          for(const sd of [-1,1]){const e=Math.min(.58+.42*Math.sin(t*.021+.4+sd*.2)+.24*Math.sin(t*.061+2+sd*.5),.24+Math.min(t,all-t)/170);if(e<.3||e<.62&&hash((t+sd*4)/9|0,i*7+sd)>(e-.22)*2.4)continue;const q=sd*10+w0+Math.sin(t*.05+sd*2)*.8,wx=Math.round(a[0]*32+ux*s-uz*q),wy=Math.round(a[1]*32+uz*s+ux*q),x=wx-X0,y=wy-Y0;if(x<-4||y<-4||x>S+4||y>S+4)continue;const w=e>.6?6:e>.46?5:3;
            for(let n=0;n<=w;n++){const X=up?x-3+n:x,Y=up?y:y-3+n;if(X<0||Y<0||X>=S||Y>=S||TP_[(Y+MG)*Z+X+MG]!==1||ED[(Y+MG)*Z+X+MG]<.12||e<.52&&t3Cr(X+X0+40,Y+Y0+130)>(e-.28)*4.4)continue;const c=n===w?(e>.62&&t3Vn(wx/9+51,wy/9)>.62?T3G.DI[2]:null):n>0&&n<3&&e>.55&&t3Vn(wx/13+7,wy/13+52)>.4?[150,118,86]:n===0&&hash(wx>>2,wy>>2)<.4||n===w-1&&hash(wx>>2,(wy>>2)+9)<.4?null:T3G.DI[1];if(!c)continue;const o=(Y*S+X)*4;tint(X,Y,.5);D[o]=c[0]*KT[0];D[o+1]=c[1]*KT[1];D[o+2]=c[2]*KT[2];}}}}}
  }
  if(Q.anyD||Q.anyG)t3Edge(at,X0,Y0,S,S,put);
  // thick patches: gathered where a slow noise runs high, a lone one here and there, well off every edge
  const CX=58,CY=40;for(let b=Math.floor((Y0-40)/CY);b*CY<Y0+S+40;b++)for(let a=Math.floor((X0-40)/CX);a*CX<X0+S+40;a++){const wx=a*CX+hash(a,b+77)*40|0,wy=b*CY+hash(a+51,b)*28|0,v=t3Thick(wx,wy),h=hash(a*3+1,b*5+2);if(h>(v>.6?.46:v>.5?.3:.19))continue;if(near(wx,wy)&10||[[0,0],[-26,0],[26,0],[0,-20],[0,14]].some(([x,y])=>{const X=Math.round((wx+x)/32),Y=Math.round((wy+y)/32);return t3Way(X,Y)||LAYERS.dark(X,Y);}))continue;{const c=t3Clump(a,b);put.push([wy-30,wx,c[0],c[1],wy]);}}
  // sprigs, seed heads, single dashes: thin in the open, thicker along a bank and at the foot of a fence; weeds in the old field
  for(let b=Math.floor((Y0-20)/20);b*20<Y0+S+24;b++)for(let a=Math.floor((X0-20)/26);a*26<X0+S+20;a++){const wx=a*26+hash(a+5,b+7)*22|0,wy=b*20+hash(a+1,b+3)*16|0,h=hash(a*7,b*3),v=t3Thick(wx+400,wy),n=near(wx,wy);let p=v>.6?.2:v>.5?.07:.012,e=0;
    const old=n&4&&wild(wx,wy);if(n&1&&!old){for(const [dx,dy] of [[0,-14],[0,12],[13,0],[-13,0]])if(at(wx+dx,wy+dy)===1){p=.27;e=1;break;}if(!e)p=Math.max(p,.26);}for(const l of T3N.lines)if(wx>l[0]*32-9&&wx<l[2]*32+9&&wy>l[1]*32-7&&wy<l[3]*32+8){p=.7;break;}if(n&8)p*=.5;if(old)p=.1;
    if(h>p){if(!(n&8)&&at(wx,wy)===-1&&firm(wx,wy)){const q=t3Vn(wx/90+20,wy/64+3);if(h>(q>.6?.83:q>.48?.93:.98)&&at(wx-13,wy)===-1&&at(wx+13,wy)===-1)put.push([wy-20,wx,'blades',pick('blades',hash(a+2,b)),wy]);else if(h>.5&&h<.545)put.push([wy-20,wx,'comma',pick('comma',hash(a+2,b)),wy]);else if(h>.3&&h<(v>.6?.34:.305)&&!old)put.push([wy,wx,'weed',pick('weed',hash(a+4,b+9)),wy]);}continue;}const t=at(wx,wy);if(!(t===-1||t===0||old&&t===1)||!old&&(at(wx-5,wy)===1||at(wx+5,wy)===1)||!firm(wx,wy))continue;put.push([wy,wx,'sprig',hash(a+21,b+2)<(e?.05:.09)?14+(hash(a,b+9)*4|0):hash(a+4,b+13)*14|0,wy]);}
  // and tufts between the two ruts of a lane
  if(Q.anyD)for(const [kd,P] of T3.ways){if(kd!=='lane')continue;for(let i=0;i+1<P.length;i++){const a=P[i],b=P[i+1];if(Math.max(a[0],b[0])<x0-2||Math.min(a[0],b[0])>x0+N+2||Math.max(a[1],b[1])<z0-2||Math.min(a[1],b[1])>z0+N+2)continue;const L=Math.hypot(b[0]-a[0],b[1]-a[1])*32,ux=(b[0]-a[0])*32/L,uz=(b[1]-a[1])*32/L;
      for(let s=4;s<L;s+=9){const cx=a[0]*32+ux*s,cy=a[1]*32+uz*s,h=hash(cx|0,cy|0);if(h>.55||t3Vn(cx/40+4,cy/40)<.5)continue;const wx=cx-uz*((h*23)%6-3)|0,wy=cy+(h*7|0)-2|0;if(at(wx,wy)!==1||t3Hard(Math.round(cx/32),Math.round(cy/32)))continue;put.push(h<.3?[wy,wx,'sprig',[1,3,7,10,13][h*97%5|0],wy]:[wy-20,wx,'comma',pick('comma',h),wy]);}}}
  // stones on the bank of a path, a big one with its crumbs, never in a row
  for(let b=Math.floor((Y0-20)/92);b*92<Y0+S+20;b++)for(let a=Math.floor((X0-20)/92);a*92<X0+S+20;a++){if(hash(a*5+3,b*7+1)>.6)continue;for(let t=0;t<12;t++){const wx=a*92+hash(a+t*3,b)*92|0,wy=b*92+hash(a,b+t*5)*92|0,k=at(wx,wy);if(k===9||!(near(wx,wy)&1))continue;if(k!==1||![[9,0],[-9,0],[0,8],[0,-8]].some(([x,y])=>at(wx+x,wy+y)<1)||t3Hard(Math.round(wx/32),Math.round(wy/32)))continue;put.push([wy,wx,'stones',pick('stones',hash(a+8,b+8)),wy]);break;}}
  // under the trees: drifts of old leaves (in the pines needles and cones), moss, fallen twigs, mushrooms
  if(Q.anyF)for(let b=Math.floor((Y0-20)/28);b*28<Y0+S+20;b++)for(let a=Math.floor((X0-24)/44);a*44<X0+S+24;a++){const h=hash(a*9+4,b*7+2);if(h>.6)continue;const wx=a*44+hash(a+2,b+4)*38|0,wy=b*28+hash(a+7,b+1)*24|0;if(at(wx,wy)!==0||at(wx-9,wy)!==0||at(wx+9,wy)!==0||!firm(wx,wy))continue;const D=t3Dist(Math.round(wx/32),Math.round(wy/32)),pine=D==='pine'||D==='rim',q=hash(a+3,b+8),k=h<.27?pine?'needle':'litter':h<.38?'moss':h<.45?'twig':h<.485?'shroom':h<.55?'sprig':'blades';if(D==='ash'&&k!=='twig')continue;put.push([k==='sprig'||k==='shroom'?wy:wy-40,wx,k,k==='sprig'?q*14|0:pick(k,q),wy]);}
  // leaves: thick under the oaks and blown against things, a few loose ones anywhere
  for(const [x,z,rx,rz,n,sd] of T3N.leaf){if(x+rx<x0||x-rx>x0+N||z+rz<z0||z-rz>z0+N)continue;for(let k=0;k<n;k++){const an=hash(k*3+sd,sd)*6.283,r=Math.pow(hash(sd,k*7+3),.62),wx=(x+Math.cos(an)*rx*r)*32|0,wy=(z+Math.sin(an)*rz*r)*32|0;if(wx<X0-8||wx>X0+S+8||wy<Y0-8||wy>Y0+S+8||t3Rock(wx/32,wy/32)||t3InWet(wx/32,wy/32))continue;put.push([wy-6,wx,'leaf',pick('leaf',hash(k+4,sd+5)),wy]);}}
  for(let b=Math.floor((Y0-20)/64);b*64<Y0+S+20;b++)for(let a=Math.floor((X0-20)/88);a*88<X0+S+20;a++){if(hash(a*11+3,b*5+1)>.2)continue;const wx=a*88+hash(a+3,b)*80|0,wy=b*64+hash(a,b+3)*56|0;if(at(wx,wy)>1||near(wx,wy)&2)continue;const h=hash(a+6,b+6);put.push(h<.6?[wy-6,wx,'leaf',pick('leaf',h/.6),wy]:[wy-6,wx,'leaves',[0,1,5][(h-.6)*7.4|0]||0,wy]);}
  put.sort((m,n)=>m[0]-n[0]||m[1]-n[1]);for(const [,wx,k,n,wy,sh] of put)lay(k,n,wx,wy,k==='tuft'||k==='fan'||k==='blades'||k==='comma'&&at(wx,wy)<1?2:0,sh);return lay;}
// ---------------------------------------------------------------- the drops: a rock face under each south edge, a grass lip on it, its shade at its foot; a
// dark lip and a shadow along the other sides. The Acre's is a low turf bank. Where a stair climbs a face its treads are cut into it;
// a lane or the road goes through on a ramp of its own ground.
const T3ROCK={quarry:[1.35,1.3,1.22],ash:[.72,.68,.74],birch:[1.1,1.05,.95],pine:[.82,.92,.98],fen:[.7,.82,.85],rot:[1.05,.78,.7],lowfield:[1.15,1,.8],dry:[1.2,1.02,.82],drowned:[.8,.88,1],town:[1.05,1,.95]};
let _t3Cliff=null;function t3Cliff(){if(_t3Cliff)return _t3Cliff;const m=SPR.cliff,im=m&&IMG[m.src];if(!im)return null;const c=document.createElement('canvas');c.width=64;c.height=60;const q=c.getContext('2d');q.drawImage(im,0,0,64,60,0,0,64,60);return _t3Cliff=q.getImageData(0,0,64,60).data;}
function t3Relief(D,x0,z0,N,wm,lay){let lo=9,hi=-9;for(let z=z0-6;z<=z0+N+2;z++)for(let x=x0-1;x<=x0+N+1;x++){const l=t3Lev(x,z);if(l<lo)lo=l;if(l>hi)hi=l;}if(lo===hi)return;const C=t3Cliff();if(!C)return;
  const UP=6*32,H=CH+UP+34,MG=44,W=CH+MG*2,L=new Int8Array(W*H).fill(lo),M=N+3,Z0=z0-6,X0=x0;   // (44 px either side, so a side edge and its shadow are found at the square's own edge)
  // the level of every pixel, its edge wandering like the grass's
  const cn=(x,z)=>t3Lev(x,z);
  for(let j=Math.floor(0);j<H/32;j++)for(let i=-2;i<=N+1;i++){const x=X0+i,z=Z0+j,a=cn(x,z),b=cn(x+1,z),c=cn(x,z+1),d=cn(x+1,z+1),same=a===b&&a===c&&a===d;
    for(let v=0;v<32;v++){const py=j*32+v;if(py>=H)break;for(let u=0;u<32;u++){const px=i*32+u+MG;if(px<0||px>=W)continue;if(same){L[py*W+px]=a;continue;}
        const fu=(u+.5)/32,fv=(v+.5)/32,nz=(jnoise(x*32+u+411,z*32+v+77)-.5)*.3;let r=lo;const A=t3I(x,z),ha=A<0?.5:Math.min(.5,T3.ld[A]/32),hb=A<0?.5:Math.min(.5,T3.ld[A+1]/32),hc=A<0?.5:Math.min(.5,(T3.ld[A+T3.w]??16)/32),hd=A<0?.5:Math.min(.5,(T3.ld[A+T3.w+1]??16)/32);for(let k=lo+1;k<=hi;k++){const m=(a>=k?.5+ha:.5-ha)*(1-fu)*(1-fv)+(b>=k?.5+hb:.5-hb)*fu*(1-fv)+(c>=k?.5+hc:.5-hc)*(1-fu)*fv+(d>=k?.5+hd:.5-hd)*fu*fv+nz;if(m>=.5)r=k;}L[py*W+px]=r;}}}
  const P1=(px,py,r,g,b)=>{const o=(py*CH+px)*4;D[o]=r;D[o+1]=g;D[o+2]=b;},mul=(px,py,k)=>{const o=(py*CH+px)*4;D[o]*=k;D[o+1]*=k;D[o+2]*=k;};
  // a way that goes over the edge makes a ramp of it, one that runs along above it doesn't; and between two parts of one ramp no stub of a face is left standing
  const cnv=(x,z)=>t3At(T3.can,x,z-1,0)||t3At(T3.can,x,z,0)||t3At(T3.can,x,z+1.2,0),cross=(x,z)=>{for(let d=-3;d<=3;d++){let v=9;for(let e=-3;e<=3;e++){const k=t3I(x+d,z+e);if(k<0||!T3.can[k])continue;if(v===9)v=T3.lev[k];else if(v!==T3.lev[k])return 1;}}return 0;},
    ramp=(x,z)=>{let n=cnv(x,z)?3:0;for(let l=.25;l<1.6&&!n;l+=.25)if(cnv(x-l,z))n=1;if(n===1)for(let r=.25;r<1.6&&n<3;r+=.25)if(cnv(x+r,z))n=3;return n===3&&cross(x,z);};
  const wide=(X,y0)=>{let n=1,ya=y0,yb=y0;for(const d of [-1,1]){let y=y0;for(let q=1;q<=24;q++){const Q=X+d*q;if(Q<0||Q>=W)break;let f=0;for(let e=0;e<=9&&!f;e++)for(const t of e?[y+e,y-e]:[y])if(t>0&&t<H&&L[(t-1)*W+Q]>L[t*W+Q]){f=1;y=t;break;}if(!f)break;n++;ya=Math.min(ya,y);yb=Math.max(yb,y);}}return n>24&&yb-ya<n*2.7;},
    kept=(X,y)=>[-1,1].every(d=>{for(let q=1;q<=9;q++){const Q=X+d*q;if(Q<0||Q>=W)return true;for(let e=0;e<=4+3*q;e++)for(const t of e?[y+e,y-e]:[y])if(t>0&&t<H&&L[(t-1)*W+Q]>L[t*W+Q]&&wide(Q,t))return true;}return false;});   // (a few columns between two pieces of a face belong to it)
  // how far off the end of a face is, 40 px at most: a low bank gets lower there, breaks up and is gone
  const ends=(X,y0)=>{let m=40;for(const d of [-1,1]){let y=y0;for(let q=1;q<m;q++){const Q=X+d*q;if(Q<0||Q>=W)break;let f=0;for(let e=0;e<=3&&!f;e++)for(const t of e?[y+e,y-e]:[y])if(t>0&&t<H&&L[(t-1)*W+Q]>L[t*W+Q]){f=1;y=t;break;}if(!f){m=q;break;}}}return m;};
  const low3=(X,py,wx,len)=>{if(!wide(X,py)&&!kept(X,py))return 0;const q=ends(X,py)/40,v=t3Vn(wx/27+13,(z0*32+py)/90),u=t3Vn(wx/9+71,(z0*32+py)/70);const f=Math.min(1,q*1.25)*Math.max(0,Math.min(1,(t3Vn(wx/11+3,40)-.3+q*1.3)*2.4)),l=Math.round(len*f*(.6+.64*v+.34*(u-.5)));return l<3?0:l;};
  const face=(X,y)=>{for(let q=0;q<60;q++){const Y=y-q;if(Y<1)return false;const a=L[(Y-1)*W+X],b=L[Y*W+X];if(a>b)return q<=(a-b)*T3.FACE*32&&(wide(X,Y)||kept(X,Y));if(a<b)return false;}return false;};
  const FM=new Uint8Array(CH*CH);   // where a face is drawn: the sides' shade keeps off it
  for(let px=0;px<CH;px++){const X=px+MG;let fc=0,len=0,top=0,sft=0,way=0,stp=0,rk=null,fall=0;
    for(let py=1;py<H;py++){const a=L[(py-1)*W+X],b=L[py*W+X],sy=py-UP;
      if(b>a){fc=0;const wx=x0+px/32,wz=z0+sy/32;if(!t3At(T3.can,wx,wz,0)){const sf=t3Soft(wx,wz),n=sf?5:12;for(let q=1;q<=n;q++){const y=sy-q;if(y>=0&&y<CH)mul(px,y,1-(sf?.08:.15)*(1-q/(n+1)));}   // (its shadow on the low ground behind it)
          for(let q=0;q<4;q++){const y=sy+q;if(y>=0&&y<CH)mul(px,y,q===3?1.02:1.06);}}}
      if(b<a){const wx=x0+px/32,wz=Z0+py/32;sft=t3Soft(wx,wz-.5)?1:0;
        // (the edge wanders about the middle between two rows of paces: look up the row above it and the row below, or the answer flips from one column to the next)
        const zu=wz-.5,zd=wz+.5,st8=(x,z)=>t3Way(x,z)===8,cn_=ramp(wx,wz);way=0;if(cn_){way=1;for(let u=0;u<=1.5&&way===1;u+=.5)if([zu-1,zu,zd,zd+1].some(z=>st8(wx-u,z)||st8(wx+u,z)))way=2;}   // (steps over the whole width of the ramp)
       
        if(sft&&way<2)way=0;len=Math.round((a-b)*(sft?.62:T3.FACE)*32);fc=len;top=py;stp=0;rk=T3ROCK[t3Dist(wx,wz-1)]||[1,1,1];fall=t3At(T3.wat,wx,wz-1,0)&&t3At(T3.wat,wx,wz+len/32+.4,0)?1:0;
        if(sft&&!way&&!fall)fc=len=low3(X,py,x0*32+px,len);else if(way!==2&&!fall&&!wide(X,py)&&!kept(X,py))fc=len=0;}   // (where the edge runs nearly straight down the picture there is no fc to see, only its side)
      if(fc>0){const k=py-top;fc--;if(sy>=0&&sy<CH){FM[sy*CH+px]=1;const wx=x0*32+px,sc=((wx%64)+64)%64;
          if(fall){const u=hash(wx>>1,3),v=hash(wx>>1,(py-(u*40|0))>>3),q=k<3?1.5:k>len-9?1.25+hash(wx,py)*.4:.72+u*.34+(v>.7?.34:0);P1(px,sy,Math.min(255,104*q),Math.min(255,158*q),Math.min(255,196*q));wm[sy*CH+px]=0;}
          else if(way===2){const t=(((z0*32+sy)%7)+7)%7,c=t<4?[150,142,132]:t===4?[112,104,98]:[62,56,58],n=.9+hash(wx>>2,py>>1)*.16;P1(px,sy,c[0]*n,c[1]*n,c[2]*n);wm[sy*CH+px]=0;}
          else if(way===1){mul(px,sy,.88+.12*k/len);}
          else if(sft){const q=len>26,h=q?40:20,c=T3G.BK[T3G.bk[((q?20:0)+Math.min(h-1,k*h/len|0))<<8|wx&255]];P1(px,sy,c[0],c[1],c[2]);wm[sy*CH+px]=0;}
          else{let row=k<8?k:(fc<52?60-1-fc:8+((k-8)%36));row=Math.max(0,Math.min(59,row));const o=(row*64+sc)*4,lip=k<8;if(C[o+3]>40){const q=lip?[1,1,1]:rk;if(lip&&C[o+1]>C[o]+4&&T3N.ok&&T3N.at(wx/32,z0+sy/32)>.5){const l=(C[o]+C[o+1]*2+C[o+2])/4/104,g=T3N.G;P1(px,sy,Math.min(158,g[0]*l),Math.min(162,g[1]*l),Math.min(92,g[2]*l));wm[sy*CH+px]=0;continue;}P1(px,sy,Math.min(255,C[o]*q[0]),Math.min(255,C[o+1]*q[1]),Math.min(255,C[o+2]*q[2]));wm[sy*CH+px]=0;}}}
        if(fc===0)stp=way===1?3:sft?Math.min(27,len+(len>7?9:2)):9;}
      else if(stp>0){if(sy>=0&&sy<CH){if(sft&&way!==1){const l=t3Lf(x0*32+px+40,z0*32+sy)*9,k=l<stp-14?1:l<stp-3?2:0;if(k){const o=(sy*CH+px)*4;D[o]*=k===1?.6:.8;D[o+1]*=k===1?.7:.87;D[o+2]*=k===1?.76:.92;}}else mul(px,sy,1-.05*stp);}stp--;}}}
  if(lay)for(let a=Math.floor((x0*32-16)/9);a*9<x0*32+CH+16;a++){const wx=a*9+(hash(a,77)*5|0),X=wx-x0*32+MG;for(let py=1;py<H;py++){const d=L[(py-1)*W+X]-L[py*W+X];if(d<=0)continue;const x=wx/32,z=Z0+py/32,wy=z0*32+py-UP;if(!t3Soft(x,z-.5)||ramp(x,z)||!wide(X,py)&&!kept(X,py))continue;const ed=x=>{const X=x-x0*32+MG;if(X<1||X>=W)return null;for(const q of T3NR){const y=py+q;if(y>0&&y<H&&L[(y-1)*W+X]>L[y*W+X])return q;}return null;};lay('hang',t3Pick('hang',hash(wx,py)),wx,wy,3,ed);const ln=low3(X,py,wx,Math.round(d*.62*32)),h=hash(a,py+3);const sp=t3Vn(wx/30+3,z0+py/90)>.56?.5:.1;if(ln&&h<sp)lay('spill',t3Pick('spill',h/sp),wx,wy+ln+1,3);else if(ln&&h>.84)lay('sprig',hash(wx+1,py)*14|0,wx+4,wy+ln+5,3);}}
  // the sides: a bank of turf seen from its edge. Its far side lies in shade, deep under the lip and thinning into single blades at its foot; the side that
  // looks to the light has only a narrow shade; the turf above hangs over it in drawn fringe. Toward a way that climbs it the bank gets lower and ends in nothing
  const TA=new Float32Array((N+3)*(N+3));for(let j=0;j<N+3;j++)for(let i=0;i<N+3;i++){let m=9;for(let b=-5;b<=5;b++)for(let a=-5;a<=5;a++){const d=Math.hypot(a,b);if(d<m&&t3At(T3.can,x0+i-1+a,z0+j-1+b,0))m=d;}const t=Math.max(0,Math.min(1,(m-.6)/2.6));TA[j*(N+3)+i]=t*t*(3-2*t);}
  const low=(px,py)=>{const X=px/32+1,Y=py/32+1,i=Math.max(0,Math.min(N+1,X|0)),j=Math.max(0,Math.min(N+1,Y|0)),u=X-i,v=Y-j,q=j*(N+3)+i;return (TA[q]*(1-u)+TA[q+1]*u)*(1-v)+(TA[q+N+3]*(1-u)+TA[q+N+4]*u)*v;};
  for(let py=0;py<CH;py++){const Y=(py+UP)*W,wy=z0*32+py;let any=0;for(let X=1;X<W;X++)if(L[Y+X]!==L[Y+X-1]){any=1;break;}if(!any)continue;
    const rg=(hash(wy>>1,41)*7|0)+(hash(wy>>2,43)*5|0)-5;for(let a=0,b;a<W;a=b){const h=L[Y+a];b=a+1;while(b<W&&L[Y+b]===h)b++;const hl=a?L[Y+a-1]:h,hr=b<W?L[Y+b]:h;if(hl===h&&hr===h)continue;
      for(let X=Math.max(a,MG);X<Math.min(b,MG+CH);X++){const e=hl>h?X-a+1:99,o=hr>h?b-X:99,px=X-MG;if(e>30&&o>30&&!(hl<h&&X===a)&&!(hr<h&&X===b-1)||FM[py*CH+px])continue;const t=low(px,py);
        if(e>30&&o>30){if(t>.3)mul(px,py,1+.09*t);continue;}if(t<.04||t3At(T3.can,x0+px/32,z0+py/32,0))continue;const n=t3Vn((x0*32+px)/60+7,wy/34)*9;
        const wx=x0*32+px,cr=t3Cr(wx,wy),lf=t3Lf(wx+40,wy);
        // (broken earth in a narrow strip, then leafy shade: deep on the side away from the light)
        if(e<=o){const w=(5+n*.45)*t;if(t>.82&&e<=w-cr*3){const c=T3G.BK[e<2?0:cr>.7?2:1];P1(px,py,c[0],c[1],c[2]);}else if(e-w<(7+n*.8)*t&&lf*1.1>(e-w)/((7+n*.8)*t+.01)-.25){const o=(py*CH+px)*4;D[o]*=.68;D[o+1]*=.76;D[o+2]*=.86;}}
        else{const w=(3+n*.3)*t;if(o-w<4*t&&lf>.5){const o=(py*CH+px)*4;D[o]*=.8;D[o+1]*=.85;D[o+2]*=.92;}}}}}
  if(lay)for(let b=Math.floor((z0*32-12)/9);b*9<z0*32+CH+12;b++){const wy=b*9+(hash(b,57)*6|0),Y=(wy-z0*32+UP)*W;for(let px=-14;px<CH+14;px++){const X=px+MG,a=L[Y+X-1],c=L[Y+X];if(a===c)continue;
      if(low(px,wy-z0*32)<.3||face(X+(a>c?2:-3),wy-z0*32+UP))continue;const wx=x0*32+px;if(a>c)lay('west',(hash(wx>>2,wy)*16|0)%16,wx,wy,2);else lay('east',(hash(wx>>2,wy+3)*16|0)%16,wx,wy,2);}}}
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
// the No. 9's line on the rim: sleepers square to it, two rails. t3Bend: a line whose corners are rounded, from r paces before one to r paces after it
function t3Bend(P,r){const n=P.length,o=[],shut=Math.hypot(P[0][0]-P[n-1][0],P[0][1]-P[n-1][1])<.1,at=(a,b,d)=>{const l=Math.hypot(b[0]-a[0],b[1]-a[1])||1,t=Math.min(.45,d/l);return [a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t];};
  const turn=(a,b,c)=>{const p=at(b,a,r),q=at(b,c,r);for(let i=0;i<=12;i++){const t=i/12,u=1-t;o.push([p[0]*u*u+2*b[0]*u*t+q[0]*t*t,p[1]*u*u+2*b[1]*u*t+q[1]*t*t]);}};
  if(!shut)o.push(P[0].slice());for(let i=shut?0:1;i<n-1;i++)turn(i?P[i-1]:P[n-2],P[i],P[i+1]);o.push(shut?o[0].slice():P[n-1].slice());return o;}
function t3RailPts(P){if(P.rl)return P.rl;const o=[];let c=.21;for(let i=0;i+1<P.length;i++){const a=P[i],b=P[i+1],L=Math.hypot(b[0]-a[0],b[1]-a[1]);if(L<1e-6)continue;for(;c<L;c+=.42)o.push([a[0]+(b[0]-a[0])*c/L,a[1]+(b[1]-a[1])*c/L]);c-=L;}
  for(let i=0;i<o.length;i++){const a=o[Math.max(0,i-2)],b=o[Math.min(o.length-1,i+2)],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1;o[i][2]=(b[0]-a[0])/l;o[i][3]=(b[1]-a[1])/l;}return P.rl=o;}
function t3Rails(g,x0,z0,N){for(const [kd,P] of T3.ways){if(kd!=='rail')continue;const R=t3RailPts(P),inn=q=>q[0]>x0-2&&q[0]<x0+N+2&&q[1]>z0-2&&q[1]<z0+N+2;let any=0;
    for(let i=0;i<R.length;i++){const q=R[i];if(!inn(q))continue;any=1;const [x,z,ux,uz]=q,n=.8+hash(i,7)*.3;g.strokeStyle=`rgb(${74*n|0},${54*n|0},${40*n|0})`;g.lineWidth=5;g.beginPath();g.moveTo((x-uz*.85-x0)*32,(z+ux*.85-z0)*32);g.lineTo((x+uz*.85-x0)*32,(z-ux*.85-z0)*32);g.stroke();}
    if(any)for(const sd of [-1,1])for(const [w,col] of [[4,'#241e22'],[2,'#a8a6ac']]){g.strokeStyle=col;g.lineWidth=w;g.lineJoin='round';g.beginPath();let on=0;for(let i=0;i<R.length;i++){const q=R[i],k=inn(q)||i+1<R.length&&inn(R[i+1])||i>0&&inn(R[i-1]);if(!k){on=0;continue;}const X=(q[0]-q[3]*.5*sd-x0)*32,Y=(q[1]+q[2]*.5*sd-z0)*32;on?g.lineTo(X,Y):g.moveTo(X,Y);on=1;}g.stroke();}}}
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
// ---------------------------------------------------------------- the light on the ground by day (only the new game's, only outdoors)
// the drawn shadows some pieces bring with them (flat pictures, one to three steps): their rims cut in the ground's own leafy dashes, in the same tone as the sun's shadows below
function t3CutShade(n){const m=SPR[n],im=m&&IMG[m.src];if(!im||!im.width)return false;if(im.t3)return true;const w=im.width,h=im.height,c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(im,0,0);const I=g.getImageData(0,0,w,h),D=I.data,A=new Uint8Array(w*h),S_=new Uint32Array((w+1)*(h+1)),RX=Math.min(6,w/14|0),RY=Math.min(4,h/9|0);
  for(let i=0;i<w*h;i++)A[i]=D[i*4+3];D.fill(0);for(const v of [...new Set(A)].sort((a,b)=>a-b)){if(!v)continue;for(let y=0;y<h;y++)for(let x=0,r=0;x<w;x++){r+=A[y*w+x]>=v?1:0;S_[(y+1)*(w+1)+x+1]=S_[y*(w+1)+x+1]+r;}
    for(let y=0;y<h;y++)for(let x=0;x<w;x++){const a=Math.max(0,x-RX),b=Math.min(w,x+RX+1),e=Math.max(0,y-RY),f=Math.min(h,y+RY+1),q=(S_[f*(w+1)+b]-S_[e*(w+1)+b]-S_[f*(w+1)+a]+S_[e*(w+1)+a])/((RX*2+1)*(RY*2+1));if(q>.5+(t3Lf(x+v,y)-.5)*(RX>2?.62:.2)){const o=(y*w+x)*4;D[o]=10;D[o+1]=20;D[o+2]=14;D[o+3]=Math.min(255,v*1.2);}}}
  g.putImageData(I,0,0);c.t3=1;IMG[m.src]=c;if(typeof P3!=='undefined')delete P3.sun[n];return true;}
// the sun's shadows, drawn: a thing's outline ends in blades and small steps instead of a ruler's line, a tree's shade is one flat tone and not a blurred one,
// and there is a little green in it, so that grass in it stays grass and earth a warm dark brown
function t3Shade(){DX.still=1;   // no soft clouds' shadows: smudges on a drawn meadow
  let cut=null,n=0;{const _b=sunBegin;sunBegin=function(){if(!S.room&&(!cut||cut.length&&++n%40===0)&&t3GArt())cut=(cut||Object.keys(SPR).filter(k=>/^v3/.test(k)&&/_shadow(_\w+)?\.png$/.test(SPR[k].src||''))).filter(k=>!t3CutShade(k));return _b.apply(this,arguments);};}   // (as their pictures come in)
  const F=(c,al)=>{const w=c.width,h=c.height,k=document.createElement('canvas');k.width=w;k.height=h;const g=c.getContext('2d'),q=k.getContext('2d');let I;try{I=g.getImageData(0,0,w,h);}catch(e){return c;}const D=I.data,O=q.getImageData(0,0,w,h),Z=O.data;
    for(let y=0;y<h;y++){const up=1-y/h,sx_=up>.05?(hash(y>>4,7)*5|0)+(hash(y>>3,11)*4|0)-4:0;for(let x=0;x<w;x++){const b=(hash(x>>1,3)*7+hash(x>>3,5)*8)*up|0,X=x+sx_,Y=y-b;if(X<0||X>=w||Y<0||!D[(Y*w+X)*4+3])continue;const o=(y*w+x)*4;Z[o]=10;Z[o+1]=20;Z[o+2]=14;Z[o+3]=al;}}
    q.putImageData(O,0,0);return k;};
  {const _s=dxSil;dxSil=function(n){const k='s_'+n;if(DX.sil[k]||S.room)return _s.apply(this,arguments);const c=_s.apply(this,arguments);return c?DX.sil[k]=F(c,255):c;};}
  {const _s=dxSilSoft;dxSilSoft=function(n){if(S.room)return _s.apply(this,arguments);const k='st_'+n;if(DX.sil[k])return DX.sil[k];const b=dxSil(n);if(!b)return null;const c=document.createElement('canvas');c.width=b.width+8;c.height=b.height+8;const g=c.getContext('2d');g.globalAlpha=.8;g.drawImage(b,4,4);return DX.sil[k]=c;};}}
// no sun (a wet day, a grey hour, a slow phone): the soft shade a thing sits in, cut in leaf dashes too. k: which shape, a flat round one or the ground beside a building's wall
// (read, not created: mark3.js takes a created picture for a copy of whatever was read before it, and hung a stand-in's badge on the shade)
const T3CS={};function t3CastPic(k,w,h,al,poly){let c=T3CS[k];if(c)return c;const W=w+12,H=h+8,g0=document.createElement('canvas');g0.width=W;g0.height=H;const g=g0.getContext('2d'),I=g.getImageData(0,0,W,H),D=I.data,b=Math.min(9,2+h*.12);
  for(let y=0;y<H;y++)for(let x=0;x<W;x++){const X=x-5.5,Y=y-3.5,d=poly?poly(X,Y):(1-Math.hypot((X-w/2)/(w/2),(Y-h/2)/(h/2)))*h/2;if(d/b+.5>t3Lf(x+w,y+h)*.9+.05){const o=(y*W+x)*4;D[o]=10;D[o+1]=20;D[o+2]=14;D[o+3]=al;}}
  g.putImageData(I,0,0);return T3CS[k]=g0;}
function t3Cast(o,m,X,Y){if(!T3G.lf||o.kind==='anim'&&!o.grass&&!/^(reeds|fern)/.test(o.spr))return !!T3G.lf;const at=(k,w,h,al,x,y,p)=>{ctx2.drawImage(t3CastPic(k,w,h,al,p),Math.round(x)-6,Math.round(y)-4);return true;},rd=(rx,ry,dx,dy,al)=>at(rx+','+ry+','+al,rx*2|0,Math.max(4,ry*2|0),al,X+dx-rx,Y+dy-ry);
  if(o.kind==='anim')return rd(6,2,1,0,64);if(o.kind==='corn')return rd(8,3,2,0,76);if(o.kind==='bush')return rd(14,5,3,1,84);if(o.spr.startsWith('maple'))return rd(20,6,3,1,84);
  if(o.kind==='bld'){const f=m.foot||[-3,0,3,0],w=Math.round((f[2]-f[0])*PPM),h=Math.round(Math.min(64,m.fh*.42)),d=Math.round(h*.55);   // how deep inside the shade a pixel lies: right of the wall, under the line its eaves throw, and a strip along its foot
    return at('b'+w+','+h,w+d,h+5,100,X+f[0]*PPM,Y-h,(x,y)=>x<0||y>h+4?-9:x<=w?(y>h-3?4:-9):Math.min(w+d-x,(y-(x-w)*.8)*.78,h+5-y));}
  if(o.kind==='tree'||o.kind==='pine')return rd(o.kind==='pine'?17:22,7,8,2,100);const w=Math.round(Math.max(5,Math.min(26,m.fw*.42)));return rd(w,Math.max(2,Math.round(w*.32)),Math.round(w*.35),1,96);}
// the darkened rim of the picture: none by day, where it lay on the meadow like a smudge
const t3Vig=()=>V3.on&&V3N.on&&S.mode!=='title'?Math.max(.001,Math.round(nightK*8)/8*.55):.55;
