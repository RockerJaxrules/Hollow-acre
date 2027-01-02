/* The rebuild's crafting, storage and night-ready house, driven through the real game: clicks, taps and keys.
   Usage: node tools/v3/test_craft.js <base url of the build> [part] [shots dir]     parts: store, storeph (a phone), bench, benchph, night, nightph, deco, decoph, mend, mendph, off; default all
   Needs playwright (NODE_PATH) and the build served over http. Prints one line per check, and every page error. */
const {chromium}=require('playwright');
const BASE=process.argv[2]||'http://127.0.0.1:8925/bld/test2d_rel367.html',ONLY=process.argv[3]||'',SHOTS=process.argv[4]||'';
let bad=0,n=0;const ok=(what,v,got)=>{n++;if(!v)bad++;console.log((v?'ok   ':'FAIL ')+what+(v?'':'  got '+JSON.stringify(got)));};
// a check in the game: true within a few seconds (a tap lands a moment after it's sent), else what it was
const chk=async(G,what,expr,got)=>{let v=false;for(let i=0;i<30&&!v;i++){try{v=await G.ev(expr);}catch(e){v=false;}if(!v)await sleep(150);}ok(what,v,v?0:await G.ev(got||expr).catch(e=>String(e)));};
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
async function open(b,o={}){const W=o.w||1280,H=o.h||720;
  const ctx=await b.newContext(o.mob?{viewport:{width:W,height:H},deviceScaleFactor:2,isMobile:true,hasTouch:true}:{viewport:{width:W,height:H},deviceScaleFactor:1});
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());const pg=await ctx.newPage(),errs=[];
  pg.on('pageerror',e=>errs.push(String(e.stack||e.message).slice(0,300)));
  pg.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|net::ERR|favicon|fonts\.g|WebSocket/.test(m.text()))errs.push('console: '+m.text().slice(0,300));});
  const G={ctx,pg,errs,ev:c=>pg.evaluate(c=>__game.ev(c),c),shot:n=>SHOTS?pg.screenshot({path:SHOTS+'/'+n+'.png'}):0,
    load:async()=>{await pg.goto(BASE+(o.q===undefined?'?v3=1&sh=1':o.q),{timeout:120000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:120000});},
    // past the story's openings (fresh: past chapter 1, whose beats hold the clock), standing in the yard on a clear morning
    calm:async(x=0,z=-5.5)=>{for(let r=0;r<3;r++){for(let k=0;k<14;k++){if(await G.ev("S.mode==='play'&&!STG"))break;await G.ev('STG&&stgEnd()');await pg.evaluate(()=>{try{__game.skip();}catch(e){}});await sleep(450);}
      await G.ev(`(()=>{S.readLetter=true;S.foundCabin=true;P.x=${x};P.z=${z};P.dir='S';P.fx=0;P.fz=1;P.anim=null;for(const e of document.querySelectorAll('.sheet:not([hidden])'))e.hidden=true;S.paused=false;
        for(const i of ['stgTap','stgBars','stgCap'])$(i)&&$(i).classList.remove('on');if(!STG&&cine&&cine.stage)cine=null;})()`);await sleep(600);}},
    fresh:async()=>{await G.load();await pg.click('#begin');await sleep(700);await pg.click('#cGo');await sleep(900);await G.calm();await G.ev("typeof st3Go==='function'&&st3Has()&&st3Go('promises')");await G.calm();},
    // (on a busy machine the emulated finger can stay down so long that the browser makes no click of it: only then, tap again)
    press:async s=>{const L=pg.locator(s).first();if(!o.mob)return L.click({timeout:5000});for(let i=0;i<3;i++){const c=await pg.evaluate(()=>{if(window.__ck===undefined){window.__ck=0;addEventListener('click',()=>{__ck++;},true);}return __ck;});
      await L.tap({timeout:5000});for(let k=0;k<8;k++){if(await pg.evaluate(()=>__ck)>c)return;await sleep(100);}}},
    // stand at a thing and use it the way a player does: a tap or a click on it in the world
    use:async(x,z,up=10)=>{await G.ev(`(()=>{P.x=${x};P.z=${z}+.75;P.dir='N';P.fx=0;P.fz=-1;S.slotSel=0;TAP.auto=null;})()`);await sleep(500);
      const [X,Y]=await G.ev(`(()=>{const r=view.getBoundingClientRect();return [r.left+sx(${x})*r.width/VW,r.top+(sz(${z})-${up})*r.height/VH];})()`);if(o.mob)await pg.touchscreen.tap(X,Y);else await pg.mouse.click(X,Y);await sleep(600);},
    // hold a thing and set it down at x,z
    set:async(key,x,z)=>{await G.ev(`holdItem('${key}')`);for(let i=0;i<20&&!await G.ev('PLACE.on');i++)await sleep(150);await G.ev(`(()=>{PLACE.x=${x};PLACE.z=${z};PLACE.manual=true;})()`);await sleep(200);
      if(o.mob)await pg.locator('#placeOk').tap();else await pg.keyboard.press('Enter');await sleep(400);if(await G.ev('PLACE.on')){await G.ev('placeCancel()');await sleep(200);}}};
  return G;}
