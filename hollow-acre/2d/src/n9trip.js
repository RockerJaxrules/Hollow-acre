/* ================= N9 journey, slice J1 (n9trip.js): the trip itself (sp/n9plan/no9_journey_6days.txt, section 9, J1: "two days and
   two nights in the three built cars"). Every No. 9 trip is six days and six nights; this slice builds the first two of the first trip
   (the plan's out_charrow; for now it goes nowhere, owner Nov 30: it ends back in the valley at the station you boarded from, and its
   destination field is a placeholder) and keys everything by trip from the first line, so the other trips are data.
   - N9TRIPS: the trip table (one entry, out_charrow: its six days and six nights, two of each built). S.n9.trip is the trip in
     progress, {k, d, ph:'board'|'day'|'night'|'end', n, cls, cab, kit, items, fired, ate, cp, valley}; every field defaults, and a save
     that never rode the journey has no S.n9.trip at all.
   - The valley is held: S.day never moves aboard (dawn runs the train's own morning, never newDay); the valley's hour, place and
     evening flags are kept in S.n9.trip.valley and put back when you step down. Crops do not grow while you are away.
   - Boarding (Day 0, 02:00) puts you in berth seven of the Third coach; you sleep to the 06:30 wake bell of Day 1. The days are
     n9day.js (the train clock, the timetable, the rooms by day, eating, the crew). At 22:00 the lamps go out and the built night takes
     over (N9P.board, you in your berth), with that night's row of the plan (section 1.3) laid over the ghoul's level: Night 1 "Lights
     Out" and Night 2 "The Knock". Dawn (05:30) is n9Morning: energy to 60%, health +20, the lantern full, the next trip day at the
     wake bell. After Night 2 the slice ends at Day 3's wake bell: you step down at Marrow Halt, the morning after you left.
   - Saves: a save made by day reloads aboard, where you were, at the saved hour. Checkpoints (SAVE_KEY + '_n9cp') at the wake bell,
     22:00, 01:00 and 03:30; a load at night restarts from the last checkpoint, and a death at night wakes you there (death.js's own
     death screen; its Wake reloads the checkpoint in place of the morning).
   - Single player only, as the night slice is (refused in a shared world). No child aboard; the ghoul's victims are adults, and the
     night slice's gore calls (by the Gore setting, goreChildNear first) are the only gore. Dev: ?n9trip=1 on n9night_dev.html.
   Nothing here runs unless a trip is on. ================= */
const N9TRIPS={
  // the destination is a placeholder for now (owner, Nov 30: the train goes nowhere yet): every trip ends back in the valley, at the
  // station you boarded from. A town drops in here later (town, at, x, z), and the arrival with it.
  out_charrow:{k:'out_charrow',ch:4,title:'The No. 9',dest:{id:'valley',town:null,at:'Marrow Halt',x:14.7,z:8.4,placeholder:1},arc:'The Widow’s Urn',season:'late summer',dir:'out',line:'west',
    board:{at:'Marrow Halt',h:2,room:'n9n_third',x:12.65,z:1.7,cab:'T.b7',cls:'third'},
    kit:{bandage:1,whistle:0,key:0,flasks:1},   // the Third-class kit (plan 5.1; the two rations are J2's)
    days:[
      {d:1,name:'The Rim and the Gorge',weather:'clear',scene:'pines',built:1,tour:1,
        roll:'Conductor Rook comes down the car with his list and a pencil. He ticks your name without looking at it. “{Title} Marsh. Breakfast for Third at half past eight. Mind the doors.”'},
      {d:2,name:'The Corn Plains',weather:'fog',fogTo:10,scene:'plains',built:1,diningShutTo:8,missing:'gedge',
        roll:'Conductor Rook comes down the car with his list. At the guard’s name he does not stop. “Mr Gedge was taken poorly in the night and set down at a halt for the doctor.” Nobody in the coach looks up.'},
      {d:3,name:'The Stannick Range',weather:'rain',scene:'range',built:1,missing:'hargis',
        roll:'Conductor Rook comes down the car with his list. At the navvy’s name: “Mr Hargis got off at Tallowbridge.” He was at dinner after Tallowbridge. Several people saw him.'},
      {d:4,name:'Fallow Cross',weather:'wind',scene:'plains',built:1,missing:'fell',
        roll:'Rook, at the roll call: “Mr Fell has gone forward to the baggage car, unwell.” In the sleeper the barber’s chair is empty, and the strop is still swinging on its hook.'},
      {d:5,name:'Mirewood',weather:'fog',scene:'pines',fogTo:21,built:1,missing:'pitt',
        roll:'Rook ticks his list. “Mr Pitt got off where he wanted to.” The old brakeman’s cap is still on the bench of berth four.'},
      {d:6,name:'The Burn',weather:'ash',scene:'plains',fogTo:14,built:1,missing:'thrale',
        roll:'Rook does not stop at three names on his list. “They have changed trains.” There was no change. Ash is falling past the windows like grey snow.'}],
    // the six nights (plan 1.3): one row of parameters over the ghoul's level each (n9ghoul.js's N9G_LVL fields), and its rule
    nights:[
      {n:1,rule:'lights_out',name:'Lights Out',len:360,built:1,start:'D.vR',
        params:{thr:7,habit:0,caughtW:0,tricks:0,cabinFirst:0,T:16,force:14,sLit:6,sLamp:7,sDark:2,listenAll:0},
        lampsOut:[[22+10/60,'n9n_third'],[22+15/60,'n9n_sleeper'],[22+20/60,'n9n_dining']],
        takes:[{id:'gedge',t:22+20/60,where:'n9n_dining',how:'aftermath'}]},
      {n:2,rule:'knock',name:'The Knock',len:420,built:1,start:'T.vL',wait:9,
        params:{thr:7,habit:.1,caughtW:.2,tricks:1,cabinFirst:0,T:14,force:13,sLit:6,sLamp:7,sDark:2,listenAll:0},
        takes:[{id:'hargis',t:23.5,where:'coach2',how:'heard'}]},
      // Nights 3 to 6, each with a simple rule made of what the night already has (owner, Nov 30: playable now, polish later)
      {n:3,rule:'tunnel',name:'The Long Tunnel',len:480,built:1,start:'D.vR',tunnel:[24,26],   // midnight to two: the Stannick Bore (its sounds masked, darker, it sees half as far)
        params:{thr:6,habit:.1,caughtW:.2,tricks:2,cabinFirst:1,T:12,force:11,sLit:6,sLamp:7,sDark:2.5,listenAll:0},
        takes:[{id:'fell',t:24+50/60,where:'sleeper',how:'heard'}]},
      {n:4,rule:'halt',name:'The Unlit Halt',len:480,built:1,start:'S.vL',wait:8,allDark:1,halt:[25,25+20/60],   // every lamp out; the train stands at a halt; a level harder
        params:{thr:5.5,habit:.1,caughtW:.2,tricks:2,cabinFirst:1,T:10,force:10,sLit:6,sLamp:7,sDark:3,listenAll:0},
        takes:[{id:'pitt',t:25+10/60,where:'halt',how:'walked'}]},
      {n:5,rule:'rounds',name:'The Rounds',len:540,built:1,start:'D.vR',open:1,rounds:[23,25,27],   // every door unlocked; bolts do not hold
        params:{thr:6,habit:.1,caughtW:.2,tricks:2,cabinFirst:1,T:12,force:.6,sLit:6,sLamp:7,sDark:2.5,listenAll:0},
        takes:[{id:'thrale',t:23+20/60,how:'heard'},{id:'bellweather',t:25+20/60,how:'heard'},{id:'rand',t:27+20/60,how:'heard'}]},
      {n:6,rule:'last',name:'The Last Night',len:600,built:1,start:'T.vR',wait:12,knock:1,   // it starts at your end of the coach; level 3; the longest night
        params:{thr:5,habit:.1,caughtW:.4,tricks:3,cabinFirst:1,T:8,force:9,sLit:8,sLamp:8,sDark:3,listenAll:1},takes:[]}]}};
