/* ================= close to (?v3=1; decisions 202, 203, 216): what the close-up scenes show is who is there today, and it moves.
   1. The player in every move. Her sheets have standing, walking and the tools drawn so far; for a move that has no drawing of its own yet (sitting, pushing,
      a cast, a fall) the old sheet's figure stood in: another woman, in other clothes. Now such a row is laid from her own drawings, pixel for pixel: sitting
      is her standing frame let down over her own lower legs, with the thigh turned level from the side; a push is the arm she reaches out with. It is done once,
      in the sheet itself, whenever the look is put on, so scenes, the water's reflection and play all have it. A row that gets its own drawing takes over by itself.
   2. The close-ups drawn as moving pictures: CL3 below; their sheets come from tools/art2x/reset/closeup.py (spr/v3/cut/).
   tools/v3/test_figures.js fails when a scene draws a dog who isn't Max or a player who isn't the one made. ================= */
const CL3={laid:0};
if(V3.on&&typeof wdInstall==='function'&&typeof shCov==='function'){
  const W=48,H=64,BASE=60;
  // her standing frame let down. Facing us or away: five rows of the thigh go. From the side: the hips come down, the thigh lies level, the shin stands at its end
  const sit=(g,c,X,Y,x,y,side)=>{const cp=(a,b,w,h,u,v)=>g.drawImage(c,X+a,Y+b,w,h,x+u,y+v,w,h);
    if(!side){cp(0,0,W,50,0,5);cp(0,55,W,H-55,0,55);return;}
    const s=side,leg=14,lx=17,fx=s*6;cp(lx,51,leg,H-51,lx+fx,51);                                     // the shin and the boot, out in front
    for(let i=0;i<2;i++)cp(lx,47,leg,5,lx+(i?0:fx),49);cp(lx,47,leg,1,lx+(s>0?3:-3),49);              // the thigh, level, from the knee back to the hip
    cp(0,0,W,47,0,4);};
  // and lying, her eyes shut: the same frame on its side, measured, so the whole of her is inside her own cell and on the ground
  const lie=(g,c,X,Y,x,y)=>{const d=c.getContext('2d').getImageData(X,Y,W,H).data;let a=W,b=0,t=H,e=0;for(let j=0;j<H;j++)for(let i=0;i<W;i++)if(d[(j*W+i)*4+3]>8){a=Math.min(a,i);b=Math.max(b,i+1);t=Math.min(t,j);e=Math.max(e,j+1);}if(b<=a)return;
    const w=b-a,h=e-t;g.save();g.beginPath();g.rect(x,y,W,H);g.clip();g.translate(x+Math.round((W+h)/2),y+H-1-w);g.rotate(Math.PI/2);g.drawImage(c,X+a,Y+t,w,h,0,0,w,h);g.restore();};
  const fill=P=>{const c=IMG[SPR.farmer.src];if(!c||!c.getContext)return;const g=c.getContext('2d'),C=SPR.farmer.clips,has=(t,r,f)=>shCov(P,t,r,f),can=SPR.farmer_can&&IMG[SPR.farmer_can.src];if(![8,9,10,11].every(r=>has('',r,0)))return;
    const src=document.createElement('canvas');src.width=c.width;src.height=H*29;const q=src.getContext('2d');q.drawImage(c,0,0);g.imageSmoothingEnabled=false;
    for(const k of ['sit','thrust','slash','spellcast','hurt'])for(const d in C[k]||{}){const [r,n]=C[k][d];if(has('',r,0))continue;const o={N:0,W:1,S:2,E:3}[d],R=8+o,side=d==='E'?1:d==='W'?-1:0;
      for(let f=0;f<n;f++){const x=f*W,y=r*H,i=f%4*W;g.clearRect(x,y,W,H);
        if(k==='sit')sit(g,src,i,R*H,x,y,side);
        else if((k==='thrust'||k==='slash')&&can&&shCov(P,'_can',12+o,2))g.drawImage(can,Math.min(f,5)*W,(12+o)*H,W,H,x,y,W,H);
        else if(k==='hurt'&&f>0){if(f<3)sit(g,src,3*W,10*H,x,y,0);else lie(g,src,3*W,10*H,x,y);}
        else g.drawImage(src,i,R*H,W,H,x,y,W,H);}
      CL3.laid++;(P.laid||(P.laid={}))[r]=1;}};
  {const _w=wdInstall;wdInstall=function(set,tools){const r=_w.apply(this,arguments);try{if(SH.pl&&tools&&tools.includes(''))fill(SH.pl);}catch(e){console.error('close3',e);}return r;};}
  CL3.fill=()=>{if(SH.pl)fill(SH.pl);};
  try{CL3.fill();}catch(e){}
}
if(V3.on&&typeof CUT3!=='undefined'&&CUT3.scenes['ch2_13_back_door']){
CUT3_SFX.growl=()=>{for(const [d,l] of [[0,.9],[1.05,.7]]){A.tone(74,l,'sawtooth',.05,{delay:d,slide:66,filter:['lowpass',420],a:.12});A.hiss(l,.03,'bandpass',180,{delay:d,q:2,wobble:true,a:.1});}};
// the back door in the night, from your bed: Max asleep before it, two steps outside, and what he does about them. Twelve drawings (max_door), the light under the
// door with a shadow that comes and stands in it, the second hand, the quilt going up and down with your breath
const cl3Leg=(g,X)=>{const im=cut3Im('back_dark');for(let y=352;y<420;y++){const d=Math.max(0,y-356),c=X+(X-400)*d*.012,h=5+d*.05,a=Math.round(c-h),b=Math.round(c+h);if(a<300||b>530)continue;g.drawImage(im,a-300,y-350,b-a,1,a,y,b-a,1);}};
const cl3Max=T=>{if(T<1.7)return Math.floor(T/.85)%2;const K=[[1.7,2],[1.86,0],[2,2],[2.16,0],[2.5,3],[2.85,4],[3.05,5],[3.22,6],[3.4,7]];if(T<3.5){let f=0;for(const [a,n] of K)if(T>=a)f=n;return f;}if(T<5.35)return T>4.25&&T<4.38?9:7+Math.floor((T-3.4)/.62)%2;return (T*9|0)%7<5?10+(T*18|0)%2:10;};
CUT3.wides.back_shut={w:760,h:560,anchor:[400,300],rest:{x:392,y:300,z:1},tall:{x:392,y:300,z:1},vig:.35,pics:['back_shut','back_dark','back_bed','max_door'],make:()=>[{c:cut3Im('back_shut'),p:1},{p:1,draw(g,t,C,w){
  const q=w.w||(w.w={}),T=C.t-(q.t0===undefined?q.t0=C.t:q.t0);
  for(const X of [cut3KF(T,[[1.25,498],[1.6,416]]),cut3KF(T,[[4.7,498],[5.15,386]])])if(X<474)cl3Leg(g,X);
  const s=Math.floor(C.t)*.10472*1,sx=Math.sin(s),sy=-Math.cos(s);for(let i=2;i<12;i++)cut3P(g,Math.round(560+sx*i),Math.round(196+sy*i),1,1,'#8c98a8');
  const f=cl3Max(T);g.drawImage(cut3Im('max_door'),f*176,0,176,112,222,326,176,112);}},
  {p:1.12,draw(g,t){const im=cut3Im('back_bed'),b=Math.sin(t*1.5)>.2?1:0;g.drawImage(im,-70,0);if(b)g.drawImage(im,-70,-1);}}]};
CUT3.scenes['ch2_13_back_door'].beats=[{card:'back_shut',pre:['back_dawn'],sfx:[['clock',8]],run(C){C.wide.w={t0:C.t};cut3PanTo(C,cut3Tall()?{x:352,y:318,z:1,t:8,e:'lin'}:{x:380,y:316,z:1,t:8,e:'lin'});},wait:1.4},{sfx:'foot',wait:3.45},{sfx:'foot',wait:.6},{sfx:'growl',wait:2.2}];
}
if(V3.on&&typeof CUT3!=='undefined'&&CUT3.scenes['ch2_13_back_door/2']){
// the back door at first light, open. Two pictures of the same doorway: first two stick feet on the sill and a torn hem, and you look up along it, to the back of a head; then near to, and the head comes round,
// far too slowly, on its one straight stick, while the coat stays as it was (hollow_near.py draws it from its own sheet). Last of all there is light in it
const cl3Mist=(g,t,X0,X1,L,k)=>{for(const [y,l,v] of L){const x=X0-l+((t*v*3*k+y*7)%(X1-X0+l*2));for(const [dx,dy,q] of [[0,0,1],[9*k,-2,.66],[22*k,2,.5]]){const a=Math.max(X0,Math.round(x+dx)),b=Math.min(X1,Math.round(x+dx+l*q));if(b>a){g.fillStyle=dy?'#8b959a':'#9aa4a6';g.fillRect(a,y+dy,b-a,dy<0?1:2);}}}};
const cl3Fr=(g,n,i,per,w,h,x,y)=>g.drawImage(cut3Im(n),i%per*w,Math.floor(i/per)*h,w,h,x,y,w,h);
const cl3Glow=(g,x,y,r,k)=>{g.save();g.globalCompositeOperation='lighter';const G=g.createRadialGradient(x,y,6,x,y,r);G.addColorStop(0,`rgba(255,150,56,${.24*k})`);G.addColorStop(.4,`rgba(255,132,44,${.1*k})`);G.addColorStop(1,'rgba(255,120,40,0)');g.fillStyle=G;g.fillRect(x-r,y-r,r*2,r*2);g.restore();};
const cl3T=(C,w)=>{const q=w.w||(w.w={});return C.t-(q.t0===undefined?q.t0=C.t:q.t0);},cl3At=(T,K)=>{let n=K[0][1];for(const [a,v] of K)if(T>=a)n=v;return n;};
CUT3.wides.back_dawn={w:760,h:560,anchor:[381,270],rest:{x:381,y:402,z:1},tall:{x:381,y:300,z:1.25},vig:.3,pics:['back_open','hollow_coat','hollow_far'],make:()=>[{c:cut3Im('back_open'),p:1},{p:1,draw(g,t,C,w){
  const T=cl3T(C,w);cl3Mist(g,t,300,462,[[321,86,2.1],[333,120,3.4],[346,70,2.7],[359,140,4.2],[374,96,5]],1);
  for(const x of [368,394]){cut3P(g,x-8,437,16,2,'rgba(6,7,14,.62)');cut3P(g,x-6,436,12,1,'rgba(6,7,14,.4)');cut3P(g,x-5,439,11,2,'rgba(6,7,14,.5)');}   // both its feet stand on the sill
  cl3Fr(g,'hollow_far',cl3At(T,[[0,0],[3.5,1],[3.72,2],[3.94,3],[4.16,4],[4.38,5]]),6,112,134,322,103);cl3Fr(g,'hollow_coat',Math.floor(t/.42)%6,6,144,236,313,203);}}]};
// (when each of the thirty drawings of the head comes: it starts, it drags, it stops with the first eye on you, and then it does come round)
const HEAD=[];{let T=.5;for(let i=1;i<30;i++){T+=i<8?.155:i<14?.135:i===14?.62:i<23?.15:i<26?.2:i===26?.5:.16;HEAD.push([T,i]);}}
CL3.lit=HEAD[28][0]+.75;
CUT3.wides.back_near={w:760,h:560,anchor:[381,270],rest:{x:381,y:282,z:1},tall:{x:381,y:282,z:1.25},vig:.34,pics:['back_near','hollow_head','hollow_cand','hollow_collar'],make:()=>[{c:cut3Im('back_near'),p:1},{p:1,draw(g,t,C,w){
  const T=cl3T(C,w),u=T-CL3.lit;cl3Mist(g,t,227,535,[[216,170,1.6],[286,230,2.4],[352,140,2],[404,260,3.1]],2);
  const f=u<.1?-1:u<.22?0:u<.34?-1:u<.55?0:u<.72?1:u<.8?0:2-(Math.floor(t*7)%5===0?1:0);
  if(f<0)cl3Fr(g,'hollow_head',cl3At(T,[[0,0]].concat(HEAD)),10,204,256,272,126);else{cl3Fr(g,'hollow_cand',f,3,204,256,272,126);cl3Glow(g,376,232,190,(f+1)/3);}
  cl3Fr(g,'hollow_collar',Math.floor(t/.42)%6,6,288,220,238,340);}}]};
CUT3_SFX.stick=()=>{for(const [d,f,l] of [[0,118,.5],[.95,104,.7],[2.1,126,.45],[3.0,96,.9]]){A.tone(f,l,'sawtooth',.022,{delay:d,slide:f*.8,filter:['bandpass',620,7],a:.08});A.hiss(l*.7,.018,'bandpass',900,{delay:d,q:6,wobble:true,a:.06});}};
CUT3.scenes['ch2_13_back_door/2'].beats.splice(0,1,{card:'back_dawn',pre:['back_near','back_noon','acre_day'],mus:'',run(C){C.wide.w={t0:C.t};if(cut3Tall())cut3PanTo(C,{x:381,y:262,z:1.25,t:3.6});},wait:1.1},
  {run(C){if(!cut3Tall())cut3PanTo(C,{x:381,y:256,z:1,t:2.5,e:'io'});},wait:3.5},
  {card:'back_near',sfx:'stick',run(C){C.wide.w={t0:C.t};cut3PanTo(C,cut3Tall()?{x:381,y:262,z:1.25,t:8,e:'lin'}:{x:381,y:264,z:1,t:8,e:'lin'});},wait:CL3.lit+2});
}
if(V3.on){
// ---- his face from close to: behind your window (keep3.js, the glass card) and when he has you (scare2.js). It is the head of his own sheet, drawn for seven sizes
// (hollow_near.py, face): whichever is nearest to what is wanted is shown as it is, a picture's pixel stays a picture's pixel. Each has him unlit, and what his candle lights as a layer of its own
const FK=[4.4,5.4,6.6,8,9.7,11.8,14.5],im=n=>cut3Im('hollow_face'+n);
CL3.faceN=w=>{let b=0;for(let i=1;i<7;i++)if(Math.abs(FK[i]*39-w)<Math.abs(FK[b]*39-w))b=i;return b;};
CL3.faceK=FK;CL3.faceOk=n=>{const a=im(n);return a.complete&&a.naturalWidth>0;};
CL3.faceGot=()=>{for(let i=0;i<7;i++)im(i);cut3Im('hollow_grip');};
// o: n size, pose 0..2, lit 0..1 (his candle), dark 0..1 (how little else there is to see him by), flame: the candle itself, seen through the cuts, 0..1, blue at its end. cx, cy: the middle of his head
// what burns, by itself: the bright pixels of the lit row, once for each size
const GLW={},glow=(n,a)=>{if(GLW[n])return GLW[n];const h=Math.floor(50*FK[n]),c=document.createElement('canvas');c.width=a.naturalWidth;c.height=h;const g=c.getContext('2d');g.drawImage(a,0,-h);const d=g.getImageData(0,0,c.width,h),v=d.data;for(let i=0;i<v.length;i+=4)if(v[i]<205||v[i+1]<104)v[i+3]=0;g.putImageData(d,0,0);return GLW[n]=c;};
CL3.face=(g,cx,cy,o)=>{const a=im(o.n);if(!CL3.faceOk(o.n))return false;const k=FK[o.n],w=Math.floor(45*k),h=Math.floor(50*k),per=Math.round(a.naturalWidth/w),p=per>1?o.pose|0:0,x=Math.round(cx-21.5*k),y=Math.round(cy-24.5*k);
  const c=cut3Buf('face',w,h),q=c.g;q.globalCompositeOperation='source-over';q.globalAlpha=1;q.clearRect(0,0,w,h);if(!o.only){q.drawImage(a,p*w,0,w,h,0,0,w,h);if(o.lit>0){q.globalAlpha=Math.min(1,o.lit);q.drawImage(a,p*w,h,w,h,0,0,w,h);q.globalAlpha=1;}
    if(o.dark>0){q.globalCompositeOperation='source-atop';q.fillStyle=`rgba(7,6,14,${Math.min(.94,o.dark)})`;q.fillRect(0,0,w,h);q.globalCompositeOperation='source-over';}}
  const gl=glow(o.n,a);if(o.lit>0&&(o.dark>0||o.only)){q.globalAlpha=Math.min(1,o.lit);q.drawImage(gl,p*w,0,w,h,0,0,w,h);q.globalAlpha=1;}   // the skin takes the dark of the glass with its light and all; only what burns in him doesn't
  g.drawImage(c,0,0,w,h,x,y,w,h);
  if(o.flame>0){const d=cut3Buf('flame',w,h),f=d.g,F=o.flame,bx=Math.round(22*k),by=Math.round(38.6*k),H=Math.round((2+15*F)*k),sw=Math.sin(o.t*3.3)*(1.4-Math.min(1,F))*.5*k,B=F<.16;f.globalCompositeOperation='source-over';f.clearRect(0,0,w,h);f.fillStyle='#d8caa0';f.fillRect(Math.round(bx-.7*k),by,Math.round(1.4*k),Math.round(3*k));
    for(const [r,u,col] of [[1.5,1,B?'#2a4a9a':'#ffb83e'],[1,.74,B?'#5a86e0':'#ffe48a'],[.5,.42,B?'#c0d8ff':'#fffbe8']])for(let j=0;j<H*u;j++){const v=j/(H*u),hw=r*k*Math.sin(Math.min(1,v*2.2+.25)*1.57)*Math.sqrt(1-v),X=bx+sw*v*v;f.fillStyle=col;f.fillRect(Math.round(X-hw),by-j,Math.max(1,Math.round(hw*2)),1);}
    f.globalCompositeOperation='destination-in';f.drawImage(gl,p*w,0,w,h,0,0,w,h);f.globalCompositeOperation='source-over';g.drawImage(d,0,0,w,h,x,y,w,h);}
  return true;};
// when he has you. The white blink, and he is there: unlit, then the candle; nearer with every blink of it, his head going over; and his two hands come in from the sides
const grip=(g,W,H,u,s)=>{const a=cut3Im('hollow_grip');if(!a.complete||!a.naturalWidth)return;const w=a.naturalWidth,h=Math.round(a.naturalHeight/3),f=u<.45?0:u<.8?1:2,x=Math.round(w*(1-Math.min(1,u*1.5))*.9+Math.max(0,w-W*.44));g.save();if(s<0){g.translate(W,0);g.scale(-1,1);}g.drawImage(a,0,f*h,w,h,W-w+x,Math.round(H*(s<0?.56:.5)),w,h);g.restore();};
const scare=(k,eyes)=>{const c=$('scare'),z=innerWidth>700?3:2,W=Math.max(130,Math.min(640,Math.round(innerWidth/z))),H=Math.max(110,Math.min(640,Math.round(innerHeight/z)));if(c.width!==W||c.height!==H){c.width=W;c.height=H;}const g=c.getContext('2d');g.imageSmoothingEnabled=false;c.style.imageRendering='pixelated';
  if(!eyes&&k<.07){g.fillStyle='#fff8f0';g.fillRect(0,0,W,H);return;}
  const t=performance.now()/1000,S0=Math.min(W*.92,H*.98),step=eyes?[0,.3,.5,.68,.84]:[0,.24,.4,.55,.72],mul=[.5,.66,.86,1.12,1.5];let i=0;for(let j=1;j<5;j++)if(k>=step[j])i=j;const n=CL3.faceN(S0*mul[i]),blink=k-step[i]<.045,fl=.8+.2*Math.sin(t*41),sh=i>1?i-1:0,jx=Math.round(Math.sin(t*57)*sh),jy=Math.round(Math.cos(t*49)*sh);
  g.fillStyle='#07060c';g.fillRect(0,0,W,H);const cx=W/2+jx,cy=H*(.5-.05*i/4)+jy;
  if(!blink){const R=S0*mul[i]*.8,G=g.createRadialGradient(cx,cy,R*.2,cx,cy,R);G.addColorStop(0,`rgba(150,62,18,${(.42*fl).toFixed(3)})`);G.addColorStop(1,'rgba(40,12,8,0)');g.fillStyle=G;g.fillRect(0,0,W,H);}
  CL3.face(g,cx,cy,{n,pose:Math.min(2,i),lit:blink?.12:eyes&&i<3?.9*fl:fl+.1,dark:blink?.72:.1,only:eyes&&i<3,t});if(!eyes&&k>.34){const u=Math.min(1,(k-.34)/.5);grip(g,W,H,u,1);grip(g,W,H,u,-1);}
  // torn lines, now and then, and the edges dark
  SC.seed=(SC.seed+1)%9973;for(let j=0;j<4;j++){const y=Math.floor(hash(j,SC.seed)*H),d=Math.round((hash(j+9,SC.seed)-.5)*22);if(hash(j+5,SC.seed)>.45)g.drawImage(c,0,y,W,3,d,y,W,3);}
  const V=g.createRadialGradient(W/2,H/2,Math.min(W,H)*.45,W/2,H/2,Math.hypot(W,H)*.56);V.addColorStop(0,'rgba(5,3,8,0)');V.addColorStop(1,'rgba(5,3,8,.86)');g.fillStyle=V;g.fillRect(0,0,W,H);};
// (till the big drawings have come: the head of its own sheet as it is, larger. The old torn face is never shown again)
const small=k=>{const c=$('scare'),pc=n=>typeof crt3Src==='function'?IMG[crt3Src(n)]:null,a=pc('hollow'),l=pc('hollow_lit'),W=96,H=72;c.width=W;c.height=H;const g=c.getContext('2d');g.imageSmoothingEnabled=false;c.style.imageRendering='pixelated';g.fillStyle=k<.07?'#fff8f0':'#07060c';g.fillRect(0,0,W,H);if(k<.07)return;const z=k<.4?1:k<.7?1.5:2,w=Math.round(56*z),h=Math.round(50*z);for(const q of [a,l])if(q&&q.width)g.drawImage(q,2*96+20,352+8,56,50,Math.round((W-w)/2),Math.round((H-h)/2),w,h);};
if(typeof drawScare==='function'&&typeof SC!=='undefined'){const old=drawScare,ok=()=>[0,1,2,3].every(CL3.faceOk);
  drawScare=function(k){if(typeof N9P!=='undefined'&&N9P.face)return old.apply(this,arguments);k=k==null?1:k;ok()?scare(k,0):small(k);};
  if(typeof drawScare2==='function')drawScare2=function(k){k=k==null?1:k;ok()?scare(k,1):small(k);};}
setTimeout(CL3.faceGot,4000);
}
if(V3.on&&typeof CUT3!=='undefined'&&CUT3.scenes.drive_in){
const cl3T=(C,w)=>{const q=w.w||(w.w={});return C.t-(q.t0===undefined?q.t0=C.t:q.t0);};
// the drive in. First you, at the wheel, as you were made: your own sheet, seen through the car's near window, near to: twice your own size, so that you fill your place in it. The wood goes by behind, the sun comes through it in bars,
// you steer a little, and look down at the seat beside you. Then the seat: the card with the black edge, that slides a little when the road bends
const cl3Bars=(g,t,v,X0,X1,Y0,Y1,f)=>{for(let i=0;i<5;i++){const w=[26,70,18,44,30][i],x0=Math.round(X1+120-((t*v+[0,.21,.43,.64,.82][i]*(X1-X0+260))%(X1-X0+260)));for(let y=Y0;y<Y1;y+=3){const a=Math.max(X0,x0+Math.round((y-Y0)*.4)),b=Math.min(X1,x0+w+Math.round((y-Y0)*.4));if(b>a)f(a,y,b-a,Math.min(3,Y1-y));}}};
// a figure's cell twice as large, its stairs smoothed the way pixels are (every new one takes the colour of a neighbour, none is mixed)
const cl3Two=(s,m)=>{const w=s.width,h=s.height,I=m.getImageData(0,0,w,h),a=new Uint32Array(I.data.buffer),c=cut3Buf('whtwo',w*2,h*2),O=c.g.createImageData(w*2,h*2),o=new Uint32Array(O.data.buffer),P=(x,y)=>x<0||y<0||x>=w||y>=h?0:(a[y*w+x]>>>24)?a[y*w+x]:0;
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){const e=P(x,y),b=P(x,y-1),d=P(x-1,y),f=P(x+1,y),v=P(x,y+1),q=b!==v&&d!==f&&[P(x-1,y-1),P(x+1,y-1),P(x-1,y+1),P(x+1,y+1),b,d,f,v].includes(e),i=y*4*w+x*2;o[i]=q&&d===b?d:e;o[i+1]=q&&b===f?f:e;o[i+w*2]=q&&d===v?d:e;o[i+w*2+1]=q&&v===f?f:e;}
  c.g.putImageData(O,0,0);return c.g.canvas;};
