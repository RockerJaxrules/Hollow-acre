/* ================= the world answers (?v3=1; decisions 210, 212, 223, 224).
   1  the ladders (224): the way down in the mine is a hole with a ladder in it, you go down it and come down the next one out of the roof; a ladder that leads down leads up again.
      The pictures: tools/art2x/reset/ladders_f.py
   2  what one brushes against (210): corn, barley, tall grass, reeds, bushes, the player's own crops and the washing bend away from whoever passes (the player, the town, Max, the creature, deer)
      and spring back, a little too far at first. A bent plant is its own picture with whole rows moved (al3Bent: made once for each step of a pixel, then kept), so a moving one costs what a still one does.
        alive3Stir(x,z,r,{amp,dir,quiet})     everything within r is struck, as if something had moved there. amp 1: as by a person walking; dir -1 or 1: all one way. Gives back how many
        alive3Ghost([[x,z],...],paces,{amp})  something nobody sees goes that way, paces a second; gives back {done}, or stop it with .stop=1
      Birds on the ground fly from anybody, leaves whirl up behind a foot, puddles and water ring.
   3  Max (223): face him and use him: you step beside him, go down on a knee and stroke him, he wags, leans in, now and then he barks. As long as you like; a step ends it at once.
      Left alone beside you for a while he comes and leans against your legs.
      The player's poses for Max and for the ladder: tools/art2x/reset/alive_poses.py, written by alive_sheets.py into spr/sh/alive/ (laid out like spr/sh/hands/, hands3.js).
   ================= */
const AL3={climb:null,hole:null,lad:null,shaft:null,up:null,box:null,at:[6.45,.5]};
const al3Obj=(spr,x,z,o)=>obj('v3_'+spr,x,z,Object.assign({kind:'prop',noCol:true},o||{}));

// ---------------------------------------------------------------- 1. the mine's ladders
// The hole lies where the rock was: MINE.ladder is its far edge, where the ladder stands. Below this, px: how far it is from there to the near edge, whose stones hide your legs
const AL3_NEAR=19,AL3_DEEP=74,AL3_HIGH=86,AL3_TOP=105;
if(V3.on){art3('mine_hole',[54,40,27,10]);art3('mine_hole_lip',[54,40,27,10]);art3('mine_ladder',[26,62,13,34]);art3('mine_shaft',[44,118,22,112]);}
function al3Solid(k,x0,z0,x1,z1){const o=AL3[k];if(o){const i=rects.indexOf(o);if(i>=0)rects.splice(i,1);AL3[k]=null;}if(x0!==undefined)rects.push(AL3[k]={x0,z0,x1,z1});CGRID.dirty=true;}
// the rock broke and there is a ladder: the hole takes its place, and is solid once you don't stand in it
function al3Hole(){const L=MINE.ladder;if(!L||L.hide||S.room!=='mine'){if(AL3.hole){AL3.hole=null;if(AL3.lad)AL3.lad.hide=true;al3Solid('box');}return;}
  if(AL3.hole!==L){const R=ROOMS.mine;AL3.hole=L;L.spr='v3_mine_hole';L.room='mine';L.x=clamp(L.x,R.ox+1.05,R.ox+R.w-1.05);L.z=clamp(L.z-.3,R.oz+1.3,R.oz+R.d-1.9);al3Solid('box');
    if(!AL3.lad)AL3.lad=al3Obj('mine_ladder',L.x,L.z+.01,{room:'mine'});AL3.lad.x=L.x;AL3.lad.z=L.z+.01;AL3.lad.hide=false;}
  if(!AL3.box&&!AL3.climb&&(Math.abs(P.x-L.x)>.95||P.z<L.z-.32||P.z>L.z+.92))al3Solid('box',L.x-.66,L.z-.02,L.x+.66,L.z+.6);}
// below the first floor the ladder you came by stands at the back wall: nothing grows where you get off it
if(V3.on){const _m=mineFloor;mineFloor=function(f){const r=_m.apply(this,arguments),R=ROOMS.mine,x=R.ox+AL3.at[0],z=R.oz+AL3.at[1];
  if(!AL3.shaft){AL3.shaft=al3Obj('mine_shaft',x,z,{room:'mine',hide:true});interact.push({x,z:z+.35,r:1,on:()=>S.room==='mine'&&!AL3.shaft.hide&&!AL3.climb,label:()=>'Climb up',ok:()=>!AL3.climb,act:()=>al3Climb('up')});}
  AL3.shaft.hide=!(f>1);if(f>1){al3Solid('up',x-.5,z-.3,x+.5,z-.02);for(const o of MINE.ores)if(!o.hide&&Math.abs(o.x-x)<.95&&o.z<z+1.5){o.hide=true;const k=circles.indexOf(o.col);if(k>=0)circles.splice(k,1);CGRID.dirty=true;}
    if(MINE.ladderAt&&MINE.ladderAt.hide)MINE.ladderAt=MINE.ores.find(o=>!o.hide)||null;}else al3Solid('up');return r;};}
// the climb. k: down (into the hole), off (down the next one and off it), up (up it), out (out of the hole above). p: walk to the foot, climb, step off. h: px under the floor (+) or over it (-)
function al3Climb(k){if(AL3.climb||P.anim)return;const L=k==='down'||k==='out'?MINE.ladder:AL3.shaft;if(!L||L.hide)return;P.walkTo=null;
  const c=AL3.climb={k,p:k==='down'||k==='up'?'to':'climb',t:0,x:L.x,z:L.z+(k==='down'||k==='out'?.06:.04),x0:P.x,z0:P.z,h:k==='off'?-AL3_HIGH:k==='out'?AL3_DEEP:0,n:0};
  c.len=Math.max(.16,Math.hypot(c.x-c.x0,c.z-c.z0)/2.6);if(c.p==='climb'){P.x=c.x;P.z=c.z;}
  P.anim={clip:'climb',dur:1e9,t:0,fire:null,fired:true,tgt:null};AL3.an=P.anim;P.dir=c.p==='to'&&Math.abs(c.x-c.x0)>Math.abs(c.z-c.z0)?(c.x>c.x0?'E':'W'):'N';}