// the run in memory (nothing here is saved; S.n9.trip is): day = the rooms by day are on (n9day.js), night = the night row while a
// trip night runs, opt = dev and test settings
const N9J={day:false,night:null,cpDeath:false,ending:false,opt:{rate:50,nightLen:0},Q:(()=>{try{return new URLSearchParams(location.search);}catch(e){return new URLSearchParams('');}})()};
{const r=+N9J.Q.get('n9rate'),l=+N9J.Q.get('n9nightlen');if(r>0)N9J.opt.rate=r;if(l>0)N9J.opt.nightLen=l;}
const N9J_CP=()=>SAVE_KEY+'_n9cp';
// the wall lamps as the built night lights them: a trip night's rule may put them out, and they are put back after (n9nReset only
// relights two of the cars)
N9J.sc0=JSON.parse(JSON.stringify(N9N.sconces));
function n9jScRestore(){for(const k in N9J.sc0)if(k!=='n9n_third'&&k!=='n9n_dining'||!N9N.on)N9N.sconces[k]=JSON.parse(JSON.stringify(N9J.sc0[k]));}
// the No. 9 is single player for now: on a world made for friends (mpOn) and on a farm shared from Together (hostStart: the host
// and the farmhand both, HOST.role), which mpOn doesn't see (a farmhand boarded the test ride on a friend's farm)
function n9Shared(){try{return (typeof mpOn==='function'&&mpOn())||(typeof HOST!=='undefined'&&!!HOST.role);}catch(e){return false;}}
function n9jTrip(){const t=S.n9&&S.n9.trip;return t&&typeof t==='object'&&t.k&&N9TRIPS[t.k]&&t.ph&&t.ph!=='done'?t:null;}
const n9jDef=()=>{const t=n9jTrip();return t?N9TRIPS[t.k]:null;};
const n9jDayDef=d=>{const D=n9jDef();return D&&D.days[(d||(n9jTrip()||{}).d||1)-1]||null;};
// the train's time with its minutes (the corner clock rounds to ten)
const n9jFmt=h=>{const m=Math.round(h*60)%1440,hh=Math.floor(m/60),mm=m%60;return `${((hh+11)%12)+1}:${String(mm).padStart(2,'0')} ${hh>=12?'PM':'AM'}`;};
const n9jHour=()=>N9J.night&&N9J.night.h!=null?N9J.night.h:S.hour;   // the train's clock (by night the valley's hour is held)
// the trip record, every field defaulted (a save from an older build of the slice loads too)
function n9jFix(t){const D=N9TRIPS[t.k];t.d=t.d|0;t.cls=t.cls||'third';t.cab=t.cab||D.board.cab;
  if(!Array.isArray(t.items))t.items=[];if(!Array.isArray(t.taken))t.taken=[];if(!t.fired||typeof t.fired!=='object')t.fired={};if(!t.ate||typeof t.ate!=='object')t.ate={};
  if(!t.valley||typeof t.valley!=='object')t.valley={day:S.day,hour:6,x:14.7,z:8.4};return t;}
// ---------------------------------------------------------------- boarding
function n9jBoard(o){o=o||{};
  if(n9Shared()){toast('The No. 9’s journey is single player for now.',3.4);return false;}
  if(n9jTrip()||N9N.on||S.mode!=='play')return false;
  const k=o.k||'out_charrow',D=N9TRIPS[k];if(!D)return false;
  if(!S.n9||typeof S.n9!=='object')S.n9={};
  try{n9nLoad();n9yLoad&&n9yLoad();}catch(e){}
  const t=S.n9.trip=n9jFix({v:1,k,d:0,ph:'board',cls:D.board.cls,cab:D.board.cab,
    valley:{day:S.day,hour:S.hour,x:P.x,z:P.z,room:S.room||null,dusk:!!S.dusk,bellRung:!!S.bellRung,storm:!!S.storm}});
  try{n9ySheet&&n9ySheet('emmanuel');}catch(e){}
  const nb=n9jCheckIn(t);   // your bags, checked (before anything else, so any save from here on holds them)
  S.flasks=(S.flasks||0)+(D.kit.flasks||0);if(D.kit.bandage)n9jSet('n9_bandage',inv('n9_bandage')+D.kit.bandage);n9jIcons();n9jSync();
  n9jAboard();S.hour=D.board.h;
  const B=D.board;n9nGo(B.room,B.x,B.z,'S',()=>{
    toast(`“Your bags, please.” Emmanuel the porter takes your tools and everything that isn’t food or your lantern${nb?` (${nb} thing${nb===1?'':'s'})`:''}, chalks your berth number on the trunk and wheels it forward to the baggage car. “You’ll have it all back when you step down.”`,6);
    setTimeout(()=>{if(n9jTrip()!==t||t.ph!=='board')return;toast('“Berth seven, Third class.” Conductor Rook punches your ticket. Emmanuel leaves you a bandage and a flask of lamp oil, the Third-class kit, and draws the curtain.',4.6);},o.fast?300:5200);
    setTimeout(()=>{if(n9jTrip()!==t||t.ph!=='board')return;S.mode='trans';fade(1);
      toast('You sleep. Once, two cars away in the dining car, something sets a tray down very carefully.',4.2);
      setTimeout(()=>{if(n9jTrip()!==t)return;n9jDayStart(o.d||1,o.h||6.5);},2600);},o.fast?600:9600);});
  return true;}
// what boarding and every load aboard set: the valley's evening flags held (the bell at eight and the dusk call are the valley's)
function n9jAboard(){S.dusk=true;S.bellRung=true;S.storm=false;}
// ---------------------------------------------------------------- the day (the rest of the day is n9day.js)
function n9jDayStart(d,h,o){o=o||{};const t=n9jTrip();if(!t)return;t.d=d;t.ph='day';t.n=0;N9J.night=null;
  if(!o.resume){t.fired={};t.ate={};}
  S.hour=h;S.mode='play';fade(0);
  const dd=n9jDayDef(d);
  if(!o.resume){const B=n9jDef().board;n9nGo(B.room,B.x,B.z,'S',()=>{if(dd&&dd.built)toast(`Day ${d} of 6 on the No. 9: ${dd.name}.`,3);});}
  N9J.day=true;try{n9yEnter&&n9yEnter(o);}catch(e){console.warn('n9y enter',e);}
  if(!dd||!dd.built)setTimeout(()=>n9jEndSlice(),o.resume?600:5200);}   /* an unbuilt day, or past the last one: the trip ends */
