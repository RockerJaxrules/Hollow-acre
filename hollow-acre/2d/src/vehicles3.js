/* ================= vehicles3.js (?v3=1): whatever has wheels. One sheet each, spr/v3/veh_<kind>.png, cut from one solid model (tools/art2x/reset/vehicles.py and
   vehicles_f.py: python3 vehicles.py check | install), and one call that draws it, in play and in the scenes:
     veh3Draw(g,kind,X,Y,o)   X,Y: the ground under its middle. kind 'red' (yours), 'coyle' (Caitlyn's truck), 'tow' (Hollis's), 'van' (the mail van: nobody is seen in it), 'bread' (the bread truck, the same), 'cruiser' (the sheriff's). What only stands there, in 8 turns:
                               'sedan', 'wagon', 'coupe', the same three years after they gave out: '..._x', the tow truck up on a pew, 'red_x' (yours after it met a tree), 'cruiser_up' (the sheriff's on blocks). false while its sheet isn't there yet
       o.yaw    where its nose points: 0 right, 90 down the page, 180 left, 270 up         o.steer  the front wheels, degrees to its own right
       o.dist   px it has rolled (the wheels turn by it)                                   o.up     its body so many px up on its springs
       o.load   1: what lies on its bed                                                    o.head, o.brake   its lamps
       o.door   [side, 0..1]: side 1 its right, 0 its left (only where the nose looks right, down, left or up)
       o.beacon seconds: the amber lamp on the tow truck's roof goes round
       o.who    {driver:draw, beside:draw}: who is seen through the glass; draw(g,x,y,dir) paints them standing with their feet at x,y.
                A seat is one point in the car (veh.json, seat: the middle of the head at each turn). Nobody is moved to be seen better: one opening of a turn shows them where they sit (never the face in
                one window and the hair in the next), and what covers them covers them. vehicles.py check refuses a sheet in which a head leaps or is split
   Its picture: the ground's shadow, the arches' dark, the wheels, the body over them with holes at the arches, then what lies on it, its lamps, its doors.
   ================= */
const VEH3={ask:{},later:['cruiser','red_x'],d:null,im:{},sh:{},cv:{},lit:[],a:{},fine:{},shq:[],drv:{drive_in:[['red','in']],road_home:[['red','home']]}};
const veh3Cv=(k,w,h)=>{let c=VEH3.cv[k];if(!c||c.width!==w||c.height!==h){c=VEH3.cv[k]=document.createElement('canvas');c.width=w;c.height=h;c.g=c.getContext('2d');c.g.imageSmoothingEnabled=false;}return c;};
const veh3Turn=(M,yaw)=>((Math.round(yaw/360*M.n)%M.n)+M.n)%M.n;
// the plan of it laid on the ground, a little to the lower right, dark, with a softer edge one step wide (vehicles.py, shadow: the same sum)
// (of the fine turns only the last few are kept)
function veh3Shadow(kind,t,F){const k=kind+(F?F.p:'')+t;if(VEH3.sh[k])return VEH3.sh[k];const M=F||VEH3.d[kind],[a,b,w]=M.plan,c=F&&VEH3.shq.length>7?VEH3.sh[VEH3.shq[0]]:document.createElement('canvas');if(F){if(VEH3.shq.length>7)delete VEH3.sh[VEH3.shq.shift()];VEH3.shq.push(k);}c.width=c.height=176;const g=c.getContext('2d'),I=g.createImageData(176,176),r=t/M.n*Math.PI*2,C=Math.cos(r),S_=Math.sin(r);
  for(let y=0;y<176;y++)for(let x=0;x<176;x++){const u=x+.5-93,v=(y+.5-111)/.75,p=Math.abs(u*C+v*S_-(a+b)/2)-(b-a)/2+9,q=Math.abs(v*C-u*S_)-w+9,d=g_=>Math.hypot(Math.max(0,p-g_),Math.max(0,q-g_))<=9;const A=d(-1)?.42:d(2)?.22:0;if(A){const o=(y*176+x)*4;I.data[o]=10;I.data[o+1]=14;I.data[o+2]=8;I.data[o+3]=Math.round(A*255);}}
  g.putImageData(I,0,0);return VEH3.sh[k]=c;}
function veh3Cell(g,im,q,X,Y){if(q)g.drawImage(im,q[0],q[1],q[2],q[3],X+q[4],Y+q[5],q[2],q[3]);}
function veh3Wheels(g,M,im,t,X,Y,o){const r=t/M.n*Math.PI*2,C=Math.cos(r),S_=Math.sin(r);if(Math.abs(C)<.02)return;   // (seen from an end: its tyres are in the body's picture, under the bumper, and of a wheel only what stands out beside the body, which is closed there)
  const N=M.wn||M.n,t0=t/M.n*N,st=(o.steer||0)/360*N;
  for(const [x,y,R,f,P] of M.wh.map(w=>[...w]).sort((a,b)=>(a[0]*S_+a[1]*C)-(b[0]*S_+b[1]*C))){const n=(Math.round(t0+(f?st:0)+(y>0?0:N/2))%N+N)%N,k=Math.floor((o.dist||0)/P*4),j=(((y>0?k:-k)%4)+4)%4;
    veh3Cell(g,im,M.c['w'+j][n],X+Math.floor(x*C-y*S_),Y+Math.floor((x*S_+y*C)*.75-R));}}