const AL3_RUNG=9;
function al3ClimbStep(dt){const c=AL3.climb;if(!c)return;if(P.anim!==AL3.an||S.room!=='mine'){AL3.climb=null;if(P.anim===AL3.an)P.anim=null;return;}
  c.t+=dt;const end=()=>{AL3.climb=null;P.anim=null;P.clip='idle';P.fx=0;P.fz=P.dir==='S'?1:-1;};
  if(c.p==='to'||c.p==='from'){const u=Math.min(1,c.t/c.len);P.x=lerp(c.x0,c.x,u);P.z=lerp(c.z0,c.z,u);c.hop=c.p==='to'&&c.k==='down'||c.p==='from'&&c.k==='out'?Math.round(Math.sin(u*Math.PI)*4):0;
    if(u>=1){if(c.p==='from')return end();c.p='climb';c.t=0;c.hop=0;P.dir='N';P.fx=0;P.fz=-1;}return;}
  // hand over hand: a rung in a quarter of a second, each begun quickly and ended slowly, a small sound as the foot finds it
  const way=c.k==='down'||c.k==='off'?1:-1,r=c.t/.25,n=Math.floor(r),u=r-n,g=(n+(1-(1-u)*(1-u)))*AL3_RUNG,from=c.k==='down'||c.k==='up'?0:c.k==='off'?-AL3_HIGH:AL3_DEEP,to=c.k==='down'?AL3_DEEP:c.k==='up'?-AL3_HIGH:0;
  c.h=from+way*Math.min(g,Math.abs(to-from));c.r=r;if(n!==c.n){c.n=n;SFX.thud&&SFX.thud(0,.07);}
  if(!c.out&&(c.k==='down'||c.k==='up')&&Math.abs(c.h)>Math.abs(to)-22){c.out=1;fade(1);}
  if(c.h===to&&!c.done){c.done=1;const f=S.mineFloor|0;
    if(c.k==='down'||c.k==='up'){P.anim=null;AL3.climb=null;const on=()=>{if(S.room!=='mine')return fade(0);mineFloor(c.k==='down'?f+1:Math.max(1,f-1));if(c.k==='up')al3Open();al3Hole();al3Climb(c.k==='down'?'off':'out');fade(0);};AL3.wait=.3;AL3.then=on;P.anim=AL3.an={clip:'climb',dur:1e9,t:0,fire:null,fired:true,tgt:null};AL3.climb={k:'dark',p:'dark',t:0,x:P.x,z:P.z,h:to,hold:c.k};return;}
    // off it: a step back from the wall, or out over the edge on the side where there is room
    c.p='from';c.t=0;c.x0=c.x;c.z0=c.z;const S_=[[0,1.05],[1.15,.3],[-1.15,.3],[0,-.5]],free=q=>{const A=cgNear(c.x+q[0],c.z+q[1],.4),x=c.x+q[0],z=c.z+q[1];return !A.c.some(o=>Math.hypot(o.x-x,o.z-z)<o.r+.3)&&!A.r.some(o=>o!==AL3.box&&x>o.x0-.3&&x<o.x1+.3&&z>o.z0-.3&&z<o.z1+.3);};
    const q=c.k==='off'?[0,.62]:S_.find(free)||S_[0];c.x+=q[0];c.z+=q[1];c.len=Math.hypot(q[0],q[1])/2.6;P.dir=Math.abs(q[0])>.5?(q[0]>0?'E':'W'):q[1]>0?'S':'N';}}
// up again: the hole you went down by is open
function al3Open(){const o=MINE.ladderAt||MINE.ores.find(q=>!q.hide);if(!o)return;o.hide=true;const k=circles.indexOf(o.col);if(k>=0)circles.splice(k,1);CGRID.dirty=true;MINE.ladderAt=o;for(const q of MINE.ores)if(!q.hide&&Math.abs(q.x-o.x)<1.1&&q.z<o.z+.7&&q.z>o.z-1.5){q.hide=true;const j=circles.indexOf(q.col);if(j>=0)circles.splice(j,1);}if(!MINE.ladder)MINE.ladder=obj('ladder',o.x,o.z+.05,{kind:'flat'});}
if(V3.on){
{const _u=update;update=function(dt){const r=_u.apply(this,arguments);if(S.room==='mine'||AL3.hole||AL3.climb){const c=AL3.climb;if(c&&c.k==='dark'){if((AL3.wait-=dt)<=0){AL3.climb=null;P.anim=null;AL3.then();}}else al3ClimbStep(dt);al3Hole();}return r;};}
{const _c=computeContext;computeContext=function(){if(AL3.climb)return {label:'',ok:false,act(){}};const r=_c.apply(this,arguments);if(S.room!=='mine'||P.anim)return r;const L=MINE.ladder;
  if(r&&r.label==='Climb down'||L&&!L.hide&&AL3.hole===L&&(d=>d<1.35&&(!r||!r.label||((L.x-P.x)*P.fx+(L.z+.3-P.z)*P.fz)/(d||1)>.8))(Math.hypot(L.x-P.x,L.z+.3-P.z)))return {label:'Climb down',ok:true,act(){al3Climb('down');}};return r;};}
// the player on a ladder: lowered or raised by the rungs, and seen only where the hole or the roof lets one see
{const _a=actLean;actLean=function(){const c=AL3.climb;return c?[0,Math.round(c.h)-(c.hop||0)]:_a.apply(this,arguments);};}
{const _h=hnFrame;hnFrame=function(){const c=AL3.climb;if(!c)return _h.apply(this,arguments);if(c.p==='climb'||c.p==='dark'){const q=al3Pose('alive','climb','N',[0,1,2,1][(c.r|0)%4]);if(q)return q;}
  if(c.p==='climb'||c.p==='dark')return ['farmer','walk',1+Math.floor((((c.r||0)/2)%1)*8)%8,-1];return ['farmer','walk',1+Math.floor(c.t/.09)%8,-1];};}
{const _f=footShadow;footShadow=function(fr){if(AL3.climb&&fr===P._fr&&(AL3.climb.h||AL3.climb.hop))return;return _f.apply(this,arguments);};}
{const _l=lanternDraw;lanternDraw=function(){if(AL3.climb&&AL3.climb.p!=='to'&&AL3.climb.p!=='from')return;return _l.apply(this,arguments);};}
{const _d=lifeDrawables;lifeDrawables=function(D){_d.apply(this,arguments);const c=AL3.climb;if(!c||!c.h&&c.p!=='climb'||S.room!=='mine')return;const i=D.findIndex(d=>d.player);if(i<0)return;const down=c.h>0||c.h===0&&(c.k==='down'||c.k==='out'),L=down?AL3.hole:AL3.shaft;if(!L)return;const Y=Math.round(sz(L.z)),X=Math.round(sx(L.x)),z=D[i].z;
  D.splice(i,1,{z,mind:1,draw(){ctx2.save();ctx2.beginPath();if(down)ctx2.rect(0,0,VW,Y+AL3_NEAR);else ctx2.rect(0,Y-AL3_TOP,VW,VH+400);ctx2.clip();}},D[i],{z,mind:1,draw(){ctx2.restore();
    if(down){ctx2.fillStyle=`rgba(5,3,4,${Math.min(.8,c.h/AL3_DEEP*.9).toFixed(2)})`;ctx2.fillRect(X-19,Y+2,38,AL3_NEAR-1);drawSpr('v3_mine_hole_lip',X,Y);}
    else{const k=Math.max(0,-c.h-34);if(k){const g=Math.min(22,k);for(let j=0;j<g;j+=2){ctx2.fillStyle=`rgba(5,3,4,${(.75*(1-j/22)).toFixed(2)})`;ctx2.fillRect(X-15,Y-AL3_TOP+j,30,2);}}}}});};}
}

