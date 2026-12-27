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
const VEH3={ask:{},later:['van','bread','cruiser','red_x'],d:null,im:{},sh:{},cv:{},lit:[],a:{}};
const veh3Cv=(k,w,h)=>{let c=VEH3.cv[k];if(!c||c.width!==w||c.height!==h){c=VEH3.cv[k]=document.createElement('canvas');c.width=w;c.height=h;c.g=c.getContext('2d');c.g.imageSmoothingEnabled=false;}return c;};
const veh3Turn=(M,yaw)=>((Math.round(yaw/360*M.n)%M.n)+M.n)%M.n;
// the plan of it laid on the ground, a little to the lower right, dark, with a softer edge one step wide (vehicles.py, shadow: the same sum)
function veh3Shadow(kind,t){const k=kind+t;if(VEH3.sh[k])return VEH3.sh[k];const M=VEH3.d[kind],[a,b,w]=M.plan,c=document.createElement('canvas');c.width=c.height=176;const g=c.getContext('2d'),I=g.createImageData(176,176),r=t/M.n*Math.PI*2,C=Math.cos(r),S_=Math.sin(r);
  for(let y=0;y<176;y++)for(let x=0;x<176;x++){const u=x+.5-93,v=(y+.5-111)/.75,p=Math.abs(u*C+v*S_-(a+b)/2)-(b-a)/2+9,q=Math.abs(v*C-u*S_)-w+9,d=g_=>Math.hypot(Math.max(0,p-g_),Math.max(0,q-g_))<=9;const A=d(-1)?.42:d(2)?.22:0;if(A){const o=(y*176+x)*4;I.data[o]=10;I.data[o+1]=14;I.data[o+2]=8;I.data[o+3]=Math.round(A*255);}}
  g.putImageData(I,0,0);return VEH3.sh[k]=c;}
function veh3Cell(g,im,q,X,Y){if(q)g.drawImage(im,q[0],q[1],q[2],q[3],X+q[4],Y+q[5],q[2],q[3]);}
function veh3Wheels(g,M,im,t,X,Y,o){const r=t/M.n*Math.PI*2,C=Math.cos(r),S_=Math.sin(r);if(Math.abs(C)<.2)return;   // (seen from an end: its tyres are in the body's picture, under the bumper)
  const st=Math.round((o.steer||0)/360*M.n);
  for(const [x,y,R,f,P] of M.wh.map(w=>[...w]).sort((a,b)=>(a[0]*S_+a[1]*C)-(b[0]*S_+b[1]*C))){const n=((t+(f?st:0)+(y>0?0:M.n/2))%M.n+M.n)%M.n,k=Math.floor((o.dist||0)/P*4),j=(((y>0?k:-k)%4)+4)%4;
    veh3Cell(g,im,M.c['w'+j][n],X+Math.floor(x*C-y*S_),Y+Math.floor((x*S_+y*C)*.75-R));}}
