/* Friends on the player sheet v2, and a tool group on first use (flag on). Opens a readable build with ?hd=1 and checks, on what the game
   draws (pl2.js's pl2DrawPeer; since follow-up 2 wardrobe378's 2x hybrid isn't even built while v2's data is in, V2_UI.md):
   - three friends on screen (three looks, both bodies, v2 hair) are each composed from v2 with their own body, and no 2x hybrid for them;
   - a friend's new look builds only their v2 move group (friends' tool groups aren't composed ahead: each would hold about 19 MB more);
   - a friend is drawn from their own v2 sheet (detail finer than a game pixel);
   - a friend's first use of a tool: their v2 idle stands in at once (never blank, never the hybrid), then the tool clip, from their tool
     group and the tool's own v2 sheet for their body, once those are in;
   - a friend who leaves the screen is let go a few seconds later, and their composed sheets with them;
   - memory: the composed v2 sheets held for you alone, with the three friends on screen, and after they leave; the peak while composing.
   Usage: node test_peers2x.js <url of the build> [outdir]       PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html',OUT=process.argv[3]||null;if(OUT)fs.mkdirSync(OUT,{recursive:true});
let fails=0;const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info):''));};
const MB=b=>+(b/1048576).toFixed(1);
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
  await pg.goto(url+(url.includes('?')?'&':'?')+'hd=1',{timeout:120000});
  await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});
  await pg.waitForFunction(()=>__game.ev('!!(pl2D()&&PL2.built.get("farmer|move"))'),null,{timeout:30000}).catch(()=>{});await pg.waitForTimeout(800);
  const ev=c=>pg.evaluate(c=>__game.ev(c),c);await ev(`S.hour=11;S.paused=false;1`);
  // the composed sheets held: v2's (you, friends, the tools' packed sheets) and the 2x hybrid's (hd: sheets and fists), each canvas once
  const held=`(()=>{const seen=new Set(),sz=c=>{if(!c||seen.has(c))return 0;seen.add(c);return c.width*c.height*4;};let you=0,friends=0,tools=0,hyb=0;
    for(const [k,v] of PL2.built)if(k.startsWith('farmer|'))you+=sz(v.c);else friends+=sz(v.c);for(const c of PL2.tools.values())tools+=sz(c);
    for(const [k,im] of Object.entries(HD.img))if(k.startsWith('hd:'))hyb+=sz(im);for(const f of Object.values(HD.fist))if(f&&f.c)hyb+=sz(f.c);
    return {you,friends,tools,hyb,peak:HD.peak||0};})()`;
  const mine=await ev(held);
  // ---- three friends on screen
  let r=await ev(`(async()=>{const looks=[],bodies=['f','m','f'];const pick=(id)=>WD.reg.find(e=>e.pos==='hair'&&e.layer==='pl_hair_'+id)||WD.reg.find(e=>e.pos==='hair'&&e.layer&&pl2D().sheets['pl2_'+e.layer.slice(3)+'_m']);
    for(const [hair,body,g] of [['bangs','f','w'],['spiky','m','m'],['curly','f','t']]){const w=JSON.parse(JSON.stringify(S.look.w));const h=pick(hair);if(h)w.it.hair=h.id;w.c.hair=['#9a5a2a','#14100e','#d8c27a'][looks.length];
      const lk=Object.assign({},lookMini(),{w:wdEnc(w),body,gender:g});looks.push(lk);await peerSprite(lk);}
    CO.peers=looks.map((lk,i)=>({peer:'t'+i,presence:{n:['Robin','Sam','Kit'][i],x:P.x-2+i*2,z:P.z+1.2,lk,day:2,r:S.room||'',d:'S',c:'idle'},updatedAt:Date.now()}));
    const names=looks.map(lk=>peerName(lk,''));window.__T={looks,names,bodies};
    const done=n=>{const Q=PL2.peers[n],B=Q&&Q.w&&PL2.built.get(n+'|move');return !!(B&&B.sig===wdSig(Q.w)+pl2Body(Q.w));};
    const t0=performance.now();while(performance.now()-t0<20000){await new Promise(r=>setTimeout(r,200));if(names.every(done))break;}
    await new Promise(r=>setTimeout(r,600));
    return {names,built:names.map(done),bodies:names.map(n=>PL2.peers[n]&&pl2Body(PL2.peers[n].w)),
      own:names.map((n,i)=>{const Q=PL2.peers[n];if(!Q)return false;const G=pl2Group(Q.w,'move');return G.all&&G.hl.length>=4&&G.hl.every(x=>x.n.endsWith('_'+bodies[i]))&&G.hl.some(x=>/^hair/.test(x.e.layer||''));}),
      groups:names.map(n=>[...PL2.built.keys()].filter(k=>k.startsWith(n+'|')).map(k=>k.split('|')[1])),
      hybrid:names.map(n=>!!(HD.spr[n]||HD.img['hd:'+n]||HD.fist[n+'_hoe']||HD.spr[n+'_hoe']))};})()`);
  ok('three friends on screen are each composed from v2 with their own body (and no 2x hybrid for them)',
    r.names.every(n=>/^peer/.test(n))&&r.built.every(v=>v)&&r.bodies.join()==='f,m,f'&&r.own.every(v=>v)&&r.hybrid.every(v=>!v),r);
  ok('a friend\'s new look builds only their v2 move group',r.groups.every(g=>g.join()==='move'),r.groups);
  // drawn from their own v2 sheet: the blit takes it, and the frame on the view has detail finer than a game pixel
  const d=await ev(`(()=>{const n=__T.names[0],m=SPR[n],X=200,Y=150,k=HD.k,B=PL2.built.get(n+'|move');const seen=[];const _b=pl2Blit;pl2Blit=function(p){seen.push(p&&p.c===B.c);return _b.apply(this,arguments);};
    try{ctx2.fillStyle='#ff00ff';ctx2.fillRect(X-40,Y-80,80,100);drawSpr(n,X,Y,'idle','S',0);}finally{pl2Blit=_b;}const a=ctx2.getImageData((X-m.ax)*k,(Y-m.ay)*k,m.fw*k,m.fh*k).data,W=m.fw*k;
    let fine=0;for(let y=0;y<m.fh;y++)for(let x=0;x<m.fw;x++){const i=((2*y)*W+2*x)*4;for(const j of [i+4,i+W*4,i+W*4+4])if(a[j]!==a[i]||a[j+1]!==a[i+1]||a[j+2]!==a[i+2]){fine++;break;}}return {fine,own:seen.length===1&&seen[0]};})()`);
  ok('a friend is drawn from their own v2 sheet',d.fine>50&&d.own,{finerThanAGamePixel:d.fine,fromTheirSheet:d.own});
  if(OUT){await pg.waitForTimeout(400);await pg.screenshot({path:path.join(OUT,'friends_2x.png')});}
  const three=await ev(held);
  // ---- a friend's first hoe: what pl2DrawPeer draws, frame by frame, until the hoe group and the hoe's sheet are in
  r=await ev(`(async()=>{const i=0,n=__T.names[i],lk=__T.looks[i],bd=__T.bodies[i],X=200,Y=150,k=HD.k,m=SPR[n],grade=pl2Grade('hoe'),log=[];
    const draw=()=>{const blits=[],parts=[];const _b=pl2Blit,_t=pl2ToolPart;pl2Blit=function(p){blits.push(p);return _b.apply(this,arguments);};pl2ToolPart=function(c){parts.push(c);return _t.apply(this,arguments);};
      let ret;try{ctx2.fillStyle='#ff00ff';ctx2.fillRect(X-60,Y-90,120,120);ret=pl2DrawPeer(X,Y,P.x,P.z,lk,'S','idle',performance.now()/1000,'Robin',undefined,{anim:{clip:'hoe',t:.3,dur:1,dir:'S'},spd:0,r2:-1});}
      finally{pl2Blit=_b;pl2ToolPart=_t;}
      const a=ctx2.getImageData((X-m.ax)*k,(Y-m.ay)*k,m.fw*k,m.fh*k).data;let drawn=0;for(let j=0;j<a.length;j+=4)if(!(a[j]===255&&a[j+1]===0&&a[j+2]===255))drawn++;
      const p=blits[0],M=PL2.built.get(n+'|move'),H=PL2.built.get(n+'|hoe'),T=PL2.tools.get('pl2_tool_hoe_'+bd+'|'+grade);
      return {ret,clip:p&&p.clip,blits:blits.length,fromMove:!!(p&&M&&p.c===M.c),fromHoe:!!(p&&H&&p.c===H.c),tool:parts.length,toolOwn:parts.length>0&&parts.every(c=>c===T),drawn,hyb:!!(HD.spr[n+'_hoe']||HD.img['hd:'+n+'_hoe'])};};
    const before=[...PL2.built.keys()].filter(q=>q.startsWith(n+'|hoe')).length,first=draw();log.push(first);let last=first;const t0=performance.now();
    while(performance.now()-t0<20000&&last.clip!=='hoe'){await new Promise(r=>setTimeout(r,100));last=draw();log.push(last);}
    const stand=log.filter(x=>x.clip!=='hoe');return {before,first,last,frames:log.length,standIn:stand.length,standOk:stand.every(x=>x.ret&&x.clip==='idle'&&x.fromMove&&x.tool===0&&x.drawn>500&&!x.hyb)};})()`);
  ok('a friend\'s first tool use: their v2 idle stands in at once, then the tool clip from their tool group and the tool\'s own v2 sheet for their body',
    r.before===0&&r.first.clip==='idle'&&r.standOk&&r.last.ret&&r.last.clip==='hoe'&&r.last.fromHoe&&r.last.toolOwn&&r.last.drawn>500&&!r.last.hyb,r);
  // ---- they leave the screen: let go
  await ev(`CO.peers.forEach(p=>{p.presence.x+=200;});1`);await pg.waitForTimeout(4500);
  r=await ev(`({left:__T.names.map(n=>!!PL2.peers[n]||[...PL2.built.keys()].some(k=>k.startsWith(n+'|'))),hyb:Object.keys(WDH.peers).length})`);
  ok('friends who leave the screen are let go, with their composed sheets',r.left.every(v=>!v)&&r.hyb===0,r);
  const gone=await ev(held);
  console.log(`memory (decoded, composed): you alone ${MB(mine.you)} MB of v2 groups and ${MB(mine.tools)} MB of tools; with three friends on screen ${MB(three.friends)} MB more; `+
    `after they leave ${MB(gone.friends)} MB; the 2x hybrid ${MB(mine.hyb)} / ${MB(three.hyb)} / ${MB(gone.hyb)} MB; peak sheets decoded ${MB(gone.peak)} MB`);
  ok('no page errors',errs.length===0,errs.slice(0,3));
  await b.close();console.log(fails?`${fails} FAILED`:'ALL PASS');process.exit(fails?1:0);})();