// ---------------------------------------------------------------- 2. what one brushes against
// kind: [how far its top goes, px; how near one must be, paces; how stiff; how little it is damped (less: it swings longer); loudness, pitch and length of its rustle]
const AL3K={tall:[10,.85,10.5,.17,.085,2300,.2],grass:[5,.62,14,.2,.035,3100,.13],bush:[3,.95,13,.26,.06,1500,.2],crop:[4,.5,13,.2,.03,2700,.12],cloth:[5,1.5,4.6,.16,.02,700,.22]};
const AR3S={on:new Map(),grid:null,n:-1,t:0,room:null,mv:new Map(),snd:0,ghost:[],ring:[],leaf:[],made:0,plip:6,crop:null,q:0};
function al3Kind(o){if(o.al3k!==undefined&&o.al3s===o.spr)return o.al3k;const s=o.spr||'',m=SPR[s];let k=null;if(m&&!/shadow|_sh$|stump|log_|leaves|rack|doll|sign/.test(s)){
    if(m.fh>34&&(o.kind==='corn'||/^(v3p_)?(corn|barley|wheat|reeds)/.test(s)))k='tall';else if(/clothesline/.test(s)||/curtain/.test(s)&&o.kind!=='flat')k='cloth';else if(o.grass||/^(tgrass|tgold|fern|weeds_|v3p_(cornstub|fern|grass|tuft|tgrass|tgold|weeds))/.test(s))k='grass';
    else if((o.kind==='bush'||/^(v3p_)?(bush|elder|sumac|holly|juniper|hazel|bramble)/.test(s))&&m.fh<110)k='bush';}
  o.al3s=o.spr;return o.al3k=k;}
// everything that bends, by the square of two paces it stands in; made anew when something is put down or taken away
function al3Grid(){const now=performance.now();if(AR3S.grid&&AR3S.room===S.room&&(AR3S.n===OBJ.length||now-AR3S.t<1500)&&now-AR3S.t<20000)return AR3S.grid;AR3S.t=now;AR3S.n=OBJ.length;AR3S.room=S.room;const g=new Map();
  for(const o of OBJ){if((o.room||null)!==(S.room||null)||!al3Kind(o))continue;const k=(o.x>>1)*100003+(o.z>>1);let c=g.get(k);if(!c)g.set(k,c=[]);c.push(o);}return AR3S.grid=g;}
function al3Near(x,z,r,fn){const g=al3Grid(),x0=(x-r)>>1,x1=(x+r)>>1,z0=(z-r)>>1,z1=(z+r)>>1;for(let i=x0;i<=x1;i++)for(let j=z0;j<=z1;j++){const c=g.get(i*100003+j);if(c)for(const o of c)if(!o.hide)fn(o,o.al3k||al3Kind(o));}
  if(!S.room&&typeof tiles!=='undefined')for(const t of tiles)if(t.crop&&t.crop.stage>0&&Math.abs(t.x-x)<r+.5&&Math.abs(t.z-z)<r+.5)fn(t,'crop');}
// (how far its top goes: never more than a fifth of its height)
const al3Top=(o,k)=>{if(o.crop)return [3,0,2,4,5][o.crop.stage+1]||4;const m=SPR[o.spr],T=AL3K[k][0];return k==='cloth'||!m?T:Math.min(T,Math.max(2,m.ay*.2));};
function al3State(o,k){let q=AR3S.on.get(o);if(!q)AR3S.on.set(o,q={k,b:0,v:0,to:0,hold:0,touch:0});return q;}
function al3Rustle(k,x,z,p){const now=performance.now()/1000;if(!A.ok||now<AR3S.snd)return;const d=Math.hypot(x-P.x,z-P.z);if(d>12)return;const T=AL3K[k],v=T[4]*Math.min(1.25,p)*clamp(1-d/12,0,1)*(d>1.5?.8:1);if(v<.004)return;AR3S.snd=now+(k==='tall'?.13:.1)*(.7+Math.random()*.6);
  const pan=clamp((x-P.x)/7,-1,1);A.hiss(T[6]*(.8+Math.random()*.5),v,'bandpass',T[5]*(.85+Math.random()*.35),{q:1.1,wobble:true,pan});if(k==='tall')A.hiss(.035,v*.6,'highpass',4200,{delay:.03+Math.random()*.06,pan});}
// somebody at x,z going vx,vz paces a second: what stands there gives way to the side it stands on, and stays bent while they are in it
function al3Pass(x,z,vx,vz,w,who){const sp=Math.hypot(vx,vz);al3Near(x,z,1.5,(o,k)=>{const T=AL3K[k],dx=o.x-x,dz=(o.z-z)*1.35,d=Math.hypot(dx,dz),R=T[1]*(w||1);if(d>=R)return;if(k==='cloth'&&sp<.3)return;
    const q=al3State(o,k),near=1-d/R;if(!q.touch)q.s=Math.abs(dx)>.07?Math.sign(dx):Math.abs(vx)>.2?Math.sign(vx):hash(o.x*9|0,o.z*7|0)<.5?-1:1;
    const a=al3Top(o,k)*q.s*(.45+.55*near)*Math.min(1.2,.7+sp*.1);q.to=a;q.hold=.07;if(sp>.3&&!q.touch){q.v+=a*T[2]*.5;al3Rustle(k,o.x,o.z,.5+sp/5);if(k==='tall'&&Math.random()<.16)parts.push({x:o.x,z:o.z+.03,y:.9+Math.random()*.6,vx:q.s*(.4+Math.random()),vz:(Math.random()-.5)*.4,vy:.5,t:0,life:1.3,col:/_[012]$/.test(o.spr)?'#7a9a4a':'#c8a850',size:2});}
    else if(sp>.3&&who===0&&Math.random()<.02)al3Rustle(k,o.x,o.z,.4);q.touch=.12;});}