// ---------------------------------------------------------------- the night: lamps out hands over to the built night
function n9jNightStart(n,o){o=o||{};const t=n9jTrip(),D=n9jDef();if(!t||!D)return false;const row=D.nights[n-1];if(!row||!row.built){n9jEndSlice();return false;}
  const cp=o.resume;const len=cp&&cp.len?cp.len:(N9J.opt.nightLen||+N9P_Q.get('n9len')||row.len);
  t.ph='night';t.n=n;N9J.day=false;try{n9yLeave&&n9yLeave();}catch(e){}
  if(!cp)n9jCheckpoint({ph:'night',n,h:22,left:len,len,items:[]});
  N9J.night={row,n,len,h:cp?cp.h:22,fired:{},cpAt:{},t0:performance.now()};
  // the valley's hour is held in a quiet band (22:00 to 23:12) while the train's clock runs 22:00 to 05:30: what the built night saw
  N9P.hour=22;
  const go=()=>{if(S.mode!=='play'||N9N.on){setTimeout(go,200);return;}
    const sv=n9pSave(),hab0=JSON.stringify(sv.hab),n0=sv.nights;   // (a checkpoint past 22:00 is the same night: no second halving of its habits)
    if(!N9P.board({lvl:1,len:cp?Math.max(5,cp.left):len})){setTimeout(go,300);return;}
    if(cp&&cp.h>22){sv.hab=JSON.parse(hab0);sv.nights=n0;}
    n9jNightRow(row,cp);};
  if(o.quiet){go();return true;}
  S.mode='trans';fade(1);toast(n===1?'Lamps out. You lie down in berth seven and pull the curtain across. Somewhere forward a door is bolted, and then another.':
    'Lamps out again. The coach is quieter than it was last night. Nobody snores.',4);
  setTimeout(()=>{S.mode='play';go();},1300);return true;}
// the night's row over the built night: the level's parameters, where it starts, your kit carried over, the night's own rule
function n9jNightRow(row,cp){const t=n9jTrip();if(!t)return;const nt=N9J.night;
  n9jScRestore();N9N.lvl=row.n;N9G.lvl=Object.assign({},N9G_LVL[1],row.params);
  // the start: the built night has it in the dining car; a row may start it elsewhere (Night 2: off the rear platform, behind Third)
  const g=N9G.g,st=row.start&&typeof n9cStart==='function'?n9cStart(row.start):row.start;   /* (the whole consist: the block's own ends, n9consist.js) */
  if(g&&st&&st!==g.node&&N9N.nodes[st]){const nd=N9N.nodes[st],w=n9nW(nd.room,nd.x,nd.z);
    Object.assign(g,{room:nd.room,x:w.x,z:w.z,node:st,dir:'E',fx:1,fz:0,sub:'wait',subT:row.wait||8,path:[],job:null,need:false});}
  // your kit is in your inventory (handed out at boarding; N9P.kit is the view onto it): the night's own flask is not given again
  S.flasks=Math.max(0,(S.flasks||0)-1);
  for(const id of t.items.concat(cp&&cp.items||[]))if(N9N.items[id])N9N.items[id].taken=true;
  // what was done: the guard's aftermath is Night 1's (placed when he is taken); by Night 2 the dining car has been scrubbed
  N9N.gore=[];const key=N9N.items['D.key'];
  if(row.n===1){if(key&&!key.taken){key.taken=true;key.n9jHeld=1;}}
  else if(key)key.taken=true;   /* (the ring is in your pocket from Night 1, or Winifred picked it up) */
  if(row.allDark){for(const k in N9N.sconces)for(const sc of N9N.sconces[k])sc[1]=0;}
  if(row.open){const B=N9N.doors['S.B'];if(B){B.locked=false;B.open=true;try{n9nDoorRect(B);}catch(e){}}}
  if(!cp){const say={halt:'Lamps out, and then all of them: every lamp on the train dies at once. Only your lantern is left.',rounds:'Before the lamps go, Rook comes through with his key. Every door on the train is unlocked tonight, and the bolts have been filed through.',
      tunnel:'Ahead, the mountain. Somewhere after midnight the line goes into the Stannick Bore.',last:'The last night. The coach is very quiet.'}[row.rule];if(say)setTimeout(()=>{if(N9J.night===nt&&N9N.on)toast(say,4.4,true);},5200);}
  if(row.knock&&!cp)setTimeout(()=>{if(N9J.night!==nt||!N9N.on)return;try{for(let i=0;i<3;i++)setTimeout(()=>SFX.thud(.4,.4),i*380);}catch(e){}n9Cap('Three knocks, close',.4);toast('Three knocks on the frame of your berth. It knows which one is yours.',3.8,true);},2600);
  const h=cp?cp.h:22;nt.h=h;n9jNightEvents(h,true);
  if(row.n===2&&!cp)setTimeout(()=>{if(N9J.night!==nt||!N9N.on)return;try{SFX.thud(-.7,.22);}catch(e){}n9Cap('A latch clicks, behind you',-.7);
    toast('Behind you, at the back of the coach, the end door’s latch clicks once. Nobody comes through it that you can see.',3.6,true);},3400);
  try{n9pHudTick(1);}catch(e){}}
// the night's timed beats by the train's clock (silent when a checkpoint load starts past them)
function n9jNightEvents(h,silent){const nt=N9J.night;if(!nt)return;const row=nt.row;
  for(const [th,car] of row.lampsOut||[]){const id='lamps_'+car;if(nt.fired[id]||h<th)continue;nt.fired[id]=1;
    const L=N9N.sconces[car];if(L)for(const s of L)if(s[1]!==2)s[1]=0;
    if(!silent&&n9nCar(S.room)===car){try{SFX.thud(0,.08);setTimeout(()=>SFX.thud(0,.06),220);}catch(e){}toast('The lamps in this car tick, one after another, and go out.',2.8);}}
  for(const tk of row.takes||[]){const id='take_'+tk.id;if(nt.fired[id]||h<tk.t)continue;nt.fired[id]=1;n9jTake(tk,silent);}
  // the tunnel: its sounds masked, darker (the lamps gutter), and it sees half as far
  if(row.tunnel){const inT=h>=row.tunnel[0]&&h<row.tunnel[1];if(inT!==!!nt.tunnel){nt.tunnel=inT;const L=N9G.lvl;if(L)for(const f of ['sLit','sLamp','sDark'])L[f]=inT?row.params[f]/2:row.params[f];
      for(const k in N9N.sconces)for(const sc of N9N.sconces[k])if(sc[1])sc[1]=inT?2:(row.params&&1);
      if(!silent)toast(inT?'The train goes into the Stannick Bore. The windows go black, and the roar of the tunnel fills everything: you will hear very little now.':'Out of the tunnel. The roar drops away, and the car is very quiet.',4,inT);}}
  // the halt: the train stands at a nameless platform, then two blasts and on
  if(row.halt){if(!nt.fired.haltA&&h>=row.halt[0]){nt.fired.haltA=1;if(!silent){try{SFX.thud(0,.3);}catch(e){}toast('The train slows, and stops. Outside: a platform, one lamp on a post, and black forest. Nobody gets on.',4.2,true);}}
    if(!nt.fired.haltB&&h>=row.halt[1]){nt.fired.haltB=1;if(!silent){try{SFX.horn&&SFX.horn();setTimeout(()=>SFX.horn&&SFX.horn(),900);}catch(e){}toast('Two blasts on the whistle. The train moves on.',3);}}}
  // Rook's rounds: his punch, coming down the train
  for(const rh of row.rounds||[]){const id='round_'+rh;if(nt.fired[id]||h<rh)continue;nt.fired[id]=1;if(silent)continue;try{for(let i=0;i<3;i++)setTimeout(()=>SFX.click&&SFX.click(),i*300);}catch(e){}
    n9Cap('Click. Click. Click: the conductor’s punch');toast('Click. Click. Click. Rook’s punch, coming down the train, door by door. “Tickets, please.”',4,true);}}
