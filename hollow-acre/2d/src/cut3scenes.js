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
  if(V3.on&&typeof t3Set==='function')t3Set(D,W,Hh,bx,bz,base,layers,V,gw);   // the valley's own ground art, wherever it has a picture for what lies there (terrain3.js)
  c.g.putImageData(id,0,0);if(after)after(c.g,x=>Math.round((x-x0)*PPM),z=>Math.round((z-z0)*PPM));return c;}
const cut3Seg=(x,z,a,b)=>{const dx=b[0]-a[0],dz=b[1]-a[1],t=cut3Cl(((x-a[0])*dx+(z-a[1])*dz)/(dx*dx+dz*dz),0,1);return Math.hypot(x-a[0]-dx*t,z-a[1]-dz*t);};
const cut3Way=(pts,w)=>(x,z)=>{let d=99;for(let i=1;i<pts.length;i++)d=Math.min(d,cut3Seg(x,z,pts[i-1],pts[i]));return w-d;};
// tufts, flowers and fallen leaves over the grass
function cut3Dress(g,X,Z,box,n,not,leaves){for(let i=0;i<n;i++){const x=box[0]+hash(i,41)*(box[2]-box[0]),z=box[1]+hash(i,43)*(box[3]-box[1]);if(not&&not(x,z))continue;const r=hash(i,47);
    if(leaves&&r<leaves)drawSpr('leaves_'+((hash(i,53)*4)|0),X(x),Z(z),null,null,0,{ctx:g});else if(V3.on&&typeof t3Pic==='function'&&t3Pic('sprig',0)){const p=r<.8?t3Pic('sprig',(hash(i,59)*(r<.06?18:14))|0):r<.93?t3Pic('comma',(hash(i,61)*20)|0):t3Pic('leaf',(hash(i,61)*9)|0);g.drawImage(p[0],X(x)-p[1],Z(z)-p[2]);}else{const v=r<.72?(hash(i,59)*3)|0:3+((hash(i,61)*5)|0),im=IMG[SPR.decor.src];if(im)g.drawImage(im,v*16,0,16,16,X(x)-8,Z(z)-8,16,16);}}}
const cut3P=(g,x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(x,y,w,h);};
// where the hand is, on today's figures: [x,y] from the feet, by the way they face
const CUT3_HAND={S:[8,-17],N:[8,-18],E:[4,-17],W:[-4,-17]};
// A thing in the hand. need: the pose it takes (cut3.js, cut3Able); until its person's sheet has that, the thing isn't drawn at all. draw(g,X,Y,s,C,a) is at the
// fist, X,Y; s is 1, or -1 facing W. Behind them where their hand is on the far side (cut3Far). Never an arm, a hand or a sleeve
const cut3Does=a=>!!(a.pose&&cut3Able(a.id,a.pose.n));   // their arm is really in the pose the scene asked for
const cut3Thg=(need,draw,o)=>Object.assign({need,draw,palm:3,put(g,x,y,C,a,far){if(!a.pose||!cut3Able(a.id,a.pose.n)||cut3Far(a)!==far)return;const h=cut3Hand(a);this.draw(g,Math.round(x+h[0]),Math.round(y+h[1])-(a.dir==='S'&&/give$/.test(a.pose.n)?this.palm:0),a.dir==='W'?-1:1,C,a);},   // (an open palm, held out to us: it stands on that)
  back(g,x,y,C,a){this.put(g,x,y,C,a,true);},front(g,x,y,C,a){this.put(g,x,y,C,a,false);}},o||{});
