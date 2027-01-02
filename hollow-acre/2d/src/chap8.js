/* ================= chapter 8, Marrow Halt by night. Which lamps are lit is ch8_the_wait's own step and touches; what's here is what they look like, how long a
   dipping one lasts (twenty seconds, twice that on the easy Fear setting), what's standing where a lamp has gone out, and the train.
   A lamp left too long only goes out: the touch lights it again. The red one left out, and the train goes by: "Same time tomorrow." ================= */
const CP8={t:0,key:'',hol:null,off:0,cat:0,tr:null,busy:0,im:{}};
const cp8M=()=>PLACE_MARKS.marrow_halt,cp8At=()=>{const m=cp8M(),p=m.platform,l=m.line;return [[p[0]-4,p[1]],[p[0]-2,p[1]],[p[0],p[1]],[p[0]+2,p[1]],[p[0]+3,p[1]+2.6],[l[0]-2,l[1]+5.2]].map(([x,z],i)=>[x+(i===4?.5:0),z-.55]);};
const cp8Near=()=>!S.room&&Math.hypot(P.x-298,P.z+62)<44,cp8Long=()=>cp7Easy()?40:20;
function cp8St(){const q=cp7Q('ch8_the_wait'),r={lit:[0,0,0,0,0,0],red:0,arm:0,ev:[],q};if(cp7Did('ch8_the_wait')){if(!cp7Did('ch8_train')){r.lit=[1,1,1,1,1,1];r.red=r.arm=1;}return r;}
  if(!q||q.i<1)return r;if(q.i===1)r.lit=r.lit.map((_,i)=>q.m>>i&1);else{r.lit=[1,1,1,1,1,1];r.red=q.i>2?1:0;r.arm=q.i>7?1:0;}
  if(q.i===4&&q.n<1)r.ev=[5];if(q.i===6)r.ev=[5,4].filter((_,k)=>!(q.m>>k&1));if(q.i===8)r.ev=q.n<1?[5,'r']:['r'];return r;}
// how bright a dipping lamp is: low, and up, low, and up; then out
const cp8Dip=(t,o)=>{const T=cp8Long()+(o||0);return t>T?0:(.3+.5*Math.abs(Math.sin(t*1.7)))*clamp((T-t)/3,.35,1);};
function cp8Lv(s){const L=s.lit.slice();let red=s.red;for(const e of s.ev){if(e==='r')red=s.ev.length>1?.8:cp8Dip(CP8.t,0);else L[e]=cp8Dip(CP8.t,e===4?6:0);}return {L,red};}
function cp8Tick(dt){if(!cp8Near())return;const s=cp8St(),k=s.q?s.q.i+':'+s.ev.join():'';if(k!==CP8.key){CP8.key=k;CP8.t=0;CP8.said=0;if(s.ev.length&&A.ok)A.hiss(.5,.04,'lowpass',500);}
  if(!s.ev.length||!s.q){CP8.hol=null;}else if(!CP3.busy&&!TK3.on){CP8.t+=dt;const out=s.ev[0]!=='r'&&CP8.t>cp8Long();if(out&&!CP8.said){CP8.said=1;st3Say('It’s gone out. Light it again.',2.4);A.ok&&A.tone(70,1.4,'sine',.07,{slide:50,verb:true});}
    const a=out&&cp8At()[s.ev[0]];if(!a)CP8.hol=null;else if(!CP8.hol&&!kp3Vis(a[0]+.1,a[1]+.5))CP8.hol={x:a[0]+.1,z:a[1]+.5};
    if(s.ev[0]==='r'&&s.q.i===8&&!cp7Easy()&&CP8.t>cp8Long()+22){cp8Miss();return;}}
  // off the lit end of it, and still going
  if(s.q&&s.q.i>=3&&!CP3.busy&&!TK3.on){const lv=cp8Lv(s).L,m=cp8M();let d=Math.hypot(P.x-m.box[0],P.z-m.box[1])*1.4;cp8At().forEach((a,i)=>{if(lv[i]>.05)d=Math.min(d,Math.hypot(a[0]-P.x,a[1]-P.z));});
    if(d>9){CP8.off+=dt;if(CP8.off>.8&&CP8.off-dt<=.8)st3Say('That’s the end of the light.',2.4);if(CP8.off>2.6&&CP8.off-dt<=2.6)cp7Ash(1);if(CP8.off>5)cp8Bench();}else CP8.off=0;}}
