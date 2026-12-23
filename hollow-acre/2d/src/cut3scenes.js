/* ================= the scenes, behind ?v3=1 (docs/STORY_V2.md §10; the player and the shape of a scene: cut3.js). First the kit the sets are
   built with, then the sets, the painted wide shots and close-ups, and the scenes in the story's order. Every position is in paces from the
   scene's own [0,0]; the valley's mark `cut` puts that spot on the real ground. The bible's own lines are kept word for word; the rest are in
   the story part's voices (talk3.js). ================= */
// ---------------------------------------------------------------- the kit
const cut3Mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');g.imageSmoothingEnabled=false;c.g=g;return c;};
// a set's ground: the game's own ground pictures, one region over another. layers: [picture, f(x,z)], f more than 0 inside, about the paces in from
// its edge; the edges wander, and the lower one has a shade under it
function cut3Ground(w,h,x0,z0,base,layers,after){const W=w*PPM,Hh=h*PPM,c=cut3Mk(W,Hh),id=c.g.createImageData(W,Hh),D=id.data,B=texData(base),st=8,gw=(W>>3)+2,gh=(Hh>>3)+2;
  const T=layers.map(l=>texData(l[0])),V=layers.map(l=>{const a=new Float32Array(gw*gh);for(let j=0;j<gh;j++)for(let i=0;i<gw;i++)a[j*gw+i]=l[1](x0+i*st/PPM,z0+j*st/PPM);return a;});
  const bx=Math.round(x0*PPM),bz=Math.round(z0*PPM),md=v=>((v%TP)+TP)%TP;
  for(let y=0;y<Hh;y++){const j=y>>3,v=(y&7)/8,ty=md(bz+y);for(let x=0;x<W;x++){const i=x>>3,u=(x&7)/8,ti=(ty*TP+md(bx+x))*4;let q=B,k=1;const n=(jnoise(bx+x,bz+y)-.5)*.62;
      for(let l=0;l<V.length;l++){const a=V[l],o=j*gw+i,f=(a[o]*(1-u)+a[o+1]*u)*(1-v)+(a[o+gw]*(1-u)+a[o+gw+1]*u)*v+(layers[l][2]===0?0:n*(layers[l][2]||1));if(f>0){q=T[l]||q;k=f<.05?.62:f<.12?.84:1;}else if(f>-.05&&k===1&&layers[l][3])k=.8;}
      const o=(y*W+x)*4;D[o]=q[ti]*k;D[o+1]=q[ti+1]*k;D[o+2]=q[ti+2]*k;D[o+3]=255;}}
  c.g.putImageData(id,0,0);if(after)after(c.g,x=>Math.round((x-x0)*PPM),z=>Math.round((z-z0)*PPM));return c;}
const cut3Seg=(x,z,a,b)=>{const dx=b[0]-a[0],dz=b[1]-a[1],t=cut3Cl(((x-a[0])*dx+(z-a[1])*dz)/(dx*dx+dz*dz),0,1);return Math.hypot(x-a[0]-dx*t,z-a[1]-dz*t);};
const cut3Way=(pts,w)=>(x,z)=>{let d=99;for(let i=1;i<pts.length;i++)d=Math.min(d,cut3Seg(x,z,pts[i-1],pts[i]));return w-d;};
const cut3Box=(x0,z0,x1,z1)=>(x,z)=>Math.min(x-x0,x1-x,z-z0,z1-z);
// tufts, flowers and fallen leaves over the grass
function cut3Dress(g,X,Z,box,n,not,leaves){for(let i=0;i<n;i++){const x=box[0]+hash(i,41)*(box[2]-box[0]),z=box[1]+hash(i,43)*(box[3]-box[1]);if(not&&not(x,z))continue;const r=hash(i,47);
    if(leaves&&r<leaves)drawSpr('leaves_'+((hash(i,53)*4)|0),X(x),Z(z),null,null,0,{ctx:g});else{const v=r<.72?(hash(i,59)*3)|0:3+((hash(i,61)*5)|0),im=IMG[SPR.decor.src];if(im)g.drawImage(im,v*16,0,16,16,X(x)-8,Z(z)-8,16,16);}}}