// a lantern's body, X the middle, Y its top; and one on its handle, h px of it, X,Y the middle of the handle
function cut3LanB(g,X,Y,on){cut3P(g,X-3,Y,7,2,'#2a2018');cut3P(g,X-3,Y+2,7,4,'#1a1410');cut3P(g,X-2,Y+2,5,4,on?'#ffb84a':'#3a3a44');if(on){cut3P(g,X-1,Y+2,3,3,'#ffe9a8');cut3P(g,X,Y+3,1,2,'#fffbe6');}else cut3P(g,X-2,Y+2,1,3,'#8a92a0');cut3P(g,X-3,Y+6,7,1,'#4a3a2a');}
function cut3LanH(g,X,Y,h,on){const b=h-7;cut3P(g,X-1,Y,3,1,'#1a1410');cut3P(g,X-2,Y+1,1,b,'#1a1410');cut3P(g,X+2,Y+1,1,b,'#1a1410');cut3LanB(g,X,Y+b,on);}
const CUT3_H={
  // an open umbrella over the head: a black dome of eight panels, lit from the left, its rim scalloped, the handle down into the fist
  // (the fist beside the face, not in front of it: the pose is `lift`)
  umbrella:cut3Thg('lift',function(g,X,Y,s,C,a){const own=cut3Person(a.id),tall=own&&own.h||48,kid=tall<43,q=cut3Hand(a),x0=X-Math.round(q[0]*.65),T=Y-Math.round(q[1])-tall-4;for(let y=T+2;y<Y+4;y++){const x=Math.round(x0+(X-x0)*(y-T)/(Y-T));cut3P(g,x,y,1,1,'#2a2028');cut3P(g,x+1,y,1,1,'#6a5a50');}   // held a little over, so that it covers them
    
      const R=kid?17:20,Q=['#0c0a10','#181520','#25212e','#35303f','#4a4456'];for(let j=0;j<13;j++){const u=1-j/13,w=Math.round(R*Math.sqrt(1-u*u));for(let i=-w;i<=w;i++){const f=i/(w+.01),p=Math.abs(((f*2+4)%1)-.5);let k=2-(f*1.6)-(j-4)*.12+(p>.42?-1.2:0);if(f<-.2&&f>-.7&&j<6&&j>1)k+=1;if(j===12&&((i+80)%9)<2)continue;
          cut3P(g,x0+i,T-10+j,1,1,Math.abs(i)===w||j===0?Q[0]:Q[cut3Cl(Math.round(k),0,4)]);}}cut3P(g,x0,T-12,1,2,Q[0]);}),
  // a lit lantern, straight down out of a fist that hangs at the side, swinging as they walk. A hand that is folded or full can't have one: it stands on the ground by them
  // In a fist that is held out for it (hang), its wire goes over the knuckles
  lantern:{on:true,down:a=>!cut3Hangs(a)&&!cut3Does(a),at(a){if(this.down(a))return [a.dir==='W'?-15:15,-10];const h=cut3Hand(a,'hang');if(cut3Does(a)&&h[2]<0)return [h[0],h[2],h[1]];return [h[0]+(a.clip==='walk'?Math.round(Math.sin(a.d*8.5)*1.4):0),h[1]+1];},
    draw(g,x,y,C,a){const [hx,hy,k]=this.at(a),X=Math.round(x+hx),Y=Math.round(y+hy);cut3LanH(g,X,Y,k===undefined?Math.min(13,-hy):9,a.lamp!==0);},
    over(g,x,y,C,a){const [hx,,k]=this.at(a),X=Math.round(x+hx),Y=Math.round(y+k);if(k===undefined)return;cut3P(g,X-1,Y,3,1,'#4a4450');cut3P(g,X-2,Y+1,1,1,'#1a1410');cut3P(g,X+2,Y+1,1,1,'#1a1410');},
    back(g,x,y,C,a){if(!this.down(a)&&cut3Far(a,'hang'))this.draw(g,x,y,C,a);},front(g,x,y,C,a){if(this.down(a)||!cut3Far(a,'hang'))this.draw(g,x,y,C,a);},
    glow(C,a,t){if(a.lamp===0)return;const f=cut3Flick(t)*(a.lamp===undefined?1:a.lamp),[hx,hy]=this.at(a);cut3Glow(C,a.x+hx/PPM,a.z,-hy-6,20,[255,214,150],.6*f);cut3Glow(C,a.x+hx/PPM,a.z,4,118*(.97+.03*f),[255,176,92],.85*f);}},
  // a sheet of paper; a pencil going over it; Pastor Hale's Bible, shut, a cross on its lid
  // (folded once and once more: it is opened as it is taken out, a.open)
  paper:cut3Thg('hold',(g,X,Y,s,C,a)=>{const o=a&&a.open!==undefined?a.open:1;Y-=8;if(o<.75){const w=o<.4?3:5;X-=s>0?1:w-2;cut3P(g,X-1,Y-1,w+2,13,'#3a2a1c');cut3P(g,X,Y,w,11,'#d0c2a2');cut3P(g,X,Y,w-1,11,'#e8dcc0');cut3P(g,X,Y,w,1,'#fff6dc');return;}X-=s>0?1:7;cut3P(g,X-1,Y-1,11,13,'#3a2a1c');cut3P(g,X,Y,9,11,'#e8dcc0');cut3P(g,X,Y,9,1,'#fff6dc');for(let i=0;i<4;i++)cut3P(g,X+1,Y+2+i*2,i===3?4:7,1,'#8a7a64');cut3P(g,X+7,Y+1,2,10,'#d0c2a2');}),
  book:cut3Thg('hold',(g,X,Y,s)=>{X-=s>0?3:6;Y-=9;['oooooooooo','o999999sso','o98tt88sso','o98tt88sso','o9tttt8sso','o98tt88sso','o98tt88sso','o98tt88sso','o998888sso','oooooooooo'].forEach((r,j)=>{for(let i=0;i<10;i++)cut3P(g,X+i,Y+j,1,1,{o:'#2e1a01',9:'#8c6045',8:'#6a3f33',t:'#ede7df',s:'#a29fa6'}[r[i]]);});}),
  mug:cut3Thg('hold',(g,X,Y,s)=>{X-=3;Y-=9;cut3P(g,X,Y,7,10,'#2a1a10');cut3P(g,X+1,Y+1,5,8,'#c8b898');cut3P(g,X+1,Y+1,1,8,'#efe6d0');cut3P(g,X+5,Y+2,1,7,'#a08e70');cut3P(g,X+1,Y+1,5,1,'#5a3018');cut3P(g,X+2,Y+1,2,1,'#8a5230');
    const h=s>0?X+7:X-3;cut3P(g,h,Y+2,3,5,'#2a1a10');cut3P(g,s>0?h:h+1,Y+3,2,3,'#c8b898');cut3P(g,s>0?h:h+2,Y+4,1,1,'#2a1a10');},{palm:0}),
  plate:cut3Thg('hold',(g,X,Y,s)=>{X+=s*4;cut3P(g,X-6,Y-2,13,3,'#2a1a10');cut3P(g,X-5,Y-2,11,2,'#e8e0d0');cut3P(g,X-3,Y-5,7,3,'#a8642a');cut3P(g,X-2,Y-6,5,1,'#d89a4a');cut3P(g,X-3,Y-3,7,1,'#7a3a1a');})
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
// The painting is one set of files in the dusk's colours; another hour is the same drawing with each colour changed for that hour's own (the table is
// printed by `cutpic.py install`: key = the colours in the files)
const CUT3_ACRE={key:'17163a231d483426564d2f606f3a6297495cc26250e2844af2a854f8cc7c2b1f4841284f6d3656b45850f0a05aa25a5e7d4860150d1e26172c42263a6e3c3ea4583e331c2c5a30348a4a36c07a3eeaa850140e1e20162b3221344c323973493ca46c40f2a45c1a13223e30446a5058b07c600c08121810202a1b28b0683eb8706c',
  dusk:'17163a231d483426564d2f606f3a6297495cc26250e2844af2a854f8cc7c2b1f4841284f6d3656b45850f0a05aa25a5e7d4860150d1e26172c42263a6e3c3ea4583e331c2c5a30348a4a36c07a3eeaa850140e1e20162b3221344c323973493ca46c40f2a45c1a13223e30446a5058b07c600c08121810202a1b28b0683eb8706c',
  night:'04050f060814090c1b0d1226121a3118233e1f2d4b2738593044683a5076080b180f152819223c2a3a5a56709a16203a101a3004060c080c160f16241a24382c3c58080a141014201a213228324a3a496604060c080c160f16231a25362b3b5246607e8aa4c805070e131a2a26334a6a84a60203070609100d121d40587833486a',
  day:'4678ae5084b65e90be6e9cc680a8cc94b6d2a8c4d8bed2dcd2dedce4e8dca4b6c8bccad4d6dee0ecece4fffaee9cb2be88a0a83a201864301e944826c26a30e6984a64441e8c6a2cb48c3ed8b256f2d68038381c524f2770692f928742b6a656d8c878e8d88c3a3a386c6c669c9a8cccc8b42a1c144a32246e4e36a88458e8ecdc',
  dawn:'26304e323a584248665656726e687e8a7c8ca89298c8aca2e4c6aaf6dcb84444645e5a788a7a8ec4a29ef0ccac9a8c9c7a70861c1a2a2c26384a384072504aa87a5c38324058484a846c50b0905cdcc07c1a202e28303a3a45465663547a8668a6ae86f4d8b822242e444652706e74b4aa9e12121c20202a34323ca08c80d4c4c4'};
function cut3Hour(n,hr){const im=cut3Im(n),c=document.createElement('canvas');c.width=im.naturalWidth||1;c.height=im.naturalHeight||1;const g=c.getContext('2d');if(!im.naturalWidth)return c;g.drawImage(im,0,0);if(hr==='dusk'&&n!=='acre_stars')return c;
  const M=new Map(),K=CUT3_ACRE.key,T=CUT3_ACRE[hr],n6=(s,i)=>parseInt(s.slice(i,i+6),16);for(let i=0;i<K.length;i+=6)M.set(n6(K,i),n6(T,i));
  const D=g.getImageData(0,0,c.width,c.height),d=D.data;for(let i=0;i<d.length;i+=4){if(!d[i+3])continue;const q=M.get(d[i]<<16|d[i+1]<<8|d[i+2]);if(q===undefined)continue;d[i]=q>>16;d[i+1]=q>>8&255;d[i+2]=q&255;}g.putImageData(D,0,0);return c;}
function cut3PovMake(hr){const H=CUT3_HOUR[hr],L=n=>cut3Hour('acre_'+n,hr),sky=L('sky');if(hr==='night')sky.getContext('2d').drawImage(L('stars'),0,0);
  const thin={dusk:.5,night:.55,day:0,dawn:.8}[hr];
  return [{c:sky,p:.25},{c:L('far'),p:.6},{c:L('mist'),p:.7,y:318,dx:hr==='dusk'?2:4,a:thin},{c:L('hill'),p:1},
    {p:1,draw:(g,t,C,w)=>cut3PovHim(g,t,C,w,H,hr)},{c:L('mist2'),p:1.08,y:404,dx:-5,a:hr==='dusk'?0:thin*.6},{c:L('porch'),p:1.3,x:-70}];}
const CUT3_ACRE_PICS=['sky','far','hill','porch','stars','mist','mist2'].map(n=>'acre_'+n);
const CUT3_POVC=[[-37,-91,'E'],[-26,-92,'S'],[-16,-92,'E'],[17,-92,'W'],[27,-92,'S'],[38,-91,'W'],[-74,3,'E'],[-134,20,'S'],[78,2,'W'],[134,21,'W'],[8,62,'S']];   // eleven of them, on his arms, on the stones and by his foot
function cut3PovHim(g,t,C,w,H,hr){const o=w.w||{},X=396,Y=352;if(o.gone){cut3P(g,X-3,Y-96,6,96,'#'+H.grass[0].map(v=>v.toString(16).padStart(2,'0')).join(''));cut3P(g,X-2,Y-96,2,96,'#'+H.tree[3].map(v=>v.toString(16).padStart(2,'0')).join(''));cut3P(g,X-42,Y-116+6,84,5,'#'+H.tree[1].map(v=>v.toString(16).padStart(2,'0')).join(''));}
  else{const sw=Math.round(Math.sin(t*.9)*.6);cut3Put(g,cut3Tint('scarecrow','idle','N',Math.floor(t*1.2)%4,H.mul,H.rim),X,Y);if(o.turn){const c=cut3Tint('scarecrow','look','S',o.turn===2?5:2,o.lit||H.mul,H.rim),m=SPR.scarecrow;if(c)g.drawImage(c,0,0,m.fw,CUT3_NECK,Math.round(X-c.ax)+sw,Math.round(Y-c.ay),m.fw,CUT3_NECK);}}
  // the crows: still, until they all go at once
  const up=o.up!==undefined?C.t-o.up:-1;CUT3_POVC.forEach(([x,y,d],i)=>{const cx=X+x,cy=Y+y;if(o.none)return;if(up<cut3Hn(i,7)*.28){const u=(t*.6+i*1.7)%4;cut3Crow(g,cx,cy,d==='S'?'N':u<.4?'look':'perch',d==='W'?-1:1);return;}
    const e=up-cut3Hn(i,7)*.28,vx=(cut3Hn(i,8)-.42)*120,vy=26+cut3Hn(i,9)*40;const x2=cx+vx*e+e*e*20,y2=cy-vy*e-e*e*34;if(y2>-30)cut3Crow(g,x2,y2,crwFlap(t,i*.7),vx);});}
let CUT3_NECK=60;
for(const k of ['dusk','night','day','dawn'])CUT3.wides['acre_'+k]={w:760,h:560,anchor:[396,340],rest:{x:384,y:268,z:1},tall:{x:396,y:280,z:1},vig:.35,pics:CUT3_ACRE_PICS,make:()=>cut3PovMake(k)};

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
// the ropes: over the timber, down under the coffin's edge, sagging with his weight. (the yard artist's straps(), for any depth. The men's feet are the
// plan's bearers_px.) Whoever's sheet has BOTH has his end in his own two fists; until then it goes round a stake at his feet, and he sees it round
const cut3Ropes={key:'ropes',x:CUT3_GR.x,z:CUT3_GR.z,dz:.25,draw(g,X,Y,t,C){const q=C.cof;if(!q||!q.rope)return;const dp=q.d*30,L=C.low,on=L&&C.t<L[3]+L[2],wood=cut3Yd('boards');
    for(const f of [0,1])for(const s of [-1,1]){const a=C.act[f?s<0?'hollis':'silas':s<0?'gideon':'abel'],pr=a&&a.pose&&cut3Able(a.id,a.pose.n)&&cut3Hand(a,'pair'),fist=pr&&(pr.length>3?[pr[2],pr[3]]:pr),mx=a?(a.x-CUT3_GR.x)*PPM:s*56.6,mz=a?(a.z-CUT3_GR.z)*PPM:f?6:-40,j=on?Math.round(Math.sin(C.t*5+f*2+s)*1.1):0,
        hx=Math.round(fist?mx+fist[0]:mx-s*13),hy=Math.round(fist?mz+fist[1]:mz-1)+j,bx=s*15+q.x,by=-CUT3_GR.h/2+(f?50:19)+dp*.55+1,B=new Map();
      for(let i=0;i<=220;i++){const u=i/220,x=Math.round(hx+(bx-hx)*u),y=Math.round(hy+(by-hy)*u+(fist?5:2)*Math.sin(u*3.1416)),e=B.get(x);if(e){e[0]=Math.min(e[0],y);e[1]=Math.max(e[1],y);}else B.set(x,[y,y]);}
      for(const [x,[a,b]] of B){if(wood&&Math.abs(x)>24&&Math.abs(x)<38)cut3P(g,X+x,Y+b+2,1,1,'#4a3a38');cut3P(g,X+x,Y+a,1,b-a+2,'#8d7350');cut3P(g,X+x,Y+a,1,Math.max(1,b-a+1),x%4?'#d3bd8e':'#ab9468');}
      cut3P(g,X+Math.round(bx),Y+Math.round(by),1,3,'#5f4a36');
      if(fist)cut3Grasp(g,a,X+Math.round(mx),Y+Math.round(mz),C);   // (the rope's tail is on the ground behind him: cut3Tails)
      else{const x=X+hx,y=Y+hy-j;cut3P(g,x-7,y+4,15,3,'rgba(12,10,14,.35)');cut3P(g,x-2,y-9,5,14,'#1c120e');cut3P(g,x-1,y-8,3,12,'#6a4a30');cut3P(g,x-1,y-8,1,12,'#93704a');cut3P(g,x-1,y-8,3,1,'#b08a5c');for(let i=0;i<3;i++){cut3P(g,x-3,y-2+i*2+j,7,2,'#8d7350');cut3P(g,x-3,y-2+i*2+j,6,1,'#d3bd8e');}   // three turns
        cut3Coil(g,x+s*9,y);}}}};   // and the rest of it in a coil
function cut3Coil(g,x,y){for(const [i,j,w,c] of [[-4,3,9,0],[-6,4,13,0],[-6,5,13,0],[-4,6,9,0],[-3,3,7,2],[-5,4,11,1],[-4,5,9,1],[-2,4,5,0],[-1,5,3,2]])cut3P(g,x+i,y+j,w,1,['#5f4a36','#ab9468','#d3bd8e'][c]);}
// what is left of each rope when he has his end in his fists: it runs down behind his heels and lies there in a coil. On the ground, under everybody, so
// that no loose end ever crosses a trouser leg (the owner took one for skin showing through the cloth)
const cut3Tails={key:'tails',ground:1,x:CUT3_GR.x,z:CUT3_GR.z,draw(g,X,Y,t,C){const q=C.cof;if(!q||!q.rope)return;for(const id of ['hollis','silas','gideon','abel']){const a=C.act[id],s=a&&a.x<CUT3_GR.x?-1:1;if(!a||!a.pose||!cut3Able(a.id,a.pose.n))continue;
    const x=X+Math.round((a.x-CUT3_GR.x)*PPM),y=Y+Math.round((a.z-CUT3_GR.z)*PPM);for(let i=0;i<9;i++)cut3P(g,x+s*(7+i),y-3+(i>4?1:0)+(i>7?1:0),1,2,i%3?'#c4ad7f':'#8d7350');cut3Coil(g,x+s*19,y-5);}}};
const CUT3_MOURN={hale:{at:[0,-3.5,'S'],hold:CUT3_H.book},gideon:{at:[-1.78,-2.55,'E'],skin:'black'},hollis:{at:[-1.75,-1.11,'E'],skin:'black'},abel:{at:[1.78,-2.55,'W'],skin:'black'},silas:{at:[1.75,-1.11,'W'],skin:'black'},
  agnes:{at:[-1.12,-3.55,'S'],skin:'black',hold:CUT3_H.umbrella},ida:{at:[-3.2,-2.45,'E'],skin:'black'},otto:{at:[-4.85,-1.15,'E'],skin:'black',hold:CUT3_H.umbrella},nell:{at:[-3.1,-1.15,'E'],skin:'black'},dunn:{at:[-5.95,-.95,'E'],skin:'black'},orla:{at:[-4.35,.2,'E'],skin:'black',hold:CUT3_H.umbrella},
  cora:{at:[2.3,-3.5,'S'],skin:'black',hold:CUT3_H.umbrella},mae:{at:[3,-1.5,'W'],skin:'black'},pip:{at:[3.95,-1.35,'W'],skin:'black'},tobias:{at:[3.45,-.55,'W'],skin:'black'},ezra:{at:[4.8,-2.1,'W'],skin:'black'},june:{at:[6.35,-.85,'W'],skin:'black',hold:CUT3_H.umbrella},wes:{at:[5.75,-1.75,'W'],skin:'black'},della:{at:[5.35,.35,'W'],skin:'black'}};
CUT3.scenes.funeral={place:'churchyard',mark:'grave',off:[0,1.3],need:'plan',hour:10.4,set:'churchyard',light:'rain',look:'grey',wx:'drizzle',mus:'organ',fadeIn:1.8,cast:Object.assign({you:{at:[0,7,'N']}},CUT3_MOURN),beats:[
  {pose:{hollis:'both',silas:'both',gideon:'both',abel:'both'},fx:[cut3WallCrows,cut3Coffin,cut3Tails,cut3Ropes],run(C){C.cof={d:0,x:0,k:0,rope:1};C.north=false;C.act.pip.kid=1;cut3Hill(C);},cam:{x:-.8,z:2.3,k:1,t:0,xp:0,zp:1.6},wait:.5},   // in at the gate, and up to the grave with you
  {cam:{x:0,z:-1.7,k:1,t:5.6,e:'io',zp:-1.4},walk:{you:[[0,3],[.1,1.35]]},sp:1.5,face:{you:'N'},wait:[5,'walk']},
  {say:['hale','“...our brother, who kept us. He was up before any of us, and he was up after all of us.”','sad']},
  {say:['agnes','“You might say his name, Pastor.”','sad'],dir:{hale:'W'}},
  {wait:.7,emo:{hale:'...'}},
  {say:['hale','“He knows his name. So do we.”','think'],dir:{hale:'S'}},
  {cam:{x:0,z:-1.9,k:1,t:1.6,zp:-1.4,kp:1.5},sfx:'rope',wait:.6},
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
// ---- while she sees to your chin, those who come to the wake go: in ones and twos, out at the gate and away down the lane (story3.js, st3Leaving), the pastor last
function cut3Leaving(C,dt){if(!C.real||typeof st3Leaving!=='function')return;if(!C.off){const at={},by=[[1.4,.95],[2.6,.75]].map(q=>[q[0]+C.o.x,q[1]+C.o.z]);for(const id in C.act){const a=C.act[id],p=[a.x+C.o.x,a.z+C.o.z];if(ST3_GOES.has(id))at[id]=p;else by.push(p);}C.off=st3Leaving(at,by);}
  for(const id in C.off){const q=C.off[id],a=C.act[id];if(!a||q.on||!(C.t>=q.t+(q.w?C.rest:0)))continue;if(a.hold){if(!a.tk)a.tk={t:0,h:null};continue;}if(a.tk)continue;q.on=1;   // (an umbrella is folded first)
    cut3Pose(a,null,1);a.path=q.go.map(p=>[p[0]-C.o.x,p[1]-C.o.z]);a.own=1;a.face=null;}
  // (and nobody treads on the heels of whoever goes before them, or cuts in front of her or Everett: they slow down till there's room)
  const W=Object.keys(C.off).map(id=>C.act[id]).filter(a=>a&&a.own&&a.path);W.forEach((a,i)=>{const q=a.path[0],X=q[0]-a.x,Z=q[1]-a.z,to=Object.values(C.act).some(b=>b!==a&&b.path&&!(b.own&&W.indexOf(b)>i)&&Math.hypot(b.x-a.x,(b.z-a.z)*1.3)<.85&&(b.x-a.x)*X+(b.z-a.z)*Z>0)?.35:2.4;a.sp=a.own>1?a.sp+cut3Cl(to-a.sp,-dt*7,dt*7):to;a.own=2;});}
const cut3Out=C=>{const a=C.act.hale;return !C.off||!C.off.hale||a.z>4.9||C.bt>9;};   // (the last of them is through the gate)
CUT3.scenes.his_chin={tick:cut3Leaving,place:'churchyard',mark:'grave',off:[0,1.3],need:'plan',hour:10.4,set:'churchyard',light:'rain',look:'grey',wx:'drizzle',mus:'organ',cast:Object.assign({you:{at:[.1,1.35,'N']}},CUT3_MOURN,{hale:{at:[-2.35,-3.75,'E'],hold:null},hollis:{at:[-2.4,.7,'N'],skin:'black'},silas:{at:[2.95,-2.6,'S'],skin:'black'},gideon:{at:[-6.25,.75,'E'],skin:'black'},abel:{at:[4.05,1.15,'W'],skin:'black'}}),beats:[
  {fx:[cut3WallCrows,cut3Coffin],run(C){C.cof={d:1,x:0,k:0,rope:0};C.north=true;C.act.pip.kid=1;cut3Hill(C);C.earth=[[-6,2],[-1,5],[3,3],[7,8],[-9,9],[1,11]];},cam:{x:.6,z:.2,k:1,t:0},wait:.8},
  {walk:{mae:[[2.9,.55],[1.4,.95]]},face:{mae:'W'},sp:1.9,cam:{x:.9,z:.2,k:1.5,t:1.8,zp:.95},wait:'walk'},
  {dir:{you:'E'},wait:.5},
  {say:['mae','“You’re his. You’ve got his chin.”','sad']},
  {walk:{pip:[[3.4,.45],[2.6,.75]]},face:{pip:'W'},sp:2.4,wait:'walk'},
  {say:['pip','“Is it true he died in the—”','think']},
  {say:['mae','“Everett.”','angry'],dir:{mae:'E'},emo:{pip:'!'}},
  {say:['pip','“I was only asking.”','neutral'],dir:{pip:'S'}},
  {run(C){C.rest=C.t;},dir:{mae:'W'},ask:[['“He can ask.”',[{say:['mae','“Oh, he will. Give him a minute.”','happy'],dir:{pip:'W'}}]],['“It was good of you to come.”',[{say:['mae','“Everybody came. He’d have hidden in the barn.”','happy']}]]]},
  {cam:{x:.2,z:1.5,k:1,t:0},say:['mae','“There’s a wake at mine. Hot food, warm stove. Follow me down.”','happy']},
  {wait:cut3Out},
  {walk:{mae:[[.5,2.3],[0,3],[0,5.4]],pip:[[1.2,2.3],[.1,3],[.1,5.2]]},sp:1.8,wait:1.4},{dir:{you:'S'},wait:.9}]};
// ---------------------------------------------------------------- the farmhouse and its yard, laid out as the valley's is. [0,0]: the porch step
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
  {run(C){C.act.hale.low=1;C.post='N';},fx:[cut3Post(8,5.4),cut3LanG('step',1.5,.98,0)],cam:{x:.9,z:3,k:1,t:0,xp:-1.2,zp:3},wait:.9},
  {walk:{hale:[[-3,5.8],[-1.1,2.9],[.85,1]]},sp:2.1,face:{hale:'W'},cam:{x:.25,z:-1.3,k:2,t:4.2,e:'io',kp:1.5},wait:'walk'},
  {dir:{you:'E'},wait:.35},
  {say:['hale','“Good evening. I won’t come in. It’s a short paper.”']},
  {walk:{hale:[[2.05,.55]]},face:{hale:'S'},sp:1.2,sfx:'cloth',wait:'walk'},   // up close to the window, to have the light
  // it was in his book: his hand goes to it, and draws it out folded, and it opens
  {take:{hale:CUT3_H.paper},cam:{x:.6,z:-1.35,k:2,t:2.4,kp:2},light:[116,92,126],lt:14,wait:.3},{sfx:'page',wait:.8},
  {say:['hale','‘Kid. The farm is yours if you keep it through the Harvest.’','think']},
  {say:['hale','‘The house, the yard, the field, and the hill.’ “He’s underlined the hill.”','think']},
  {dir:{hale:'E'},wait:.55},{dir:{hale:'S'},wait:.3},
  {say:['hale','“Then there are three lines by themselves.”']},
  // the first two are the things themselves. The third hasn't anything to show, and it's him
  {flash:'#000',ft:.08,cam:{x:10.2,z:3.3,k:2,t:0,kp:1.5},say:['hale','‘Keep the field.’','think']},
  {flash:'#000',ft:.08,cam:{x:2.9,z:-3.6,k:3,t:0,kp:2.5},say:['hale','‘Keep the lamp lit.’','think']},
  {flash:'#000',ft:.08,cam:{x:1,z:-.85,k:3,t:0,kp:2.5},say:['hale','‘Never let it hear your name.’','sad']},
  {cam:{x:.6,z:-1.35,k:2,t:1.6},wait:.8},
  {ask:[['“Let what hear it?”',[{say:['hale','“It doesn’t say.”','think'],dir:{hale:'W'}}]],['“That’s a strange will.”',[{say:['hale','“He was a particular man.”','think'],dir:{hale:'W'}}]]]},
  {dir:{hale:'W'},say:['hale','“After the Harvest you may sell, or stay, or do as you like. That’s all of it.”']},
  {dir:{hale:'S'},wait:.3},{put:['hale'],sfx:'page',wait:.9},   // folded, and back into the book
  {dir:{hale:'E'},cam:{x:1.3,z:-1.35,k:2,t:2.4},light:'late',lt:9,wait:1.5},
  {say:['hale','“{name} Hollow keeps Hollow Acre now.”','wrong']},
  {wait:.45},{sfx:'crows',wait:.3},{emo:{hale:'!',you:'!'},dir:{you:'E'},wait:.55},   // heard, and then seen
  {card:'acre_dusk',w:{up:0},run(C){C.wide.w={up:C.t+.5};cut3PanTo(C,{x:396,y:232,z:1,t:3,p:{x:396,y:256}});},sfx:'crows',wait:2.9},
  {card:null,run(C){C.birds=0;C.lanOff={step:1};C.act.hale.lamp=0;},hold:{hale:CUT3_H.lantern},emo:{hale:null,you:null},wait:.5},
  {dir:{hale:'W',you:'E'},cam:{x:.6,z:-1.35,k:2,t:0},say:['you','“Why did you say it like that?”','think']},
  {say:['hale','“Habit. Keep the lamp lit.”','scared']},
  {dir:{hale:'S'},wait:.3},{sfx:'match',run(C){C.act.hale.lamp=1;},wait:.7},
  {walk:{hale:[[1,1.6],[-1.4,3.6],[-3.3,6.2],[-3.9,10],[-3.9,17]]},sp:1.9,dir:{you:'S'},cam:{x:-1.2,z:3.4,k:1,t:3.4,e:'io',xp:-1.6},light:'night',lt:5,wait:6.2},
  // the music stops in the middle of what it was saying. You're still looking down the lane after his light; the house is on your left hand, the post on your right
  {mus:'',mt:.02,run(C){C.act.hale.vis=false;},cam:{x:4.1,z:1.7,k:1,t:0,xp:3.9},wait:2.6},
  {flash:'#000',ft:.2,sfx:'creak',run(C){C.post='W';},wait:1.5},   // its head has come round to the house
  {emo:{you:'!'},dir:{you:'E'},wait:1.1},
  {flash:'#000',ft:.3,sfx:['low','creak'],run(C){C.post='T';C.act.you.emo=null;},cam:{x:7.6,z:1.9,k:2,t:0},wait:.25},   // and then to you
  {mus:'wind',cam:{x:7.8,z:1.5,k:2.5,t:6.5,e:'lin'},wait:4.2}]};

// ---------------------------------------------------------------- Coyle's, the day of the funeral: the lamps lit at noon. [0,0]: inside the door
const CUT3_WAKE={hollis:{at:[-3.6,-1.7,'E'],skin:'black',hold:CUT3_H.mug},silas:{at:[-1.9,-1.8,'W'],skin:'black',hold:CUT3_H.plate},gideon:{at:[-2.7,-1,'N'],skin:'black'},abel:{at:[-2.8,-2.4,'S'],skin:'black'},
  mae:{at:[2,-7.4,'S'],skin:'black'},pip:{at:[6.8,-8.3,'S'],skin:'black'},tobias:{at:[6.2,-2.2,'W'],skin:'black'},hale:{at:[6.4,-5.3,'W']},
  agnes:{at:[-5.9,-1.3,'N'],skin:'black'},ida:{at:[2.6,-6.5,'S'],skin:'black'},otto:{at:[.9,-4.2,'E'],skin:'black',hold:CUT3_H.mug},ezra:{at:[4.2,-4.2,'W'],skin:'black'},june:{at:[.6,-8.5,'W'],skin:'black'},dunn:{at:[-1.3,-8.4,'E'],skin:'black'},
  cora:{at:[-2.3,-7.5,'W'],skin:'black'},nell:{at:[-4.6,-7.1,'E'],skin:'black'},wes:{at:[3.8,-1.6,'E'],skin:'black'},della:{at:[4.7,-1.5,'W'],skin:'black'}};
// every face in the room turned to one person; and back again to what they were doing
const cut3AllTo=(C,id,but)=>{const y=C.act[id];for(const a of Object.values(C.act)){if(a.id===id||(but||[]).includes(a.id))continue;a.was=a.dir;a.pose=null;a.dir=cut3Dir(y.x-a.x,y.z-a.z);}},cut3AllBack=(C,but)=>{for(const a of Object.values(C.act))if(a.was&&!(but||[]).includes(a.id)){a.dir=a.was;a.was=null;}};
// in Coyle's own room ([0,0]: inside its door). Everybody stands clear of the furniture, and every way through the room is clear of them
CUT3.scenes.wake={real:1,room:'store',mark:[9,10.5],mus:'murmur',fadeIn:.9,cast:Object.assign({you:{at:[0,1.2,'N'],vis:false}},CUT3_WAKE),beats:[
  {run(C){C.act.pip.kid=C.act.tobias.kid=1;cut3Pose(C.act.agnes,'eat');},cam:{x:-2.75,z:-1.9,k:2,t:0,kp:1.5},wait:1.1},
  {say:['hollis','“—so I told him, that jack’s older than the truck, and he says—”','happy']},
  {sfx:'doorbell',mus:'',mt:.05,run(C){const y=C.act.you;y.vis=true;y.x=0;y.z=.4;C.hush=1;},cam:{x:0,z:-2.9,k:1.5,t:0,kp:1.5},walk:{you:[[0,-.55]]},sp:1.4,face:{you:'N'},wait:.45},
  {sfx:'heads',run(C){cut3AllTo(C,'you');},wait:1.5},   // the talk stops, and every face in the room is turned to you
  {cam:{x:0,z:-2.2,k:2,t:1.8,kp:1.5},sfx:'clink',wait:1.5},
  {mus:'murmur',run(C){cut3AllBack(C,['mae','hollis']);C.hush=0;cut3Pose(C.act.agnes,'eat');},emo:{hollis:'...'},wait:.5},   // and then it starts again, a little too loud
  {run(C){C.act.hollis.dir='E';},walk:{mae:[[.3,-5.8],[.15,-3.1],[-.6,-1.9],[-.95,-.85]]},sp:2.8,face:{mae:'E'},wait:'walk'},{dir:{you:'W'},wait:.35},
  {dir:{mae:'N'},say:['mae','“Everybody, this is Elias’s. Be nice.”','happy']},
  {run(C){for(const id of ['silas','ida','ezra','otto','cora','wes'])if(C.act[id])C.act[id].dir=cut3Dir(-C.act[id].x,-.5-C.act[id].z);},emo:{silas:'heart',otto:'note'},dir:{mae:'E'},wait:.8},
  {say:['mae','“Say hello to three people, then there’s pie. That’s the toll.”','happy']},
  {cam:{x:0,z:-2.9,k:1.5,t:1.6},run(C){cut3AllBack(C);C.act.agnes.dir='N';C.act.ida.dir='S';},walk:{mae:[[-.6,-1.9],[.15,-3.1],[.3,-5.8]]},sp:1.8,dir:{you:'N'},wait:1.3}]};
CUT3.scenes.wake_end={real:1,room:'store',mark:[9,10.5],mus:'murmur',cast:Object.assign({you:{at:[-.3,-1.15,'N']}},CUT3_WAKE,{mae:{at:[3.6,-6.4,'W'],skin:'black'},ida:{at:[2.6,-6.5,'E'],skin:'black'}}),beats:[
  {run(C){C.act.pip.kid=C.act.tobias.kid=1;},cam:{x:4.4,z:-5,k:2,t:0,xp:5,kp:1.5},wait:.7},
  // he comes the whole way across the room to you, and the talk drops as he passes
  {walk:{hale:[[4.3,-5.6],[1.5,-5.75],[.3,-4.9],[.2,-2.9],[.65,-1.1]]},sp:1.75,face:{hale:'W'},cam:{x:.2,z:-2.1,k:2,t:5.4,e:'io',kp:1.5},wait:1},
  {dir:{mae:'S',ezra:'N'},wait:.9},{dir:{ida:'S',otto:'N'},wait:1.6},{dir:{silas:'E'},wait:'walk'},{dir:{you:'E'},wait:.3},
  {say:['hale','“A good turnout. He’d have hated it.”','neutral'],walk:{pip:[[7.1,-7.9],[7.1,-6.8],[1.6,-5.8],[.25,-4.9]]},sp:2.6,face:{pip:'S'}},   // (Pip comes over, and waits till the pastor has gone)
  {say:['hale','“There’s a will. I’ll read it to you on your porch this evening.”','neutral']},
  {dir:{hale:'S'},wait:.25},{walk:{hale:[[.2,-.3],[0,.4]]},exit:{hale:'doorbell'},sp:1.7,wait:'walk'},{dir:{silas:'W',otto:'E',ezra:'W',mae:'W',ida:'E'},wait:.3},
  {walk:{pip:[[.15,-3.5],[-.9,-2.2],[-1.25,-1.15]]},sp:3,face:{pip:'E'},cam:{x:-.5,z:-1.8,k:2,t:1.6,kp:2},wait:'walk'},
  {dir:{you:'W'},take:{pip:CUT3_H.paper},wait:.3},{sfx:'page',wait:.6},{pose:{pip:'give'},wait:.4},   // out of his pocket, open, and held out
  {say:['pip','“I made you this. It’s better than the real one.”','happy']}]};
// ---------------------------------------------------------------- the valley from the rim, the morning after rain: seven pictures one behind the other
// (tools/art2x/reset/valleypic.py, on the game's own plan of the valley), and what moves in them. p: how far off a plane lies; whatever has one p moves as one. box: all that a moving thing can ever cover [x,y,w,h]. mix: it lays light or shade over what is under it (such a painting never moves by the chip)
const CUT3_VALLEY_PICS=['sky','range','land','via','slope','near','boughs'].map(n=>'valley_'+n);
function cut3ValleyMake(){const I=n=>cut3Im('valley_'+n);
  return [{c:I('sky'),p:.2},{c:I('range'),p:.35},{c:I('land'),p:.75},{p:.75,draw:cut3Falls,box:[384,256,34,40]},{p:.75,draw:cut3Smokes,box:[256,236,360,166]},{p:.75,draw:cut3Train,box:[0,180,616,66]},{c:I('via'),p:.75},{c:I('slope'),p:.88},{c:I('near'),p:1},{p:1,draw:cut3RimCast,box:cut3RimBox},{c:I('boughs'),p:1.35,y:30}];}
// the water of the painted falls under the bridge: two drops, one below the other, and the pool
function cut3Falls(g,t){const K=['#9ab6c4','#cbd8d2','#e7e6d4'];for(const [x0,n,y0,y1] of [[394,3,260,270],[399,4,272,284],[394,1,273,284]])for(let i=0;i<n;i++){const h=x0+i,o=t*(20+cut3Hn(h,1)*7)+cut3Hn(h,2)*40,L=6+cut3Hn(h,3)*4;
    for(let y=y0;y<y1;y++){const u=(((y-o)%L)+L)%L/L;g.fillStyle=K[u<.4?2:u<.8?1:0];g.fillRect(h,y,1,1);}}
  for(let i=0;i<7;i++){const u=(t*.3+i/7)%1,w=Math.round(2+u*4);g.fillStyle=`rgba(231,230,212,${(.8*(1-u)).toFixed(2)})`;g.fillRect(Math.round(400+(cut3Hn(i,3)-.5)*20*(.3+u)-w/2),284+Math.round(u*4),w,1);}}
// the train: long, black, its windows lit. C.train: when it came onto the bridge. Its wheels run on the coping (y 244), and at x 608 it is in the tunnel
function cut3Train(g,t,C){if(C.train===undefined)return;const u=C.t-C.train,v=34,hx=-20+u*v,dy=244,c='#100e16',m='#2a2834',lt='#ffcf7c';g.save();g.beginPath();g.rect(0,0,608,400);g.clip();
  // steam: each puff stays about where the chimney let it go, grows round and thins; in the tunnel there are no new ones
  for(let i=33;i>=0;i--){const s=((u*.9+i*.41)%14)/.9,x0=hx+16-s*v,x=Math.round(x0+s*4);if(s>u+1||x0>606||x<-40)continue;const q=s/15.6,r=Math.round(2+s*.62),y=Math.round(dy-15-s*2.2-r*.5+Math.sin(i*2.2)*1.6),a=q<.12?.92:q<.3?.72:q<.5?.5:q<.75?.3:.14;
    for(let k=-r;k<=r;k++){const w=Math.round(Math.sqrt(r*r-k*k+r*.6));g.fillStyle=k<0?`rgba(238,234,226,${a})`:k<r*.55?`rgba(204,202,206,${a})`:`rgba(160,158,172,${a})`;g.fillRect(x-w,y+k,w*2+1,1);}}
  for(let i=0;i<13;i++){const x=Math.round(hx)-32-i*29;if(x<-40||x>610)continue;cut3P(g,x,dy-9,27,8,c);cut3P(g,x+1,dy-10,25,1,m);cut3P(g,x+27,dy-3,2,1,c);cut3P(g,x+3,dy-1,5,1,'#000');cut3P(g,x+19,dy-1,5,1,'#000');for(let k=0;k<6;k++)if(i!==0)cut3P(g,x+2+k*4,dy-7,2,2,(i*7+k*3)%11===0?'#3a3440':lt);}
  const x=Math.round(hx);cut3P(g,x-4,dy-8,26,7,c);cut3P(g,x-3,dy-9,22,1,m);cut3P(g,x-5,dy-12,8,11,c);cut3P(g,x-6,dy-13,10,1,m);cut3P(g,x-3,dy-10,4,3,lt);cut3P(g,x+15,dy-13,3,5,c);cut3P(g,x+8,dy-10,3,2,c);cut3P(g,x+22,dy-7,2,5,m);cut3P(g,x+23,dy-6,1,2,'#fff2c0');cut3P(g,x+22,dy-1,4,1,c);g.restore();
  const a=Math.max(608,x-32-12*29),b=Math.min(615,x+24);if(b>a)cut3P(g,a,dy-10,b-a,10,'#1c1626');}
// the smoke of the chimneys in the town and round it, where somebody is at home (none at Hollow Acre)
const CUT3_CHIM=[[422,326,1],[403,326,.9],[474,325,1],[532,327,1],[548,327,.8],[422,337,1.1],[592,292,.8],[266,396,1],[365,272,.7]];
function cut3Smokes(g,t){CUT3_CHIM.forEach(([x0,y0,k],s)=>{for(let i=0;i<8;i++){const u=(t*.09+i/8+s*.13)%1,a=u<.35?.5:u<.7?.32:.15,r=(.8+u*2.4)*k;g.fillStyle=`rgba(236,236,228,${a})`;g.fillRect(Math.round(x0+1+(u*14+Math.sin(u*7+s)*1.6)*k-r),Math.round(y0-1-u*22*k-r),Math.max(1,Math.round(r*2)),Math.max(1,Math.round(r*2)));}});}
// the car on the pull-off and you at the edge, the same as on the set behind it
function cut3RimCast(g,t,C){if(C.setN!=='rim')return;const [ax,ay]=CUT3.wides.valley_rain.anchor;for(const a of Object.values(C.act).filter(a=>a.vis).sort((a,b)=>a.z+(a.dz||0)-b.z-(b.dz||0)))cut3Who(g,a,Math.round(ax+a.x*PPM),Math.round(ay+a.z*PPM),C);}   // (whoever stands farther off first: you get out behind the car)
function cut3RimBox(C){let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;if(C.setN==='rim'){const [ax,ay]=CUT3.wides.valley_rain.anchor;for(const a of Object.values(C.act)){if(!a.vis)continue;const x=Math.round(ax+a.x*PPM),y=Math.round(ay+a.z*PPM),w=a.draw?130:50;x0=Math.min(x0,x-w);x1=Math.max(x1,x+w);y0=Math.min(y0,y-(a.draw?130:110));y1=Math.max(y1,y+(a.draw?60:24));}}return x1>x0?[x0,y0,x1-x0,y1-y0]:[0,0,0,0];}
// rest: the one place the camera draws back to, and stays: the valley with its bridge, the train's way into the tunnel, and you at the fence, from head to foot
CUT3.wides.valley_rain={w:900,h:640,anchor:[420,492],rest:{x:470,y:327,z:1},tall:{x:470,y:327,z:1},vig:.35,pics:CUT3_VALLEY_PICS,make:cut3ValleyMake};
// ---------------------------------------------------------------- the drive in. The car: vehicles3.js draws it, in whatever turn it is; here only the spray off the wet
const cut3Car=o=>Object.assign({yaw:0,by:0,hw:0,sh:false,draw(g,x,y,t,C,a){const v=a.v||0;veh3Car(g,x,y,t,C,a);
  if(v>2)for(let i=0;i<14;i++){const u=(t*3.2+cut3Hn(i,3))%1,r=a.yaw*Math.PI/180,bx=-Math.cos(r)*58,bz=-Math.sin(r)*52;cut3P(g,Math.round(x+bx-Math.cos(r)*u*34+(cut3Hn(i,4)-.5)*26*Math.abs(Math.sin(r))),Math.round(y+16+bz-Math.sin(r)*u*30-Math.sin(u*3.14)*(5+cut3Hn(i,5)*9)),2,1,a.dry?(i&1?'rgba(196,170,130,.5)':'rgba(150,126,96,.45)'):i&1?'rgba(214,224,226,.8)':'rgba(168,182,190,.7)');}}},o);
CUT3.sets.rim={wide:'valley_rain',x0:0,z0:0,bg:'#3c3e48'};   // (all of it is the painting, with the car and you in it: cut3RimCast)
// a way that is driven: near the same points, without a corner in it. What lies flat is drawn three quarters as deep as it is long, so all of it is reckoned on the ground as it lies there (z / .75): how long
// the way is, how it bends, where the nose points. Each of its points is the mean of the way about it, weighted like a bell, sg paces wide: so a bend grows and falls away evenly. q: a point every tenth of a pace; k: how
// far it turns there, in a pace, the same way softened; p: the same line in the picture's own paces, as few points as will do, for whoever paints the road
function cut3Curve(pts,sg){const st=.1,G=pts.map(p=>[p[0],p[1]/.75]),walk=P=>{const o=[P[0]];let r=0;for(let i=1;i<P.length;i++){const a=P[i-1],b=P[i],L=Math.hypot(b[0]-a[0],b[1]-a[1]);if(!L)continue;for(r+=L;r>=st;r-=st)o.push([b[0]-(b[0]-a[0])*(r-st)/L,b[1]-(b[1]-a[1])*(r-st)/L]);}return o;};
  const soft=(A,s)=>{const n=Math.ceil(s*3/st),w=[];let W=0;for(let j=-n;j<=n;j++){const v=Math.exp(-j*j*st*st/2/s/s);w.push(v);W+=v;}const N=A.length-1,at=i=>i<0?A[0].map((v,c)=>2*v-A[Math.min(N,-i)][c]):i>N?A[N].map((v,c)=>2*v-A[Math.max(0,2*N-i)][c]):A[i];
    return A.map((_,i)=>{const o=A[0].map(()=>0);for(let j=-n;j<=n;j++){const q=at(i+j),v=w[j+n]/W;for(let c=0;c<o.length;c++)o[c]+=q[c]*v;}return o;});};
  const q=walk(soft(walk(G),sg)),k0=q.map((p,i)=>{const a=q[Math.max(0,i-1)],b=q[Math.min(q.length-1,i+1)],u=[p[0]-a[0],p[1]-a[1]],v=[b[0]-p[0],b[1]-p[1]];return [Math.abs(Math.atan2(u[0]*v[1]-u[1]*v[0],u[0]*v[0]+u[1]*v[1]))/st];}),k=soft(k0,2.4).map(v=>Math.max(0,v[0]));
  const thin=(a,b)=>{let m=0,w=0;for(let i=a+1;i<b;i++){const d=cut3Seg(q[i][0],q[i][1],q[a],q[b]);if(d>m){m=d;w=i;}}return m>.02?thin(a,w).concat(thin(w,b).slice(1)):[q[a],q[b]];};
  return {st,q,k,L:(q.length-1)*st,p:thin(0,q.length-1).map(p=>[p[0],p[1]*.75])};}
const cut3On=(K,s)=>{const u=cut3Cl(s/K.st,0,K.q.length-1.001),i=Math.floor(u),f=u-i,a=K.q[i],b=K.q[i+1];return [a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f];};
// how fast it is let into a bend: slower the more it bends, and that changes as softly as the bend does
const cut3Slow=(K,s,sp)=>sp/Math.sqrt(1+sp*sp*K.k[cut3Cl(Math.round(s/K.st),0,K.k.length-1)]/6);
// where along it this spot is nearest
const cut3Near=(K,x,z)=>{let m=1e9,w=0;K.q.forEach((p,i)=>{const d=Math.hypot(p[0]-x,p[1]-z/.75);if(d<m){m=d;w=i;}});return w*K.st;};
const CUT3_RAMP=cut3Curve([[-38,-5],[-9,-5],[-3.6,-4.3],[.6,-2.2],[3,1.2],[3.8,5],[3.9,30]],2.2);
CUT3.sets.ramp={x0:-36,z0:-15,bg:'#2c3a26',road:CUT3_RAMP.p,
  make(){const rd=cut3Way(this.road,2.05),wet=(x,z)=>rd(x,z)-1.1;return cut3Ground(62,42,-36,-15,'grass',[['forest',(x,z)=>rd(x,z)+2.1,2.8,1],['gravel',(x,z)=>rd(x,z)+.4,.7,1],['tar',rd,.05]],(g,X,Z)=>{cut3Dress(g,X,Z,[-36,-14,26,26],640,(x,z)=>rd(x,z)>-.6,.5);
      // the wet shining on it, its two lines, and the crack that crosses it
      for(let i=0;i<1100;i++){const x=-36+cut3Hn(i,1)*62,z=-15+cut3Hn(i,2)*42,q=rd(x,z);if(q<.25)continue;const n=cut3Fbm(x*.5,z*1.6,2);if(n<.5)continue;cut3P(g,X(x),Z(z),6+cut3Hn(i,3)*18|0,1+(i&1),i&3?'rgba(150,166,180,.26)':'rgba(206,216,220,.34)');}
      for(let d=0;d<CUT3_RAMP.L;d+=.06){const [x,v]=cut3On(CUT3_RAMP,d);if(d%1.6<.86)cut3P(g,X(x)-1,Z(v*.75)-1,3,3,cut3Hn(d*40|0,4)>.2?'#c8b070':'#9a8a60');}});},
  // (nothing stands between you and the car: behind the road the trees, before it only what is lower than the road, and the inside of the bend is open)
  props:[...[[-34,-8.9,'oak_russet'],[-30.2,-9.3,'maple_gold'],[-26,-8.7,'maple_orange'],[-21.6,-9.2,'maple_red'],[-17.4,-8.6,'oak_russet'],[-13.4,-9.4,'maple_orange'],[-9.4,-8.6,'maple_gold'],[-5.4,-8.9,'maple_red'],[-1.2,-7.8,'oak_russet'],[3,-7.4,'spruce_0'],[5.6,-5.2,'maple_orange'],[9,-2.6,'maple_red'],[9.2,2.2,'oak_russet'],[9.8,6.6,'maple_gold'],[9.2,11.6,'maple_red'],[10.4,16.2,'spruce_0'],[12.6,-6.6,'maple_gold'],[13.6,0,'spruce_1'],[14.6,5,'maple_orange'],[15,11,'oak_russet'],
    [-33,3.4,'maple_red'],[-27.6,4.2,'oak_russet'],[-22,3.2,'maple_orange'],[-16.6,4,'maple_red'],[-11.4,3.6,'maple_gold'],[-6.6,5.6,'oak_russet'],[-3.4,9.6,'maple_red'],[-8,10.4,'spruce_1'],[-3.8,15.4,'maple_orange'],[-13,8.6,'oak_russet'],[-8.6,15,'maple_red']].map(([x,z,s])=>({s,x,z})),{s:'sign:MARROW HOLLOW',x:.5,z:9.2},{s:'bush_red',x:-.4,z:4.6},{s:'bush_gold',x:7,z:6.6},{s:'bush_green',x:6.8,z:-3.6}]};
// the card on the seat beside you
CUT3.wides.seat_card={w:760,h:560,anchor:[380,280],rest:{x:380,y:286,z:1},vig:.35,pics:['seat_card','seat_card_lit'],make(){return [{c:cut3Im('seat_card'),p:1},{p:1,draw(g,t){
    // the light of the road comes and goes through the side window: bars of it, and in a bar you see the same seat drawn in the light
    const im=cut3Im('seat_card_lit');if(!im.naturalWidth)return;for(let i=0;i<4;i++){const w=[96,190,64,130][i],x0=Math.round(-330+((t*.42+[0,.24,.55,.76][i])%1)*1420);
      for(let y=0;y<560;y+=3){const a=Math.max(0,x0+186-y/3|0),b=Math.min(760,x0+186+w-y/3|0);if(b>a)g.drawImage(im,a,y,b-a,3,a,y,b-a,3);}}}}];}};
CUT3.scenes.drive_in={set:'rim',light:'day',mus:'',fadeIn:1.6,cast:{car:cut3Car({at:[-19,.1,'E']}),you:{at:[-3.3,-.7,'N'],vis:false}},beats:[
  {run(C){C.drv={a:-19,b:-3.5,t0:C.t,T:3.6};C.act.car.v=6;},cam:{x:-1.2,z:-1.15,k:2,t:0,xp:-1.4,kp:2},sfx:[['engine',1]],wait:2.9},
  {sfx:'brake',wait:1.1},
  {sfx:[['engine',0],'latch'],wait:.55},
  {rise:{you:[-3.3,-.7,'E']},wait:.75},{walk:{you:[[-1,-.66],[1.19,-.6]]},sp:1.5,face:{you:'N'},cam:{x:-.6,z:-1.15,k:2,t:3,xp:.3},wait:'walk'},
  {wait:.5},
  {wide:'valley_rain',from:[0,0],t:6.2,mus:'valley',run(C){C.train=C.t-4.5;},wait:'wide'},
  {sfx:'whistle',wait:8.4},   // the picture stands still: what moves is the train on its way into the tunnel, the smoke, the water
  {wide:null,from:[0,0],t:2.6,wait:'wide'},
  {dir:{you:'S'},wait:.35},{walk:{you:[[-1,-.66],[-2.6,-.72]]},sp:2.2,wait:.9},
  {card:'seat_card',sfx:[['engine',1],'latch'],wait:4.4},
  {card:null,set:'ramp',gone:['you'],run(C){C.drv=null;C.act.car.v=7;C.ride={d:16,sp:7.4,p:CUT3_RAMP};cut3Ride(C,0);C.cam.x=C.act.car.x+3;C.cam.z=C.act.car.z+.4;},cam:{k:1.5,t:0,kp:1},wx:'leaves',wait:3.7},
  {sfx:'bell1',run(C){C.ride.hold=1;},cam:{x:2.9,z:7.4,k:1.5,t:2.5,e:'io',kp:1},wait:3.2},   // (the camera goes ahead to the sign, but never so far that the car is out of the picture)
  {fade:[1,1.2],sfx:[['engine',0]],wait:1.2}],
  tick(C,dt){const c=C.act.car;if(!c)return;if(C.drv){const q=C.drv,u=cut3Cl((C.t-q.t0)/q.T,0,1),w=C.t-q.t0-q.T;c.x=q.a+(q.b-q.a)*(1-Math.pow(1-u,2.1));c.v=u<1?7*(1-u):0;c.by=w>0?2.4*Math.exp(-w*5)*Math.sin(w*16):0;}
    if(C.ride)cut3Ride(C,dt);}};
// along a road (cut3Curve): both its axles stand on it, so its nose points where the road goes, and nothing trails behind; the camera comes after, with a little weight
function cut3Ride(C,dt){const r=C.ride,c=C.act.car,K=r.p;r.v=cut3Slow(K,r.d,r.sp);r.d+=r.v*dt;c.v=r.v;const a=cut3On(K,r.d-1.2),b=cut3On(K,r.d+1.2),y=Math.atan2(b[1]-a[1],b[0]-a[0]);c.x=(a[0]+b[0])/2;c.z=(a[1]+b[1])/2*.75;c.yaw=y*180/Math.PI;
  if(!r.hold&&dt){const T=cut3Tall()?1.6:2.6,tx=c.x+Math.cos(y)*T,tz=c.z+Math.sin(y)*T*.75,k=1-Math.exp(-dt*2.6);C.cam.x+=(tx-C.cam.x)*k;C.cam.z+=(tz-C.cam.z)*k;}}
// ---------------------------------------------------------------- close-ups: solid things, painted twice, by the moon and by the flame, and shown through
// the light the flame throws
const CUT3_BR={warm:cut3Rmp('#24120a','#54300f','#8e5a1a','#c48a2c','#ecbc54','#ffe9a4'),cool:cut3Rmp('#06070e','#0b0d18','#121626','#1c2236','#2a344c','#465470')};
// a turned thing (a lamp, its glass, a lantern): r(y) its half width at each height
function cut3Turn(R,cx,y0,y1,r,rm,o){o=o||{};const n=rm.length;for(let y=y0;y<=y1;y++){const w=r(y-y0);if(w<.6)continue;const dr=(r(y-y0+1)-r(y-y0-1))/2;for(let x=-Math.floor(w);x<=w;x++){const u=x/w,nz=Math.sqrt(1-u*u);let v=(o.b||.26)+(o.l||.5)*Math.max(0,u*(o.lx===undefined?-.5:o.lx)+nz*.55-dr*(o.ly||.35))+(o.sp&&Math.abs(u-(o.su||-.42))<.09?.42:0)+(Math.abs(u)>.9?-.18:0);const c=rm[cut3Cl(Math.floor(v*n+CUT3_BAY[(y&3)*4+((cx+x)&3)]*.5),0,n-1)];if(o.a)R.mix(cx+x,y,c,o.a*(Math.abs(u)>.86?2.4:1));else R.set(cx+x,y,Math.floor(w)-Math.abs(x)<1?rm[0]:c);}}}
// a flame: a leaf of light, h high, leaning
function cut3Flame(g,x,y,h,t,lean){const w=h*.27;for(let j=0;j<h;j++){const u=j/h,q=w*Math.sin(Math.pow(u,.62)*Math.PI)*(1-.25*u),dx=Math.sin(t*7+u*3)*u*u*h*.07+(lean||0)*u*u,X=Math.round(x+dx),Y=Math.round(y-j),W=Math.max(.5,q);cut3P(g,Math.round(X-W),Y,Math.round(W*2)||1,1,u>.8?'#ff9a3c':'#ffb84e');if(q>1.6)cut3P(g,Math.round(X-W*.62),Y,Math.max(1,Math.round(W*1.24)),1,'#ffe08a');if(u<.62&&u>.1&&q>2.4)cut3P(g,Math.round(X-W*.3),Y,Math.max(1,Math.round(W*.6)),1,'#fffbe8');if(u<.13)cut3P(g,Math.round(X-W*.6),Y,Math.max(1,Math.round(W*1.2)),1,'#6a86d0');}}

// ---- the window, and the lamp in it. The view through the glass is the hill, and the thing on it with its back to the house
const CUT3_LP={x:372,y:330,W:760,H:560};   // the foot of the lamp, on the sill
// the night it runs dry: a saucer under it, brimming, and nobody on the post
function* cut3LampMake(){const {W,H,x:LX,y:LY}=CUT3_LP,out={};
  for(const m of ['cool','warm']){const R=cut3Ras(W,H),w=m==='warm',PL=w?cut3Rmp('#2a130c','#4a2412','#743e1e','#a0602e','#cc8a48','#eeb46a'):cut3Rmp('#040409','#07070f','#0b0c17','#101221','#161a2c','#1d2338'),PN=w?cut3Rmp('#3a2418','#6a4a30','#9a7650','#c4a078','#e8c89c','#fae6c0'):cut3Rmp('#0a0b14','#10131f','#181d2d','#22293d','#2e3750','#3c4866');
    // the wall, papered; the window's frame and its four panes; the sill
    for(let y=0;y<H;y++)for(let x=0;x<W;x++){let v=.38+(cut3Fbm(x/24,y/24,2)-.5)*.3;const st=((x+4)%26);if(st<2)v-=.14;if(((x%26)-13)**2+(((y+((x/26|0)&1)*17)%34)-17)**2<9)v+=.16;v-=Math.hypot((x-LX)/900,(y-LY+60)/800);R.set(x,y,R.q(PL,cut3Cl(v,0,.99),x,y,.7));}yield;
    const wx0=214,wx1=560,wy0=22,wy1=346;for(let y=wy0;y<wy1;y++)for(let x=wx0;x<wx1;x++){const e=Math.min(x-wx0,wx1-1-x,y-wy0,wy1-1-y),mx=Math.abs(x-387),my=Math.abs(y-176);if(e<16||mx<6||my<6){let v=.5+(cut3Vn(x/3,y/18)-.5)*.2;if(e<16)v+=(e<2?-.36:e<5?.2:e>13?-.28:0);else{const q=mx<6?mx:my;v+=q>4?-.3:q<2?.16:0;}v+=(x-LX)*(w?-.0007:.0003);R.set(x,y,R.q(PN,cut3Cl(v,0,.99),x,y,.5));continue;}
      // night outside: the sky, the hill, him
      let c;const hy=236+Math.pow((x-470)/130,2)*26;const sk=cut3Rmp('#070a18','#0b1024','#111932','#1a2643','#263655','#354a6c');if(y>hy)c=R.q(cut3Rmp('#03040a','#060812','#0a0e1b','#101626'),cut3Cl(.5-(y-hy)/160+(cut3Hn(x,y>>1)-.5)*.3+(y-hy<2?.5:0),0,.99),x,y,.8);else{const d=Math.hypot(x-508,y-104);c=d<19?(cut3Vn(x/6,y/6)>.62?[204,214,226]:[232,238,240]):R.q(sk,cut3Cl(.12+(y-40)/270+Math.max(0,1-d/120)*.5,0,.99),x,y,1);if(cut3Hn(x,y)>.9983&&d>30)c=[190,204,236];}
      if(w){const rf=Math.max(0,1-Math.hypot((x-LX-34)/60,(y-LY+104)/74));c=cut3Mix(c,[255,176,86],rf*.5);}R.set(x,y,c);}yield;
    {const S='#04050b',X=470,Y=240;const p=(x,y,a,b)=>R.box(X+x,Y+y,a,b,cut3Hx(S));p(-1,-52,3,54);p(-17,-40,35,2);R.box(X-17,Y-41,34,1,[64,82,110]);}
    for(let y=wy1-2;y<H;y++)for(let x=0;x<W;x++){const d=y-wy1+2,bd=d<44;if(!bd&&d<52){R.set(x,y,PL[0]);continue;}if(!bd){let v=.3+(cut3Vn(x/40,y/2.2)-.5)*.3-(d-52)/300-Math.abs(x-LX)/1300;if(((x+20)%118)<2)v-=.24;R.set(x,y,R.q(PL,cut3Cl(v,0,.99),x,y,.7));continue;}let v=.74-d/110+(cut3Vn(x/46,y/1.7)-.5)*.34-Math.abs(x-LX)/1200;if(d<2)v-=.3;if(d>39)v+=.16;if(d>42)v-=.5;R.set(x,y,R.q(PN,cut3Cl(v*.86,0,.99),x,y,.6));}yield;
    // curtains, drawn back; what he keeps on the sill: a seed packet, a tin mug
    for(const [x0,s] of [[176,1],[598,-1]])for(let y=0;y<360;y++){const hw=30+Math.pow(Math.abs(y-250)/250,1.4)*46+(y>250?(y-250)*.1:0);for(let i=0;i<hw;i++){const x=x0+s*(i-22),f=Math.sin(i*.42+y*.012)*.5+.5;const cr=w?cut3Rmp('#5a3420','#94603a','#c89460','#ecc488','#ffe8b8'):cut3Rmp('#06060d','#0b0b16','#111322','#191d30','#232a42');R.set(x,y,R.q(cr,cut3Cl(.16+f*.62+(i>hw-3?-.2:0)-(((i+y)%16)<1?.1:0)-Math.abs(x-LX)/900,0,.99),x,y,.6));}}
    cut3Saucer(R,LX,LY+11,w);
    const ly=LY;   // the lamp: foot, stem, the font with its oil, the burner and its key
    cut3Turn(R,LX,ly-12,ly+14,y=>y<4?30-Math.pow(4-y,1.6):y<17?31+y*.22:35-(y-17)*.4,CUT3_BR[m],{sp:1,ly:.5});cut3Turn(R,LX,ly-34,ly-11,y=>7+Math.pow(Math.abs(y-11)/11,2)*12+(Math.abs(y-10)<3?4:0),CUT3_BR[m],{sp:1});cut3Turn(R,LX,ly-82,ly-32,y=>{const u=(y-25)/26;return 37*Math.sqrt(Math.max(.02,1-u*u*.93));},w?cut3Rmp('#2a1810','#6a4420','#a8782e','#dcaa50','#f8d890','#fff4d0'):cut3Rmp('#070912','#0d111e','#161c2e','#222b42','#35425e','#56688a'),{sp:1,su:-.5,b:.3});
    cut3Turn(R,LX,ly-98,ly-80,y=>y<4?15:y<9?18:y<14?14:20,CUT3_BR[m],{sp:1});R.box(LX+17,ly-90,16,3,CUT3_BR[m][2]);R.box(LX+31,ly-94,5,11,CUT3_BR[m][3]);R.box(LX+31,ly-94,5,1,CUT3_BR[m][4]);R.box(LX-5,ly-102,11,5,w?[70,44,30]:[14,16,28]);
    const tn=w?cut3Rmp('#2e2822','#5e564a','#948a76','#c8bc9e','#f0e6c6'):cut3Rmp('#080a13','#0f1320','#1a2032','#283148','#3e4a66');cut3Turn(R,250,ly-22,ly+18,y=>17-(y===0?1:0)+(y>37?1:0),tn,{sp:1,lx:.5,su:.4});for(let a=0;a<40;a++){const q=a/40*6.28;R.box(231+Math.cos(q)*8,ly-3+Math.sin(q)*11,2,2,tn[1]);}
    out[m]=R.done();yield;}
  // the glass, on its own; the hand, holding a match; the hand, empty
  const gl=cut3Ras(90,130);cut3Turn(gl,45,4,118,y=>y<40?13+y*.02:y<96?13+Math.sin((y-40)/56*3.14)*15:14,cut3Rmp('#8a6a4a','#c89a5e','#f0c884','#fff0c8','#ffffff'),{a:.13,sp:1,su:-.55,b:.5});for(const x of [-13,13])for(let y=0;y<115;y++){const r=y<40?13+y*.02:y<96?13+Math.sin((y-40)/56*3.14)*15:14;gl.mix(45+Math.sign(x)*r,4+y,[255,226,170],.55);}for(let i=-12;i<=12;i++){gl.mix(45+i,4,[255,240,210],.6);gl.mix(45+i,118,[255,226,170],.5);}out.glass=gl.done();
  CUT3.wides.lamp_low.A=out;return [{p:1,draw:cut3BeadDraw}];}
// the cool picture, with the warm one showing through it where the lights fall: [x,y,r,strength]
function cut3Lit(g,CB,HB,W,H,Ls){const M=cut3Buf('m',W,H),b=M.g;b.globalCompositeOperation='source-over';b.clearRect(0,0,M.width,M.height);const k=[1,.97,.88,.75,.58,.4,.23,.1,0];for(const [x,y,r,s] of Ls){if(r<2||s<=0)continue;const G=b.createRadialGradient(x,y,0,x,y,r);for(let i=0;i<9;i++)G.addColorStop(i/8,`rgba(255,255,255,${(k[i]*Math.min(1,s)).toFixed(3)})`);b.globalCompositeOperation='lighter';b.fillStyle=G;b.fillRect(0,0,W,H);}
  b.globalCompositeOperation='source-in';b.drawImage(HB,0,0,W,H,0,0,W,H);b.globalCompositeOperation='source-over';g.drawImage(CB,0,0,W,H,0,0,W,H);g.drawImage(M,0,0,W,H,0,0,W,H);}
// ---- the house and the hill, that night. The ground is painted twice, by the moon and by a lantern; he carries the second one with him.
// w.w: {t0: he sets off, out: the lantern goes out, dim: a cloud over the moon (0 to 1), alone: he is gone from beside it}
const CUT3_NP=[[326,522],[356,528],[396,512],[446,486],[486,452],[512,414],[523,380],[525,346]],CUT3_NS=y=>.5+.42*cut3Cl((y-340)/180,0,1);
const CUT3_NIGHT_PICS=['night_sky','night_clouds','night_far','night_hill','night_hill_lit','night_window','night_near','acre_mist','acre_mist2'];
function cut3NightMake(){CUT3.wides.last_night.A={lit:cut3Im('night_hill_lit')};const m1=cut3Hour('acre_mist','night'),m2=cut3Hour('acre_mist2','night');
  return [{c:cut3Im('night_sky'),p:.2},{c:cut3Im('night_clouds'),p:.24,y:60,dx:4},{c:cut3Im('night_far'),p:.55},{c:m1,p:.62,y:462,dx:4,a:.7},{c:cut3Im('night_hill'),p:1},{p:1,draw:cut3NightHim},
    {c:cut3Im('night_window'),p:1,a:C=>cut3Flick(C.t)*cut3NightL(C)},{p:1,draw:cut3NightHouse},{c:m2,p:1.06,y:592,dx:-6,a:.45},{c:cut3Im('night_near'),p:1.32,x:-60},{p:0,draw:cut3NightDim}];}
// the pool of a lantern's light: three rings, each at one strength, their edges stepping by whole pixels
const CUT3_POOL=new Map();
function cut3Pool(r){r=Math.max(4,Math.round(r/2)*2);let c=CUT3_POOL.get(r);if(c)return c;const b=cut3Mk(r*2,r*2),d=b.g.createImageData(r*2,r*2);for(let y=0;y<r*2;y++)for(let x=0;x<r*2;x++){const q=(Math.hypot(x-r+.5,(y-r+.5)*1.12)+(cut3Hn(x>>1,y>>1)-.5)*4)/r;d.data[(y*r*2+x)*4+3]=q<.42?255:q<.68?150:q<.95?62:0;}b.g.putImageData(d,0,0);if(CUT3_POOL.size>40)CUT3_POOL.clear();CUT3_POOL.set(r,b);return b;}
// Elias, from behind: his brown coat and his straw hat with the red band (over Dr Ashby's figure, in the coat that has empty hands). Nobody is ever shown his face
const CUT3_EL=new Map();
function cut3Elias(f,sc,warm){const nw=cut3Has('p3_lyle_black'),key=f+'|'+sc+'|'+warm+'|'+nw;let c=CUT3_EL.get(key);if(c)return c;const w=48,h=64,b=cut3Mk(w,h);drawSpr(nw?'p3_lyle_black':'lyle',24,60,'walk','N',f,{ctx:b.g});const id=b.g.getImageData(0,0,w,h),d=id.data;let t0=0;while(t0<40&&d[(t0*w+24)*4+3]<200)t0++;
  const R=['#120907','#26150e','#3c2417','#573822','#775034'].map(cut3Hx);for(let y=t0+17;y<h;y++)for(let x=0;x<w;x++){const o=(y*w+x)*4;if(d[o+3]<60)continue;const l=d[o]*.3+d[o+1]*.55+d[o+2]*.15,skin=d[o]>150&&d[o+2]<150&&d[o]>d[o+2]*1.3;if(skin&&y>t0+30)continue;if(y<t0+37){const q=R[l>200?4:l>120?3:l>62?3:l>34?2:1];d[o]=q[0];d[o+1]=q[1];d[o+2]=q[2];}}
  b.g.putImageData(id,0,0);const g=b.g,P=(x,y,a,e,q)=>cut3P(g,24+x,t0+y,a,e,q);if(!nw)for(let j=0;j<9;j++){const hw=8+Math.round(j*.32);P(-hw,33+j,hw*2,1,'#120907');P(-hw+1,33+j,hw*2-2,1,j===8?'#120907':'#3c2417');P(-hw+2,33+j,4,1,'#573822');P(-1,33+j,1,1,'#1c0f0a');}   // the skirts of the coat
  P(-14,5,28,4,'#2a1a0c');P(-13,5,26,3,'#b88a3c');P(-13,5,26,1,'#e2b85c');P(-13,7,26,1,'#7a5424');P(-9,-3,18,9,'#2a1a0c');P(-8,-2,16,7,'#d0a24c');P(-7,-3,14,1,'#e2b85c');P(-8,3,16,2,'#a02c1e');P(-6,-1,5,3,'#f0cc78');
  const e=g.getImageData(0,0,w,h),z=e.data,M=warm?[255,226,170]:[58,72,112];for(let i=0;i<z.length;i+=4){for(let k=0;k<3;k++)z[i+k]=z[i+k]*M[k]/255;}g.putImageData(e,0,0);c=cut3Mk(Math.ceil(w*sc),Math.ceil(h*sc));c.g.imageSmoothingEnabled=sc<.7;c.g.imageSmoothingQuality='high';c.g.drawImage(b,0,0,c.width,c.height);const q=c.g.getImageData(0,0,c.width,c.height);for(let i=3;i<q.data.length;i+=4)q.data[i]=q.data[i]>105?255:0;{const D=q.data,W=c.width,H=c.height,E=[];for(let y=0;y<H;y++)for(let x=0;x<W;x++){const o=(y*W+x)*4;if(!D[o+3]&&((x&&D[o-1])||(x<W-1&&D[o+7])||(y&&D[o-W*4+3])||(y<H-1&&D[o+W*4+3])))E.push(o);}for(const o of E){D[o]=warm?30:8;D[o+1]=warm?14:10;D[o+2]=warm?10:20;D[o+3]=255;}}c.g.putImageData(q,0,0);c.ax=24*sc;c.ay=60*sc;CUT3_EL.set(key,c);return c;}
const cut3Along=(P,d)=>{for(let i=1;i<P.length;i++){const L=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]);if(d<=L||i===P.length-1){const u=cut3Cl(d/L,0,1);return [P[i-1][0]+(P[i][0]-P[i-1][0])*u,P[i-1][1]+(P[i][1]-P[i-1][1])*u,d>L];}d-=L;}};
function cut3NightHim(g,t,C,w){const o=w.w||{},SX=548,SY=344,sc=.62,A=CUT3.wides.last_night.A;let T=o.t0===undefined?(o.at||0):C.t-o.t0;
  // how far he has got: his pace on the page falls off as he goes away up it
  let d=0;{const step=.05;for(let u=0;u<T;u+=step){const p=cut3Along(CUT3_NP,d);if(p[2])break;d+=step*(4+30*Math.pow(CUT3_NS(p[1]),1.6));}}const [x,y,there]=cut3Along(CUT3_NP,d),s0=Math.round(CUT3_NS(y)*20)/20,s=s0>.86?1:s0,fr=there?0:1+Math.floor(T*5.2)%8;
  let on=o.out!==undefined?cut3Cl(1-(C.t-o.out)*3.2,0,1):1;const f=cut3Flick(t),sway=there?0:Math.sin(T*8)*2*s,lx=x+11*s+sway,ly=y-8*s;
  const him=(b,m)=>{cut3Put(b,cut3Tint('scarecrow','idle','N',Math.floor(t*.8)%4,m==='w'?'#ffdca0':'#2c3658',m==='w'?null:'#a8bcd8',sc),SX,SY);if(!o.alone)cut3Put(b,cut3Elias(fr,s,m==='w'),x,y);};
  him(g,'c');if(on>0&&!o.alone){const r=(56+58*s)*f*(.5+.5*on),R2=Math.ceil(r)+2,bx=Math.round(lx-R2),by=Math.round(ly-R2),B=cut3Buf('n',R2*2,R2*2),b=B.g;b.clearRect(0,0,B.width,B.height);b.save();b.translate(-bx,-by);b.drawImage(A.lit,0,0);him(b,'w');b.restore();
    const PL=cut3Pool(r);b.globalCompositeOperation='destination-in';b.globalAlpha=on;b.drawImage(PL,R2-PL.width/2,R2-PL.height/2);b.globalAlpha=1;b.globalCompositeOperation='source-over';
    // nothing in the sky is lit by it: the light stops at the brow of the hill, but for him and for what is on the post
    g.drawImage(B,0,0,R2*2,R2*2,bx,by,R2*2,R2*2);const h=Math.max(3,Math.round(7*s));for(const k of [-2,2])cut3P(g,Math.round(lx+k*s*.8),Math.round(ly-3*s),1,Math.max(1,Math.round(2*s)),'#3a2a20');cut3P(g,Math.round(lx-h*.4),Math.round(ly),Math.max(2,Math.round(h*.8)),h,'#ffcf70');cut3P(g,Math.round(lx-h*.2),Math.round(ly+1),Math.max(1,Math.round(h*.4)),h-2,'#fff6d2');cut3P(g,Math.round(lx-h*.4),Math.round(ly-1),Math.max(2,Math.round(h*.8)),1,'#3a2a20');
    const q=g.createRadialGradient(lx,ly+3,0,lx,ly+3,34*s+8);q.addColorStop(0,`rgba(255,200,110,${.3*on*f})`);q.addColorStop(1,'rgba(255,150,60,0)');g.save();g.globalCompositeOperation='lighter';g.fillStyle=q;g.fillRect(lx-60,ly-60,120,120);g.restore();}}