const veh3Dir=(M,t)=>M.face?M.face[t]:['E','S','W','N'][Math.floor((t/M.n*360+45)/90)%4];
// the middle of the head from the feet in each of a figure's four pictures, hair left out (measured on the bare heads; all our people have it there): so it stays where it is when the picture changes
const VEH3_HEAD={E:[1,-35],S:[0,-35],W:[1,-35],N:[0,-35]};
function veh3Body(g,kind,X,Y,t,o,F){const M=F||VEH3.d[kind],im=F?F.im:VEH3.im[kind],c=M.c,up=Math.round(o.up||0),y=Y-up,ds=o.door&&o.door[1]>.02?(o.door[0]?'1':'0')+(o.door[1]>.6?1:0):'',dr=ds&&c['d'+ds]&&c['d'+ds][t]?ds:'';   // (a door on the far side stays hidden behind it)
  if(up)veh3Cell(g,im,c.u[t],X,y);veh3Cell(g,im,c.u[t],X,Y);veh3Wheels(g,M,im,t,X,Y,o);veh3Cell(g,im,c.b[t],X,y);if(o.load&&c.l)veh3Cell(g,im,c.l[t],X,y);
  if(o.head)veh3Cell(g,im,c.h[t],X,y);if(o.brake)veh3Cell(g,im,c.r[t],X,y);if(dr)veh3Cell(g,im,c['d'+dr][t],X,y);
  if(o.beacon!==undefined&&(o.beacon*1.3)%1<.5){const r=t/M.n*Math.PI*2,bx=X+Math.floor(5*Math.cos(r)),by=y+Math.floor(5*Math.sin(r)*.75)-64;g.fillStyle='rgba(255,190,90,.28)';g.fillRect(bx-7,by-3,14,8);g.fillRect(bx-5,by-5,10,12);g.fillStyle='#ffcb62';g.fillRect(bx-3,by-2,6,6);g.fillStyle='#fff0ae';g.fillRect(bx-2,by-1,3,3);}
  if(o.who){const S_=Math.sin(t/M.n*Math.PI*2),C=Math.cos(t/M.n*Math.PI*2),L=[['driver',0],['beside',1]].filter(q=>o.who[q[0]]).sort((a,b)=>(a[1]*2-1)*C-(b[1]*2-1)*C);
    for(const [n,i] of L){const e=M.seat[i][t],m=((dr?c['e'+i+dr]:c['g'+i])||{})[t],d=veh3Dir(M,t),h=VEH3_HEAD[d];if(!e||!m)continue;
      const ex=e[0]-h[0]-56,ey=e[1]-h[1]-88,f=veh3Cv('f',112,112),G=f.g;   // (ex, ey: where the little picture's corner falls)
      G.globalCompositeOperation='source-over';G.clearRect(0,0,112,112);o.who[n](G,56,88,d);G.globalCompositeOperation='source-atop';G.fillStyle=dr?'rgba(16,12,18,.22)':'rgba(22,34,50,.34)';G.fillRect(0,0,112,112);
      G.globalCompositeOperation='destination-in';G.drawImage(im,m[0],m[1],m[2],m[3],m[4]-ex,m[5]-ey,m[2],m[3]);G.globalCompositeOperation='source-over';g.drawImage(f,X+ex,y+ey);}}}
// by night: the same thing in one piece, and the cold line of the moon along its upper left (the project's own rule: yard2_f.py, moon), for valley3.js's dark
function veh3Night(kind,X,Y,t,o,F){const k=[kind,F?F.p:'',t,o.load?1:0,o.head?1:0,o.door?o.door[0]+':'+(o.door[1]>.02?1:0)+(o.door[1]>.6?1:0):''].join(),K=VEH3.a;let q=K[k];
  if(!q){const ks=Object.keys(K);if(ks.length>14)delete K[ks[0]];const c=document.createElement('canvas'),e=document.createElement('canvas');c.width=c.height=e.width=e.height=176;const g=c.getContext('2d',{willReadFrequently:true}),G=e.getContext('2d');veh3Body(g,kind,88,110,t,Object.assign({},o,{who:null,up:0,steer:0,dist:0}),F);
    const A=g.getImageData(0,0,176,176).data,I=G.createImageData(176,176),on=(x,y)=>x>=0&&y>=0&&A[(y*176+x)*4+3]>0;for(let y=0;y<176;y++)for(let x=0;x<176;x++)if(on(x,y)){const a=!on(x,y-2)||!on(x,y-1)?105:!on(x-1,y)?58:0;if(a){const n=(y*176+x)*4;I.data[n]=96;I.data[n+1]=122;I.data[n+2]=176;I.data[n+3]=a;}}G.putImageData(I,0,0);q=K[k]={c,e};}
  V3N.L.push({im:q.c,u:0,v:0,fw:176,fh:176,X:X-88,Y:Y-110,w:176,h:176,c:1,f:0,e:q.e,a:1});}
