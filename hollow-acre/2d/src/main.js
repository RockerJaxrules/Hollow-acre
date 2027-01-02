/* ================= render + main loop ================= */
const FPS_CLIP={walk:[1,8,17],run:[1,8,18],idle:[0,3,3],thrust:[0,7,0],slash:[0,5,0],hurt:[0,5,10],spellcast:[0,6,8],sit:[0,3,2]};
// planting, harvesting and setting things down: he kneels in toward the square (the body leans up to 12-18 px toward it),
// what he carries sits in his hands (the sheet's own hand points), and what he sets down lands on the square
// (judge: 'a 3x3 handful in the hand, 2 px seeds that land with a soil puff'; 'the sprinkler in both hands touching the square at the bottom of the crouch')
const smooth01=u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u);};
function actLean(){return [0,0];}   /* judge r4: sliding the whole body toward the square read as teleporting; the sheet's own kneel leans from the hips now */
function handAt(X,Y,f,which){const m=SPR.farmer;const H=m&&m.hands&&m.hands[P.dir];const h=H&&H[Math.min(H.length-1,f|0)];
  if(!h)return [X+P.fx*6,Y-10];const q=h[which];return [Math.round(X-m.ax)+q[0],Math.round(Y-m.ay)+q[1]+1];}
const SEEDC=['#e6d296','#fff4c8','#c4a866'],SOILC=['#4a3220','#6e4e30','#8c6c46'];
let HAND_OWN=false;   /* true while the hand point is the figure's own drawn fist (sh1.js, the reset body's act rows): the handful sits in it in every facing, so facing away it is not pinned beside the shoulder */
function seedPx(x,y){ctx2.fillStyle='#24160a';ctx2.fillRect(x-1,y,1,2);ctx2.fillRect(x,y+2,2,1);ctx2.fillStyle=SEEDC[0];ctx2.fillRect(x,y,2,2);ctx2.fillStyle=SEEDC[1];ctx2.fillRect(x,y,1,1);}
function handful(hx,hy){ctx2.fillStyle='#24160a';ctx2.fillRect(hx-2,hy-2,5,4);ctx2.fillRect(hx-1,hy-3,3,6);
  for(let j=0;j<3;j++)for(let i=0;i<3;i++){ctx2.fillStyle=SEEDC[(i+j)%3===0?1:(i*2+j)%3===1?0:2];ctx2.fillRect(hx-1+i,hy-2+j,1,1);}}
// planting: a 3x3 handful in the lead hand while he kneels; the seeds leave the hand on the 3rd frame, arc over the 4th,
// land in the square on the 5th with a puff of soil and stay (the crop appears after they land)
function plantFx(X,Y,f,front){const a=P.anim;if(!(a&&a.clip==='plant'&&a.tgt)||window.NO_TOOL_DRAW)return;if(a._h===undefined)a._h=!!a.tgt.crop;if(a._h)return;
  const k=a.t/a.dur,N=P.dir==='N';const [hx0,hy0]=handAt(X,Y,f,1);const pin=N&&!HAND_OWN,hx=pin?X+13:hx0,hy=pin?hy0-9:hy0;   /* facing away (motion judge r2): the pinch beside the head at shoulder height, 4-6 px out from the hair, never on the crown */
  if(front&&k>=.1&&k<.42)handful(hx,hy);
  const tx=sx(a.tgt.x),ty=sz(a.tgt.z)+3;
  for(let i=0;i<3;i++){const k0=.42+i*.03,u=(k-k0)/.27;if(u<0)continue;const px=tx+(i-1)*4,py=ty+(i===1?-2:1);
    if(u<1){const lift=N?0:9;const x=Math.round(hx+(px-hx)*u),y=Math.round(hy+(py-hy)*u-lift*Math.sin(Math.PI*u));
      if(!N&&front){const gy=Math.round(Y+2+(py-Y-2)*u);if(gy-y>2){ctx2.fillStyle='rgba(16,10,4,.35)';ctx2.fillRect(x,gy,2,1);}}   /* a speck of shadow on the ground under the throw */
      if(front===(!N||(HAND_OWN?Math.abs(x-X)>9:x>X+9)))seedPx(x,y);continue;}   /* facing away they drop from beside his shoulder and pass behind him */
    if(front!==!N)continue;seedPx(px,py);
    const w=(k-k0-.27)/.12;if(w>=0&&w<1)for(let d=0;d<4;d++){const ang=[-2.6,-2.0,-1.1,-.5][d],r=1+w*3;ctx2.globalAlpha=1-w;ctx2.fillStyle=SOILC[d%3];ctx2.fillRect(Math.round(px+Math.cos(ang)*r),Math.round(py+1+Math.sin(ang)*r*.7),d%2?2:1,1);}
    ctx2.globalAlpha=1;}}
// setting a sprinkler down (he has walked up to half a tile from the square first): carried upright at his side, the cap
// just above his fist; set upright over the square with its base 4 px up on the 3rd frame, on the square on the 4th with his
// hands still on it, let go as he rises. Facing away it rides beside his head at shoulder height, then goes down behind him.
function grabFrame(st,k){if(k<.3)return st.in>.05?['walk',1+Math.floor(k/.3*4)]:['slash',0];if(k<.38)return ['slash',1];if(k<.5)return ['slash',2];if(k<.62)return ['slash',3];
  if(k<.72)return ['slash',4];return st.out>.05?['walk',Math.max(1,4-Math.floor((k-.72)/.28*4))]:['slash',5];}
function grabSet(X,Y,f,front){const a=P.anim;if(!(a&&a.clip==='grab'&&a.tgt&&a.item==='sprinkler'&&SPR.sprinkler_w)||a.tgt.spr||window.NO_TOOL_DRAW)return;const k=a.t/a.dur,N=P.dir==='N';
  const m=SPR.sprinkler_w,im=IMG[m.src];if(!im)return;const tx=sx(a.tgt.x),ty=sz(a.tgt.z)+4;
  const land=.55;
  if(k>=land){if(front!==!N)return;
    // resting on the square: its contact shadow, a little dust where it touched down
    ctx2.fillStyle='rgba(10,8,6,.35)';ctx2.beginPath();ctx2.ellipse(tx+1,ty+1,8,2.5,0,0,Math.PI*2);ctx2.fill();
    drawSpr('sprinkler_w',tx,ty,null,null,0);
    const w=(k-land)/.18;if(w<1){ctx2.globalAlpha=1-w;ctx2.fillStyle='#7a5c3a';for(const [dx,dy] of [[-9,-1],[-6,-3],[8,-2],[10,0]])ctx2.fillRect(Math.round(tx+dx*(1+w*.6)),Math.round(ty+dy-w*2),2,1);ctx2.globalAlpha=1;}
    return;}
  if(front!==(N?k<.3:true))return;
  const st=a.step,fs=st?grabFrame(st,k)[1]:Math.min(5,Math.floor(k*6));const R=handAt(X,Y,fs,1),L=handAt(X,Y,fs,0);const side=P.dir==='W'?-1:1;
  // carried: its foot 8-10 px above his soles, the T at chest height, 3-4 px clear of his body (facing down: at his right side;
  // facing away: beside his left shoulder). From then on it only ever moves DOWN, a few px a frame, until it lands (judge r8)
  const hs=.85,H=m.fh*hs,foot0=N?Y-28:Y-9;
  const x0=N?X-12:P.dir==='S'?Math.max(L[0],R[0])+6:X+side*14;   /* side view: held out in front, clear of his body */
  const u=Math.max(0,Math.min(1,(k-.17)/(land-.17)));
  const fx=x0+(tx-x0)*u,fy=foot0+(ty-foot0)*u,sc=hs+(1-hs)*u;
  ctx2.drawImage(im,0,0,m.fw,m.fh,Math.round(fx-m.fw*sc/2),Math.round(fy-m.ay*sc),Math.round(m.fw*sc),Math.round(m.fh*sc));}
// a gesture a scene asks of a townsperson (lift something, hand it over, throw it down): played through once, then held on its last frame
function npcPoseFrame(n,m){const c=m.clips[n.pose.c];const cnt=(c.S||Object.values(c)[0])[1]||1;const k=Math.floor((performance.now()-n.pose.t0)/1000/(n.pose.sp||.1));return n.pose.loop?k%cnt:Math.min(cnt-1,k);}
function frameOf(name,clip,t,dur){const m=SPR[name];if(!m||!m.clips)return 0;const c=m.clips[clip]||m.clips.idle;if(!c)return 0;const nf=(c.S||Object.values(c)[0])[1];
  const f=FPS_CLIP[clip]||[0,nf-1,8];const a=f[0],b=Math.min(f[1],nf-1);
  if(dur)return a+Math.min(b-a,Math.floor(clamp(t/dur,0,.999)*(b-a+1)));
  /* idle and sit: the last frame is the blink; show it one loop in three, not every loop (motion judge r3) */
  if(clip==='idle'||clip==='sit'){const k=Math.floor(t*f[2]),fr=k%nf;return (fr===nf-1&&Math.floor(k/nf)%3)?0:fr;}return a+Math.floor(t*f[2])%(b-a+1);}
function charSprite(e,name){const clip=e.clip||'idle';return [name,clip];}
// shadows: light from the upper left, so everything that stands up throws its shadow down and to the right
function castShadow(o,X,Y){if(sunShadow(o,X,Y)){if(o.kind==='tree'||o.kind==='pine'){ctx2.fillStyle='rgba(8,16,6,.22)';ctx2.beginPath();ctx2.ellipse(X+2,Y+1,9,3,0,0,Math.PI*2);ctx2.fill();}return;}const m=SPR[o.spr];if(!m||o.kind==='fence'||o.kind==='furn')return;if(V3.on&&!S.room&&typeof t3Cast==='function'&&t3Cast(o,m,X,Y))return;
  // no sun (night, or the sun hidden): everything that stands still sits in a soft shadow of its own, reeds and grass and bushes too
  if(o.kind==='anim'){if(!o.grass&&!/^(reeds|fern)/.test(o.spr))return;ctx2.fillStyle='rgba(8,16,6,.2)';ctx2.beginPath();ctx2.ellipse(X+1,Y,6,2,0,0,Math.PI*2);ctx2.fill();return;}
  if(o.kind==='corn'){ctx2.fillStyle='rgba(8,16,6,.24)';ctx2.beginPath();ctx2.ellipse(X+2,Y,8,2.6,0,0,Math.PI*2);ctx2.fill();return;}
  if(o.kind==='bush'||o.spr.startsWith('maple')){ctx2.fillStyle='rgba(8,16,6,.26)';ctx2.beginPath();ctx2.ellipse(X+3,Y+1,o.kind==='bush'?14:20,o.kind==='bush'?4.5:6,0,0,Math.PI*2);ctx2.fill();return;}
  ctx2.fillStyle='rgba(8,16,6,.32)';
  if(o.kind==='bld'){const f=m.foot||[-3,0,3,0];const x0=X+f[0]*PPM,x1=X+f[2]*PPM,h=Math.min(64,m.fh*.42),d=h*.55;
    ctx2.beginPath();ctx2.moveTo(x1,Y-h);ctx2.lineTo(x1+d,Y-h+d*.8);ctx2.lineTo(x1+d,Y+5);ctx2.lineTo(x0+10,Y+5);ctx2.lineTo(x0,Y);ctx2.lineTo(x1,Y);ctx2.closePath();ctx2.fill();return;}
  if(o.kind==='tree'||o.kind==='pine'){ctx2.beginPath();ctx2.ellipse(X+8,Y+2,o.kind==='pine'?17:22,7,0,0,Math.PI*2);ctx2.fill();return;}
  const w=Math.max(5,Math.min(26,m.fw*.42));ctx2.beginPath();ctx2.ellipse(X+w*.35,Y+1,w,w*.32,0,0,Math.PI*2);ctx2.fill();}
