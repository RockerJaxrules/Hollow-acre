/* The scenes' steadiness and staging (OWNER_QUEUE 141): plays every scene of src/cut3scenes.js with the page's clock held, looks ten times a second, and lists
     shake   what the camera goes along with trembles against the frame, or the ground does (by more than one dot, to and fro)
     zoom    a zoom at rest that isn't a whole number of screen dots to a pixel     crawl   a zoom on the move that isn't drawn enlarged and shrunk
     edge    the set's or the painting's bare edge in the picture                     flick   the picture is somewhere else for one step after a cut
     jump    somebody is more than .35 pace further in a step, in the picture         cutjump somebody we saw stands elsewhere right after a cut
     slide   the steps don't fit the ground they cover, or a standing figure is carried
     in      a figure in a solid thing or in another figure, by a third               cover   a face, or most of a body, behind something in front for over a second
     course  a painting that draws back or slides goes in uneven steps (more than a dot off a smooth line)
     room    a scene that isn't in the game's own room or place: a set of its own, a thing of an older room, or furniture the scene paints itself. (Every scene's line names where it plays)
     item    a thing in a hand that isn't the same thing from every side: another size, other colours (once a run, on the first screen)
     box     a face under the words or the portrait                                   cut     whoever speaks, or you, cut by the frame or the words at the knees
   Usage: node tools/v3/scene_check.js <url of a build> [scene ...] [--desktop | --phone | --side] [--part 2/6] [--all: every line, not three of a kind] [--json file]
          [--course: only how evenly the paintings move; works on an old build too]  [--chip: the moving pictures by WebGL, done in software]  [--lose, with --course: and lost in the middle of a zoom; that is listed too]
   Exit code 1 when anything is found. A part of six is about a minute. (playwright; the build served over http) */