const cut3P=(g,x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(x,y,w,h);};
// where the hand is, on today's figures: [x,y] from the feet, by the way they face
const CUT3_HAND={S:[8,-17],N:[8,-18],E:[4,-17],W:[-4,-17]};
const CUT3_H={
  // an open umbrella over the head: a black dome of eight panels, lit from the left, its rim scalloped, the handle down to the hand
  umbrella:{front(g,x,y,C,a){const bob=a.clip==='walk'?Math.abs(Math.floor(a.d*5.4)%4-2)>1?1:0:0,s=a.dir==='W'||a.um<0?-1:1,X=x+s*9,x0=x+s*3,Y=y-46-bob-(a.kid?-9:0);cut3P(g,X,Y,1,a.kid?18:26,'#2a2028');cut3P(g,X+1,Y,1,a.kid?18:26,'#6a5a50');
      const R=a.kid?17:20,Q=['#0c0a10','#181520','#25212e','#35303f','#4a4456'];for(let j=0;j<13;j++){const u=1-j/13,w=Math.round(R*Math.sqrt(1-u*u));for(let i=-w;i<=w;i++){const f=i/(w+.01),p=Math.abs(((f*2+4)%1)-.5);let k=2-(f*1.6)-(j-4)*.12+(p>.42?-1.2:0);if(f<-.2&&f>-.7&&j<6&&j>1)k+=1;if(j===12&&((i+80)%9)<2)continue;
          cut3P(g,x0+i,Y-12+j,1,1,Math.abs(i)===w||j===0?Q[0]:Q[cut3Cl(Math.round(k),0,4)]);}}cut3P(g,x0,Y-14,1,2,Q[0]);}},
  // a lit lantern hanging from the hand, swinging as he walks
  lantern:{on:true,at(a){const h=CUT3_HAND[a.dir],s=a.clip==='walk'?Math.sin(a.d*8.5)*2:0;return [h[0]+(a.dir==='E'?5:a.dir==='W'?-5:2)+s,h[1]+1];},
    draw(g,x,y,C,a){const [hx,hy]=CUT3_H.lantern.at(a),X=Math.round(x+hx),Y=Math.round(y+hy),on=a.lamp!==0;cut3P(g,X-1,Y,3,1,'#1a1410');cut3P(g,X-2,Y+1,1,3,'#1a1410');cut3P(g,X+2,Y+1,1,3,'#1a1410');cut3P(g,X-3,Y+3,7,2,'#2a2018');cut3P(g,X-3,Y+5,7,6,'#1a1410');cut3P(g,X-2,Y+5,5,6,on?'#ffb84a':'#3a3a44');if(on){cut3P(g,X-1,Y+6,3,4,'#ffe9a8');cut3P(g,X,Y+7,1,3,'#fffbe6');}cut3P(g,X-3,Y+11,7,2,'#2a2018');},
    back(g,x,y,C,a){if(a.dir==='N')this.draw(g,x,y,C,a);},front(g,x,y,C,a){if(a.dir!=='N')this.draw(g,x,y,C,a);},
    glow(C,a,t){if(a.lamp===0)return;const f=cut3Flick(t)*(a.lamp===undefined?1:a.lamp),[hx,hy]=this.at(a);cut3Glow(C,a.x+hx/PPM,a.z,-hy-8,20,[255,226,160],.95*f);cut3Glow(C,a.x+hx/PPM,a.z,4,118*(.97+.03*f),[255,176,92],.85*f);}},
  // a sheet of paper held up to read; an open book the same way
  paper:{front(g,x,y,C,a){const Y=y-24,s=a.dir==='N'?0:1;if(!s)return;const X=x+(a.dir==='E'?6:a.dir==='W'?-14:-5);cut3P(g,X-1,Y-1,11,13,'#3a2a1c');cut3P(g,X,Y,9,11,'#e8dcc0');cut3P(g,X,Y,9,1,'#fff6dc');for(let i=0;i<4;i++)cut3P(g,X+1,Y+2+i*2,i===3?4:7,1,'#8a7a64');cut3P(g,X+7,Y+1,2,10,'#d0c2a2');}},
  book:{front(g,x,y,C,a){if(a.dir==='N')return;const X=x-8,Y=y-25;cut3P(g,X-1,Y,18,10,'#1a0e0c');cut3P(g,X,Y+1,16,8,'#5a1e1a');cut3P(g,X+1,Y-1,7,9,'#e0d4b8');cut3P(g,X+8,Y-1,7,9,'#efe6cc');cut3P(g,X+7,Y,2,8,'#b8a888');for(let i=0;i<3;i++){cut3P(g,X+2,Y+1+i*2,5,1,'#8a7a64');cut3P(g,X+10,Y+1+i*2,4,1,'#8a7a64');}}},
  mug:{front(g,x,y,C,a){if(a.dir==='N')return;const h=CUT3_HAND[a.dir],X=x+h[0]-(a.dir==='S'?3:0),Y=y+h[1]-5;cut3P(g,X-2,Y,6,6,'#2a1a10');cut3P(g,X-1,Y+1,4,4,'#c8b898');cut3P(g,X-1,Y+1,4,1,'#5a3018');cut3P(g,X-1,Y+2,1,3,'#efe6d0');}},
  plate:{front(g,x,y,C,a){if(a.dir==='N')return;const X=x+(a.dir==='E'?7:a.dir==='W'?-7:0),Y=y-19;cut3P(g,X-6,Y,13,3,'#2a1a10');cut3P(g,X-5,Y,11,2,'#e8e0d0');cut3P(g,X-3,Y-3,7,3,'#a8642a');cut3P(g,X-2,Y-4,5,1,'#d89a4a');cut3P(g,X-3,Y-1,7,1,'#7a3a1a');}}
};
// a crow, seen from the side (crows.js), or from behind or in front
function cut3Crow(g,X,Y,p,d){if(p!=='N'&&p!=='S'){g.drawImage(crwCanvas(p,d<0),X-12,Y-17);return;}const Q=['#08060a','#1c1a24','#2e2c3a','#4a4a5e'];
  for(const [x,y,w,c] of [[-2,-13,4,0],[-3,-12,6,0],[-3,-11,6,0],[-4,-10,8,0],[-5,-9,10,0],[-5,-8,10,0],[-5,-7,10,0],[-5,-6,10,0],[-4,-5,8,0],[-4,-4,8,0],[-3,-3,6,0],[-2,-2,1,0],[1,-2,1,0],[-2,-12,4,1],[-2,-11,4,1],[-2,-10,4,1],[-4,-9,8,1],[-4,-8,8,1],[-4,-7,8,1],[-4,-6,8,1],[-3,-5,6,1],[-3,-4,6,1]])cut3P(g,X+x,Y+y,w,1,Q[c]);
  if(p==='N'){cut3P(g,X-4,Y-8,2,3,Q[2]);cut3P(g,X-1,Y-12,1,2,Q[2]);cut3P(g,X-1,Y-6,2,5,Q[0]);cut3P(g,X-1,Y-5,1,4,Q[2]);}else{cut3P(g,X-1,Y-11,2,2,'#5a5a64');cut3P(g,X-2,Y-12,1,1,'#c8c8d8');cut3P(g,X+1,Y-12,1,1,'#c8c8d8');cut3P(g,X-3,Y-8,2,2,Q[2]);}}
