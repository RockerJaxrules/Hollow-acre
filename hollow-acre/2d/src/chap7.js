/* ================= chapters 7 to 9: what a table of touches can't do by itself, behind ?v3=1 (docs/script/CH07.q.json and on, NEEDS.md §4).
   chap3.js plays the tables; this file adds to three of them.
   Chapter 7, Old Marrow. cp7Mode() says what the plateau is doing:
     'play'  ch7_fog's second and third steps: the fog comes in thick for ten seconds and thins for six. A lit fire's four paces of clear air for good.
             Thick, the Hollow may change its doorway, and only then, and never where any of it could be seen. Out in the open too long, it finds you:
             white, a rush of straw, and you wake at Maud's with the fires you lit still lit. Which fires are lit is the step's own touches (st.m), so a save keeps them.
     'hold'  from the ninth fire till the stone's read: white all round the fires, and nothing can reach you.
   cp7Lines watches the words of ch7_26_covenant: a step on the ash for every line of the stone, and what stands at the edge of the light after the last three.
   Nothing here is drawn moving but fire, smoke, fog and Maud. ================= */
const CP7={mode:'',k:0,ph:'',t:0,d:0,R:8,hol:null,open:0,gl:null,wh:0,hit:0,pin:0,cv:null,tile:null,line:'',cs:'',run:null,say:{},fl:0,art:new Map(),n:0};
const CP7_C=[18,-243.6];   // the old stone
// the nine hearths, a touch in front of each: eight round the stone, and Josiah's, the last
const CP7_H=[[-19.56,2.4],[-9.3,10.1],[4.2,11.5],[15.8,7.4],[19.9,-1.9],[14.2,-10.3],[2.3,-13.7],[-9.8,-12.7]].map(([x,z])=>[CP7_C[0]+x,CP7_C[1]+z]).concat([[1.2,-249.5]]);
const cp7Fire=i=>i===8?[.4,-250.8]:[CP7_H[i][0]-.2,CP7_H[i][1]-.72];
const cp7Door=i=>i===8?[2.4,-248.2]:[CP7_H[i][0]+1.35,CP7_H[i][1]+1.25];
const cp7On=()=>S.mode!=='title'&&typeof cp3On==='function'&&cp3On()&&cp3Ch()>=2;
const cp7Q=id=>cp7On()&&cp3S().q[id]||null,cp7Did=id=>cp7On()&&!!cp3S().done[id];
const cp7Up=()=>!S.room&&Math.hypot(P.x-CP7_C[0],P.z-CP7_C[1])<60;
const cp7Easy=()=>typeof fearMode==='function'&&fearMode()!=='full';
// which of the nine are lit, as bits
function cp7Lit(){if(cp7Did('ch7_fog'))return 511;const q=cp7Q('ch7_fog');return !q?0:q.i===1?q.m&255:q.i>=2?255:0;}
const cp7Fires=()=>{const m=cp7Lit(),L=[];for(let i=0;i<9;i++)if(m>>i&1)L.push(cp7Fire(i));return L;};
const cp7Safe=(x,z,g)=>cp7Fires().some(f=>Math.hypot(f[0]-x,f[1]-z)<4.4+(g||0));
function cp7Mode(){if(!cp7On()||!cp7Up()||S.hour<5.9||S.hour>19.1)return '';const f=cp7Q('ch7_fog');if(f&&f.i>=1)return 'play';if(cp7Did('ch7_fog')&&!cp7Did('ch7_covenant')){const c=cp7Q('ch7_covenant');return !c||c.i<=1?'hold':'';}return '';}
// a thing said once in a farm's life
function cp7Say(k,t,n){const s=cp3S();if(s.seen['c7_'+k])return false;s.seen['c7_'+k]=S.day;st3Say(t,n||3);return true;}
const cp7Knock=(n,x)=>{if(!A.ok)return;const pan=clamp((x-P.x)/20,-1,1);for(let i=0;i<n;i++){A.tone(n===3?210:120,.12,'triangle',.09,{delay:i*.42,pan,verb:true,slide:n===3?150:70});A.hiss(.05,.05,'bandpass',n===3?1400:500,{delay:i*.42,pan,verb:true});}};
const cp7Ash=v=>{if(A.ok){A.hiss(.16,.09*(v||1),'bandpass',900,{q:.8});A.tone(74,.14,'sine',.08*(v||1),{slide:48});}};
// where it stands next: a doorway that isn't lit, isn't near you, and leaves you somewhere to go
function cp7Pick(){const m=cp7Lit(),q=cp7Q('ch7_fog'),L=[];for(let i=0;i<8;i++)if(!(m>>i&1))L.push(i);const far=i=>{const d=cp7Door(i);return Math.hypot(d[0]-P.x,d[1]-P.z);};
  if(!q||q.i>=2)return {x:CP7_C[0]+.2,z:CP7_C[1]+1.5,i:-1};
  const O=(L.length>1?L:[]).filter(i=>far(i)>5.5).sort((a,b)=>far(a)-far(b)).slice(0,3),i=O.length?O[Math.floor(Math.random()*O.length)]:8,d=cp7Door(i);return far(i)>5.5?{x:d[0],z:d[1],i}:null;}