const veh3Dir=(M,t)=>M.face?M.face[t]:['E','S','W','N'][Math.floor((t/M.n*360+45)/90)%4];
// the middle of the head from the feet in each of a figure's four pictures, hair left out (measured on the bare heads; all our people have it there): so it stays where it is when the picture changes
const VEH3_HEAD={E:[1,-35],S:[0,-35],W:[1,-35],N:[0,-35]};
function veh3Body(g,kind,X,Y,t,o){const M=VEH3.d[kind],im=VEH3.im[kind],c=M.c,up=Math.round(o.up||0),y=Y-up,ds=o.door&&o.door[1]>.02?(o.door[0]?'1':'0')+(o.door[1]>.6?1:0):'',dr=ds&&c['d'+ds]&&c['d'+ds][t]?ds:'';   // (a door on the far side stays hidden behind it)
  if(up)veh3Cell(g,im,c.u[t],X,y);veh3Cell(g,im,c.u[t],X,Y);veh3Wheels(g,M,im,t,X,Y,o);veh3Cell(g,im,c.b[t],X,y);if(o.load&&c.l)veh3Cell(g,im,c.l[t],X,y);
  if(o.head)veh3Cell(g,im,c.h[t],X,y);if(o.brake)veh3Cell(g,im,c.r[t],X,y);if(dr)veh3Cell(g,im,c['d'+dr][t],X,y);
  if(o.beacon!==undefined&&(o.beacon*1.3)%1<.5){const r=t/M.n*Math.PI*2,bx=X+Math.floor(5*Math.cos(r)),by=y+Math.floor(5*Math.sin(r)*.75)-64;g.fillStyle='rgba(255,190,90,.28)';g.fillRect(bx-7,by-3,14,8);g.fillRect(bx-5,by-5,10,12);g.fillStyle='#ffcb62';g.fillRect(bx-3,by-2,6,6);g.fillStyle='#fff0ae';g.fillRect(bx-2,by-1,3,3);}
  if(o.who){const S_=Math.sin(t/M.n*Math.PI*2),C=Math.cos(t/M.n*Math.PI*2),L=[['driver',0],['beside',1]].filter(q=>o.who[q[0]]).sort((a,b)=>(a[1]*2-1)*C-(b[1]*2-1)*C);
    for(const [n,i] of L){const e=M.seat[i][t],m=(dr?c['e'+i+dr]:c['g'+i])[t],d=veh3Dir(M,t),h=VEH3_HEAD[d];if(!e||!m)continue;const ex=e[0]-h[0]-56,ey=e[1]-h[1]-88,f=veh3Cv('f',112,112),G=f.g;   // (ex, ey: where the little picture's corner falls)
      G.globalCompositeOperation='source-over';G.clearRect(0,0,112,112);o.who[n](G,56,88,d);G.globalCompositeOperation='source-atop';G.fillStyle=dr?'rgba(16,12,18,.22)':'rgba(22,34,50,.34)';G.fillRect(0,0,112,112);
      G.globalCompositeOperation='destination-in';G.drawImage(im,m[0],m[1],m[2],m[3],m[4]-ex,m[5]-ey,m[2],m[3]);G.globalCompositeOperation='source-over';g.drawImage(f,X+ex,y+ey);}}}
// by night: the same thing in one piece, and the cold line of the moon along its upper left (the project's own rule: yard2_f.py, moon), for valley3.js's dark
function veh3Night(kind,X,Y,t,o){const k=[kind,t,o.load?1:0,o.head?1:0,o.door?o.door[0]+':'+(o.door[1]>.02?1:0)+(o.door[1]>.6?1:0):''].join(),K=VEH3.a;let q=K[k];
  if(!q){const ks=Object.keys(K);if(ks.length>14)delete K[ks[0]];const c=document.createElement('canvas'),e=document.createElement('canvas');c.width=c.height=e.width=e.height=176;const g=c.getContext('2d',{willReadFrequently:true}),G=e.getContext('2d');veh3Body(g,kind,88,110,t,Object.assign({},o,{who:null,up:0,steer:0,dist:0}));
    const A=g.getImageData(0,0,176,176).data,I=G.createImageData(176,176),on=(x,y)=>x>=0&&y>=0&&A[(y*176+x)*4+3]>0;for(let y=0;y<176;y++)for(let x=0;x<176;x++)if(on(x,y)){const a=!on(x,y-2)||!on(x,y-1)?105:!on(x-1,y)?58:0;if(a){const n=(y*176+x)*4;I.data[n]=96;I.data[n+1]=122;I.data[n+2]=176;I.data[n+3]=a;}}G.putImageData(I,0,0);q=K[k]={c,e};}
  V3N.L.push({im:q.c,u:0,v:0,fw:176,fh:176,X:X-88,Y:Y-110,w:176,h:176,c:1,f:0,e:q.e,a:1});}