// the arcs that are driven in a scene, degree by degree: a sheet and a table of their own (veh_<kind>_<part>.png and .json: vehicles.py, FINE), fetched as that scene is asked for and let go when another one is, or none.
// Whoever needs what they don't hold (a lamp, a load, an open door), or an arc that isn't in them, gets the sheet of every day
function veh3Fine(kind,o){const F=VEH3.fine[kind];if(!F||!F.im||!F.n||o.head&&!F.c.h||!o.load!==!F.full||o.beacon!==undefined)return null;const t=veh3Turn(F,o.yaw||0),d=o.door&&o.door[1]>.02&&F.c['d'+(o.door[0]?1:0)+0];return F.c.b[t]&&(!(o.door&&o.door[1]>.02)||d&&d[t])?F:null;}
function veh3Get(k,p){const o=VEH3.fine[k];if(o){if(o.p===p)return;veh3Drop(k);}const F=VEH3.fine[k]={p,t:performance.now()},f='spr/v3/veh_'+k+'_'+p,im=new Image();im.onload=()=>{F.im=im;};im.onerror=()=>{F.no=1;};im.src=f+'.png';fetch(f+'.json?b='+BUILD_ID).then(r=>r.ok?r.json():null).then(d=>{if(d)Object.assign(F,d);else F.no=1;}).catch(()=>{F.no=1;});}
function veh3Drop(k){if(!VEH3.fine[k])return;delete VEH3.fine[k];for(const s of VEH3.shq.splice(0))delete VEH3.sh[s];}
function veh3Drv(id){const L=VEH3.drv[id]||[];for(const k in VEH3.fine)if(!L.some(q=>q[0]===k))veh3Drop(k);for(const [k,p] of L)veh3Get(k,p);}
// (a scene that drives waits for them under its black, four seconds at most)
const veh3Wants=()=>Object.values(VEH3.fine).some(F=>!F.no&&!(F.im&&F.n)&&performance.now()-F.t<4000);
function veh3Draw(g,kind,X,Y,o){X=Math.round(X);Y=Math.round(Y);o=o||{};const M=VEH3.d&&VEH3.d[kind],im=VEH3.im[kind];if(!M||!im){if(M)veh3Load(kind);return false;}const t=veh3Turn(M,o.yaw||0),F=veh3Fine(kind,o),u=F?veh3Turn(F,o.yaw||0):t;
  if(o.shadow!==0)g.drawImage(veh3Shadow(kind,u,F),X-88,Y-110);veh3Body(g,kind,X,Y,u,o,F);if(typeof V3N!=='undefined'&&V3N.rec&&g===ctx2)veh3Night(kind,X,Y,u,o,F);if(o.head&&g===ctx2)VEH3.lit.push([X,Y,t/M.n*Math.PI*2,M]);return true;}
// somebody gets in: b seconds since they stood at the door. It opens, they step up, sit down, it shuts (1.25 s: story3.js). id: their sheet
const veh3Door=b=>b<.1||b>1.16?.3:b<1.2?1:0;
function veh3Board(g,kind,X,Y,yaw,side,id,b,paint){const F=veh3Fine(kind,{yaw,door:[side,1]}),M=F||VEH3.d&&VEH3.d[kind],im=F?F.im:VEH3.im[kind];if(!M||!im||b>1.1)return;const t=veh3Turn(M,yaw),m=M.c['o'+side]&&M.c['o'+side][t];if(!m)return;const q=Math.max(0,Math.min(1,(b-.2)/.4)),cx=X+m[4]+m[2]/2+(Math.cos(yaw*Math.PI/180)<0?3:-3),fy=Y+m[5]+m[3];
  const who=paint||((G,x,y,w,d)=>drawSpr(id,x,y,w?'walk':'idle',d,w?frameOf(id,'walk',b):0,{ctx:G}));   // (paint: getting out, the same backwards: they face us)
  if(b<.6){who(g,Math.round(cx),Math.round(Y+28-q*11),b>=.2,paint?'S':'N');return;}
  const f=veh3Cv('b',176,176),G=f.g,s=Math.min(1,(b-.6)/.35);G.globalCompositeOperation='source-over';G.clearRect(0,0,176,176);who(G,88+Math.round(cx-X),110+Math.round(fy-Y+2+s*(paint?4:12)),false,s<.4?paint?'S':'N':veh3Dir(M,t));G.globalCompositeOperation='destination-in';G.drawImage(im,m[0],m[1],m[2],m[3],88+m[4],110+m[5],m[2],m[3]);G.globalCompositeOperation='source-over';g.drawImage(f,X-88,Y-110);}
// where somebody stands who has just got out at that door, px from the car's own place
function veh3Beside(kind,yaw,side){const F=veh3Fine(kind,{yaw,door:[side,1]}),M=F||VEH3.d&&VEH3.d[kind],m=M&&M.c['o'+side]&&M.c['o'+side][veh3Turn(M,yaw)],c=Math.cos(yaw*Math.PI/180)<0;return m?[Math.round(m[4]+m[2]/2+(c?3:-3)),28]:[c?-2:2,28];}
// a thing that only stands there is a picture like any other for whoever asks how big it is and where its foot is (the map's rule, tools/v3/lint_valley.js; who walks behind it)
function veh3Foot(kind){for(const n in VEH3.still||{}){const q=VEH3.still[n];if(q[0]!==kind||!SPR[n])continue;const c=document.createElement('canvas');c.width=c.height=176;const g=c.getContext('2d'),M=VEH3.d[kind];veh3Body(g,kind,88,110,veh3Turn(M,q[2]===undefined?180:q[2]),{});
  IMG['veh3:'+n]=c;Object.assign(SPR[n],{src:'veh3:'+n,fw:176,fh:176,ax:88,ay:110+q[1]});}}
// a sheet is fetched at the start, or (VEH3.later) when it is first asked for
function veh3Load(k){if(VEH3.ask[k])return;VEH3.ask[k]=1;img3('spr/v3/veh_'+k+'.png',im=>{VEH3.im[k]=im;veh3Foot(k);});}
const veh3Npc=id=>(g,x,y,d)=>drawSpr(id,x,y,'idle',d,0,{ctx:g});
// what it does by itself from picture to picture: how far it has rolled, how the bend turns its front wheels, whether it slows
function veh3Run(a,x,z,yaw,v){const q=a._v||(a._v={x,z,yaw,d:0,s:0,v,br:0});const dx=x-q.x,dz=z-q.z,L=Math.hypot(dx,dz);let w=yaw-q.yaw;while(w>180)w-=360;while(w<-180)w+=360;
  if(L>3){q.s=0;}else if(L>.004){const f=Math.cos(yaw*Math.PI/180)*dx+Math.sin(yaw*Math.PI/180)*dz;q.d+=(f<0?-L:L)*32;q.s+=(Math.max(-24,Math.min(24,Math.atan((f<0?-w:w)*Math.PI/180/L*2.4)*180/Math.PI))-q.s)*.2;}
  const T=performance.now();if(v<q.v-.004)q.br=T;q.x=x;q.z=z;q.yaw=yaw;q.v=v;q.on=T-q.br<260;return q;}