CUT3.wides.at_wheel={w:420,h:330,anchor:[210,150],rest:{x:206,y:146,z:2},tall:{x:204,y:150,z:2},vig:.3,pics:['drive_sky','drive_wood','drive_in','drive_out','drive_wheel'],make:()=>[{p:1,draw(g,t,C,w){
  const T=cl3T(C,w),v=168,b=Math.floor(t*9)%7===0?1:0,b2=Math.floor(t*9-.6)%7===0?1:0,wood=cut3Im('drive_wood'),W=1120;
  g.drawImage(cut3Im('drive_sky'),-Math.round(40+T*3),10);for(let x=-Math.round((T*v+300)%W);x<420;x+=W)g.drawImage(wood,x,66);
  g.fillStyle='#8c7a3a';g.fillRect(0,195,420,24);g.fillStyle='#5b5146';g.fillRect(0,214,420,116);
  const Q=.84,cx=u=>Math.round((u-185)*Q+200),cy=u=>Math.round((u-150)*Q+150),q=cut3Buf('whl',420,330),c=q.g;c.clearRect(0,0,420,330);c.drawImage(cut3Im('drive_in'),0,0);
  // she looks at the road, at the seat, at the road again; her hands never leave the wheel
  const st=Math.sin(T*1.1)+.5*Math.sin(T*2.3),s=st>.5?2:st<-.5?0:1,look=T>1.7&&T<2.75,X=190,Y=209+b2,wheel=k=>k.drawImage(cut3Im('drive_wheel'),s*36,0,36,56,X+14,Y-b2-64,36,56);wheel(c);
  const cell=cut3Buf('whm',48,64),m=cell.g;m.clearRect(0,0,48,64);drawSpr('farmer',24,60,'thrust','E',s===2?4:2,{ctx:m});
  // down to the seat beside you: the head goes forward and down with the neck it stands on
  if(look){const d=T>1.82&&T<2.62,h=cut3Buf('whhd',48,64),n=h.g;n.clearRect(0,0,48,64);n.drawImage(cell,0,0,48,37,0,0,48,37);m.clearRect(0,0,48,36);m.drawImage(h,0,0,48,37,d?1:0,1,48,37);}
  // the light of the wood on all that is inside
  const you=cl3Two(cell,m);c.drawImage(you,X-48,Y-120);c.globalCompositeOperation='source-atop';c.fillStyle='rgba(20,14,30,.34)';c.fillRect(0,0,420,330);c.globalCompositeOperation='source-over';
  const l=cut3Buf('whx',420,330),k=l.g;k.clearRect(0,0,420,330);k.drawImage(cut3Im('drive_in'),0,0);wheel(k);k.drawImage(you,X-48,Y-120);k.globalCompositeOperation='source-atop';k.fillStyle='rgba(255,214,140,.16)';k.fillRect(0,0,420,330);k.globalCompositeOperation='source-over';
  g.drawImage(c.canvas,0,0,420,330,0,b,420,330);cl3Bars(g,t,v,cx(100),cx(312),cy(106),cy(190),(x,y,w_,h_)=>g.drawImage(k.canvas,x,y,w_,h_,x,y+b,w_,h_));
  g.drawImage(cut3Im('drive_out'),0,b);
  // the glass, and the wood that goes by in the paint
  g.save();g.beginPath();g.moveTo(cx(104),cy(186)+b);g.lineTo(cx(112),cy(110)+b);g.lineTo(cx(236),cy(110)+b);g.lineTo(cx(306),cy(186)+b);g.closePath();g.clip();g.fillStyle='rgba(196,228,218,.13)';for(const [o,w_] of [[0,16],[24,6]])for(let y=cy(110),e=cy(186);y<e;y+=2)g.fillRect(cx(104)+62+o+Math.round((e-y)*.55),y+b,w_,2);g.restore();
  {const d=cut3Buf('whd',420,330),e=d.g;e.clearRect(0,0,420,330);e.drawImage(cut3Im('drive_out'),0,0);e.globalCompositeOperation='source-atop';e.fillStyle='rgba(60,8,26,.17)';e.fillRect(0,0,420,330);e.globalCompositeOperation='source-over';cl3Bars(g,t,v,0,420,98,330,(x,y,w_,h_)=>g.drawImage(d,x,y,w_,h_,x,y+b,w_,h_));}
  for(let x=-Math.round((T*v*1.9)%640);x<420;x+=640){cut3P(g,x+600,60,11,270,'#1a1014');cut3P(g,x+601,60,2,270,'#6a4430');cut3P(g,x+603,60,4,270,'#3a2420');}}}]};
