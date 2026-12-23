/* ================= the scenes, behind ?v3=1 (docs/STORY_V2.md §10; the player and the shape of a scene: cut3.js). First the kit the sets are
   built with, then the sets, the painted wide shots and close-ups, and the scenes in the story's order. Every position is in paces from the
   scene's own [0,0]; a scene's place and mark put that spot on the real ground. The bible's own lines are kept word for word; the rest are in
   the story part's voices (talk3.js).
   Play picks up where a scene leaves off with these, so they keep their names and shapes (story3.js calls them): cut3Skin(sprite,'black') and
   cut3Person(id,true), the day's black; CUT3_GR and cut3Coffin.draw, the grave and the coffin down in it; CUT3_MOURN and a scene's own cast, who
   stands where; CUT3_H, what they hold; cut3Wx, the drizzle; sets.churchyard.props, the heap of earth. ================= */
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
  lantern:{on:true,at(a){const h=cut3Hand(a),s=a.clip==='walk'?Math.sin(a.d*8.5)*2:0;return [h[0]+(a.dir==='E'?5:a.dir==='W'?-5:2)+s,h[1]+1];},
    draw(g,x,y,C,a){const [hx,hy]=CUT3_H.lantern.at(a),X=Math.round(x+hx),Y=Math.round(y+hy),on=a.lamp!==0;cut3P(g,X-1,Y,3,1,'#1a1410');cut3P(g,X-2,Y+1,1,3,'#1a1410');cut3P(g,X+2,Y+1,1,3,'#1a1410');cut3P(g,X-3,Y+3,7,2,'#2a2018');cut3P(g,X-3,Y+5,7,6,'#1a1410');cut3P(g,X-2,Y+5,5,6,on?'#ffb84a':'#3a3a44');if(on){cut3P(g,X-1,Y+6,3,4,'#ffe9a8');cut3P(g,X,Y+7,1,3,'#fffbe6');}cut3P(g,X-3,Y+11,7,2,'#2a2018');},
    back(g,x,y,C,a){if(a.dir==='N')this.draw(g,x,y,C,a);},front(g,x,y,C,a){if(a.dir!=='N')this.draw(g,x,y,C,a);},
    glow(C,a,t){if(a.lamp===0)return;const f=cut3Flick(t)*(a.lamp===undefined?1:a.lamp),[hx,hy]=this.at(a);cut3Glow(C,a.x+hx/PPM,a.z,-hy-8,20,[255,214,150],.6*f);cut3Glow(C,a.x+hx/PPM,a.z,4,118*(.97+.03*f),[255,176,92],.85*f);}},
  // a sheet of paper held up to read; an open book the same way
  paper:{front(g,x,y,C,a){const Y=y-(a.low?21:24),s=a.dir==='N'?0:1;if(!s)return;const X=x+(a.dir==='E'?6:a.dir==='W'?-14:-5);cut3P(g,X-1,Y-1,11,13,'#3a2a1c');cut3P(g,X,Y,9,11,'#e8dcc0');cut3P(g,X,Y,9,1,'#fff6dc');for(let i=0;i<4;i++)cut3P(g,X+1,Y+2+i*2,i===3?4:7,1,'#8a7a64');cut3P(g,X+7,Y+1,2,10,'#d0c2a2');}},
  book:{front(g,x,y,C,a){if(a.dir==='N')return;const X=x-8,Y=y-25;cut3P(g,X-1,Y,18,10,'#1a0e0c');cut3P(g,X,Y+1,16,8,'#5a1e1a');cut3P(g,X+1,Y-1,7,9,'#e0d4b8');cut3P(g,X+8,Y-1,7,9,'#efe6cc');cut3P(g,X+7,Y,2,8,'#b8a888');for(let i=0;i<3;i++){cut3P(g,X+2,Y+1+i*2,5,1,'#8a7a64');cut3P(g,X+10,Y+1+i*2,4,1,'#8a7a64');}}},
  mug:{front(g,x,y,C,a){if(a.dir==='N')return;const h=cut3Hand(a),X=x+h[0]-(a.dir==='S'?3:0),Y=y+h[1]-5;cut3P(g,X-2,Y,6,6,'#2a1a10');cut3P(g,X-1,Y+1,4,4,'#c8b898');cut3P(g,X-1,Y+1,4,1,'#5a3018');cut3P(g,X-1,Y+2,1,3,'#efe6d0');}},
  plate:{front(g,x,y,C,a){if(a.dir==='N')return;const X=x+(a.dir==='E'?7:a.dir==='W'?-7:0),Y=y-19;cut3P(g,X-6,Y,13,3,'#2a1a10');cut3P(g,X-5,Y,11,2,'#e8e0d0');cut3P(g,X-3,Y-3,7,3,'#a8642a');cut3P(g,X-2,Y-4,5,1,'#d89a4a');cut3P(g,X-3,Y-1,7,1,'#7a3a1a');}}
};
// a crow, seen from the side (crows.js), or from behind or in front
function cut3Crow(g,X,Y,p,d){if(p!=='N'&&p!=='S'){g.drawImage(crwCanvas(p,d<0),X-12,Y-17);return;}const Q=['#08060a','#1c1a24','#2e2c3a','#4a4a5e'];
  for(const [x,y,w,c] of [[-2,-13,4,0],[-3,-12,6,0],[-3,-11,6,0],[-4,-10,8,0],[-5,-9,10,0],[-5,-8,10,0],[-5,-7,10,0],[-5,-6,10,0],[-4,-5,8,0],[-4,-4,8,0],[-3,-3,6,0],[-2,-2,1,0],[1,-2,1,0],[-2,-12,4,1],[-2,-11,4,1],[-2,-10,4,1],[-4,-9,8,1],[-4,-8,8,1],[-4,-7,8,1],[-4,-6,8,1],[-3,-5,6,1],[-3,-4,6,1]])cut3P(g,X+x,Y+y,w,1,Q[c]);
  if(p==='N'){cut3P(g,X-4,Y-8,2,3,Q[2]);cut3P(g,X-1,Y-12,1,2,Q[2]);cut3P(g,X-1,Y-6,2,5,Q[0]);cut3P(g,X-1,Y-5,1,4,Q[2]);}else{cut3P(g,X-1,Y-11,2,2,'#5a5a64');cut3P(g,X-2,Y-12,1,1,'#c8c8d8');cut3P(g,X+1,Y-12,1,1,'#c8c8d8');cut3P(g,X-3,Y-8,2,2,Q[2]);}}
// the scarecrow on its post, for a scene that has it (C.post): S as it stands by day, N its back to us, W its head round to the house, T its back to
// us and its head right round to face us. It is never seen to move: it changes behind a cut
const CUT3_POST={};
function cut3PostCv(v){if(CUT3_POST[v])return CUT3_POST[v];const sc=IMG[SPR.scarecrow.src],ho=SPR.hollow&&IMG[SPR.hollow.src];if(!sc||!sc.width)return null;const c=cut3Mk(96,176),g=c.g,b=v==='S'?0:176;
  if(v==='S'||v==='N'||!ho||!ho.width)g.drawImage(sc,0,b,96,176,0,0,96,176);
  else{g.drawImage(sc,45,352+45,6,13,45,45,6,13);g.drawImage(sc,0,b+57,96,119,0,57,96,119);const w=v==='W';g.drawImage(ho,0,(w?5:6)*176+10,96,w?36:38,w?4:0,10,96,w?36:38);   // the head is the Hollow's own, with no light in it
    const d=g.getImageData(0,0,96,64),a=d.data;for(let i=0;i<a.length;i+=4)if(a[i+3]&&a[i]>190&&a[i+1]>95&&!(a[i]<200&&a[i+2]>60)){const lo=a[i+2]<70;a[i]=lo?30:12;a[i+1]=lo?12:6;a[i+2]=lo?22:14;}g.putImageData(d,0,0);}
  return CUT3_POST[v]=c;}
const cut3Post=(x,z)=>({key:'post',x,z,life:1e9,draw(g,X,Y,t,C){const c=cut3PostCv(C.post||'S');cut3P(g,X-9,Y-2,18,4,'rgba(8,6,12,.35)');if(c)g.drawImage(c,X-48,Y-171);
  if(C.birds!==0)for(const [i,dx,h] of [[0,-31,93],[1,25,93],[2,-1,149]])cut3Crow(g,X+dx,Y-h,Math.sin(t*1.1+i*2.4)>.9?'peck':'perch',i===1?-1:1);},
  glow(C){if(C.post==='T')cut3Glow(C,x,z,146,52,[255,206,160],.42);else if(C.post==='W')cut3Glow(C,x,z,146,44,[255,196,140],.26);}});
// crows going up off a place and away, each on its own beat
function cut3Flock(n,o){const L=[];for(let i=0;i<n;i++)L.push({x:o.x+(hash(i,71)-.5)*o.w,y:0,vx:(o.vx||0)+(hash(i,73)-.5)*5,vy:3.4+hash(i,79)*3.6,d:hash(i,83)*(o.spread||.5),ph:hash(i,89)*4});
  return {key:'flock',x:0,z:o.z,over:1,life:o.life||4.5,draw(g,X,Y,t,C,f){for(const c of L){const u=f.t-c.d;if(u<0){if(o.sit)cut3Crow(g,C.px(c.x),C.py(o.z)-(o.up||0),'perch',c.vx);continue;}const e=u*u*.5+u*.5,x=C.px(c.x+c.vx*u),y=C.py(o.z)-(o.up||0)-Math.round((c.vy*u+e*1.4)*PPM);if(y>-30)cut3Crow(g,x,y,crwFlap(f.t,c.ph),c.vx);}}};}

// ---------------------------------------------------------------- the painting kit: wide shots and close-ups, painted a pixel at a time at the
// game's own density. Colours come off short ramps, stepped, with a small ordered dither where two steps meet
const cut3Hx=s=>[parseInt(s.slice(1,3),16),parseInt(s.slice(3,5),16),parseInt(s.slice(5,7),16)];
const cut3Rmp=(...a)=>a.map(cut3Hx);
const cut3Mix=(a,b,u)=>[a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u];
const cut3Haze=(r,c,u)=>r.map(q=>cut3Mix(q,cut3Hx(c),u));
const cut3Hn=(x,y)=>{let h=(Math.imul(x|0,374761393)+Math.imul(y|0,668265263))|0;h=Math.imul(h^(h>>>13),1274126177);return((h^(h>>>16))>>>0)/4294967296;};
const cut3Vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),u=x-i,v=y-j,s=u*u*(3-2*u),t=v*v*(3-2*v),a=cut3Hn(i,j),b=cut3Hn(i+1,j),c=cut3Hn(i,j+1),d=cut3Hn(i+1,j+1);return a+(b-a)*s+(c-a)*t+(a-b-c+d)*s*t;};
const cut3Fbm=(x,y,o)=>{let v=0,a=.5,n=0;for(let i=0;i<(o||3);i++){v+=a*cut3Vn(x,y);n+=a;a*=.5;x=x*2+17.3;y=y*2+9.1;}return v/n;};
const CUT3_BAY=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5].map(v=>(v+.5)/16-.5);
function cut3Ras(w,h){const D=new Uint8ClampedArray(w*h*4),R={w,h,D,
    set(x,y,c){x|=0;y|=0;if(x<0||y<0||x>=w||y>=h)return;const o=(y*w+x)*4;D[o]=c[0];D[o+1]=c[1];D[o+2]=c[2];D[o+3]=255;},
    mix(x,y,c,a){x|=0;y|=0;if(x<0||y<0||x>=w||y>=h)return;const o=(y*w+x)*4;if(!D[o+3]){D[o]=c[0];D[o+1]=c[1];D[o+2]=c[2];D[o+3]=a*255;return;}D[o]+=(c[0]-D[o])*a;D[o+1]+=(c[1]-D[o+1])*a;D[o+2]+=(c[2]-D[o+2])*a;},
    box(x,y,bw,bh,c){for(let j=0;j<bh;j++)for(let i=0;i<bw;i++)R.set(x+i,y+j,c);},
    // a ramp's colour for v 0..1 at a pixel; d: how wide the dither is, in steps
    q(r,v,x,y,d){const n=r.length,i=Math.floor(v*n+CUT3_BAY[(y&3)*4+(x&3)]*(d===undefined?.6:d));return r[i<0?0:i>=n?n-1:i];},
    fill(f){for(let y=0;y<h;y++)for(let x=0;x<w;x++){const c=f(x,y);if(c)R.set(x,y,c);}},
    // land: everything under a line (top gives its height at x, f the colour at a pixel and its depth under the line)
    land(top,f,y1){for(let x=0;x<w;x++){const t=Math.round(top(x));for(let y=Math.max(0,t);y<(y1||h);y++){const c=f(x,y,y-t);if(c)R.set(x,y,c);}}},
    // a broadleaf (a bunch of round clumps, lit from the upper left) or a fir (kind 1), standing at x,y; r its half width; ramp dark to light
    tree(x,y,r,ramp,s,kind,trunk){const n=ramp.length;if(kind===1){const H=Math.round(r*3.1);for(let j=0;j<H;j++){const u=j/H,tier=(u*(3+r*.12))%1,hw=r*(.12+u*.62+tier*.3);for(let i=-Math.ceil(hw);i<=hw;i++){if(Math.abs(i)>hw-cut3Hn(i+s*7,j)*1.6)continue;let v=.52-i/(hw+1)*.36-tier*.34+(cut3Hn((x+i)>>1,j+s)-.5)*.34;R.set(x+i,y-H+j,ramp[cut3Cl(Math.floor(v*n),0,n-1)]);}}
        if(trunk)R.box(x-(r>8?1:0),y,r>8?3:1,Math.max(1,r*.2|0),trunk);return;}
      const K=r<4?1:r<9?4:7,B=[[0,-r*.95,r*(K===1?1:.72)]];for(let i=1;i<K;i++){const a=i/(K-1)*6.28+s*1.7,q=.5+cut3Hn(s,i)*.16;B.push([Math.cos(a)*r*q,-r*.92+Math.sin(a)*r*.42,r*(.4+cut3Hn(i,s)*.16)]);}
      if(trunk){const tw=Math.max(1,Math.round(r*.16));for(let j=-Math.round(r*.6);j<=0;j++)for(let i=0;i<tw;i++)R.set(x-(tw>>1)+i,y+j,i===0&&tw>1?trunk:cut3Mix(trunk,[8,6,12],.35));}
      const y0=Math.floor(-r*2-1),y1=Math.ceil(-r*.12);for(let j=y0;j<=y1;j++)for(let i=-Math.ceil(r*1.2);i<=r*1.2;i++){let best=-9,bv=0;for(const [bx,by,br] of B){const dx=(i-bx)/br,dy=(j-by)/(br*.92),d=1-Math.sqrt(dx*dx+dy*dy)+(cut3Hn((i+s*31)>>1,(j+s*17)>>1)-.5)*(r>5?.34:.2);if(d>0&&d+by*-.02/r>best){best=d;bv=.5-dx*.27-dy*.4;}}
        if(best<=0)continue;let v=bv+(cut3Hn((x+i)>>1,(y+j)>>1)-.5)*.3+(-j/r-1)*.16;if(best<.12)v-=.2;R.set(x+i,y+j,ramp[cut3Cl(Math.floor(v*n),0,n-1)]);}},
    done(){const c=cut3Mk(w,h);c.g.putImageData(new ImageData(D,w,h),0,0);return c;}};return R;}
// clouds in long banks: laid over the sky, dark under and lit on the side the light comes from
function cut3Clouds(R,y0,y1,ramp,o){o=o||{};const sx=o.sx||150,sy=o.sy||26,cut=o.cut||.52;for(let y=y0;y<y1;y++){const e=Math.min(1,(y-y0)/18,(y1-y)/14);for(let x=0;x<R.w;x++){const n=cut3Fbm(x/sx+(o.s||0),y/sy+(o.s||0)*3,4)*.8+cut3Fbm(x/38+5,y/11,2)*.2,d=(n-cut)*e;if(d<=0)continue;const up=cut3Fbm(x/sx+(o.s||0),(y+(o.up||5))/sy+(o.s||0)*3,4)*.8+cut3Fbm(x/38+5,(y+(o.up||5))/11,2)*.2;const v=cut3Cl(.35+(n-up)*6+d*1.4,0,.999);R.mix(x,y,R.q(ramp,v,x,y,.9),cut3Cl(d*22,0,1)>.5?(o.a||1):d*22>.2&&CUT3_BAY[(y&3)*4+(x&3)]>0?(o.a||1):0);}}}
// a mist bank for a layer that drifts: tiles across. k: how thick
function cut3Mist(w,h,col,k,s){const R=cut3Ras(w,h),c=cut3Hx(col);for(let y=0;y<h;y++){const v=Math.sin(Math.min(1,y/(h*.55))*1.57)*Math.pow(Math.min(1,(h-y)/(h*.4)),1.2);for(let x=0;x<w;x++){const u=x/w,n=cut3Fbm(x/90+s,y/16,3)*(1-u)+cut3Fbm((x-w)/90+s,y/16,3)*u,a=Math.max(0,(n-.36)*2.1)*v*k;const q=Math.floor(a*7+CUT3_BAY[(y&3)*4+(x&3)]+.5)/7;if(q>0){const o=(y*w+x)*4;R.D[o]=c[0];R.D[o+1]=c[1];R.D[o+2]=c[2];R.D[o+3]=Math.min(1,q)*255;}}}return R.done();}
// one of the game's own pictures, in the light of the hour: mul multiplies it, rim lights its upper and left edges
const CUT3_TINT=new Map();
function cut3Tint(n,clip,dir,f,mul,rim,sc){const key=[n,clip,dir,f,mul,rim,sc].join();let k=CUT3_TINT.get(key);if(k)return k;const m=SPR[n];if(!m||!IMG[m.src])return null;const w=m.fw,h=m.fh,c=cut3Mk(w,h);drawSpr(n,m.ax,m.ay,clip,dir||'S',f||0,{ctx:c.g});const id=c.g.getImageData(0,0,w,h),d=id.data,A=(x,y)=>x<0||y<0||x>=w||y>=h?0:d[(y*w+x)*4+3];const M=cut3Hx(mul),out=new Uint8ClampedArray(d),q=rim&&cut3Hx(rim);
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){const o=(y*w+x)*4;if(d[o+3]<60){out[o+3]=0;continue;}out[o+3]=255;for(let i=0;i<3;i++)out[o+i]=d[o+i]*M[i]/255;if(q&&(A(x,y-1)<60||A(x-1,y)<60||A(x-1,y-1)<60)){const a=A(x,y-1)<60?.62:.38;for(let i=0;i<3;i++)out[o+i]=out[o+i]+(q[i]-out[o+i])*a;}}
  c.g.putImageData(new ImageData(out,w,h),0,0);let r=c;if(sc&&sc!==1){r=cut3Mk(Math.ceil(w*sc),Math.ceil(h*sc));r.g.imageSmoothingEnabled=true;r.g.imageSmoothingQuality='high';r.g.drawImage(c,0,0,r.width,r.height);const e=r.g.getImageData(0,0,r.width,r.height),z=e.data;for(let i=3;i<z.length;i+=4)z[i]=z[i]>110?255:0;r.g.putImageData(e,0,0);}
  r.ax=m.ax*(sc||1);r.ay=m.ay*(sc||1);CUT3_TINT.set(key,r);return r;}
const cut3Put=(g,c,x,y)=>{if(c)g.drawImage(c,Math.round(x-c.ax),Math.round(y-c.ay));};

// ---------------------------------------------------------------- the hill, seen from the porch: him on his post with his back to the house. The
// same picture at dusk, at night, at noon and at first light. w.w: {turn: his head is turned to you, up: the crows have gone up, gone: the post is empty}
const CUT3_HOUR={
  dusk:{sky:cut3Rmp('#17163a','#231d48','#342656','#4d2f60','#6f3a62','#97495c','#c26250','#e2844a','#f2a854','#f8cc7c'),cloud:cut3Rmp('#33244e','#4d2c56','#7a3c58','#b45850','#eb9152'),far:'#6a4262',grass:cut3Rmp('#120d1e','#1c1428','#2b1e30','#412c36','#61403a','#8c5e3e'),tree:cut3Rmp('#120c1e','#1d1328','#2e1c30','#4a2a34','#74403a'),gold:cut3Rmp('#2a1826','#4a2a30','#7a4632','#b06c36','#dc9a48'),mul:'#6a5474',rim:'#f0a060',mist:'#c07a72'},
  night:{sky:cut3Rmp('#04050f','#070917','#0b0f22','#10162f','#17203e','#20304f','#2c4062'),cloud:cut3Rmp('#0c1022','#141a32','#1f2a48','#324468','#5a7294'),far:'#1a2644',grass:cut3Rmp('#04060d','#080c17','#0e1524','#172136','#26364c','#405670'),tree:cut3Rmp('#03050b','#070a14','#0d1320','#172032','#283850'),gold:cut3Rmp('#0a0c16','#141826','#222a3c','#38445a','#5a6a80'),mul:'#343e66',rim:'#8aa4c8',mist:'#4a6488'},
  day:{sky:cut3Rmp('#4c7cb0','#5c8cbc','#709cc6','#88b0d0','#a4c4d8','#c0d6dc','#dce6dc'),cloud:cut3Rmp('#a8b8c8','#c4d0d8','#dee4e4','#f0f0e8','#fffcf0'),far:'#9ab0bc',grass:cut3Rmp('#3a3a1c','#565428','#787236','#9c9046','#bcac58','#dcca78'),tree:cut3Rmp('#3e2018','#6a321e','#9a4a24','#c86c30','#e89a48'),gold:cut3Rmp('#6a4a20','#947030','#bc9442','#dcb85a','#f4d880'),mul:'#fff8ee',rim:null,mist:'#e8ecdc'},
  dawn:{sky:cut3Rmp('#26304e','#38405e','#525470','#746c84','#9c8694','#c4a29c','#e4c0a6','#f6dcb8'),cloud:cut3Rmp('#4a4a68','#6a6480','#968496','#c8a4a0','#f0ccac'),far:'#8c8298',grass:cut3Rmp('#1c2230','#2a323c','#3e4a48','#5a6856','#7e8a6a','#a8b088'),tree:cut3Rmp('#1c1a2a','#302838','#4e3a42','#76544c','#a87a5c'),gold:cut3Rmp('#3a3440','#5c4c4a','#887052','#b4965e','#dcc07c'),mul:'#a8a4b8',rim:'#f4d8b8',mist:'#d8c8c4'}};
function cut3PovMake(hr){const H=CUT3_HOUR[hr],W=760,Hh=560,sky=cut3Ras(W,Hh);
  sky.fill((x,y)=>y>330?null:sky.q(H.sky,Math.pow(cut3Cl((y+10)/322,0,.999),hr==='dusk'?1.5:1.1)-(hr==='dusk'?Math.abs(x-470)/2600:0),x,y,1));
  if(hr==='night')for(let i=0;i<260;i++){const x=cut3Hn(i,1)*W,y=cut3Hn(i,2)*270,b=cut3Hn(i,3);sky.set(x,y,b>.9?[226,234,255]:b>.6?[128,146,190]:[70,84,128]);if(b>.965){sky.mix(x+1,y,[190,206,240],.5);sky.mix(x-1,y,[190,206,240],.5);sky.mix(x,y+1,[190,206,240],.5);sky.mix(x,y-1,[190,206,240],.5);}}
  cut3Clouds(sky,hr==='dusk'?40:20,hr==='day'?230:296,H.cloud,{cut:hr==='day'?.55:hr==='night'?.6:.53,s:hr==='dusk'?2.2:4.1,sy:hr==='dusk'?17:24,sx:hr==='dusk'?210:150,up:hr==='dusk'?-4:5});
  // the far side of the valley, and the wood across the road
  const far=cut3Ras(W,Hh),f1=x=>282+Math.sin(x*.011+1)*9+cut3Fbm(x/60,3,3)*22-14,f2=x=>300+Math.sin(x*.017+4)*5+cut3Fbm(x/34,8,3)*12-6;
  const c1=cut3Mix(cut3Hx(H.far),H.sky[H.sky.length-2],.35),c2=cut3Mix(cut3Hx(H.far),H.tree[1],.35);far.land(f1,(x,y,d)=>cut3Mix(c1,H.sky[H.sky.length-1],cut3Cl(d/60,0,.4)),340);far.land(x=>f2(x)-cut3Hn(x>>1,4)*3,()=>c2,344);
  for(let i=0;i<190;i++){const x=cut3Hn(i,21)*W,y=309+(i/190)*22+cut3Hn(i,22)*4,r=5+cut3Hn(i,23)*6+i/50;far.tree(Math.round(x),Math.round(y),r,cut3Haze(cut3Hn(i,24)>.55?H.gold:H.tree,'#'+c2.map(v=>Math.round(v).toString(16).padStart(2,'0')).join(''),.45-.3*i/190),i,cut3Hn(i,25)>.72?1:0);}
  // his field behind it, in rows, going away to the wood
  far.land(x=>336+cut3Fbm(x/40,12,2)*3,(x,y,d)=>{const z=70/(y-318),row=Math.abs((((x-380)*z*.055+40)%1)-.5)*2,v=.36+(row-.5)*Math.min(.5,(y-334)/60)+(cut3Hn(x,y>>1)-.5)*.34+(cut3Fbm(x/50,y/9,2)-.5)*.5+(d<2?.2:0);return far.q(cut3Haze(H.gold,'#'+H.grass[2].map(q=>Math.round(q).toString(16).padStart(2,'0')).join(''),.42),cut3Cl(v,0,.999),x,y,.7);},470);
  // the hill, and the yard this side of it
  const top=x=>{const u=(x-396)/330;return 340+96*Math.pow(Math.min(1,Math.abs(u)),1.9)+cut3Fbm(x/44,1,2)*7-3;},L=cut3Ras(W,Hh),lg=hr==='day'?[-.5,.6]:[-.35,.5];
  L.land(x=>Math.min(top(x),424+cut3Fbm(x/70,5,2)*10),(x,y,d)=>{const t=top(x),hill=y<436&&y>=t,sl=(top(x+6)-top(x-6))/12;let v=hill?.5+sl*lg[0]*-1.1-(y-t)/300:.3-(y-430)/520;v+=(cut3Fbm(x/26,y/11,3)-.5)*.6+(cut3Hn(x,y>>2)-.5)*.16;if(d<3)v+=.28;if(d<1&&H.rim)return cut3Hx(H.rim).map((q,i)=>q*.55+H.grass[4][i]*.45);
      // the trodden way up to him
      const px=396-(y-346)*.5+Math.sin(y*.05)*9+(y>430?(430-y)*.5:0),pw=3+(y-340)*.085,dx=Math.abs(x-px)+(cut3Hn(x>>1,y>>1)-.5)*4;if(y>350&&dx<pw)return L.q(H.grass,v+.2-(dx>pw-2?.22:0),x,y);return L.q(H.grass,cut3Cl(v,0,.999),x,y,.9);});
  // long grass along its brow and down its side
  for(let i=0;i<1500;i++){const x=Math.round(cut3Hn(i,31)*W),u=cut3Hn(i,32),t=top(x),y=Math.round(t+u*u*(540-t)),h=3+Math.round(cut3Hn(i,33)*4+(y-t)*.02),l=cut3Hn(i,34)>.5?1:-1,px=396-(y-346)*.5+Math.sin(y*.05)*9+(y>430?(430-y)*.5:0);if(y>350&&Math.abs(x-px)<5+(y-340)*.09)continue;const g=cut3Hn(i,35)>.72?H.gold:H.grass;for(let k=0;k<h;k++)L.set(x+(k>h*.6?l:0),y-k,g[Math.min(g.length-1,1+Math.floor(k/h*(g.length-1.2)))]);}
  // eight stones round him, and a flat one at his foot
  const S=[[396,352,5,7],[318,356,6,9],[474,356,6,9],[262,376,7,12],[530,376,7,12],[322,398,9,14],[474,400,9,14],[404,412,9,15]],sr=[H.grass[0],...cut3Haze(H.grass.slice(2),'#8a8ca0',hr==='day'?.6:.22)];for(const [x,y,w,h] of S)for(let j=0;j<h;j++){const hw=w/2*(j<2?.7:1);for(let i=-Math.floor(hw);i<=hw;i++)L.set(x+i,y-h+j,j===h-1?sr[0]:sr[cut3Cl(Math.floor((.75-i/w*.7-j/h*.3+(cut3Hn(x+i,j)-.5)*.3)*sr.length),0,sr.length-1)]);}
  // the porch's rail and post, close and dark
  const P=cut3Ras(900,Hh),dk=[H.grass[0],H.grass[0],H.grass[1],H.grass[2]];const pr=(x,y,w,h,v)=>{for(let j=0;j<h;j++)for(let i=0;i<w;i++)P.set(x+i,y+j,(v?i===0:j===0)?cut3Mix(dk[3],cut3Hx(H.rim||'#8a7a5a'),.35):cut3Hn((x+i)>>(v?0:3),(y+j)>>(v?3:0))>.8?dk[2]:dk[1]);};
  pr(0,498,900,9,0);pr(0,505,900,2,0);for(let x=8;x<900;x+=26)pr(x,507,8,60,1);pr(76,0,17,Hh,1);pr(808,0,17,Hh,1);pr(70,14,29,8,0);pr(802,14,29,8,0);pr(0,0,900,14,0);
  return [{c:sky.done(),p:.25},{c:far.done(),p:.6},{c:cut3Mist(W,46,H.mist,hr==='day'?.12:.5,3),p:.7,y:288,dx:hr==='dusk'?3:5},{c:L.done(),p:1},
    {p:1,draw:(g,t,C,w)=>cut3PovHim(g,t,C,w,H,hr)},{c:cut3Mist(W,60,H.mist,hr==='day'?0:hr==='dusk'?.16:.34,8),p:1.08,y:384,dx:-6},{c:P.done(),p:1.3,x:-70}];}
const CUT3_POVC=[[-37,-91,'E'],[-26,-92,'S'],[-16,-92,'E'],[17,-92,'W'],[27,-92,'S'],[38,-91,'W'],[-74,3,'E'],[-134,20,'S'],[78,2,'W'],[134,21,'W'],[8,62,'S']];   // eleven of them, on his arms, on the stones and by his foot
function cut3PovHim(g,t,C,w,H,hr){const o=w.w||{},X=396,Y=352;if(o.gone){cut3P(g,X-3,Y-96,6,96,'#'+H.grass[0].map(v=>v.toString(16).padStart(2,'0')).join(''));cut3P(g,X-2,Y-96,2,96,'#'+H.tree[3].map(v=>v.toString(16).padStart(2,'0')).join(''));cut3P(g,X-42,Y-116+6,84,5,'#'+H.tree[1].map(v=>v.toString(16).padStart(2,'0')).join(''));}
  else{const sw=Math.round(Math.sin(t*.9)*.6);cut3Put(g,cut3Tint('scarecrow','idle','N',Math.floor(t*1.2)%4,H.mul,H.rim),X,Y);if(o.turn){const c=cut3Tint('scarecrow','look','S',o.turn===2?5:2,o.lit||H.mul,H.rim),m=SPR.scarecrow;if(c)g.drawImage(c,0,0,m.fw,CUT3_NECK,Math.round(X-c.ax)+sw,Math.round(Y-c.ay),m.fw,CUT3_NECK);}}
  // the crows: still, until they all go at once
  const up=o.up!==undefined?C.t-o.up:-1;CUT3_POVC.forEach(([x,y,d],i)=>{const cx=X+x,cy=Y+y;if(o.none)return;if(up<cut3Hn(i,7)*.28){const u=(t*.6+i*1.7)%4;cut3Crow(g,cx,cy,d==='S'?'N':u<.4?'look':'perch',d==='W'?-1:1);return;}
    const e=up-cut3Hn(i,7)*.28,vx=(cut3Hn(i,8)-.42)*120,vy=26+cut3Hn(i,9)*40;const x2=cx+vx*e+e*e*20,y2=cy-vy*e-e*e*34;if(y2>-30)cut3Crow(g,x2,y2,crwFlap(t,i*.7),vx);});}
let CUT3_NECK=60;
for(const k of ['dusk','night','day','dawn'])CUT3.wides['acre_'+k]={w:760,h:560,anchor:[396,340],rest:{x:384,y:268,z:1},tall:{x:396,y:280,z:1},vig:.55,make:()=>cut3PovMake(k)};

// ---------------------------------------------------------------- the churchyard. [0,0]: the foot of the grave
const CUT3_GR={x:0,z:-1.3,w:50,h:76};   // the grave: its middle in paces, its size in px
// where everything stands, by the churchyard's own plan (its artist's churchyard.json, `place`), less 1.3: this scene counts from the grave's foot and the plan
// from its middle. Once the valley's hill is laid out by the same plan (its mark `plan`), the funeral and his_chin play there and this set is only a stand-in
const CUT3_YARD={wall:-5.925,fence:3.388,gate:1.312,stones:[[2,-3.562,-4.488],[2,-2,-4.55],[1,2.438,-4.675],[3,6.25,-4.675],[2,7.812,-4.488],[1,9.188,-4.55],[0,-5.312,.012],[2,-3.375,.262],[1,-7.25,-.175],[1,4.5,.012],[2,6.438,.012],[0,8.375,-.175],[2,5.688,2.325],[1,7.625,2.138],[1,-5.312,2.825],[3,-8.125,2.888],[2,-10.5,2.762]],
  lamps:[[-2.312,4.45],[2.312,4.45],[-2.5,-1.988]],crows:[[-4.312,'E'],[-3.25,'S'],[-2.375,'S'],[-1.75,'E'],[1.125,'W'],[1.75,'S'],[2.5,'E'],[5.125,'S'],[5.938,'W'],[6.75,'S'],[8.562,'W']]};
const cut3Yard=()=>{const M=typeof PLACE_MARKS!=='undefined'&&PLACE_MARKS.churchyard;return !!(M&&M.plan);};
const cut3Pier=x=>({x,z:CUT3_YARD.fence+.06,draw(g,X,Y){cut3P(g,X-7,Y-2,16,4,'rgba(8,6,12,.35)');cut3P(g,X-6,Y-50,12,50,'#14121a');cut3P(g,X-5,Y-49,10,48,'#5c5a62');cut3P(g,X-5,Y-49,3,48,'#7e7c82');cut3P(g,X+3,Y-49,2,48,'#403e48');for(let j=0;j<6;j++)cut3P(g,X-5,Y-42+j*8,10,1,'#34323c');cut3P(g,X-8,Y-54,16,6,'#14121a');cut3P(g,X-7,Y-53,14,4,'#8c8a8e');cut3P(g,X-3,Y-60,6,7,'#14121a');cut3P(g,X-2,Y-59,4,5,'#6c6a72');}});
CUT3.sets.churchyard={x0:-15,z0:-14,bg:'#2c3a26',
  make(){const A=cut3Way([[-13.4,-1.9],[-13,-.3],[-10.9,1],[-7.4,1.6],[-3.4,1.7],[0,1.9]],.55),B=cut3Way([[0,6.4],[0,4],[.06,2.4],[0,.3]],.7),R=cut3Way([[-16,5.7],[16,5.6]],.8),way=(x,z)=>Math.max(A(x,z),B(x,z),R(x,z));return cut3Ground(30,26,-15,-14,'grass',[['dirt',way,1],['dirt',(x,z)=>Math.min(1.5-Math.abs(x-.2),1.9-Math.abs(z+1.2)),1.2]],(g,X,Z)=>{
      cut3Dress(g,X,Z,[-15,-5,15,12],230,(x,z)=>way(x,z)>-.3||(Math.abs(x)<2.2&&z>-3.6&&z<1),.4);
      // the grave itself, cut square into turned earth, and the earth out of it
      cut3Pit(g,X(CUT3_GR.x),Z(CUT3_GR.z));});},
  props:[{s:'church',x:-10.3,z:-2.05},{s:'maple_red',x:9.6,z:-7},{s:'deadtree',x:3.69,z:-6.74},{s:'maple_orange',x:13,z:-1},{s:'spruce_0',x:7.2,z:-8.4},{s:'spruce_1',x:11.6,z:-8.6},{s:'oak_russet',x:-3.4,z:-8.8},
    ...[0,1,2,3,4,5,6,7].map(i=>({s:i===4?'stonewall_b':'stonewall',x:-7.25+i*2.18,z:CUT3_YARD.wall})),...CUT3_YARD.stones.map(([n,x,z])=>({s:'grave_'+n,x,z})),
    // the iron across the front, open at the gate, and up the far side to the wall
    ...[0,1,2,3,4,5,6].map(i=>({s:'rgiron_h',x:-CUT3_YARD.gate-2-i*2,z:CUT3_YARD.fence})),...[0,1,2,3].map(i=>({s:'rgiron_h',x:CUT3_YARD.gate+i*2,z:CUT3_YARD.fence})),...[0,1,2,3,4,5,6,7,8,9].map(i=>({s:'rgiron_v',x:9.4,z:CUT3_YARD.fence-i})),cut3Pier(-CUT3_YARD.gate),cut3Pier(CUT3_YARD.gate),
    ...CUT3_YARD.lamps.map(([x,z])=>({s:'lamp',x,z})),{s:'parkbench',x:-9.8,z:-.55},{s:'maple_red',x:-9.6,z:8.6},{s:'oak_russet',x:8.6,z:9},
    // the heap, with a cloth thrown over half of it and the spades in it. (x 6.6 is how story3.js finds it; it stands at 5.4, there and here)
    {x:6.6,z:-2.7,draw(g,x,y,t,C){if(C)x-=Math.round(1.2*PPM);else if(cut3Yard())return;cut3P(g,x+15,y-43,2,28,'#1a0e08');cut3P(g,x+14,y-43,2,28,'#8a6238');cut3P(g,x+11,y-45,8,3,'#5a3c22');
      for(let i=-46;i<=46;i++){const h=Math.round((20*Math.pow(Math.cos(i/46*1.5),.8)+4*Math.sin(i*.23)+3*Math.sin(i*.61+2))*(Math.abs(i)>43?.4:1)),b=Math.round(4*Math.cos(i/46*1.5));for(let j=-h;j<=b;j++){const n=hash(i>>1,(j+60)>>1),k=(j<-h+4?2:j<-h*.45?1:0)+(n>.75?1:n<.2?-1:0)-(i>22?1:0);cut3P(g,x+i,y+j,1,1,j===-h?'#24140c':['#2c1a10','#3a2416','#50341f','#6a4a2c','#80603a'][cut3Cl(1+k,0,4)]);}}}}]};
// the yard artist's grave, coffin and timbers, by the names valley3.js gives them; until they're in, the ones drawn here
const CUT3_YDN={open:'v3_grave_open',coffin:'v3_coffin',boards:'v3_grave_boards'},cut3Yd=n=>{const m=SPR[CUT3_YDN[n]];return m&&IMG[m.src]?m:null;},cut3YdPut=(g,m,X,Y)=>g.drawImage(IMG[m.src],0,0,m.fw,m.fh,Math.round(X-m.ax),Math.round(Y-m.ay),m.fw,m.fh);
const cut3Pit=(g,X,Y)=>{const A=cut3Yd('open');if(A)return cut3YdPut(g,A,X,Y);const G=CUT3_GR,x=X-G.w/2,y=Y-G.h/2;for(let i=0;i<420;i++){const a=hash(i,5)*6.28,r=hash(i,7);cut3P(g,Math.round(x+G.w/2+Math.cos(a)*(G.w*.5+r*15)),Math.round(y+G.h/2+Math.sin(a)*(G.h*.5+r*11)),2+(i%3),2,['#3a2416','#50341f','#6a4a2c','#2c1a10'][i&3]);}cut3P(g,x-3,y-3,G.w+6,G.h+6,'#2a1810');cut3P(g,x,y,G.w,G.h,'#0a0608');};
// on the valley's own hill: the closed grave there waits, and so do its crows, for the scene's own
const cut3Hill=C=>{if(!C.real)return;const o=C.o;C.save.undo=C.save.undo||[];for(const q of OBJ)if(q.v3grave&&!q.hide){q.hide=true;C.save.out.push(q);}
  if(typeof crows!=='undefined')for(const c of crows)if(Math.hypot(c.x-o.x,c.z-o.z)<18){const x=c.x;c.x=x+1e5;C.save.undo.push(()=>{c.x=x;});}
  C.fx.push({key:'pit',t:0,ground:1,x:CUT3_GR.x,z:CUT3_GR.z,life:1e9,draw(g,X,Y){cut3Pit(g,X,Y);}});};
// the crows on the wall: each its own way, until they all look one way. On the hill they sit at its crow marks
const cut3WallCrows={key:'crows',x:0,z:CUT3_YARD.wall+.06,draw(g,X,Y,t,C,f){const L=CUT3_YARD.crows,M=C.real&&PLACE_MARKS.churchyard;L.forEach(([x0,d],i)=>{const m=M&&M['crow'+(i+1)],x=m?(m[0]!==undefined?m[0]:m.x)-C.o.x:x0,u=(t*.5+hash(i,3)*7)%5,p=C.north?'N':d==='S'?(u<.7?'peck':'S'):u<.5?'peck':u<1?'look':'perch';cut3Crow(g,C.px(x),Y-(M?30:33),p,d==='W'?-1:1);});}};
// the coffin on its ropes. C.cof: {d how deep 0..1, x px aside, k tilt, rope}
const cut3Coffin={key:'coffin',x:CUT3_GR.x,z:CUT3_GR.z,dz:-1.4,draw(g,X,Y,t,C){const q=C.cof,G=CUT3_GR,x0=X-G.w/2,y0=Y-G.h/2,dp=Math.round(q.d*30),m=SPR.in_coffin,im=IMG[m.src];
    g.save();g.beginPath();g.rect(x0,y0-(q.d<=0?60:0),G.w,G.h+(q.d<=0?60:0));g.clip();
    const A=cut3Yd('open'),B=cut3Yd('coffin'),own=A&&B;
    if(own){cut3YdPut(g,A,X,Y);const c=cut3Buf('coffin',48,80),b=c.g;b.clearRect(0,0,48,80);b.drawImage(IMG[B.src],0,0,B.fw,B.fh,0,0,B.fw,B.fh);if(q.d>0){b.globalCompositeOperation='source-atop';b.fillStyle=`rgba(14,8,14,${q.d*.42})`;b.fillRect(0,0,48,80);b.globalCompositeOperation='source-over';}
      const cx=X+Math.round(q.x)-B.ax,cy=Math.round(Y-B.ay+dp),sk=Math.round(q.k||0);g.fillStyle='rgba(6,3,8,.45)';g.fillRect(cx+3,cy+6,B.fw-2,B.fh-4);for(let j=0;j<B.fh;j++)g.drawImage(c,0,j,B.fw,1,cx+Math.round((j/B.fh-.5)*sk),cy+j,B.fw,1);for(const [ex,ey] of C.earth||[])if(ey>0)cut3P(g,X+ex,cy+13+ey,2,2,'#7a5638');}
    else{
    // the far wall of the grave shows more as it goes down
    for(let j=0;j<30;j++){const c=j<5?'#5a3a22':j<14?'#442a18':'#2e1a10';cut3P(g,x0,y0+j,G.w,1,c);}for(let i=0;i<40;i++)cut3P(g,x0+((hash(i,9)*G.w)|0),y0+((hash(i,11)*26)|0),2,1,i&1?'#6a4a2c':'#24140c');
    g.fillStyle='#070406';g.fillRect(x0,y0+30,G.w,G.h);
    const s=1-q.d*.1,w=Math.round(m.fw*s),h=Math.round(m.fh*s),cx=X+Math.round(q.x),cy=y0+5+dp;g.fillStyle='rgba(0,0,0,.5)';g.fillRect(cx-w/2+2,cy+4,w,h-4);
    if(im){const sk=Math.round(q.k||0);if(!sk)g.drawImage(im,0,0,m.fw,m.fh,cx-(w>>1),cy,w,h);else for(let j=0;j<h;j++)g.drawImage(im,0,Math.floor(j/s),m.fw,1,cx-(w>>1)+Math.round((j/h-.5)*sk),cy+j,w,1);}
    if(q.d>0){g.fillStyle=`rgba(6,3,8,${q.d*.5})`;g.fillRect(x0,y0+18,G.w,G.h);}
    for(const [ex,ey] of C.earth||[])if(ey>0)cut3P(g,X+ex,cy+18+ey,2,2,'#6a4a2c');}
    g.restore();if(q.rope){const w=cut3Yd('boards');if(w)cut3YdPut(g,w,X,Y);}}};
// the ropes, over the men who hold them, whichever grave it is: two px of rope out of a closed fist, sagging with his weight, over the timber and down under the
// coffin's edge. (the yard artist's straps(), for any depth. The men's feet are the plan's bearers_px; a fist is held just in front
// of its man, three px over where his own hand hangs: people3.js's row, for whoever has one)
const cut3Ropes={key:'ropes',x:CUT3_GR.x,z:CUT3_GR.z,dz:.25,draw(g,X,Y,t,C){const q=C.cof;if(!q||!q.rope)return;const dp=q.d*30,L=C.low,on=L&&C.t<L[3]+L[2],wood=cut3Yd('boards');
    for(const f of [0,1])for(const s of [-1,1]){const a=C.act[f?s<0?'hollis':'silas':s<0?'gideon':'abel'],own=a&&cut3Person(a.id),hx=Math.round((a?(a.x-CUT3_GR.x)*PPM:s*56.6)-s*3.6),hy=Math.round((a?(a.z-CUT3_GR.z)*PPM:f?6:-40)+(own&&own.hand?cut3Hand(a)[1]-3:-12))+(on?Math.round(Math.sin(C.t*5+f*2+s)*1.1):0),bx=s*(17-2*f)+q.x,by=-CUT3_GR.h/2+(f?50:18)+dp*.55+1,B=new Map();
      for(let i=0;i<=220;i++){const u=i/220,x=Math.round(hx+(bx-hx)*u),y=Math.round(hy+(by-hy)*u+5*Math.sin(u*3.1416)),e=B.get(x);if(e){e[0]=Math.min(e[0],y);e[1]=Math.max(e[1],y);}else B.set(x,[y,y]);}
      for(const [x,[a,b]] of B){if(wood&&Math.abs(x)>24&&Math.abs(x)<38)cut3P(g,X+x,Y+b+2,1,1,'#4a3a38');cut3P(g,X+x,Y+a,1,b-a+2,'#8d7350');cut3P(g,X+x,Y+a,1,Math.max(1,b-a+1),x%4?'#d3bd8e':'#ab9468');}
      cut3P(g,X+Math.round(bx),Y+Math.round(by),1,3,'#5f4a36');for(let i=0;i<8;i++)cut3P(g,X+hx+s*(i>5?2:1),Y+hy+i,1,1,i%3?'#c4ad7f':'#8d7350');
      const c=!f&&s<0?['#8a5a3c','#5e3a28']:['#e2ab87','#b67359'];cut3P(g,X+hx-2,Y+hy-2,4,5,'#24140c');cut3P(g,X+hx-3,Y+hy-1,6,3,'#24140c');cut3P(g,X+hx-2,Y+hy-1,4,3,c[1]);cut3P(g,X+hx-2,Y+hy-1,3,1,c[0]);cut3P(g,X+hx-2,Y+hy,1,1,c[0]);cut3P(g,X+hx,Y+hy,1,1,c[0]);}}};
const CUT3_MOURN={hale:{at:[0,-3.5,'S'],hold:CUT3_H.book},gideon:{at:[-1.78,-2.55,'E'],skin:'black'},hollis:{at:[-1.75,-1.11,'E'],skin:'black'},abel:{at:[1.78,-2.55,'W'],skin:'black'},silas:{at:[1.75,-1.11,'W'],skin:'black'},
  agnes:{at:[-1.12,-3.55,'S'],skin:'black',hold:CUT3_H.umbrella},ida:{at:[-3.2,-2.45,'E'],skin:'black'},otto:{at:[-4.85,-1.15,'E'],skin:'black',hold:CUT3_H.umbrella},nell:{at:[-3.1,-1.15,'E'],skin:'black'},dunn:{at:[-5.95,-.95,'E'],skin:'black'},orla:{at:[-4.35,.2,'E'],skin:'black',hold:CUT3_H.umbrella},
  cora:{at:[2.3,-3.5,'S'],skin:'black'},mae:{at:[3,-1.5,'W'],skin:'black'},pip:{at:[3.95,-1.35,'W'],skin:'black',hold:CUT3_H.umbrella},tobias:{at:[3.45,-.55,'W'],skin:'black'},ezra:{at:[4.8,-2.1,'W'],skin:'black'},june:{at:[6.35,-.85,'W'],skin:'black',hold:CUT3_H.umbrella},wes:{at:[5.75,-1.75,'W'],skin:'black'},della:{at:[5.35,.35,'W'],skin:'black'}};
CUT3.scenes.funeral={place:'churchyard',mark:'grave',off:[0,1.3],need:'plan',hour:10.4,set:'churchyard',light:'rain',look:'grey',wx:'drizzle',mus:'organ',fadeIn:1.8,cast:Object.assign({you:{at:[0,7,'N']}},CUT3_MOURN),beats:[
  {fx:[cut3WallCrows,cut3Coffin,cut3Ropes],run(C){C.cof={d:0,x:0,k:0,rope:1};C.north=false;C.act.pip.kid=1;cut3Hill(C);},cam:{x:-.8,z:2.3,k:1,t:0,xp:0,zp:1.6},wait:.5},   // in at the gate, and up to the grave with you
  {cam:{x:0,z:-1.7,k:1,t:5.6,e:'io',zp:-1.4},walk:{you:[[0,3],[.1,1.35]]},sp:1.5,face:{you:'N'},wait:[5,'walk']},
  {say:['hale','“...our brother, who kept us. He was up before any of us, and he was up after all of us.”','sad']},
  {say:['agnes','“You might say his name, Pastor.”','sad'],dir:{hale:'W'}},
  {wait:.7,emo:{hale:'...'}},
  {say:['hale','“He knows his name. So do we.”','think'],dir:{hale:'S'}},
  {cam:{x:0,z:-2.1,k:1.25,t:1.6,zp:-1.4,kp:1.5,up:0},sfx:'rope',pose:{hollis:'give',silas:'give',gideon:'give',abel:'give'},wait:.6},
  {run(C){C.low=[0,.62,2.2,C.t];},sfx:'rope',wait:2.1},
  {sfx:'coffin',shake:.16,run(C){C.low=null;C.jolt=C.t;},emo:{hollis:'!'},wait:1.1},
  {say:['hollis','“Easy, your end.”','surprised'],dir:{hollis:'E'}},
  {say:['silas','“I am being easy.”','think']},
  {emo:{hollis:'...',silas:'...'},wait:1.5},   // it weighs nothing: they both know it, and neither says so
  {run(C){C.low=[.62,1,1.6,C.t];},sfx:'rope',wait:1.7},
  {mus:'',mt:.05,run(C){C.cof.rope=0;},pose:{hollis:null,silas:null,gideon:null,abel:null},cam:{x:4.4,z:-5.6,k:1.5,t:0,xp:4.2},wait:1.7},
  {sfx:'heads',run(C){C.north=true;},wait:2},   // one cut, and every head is turned
  {cam:{x:0,z:-1.6,k:1,t:0},mus:'organ',wait:.7},
  {say:['hale','“A handful of earth, each of us. Family first.”','sad'],walk:{hollis:[-2.5,-.3],silas:[2.5,-.2],gideon:[-1.95,-2.8],abel:[2.4,-2.6]},face:{hollis:'E',silas:'W',gideon:'E',abel:'W'}}],
  tick(C,dt){const q=C.cof;if(!q)return;if(C.low){const [a,b,T,t0]=C.low,u=cut3Cl((C.t-t0)/T,0,1);q.d=a+(b-a)*u;q.x=Math.sin(C.t*2.1)*1.2;}
    if(C.jolt!==undefined&&C.jolt!==null){const u=C.t-C.jolt;q.x=5*Math.exp(-u*3.2)*Math.cos(u*15);q.k=9*Math.exp(-u*3)*Math.cos(u*13);q.d=.62-Math.max(0,.07*Math.sin(Math.min(1,u/.3)*3.14));if(u>1.6){C.jolt=null;q.k=0;}}}};
CUT3.scenes.his_chin={place:'churchyard',mark:'grave',off:[0,1.3],need:'plan',hour:10.4,set:'churchyard',light:'rain',look:'grey',wx:'drizzle',mus:'organ',cast:Object.assign({you:{at:[.1,1.35,'N']}},CUT3_MOURN,{hale:{at:[-1.6,-4,'E'],hold:null},hollis:{at:[-2.4,.7,'N'],skin:'black'},silas:{at:[2.95,-2.6,'S'],skin:'black'},gideon:{at:[-6.25,.75,'E'],skin:'black'},abel:{at:[4.05,1.15,'W'],skin:'black'}}),beats:[
  {fx:[cut3WallCrows,cut3Coffin],run(C){C.cof={d:1,x:0,k:0,rope:0};C.north=true;C.act.pip.kid=1;cut3Hill(C);C.earth=[[-6,2],[-1,5],[3,3],[7,8],[-9,9],[1,11]];},cam:{x:.6,z:.2,k:1,t:0},wait:.8},
  {walk:{mae:[[2.9,.55],[1.4,.95]]},face:{mae:'W'},sp:1.9,cam:{x:.9,z:.2,k:1.5,t:1.8,zp:.95},wait:'walk'},
  {dir:{you:'E'},wait:.5},
  {say:['mae','“You’re his. You’ve got his chin.”','sad']},
  {walk:{pip:[[3.4,.45],[2.6,.75]]},face:{pip:'W'},sp:2.4,wait:'walk'},
  {say:['pip','“Is it true he died in the—”','think']},
  {say:['mae','“Everett.”','angry'],dir:{mae:'E'},emo:{pip:'!'}},
  {say:['pip','“I was only asking.”','neutral'],dir:{pip:'S'}},
  {dir:{mae:'W'},ask:[['“He can ask.”',[{say:['mae','“Oh, he will. Give him a minute.”','happy'],dir:{pip:'W'}}]],['“It was good of you to come.”',[{say:['mae','“Everybody came. He’d have hidden in the barn.”','happy']}]]]},
  {say:['mae','“There’s a wake at mine. Hot food, warm stove. Follow me down.”','happy']},
  {walk:{mae:[[.5,2.3],[0,3],[0,5.4]],pip:[[1.2,2.3],[.1,3],[.1,5.2]]},sp:1.8,wait:1.4},{dir:{you:'S'},wait:.9}]};
// ---------------------------------------------------------------- the farmhouse and its yard, laid out as the valley's is. [0,0]: the porch step
const cut3Hour=(day,n)=>C=>cut3Cl(C.night*1.5+(n||0),0,1);
CUT3.sets.yard={x0:-19,z0:-11,bg:'#20301f',
  make(){const lane=cut3Way([[0,.2],[-.6,2.6],[-3.2,6],[-3.9,9.5],[-3.9,16]],1),hill=(x,z)=>1-Math.hypot((x-8)/6.6,(z-5.3)/4.4),walk=cut3Way([[1.2,1.4],[3.6,3],[6,4.4],[7.6,5.6]],.4);
    return cut3Ground(42,30,-19,-11,'grass',[['grass_gold',(x,z)=>hill(x,z)*4,.8,1],['dirt',lane,1],['dirt',walk,.9],['dirt',(x,z)=>Math.min(3.4-Math.abs(x),.95-Math.abs(z+.2)),1]],(g,X,Z)=>{
      cut3Dress(g,X,Z,[-18,-6,22,18],330,(x,z)=>lane(x,z)>-.2||hill(x,z)>-.1||(Math.abs(x)<4&&Math.abs(z)<1.3),.3);
      for(let i=0;i<220;i++){const a=cut3Hn(i,3)*6.28,r=Math.sqrt(cut3Hn(i,4)),x=8+Math.cos(a)*6.4*r,z=5.3+Math.sin(a)*4.2*r;if(walk(x,z)>-.1)continue;const h=4+cut3Hn(i,5)*5;for(let k=0;k<h;k++)cut3P(g,X(x)+(k>h*.6?(i&1?1:-1):0),Z(z)-k,1,1,k>h*.6?'#d8b45a':k>2?'#a8803a':'#5a4a22');}});},
  props:[...[['back',-34],['front',-9],['wing',0]].map(([k,d])=>({draw(g,x,y,t,C){const n='v3_farmhouse_'+k;if(!SPR[n]||!IMG[SPR[n].src]){if(k==='wing'){drawSpr('cabin_s0',x-31,y,null,null,0,{ctx:g});if(!C.lampOff)drawSpr('cabin_s0_n',x-31,y,null,null,0,{ctx:g});}return;}drawSpr(k==='wing'&&!C.lampOff&&SPR[n+'_n']?n+'_n':n,x,y,null,null,0,{ctx:g});},x:.97,z:-.6+d/PPM})),{s:'maple_orange',x:-6.4,z:-4.8},{s:'maple_gold',x:5.6,z:-7},{s:'maple_red',x:-1.8,z:-9.2},{s:'oak_russet',x:9.2,z:-7.4},{s:'maple_green',x:12.4,z:-7},{s:'spruce_0',x:-10.4,z:-9.6},{s:'oak_green',x:-15,z:7},{s:'maple_red',x:-12.4,z:9.8},{s:'maple_orange',x:19,z:10.8},
    {s:SPR.v3_well?'v3_well':'well',x:-8,z:1.4},{s:SPR.v3_woodpile?'v3_woodpile':'logs',x:6.5,z:-.1},{s:SPR.v3_chopping_block?'v3_chopping_block':'stump',x:6,z:1.8},{s:'in_barrack',x:-4.4,z:-1.5},{s:'shed_b',n:'shed_b_n',na:0,x:14,z:-3.2},{s:'hay',x:17.4,z:-1.2},{s:'pumpkin',x:-1.7,z:-.45},{s:'pumpkin_b',x:2.7,z:-.55},{s:'bush_red',x:-14.6,z:6.8},{s:'bush_gold',x:4.4,z:-4.8},{s:'bush_green',x:-7.4,z:-3},
    ...[0,1,2].map(i=>({s:'fence_h',x:-3-(i+1)*2.25-.4,z:14})),...[0,1,2,3,4].map(i=>({s:'fence_h',x:-2.4+i*2.25,z:14})),{s:'sign:HOLLOW ACRE',x:-6.4,z:13.4},
    ...[[8,.4],[13.3,2.2],[14.6,5.6],[13.3,9],[8,10.6],[2.8,9],[1.4,5.6],[2.8,2.2]].map(([x,z])=>({s:SPR.v3_bound?'v3_bound':'rg_mile',x,z}))],
  glow(C,t){if(C.lampOff)return;const f=cut3Flick(t),n=.35+C.night*.65;cut3Glow(C,2.87,-.6,46,120*n,[255,190,104],.95*f*n);cut3Glow(C,2.8,.7,0,120*n,[255,170,88],.6*f*n);}};
// what is read off a page has the page's own single marks; what is said has double ones, never one inside the other
CUT3.scenes.the_will={place:'farmhouse',mark:'step',hour:18.2,post:1,set:'yard',light:[158,120,140],mus:'valley',fadeIn:1.1,cast:{you:{at:[-.35,.45,'S']},hale:{at:[-3.6,8.6,'N']}},beats:[
  {run(C){C.act.hale.low=1;C.post='N';},fx:cut3Post(8,5.4),cam:{x:.9,z:3,k:1,t:0,xp:-1.2,zp:3},wait:.9},
  {walk:{hale:[[-3,5.8],[-1.1,2.9],[.85,1]]},sp:2.1,face:{hale:'W'},cam:{x:.25,z:-1.3,k:2,t:4.2,e:'io',kp:1.5},wait:'walk'},
  {dir:{you:'E'},wait:.35},
  {say:['hale','“Good evening. I won’t come in. It’s a short paper.”']},
  {walk:{hale:[[2.05,.55]]},face:{hale:'S'},sp:1.2,sfx:'cloth',wait:'walk'},   // up close to the window, to have the light
  {hold:{hale:CUT3_H.paper},cam:{x:.6,z:-1.35,k:2,t:2.4,kp:2},light:[116,92,126],lt:14,wait:.7},
  {say:['hale','‘Kid. The farm is yours if you keep it through the Harvest.’','think']},
  {say:['hale','‘The house, the yard, the field, and the hill.’ “He’s underlined the hill.”','think']},
  {dir:{hale:'E'},wait:.55},{dir:{hale:'S'},wait:.3},
  {say:['hale','“Then there are three lines by themselves.”']},
  {cam:{x:1,z:-.85,k:3,t:3.2,kp:2.5},say:['hale','‘Keep the field.’','think']},
  {say:['hale','‘Keep the lamp lit.’','think']},
  {say:['hale','‘Never let it hear your name.’','sad']},
  {cam:{x:.6,z:-1.35,k:2,t:1.6},wait:.8},
  {ask:[['“Let what hear it?”',[{say:['hale','“It doesn’t say.”','think'],dir:{hale:'W'}}]],['“That’s a strange will.”',[{say:['hale','“He was a particular man.”','think'],dir:{hale:'W'}}]]]},
  {dir:{hale:'W'},say:['hale','“After the Harvest you may sell, or stay, or do as you like. That’s all of it.”']},
  {hold:{hale:null},pose:{hale:'clasp'},sfx:'page',wait:.6},{pose:{hale:null},wait:.35},{pose:{hale:'clasp'},sfx:'page',wait:.8},   // the paper, folded along its old creases: it takes him two tries
  {pose:{hale:null},dir:{hale:'E'},cam:{x:1.3,z:-1.35,k:2,t:2.4},light:'late',lt:9,wait:1.5},
  {say:['hale','“{name} Hollow keeps Hollow Acre now.”','wrong']},
  {wait:.45},{sfx:'crows',wait:.3},{emo:{hale:'!',you:'!'},dir:{you:'E'},wait:.55},   // heard, and then seen
  {card:'acre_dusk',w:{up:0},run(C){C.wide.w={up:C.t+.5};cut3PanTo(C,{x:396,y:232,z:1,t:3,p:{x:396,y:256}});},sfx:'crows',wait:2.9},
  {card:null,run(C){C.birds=0;},emo:{hale:null,you:null},wait:.5},
  {dir:{hale:'W',you:'E'},cam:{x:.6,z:-1.35,k:2,t:0},say:['you','“Why did you say it like that?”','think']},
  {say:['hale','“Habit. Keep the lamp lit.”','scared']},
  {dir:{hale:'S'},wait:.3},{sfx:'match',hold:{hale:CUT3_H.lantern},wait:.7},
  {walk:{hale:[[1,1.6],[-1.4,3.6],[-3.3,6.2],[-3.9,10],[-3.9,17]]},sp:3.3,dir:{you:'S'},cam:{x:-1.2,z:3.4,k:1,t:3.4,e:'io',xp:-1.6},light:'night',lt:5,wait:4.6},
  // the music stops in the middle of what it was saying. You're still looking down the lane after his light; the house is on your left hand, the post on your right
  {mus:'',mt:.02,run(C){C.act.hale.vis=false;},cam:{x:4.1,z:1.7,k:1,t:0,xp:3.9},wait:2.6},
  {flash:'#000',ft:.2,sfx:'creak',run(C){C.post='W';},wait:1.5},   // its head has come round to the house
  {emo:{you:'!'},dir:{you:'E'},wait:1.1},
  {flash:'#000',ft:.3,sfx:['low','creak'],run(C){C.post='T';C.act.you.emo=null;},cam:{x:7.6,z:1.9,k:2,t:0},wait:.25},   // and then to you
  {mus:'wind',cam:{x:7.8,z:1.5,k:2.5,t:6.5,e:'lin'},wait:4.2}]};

// ---------------------------------------------------------------- Coyle's, the day of the funeral: the lamps lit at noon. [0,0]: inside the door
CUT3.sets.coyles={x0:-6.875,z0:-10.62,bg:'#0c0810',c0:'room_store',make(){const c=cut3Mk(440,368);drawSpr('room_store',0,0,null,null,0,{ctx:c.g});return c;},
  props:[{s:'in_shelf_cans',x:-5.6,z:-7.35},{s:'in_shelf_jars',x:-3.75,z:-7.35},{s:'in_seedrack',x:3.1,z:-7.35},{s:'in_shelf_cans',x:5.55,z:-7.35},{s:'in_clock',x:1.95,z:-7.35},
    {s:'in_counter',x:-3.4,z:-5.35},{s:'t_lamp',n:'t_lamp_n',x:-2.4,z:-5.3},{s:'in_stove_n',x:5.9,z:-5.1},{s:'in_feedsack',x:-6,z:-1.1},{s:'in_crates',x:-5.9,z:-.35},{s:'in_barrack',x:6,z:-.5},
    {s:'f2_table2',x:1.2,z:-4.1},{s:'f2_table',x:2.85,z:-4.1},{s:'st30_h_plate',x:.75,z:-4.05,lift:23},{s:'st30_h_plate',x:1.3,z:-4.05,lift:25},{s:'t_mug',x:1.75,z:-4,lift:-14},{s:'st30_h_trayp',x:2.5,z:-4.05,lift:24},{s:'st30_h_plate',x:3.2,z:-4.05,lift:23},{s:'in_oillamp_n',x:3.95,z:-4.2}],
  glow(C,t){const f=cut3Flick(t);cut3Glow(C,-3.25,-8.4,20,120,[255,210,140],.6*f);cut3Glow(C,3.25,-8.4,20,120,[255,210,140],.6*f);cut3Glow(C,-2.4,-5.3,34,110,[255,200,120],.6*f);cut3Glow(C,5.9,-5,20,120,[255,150,70],.75*f);cut3Glow(C,3.95,-4.2,34,110,[255,200,120],.6*f);for(const x of [-4.9,-1.9,1.9,4.9])cut3Glow(C,x,-6.4,0,60,[190,210,235],.35);}};
const CUT3_WAKE={hollis:{at:[-4.1,-2.5,'E'],skin:'black',hold:CUT3_H.mug},silas:{at:[-2.7,-2.6,'W'],skin:'black',hold:CUT3_H.plate},gideon:{at:[-3.4,-1.7,'N'],skin:'black'},abel:{at:[-3.4,-3.5,'S'],skin:'black'},
  mae:{at:[-3.2,-6.1,'S'],skin:'black'},pip:{at:[-4.7,-4.5,'E'],skin:'black'},tobias:{at:[-5.4,-3.7,'E'],skin:'black'},hale:{at:[.55,-6.7,'N']},
  agnes:{at:[1.3,-3,'N'],skin:'black'},ida:{at:[2.7,-5,'S'],skin:'black'},otto:{at:[4.8,-4.4,'E'],skin:'black',hold:CUT3_H.mug},ezra:{at:[5.1,-3,'W'],skin:'black'},june:{at:[3.8,-2.5,'E'],skin:'black'},cora:{at:[3.3,-1.2,'N'],skin:'black'},della:{at:[4.4,-1,'W'],skin:'black'},
  nell:{at:[2.1,-.5,'E'],skin:'black'},wes:{at:[-5.4,-1.7,'E'],skin:'black'},dunn:{at:[-1.7,-.4,'E'],skin:'black'}};
// every face in the room turned to one person; and back again to what they were doing
const cut3AllTo=(C,id,but)=>{const y=C.act[id];for(const a of Object.values(C.act)){if(a.id===id||(but||[]).includes(a.id))continue;a.was=a.dir;a.pose=null;a.dir=cut3Dir(y.x-a.x,y.z-a.z);}},cut3AllBack=(C,but)=>{for(const a of Object.values(C.act))if(a.was&&!(but||[]).includes(a.id)){a.dir=a.was;a.was=null;}};
CUT3.scenes.wake={place:'coyle_store',set:'coyles',light:'lamps',mus:'murmur',fadeIn:.9,cast:Object.assign({you:{at:[0,1.2,'N'],vis:false}},CUT3_WAKE),beats:[
  {run(C){C.act.pip.kid=C.act.tobias.kid=1;cut3Pose(C.act.agnes,'eat');},cam:{x:-1.75,z:-2.7,k:2,t:0,kp:1.5,xp:-2.8},wait:1.1},
  {say:['hollis','“—so I told him, that jack’s older than the truck, and he says—”','happy'],cam:{x:-1.75,z:-2.5,k:2,t:4,e:'lin',kp:1.5,xp:-2.8}},
  {sfx:'doorbell',mus:'',mt:.05,run(C){const y=C.act.you;y.vis=true;y.x=0;y.z=.4;C.hush=1;},cam:{x:0,z:-3.4,k:1.5,t:0,kp:1.5,zp:-3.2},walk:{you:[[0,-.55]]},sp:1.4,face:{you:'N'},wait:.45},
  {sfx:'heads',run(C){cut3AllTo(C,'you');},wait:1.5},   // the talk stops, and every face in the room is turned to you
  {cam:{x:0,z:-2.4,k:2,t:1.8,kp:1.5},sfx:'clink',wait:1.5},
  {mus:'murmur',run(C){cut3AllBack(C,['mae','pip','hollis']);C.hush=0;cut3Pose(C.act.agnes,'eat');},emo:{hollis:'...'},wait:.9},   // and then it starts again, a little too loud
  {run(C){C.act.hollis.dir='E';},walk:{mae:[[-1.4,-5.9],[-1.1,-3.6],[-.75,-1.5]]},sp:2.8,face:{mae:'S'},wait:'walk'},
  {dir:{you:'N'},wait:.2},
  {dir:{mae:'N'},say:['mae','“Everybody, this is Elias’s. Be nice.”','happy']},
  {run(C){for(const id of ['agnes','ida','ezra','otto','cora','june'])if(C.act[id])C.act[id].dir=cut3Dir(-C.act[id].x,-.5-C.act[id].z);},emo:{ida:'heart',otto:'note'},dir:{mae:'S'},wait:.8},
  {say:['mae','“Say hello to three people, then there’s pie. That’s the toll.”','happy']},
  {cam:{x:0,z:-3.4,k:1.5,t:1.6,zp:-3.2},run(C){cut3AllBack(C);C.act.agnes.dir='N';C.act.ida.dir='S';},walk:{mae:[[-.6,-3.4],[.2,-4.7]]},sp:1.8,wait:1.3}]};
CUT3.scenes.wake_end={place:'coyle_store',set:'coyles',light:'lamps',mus:'murmur',cast:Object.assign({you:{at:[-.2,-1.3,'N']}},CUT3_WAKE,{hale:{at:[4.4,-6.7,'S']},mae:{at:[1.9,-5,'S'],skin:'black'},ida:{at:[.6,-5,'S'],skin:'black'},ezra:{at:[5.2,-2.4,'W'],skin:'black'},june:{at:[3.9,-1.9,'E'],skin:'black'},agnes:{at:[2.6,-3,'N'],skin:'black'}}),beats:[
  {run(C){C.act.pip.kid=C.act.tobias.kid=1;},cam:{x:2.6,z:-5.2,k:1.5,t:0,xp:3,kp:1.5},wait:.6},
  // he comes the whole way across the room to you, and the talk drops as he passes
  {walk:{hale:[[4.1,-5.8],[3.9,-3.4],[1.5,-2.1],[.95,-1.35]]},sp:1.75,face:{hale:'W'},cam:{x:.4,z:-1.9,k:2,t:4,e:'io',kp:1.5},wait:1.6},
  {dir:{agnes:'E',june:'N'},wait:.8},{dir:{ezra:'W',cora:'N'},wait:'walk'},{dir:{you:'E'},wait:.3},
  {say:['hale','“A good turnout. He’d have hated it.”','neutral']},
  {say:['hale','“There’s a will. I’ll read it to you on your porch this evening.”','neutral']},
  {dir:{hale:'S'},wait:.25},{walk:{hale:[[1.5,-.5],[.6,.2],[0,1]]},sp:1.7,wait:1.2},{sfx:'doorbell',dir:{agnes:'N'},wait:.6},{gone:'hale',wait:.2},
  {walk:{pip:[[-3,-4.4],[-1.7,-3.4],[-1.3,-1.45]]},sp:3,face:{pip:'E'},cam:{x:-.6,z:-1.9,k:2,t:1.6,kp:2},wait:'walk'},
  {dir:{you:'W'},hold:{pip:CUT3_H.paper},sfx:'page',wait:.4},
  {say:['pip','“I made you this. It’s better than the real one.”','happy']}]};
// ---------------------------------------------------------------- the valley from the rim, the morning after rain. The ground is laid in true
// perspective: a place on the valley floor is (X across, Z away), so the fields, the river, the roads and the town all lie on one plain
const CUT3_VY=216,cut3Vp=(X,Z)=>[450+X*100/Z,CUT3_VY+120/Z],CUT3_VL={river:[[5.1,2.6],[3.9,2.3],[3.05,2.05],[2.5,1.75],[1.5,1.5],[1.05,1.3],[1.22,1.12],[1.75,1.0]],out:[[1.45,.86],[.95,.74],[.72,.62],[.98,.5],[.8,.42]],road:[[-.55,.42],[-.3,.56],[-.12,.72],[.1,.9],[.3,1.0]],west:[[.1,.9],[-.5,.84],[-1.02,.8],[-2.2,.82],[-4,.9]],north:[[.35,1.02],[.45,1.25],[.2,1.6],[-.6,2.0]]};
function cut3Hut(R,x,y,w,roof,wall,lit,s){const h=Math.max(2,Math.round(w*.42)),r=Math.max(2,Math.round(w*.42)),W=cut3Hx(wall),Q=cut3Hx(roof),dk=[34,28,38];for(let j=0;j<h;j++)for(let i=0;i<w;i++)R.set(x+i,y-h+j,cut3Mix(W,dk,(i>w*.7?.34:.1)+(j===0?.2:0)));
  for(let j=0;j<r;j++){const a=Math.round(j*.5);for(let i=-1+a;i<w+1-a;i++)R.set(x+i,y-h-j,j===r-1?cut3Mix(Q,[255,244,220],.42):cut3Mix(Q,dk,(i>w*.68?.42:.12)+(j===0?.2:0)+(cut3Hn(x+i,y+j)>.8?.12:0)));}
  if(w>5){R.set(x+(w*.75|0),y-h-r,dk);R.set(x+(w*.75|0),y-h-r-1,[90,70,66]);}for(let i=1;i<w-1;i+=w>9?3:2)if(cut3Hn(x+i,y+s)<lit)R.set(x+i,y-Math.ceil(h*.55),[255,206,120]);else if(w>6)R.set(x+i,y-Math.ceil(h*.55),[52,52,70]);}
function* cut3ValleyMake(){const W=900,H=640,hz='#c9cfc6',sk=cut3Ras(W,H);
  const SK=cut3Rmp('#54667e','#667a90','#7c90a2','#98a8b2','#b6bebc','#d4d0be','#ecdfc0','#f8ebcb');
  sk.fill((x,y)=>y>250?null:sk.q(SK,cut3Cl(Math.pow(y/236,1.15)-Math.pow(Math.abs(x-560)/900,1.6)*.5,0,.999),x,y,1));
  yield;cut3Clouds(sk,0,170,cut3Rmp('#5c6a7e','#78869a','#9aa6b2','#c0c6c6','#ebe6d6','#fffbea'),{cut:.44,s:1.7,sx:190,sy:34,up:5});yield;cut3Clouds(sk,130,222,cut3Rmp('#8c98a4','#aab2b6','#ccccc4','#eee2c8'),{cut:.52,s:6.2,sx:240,sy:13,up:3});
  yield;// the ranges beyond, and the plateau with its cliff and its fall
  const f=cut3Ras(W,H),r1=x=>186+cut3Fbm(x/110,2,4)*44-26-26*Math.exp(-Math.pow((x-250)/90,2)),r2=x=>203+cut3Fbm(x/70,7,4)*30-15;f.land(r1,(x,y,d)=>f.q(cut3Rmp('#a6b4ba','#b2bebe','#c0c8c2','#ced0c4'),cut3Cl(d/60+(r1(x+3)-r1(x-3))*.06+.1,0,.99),x,y,1),262);yield;f.land(r2,(x,y,d)=>f.q(cut3Rmp('#8c9ea4','#9aaaaa','#acb6b0','#c0c4b8'),cut3Cl(d/54+(r2(x+3)-r2(x-3))*.07+.1,0,.99),x,y,1),290);
  const pl=x=>x<520?300:206+Math.pow(cut3Cl((640-x)/130,0,1),2.2)*62+cut3Fbm(x/26,9,3)*8-4,CL=cut3Rmp('#5c6068','#73757a','#8c8a88','#a8a296','#c4baa4');yield;f.land(pl,(x,y,d)=>{const c=cut3Fbm(x/9,y/42,3)*.8+cut3Vn(x/3.2,y/20)*.35-.08,l=((y+cut3Vn(x/30,3)*8)%13)<2?-.16:0;return y>284?null:cut3Mix(f.q(CL,cut3Cl(c+l+(d<4?.2:0),0,.99),x,y,.7),cut3Hx(hz),.2+cut3Cl((y-240)/60,0,.5));},284);
  const TR=[cut3Rmp('#5a3a34','#7e4a36','#a8643c','#cc8a4c','#e8b468'),cut3Rmp('#5c2c30','#863a34','#ac503a','#cc7048','#e49a62'),cut3Rmp('#54482c','#786238','#a08440','#c8a64e','#e6cc74'),cut3Rmp('#2a3c36','#3a5040','#50664a','#6c8058','#8c9a6a')],hzT=TR.map(r=>cut3Haze(r,hz,.45));
  for(let i=0;i<170;i++){const x=540+cut3Hn(i,51)*370;f.tree(Math.round(x),Math.round(pl(x)+3+cut3Hn(i,52)*3),2.4+cut3Hn(i,53)*2.4,hzT[(cut3Hn(i,54)*4)|0],i,cut3Hn(i,55)>.8?1:0);}
  yield;// the viaduct, and the hole in the cliff it goes into
  const v=cut3Ras(W,H),ST=cut3Haze(cut3Rmp('#3c3c46','#54525a','#6e6a6c','#8c867e','#aaa294'),hz,.16),dy=226;for(let x=0;x<580;x++){const k=((x+6)%36)-18,ap=Math.abs(k);for(let y=dy;y<286-(cut3Hn(x>>1,3)*4|0);y++){const arch=y<dy+9||ap>12.5||(y<dy+9+13&&Math.hypot(k,(y-dy-22))>12.6);if(!arch)continue;const edge=ap<13.6&&y>dy+9;const c=v.q(ST,cut3Cl(.62-(k>12?.3:0)+(edge?-.25:0)+(y===dy?.34:0)+(y===dy+3?-.3:0)+(cut3Hn(x>>2,y>>1)-.5)*.26-(y-dy)/210,0,.99),x,y,.5);v.set(x,y,cut3Mix(c,cut3Hx(hz),cut3Cl((y-250)/70,0,.4)));}}
  for(let x=572;x<592;x++)for(let y=dy-13;y<dy+12;y++){const d=Math.hypot((x-582)/10,Math.max(0,(dy-3-y))/10);if(d<1.05)v.set(x,y,d>.78?ST[3]:[22,20,28]);}
  yield;// the floor of the valley
  const L=cut3Ras(W,H),seg=(P,X,Z)=>{let d=9;for(let i=1;i<P.length;i++)d=Math.min(d,cut3Seg(X*.6,Z,[P[i-1][0]*.6,P[i-1][1]],[P[i][0]*.6,P[i][1]]));return d;},lake=(X,Z)=>1-Math.hypot((X-2.05)/.86,(Z-.985)/.125)+(cut3Vn(X*7,Z*30)-.5)*.14;
  const FD=[cut3Rmp('#8a6a34','#ac8640','#cca450','#e4c268'),cut3Rmp('#8e7c50','#a8945e','#c0ac70','#d4c284'),cut3Rmp('#4e6040','#64764a','#7c8c56','#96a266'),cut3Rmp('#5a4438','#6e5444','#846652','#9a7a62'),cut3Rmp('#66743e','#808a48','#9ca256','#b6b868')],WA=cut3Rmp('#6e8290','#8c9ea6','#b0bcba','#d6d8c8','#f6efd8');
  const kind=(X,Z)=>{const a=X*.96+Z*.3,b=Z*1.02-X*.05,j=Math.floor(b/.115),i=Math.floor((a+cut3Hn(j,5)*.4)/(.34+cut3Hn(j,6)*.16)),h=cut3Hn(i,j+40);const u=((a+cut3Hn(j,5)*.4)/(.34+cut3Hn(j,6)*.16))%1,w=(b/.115)%1;return [h,Math.min(Math.abs(u<0?u+1:u),1-Math.abs(u<0?u+1:u))*.4,Math.min(w,1-w)*.115,i,j];};
  for(let y=258;y<470;y++){if(y%3===0)yield;const Z=120/(y-CUT3_VY);for(let x=0;x<W;x++){const X=(x-450)*Z/100,q=lake(X,Z),hf=cut3Cl((Z-.55)*.42,0,.66);let c;const rv=Math.min(seg(CUT3_VL.river,X,Z)/.030,seg(CUT3_VL.out,X,Z)/.022);
      if(q>0||rv<1){const n=cut3Vn(x/13,y*1.4);c=L.q(WA,cut3Cl(.5+(n-.5)*.7+(q>0&&q<.1?-.36:0)+(rv<1&&q<0&&rv>.7?-.3:0)+(x>560&&x<690&&cut3Hn(x>>2,y)>.72?.3:0),0,.99),x,y,.6);L.set(x,y,cut3Mix(c,cut3Hx(hz),hf*.6));continue;}
      const ac=Math.hypot((X+1.02)/.3,(Z-.7)/.07);const [h,e1,e2,i,j]=kind(X,Z);let r=h<.3?FD[0]:h<.52?FD[1]:h<.74?FD[2]:h<.86?FD[3]:FD[4],n=.46+(cut3Fbm(X*5,Z*22,3)-.5)*.9+(cut3Hn(x,y)-.5)*.14;
      if(ac<1.7&&X<-1.1)r=FD[0];const rows=(h<.3||h>.74)&&Z<1.5?Math.sin((h<.5?X*150:X*110+Z*90))*.16*cut3Cl(1.4-Z,0,1):0;n+=rows;if(Math.min(e1,e2*1.6)<.006*Z+.003)n-=.4;
      const rd=Math.min(seg(CUT3_VL.road,X,Z)/.013,seg(CUT3_VL.west,X,Z)/.009,seg(CUT3_VL.north,X,Z)/.012);if(rd<1){r=cut3Rmp('#8c8478','#a89e8c','#c8bca4','#dcd2ba');n=.62;}else if(rd<1.6)n-=.2;if(rv<1.9)n-=.24;
      const sun=cut3Cl(1-Math.hypot((x-545)/190,(y-352)/52),0,1);c=L.q(r,cut3Cl(n+sun*.3,0,.99),x,y,.7);c=cut3Mix(c,[72,82,96],.2*(1-sun));L.set(x,y,cut3Mix(c,cut3Hx(hz),hf));}}
  // its woods, its hedges, its houses: laid from the far side to the near
  const T=[],bad=(X,Z,m)=>lake(X,Z)>-.12||seg(CUT3_VL.river,X,Z)<.036||seg(CUT3_VL.out,X,Z)<.03||seg(CUT3_VL.road,X,Z)<.02*m||seg(CUT3_VL.west,X,Z)<.014*m||seg(CUT3_VL.north,X,Z)<.016*m||Math.hypot((X-.42)/.5,(Z-1.02)/.13)<1||Math.hypot((X+1)/.34,(Z-.71)/.075)<1;
  for(let i=0;i<2600;i++){if(i%200===0)yield;const Z=.46+Math.pow(cut3Hn(i,61),1.5)*2.4,X=(cut3Hn(i,62)-.5)*9.4*Z,k=kind(X,Z),hed=Math.min(k[1],k[2]*1.6)<.02;const wood=cut3Fbm(X*.9+4,Z*3.4,2)+cut3Cl((Z-1.35)*.22,0,.24);if(!(wood>.56||(hed&&cut3Hn(i,63)>.62)||cut3Hn(i,64)>.985)||bad(X,Z,1))continue;T.push([Z,0,X,i]);}
  const hs=[[.05,1.0],[.16,1.06],[.22,.94],[.34,1.08],[.36,.95],[.5,1.12],[.5,.93],[.62,1.05],[.64,.95],[.74,1.1],[.78,.97],[.88,1.04],[.02,1.1],[.27,1.16],[.42,1.2],[-.12,.98],[-.08,1.08],[.6,1.18],[.92,.95],[.14,.87],[.42,.87],[-.3,.92],[.7,.88]];for(let i=0;i<hs.length;i++)T.push([hs[i][1],1,hs[i][0],i]);T.push([1.01,2,.46,0]);T.push([.72,3,-1,0]);
  for(const [X,Z] of [[-2.1,.92],[-1.7,1.3],[1.6,1.24],[-.9,1.5],[2.9,1.2],[.9,.66],[-2.5,1.6],[.1,1.7],[1.9,.8]])T.push([Z,1,X,31+((X*10)|0)]);
  for(let i=0;i<120;i++)T.push([1.72+cut3Hn(i,81)*.12,0,-7.6+cut3Hn(i,82)*9.6,i+4000]);
  T.sort((a,b)=>b[0]-a[0]);const RF=['#6a4a48','#5a5060','#7a4a3a','#54545e','#86563e'],WL=['#cfc6b2','#b89a7a','#d8d2c4','#a86a54','#bcb0a0'];
  for(const [Z,k,X,i] of T){const [x,y]=cut3Vp(X,Z),hf=cut3Cl((Z-.5)*.36,0,.6);if(x<-20||x>W+20)continue;if(k===0){const r=(2.6+cut3Hn(i,65)*2)/Z*1.02,q=(cut3Hn(i,66)*3.999)|0;L.tree(Math.round(x),Math.round(y),Math.max(1.6,r),cut3Haze(TR[q],hz,hf),i,q===3&&cut3Hn(i,67)>.4?1:0,Z<.8?[60,44,44]:null);}
    else if(k===1){const w=Math.round(14.5/Z);cut3Hut(L,Math.round(x-w/2),Math.round(y),w,RF[Math.abs(i)%5],WL[(Math.abs(i)*3)%5],.42,i);}
    else if(k===2){const X0=Math.round(x),Y0=Math.round(y),wc=cut3Hx('#dcd8cc'),dk=[92,92,110],rf=cut3Hx('#4c5570');cut3Hut(L,X0-13,Y0,22,'#565c74','#dcd8cc',.6,2);for(let j=0;j<21;j++)for(let q=0;q<8;q++)L.set(X0-19+q,Y0-21+j,cut3Mix(wc,dk,q>5?.5:q===0?0:.12));for(let j=0;j<20;j++){const hw=(20-j)/20*5;for(let q=-Math.round(hw);q<=hw;q++)L.set(X0-15+q,Y0-22-j,cut3Mix(rf,[236,232,220],q<-hw*.4?.38:0));}L.box(X0-15,Y0-46,1,5,[232,196,120]);L.box(X0-16,Y0-44,3,1,[232,196,120]);L.box(X0-17,Y0-17,3,4,[60,60,78]);L.set(X0-16,Y0-9,[255,206,120]);}
    else{const X0=Math.round(x),Y0=Math.round(y);cut3Hut(L,X0-30,Y0,15,'#6a2f3a','#e0bc74',1,1);cut3Hut(L,X0-52,Y0-2,17,'#74382e','#9a4a38',0,1);for(let q=-26;q<=26;q++){const h=Math.round(9*Math.pow(Math.cos(q/26*1.57),.8));for(let j=0;j<h;j++)L.set(X0+22+q,Y0+4-j,L.q(FD[1],cut3Cl(.55-q/70+(j>h-2?.4:0)-(h-j)*.02,0,.99),X0+q,Y0-j,.6));}L.box(X0+22,Y0-14,1,10,[44,34,48]);L.box(X0+19,Y0-11,7,1,[44,34,48]);L.box(X0+21,Y0-10,3,5,[44,34,58]);L.box(X0+21,Y0-16,3,3,[190,92,40]);}}
  yield;// the edge, this side: wet grass, a gravel pull-off, and the road
  const N=cut3Ras(W,H),ed=x=>456+cut3Fbm(x/50,4,3)*12-6,GR=cut3Rmp('#3a4030','#4e563a','#687046','#868a56','#a8a66c'),GV=cut3Rmp('#5e5850','#787064','#928878','#aca08c','#c8bca4'),AS=cut3Rmp('#33343e','#40424c','#50525c','#666872','#8c929a','#bcc4c6');
  N.land(ed,(x,y,d)=>{const gv=Math.min(y-478-cut3Fbm(x/36,3,2)*10,(560-y))+ (Math.abs(x-420)>330?-(Math.abs(x-420)-330)*.4:0)+(cut3Vn(x/7,y/4)-.5)*7;if(y>556+cut3Vn(x/11,3)*3&&y<640){const sh=cut3Fbm(x/46,y/7,3);return N.q(AS,cut3Cl(.24+(cut3Hn(x,y)-.5)*.2+Math.max(0,sh-.56)*2.2+(Math.abs(y-602)<2&&(x%64)<40?.6:0),0,.99),x,y,.6);}
    if(gv>0){const pd=cut3Fbm(x/34+3,y/9+8,3);if(pd>.665&&gv>5)return N.q(WA,cut3Cl(.3+(pd-.665)*5,0,.99),x,y,.8);return N.q(GV,cut3Cl(.48+(cut3Hn(x>>1,y)-.5)*.6+(cut3Fbm(x/22,y/8,2)-.5)*.8-(pd>.63&&gv>5?.3:0),0,.99),x,y,.5);}
    return N.q(GR,cut3Cl(.36+(cut3Fbm(x/15,y/6,3)-.5)+(cut3Hn(x,y>>2)-.5)*.3+(d<3?.3:0),0,.99),x,y,.6);});
  yield;for(let i=0;i<520;i++){const x=Math.round(cut3Hn(i,71)*W),y=Math.round(ed(x)+cut3Hn(i,72)*20),h=3+cut3Hn(i,73)*6,l=i&1?1:-1;for(let k=0;k<h;k++)N.set(x+(k>h*.6?l:0),y-k,GR[Math.min(4,1+(k/h*4|0))]);}
  for(let x=18;x<W;x+=52){const y=Math.round(ed(x)+13);N.box(x-3,y-17,6,18,[52,44,44]);N.box(x-2,y-17,3,17,[150,140,126]);N.box(x-2,y-14,4,3,[196,92,60]);for(let q=0;q<52;q++){const s=Math.round(Math.sin(q/52*3.14)*3);N.set(x+q+3,y-13+s,[74,74,82]);N.set(x+q+3,y-12+s,[176,178,176]);}}
  yield;// a maple's branches, close, over the top corner
  const B=cut3Ras(W,300),br=(x0,y0,a,l,w,s)=>{for(let i=0;i<l;i++){const x=x0+Math.cos(a)*i,y=y0+Math.sin(a)*i+Math.sin(i*.09+s)*2;for(let q=0;q<Math.max(1,w*(1-i/l));q++)B.set(x,y+q,q?[34,24,30]:[74,54,54]);if(i>l*.25&&cut3Hn(i,s)>.35){const lx=x+(cut3Hn(i,s+1)-.5)*26,ly=y+(cut3Hn(i,s+2)-.3)*24,c=TR[cut3Hn(i,s+3)>.6?1:0][1+((cut3Hn(i,s+4)*4)|0)];for(let u=-3;u<=3;u++)for(let vv=-2;vv<=2;vv++)if(Math.abs(u)+Math.abs(vv)*1.3<2.6+cut3Hn(u+i,vv+s))B.set(lx+u,ly+vv,vv<0?c:cut3Mix(c,[30,20,30],.35));}}};
  for(let i=0;i<11;i++)br(-10,10+i*13,.22-i*.03+cut3Hn(i,1)*.3,170+cut3Hn(i,2)*110,5,i+2);for(let i=0;i<8;i++)br(W+10,8+i*12,3.0+cut3Hn(i,4)*.3,130+cut3Hn(i,5)*90,4,i+31);
  yield;// light coming down through the break in the cloud
  const G=cut3Mk(W,H),gg=G.g;for(const [x,w,a] of [[500,56,.07],[500,34,.07],[560,84,.08],[560,56,.08],[640,44,.06],[640,24,.05],[430,30,.05]]){const q=gg.createLinearGradient(0,120,0,410);q.addColorStop(0,`rgba(255,240,200,0)`);q.addColorStop(.25,`rgba(255,240,200,${a})`);q.addColorStop(1,'rgba(255,240,200,0)');gg.fillStyle=q;gg.beginPath();gg.moveTo(x-w*.3,110);gg.lineTo(x+w*.3,110);gg.lineTo(x+w*.7-60,420);gg.lineTo(x-w*.9-60,420);gg.fill();}
  const M=[];for(const m of [[40,'#dfe2d8',.8,2],[34,'#dcdfd4',.7,5],[56,'#e4e6da',.34,9],[72,'#e2e6e0',.8,11]]){yield;M.push(cut3Mist(W,...m));}yield;
  return [{c:sk.done(),p:.2},{c:f.done(),p:.45},{p:.45,draw:cut3Falls},{c:M[0],p:.5,y:250,dx:3},{c:L.done(),p:.75},{p:.75,draw:cut3Train},{c:v.done(),p:.75},{c:M[1],p:.75,y:264,dx:-3},{p:.75,draw:cut3Smokes},{c:M[2],p:.8,y:322,dx:4},{c:G,p:.6,add:'lighter'},{c:M[3],p:.86,y:398,dx:-7},{c:N.done(),p:1},{p:1,draw:cut3RimCast},{c:B.done(),p:1.35,y:104}];}
function cut3Falls(g,t){for(let y=212;y<272;y++){const w=3+(y-212)*.05,o=Math.floor(t*26);for(let i=-Math.ceil(w);i<=w;i++){const n=cut3Hn(i+40,(y-o)>>2);g.fillStyle=n>.66?'#ffffff':n>.3?'#e6ebe4':'#c2ccca';g.fillRect(648+i+Math.round(Math.sin(y*.08)),y,1,1);}}for(let i=0;i<16;i++){const u=(t*.3+cut3Hn(i,2))%1;g.fillStyle=`rgba(240,242,234,${.4*(1-u)})`;g.fillRect(Math.round(648+(cut3Hn(i,3)-.5)*44*(.3+u)),Math.round(276-u*18),4,2);}}
// the train: long, black, its windows lit. C.train: when it came onto the viaduct
function cut3Train(g,t,C){if(C.train===undefined)return;const u=C.t-C.train,hx=-20+u*34,dy=226;g.save();g.beginPath();g.rect(0,0,580,400);g.clip();
  for(let i=0;i<34;i++){const s=(t*.9+i*.41)%14,x=hx-8-s*22,a=cut3Cl(1-s/13,0,1);if(hx-s*34<-60||x>585)continue;const r=3+s*1.5;g.fillStyle=`rgba(${70+s*9|0},${72+s*9|0},${82+s*8|0},${(.6*a).toFixed(2)})`;const yy=dy-16-s*3.4+Math.sin(i*2.2+t)*2;g.fillRect(Math.round(x-r),Math.round(yy-r*.6),Math.round(r*2),Math.round(r*1.2));g.fillRect(Math.round(x-r*.6),Math.round(yy-r),Math.round(r*1.2),Math.round(r*2));}
  const c='#100e16',m='#2a2834',lt='#ffcf7c';for(let i=0;i<13;i++){const x=Math.round(hx-32-i*29);if(x<-40)continue;cut3P(g,x,dy-9,27,8,c);cut3P(g,x+1,dy-10,25,1,m);cut3P(g,x+27,dy-3,2,1,c);cut3P(g,x+3,dy-1,5,1,'#000');cut3P(g,x+19,dy-1,5,1,'#000');for(let k=0;k<6;k++)if(i!==0)cut3P(g,x+2+k*4,dy-7,2,2,(i*7+k*3)%11===0?'#3a3440':lt);}
  const x=Math.round(hx);cut3P(g,x-4,dy-8,26,7,c);cut3P(g,x-3,dy-9,22,1,m);cut3P(g,x-5,dy-12,8,11,c);cut3P(g,x-6,dy-13,10,1,m);cut3P(g,x-3,dy-10,4,3,lt);cut3P(g,x+15,dy-13,3,5,c);cut3P(g,x+8,dy-10,3,2,c);cut3P(g,x+22,dy-7,2,5,m);cut3P(g,x+23,dy-6,1,2,'#fff2c0');cut3P(g,x+22,dy-1,4,1,c);g.restore();}
function cut3Smokes(g,t){for(const [X,Z,s] of [[.16,1.06,1],[.5,1.12,2],[.78,.97,3],[-1.13,.72,4],[.22,.94,5],[-2.1,.92,6]]){const [x0,y0]=cut3Vp(X,Z);for(let i=0;i<9;i++){const u=((t*.09+i/9+s*.13)%1),a=.5*(1-u)*Math.min(1,u*8);g.fillStyle=`rgba(226,226,220,${a.toFixed(2)})`;const r=1+u*3.4;g.fillRect(Math.round(x0+4+u*20+Math.sin(u*7+s)*2-r),Math.round(y0-12/Z-u*30-r),Math.round(r*2),Math.round(r*2));}}}
// the car on the pull-off and you at the edge, the same as on the set behind it
function cut3RimCast(g,t,C){if(C.setN!=='rim')return;const [ax,ay]=CUT3.wides.valley_rain.anchor;for(const a of Object.values(C.act)){if(!a.vis)continue;cut3Who(g,a,Math.round(ax+a.x*PPM),Math.round(ay+a.z*PPM),C);}}
CUT3.wides.valley_rain={w:900,h:640,anchor:[420,492],rest:{x:450,y:316,z:1},tall:{x:470,y:330,z:1},z0:2,vig:.42,make:cut3ValleyMake};
// ---------------------------------------------------------------- the drive in. The car: its fifteen turns (one every nine degrees from up and to the right
// round to straight down the page), a little lift and settle over the bumps, and spray off the wet
const cut3Car=o=>Object.assign({yaw:0,by:0,hw:0,sh:false,draw(g,x,y,t,C,a){const f=cut3Cl(Math.round(4+a.yaw/9),0,14),v=a.v||0,b=v>.5?(Math.floor(t*11)%5===0?1:0):0;{const W=Math.cos(a.yaw*Math.PI/180)<-.05,q=W?180-((a.yaw%360)+360)%360:a.yaw;drawSpr('car_east',x,y-b+Math.round(a.by||0),'yaw','S',W?cut3Cl(Math.round(4+q/9),0,14):f,{ctx:g,flip:W});}
  if(v>2)for(let i=0;i<14;i++){const u=(t*3.2+cut3Hn(i,3))%1,r=a.yaw*Math.PI/180,bx=-Math.cos(r)*58,bz=-Math.sin(r)*52;cut3P(g,Math.round(x+bx-Math.cos(r)*u*34+(cut3Hn(i,4)-.5)*26*Math.abs(Math.sin(r))),Math.round(y+16+bz-Math.sin(r)*u*30-Math.sin(u*3.14)*(5+cut3Hn(i,5)*9)),2,1,a.dry?(i&1?'rgba(196,170,130,.5)':'rgba(150,126,96,.45)'):i&1?'rgba(214,224,226,.8)':'rgba(168,182,190,.7)');}}},o);
CUT3.sets.rim={x0:0,z0:0,bg:'#3c3e48',under(g,C,t){const W=CUT3.wides.valley_rain,[ax,ay]=W.anchor,k=C.vk||1,cx=W.rest.x,cy=W.rest.y,VX=ax+C.vx,VY=ay+C.vy,bx=Math.round(C.vx)-C.bx,by=Math.round(C.vy)-C.by;cut3WideMake(W);
    for(const L of W.L){if(L.draw===cut3RimCast||L.p>1.2)continue;const s=(1+(k-1)*Math.min(1.6,L.p))/k,X=cx+(VX-cx)*L.p,Y=cy+(VY-cy)*L.p;g.save();g.setTransform(s,0,0,s,Math.round(bx-X*s),Math.round(by-Y*s));if(L.c){if(L.add)g.globalCompositeOperation=L.add;g.drawImage(L.c,(L.x||0)+(L.dx?Math.round(L.dx*t):0),L.y||0);if(L.dx)g.drawImage(L.c,(L.x||0)+Math.round(L.dx*t)-L.c.width*Math.sign(L.dx),L.y||0);}else L.draw(g,t,C,{});g.restore();}}};
CUT3.sets.ramp={x0:-24,z0:-15,bg:'#2c3a26',road:[[-26,-5],[-9,-5],[-3.6,-4.3],[.6,-2.2],[3,1.2],[3.8,5],[3.9,30]],
  make(){const rd=cut3Way(this.road,2.05),wet=(x,z)=>rd(x,z)-1.1;return cut3Ground(50,42,-24,-15,'grass',[['forest',(x,z)=>rd(x,z)+2.1,2.8,1],['gravel',(x,z)=>rd(x,z)+.4,.7,1],['tar',rd,.05]],(g,X,Z)=>{cut3Dress(g,X,Z,[-24,-14,26,26],520,(x,z)=>rd(x,z)>-.6,.5);
      // the wet shining on it, its two lines, and the crack that crosses it
      for(let i=0;i<900;i++){const x=-24+cut3Hn(i,1)*50,z=-15+cut3Hn(i,2)*42,q=rd(x,z);if(q<.25)continue;const n=cut3Fbm(x*.5,z*1.6,2);if(n<.5)continue;cut3P(g,X(x),Z(z),6+cut3Hn(i,3)*18|0,1+(i&1),i&3?'rgba(150,166,180,.26)':'rgba(206,216,220,.34)');}
      const P=this.road;for(let i=1;i<P.length;i++){const [a,b]=[P[i-1],P[i]],L=Math.hypot(b[0]-a[0],b[1]-a[1]);for(let d=0;d<L;d+=.06){const u=d/L,x=a[0]+(b[0]-a[0])*u,z=a[1]+(b[1]-a[1])*u;if(((d+i*.3)%1.5)<.8)cut3P(g,X(x)-1,Z(z)-1,3,3,cut3Hn(d*40|0,i)>.2?'#c8b070':'#9a8a60');}}});},
  props:[...[[-21,-9.2,'maple_red'],[-17.4,-8.6,'oak_russet'],[-13.4,-9.4,'maple_orange'],[-9.6,-8.4,'maple_gold'],[-5.6,-8.9,'maple_red'],[-1.4,-7.8,'oak_russet'],[2.8,-7.4,'spruce_0'],[5.4,-5.2,'maple_orange'],[8.4,-2.6,'maple_red'],[8.6,2.2,'oak_russet'],[9.6,6.6,'maple_gold'],[8.8,11.6,'maple_red'],[10.4,16.2,'spruce_0'],[12.6,-6.6,'maple_gold'],[13.6,0,'spruce_1'],[14.6,5,'maple_orange'],[15,11,'oak_russet'],[-20,-.4,'maple_orange'],[-15.6,.8,'maple_red'],[-10.6,.2,'maple_gold'],[-6.2,1.8,'oak_russet'],[-3.2,6.2,'maple_red'],[-6.8,7.4,'spruce_1'],[-3.6,12.4,'maple_orange'],[-9.4,4.6,'maple_gold'],[-13,6,'oak_russet'],[-8.6,12.6,'maple_red']].map(([x,z,s])=>({s,x,z})),{s:'sign:MARROW HOLLOW',x:.5,z:9.2},{s:'bush_red',x:-.4,z:4.6},{s:'bush_gold',x:7,z:6.6},{s:'bush_green',x:6.8,z:-3.6}]};
// the card on the seat beside you
CUT3.wides.seat_card={w:760,h:560,anchor:[380,280],rest:{x:380,y:286,z:1},vig:.7,make(){const W=760,H=560,R=cut3Ras(W,H),LE=cut3Rmp('#1c0c10','#2e1216','#46191a','#5e2420','#7a342a','#9a4c3a');
    R.fill((x,y)=>{const back=y<196,sp=back?58:64,xx=back?x:(x-380)*(1-(y-196)/1500)+380,c=((xx+14)%sp)/sp,a=Math.abs(c-.5)*2;let v=.56-Math.pow(a,5)*.62-(back?.12+(196-y)/900:(y-196)/1100)+(cut3Fbm(x/20,y/20,3)-.5)*.24+(cut3Hn(x,y)-.5)*.05-(x-300)/2600;if(Math.abs(y-196)<9)v-=.42*(1-Math.abs(y-196)/9);if(!back&&y>200&&y<207)v+=.12;const st=a>.955&&(y%9)<5;return st?LE[4]:R.q(LE,cut3Cl(v,0,.99),x,y,.7);});
    // the road map, folded, half under the card; a pair of gloves
    const quad=(x0,y0,w,h,sk,f)=>{for(let j=0;j<h;j++)for(let i=0;i<w;i++){const c=f(i,j);if(c)R.set(x0+i+j*sk,y0+j-i*sk*.9,c);}};
    quad(118,250,236,170,.10,(i,j)=>{const fd=((i%59)/59);let c=cut3Mix([196,204,176],[156,160,140],fd*.55+(cut3Hn(i>>1,j>>1)-.5)*.1);const r=Math.abs(j-60-Math.sin(i*.04)*24)<1.6||Math.abs(i-150-Math.sin(j*.05)*16)<1.6;if(r)c=[176,84,60];else if(Math.abs(j-110-Math.sin(i*.03+1)*14)<2.5)c=[110,146,166];else if(cut3Fbm(i/22,j/22,2)>.56)c=cut3Mix(c,[118,146,104],.6);if(i<2||j<2||i>233||j>167)c=[84,70,64];return c;});
    const shp=(x0,y0,w,h,sk,a)=>{for(let j=0;j<h;j++)for(let i=0;i<w;i++){const x=x0+i+j*sk|0,y=y0+j-i*sk*.9|0;if(x<0||y<0||x>=W||y>=H)continue;const o=(y*W+x)*4;for(let q=0;q<3;q++)R.D[o+q]*=a;}};shp(268,214,268,176,.055,.55);
    quad(258,204,268,172,.055,(i,j)=>{const e=Math.min(i,j,267-i,171-j);if(e<1)return [70,56,56];if(e<9)return [26,22,30];if(e<11)return [240,230,206];if(e<12)return [90,80,80];return cut3Mix([244,234,212],[222,208,180],cut3Cl((i+j)/520+(cut3Fbm(i/30,j/30,3)-.5)*.5,0,1));});
    return [{c:R.done(),p:1},{p:1,draw(g,t,C){g.save();g.setTransform(g.getTransform().multiply(new DOMMatrix([1,-.05,.055,1,258,204])));g.textAlign='center';g.fillStyle='#2a2028';g.font="26px 'Hollow Pixel',monospace";g.fillText('Elias Hollow',134,82);g.fillStyle='#5a4a4a';g.font="16px 'Hollow Pixel',monospace";g.fillText('Service at ten.',134,122);cut3P(g,104,94,60,1,'#8a7868');cut3P(g,131,34,6,20,'#4a3c42');cut3P(g,126,39,16,5,'#4a3c42');g.restore();
        // the light of the road coming and going through the window
        for(let i=0;i<5;i++){const u=((t*.62+i*.2)%1),x=-260+u*1240,w=70+cut3Hn(i,2)*90;g.fillStyle='rgba(8,4,14,.30)';g.beginPath();g.moveTo(x,0);g.lineTo(x+w,0);g.lineTo(x+w-170,560);g.lineTo(x-170,560);g.fill();}g.fillStyle='rgba(255,226,176,.05)';g.fillRect(0,0,760,560);}}];}};
CUT3.scenes.drive_in={set:'rim',light:'day',mus:'',fadeIn:1.6,cast:{car:cut3Car({at:[-19,.1,'E']}),you:{at:[-3.3,-.7,'N'],vis:false}},beats:[
  {run(C){C.drv={a:-19,b:-3.5,t0:C.t,T:3.6};C.act.car.v=6;},cam:{x:-1.2,z:-1.15,k:2,t:0,xp:-1.4,kp:2},sfx:[['engine',1]],wait:2.9},
  {sfx:'brake',wait:1.1},
  {sfx:[['engine',0],'latch'],wait:.55},
  {run(C){C.act.you.vis=true;},walk:{you:[[-1,-.8],[.55,-1.06]]},sp:1.5,face:{you:'N'},cam:{x:-.6,z:-1.15,k:2,t:3,xp:0},wait:'walk'},
  {wait:.5},
  {wide:'valley_rain',from:[0,0],z0:2,t:4.8,mus:'valley',run(C){C.train=C.t-3.4;},wait:'wide'},
  {run(C){cut3PanTo(C,{x:516,y:310,z:1,t:9.5,e:'io',p:{x:492,y:322}});},sfx:'whistle',wait:9},
  {wide:null,from:[0,0],t:2.6,wait:'wide'},
  {dir:{you:'S'},wait:.35},{walk:{you:[[-1,-.8],[-2.6,-.72]]},sp:2.2,wait:.9},
  {card:'seat_card',sfx:[['engine',1],'latch'],wait:4.4},
  {card:null,set:'ramp',gone:['you'],run(C){C.drv=null;C.act.car.v=7;C.ride={d:4,sp:6.2,p:CUT3.sets.ramp.road};cut3Ride(C,0);C.cam.x=C.act.car.x+3;C.cam.z=C.act.car.z+.4;},cam:{k:1.5,t:0,kp:1},wx:'leaves',wait:3.1},
  {sfx:'bell1',run(C){C.ride.hold=1;},cam:{x:2.9,z:7.4,k:1.5,t:1.9,e:'io',kp:1},wait:3.4},
  {fade:[1,1.2],sfx:[['engine',0]],wait:1.2}],
  tick(C,dt){const c=C.act.car;if(!c)return;if(C.drv){const q=C.drv,u=cut3Cl((C.t-q.t0)/q.T,0,1),w=C.t-q.t0-q.T;c.x=q.a+(q.b-q.a)*(1-Math.pow(1-u,2.1));c.v=u<1?7*(1-u):0;c.by=w>0?2.4*Math.exp(-w*5)*Math.sin(w*16):0;}
    if(C.ride)cut3Ride(C,dt);}};
// along a road: the car keeps to it, turning over its own length, and the camera comes after, with a little weight
function cut3Ride(C,dt){const r=C.ride,c=C.act.car;r.d+=r.sp*dt;const at=d=>{let q=d;const P=r.p;for(let i=1;i<P.length;i++){const L=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]);if(q<=L||i===P.length-1){const u=q/L;return [P[i-1][0]+(P[i][0]-P[i-1][0])*u,P[i-1][1]+(P[i][1]-P[i-1][1])*u];}q-=L;}};
  const a=at(r.d-1.9),b=at(r.d+1.9);c.x=(a[0]+b[0])/2;c.z=(a[1]+b[1])/2;const y=Math.atan2(b[1]-a[1],b[0]-a[0])*180/Math.PI;r.y=r.y===undefined?y:r.y+(y-r.y)*Math.min(1,dt*7);c.yaw=r.y;
  if(!r.hold&&dt){const T=cut3Tall()?1.6:2.6,tx=c.x+Math.cos(y*Math.PI/180)*T,tz=c.z+Math.sin(y*Math.PI/180)*T,k=Math.min(1,dt*2.6);C.cam.x+=(tx-C.cam.x)*k;C.cam.z+=(tz-C.cam.z)*k;}}
// ---------------------------------------------------------------- close-ups: solid things and hands, painted twice, by the moon and by the flame, and
// shown through the light the flame throws. An old man's hand is a handful of tapering limbs, each lit as a round thing
const CUT3_SK={warm:cut3Rmp('#2a100c','#4e2214','#7c3e22','#aa6236','#d08c52','#ecb87a','#fbdca4'),cool:cut3Rmp('#07070f','#0c0d19','#131626','#1b2034','#252c44','#303a54','#3c4864')};
const CUT3_WL={warm:cut3Rmp('#1c0e0a','#35190f','#563018','#7a4a26','#a06a3a','#c08c54'),cool:cut3Rmp('#06070e','#0a0b16','#0f1220','#161a2c','#1e243a','#283048')};
const CUT3_BR={warm:cut3Rmp('#24120a','#54300f','#8e5a1a','#c48a2c','#ecbc54','#ffe9a4'),cool:cut3Rmp('#06070e','#0b0d18','#121626','#1c2236','#2a344c','#465470')};
// a hand: parts, the far ones first, each {k: skin, wool or shirt, L: limbs [x0,y0,r0,x1,y1,r1] run together smoothly, c: creases [x,y,angle,length],
// n: a nail [x,y,angle,size]}; turned by a, scaled, set at ox,oy; lit from lx,ly
function cut3Limbs(R,P,m,ox,oy,a,sc,lx,ly){const ca=Math.cos(a||0),sa=Math.sin(a||0),s=sc||1,ll=Math.hypot(lx,ly,.8);lx/=ll;ly/=ll;const lz=.8/ll,f=(x,y)=>[ox+(x*ca-y*sa)*s,oy+(x*sa+y*ca)*s];
  for(const G of P){const L=G.L.map(q=>[...f(q[0],q[1]),q[2]*s,...f(q[3],q[4]),q[5]*s]),k=G.s===undefined?6*s:G.s*s;let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const q of L){const r=Math.max(q[2],q[5])+3;x0=Math.min(x0,q[0]-r,q[3]-r);x1=Math.max(x1,q[0]+r,q[3]+r);y0=Math.min(y0,q[1]-r,q[4]-r);y1=Math.max(y1,q[1]+r,q[4]+r);}
    x0=Math.floor(x0);y0=Math.floor(y0);const w=Math.ceil(x1)-x0,h=Math.ceil(y1)-y0,Z=new Float32Array(w*h).fill(-99);
    for(const q of L){const dx=q[3]-q[0],dy=q[4]-q[1],dd=dx*dx+dy*dy||1;for(let y=0;y<h;y++)for(let x=0;x<w;x++){const X=x+x0-q[0],Y=y+y0-q[1],t=cut3Cl((X*dx+Y*dy)/dd,0,1),d=Math.hypot(X-dx*t,Y-dy*t),r=q[2]+(q[5]-q[2])*t,z=d<r?Math.sqrt(r*r-d*d):(r-d)*1.6,o=y*w+x,b=Z[o],e=Math.max(0,k-Math.abs(z-b));Z[o]=Math.max(z,b)+e*e/(4*k);}}
    const rm=(G.k==='wool'?CUT3_WL:G.k==='shirt'?CUT3_SHT:CUT3_SK)[m],n=rm.length,C=(G.c||[]).map(q=>[...f(q[0],q[1]),q[2]+(a||0),q[3]*s]);
    for(let y=1;y<h-1;y++)for(let x=1;x<w-1;x++){const o=y*w+x;if(Z[o]<=0)continue;const X=x+x0,Y=y+y0;if(Z[o-1]<=0||Z[o+1]<=0||Z[o-w]<=0||Z[o+w]<=0){R.set(X,Y,rm[0]);continue;}
      const gx=(Z[o+1]-Z[o-1])/2,gy=(Z[o+w]-Z[o-w])/2,nl=Math.hypot(gx,gy,1),dt=(-gx*lx-gy*ly+lz)/nl;let v=.12+.80*Math.max(0,dt)*(.5+.5*Math.max(0,dt));
      if(G.k==='wool')v+=(cut3Hn(X>>1,Y)-.5)*.2+(((X+Y)&3)===0?-.05:0);else if(G.k==='shirt'){v+=((X+Y*2)%9<1||(X*2-Y+999)%11<1)?-.13:0;}else{v+=(cut3Vn(X/5,Y/5)-.5)*.1+(cut3Vn(X/2.6+9,Y/2.6)>.86?-.07:0);for(const q of C){const dx=X-q[0],dy=Y-q[1],u=dx*Math.cos(q[2])+dy*Math.sin(q[2]),t=-dx*Math.sin(q[2])+dy*Math.cos(q[2]);if(Math.abs(u)<q[3]&&Math.abs(t+u*u*.03/s)<.75)v-=.2*(1-Math.abs(u)/q[3]);else if(Math.abs(u)<q[3]&&t+u*u*.03/s>=.75&&t+u*u*.03/s<1.9)v+=.06;}}
      R.set(X,Y,rm[cut3Cl(Math.floor(v*n+CUT3_BAY[(Y&3)*4+(X&3)]*.5),1,n-1)]);}
    if(G.n){const [nx,ny]=f(G.n[0],G.n[1]),an=G.n[2]+(a||0),r=G.n[3]*s;for(let y=-r-1;y<=r+1;y++)for(let x=-r*1.4-1;x<=r*1.4+1;x++){const u=(x*Math.cos(an)+y*Math.sin(an))/(r*1.35),v=(-x*Math.sin(an)+y*Math.cos(an))/r,d=u*u*u*u+v*v;if(d<1)R.set(nx+x,ny+y,d>.7?rm[2]:u<-.45?rm[n-1]:rm[n-2]);}}}}
const CUT3_SHT={warm:cut3Rmp('#1e1c24','#3a3a48','#5e6272','#8a8e9a','#b8b8b8','#dcd6c8'),cool:cut3Rmp('#06070e','#0c0e1a','#141829','#1e2439','#2a334c','#38445f')};
// from the right: thumb and forefinger meet at 0,0, the arm goes off to the right
const CUT3_PINCH=[{k:'wool',L:[[108,18,25,230,50,33]]},{k:'shirt',L:[[92,14,19.5,112,19,21]]},
  {L:[[50,24,9,37,34,7.8],[37,34,7.8,44,45,6.4]],c:[[38,33,.6,5]]},{L:[[46,13,10,26,24,8.6],[26,24,8.6,32,38,7]],c:[[27,24,.5,6]]},{L:[[42,2,11,18,11,9],[18,11,9,22,27,7.4]],c:[[19,10,.4,6]]},
  {s:9,L:[[84,13,18,62,8,24],[62,8,24,46,2,17],[42,-10,12,17,-19,9],[17,-19,9,2,-6,6.8]],c:[[17,-19,2.2,6],[19.5,-18,2.2,6],[8,-11,2.4,4],[70,-7,1.3,6],[42,-14,2.0,7]],n:[3.5,-9.5,2.25,3.4]},
  {s:8,L:[[64,16,15,40,16,11.5],[40,16,11.5,20,10,9.2],[20,10,9.2,3,3.5,7]],c:[[22,10,1.8,6],[24.5,11,1.8,6],[46,14,1.7,6]],n:[5.5,3,3.5,3.7]}];
// a fist round something that hangs from it, the arm going up and off to the right
const CUT3_GRIP=[{k:'wool',L:[[34,-70,25,84,-170,32]]},{k:'shirt',L:[[25,-52,18.5,35,-72,20.5]]},{s:8,L:[[24,-50,17,8,-26,19],[8,-26,19,-6,-20,15]],c:[[2,-30,.4,6],[12,-28,.4,6]]},
  {L:[[17,-17,9,17,3,8]],c:[[17,-8,0,6]]},{L:[[8,-16,9.8,8,5,8.6]],c:[[8,-7,0,6]]},{L:[[-3,-16,10,-3,6,9]],c:[[-3,-7,0,6]]},{L:[[-14,-17,9.6,-14,4,8.8]],c:[[-14,-8,0,6]]},{s:7,L:[[-14,-24,10,-20,-10,8.6],[-20,-10,8.6,-9,1,7]],c:[[-19,-11,.2,5]],n:[-10,.5,.7,3.6]}];
// a turned thing (a lamp, its glass, a lantern): r(y) its half width at each height
function cut3Turn(R,cx,y0,y1,r,rm,o){o=o||{};const n=rm.length;for(let y=y0;y<=y1;y++){const w=r(y-y0);if(w<.6)continue;const dr=(r(y-y0+1)-r(y-y0-1))/2;for(let x=-Math.floor(w);x<=w;x++){const u=x/w,nz=Math.sqrt(1-u*u);let v=(o.b||.26)+(o.l||.5)*Math.max(0,u*(o.lx===undefined?-.5:o.lx)+nz*.55-dr*(o.ly||.35))+(o.sp&&Math.abs(u-(o.su||-.42))<.09?.42:0)+(Math.abs(u)>.9?-.18:0);const c=rm[cut3Cl(Math.floor(v*n+CUT3_BAY[(y&3)*4+((cx+x)&3)]*.5),0,n-1)];if(o.a)R.mix(cx+x,y,c,o.a*(Math.abs(u)>.86?2.4:1));else R.set(cx+x,y,Math.floor(w)-Math.abs(x)<1?rm[0]:c);}}}
// a flame: a leaf of light, h high, leaning
function cut3Flame(g,x,y,h,t,lean){const w=h*.27;for(let j=0;j<h;j++){const u=j/h,q=w*Math.sin(Math.pow(u,.62)*Math.PI)*(1-.25*u),dx=Math.sin(t*7+u*3)*u*u*h*.07+(lean||0)*u*u,X=Math.round(x+dx),Y=Math.round(y-j),W=Math.max(.5,q);cut3P(g,Math.round(X-W),Y,Math.round(W*2)||1,1,u>.8?'#ff9a3c':'#ffb84e');if(q>1.6)cut3P(g,Math.round(X-W*.62),Y,Math.max(1,Math.round(W*1.24)),1,'#ffe08a');if(u<.62&&u>.1&&q>2.4)cut3P(g,Math.round(X-W*.3),Y,Math.max(1,Math.round(W*.6)),1,'#fffbe8');if(u<.13)cut3P(g,Math.round(X-W*.6),Y,Math.max(1,Math.round(W*1.2)),1,'#6a86d0');}}

// ---- the window, and the lamp in it. The view through the glass is the hill, and the thing on it with its back to the house
const CUT3_LP={x:372,y:330,W:760,H:560};   // the foot of the lamp, on the sill
// N: another night's picture of it (the lamp run dry: a saucer under it, brimming; no packet; and there's nobody on the post)
function* cut3LampMake(N){const {W,H,x:LX,y:LY}=CUT3_LP,out={};
  for(const m of ['cool','warm']){const R=cut3Ras(W,H),w=m==='warm',PL=w?cut3Rmp('#2a130c','#4a2412','#743e1e','#a0602e','#cc8a48','#eeb46a'):cut3Rmp('#040409','#07070f','#0b0c17','#101221','#161a2c','#1d2338'),PN=w?cut3Rmp('#3a2418','#6a4a30','#9a7650','#c4a078','#e8c89c','#fae6c0'):cut3Rmp('#0a0b14','#10131f','#181d2d','#22293d','#2e3750','#3c4866');
    // the wall, papered; the window's frame and its four panes; the sill
    for(let y=0;y<H;y++)for(let x=0;x<W;x++){let v=.38+(cut3Fbm(x/24,y/24,2)-.5)*.3;const st=((x+4)%26);if(st<2)v-=.14;if(((x%26)-13)**2+(((y+((x/26|0)&1)*17)%34)-17)**2<9)v+=.16;v-=Math.hypot((x-LX)/900,(y-LY+60)/800);R.set(x,y,R.q(PL,cut3Cl(v,0,.99),x,y,.7));}yield;
    const wx0=214,wx1=560,wy0=22,wy1=346;for(let y=wy0;y<wy1;y++)for(let x=wx0;x<wx1;x++){const e=Math.min(x-wx0,wx1-1-x,y-wy0,wy1-1-y),mx=Math.abs(x-387),my=Math.abs(y-176);if(e<16||mx<6||my<6){let v=.5+(cut3Vn(x/3,y/18)-.5)*.2;if(e<16)v+=(e<2?-.36:e<5?.2:e>13?-.28:0);else{const q=mx<6?mx:my;v+=q>4?-.3:q<2?.16:0;}v+=(x-LX)*(w?-.0007:.0003);R.set(x,y,R.q(PN,cut3Cl(v,0,.99),x,y,.5));continue;}
      // night outside: the sky, the hill, him
      let c;const hy=236+Math.pow((x-470)/130,2)*26;const sk=cut3Rmp('#070a18','#0b1024','#111932','#1a2643','#263655','#354a6c');if(y>hy)c=R.q(cut3Rmp('#03040a','#060812','#0a0e1b','#101626'),cut3Cl(.5-(y-hy)/160+(cut3Hn(x,y>>1)-.5)*.3+(y-hy<2?.5:0),0,.99),x,y,.8);else{const d=Math.hypot(x-508,y-104);c=d<19?(cut3Vn(x/6,y/6)>.62?[204,214,226]:[232,238,240]):R.q(sk,cut3Cl(.12+(y-40)/270+Math.max(0,1-d/120)*.5,0,.99),x,y,1);if(cut3Hn(x,y)>.9983&&d>30)c=[190,204,236];}
      if(w){const rf=Math.max(0,1-Math.hypot((x-LX-34)/60,(y-LY+104)/74));c=cut3Mix(c,[255,176,86],rf*.5);}R.set(x,y,c);}yield;
    {const S='#04050b',X=470,Y=240;const p=(x,y,a,b)=>R.box(X+x,Y+y,a,b,cut3Hx(S));p(-1,-52,3,54);p(-17,-40,35,2);if(!N){p(-7,-41,15,8);p(-8,-34,17,12);p(-9,-24,19,8);p(-22,-39,6,3);p(17,-39,6,3);p(-24,-37,3,6);p(22,-37,3,6);for(let j=-6;j<=6;j++){const h=Math.round(Math.sqrt(49-j*j)*1.05);p(-h,-59+j,h*2,1);}p(0,-67,2,3);for(const [a,b] of [[-7,-61],[-6,-63],[-4,-65],[-1,-66]])R.set(X+a,Y+b,[120,144,176]);}R.box(X-17,Y-41,34,1,[64,82,110]);}
    for(let y=wy1-2;y<H;y++)for(let x=0;x<W;x++){const d=y-wy1+2,bd=d<44;if(!bd&&d<52){R.set(x,y,PL[0]);continue;}if(!bd){let v=.3+(cut3Vn(x/40,y/2.2)-.5)*.3-(d-52)/300-Math.abs(x-LX)/1300;if(((x+20)%118)<2)v-=.24;R.set(x,y,R.q(PL,cut3Cl(v,0,.99),x,y,.7));continue;}let v=.74-d/110+(cut3Vn(x/46,y/1.7)-.5)*.34-Math.abs(x-LX)/1200;if(d<2)v-=.3;if(d>39)v+=.16;if(d>42)v-=.5;R.set(x,y,R.q(PN,cut3Cl(v*.86,0,.99),x,y,.6));}yield;
    // curtains, drawn back; what he keeps on the sill: a seed packet, a tin mug
    for(const [x0,s] of [[176,1],[598,-1]])for(let y=0;y<360;y++){const hw=30+Math.pow(Math.abs(y-250)/250,1.4)*46+(y>250?(y-250)*.1:0);for(let i=0;i<hw;i++){const x=x0+s*(i-22),f=Math.sin(i*.42+y*.012)*.5+.5;const cr=w?cut3Rmp('#5a3420','#94603a','#c89460','#ecc488','#ffe8b8'):cut3Rmp('#06060d','#0b0b16','#111322','#191d30','#232a42');R.set(x,y,R.q(cr,cut3Cl(.16+f*.62+(i>hw-3?-.2:0)-(((i+y)%16)<1?.1:0)-Math.abs(x-LX)/900,0,.99),x,y,.6));}}
    if(N)cut3Saucer(R,LX,LY+11,w);
    const ly=LY;   // the lamp: foot, stem, the font with its oil, the burner and its key
    cut3Turn(R,LX,ly-12,ly+14,y=>y<4?30-Math.pow(4-y,1.6):y<17?31+y*.22:35-(y-17)*.4,CUT3_BR[m],{sp:1,ly:.5});cut3Turn(R,LX,ly-34,ly-11,y=>7+Math.pow(Math.abs(y-11)/11,2)*12+(Math.abs(y-10)<3?4:0),CUT3_BR[m],{sp:1});cut3Turn(R,LX,ly-82,ly-32,y=>{const u=(y-25)/26;return 37*Math.sqrt(Math.max(.02,1-u*u*.93));},w?cut3Rmp('#2a1810','#6a4420','#a8782e','#dcaa50','#f8d890','#fff4d0'):cut3Rmp('#070912','#0d111e','#161c2e','#222b42','#35425e','#56688a'),{sp:1,su:-.5,b:.3});
    cut3Turn(R,LX,ly-98,ly-80,y=>y<4?15:y<9?18:y<14?14:20,CUT3_BR[m],{sp:1});R.box(LX+17,ly-90,16,3,CUT3_BR[m][2]);R.box(LX+31,ly-94,5,11,CUT3_BR[m][3]);R.box(LX+31,ly-94,5,1,CUT3_BR[m][4]);R.box(LX-5,ly-102,11,5,w?[70,44,30]:[14,16,28]);
    const tn=w?cut3Rmp('#2e2822','#5e564a','#948a76','#c8bc9e','#f0e6c6'):cut3Rmp('#080a13','#0f1320','#1a2032','#283148','#3e4a66');cut3Turn(R,250,ly-22,ly+18,y=>17-(y===0?1:0)+(y>37?1:0),tn,{sp:1,lx:.5,su:.4});for(let a=0;a<40;a++){const q=a/40*6.28;R.box(231+Math.cos(q)*8,ly-3+Math.sin(q)*11,2,2,tn[1]);}
    if(!N)for(let j=0;j<46;j++)for(let i=0;i<32;i++){const x=486+i+(j*.12|0),y=ly-26+j-(i*.08|0),e=i<1||j<1||i>30||j>44;let c=w?[232,214,168]:[34,42,62];if(e)c=w?[90,64,44]:[10,12,22];else if(j<11)c=w?[176,60,40]:[22,24,42];else if(Math.hypot(i-16,(j-27)*.9)<8)c=w?(i<14?[226,206,226]:[186,150,190]):[46,54,78];else if(j<20&&Math.abs(i-16)<5-Math.abs(j-16)*.6)c=w?[92,126,66]:[24,32,44];R.set(x,y,c);}
    out[m]=R.done();yield;}
  // the glass, on its own; the hand, holding a match; the hand, empty
  const gl=cut3Ras(90,130);cut3Turn(gl,45,4,118,y=>y<40?13+y*.02:y<96?13+Math.sin((y-40)/56*3.14)*15:14,cut3Rmp('#8a6a4a','#c89a5e','#f0c884','#fff0c8','#ffffff'),{a:.13,sp:1,su:-.55,b:.5});for(const x of [-13,13])for(let y=0;y<115;y++){const r=y<40?13+y*.02:y<96?13+Math.sin((y-40)/56*3.14)*15:14;gl.mix(45+Math.sign(x)*r,4+y,[255,226,170],.55);}for(let i=-12;i<=12;i++){gl.mix(45+i,4,[255,240,210],.6);gl.mix(45+i,118,[255,226,170],.5);}out.glass=gl.done();
  if(!N)for(const m of ['cool','warm']){const h=cut3Ras(330,230);if(m==='warm')for(let i=0;i<46;i++){const x=34+i,y=74+i*.12;h.box(x,y,1,3,i<5?[40,24,20]:[214,170,110]);}else for(let i=0;i<46;i++)h.box(34+i,74+i*.12,1,3,[20,22,34]);cut3Limbs(h,CUT3_PINCH,m,78,82,.1,1.06,m==='warm'?-.9:-.2,m==='warm'?-.25:-.9);out['match'+m]=h.done();
    const e=cut3Ras(330,230);cut3Limbs(e,CUT3_PINCH,m,78,82,.1,1.06,m==='warm'?-.95:-.2,m==='warm'?.1:-.9);out['hand'+m]=e.done();yield;}
  CUT3.wides[N||'lamp_lit'].A=out;return [{p:1,draw:N?cut3BeadDraw:cut3LampDraw}];}
// w.w.t0: when it began. The match is struck; it is held to the wick; it is shaken out; the glass goes over; the key is turned up; and the hand goes
const cut3Track=(K,t)=>{let i=0;while(i<K.length-1&&K[i+1][0]<=t)i++;const a=K[i],b=K[Math.min(K.length-1,i+1)],u=b[0]>a[0]?cut3E.io(cut3Cl((t-a[0])/(b[0]-a[0]),0,1)):0;return a.slice(1).map((v,k)=>v+(b[k+1]-v)*u);};
function cut3LampDraw(g,t,C,w){const A=CUT3.wides.lamp_lit.A,{W,H,x:LX,y:LY}=CUT3_LP,q=w.w||{},T=q.t0===undefined?(q.at||0):C.t-q.t0,wy=LY-104;
  const mh=cut3Track([[0,220,70],[.9,150,-6],[2.3,150,-6],[3.7,34,6],[5.3,34,6],[6,90,30],[6.5,330,90]],T);   // the hand with the match: where its flame is, from the wick
  const gh=cut3Track([[6.4,330,40],[7.9,30,-96],[8.4,30,-96],[9.8,30,-4],[10.3,34,0],[11,46,12],[11.4,42,12],[12.4,42,12],[13.6,360,130]],T);   // the hand with the glass, and then on the key
  const lit=T<5.95&&T>.95,mf=T<.95?0:T<1.2?2.2:T<5.7?1:Math.max(0,(5.95-T)/.25),fl=T<4.4?0:T<6.4?cut3Cl((T-4.4)/1.2,0,1)*.62:T<11.4?.62+(T>9.8?.14:0):T<12.3?.76+(T-11.4)/.9*.3:1.06,f=.95+.05*Math.sin(t*11)+.04*Math.sin(t*27+1);
  const mx=LX+mh[0]+0,my=wy+mh[1]+2,Ls=[];if(mf>0)Ls.push([mx,my-10,150+40*mf*f,.95*Math.min(1.1,mf)*f]);if(fl>0)Ls.push([LX,wy-16,(170+420*fl)*f,cut3Cl(fl*1.5,0,1)*f]);
  const HB=cut3Buf('h',W,H),hb=HB.g;hb.clearRect(0,0,W,H);hb.drawImage(A.warm,0,0);const hands=(gg,k)=>{if(T<6.6)gg.drawImage(A['match'+k],Math.round(mx-34),Math.round(my-74));if(T>6.4&&T<13.7)gg.drawImage(A['hand'+k],Math.round(LX+gh[0]-78+(T>10.3?0:0)),Math.round(wy+gh[1]-82+(T<10.1?-12:0)));};
  hands(hb,'warm');const CB=cut3Buf('c',W,H),cb=CB.g;cb.clearRect(0,0,W,H);cb.drawImage(A.cool,0,0);hands(cb,'cool');
  cut3Lit(g,CB,HB,W,H,Ls);
  if(fl>0||mf>0){const q=fl>0?[LX,wy-18,90+190*fl,.34*fl*f]:[mx,my-8,90,.2*mf*f],G=g.createRadialGradient(q[0],q[1],0,q[0],q[1],q[2]);G.addColorStop(0,`rgba(255,190,96,${q[3]})`);G.addColorStop(.3,`rgba(255,150,64,${q[3]*.42})`);G.addColorStop(1,'rgba(255,120,40,0)');g.save();g.globalCompositeOperation='lighter';g.fillStyle=G;g.fillRect(0,0,W,H);g.restore();}
  if(fl>0)cut3Flame(g,LX,wy+1,Math.round(10+36*fl*f),t,T<9.8?Math.sin(t*5)*3:0);
  if(T>6.4)g.drawImage(A.glass,Math.round(T<10.1?LX+gh[0]-30-45:LX-45),Math.round(T<10.1?wy+gh[1]+4-114+(gh[1]<-4?0:0):wy-114+4));
  if(mf>0)cut3Flame(g,Math.round(mx+2),Math.round(my+1),Math.round(17*Math.min(1.6,mf)*f),t*1.3,T>2.3&&T<3.7?7:1);
  if(T>5.8&&T<7.4)for(let i=0;i<6;i++){const u=T-5.8-i*.08;if(u>0&&u<1.4)cut3P(g,Math.round(LX+60+Math.sin(u*5+i)*4),Math.round(wy+10-u*46),2,2,`rgba(170,160,170,${(.5*(1-u/1.4)).toFixed(2)})`);}}
CUT3.wides.lamp_lit={w:760,h:560,anchor:[372,270],rest:{x:384,y:236,z:1},tall:{x:388,y:270,z:1},vig:.8,make:()=>cut3LampMake()};
// ---- his coat and his hat, on their pegs; and the wall when they have gone, paler where they hung
function* cut3PegMake(){const W=760,H=560,out={},CX=356,HX=500,PY=150;
  const coat=(R,m,ox,oy)=>{const rm=CUT3_WL[m],n=rm.length;for(let y=0;y<268;y++){const u=y/268,sl=y<34?Math.pow(y/34,.62):1,hw=(13+47*sl+16*u)*(1+.02*Math.sin(y*.05));for(let x=-Math.floor(hw);x<=hw;x++){const f=x/hw,arm=Math.abs(f)>.66&&y>26&&y<222,side=x<0?-1:1;if(y>222&&Math.abs(f)>.86)continue;
        let v=.44-f*.2+Math.sin(x*.21+Math.sin(y*.013)*3)*.12*Math.min(1,y/80)+(cut3Vn((ox+x)/2,(oy+y)/1.4)-.5)*.16;if(arm){const a=(Math.abs(f)-.66)/.34;v=.3+Math.sin(a*3.14)*.36-(side>0?.12:0)+(cut3Hn((ox+x)>>1,oy+y)-.5)*.12;if(a<.1)v-=.26;if(y>204)v-=.12+(y>216?.1:0);}
        if(y<30&&Math.abs(x)<hw*.42)v-=.16-y*.002;if(Math.abs(x-3)<1.4&&y>30)v-=.24;if(x<3&&x>-16+y*.16&&y>14&&y<66&&Math.abs(x-(-14+y*.2))<1.5)v-=.2;if(y>236&&y<239)v-=.12;if(Math.floor(hw)-Math.abs(x)<1||y>266||(arm&&y>220))v=0;
        R.set(ox+x,oy+y,rm[cut3Cl(Math.floor(v*n+CUT3_BAY[((oy+y)&3)*4+((ox+x)&3)]*.6),0,n-1)]);}}
    for(let i=0;i<4;i++){const x=ox+11,y=oy+62+i*44;for(let b=-4;b<=4;b++)for(let a=-4;a<=4;a++)if(a*a+b*b<18)R.set(x+a,y+b,a*a+b*b>11?rm[0]:m==='warm'?[a+b<-1?226:176,a+b<-1?178:122,a+b<-1?110:66]:[52,62,88]);}
    for(let j=0;j<34;j++)for(let i=0;i<30;i++)R.mix(ox-46+i,oy+156+j,(i<1||j<1||i>28||j>32||(i%5===0&&j%5<2&&(i<3||i>26||j<3||j>30)))?rm[1]:m==='warm'?[122,92,72]:[24,28,46],.8);
    for(let j=0;j<16;j++)for(let i=-Math.round(9-j*.3);i<=9-j*.3;i++)if(Math.hypot(i/8,(j-7)/8)>.62&&Math.hypot(i/9.5,(j-7)/9)<1)R.set(ox+i,oy-10+j,rm[2]);};
  const hat=(R,m,ox,oy)=>{const st=m==='warm'?cut3Rmp('#3a2410','#7a5424','#b88a3c','#e2b85c','#f8dc8c'):cut3Rmp('#080a13','#10131f','#1c2133','#2a3249','#3c4866'),rd=m==='warm'?cut3Rmp('#4a1210','#8a2418','#c43c28'):cut3Rmp('#0a0a14','#12111e','#1e1c2e');
    for(let y=-34;y<=34;y++)for(let x=-58;x<=58;x++){const d=(x/58)**2+(y/31)**2;if(d>1+(cut3Hn(x>>2,y>>1)-.5)*.05)continue;let v=.62-x/170-y/110+(((Math.floor(Math.atan2(y*1.9,x)*26)+Math.floor(d*9))&1)?.09:-.05);if(d>.93)v-=.4;R.set(ox+x,oy+y,st[cut3Cl(Math.floor(v*5),0,4)]);}
    for(let y=-30;y<=22;y++)for(let x=-31;x<=31;x++){const d=(x/31)**2+((y+4)/25)**2;if(d>1)continue;const band=d>.66;let v=.72-x/90-(y+4)/80+((((x+60)>>1)+((y+60)>>1))&1?.07:-.04);if(d>.95)v=.05;R.set(ox+x,oy+y,band?rd[cut3Cl(Math.floor((.7-x/80-y/90)*3),0,2)]:st[cut3Cl(Math.floor(v*5),0,4)]);}};
  for(const m of ['cool','warm']){const R=cut3Ras(W,H),w=m==='warm',PL=w?cut3Rmp('#2a130c','#4a2412','#743e1e','#98582a','#ba7a3c','#d8a058'):cut3Rmp('#050509','#080811','#0d0f1b','#131726','#1a2033','#222b42');
    for(let y=0;y<H;y++)for(let x=0;x<W;x++){const c=(x+20)%62;let v=.5+(cut3Vn(x/3.4+((x+20)/62|0)*9,y/52)-.5)*.42-(x-300)*.00042;if(c<2)v-=.34;else if(c<4)v+=.1;const pale=Math.hypot((x-CX)/70,(y-PY-140)/150);if(pale<1)v+=.13*Math.min(1,(1-pale)*5);const ph=Math.hypot((x-HX)/60,(y-PY-24)/34);if(ph<1)v+=.13*Math.min(1,(1-ph)*5);
      if(y>PY-20&&y<PY+14){const d=y-PY+20;v=.66+(cut3Vn(x/60,y/2)-.5)*.3-(d>30?.4:d<3?-.16:0);}else if(y>=PY+14&&y<PY+20)v-=.26;R.set(x,y,R.q(PL,cut3Cl(v,0,.99),x,y,.7));}
    for(const x of [212,CX,HX,628]){const b=w?cut3Rmp('#1e1410','#4a3a32','#8a7a6c','#d8c8b0'):cut3Rmp('#05060c','#0e111c','#1c2234','#343f5a');for(let j=0;j<20;j++)for(let i=-3;i<=3;i++)R.set(x+i,PY-10+j+Math.round(j*.2),b[Math.abs(i)>2?0:i<0?3:i<2?2:1]);for(let j=-6;j<=6;j++)for(let i=-6;i<=6;i++)if(i*i+j*j<40)R.set(x+i,PY+10+j,b[i*i+j*j>28?0:i+j<-3?3:i+j<3?2:1]);}
    out['wall'+m]=R.done();yield;const c=cut3Ras(200,300);coat(c,m,100,14);out['coat'+m]=c.done();const h=cut3Ras(130,84);hat(h,m,65,42);out['hat'+m]=h.done();const e=cut3Ras(330,230);cut3Limbs(e,CUT3_PINCH,m,78,82,.12,1.1,w?-.8:-.2,w?-.5:-.9);out['hand'+m]=e.done();yield;}
  CUT3.wides.pegs.A=out;return [{p:1,draw(g,t,C,q){const A=CUT3.wides.pegs.A,T=(q.w||{}).t0===undefined?((q.w||{}).at||0):C.t-q.w.t0,L=(m,b)=>{b.drawImage(A['wall'+m],0,0);
      const cx=CX+(T<2?0:T<2.35?(T-2)*-6:0),off=T<2.35?0:T-2.35,ox=cx+off*off*520+off*90,oy=PY+4-(T<2?0:Math.min(1,(T-2)/.35)*16)+off*off*60,sh=m==='warm'?.34:.2;
      const hx=HX+(T<4?0:Math.pow(T-4.2,2)*(T>4.2?620:0)),hy=PY+18-(T<3.9?0:Math.min(1,(T-3.9)/.3)*14);
      b.globalAlpha=sh;b.fillStyle='#0a0408';if(ox<900){b.save();b.translate(16,10);b.globalCompositeOperation='source-atop';b.drawImage(cut3Shade(A['coat'+m]),ox-100,oy-14);b.restore();}if(hx<900)b.drawImage(cut3Shade(A['hat'+m]),hx-65+12,hy-42+8);b.globalAlpha=1;
      if(ox<900)b.drawImage(A['coat'+m],Math.round(ox-100),Math.round(oy-14));if(hx<900)b.drawImage(A['hat'+m],Math.round(hx-65),Math.round(hy-42));
      const h=cut3Track([[.5,460,70],[1.7,CX+16-0,PY+2],[2,CX+16,PY+2]],T);let X=h[0],Y=h[1];if(T>=2&&T<3.2){X=ox+16;Y=oy-2;}else if(T>=3.2){const k=cut3Track([[3.3,460,-40],[3.85,HX+46,PY+6],[3.9,HX+46,PY+6]],T);X=k[0]+(T<3.3?400:0);Y=k[1];if(T>3.9){X=hx+46;Y=hy-12;}}
      if(T>.5&&X<860)b.drawImage(A['hand'+m],Math.round(X-78),Math.round(Y-82));};
      const f=cut3Flick(t),HB=cut3Buf('h',W,H),CB=cut3Buf('c',W,H);L('warm',HB.g);L('cool',CB.g);cut3Lit(g,CB,HB,W,H,[[150,210,560*f,1],[380,220,420,.55*f]]);}}];}
const cut3Shade=c=>{if(!c.sh){const s=cut3Mk(c.width,c.height);s.g.drawImage(c,0,0);s.g.globalCompositeOperation='source-in';s.g.fillStyle='#0a0408';s.g.fillRect(0,0,c.width,c.height);c.sh=s;}return c.sh;};
// the cool picture, with the warm one showing through it where the lights fall: [x,y,r,strength]
function cut3Lit(g,CB,HB,W,H,Ls){const M=cut3Buf('m',W,H),b=M.g;b.globalCompositeOperation='source-over';b.clearRect(0,0,M.width,M.height);const k=[1,.97,.88,.75,.58,.4,.23,.1,0];for(const [x,y,r,s] of Ls){if(r<2||s<=0)continue;const G=b.createRadialGradient(x,y,0,x,y,r);for(let i=0;i<9;i++)G.addColorStop(i/8,`rgba(255,255,255,${(k[i]*Math.min(1,s)).toFixed(3)})`);b.globalCompositeOperation='lighter';b.fillStyle=G;b.fillRect(0,0,W,H);}
  b.globalCompositeOperation='source-in';b.drawImage(HB,0,0,W,H,0,0,W,H);b.globalCompositeOperation='source-over';g.drawImage(CB,0,0,W,H,0,0,W,H);g.drawImage(M,0,0,W,H,0,0,W,H);}
CUT3.wides.pegs={w:760,h:560,anchor:[380,280],rest:{x:404,y:262,z:1},tall:{x:412,y:290,z:1},vig:.8,make:cut3PegMake};

// ---- the lantern, on the boards by the door; a hand comes down for it, and the light goes with it
// the lantern in its parts (m: by firelight or by the moon; hand: whose, a sleeve and a skin; dent: the lid's knocked in on one side)
function cut3LanParts(out,m,hand,dent){const w=m==='warm';
    const T=cut3Ras(180,240),ir=w?cut3Rmp('#140c0c','#33241e','#5e4634','#94724c','#d0a868','#fbe0a0'):cut3Rmp('#04050a','#0a0c16','#121624','#1c2236','#2a344e','#42506e'),cx=90;
    cut3Turn(T,cx,196,234,y=>y<5?34+y:y<30?40-(y>26?0:0):44,ir,{sp:1,ly:.3});cut3Turn(T,cx,182,196,y=>y<4?22:26+y*.4,ir,{sp:1});cut3Turn(T,cx,78,96,y=>14+y*.9,ir,{sp:1,ly:.7});cut3Turn(T,cx,58,78,y=>y<4?12:18,ir,{sp:1});for(const s of [-1,1])for(let y=76;y<200;y++){const e=s*(37+3*Math.sin((y-76)/124*3.14));for(let i=0;i<4;i++)T.set(cx+e+i*s,y,ir[i===0?1:i===3?0:s<0?4:2]);}
    out['lan'+m]=dent?cut3Dent(T.done(),ir):T.done();const g2=cut3Ras(180,240);cut3Turn(g2,cx,96,184,y=>15+Math.sin(Math.min(1,y/88)*3.14)*17,w?cut3Rmp('#c87830','#f0a848','#ffd078','#ffecb0','#fffbe4'):cut3Rmp('#1a2236','#28324a','#3a4864','#566a8a','#7e94b4'),{a:w?.22:.14,sp:1,su:-.5,b:.5});out['gl'+m]=g2.done();
    const b=cut3Ras(180,120);for(let i=0;i<=80;i++){const a=i/80*3.14159,x=cx-Math.cos(a)*42,y=100-Math.sin(a)*72;for(let q=0;q<3;q++)b.set(x+(Math.abs(Math.cos(a))>.7?q:0),y+(Math.abs(Math.cos(a))>.7?0:q),ir[q===0?4:q===1?3:0]);}cut3Turn(b,cx,24,36,y=>16,w?CUT3_WL.warm:CUT3_WL.cool,{sp:1});out['bail'+m]=b.done();
    const e=cut3Ras(220,260);cut3Limbs(e,CUT3_GRIP,hand,70,200,0,1.12,w?-.15:-.2,w?.95:-.9);out['hand'+m]=e.done();}
function cut3Dent(c,ir){const g=c.getContext('2d'),q=k=>'rgb('+(Array.isArray(ir[k])?ir[k]:cut3Hx(ir[k])).map(v=>Math.round(v)).join()+')';for(let y=0;y<15;y++){const d=Math.round(8*Math.sin(Math.min(1,(y+1)/15)*3.14));g.clearRect(90+19-d,57+y,20,1);g.fillStyle=q(0);g.fillRect(90+18-d,57+y,1,1);g.fillStyle=q(y<8?1:4);g.fillRect(90+18-d-3,57+y,3,1);}g.fillStyle=q(5);g.fillRect(90+6,72,11,1);g.fillStyle=q(1);g.fillRect(90+3,60,5,1);g.fillRect(90+5,61,4,1);return c;}
function* cut3LanMake(){const W=760,H=560,out={},LX=378,LY=408;
  for(const m of ['cool','warm']){const w=m==='warm',R=cut3Ras(W,H),PL=w?cut3Rmp('#24100a','#442010','#6c3a1c','#925628','#b87a3c','#dca45c'):cut3Rmp('#05060b','#090a13','#0f111d','#161a2a','#1f263a','#2a344c'),DR=w?cut3Rmp('#0c1614','#16302c','#24504a','#3a7268','#5c9486'):cut3Rmp('#04070b','#080d14','#0d1520','#142030','#1d2e42');
    for(let y=0;y<H;y++)for(let x=0;x<W;x++){if(y<300){if(x>206&&x<560){const c=(x-206)%59;let v=.52+(cut3Vn(x/3,y/44)-.5)*.34-Math.abs(x-LX)/900;if(c<3)v-=.36;if(y>112&&y<140)v+=(y<116?.26:y>136?-.3:.1);if(y>288)v=.05;R.set(x,y,R.q(DR,cut3Cl(v,0,.99),x,y,.6));}
        else{let v=.42+(cut3Vn(x/26,y/2.6)-.5)*.4-Math.abs(x-LX)/1000;const e=x<=206?206-x:x-560;if(e<20)v+=e<3?-.3:e>17?-.34:.24;else if(y%46<2)v-=.32;R.set(x,y,R.q(PL,cut3Cl(v,0,.99),x,y,.7));}continue;}
      const d=(y-300)/260,row=Math.floor(Math.pow(d,.72)*7.2),fr=(Math.pow(d,.72)*7.2)%1,xo=((x-LX)/(1+d*.9))+LX+row*97;let v=.5+(cut3Vn(xo/34,y/2.1)-.5)*.42-Math.abs(x-LX)/1100;if(fr<.05)v-=.36;if(((xo%168)+168)%168<2)v-=.34;if(y<306)v-=.4;R.set(x,y,R.q(PL,cut3Cl(v,0,.99),x,y,.7));}yield;
    // a pair of boots by the wall
    const bt=w?cut3Rmp('#120a0a','#2a1814','#4c2e22','#7a4e34','#a87450'):cut3Rmp('#04050a','#090a13','#10121f','#181d2d','#232b40');for(const x0 of [606,640])for(let y=0;y<86;y++)for(let x=0;x<46;x++){const leg=y<58&&x>18&&x<42,ft=y>=48&&x>(y>62?0:12-(y-48)*.8)&&x<42;if(!leg&&!ft)continue;let v=.6-(x-18)/60+(cut3Vn((x0+x)/4,y/6)-.5)*.3;if(y>80)v=.05;if(y>75&&y<78)v-=.3;if(y<4)v+=.2;R.set(x0+x-(x0>610?6:0),278+y,R.q(bt,cut3Cl(v,0,.99),x0+x,y,.5));}
    out['room'+m]=R.done();yield;
    cut3LanParts(out,m,m);yield;}
  CUT3.wides.lantern_up.A=out;return [{p:1,draw(g,t,C,q){const A=CUT3.wides.lantern_up.A,T=(q.w||{}).t0===undefined?((q.w||{}).at||0):C.t-q.w.t0,L=T<1.9?0:Math.pow(T-1.9,1.7)*150,sw=T<1.9?0:Math.sin((T-1.9)*4.2)*Math.min(16,(T-1.9)*16),X=LX+sw,Y=LY-L,hd=T<1.75?-300+300*cut3E.io(cut3Cl((T-.5)/1.15,0,1)):0,f=cut3Flick(t);
      const put=(m,b)=>{b.drawImage(A['room'+m],0,0);const k=cut3Cl(1-L/240,0,1);b.globalAlpha=.5*k;b.fillStyle='#050308';b.beginPath();b.ellipse(LX+sw*.4,LY+2,58,11,0,0,6.3);b.fill();b.globalAlpha=1;b.drawImage(A['bail'+m],Math.round(X-90),Math.round(Y-234-6+(T<1.75?20-20*cut3Cl((T-1.5)/.25,0,1):0)));b.drawImage(A['lan'+m],Math.round(X-90),Math.round(Y-234));cut3Flame(b,Math.round(X),Math.round(Y-50),Math.round(34*f),t,-sw*.3);b.drawImage(A['gl'+m],Math.round(X-90),Math.round(Y-234));if(T>.5)b.drawImage(A['hand'+m],Math.round(X-70),Math.round(Y-210-200+hd));};
      const HB=cut3Buf('h',W,H),CB=cut3Buf('c',W,H);put('warm',HB.g);put('cool',CB.g);
      // the door opens on the moonlight, and shuts
      const o=T<3.9?0:T<4.6?cut3E.io((T-3.9)/.7):T<5.6?1:Math.max(0,1-(T-5.6)/.45);cut3Lit(g,CB,HB,W,H,[[X,Y-66,430*f,1],[X,Y+10,240*f,.5]]);
      if(o>0){g.save();g.globalCompositeOperation='lighter';g.fillStyle=`rgba(86,112,168,${.34*o})`;g.beginPath();g.moveTo(560,300);g.lineTo(560-354*o*.55,300);g.lineTo(560-354*o*.55-150,560);g.lineTo(640,560);g.fill();g.fillStyle=`rgba(120,150,206,${.22*o})`;g.fillRect(560-354*o*.55,0,354*o*.55,300);g.globalCompositeOperation='source-over';const k=cut3Cl(1-(T-4.3)/1.5,0,1);
        if(k>0){g.beginPath();g.moveTo(560,300);g.lineTo(560-354*o*.55,300);g.lineTo(560-354*o*.55-150,560);g.lineTo(640,560);g.clip();const x0=486,L2=66+190*k,wd=20+16*k,P=(u,v)=>[x0-u*L2*.32+v*(1+u*.6),298+u*L2];g.fillStyle=`rgba(6,8,18,${.72*o})`;g.beginPath();[[0,-wd*.62],[.05,-wd*.62],[.26,-wd*.5],[.27,-wd*.84],[.46,-wd*.62],[.62,-wd*.86],[.70,-wd*.72],[.735,-wd*.26],[.76,-wd*.3],[.765,-wd*1.02],[.80,-wd*1.02],[.81,-wd*.46],[.95,-wd*.4],[.97,-wd*.3],[.97,wd*.3],[.95,wd*.4],[.81,wd*.46],[.80,wd*1.02],[.765,wd*1.02],[.76,wd*.3],[.735,wd*.26],[.70,wd*.72],[.62,wd*.86],[.46,wd*.62],[.27,wd*.84],[.26,wd*.5],[.05,wd*.62],[0,wd*.62],[0,wd*.14],[.2,wd*.05],[.2,-wd*.05],[0,-wd*.14]].forEach(([u,v],i)=>{const [a,b]=P(u,v);i?g.lineTo(a,b):g.moveTo(a,b);});g.fill();}g.restore();}
      const G=g.createRadialGradient(X,Y-66,0,X,Y-66,170);G.addColorStop(0,'rgba(255,190,96,.42)');G.addColorStop(.35,'rgba(255,150,64,.16)');G.addColorStop(1,'rgba(255,120,40,0)');g.save();g.globalCompositeOperation='lighter';g.fillStyle=G;g.fillRect(0,0,W,H);g.restore();}}];}
CUT3.wides.lantern_up={w:760,h:560,anchor:[378,300],rest:{x:384,y:300,z:1},tall:{x:380,y:296,z:1},vig:.8,make:cut3LanMake};
// ---- the house and the hill, that night. The ground is painted twice, by the moon and by a lantern; he carries the second one with him.
// w.w: {t0: he sets off, out: the lantern goes out, dim: a cloud over the moon (0 to 1), alone: he is gone from beside it}
const CUT3_NP=[[356,528],[396,512],[446,486],[486,452],[512,414],[523,380],[525,346]],CUT3_NS=y=>.5+.42*cut3Cl((y-340)/180,0,1);
function* cut3NightMake(){const W=860,H=680,out={},hz='#1c2a48',sk=cut3Ras(W,H),MX=584,MY=268;
  const SK=cut3Rmp('#03040d','#050817','#080d20','#0c142c','#121d3a','#1a2a4a','#25395c','#33496c');sk.fill((x,y)=>y>470?null:sk.q(SK,cut3Cl(Math.pow(cut3Cl((y+20)/470,0,1),1.25)*.86+Math.max(0,1-Math.hypot(x-MX,y-MY)/250)*.34,0,.99),x,y,1));yield;
  for(let i=0;i<620;i++){const x=cut3Hn(i,1)*W,y=Math.pow(cut3Hn(i,2),1.15)*430,b=cut3Hn(i,3);if(Math.hypot(x-MX,y-MY)<70)continue;const band=Math.abs((y-120)-(x-300)*.32)<56;if(!band&&b<.32)continue;sk.set(x,y,b>.94?[232,238,255]:b>.7?[150,168,208]:[78,94,138]);if(b>.98)for(const [a,c] of [[1,0],[-1,0],[0,1],[0,-1]])sk.mix(x+a,y+c,[190,206,240],.5);}
  for(let y=-31;y<=31;y++)for(let x=-31;x<=31;x++){const d=Math.hypot(x,y);if(d>30.5)continue;const m=cut3Fbm((x+90)/11,(y+40)/11,3);sk.set(MX+x,MY+y,d>29?[178,190,206]:m>.56?[196,206,214]:m>.48?[218,226,228]:[240,243,236]);}yield;
  const cl=cut3Ras(W,240);cut3Clouds(cl,20,220,cut3Rmp('#0c1226','#18223e','#2a3a5a','#4a6084','#8298b4'),{cut:.57,s:3.4,sx:170,sy:17,up:-4});yield;
  // the rim of the valley, the wood, three lights still burning in the town
  const f=cut3Ras(W,H);f.land(x=>404+cut3Fbm(x/120,2,4)*50-30,(x,y,d)=>cut3Mix(cut3Hx('#22335a'),cut3Hx('#2b3f66'),cut3Cl(d/50,0,1)),480);f.land(x=>426+cut3Fbm(x/60,7,4)*26-14,(x,y,d)=>cut3Mix(cut3Hx('#17233f'),cut3Hx('#223458'),cut3Cl(d/46,0,1)),500);
  for(const [x,y] of [[404,451],[417,449],[441,453]]){f.set(x,y,[255,196,110]);f.set(x+1,y,[214,140,70]);f.mix(x,y-1,[255,180,90],.35);f.mix(x-1,y,[255,180,90],.35);f.mix(x,y+1,[255,180,90],.3);}
  const TN=cut3Rmp('#040610','#070b18','#0c1324','#152036','#223250');for(let i=0;i<260;i++){const x=cut3Hn(i,21)*W,y=458+(i/260)*26+cut3Hn(i,22)*4,r=5+cut3Hn(i,23)*6+i/40;f.tree(Math.round(x),Math.round(y),r,cut3Haze(TN,hz,.5-.42*i/260),i,cut3Hn(i,25)>.6?1:0);}yield;
  // the hill, by the moon behind it and by a lantern
  const base=x=>474+cut3Fbm(x/60,5,2)*8-4,top=x=>{const u=(x-545)/(x<545?262:300);return Math.min(base(x),338+176*Math.pow(Math.abs(u),1.75)+cut3Fbm(x/40,1,2)*7-3);},L=cut3Ras(W,H),Q=cut3Ras(W,H),GN=cut3Rmp('#03050b','#060a13','#0b111d','#121b2b','#1d2a3e','#304258'),GQ=cut3Rmp('#2a180c','#4a2e14','#76501f','#a8782e','#d8a546','#f8d27c');
  const path=(x,y)=>{let d=99;for(let i=1;i<CUT3_NP.length;i++)d=Math.min(d,cut3Seg(x,y,CUT3_NP[i-1],CUT3_NP[i])/(2.2+9*CUT3_NS(y)*CUT3_NS(y)));return d;};
  L.land(top,(x,y,d)=>{const sl=(top(x+5)-top(x-5))/10,hill=y<600;let v=.40+(cut3Fbm(x/24,y/10,3)-.5)*.62+(cut3Hn(x,y>>2)-.5)*.16-d/900;v+=sl*(x>545?-.1:.08)+(d<4?.34:d<10?.12:0);const p=path(x,y)+(cut3Hn(x>>1,y>>1)-.5)*.3;if(p<1)v+=.16-(p>.72?.24:0);if(d<1)v=.98;Q.set(x,y,Q.q(GQ,cut3Cl(v+.08,0,.99),x,y,.9));return L.q(GN,cut3Cl(v,0,.99),x,y,.9);});yield;
  for(let i=0;i<2600;i++){const x=Math.round(cut3Hn(i,31)*W),t=top(x),u=cut3Hn(i,32),y=Math.round(t+u*u*(H-t)),s=CUT3_NS(y),h=Math.round((3+cut3Hn(i,33)*7)*s+(y>560?4:0)),l=cut3Hn(i,34)>.5?1:-1;if(path(x,y)<1.15)continue;const br=cut3Hn(i,35);for(let k=0;k<h;k++){const c=Math.min(5,1+Math.floor(k/h*(br>.7?5:3.6)));L.set(x+(k>h*.6?l:0),y-k,GN[c]);Q.set(x+(k>h*.6?l:0),y-k,GQ[c]);}}yield;
  // the corn, down the right side of it, in rows
  const CN=cut3Rmp('#04060d','#080d18','#101827','#1c283b','#30415a'),CQ=cut3Rmp('#2c1a0c','#523414','#86602a','#bc8e40','#eac668');const co=[];for(let r=0;r<9;r++)for(let i=0;i<60;i++){const y=520+r*17+cut3Hn(i,r)*4,x=640+r*-7+i*(7+r*1.1)+cut3Hn(r,i)*3;if(x>W+10)break;co.push([y,x,r*60+i]);}co.sort((a,b)=>a[0]-b[0]);
  for(const [y,x,i] of co){const h=26+(y-520)*.24+cut3Hn(i,61)*8;for(let k=0;k<h;k++){const c=1+Math.floor(k/h*3.4);for(const [R,m] of [[L,CN],[Q,CQ]]){R.set(x,y-k,m[c]);if(k<h-2&&k>4)R.set(x+1,y-k,m[Math.max(0,c-1)]);}}for(let b=0;b<6;b++){const by=y-h*(.3+b*.12),s=b&1?1:-1,l=7+cut3Hn(i,b)*5;for(let k=0;k<l;k++){const Y=by-Math.sin(k/l*2.6)*4+k*k*.05,c=b>3?3:2;for(const [R,m] of [[L,CN],[Q,CQ]]){R.set(x+s*k,Y,m[c+(k<l*.4?1:0)]);R.set(x+s*k,Y+1,m[c-1]);}}}}yield;
  // light from the one window, lying on the grass
  const wl=cut3Mk(W,H),wg=wl.g;wg.drawImage(Q.done(),0,0);wg.globalCompositeOperation='destination-in';{const G=wg.createRadialGradient(0,0,0,0,0,1);for(const [a,b] of [[0,.95],[.3,.7],[.6,.28],[.85,.07],[1,0]])G.addColorStop(a,`rgba(0,0,0,${b})`);wg.save();wg.translate(312,536);wg.scale(86,30);wg.fillStyle=G;wg.fillRect(-12,-24,24,48);wg.restore();}
  out.lit=Q.done();
  // close by: a fence, tall grass, an oak's bare arm
  const N=cut3Ras(1000,H),dk=cut3Rmp('#020309','#050812','#0a101c','#16223a');for(let i=0;i<900;i++){const x=cut3Hn(i,41)*1000,h=16+cut3Hn(i,42)*34,l=cut3Hn(i,43)>.5?1:-1;for(let k=0;k<h;k++)N.set(x+l*k*k*.006,H-24-k+Math.sin(x*.02)*7,dk[k>h*.7?2:1]);}
  for(let y=H-26;y<H;y++)for(let x=0;x<1000;x++)N.set(x,y,dk[0]);for(let x=34;x<1000;x+=92){N.box(x,H-86,8,70,dk[0]);N.box(x,H-86,1,70,dk[3]);N.box(x,H-87,8,1,dk[3]);for(const b of [70,44])for(let q=0;q<92;q++){const y=H-b+Math.sin(q/92*3.1)*3;for(let j=0;j<5;j++)N.set(x+q,y+j,j===0?dk[2]:dk[0]);}}
  const arm=(x,y,a,l,w)=>{for(let i=0;i<l;i++){const q=w*(1-i/l*.75);for(let j=-q;j<=q;j++)N.set(x-Math.sin(a)*j,y+Math.cos(a)*j,j<-q+1?dk[2]:dk[0]);x+=Math.cos(a);y+=Math.sin(a);a+=(cut3Hn(i,Math.round(l))-.5)*.09;if(w>1&&i>l*.2&&cut3Hn(i,Math.round(w*7+l))>.93)arm(x,y,a+(cut3Hn(i,3)>.5?.6:-.6),l*(1-i/l)*.7+8,w*.55);}};arm(1004,96,3.3,240,10);arm(1004,190,3.02,150,6);yield;
  CUT3.wides.last_night.A=out;const mist=cut3Mist(W,56,'#54709a',.62,3);yield;const m2=cut3Mist(W,70,'#4a658e',.5,9);yield;
  return [{c:sk.done(),p:.2},{c:cl.done(),p:.24,y:60,dx:4},{c:f.done(),p:.55},{c:mist,p:.62,y:440,dx:4},{c:L.done(),p:1},{p:1,draw:cut3NightHim},{c:wl,p:1,a:(C)=>.86*cut3Flick(C.t)},{p:1,draw:cut3NightHouse},{c:m2,p:1.06,y:560,dx:-6},{c:N.done(),p:1.32,x:-60},{p:0,draw:cut3NightDim}];}
// Elias, from behind: his brown coat and his straw hat with the red band. Nobody is ever shown his face
const CUT3_EL=new Map();
function cut3Elias(f,sc,warm){const key=f+'|'+sc+'|'+warm;let c=CUT3_EL.get(key);if(c)return c;const w=48,h=64,b=cut3Mk(w,h);drawSpr('lyle',24,60,'walk','N',f,{ctx:b.g});const id=b.g.getImageData(0,0,w,h),d=id.data;let t0=0;while(t0<40&&d[(t0*w+24)*4+3]<200)t0++;
  const R=['#120907','#26150e','#3c2417','#573822','#775034'].map(cut3Hx);for(let y=t0+17;y<h;y++)for(let x=0;x<w;x++){const o=(y*w+x)*4;if(d[o+3]<60)continue;const l=d[o]*.3+d[o+1]*.55+d[o+2]*.15,skin=d[o]>150&&d[o+2]<150&&d[o]>d[o+2]*1.3;if(skin&&y>t0+30)continue;if(y<t0+37){const q=R[l>200?4:l>120?3:l>62?3:l>34?2:1];d[o]=q[0];d[o+1]=q[1];d[o+2]=q[2];}}
  b.g.putImageData(id,0,0);const g=b.g,P=(x,y,a,e,q)=>cut3P(g,24+x,t0+y,a,e,q);for(let j=0;j<9;j++){const hw=8+Math.round(j*.32);P(-hw,33+j,hw*2,1,'#120907');P(-hw+1,33+j,hw*2-2,1,j===8?'#120907':'#3c2417');P(-hw+2,33+j,4,1,'#573822');P(-1,33+j,1,1,'#1c0f0a');}   // the skirts of the coat
  P(-14,5,28,4,'#2a1a0c');P(-13,5,26,3,'#b88a3c');P(-13,5,26,1,'#e2b85c');P(-13,7,26,1,'#7a5424');P(-9,-3,18,9,'#2a1a0c');P(-8,-2,16,7,'#d0a24c');P(-7,-3,14,1,'#e2b85c');P(-8,3,16,2,'#a02c1e');P(-6,-1,5,3,'#f0cc78');
  const e=g.getImageData(0,0,w,h),z=e.data,M=warm?[255,226,170]:[58,72,112];for(let i=0;i<z.length;i+=4){for(let k=0;k<3;k++)z[i+k]=z[i+k]*M[k]/255;}g.putImageData(e,0,0);c=cut3Mk(Math.ceil(w*sc),Math.ceil(h*sc));c.g.imageSmoothingEnabled=true;c.g.imageSmoothingQuality='high';c.g.drawImage(b,0,0,c.width,c.height);const q=c.g.getImageData(0,0,c.width,c.height);for(let i=3;i<q.data.length;i+=4)q.data[i]=q.data[i]>105?255:0;{const D=q.data,W=c.width,H=c.height,E=[];for(let y=0;y<H;y++)for(let x=0;x<W;x++){const o=(y*W+x)*4;if(!D[o+3]&&((x&&D[o-1])||(x<W-1&&D[o+7])||(y&&D[o-W*4+3])||(y<H-1&&D[o+W*4+3])))E.push(o);}for(const o of E){D[o]=warm?30:8;D[o+1]=warm?14:10;D[o+2]=warm?10:20;D[o+3]=255;}}c.g.putImageData(q,0,0);c.ax=24*sc;c.ay=60*sc;CUT3_EL.set(key,c);return c;}
const cut3Along=(P,d)=>{for(let i=1;i<P.length;i++){const L=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]);if(d<=L||i===P.length-1){const u=cut3Cl(d/L,0,1);return [P[i-1][0]+(P[i][0]-P[i-1][0])*u,P[i-1][1]+(P[i][1]-P[i-1][1])*u,d>L];}d-=L;}};
function cut3NightHim(g,t,C,w){const o=w.w||{},SX=548,SY=344,sc=.62,A=CUT3.wides.last_night.A;let T=o.t0===undefined?(o.at||0):C.t-o.t0;
  // how far he has got: his pace on the page falls off as he goes away up it
  let d=0;{const step=.05;for(let u=0;u<T;u+=step){const p=cut3Along(CUT3_NP,d);if(p[2])break;d+=step*(4+30*Math.pow(CUT3_NS(p[1]),1.6));}}const [x,y,there]=cut3Along(CUT3_NP,d),s=Math.round(CUT3_NS(y)*20)/20,fr=there?0:1+Math.floor(T*5.2)%8;
  let on=o.out!==undefined?cut3Cl(1-(C.t-o.out)*3.2,0,1):1;const f=cut3Flick(t),sway=there?0:Math.sin(T*8)*2*s,lx=x+11*s+sway,ly=y-15*s;
  const him=(b,m)=>{cut3Put(b,cut3Tint('scarecrow','idle','N',Math.floor(t*.8)%4,m==='w'?'#ffdca0':'#2c3658',m==='w'?null:'#a8bcd8',sc),SX,SY);if(!o.alone)cut3Put(b,cut3Elias(fr,s,m==='w'),x,y);};
  him(g,'c');if(on>0&&!o.alone){const r=(56+58*s)*f*(.5+.5*on),R2=Math.ceil(r)+2,bx=Math.round(lx-R2),by=Math.round(ly+7*s-R2),B=cut3Buf('n',R2*2,R2*2),b=B.g;b.clearRect(0,0,B.width,B.height);b.save();b.translate(-bx,-by);b.drawImage(A.lit,0,0);him(b,'w');b.restore();
    const G=b.createRadialGradient(R2,R2,0,R2,R2,r);for(const [a,c] of [[0,1],[.25,.86],[.5,.5],[.75,.18],[.9,.05],[1,0]])G.addColorStop(a,`rgba(0,0,0,${(c*on).toFixed(3)})`);b.globalCompositeOperation='destination-in';b.fillStyle=G;b.fillRect(0,0,B.width,B.height);b.globalCompositeOperation='source-over';
    // nothing in the sky is lit by it: the light stops at the brow of the hill, but for him and for what is on the post
    g.drawImage(B,0,0,R2*2,R2*2,bx,by,R2*2,R2*2);const h=Math.max(3,Math.round(8*s));cut3P(g,Math.round(lx-h*.4),Math.round(ly),Math.max(2,Math.round(h*.8)),h,'#ffcf70');cut3P(g,Math.round(lx-h*.2),Math.round(ly+1),Math.max(1,Math.round(h*.4)),h-2,'#fff6d2');cut3P(g,Math.round(lx-h*.4),Math.round(ly-1),Math.max(2,Math.round(h*.8)),1,'#3a2a20');
    const q=g.createRadialGradient(lx,ly+3,0,lx,ly+3,34*s+8);q.addColorStop(0,`rgba(255,200,110,${.3*on*f})`);q.addColorStop(1,'rgba(255,150,60,0)');g.save();g.globalCompositeOperation='lighter';g.fillStyle=q;g.fillRect(lx-60,ly-60,120,120);g.restore();}}
function cut3NightHouse(g,t,C,w){const f=cut3Flick(t),nw=SPR.v3_farmhouse_wing&&IMG[SPR.v3_farmhouse_wing.src],X=nw?237:250,Y=520,cool='#4a5680',rim='#7088b0';let wx,wy,chx,chy;cut3P(g,X-(nw?112:86),Y+(nw?2:4),nw?226:172,5,'rgba(2,3,8,.6)');
  const pane=(n,sx,sy,sw,sh)=>{if(n)g.drawImage(n,sx,sy,sw,sh,Math.round(X-n.ax+sx),Math.round(Y-n.ay+sy),sw,sh);};
  if(nw){cut3Put(g,cut3Tint('v3_farmhouse_back',null,null,0,cool,rim),X,Y-34);cut3Put(g,cut3Tint('v3_farmhouse_front',null,null,0,cool),X,Y-9);cut3Put(g,cut3Tint('v3_farmhouse_wing',null,null,0,cool,rim),X,Y);if(SPR.v3_farmhouse_wing_n)pane(cut3Tint('v3_farmhouse_wing_n',null,null,0,'#fff0d0'),157,135,52,49);wx=X+61;wy=Y-46;chx=X-93;chy=Y-199;}
  else{cut3Put(g,cut3Tint('cabin_s0',null,null,0,cool,rim),X,Y);pane(cut3Tint('cabin_s0_n',null,null,0,'#fff0d0'),130,99,27,34);wx=X+48;wy=Y-40;cut3Flame(g,wx-2,wy+8,Math.round(9*f),t,0);chx=X+32;chy=Y-120;}
  const q=g.createRadialGradient(wx,wy,0,wx,wy,92);q.addColorStop(0,`rgba(255,184,92,${.5*f})`);q.addColorStop(.25,`rgba(255,150,64,${.26*f})`);q.addColorStop(1,'rgba(255,120,40,0)');g.save();g.globalCompositeOperation='lighter';g.fillStyle=q;g.fillRect(wx-100,wy-100,200,200);g.restore();
  for(let i=0;i<10;i++){const u=(t*.07+i/10)%1;g.fillStyle=`rgba(96,116,156,${(.34*(1-u)*Math.min(1,u*7)).toFixed(2)})`;const r=2+u*8;g.fillRect(Math.round(chx+u*46+Math.sin(u*6)*5-r),Math.round(chy-u*84-r),Math.round(r*2),Math.round(r*2));}}
function cut3NightDim(g,t,C,w){const o=w.w||{},k=typeof o.dim==='function'?o.dim(C):o.dim||0;if(k<=0)return;g.save();g.setTransform(1,0,0,1,0,0);const W=VW*SCALE,F=C.frame||{Y:0,H:VH};
  // everything but the window goes dark
  const V=w.v,wx=(F.W/2+(298-V.x)*V.z)*SCALE,wy=(F.Y+F.H/2+(486-V.y)*V.z)*SCALE,G=g.createRadialGradient(wx,wy,0,wx,wy,190*SCALE*V.z);G.addColorStop(0,'rgba(2,3,10,0)');G.addColorStop(.3,`rgba(2,3,10,${.12*k})`);G.addColorStop(1,`rgba(2,3,10,${.8*k})`);g.fillStyle=G;g.fillRect(0,0,W,VH*SCALE);g.restore();}
CUT3.wides.last_night={w:860,h:680,anchor:[298,480],rest:{x:430,y:366,z:1},tall:{x:424,y:370,z:1},vig:.6,make:cut3NightMake};
// ---------------------------------------------------------------- the last lamp: a night in the autumn before. Nobody speaks, and he is only ever seen from behind
CUT3.sets.black={x0:0,z0:0,bg:'#040306'};
const cut3Ease=(a,b,T)=>{let t0=null;return C=>{if(t0===null)t0=C.t;return a+(b-a)*cut3E.io(cut3Cl((C.t-t0)/T,0,1));};};
CUT3.scenes.last_lamp={set:'black',light:'day',mus:'wind',fadeIn:1.8,cast:{},beats:[
  {card:'lamp_lit',run(C){C.wide.w={t0:C.t+.4};cut3PanTo(C,{x:374,y:236,z:1,t:13,e:'lin',p:{x:384,y:268}});},wait:1.3},
  {sfx:'match',wait:3.4},{sfx:'flame',wait:1.5},{sfx:'snuff',wait:3.9},{sfx:'glass',wait:1.3},{sfx:'latch',wait:.5},{sfx:'flame',pre:['pegs','lantern_up','last_night','valley_rain'],wait:2.7},
  {card:'pegs',run(C){C.wide.w={t0:C.t};},wait:2.05},{sfx:'cloth',wait:1.95},{sfx:'cloth',wait:1.3},
  {card:'lantern_up',run(C){C.wide.w={t0:C.t};},wait:1.65},{sfx:'clink',wait:2.3},{sfx:['latch','creak'],wait:1.7},{sfx:'latch',wait:.9},
  {card:'last_night',run(C){C.wide.w={t0:C.t-1.2};Object.assign(C.wide.v,cut3Tall()?{x:366,y:486,z:2}:{x:346,y:480,z:2});C.step=0;},wait:2.6},
  {run(C){const v=cut3Tall()?CUT3.wides.last_night.tall:CUT3.wides.last_night.rest;cut3PanTo(C,Object.assign({t:7.4,e:'io'},v));},wait:11.4},
  {run(C){C.step=null;},wait:1.7},
  {sfx:['snuff','low'],run(C){C.wide.w.out=C.t;},wait:1.4},   // beside it, the lantern goes out
  {run(C){C.wide.w.dim=cut3Ease(0,1,1.8);},wait:2.1},   // a cloud crosses the moon
  {run(C){C.wide.w.alone=1;C.wide.w.dim=cut3Ease(1,.34,3.2);cut3PanTo(C,{x:324,y:374,z:1,t:5.6,e:'io',p:{x:404,y:356}});},wait:1.6},
  {title:'Hollow Acre',wait:5.4},{title:'',wait:1.1}],
  tick(C,dt){if(C.step===undefined||C.step===null)return;C.step+=dt;if(C.step>.43){C.step=0;cut3Sfx(C,'foot');}}};
// ---------------------------------------------------------------- hoe, seed, water: the truck in the yard. Everett has seen something and says so; she
// won't look, and changes the subject. [0,0] is the farmhouse step, as in the will
const cut3TruckFx={key:'truck',x:-9.6,z:5.4,dz:.55,life:1e9,draw(g,X,Y){const im=typeof st3TruckArt==='function'?st3TruckArt():null;g.fillStyle='rgba(10,14,8,.34)';g.beginPath();g.ellipse(X,Y+16,66,8,0,0,7);g.fill();if(im)g.drawImage(im,X-66,Y-42);}};
// a boy's arm, out straight, at something: nobody's side view has one
CUT3_H.aim={front(g,x,y,C,a){const d=a.dir==='W'?-1:1,R=(i,j,w,h,c)=>cut3P(g,d>0?x+i:x-i-w,y+j,w,h,c);if(a.dir==='N'||a.dir==='S')return;R(2,-22,6,5,'#17301d');R(2,-21,6,3,'#3c7f4a');R(2,-19,6,1,'#2a5a36');R(8,-22,7,4,'#3a2018');R(8,-21,7,2,'#ecc0a0');R(8,-20,7,1,'#c08e6c');R(15,-22,4,3,'#3a2018');R(15,-21,3,1,'#ecc0a0');}};
CUT3.scenes.hoe_seed_water={place:'farmhouse',mark:'step',hour:15.4,post:1,set:'yard',light:'day',mus:'valley',fadeIn:.9,cast:{you:{at:[-1.4,5.6,'W']},mae:{at:[-9.3,6.35,'S'],hold:CUT3_H.plate},pip:{at:[-7.9,6.5,'E']}},beats:[
  {run(C){C.post='N';C.lampOff=1;},fx:[cut3TruckFx,cut3Post(8,5.4)],cam:{x:-6.2,z:4.6,k:1,t:0},walk:{you:[[-3,6.5],[-4.7,6.75]]},sp:2.2,face:{you:'W'},wait:.9},
  {cam:{x:-7.2,z:4.75,k:2,t:3,e:'io',xp:-6.9,kp:1.5},dir:{mae:'E'},emo:{mae:'heart'},wait:'walk'},
  {walk:{mae:[[-8.4,7.15],[-6.4,7]]},sp:1.9,face:{mae:'E'},wait:'walk'},
  {say:['mae','“Leftovers. Groceries. Don’t argue, it’s mostly pie.”','happy']},
  {pose:{mae:'give'},wait:.35},{hold:{mae:null,you:CUT3_H.plate},sfx:'cloth',pose:{mae:null},wait:.7},
  {say:['mae','“He had me down for nine turnips by Saturday, and I’m not crossing it out.”','happy']},
  {dir:{mae:'S'},wait:.4},
  {say:['mae','“Hoe, seed, water. That’s all farming is. The rest is weather.”','happy']},
  // all this while he has been looking the other way
  {cam:{x:-7.6,z:4.75,k:2,t:1.4,xp:-7.2,kp:1.5},wait:.7},{hold:{pip:CUT3_H.aim},wait:.7},
  {say:['pip','“It was facing the road this morning.”','think']},
  {dir:{you:'E'},wait:.5},
  {mus:'wind',mt:.6,cam:{x:7.6,z:2.2,k:2,t:0},wait:.2},{cam:{x:7.6,z:1.9,k:2,t:3,e:'lin'},sfx:'low',wait:2.5},
  {cam:{x:-7.6,z:4.75,k:2,t:0,xp:-7.2,kp:1.5},dir:{you:'W',mae:'S'},wait:.75},
  {say:['mae','“Everett. Truck.”','angry']},   // she doesn't look where he's pointing
  {hold:{pip:null},wait:.5},{dir:{pip:'W'},wait:.5},{dir:{pip:'E'},wait:.7},
  {walk:{pip:[[-7.1,6.1],[-7.1,5.1],[-8.9,4.85]]},sp:1.7,wait:'walk'},{gone:['pip'],sfx:'latch',wait:.6},
  {dir:{mae:'E'},wait:.5},{mus:'valley',mt:2,wait:.3},
  {say:['mae','“His tools are in the shed. I’ll lean on the truck and be no help at all.”','happy']},
  {walk:{mae:[[-8.2,7.05],[-9.5,6.35]]},sp:1.8,face:{mae:'S'},wait:'walk'},{pose:{mae:'clasp'},cam:{x:-6.2,z:4.6,k:1,t:2.6,e:'io'},wait:1.9}]};
// ---------------------------------------------------------------- the road home: west on Route 9, on the real road. [0,0]: the road under the county line
// Hollis's tow truck, nose to the west, seen from above like the car: hood, cab, a flat steel deck with the winch and the boom on it
let cut3TowC=null;
function cut3Tow(){if(cut3TowC)return cut3TowC;const c=cut3Mk(204,124),g=c.g,O='#140c0c',Y=['#3a2410','#6e4a18','#a8741e','#cc9632','#e8bf62'],S=['#1c1c26','#343642','#545866','#7c8290','#a8aebc'],b=(x,y,w,h,k)=>cut3P(g,x,y,w,h,k),poly=(k,...P)=>{g.fillStyle=k;let y0=1e9,y1=-1e9;for(const p of P){y0=Math.min(y0,p[1]);y1=Math.max(y1,p[1]);}
    for(let y=y0;y<y1;y++){const xs=[];for(let i=0;i<P.length;i++){const a=P[i],q=P[(i+1)%P.length];if((a[1]<=y)!==(q[1]<=y))xs.push(a[0]+(y-a[1])/(q[1]-a[1])*(q[0]-a[0]));}xs.sort((m,n)=>m-n);for(let i=0;i+1<xs.length;i+=2)g.fillRect(Math.round(xs[i]),y,Math.max(1,Math.round(xs[i+1])-Math.round(xs[i])),1);}};
  b(10,55,172,40,O);                                                                                              // the whole of it, in its outline
  b(12,57,50,21,Y[3]);b(12,57,50,2,Y[4]);b(12,66,50,1,Y[2]);b(34,59,2,17,Y[2]);b(12,76,50,2,Y[2]);               // the hood
  b(12,78,56,15,Y[1]);b(12,78,56,2,Y[2]);b(12,86,56,1,S[3]);b(12,90,56,3,Y[0]);                                   // its side
  b(6,62,6,32,O);b(7,63,4,30,S[3]);b(7,63,2,30,S[4]);b(12,63,2,6,'#ffe9a8');b(12,72,2,5,'#ffe9a8');               // bumper and lamps
  poly(O,[56,60],[66,21],[112,21],[114,95],[62,95],[56,80]);poly('#5a7a92',[59,60],[68,24],[70,50],[64,76],[59,76]);poly('#8fb2c4',[61,58],[68,28],[68,36],[63,60]);   // the windscreen
  b(69,24,42,26,Y[3]);b(69,24,42,2,Y[4]);b(69,24,2,26,Y[4]);b(109,24,2,26,Y[2]);b(72,38,36,1,Y[2]);                 // the roof of the cab
  poly('#1a2434',[71,51],[108,51],[108,71],[66,71]);poly('#33506a',[76,51],[84,51],[72,71],[68,71]);b(88,51,2,20,Y[1]);poly('#33506a',[96,51],[100,51],[92,71],[90,71]);
  b(65,71,46,22,Y[1]);b(65,71,46,2,Y[3]);b(80,75,6,1,S[4]);b(65,90,46,3,Y[0]);  // its door
  b(83,15,14,10,O);b(84,16,12,8,'#7a3a08');b(85,16,10,6,'#ff9a24');b(86,17,4,3,'#ffe0a0');                         // the lamp on the roof
  b(114,57,67,21,S[1]);for(let i=0;i<8;i++){b(116+i*8,59,7,17,S[2]);b(116+i*8,59,7,1,S[3]);}b(114,57,67,2,S[4]);   // the deck
  b(114,78,67,15,Y[1]);b(114,78,67,2,Y[3]);b(114,90,67,3,Y[0]);b(180,64,3,28,S[2]);b(178,80,3,5,'#c8302a');
  g.font='8px "Hollow Pixel",monospace';g.fillStyle=O;g.fillText('PRUITT’S',69,88);g.fillStyle='#f6e6bc';g.fillText('PRUITT’S',68,87);
  b(118,44,18,20,O);b(119,45,16,18,S[1]);for(let i=0;i<4;i++)b(121+i*3,47,2,13,i&1?S[3]:'#8a5a34');b(117,50,2,6,S[4]);   // the winch, its cable wound on
  const beam=(x0,y0,x1,y1,w,k)=>{const n=Math.max(Math.abs(x1-x0),Math.abs(y1-y0));for(let i=0;i<=n;i++)b(Math.round(x0+(x1-x0)*i/n),Math.round(y0+(y1-y0)*i/n),w,w,k);};
  beam(158,72,163,34,5,O);beam(159,72,164,34,3,'#7a2a22');beam(134,66,184,18,6,O);beam(135,67,185,19,4,'#8a3026');beam(135,67,185,19,1,'#c45a42');beam(134,74,186,24,5,O);beam(135,75,187,25,3,'#6a2420');   // the boom
  b(184,18,7,7,O);b(185,19,5,5,S[4]);b(188,25,1,34,'#0c0a0e');b(186,58,5,3,S[3]);b(186,61,2,6,S[3]);b(188,65,4,2,S[3]);b(190,62,2,4,S[3]);   // the cable and its hook
  for(const x of [40,146]){g.fillStyle=O;g.beginPath();g.arc(x,95,14,0,7);g.fill();g.fillStyle='#26222a';g.beginPath();g.arc(x,95,12,0,7);g.fill();g.fillStyle='#4a4650';g.beginPath();g.arc(x,95,7,0,7);g.fill();g.fillStyle=S[4];g.beginPath();g.arc(x,95,4,0,7);g.fill();b(x-1,94,2,2,O);b(x-5,88,4,1,'#6a6672');}
  // hard edges, like the rest of the game
  const d=g.getImageData(0,0,204,124),a=d.data;for(let i=3;i<a.length;i+=4)a[i]=a[i]>120?255:0;g.putImageData(d,0,0);return cut3TowC=c;}
const cut3TowAt=(x,z,o)=>Object.assign({key:'tow',x,z,dz:.5,life:1e9,draw(g,X,Y,t){g.fillStyle='rgba(10,10,14,.32)';g.beginPath();g.ellipse(X+2,Y+2,88,9,0,0,7);g.fill();g.drawImage(cut3Tow(),X-100,Y-108);const u=(t*1.3)%1;if(u<.5)cut3P(g,X-16,Y-93,12,8,'#ffc860');},
  glow(C,t){const u=(t*1.3)%1;cut3Glow(C,x-.3,z,88,u<.5?70:20,[255,170,70],.5);}},o||{});
// the places it goes by, in the world's own paces
const CUT3_R9=(x,z)=>[x+252,z-15.4],CUT3_W9={garage:[[116,25],[111,25.6],[105,29.6],[97,34],[84,34],[70,29],[60,25]],motel:[[-140,35],[-180,37],[-214,43]],county:[[-224,21],[-232,15],[-240,9],[-256,19],[-284,21]],farm:[[60,25],[40,13],[20,8.4],[0,8],[-18,11],[-34,26]]};
// one of them: the car comes to world x at the start of the shot, the ground there made ready under the black of the cut
function cut3Leg(C,n,x,sp,cx,cz,k){const P=CUT3_W9[n].map(q=>CUT3_R9(q[0],q[1])),X=x+252;let d=0;for(let i=1;i<P.length;i++){const L=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]);if((P[i][0]-X)*(P[i-1][0]-X)<=0){d+=L*(P[i-1][0]-X)/(P[i-1][0]-P[i][0]);break;}d+=L;}
  C.ride={d,sp,p:P,hold:1};C.brk=0;C.act.car.v=sp;cut3Ride(C,0);const c=CUT3_R9(cx,cz);C.cam.x=c[0];C.cam.z=c[1];C.cam.k=k||1.5;C.shot=null;
  if(C.real&&typeof val3Near==='function'&&VAL3.built){cam.x=camT.x=cx;cam.z=camT.z=cz;val3Near(true);}}
// the crack: one shape, drawn the same in both places, with the same weed in the same fork of it
const CUT3_CRK=[[[-30,-7],[-24,-3],[-19,-4],[-13,1],[-6,0],[-1,5],[6,4],[12,9],[19,8],[27,12]],[[-6,0],[-2,-6],[3,-8],[6,-13],[13,-15]],[[6,4],[10,0],[16,-1],[20,-5]],[[-13,1],[-16,7],[-13,12]],[[12,9],[11,14],[14,18]]];
const cut3Crack=(x,z)=>({key:'crack',x,z,dz:-3,life:1e9,draw(g,X,Y){for(const c of [['rgba(150,146,150,.34)',1,1,1],['#08070a',0,0,1]])CUT3_CRK.forEach((L,k)=>{for(let i=1;i<L.length;i++){const [a,b]=L[i-1],[p,q]=L[i],n=Math.max(Math.abs(p-a),Math.abs(q-b));for(let j=0;j<=n;j++)cut3P(g,X+Math.round(a+(p-a)*j/n)+c[1],Y+Math.round((b+(q-b)*j/n)*.8)+c[2],k?1:2,k?1:2,c[0]);}});
  for(const [i,j,h,c] of [[-8,-1,7,'#5c6c2c'],[-6,0,9,'#7c8c3c'],[-4,-1,6,'#4c5a26'],[-7,0,4,'#98a04a'],[-3,0,4,'#6a7a34']])cut3P(g,X+i,Y+j-h,1,h,c);cut3P(g,X-6,Y-11,2,2,'#d8b04a');}});
CUT3.scenes.road_home={real:1,place:'route9_w',mark:'road',set:'ramp',light:'day',hour:9.2,mus:'',fadeIn:.7,out:[['tar_crack_c',-255.4,17],['tar_crack_c',2.6,7.9]],cast:{you:{at:[0,0,'S'],vis:false},car:cut3Car({at:[0,0,'W'],dry:1})},beats:[
  {fx:[cut3Crack(...CUT3_R9(-255.4,17)),cut3Crack(...CUT3_R9(2.6,7.9))],run(C){cut3Leg(C,'garage',101,9.5,91,31.4);},sfx:[['engine',1]],wait:2.6},
  {flash:'#000',ft:.14,run(C){cut3Leg(C,'motel',-159,11,-173,32.6,1);},wait:2.5},
  {flash:'#000',ft:.14,run(C){cut3Leg(C,'county',-236.5,9,-250.4,12.7,1);},wait:2.9},
  // and up ahead: a sign that ought to be behind you
  {flash:'#000',ft:.14,mus:'wind',run(C){cut3Leg(C,'farm',22,10,20,7);C.ride.hold=0;},wait:.9},
  {run(C){C.brk=4.9;C.ride.hold=1;const p=CUT3_R9(cut3Tall()?.2:-1.2,5.9);cut3Cam(C,{x:p[0],z:p[1],k:1.5,t:1.9,e:'soft'});},sfx:'brake',wait:1.9},
  {sfx:'low',wait:2.2},
  // again, faster
  {flash:'#000',ft:.12,run(C){cut3Leg(C,'motel',-164,15,-173,32.6,1);},sfx:[['engine',1]],wait:1.2},
  {flash:'#000',ft:.12,run(C){cut3Leg(C,'county',-240,14,-250.4,12.7,1);},wait:1.3},
  // the crack in the road at the county line; and the same crack, at the gate
  {flash:'#000',ft:.12,run(C){cut3Leg(C,'county',-248,9.5,-255.4,16.6,2);},wait:.75},{sfx:'bump',wait:.75},
  {flash:'#000',ft:.12,run(C){cut3Leg(C,'farm',10,8,2.6,7.5,2);C.brk=1.2;},wait:.8},{sfx:'bump',wait:.6},
  // the engine dies, and it rolls to a stop at the gate it left by
  {sfx:[['engine',0],'stall'],run(C){C.act.car.sput=C.t;C.brk=4.4;const p=CUT3_R9(cut3Tall()?-3.7:-2.2,6.5);cut3Cam(C,{x:p[0],z:p[1],k:1.5,t:2.2,e:'soft'});},wait:3},
  {sfx:'stall',run(C){C.act.car.sput=C.t;},wait:1.7},
  {sfx:'latch',run(C){const c=C.act.car,y=C.act.you;y.vis=true;y.x=c.x+.3;y.z=c.z+1.15;y.dir='S';C.free=1;},wait:.5},{dir:{you:'W'},wait:1.9},
  {fade:[1,2.4],wait:.7},
  {run(C){const c=C.act.car,y=C.act.you;y.x=c.x+.5;y.z=c.z+1.5;y.dir='W';cut3Actor(C,'hollis',{at:[c.x-3.7,c.z+.75,'E']});cut3Pose(C.act.hollis,'kneel');C.fx.push(Object.assign({t:0},cut3TowAt(c.x+(cut3Tall()?5.4:7.4),c.z+.15)));const T=cut3Tall(),p=[c.x-(T?1.5:.9),c.z-1.1];Object.assign(C.cam,{x:p[0],z:p[1],k:T?1.5:2});C.shot=null;},fade:[0,1.6],sfx:'clink',wait:1.7},
  {sfx:'clink',wait:.9},{pose:{hollis:null},dir:{hollis:'E'},wait:.6},
  {say:['hollis','“It’s the car.”']},
  {dir:{hollis:'W'},wait:1.5},   // he looks up the road, the way you were going
  {say:['hollis','“Road’s funny in October. It’ll let you go after the Harvest.”','sad']},
  {run(C){const c=C.act.car;cut3Cam(C,{x:c.x+2.1,z:c.z-1.9,k:cut3Tall()?.95:1,t:3.4,e:'io'});},wait:3.6}],
  tick(C,dt){const c=C.act.car,y=C.act.you,r=C.ride;if(!c||!r)return;if(C.brk)r.sp=Math.max(0,r.sp-C.brk*dt);c.v=r.sp;if(r.sp>0||r.y===undefined)cut3Ride(C,dt);if(c.sput!==undefined){const w=C.t-c.sput;c.by=w<1.1?Math.sin(w*34)*2.2*Math.exp(-w*2.6):0;}if(!C.free){y.x=c.x;y.z=c.z;}}};

// ---------------------------------------------------------------- after the Harvest: the third to say it. Hollis has, and Caitlyn has; Agnes says the same words, and
// goes on looking at you. No music. [0,0]: her porch
CUT3_H.sticks={front(g,x,y,C,a){if(a.dir==='N')return;const q=cut3Person(a.id),w=q&&q.hand&&cut3Hand(a),X=x+(w?(a.dir==='E'?6:a.dir==='W'?-6:0):a.dir==='E'?5:a.dir==='W'?-5:0),Y=y+(w?w[1]-5:-22);for(let i=0;i<7;i++)cut3P(g,X-9+(i%3),Y+i,18-((i*5)%4),1,['#4a3020','#7a5232','#94683e','#5c3c24','#86603a','#6a4628','#3a2418'][i]);cut3P(g,X-4,Y-1,2,9,'#d8c08a');cut3P(g,X+3,Y-1,2,9,'#d8c08a');cut3P(g,X-1,Y+3,2,1,'#d8c08a');}};
// her face, as near as you'd stand: her own portrait, with her front door behind it
CUT3.wides.agnes_face={w:420,h:260,anchor:[210,110],rest:{x:210,y:98,z:2.5},tall:{x:210,y:94,z:3.2},vig:.62,make(){const W=420,H=260,R=cut3Ras(W,H),B=cut3Rmp('#1e1a26','#37313e','#574e58','#7a6e70','#9c8f88','#b8aa9c'),D=cut3Rmp('#120c12','#261620','#3e222c','#5a3038','#744048');
    for(let y=0;y<H;y++)for(let x=0;x<W;x++){const s=Math.min(1,Math.hypot((x-210)/250,(y-90)/190));
      if(x>128&&x<292){const e=Math.min(x-128,291-x);if(e<9){R.set(x,y,R.q(B,cut3Cl(.62-s*.3+(e===1?.18:e===8?-.34:0)+(cut3Vn(x*.6,y*.07)-.5)*.12,0,.99),x,y,.5));continue;}
        const px=(x-137)%74,py=(y+34)%92,inP=px>10&&px<64&&py>10&&py<82,ed=inP&&(px===11||py===11)?-.2:inP&&(px===63||py===81)?.18:0;R.set(x,y,R.q(D,cut3Cl(.56-s*.34+ed+(inP?-.05:0)+(cut3Vn(x*.7,y*.05)-.5)*.16,0,.99),x,y,.5));continue;}
      const b=y%15;R.set(x,y,R.q(B,cut3Cl(.68-s*.42+(b===0?-.4:b===1?.14:b>12?-.08:0)+(cut3Vn(x*.05,y*.8)-.5)*.14,0,.99),x,y,.5));}
    const c=R.done();return[{p:.7,c},{p:1,draw(g,t,C,w){const im=PORTHD.ready&&(PORTHD.imgs.day),r=im?PORTHD.row.agnes:undefined;g.imageSmoothingEnabled=false;const f=g.createRadialGradient(210,96,20,210,96,118);f.addColorStop(0,'rgba(10,6,14,.5)');f.addColorStop(1,'rgba(10,6,14,0)');g.fillStyle=f;g.fillRect(80,0,260,260);
      if(r!==undefined){const e=Math.max(0,PORTRAITS_HD.expr.indexOf(w.w&&w.w.face||'neutral'));g.drawImage(im,e*128,r*128,128,128,146,40+(w.w&&w.w.still?0:Math.round(Math.sin(t*1.7)*.5)),128,128);for(let y=168;y<260;y++)g.drawImage(im,e*128,r*128+127,128,1,146,y,128,1);}}}];}};
CUT3.scenes.after_harvest={place:'agnes_house',mark:'porch',set:'yard',light:'day',mus:'',fadeIn:.8,cast:{you:{at:[3,4.2,'W'],hold:CUT3_H.sticks},agnes:{at:[0,0,'S']}},beats:[
  {pre:['agnes_face'],cam:{x:.6,z:-.2,k:1,t:0},walk:{you:[[.6,2.4],[.05,1.45]]},sp:1.9,face:{you:'N'},wait:.8},
  {cam:{x:.2,z:-.8,k:2,t:2.6,e:'io'},wait:'walk'},{wait:.3},
  {pose:{you:'give'},wait:.35},{hold:{you:null,agnes:CUT3_H.sticks},sfx:'cloth',pose:{you:null},wait:1.1},
  {say:['agnes','“Oh. You tied it the way he did.”','cry']},
  {dir:{agnes:'E'},wait:1},   // along the road
  {say:['agnes','“You went out on the road this morning. I saw you go by. And then I saw you go by.”','think']},
  {wait:.5},{dir:{agnes:'S'},wait:.8},
  {card:'agnes_face',run(C){C.wide.w={};cut3PanTo(C,{x:210,y:cut3Tall()?92:97,z:cut3Tall()?3.6:3.1,t:13,e:'lin'});},wait:.9},
  {say:['agnes','“It’ll let you go after the Harvest.”','none']},
  {run(C){C.wide.w={still:1};},wait:5.2}]};   // she goes on looking at you. She doesn't seem to know she's stopped talking

// ---------------------------------------------------------------- the seven promises (10a to 10g), in the rooms the game itself has: a room's paces are
// counted from its top left corner. What a scene brings in with it is a cut3Thing, gone again when it closes
Object.assign(CUT3_SFX,{ratchet(){for(let i=0;i<7;i++)A.hiss(.025,.08,'bandpass',2600,{delay:i*.075,q:3,a:.002});},wood(){A.tone(180,.1,'triangle',.2,{slide:120});A.hiss(.04,.12,'lowpass',1400,{a:.002});},
  anvil(){A.tone(1760,.5,'triangle',.06,{verb:true,slide:1730});A.tone(2640,.3,'sine',.03,{verb:true});A.hiss(.04,.16,'bandpass',1900,{a:.002});},creeper(){A.hiss(.7,.1,'bandpass',620,{wobble:true,slide:420,q:.8});},
  bellows(){A.hiss(1.1,.12,'bandpass',420,{slide:900,q:.7,a:.3});},spanner(){for(let i=0;i<4;i++)A.tone(1500+i*170,.12,'triangle',.05,{delay:i*.09*(1-i*.1)});for(let i=0;i<2;i++)A.tone(118,.16,'sawtooth',.03,{delay:.62+i*.2,slide:96,filter:['lowpass',420]});},
  hum(){[[392,.5],[440,.3],[494,.6],[440,.35],[392,.35],[330,.7]].reduce((d,[f,l])=>{A.tone(f/2,l,'triangle',.03,{delay:d,a:.06,filter:['lowpass',800]});return d+l*.92;},0);},
  frogs(){for(let i=0;i<5;i++)for(let k=0;k<4;k++)A.tone(300+(i%3)*60,.05,'square',.012,{delay:i*.42+k*.055+Math.random()*.02,pan:(i%3-1)*.7,filter:['bandpass',700,3]});}});
const cut3Thing=(spr,x,z,o)=>Object.assign({key:spr,x,z,life:1e9,draw(g,X,Y,t,C,f){drawSpr(f.spr||spr,X,Y-(f.lift||0),null,null,0,{ctx:g,flip:!!f.flip});}},o||{});
// a thing that slides from one place to another in its own time: C.go[key]=[from,to,when,how long]
const cut3Slid=(C,k)=>{const q=C.go&&C.go[k];return q?q[0]+(q[1]-q[0])*cut3E.io(cut3Cl((C.t-q[2])/q[3],0,1)):0;},cut3SlidTo=(C,k,a,b,T)=>{(C.go=C.go||{})[k]=[a,b,C.t,T];};
CUT3_H.rag={front(g,x,y,C,a){if(a.dir==='N')return;const h=cut3Hand(a),s=Math.round(Math.sin(C.t*7)*1.5),X=Math.round(x+(a.dir==='W'?-7:a.dir==='E'?3:-2)+s),Y=y+h[1]-6;cut3P(g,X-1,Y-1,7,8,'#2a0f0c');cut3P(g,X,Y,5,6,'#9a3a2a');cut3P(g,X,Y,5,1,'#c86048');cut3P(g,X+1,Y+3,2,2,'#4a1c18');}};

// 10a. Hollis, and the pew. The tow truck with its nose up on what the church could lend him; he comes out from under it on his creeper
let cut3TowT=null;
function cut3TowUp(){if(cut3TowT)return cut3TowT;const c=cut3Mk(204,146),T=cut3Tow();for(let x=0;x<204;x++)c.g.drawImage(T,x,0,1,124,x,20-Math.round(Math.max(0,(146-x)/146)*18),1,124);return cut3TowT=c;}
const CUT3_TOWUP=[{key:'towup',x:11,z:5.2,life:1e9,draw(g,X,Y){g.fillStyle='rgba(8,8,12,.45)';g.beginPath();g.ellipse(X,Y+1,92,10,0,0,7);g.fill();drawSpr('in_pew',X-58,Y+5,null,null,0,{ctx:g});g.drawImage(cut3TowUp(),X-100,Y-128);
    for(let i=0;i<2;i++){const x=X-37+(i?2:0),y=Y-10-i*13;cut3P(g,x,y,25,13,'#1c100a');cut3P(g,x+1,y+1,23,11,'#6a4426');cut3P(g,x+1,y+1,23,2,'#9a6a3c');cut3P(g,x+1,y+6,23,1,'#4a2c18');cut3P(g,x+11,y+4,2,7,'#d8b878');cut3P(g,x+9,y+6,6,1,'#d8b878');}}},   // (a cross on each: they are the hymn boxes)
  {key:'creeper',x:11.55,z:5.2,dz:.02,life:1e9,draw(g,X,Y,t,C){const a=C.act.hollis,s=cut3Slid(C,'under'),y=Y-7+Math.round(s*40);if(!a)return;g.save();g.beginPath();g.rect(X-30,Y-15,60,70);g.clip();
    if(s>0){cut3P(g,X-12,y-44,24,45,'#140a0a');cut3P(g,X-11,y-43,22,43,'#5a221c');cut3P(g,X-11,y-43,3,43,'#7c3228');for(const i of [-13,10])for(const j of [-40,-6])cut3P(g,X+i,y+j,3,5,'#0c0a0e');}
    if(!a.vis)cut3Who(g,Object.assign({},a,{dir:'S',clip:'idle',sh:0,hold:null,pose:null,lift:0,t:0,ph:0}),X,y,C);
    if(!a.vis&&s<.4)for(const i of [-10,2]){cut3P(g,X+i,y-7,8,10,'#120c0a');cut3P(g,X+i+1,y-6,6,8,'#7a5030');cut3P(g,X+i+1,y-6,6,2,'#a87848');cut3P(g,X+i+1,y+1,6,1,'#d8c8a8');}g.restore();}}];
const cut3Slide=line=>[{sfx:'creeper',run(C){cut3SlidTo(C,'under',0,1,.8);},wait:.95},{run(C){const a=C.act.hollis;a.vis=true;a.x=11.55;a.z=6.24;a.dir='S';},wait:.3},
  {walk:{hollis:[[10.6,6.75]]},sp:1.5,face:{hollis:'W'},wait:'walk'},{say:['hollis',line[0],line[1]]}];
CUT3.scenes['ch2_10a_garage']={real:1,room:'garage',mark:[0,0],out:[['in_hoist'],['in_trolleyjack'],['in_drainpan'],['in_tires']],mus:'valley',fadeIn:.9,cast:{you:{at:[7.5,8.5,'N']},hollis:{at:[11.55,5.2,'S'],vis:false},wes:{at:[7.5,6.42,'E'],lift:17}},beats:[
  {fx:CUT3_TOWUP.concat([cut3Thing('in_drum',7.5,6.4)]),run(C){cut3Pose(C.act.wes,'sit');},cam:{x:9.6,z:5.4,k:1,t:0,kp:1},sfx:'ratchet',walk:{you:[[8.6,7.5]]},sp:1.5,face:{you:'E'},wait:1.3},
  {sfx:'ratchet',cam:{x:9.6,z:5.9,k:1.5,t:2.2,e:'io'},wait:'walk'},{dir:{wes:'S'},say:['wes','“He’s under there. He’s always under there.”','neutral']},
  {dir:{wes:'E'},say:['hollis','“If it knocks, it’s the car. If it doesn’t knock, it’s the car.”','none']},
  {ask:[['“I’ve come about your jack.”',cut3Slide(['“You’ve got it?”','happy'])],['“Is that a church pew?”',cut3Slide(['“It’s on loan. So’s my jack. That’s how you end up with a pew.”','neutral'])]]},
  {walk:{you:[[9.35,6.75]]},sp:1.5,face:{you:'E'},cam:{x:10,z:6.1,k:2,t:1.2,xp:10,kp:1.5},hold:{hollis:CUT3_H.rag},wait:.7},
  {say:['hollis','“It’ll be under his workbench. That’s the short leg. The jack’s the leg.”','neutral']},
  {say:['hollis','“So you need a leg to get the jack. And you need a bench to make a leg.”','neutral']},{emo:{you:'...'},wait:.7},
  {say:['hollis','“That’s not a riddle. That’s just him.”','happy']},{say:['hollis','“Use his. It’s better than mine. Two planks, saw them, kick it in.”','happy']},
  {dir:{hollis:'N'},wait:.7},{say:['hollis','“Everything’s fixable but October.”','neutral']},
  {hold:{hollis:null},walk:{hollis:[[11.55,6.24]]},sp:1.5,face:{hollis:'S'},wait:'walk'},{run(C){C.act.hollis.vis=false;cut3SlidTo(C,'under',1,0,.8);},sfx:'creeper',wait:1.1},
  {sfx:'spanner',wait:1.1},{dir:{you:'W',wes:'E'},cam:{x:8.8,z:5.9,k:2,t:.9,kp:1.5},wait:.7},{dir:{wes:'S'},say:['wes','“You get used to it.”','neutral']},{wait:.5}]};

// 10b. Ezra and the hen, two sacks with a name on them, and the dog who's waiting on someone
const cut3Hen={key:'hen',x:12.35,z:4.42,life:1e9,draw(g,X,Y,t){const p=(t*.8)%3;drawSpr('chicken',X,Y-31-(p>2.6?1:0),null,null,0,{ctx:g,flip:true});}};
const cut3Sack2={key:'sacks2',x:8.7,z:4.3,life:1e9,draw(g,X,Y,t,C){const s=Math.round(cut3Slid(C,'sacks')*26);for(const i of [-17,17]){g.fillStyle='rgba(8,6,10,.35)';g.beginPath();g.ellipse(X+i,Y+s,14,4,0,0,7);g.fill();drawSpr('in_feedsack',X+i,Y+s,null,null,0,{ctx:g});
    cut3P(g,X+i-15,Y+s-17,30,11,'#2a1810');cut3P(g,X+i-14,Y+s-16,28,9,'#e8d8b0');g.font='8px "Hollow Pixel",monospace';g.fillStyle='#3a1c14';g.textAlign='center';g.fillText('HOLLOW',X+i,Y+s-9);g.textAlign='left';}}};
const cut3TuckLie=(g,x,y,t,C,a)=>{g.fillStyle='rgba(8,6,10,.35)';g.beginPath();g.ellipse(x,y,15,4,0,0,7);g.fill();const w=a.wag&&C.t-a.wag;if(typeof tuck3Has==='function'&&tuck3Has()){tuck3Draw(x,y,'lie','W',9+t*.7,{ctx:g});if(w>=0&&w<.7){const s=w<.35?-3:0;cut3P(g,x+15,y-9+s,5,3,'#24140c');cut3P(g,x+15,y-8+s,4,1,'#7a4a26');}}else if(typeof cp3DogDraw==='function')cp3DogDraw(x,y,{d:-1,lie:1});else cut3Tuck(g,x,y,t,C,a);};
const cut3Bowl=(x,z)=>({key:'bowl',x,z,life:1e9,draw(g,X,Y){cut3P(g,X-8,Y-6,16,6,'#14121a');cut3P(g,X-7,Y-5,14,4,'#7c8290');cut3P(g,X-7,Y-5,4,4,'#a8aebc');cut3P(g,X-6,Y-8,12,3,'#3a2014');cut3P(g,X-5,Y-9,9,3,'#8a5a30');cut3P(g,X-3,Y-9,3,1,'#c08a4c');}});
CUT3.scenes['ch2_10b_feed']={real:1,room:'shop_feed',mark:[0,0],mus:'valley',fadeIn:.9,cast:{you:{at:[7.5,8.5,'N']},ezra:{at:[11.75,3.62,'E']},tuck:{at:[6.2,7.5,'W'],draw:cut3TuckLie}},beats:[
  {fx:[cut3Hen,cut3Sack2,cut3Bowl(5.35,7.65)],cam:{x:9.4,z:5.2,k:1,t:0},walk:{you:[[8.4,7],[10.6,5.35]]},sp:1.7,face:{you:'N'},wait:.6},{pose:{ezra:'kneel'},wait:.8},
  {cam:{x:11.2,z:3.95,k:2,t:1.7,e:'io',kp:1.5},wait:'walk'},{say:['ezra','“No. We’ve talked about this.”','neutral']},{sfx:['hens'],emo:{ezra:'...'},wait:.8},
  {pose:{ezra:null},dir:{ezra:'S'},wait:.4},{say:['ezra','“Not you. You’re all right. Shut the gate behind you.”','neutral']},
  {ask:[['“I’ve come for the hens’ feed.”',[{say:['ezra','“Good. They’ve been asking.”','happy']}]],['“Is she in trouble?”',[{dir:{ezra:'E'},wait:.6},{say:['ezra','“She knows what she did.”','neutral']}]]]},
  {cam:{x:9.6,z:4.6,k:1.5,t:1.6,e:'io'},walk:{ezra:[[11.2,3.4],[9.2,3.35],[8.7,3.75]],you:[[10.4,6]]},sp:2.1,face:{ezra:'S',you:'W'},wait:'walk'},
  {pose:{ezra:'push'},run(C){cut3SlidTo(C,'sacks',0,1,.9);},sfx:'cloth',walk:{ezra:[[8.7,4.4]]},sp:.75,wait:1},{pose:{ezra:null},sfx:'earth',cam:{x:9.4,z:4.9,k:2,t:.9,kp:1.5},wait:.7},
  {dir:{ezra:'E'},say:['ezra','“Two sacks. He paid to the end of the month. He was always very exact about that.”','neutral']},
  {say:['ezra','“They’re shut up in your barn. I go up mornings. They’ll not come out for me.”','neutral']},
  {cam:{x:6.6,z:7,k:2,t:1.5,e:'io',kp:1.5},dir:{ezra:'S',you:'W'},wait:2},{say:['ezra','“That’s his dog. He won’t eat. He’s waiting on someone.”','worried']},
  {walk:{ezra:[[7.9,4.9],[7.75,6.6],[7.3,7.35]],you:[[8.7,7.3]]},sp:2.2,face:{ezra:'W',you:'W'},wait:.4},
  {ask:[['“What’s his name?”',[{say:['ezra','“Tuck. He knows it’s his. He’s just not answering to it at the moment.”','happy']},{run(C){C.act.tuck.wag=C.t;},wait:.9}]],
    ['“He looks well fed.”',[{say:['ezra','“That’s fur.”','worried']},{pose:{ezra:'kneel'},wait:.7},{say:['ezra','“Isn’t it, Tuck. That’s all fur.”','worried']},{run(C){C.act.tuck.wag=C.t;},wait:.9},{pose:{ezra:null},wait:.2}]]]},
  {dir:{ezra:'E'},cam:{x:8,z:6.7,k:2,t:.9,kp:1.5},wait:.6},{say:['ezra','“Take the cart. Mind the wheel. It’s got opinions.”','neutral']},{wait:.4}]};

// 10c. Gideon, who never looks up. Before the bellows, and after
const cut3Hammer=(C,n)=>{const a=C.act.gideon;if(!a)return;cut3Pose(a,'blow');C.hit=C.t+.26;cut3Sfx(C,'anvil');};
const CUT3_IRON={key:'iron',x:3.2,z:3.95,dz:.02,life:1e9,draw(g,X,Y,t,C){cut3P(g,X-12,Y-32,15,3,'#5a1408');cut3P(g,X-11,Y-32,13,2,'#ff7a24');cut3P(g,X-9,Y-32,7,1,'#ffd890');const u=C.hit&&C.t-C.hit;if(u>=0&&u<.4)for(let i=0;i<9;i++){const a=i/9*6.28+C.hit,r=u*(50+i%3*26);cut3P(g,X-4+Math.cos(a)*r,Y-33+Math.sin(a)*r*.6+u*u*90,u<.2?2:1,u<.2?2:1,i&1?'#ffe9a8':'#ff9a3c');}},
  glow(C){const u=C.hit&&C.t-C.hit;cut3Glow(C,3.1,3.95,30,46+(u>=0&&u<.25?40:0),[255,150,60],.6);cut3Glow(C,2.2,1.5,34,150*cut3Flick(C.t)*(1+.35*(C.heat||0)),[255,130,50],.75);}};
CUT3_H.tools={back(g,x,y,C,a){for(const [i,c,h] of [[-3,'#8a5a30','#8a92a0'],[1,'#a87040','#6a7280'],[5,'#7a4a26','#9aa2b0']]){const s=a.dir==='W'?1:-1,X=x+s*(i+7);cut3P(g,X-1,y-50+Math.abs(i),4,44,'#1c100a');cut3P(g,X,y-49+Math.abs(i),2,42,c);cut3P(g,X-4,y-53+Math.abs(i),10,5,'#14121a');cut3P(g,X-3,y-52+Math.abs(i),8,3,h);}}};
const CUT3_LAID={key:'laid',x:6.6,z:1.24,dz:.02,life:1e9,draw(g,X,Y){for(const [i,c] of [[0,'#a87040'],[4,'#7a4a26'],[8,'#8a5a30']]){cut3P(g,X-14+i,Y-31+i,34,3,'#1c100a');cut3P(g,X-13+i,Y-31+i,32,2,c);cut3P(g,X-18+i,Y-34+i,6,8,'#14121a');cut3P(g,X-17+i,Y-33+i,4,6,'#8a92a0');}}};
// the calendar by the door: a leaf for each day, and whatever day it is, that one
CUT3.wides.forge_day={w:760,h:560,rest:{x:380,y:262,z:1},vig:.6,*make(){const R=cut3Ras(760,560),B=cut3Rmp('#0c0808','#1c1210','#30201a','#483024','#644632'),P=cut3Rmp('#8a7a5c','#b8a680','#d8c8a0','#ece0be','#f8f0d8'),I=cut3Hx('#2a1a16');
    R.fill((x,y)=>{const j=y%58;let v=.56-Math.hypot(x-330,y-240)/900+(cut3Vn(x/46+Math.floor(y/58)*7,y/4)-.5)*.36;if(j<3)v=.04;else if(j<6)v+=.1;return R.q(B,cut3Cl(v,0,.99),x,y,.8);});yield;
    R.box(262,96,244,384,cut3Hx('#0a0606'));for(let y=100;y<470;y++)for(let x=258;x<498;x++){const top=y<176;let v=top?.3:.78-(x-258)/900-(y-176)/1500+(cut3Vn(x/20,y/20)-.5)*.12;if(!top&&y>456-(cut3Hn(x>>2,3)*5|0))continue;R.set(x,y,top?R.q(cut3Rmp('#3a1210','#5a1c16','#7c2a1e','#9c3c28'),cut3Cl(v+(cut3Vn(x/9,y/9)-.5)*.3,0,.99),x,y,.8):R.q(P,cut3Cl(v,0,.99),x,y,.6));}
    R.box(258,176,240,3,cut3Hx('#1c0a08'));for(let y=-9;y<=9;y++)for(let x=-9;x<=9;x++)if(x*x+y*y<74)R.set(378+x,112+y,cut3Hx(x+y<-5?'#b8bcc8':x+y<5?'#7c8290':'#3a3c48'));
    // the ring round it, gone over and over with a carpenter's pencil
    for(let k=0;k<4;k++)for(let a=0;a<6.6;a+=.004){const r=1+.05*Math.sin(a*2+k*2)+k*.022,x=378+Math.cos(a+k*.4)*96*r,y=316+Math.sin(a+k*.4)*62*r;for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(cut3Hn(x+i,y+j)>.18)R.mix(x+i,y+j,I,.85);}yield;
    const F={O:'01110100011000110001100011000101110',C:'01111100001000010000100001000001111',T:'11111001000010000100001000010000100',B:'11110100011000111110100011000111110',E:'11111100001000011110100001000011111',R:'11110100011000111110101001001010001',U:'10001100011000110001100011000101110',S:'01111100001000001110000010000111110'},
      w=(t,n,y,k)=>{const x0=378-Math.round((t.length*6-1)*n/2);for(let q=0;q<t.length;q++)for(let i=0;i<35;i++)if(F[t[q]][i]==='1')R.box(x0+(q*6+i%5)*n,y+(i/5|0)*n,n,n,cut3Hx(k));};
    w('OCTOBER',4,136,'#f0d8a8');w('TUES',6,294,'#2a1a16');const c=R.done();return [{c,x:0,y:0,p:1}];}};
CUT3.scenes['ch2_10c_forge']={real:1,room:'shop_forge',mark:[0,0],mus:'',fadeIn:.8,cast:{you:{at:[7.5,8.5,'N'],hold:CUT3_H.tools},gideon:{at:[3.2,4.55,'N']}},beats:[
  {pre:['forge_day'],fx:[CUT3_IRON],cam:{x:5.6,z:2.9,k:1,t:0,xp:4.8},wait:.5},{run:cut3Hammer,wait:.48},{run:cut3Hammer,wait:.48},{run:cut3Hammer,walk:{you:[[6.4,6.6],[5.3,5.35]]},sp:1.7,face:{you:'W'},wait:1.1},
  {cam:{x:4.6,z:2.7,k:1.5,t:1.8,e:'io',xp:4.4},run:cut3Hammer,wait:.48},{run:cut3Hammer,wait:.48},{run:cut3Hammer,wait:'walk'},{wait:.3},{say:['gideon','“You’re in the light.”','neutral']},
  {walk:{you:[[5.6,4.4],[6.55,2.35]]},sp:1.7,face:{you:'N'},cam:{x:4.7,z:2.4,k:1.5,t:1.6,e:'io'},run:cut3Hammer,wait:'walk'},
  {pose:{you:'give'},wait:.3},{pose:{you:null},hold:{you:null},fx:[CUT3_LAID],sfx:['wood',['wood']],wait:.6},{run:cut3Hammer,wait:.8},{say:['gideon','“That’s his hoe.”','neutral']},{dir:{you:'W'},wait:.2},
  {ask:[['“How can you tell?”',[{run:cut3Hammer,wait:.6},{say:['gideon','“Rivet.”','neutral']}]],['“He asked you to sharpen them.”',[{run:cut3Hammer,wait:.6},{say:['gideon','“He asked in August.”','neutral']}]]]},
  {run:cut3Hammer,wait:.6},{say:['gideon','“Leave it. Tuesday.”','neutral']},{dir:{you:'E'},wait:.5},
  {flash:'#000',ft:.1,card:'forge_day',run(C){cut3PanTo(C,{x:380,y:268,z:1.06,t:3,e:'lin'});},wait:1.9},{flash:'#000',ft:.1,card:'',cam:{x:4.7,z:2.4,k:1.5,t:0},wait:.4},
  {run:cut3Hammer,wait:.6},{say:['gideon','“Bellows.”','neutral']},{dir:{you:'E'},wait:.4},{dir:{you:'S'},wait:.4},{emo:{you:'?'},wait:.7},{run:cut3Hammer,wait:.6},{say:['gideon','“You.”','neutral']},{dir:{you:'W'},wait:.5}]};
CUT3.scenes['ch2_10c_forge/2']={real:1,room:'shop_forge',mark:[0,0],mus:'',fadeIn:.5,cast:{you:{at:[3.5,1.95,'W']},gideon:{at:[3.2,4.55,'N']}},beats:[
  {fx:[CUT3_IRON,CUT3_LAID],run(C){C.heat=1;cut3Pose(C.act.you,['thrust',[1,2,3,4,3,2],.13]);},sfx:'bellows',cam:{x:4.2,z:2.4,k:1.5,t:0},wait:1.5},{sfx:'bellows',wait:.6},{say:['gideon','“Good. Stop. Good.”','neutral']},
  {pose:{you:null},run(C){C.heat=.4;},dir:{you:'S'},wait:.6},{run:cut3Hammer,wait:.5},{run:cut3Hammer,wait:.8}]};

// 10d. Ida's kitchen: the rack fills, six pumpkins come in over the step, and one loaf of the twelve is put by
const cut3Loaf=(g,X,Y,k)=>{cut3P(g,X-6,Y-6,13,7,'#2a1408');cut3P(g,X-5,Y-6,11,6,'#a8602a');cut3P(g,X-5,Y-7,11,1,'#2a1408');cut3P(g,X-4,Y-6,9,2,k?'#f0b868':'#d08c44');for(let i=0;i<3;i++)cut3P(g,X-3+i*3,Y-6,1,3,'#7a3e18');};
// the parsonage's table with its candle taken off it, for the baking
let cut3TabC=null;
const cut3Tab={key:'tab',x:2,z:3.9,life:1e9,draw(g,X,Y){const m=SPR.in_table;if(!cut3TabC){const c=cut3Mk(m.fw,m.fh);drawSpr('in_table',m.ax,m.ay,null,null,0,{ctx:c.g});const d=c.g.getImageData(33,0,6,24);c.g.putImageData(d,25,0);cut3TabC=c;}g.drawImage(cut3TabC,X-m.ax,Y-m.ay);}};
const CUT3_KIT=[cut3Tab,{key:'rack',x:5.65,z:.98,life:1e9,draw(g,X,Y,t,C){const n=C.loaves===undefined?9:C.loaves;cut3P(g,X-26,Y-68,52,69,'#1c0e08');cut3P(g,X-24,Y-66,48,64,'#2e1a10');for(let r=0;r<4;r++){const y=Y-51+r*16;cut3P(g,X-26,y,52,4,'#1c0e08');cut3P(g,X-25,y,50,2,'#8a5a30');for(let i=0;i<3;i++)if((3-r)*3+i<n)cut3Loaf(g,X-16+i*16,y-1);}
    for(const x of [-26,23]){cut3P(g,X+x,Y-68,3,69,'#1c0e08');cut3P(g,X+x+1,Y-67,1,67,'#7a4a26');}}},
  {key:'dough',x:2,z:3.9,dz:.02,life:1e9,draw(g,X,Y,t,C){const p=C.pl||0;Y+=12;for(const [x,y,w] of [[-19,-37,9],[6,-33,12],[-8,-30,16],[12,-39,7]])cut3P(g,X+x,Y+y,w,1,'#efe6d4');
      if(!p){const s=C.knead?Math.round(Math.sin(t*6)*2):0;cut3P(g,X-10-s,Y-41,21+s*2,10,'#4a3420');cut3P(g,X-9-s,Y-41,19+s*2,9,'#e4d2ac');cut3P(g,X-7-s,Y-41,13+s*2,3,'#f8ecd0');cut3P(g,X-8,Y-34,17,2,'#b89c70');return;}
      cut3P(g,X-13,Y-34,27,5,'#1c1418');cut3P(g,X-12,Y-34,25,3,'#e8e4dc');cut3P(g,X-10,Y-33,21,1,'#a8a4a8');
      if(p===2){cut3Loaf(g,X,Y-33,1);for(let i=0;i<4;i++){const u=(t*.45+i*.25)%1;cut3P(g,X-5+i*3+Math.round(Math.sin(t*2+i)*2),Y-43-Math.round(u*16),1,2,`rgba(255,246,228,${(.5*(1-u)).toFixed(2)})`);}}
      if(p===3){cut3P(g,X-10,Y-41,21,9,'#2a2430');cut3P(g,X-9,Y-41,19,8,'#dcd8e0');cut3P(g,X-7,Y-42,15,2,'#f6f2f4');for(const i of [-6,0,6])cut3P(g,X+i,Y-41,1,8,'#8a5a78');for(const j of [-39,-36])cut3P(g,X-9,Y+j,19,1,'#8a5a78');cut3P(g,X-12,Y-34,3,3,'#dcd8e0');cut3P(g,X+10,Y-34,3,3,'#dcd8e0');}}},
  {key:'motes',x:2.2,z:3.9,dz:.4,life:1e9,draw(g,X,Y,t){for(let i=0;i<26;i++){const u=(cut3Hn(i,7)+t*(.02+cut3Hn(i,9)*.03))%1,x=X-44+cut3Hn(i,3)*96+Math.sin(t*.7+i)*5,y=Y-104+u*92;cut3P(g,x,y,1,1,`rgba(255,244,214,${(.75*Math.sin(u*3.14)).toFixed(2)})`);}}}];
const CUT3_SIXP=[[3.5,4.25],[4.25,4.45],[5,4.25],[3.9,5.15],[4.75,5.25],[5.5,5]],cut3SixP=n=>CUT3_SIXP.map(([x,z],i)=>cut3Thing(i%3===1?'pumpkin_b':'pumpkin',x,z,{key:'six'+i,draw(g,X,Y,t,C){if((C.pk||0)>i){g.fillStyle='rgba(8,6,10,.35)';g.beginPath();g.ellipse(X,Y,12,4,0,0,7);g.fill();drawSpr(i%3===1?'pumpkin_b':'pumpkin',X,Y,null,null,0,{ctx:g});}}}));
const cut3Trip=n=>({flash:'#000',ft:.09,run(C){C.pk=n;},at:{you:[n===4?4.3:3.4,n===4?3.95:3.75,'S']},sfx:'wood',wait:.42});
CUT3_H.loaf={front(g,x,y,C,a){const X=x+(a.dir==='E'?7:a.dir==='W'?-7:0);if(a.dir!=='N')cut3Loaf(g,X,y-17,1);}};
CUT3_H.pump={front(g,x,y,C,a){if(a.dir!=='N')drawSpr('pumpkin',x+(a.dir==='E'?6:a.dir==='W'?-6:0),y-9,null,null,0,{ctx:g});},back(g,x,y,C,a){if(a.dir==='N')drawSpr('pumpkin',x,y-12,null,null,0,{ctx:g});}};
const CUT3_HOUT=[['in_table'],['in_chess'],['in_chair'],['in_chairE'],['in_kneeler'],['t_books'],['t_candle'],['in_papers']];
CUT3.scenes['ch2_10d_kitchen']={real:1,room:'home_hale',mark:[0,0],out:CUT3_HOUT,mus:'valley',fadeIn:.9,cast:{you:{at:[4,5.7,'N'],hold:CUT3_H.pump},ida:{at:[2,2.95,'S']}},beats:[
  {fx:CUT3_KIT.concat(cut3SixP()),run(C){C.knead=1;cut3Pose(C.act.ida,'push');},sfx:'hum',cam:{x:4.2,z:1.95,k:1.5,t:0,xp:3.6},walk:{you:[[3.6,4.3]]},sp:1.3,face:{you:'W'},wait:1.5},{sfx:'hum',wait:'walk'},
  {pose:{ida:null},run(C){C.knead=0;},emo:{ida:'heart'},say:['ida','“Mind the step, mind the pie, mind my elbows. Put them anywhere!”','happy']},{hold:{you:null},run(C){C.pk=1;},sfx:'wood',wait:.45},
  cut3Trip(2),cut3Trip(4),cut3Trip(6),{walk:{you:[[3.25,3.6]]},sp:1.5,face:{you:'W'},cam:{x:3.6,z:2.4,k:1.5,t:1.2,e:'io',xp:3.2},wait:'walk'},
  {dir:{ida:'E'},say:['ida','“Six! He’d bring me five and a story.”','happy']},
  {ask:[['“What was the story?”',[{say:['ida','“Slugs, mostly.”','happy']}]],['“There was a seventh.”',[{mus:'',mt:.4,dir:{ida:'S'},wait:1.1},{say:['ida','“You left that one, dear. Didn’t you?”','neutral']},{wait:.5},{mus:'valley',mt:2,dir:{ida:'E'},wait:.3}]]]},
  {say:['ida','“Well, you’ve arms. I need twelve loaves, and I’ve made nine.”','happy']},{dir:{ida:'S'},say:['ida','“Knead it like you’re angry.”','happy']},
  {ask:[['“I’m not angry.”',[{dir:{ida:'E'},say:['ida','“You came for a funeral and you can’t get home. Give it a minute.”','happy']}]],['“I’ve been saving it up.”',[{dir:{ida:'E'},say:['ida','“There we are! Not the table, dear. Just the dough.”','happy']}]]]},{wait:.3}]};
CUT3.scenes['ch2_10d_kitchen/2']={real:1,room:'home_hale',mark:[0,0],out:CUT3_HOUT,mus:'valley',fadeIn:.5,cast:{you:{at:[1.35,4.6,'N']},ida:{at:[2.7,2.95,'S']}},beats:[
  {fx:CUT3_KIT.concat(cut3SixP()),run(C){C.pk=6;C.knead=1;cut3Pose(C.act.you,'push');cut3Pose(C.act.ida,'push');},sfx:'hum',cam:{x:3.4,z:3,k:2,t:0,kp:1.5,xp:3},wait:2.2},
  {fade:[1,.5],wait:.7},{sfx:['creak',['latch']],run(C){C.loaves=12;C.pl=1;C.knead=0;C.act.you.pose=C.act.ida.pose=null;},at:{you:[3.3,3.7,'N'],ida:[5.3,1.65,'N']},light:'gold',cam:{x:4.4,z:1.95,k:1.5,t:0},wait:.4},{fade:[0,.6],wait:.8},
  {dir:{ida:'S'},say:['ida','“That’s bread. You can do that at home now, on that wicked stove.”','happy']},
  {dir:{ida:'N'},wait:.8},{hold:{ida:CUT3_H.loaf},run(C){C.loaves=11;},dir:{ida:'W',you:'W'},wait:.5},{walk:{ida:[[4.6,2.2],[2.05,3.12]]},sp:1.4,face:{ida:'S'},cam:{x:2.6,z:2.8,k:2,t:2.2,e:'io'},wait:'walk'},
  {cam:{x:2.1,z:2.88,k:3,t:1.1,e:'io',kp:2.5},wait:.3},{hold:{ida:null},pose:{ida:null},run(C){C.pl=2;},sfx:'clink',wait:1.3},{pose:{ida:'give'},wait:.35},{pose:{ida:null},run(C){C.pl=3;},sfx:'cloth',mus:'',mt:1.5,wait:1.4},
  {say:['ida','“That one’s spoken for.”','neutral']},{wait:.7}]};

// 10e. Nine turnips on Caitlyn's counter
const cut3Nine={key:'nine',x:14,z:3.3,dz:.02,life:1e9,draw(g,X,Y,t,C){const n=C.nine?cut3Cl(Math.floor((t-C.nine)/.24)+1,0,9):0;for(let i=0;i<n;i++){const h=cut3Hn(i,31),q=C.turned&&i===6?t-C.turned:-1;drawSpr('icon_turnip',X-42+i*9.5,Y-31-(i&1?0:3)-(q>=0&&q<.2?3:0),null,null,0,{ctx:g,flip:(h>.5)!==(q>=.1)});}}};
CUT3_H.slip={front(g,x,y,C,a){if(a.dir==='N')return;const X=x+(a.dir==='E'?4:a.dir==='W'?-13:-4),Y=y-17,p=Math.round(Math.sin(C.t*6)*2);cut3P(g,X-1,Y-1,11,9,'#24140c');cut3P(g,X,Y,9,7,'#e8dcc0');for(let i=0;i<3;i++)cut3P(g,X+1,Y+1+i*2,5+(i&1)*2,1,'#8a7a64');cut3P(g,X+5+p,Y-4,1,6,'#e0b040');cut3P(g,X+5+p,Y-5,1,1,'#c0584a');}};
CUT3_SFX.nine=()=>{for(let i=0;i<9;i++){A.tone(170+(i%3)*14,.08,'triangle',.14,{delay:i*.24,slide:120});A.hiss(.03,.07,'lowpass',1300,{delay:i*.24,a:.002});}};
CUT3.scenes['ch2_10e_nine']={real:1,room:'store',mark:[0,0],mus:'valley',fadeIn:.9,cast:{you:{at:[13.2,5.4,'N']},mae:{at:[14,2.62,'S']},pip:{at:[11.85,3.15,'E'],hold:CUT3_H.slip}},beats:[
  {fx:[cut3Nine],run(C){C.act.pip.kid=1;},cam:{x:13.4,z:3.5,k:1.5,t:0,kp:1.5},walk:{you:[[14,4.2]]},sp:1.4,face:{you:'N'},wait:'walk'},{run(C){C.nine=C.t;},sfx:'nine',cam:{x:13.4,z:3.2,k:2,t:2.6,e:'io',kp:1.5},wait:2.5},
  {say:['mae','“Nine.”','happy']},{dir:{mae:'W'},wait:.45},{dir:{mae:'E'},wait:.55},{dir:{mae:'S'},say:['mae','“Nine. And they’re ugly. He’d be so proud.”','happy']},
  {say:['mae','“Nine every Saturday. I never once needed nine turnips.”','neutral']},
  {ask:[['“What did you do with them all?”',[{dir:{pip:'S'},say:['pip','“Soup.”','angry']}]],['“So why nine?”',[{dir:{pip:'S'},wait:.4},{say:['pip','“So he’d have to come in.”','neutral']}]]]},
  {dir:{pip:'E'},emo:{mae:'...'},wait:.8},{dir:{mae:'N'},wait:1.2},{dir:{mae:'S'},wait:.4},{run(C){C.turned=C.t;},sfx:'wood',wait:.8},
  {say:['mae','“Ninety coins. That’s the good price. That’s the Saturday price.”','happy']},{sfx:['clink',['clink']],pose:{you:'reach'},wait:.5},{pose:{you:null}},
  {say:['mae','“And while I’ve got you: start giving people things. Small things.”','happy']},{say:['mae','“Two a week, or folk think you want something.”','happy']},
  {ask:[['“What do people like?”',[{say:['mae','“Ask them about anything else, and listen.”','happy']}]],['“Would you like a turnip?”',[{emo:{mae:'!'},say:['mae','“Out. Get out of my shop.”','happy']}]]]},
  {walk:{mae:[[15.3,1.7]]},sp:1.5,face:{mae:'N'},cam:{x:13.2,z:2.9,k:2,t:1.2,e:'io',kp:1.5},wait:1},{dir:{pip:'S',you:'W'},wait:.4},{say:['pip','“She likes sunflowers. I didn’t say anything.”','neutral']},{dir:{pip:'E'},wait:.6}]};

// 10f. Agnes, and the two lamps. The light over her door, and the new one waiting on the rail
const cut3Lp=(g,X,Y,on,t)=>{cut3P(g,X-1,Y-17,3,2,'#14100e');cut3P(g,X-3,Y-15,1,5,'#14100e');cut3P(g,X+3,Y-15,1,5,'#14100e');cut3P(g,X-4,Y-12,9,3,'#2a2018');cut3P(g,X-4,Y-9,9,8,'#14100e');cut3P(g,X-3,Y-9,7,8,on?'#ffb84a':'#4a505c');if(on){cut3P(g,X-1,Y-7,3,5,'#ffe9a8');cut3P(g,X,Y-6-(Math.sin(t*11)>0?1:0),1,4,'#fffbe6');}else cut3P(g,X-3,Y-9,2,5,'#8a92a0');cut3P(g,X-4,Y-1,9,3,'#2a2018');};
const CUT3_PORCH=[{key:'kbox',x:3.15,z:-.85,life:1e9,draw(g,X,Y){cut3P(g,X-17,Y-15,34,16,'#1c100a');cut3P(g,X-16,Y-14,32,14,'#6a4426');cut3P(g,X-16,Y-14,32,2,'#946038');cut3P(g,X-16,Y-7,32,1,'#3e2616');for(let i=0;i<13;i++){const h=5+(cut3Hn(i,51)*8|0);cut3P(g,X-15+i*2.4,Y-15-h,3,h+1,'#24140c');cut3P(g,X-14+i*2.4,Y-14-h,1,h,['#a87848','#8a5c34','#c49a64'][i%3]);}cut3P(g,X-16,Y-18,32,1,'#d8c49a');}},
  {key:'lamprail',x:2.88,z:-1.2,life:1e9,draw(g,X,Y,t,C){Y-=2;cut3Lp(g,X,Y-26,0,t);
    if(C.lm===2)for(let i=0;i<7;i++){const u=(t*.3+i/7)%1;cut3P(g,X+Math.round(Math.sin(u*7+i)*3*u),Y-45-Math.round(u*26),2,2,`rgba(190,188,196,${(.6*(1-u)).toFixed(2)})`);}}}];
CUT3_H.oil={front(g,x,y,C,a){if(a.dir==='N')return;const X=x+(a.dir==='E'?6:a.dir==='W'?-6:0),Y=y-(a.id==='agnes'?6:15);for(const i of [-9,1]){cut3P(g,X+i,Y-9,8,11,'#1c120c');cut3P(g,X+i+1,Y-7,6,8,'#c88a2c');cut3P(g,X+i+1,Y-7,2,7,'#f0c468');cut3P(g,X+i+2,Y-10,4,3,'#6a5a4a');}cut3P(g,X-6,Y-14,13,5,'#1c120c');cut3P(g,X-5,Y-13,11,3,'#e4d8bc');cut3P(g,X-5,Y-13,3,3,'#9a3a2a');}};
const CUT3_POUT=[['parkbench',101.6,21.6],['pumpkin_b',101.6,21.15],['jack',106.4,21.15]];
// her front door, standing open. def.hall: at dusk, with the hall behind it and the shut door at its end; by day that door's open as well
const cut3AgDoor={key:'agdoor',x:1,z:-1.87,life:1e9,draw(g,X,Y,t,C){const x0=X-13,y0=Y-47,w=27,h=48,D=C.def.hall;cut3P(g,x0,y0,w,h,D?'#0e0b14':'#8c9ca4');
    if(D){for(let i=0;i<6;i++){cut3P(g,x0+5+i,y0+h-2-i*3,1,2+i*3,'#17121e');cut3P(g,x0+w-2-i,y0+h-2-i*3,1,2+i*3,'#17121e');}cut3P(g,x0+10,y0+10,12,23,'#241c26');cut3P(g,x0+11,y0+11,10,21,'#30262e');cut3P(g,x0+11,y0+32,10,1,cut3Flick(t)>.96?'#ffe2a0':'#ffd688');cut3P(g,x0+10,y0+33,12,2,'#8a5a30');cut3P(g,x0+9,y0+35,14,3,'#4a2e1e');cut3P(g,x0+8,y0+38,16,5,'#2a1a16');}
    else{for(let i=0;i<w;i+=5)for(let j=0;j<26;j+=6)cut3P(g,x0+i+(j%12?2:0),y0+j+3,1,2,'#b47880');cut3P(g,x0,y0+27,w,13,'#cabc9c');cut3P(g,x0,y0+27,w,1,'#ece2c8');cut3P(g,x0,y0+40,w,8,'#9a6a3e');cut3P(g,x0+7,y0+42,12,2,'#e0b478');cut3P(g,x0+8,y0+8,11,14,'#f0e8d0');cut3P(g,x0+9,y0+9,9,12,'#cfe2ea');cut3P(g,x0+13,y0+9,1,12,'#f0e8d0');cut3P(g,x0+15,y0+16,2,5,'#d8a040');cut3P(g,x0+15,y0+13,2,3,'#ffe9a8');cut3P(g,x0+20,y0+17,6,15,'#263254');cut3P(g,x0+21,y0+18,1,13,'#506090');}
    cut3P(g,x0,y0,w,1,'#2a1a08');cut3P(g,x0,y0,1,h,'#2a1a08');cut3P(g,x0+1,y0+1,4,h-1,'#3f6a74');cut3P(g,x0+2,y0+3,2,h-6,'#5c8a92');cut3P(g,x0+5,y0+1,1,h-1,'#1c1208');cut3P(g,x0+4,y0+25,1,3,'#e0b040');cut3P(g,x0+w-1,y0,1,h,'#2a1a08');},glow(C,t){if(C.def.hall)cut3Glow(C,1,-1.87,20,30,[255,190,110],.5*cut3Flick(t));}};
const cut3AgChair=C=>{const a=C.act.agnes;a.x=2.28;a.z=-1.76;};   // on her own boards, by her own chair, behind the rail
CUT3.scenes['ch2_10f_lamps']={hall:1,real:1,place:'agnes_house',mark:'porch',out:CUT3_POUT,hour:17.2,mus:'valley',fadeIn:.9,cast:{you:{at:[1.1,3.2,'N'],hold:CUT3_H.sticks},agnes:{at:[2.28,-1.76,'S']}},beats:[
  {fx:CUT3_PORCH.concat(cut3AgDoor),run:cut3AgChair,cam:{x:1.8,z:0,k:1,t:0},walk:{you:[[2.2,.9],[3.15,.05]]},sp:1.6,face:{you:'N'},wait:1},{cam:{x:2.2,z:-.75,k:1.5,t:2.2,e:'io'},wait:'walk'},
  {pose:{you:'give'},wait:.3},{pose:{you:null},hold:{you:null},sfx:'wood',wait:.6},{walk:{you:[[2,.1]]},sp:1.4,face:{you:'N'},wait:'walk'},
  {say:['agnes','“Listen to that.”','happy']},{sfx:'wood',wait:.55},{sfx:'wood',wait:.7},{dir:{agnes:'S'},say:['agnes','“Full. It’s a different note.”','happy']},
  {say:['agnes','“My hands aren’t much tonight. Would you see to the light for me?”','neutral']},{dir:{agnes:'E',you:'E'},cam:{x:2.5,z:-.85,k:1.5,t:1.2,e:'io',xp:2.3},wait:.7},
  {say:['agnes','“There’s a fresh lamp on the rail. Light it off the old one. Then blow the old one out.”','neutral']},{dir:{you:'N',agnes:'S'},wait:.3},
  {ask:[['“Couldn’t I use a match?”',[{say:['agnes','“You could. Then it’d be a different light.”','neutral']}]],['“How long has this been going on?”',[{say:['agnes','“Thirty years. It’ll be longer tomorrow.”','neutral']}]]]},
  {wait:.4},{say:['agnes','“Never let it go out. Not once.”','neutral']},{wait:.4}]};
CUT3.scenes['ch2_10f_lamps/2']={hall:1,real:1,place:'agnes_house',mark:'porch',out:CUT3_POUT,hour:17.7,mus:'',fadeIn:.6,cast:{you:{at:[1,-.4,'E']},agnes:{at:[2.28,-1.76,'W']}},beats:[
  {fx:CUT3_PORCH.concat(cut3AgDoor),run(C){C.lm=2;cut3AgChair(C);},cam:{x:2.2,z:-.85,k:1.5,t:0},pre:['ag_hall'],sfx:'snuff',wait:2},
  {card:'ag_hall',run(C){cut3PanTo(C,{z:cut3Tall()?1.12:1.08,t:5,e:'lin'});},wait:2.4},{card:'',wait:.3},{mus:'valley',mt:2,dir:{you:'N'},wait:.4},{say:['agnes','“There. It doesn’t know the difference.”','happy']},
  {walk:{you:[[1,-1],[1.25,-1.6]]},sp:1.3,face:{you:'E'},cam:{x:1.9,z:-1.35,k:2,t:1.6,e:'io',kp:1.5},wait:'walk'},{dir:{agnes:'W'},hold:{agnes:CUT3_H.oil},sfx:'clink',wait:.7},
  {pose:{you:'give'},wait:.3},{hold:{agnes:null,you:CUT3_H.oil},pose:{you:null},sfx:'clink',wait:.5},{say:['agnes','“Take those. A house with one lamp is a house with no lamp.”','happy']},{dir:{you:'S'},wait:.9}]};

// 10g. Otto, on the dock, twelve years of next weeks on
CUT3_H.rod={tip(a){return a.id==='otto'?[-30,-50]:a.dir==='W'?[-30,-52]:a.dir==='N'?[14,-52]:[30,-50];},back(g,x,y,C,a){if(a.dir==='N')this.line(g,x,y,C,a);},front(g,x,y,C,a){if(a.dir!=='N')this.line(g,x,y,C,a);},line(g,x,y,C,a){const h=cut3Hand(a),[tx,ty]=this.tip(a),x0=a.id==='otto'&&a.dir==='S'?-Math.abs(h[0]):h[0],y0=(a.pose&&a.pose.n==='sit'?h[1]+3:h[1]);for(let i=0;i<=26;i++){const u=i/26,X=x+x0+(tx-x0)*u,Y=y+y0+(ty-y0)*u-Math.sin(u*3.14)*2;cut3P(g,X-1,Y-1,u<.3?3:2,3,'#1c100a');cut3P(g,X,Y,1,u<.3?2:1,u<.3?'#c89a5c':'#9a6a3c');}
    const f=C.float&&C.float[a.id];if(!f)return;const X=x+tx,Y=y+ty,FX=C.px(f[0]),FY=C.py(f[1])+Math.round(Math.sin(C.t*1.6+a.x)*1.2);g.strokeStyle='rgba(240,236,220,.55)';g.lineWidth=1;g.beginPath();g.moveTo(X,Y);g.quadraticCurveTo((X+FX)/2,Math.max(Y,FY)-14,FX,FY-4);g.stroke();
    cut3P(g,FX-5,FY+1,11,1,'rgba(255,240,210,.4)');cut3P(g,FX-2,FY-3,4,4,'#efe6d4');cut3P(g,FX-2,FY-5,4,3,'#c03a2a');}};
CUT3_H.perch={front(g,x,y,C,a){CUT3_H.rod.line(g,x,y,Object.assign(Object.create(C),{float:null}),a);const [tx,ty]=CUT3_H.rod.tip(a),X=Math.round(x+tx+Math.sin(C.t*3)*2),Y=y+ty,f=Math.sin(C.t*16)>0?1:0;cut3P(g,X,Y,1,20,'rgba(240,236,220,.7)');cut3P(g,X-3,Y+19,7,13,'#101a10');cut3P(g,X-2,Y+20,5,11,'#6a8a3c');cut3P(g,X-2,Y+20,2,11,'#c8c878');for(const j of [22,25,28])cut3P(g,X,Y+j,3,1,'#2e4420');cut3P(g,X-3+f,Y+31,6,4,'#101a10');cut3P(g,X-2+f,Y+32,4,2,'#d8642c');cut3P(g,X,Y+21,1,1,'#fff');}};
const cut3LowSun=()=>{S.hour=S.hour<12?6.7:17.3;};   // whichever end of the day he's there, the sun is low on the water
const cut3Bkt=(k,x,z)=>({key:k,x,z,life:1e9,draw(g,X,Y,t,C){Y+=k==='bk2'?Math.round(cut3Slid(C,'bk')*9)-9:0;g.fillStyle='rgba(6,6,10,.4)';g.beginPath();g.ellipse(X+1,Y,12,4,0,0,7);g.fill();for(let j=0;j<16;j++){const w=8+Math.round(j*.22);cut3P(g,X-w-1,Y-16+j,w*2+2,1,'#160e0a');for(let i=-w;i<w;i++)cut3P(g,X+i,Y-16+j,1,1,(i+40)%5===0?'#3e2818':i<-w*.3?'#a0744a':i<w*.45?'#7e5634':'#5a3a22');}for(const j of [-13,-4])cut3P(g,X-9-(j>-9?2:0),Y+j,18+(j>-9?4:0),2,'#6a7280');cut3P(g,X-8,Y-19,16,5,'#160e0a');cut3P(g,X-7,Y-18,14,3,'#b88a58');}});
const CUT3_BKT=[cut3Bkt('bk1',-.62,-.1),cut3Bkt('bk2',.55,-.12)];
// the water under the dock, with the two of you in it. w.w.hf: when the third one is there; it is there for a tenth of a second, and it makes no sound
CUT3.wides.pond_water={w:760,h:560,rest:{x:390,y:300,z:1},tall:{x:400,y:296,z:1},vig:.55,*make(){const R=cut3Ras(760,560),S=cut3Rmp('#141a28','#1e2836','#2e3a46','#4c4c4e','#7c6250','#ac7c50','#d49c58','#f0c078'),W=cut3Rmp('#120a08','#22140c','#382214','#523420','#6e4a2e','#8a6240');
    R.fill((x,y)=>{const sun=Math.exp(-Math.pow((x-520)/150,2))*.3,r=(cut3Vn(x/70+y/40,y/5)-.5)*.34+(cut3Vn(x/24,y/2.4)-.5)*.16;return R.q(S,cut3Cl(.78-y/560*.62+sun*(1-y/700)+r,0,.99),x,y,1);});yield;
    // lily leaves at the left, and the last planks of the dock along the bottom
    for(let i=0;i<13;i++){const cx=30+cut3Hn(i,71)*150,cy=70+cut3Hn(i,72)*250,r=16+cut3Hn(i,73)*16;for(let y=-r;y<r;y++)for(let x=-r*1.7;x<r*1.7;x++){const d=Math.hypot(x/1.7,y)/r;if(d>1||(Math.abs(y+x*.2)<2&&x>0))continue;R.set(cx+x,cy+y,R.q(cut3Rmp('#0c1812','#162a1c','#264228','#3e5e34','#64803e'),cut3Cl(.62-y/r*.24-d*.2+(cut3Vn((cx+x)/7,(cy+y)/4)-.5)*.3-(d>.9?.3:0),0,.99),x,y,.7));}}yield;
    for(let x=0;x<760;x++){const p=((x+18)%92),e=424+Math.round(cut3Hn((x+18)/92|0,5)*7);for(let y=e;y<560;y++){let v=.5+(cut3Vn(x/3+((x+18)/92|0)*9,y/44)-.5)*.45-(y-e<3?-.3:0)+(y-e)/400;if(p<3)v=.03;R.set(x,y,R.q(W,cut3Cl(v,0,.99),x,y,.8));}for(let y=e-15;y<e;y++)R.mix(x,y,[8,8,14],.5);}
    const c=R.done(),Q=cut3Ras(150,262),K=cut3Rmp('#040408','#08080e','#0e0e16');   // too tall, too thin, a round head
    for(let y=0;y<262;y++)for(let x=0;x<150;x++){const hd=Math.hypot((x-75)/27,(y-26)/24)<1,nk=y>46&&y<64&&Math.abs(x-75)<5,sh=y>=62&&Math.abs(x-75)<9+Math.min(1,(y-62)/16)*10-(y-62)*.018,ar=y>=70&&y<264&&Math.abs(Math.abs(x-75)-(24+(y-70)*.05))<4;if(hd||nk||sh||ar)Q.set(x,y,Q.q(K,cut3Cl(.4+(cut3Vn(x/8,y/20)-.5)*.5,0,.99),x,y,.8));}const hol=Q.done();yield;
    const wob=(g,p,x,y,t,a,n=1)=>{g.globalAlpha=a;for(let j=0;j<p.height;j+=3){const s=Math.round((Math.sin(j*.11+t*1.7)*(1.2+(p.height-j)*.012)+Math.sin(j*.31-t*2.3)*1.1)*n);g.globalAlpha=((j/3|0)+(t*1.5|0))%11===0?a*.45:a;g.drawImage(p,0,j,p.width,3,x+s,y+j,p.width,3);}g.globalAlpha=1;};
    return [{c,x:0,y:0,p:1},{p:1,draw(g,t,C,w){const q=w.w||{},m='#6a5a5c',y=cut3Tint('farmer','idle','S',0,m,'#e8b070',3.4),o=cut3Tint('otto','sit','S',0,m,'#e8b070',3.4),h=q.hf!==undefined&&C.t-q.hf>=0&&C.t-q.hf<.1;if(h)wob(g,hol,408,160,t,.94,.4);if(y)wob(g,y,456-y.ax,420-y.ay,t,.86);if(o)wob(g,o,322-o.ax,412-o.ay,t,.86);}}];}};
CUT3.scenes['ch2_10g_dock']={real:1,place:'pond',mark:'dock_end',mus:'valley',fadeIn:1,cast:{you:{at:[0,-5.2,'S']},otto:{at:[-.62,-.05,'S'],lift:11,hold:CUT3_H.rod}},beats:[
  {fx:CUT3_BKT,run(C){cut3LowSun();cut3Pose(C.act.otto,'sit');C.float={otto:[-1.9,1.75]};},sfx:'frogs',cam:{x:0,z:-1.2,k:1,t:0},walk:{you:[[.3,-1.25]]},sp:1.7,face:{you:'S'},wait:1.4},{cam:{x:.2,z:-.5,k:2,t:2,e:'io',kp:1.5},wait:'walk'},
  {say:['otto','“Shh. I’ve one on here the size of a door.”','happy']},{sfx:'frogs',wait:1.6},{say:['otto','“He’s thinking about it.”','neutral']},
  {ask:[['“I’m here instead of him.”',[{dir:{otto:'E'},wait:.5},{say:['otto','“Twelve years of next weeks.”','happy']},{run(C){cut3SlidTo(C,'bk',0,1,.35);},sfx:'wood',wait:.6},{say:['otto','“Sit down. You’ll do.”','happy']}]],['“What sort of door?”',[{say:['otto','“Barn.”','happy']}]]]},
  {walk:{you:[[.55,-.05]]},sp:1.4,face:{you:'S'},wait:'walk'},{run(C){const a=C.act.you;a.lift=11;cut3Pose(a,'sit');},wait:.5},{dir:{otto:'E',you:'W'},wait:.4},{hold:{you:CUT3_H.rod},sfx:'cloth',wait:.6},
  {say:['otto','“That’s his rod. I kept it on my wall, so he’d see it when he came in to say no.”','happy']},{dir:{you:'S',otto:'S'},wait:.4},{say:['otto','“Out past the lilies. Wait for the third tug. The first two are only manners.”','happy']},{wait:.4}]};
CUT3.scenes['ch2_10g_dock/2']={real:1,place:'pond',mark:'dock_end',mus:'valley',fadeIn:.5,cast:{you:{at:[.55,-.05,'S'],lift:11,hold:CUT3_H.perch},otto:{at:[-.62,-.05,'E'],lift:11,hold:CUT3_H.rod}},beats:[
  {pre:['pond_water'],fx:CUT3_BKT,run(C){cut3LowSun();cut3Pose(C.act.otto,'sit');cut3Pose(C.act.you,'sit');C.float={otto:[-1.9,1.75]};},sfx:['splash',['frogs']],emo:{otto:'!'},cam:{x:.2,z:-.1,k:2,t:0,kp:1.5},wait:1.1},
  {say:['otto','“Look at him! That’s a perch, that is. I’d one out of here once, as long as a—”','happy']},{mus:'',mt:.05,dir:{otto:'S'},wait:1.5},
  {flash:'#000',ft:.08,card:'pond_water',run(C){C.wide.w={};cut3PanTo(C,{z:1.05,t:5,e:'lin'});},wait:2},{run(C){C.wide.w.hf=C.t;},wait:1.3},
  {flash:'#000',ft:.08,card:'',hold:{you:CUT3_H.rod},dir:{you:'N'},run(C){const a=C.act.you;a.lift=0;a.pose=null;a.x=.25;a.z=-.5;C.float.you=[1.9,1.75];},cam:{x:.1,z:-2.6,k:1.5,t:0},wait:1.7},   // the dock, the bank, the reeds. Nothing
  {cam:{x:.2,z:-.1,k:2,t:.9,e:'io',kp:1.5},wait:.8},{dir:{you:'S'},wait:.6},{say:['otto','“Bring your line in.”','scared']},
  {ask:[['“What did you see?”',[{wait:.6},{say:['otto','“Water. Bring your line in.”','neutral']}]],['“As long as a what?”',[{wait:.6},{say:['otto','“It was a small fish. It was always a small fish.”','angry']}]]]},
  {run(C){const a=C.act.otto;a.lift=0;a.pose=null;C.float={};},dir:{otto:'E'},wait:.6},{say:['otto','“Keep the rod. Go home by the road.”','neutral']},{sfx:'frogs',wait:1}]};

// ---------------------------------------------------------------- the Harvest Supper, in two parts: the salt stops at your hand (you pass it on, in play), and the
// rest. [0,0] is the square's view mark. Two rows of three tables, a bench along each side; the far side sits facing us. The chair at the head is empty, and so is the one place nobody laid (-.6, 4)
const CUT3_SEAT={mae:[-1.2,2.32,'S'],pip:[1.12,2.32,'S'],hollis:[-5.72,2.32,'S'],agnes:[-4.6,2.32,'S'],silas:[-3.46,2.32,'S'],june:[3.24,2.32,'S'],ezra:[4.4,2.32,'S'],dunn:[5.54,2.32,'S'],
  bram:[-4.92,4.07,'N'],gideon:[-3.4,4.07,'N'],otto:[4.08,4.07,'N'],orla:[5.6,4.07,'N'],maud:[-5,-.9,'S'],della:[-3.46,-.9,'S'],wes:[-.5,-.9,'S'],cora:[1.04,-.9,'S'],tobias:[4,-.9,'S'],nan:[5.54,-.9,'S'],tess:[-4.92,.87,'N'],nell:[4.86,.87,'N']};
const cut3Sup=o=>{const r={};for(const [id,at] of Object.entries(CUT3_SEAT))r[id]={at};return Object.assign(r,o);};
// (a redrawn person whose sheet has no sit yet stands behind their chair)
const cut3Stands=id=>{const q=cut3Person(id);return !!q&&!q.sit;};
const cut3SitAll=C=>{for(const a of Object.values(C.act)){const q=CUT3_SEAT[a.id];if(q&&a.x===q[0]&&a.z===q[1]&&!cut3Stands(a.id))cut3Pose(a,'sit');}};
// what's on the cloths: a plate for everyone who sits there, and down the middle what the town has cooked
const CUT3_DISH={plate(g,x,y,i){cut3P(g,x-6,y-1,12,4,'#2a1810');cut3P(g,x-5,y-1,10,3,'#e6ddcc');cut3P(g,x-3,y-2,3,2,['#a85a2c','#8a3c22','#c07a34'][i%3]);cut3P(g,x,y-2,3,2,['#6a8a34','#e0b048','#d8c898'][i%3]);cut3P(g,x-1,y,3,1,['#e0b048','#6a8a34','#8a3c22'][i%3]);},
  pie(g,x,y){cut3P(g,x-7,y-3,14,6,'#2a1810');cut3P(g,x-6,y-3,12,4,'#c88238');cut3P(g,x-5,y-4,10,1,'#2a1810');cut3P(g,x-5,y-3,10,1,'#e8b45c');cut3P(g,x-3,y-2,2,2,'#8a2a1c');cut3P(g,x+1,y-2,2,2,'#8a2a1c');cut3P(g,x-6,y+1,12,1,'#8a8a92');},
  loaf(g,x,y){cut3P(g,x-6,y-4,13,7,'#2a1810');cut3P(g,x-5,y-4,11,6,'#b87430');cut3P(g,x-4,y-4,9,2,'#e0a858');for(let i=0;i<3;i++)cut3P(g,x-3+i*3,y-4,1,3,'#8a4e1e');},
  roast(g,x,y){cut3P(g,x-9,y,18,3,'#2a1810');cut3P(g,x-8,y,16,2,'#c8c4bc');cut3P(g,x-6,y-6,12,7,'#2a1810');cut3P(g,x-5,y-6,10,6,'#a4501e');cut3P(g,x-4,y-6,6,2,'#d88a3c');cut3P(g,x+4,y-7,3,3,'#e8dcc8');cut3P(g,x-7,y-1,2,1,'#5a7a2c');cut3P(g,x+6,y-1,2,1,'#5a7a2c');},
  jug(g,x,y){cut3P(g,x-3,y-9,7,11,'#2a1810');cut3P(g,x-2,y-8,5,9,'#8a94a8');cut3P(g,x-2,y-8,2,8,'#c4ccd8');cut3P(g,x+4,y-7,2,5,'#2a1810');},
  apples(g,x,y){cut3P(g,x-6,y-2,12,5,'#2a1810');cut3P(g,x-5,y-1,10,3,'#8a5a2c');for(const [i,j,c] of [[-4,-3,'#c03424'],[-1,-4,'#d84a2c'],[2,-3,'#b02a20'],[-2,-2,'#e8a83c'],[1,-2,'#c03424']])cut3P(g,x+i,y+j,3,3,c);cut3P(g,x-3,y-3,1,1,'#f0a088');cut3P(g,x,y-4,1,1,'#f0a088');},
  candle(g,x,y,i,t){cut3P(g,x-3,y,7,2,'#2a1810');cut3P(g,x-2,y,5,1,'#c89a4a');cut3P(g,x-1,y-7,3,7,'#efe4c8');cut3P(g,x,y-9,1,2,'#2a1810');cut3P(g,x,y-10-(Math.floor(t*6+i)&1),1,3,'#ffd060');cut3P(g,x-1,y-9,3,2,'#ff9a30');cut3P(g,x,y-9,1,1,'#fff4c0');},
  mug(g,x,y){cut3P(g,x-2,y-4,6,6,'#2a1810');cut3P(g,x-1,y-3,4,4,'#a8703c');cut3P(g,x-1,y-3,4,1,'#f0e4c8');}};
const cut3Table=(z,far,near,mid)=>({key:'food',x:0,z,dz:.03,life:1e9,draw(g,X,Y,t,C){const at=(x,f,y,i)=>CUT3_DISH[f](g,Math.round(X+x*PPM),Y+y,i,t);far.forEach((x,i)=>{at(x,'plate',-23,i);at(x+.34,'mug',-22,i);});mid.forEach(([f,x],i)=>at(x,f,-19,i));near.forEach((x,i)=>at(x,'plate',-17,i+1));
    if(z>3){if(!C.headGone){at(-5.92,'plate',-20,0);at(-5.86,'loaf',-14,0);}at(-5.92,'mug',-24,0);if(C.saltSet)CUT3_SALT(g,Math.round(X-6.02*PPM)+12,Y-22);}},
  glow(C){for(const [f,x] of mid)if(f==='candle')cut3Glow(C,x,z,-27,30,[255,206,130],.5*cut3Flick(C.t+x));}});
// the square's own tables come laid and lit; what's ours on them is the place at the head: a linen cloth, a plate with a helping on it, a loaf, a mug, and the salt when it gets there
const cut3Rows=(g,x,y,L,P)=>L.forEach((r,j)=>{for(let i=0;i<r.length;i++)if(P[r[i]])cut3P(g,x+i,y+j,1,1,P[r[i]]);});
const CUT3_HEAD={P:{o:'#2a1810',w:'#f4f0e6',g:'#a9a6a8',d:'#77747c',b:'#a8582a',B:'#d68a44',m:'#7a3a1c',v:'#6a8a34',V:'#8fae4a',y:'#e8c46a',s:'#5c3a1e',a:'#b0743a',A:'#dca45c',f:'#f0e4c8',c:'#e6e2da',C:'#b9b4b4',r:'#a83a2c'},
  plate:['...gggggggg...','.ggwwoooowwgg.','gwwoBBBbowVwwg','gwoBBbbmovVvwg','gwwobbmoyyvwwd','dgwwoooyyywwgd','.dggwwwwwwggd.','...dddddddd...'],
  mug:['.oooo..','offffo.','oAaasoo','oAaaso.o','oAaasoo','osssso.','.oooo..'],
  loaf:['...ooooo....','..oBBBBBoo..','.oBcccccBbo.','oBcwwccccCbo','oBcwrcrcrCmo','obcccccccCmo','.oCcccccCmo.','..ooooooooo.']};
const cut3Head={key:'food',x:-4.5,z:3.61,dz:.03,life:1e9,draw(g,X,Y,t,C){const H=CUT3_HEAD;cut3P(g,X-54,Y-43,20,12,'#8a6428');cut3P(g,X-54,Y-44,20,12,'#d9cdb2');cut3P(g,X-54,Y-44,19,11,'#efe6d2');cut3P(g,X-53,Y-43,17,1,'#c0594a');cut3P(g,X-53,Y-35,17,1,'#c0594a');
    if(!C.headGone){cut3Rows(g,X-54,Y-43,H.plate,H.P);cut3Rows(g,X-56,Y-33,H.loaf,H.P);}cut3Rows(g,X-40,Y-42,H.mug,H.P);if(C.saltSet)CUT3_SALT(g,X-30,Y-32);}};
const cut3Flames={key:'flames',x:0,z:3.61,life:1e9,draw(){},glow(C){for(const z of [.39,3.61])for(const x of [-4.5,0,4.5])for(const d of [-.94,.65])cut3Glow(C,x+d,z,-58,34,[255,206,130],.45*cut3Flick(C.t+x+d));}};
const CUT3_SALT=(g,x,y)=>{cut3P(g,x-2,y-7,5,8,'#2a1810');cut3P(g,x-1,y-5,3,5,'#f4f0e6');cut3P(g,x-1,y-6,3,2,'#8a94a8');cut3P(g,x,y-6,1,1,'#dfe6ee');};
CUT3_H.salt={front(g,x,y){CUT3_SALT(g,x+7,y-17);}};
CUT3_H.fork={front(g,x,y,C,a){const h=cut3Hand(a),X=x+h[0]-1,Y=y+h[1]-(a.grip?3:0);cut3P(g,X,Y-8,1,9,'#d8dce4');cut3P(g,X-1,Y-11,1,3,'#d8dce4');cut3P(g,X+1,Y-11,1,3,'#d8dce4');cut3P(g,X-1,Y-8,3,1,'#9aa2b0');cut3P(g,X-1,Y-2,3,3,'#e8b48c');}};
// a mug held up: the hand and the sleeve are the wearer's own, [skin, sleeve]
const CUT3_ARM={mae:['#e6aa86','#e6aa86'],pip:['#e2a884','#3f7c3c'],hollis:['#d89a74','#8c8a84'],agnes:['#e6b496','#5f9a88'],silas:['#c08a64','#56565e'],june:['#e2a884','#31486c'],ezra:['#d89a74','#743024'],dunn:['#d89a74','#8a6a44'],bram:['#d89a74','#b8402a'],gideon:['#7c4a30','#7c4a30'],otto:['#d89a74','#c8983a'],orla:['#c88a68','#7c4434'],
  maud:['#b0744e','#5c3c2e'],della:['#a06a4a','#7a5c7c'],wes:['#e2a884','#d8ccb0'],cora:['#e2a884','#6c2840'],tobias:['#e2a884','#cc8630'],nan:['#a06c50','#7c8894'],tess:['#e2a884','#2f6c42'],nell:['#d89a74','#356c34'],hale:['#e2b496','#2a2a34']};
CUT3_H.toast={front(g,x,y,C,a){const s=a.dir==='W'?-1:1,sd=a.dir==='N'||a.dir==='S',Y=y-(a.pose==='sit'?18:24)+(a.kid?3:0),[k,c]=CUT3_ARM[a.id]||['#d89a74','#5a4636'],o='#2a1810',X=x+s*15,r=(u,v,w,h,q)=>cut3P(g,s>0?u:2*x-u-w+1,v,w,h,q);
  const x0=x+(sd?6:3),x1=x+15;r(x0,Y-3,x1-x0-3,6,o);r(x0+3,Y-5,x1-x0-1,7,o);r(x1-4,Y-11,7,11,o);r(x0,Y-2,x1-x0-3,4,c);r(x0+3,Y-4,x1-x0-2,5,c);r(x1-3,Y-10,5,9,c);r(x1-3,Y-13,5,4,o);r(x1-2,Y-13,4,4,k);
  r(x1-5,Y-22,9,10,o);r(x1-4,Y-21,7,8,'#a8703c');r(x1-4,Y-21,7,2,'#f4ead2');r(x1-4,Y-19,2,6,'#d09a5c');r(x1+4,Y-19,3,6,o);r(x1+4,Y-18,2,4,'#a8703c');r(x1-3,Y-14,5,2,k);}};
// a fiddle under the chin, and the bow going over it for as long as the tune does
CUT3_H.fiddle={front(g,x,y,C,a){if(a.dir==='N')return;const on=C.mus==='supper',u=on?Math.round(Math.sin(C.t*9)*4):3,X=x-3,Y=y-22;cut3P(g,X+4,Y-2,9,3,'#2a120a');cut3P(g,X-4,Y-3,9,7,'#2a120a');cut3P(g,X-3,Y-2,7,5,'#a4481c');cut3P(g,X-2,Y-2,3,2,'#d07a34');cut3P(g,X+5,Y-1,7,1,'#6a4a30');for(let i=0;i<13;i++)cut3P(g,X-6+i+(on?0:4),Y+5-i+u+(on?0:6),1,1,'#efe4c8');}};
// the empty chair, pushed in close
const cut3Sq3=()=>typeof PLACE_MARKS!=='undefined'&&!!(PLACE_MARKS.square&&PLACE_MARKS.square.plan);
const cut3Chair={key:'chair',x:-6.6,z:3.2,life:1e9,draw(g,X,Y){cut3P(g,X-9,Y-3,20,4,'rgba(8,6,12,.3)');drawSpr('in_chairE',X,Y,null,null,0,{ctx:g});}};
// one thing going from hand to hand: L is the hands, [x, z, seconds to the next]
const cut3Pass=L=>({key:'salt',x:L[0][0],z:3.62,dz:.05,life:1e9,draw(g,X,Y){let T=this.t,i=0;while(i<L.length-1&&T>L[i][2]){T-=L[i][2];i++;}const a=L[i],b=L[Math.min(L.length-1,i+1)],hold=.36,u=i<L.length-1?cut3E.io(cut3Cl((T/a[2]-hold)/(1-hold),0,1)):0,h=cut3Sq3()?46:24;
    CUT3_SALT(g,Math.round(X+(a[0]+(b[0]-a[0])*u-L[0][0])*PPM),Math.round(Y-h+a[1]+(b[1]-a[1])*u-Math.sin(u*Math.PI)*5));}});
const CUT3_FEAST=[cut3Table(.4,[-5.2,-3.8,-.9,.8,3.6,4.9],[-4.4,4.2],[['pie',-4.9],['jug',-3.35],['candle',-5.75],['roast',0],['candle',1.35],['loaf',-1.3],['apples',3.2],['candle',4.35],['pie',5.55]]),
  cut3Table(3.6,[-5.6,-4.5,-3.4,-1.15,0,1.15,3.4,4.5,5.6],[-4.9,-3.6,3.8,5.2],[['jug',-5.1],['candle',-4],['roast',-3.95],['pie',-.62],['candle',.52],['apples',-1.5],['loaf',.95],['pie',3.95],['candle',5.05],['jug',3.05]])];
// the square made ready: its tables held lit for as long as the scene lasts, the strings of lamps on our side out of the picture (they'd hang across it), and the head's place laid
const cut3Strs=(C,L)=>{for(const o of OBJ)if(o.v3string)o.hide=L.includes(o.v3string);};
const cut3Bow={key:'bow',x:0,z:0,life:1e9,tick(q,dt,C){const a=C.act.abel,p=C.mus==='supper'?'play':'fiddle';if(a&&(!a.pose||a.pose.n!==p))cut3Pose(a,p);}};   // Abel plays while the tune does, and holds the fiddle still when it stops
const cut3Lay=C=>{C.fx.push(Object.assign({t:0},cut3Bow));const P=cut3Sq3();for(const f of P?[cut3Head,cut3Flames,cut3Chair]:[...CUT3_FEAST,cut3Chair])C.fx.push(Object.assign({t:0},f));if(!P)return;
  if(typeof val3Tables==='function'){val3Tables('lit');(C.save.undo=C.save.undo||[]).push(()=>val3Tables());}for(const o of OBJ)if(o.v3string&&!o.hide)C.save.out.push(o);cut3Strs(C,[3,4,5]);};
// the seating board, close: everyone's name, and HOLLOW ACRE over a smear where another name was. A hand writes yours on the smear
const cut3Chalk=(str,size,col,seed,al)=>{const c=cut3Mk(1,1);c.g.font=size+"px 'Hollow Pixel',monospace";const w=Math.ceil(c.g.measureText(str).width)+8;c.width=w;c.height=Math.round(size*1.5);const g=c.getContext('2d');g.font=size+"px 'Hollow Pixel',monospace";g.fillStyle=col;g.textBaseline='alphabetic';g.fillText(str,3,Math.round(size*1.1));
  const id=g.getImageData(0,0,c.width,c.height),D=id.data;for(let y=0;y<c.height;y++)for(let x=0;x<w;x++){const o=(y*w+x)*4+3;if(!D[o])continue;const n=cut3Vn((x+seed)/3.1,(y+seed)/2.3)*.7+cut3Hn(x+seed,y)*.3;D[o]=n<.3?40:255*(al||1)*(.62+.38*n);}g.putImageData(id,0,0);return c;};
CUT3_SK.pastor=cut3Rmp('#2a1614','#54302a','#8a5a4a','#b88670','#d8ac92','#ecccb4','#faE8d6');CUT3_SHT.pastor=cut3Rmp('#1e1c24','#4a4a58','#7a7e8c','#a8acb4','#d4d2cc','#f4eee0');CUT3_WL.pastor=cut3Rmp('#08070c','#121118','#1c1a24','#282632','#363442','#484656');
CUT3.wides.supper_board={w:760,h:560,anchor:[380,280],rest:{x:380,y:282,z:1},vig:.62,make(){const W=760,H=560,R=cut3Ras(W,H),S=cut3Rmp('#141a1a','#1c2424','#253030','#303c3a','#3c4a46','#4c5a54'),F=cut3Rmp('#2a130c','#4a2412','#743e1e','#98582a','#ba7a3c');
    for(let y=0;y<H;y++)for(let x=0;x<W;x++){const e=Math.min(x-34,W-34-x,y-96,H-70-y);if(e<0){R.set(x,y,R.q(F,cut3Cl(.62+(cut3Vn(x/(y<96||y>H-70?40:3),y/(y<96||y>H-70?3:40))-.5)*.5+(e>-3?-.3:e<-26?-.35:0),0,.99),x,y,.6));continue;}
      const sm=Math.exp(-(((x-380)/118)**4)-(((y-303)/25)**4)),wipe=(cut3Vn(x/46+y/160,y/7)-.5)*.34;R.set(x,y,R.q(S,cut3Cl(.3+wipe+(cut3Fbm(x/70,y/60,3)-.5)*.5+sm*(.34+(cut3Vn(x/30,y/3)-.5)*.3)+(e<6?-.2:0),0,.99),x,y,.9));}
    const c=R.done(),g=c.getContext('2d'),T=(s,z,x,y,col,al,mid)=>{const q=cut3Chalk(s,z,col,x*3+y,al);g.drawImage(q,Math.round(mid?x-q.width/2:x),Math.round(y-z*1.1));};
    T('THE HARVEST SUPPER',24,380,152,'#f2ead8',.95,1);for(let x=250;x<510;x++)if(cut3Hn(x,3)>.2)cut3P(g,x,164+Math.round(Math.sin(x*.05)),1,2,'rgba(240,232,214,.7)');
    const col=(x,L)=>L.forEach(([h,...n],i)=>{const y=206+i*86;T(h,16,x,y,'#e8c070',.8);n.forEach((q,j)=>T(q,16,x+8,y+22+j*20,'#e8e0d0',.78));});col(98,[['COYLE’S','Caitlyn','Everett'],['THE GARAGE','Hollis','Gideon'],['THE FEED','Dunn','Wes']]);col(556,[['THE LANE','Agnes','Orla'],['THE BAKERY','Ida','Tobias'],['THE DOCK','Otto','Nan']]);
    T('HOLLOW ACRE',32,380,248,'#e8c070',.95,1);g.save();g.filter='blur(1.2px)';const q=cut3Chalk('ELIAS',32,'#cfd4cc',77,.30);g.drawImage(q,0,0,q.width,q.height,380-q.width*.56,303-35,q.width*1.12,q.height);g.restore();
    const hd=cut3Ras(340,240);cut3Limbs(hd,CUT3_PINCH,'pastor',82,84,.2,1.05,-.6,-.7);const hand=hd.done();
    return [{c,p:1},{p:1,draw(g,t,C,w){const o=w.w||{},T=o.t0===undefined?o.at||0:C.t-o.t0;if(!o.name||o.for!==cut3Name()){o.for=cut3Name();o.name=cut3Chalk(o.for,o.for.length>11?24:32,'#fbf4e4',5,1);}const n=o.name,x0=Math.round(380-n.width/2),W0=.75,D=.5+o.for.length*.16,u=cut3Cl((T-W0)/D,0,1),X=x0+2+(n.width-6)*u;
      g.imageSmoothingEnabled=false;if(u>0)g.drawImage(n,0,0,Math.max(1,Math.ceil(n.width*u)),n.height,x0,268,Math.max(1,Math.ceil(n.width*u)),n.height);
      let hx=X,hy=292+(u>0&&u<1?Math.sin(T*24)*9:0);if(T<W0){const k=1-cut3E.out(cut3Cl(T/W0,0,1));hx=x0+2+k*330;hy=292+k*150;}else if(u>=1){const k=cut3E.io(cut3Cl((T-W0-D-.35)/.9,0,1));hx=X+k*380;hy=292+k*170;}
      if(T>0&&hx<880){g.globalAlpha=.3;g.drawImage(cut3Shade(hand),Math.round(hx-82+12),Math.round(hy-84+12));g.globalAlpha=1;cut3P(g,Math.round(hx-1),Math.round(hy-1),5,4,'#fbf4e4');cut3P(g,Math.round(hx+1),Math.round(hy-4),6,5,'#e8e0d0');g.drawImage(hand,Math.round(hx-82),Math.round(hy-84));
        if(u>0&&u<1&&T%.08<.05)for(let i=0;i<3;i++)cut3P(g,Math.round(hx-4+cut3Hn(T*60,i)*10),Math.round(hy+8+cut3Hn(i,T*60)*16),1,1,'rgba(251,244,228,.8)');}}}];}};
const CUT3_STR=[['f_lanterns',143,40.8],['f_lanterns',143,47.6],['f_lanterns',157,47.6]];   // the strings of lamps that would hang in front of the board, the chair and the pastor
CUT3.scenes['ch2_11_supper']={real:1,place:'square',mark:'view',hour:17,out:CUT3_STR,mus:'supper',fadeIn:1.4,cast:cut3Sup({you:{at:[-2.25,6.4,'N']},hale:{at:[-5.1,-3.3,'N']},ida:{at:[2.35,1.6,'W'],hold:CUT3_H.plate},abel:{at:[1.74,-2.3,'S'],hold:CUT3_H.fiddle}}),beats:[
  {run(C){cut3Lay(C);cut3SitAll(C);},pre:['supper_board'],cam:{x:0,z:-2.4,k:1,t:0},wait:.5},{cam:{x:0,z:1.2,k:1,t:4.4,e:'io'},wait:2.4},
  {walk:{you:[[-2.25,1.62],[-.1,1.62],[0,2.32]]},sp:2.3,face:{you:'S'},wait:1.2},{dir:{mae:'E'},sfx:'foot',emo:{mae:'heart'},wait:'walk'},
  {pose:{you:'sit'},cam:{x:0,z:1.75,k:2,t:1.6,e:'io'},wait:1.1},
  {say:['mae','“Here. I saved you this one. It’s between me and trouble.”','happy']},{dir:{you:'E',pip:'W'},wait:.2},{say:['pip','“I’m trouble.”']},
  {flash:'#000',ft:.12,card:'supper_board',run(C){C.wide.w={t0:C.t};cut3PanTo(C,{x:380,y:276,z:1.12,t:6,e:'lin'});},wait:.8},{sfx:'chalk',wait:.7},{sfx:'chalk',wait:.7},{sfx:'chalk',wait:1.6},
  {flash:'#000',ft:.1,card:'',dir:{you:'W',pip:'S',mae:'W'},hold:{mae:CUT3_H.fork},cam:{x:-1.2,z:1.5,k:3,t:0},wait:.5},{dir:{mae:'S'},run(C){C.act.mae.grip=1;},emo:{mae:'!'},sfx:'clink',wait:1.1},
  {flash:'#000',ft:.1,dir:{hale:'S'},run(C){cut3Strs(C,[1,3,4,5]);},cam:{x:-4.1,z:-3.2,k:1.5,t:0},wait:.5},{say:['hale','“There. Now we’re all down.”','happy']},
  {flash:'#000',ft:.1,run(C){cut3Strs(C,[3,4,5]);const h=C.act.hale;h.x=-2.3;h.z=.5;h.dir='S';},hold:{mae:null},walk:{hale:[[-2.25,1.66]]},sp:1.3,face:{hale:'E'},cam:{x:-1,z:1.65,k:2,t:0},wait:'walk'},
  {ask:[['“Thank you for the place.”',[{say:['hale','“It was always going to be your place.”','happy']}]],['“You could just have said it.”',[{say:['hale','“I find it’s better written.”']}]]]},
  {flash:'#000',ft:.1,run(C){const h=C.act.hale;h.x=6.95;h.z=3.1;h.dir='W';},dir:{you:'E',pip:'E'},cam:{x:1,z:1.7,k:2,t:0},walk:{ida:[[.62,1.6]]},sp:1.7,face:{ida:'W'},wait:'walk'},
  {say:['ida','“Eat, dear! There’s a great deal of it, and it won’t stay hot.”','happy']},
  // plate to plate, down the table to its head
  {flash:'#000',ft:.1,run:cut3SitAll,dir:{agnes:'W',hollis:'E'},emo:{pip:'note'},cam:{x:1.6,z:2.3,k:2,t:0},wait:.2},{cam:{x:-5.9,z:2.4,k:3,t:5.6,e:'io'},wait:1.3},{emo:{silas:'note',agnes:'heart'},wait:1.7},{mus:'',mt:2.2,wait:2.4},{wait:1.2},
  // the salt, hand to hand
  {flash:'#000',ft:.1,mus:'supper',dir:{agnes:'S',hollis:'S',you:'E',pip:'E',ida:'E'},cam:{x:2.6,z:1.95,k:1.5,t:0,xp:3,kp:1},run(C){for(const id of ['dunn','ezra','june'])C.act[id].dir='E';C.fx.push(Object.assign({t:0},cut3Pass([[6.5,6,.9],[5.7,0,.7],[4.56,0,.7],[3.4,0,1],[1.28,0,.8],[.22,0,1]])));},wait:1.6},
  {dir:{dunn:'W'},wait:.7},{dir:{ezra:'W',dunn:'S'},wait:.7},{dir:{june:'W',ezra:'S'},cam:{x:.6,z:1.75,k:2,t:1.8,e:'io'},wait:1},{dir:{pip:'W',june:'S'},wait:.9},
  {run(C){C.fx=C.fx.filter(f=>f.key!=='salt');},hold:{you:CUT3_H.salt},dir:{you:'S',pip:'S'},sfx:'clink',wait:1.4}]};
// the toast, from where you sit: the whole town, smiling at you, and nobody blinks
CUT3.wides.supper_faces={w:760,h:520,anchor:[380,260],rest:{x:380,y:262,z:1.02},vig:.6,make(){const R=cut3Ras(760,520),S=cut3Rmp('#1a0e0c','#2e1a14','#46281a','#643a20','#8a5428');for(let y=0;y<520;y++)for(let x=0;x<760;x++)R.set(x,y,R.q(S,cut3Cl(.62-Math.hypot((x-380)/560,(y-250)/420)*.6+(cut3Vn(x/60,y/60)-.5)*.2,0,.99),x,y,.8));
    const rows=[[['otto','nan','bram','orla','ezra'],112,.62],[['wes','della','june','maud','nell','dunn'],196,.8],[['ida','agnes','hale','mae','hollis','silas'],296,1]];
    return [{c:R.done(),p:1},{p:1,draw(g,t){const im=PORTHD.ready&&PORTHD.imgs.day;if(!im)return;const e=Math.max(0,PORTRAITS_HD.expr.indexOf('happy'));g.imageSmoothingEnabled=false;
      rows.forEach(([L,y,l],k)=>{for(let i=0;i<9;i++){const x=Math.round(380+(i%5-2+(i>4?0:0))*24+((i*97)%7-3)*70),b=(t*1.1+i*.13)%1;cut3P(g,x-24,y-50+((i*31)%44),3,3,'rgba(255,190,96,.16)');}
        L.forEach((id,i)=>{const r=PORTHD.row[id];if(r===undefined)return;const x=Math.round(380+(i-(L.length-1)/2)*(104+k*5)-64),c=cut3Face1(im,e,r,l);g.drawImage(c,x,y);});});}},{p:1.06,draw(g,t){cut3P(g,-40,414,840,3,'#2a1810');cut3P(g,-40,417,840,130,'#8a7a5c');cut3P(g,-40,417,840,24,'#c4b48c');cut3P(g,-40,441,840,2,'#5c4c38');for(let i=0;i<30;i++)cut3P(g,-30+i*28+((i*7)%9),443,3,110,i&1?'#75664a':'#9c8c68');
      g.save();g.scale(3,3);for(const [f,x,y] of [['mug',62,143],['plate',84,146],['candle',106,145],['jug',122,145],['pie',142,145],['mug',160,143],['candle',182,145],['loaf',200,146],['plate',34,146],['apples',14,145],['plate',226,146],['mug',242,143]])CUT3_DISH[f](g,x,y,1,t);g.restore();}}];}};
const CUT3_F1=new Map(),cut3Face1=(im,e,r,l)=>{const k=e+'|'+r+'|'+l+'|'+(im.src||'').length;let c=CUT3_F1.get(k);if(c)return c;c=cut3Mk(128,128);c.g.drawImage(im,e*128,r*128,128,128,0,0,128,128);if(l<1){c.g.globalCompositeOperation='source-atop';c.g.fillStyle=`rgba(26,12,10,${(1-l)*.9})`;c.g.fillRect(0,0,128,128);}CUT3_F1.set(k,c);return c;};
// up: there isn't a cloud
CUT3.wides.supper_sky={w:760,h:820,anchor:[380,600],rest:{x:380,y:640,z:1},vig:.4,make(){const W=760,H=820,R=cut3Ras(W,H),S=cut3Rmp('#3e5c8c','#4e6c9a','#6280a8','#7c94b2','#98a6b6','#b4b4b0','#cfbea0','#e4c48c','#f0c678','#f4c068');for(let y=0;y<H;y++)for(let x=0;x<W;x++)R.set(x,y,R.q(S,cut3Cl((y-60)/640,0,.99),x,y,1));
    const T=[cut3Rmp('#6a4a3a','#7e5a42','#96704e'),cut3Rmp('#2e1a18','#44261c','#643a22','#8a5428')],top=(x,s,h,b)=>b-Math.abs(cut3Vn(x/s,h)-.2)*h-cut3Vn(x/9,h+3)*9;
    for(let x=0;x<W;x++){const a=top(x,64,60,742);for(let y=Math.round(a);y<H;y++)R.set(x,y,R.q(T[0],cut3Cl(.7-(y-a)/90+(cut3Hn(x>>1,y>>1)-.5)*.5,0,.99),x,y));}
    for(const [x0,w,h,rf] of [[40,150,60,46],[250,120,50,38],[470,170,66,52],[676,110,54,40]]){for(let y=0;y<rf;y++)for(let x=-Math.round((w/2+10)*(y/rf));x<=(w/2+10)*(y/rf);x++)R.set(x0+w/2+x,800-h-rf+y,R.q(T[1],cut3Cl(.5+(y%5===0?-.3:.05)-x/w*.4,0,.99),x0+x,y));for(let y=0;y<h+30;y++)for(let x=0;x<w;x++)R.set(x0+x,800-h+y,R.q(T[1],cut3Cl(.34+(y%7===0?-.2:0)-x/w*.2,0,.99),x,y));}
    return [{p:.6,c:R.done()}];}};
const cut3Go=(C,x,z,k)=>{Object.assign(C.cam,{x,z,k});C.shot=null;if(C.real&&typeof val3Near==='function'&&VAL3.built){cam.x=camT.x=C.o.x+x;cam.z=camT.z=C.o.z+z;val3Near(true);}};
// a lamp comes on in each window of the two houses the children go in at: the building's own lit picture, window by window, [x, y, w, h in the picture, seconds]
const cut3Panes=(n,x,z,W)=>({key:'panes',x,z,dz:.01,life:1e9,draw(g,X,Y){const m=SPR[n];if(!m)return;for(const [a,b,w,h,t0] of W){const u=cut3Cl((this.t-t0)*4,0,1);for(const [s,al] of u<1?[[n,1],[n+'_lit',u]]:[[n+'_lit',1]]){if(!al||!SPR[s])continue;g.save();g.beginPath();g.rect(Math.round(X)-m.ax+a,Math.round(Y)-m.ay+b,w,h);g.clip();g.globalAlpha=al;drawSpr(s,X,Y,null,null,0,{ctx:g});g.restore();}}},
  glow(C){const m=SPR[n];if(m)for(const [a,b,w,h,t0] of W)if(this.t>t0)cut3Glow(C,x+(a+w/2-m.ax)/PPM,z,b+h/2-m.ay,w*.9,[255,196,112],.6*cut3Cl((this.t-t0)*4,0,1));}});
const cut3Chat=C=>{for(const [id,d] of Object.entries({maud:'E',della:'W',wes:'E',cora:'W',tobias:'E',nan:'W',bram:'E',gideon:'W',otto:'E',orla:'W',hollis:'E',agnes:'W',june:'E',ezra:'W'}))if(C.act[id])C.act[id].dir=d;};
CUT3_MUS.held={b:10,own:1,p(i,v){v(67,6.4,'fiddle',.011);v(55,6.4,'pad',.02);}};
CUT3.scenes['ch2_11_supper/2']={real:1,place:'square',mark:'view',hour:17.05,out:CUT3_STR,mus:'supper',fadeIn:.7,cast:cut3Sup({you:{at:[0,2.32,'S']},hale:{at:[6.95,3.1,'W']},ida:{at:[2.35,1.6,'W']},abel:{at:[1.74,-2.3,'S'],hold:CUT3_H.fiddle}}),beats:[
  {run(C){cut3Lay(C);cut3SitAll(C);cut3Pose(C.act.you,'sit');cut3Chat(C);C.act.hollis.dir=C.act.agnes.dir='S';C.fx.push(Object.assign({t:0},cut3Pass([[-.22,0,.5],[-1.2,0,1],[-3.46,0,.7],[-4.6,0,.7],[-5.56,0,.7],[-5.44,14,1]])));},pre:['supper_faces','supper_sky'],cam:{x:-1.6,z:2.1,k:2,t:0},wait:.5},
  {cam:{x:-5.6,z:2.35,k:2,t:2.8,e:'io'},dir:{mae:'W'},wait:1},{dir:{silas:'W',mae:'S'},wait:.7},{dir:{agnes:'W',silas:'S'},wait:.7},{dir:{hollis:'W',agnes:'S'},wait:1.1},{run(C){C.saltSet=1;C.fx=C.fx.filter(f=>f.key!=='salt');},dir:{hollis:'E',agnes:'W'},sfx:'clink',wait:1.3},
  {flash:'#000',ft:.1,dir:{pip:'S',you:'E'},cam:{x:.2,z:1.75,k:2,t:0},wait:.5},{say:['pip','“Nobody’s in that chair. They still pass it the salt.”','think']},
  {flash:'#000',ft:.1,run(C){C.hr={a:S.hour,b:17.35,t:0,T:26};},cam:{x:4.6,z:1.6,k:1.5,t:0},sfx:'creak',walk:{hale:[6.7,2.9]},sp:1.2,face:{hale:'W'},wait:.8},{run(C){for(const a of Object.values(C.act))if(!['you','ida','abel'].includes(a.id)){a.hold=CUT3_H.toast;a.dir=a.z<2.6&&a.z>2&&a.x<6?'E':a.dir;}C.act.pip.kid=1;C.act.tobias.kid=1;},dir:{you:'E'},sfx:[['creak'],'clink'],wait:.7},
  {say:['hale','“To a good harvest.”','happy']},{say:['all','“A good harvest.”']},{say:['hale','“And to the Keeper.”','happy']},
  // the tune stops in the middle of a bar, and every face at every table is turned to you
  {mus:'',mt:.05,run(C){cut3AllTo(C,'you',['you']);for(const a of Object.values(C.act)){a.emo=null;if(CUT3_SEAT[a.id]&&!cut3Stands(a.id))cut3Pose(a,'sit');}},sfx:'heads',cam:{x:0,z:1,k:1,t:0},wait:1.4},{cam:{x:0,z:1.4,k:1.5,t:3,e:'lin'},wait:1.5},
  {flash:'#000',ft:.05,card:'supper_faces',run(C){cut3PanTo(C,{x:380,y:266,z:1.08,t:7,e:'lin'});},wait:1.1},{run(C){if(!cut3Tall())cut3PanTo(C,{x:380,y:345,z:1.12,t:1.1,e:'io'});},wait:1.1},{say:['all','“The Keeper.”']},{wait:.9},
  {flash:'#000',ft:.05,card:'',dir:{you:'S'},cam:{x:.2,z:1.75,k:2,t:0},wait:.4},
  {ask:[['“I’m only here till the road opens.”',[{say:['hale','“Of course you are.”','happy']}]],['“I grow turnips.”',[{say:['hollis','“So did he.”']}]]]},
  {flash:'#000',ft:.1,mus:'supper',run(C){for(const a of Object.values(C.act))if(a.hold===CUT3_H.toast)a.hold=null;cut3Chat(C);const d=C.act.dunn;d.x=-5.06;d.z=-3.34;d.dir='N';cut3Pose(d,'push');cut3Strs(C,[1,3,4,5]);},cam:{x:-3.6,z:-3.2,k:1.5,t:0},wait:1.5},{pose:{dunn:null},dir:{dunn:'S'},wait:.3},
  {say:['dunn','“I’ll just get these down, before the rain.”']},
  {flash:'#000',ft:.1,card:'supper_sky',run(C){cut3PanTo(C,{x:380,y:240,z:1,t:3.4,e:'io'});},wait:4},
  {flash:'#000',ft:.1,card:'',run(C){const p=(id,x,z,d)=>{const a=C.act[id];a.x=x;a.z=z;a.dir=d;a.pose=null;};p('cora',-2.2,5.7,'E');p('tobias',-.9,5.9,'W');p('pip',.1,5.5,'W');p('wes',-3.4,5.4,'E');p('mae',1.35,5.8,'W');p('you',2.6,5.6,'W');p('dunn',5.54,2.32,'S');cut3Pose(C.act.dunn,'sit');for(const id of ['bram','gideon','otto','orla'])delete C.act[id];},hold:{mae:CUT3_H.plate},cam:{x:-.4,z:4.9,k:2,t:0,kp:1.5},wait:.7},
  {say:['cora','“Coats, children. I make it nineteen. I’ll make it nineteen at the door.”','happy']},{dir:{tobias:'E'},wait:.3},{say:['tobias','“But there’s pie.”','sad']},
  {say:['mae','“The pie’s going with you. Look. It’s got its own box.”','happy']},{hold:{mae:null,tobias:CUT3_H.plate},sfx:'cloth',dir:{pip:'E'},wait:.6},{say:['pip','“It’s eight stones. Don’t lose count.”','think']},
  // two by two up Main Street, and in, while it is still light
  {flash:'#000',ft:.15,run(C){C.kids=1;const p=(id,x,z,s,b)=>{const a=C.act[id]||cut3Actor(C,id,{at:[x,z,'W'],s,skin:b});a.x=x;a.z=z;a.dir='W';a.pose=null;};p('cora',-27.5,-18.4);p('tobias',-26.2,-18.9);p('pip',-26,-18.05);p('k3',-24.8,-18.9,'finn');p('k4',-24.6,-18.05,'tobias','black');p('k5',-20.3,-18.9,'pip','black');p('k6',-20.1,-18.05,'finn','black');p('wes',-18.8,-18.4);cut3Go(C,-30.6,-22.4,1);S.hour=16.9;
      for(const f of [cut3Panes('v3_post',-22,-21.4,[[34,130,44,40,2.5],[174,130,28,34,3.1]]),cut3Panes('v3_store',-34,-22.4,[[34,146,72,64,5.2],[107,146,75,46,5.2],[183,146,72,64,5.7],[114,70,24,28,6.7]])])C.fx.push(Object.assign({t:0},f));},cam:{x:-30.6,z:-22.4,k:1,t:0,xp:-32,zp:-22},mus:'',mt:2.5,wait:.05},
  {walk:{cora:[[-32.6,-18.4]],tobias:[[-33.6,-18.9],[-34,-21.3],[-34,-22.2]],pip:[[-34.3,-18.05],[-34.1,-21.3],[-34.1,-22.2]],k3:[[-33.8,-18.9],[-34,-21.3],[-34,-22.2]],k4:[[-34.4,-18.05],[-34.1,-21.3],[-34.1,-22.2]],k5:[[-21.9,-18.9],[-22,-21.2]],k6:[[-21.8,-18.05],[-22,-21.2]],wes:[[-23.4,-18.4]]},sp:2.5,face:{cora:'N',wes:'N'},wait:2.05},
  {gone:['k5','k6'],sfx:'latch',wait:2.35},{gone:['tobias'],sfx:'latch',wait:.6},{gone:['pip','k3'],wait:.65},{gone:['k4'],sfx:'latch',wait:.5},{sfx:'latch',wait:.4},{sfx:'latch',wait:1.2},
  // and the plate from the empty place
  {flash:'#000',ft:.15,mus:'held',run(C){S.hour=17.75;for(const id of ['cora','wes'])delete C.act[id];const a=C.act.ida;a.x=-6.72;a.z=3.62;a.dir='E';a.pose=null;cut3Strs(C,[3,4,5]);cut3Go(C,-6.2,2.5,2);for(const [id,d] of [['hollis','E'],['agnes','E'],['silas','E']])if(C.act[id])C.act[id].dir=d;},cam:{x:-6.2,z:2.5,k:2,t:0},wait:1.2},
  {run(C){C.headGone=1;},hold:{ida:CUT3_H.plate},sfx:'clink',wait:.9},{walk:{ida:[[-8.2,5.2],[-15,5.4]]},sp:1.35,cam:{x:-8.4,z:2.9,k:1,t:5,e:'io'},wait:4.2},
  {flash:'#000',ft:.15,light:'dusk',run(C){const p=(id,x,z,d)=>{const a=C.act[id];a.x=x;a.z=z;a.dir=d;a.pose=null;};p('mae',.95,5.5,'W');p('you',-.2,5.55,'E');},hold:{mae:CUT3_H.lantern},cam:{x:.35,z:4.7,k:3,t:0,kp:2},wait:1},{hold:{mae:null,you:CUT3_H.lantern},sfx:'latch',wait:1},{pose:{mae:'give'},wait:.7},{pose:{mae:null},wait:.2},
  {say:['mae','“It’s just a walk.”','sad']},{wait:1}]};

// ---------------------------------------------------------------- Walking the Bounds. [0,0] is the valley's own middle, so every number here is a place on the farm.
// First the town at the fence, then (your lamp to the eight stones is in play) one lantern left there, and his
CUT3.wides.bounds={w:760,h:560,anchor:[380,420],rest:{x:380,y:326,z:1},tall:{x:210,y:310,z:1},vig:.5,make(){const L=cut3PovMake('dusk'),H=CUT3_HOUR.dusk,F=cut3Ras(900,560),who=['ezra','otto','ida','bram','gideon','silas','hale','mae','agnes','hollis','june','dunn','nell','orla','maud'];
    // the low fence, the lane's near side, and the town along it with its back to us
    for(let i=-1;i<31;i++){const x=i*30+Math.round(cut3Hn(i,41)*4);for(let j=0;j<27;j++)for(let k=0;k<4;k++)F.set(x+k,421+j,k===0&&j>1?cut3Mix(cut3Hx(H.rim),H.tree[1],.55):H.tree[j<2?2:0]);}
    for(const y0 of [426,436])for(let x=0;x<900;x++){const y=y0+Math.round(Math.sin(x*.05+y0)*.8);F.set(x,y,cut3Mix(cut3Hx(H.rim),H.tree[1],.62));F.set(x,y+1,H.tree[1]);F.set(x,y+2,H.tree[0]);}
    return [L[0],L[1],L[2],L[3],{p:1,draw(g,t){const X=396,Y=352;cut3Put(g,cut3Tint('scarecrow','idle','S',0,'#241c30',H.rim),X,Y);for(const [x,y,d] of [[-31,-93,1],[25,-93,-1],[-1,-149,1],[-74,3,1],[78,2,-1]])cut3Crow(g,X+x,Y+y,Math.sin(t*.9+x)>.93?'look':'perch',d);}},L[5],{c:F.done(),p:1.06,x:-70},
      {p:1.06,draw(g,t){who.forEach((id,i)=>{const x=380+(i-7)*41,y=460+(i&1)*7,q=cut3Person(id),b=cut3Tint(q?q.use:id,'idle','N',0,'#3a2c40',H.rim),f=cut3Flick(t+i*1.7);cut3P(g,x-10,y-2,20,4,'rgba(8,5,14,.5)');cut3Put(g,b,x,y);
          const lx=x+15,ly=y-17;cut3P(g,lx-2,ly-7,1,4,'#0c0810');cut3P(g,lx+2,ly-7,1,4,'#0c0810');cut3P(g,lx-3,ly-4,7,2,'#1a1210');cut3P(g,lx-3,ly-2,7,7,'#1a1210');cut3P(g,lx-2,ly-2,5,6,'#ffb84a');cut3P(g,lx-1,ly-1,3,4,'#ffeeb0');cut3P(g,lx-3,ly+4,7,2,'#1a1210');
          g.save();g.globalCompositeOperation='lighter';for(const [r,a] of [[46,.2*f],[15,.34*f]]){const G=g.createRadialGradient(lx,ly,0,lx,ly,r);G.addColorStop(0,`rgba(255,176,84,${a})`);G.addColorStop(.5,`rgba(255,140,60,${a*.4})`);G.addColorStop(1,'rgba(255,120,40,0)');g.fillStyle=G;g.fillRect(lx-r,ly-r,r*2,r*2);}g.restore();});}}];}};
// Agnes's hands, close: her own lantern, and his, dark, with the lid knocked in. She lights it from hers. w.w.t0: she begins
CUT3_SK.agW=CUT3_SK.warm;CUT3_SK.agC=CUT3_SK.cool;CUT3_SHT.agW=CUT3_SHT.warm;CUT3_SHT.agC=CUT3_SHT.cool;CUT3_WL.agW=cut3Rmp('#1c0e1e','#3a2040','#5a3860','#7e5486','#a87cac','#cca4cc');CUT3_WL.agC=cut3Rmp('#07060e','#0d0c1a','#151428','#1e1e38','#2a2c4a','#38405c');
CUT3.wides.his_lantern={w:760,h:560,anchor:[380,320],rest:{x:380,y:306,z:1},tall:{x:400,y:300,z:1},vig:.75,make(){const W=760,H=560,A={},B={},out={};
    for(const m of ['cool','warm']){const w=m==='warm',R=cut3Ras(W,H),K=w?cut3Rmp('#0c0a14','#161222','#241a2c','#3a2834','#5a3c38','#7e5840'):cut3Rmp('#04050c','#070a15','#0b1020','#10172c','#182238','#222f48'),h=x=>312-46*Math.exp(-(((x-150)/170)**2))+cut3Fbm(x/70,4,3)*16-8;
      for(let y=0;y<H;y++)for(let x=0;x<W;x++){const t=h(x),d=y-t;R.set(x,y,R.q(K,cut3Cl(d<0?.62-y/900+(cut3Vn(x/140,y/16)-.5)*.16:(d<2?.42:.12+d/620+(cut3Vn(x/5,y/9)-.5)*.3+(cut3Fbm(x/40,y/18,2)-.5)*.3),0,.99),x,y,1));}
      for(let i=0;i<900;i++){const x=cut3Hn(i,51)*W,y=360+cut3Hn(i,52)*200,n=5+cut3Hn(i,53)*(y-330)*.09,l=cut3Hn(i,54)-.5;for(let k=0;k<n;k++)R.set(x+l*k*.7,y-k,K[Math.min(5,1+Math.floor(k/n*3+(w?1:0)))]);}
      // far off across the grass: the house, one window lit
      for(let y=0;y<30;y++)for(let x=-22;x<=22;x++)if(y>14||Math.abs(x)<8+y)R.set(618+x,h(618)-28+y,K[y<14?1:0]);for(let y=0;y<9;y++)for(let x=0;x<8;x++)R.set(612+x,h(618)-10+y,x===4||y===4?cut3Hx('#7a4a20'):cut3Hx('#ffc860'));
      out[m]=R.done();cut3LanParts(A,m,w?'agW':'agC');cut3LanParts(B,m,w?'agW':'agC',1);}
    return [{p:1,draw(g,t,C,q){const T=(q.w||{}).t0===undefined?((q.w||{}).at||0):C.t-q.w.t0,mv=cut3E.io(cut3Cl((T-.9)/1.1,0,1))*(1-cut3E.io(cut3Cl((T-2.9)/1.2,0,1))),X1=236+mv*142,Y1=432-mv*26,X2=500,Y2=438+Math.sin(t*1.1)*1.5,on=cut3Cl((T-2.15)/.9,0,1),f=cut3Flick(t),f2=cut3Flick(t*1.13+4);
      const put=(m,b)=>{b.drawImage(out[m],0,0);for(const [P,X,Y,k] of [[B,X2,Y2,1],[A,X1,Y1,0]]){b.drawImage(P['bail'+m],Math.round(X-90),Math.round(Y-234));b.drawImage(P['lan'+m],Math.round(X-90),Math.round(Y-234));
          if(!k)cut3Flame(b,Math.round(X),Math.round(Y-50),Math.round(30*f),t,mv*.2);else if(on>0){b.save();b.translate(Math.round(X),0);b.scale(2,1);cut3Flame(b,0,Math.round(Y-50),Math.round((8+34*on)*f2),t,0);b.restore();}
          b.drawImage(P['gl'+m],Math.round(X-90),Math.round(Y-234));b.save();if(!k){b.translate(Math.round(X)*2,0);b.scale(-1,1);}b.drawImage(P['hand'+m],Math.round(X-70),Math.round(Y-404));b.restore();}};
      const HB=cut3Buf('h',W,H),CB=cut3Buf('c',W,H);put('warm',HB.g);put('cool',CB.g);const on2=on*on*(3-2*on);cut3Lit(g,CB,HB,W,H,[[X1,Y1-66,215*f,.9],[X2,Y2-66,430*on2*f2,1]]);
      g.save();g.globalCompositeOperation='lighter';for(const [x,y,r,a] of [[X1,Y1-66,90,.3*f],[X2,Y2-66,210,.42*on2*f2]]){const G=g.createRadialGradient(x,y,0,x,y,r);G.addColorStop(0,`rgba(255,190,96,${a})`);G.addColorStop(.4,`rgba(255,150,64,${a*.35})`);G.addColorStop(1,'rgba(255,120,40,0)');g.fillStyle=G;g.fillRect(0,0,W,H);}g.restore();}}];}};
// Tuck, by his own pictures if they're in (creatures3.js), or the plain dog chapter 3 has till then
// how dark it is where a dog stands, 0 to 1, by the scene's own hour: his red collar goes tan and brass with it, so nothing at his throat is ever dark red
const cut3Dk=()=>S.hour<5?1:S.hour<7?cut3Cl((7-S.hour)/2,0,1):cut3Cl((S.hour-17)/1.6,0,1);
const cut3Tuck=(g,x,y,t,C,a)=>{const mv=a.clip==='walk';if(typeof tuck3Has==='function'&&tuck3Has()){tuck3Draw(x,y,mv?'trot':a.sat?'sit':'stand',a.dir,mv?a.d:a.sat?C.t-a.sat:C.t,{ctx:g,night:cut3Dk()});return;}const f=a.dir==='W'?-1:1,R=(X,Y,w,h,c)=>cut3P(g,x+(f>0?X:-X-w),y+Y,w,h,c),K='#24140c',A='#7a4a26',B='#9a6436',D='#55301a';cut3P(g,x-13,y-2,26,4,'rgba(8,6,12,.35)');
  if(a.sat){R(-7,-18,12,18,K);R(-6,-17,10,16,A);R(-6,-17,4,9,B);R(1,-24,9,9,K);R(2,-23,7,7,A);R(2,-24,3,6,D);R(9,-20,4,4,K);R(6,-21,1,1,'#f4e8c8');R(-11,-3,5,3,K);R(1,-2,3,2,D);return;}
  const w=mv?Math.floor(a.d*4)%2:0;R(-12,-15,20,9,K);R(-11,-14,18,7,A);R(-11,-14,18,2,B);for(const [X,q] of [[-11,w],[-7,1-w],[3,w],[6,1-w]])R(X,-7,3,q?6:7,K);R(6,-21,10,9,K);R(7,-20,7,7,A);R(7,-21,3,7,D);R(14,-17,4,4,K);R(11,-18,1,1,'#f4e8c8');R(-16,-17,5,3,K);};
const cut3HasTuck=()=>typeof cp3F!=='function'||typeof cp3D!=='function'||!cp3D()||!!cp3F('tuck');
CUT3_H.pair=Object.assign({},CUT3_H.lantern,{draw(g,x,y,C,a){CUT3_H.lantern.draw(g,x,y,C,a);const s=a.lamp;a.lamp=0;CUT3_H.lantern.draw(g,x+(a.dir==='W'?13:-13),y+1,C,a);a.lamp=s;}});   // hers, and a dark one in the other hand
CUT3_H.his=Object.assign({},CUT3_H.lantern,{glow(C,a,t){const f=cut3Flick(t),[hx,hy]=this.at(a);cut3Glow(C,a.x+hx/PPM,a.z,-hy-8,34,[255,220,160],.7*f);cut3Glow(C,a.x+hx/PPM,a.z,4,236*(.97+.03*f),[255,180,96],.95*f);}});   // his: twice as wide
const cut3Row=()=>{const r={};['ezra','otto','ida','bram','gideon'].forEach((id,i)=>{r[id]={at:[-6+i*1.5,6.5+(i&1)*.5,'N'],hold:CUT3_H.lantern};});['hollis','june','dunn','nell','orla','maud','silas'].forEach((id,i)=>{r[id]={at:[7.6+i*1.4,6.5+(i&1)*.5,'N'],hold:CUT3_H.lantern};});return r;};
CUT3.scenes['ch2_12_bounds']={real:1,place:'farm_lane',mark:'view',off:[-1,-1.4],hour:18.67,mus:'dread',fadeIn:1.2,cast:Object.assign(cut3Row(),{you:{at:[3.5,6.4,'W'],hold:CUT3_H.lantern},hale:{at:[2,6.45,'E'],hold:CUT3_H.lantern},mae:{at:[4.9,6.35,'W'],hold:CUT3_H.lantern},agnes:{at:[6.2,6.5,'W'],hold:CUT3_H.lantern},tuck:{at:[3,7.1,'E'],draw:cut3Tuck}}),beats:[
  {card:'bounds',run(C){if(!cut3HasTuck())delete C.act.tuck;cut3PanTo(C,cut3Tall()?{x:540,y:310,z:1,t:5,e:'io'}:{x:384,y:326,z:1.02,t:6,e:'lin'});},wait:cut3Tall()?4.6:3.4},
  {flash:'#000',ft:.15,card:'',cam:{x:3.6,z:5.5,k:2,t:0},wait:.7},{say:['hale','“Eight stones, and touch your lamp to each. The post stays on your right hand.”','neutral']},{say:['hale','“Then back the way you came. We’ll be here.”','neutral']},
  {dir:{you:'E'},wait:.3},{say:['mae','“You’ll see our lights the whole time. Just look over, and count us.”','worried'],emo:{mae:'look'}},{say:['agnes','“And if it goes quiet, look behind you.”','neutral']},
  {dir:{you:'N',hale:'N',mae:'N',agnes:'N'},wait:.6},{walk:{you:[[3.9,4.6],[4.4,2.6],[4.7,1.3]],tuck:[[3.9,5.2],[4.1,3.3]]},sp:1.5,face:{tuck:'E'},cam:{x:4.6,z:2.2,k:1.5,t:3.4,e:'io'},wait:2.1},
  {mus:'dread',sfx:'cloth',wait:.5},{run(C){const a=C.act.tuck;if(a)a.sat=C.t;},wait:'walk'},{emo:{tuck:'...'},sfx:['cricket',['cricket']],wait:1.6}]};
CUT3.scenes['ch2_12_bounds/2']={real:1,place:'farm_lane',mark:'view',off:[-1,-1.4],hour:19.5,mus:'dread',fadeIn:.8,cast:{you:{at:[4.7,2.6,'S'],hold:CUT3_H.lantern},agnes:{at:[2.9,6.4,'N'],hold:CUT3_H.pair},tuck:{at:[4.2,3.4,'S'],draw:cut3Tuck}},beats:[
  {pre:['his_lantern','last_night'],run(C){if(!cut3HasTuck())delete C.act.tuck;},cam:{x:3.6,z:4.4,k:1,t:0},walk:{you:[[4.4,4.8],[4.3,6.35]],tuck:[[4.7,4.6],[5.4,6.6]]},sp:1.5,face:{you:'W',tuck:'W'},wait:1.2},{mus:'',mt:1.2,cam:{x:3.6,z:5.6,k:2,t:2.2,e:'io'},wait:'walk'},{dir:{agnes:'E'},wait:1},
  {flash:'#000',ft:.12,card:'his_lantern',run(C){C.wide.w={t0:C.t};cut3PanTo(C,{x:404,y:300,z:1.1,t:6,e:'lin'});},wait:2},{sfx:'flame',wait:2.4},
  {flash:'#000',ft:.12,card:'',hold:{agnes:CUT3_H.lantern,you:CUT3_H.his},cam:{x:3.6,z:5.6,k:2,t:0},wait:.6},
  {say:['agnes','“This was his. It was in the corn. It was standing up.”','neutral']},{say:['agnes','“Never let it go out. Not once.”','neutral']},{wait:.5},
  // she doesn't look at the hill
  {walk:{agnes:[[1.6,7.4],[-6,8]]},sp:1.15,cam:{x:2.6,z:5.8,k:1.5,t:3,e:'io'},wait:3.2},{dir:{you:'N',tuck:'E'},wait:.5},
  {flash:'#000',ft:.15,card:'last_night',run(C){C.wide.w={alone:1,out:1,dim:.25,t0:C.t-60};Object.assign(C.wide.v,cut3Tall()?{x:366,y:470,z:1.4}:{x:330,y:470,z:1.4});cut3PanTo(C,cut3Tall()?{x:366,y:470,z:1.5,t:4}:{x:326,y:474,z:1.5,t:4});},wait:2.6}]};

// ---------------------------------------------------------------- the back door, at first light and at noon. No words, no music, and nothing jumps
Object.assign(CUT3_SFX,{clock(n){for(let i=0;i<(n||3);i++)A.tone(i&1?1500:1850,.03,'square',.012,{delay:i*.92});},
  hens(){for(let i=0;i<9;i++)A.tone(430+Math.random()*160,.07+(i%3===2?.12:0),'sawtooth',.02,{delay:.02+i*.16+Math.random()*.06,pan:Math.random()*1.2-.6});}});
const cut3InP=(P,x,y)=>{let k=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const [a,b]=P[i],[c,d]=P[j];if((b>y)!==(d>y)&&x<(c-a)*(y-b)/(d-b)+a)k=!k;}return k;};
// a stick, a bone, a rail: from here to there, thick to thin, round
function cut3Rod(R,x0,y0,x1,y1,w0,w1,rm,lx,ly){const L=Math.hypot(x1-x0,y1-y0)||1,nx=-(y1-y0)/L,ny=(x1-x0)/L,W=Math.max(w0,w1)+1;for(let y=Math.floor(Math.min(y0,y1)-W);y<=Math.max(y0,y1)+W;y++)for(let x=Math.floor(Math.min(x0,x1)-W);x<=Math.max(x0,x1)+W;x++){const u=cut3Cl(((x-x0)*(x1-x0)+(y-y0)*(y1-y0))/(L*L),0,1),w=w0+(w1-w0)*u,dx=x-(x0+(x1-x0)*u),dy=y-(y0+(y1-y0)*u),d=Math.hypot(dx,dy);if(d>w)continue;const s=(dx*nx+dy*ny)/w,v=d>w-1?0:.42+.4*(s*(nx*(lx||-.5)+ny*(ly||-.6)))+(cut3Hn(Math.round(u*L)>>1,Math.round(s*3))-.5)*.2;R.set(x,y,rm[cut3Cl(Math.floor(v*rm.length),0,rm.length-1)]);}}
const CUT3_BD={x0:300,x1:462,y0:126,y1:412};   // the doorway: its two sides, the lintel, the boards
function* cut3DoorMake(mode){const W=760,H=560,B=CUT3_BD,noon=mode==='noon',R=cut3Ras(W,H),
    SKY=noon?cut3Rmp('#5a94c4','#74a8d0','#94c0dc','#b4d4e2','#d2e4e2','#e8ecd8'):cut3Rmp('#66707e','#7a848f','#8f989f','#a5acae','#bbc0bd','#cfd1c9'),
    GR=noon?cut3Rmp('#46501e','#66702a','#8a8a38','#ae9f48','#d0ba62','#e8d684'):cut3Rmp('#474f50','#565e5c','#676e6a','#7a807a','#8e938b','#a2a59c'),
    PL=noon?cut3Rmp('#1c100c','#34200f','#523418','#724c26','#946a38','#b88c50'):cut3Rmp('#05060a','#0a0b13','#11131e','#191c2a','#232838','#303648'),
    FR=noon?cut3Rmp('#2a1a10','#4a3220','#745434','#a07c50','#caa674','#f0d6a0'):cut3Rmp('#0b0c14','#171a26','#262b3a','#3a4152','#566072','#7c8794'),
    LF=noon?cut3Rmp('#0e201c','#1c3a34','#2c564c','#407468','#5c9484'):cut3Rmp('#05080c','#0a1017','#101a23','#182631','#233542');
  // out of doors
  const g0=x=>318+cut3Fbm(x/50,7,3)*12-6;
  for(let y=B.y0;y<B.y1;y++)for(let x=B.x0;x<B.x1;x++){const g=g0(x);let c;if(y<g){c=R.q(SKY,cut3Cl(.08+(y-B.y0)/(g-B.y0)*.86+(cut3Fbm(x/60,y/16,3)-.5)*(noon?.3:.5),0,.99),x,y,1);}else c=R.q(GR,cut3Cl(noon?.32+(y-g)/190+(cut3Vn(x/5,y/7)-.5)*.5+(cut3Fbm(x/30,y/12,2)-.5)*.3:.86-(y-g)/130+(cut3Vn(x/5,y/8)-.5)*.3,0,.99),x,y,.9);R.set(x,y,c);}
  yield;
  // the wood behind the field
  for(let i=0;i<26;i++){const x=B.x0-10+cut3Hn(i,61)*186,y=316+cut3Hn(i,62)*8,r=9+cut3Hn(i,63)*9;const T=cut3Ras(60,70);T.tree(30,64,r,noon?(cut3Hn(i,64)>.5?cut3Rmp('#5a2a14','#8c4a1e','#b8702c','#dc9a44'):cut3Rmp('#2a3c1e','#40582a','#5e7638','#84944c')):cut3Rmp('#6c757c','#788188','#868e92','#949b9c'),i,cut3Hn(i,65)>.7?1:0);for(let v=0;v<70;v++)for(let u=0;u<60;u++){const o=(v*60+u)*4,X=x-30+u|0,Y=y-64+v|0;if(T.D[o+3]&&X>=B.x0&&X<B.x1&&Y>=B.y0&&Y<B.y1)R.set(X,Y,[T.D[o],T.D[o+1],T.D[o+2]]);}}
  // the wall this side: boards, a shelf, a coat hook; the frame, and the door swung in against the wall
  for(let y=0;y<B.y1+8;y++)for(let x=0;x<W;x++){if(x>=B.x0&&x<B.x1&&y>=B.y0&&y<B.y1)continue;const e=Math.max(B.x0-x,x-B.x1+1,B.y0-y),near=Math.exp(-e/120);if(e<=17&&y<B.y1){let v=.36+(cut3Vn(x/(y<B.y0?30:3),y/(y<B.y0?3:30))-.5)*.3+(e<4?(noon?.34:.44):0)-(e>14?.3:0);R.set(x,y,R.q(FR,cut3Cl(v,0,.99),x,y,.7));continue;}
      const c=((x%47)+47)%47;let v=.26+near*(noon?.3:.2)+(cut3Vn((x-c)*.7+cut3Vn(x/9,y/60)*3,y/34)-.5)*.3+(cut3Vn(x/2,y/40)-.5)*.2;if(c<2)v-=.3;else if(c===2)v+=.12;if(y>B.y1-26)v+=y<B.y1-22?.16:-.06;R.set(x,y,R.q(PL,cut3Cl(v,0,.99),x,y,.8));}
  yield;
  {const x0=204,x1=296;for(let x=x0;x<x1;x++){const u=(x1-x)/(x1-x0),t=B.y0-u*20,b=B.y1+u*32;for(let y=Math.round(t);y<b;y++){const q=(y-t)/(b-t),c=(u*3.02)%1;let v=.4+(cut3Vn(x/2+Math.floor(u*3)*9,y/36)-.5)*.34+(u<.12?.26:0);if(c<.05)v-=.4;if(q>.12&&q<.2||q>.78&&q<.86)v+=.14-(Math.abs(q-.12)<.012||Math.abs(q-.78)<.012?-.2:0);if(q<.008||q>.992||u>.975)v=.04;R.set(x,y,R.q(LF,cut3Cl(v,0,.99),x,y,.6));}}for(let y=0;y<16;y++)for(let x=0;x<9;x++)if(Math.hypot(x-4,(y-7)*.7)<4.6)R.set(212+x,276+y,FR[y<5?5:y<11?3:1]);}
  // the floor, and the light lying on it
  for(let y=B.y1;y<H;y++)for(let x=0;x<W;x++){const d=(y-B.y1)/(H-B.y1),f=Math.pow(d,.75)*5,row=Math.floor(f),fr=f%1,cx=381,wd=81+d*96,in0=cut3Cl((wd-Math.abs(x-cx-d*14))/9,0,1);let v=.3+(cut3Vn((x+row*131)/60,y/2)-.5)*.34+in0*(noon?.42:.34)*(1-d*.55);if(fr<.05+.02/(d+.2)*.3)v-=.3;if((((x-cx)/(1+d*.8)+row*83)%190+190)%190<1.6)v-=.3;
      if(!noon&&in0>0){const u=(x-cx-d*14)/(1+d*1.2),leg=Math.abs(Math.abs(u)-15)<4,body=d>.2&&Math.abs(u)<34+d*20;if(leg&&d<.26||body)v-=in0*.3;}
      R.set(x,y,R.q(d<.012?FR:PL,cut3Cl(d<.012?.7:v,0,.99),x,y,.8));}
  yield;
  if(noon){   // straw, on the sill and the step, and trodden in
    const s=cut3Rmp('#6a4a18','#a87c2c','#dcae4c','#f8dc88');for(let i=0;i<120;i++){const a=(cut3Hn(i,71)-.5)*1.7+(cut3Hn(i,72)>.5?0:3.14),L=8+cut3Hn(i,73)*17,x=381+(cut3Hn(i,74)+cut3Hn(i,75)-1)*92,y=B.y1-9+Math.pow(cut3Hn(i,76),1.6)*48;for(let k=0;k<L;k++){const X=x+Math.cos(a)*k,Y=y+Math.sin(a)*k*.42+(cut3Hn(i,77)-.5)*k*k*.01;R.mix(X+1,Y+2,[20,12,8],.5);R.set(X,Y,s[cut3Cl(1+Math.floor(cut3Hn(i,k>>2)*3),0,3)]);R.set(X,Y+1,s[0]);}}}
  else cut3Hollow1(R);
  const out=R.done();
  return noon?[{p:1,c:out},{p:1,draw:cut3Yard12},{p:1,c:cut3NoonFront(out)}]:[{p:1,c:out},{p:1,draw(g,t){   // the thread of smoke, and nothing else
    for(let i=0;i<70;i++){const u=i/70,y=172-i*.86,x=394+Math.sin(u*7-t*1.1)*u*9+Math.sin(u*17-t*1.9)*u*3;if(y<B.y0+1)break;const a=(1-u)*.62;cut3P(g,Math.round(x),Math.round(y),u<.3?1:2,1,`rgba(222,226,224,${a.toFixed(2)})`);}
    for(let i=0;i<46;i++){const u=i/46,y=B.y0-2-i*.9,x=396+Math.sin((u+.6)*7-t*1.1)*(6+u*14);cut3P(g,Math.round(x),Math.round(y),2+(u>.5?1:0),1,`rgba(150,160,172,${((1-u)*.28).toFixed(2)})`);}}}];}
// what stands in it, as creatures_f.py draws it (the slant of the eyes, the long thin mouth, the coat with its dark red seam). It is too tall for the door: the
// neck has folded over twice to bring the head in under the frame. Two sticks, a coat, bones for hands; behind it the light, so what we see is mostly edge
function cut3Hollow1(R){const B=CUT3_BD,CT=cut3Rmp('#07050b','#0d0a13','#15111d','#1f1a2a','#2c2638','#453d5a','#7f7a98'),ST=cut3Rmp('#0b0706','#1d120d','#352218','#523826','#7a5a40'),BN=cut3Rmp('#1a1618','#48403f','#7c7269','#a89d8c','#ccc3b0','#e6dfcd'),PK=cut3Rmp('#0c0505','#1f0c0b','#351411','#4e2016','#69301b','#844526','#a8774c'),SM=cut3Rmp('#12180c','#24301a','#3c4c28','#5c6c42'),cx=381;
  // the legs: two sticks, a knot in each, a clubbed end. They stand on the sill
  for(const [x0,x1] of [[366,361],[396,401]]){cut3Rod(R,x0,352,x1,B.y1-5,3.3,2.7,ST,.7,-.3);cut3Rod(R,x0+(x1-x0)*.45-1,379,x0+(x1-x0)*.45+1,382,4,3.8,ST,.7,-.3);cut3Rod(R,x1-1,B.y1-5,x1+1,B.y1-4,3.8,3.8,ST,.6,-.5);}
  // the sleeves: down, out at the elbow, and down again, longer than arms are
  const arm=s=>{const A=[[cx+s*37,268],[cx+s*66,306],[cx+s*61,352]];cut3Rod(R,...A[0],...A[1],11,8,CT,s*.2,-.8);cut3Rod(R,...A[1],...A[2],8.4,7,CT,s*.9,-.2);for(let i=-7;i<=7;i++){const L=cut3Hn(i+20,s+9)*8;for(let k=0;k<L;k++)R.set(A[2][0]+i,356+k,CT[k>L-2?1:3]);}
    for(let i=0;i<=40;i++){const u=i/40,P=u<.45?[A[0][0]+(A[1][0]-A[0][0])*u/.45+s*7.5,A[0][1]+(A[1][1]-A[0][1])*u/.45-6+u*8]:[A[1][0]+(A[2][0]-A[1][0])*(u-.45)/.55+s*7.4,A[1][1]+(A[2][1]-A[1][1])*(u-.45)/.55];if(cut3Hn(i,s+4)>.12)for(let k=0;k<2;k++)R.set(P[0],P[1]+k,CT[6]);}
    const hx=A[2][0],hy=356;cut3Rod(R,hx,hy-3,hx-s,hy+9,3.4,3.2,BN,.5,-.6);for(let k=0;k<4;k++){const a=(k-1.4)*3.1*s,x0=hx-s+a*.7,y0=hy+9,x1=x0+a*.55,y1=y0+11+(k===1||k===2?2:0),x2=x1+a*.16,y2=y1+10,x3=x2-s*2.4,y3=y2+7;cut3Rod(R,x0,y0,x1,y1,2,1.6,BN,.5,-.6);cut3Rod(R,x1,y1+1,x2,y2,1.8,1.4,BN,.5,-.6);cut3Rod(R,x2,y2+1,x3,y3,1.5,.6,BN,.5,-.6);}cut3Rod(R,hx-s*4,hy+4,hx-s*11,hy+14,1.9,1.4,BN,.5,-.6);cut3Rod(R,hx-s*11,hy+15,hx-s*12,hy+24,1.5,.6,BN,.5,-.6);};
  arm(-1);arm(1);
  // the coat: narrow at the shoulder, long, hanging in folds; its hem in rags
  const sh=y=>{const u=(y-254)/118;return u<0?0:Math.min(1,Math.sqrt(u*7))*(36+u*17);};
  for(let y=250;y<394;y++)for(let x=306;x<458;x++){const dx=x-cx,w=sh(y);if(Math.abs(dx)>w)continue;const rag=Math.abs(((x+6)%19)-9.5)/9.5,hem=358+rag*22*(.5+cut3Vn(x/19,3))+cut3Hn(x>>1,8)*4-(Math.abs(dx)<8?16:0);if(y>hem)continue;const fold=cut3Vn(dx/(6+(y-250)*.03)+20,y/190),edge=w-Math.abs(dx);let v=.3+(fold-.5)*.7+(dx<0?.05:-.08)+(cut3Vn(x/2,y/4)-.5)*.12-(y<280?(280-y)*.007:0);if(edge<1.7)v=.92;else if(edge<4)v+=.16;let c=R.q(CT,cut3Cl(v,0,.99),x,y,.7);if(y>286&&dx>-1&&dx<6-(y-250)*.012)c=[[24,8,14],[44,14,26],[58,20,34]][dx<1?0:cut3Vn(x/2,y/9)>.5?2:1];if(y>hem-2)c=CT[Math.abs(dx)>w*.5?5:3];R.set(x,y,c);}
  // the neck: up out of the collar, over to one side as far as it goes, and back. It has split where it turns
  const N=[[383,270],[393,250],[421,234],[426,226],[416,217],[388,202]];for(let i=1;i<N.length;i++)cut3Rod(R,...N[i-1],...N[i],6.4,6.2,ST,.3,-.75);for(const [x,y,a,b] of [[426,230,438,235],[427,226,440,222],[424,222,434,212],[404,246,407,254]])cut3Rod(R,x,y,a,b,2.3,.7,ST,.4,-.6);cut3Rod(R,419,230,424,226,1,1,[[8,4,4],[8,4,4]]);cut3Rod(R,398,243,412,236,.8,.8,[[8,4,4],[8,4,4]]);
  // the collar, torn: points of it standing up round nothing
  for(const P of [[[343,280],[346,246],[355,262],[360,240],[374,268],[380,290]],[[382,290],[388,268],[398,258],[402,250],[409,264],[416,244],[420,280]]])for(let y=236;y<292;y++)for(let x=338;x<426;x++)if(cut3InP(P,x,y)){const e=!cut3InP(P,x-1,y-2)||!cut3InP(P,x+2,y-1);R.set(x,y,e?CT[y<270?6:5]:R.q(CT,cut3Cl(.34+(cut3Vn(x/5,y/9)-.5)*.5-(y>272?.1:0),0,.99),x,y));}
  // the head, on one side and hung forward: we see down onto it. The stem is bent over against the lintel
  const hx=370,hy=180,rx=52,ry=43,a=-.2,ca=Math.cos(a),sa=Math.sin(a),F=p=>[hx+p[0]*ca-p[1]*sa,hy+p[0]*sa+p[1]*ca],
    holes=[[[-37,-21],[-6,3],[-14,8],[-34,5]],[[33,-23],[38,3],[15,9],[7,4]],[[-45,6],[-37,14],[-29,14],[-27,20],[-18,20],[-16,15],[-9,15],[-7,21],[6,21],[8,17],[15,17],[17,21],[28,17],[43,5],[38,18],[28,26],[20,27],[18,32],[9,33],[7,29],[1,29],[-1,34],[-15,32],[-17,27],[-28,26],[-39,18]]].map(P=>P.map(F)),In=(x,y)=>holes.some(P=>cut3InP(P,x,y));
  for(let y=hy-62;y<=hy+62;y++)for(let x=hx-62;x<=hx+62;x++){const X=(x-hx)*ca+(y-hy)*sa,Y=-(x-hx)*sa+(y-hy)*ca,u=X/rx,q=X/(rx*(.62+.38*cut3Cl((Y/ry+1.05)*1.1,0,1))),rib=Math.cos(Math.asin(cut3Cl(q,-1,1))*7.2),k=1-.055*(1-rib)*(Y<0?1:.6),v0=Y/(ry*k),r=u*u+v0*v0;if(r>1)continue;const e=1-Math.sqrt(r);
    // lit from behind: dark in the face, a cold line round the crown
    let v=.42+rib*.12-v0*.2-(u>.1?(u-.1)*.34:0)+(cut3Vn(x/8,y/10)-.5)*.2+(cut3Hn(x,y)-.5)*.07;if(rib<-.8)v-=.17;let c;
    if(In(x,y)){const lip=!In(x-1,y-3)||!In(x+1,y-2),low=!In(x,y+2);c=low?PK[3]:lip?PK[1]:[4,2,4];}else c=R.q(PK,cut3Cl(v,0,.94),x,y,.8);
    if(e<.035)c=v0<.25?cut3Mix(c,[176,180,178],.62):PK[0];else if(e<.075&&v0<-.1)c=cut3Mix(c,[150,150,146],.3);R.set(x,y,c);}
  const [sx0,sy0]=F([4,-39]);cut3Rod(R,sx0,sy0+3,sx0+3,B.y0+5,6,5,SM,-.4,-.6);cut3Rod(R,sx0+3,B.y0+4,sx0+15,B.y0+4,4.6,4,SM,-.2,-.8);for(let i=0;i<7;i++)cut3Rod(R,sx0,sy0+3,sx0+(i-3)*6,sy0+7+Math.abs(i-3)*1.4,2.2,.8,SM,-.3,-.7);
  // the lintel is in front of all that
  for(let x=B.x0;x<B.x1;x++)for(let y=B.y0-3;y<B.y0+1;y++)R.mix(x,y,[70,78,92],.8);}
// noon: the washing, and the hens. (the frame of the doorway is laid over them again)
const cut3NoonFront=c=>{const q=cut3Mk(c.width,c.height),B=CUT3_BD;q.g.drawImage(c,0,0);q.g.clearRect(B.x0,B.y0,B.x1-B.x0,B.y1-B.y0-12);return q;};
function cut3Yard12(g,t){const B=CUT3_BD,ln=x=>214+Math.round(9*Math.sin((x-B.x0)/162*3.14));for(let x=B.x0;x<B.x1;x++)cut3P(g,x,ln(x),1,1,'#4a3c30');for(const [x0,w,h,c,k] of [[306,58,74,['#f8f4e6','#e4dcc8','#c8c0b0'],0],[372,34,52,['#c8402c','#a42c20','#7c201a'],1],[414,46,66,['#e8ecee','#c8d0d8','#a4b0bc'],0]])for(let i=0;i<w;i++){const x=x0+i,s=Math.sin(t*1.5+x*.07),y0=ln(x)+1,L=h+Math.round(s*4),q=Math.sin(x*.32+t*1.5);if(k&&(i<8||i>25)&&true){cut3P(g,x,y0+2,1,20+(s*2|0),c[q>.3?1:2]);continue;}cut3P(g,x,y0,1,L,c[q>.35?0:q>-.45?1:2]);cut3P(g,x,y0+L-1,1,1,c[2]);if(i===3||i===w-4)cut3P(g,x-1,y0-3,2,5,'#8a6a40');}
  const m=SPR.chicken,im=m&&IMG[m.src];if(im)for(const [x,y,s,f,p] of [[322,398,3,1,0],[352,372,2,-1,1.4],[418,404,3,-1,2.3],[442,374,2,1,3.1],[388,366,2,1,.7]]){const pk=((t*.8+p)%2.4)<.7,F=Math.floor(t*(pk?6:1.4)+p)%Math.max(1,Math.floor(im.width/m.fw)),b=pk?2:0;cut3P(g,x-6*s/2,y-1,6*s,2,'rgba(30,30,10,.4)');g.save();g.translate(x,y-m.fh*s+s+b);g.scale(f*s,s);g.drawImage(im,F*m.fw,0,m.fw,m.fh,-m.fw/2,0,m.fw,m.fh);g.restore();}}
CUT3.wides.back_dawn={w:760,h:560,anchor:[381,270],rest:{x:381,y:273,z:1},tall:{x:381,y:290,z:1.25},vig:.5,make:()=>cut3DoorMake('dawn')};
CUT3.wides.back_noon={w:760,h:560,anchor:[381,270],rest:{x:381,y:273,z:1},tall:{x:381,y:290,z:1.25},vig:.35,make:()=>cut3DoorMake('noon')};
// Tuck, near to, in that light: an old hound with long ears and a grey muzzle, his head low and his tail down
function cut3Tuck1(R,X,Y){const D=cut3Rmp('#050508','#0b0a0f','#131015','#1d181c','#292225','#3a3133','#564b4a'),far=[[[-46,-34],[-28,-34],[-34,-16],[-31,-5],[-26,-2],[-41,-2],[-43,-16]],[[30,-36],[44,-34],[41,-13],[44,-5],[47,-2],[32,-2],[32,-16]]],
    near=[[[-59,-55],[-65,-44],[-68,-24],[-63,-10],[-59,-9],[-60,-24],[-58,-38],[-50,-48]],[[-60,-52],[-48,-62],[-28,-61],[-6,-57],[14,-60],[30,-66],[42,-48],[36,-30],[20,-21],[-4,-23],[-28,-30],[-48,-28],[-60,-38]],[[-61,-50],[-42,-50],[-33,-34],[-44,-18],[-43,-6],[-36,-3],[-35,0],[-54,0],[-55,-14],[-62,-28]],[[15,-40],[36,-40],[33,-14],[35,-5],[41,-3],[41,0],[22,0],[22,-14]]],
    head=[[22,-64],[33,-75],[47,-77],[57,-71],[62,-63],[78,-57],[83,-53],[82,-47],[70,-43],[56,-43],[45,-39],[31,-44]],ear=[[31,-72],[42,-71],[47,-60],[45,-42],[38,-33],[30,-37],[26,-52]],any=(L,x,y)=>L.some(P=>cut3InP(P,x,y)),near2=[...near,head];
  for(let y=-3;y<5;y++)for(let x=-72;x<60;x++)if((x+6)*(x+6)/4000+y*y/18<1)R.mix(X+x,Y+y,[4,4,8],.55);
  for(let y=-82;y<=0;y++)for(let x=-72;x<88;x++){const n=any(near2,x,y),f=!n&&any(far,x,y);if(!n&&!f)continue;const L=n?near2:far,out=(a,b)=>!any(L,x+a,y+b),h=cut3InP(head,x,y),e=h&&cut3InP(ear,x,y)||cut3InP(ear,x,y);
    let v=(f?.16:.34)+(cut3Vn((x+y*.4)/3,y/7)-.5)*.3+x/420+(y<-46&&!h?.08:0);if(h)v+=x>58?.26:.06;if(e)v-=.2;if(out(-1,0)||out(1,0)||out(0,-1)||out(0,1))v=.02;else if((out(3,0)||out(3,2))&&(x>20||f===false&&x>-40&&y>-24))v=.94;else if(out(0,-2)&&x>-50)v+=.14;
    let c=R.q(D,cut3Cl(v,0,.99),x+80,y+90,.7);if(e&&cut3InP(ear,x,y)&&!cut3InP(ear,x+1,y+1))c=D[0];if(!e&&n&&Math.abs((x-30)*.75-(y+42)*-.62)<1.4&&y>-60&&y<-34&&x>18&&x<44)c=[66,18,22];if(x>78&&y<-47&&y>-57)c=[6,6,10];if(Math.hypot(x-55,(y+61)*1.2)<1.8)c=y<-61?[120,128,130]:[4,4,6];R.set(X+x,Y+y,c);}}
// what you see over your own feet, sitting up in his bed: the quilt, and the rail at the foot of it. PL the rail's colours, q the quilt's
function cut3Bed(PL,q){const H=560,Q=cut3Ras(900,H);for(let x=0;x<900;x++){const t=486-26*Math.exp(-(((x-330)/74)**2))-24*Math.exp(-(((x-548)/80)**2))+cut3Vn(x/30,2)*6;for(let y=Math.round(t);y<H;y++){const a=Math.floor((x+(y-t)*.3)/38),b=Math.floor((y-t+cut3Vn(x/40,5)*8)/30);let v=.34+((a+b)&1?.16:-.04)+(cut3Vn(x/6,y/6)-.5)*.16+(y-t<3?.34:0)-(y-t)/260;Q.set(x,y,Q.q(q,cut3Cl(v,0,.99),x,y,.8));}}
  const pB=(x,y,w,h,v)=>{for(let j=0;j<h;j++)for(let i=0;i<w;i++)Q.set(x+i,y+j,Q.q(PL,cut3Cl((v?.3+.4*Math.sin((i+.5)/w*3.14):.34+(j<3?.4:0))+(cut3Vn((x+i)/(v?2:20),(y+j)/(v?20:2))-.5)*.2-(i===0||i===w-1&&v?.5:0),0,.99),x+i,y+j,.6));};pB(150,470,600,15,0);pB(132,424,20,140,1);pB(748,424,20,140,1);pB(128,414,28,12,0);pB(744,414,28,12,0);return Q.done();}
// from the bed: the shut door, grey light under it, and two places where there isn't any. Tuck, not making a sound
CUT3.wides.back_shut={w:760,h:560,anchor:[400,300],rest:{x:392,y:300,z:1},tall:{x:392,y:300,z:1},vig:.5,make(){const W=760,H=560,R=cut3Ras(W,H),PL=cut3Rmp('#04050a','#080911','#0d0f1a','#141725','#1d2232','#2a3042'),DR=cut3Rmp('#04070b','#080d13','#0d151e','#14202b','#1e2e3a'),FL=cut3Rmp('#05060b','#0a0c14','#11141f','#1a1f2d','#272e3e','#3c4656','#66717c','#a2a9a8'),dx0=338,dx1=462,dy0=136,fy=356;
    for(let y=0;y<fy;y++)for(let x=0;x<W;x++){const e=Math.max(dx0-x,x-dx1+1,dy0-y);if(e<=0){const c=(x-dx0)%31;let v=.42+(cut3Vn(x/2.4,y/34)-.5)*.32;if(c<2)v-=.34;if(y-dy0>26&&y-dy0<44||y-dy0>160&&y-dy0<178)v+=(y-dy0===27||y-dy0===161)?.3:.12;v+=Math.max(0,1-(fy-y)/26)*.22;R.set(x,y,R.q(DR,cut3Cl(v,0,.99),x,y,.6));continue;}
        if(e<13){R.set(x,y,R.q(PL,cut3Cl(.56+(cut3Vn(x/(y<dy0?26:3),y/(y<dy0?3:26))-.5)*.3-(e>10?.4:0),0,.99),x,y,.6));continue;}const c=((x%43)+43)%43;let v=.36+(cut3Vn(x/2.4,y/40)-.5)*.3+(cut3Vn((x-c)*.9,1)-.5)*.16-Math.abs(x-400)/2200;if(c<2)v-=.3;if(y>fy-18)v+=y<fy-15?.18:0;R.set(x,y,R.q(PL,cut3Cl(v,0,.99),x,y,.8));}
    for(let y=0;y<7;y++)for(let x=0;x<7;x++)if(Math.hypot(x-3,y-3)<3.6)R.set(dx0+10+x,252+y,FL[y<3?6:3]);
    // the light: a line under the door, and what gets past it on the boards. Two sticks stand in it
    const gap=x=>Math.abs(x-386)<4.6||Math.abs(x-416)<4.6;
    for(let y=fy;y<H;y++)for(let x=0;x<W;x++){const d=(y-fy)/(H-fy),f=Math.pow(d,.72)*6,fr=f%1,row=Math.floor(f),sx=400+(x-400)/(1+d*1.5);let v=.3+(cut3Vn((x+row*97)/56,y/2)-.5)*.3-Math.abs(x-400)/1700-d*.08;if(fr<.05)v-=.22;if((((x-400)/(1+d*.9)+row*71)%170+170)%170<1.6)v-=.2;
        if(sx>dx0&&sx<dx1&&!(Math.abs(sx-386)<4.6+d*7||Math.abs(sx-416)<4.6+d*7))v+=Math.exp(-d*9)*.62*cut3Cl(Math.min(sx-dx0,dx1-sx)/10,0,1);if(d<.012)v=.1;R.set(x,y,R.q(FL,cut3Cl(v,0,.99),x,y,.8));}
    for(let x=dx0+1;x<dx1-1;x++)if(!gap(x)){R.set(x,fy-3,[176,184,184]);R.set(x,fy-2,[226,230,222]);R.set(x,fy-1,[196,202,198]);}else for(let j=1;j<4;j++)R.set(x,fy-j,[6,7,10]);
    // a clock on the wall
    for(let y=-19;y<=19;y++)for(let x=-19;x<=19;x++){const d=Math.hypot(x,y);if(d<18.6)R.set(560+x,196+y,d>15?PL[d>17?0:5]:cut3Hx(x+y<-6?'#6a7484':'#566070'));}for(let i=0;i<12;i++)R.set(560+Math.sin(i*.5236)*12.4,196-Math.cos(i*.5236)*12.4,[14,16,24]);cut3Rod(R,560,196,560-7,196+4,1.4,1,[[10,12,18],[10,12,18]]);cut3Rod(R,560,196,560+3,196-11,1.2,.8,[[10,12,18],[10,12,18]]);
    const Q=cut3Bed(PL,cut3Rmp('#06060c','#0c0c17','#141524','#1f2133','#2c3046','#3c425a'));   // the foot of the bed, close and dark, and the quilt over your feet
    cut3Tuck1(R,300,420);
    return [{p:1,c:R.done()},{p:1.12,c:Q,x:-70}];}};
CUT3.scenes['ch2_13_back_door']={set:'black',light:'day',fadeIn:1.6,cast:{},beats:[{card:'back_shut',pre:['back_dawn'],sfx:[['clock',5]],run(C){cut3PanTo(C,cut3Tall()?{x:380,y:310,z:1.08,t:7,e:'lin'}:{x:392,y:306,z:1.1,t:7,e:'lin'});},wait:2.2},{wait:2.4}]};
CUT3.scenes['ch2_13_back_door/2']={set:'black',light:'day',fadeIn:.15,cast:{},beats:[{card:'back_dawn',pre:['back_noon','acre_day'],mus:'',wait:3},
  {flash:'#fff6dc',ft:.14,card:'back_noon',sfx:'hens',wait:2.2},{card:'acre_day',flash:'#000',ft:.1,run(C){C.wide.w={};Object.assign(C.wide.v,cut3Tall()?{x:396,y:300,z:1.1}:{x:396,y:300,z:1.1});cut3PanTo(C,{x:396,y:288,z:1.5,t:2.6,e:'io'});},wait:2.6},
  {card:'back_noon',flash:'#000',ft:.1,run(C){Object.assign(C.wide.v,cut3Tall()?{x:381,y:300,z:1.3}:{x:381,y:300,z:1.2});cut3PanTo(C,cut3Tall()?{x:381,y:420,z:1.7,t:1.5}:{x:381,y:420,z:2,t:1.5});},wait:2.8},
  {flash:'#000',ft:.2,card:'',wait:.4},{title:'Two<br><span style="font-size:.52em">Grandpa’s Promises</span>',sfx:'bell1',wait:3.2},{title:'',wait:1.2}]};

// ---------------------------------------------------------------- chapter 3. The keeping (14), the face at the glass (15), the hat (16)
// a round thing, lit: w and h its half sizes; tx(u,v) adds to the light at a point
function cut3Ball(R,cx,cy,w,h,rm,lx,ly,tx){const n=rm.length;for(let y=-Math.floor(h);y<=h;y++){const q=w*Math.sqrt(Math.max(0,1-(y/h)*(y/h)));for(let x=-Math.floor(q);x<=q;x++){const u=x/w,v=y/h,z=Math.sqrt(Math.max(0,1-u*u-v*v)),e=Math.floor(q)-Math.abs(x)<1||h-Math.abs(y)<1;const l=e?0:.2+.62*Math.max(0,u*lx+v*ly+z*.55)+(tx?tx(u,v):0);R.set(cx+x,cy+y,rm[cut3Cl(Math.floor(l*n+CUT3_BAY[((cy+y)&3)*4+((cx+x)&3)]*.6),0,n-1)]);}}}
// skin: a hand, an arm, along a line of points [x,y,how thick], with no joins showing
function cut3Flesh(R,P,rm,lx,ly){const n=rm.length,xs=P.map(p=>p[0]),ys=P.map(p=>p[1]),W=Math.max(...P.map(p=>p[2]))+1;for(let y=Math.floor(Math.min(...ys)-W);y<=Math.max(...ys)+W;y++)for(let x=Math.floor(Math.min(...xs)-W);x<=Math.max(...xs)+W;x++){let b=9,bu=0,bv=0,bw=1;for(let i=0;i<P.length-1;i++){const [x0,y0,w0]=P[i],[x1,y1,w1]=P[i+1],L=(x1-x0)**2+(y1-y0)**2,u=cut3Cl(((x-x0)*(x1-x0)+(y-y0)*(y1-y0))/L,0,1),w=w0+(w1-w0)*u,dx=x-(x0+(x1-x0)*u),dy=y-(y0+(y1-y0)*u),d=Math.hypot(dx,dy)/w;if(d<b){b=d;bu=dx/w;bv=dy/w;bw=w;}}
    if(b>1)continue;const z=Math.sqrt(Math.max(0,1-b*b));let l=.24+.66*Math.max(0,(bu*lx+bv*ly)*.7+z*.62);if((1-b)*bw<1.2)l=0;R.set(x,y,rm[cut3Cl(Math.floor(l*n+CUT3_BAY[(y&3)*4+(x&3)]*.5),0,n-1)]);}}
// a wall of upright boards
const cut3Boards=(R,x0,y0,x1,y1,rm,w,f)=>{for(let y=y0;y<y1;y++)for(let x=x0;x<x1;x++){const c=((x-x0)%w+w)%w,k=Math.floor((x-x0)/w);let v=.5+(cut3Vn(x/2.6+k*9,y/44)-.5)*.3+(cut3Hn(k,x0)-.5)*.14;if(c<2)v-=.34;else if(c===2)v+=.1;R.set(x,y,R.q(rm,cut3Cl(v+(f?f(x,y):0),0,.99),x,y,.7));}};

// ---- Agnes's house, in at her front door. At dusk: the hall, and at the end of it a shut door with light under it
CUT3.wides.ag_hall={w:760,h:560,rest:{x:384,y:286,z:1},tall:{x:380,y:300,z:1},vig:.6,*make(){const W=760,H=560,R=cut3Ras(W,H),O=[214,-30,546,540],I=[330,150,430,322],
    SD=cut3Rmp('#17161f','#26252f','#383742','#4e4c56','#68656c','#88837f'),FR=cut3Rmp('#0f0d14','#211d26','#39333c','#544c52','#736a6a','#968c82'),WP=cut3Rmp('#0a0910','#120f18','#1c1722','#28202b','#372b34','#4a3a3c'),FL=cut3Rmp('#0a080c','#140e10','#201616','#30201c','#442e24','#5e4230','#8a6440','#c49a58','#f4d48c'),DR=cut3Rmp('#0a0a0f','#14121a','#201b24','#2e2630','#3e333c','#54444a');
    for(let y=0;y<H;y++)for(let x=0;x<W;x++){
        if(x<O[0]-26||x>=O[2]+26){const j=(y+6)%30;let v=.5+(cut3Vn(x/40,y/2)-.5)*.3-(j<3?.42:j<6?-.16:0)-(x<O[0]?(O[0]-x)/900:(x-O[2])/900);R.set(x,y,R.q(SD,cut3Cl(v,0,.99),x,y,.7));continue;}   // her boards, outside
        if(x<O[0]||x>=O[2]||y>=O[3]){const e=x<O[0]?O[0]-x:x>=O[2]?x-O[2]:0;let v=.46+(cut3Vn(x/3,y/26)-.5)*.3+(e>22?-.34:e>18?.2:e<3?.28:0);if(y>=O[3])v=.4+(cut3Vn(x/40,y/2)-.5)*.3+(y<O[3]+3?.3:0);R.set(x,y,R.q(FR,cut3Cl(v,0,.99),x,y,.6));continue;}
        const s=[(x-O[0])/(I[0]-O[0]),(O[2]-x)/(O[2]-I[2]),(y-O[1])/(I[1]-O[1]),(O[3]-y)/(O[3]-I[3])],m=Math.min(...s);
        if(m>=1){R.set(x,y,R.q(WP,cut3Cl(.44+(cut3Vn(x/3,y/9)-.5)*.2,0,.99),x,y,.6));continue;}
        const k=s.indexOf(m),z=m/(1.32-m)*3.1,fall=Math.exp(-(1-m)*4.4);   // how far in: 0 at the front door
        if(k===3){const u=(x-380)/(166*(1-m)+50*m),b=(((u*4.2)%1)+1)%1;let v=.16+(cut3Vn(u*30,z*3)-.5)*.2+fall*.1;if(b<.05)v-=.14;const rn=Math.abs(u)<.52;if(rn)v=.2+(Math.abs(u)>.44?.12:0)+(Math.sin(z*9)>.55?.07:0)+(cut3Hn(x>>1,y)-.5)*.08;   // boards, and a runner down the middle
          const lt=Math.max(0,1-Math.abs(u)*(1.15-.3*m))*Math.pow(m,5.2);v+=lt*.82;R.set(x,y,R.q(FL,cut3Cl(v,0,.99),x,y,.9));continue;}
        if(k===2){R.set(x,y,R.q(WP,cut3Cl(.2+(cut3Vn(x/9,y/5)-.5)*.12+fall*.1,0,.99),x,y,.6));continue;}
        const yy=(y-(O[1]+(I[1]-O[1])*m))/((O[3]-(O[3]-I[3])*m)-(O[1]+(I[1]-O[1])*m)),st=((z*2.6)%1);let v=.34-m*.06+(yy>.74?-.08:0)+(st<.12?.08:0)+(Math.hypot(((z*5.2)%1)-.5,((yy*13+(Math.floor(z*5.2)&1)*.5)%1)-.5)<.2&&yy<.72?.12:0)+(Math.abs(yy-.74)<.012?.3:0)+fall*.2*Math.max(0,yy-.2);R.set(x,y,R.q(WP,cut3Cl(v,0,.99),x,y,.6));}
    yield;
    // photographs, down both walls, too dark to make out
    for(const [x,y,w,h] of [[236,176,20,54],[270,190,15,42],[300,200,10,32],[506,170,20,56],[478,186,15,44]])for(let j=0;j<h;j++)for(let i=0;i<w;i++){const t=(x<380?i:w-i)*.34,e=i<2||i>w-3||j<2||j>h-3;R.set(x+i,Math.round(y+j+t),e?[86,70,60]:cut3Hn(i>>1,j>>2)>.7?[34,30,40]:[22,20,30]);}
    // the door, shut
    const dx0=346,dx1=414,dy0=182,dy1=I[3];for(let y=dy0-6;y<dy1;y++)for(let x=dx0-6;x<dx1+6;x++){const e=Math.max(dx0-x,x-dx1+1,dy0-y);if(e>0){R.set(x,y,DR[e>4?1:e<2?5:4]);continue;}const u=x-dx0,w=y-dy0,p=(u>9&&u<30||u>38&&u<59)&&(w>12&&w<56||w>70&&w<122),pe=p&&(u===10||u===39||w===13||w===71),pl=p&&(u===29||u===58||w===55||w===121);R.set(x,y,DR[cut3Cl(Math.floor((.46+(cut3Vn(x/2,y/20)-.5)*.3+(p?-.12:0)+(pe?-.24:pl?.24:0)+Math.max(0,(y-dy1+26)/26)*.18)*6),0,5)]);}
    for(let j=-3;j<=3;j++)for(let i=-3;i<=3;i++)if(i*i+j*j<9)R.set(dx1-8+i,dy0+74+j,i+j<-1?[214,170,96]:[120,84,44]);
    for(let y=dy0;y<dy1;y++){if(cut3Hn(3,y)>.35)R.mix(dx0,y,[240,170,84],.42);R.mix(dx1-1,y,[240,170,84],.2);}   // it shows at the edges as well
    for(let x=dx0;x<dx1;x++){R.set(x,dy1-4,[176,112,48]);R.set(x,dy1-3,[255,216,136]);R.set(x,dy1-2,[255,240,190]);R.set(x,dy1-1,[250,196,110]);}
    return [{p:1,c:R.done()},{p:1,draw(g,t){const f=cut3Flick(t),G=g.createRadialGradient(380,326,0,380,326,96);G.addColorStop(0,`rgba(255,190,104,${(.32*f).toFixed(3)})`);G.addColorStop(.4,`rgba(255,150,64,${(.12*f).toFixed(3)})`);G.addColorStop(1,'rgba(255,120,40,0)');g.save();g.globalCompositeOperation='lighter';g.fillStyle=G;g.fillRect(270,220,220,210);const L=g.createRadialGradient(664,150,0,664,150,250);L.addColorStop(0,`rgba(255,176,90,${(.42*f).toFixed(3)})`);L.addColorStop(.5,`rgba(220,110,40,${(.14*f).toFixed(3)})`);L.addColorStop(1,'rgba(160,60,20,0)');g.fillStyle=L;g.fillRect(541,0,219,400);g.restore();}}];}};
// the back of her, near and dark: her bun, her collar, a shoulder. We are looking past it
function cut3AgBack(hr){const F=cut3Ras(420,640),d=hr==='day',HR=d?cut3Rmp('#3a3640','#5c5660','#847c84','#aca4a6','#d0c8c4','#ece6de'):cut3Rmp('#0c0c14','#16161f','#24232e','#363440','#4c4854','#6a6470'),CG=d?cut3Rmp('#16261e','#24402f','#36604a','#4c8064','#6aa080'):cut3Rmp('#07090c','#0c1114','#141c1e','#1e2a2a','#2c3c3a'),SK=d?cut3Rmp('#5a3426','#8e5a40','#c48a66','#e4b48e'):cut3Rmp('#120d10','#221719','#382624','#523a32');
  cut3Ball(F,118,640,190,196,CG,.55,-.6,(u,v)=>(Math.sin((u*9+v*3)*6.3)*.05)+(cut3Hn((u*90)|0,(v*90)|0)-.5)*.1);cut3Ball(F,120,436,40,46,SK,.5,-.3);cut3Ball(F,118,356,78,84,HR,.6,-.45,(u,v)=>Math.sin(Math.atan2(v+1.1,u)*46)*.09-(v>.72?.2:0));cut3Ball(F,112,258,41,37,HR,.6,-.5,(u,v)=>Math.sin((Math.hypot(u,v)*9+Math.atan2(v,u)*1.6)*2)*.1);
  for(let i=-22;i<=26;i++)F.box(112+i,290+Math.round(Math.abs(i)*.06),1,4,cut3Hx(d?(i&2?'#7a3a52':'#9c5068'):(i&2?'#1c121a':'#281a24')));return F.done();}

// ---- by day, with the door open. A bed for somebody small, made. A school coat, on a hook at the height for it. A lamp on the sill. No dust on any of it
CUT3.wides.ag_room={w:760,h:560,rest:{x:400,y:262,z:1},tall:{x:424,y:270,z:1},vig:.42,*make(){const W=760,H=560,R=cut3Ras(W,H),X0=196,X1=640,FY=346,
    JB=cut3Rmp('#0e0a0e','#1c151a','#2e242a','#44373c','#5e4e50'),WP=cut3Rmp('#6a7a88','#7e8e9a','#94a4ac','#acbabc','#c4cec8','#d8ded2'),WS=cut3Rmp('#6c6458','#8e8474','#b0a48e','#cec2a8','#e6dcc4','#f6f0dc'),FL=cut3Rmp('#3a2014','#5a3420','#7c4c2e','#a06a40','#c48c58','#e2b47c','#f6dcac'),IR=cut3Rmp('#1c1a20','#34323a','#565460','#86848e','#bcbcc0'),QL=cut3Rmp('#5c6c8c','#7e90ac','#a4b4c8','#c8d2dc','#e6eaea','#fbfaf2'),NV=cut3Rmp('#0e1222','#18203a','#263254','#384870','#50648e','#7488b0');
    // the wall in its paper: sprigs, in rows; white boards to the height of a chair
    for(let y=0;y<FY;y++)for(let x=X0;x<X1;x++){const lt=Math.exp(-Math.hypot((x-486)/210,(y-170)/170))*.34;if(y>262){const c=(x-X0)%22;let v=.5+(cut3Vn(x/3,y/30)-.5)*.16+lt-(c<2?.28:0)+(y<267?.24:y<270?-.28:0)+(y>FY-10?(y===FY-10?.3:-.08):0);R.set(x,y,R.q(WS,cut3Cl(v,0,.99),x,y,.6));continue;}
      const cx=(x-X0)%26-13,row=Math.floor(y/28),cy=y%28-14,dx=cx+((row&1)?((cx>0?-13:13)):0);let v=.44+(cut3Fbm(x/40,y/40,2)-.5)*.2+lt;let c=R.q(WP,cut3Cl(v,0,.99),x,y,.7);if(Math.hypot(dx,cy+3)<2.3)c=cut3Mix(c,[196,112,120],.72);else if(Math.abs(dx+cy*.25)<1&&cy>-2&&cy<6||Math.hypot(dx-2.5,cy-2)<1.5)c=cut3Mix(c,[88,120,92],.6);R.set(x,y,c);}
    yield;
    // the window: thin white curtains, tied; the day; a lamp lit in it all the same
    const wx0=430,wx1=546,wy0=78,wy1=226;for(let y=wy0-9;y<wy1+9;y++)for(let x=wx0-9;x<wx1+9;x++){const e=Math.max(wx0-x,x-wx1+1,wy0-y,y-wy1+1),mx=Math.abs(x-488),my=Math.abs(y-150);if(e>0||mx<3||my<3){R.set(x,y,R.q(WS,cut3Cl(e>0?(e>7?.16:e>5?.9:e<2?.4:.72):(mx<3?mx:my)>1?.4:.86,0,.99),x,y,.4));continue;}const q=(y-wy0)/(wy1-wy0);let c=cut3Mix([176,206,224],[238,240,222],q);if(q>.66){const h=.66+cut3Vn(x/14,3)*.1;if(q>h)c=cut3Mix([150,164,112],[196,186,120],(q-h)*3+cut3Hn(x>>1,y>>1)*.3);}R.set(x,y,c);}
    for(const [a,s] of [[wx0-6,1],[wx1+6,-1]])for(let y=wy0-6;y<wy1+4;y++){const u=(y-wy0)/(wy1-wy0),hw=u<.62?38-u*42:12+(u-.62)*40;for(let i=0;i<hw;i++){const f=Math.sin(i*.8+y*.02)*.5+.5;R.mix(a+s*i,y,[250-f*34,248-f*30,240-f*26],.72);if(Math.abs(u-.62)<.02)R.set(a+s*i,y,[178,120,128]);}}
    for(let x=wx0-18;x<wx1+18;x++){R.box(x,wy1+9,1,2,WS[5]);R.box(x,wy1+11,1,6,WS[3]);R.box(x,wy1+17,1,2,WS[0]);R.mix(x,wy1+20,[60,60,60],.24);R.mix(x,wy1+22,[60,60,60],.12);}
    {const BR=CUT3_BR.warm,LX=508,LY=wy1+9;cut3Turn(R,LX,LY-7,LY,y=>y<2?9:12+y*.3,BR,{sp:1});cut3Turn(R,LX,LY-25,LY-7,y=>12*Math.sqrt(Math.max(.05,1-((y-9)/10)**2)),BR,{sp:1});cut3Turn(R,LX,LY-31,LY-25,()=>6,BR,{sp:1});const g=cut3Ras(30,42);cut3Turn(g,15,0,40,y=>y<14?5:y<34?5+Math.sin((y-14)/20*3.14)*5:5,cut3Rmp('#c8d0cc','#e6e8dc','#ffffff'),{a:.3,sp:1});for(let y=0;y<42;y++)for(let x=0;x<30;x++){const o=(y*30+x)*4;if(g.D[o+3])R.mix(LX-15+x,LY-71+y,[g.D[o],g.D[o+1],g.D[o+2]],g.D[o+3]/255);}}
    yield;
    // the floor: every board shining; the window lies on it
    for(let y=FY;y<H;y++)for(let x=X0;x<X1;x++){const d=(y-FY)/(H-FY),z=Math.pow(d,.76)*5,row=Math.floor(z),fr=z%1;let v=.42+(cut3Vn((x+row*131)/62,y/2)-.5)*.26-(fr<.06?.26:0)-((((x-420)/(1+d*.9)+row*77)%150+150)%150<1.5?.22:0);const u=(x-(486-d*120))/(62+d*44),w=(d-.06)/.62;if(Math.abs(u)<1&&w>0&&w<1&&Math.abs(u)>.05&&Math.abs(w-.5)>.03)v+=.34;v+=Math.max(0,.2-d*.6);R.set(x,y,R.q(FL,cut3Cl(v,0,.99),x,y,.8));}
    for(let y=-34;y<=34;y++)for(let x=-108;x<=108;x++){const q=Math.hypot(x/108,y/34);if(q<1){const k=Math.floor(q*8),c=[[176,86,84],[222,206,176],[104,128,150],[222,206,176],[150,72,84],[206,176,120],[104,128,150],[222,206,176]][k];R.set(390+x,456+y,cut3Mix(c,[60,34,26],(q*8%1<.16?.4:0)+cut3Hn(x>>1,y)*.16+(y>26?.16:0)));}}   // a rag rug
    yield;
    // the bed: iron, painted once; the quilt pulled tight; the pillow plumped; a rag doll, set straight
    const bx0=212,bx1=398,by=250;for(let x=bx0-4;x<bx1+18;x++)for(let j=0;j<10;j++)R.mix(x,FY+18+j,[34,18,12],.42*(1-j/10));
    const rod=(a,b,c,d,w)=>cut3Rod(R,a,b,c,d,w,w,IR,-.5,-.6);rod(bx0,by-66,bx0,FY+20,3.4);rod(bx0+30,by-78,bx0+30,by+10,2.2);rod(bx0,by-66,bx0+30,by-78,2.6);rod(bx0+10,by-68,bx0+10,by+4,1.6);rod(bx0+20,by-72,bx0+20,by+4,1.6);
    for(let y=by;y<FY+4;y++)for(let x=bx0+6;x<bx1;x++){const top=by+4+Math.max(0,(x-bx0-50)*.03);if(y<top)continue;const d=y-top,over=d<30,e=over?0:1;const a=Math.floor((x-bx0+(over?d*.7:0))/19),b=Math.floor(over?d/10:3+(d-30)/19);let v=over?.74:.5;v+=((a+b)&1?.12:-.1)+(cut3Vn(x/5,y/5)-.5)*.08;if(e&&d-30<2)v-=.24;if(d>86)v-=.2;let c=R.q(QL,cut3Cl(v,0,.99),x,y,.5);if((a*3+b*5)%7===2)c=cut3Mix(c,[196,120,126],over?.42:.55);if(((x-bx0)%19===0||(over?d%10===0:(d-30)%19===0))&&cut3Hn(x,y)>.4)c=cut3Mix(c,[70,84,110],.35);if(d>90)c=[58,44,44];R.set(x,y,c);}
    cut3Ball(R,bx0+40,by-1,33,17,QL,-.2,-.7,(u,v)=>.2+(Math.abs(v)<.06&&Math.abs(u)>.6?-.16:0));for(let x=bx0+76;x<bx1-2;x++)R.box(x,by+1+Math.round((x-bx0-50)*.03),1,4,QL[(x&15)===0?3:5]);
    rod(bx1+2,by-14,bx1+2,FY+22,3.2);rod(bx1+14,by-24,bx1+14,FY+10,2.4);rod(bx1+2,by-14,bx1+14,by-24,2.2);cut3Ball(R,bx0,by-70,5,5,IR,-.4,-.6);cut3Ball(R,bx1+2,by-18,5,5,IR,-.4,-.6);
    {const x=bx0+66,y=by-2;R.box(x-5,y-14,11,13,[122,60,72]);R.box(x-5,y-14,2,13,[158,88,96]);R.box(x-7,y-2,5,8,[226,204,170]);R.box(x+3,y-2,5,8,[226,204,170]);R.box(x-9,y-12,4,8,[226,204,170]);R.box(x+6,y-12,4,8,[206,180,146]);cut3Ball(R,x,y-20,7,7,cut3Rmp('#7a5440','#c8a078','#ecd0a8','#fbe8c8'),-.4,-.5);for(let a=-6;a<=6;a++)R.box(x+a,y-28+Math.round(Math.abs(a)*.5),1,4+(Math.abs(a)>4?7:0),[120,58,34]);R.set(x-2,y-20,[40,26,24]);R.set(x+2,y-20,[40,26,24]);}   // (two stitches for eyes)
    yield;
    // the coat: navy, buttoned, brushed, for somebody of about nine. The hook is no higher than the bed's head
    const cx=594,cy=206;R.box(cx-13,cy-14,27,9,WS[4]);R.box(cx-13,cy-6,27,1,WS[0]);R.box(cx-1,cy-12,3,9,IR[1]);R.box(cx-1,cy-4,7,2,IR[1]);R.box(cx+4,cy-8,2,5,IR[1]);
    for(let y=0;y<104;y++){const u=y/104,hw=y<12?7+y*1.35:23.2+u*6;for(let x=-Math.floor(hw);x<=hw;x++){const f=x/hw,arm=Math.abs(f)>.64&&y>10&&y<84;let v=.46-f*.22+Math.sin(x*.4+y*.02)*.06+(cut3Hn((cx+x)>>1,cy+y)-.5)*.1;if(y>84&&Math.abs(f)>.84)continue;if(arm&&Math.abs(Math.abs(f)-.66)<.05)v-=.3;if(Math.abs(x)<1&&y>14)v-=.26;if(y<13&&Math.abs(x)<7)v+=.2-Math.abs(x)*.02;if(arm&&y>76)v+=.16;if(y>58&&y<61&&Math.abs(x)>4&&Math.abs(x)<15)v-=.24;if(Math.floor(hw)-Math.abs(x)<1||y>102||arm&&y>82)v=0;R.mix(cx+x+6,cy+y+4,[40,40,50],.2);R.set(cx+x,cy+y,NV[cut3Cl(Math.floor(v*6+CUT3_BAY[(y&3)*4+(x&3)]*.5),0,5)]);}}
    for(let i=0;i<4;i++)for(const s of [-5,5]){R.box(cx+s-1,cy+22+i*15,3,3,[204,166,92]);R.set(cx+s-1,cy+22+i*15,[250,226,150]);}
    // the jambs we are looking in between: hers, dark, with the day at our backs
    cut3Boards(R,0,0,X0,H,JB,49,(x)=>-.12+(x>X0-20?(x>X0-4?.44:x>X0-7?-.4:.12):0));cut3Boards(R,X1,0,W,H,JB,49,(x)=>-.12+(x<X1+20?(x<X1+4?.36:x<X1+7?-.4:.12):0));
    yield;const F=cut3AgBack('day');
    return [{p:1,c:R.done()},{p:1,draw(g,t){const f=cut3Flick(t);cut3Flame(g,508,wy1-21,11,t,0);const G=g.createRadialGradient(508,wy1-26,0,508,wy1-26,44);G.addColorStop(0,`rgba(255,206,120,${(.5*f).toFixed(3)})`);G.addColorStop(1,'rgba(255,170,80,0)');g.save();g.globalCompositeOperation='lighter';g.fillStyle=G;g.fillRect(460,150,96,96);g.restore();}},{p:1.3,c:F,x:-8,y:-6}];}};

// ---- the lamp in your window, the night it runs dry
// a saucer under it, full to the lip with what has wept out of the seam; and the ring where the sill has drunk it
function cut3Saucer(R,X,Y,w){const C=w?cut3Rmp('#4a3a30','#8a7660','#c4b090','#ecdcb8','#fff6dc'):cut3Rmp('#0a0c16','#161b2a','#262e42','#3a455e','#56647e'),O=w?cut3Rmp('#2a1206','#5c2c0c','#98541a','#d08a30','#ffd070'):cut3Rmp('#04050a','#0a0d16','#121826','#22304a','#5a7096');
  for(let y=-20;y<=24;y++)for(let x=-96;x<=96;x++){const d=Math.hypot(x/94,(y-3)/19)+(cut3Vn((X+x)/9,(Y+y)/4)-.5)*.16;if(d<1)R.mix(X+x,Y+y,w?[60,30,14]:[4,5,10],d>.86?.5:.34);}
  for(let y=-15;y<=17;y++)for(let x=-68;x<=68;x++){const a=Math.hypot(x/68,y/13),b=Math.hypot(x/68,(y-4)/13),i=Math.hypot(x/58,(y+1)/9.4);if(a>1&&b>1)continue;if(a>1){R.set(X+x,Y+y,R.q(C,cut3Cl(.36-x/300-(b>.95?.3:0),0,.99),x,y,.6));continue;}if(i<1){const g=Math.abs(x+26+y*1.6)<5&&y<-1||Math.abs(x-12)<2&&y>3;R.set(X+x,Y+y,g?O[4]:R.q(O,cut3Cl(.34+(1-i)*.16-x/260+(i>.93?.34:0),0,.99),x,y,.8));}else R.set(X+x,Y+y,R.q(C,cut3Cl(.7-x/260+(y<0?.1:-.06)+(a>.965?.2:0),0,.99),x,y,.6));}}
// w.w: {t0: it begins, blue: the bead goes blue, out: it goes out}. After that there is the stove, somewhere behind you, and what the moon gives
function cut3BeadDraw(g,t,C,w){const A=CUT3.wides.lamp_low.A,{W,H,x:LX,y:LY}=CUT3_LP,q=w.w||{},wy=LY-104,T=C.t,bl=q.blue===undefined?0:cut3Cl((T-q.blue)/.5,0,1),on=q.out!==undefined&&T>=q.out?0:1,gt=on*(1-bl*.35)*(.9+.1*Math.sin(t*8)*(bl?1.6:1)*(Math.sin(t*3.1)>.2?1:.3)),Ls=[];
  if(on){Ls.push([LX,wy-6,(176-96*bl)*gt,(.86-.5*bl)*gt]);if(bl<.6)Ls.push([LX,LY+14,90*gt,.5*(1-bl)*gt]);}
  const HB=cut3Buf('h',W,H),CB=cut3Buf('c',W,H);HB.g.clearRect(0,0,W,H);HB.g.drawImage(A.warm,0,0);CB.g.clearRect(0,0,W,H);CB.g.drawImage(A.cool,0,0);cut3Lit(g,CB,HB,W,H,Ls);
  g.save();g.globalCompositeOperation='lighter';{const f=.8+.2*Math.sin(t*2.3)*Math.sin(t*5.1),G=g.createRadialGradient(800,470,0,800,470,620);G.addColorStop(0,`rgba(196,44,14,${(.34*f).toFixed(3)})`);G.addColorStop(.5,`rgba(130,24,10,${(.13*f).toFixed(3)})`);G.addColorStop(1,'rgba(80,10,4,0)');g.fillStyle=G;g.fillRect(0,0,W,H);}
  if(on){const c=bl>.5?'90,140,255':'255,180,90',G=g.createRadialGradient(LX,wy-6,0,LX,wy-6,54);G.addColorStop(0,`rgba(${c},${(.4*gt).toFixed(3)})`);G.addColorStop(1,`rgba(${c},0)`);g.fillStyle=G;g.fillRect(LX-60,wy-66,120,120);}g.restore();
  if(on){const h=bl>.5?8:12,P=bl>.5?['#1c3690','#4a7ae8','#c4dcff']:['#c8501a','#ffb040','#fff4c4'];for(let j=0;j<h;j++){const u=j/h,k=(bl>.5?4.4:4)*Math.sin(Math.pow(u,.6)*3.14)*(1-.2*u);for(let i=-Math.ceil(k);i<=k;i++){const e=Math.abs(i)/(k+.01);cut3P(g,LX+i,wy+1-j,1,1,P[e>.72?0:e>.36?1:2]);}}}
  g.drawImage(A.glass,LX-45,wy-110);
  if(!on){const a=T-q.out;for(let i=0;i<90;i++){const u=i/90;if(u*230>a*92)break;const y=wy-6-i*2.5,x=LX+Math.sin(u*8-t*1.3)*u*11+Math.sin(u*19-t*2.1)*u*3,k=(1-u)*.6*Math.min(1,a*3)*cut3Cl(1.6-(a-2.4)*.5,0,1);cut3P(g,Math.round(x),Math.round(y),u<.25?1:2,2,`rgba(176,186,204,${k.toFixed(2)})`);}}}
CUT3.wides.lamp_low={w:760,h:560,rest:{x:384,y:262,z:1.5},tall:{x:372,y:270,z:1.5},vig:.85,make:()=>cut3LampMake('lamp_low')};

// ---- the window, from the bed, with the curtain drawn. w.w: {t0: a light begins to come up behind it, tap: the finger}
const CUT3_FN=[[104,250,9],[92,196,9],[66,140,8.4],[46,88,7.2],[36,48,6],[38,18,2]];   // its finger, joint by joint: x, y, how thick
const CUT3_CT={x0:214,x1:560,y0:36,y1:330,a:y=>404+Math.sin(y*.031)*3-(y>240?(y-240)*.05:0),b:y=>441+Math.sin(y*.027+1.4)*4+(y>200?(y-200)*.07:0)};   // the window, and the gap between the two curtains
CUT3.wides.curtain={w:760,h:560,rest:{x:404,y:266,z:1},tall:{x:418,y:300,z:1},vig:.8,*make(){const W=760,H=560,B=CUT3_CT,A={};
    for(const m of ['cool','warm']){const w=m==='warm',R=cut3Ras(W,H),PL=w?cut3Rmp('#160a08','#2c140c','#4a2412','#74401e','#a0602e','#cc8a48'):cut3Rmp('#040409','#07070f','#0b0c17','#101221','#161a2c','#1d2338'),PN=w?cut3Rmp('#2a160c','#56341c','#8a5c34','#bc8a52','#e8bc7c','#ffe0a4'):cut3Rmp('#08090f','#0d0f18','#131724','#1b2131','#262e42','#323c54'),CR=w?cut3Rmp('#5c2408','#923e0c','#c46616','#e8902a','#fcb84a','#ffd878','#fff0b4'):cut3Rmp('#05050b','#090a13','#0e101b','#141826','#1b2133','#242c42');
      for(let y=0;y<H;y++)for(let x=0;x<W;x++){   // the wall, its paper; under the sill, boards
        if(y>=B.y1+24){let v=.36+(cut3Vn(x/3,y/40)-.5)*.3;if(((x+20)%58)<2)v-=.24;if(y<B.y1+30)v-=.3;R.set(x,y,R.q(PL,cut3Cl(v,0,.99),x,y,.7));continue;}
        let v=.4+(cut3Fbm(x/24,y/24,2)-.5)*.3;if(((x+4)%26)<2)v-=.14;if(((x%26)-13)**2+(((y+((x/26|0)&1)*17)%34)-17)**2<9)v+=.16;R.set(x,y,R.q(PL,cut3Cl(v,0,.99),x,y,.7));}
      yield;
      for(let y=B.y0-16;y<B.y1;y++)for(let x=B.x0-16;x<B.x1+16;x++){const e=Math.max(B.x0-x,x-B.x1+1,B.y0-y);if(e<=0)continue;let v=.5+(cut3Vn(x/3,y/18)-.5)*.2+(e>14?-.4:e>12?.16:e<3?.26:0);R.set(x,y,R.q(PN,cut3Cl(v,0,.99),x,y,.5));}
      for(let y=B.y1;y<B.y1+24;y++)for(let x=B.x0-34;x<B.x1+34;x++){const d=y-B.y1;let v=.72-d/50+(cut3Vn(x/40,y/1.8)-.5)*.3-(d<2?.3:0)+(d>16?.1:0)-(d>21?.5:0);R.set(x,y,R.q(PN,cut3Cl(v,0,.99),x,y,.6));}
      // the curtains: the folds of them; and when the light is behind them, the bars of the window show through
      for(let y=B.y0-10;y<B.y1+12;y++)for(let x=B.x0-20;x<B.x1+20;x++){const a=B.a(y),b=B.b(y);if(x>a&&x<b){if(y>=B.y0&&y<B.y1-4)R.D[(y*W+x)*4+3]=0;continue;}const L=x<=a,d=L?a-x:x-b,hem=y>B.y1+3;const ph=(L?x*.31+Math.sin(y*.013+x*.01)*1.2:x*.29-Math.sin(y*.012+x*.012)*1.3),f=Math.pow(Math.sin(ph)*.5+.5,1.3);let v=w?.34+f*.4:.14+f*.6;if(y<B.y0+6)v-=.16;
        if(w){if(Math.abs(x-387)<8&&y>B.y0)v-=.26;if(Math.abs(y-182)<6&&x>B.x0&&x<B.x1)v-=.24;if(x<B.x0||x>B.x1||y<B.y0)v-=.36;}if(d<5)v+=w?.4:.12;else if(d<7)v-=.2;if(hem)v-=y===Math.round(B.y1+4)?.3:.04;if(((x+y)&7)===0)v-=.05;R.set(x,y,R.q(CR,cut3Cl(v,0,.99),x,y,.6));}
      for(let x=B.x0-40;x<B.x1+40;x++)for(let j=0;j<6;j++)R.set(x,B.y0-14+j,PN[j<1?4:j<3?3:j<5?1:0]);for(let x=B.x0-14;x<B.x1+16;x+=19)for(let j=-5;j<=5;j++)for(const s of [-4,4])R.set(x+s+(Math.abs(j)>3?-Math.sign(s):0),B.y0-11+j,PN[j<0?4:1]);
      // the lamp, on the sill, out: only its shape
      {const X=492,Y=B.y1+13,K=w?cut3Rmp('#0c0604','#180c06','#26140a','#4a2a12','#8a5420'):cut3Rmp('#04050a','#080a12','#0d101c','#151a2a','#222a40');cut3Turn(R,X,Y-10,Y,y=>y<3?17:20+y*.2,K,{lx:-1});cut3Turn(R,X,Y-40,Y-10,y=>19*Math.sqrt(Math.max(.05,1-((y-15)/16)**2)),K,{lx:-1});cut3Turn(R,X,Y-50,Y-40,()=>9,K,{lx:-1});const g=cut3Ras(44,70);cut3Turn(g,22,0,66,y=>y<22?7:y<54?7+Math.sin((y-22)/32*3.14)*8:7,w?cut3Rmp('#6a3a14','#c88434','#ffd88c'):cut3Rmp('#10141f','#1c2334','#36425c'),{a:.26,sp:1});for(let y=0;y<70;y++)for(let x=0;x<44;x++){const o=(y*44+x)*4;if(g.D[o+3])R.mix(X-22+x,Y-116+y,[g.D[o],g.D[o+1],g.D[o+2]],g.D[o+3]/255);}}
      A[m]=R.done();yield;
      // outside; and a finger. Three bones and a knuckle, the light behind them
      const N=cut3Ras(70,H);for(let y=0;y<H;y++)for(let x=0;x<70;x++)N.set(x,y,w?cut3Mix([255,214,120],[214,112,30],cut3Cl(Math.abs(y-236)/190+cut3Hn(x>>1,y>>1)*.08,0,1)):cut3Mix([8,11,22],[16,20,36],y/H));A['out'+m]=N.done();
      const F=cut3Ras(200,260),BN=w?cut3Rmp('#1a0a04','#3a1e0c','#6a4220','#a87a42','#e8c888','#fff0c0'):cut3Rmp('#06070c','#0f1119','#1b1f2b','#2c3242','#444c60','#5c667c');
      for(const [a,b] of CUT3_FN.map((q,i,A)=>[q,A[i+1]]))if(b)cut3Rod(F,a[0],a[1],b[0]+(a[0]-b[0])*.1,b[1]+(a[1]-b[1])*.1,a[2]*.78,b[2]*.72,BN,-.8,-.2);for(const q of CUT3_FN.slice(1,-1))cut3Ball(F,q[0],q[1],q[2],q[2]*.86,BN,-.7,-.3);
      A['fin'+m]=F.done();yield;}
    {const c=cut3Mk(200,260),g=c.g;g.strokeStyle=g.fillStyle='#4a1606';g.lineCap='round';g.lineJoin='round';   // and the rest of its hand, which is only a shadow on the cloth
      const L=(p,w)=>{g.lineWidth=w;g.beginPath();p.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.stroke();for(const q of p){g.beginPath();g.arc(q[0],q[1],w*.68,0,7);g.fill();}};
      L(CUT3_FN.map(q=>[q[0]+2,q[1]]).slice(0,4),11);L([[116,196],[104,150],[84,140],[74,160]],10);L([[128,190],[126,146],[106,132],[94,150]],10);L([[140,192],[148,154],[130,138],[118,152]],9);L([[104,214],[74,206],[54,190]],9);L([[118,196],[150,262]],22);L([[134,192],[164,262]],16);A.hand=c;}
    A.bed=cut3Bed(cut3Rmp('#04050a','#080911','#0d0f1a','#141725','#1d2232','#2a3042'),cut3Rmp('#06060c','#0c0c17','#141524','#1f2133','#2c3046','#3c425a'));A.bedw=cut3Bed(cut3Rmp('#120806','#28120a','#4a2410','#7a4018','#b06a28','#e0a050'),cut3Rmp('#2a100a','#4e200e','#7c3c16','#ac6224','#dc9440','#ffcc78'));
    CUT3.wides.curtain.A=A;return [{p:1,draw:cut3CurtDraw},{p:1.12,draw(g,t,C,w){const k=cut3Curt(C,w);g.drawImage(A.bed,-70,-66);if(k.u>0){const HB=cut3Buf('h',900,560),b=HB.g;b.clearRect(0,0,900,560);const G=b.createRadialGradient(k.x+70,430,0,k.x+70,430,330);G.addColorStop(0,`rgba(255,255,255,${(.62*k.u).toFixed(3)})`);G.addColorStop(1,'rgba(255,255,255,0)');b.fillStyle=G;b.fillRect(0,0,900,560);b.globalCompositeOperation='source-in';b.drawImage(A.bedw,0,0);b.globalCompositeOperation='source-over';g.drawImage(HB,0,0,900,560,-70,-66,900,560);}}}];}};
// where the light is, behind it, and how much: it comes the way a lantern does, a step at a time
function cut3Curt(C,w){const q=w.w||{},T=q.t0===undefined?0:C.t-q.t0,u=cut3Cl(T/3.1,0,1),st=Math.sin(T*3.6);return {u:u*u*(3-2*u)*(.94+.06*Math.sin(C.t*9.1))*(1+st*.05*(1-u)),x:B0(u)+Math.sin(T*3.6*.5)*34*(1-u*.86),y:262+Math.abs(st)*7*(1-u)-u*36,T};function B0(u){return 330+u*92;}}
function cut3CurtDraw(g,t,C,w){const A=CUT3.wides.curtain.A,W=760,H=560,q=w.w||{},k=cut3Curt(C,w),HB=cut3Buf('h',900,560),CB=cut3Buf('c',W,H);
  // the finger: up into the gap, still; then once, on the glass
  const f=q.tap===undefined?-9:C.t-q.tap,up=f<-1.1?1:f<-.3?1-cut3E.io((f+1.1)/.8):0,hit=f>-.12&&f<.05?1:f>=.05&&f<.3?1-(f-.05)/.25:0;
  for(const [b,m] of [[HB.g,'warm'],[CB.g,'cool']]){b.clearRect(0,0,W,H);const hx=382-Math.round(hit*3),hy=128+Math.round(up*230)-Math.round(hit*2);b.drawImage(A['out'+m],390,0);if(f>-1.1)b.drawImage(A['fin'+m],hx,hy);b.drawImage(A[m],0,0);
    if(f>-1.1&&m==='warm'){b.save();b.beginPath();b.rect(CUT3_CT.x0,CUT3_CT.y0,CUT3_CT.a(200)-CUT3_CT.x0-2,CUT3_CT.y1-CUT3_CT.y0);b.rect(CUT3_CT.b(230)+5,CUT3_CT.y0,CUT3_CT.x1-CUT3_CT.b(230)-5,CUT3_CT.y1-CUT3_CT.y0);b.clip();b.globalCompositeOperation='multiply';b.globalAlpha=.72;b.drawImage(A.hand,hx+8,hy+3);b.restore();}}
  const Ls=k.u>0?[[k.x,k.y,80+190*k.u,Math.min(1,k.u*1.2)],[k.x,k.y+16,120+300*k.u,.42*k.u]]:[];cut3Lit(g,CB,HB,W,H,Ls);
  g.save();g.globalCompositeOperation='lighter';{const G=g.createRadialGradient(800,520,0,800,520,560);G.addColorStop(0,'rgba(170,36,12,.24)');G.addColorStop(1,'rgba(80,10,4,0)');g.fillStyle=G;g.fillRect(0,0,W,H);}
  if(k.u>0){const G=g.createRadialGradient(k.x,k.y,0,k.x,k.y,60+170*k.u);G.addColorStop(0,`rgba(255,196,96,${(.34*k.u).toFixed(3)})`);G.addColorStop(.5,`rgba(255,140,50,${(.13*k.u).toFixed(3)})`);G.addColorStop(1,'rgba(255,100,20,0)');g.fillStyle=G;g.fillRect(0,0,W,H);}g.restore();
  if(f>0&&f<.5)for(let i=0;i<10;i++){const a=i*.628,r=3+f*22;cut3P(g,Math.round(420+Math.cos(a)*r),Math.round(152+Math.sin(a)*r*.8),1,1,`rgba(255,244,214,${(.6*(1-f*2)).toFixed(2)})`);}}

// ---- the face. It is the hunt's own drawing of it (keep3.js), to the pixel, with a stand-in for the moment: the scene's last picture is the stare's first one
function cut3Glass(g,o){if(typeof kp3FaceDraw!=='function'){cut3P(g,0,0,VW,VH,'#000');return;}const K=KP3.f;KP3.f=Object.assign({ph:'cut',pt:9,t:0,T:70,cand:1,n:0,near:0,dx:0,dy:0,shk:0,crk:[],wet:0,L:[0,0],lidAt:[-9,-9],eye:[0,0],msg:'',msgT:0,blk:0,on:true,off:0},o);try{kp3FaceDraw(g);}finally{KP3.f=K;}}
CUT3.wides.glass={full(g,C,w){cut3Glass(g,(w.w||{}).f?w.w.f(C):{});},rest:{x:0,y:0,z:1},w:1,h:1,vig:0,make:()=>[]};

// ---- the same window, in the morning. The hill, and it on its post, its head down. o: {wax: what ran down the inside of the glass, burn: the lamp's still lit, corn: how far back the corn is}
function* cut3DawnMake(N,o){const W=760,H=560,R=cut3Ras(W,H),X0=230,X1=544,Y0=38,Y1=330,SK=cut3Rmp('#7a90bc','#93a4c6','#b2b2c8','#d2bcc2','#ecc6b4','#fad4a6','#ffe6b6'),GR=cut3Rmp('#3c3a1e','#58502a','#7c6c34','#a48c42','#ccb058','#f0d680'),PL=cut3Rmp('#1c1214','#30201c','#4a3228','#684a38','#8a664a','#ac8660'),PN=cut3Rmp('#2a1c18','#54382a','#86603f','#b88c5c','#e4bc84','#ffe6b0');
  const hy=x=>238+Math.pow((x-470)/130,2)*24;
  for(let y=Y0;y<Y1;y++)for(let x=X0;x<X1;x++){const h=hy(x);if(y<h){let c=R.q(SK,cut3Cl(.02+(y-Y0)/212*.98+(cut3Fbm(x/70,y/14,3)-.5)*.26+Math.max(0,1-Math.hypot((x-318)/150,(y-226)/80))*.3,0,.99),x,y,1);const s=Math.hypot(x-318,y-222);if(s<15)c=[255,250,224];else if(s<19)c=[255,238,186];R.set(x,y,c);}else R.set(x,y,R.q(GR,cut3Cl(.8-(y-h)/110+(cut3Vn(x/5,y/6)-.5)*.4-(x-318)/900+(y-h<3?.3:0),0,.99),x,y,.9));}
  for(let y=248;y<Y1;y++)for(let x=X0;x<X1;x++){const h=hy(x),v=250+cut3Vn(x/22,4)*5;if(y<v||y>=h)continue;const d=y-v;R.set(x,y,R.q(cut3Rmp('#8c8a90','#a89c90','#c0ac88','#d8c090','#eed6a0'),cut3Cl(.74-d/90+(cut3Vn(x/9,y/3)-.5)*.4+Math.max(0,1-Math.abs(x-318)/40)*.2,0,.99),x,y,1));}
  yield;
  // the town, away down to the left: a few roofs, and the smoke going straight up from every one
  for(const [x,y,w,c] of [[244,275,15,'#5a3a34'],[263,268,12,'#4a3a40'],[282,274,14,'#6a4438'],[302,266,10,'#503a3c']]){for(let j=0;j<7;j++)R.box(x,y-7+j,w,1,cut3Hx(c));for(let j=0;j<6;j++)R.box(x+4-j,y-13+j,w-8+j*2,1,cut3Hx(j?'#7a4e40':'#c08a68'));R.box(x+w-6,y-16,3,5,cut3Hx('#5a3c38'));R.box(x+3,y-3,2,3,[250,208,120]);}
  // the corn: a long way back. It stands along the foot of the sky, on the far side of the hill
  for(let x=X0;x<X1;x++){const h=hy(x);if(x<330)continue;const b=h-1+(x<410||x>524?0:0),n=5+cut3Hn(x>>1,3)*5;for(let j=0;j<n;j++)R.set(x,Math.round(b-j),j>n-2?[214,180,110]:(x+j)&1?[122,104,58]:[92,82,48]);}
  const out=R.done();yield;
  const F=cut3Ras(W,H);
  for(let y=0;y<H;y++)for(let x=0;x<W;x++){const e=Math.max(X0-x,x-X1+1,Y0-y);if(e<=0&&y<Y1){const mx=Math.abs(x-387),my=Math.abs(y-126);if(mx<6||my<6){const q=mx<6?mx:my;F.set(x,y,F.q(PN,cut3Cl(.36+(q<2?.12:0)+(q>4?(mx<6&&x<387||my<6&&y>126?.4:-.24):0),0,.99),x,y,.5));}continue;}
    if(e<16&&y<Y1){F.set(x,y,F.q(PN,cut3Cl(.4+(cut3Vn(x/3,y/18)-.5)*.2+(e<4?(x<X0?-.1:.36):0)-(e>13?.34:0),0,.99),x,y,.5));continue;}
    if(y>=Y1&&y<Y1+46){const d=y-Y1;let v=.86-d/90+(cut3Vn(x/46,y/1.7)-.5)*.34-Math.abs(x-360)/1100;if(d<2)v-=.3;if(d>38)v+=.1;if(d>43)v-=.5;F.set(x,y,F.q(PN,cut3Cl(v,0,.99),x,y,.6));continue;}
    if(y>=Y1+46){let v=.4+(cut3Vn(x/3,y/40)-.5)*.3-(y-Y1-46)/420;if(((x+20)%58)<2)v-=.24;if(y<Y1+54)v-=.3;F.set(x,y,F.q(PL,cut3Cl(v,0,.99),x,y,.7));continue;}
    let v=.46+(cut3Fbm(x/24,y/24,2)-.5)*.26-Math.abs(x-387)/1500;if(((x+4)%26)<2)v-=.12;if(((x%26)-13)**2+(((y+((x/26|0)&1)*17)%34)-17)**2<9)v+=.18;F.set(x,y,F.q(PL,cut3Cl(v,0,.99),x,y,.7));}
  yield;
  for(const [x0,s] of [[190,1],[584,-1]])for(let y=0;y<350;y++){const hw=26+Math.pow(Math.abs(y-250)/250,1.4)*40+(y>250?(y-250)*.1:0);for(let i=0;i<hw;i++){const x=x0+s*(i-22),f=Math.sin(i*.42+y*.012)*.5+.5;F.set(x,y,F.q(cut3Rmp('#4a2c24','#7a4c38','#ac7850','#dcae7c','#ffe0ac'),cut3Cl(.14+f*.56+(i>hw-5?.26:0)-(((i+y)%16)<1?.1:0),0,.99),x,y,.6));}}
  if(o.wax){const X=350,Y=76,c=cut3Rmp('#7c6440','#b89c68','#e2cc98','#fff2cc'),run=(x0,y0,y1,w0)=>{for(let y=y0;y<y1;y++){const u=(y-y0)/(y1-y0),w=w0*(u<.1?1.5:1-.4*u)+(u>.86&&y1<120?Math.sin((u-.86)/.14*3.14)*1.6:0),x=x0+Math.sin(y*.05)*1.6;for(let i=-Math.round(w)-1;i<=w+1;i++)F.set(x+i,y,c[i<-w?1:i>w?0:i<w*.1?3:2]);}};run(X,Y,121,2.2);run(X-6,Y+4,Y+22,1.4);run(X+6,Y+3,Y+14,1.2);for(let i=-9;i<=9;i++){const h=Math.round(3.4*Math.sqrt(1-(i/9.5)**2));for(let j=0;j<=h;j++)F.set(X+i,121-j,c[j===h?3:i>4?1:2]);}}   // cold, and on the inside
  {const X=o.lx||504,Y=Y1+18,BR=CUT3_BR.warm;for(let i=0;i<70;i++)F.box(X+8+i,Y-6+(i*.12|0),1,7,PN[1]);cut3Turn(F,X,Y-16,Y+2,y=>y<3?21:25+y*.14,BR,{sp:1});cut3Turn(F,X,Y-56,Y-15,y=>26*Math.sqrt(Math.max(.05,1-((y-20)/21.5)**2)),BR,{sp:1});cut3Turn(F,X,Y-68,Y-56,()=>12,BR,{sp:1});const g=cut3Ras(60,90);cut3Turn(g,30,0,84,y=>y<28?9:y<70?9+Math.sin((y-28)/42*3.14)*11:9,cut3Rmp('#8a7a6a','#d8c4a8','#fff4dc'),{a:.2,sp:1});for(let y=0;y<90;y++)for(let x=0;x<60;x++){const k=(y*60+x)*4;if(g.D[k+3])F.mix(X-30+x,Y-152+y,[g.D[k],g.D[k+1],g.D[k+2]],g.D[k+3]/255);}}
  const front=F.done();yield;
  let him=null;return [{p:.94,c:out},{p:.94,draw(g,t){if(!him){const c=cut3PostCv('S');if(c){const s=.56,k=cut3Mk(Math.ceil(c.width*s),Math.ceil(c.height*s));k.g.imageSmoothingEnabled=true;k.g.imageSmoothingQuality='high';k.g.drawImage(c,0,0,k.width,k.height);const e=k.g.getImageData(0,0,k.width,k.height),z=e.data;for(let i=0;i<z.length;i+=4){z[i+3]=z[i+3]>110?255:0;const lit=i%(k.width*4)<4||!z[i-1];z[i]=Math.min(255,z[i]*.86+(lit?90:14));z[i+1]=z[i+1]*.8+(lit?60:8);z[i+2]=z[i+2]*.82+(lit?30:12);}k.g.putImageData(e,0,0);him=k;}}
      if(him){for(let i=0;i<30;i++)cut3P(g,474+i,Math.round(240+i*.22),3,2,'rgba(40,34,20,.34)');g.drawImage(him,470-Math.round(him.width/2),242-him.height+2);}
      for(const [x,y] of [[253,258],[269,251],[290,257],[306,249]])for(let i=0;i<44;i++){const u=((t*.16+i/44)%1);cut3P(g,x+Math.round(Math.sin(u*5+x)*.8*u),Math.round(y-u*112),u>.5?2:1,2,`rgba(236,226,232,${(.62*(1-u)).toFixed(2)})`);}}},
    {p:1,c:front},{p:1,draw(g,t){if(!o.burn)return;const X=o.lx||504,y=Y1-52,f=cut3Flick(t);cut3Flame(g,X,y+2,17,t,0);const G=g.createRadialGradient(X,y-8,0,X,y-8,58);G.addColorStop(0,`rgba(255,206,130,${(.34*f).toFixed(3)})`);G.addColorStop(1,'rgba(255,180,90,0)');g.save();g.globalCompositeOperation='lighter';g.fillStyle=G;g.fillRect(X-60,y-70,120,120);g.restore();}}].concat(o.more?o.more():[]);}
CUT3.wides.dawn_glass={w:760,h:560,rest:{x:392,y:214,z:1},tall:{x:412,y:250,z:1},vig:.5,make:()=>cut3DawnMake('dawn_glass',{wax:1,lx:300})};

// ---- a door that has been shut all night, with the morning under it. o.chair: a chair wedged beneath its handle
function* cut3ShutMake(o){const W=760,H=560,R=cut3Ras(W,H),x0=292,x1=470,y0=70,y1=414,WL=cut3Rmp('#1c100b','#38200f','#58351b','#7a4e28','#a0703c','#c8965a'),DR=o.chair?cut3Rmp('#1e0d0a','#401a12','#6a2c1c','#92452c','#b86a44','#dc9a6c'):cut3Rmp('#0c1a1a','#173030','#264c4a','#3a6c64','#5a9284','#8ec0ac'),IR=cut3Rmp('#100e14','#25222c','#454250','#7e7a88','#c8c4c8'),CH=cut3Rmp('#1a0c08','#3a1e10','#68401e','#9a6a34','#c89850','#f0cc84');
    cut3Boards(R,0,0,W,y1,WL,64,(x,y)=>-.06-Math.abs(x-381)/1500+(y>y1-14?(y<y1-11?.26:.08):0)-(y>y1-3?.3:0));
    for(let y=y0-14;y<y1;y++)for(let x=x0-16;x<x1+16;x++){const e=Math.max(x0-x,x-x1+1,y0-y);if(e<=0)continue;R.set(x,y,R.q(WL,cut3Cl(.66+(cut3Vn(x/3,y/20)-.5)*.2-(e>13?.5:0)-(e<3?.3:0)+(e===12?.14:0),0,.99),x,y,.5));}yield;
    cut3Boards(R,x0,y0,x1,y1-5,DR,30,(x,y)=>{const d=Math.min(Math.abs(y-126),Math.abs(y-330));return (d<14?(d>12?-.3:d>10?.18:.1):0)+(y>y1-60?(y-y1+60)/300:0)-(x-x0<2||x1-x<3?.3:0);});
    for(const y of [126,330])for(let i=0;i<5;i++)R.box(x0+14+i*30,y-2,3,3,IR[i&1?2:3]);
    for(let x=x0;x<x1;x++){const h=cut3Hn(x>>2,8);R.set(x,y1-5,[250,206,140]);R.set(x,y1-4,[255,240,204]);R.set(x,y1-3,[255,250,230]);R.set(x,y1-2,[255,226,168]);R.set(x,y1-1,[214,150,84]);if(h>.5)R.mix(x,y1-6,[255,210,140],.4);}   // and it's day
    for(let y=y1;y<H;y++)for(let x=0;x<W;x++){const d=y-y1,z=Math.pow(d/146,.7)*4,row=Math.floor(z),u=(x-381)/(92+d*1.1);let v=.4+(cut3Vn((x+row*131)/60,y/2)-.5)*.28-(z%1<.07?.26:0)-((((x-381)/(1+d*.006)+row*77)%150+150)%150<1.5?.2:0)-Math.abs(x-381)/1700;if(Math.abs(u)<1)v+=(1-Math.abs(u)*.3)*Math.max(0,1-d/92)*.62;R.set(x,y,R.q(WL,cut3Cl(v,0,.99),x,y,.8));}
    yield;const kx=o.chair?x0+34:x1-34,ky=246;
    for(let j=-22;j<=22;j++)for(let i=-7;i<=7;i++)if(Math.abs(i)+Math.max(0,Math.abs(j)-17)<8)R.set(kx+i,ky+j,IR[Math.abs(i)>5||Math.abs(j)>20?0:i<-2?2:1]);cut3Ball(R,kx,ky-2,8,8,IR,-.5,-.6);R.box(kx-1,ky+11,3,6,IR[0]);
    R.box(o.chair?x0-10:x1-44,188,56,11,IR[0]);R.box(o.chair?x0-9:x1-43,189,54,4,IR[3]);R.box(o.chair?x0-9:x1-43,193,54,4,IR[2]);for(const i of [6,40])R.box((o.chair?x0-10:x1-44)+i,185,7,17,IR[1]);   // the bolt, across
    if(o.chair){const c=(a,b,d,e,w)=>cut3Rod(R,a,b,d,e,w,w,CH,-.6,-.5),X=kx+4;for(let j=0;j<26;j++)for(let i=-64;i<=64;i++)if((i/64)**2+((j-13)/13)**2<1)R.mix(X+i+10,y1+26+j,[20,8,4],.42);
      c(X-34,ky+20,X-40,y1+34,4.6);c(X+34,ky+20,X+40,y1+34,4.6);for(let i=-35;i<=35;i++)for(let j=0;j<12;j++)R.set(X+i,ky+13+j-Math.round(3*Math.cos(i/35*1.5)),CH[j<1||j>10?0:j<3?5:j<6?4:3]);for(const y of [ky+44,ky+66])for(let i=-34;i<=34;i++)for(let j=0;j<8;j++)R.set(X+i,y+j-Math.round(2*Math.cos(i/34*1.5)),CH[j<1||j>6?0:j<3?4:3]);
      for(let j=0;j<30;j++){const w=40+j*.5;for(let i=-Math.floor(w);i<=w;i++){const q=j<2||j>27||w-Math.abs(i)<2;R.set(X+i,ky+92+j,q?CH[j>27?0:4]:R.q(cut3Rmp('#5a3c1c','#8c662e','#bc9448','#dcbc70'),cut3Cl(.46+(((i+80)%10<5)!==(j%8<4)?.2:-.1)+(j<8?.12:0),0,.99),X+i,ky+j,.5));}}   // a rush seat
      for(let i=-54;i<=54;i++)for(let j=0;j<7;j++)R.set(X+i,ky+122+j,CH[j<1||j>5?0:j<3?4:2]);c(X-52,ky+126,X-50,y1+22,5.4);c(X+52,ky+126,X+50,y1+22,5.4);c(X-50,ky+158,X+50,ky+158,3);}
    return [{p:1,c:R.done()},{p:1,draw(g,t){const G=g.createRadialGradient(381,y1+4,0,381,y1+4,190);G.addColorStop(0,'rgba(255,214,150,.3)');G.addColorStop(1,'rgba(255,190,110,0)');g.save();g.globalCompositeOperation='lighter';g.fillStyle=G;g.fillRect(180,y1-190,400,340);g.restore();for(let i=0;i<16;i++){const u=(t*.03+cut3Hn(i,3))%1;cut3P(g,Math.round(290+cut3Hn(i,1)*190+Math.sin(t*.5+i)*7),Math.round(y1+20-u*150),1,1,`rgba(255,236,190,${(.5*Math.sin(u*3.14)).toFixed(2)})`);}}}];}
CUT3.wides.front_shut={w:760,h:560,rest:{x:381,y:292,z:1},tall:{x:381,y:300,z:1.2},vig:.5,make:()=>cut3ShutMake({chair:1})};
CUT3.wides.back_morn={w:760,h:560,rest:{x:381,y:292,z:1},tall:{x:381,y:300,z:1.2},vig:.5,make:()=>cut3ShutMake({})};

// ---- his hat. A farmer's straw, and a band that was red
const CUT3_ST=()=>cut3Rmp('#3a2410','#6a4a20','#9c7432','#c89c4a','#e8c674','#fbe6a4'),CUT3_BA=()=>cut3Rmp('#5c2c2c','#8c4844','#b4706a','#d2948a','#e8b4a6');
// on the table, set down on its crown, brim up, the way you're meant to; the lamp behind it still burning in the day
CUT3.wides.hat_table={w:760,h:560,rest:{x:384,y:268,z:1},tall:{x:372,y:280,z:1},vig:.5,*make(){const W=760,H=560,R=cut3Ras(W,H),X=366,B=286,S=CUT3_ST(),BA=CUT3_BA(),WD=cut3Rmp('#2a150c','#4a2a15','#6e4522','#966634','#bc8c50','#e0b87c','#f8dcac'),WP=cut3Rmp('#1a1212','#2c1f1c','#42302a','#5c463a','#7a604c');
    for(let y=0;y<340;y++)for(let x=0;x<W;x++){let v=.36+(cut3Fbm(x/110,y/90,2)-.5)*.16-(x%58<2?.05:0)+Math.max(0,1-Math.hypot((x-560)/230,(y-150)/170))*.5;R.set(x,y,R.q(WP,cut3Cl(v,0,.99),x,y,1));}   // the room behind, soft: only light and dark
    for(let y=40;y<232;y++)for(let x=476;x<664;x++){const e=Math.min(x-476,663-x,y-40,231-y),m=Math.min(Math.abs(x-570),Math.abs(y-112)),q=(y-40)/190;let c=e<10||m<4?[122,92,68]:cut3Mix([196,196,214],[255,226,178],q);if(e<=1||m===4)c=cut3Mix(c,[60,40,34],.4);if(e>=10&&q>.74&&m>=4)c=cut3Mix(c,[142,136,86],Math.min(1,(q-.74)*9));R.set(x,y,c);}
    for(let y=232;y<246;y++)for(let x=462;x<678;x++)R.set(x,y,y<236?[214,176,122]:y>243?[60,38,28]:[150,112,76]);
    {const LX=622,LY=233,BR=CUT3_BR.warm;cut3Turn(R,LX,LY-5,LY,()=>12,BR,{sp:1});cut3Turn(R,LX,LY-26,LY-5,y=>14*Math.sqrt(Math.max(.05,1-((y-10)/11)**2)),BR,{sp:1});cut3Turn(R,LX,LY-32,LY-26,()=>7,BR,{sp:1});for(let y=0;y<44;y++){const w=y<15?5:y<36?5+Math.sin((y-15)/21*3.14)*6:5;for(const s of [-1,1])R.mix(LX+s*Math.round(w),LY-76+y,[255,244,214],.7);}}
    yield;
    for(let y=332;y<H;y++)for(let x=0;x<W;x++){const d=(y-332)/228,z=Math.pow(d,.72)*5,row=Math.floor(z),lt=Math.max(0,1-Math.hypot((x-590)/420,(y-332)/190));let v=.36+(cut3Vn((x+row*171)/74,y/2)-.5)*.3-(z%1<.05?.3:0)+lt*.4+(y<336?.24:0);const sh=((x-X+46)/150)**2+((y-404)/24)**2;if(sh<1)v-=.36*Math.min(1,(1-sh)*3);R.set(x,y,R.q(WD,cut3Cl(v,0,.99),x,y,.8));}
    yield;
    const straw=(u,k,ln)=>.5+((((u+400)>>1)+(ln&1)*2)%4<2?.09:-.07)+k;
    // the crown: its flat top is what it stands on
    for(let y=B-4;y<=396;y++){const q=(y-B)/(396-B),hw=q>.8?92-Math.pow((q-.8)/.2,2.6)*34:106-q*17;for(let x=-Math.floor(hw);x<=hw;x++){const f=x/hw,dip=Math.round(9*Math.sqrt(Math.max(0,1-f*f))),yy=y+dip,ln=Math.floor((y-B)/7),bd=y>B+7&&y<B+34;let v=.64+f*.3-Math.pow(Math.abs(f),4)*.42-(q>.86?(q-.86)*2.6:0)+(y<B+8?-.2:0);if(bd){v+=(y===B+8?-.2:0)+(y===B+33?-.26:0)+(cut3Hn((x+200)>>1,y)-.5)*.12;R.set(X+x,yy,R.q(BA,cut3Cl(v,0,.99),x,y,.7));}else{v+=((x+y*2+400)%9<5?.05:-.06)-((y-B)%7<1?.2:0);R.set(X+x,yy,R.q(S,cut3Cl(v-(Math.floor(hw)-Math.abs(x)<1?.5:0),0,.99),x,y,.8));}}}
    for(let i=0;i<13;i++){R.set(X-44-i*.4,B+36+i+8,BA[i&1?1:2]);R.set(X-43-i*.4,B+36+i+8,BA[2]);R.set(X-38+i*.3,B+36+i*.8+8,BA[1]);}R.box(X-46,B+22,9,16,BA[1]);R.box(X-45,B+23,7,14,BA[3]);   // the knot, and its ends
    // the brim, a wide flat ring, and down inside
    for(let y=-40;y<=40;y++)for(let x=-190;x<=190;x++){const wob=(cut3Vn((Math.atan2(y*4.6,x)+4)*3,3)-.5)*.06,d=Math.hypot(x/182,(y-Math.pow(x/182,2)*-7)/33)+wob;if(d>1)continue;const i=Math.hypot(x/100,(y+1)/17.6),ln=Math.floor(d*13);if(i<1){const w=y<0&&i>.5;let v=w?.42+x/420:.1+(1-i)*.04;R.set(X+x,B+y,w&&i>.8?R.q(BA,cut3Cl(.36+x/400,0,.99),x,y,.6):R.q(S,cut3Cl(v,0,.99),x,y,.8));continue;}
        let v=.6+x/560-(y/33)*.1+((d*13)%1<.16?-.18:0)+(((Math.floor(Math.atan2(y*5,x)*30)+ln)&1)?.07:-.05);if(d>.955)v+=y>0?-.34:.26;if(i<1.06)v+=y>0?.24:-.2;R.set(X+x,B+y,R.q(S,cut3Cl(v,0,.99),x,y,.8));}
    for(const [a,b,c,d] of [[-176,12,-204,4],[-120,31,-140,44],[150,18,176,30],[60,-32,74,-46]])cut3Rod(R,X+a,B+b,X+c,B+d,1.2,.5,S,-.5,-.5);   // straws that have come loose
    cut3Rod(R,182,432,250,446,1.4,.8,S,-.5,-.6);cut3Rod(R,238,452,206,464,1.2,.8,S,-.5,-.6);   // and two on the table, out of a sleeve
    return [{p:1,c:R.done()},{p:1,draw(g,t){const f=cut3Flick(t);cut3Flame(g,622,204,9,t,0);const G=g.createRadialGradient(622,196,0,622,196,42);G.addColorStop(0,`rgba(255,210,130,${(.42*f).toFixed(3)})`);G.addColorStop(1,'rgba(255,180,90,0)');g.save();g.globalCompositeOperation='lighter';g.fillStyle=G;g.fillRect(578,150,90,90);g.restore();}}];}};
// turned over, in your two hands: inside the band, in ink
const CUT3_EH=['11110000100010000','10000000100010000','10000000100010000','11100000111110000','10000000100010000','10000000100010000','11110010100010010'];
CUT3.wides.hat_in={w:760,h:560,rest:{x:380,y:262,z:1},tall:{x:380,y:280,z:1},vig:.55,*make(){const W=760,H=560,R=cut3Ras(W,H),X=380,Y=300,S=CUT3_ST(),BA=cut3Rmp('#5a4028','#86643e','#b08c58','#d0b07c','#e8d0a0','#f8ecc8'),WD=cut3Rmp('#1c0e08','#341c0e','#523018','#744a26','#986a3a'),SK=(typeof lookRamp==='function'?lookRamp(S_look().skin):null)||[[90,52,38],[150,96,68],[196,138,102],[228,180,142],[244,212,180]];
    for(let y=0;y<H;y++)for(let x=0;x<W;x++){let v=.42+(cut3Vn(x/70,y/2)-.5)*.34-(y%112<3?.3:0);v-=Math.max(0,1-Math.hypot((x-X)/390,(y-Y-20)/300))*.36;R.set(x,y,R.q(WD,cut3Cl(v,0,.99),x,y,.8));}yield;
    for(let y=-250;y<=250;y++)for(let x=-330;x<=330;x++){const a=Math.atan2(y*1.3,x),o=Math.hypot(x/318,y/242)+(cut3Vn((a+4)*3,9)-.5)*.03;if(o>1)continue;const q=Math.hypot(x/196,(y+4)/150);
      if(q>=1){const n=o*16,ln=Math.floor(n);let v=.56-x/1500-y/900+(n%1<.13?-.2:0)+(((Math.floor(a*44)+ln)&1)?.07:-.05)-(q<1.05?.24:0);if(o>.965)v-=.3;R.set(X+x,Y+y,R.q(S,cut3Cl(v,0,.99),x,y,.8));continue;}
      const b=Math.hypot(x/160,(y-16)/112);if(b>=1){let v=.5-y/420+(cut3Vn(x/6,y/6)-.5)*.16+(q>.97?.2:0)-(b<1.03?.4:0)-(y>40?.12:0);if(Math.abs(q-.955)<.007&&(Math.floor(a*60)&1))v-=.4;R.set(X+x,Y+y,R.q(BA,cut3Cl(v,0,.99),x,y,.6));continue;}   // the band, inside: cloth, stitched, gone soft with one man's head
      const f=Math.hypot(x/104,(y-34)/72);if(f>=1){let v=.3-y/600+x/1400+((b*9)%1<.16?-.14:0)+((Math.floor(a*34)&1)?.04:-.04);R.set(X+x,Y+y,R.q(S,cut3Cl(v,0,.99),x,y,.8));}else{const n=f*7;R.set(X+x,Y+y,R.q(S,cut3Cl(.24+(1-f)*.05-y/900+(n%1<.18?-.14:0)+((Math.floor(a*30)+Math.floor(n))&1?.04:-.03),0,.99),x,y,.8));}}
    yield;
    // E.H. The ink has gone brown and run a little into the weave
    for(let j=0;j<7;j++)for(let i=0;i<17;i++)if(CUT3_EH[j][i]==='1')for(let b=0;b<4;b++)for(let a=0;a<4;a++){const x=X-32+i*4+a,y=Y-137+j*4+b+Math.round(Math.pow((i-8)/8,2)*3);R.mix(x,y,[44,22,20],.9-cut3Hn(x,y)*.22);if(cut3Hn(x+3,y)>.8)R.mix(x+(a>1?1:-1),y+1,[70,40,30],.4);}
    // your thumbs on the brim
    for(const s of [-1,1]){cut3Flesh(R,[[X+s*420,560,64],[X+s*344,410,44],[X+s*306,378,29],[X+s*264,352,21],[X+s*228,336,15]],SK,-.5,-.75);for(let j=-7;j<=7;j++)for(let i=-9;i<=9;i++)if((i/9)**2+(j/6.4)**2<1)R.mix(X+s*(230+i),332+Math.round(i*.4)+j,[255,232,214],j<-2?.55:(i/9)**2+(j/6.4)**2>.72?.08:.3);}
    return [{p:1,c:R.done()}];}};
function S_look(){return (typeof S!=='undefined'&&S.look)||{skin:'#e0a882'};}
// and past the hat, out of the window, up the hill
CUT3.wides.hat_hill={w:760,h:560,rest:{x:404,y:240,z:1},tall:{x:404,y:250,z:1},vig:.45,make:()=>cut3DawnMake('hat_hill',{burn:1,lx:592,more(){const R=cut3Ras(420,200),S=cut3Rmp('#2a180c','#4e3216','#7c5626','#ac8038','#d8aa56','#fbe2a0'),BA=cut3Rmp('#3e1c1e','#6a3434','#9a5852','#cc8c80'),X=200;
    for(let y=0;y<102;y++){const q=y/102,hw=q<.26?88*Math.sqrt(1-Math.pow(1-q/.26,2))+20:106+q*10,m=Math.floor(hw);for(let x=-m;x<=m;x++){const f=x/hw,dp=Math.round((1-Math.sqrt(1-f*f*.98))*-9),yy=14+y+dp+(q<.26?-dp:0),bd=y>68&&y<96;let v=.32+f*.34+Math.max(0,1-q*6)*.4+(m-x<3?.4:0)-(x+m<2?.3:0)+(bd?(y===69||y===95?-.2:0):((x+y*2+600)%11<6?.05:-.06)-(y%8<1?.12:0));R.box(X+x,yy,1,2,R.q(bd?BA:S,cut3Cl(v,0,.99),x,y,.7));}}
    for(let y=-34;y<=40;y++)for(let x=-190;x<=190;x++){const d=Math.hypot(x/190,(y-(x/190)**2*-12)/34);if(d>1||y<4&&Math.abs(x)<116)continue;const n=d*12;let v=.36+x/560+(n%1<.16?-.14:0)+(((Math.floor(Math.atan2(y*5,x)*34)+Math.floor(n))&1)?.06:-.05)+(d>.95?(y<6?.4:-.3):0)-(y>10?.06:0);R.set(X+x,112+y,R.q(S,cut3Cl(v,0,.99),x,y,.8));}
    return [{p:1.25,c:R.done(),x:62,y:258}];}})};
// the hat as it lies on a table in the game's own size: for the play as well
function cut3HatArt(){let c=cut3HatArt.c;if(c)return c;c=cut3HatArt.c=cut3Mk(28,15);const g=c.g,P=(x,y,w,h,k)=>cut3P(g,x,y,w,h,k),D='#2a180c';P(6,0,16,15,D);P(2,1,24,6,D);P(0,2,28,4,D);P(7,12,14,2,D);
  P(7,1,14,1,'#e8c674');P(3,2,22,1,'#e8c674');P(1,3,26,2,'#dcb45c');P(3,5,22,1,'#c89c4a');P(1,3,5,1,'#fbe6a4');P(22,3,4,1,'#fbe6a4');P(5,5,14,1,'#e8c674');P(8,2,12,1,'#a86058');P(7,3,14,1,'#3a2414');P(9,4,10,1,'#5a3a1c');
  P(7,7,14,2,'#c8807a');P(7,7,5,2,'#e8b4a6');P(18,7,3,2,'#8c4844');P(7,9,14,4,'#c89c4a');P(7,9,5,4,'#f0d084');P(18,9,3,4,'#8a5e28');P(8,11,12,1,'#a87c38');P(8,13,12,1,'#7a5424');return c;}

// ---------------------------------------------------------------- the three of them, played
Object.assign(CUT3_SFX,{glug(){for(let i=0;i<7;i++)A.tone(150+i*16+Math.random()*24,.11,'sine',.13,{slide:240+i*20,delay:i*.19});},cap(){for(let i=0;i<4;i++)A.hiss(.09,.05,'bandpass',3200,{delay:i*.2,q:5});A.tone(900,.03,'square',.02,{delay:.84});},
  low1(){A.tone(73,2.6,'sine',.12,{a:.2,verb:true});A.tone(110,2.2,'triangle',.03,{a:.3,delay:.05});},snuffs(){A.hiss(.5,.05,'bandpass',800,{slide:240,a:.02});},grr(){for(let i=0;i<9;i++)A.tone(68+Math.random()*8,.2,'sawtooth',.07,{slide:58,delay:i*.15});A.hiss(1.4,.03,'lowpass',240,{a:.2});},tap1(){A.tone(2100,.03,'triangle',.16,{slide:1500});A.tone(620,.05,'sine',.1);},
  wag(){for(let i=0;i<3;i++)A.tone(130,.06,'triangle',.12,{slide:80,delay:i*.62});},hennow(){for(let i=0;i<5;i++)A.tone(i<4?450:560,i<4?.08:.3,'square',.018,{slide:i<4?400:430,delay:i*.17});}});
// things in the real farmhouse, wherever this year's rooms put them
const cut3In=(re,d)=>{const R=ROOMS.cabin,o=OBJ.find(q=>q.room==='cabin'&&!q.hide&&re.test(q.spr||''));return o?[o.x-R.ox,o.z-R.oz,o.spr]:d;};
const cut3Bd=()=>cut3In(/^in_bed/,[1.3,2.6]),cut3Tb=()=>cut3In(/^in_table/,[4.2,3.4]);
// in bed: the head on the pillow, and up out of the quilt as you sit. a.up 0 to 1
const cut3Abed=(g,x,y,t,C,a)=>{const d=a.draw,u=cut3E.io(cut3Cl(a.up||0,0,1)),k=y-42;g.save();g.beginPath();g.rect(x-26,k-60,52,60);g.clip();a.draw=null;a.sh=0;cut3Who(g,a,x,Math.round(k+25-u*13),C);a.draw=d;g.restore();if(u>.3){cut3P(g,x-10,k-1,20,1,'#1c120e');}};
// his table with the candle put away (it would be the one light in the room)
const cut3Bare=C=>{const T=cut3Tb();if(T[2]!=='in_table')return;for(const o of OBJ)if(o.room==='cabin'&&!o.hide&&o.spr==='in_table'){o.hide=true;C.save.out.push(o);}C.fx.push(Object.assign({t:0},cut3Tab,{x:T[0],z:T[1]}));};
const cut3Lamp3=(C,on)=>{if(typeof kp3S!=='function')return;const L=kp3S().lamp,o=L.lit;L.lit=on;(C.save.undo=C.save.undo||[]).push(()=>{L.lit=o;});};
// one lantern on a board, hers or yours; and the oil can, upright or tipped
const cut3Lan=(g,X,Y,on)=>{cut3P(g,X-3,Y-17,7,1,'#14100e');cut3P(g,X-4,Y-16,1,5,'#14100e');cut3P(g,X+4,Y-16,1,5,'#14100e');cut3P(g,X-4,Y-12,9,3,'#2a2018');cut3P(g,X-3,Y-12,7,1,'#6a5a48');cut3P(g,X-4,Y-9,9,7,'#14100e');cut3P(g,X-3,Y-9,7,7,on?'#ffb84a':'#4a505c');if(on)cut3P(g,X-1,Y-8,3,5,'#ffe9a8');else cut3P(g,X-3,Y-9,2,5,'#8a92a0');cut3P(g,X-5,Y-3,11,4,'#1a1410');cut3P(g,X-4,Y-2,9,2,'#5a4a3a');};
const cut3Can=(g,X,Y,tip)=>{if(!tip){cut3P(g,X-6,Y-13,12,14,'#1c120c');cut3P(g,X-5,Y-12,10,12,'#8a3a22');cut3P(g,X-5,Y-12,3,12,'#c4643c');cut3P(g,X-5,Y-8,10,3,'#e0c890');cut3P(g,X-3,Y-16,6,4,'#1c120c');cut3P(g,X-2,Y-15,4,3,'#a89c88');for(let i=0;i<7;i++)cut3P(g,X-6-i,Y-13-(i>>1),2,2,'#8a8478');return;}
  for(let j=0;j<14;j++)for(let i=0;i<12;i++){const x=Math.round(X+i*.82-j*.56),y=Math.round(Y+j*.82+i*.56);cut3P(g,x,y,2,2,i<1||i>10||j<1||j>12?'#1c120c':j>4&&j<8?'#e0c890':i<4?'#c4643c':'#8a3a22');}for(let i=0;i<8;i++)cut3P(g,X-1-i,Y+3+(i>>1),2,2,'#a89c88');};

// 14. Agnes fills the lantern, and tells you how to live
const CUT3_AGOIL=[cut3AgDoor].concat([{key:'oilt',x:2.5,z:.12,dz:.1,life:1e9,draw(g,X,Y,t,C){for(const i of [-17,14]){cut3P(g,X+i,Y-7,4,8,'#1c100a');cut3P(g,X+i+1,Y-7,1,7,'#8a6a48');}cut3P(g,X-20,Y-11,41,6,'#1c100a');cut3P(g,X-19,Y-10,39,3,'#b08a5c');cut3P(g,X-19,Y-10,39,1,'#d8b480');
    if(!C.pour){cut3Can(g,X+11,Y-9);cut3P(g,X-1,Y-14,9,2,'#4a4a52');cut3P(g,X,Y-13,7,2,'#9aa0a8');cut3P(g,X+2,Y-11,3,2,'#6a7078');}   // the can, the funnel
    if(C.onb)cut3Lan(g,X-10,Y-9,0);if(C.pour){cut3P(g,X-13,Y-31,7,2,'#4a4a52');cut3P(g,X-12,Y-30,5,2,'#9aa0a8');cut3P(g,X-10,Y-28,1,2,'#6a7078');const b=Math.sin(t*3)>0?0:1,cx=X-26,cy=Y-45+b;   // tipped, in her own hand
      for(let j=0;j<14;j++)for(let i=0;i<12;i++){const x=Math.round(cx+7-i*.82+j*.5),y=Math.round(cy+j*.74+i*.5);cut3P(g,x-6,y,2,2,i<1||i>10||j<1||j>12?'#1c120c':j>4&&j<8?'#e0c890':i<4?'#c4643c':'#8a3a22');}for(let i=0;i<7;i++)cut3P(g,cx+9+i,cy+8+(i>>1),2,2,'#a89c88');for(let i=0;i<4;i++)cut3P(g,X-9,Y-36+b+i*2,1,2,(Math.floor(t*14)+i)&1?'#f0c468':'#c88a2c');
      for(let i=0;i<9;i++){const y=Y-12-Math.round(i*1.9);cut3P(g,X-40+i,y,2,5,'#1c2a2a');cut3P(g,X-40+i,y+1,2,3,i<3?'#4c8a80':'#64a498');}cut3P(g,X-32,Y-32+b,5,5,'#3a2018');cut3P(g,X-31,Y-31+b,3,3,'#ecc0a0');}}}]);
CUT3.scenes['ch3_14_keeping']={real:1,place:'agnes_house',mark:'porch',out:CUT3_POUT,hour:12.5,mus:'valley',fadeIn:.9,cast:{you:{at:[.3,3.4,'N'],hold:CUT3_H.lantern},agnes:{at:[1.05,.18,'S']}},beats:[
  {fx:CUT3_AGOIL,run(C){C.act.you.lamp=0;},cam:{x:1.2,z:-.3,k:1.25,t:0,kp:1.5,xp:1},walk:{you:[[.25,1.1]]},sp:1.5,face:{you:'N'},wait:1.2},{wait:'walk'},{dir:{agnes:'W',you:'E'},cam:{x:1.3,z:-.75,k:1.5,t:1.8,e:'io',xp:1.1},say:['agnes','“Give me that.”','neutral']},
  {pose:{you:'give'},wait:.35},{pose:{you:null},hold:{you:null,agnes:CUT3_H.lantern},run(C){C.act.agnes.lamp=0;},sfx:'clink',dir:{you:'N'},wait:.6},{dir:{agnes:'E'},wait:.45},{hold:{agnes:null},run(C){C.onb=1;},sfx:'clink',wait:.4},
  {say:['agnes','“Hold still, it drips.”','neutral']},{run(C){C.pour=1;},pose:{agnes:'give'},sfx:'glug',wait:1.4},
  {ask:[['“What did he do up there every night?”',[{say:['agnes','“The same as the night before. That was all there was to it.”','neutral']}]],['“I can fill my own lantern.”',[{say:['agnes','“I’m sure you can, dear.”','worried']},{sfx:'glug',wait:1.1}]]]},
  {run(C){C.pour=0;},pose:{agnes:null},sfx:'clink',wait:.4},{dir:{agnes:'W',you:'E'},say:['agnes','“The lamp in your window. Lit by dusk, and it burns till morning.”','neutral']},{say:['agnes','“The first thing you pick of a day isn’t yours. It goes on the flat stone, by the post.”','neutral']},
  {say:['agnes','“And round the stones, if your legs are up to it. He did it in all weathers.”','neutral']},
  {ask:[['“What is it for?”',[{dir:{agnes:'E'},pose:{agnes:'give'},sfx:'cap',wait:1},{pose:{agnes:null},dir:{agnes:'W'},wait:.3},{say:['agnes','“Every night.”','neutral']}]],['“And if I don’t?”',[{say:['agnes','“I couldn’t tell you. He never didn’t.”','neutral']}]]]},
  {dir:{agnes:'N',you:'N'},cam:{x:1,z:-1.75,k:2.5,t:1.1,e:'io',kp:2},pre:['ag_room'],wait:1},
  {card:'ag_room',mus:'',mt:.8,sfx:'low1',run(C){cut3PanTo(C,cut3Tall()?{x:470,y:270,z:1.06,t:6,e:'lin'}:{x:412,y:262,z:1.08,t:6,e:'lin'});},wait:2.6},
  {card:'',cam:{x:1.3,z:-.75,k:1.5,t:0,xp:1.1},dir:{agnes:'W',you:'N'},wait:.8},{dir:{you:'E'},say:['agnes','“I air it, of an afternoon.”','neutral']},{mus:'valley',mt:2.5,say:['agnes','“Talk to it if you want. He used to. Just don’t tell it who you are.”','neutral']},
  {dir:{agnes:'E'},wait:.35},{run(C){C.onb=0;C.act.agnes.lamp=1;},hold:{agnes:CUT3_H.lantern},sfx:'clink',wait:.35},{dir:{agnes:'W'},say:['agnes','“There.”','worried']},
  {pose:{agnes:'give'},wait:.3},{pose:{agnes:null},hold:{agnes:null,you:CUT3_H.lantern},run(C){C.act.you.lamp=1;},sfx:'clink',wait:.4},{say:['agnes','“Now you’re not going home in the dark.”','worried']},{say:['agnes','“There’s soup. I made for two.”','worried']},{wait:.7}]};

// 15. The face. Nobody says a word, and nothing in it hurries
CUT3.scenes['ch3_15_face']={real:1,room:'cabin',mark:[0,0],light:'dark',cutOut:1,mus:'',fadeIn:.8,cast:{you:{at:[1.3,2.62,'S'],draw:cut3Abed},tuck:{at:[2.5,2.5,'N'],draw(g,x,y,t,C,a){if(C.b0===undefined)return;
      const T=C.t-C.b0,u=cut3Cl(T/1.9,0,1),n=Math.floor(u*5)/5+Math.min(.2,(u*5%1)*.34),d=1.25*(1-Math.min(1,n)),up=Math.round(d*PPM),s=u>=1&&Math.sin(t*46)>.2?1:0;g.save();g.globalAlpha=cut3Cl(T*1.6,0,1);g.fillStyle='rgba(6,5,10,.4)';g.beginPath();g.ellipse(x,y-up,9,3,0,0,7);g.fill();if(typeof tuck3Has==='function'&&tuck3Has())tuck3Draw(x+s,y-up,u<1?'walk':'stand','N',u<1?d+3:t,{ctx:g,night:1});else if(typeof cp3DogDraw==='function')cp3DogDraw(x+s,y-up,{});g.restore();}}},beats:[
  {run(C){cut3Bare(C);cut3Lamp3(C,0);const b=cut3Bd(),y=C.act.you,k=C.act.tuck;y.x=b[0];y.z=b[1]+.02;y.up=0;k.x=b[0]+1.14;k.z=b[1]-.1;C.bd=b;},card:'lamp_low',pre:['curtain','glass'],sfx:[['clock',3]],wait:2.4},{run(C){C.wide.w.blue=C.t+.1;},wait:1},{run(C){C.wide.w.out=C.t;},sfx:'snuffs',wait:2},
  {card:'',fx:[{key:'stovelight',x:0,z:0,life:1e9,over:1,draw(g,X,Y,t,C){const s=cut3In(/stove/,[4.9,.95]),f=.88+.12*Math.sin(t*2.3)*Math.sin(t*5.1),b=C.bd,w=g.canvas.width,h=g.canvas.height,N=cut3Buf('nt',w,h),n=N.g;n.globalCompositeOperation='source-over';n.fillStyle='#0c0e20';n.fillRect(0,0,w,h);n.globalCompositeOperation='lighter';
      const G=(x,z,up,r,c,a)=>cut3GlowPx(n,X+x*PPM,Y+z*PPM-up,r,c,a);G(s[0],s[1],14,170,[255,66,22],.95*f);G(s[0],s[1]+.3,8,60,[255,120,50],.6*f);G(b[0],b[1],62,104,[96,116,176],.72);G(b[0]+.9,b[1],20,76,[90,100,150],.42);g.save();g.globalCompositeOperation='multiply';g.drawImage(N,0,0,w,h,0,0,w,h);g.restore();}}],run(C){const b=C.bd;cut3Go(C,b[0]+.7,b[1]-1.7,2);C.b0=C.t+.45;},tick:1,sfx:'grr',wait:.4},
  {run(C){C.sit=C.t;},wait:2.6},
  {card:'curtain',run(C){C.wide.w={t0:C.t+.9};},wait:4.3},{run(C){C.wide.w.tap=C.t+1.5;},wait:1.5},{sfx:'tap1',wait:1.3},
  {card:'glass',mus:'dread',mt:.05,wait:1.6}],tick(C){const y=C.act.you;if(y&&C.sit!==undefined)y.up=(C.t-C.sit)/.7;}};
CUT3.scenes['ch3_15_face/2']={set:'black',light:'day',cutIn:1,mus:'',fadeOut:.5,cast:{},beats:[{card:'glass',pre:['dawn_glass'],run(C){C.dw=C.t;C.wide.w={f:C=>({ph:'dawn',pt:Math.min(3,C.t-C.dw),T:70,t:70})};},wait:1.2},{sfx:'hennow',wait:1.6},
  {card:'dawn_glass',flash:'#060307',ft:.3,run(C){cut3PanTo(C,cut3Tall()?{x:424,y:246,z:1.05,t:6,e:'lin'}:{x:398,y:212,z:1.05,t:6,e:'lin'});},wait:3.2}]};

// 16. Both doors shut. Tuck is under the table, and there's a hat on it
CUT3.scenes['ch3_16_hat']={real:1,room:'cabin',mark:[0,0],light:'morn',mus:'wind',fadeIn:1.1,cast:{you:{at:[1.3,2.62,'S'],draw:cut3Abed},tuck:{at:[4.2,3.38,'W'],draw(g,x,y,t,C,a){cut3TuckLie(g,x-3,y+9,t,C,a);}}},beats:[
  {fx:[{key:'sun16',x:0,z:0,life:1e9,glow(C,t){const b=C.bd||[1.3,2.6];cut3Glow(C,b[0]+.4,b[1]-1.3,10,130,[255,206,150],.8);cut3Glow(C,(C.tb||[4.2])[0],(C.tb||[0,3.4])[1],10,110,[255,214,168],.62);cut3Glow(C,3,5.4,0,120,[255,200,140],.5);}},
      {key:'beam16',x:0,z:0,life:1e9,over:1,draw(g,X,Y,t,C){const b=C.bd,x=X+(b[0]+.1)*PPM,y=Y-8;g.save();g.globalCompositeOperation='lighter';for(const [a,w,s,l,k] of [[-14,13,96,150,.17],[4,13,96,150,.17]]){const G=g.createLinearGradient(x+a,y-20,x+a+s,y-20+l);G.addColorStop(0,`rgba(255,206,140,${k})`);G.addColorStop(.7,`rgba(255,190,120,${k*.6})`);G.addColorStop(1,'rgba(255,170,100,0)');g.fillStyle=G;g.beginPath();g.moveTo(x+a,y-20);g.lineTo(x+a+w,y-20);g.lineTo(x+a+w*2.2+s,y-20+l);g.lineTo(x+a+s,y-20+l);g.fill();}
        for(let i=0;i<14;i++){const u=(t*.03+cut3Hn(i,3))%1,v=cut3Hn(i,5);cut3P(g,Math.round(x+v*110+Math.sin(t*.4+i)*5),Math.round(y+v*120+16-u*40),1,1,`rgba(255,232,180,${(.6*Math.sin(u*3.14)).toFixed(2)})`);}g.restore();}},
      {key:'hat16',x:4.2,z:3.4,dz:.02,life:1e9,draw(g,X,Y,t,C){if(C.took)return;const T=C.tb||[4.2,3.4];g.drawImage(cut3HatArt(),Math.round(X+(T[0]-4.2)*PPM)-14,Math.round(Y+(T[1]-3.4)*PPM)-32);}}],
    run(C){cut3Bare(C);cut3Lamp3(C,1);const b=cut3Bd(),T=cut3Tb(),y=C.act.you,k=C.act.tuck;C.bd=b;C.tb=T;y.x=b[0];y.z=b[1]+.02;y.up=0;k.x=T[0];k.z=T[1]-.02;cut3Go(C,b[0]+.7,b[1]-1.1,2);for(const o of OBJ)if(o.room==='cabin'&&!o.hide&&/^in_chair/.test(o.spr||'')){o.hide=true;C.save.out.push(o);}},pre:['front_shut','back_morn','hat_table','hat_in','hat_hill'],wait:2.2},
  {card:'front_shut',run(C){cut3PanTo(C,{z:cut3Tall()?1.26:1.06,t:4,e:'lin'});},wait:1.9},{card:'back_morn',run(C){cut3PanTo(C,{z:cut3Tall()?1.26:1.06,t:4,e:'lin'});},wait:1.7},
  {card:'',run(C){const T=C.tb;cut3Go(C,T[0]-.1,T[1]-.3,3);C.act.tuck.wag=C.t+.3;},sfx:'wag',wait:.95},{run(C){C.act.tuck.wag=C.t;},sfx:'wag',wait:1.1},{run(C){C.act.tuck.wag=C.t;},wait:.9},
  {card:'hat_table',run(C){Object.assign(C.wide.v,cut3Tall()?{x:366,y:350,z:1.1}:{x:384,y:334,z:1.1});cut3PanTo(C,cut3Tall()?{x:366,y:286,z:1.1,t:1.8,e:'io'}:{x:384,y:262,z:1.1,t:1.8,e:'io'});},wait:3.4},
  {card:'',run(C){const T=C.tb,y=C.act.you;y.draw=null;y.up=0;y.x=T[0]-2.5;y.z=T[1]+1.25;cut3Go(C,T[0]-.6,T[1]-.2,2);C.act.you.path=null;},dir:{you:'E'},wait:.2},{run(C){const T=C.tb;cut3Go2(C,[[T[0]-1.2,T[1]+.2]]);},wait:1.75},{dir:{you:'E'},wait:.3},{pose:{you:'reach'},wait:.5},{run(C){C.took=1;},sfx:'cloth',wait:.35},
  {pose:{you:null},card:'hat_in',run(C){cut3PanTo(C,cut3Tall()?{x:380,y:252,z:1.1,t:5,e:'lin'}:{x:380,y:234,z:1.1,t:5,e:'lin'});},wait:2},{say:['you','“It’s warm.”','neutral']},
  {card:'hat_hill',run(C){cut3PanTo(C,cut3Tall()?{x:430,y:232,z:1.12,t:5,e:'io'}:{x:420,y:216,z:1.12,t:5,e:'io'});},wait:3.6},
  {flash:'#000',ft:.2,card:'',mus:'',run(C){C.fade.v=C.fade.to=1;},wait:.4},{title:'Three<br><span style="font-size:.52em">The Lamp in the Window</span>',sfx:'bell1',wait:3.2},{title:'',wait:1.2}]};
const cut3Go2=(C,p)=>{const a=C.act.you;a.path=p.map(q=>q.slice());a.sp=1.4;a.face='E';};
v3Part('cut3');