// crows going up off a place and away, each on its own beat
function cut3Flock(n,o){const L=[];for(let i=0;i<n;i++)L.push({x:o.x+(hash(i,71)-.5)*o.w,y:0,vx:(o.vx||0)+(hash(i,73)-.5)*5,vy:3.4+hash(i,79)*3.6,d:hash(i,83)*(o.spread||.5),ph:hash(i,89)*4});
  return {key:'flock',x:0,z:o.z,over:1,life:o.life||4.5,draw(g,X,Y,t,C,f){for(const c of L){const u=f.t-c.d;if(u<0){if(o.sit)cut3Crow(g,C.px(c.x),C.py(o.z)-(o.up||0),'perch',c.vx);continue;}const e=u*u*.5+u*.5,x=C.px(c.x+c.vx*u),y=C.py(o.z)-(o.up||0)-Math.round((c.vy*u+e*1.4)*PPM);if(y>-30)cut3Crow(g,x,y,crwFlap(f.t,c.ph),c.vx);}}};}

// ---------------------------------------------------------------- the churchyard. [0,0]: the foot of the grave
const CUT3_GR={x:0,z:-1.3,w:50,h:76};   // the grave: its middle in paces, its size in px
CUT3.sets.churchyard={x0:-15,z0:-14,bg:'#2c3a26',
  make(){const way=cut3Way([[-6.4,-5],[-5.4,-1.2],[-3,2.2],[.4,3.4],[1,12]],.95);return cut3Ground(30,26,-15,-14,'grass',[['dirt',way,1],['dirt',(x,z)=>Math.min(1.5-Math.abs(x-.2),1.9-Math.abs(z+1.2)),1.2]],(g,X,Z)=>{
      cut3Dress(g,X,Z,[-15,-5,15,12],230,(x,z)=>way(x,z)>-.3||(Math.abs(x)<2.2&&z>-3.6&&z<1),.4);
      // the grave itself, cut square into turned earth, and the earth out of it
      const G=CUT3_GR,x=X(G.x)-G.w/2,y=Z(G.z)-G.h/2;for(let i=0;i<420;i++){const a=hash(i,5)*6.28,r=hash(i,7);cut3P(g,Math.round(x+G.w/2+Math.cos(a)*(G.w*.5+r*15)),Math.round(y+G.h/2+Math.sin(a)*(G.h*.5+r*11)),2+(i%3),2,['#3a2416','#50341f','#6a4a2c','#2c1a10'][i&3]);}
      cut3P(g,x-3,y-3,G.w+6,G.h+6,'#2a1810');cut3P(g,x,y,G.w,G.h,'#0a0608');});},
  props:[{s:'church',x:-7.2,z:-5.1},{s:'maple_red',x:9.6,z:-5.6},{s:'oak_russet',x:-12.6,z:-2.6},{s:'deadtree',x:4.6,z:-6.3},{s:'maple_orange',x:13,z:-1},{s:'spruce_0',x:7.2,z:-7},{s:'spruce_1',x:11.6,z:-7.2},
    ...[0,1,2,3,4,5].map(i=>({s:i===2?'stonewall_b':'stonewall',x:.2+i*2.18,z:-4.5})),{s:'stonewall',x:13.3,z:-4.5},
    {s:'grave_1',x:-10,z:1.4},{s:'grave_0',x:-8,z:2.6},{s:'grave_2',x:-9.4,z:4.4},{s:'grave_3',x:5.9,z:1.9},{s:'grave_1',x:8.2,z:1.2},{s:'grave_2',x:7.3,z:3.9},{s:'grave_0',x:-5.8,z:4.9},{s:'grave_1',x:5,z:4.6},{s:'grave_1',x:9.9,z:3.2},{s:'grave_0',x:10.6,z:-1.8},
    {s:'maple_red',x:-9.6,z:8.4},{s:'oak_russet',x:8.6,z:8.8},
    // the heap, with a cloth thrown over half of it and the spades in it
    {x:6.6,z:-2.7,draw(g,x,y){cut3P(g,x+15,y-43,2,28,'#1a0e08');cut3P(g,x+14,y-43,2,28,'#8a6238');cut3P(g,x+11,y-45,8,3,'#5a3c22');
      for(let i=-46;i<=46;i++){const h=Math.round((20*Math.pow(Math.cos(i/46*1.5),.8)+4*Math.sin(i*.23)+3*Math.sin(i*.61+2))*(Math.abs(i)>43?.4:1)),b=Math.round(4*Math.cos(i/46*1.5));for(let j=-h;j<=b;j++){const n=hash(i>>1,(j+60)>>1),k=(j<-h+4?2:j<-h*.45?1:0)+(n>.75?1:n<.2?-1:0)-(i>22?1:0);cut3P(g,x+i,y+j,1,1,j===-h?'#24140c':['#2c1a10','#3a2416','#50341f','#6a4a2c','#80603a'][cut3Cl(1+k,0,4)]);}}}}],
  crows:[[1.1,'S'],[2,'E'],[3.35,'S'],[5.3,'W'],[6.1,'S'],[7.4,'E'],[8.35,'S'],[9.6,'W'],[10.3,'S'],[11.7,'E'],[12.6,'S']]};
