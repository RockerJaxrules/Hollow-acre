/* ================= the arrow (OWNER_QUEUE 207): which way the next step of the story is.
   Near the place the marker of story3.js stands over it, and there is no arrow. Farther off a small arrow goes ahead of you and points along the way there, round
   the water, the fences and the houses (routeTo), not through them. Indoors it points to the door when that is out of view. It keeps off the edges, where the
   buttons and lists are. Settings, "Guide arrow", switches it off; so do "story prompts" and the key that hides the marks. ================= */
const AR3={on:V3.on,way:null,to:null,a:null,t:0,n:0,ms:0};
if(AR3.on){
  // sixteen drawings, one for every sixteenth of a turn, each with the light from the upper left
  const W=27,pic=[];
  function make(dx,dy){const c=document.createElement('canvas');c.width=c.height=W;const g=c.getContext('2d'),m=13,nx=-dy,ny=dx,on=new Set();
    // a head and a shaft: no corner but the tip looks like a tip, whichever way it is turned
    for(let y=0;y<W;y++)for(let x=0;x<W;x++){const X=x-m,Y=y-m,f=X*dx+Y*dy,s=Math.abs(X*nx+Y*ny);if((f>=-1.2&&f<=11&&s<=(11-f)*.72+.2&&s<=8.4)||(f>=-10.4&&f<0&&s<=2.7))on.add(y*W+x);}
    const has=(x,y)=>x>=0&&y>=0&&x<W&&y<W&&on.has(y*W+x);
    for(let y=0;y<W;y++)for(let x=0;x<W;x++){if(!has(x,y)){if(has(x-1,y)||has(x+1,y)||has(x,y-1)||has(x,y+1)){g.fillStyle='#1a0e06';g.fillRect(x,y,1,1);}continue;}
      // light from the upper left, like everything else: bright on that side, darker on the other
      const lit=!has(x-1,y)||!has(x,y-1),dark=!has(x+1,y)||!has(x,y+1);g.fillStyle=lit&&!dark?'#ffe9a8':dark&&!lit?'#c8702c':'#f0a040';g.fillRect(x,y,1,1);}
    return c;}
  for(let q=0;q<16;q++){const a=q*Math.PI/8;pic.push(make(Math.cos(a),Math.sin(a)));}
  const mine=()=>S.mode==='play'&&!S.paused&&st3Has()&&!ST3.busy&&SET7.v3prompts!==false&&SET7.arrow!==false&&!(typeof CUT3!=='undefined'&&CUT3.cur);
  // the way there: asked for once, and again when the place changes or you have left it by more than six steps
  function near(w){let b=1e9,k=0,bt=0;for(let i=0;i<w.length-1;i++){const [x0,z0]=w[i],[x1,z1]=w[i+1],dx=x1-x0,dz=z1-z0,L=dx*dx+dz*dz||1,t=clamp(((P.x-x0)*dx+(P.z-z0)*dz)/L,0,1),d=Math.hypot(P.x-x0-dx*t,P.z-z0-dz*t);if(d<b-.01){b=d;k=i;bt=t;}}return [b,k,bt];}
  function ahead(g){if(S.room||P.x>=250||g.x>=250)return g;const now=performance.now();let w=AR3.way;
    if(!w||!AR3.to||Math.hypot(AR3.to.x-g.x,AR3.to.z-g.z)>2.5||(near(w)[0]>6&&now-AR3.t>1500)){AR3.t=now;AR3.n++;AR3.to={x:g.x,z:g.z};try{const r=routeTo(P.x,P.z,g.x,g.z);w=[[P.x,P.z]].concat(r&&r.length?r:[[g.x,g.z]]);}catch(e){w=[[P.x,P.z],[g.x,g.z]];}AR3.way=w;AR3.ms=performance.now()-now;}
    // ten steps on along it
    let [,k,t]=near(w),x=w[k][0]+(w[k+1][0]-w[k][0])*t,z=w[k][1]+(w[k+1][1]-w[k][1])*t,left=10;
    for(k++;k<w.length;k++){const d=Math.hypot(w[k][0]-x,w[k][1]-z);if(d>=left)return {x:x+(w[k][0]-x)*left/d,z:z+(w[k][1]-z)*left/d};left-=d;x=w[k][0];z=w[k][1];}return g;}
  // where it is on the screen: round the player, two fifths of the way out, so that no button, list or line of text lies over it
  AR3.place=()=>{if(!mine())return null;const g=ST3.goal()[2];if(!g||!isFinite(g.x)||!isFinite(g.z))return null;const X=sx(g.x),Y=sz(g.z);if(X>14&&X<VW-14&&Y>40&&Y<VH-14)return null;
    const p=ahead(g),dx=(sx(p.x)-sx(P.x)),dy=(sz(p.z)-sz(P.z));if(Math.hypot(dx,dy)<4)return null;const a=Math.atan2(dy,dx);return {a,g};};
  const _ld=lifeDrawables;lifeDrawables=function(D,t){_ld.apply(this,arguments);const q=AR3.place();if(!q){AR3.a=null;return;}
    // it turns round to a new way, it doesn't jump
    if(AR3.a===null)AR3.a=q.a;else{const d=Math.atan2(Math.sin(q.a-AR3.a),Math.cos(q.a-AR3.a));AR3.a+=d*.14;}
    const R=Math.min(VW,VH*1.5)*.24,c=Math.round(AR3.a/(Math.PI/8)),i=((c%16)+16)%16,a=AR3.a,w=Math.sin(t*4)*1.6,x=Math.round(sx(P.x)+Math.cos(a)*(R+w)),y=Math.round(sz(P.z)-18+Math.sin(a)*(R*.72+w));AR3.at=[x,y,i];
    D.push({z:1e6,mind:1,draw(){nightUI(()=>ctx2.drawImage(pic[i],x-13,y-13));}});};
  v3Part('arrow3');
}