// the taken (plan 6.4): the guard's aftermath is the built one; the navvy is heard through the wall. Adults only; the gore is the night
// slice's own (by the Gore setting, goreChildNear first)
function n9jTake(tk,silent){const t=n9jTrip();if(t&&!t.taken.includes(tk.id))t.taken.push(tk.id);
  if(tk.how==='aftermath'){try{n9pAftermath();}catch(e){}const key=N9N.items['D.key'];if(key&&key.n9jHeld){key.taken=false;key.n9jHeld=0;}
    if(silent)return;const far=n9nCar(S.room)!=='n9n_dining';
    try{A.tone(300,.9,'sawtooth',far?.05:.12,{slide:880,slideT:.22,filter:['lowpass',far?900:2200]});SFX.thud(far?.5:0,far?.18:.4);}catch(e){}
    n9Cap(far?'A man cries out, two cars down, and stops':'A man cries out, and stops');
    toast(far?'Two cars down, in the dining car, a man cries out. It stops halfway, as if a door had shut on it.':'A man cries out at the kitchen end of the car, and stops.',4,true);try{n9pFear(6,'heard');}catch(e){}return;}
  if(tk.how==='walked'&&!silent){toast('On the platform an old man in a brakeman’s cap walks off toward a light between the trees. “That’s Josiah’s lamp,” he says to nobody. The light goes out.',5,true);return;}
  if(tk.how==='heard'&&!silent){try{SFX.scrape&&SFX.scrape();setTimeout(()=>SFX.thud(.6,.3),700);setTimeout(()=>A.tone(260,.6,'sawtooth',.05,{slide:700,slideT:.2,filter:['lowpass',800]}),1100);}catch(e){}
    n9Cap('A long scrape, a thud, a shout cut short',.6);toast('From somewhere forward, through two walls: a long scrape, a thud, and a man’s shout, cut short.',4,true);try{n9pFear(5,'heard');}catch(e){}}}
// dawn: the built night ends without the valley's newDay, and the train's morning comes instead
function n9jDawn(){const t=n9jTrip(),nt=N9J.night;if(!t||!nt)return;
  for(const id in N9N.items){const it=N9N.items[id];if(it.taken&&!it.n9jHeld&&!t.items.includes(id))t.items.push(id);}
  N9J.night=null;N9P.end('trip');n9jScRestore();try{n9pSave().surv++;}catch(e){}
  toast('Grey light in the windows. The thing is gone, the way the dark goes. Somebody in the coach is crying very quietly, and then stops.',4.4);
  S.mode='trans';fade(1);
  setTimeout(()=>{if(n9jTrip()!==t)return;n9jMorning();const nd=t.d+1;toast('You lie down for an hour. The train’s bell wakes you.',2.6);n9jDayStart(nd,6.5);},1600);}
// the train's own morning (plan 2.4: n9Morning, never newDay): energy up to 60% (breakfast fills the rest), health +20, the lantern full,
// today's talks reset. The trip day moves on in n9jDayStart.
function n9jMorning(){S.energy=Math.max(S.energy,Math.round(S.energyMax*.6));S.hp=Math.min(S.hpMax,S.hp+20);S.fuel=100;S.talkedToday={};
  try{if(S.gore&&S.hp/S.hpMax>.55)S.gore.gash=0;}catch(e){}}
// ---------------------------------------------------------------- checkpoints (plan 8.2): SAVE_KEY + '_n9cp'
function n9jCheckpoint(rec){const t=n9jTrip();if(!t)return false;t.cp=Object.assign({d:t.d},rec);
  try{const data=saveData(true);localStorage.setItem(N9J_CP(),JSON.stringify(data));saveGame(true);return true;}catch(e){return false;}}
function n9jReadCp(){try{const d=JSON.parse(localStorage.getItem(N9J_CP())||'null');return d&&d.v===1&&d.S&&d.S.n9&&d.S.n9.trip?d:null;}catch(e){return null;}}
// ---------------------------------------------------------------- the end of the slice: Day 3 is not built yet
function n9jEndSlice(){const t=n9jTrip();if(!t||N9J.ending)return;N9J.ending=true;t.ph='end';const D=n9jDef(),dd=n9jDayDef(t.d),past=!dd,at=(D.dest&&D.dest.at)||'Marrow Halt';
  try{saveGame(true);}catch(e){}
  openNote(`<p class="date">The No. 9 · ${past?'the end of the line':`day ${t.d} of 6${dd.name?': '+dd.name:''}`}</p>`+(past?'<p>The sixth night is behind you. The line has nowhere further to go yet.</p>':
    '<p>The bell goes down the coach. Outside, the plains are behind you and the line starts to climb: rain on the glass, and the first of the mountains.</p><p>This is as far as the journey is built (slice J1: two days and two nights). The rest of the six days is still being laid down.</p>')+
    `<p>The No. 9 turns back and sets you down at ${at}, where you boarded. The valley has kept its own time: it is the morning after you left.</p>`,'Step down at '+at,()=>{N9J.ending=false;n9jStepDown();});
  return true;}
function n9jStepDown(){const t=n9jTrip();if(!t)return;const v=t.valley||{},ds=N9TRIPS[t.k].dest||{},at=ds.at||'Marrow Halt';   // (no town yet: back where you boarded)
  N9J.day=false;N9J.night=null;try{n9yLeave&&n9yLeave();}catch(e){}
  if(N9N.on)N9P.end('trip');n9jScRestore();
  const back=n9jCheckOut();if(back)setTimeout(()=>toast(`Emmanuel hands down your trunk: your tools and things, all ${back} of them, back in your bag. He keeps the train’s.`,4.2),2400);
  delete S.n9.trip;try{localStorage.removeItem(N9J_CP());}catch(e){}
  S.room=null;S.hour=typeof v.hour==='number'?Math.min(v.hour,25.5):6;S.dusk=!!v.dusk;S.bellRung=!!v.bellRung;S.storm=false;S.mode='play';
  try{addLore&&addLore(`I rode the No. 9 and it brought me back to ${at} on the morning after I left. Nothing in the valley had moved.`);}catch(e){}
  newDay(`The No. 9 sets you down at ${at} in the grey of the morning, and pulls away. The valley has kept its own time: it is the morning after you left.`,[ds.x||14.7,ds.z||8.4]);}
