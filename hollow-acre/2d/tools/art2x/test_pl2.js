/* The player sheet v2's test (PIPELINE.md §10, src/pl2.js). There are no v2 sheets in the game yet, so it makes a placeholder
   (pl2_stub.py: every clip, frame and facing labelled, for every layer the starting look wears and every tool) in a temporary
   folder, indexes it with hd_index.py --dir, and serves it in place of spr/hd's v2 entries. Opens a readable build and checks:
   - clip selection: idle, walk and run, the scare's hurt (held, then let go), the reach for planting, each tool's own clip, the
     strike for a weapon, the rod's phases; in the facing you have, E drawn from its own row (never a flipped W);
   - the hit: a swing's action fires on the tick its hit frame first shows (fireAt = the hit's start over the clip's length);
   - the draw order: the tool's back part, the player, the tool's front part; facing S the front part after the stump it lands
     on, and the stump 1 px down on the jolt frame only;
   - the fallback: a look with a layer that has no v2 sheet is drawn as today; ?pl2=1 draws it from v2 without that layer;
     while the v2 sheets load, today's art; without ?hd=1 nothing changes; a friend in v2;
   - the face on v2 frames, with the real sheets (forced): the eyes and mouth found around pl2.json's face points (a blink drawn
     shut), the face items painted on the face only (never facing N, never off the body), the fear face on a v2 frame, the gore
     wound on the frame's torso point; each weapon's own tip and depth on the strike ("tips", "depths"; the club keeps "tip");
   - no page errors.
   Usage: node test_pl2.js <url of the build> [outdir for screenshots]      PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const os=require('os');const {execFileSync}=require('child_process');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html',OUT=process.argv[3]||null;if(OUT)fs.mkdirSync(OUT,{recursive:true});
const HERE=__dirname,HDDIR=path.resolve(HERE,'..','..','spr','hd');
let fails=0;const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info):''));};
const STUB=fs.mkdtempSync(path.join(os.tmpdir(),'pl2stub-'));
let INDEX=null;   // the stub's index (its pl2 entry)
async function open(b,q,o){o=o||{};const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  if(o.stub){
    await ctx.route(/\/spr\/hd\/index\.json/,r=>{const real=JSON.parse(fs.readFileSync(path.join(HDDIR,'index.json'),'utf8'));const pl2=JSON.parse(JSON.stringify(INDEX.pl2));
      if(o.drop)for(const n of o.drop)delete pl2.sheets[n];real.pl2=pl2;r.fulfill({status:200,contentType:'application/json',body:JSON.stringify(real)});});
    await ctx.route(/\/spr\/hd\/(pack\/)?(pl2_[A-Za-z0-9_]+)\.png/,async r=>{const m=r.request().url().match(/\/spr\/hd\/(pack\/)?(pl2_[A-Za-z0-9_]+)\.png/);const f=path.join(STUB,m[1]?'pack':'',m[2]+'.png');
      if(o.delay)await new Promise(res=>setTimeout(res,o.delay));if(!fs.existsSync(f))return r.fulfill({status:404,body:''});r.fulfill({status:200,contentType:'image/png',body:fs.readFileSync(f)});});}
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
  await pg.goto(url+(q?(url.includes('?')?'&':'?')+q:''),{timeout:120000});
  await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});
  await pg.waitForTimeout(800);const ev=c=>pg.evaluate(c=>__game.ev(c),c);await ev(`S.hour=11;1`);return {ctx,pg,errs,ev};}
const until=(ev,cond,ms)=>ev(`(async()=>{const t0=performance.now();while(performance.now()-t0<${ms||20000}){if(${cond})return true;await new Promise(r=>setTimeout(r,100));}return false;})()`);
// a swing of clip, started again once its group is built if the first one was today's (a group is built the first time it is used)
const SWING=`async function swing(clip,dur,pre){for(let i=0;i<40;i++){while(P.anim)await new Promise(r=>setTimeout(r,50));pre&&pre();startAnim(clip,dur,null,()=>{window.__fired=FRAME_NO;});
    if(P.anim&&P.anim.pl2&&P.anim.pl2.v2)return P.anim;await new Promise(r=>setTimeout(r,250));}return null;}`;
(async()=>{const b=await chromium.launch();
  // ---- the starting look's layers, and the stub made for them
  {const A=await open(b,'hd=1');const L=await A.ev(`JSON.stringify({ids:pl2Layers(S.look.w).map(x=>x.id),bd:pl2Body(S.look.w)})`);await A.ctx.close();const lay=JSON.parse(L);
    execFileSync('python3',[path.join(HERE,'pl2_stub.py'),STUB,'--layers',lay.ids.join(',')]);execFileSync('python3',[path.join(HERE,'hd_index.py'),'--dir',STUB]);
    INDEX=JSON.parse(fs.readFileSync(path.join(STUB,'index.json'),'utf8'));lay.n=Object.keys(INDEX.pl2.sheets).length;console.log('stub',JSON.stringify(lay));
    INDEX.layers=lay;}
  const bd=INDEX.layers.bd,hair=INDEX.layers.ids.find(i=>i!=='base');
  // ---- every layer drawn: v2
  const V=await open(b,'hd=1',{stub:true});
  ok('v2 data read from the index (?hd=1)',await V.ev(`!!(HD.pl2&&__pl2.on()&&!__pl2.force())`));
  ok('the look is drawn from v2 once its move group is composed',await until(V.ev,`__pl2.cur()&&__pl2.cur().clip==='idle'`),await V.ev(`JSON.stringify({cur:__pl2.cur(),built:__pl2.built()})`));
  let r=await V.ev(`JSON.stringify(__pl2.built())`);ok('the move group sheet is 768x3584 (8 frames of 96x128, 28 rows)',JSON.parse(r).some(x=>x.k==='farmer|move'&&x.w===768&&x.h===3584),r);
  // walking and running: their own clips, in the facing you have
  r=JSON.parse(await V.ev(`(async()=>{const out={};keys.KeyD=true;await new Promise(r=>setTimeout(r,450));out.walk=__pl2.cur();out.spd=P.spd;
    keys.ShiftLeft=true;await new Promise(r=>setTimeout(r,450));out.run=__pl2.cur();out.rspd=P.spd;keys.ShiftLeft=false;keys.KeyD=false;
    keys.KeyW=true;await new Promise(r=>setTimeout(r,350));out.north=__pl2.cur();keys.KeyW=false;await new Promise(r=>setTimeout(r,350));out.stop=__pl2.cur();return JSON.stringify(out);})()`));
  ok('walk at P.spd <= 3.6, facing E',r.walk&&r.walk.clip==='walk'&&r.walk.dir==='E'&&r.spd<=3.6,r);
  ok('run above 3.6',r.run&&r.run.clip==='run'&&r.rspd>3.6,r.run);
  ok('facing N walks the N row; standing still goes back to idle',r.north&&r.north.clip==='walk'&&r.north.dir==='N'&&r.stop&&r.stop.clip==='idle',[r.north,r.stop]);
  // the walk keeps its own pace: 8 frames of 100 ms whatever the speed
  r=JSON.parse(await V.ev(`(async()=>{__pl2.log(true);keys.KeyD=true;await new Promise(r=>setTimeout(r,1000));keys.KeyD=false;const L=__pl2.log(false).filter(e=>e.clip==='walk');
    let ch=0;for(let i=1;i<L.length;i++)if(L[i].f!==L[i-1].f)ch++;return JSON.stringify({frames:L.length,changes:ch,seen:[...new Set(L.map(e=>e.f))].length});})()`));
  ok('the walk plays its own ms (about 10 frame changes a second)',r.changes>=7&&r.changes<=12&&r.seen===8,r);
  // E from its own row: the frame on the view is the composed sheet's E cell, pixel for pixel
  r=JSON.parse(await V.ev(`(()=>{S.paused=true;const X=200,Y=150,k=HD.k,d=HD.pl2,c=PL2.built.get('farmer|move').c,C=d.clips.idle;
    const shot=dir=>{ctx2.fillStyle='#ff00ff';ctx2.fillRect(X-40,Y-80,80,100);drawSpr('farmer',X,Y,'idle',dir,0);return ctx2.getImageData((X-24)*k,(Y-60)*k,96,128).data;};
    const cell=(fi)=>c.getContext('2d').getImageData(0,(C.row+fi)*128,96,128).data;
    const cmp=(a,H)=>{let same=0,diff=0;for(let i=0;i<a.length;i+=4){if(H[i+3]!==255)continue;if(a[i]===H[i]&&a[i+1]===H[i+1]&&a[i+2]===H[i+2])same++;else diff++;}return [same,diff];};
    const e=shot('E'),w=shot('W');const out={E:cmp(e,cell(3)),EvsW:cmp(e,cell(1)),W:cmp(w,cell(1))};S.paused=false;return JSON.stringify(out);})()`));
  ok('E is drawn from its own row, pixel for pixel (not a flipped W)',r.E[1]===0&&r.E[0]>500&&r.W[1]===0&&r.EvsW[1]>=20,r);
  // the v2 layers are mapped through the v2 ramp (wardrobe378 wdRamp2; test_ramp2.js checks its numbers against hd_index.ramp2): the
  // stub's base in today's keys, its hair in its v2 keys, the default look too
  {const HX=`const hx=x=>'#'+x.map(v=>v.toString(16).padStart(2,'0')).join('');`;
    const SEEN=`const seen=new Set(),a=c.getContext('2d').getImageData(0,0,c.width,c.height).data;for(let i=0;i<a.length;i+=4)if(a[i+3]===255)seen.add(hx([a[i],a[i+1],a[i+2]]));`;
    r=JSON.parse(await V.ev(`(()=>{${HX}const w=S.look.w,c=PL2.built.get('farmer|move').c;${SEEN}const sk=wdColD(w,'skin'),R=wdRamp2(sk,'skin'),K=lookRamp(LOOK_BASE.skin);
      return JSON.stringify({sk,missing:[0,1,3,4].map(i=>hx(R[i])).filter(h=>!seen.has(h)),keysLeft:[outlineRGB(K[3]),K[1],K[3],K[4]].map(hx).filter(h=>seen.has(h))});})()`));
    ok('the v2 base is drawn in the v2 ramp of the look\'s skin (outline, deep, base, light), none of its keys left',r.missing.length===0&&r.keysLeft.length===0,r);
    const BUILT=`(()=>{const B=PL2.built.get('farmer|move');return !!B&&B.sig===wdSig(S.look.w)+pl2Body(S.look.w);})()`;
    const oldHair=await V.ev(`(()=>{const w=S.look.w;w.c=w.c||{};const o=w.c.hair||null;w.c.hair='#d8c27a';return o;})()`);await until(V.ev,BUILT);
    r=JSON.parse(await V.ev(`(()=>{${HX}const c=PL2.built.get('farmer|move').c;${SEEN}const R=wdRamp2('#d8c27a','hair'),K=wdRamp2(LOOK_BASE.hair,'hair');
      return JSON.stringify({steps:[0,3,5].map(i=>seen.has(hx(R[i]))),keysLeft:[0,3,5].map(i=>hx(K[i])).filter(h=>seen.has(h)),shine:hx(R[5]),light:hx(R[4])});})()`));
    await V.ev(`(()=>{const w=S.look.w,o=${JSON.stringify(oldHair)};if(o===null)delete w.c.hair;else w.c.hair=o;return 1;})()`);await until(V.ev,BUILT);
    ok('a hair dye on a v2 layer: its outline, base and crisp shine step from the v2 ramp, none of the hair\'s keys left',r.steps.every(Boolean)&&!r.keysLeft.length&&r.shine!==r.light,r);}
  // the scare: hurt in the facing you have, held on its hold frame, then let go
  r=JSON.parse(await V.ev(`(async()=>{P.dir='W';S.mode='scare';await new Promise(r=>setTimeout(r,500));const held=__pl2.cur();__pl2.log(true);S.mode='play';await new Promise(r=>setTimeout(r,900));
    const L=__pl2.log(false).map(e=>e.clip+' '+e.f);return JSON.stringify({held,seq:L.filter((x,i)=>!i||x!==L[i-1]),hold:HD.pl2.clips.hurt.hold,n:HD.pl2.clips.hurt.n});})()`));
  ok('the scare: hurt facing W, held on its hold frame, then its last frames in turn, then idle',r.held&&r.held.clip==='hurt'&&r.held.dir==='W'&&r.held.f===r.hold&&(()=>{const k=r.seq.findIndex(x=>!x.startsWith('hurt '));
    return k>0&&r.seq.slice(0,k).every((x,i)=>x==='hurt '+(r.hold+1+i))&&r.seq.slice(k).every(x=>x.startsWith('idle '));})(),r);
  // each tool's clip, its tool art, and the reach
  r=JSON.parse(await V.ev(`(async()=>{${SWING}const out={};
    for(const [c,dur] of [['axe',.72],['pick',.72],['hoe',.7],['water',1.1],['plant',.7]]){P.dir='S';const a=await swing(c,dur);if(!a){out[c]=null;continue;}
      while(P.anim&&P.anim.t<P.anim.dur*.5)await new Promise(r=>setTimeout(r,30));out[c]={pl2:a.pl2.clip,cur:__pl2.cur(),fireAt:a.fireAt};}
    const a=await swing('axe',.4,()=>{P.weaponSwing='club';P.weaponSwingT=performance.now()+3000;});while(P.anim&&P.anim.t<P.anim.dur*.5)await new Promise(r=>setTimeout(r,30));
    out.club={pl2:a&&a.pl2.clip,kind:a&&a.pl2.kind,cur:__pl2.cur()};P.weaponSwing=null;return JSON.stringify(out);})()`));
  ok('axe, pick and hoe swing their own clips with their tool art',['axe','pick','hoe'].every(c=>r[c]&&r[c].pl2===c&&r[c].cur&&r[c].cur.clip===c&&r[c].cur.tool),r);
  ok('watering plays the can clip with the can',r.water&&r.water.pl2==='can'&&r.water.cur&&r.water.cur.clip==='can'&&r.water.cur.tool,r.water);
  ok('planting plays the reach',r.plant&&r.plant.pl2==='reach'&&r.plant.cur&&r.plant.cur.clip==='reach',r.plant);
  ok('a weapon swing plays the one-handed strike with that weapon',r.club&&r.club.pl2==='strike'&&r.club.kind==='club'&&r.club.cur&&r.club.cur.clip==='strike'&&r.club.cur.tool,r.club);
  // (the fishing itself paused, so the states set here stay; the view drawn by hand until the rod group is composed)
  r=JSON.parse(await V.ev(`(async()=>{while(P.anim)await new Promise(r=>setTimeout(r,50));const keep=[fish.state,fish.power];const out={};S.paused=true;
    const at=async(st,pw)=>{fish.state=st;fish.power=pw;for(let i=0;i<80;i++){render(0,performance.now());const c=__pl2.cur();if(st==='off'||c&&c.clip==='rod')return c;await new Promise(r=>setTimeout(r,100));}return __pl2.cur();};
    out.power=await at('power',.5);out.bite=await at('bite',0);out.off=await at('off',0);fish.state=keep[0];fish.power=keep[1];S.paused=false;return JSON.stringify(out);})()`));
  ok('the rod: power frame 1 + floor(power x 3), the bite on 7 or 6, then back to idle',r.power&&r.power.clip==='rod'&&r.power.f===2&&r.bite&&r.bite.clip==='rod'&&[6,7].includes(r.bite.f)&&r.off&&r.off.clip!=='rod',r);
  // the hit: the action fires on the tick the hit frame first shows
  r=JSON.parse(await V.ev(`(async()=>{${SWING}const out={};for(const [c,cl] of [['axe','axe'],['hoe','hoe'],['plant','reach']]){P.dir='E';await swing(c,.72);while(P.anim)await new Promise(r=>setTimeout(r,20));
      __pl2.log(true);const a=await swing(c,.72);const C=HD.pl2.clips[cl];while(P.anim)await new Promise(r=>setTimeout(r,20));const L=__pl2.log(false).filter(e=>e.clip===cl&&e.k!=null);
      const first=L.find(e=>e.fired),before=L.filter(e=>!e.fired);out[c]={fireAt:+a.fireAt.toFixed(4),hitK:+pl2HitK(C).toFixed(4),hit:C.hit,firstFired:first&&first.f,maxBefore:Math.max(...before.map(e=>e.f)),n:L.length};}
    return JSON.stringify(out);})()`));
  ok('the axe fires on its hit frame (fireAt 0.571, the frame shown that tick is 5, never before)',r.axe&&r.axe.fireAt===r.axe.hitK&&Math.abs(r.axe.hitK-.5714)<.001&&r.axe.firstFired===r.axe.hit&&r.axe.maxBefore<r.axe.hit,r.axe);
  ok('the hoe fires on its hit frame',r.hoe&&r.hoe.fireAt===r.hoe.hitK&&r.hoe.firstFired===r.hoe.hit&&r.hoe.maxBefore<r.hoe.hit,r.hoe);
  ok('planting: the seeds leave on the reach\'s hit frame and the crop comes up after they land',r.plant&&r.plant.firstFired>=r.plant.hit&&r.plant.maxBefore<=r.plant.hit+1,r.plant);
  // the draw order and the jolt: facing S onto a stump in front
  r=JSON.parse(await V.ev(`(async()=>{${SWING}const at=q=>{P.x=q.col.x;P.z=q.col.z-(q.col.r+.34);P.fx=0;P.fz=1;P.dir='S';camT.x=P.x;camT.z=P.z;};
    let o=null;   // (a stump that stays with you beside it: one on a lane is cleared away (landSync), so another spot is tried)
    for(let k=0;k<8&&!o;k++){const q=OBJ.find(q=>q.debris==='stump'&&!q.hide&&q.col)||makeDebris('stump_oak',P.x+3,P.z+1.4);at(q);await new Promise(r=>setTimeout(r,400));if(!q.hide&&q.col)o=q;else P.x+=3;}
    if(!o)return JSON.stringify({none:1});
    const near=OBJ.filter(q=>q!==o&&q.col&&!q.hide&&Math.hypot(q.col.x-o.col.x,q.col.z-o.col.z)<2.6);for(const q of near)q.hide=true;   // (nothing else to land on)
    const place=()=>{P.x=o.col.x;P.z=o.col.z-(o.col.r+.34);P.fx=0;P.fz=1;P.dir='S';camT.x=P.x;camT.z=P.z;};place();await new Promise(r=>setTimeout(r,300));
    const a=await swing('axe',.72,place);if(!a){for(const q of near)q.hide=false;return JSON.stringify({noswing:1});}const C=HD.pl2.clips.axe,out={tg:a.pl2.tg&&a.pl2.tg.o===o,got:a.pl2.tg&&a.pl2.tg.o&&a.pl2.tg.o.spr,frames:[]};S.paused=true;
    for(const f of [2,5,6]){let t=0;for(let i=0;i<f;i++)t+=C.ms[i];P.anim.t=(t+1)/pl2Tot(C)*P.anim.dur;__pl2.trace(true);render(0,performance.now());out.frames.push({f,cur:__pl2.cur().f,tr:__pl2.trace(false)});}
    S.paused=false;for(const q of near)q.hide=false;return JSON.stringify(out);})()`));
  const tr=f=>r.frames&&r.frames.find(x=>x.f===f);const ord=x=>x&&x.tr.map(e=>Array.isArray(e)?e[0]:e);
  ok('the swing found the stump in front as its target',r.tg===true,r.none||r.noswing?r:{got:r.got});
  ok('draw order facing S: tool back part, player, stump, tool front part',[2,5,6].every(f=>{const o=ord(tr(f));return o&&JSON.stringify(o.filter(e=>e!=='target'||true))===JSON.stringify(['tool-back','body','target','tool-front']);}),r.frames&&r.frames.map(x=>[x.f,x.cur,ord(x)]));
  ok('the stump jolts 1 px down on the jolt frame only',(()=>{const j=f=>{const x=tr(f);const t=x&&x.tr.find(e=>Array.isArray(e));return t?t[1]:null;};return j(5)===1&&j(2)===0&&j(6)===0;})(),r.frames&&r.frames.map(x=>[x.f,x.tr]));
  r=await V.ev(`(()=>{const o=OBJ.find(q=>q.debris==='stump');return o?o.jolt2||0:0;})()`);ok('the jolt is let go after the swing',r===0,r);
  // a friend in v2 (same look, both bodies)
  r=JSON.parse(await V.ev(`(async()=>{const looks=[];for(const body of ['m','f']){const lk=Object.assign({},lookMini(),{w:wdEnc(S.look.w),body});looks.push(lk);await peerSprite(lk);}
    CO.peers=looks.map((lk,i)=>({peer:'v'+i,presence:{n:['Robin','Sam'][i],x:P.x-1.5+i*3,z:P.z+1,lk,day:2,r:S.room||'',d:'E',c:'idle',rf:-1},updatedAt:Date.now()}));
    const names=looks.map(lk=>peerName(lk,''));const t0=performance.now();while(performance.now()-t0<15000){await new Promise(r=>setTimeout(r,200));if(names.every(n=>PL2.built.has(n+'|move')))break;}
    const out={names,built:names.map(n=>PL2.built.has(n+'|move')),bodies:names.map(n=>PL2.peers[n]&&pl2Body(PL2.peers[n].w))};CO.peers=[];return JSON.stringify(out);})()`));
  ok('friends are drawn from v2, each in their own body',r.built.every(v=>v)&&r.bodies.join()==='m,f',r);
  if(OUT){await V.pg.waitForTimeout(300);await V.pg.screenshot({path:path.join(OUT,'pl2_v2.png')});}
  ok('v2 plays with no page errors',V.errs.length===0,V.errs.slice(0,3));
  await V.ctx.close();
  // ---- a layer with no v2 sheet: today's path; forced, v2 without it
  const drop=hair?['pl2_'+hair+'_'+bd]:[];
  const N=await open(b,'hd=1',{stub:true,drop});await N.pg.waitForTimeout(2500);
  r=await N.ev(`JSON.stringify({ok:__pl2.ok('idle'),cur:__pl2.cur(),hd2:!!HD.spr.farmer})`);r=JSON.parse(r);
  ok('a layer without a v2 sheet: the look keeps today\'s path',hair&&!r.ok&&!r.cur,Object.assign(r,{dropped:drop}));
  ok('no page errors (fallback)',N.errs.length===0,N.errs.slice(0,3));await N.ctx.close();
  const Fz=await open(b,'hd=1&pl2=1',{stub:true,drop});
  ok('?pl2=1 forces v2 and leaves that layer out',await until(Fz.ev,`__pl2.force()&&__pl2.cur()&&__pl2.cur().clip==='idle'`),await Fz.ev(`JSON.stringify(__pl2.cur())`));
  if(OUT)await Fz.pg.screenshot({path:path.join(OUT,'pl2_forced.png')});
  ok('no page errors (forced)',Fz.errs.length===0,Fz.errs.slice(0,3));await Fz.ctx.close();
  // ---- while the v2 sheets load: today's art, then v2
  const Ld=await open(b,'hd=1',{stub:true,delay:4000});
  r=JSON.parse(await Ld.ev(`JSON.stringify({cur:__pl2.cur(),fr:P._fr&&P._fr[0]})`));
  ok('while the v2 sheets load, today\'s art is drawn',!r.cur&&r.fr==='farmer',r);
  ok('then v2',await until(Ld.ev,`__pl2.cur()&&__pl2.cur().clip==='idle'`,25000));
  ok('no page errors (loading)',Ld.errs.length===0,Ld.errs.slice(0,3));await Ld.ctx.close();
  // ---- without ?hd=1 nothing changes (the stub served all the same)
  const Off=await open(b,'',{stub:true});
  r=JSON.parse(await Off.ev(`(()=>{startAnim('axe',.55,null,()=>{});const a=P.anim;const out={on:__pl2.on(),pl2:HD.pl2===undefined,anim:a&&a.pl2===undefined&&a.fireAt===undefined&&a.dur===.72};P.anim=null;return JSON.stringify(out);})()`));
  await Off.pg.waitForTimeout(800);const off2=await Off.ev(`JSON.stringify({cur:__pl2.cur(),built:__pl2.built().length})`);
  ok('without ?hd=1: no v2 data, swings timed as today, nothing composed',!r.on&&r.pl2&&r.anim&&JSON.parse(off2).built===0&&!JSON.parse(off2).cur,[r,off2]);
  ok('no page errors (flag off)',Off.errs.length===0,Off.errs.slice(0,3));await Off.ctx.close();
  // ---- the face on v2 frames: the real sheets, forced (the stub has no face)
  {const Fc=await open(b,'hd=1&pl2=1');const BUILT=`(()=>{const B=PL2.built.get('farmer|move');return !!B&&B.sig===wdSig(S.look.w)+pl2Body(S.look.w);})()`;
    // the idle sheet's pixels, facing S, W, N, E (rgba), for a look
    const IDLE=`(()=>{const B=PL2.built.get('farmer|move'),d=pl2D(),C=d.clips.idle;return Array.from(B.c.getContext('2d').getImageData(0,C.row*128,C.n*96,4*128).data);})()`;
    ok('v2 face: the move group is composed from the real sheets',await until(Fc.ev,BUILT,60000));
    r=JSON.parse(await Fc.ev(`(()=>{const d=pl2D(),bd=pl2Body(S.look.w),C=d.clips.idle,out={};for(const dir of d.facings){out[dir]=[];for(let f=0;f<C.n;f++){const F=PL2.face.get(pl2FaceKey(bd,'idle',dir,f));
      out[dir].push(F?[F.e2?F.e2.boxes.length:0,!!F.m2]:null);}}out.blink=C.blink;return JSON.stringify(out);})()`));
    const S0=r.S||[],bl=r.blink;
    ok('v2 face: both eyes and the mouth found facing you; one eye side on; none facing N; the blink frame drawn shut',S0.every((v,f)=>v&&(f===bl?v[0]===0:v[0]===2&&v[1]))&&(r.E||[]).every(v=>v&&(v[0]===1||v[0]===0))&&(r.W||[]).every(v=>v&&(v[0]===1||v[0]===0))&&(r.N||[]).every(v=>v===null),r);
    const plain=JSON.parse(await Fc.ev(`JSON.stringify(${IDLE})`));
    await Fc.ev(`(()=>{const w=S.look.w;w.it.brows='arched';w.it.lips='full';w.it.eyes='long';w.c=w.c||{};w.c.lip='#c0283c';applyLook();return 1;})()`);await until(Fc.ev,BUILT,60000);
    const it=JSON.parse(await Fc.ev(`JSON.stringify(${IDLE})`));const n=Math.min(plain.length,it.length),W=r.S.length*96,diff={S:0,W:0,N:0,E:0},air=[0];
    for(let i=0;i<n;i+=4){if(plain[i]===it[i]&&plain[i+1]===it[i+1]&&plain[i+2]===it[i+2]&&plain[i+3]===it[i+3])continue;const y=Math.floor(i/4/W),dir=['S','W','N','E'][Math.floor(y/128)];diff[dir]++;if(!plain[i+3])air[0]++;}
    ok('v2 face: brows, lashes and lipstick painted on the face facing you and side on, nothing facing N, nothing off the body',diff.S>40&&diff.W>4&&diff.E>4&&diff.N===0&&air[0]===0,{diff,air:air[0]});
    // the fear face on a v2 frame, at the top of the fear
    r=JSON.parse(await Fc.ev(`(()=>{const B=PL2.built.get('farmer|move');const p={clip:'idle',f:0,c:B.c},st=t=>({tier:t,glance:0,tear:t>=4,sweat:t===3});
      const c4=fearSprFaceV2(p,'S',st(4)),c0=fearSprFaceV2(p,'S',st(0)),cn=fearSprFaceV2(p,'N',st(4));return JSON.stringify({t4:!!c4&&c4.k2===1&&c4.width===52,t0:c0===null,n:cn===null});})()`));
    ok('v2 face: the fear face is painted on a v2 frame at the top of the fear, nothing at none, nothing facing N',r.t4&&r.t0&&r.n,r);
    // the wound rides the frame's torso point (pl2Wound: the gash's move from today's place)
    r=JSON.parse(await Fc.ev(`(()=>{const d=pl2D(),bd=pl2Body(S.look.w),q=pl2Pt(bd,'idle','S',0).torso.wound;PL2.cur={clip:'idle',f:0,dir:'S'};PL2.hand={fr:FRAME_NO};const v=pl2Wound();
      PL2.cur={clip:'idle',f:0,dir:'N'};const vn=pl2Wound();return JSON.stringify({q,v,vn});})()`));
    ok('v2 face: the gore wound sits on the frame\'s torso point (a few pixels from today\'s place), facing N too',Array.isArray(r.v)&&Math.abs(r.v[0])<8&&Math.abs(r.v[1])<10&&Array.isArray(r.vn),r);
    // each weapon's own tip and depth (the one-handed batch's strike), the club on "tip"
    r=JSON.parse(await Fc.ev(`(()=>{const pt={tip:[10,20],depth:'both',tips:{sickle:[30,40],blade:[50,60]},depths:{sickle:'back',blade:'front',machete:''}};
      return JSON.stringify({club:pl2TipOf(pt,'club'),sickle:pl2TipOf(pt,'sickle'),none:pl2TipOf(null,'club'),pc:pl2Parts(pt,'club'),ps:pl2Parts(pt,'sickle'),pb:pl2Parts(pt,'blade'),pm:pl2Parts(pt,'machete'),old:pl2Parts({tip:[1,1],depth:'back'},'axe')});})()`));
    ok('a weapon\'s own tip and depth on the strike; the club and today\'s tools as before',JSON.stringify(r.club)==='[10,20]'&&JSON.stringify(r.sickle)==='[30,40]'&&r.none===null&&r.pc.back&&r.pc.front&&r.ps.back&&!r.ps.front&&!r.pb.back&&r.pb.front&&!r.pm.back&&!r.pm.front&&r.old.back&&r.old.front,r);
    // tall boots over the bottoms on v2 (clothes2.js, per item): wellies and riding boots after the bottom and under the top; low
    // shoes and sneakers under the bottom; today's order (wdLayers) unchanged
    // (batch 3 round 2) checked on the order the v2 COMPOSER uses (wdLayers during a v2 wdComposeRows, c2V2Order), not only pl2Layers'
    // list: reordering the list alone left the boots under the bottoms in the game. A skirt tagged overBoots stays over a tall boot
    r=JSON.parse(await Fc.ev(`(()=>{const w=JSON.parse(JSON.stringify(S.look.w)),out={};w.it.bottom='trousers';w.it.top='shirt';
      const pos=(v,k)=>[v.indexOf(k==='shoes'?'shoes':k),v.indexOf('bottom'),v.indexOf('top')];
      for(const s of ['wellies','ridingboots','shoes','sneakers']){w.it.shoes=s;const v2=pl2Layers(w).map(x=>x.L.kind),cv=typeof c2V2Order==='function'?c2V2Order(w):[],x1=wdLayers(w,'').map(x=>x.kind);
        out[s]={v2:pos(v2,'shoes'),cv:pos(cv,'shoes'),x1:[x1.indexOf('shoes'),x1.indexOf('bottom')]};}
      w.it.bottom='skirt';w.it.shoes='wellies';const sk=c2V2Order(w);out.skirt=[sk.indexOf('shoes'),sk.indexOf('bottom')];return JSON.stringify(out);})()`));
    const tall=s=>['v2','cv'].every(k=>r[s][k][0]>r[s][k][1]&&r[s][k][0]<r[s][k][2]),low=s=>['v2','cv'].every(k=>r[s][k][0]<r[s][k][1]),x1=s=>r[s].x1[0]<r[s].x1[1];
    ok('tall boots are drawn over the bottom and under the top on v2 (the composer\'s order and the layer list); low shoes and sneakers under the bottom; a skirt over the boots; today\'s order unchanged',
       tall('wellies')&&tall('ridingboots')&&low('shoes')&&low('sneakers')&&['wellies','ridingboots','shoes','sneakers'].every(x1)&&r.skirt[0]<r.skirt[1],r);
    // (batch 4) a long coat and a one-piece tagged overBoots: tallOrder tests only the bottom's tag, so over trousers the tall boot goes
    // over them and under the coat (the judge sheets kept it under the trousers and the boots read as ankle shoes); with a one-piece the
    // boot stays under it
    r=JSON.parse(await Fc.ev(`(()=>{const w=JSON.parse(JSON.stringify(S.look.w));w.it.bottom='trousers';w.it.top='tee';w.it.shoes='wellies';w.it.outer='trench';
      const c=c2V2Order(w),out={coat:[c.indexOf('bottom'),c.indexOf('shoes'),c.indexOf('outer')],flags:(wdItem('outer','trench')||{}).flags||[],rflags:(wdItem('top','robe')||{}).flags||[]};
      const w2=JSON.parse(JSON.stringify(w));delete w2.it.bottom;delete w2.it.outer;w2.it.top='robe';const c2=c2V2Order(w2);out.one=[c2.indexOf('shoes'),c2.indexOf('top')];return JSON.stringify(out);})()`));
    ok('a long coat tagged overBoots over trousers: the tall boot over the trousers and under the coat; with a one-piece the boot under it',
       r.coat[0]>=0&&r.coat[0]<r.coat[1]&&r.coat[1]<r.coat[2]&&r.one[0]>=0&&r.one[0]<r.one[1]&&r.flags.includes('overBoots')&&r.rflags.includes('overBoots'),r);
    // the socks as their own v2 layers (batch 3): without a sock sheet nothing changes; with one (a stand-in entry here) the v2 compose
    // draws a sock layer under the shoes, and the base keeps its knee band as skin while the sock layer maps it to the socks' colour
    r=JSON.parse(await Fc.ev(`(()=>{const w=JSON.parse(JSON.stringify(S.look.w));w.it.bottom='shortshorts';w.it.shoes='shoes';w.it.socks='knee';
      const out={};const d=pl2D(),bd=pl2Body(w),n='pl2_socks_knee_'+bd,had=d.sheets[n];out.real=!!had;
      try{delete d.sheets[n];PL2.grp.clear();out.none=c2SockOf(w);out.ord0=c2V2Order(w);d.sheets[n]={group:'move',clips:[],stand:1};out.name=c2SockOf(w);out.ord=c2V2Order(w);out.list=pl2Layers(w).map(x=>x.id);
        const key=[...wdKeys2(WD_BASE.knee,'skin')][3][0];out.base=c2V2Map(w,{kind:'base',e:wdItem('base','base')}).M.get(key);out.sock=c2V2Map(w,{kind:'socks',e:wdGet(w,'socks')}).M.get(key);}
      finally{if(had)d.sheets[n]=had;else delete d.sheets[n];PL2.grp.clear();}return JSON.stringify(out);})()`));
    ok('socks: no layer without a v2 sock sheet; with one, a sock layer under the shoes, the base\'s knee band skin and the sock\'s the sock colour',
       r.none===null&&!r.ord0.includes('socks')&&r.name==='pl_socks_knee'&&r.ord.indexOf('socks')>0&&r.ord.indexOf('socks')<r.ord.indexOf('shoes')&&r.list.includes('socks_knee')&&JSON.stringify(r.base)!==JSON.stringify(r.sock),r);
    ok('no page errors (v2 face)',Fc.errs.length===0,Fc.errs.slice(0,3));await Fc.ctx.close();}
  await b.close();fs.rmSync(STUB,{recursive:true,force:true});console.log(fails?`${fails} FAILED`:'ALL PASS');process.exit(fails?1:0);})();
