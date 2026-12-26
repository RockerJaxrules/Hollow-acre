/* ================= chapter 9, the No. 9. The table runs the days and the nights; here are the people aboard, the lamps, the dark, and what's in it.
   cp9Want says where each of them is by the step you're on. They walk; one goes out of a room by the door at its end, and is only ever put somewhere
   while you're in another car. What stands in the corridor (it isn't the Hollow) keeps the same rule the farm taught: a lit lamp is a wall, looked at it stands, and it's
   nearer only when you've turned your back. It's drawn standing, in one place at a time.
   A person's own sheet in people3.js is used as soon as it's there; until then spr/v3/train/<id>.png (tools/v3/train_standins.py). ================= */
const CP9={f:{},room:null,it:null,dan:0,un:0,tries:0,key:'',cv:null,rk:null,ck:0,shut:0,busy:0};
const cp9On=()=>cp7On()&&/^n9n_/.test(S.room||'')&&!!cp3S().trip,cp9Day=()=>+cp3S().trip||0,cp9Lx=()=>P.x-ROOMS[S.room].ox;
const cp9Step=()=>{const s=cp3S();for(const id in s.q){const q=s.q[id];if(/^ch9_night_/.test(id)&&q.i>=2)return [id.slice(10),q.i,q.n];}return null;};
// where they are: [room, x, z, facing], or nothing: in their berth, or gone
function cp9Want(id){const s=cp3S(),d=cp9Day(),nt=d%1>0,Q=k=>s.q[k]?s.q[k].i:-1,n=cp9Step(),is=(k,i)=>n&&n[0]==k&&(i===undefined||[].concat(i).includes(n[1])),T='n9n_third',L='n9n_lounge',O='n9n_obs',D='n9n_dining',Z='n9n_sleeper';
  const roll=['ch9_first_day','ch9_second_day','ch9_mail','ch9_slower','ch9_one_over','ch9_night_6'].some(k=>Q(k)===0);
  if(Q('ch9_off')===0){const w={rook:[17.3,'W'],emmanuel:[15.3,'E'],thrale:[13.9,'E'],lyman:[12.9,'E'],jean:[11.7,'E'],hester:[10.6,'E']}[id];if(w)return [T,w[0],id==='rook'?1.2:1.75,w[1]];}   // the corridor, hats on
  if(id==='rook')return Q('ch9_aboard')===0||roll?[T,11.5,1.75,'E']:nt?null:[L,7.35,2.3,'E'];
  if(id==='emmanuel'){if(is(2,[4,5]))return [T,13.75,1.75,'W'];if(Q('ch9_aboard')>=0)return [T,13.8,1.75,'W'];if(nt)return null;const w=Q('ch9_second_day');if(w>=1&&w<=5)return [[T,1.35,1.9,'E'],[T,8.4,1.95,'E'],[Z,7.8,1.95,'E'],[D,7.8,1.95,'E'],[L,5.9,2.45,'E']][w-1];if(Q('ch9_mail')===2)return ['n9n_u4',10.15,1.6,'W'];if(Q('ch9_slower')===2)return null;return [T,15.45,1.75,'W'];}
  if(id==='jean')return [D,16.75,1.25,'W'];
  if(id==='stroud')return !nt||is(5,2)?['n9n_u3',10.2,1.6,'W']:null;
  if(id==='horace')return s.f['@unlit']?null:is(4,2)?[T,13.8,1.75,'W']:is(4,3)?[L,5.95,2.3,'W']:is(4,4)?[O,15.7,1.95,'E']:nt?null:Q('ch9_slower')===2?[T,15.75,1.75,'E']:[T,5.35,1.75,'W'];
  if(id==='thrale')return is(5,3)?[T,10,1.5,'W']:is(5,[4,5,6,7,8])?[D,14.75,1.3,'E']:nt?null:[T,10,1.6,'W'];
  if(id==='bellweather')return is(5,[3,4])?[Z,6.05,1.65,'W']:is(5,5)?[Z,8.35,1,'W']:is(5,[6,7,8])?[D,13.8,1.5,'E']:nt?null:[Z,6.05,1.65,'W'];
  if(id==='rand')return is(5,[3,4,5,6])?[Z,11.5,1.65,'W']:is(5,[7,8])?[D,12.9,1.3,'E']:nt?null:[D,12.5,1.6,'W'];
  if(nt)return null;
  if(id==='gedge')return d>=2?null:Q('ch9_first_day')>=0&&Q('ch9_first_day')<=2?[D,4.6,1.6,'W']:[D,8.55,1.65,'W'];
  if(id==='hargis')return d>=3?null:[T,7.6,1.75,'W'];if(id==='fell')return d>=4?null:[Z,14.5,1.6,'W'];
  if(id==='hester')return [T,Q('ch9_second_day')===1?4:2.9,1.75,'W'];if(id==='lyman')return [L,9.95,1.45,'N'];if(id==='winifred')return [O,8.75,1.75,'W'];if(id==='bastien')return [D,14.4,1.75,'E'];return null;}