// the lamp in its window: w.w.lamp(C), 0 to 1 (nothing said: lit). w.w.match(C): a match, before that. w.w.man(C): [how far along the window he is, px from the lamp; his step], a
// man's shape on the glass, and never more of him than that
const cut3NightL=C=>{const o=C.wide&&C.wide.w||{};return o.lamp?cut3Cl(o.lamp(C),0,1):1;};
function cut3NightMan(g,ox,oy,m){const h=cut3Elias(m[1]||0,1,false),b=h.sh2||(h.sh2=(()=>{const c=cut3Mk(h.width,h.height);c.g.drawImage(h,0,0);c.g.globalCompositeOperation='source-in';c.g.fillStyle='#2c1009';c.g.fillRect(0,0,c.width,c.height);return c;})());
  g.save();g.beginPath();for(const [x,y,a,q] of [[160,138,8,45],[172,140,23,43],[199,138,9,45]])g.rect(ox+x,oy+y,a,q);g.clip();g.beginPath();g.rect(ox+150,oy+130,70,60);g.rect(ox+180,oy+158,8,12);g.rect(ox+178,oy+170,12,13);g.clip('evenodd');g.drawImage(b,Math.round(ox+184+m[0]-h.ax),Math.round(oy+197-h.ay));g.restore();}
