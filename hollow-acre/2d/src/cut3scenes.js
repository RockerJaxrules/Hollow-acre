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
    glow(C,a,t){if(a.lamp===0)return;const f=cut3Flick(t)*(a.lamp===undefined?1:a.lamp),[hx,hy]=this.at(a);cut3Glow(C,a.x+hx/PPM,a.z,-hy-8,20,[255,214,150],.6*f);cut3Glow(C,a.x+hx/PPM,a.z,4,118*(.97+.03*f),[255,176,92],.85*f);}},
  // a sheet of paper held up to read; an open book the same way
  paper:{front(g,x,y,C,a){const Y=y-(a.low?21:24),s=a.dir==='N'?0:1;if(!s)return;const X=x+(a.dir==='E'?6:a.dir==='W'?-14:-5);cut3P(g,X-1,Y-1,11,13,'#3a2a1c');cut3P(g,X,Y,9,11,'#e8dcc0');cut3P(g,X,Y,9,1,'#fff6dc');for(let i=0;i<4;i++)cut3P(g,X+1,Y+2+i*2,i===3?4:7,1,'#8a7a64');cut3P(g,X+7,Y+1,2,10,'#d0c2a2');}},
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
// ---------------------------------------------------------------- the farmhouse and its yard, laid out as the valley's is. [0,0]: the porch step
const cut3Hour=(day,n)=>C=>cut3Cl(C.night*1.5+(n||0),0,1);
CUT3.sets.yard={x0:-19,z0:-11,bg:'#20301f',
  make(){const lane=cut3Way([[0,.2],[-.6,2.6],[-3.2,6],[-3.9,9.5],[-3.9,16]],1),hill=(x,z)=>1-Math.hypot((x-8)/6.6,(z-5.3)/4.4),walk=cut3Way([[1.2,1.4],[3.6,3],[6,4.4],[7.6,5.6]],.4);
    return cut3Ground(42,30,-19,-11,'grass',[['grass_gold',(x,z)=>hill(x,z)*4,.8,1],['dirt',lane,1],['dirt',walk,.9],['dirt',(x,z)=>Math.min(3.4-Math.abs(x),.95-Math.abs(z+.2)),1]],(g,X,Z)=>{
      cut3Dress(g,X,Z,[-18,-6,22,18],330,(x,z)=>lane(x,z)>-.2||hill(x,z)>-.1||(Math.abs(x)<4&&Math.abs(z)<1.3),.3);
      for(let i=0;i<220;i++){const a=cut3Hn(i,3)*6.28,r=Math.sqrt(cut3Hn(i,4)),x=8+Math.cos(a)*6.4*r,z=5.3+Math.sin(a)*4.2*r;if(walk(x,z)>-.1)continue;const h=4+cut3Hn(i,5)*5;for(let k=0;k<h;k++)cut3P(g,X(x)+(k>h*.6?(i&1?1:-1):0),Z(z)-k,1,1,k>h*.6?'#d8b45a':k>2?'#a8803a':'#5a4a22');}});},
  props:[{s:'cabin_s0',n:'cabin_s0_n',na:C=>C.lampOff?0:1,x:0,z:-1.2},{s:'maple_orange',x:-6.4,z:-4.8},{s:'maple_gold',x:5.6,z:-7},{s:'maple_red',x:-1.8,z:-9.2},{s:'oak_russet',x:9.2,z:-7.4},{s:'maple_green',x:12.4,z:-7},{s:'spruce_0',x:-10.4,z:-9.6},{s:'oak_green',x:-15,z:7},{s:'maple_red',x:-12.4,z:9.8},{s:'maple_orange',x:19,z:10.8},
    {s:'well',x:-8,z:.8},{s:'in_barrack',x:-4.4,z:-1.5},{s:'shed_b',n:'shed_b_n',na:0,x:14,z:-3.2},{s:'hay',x:17.4,z:-1.2},{s:'pumpkin',x:-1.7,z:-.45},{s:'pumpkin_b',x:2.7,z:-.55},{s:'bush_red',x:-14.6,z:6.8},{s:'bush_gold',x:4.4,z:-4.8},{s:'bush_green',x:-7.4,z:-3},
    ...[0,1,2].map(i=>({s:'fence_h',x:-3-(i+1)*2.25-.4,z:14})),...[0,1,2,3,4].map(i=>({s:'fence_h',x:-2.4+i*2.25,z:14})),{s:'sign:HOLLOW ACRE',x:-6.4,z:13.4},
    ...[[8,.4],[13.3,2.2],[14.6,5.6],[13.3,9],[8,10.6],[2.8,9],[1.4,5.6],[2.8,2.2]].map(([x,z])=>({s:SPR.v3_bound?'v3_bound':'rg_mile',x,z})),{s:'scarecrow',clip:'idle',dir:'S',x:8,z:4.8}],
  glow(C,t){if(C.lampOff)return;const f=cut3Flick(t),n=.35+C.night*.65;cut3Glow(C,2,-.9,26,96*n,[255,190,104],.95*f*n);cut3Glow(C,-2,-.9,26,80*n,[255,176,92],.7*n);cut3Glow(C,1.7,.6,0,110*n,[255,170,88],.55*f*n);cut3Glow(C,.7,-.9,30,40*n,[255,206,130],.6*n);}};