const CP7_T={thin:6,in:1.7,thick:10,out:1.7};
function cp7Phase(p){CP7.ph=p;const e=cp7Easy();CP7.t=p==='thin'?(e?11:CP7_T.thin):p==='thick'?(e?7:CP7_T.thick):CP7_T[p];CP7.kn=0;
  if(p==='in'){CP7.n++;if(!cp7Say('in',cp7Lit()?'The falls have stopped. It’s coming in. Stand by a fire.':'The falls have stopped. It’s coming in, and you’ve no fire.',3))cp7Say('in2','The falls have stopped again.',2);}
  if(p==='thick'){CP7.open=0;CP7.hol=cp7Pick();}
  if(p==='out'){CP7.gl=null;A.ok&&A.hiss(1.8,.05,'lowpass',900,{a:1.2});cp7Say('out','There are the falls again. It’s thinning. Go.',2.6);}}
function cp7Tick(dt){const m=CP7.mode=cp7Mode();CP7.fl-=dt;
  const far=clamp((58-Math.hypot(P.x-CP7_C[0],P.z-CP7_C[1]))/12,0,1),want=m?far:0;CP7.k+=clamp(want-CP7.k,-dt*.5,dt*.4);
  if(m!=='play'){CP7.ph='';if(m==='hold'){CP7.d+=clamp(1-CP7.d,-dt,dt*.7);CP7.R+=clamp(3.4-CP7.R,-dt*5,dt*5);if(CP7.cs===''||CP7.cs==='read')CP7.hol=null;}else if(!TK3.on){CP7.hol=null;CP7.gl=null;CP7.cs='';}return;}
  CP7.cs='';if(!CP7.ph){CP7.d=.3;CP7.R=9;CP7.hol=cp7Pick();cp7Phase('thin');CP7.t=cp7Lit()?8:13;}
  CP7.t-=dt;const p=CP7.ph,thin=cp7Easy()?.5:.62;
  if(p==='thin'){CP7.d+=clamp(thin-CP7.d,-dt,dt*.3);CP7.R+=clamp(8.4-CP7.R,-dt*4,dt*4);if(CP7.t<=0)cp7Phase('in');}
  else if(p==='in'){const u=1-clamp(CP7.t/CP7_T.in,0,1);CP7.d=thin+(1-thin)*u;CP7.R=8.4-6*u;if(CP7.t<=0)cp7Phase('thick');}
  else if(p==='thick'){CP7.d=1;CP7.R=2.4;if(CP7.t<=0)cp7Phase('out');}
  else{const u=1-clamp(CP7.t/CP7_T.out,0,1);CP7.d=1-(1-thin)*u;CP7.R=2.4+6*u;if(CP7.t<=0)cp7Phase('thin');}
  // the falls: there while it's thin, and shut off a moment before it comes
  if((p==='thin'&&CP7.t>1.4||p==='out')&&CP7.fl<=0){CP7.fl=.9;A.ok&&A.hiss(1.3,.03,'lowpass',700,{a:.4,pan:.5});}
  // a knock in the white: three is Maud, from the stair. Two isn't
  if(p==='thick'&&!CP7.kn&&CP7.t<6.6){CP7.kn=1;if(CP7.n%3===2){cp7Knock(2,P.x-14);cp7Say('two','Two knocks, dull. That isn’t Maud.',2.6);}else{cp7Knock(3,CP7_C[0]);cp7Say('three','Three knocks, from the stair. That’s Maud.',2.6);}}
  const h=CP7.hol,hd=h?Math.hypot(h.x-P.x,h.z-P.z):99;
  if(p==='thin'&&h&&CP7.t<4.5&&hd<15&&onScreen(h.x,h.z-2,-20)&&cp7Say('see','Somebody’s standing in one of the doorways. It’s a coat.',3))A.ok&&A.tone(78,1.6,'sine',.05,{slide:62,verb:true});
  if(p!=='thick'&&hd<3.6){if((CP7.br=(CP7.br||0)-dt)<=0){CP7.br=2;A.ok&&SFX.breath&&SFX.breath(clamp((h.x-P.x)/4,-1,1));cp7Say('near','Not that one.',2);}fearAdd(dt*2,'dark');if(hd<1.45){cp7Caught();return;}}
  // out in it, with no fire by you
  if(p==='thick'&&!cp7Safe(P.x,P.z)){const o=CP7.open+=dt,none=!cp7Lit(),end=cp7Easy()?8.6:5.8;fearAdd(dt*1.5,'dark');const st=Math.floor((o-1.1)/1.15);
    if(o>1.1&&(!CP7.gl||CP7.gl.n!==st)){const a=CP7.gl?CP7.gl.a+(Math.random()-.5)*.5:-Math.PI/2+(Math.random()-.5)*2.4;CP7.gl={n:st,a,r:Math.max(none?4.4:2.9,5.6-st*.62),t:0};cp7Ash(.6+st*.12);cp7Say('ash','Something’s set down on the ash, out there. Then another.',2.6);}
    if(!none&&o>end)cp7Caught();}
  else if(p==='thick'){CP7.open=Math.max(0,CP7.open-dt*2);if(CP7.open<=0)CP7.gl=null;}
  if(CP7.gl)CP7.gl.t+=dt;}