function cut3NightHouse(g,t,C,w){const o=w.w||{},L=cut3NightL(C),M=o.match?cut3Cl(o.match(C),0,1):0,f=cut3Flick(t),nw=SPR.v3_farmhouse_wing&&IMG[SPR.v3_farmhouse_wing.src],X=nw?237:250,Y=520,cool='#4a5680',rim='#7088b0';let wx,wy,chx,chy;cut3P(g,X-(nw?112:86),Y+(nw?2:4),nw?226:172,5,'rgba(2,3,8,.6)');
  const pane=(n,sx,sy,sw,sh)=>{if(n)g.drawImage(n,sx,sy,sw,sh,Math.round(X-n.ax+sx),Math.round(Y-n.ay+sy),sw,sh);};
  if(nw){cut3Put(g,cut3Tint('v3_farmhouse_back',null,null,0,cool,rim),X,Y-34);cut3Put(g,cut3Tint('v3_farmhouse_front',null,null,0,cool),X,Y-9);cut3Put(g,cut3Tint('v3_farmhouse_wing',null,null,0,cool,rim),X,Y);const wn=SPR.v3_farmhouse_wing_n&&cut3Tint('v3_farmhouse_wing_n',null,null,0,'#fff0d0');if(wn){const ox=Math.round(X-wn.ax),oy=Math.round(Y-wn.ay),m=o.man&&o.man(C);
      if(L>0){g.globalAlpha=L;pane(wn,157,135,52,49);g.globalAlpha=1;}if(m&&L>.2){g.globalAlpha=L;cut3NightMan(g,ox,oy,m);g.globalAlpha=1;}
      if(M>0){const x=ox+184,y=oy+160,G=g.createRadialGradient(x,y,0,x,y,26);G.addColorStop(0,`rgba(255,190,96,${.62*M})`);G.addColorStop(.35,`rgba(255,140,60,${.26*M})`);G.addColorStop(1,'rgba(255,120,40,0)');g.save();g.beginPath();g.rect(ox+160,oy+138,49,46);g.clip();g.globalCompositeOperation='lighter';g.fillStyle=G;g.fillRect(x-26,y-26,52,52);g.restore();cut3P(g,x,y-2,1,3,'#ffe9a8');cut3P(g,x,y,1,1,'#fff8e0');}}
    wx=X+61;wy=Y-46;chx=X-93;chy=Y-199;}
  else{cut3Put(g,cut3Tint('cabin_s0',null,null,0,cool,rim),X,Y);g.globalAlpha=L;pane(cut3Tint('cabin_s0_n',null,null,0,'#fff0d0'),130,99,27,34);g.globalAlpha=1;wx=X+48;wy=Y-40;if(L>0||M>0)cut3Flame(g,wx-2,wy+8,Math.round((L>0?9*L:3)*f),t,0);chx=X+32;chy=Y-120;}
  const q=g.createRadialGradient(wx,wy,0,wx,wy,92);q.addColorStop(0,`rgba(255,184,92,${.5*f*L})`);q.addColorStop(.25,`rgba(255,150,64,${.26*f*L})`);q.addColorStop(1,'rgba(255,120,40,0)');g.save();g.globalCompositeOperation='lighter';g.fillStyle=q;g.fillRect(wx-100,wy-100,200,200);g.restore();
  for(let i=0;i<10;i++){const u=(t*.07+i/10)%1;g.fillStyle=`rgba(96,116,156,${(.34*(1-u)*Math.min(1,u*7)).toFixed(2)})`;const r=2+u*8;g.fillRect(Math.round(chx+u*46+Math.sin(u*6)*5-r),Math.round(chy-u*84-r),Math.round(r*2),Math.round(r*2));}}
function cut3NightDim(g,t,C,w){const o=w.w||{},k=typeof o.dim==='function'?o.dim(C):o.dim||0;if(k<=0)return;g.save();g.setTransform(1,0,0,1,0,0);const W=VW*C.R,F=C.frame||{Y:0,H:VH};
  // everything but the window goes dark
  const V=w.v,wx=(F.W/2+(298-V.x)*V.z)*C.R,wy=(F.Y+F.H/2+(486-V.y)*V.z)*C.R,G=g.createRadialGradient(wx,wy,0,wx,wy,190*C.R*V.z);G.addColorStop(0,'rgba(2,3,10,0)');G.addColorStop(.3,`rgba(2,3,10,${.12*k})`);G.addColorStop(1,`rgba(2,3,10,${.8*k})`);g.fillStyle=G;g.fillRect(0,0,W,VH*C.R);g.restore();}
CUT3.wides.last_night={w:860,h:680,anchor:[298,480],rest:{x:430,y:366,z:1},tall:{x:424,y:370,z:1},vig:.35,pics:CUT3_NIGHT_PICS,make:cut3NightMake};
// ---------------------------------------------------------------- the last lamp: a night in the autumn before. Nobody speaks, and he is only ever seen from behind
CUT3.sets.black={x0:0,z0:0,bg:'#040306'};
const cut3Ease=(a,b,T)=>{let t0=null;return C=>{if(t0===null)t0=C.t;return a+(b-a)*cut3E.io(cut3Cl((C.t-t0)/T,0,1));};};
// One picture, held. A dark house; a match; the lamp catches, and there is somebody at the glass. Then a coat, a lantern, the latch, and he comes round the end of the house
const cut3KF=(T,K)=>{let i=0;while(i<K.length-1&&K[i+1][0]<=T)i++;const a=K[i],b=K[Math.min(K.length-1,i+1)],u=b[0]>a[0]?cut3Cl((T-a[0])/(b[0]-a[0]),0,1):0;return a[1]+(b[1]-a[1])*u;};
const CUT3_LL={match:[[1.5,0],[1.56,1],[1.75,.6],[2.2,.75],[3.6,.7],[3.9,0]],lamp:[[3,0],[3.1,.3],[3.25,.12],[3.5,.42],[3.7,.34],[4.5,.62],[4.6,.62],[5.1,1]],man:[[0,3],[5.9,3],[7.4,54]]};
CUT3.scenes.last_lamp={set:'black',light:'day',mus:'wind',fadeIn:1.8,cast:{},beats:[
  {card:'last_night',pre:['valley_rain'],run(C){const t0=C.t,T=c=>c.t-t0;C.wide.w={alone:1,t0,match:c=>cut3KF(T(c),CUT3_LL.match),lamp:c=>cut3KF(T(c),CUT3_LL.lamp),man:c=>T(c)<7.4?[cut3KF(T(c),CUT3_LL.man),T(c)>5.9?1+Math.floor(T(c)*8)%8:0]:null};Object.assign(C.wide.v,cut3Tall()?{x:322,y:478,z:2}:{x:334,y:476,z:2});},wait:1.45},
  {sfx:'match',wait:1.55},{sfx:'flame',wait:1.5},{sfx:'glass',wait:1.5},{sfx:'foot',wait:.5},{sfx:'foot',wait:1.1},{sfx:'cloth',wait:1.3},{sfx:'clink',wait:1.1},{sfx:'flame',wait:1.1},{sfx:['latch','creak'],wait:1.3},
  {sfx:'latch',run(C){const o=C.wide.w;o.alone=0;o.t0=C.t;C.step=0;if(cut3Tall())cut3PanTo(C,{x:366,y:486,z:2,t:3.4,e:'io'});},wait:3.2},
  {run(C){const v=cut3Tall()?CUT3.wides.last_night.tall:CUT3.wides.last_night.rest;cut3PanTo(C,Object.assign({t:7.4,e:'io'},v));},wait:11.4},
  {run(C){C.step=null;},wait:1.7},
  {sfx:['snuff','low'],run(C){C.wide.w.out=C.t;},wait:1.4},   // beside it, the lantern goes out
  {run(C){C.wide.w.dim=cut3Ease(0,1,1.8);},wait:2.1},   // a cloud crosses the moon
  {run(C){C.wide.w.alone=1;C.wide.w.dim=cut3Ease(1,.34,3.2);cut3PanTo(C,{x:324,y:374,z:1,t:5.6,e:'io',p:{x:404,y:356}});},wait:1.6},
  {title:'Hollow Acre',wait:5.4},{title:'',wait:1.1}],
  tick(C,dt){if(C.step===undefined||C.step===null)return;C.step+=dt;if(C.step>.43){C.step=0;cut3Sfx(C,'foot');}}};
// ---------------------------------------------------------------- hoe, seed, water: the truck in the yard. Everett has seen something and says so; she
// won't look, and changes the subject. [0,0] is the farmhouse step, as in the will
const cut3TruckFx={key:'truck',x:-9.6,z:5.4,dz:.55,life:1e9,draw(g,X,Y){const C=CUT3.cur,k=C&&C.trk;veh3Truck(g,X,Y,k===undefined||k===null?{}:C.t-k>1.25?{in:{pip:1}}:{brd:{pip:Math.max(.001,C.t-k)}});}};
// what she's brought, put down where you'll come: a crate of groceries, and the pie on top of it. Its picture is on the items' sheet (groc_w,
// tools/px/items3/items_i.py), with the bread, the pie, the pot and the turnips of the bag in it; the rows below only till the sheet is in
const CUT3_GROC={P:{o:'#24140c',w:'#b98a58',m:'#94683e',d:'#6a4628',g:'#4e7a34',G:'#86b050',b:'#c07a38',B:'#e8b060',r:'#a83a2c',t:'#d4d8de',T:'#8a8e9a',c:'#efe4c8',C:'#c4b698',y:'#d89a4a',Y:'#f0c888'},
  L:['..ggG...G.................','.gGGgg.gGg.......ooooooo..','.ogGGggGgo.ooo.ooBbBbBbBoo','..ogGgGgoooYYYoBbrBrBrBrbo','.oocgGcooyYyyyooBbBbBbBbBo','oCcccccCoyyyyyotttttttttto','oCcccccCooyyyo.oTTTTTTTTo.','oooooooooooooooooooooooooo','owwwwwwwwwwwwwwwwwwwwwwwwo','ommmmmmmmmmmmmmmmmmmmmmmmo','oooooooooooooooooooooooooo','owowwwwwwwwwwwwwwwwwwwowwo','omdommmmmmmmmmmmmmmmmodmmo','oddddddddddddddddddddddddo','oooooooooooooooooooooooooo']};
const cut3Groc={key:'groc',x:-5.5,z:6.5,life:1e9,draw(g,X,Y){cut3P(g,X-13,Y-1,28,4,'rgba(10,14,8,.34)');const c=typeof ITM3!=='undefined'&&ITM3.cv.groc_w;if(c)return void g.drawImage(c,X-16,Y-28);cut3Rows(g,X-13,Y-13,CUT3_GROC.L,CUT3_GROC.P);}};
// (st3: the truck and its door are done here, so story3.js has nothing to put right in this one)
CUT3.scenes.hoe_seed_water={st3:1,place:'farmhouse',mark:'step',hour:15.4,post:1,set:'yard',light:'day',mus:'valley',fadeIn:.9,cast:{you:{at:[-1.4,5.6,'W']},mae:{at:[-9.3,6.35,'S']},pip:{at:[-7.9,6.5,'E']}},beats:[
  {run(C){C.post='N';C.lampOff=1;},fx:[cut3TruckFx,cut3Post(8,5.4),cut3Groc],cam:{x:-6.2,z:4.6,k:1,t:0},walk:{you:[[-3,6.5],[-4.7,6.75]]},sp:2.2,face:{you:'W'},wait:.9},
  {cam:{x:-7.2,z:4.75,k:2,t:3,e:'io',xp:-6.9,kp:1.5},dir:{mae:'E'},emo:{mae:'heart'},wait:'walk'},
  {walk:{mae:[[-8.4,7.15],[-6.4,7]]},sp:1.9,face:{mae:'E'},wait:'walk'},
  {pose:{mae:'give'},say:['mae','“Leftovers. Groceries. Don’t argue, it’s mostly pie.”','happy']},{pose:{mae:null},wait:.5},
  {say:['mae','“He had me down for nine turnips by Saturday, and I’m not crossing it out.”','happy']},
  {dir:{mae:'S'},wait:.4},
  {say:['mae','“Hoe, seed, water. That’s all farming is. The rest is weather.”','happy']},
  // all this while he has been looking the other way
  {cam:{x:-7.6,z:4.75,k:2,t:1.4,xp:-7.2,kp:1.5},wait:.7},{pose:{pip:'give'},wait:.7},
  {say:['pip','“It was facing the road this morning.”','think']},
  {dir:{you:'E'},wait:.5},
  {mus:'wind',mt:.6,cam:{x:7.6,z:2.2,k:2,t:0},wait:.2},{cam:{x:7.6,z:1.9,k:2,t:3,e:'lin'},sfx:'low',wait:2.5},
  {cam:{x:-7.6,z:4.75,k:2,t:0,xp:-7.2,kp:1.5},dir:{you:'W',mae:'S'},wait:.75},
  {say:['mae','“Everett. Truck.”','angry']},   // she doesn't look where he's pointing
  {pose:{pip:null},wait:.5},{dir:{pip:'W'},wait:.5},{dir:{pip:'E'},wait:.7},
  // round to the door on our side, and in: from there on the truck draws him
  {walk:{pip:[[-8.1,6.42],[-9.62,6.26]]},sp:1.7,face:{pip:'N'},wait:'walk'},{run(C){C.trk=C.t;delete C.act.pip;},sfx:'latch',wait:1.5},
  {dir:{mae:'E'},wait:.5},{mus:'valley',mt:2,wait:.3},
  {say:['mae','“His tools are in the shed. I’ll lean on the truck and be no help at all.”','happy']},
  {walk:{mae:[[-8.2,7.05],[-9.5,6.35]]},sp:1.8,face:{mae:'S'},wait:'walk'},{pose:{mae:'clasp'},cam:{x:-6.2,z:4.6,k:1,t:2.6,e:'io'},wait:1.9}]};
// ---------------------------------------------------------------- the road home: west on Route 9, on the real road. [0,0]: the road under the county line
// Hollis's tow truck, nose to the west, seen from above like the car: hood, cab, a flat steel deck with the winch and the boom on it
const cut3TowAt=(x,z,o)=>Object.assign({key:'tow',x,z,dz:.5,life:1e9,draw(g,X,Y,t){veh3Draw(g,'tow',X,Y-20,{yaw:180,beacon:t});},
  glow(C,t){const u=(t*1.3)%1;cut3Glow(C,x-.3,z,88,u<.5?70:20,[255,170,70],.5);}},o||{});
// the places it goes by, in the world's own paces
const CUT3_R9=(x,z)=>[x+252,z-15.4],CUT3_W9={garage:[[116,25],[111,25.6],[105,29.6],[97,34],[84,34],[70,29],[60,25]],motel:[[-140,35],[-180,37],[-214,43]],county:[[-224,21],[-232,15],[-240,9],[-256,19],[-284,21]],farm:[[60,25],[40,13],[20,8.4],[0,8],[-18,11],[-34,26]]};
// one of them: the car comes to world x at the start of the shot, the ground there made ready under the black of the cut. It drives on the valley's own road, down the middle of it (its corners taken as softly as the
// tar is wide); the points above say only where a shot begins, and are the way itself where there is no such road
let CUT3_K9=null;
function cut3Leg(C,n,x,sp,cx,cz,k){const W=CUT3_W9[n],R=typeof T3!=='undefined'&&T3.ways&&T3.ways.find(w=>w[0]==='road'),K=R?CUT3_K9||(CUT3_K9=cut3Curve(R[1].slice().reverse().map(q=>CUT3_R9(q[0],q[1])),3)):cut3Curve(W.map(q=>CUT3_R9(q[0],q[1])),3);
  let z=W[0][1];for(let i=1;i<W.length;i++)if((W[i][0]-x)*(W[i-1][0]-x)<=0){z=W[i-1][1]+(W[i][1]-W[i-1][1])*(x-W[i-1][0])/(W[i][0]-W[i-1][0]);break;}const d=cut3Near(K,...CUT3_R9(x,z));
  C.ride={d,sp,p:K,hold:1};C.brk=0;C.act.car.v=sp;cut3Ride(C,0);const c=CUT3_R9(cx,cz);C.cam.x=c[0];C.cam.z=c[1];C.cam.k=k||1.5;C.shot=null;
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
  {sfx:'latch',run(C){C.free=1;C.act.car.out=C.t;},wait:3.2},
  {fade:[1,1.3],wait:1.45},
  {run(C){const c=C.act.car,y=C.act.you;y.x=c.x+.5;y.z=c.z+1.5;y.dir='W';cut3Actor(C,'hollis',{at:[c.x-3.7,c.z+.75,'E']});cut3Pose(C.act.hollis,'kneel');C.fx.push(Object.assign({t:0},cut3TowAt(c.x+(cut3Tall()?5.4:7.4),c.z+.15)));const T=cut3Tall(),p=[c.x-(T?1.5:.9),c.z-1.1];Object.assign(C.cam,{x:p[0],z:p[1],k:T?1.5:2});C.shot=null;},fade:[0,1.6],sfx:'clink',wait:1.7},
  {sfx:'clink',wait:.9},{pose:{hollis:null},dir:{hollis:'E'},wait:.6},
  {say:['hollis','“It’s the car.”']},
  {dir:{hollis:'W'},wait:1.5},   // he looks up the road, the way you were going
  {say:['hollis','“Road’s funny in October. It’ll let you go after the Harvest.”','sad']},
  {run(C){const c=C.act.car;cut3Cam(C,{x:c.x+2.1,z:c.z-1.9,k:cut3Tall()?.95:1,t:3.4,e:'io'});},wait:3.6}],
  tick(C,dt){const c=C.act.car,y=C.act.you,r=C.ride;if(!c||!r)return;if(C.brk)r.sp=Math.max(0,r.sp-C.brk*dt);c.v=0;if(r.sp>0)cut3Ride(C,dt);if(c.sput!==undefined){const w=C.t-c.sput;c.by=w<1.1?Math.sin(w*34)*2.2*Math.exp(-w*2.6):0;}if(!C.free){y.x=c.x;y.z=c.z;}
    // he gets out at his own door, on the side he was seen on, and stands beside it (vehicles3.js, veh3Car: the part in between)
    else if(c.out!==undefined&&!y.vis&&C.t-c.out>1.5){const p=veh3Beside('red',c.yaw,0);y.vis=true;y.x=c.x+p[0]/32;y.z=c.z+p[1]/32;y.dir='S';y.dd=null;}}};

// ---------------------------------------------------------------- after the Harvest: the third to say it. Hollis has, and Caitlyn has; Agnes says the same words, and
// goes on looking at you from her own open door. No music. [0,0]: her porch
// a bundle of sticks, tied twice, standing where you put it down
const cut3Stx=(x,z)=>({key:'stx',x,z,life:1e9,draw(g,X,Y){cut3P(g,X-10,Y-1,21,3,'rgba(10,10,8,.35)');for(let i=0;i<8;i++)cut3P(g,X-10+(i%3),Y-8+i,20-((i*5)%4),1,['#4a3020','#7a5232','#a8794c','#5c3c24','#94683e','#86603a','#6a4628','#3a2418'][i]);for(const i of [-5,4]){cut3P(g,X+i,Y-9,2,10,'#d8c08a');cut3P(g,X+i+1,Y-9,1,10,'#a08a5c');}for(const i of [1,4,6])cut3P(g,X+9+(i%3),Y-8+i,2,1,'#d8b888');}});
CUT3.scenes.after_harvest={tick(C){if(C.frz)C.act.agnes.t=0;},hall:1,place:'agnes_house',mark:'porch',out:[['pumpkin_b',101.6,21.15]],set:'yard',light:'day',mus:'',fadeIn:.8,cast:{you:{at:[.05,1.45,'N']},agnes:{at:[0,0,'S']}},beats:[
  {run(C){C.fx.push(Object.assign({t:0},cut3Stx(.72,.42)),Object.assign({t:0},cut3AgDoor));},cam:{x:.6,z:-.2,k:1,t:0},sfx:'wood',wait:.8},
  {cam:{x:.2,z:-.8,k:2,t:2.6,e:'io'},wait:1.5},{dir:{agnes:'E'},wait:1.3},{dir:{agnes:'S'},wait:.4},   // she looks at the string
  {say:['agnes','“Oh. You tied it the way he did.”','cry']},
  {dir:{agnes:'E'},wait:1},   // along the road
  {say:['agnes','“You went out on the road this morning. I saw you go by. And then I saw you go by.”','think']},
  {wait:.5},{dir:{agnes:'S'},wait:.8},
  // up her two steps, and in at her own open door; there she turns round
  {walk:{agnes:[[1,-.5],[1,-1.72]]},sp:1.1,face:{agnes:'S'},dir:{you:'N'},cam:{x:.95,z:-2.35,k:2.5,t:3.2,e:'io',kp:2},wait:'walk'},{wait:.7},
  {say:['agnes','“It’ll let you go after the Harvest.”','none']},
  {run(C){C.frz=1;},cam:{x:.98,z:-2.4,k:3,t:5,e:'lin',kp:2.5},wait:5.2}]};   // she goes on looking at you. She doesn't seem to know she's stopped talking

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

// 10a. Hollis, and the pew. The tow truck with its nose up on what the church could lend him; he comes out from under it on his creeper
const CUT3_TOWUP=[{key:'towup',x:11,z:5.2,life:1e9,draw(g,X,Y){veh3Draw(g,'tow_up',X,Y-21,{yaw:180});}},
  {key:'creeper',x:11.55,z:5.2,dz:.02,life:1e9,draw(g,X,Y,t,C){const a=C.act.hollis,s=cut3Slid(C,'under'),y=Y-7+Math.round(s*40);if(!a)return;g.save();g.beginPath();g.rect(X-30,Y-15,60,70);g.clip();
    if(s>0){cut3P(g,X-12,y-44,24,45,'#140a0a');cut3P(g,X-11,y-43,22,43,'#5a221c');cut3P(g,X-11,y-43,3,43,'#7c3228');for(const i of [-13,10])for(const j of [-40,-6])cut3P(g,X+i,y+j,3,5,'#0c0a0e');}
    if(!a.vis)cut3Who(g,Object.assign({},a,{dir:'S',clip:'idle',sh:0,hold:null,pose:null,lift:0,t:0,ph:0}),X,y,C);
    g.restore();}}];
const cut3Slide=line=>[{sfx:'creeper',run(C){cut3SlidTo(C,'under',0,1,.8);},wait:.95},{flash:'#000',ft:.1,run(C){const a=C.act.hollis;a.vis=true;a.x=11.1;a.z=6.66;a.dir='W';},cam:{x:9.9,z:6,k:2,t:0,xp:10,kp:1.5},wait:.35},
  {walk:{hollis:[[10.6,6.75]]},sp:1.5,face:{hollis:'W'},wait:'walk'},{say:['hollis',line[0],line[1]]}];
// Wes's seat: the garage's own drum with the cushion (v3_ga_drum), pulled over from its corner, where it is left out meanwhile (out). The old room has the old drum
const cut3Drum=()=>{const o=cut3Thing('in_drum',7.5,6.4),d=o.draw;o.draw=function(...q){this.spr=SPR.v3_ga_drum?'v3_ga_drum':'in_drum';d.apply(this,q);};return o;};
CUT3.scenes['ch2_10a_garage']={real:1,room:'garage',mark:[0,0],out:[['v3_ga_drum']],mus:'valley',fadeIn:.9,cast:{you:{at:[7.5,8.5,'N']},hollis:{at:[11.55,5.2,'S'],vis:false},wes:{at:[7.5,6.42,'E'],lift:17}},beats:[
  {fx:CUT3_TOWUP.concat([cut3Drum()]),run(C){cut3Pose(C.act.wes,'sit');if(SPR.v3_ga_drum)C.act.wes.lift=24;},cam:{x:9.6,z:5.4,k:1,t:0,kp:1},sfx:'ratchet',walk:{you:[[8.3,7.8]]},sp:1.5,face:{you:'E'},wait:1.3},
  {sfx:'ratchet',cam:{x:9.6,z:5.9,k:1.5,t:2.2,e:'io'},wait:'walk'},{dir:{wes:'S'},say:['wes','“He’s under there. He’s always under there.”','neutral']},
  {dir:{wes:'E'},say:['hollis','“If it knocks, it’s the car. If it doesn’t knock, it’s the car.”','none']},
  {ask:[['“I’ve come about your jack.”',cut3Slide(['“You’ve got it?”','happy'])],['“Is that a church pew?”',cut3Slide(['“It’s on loan. So’s my jack. That’s how you end up with a pew.”','neutral'])]]},
  {walk:{you:[[9.35,7.7],[9.45,6.85]]},sp:1.5,face:{you:'E'},cam:{x:10,z:6.1,k:2,t:1.2,xp:10,kp:1.5},wait:.7},
  {say:['hollis','“It’ll be under his workbench. That’s the short leg. The jack’s the leg.”','neutral']},
  {say:['hollis','“So you need a leg to get the jack. And you need a bench to make a leg.”','neutral']},{emo:{you:'...'},wait:.7},
  {say:['hollis','“That’s not a riddle. That’s just him.”','happy']},{say:['hollis','“Use his. It’s better than mine. Two planks, saw them, kick it in.”','happy']},
  {dir:{hollis:'N'},wait:.7},{say:['hollis','“Everything’s fixable but October.”','neutral']},
  {walk:{hollis:[[11.3,6.5]]},sp:1.5,face:{hollis:'S'},wait:'walk'},{flash:'#000',ft:.1,run(C){C.act.hollis.vis=false;cut3SlidTo(C,'under',1,1,.1);},cam:{x:10.4,z:5.9,k:1.5,t:0,xp:11.2},wait:.5},{run(C){cut3SlidTo(C,'under',1,0,.8);},sfx:'creeper',wait:1.1},
  {sfx:'spanner',wait:1.1},{dir:{you:'W',wes:'E'},cam:{x:8.8,z:5.9,k:2,t:.9,kp:1.5},wait:.7},{dir:{wes:'S'},say:['wes','“You get used to it.”','neutral']},{wait:.5}]};