// the tunnel night: you hear it much less (its footsteps, breath and doors at a third), and the moonlight is gone from the windows
{const _nn=n9gNearYou;n9gNearYou=function(g){const k=_nn.apply(this,arguments);return N9J.night&&N9J.night.tunnel?k*.33:k;};}
{const _ml=nightMoonLevel;nightMoonLevel=function(){if(N9J.night&&N9J.night.tunnel&&N9N.on&&n9nIs(S.room))return .03;return _ml.apply(this,arguments);};}
// ---------------------------------------------------------------- each frame while a trip is on
{const _u=update;update=function(dt){const t=n9jTrip();if(!t)return _u.apply(this,arguments);
  // the valley held: watered crops do not grow while you are away
  const held=[];for(const tl of tiles){const c=tl.crop;if(c&&c.watered){c.watered=false;held.push(c);}}
  const nt=N9J.night;
  if(nt&&N9N.on){const L=nt.len||N9P.len||1;const f=clamp(1-N9P.left/L,0,1);nt.h=22+7.5*f;N9P.hour=22+1.2*f;
    if(N9P.left-dt<=0&&S.mode==='play'){for(const c of held)c.watered=true;n9jDawn();return;}}
  const vt=S.visitedTown;S.visitedTown=true;   /* (the valley's first look at the town keys on P.x: the cars are far east of it) */
  try{_u.apply(this,arguments);}finally{for(const c of held)c.watered=true;S.visitedTown=vt;}
  if(nt&&N9N.on&&N9J.night===nt&&S.mode==='play'&&n9nIs(S.room)&&!N9N.hid&&P.spd>3.6)S.energy=Math.max(0,S.energy-dt*(t.fed===t.d?.5:1));   /* running costs 1 energy a second by night (Fed: half); walking nothing */
  if(nt&&N9N.on&&N9J.night===nt){n9jNightEvents(nt.h,false);
    for(const [ch,id] of [[25,'h1'],[27.5,'h330']])if(nt.h>=ch&&!nt.cpAt[id]&&S.mode==='play'){nt.cpAt[id]=1;const its=[];for(const k in N9N.items){const it=N9N.items[k];if(it.taken&&!it.n9jHeld&&!t.items.includes(k))its.push(k);}
      n9jCheckpoint({ph:'night',n:nt.n,h:ch,left:N9P.left,len:nt.len,items:its});}
    // the night's HUD says which night it is and the train's time
    n9jNightLabel();}};}
// the night panel's one line on a trip night (its name and the dawn countdown; the corner clock has the night and the time). The night's
// own HUD tick (n9night.js, run at once when you use an item) writes the plain countdown: it is rewritten here in the same call, so both
// writers show the same text and no frame shows the plain one
function n9jNightLabel(){const nt=N9J.night;if(!nt||!N9N.on||!n9jTrip())return;try{const el=document.getElementById('n9hTop');if(!el)return;const s=Math.max(0,Math.ceil(N9P.left)),tx=`${nt.row.name} · dawn in ${Math.floor(s/60)}:${String(s%60).padStart(2,'0')}`;if(el.textContent!==tx)el.textContent=tx;}catch(e){}}
{const _ht=n9pHudTick;n9pHudTick=function(){const r=_ht.apply(this,arguments);n9jNightLabel();return r;};}
// the clock in the corner shows the train's day and time aboard (the valley's day number is held)
{const _uh=updateHud;updateHud=function(){const r=_uh.apply(this,arguments);try{const t=n9jTrip();if(t&&!(typeof M!=='undefined'&&M.clockT>0)){
  const d=N9J.night?'Night '+N9J.night.n:'Day '+Math.max(1,t.d),tm=n9jFmt(n9jHour());   /* (to the minute: the one clock aboard) */if(ui.day.textContent!==d)ui.day.textContent=d;if(ui.time.textContent!==tm)ui.time.textContent=tm;}}catch(e){}return r;};}
// ---------------------------------------------------------------- death at night: the checkpoint in place of the morning
{const _die=die;die=function(){const t=n9jTrip();if(t&&t.ph==='night'&&n9jReadCp()){N9J.cpDeath=true;N9J.night=null;try{sessionStorage.removeItem('n9nDied');}catch(e){}
    const cp=(n9jReadCp().S.n9.trip||{}).cp||{h:22};const at=cp.h>=27?'at half past three in the morning':cp.h>=25?'at one in the morning':'at ten o’clock, when the lamps went out';
    setTimeout(()=>{try{const el=$('death'),tx=el&&el.querySelector('.t');if(tx&&N9J.cpDeath)tx.textContent='It takes you down the car by the collar, into the dark at the end, and the door swings shut on its spring. You will wake in berth seven '+at+'. Everything since then is gone.';
      const kk=el&&el.querySelector('.k');if(kk&&N9J.cpDeath)kk.textContent='The No. 9 · night '+(cp.n||1)+' · '+fmtTime(cp.h||22);}catch(e){}},2700);}
  return _die.apply(this,arguments);};}
document.addEventListener('click',e=>{if(!N9J.cpDeath||!e.target||e.target.id!=='deathWake')return;const cp=n9jReadCp();if(!cp)return;
  e.stopPropagation();e.preventDefault();N9J.cpDeath=false;$('death').style.display='none';
  try{localStorage.setItem(SAVE_KEY,JSON.stringify(cp));sessionStorage.setItem('n9jCp','1');}catch(err){}
  S.mode='trans';fade(1);setTimeout(()=>{location.reload();},500);},true);
// after a checkpoint reload the game reopens straight into the checkpoint (death.js's own way back in)
{let f=null;try{f=sessionStorage.getItem('n9jCp');sessionStorage.removeItem('n9jCp');}catch(e){}
  if(f==='1'){const go=()=>{if($('loadScr')||S.mode!=='title'){setTimeout(go,250);return;}const b=$('cont');if(b){b.click();
      setTimeout(()=>{const t=n9jTrip();const h=t&&t.cp?t.cp.h:22;toast(`Berth seven. It is ${fmtTime(h)} again. You remember the dark end of the car. Nobody else does.`,4.6,true);},1400);}};setTimeout(go,300);}}
// ---------------------------------------------------------------- loads: a day save reloads aboard; a night save restarts at the checkpoint
{const _lg=loadGame;loadGame=function(d){N9J.day=false;N9J.night=null;N9J.ending=false;N9J.cpDeath=false;try{n9yLeave&&n9yLeave();}catch(e){}
  let use=d;try{const t=d&&d.S&&d.S.n9&&d.S.n9.trip;if(t&&t.ph==='night'){const cp=n9jReadCp();if(cp&&cp.S.n9.trip.k===t.k)use=cp;}}catch(e){}
  const r=_lg.call(this,use);
  try{if(!(use&&use.S&&use.S.n9&&use.S.n9.trip)&&S.n9&&S.n9.trip)delete S.n9.trip;   /* a save without a trip never keeps one from before */
    n9jResume(use);}catch(e){console.warn('n9j resume',e);}
  return r;};}