// it got to you. Nothing's drawn of it: white, straw, and Maud's second bunk
function cp7Caught(){if(S.mode!=='play'||CP7.hit)return;CP7.hit=1;S.mode='scare';v3Tell('hollow',{phase:'caught'});CP7.wt=performance.now();try{navigator.vibrate&&navigator.vibrate([90,40,220]);}catch(e){}
  if(A.ok){A.hiss(1.4,.2,'bandpass',1500,{q:.8});A.tone(60,1.2,'sine',.12,{slide:34});}for(let i=0;i<34;i++)parts.push({x:P.x+(Math.random()-.5)*2.4,z:P.z+(Math.random()-.5),y:Math.random()*2.6,vx:(Math.random()-.5)*4,vz:(Math.random()-.5)*2,vy:1+Math.random()*2,t:0,life:1.1,col:i%3?'#b8944c':'#6a5530',size:2});
  setTimeout(()=>fade(1),700);setTimeout(()=>{const p=st3At('quarry','step');S.room=null;P.x=p.x+.9;P.z=p.z+.7;P.dir='S';P.fx=0;P.fz=1;P.anim=null;S.hour=Math.min(18.6,S.hour+1.5);S.energy=Math.max(S.energy,Math.round(S.energyMax*.6));CP7.hit=0;CP7.wt=0;CP7.ph='';CP7.k=0;CP7.hol=CP7.gl=null;CP3.gt=0;S.mode='play';fade(0);try{updateHud();saveGame(true);}catch(e){}
    setTimeout(()=>{if(S.mode==='play')st3Say(cp7Lit()?'You’re at Maud’s door, with straw in your collar. The fires you lit are still lit.':'You’re at Maud’s door, with straw in your collar.',4.4);},700);},2300);}

