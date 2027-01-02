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
v3Part('close3');