// the crows on the wall: each its own way, until they all look one way
const cut3WallCrows={key:'crows',x:0,z:-4.44,draw(g,X,Y,t,C,f){CUT3.sets.churchyard.crows.forEach(([x,d],i)=>{const u=(t*.5+hash(i,3)*7)%5,p=C.north?'N':d==='S'?(u<.7?'peck':'S'):u<.5?'peck':u<1?'look':'perch';cut3Crow(g,C.px(x),Y-33,p,d==='W'?-1:1);});}};
// the coffin on its ropes. C.cof: {d how deep 0..1, x px aside, k tilt, rope}
const cut3Coffin={key:'coffin',x:CUT3_GR.x,z:CUT3_GR.z,dz:-1.4,draw(g,X,Y,t,C){const q=C.cof,G=CUT3_GR,x0=X-G.w/2,y0=Y-G.h/2,dp=Math.round(q.d*30),m=SPR.in_coffin,im=IMG[m.src];
    g.save();g.beginPath();g.rect(x0,y0-(q.d<=0?60:0),G.w,G.h+(q.d<=0?60:0));g.clip();
    // the far wall of the grave shows more as it goes down
    for(let j=0;j<30;j++){const c=j<5?'#5a3a22':j<14?'#442a18':'#2e1a10';cut3P(g,x0,y0+j,G.w,1,c);}for(let i=0;i<40;i++)cut3P(g,x0+((hash(i,9)*G.w)|0),y0+((hash(i,11)*26)|0),2,1,i&1?'#6a4a2c':'#24140c');
    g.fillStyle='#070406';g.fillRect(x0,y0+30,G.w,G.h);
    const s=1-q.d*.1,w=Math.round(m.fw*s),h=Math.round(m.fh*s),cx=X+Math.round(q.x),cy=y0+5+dp;g.fillStyle='rgba(0,0,0,.5)';g.fillRect(cx-w/2+2,cy+4,w,h-4);
    if(im){const sk=Math.round(q.k||0);if(!sk)g.drawImage(im,0,0,m.fw,m.fh,cx-(w>>1),cy,w,h);else for(let j=0;j<h;j++)g.drawImage(im,0,Math.floor(j/s),m.fw,1,cx-(w>>1)+Math.round((j/h-.5)*sk),cy+j,w,1);}
    if(q.d>0){g.fillStyle=`rgba(6,3,8,${q.d*.5})`;g.fillRect(x0,y0+18,G.w,G.h);}
    for(const [ex,ey] of C.earth||[])if(ey>0)cut3P(g,X+ex,cy+18+ey,2,2,'#6a4a2c');
    g.restore();
    if(q.rope)for(const [r,l] of [[18,'gideon'],[50,'hollis']]){const yy=y0+r+dp*.55;g.fillStyle='#c8b088';for(const s2 of [-1,1])for(let i=0;i<=16;i++){const u=i/16,xx=X+s2*(G.w/2+20)*(1-u)+s2*(w*.45)*u+(q.x*u),y1=(y0+r-26)*(1-u)+(yy)*u+Math.sin(u*3.14)*3;g.fillRect(Math.round(xx),Math.round(y1),2,2);}}}};