// ---------------------------------------------------------------- the stone, line by line: ch7_26_covenant, as it's said
const CP7_GR=[9.4,8.2,7.1,6.2,5.5,5];
function cp7Lines(dt){if(CP7.mode!=='hold'&&!CP7.cs)return;const L=TK3.on&&TK3.q[TK3.i],t=L&&(L.t||'')||'',e=CP3.cur,on=e&&e.q.id==='ch7_covenant';if(CP7.pin>0)CP7.pin-=dt;
  if(CP7.gl)CP7.gl.t+=dt;if(!on||t===CP7.line){cp7Run(dt);return;}CP7.line=t;
  const step=n=>{cp7Ash(.7+n*.08);CP7.gl={n,a:-Math.PI/2+(n%2?.5:-.42)-n*.04,r:CP7_GR[n],t:0,far:1};};
  if(/^The stone goes up/.test(t)){CP7.cs='read';step(0);}else if(CP7.cs==='read'&&/^IT HAD NO/.test(t))step(1);else if(CP7.cs==='read'&&/^IT SHALL/.test(t))step(2);else if(CP7.cs==='read'&&/^FOR THIS/.test(t))step(3);else if(CP7.cs==='read'&&/^AND EACH/.test(t))step(4);else if(/^Under that, turf/.test(t))step(5);
  else if(/very edge of the fire/.test(t))cp7Drift(()=>{CP7.cs='edge';CP7.gl=null;CP7.hol={x:CP7_C[0]+2.7,z:CP7_C[1]-3.1,i:-2,blue:1};});
  else if(/^A drift of white/.test(t)){cp7Ash(1);cp7Drift(()=>{CP7.hol={x:CP7_C[0]+3.3,z:CP7_C[1]-4.1,i:-2,blue:1};});}
  else if(/^The fog goes out/.test(t))cp7Drift(()=>{CP7.cs='gone';CP7.gl=CP7.hol=null;CP7.run={t:0};A.ok&&A.hiss(2.6,.05,'lowpass',900,{a:1.6,pan:.4});});
  cp7Run(dt);}
// a drift of white closes over the edge of the light and opens again; what changes, changes behind it
function cp7Drift(f){CP7.pin=1.7;setTimeout(()=>{if(CP7.pin>0||CP7.mode==='hold')f();},720);}
// Maud, running, while the words are still up and the world stands still for them
function cp7Run(dt){const r=CP7.run;if(!r)return;r.t+=dt;if(r.t<.9)return;const n=npcById('maud');if(!n){CP7.run=null;return;}const tx=CP7_C[0]+1.6,tz=CP7_C[1]+1.8;
  if(!r.on){r.on=1;st3Put('maud',tx+.8,P.z+VH*.44/PPM+2.4,'N',{});}const c=ST3.cast.maud;if(!c){CP7.run=null;return;}if(!TK3.on){c.go=[[tx,tz]];c.sp=3.4;CP7.run=null;return;}
  const dx=tx-c.x,dz=tz-c.z,d=Math.hypot(dx,dz),st=Math.min(d,4.4*dt);if(d<.06){c.dir=n.dir='W';n.clip='idle';CP7.run=null;return;}c.x+=dx/d*st;c.z+=dz/d*st;n.x=c.x;n.z=c.z;n.vis=true;n.loc='v3';c.dir=n.dir=dirOf(dx,dz);n.clip='walk';try{npcStride(n,st);}catch(e){}}

