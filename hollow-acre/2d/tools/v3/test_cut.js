/* The cutscenes' test (src/cut3.js, src/cut3scenes.js): every scene plays to its end, and is skipped at once, in the middle and near the end,
   on a desktop and an upright phone. Each way must give the same game back (the player, the people, the camera, the controls, the save) and
   call done once, with no page error. Then the player's own keys, taps and hold-to-skip are driven for real on one scene.
   Then the watch: every step of every scene, nobody jumps, slides, appears, vanishes or turns on the spot (WATCH, below). --watch: only that, and all it saw.
   Usage: node tools/v3/test_cut.js [url of a build] [scene ...] [--phone | --desktop] [--watch]     (playwright; the build served over http) */
const {chromium}=require('playwright');
const url=(process.argv[2]||'http://127.0.0.1:8941/test2d_rel367.html')+'?v3=1&sh=1',only=process.argv.slice(3).filter(a=>a[0]!=='-'),on=process.argv.includes('--phone')?'phone':process.argv.includes('--desktop')?'desktop':'',watch=process.argv.includes('--watch');
let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('  FAIL',m);}};
const SNAP=`(()=>{const st=JSON.stringify(S,(k,v)=>k==='mode'||k==='flashlight'?undefined:v);let h=0;for(let i=0;i<st.length;i++)h=(h*31+st.charCodeAt(i))|0;
  return JSON.stringify({mode:S.mode,paused:!!S.paused,s:h,P:[P.x,P.z,P.dir,P.clip,!!P.anim],npc:npcs.map(n=>+!!n.vis).join(''),H:H.vis,cine:cine===null,hud:['hud','buttons','title'].map(k=>$(k).hidden).join(),ctl:joy.x+','+joy.y+','+Object.values(keys).some(Boolean),on:!!CUT3.cur});})()`;
