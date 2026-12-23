/* The Keeper and the Hollow (src/keep3.js, src/gifts3.js), played in a readable build with the clock run fast: `update` is stepped by hand, a
   thirtieth of a second at a time, so a night takes a second or two.  It works with the other parts of the rebuild there or not.
   Usage: node test_keep.js <url of the build, without a query> [part ...] [--shots <folder>]   parts: off lamp (all when none is named) */
const {chromium}=require('playwright');
const A=process.argv.slice(2),url=A.find(a=>/^http/.test(a))||'http://127.0.0.1:8924/test2d_rel367.html',si=A.indexOf('--shots'),SH=si>=0?A[si+1]:null;
const want=A.filter((a,i)=>!/^http|^--/.test(a)&&i!==si+1),has=p=>!want.length||want.includes(p);
let bad=0;const ok=(c,m,x)=>{if(!c)bad++;console.log((c?'  ok   ':'  FAIL ')+m+(c||x===undefined?'':'   got '+JSON.stringify(x)));};
(async()=>{const b=await chromium.launch(),errs=[];
  const open=async q=>{const ctx=await b.newContext({viewport:{width:1280,height:720},serviceWorkers:'block'});await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());const pg=await ctx.newPage();
    pg.on('pageerror',e=>errs.push(q+': '+String(e.stack||e.message).slice(0,300)));pg.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|net::ERR|favicon|WebSocket/.test(m.text()))errs.push(q+' console: '+m.text().slice(0,300));});
    pg.J=(c,...a)=>pg.evaluate(([x,a])=>{window.__a=a;return __game.ev(x);},[c,a]);pg.load=async()=>{await pg.goto(url+q,{timeout:240000,waitUntil:'commit'});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:240000});};
    pg.shot=async n=>{if(SH){await pg.waitForTimeout(250);await pg.screenshot({path:SH+'/'+n+'.png'});}};await pg.load();return pg;};
  // a new farm at the point where the keeping starts: the will read, the tools in hand (and the story's hold on the clock let go)
  const fresh=async pg=>{await pg.J("if(typeof ST3!=='undefined'){ST3.lamp=true;ST3.skip=true;}1");await pg.evaluate(()=>document.getElementById('begin').click());await pg.waitForTimeout(400);await pg.evaluate(()=>document.getElementById('cGo').click());await pg.waitForTimeout(700);
    await pg.evaluate(()=>{try{__game.skip();}catch(e){}});await pg.waitForFunction(()=>__game.S.mode==='play',null,{timeout:30000});await pg.waitForTimeout(600);
    await pg.J(`if(typeof ST3_BEATS!=='undefined')for(const b of ST3_BEATS)delete b.h;S.tut.off=true;S.readLetter=true;S.foundCabin=true;S.everTilled=S.everPlanted=S.everWatered=true;window.__n=[];for(const k of ['hint','lamp','share','bounds','gift','dawn','hollow'])v3On(k,d=>__n.push(k+(d&&(d.id||d.stone||(d.lit!==undefined?(d.lit?'+':'-'):d.phase))||'')));
      window.KT={run(h,f){let n=0;while(S.hour<h&&S.mode==='play'&&n++<20000){update(1/30);if(f&&f())break;}return S.hour;},sec(s,f){for(let i=0;i<s*30&&S.mode==='play';i++){update(1/30);if(f)f(i);}},
        go(x,z,d){P.x=x;P.z=z;P.dir=d||P.dir;P.fx=d==='E'?1:d==='W'?-1:0;P.fz=d==='S'?1:d==='N'?-1:0;P.anim=null;},room(k){S.room=k;},lampAt(){const p=kp3LampAt();S.room='cabin';KT.go(p.x,p.z,'N');}};1`);};
  if(has('off')){console.log('the switch off');const pg=await open('');
    const r=await pg.J("JSON.stringify([V3.on,typeof kp3Lamp,kp3Lamp().lit,kp3Kept(1),'v3' in S,interact.some(i=>i.v3),/kp3/.test(String(update)+String(newDay)+String(hollowUpdate)+String(lifeDrawables)+String(loadGame)),!!document.getElementById('cLamp')])");
    ok(r==='[false,"function",false,false,false,false,false,false]','nothing is wrapped, asked for, drawn or saved',r);await pg.context().close();}
  const pg=has('lamp')?await open('?v3=1&sh=1'):null;
  if(has('lamp')){console.log('the lamp, and the first evening');await fresh(pg);
    await pg.J("KT.lampAt();S.hour=18.4;1");await pg.waitForTimeout(400);let r=await pg.J("ctx.label");ok(r==='Light the lamp','by the bed at dusk, your hand goes to the lamp',r);
    await pg.keyboard.press('KeyX');await pg.waitForTimeout(500);r=await pg.J("JSON.stringify([kp3Lamp().lit,__n.includes('lamp+'),getComputedStyle($('cLamp')).display])");ok(r==='[true,true,"flex"]','X lights it; the notice is given; the small lamp is on the HUD',r);await pg.shot('lamp_room');
    r=await pg.J("S.room=null;KT.go(KP3P.post().x-3.6,KP3P.post().z-2.4,'N');const a=[KP3.at.x,KP3.at.z].join();S.hour=19;KT.run(22);const f=HOUSES[0].e.night;JSON.stringify([/^kp3_/.test(f||''),a===[KP3.at.x,KP3.at.z].join(),H.state,kp3Lamp().oil<14])");
    ok(r==='[true,true,"gone",true]','one window lit; on the first night nothing walks; the oil goes down',r);await pg.shot('lamp_yard');
    r=await pg.J("const w=[];const _t=A.tone;A.tone=function(){w.push(1);};A.ok=true;KT.run(25.95);A.tone=_t;JSON.stringify([w.length>0,__n.includes('hintwhistle')])");ok(r==='[true,true]','two in the morning: a train, a long way off',r);
    r=await pg.J("newDay(' ');S.hour=6.5;if(typeof st3Go==='function')st3Go('prints');KT.go(KP3P.under().x,KP3P.under().z+1.6,'N');S.mode='play';fade(0);KT.sec(.5);const L=kp3Ring(),e=L[L.length-1],u=KP3P.under();JSON.stringify([S.day,kp3Dew(),L.length>40,Math.hypot(e[0]-u.x,e[1]-u.z)<.2,__n.includes('hintprints'),kp3Lamp().lit])");
    ok(r==='[2,true,true,true,true,true]','the morning: a ring of prints that stops under the window, the lamp still lit',r);await pg.shot('prints');
    r=await pg.J("KP3.at.x>KP3P.win().x&&KP3.face");ok(/^N/.test(r),'the scarecrow’s head is turned to the house',r);
    r=await pg.J("S.hour=7.9;KT.run(8.2);kp3Lamp().lit");ok(r===false,'by eight the lamp is turned down',r);
    r=await pg.J("kp3S().lamp.oil=1.2;kp3S().lamp.can=0;S.flasks=0;S.day=3;S.hour=19;KP3.day=0;kp3SetLit(1);KT.run(21);JSON.stringify([kp3Lamp().lit,kp3Lamp().oil,__n[__n.length-1]])");ok(r==='[false,0,"lamp-"]','run dry, it goes out',r);
    r=await pg.J("KT.lampAt();kp3LampAct();const a=kp3Lamp().lit;S.flasks=1;kp3LampAct();JSON.stringify([a,kp3Lamp().lit,S.flasks,Math.round(kp3Lamp().oil)])");ok(r==='[false,true,0,14]','no oil, no light; a flask fills it',r);
    r=await pg.J("saveGame(true);JSON.stringify(readSave().S.v3.keep.lamp)");ok(/"lit":1/.test(r),'it is in the save',r);}
  ok(!errs.length,'no page error',errs);await b.close();console.log(bad?bad+' FAILED':'all passed');process.exit(bad?1:0);})();