function alive3Stir(x,z,r,o){if(!V3.on)return 0;o=o||{};let n=0,K=null;const amp=o.amp===undefined?1:o.amp;al3Near(x,z,r,(e,k)=>{const d=Math.hypot(e.x-x,(e.z-z)*1.2);if(d>r)return;const T=AL3K[k],q=al3State(e,k),s=o.dir||(Math.abs(e.x-x)>.05?Math.sign(e.x-x):Math.random()<.5?-1:1);q.v+=s*al3Top(e,k)*T[2]*amp*(.5+.5*(1-d/r));n++;K=K==='tall'?K:k;});
  if(n&&!o.quiet)al3Rustle(K,x,z,.5+amp*.5);return n;}
function alive3Ghost(path,sp,o){const g=Object.assign({p:path.map(q=>q.slice()),i:0,x:path[0][0],z:path[0][1],sp:sp||2.4,amp:1,done:false},o||{});if(V3.on)AR3S.ghost.push(g);else g.done=true;return g;}
// its rows moved by whole pixels, more the higher they are (what hangs: the lower). b: px at the top, to the right
function al3Bent(name,b,k){const n=(!S.room&&typeof SEAS!=='undefined'&&SEAS.map&&SEAS.map[name])||name,m=SPR[n],im=m&&IMG[m.src];if(!im||!(im.width||im.naturalWidth))return name;const key='al3~'+n+'~'+b,old=SPR[key];if(old&&old.of===m.src&&old.im===im)return key;
  const pad=Math.abs(b)+1,W=im.naturalWidth||im.width,H=im.naturalHeight||im.height,cols=Math.max(1,Math.floor(W/m.fw)),rows=Math.max(1,Math.floor(H/m.fh)),foot=Math.min(m.fh,m.ay+2),hang=k==='cloth',y0=hang?(/clothesline/.test(n)?17:4):0,x0=/clothesline/.test(n)?14:0,x1=x0?126:m.fw;
  const off=[];for(let y=0;y<m.fh;y++){const u=hang?clamp((y-y0)/(foot-10-y0),0,1):clamp((foot-y)/foot,0,1);off.push(Math.round(b*(hang?u:Math.pow(u,1.45))));}
  const lay=src=>{const c=document.createElement('canvas');c.width=(m.fw+2*pad)*cols;c.height=m.fh*rows;const g=c.getContext('2d');for(let r=0;r<rows;r++)for(let i=0;i<cols;i++)for(let y=0;y<m.fh;){let e=y+1;while(e<m.fh&&off[e]===off[y])e++;const X=i*(m.fw+2*pad)+pad,Y=r*m.fh+y,h=e-y;
        if(off[y]&&x0){g.drawImage(src,i*m.fw,Y,x0,h,X,Y,x0,h);g.drawImage(src,i*m.fw+x1,Y,m.fw-x1,h,X+x1,Y,m.fw-x1,h);g.drawImage(src,i*m.fw+x0,Y,x1-x0,h,X+x0+off[y],Y,x1-x0,h);}else g.drawImage(src,i*m.fw,Y,m.fw,h,X+off[y],Y,m.fw,h);y=e;}return c;};
  const q=Object.assign({},m,{src:'mem:'+key,fw:m.fw+2*pad,ax:m.ax+pad,of:m.src,im});IMG[q.src]=lay(im);if(m.moon&&IMG[m.moon]){q.moon='mem:'+key+'_moon';IMG[q.moon]=lay(IMG[m.moon]);}
  SPR[key]=q;AR3S.made++;if(typeof V3N!=='undefined')V3N.cls[key]=V3N.cls[n]!==undefined?V3N.cls[n]:k==='cloth'?1:2;const m2=SPR[n+'_sh'];if(m2)SPR[key+'_sh']=m2;return key;}
// a swing, a step at a time; and what has come to rest is let go
function al3Swing(dt){const n=Math.max(1,Math.ceil(dt*90)),h=dt/n,wind=performance.now()/1000;for(const [o,q] of AR3S.on){const T=AL3K[q.k],w=T[2],c=2*T[3]*w;if((q.hold-=dt)<=0)q.to=0;if(q.touch>0)q.touch=Math.max(0,q.touch-dt);
    const to=q.to+(q.k==='cloth'&&!S.room?Math.sin(wind*1.15+o.x)*1.1+(typeof RX!=='undefined'&&RX.gust>0?RX.gustDir*2.4*Math.sin(Math.PI*clamp(1-RX.gust/RX.gustLen,0,1)):0):0);
    for(let i=0;i<n;i++){q.v+=(w*w*(to-q.b)-c*q.v)*h;q.b+=q.v*h;}const M=al3Top(o,q.k)*1.35;if(Math.abs(q.b)>M){q.b=Math.sign(q.b)*M;q.v*=.3;}if(!q.to&&!q.touch&&Math.abs(q.b)<.35&&Math.abs(q.v)<2.5&&q.k!=='cloth'||o.hide||q.k==='crop'&&!o.crop)AR3S.on.delete(o);}}
// a foot comes down: leaves whirl up, water rings
function al3Ring(x,z,r,o){if(AR3S.ring.length<24)AR3S.ring.push(Object.assign({x,z,r:r||7,t:0},o||{}));}
function al3Foot(x,z,sp,who){if(S.room||typeof surfAt!=='function')return;const s=surfAt(x,z);if(s==='puddle'||s==='water'){al3Ring(x,z+.03,sp>3.6?10:7);if(who)al3Ring(x+.05,z,4,{t:-.12});}
  else if(s==='leaves'&&Math.random()<(sp>3.6?.9:.45))for(let i=0,n=sp>3.6?4:2;i<n&&AR3S.leaf.length<40;i++)AR3S.leaf.push({x:x+(Math.random()-.5)*.5,z:z+(Math.random()-.5)*.3,a:Math.random()*6.28,w:(Math.random()<.5?-1:1)*(4+Math.random()*4),r:.08+Math.random()*.22,y:0,vy:1+Math.random()*(sp>3.6?1.3:.7),vx:(Math.random()-.5)*.7,t:0,c:LEAFC[Math.random()*5|0]});}