function cp9Folk(dt){const R=ROOMS[S.room],fresh=CP9.room!==S.room||S.mode!=='play'||+$('fade').style.opacity>.9;CP9.room=S.room;
  for(const id in CP8_NAME){const w=cp9Want(id);let f=CP9.f[id];if(fresh||!f){if(!w){delete CP9.f[id];continue;}if(fresh||w[0]!==S.room){CP9.f[id]={r:w[0],x:w[1],z:w[2],dir:w[3],v:0,w:0};continue;}
      f=CP9.f[id]={r:S.room,x:w[1]<9?.8:17.2,z:1.8,dir:'S',v:0,w:0};}   // came in by the nearer end door
    if(f.r!==S.room){if(!w){delete CP9.f[id];continue;}if(w[0]!==S.room){Object.assign(f,{r:w[0],x:w[1],z:w[2],dir:w[3],v:0});continue;}f.r=S.room;f.x=cp3Car(S.room)<0||w[1]<9?.8:17.2;f.z=1.8;}
    const here=w&&w[0]===S.room,tx=here?w[1]:f.x<9?.8:17.2,tz=here?w[2]:1.8,dx=tx-f.x,dz=tz-f.z,m=Math.hypot(dx,dz);
    if(m<.05){f.v=0;f.x=tx;f.z=tz;if(!here){if(w)Object.assign(f,{r:w[0],x:w[1],z:w[2],dir:w[3]});else delete CP9.f[id];}else f.dir=w[3];continue;}
    const px=P.x-R.ox-f.x,pz=P.z-R.oz-f.z;if(Math.hypot(px,pz)<.7&&Math.sign(px)===Math.sign(dx)&&(f.held=(f.held||0)+dt)<3){f.v=0;continue;}
    f.v=Math.min(typeof PE3!=='undefined'&&PE3.on[id]?pe3Top(id,f.dir):1.9,f.v+5*dt);const st=Math.min(m,Math.min(f.v,Math.max(.5,m*2.6))*dt);f.x+=dx/m*st;f.z+=dz/m*st;f.w+=st;f.dir=Math.abs(dx)>Math.abs(dz)?(dx<0?'W':'E'):dz<0?'N':'S';}}
// ---- the lamps: three to a car. By night a step can have one out
const CP9_LX=[1.8,7,12.65,16.4];
function cp9Lamps(){const d=cp9Day(),n=cp9Step();if(!(d%1))return S.hour>=18||S.hour<7?[1,1,1,1]:[0,0,0,0];const r=S.room;if(!n)return [1,1,1,1];const [k,i]=n,f=cp3S().f['four'+k];
  if(k=='1'&&r==='n9n_third'&&!f)return i===3?[0,1,1,1]:i===4?[1,0,1,0]:i===5?[1,1,0,0]:[1,1,1,1];
  if(k=='3'&&(i===3||i===4))return r==='n9n_dining'?[0,0,0,1]:[0,0,0,0];if(k=='4'&&i>=2&&i<=5)return r==='n9n_third'||r==='n9n_lounge'||r==='n9n_obs'?[0,0,0,0]:[1,1,1,1];if(k=='6'&&(i===4||i===5))return r==='n9n_third'?[0,0,1,0]:[0,0,0,0];return [1,1,1,1];}