const {chromium}=require('playwright'),fs=require('fs'),A=process.argv.slice(2),val=k=>A.includes(k)?A[A.indexOf(k)+1]:'';
const url=A[0]+'?v3=1&sh=1',part=val('--part'),json=val('--json'),all=A.includes('--all'),onlyCourse=A.includes('--course'),chip=A.includes('--chip')||A.includes('--lose'),only=A.slice(1).filter((a,i,L)=>a[0]!=='-'&&!/^--(part|json)$/.test(L[i-1]||''));
const VIEWS={desktop:{viewport:{width:1280,height:720}},phone:{viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true},side:{viewport:{width:844,height:390},deviceScaleFactor:2,isMobile:true,hasTouch:true}};
const on=Object.keys(VIEWS).filter(k=>A.includes('--'+k)),views=on.length?on:Object.keys(VIEWS);
// where a pixel of the art is on the screen, in the screen's dots from the frame's corner: read off what the player itself draws with
const GEO=`window.__geo=C=>{const e=C.eye,R=C.R;return {S2:R*C.cam.k,R,at:(X,Z)=>[(X-e.x)*e.s+e.cx,(Z-e.z)*e.s+e.cy],soft:!!e.soft,view:C.real?e.view:null};};`;
const IN=`(()=>{const K=32,N=176,mk=()=>{const c=document.createElement('canvas');c.width=c.height=N;const g=c.getContext('2d',{willReadFrequently:true});g.imageSmoothingEnabled=false;return g;},ga=mk(),gb=mk(),clr=g=>{g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.clearRect(0,0,N,N);};
  const OPP={N:'S',S:'N',E:'W',W:'E'},ground=/^(rug|leaves|mat|tar_|crack|puddle|path|v3_grave|in_rug|floor|deco|skid|step|door|bridge|cbridge|dock|boards|porch|v3_step)/;
  const bits=g=>{const d=g.getImageData(0,0,N,N).data,m=new Uint8Array(N*N);let n=0,t=N,b=0,l=N,r=0;for(let i=0;i<N*N;i++)if(d[i*4+3]>150){m[i]=1;n++;const y=i/N|0,x=i%N;if(y<t)t=y;if(y>b)b=y;if(x<l)l=x;if(x>r)r=x;}return {m,n,t,b,l,r};};
  // one scene from end to end. Every step of the picture is 1/60 s; every sixth is looked at
  // the course of a painting that draws back or slides (OWNER_QUEUE 155a): for a moment its layers give way to marks, one colour to a plane, that go through the same drawing, and
  // every mark is looked for on the big canvas, to a fraction of a dot. A mark keeps to a smooth line when the picture moves evenly. Rounding each layer's size and place by
  // itself made it go 5 0 1 6 3 3 2 4 4 2 2 7 7 2 5 9 dots a picture
  const COL=['#ff00ff','#00ff00','#00ffff','#ffff00','#ff0000','#0000ff'],RGB=COL.map(h=>[1,3,5].map(k=>parseInt(h.slice(k,k+2),16)));
  const course={W:null,P:[],all:[],mv:0,start(W){this.W=W;this.P=[...new Set(W.L.map(l=>l.p))].slice(0,6).map(p=>({p,at:null,v:[0,0],T:[],worst:0,off:[]}));},
    look(C){const w=C.wide,W=w&&w.W;if(!W||W.full)return this.end();const mv=w.pan||w.t<w.T&&w.T>.2;if(!mv)return this.end();if(!W.L&&!cut3WideMake(W)){this.W=W;this.mv++;return null;}if(W!==this.W||!this.P.length)this.start(W);this.mv++;
      const L=W.L,J=W.J,cv=CUT3.ui.cv,g=cv.getContext('2d');W.J=null;W.L=this.P.map((q,i)=>({p:q.p,draw(g){g.fillStyle=COL[i];for(let y=30+i*7;y<W.h;y+=100)for(let x=20+i*13;x<W.w;x+=100)g.fillRect(x,y,3,3);}}));const vig=W.vig;W.vig=0;CUT3.bare='#000000';try{cut3Paint();}finally{W.L=L;W.J=J;W.vig=vig;CUT3.bare=null;}
      const F=C.frame,R=C.R||cv.width/VW,x0=0,y0=Math.round(F.Y*R),fw=cv.width,fh=Math.round(F.H*R),grab=(i,X,Y,w,h)=>{X=Math.max(x0,Math.round(X));Y=Math.max(y0,Math.round(Y));w=Math.min(w,x0+fw-X);h=Math.min(h,y0+fh-Y);if(w<4||h<4)return [];const d=g.getImageData(X,Y,w,h).data,c=RGB[i],o=[];for(let q=0;q<w*h;q++){const r=d[q*4],G=d[q*4+1],b=d[q*4+2],m=Math.max(r,G,b);if(m<50)continue;const e=Math.abs(r/m-c[0]/255)+Math.abs(G/m-c[1]/255)+Math.abs(b/m-c[2]/255);if(e<.35)o.push([X+q%w,Y+(q/w|0),m/255]);}return o;};
      this.P.forEach((q,i)=>{const mid=B=>{let a=0,x=0,y=0;for(const [X,Y,m] of B){a+=m;x+=X*m;y+=Y*m;}return a?[x/a,y/a]:null;};
        if(q.at){const e=[q.at[0]+q.v[0],q.at[1]+q.v[1]],c=mid(grab(i,e[0]-72,e[1]-72,144,144));if(c&&c[0]>30&&c[0]<fw-30&&c[1]>y0+30&&c[1]<y0+fh-30){q.v=[c[0]-q.at[0],c[1]-q.at[1]];q.at=c;q.T.push(c);}else{this.sum(q);q.at=null;}}
        if(!q.at){const A=grab(i,0,y0,fw,fh);let bst=null,bd=1e9;for(const o of A){const d=Math.hypot(o[0]-fw/2,o[1]-y0-fh/2);if(d<bd){bd=d;bst=o;}}if(bst&&bd<Math.min(fw,fh)*.42){const c=mid(A.filter(o=>Math.hypot(o[0]-bst[0],o[1]-bst[1])<22));q.at=c;q.v=[0,0];q.T=[c];}}});},
    sum(q){const T=q.T,n=2;if(this.keep&&T.length>4)this.all.push([q.p,T.map(c=>c.map(v=>+v.toFixed(2)))]);for(let a=n;a<T.length-n;a++){let r=0;for(const c of [0,1]){let s0=0,s2=0,s4=0,y0=0,y2=0;for(let j=-n;j<=n;j++){const y=T[a+j][c];s0++;s2+=j*j;s4+=j**4;y0+=y;y2+=y*j*j;}r+=(T[a][c]-(y0*s4-y2*s2)/(s0*s4-s2*s2))**2;}q.off.push(Math.sqrt(r));}q.T=[];},
    end(){if(!this.W)return null;let o=null;for(const q of this.P){this.sum(q);if(q.off.length<8)continue;q.off.sort((a,b)=>a-b);const v=q.off[Math.floor(q.off.length*.93)];if(!o||v>o.v)o={v,p:q.p,n:q.off.length};}if(!o&&this.mv>24)o={v:99,p:'none: it could not be measured'};this.W=null;this.P=[];this.mv=0;return o;}};
  // only that, on any build, an old one too (--course)
  window.__course=(id,keep)=>{const E=[];course.keep=keep;course.all=[];CUT3.auto=1.2;CUT3.pick=0;CUT3.stage=0;S.mode='play';S.paused=false;if(!cut3Play(id,()=>{}))return 'none';let n=0,nm='',t=0;const add=o=>{if(o&&o.v>1)E.push(['course',nm,+t.toFixed(1),0,0,o.v.toFixed(2)+' dots off an even course (the plane '+o.p+')']);};
    while(CUT3.cur&&n++<60*400){cut3Step(CUT3.cur,1/60);const C=CUT3.cur;if(!C)break;if(C.phase!=='play')continue;t=C.t;if(window.__lose&&C.wide&&C.wide.soft&&C.wide.t>2.4&&CUT3.glm&&!CUT3.glm.g.isContextLost()){CUT3.glm.g.getExtension('WEBGL_lose_context').loseContext();E.push(['lost',C.wide.n,+t.toFixed(1),0,0,'the chip is taken away here (--lose)']);}if(n%2===0){const o=C.wide?course.look(C):course.end();add(o);if(C.wide)nm=C.wide.n||'painting';}}add(course.end());return JSON.stringify({id,t:+(n/60).toFixed(1),stuck:n>=60*400,E,all:course.all});};
  // whatever is held: the same thing from all four sides (OWNER_QUEUE 151)
  window.__items=()=>{const out=[];for(const [k,h] of Object.entries(CUT3_H)){const R=[];for(const d of ['S','N','E','W']){clr(ga);const a={id:'mae',s:'mae',dir:d,clip:'idle',d:0,x:0,z:0,t:0,ph:0,pose:null},C={t:0,act:{}};try{if(h.put)h.draw(ga,88,130,d==='W'?-1:1,C,a);else h.draw(ga,88,130,C,a);}catch(e){out.push([k,'not drawn from '+d]);continue;}
        const B=bits(ga);if(!B.n)continue;const q=ga.getImageData(0,0,N,N).data,cs=new Set();for(let j=0;j<q.length;j+=4)if(q[j+3]>150)cs.add(q[j]<<16|q[j+1]<<8|q[j+2]);R.push([d,B.r-B.l+1,B.b-B.t+1,cs]);}
      for(const r of R.slice(1)){const o=R[0],far=(x,y)=>Math.max(x,y)/Math.min(x,y)>1.25&&Math.abs(x-y)>2,sh=[...r[3]].filter(c=>o[3].has(c)).length/Math.max(r[3].size,o[3].size);if(far(r[1],o[1])||far(r[2],o[2]))out.push([k,'from '+r[0]+' '+r[1]+'x'+r[2]+', from '+o[0]+' '+o[1]+'x'+o[2]]);else if(sh<.7)out.push([k,'other colours from '+r[0]]);}}return JSON.stringify(out);};
  // where a scene plays, and that it's the game's own room (OWNER_QUEUE 155d): not on a set of its own while the valley has the place, no list of things to leave out that names what
  // the room no longer has (it was staged for an older room), no piece of an older room put into it, and no furniture painted by the scene itself
  const PAINTED=/^(rim|ramp|black)$/;   // a painting or bare black behind a picture, and the road down from the rim, which the valley hasn't got
  window.__room=C=>{const d=C.def,r=[];if(d.room){if(!C.real||S.room!==d.room)r.push(['room','not in the room '+d.room]);}else if(d.place){if(!C.real)r.push(['room','on the painted set '+C.setN+', not at '+d.place]);}else if(!PAINTED.test(C.setN))r.push(['room','on a set of its own: '+C.setN]);
    if(d.room)for(const [n] of d.out||[])if(!OBJ.some(o=>o.spr===n&&o.room===d.room))r.push([n,'left out, but the room has none: staged for an older room']);return r;};
  window.__own=(C,hit)=>{if(!C.def.room||!C.real||S.room!==C.def.room)return;const have=new Set(OBJ.filter(o=>o.room===S.room).map(o=>o.spr)),ds=drawSpr,dv=typeof veh3Draw==='function'?veh3Draw:null,dw=cut3Who,put=[];let n=0;   // (people and cars in it don't count, nor a small tool, nor the board a mechanic slides out on)
    try{for(const f of C.fx){if(!f.draw||f.life<30||f.over||f.bits)continue;clr(ga);put.length=0;C.px=()=>N>>1;C.py=()=>N-30;C.bx=C.by=0;C.bw=C.bh=N;drawSpr=function(name){put.push(name);};if(dv)veh3Draw=()=>{};cut3Who=()=>{};try{f.draw(ga,N>>1,N-30,C.t,C,f);}catch(e){}finally{drawSpr=ds;if(dv)veh3Draw=dv;cut3Who=dw;}
      const who=f.key||f.n||'fx';for(const q of put)if(/^(in_|t_|hd_)/.test(q)&&!have.has(q))hit(who,q+' is a piece of an older room');
      const D=ga.getImageData(0,0,N,N).data;n=0;for(let i=3;i<D.length;i+=4)if(D[i]>200)n++;if(n>450&&who!=='creeper')hit(who,'painted by the scene itself ('+n+' px)');}}finally{drawSpr=ds;}};
  window.__check=(id,pick)=>{const E=[],open={},hit=(k,who,t,i,what,q)=>{const o=open[k+who+(q||'')];if(o&&t-o.t1<.35){o.t1=t;o.n++;if(what&&(!o.v||parseFloat(what)>parseFloat(o.w)))o.w=what;return;}E.push(open[k+who+(q||'')]={k,who,t0:t,t1:t,i,w:what||'',n:1});};
    CUT3.auto=1.2;CUT3.pick=pick;CUT3.stage=0;S.mode='play';S.paused=false;if(!cut3Play(id,()=>{}))return 'none';const where=(C=>C.def.room||(C.real?C.def.place:'')||'('+(C.def.set||'')+')')(CUT3.cur);let roomed=0;
    const dt=1/60;let n=0,cam=null,set0=null,dark=0,mv={},st={},trk={},vis0=null,sinceCut=9,first=null,last={},errs=0,wideT=0,box=null,boxFor=null,boxT=0,geo0=null,W0=0,was=null,lit=-1,cwas='';const names=new Map();
    while(CUT3.cur&&n++<60*400){const C0=CUT3.cur;cut3Step(C0,dt);const C=CUT3.cur;if(!C||C.phase!=='play'){if(!C)break;cam=null;continue;}
      // in the dark, or in a cut to another place, hour or light, anybody may be somewhere else: it's another time
      const B=C.beats&&C.beats[C.i],now=[S.hour,C.cam.x,C.cam.z];if(C.fade.v>.95||(was&&(Math.abs(now[0]-was[0])>.04||Math.hypot(now[1]-was[1],now[2]-was[2])>20))||(B&&B.light&&B.flash&&C.i!==lit))for(const k in last)delete last[k];was=now;lit=C.i;
      C.frame=cut3Frame();const F=C.frame,t=C.t,i=C.i,isDark=C.fade.v>=.97||C.flash>0,wide=!!C.wide||!!(C.set&&C.set.wide&&!C.real&&C.wide),G=__geo(C),look=n%6===0;
      const c={x:C.cam.x,z:C.cam.z+C.up,k:C.cam.k},jumpd=cam&&(Math.hypot(c.x-cam.x,c.z-cam.z)>.5||Math.max(c.k/cam.k,cam.k/c.k)>1.18||C.setN!==set0),cut=!cam||isDark||jumpd||C.wide!==W0&&(!W0||!C.wide);W0=C.wide;set0=C.setN;
      dark=C.fade.v>=.97?dark+dt:0;
      if(cut){sinceCut=0;if(dark>.4)last={};trk={};mv={};st={};}else sinceCut+=dt;
      const vcx=cam&&!cut?(c.x-cam.x)*K:0,vcz=cam&&!cut?(c.z-cam.z)*K:0;cam=isDark?null:c;if(isDark)continue;
      // the first picture after a cut and the second are the same place
      const mid=G.at((C.real?C.o.x*K:0)+c.x*K,(C.real?C.o.z*K:0)+c.z*K);if(sinceCut>0&&sinceCut<=dt*1.5&&geo0&&!wide&&!C.shot){const d=Math.hypot(G.at(0,0)[0]-geo0[0],G.at(0,0)[1]-geo0[1])/G.S2;const v=Math.hypot(vcx,vcz);if(d>v+3)hit('flick','picture',t,i,d.toFixed(0)+' px');}geo0=G.at(0,0);
      // ---- the shake: everybody who moves, against the frame and against the ground
      const ox=C.real?C.o.x*K:0,oz=C.real?C.o.z*K:0;if(!C.wide){const acts=Object.entries(C.act).filter(([k,a])=>a.vis&&a.alpha>.3);
        for(const [k,a] of acts){const X=Math.round(ox+(a.x+(a.rx||0))*K),Z=Math.round(oz+(a.z+(a.rz||0))*K),p=G.at(X,Z),q=trk[k]||(trk[k]={p:null,x:a.x,z:a.z,h:[[],[]]});if(q.p&&!cut){const va=[(a.x-q.x)*K,(a.z-q.z)*K],vc=[vcx,vcz],at=G.at(q.X,q.Z),gr=[at[0]-q.p[0],at[1]-q.p[1]];
            for(const ax of [0,1]){const h=q.h[ax];if(Math.abs(va[ax])<.02||Math.abs(va[ax])>14){h.length=0;continue;}h.push([va[ax],vc[ax],(p[ax]-q.p[ax])/G.S2,gr[ax]/G.S2]);if(h.length>30)h.shift();if(h.length<30||n%6)continue;
              const sv=h.reduce((s,e)=>s+e[0],0),sc=h.reduce((s,e)=>s+e[1],0),r=sc/sv;if(Math.abs(sc)<1.5)continue;const rev=j=>{let l=0,m=0,cn=0;for(const e of h){if(Math.abs(e[j])<.02)continue;if(l&&e[j]*l<0){m=Math.max(m,Math.min(Math.abs(e[j]),Math.abs(l)));cn++;}l=e[j];}return cn>=3?m:0;};
              const lead=!C.eye||C.eye.a[ax]===a||acts.length<2,f=r>.5&&r<1.6?rev(2):0,b=r>0?rev(3):0;if(f>(lead?.35:1.02)&&(!b||f<=b||r>.5))hit('shake',k,t,i,f.toFixed(2)+' px '+(ax?'up and down':'left and right'));else if(b>.35)hit('shake','ground, '+k+' walks',t,i,b.toFixed(2)+' px');}}
          q.p=p;q.X=X;q.Z=Z;q.x=a.x;q.z=a.z;}}
      if(!look)continue;const T=t;
      // ---- the zoom
      const near=v=>Math.abs(v-Math.round(v))<.004;if(!C.wide){if(!near(G.S2)){if(C.shot&&C.shot.a.k!==C.shot.b.k){if(!G.soft)hit('crawl','picture',t,i,'zoom on the move');}else hit('zoom','picture',t,i,G.S2.toFixed(2)+' dots to a pixel');}}
      else{const w=C.wide,z=w.v.z;if(!w.W.full&&w.t>=w.T&&!w.pan&&!near(G.R*z))hit('zoom',w.n||'wide',t,i,(G.R*z).toFixed(2)+' dots to a pixel');}
      // ---- the even course of a painting (every other step: 30 pictures a second)
      if(n%2===0){const nm=C.wide?C.wide.n||'painting':cwas,o=course.look(C);if(o&&o.v>1)hit('course',cwas||nm||'painting',t,i,o.v.toFixed(2)+' dots off an even course (the plane '+o.p+')');if(o||C.wide)cwas=nm;}
      // ---- bare edges
      if(C.wide){wideT++;const wd=C.wide,zm=wd.t<wd.T-.4&&wd.t>.4||wd.pan&&wd.pan.a.z!==wd.pan.b.z&&wd.pan.t>.4&&wd.pan.t<wd.pan.T-.4;if(!C.wide.W.full&&(wideT%4===1)){try{CUT3.bare='#ff00fe';cut3Paint();CUT3.bare=null;const zs=wd.pan&&wd.t>=wd.T?[wd.pan.a.z,wd.pan.b.z]:[wd.k0,wd.v.z],same=typeof cut3LayK==='function'&&wd.W.L.every(l=>cut3LayK(G.R,zs[0],l.p)===cut3LayK(G.R,zs[1],l.p));if(zm&&!wd.soft&&!same)hit('crawl',wd.n||'wide',t,i,'zoom on the move');const cv=CUT3.ui.cv,g=cv.getContext('2d'),R=G.R,y0=Math.ceil(F.Y*R)+2,h=Math.floor(F.H*R)-4,w=Math.min(cv.width,Math.floor(F.W*R)),bad=(x,y,a,b)=>{const d=g.getImageData(x,y,a,b).data;let q=0;for(let j=0;j<d.length;j+=4)if(d[j]>36&&d[j+2]>36&&d[j+1]<d[j]*.22&&Math.abs(d[j]-d[j+2])<d[j]*.2)q++;return q*4/d.length;};
            const s=[bad(1,y0,1,h),bad(w-3,y0,1,h),bad(0,y0,w,1),bad(0,y0+h-1,w,1)],m=Math.max(...s);if(m>.12&&s.some(v=>v>.12&&v<=1))hit('edge',C.wide.n||'wide',t,i,(m*100).toFixed(0)+'% of the '+['left','right','top','bottom'][s.indexOf(m)]+' edge');}catch(e){if(!errs++)hit('error','paint',t,i,String(e.stack||e).slice(0,160));}}}
      else if(C.real){const v=G.view;if(v&&(v[0]>.6||v[2]<innerWidth*(devicePixelRatio||1)-.6))hit('edge','real place',t,i,Math.max(v[0],innerWidth*(devicePixelRatio||1)-v[2]).toFixed(1)+' dots');}
      else if(C.set&&C.set.c&&!C.set.c0&&!C.set.room){const D=C.set,a=G.at(D.x0*K,D.z0*K),b=G.at(D.x0*K+D.c.width,D.z0*K+D.c.height),o=[a[0],F.W*G.R-b[0],a[1],F.H*G.R-b[1]].map(v=>v/G.S2),m=Math.max(...o);if(m>.6)hit('edge',C.setN,t,i,m.toFixed(0)+' px at the '+['left','right','top','bottom'][o.indexOf(m)]);}
      if(C.wide)continue;
      // ---- the people
      C.px=x=>Math.round(ox+x*K);C.py=z=>Math.round(oz+z*K);C.bx=C.by=-4096;C.bw=C.bh=8192;const P=[];
      for(const [k,a] of Object.entries(C.act)){if(!a.vis||a.alpha<.35)continue;const X=Math.round(ox+(a.x+(a.rx||0))*K),Z=Math.round(oz+(a.z+(a.rz||0))*K),veh=a.hw!==undefined&&!!a.draw,own=!a.draw&&a.s===a.id?cut3Person(a.id,a.skin==='black'):null,m=!a.draw&&SPR[own?own.use:a.s],fr=a.draw?null:own?cut3FrmOwn(a,own,C):m?cut3Frm(a,m,C):null,s=G.at(X,Z-(a.lift||0)),h=veh?60:own&&own.h||48;
        const see=s[0]>-8*G.S2&&s[0]<F.W*G.R+8*G.S2&&s[1]>8*G.S2&&s[1]-h*G.S2<F.H*G.R-6*G.S2;P.push({k,a,X,Z,veh,own,m,fr,s,h,see,z:a.z+(a.dz||0)});}
      for(const p of P){const {k,a}=p,q=st[k],d=q?Math.hypot(a.x-q.x,a.z-q.z):0;
        if(q&&p.see&&q.see&&!p.veh&&d>(a.draw?.6:.35))hit('jump',k,t,i,d.toFixed(2)+' paces');
        if(!q&&sinceCut<.6&&last[k]&&T-last[k].t<1.2&&p.see&&!p.veh){const e=Math.hypot(a.x-last[k].x,a.z-last[k].z);if(last[k].set===C.setN&&e>.75+(T-last[k].t)*1.9)hit('cutjump',k,t,i,e.toFixed(1)+' paces');}
        const w={x:a.x,z:a.z,see:p.see,sig:p.fr?p.fr.join():'',gd:0,fd:0,car:0,f:p.fr?p.fr[2]:0};
        if(q&&p.fr&&p.see){const walk=/^(walk|run)$/.test(p.fr[0]),px=d*K;if(w.sig===q.sig&&!walk&&d>.002)w.car=q.car+px;if(w.car>7)hit('slide',k,t,i,w.car.toFixed(0)+' px carried, '+p.fr[0]);
          if(walk&&p.fr.slice(0,2).join()===q.sig.split(',').slice(0,2).join()&&d>.01){const c=p.m.clips[p.fr[0]],nf=((c[p.fr[1]]||c.S)[1]-1)||8;w.gd=q.gd+px;w.fd=q.fd+((w.f-q.f)%nf+nf)%nf;const want=p.own?K/((p.fr[1]==='N'||p.fr[1]==='S')&&p.own.ns||p.own.fpm||10.7):K*2.6/(p.fr[0]==='run'?18:17);
            if(w.gd>64){const got=w.gd/Math.max(.1,w.fd);if(got>want*1.35||got<want*.65)hit('slide',k,t,i,got.toFixed(1)+' px a frame, drawn for '+want.toFixed(1));w.gd=w.fd=0;}}
          else if(walk&&d<=.002&&!a.pose)w.run=(q.run||0)+1;if(w.run===4)hit('slide',k,t,i,'steps on the spot');}
        st[k]=w;last[k]={x:a.x,z:a.z,t:T,set:C.setN};if(!p.see)delete last[k];}
      if(C.fade.v>.6)continue;
      // ---- under the words, and cut by them
      if((C.say||C.ask)){const key=C.say||C.ask;if(key!==boxFor){boxFor=key;boxT=T;box=null;}if(T-boxT>.5){if(!box||n%30===0){const u=innerWidth/VW,r=e=>{const b=e.getBoundingClientRect();return b.width?[b.left/u,b.top/u-F.Y,b.right/u,b.bottom/u-F.Y].map(v=>v*G.R):null;},U=CUT3.ui;const b=U.bust&&U.bust.style.display!=='none'?r(U.bust):null;box=[r(U.say),b&&[b[0]+(b[2]-b[0])*.16,b[1]+(b[3]-b[1])*.12,b[2]-(b[2]-b[0])*.16,b[3]]];}
          // (at a table of twenty somebody always sits where the words are: there, only who speaks, moves, shows something or is looked at counts)
          const crowd=P.filter(p=>!p.a.draw).length>12,bt=JSON.stringify(C.beats[C.i]||{});
          for(const p of P){if(p.a.draw||!p.see||(crowd&&p.k!=='you'&&!bt.includes('"'+p.k+'"')))continue;const hx0=p.s[0]-8*G.S2,hx1=p.s[0]+8*G.S2,hy0=p.s[1]-p.h*G.S2,hy1=hy0+17*G.S2,ar=(hx1-hx0)*(hy1-hy0);if(hx1<0||hx0>F.W*G.R)continue;const ov=b=>b?Math.max(0,Math.min(hx1,b[2])-Math.max(hx0,b[0]))*Math.max(0,Math.min(hy1,b[3])-Math.max(hy0,b[1]))/ar:0,w=ov(box[0]),b=ov(box[1]);if(Math.max(w,b)>.3)hit('box',p.k,t,i,(Math.max(w,b)*100).toFixed(0)+'% under the '+(w>=b?'words':'portrait')+(C.say&&C.say.who===p.k?', and speaks':''));}
          for(const p of P)if(!p.a.draw&&p.see&&(C.say&&C.say.who===p.k||p.k==='you')){const end=Math.min(F.H*G.R,box[0]&&p.s[0]>box[0][0]&&p.s[0]<box[0][2]?box[0][1]:1e9),v=(end-(p.s[1]-p.h*G.S2))/(p.h*G.S2),hd=(p.s[1]-p.h*G.S2)/G.S2;if(v>.2&&v<.8)hit('cut',p.k,t,i,((1-v)*100).toFixed(0)+'% of them below the edge');if(hd<-3)hit('cut',p.k,t,i,(-hd).toFixed(0)+' px of the head over the edge','h');}}}else boxFor=null;
      if(!roomed){roomed=1;for(const [k,w] of __room(C))hit('room',k,t,i,w,w);}
      if(n%12)continue;
      __own(C,(k,w)=>hit('room',k,t,i,w,w));
      // ---- in a thing, or behind one
      const L=[];for(const p of P)if(!p.veh||1)L.push({z:p.z,who:p.k,p,draw(g,bx,by){const a=p.a,sh=a.sh;a.sh=false;C.px=x=>Math.round(ox+x*K)-bx;C.py=z=>Math.round(oz+z*K)-by;try{cut3Who(g,a,p.X-bx,p.Z-by,C);}finally{a.sh=sh;}},r:[p.X-(p.veh?90:26),p.Z-(p.veh?110:74),p.X+(p.veh?90:26),p.Z+(p.veh?60:4)]});
      const thing=(s,o,x,z,dz,f)=>{const m=SPR[s];if(!m||!m.fw)return;const X=Math.round(ox+x*K),Z=Math.round(oz+z*K)-(o.lift||0);L.push({z:z+(dz||0),who:o.as||s,flat:ground.test(s)||o.kind==='flat'||o.kind==='deco',r:[X-(m.ax===undefined?m.fw/2:m.ax),Z-(m.ay===undefined?m.fh:m.ay),X+m.fw-(m.ax||0),Z+m.fh-(m.ay||0)],draw(g,bx,by){drawSpr(s,X-bx,Z-by,o.clip,o.dir||'S',f||0,{ctx:g,flip:o.flip,scale:o.scale});}});};
      if(C.real){for(const o of OBJ)if(!o.hide&&(o.room||null)===(S.room||null)){const x=o.x-C.o.x,z=o.z-C.o.z;if(Math.abs(x-c.x)<14&&Math.abs(z-c.z)<12)thing(o.spr,o,x,z,0,0);}}
      else for(const o of C.props||[])if(!o.if||o.if(C)){if(o.s)thing(o.s,o,o.x||0,o.z||0,o.dz,o.f);else if(o.draw)L.push({z:(o.z||0)+(o.dz||0),who:'prop@'+(o.x||0).toFixed(1)+','+(o.z||0).toFixed(1),r:[Math.round(ox+(o.x||0)*K)-110,Math.round(oz+(o.z||0)*K)-110,Math.round(ox+(o.x||0)*K)+110,Math.round(oz+(o.z||0)*K)+30],draw(g,bx,by){C.px=x=>Math.round(ox+x*K)-bx;C.py=z=>Math.round(oz+z*K)-by;o.draw(g,C.px(o.x||0),C.py(o.z||0),t,C,o);}});}
      for(const f of C.fx)if(f.draw&&!f.ground&&!f.over&&!f.bits&&!f.life)L.push({z:(f.z||0)+(f.dz||0),who:f.key||f.n||'fx',fx:1,r:[Math.round(ox+(f.x||0)*K)-150,Math.round(oz+(f.z||0)*K)-150,Math.round(ox+(f.x||0)*K)+150,Math.round(oz+(f.z||0)*K)+60],draw(g,bx,by){C.px=x=>Math.round(ox+x*K)-bx;C.py=z=>Math.round(oz+z*K)-by;C.bw=C.bh=N;f.draw(g,C.px(f.x||0),C.py(f.z||0),t,C,f);}});
      for(const p of P){if(p.a.draw&&!p.veh||!p.see)continue;const me=L.find(l=>l.p===p),bx=p.X-(N>>1),by=p.Z-(p.veh?120:130),near=L.filter(l=>l!==me&&l.r[2]>me.r[0]&&l.r[0]<me.r[2]&&l.r[3]>me.r[1]&&l.r[1]<me.r[3]&&!l.flat);if(!near.length)continue;
        const key=[p.X,p.Z,p.fr&&p.fr.join(),near.map(l=>l.who+l.r[0]+','+l.r[1]).join()].join();let q=names.get(key);if(!q){q=[];clr(ga);try{me.draw(ga,bx,by);}catch(e){}const M=bits(ga);if(M.n<40){names.set(key,q);continue;}
          const top=M.t,head=p.veh?0:17;let hn=0;for(let j=top*N;j<(top+head)*N;j++)hn+=M.m[j];
          for(const l of near){clr(gb);try{l.draw(gb,bx,by);}catch(e){}const B=bits(gb);let o=0,oh=0;for(let j=0;j<N*N;j++)if(M.m[j]&&B.m[j]){o++;if(j<(top+head)*N)oh++;}if(o)q.push({who:l.who,dz:l.z-p.z,o:o/M.n,oh:hn?oh/hn:0,rel:o/Math.min(M.n,B.n),veh:!!(l.p&&l.p.veh),per:!!l.p,fx:l.fx});}names.set(key,q);if(names.size>4000)names.clear();}
        const seat=p.a.pose&&/^sit/.test(p.a.pose.n)||p.fr&&/^(sit|sup)/.test(p.fr[0]);let fc=0,bd=0,fw='',bw='';
        for(const e of q){if(e.fx&&e.o<.5&&e.oh<.34)continue;if(Math.abs(e.dz)<.34&&(e.per?e.rel:e.o)>.33&&!seat&&!p.a.rise&&!(e.veh&&p.a.rise)&&!(C.def.hall&&e.who==='v3_agnes')&&!(e.who==='v3_chalkboard'&&p.a.dir==='N'))hit('in',p.k,t,i,((e.per?e.rel:e.o)*100).toFixed(0)+'% in '+e.who,e.who);if(e.dz>0){if(e.oh>fc){fc=e.oh;fw=e.who;}if(e.o>bd){bd=e.o;bw=e.who;}}}
        if(fc>.34)hit('cover?',p.k,t,i,(fc*100).toFixed(0)+'% of the face behind '+fw,'f');else if(bd>(seat?.75:.55))hit('cover?',p.k,t,i,(bd*100).toFixed(0)+'% behind '+bw,'b');}
    }
    const stuck=!!CUT3.cur;if(stuck){cut3Skip();for(let i=0;i<200&&CUT3.cur;i++)cut3Tick(1/20);}CUT3.auto=0;
    const out=[];for(const e of E){const T=e.t1-e.t0;if(e.k==='cover?'){if(T<1)continue;e.k='cover';}if(e.k==='shake'&&(e.n<2||T<.15&&parseFloat(e.w)<1)||e.k==='in'&&T<.3||e.k==='zoom'&&T<.15||(e.k==='box'||e.k==='cut')&&T<.3)continue;out.push([e.k,e.who,+e.t0.toFixed(1),+T.toFixed(1),e.i,e.w]);}
    return JSON.stringify({id,t:+(n/60).toFixed(1),stuck,E:out,where});};})()`;