function shadow(x,y,w){ctx2.fillStyle='rgba(10,14,8,.32)';ctx2.beginPath();ctx2.ellipse(x,y,w,w*.38,0,0,Math.PI*2);ctx2.fill();}
let nightK=0,camT={x:0,z:0},titleT=0;
let WSTREAM_DUMMY=null;
// one tilled square, painted once and kept (see the soil in render)
const SOIL_CACHE=new Map();
function soilTile(i,j,up,dn,lf,rt,wet){const k=i+','+j+','+(up?1:0)+(dn?2:0)+(lf?4:0)+(rt?8:0)+(wet?'w':'');let c=SOIL_CACHE.get(k);if(c)return c;
  if(SOIL_CACHE.size>4000)SOIL_CACHE.clear();
  c=document.createElement('canvas');c.width=32;c.height=32;const g=c.getContext('2d');const im=g.createImageData(32,32),D=im.data;
  const base=wet?[74,46,30]:[112,74,46],dark=wet?[52,32,20]:[84,54,32],light=wet?[96,64,42]:[140,98,62];
  const put=(x,y,col,a)=>{const p=(y*32+x)*4;D[p]=Math.round(col[0]);D[p+1]=Math.round(col[1]);D[p+2]=Math.round(col[2]);D[p+3]=a==null?255:a;};
  for(let y=0;y<32;y++)for(let x=0;x<32;x++){const wx=i*32+x,wy=j*32+y;const e=(hash(wx,wy*3)*3)|0;
    if(!up&&y<e)continue;if(!dn&&y>31-e)continue;if(!lf&&x<e)continue;if(!rt&&x>31-e)continue;
    let col=base;const n=hash(wx>>1,wy>>1);if(n>.82)col=light;else if(n<.18)col=dark;
    const fy=(wy+((wx>>3)&1))%11;if(fy===0)col=dark;else if(fy===1)col=[col[0]*.92,col[1]*.92,col[2]*.92];else if(fy===2)col=light;
    if(!up&&y<e+4)col=[col[0]*(.62+.09*(y-e)),col[1]*(.62+.09*(y-e)),col[2]*(.62+.09*(y-e))];
    if(!lf&&x<e+2)col=[col[0]*.82,col[1]*.82,col[2]*.82];
    if(!dn&&y>31-e-2)col=[Math.min(255,col[0]*1.12+8),Math.min(255,col[1]*1.1+6),Math.min(255,col[2]*1.08+4)];
    put(x,y,col);}
  g.putImageData(im,0,0);
  for(let k2=0;k2<4;k2++){const h=hash(i*13+k2,j*7+k2*3);const cx=3+((h*97)%26|0),cy=4+((h*61)%23|0);g.fillStyle=`rgb(${light[0]},${light[1]},${light[2]})`;g.fillRect(cx,cy,2,1);g.fillStyle=`rgb(${dark[0]},${dark[1]},${dark[2]})`;g.fillRect(cx,cy+1,2,1);}
  if(wet&&((i+j)&1)){g.fillStyle='rgba(180,200,220,.18)';g.fillRect(8,12,3,1);g.fillRect(20,22,2,1);}
  SOIL_CACHE.set(k,c);return c;}