// who goes about: their last place, and from it how they go
function al3Goes(key,x,z,dt,w,step){let q=AR3S.mv.get(key);if(!q){AR3S.mv.set(key,{x,z,d:0,n:AR3S.q});return;}const vx=(x-q.x)/dt,vz=(z-q.z)/dt,sp=Math.hypot(vx,vz);q.n=AR3S.q;q.x=x;q.z=z;if(sp>14)return;al3Pass(x,z,vx,vz,w,key==='you'?0:1);
  if(sp>.4&&step){q.d+=sp*dt;if(q.d>.62){q.d=0;al3Foot(x,z,sp,key==='you');if(key!=='you')al3Birds(x,z);}}}
function al3Birds(x,z){if(S.room)return;for(const b of WILD)if(b.kind==='bird'&&b.st!=='fly'&&b.st!=='gone'&&Math.hypot(b.x-x,b.z-z)<2){for(const c of WILD)if(c.kind==='bird'&&c.flock===b.flock&&c.st!=='fly'&&c.st!=='gone'){c.st='fly';c.t=2.6;c.at=0;const a=Math.atan2(c.z-z,c.x-x)+(Math.random()-.5)*.6;c.vx=Math.cos(a)*(7+Math.random()*3);c.vz=Math.sin(a)*5-2;c.dir=c.vx>=0?1:-1;}if(onScreen(b.x,b.z,60))wSnd.flutter();return;}}
function al3Alive(dt){if(!(dt>0)||S.paused)return;AR3S.q++;const on=(x,z)=>onScreen(x,z,90),H3=S.mode==='play'||S.mode==='cut'||S.mode==='talk';if(!H3)return;
  if(S.mode!=='title'&&!(typeof TR!=='undefined'&&TR.ride))al3Goes('you',P.x,P.z,dt,1,1);for(const n of npcs)if(n.vis&&on(n.x,n.z))al3Goes(n,n.x,n.z,dt,1,1);if(H.vis&&H.state!=='gone')al3Goes('it',H.x,H.z,dt,1.3,1);
  const d=typeof CP3!=='undefined'&&CP3.dog;if(d&&isFinite(d.x)&&on(d.x,d.z))al3Goes('max',d.x,d.z,dt,.7,1);if(cat.vis&&on(cat.x,cat.z))al3Goes('cat',cat.x,cat.z,dt,.5,0);if(!S.room)for(const a of WILD)if(a.st!=='gone'&&!(a.h>4)&&a.kind!=='duck'&&a.kind!=='bird'&&on(a.x,a.z))al3Goes(a,a.x,a.z,dt,a.kind==='deer'?1.1:.6,0);
  if(typeof ruth!=='undefined'&&ruth.vis)al3Goes('ruth',ruth.x,ruth.z,dt,1,0);
  for(let i=AR3S.ghost.length-1;i>=0;i--){const g=AR3S.ghost[i],to=g.p[g.i+1];if(!to||g.stop){g.done=true;AR3S.ghost.splice(i,1);AR3S.mv.delete(g);continue;}const dx=to[0]-g.x,dz=to[1]-g.z,l=Math.hypot(dx,dz),st=g.sp*dt;if(l<=st){g.x=to[0];g.z=to[1];g.i++;}else{g.x+=dx/l*st;g.z+=dz/l*st;}al3Goes(g,g.x,g.z,dt,1.1*(g.amp||1),0);}
  if((AR3S.q&255)===0)for(const [k,q] of AR3S.mv)if(AR3S.q-q.n>300)AR3S.mv.delete(k);
  if((AR3S.q&31)===0)al3Near(cam.x,cam.z,13,(o,k)=>{if(k==='cloth'&&!S.room)al3State(o,k);});   // (the washing always hangs in a little wind)
  if(AR3S.on.size)al3Swing(dt);for(let i=AR3S.ring.length-1;i>=0;i--)if((AR3S.ring[i].t+=dt)>1)AR3S.ring.splice(i,1);
  for(let i=AR3S.leaf.length-1;i>=0;i--){const l=AR3S.leaf[i];l.t+=dt;l.vy-=dt*(l.vy>0?2.6:.9);l.vy=Math.max(l.vy,-.55);l.y+=l.vy*dt;l.a+=l.w*dt;l.x+=l.vx*dt;if(l.y<=0&&l.t>.2||l.t>4)AR3S.leaf.splice(i,1);}
  // a fish comes up, now and then, where there is water in sight
  if(!S.room&&(AR3S.plip-=dt)<=0){AR3S.plip=3+Math.random()*7;for(let i=0;i<5;i++){const x=cam.x+(Math.random()-.5)*VW/PPM,z=cam.z+(Math.random()-.56)*VH/PPM;if(!LAYERS.water(x,z)||![[.6,0],[-.6,0],[0,.5],[0,-.5]].every(q=>LAYERS.water(x+q[0],z+q[1])))continue;al3Ring(x,z,9,{slow:1});al3Ring(x,z,5,{slow:1,t:-.25});if(A.ok)A.tone(620,.05,'sine',.018,{slide:980,pan:clamp((x-P.x)/8,-1,1)});break;}}}