(async()=>{const b=await chromium.launch(chip?{args:['--enable-unsafe-swiftshader']}:{}),sum={},rows=[];let bad=0;
  for(const name of views){const ctx=await b.newContext(VIEWS[name]);await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());const pg=await ctx.newPage(),errs=[];pg.on('pageerror',e=>errs.push(String(e.stack||e).slice(0,240)));
    const ev=c=>pg.evaluate(c=>__game.ev(c),c);await pg.goto(url,{timeout:300000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:300000});
    await ev(`(()=>{startCine=()=>{};GDA.shown=true;$('title').hidden=true;S.mode='play';if(typeof val3New==='function')try{val3New();}catch(e){}S.hour=11;S.paused=false;fade(0);setInterval=()=>0;CUT3.manual=true;CUT3.mute=true;CUT3.keepArt=1;CUT3.flat=1;CUT3.glAny=${chip?1:0};window.__lose=${A.includes('--lose')?1:0};for(const d of Object.values(CUT3.scenes))cut3Fetch(d.beats);for(const d of Object.values(CUT3.sets))if(d.wide)cut3Got(CUT3.wides[d.wide]);})()`);
    for(let i=0;i<200&&!(await ev(`Object.values(CUT3_IM).every(im=>im.complete||im.bad)`));i++)await pg.waitForTimeout(100);
    // the page's own pictures stop: from here on time is ours
    await pg.evaluate(()=>{window.requestAnimationFrame=()=>0;});if(!onlyCourse)await ev(GEO);await ev(IN);
    if(!onlyCourse&&name===views[0]&&!only.length&&!/^[2-9]/.test(part))for(const [k,w] of JSON.parse(await ev('__items()'))){bad++;sum.item=sum.item||{};sum.item[name]=(sum.item[name]||0)+1;rows.push([name,'held things','item',k,0,w,0,0]);console.log(`  item    ${k} | ${w}`);}
    let ids=(await ev('Object.keys(CUT3.scenes).join()')).split(',').filter(k=>!only.length||only.includes(k));if(part){const [i,n]=part.split('/').map(Number);ids=ids.filter((_,j)=>j%n===i-1);}
    for(const id of ids){const t0=Date.now(),seen=new Set(),asks=await ev(`(L=>L.some(b=>b.ask))(CUT3.scenes[${JSON.stringify(id)}].beats)`);let L=[],T=0,at='';
      for(const pick of asks&&!onlyCourse?[0,1]:[0]){let r;try{r=await ev(onlyCourse?`__course(${JSON.stringify(id)})`:`__check(${JSON.stringify(id)},${pick})`);}catch(e){r='none';errs.push(id+': '+String(e.message).slice(0,300));await ev('CUT3.cur&&cut3Close(CUT3.cur,true)').catch(()=>0);}if(r==='none'){bad++;console.log(`  ${name} ${id}: COULD NOT PLAY`);continue;}const q=JSON.parse(r);T=q.t;at=q.where||at;if(q.stuck){bad++;console.log(`  ${name} ${id}: never ends`);}for(const e of q.E){const k=[e[0],e[1],e[4],e[5].replace(/^[\d.]+/,'')].join();if(!seen.has(k)){seen.add(k);L.push(e);}}}
      const c={};for(const e of L){c[e[0]]=(c[e[0]]||0)+1;sum[e[0]]=sum[e[0]]||{};sum[e[0]][name]=(sum[e[0]][name]||0)+1;rows.push([name,id,...e]);}bad+=L.length;
      console.log(`  ${name} ${id}${at?' in '+at:''}: ${T} s, ${L.length?JSON.stringify(c).replace(/["{}]/g,''):'clean'} (${((Date.now()-t0)/1000).toFixed(1)} s)`);
      const nk={};for(const e of L){nk[e[0]]=(nk[e[0]]||0)+1;if(!all&&nk[e[0]]>3)continue;console.log(`      ${e[0].padEnd(7)} ${e[1]} | ${e[2]} s for ${e[3]} | beat ${e[4]} | ${e[5]}`);}}
    if(errs.length){bad++;console.log(`  ${name} page errors: ${errs.slice(0,3).join('\n    ')}`);}await ctx.close();}
  await b.close();if(json)fs.writeFileSync(json,rows.map(r=>JSON.stringify(r)).join('\n'));
  for(const k of Object.keys(sum).sort())console.log(k.padEnd(8),JSON.stringify(sum[k]).replace(/["{}]/g,''));console.log(bad?`${bad} FOUND`:'ALL STEADY');process.exit(bad?1:0);})().catch(e=>{console.log('ERR',String(e.stack||e).slice(0,500));process.exit(1);});