function veh3Draw(g,kind,X,Y,o){X=Math.round(X);Y=Math.round(Y);o=o||{};const M=VEH3.d&&VEH3.d[kind],im=VEH3.im[kind];if(!M||!im){if(M)veh3Load(kind);return false;}const t=veh3Turn(M,o.yaw||0);
  if(o.shadow!==0)g.drawImage(veh3Shadow(kind,t),X-88,Y-110);veh3Body(g,kind,X,Y,t,o);if(typeof V3N!=='undefined'&&V3N.rec&&g===ctx2)veh3Night(kind,X,Y,t,o);if(o.head&&g===ctx2)VEH3.lit.push([X,Y,t/M.n*Math.PI*2,M]);return true;}
// somebody gets in: b seconds since they stood at the door. It opens, they step up, sit down, it shuts (1.25 s: story3.js). id: their sheet
const veh3Door=b=>b<.1||b>1.16?.3:b<1.2?1:0;
function veh3Board(g,kind,X,Y,yaw,side,id,b){const M=VEH3.d&&VEH3.d[kind],im=VEH3.im[kind];if(!M||!im||b>1.1)return;const t=veh3Turn(M,yaw),m=M.c['o'+side]&&M.c['o'+side][t];if(!m)return;const q=Math.max(0,Math.min(1,(b-.2)/.4)),cx=X+m[4]+m[2]/2+(Math.cos(yaw*Math.PI/180)<0?3:-3),fy=Y+m[5]+m[3];
  if(b<.6){drawSpr(id,Math.round(cx),Math.round(Y+28-q*11),b<.2?'idle':'walk','N',b<.2?0:frameOf(id,'walk',b),{ctx:g});return;}
  const f=veh3Cv('b',176,176),G=f.g,s=Math.min(1,(b-.6)/.35);G.globalCompositeOperation='source-over';G.clearRect(0,0,176,176);drawSpr(id,88+Math.round(cx-X),110+Math.round(fy-Y+2+s*12),'idle',s<.4?'N':veh3Dir(M,t),0,{ctx:G});G.globalCompositeOperation='destination-in';G.drawImage(im,m[0],m[1],m[2],m[3],88+m[4],110+m[5],m[2],m[3]);G.globalCompositeOperation='source-over';g.drawImage(f,X-88,Y-110);}
// a thing that only stands there is a picture like any other for whoever asks how big it is and where its foot is (the map's rule, tools/v3/lint_valley.js; who walks behind it)
function veh3Foot(kind){for(const n in VEH3.still||{}){const q=VEH3.still[n];if(q[0]!==kind||!SPR[n])continue;const c=document.createElement('canvas');c.width=c.height=176;const g=c.getContext('2d'),M=VEH3.d[kind];veh3Body(g,kind,88,110,veh3Turn(M,q[2]===undefined?180:q[2]),{});
  IMG['veh3:'+n]=c;Object.assign(SPR[n],{src:'veh3:'+n,fw:176,fh:176,ax:88,ay:110+q[1]});}}
// a sheet is fetched at the start, or (VEH3.later) when it is first asked for
function veh3Load(k){if(VEH3.ask[k])return;VEH3.ask[k]=1;img3('spr/v3/veh_'+k+'.png',im=>{VEH3.im[k]=im;veh3Foot(k);});}
const veh3Npc=id=>(g,x,y,d)=>drawSpr(id,x,y,'idle',d,0,{ctx:g});
// what it does by itself from picture to picture: how far it has rolled, how the bend turns its front wheels, whether it slows
function veh3Run(a,x,z,yaw,v){const q=a._v||(a._v={x,z,yaw,d:0,s:0,v,br:0});const dx=x-q.x,dz=z-q.z,L=Math.hypot(dx,dz);let w=yaw-q.yaw;while(w>180)w-=360;while(w<-180)w+=360;
  if(L>3){q.s=0;}else if(L>.004){const f=Math.cos(yaw*Math.PI/180)*dx+Math.sin(yaw*Math.PI/180)*dz;q.d+=(f<0?-L:L)*32;q.s+=(Math.max(-24,Math.min(24,Math.atan(w*Math.PI/180/L*2.4)*180/Math.PI))-q.s)*.2;}
  const T=performance.now();if(v<q.v-.004)q.br=T;q.x=x;q.z=z;q.yaw=yaw;q.v=v;q.on=T-q.br<260;return q;}