// the seat. The card lies on it; the road bends, and it slides a hand's breadth on the leather and back
CUT3.wides.seat_card={w:760,h:560,anchor:[380,280],rest:{x:380,y:286,z:1},vig:.35,pics:['seat_bare','seat_bare_lit','seat_top','seat_top_lit'],make:()=>[{p:1,draw(g,t,C,w){
  const T=cl3T(C,w),dx=Math.round(cut3KF(T,[[0,0],[.9,0],[1.7,-15],[2.5,-15],[3.5,3],[5,3]])),dy=Math.round(Math.abs(dx)*.12)+(T>1&&T<1.7||T>2.5&&T<3.5?Math.floor(t*14)%2:0);
  const put=(G,l)=>{G.drawImage(cut3Im('seat_bare'+l),0,0);G.drawImage(cut3Im('seat_top'+l),262+dx,197+dy);};put(g,'');const L=cut3Buf('seatl',760,560);put(L.g,'_lit');
  for(let i=0;i<4;i++){const wd=[96,190,64,130][i],x0=Math.round(-330+((t*.42+[0,.24,.55,.76][i])%1)*1420);for(let y=0;y<560;y+=3){const a=Math.max(0,x0+186-y/3|0),b=Math.min(760,x0+186+wd-y/3|0);if(b>a)g.drawImage(L,a,y,b-a,3,a,y,b-a,3);}}}}]};
{const B=CUT3.scenes.drive_in.beats,i=B.findIndex(b=>b.card==='seat_card');if(i>=0){const b=B[i];B.splice(i,1,{card:'at_wheel',pre:['seat_card'],sfx:b.sfx,run(C){C.wide.w={t0:C.t};},wait:3.3},{card:'seat_card',run(C){C.wide.w={t0:C.t};},wait:b.wait});}}
}
if(V3.on&&typeof CUT3!=='undefined'&&CUT3.wides.acre_dusk){
const cl3T=(C,w)=>{const q=w.w||(w.w={});return C.t-(q.t0===undefined?q.t0=C.t:q.t0);};
// ---- the others: in every one of them something lives. cl3Add puts a layer on a picture that is there already (front: what comes before it, else after all)
const cl3Add=(n,...Ls)=>{const W=CUT3.wides[n];if(!W)return;const m=W.make;W.make=function*(){const r=m.call(W),L=Array.isArray(r)?r:yield* r;for(const q of Ls)typeof q==='function'?q(L):L.push(q);return L;};};
// wind: a gust goes over the wood from the left, and where it is the crowns lean a px. Only the leaning strips are drawn again, over the picture itself
const cl3Gust=(im,p,y0,y1,o)=>({p,draw(g,t){const c=typeof im==='function'?im():im,W=c.width;if(!W)return;for(let x=2;x<W-6;x+=5){const u=((t*(o.v||64)+cut3Hn(x,2)*26-x)%(o.w||330)+(o.w||330))%(o.w||330);if(u>(o.l||70))continue;const d=u>(o.l||70)*.3&&u<(o.l||70)*.75&&o.k?o.k:1;g.drawImage(c,x-d,y0,5,y1-y0,x,y0,5,y1-y0);}}});
// the clouds of the hill's sky taken off it, so that they can go: the painting's own five cloud colours; what was behind them is the same row's nearest sky

const cl3Sky=(hr)=>{const im=cut3Im('acre_sky'),w=im.naturalWidth,h=im.naturalHeight;if(!w)return null;const K=CUT3_ACRE.key,T=CUT3_ACRE[hr],n6=(s,i)=>parseInt(s.slice(i*6,i*6+6),16),CL=new Set([10,11,12,13,14].map(i=>n6(K,i))),M=new Map();for(let i=0;i*6<K.length;i++)M.set(n6(K,i),n6(T,i));
  const mk=()=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c;},a=mk(),b=mk(),A=a.getContext('2d'),B=b.getContext('2d');A.drawImage(im,0,0);const D=A.getImageData(0,0,w,h),d=new Uint32Array(D.data.buffer),E=B.createImageData(w,h),e=new Uint32Array(E.data.buffer);
  const rgb=v=>(v&255)<<16|(v>>8&255)<<8|(v>>16&255),abgr=v=>(0xff000000|(v&255)<<16|(v>>8&255)<<8|(v>>16&255))>>>0;let any=0;
  for(let y=0;y<h;y++){const o=y*w,row=[];for(let x=0;x<w;x++){const v=d[o+x];if(!(v>>>24)){row.push(0);continue;}const c=rgb(v);if(CL.has(c)){e[o+x]=abgr(M.get(c)??c);row.push(2);any++;}else{row.push(1);d[o+x]=abgr(M.get(c)??c);}}
    let last=-1;for(let x=0;x<w;x++){if(row[x]!==2){if(row[x])last=x;continue;}let n=x;while(n<w&&row[n]===2)n++;const R=n<w&&row[n]?d[o+n]:0,Lf=last>=0?d[o+last]:0,len=n-x;if(!R&&!Lf){const up=y?d[o-w+x]:0;for(let i=x;i<n;i++)d[o+i]=up||e[o+i];}else for(let i=x;i<n;i++){const u=(i-x+.5)/len;d[o+i]=!Lf?R:!R?Lf:(u+(cut3Hn(i>>2,y)-.5)*.16<.5?Lf:R);}last=n-1;x=n-1;}}
  A.putImageData(D,0,0);B.putImageData(E,0,0);if(hr==='night'){const s=cut3Hour('acre_stars',hr);A.drawImage(s,0,0);}return {sky:a,cloud:b,any};};