// 10b. Ezra and the hen, two sacks with a name on them, and the dog who's waiting on someone
const cut3Hen={key:'hen',x:12.35,z:4.42,life:1e9,draw(g,X,Y,t){const p=(t*.8)%3;drawSpr('chicken',X,Y-37-(p>2.6?1:0),null,null,0,{ctx:g,flip:true});}};
const cut3Sack2={key:'sacks2',x:8.7,z:4.3,life:1e9,draw(g,X,Y,t,C){const s=Math.round(cut3Slid(C,'sacks')*26);for(const i of [-24,14]){g.fillStyle='rgba(8,6,10,.35)';g.beginPath();g.ellipse(X+i,Y+s,16,4,0,0,7);g.fill();drawSpr('v3_fe_sack',X+i,Y+s,null,null,0,{ctx:g});}}};   // (his name stands on the card in the picture)
const cut3TuckLie=(g,x,y,t,C,a)=>{g.fillStyle='rgba(8,6,10,.35)';g.beginPath();g.ellipse(x,y,15,4,0,0,7);g.fill();const w=a.wag&&C.t-a.wag;if(typeof tuck3Has==='function'&&tuck3Has()){if(w>=0&&w<1.5)tuck3Draw(x,y,'thump','W',w,{ctx:g});else tuck3Draw(x,y,'lie','W',9+t*.7,{ctx:g});}else if(typeof cp3DogDraw==='function')cp3DogDraw(x,y,{d:-1,lie:1});else cut3Tuck(g,x,y,t,C,a);};
const cut3Bowl=(x,z)=>({key:'bowl',x,z,life:1e9,draw(g,X,Y){drawSpr('v3_fe_bowl',X,Y,null,null,0,{ctx:g});}});
CUT3.scenes['ch2_10b_feed']={real:1,room:'shop_feed',mark:[0,0],mus:'valley',fadeIn:.9,cast:{you:{at:[7.5,8.5,'N']},ezra:{at:[11.75,3.15,'E']},tuck:{at:[6.2,7.45,'W'],draw:cut3TuckLie}},beats:[
  {fx:[cut3Hen,cut3Sack2,cut3Bowl(5.05,8.2)],cam:{x:9.4,z:5.2,k:1,t:0},walk:{you:[[8.4,7],[10.6,5.1]]},sp:1.7,face:{you:'N'},wait:.6},{pose:{ezra:'kneel'},wait:.8},
  {cam:{x:11.2,z:3.76,k:2,t:1.7,e:'io',kp:1.5},wait:'walk'},{say:['ezra','“No. We’ve talked about this.”','neutral']},{sfx:['hens'],emo:{ezra:'...'},wait:.8},
  {pose:{ezra:null},dir:{ezra:'S'},wait:.4},{say:['ezra','“Not you. You’re all right. Shut the gate behind you.”','neutral']},
  {ask:[['“I’ve come for the hens’ feed.”',[{say:['ezra','“Good. They’ve been asking.”','happy']}]],['“Is she in trouble?”',[{dir:{ezra:'E'},wait:.6},{say:['ezra','“She knows what she did.”','neutral']}]]]},
  {cam:{x:9.6,z:4.6,k:1.5,t:1.6,e:'io'},walk:{ezra:[[11.2,3.4],[9.2,3.35],[8.7,3.75]]},sp:2.1,face:{ezra:'S'},wait:.7},{walk:{you:[[10.4,6]]},sp:2.1,face:{you:'W'},wait:'walk'},
  {pose:{ezra:'push'},run(C){cut3SlidTo(C,'sacks',0,1,.9);},sfx:'cloth',walk:{ezra:[[8.7,4.4]]},sp:.75,wait:1},{pose:{ezra:null},sfx:'earth',cam:{x:9.4,z:4.9,k:2,t:.9,kp:1.5},wait:.7},
  {dir:{ezra:'E'},say:['ezra','“Two sacks. He paid to the end of the month. He was always very exact about that.”','neutral']},
  {say:['ezra','“They’re shut up in your barn. I go up mornings. They’ll not come out for me.”','neutral']},
  {cam:{x:6.6,z:6.55,k:2,t:1.5,e:'io',kp:1.5},dir:{ezra:'S',you:'W'},wait:2},{say:['ezra','“That’s his dog. He won’t eat. He’s waiting on someone.”','worried']},
  {walk:{ezra:[[7.9,4.9],[7.8,6.6],[7.75,7.35]],you:[[9.05,7.3]]},sp:2.2,face:{ezra:'W',you:'W'},wait:.4},
  {ask:[['“What’s his name?”',[{say:['ezra','“Max. He knows it’s his. He’s just not answering to it at the moment.”','happy']},{run(C){C.act.tuck.wag=C.t;},wait:.9}]],
    ['“He looks well fed.”',[{say:['ezra','“That’s fur.”','worried']},{pose:{ezra:'kneel'},wait:.7},{say:['ezra','“Isn’t it, Max. That’s all fur.”','worried']},{run(C){C.act.tuck.wag=C.t;},wait:.9},{pose:{ezra:null},wait:.2}]]]},
  {dir:{ezra:'E'},cam:{x:8,z:6.7,k:2,t:.9,kp:1.5},wait:.6},{say:['ezra','“Take the cart. Mind the wheel. It’s got opinions.”','neutral']},{wait:.4}]};

// 10c. Gideon, who never looks up. Before the bellows, and after
// (the hammer is on the iron at .44 s, and there it sounds; between the blows he holds the iron up and looks at it)
const cut3Hammer=(C,n)=>{const a=C.act.gideon;if(!a)return;cut3Pose(a,'blow');a.pose.sp=.64/a.pose.f.length;C.hit=C.t+.44;C.rung=0;};
const cut3Smith=C=>{const a=C.act.gideon;if(C.hit&&!C.rung&&C.t>=C.hit){C.rung=1;cut3Sfx(C,'anvil');}if(a&&!a.pose&&a.clip==='idle')cut3Pose(a,['smith',[3,3,3,4,4,3,3],.45]);};
const CUT3_IRON={key:'iron',x:3,z:3.95,dz:.02,life:1e9,draw(g,X,Y,t,C){const a=C.act.gideon;if(a)pe3Front(g,C,'gideon',X+(a.x-3)*32,Y+(a.z-3.95)*32);},
  glow(C){const u=C.hit&&C.t-C.hit;cut3Glow(C,3.1,3.95,30,46+(u>=0&&u<.25?40:0),[255,150,60],.6);cut3Glow(C,2.2,1.5,34,150*cut3Flick(C.t)*(1+.35*(C.heat||0)),[255,130,50],.75);}};

const CUT3_LAID={key:'laid',x:6.6,z:1.24,dz:.02,life:1e9,draw(g,X,Y){for(const [i,c] of [[0,'#a87040'],[4,'#7a4a26'],[8,'#8a5a30']]){cut3P(g,X-14+i,Y-31+i,34,3,'#1c100a');cut3P(g,X-13+i,Y-31+i,32,2,c);cut3P(g,X-18+i,Y-34+i,6,8,'#14121a');cut3P(g,X-17+i,Y-33+i,4,6,'#8a92a0');}}};
// the calendar by the door: a leaf for each day, and whatever day it is, that one
CUT3.wides.forge_day={w:760,h:560,rest:{x:380,y:262,z:1},vig:.35,pics:['forge_day'],make:()=>[{c:cut3Im('forge_day'),p:1}]};
CUT3.scenes['ch2_10c_forge']={real:1,tick:cut3Smith,room:'shop_forge',mark:[0,0],mus:'',fadeIn:.8,cast:{you:{at:[6.55,2.35,'N']},gideon:{at:[3+1/32,3.9-28/32,'S']}},beats:[
  {pre:['forge_day'],fx:[CUT3_IRON,CUT3_LAID],cam:{x:5.6,z:2.9,k:1,t:0,xp:4.8},sfx:['wood',['wood']],wait:.7},{run:cut3Hammer,wait:.64},{run:cut3Hammer,wait:.64},{run:cut3Hammer,walk:{you:[[6.55,3.45],[5.9,4.2],[5.3,5.35]]},sp:1.7,face:{you:'W'},wait:1.1},
  {cam:{x:4.6,z:2.7,k:1.5,t:1.8,e:'io',xp:4.4},run:cut3Hammer,wait:.64},{run:cut3Hammer,wait:.64},{run:cut3Hammer,wait:'walk'},{wait:.3},{say:['gideon','“You’re in the light.”','neutral']},
  {walk:{you:[[5.6,4.4],[6.55,3.45],[6.55,2.35]]},sp:1.7,face:{you:'N'},cam:{x:4.7,z:2.4,k:1.5,t:1.6,e:'io'},run:cut3Hammer,wait:'walk'},
  {wait:.3},{run:cut3Hammer,wait:.8},{say:['gideon','“That’s his hoe.”','neutral']},{dir:{you:'W'},wait:.2},
  {ask:[['“How can you tell?”',[{run:cut3Hammer,wait:.8},{say:['gideon','“Rivet.”','neutral']}]],['“He asked you to sharpen them.”',[{run:cut3Hammer,wait:.8},{say:['gideon','“He asked in August.”','neutral']}]]]},
  {run:cut3Hammer,wait:.8},{say:['gideon','“Leave it. Tuesday.”','neutral']},{dir:{you:'E'},wait:.5},
  {flash:'#000',ft:.1,card:'forge_day',run(C){cut3PanTo(C,{x:380,y:268,z:1,t:3,e:'lin'});},wait:1.9},{flash:'#000',ft:.1,card:'',cam:{x:4.7,z:2.4,k:1.5,t:0},wait:.4},
  {run:cut3Hammer,wait:.8},{say:['gideon','“Bellows.”','neutral']},{dir:{you:'E'},wait:.4},{dir:{you:'S'},wait:.4},{emo:{you:'?'},wait:.7},{run:cut3Hammer,wait:.8},{say:['gideon','“You.”','neutral']},{dir:{you:'W'},wait:.5}]};
CUT3.scenes['ch2_10c_forge/2']={real:1,tick:cut3Smith,room:'shop_forge',mark:[0,0],mus:'',fadeIn:.5,cast:{you:{at:[3.5,1.95,'W']},gideon:{at:[3-26/32,3.9-26/32,'E']}},beats:[
  {fx:[CUT3_IRON,CUT3_LAID],run(C){C.heat=1;cut3Pose(C.act.you,['thrust',[1,2,3,4,3,2],.13]);},sfx:'bellows',cam:{x:4.2,z:2.4,k:1.5,t:0},wait:1.5},{sfx:'bellows',wait:.6},{say:['gideon','“Good. Stop. Good.”','neutral']},
  {pose:{you:null},run(C){C.heat=.4;},dir:{you:'S'},wait:.6},{run:cut3Hammer,wait:.64},{run:cut3Hammer,wait:.8}]};

// 10d. Ida's kitchen: the rack fills, six pumpkins come in over the step, and one loaf of the twelve is put by
// the old table with its candle taken off it (his own, in the cabin: cut3Bare)
let cut3TabC=null;
const cut3Tab={key:'tab',x:2,z:3.9,life:1e9,draw(g,X,Y){const m=SPR.in_table;if(!cut3TabC){const c=cut3Mk(m.fw,m.fh);drawSpr('in_table',m.ax,m.ay,null,null,0,{ctx:c.g});const d=c.g.getImageData(33,0,6,24);c.g.putImageData(d,25,0);cut3TabC=c;}g.drawImage(cut3TabC,X-m.ax,Y-m.ay);}};
// The room's own rack is left out meanwhile (out) and drawn here with as many loaves as there are; dough, plate, loaf and cloth are pictures that stand by the foot of her table (tools/art2x/reset/hale_f.py)
const CUT3_KIT=[{key:'rack',x:14.85,z:4.35,life:1e9,draw(g,X,Y,t,C){const n=C.loaves||9;drawSpr('v3_ha_rack'+(n>9?'_'+n:''),X,Y,null,null,0,{ctx:g});}},
  {key:'dough',x:11.7,z:3.75,dz:.02,life:1e9,draw(g,X,Y,t,C){const p=C.pl||0;drawSpr('v3_ha_'+(p?['','plate','plate_loaf','plate_cloth'][p]:C.knead&&Math.sin(t*6)>0?'dough2':'dough'),X,Y,null,null,0,{ctx:g});
      if(p===2)for(let i=0;i<4;i++){const u=(t*.45+i*.25)%1;cut3P(g,X-5+i*3+Math.round(Math.sin(t*2+i)*2),Y-49-Math.round(u*16),1,2,`rgba(255,246,228,${(.5*(1-u)).toFixed(2)})`);}}},
  {key:'motes',x:11.5,z:3.75,dz:.4,life:1e9,draw(g,X,Y,t){for(let i=0;i<26;i++){const u=(cut3Hn(i,7)+t*(.02+cut3Hn(i,9)*.03))%1,x=X-44+cut3Hn(i,3)*96+Math.sin(t*.7+i)*5,y=Y-104+u*92;cut3P(g,x,y,1,1,`rgba(255,244,214,${(.75*Math.sin(u*3.14)).toFixed(2)})`);}}}];
const CUT3_SIXP=[[10.2,4.25],[9.45,4.45],[8.7,4.25],[9.8,5.15],[8.95,5.25],[8.2,5]],cut3SixP=n=>CUT3_SIXP.map(([x,z],i)=>cut3Thing(i%3===1?'pumpkin_b':'pumpkin',x,z,{key:'six'+i,draw(g,X,Y,t,C){if((C.pk||0)>i){g.fillStyle='rgba(8,6,10,.35)';g.beginPath();g.ellipse(X,Y,12,4,0,0,7);g.fill();drawSpr(i%3===1?'pumpkin_b':'pumpkin',X,Y,null,null,0,{ctx:g});}}}));
const cut3Trip=n=>({flash:'#000',ft:.09,run(C){C.pk=n;},at:{you:[n===4?8.95:9.6,n===4?3.95:3.75,'S']},sfx:'wood',wait:.42});
const CUT3_HOUT=[['v3_ha_rack']];
CUT3.scenes['ch2_10d_kitchen']={real:1,room:'home_hale',mark:[0,0],out:CUT3_HOUT,mus:'valley',fadeIn:.9,cast:{you:{at:[9.5,4.15,'E']},ida:{at:[11.7,2.75,'S']}},beats:[
  {fx:CUT3_KIT.concat(cut3SixP()),run(C){C.knead=1;C.pk=1;cut3Pose(C.act.ida,'push');},sfx:['hum',['wood']],cam:{x:9.8,z:2.6,k:1.5,t:0,xp:10.4},wait:1.5},{sfx:'hum',wait:.8},
  {pose:{ida:null},run(C){C.knead=0;},emo:{ida:'heart'},say:['ida','“Mind the step, mind the pie, mind my elbows. Put them anywhere!”','happy']},{wait:.3},
  cut3Trip(2),cut3Trip(4),cut3Trip(6),{walk:{you:[[9.6,3.55]]},sp:1.5,face:{you:'E'},cam:{x:10.4,z:2.6,k:1.5,t:1.2,e:'io',xp:10.8},wait:'walk'},
  {dir:{ida:'W'},say:['ida','“Six! He’d bring me five and a story.”','happy']},
  {ask:[['“What was the story?”',[{say:['ida','“Slugs, mostly.”','happy']}]],['“There was a seventh.”',[{mus:'',mt:.4,dir:{ida:'S'},wait:1.1},{say:['ida','“You left that one, dear. Didn’t you?”','neutral']},{wait:.5},{mus:'valley',mt:2,dir:{ida:'W'},wait:.3}]]]},
  {say:['ida','“Well, you’ve arms. I need twelve loaves, and I’ve made nine.”','happy']},{dir:{ida:'S'},say:['ida','“Knead it like you’re angry.”','happy']},
  {ask:[['“I’m not angry.”',[{dir:{ida:'W'},say:['ida','“You came for a funeral and you can’t get home. Give it a minute.”','happy']}]],['“I’ve been saving it up.”',[{dir:{ida:'W'},say:['ida','“There we are! Not the table, dear. Just the dough.”','happy']}]]]},{wait:.3}]};
CUT3.scenes['ch2_10d_kitchen/2']={real:1,room:'home_hale',mark:[0,0],out:CUT3_HOUT,mus:'valley',fadeIn:.5,cast:{you:{at:[12.35,4.5,'N']},ida:{at:[11,2.75,'S']}},beats:[
  {fx:CUT3_KIT.concat(cut3SixP()),run(C){C.pk=6;C.knead=1;cut3Pose(C.act.you,'push');cut3Pose(C.act.ida,'push');},sfx:'hum',cam:{x:10.8,z:3,k:2,t:0,kp:1.5,xp:11.2},wait:2.2},
  {fade:[1,.5],wait:.7},{sfx:['creak',['latch']],run(C){C.loaves=12;C.pl=1;C.knead=0;C.act.you.pose=C.act.ida.pose=null;},at:{you:[9.5,3.5,'E'],ida:[14.4,5,'N']},light:'gold',cam:{x:12.6,z:3.2,k:1.5,t:0,xp:13.1},wait:.4},{fade:[0,.6],wait:.8},
  {dir:{ida:'S'},say:['ida','“That’s bread. You can do that at home now, on that wicked stove.”','happy']},
  {dir:{ida:'N'},wait:.7},{walk:{ida:[[13.62,4.5],[13.62,2.7],[11.75,2.75]]},sp:1.8,face:{ida:'S'},wait:'walk'},
  // one of the twelve, by itself, on a plate; and then with a cloth over it. We never see it carried
  {flash:'#000',ft:.12,run(C){C.loaves=11;C.pl=2;},dir:{you:'E'},sfx:'clink',cam:{x:11.6,z:2.8,k:2,t:0},wait:.6},{cam:{x:11.7,z:2.62,k:3,t:1.3,e:'io',kp:2.5},wait:1.9},{flash:'#000',ft:.2,run(C){C.pl=3;},sfx:'cloth',mus:'',mt:1.5,wait:1.5},
  {say:['ida','“That one’s spoken for.”','neutral']},{wait:.7}]};

// 10e. Nine turnips on Caitlyn's counter
const cut3Nine={key:'nine',x:14,z:3.3,dz:.02,life:1e9,draw(g,X,Y,t,C){const n=C.nine?cut3Cl(Math.floor((t-C.nine)/.24)+1,0,9):0;for(let i=0;i<n;i++){const h=cut3Hn(i,31),q=C.turned&&i===6?t-C.turned:-1;drawSpr('icon_turnip',X-42+i*9.5,Y-31-(i&1?0:3)-(q>=0&&q<.2?3:0),null,null,0,{ctx:g,flip:(h>.5)!==(q>=.1)});}}};
CUT3_H.slip=cut3Thg('hold',(g,X,Y,s,C)=>{X-=s>0?1:8;Y-=5;const p=Math.round(Math.sin(C.t*6)*2);cut3P(g,X-1,Y-1,11,9,'#24140c');cut3P(g,X,Y,9,7,'#e8dcc0');for(let i=0;i<3;i++)cut3P(g,X+1,Y+1+i*2,5+(i&1)*2,1,'#8a7a64');cut3P(g,X+5+p,Y-4,1,6,'#e0b040');cut3P(g,X+5+p,Y-5,1,1,'#c0584a');});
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
// two bottles of oil with their necks tied together, on the boards by the door
const CUT3_BOTL=['..ooo..','..oko..','.sssss.','..ogo..','.oogoo.','ogGgyao','oGyyyao','oGyyyao','owwwwWo','owwwwWo','oGyyyao','oyyyyao','oaaaaao','.ooooo.'];
const cut3Oil={key:'oil2',x:.66,z:-1.42,life:1e9,draw(g,X,Y){const P={o:'#1c120c',k:'#c08a4c',s:'#e4d8bc',g:'#9ab0a8',G:'#fff0b8',y:'#e0a040',a:'#a86a20',w:'#ece0c0',W:'#bcae8c'};cut3P(g,X-9,Y-1,19,3,'rgba(8,8,12,.4)');cut3Rows(g,X-8,Y-13,CUT3_BOTL,P);cut3Rows(g,X+1,Y-13,CUT3_BOTL,P);cut3P(g,X-2,Y-11,4,1,'#e4d8bc');}};
const CUT3_POUT=[['parkbench',101.6,21.6],['pumpkin_b',101.6,21.15],['jack',106.4,21.15]];
// her front door, standing open. def.hall: at dusk, with the hall behind it and the shut door at its end; by day that door's open as well
const cut3AgDoor={key:'agdoor',x:1,z:-1.87,life:1e9,draw(g,X,Y,t,C){const x0=X-13,y0=Y-47,w=27,h=48,D=C.def.hall;cut3P(g,x0,y0,w,h,D?'#0e0b14':'#8c9ca4');
    if(D){for(let i=0;i<6;i++){cut3P(g,x0+5+i,y0+h-2-i*3,1,2+i*3,'#17121e');cut3P(g,x0+w-2-i,y0+h-2-i*3,1,2+i*3,'#17121e');}cut3P(g,x0+10,y0+10,12,23,'#241c26');cut3P(g,x0+11,y0+11,10,21,'#30262e');cut3P(g,x0+11,y0+32,10,1,cut3Flick(t)>.96?'#ffe2a0':'#ffd688');cut3P(g,x0+10,y0+33,12,2,'#8a5a30');cut3P(g,x0+9,y0+35,14,3,'#4a2e1e');cut3P(g,x0+8,y0+38,16,5,'#2a1a16');}
    else{for(let i=0;i<w;i+=5)for(let j=0;j<26;j+=6)cut3P(g,x0+i+(j%12?2:0),y0+j+3,1,2,'#b47880');cut3P(g,x0,y0+27,w,13,'#cabc9c');cut3P(g,x0,y0+27,w,1,'#ece2c8');cut3P(g,x0,y0+40,w,8,'#9a6a3e');cut3P(g,x0+7,y0+42,12,2,'#e0b478');cut3P(g,x0+8,y0+8,11,14,'#f0e8d0');cut3P(g,x0+9,y0+9,9,12,'#cfe2ea');cut3P(g,x0+13,y0+9,1,12,'#f0e8d0');cut3P(g,x0+15,y0+16,2,5,'#d8a040');cut3P(g,x0+15,y0+13,2,3,'#ffe9a8');cut3P(g,x0+20,y0+17,6,15,'#263254');cut3P(g,x0+21,y0+18,1,13,'#506090');}
    cut3P(g,x0,y0,w,1,'#2a1a08');cut3P(g,x0,y0,1,h,'#2a1a08');cut3P(g,x0+1,y0+1,4,h-1,'#3f6a74');cut3P(g,x0+2,y0+3,2,h-6,'#5c8a92');cut3P(g,x0+5,y0+1,1,h-1,'#1c1208');cut3P(g,x0+4,y0+25,1,3,'#e0b040');cut3P(g,x0+w-1,y0,1,h,'#2a1a08');},glow(C,t){if(C.def.hall)cut3Glow(C,1,-1.87,20,30,[255,190,110],.5*cut3Flick(t));}};
const cut3AgChair=C=>{const a=C.act.agnes;a.x=2.28;a.z=-1.76;};   // on her own boards, by her own chair, behind the rail
CUT3.scenes['ch2_10f_lamps']={hall:1,real:1,place:'agnes_house',mark:'porch',out:CUT3_POUT,hour:17.2,mus:'valley',fadeIn:.9,cast:{you:{at:[3.15,.05,'N']},agnes:{at:[2.28,-1.76,'S']}},beats:[
  {fx:CUT3_PORCH.concat(cut3AgDoor),run:cut3AgChair,cam:{x:1.8,z:0,k:1,t:0},sfx:'wood',wait:.7},{pose:{you:'give'},cam:{x:2.2,z:-.75,k:1.5,t:2.2,e:'io'},wait:.4},{sfx:'wood',wait:.5},{pose:{you:null},wait:.5},{walk:{you:[[2,.1]]},sp:1.4,face:{you:'N'},wait:'walk'},
  {say:['agnes','“Listen to that.”','happy']},{sfx:'wood',wait:.55},{sfx:'wood',wait:.7},{dir:{agnes:'S'},say:['agnes','“Full. It’s a different note.”','happy']},
  {say:['agnes','“My hands aren’t much tonight. Would you see to the light for me?”','neutral']},{dir:{agnes:'E',you:'E'},cam:{x:2.5,z:-.85,k:1.5,t:1.2,e:'io',xp:2.3},wait:.7},
  {say:['agnes','“There’s a fresh lamp on the rail. Light it off the old one. Then blow the old one out.”','neutral']},{dir:{you:'N',agnes:'S'},wait:.3},
  {ask:[['“Couldn’t I use a match?”',[{say:['agnes','“You could. Then it’d be a different light.”','neutral']}]],['“How long has this been going on?”',[{say:['agnes','“Thirty years. It’ll be longer tomorrow.”','neutral']}]]]},
  {wait:.4},{say:['agnes','“Never let it go out. Not once.”','neutral']},{wait:.4}]};
CUT3.scenes['ch2_10f_lamps/2']={hall:1,real:1,place:'agnes_house',mark:'porch',out:CUT3_POUT,hour:17.7,mus:'',fadeIn:.6,cast:{you:{at:[1,-.4,'E']},agnes:{at:[2.28,-1.76,'W']}},beats:[
  {fx:CUT3_PORCH.concat(cut3AgDoor,cut3Oil),run(C){C.lm=2;cut3AgChair(C);},cam:{x:2.2,z:-.85,k:1.5,t:0},pre:['ag_hall'],sfx:'snuff',wait:2},
  {card:'ag_hall',run(C){cut3PanTo(C,{y:cut3Tall()?290:276,t:5,e:'lin'});},wait:2.4},{card:'',wait:.3},{mus:'valley',mt:2,dir:{you:'N'},wait:.4},{say:['agnes','“There. It doesn’t know the difference.”','happy']},
  {walk:{you:[[1,-1],[1.25,-1.6]]},sp:1.3,face:{you:'E'},cam:{x:1.9,z:-1.35,k:2,t:1.6,e:'io',kp:1.5},wait:'walk'},{dir:{agnes:'W',you:'W'},wait:.5},
  {pose:{you:'give'},sfx:'clink',wait:.6},{pose:{you:null},dir:{you:'E'},say:['agnes','“Take those. A house with one lamp is a house with no lamp.”','happy']},{dir:{you:'S'},wait:.9}]};

// 10g. Otto, on the dock, twelve years of next weeks on
// the rods stand in forked sticks at the dock's end, as they do when one man has two of them. s: -1 his, on the left; 1 yours. C.float[who]: where its line goes
// in; C.fish: what's on the end of yours
const cut3Rodf=(who,s)=>({key:'rod_'+who,x:0,z:.9,dz:.02,life:1e9,draw(g,X,Y,t,C){const fish=who==='you'&&C.fish,x0=X+s*9,y0=Y-7,tx=fish?50:58,ty=fish?-30:-40,F=.36,P=u=>[x0+s*tx*u,y0+ty*u-Math.sin(u*3.14)*(fish?9:2)];
    {const [fx,fy]=P(F),x=Math.round(fx),y=Math.round(fy);cut3P(g,x-2,y+1,5,Y+4-y,'#1c100a');cut3P(g,x-1,y+1,3,Y+3-y,'#6a4a30');cut3P(g,x-1,y+1,1,Y+3-y,'#93704a');for(const i of [-1,1])cut3P(g,x+i*3-1,y-3,2,5,'#5a3c26');}
    for(let i=0;i<=60;i++){const u=i/60,[x,y]=P(u);cut3P(g,Math.round(x)-1,Math.round(y)-1,u<.25?3:2,3,'#1c100a');}for(let i=0;i<=60;i++){const u=i/60,[x,y]=P(u);cut3P(g,Math.round(x),Math.round(y),1,u<.25?2:1,u<.25?'#c89a5c':'#9a6a3c');}
    const [px,py]=P(1).map(Math.round),f=C.float&&C.float[who];
    if(fish){const x=px+Math.round(Math.sin(t*3)*2),q=Math.sin(t*16)>0?1:0;cut3P(g,x,py,1,20,'rgba(240,236,220,.7)');const y=py+18;cut3P(g,x-3,y+1,7,13,'#101a10');cut3P(g,x-2,y+2,5,11,'#6a8a3c');cut3P(g,x-2,y+2,2,11,'#c8c878');for(const j of [4,7,10])cut3P(g,x,y+j,3,1,'#2e4420');cut3P(g,x-3+q,y+13,6,4,'#101a10');cut3P(g,x-2+q,y+14,4,2,'#d8642c');cut3P(g,x,y+3,1,1,'#fff');}
    else if(f){const FX=C.px(f[0]),FY=C.py(f[1])+Math.round(Math.sin(t*1.6+s)*1.2);g.strokeStyle='rgba(240,236,220,.55)';g.lineWidth=1;g.beginPath();g.moveTo(px,py);g.quadraticCurveTo((px+FX)/2,(py+FY)/2+8,FX,FY-4);g.stroke();
      cut3P(g,FX-5,FY+1,11,1,'rgba(255,240,210,.4)');cut3P(g,FX-2,FY-3,4,4,'#efe6d4');cut3P(g,FX-2,FY-5,4,3,'#c03a2a');}}});