// a ring on the water, in whole pixels: a few lit dashes of an ellipse, kept as a picture for each size
const AL3_RING=[];
function al3RingPic(r){if(AL3_RING[r])return AL3_RING[r];const c=document.createElement('canvas');c.width=2*r+3;c.height=2*Math.ceil(r*.45)+3;const g=c.getContext('2d'),cx=r+1,cy=Math.ceil(r*.45)+1;let last='';for(let a=0;a<360;a+=3){const t=a*Math.PI/180,x=Math.round(cx+Math.cos(t)*r),y=Math.round(cy+Math.sin(t)*r*.45);if(last===x+','+y)continue;last=x+','+y;g.fillStyle=Math.sin(t)<-.1?'rgba(238,246,252,.85)':'rgba(196,216,232,.55)';g.fillRect(x,y,1,1);}return AL3_RING[r]=c;}
if(V3.on){
{const _u=update;update=function(dt){const r=_u.apply(this,arguments);try{al3Alive(dt);}catch(e){if(!AR3S.err){AR3S.err=1;console.error('alive',e);}}return r;};}
if(typeof rxGrass==='function'){const _g=rxGrass;rxGrass=function(dt){const s=P.spd;P.spd=0;try{return _g.apply(this,arguments);}finally{P.spd=s;}};}   // (the old way of it: the tufts only flickered faster)
{const _m=mindGround;mindGround=function(){const r=_m.apply(this,arguments);if(!S.room)for(const q of AR3S.ring){if(q.t<0)continue;const u=q.slow?q.t*.8:q.t,R=Math.max(1,Math.round(2+(q.r-2)*(1-(1-u)*(1-u)))),c=al3RingPic(R);ctx2.globalAlpha=clamp((1-u)*1.1,0,.9);ctx2.drawImage(c,Math.round(sx(q.x))-R-1,Math.round(sz(q.z))-Math.ceil(R*.45)-1);}ctx2.globalAlpha=1;return r;};}
{const _d=lifeDrawables;lifeDrawables=function(D){const r=_d.apply(this,arguments);if(AR3S.on.size)for(let i=0;i<D.length;i++){const d=D[i],o=d.o||d.crop,q=o&&AR3S.on.get(o);if(!q)continue;const b=Math.round(q.b);if(!b)continue;if(q.pb===b&&q.ps===(o.spr||o.crop)&&q.pf===(o.crop?o.crop.stage:S.room)){if(q.px)D[i]=Object.assign({},d,q.px);continue;}q.pb=b;q.ps=o.spr||o.crop;q.pf=o.crop?o.crop.stage:S.room;q.px=null;
      if(d.crop){const c=o.crop;if(c.pop<1)continue;const n=al3Bent(c.type+'_'+c.stage,b,'crop');if(n.startsWith('al3~')){al3Crop(n,b,c);D[i]={z:d.z,crop:(q.px={crop:Object.create(o,{crop:{value:Object.create(c,{type:{value:n.slice(0,n.lastIndexOf('~'))+'~'+b+'~'},stage:{value:c.stage}})}})}).crop};}else q.pb=0;}
      else{const n=al3Bent(o.spr,o.flip?-b:b,q.k);if(n!==o.spr)D[i]=Object.assign({},d,q.px={o:Object.create(o,{spr:{value:n}})});else q.pb=0;}}
    for(const l of AR3S.leaf)if(onScreen(l.x,l.z,20))D.push({z:l.z+.02,mind:1,draw(){const X=Math.round(sx(l.x+Math.cos(l.a)*l.r)),Y=Math.round(sz(l.z)-l.y*PPM-Math.sin(l.a)*2),f=Math.sin(l.a*1.7);ctx2.fillStyle=l.c;if(f>.35)ctx2.fillRect(X,Y,3,1);else if(f<-.35)ctx2.fillRect(X,Y-1,1,3);else{ctx2.fillRect(X,Y,2,1);ctx2.fillRect(X+1,Y-1,2,1);}}});return r;};}
}
// (a crop is drawn as <what>_<stage>: the bent picture goes under such a name too)
function al3Crop(n,b,c){const k=n.slice(0,n.lastIndexOf('~'))+'~'+b+'~_'+c.stage;if(SPR[k]!==SPR[n]){SPR[k]=SPR[n];const q=SPR[c.type+'_'+c.stage+'_sh'];if(q)SPR[k+'_sh']=q;if(typeof V3N!=='undefined'&&V3N.cls[n]!==undefined)V3N.cls[k]=V3N.cls[n];}}

// ---------------------------------------------------------------- the player's own poses: a set of sheets, laid in the colours and clothes of the look a row at a time, as hands3.js does it
const AL3SET={alive:{}};
function al3Load(n){const Q=AL3SET[n];if(Q.asked||!V3.on||typeof SH==='undefined'||!SH.on)return;Q.asked=1;fetch('spr/sh/'+n+'/hands.json?b='+BUILD_ID).then(r=>r.ok?r.json():null).catch(()=>null).then(T=>{if(T&&T.v===1)Q.T=T;});}
function al3Plan(n,w){const P0=shPlan(w),T=P0&&AL3SET[n].T[P0.bd];if(!T)return null;const has=new Set(T.layers),srcs=[];
  for(const l of shBald(SH.base.wdLayers(w,''),w,P0.bd)){const b=l.e&&l.e.layer,k=b+'_al_'+n+'_'+P0.bd,own=SH.spr[b+'_'+P0.bd];if(l.kind==='toolf')continue;if(!b||!own||!has.has(b.replace(/^pl_/,'')))return null;
    if(!SH.spr[k])SH.spr[k]=Object.assign({},own,{src:'spr/sh/'+n+'/'+b.replace(/^pl_/,'')+'_'+P0.bd+'.png',rows:[0,T.rows.length],frames:{}});srcs.push(SH.spr[k].src);}
  return {bd:P0.bd,srcs,T};}
let AL3_AT=null;
function al3Row(n,J){const r=J.r,R=SPR.farmer.clips.idle[J.T.rows[r]][0],d=new ImageData(432,64),src={},tool='_al_'+n;SH.cur={bd:J.bd,per:{}};AL3_AT=J;
  try{for(const l of wdLayers(J.w,tool))src[l.name]={im:HD.img[l.m.src],sx:0,sy:r*64};SH.base.wdComposeRows(J.w,tool,R,R+1,d.data,null,{x0:0,w:432,src});}finally{SH.cur=null;AL3_AT=null;}
  J.c.getContext('2d').putImageData(d,0,r*64);J.r++;}