// leaves off the wood, across the hill, with the same wind
const cl3Leaves=(n,cols,Y0,Y1)=>({p:1.1,draw(g,t){for(let i=0;i<n;i++){const v=34+cut3Hn(i,1)*40,T=900/v,u=((t/T+cut3Hn(i,2))%1),x=Math.round(-60+u*900),y=Math.round(Y0+(Y1-Y0)*cut3Hn(i,3)+Math.sin(t*(1.2+cut3Hn(i,4))+i)*9+u*26),f=Math.floor(t*6+i)%4;cut3P(g,x,y,f===1?1:3,f===1?3:f===3?1:2,cols[i%cols.length]);}}});
const CL3_LF={dusk:['#8a3c26','#b8622a','#5a2428','#d08a3c'],day:['#b0481e','#d87a28','#8a2e1a','#e8b048'],dawn:['#76544c','#a87a5c','#4e3a42'],night:['#1c2438','#2c3852','#141a2c']};
const cl3Acre=(n,hr)=>cl3Add(n,L=>{const k=cl3Sky(hr),i=L.findIndex(q=>q.p===.25);if(k&&k.any&&i>=0){L[i]={c:k.sky,p:.25};const v={dusk:5,day:7,dawn:4,night:6}[hr];L.splice(i+1,0,{p:.25,draw(g,t){const x=Math.round(t*v)%760;g.drawImage(k.cloud,x,0);g.drawImage(k.cloud,x-760,0);}});}
  const f=L.findIndex(q=>q.p===.6&&q.c);if(f>=0)L.splice(f+1,0,cl3Gust(L[f].c,.6,268,402,{v:90,w:420,l:120}));},hr==='night'?{p:1,draw(){}}:cl3Leaves(hr==='dusk'?9:7,CL3_LF[hr],230,400));