function n9jResume(d){const t=n9jTrip();if(!t)return;n9jFix(t);
  if(n9Shared()){return;}
  try{n9nLoad();n9yLoad&&n9yLoad();}catch(e){}n9jAboard();
  if(t.ph==='night'){const cp=t.cp&&t.cp.ph==='night'?t.cp:{ph:'night',n:t.n||1,h:22,left:0};const row=n9jDef().nights[(cp.n||1)-1];
    if(!cp.left)cp.left=N9J.opt.nightLen||row.len;N9J.night=null;S.hour=22;setTimeout(()=>n9jNightStart(cp.n||1,{resume:cp,quiet:true}),60);return;}
  if(t.ph==='end'){setTimeout(()=>n9jEndSlice(),400);return;}
  if(t.ph==='board'){setTimeout(()=>n9jDayStart(1,6.5),60);return;}
  // by day: back where you were, at the saved hour
  const m=d&&d.mid;const room=m&&n9nIs(m.room)?m.room:n9jDef().board.room;const R=ROOMS[room];
  S.room=room;if(m&&isFinite(m.x)&&isFinite(m.z)&&n9nIs(m.room)){P.x=m.x;P.z=m.z;}else{const B=n9jDef().board;P.x=R.ox+B.x;P.z=R.oz+B.z;}
  S.hour=m&&isFinite(m.hour)?Math.min(m.hour,21.99):6.5;n9jDayStart(t.d||1,S.hour,{resume:true});}
// ---------------------------------------------------------------- what you carry aboard (owner, Nov 30): your bags are checked, and
// the train's things are ordinary items. On boarding the porter takes every tool and everything that is not food or a light (lantern,
// flashlight, hood) into checked baggage, S.n9.trip.bag: seed counts, produce from the basket, materials with their made-well grades
// (S.iq), furniture, benches, each moved out of its own store; the tools (levels in S.tools, nothing to move) are kept off the toolbar
// while they are checked. The slots you had are remembered, and on stepping down everything goes back to the same slots where they are
// free, otherwise to the first free ones. The bag is part of the trip's record, so a save, a quit, a load or a checkpoint carries it.
// The train's things (the bandage, the guard's keys, the First-class key, the porter's whistle) are ITEMS in S.inv with the 32 px icons
// in spr/lpc/n9icons/, and lamp oil is the valley's own flask count (S.flasks) shown aboard as a stack; N9P.kit, which the night slice
// reads and writes, is a view onto them, so its own taking, binding, blowing and unlocking all run on the inventory. They stay on the
// train when you step down (the oil and the food are yours).
const N9J_TRAIN=['n9_bandage','n9_keys','n9_firstkey','n9_whistle'];
for(const [k,name,desc,icon] of [['n9_bandage','Bandage','A clean roll in its paper. Use it (tap it twice on the toolbar, or H by night): +40 health, and the bleeding stops.','n9bandage'],
  ['n9_keys','The guard’s keys','Edwin Gedge’s ring of keys, still sticky. One is stamped FIRST: they open the First-class barrier in the sleeper.','n9keys'],
  ['n9_firstkey','The First-class key','Stamped FIRST. It opens the First-class barrier in the sleeper: use it there, or try the door with it in your pocket.','n9firstkey'],
  ['n9_whistle','The porter’s whistle','Emmanuel Osei, stamped on the side. A blast drives it back toward the couplings (tap it twice, or G). The number is the blasts left in the cracked pea.','n9whistle']]){
  ITEMS[k]={name,desc,icon,n9:1};if(!SPR['icon32_'+icon])SPR['icon32_'+icon]={src:'spr/lpc/n9icons/icon32_'+icon+'.png',fw:32,fh:32,ax:16,ay:16,foot:[0,0,0,0],lazy:1};}
function n9jIcons(){for(const k of N9J_TRAIN){const src=SPR['icon32_'+ITEMS[k].icon].src;if(IMG[src])continue;const im=new Image();im.onload=()=>{IMG[src]=im;};im.src=(typeof PACK!=='undefined'&&PACK[src])||(src+'?b='+BUILD_ID);}}
setTimeout(()=>{try{n9jIcons();}catch(e){}},0);
const n9jSync=()=>{try{syncSlots();renderHotbar();updateHud();}catch(e){}};
const n9jSet=(k,n)=>{n=Math.max(0,n|0);if(n||S.inv[k]!==undefined)S.inv[k]=n;};
// N9P.kit as a view onto the inventory (the night slice's code reads and writes it as before)
function n9jKitView(){const v={n9view:1};Object.defineProperties(v,{
    bandage:{get:()=>inv('n9_bandage'),set:n=>n9jSet('n9_bandage',n),enumerable:true},
    whistle:{get:()=>inv('n9_whistle'),set:n=>n9jSet('n9_whistle',n),enumerable:true},
    key:{get:()=>inv('n9_firstkey')>0||inv('n9_keys')>0?1:0,set:n=>{if(n){if(!inv('n9_keys'))n9jSet('n9_keys',1);if(!inv('n9_firstkey'))n9jSet('n9_firstkey',1);}else{n9jSet('n9_keys',0);n9jSet('n9_firstkey',0);}},enumerable:true}});
  return v;}
N9P.kit=n9jKitView();
// each night's board hands out a kit object: on a night run without a trip its things go into your bag (as the night slice's own kit);
// on a trip the kit was handed out at boarding, so the night's is not given again. Either way N9P.kit becomes the view again.
{const _b=N9P.board;N9P.board=function(o){const r=_b.apply(this,arguments);try{if(r){const k=N9P.kit;if(k&&!k.n9view){if(!n9jTrip()){if(k.bandage)n9jSet('n9_bandage',inv('n9_bandage')+k.bandage);if(k.whistle&&!inv('n9_whistle'))n9jSet('n9_whistle',k.whistle);}
      N9P.kit=n9jKitView();}n9jIcons();n9jSync();}}catch(e){console.warn('n9j kit',e);}return r;};}
// what you pick up shows on the toolbar at once
{const _t=N9P.take;N9P.take=function(it){const r=_t.apply(this,arguments);n9jSync();return r;};}
// a night run without a trip leaves the train's things on the train (as its kit always was)
function n9jDropTrain(){for(const k of N9J_TRAIN)if(S.inv[k])S.inv[k]=0;n9jSync();}
{const _e=N9P.end;N9P.end=function(why){const on=N9N.on;const r=_e.apply(this,arguments);try{if(on&&!n9jTrip())n9jDropTrain();}catch(e){}return r;};}
// the slots: lamp oil aboard; your checked tools kept off the toolbar
{const _ak=allItemKeys;allItemKeys=function(){let ks=_ak();try{const t=n9jTrip(),b=t&&t.bag;if(b&&b.tools&&b.tools.length)ks=ks.filter(k=>!(k.startsWith('T:')&&b.tools.includes(k.slice(2))));
  if((t||N9N.on)&&(S.flasks||0)>0)ks.push('N:flask');}catch(e){}return ks;};}
{const _ii=itemInfo;itemInfo=function(key){if(key==='N:flask')return {key,type:'N',id:'flask',name:'Lamp oil',desc:`A flask of lamp oil, the valley’s own. Use it (tap it twice): your lantern filled. Oil now ${Math.ceil(S.fuel)}%.`,icon:'it_flask',qty:S.flasks||0};
  return _ii.apply(this,arguments);};}