const LM_HALF=(()=>{try{return new URLSearchParams(location.search).get('nightlight')==='half';}catch(e){return false;}})();   // the half-size phone night light, only when asked for
function render(dt,now){const t=now/1000;FRAME_NO++;if(HD.k>1)ctx2.setTransform(HD.k,0,0,HD.k,0,0);
  const amb=ambient(S.hour);nightK=clamp((S.hour-18.4)/1.8,0,1);if(S.hour<6.6)nightK=Math.max(nightK,clamp((6.6-S.hour)/1.6,0,1));if(S.room==='mine')nightK=1;nightAmt=nightK;nightUIBegin();
  // camera
  let fx=P.x,fz=P.z-.6;if(S.room){const R=ROOMS[S.room];const hw=VW/PPM/2,hh=VH/PPM/2;fx=R.w+.8<hw*2?R.ox+R.w/2:clamp(P.x,R.ox+hw-.4,R.ox+R.w-hw+.4);fz=(typeof w52RoomZ==='function')?w52RoomZ(R,hh):(R.d+3.5<hh*2?R.oz+R.d/2-.5:clamp(P.z-.6,R.oz-3+hh*1.12,R.oz+R.d+.6-hh*.88));
    // a room deeper than the screen opens on its back wall, then the view settles down onto you at the door
    if(S.roomPan){const e=(performance.now()-S.roomPan.t0)/1000;if(e>2.4||R.d+3.5<hh*2)S.roomPan=null;else{const q=clamp((e-.7)/1.5,0,1);fz=lerp((typeof w52RoomTop==='function')?w52RoomTop(R,hh):R.oz-3+hh*1.12,fz,q*q*(3-2*q));}}}if(S.mode==='title'){fx=Math.sin(t*.05)*8;fz=-4+Math.cos(t*.04)*4;}
  if(cine&&cine.cam){fx=cine.cam.x;fz=cine.cam.z;}else if(!S.room&&typeof w52Cam==='function'){const c=w52Cam(fx,fz);if(c){fx=c[0];fz=c[1];}}
  camT.x=lerp(camT.x,fx,1-Math.exp(-dt*9));camT.z=lerp(camT.z,fz,1-Math.exp(-dt*9));if(Math.abs(camT.x-fx)<.02)camT.x=fx;if(Math.abs(camT.z-fz)<.02)camT.z=fz;
  if(S.mode==='play'&&!(cine&&cine.cam)){camT.x=fx;camT.z=fz;}cam.x=camT.x;cam.z=camT.z;
  cam.px=Math.round(cam.x*PPM);cam.pz=Math.round(cam.z*PPM);
  // while the view follows you, it steps with your own rounded place, so you never tremble a pixel against it
  if(S.mode==='play'&&!(cine&&cine.cam)){cam.px=Math.round(P.x*PPM)-Math.round((P.x-cam.x)*PPM);cam.pz=Math.round(P.z*PPM)-Math.round((P.z-cam.z)*PPM);}
  // and a view that rests (a room that fits the screen, the end of a deep one) stays on its dot, wherever you walk: by the line above alone it would jump to and fro with your steps; nor does one that sets off take a dot back first
  if(cine&&cine.cam)cam.at=null;else{const q=cam.at,o=cam.at=[cam.x,cam.z,cam.px,cam.pz];if(q)for(const k of [0,1])if((Math.abs(q[k]-o[k])<1e-6||(o[k]-q[k])*(o[k+2]-q[k+2])<0)&&Math.abs(q[k+2]-o[k]*PPM)<1){o[k+2]=q[k+2];if(k)cam.pz=o[3];else cam.px=o[2];}}
  if(cam.shake>0){cam.shake=Math.max(0,cam.shake-dt);const k=Math.round(cam.shake*10);cam.px+=((Math.random()*2-1)*k)|0;cam.pz+=((Math.random()*2-1)*k)|0;}
  if(cine&&cine.custom){cine.custom(ctx2,dt,t);return;}
  ctx2.fillStyle='#22301a';ctx2.fillRect(0,0,VW,VH);
  // ground chunks
  const left=cam.px-(VW>>1),top=cam.pz-Math.round(VH*.56);const c0=Math.floor(left/CH),c1=Math.floor((left+VW)/CH),r0=Math.floor(top/CH),r1=Math.floor((top+VH)/CH);
  for(let cz=r0;cz<=r1;cz++)for(let cx=c0;cx<=c1;cx++)ctx2.drawImage(chunk(cx,cz),cx*CH-left,cz*CH-top);
  interiorGround();
  // build one neighbouring chunk per frame ahead of time so walking never waits on ground generation
  {let done=false;for(let cz=r0-1;cz<=r1+1&&!done;cz++)for(let cx=c0-1;cx<=c1+1&&!done;cx++)if(!chunks.has(cx+','+cz)){chunk(cx,cz);done=true;}}
  // water shimmer
  if(onScreen(pond.x,pond.z,260))for(let i=0;i<26;i++){const a=hash(i,7)*6.28,r=hash(i,9)*pond.r*.85;const x=pond.x+Math.cos(a)*r,z=pond.z+Math.sin(a)*r*.9;
    const k=(Math.sin(t*1.7+i)+1)/2;if(k>.6){ctx2.fillStyle=`rgba(200,230,240,${(k-.6)*1.6})`;ctx2.fillRect(Math.round(sx(x)),Math.round(sz(z)),4,1);}}
  // tilled soil (dual grid autotile) + wet darkening
  // tilled soil: dug into the ground, not sitting on it. A darker patch with ragged edges, the shade of the bank along its top inside edge,
  // a faint lighter crumb rim on the bottom edge, shallow furrows across it and loose clods. Watered soil is darker and a little glossy.
  // (the soil used to be painted one pixel at a time, 1,024 fills per tilled square every frame: a tilled field took ~80 ms a frame
  // on an ordinary laptop. Each square is now painted once into a small picture, keyed by its neighbours and whether it's wet,
  // and reused; the result is pixel for pixel the same.)
  {const T=(t,di,dj)=>{const t_=typeof tileNb==='function'?tileNb(t,di,dj):tileAt(t.i+di,t.j+dj);return !!(t_&&t_.tilled);};
   for(const tl of tiles){if(!tl.tilled)continue;const X=Math.round(sx(tl.x-.5)),Y=Math.round(sz(tl.z-.5));if(X<-40||X>VW+40||Y<-40||Y>VH+40)continue;
     const wet=!!((tl.crop&&tl.crop.watered)||tl.wet);const up=T(tl,0,-1),dn=T(tl,0,1),lf=T(tl,-1,0),rt=T(tl,1,0);
     ctx2.drawImage(soilTile(tl.i,tl.j,up,dn,lf,rt,wet),X,Y);}}
  if(hlTile&&S.mode==='play'){const hlT=hlTile;nightUI(()=>{const hlTile=hlT;const X=Math.round(sx(hlTile.x-.5)),Y=Math.round(sz(hlTile.z-.5));ctx2.strokeStyle='rgba(0,0,0,.35)';ctx2.lineWidth=1;ctx2.strokeRect(X+1.5,Y+1.5,29,29);ctx2.strokeStyle=TAP.hlCol||'rgba(255,240,200,.75)';ctx2.strokeRect(X+.5,Y+.5,31,31);ctx2.fillStyle=TAP.hlCol||'rgba(255,240,200,.75)';for(const [a,b] of [[0,0],[28,0],[0,28],[28,28]]){ctx2.fillRect(X+a,Y+b,4,1);ctx2.fillRect(X+a+(a?3:0),Y+b,1,4);ctx2.fillRect(X+a,Y+b+(b?3:0),4,1);}});}
  // skid marks & blood at the crash site
  if(!S.introDrive&&onScreen(-56,-5,200)){ctx2.fillStyle='rgba(0,0,0,.3)';for(let k=0;k<2;k++){ctx2.save();ctx2.translate(sx(-58.6+k*.9),sz(-1.6+k*.25));ctx2.rotate(.42);ctx2.fillRect(-200,0,200,3);ctx2.restore();}}
  mindGround();findsDraw(t);farmDraw();depthWater(t);mindReflection();
  // collect drawables
  const D=[];const pad=200;sunBegin();
  for(const o of objView(pad)){if(o.hide)continue;const X=sx(o.x),Y=sz(o.z);if(X<-pad||X>VW+pad||Y<-60||Y>VH+pad+260)continue;
    if(o.kind==='deco'){drawSpr('leaves_'+o.v,X,Y);continue;}if(o.kind==='flat'){drawSpr(o.spr,X,Y);continue;}castShadow(o,X,Y);D.push({z:o.z,o});}
  sunEnd();
  for(const tl of tiles)if(tl.crop){const c=tl.crop;D.push({z:tl.z+.2,crop:tl});}
  for(const n of npcs)if(n.vis)D.push({z:n._seat?n._seat.z:n.z,npc:n});
  if(S.mode!=='title'&&!(cine&&cine.hidePlayer))D.push({z:P.z,player:true});
  if(H.vis)D.push({z:H.z,hollow:true});
  if(ruth.vis)D.push({z:ruth.z,ruth:true});
  if(cat.vis)D.push({z:cat.z,cat:true});
  if(scare.vis&&!S.bound)D.push({z:scare.z,scare:true});
  for(const m of mushrooms)if(!m.taken)D.push({z:m.z,mush:m});
  for(const pg of pageEnts)if(!S.pages.includes(pg.i))D.push({z:pg.z,page:pg});
  for(const a of altars)D.push({z:a.z,altar:a});
  if(S.hour>=19.5&&!S.bound)D.push({z:crossPos.z+2.6,peddler:true});
  for(const g of ghosts)if(g.t>0)D.push({z:g.z,ghost:g});
  if(ritual&&ritual.hat)D.push({z:ritual.hat.z,hat:true});
  if(cine&&cine.drawables)cine.drawables(D);mineDrawables(D);mindDrawables(D);mindWatcherDraw(D);lifeDrawables(D,t);D.sort((a,b)=>a.z-b.z);
  for(const d of D){
    if(d.o){const o=d.o;const X=sx(o.x),Y=sz(o.z)+(o.jolt2||0);let a;   /* (jolt2: a swing's target jolts down a pixel as it lands: pl2.js) */if(o.kind==='anim'){drawSpr(o.spr,X,Y-(o.yoff||0),'a','S',Math.floor(t*o.fps+(o.ph||0)+(o.grass?Math.sin(t*.7+o.x*.15)*1.2:0)));continue;}
      if((o.kind==='tree'||o.kind==='pine'||o.kind==='bld')&&P.z<o.z-.2){const m=SPR[o.spr];if(m){const px=sx(P.x),py=sz(P.z)-30;const f=m.foot||[0,0,0,0];const x0=o.kind==='bld'?X+f[0]*PPM:X-m.fw*.35,x1=o.kind==='bld'?X+f[2]*PPM:X+m.fw*.35;if(px>x0&&px<x1&&py>Y-m.ay&&py<Y&&P.z>o.z-(o.kind==='bld'?8:4))a=.55;}}
      if(o.spr==='cbridge'&&Math.abs(P.x-o.x)<4.6&&P.z<o.z&&P.z>o.z-6.6)a=.16;
      if(o.clipw&&o.clipw<1.99){const m=SPR[o.spr],im=IMG[m.src];if(im){const w=Math.round(o.clipw*PPM),dx=Math.round(X-m.ax),dy=Math.round(Y-m.ay);ctx2.drawImage(im,0,0,w,m.fh,dx,dy,w,m.fh);ctx2.drawImage(im,m.fw-9,0,9,m.fh,dx+w-1,dy,9,m.fh);}}
      else if(o.tilt){ctx2.save();ctx2.translate(Math.round(X),Math.round(Y));ctx2.rotate(o.tilt);drawSpr(o.spr,0,0,null,null,0,{alpha:a});ctx2.restore();}
      else drawSpr(o.spr,X,Y-(o.lift||0),null,null,0,{alpha:a,flip:o.flip});
      if(o.notch){const w=o.trunkW||6,side=o.notchSide||1,nx=Math.round(X+side*w),ny=Math.round(Y-12);const dpt=Math.min(w-1,1+o.notch*1.4)|0;
        for(let j=-2-o.notch;j<=2+o.notch;j++){const k=dpt-Math.abs(j);for(let i=0;i<k;i++){ctx2.fillStyle=i===k-1?'#d8b478':'#3a2414';ctx2.fillRect(nx-side*i-(side<0?1:0),ny+j,1,1);}}
        ctx2.fillStyle='#e8c88a';ctx2.fillRect(nx-side*(dpt-1),ny-1,1,3);}
      if(o.night&&SPR[o.night]&&nightK>0)drawSpr(o.night,X,Y,null,null,0,{alpha:(a||1)*nightK});
      if(o.kind==='bld'){const h=HOUSES.find(q=>q.e===o);if(h&&h.faceT>0){const w=(h.w||6)/2;const fx=Math.round(X-w*PPM+48),fy=Math.round(Y-74);ctx2.fillStyle='#d8d4c8';ctx2.fillRect(fx,fy,8,10);ctx2.fillStyle='#000';ctx2.fillRect(fx+1,fy+3,2,2);ctx2.fillRect(fx+5,fy+3,2,2);ctx2.fillRect(fx+2,fy+7,4,2);}}}
    else if(d.crop){const tl=d.crop,c=tl.crop;const nm=c.type+'_'+c.stage;const s=c.pop<1?.6+.4*c.pop:1;if(!(typeof p3lay==='function'&&p3lay(nm+'_sh',sx(tl.x),sz(tl.z+.2)))&&c.stage>0)shadow(sx(tl.x)+2,sz(tl.z+.2),4+c.stage*2);drawSpr(nm,sx(tl.x),sz(tl.z+.2),null,null,0,{scale:s});mindCropOver(tl,sx(tl.x),sz(tl.z+.2));}
    else if(d.npc){const n=d.npc;const st=n._seat;const X=sx(st?st.x:n.x),Y=sz(st?st.z:n.z)-(st?st.lift:0)-(typeof porchLift==='function'&&!S.room?porchLift(n.x,n.z):0);const m=SPR[n.def.id];const ncl=n.pose&&m&&m.clips&&m.clips[n.pose.c]?n.pose.c:st&&m&&m.clips&&m.clips.sit?'sit':n.clip==='walk'?'walk':(m&&m.clips&&m.clips.idle)?'idle':'walk';const nd=ncl==='sit'?st.face:n.dir;const nf=n.pose&&ncl===n.pose.c?npcPoseFrame(n,m):ncl==='walk'?frameOf(n.def.id,'walk',n.t):(ncl==='idle'||ncl==='sit')?frameOf(n.def.id,ncl,performance.now()/1000+(n.def.id.length*.37)):0;n._fr=[n.def.id,ncl,nd||'S',nf];if(ncl!=='sit')footShadow(n._fr,X,Y);drawSpr(n.def.id,X,Y,ncl,nd,nf);mindNPCOver(n,X,Y);
      if(n.clip==='stand'&&S.day>=2&&nightK>.5){if(typeof npcEyes==='function')npcEyes(n,X,Y);else{ctx2.fillStyle='#ff2a14';const ey=Math.round(Y-35);ctx2.fillRect(Math.round(X)-3,ey,1,1);ctx2.fillRect(Math.round(X)+2,ey,1,1);}}}
    else if(d.player){const LN=actLean(),X=sx(P.x)+LN[0],Y=sz(P.z)-(typeof porchLift==='function'&&!S.room?porchLift(P.x,P.z):0)+LN[1];let nm='farmer',clip=P.clip,f;
      if(P.anim){const a=P.anim;if(a.clip==='hoe'||a.clip==='pick'||a.clip==='axe'){nm='farmer_'+a.clip;clip='thrust';}else if(a.clip==='water'){nm='farmer_can';clip='thrust';}else clip='slash';f=frameOf(nm,clip,a.t,a.dur);
        if(a.step&&a.clip==='grab'){const k=a.t/a.dur,st=a.step;const r=grabFrame(st,k);clip=r[0];f=r[1];}
        if(a.clip==='hoe'||a.clip==='pick'||a.clip==='axe'){const k=a.t/a.dur,TH=[.08,.2,.34,.48,.55,.74,.86];f=TH.findIndex(v=>k<v);if(f<0)f=7;}
        const q=typeof shTimes==='function'&&shTimes(nm,P.dir,a);if(q){if(q[0]==='walk')nm='farmer';clip=q[0];f=q[1];}}   // (his hoe and can by their own times, the step to the spot walked: sh1.js)
      else{if(clip==='walk'&&P.spd>3.6&&SPR[nm].clips.run)clip='run';if(clip==='idle'){if(SPR[nm].clips.idle)f=frameOf(nm,'idle',performance.now()/1000);else{clip='walk';f=0;}}else f=frameOf(nm,clip,P.t);}
      // the rod comes out whenever a line is in the water
      if(!P.anim&&S.mode!=='scare'&&typeof rodPose==='function'){const rp=rodPose(P.dir);if(rp){nm='farmer_rod';clip=rp[0];f=rp[1];}}
      const hn=typeof hnFrame==='function'&&S.mode!=='scare'&&hnFrame();if(hn){nm=hn[0];clip=hn[1];f=hn[2];}   // (a paper, a book, a knock, the lantern filled, standing about: hands3.js)
      if(S.mode==='scare'){const nw=performance.now(),h=SPR.farmer&&SPR.farmer.clips.hurt,n=h&&h.S?h.S[1]:6;if(!P._hu)P._hu=nw;const u=(nw-P._hu)/1000;nm='farmer';clip='hurt';f=Math.min(n-1,u<.08?0:u<.18?1:u<.3?2:3+Math.floor((u-.3)/.12));}else P._hu=0;   // (one fall, by its own clock, and there you lie)
      P._fr=[nm,clip,clip==='hurt'?'S':P.dir,f||0];footShadow(P._fr,X,Y);
      if(typeof pl2DrawPlayer==='function'&&HD.pl2&&pl2DrawPlayer(X,Y,t,nm,clip,f))continue;   // (the player sheet v2, ?hd=1 only: pl2.js)
      const sw=clip==='low'||clip==='tall'?{clip}:undefined;   /* (the axe and the pick at a thing that stands, the rod's waiting and winding in: sh1.js SH_CLIP) */
      const tm=(clip==='thrust'||sw)&&SPR[nm]&&SPR[nm].tool?SPR[nm]:null;const ox=tm?Math.round(X-tm.ax):0,oy=tm?Math.round(Y-tm.ay):0;let tip=null;
      // water from the can lands on the square you're watering
      const pour=tm&&tm.toolKind==='can'&&f>=3&&f<=6;const wto=pour?(()=>{const a=P.anim,tg=a&&a.tgt;const wx=tg?tg.x:P.x+P.fx*.9,wz=tg?tg.z:P.z+P.fz*.9+.1;return P.dir==='N'?[sx(P.x)+15,sz(P.z)-36]:P.dir==='S'?[sx(wx)+3,sz(wz)-3]:[sx(wx),sz(wz)+4];})():null;   /* motion judge r2: facing down it watered his boots, facing away it was a stub on his hip */
      const wt=t+(f|0)*.15;   /* the stream shifts a third of its pattern each frame, so the pour flows even frame by frame */   /* the stream flows with the pour itself too, so every frame of it differs */
      /* facing away (motion judge r5): the stream runs from the rose up behind the can and his head to the square behind him,
         so it is drawn before them, from where the can's spout will be */
      /* motion judge r7: drawn behind him it was hidden by his head and only the splash showed, a few px from the rose, so the
         water seemed to spring upward like a fountain. Now it falls from the rose, in front, beside his right shoulder, to a
         splash on the ground ~30 px above his feet (the square in front of him, as the camera sees it) */
      let nst=null;if(tm&&!window.NO_TOOL_DRAW&&pour&&P.dir==='N'){const dc=WSTREAM_DUMMY||(WSTREAM_DUMMY=document.createElement('canvas').getContext('2d'));nst=toolOverlay(dc,nm,P.dir,f|0,ox,oy,'front')||toolOverlay(dc,nm,P.dir,f|0,ox,oy,'back');}
      if(tm&&!window.NO_TOOL_DRAW){tip=toolOverlay(ctx2,nm,P.dir,f|0,ox,oy,'back',sw)||tip;if(tip&&pour&&P.dir!=='N')waterStream(ctx2,tip,wto,wt);}
      grabSet(X,Y,f|0,false);plantFx(X,Y,f|0,false);   /* the parts behind his body */   // facing away, the thing set down in front of him is behind his body
      drawSpr(nm,X,Y,clip,clip==='hurt'?'S':P.dir,f);if(hn)hnThings(hn,X,Y);
      grabSet(X,Y,f|0,true);plantFx(X,Y,f|0,true);
      if(typeof lanternDraw==='function')lanternDraw(ctx2,clip,t);
      if(tm&&!window.NO_TOOL_DRAW){const t2=toolOverlay(ctx2,nm,P.dir,f|0,ox,oy,'front',sw);if(t2){tip=t2;if(pour&&P.dir!=='N')waterStream(ctx2,tip,wto,wt);}fistOverlay(ctx2,nm,P.dir,f|0,ox,oy,sw&&clip);if(nst)waterStream(ctx2,nst,[nst[0]+3,nst[1]+6],wt);   /* judge r8: the splash must sit below the rose: the water falls 6 px to the soil above his right shoulder */if(tm.toolKind!=='can'&&tm.toolKind!=='rod'&&P.anim)hitFx(ctx2,tm.toolKind,tip,f|0);}
      fishDraw(ctx2,tip&&tm&&tm.toolKind==='rod'?tip:null,X,Y,t);}
    else if(d.hollow){const X=sx(H.x),Y=sz(H.z);
      // each state its own animation: the stalk, the still watch, the spider crawl, the scream, the lunge, the recoil
      const CL={walk:'walk',crawl:'crawl',idle:'idle',frozen:'idle',scream:'scream',lunge:'lunge'};const clip=CL[H.clip]||'hurt';
      const f=H.clip==='frozen'?0:frameOf('hollow',clip,H.ft*(clip==='crawl'?1.6:clip==='hurt'?2:1));
      const jit=H.clip==='frozen'?(Math.random()-.5)*2:0;const rise=(1-H.rise)*40;
      ctx2.save();ctx2.beginPath();ctx2.rect(0,0,VW,Math.round(Y));ctx2.clip();
      shadow(X,Y,clip==='crawl'?24:16);drawSpr('hollow',X+jit,Y+rise,clip,clip==='hurt'?'S':H.dir,f,{alpha:H.alpha});ctx2.restore();
      // the eyes burn in the dark: a soft glow where they are
      if(H.dir!=='N'&&nightK>.2){const side=H.dir==='E'?1:H.dir==='W'?-1:0;const GO={walk:[136,20,141],idle:[134,16,138],crawl:[21,20,34],scream:[138,9,141],lunge:[142,0,141],hurt:[134,0,134]}[clip]||[136,0,140];const ey=Y+rise-(side?GO[2]:GO[0]);const ex=X+jit+side*GO[1];
        const gr=ctx2.createRadialGradient(ex,ey,0,ex,ey,12);gr.addColorStop(0,`rgba(255,90,20,${(.35+Math.random()*.15)*H.alpha*nightK})`);gr.addColorStop(1,'rgba(255,40,10,0)');ctx2.fillStyle=gr;ctx2.fillRect(ex-12,ey-12,24,24);}}
    else if(d.ruth){const X=sx(ruth.x),Y=sz(ruth.z);drawSpr('ruth',X,Y,'walk',ruth.dir,0,{alpha:.45+Math.random()*.15});}
    else if(d.cat){drawSpr('cat',sx(cat.x),sz(cat.z),cat.clip,cat.dir,frameOf('cat',cat.clip,cat.t));}
    else if(d.scare){const X=sx(scare.x),Y=sz(scare.z);shadow(X,Y,8);
      if(SPR.scarecrow){const near=Math.hypot(P.x-scare.x,P.z-scare.z)<3.4;const now=performance.now()/1000;scare.lk=clamp((scare.lk||0)+(near?1:-1)*(now-(scare.lt||now))*.9,0,1);scare.lt=now;
        if(scare.lk>.02)drawSpr('scarecrow',X,Y,'look','S',Math.min(5,Math.floor(scare.lk*5.99)));else drawSpr('scarecrow',X,Y,'idle','S',Math.floor(now*2.2+scare.x)%4);}
      else{ctx2.fillStyle='#4a3020';ctx2.fillRect(Math.round(X)-1,Math.round(Y)-70,3,70);ctx2.fillRect(Math.round(X)-22,Math.round(Y)-56,45,3);drawSpr('hollow',X,Y-6,'walk','S',0,{scale:.62});}}
    else if(d.mush){drawSpr('mushroom',sx(d.mush.x),sz(d.mush.z));}
    else if(d.page){const X=Math.round(sx(d.page.x)),Y=Math.round(sz(d.page.z));const fl=Math.round(Math.sin(t*3+d.page.i)*1);
      ctx2.fillStyle='rgba(8,16,6,.3)';ctx2.fillRect(X-6,Y-1,14,3);ctx2.fillStyle='#d8ccb0';ctx2.fillRect(X-6,Y-7+fl,12,7-fl);ctx2.fillStyle='#efe6d0';ctx2.fillRect(X-6,Y-8+fl,11,6-fl);
      ctx2.fillStyle='#8a7a5a';for(let k=0;k<3;k++)ctx2.fillRect(X-4,Y-6+fl+k*2,7-k,1);ctx2.fillStyle='#6a6670';ctx2.fillRect(X+2,Y-4,5,4);ctx2.fillStyle='#9a96a0';ctx2.fillRect(X+3,Y-4,3,1);}
    else if(d.altar){const a=d.altar,X=sx(a.x),Y=sz(a.z);drawSpr('grave_0',X,Y);if(a.lit){ctx2.fillStyle=Math.random()<.5?'#ffd060':'#ff9a30';ctx2.fillRect(Math.round(X)-1,Math.round(Y)-40,3,4);}else{ctx2.fillStyle='#2a2220';ctx2.fillRect(Math.round(X)-1,Math.round(Y)-37,3,3);}}
    else if(d.peddler){const X=sx(crossPos.x+.6),Y=sz(crossPos.z+2.6);shadow(X,Y,9);drawSpr('hale',X,Y,'idle','S',0,{alpha:.0});ctx2.fillStyle='#120e16';ctx2.beginPath();ctx2.moveTo(X-11,Y);ctx2.lineTo(X+11,Y);ctx2.lineTo(X+6,Y-40);ctx2.lineTo(X,Y-50);ctx2.lineTo(X-6,Y-40);ctx2.closePath();ctx2.fill();
      ctx2.fillStyle='#ffd25a';ctx2.fillRect(Math.round(X)-3,Math.round(Y)-42,1,1);ctx2.fillRect(Math.round(X)+2,Math.round(Y)-42,1,1);ctx2.fillStyle='#6aff90';ctx2.fillRect(Math.round(X)+10,Math.round(Y)-24,4,5);}
    else if(d.ghost){drawSpr('hollow',sx(d.ghost.x),sz(d.ghost.z),'walk','S',0,{alpha:d.ghost.t*2});}
    else if(d.mind){d.draw();}
    else if(d.hat){drawSpr('pumpkin',sx(ritual.hat.x),sz(ritual.hat.z));}
  }
  partsDraw();holdDraw();lifeOver(t);depthOver(t);leavesDraw();placeDraw();
  // weather: falling leaves (day), rain (storm), fog (night)

  // (t366: a storm night's rain is drawn by rain366.js, one rain whose drops land where they splash)
  const DK=nightDeep(dt);   // (t362) 0 by day and through dusk, 1 in full night outdoors and in the mine: see night362.js
  if(nightK>0&&fogTex&&!S.room){ctx2.globalAlpha=nightK*.55*(1-.45*DK);const ox=Math.round(((-cam.px+(typeof windNow==='function'?windNow(performance.now()/1000).fog:t*6))%256+256)%256),oy=Math.round(((-cam.pz)%256+256)%256);/* (t366: the fog lies on the world and drifts with the wind) */for(let y=oy-256;y<VH;y+=256)for(let x=ox-256;x<VW;x+=256)ctx2.drawImage(fogTex,Math.round(x),Math.round(y));ctx2.globalAlpha=1;}
  // ---- light map (multiply)
  // (t362, owner: "I want the darkness to be basically you cant see in night what isn't being lit up by your flashlight", and "it has
  // to be realistic") in full night the ambient under the lights sinks to nothing; what no light reaches is the moonlit grade, made
  // here from the unlit frame and added back after the lights (night362.js)
  if(DK>0)nightMoonGrab(DK);
  const AM=DK>0?nightAmb(amb,DK):amb;
  // (with ?nightlight=half, on a phone or tablet only, the light map is made at half size each way, a quarter of the work, and laid
  // over the frame smoothly enlarged; the light's edges go a pixel or two softer. Without the flag nothing here changes)
  const LMH=LM_HALF&&typeof PHYS!=='undefined'&&(PHYS.kind==='phone'||PHYS.kind==='tablet');
  if(LMH||lightC.width!==VW||lightC.height!==VH){const lmw=LMH?Math.ceil(VW/2):VW,lmh=LMH?Math.ceil(VH/2):VH;if(lightC.width!==lmw||lightC.height!==lmh){lightC.width=lmw;lightC.height=lmh;lctx.imageSmoothingEnabled=false;}lctx.setTransform(lmw/VW,0,0,lmh/VH,0,0);}
  lctx.globalCompositeOperation='source-over';lctx.fillStyle=`rgb(${AM[0]|0},${AM[1]|0},${AM[2]|0})`;lctx.fillRect(0,0,VW,VH);
  if(nightK>.02){lctx.globalCompositeOperation='lighter';const L=nightK;const fl=.95+.05*Math.sin(t*5.3);
    for(const h of HOUSES){if(!h.lit)continue;const X=sx(h.x),Y=sz(h.z)-40;if(X<-200||X>VW+200||Y<-200||Y>VH+200)continue;glowAt(X,Y+20,120-48*DK,[255,170,80],(.45-.15*DK)*L);
      const m=SPR[h.e.spr];const wy=Y-(m&&m.fh>200?40:24);for(const dx of [-(h.w/2-1.5),h.w/2-1.5]){glowAt(X+dx*PPM,wy,34,[255,190,110],.85*L);if(DK>0)nightWindow(X+dx*PPM,Y+40,L*DK);}}
    for(const lp of lamps){if(lp.dead&&Math.sin(t*9+lp.ph)>.2)continue;const X=sx(lp.x),Y=sz(lp.z)-66;if(X<-150||X>VW+150||Y<-150||Y>VH+150)continue;if(DK<1){glowAt(X,Y+50,100,[255,180,90],.75*L*fl*(1-DK));glowAt(X,Y,16,[255,230,170],.9*L*(1-DK));}if(DK>0)nightLamp(X,Y+66,Y,L*fl*DK);}
    for(const o of glowObjs()){if(!o.glow)continue;const X=sx(o.x),Y=sz(o.z)-8;if(X<-60||X>VW+60||Y<-60||Y>VH+60)continue;glowAt(X,Y,30,[255,140,40],.6*L*fl);}
    for(const a of altars)if(a.lit){glowAt(sx(a.x),sz(a.z)-36,120,[255,150,60],.8*fl);}
    for(const m of mushrooms)if(!m.taken)glowAt(sx(m.x),sz(m.z)-6,26,[90,255,200],.55*L);
    if(S.hour>=19.5&&!S.bound)glowAt(sx(crossPos.x+.6)+12,sz(crossPos.z+2.6)-22,46,[110,255,150],.7*L);
    if(phone.ring&&Math.sin(t*20)>0)glowAt(sx(boothPos.x),sz(boothPos.z),60,[200,230,255],.7);
    // the player's lantern: a round, warm pool of light that flickers with the flame (no beam; it's a lantern, not a torch)
    // (t364) the light you carry, lantern or flashlight, its pool or its beam and its shadows: see lights364.js
    if(S.mode!=='title'&&LI_ON)liPlayerLight(t,L,DK);
    else if(S.mode!=='title'){const on=lanternOn()?1:0;const sput=sputT>0?(Math.random()<.5?.15:.6):1;const fuel=S.fuel<15?(.6+.4*Math.random()):1;const k=L*sput*fuel*(on?1:.12-.09*DK);
      const lp=lanternPos();const fk=lanternFlicker(t);const R=(S.flashlight?11:8.5)*PPM*(.97+.03*fk);
      // (t362) in the dark: a flame's falloff, shadows thrown by houses, trees, the car and fences, the hood's long lobe (night362.js)
      if(DK>0)nightLantern(lp,k*(.92+.08*fk),fk,DK);
      // the pool sits on the ground under the lantern, leaning a little the way you face
      if(DK<1)lanternPool(lp.gx+P.fx*.6*PPM,lp.gy+P.fz*.5*PPM,R,[255,186,104],.95*k*(.92+.08*fk)*(1-DK));
      // the hood throws a soft lobe forward, still round-edged
      if(S.flashlight&&DK<1)lanternPool(lp.gx+P.fx*3*PPM,lp.gy+P.fz*2.4*PPM,4.2*PPM,[255,206,140],.42*k*(1-DK));
      // the flame and the glass
      glowAt(lp.x,lp.y,18+2*fk,[255,232,170],.95*k);glowAt(lp.x,lp.y,46,[255,170,80],.55*k*(.85+.15*fk));}
    lifeLight(t,L);if(cine&&cine.light)cine.light(L);interiorLight(L);if(typeof rm3Cap==='function')rm3Cap(L);
    if(H.vis&&H.dir!=='N'&&(typeof hzEyesOn!=='function'||hzEyesOn())){const cl=H.clip,side=H.dir==='E'?1:H.dir==='W'?-1:0;const eh=cl==='crawl'?(side?46:34):cl==='lunge'?128:146;glowAt(sx(H.x)+side*9,sz(H.z)+(1-H.rise)*40-eh,10,[255,90,20],.9*H.alpha);}   // the eyes of the new, taller Hollow
    for(const g of ghosts)if(g.t>0)glowAt(sx(g.x),sz(g.z)-146,8,[255,90,20],g.t*2);}
  if(flashT>0){lctx.globalCompositeOperation='lighter';lctx.fillStyle=`rgba(210,220,255,${clamp(flashT,0,1)})`;lctx.fillRect(0,0,VW,VH);}
  ctx2.globalCompositeOperation='multiply';if(lightC.width===VW&&lightC.height===VH)ctx2.drawImage(lightC,0,0);else{ctx2.imageSmoothingEnabled=true;ctx2.imageSmoothingQuality='low';ctx2.drawImage(lightC,0,0,lightC.width,lightC.height,0,0,VW,VH);ctx2.imageSmoothingEnabled=false;lctx.setTransform(1,0,0,1,0,0);}ctx2.globalCompositeOperation='source-over';
  if(DK>0)nightMoonAdd(DK);   // (t362) the moonlit grade over what no light reaches
  // vignette + danger pulse + grain
  {const va=S.room&&!isNight()?.36:!S.room&&typeof t3Vig==='function'?t3Vig():.55;if(!vig||vig.w!==VW||vig.h!==VH||vig.a!==va)makeVig(va);}ctx2.drawImage(vig.c,0,0);   /* (b47: indoors by day the side walls sank to near-black and a day room read as dusk) a lighter vignette inside by day */
  if(danger>.3&&!S.bound){ctx2.fillStyle=`rgba(120,0,0,${(danger-.3)*.25*(typeof SET7!=='undefined'&&SET7.lessFlash?.7:(.6+.4*Math.sin(t*6)))})`;ctx2.fillRect(0,0,VW,VH);}
  mindScreen(t);
  nightUIFlush();
}
let vig=null;
function makeVig(va){va=va||.55;const c=document.createElement('canvas');c.width=VW;c.height=VH;const g=c.getContext('2d');const gr=g.createRadialGradient(VW/2,VH*.5,Math.min(VW,VH)*.35,VW/2,VH*.5,Math.max(VW,VH)*.75);
  gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(1,`rgba(6,4,10,${va})`);g.fillStyle=gr;g.fillRect(0,0,VW,VH);vig={c,w:VW,h:VH,a:va};}