// ---- the watch (the owner, OWNER_QUEUE 106: nobody teleports). It plays a scene in steps of 1/30 s with a pen that draws nothing and only notes where it would,
// and looks at every person, animal and thing on every step. Only a cut (a new picture, a jump of the camera, a dark screen) lets anything change place at once.
//   jump    further in one step than their pace can take them        slide   moving in a standing pose, or steps that don't match the ground
//   appear, vanish   inside the picture, with no cut                  turn    right about in one step
//   (whoever gets out of a car by its door, `out`, is drawn by the car until their feet are on the ground: vehicles3.js, veh3Car. The step in which they stand there themselves is no appearing)
//   start, stop      at full pace in one step, or from it             sit     down or up in one step, with nothing between
//   lift    their feet leave the line they stand on in one step       hand    a thing in the hand from nowhere, or gone from it (no give, reach or kneel)
//   thing   a thing of the scene jumps, or is there or gone at once    walls   walking through something solid (on the real ground)
const WATCH=`(()=>{const M=document.createElement('canvas');M.width=M.height=8;const g=M.getContext('2d');let ops=[],pt=null,al=1;const ids=new WeakMap();let nid=0;const idOf=o=>{if(!o||typeof o!=='object')return String(o);if(!ids.has(o))ids.set(o,++nid);return ids.get(o);};
  const T=(x,y)=>{const m=g.getTransform();return [m.a*x+m.c*y+m.e,m.b*x+m.d*y+m.f];};
  const alOf=s=>{if(typeof s!=='string')return .2;const m=/^rgba\\(.*,\\s*([\\d.]+)\\s*\\)$/.exec(s);return m?+m[1]:1;};
  const rec=(k,x,y,w,h,a,sig)=>{const A=T(x,y),B=T(x+w,y+h);ops.push({k,x0:Math.min(A[0],B[0]),y0:Math.min(A[1],B[1]),x1:Math.max(A[0],B[0]),y1:Math.max(A[1],B[1]),a:a*g.globalAlpha,sig});};
  g.fillRect=(x,y,w,h)=>{if(w>0&&h>0&&typeof g.fillStyle==='string')rec('r',x,y,w,h,alOf(g.fillStyle));};g.strokeRect=(x,y,w,h)=>rec('r',x,y,w,h,1);g.clearRect=()=>{};g.putImageData=()=>{};
  g.drawImage=(im,...q)=>{const [sx,sy,sw,sh,x,y,w,h]=q.length>=8?q:q.length>=4?[0,0,0,0,...q]:[0,0,0,0,q[0],q[1],im.width||0,im.height||0];rec('i',x,y,w,h,1,idOf(im)+':'+(sx|0)+','+(sy|0));};
  const P=(x,y)=>{const q=T(x,y);if(!pt)pt=[q[0],q[1],q[0],q[1]];else{pt[0]=Math.min(pt[0],q[0]);pt[1]=Math.min(pt[1],q[1]);pt[2]=Math.max(pt[2],q[0]);pt[3]=Math.max(pt[3],q[1]);}};
  g.beginPath=()=>{pt=null;};g.moveTo=P;g.lineTo=P;g.quadraticCurveTo=(a,b,c,d)=>P(c,d);g.bezierCurveTo=(a,b,c,d,e,f)=>P(e,f);g.rect=(x,y,w,h)=>{P(x,y);P(x+w,y+h);};g.arc=(x,y,r)=>{P(x-r,y-r);P(x+r,y+r);};g.ellipse=(x,y,r,s)=>{P(x-r,y-s);P(x+r,y+s);};g.closePath=()=>{};g.clip=()=>{};
  const ink=s=>{if(pt)ops.push({k:'p',x0:pt[0],y0:pt[1],x1:pt[2],y1:pt[3],a:alOf(s)*g.globalAlpha});};g.fill=()=>ink(g.fillStyle);g.stroke=()=>ink(g.strokeStyle);
  const pen=f=>{ops=[];g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;f(g);const v=ops;ops=[];return v;};
  const box=(L,lim)=>{let b=null;for(const o of L){if(o.a<(lim||.3))continue;if(!b)b=[o.x0,o.y0,o.x1,o.y1];else{b[0]=Math.min(b[0],o.x0);b[1]=Math.min(b[1],o.y0);b[2]=Math.max(b[2],o.x1);b[3]=Math.max(b[3],o.y1);}}return b;};
  const OPP={N:'S',S:'N',E:'W',W:'E'},HN=new Map(Object.entries(CUT3_H).map(([k,v])=>[v,k]));
  window.__watch=(id,pick,own)=>{const E=[],say=(k,who,t,what)=>{const l=[...E].reverse().find(e=>e[0]===k&&e[1]===who);if(l&&t-l[4]<.4){l[4]=t;l[5]++;return;}E.push([k,who,+t.toFixed(2),what,t,1]);};
    CUT3.auto=1.4;CUT3.pick=pick;CUT3.stage=own?1:0;S.mode='play';S.paused=false;if(!cut3Play(id,()=>{}))return 'none';
    const st={},th={},pr={},dt=1/30;let cam=null,wide0=null,set0=null,n=0,frames=0,last=null,ob=null;const seen=new Set();
    while(CUT3.cur&&n++<30*400){const C0=CUT3.cur;cut3Step(C0,dt);const C=CUT3.cur;if(!C||C.phase!=='play'){if(!C)break;cam=null;continue;}if(C.pre)C.pre.length=0;frames++;
      const F=C.frame=cut3Frame(),t=C.t;let mix=0;if(C.wide){const w=C.wide;let u=cut3Cl(w.t/w.T,0,1);if(w.dir<0)u=1-u;mix=w.T?cut3Cl((u-.16)/.4,0,1):1;}
      const c={x:C.cam.x,z:C.cam.z,k:C.cam.k},dark=C.fade.v>=.97||C.flash>0,hid=dark||mix>=1;
      const cut=!cam||hid||Math.hypot(c.x-cam.x,c.z-cam.z)>.5||Math.max(c.k/cam.k,cam.k/c.k)>1.18||C.setN!==set0;cam=hid?null:c;set0=C.setN;
      if(hid){for(const o of [st,th,pr])for(const k in o)delete o[k];ob=null;last=null;continue;}
      const inn=(X0,Y0,X1,Y1)=>{const A=cut3Scr(C,X0/32,Y0/32),B=cut3Scr(C,X1/32,Y1/32);return B[0]>2&&A[0]<F.W-2&&B[1]>2&&A[1]<F.H-2;};
      C.px=x=>Math.round(x*32);C.py=z=>Math.round(z*32);C.bx=C.by=-4096;C.bw=C.bh=8192;
      // people and animals
      const now=new Set();for(const [k,a] of Object.entries(C.act)){if(!a.vis||a.alpha<.05)continue;const X=a.x*32,Z=a.z*32;let L=[];const pz=a.pose&&Object.assign({},a.pose);try{L=pen(g=>cut3Who(g,a,Math.round(X),Math.round(Z),C));}catch(e){say('error',k,t,String(e).slice(0,90));}
        const b=box(L);if(!b)continue;now.add(k);const see=inn(b[0]+4,b[1]+4,b[2]-4,b[3]-2),own3=!a.draw&&a.s===a.id?cut3Person(a.id,a.skin==='black'):null,m=!a.draw&&SPR[own3?own3.use:a.s];
        const im=L.filter(o=>o.k==='i'),fr=a.draw?null:own3?cut3FrmOwn(a,own3,C):m?cut3Frm(a,m,C):null,sig=fr?fr.join():im.map(o=>o.sig).join('|')+'#'+L.length;
        const vehicle=a.hw!==undefined&&!!a.draw,bx=a.draw&&!vehicle?(b[0]+b[2])/2:X,by=a.draw&&!vehicle?b[3]:Z;const hold=!a.draw&&a.hold?(L.length>(a.sh?2:1)?HN.get(a.hold)||'thing':null):null;
        const p=st[k],q={x:bx,z:by,see,sig,c:fr&&fr[0],d:fr?fr[1]:null,f:fr?fr[2]:0,lift:a.lift||0,hold,v:a.v||0,run:p?p.run:0,sx:p?p.sx:bx,sz:p?p.sz:by,same:p&&p.sig===sig?p.same+1:0,pose:a.pose&&a.pose.n||'',pt:a.pose?t:p?p.pt:-9,t,fd:0,gd:0,al:a.alpha,draw:!!a.draw,car:vehicle};
        if(/^(give|sitgive|reach|kneel|earth|raise|lift|both)$/.test(q.pose))q.gt=t;else q.gt=p?p.gt||-9:-9;
        if(!p){if(!cut&&see&&last&&a.alpha>.5&&!Object.values(C.act).some(o=>(a.rise&&o.hw!==undefined||o.out!==undefined&&C.t-o.out<2)&&Math.hypot(o.x-a.x,o.z-a.z)<2))say('appear',k,t,'at '+a.x.toFixed(1)+','+a.z.toFixed(1));}
        else if(!cut&&!see&&!p.see){q.v=Math.hypot(q.x-p.x,q.z-p.z)/32/dt;q.sx=q.x;q.sz=q.z;}   /* (out of the picture: only their pace is kept) */
        else if(!cut){const d=Math.hypot(q.x-p.x,q.z-p.z),lim=vehicle?Math.max(4,Math.max(Math.abs(a.v||0),p.v)*dt*32*1.6+3):a.draw?14:Math.max(3,(a.sp||1.6)*dt*32*1.5+1.2);q.v=d/32/dt;
          if(d>lim)say('jump',k,t,(d/32).toFixed(2)+' m in one step');
          else{const step=fr&&(fr[0]==='walk'||fr[0]==='run');
            // the same drawing carried along
            if(q.sig!==p.sig){q.sx=q.x;q.sz=q.z;}else if(Math.hypot(q.x-p.sx,q.z-p.sz)>(q.car?1e9:fr?7:9)){say('slide',k,t,(fr?fr[0]+(a.pose?' ('+a.pose.n+')':''):'one drawing')+' carried '+Math.hypot(q.x-p.sx,q.z-p.sz).toFixed(0)+' px');}
            // the steps against the ground: over each metre, how many frames
            if(q.d!==p.d)q.gd=q.fd=0;else if(step&&p.c===fr[0]&&d>.01){const nf=((m.clips[fr[0]][fr[1]]||m.clips[fr[0]].S)[1]-1)||8;q.gd=p.gd+d;q.fd=p.fd+((q.f-p.f)%nf+nf)%nf;const px=own3?32/((q.d==='N'||q.d==='S')&&own3.ns||own3.fpm||10.7):32*2.6/(fr[0]==='run'?18:17);if(q.gd>48){const got=q.gd/Math.max(.1,q.fd);if(got>px*1.3||got<px*.7)say('slide',k,t,'feet: '+got.toFixed(1)+' px a frame, drawn for '+px.toFixed(1));q.gd=q.fd=0;}}
            if(step&&d<.01&&p.v<.01)q.run=p.run+1;else q.run=0;if(q.run===5)say('slide',k,t,'steps on the spot');}
          if(p.d&&q.d&&OPP[p.d]===q.d)say('turn',k,t,p.d+' to '+q.d);
          if(!a.draw){if(q.v-p.v>.75)say('start',k,t,p.v.toFixed(1)+' to '+q.v.toFixed(1)+' m/s');if(p.v-q.v>.75)say('stop',k,t,p.v.toFixed(1)+' to '+q.v.toFixed(1)+' m/s');}
          if(Math.abs(q.lift-p.lift)>2.01)say('lift',k,t,p.lift.toFixed(0)+' to '+q.lift.toFixed(0)+' px');
          const sit=c=>/^(sit|sup)/.test(c||'');if(!a.draw&&sit(q.c)!==sit(p.c)&&!a.bend)say('sit',k,t,sit(q.c)?'down at once':'up at once');
          if(a.tk)q.tk=t;else q.tk=p.tk;const near=Object.entries(C.act).some(([n,o])=>{const z=st[n];return n!==k&&z&&Math.hypot(o.x-a.x,o.z-a.z)<2&&(q.hold?z.hold===q.hold&&o.hold!==a.hold:o.hold&&HN.get(o.hold)===p.hold&&z.hold!==p.hold);});   /* (a pose alone is no excuse: a thing is taken out, put away, or goes from hand to hand) */
          if(q.hold!==p.hold&&!(t-(q.tk===undefined?-9:q.tk)<.1)&&!near)say('hand',k,t,q.hold?q.hold+' out of nowhere':p.hold+' gone');
          const seat=C.beats.slice(C.i,C.i+3).some(b=>b.pose&&/^(sit|sup)/.test(b.pose[k]||''));if(C.real&&a.path&&!seat&&!a.draw&&see&&typeof collide==='function'){const w={x:C.o.x+a.x,z:C.o.z+a.z},x0=w.x,z0=w.z;try{collide(w,.18);}catch(e){}const off=Math.hypot(w.x-x0,w.z-z0),e=a.path[a.path.length-1],v={x:C.o.x+e[0],z:C.o.z+e[1]};try{collide(v,.18);}catch(_){}   /* (a seat they are on their way to sit on is not a wall) */
            if(off>.14&&Math.hypot(v.x-C.o.x-e[0],v.z-C.o.z-e[1])<.05)say('walls',k,t,off.toFixed(2)+' m into something at '+a.x.toFixed(1)+','+a.z.toFixed(1));}}
        st[k]=q;}
      for(const k in st)if(!now.has(k)){if(!cut&&st[k].see&&st[k].al>.5&&!(C.trk!==undefined&&t-C.trk<.3))/* (C.trk: he's getting in, and the truck draws him) */say('vanish',k,t,'at '+(st[k].x/32).toFixed(1)+','+(st[k].z/32).toFixed(1));delete st[k];}
      // the things a scene draws
      const tn=new Set(),one=(tab,key,name,f,o)=>{tn.add(key);let L=[];try{L=pen(f);}catch(e){return;}const b=box(L,.45),p=tab[key];if(!b||b[2]-b[0]<3||b[3]-b[1]<3||b[2]-b[0]>900){tab[key]={b:null};return;}const see=inn(...b),q={b,see,x:(b[0]+b[2])/2,y:(b[1]+b[3])/2,w:b[2]-b[0],h:b[3]-b[1],n:L.length};
          if(!cut&&last){if(!(p&&p.b)){if(see&&q.w*q.h>=20)say('thing',name,t,'there at once, '+q.w.toFixed(0)+'x'+q.h.toFixed(0)+' px at '+(q.x/32).toFixed(1)+','+(q.y/32).toFixed(1));}
            else if((see||p.see)&&Math.hypot(q.x-p.x,q.y-p.y)>9&&Math.abs(q.w-p.w)<4&&Math.abs(q.h-p.h)<4)say('thing',name,t,'jumps '+Math.hypot(q.x-p.x,q.y-p.y).toFixed(0)+' px');}
          tab[key]=q;};
      const nm=f=>f.key||f.n||(f.draw&&f.draw.name&&f.draw.name!=='draw'?f.draw.name:'')||String(f.draw).replace(/\\s+/g,'').slice(0,46);
      for(const f of C.fx)if(f.draw&&!f.bits&&!f.life)one(th,'f'+idOf(f),nm(f),g=>f.draw(g,C.px(f.x||0),C.py(f.z||0),C.t,C,f));
      if(!C.real)for(const o of C.props||[])if(!o.bits){const ok=!o.if||o.if(C);one(pr,'p'+idOf(o),(o.s||nm(o))+'@'+(o.x||0).toFixed(1)+','+(o.z||0).toFixed(1),g=>{if(ok){if(o.draw)o.draw(g,C.px(o.x||0),C.py(o.z||0),C.t,C,o);else drawSpr(o.s,C.px(o.x||0),C.py(o.z||0)-(o.lift||0),o.clip,o.dir||'S',o.f||0,{ctx:g,scale:o.scale,alpha:o.alpha});}});}
      for(const tab of [th,pr])for(const key in tab)if(!tn.has(key)){const p=tab[key];if(p.b&&!cut&&p.see&&last&&p.w*p.h>=20)say('thing',p.name||key,t,'gone at once, '+p.w.toFixed(0)+'x'+p.h.toFixed(0)+' px at '+(p.x/32).toFixed(1)+','+(p.y/32).toFixed(1));delete tab[key];}
      for(const f of C.fx)if(th['f'+idOf(f)])th['f'+idOf(f)].name=nm(f);
      // what stands in the real place and is changed under the scene
      if(C.real){const m=new Map();for(const o of OBJ){const x=o.x-C.o.x,z=o.z-C.o.z;if(Math.abs(x-c.x)>16||Math.abs(z-c.z)>14)continue;const h=!!o.hide;m.set(o,[h?'':o.spr,x,z]);}
        if(ob&&!cut)for(const [o,q] of m){const p=ob.get(o),sp=SPR[o.spr],w=sp?(sp.fw||20):20,hh=sp?(sp.fh||20):20,see=inn(q[1]*32-w/2,q[2]*32-hh,q[1]*32+w/2,q[2]*32);if(!see)continue;if(p&&(!p[0])!==(!q[0]))say('thing',o.spr,t,q[0]?'there at once':'gone at once');else if(p&&Math.hypot(p[1]-q[1],p[2]-q[2])>.3)say('thing',o.spr,t,'jumps '+Math.hypot(p[1]-q[1],p[2]-q[2]).toFixed(1)+' m');}
        ob=m;}
      last=1;}
    let stuck=!!CUT3.cur;if(stuck){cut3Skip();for(let i=0;i<200&&CUT3.cur;i++)cut3Tick(1/20);}CUT3.stage=0;CUT3.auto=1.6;CUT3.pick=0;
    return JSON.stringify({id,frames,stuck,E:E.map(e=>e.slice(0,4).concat(e[5]))});};})()`;