// using them from the toolbar: the first tap picks, the second uses (the game's own way with food)
{const _su=slotUse;slotUse=function(i){const k=S.slots&&S.slots[i];const id=k==='N:flask'?'flask':k&&k.startsWith('I:')&&ITEMS[k.slice(2)]&&ITEMS[k.slice(2)].n9?k.slice(2):null;
  if(!id||S.mode!=='play'||S.paused)return _su.apply(this,arguments);
  syncSlots();const it=itemInfo(k);if(!it)return _su.apply(this,arguments);const was=S.slotSel;S.slotSel=i;
  if(was!==i){toast(`${it.name} ×${it.qty}: tap again to use`,1.6);renderHotbar();return;}
  n9jUse(id);renderHotbar();};}
function n9jUse(id){const night=N9N.on&&S.mode==='play';
  if(id==='flask'){if(!(S.flasks>0))return;if(S.fuel>=95){toast('Your lantern is full.',1.6);return;}S.flasks--;S.fuel=100;try{SFX.refill();}catch(e){}toast('You fill the lantern from the flask.',2);
    if(night&&n9nIs(S.room)){const l=n9pLocal();N9N.sound(S.room,l.x,l.z,6,'lantern');}n9jSync();return;}
  if(id==='n9_bandage'){if(night){N9P.bandage();n9jSync();return;}if(S.hp>=S.hpMax-1){toast('You are not hurt enough to waste it.',2);return;}
    n9jSet('n9_bandage',inv('n9_bandage')-1);S.hp=Math.min(S.hpMax,S.hp+40);try{if(S.hp/S.hpMax>.55&&S.gore)S.gore.gash=0;}catch(e){}toast('You bind it tight. Health '+Math.round(S.hp)+'.',2.4);n9jSync();return;}
  if(id==='n9_whistle'){if(night){if(N9N.hid){toast('Not from in here. It would hear you before it heard the whistle.',2.4);return;}N9P.whistle();n9jSync();return;}
    toast('Not by day. You would wake the whole coach, and Emmanuel would want it back.',2.6);return;}
  if(id==='n9_keys'||id==='n9_firstkey'){const D=N9N.doors['S.B'],R=n9nR('n9n_sleeper');
    const near=D&&S.room==='n9n_sleeper'&&Math.abs(P.x-(R.ox+D.x))<1.7;
    if(near&&D.locked){if(night){N9P.door(D);}else{D.locked=false;D.open=true;try{n9nDoorRect(D);}catch(e){}const t=n9jTrip();if(t)t.keyOpen=t.d;try{SFX.click&&SFX.click();}catch(e){}toast('The key turns stiffly. The First-class barrier swings open.',2.8);}n9jSync();return;}
    toast(near?'The barrier is not locked.':ITEMS[id].name+': there is nothing here it fits. It opens the First-class barrier in the sleeper.',2.6);return;}}
// the lantern you hold (or the flashlight): by night, tap it twice on the toolbar to shade or unshade it (L does the same); the slot
// shows it shaded. Another light in your pack still swaps in the game's own way
{const _su=slotUse;slotUse=function(i){const k=S.slots&&S.slots[i];let cur=null;try{cur=liS().cur;}catch(e){}
  if(!(k&&k.startsWith('L:')&&N9N.on&&S.mode==='play'&&!S.paused&&k==='L:'+cur))return _su.apply(this,arguments);
  const was=S.slotSel;S.slotSel=i;if(was!==i){toast((N9P.shade?'Shaded':'Your light')+': tap again to '+(N9P.shade?'open the shutter':'shade it'),1.6);renderHotbar();return;}
  N9P.toggleShade();renderHotbar();};}
{const css=document.createElement('style');css.textContent='#hotbar .slot.n9shade img{opacity:.35;filter:grayscale(.7) brightness(.7)}#hotbar .slot.n9shade::after{content:"";position:absolute;left:22%;right:22%;top:46%;height:3px;background:#1a0e06;box-shadow:0 0 0 1px #c89a5a;pointer-events:none}#hotbar .slot{position:relative}';document.head.appendChild(css);}
{const _rh=renderHotbar;renderHotbar=function(){const r=_rh.apply(this,arguments);try{const hb=$('hotbar');if(hb){let cur=null;try{cur=liS().cur;}catch(e){}const on=!!(N9N.on&&N9P.shade);
  [...hb.children].forEach((b,i)=>{const w=on&&S.slots[i]==='L:'+cur;if(b.classList.contains('n9shade')!==w)b.classList.toggle('n9shade',w);});}}catch(e){}return r;};}
{const _ts=N9P.toggleShade;N9P.toggleShade=function(){const r=_ts.apply(this,arguments);try{renderHotbar();}catch(e){}return r;};}
// checked baggage
const n9jKept=(k,it)=>!it||/^[LN]:/.test(k)||!!it.food||(k.startsWith('I:')&&!!(ITEMS[k.slice(2)]||{}).n9)||!/^[TSPIFK]:/.test(k);   // (a kind of thing not known here stays with you: never lost)
const n9jPick=id=>x=>id.startsWith('fish~')?bkey(x)===id:x.kind===id;
function n9jCheckIn(t){syncSlots();const b=t.bag={v:1,slots:S.slots.slice(),keys:[],tools:[],seeds:{},inv:{},iq:{},basket:[],furn:[],bench:[]};
  for(const k of allItemKeys()){let it=null;try{it=itemInfo(k);}catch(e){}if(n9jKept(k,it))continue;const ty=k[0],id=k.slice(2);
    if(ty==='T')b.tools.push(id);
    else if(ty==='S'){b.seeds[id]=S.seeds[id]||0;S.seeds[id]=0;}
    else if(ty==='P'){const p=n9jPick(id),mv=S.basket.filter(p);if(!mv.length)continue;b.basket.push(...mv);S.basket=S.basket.filter(x=>!p(x));}
    else if(ty==='I'){if(S.iq&&S.iq[id]){b.iq[id]=S.iq[id];delete S.iq[id];}b.inv[id]=inv(id);S.inv[id]=0;}
    else if(ty==='F'){const mv=S.furnBag.filter(q=>q===id);b.furn.push(...mv);S.furnBag=S.furnBag.filter(q=>q!==id);}
    else if(ty==='K'){const mv=(S.benchBag||[]).filter(q=>q===id);b.bench.push(...mv);S.benchBag=(S.benchBag||[]).filter(q=>q!==id);}
    else continue;
    b.keys.push(k);}
  n9jSync();return b.keys.length;}
// one checked thing back into its own store
function n9jBagRestore(b,k){const i=b.keys.indexOf(k);if(i<0)return false;const ty=k[0],id=k.slice(2);
  if(ty==='T')b.tools=b.tools.filter(q=>q!==id);
  else if(ty==='S'){S.seeds[id]=(S.seeds[id]||0)+(b.seeds[id]||0);delete b.seeds[id];}
  else if(ty==='P'){const p=n9jPick(id);S.basket.push(...b.basket.filter(p));b.basket=b.basket.filter(x=>!p(x));}
  else if(ty==='I'){const had=inv(id),g=b.iq[id];S.inv[id]=had+(b.inv[id]||0);if(g){if(!S.iq)S.iq={};const h=had&&S.iq[id]?S.iq[id]:[0,0,0,0];for(let s=0;s<4;s++)h[s]+=g[s]||0;S.iq[id]=h;}delete b.inv[id];delete b.iq[id];}
  else if(ty==='F'){S.furnBag.push(...b.furn.filter(q=>q===id));b.furn=b.furn.filter(q=>q!==id);}
  else if(ty==='K'){if(!S.benchBag)S.benchBag=[];S.benchBag.push(...b.bench.filter(q=>q===id));b.bench=b.bench.filter(q=>q!==id);}
  b.keys.splice(i,1);return true;}