const PART={};
const store=mob=>async b=>{{const T=mob?'phone: ':'desktop: ';const G=await open(b,mob?{mob:true,w:390,h:844}:{});await G.fresh();
  await G.ev(`(()=>{addInv('wood',42);addInv('stone',12);addInv('coal',4);S.basket.push({kind:'turnip',value:6},{kind:'turnip',value:12});iqAdd('stone',3,2);sto3Give('N:chest',1);syncSlots();})()`);
  await G.set('N:chest',1,-5.5);await chk(G,T+'a chest is set down',('sto3Things().length===1&&!S.paused'),'JSON.stringify(sto3S())');
  await G.use(1,-5.5);await chk(G,T+'touching it opens it',("!$('sto3').hidden"));
  const cell=n=>`#sto3Bag .s[aria-label^="${n}"]`;for(const k of ['Wood','Stone','Turnip ×'])await G.press(cell(k));
  await chk(G,T+'three stacks go in',("sto3Count('wood')===42&&sto3Count('stone')===12&&sto3Count('turnip')===2&&inv('wood')===0&&!S.basket.length"),'JSON.stringify([S.inv,S.basket.length,sto3Things()[0].s])');
  await G.shot('store_'+(mob?'phone':'desk'));
  await G.ev("(addInv('wood',7),sto3Paint())");await G.press('#sto3Put');await chk(G,T+'Put away tops up what it has, and leaves the rest',("sto3Count('wood')===49&&inv('coal')===4&&!sto3Count('coal')"));
  await G.press('#sto3Step');await G.press('#sto3Box .s[aria-label^="Wood"]');await chk(G,T+'half a stack comes out',("inv('wood')===25&&sto3Count('wood')===24"),"[inv('wood'),sto3Count('wood')]");
  await chk(G,T+'the benches can take from it',("sto3Take('wood',4)===4&&sto3Count('wood')===20&&sto3Take('gem',1)===0"));
  await G.press('#sto3All');await chk(G,T+'Take all, with grades and values kept',("inv('stone')===12&&S.iq.stone[3]===2&&S.basket.map(b=>b.value).sort().join()==='12,6'&&!sto3Used(STO3.open)"));
  await G.ev("(()=>{sto3PutLoad(STO3.open,{key:'I:gem',n:2});STO3.keep=S.bagSize;S.bagSize=S.slots.filter(Boolean).length;S.slots=S.slots.filter(Boolean).concat(new Array(36).fill(null)).slice(0,36);sto3Paint();})()");await G.press('#sto3Box .s[aria-label^="Hollow"]');
  await chk(G,T+'a full bag: it stays in the chest and says so',("sto3Count('gem')===2&&!inv('gem')&&/bag is full/.test($('sto3Say').textContent)"),"$('sto3Say').textContent");await G.ev('S.bagSize=STO3.keep');
  await G.press('#sto3Col [data-c=sage]');await G.pg.fill('#sto3Name','Seeds & bits');await G.press('#sto3>.sk3x');await chk(G,T+'it closes',("$('sto3').hidden&&!S.paused"));
  if(!mob){await G.use(1,-5.5);await G.pg.keyboard.press('ArrowDown');await G.pg.keyboard.press('ArrowDown');const f=await G.ev("document.activeElement&&$('sto3').contains(document.activeElement)");await G.pg.keyboard.press('Escape');ok(T+'the arrow keys move in it, Esc closes it',f&&await G.ev("$('sto3').hidden"));}
  await G.ev('saveGame(true)');await G.load();await G.pg.click('#cont');await sleep(1200);
  await chk(G,T+'saved and back: the chest, its name, colour and stacks',("sto3Things().length===1&&sto3Name(sto3Things()[0])==='Seeds & bits'&&sto3Things()[0].col==='sage'&&sto3Count('gem')===2&&STO3.made.size===1"),'JSON.stringify(sto3S())');
  ok(T+'no page error',!G.errs.length,G.errs);await G.ctx.close();}};