// ---- it: where the step stands it, and what it does with your back turned
function cp9It(dt){const n=cp9Step(),r=S.room,R=ROOMS[r],k=n?n[0]+':'+n[1]+':'+r:'';if(k!==CP9.key){CP9.key=k;CP9.it=null;CP9.dan=CP9.un=0;
    if(n&&!cp3S().f['four'+n[0]]&&!(n[0]=='3'&&CP9.tries>=3)){if(n[0]=='1'&&r==='n9n_third')CP9.it={3:{x:.8,go:1,from:-1},4:{x:17.1,go:1,from:1},5:{x:15.4,go:1,from:1}}[n[1]]||null;if(n[0]=='3'&&r==='n9n_sleeper'&&(n[1]===3||n[1]===4))CP9.it={x:7.7,z:.85,go:n[1]===4,from:0,name:1};
      if(n[0]=='4'&&n[1]===3&&r==='n9n_lounge')CP9.it={x:9.95,z:1.25,sit:1};if(n[0]=='6'&&n[1]===4&&r==='n9n_third')CP9.it={x:12.65,z:2.35,sit:1,corn:1};}}
  const I=CP9.it;if(!I)return;if(I.z===undefined)I.z=1.55;const px=cp9Lx(),dx=I.x-px,d=Math.abs(dx);CP9.sees=I.sit||P.fx!==0&&Math.sign(P.fx)===Math.sign(dx)||d<.5;if(!I.go)return;
  if(CP9.sees){CP9.un=0;CP9.dan=Math.max(0,CP9.dan-dt*2);if(d<9&&!I.seen){I.seen=1;A.ok&&A.tone(74,1.6,'sine',.05,{slide:58,verb:true});}return;}
  CP9.un+=dt;if(CP9.un<.3||TK3.on)return;const L=cp9Lamps(),s=-Math.sign(dx);let to=px-s*1.05;CP9_LX.forEach((x,i)=>{if(!L[i])return;if(s>0&&x-2.3>=I.x-.01)to=Math.min(to,x-2.3);if(s<0&&x+2.3<=I.x+.01)to=Math.max(to,x+2.3);});
  const go=clamp(to-I.x,-1.7*dt,1.7*dt);if(go*s>0){I.x+=go;I.z+=clamp(1.6-I.z,-dt,dt);if((I.st=(I.st||0)-dt)<=0){I.st=.62;if(cp3S().trip!==3.5)cp7Ash(.4+.6*clamp(1-d/8,0,1));}}
  if(Math.abs(I.x-px)<1.5){if(!CP9.dan){A.ok&&SFX.breath&&SFX.breath(-s*.5);cp7Say('train','Something’s right behind you. Look at it.',2.4);}CP9.dan+=dt;fearAdd(dt*3,'dark');if(CP9.dan>(cp7Easy()?4:2.3))cp9Caught(n[0]);}}
function cp9Caught(k){if(CP9.busy)return;CP9.busy=1;S.mode='trans';fade(1);A.ok&&A.hiss(.9,.12,'lowpass',500);setTimeout(()=>{CP9.busy=0;S.mode='play';P.anim=null;CP9.key='';CP9.dan=CP9.un=0;CP9.room=null;const s=cp3S();
    if(k=='1'){s.f.four1=S.day;S.room='n9n_third';P.x=ROOMS.n9n_third.ox+12.65;P.z=ROOMS.n9n_third.oz+1.7;st3Say('You wake in your berth. Emmanuel’s lit two of them, and he’s left you the matches.',4);}
    else if(k=='2'){P.z=ROOMS.n9n_third.oz+1.05;st3Say('You’re in your berth, and it’s dark. Somebody’s put your boots straight.',4);}
    else{CP9.tries++;S.room='n9n_sleeper';P.x=ROOMS.n9n_sleeper.ox+1.1;P.z=ROOMS.n9n_sleeper.oz+1.7;P.fx=1;P.fz=0;P.dir='E';st3Say('You’re back at the near end of the car. It’s where it was. Look round at it, as you go.',4);}
    CP3.gt=0;fade(0);},1500);}