const CUT3_MOURN={hale:{at:[0,-3.5,'S'],hold:CUT3_H.book},gideon:{at:[-1.75,-1.9,'E'],skin:'black'},hollis:{at:[-1.8,-.75,'E'],skin:'black'},abel:{at:[1.75,-1.9,'W'],skin:'black'},silas:{at:[1.8,-.75,'W'],skin:'black'},
  agnes:{at:[-2.3,-3.1,'S'],skin:'black',hold:CUT3_H.umbrella},ida:{at:[-3.3,-2.4,'E'],skin:'black'},otto:{at:[-4.4,-2.9,'E'],skin:'black',hold:CUT3_H.umbrella},nell:{at:[-3.7,-1.1,'E'],skin:'black'},dunn:{at:[-4.9,-1.5,'E'],skin:'black'},orla:{at:[-4.2,.1,'E'],skin:'black',hold:CUT3_H.umbrella},
  cora:{at:[2.3,-3.5,'S'],skin:'black'},mae:{at:[3,-1.5,'W'],skin:'black'},pip:{at:[3.95,-1.35,'W'],skin:'black',hold:CUT3_H.umbrella},tobias:{at:[3.45,-.55,'W'],skin:'black'},ezra:{at:[4.8,-2.1,'W'],skin:'black'},june:{at:[4.9,-.7,'W'],skin:'black',hold:CUT3_H.umbrella},wes:{at:[5.7,-1.5,'W'],skin:'black'},della:{at:[4.3,.35,'W'],skin:'black'}};