// the red car in a scene (cut3scenes.js, cut3Car): a, the scene's own piece, with its place, its turn and its pace. You are at the wheel unless you have got out
function veh3Car(g,x,y,t,C,a){const v=a.v||0,q=veh3Run(a,a.x,a.z/.75,a.yaw,v),b=v>.5&&Math.floor(t*11)%5===0?1:0,you=C.act&&C.act.you;if(you)a._you=you;const Y=a._you,inside=Y&&(!you||!you.vis);
  // the door on the side you get out at stands open while you rise from the seat or sit down into it, and a moment after
  if(you&&you.vis&&you.rise){a._dr=C.t;a._ds=(you.z-a.z)*Math.cos(a.yaw*Math.PI/180)>0?1:0;}const w=a._dr===undefined?9:C.t-a._dr,door=a.door||(w>=0&&w<.5?[a._ds,w<.32?1:.4]:null);
  // a.out: since when he is getting out at his own door, on the side we see (road_home): it opens, he rises from the seat and steps down beside it, it shuts
  const u=a.out===undefined?-1:C.t-a.out,man=(G,X,Y0,d,o)=>cut3Who(G,Object.assign({},Y,{vis:true,dir:d,dd:null,rise:null,sh:false,pose:null,hold:null,walk:null},o),X,Y0,C);
  const ok=veh3Draw(g,'red',x,y,{yaw:a.yaw,dist:q.d,steer:q.s,up:b-Math.round(a.by||0),brake:q.on||C.brk>0&&v>0,door:u>=0&&u<2.1?[0,u<.12||u>1.95?.3:1]:door,who:inside&&u<.4?{driver:(G,X,Y0,d)=>man(G,X,Y0,d)}:null});
  if(Y&&u>=.4&&!(you&&you.vis))veh3Board(g,'red',Math.round(x),Math.round(y),a.yaw,0,null,Math.max(0,1.1-(u-.4)),(G,X,Y0,w,d)=>man(G,X,Y0,d,w?{clip:'walk',st:u*9}:{clip:'idle'}));return ok;}
// Caitlyn's truck in the yard (story3.js, st3TruckDraw): T.in who sits in it, T.brd who is getting in, T.v its pace, T.on its engine
function veh3Truck(g,X,Y,T){X=Math.round(X);Y=Math.round(Y)-3;const v=T.v||0,yaw=T.yaw===undefined?180:T.yaw,q=T.x===undefined?{d:0,s:0}:veh3Run(T,T.x,T.z/.75,yaw,v),I=T.in||{},B=Object.entries(T.brd||{})[0],up=T.on?(Math.sin(performance.now()/1000*30)>.3?1:0):0;
  const ok=veh3Draw(g,'coyle',X,Y,{yaw,dist:q.d,steer:q.s,up,load:T.load!==0,brake:q.on,head:typeof nightK!=='undefined'&&nightK>.3&&T.on,door:B?[0,veh3Door(B[1])]:null,who:{driver:I.mae?veh3Npc('mae'):null,beside:I.pip?veh3Npc('pip'):null}});
  if(ok&&B)veh3Board(g,'coyle',X,Y,yaw,0,B[0],B[1]);return ok;}
// ---- the mail van and the bread truck come and go by the clock (decision 156). The mail van stands beside the post office, nose to the road, until four; it goes off to the left, and at five it is back.
// The bread truck stands beside Coyle's store on a Tuesday until half past eleven. Nobody is seen in either and nobody says who drives.
// One thing each, in one state: 'in' it stands there (a wall, that people's ways go round), 'wake' its engine turns over, 'out' it drives off, 'gone', 'back' it comes along the road, 'rev' it backs in between
// the houses. Where it is follows from the hour alone whenever the clock has leapt (a load, a new day, a scene, a skip): so there is one van, in one place. Once it is back it stays that day, even when the story holds the clock short of five. It is driven on whether you look or not, and goes
// only where no picture shows it. All its sums are done on the ground as the model lies there (z / .75: the drawings are cut that way), so the wheels roll and the nose turns as far as the way does
const VAN3={v:{},act:[],h:null,day:null,eng:null,
  k:{van:{x:133.35,z:18.95,wb:1.16,pl:[-59,62,25],a:128.4,on:h=>h<16||h>=17},bread:{x:121.4,z:18.85,wb:1.34,pl:[-68,63,27],on:h=>dow()===1&&h<11.5}}};