function al3Done(Q){const J=Q.job;Q.job=null;if(J)J.held.then(()=>{if(Q.job&&Q.job.srcs.some(s=>J.srcs.includes(s)));else for(const s of J.srcs)if(IMG[s]===HD.img[s])delete IMG[s];hdDrop(J.srcs);});}
function al3Build(n){const Q=AL3SET[n];if(!Q.T||!S.look||!S.look.w||!SPR.farmer.clips.idle)return;const w=S.look.w,sig=SH.ver+wdSig(w);if(sig!==Q.sig)Q.ok=null;if(SH.pend||!SH.pl)return;let J=Q.job;
  if(sig!==Q.sig){Q.sig=sig;al3Done(Q);const p=al3Plan(n,w);if(!p)return;J=Q.job=Object.assign(p,{w,r:0,c:wdCanvas(432,64*p.T.rows.length),go:0,th:'spr/sh/'+n+'/things_'+p.bd+'.png'});
    J.held=hdHold(J.srcs);Promise.all([J.held,IMG[J.th]?0:hdHold([J.th])]).then(()=>{for(const s of [J.th,...J.srcs])if(HD.img[s])IMG[s]=HD.img[s];J.go=1;});return;}
  if(!J||!J.go)return;if(!IMG[J.th]||!J.srcs.every(s=>HD.img[s]&&HD.img[s].width))return al3Done(Q);
  al3Row(n,J);if(J.r<J.T.rows.length)return;const M=J.c,a=wdCanvas(432,M.height),g=a.getContext('2d'),T=Q.T,th=IMG[J.th];al3Done(Q);
  // the near arm by itself, for what lies between it and the body
  for(const c in J.T.clips)for(const f in J.T.clips[c])for(const q of J.T.clips[c][f])if(q[1]>=0){const x=q[0]%9*48,y=(q[0]/9|0)*64;g.clearRect(x,y,48,64);g.save();g.beginPath();g.rect(x,y,48,64);g.clip();g.drawImage(th,q[1]%9*T.tw+T.tx,(q[1]/9|0)*T.th,48,64,x,y,48,64);g.globalCompositeOperation='source-in';g.drawImage(M,x,y,48,64,x,y,48,64);g.restore();}
  const clips={},im='al:'+n,nm='farmer_al_'+n;for(let r=0;r<J.T.rows.length;r++)clips['h'+r]={S:[r,9]};IMG[im]=M;IMG[im+':arm']=a;SPR[nm]={src:im,fw:48,fh:64,ax:24,ay:60,clips};
  if(typeof SILF!=='undefined')for(const k in SILF)if(k.startsWith(nm))delete SILF[k];Q.ok={bd:J.bd,T:J.T,C:J.T.clips};}
// a picture of a set, as hnFrame gives one; null: the look hasn't got it (yet)
function al3Pose(n,clip,dir,k){const Q=AL3SET[n],c=Q.ok&&Q.ok.C[clip]&&Q.ok.C[clip][dir],f=c&&c[k];return f?['farmer_al_'+n,'h'+(f[0]/9|0),f[0]%9,-1,0,clip,f[0]]:null;}
function al3Arm(n,q,X,Y){const im=IMG['al:'+n+':arm'];if(q&&im)ctx2.drawImage(im,q[6]%9*48,(q[6]/9|0)*64,48,64,Math.round(X)-24,Math.round(Y)-60,48,64);}
const al3Moves=()=>Math.hypot(joy.x||0,joy.y||0)>.15||['KeyW','KeyA','KeyS','KeyD','ArrowUp','ArrowDown','ArrowLeft','ArrowRight'].some(k=>keys[k]);

// ---------------------------------------------------------------- 3. Max
// D: how far his feet are from yours, px: where he leans on a leg (creatures3.js), and a little more, for you are on a knee
const AL3M={on:null,lean:null,still:0,q:null},AL3M_D=TUCK3_AT.lean+5;
const al3Dog=()=>{const d=typeof CP3!=='undefined'&&CP3.dog;return d&&(d.room||null)===(S.room||null)&&tuck3Has()&&!CUT3.cur?d:null;};
function al3Free(x,z){const p={x,z};collide(p,.28);return Math.hypot(p.x-x,p.z-z)<.06&&!(S.room?0:LAYERS.water(x,z));}
// where you'd kneel: on the side you come from if there is room, else the other
function al3Side(d){const a=P.x>=d.x?1:-1;for(const s of [a,-a])if(al3Free(d.x+s*AL3M_D/PPM,d.z-.03))return s;return 0;}
function al3Pet(){const d=al3Dog();if(!d||AL3M.on||P.anim)return;const s=al3Side(d);if(!s)return;const go={s,to:1,t:0,i:0,seq:null,mt:0,clip:'tail',ct:0,bark:5+Math.random()*7};AL3M.on=go;AL3M.lean=null;
  P.walkTo={x:d.x+s*AL3M_D/PPM,z:d.z-.03,t:0,then(){if(AL3M.on!==go)return;const e=al3Dog();if(!e||Math.abs(P.x-e.x-s*AL3M_D/PPM)>.12){AL3M.on=null;return;}P.x=e.x+s*AL3M_D/PPM;P.z=e.z-.03;P.dir=s>0?'W':'E';P.fx=-s;P.fz=0;P.clip='idle';go.to=0;go.x=P.x;go.z=P.z;go.room=S.room;go.seq=[[0,170],[1,220]];}};}
function al3PetEnd(now){const q=AL3M.on;if(!q)return;if(q.to){if(P.walkTo)P.walkTo=null;AL3M.on=null;return;}if(now)AL3M.on=null;else if(!q.out){q.out=1;q.i=0;q.t=0;q.seq=[[1,170],[0,170]];}const d=al3Dog();if(d){d.s=.2;d.tr.length=0;}}
function al3Yap(x){if(!A.ok)return;const pan=clamp((x-P.x)/6,-1,1);for(const [t,f] of [[0,560],[.16,610]]){A.tone(f,.085,'sawtooth',.045,{slide:f*.45,delay:t,pan,filter:['lowpass',1500]});A.hiss(.05,.03,'bandpass',1500,{delay:t,pan});}}
function al3PetTick(dt){const q=AL3M.on,d=al3Dog();if(!q)return;if(!d||S.mode!=='play'||P.anim||P.sit||hnHunted()){al3PetEnd(1);return;}d.v=0;d.mv=0;d.s=.3;d.tr.length=0;
  if(q.to){if(!P.walkTo)AL3M.on=null;return;}if(al3Moves()||P.walkTo||S.room!==q.room||Math.hypot(P.x-q.x,P.z-q.z)>.05){al3PetEnd(1);return;}
  P.clip='idle';q.t+=dt*1000;while(q.seq&&q.t>=q.seq[q.i][1]){q.t-=q.seq[q.i][1];if(++q.i<q.seq.length)continue;if(q.out){AL3M.on=null;return;}q.i=0;const R=Math.random,o=[];q.round=(q.round|0)+1;
      if(q.round%3===0)for(let i=0,n=5+R()*5|0;i<n;i++)o.push([7,120+R()*30],[8,130+R()*40]);else for(let i=0,n=2+R()*2|0;i<n;i++)o.push([2,200+R()*80],[3,150],[4,150],[5,260+R()*260],[6,170]);q.seq=o;}
  if((q.hs=(q.hs||0)-dt)<=0){q.hs=.5+Math.random()*.25;if(A.ok&&q.round)A.hiss(.16,.012,'lowpass',900,{pan:-q.s*.1});}
  // he: wags, leans in, and now and then can't hold it: up, a bark, and back
  q.ct+=dt;if(q.clip==='tail'&&q.ct>(q.yap?2.1:1.5)){q.clip='lean';q.ct=0;q.yap=0;}else if(q.clip==='lean'&&q.ct>q.bark){q.clip='tail';q.ct=0;q.yap=1;q.bark=9+Math.random()*12;setTimeout(()=>{if(AL3M.on===q)al3Yap(d.x);},420);}
  if(typeof tierOf==='function'&&tierOf(M.v)<3)M.v=Math.min(100,M.v+dt*.2);}