CUT3.scenes.funeral={place:'churchyard',set:'churchyard',light:'rain',look:'grey',wx:'drizzle',mus:'organ',fadeIn:1.8,cast:Object.assign({you:{at:[.9,9.4,'N']}},CUT3_MOURN),beats:[
  {fx:[cut3WallCrows,cut3Coffin],run(C){C.cof={d:0,x:0,k:0,rope:1};C.north=false;C.act.pip.kid=1;},cam:{x:-1.6,z:-5,k:1,t:0,xp:-1.2,zp:-6}},
  {cam:{x:0,z:-1.7,k:1,t:5.6,e:'io',zp:-1.4},walk:{you:[[.9,3.6],[.1,1.35]]},sp:1.5,face:{you:'N'},wait:[5,'walk']},
  {say:['hale','“...our brother, who kept us. He was up before any of us, and he was up after all of us.”','sad']},
  {say:['agnes','“You might say his name, Pastor.”','sad'],dir:{hale:'W',ida:'N'}},
  {wait:.7,emo:{hale:'...'}},
  {say:['hale','“He knows his name. So do we.”','think'],dir:{hale:'S',ida:'E'}},
  {cam:{x:0,z:-1.5,k:1.5,t:1.6,zp:-1.4},sfx:'rope',pose:{hollis:'give',silas:'give',gideon:'give',abel:'give'},wait:.6},
  {run(C){C.low=[0,.62,2.2,C.t];},sfx:'rope',wait:2.1},
  {sfx:'coffin',shake:.16,run(C){C.low=null;C.jolt=C.t;},emo:{hollis:'!'},wait:1.1},
  {say:['hollis','“Easy, your end.”','surprised'],dir:{hollis:'E'}},
  {say:['silas','“I am being easy.”','think']},
  {emo:{hollis:'...',silas:'...'},wait:1.5},   // it weighs nothing: they both know it, and neither says so
  {run(C){C.low=[.62,1,1.6,C.t];},sfx:'rope',wait:1.7},
  {mus:'',mt:.05,run(C){C.cof.rope=0;},pose:{hollis:null,silas:null,gideon:null,abel:null},cam:{x:5.6,z:-4.3,k:1.5,t:0,xp:4.4},wait:1.7},
  {sfx:'heads',run(C){C.north=true;},wait:2},   // one cut, and every head is turned
  {cam:{x:0,z:-1.6,k:1,t:0},mus:'organ',wait:.7},
  {say:['hale','“A handful of earth, each of us. Family first.”','sad'],walk:{hollis:[-2.5,-.3],silas:[2.5,-.2],gideon:[-2.7,-1.75],abel:[2.65,-2.1]},face:{hollis:'E',silas:'W',gideon:'E',abel:'W'}}],
  tick(C,dt){const q=C.cof;if(!q)return;if(C.low){const [a,b,T,t0]=C.low,u=cut3Cl((C.t-t0)/T,0,1);q.d=a+(b-a)*u;q.x=Math.sin(C.t*2.1)*1.2;}
    if(C.jolt!==undefined&&C.jolt!==null){const u=C.t-C.jolt;q.x=5*Math.exp(-u*3.2)*Math.cos(u*15);q.k=9*Math.exp(-u*3)*Math.cos(u*13);q.d=.62-Math.max(0,.07*Math.sin(Math.min(1,u/.3)*3.14));if(u>1.6){C.jolt=null;q.k=0;}}}};