const van3Seen=(x,z,m)=>!S.room&&onScreen(x,z,m===undefined?130:m);
// the way out: straight down over the walk, round to the right, and on along the road's right-hand side to beyond its end; for the way back the same lane from the other end
function van3Way(k){const K=VAN3.k[k];if(K.p)return K;const R=T3.ways.find(w=>w[0]==='road')[1].slice().reverse(),off=(P,o)=>P.map((p,i)=>{const a=P[Math.max(0,i-1)],b=P[Math.min(P.length-1,i+1)],L=Math.hypot(b[0]-a[0],b[1]-a[1])||1;return [p[0]-(b[1]-a[1])/L*o,p[1]+(b[0]-a[0])/L*o];});
  let W=off(R,.8);const e=W[W.length-1],f=W[0];W.push([e[0]-22,e[1]]);W.unshift([f[0]+.01,f[1]]);for(let n=0;n<2;n++){const o=[W[0]];for(let i=0;i+1<W.length;i++){const a=W[i],b=W[i+1],L=Math.hypot(b[0]-a[0],b[1]-a[1]),q=Math.min(.25,2/L);o.push([a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q],[b[0]-(b[0]-a[0])*q,b[1]-(b[1]-a[1])*q]);}W=o;}
  const g=W.map(p=>[p[0],p[1]/.75]),zl=23.7/.75,r=2.7,o=[[K.x,K.z/.75-4],[K.x,zl-r]];for(let i=1;i<=14;i++){const t=i/14*Math.PI/2;o.push([K.x-r+r*Math.cos(t),zl-r+r*Math.sin(t)]);}
  const len=P=>{const L=[0];for(let i=1;i<P.length;i++)L.push(L[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));return L;};K.p=o.concat(g.filter(p=>p[0]<K.x-r-.3));K.L=len(K.p);K.s0=4;K.s1=K.L[1]-K.wb-.4;K.s2=K.L[15]+K.wb+.2;K.lane=g;K.laneL=len(g);return K;}
function van3At(P,L,s){let a=0,b=L.length-1;while(b-a>1){const m=a+b>>1;if(L[m]<=s)a=m;else b=m;}const u=(s-L[a])/((L[b]-L[a])||1);return [P[a][0]+(P[b][0]-P[a][0])*u,P[a][1]+(P[b][1]-P[a][1])*u];}
const van3S=(P,L,x)=>{for(let i=1;i<P.length;i++)if(P[i][0]<=x&&P[i-1][0]>=x&&P[i][0]!==P[i-1][0])return L[i-1]+(L[i]-L[i-1])*(P[i-1][0]-x)/(P[i-1][0]-P[i][0]);return L[L.length-1];};
// both axles stand on the line: its middle, and where its nose points
function van3Pose(V,s){const K=van3Way(V.k),P=V.lane?K.lane:K.p,L=V.lane?K.laneL:K.L,a=van3At(P,L,s-K.wb),b=van3At(P,L,s+K.wb);return {x:(a[0]+b[0])/2,v:(a[1]+b[1])/2,c:0,s:0,yaw:Math.atan2(b[1]-a[1],b[0]-a[0])*180/Math.PI,k:V.k};}
// how far somebody at x, z is from its side (less than nothing: under it)
function van3Far(q,x,z){const [a,b,w]=VAN3.k[q.k].pl,r=q.yaw*Math.PI/180,C=Math.cos(r),D=Math.sin(r),dx=x-q.x,dv=z/.75-q.v,u=Math.abs(dx*C+dv*D-(a+b)/64)-(b-a)/64,t=Math.abs(dv*C-dx*D)-w/32;return u>0||t>0?Math.hypot(Math.max(0,u),Math.max(0,t)):Math.max(u,t);}
// nobody can stand in it while it moves or waits: out by the nearest side. Townspeople who meet its nose or its tail step round it, to the side they're nearer to
function van3Out(V,p,r,side){if(p.x===undefined||p.x>=600||Math.abs(p.x-V.x)>3.4||Math.abs(p.z-V.z)>3)return false;const R=r+.06;if(van3Far(V,p.x,p.z)>=R)return false;const [a,b,w]=VAN3.k[V.k].pl,h=V.yaw*Math.PI/180,C=Math.cos(h),D=Math.sin(h),dx=p.x-V.x,dv=p.z/.75-V.v;
  let u=dx*C+dv*D-(a+b)/64,t=dv*C-dx*D;const hu=(b-a)/64+R,hw=w/32+R;if(hu-Math.abs(u)<hw-Math.abs(t)){u=u<0?-hu:hu;if(side)t+=(t<0?-1:1)*side;}else{t=t<0?-hw:hw;if(side)u+=(u<0?-1:1)*side;}u+=(a+b)/64;p.x=V.x+u*C-t*D;p.z=(V.v+t*C+u*D)*.75;return true;}
