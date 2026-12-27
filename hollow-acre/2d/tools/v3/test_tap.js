/* A slow finger is still a tap (src/tapact.js): down and up on one spot uses what's there, for up to 900 ms, or longer when the phone drew few pictures meanwhile.
   node test_tap.js <url> [phone|mouse]   an upright phone, then a mouse; the farmhouse door is what's tapped: it lets you out */
const {chromium}=require('playwright');const url=process.argv[2],only=process.argv[3]||'';let bad=0;const ok=(c,t,g)=>{if(!c)bad++;console.log((c?'  ok   ':'  FAIL ')+t+(c?'':'   got '+JSON.stringify(g)));};
(async()=>{const br=await chromium.launch(),errs=[];
  for(const [name,q,mob] of [['v3, a phone','?v3=1',1],['the old game, a phone','',1],['v3, a mouse','?v3=1',0]]){if(!name.includes(only))continue;console.log(name);
    const cx=await br.newContext(mob?{viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true}:{viewport:{width:1280,height:720}});await cx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
    const pg=await cx.newPage();pg.on('pageerror',e=>errs.push(String(e.stack||e.message).slice(0,300)));const J=c=>pg.evaluate(c=>__game.ev(c),c),cdp=await cx.newCDPSession(pg);
    await pg.goto(url+q,{timeout:120000,waitUntil:'commit'});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:120000});
    // stand in the farmhouse with nothing else going on (the old game's own question, how the town speaks of you, counts as asked: it once lay under the finger), and count what the game takes for a tap
    await J("(()=>{window.CG_NO_TUT=true;if(typeof GDA!=='undefined')GDA.shown=true;$('title').hidden=true;S.mode='play';S.paused=false;S.room=null;window.__t=0;window.__up=0;for(const e of ['pointerup','pointercancel'])addEventListener(e,()=>{__up++;},true);tapGo=function(){__t++;};return 1;})()");
    const at=await J("(()=>{const r=view.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height*.62];})()");
    await pg.evaluate(([x,y])=>{for(let i=0;i<9;i++){const e=document.elementFromPoint(x,y);if(!e||e.id==='c'||e===__game.ev('view'))break;let t=e;while(t.parentElement&&t.parentElement!==document.body&&t.parentElement.id!=='app')t=t.parentElement;t.style.display='none';}},at);
    const press=async(ms,dx,pics)=>{await J("(()=>{__t=0;S.mode='play';S.paused=false;tapTarget=()=>({kind:'item',it:{x:P.x,z:P.z,label:'Test',act(){}},x:P.x,z:P.z,r:1});return 1;})()");const [x,y]=at,up=await J('__up'),ts=Date.now()/1000;
      // the finger's (or the mouse's) own times: what the page is given, whenever it gets round to it. By the clock here a busy machine makes every click a long one
      if(mob){const f0=await J('TAP.fr');await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x,y}],timestamp:ts});await pg.waitForTimeout(ms);
        // a hold is a hold once the game has also drawn two dozen pictures (a slow phone's long tap isn't one): a busy machine needs more than 1.8 s for them, so the finger stays until they are there
        if(pics)for(let i=0;i<100&&await J('TAP.fr')-f0<pics;i++){await pg.waitForTimeout(100);ms=Date.now()-ts*1000;}if(dx)await cdp.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x:x+dx,y}]});await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[],timestamp:ts+ms/1000});}
      else{const M=(type,x,t,o)=>cdp.send('Input.dispatchMouseEvent',Object.assign({type,x,y,button:'left',clickCount:1,timestamp:t},o));await pg.mouse.move(x,y);await M('mousePressed',x,ts);await pg.waitForTimeout(ms);if(dx)await M('mouseMoved',x+dx,ts+ms/2000);await M('mouseReleased',x+(dx||0),ts+ms/1000);}
      // (counted once the page has been given the end of the touch: a busy machine takes longer over that than a set pause)
      for(let i=0;i<100&&await J('__up')===up;i++)await pg.waitForTimeout(100);await pg.waitForTimeout(150);return J('__t');};
    const why=()=>J("JSON.stringify([S.mode,S.paused,P.anim,PLACE.on,typeof MG!=='undefined'&&MG.on,fish.state,(e=>e&&(e.id||e.className||e.tagName))(document.elementFromPoint("+at+")),view.id,typeof tapGo])");
    const r={};for(const [k,ms,dx,pics] of [['quick',60],['half',600],['slow',800],['long',1800,0,30],['drag',200,40]])r[k]=await press(ms,dx,pics);
    ok(r.quick===1,'a quick tap is one tap',[r,await why()]);ok(r.drag===0,'a drag is none',r);ok(r.long===0,'nor is a hold of nearly two seconds',r);
    if(q&&mob){ok(r.half===1&&r.slow===1,'a finger resting 0.6 and 0.8 s is a tap',r);
      // a phone that draws two pictures a second: held 1.4 s, but only a few pictures long
      await J("(()=>{const _u=update;update=function(){const t=performance.now();while(performance.now()-t<450);return _u.apply(this,arguments);};return 1;})()");const n=await press(1400);ok(n===1,'on a phone that draws two pictures a second, 1.4 s is one too',n);}
    else ok(r.half===0&&r.slow===0,'as before: longer than 0.42 s is none',r);
    await cx.close();}
  ok(!errs.length,'no page error',errs.slice(0,3));console.log(bad?bad+' FAILED':'all passed');await br.close();process.exit(bad?1:0);})();