function cp8Dark(f,ms){if(CP8.busy)return;CP8.busy=1;S.mode='trans';fade(1);setTimeout(()=>{CP8.busy=0;CP8.off=0;CP8.t=0;CP8.hol=null;S.room=null;P.anim=null;S.mode='play';f();CP3.gt=0;fade(0);try{updateHud();saveGame(true);}catch(e){}},ms||1500);}
function cp8Bench(){if(A.ok){A.hiss(1.4,.2,'bandpass',1500,{q:.8});}cp8Dark(()=>{const v=cp8M().view;P.x=v[0];P.z=v[1];P.dir='S';P.fx=0;P.fz=1;setTimeout(()=>st3Say('You’re on the bench, under Dunn’s coat. He’s down the far end, seeing to the lamps.',4),500);});}
function cp8Miss(){cp8Dark(()=>{const s=cp3S(),st=s.q.ch8_the_wait,g=st3At('farm_lane','gate');S.hour=23;newDay('');S.hour=8;P.x=g.x;P.z=g.z;P.dir='S';if(st){Object.assign(st,{i:0,n:0,m:0,d:S.day});if(bn3InBag('I:red_pane')<1)cp3Give({'I:red_pane':1});}
    setTimeout(()=>st3Say('It went through. It was thirty seconds long, and lit from end to end, and nobody looked out. “Same time tomorrow,” says Dunn.',6),700);},2200);}
// ---- the halt: six lamps, the signal, and the No. 9 when it's in
const cp8Rail=z=>{let b=304,bd=1e9;for(const [k,L] of T3.ways)if(k==='rail')for(let i=0;i+1<L.length;i++){const [a,c]=L[i],[e,f]=L[i+1];if((c-z)*(f-z)>0||c===f)continue;const x=a+(e-a)*(z-c)/(f-c);if(Math.abs(x-303)<bd){bd=Math.abs(x-303);b=x;}}return b;};
// Dunn's car, at your gate, with its lamps on: put there while the road's out of sight, and gone once you've been driven off in it
function cp8Car(D){const q=cp7Q('ch8_the_wait'),g=PLACE_MARKS.farm_lane.gate,x=g[0]+3.6,z=g[1]+2.9,on=!!q&&q.i===0&&S.hour>=18.4;if(!on||S.room){if(!on)CP8.car=0;if(!on)return;}if(!CP8.car&&(S.room||!onScreen(x,z,130)))CP8.car=1;if(CP8.car&&!S.room&&onScreen(x,z,130))D.push({z:z+.5,mind:1,draw(){const X=Math.round(sx(x)),Y=Math.round(sz(z));const im=CP8.im.car;if(!im){CP8.im.car=new Image();CP8.im.car.src='spr/v3/ch8/dunn_car.png?b='+BUILD_ID;}else if(im.width){shadow(X,Y,58);ctx2.drawImage(im,X-67,Y-60);}}});}
function cp8Draw(D,t){cp8Car(D);if(!cp8Near())return;const s=cp8St(),v=cp8Lv(s),A6=cp8At(),done=cp7Did('ch8_lever');
  A6.forEach(([x,z],i)=>{if(!onScreen(x,z-1.4,90))return;D.push({z,mind:1,draw(){const X=sx(x),Y=sz(z);shadow(X,Y,6);drawSpr('v3_lamp_post',X,Y);if(v.L[i]>0)drawSpr('v3_lamp_post_lit',X,Y,null,null,0,{alpha:clamp(v.L[i]*1.3,0,1)});}});});
  const m=cp8M(),gx=m.line[0]-.9,gz=m.line[1]+4.6;if(onScreen(gx,gz-2.4,150))D.push({z:gz,mind:1,draw(){const X=Math.round(sx(gx)),Y=Math.round(sz(gz)),r=(x,y,w,h,c)=>{ctx2.fillStyle=c;ctx2.fillRect(X-x-w,Y+y,w,h);},up=s.arm||done&&!s.q&&!cp7Did('ch8_the_wait');shadow(X,Y,9);
      r(-6,-4,13,4,'#17130f');r(-5,-4,11,3,'#4a4640');r(-3,-150,7,147,'#17130f');r(-2,-149,5,145,'#d8d2c0');r(1,-149,2,145,'#a39c8c');for(let i=0;i<4;i++)r(-2,-40-i*32,5,10,i&1?'#d8d2c0':'#4a4640');
      r(8,-126,2,124,'#26221c');r(16,-126,2,124,'#26221c');for(let i=0;i<11;i++)r(8,-120+i*11,10,2,'#5a544a');r(3,-126,14,3,'#26221c');r(-4,-153,9,3,'#17130f');r(-1,-157,3,4,'#8a2a20');
      ctx2.save();ctx2.translate(X+2,Y-140);ctx2.scale(-1,1);ctx2.rotate(up?0:-.62);for(const [x,y,w,h,c] of [[-34,-5,36,10,'#17130f'],[-33,-4,34,8,'#b03a28'],[-33,-4,34,2,'#d45a40'],[-27,-4,4,8,'#ece4d2']]){ctx2.fillStyle=c;ctx2.fillRect(x,y,w,h);}ctx2.restore();
      r(4,-134,9,12,'#17130f');r(5,-133,7,10,v.red>0?`rgb(${Math.round(90+165*Math.min(1,v.red*1.2))},${Math.round(20+50*v.red)},${Math.round(16+30*v.red)})`:'#2c2824');}});
  // it, standing where a lamp's light would have been, its back to the rail
  const H=CP8.hol,al=H&&CRT3.on.hollow?kp3Fov(H.x,H.z):0;if(H&&al>0&&onScreen(H.x,H.z-2,110)){const [r,c]=crt3Post('fW',0),cv=crt3Cut('hollow',96,176,c,r);if(cv)D.push({z:H.z,mind:1,draw(){const X=Math.round(sx(H.x)),Y=Math.round(sz(H.z));ctx2.globalAlpha=al;shadow(X,Y,9);ctx2.drawImage(cv,X-48,Y-171);ctx2.globalAlpha=1;}});}
  cp8Train(D,t);  const T=CP8.tr;if(T&&T.rk&&!S.room&&!cp7Did('ch8_train')){T.rx=T.rx===undefined?0:Math.min(1,T.rx+.02);cp8Person(D,'rook',cp8Rail(-60)-1.35-T.rx*.55,-59.95,'W',T.rx<1?1:0,T.rx*.6);}}