function van3Folk(){const L=[];if(!S.room)L.push([P.x,P.z,P]);for(const n of npcs)if(n.vis!==false&&n.x<600&&n.loc!=='v3off'&&n.loc!=='gone')L.push([n.x,n.z,n]);if(typeof WILD!=='undefined')for(const a of WILD)if(a.kind==='deer3'&&a.st!=='gone')L.push([a.x,a.z,a]);return L;}
// how far it may roll before somebody would be nearer than they are now and too near
function van3Free(V,d,look){V.who=null;if(!van3Seen(V.x,V.z,220))return 99;const F=van3Folk().map(f=>[van3Far(V,f[0],f[1]),f]).filter(f=>f[0]<look+2);if(!F.length)return 99;for(let s=.15;s<look;s+=.15){const q=van3Pose(V,V.s+d*s);for(const [d0,f] of F){const e=van3Far(q,f[0],f[1]);if(e<.55&&e<d0-.04){V.who=f[2];let a=s-.15,b=s;for(let i=0;i<5;i++){const m=(a+b)/2;if(van3Far(van3Pose(V,V.s+d*m),f[0],f[1])<.55)b=m;else a=m;}return a;}}}return 99;}
function van3Put(V,s,dt){const q=van3Pose(V,s);V.s=s;V.x=q.x;V.v=q.v;V.z=q.v*.75;V.yaw=q.yaw;if(dt!==undefined)V.r=veh3Run(V,V.x,V.v,V.yaw,Math.abs(V.sp));}
function van3Wall(V,on){if(!V.w){const K=VAN3.k[V.k],[a,b,w]=K.pl;V.w=K.w||(K.w={x0:K.x-w/32,z0:K.z+a/32*.75,x1:K.x+w/32,z1:K.z+b/32*.75});}const i=rects.indexOf(V.w);if(on===(i>=0))return;if(on)rects.push(V.w);else rects.splice(i,1);VAL3.gen=(VAL3.gen|0)+1;}
function van3Set(k,on){const V=VAN3.v[k]||(VAN3.v[k]={k});van3Way(k);V.lane=0;V.sp=0;V.t=0;V.hn=0;V.wait=0;V.st=on?'in':'gone';if(on)van3Put(V,VAN3.k[k].s0);van3Wall(V,on);}
// the hoot, and the engine: softer with the way to it, softer still through a wall. It dies away by itself when nobody has asked for it for a moment (a menu, a scene)
function van3Near(V){const o=S.room&&ROOMS[S.room]&&ROOMS[S.room].out,x=S.room?o?o.x:1e4:P.x,z=S.room?o?o.z:1e4:P.z,d=Math.hypot(V.x-x,V.z-z);return {v:Math.pow(clamp(1-d/19,0,1),1.7)*(S.room?.3:1),pan:clamp((V.x-x)/12,-.8,.8)};}
function van3Hoot(V){const q=van3Near(V);if(q.v>.02){A.tone(370,.34,'square',.05*q.v,{filter:['lowpass',1100],a:.02,pan:q.pan});A.tone(466,.34,'square',.04*q.v,{filter:['lowpass',1100],a:.02,pan:q.pan});}VAN3.hoots=(VAN3.hoots||0)+1;}
function van3Hum(V){if(!A.ok)return;const c=A.ctx,q=V&&van3Near(V);let e=VAN3.eng;if(!q||q.v<.004){if(e){VAN3.eng=null;e.g.gain.cancelScheduledValues(c.currentTime);e.g.gain.setTargetAtTime(0,c.currentTime,.2);setTimeout(()=>{for(const o of e.o)try{o.stop();}catch(_){}},1200);}return;}
  if(!e){const g=c.createGain(),f=c.createBiquadFilter(),p=c.createStereoPanner?c.createStereoPanner():null;g.gain.value=0;f.type='lowpass';f.frequency.value=210;f.connect(g);if(p){g.connect(p);p.connect(A.master);}else g.connect(A.master);const o=[[ 'sawtooth',41,1],['square',82.7,.28],['sine',20.6,.8]].map(([t,h,v])=>{const o=c.createOscillator(),a=c.createGain();o.type=t;o.frequency.value=h;o.h=h;a.gain.value=v;o.connect(a);a.connect(f);o.start();return o;});e=VAN3.eng={g,f,p,o};}
  const t=c.currentTime,w=1+Math.abs(V.sp)*.13;for(const o of e.o)o.frequency.setTargetAtTime(o.h*w,t,.12);e.f.frequency.setTargetAtTime(170+q.v*160,t,.1);if(e.p)e.p.pan.setTargetAtTime(q.pan,t,.1);e.g.gain.cancelScheduledValues(t);e.g.gain.setTargetAtTime(.085*q.v,t,.12);e.g.gain.setTargetAtTime(0,t+.3,.15);}
// one step of it: d forward or back, cap the pace it would like here. It hoots at you as soon as you make it stand; at anybody else only when they stay there: whoever is walking by is out of its way in a moment (it hooted at them too, and then again at you)
function van3Roll(V,dt,d,cap){const B=2.2,v0=Math.abs(V.sp),f=van3Free(V,d,v0*v0/(2*B)+1.3);let v=Math.min(cap,v0+dt*1.7);if(f<90)v=Math.min(v,Math.sqrt(2*B*Math.max(0,f-.3)));v=Math.max(v,Math.min(cap,v0-dt*7));if(f<90)v=Math.min(v,Math.sqrt(14*Math.max(0,f-.05)));if(v<.03&&f<.45)v=0;
  V.sp=d*v;if(f<90&&!v){V.wait+=dt;const n=V.who,go=n&&n!==P&&n.wk&&n.wk.way&&n.wk.way.length;if(!V.hn&&!go&&V.wait>(n===P?.3:1.4)){V.hn=1;van3Hoot(V);}if(V.wait>1.4&&V.who)van3Ask(V,V.who);}else{V.wait=0;if(V.hn&&f>90&&(V.hn+=v*dt)>2.5)V.hn=0;}
  van3Put(V,V.s+V.sp*dt,dt);}
