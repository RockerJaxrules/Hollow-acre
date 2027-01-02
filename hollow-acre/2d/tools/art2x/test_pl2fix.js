/* The v2 player's integration fixes (tools/art2x/V2_PLAYER_QA.md, "Fixes"), with ?hd=1 and the real v2 sheets. Opens a readable build and checks:
   - B1, never the 2x hybrid: on a fresh game with nothing made ahead, the first swing of each tool is drawn from v2 in every frame (held at its
     start on the v2 idle while its group composes, then the swing), and the hybrid's sheets are never drawn; a v2 sheet that won't load
     (HD.bad) makes you today's real 1x player, whole, with today's HUD face, and v2 comes back once it loads; the tool groups and the tools'
     packed sheets are made ahead in idle time (and their memory);
   - B1, the 21 items with no v2 art: the undercut and the mutton chops drawn from the v2 sheets of their legacy styles (the short cut, the full
     beard), and switched to their own as soon as the index lists them;
   - B2: two composes sharing every sheet, pending at once, both come out whole; a compose whose sheet went missing is not kept, and the next
     call composes it again;
   - B3: a female look with a low hat composes the axe group from the _f base;
   - W1: after a look change, a swing never draws the previous look's build;
   - B5: a friend's look sent with ?hd=1 carries the stand-ins in its usual fields: a flag-off (or older) game decodes the tank top and the
     skirt, a ?hd=1 game the crop top and the mini skirt;
   - B6: the No. 9 pose sheets of the crop top and the mini skirt are their stand-ins' (no request for a pose sheet that doesn't exist);
   - W2 the lantern at the belt on two-handed swings, in the hand on one-handed clips; W3 the mirror's frame from v2; W4 the reflection's pose
     from v2; W5 the wound in hard pixels, on the frame's own body; the HUD face switching with the sprite in the same frame at SCALE 1;
   - no page errors.
   Usage: node test_pl2fix.js <url of the build> [outdir for pictures]      PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html',OUT=process.argv[3]||null;if(OUT)fs.mkdirSync(OUT,{recursive:true});
let fails=0;const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info).slice(0,900):''));};
async function open(b,q,atTitle,vp){const ctx=await b.newContext({viewport:vp||{width:1280,height:720},deviceScaleFactor:1});
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage();const errs=[],reqs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));pg.on('request',r=>reqs.push(r.url()));
  await pg.goto(url+(q?(url.includes('?')?'&':'?')+q:''),{timeout:120000});
  await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  const ev=c=>pg.evaluate(c=>__game.ev(c),c);if(atTitle)await ev(atTitle);
  await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});
  await pg.waitForTimeout(500);await ev(`S.hour=11;S.tut&&(S.tut.off=true);1`);return {ctx,pg,errs,reqs,ev};}
const until=(ev,cond,ms)=>ev(`(async()=>{const t0=performance.now();while(performance.now()-t0<${ms||20000}){if(${cond})return true;await new Promise(r=>setTimeout(r,100));}return false;})()`);
// in the page: a log of every frame (v2 drawn or not, the clip, the canvas blitted) and of every draw of the hybrid's sheets (hdSpr on a player's sheet)
const HOOKS=`(()=>{window.__hyb=[];window.__fl=null;const ME=/^(farmer|peer\\d+)(_(hoe|can|pick|axe|rod))?$/;
  {const _h=hdSpr;hdSpr=function(name){const r=_h.apply(this,arguments);if(r&&ME.test(name))window.__hyb.push([FRAME_NO,name]);return r;};}
  {const _b=pl2Blit;pl2Blit=function(p){const r=_b.apply(this,arguments);if(window.__fl&&r)window.__fl.push({fr:FRAME_NO,clip:p.clip,c:p.c});return r;};}
  window.__frames=null;const tick=()=>{if(window.__frames)window.__frames.push({fr:FRAME_NO,cur:PL2.cur?PL2.cur.clip:null,anim:P.anim?P.anim.clip:null,v2:!!(P.anim&&P.anim.pl2&&P.anim.pl2.v2)});requestAnimationFrame(tick);};requestAnimationFrame(tick);
  window.__opaque=c=>{if(!c)return -1;const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i])n++;return n;};
  window.__sleep=ms=>new Promise(r=>setTimeout(r,ms));return 1;})()`;
(async()=>{const b=await chromium.launch();
  // ================= a fresh game with ?hd=1, nothing made ahead
  const A=await open(b,'hd=1',`PL2.noPre=true;${HOOKS}`);
  ok('the move group is composed for the starting look',await until(A.ev,`(()=>{const B=PL2.built.get('farmer|move');return !!B&&B.sig===wdSig(S.look.w)+pl2Body(S.look.w);})()`,30000));
  // ---- B1: the first swing of each tool, on nothing made ahead
  let r=JSON.parse(await A.ev(`(async()=>{const out={};for(const [an,g] of [['hoe','hoe'],['water','can'],['axe','axe'],['pick','pick']]){while(P.anim)await __sleep(30);
      const before=PL2.built.has('farmer|'+g);window.__frames=[];P.dir='S';startAnim(an,an==='water'?1.1:.72,null,null);const A0=P.anim.pl2,hold0=A0.hold!=null;
      while(P.anim)await __sleep(20);await __sleep(60);const F=window.__frames;window.__frames=null;const sw=F.filter(f=>f.anim);
      out[an]={built:before,hold:hold0,frames:sw.length,notV2:sw.filter(f=>!f.cur).length,idle:sw.filter(f=>f.cur==='idle').length,own:sw.filter(f=>f.cur===g).length,endV2:sw.length?sw[sw.length-1].v2:false};}
    out.hybrid=window.__hyb.length;return JSON.stringify(out);})()`));
  ok('B1: the first swing of each tool on a fresh game (nothing made ahead) is drawn from v2 in every frame: the v2 idle while held, then its own clip',
    ['hoe','water','axe','pick'].every(k=>r[k]&&!r[k].built&&r[k].frames>5&&r[k].notV2===0&&r[k].own>3&&r[k].endV2),r);
  ok('B1: a swing whose group isn\'t composed is held at its start (not run on today\'s art)',['hoe','water','axe','pick'].every(k=>r[k].hold),r);
  ok('B1: the 2x hybrid is never drawn (first swings)',r.hybrid===0,r.hybrid);
  // ---- W1: a look change, then a swing at once: never the previous look's build
  r=JSON.parse(await A.ev(`(async()=>{while(P.anim)await __sleep(30);const old=PL2.built.get('farmer|axe'),oldMove=PL2.built.get('farmer|move');if(!old)return JSON.stringify({noOld:1});
    const w=S.look.w;w.it.hair='long';w.c.top='#2e6a3a';applyLook();window.__fl=[];P.dir='S';startAnim('axe',.72,null,null);const held=P.anim.pl2.hold!=null;while(P.anim)await __sleep(20);
    const L=window.__fl;window.__fl=null;const sw=L.filter(e=>e.clip==='axe');return JSON.stringify({held,axeFrames:sw.length,onOld:sw.filter(e=>e.c===old.c).length,idleOnOldMove:L.filter(e=>e.clip==='idle'&&e.c===oldMove.c).length});})()`));
  ok('W1: after a look change the first swing never draws the previous look\'s build (held, then this look\'s)',!r.noOld&&r.axeFrames>3&&r.onOld===0,r);
  // ---- B2: two composes sharing every sheet, pending at once
  r=JSON.parse(await A.ev(`(async()=>{const w1=JSON.parse(JSON.stringify(S.look.w));w1.body=pl2Body(S.look.w);const w2=JSON.parse(JSON.stringify(w1));w1.c.top='#9a5a2a';w2.c.top='#2a4a8a';
    const srcs=[...new Set(pl2Group(w1,'move').hl.map(x=>pl2Src(x.e)))];for(const s of srcs)hdFree(s);const gone=srcs.every(s=>!HD.img[s]);
    pl2Get('tA',w1,'move');pl2Get('tB',w2,'move');const both=!!(PL2.pend['tA|move']&&PL2.pend['tB|move']);
    for(let i=0;i<200&&!(PL2.built.has('tA|move')&&PL2.built.has('tB|move'));i++)await __sleep(50);
    const a=__opaque(PL2.built.get('tA|move')&&PL2.built.get('tA|move').c),b=__opaque(PL2.built.get('tB|move')&&PL2.built.get('tB|move').c),mine=__opaque(PL2.built.get('farmer|move').c);
    const left=srcs.filter(s=>HD.img[s]).length,held=srcs.filter(s=>HD.ref[s]).length;PL2.built.delete('tA|move');PL2.built.delete('tB|move');
    // a compose whose sheet went missing before it ran: not kept, and the next call composes it again
    const w3=JSON.parse(JSON.stringify(w1));w3.c.top='#4a8a2a';const _h=hdHold;hdHold=function(s){return _h(s).then(()=>{delete HD.img[s[0]];});};pl2Get('tC',w3,'move');
    for(let i=0;i<100&&PL2.pend['tC|move'];i++)await __sleep(30);hdHold=_h;const kept=PL2.built.has('tC|move'),pendLeft=!!PL2.pend['tC|move'];pl2Get('tC',w3,'move');
    for(let i=0;i<200&&!PL2.built.has('tC|move');i++)await __sleep(50);const c3=__opaque(PL2.built.get('tC|move')&&PL2.built.get('tC|move').c);PL2.built.delete('tC|move');
    return JSON.stringify({gone,both,a,b,mine,left,held,kept,pendLeft,c3});})()`));
  ok('B2: two composes sharing every sheet, pending at once, both come out whole (as many opaque px as your own build)',r.gone&&r.both&&r.a>20000&&r.a===r.mine&&r.b===r.mine,r);
  ok('B2: the shared sheets are let go once neither compose holds them',r.left===0&&r.held===0,r);
  ok('B2: a compose whose sheet went missing is not kept, and the next call composes it whole',!r.kept&&!r.pendLeft&&r.c3===r.mine,r);
  // ---- B1: a v2 sheet that won't load: today's real 1x player, whole, and today's HUD face; back to v2 once it loads
  r=JSON.parse(await A.ev(`(async()=>{while(P.anim)await __sleep(30);const w=S.look.w,e=pl2Group(w,'axe').hl.find(x=>/hair/.test(x.n));if(!e)return JSON.stringify({none:1});const src=pl2Src(e.e);
    HD.bad[src]=performance.now();PL2.grp.clear();window.__hyb=[];await __sleep(400);const box=()=>document.querySelector('#clock canvas').width;
    const off={idle:__pl2.ok('idle'),walk:__pl2.ok('walk'),axe:__pl2.ok('axe'),cur:__pl2.cur(),box:box(),fr:P._fr&&P._fr[0]};
    P.dir='S';startAnim('axe',.72,null,null);await __sleep(300);const midSwing=__pl2.cur();while(P.anim)await __sleep(20);off.swing=midSwing;off.hybrid=window.__hyb.length;
    delete HD.bad[src];PL2.grp.clear();for(let i=0;i<100&&!__pl2.cur();i++)await __sleep(50);await __sleep(300);return JSON.stringify({off,back:{cur:__pl2.cur(),box:box()}});})()`));
  ok('B1: a v2 sheet that won\'t load (HD.bad): every clip falls back to today\'s path, whole, even the move group whose sheets loaded',!r.none&&!r.off.idle&&!r.off.walk&&!r.off.axe&&!r.off.cur&&!r.off.swing,r);
  ok('B1: ... drawn as today\'s real 1x player (never the hybrid), with today\'s 19x16 HUD face',r.off&&r.off.hybrid===0&&r.off.box===19,r.off);
  ok('B1: once the sheet loads, v2 and the v2 HUD face come back',r.back&&r.back.cur&&r.back.box===57,r.back);
  // ---- B1: the 21 items with no v2 art, drawn from their legacy styles' v2 sheets, then from their own as soon as the index lists them
  // the undercut and the mutton chops may have their own sheets by now: hide them for this check, so it always tests an item with no v2 art
  r=JSON.parse(await A.ev(`(async()=>{const w=S.look.w,bd=pl2Body(w),d=pl2D(),hid={};for(const k of Object.keys(d.sheets))if(/^pl2_(hair_undercut|beard_mutton)_/.test(k)){hid[k]=d.sheets[k];delete d.sheets[k];}PL2.grp.clear();
    w.it.hair='undercut';w.it.beard='mutton';applyLook();
    for(let i=0;i<200;i++){const B=PL2.built.get('farmer|move');if(B&&B.sig===wdSig(w)+bd)break;await __sleep(50);}await __sleep(200);
    const names=g=>pl2Group(w,g).hl.map(x=>x.n).filter(n=>/hair|beard/.test(n)),clips=Object.keys(d.clips).filter(c=>__pl2.ok(c));
    const out={move:names('move'),axe:names('axe'),clips:clips.length,of:Object.keys(d.clips).length,cur:__pl2.cur(),hud:__h2f.st().live,own:d.sheets['pl2_hair_undercut_'+bd]?'real':'none'};
    // the hair artist installs the undercut's sheets: the index lists pl2_hair_undercut_* (copies of the short cut's here)
    const add=[];for(const g of Object.keys(d.groups)){const s='pl2_hair_short'+(g==='move'?'':'_'+g)+'_'+bd,n='pl2_hair_undercut'+(g==='move'?'':'_'+g)+'_'+bd;if(d.sheets[s]&&!d.sheets[n]){d.sheets[n]=Object.assign({},d.sheets[s],{layer:'hair_undercut'});add.push(n);}}
    PL2.grp.clear();out.after={move:names('move'),axe:names('axe')};for(const n of add)delete d.sheets[n];Object.assign(d.sheets,hid);PL2.grp.clear();
    w.it.hair='short';delete w.it.beard;applyLook();return JSON.stringify(out);})()`));
  const bd=r.move&&r.move[0]&&r.move[0].slice(-1);
  ok('B1: the undercut and the mutton chops draw from v2 with the short cut\'s and the full beard\'s sheets, every clip of every group',r.own==='none'&&r.move.includes('pl2_hair_short_'+bd)&&r.move.includes('pl2_beard_full_'+bd)&&r.axe.includes('pl2_hair_short_axe_'+bd)&&r.clips===r.of&&r.cur&&r.hud,r);
  ok('B1: with the undercut listed in the index, its own sheets take over (keyed on the index, no list in the code)',r.after&&r.after.move.includes('pl2_hair_undercut_'+bd)&&r.after.axe.includes('pl2_hair_undercut_axe_'+bd)&&!r.after.move.includes('pl2_hair_short_'+bd),r.after);
  // ---- B1: made ahead in idle time; their memory
  r=JSON.parse(await A.ev(`(async()=>{PL2.noPre=false;while(P.anim)await __sleep(30);const t0=performance.now();const want=pl2PreList();
    for(let i=0;i<300;i++){const w=S.look.w;if(want.every(([c,k])=>{const C=pl2D().clips[c];return __pl2.ok(c)?PL2.built.has('farmer|'+C.group)&&PL2.built.get('farmer|'+C.group).sig===wdSig(w)+pl2Body(w)&&PL2.tools.has('pl2_tool_'+k+'_'+pl2Body(w)+'|'+pl2Grade(k)):true;}))break;await __sleep(100);}
    const MB=c=>c.width*c.height*4/1048576,g={},t={};for(const [k,v] of PL2.built)if(k.startsWith('farmer|'))g[k]=+MB(v.c).toFixed(2);for(const [k,v] of PL2.tools)t[k]=+MB(v).toFixed(2);
    window.__frames=[];P.dir='E';startAnim('axe',.72,null,null);const held=P.anim.pl2.hold!=null,v2=P.anim.pl2.v2;while(P.anim)await __sleep(20);const F=window.__frames;window.__frames=null;
    return JSON.stringify({ms:Math.round(performance.now()-t0),want:want.map(x=>x.join(':')),groups:g,tools:t,sumGroups:+Object.values(g).reduce((a,b)=>a+b,0).toFixed(1),sumTools:+Object.values(t).reduce((a,b)=>a+b,0).toFixed(1),held,v2,idleFrames:F.filter(f=>f.anim&&f.cur==='idle').length,hybrid:window.__hyb.length});})()`));
  ok('B1: the tool groups and the tools\' packed sheets are made ahead in idle time (hotbar first, then the rod and a carried weapon)',['farmer|hoe','farmer|can','farmer|pick','farmer|axe'].every(k=>r.groups[k]>0)&&Object.keys(r.tools).length>=4,r);
  ok('B1: made ahead, a swing starts at once from its own frames (no hold)',!r.held&&r.v2&&r.idleFrames===0,r);
  ok('B1: memory held for you: the tools kept packed (under 1.5 MB each, a whole sheet was 7-12 MB)',Object.values(r.tools).every(v=>v<1.5),{groups:r.sumGroups,tools:r.sumTools,each:r.tools});
  ok('B1: the 2x hybrid is never drawn (all of the above)',r.hybrid===0,r.hybrid);
  // ---- B3: female with a low hat: the axe group from the _f base
  r=JSON.parse(await A.ev(`(async()=>{gdSet('w','f');const w=S.look.w;w.it.hat='cowboy';const e=wdItem('hat','cowboy');if(e&&e.def)Object.assign(w.c,e.def);applyLook();const gr=pl2Grade('axe'),key='farmer|h2'+gr+'|axe';
    for(let i=0;i<300;i++){const B=PL2.built.get(key);if(B&&B.sig===wdSig(w)+pl2Body(w))break;pl2Get('farmer',w,'axe');await __sleep(100);}const B=PL2.built.get(key);
    const out={key,body:pl2Body(w),names:B&&B.names.split(',').filter(n=>/base/.test(n))};delete w.it.hat;gdSet('m','m');applyLook();return JSON.stringify(out);})()`));
  ok('B3: a female look with a low hat (cowboy) composes the axe group from the female base (pl2_base_axe_f)',r.body==='f'&&r.names&&r.names.includes('pl2_base_axe_f')&&!r.names.includes('pl2_base_axe_m'),r);
  // ---- W2 the lantern; W5 the wound; W3 the mirror; W4 the reflection
  r=JSON.parse(await A.ev(`(async()=>{for(let i=0;i<200;i++){const B=PL2.built.get('farmer|move');if(B&&B.sig===wdSig(S.look.w)+pl2Body(S.look.w))break;await __sleep(50);}
    S.hour=22.5;S.lanternStowed=false;await __sleep(400);const at=async(an,d,f)=>{while(P.anim)await __sleep(20);P.dir=d;P.fx=DIRV[d][0];P.fz=DIRV[d][1];startAnim(an,an==='water'?1.1:.8,null,null);
      for(let i=0;i<60&&!P.anim.pl2.v2;i++)await __sleep(50);const A=P.anim.pl2,C=pl2D().clips[A.clip];let t=0;for(let i=0;i<f;i++)t+=C.ms[i];t+=C.ms[f]/2;P.anim.dur=1000;P.anim.t=t/pl2Tot(C)*1000;S.paused=true;
      await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));const lp=lanternPos(),h=PL2.hand,o={clip:PL2.cur&&PL2.cur.clip,dx:lp.hx-sx(P.x),dy:lp.hy-sz(P.z),hand:h&&h.h?[Math.round(h.h[1][0]-h.X),Math.round(h.h[1][1]-h.Y)]:null};S.paused=false;P.anim=null;return o;};
    const out={axeS:await at('axe','S',2),axeE:await at('axe','E',2),hoeS:await at('hoe','S',2),canE:await at('water','E',2),hip:LANTERN_HIP};S.hour=11;return JSON.stringify(out);})()`));
  const belt=(o,d)=>o&&Math.abs(o.dx-r.hip[d][0])<=2&&Math.abs(o.dy-r.hip[d][1])<=3;
  ok('W2: on the axe and the hoe the lantern stays at the belt (within 2-3 px of its hook), not in the hands',belt(r.axeS,'S')&&belt(r.axeE,'E')&&belt(r.hoeS,'S')&&r.axeS.hand&&Math.abs(r.axeS.dy-r.axeS.hand[1])>6,r);
  ok('W2: on a one-handed clip (the can) it is carried in the hand',r.canE&&r.canE.hand&&Math.round(r.canE.dx)===r.canE.hand[0]&&Math.round(r.canE.dy)===r.canE.hand[1],r.canE);
  r=JSON.parse(await A.ev(`(async()=>{S.lanternStowed=true;S.hour=11;await __sleep(1500);const out={};const pal=new Set(['58,4,2','154,14,10','106,8,6','86,8,6','138,10,8']);
    for(const d of ['E','S','N']){P.dir=d;P.fx=DIRV[d][0];P.fz=DIRV[d][1];S.paused=true;const k=HD.k,X=sx(P.x),Y=sz(P.z),grab=()=>ctx2.getImageData((X-24)*k,(Y-60)*k,48*k,64*k).data;
      // (both renders at one time stamp and one random sequence, so only the wound differs)
      const T0=performance.now(),rnd=Math.random,pn=performance.now,frame=gash=>{let s=7;Math.random=()=>(s=(s*16807)%2147483647)/2147483647;performance.now=()=>T0;goreS().gash=gash;
        try{render(0,T0);}finally{Math.random=rnd;performance.now=pn;}};
      frame(0);frame(0);const a=grab(),p=PL2.cur,F=pl2D().frame;frame(S.day);const g=grab();   // (a first render settles the lantern's swing)
      const C=pl2D().clips[p.clip],fi=pl2D().facings.indexOf(p.dir),fr=p.c.getContext('2d').getImageData(p.f*F.fw,(C.row+fi)*F.fh,F.fw,F.fh).data;let n=0,off=0,soft=0;
      for(let i=0;i<a.length;i+=4){if(a[i]===g[i]&&a[i+1]===g[i+1]&&a[i+2]===g[i+2])continue;n++;if(!pal.has(g[i]+','+g[i+1]+','+g[i+2]))soft++;const q=i>>2,x=q%(48*k),y=(q/(48*k))|0;if(fr[(y*F.fw+x)*4+3]!==255)off++;}
      out[d]={changed:n,notWoundColour:soft,offBody:off};}
    goreS().gash=0;S.paused=false;S.lanternStowed=false;
    out.mirror=(()=>{const F=mirFrameImg('S',0);return F?{k:F.k||1,clip:F.clip}:null;})();out.refl=(()=>{const p=pl2ReflPose(0,'S',0);return p?{clip:p.clip,c:!!p.c}:null;})();return JSON.stringify(out);})()`));
  ok('W5: the wound on a v2 frame is hard pixels in its own few colours (no anti-aliased stroke), facing E, S and N',['E','S','N'].every(d=>r[d].changed>20&&r[d].notWoundColour===0),r);
  ok('W5: and it lies on the frame\'s own body (nothing past the narrow side-on chest)',['E','S','N'].every(d=>r[d].offBody===0),r);
  ok('W3: the cabin mirror\'s close-up is the v2 frame',r.mirror&&r.mirror.k===2&&r.mirror.clip==='idle',r.mirror);
  ok('W4: the water reflection mirrors the v2 pose the world draws',r.refl&&r.refl.c,r.refl);
  // ---- the HUD face across SCALE 1, in the same frame as the sprite
  await A.ev(`(()=>{window.__hl=[];const f=()=>{window.__hl.push([HD.k,document.querySelector('#clock canvas').width,!!(PL2.hand&&PL2.hand.fr>=FRAME_NO-1)]);if(window.__hl.length<200)requestAnimationFrame(f);};requestAnimationFrame(f);return 1;})()`);
  await A.pg.waitForTimeout(300);await A.pg.setViewportSize({width:520,height:400});await A.pg.waitForTimeout(1500);await A.pg.setViewportSize({width:1280,height:720});await A.pg.waitForTimeout(1500);
  r=JSON.parse(await A.ev(`(()=>{const L=window.__hl;let bad=0;for(const [k,w,v2] of L)if((k>1&&v2)!==(w===57))bad++;return JSON.stringify({frames:L.length,bad,scale1:L.some(x=>x[0]===1)});})()`));
  ok('the HUD face switches with the sprite, in the same frame, into SCALE 1 and back',r.scale1&&r.bad===0,r);
  // ---- B5: the look a ?hd=1 game sends (crop top, mini skirt)
  const lk=await A.ev(`(()=>{const w=S.look.w,keep=JSON.stringify(w);w.it.top='crop';w.it.bottom='miniskirt';w.c.top='#3c5a36';applyLook();const o=lookMini();S.look.w=JSON.parse(keep);applyLook();return JSON.stringify(o);})()`);
  r=JSON.parse(await A.ev(`(()=>{const lk=${lk},w=wdSplit(wdFromLook(lk));return JSON.stringify({top:wdGet(w,'top').id,bottom:wdGet(w,'bottom')&&wdGet(w,'bottom').id,w2:typeof lk.w2,outfit:lk.outfit});})()`));
  ok('B5: a ?hd=1 game reads the real look from w2 (crop top, mini skirt)',r.top==='crop'&&r.bottom==='miniskirt'&&r.w2==='string',r);
  ok('the ?hd=1 page plays with no page errors',A.errs.length===0,A.errs.slice(0,3));
  await A.ctx.close();
  // ---- B5 on a flag-off page; B6 the No. 9 pose sheets
  const O=await open(b,'');
  r=JSON.parse(await O.ev(`(()=>{const lk=${lk},w=wdSplit(wdFromLook(lk)),d=wdDec(lk.w);return JSON.stringify({hd:HD.on,top:wdGet(w,'top').id,bottom:wdGet(w,'bottom')&&wdGet(w,'bottom').id,older:d&&d.it,outfit:lk.outfit});})()`));
  ok('B5: a flag-off (or older) game decodes the stand-ins: the tank top and the skirt, not the shirt and underwear',!r.hd&&r.top==='tank'&&r.bottom==='skirt'&&r.older&&r.older.top==='tank'&&r.older.bottom==='skirt'&&r.outfit!=='shirt',r);
  ok('the flag-off page plays with no page errors',O.errs.length===0,O.errs.slice(0,3));await O.ctx.close();
  const N=await open(b,'hd=1');
  await N.ev(`(async()=>{const w=S.look.w;w.it.top='crop';w.it.bottom='miniskirt';applyLook();N9P_POSE.key=null;n9pPosePrep();for(let i=0;i<100&&!N9P_POSE.cv;i++)await new Promise(r=>setTimeout(r,100));return 1;})()`);
  const pose=N.reqs.filter(u=>/n9pose_pl_(top|bottom)_/.test(u)).map(u=>u.replace(/^.*n9pose_/,'').replace(/\.png.*$/,''));
  ok('B6: the No. 9 pose sheets of the crop top and the mini skirt are the tank top\'s and the skirt\'s',pose.includes('pl_top_tank')&&pose.includes('pl_bottom_skirt')&&!pose.some(p=>/crop|miniskirt/.test(p))&&await N.ev('!!N9P_POSE.cv'),pose);
  ok('no page errors (pose)',N.errs.length===0,N.errs.slice(0,3));await N.ctx.close();
  await b.close();console.log(fails?`${fails} FAILED`:'ALL PASS');process.exit(fails?1:0);})();