CUT3.scenes.the_will={place:'farmhouse',set:'yard',light:[158,120,140],mus:'valley',fadeIn:1.1,cast:{you:{at:[-.6,.2,'S']},hale:{at:[-3.6,8.6,'N']}},beats:[
  {run(C){C.act.hale.low=1;},cam:{x:.9,z:3,k:1,t:0,xp:-1.2,zp:3},wait:.9},
  {walk:{hale:[[-3,5.8],[-.9,2.7],[.9,.75]]},sp:2.1,face:{hale:'W'},cam:{x:.25,z:-1.3,k:2,t:4.2,e:'io',kp:1.5},wait:'walk'},
  {dir:{you:'E'},wait:.35},
  {say:['hale','“Good evening. I won’t come in. It’s a short paper.”']},
  {walk:{hale:[[1.75,.15]]},face:{hale:'S'},sp:1.2,sfx:'cloth',wait:'walk'},   // up close to the window, to have the light
  {hold:{hale:CUT3_H.paper},cam:{x:.6,z:-1.35,k:2,t:2.4,kp:2},light:[116,92,126],lt:14,wait:.7},
  {say:['hale','“‘Kid. The farm is yours if you keep it through the Harvest.’”','think']},
  {say:['hale','“‘The house, the yard, the field, and the hill.’ He’s underlined the hill.”','think']},
  {dir:{hale:'E'},wait:.55},{dir:{hale:'S'},wait:.3},
  {say:['hale','“Then there are three lines by themselves.”']},
  {cam:{x:1,z:-.85,k:3,t:3.2,kp:2.5},say:['hale','“‘Keep the field.’”','think']},
  {say:['hale','“‘Keep the lamp lit.’”','think']},
  {say:['hale','“‘Never let it hear your name.’”','sad']},
  {cam:{x:.6,z:-1.35,k:2,t:1.6},wait:.8},
  {ask:[['“Let what hear it?”',[{say:['hale','“It doesn’t say.”','think'],dir:{hale:'W'}}]],['“That’s a strange will.”',[{say:['hale','“He was a particular man.”','think'],dir:{hale:'W'}}]]]},
  {dir:{hale:'W'},say:['hale','“After the Harvest you may sell, or stay, or do as you like. That’s all of it.”']},
  {hold:{hale:null},pose:{hale:'clasp'},sfx:'page',wait:.6},{pose:{hale:null},wait:.35},{pose:{hale:'clasp'},sfx:'page',wait:.8},   // the paper, folded along its old creases: it takes him two tries
  {pose:{hale:null},dir:{hale:'E'},cam:{x:1.3,z:-1.35,k:2,t:2.4},light:'late',lt:9,wait:1.5},
  {say:['hale','“{name} Hollow keeps Hollow Acre now.”','wrong']},
  {wait:.45},{sfx:'crows',wait:.3},{emo:{hale:'!',you:'!'},dir:{you:'E'},wait:.55},   // heard, and then seen
  {card:'acre_dusk',w:{up:0},run(C){C.wide.w={up:C.t+.5};cut3PanTo(C,{x:396,y:232,z:1,t:3,p:{x:396,y:256}});},sfx:'crows',wait:2.9},
  {card:null,emo:{hale:null,you:null},wait:.5},
  {dir:{hale:'W',you:'E'},cam:{x:.6,z:-1.35,k:2,t:0},say:['you','“Why did you say it like that?”','think']},
  {say:['hale','“Habit. Keep the lamp lit.”','scared']},
  {dir:{hale:'S'},wait:.3},{sfx:'match',hold:{hale:CUT3_H.lantern},wait:.7},
  {walk:{hale:[[.6,1.3],[-1.4,3.4],[-3.3,6.2],[-3.9,10],[-3.9,17]]},sp:3.3,dir:{you:'S'},cam:{x:-1.2,z:3.4,k:1,t:3.4,e:'io',xp:-1.6},light:'night',lt:5,wait:4.6},
  // the music stops in the middle of what it was saying
  {card:'acre_night',w:{none:1},mus:'',mt:.02,run(C){cut3PanTo(C,{x:396,y:248,z:1.5,t:7,e:'io',p:{x:396,y:262}});},wait:2.1},
  {flash:'#000',ft:.16,sfx:['low','creak'],run(C){C.wide.w={none:1,turn:1};},wait:.2},
  {mus:'wind',wait:4}]};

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
v3Part('cut3');
