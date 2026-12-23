/* A robot plays the new story's first evening (docs/STORY_V2.md §3.1) with real keys and clicks, or taps on a phone, from New game to the
   first morning, and on to chapter two with --day2. It goes only where the goal line and its marker say, so it also proves the player always
   knows where to go. --reload closes the page and presses Continue in the middle of every beat.
   node test_story.js <url> [--mobile] [--portrait] [--reload] [--day2] [--skipopen] [--shots <dir>] [--ff 5]
   The game's own clock is run faster (--ff). Where the valley has no ground yet it moves the player and says so ("moved"). */
const {chromium}=require('playwright');const A=process.argv,has=k=>A.includes(k),val=(k,d)=>has(k)?A[A.indexOf(k)+1]:d;
const url=A[2],MOB=has('--mobile'),POR=has('--portrait'),RE=has('--reload'),FF=+val('--ff','5'),SH=val('--shots',''),END=has('--day2')?'promises':has('--skipopen')?'prints':'car';
(async()=>{const br=await chromium.launch(),vp=MOB?(POR?{width:390,height:844}:{width:844,height:390}):{width:1280,height:720};
  const ctx=await br.newContext(MOB?{viewport:vp,deviceScaleFactor:2,isMobile:true,hasTouch:true}:{viewport:vp});await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage(),errs=[],beats=[],goals=new Set(),toasts=new Set(),moved=[],said=[];let last='',reloads=0,bad=[];
  pg.on('pageerror',e=>errs.push(String(e.stack||e.message).slice(0,260)));pg.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|net::ERR|favicon|WebSocket/.test(m.text()))errs.push('console: '+m.text().slice(0,240));});
  const ev=c=>pg.evaluate(c=>__game.ev(c),c);const shot=async n=>{if(SH)await pg.screenshot({path:SH+'/'+(MOB?(POR?'p_':'m_'):'d_')+n+'.png'});};
  const boot=async()=>{await pg.goto(url,{timeout:120000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:120000});
    await ev(`(()=>{setInterval(()=>{if(S.mode==='play'&&!S.paused)for(let i=0;i<${FF}-1;i++)update(1/60);},16);new MutationObserver(()=>{if($('toast').classList.contains('show'))(window.__to=window.__to||[]).push($('toast').textContent);}).observe($('toast'),{childList:true,characterData:true,subtree:true,attributes:true});return 1;})()`);};
  const press=async s=>MOB?pg.tap(s):pg.click(s);
  const st=()=>ev(`(()=>{const g=__st3.goal()||[],t=g[2];const n=t?[t.x,t.z]:null;return {b:__st3.b(),mode:S.mode,paused:!!S.paused,busy:!!ST3.busy,cut:typeof CUT3!=='undefined'&&CUT3.cur?{id:CUT3.cur.id,say:!!CUT3.cur.say||!!CUT3.cur.ask,line:CUT3.cur.say&&(CUT3.cur.say.w||CUT3.cur.say.who||'')+': '+(CUT3.cur.say.t||CUT3.cur.say.text||'')}:null,on:TK3.on,pick:!!TK3.pick,line:TK3.on&&TK3.q[TK3.i]?(TK3.q[TK3.i].w||'')+': '+(TK3.q[TK3.i].t||'?'):'',note:!$('note').hidden,room:S.room,goal:g.slice(0,2).join(': '),t:n,p:[P.x,P.z],h:S.hour,day:S.day,ctx:(computeContext()||{}).label||'',anim:!!P.anim,to:(window.__to||[]).splice(0)};})()`);
  const scr=(x,z,up)=>ev(`(()=>{const r=view.getBoundingClientRect();return [r.left+sx(${x})*r.width/VW,r.top+(sz(${z})-${up||0})*r.height/VH];})()`);
  const tapAt=async(x,z,up,right)=>{const [X,Y]=await scr(x,z,up);if(X<4||Y<4||X>vp.width-4||Y>vp.height-4)return false;if(MOB)await pg.touchscreen.tap(X,Y);else await pg.mouse.click(X,Y,right?{button:'right'}:{});return true;};
  const KEY={L:'KeyA',R:'KeyD',U:'KeyW',D:'KeyS'};
  const walk=async(t,ms)=>{if(MOB){await ev(`(()=>{const a=Math.atan2(${t[1]}-P.z,${t[0]}-P.x);joy.x=Math.cos(a);joy.y=Math.sin(a);return 1;})()`);await pg.waitForTimeout(ms);await ev('joy.x=joy.y=0');return;}
    const s=await ev('[P.x,P.z]'),dx=t[0]-s[0],dz=t[1]-s[1],ks=['ShiftLeft'];if(Math.abs(dx)>.35)ks.push(dx>0?KEY.R:KEY.L);if(Math.abs(dz)>.35)ks.push(dz>0?KEY.D:KEY.U);for(const k of ks)await pg.keyboard.down(k);await pg.waitForTimeout(ms);for(const k of ks)await pg.keyboard.up(k);};
  const way=async s=>s.room||Math.hypot(s.t[0]-s.p[0],s.t[1]-s.p[1])<2.5?s.t:ev(`(()=>{const r=routeTo(P.x,P.z,${s.t[0]},${s.t[1]})||[];for(const q of r)if(Math.hypot(q[0]-P.x,q[1]-P.z)>.7)return [q[0],q[1]];return [${s.t[0]},${s.t[1]}];})()`);
  const pick=async k=>{const i=await ev(`slotOf('${k}')`);if(i<0)return false;if(await ev(`S.slotSel===${i}`))return true;if(MOB){const b=await pg.$$('#hotbar .slot');if(b[i])await b[i].tap();}else await pg.keyboard.press(i<9?'Digit'+(i+1):i===9?'Digit0':'Minus');await pg.waitForTimeout(60);return true;};
  const T0=Date.now();await boot();await press('#begin');await pg.waitForTimeout(500);
  for(let i=0;i<60&&await ev(`$('creator').hidden`);i++){await pg.keyboard.down('Escape');await pg.waitForTimeout(700);await pg.keyboard.up('Escape');}
  if(has('--skipopen')){await pg.evaluate(()=>document.getElementById('st3Skip').scrollIntoView());await press('#st3Skip');}await shot('0maker');await press('#cGo');await pg.waitForTimeout(500);
  if(has('--from'))await ev(`(()=>{const s=st3S();if(TK3.on)tk3End();Object.assign(s.f,{map:1,note:1,stove:1,lamp:1,book:1,wake:1});S.readLetter=true;S.seeds.turnip=9;s.tools={hoe:1,can:1,pick:1,axe:1};const d=ST3_P.door();P.x=d.x;P.z=d.z+1.4;if('${val('--from','')}'==='house')s.f={map:1};const b0=ST3_BY['${val('--from','')}'];if(b0.h)S.hour=b0.h[0]-.6;if(b0.i>=ST3_BY.prints.i)S.day=2;st3Go(b0.id);return 1;})()`);
  const cuts=new Set();let pz=0,lastG='',lp=[0,0],stuck=0,best=1e9,ticks=0,beatT=Date.now(),reld=new Set(),s;
  while(Date.now()-T0<(+val('--limit','240'))*1000&&!bad.some(b=>/stuck|no way/.test(b))){s=await st();ticks++;for(const t of s.to)toasts.add(t);if(s.line&&said[said.length-1]!==s.line)said.push(s.line);
    if(s.b!==last){beats.push(s.b+'@'+((Date.now()-T0)/1000).toFixed(0)+'s/'+s.h.toFixed(1)+'h');last=s.b;beatT=Date.now();best=1e9;stuck=0;}
    if(s.goal.length>2)goals.add(s.goal);
    if(s.b===END&&s.mode==='play'&&!s.busy){await pg.waitForTimeout(400);await shot('end_'+s.b);break;}
    if(RE&&s.b&&!reld.has(s.b)&&s.mode==='play'&&!s.on&&!s.busy&&!s.note&&Date.now()-beatT>500){reld.add(s.b);reloads++;const k=await ev('JSON.stringify([S.v3.story.beat,S.v3.story.step,S.v3.story.f,S.v3.story.tools,S.day,S.coins,S.seeds.turnip])');
      await boot();await press('#cont');await pg.waitForTimeout(500);const k2=await ev('JSON.stringify([S.v3.story.beat,S.v3.story.step,S.v3.story.f,S.v3.story.tools,S.day,S.coins,S.seeds.turnip])');if(k!==k2)bad.push('reload '+k+' -> '+k2);best=1e9;stuck=0;beatT=Date.now();continue;}
    if(s.cut){if(!cuts.has(s.cut.id)){cuts.add(s.cut.id);if(!has('--slowcut'))await ev('CUT3.speed='+Math.min(4,FF));}if(s.cut.say&&!cuts.has(s.cut.id+'!')){cuts.add(s.cut.id+'!');await pg.waitForTimeout(500);await shot('cut_'+s.cut.id);}if(MOB)await pg.touchscreen.tap(vp.width/2,vp.height*.3);else await pg.keyboard.press('Space');await pg.waitForTimeout(110);beatT=Date.now();continue;}
    if(s.on){if(s.pick){if(ticks%7===0)await shot('pick_'+s.b);if(MOB)await pg.tap('#tk3 .ch button');else await pg.keyboard.press('Digit1');}else if(MOB)await pg.tap('#tk3 .go');else await pg.keyboard.press('Space');await pg.waitForTimeout(45);continue;}
    if(s.note){await shot('note_'+s.b);await press('#noteClose');await pg.waitForTimeout(120);continue;}
    if(s.mode!=='play'||s.busy||s.paused||s.anim){if(s.paused&&s.mode==='play'&&!s.busy){if(++pz>25){pz=0;said.push('(a panel was in the way: closed)');await pg.keyboard.press('Escape');}}else pz=0;await pg.waitForTimeout(70);continue;}pz=0;
    if(SH&&!s['sh_'+s.b]&&Date.now()-beatT>250&&!said['s'+s.b]){said['s'+s.b]=1;await shot('b_'+s.b);}
    if(!s.t){await pg.waitForTimeout(200);continue;}
    const d=Math.hypot(s.t[0]-s.p[0],s.t[1]-s.p[1]);
    if(s.b==='grow'){const w=/hoe/.test(s.goal)?'hoe':/seed/.test(s.goal)&&!/seedling/.test(s.goal)?'seed':/can,|can,|watering can/.test(s.goal)?'can':'';if(w){await pick(w);if(d>5){await walk(await way(s),160);continue;}await tapAt(s.t[0],s.t[1]);await pg.waitForTimeout(230);if(s.goal!==lastG){lastG=s.goal;stuck=0;}if(++stuck>30){bad.push('grow stuck: '+s.goal+' at '+s.p.map(v=>v.toFixed(1))+' target '+s.t+' ctx '+s.ctx+' held '+await ev('heldKind()+" water "+S.water+" energy "+S.energy'));await shot('stuck');break;}continue;}}
    if(s.b==='split'&&/axe/.test(s.goal)&&d<1.5){await pick('axe');if(MOB)await tapAt(s.t[0],s.t[1],6);else{await walk(s.t,30);await pg.keyboard.press('Space');}await pg.waitForTimeout(200);if(++stuck>60){bad.push('split stuck '+s.ctx);break;}continue;}
    if(d>1&&!(stuck>4&&s.ctx&&d<2.2)){if(d<best-.25||Math.hypot(s.p[0]-lp[0],s.p[1]-lp[1])>1.2){best=Math.min(best,d);lp=s.p;stuck=0;}else if(++stuck>(s.room?9:16)){moved.push(s.b+' '+s.p.map(v=>v.toFixed(0))+'>'+s.t.map(v=>v.toFixed(0)));const k=Math.min(1,1.1/d);await ev(`(()=>{const q={x:${s.t[0]}+(${s.p[0]-s.t[0]})*${k},z:${s.t[1]}+(${s.p[1]-s.t[1]})*${k}};if(S.room)collide(q,.3);P.x=q.x;P.z=q.z;return 1;})()`);best=1e9;stuck=0;}
      const w=await way(s),wd=Math.hypot(w[0]-s.p[0],w[1]-s.p[1]);await walk(w,wd>4?220:wd>1.5?110:60);continue;}
    // there: use it (out of a room is a walk through its door)
    if(s.room&&!s.ctx){await walk([s.t[0],s.t[1]+2],160);if(++stuck>50){bad.push('no way out at '+s.b);break;}continue;}
    if(MOB){if(!await tapAt(s.t[0],s.t[1],s.ctx==='Talk'?16:4))await walk(s.t,60);}else{await walk(s.t,25);await pg.keyboard.press('KeyX');}
    await pg.waitForTimeout(130);if(++stuck>50){bad.push('stuck at '+s.b+' ctx='+s.ctx+' goal='+s.goal);await shot('stuck_'+s.b);break;}}
  s=await st();if(s.b!==END)bad.push('ended at '+s.b+' not '+END);
  for(const g of goals){const n=g.replace(/^[^:]*: /,'').split(/\s+/).length;if(n>20)bad.push('goal of '+n+' words: '+g);}
  const old=[...toasts].filter(t=>/Tithe|scarecrow|bell tolls|Ward|cabin\.|collapsed|peddler|Every curtain/i.test(t));if(old.length)bad.push('old story spoke: '+old.join(' | '));
  if(has('--v')){console.log('SAID\n'+said.join('\n'));console.log('GOALS\n'+[...goals].join('\n'));console.log('TOASTS\n'+[...toasts].join('\n'));}
  console.log(bad.length||errs.length?'FAIL':'PASS',MOB?(POR?'portrait':'phone'):'desktop',((Date.now()-T0)/1000).toFixed(0)+'s','beats',beats.join(' '),'\nscenes',[...cuts].filter(c=>!/!$/.test(c)).join(' ')||'none','reloads',reloads,'moved',moved.length?moved.join('; '):'none','\nbad',JSON.stringify(bad),'\nerrs',JSON.stringify([...new Set(errs)].slice(0,6)));
  await br.close();process.exit(bad.length||errs.length?1:0);})();