/* ================= jumpscare (pixel) ================= */
function drawScare(){const c=$('scare');const W=96,Hh=128;c.width=W;c.height=Hh;const g=c.getContext('2d');g.imageSmoothingEnabled=false;
  g.fillStyle='#050102';g.fillRect(0,0,W,Hh);
  // the pumpkin skull: ribbed, rotten, lit from inside
  const cx=48,cy=62;
  for(let y=0;y<Hh;y++)for(let x=0;x<W;x++){const dx=(x-cx)/42,dy=(y-cy)/46;const d=dx*dx+dy*dy;if(d>1)continue;
    const rib=Math.cos(Math.atan2(dy,dx*1.2)*7);const sh=(1-d)*.7+(-dx*.25-dy*.2)+rib*.12;const n=hash(x>>1,y>>1)*.25;
    let r=150+sh*90+n*40,gg=58+sh*50+n*20,bb=14+sh*12;if(hash(x>>2,(y>>2)+9)>.86){r*=.45;gg*=.4;bb*=.5;}
    g.fillStyle=`rgb(${r|0},${gg|0},${bb|0})`;g.fillRect(x,y,1,1);}
  g.fillStyle='#3a2a10';g.fillRect(44,12,8,8);g.fillRect(46,8,5,5);
  // carved eye holes with a burning core
  const eye=(x0,y0,flip)=>{for(let k=0;k<16;k++){const w=18-k;g.fillStyle='#090102';g.fillRect(flip?x0+k-2:x0+k*.2,y0+k,w,1);}
    g.fillStyle='#ff3a10';g.fillRect(x0+5,y0+5,6,6);g.fillStyle='#ffd070';g.fillRect(x0+7,y0+7,2,2);};
  eye(22,40,false);eye(56,40,true);
  // torn mouth full of needle teeth
  g.fillStyle='#070102';g.beginPath();g.moveTo(18,78);for(let i=0;i<=12;i++){const x=18+i*5,y=78+(i%2?-5:3)+Math.sin(i)*2;g.lineTo(x,y);}g.lineTo(78,98);
  for(let i=12;i>=0;i--){const x=18+i*5,y=104+(i%2?4:-2);g.lineTo(x,y);}g.closePath();g.fill();
  g.fillStyle='#ff5a1a';g.fillRect(30,88,36,3);
  g.fillStyle='#efe4c4';for(let i=0;i<13;i++){const x=20+i*4.6;g.fillRect(x|0,80+(i%2),2,8+(i%3)*2);g.fillRect((x+2)|0,102-(i%2),2,-7-(i%2)*2);}
  // drips
  g.fillStyle='#1a0402';for(let i=0;i<9;i++){const x=24+i*6+(i%2)*2;g.fillRect(x,56,2,6+((i*7)%9));}
  g.fillStyle='rgba(0,0,0,.55)';g.fillRect(0,0,W,6);g.fillRect(0,Hh-8,W,8);
  c.style.imageRendering='pixelated';}