for(const k of ['dusk','night','day','dawn'])cl3Acre('acre_'+k,k);cl3Acre('bounds','dusk');

// ---- a figure, near to, three times its size, out of its own sheet: each px becomes nine, and where an edge runs slantwise it is rounded (no colour is mixed), so the hair, the clothes, the face
// are the ones that walk about the valley, to the pixel
const CL3_BIG=new Map();
function cl3Big(n,clip,dir,f,mul,rim){const key=[n,clip,dir,f,mul,rim].join();if(CL3_BIG.has(key))return CL3_BIG.get(key);const s=cut3Tint(n,clip,dir,f,mul,rim);if(!s)return null;const w=s.width,h=s.height,I=s.getContext('2d').getImageData(0,0,w,h),a=new Uint32Array(I.data.buffer),c=cut3Mk(w*3,h*3),O=c.g.createImageData(w*3,h*3),o=new Uint32Array(O.data.buffer),P=(x,y)=>x<0||y<0||x>=w||y>=h?0:(a[y*w+x]>>>24)?a[y*w+x]:0;
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){const A=P(x-1,y-1),B=P(x,y-1),C_=P(x+1,y-1),D=P(x-1,y),E=P(x,y),F=P(x+1,y),G=P(x-1,y+1),H=P(x,y+1),I_=P(x+1,y+1);let q=[E,E,E,E,E,E,E,E,E];
    if(B!==H&&D!==F)q=[D===B?D:E,(D===B&&E!==C_)||(B===F&&E!==A)?B:E,B===F?F:E,(D===B&&E!==G)||(D===H&&E!==A)?D:E,E,(B===F&&E!==I_)||(H===F&&E!==C_)?F:E,D===H?D:E,(D===H&&E!==I_)||(H===F&&E!==G)?H:E,H===F?F:E];
    for(let j=0;j<3;j++)for(let i=0;i<3;i++)o[(y*3+j)*w*3+x*3+i]=q[j*3+i];}
  c.g.putImageData(O,0,0);c.ax=s.ax*3;c.ay=s.ay*3;CL3_BIG.set(key,c);return c;}