// ---- your curtain. It's drawn from the step that draws it: the second night in all three of its knocks, the fifth while Mr. Rook goes by
function cp9Curtain(){const n=cp9Step();if(!n||cp3S().f['four'+n[0]])return null;if(n[0]=='2'&&n[1]>=2&&n[1]<=4&&S.room==='n9n_third')return [12.65,n[1]<4];if(n[0]=='5'&&n[1]===5&&n[2]>=1&&S.room==='n9n_sleeper')return [8,2];return null;}
function cp9Nook(dt){const c=cp9Curtain(),R=ROOMS[S.room];if(!c){CP9.shut=0;CP9.rk=null;return;}if(!CP9.shut){CP9.shut=1;P.x=R.ox+c[0];P.z=R.oz+1.05;P.fx=0;P.fz=1;P.dir='S';CP9.ck=0;}
  if(c[1]===true){if((CP9.ck-=dt)<=0){CP9.ck=7;if(A.ok)for(let i=0;i<3;i++)A.tone(150,.1,'triangle',.12,{delay:i*.5,slide:90,verb:true});}if(P.z-R.oz>1.5&&!TK3.on&&!CP3.busy)cp9Caught('2');}
  if(c[1]===2){let k=CP9.rk;if(!k)k=CP9.rk={x:17.2,ck:.4};if(k.x>.8){k.x-=2.1*dt;if((k.ck-=dt)<=0){k.ck=1.5;if(A.ok){A.tone(1900,.03,'square',.05,{pan:clamp((k.x-8)/8,-1,1)});A.hiss(.05,.08,'highpass',2600,{delay:.02});}}}else k.gone=1;if(P.z-R.oz>1.4&&!k.gone)P.z=R.oz+1.05;}}
function cp9Tick(dt){if(!CP9.ld&&(cp3S().trip||cp3S().q.ch8_train)){CP9.ld=1;try{n9nLoad();}catch(e){}}   // the cars' own pictures, asked for while you're still on the platform
  // the old story's locked doors, across the sleeper and at the end of the observation car, stand open in this one
  if(cp9On()&&!CP9.open){CP9.open=1;for(const k of ['S.B','O.L']){const D=N9N.doors[k];if(D){D.open=true;D.locked=D.bolted=false;n9nDoorRect(D);}}}
  if(!cp9On()){CP9.room=null;CP9.key='';CP9.f={};return;}cp9Folk(dt);cp9It(dt);cp9Nook(dt);}
// ---- how it looks
function cp9Draw(D,t){if(!cp9On())return;const R=ROOMS[S.room],Lm=cp9Lamps();
  CP9_LX.forEach((x,i)=>D.push({z:R.oz+.02,mind:1,draw(){const X=Math.round(sx(R.ox+x)),Y=Math.round(sz(R.oz))-52,r=(a,b,w,h,c)=>{ctx2.fillStyle=c;ctx2.fillRect(X+a,Y+b,w,h);};r(-3,6,6,2,'#6a4a1c');r(-1,4,2,3,'#a87c30');r(-4,-6,8,10,'#2a1a0c');r(-3,-5,6,8,Lm[i]?'#ffe6a0':'#4a4238');if(Lm[i])r(-1,-3,2,5,'#fffbe0');r(-3,-8,6,2,'#a87c30');}}));
  for(const id in CP9.f){const f=CP9.f[id];if(f.r===S.room)cp8Person(D,id,R.ox+f.x,R.oz+f.z,f.dir,f.v,f.w);}
  const I=CP9.it,im=I&&cp8Pic('it');if(I&&im&&(CP9.sees||I.sit)){const px=cp9Lx(),c=I.sit?3:Math.abs(I.x-px)<1.2?0:I.x>px?1:2;D.push({z:R.oz+I.z,mind:1,draw(){const X=Math.round(sx(R.ox+I.x)),Y=Math.round(sz(R.oz+I.z));shadow(X,Y,11);ctx2.drawImage(im,c*64,0,64,112,X-32,Y-108,64,112);if(I.corn){ctx2.fillStyle='#d8c890';ctx2.fillRect(X-9,Y+7,18,5);ctx2.fillStyle='#e8b83a';ctx2.fillRect(X-6,Y+5,12,4);ctx2.fillStyle='#fbe07a';ctx2.fillRect(X-5,Y+5,8,1);ctx2.fillStyle='#6a8a3a';ctx2.fillRect(X+5,Y+4,5,3);}}});}
  const c=cp9Curtain();if(c&&CP9.shut)D.push({z:R.oz+1.3,mind:1,draw(){const sw=c[1]===true?Math.round(Math.max(0,Math.sin(t*1.5))*3):0,X=Math.round(sx(R.ox+c[0])),Y=Math.round(sz(R.oz+1.3));ctx2.fillStyle='#1a0c0e';ctx2.fillRect(X-32,Y-78,64,4);ctx2.fillStyle='#b08a3c';ctx2.fillRect(X-32,Y-78,64,2);for(let i=0;i<15;i++){const b=i>4&&i<11?sw:0,q=['#5a1f28','#702a34','#843642','#702a34'][i%4];ctx2.fillStyle=q;ctx2.fillRect(X-30+i*4,Y-74,4,74+b);}ctx2.fillStyle='#3a1218';ctx2.fillRect(X-30,Y-2,60,2);}});
  const k=CP9.rk;if(k&&k.x>.8&&k.x<17.2)cp8Person(D,'rook',R.ox+k.x,R.oz+1.9,'W',1,17.2-k.x);}