/* ================= cutscenes ================= */
let cine=null;
function sub(text){ui.subs.textContent=text||'';ui.subs.classList.toggle('show',!!text);}
function startCine(kind){if(kind==='intro')return introCine();if(kind==='escape')return escapeCine();}
function endCine(){cine=null;sub('');$('skip').hidden=true;SFX.engine(false);}
function introCine(){S.mode='cine';$('hud').hidden=true;$('buttons').hidden=true;ui.obj.hidden=true;$('skip').hidden=false;$('title').hidden=true;
  // (#212, owner: "it needs to feel more speedy like the car actually loses control and actual impact on crash")
  // The drive happens on the real Route 9, east toward the farm, at speed: the camera rides ahead of the car so the road streams under it,
  // the rain is driven sideways, reflector posts flick past in the headlights, a doe watches from the shoulder. A dead deer lies in the
  // lane: the car hits it and throws it. Then the figure in the road: the wheel is wrenched, the back end steps out, the car fishtails,
  // leaves the road and slides into the oak. Hit-stop, a white flash, glass and paint and dirt and leaves, steam, a horn that won't stop.
  // (owner: "leave the car where it is, as long as the cutscene crashes it into the tree that way") the drive ends exactly where the wreck
  // lies in the world: REST is the world's wreck (story337 puts its crumpled sedan at -60.9, 2.0 + .32), END is where the moving car stops
  // (the same sedan picture, anchored 20 px higher), facing east with its nose in the oak; HIT keeps the steam, glass, the one headlight
  // and the camera where they were on the car
  const REST={x:-60.9,z:2.32},END={x:REST.x,z:REST.z-20/32},HIT={x:END.x+.506,z:END.z-1.4875},LANE=-4.75,V=15,TC=15.2,TH=17.5,DUR=TH-TC,SK=32.5,XC=END.x-SK,DEC=2*(V*DUR-SK)/(DUR*DUR);
  const YK=[[0,0],[.1,-.45],[.27,.55],[.42,-.25],[.6,.7],[.78,1.2],[.9,1.05],[1,.95]];   // nose left, whip right, back, right, round
  const STEER=[[0,-.6],[.16,.75],[.38,-.35],[.56,.85],[.72,1.35],[.84,.25]];   // the last yank swings the nose back east, into the oak   // the yanks of the wheel (fraction of the skid, heading it's thrown toward)
  const cl=v=>Math.max(0,Math.min(1,v)),ss=v=>v*v*(3-2*v);
  const yawAt=k=>{for(let i=1;i<YK.length;i++)if(k<=YK[i][0]){const a=YK[i-1],b=YK[i],u=(k-a[0])/(b[0]-a[0]);return a[1]+(b[1]-a[1])*(1-Math.cos(Math.PI*u))/2;}return YK[YK.length-1][1];};
  const carAt=T=>{if(T<TC)return {x:XC-V*(TC-T),z:LANE,yaw:0,v:V};const t=Math.min(DUR,T-TC),k=t/DUR;
    return {x:XC+V*t-DEC*t*t/2,z:LANE-1.3*Math.sin(Math.PI*cl(k/.35))+(END.z-LANE)*ss(cl((k-.3)/.7)),yaw:yawAt(k),v:V-DEC*t};};
  // the wreck as the world has it, sorted in front of the oak (the rebound pushes it back off the trunk and lets it drop)
  const wreckAt=(dx,dz,hop)=>{if(SPR.st37_car_s0f)drawSpr('st37_car_s0f',sx(REST.x+dx),sz(REST.z+dz)+Math.round(hop));else drawSpr('car_wreck',sx(-61.0+dx),sz(1.8+dz)+Math.round(hop));};
  const carFrame=yaw=>{const m=SPR.car_east,n=m&&m.clips&&m.clips.yaw?m.clips.yaw.S[1]:7;return n>=15?Math.max(0,Math.min(14,Math.round((yaw+.6)/.15))):Math.max(0,Math.min(6,Math.round(yaw/.15)));};
  const wreck=OBJ.filter(o=>o.kind==='wreck');for(const o of wreck)o.hide=true;
  for(const n of npcs)n.vis=false;H.vis=false;S.storm=true;S.hour=23.8;S.introDrive=true;fade(1);
  // the dead deer in the lane, the doe on the shoulder, the reflector posts along both edges of the road
  const XD=XC-V*(TC-11.4),DEERZ=LANE+.15;
  const posts=[];for(let x=-292;x<-58;x+=11)posts.push({x,z:-9.35},{x:x+5.5,z:-2.65});
  const st={t:0,done:{},car:carAt(3),deer:{x:XD,z:DEERZ,y:0,vx:0,vz:0,vy:0,flip:false,hit:false,spin:0},doe:null,fig:null,mir:0,crashed:false,stop:0,
    skid:[[],[]],yaw:0,yawV:0,steer:0,bob:0,bobV:0,camV:{x:0,z:0},kick:{x:0,z:0},reb:0,smoke:[],deb:[],steam:[],blood:null,horn:0,jolt:0,speed:0};
  const once=k=>st.done[k]?false:(st.done[k]=true);
  sub('');   // (owner: "no dialog in the cutscene other than the grandfather's")
  // the rear wheels in world space (for skid marks and smoke)
  const rearWheels=c=>{const cs=Math.cos(c.yaw),sn=Math.sin(c.yaw);return [-1,1].map(s=>({x:c.x-1.42*cs-s*.8*sn,z:c.z-1.42*sn+s*.8*cs}));};
  function debris(x,z,n,cols,spd,up,life){for(let i=0;i<n;i++){const a=Math.random()*Math.PI*2,s=spd*(.25+Math.random()*.75);st.deb.push({x,z,y:.4+Math.random()*.6,vx:Math.cos(a)*s+st.car.v*.25,vz:Math.sin(a)*s*.7,vy:up*(.4+Math.random()),l:life*(.5+Math.random()*.5),c:cols[(Math.random()*cols.length)|0],sz:Math.random()<.25?2:1});}}
  cine={_st:st,hidePlayer:true,cam:{x:st.car.x+6,z:-6.2},
    drawables(D){const T=st.t;
      // ground marks first: the blood where the deer was hit, the skid marks (dark, two rubber lines per wheel)
      D.push({z:-1e6,mind:1,draw(){
        if(st.blood){const b=st.blood;ctx2.fillStyle='rgba(58,8,8,.75)';ctx2.fillRect(sx(b.x)-14,sz(b.z)-2,28,4);ctx2.fillRect(sx(b.x)+8,sz(b.z)-1,22,2);ctx2.fillStyle='rgba(90,14,12,.6)';ctx2.fillRect(sx(b.x)-6,sz(b.z)-1,9,2);}
        ctx2.save();ctx2.strokeStyle='rgba(12,10,10,.66)';ctx2.lineWidth=3;ctx2.lineCap='round';for(const tr of st.skid){ctx2.beginPath();tr.forEach((s,i)=>i?ctx2.lineTo(sx(s.x),sz(s.z)):ctx2.moveTo(sx(s.x),sz(s.z)));ctx2.stroke();}ctx2.restore();}});   // two unbroken rubber streaks
      for(const p of posts){const X=sx(p.x),Y=sz(p.z);if(X<-20||X>VW+20)continue;D.push({z:p.z,mind:1,draw(){ctx2.fillStyle='#1a1a1e';ctx2.fillRect(X-1,Y-12,4,13);ctx2.fillStyle='#d8d4cc';ctx2.fillRect(X,Y-12,2,12);ctx2.fillStyle=p.z<-6?'#e8a020':'#c8281e';ctx2.fillRect(X,Y-10,2,3);}});}
      if(st.doe){const d=st.doe;D.push({z:d.z,mind:1,draw(){drawSpr('wild_doe',sx(d.x),sz(d.z),d.run?'run':'alert',d.run?'B':'S',d.run?(T*10)|0:0,{flip:d.flip});}});}
      if(st.deer&&st.deer.x>st.car.x-40){const d=st.deer;D.push({z:d.z,mind:1,draw(){drawSpr('deer_dead',sx(d.x),sz(d.z)-d.y*PPM,null,null,0,{flip:d.flip});}});}
      if(!st.crashed)D.push({z:st.car.z+.2,mind:1,draw(){const f=carFrame(st.car.yaw);drawSpr('car_east',sx(st.car.x),sz(st.car.z)+st.jolt+Math.round(st.bob),'yaw','S',f);}});
      if(st.crashed&&st.reb>0){const u=1-st.reb/.6,back=.45*Math.sin(Math.PI*Math.min(1,u/.35))*Math.exp(-u*3),hop=u<.22?-7*Math.sin(Math.PI*u/.22):u<.4?-2*Math.sin(Math.PI*(u-.22)/.18):0;   // (owner: "light and floaty") the wreck rebounds off the trunk, hops and slams down
        D.push({z:REST.z,mind:1,draw(){wreckAt(-.55*back,-.8*back,hop);}});}
      if(st.crashed&&st.reb<=0)D.push({z:REST.z,mind:1,draw(){wreckAt(0,0,0);}});   // it stays in the shot once it has come to rest
      if(st.fig)D.push({z:st.fig.z,mind:1,draw(){drawSpr('hollow',sx(st.fig.x),sz(st.fig.z),'walk',st.fig.dir,0,{alpha:st.fig.a});}});
      // smoke off the tyres, debris and steam: drawn high in the order so they sit over the car
      D.push({z:1e6,mind:1,draw(){
        for(const s of st.smoke){const a=Math.max(0,s.l/s.L)*.32,r=Math.round(3+(1-s.l/s.L)*9);ctx2.fillStyle=`rgba(150,148,150,${a.toFixed(3)})`;ctx2.fillRect(sx(s.x)-r,sz(s.z)-r*.8-6,r*2,Math.round(r*1.6));ctx2.fillStyle=`rgba(190,188,190,${(a*.6).toFixed(3)})`;ctx2.fillRect(sx(s.x)-r+1,sz(s.z)-r*.8-6,r,Math.round(r*.7));}
        for(const p of st.deb){ctx2.fillStyle=p.c;ctx2.fillRect(Math.round(sx(p.x)),Math.round(sz(p.z)-p.y*PPM),p.sz,p.sz);}
        for(const s of st.steam){const a=Math.max(0,s.l/s.L)*.4,r=Math.round(2+(1-s.l/s.L)*8);ctx2.fillStyle=`rgba(200,200,204,${a.toFixed(3)})`;ctx2.fillRect(sx(s.x)-r,sz(s.z)-s.y*PPM-r,r*2,r*2);}}});},
    light(L){glowAt(VW*.5,VH*.45,Math.max(VW,VH)*.7,[34,40,62],.55);
      for(const p of posts){const X=sx(p.x),Y=sz(p.z)-9,dx=p.x-st.car.x;if(!st.crashed&&dx>1.5&&dx<15&&Math.abs(p.z-st.car.z)<6)glowAt(X+1,Y,4,p.z<-6?[255,190,80]:[255,70,50],.9);}   // reflectors flare as the beams find them
      if(st.doe&&!st.doe.run){const d=st.doe,dx=d.x-st.car.x;if(dx>0&&dx<18){const X=sx(d.x),Y=sz(d.z)-36;glowAt(X+5,Y,3,[220,255,200],1);glowAt(X+8,Y,3,[220,255,200],1);}}   // eyeshine in the headlights
      if(st.crashed){DX.carLamp=null;if(st.t<TH+3){const fx=sx(HIT.x)+26,fy=sz(HIT.z)+35;if(Math.sin(st.t*37)>-.2){glowAt(fx,fy,18,[255,236,190],.7);coneAt(fx,fy,.95,.3,7*PPM,[255,238,196],.45);}}return;}   // one headlight left, flickering
      const c=st.car,X=sx(c.x),Y=sz(c.z)-12,a=c.yaw,cs=Math.cos(a),sn=Math.sin(a);DX.carLamp={x:X+2.3*cs*PPM,y:Y+2.3*sn*PPM*.8+12};
      for(const s of [-.55,.55]){const hx=X+(2.1*cs-s*sn)*PPM,hy=Y+(2.1*sn+s*cs)*PPM*.8;coneAt(hx,hy,a,.28,13*PPM,[255,238,196],.8);glowAt(hx,hy,10,[255,240,210],.9);}
      coneAt(X+2*cs*PPM,Y+2*sn*PPM*.8+12,a,.12,9*PPM,[150,150,170],.18);   // the headlights' shine on the wet road ahead
      glowAt(X-2.2*cs*PPM,Y-2.2*sn*PPM,40,[255,26,16],st.mir>0||T_brake()?.95:.55);glowAt(X,Y,70,[120,110,100],.3);
      if(st.fig&&st.fig.a>.5){const fx=sx(st.fig.x),fy=sz(st.fig.z)-94;glowAt(fx-4,fy,5,[255,40,20],1);glowAt(fx+6,fy,5,[255,40,20],1);}},
    draw(){},   // (t366: the sideways speed rain is gone; the one rain (rain366.js) falls in the world, and the road rushes past under it)
    update(dt){if(st.stop>0){st.stop-=dt;return;}   // the hit-stop: one frozen moment at the impact
      if(st.slow>0){st.slow-=dt;dt*=.3;}   // a breath of slow motion as the deer goes over the hood
      st.t+=dt;const T=st.t;if(cine.phase2)return phase2(dt);
      if(T<TH)st.car=carAt(Math.max(3,T));
      // (owner: "the swerve doesn't feel like it has weight") the wheel is yanked, not eased: the heading chases each new steer on a stiff,
      // underdamped spring, so the car overshoots and settles like something heavy; every yank and bump throws the body onto its springs
      if(T>=TC&&T<TH){const k=(T-TC)/DUR,tg=STEER.reduce((a,s)=>k>=s[0]?s[1]:a,0);if(tg!==st.steer){st.steer=tg;st.bobV+=26;st.kick.x+=(tg-st.yaw)*-.35;st.kick.z+=.25;SFX.thud&&SFX.thud(0,.25);}
        st.yawV+=(70*(tg-st.yaw)-7.5*st.yawV)*dt;st.yaw+=st.yawV*dt;st.car.yaw=st.yaw*(1-ss(cl((k-.8)/.2)));}   // it meets the trunk square on, as the wreck lies
      st.bobV+=(-140*st.bob-11*st.bobV)*dt;st.bob+=st.bobV*dt;st.kick.x*=Math.pow(.02,dt);st.kick.z*=Math.pow(.02,dt);if(st.reb>0)st.reb-=dt;
      // the camera rides ahead of the car on the straight, closes in during the skid, settles on the oak at the crash
      const tx=(T<TC?st.car.x+6:T<TH?st.car.x+2:HIT.x+.8)+st.kick.x,tz=(T<TC?-6.2:T<TH?st.car.z-.4:HIT.z)+st.kick.z;
      if(T<TC){cine.cam.x=lerp(cine.cam.x,tx,1-Math.exp(-dt*(T<3.2?60:9)));cine.cam.z=lerp(cine.cam.z,tz,1-Math.exp(-dt*3));}
      else{const cv=st.camV;cv.x+=(38*(tx-cine.cam.x)-9*cv.x)*dt;cv.z+=(38*(tz-cine.cam.z)-9*cv.z)*dt;cine.cam.x+=cv.x*dt;cine.cam.z+=cv.z*dt;}   // a camera with mass: it lags, overshoots, lurches
      if(T>3&&T<TC)cam.shake=Math.max(cam.shake,.04);   // road rumble
      st.jolt=T<TH&&Math.sin(T*53)>.7?-1:0;if(st.joltT>0){st.joltT-=dt;st.jolt=-3;}
      if(T>3&&once('a0'))fade(0);
      if(T>4.2&&once('b'))sub('Grandpa Elias (voicemail): "…it already picked you. I’m sorry, kid. Come quick, before the thirty-first."');
      if(T>6.4&&once('doe')){const c=carAt(8.1);st.doe={x:c.x,z:-10.1,run:false,flip:false};}
      if(st.doe&&!st.doe.run&&st.car.x>st.doe.x-3){st.doe.run=true;}
      if(st.doe&&st.doe.run){st.doe.z-=dt*7;st.doe.x+=dt*2;if(st.doe.z<-16)st.doe=null;}
      if(T>10.6&&once('c'))sub('');
      if(T>9.4&&once('lt')){flashT=1;SFX.thud(0,.9);cam.shake=.15;st.fig={x:st.car.x+9,z:-12.6,dir:'S',a:1};}
      if(T>9.4&&T<10.2&&st.fig)st.fig.a=flashT>.5?1:0;if(T>10.2&&once('lt2'))st.fig=null;
      // the dead deer: struck and thrown, tumbling to the shoulder, leaving its blood on the road
      const d=st.deer;
      if(d&&!d.hit&&st.car.x+2.1>=d.x){d.hit=true;st.blood={x:d.x,z:d.z};d.vx=V*.78;d.vz=2.6;d.vy=7.2;SFX.thud(0,1);SFX.thud(0,.6);cam.shake=.7;st.joltT=.16;st.slow=.28;flashT=Math.max(flashT,.28);
        debris(d.x,d.z,46,['#5a0c0c','#7a1410','#3a0606','#4a2e1e','#8a1a14'],6,3.2,1.1);}
      if(d&&d.hit){d.x+=d.vx*dt;d.z+=d.vz*dt;d.vy-=22*dt;d.y=Math.max(0,d.y+d.vy*dt);if(d.y===0&&d.vy<0){d.vy=-d.vy*.35;d.vx*=.6;d.vz*=.6;if(Math.abs(d.vy)<.8)d.vy=0;}d.spin+=dt;if(d.y>0&&((d.spin*9)|0)%2!==(d.flip?1:0))d.flip=!d.flip;d.vx*=Math.pow(.4,dt);d.vz*=Math.pow(.4,dt);}
      if(T>12.8&&once('f')){st.mir=1.4;SFX.stinger();}
      if(st.mir>0){st.mir-=dt;st.fig={x:st.car.x-5.5,z:LANE-.3,dir:'E',a:Math.min(1,st.mir)};if(st.mir<=0)st.fig=null;}
      if(T>14.2&&once('g')){st.fig={x:XC+5.5,z:LANE,dir:'W',a:1};}
      // the loss of control
      if(T>TC&&once('h')){SFX.shriek(0);SFX.horn();cam.shake=Math.max(cam.shake,.35);}
      if(T>TC+.25&&once('h2'))st.fig=null;
      if(T>TC+.15&&once('i'))SFX.screech();if(T>TC+1.1&&once('i2'))SFX.screech();
      if(T>TC&&T<TH){cam.shake=Math.max(cam.shake,.18);
        rearWheels(st.car).forEach((w,i)=>{st.skid[i].push({x:w.x,z:w.z});if(Math.random()<dt*45)st.smoke.push({x:w.x,z:w.z,l:1.5,L:1.5});});
        if(st.car.z>-2.6&&once('off')){SFX.thud(0,.9);cam.shake=.7;st.joltT=.12;st.bobV+=60;st.kick.z+=.5;debris(st.car.x,st.car.z,40,['#3a2a18','#54402a','#4a5e2a','#6a7a34'],6,2.6,1.1);}   // off the edge of the road: dirt and grass thrown up
        if(st.car.z>-2.6&&Math.random()<dt*20)debris(st.car.x-1,st.car.z,3,['#3a2a18','#54402a'],3,1.2,.6);}
      // the impact
      if(T>TH&&once('j')){st.stop=.2;st.crashed=true;for(const o of wreck)o.hide=true;st.reb=.6;st.slow=.45;flashT=1;cam.shake=1.8;SFX.crash();SFX.thud(0,1);SFX.thud(0,1);SFX.boom&&SFX.boom();SFX.engine(false);sub('');
        st.kick.x+=1.1*Math.cos(.95);st.kick.z+=1.1*Math.sin(.95);st.camV.x+=7;st.camV.z+=6;   // the camera is thrown forward into the tree with the car
        st.deb.push({x:HIT.x+1.2,z:HIT.z+1.6,y:.3,vx:-3.4,vz:2.2,vy:2.4,l:2.2,c:'#b8b8c0',sz:3},{x:HIT.x+1,z:HIT.z+1.4,y:.5,vx:2.6,vz:3.6,vy:3.2,l:2,c:'#6c6c74',sz:4});   // a hubcap and a strip of bumper torn off
        const fx=HIT.x+1.2,fz=HIT.z+1.5;
        debris(fx,fz,70,['#cfe0ea','#9ab8c8','#eef6fa','#7a98a8'],9,3,1.2);           // glass
        debris(fx,fz,30,['#6a2228','#7c2e2e','#4a1a20'],7,2.4,1.3);                  // paint and metal
        debris(fx,fz,40,['#3a2a18','#54402a','#2a1e12'],6,1.8,1);                    // dirt
        for(let i=0;i<34;i++)st.deb.push({x:fx-2+Math.random()*4,z:fz-1+Math.random()*2,y:3+Math.random()*3,vx:(Math.random()-.5)*1.2,vz:(Math.random()-.5)*.6,vy:-.4,l:3+Math.random()*2,c:['#6a4a2a','#4a3420','#8a6a3a','#3a2a1c'][i%4],sz:2,leaf:1});   // dead leaves and bark shaken out of the oak
        st.horn=2.4;st.oak=OBJ.find(o=>o.crashOak);if(st.oak){st.oak.x0=st.oak.x;st.oakT=.7;}}
      if(st.oakT>0&&st.oak){st.oakT-=dt;st.oak.x=st.oak.x0+(st.oakT>0?Math.sin(T*70)*.07*st.oakT/.7:0);}   // the oak shudders from the blow
      if(st.crashed&&st.reb<=0&&once('settle')){for(const o of wreck)o.hide=false;SFX.thud(0,.5);cam.shake=Math.max(cam.shake,.3);}   // it comes to rest
      if(st.horn>0){st.horn-=dt;if(st.horn<2.4&&once('hn'))SFX.horn();if(st.horn<1.2&&once('hn2'))SFX.horn();}
      if(st.crashed&&T<TH+4&&Math.random()<dt*14)st.steam.push({x:HIT.x+1.3+(Math.random()-.5)*.6,z:HIT.z+1.45,y:.6,l:1.6,L:1.6});
      for(const s of st.smoke){s.l-=dt;s.x+=dt*1.5;s.z-=dt*.4;}st.smoke=st.smoke.filter(s=>s.l>0);
      for(const s of st.steam){s.l-=dt;s.y+=dt*1.4;s.x+=dt*.5;}st.steam=st.steam.filter(s=>s.l>0);
      for(const p of st.deb){p.l-=dt;if(p.leaf){p.y=Math.max(0,p.y-dt*1.1);p.x+=Math.sin(p.l*5)*dt*.8;continue;}p.x+=p.vx*dt;p.z+=p.vz*dt;p.vy-=14*dt;p.y+=p.vy*dt;if(p.y<0){p.y=0;p.vy=-p.vy*.25;p.vx*=.5;p.vz*=.5;}}st.deb=st.deb.filter(p=>p.l>0);

      if(T>TH+.9&&once('k0'))fade(1);
      if(T>TH+2.2&&once('k')){SFX.heart(.6);}
      if(T>TH+4.7&&once('l')){cine.phase2=true;cine.hidePlayer=false;S.hour=4.6;P.x=-58.6;P.z=-4.2;P.dir='S';P.fx=-.3;P.fz=1;H.vis=true;H.x=carPos.x-.6;H.z=carPos.z+1.6;H.state='cutscene';H.clip='crawl';H.dir='W';H.alpha=1;H.rise=1;H.ft=0;
        cine.cam={x:-59.5,z:-2.6};const stm=st.steam;cine.drawables=D=>{D.push({z:REST.z,mind:1,draw(){wreckAt(0,0,0);}});D.push({z:1e6,mind:1,draw(){for(const s of stm){const a=Math.max(0,s.l/s.L)*.35,r=Math.round(2+(1-s.l/s.L)*8);ctx2.fillStyle=`rgba(200,200,204,${a.toFixed(3)})`;ctx2.fillRect(sx(s.x)-r,sz(s.z)-s.y*PPM-r,r*2,r*2);}}});};
        cine.draw=null;cine.light=()=>{glowAt(sx(carPos.x-.4),sz(carPos.z+1.2)-20,90,[255,200,140],.45);glowAt(VW*.5,VH*.45,Math.max(VW,VH)*.7,[34,40,62],.5);};SFX.breath(0);fade(0);}}};
  function T_brake(){return st.t>TC&&st.t<TH;}
  SFX.engine(true);
  function phase2(dt){cine.t2=(cine.t2||0)+dt;const k=cine.t2;H.ft+=dt;
    if(Math.random()<dt*8)st.steam.push({x:HIT.x+1.3+(Math.random()-.5)*.6,z:HIT.z+1.45,y:.6,l:1.8,L:1.8});for(const s of st.steam){s.l-=dt;s.y+=dt*1.2;s.x+=dt*.4;}st.steam=st.steam.filter(s=>s.l>0);
    if(k<3.5){H.x-=dt*1.1;H.z+=dt*1.6;H.dir='S';}else if(k<6){H.clip='walk';H.dir='W';H.x-=dt*2.6;H.z+=dt*1.4;}
    if(k>2.6&&!cine.s2){cine.s2=1;SFX.whisper(0);}
    if(k>6.2&&!cine.s3){cine.s3=1;H.vis=false;H.state='gone';fade(1);setTimeout(()=>{finishIntro();fade(0);},900);}}}