CL3.big=cl3Big;CL3.bigFree=()=>CL3_BIG.clear();
// Agnes in the room she airs: her back to us, by the window; then she looks round at the bed
cl3Add('ag_room',L=>{L.length=Math.min(L.length,2);L.push({p:1,draw(g,t,C,w){const T=cl3T(C,w),q=cut3Person('agnes')||{use:'agnes'},d=T>1.15?'W':'N',c=cl3Big(q.use,'idle',d,Math.floor(t*1.6)%3,'#fff6e6',null),X=478,Y=400;if(!c)return;
  for(let j=-6;j<=6;j++){const h=Math.round(37*Math.sqrt(1-j*j/42));cut3P(g,X-h+2,Y-2+j,h*2,1,'rgba(50,24,16,.5)');}cut3Put(g,c,X,Y);}},
  {p:1,draw(g,t){for(let i=0;i<22;i++){const u=(t*.045+cut3Hn(i,3))%1,a=Math.sin(u*3.14);if(a>.2)cut3P(g,Math.round(420+cut3Hn(i,1)*150-u*40+Math.sin(t*.6+i)*6),Math.round(150+u*250),1,1,a>.7?'rgba(255,250,224,.75)':'rgba(255,250,224,.4)');}}});});   // the dust in the day that comes in