PART.store=store(false);PART.storeph=store(true);
// the bench: by hand, set going and walked away from, collected, from a chest, run out, a full bag, saved mid-queue
const bench=mob=>async b=>{const T=mob?'phone: ':'desktop: ';const G=await open(b,mob?{mob:true,w:390,h:844}:{});await G.fresh();
  const card=async k=>{if(mob&&await G.ev("BN3.el.classList.contains('pick')"))await G.press('#bn3Back');await G.press(`#bn3Grid [data-k="${k}"]`);},W=await G.ev('[BENCH_POS.work.x,BENCH_POS.work.z]');
  const at=()=>G.use(W[0],W[1],24),hand=async k=>{await card(k);await G.press('#bn3Hand');await sleep(500);await G.press('#mg4Skip');for(let i=0;i<40&&await G.ev('BN3.busy');i++)await sleep(150);};
  await G.ev("(()=>{S.day=2;S.hour=8;addInv('wood',12);syncSlots();})()");await at();await chk(G,T+'touching Grandpa’s workbench opens it, a leg short',"!$('bn3').hidden&&/leg short/.test($('bn3Sub').textContent)&&$('craft').hidden");
  await hand('b_work:plank');await chk(G,T+'planks by hand: the making game, then two from a log',"inv('plank')>=2&&inv('wood')<=11&&$('bn3Pop').classList.contains('on')","JSON.stringify([S.inv.plank,S.inv.wood,BN3.busy])");await G.shot('bench_pop_'+(mob?'phone':'desk'));await sleep(2000);
  await chk(G,T+'a chest waits for the bench’s leg',"BN3.rows.find(x=>x.key==='b_work:chest').s.st==='lock'");
  await hand('b_work:leg');await chk(G,T+'the leg goes in: his jack and the old leg are yours',"bn3Stands()&&inv('jack')===1&&inv('old_leg')===1&&!BN3.rows.some(x=>x.r.k==='leg')");
  await G.ev("(addInv('plank',16-inv('plank')),addInv('fiber',6),bn3Paint())");
  await card('b_work:plank');await G.press('#bn3More');await G.press('#bn3More');await G.press('#bn3Go');await card('b_work:chest');await G.shot('bench_'+(mob?'phone':'desk'));await G.press('#bn3Go');await card('craft:rope');await G.press('#bn3Go');
  await chk(G,T+'three jobs set going, one after another, and paid for',"bn3Q('work').length===3&&inv('plank')===10&&inv('fiber')===0&&Math.abs(bn3Q('work')[1].s-bn3Q('work')[0].s-.75)<.001","JSON.stringify([bn3Q('work').map(e=>[e.k,e.n,e.s]),S.inv.plank,S.inv.fiber])");
  await chk(G,T+'a fourth has to wait',"$('bn3Go')?$('bn3Go').disabled:true");await G.shot('bench_queue_'+(mob?'phone':'desk'));await G.press('#bn3>.sk3x');
  await G.ev('(P.x=0,P.z=2,saveGame(true))');await G.load();await G.pg.click('#cont');await sleep(1200);await G.calm(0,2);
  await chk(G,T+'saved and back mid-queue: still three, still running',"bn3Q('work').length===3&&!bn3Any('work')&&S.benches.work&&OBJ.filter(o=>o.spr==='in_bench'&&!o.room&&!o.hide).length===1","JSON.stringify(bn3S().q)");
  await G.ev("(S.hour+=1)");await G.ev(`(P.x=${W[0]},P.z=${W[1]}+3)`);await sleep(900);await G.shot('bench_world_'+(mob?'phone':'desk'));await at();
  await chk(G,T+'the planks are done: touching the bench takes them, the chest goes on',"$('bn3').hidden&&inv('plank')===16&&bn3Q('work').length===2","JSON.stringify([S.inv.plank,bn3Q('work').length,$('bn3').hidden])");
  await G.ev("(S.hour+=3,STO3.b=S.bagSize,syncSlots(),S.bagSize=S.slots.filter(Boolean).length,S.slots=S.slots.filter(Boolean).concat(new Array(36).fill(null)).slice(0,36))");await at();
  await chk(G,T+'a full bag: it waits on the bench',"bn3Shelf('work').length===2&&!inv('rope')&&!bn3Q('work').length","JSON.stringify([bn3S(),S.bagSize])");await G.ev('S.bagSize=STO3.b');await at();
  await chk(G,T+'with room again, it comes off',"inv('rope')===1&&sto3S().bag.chest===1&&!bn3Any('work')","JSON.stringify([bn3S().shelf,sto3S().bag])");
  await G.ev("(()=>{takeInv('wood',inv('wood'));takeInv('plank',inv('plank'));const T={id:sto3S().n++,k:'chest',x:3,z:-5.5,room:null,s:[{key:'I:wood',n:5}]};sto3S().bag={};sto3S().things.push(T);sto3Build(T);})()");await at();await card('b_work:plank');
  await chk(G,T+'it says where the wood is',"/5 in Chest/.test($('bn3Side').textContent)","$('bn3Side').textContent");await G.press('#bn3Max');await G.press('#bn3Go');await chk(G,T+'and takes it from the chest',"!sto3Count('wood')&&bn3Q('work')[0].n===5");
  await card('b_work:plank');await chk(G,T+'out of wood: no button, and what’s missing',"!$('bn3Hand')&&/Needs 1 wood/i.test($('bn3Side').textContent)&&/woodpile/.test($('bn3Side').textContent)","$('bn3Side').textContent");
  if(mob)await G.press('#bn3Back');await G.press('#bn3Q [data-q]');await G.press('#bn3Q [data-q]');await chk(G,T+'two taps stop a job, and the wood comes back',"!bn3Q('work').length&&inv('wood')===5","JSON.stringify([bn3Q('work').length,S.inv.wood])");
  await G.press('#bn3Can');await G.pg.fill('#bn3Find','pla');await chk(G,T+'search and Can make',"$('bn3Grid').querySelectorAll('.c3').length===1");await G.press('#bn3>.sk3x');
  ok(T+'no page error',!G.errs.length,G.errs);await G.ctx.close();};