const CUT3_RODS=[cut3Rodf('otto',-1),cut3Rodf('you',1)];
const cut3LowSun=()=>{S.hour=S.hour<12?6.7:17.3;};   // whichever end of the day he's there, the sun is low on the water
const cut3Bkt=(k,x,z)=>({key:k,x,z,life:1e9,draw(g,X,Y,t,C){Y+=k==='bk2'?Math.round(cut3Slid(C,'bk')*9)-9:0;g.fillStyle='rgba(6,6,10,.4)';g.beginPath();g.ellipse(X+1,Y,12,4,0,0,7);g.fill();for(let j=0;j<16;j++){const w=8+Math.round(j*.22);cut3P(g,X-w-1,Y-16+j,w*2+2,1,'#160e0a');for(let i=-w;i<w;i++)cut3P(g,X+i,Y-16+j,1,1,(i+40)%5===0?'#3e2818':i<-w*.3?'#a0744a':i<w*.45?'#7e5634':'#5a3a22');}for(const j of [-13,-4])cut3P(g,X-9-(j>-9?2:0),Y+j,18+(j>-9?4:0),2,'#6a7280');cut3P(g,X-8,Y-19,16,5,'#160e0a');cut3P(g,X-7,Y-18,14,3,'#b88a58');}});
const CUT3_BKT=[cut3Bkt('bk1',-.62,-.1),cut3Bkt('bk2',.55,-.12)];
// the water under the dock, with the two of you in it. w.w.hf: when the third one is there; it is there for a tenth of a second, and it makes no sound
// the water in front of the dock's end, at the size of the people in it: the camera stands at two to one
CUT3.wides.pond_water={w:420,h:330,rest:{x:210,y:160,z:2},tall:{x:214,y:150,z:2},vig:.35,pics:['pond_water','pond_shape'],make(){
    const wob=(g,p,x,y,t,a,n=1)=>{const w=p.naturalWidth||p.width,h=p.naturalHeight||p.height;for(let j=0;j<h;j+=2){const s=Math.round((Math.sin(j*.3+t*1.7)*(.5+(h-j)*.018)+Math.sin(j*.8-t*2.3)*.5)*n);g.globalAlpha=((j>>1)+(t*1.5|0))%9===0?a*.45:a;g.drawImage(p,0,j,w,2,Math.round(x)+s,Math.round(y)+j,w,2);}g.globalAlpha=1;};
    return [{c:cut3Im('pond_water'),p:1},{p:1,draw(g,t,C,w){const q=w.w||{},m='#6a5a5c',y=cut3Tint('farmer','idle','S',0,m,'#e8b070'),o=cut3Tint('otto','sit','S',0,m,'#e8b070'),h=q.hf!==undefined&&C.t-q.hf>=0&&C.t-q.hf<.1;if(h)wob(g,cut3Im('pond_shape'),221,145,t,.94,.4);if(y)wob(g,y,243-y.ax,224-y.ay,t,.86);if(o)wob(g,o,203-o.ax,222-o.ay,t,.86);}}];}};
CUT3.scenes['ch2_10g_dock']={real:1,place:'pond',mark:'dock_end',mus:'valley',fadeIn:1,cast:{you:{at:[0,-5.2,'S']},otto:{at:[-.62,-.05,'S'],lift:11}},beats:[
  {fx:CUT3_BKT.concat(CUT3_RODS),run(C){cut3LowSun();cut3Pose(C.act.otto,'sit');C.float={otto:[-1.9,1.75]};},sfx:'frogs',cam:{x:0,z:-1.2,k:1,t:0},walk:{you:[[.3,-1.25]]},sp:1.7,face:{you:'S'},wait:1.4},{cam:{x:.2,z:-.75,k:2,t:2,e:'io',kp:1.5},wait:'walk'},
  {say:['otto','“Shh. I’ve one on here the size of a door.”','happy']},{sfx:'frogs',wait:1.6},{say:['otto','“He’s thinking about it.”','neutral']},
  {ask:[['“I’m here instead of him.”',[{dir:{otto:'E'},wait:.5},{say:['otto','“Twelve years of next weeks.”','happy']},{run(C){cut3SlidTo(C,'bk',0,1,.35);},sfx:'wood',wait:.6},{say:['otto','“Sit down. You’ll do.”','happy']}]],['“What sort of door?”',[{say:['otto','“Barn.”','happy']}]]]},
  {walk:{you:[[.55,-.05]]},sp:1.4,face:{you:'S'},wait:'walk'},{run(C){const a=C.act.you;cut3Up(a,11);cut3Pose(a,'sit');},wait:.5},{dir:{otto:'E',you:'W'},wait:.5},{dir:{you:'E'},wait:.6},
  {say:['otto','“That’s his rod. I kept it on my wall, so he’d see it when he came in to say no.”','happy']},{dir:{you:'S',otto:'S'},wait:.4},{say:['otto','“Out past the lilies. Wait for the third tug. The first two are only manners.”','happy']},{wait:.4}]};
CUT3.scenes['ch2_10g_dock/2']={real:1,place:'pond',mark:'dock_end',mus:'valley',fadeIn:.5,cast:{you:{at:[.55,-.05,'S'],lift:11},otto:{at:[-.62,-.05,'E'],lift:11}},beats:[
  {pre:['pond_water'],fx:CUT3_BKT.concat(CUT3_RODS),run(C){cut3LowSun();cut3Pose(C.act.otto,'sit');cut3Pose(C.act.you,'sit');C.fish=1;C.float={otto:[-1.9,1.75]};},sfx:['splash',['frogs']],emo:{otto:'!'},cam:{x:.2,z:-.1,k:2,t:0,kp:1.5},wait:1.1},
  {say:['otto','“Look at him! That’s a perch, that is. I’d one out of here once, as long as a—”','happy']},{mus:'',mt:.05,dir:{otto:'S'},wait:1.5},
  {flash:'#000',ft:.08,card:'pond_water',run(C){C.wide.w={};cut3PanTo(C,{y:cut3Tall()?146:156,t:5,e:'lin'});},wait:2},{run(C){C.wide.w.hf=C.t;},wait:1.3},
  {flash:'#000',ft:.08,card:'',dir:{you:'N'},run(C){C.fish=0;const a=C.act.you;a.lift=0;a.pose=null;a.x=.25;a.z=-.5;C.float.you=[1.9,1.75];},cam:{x:.1,z:-2.6,k:1.5,t:0},wait:1.7},   // the dock, the bank, the reeds. Nothing
  {cam:{x:.2,z:-.1,k:2,t:.9,e:'io',kp:1.5},wait:.8},{dir:{you:'S'},wait:.6},{say:['otto','“Bring your line in.”','scared']},
  {ask:[['“What did you see?”',[{wait:.6},{say:['otto','“Water. Bring your line in.”','neutral']}]],['“As long as a what?”',[{wait:.6},{say:['otto','“It was a small fish. It was always a small fish.”','angry']}]]]},
  {run(C){const a=C.act.otto;cut3Up(a,0);cut3Pose(a,null);C.float={};},dir:{otto:'E'},wait:.6},{say:['otto','“Keep the rod. Go home by the road.”','neutral']},{sfx:'frogs',wait:1}]};

// ---------------------------------------------------------------- the Harvest Supper, in two parts: the salt stops at your hand (you pass it on, in play), and the
// rest. [0,0] is the square's view mark. Two rows of three tables, a bench along each side; the far side sits facing us. The chair at the head is empty, and so is the one place nobody laid (-.6, 4)
const CUT3_SEAT={mae:[-1.2,2.32,'S'],pip:[1.12,2.32,'S'],hollis:[-5.72,2.32,'S'],agnes:[-4.6,2.32,'S'],silas:[-3.46,2.32,'S'],june:[3.24,2.32,'S'],ezra:[4.4,2.32,'S'],dunn:[5.54,2.32,'S'],
  bram:[-4.92,4.07,'N'],gideon:[-3.4,4.07,'N'],otto:[4.08,4.07,'N'],orla:[5.6,4.07,'N'],maud:[-5,-.9,'S'],della:[-3.46,-.9,'S'],wes:[-.5,-.9,'S'],cora:[1.04,-.9,'S'],tobias:[4,-.9,'S'],nan:[5.54,-.9,'S'],tess:[-4.92,.87,'N'],nell:[4.86,.87,'N']};
const cut3Sup=o=>{const r={};for(const [id,at] of Object.entries(CUT3_SEAT))r[id]={at};return Object.assign(r,o);};
// (a redrawn person whose sheet has no sit yet stands behind their chair)
const cut3Stands=id=>{const q=cut3Person(id);return !!q&&!q.sit;};
const cut3SitAll=C=>{for(const a of Object.values(C.act)){const q=CUT3_SEAT[a.id];if(q&&a.x===q[0]&&a.z===q[1]&&!cut3Stands(a.id))cut3Pose(a,'sit');}};
// the square's own tables come laid and lit; what's ours on them is the place at the head: a linen cloth, a plate with a helping on it, a loaf, a mug, and the salt when it gets there
const cut3Rows=(g,x,y,L,P)=>L.forEach((r,j)=>{for(let i=0;i<r.length;i++)if(P[r[i]])cut3P(g,x+i,y+j,1,1,P[r[i]]);});
const CUT3_HEAD={P:{o:'#2a1810',w:'#f4f0e6',g:'#a9a6a8',d:'#77747c',b:'#a8582a',B:'#d68a44',m:'#7a3a1c',v:'#6a8a34',V:'#8fae4a',y:'#e8c46a',s:'#5c3a1e',a:'#b0743a',A:'#dca45c',f:'#f0e4c8',c:'#e6e2da',C:'#b9b4b4',r:'#a83a2c'},
  plate:['...gggggggg...','.ggwwoooowwgg.','gwwoBBBbowVwwg','gwoBBbbmovVvwg','gwwobbmoyyvwwd','dgwwoooyyywwgd','.dggwwwwwwggd.','...dddddddd...'],
  mug:['.oooo..','offffo.','oAaasoo','oAaaso.o','oAaasoo','osssso.','.oooo..'],
  loaf:['...ooooo....','..oBBBBBoo..','.oBcccccBbo.','oBcwwccccCbo','oBcwrcrcrCmo','obcccccccCmo','.oCcccccCmo.','..ooooooooo.']};
const cut3Head={key:'food',x:-4.5,z:3.61,dz:.03,life:1e9,draw(g,X,Y,t,C){const H=CUT3_HEAD;cut3P(g,X-54,Y-43,20,12,'#8a6428');cut3P(g,X-54,Y-44,20,12,'#d9cdb2');cut3P(g,X-54,Y-44,19,11,'#efe6d2');cut3P(g,X-53,Y-43,17,1,'#c0594a');cut3P(g,X-53,Y-35,17,1,'#c0594a');
    if(!C.headGone){cut3Rows(g,X-54,Y-43,H.plate,H.P);cut3Rows(g,X-56,Y-33,H.loaf,H.P);}cut3Rows(g,X-40,Y-42,H.mug,H.P);if(C.saltSet)CUT3_SALT(g,X-30,Y-32);}};
const cut3Flames={key:'flames',x:0,z:3.61,life:1e9,draw(){},glow(C){for(const z of [.39,3.61])for(const x of [-4.5,0,4.5])for(const d of [-.94,.65])cut3Glow(C,x+d,z,-58,34,[255,206,130],.45*cut3Flick(C.t+x+d));}};
// a mug by the plate of everyone who sits facing us, and Hale's at his end of the table; the ones who aren't grown (Everett twelve, Tobias nine, Wes seventeen) have a tin cup of milk
const CUT3_CUP={P:{o:'#2a1810',w:'#fbf8ee',T:'#dfe6ea',t:'#a9b4bc',D:'#76828c',a:'#c8843a',A:'#ecb860',b:'#96581f'},L:['.oooo..','owwwwo.','oTttDoo','oTttDoo','.oooo..'],M:['.ooooo..','owwwwwo.','owwTwwoo','oAaaabooo','oAaaabo.o','oAaaaboo.','.ooooo..']};
const cut3Mugs=(z,L)=>({key:'mugs',x:0,z,dz:.02,life:1e9,draw(g,X,Y){for(const [x,k] of L)cut3Rows(g,Math.round(X+x*PPM)-3,Y-(k?51:53),k?CUT3_CUP.L:CUT3_CUP.M,CUT3_CUP.P);}});
const CUT3_MUGS=[cut3Mugs(.39,[[-4.72,0],[-3.18,0],[-.22,1],[1.32,0],[4.28,1],[5.82,0]]),cut3Mugs(3.61,[[-6,0],[-4.32,0],[-3.18,0],[-1.48,0],[.28,0],[1.4,1],[2.96,0],[4.68,0],[5.82,0]])];
const CUT3_SALT=(g,x,y)=>{cut3P(g,x-2,y-7,5,8,'#2a1810');cut3P(g,x-1,y-5,3,5,'#f4f0e6');cut3P(g,x-1,y-6,3,2,'#8a94a8');cut3P(g,x,y-6,1,1,'#dfe6ee');};
// her fork, on the board by her plate; it goes over when she sees your name on the list
const cut3Fork={key:'fork',x:-.72,z:3.62,dz:.05,life:1e9,draw(g,X,Y,t,C){const u=C.fork===undefined?-1:C.t-C.fork,j=u>=0&&u<.3?[-2,1,-1,0][Math.floor(u/.08)]:0;Y+=j-42;cut3P(g,X-6,Y-1,12,3,'#2a1810');cut3P(g,X-5,Y,7,1,'#d8dce4');cut3P(g,X+1,Y-1,4,1,'#d8dce4');cut3P(g,X+1,Y+1,4,1,'#9aa2b0');}};
// the empty chair, pushed in close
const cut3Chair={key:'chair',x:-6.6,z:3.2,life:1e9,draw(g,X,Y){cut3P(g,X-9,Y-3,20,4,'rgba(8,6,12,.3)');drawSpr('in_chairE',X,Y,null,null,0,{ctx:g});}};
// the pie's own box, on the grass by Mae
const cut3PieBox={key:'piebox',x:.72,z:6.1,life:1e9,draw(g,X,Y){cut3P(g,X-10,Y-1,21,3,'rgba(8,8,12,.4)');cut3P(g,X-10,Y-9,20,10,'#24140c');cut3P(g,X-9,Y-8,18,8,'#e8dcc0');cut3P(g,X-9,Y-2,18,2,'#c4b698');cut3P(g,X-9,Y-14,18,6,'#24140c');cut3P(g,X-8,Y-13,16,5,'#c07a38');for(let i=0;i<8;i++)cut3P(g,X-8+i*2,Y-13+(i&1),2,1,'#e8b060');for(let i=0;i<4;i++)cut3P(g,X-6+i*4,Y-11,2,2,'#a83a2c');cut3P(g,X-1,Y-8,2,8,'#a83a2c');}};
// one thing pushed along a table, from place to place: L is the places, [x, z, seconds to the next]
const cut3Pass=L=>({key:'salt',x:L[0][0],z:3.62,dz:.05,life:1e9,draw(g,X,Y){let T=this.t,i=0;while(i<L.length-1&&T>L[i][2]){T-=L[i][2];i++;}const a=L[i],b=L[Math.min(L.length-1,i+1)],hold=.36,u=i<L.length-1?cut3E.io(cut3Cl((T/a[2]-hold)/(1-hold),0,1)):0,h=46;
    CUT3_SALT(g,Math.round(X+(a[0]+(b[0]-a[0])*u-L[0][0])*PPM),Math.round(Y-h+a[1]+(b[1]-a[1])*u));}});
// the square made ready: its tables held lit for as long as the scene lasts, the strings of lamps on our side out of the picture (they'd hang across it), and the head's place laid
const cut3Strs=(C,L)=>{for(const o of OBJ)if(o.v3string)o.hide=L.includes(o.v3string);};
const cut3Bow={key:'bow',x:0,z:0,life:1e9,tick(q,dt,C){const a=C.act.abel,p=C.mus==='supper'?'play':'fiddle';if(a&&(!a.pose||a.pose.n!==p))cut3Pose(a,p);}};   // Abel plays while the tune does, and holds the fiddle still when it stops
const cut3Lay=C=>{for(const f of [cut3Bow,cut3Head,...CUT3_MUGS,cut3Flames,cut3Chair])C.fx.push(Object.assign({t:0},f));
  if(typeof val3Tables==='function'){val3Tables('lit');(C.save.undo=C.save.undo||[]).push(()=>val3Tables());}for(const o of OBJ)if(o.v3string&&!o.hide)C.save.out.push(o);cut3Strs(C,[3,4,5]);};
CUT3.scenes['ch2_11_supper']={real:1,place:'square',mark:'view',hour:17,mus:'supper',fadeIn:1.4,cast:cut3Sup({you:{at:[-2.25,6.4,'N']},hale:{at:[-5.1,-3.72,'N']},ida:{at:[2.35,1.6,'W']},abel:{at:[1.74,-2.3,'S']}}),beats:[
  {run(C){cut3Lay(C);C.fx.push(Object.assign({t:0},cut3Fork));cut3SitAll(C);},cam:{x:0,z:-2.4,k:1,t:0},wait:.5},{cam:{x:0,z:1.2,k:1,t:4.4,e:'io'},wait:2.4},
  {walk:{you:[[-2.25,1.62],[-.1,1.62],[0,2.32]]},sp:2.3,face:{you:'S'},wait:1.2},{dir:{mae:'E'},sfx:'foot',emo:{mae:'heart'},wait:'walk'},
  {pose:{you:'sit'},cam:{x:0,z:1.75,k:2,t:1.6,e:'io'},wait:1.1},
  {say:['mae','“Here. I saved you this one. It’s between me and trouble.”','happy']},{dir:{you:'E',pip:'W'},wait:.2},{say:['pip','“I’m trouble.”']},
  // Hale at the seating board, his back to us; then he stands aside from it, and one seat of all of them has a ring round it
  {flash:'#000',ft:.12,run(C){cut3Strs(C,[1,3,4,5]);},cam:{x:-5.05,z:-4.05,k:2,t:0},sfx:'chalk',wait:.75},{sfx:'chalk',wait:.75},{sfx:'chalk',wait:.7},{walk:{hale:[[-3.7,-3.45]]},sp:1.5,face:{hale:'W'},cam:{x:-4.95,z:-4.66,k:3,t:2,e:'io',zp:-4.4},wait:2.9},
  {flash:'#000',ft:.1,run(C){cut3Strs(C,[3,4,5]);},dir:{you:'W',pip:'S',mae:'W'},cam:{x:-1.2,z:1.5,k:3,t:0},wait:.5},{dir:{mae:'S'},run(C){C.fork=C.t;},emo:{mae:'!'},sfx:'clink',wait:1.1},
  {flash:'#000',ft:.1,dir:{hale:'S'},run(C){cut3Strs(C,[1,3,4,5]);},cam:{x:-4.1,z:-3.2,k:1.5,t:0},wait:.5},{say:['hale','“There. Now we’re all down.”','happy']},{walk:{hale:[[-2.6,-2.4],[-2.6,-.9],[-2.3,-.4],[-2.25,1.66]]},sp:2.2,face:{hale:'E'},wait:1.2},
  {flash:'#000',ft:.1,run(C){cut3Strs(C,[3,4,5]);},cam:{x:-1,z:1.65,k:2,t:0},wait:'walk'},
  {ask:[['“Thank you for the place.”',[{say:['hale','“It was always going to be your place.”','happy']}]],['“You could just have said it.”',[{say:['hale','“I find it’s better written.”']}]]]},{walk:{hale:[[-2.3,-.4],[-2.6,-.9],[-2.6,-2.4],[-3.4,-4.4]]},sp:2.2,wait:1},
  {flash:'#000',ft:.1,dir:{you:'E',pip:'E'},cam:{x:1,z:1.7,k:2,t:0},walk:{ida:[[.62,1.6]]},sp:1.7,face:{ida:'W'},wait:'walk'},
  {say:['ida','“Eat, dear! There’s a great deal of it, and it won’t stay hot.”','happy']},
  // plate to plate, down the table to its head
  {flash:'#000',ft:.1,run(C){const h=C.act.hale;h.x=6.95;h.z=3.1;h.dir='W';h.path=null;cut3SitAll(C);},dir:{agnes:'W',hollis:'E'},emo:{pip:'note'},cam:{x:1.6,z:2.3,k:2,t:0},wait:.2},{cam:{x:-5.9,z:2.4,k:3,t:5.6,e:'io'},wait:1.3},{emo:{silas:'note',agnes:'heart'},wait:1.7},{mus:'',mt:2.2,wait:2.4},{wait:1.2},
  // the salt, hand to hand
  {flash:'#000',ft:.1,mus:'supper',dir:{agnes:'S',hollis:'S',you:'E',pip:'E',ida:'E'},cam:{x:2.6,z:1.95,k:1.5,t:0,xp:3,kp:1},run(C){for(const id of ['dunn','ezra','june'])C.act[id].dir='E';C.fx.push(Object.assign({t:0},cut3Pass([[6.5,6,.9],[5.7,0,.7],[4.56,0,.7],[3.4,0,1],[1.28,0,.8],[.22,0,1]])));},wait:1.6},
  {dir:{dunn:'W'},wait:.7},{dir:{ezra:'W',dunn:'S'},wait:.7},{dir:{june:'W',ezra:'S'},cam:{x:.6,z:1.75,k:2,t:1.8,e:'io'},wait:1},{dir:{pip:'W',june:'S'},wait:.9},
  {dir:{you:'S',pip:'S'},sfx:'clink',wait:1.4}]};