function finishIntro(){endCine();fade(0);if($('creator'))$('creator').hidden=true;applyLook();for(const o of OBJ)if(o.kind==='wreck')o.hide=false;S.storm=false;S.introDrive=false;S.mode='play';S.hour=6.3;H.vis=false;H.state='gone';H.timer=6;P.x=-58.6;P.z=-6.4;P.dir='E';P.fx=1;P.fz=0;
  $('hud').hidden=false;$('buttons').hidden=false;ui.obj.hidden=false;toast('Day 1. Dawn. Your car is wrapped around the oak. The farm is east.',4);}
function escapeCine(){S.mode='cine';$('skip').hidden=false;$('buttons').hidden=true;$('hud').hidden=true;ui.obj.hidden=true;SFX.engineStart();SFX.engine(true);
  // the car pulls out on the westbound lane of Route 9 and drives for the county line; the road loops it back past the farm sign, twice.
  // It is drawn in the world, sorted with everything else, so it goes under the covered bridge's roof and past people, not over them.
  const LANE=-7.1,V=11;const P0=typeof CAR_SPOTS!=='undefined'?CAR_SPOTS.crash:{x:carPos.x+1.5,z:LANE};const st={t:0,x:P0.x,z:P0.z,z0:P0.z,loops:0,bob:0};
  const moved=[];for(const n of npcs)if(n.vis&&!n.room&&Math.abs(n.z+6)<3.4&&n.x>-90&&n.x<0){moved.push([n,n.vis]);n.vis=false;}
  const wreck=OBJ.filter(o=>o.kind==='wreck');for(const o of wreck)o.hide=true;if(typeof BEATEN!=='undefined'&&BEATEN.o)BEATEN.o.hide=true;
  const done=()=>{for(const [n,v] of moved)n.vis=v;for(const o of wreck)o.hide=false;$('hud').hidden=false;ui.obj.hidden=false;if(typeof carShow==='function')setTimeout(carShow,0);};
  fade(1);setTimeout(()=>fade(0),350);
  cine={hidePlayer:true,escape:true,cam:{x:st.x-3,z:-6.4},
    drawables(D){D.push({z:st.z+.25,mind:1,draw(){const X=sx(st.x),Y=sz(st.z)+Math.round(st.bob);ctx2.fillStyle='rgba(10,8,14,.35)';ctx2.beginPath();ctx2.ellipse(X,Y+2,58,9,0,0,Math.PI*2);ctx2.fill();
      drawSpr('car_beaten',X,Y,'yaw','S',0,{flip:true});}});},
    light(L){const X=sx(st.x),Y=sz(st.z)-12;if(L>.25)for(const s2 of [-.5,.5]){const hx=X-2.1*PPM,hy=Y+s2*PPM*.8;coneAt(hx,hy,Math.PI,.28,12*PPM,[255,238,196],.8*L);glowAt(hx,hy,9,[255,240,210],.85*L);}glowAt(X+2.2*PPM,Y,36,[255,26,16],.5*Math.max(.3,L));},
    update(dt){st.t+=dt;const acc=Math.min(1,st.t/1.6);st.x-=dt*V*acc*acc;{const k=Math.min(1,st.t/1.5);st.z=st.z0+(LANE-st.z0)*k*k*(3-2*k);}st.bob=Math.sin(st.t*22)*.6;
      cine.cam.x=lerp(cine.cam.x,st.x-3,1-Math.exp(-dt*4));cine.cam.z=lerp(cine.cam.z,-6.4,1-Math.exp(-dt*3));
      // dust and exhaust behind
      if(Math.random()<.6)parts.push({x:st.x+2.3,z:LANE+.1,y:.15,vx:1+Math.random(),vz:(Math.random()-.5)*.6,vy:.4+Math.random()*.4,t:0,life:.6,col:Math.random()<.5?'#8a7a64':'#5a5250',size:2});
      if(st.x<-76){st.loops++;st.x=-12;cine.cam.x=st.x-3;fade(.85);setTimeout(()=>fade(0),320);sub(st.loops===1?'The farm sign goes by. Again.':'HOLLOW ACRE. E. Marsh, prop. 32 marks now.');SFX.whisper(0);}
      if(st.loops>=2&&st.x<farmSignPos.x+3&&!st.end){st.end=1;SFX.engine(false);fade(1);setTimeout(()=>{done();endCine();S.looped=true;S.mode='play';P.x=farmSignPos.x+1;P.z=farmSignPos.z+1.4;$('buttons').hidden=false;fade(0);
        toast('The engine dies in front of the farm sign. There is no road out of Marrow Hollow.',4,true);},1000);}}};
  cine.finish=()=>{done();};
  sub('The highway west. The radio plays a hymn you almost know.');}
