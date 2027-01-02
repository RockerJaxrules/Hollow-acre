/* ================= the title's own places, its music and the menus' music (decision 175), with the new look of the menus. Behind the menu
   lies one of the scenes' painted places instead of the loading screen's old night: the valley by day with the train on its bridge, the farm at
   sunset, the hill under the moon. Each stands still and lives: smoke, falls, leaves, crows, clouds, mist. A new farm begins with the valley; every
   visit begins one place further, and whoever stays sees the next after a while. The pieces are the game's own (tools/ui3/music.py). ================= */
const TITLE3={on:false};
if(typeof SK3!=='undefined'&&SK3.on&&document.getElementById('titleCv')){const T=$('title'),old=$('titleCv');TITLE3.on=true;
  const hn=(i,k)=>{const x=Math.sin(i*127.1+k*311.7)*43758.5453;return x-Math.floor(x);},R=(g,x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(x,y,w,h);};
  // ---- what moves
  const leaves=(n,cols,v)=>(g,t,w)=>{for(let i=0;i<n;i++){const T0=w.h/(v*(.7+hn(i,1)*.6)),u=((t/T0+hn(i,2))%1),x=((hn(i,3)*w.w+t*(5+hn(i,4)*7)+Math.sin(t*1.3+i)*7)%w.w),y=u*w.h,f=Math.floor(t*3+i*1.7)&3,c=cols[i%cols.length];
    if(f===0)R(g,x,y,3,1,c);else if(f===1){R(g,x,y,2,1,c);R(g,x+1,y+1,2,1,c);}else if(f===2)R(g,x,y,1,2,c);else{R(g,x+1,y,2,1,c);R(g,x,y+1,2,1,c);}}};
  const crows=(n,c,y0,v)=>(g,t,w)=>{for(let i=0;i<n;i++){const L=w.w+260,x=w.w+60-((t*v+i*23+hn(i,1)*30)%L),y=y0+hn(i,2)*34+Math.sin(t*.7+i)*3,f=Math.floor(t*7+hn(i,3)*4)&3,gl=hn(Math.floor(t/2)+i,5)>.6;R(g,x,y,3,1,c);R(g,x-1,y,1,1,c);
    if(gl||f===1||f===3){R(g,x-1,y-1,1,1,c);R(g,x+3,y-1,2,1,c);}else if(f===0){R(g,x,y-1,1,1,c);R(g,x-1,y-2,1,1,c);R(g,x+3,y-1,1,1,c);R(g,x+4,y-2,1,1,c);}else{R(g,x,y+1,1,1,c);R(g,x+3,y+1,1,1,c);}}};
  const drift=(n,y,v,a)=>(g,t,w)=>{const im=cut3Im(n),W=im.naturalWidth;if(!W)return;const x=((t*v)%W+W)%W;g.save();if(a!==undefined)g.globalAlpha=a;g.drawImage(im,x,y);g.drawImage(im,x-W,y);g.restore();};
  const twinkle=(pts,c)=>(g,t)=>{pts.forEach(([x,y],i)=>{const u=Math.sin(t*(.8+hn(i,1))+i*2.1);if(u>.55){R(g,x,y,1,1,c);if(u>.9){g.globalAlpha=.4;R(g,x-1,y,3,1,c);R(g,x,y-1,1,3,c);g.globalAlpha=1;}}});};
  // ---- the places: their size, where to look (wide, tall), their layers from the back (a name = a painted sheet; a function = something that moves)
  const P=[
    {id:'valley',w:900,h:640,at:[450,330],tall:[532,211],lay:['valley_sky','valley_range','valley_land',(g,t)=>cut3Falls(g,t),(g,t)=>cut3Smokes(g,t),(g,t)=>cut3Train(g,t,{t,train:Math.floor((t-3)/64)*64+3}),'valley_via','valley_slope','valley_near','valley_boughs',leaves(9,['#d2571f','#e8902c','#f2b43c','#b83a1c'],15)]},
    {id:'acre',w:760,h:560,at:[380,292],tall:[400,292],lay:['acre_sky','acre_stars',crows(7,'#2a1230',150,17),'acre_far',drift('acre_mist',300,3.2,.4),'acre_hill',drift('acre_mist2',430,-4.5,.28),leaves(7,['#c4582c','#e08a3a','#7c2f2a'],12)]},
    {id:'night',w:860,h:680,at:[392,345],tall:[566,211],lay:['night_sky',twinkle([[214,206],[300,238],[352,196],[418,262],[640,212],[704,244],[748,206],[150,246],[486,214],[788,280]],'#e8ecf8'),drift('night_clouds',60,3.4),'night_far',drift('acre_mist',462,2.6,.35),'night_hill',drift('acre_mist2',560,-3.8,.25),leaves(4,['#1c2540','#263050'],10)]}];
  TITLE3.places=P;
  const cv=document.createElement('canvas');cv.id='title3Cv';cv.setAttribute('aria-hidden','true');T.before(cv);old.style.visibility='hidden';
  {const s=document.createElement('style');s.textContent=`#title3Cv{position:fixed;left:0;top:0;pointer-events:none;image-rendering:pixelated;background:#0c0a12}#title3Cv[hidden]{display:none}
html.ui3 #title.tfx{background:radial-gradient(ellipse 48% 66% at 50% 46%,rgba(14,9,14,.6) 0%,rgba(14,9,14,.46) 48%,rgba(14,9,14,.12) 86%,rgba(14,9,14,0) 100%),linear-gradient(rgba(14,9,14,.3),rgba(14,9,14,0) 22%,rgba(14,9,14,0) 80%,rgba(14,9,14,.6))!important}
html.ui3.sk3port #title.tfx{background:linear-gradient(rgba(14,9,14,.42),rgba(14,9,14,.34) 30%,rgba(14,9,14,.34) 48%,rgba(14,9,14,.04) 58%,rgba(14,9,14,0) 88%,rgba(14,9,14,.5))!important}`;document.head.appendChild(s);}
  // sheets that never move are put together once; between them what moves is drawn anew. The canvas has two of its own points to a painted one, so that a slow cloud doesn't jump
  const ready=p=>p.lay.every(l=>typeof l!=='string'||(i=>i.complete&&(i.naturalWidth||i.bad))(cut3Im(l)))&&['acre_mist','acre_mist2','night_clouds'].every(n=>cut3Im(n).complete);
  function build(p){if(p.b)return p.b;const out=[];let c=null;for(const l of p.lay){if(typeof l!=='string'){out.push(l);c=null;continue;}if(!c){c=document.createElement('canvas');c.width=p.w;c.height=p.h;out.push(c);}const im=cut3Im(l);if(im.naturalWidth)c.getContext('2d').drawImage(im,l==='night_near'?-60:0,0);}return p.b=out;}
  let W=0,H=0,K=2;const M=2,g=cv.getContext('2d');
  function size(){const vw=innerWidth,vh=innerHeight,d=Math.max(1,Math.min(4,window.devicePixelRatio||1)),tall=vh>vw,f=tall?Math.min(vw/190,vh/400):Math.min(vw/560,vh/330);let n=Math.max(1,Math.floor(f*d));while(vw/(n/d)>750||vh/(n/d)>540)n++;K=n/d;
    const w=Math.ceil(vw/K),h=Math.ceil(vh/K);if(w!==W||h!==H){W=w;H=h;cv.width=W*M;cv.height=H*M;}cv.style.width=W*K+'px';cv.style.height=H*K+'px';const lg=Math.max(1,Math.min(Math.floor((vw-22)/105*d)/d,K*2));TITLE3.view={W,H,K,lg};T.style.setProperty('--lg',lg);T.style.setProperty('--K',Math.max(1,Math.floor(lg*.75*d))/d);}
  const place=(p,t,a)=>TITLE3.paint(g,W,H,p.id,t,a);
  // the same places for the new day's picture (src/wait3.js): on any canvas with two of its own points to a painted one
  const byId=id=>P.find(p=>p.id===id);TITLE3.ready=id=>ready(byId(id));
  TITLE3.paint=(G,w,h,id,t,a)=>{const p=byId(id),[fx,fy]=h>w?p.tall:p.at,x=Math.round(Math.max(0,Math.min(p.w-w,fx-w/2))),y=Math.round(Math.max(0,Math.min(p.h-h,fy-h/2)));G.save();G.setTransform(M,0,0,M,-x*M,-y*M);G.imageSmoothingEnabled=false;G.globalAlpha=a;
    for(const l of build(p)){if(typeof l==='function'){if(a>.6)l(G,t,p);}else G.drawImage(l,x,y,Math.min(w,p.w-x),Math.min(h,p.h-y),x,y,Math.min(w,p.w-x),Math.min(h,p.h-y));}G.restore();};
  // ---- which one
  let i=0;const key='hollowTitle3',STAY=48,FADE=2.6,q=new URLSearchParams(location.search).get('bg');try{const n=localStorage.getItem(key);i=n===null?0:(+n+1)%P.length;localStorage.setItem(key,i);}catch(e){}
  if(q!==null&&P.some(p=>p.id===q))i=P.findIndex(p=>p.id===q);TITLE3.at=()=>P[i].id;TITLE3.go=id=>{const n=P.findIndex(p=>p.id===id);if(n>=0){i=n;ts=performance.now()/1000;}return i;};
  const loading=()=>{const L=$('loadScr');return !!L&&L.style.opacity!=='0';},still=matchMedia('(prefers-reduced-motion:reduce)').matches;let t0=0,ts=0,last=0;
  // (the pages that follow the title, friends and the maker, have its picture behind them too: it goes on as it was)
  TITLE3.up=()=>S.mode==='title'&&(!T.hidden||seen('mpScr')||seen('creator'));
  function frame(n){requestAnimationFrame(frame);if(!TITLE3.up()){if(!cv.hidden)cv.hidden=true;t0=0;return;}if(cv.hidden)cv.hidden=false;const wait=loading();if(document.hidden||(wait&&TITLE3.n)||n-last<30)return;last=n;if(!ready(P[i]))return;n/=1000;if(!t0){t0=ts=n;}
    size();const t=still?7:n-t0+4,u=n-ts,j=(i+1)%P.length;g.setTransform(1,0,0,1,0,0);
    if(q===null&&!still&&u>STAY&&ready(P[j])){place(P[i],t,1);const k=Math.min(1,(u-STAY)/FADE);place(P[j],t,k*k*(3-2*k));if(k>=1){i=j;ts=n;try{localStorage.setItem(key,i);}catch(e){}}}else place(P[i],t,1);TITLE3.n=(TITLE3.n||0)+1;}
  requestAnimationFrame(frame);
  {const _rd=render;render=function(){if(TITLE3.up()&&!loading())return;return _rd.apply(this,arguments);};}
  {const HA=old;HA.remove();}   // the old night: its loop ends with its canvas
  // ---- music: one piece at a time, on its own gain; it goes round between two points inside the file, so that the seam is never heard
  const N={title:{v:.62,len:73.846},menu:{v:.3,len:43.636}},MUS={now:'',src:null,g:null,at:{}},buf={};TITLE3.mus=MUS;
  const load=n=>buf[n]||(buf[n]=fetch('spr/v3/audio/'+n+'.json?b='+BUILD_ID).then(r=>r.json()).then(o=>{const s=atob(o.mp3),a=new Uint8Array(s.length);for(let k=0;k<s.length;k++)a[k]=s.charCodeAt(k);return a.buffer;}).catch(e=>{console.warn('no music: '+n);return null;}));
  function stop(T0){const o=MUS.src;if(!o)return;MUS.at[o.n]=(o.from+o.c.currentTime-o.t)%N[o.n].len;MUS.src=null;MUS.now='';if(o.c!==A.ctx)return;try{o.g.gain.cancelScheduledValues(o.c.currentTime);o.g.gain.setTargetAtTime(0,o.c.currentTime,T0/3);o.s.stop(o.c.currentTime+T0*2);}catch(e){}}
  let busy=false;function play(n){if(MUS.now===n&&MUS.src&&MUS.src.c===A.ctx)return;if(busy)return;if(MUS.src)stop(1.2);if(!n)return;const c=A.ctx;if(!A.ok||!c||c.state!=='running')return;busy=true;
    load(n).then(b=>b&&A.ctx===c?c.decodeAudioData(b.slice(0)):null).then(b=>{busy=false;if(!b||A.ctx!==c||want()!==n)return;const s=c.createBufferSource(),v=c.createGain();s.buffer=b;s.loop=true;s.loopStart=.5;s.loopEnd=.5+N[n].len;v.gain.value=0;v.gain.setTargetAtTime(N[n].v,c.currentTime,n==='title'?.9:1.4);s.connect(v);let bus=A.master;try{aud7Build();if(A.b7Music&&A.b7Music.context===c)bus=A.b7Music;}catch(e){}v.connect(bus);const from=n==='menu'?MUS.at[n]||0:0;s.start(0,.5+from);MUS.src={s,g:v,c,n,t:c.currentTime,from};MUS.now=n;}).catch(()=>{busy=false;});}
  // the title and the maker have the title's piece; the pages of the bag the quiet one, after a breath, by day only and never in a scene
  let up=0;const seen=id=>{const e=$(id);return !!e&&!e.hidden&&e.getClientRects().length>0;};
  function want(){if(document.hidden)return '';if(S.mode==='title'||seen('title')||seen('creator'))return loading()?'':'title';if(S.mode!=='play'||(typeof CUT3!=='undefined'&&CUT3.cur)||(typeof isNight==='function'&&isNight())||(typeof MUS3!=='undefined'&&MUS3.now))return '';return seen('bag')?(performance.now()-up>1800?'menu':''):(up=performance.now(),'');}
  setInterval(()=>{try{const w=want();if(w!==MUS.now||(MUS.src&&MUS.src.c!==A.ctx)){if(MUS.src&&MUS.src.c!==A.ctx){MUS.src=null;MUS.now='';}if(w!==MUS.now)play(w);}}catch(e){}},300);
  // browsers let a page sound only after the first press; it wakes the game's sound (and only if the sound isn't switched off)
  const wake=()=>{if(S.mode==='title'||seen('title')){load('title');try{A.init&&A.init();}catch(e){}}};for(const e of ['pointerdown','keydown','touchend'])document.addEventListener(e,wake,{capture:true,passive:true});
}