// left standing beside him he comes, and leans against your legs
function al3Lean(dt){const d=al3Dog(),L=AL3M.lean,ok=d&&!AL3M.on&&S.mode==='play'&&!P.anim&&!P.sit&&!P.walkTo&&P.clip==='idle'&&!(P.spd>0)&&!hnHunted()&&!al3Moves()&&!(typeof KP3!=='undefined'&&KP3.walk)&&!(typeof LM3!=='undefined'&&LM3.on);
  if(!ok||L&&(Math.hypot(P.x-L.px,P.z-L.pz)>.03||d.act&&performance.now()-d.act[1]<3000)){AL3M.still=0;if(L){AL3M.lean=null;if(d)d.s=.2;}return;}
  if(!L){if((AL3M.still+=dt)<7||d.v>0)return;AL3M.still=-12;const s=d.x<=P.x?1:-1,x=P.x-s*TUCK3_AT.lean/PPM,z=P.z+.03;if(Math.hypot(d.x-x,d.z-z)>3.2||!al3Free(x,z))return;AL3M.lean={s,x,z,px:P.x,pz:P.z,t:0,w:0,at:0};return;}
  d.tr.length=0;if(!L.at){const dx=L.x-d.x,dz=L.z-d.z,l=Math.hypot(dx,dz),st=1.15*dt;if(l<=st||L.w>5){if(l>st){AL3M.lean=null;return;}d.x=L.x;d.z=L.z;d.mv=0;d.v=0;L.at=1;L.t=0;}else{d.x+=dx/l*st;d.z+=dz/l*st;L.w+=st;d.f=Math.abs(dx)>=Math.abs(dz)?dx<0?'W':'E':dz<0?'N':'S';}}else L.t+=dt;}
if(V3.on){
{const _a=wdAnchor;wdAnchor=function(tool,row,col){if(!AL3_AT||!/^_al_/.test(tool))return _a.apply(this,arguments);const J=AL3_AT,h=J.T.head[J.r*9+col],B=SH.body[J.bd],A0=h&&B&&B.anc&&B.anc[row]&&B.anc[row][0];return A0?[A0[0]+h[0],A0[1]+h[1],A0[2],A0[3]]:null;};}
{const _h=hnFrame;hnFrame=function(){if(typeof HN!=='undefined'&&HN.on&&HN.ok&&S.mode==='play'){al3Load('alive');if(!P.anim||AL3SET.alive.job&&AL3SET.alive.job.go)al3Build('alive');}
  const q=AL3M.on;AL3M.q=null;if(q&&!q.to&&q.seq){const f=al3Pose('alive','pet',q.s>0?'W':'E',q.seq[Math.min(q.i,q.seq.length-1)][0]);if(f){AL3M.q=f;return f;}}return _h.apply(this,arguments);};}
{const _u=update;update=function(dt){const r=_u.apply(this,arguments);al3PetTick(dt);al3Lean(dt);return r;};}
{const _d=cp3Dog;cp3Dog=function(){if((AL3M.on||AL3M.lean)&&al3Dog())return;return _d.apply(this,arguments);};}
{const _d=cp3DogDraw;cp3DogDraw=function(X,Y,o){const d=al3Dog(),q=AL3M.on,L=AL3M.lean;if(!d||o.act!==d.act||o.d!==d.d||o.w!==(d.w||0)||!q&&!L)return _d.apply(this,arguments);const now=performance.now()/1000;
  if(L)return L.at?al3Leans(X,Y,L.s,L.t,now):tuck3Draw(X,Y,'walk',d.f||'E',L.w,{ctx:ctx2});const dir=q.s>0?'E':'W';
  if(q.clip==='lean')al3Leans(X,Y,q.s,q.ct,now);else tuck3Draw(X,Y-(q.yap&&q.ct>.4&&q.ct<.9&&Math.sin((q.ct-.4)*25)>0?1:0),'tail',dir,now,{ctx:ctx2});
  if(AL3M.q)al3Arm('alive',AL3M.q,sx(P.x),sz(P.z));};}
{const _c=computeContext;computeContext=function(){if(AL3M.on)return AL3M.on.to?{label:'',ok:false,act(){}}:{label:'Stand up',ok:true,act(){al3PetEnd(0);}};const r=_c.apply(this,arguments);if(r&&r.label||P.sit||P.anim||S.mode!=='play'||!AL3SET.alive.ok)return r;
  const d=al3Dog();if(!d||d.v>0)return r;const dx=d.x-P.x,dz=d.z-P.z,l=Math.hypot(dx,dz);if(l>1.45||l>.5&&!AL3M.lean&&(dx*P.fx+dz*P.fz)/l<.45||hnHunted()||hnTalk()||!al3Side(d))return r;return {label:'Pet Max',ok:true,act:al3Pet};};}
}
// leaning, with his tail still going behind him: the tail is the one of his wagging picture, lower, as he sits on it
function al3Leans(X,Y,s,t,now){const im=IMG[crt3Src('tuck')],f=Math.floor(now*9)%4,e=s>0,x=Math.round(X)-24,y=Math.round(Y)-37;if(im&&t>.35)ctx2.drawImage(im,f*48+(e?10:27),(e?4:5)*40+15,11,9,x+(e?6:31),y+25,11,9);return tuck3Draw(X,Y,'lean',e?'E':'W',t,{ctx:ctx2});}
v3Part('alive3');