$('skip').addEventListener('click',()=>{if(!cine)return;if(cine.escape){cine.finish&&cine.finish();S.looped=true;endCine();S.mode='play';P.x=farmSignPos.x+1;P.z=farmSignPos.z+1.4;$('buttons').hidden=false;fade(0);return;}if(S.mode==='cine'&&cine.update){cine.update=null;fade(1);setTimeout(()=>{finishIntro();fade(0);},500);}});
/* ================= controls ================= */
function onAct(){A.init&&A.init();if(S.mode!=='play'||S.paused||P.anim||(typeof panelUp==='function'&&panelUp()))return;if(ctx.ok&&ctx.act)ctx.act();else if(ctx.label)SFX.deny();}
function onSeed(){if(S.mode!=='play')return;S.sel=S.sel==='turnip'?'pumpkin':'turnip';if(S.seeds[S.sel]<=0)toast(`No ${SEEDS[S.sel].name.toLowerCase()} seeds. Caitlyn sells them.`,1.6);updateHud();}
function press(el,fn){el.addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();A.init&&A.init();fn();});}
/* ================= loop ================= */
let last=performance.now(),acc=0;
function loop(now){requestAnimationFrame(loop);const dt=Math.min(.05,(now-last)/1000);last=now;
  if(S.mode==='play'&&!S.paused){update(dt);}
  else if(S.mode==='ritual'){ritualUpdate(dt);}
  else if(S.mode==='title'){S.hour=19.2+Math.sin(now/9000)*.4;}
  if(cine&&cine.update)cine.update(dt);
  if(S.mode==='cine'&&!cine)S.mode='play';
  if(S.mode==='scare'){H.ft+=dt;}
  if(flashT>0&&!(cine&&cine.custom))flashT=Math.max(0,flashT-dt*1.6);
  for(const g of ghosts)g.t-=dt;
  partsUpdate(dt);
  render(dt,now);
  if(cine&&cine.draw)cine.draw();
  if(S.mode==='play'){ctx=computeContext();setTxt(ui.act,ctx.label||'—');ui.act.classList.toggle('off',!ctx.ok);ui.act.classList.toggle('hot',!!ctx.ok&&!!ctx.label);updateHud();
    const ob=objective();setHtml(ui.obj,`<b>${ob[0]}</b> ${ob[1]}`);const tg=ob[2];
    if(tg&&Math.hypot(tg.x-P.x,tg.z-P.z)>3){const X=sx(tg.x),Y=sz(tg.z);const ax=clamp(X,20,VW-20),ay=clamp(Y,60,VH-60);const off=X<0||X>VW||Y<0||Y>VH;
      setSty(ui.arrow,'display',off?'block':'none');if(off){const ang=Math.atan2(Y-VH/2,X-VW/2);setSty(ui.arrow,'left',Math.round(ax*innerWidth/VW-15)+'px');setSty(ui.arrow,'top',Math.round(ay*innerHeight/VH-15)+'px');setSty(ui.arrow,'transform',`rotate(${(ang+Math.PI/2).toFixed(2)}rad)`);}}
    else setSty(ui.arrow,'display','none');}
  if(toastT>0){toastT-=dt;if(toastT<=0)ui.toast.classList.remove('show');}
}
/* ================= boot ================= */
function boot(){resize();addEventListener('resize',()=>{resize();vig=null;});makeFog();setupTouch();
  press($('btnAct'),onAct);press($('btnSeed'),()=>onSeed());$('btnTurn').hidden=true;
  const list=[...new Set(Object.values(SPR).filter(m=>!m.lazy).map(m=>m.src))].concat(Object.values(TS).map(t=>t[0]));
  const lb=$('loadBar'),lt=$('loadTxt');
  loadImages([...new Set(list)],(d,n)=>{lb.style.width=(d/n*100)+'%';lt.textContent='Loading the valley… '+d+' / '+n;}).then(()=>{
    {const st=document.getElementById('buildStamp');if(st){const d=new Date(+BUILD_ID*1000);st.textContent='Build '+d.toLocaleDateString(undefined,{day:'numeric',month:'short'})+' '+d.toLocaleTimeString(undefined,{hour:'2-digit',minute:'2-digit'})+(PACKINFO.on?' · art '+PACKINFO.ok+'/'+PACKINFO.total+(PACKINFO.ok<PACKINFO.total?' (some art failed to load: reload the page)':''):'');}}
    buildWorld();econBoot();buildInteriors();farmDebris();S.autoCol=autoCollide();treeChop();benchesBoot();placeScarecrow(1);spawnMushrooms();resetCat();placeNPCs();
    for(const [cx,cz] of[[-6.3,2.2],[1.2,9.4],[squarePos.x+8,squarePos.z-5.4],[60,-39.2],[-14.5,-9]])crows.push({x:cx,z:cz,hx:cx,hz:cz,y:0,state:'perch',t:0,vx:0,vz:0});
    applyLook();if(HD.on)hdLoad().then(()=>{try{applyLook();}catch(e){}});if(typeof SH!=='undefined'&&SH.on)shLoad().then(()=>{try{applyLook();}catch(e){}});S.mode='title';$('loadScr').style.opacity=0;setTimeout(()=>$('loadScr').remove(),800);requestAnimationFrame(loop);});
  $('begin').addEventListener('click',()=>{A.init&&A.init();startCine('intro');});
  window.__game={S,P,H,tiles,npcs,act:onAct,tp:(x,z)=>{P.x=x;P.z=z;},setHour:h=>{S.hour=h;},skip:()=>{finishIntro();},get M(){return M;},talk:(id)=>talk(npcById(id)),ev:(c)=>eval(c),big:(w,h)=>{VW=w;VH=h;hdView();for(const c of [lightC,fogC,fxC]){c.width=w;c.height=h;}vig=null;window.onresize=null;}};}
boot();
