/* The rebuild's crafting, storage and night-ready house, driven through the real game: clicks, taps and keys.
   Usage: node tools/v3/test_craft.js <base url of the build> [part] [shots dir]     parts: store, storeph (a phone), bench, benchph, night, nightph, off; default all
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
  await G.press('#sto3Col [data-c=sage]');await G.pg.fill('#sto3Name','Seeds & bits');await G.press('#sto3Close');await chk(G,T+'it closes',("$('sto3').hidden&&!S.paused"));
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
  await chk(G,T+'a fourth has to wait',"$('bn3Go')?$('bn3Go').disabled:true");await G.shot('bench_queue_'+(mob?'phone':'desk'));await G.press('#bn3Close');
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
  await G.press('#bn3Can');await G.pg.fill('#bn3Find','pla');await chk(G,T+'search and Can make',"$('bn3Grid').querySelectorAll('.c3').length===1");await G.press('#bn3Close');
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
// the switch off: none of this is there, and nothing of it is saved
PART.off=async b=>{const G=await open(b,{q:'?sh=1'});await G.fresh();
  await chk(G,'off: no new panel, no new part',("!$('sto3')&&!$('bn3')&&!V3.on&&!V3.parts.store&&!V3.parts.bench&&!V3.parts.night"));
  await chk(G,'off: today’s benches and Craft page',("BENCHES.some(b=>b[0]==='weapon')&&!BENCHES.some(b=>b[0]==='work')&&!ITEMS.nails&&(openCraft('craft'),!$('craft').hidden&&$('crGrid').children.length===vendors.craft.rows().length)"));
  await G.ev("($('crClose').click(),saveGame(true))");await chk(G,'off: no new key in the save',("!('v3' in readSave().S)"));ok('off: no page error',!G.errs.length,G.errs);await G.ctx.close();};
(async()=>{const b=await chromium.launch();try{for(const k of Object.keys(PART))if(!ONLY||ONLY==='all'||ONLY===k)await PART[k](b);}catch(e){bad++;console.log('FAIL stopped: '+(e.stack||e).slice(0,600));}
  await b.close();console.log(`${n-bad}/${n} passed`);process.exit(bad?1:0);})();