CUT3.scenes.his_chin={place:'churchyard',set:'churchyard',light:'rain',look:'grey',wx:'drizzle',mus:'organ',cast:Object.assign({you:{at:[.1,1.35,'N']}},CUT3_MOURN,{hale:{at:[-1.6,-4,'E'],hold:null},hollis:{at:[-3,.6,'N'],skin:'black'},silas:{at:[3.2,-2.9,'S'],skin:'black'},gideon:{at:[-5.4,.6,'E'],skin:'black'},abel:{at:[4.9,.9,'W'],skin:'black'}}),beats:[
  {fx:[cut3WallCrows,cut3Coffin],run(C){C.cof={d:1,x:0,k:0,rope:0};C.north=true;C.act.pip.kid=1;C.earth=[[-6,2],[-1,5],[3,3],[7,8],[-9,9],[1,11]];},cam:{x:.6,z:.2,k:1,t:0},wait:.8},
  {walk:{mae:[[2.9,.9],[1.35,1.5]]},face:{mae:'W'},sp:1.9,cam:{x:.9,z:.95,k:1.5,t:1.8},wait:'walk'},
  {dir:{you:'E'},wait:.5},
  {say:['mae','“You’re his. You’ve got his chin.”','sad']},
  {walk:{pip:[[3.4,.8],[2.55,1.2]]},face:{pip:'W'},sp:2.4,wait:'walk'},
  {say:['pip','“Is it true he died in the—”','think']},
  {say:['mae','“Everett.”','angry'],dir:{mae:'E'},emo:{pip:'!'}},
  {say:['pip','“I was only asking.”','neutral'],dir:{pip:'S'}},
  {dir:{mae:'W'},ask:[['“He can ask.”',[{say:['mae','“Oh, he will. Give him a minute.”','happy'],dir:{pip:'W'}}]],['“It was good of you to come.”',[{say:['mae','“Everybody came. He’d have hidden in the barn.”','happy']}]]]},
  {say:['mae','“There’s a wake at mine. Hot food, warm stove. Follow me down.”','happy']},
  {walk:{mae:[[1.2,4.4]],pip:[[2.2,2.4],[1.9,4]]},sp:1.8,wait:1.1},{dir:{you:'S'},wait:.9}]};
v3Part('cut3');