// the talk box's portrait stands on its left end: nobody, and no post, cross or tree, may be right behind it (it would seem to grow out of the head)
const BEHIND=`(()=>{window.__behind=id=>{const E=[],seen=new Set();CUT3.auto=1.6;CUT3.pick=0;CUT3.stage=0;S.mode='play';S.paused=false;if(!cut3Play(id,()=>{}))return '[]';
  for(let i=0;i<12000&&CUT3.cur;i++){cut3Step(CUT3.cur,1/20);const C=CUT3.cur;if(!C||!C.say||C.wide||C.boxY===undefined||C.say.wt<1.2||seen.has(C.say))continue;seen.add(C.say);
    const F=C.frame,k=C.cam.k,b=CUT3.ui.say.getBoundingClientRect(),z=port3Size(CUT3.ui.say),q=F.W/innerWidth,x0=b.left*q,x1=x0+z.w*q,y1=C.boxY,y0=y1-z.h*q,u=C.up*PPM*k,m=F.H*cut3Mid(),L=[];
    const hit=(n,X,Y,hw,h)=>{const ox=Math.min(X+hw*k,x1)-Math.max(X-hw*k,x0),oy=Math.min(Y,y1)-Math.max(Y-h*k,y0);if(ox>7*k&&oy>7*k)L.push([n,Math.round(ox/k),Math.round(oy/k)]);};
    for(const p of cut3Folk(C))hit(p.a.id,p.X,p.Y-u,9,(p.Y-p.top)/k);
    const T=(s,x,z)=>{const sp=SPR[s];if(!sp)return;const fw=sp.fw||20,fh=sp.fh||20;if(!(fh>36&&fw<44||/lamp|post|cross|pole|stake|tree|maple|oak|pine/.test(s)))return;hit(s,F.W/2+(x-C.cam.x)*PPM*k,m+(z-C.cam.z)*PPM*k-u,Math.min(fw/2,/tree|maple|oak|pine/.test(s)?8:12),fh);};
    if(C.real){for(const o of OBJ)if(!o.hide)T(o.spr,o.x-C.o.x,o.z-C.o.z);}else for(const o of C.props||[])if(o.s&&(!o.if||o.if(C)))T(o.s,o.x||0,o.z||0);
    if(L.length)E.push([C.i,C.say.who,L]);}
  if(CUT3.cur){cut3Skip();for(let i=0;i<200&&CUT3.cur;i++)cut3Tick(1/20);}return JSON.stringify(E);};})()`;