// back to the slots they had, where those are free (the rest to the first free slots)
// (a slot holding only something picked up aboard is given back, and that thing moves to a free slot; anything of yours you moved
// there yourself stays, and the returning thing goes to the first free slot instead)
function n9jBagPlace(b,keys){try{syncSlots();}catch(e){}const orig=new Set(b.slots.filter(Boolean)),N=S.bagSize||24;
  for(const k of keys){const si=b.slots.indexOf(k);if(si<0||si>=N)continue;const occ=S.slots[si];if(occ===k||(occ&&orig.has(occ)))continue;
    const cur=S.slots.indexOf(k);if(cur>=0)S.slots[cur]=null;S.slots[si]=k;if(occ){const e=S.slots.findIndex((q,i)=>!q&&i<N);if(e>=0)S.slots[e]=occ;}}
  n9jSync();}
// the hook for later (the baggage car is not built yet): take one thing out of your trunk by day, and the trunk's list
function n9jBagTake(k){const t=n9jTrip(),b=t&&t.bag;if(!b||!n9jBagRestore(b,k))return false;n9jBagPlace(b,[k]);return true;}
function n9jBagList(){const t=n9jTrip(),b=t&&t.bag;if(!b)return [];return b.keys.map(k=>{const ty=k[0],id=k.slice(2);let name=id,n=1;
  try{if(ty==='T')name=id==='rod'?ROD_NAMES[Math.max(0,(S.rod||1)-1)]:toolName(id);else if(ty==='S'){name=SEEDS[id].name+' seeds';n=b.seeds[id];}else if(ty==='P'){name=PRODUCE_NAMES[id]||id;n=b.basket.filter(n9jPick(id)).length;}
    else if(ty==='I'){name=ITEMS[id].name;n=b.inv[id];}else if(ty==='F'){name=FURN[id][0];n=b.furn.filter(q=>q===id).length;}else if(ty==='K'){name=id;n=b.bench.filter(q=>q===id).length;}}catch(e){}return {key:k,name,n};});}
function n9jBaggage(){const L=n9jBagList();openNote(`<p class="date">Your trunk · the baggage car · chalked 7</p><p>${L.length?L.map(x=>x.name+(x.n>1?' ×'+x.n:'')).join(', ')+'.':'Nothing: you travel light.'}</p><p>Emmanuel keeps the baggage car. (The car itself is not built yet; this is what is in your trunk.)</p>`,'Close');}
// stepping down: every checked thing comes back, and the train keeps its own things
function n9jCheckOut(){const t=n9jTrip(),b=t&&t.bag;n9jDropTrain();if(!b)return 0;const ks=b.keys.slice();for(const k of ks)n9jBagRestore(b,k);n9jBagPlace(b,ks);t.bag=null;n9jSync();return ks.length;}
// a save of the trip loaded over a game that had those things in hand: what is checked is not also kept in hand
{const _lg=loadGame;loadGame=function(d){const r=_lg.apply(this,arguments);try{const t=n9jTrip(),b=t&&t.bag;
  if(b){for(const id in b.inv)S.inv[id]=0;for(const id in b.seeds)S.seeds[id]=0;for(const id in b.iq)if(S.iq)delete S.iq[id];n9jSync();}
  else if(!t&&!N9N.on&&N9J_TRAIN.some(k=>S.inv[k]))n9jDropTrain();}catch(e){console.warn('n9j bag load',e);}return r;};}
// ---------------------------------------------------------------- a way aboard from the game (for testing, owner Nov 30): the station
// window at Marrow Halt sells a ticket for the six-day trip, any day. The story's own No. 9 (Chapter Four, rl80Board) is not touched.
const N9J_FARE=60;
{const _st=rl80Station;rl80Station=function(){const r=_st.apply(this,arguments);try{const T=$('noteText');if(!T||$('note').hidden||n9jTrip()||(n9Shared()))return r;
  const p=document.createElement('p');p.style.cssText='text-align:center;margin-top:8px';p.innerHTML=`<button class="btn" id="n9jTicket">Ride the No. 9 (test) · ${N9J_FARE} coins</button>`;T.appendChild(p);
  $('n9jTicket').addEventListener('click',()=>{if(S.coins<N9J_FARE){toast(`A ticket is ${N9J_FARE} coins. You have ${S.coins}.`,2.6);try{SFX.deny();}catch(e){}return;}
    S.coins-=N9J_FARE;try{SFX.coin();}catch(e){}$('noteClose').click();setTimeout(()=>{if(!n9jBoard({}))S.coins+=N9J_FARE;},250);},{once:true});}catch(e){console.warn('n9j ticket',e);}return r;};}
// ---------------------------------------------------------------- the dev entry: ?n9trip=1 boards once the game is in play (a trip in the save resumes instead)
if(N9J.Q.get('n9trip')==='1'){const go=()=>{try{if(S.mode==='play'&&!$('loadScr')&&$('title').hidden&&!N9N.on&&($('note')||{}).hidden!==false){
      setTimeout(()=>{if(S.mode==='play'&&!N9N.on&&!n9jTrip())n9jBoard({d:+N9J.Q.get('n9d')||1,h:+N9J.Q.get('n9h')||6.5});},900);return;}}catch(e){}setTimeout(go,500);};setTimeout(go,1600);}
// aboard, the goal bar is the trip's (it showed the farm's goal, "Sell", in the berth at two in the morning): the farm's waits until
// you step down. By day the trip's own bar takes its place (n9day.js); this covers boarding and the nights.
{const _o=objective;objective=function(){const t=n9jTrip();if(!t)return _o.apply(this,arguments);
  const D=N9TRIPS[t.k]||{},to=(D.dest&&D.dest.at)||'Marrow Halt',nd=(D.days&&D.days.length)||6;
  return [D.title||'The No. 9',t.ph==='board'?`Aboard, bound for ${to}. Your bags go to the baggage car; your berth is in Third.`:`Day ${Math.max(1,t.d|0)} of ${nd} aboard, bound for ${to}. The farm waits until you step down.`,null];};}
window.__n9t={board:o=>n9jBoard(o),trip:()=>n9jTrip(),def:()=>n9jDef(),N9J,N9TRIPS,night:(n,o)=>n9jNightStart(n,o),dawn:()=>n9jDawn(),stepDown:()=>n9jStepDown(),
  readCp:()=>n9jReadCp(),bag:()=>n9jTrip()&&n9jTrip().bag,bagList:()=>n9jBagList(),bagTake:k=>n9jBagTake(k),baggage:()=>n9jBaggage(),use:id=>n9jUse(id),hour:()=>n9jHour(),opt:o=>Object.assign(N9J.opt,o||{})};