// up from the tables, over the town's own roofs: there isn't a cloud. (The roofs stay in the picture: a field of plain sky read as a missing one)
CUT3.wides.supper_sky={w:760,h:820,anchor:[380,600],rest:{x:380,y:640,z:1},vig:.4,make(){const W=760,H=820,R=cut3Ras(W,H),S=cut3Rmp('#3e5c8c','#4e6c9a','#6280a8','#7c94b2','#98a6b6','#b4b4b0','#cfbea0','#e4c48c','#f0c678','#f4c068');for(let y=0;y<H;y++)for(let x=0;x<W;x++)R.set(x,y,R.q(S,cut3Cl((y-400)/320,0,.99),x,y,1));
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
CUT3.scenes['ch2_11_supper/2']={real:1,place:'square',mark:'view',hour:17.05,mus:'supper',fadeIn:.7,cast:cut3Sup({you:{at:[0,2.32,'S']},hale:{at:[6.95,3.1,'W']},ida:{at:[2.35,1.6,'W']},abel:{at:[1.74,-2.3,'S']}}),beats:[
  {run(C){cut3Lay(C);cut3SitAll(C);cut3Pose(C.act.you,'sit');cut3Chat(C);C.act.hollis.dir=C.act.agnes.dir='S';C.fx.push(Object.assign({t:0},cut3Pass([[-.22,0,.5],[-1.2,0,1],[-3.46,0,.7],[-4.6,0,.7],[-5.56,0,.7],[-5.44,14,1]])));},pre:['supper_sky'],cam:{x:-1.6,z:2.1,k:2,t:0},wait:.5},
  {cam:{x:-5.6,z:2.35,k:2,t:2.8,e:'io'},dir:{mae:'W'},wait:1},{dir:{silas:'W',mae:'S'},wait:.7},{dir:{agnes:'W',silas:'S'},wait:.7},{dir:{hollis:'W',agnes:'S'},wait:1.1},{run(C){C.saltSet=1;C.fx=C.fx.filter(f=>f.key!=='salt');},dir:{hollis:'E',agnes:'W'},sfx:'clink',wait:1.3},
  {flash:'#000',ft:.1,dir:{pip:'S',you:'E'},cam:{x:.2,z:1.75,k:2,t:0},wait:.5},{say:['pip','“Nobody’s in that chair. They still pass it the salt.”','think']},
  {flash:'#000',ft:.1,run(C){C.hr={a:S.hour,b:17.35,t:0,T:26};const h=C.act.hale;h.x=6.7;h.z=2.9;},cam:{x:4.6,z:1.6,k:1.5,t:0},sfx:'creak',hold:{hale:CUT3_H.mug},dir:{hale:'W'},wait:.8},{dir:{you:'E',mae:'E',pip:'E',june:'E',ezra:'E'},sfx:[['creak'],'clink'],wait:.6},
  {pose:{hale:'raise'},say:['hale','“To a good harvest.”','happy']},   // (up from the chair with his glass in his hand already, in the cut; it goes up when his arm can: cut3.js, cut3Able)
  // nobody lifts anything. They all look the one way: at the chair. And along the candles, to a plate somebody has filled
  {flash:'#000',ft:.05,hold:{hale:null},pose:{hale:null},run(C){for(const id in CUT3_SEAT){const q=C.act[id];if(q)q.dir='W';}},sfx:'heads',cam:{x:0,z:1,k:1,t:0},wait:.9},{say:['all','“A good harvest.”']},
  {flash:'#000',ft:.05,cam:{x:3.4,z:2.1,k:2,t:0},wait:.2},{cam:{x:-5.9,z:2.45,k:3,t:5.2,e:'io'},wait:5.5},{say:['hale','“And to the Keeper.”','happy']},
  // the tune stops in the middle of a bar, and every face at every table is turned to you
  {mus:'',mt:.05,flash:'#000',ft:.05,run(C){cut3AllTo(C,'you',['you']);for(const a of Object.values(C.act)){a.emo=null;if(CUT3_SEAT[a.id]&&!cut3Stands(a.id))cut3Pose(a,'sit');}},dir:{you:'S'},sfx:'heads',cam:{x:0,z:1,k:1,t:0},wait:1.8},
  {cam:{x:.1,z:1.75,k:2,t:4,e:'io'},wait:2.6},{say:['all','“The Keeper.”']},{wait:1},
  {ask:[['“I’m only here till the road opens.”',[{say:['hale','“Of course you are.”','happy']}]],['“I grow turnips.”',[{say:['hollis','“So did he.”']}]]]},
  {flash:'#000',ft:.1,cam:{x:-6.2,z:2.5,k:3,t:0,kp:2},wait:1.5},   // (the chair: nobody says anything)
  {flash:'#000',ft:.1,mus:'supper',run(C){cut3Chat(C);const d=C.act.dunn;d.x=-5.06;d.z=-3.34;d.dir='N';d.pose=null;cut3Pose(d,'raise');cut3Strs(C,[1,3,4,5]);},cam:{x:-3.6,z:-3.2,k:1.5,t:0},wait:1.5},{pose:{dunn:null},dir:{dunn:'S'},wait:.3},
  {say:['dunn','“I’ll just get these down, before the rain.”']},
  {flash:'#000',ft:.1,card:'supper_sky',run(C){cut3PanTo(C,{x:380,y:575,z:1,t:3.4,e:'io'});},wait:4},
  {flash:'#000',ft:.1,card:'',run(C){const p=(id,x,z,d)=>{const a=C.act[id];a.x=x;a.z=z;a.dir=d;a.pose=null;};p('cora',-2.2,5.7,'E');p('tobias',-.9,5.9,'W');p('pip',.1,5.5,'W');p('wes',-3.4,5.4,'E');p('mae',1.35,5.8,'W');p('you',2.6,5.6,'W');p('dunn',5.54,2.32,'S');cut3Pose(C.act.dunn,'sit');for(const id of ['gideon','otto','orla'])delete C.act[id];p('bram',-4.5,5.85,'E');C.fx.push(Object.assign({t:0},cut3PieBox));},cam:{x:-.4,z:4.9,k:2,t:0,kp:1.5},wait:.7},
  {say:['cora','“Coats, children. I make it nineteen. I’ll make it nineteen at the door.”','happy']},{dir:{tobias:'E'},wait:.3},{say:['tobias','“But there’s pie.”','sad']},
  {say:['mae','“The pie’s going with you. Look. It’s got its own box.”','happy']},{sfx:'cloth',dir:{pip:'E'},wait:.6},{say:['pip','“It’s eight stones. Don’t lose count.”','think']},
  // two by two up Main Street, and in, while it is still light
  {flash:'#000',ft:.15,run(C){C.kids=1;C.fx=C.fx.filter(f=>f.key!=='piebox');const p=(id,x,z,s,b)=>{const a=C.act[id]||cut3Actor(C,id,{at:[x,z,'W'],s,skin:b});a.x=x;a.z=z;a.dir='W';a.pose=null;};p('cora',-28.4,-18.4);p('tobias',-27.2,-18.9);p('pip',-27,-18.05);p('k3',-21.9,-18.9,'finn');p('bram',-21.7,-18.05);p('k5',-20.3,-18.9,'pip','black');p('k6',-20.1,-18.05,'finn','black');p('wes',-18.8,-18.4);cut3Go(C,-30.6,-22.4,1);S.hour=16.9;
      for(const f of [cut3Panes('v3_post',-22,-21.4,[[34,130,44,40,2.5],[174,130,28,34,3.1]]),cut3Panes('v3_store',-34,-22.4,[[34,146,72,64,5.2],[107,146,75,46,5.2],[183,146,72,64,5.7],[114,70,24,28,6.7]])])C.fx.push(Object.assign({t:0},f));},cam:{x:-30.6,z:-22.4,k:1,t:0,xp:-32,zp:-22},mus:'',mt:2.5,wait:.05},
  {walk:{cora:[[-32.6,-18.4]],tobias:[[-33.6,-18.9],[-34,-21.3],[-34,-22.2]],pip:[[-34.3,-18.05],[-34.1,-21.3],[-34.1,-22.2]],k3:[[-33.8,-18.9],[-34,-21.3],[-34,-22.2]],bram:[[-34.4,-18.05],[-34.1,-21.3],[-34.1,-22.2]],k5:[[-21.9,-18.9],[-22,-21.2]],k6:[[-21.8,-18.05],[-22,-21.2]],wes:[[-23.4,-18.4]]},exit:{k5:'latch',k6:1,tobias:'latch',pip:1,k3:1,bram:'latch'},sp:2.5,face:{cora:'N',wes:'N'},wait:'walk'},{wait:1.4},
  // and the plate from the empty place
  {flash:'#000',ft:.15,mus:'held',run(C){S.hour=17.75;for(const id of ['cora','wes'])delete C.act[id];const a=C.act.ida;a.x=-6.72;a.z=3.62;a.dir='E';a.pose=null;cut3Strs(C,[3,4,5]);cut3Go(C,-6.2,2.5,2);for(const [id,d] of [['hollis','E'],['agnes','E'],['silas','E']])if(C.act[id])C.act[id].dir=d;},cam:{x:-6.2,z:2.5,k:2,t:0},wait:1.2},
  {flash:'#000',ft:.12,run(C){C.headGone=1;},sfx:'clink',walk:{ida:[[-8,5.2],[-15,5.4]]},sp:1.5,cam:{x:-7.6,z:2.9,k:1,t:0},wait:3.4},
  {flash:'#000',ft:.15,light:'dusk',run(C){const p=(id,x,z,d)=>{const a=C.act[id];a.x=x;a.z=z;a.dir=d;a.pose=null;};p('mae',.95,5.5,'W');p('you',-.2,5.55,'E');},hold:{mae:CUT3_H.lantern},cam:{x:.35,z:4.7,k:3,t:0,kp:2},wait:1.2},
  // it changes hands while we look at the chair
  {flash:'#000',ft:.12,cam:{x:-6.2,z:2.5,k:3,t:0,kp:2},hold:{mae:null,you:CUT3_H.lantern},sfx:'latch',wait:1.4},{flash:'#000',ft:.12,cam:{x:.35,z:4.7,k:3,t:0,kp:2},wait:.8},
  {say:['mae','“It’s just a walk.”','sad']},{wait:1}]};

// ---------------------------------------------------------------- Walking the Bounds. [0,0] is the valley's own middle, so every number here is a place on the farm.
// First the town at the fence, then (your lamp to the eight stones is in play) one lantern left there, and his
CUT3.wides.bounds={pics:CUT3_ACRE_PICS,w:760,h:560,anchor:[380,420],rest:{x:380,y:326,z:1},tall:{x:210,y:310,z:1},vig:.5,make(){const L=cut3PovMake('dusk'),H=CUT3_HOUR.dusk,F=cut3Ras(900,560),who=['ezra','otto','ida','bram','gideon','silas','hale','mae','agnes','hollis','june','dunn','nell','orla','maud'];
    // the low fence, the lane's near side, and the town along it with its back to us
    for(let i=-1;i<31;i++){const x=i*30+Math.round(cut3Hn(i,41)*4);for(let j=0;j<27;j++)for(let k=0;k<4;k++)F.set(x+k,421+j,k===0&&j>1?cut3Mix(cut3Hx(H.rim),H.tree[1],.55):H.tree[j<2?2:0]);}
    for(const y0 of [426,436])for(let x=0;x<900;x++){const y=y0+Math.round(Math.sin(x*.05+y0)*.8);F.set(x,y,cut3Mix(cut3Hx(H.rim),H.tree[1],.62));F.set(x,y+1,H.tree[1]);F.set(x,y+2,H.tree[0]);}
    return [L[0],L[1],L[2],L[3],{p:1,mix:1,draw(g,t){const X=396,Y=352;cut3Put(g,cut3Tint('scarecrow','idle','S',0,'#241c30',H.rim),X,Y);for(const [x,y,d] of [[-31,-93,1],[25,-93,-1],[-1,-149,1],[-74,3,1],[78,2,-1]])cut3Crow(g,X+x,Y+y,Math.sin(t*.9+x)>.93?'look':'perch',d);}},L[5],{c:F.done(),p:1.06,x:-70},
      {p:1.06,mix:1,draw(g,t){who.forEach((id,i)=>{const x=380+(i-7)*41,y=460+(i&1)*7,q=cut3Person(id),b=cut3Tint(q?q.use:id,'idle','N',0,'#3a2c40',H.rim),f=cut3Flick(t+i*1.7);cut3P(g,x-10,y-2,20,4,'rgba(8,5,14,.5)');cut3Put(g,b,x,y);
          const lx=x+15,ly=y-17;cut3P(g,lx-2,ly-7,1,4,'#0c0810');cut3P(g,lx+2,ly-7,1,4,'#0c0810');cut3P(g,lx-3,ly-4,7,2,'#1a1210');cut3P(g,lx-3,ly-2,7,7,'#1a1210');cut3P(g,lx-2,ly-2,5,6,'#ffb84a');cut3P(g,lx-1,ly-1,3,4,'#ffeeb0');cut3P(g,lx-3,ly+4,7,2,'#1a1210');
          g.save();g.globalCompositeOperation='lighter';for(const [r,a] of [[46,.2*f],[15,.34*f]]){const G=g.createRadialGradient(lx,ly,0,lx,ly,r);G.addColorStop(0,`rgba(255,176,84,${a})`);G.addColorStop(.5,`rgba(255,140,60,${a*.4})`);G.addColorStop(1,'rgba(255,120,40,0)');g.fillStyle=G;g.fillRect(lx-r,ly-r,r*2,r*2);}g.restore();});}}];}};
// Max, by his own pictures if they're in (creatures3.js), or the plain dog chapter 3 has till then
// how dark it is where a dog stands, 0 to 1, by the scene's own hour: the red flowers on his bandana go gold with it, so nothing at his throat is ever dark red
const cut3Dk=()=>S.hour<5?1:S.hour<7?cut3Cl((7-S.hour)/2,0,1):cut3Cl((S.hour-17)/1.6,0,1);
const cut3Tuck=(g,x,y,t,C,a)=>{const mv=a.clip==='walk';if(typeof tuck3Has==='function'&&tuck3Has()){tuck3Draw(x,y,mv?'trot':a.sat?'sit':'stand',a.dir,mv?a.d:a.sat?C.t-a.sat:C.t,{ctx:g,night:cut3Dk()});return;}const f=a.dir==='W'?-1:1,R=(X,Y,w,h,c)=>cut3P(g,x+(f>0?X:-X-w),y+Y,w,h,c),K='#4a3530',A='#f3eadf',B='#fffdf6',D='#f0dfbe';cut3P(g,x-13,y-2,26,4,'rgba(8,6,12,.35)');
  if(a.sat){R(-7,-18,12,18,K);R(-6,-17,10,16,A);R(-6,-17,4,9,B);R(1,-24,9,9,K);R(2,-23,7,7,A);R(2,-24,3,6,D);R(9,-20,4,4,K);R(6,-21,1,1,'#1a1012');R(-11,-3,5,3,K);R(1,-2,3,2,D);return;}
  const w=mv?Math.floor(a.d*4)%2:0;R(-12,-15,20,9,K);R(-11,-14,18,7,A);R(-11,-14,18,2,B);for(const [X,q] of [[-11,w],[-7,1-w],[3,w],[6,1-w]])R(X,-7,3,q?6:7,K);R(6,-21,10,9,K);R(7,-20,7,7,A);R(7,-21,3,7,D);R(14,-17,4,4,K);R(11,-18,1,1,'#1a1012');R(-16,-17,5,3,K);};
const cut3HasTuck=()=>typeof cp3F!=='function'||typeof cp3D!=='function'||!cp3D()||!!cp3F('tuck');
// a lantern standing on the ground: hers, lit, and his, dark, on the grass by her till she has lit it
function cut3LanG(k,x,z,lit){return {key:'lan_'+k,x,z,life:1e9,on(C){const q=C.lanLit&&C.lanLit[k];return C.lanOff&&C.lanOff[k]?0:lit?1:q===undefined?0:cut3KF(C.t-q,[[0,.15],[.12,.5],[.25,.2],[.6,.45],[1.3,1]]);},
  draw(g,X,Y,t,C){if(C.lanOff&&C.lanOff[k])return;g.fillStyle='rgba(6,6,10,.34)';g.beginPath();g.ellipse(X+.5,Y,6,2,0,0,7);g.fill();cut3LanH(g,X,Y-10,10,this.on(C)>0);},glow(C,t){const n=this.on(C),f=cut3Flick(t+x),w=lit?1:2;if(!n)return;cut3Glow(C,x,z,6,lit?20:34,[255,214,150],.6*f*n);cut3Glow(C,x,z,4,118*w*(.97+.03*f)*(.5+.5*n),[255,176,92],.9*f*n);}};}
CUT3_H.his=Object.assign({},CUT3_H.lantern,{glow(C,a,t){const f=cut3Flick(t),[hx,hy]=this.at(a);cut3Glow(C,a.x+hx/PPM,a.z,-hy-8,34,[255,220,160],.7*f);cut3Glow(C,a.x+hx/PPM,a.z,4,236*(.97+.03*f),[255,180,96],.95*f);}});   // his: twice as wide
const cut3Row=()=>{const r={};['ezra','otto','ida','bram','gideon'].forEach((id,i)=>{r[id]={at:[-6+i*1.5,6.5+(i&1)*.5,'N'],hold:CUT3_H.lantern};});['hollis','june','dunn','nell','orla','maud','silas'].forEach((id,i)=>{r[id]={at:[7.6+i*1.4,6.5+(i&1)*.5,'N'],hold:CUT3_H.lantern};});return r;};
CUT3.scenes['ch2_12_bounds']={real:1,place:'farm_lane',mark:'view',off:[-1,-1.4],hour:18.67,mus:'dread',fadeIn:1.2,cast:Object.assign(cut3Row(),{you:{at:[3.6,4.6,'S'],hold:CUT3_H.lantern},hale:{at:[2.6,6.45,'N'],hold:CUT3_H.lantern},mae:{at:[4.4,6.35,'N'],hold:CUT3_H.lantern},agnes:{at:[6,6.5,'N'],hold:CUT3_H.lantern},tuck:{at:[2.6,4.4,'E'],draw:cut3Tuck}}),beats:[
  {card:'bounds',run(C){if(!cut3HasTuck())delete C.act.tuck;cut3PanTo(C,cut3Tall()?{x:540,y:310,z:1,t:5,e:'io'}:{x:384,y:326,z:1.02,t:6,e:'lin'});},wait:cut3Tall()?4.6:3.4},
  {flash:'#000',ft:.15,card:'',cam:{x:4.3,z:5.05,k:1.5,t:0,up:0},wait:.7},{say:['hale','“Eight stones, and touch your lamp to each. The post stays on your right hand.”','neutral']},{say:['hale','“Then back the way you came. We’ll be here.”','neutral']},
  {wait:.3},{say:['mae','“You’ll see our lights the whole time. Just look over, and count us.”','worried'],emo:{mae:'look'}},{say:['agnes','“And if it goes quiet, look behind you.”','neutral']},
  {dir:{you:'N'},cam:{on:'you',x:-.1,z:.5,k:1.5,t:2.6,e:'io',up:0},wait:1},{walk:{you:[[3.9,3.9],[4.4,2.4],[4.7,1.4]],tuck:[[3.3,4],[4.1,3.1]]},sp:1.5,face:{tuck:'E'},wait:2.1},
  {mus:'dread',sfx:'cloth',wait:.5},{run(C){const a=C.act.tuck;if(a)a.sat=C.t;},wait:'walk'},{emo:{tuck:'...'},sfx:['cricket',['cricket']],wait:1.6}]};
CUT3.scenes['ch2_12_bounds/2']={real:1,place:'farm_lane',mark:'view',off:[-1,-1.4],hour:19.5,mus:'dread',fadeIn:.8,cast:{you:{at:[-1.2,6.3,'E'],hold:CUT3_H.lantern},agnes:{at:[2.9,6.4,'N']},tuck:{at:[-2.3,6.75,'E'],draw:cut3Tuck}},beats:[
  {fx:[cut3LanG('hers',3.42,6.45,1),cut3LanG('his',2.42,6.5,0)],pre:['last_night'],run(C){if(!cut3HasTuck())delete C.act.tuck;},cam:{x:1.4,z:4.6,k:1,t:0},walk:{you:[[1.65,6.35]],tuck:[[.5,6.75]]},sp:1.5,face:{you:'E',tuck:'E'},wait:.9},{mus:'',mt:1.2,cam:{x:2.2,z:5.6,k:2,t:2.2,e:'io'},wait:'walk'},{dir:{agnes:'W'},wait:1},
  // hers, and his beside it, dark; then his takes, and its light goes twice as far
  {flash:'#000',ft:.12,cam:{x:2.6,z:5.95,k:3,t:0},wait:1.3},{sfx:'flame',run(C){C.lanLit={his:C.t};},wait:2.6},
  {flash:'#000',ft:.12,hold:{you:CUT3_H.his},run(C){C.lanOff={his:1};},cam:{x:2.2,z:5.6,k:2,t:0},wait:.6},
  {say:['agnes','“This was his. It was in the corn. It was standing up.”','neutral']},{say:['agnes','“Never let it go out. Not once.”','neutral']},{wait:.5},
  // she goes without looking at the hill; we hear her go
  {flash:'#000',ft:.2,run(C){C.lanOff={his:1,hers:1};delete C.act.agnes;},cam:{x:1.4,z:5.7,k:1.5,t:0},sfx:'foot',wait:.6},{sfx:'foot',wait:.6},{sfx:'foot',wait:1.1},{dir:{you:'N',tuck:'E'},wait:.8},
  {flash:'#000',ft:.15,card:'last_night',run(C){C.wide.w={alone:1,out:1,dim:.25,t0:C.t-60};Object.assign(C.wide.v,cut3Tall()?{x:366,y:470,z:1.4}:{x:330,y:470,z:1.4});cut3PanTo(C,cut3Tall()?{x:366,y:470,z:1.5,t:4}:{x:326,y:474,z:1.5,t:4});},wait:2.6}]};

// ---------------------------------------------------------------- the back door, at first light and at noon. No words, no music, and nothing jumps
Object.assign(CUT3_SFX,{clock(n){for(let i=0;i<(n||3);i++)A.tone(i&1?1500:1850,.03,'square',.012,{delay:i*.92});},
  hens(){for(let i=0;i<9;i++)A.tone(430+Math.random()*160,.07+(i%3===2?.12:0),'sawtooth',.02,{delay:.02+i*.16+Math.random()*.06,pan:Math.random()*1.2-.6});}});
const cut3InP=(P,x,y)=>{let k=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const [a,b]=P[i],[c,d]=P[j];if((b>y)!==(d>y)&&x<(c-a)*(y-b)/(d-b)+a)k=!k;}return k;};
// a stick, a bone, a rail: from here to there, thick to thin, round
function cut3Rod(R,x0,y0,x1,y1,w0,w1,rm,lx,ly){const L=Math.hypot(x1-x0,y1-y0)||1,nx=-(y1-y0)/L,ny=(x1-x0)/L,W=Math.max(w0,w1)+1;for(let y=Math.floor(Math.min(y0,y1)-W);y<=Math.max(y0,y1)+W;y++)for(let x=Math.floor(Math.min(x0,x1)-W);x<=Math.max(x0,x1)+W;x++){const u=cut3Cl(((x-x0)*(x1-x0)+(y-y0)*(y1-y0))/(L*L),0,1),w=w0+(w1-w0)*u,dx=x-(x0+(x1-x0)*u),dy=y-(y0+(y1-y0)*u),d=Math.hypot(dx,dy);if(d>w)continue;const s=(dx*nx+dy*ny)/w,v=d>w-1?0:.42+.4*(s*(nx*(lx||-.5)+ny*(ly||-.6)))+(cut3Hn(Math.round(u*L)>>1,Math.round(s*3))-.5)*.2;R.set(x,y,rm[cut3Cl(Math.floor(v*rm.length),0,rm.length-1)]);}}
const CUT3_BD={x0:300,x1:462,y0:126,y1:412};   // the doorway: its two sides, the lintel, the boards
// noon: the washing, and the hens; the frame of the doorway is laid over them again
function cut3Yard12(g,t){const B=CUT3_BD,ln=x=>214+Math.round(9*Math.sin((x-B.x0)/162*3.14));for(let x=B.x0;x<B.x1;x++)cut3P(g,x,ln(x),1,1,'#4a3c30');for(const [x0,w,h,c,k] of [[306,58,74,['#f8f4e6','#e4dcc8','#c8c0b0'],0],[372,34,52,['#c8402c','#a42c20','#7c201a'],1],[414,46,66,['#e8ecee','#c8d0d8','#a4b0bc'],0]])for(let i=0;i<w;i++){const x=x0+i,s=Math.sin(t*1.5+x*.07),y0=ln(x)+1,L=h+Math.round(s*4),q=Math.sin(x*.32+t*1.5);if(k&&(i<8||i>25)&&true){cut3P(g,x,y0+2,1,20+(s*2|0),c[q>.3?1:2]);continue;}cut3P(g,x,y0,1,L,c[q>.35?0:q>-.45?1:2]);cut3P(g,x,y0+L-1,1,1,c[2]);if(i===3||i===w-4)cut3P(g,x-1,y0-3,2,5,'#8a6a40');}
  const m=SPR.chicken,im=m&&IMG[m.src];let i=0;for(const [x,y,f,p] of [[384,350,1,1.9],[322,358,1,0],[436,362,-1,2.3],[352,371,-1,1.4],[408,378,1,3.1],[330,390,1,.7],[442,394,-1,2.7]]){const pk=((t*.8+p)%2.4)<.7;cut3P(g,x-7,y-1,14,2,'rgba(50,46,14,.45)');if(typeof hen3Draw==='function'&&hen3Draw(x,y,pk?'peck':'stand',f<0?'W':'E',t+p,{ctx:g,coat:i++%3}))continue;if(!im)continue;const F=Math.floor(t*(pk?6:1.4)+p)%Math.max(1,Math.floor(im.width/m.fw));g.drawImage(im,F*m.fw,0,m.fw,m.fh,Math.round(x-m.fw/2),Math.round(y-m.fh+1+(pk?1:0)),m.fw,m.fh);}}
// his doors, from inside: one wall, one floor, one door in three lights (tools/art2x/reset/cutpic.py)
CUT3.wides.back_dawn={w:760,h:560,anchor:[381,270],rest:{x:381,y:273,z:1},tall:{x:381,y:290,z:1.25},vig:.3,pics:['back_dawn'],make:()=>[{c:cut3Im('back_dawn'),p:1},{p:1,draw(g,t){   // the thread of smoke, and nothing else
    for(let i=0;i<70;i++){const u=i/70,y=172-i*.86,x=394+Math.sin(u*7-t*1.1)*u*9+Math.sin(u*17-t*1.9)*u*3;if(y<B.y0+1)break;const a=(1-u)*.62;cut3P(g,Math.round(x),Math.round(y),u<.3?1:2,1,`rgba(222,226,224,${a.toFixed(2)})`);}
    for(let i=0;i<46;i++){const u=i/46,y=B.y0-2-i*.9,x=396+Math.sin((u+.6)*7-t*1.1)*(6+u*14);cut3P(g,Math.round(x),Math.round(y),2+(u>.5?1:0),1,`rgba(150,160,172,${((1-u)*.28).toFixed(2)})`);}}}]};
CUT3.wides.back_noon={w:760,h:560,anchor:[381,270],rest:{x:381,y:273,z:1},tall:{x:381,y:290,z:1.25},vig:.25,pics:['back_noon','back_noon_front'],make:()=>[{c:cut3Im('back_noon'),p:1},{p:1,draw:cut3Yard12},{c:cut3Im('back_noon_front'),p:1}]};
function cut3Bed(PL,q){const H=560,Q=cut3Ras(900,H);for(let x=0;x<900;x++){const t=486-26*Math.exp(-(((x-330)/74)**2))-24*Math.exp(-(((x-548)/80)**2))+cut3Vn(x/30,2)*6;for(let y=Math.round(t);y<H;y++){const a=Math.floor((x+(y-t)*.3)/38),b=Math.floor((y-t+cut3Vn(x/40,5)*8)/30);let v=.34+((a+b)&1?.16:-.04)+(cut3Vn(x/6,y/6)-.5)*.16+(y-t<3?.34:0)-(y-t)/260;Q.set(x,y,Q.q(q,cut3Cl(v,0,.99),x,y,.8));}}
  const pB=(x,y,w,h,v)=>{for(let j=0;j<h;j++)for(let i=0;i<w;i++)Q.set(x+i,y+j,Q.q(PL,cut3Cl((v?.3+.4*Math.sin((i+.5)/w*3.14):.34+(j<3?.4:0))+(cut3Vn((x+i)/(v?2:20),(y+j)/(v?20:2))-.5)*.2-(i===0||i===w-1&&v?.5:0),0,.99),x+i,y+j,.6));};pB(150,470,600,15,0);pB(132,424,20,140,1);pB(748,424,20,140,1);pB(128,414,28,12,0);pB(744,414,28,12,0);return Q.done();}
CUT3.wides.back_shut={w:760,h:560,anchor:[400,300],rest:{x:392,y:300,z:1},tall:{x:392,y:300,z:1},vig:.35,pics:['back_shut','back_bed'],make:()=>[{c:cut3Im('back_shut'),p:1},{c:cut3Im('back_bed'),p:1.12,x:-70}]};
CUT3.scenes['ch2_13_back_door']={set:'black',light:'day',fadeIn:1.6,cast:{},beats:[{card:'back_shut',pre:['back_dawn'],sfx:[['clock',5]],run(C){cut3PanTo(C,cut3Tall()?{x:384,y:304,z:1,t:7,e:'lin'}:{x:392,y:312,z:1,t:7,e:'lin'});},wait:2.2},{wait:2.4}]};
CUT3.scenes['ch2_13_back_door/2']={set:'black',light:'day',fadeIn:.15,cast:{},beats:[{card:'back_dawn',pre:['back_noon','acre_day'],mus:'',wait:3},
  {flash:'#fff6dc',ft:.14,card:'back_noon',sfx:'hens',wait:2.2},{card:'acre_day',flash:'#000',ft:.1,run(C){C.wide.w={};Object.assign(C.wide.v,cut3Tall()?{x:396,y:300,z:1.1}:{x:396,y:300,z:1.1});cut3PanTo(C,{x:396,y:288,z:1.5,t:2.6,e:'io'});},wait:2.6},
  {card:'back_noon',flash:'#000',ft:.1,run(C){Object.assign(C.wide.v,{x:381,y:300,z:1.5});cut3PanTo(C,{x:381,y:cut3Tall()?388:440,z:1.5,t:1.5});},wait:2.8},
  {flash:'#000',ft:.2,card:'',wait:.4},{title:'Two<br><span style="font-size:.52em">Grandpa’s Promises</span>',sfx:'bell1',wait:3.2},{title:'',wait:1.2}]};

// ---------------------------------------------------------------- chapter 3. The keeping (14), the face at the glass (15), the hat (16)
// a round thing, lit: w and h its half sizes; tx(u,v) adds to the light at a point
function cut3Ball(R,cx,cy,w,h,rm,lx,ly,tx){const n=rm.length;for(let y=-Math.floor(h);y<=h;y++){const q=w*Math.sqrt(Math.max(0,1-(y/h)*(y/h)));for(let x=-Math.floor(q);x<=q;x++){const u=x/w,v=y/h,z=Math.sqrt(Math.max(0,1-u*u-v*v)),e=Math.floor(q)-Math.abs(x)<1||h-Math.abs(y)<1;const l=e?0:.2+.62*Math.max(0,u*lx+v*ly+z*.55)+(tx?tx(u,v):0);R.set(cx+x,cy+y,rm[cut3Cl(Math.floor(l*n+CUT3_BAY[((cy+y)&3)*4+((cx+x)&3)]*.6),0,n-1)]);}}}
// a wall of upright boards
const cut3Boards=(R,x0,y0,x1,y1,rm,w,f)=>{for(let y=y0;y<y1;y++)for(let x=x0;x<x1;x++){const c=((x-x0)%w+w)%w,k=Math.floor((x-x0)/w);let v=.5+(cut3Vn(x/2.6+k*9,y/44)-.5)*.3+(cut3Hn(k,x0)-.5)*.14;if(c<2)v-=.34;else if(c===2)v+=.1;R.set(x,y,R.q(rm,cut3Cl(v+(f?f(x,y):0),0,.99),x,y,.7));}};

// ---- Agnes's house, in at her front door. At dusk: the hall, and at the end of it a shut door with light under it
CUT3.wides.ag_hall={w:760,h:560,rest:{x:384,y:286,z:1},tall:{x:380,y:300,z:1},vig:.35,pics:['ag_hall'],make:()=>[{c:cut3Im('ag_hall'),p:1}]};
function cut3AgBack(hr){const F=cut3Ras(420,640),d=hr==='day',HR=d?cut3Rmp('#3a3640','#5c5660','#847c84','#aca4a6','#d0c8c4','#ece6de'):cut3Rmp('#0c0c14','#16161f','#24232e','#363440','#4c4854','#6a6470'),CG=d?cut3Rmp('#16261e','#24402f','#36604a','#4c8064','#6aa080'):cut3Rmp('#07090c','#0c1114','#141c1e','#1e2a2a','#2c3c3a'),SK=d?cut3Rmp('#5a3426','#8e5a40','#c48a66','#e4b48e'):cut3Rmp('#120d10','#221719','#382624','#523a32');
  cut3Ball(F,118,640,190,196,CG,.55,-.6,(u,v)=>(Math.sin((u*9+v*3)*6.3)*.05)+(cut3Hn((u*90)|0,(v*90)|0)-.5)*.1);cut3Ball(F,120,436,40,46,SK,.5,-.3);cut3Ball(F,118,356,78,84,HR,.6,-.45,(u,v)=>Math.sin(Math.atan2(v+1.1,u)*46)*.09-(v>.72?.2:0));cut3Ball(F,112,258,41,37,HR,.6,-.5,(u,v)=>Math.sin((Math.hypot(u,v)*9+Math.atan2(v,u)*1.6)*2)*.1);
  for(let i=-22;i<=26;i++)F.box(112+i,290+Math.round(Math.abs(i)*.06),1,4,cut3Hx(d?(i&2?'#7a3a52':'#9c5068'):(i&2?'#1c121a':'#281a24')));return F.done();}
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
    return [{p:1,c:R.done()},{p:1,mix:1,draw(g,t){const f=cut3Flick(t);cut3Flame(g,508,wy1-21,11,t,0);const G=g.createRadialGradient(508,wy1-26,0,508,wy1-26,44);G.addColorStop(0,`rgba(255,206,120,${(.5*f).toFixed(3)})`);G.addColorStop(1,'rgba(255,170,80,0)');g.save();g.globalCompositeOperation='lighter';g.fillStyle=G;g.fillRect(460,150,96,96);g.restore();}},{p:1.3,c:F,x:-8,y:-6}];}};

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
CUT3.wides.lamp_low={w:760,h:560,rest:{x:384,y:262,z:1.5},tall:{x:372,y:270,z:1.5},vig:.85,make:()=>cut3LampMake()};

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
  for(let y=Y0-6;y<Y1+6;y++)for(let x=X0-6;x<X1+6;x++){const h=hy(x);if(y<h){let c=R.q(SK,cut3Cl(.02+(y-Y0)/212*.98+(cut3Fbm(x/70,y/14,3)-.5)*.26+Math.max(0,1-Math.hypot((x-318)/150,(y-226)/80))*.3,0,.99),x,y,1);const s=Math.hypot(x-318,y-222);if(s<15)c=[255,250,224];else if(s<19)c=[255,238,186];R.set(x,y,c);}else R.set(x,y,R.q(GR,cut3Cl(.8-(y-h)/110+(cut3Vn(x/5,y/6)-.5)*.4-(x-318)/900+(y-h<3?.3:0),0,.99),x,y,.9));}
  for(let y=248;y<Y1+6;y++)for(let x=X0-6;x<X1+6;x++){const h=hy(x),v=250+cut3Vn(x/22,4)*5;if(y<v||y>=h)continue;const d=y-v;R.set(x,y,R.q(cut3Rmp('#8c8a90','#a89c90','#c0ac88','#d8c090','#eed6a0'),cut3Cl(.74-d/90+(cut3Vn(x/9,y/3)-.5)*.4+Math.max(0,1-Math.abs(x-318)/40)*.2,0,.99),x,y,1));}
  yield;
  // the town, away down to the left: a few roofs, and the smoke going straight up from every one
  for(const [x,y,w,c] of [[244,275,15,'#5a3a34'],[263,268,12,'#4a3a40'],[282,274,14,'#6a4438'],[302,266,10,'#503a3c']]){for(let j=0;j<7;j++)R.box(x,y-7+j,w,1,cut3Hx(c));for(let j=0;j<6;j++)R.box(x+4-j,y-13+j,w-8+j*2,1,cut3Hx(j?'#7a4e40':'#c08a68'));R.box(x+w-6,y-16,3,5,cut3Hx('#5a3c38'));R.box(x+3,y-3,2,3,[250,208,120]);}
  // the corn: a long way back. It stands along the foot of the sky, on the far side of the hill
  for(let x=X0-6;x<X1+6;x++){const h=hy(x);if(x<330)continue;const b=h-1+(x<410||x>524?0:0),n=5+cut3Hn(x>>1,3)*5;for(let j=0;j<n;j++)R.set(x,Math.round(b-j),j>n-2?[214,180,110]:(x+j)&1?[122,104,58]:[92,82,48]);}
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
  let him=null;return [{p:.94,c:out},{p:.94,mix:1,draw(g,t){if(!him){const c=cut3PostCv('S');if(c){const s=.56,k=cut3Mk(Math.ceil(c.width*s),Math.ceil(c.height*s));k.g.imageSmoothingEnabled=true;k.g.imageSmoothingQuality='high';k.g.drawImage(c,0,0,k.width,k.height);const e=k.g.getImageData(0,0,k.width,k.height),z=e.data;for(let i=0;i<z.length;i+=4){z[i+3]=z[i+3]>110?255:0;const lit=i%(k.width*4)<4||!z[i-1];z[i]=Math.min(255,z[i]*.86+(lit?90:14));z[i+1]=z[i+1]*.8+(lit?60:8);z[i+2]=z[i+2]*.82+(lit?30:12);}k.g.putImageData(e,0,0);him=k;}}
      if(him){for(let i=0;i<30;i++)cut3P(g,474+i,Math.round(240+i*.22),3,2,'rgba(40,34,20,.34)');g.drawImage(him,470-Math.round(him.width/2),242-him.height+2);}
      for(const [x,y] of [[253,258],[269,251],[290,257],[306,249]])for(let i=0;i<44;i++){const u=((t*.16+i/44)%1);cut3P(g,x+Math.round(Math.sin(u*5+x)*.8*u),Math.round(y-u*112),u>.5?2:1,2,`rgba(236,226,232,${(.62*(1-u)).toFixed(2)})`);}}},
    {p:1,c:front},{p:1,mix:1,draw(g,t){if(!o.burn)return;const X=o.lx||504,y=Y1-52,f=cut3Flick(t);cut3Flame(g,X,y+2,17,t,0);const G=g.createRadialGradient(X,y-8,0,X,y-8,58);G.addColorStop(0,`rgba(255,206,130,${(.34*f).toFixed(3)})`);G.addColorStop(1,'rgba(255,180,90,0)');g.save();g.globalCompositeOperation='lighter';g.fillStyle=G;g.fillRect(X-60,y-70,120,120);g.restore();}}].concat(o.more?o.more():[]);}