PART.bench=bench(false);PART.benchph=bench(true);
// the night things: set down, hung, filled, shut; what each does to the night; the morning after; saved and back
const night=mob=>async b=>{const T=mob?'phone: ':'desktop: ';const G=await open(b,mob?{mob:true,w:390,h:844}:{});await G.fresh();const act=async()=>{const [X,Y]=await G.ev(`(()=>{const r=view.getBoundingClientRect();return [r.left+sx(P.x+P.fx*.4)*r.width/VW,r.top+(sz(P.z+P.fz*.4)-8)*r.height/VH];})()`);return mob?G.pg.touchscreen.tap(X,Y):G.pg.mouse.click(X,Y);};
  // tap the lamp window, or the mirror, from the middle of the room, and wait for it to be done
  const tapAt=async(x,z,done)=>{for(let r=0;r<3;r++){const [X,Y]=await G.ev(`(()=>{const R=ROOMS.cabin;P.x=R.ox+2.35;P.z=R.oz+1.9;P.dir='S';P.fx=0;P.fz=1;S.slotSel=0;TAP.auto=null;toastT=0;const r=view.getBoundingClientRect();return [r.left+sx(R.ox+${x})*r.width/VW,r.top+sz(R.oz+${z})*r.height/VH];})()`);await sleep(350);
      if(mob)await G.pg.touchscreen.tap(X,Y);else await G.pg.mouse.click(X,Y);for(let i=0;i<14;i++){if(await G.ev(done))return 1;await sleep(150);}}return await G.ev("[S.mode,computeContext().label,JSON.stringify(nt3S())]");};
  await G.ev("(()=>{S.day=5;S.hour=17.2;S.mode='play';addInv('lamp_oil',6);addInv('candle',1);addInv('plank',30);addInv('nails',30);addInv('cloth',6);addInv('fiber',9);addInv('copper_bar',9);addInv('iron_bar',9);for(const [k,n] of [['post',1],['rattle',1],['chimes',1],['oillamp',1],['walllamp',1],['candles3',1],['shutters',2],['curtains',1],['mcloth',1],['dbell',1]])sto3Give('N:'+k,n);syncSlots();nt3S().t=nt3Now();bn3S().leg=1;})()");
  await chk(G,T+'every night thing has a recipe at its bench',"['b_farm3:rattle','b_forge:oillamp','b_forge:walllamp','b_forge:post','b_forge:dbell','b_forge:chimes','b_lamp:candles3','b_carp:shutters','b_sew:curtains','b_sew:mcloth','b_fire:stoke'].every(k=>{const [v,r]=k.split(':');return (vendors[v].rows()||[]).some(x=>x.k===r);})","JSON.stringify(['b_forge','b_carp','b_sew','b_lamp'].map(v=>vendors[v].rows().map(r=>r.k)))");
  await G.set('N:post',2,-5.5);await G.set('N:rattle',4,-5.5);await G.set('N:chimes',-2,-5.5);
  await chk(G,T+'post, rattle and chimes stand in the yard, and the crows have somewhere to be',"sto3Things().length===3&&S.charm===1&&!nt3Lit(2,-4)","JSON.stringify([sto3Things(),S.charm])");
  await G.use(2,-5.5,20);await chk(G,T+'the post takes a jar of oil and lights: a ring it won’t cross',"sto3Things()[0].lit===1&&sto3Things()[0].oil>80&&inv('lamp_oil')===5&&nt3Lit(2,-4)&&!nt3Lit(2,4)&&(typeof kp3Lit!=='function'||(KP3.wl=null,kp3Lit(2,-4,0)))","JSON.stringify([sto3Things()[0],S.inv.lamp_oil])");
  await G.ev('(S.hour=21.6)');await sleep(700);await G.shot('night_yard_'+(mob?'phone':'desk'));
  const D=await G.ev('[doorPos.x,doorPos.z]');await G.ev(`(P.x=${D[0]},P.z=${D[1]}+1,S.slotSel=0)`);for(let i=0;i<12&&await G.ev('computeContext().label')!=='Hang the bell';i++)await sleep(150);await act();await chk(G,T+'the bell goes up by the front door',"nt3S().bell===1&&!sto3S().bag.dbell","[computeContext().label,JSON.stringify(sto3S().bag)]");
  await G.ev(`(()=>{NT3.ring={};const w={x:${D[0]}+1,z:${D[1]}+1};NT3.keep=KP3.w;KP3.w=w;P.x=9;P.z=6;nt3Hear();KP3.w=NT3.keep;})()`);await chk(G,T+'when it comes near the door, the bell rings',"NT3.ring.bell>0&&/bell/i.test($('toast').textContent)","$('toast').textContent");
  await G.ev("(()=>{NT3.ring={};const w={x:-2,z:-4};NT3.keep=KP3.w;KP3.w=w;nt3Hear();KP3.w=NT3.keep;})()");await chk(G,T+'chimes say which way',"/Chimes, to the (west|north)/.test($('toast').textContent)","$('toast').textContent");
  await G.ev("(S.hour=18.2,enterRoom('cabin'))");await sleep(1600);const R=await G.ev('[ROOMS.cabin.ox,ROOMS.cabin.oz]');
  await G.set('N:oillamp',R[0]+2.4,R[1]+3);await G.set('N:walllamp',R[0]+3.3,R[1]);await G.set('N:candles3',R[0]+2.6,R[1]+4.9);await chk(G,T+'three lamps in the house: floor, wall and candles',"sto3Things().filter(T=>T.room==='cabin').length===3","JSON.stringify(sto3Things().map(T=>[T.k,T.room]))");
  for(const [x,z] of [[2.4,3],[2.6,4.9]])await G.use(R[0]+x,R[1]+z);await G.ev("nt3Use(sto3Things().find(T=>T.k==='walllamp'))");await chk(G,T+'lit',"sto3Things().filter(T=>T.lit).length===4","JSON.stringify(sto3Things())");
  await G.ev("(typeof kp3S==='function'&&(kp3S().lamp.lit=1,kp3S().lamp.oil=14))");
  const W=n=>`nt3W('cabin',0).${n}`;const h=[await tapAt(1.4,-1.8,W('s')),await tapAt(1.4,-1.8,"nt3W('cabin',1).s"),await tapAt(1.4,-1.8,W('c'))];ok(T+'tap the window: shutters on both, curtains on one',h.every(v=>v===1),h);
  const c1=await tapAt(2.3,-.9,"!!(nt3S().mir.cabin&&nt3S().mir.cabin.on)");ok(T+'tap the mirror: the cloth goes over it',c1===1,c1);
  const c2=await tapAt(1.4,-1.8,'nt3Shut()&&nt3Drawn()');ok(T+'tap the window again: closed for the night',c2===1&&await G.ev("!nt3Bare('cabin')"),c2);await sleep(500);await G.shot('night_room_'+(mob?'phone':'desk'));
  if(await G.ev("typeof kp3Face==='function'")){await G.ev("(S.hour=23,kp3Face({}))");await chk(G,T+'shutters closed: nothing at the glass, only along the wood',"!KP3.f&&S.mode==='play'&&/shutters/.test($('toast').textContent)","[S.mode,$('toast').textContent]");}
  await chk(G,T+'the Home rating counts lamps, warmth and what’s in it',"nt3Rate('cabin').light===2&&nt3Rate('cabin').n>=4","JSON.stringify(nt3Rate('cabin'))");
  await G.ev('(S.hour=22.5)');await sleep(900);await G.ev("newDay('')");await sleep(5200);await G.calm(0,-2);
  await chk(G,T+'a warm, lit room: you wake rested, and the first work is free',"(()=>{const e=S.energy;spend(4);const v=S.energy===e&&nt3S().rest===8;return v||(nt3S().rest<12&&nt3S().rest>=0&&S.energy===e);})()","JSON.stringify([nt3S(),S.energy])");
  await chk(G,T+'the lamps burned the night down',"(()=>{const l=sto3Things().find(T=>T.k==='oillamp'),p=sto3Things().find(T=>T.k==='post');return l.oil<1&&p.lit&&p.oil<72;})()","JSON.stringify(sto3Things())");
  await G.ev('saveGame(true)');await G.load();await G.pg.click('#cont');await sleep(1200);await chk(G,T+'saved and back: all six stand, the post still lit, the house as you left it',"sto3Things().length===6&&STO3.made.size===6&&lamps.filter(l=>l.n3).length===1&&nt3S().bell===1&&nt3S().win['cabin:0'].s===1&&S.charm===1","JSON.stringify([sto3S(),nt3S(),S.charm])");
  ok(T+'no page error',!G.errs.length,G.errs);await G.ctx.close();};