async function run(b,name,o){const ctx=await b.newContext(o);await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage(),errs=[];pg.on('pageerror',e=>errs.push(String(e.stack||e).slice(0,300)));pg.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|net::ERR|WebSocket|fonts\.g/.test(m.text()))errs.push(m.text().slice(0,300));});
  const ev=c=>pg.evaluate(c=>__game.ev(c),c);
  await pg.goto(url,{timeout:300000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:300000});
  await pg.evaluate(s=>{window.__snap=s;},SNAP);await ev(`(()=>{startCine=()=>{};GDA.shown=true;$('title').hidden=true;S.mode='play';if(typeof val3New==='function')try{val3New();}catch(e){}S.hour=11;S.paused=false;fade(0);setInterval=()=>0;CUT3.manual=true;CUT3.mute=true;CUT3.keepArt=1;window.__step=(id,skipAt,pick)=>{const a=eval(window.__snap);let n=0,sk=null;CUT3.auto=.05;CUT3.pick=pick;
    if(!cut3Play(id,s=>{n++;sk=s;}))return 'none';let t=0,q=0;const T=900;while(CUT3.cur&&t<T){if(skipAt>=0&&t>=skipAt){skipAt=-1;cut3Skip();}if((q++&7)&&skipAt!==0)cut3Step(CUT3.cur,1/20);else cut3Tick(1/20);t+=1/20;}return JSON.stringify({a,z:eval(window.__snap),t:+t.toFixed(1),n,sk,stuck:!!CUT3.cur});};})()`);
  const ids=(await ev('Object.keys(CUT3.scenes).join()')).split(',').filter(k=>!only.length||only.includes(k)),t0=Date.now();
  await ev(WATCH);let all=0;const kinds={};for(const id of ids){let n=0;const L=[];for(const [pick,own] of [[0,0],[1,0]]){if(pick&&!(await ev(`(()=>{const w=L=>L.some(b=>b.ask);return w(CUT3.scenes[${JSON.stringify(id)}].beats);})()`)))continue;
      const r=await ev(`__watch(${JSON.stringify(id)},${pick},${own})`);if(r==='none'){ok(0,`${name} ${id}: the watch could not play it`);continue;}const q=JSON.parse(r);for(const e of q.E){const k=e.slice(0,2).join()+Math.round(e[2]*2);if(L.some(l=>l.k===k))continue;L.push({k,e});n++;kinds[e[0]]=(kinds[e[0]]||0)+1;}}
    all+=n;if(watch||n)console.log(`  ${name} watch ${id}: ${n}`);for(const {e} of L)console.log(`      ${id} | ${e[2].toFixed(2)} s | ${e[1]} | ${e[0]}: ${e[3]}${e[4]>1?' (for '+e[4]+' steps)':''}`);}
  await ev(BEHIND);let bh=0;for(const id of ids){const q=JSON.parse(await ev(`__behind(${JSON.stringify(id)})`));bh+=q.length;for(const [i,who,L] of q)console.log(`      ${name} ${id} | beat ${i} | ${who} speaks | behind the portrait: ${L.map(l=>l[0]+' '+l[1]+'x'+l[2]).join(', ')}`);}console.log(`  ${name} portraits with something behind them: ${bh}`);
  console.log(`  ${name} watch, all scenes: ${all} ${JSON.stringify(kinds)}`);ok(!all,`${name}: the watch saw ${all}`);if(watch){ok(!errs.length,name+' page errors: '+errs.slice(0,4).join('\n    '));await ctx.close();return;}
  for(const id of ids){const go=async(at,pick)=>{const r=JSON.parse(await ev(`__step(${JSON.stringify(id)},${at},${pick||0})`)),{a,z}=r;
      ok(r.n===1&&!r.stuck,`${name} ${id} at ${at}: done ${r.n} times, stuck ${r.stuck}`);ok(r.sk===(at>=0),`${name} ${id} at ${at}: skipped=${r.sk}`);ok(z===a,`${name} ${id} at ${at}: not the same game after\n    ${a}\n    ${z}`);return r;};
    const full=await go(-1,0),T=full.t;await go(-1,1);if(await ev(`(d=>!!d.mark&&!d.real)(CUT3.scenes[${JSON.stringify(id)}])`)){await ev('CUT3.stage=1');await go(-1,0);await ev('CUT3.stage=0');}await go(0);await go(T*.5);await go(Math.max(.1,T-1.2));
    const lines=await ev(`(()=>{let n=0;const w=L=>{for(const b of L){if(b.say)n++;if(b.ask)n++,w(b.ask[0][1]||[]);}};w(CUT3.scenes[${JSON.stringify(id)}].beats);return n;})()`);ok(lines<=25,`${id}: ${lines} lines`);
    console.log(`  ${name} ${id}: ${T} s, ${lines} lines`);}
  const till=async(c,ms)=>{const t=Date.now();while(Date.now()-t<(ms||15000)){if(await ev('!!('+c+')'))return true;await pg.waitForTimeout(100);}return false;};   // (a phone's picture is slow to draw on a machine with no graphics card)
  // whoever is talking stands over the words, not behind them, and their head is in the picture
  for(const id of ids){const cv=JSON.parse(await ev(`(()=>{const L=[],seen=new Set();CUT3.auto=1.6;CUT3.pick=0;S.mode='play';cut3Play(${JSON.stringify(id)},()=>{});for(let i=0;i<9000&&CUT3.cur;i++){cut3Step(CUT3.cur,1/20);const C=CUT3.cur;if(!C||!C.say||C.wide||C.say.wt<1.2||seen.has(C.say))continue;seen.add(C.say);const u=C.up*PPM*C.cam.k,q=cut3Folk(C).find(p=>p.a.id===C.say.who);if(q)L.push([C.i,C.say.who,Math.round((q.Y-u-C.boxY)/C.cam.k),Math.round((q.top-u)/C.cam.k)]);}return JSON.stringify(L);})()`));
    const bad1=cv.filter(q=>q[2]>14||q[3]<0);ok(!bad1.length,`${name} ${id}: behind the words [beat, who, px of them hidden, px over their head]: ${JSON.stringify(bad1)}`);if(cv.length)console.log(`  ${name} ${id}: ${cv.length} speakers over the words`);}
  // on the real ground a cut is a cut: two frames after one, the game's camera is where the scene put it
  if(ids.includes('the_will')){const cc=JSON.parse(await pg.evaluate(()=>new Promise(r=>{const E=s=>__game.ev(s);E("CUT3.auto=1;S.mode='play';cut3Play('the_will',()=>{})");for(let i=0;i<6000&&E('CUT3.cur&&CUT3.cur.i<CUT3.cur.beats.length-1');i++)E('cut3Tick(1/30)');requestAnimationFrame(()=>requestAnimationFrame(()=>r(E("JSON.stringify([CUT3.cur?1:0,CUT3.cur&&CUT3.cur.cam.k,cam.x-CUT3.cur.o.x,CUT3.cur.cam.x])")))) ;})));
    ok(cc[0]===1&&cc[1]>=2&&Math.abs(cc[2]-cc[3])<.05,name+' a cut slides: '+JSON.stringify(cc));await ev('(()=>{cut3Skip();for(let i=0;i<90&&CUT3.cur;i++)cut3Tick(1/30);})()');}
  // a redrawn person: their own sheet, stride and black clothes when they're in; today's while they aren't
  const pp=JSON.parse(await ev(`(()=>{const P=CUT3.people={},a={id:'mae',s:'mae',clip:'walk',dir:'E',d:.3,st:3.21,t:0,ph:0,pose:null};P.mae={s:'nobody'};const none=cut3Person('mae');P.mae={s:'cora',fpm:10.7,walk:[1,8],h:46};const one=cut3Person('mae',true),w=cut3FrmOwn(a,one);P.mae.black='ida';const b=cut3Person('mae',true);a.clip='idle';const i=cut3FrmOwn(a,one);CUT3.people=null;return JSON.stringify([none,one&&one.use,one&&one.black,w,b&&b.use,b&&b.black,i]);})()`));
  ok(JSON.stringify(pp)==='[null,"cora",false,["walk","E",4],"ida",true,["walk","E",0]]',name+' a redrawn person: '+JSON.stringify(pp));
  // a new portrait: on the box's top edge, every pixel of it whole, the right sheet; and the old frame for whoever has none
  {const q=JSON.parse(await ev(`(()=>{const mk=c=>{const v=document.createElement('canvas');v.width=768;v.height=200;const g=v.getContext('2d');for(let i=0;i<6;i++){g.fillStyle='rgb('+(i*40)+','+c+',9)';g.fillRect(i*128+30,20,60,180);}v.complete=true;return v;};const K=[PORT3.who,PORT3.face,PORT3.im];
      PORT3.who={mae:{mourning:1,night:1,mourning_night:1}};PORT3.im={mae:mk(10),mae_mourning:mk(80),mae_night:mk(160),mae_mourning_night:mk(200)};const out=[];CUT3.auto=0;S.mode='play';
      for(const [set,skin] of [['day',null],['day','black'],['night',null],['night','black']]){const def={set:'black',light:set,cast:{mae:{at:[0,0,'S'],skin},otto:{at:[1,0,'S']}},beats:[{say:['mae','“One.”','sad']},{say:['otto','“Two.”']}]};CUT3.scenes.__p=def;cut3Play('__p',()=>{});for(let i=0;i<60&&!(CUT3.cur&&CUT3.cur.say);i++)cut3Tick(1/20);
        const U=CUT3.ui,c=U.bust,b=c.getBoundingClientRect(),s=U.say.getBoundingClientRect(),d=devicePixelRatio||1,p=[...c.getContext('2d').getImageData(60,100,1,1).data],n=b.width*d/128,whole=[n,b.left*d,b.top*d].every(v=>Math.abs(v-Math.round(v))<.02)&&Math.abs(b.height*d/200-n)<.01;
        const a=[p[0],p[1],whole?1:0,Math.abs(b.bottom-s.top)<=8*(parseFloat(getComputedStyle(U.say).zoom)||1)?1:0,Math.abs(b.left-s.left)<1?1:0,b.top>=0?1:0];CUT3.cur.say.n=1e4;for(let i=0;i<9;i++)cut3Tick(1/20);cut3Next();for(let i=0;i<20;i++)cut3Tick(1/20);a.push(c.style.display,U.say.classList.contains('none')?1:0);out.push(a);cut3Skip();for(let i=0;i<200&&CUT3.cur;i++)cut3Tick(1/20);}
      delete CUT3.scenes.__p;[PORT3.who,PORT3.face,PORT3.im]=K;return JSON.stringify(out);})()`));
    ok(JSON.stringify(q)===JSON.stringify([10,80,160,200].map(c=>[120,c,1,1,1,1,'none',0])),name+' the new portraits [face, sheet, whole pixels, on the edge, at its end, in the picture, gone for the next, the old one framed]: '+JSON.stringify(q));}
  // the cursed face: a picture of its own, one frame for day, funeral, night and the funeral by night; whoever has none shows the cold one
  {const q=JSON.parse(await ev(`(()=>{const mk=(c,w)=>{const v=document.createElement('canvas');v.width=w;v.height=200;const g=v.getContext('2d');for(let i=0;i<w/128;i++){g.fillStyle='rgb('+(i*40)+','+c+',9)';g.fillRect(i*128+30,20,60,180);}v.complete=true;return v;},K=[PORT3.who,PORT3.im,port3Kind],o=[];
      PORT3.who={hale:{night:1,wrong:1},june:{night:1}};PORT3.im={hale:mk(10,768),hale_night:mk(80,768),hale_wrong:mk(200,512),june:mk(10,768)};const box=CUT3.ui.say,cv=port3New(box.parentNode,box,1),px=()=>[...cv.getContext('2d').getImageData(60,100,1,1).data].slice(0,2).join();
      try{for(const k of ['','mourning','night','mourning_night']){port3Kind=()=>k;port3Show(cv,box,'hale','wrong');o.push(px());}port3Kind=()=>'';port3Show(cv,box,'hale','angry');o.push(px());port3Show(cv,box,'june','wrong');o.push(px());}finally{port3Hide(cv);cv.bk.remove();cv.remove();[PORT3.who,PORT3.im,port3Kind]=K;}return JSON.stringify(o);})()`));
    ok(q.join(' ')==='0,200 40,200 80,200 120,200 200,10 200,10',name+' the cursed face by day, at the funeral, by night, both; and the cold one for who has none: '+q.join(' '));}
  // in full screen the corner's X and the scene's two buttons keep apart, and a thumb on "skip" is on "skip"
  {const fs=on=>pg.evaluate(on=>{if(on)Object.defineProperty(document,'fullscreenElement',{configurable:true,get:()=>document.body});else delete document.fullscreenElement;document.dispatchEvent(new Event('webkitfullscreenchange'));},on);await fs(true);const vp=pg.viewportSize();
    for(const [w,h] of [[vp.width,vp.height],[vp.height,vp.width]]){if(!o.hasTouch&&w<h)continue;await pg.setViewportSize({width:w,height:h});await ev(`CUT3.manual=false,CUT3.auto=0,S.paused=false,S.mode='play',CUT3.cur||cut3Play('his_chin',()=>{})`);await till(`CUT3.cur&&CUT3.cur.phase==='play'&&CUT3.cur.ctlN>12`,30000);const n0=await ev('CUT3.cur.ctlN');await till(`CUT3.cur.ctlN>${n0}+16`);
      const q=JSON.parse(await ev(`(()=>{cut3CtlShow();const R=e=>{const b=e.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom].map(Math.round);},s=R(CUT3.ui.sk),e=document.elementFromPoint((s[0]+s[2])/2,(s[1]+s[3])/2);return JSON.stringify([R($('fsX')),R(CUT3.ui.ctl),!!(e&&e.closest('.sk'))]);})()`)),[x,c,hit]=q;
      ok((x[2]-x[0]>10?c[2]<=x[0]-6:x[2]===x[0]&&c[2]<=w)&&c[0]>=0&&hit,`${name} ${w}x${h}: the X and the buttons: ${JSON.stringify(q)}`);console.log(`  ${name} ${w}x${h}: ${x[0]-c[2]} px between the buttons and the X`);}
    await pg.setViewportSize(vp);await ev('(()=>{cut3Skip();})()');await till('!CUT3.cur',20000);await fs(false);}
  // by hand: a tap or a key goes on, Esc tapped pauses, held it skips, and a scene over the game gives the controls back
  await ev(`CUT3.manual=false,CUT3.auto=0,S.paused=false,S.mode='play',window.__n=[],cut3Play('his_chin',s=>window.__n.push(s))`);
  await pg.waitForFunction(()=>__game.ev('!!(CUT3.cur&&CUT3.cur.say&&CUT3.cur.say.done)'),null,{timeout:45000}).catch(()=>ok(0,name+' no line came up'));const i0=await ev('CUT3.cur?CUT3.cur.i:-1');await pg.waitForTimeout(300);
  if(o.hasTouch)await pg.touchscreen.tap(180,300);else await pg.keyboard.press('Space');ok(await till(`CUT3.cur&&CUT3.cur.i>${i0}`),name+' a tap did not go on '+JSON.stringify([await pg.evaluate(()=>{const e=document.elementFromPoint(180,300);return e&&(e.id||e.className)}),await ev(`JSON.stringify(CUT3.cur?[CUT3.cur.i,CUT3.cur.phase,!!CUT3.cur.paused,CUT3.cur.say,CUT3.cur.t]:0)`)]));
  if(!o.hasTouch){await pg.keyboard.press('Escape');await pg.waitForTimeout(200);ok(await ev('CUT3.cur.paused'),'Esc did not pause');await pg.keyboard.press('Escape');await pg.waitForTimeout(200);ok(!(await ev('CUT3.cur.paused')),'Esc did not go on');
    await pg.keyboard.down('Escape');await till('!CUT3.cur');await pg.keyboard.up('Escape');}
  else{const B=await pg.locator('#cut3Ctl .sk').boundingBox(),c=await ctx.newCDPSession(pg),p=[{x:B.x+B.width/2,y:B.y+B.height/2}];await c.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:p});await till('!CUT3.cur',25000);await c.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});}
  await pg.waitForTimeout(1500);ok(JSON.stringify(await pg.evaluate(()=>window.__n))==='[true]',name+' holding did not skip once: '+JSON.stringify(await pg.evaluate(()=>window.__n)));
  ok(await till(`S.mode==='play'&&!CUT3.cur&&getComputedStyle($('cut3')).display==='none'`),name+' the scene did not clear away');
  ok(!errs.length,name+' page errors: '+errs.slice(0,4).join('\n    '));console.log(`${name}: ${ids.length} scenes, ${((Date.now()-t0)/1000).toFixed(0)} s`);await ctx.close();}
(async()=>{const b=await chromium.launch();try{if(on!=='phone')await run(b,'desktop',{viewport:{width:1280,height:720}});if(on!=='desktop')await run(b,'phone',{viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true});}
  catch(e){bad++;console.log('FAIL',e.message);}await b.close();console.log(bad?`${bad} FAILED`:'ALL PASS');process.exit(bad?1:0);})();
