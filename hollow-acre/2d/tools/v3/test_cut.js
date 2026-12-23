/* The cutscenes' test (src/cut3.js, src/cut3scenes.js): every scene plays to its end, and is skipped at once, in the middle and near the end,
   on a desktop and an upright phone. Each way must give the same game back (the player, the people, the camera, the controls, the save) and
   call done once, with no page error. Then the player's own keys, taps and hold-to-skip are driven for real on one scene.
   Usage: node tools/v3/test_cut.js [url of a build] [scene ...] [--phone | --desktop]     (playwright; the build served over http) */
const {chromium}=require('playwright');
const url=(process.argv[2]||'http://127.0.0.1:8941/test2d_rel367.html')+'?v3=1&sh=1',only=process.argv.slice(3).filter(a=>a[0]!=='-'),on=process.argv.includes('--phone')?'phone':process.argv.includes('--desktop')?'desktop':'';
let bad=0;const ok=(c,m)=>{if(!c){bad++;console.log('  FAIL',m);}};
const SNAP=`(()=>{const st=JSON.stringify(S,(k,v)=>k==='mode'||k==='flashlight'?undefined:v);let h=0;for(let i=0;i<st.length;i++)h=(h*31+st.charCodeAt(i))|0;
  return JSON.stringify({mode:S.mode,paused:!!S.paused,s:h,P:[P.x,P.z,P.dir,P.clip,!!P.anim],npc:npcs.map(n=>+!!n.vis).join(''),H:H.vis,cine:cine===null,hud:['hud','buttons','title'].map(k=>$(k).hidden).join(),ctl:joy.x+','+joy.y+','+Object.values(keys).some(Boolean),on:!!CUT3.cur});})()`;
async function run(b,name,o){const ctx=await b.newContext(o);await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage(),errs=[];pg.on('pageerror',e=>errs.push(String(e.stack||e).slice(0,300)));pg.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|net::ERR|WebSocket|fonts\.g/.test(m.text()))errs.push(m.text().slice(0,300));});
  const ev=c=>pg.evaluate(c=>__game.ev(c),c);
  await pg.goto(url,{timeout:90000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:90000});
  await pg.evaluate(s=>{window.__snap=s;},SNAP);await ev(`(()=>{startCine=()=>{};GDA.shown=true;$('title').hidden=true;S.mode='play';if(typeof val3New==='function')try{val3New();}catch(e){}S.hour=11;S.paused=false;fade(0);setInterval=()=>0;CUT3.manual=true;CUT3.mute=true;CUT3.keepArt=1;window.__step=(id,skipAt,pick)=>{const a=eval(window.__snap);let n=0,sk=null;CUT3.auto=.05;CUT3.pick=pick;
    if(!cut3Play(id,s=>{n++;sk=s;}))return 'none';let t=0,q=0;const T=900;while(CUT3.cur&&t<T){if(skipAt>=0&&t>=skipAt){skipAt=-1;cut3Skip();}if((q++&7)&&skipAt!==0)cut3Step(CUT3.cur,1/20);else cut3Tick(1/20);t+=1/20;}return JSON.stringify({a,z:eval(window.__snap),t:+t.toFixed(1),n,sk,stuck:!!CUT3.cur});};})()`);
  const ids=(await ev('Object.keys(CUT3.scenes).join()')).split(',').filter(k=>!only.length||only.includes(k)),t0=Date.now();
  for(const id of ids){const go=async(at,pick)=>{const r=JSON.parse(await ev(`__step(${JSON.stringify(id)},${at},${pick||0})`)),{a,z}=r;
      ok(r.n===1&&!r.stuck,`${name} ${id} at ${at}: done ${r.n} times, stuck ${r.stuck}`);ok(r.sk===(at>=0),`${name} ${id} at ${at}: skipped=${r.sk}`);ok(z===a,`${name} ${id} at ${at}: not the same game after\n    ${a}\n    ${z}`);return r;};
    const full=await go(-1,0),T=full.t;await go(-1,1);if(await ev(`!!CUT3.scenes[${JSON.stringify(id)}].mark`)){await ev('CUT3.stage=1');await go(-1,0);await ev('CUT3.stage=0');}await go(0);await go(T*.5);await go(Math.max(.1,T-1.2));
    const lines=await ev(`(()=>{let n=0;const w=L=>{for(const b of L){if(b.say)n++;if(b.ask)n++,w(b.ask[0][1]||[]);}};w(CUT3.scenes[${JSON.stringify(id)}].beats);return n;})()`);ok(lines<=25,`${id}: ${lines} lines`);
    console.log(`  ${name} ${id}: ${T} s, ${lines} lines`);}
  const till=async(c,ms)=>{const t=Date.now();while(Date.now()-t<(ms||15000)){if(await ev('!!('+c+')'))return true;await pg.waitForTimeout(100);}return false;};   // (a phone's picture is slow to draw on a machine with no graphics card)
  // on the real ground a cut is a cut: two frames after one, the game's camera is where the scene put it
  if(ids.includes('the_will')){const cc=JSON.parse(await pg.evaluate(()=>new Promise(r=>{const E=s=>__game.ev(s);E("CUT3.auto=1;S.mode='play';cut3Play('the_will',()=>{})");for(let i=0;i<6000&&E('CUT3.cur&&CUT3.cur.i<CUT3.cur.beats.length-1');i++)E('cut3Tick(1/30)');requestAnimationFrame(()=>requestAnimationFrame(()=>r(E("JSON.stringify([CUT3.cur?1:0,CUT3.cur&&CUT3.cur.cam.k,cam.x-CUT3.cur.o.x,CUT3.cur.cam.x])")))) ;})));
    ok(cc[0]===1&&cc[1]>=2&&Math.abs(cc[2]-cc[3])<.05,name+' a cut slides: '+JSON.stringify(cc));await ev('(()=>{cut3Skip();for(let i=0;i<90&&CUT3.cur;i++)cut3Tick(1/30);})()');}
  // a redrawn person: their own sheet, stride and black clothes when they're in; today's while they aren't
  const pp=JSON.parse(await ev(`(()=>{const P=CUT3.people={},a={id:'mae',s:'mae',clip:'walk',dir:'E',d:.3,t:0,ph:0,pose:null};P.mae={s:'nobody'};const none=cut3Person('mae');P.mae={s:'cora',fpm:10.7,walk:[1,8],h:46};const one=cut3Person('mae',true),w=cut3FrmOwn(a,one);P.mae.black='ida';const b=cut3Person('mae',true);a.clip='idle';const i=cut3FrmOwn(a,one);CUT3.people=null;return JSON.stringify([none,one&&one.use,one&&one.black,w,b&&b.use,b&&b.black,i]);})()`));
  ok(JSON.stringify(pp)==='[null,"cora",false,["walk","E",4],"ida",true,["walk","E",0]]',name+' a redrawn person: '+JSON.stringify(pp));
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