PART.night=night(false);PART.nightph=night(true);
// Decorate: cards into the room, paper by the wall, trying and buying, undo, night, the outside, all by click or tap
const deco=mob=>async b=>{const T=mob?'phone: ':'desktop: ';const G=await open(b,mob?{mob:true,w:390,h:844}:{});await G.fresh();const nm=n=>n+(mob?'_phone':'_desk');
  const pt=(x,z)=>G.ev(`(()=>{const r=view.getBoundingClientRect(),R=S.room?ROOMS[S.room]:{ox:0,oz:0};return [r.left+sx(R.ox+${x})*r.width/VW,r.top+sz(R.oz+${z})*r.height/VH];})()`);
  const tap=async(x,z)=>{const [X,Y]=await pt(x,z);if(mob)await G.pg.touchscreen.tap(X,Y);else await G.pg.mouse.click(X,Y);await sleep(350);},D=s=>G.press('#dc3 '+s),card=a=>D(`.cards [data-a="${a}"]`),tab=async t=>{await D(`.tabs [data-t="${t}"]`);await sleep(150);};
  await G.ev("(()=>{S.day=6;S.hour=11;S.coins=400;nt3S().t=nt3Now();enterRoom('cabin');})()");await sleep(1500);await chk(G,T+'before Nell has mended it there’s no Decorate button',"getComputedStyle($('btnDecor')).display==='none'");
  await G.ev("(()=>{S.house.tier=1;houseApply();S.furnBag.push('chair');for(const [k,n] of [['oillamp',1],['walllamp',1],['curtains',2],['chest',1],['post',1]])sto3Give('N:'+k,n);syncSlots();S.slotSel=0;})()");
  await chk(G,T+'mended: there is',"getComputedStyle($('btnDecor')).display!=='none'");await sleep(400);await G.press('#btnDecor');await chk(G,T+'it opens: the screen clears, and time stops',"DC3.on&&S.mode==='deco'&&getComputedStyle($('hud')).display==='none'&&!$('dc3').hidden");
  for(let i=0;i<3;i++)await D('.nl .btn');await chk(G,T+'Nell says three things, once',"$('dc3').querySelector('.nl').hidden&&nt3S().nell===3");const h0=await G.ev('S.hour');
  await tab('furn');await card('F:chair');await chk(G,T+'a card puts its outline in the room',"PLACE.on&&PLACE.spec.furn==='chair'");await tap(1.5,4.2);await G.shot(nm('deco_place'));if(mob)await G.pg.locator('#placeOk').tap();else await G.pg.keyboard.press('Enter');await sleep(400);
  await chk(G,T+'and there it stands',"S.furnPlaced.length===1&&!S.furnBag.length&&!PLACE.on","JSON.stringify([S.furnPlaced,S.furnBag,PLACE.on,PLACE.x-ROOMS.cabin.ox,PLACE.z-ROOMS.cabin.oz])");
  // drag a card straight up into the room (a mouse; a finger does the same through pointer events)
  await tab('lights');if(!mob){const q=await G.pg.locator('#dc3 .cards [data-a="N:oillamp"]').boundingBox(),[X,Y]=await pt(5.3,2.6);await G.pg.mouse.move(q.x+30,q.y+30);await G.pg.mouse.down();await G.pg.mouse.move(q.x+30,q.y-30,{steps:3});await G.pg.mouse.move(X,Y,{steps:6});await G.pg.mouse.up();await sleep(400);}
  else{await card('N:oillamp');await tap(5.3,2.4);await G.pg.locator('#placeOk').tap();await sleep(400);}
  await chk(G,T+'a lamp, dragged in and let go',"sto3Things().some(T=>T.k==='oillamp'&&T.room==='cabin')&&!PLACE.on","JSON.stringify([sto3Things(),PLACE.on])");
  await card('N:curtains');await tap(1.4,-1.8);await tap(4.6,-1.8);await chk(G,T+'curtains: tap a window, tap the other',"nt3W('cabin',0).c===1&&nt3W('cabin',1).c===1&&!sto3S().bag.curtains","JSON.stringify(nt3S().win)");
  await tab('walls');await card('paper|rose');await tap(3,-1.7);await chk(G,T+'a paper you don’t own goes up on one wall, to try',"DC3.trying&&dc3Walls('cabin').join()==='orig,rose,orig'&&S.coins===400&&/^decor_/.test(ROOMS.cabin.shell)","JSON.stringify([DC3.trying&&1,dc3Walls('cabin'),S.coins])");await G.shot(nm('deco_try'));
  await D('[data-b=drop]');await chk(G,T+'put back: as it was, nothing spent',"!DC3.trying&&dc3Walls('cabin').join()==='orig,orig,orig'&&S.coins===400&&!decS().own.paper.includes('rose')");
  await card('paper|sage');const [HX,HY]=await pt(3,-1.7);if(!mob){await G.pg.mouse.move(HX,HY);await G.pg.mouse.down();await sleep(700);await G.pg.mouse.up();}else await G.ev(`(()=>{const o={bubbles:true,cancelable:true,pointerId:9,pointerType:'touch',clientX:${HX},clientY:${HY}};view.dispatchEvent(new PointerEvent('pointerdown',o));setTimeout(()=>view.dispatchEvent(new PointerEvent('pointerup',o)),650);})()`);await sleep(800);
  await chk(G,T+'held: the whole room',"dc3Walls('cabin').join()==='sage,sage,sage'","dc3Walls('cabin').join()");await D('[data-b=buy]');await chk(G,T+'bought once, and yours',"S.coins===340&&decS().own.paper.includes('sage')&&!DC3.trying");
  await tab('floors');await card('floor|oak');await D('[data-b=buy]');await chk(G,T+'a floor',"S.coins===280&&decS().rooms.cabin.floor==='oak'");await D('.un');await chk(G,T+'Undo takes the floor up again (it’s still yours)',"!decS().rooms.cabin.floor&&decS().own.floor.includes('oak')&&dc3Walls('cabin')[0]==='sage'","JSON.stringify(decS().rooms)");
  await tap(1.5,3.9);await chk(G,T+'tap the chair: move, turn, put away',"DC3.sel&&DC3.sel.p&&$('dc3').querySelectorAll('.sl .btn').length===3");await D('[data-b=turn]');await sleep(400);await chk(G,T+'turned',"S.furnPlaced.length===1&&S.furnPlaced[0].rot==='W'","JSON.stringify([S.furnPlaced,PLACE.on])");
  await tap(1.5,3.9);await D('[data-b=away]');await chk(G,T+'put away: back in the bag',"!S.furnPlaced.length&&S.furnBag.includes('chair')");await D('.un');await chk(G,T+'and undone',"S.furnPlaced.length===1&&!S.furnBag.length&&MPW.reg.furn.length===1","JSON.stringify([S.furnPlaced,S.furnBag,MPW.reg.furn.length])");
  await chk(G,T+'the Home rating is on the bar',"$('dc3').querySelectorAll('.pp .on').length>=3","$('dc3').querySelector('.hr').textContent");await D('.ni');await sleep(500);await chk(G,T+'Night: the room after dark, lamps lit, and the clock hasn’t moved',`DC3.night===1&&nightK===1&&Math.abs(S.hour-${h0})<.01`,'[nightK,S.hour]');await G.shot(nm('deco_night'));
  await D('.dn');await chk(G,T+'Done: back in the room, the button there again',"!DC3.on&&S.mode==='play'&&!cine&&getComputedStyle($('hud')).display!=='none'&&!sto3Things()[0].lit");
  await G.ev("(leaveRoom(true),1)");await sleep(1500);await G.ev("(P.x=doorPos.x+1,P.z=doorPos.z+2.4,S.slotSel=0,1)");await sleep(500);await G.press('#btnDecor');await sleep(400);await tab('x:wall');await card('wall|sage');await chk(G,T+'the clapboard, tried on the house itself',"DC3.trying&&IMG['spr/v3/farmhouse_wing.png'].tagName==='CANVAS'");await D('[data-b=buy]');await tab('x:door');await card('door|red');await D('[data-b=buy]');await G.shot(nm('deco_out'));
  await tab('out');await card('N:post');await chk(G,T+'and a lamp post for the yard',"PLACE.on&&PLACE.spec.n3==='post'");await G.ev('placeCancel()');await sleep(300);await D('.dn');await G.ev('saveGame(true)');await G.load();await G.pg.click('#cont');await sleep(1500);
  await chk(G,T+'saved and back: paper, curtains, chair, the painted house',"dc3Walls('cabin').join()==='sage,sage,sage'&&nt3W('cabin',1).c===1&&S.furnPlaced.length===1&&dc3O().out.wall==='sage'&&dc3O().out.door==='red'&&S.coins===150","JSON.stringify([dc3Walls('cabin'),nt3S(),S.furnPlaced,S.coins])");
  await chk(G,T+'the house is still painted',"IMG['spr/v3/farmhouse_wing.png'].tagName==='CANVAS'");ok(T+'no page error',!G.errs.length,G.errs);await G.ctx.close();};