// the No. 9, from above and to one side: roofs going by, and its windows' light along the platform
const CP8_CAR=19;
function cp8TrainSt(dt){const q=cp7Q('ch8_train');if(!q||!cp8Near()&&q.i<1){CP8.tr=null;return;}let T=CP8.tr;if(q.i>=1){if(!T)T=CP8.tr={f:80,v:0,rk:1};T.v=0;T.rk=1;return;}
  const e=CP3.cur,L=TK3.on&&e&&e.q.id==='ch8_train'?String((TK3.q[TK3.i]||{}).t||''):'';
  if(!T){if(/^It comes round/.test(L))CP8.tr={f:-34,v:26,want:26,rk:0};return;}
  if(/^Wheels, going by/.test(L))T.want=7;else if(/^It’s stopped/.test(L))T.want=0;else if(/^A man gets down|Marrow Halt/.test(L)){T.want=0;T.rk=1;}
  T.v+=clamp(T.want-T.v,-14*dt,14*dt);if(!T.want&&T.v<.4)T.v=0;T.f+=T.v*dt;if((T.snd=(T.snd||0)-dt*T.v)<=0&&T.v>.5){T.snd=5;if(A.ok){A.hiss(.12,.1,'lowpass',420);A.tone(62,.12,'square',.05,{slide:44});}}}
function cp8Train(D,t){const T=CP8.tr;if(!T)return;const z0=P.z-VH/PPM,z1=P.z+VH/PPM,front=-60+T.f;D.push({z:-58,mind:1,draw(){const R=(x,y,w,h,c)=>{ctx2.fillStyle=c;ctx2.fillRect(Math.round(x),Math.round(y),Math.round(w),Math.round(h));};
    for(let k=0;k<12;k++){const b=front-k*CP8_CAR,a=b-CP8_CAR+.7;if(b<z0-2||a>z1+4)continue;const X=sx(cp8Rail((Math.max(a,z0)+Math.min(b,z1))/2)),Y=sz(a)-58,h=(b-a)*PPM;R(X-40,Y,80,h+58,'#0a0c0c');R(X-38,Y+2,76,h-4,k?'#1c2a22':'#191b1e');R(X-38,Y+2,12,h-4,k?'#26382c':'#24272b');R(X-20,Y+6,40,h-12,k?'#223228':'#1e2124');R(X-14,Y+6,5,h-12,'#33483a');R(X+22,Y+2,16,h-4,'#121a16');
      for(let i=0;i<h/64-1;i++){R(X-20,Y+24+i*64,40,2,'#121a16');R(X-7,Y+44+i*64,14,8,'#0e1311');R(X-6,Y+45+i*64,12,3,'#3c5244');}R(X-40,Y+h,80,58,'#0c0f0e');R(X-36,Y+h+4,72,52,k?'#1a261f':'#141618');if(k){for(const q of [-26,12]){R(X+q,Y+h+12,15,18,'#0a0c0c');R(X+q+1,Y+h+13,13,16,'#ffd68a');}R(X-7,Y+h+10,14,44,'#0a0c0c');}}}});}
function cp8Pool(L){const T=CP8.tr;if(!T)return;const front=-60+T.f;for(let k=1;k<8;k++)for(let i=0;i<5;i++){const z=front-k*CP8_CAR+2.6+i*3.5;if(!onScreen(303,z,200))continue;const X=sx(cp8Rail(z))-52;glowAt(X,sz(z)-6,54,[255,208,130],.5*L);}
  if(T.rk){const X=sx(cp8Rail(-59.6))-50;glowAt(X,sz(-59.6)-20,90,[255,220,150],.8*L);}}