// who only stands in its way (not you) is asked to stand aside: a townsperson steps off to the side, a deer runs
function van3Ask(V,n){if(n===P)return;if(n.kind==='deer3'){if(typeof deer3Off==='function'&&n.st!=='flee')deer3Off(n,'flee');return;}const c=ST3.cast[n.def.id],K=n.wk;if(c||!K||K.way&&K.way.length||talkingTo===n)return;const h=V.yaw*Math.PI/180,t=(n.z/.75-V.v)*Math.cos(h)-(n.x-V.x)*Math.sin(h),m=(t<0?-1:1)*(1.75-Math.abs(t)),x=n.x-m*Math.sin(h),z=n.z+m*Math.cos(h)*.75;K.way=[[x,z,0]];K.t={k:K.k,x,z};n.waitT=6;}
function van3Tick(dt){const A3=VAN3;if(!st3Has()){if(A3.day!==-1){for(const k in A3.k)van3Set(k,false);A3.day=-1;A3.act.length=0;van3Hum(null);}return;}
  if(!VEH3.d)return;const h=S.hour,re=A3.day!==S.day||A3.re||A3.h===null||Math.abs(h-A3.h)>.05;A3.day=S.day;A3.h=h;A3.re=0;
  if(re)for(const k in A3.k){const V=A3.v[k];if(V&&(V.home!==S.day||h<16))V.home=0;van3Set(k,A3.k[k].on(h)||!!(V&&V.home));}
  for(const k in A3.k){const V=A3.v[k],K=A3.k[k];V.t+=dt;if(V.st==='in'||V.st==='gone')veh3Drop(k);else veh3Get(k,'play');   // (while it drives, in small turns)
    if(V.st==='in'){if(!K.on(h)&&V.home!==S.day){V.st='wake';V.t=0;V.key=0;van3Wall(V,false);}}
    else if(V.st==='wake'){if(V.t>.5&&!V.key){V.key=1;const q=van3Near(V);if(q.v>.02)A.tone(58,1,'sawtooth',.11*q.v,{slide:88,filter:['lowpass',300],pan:q.pan});}if(V.t>1.9){V.st='out';V.t=0;}}
    else if(V.st==='out'){van3Roll(V,dt,1,V.s<K.s2?1.75:3.75);if(!van3Seen(V.x,V.z)&&(V.s>75||h>=16.35||V.s>K.L[K.L.length-1]-6||k==='bread'&&h>=11.95)){V.st='gone';V.sp=0;}V.s=Math.min(V.s,K.L[K.L.length-1]-4);}
    else if(V.st==='gone'){if(k==='van'&&h>=16.38){const x=[166,172,178,184,189,160,154,148,143].find(x=>!van3Seen(x,23.7,150));V.lane=1;V.sp=0;V.hn=V.wait=0;V._v=null;van3Put(V,van3S(K.lane,K.laneL,x));V.sp=3.75;V.st='back';V.t=0;}}
    else if(V.st==='back'){const e=van3S(K.lane,K.laneL,K.a)-V.s;if(e>.02)van3Roll(V,dt,1,Math.min(3.75,Math.max(.12,Math.sqrt(2*1.5*e))));else{V.sp=0;van3Put(V,V.s,dt);if(!V.at){V.at=1;V.t=0;}if(V.t>.8){V.at=0;V.lane=0;V.st='rev';van3Put(V,van3S(K.p,K.L,V.x),dt);}}}
    else if(V.st==='rev'){const e=V.s-K.s0;if(e>.015)van3Roll(V,dt,-1,Math.min(1.45,Math.max(.1,Math.sqrt(2*.9*e))));else{V.sp=0;if(!V.at){V.at=1;V.t=0;}if(V.t>.7){V.at=0;V.home=S.day;van3Set(k,true);}}}
    if((V.st==='back'||V.st==='rev')&&h>=17&&!van3Seen(V.x,V.z,200)&&!van3Seen(K.x,K.z,200)){V.home=S.day;van3Set(k,true);}}
  A3.act=Object.values(A3.v).filter(V=>V.st!=='in'&&V.st!=='gone');const L=A3.act.filter(V=>V.st!=='wake'||V.key);van3Hum(L.sort((a,b)=>van3Near(b).v-van3Near(a).v)[0]||null);
  if(A3.act.length&&!S.room)for(const n of npcs)if(n.vis!==false&&n.x<600)for(const V of A3.act){const c=ST3.cast[n.def.id],q=c||n;if(van3Out(V,q,.3,dt*1.1)&&c){n.x=c.x;n.z=c.z;}}}