// ---------------------------------------------------------------- how it looks
function cp7Tile(){if(CP7.tile)return CP7.tile;const n=256,c=document.createElement('canvas');c.width=c.height=n;const g=c.getContext('2d');for(let i=0;i<90;i++){const x=hash(i,71)*n,y=hash(i,72)*n,r=18+hash(i,73)*46,a=.1+hash(i,74)*.16,l=hash(i,75)>.42;for(const ox of [-n,0,n])for(const oy of [-n,0,n]){if(x+ox+r<0||x+ox-r>n||y+oy+r<0||y+oy-r>n)continue;const q=g.createRadialGradient(x+ox,y+oy,0,x+ox,y+oy,r);q.addColorStop(0,l?`rgba(255,255,255,${a})`:`rgba(120,130,140,${a*.8})`);q.addColorStop(1,l?'rgba(255,255,255,0)':'rgba(120,130,140,0)');g.fillStyle=q;g.fillRect(x+ox-r,y+oy-r,r*2,r*2);}}return CP7.tile=c;}
const cp7Tone=()=>{const h=S.hour,A3=[[6,[176,182,196]],[8,[214,219,222]],[16,[216,219,218]],[17.6,[196,182,168]],[18.6,[132,126,138]],[19.4,[84,84,104]]];let a=A3[0],b=A3[A3.length-1];for(let i=0;i+1<A3.length;i++)if(h>=A3[i][0]&&h<=A3[i+1][0]){a=A3[i];b=A3[i+1];}const u=clamp((h-a[0])/Math.max(.01,b[0]-a[0]),0,1);return a[1].map((v,i)=>Math.round(v+(b[1][i]-v)*u));};
function cp7Fog(){const K=CP7.k*(CP7.cs==='gone'?0:1);CP7.kk=CP7.kk==null?K:CP7.kk+clamp(K-CP7.kk,-.012,.03);const k=CP7.kk;if(k<=.01||S.room)return;const w=Math.ceil(VW/2),h=Math.ceil(VH/2),t=performance.now()/1000;let c=CP7.cv;if(!c||c.width!==w||c.height!==h){c=CP7.cv=document.createElement('canvas');c.width=w;c.height=h;}
  const g=c.getContext('2d'),[r,gg,b]=cp7Tone();g.globalCompositeOperation='source-over';g.globalAlpha=1;g.clearRect(0,0,w,h);g.fillStyle=`rgb(${r},${gg},${b})`;g.fillRect(0,0,w,h);
  g.globalCompositeOperation='source-atop';const T=cp7Tile();for(const [sp,s,a] of [[9,1,.9],[-6,1.7,.7]]){const p=T.width*s,ox=((-(cam.px/2)+t*sp)%p+p)%p-p,oy=((-(cam.pz/2)+t*sp*.3)%p+p)%p-p;g.globalAlpha=a*(S.hour>17?.6:1);for(let x=ox;x<w;x+=p)for(let y=oy;y<h;y+=p)g.drawImage(T,x,y,p,p);}
  g.globalAlpha=1;g.globalCompositeOperation='destination-out';
  const hole=(x,z,R,a,up)=>{const X=sx(x)/2,Y=(sz(z)-(up||0))/2,q=R*PPM/2;if(X<-q||X>w+q||Y<-q||Y>h+q)return;const G=g.createRadialGradient(X,Y,q*.42,X,Y,q);G.addColorStop(0,`rgba(0,0,0,${a})`);G.addColorStop(.55,`rgba(0,0,0,${a*.72})`);G.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=G;g.fillRect(X-q,Y-q,q*2,q*2);};
  const pu=CP7.pin>0?1-CP7.pin/1.7:1,pin=CP7.pin>0?(pu<.4?1-pu/.4*.62:pu<.5?.38:.38+(pu-.5)/.5*.62):1,F=cp7Fires();
  hole(P.x,P.z,CP7.R*(CP7.mode==='hold'?Math.max(.62,pin):1),1,16);for(const f of F)hole(f[0],f[1],5+Math.sin(t*1.3+f[0])*.16,1,8);if(CP7.mode==='hold'||CP7.cs)hole(CP7_C[0],CP7_C[1]-1,6.6*pin,1,20);
  g.globalCompositeOperation='source-over';ctx2.save();ctx2.imageSmoothingEnabled=true;ctx2.globalAlpha=k*CP7.d;ctx2.drawImage(c,0,0,w*2,h*2);
  const blob=(X,Y,R,col,a)=>{if(a<=0||X<-R||X>VW+R||Y<-R||Y>VH+R)return;const G=ctx2.createRadialGradient(X,Y,0,X,Y,R);G.addColorStop(0,`rgba(${col},${a})`);G.addColorStop(.4,`rgba(${col},${a*.45})`);G.addColorStop(1,`rgba(${col},0)`);ctx2.fillStyle=G;ctx2.fillRect(X-R,Y-R,R*2,R*2);};ctx2.globalAlpha=k;
  // the fires through it, to walk by; its candle, a soft yellow hole in the white; and the smudge that's nearer each time
  for(const f of F)blob(sx(f[0]),sz(f[1])-10,150+Math.sin(t*7+f[1])*5,'255,176,92',.3);
  const H=CP7.hol,e=cp7Easy()?.6:1;if(H&&H.i>=-1&&CP7.mode==='play'){const v=clamp((1-CP7.d)/.36,0,1)*e;blob(sx(H.x),sz(H.z)-130,46,'255,214,110',.5*v);blob(sx(H.x),sz(H.z)-130,13,'255,240,180',.7*v);}
  const G=CP7.gl;if(G){const a=clamp(G.t*1.6,0,1)*e*(.86+.1*Math.sin(t*9)),x=(G.far?CP7_C[0]:P.x)+Math.cos(G.a)*G.r,z=(G.far?CP7_C[1]:P.z)+Math.sin(G.a)*G.r,R=G.far?20+(9.4-G.r)*7:26+(5.6-G.r)*9;blob(sx(x),sz(z)-96,R*2.2,'255,206,104',.42*a);blob(sx(x),sz(z)-96,R*.6,'255,238,176',.66*a);}
  ctx2.restore();}
