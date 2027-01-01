/* Playing together with the rebuild on (src/mp3.js, decision 211): two pages of the game on a stand-in line (net_standin.js), no connection needed.
   node test_coop.js <url> [picture prefix]
   1. the title's "Make a world for friends" makes one and opens it, and nobody is asked about cabins;  2. a friend joins by its code: no cabin, plot, bin, sign or letter for
   them anywhere, on either page;  3. a save from when there were cabins goes on: nothing that stood or grew there is lost, and nothing comes back twice;  4. without the switch they stand. */
const {chromium}=require('playwright'),fs=require('fs');const U=process.argv[2],O=process.argv[3]||'';const sleep=ms=>new Promise(r=>setTimeout(r,ms)),net=require('./net_standin.js')();
let bad=0;const is=(t,c,g)=>{console.log((c?'  ok    ':'  FAIL  ')+t+(c?'':'   got '+JSON.stringify(g)));if(!c)bad++;};const ERR=[];
(async()=>{const b=await chromium.launch(),ev=(p,s)=>p.evaluate(s=>__game.ev(s),s);
const page=async(n,o)=>{const c=await b.newContext({viewport:{width:1000,height:600}});await net.put(c);if(o&&o.off)await c.addInitScript(()=>Object.defineProperty(window,'HOLLOW_V3',{value:0,writable:false}));if(o&&o.ls)await c.addInitScript(d=>{if(localStorage.cpt)return;localStorage.cpt=1;for(const k in d)localStorage.setItem(k,d[k]);},o.ls);
  const p=await c.newPage();p.nm=n;p.on('pageerror',e=>ERR.push(n+': '+String(e).slice(0,200)));await p.goto(U,{waitUntil:'domcontentloaded'});await title(p);return p;};
const title=p=>p.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:120000});
const till=async(p,s,t)=>{const t0=Date.now();while(Date.now()-t0<(t||30000)){try{if(await ev(p,s))return true;}catch(e){}await sleep(200);}return false;};
const maker=async(p,n)=>{for(let i=0;i<60&&!await ev(p,"!!$('cGo')&&$('cGo').offsetParent!==null");i++){await ev(p,"typeof cut3End==='function'&&CUT3.cur&&cut3End(true);1");await sleep(250);}await ev(p,`$('cName').value='${n}';$('cName').dispatchEvent(new Event('input'));1`);await sleep(150);await ev(p,"$('cGo').click();1");};
const play=async p=>{for(let q=0;q<80;q++){if(await ev(p,"S.mode==='play'&&!STG&&!(typeof CUT3!=='undefined'&&CUT3.cur)"))return true;await ev(p,'STG&&stgEnd();1');await p.evaluate(()=>{try{__game.skip();}catch(e){}});await sleep(200);}return false;};
// everything a cabin is made of, as it stands on a page
const CAB="({built:Object.keys(MPC.objs).length,seen:OBJ.filter(o=>!o.hide&&(o.fhcab!=null||o.fhbin!=null||/^(fhcab|fhh)_/.test(o.spr||'')||o.label==='HOMESTEAD LANE')).length,plots:landActiveHomes().length+tiles.filter(t=>/^home/.test(t.parcel||'')).length,use:interact.filter(i=>{try{return (!i.on||i.on())&&/cabin|Read letter/i.test(String(i.label&&i.label()||''))&&FH_SPOTS.some(s=>Math.hypot(i.x-s.x,i.z-s.z)<8);}catch(e){return false;}}).length,slot:mySlot()})";
const none=c=>!c.built&&!c.seen&&!c.plots&&!c.use&&c.slot<0;
// 1
const A=await page('host');await ev(A,"$('mpBtn').click();1");await sleep(200);await ev(A,"$('mpHost').click();1");await sleep(300);
const T=await ev(A,"$('mpScr').innerText");is('the rules ask for the purse, the way to play and the number of friends, and not for cabins',/money/i.test(T)&&/friends/i.test(T)&&!/cabin/i.test(T),T.slice(0,300));if(O)await A.screenshot({path:O+'_rules.png'});
await ev(A,"{const q=[...$('mpScr').querySelectorAll('[data-k=hands]')].find(b=>b.textContent==='3');q.click();}1");await sleep(200);is('room for three friends, said without a cabin',!/cabin/i.test(await ev(A,"$('mpScr').innerText")));
await ev(A,"$('mpGo').click();1");await sleep(800);await maker(A,'Wren');await sleep(800);await play(A);
is('the title\'s way makes a world for friends',await till(A,"!!(S.world&&S.world.mp&&S.world.hands===3)",15000),await ev(A,'S.world'));is('and opens it by itself',await till(A,"HOST.role==='host'&&!!HOST.code",30000),await ev(A,'[HOST.role,CO.status]'));
const code=await ev(A,'HOST.code');is('no cabin on the host\'s farm',none(await ev(A,CAB)),await ev(A,CAB));is('the first beat of the story is where it should be',await ev(A,"ST3.b&&ST3.b.id")==='up',await ev(A,"ST3.b&&ST3.b.id"));
// 2
const B=await page('friend');await ev(B,"$('mpBtn').click();1");await sleep(200);await ev(B,"$('mpJoin').click();1");await sleep(200);await ev(B,`$('mpCode').value='${code}';$('mpGo').click();1`);await sleep(1200);await title(B);await sleep(500);
await ev(B,"[...document.querySelectorAll('#title button')].find(x=>/^Join farm/.test(x.textContent)).click();1");await sleep(900);if(await ev(B,"!!$('cGo')&&$('cGo').offsetParent!==null"))await maker(B,'Robin');
is('a friend comes in by the code',await till(B,'HOST.joined&&S.mode!=="trans"',40000),await ev(B,'[HOST.role,S.mode]'));await sleep(3500);
for(const [p,w] of [[A,'the host\'s'],[B,'the friend\'s']]){const c=await ev(p,CAB);is(`no cabin, plot, bin, sign or letter on ${w} page`,none(c),c);}
is('both are seen by both',(await ev(A,'others().length'))===1&&(await ev(B,'others().length'))===1);
await ev(B,"GM_TAB='coop';S.paused=true;$('bag').hidden=false;renderCoop();1");const TB=await ev(B,"$('bagBody').innerText");is('the Together page says where everybody lives',/Everyone in the farmhouse/.test(TB)&&!/cabin/i.test(TB),TB.slice(0,400));if(O)await B.screenshot({path:O+'_together.png'});await ev(B,"$('bag').hidden=true;S.paused=false;1");
if(O){for(const p of [A,B])await ev(p,"S.mode='play';S.room=null;P.x=1;P.z=-24;P.dir='S';1");await sleep(5000);await B.screenshot({path:O+'_lane.png'});}
await ev(A,"flushSave&&flushSave();saveGame();1");await A.evaluate(()=>1);
// 3: that same farm as it was saved when there were cabins: two friends' places, a bed and a lamp in one, a chest with six planks, turnips on the plot beside it
const sv=JSON.parse(await A.evaluate(()=>localStorage.getItem(Object.keys(localStorage).find(k=>/^hollowSave1.*\|v3$/.test(k)))));const key=await A.evaluate(()=>Object.keys(localStorage).find(k=>/^hollowSave1.*\|v3$/.test(k)));
const R=JSON.parse(await ev(A,"JSON.stringify([ROOMS.fcab0.ox,ROOMS.fcab0.oz,Object.keys(FURN).slice(0,2),Object.keys(STO3_DEF).find(k=>STO3_DEF[k].cap)])"));await A.close();await B.close();
Object.assign(sv.S.world,{cabins:'own',slots:{Robin:0,Ash:1},homes:{}});sv.S.fhh={0:{t:2,b:null},1:{t:0,b:null}};sv.S.furnPlaced=(sv.S.furnPlaced||[]).concat(R[2].map((k,i)=>({k,x:R[0]+2+i*2,z:R[1]+4,rot:'S'})));
sv.S.v3.store=sv.S.v3.store||{n:1,bag:{},things:[]};sv.S.v3.store.things=(sv.S.v3.store.things||[]).concat([{id:900,k:R[3],x:R[0]+4,z:R[1]+3,room:'fcab0',s:[{key:'I:plank',n:6}]}]);sv.land=Object.assign(sv.land||{},{home0:[[0,0,1,{type:'turnip',stage:1,growth:1,watered:false},0,0],[1,0,1,{type:'turnip',stage:1,growth:1,watered:false},0,0]]});
const was={bag:(sv.S.furnBag||[]).length,pl:(sv.S.inv||{}).plank|0,sd:(sv.S.seeds||{}).turnip|0,ch:((sv.S.v3.store.bag||{})[R[3]])|0};
const C=await page('old save',{ls:{[key]:JSON.stringify(sv)}});const go=async()=>{await ev(C,"$('cont').click();1");await till(C,"S.mode==='play'||CUT3.cur",20000);await play(C);await sleep(2500);};
const see="({furn:S.furnBag.length,pl:S.inv.plank|0,sd:S.seeds.turnip|0,ch:sto3S().bag[CH]|0,left:(S.furnPlaced||[]).filter(mp3In).length+sto3S().things.filter(mp3In).length,had:S.world.had,cabins:S.world.cabins,code:S.world.code})".replace('CH',JSON.stringify(R[3]));
await go();let g=await ev(C,see);is('the older farm opens, and has no cabin',none(await ev(C,CAB)),await ev(C,CAB));is('what stood in one is in the bag',g.furn===was.bag+2&&g.ch===was.ch+1&&g.pl===was.pl+6&&!g.left,[g,was]);is('what grew beside it is seed again',g.sd===was.sd+2,[g.sd,was.sd]);
is('who lived where is kept, and the code',g.had&&g.had.slots.Robin===0&&g.had.slots.Ash===1&&g.code===code,g);
await ev(C,"saveGame();1");await C.reload({waitUntil:'domcontentloaded'});await title(C);await go();const g2=await ev(C,see);is('opened again: nothing twice, nothing lost',JSON.stringify(g2)===JSON.stringify(g),[g2,g]);await C.close();
// 4
if(!/[?&]v3=1/.test(U)){const D=await page('without the switch',{off:1});await ev(D,"$('mpBtn').click();1");await sleep(200);await ev(D,"$('mpHost').click();1");await sleep(300);is('without the switch: as it was, a cabin each can be picked',/A cabin each/.test(await ev(D,"$('mpScr').innerText"))&&!await ev(D,'V3.on'));
await ev(D,"finishIntro();mpBegin({cabins:'own',hands:2});1");is('and they stand',await till(D,"Object.keys(MPC.objs).length===2",15000),await ev(D,'Object.keys(MPC.objs).length'));await D.close();}
is('no page error',!ERR.length,ERR.slice(0,6));await b.close();console.log(bad?bad+' FAILED':'all ok');process.exit(bad?1:0);})().catch(e=>{console.log('STOPPED',String(e).slice(0,600),ERR.slice(0,4));process.exit(1);});