CUT3.wides.dawn_glass={w:760,h:560,rest:{x:392,y:214,z:1},tall:{x:412,y:250,z:1},vig:.5,make:()=>cut3DawnMake('dawn_glass',{wax:1,lx:300})};

// ---- a door that has been shut all night, with the morning under it. o.chair: a chair wedged beneath its handle
const cut3Motes={p:1,draw(g,t){for(let i=0;i<16;i++){const u=(t*.03+cut3Hn(i,3))%1,a=Math.sin(u*3.14);if(a>.2)cut3P(g,Math.round(290+cut3Hn(i,1)*190+Math.sin(t*.5+i)*7),Math.round(434-u*150),1,1,a>.7?'rgba(255,236,190,.5)':'rgba(255,236,190,.25)');}}};   // dust, in what comes in under the door
CUT3.wides.front_shut={w:760,h:560,rest:{x:381,y:292,z:1},tall:{x:381,y:300,z:1.25},vig:.3,pics:['front_shut'],make:()=>[{c:cut3Im('front_shut'),p:1},cut3Motes]};
CUT3.wides.back_morn={w:760,h:560,rest:{x:381,y:292,z:1},tall:{x:381,y:300,z:1.25},vig:.3,pics:['back_morn'],make:()=>[{c:cut3Im('back_morn'),p:1},cut3Motes]};
const CUT3_ST=()=>cut3Rmp('#3a2410','#6a4a20','#9c7432','#c89c4a','#e8c674','#fbe6a4'),CUT3_BA=()=>cut3Rmp('#5c2c2c','#8c4844','#b4706a','#d2948a','#e8b4a6');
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
    return [{p:1,c:R.done()},{p:1,mix:1,draw(g,t){const f=cut3Flick(t);cut3Flame(g,622,204,9,t,0);const G=g.createRadialGradient(622,196,0,622,196,42);G.addColorStop(0,`rgba(255,210,130,${(.42*f).toFixed(3)})`);G.addColorStop(1,'rgba(255,180,90,0)');g.save();g.globalCompositeOperation='lighter';g.fillStyle=G;g.fillRect(578,150,90,90);g.restore();}}];}};
// from right above it, crown down on the table: inside the band, in ink
const CUT3_EH=['11110000100010000','10000000100010000','10000000100010000','11100000111110000','10000000100010000','10000000100010000','11110010100010010'];
CUT3.wides.hat_in={w:760,h:560,rest:{x:380,y:262,z:1},tall:{x:380,y:280,z:1},vig:.55,*make(){const W=760,H=560,R=cut3Ras(W,H),X=380,Y=300,S=CUT3_ST(),BA=cut3Rmp('#5a4028','#86643e','#b08c58','#d0b07c','#e8d0a0','#f8ecc8'),WD=cut3Rmp('#1c0e08','#341c0e','#523018','#744a26','#986a3a');
    for(let y=0;y<H;y++)for(let x=0;x<W;x++){let v=.42+(cut3Vn(x/70,y/2)-.5)*.34-(y%112<3?.3:0);v-=Math.max(0,1-Math.hypot((x-X)/390,(y-Y-20)/300))*.36;R.set(x,y,R.q(WD,cut3Cl(v,0,.99),x,y,.8));}yield;
    for(let y=-250;y<=250;y++)for(let x=-330;x<=330;x++){const a=Math.atan2(y*1.3,x),o=Math.hypot(x/318,y/242)+(cut3Vn((a+4)*3,9)-.5)*.03;if(o>1)continue;const q=Math.hypot(x/196,(y+4)/150);
      if(q>=1){const n=o*16,ln=Math.floor(n);let v=.56-x/1500-y/900+(n%1<.13?-.2:0)+(((Math.floor(a*44)+ln)&1)?.07:-.05)-(q<1.05?.24:0);if(o>.965)v-=.3;R.set(X+x,Y+y,R.q(S,cut3Cl(v,0,.99),x,y,.8));continue;}
      const b=Math.hypot(x/160,(y-16)/112);if(b>=1){let v=.5-y/420+(cut3Vn(x/6,y/6)-.5)*.16+(q>.97?.2:0)-(b<1.03?.4:0)-(y>40?.12:0);if(Math.abs(q-.955)<.007&&(Math.floor(a*60)&1))v-=.4;R.set(X+x,Y+y,R.q(BA,cut3Cl(v,0,.99),x,y,.6));continue;}   // the band, inside: cloth, stitched, gone soft with one man's head
      const f=Math.hypot(x/104,(y-34)/72);if(f>=1){let v=.3-y/600+x/1400+((b*9)%1<.16?-.14:0)+((Math.floor(a*34)&1)?.04:-.04);R.set(X+x,Y+y,R.q(S,cut3Cl(v,0,.99),x,y,.8));}else{const n=f*7;R.set(X+x,Y+y,R.q(S,cut3Cl(.24+(1-f)*.05-y/900+(n%1<.18?-.14:0)+((Math.floor(a*30)+Math.floor(n))&1?.04:-.03),0,.99),x,y,.8));}}
    yield;
    // E.H. The ink has gone brown and run a little into the weave
    for(let j=0;j<7;j++)for(let i=0;i<17;i++)if(CUT3_EH[j][i]==='1')for(let b=0;b<4;b++)for(let a=0;a<4;a++){const x=X-32+i*4+a,y=Y-137+j*4+b+Math.round(Math.pow((i-8)/8,2)*3);R.mix(x,y,[44,22,20],.9-cut3Hn(x,y)*.22);if(cut3Hn(x+3,y)>.8)R.mix(x+(a>1?1:-1),y+1,[70,40,30],.4);}
    return [{p:1,c:R.done()}];}};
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
    if(C.onb)cut3Lan(g,X-10,Y-9,C.lit);},glow(C,t){if(C.onb&&C.lit){const f=cut3Flick(t);cut3Glow(C,2.19,.12,16,30,[255,200,130],.7*f);}}}]);   // (while she pours, the can and the funnel are in front of her, and she's in front of them)
CUT3.scenes['ch3_14_keeping']={real:1,place:'agnes_house',mark:'porch',out:CUT3_POUT,hour:12.5,mus:'valley',fadeIn:.9,cast:{you:{at:[.3,3.4,'N'],hold:CUT3_H.lantern},agnes:{at:[1.05,.18,'S']}},beats:[
  {fx:CUT3_AGOIL,run(C){C.act.you.lamp=0;},cam:{x:1.2,z:-.3,k:1.25,t:0,kp:1.5,xp:1},walk:{you:[[.25,1.1]]},sp:1.5,face:{you:'N'},wait:1.2},{wait:'walk'},{dir:{agnes:'W',you:'E'},cam:{x:1.3,z:-.75,k:1.5,t:1.8,e:'io',xp:1.1},say:['agnes','“Give me that.”','neutral']},
  // it's on her table, and she's at it with her back to us
  {flash:'#000',ft:.15,hold:{you:null},run(C){C.onb=1;C.pour=1;const a=C.act.agnes;a.x=2.24;a.z=.5;a.dir='N';},sfx:'clink',wait:.8},{sfx:'glug',wait:1.3},
  {say:['agnes','“Hold still, it drips.”','neutral']},{sfx:'glug',wait:1.2},
  {ask:[['“What did he do up there every night?”',[{say:['agnes','“The same as the night before. That was all there was to it.”','neutral']}]],['“I can fill my own lantern.”',[{say:['agnes','“I’m sure you can, dear.”','worried']},{sfx:'glug',wait:1.1}]]]},
  {run(C){C.pour=0;},sfx:'clink',wait:.4},{dir:{agnes:'W',you:'E'},say:['agnes','“The lamp in your window. Lit by dusk, and it burns till morning.”','neutral']},{say:['agnes','“The first thing you pick of a day isn’t yours. It goes on the flat stone, by the post.”','neutral']},
  {say:['agnes','“And round the stones, if your legs are up to it. He did it in all weathers.”','neutral']},
  {ask:[['“What is it for?”',[{dir:{agnes:'N'},sfx:'cap',wait:1},{dir:{agnes:'W'},wait:.3},{say:['agnes','“Every night.”','neutral']}]],['“And if I don’t?”',[{say:['agnes','“I couldn’t tell you. He never didn’t.”','neutral']}]]]},
  {dir:{agnes:'N',you:'N'},cam:{x:1,z:-1.75,k:2.5,t:1.1,e:'io',kp:2},pre:['ag_room'],wait:1},
  {card:'ag_room',mus:'',mt:.8,sfx:'low1',run(C){cut3PanTo(C,cut3Tall()?{x:470,y:270,z:1.06,t:6,e:'lin'}:{x:412,y:262,z:1.08,t:6,e:'lin'});},wait:2.6},
  {card:'',cam:{x:1.3,z:-.75,k:1.5,t:0,xp:1.1},dir:{agnes:'W',you:'N'},wait:.8},{dir:{you:'E'},say:['agnes','“I air it, of an afternoon.”','neutral']},{mus:'valley',mt:2.5,say:['agnes','“Talk to it if you want. He used to. Just don’t tell it who you are.”','neutral']},
  {dir:{agnes:'N'},wait:.4},{run(C){C.lit=1;},sfx:'match',wait:.8},{walk:{agnes:[[3.1,.62]]},sp:1.2,face:{agnes:'W'},wait:'walk'},{say:['agnes','“There.”','worried']},{walk:{you:[[1.5,.8]]},sp:1.4,face:{you:'E'},wait:'walk'},
  {flash:'#000',ft:.12,hold:{you:CUT3_H.lantern},run(C){C.onb=0;C.act.you.lamp=1;},sfx:'clink',wait:.6},{say:['agnes','“Now you’re not going home in the dark.”','worried']},{say:['agnes','“There’s soup. I made for two.”','worried']},{wait:.7}]};

// 15. The face. Nobody says a word, and nothing in it hurries
CUT3.scenes['ch3_15_face']={real:1,room:'cabin',mark:[0,0],light:'dark',cutOut:1,mus:'',fadeIn:.8,cast:{you:{at:[1.3,2.62,'S'],draw:cut3Abed},tuck:{at:[2.5,2.5,'N'],draw(g,x,y,t,C,a){if(C.b0===undefined)return;
      // 16 px in 2.6 s: slowly enough for his paws to keep to the boards
      const T=Math.max(0,C.t-C.b0),u=cut3Cl(T/2.6,0,1),up=Math.round(16*(1-u));g.save();g.fillStyle='rgba(6,5,10,.4)';g.beginPath();g.ellipse(x,y-up,9,3,0,0,7);g.fill();if(typeof tuck3Has==='function'&&tuck3Has())tuck3Draw(x,y-up,u<1?'back':'growl','N',u<1?T:T-2.6,{ctx:g,night:1});else if(typeof cp3DogDraw==='function')cp3DogDraw(x,y-up,{});g.restore();}}},beats:[
  {run(C){cut3Bare(C);cut3Lamp3(C,0);const b=cut3Bd(),y=C.act.you,k=C.act.tuck;y.x=b[0];y.z=b[1]+.02;y.up=0;k.x=b[0]+1.14;k.z=b[1]-.1;C.bd=b;},card:'lamp_low',pre:['curtain','glass'],sfx:[['clock',3]],wait:2.4},{run(C){C.wide.w.blue=C.t+.1;},wait:1},{run(C){C.wide.w.out=C.t;},sfx:'snuffs',wait:2},
  {card:'',fx:[{key:'stovelight',x:0,z:0,life:1e9,over:1,draw(g,X,Y,t,C){const s=cut3In(/stove/,[4.9,.95]),f=.88+.12*Math.sin(t*2.3)*Math.sin(t*5.1),b=C.bd,w=g.canvas.width,h=g.canvas.height,N=cut3Buf('nt',w,h),n=N.g;n.globalCompositeOperation='source-over';n.fillStyle='#0c0e20';n.fillRect(0,0,w,h);n.globalCompositeOperation='lighter';
      const G=(x,z,up,r,c,a)=>cut3GlowPx(n,X+x*PPM,Y+z*PPM-up,r,c,a);G(s[0],s[1],14,170,[255,66,22],.95*f);G(s[0],s[1]+.3,8,60,[255,120,50],.6*f);G(b[0],b[1],62,104,[96,116,176],.72);G(b[0]+.9,b[1],20,76,[90,100,150],.42);g.save();g.globalCompositeOperation='multiply';g.drawImage(N,0,0,w,h,0,0,w,h);g.restore();}}],run(C){const b=C.bd;cut3Go(C,b[0]+.7,b[1]-1.7,2);C.b0=C.t+.45;},tick:1,sfx:'grr',wait:.4},
  {run(C){C.sit=C.t;},wait:3.1},
  {card:'curtain',run(C){C.wide.w={t0:C.t+.9};},wait:4.3},{run(C){C.wide.w.tap=C.t+1.5;},wait:1.5},{sfx:'tap1',wait:1.3},
  {card:'glass',mus:'dread',mt:.05,wait:1.6}],tick(C){const y=C.act.you;if(y&&C.sit!==undefined)y.up=(C.t-C.sit)/.7;}};
CUT3.scenes['ch3_15_face/2']={set:'black',light:'day',cutIn:1,mus:'',fadeOut:.5,cast:{},beats:[{card:'glass',pre:['dawn_glass'],run(C){C.dw=C.t;C.wide.w={f:C=>({ph:'dawn',pt:Math.min(3,C.t-C.dw),T:70,t:70})};},wait:1.2},{sfx:'hennow',wait:1.6},
  {card:'dawn_glass',flash:'#060307',ft:.3,run(C){cut3PanTo(C,cut3Tall()?{x:424,y:246,z:1.05,t:6,e:'lin'}:{x:398,y:212,z:1.05,t:6,e:'lin'});},wait:3.2}]};

// 16. Both doors shut. Max is under the table, and there's a hat on it
CUT3.scenes['ch3_16_hat']={real:1,room:'cabin',mark:[0,0],light:'morn',mus:'wind',fadeIn:1.1,cast:{you:{at:[1.3,2.62,'S'],draw:cut3Abed},tuck:{at:[4.2,3.38,'W'],draw(g,x,y,t,C,a){cut3TuckLie(g,x-3,y+9,t,C,a);}}},beats:[
  {fx:[{key:'sun16',x:0,z:0,life:1e9,glow(C,t){const b=C.bd||[1.3,2.6];cut3Glow(C,b[0]+.4,b[1]-1.3,10,130,[255,206,150],.8);cut3Glow(C,(C.tb||[4.2])[0],(C.tb||[0,3.4])[1],10,110,[255,214,168],.62);cut3Glow(C,3,5.4,0,120,[255,200,140],.5);}},
      {key:'beam16',x:0,z:0,life:1e9,over:1,draw(g,X,Y,t,C){const b=C.bd,x=X+(b[0]+.1)*PPM,y=Y-8;g.save();g.globalCompositeOperation='lighter';for(const [a,w,s,l,k] of [[-14,13,96,150,.17],[4,13,96,150,.17]]){const G=g.createLinearGradient(x+a,y-20,x+a+s,y-20+l);G.addColorStop(0,`rgba(255,206,140,${k})`);G.addColorStop(.7,`rgba(255,190,120,${k*.6})`);G.addColorStop(1,'rgba(255,170,100,0)');g.fillStyle=G;g.beginPath();g.moveTo(x+a,y-20);g.lineTo(x+a+w,y-20);g.lineTo(x+a+w*2.2+s,y-20+l);g.lineTo(x+a+s,y-20+l);g.fill();}
        for(let i=0;i<14;i++){const u=(t*.03+cut3Hn(i,3))%1,v=cut3Hn(i,5);cut3P(g,Math.round(x+v*110+Math.sin(t*.4+i)*5),Math.round(y+v*120+16-u*40),1,1,`rgba(255,232,180,${(.6*Math.sin(u*3.14)).toFixed(2)})`);}g.restore();}},
      {key:'hat16',x:4.2,z:3.4,dz:.02,life:1e9,draw(g,X,Y,t,C){if(C.took)return;const T=C.tb||[4.2,3.4];g.drawImage(cut3HatArt(),Math.round(X+(T[0]-4.2)*PPM)-14,Math.round(Y+(T[1]-3.4)*PPM)-32);}}],
    run(C){cut3Bare(C);cut3Lamp3(C,1);const b=cut3Bd(),T=cut3Tb(),y=C.act.you,k=C.act.tuck;C.bd=b;C.tb=T;y.x=b[0];y.z=b[1]+.02;y.up=0;k.x=T[0];k.z=T[1]-.02;cut3Go(C,b[0]+.7,b[1]-1.1,2);for(const o of OBJ)if(o.room==='cabin'&&!o.hide&&/^in_chair/.test(o.spr||'')){o.hide=true;C.save.out.push(o);}},pre:['front_shut','back_morn','hat_table','hat_in','hat_hill'],wait:2.2},
  {card:'front_shut',run(C){cut3PanTo(C,{y:cut3Tall()?294:284,t:4,e:'lin'});},wait:1.9},{card:'back_morn',run(C){cut3PanTo(C,{y:cut3Tall()?294:284,t:4,e:'lin'});},wait:1.7},
  {card:'',run(C){const T=C.tb;cut3Go(C,T[0]-.1,T[1]-.3,3);C.act.tuck.wag=C.t+.3;},sfx:'wag',wait:.95},{run(C){C.act.tuck.wag=C.t;},sfx:'wag',wait:1.1},{run(C){C.act.tuck.wag=C.t;},wait:.9},
  {card:'hat_table',run(C){Object.assign(C.wide.v,cut3Tall()?{x:366,y:350,z:1.1}:{x:384,y:334,z:1.1});cut3PanTo(C,cut3Tall()?{x:366,y:286,z:1.1,t:1.8,e:'io'}:{x:384,y:262,z:1.1,t:1.8,e:'io'});},wait:3.4},
  {card:'',run(C){const T=C.tb,y=C.act.you;y.draw=null;y.up=0;y.x=T[0]-2.5;y.z=T[1]+1.25;cut3Go(C,T[0]-.6,T[1]-.2,2);C.act.you.path=null;},dir:{you:'E'},wait:.2},{run(C){const T=C.tb;cut3Go2(C,[[T[0]-1.2,T[1]+.2]]);},wait:1.75},{dir:{you:'E'},wait:.3},{pose:{you:'reach'},wait:.5},{run(C){C.took=1;},sfx:'cloth',wait:.35},
  {pose:{you:null},card:'hat_in',run(C){cut3PanTo(C,cut3Tall()?{x:380,y:252,z:1.1,t:5,e:'lin'}:{x:380,y:234,z:1.1,t:5,e:'lin'});},wait:2},{say:['you','“It’s warm.”','neutral']},
  {card:'hat_hill',run(C){cut3PanTo(C,cut3Tall()?{x:430,y:232,z:1.12,t:5,e:'io'}:{x:420,y:216,z:1.12,t:5,e:'io'});},wait:3.6},
  {flash:'#000',ft:.2,card:'',mus:'',run(C){C.fade.v=C.fade.to=1;},wait:.4},{title:'Three<br><span style="font-size:.52em">The Lamp in the Window</span>',sfx:'bell1',wait:3.2},{title:'',wait:1.2}]};
const cut3Go2=(C,p)=>{const a=C.act.you;a.path=p.map(q=>q.slice());a.sp=1.4;a.face='E';};
v3Part('cut3');