PART.deco=deco(false);PART.decoph=deco(true);
// chapter 2, "Eleven foot four": Nell measures, twenty planks, two nights, and Decorate opens
const mend=mob=>async b=>{const T=mob?'phone: ':'desktop: ';const G=await open(b,mob?{mob:true,w:390,h:844}:{});await G.fresh();const nm=n=>n+(mob?'_phone':'_desk');
  // read what's said, to its end, by tapping through it
  const said=async()=>{const L=[];for(let i=0;i<60;i++){const q=await G.ev("TK3.on?[TK3.i,(TK3.q[TK3.i]||{}).t||'',!!TK3.pick]:null");if(!q)break;if(q[2]){if(mob)await G.pg.locator('#tk3 .ch button').first().tap({timeout:1500}).catch(()=>{});else await G.pg.keyboard.press('Digit1');await sleep(250);continue;}if(!L.some(l=>l[0]===q[0]))L.push(q);if(mob)await G.pg.locator('#tk3 .go').tap({timeout:1500}).catch(()=>{});else await G.pg.keyboard.press('Space');await sleep(220);}return L.map(l=>l[1]).join(' ');};
  const nell=async()=>{const q=await G.ev("(()=>{const n=npcById('nell');return [n.x,n.z];})()");await G.use(q[0],q[1],24);};
  await G.ev("(()=>{S.day=3;S.hour=8;nt3S().t=nt3Now();const T={id:sto3S().n++,k:'chest',x:ROOMS.cabin.ox+5.4,z:ROOMS.cabin.oz+1.4,room:'cabin',s:[{key:'I:stone',n:7}]};sto3S().things.push(T);sto3Build(T);})()");await sleep(900);
  await chk(G,T+'day 3: she isn’t there yet, and the house can’t be ordered',"!NM3.on&&nm3S().s===0&&vendors.v_carp.rows().some(r=>r.k==='house'&&!r.can)","JSON.stringify([NM3.on,nm3S()])");
  await G.ev('(S.day=4,S.hour=8,1)');await chk(G,T+'day 4, from seven: Nell’s in the yard',"NM3.on&&npcById('nell').vis&&Math.abs(npcById('nell').x-NM3.at[0])<.1","JSON.stringify([NM3.on,npcById('nell').x,npcById('nell').vis,nm3Story()])");
  await nell();await chk(G,T+'talk to her: she’s measuring your wall',"TK3.on");const a=await said();ok(T+'her own words, to the end',/Hold it higher/.test(a)&&/Twenty planks\. Twenty\./.test(a),a);
  await chk(G,T+'the goal says what she wants',"nm3S().s===1&&/twenty planks by Nell’s ladder/.test(objective()[1])","JSON.stringify([nm3S(),objective()])");
  await G.ev("(addInv('plank',8),syncSlots(),1)");await G.use(...(await G.ev('NM3.pile')),8);await chk(G,T+'eight planks by the ladder',"nm3S().n===8&&!inv('plank')&&/8 of 20/.test(objective()[1])","JSON.stringify([nm3S(),inv('plank'),computeContext().label])");await G.shot(nm('mend_stack'));
  await G.ev("(addInv('plank',15),syncSlots(),1)");await G.use(...(await G.ev('NM3.pile')),8);await chk(G,T+'and the rest: twenty, no more, and she has the job',"nm3S().s===2&&inv('plank')===3&&S.house.build&&S.house.build.done===6&&!NM3.on","JSON.stringify([nm3S(),inv('plank'),S.house.build])");
  await G.ev("newDay('')");await sleep(4500);await G.calm(2,-8.3);await chk(G,T+'a night on: the scaffold’s up, and the goal says to let her work',"S.day===5&&!!S.house.build&&nm3S().s===2&&/Let her work/.test(objective()[1])",'JSON.stringify([S.day,nm3S(),objective()])');await G.shot(nm('mend_scaffold'));await G.ev("newDay('')");await sleep(4500);await G.calm(2,-5.5);
  await chk(G,T+'two mornings later: mended, no note on the table, Nell in the yard',"S.day===6&&houseTier()===1&&nm3S().s===3&&NM3.on&&$('note').hidden","JSON.stringify([S.day,houseTier(),nm3S(),NM3.on,$('note').hidden])");
  await chk(G,T+'the chest in the house is still yours, full, and clear of the new things',"(()=>{const T=sto3Things()[0],M=STO3.made.get(T.id),q=M.rects[0];return T.s[0].n===7&&!rects.some(r=>r!==q&&r.x1>q.x0+.05&&r.x0<q.x1-.05&&r.z1>q.z0+.05&&r.z0<q.z1-.05);})()","JSON.stringify(sto3Things())");
  await nell();const c=await said();ok(T+'she shows you round it',/Now it’s a house/.test(c)&&/Heavy ones/.test(c),c);await chk(G,T+'a calendar for the wall, and the last goal',"nm3S().s===4&&sto3S().bag.calendar===1&&/on your wall/.test(objective()[1])","JSON.stringify([nm3S(),sto3S().bag,objective()])");
  await G.ev("(enterRoom('cabin'),1)");await sleep(1600);await G.press('#btnDecor');await chk(G,T+'Decorate opens',"DC3.on");await G.press('#dc3 .cards [data-a="N:calendar"]');await G.ev('(PLACE.x=ROOMS.cabin.ox+3.3,PLACE.manual=true,1)');await sleep(300);await G.shot(nm('mend_hang'));
  ok(T+'the placing bar fits the screen',await G.ev("[...document.querySelectorAll('#placeBar button')].every(b=>{const r=b.getBoundingClientRect();return !r.width||r.right<=innerWidth-4;})"));if(mob)await G.pg.locator('#placeOk').tap();else await G.pg.keyboard.press('Enter');await sleep(400);await G.press('#dc3 .dn');
  await chk(G,T+'it’s on the wall: done',"nm3S().s===5&&sto3Things().some(T=>T.k==='calendar'&&T.room==='cabin')&&!/Eleven foot/.test(objective()[0])","JSON.stringify([nm3S(),sto3Things(),objective()])");
  await G.ev('saveGame(true)');await G.load();await G.pg.click('#cont');await sleep(1500);await chk(G,T+'saved and back',"nm3S().s===5&&houseTier()===1&&sto3Things().length===2","JSON.stringify([nm3S(),houseTier(),sto3Things().length])");ok(T+'no page error',!G.errs.length,G.errs);await G.ctx.close();};