// ---- by day: the cars in daylight, and what goes by in the glass, a different country every day (ch9_window's six pictures)
function cp9View(M,h,d,t){let c=CP9.sc;if(!c)c=CP9.sc=document.createElement('canvas');if(c.width!==M.W||c.height!==M.H){c.width=M.W;c.height=M.H;}const g=c.getContext('2d'),Q=n9yRgb,mix=n9yMix,hz=M.hz,H=M.H;let [top,hor,far,near,gr]=n9ySky(h);
  if(d===3||d===5){top=mix(top,[150,156,162],.6);hor=mix(hor,[176,180,180],.6);}if(d===6){top=mix(top,[120,112,116],.45);hor=mix(hor,[190,170,150],.5);gr=[26,24,26];far=[52,48,52];}if(d===2)gr=mix(gr,[150,116,54],.6);if(d===5)gr=mix(gr,[70,78,66],.6);if(d===1)gr=mix(gr,[40,54,66],.75);
  g.globalCompositeOperation='source-over';g.globalAlpha=1;const sk=g.createLinearGradient(0,0,0,hz);sk.addColorStop(0,Q(top));sk.addColorStop(1,Q(hor));g.fillStyle=sk;g.fillRect(0,0,M.W,hz);g.fillStyle=Q(gr);g.fillRect(0,hz,M.W,H-hz);
  const s1=t*3,s2=t*15,s3=t*70,N=n9yNoise,R=n9yHash,m=(a,b)=>((a%b)+b)%b;
  for(const x of M.cols){const fx=(x+s1)/40,mx=x+s2,r=(y,k,q)=>{g.fillStyle=Q(q);g.fillRect(x,Math.round(y),1,Math.max(1,Math.round(k)));};
    const f=d===3?14+N(fx)*8:d===1?9+N(fx)*7+N(fx*3)*3:d===2||d===5||d===6?1+N(fx*2)*2:3+N(fx)*5;r(hz-f,f,far);
    if(d===1){r(hz+1,2+N(mx/30)*3,mix(far,[20,28,38],.5));const b=m(mx,190);if(b<44){r(hz-3,1,[70,52,40]);if(b%11<1)r(hz-3,9,[70,52,40]);}}                         // the gorge, and a bridge a long way down it
    else if(d===2){const k=5+N(mx/6)*3;r(hz-k+2,k+3,mix(near,[176,136,58],.75));if(m(Math.floor(mx),4)===0)r(hz-k,2,[222,186,104]);}                             // corn
    else if(d===3){const k=10+N(mx/22)*12+N(mx/5)*3;r(hz-k+4,k+H-hz,mix([88,84,84],[60,58,62],N(mx/7)));if(m(mx,210)<9){r(hz-5,7,[74,54,38]);if(m(mx,210)<3)r(hz-9,4,[40,38,40]);}}   // cut rock, and a hut
    else if(d===4){const q=Math.floor(mx/17),p=m(mx,17),k=6+R(q)*7;if(p<13){r(hz-k-(p<7?p:12-p)*.6,k+2+(p<7?p:12-p)*.6,mix(near,[92,76,70],.55));if(p>4&&p<8){g.fillStyle='#ffd98a';g.fillRect(x,Math.round(hz-k*.55),1,2);}}}        // a town with every lamp lit, at noon
    else if(d===5){if(m(mx,3)<1)r(hz-2-N(mx/4)*2,3,mix(near,[104,108,72],.5));const p=m(mx,26);if(p<1.6)r(hz-6,9,[64,54,44]);else if(p<5)r(hz-6,2,[176,52,44]);r(hz+3,1,[108,92,70]);}                       // bog, boards, a rag on every post
    else if(d===6){r(hz-1-N(mx/9)*2,3,[18,16,18]);if(m(mx,37)<1.4)r(hz-6-R(Math.floor(mx/37))*5,8,[16,14,16]);}
    else{const p=m(mx,9),k=9+R(Math.floor(mx/9))*8;if(p<2)r(hz-k,k+4,mix(near,[90,88,92],.4));}                                                                       // bare trees
    if(d<5){const pp=m(x+s3,150);if(pp<2)r(0,H,mix(near,[20,16,14],.6));r(hz-20+Math.sin(pp/150*Math.PI)*4,1,mix(near,[20,16,14],.4));}}
  if(d===6)for(let i=0;i<9;i++){const X=m(i*M.W/9+i*i*5-s1*1.6,M.W);for(let y=0;y<hz;y+=2){g.fillStyle=`rgba(206,204,206,${.55*(y/hz)+.12})`;g.fillRect(Math.round(X+Math.sin(y*.12+i+t*.6)*(hz-y)*.04),y,2,2);}}   // nine smokes, going straight up
  if(d===3||d===5){g.fillStyle=d===3?'rgba(200,210,230,.35)':'rgba(206,212,206,.3)';if(d===3)for(let i=0;i<60;i++)g.fillRect(Math.floor(R(i+Math.floor(t*12))*M.W),Math.floor(R(i*3.1+Math.floor(t*12))*H),1,3);else for(let y=hz-7;y<hz+6;y+=3)g.fillRect(0,y,M.W,2);}
  g.globalCompositeOperation='destination-in';g.drawImage(M.mask,0,0);g.globalCompositeOperation='source-over';return c;}