function cp7White(){if(!CP7.wt)return;const u=(performance.now()-CP7.wt)/1000;ctx2.fillStyle=`rgba(236,238,238,${clamp(u*2.6,0,1)})`;ctx2.fillRect(0,0,VW,VH);}
// a small fire: laid crossways with a twist of newspaper, or lit
function cp7FireCv(lit,f){const k='f'+(lit?1:0)+f;let c=CP7.art.get(k);if(c)return c;c=document.createElement('canvas');c.width=26;c.height=28;const g=c.getContext('2d'),px=(x,y,w,h,q)=>{g.fillStyle=q;g.fillRect(x,y,w,h);};
  px(2,24,22,3,lit?'#4a4240':'#5a5450');px(4,23,18,1,lit?'#5e5450':'#6e6862');for(let i=0;i<12;i++)px(5+i,23-(i>>1),2,2,i%4===3?'#7a5232':'#5c3a22');for(let i=0;i<12;i++)px(19-i,23-(i>>1),2,2,i%4===1?'#8a6038':'#4a2e1a');px(6,21,14,2,'#6a4528');px(6,22,14,1,'#3a2416');
  if(!lit){px(10,17,6,4,'#d6cfbc');px(11,16,3,1,'#ece6d6');px(12,18,3,1,'#a49c8a');px(9,19,1,2,'#b8b09c');}
  else{for(let x=-6;x<=6;x++){const w=1-(x*x)/46,n=hash(x*7+f*31,f*13+5),H=Math.max(2,Math.round(w*(12+7*n)*(Math.abs(x)<3?1:.72)));for(let y=0;y<H;y++){const u=y/H;px(13+x,21-y,1,1,u>.72?'#c8401c':u>.45||Math.abs(x)>4?'#ee8226':Math.abs(x)<3&&u<.28?'#fff0a8':'#ffc84a');}}px(8,22,10,1,'#ff9a3a');}
  CP7.art.set(k,c);return c;}
function cp7Draw(D,t){if(!cp7On()||S.room||!cp7Up())return;const m=cp7Lit();
  for(let i=0;i<9;i++){const [x,z]=cp7Fire(i),on=m>>i&1;if(!onScreen(x,z,190))continue;D.push({z:z+.02,mind:1,draw(){const X=Math.round(sx(x)),Y=Math.round(sz(z));ctx2.drawImage(cp7FireCv(on,on?Math.floor(t*9+i*3)%7:0),X-13,Y-25);
      if(on)for(let j=0;j<6;j++){const u=(t*.16+j/6+i*.13)%1,r=3+u*8;ctx2.fillStyle=`rgba(196,196,200,${.26*(1-u)*Math.min(1,u*6)})`;ctx2.beginPath();ctx2.ellipse(Math.round(X+Math.sin(u*5+j+i)*3*u),Math.round(Y-30-u*130),r,r*.8,0,0,7);ctx2.fill();}}});}
  // the old stone itself, in place of the brass plate that was put up for it
  if(!CP7.st){CP7.st=new Image();CP7.st.src='spr/v3/ch7/old_stone.png?b='+BUILD_ID;for(const o of OBJ)if((o.spr==='memorial'||o.spr==='v3_ninenames')&&!o.room&&Math.hypot(o.x-CP7_C[0],o.z-CP7_C[1])<1.5)o.hide=true;}
  if(CP7.st.complete&&CP7.st.width&&onScreen(CP7_C[0],CP7_C[1]-1,90))D.push({z:CP7_C[1]-.2,mind:1,draw(){const X=Math.round(sx(CP7_C[0])),Y=Math.round(sz(CP7_C[1]-.2));shadow(X+5,Y,22);ctx2.drawImage(CP7.st,X-32,Y-106);}});
  // it, standing. It's drawn in one place or in another, never between the two
  const H=CP7.hol,v=!H?0:H.i===-2?1:CP7.mode==='play'?clamp((1-CP7.d)/.2,0,1):0;if(H&&v>0&&CRT3.on.hollow&&onScreen(H.x,H.z-2,110)){const [r,c]=crt3Post(H.blue?'fS':Math.abs(P.x-H.x)>Math.abs(P.z-H.z)?(P.x<H.x?'fW':'fE'):P.z<H.z?'fN':'fS',0),cv=crt3Cut('hollow',96,176,c,r);
    if(cv)D.push({z:H.z,mind:1,draw(){const X=Math.round(sx(H.x)),Y=Math.round(sz(H.z));ctx2.globalAlpha=v*(H.blue?1:.85);shadow(X,Y,9);ctx2.drawImage(cv,X-48,Y-171);if(H.blue){ctx2.globalAlpha=.8;const g=ctx2.createRadialGradient(X,Y-138,0,X,Y-138,9);g.addColorStop(0,'rgba(150,200,255,.95)');g.addColorStop(1,'rgba(90,140,255,0)');ctx2.fillStyle=g;ctx2.fillRect(X-9,Y-147,18,18);}ctx2.globalAlpha=1;}});}}