PART.mend=mend(false);PART.mendph=mend(true);
// the switch off: none of this is there, and nothing of it is saved
PART.off=async b=>{const G=await open(b,{q:'?sh=1'});await G.fresh();
  await chk(G,'off: no new panel, no new part',("!$('sto3')&&!$('bn3')&&!V3.on&&!V3.parts.store&&!V3.parts.bench&&!V3.parts.night"));
  await chk(G,'off: today’s benches and Craft page',("BENCHES.some(b=>b[0]==='weapon')&&!BENCHES.some(b=>b[0]==='work')&&!ITEMS.nails&&(openCraft('craft'),!$('craft').hidden&&$('crGrid').children.length===vendors.craft.rows().length)"));
  await G.ev("($('crClose').click(),saveGame(true))");await chk(G,'off: no new key in the save',("!('v3' in readSave().S)"));ok('off: no page error',!G.errs.length,G.errs);await G.ctx.close();};
(async()=>{const b=await chromium.launch();try{for(const k of Object.keys(PART))if(!ONLY||ONLY==='all'||ONLY===k)await PART[k](b);}catch(e){bad++;console.log('FAIL stopped: '+(e.stack||e).slice(0,600));}
  await b.close();console.log(`${n-bad}/${n} passed`);process.exit(bad?1:0);})();