function cp9Daylight(){const h=S.hour,v=cp9Day()%1?0:n9yDayK(h);if(v<=0)return;const R=ROOMS[S.room],key=R.shell||'room_'+S.room,m=SPR[key];if(!m)return;const X=Math.round(sx(R.ox))-m.side,Y=Math.round(sz(R.oz))-m.top,dm=SPR[key+'_day'],im=IMG[dm?dm.src:'mem:'+key+'_day'],da=v*clamp((18-h)/.4,0,1);
  if(im&&im.width&&da>0){ctx2.globalAlpha=da;ctx2.drawImage(im,X,Y);}const M=n9yMask(key);if(M&&M.cols&&M.cols.length){ctx2.globalAlpha=v*.94;ctx2.drawImage(cp9View(M,h,Math.floor(cp9Day()),performance.now()/1000),X,Y);}ctx2.globalAlpha=1;}
// the dark: by night whatever a lamp or your own small light doesn't reach, and, when something's aboard with you, whatever's at your back
function cp9Dark(){if(!cp9On()||cp9Day()%1===0)return;const R=ROOMS[S.room],Lm=cp9Lamps(),w=Math.ceil(VW/2),h=Math.ceil(VH/2);let c=CP9.cv;if(!c||c.width!==w||c.height!==h){c=CP9.cv=document.createElement('canvas');c.width=w;c.height=h;}const g=c.getContext('2d');
  g.globalCompositeOperation='source-over';g.globalAlpha=1;g.clearRect(0,0,w,h);const all=Lm.every(v=>v);g.fillStyle=`rgba(5,5,12,${all?.42:.93})`;g.fillRect(0,0,w,h);g.globalCompositeOperation='destination-out';
  const hole=(X,Y,q,a)=>{const G=g.createRadialGradient(X/2,Y/2,q*.1,X/2,Y/2,q/2);G.addColorStop(0,`rgba(0,0,0,${a})`);G.addColorStop(.6,`rgba(0,0,0,${a*.7})`);G.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=G;g.fillRect(X/2-q/2,Y/2-q/2,q,q);};
  const I=CP9.it,look=I&&P.fx;if(I&&I.go){g.globalCompositeOperation='source-over';const X=sx(P.x)/2,s=P.fx?-Math.sign(P.fx):0;if(s){const G=g.createLinearGradient(X+s*14,0,X+s*44,0);G.addColorStop(0,'rgba(5,5,12,0)');G.addColorStop(1,'rgba(5,5,12,.94)');g.fillStyle=G;s>0?g.fillRect(X+14,0,w,h):g.fillRect(0,0,Math.max(0,X-14),h);}g.globalCompositeOperation='destination-out';}
  CP9_LX.forEach((x,i)=>{if(Lm[i])hole(sx(R.ox+x),sz(R.oz)-10,118,1);});hole(sx(P.x),sz(P.z)-22,64,1);if(look)for(let i=1;i<6;i++)hole(sx(P.x+P.fx*i*1.25),sz(P.z)-26,70+i*12,.5);if(I&&I.sit)hole(sx(R.ox+I.x),sz(R.oz+I.z)-30,80,.75);if(CP9.rk&&!CP9.rk.gone)hole(sx(R.ox+CP9.rk.x),sz(R.oz+1.9)-26,96,1);
  ctx2.drawImage(c,0,0,w*2,h*2);}