// on the ground: the hole at the foot of the stone, and the way between lit fires for whoever asked for it
function cp7Ground(){if(!cp7On()||S.room||!cp7Up())return;const c=cp7Q('ch7_covenant'),n=cp7Did('ch7_covenant')||c&&c.i>1?5:c&&c.i===1?c.n:0;
  if(CP7.mode==='play'&&cp7Easy()){const F=cp7Fires();ctx2.fillStyle='rgba(240,214,150,.5)';for(let i=0;i<F.length;i++){let b=null,bd=26;for(let j=i+1;j<F.length;j++){const d=Math.hypot(F[i][0]-F[j][0],F[i][1]-F[j][1]);if(d<bd){bd=d;b=F[j];}}if(b)for(let u=0;u<1;u+=.9/bd)ctx2.fillRect(Math.round(sx(F[i][0]+(b[0]-F[i][0])*u)),Math.round(sz(F[i][1]+1+(b[1]-F[i][1])*u)),3,2);}}
  if(!n)return;const X=Math.round(sx(CP7_C[0])),Y=Math.round(sz(CP7_C[1]+.72)),w=16+n*5,h=5+n*2,R=(x,y,a,b,q)=>{ctx2.fillStyle=q;ctx2.fillRect(X+x,Y+y,a,b);};
  R(-w/2-2|0,-h/2+1|0,w+4,h-1,'#5a4632');R(-w/2|0,-h/2|0,w,h,'#3a2a1e');R(-w/2+2|0,-h/2+1|0,w-4,h-3,'#1c1410');if(n>3)for(let i=0;i<7;i++)R(-13+i*4,-h/2+1|0,2,3,'#8a8c94');
  for(let i=0;i<n*5;i++){const a=hash(i,31),b=hash(i,32);R(w/2+3+Math.round(a*15*(1-b*.5)),h/2-2-Math.round(b*(4+n*1.6)),3,2,i%3?'#6a5038':'#4c3826');}}
// the fall on the stair: a line of chalk with six wedges in it, and the timbers under it
function cp7Rock(D){const q=cp7Q('ch7_rockfall'),R=VAL3.rockAt;if(!q||q.i<2||S.room||!R||!onScreen(R[0],R[1],160))return;D.push({z:R[1]+2.62,mind:1,draw(){const X=Math.round(sx(R[0])),Y=Math.round(sz(R[1]+2.6)),r=(x,y,w,h,c)=>{ctx2.fillStyle=c;ctx2.fillRect(X+x,Y+y,w,h);},n=q.i===2?q.n:6;
    if(q.i<7)for(let i=0;i<46;i++)if(i%7<5)r(-46+i*2,-26+Math.round(Math.sin(i*.4)*1.4),2,q.i>2?2:1,q.i>2?'#1a1614':'#e4e0d4');if(q.i<7)for(let i=0;i<n;i++){r(-40+i*15,-31,4,7,'#24262a');r(-39+i*15,-31,2,6,'#8a929a');}
    const p=q.i===4?q.n:q.i>4?4:0;for(let i=0;i<p;i++){const x=[-42,34,-16,12][i];r(x,-36,7,38,'#2a1a10');r(x+1,-35,5,36,'#8a5e36');r(x+1,-35,2,36,'#a87848');r(x-4,-39,15,5,'#2a1a10');r(x-3,-38,13,3,'#9a6c40');}}});}