// ---- a hall at night: what stands behind the shut door goes past the light under it, and comes back, and stops
cl3Add('ag_hall',{p:1,draw(g,t,C,w){const T=cl3T(C,w),x=cut3KF(T,[[0,-60],[.55,-60],[1.35,-9],[2.2,-9],[3,60],[9,60]]),im=cut3Im('ag_hall');for(const s of [-5,5]){const a=Math.round(379+x+s)-3;if(a<338||a>418)continue;cut3P(g,a,318,6,3,'#1a1018');g.fillStyle='rgba(16,8,18,.5)';for(let j=0;j<74;j+=2){const k=1+j/74*.8,X=379+(a-376)*k;g.fillRect(Math.round(X-3*k),321+j,Math.round(7*k),2);}}}});
// the forge: the calendar's leaf stirs in the draught the bellows make, and the fire goes up and down on the boards
cl3Add('forge_day',{p:1,draw(g,t,C,w){const im=cut3Im('forge_day');if(!im.naturalWidth)return;for(let y=186;y<560;y+=4){const k=(y-186)/374,s=Math.round(Math.sin(t*2.1-k*3.2)*k*2.6+Math.sin(t*3.7-k*5)*k);if(s){g.drawImage(im,258,y,240,4,258+s,y,240,4);if(s>0)g.drawImage(im,250-s,y,8,4,250,y,8+s,4);}}
  const f=.5+.5*Math.sin(t*3.1)*Math.sin(t*1.7+1);g.fillStyle=`rgba(255,132,40,${(.03+.12*f).toFixed(3)})`;g.fillRect(0,0,760,560);for(let i=0;i<9;i++){const u=(t*(.3+cut3Hn(i,1)*.25)+cut3Hn(i,2))%1;cut3P(g,Math.round(560+cut3Hn(i,3)*120-u*50+Math.sin(t*3+i)*4),Math.round(430-u*330),u<.6?2:1,u<.6?2:1,u<.35?'#ffd070':u<.7?'#f08a30':'#8a3018');}}});