// what somebody aboard says today, if you stop by them
const cp9Say=id=>{const o=cp3D()&&cp3D().o&&cp3D().o[id];return o&&(o.find(r=>r[0]==='d'+Math.floor(cp9Day()))||null);};

if(V3.on){
  {const _u=update;update=function(dt){const r=_u.apply(this,arguments);if(S.mode==='play'&&cp7On())try{cp9Tick(dt);}catch(e){if(!CP9.err){CP9.err=1;console.error('chap9',e);}}return r;};}
  {const _d=lifeDrawables;lifeDrawables=function(D,t){_d.apply(this,arguments);if(S.mode==='title'||!cp7On()||CUT3.cur)return;cp9Draw(D,t);};}
  {const _g=interiorGround;interiorGround=function(){const r=_g.apply(this,arguments);if(cp9On())try{cp9Daylight();}catch(e){if(!CP9.derr){CP9.derr=1;console.error('chap9 daylight',e);}}return r;};}
  {const _i=interiorLight;interiorLight=function(L){_i.apply(this,arguments);if(!cp9On())return;const R=ROOMS[S.room],t=performance.now()/1000;cp9Lamps().forEach((v,i)=>{if(!v)return;const X=sx(R.ox+CP9_LX[i]),Y=sz(R.oz)-54,a=.93+.07*Math.sin(t*7+i*2);glowAt(X,Y,20,[255,238,184],.95*L*a);glowAt(X,Y+50,150,[255,188,108],.7*L*a);});};}
  {const _m=mindScreen;mindScreen=function(){const r=_m.apply(this,arguments);if(S.mode!=='title'&&!CUT3.cur)cp9Dark();return r;};}
  // behind the curtain, the fifth night: not till he's gone by
  {const _t=cp3Touch;cp3Touch=function(q,p,k){const st=cp3S().q[q.id];if(q.id==='ch9_night_5'&&st&&st.i===5&&st.n===1&&!(CP9.rk&&CP9.rk.gone)){st3Say('Not yet. Click.',1.4);return;}return _t.apply(this,arguments);};}
  for(const id in CP8_NAME)st3Use({at:()=>{const f=CP9.f[id];return f&&f.r===S.room&&ROOMS[S.room]?{x:ROOMS[S.room].ox+f.x,z:ROOMS[S.room].oz+f.z}:null;},r:1,on:()=>cp9On()&&!CP3.busy&&!!CP9.f[id]&&CP9.f[id].r===S.room&&CP9.f[id].v<.05&&cp9Day()%1===0&&!!cp9Say(id),label:()=>'Talk',act(){const r=cp9Say(id);if(r)cp3Say(cp3Rows([[id,r[1],r[2]]]));}});
  window.__cp9={X:CP9,want:cp9Want,step:cp9Step};}