if(V3.on){
  {const _u=update;update=function(dt){const r=_u.apply(this,arguments);if(S.mode==='play'&&cp7On())try{cp7Tick(dt);}catch(e){if(!CP7.err){CP7.err=1;console.error('chap7',e);}}return r;};}
  {const _g=mindGround;mindGround=function(){_g.apply(this,arguments);if(S.mode!=='title')cp7Ground();};}
  {const _d=lifeDrawables;lifeDrawables=function(D,t){_d.apply(this,arguments);if(S.mode==='title')return;cp7Draw(D,t);if(cp7On())cp7Rock(D);};}
  {const _l=lifeLight;lifeLight=function(t,L){_l.apply(this,arguments);if(!cp7On()||S.room||!cp7Up())return;for(const f of cp7Fires())if(onScreen(f[0],f[1],160)){const a=.86+.09*Math.sin(t*9.3+f[0])+.05*Math.sin(t*15.1);glowAt(sx(f[0]),sz(f[1])-10,38,[255,206,130],.9*L*a);glowAt(sx(f[0]),sz(f[1])-8,150,[255,160,76],.62*L*a);}};}
  {let last=0;const _m=mindScreen;mindScreen=function(){const r=_m.apply(this,arguments);if(S.mode!=='title'&&!CUT3.cur){const n=performance.now(),dt=Math.min(.06,(n-last)/1000);last=n;if(cp7On()&&!S.room)cp7Lines(dt);cp7Fog();cp7White();}return r;};}
  // the marker never points at the doorway it's standing in
  {const _w=cp3Where;cp3Where=function(e){const r=_w.apply(this,arguments);if(!e||e.q.id!=='ch7_fog'||e.st.i!==1||!CP7.hol||CP7.hol.i<0||!r)return r;const L=[];for(let i=0;i<8;i++)if(!(e.st.m>>i&1)&&i!==CP7.hol.i)L.push(i);if(!L.length)return r;L.sort((a,b)=>Math.hypot(CP7_H[a][0]-P.x,CP7_H[a][1]-P.z)-Math.hypot(CP7_H[b][0]-P.x,CP7_H[b][1]-P.z));return {x:CP7_H[L[0]][0],z:CP7_H[L[0]][1],room:null};};}
  // each wedge a note higher than the last, till one's low and long
  v3On('quest',d=>{if(d.id==='ch7_rockfall'&&d.phase==='step'&&d.i===3&&A.ok){A.tone(98,2.2,'triangle',.16,{slide:70,verb:true});A.hiss(1.2,.14,'bandpass',700,{slide:220,q:1.5,verb:true});}if(d.id==='ch7_fog'&&d.phase==='step')CP7.ph='';});
  {let n=0;const _t=cp3Touch;cp3Touch=function(q,p,k){const st=cp3S().q[q.id],a=st&&st.n,i=st&&st.i;const r=_t.apply(this,arguments);if(q.id==='ch7_rockfall'&&i===2&&A.ok)A.tone([392,440,494,523,587,659][Math.min(5,a|0)],.5,'triangle',.1,{delay:.42,verb:true});
      if(q.id==='ch7_fog'&&i>=1){const f=cp7Fire(i===1?k:8);SFX.ignite&&SFX.ignite();burst(f[0],f[1],12,'#ffb040',1.2,.9,2);n++;if(n===1)cp7Say('lit','It’s caught. The white stands back from it, four paces, all round.',3);}return r;};}
  // the stone and the swept hearth say what's cut in them now, and not the old story's nine names
  const old=()=>{for(const it of interact)if(!it.cp3&&!it.c7&&it.label&&Math.abs(it.z+247)<9&&(Math.hypot(it.x-18,it.z+243.3)<.6||Math.hypot(it.x-.4,it.z+250.4)<.6)){it.c7=1;const _o=it.on;it.on=function(){return !cp7On()&&(!_o||_o.apply(this,arguments));};}};
  setTimeout(old,0);v3On('chapter',old);
  st3Use({at:()=>({x:CP7_C[0],z:CP7_C[1]+1.2}),r:1.3,on:()=>cp7On()&&!S.room&&!CP3.busy&&!cp7Q('ch7_covenant'),label:()=>'Look at the stone',act(){old();st3Say(cp7Did('ch7_covenant')?'Three lines, under the ground, where nobody was going to look. Maud never put the earth back.':'It’s black, and it’s half as tall again as you. The letters are square, and very deep. There’s a lot of them.',3.6);}});
  st3Use({at:()=>({x:.4,z:-250.1}),r:1.2,on:()=>cp7On()&&!S.room&&!CP3.busy&&!cp7Q('ch7_fog')&&(cp7Did('ch7_nine_houses')||!cp7Q('ch7_nine_houses')),label:()=>'Look at the hearth',act(){st3Say('J.H., and M.H. The second one’s worn almost flat.',3);}});
  v3Part('chap7');window.__cp7={X:CP7,mode:cp7Mode,lit:cp7Lit,tick:cp7Tick,phase:cp7Phase,caught:cp7Caught,H:CP7_H};}