// supper: the smoke of the two houses, and crows going home over them
cl3Add('supper_sky',{p:.6,draw(g,t){for(const [x,y] of [[130,694],[322,712],[536,690]]){cut3P(g,x-4,y-4,9,16,'#2e1a18');cut3P(g,x-3,y-3,3,14,'#8a5428');cut3P(g,x,y-3,4,14,'#643a22');cut3P(g,x-5,y-5,11,2,'#44261c');}for(const [x,y] of [[130,688],[322,706],[536,684]])for(let i=0;i<34;i++){const u=(t*.11+i/34)%1,r=2+u*7;cut3P(g,Math.round(x+Math.sin(u*4+x+t*.3)*5*u+u*u*40),Math.round(y-u*170),Math.round(r),Math.round(r*.7)+1,`rgba(92,70,76,${(.5*(1-u)).toFixed(2)})`);}}},
  {p:.8,draw(g,t,C,w){const T=cl3T(C,w);for(let i=0;i<7;i++){const x=-40-i*26-cut3Hn(i,1)*22+T*96,y=520+i%3*13+cut3Hn(i,2)*22-T*5+Math.sin(T*2+i)*3;if(x>-20&&x<800)cut3Crow(g,Math.round(x),Math.round(y),crwFlap(t,i*.7),1);}}});
// the shut doors of the farmhouse: the day in the boards comes and goes as clouds pass
for(const n of ['front_shut','back_morn'])cl3Add(n,{p:1,draw(g,t){const a=.5+.5*Math.sin(t*1.3);g.fillStyle=`rgba(18,10,20,${(.26*a).toFixed(3)})`;g.fillRect(0,0,760,560);g.save();g.globalCompositeOperation='lighter';g.fillStyle=`rgba(255,206,130,${(.2*(1-a)).toFixed(3)})`;for(let j=0;j<120;j+=3)g.fillRect(Math.round(286-j*.8),412+j,Math.round(190+j*1.6),3);g.restore();}});
// the hat on the table: a cloud goes off the sun, the straws on the boards stir, and one goes
cl3Add('hat_table',{p:1,draw(g,t,C,w){const T=cl3T(C,w),a=cut3KF(T,[[0,.3],[1.2,.3],[2.6,0],[9,0]]);if(a>.01){g.fillStyle=`rgba(20,12,24,${a.toFixed(3)})`;g.fillRect(0,0,760,560);}
  const x=Math.round(286+cut3KF(T,[[0,0],[1.4,0],[3.6,120],[6,260]])),y=Math.round(452+Math.sin(T*3)*1.5),r=T>1.4?Math.floor(T*7)%4:0;for(let i=-11;i<=11;i++){const u=i*[1,.8,1,.9][r],v=i*[.12,.5,-.16,-.5][r];cut3P(g,Math.round(x+u),Math.round(y+v*.6),1,2,i<-4?'#9c7432':i<5?'#e8c674':'#fbe6a4');}
  for(let i=0;i<20;i++){const u=(t*.04+cut3Hn(i,3))%1,b=Math.sin(u*3.14);if(b>.2)cut3P(g,Math.round(430+cut3Hn(i,1)*240-u*90+Math.sin(t*.5+i)*6),Math.round(120+u*230),1,1,b>.7?'rgba(255,240,200,.7)':'rgba(255,240,200,.35)');}}});
// and inside it: the light slides round the straw as you turn it in your hands, and a moth walks out of the band
cl3Add('hat_in',{p:1,draw(g,t,C,w){const T=cl3T(C,w);g.save();g.beginPath();g.ellipse(380,300,312,236,0,0,7);g.clip();g.globalCompositeOperation='lighter';for(let i=0;i<5;i++){g.fillStyle=`rgba(255,214,130,${.045})`;const x=Math.round(90+T*58-i*9);for(let y=60;y<540;y+=3)g.fillRect(x+Math.round((540-y)*.35),y,70+i*18,3);}g.restore();
  if(T>1){const u=Math.min(1,(T-1)/1.6),e=T>2.9?T-2.9:0,a=-.5+u*.42,x=380+Math.cos(a)*(178+u*18)+e*120+Math.sin(e*19)*7,y=300+Math.sin(a)*(132+u*12)-e*150+Math.cos(e*23)*5,fl=e?Math.floor(t*22)%2:(Math.floor(T*2.2)%5===0?1:0),X=Math.round(x),Y=Math.round(y);if(Y>20){cut3P(g,X,Y-3,2,8,'#3a2a20');cut3P(g,X,Y-4,2,2,'#6a5440');for(const s of [-1,1])for(let j=0;j<7;j++){const q=fl?3:8-j*.7;cut3P(g,s>0?X+2:X-Math.round(q),Y-2+j,Math.round(q),1,j<1||j>5?'#8a745a':j===3?'#a08a6c':'#cdb995');}}}}});
// the pond: a leaf comes down on it, and rings go out through both your faces
cl3Add('pond_water',{p:1,draw(g,t,C,w){const T=cl3T(C,w),X=226,Y=176;if(T<.9){const u=T/.9;cut3P(g,Math.round(X-26+u*26+Math.sin(u*9)*5),Math.round(Y-90+u*90),Math.floor(T*9)%2?4:2,2,'#c8642c');return;}const e=T-.9;for(let k=0;k<4;k++){const r=(e-k*.34)*30;if(r<=0||r>120)continue;const a=.6*(1-r/120);for(let i=0;i<64;i++){const q=i/64*6.283,x=X+Math.cos(q)*r,y=Y+Math.sin(q)*r*.42;cut3P(g,Math.round(x),Math.round(y),3,1,Math.sin(q)<0?`rgba(255,214,150,${a.toFixed(2)})`:`rgba(40,36,60,${a.toFixed(2)})`);}}
  const y=Y+Math.round(Math.sin(t*2));cut3P(g,X-3,y-1,6,2,'#c8642c');cut3P(g,X-1,y-2,4,1,'#e89a48');cut3P(g,X+3,y,2,1,'#6a2c1c');}});
}
v3Part('close3');