// the red car in a scene (cut3scenes.js, cut3Car): a, the scene's own piece, with its place, its turn and its pace. You are at the wheel unless you have got out
function veh3Car(g,x,y,t,C,a){const v=a.v||0,q=veh3Run(a,a.x,a.z,a.yaw,v),b=v>.5&&Math.floor(t*11)%5===0?1:0,you=C.act&&C.act.you;if(you)a._you=you;const Y=a._you,inside=Y&&(!you||!you.vis);
  // the door on the side you get out at stands open while you rise from the seat or sit down into it, and a moment after
  if(you&&you.vis&&you.rise){a._dr=C.t;a._ds=(you.z-a.z)*Math.cos(a.yaw*Math.PI/180)>0?1:0;}const w=a._dr===undefined?9:C.t-a._dr,door=a.door||(w>=0&&w<.5?[a._ds,w<.32?1:.4]:null);
  return veh3Draw(g,'red',x,y,{yaw:a.yaw,dist:q.d,steer:q.s,up:b-Math.round(a.by||0),brake:q.on||C.brk>0&&v>0,door,who:inside?{driver:(G,X,Y0,d)=>{const s=C.sh;cut3Who(G,Object.assign({},Y,{vis:true,dir:d,dd:null,rise:null,sh:false,pose:null,hold:null,walk:null}),X,Y0,C);}}:null});}
// Caitlyn's truck in the yard (story3.js, st3TruckDraw): T.in who sits in it, T.brd who is getting in, T.v its pace, T.on its engine
function veh3Truck(g,X,Y,T){X=Math.round(X);Y=Math.round(Y)-3;const v=T.v||0,yaw=T.yaw===undefined?180:T.yaw,q=T.x===undefined?{d:0,s:0}:veh3Run(T,T.x,T.z,yaw,v),I=T.in||{},B=Object.entries(T.brd||{})[0],up=T.on?(Math.sin(performance.now()/1000*30)>.3?1:0):0;
  const ok=veh3Draw(g,'coyle',X,Y,{yaw,dist:q.d,steer:q.s,up,load:T.load!==0,brake:q.on,head:typeof nightK!=='undefined'&&nightK>.3&&T.on,door:B?[0,veh3Door(B[1])]:null,who:{driver:I.mae?veh3Npc('mae'):null,beside:I.pip?veh3Npc('pip'):null}});
  if(ok&&B)veh3Board(g,'coyle',X,Y,yaw,0,B[0],B[1]);return ok;}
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
  {const _d=drawSpr;drawSpr=function(name,x,y,clip,dir,frame,o){const q=VEH3.still[name];if(q&&(veh3Draw(o&&o.ctx||ctx2,q[0],x,y-q[1],{yaw:q[2]!==undefined?q[2]:o&&o.flip&&q[1]<30?0:180})||!VEH3.none))return;return _d.apply(this,arguments);};}
  // the head lamps on the road before it, by night
  {const _b=lifeLight;lifeLight=function(t,L){const r=_b.apply(this,arguments),A=VEH3.lit.splice(0);if(!(L>.03))return r;for(const [X,Y,a,M] of A){const c=Math.cos(a),s=Math.sin(a);for(const e of [-20,20]){const x=X+c*58-s*e,y=Y+(s*58+c*e)*.75;if(s>-.35)glowAt(x,y-26,22,[255,232,180],.8*L);
      nightPool(lctx,x+c*66,y+s*50,64,.5*L,[[0,[255,232,186]],[.4,[255,214,150]],[1,[230,170,110]]],.7);}}return r;};}
}