// the train's people, drawn from their own sheets: a real one in people3.js as soon as it's there, until then spr/v3/train/<id>.png (tools/v3/train_standins.py)
const CP8_NAME={rook:'Mr. Rook',emmanuel:'Emmanuel',hester:'Hester',jean:'Jean',winifred:'Winifred',rand:'Mrs. Rand',thrale:'Miss Thrale',lyman:'Mr. Lyman',horace:'Horace',stroud:'Mr. Stroud',bellweather:'Mr. Bellweather',gedge:'Mr. Gedge',hargis:'Mr. Hargis',fell:'Mr. Fell',bastien:'Bastien'};
const cp8Pic=id=>{const k=id==='it'?id:typeof PEOPLE3!=='undefined'&&PEOPLE3[id]?'people/'+id:id;let i=CP8.im[k];if(!i){i=CP8.im[k]=new Image();i.src='spr/v3/'+(k===id?'train/':'')+k+'.png?b='+BUILD_ID;}return i.complete&&i.width?i:null;};
const CP8_ROW={N:0,W:1,S:2,E:3};
function cp8Person(D,id,x,z,dir,v,w,room){const im=cp8Pic(id),p=typeof PEOPLE3!=='undefined'&&PEOPLE3[id];if(!im)return;D.push({z,mind:1,draw(){const X=Math.round(sx(x)),Y=Math.round(sz(z)),mv=v>.05,t=performance.now()/1000,q=(t*.9+id.length)%5,k=!mv&&p&&p.clips&&p.clips.scrub&&t%7<5&&Math.hypot(P.x-x,P.z-z)>1.6&&p.clips.scrub[dir],   // at her brush, until you stand by her
    r=k?k[0]:CP8_ROW[dir]+(mv?0:4),f=k?Math.floor(t/.35)%2:mv?1+Math.floor(w*(p?pe3Fpm(p,dir):PPM/6))%8:q<4.8?Math.floor(q*.8)%3:3;shadow(X,Y,8);ctx2.drawImage(im,f*48,r*64,48,64,X-24,Y-60,48,64);}});}

if(V3.on){
  {const _u=update;update=function(dt){const r=_u.apply(this,arguments);if(S.mode==='play'&&cp7On())try{cp8Tick(dt);}catch(e){if(!CP8.err){CP8.err=1;console.error('chap8',e);}}return r;};}
  {let last=0;const _d=lifeDrawables;lifeDrawables=function(D,t){_d.apply(this,arguments);if(S.mode==='title'||!cp7On()||CUT3.cur)return;const n=performance.now(),dt=Math.min(.06,(n-last)/1000);last=n;cp8TrainSt(dt);cp8Draw(D,t);};}
  {const _l=lifeLight;lifeLight=function(t,L){_l.apply(this,arguments);if(cp7On()&&CP8.car&&!S.room){const g=PLACE_MARKS.farm_lane.gate,X=sx(g[0]+3.6),Y=sz(g[1]+2.9);if(onScreen(g[0]+3.6,g[1]+2.9,260))for(const [a,b,c] of [[-66,26,.95],[-120,90,.7],[-190,110,.4]])glowAt(X+a,Y-16,b,[255,232,176],c*L);}if(!cp7On()||!cp8Near())return;const s=cp8St(),v=cp8Lv(s);cp8At().forEach(([x,z],i)=>{const a=v.L[i]*(.93+.07*Math.sin(t*8+i));if(a>0&&onScreen(x,z,160)){glowAt(sx(x),sz(z)-72,34,[255,226,160],.95*L*a);glowAt(sx(x),sz(z)-30,150,[255,186,104],.75*L*a);}});
      const m=cp8M(),X=sx(m.line[0]-.9)-8,Y=sz(m.line[1]+4.6);if(v.red>0){glowAt(X,Y-128,40,[255,70,50],.95*L*v.red);glowAt(X,Y-40,190,[220,40,30],.5*L*v.red);}
      if(s.ev.length&&!CP8.hol){const a=.55+.1*Math.sin(t*3);glowAt(X+120,Y-70,46,[255,214,120],a*L*.6);glowAt(X+120,Y-70,12,[255,236,180],a*L);}cp8Pool(L);};}
  {const _w=tk3Who;tk3Who=function(id){return CP8_NAME[id]&&!npcById(id)?CP8_NAME[id]:_w.apply(this,arguments);};}
  // the halt's two dead lamps of the old map make way for the six
  setTimeout(()=>{for(const l of lamps)if(l.dead&&l.e&&Math.hypot(l.x-298,l.z+60)<9)l.e.hide=true;},0);
  window.__cp8={X:CP8,st:cp8St};}