// its place in the picture runs by whole points, and by the same number of them from picture to picture as long as that is true to within a point
function van3Px(V){const X=V.x*32,Z=V.z*32,g=(a,q)=>{if(!q||Math.abs(a-q[0])>40)return [Math.round(a),0];const d=a-q[0],n=Math.abs(q[1])>1&&Math.abs(d-q[1])<=.8?q[1]:Math.abs(d)<.55?0:Math.round(d);return [q[0]+n,n];};if(V.px&&V.px[2]===X&&V.px[3]===Z)return V.px;const x=g(X,V.px&&V.px[0]),z=g(Z,V.px&&V.px[1]);return V.px=[x,z,X,Z];}
function van3Draw(V){const p=van3Px(V),o=V.r||{d:0,s:0},mv=V.st!=='in',up=V.st==='wake'&&V.key&&V.t<1.1&&Math.floor(V.t*11)%2?1:0;veh3Draw(ctx2,V.k,p[0][0]-cam.px+(VW>>1),p[1][0]-cam.pz+Math.round(VH*.56),{yaw:V.yaw,dist:o.d,steer:mv?o.s:0,up,brake:mv&&(o.on||V.st==='back'&&V.at),head:mv&&(V.st!=='wake'||V.key)&&(nightK>.25||raining())});}
if(V3.on){
  fetch('spr/v3/veh.json?b='+BUILD_ID).then(r=>r.ok?r.json():null).then(d=>{if(!d){VEH3.none=1;return;}VEH3.d=d;for(const k in d)if(!VEH3.later.includes(k))veh3Load(k);}).catch(()=>{VEH3.none=1;});
  // both old red cars, wherever they are still asked for by name (while the sheets are on their way nothing is drawn: never the old one for a moment, then the new)
  {const _d=drawSpr;drawSpr=function(name,x,y,clip,dir,frame,o){if(name==='car_east'||name==='st37_car_clean'){const W=o&&o.flip,q=name==='car_east'&&clip==='yaw'?((frame|0)-4)*9:0;if(veh3Draw(o&&o.ctx||ctx2,'red',x,y,{yaw:W?180-q:q})||!VEH3.none)return;}return _d.apply(this,arguments);};}
  // the red car's old wrecks, and the old one that was mended: the same model, crushed, or whole again
  {const _d=drawSpr;drawSpr=function(name,x,y,clip,dir,frame,o){const k=/^(car_wreck(_n)?|st37_car_s\d.*)$/.test(name)?'red_x':/^(st37_)?car_beaten$/.test(name)?'red':0;if(k&&(veh3Draw(o&&o.ctx||ctx2,k,x,y,{yaw:o&&o.flip?180:0})||!VEH3.none))return;return _d.apply(this,arguments);};}
  // the cars that gave out by the roads, and the tow truck before the garage: the places they stand in are regions.js's, newtown.js's and valley3.js's; y: their near side
  VEH3.still={rg_car_a:['sedan_x',20],rg_car_b:['wagon_x',20],rg_car_c:['coupe_x',20],v3_towtruck:['tow_up_boots',30],v3_towtruck_alone:['tow_up',30],v3_ga_cruiser:['cruiser_up',20,180],v3_ga_cruiser_n:['cruiser_up',20,180],in_carlift:['cruiser_up',20,180]};
  // three that are only parked, in town: [picture, kind, where its nose points, x, z of its near side, its wall: half its width, its depth]
  VEH3.park=[['v3_parked_sedan','sedan',180,183.4,-31,2,1.3],['v3_parked_wagon','wagon',0,221.6,32,2,1.3],['v3_parked_coupe','coupe',180,100.6,25.4,2,1.3]];   // across the path from the churchyard's gate; beside the inn; beside Hollis's forecourt, waiting its turn
  for(const [n,k,yaw,,,,dp] of VEH3.park){VEH3.still[n]=[k,yaw%180?Math.round(dp*16):20,yaw];SPR[n]={src:'veh3:'+n,fw:176,fh:176,ax:88,ay:110+VEH3.still[n][1],foot:[0,0,0,0]};}
  {const _s=val3Street2;val3Street2=function(){const q=_s.apply(this,arguments);for(const [n,,,x,z,w,dp] of VEH3.park){val3Obj(n,x,z,{noCol:1});addRect(x-w,z-dp,x+w,z);}return q;};}
  // the van and the bread truck: their ground is kept clear when the valley is made, and is a wall only while they stand on it
  {const _s=val3Street2;val3Street2=function(){const q=_s.apply(this,arguments);for(const k in VAN3.k)van3Wall({k},true);return q;};}
  {const _u=update;update=function(dt){const r=_u.apply(this,arguments);if(typeof CUT3!=='undefined'&&CUT3.cur){VAN3.re=1;VAN3.act.length=0;}else veh3Drop('red');if(typeof CUT3!=='undefined'&&CUT3.cur){}else if(S.mode==='play'&&!S.paused){VAN3.dt=dt;van3Tick(dt);}return r;};}
  {const _c=collide;collide=function(p,r){const q=_c.apply(this,arguments);if(VAN3.act.length&&!(p===P&&S.room)&&!(typeof CUT3!=='undefined'&&CUT3.cur))for(const V of VAN3.act)van3Out(V,p,r||.3,p.def?(VAN3.dt||.016)*1.3:0);return q;};}
  if(typeof cut3Play==='function'){const _p=cut3Play;cut3Play=function(id){VAN3.re=1;if(!CUT3.cur)veh3Drv(id);return _p.apply(this,arguments);};}
  if(typeof cut3Open==='function'){const _o=cut3Open;cut3Open=function(C){if(CUT3.cur===C&&VEH3.drv[C.id]){veh3Drv(C.id);if(veh3Wants()&&(C.w3=(C.w3||0)+1)<240)return;}return _o.apply(this,arguments);};}   // (it is asked again at the next step: four seconds of the clock or of steps, whichever is over first)
  // in a scene out in the valley they stand where the scene's own hour has them, or not at all, from its first picture to its last
  {const _l=lifeDrawables;lifeDrawables=function(D){_l.apply(this,arguments);if(S.room||!VEH3.d||!st3Has())return;const C=typeof CUT3!=='undefined'&&CUT3.cur;
    for(const k in VAN3.v){const V=VAN3.v[k],K=VAN3.k[k];if(C&&(C.van3||C.phase==='play')){const w=C.van3||(C.van3={});if(w[k]===undefined)w[k]=K.on(S.hour);if(w[k]&&onScreen(K.x,K.z,150))D.push({z:K.z+.3,mind:1,draw(){veh3Draw(ctx2,k,sx(K.x),sz(K.z),{yaw:90});}});}
      else if(V.st!=='gone'&&onScreen(V.x,V.z,150))D.push({z:V.z+.3,mind:1,draw(){van3Draw(V);}});}};}
  {const _d=drawSpr;drawSpr=function(name,x,y,clip,dir,frame,o){const q=VEH3.still[name];if(q&&(veh3Draw(o&&o.ctx||ctx2,q[0],x,y-q[1],{yaw:q[2]!==undefined?q[2]:o&&o.flip&&q[1]<30?0:180})||!VEH3.none))return;return _d.apply(this,arguments);};}
  // the head lamps on the road before it, by night
  {const _b=lifeLight;lifeLight=function(t,L){const r=_b.apply(this,arguments),A=VEH3.lit.splice(0);if(!(L>.03))return r;for(const [X,Y,a,M] of A){const c=Math.cos(a),s=Math.sin(a);for(const e of [-20,20]){const x=X+c*58-s*e,y=Y+(s*58+c*e)*.75;if(s>-.35)glowAt(x,y-26,22,[255,232,180],.8*L);
      nightPool(lctx,x+c*66,y+s*50,64,.5*L,[[0,[255,232,186]],[.4,[255,214,150]],[1,[230,170,110]]],.7);}}return r;};}
}
