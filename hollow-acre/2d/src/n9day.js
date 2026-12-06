/* ================= N9 journey, slice J1 (n9day.js): a day on the No. 9 (sp/n9plan/no9_journey_6days.txt, sections 2 and 3), in the
   three built cars. Runs only while a trip's day is on (N9J.day, n9trip.js); nothing here touches the built night.
   - The train clock: S.hour is the train's hour by day (06:30 to 22:00), 50 s a game hour (the valley runs 42); menus, talk and
     close-ups pause it as in the valley. ?n9rate=seconds changes it for dev and tests.
   - The timetable (2.1, the parts the three cars hold): the wake bell (Emmanuel walks rear to front with the handbell; the morning
     checkpoint), the buffet at 06:45, Rook's roll call at 07:00 (the missing named on Day 2, and his lie), breakfast for Third at 08:30,
     the tea trolley at 10:30 and 15:30, luncheon (First and Second), the car lamps at 18:00, dinner for Third at 18:00, the curfew bell
     at 21:00 (the buffet shuts), Rook's last walk and the First barrier locked at 21:30, lamps out at 22:00 (the night, n9trip.js).
   - Eating, with the game's own food and energy (econ.js eat(), fear378's fearCalm, the shop sheet): the buffet counter (Hester; tea,
     bun, meat pie, pea soup, the cheese and pickle sandwich that keeps), the tea trolley on its rounds (tea, coffee, biscuits that
     keep, an apple), and the Third sitting in the dining car (breakfast 5 coins, dinner 8). What keeps goes in your bag.
   - The rooms by day: the vestibule doors open, the cabins open to walk into, the curtains back; a simple daylight treatment in code
     until the rooms artist's day relights exist (the windows' night glass shows the country going by, the day's light on the floor;
     the car lamps lit from 18:00).
   - The crew as walking people, made with the game's own character generator (wardrobe378.js's composer, as the town's hired hands
     are): Emmanuel Osei, the porter, and Hester Quay, the trolley and the buffet, each with a portrait cut from their own sheet.
   Placeholder art in spr/lpc/obj/n9t/ (the buffet counter, the trolley, the timetable board, the food icons). ================= */
const N9Y_DIR='spr/lpc/obj/n9t/';
const N9Y={sheets:{},rect:null,rectOn:false,masks:{},sc:null,hud:null,hudT:0,bellT:0,lastNpc:{},imgs:0};
/* (P1 art: the counter with its stools, the trolley and the board hand-drawn at the cars' scale, their floor shadows in the sprite) */
SPR.n9y_buffet={src:N9Y_DIR+'n9t_counter.png',fw:54,fh:54,ax:26,ay:44,foot:[0,0,0,0],lazy:1};
SPR.n9y_trolley={src:N9Y_DIR+'n9t_trolley2.png',fw:40,fh:36,ax:20,ay:32,foot:[0,0,0,0],lazy:1};
SPR.n9y_board={src:N9Y_DIR+'n9t_board2.png',fw:25,fh:24,ax:12,ay:0,foot:[0,0,0,0],lazy:1};
SPR.n9y_boardbg={src:N9Y_DIR+'n9t_board_close.png',fw:176,fh:112,ax:0,ay:0,foot:[0,0,0,0],lazy:1};
/* (P1 art: the crew's own walking sheets at the townsfolk standard, with a ninth clip each: Emmanuel ringing the handbell, Hester
   pushing the trolley; and their HD portraits, 12 faces by day, by lamplight and wet) */
{const CL={walk:{N:[0,9],W:[1,9],S:[2,9],E:[3,9]},run:{N:[4,9],W:[5,9],S:[6,9],E:[7,9]},idle:{N:[8,4],W:[9,4],S:[10,4],E:[11,4]},sit:{N:[25,4],W:[26,4],S:[27,4],E:[28,4]}};
  for(const [id,x] of [['emmanuel','bell'],['hester','push']]){SPR['n9y_p_'+id]={src:N9Y_DIR+'n9t_'+id+'.png',fw:48,fh:64,ax:24,ay:60,foot:[0,0,0,0],lazy:1,clips:Object.assign({[x]:{N:[29,9],W:[30,9],S:[31,9],E:[32,9]}},CL)};
    SPR['n9y_port_'+id]={src:N9Y_DIR+'n9t_port_'+id+'.png',fw:128,fh:128,ax:0,ay:0,foot:[0,0,0,0],lazy:1};}}
// the food (plan 3.2): [name, energy, health, calm, keeps, what it says]; icons are 16 px placeholders
const N9Y_FOOD={tea:['Tea',5,0,4,0,'Strong, sweet, in a thick white cup. It steadies the hands.'],bun:['A bun',15,0,0,0,'Sticky on top, still warm.'],
  pie:['Meat pie',30,5,0,0,'Pepper and gravy. Hester will not say what meat.'],soup:['Pea soup',25,0,6,0,'Thick enough to stand the spoon in.'],
  sandwich:['Cheese and pickle sandwich',20,0,0,1,'Wrapped in paper. It keeps: for later, or for the night.'],coffee:['Coffee',10,0,3,0,'Black and bitter, from the trolley urn.'],
  biscuits:['Biscuits',8,0,0,1,'A twist of paper, four biscuits. They keep.'],apple:['An apple',10,0,0,0,'From the trolley basket.'],
  breakfast:['Breakfast, Third sitting',45,10,0,0,'Porridge, kippers, eggs and bread.'],stew:['Dinner, Third sitting',60,20,10,0,'Bastien’s stew and the No. 9 bread.']};
for(const k in N9Y_FOOD){SPR['icon_n9y_'+k]={src:N9Y_DIR+'n9t_i_'+k+'.png',fw:16,fh:16,ax:8,ay:8,foot:[0,0,0,0],lazy:1};
  SPR['icon32_n9y_'+k]={src:N9Y_DIR+'icon32_n9y_'+k+'.png',fw:32,fh:32,ax:16,ay:16,foot:[0,0,0,0],lazy:1};   /* (P1 art: the food in the icon32 set; the 16 px ones stay as the fallback) */
  if(k!=='breakfast'&&k!=='stew')ITEMS['n9y_'+k]={name:N9Y_FOOD[k][0],food:[N9Y_FOOD[k][1],N9Y_FOOD[k][2]],desc:N9Y_FOOD[k][5]+(N9Y_FOOD[k][3]?' Calming.':''),icon:'n9y_'+k};}   /* what you buy is an ordinary food item: eaten from the toolbar or the backpack */
// eating one the game's own way (the toolbar's second tap, the backpack's Eat) also calms you, for the hot ones
{const _eat=eat;eat=function(e,h,name){const r=_eat.apply(this,arguments);try{for(const k in N9Y_FOOD){const f=N9Y_FOOD[k];if(f[3]&&f[0]===name&&k!=='stew'){fearCalm(f[3],'food');break;}}}catch(err){}return r;};}
function n9yLoad(){if(N9Y.imgs)return;N9Y.imgs=1;for(const k in SPR){if(!/^n9y_|^icon_n9y_|^icon32_n9y_/.test(k))continue;const src=SPR[k].src;if(IMG[src])continue;
  const im=new Image();im.onload=()=>{IMG[src]=im;};im.src=(typeof PACK!=='undefined'&&PACK[src])||(src+'?b='+BUILD_ID);}}
const n9yOn=()=>N9J.day&&!!n9jTrip();
const n9yIn=k=>()=>n9yOn()&&S.room===k&&S.mode==='play';
// ---------------------------------------------------------------- where things are (room-local tiles)
const N9Y_AT={counter:{room:'n9n_third',x:2.3,z:1.45},hester:{x:2.3,z:.9},park:{room:'n9n_third',x:.9,z:2.45},
  boards:[['n9n_third',.95],['n9n_sleeper',.95],['n9n_dining',.95]],tables:[3.4,7.4,11.4]};
// the counter is solid only while a trip is on (the built night without a trip is exactly as it was)
{const _bi=buildInteriors;buildInteriors=function(){_bi.apply(this,arguments);try{if(!N9Y.rect){N9Y.rect={x0:-9999,z0:-9999,x1:-9999,z1:-9999};rects.push(N9Y.rect);}}catch(e){}};}
function n9yRect(on){const r=N9Y.rect;if(!r)return;N9Y.rectOn=on;const R=n9nR(N9Y_AT.counter.room);
  if(on){const c=N9Y_AT.counter;r.x0=R.ox+c.x-.66;r.x1=R.ox+c.x+.66;r.z0=R.oz+c.z-.36;r.z1=R.oz+c.z;}else{r.x0=r.x1=r.z0=r.z1=-9999;}try{CGRID.dirty=true;}catch(e){}}
// ---------------------------------------------------------------- the timetable (plan 2.1), a standard day; the day's own changes are in N9TRIPS
const N9Y_SIT={bk:[8.5,9.25,5,'breakfast'],dn:[18,18.75,8,'stew']};
const N9Y_SHOW=[[6.5,'Wake bell'],[6.75,'Buffet opens'],[7,'Roll call'],[8.5,'Breakfast, Third sitting'],[10.5,'Tea trolley'],[12.5,'Luncheon (First, Second)'],
  [15.5,'Tea trolley'],[18,'Dinner, Third sitting'],[21,'Curfew bell'],[21.5,'Last walk'],[22,'Lamps out']];
const N9Y_TT=[
  {h:6.5,id:'wake',fn(t){const dd=n9jDayDef(t.d);toast('A handbell comes down the coach from the rear: Emmanuel the porter, ringing the morning in. “Six thirty! Wake up, wake up!”',4.2);
    n9Cap('A handbell, coming down the train');if(dd&&dd.built)setTimeout(()=>{if(n9yOn())n9jCheckpoint({ph:'day',d:t.d,h:S.hour});},400);}},
  {h:6.75,id:'buffet',fn(){if(S.room==='n9n_third')toast('Hester Quay rolls the shutter up on the buffet. The urn ticks as it heats.',3);}},
  {h:7,id:'roll',fn(t){const dd=n9jDayDef(t.d);if(dd&&dd.roll){toast(dd.roll,6.4,!!dd.missing);n9Cap('The conductor’s punch, clicking down the car');try{SFX.click&&SFX.click();}catch(e){}}}},
  {h:7.5,id:'tour',day:d=>{const dd=n9jDayDef(d);return !!(dd&&dd.tour);},fn(){toast('Emmanuel stops at your berth. “Timetable’s on the board at the end of every car. Buffet is Hester’s, back of this coach. Dining car two cars up: Third sits at half past eight and at six.” He lowers his voice. “Berth four has a false back. If they ever come, that’s the one to take.”',8);}},
  {h:8,id:'dine8',day:d=>{const dd=n9jDayDef(d);return !!(dd&&dd.diningShutTo);},fn(){if(n9nCar(S.room)==='n9n_dining'||S.room==='n9n_sleeper')toast('The dining car door is unbolted. The floor at the kitchen end is still wet, and smells of carbolic.',3.6);}},
  {h:8.5,id:'bk',fn(){toast('A gong in the dining car: breakfast, Third sitting, until a quarter past nine.',3.4);}},
  {h:10.5,id:'trol1',fn(){toast('“Trolley!” Hester’s tea trolley comes rattling up the coach: tea, coffee, biscuits.',3.2);}},
  {h:12.5,id:'lunch',fn(){toast('The luncheon gong, for First and Second. Third has the buffet.',2.8);}},
  {h:15.5,id:'trol2',fn(){toast('“Trolley!” Afternoon tea comes up the coach on Hester’s trolley.',3);}},
  {h:18,id:'lamps',fn(){toast('Emmanuel goes down the car with a taper. One after another the car lamps are lit.',3.2);}},
  {h:18,id:'dn',fn(){toast('The dinner gong: Third sitting, six o’clock, in the dining car.',3);}},
  {h:21,id:'curfew',fn(){toast('“Lamps out in one hour!” Emmanuel comes down the train with the handbell. At the back of the coach Hester pulls the shutter down on the buffet.',5);n9Cap('The curfew bell');}},
  {h:21.5,id:'last',fn(){toast('Conductor Rook’s last walk. “Berths, please, ladies and gentlemen.” In the sleeper the First-class barrier is locked for the night.',4.6);}},
  {h:22,id:'out',fn(t){n9jNightStart(t.d);return 'stop';}}];
function n9yTimetable(t){for(const ev of N9Y_TT){if(t.fired[ev.id]||S.hour<ev.h)continue;if(ev.day&&!ev.day(t.d)){t.fired[ev.id]=1;continue;}t.fired[ev.id]=1;
    let r;try{r=ev.fn(t);}catch(e){console.warn('n9y tt',ev.id,e);}if(r==='stop'||!N9J.day)return;
    const dd=n9jDayDef(t.d);if(dd&&!dd.built&&ev.id==='wake')return;}}
// ---------------------------------------------------------------- the crew: who is where, by the train's clock
// track position u: 0 to 51 along the three cars (17 tiles of each car's floor, its local x = 0.5 + u - 17 x car)
const N9Y_CARS=['n9n_third','n9n_sleeper','n9n_dining'];
const n9yU=u=>{const c=Math.max(0,Math.min(2,Math.floor(u/17)));return {room:N9Y_CARS[c],x:.5+u-17*c};};
// a path: [[u, z, dwell, face]]; f in 0..1 over its length (a dwell counts as that many tiles walked). Gives the place, the facing,
// whether it is walking, the index of the point it is at or leaving, and the path's length in tiles (for the walking speed)
function n9yPathLen(pts){let tot=0;for(let i=0;i<pts.length;i++){tot+=pts[i][2]||0;if(i<pts.length-1)tot+=Math.hypot(pts[i+1][0]-pts[i][0],pts[i+1][1]-pts[i][1]);}return tot;}
function n9yPath(pts,f){const tot=n9yPathLen(pts);if(pts.length===1||tot<=0){const p=pts[0];return {u:p[0],z:p[1],dir:p[3]||'S',mv:0,i:0,tot:0};}
  let a=clamp(f,0,1)*tot,last='S';
  for(let i=0;i<pts.length;i++){const p=pts[i],dw=p[2]||0;if(a<=dw)return {u:p[0],z:p[1],dir:p[3]||last,mv:0,i,tot};a-=dw;if(i===pts.length-1)break;
    const q=pts[i+1],du=q[0]-p[0],dz=q[1]-p[1],l=Math.hypot(du,dz);last=Math.abs(du)>=Math.abs(dz)?(du>0?'E':'W'):(dz>0?'S':'N');
    if(a<=l){const k=l?a/l:1;return {u:p[0]+du*k,z:p[1]+dz*k,dir:last,mv:l>0?1:0,i,tot};}a-=l;}
  const p=pts[pts.length-1];return {u:p[0],z:p[1],dir:p[3]||last,mv:0,i:pts.length-1,tot};}
const N9Y_CTR=[1.8,.9,0,'S'];   // Hester behind the counter (P1: at .9 the new counter hides her to the hip)
const N9Y_ROUND=[[1.8,.9],[2.75,.9],[2.75,1.9],[.45,2.3,2,'E'],[7.5,1.9,6,'S'],[21.0,1.9,6,'S'],[24.7,1.9,3,'W'],[21.0,1.9,2],[7.5,1.9,2],[.45,2.3,2,'E'],[2.75,1.9],[2.75,.9],[1.8,.9,0,'S']];
const N9Y_NPC={
  emmanuel:{name:'Emmanuel Osei',role:'The porter',look:{style:'crop',outfit:'jacket',pattern:'',hat:'flatcap',hair:'#14100e',skin:'#5e3a26',eye:'#1a1418',shirt:'#2e3a52',pants:'#2a2a30',shoes:'#1e1a18',hatColor:'#2a2a2e',extra:'#b89050'},
    plan:[[0,6.5,[[.1,1.9,0,'E']]],[6.5,7.25,[[.1,1.9],[50.5,1.9]],'bell'],[7.25,8,[[50.5,1.9],[12.3,1.75,0,'N']]],[8,9,[[12.3,1.75,0,'N']]],
      [9,9.3,[[12.3,1.75],[20.8,1.85],[20.8,1.3,0,'N']]],[9.3,11,[[20.8,1.3,0,'N']]],[11,11.35,[[20.8,1.3],[20.8,1.9],[15.6,1.9],[15.6,1.45,0,'W']]],[11.35,20.6,[[15.6,1.45,0,'W']]],
      [20.6,21,[[15.6,1.45],[15.6,1.9],[.1,1.9,0,'E']]],[21,21.75,[[.1,1.9],[50.5,1.9]],'bell'],[21.75,24,[[50.5,1.9,0,'W']]]]},
  hester:{name:'Hester Quay',role:'The tea trolley and the buffet',look:{style:'bun',outfit:'cardigan',pattern:'',glasses:'round',hair:'#a8a49c',skin:'#f2cfb0',shirt:'#3a5a4a',pants:'#3a2e2a',shoes:'#3a2618',acc:'#e8e8f0'},
    plan:[[0,10.5,[N9Y_CTR]],[10.5,11.6,N9Y_ROUND,'trolley'],[11.6,15.5,[N9Y_CTR]],[15.5,16.6,N9Y_ROUND,'trolley'],[16.6,24,[N9Y_CTR]]]}};
// where one of the crew is now: {room, x, z (room-local), dir, mv (walking), what ('bell' | 'trolley'), i (point), rate (tiles a second)}
function n9yWhere(id,h){const N=N9Y_NPC[id];for(const [h0,h1,pts,what] of N.plan){if(h<h0||h>=h1)continue;const p=n9yPath(pts,(h-h0)/(h1-h0));const c=n9yU(p.u);
    return {room:c.room,x:c.x,z:p.z,dir:p.dir,mv:!!p.mv,what:what||null,u:p.u,i:p.i,rate:p.tot/Math.max(.01,(h1-h0)*N9J.opt.rate)};}
  return null;}
// the trolley: in front of Hester from the moment she takes it at the back of the coach until she leaves it there again
function n9yTrolley(h){const w=n9yWhere('hester',h);if(w&&w.what==='trolley'&&w.i>=3&&w.i<9){const f=w.dir==='W'?-.9:.9;const c=n9yU(w.u+f);return {room:c.room,x:c.x,z:w.z+.02,dir:w.dir==='W'?'W':'E',live:true};}
  return {room:N9Y_AT.park.room,x:N9Y_AT.park.x,z:N9Y_AT.park.z,dir:'E',live:false};}
// their sheets, from the player generator's parts (wardrobe378.js's st30Sheet, for the town's hired hands, does the same)
function n9ySheet(id){const N=N9Y_NPC[id];const key='n9y_p_'+id;if(SPR[key])return key;if(typeof wdMigrate!=='function'||!SPR.farmer)return null;
  try{const w=wdMigrate(Object.assign({},LOOK_DEF,N.look));const need=wdNeed(w,['']);
    if(need.length){if(!N.asked&&typeof loadImages==='function'){N.asked=1;loadImages(need).then(()=>{N.asked=0;for(const s of need)if(!(IMG[s]&&IMG[s].width))WD.tried.add(s);});}return null;}
    IMG['mem:'+key]=wdSheets(w,[''])[''].c;SPR[key]=Object.assign({},SPR.farmer,{src:'mem:'+key});N.port=null;return key;}catch(e){return null;}}
// a portrait cut from their own sheet (the standing frame, facing you, the head and shoulders, at 4x): a placeholder for an HD portrait
/* (P1 art) the crew's HD portraits: the neutral face, by day, or lamplit from the evening's lamps on (row 1 of the sheet) */
function n9yPortraitHD(id){const m=SPR['n9y_port_'+id],im=m&&IMG[m.src];if(!im||!im.width)return null;const v=(S.hour>=18||S.hour<6)?1:0,N=N9Y_NPC[id];N.portHD=N.portHD||{};if(N.portHD[v])return N.portHD[v];
  const c=document.createElement('canvas');c.width=128;c.height=128;const g=c.getContext('2d');g.imageSmoothingEnabled=false;
  const gr=g.createLinearGradient(0,0,0,128);gr.addColorStop(0,'#d9a868');gr.addColorStop(1,'#b8814a');g.fillStyle=gr;g.fillRect(0,0,128,128);
  g.drawImage(im,0,v*128,128,128,0,0,128,128);return N.portHD[v]=c.toDataURL();}
function n9yPortrait(id){const hd=n9yPortraitHD(id);if(hd)return hd;const N=N9Y_NPC[id];if(N.port)return N.port;const key=n9ySheet(id);if(!key)return null;const im=IMG[SPR[key].src];if(!im)return null;
  const m=SPR[key],fw=m.fw||48,fh=m.fh||64,r=((m.clips&&m.clips.idle&&m.clips.idle.S)||[10])[0];
  // the standing frame facing you: find the top of the head and the middle of the figure in its own pixels
  const f=document.createElement('canvas');f.width=fw;f.height=fh;const fg=f.getContext('2d');fg.drawImage(im,0,r*fh,fw,fh,0,0,fw,fh);const d=fg.getImageData(0,0,fw,fh).data;
  let y0=-1,x0=fw,x1=-1;for(let y=0;y<fh;y++)for(let x=0;x<fw;x++)if(d[(y*fw+x)*4+3]){if(y0<0)y0=y;if(y<y0+22){x0=Math.min(x0,x);x1=Math.max(x1,x);}}if(y0<0)return null;
  const cx=Math.round((x0+x1)/2),sx0=Math.max(0,Math.min(fw-32,cx-16)),sy0=Math.max(0,y0-3);
  const c=document.createElement('canvas');c.width=128;c.height=128;const g=c.getContext('2d');g.imageSmoothingEnabled=false;
  const gr=g.createLinearGradient(0,0,0,128);gr.addColorStop(0,'#d9a868');gr.addColorStop(1,'#b8814a');g.fillStyle=gr;g.fillRect(0,0,128,128);
  g.drawImage(f,sx0,sy0,32,32,0,0,128,128);N.port=c.toDataURL();return N.port;}
// ---------------------------------------------------------------- talk (a plain note with their portrait; the friendship beats are J4's)
const N9Y_LINES={
  emmanuel(d,h){if(h>=21)return '“Bell’s gone. Your berth, please, and the curtain drawn. I mean it kindly.”';
    if(d===1&&h<8)return '“Morning. Emmanuel Osei, porter. Anything you need, you ring for me, or you shout. I am never far.”';
    if(d===1&&h<12)return '“The timetable is on the board at the end of every car. Read it twice.” He lowers his voice. “And berth four has a false back. If they ever come, that’s the one to take.”';
    if(d===1)return '“Doors bolted at half past nine, lamps out at ten. Be in your berth by then. Eat something first: the night is long on this train.”';
    if(h<12)return '“Mr Gedge? Set down at a halt for the doctor, the conductor says.” He looks at the floor. “Then that is what happened.”';
    return '“If you hear knocking tonight, you do not answer it. Not even if it is my voice.”';},
  hester(d,h){if(h>=21)return '“Shut, love. Go on to bed, and don’t you come out for anything.”';
    if(h<6.75)return '“Not yet. The urn’s cold. Quarter to seven.”';
    if(d===1)return h<12?'“Tea’s a penny, buns are two. Don’t touch the urn, it bites.”':'“I rode this line once before, when I was younger than you are. Never mind that. Have a bun.”';
    return h<12?'“The guard took his tea black, three sugars. Nobody’s asked me for black this morning.”':'“Somebody sat up all night in the second compartment. You can always tell, by the eyes.”';}};
function n9yTalk(id){const t=n9jTrip();if(!t)return;const N=N9Y_NPC[id],pt=n9yPortrait(id),line=N9Y_LINES[id](t.d,S.hour);
  openNote(`<div style="float:right;margin:0 0 8px 14px;display:flex;flex-direction:column;align-items:center;gap:4px">${pt?`<img src="${pt}" alt="" style="width:112px;height:112px;image-rendering:pixelated;box-shadow:inset 0 0 0 3px #5a3418,0 0 0 2px #1a0e06">`:''}<div style="font-size:12px;color:#f4e6c8;background:#3a2414;padding:2px 8px">${N.name}</div></div><p class="date">${N.role}</p><p>${line}</p>`,'Goodbye');}
// ---------------------------------------------------------------- eating: the buffet, the trolley, the Third sitting
function n9yEat(k){const f=N9Y_FOOD[k];if(!f)return;addInv('n9y_'+k,1);toast(`${f[0]}, in your bag${f[4]?'. It keeps':''}. Tap it twice on your toolbar to eat it.`,2.4);try{syncSlots();renderHotbar();}catch(e){}}
const n9yRow=(k,price,can)=>{const f=N9Y_FOOD[k];return {k:f[4]?'n9y_'+k:'n9y_'+k,name:f[0],desc:`${f[5]} +${f[1]} energy${f[2]?`, +${f[2]} health`:''}${f[3]?', calming':''}.`,price,can:can!==false,buy(){n9yEat(k);}};};
vendors.n9ybuffet={name:'The buffet',sub:'Hester Quay, behind the counter: “Tea’s a penny. Don’t touch the urn, it bites.”',
  rows:()=>[n9yRow('tea',1),n9yRow('bun',2),n9yRow('pie',4),n9yRow('soup',3),n9yRow('sandwich',3)]};
vendors.n9ytrolley={name:'The tea trolley',sub:'Hester’s trolley: the urn, the cups rattling in their saucers, the biscuit tin.',
  rows:()=>[n9yRow('tea',1),n9yRow('coffee',2),n9yRow('biscuits',1),n9yRow('apple',1)]};
const n9yBuffetOpen=h=>{const w=n9yWhere('hester',h);return h>=6.75&&h<21&&!(w&&w.what==='trolley');};
function n9yBuffet(){const h=S.hour;if(h>=21||h<6.75){toast(h<6.75?'The shutter is down. A card on it: OPEN 6.45.':'The shutter is down for the night.',2.6);SFX.deny&&SFX.deny();return;}
  if(!n9yBuffetOpen(h)){toast('A card on the counter: BACK FROM THE TROLLEY SHORTLY. H. Q.',2.8);SFX.deny&&SFX.deny();return;}openShop('n9ybuffet');}
function n9ySitting(){const t=n9jTrip();if(!t)return;const h=S.hour,dd=n9jDayDef(t.d)||{};
  const [id,s]=Object.entries(N9Y_SIT).find(([k,v])=>h>=v[0]-.25&&h<v[1])||[];
  if(!id){toast(h>=12.5&&h<14?'Luncheon is for First and Second. A waiter steers you back toward the buffet.':'Not your sitting. Third class breakfasts at half past eight and dines at six.',3);SFX.deny&&SFX.deny();return;}
  if(h<s[0]){toast('The tables are laid but the sitting has not begun. Half past eight for breakfast, six for dinner.',2.8);return;}
  if(t.ate[id]===t.d){toast('You have already eaten at this sitting.',2);return;}
  if(S.coins<s[2]){toast(`The Third sitting is ${s[2]} coins. You have ${S.coins}.`,2.6);SFX.deny&&SFX.deny();return;}
  S.coins-=s[2];SFX.coin&&SFX.coin();t.ate[id]=t.d;if(id==='dn')t.fed=t.d;   /* Fed is J2's (half the running at night) */
  S.mode='trans';fade(1);const f=N9Y_FOOD[s[3]];
  toast(id==='bk'?(t.d>=2?'Breakfast at a Third table. Half the places are empty. Nobody mentions it.':'Breakfast at a Third table, with a retired brakeman and a young woman from the telegraph office. The kippers are good.'):
    (t.d>=2?'Dinner. The car is quiet; the knives sound loud. Outside the window the plains go dark.':'Dinner for Third, at six. Bastien’s stew, and the No. 9 bread. Outside, the gorge goes by in the last of the light.'),3.6);
  setTimeout(()=>{S.hour=Math.min(21.9,S.hour+.4);eat(f[1],f[2],f[0]);if(f[3])try{fearCalm(f[3],'dinner');}catch(e){}fade(0);S.mode='play';},1700);}
// ---------------------------------------------------------------- the timetable board, in close-up (placeholder: drawn in code)
/* (P1 art) the drawn board: the moulding, the paper, the head band, the pins, the porter's plate and the pencil note (its own line
   under LAMPS OUT); the printed lines go on it a few pixels tighter than before to leave the note its room */
function n9yBoardCvArt(t,dd,bg){return st37Cv(176,112,(P,g)=>{g.drawImage(bg,0,0);n9Text(P,12,9,'MARROW & NORTHERN  THE NO. 9','#f0dfb4');
  n9Text(P,12,19,('DAY '+t.d+'  '+(dd.name||'')).toUpperCase().replace(/[^A-Z0-9 .&-]/g,''),'#6a2a2a');P(12,26,152,1,'#b8a888');
  const rows=[['6.30','WAKE BELL'],['6.45','BUFFET OPENS'],['7.00','ROLL CALL'],['8.30','BREAKFAST  THIRD SITTING'],['10.30','TEA TROLLEY'],['12.30','LUNCHEON  FIRST AND SECOND'],
    ['3.30','TEA TROLLEY'],['6.00','DINNER  THIRD SITTING'],['9.00','CURFEW BELL'],['9.30','DOORS BOLTED'],['10.00','LAMPS OUT']];
  rows.forEach(([a,b],i)=>{const y=29+i*6;n9Text(P,14+(a.length<5?4:0),y,a,'#3a2618');n9Text(P,40,y,b,i===rows.length-1?'#8a2020':'#3a2618');});
  n9Text(P,133,90,'E. O.','#5a3a18');});}
function n9yBoardCv(){const t=n9jTrip()||{d:1},dd=n9jDayDef(t.d)||{name:''};const bg=IMG[SPR.n9y_boardbg.src];if(bg&&bg.width)return n9yBoardCvArt(t,dd,bg);return st37Cv(176,112,(P,g)=>{P(0,0,176,112,'#2a1610');P(4,4,168,104,'#5a2a1c');P(7,7,162,98,'#e8e0cc');P(7,7,162,1,'#fff6e0');
  P(7,7,162,12,'#6a2a2a');n9Text(P,12,10,'MARROW & NORTHERN  THE NO. 9','#f0dfb4');
  n9Text(P,12,23,('DAY '+t.d+'  '+(dd.name||'')).toUpperCase().replace(/[^A-Z0-9 .&-]/g,''),'#6a2a2a');P(12,30,152,1,'#b8a888');
  const rows=[['6.30','WAKE BELL'],['6.45','BUFFET OPENS'],['7.00','ROLL CALL'],['8.30','BREAKFAST  THIRD SITTING'],['10.30','TEA TROLLEY'],['12.30','LUNCHEON  FIRST AND SECOND'],
    ['3.30','TEA TROLLEY'],['6.00','DINNER  THIRD SITTING'],['9.00','CURFEW BELL'],['9.30','DOORS BOLTED'],['10.00','LAMPS OUT']];
  rows.forEach(([a,b],i)=>{const y=34+i*6.4|0;n9Text(P,14+(a.length<5?4:0),y,a,'#3a2618');n9Text(P,40,y,b,i===rows.length-1?'#8a2020':'#3a2618');});
  P(130,92,34,9,'#cca450');P(131,93,32,7,'#e8cc78');n9Text(P,133,94,'E. O.','#5a3a18');});}
function n9yBoard(){const t=n9jTrip();if(!t)return;sgtOpen({x:P.x,z:P.z},n9yBoardCv(),'The timetable, in the porter’s copperplate. Under LAMPS OUT someone has written, in pencil, and underlined it twice: means lamps out.',{},null);}
// ---------------------------------------------------------------- the things you can use by day
try{
  interact.push({x:n9nR(N9Y_AT.counter.room).ox+N9Y_AT.counter.x,z:n9nR(N9Y_AT.counter.room).oz+N9Y_AT.counter.z+.35,r:1.0,on:n9yIn('n9n_third'),
    label:()=>n9yBuffetOpen(S.hour)?'Buffet':'Buffet (shut)',ok:()=>true,act(){n9yBuffet();}});
  for(const [room,x] of N9Y_AT.boards)interact.push({x:n9nR(room).ox+x,z:n9nR(room).oz+.75,r:.85,on:n9yIn(room),label:()=>'Timetable',ok:()=>true,act(){n9yBoard();}});
  for(const x of N9Y_AT.tables)interact.push({x:n9nR('n9n_dining').ox+x,z:n9nR('n9n_dining').oz+1.65,r:1.0,on:n9yIn('n9n_dining'),
    label:()=>{const h=S.hour;for(const k in N9Y_SIT){const s=N9Y_SIT[k];if(h>=s[0]&&h<s[1])return (k==='bk'?'Breakfast':'Dinner')+', Third sitting';}return 'Table';},ok:()=>true,act(){n9ySitting();}});
  for(const id in N9N_CAB){const D=N9N.doors[id],k=N9N_CAB[id][0];
    interact.push({x:n9nR('n9n_sleeper').ox+D.x,z:n9nR('n9n_sleeper').oz+.75,r:.95,on:n9yIn('n9n_sleeper'),label:()=>(/F/.test(id)?'First-class cabin ':'Cabin ')+k.slice(5),ok:()=>true,act(){
      D.open=true;D.ajar=0;D.t=2.2;n9nGo(k,2.0,1.45,'N');}});}
  // the crew and the trolley walk about: their buttons follow them
  for(const id in N9Y_NPC){const it={x:0,z:0,r:.95,dyn:true,n9y:id,on:()=>{const w=N9Y.lastNpc[id];return n9yOn()&&S.mode==='play'&&!!w&&w.room===S.room&&!!n9ySheet(id);},
    label:()=>'Talk to '+N9Y_NPC[id].name.split(' ')[0],ok:()=>true,act(){n9yTalk(id);}};interact.push(it);N9Y_NPC[id].it=it;}
  // the barrier after half past nine, with the guard's keys or the First-class key in your inventory
  {const D=N9N.doors['S.B'];interact.push({x:n9nR('n9n_sleeper').ox+D.x,z:n9nR('n9n_sleeper').oz+1.5,r:1.0,on:()=>n9yIn('n9n_sleeper')()&&D.locked&&(inv('n9_firstkey')>0||inv('n9_keys')>0),label:()=>'Unlock the barrier',ok:()=>true,act(){n9jUse(inv('n9_firstkey')>0?'n9_firstkey':'n9_keys');}});}
  N9Y.trolleyIt={x:0,z:0,r:1.1,dyn:true,on:()=>{const w=N9Y.trol;return n9yOn()&&S.mode==='play'&&!!w&&w.live&&w.room===S.room;},label:()=>'Tea trolley',ok:()=>true,act(){openShop('n9ytrolley');}};interact.push(N9Y.trolleyIt);
}catch(e){console.warn('n9y interact',e);}
// ---------------------------------------------------------------- the rooms by day
function n9yEnter(o){o=o||{};n9yLoad();for(const id in N9Y_NPC)n9ySheet(id);n9yRooms();n9yRect(true);n9yHud(true);n9yTick(0);}
function n9yLeave(){n9yHud(false);if(!n9jTrip())n9yRect(false);}
function n9yRooms(){const h=S.hour;for(const id in N9N.doors){const D=N9N.doors[id];
    if(D.kind==='part'&&D.chained){D.open=false;D.bolted=true;D.locked=true;try{n9nDoorRect(D);}catch(e){}continue;}   /* the observation car's rear door stays chained */
    if(D.kind==='part'){D.bolted=false;D.broken=false;D.locked=false;D.open=true;if(D.barrier){D.locked=h>=21.5||h<6.5;D.open=!D.locked;}try{n9nDoorRect(D);}catch(e){}}
    else{D.open=false;D.ajar=0;D.t=0;D.bolted=false;D.broken=false;}}
  for(const id in N9N.spots){const s=N9N.spots[id];s.shut=0;s.open=0;}for(const id in N9N.lamps)N9N.lamps[id].lit=0;N9N.hid=null;N9N.gore=[];N9N.steam=[];}
function n9yBarrier(h){const D=N9N.doors['S.B'];if(!D)return;const t=n9jTrip();const want=(h>=21.5||h<6.5)&&!(t&&t.keyOpen===t.d);if(D.locked===want)return;   /* (unlocked with the guard's keys: it stays open) */D.locked=want;D.open=!want;D.bolted=false;try{n9nDoorRect(D);}catch(e){}
  if(want&&S.room==='n9n_sleeper'){try{SFX.click&&SFX.click();}catch(e){}}}
const N9Y_NEXT={n9n_obs:[null,'n9n_third'],n9n_third:['n9n_obs','n9n_sleeper'],n9n_sleeper:['n9n_third','n9n_dining'],n9n_dining:['n9n_sleeper','n9n_lounge'],n9n_lounge:['n9n_dining',null]};   /* batch A1: the observation car behind the Third coach, the lounge beyond the dining car */
N9Y.endT=0;
function n9yTick(dt){const t=n9jTrip();if(!t)return;const h=S.hour;N9Y.endT=Math.max(0,N9Y.endT-dt);
  n9yBarrier(h);
  for(const id in N9N.doors){const D=N9N.doors[id];if(D.kind==='cabin'&&D.open&&D.t>0){D.t-=dt;if(D.t<=0)D.open=false;}}
  // the crew, and the bell
  for(const id in N9Y_NPC){const w=n9yWhere(id,h);N9Y.lastNpc[id]=w;const it=N9Y_NPC[id].it;if(w&&it){const R=n9nR(w.room);it.x=R.ox+w.x;it.z=R.oz+w.z;}}
  const tr=N9Y.trol=n9yTrolley(h);if(N9Y.trolleyIt){const R=n9nR(tr.room);N9Y.trolleyIt.x=R.ox+tr.x;N9Y.trolleyIt.z=R.oz+tr.z+.3;}
  const em=N9Y.lastNpc.emmanuel;if(em&&em.what==='bell'&&dt>0){N9Y.bellT-=dt;if(N9Y.bellT<=0){N9Y.bellT=1.05;const near=em.room===S.room?1:n9nCar(em.room)===n9nCar(S.room)?.5:Math.abs(N9Y_CARS.indexOf(em.room)-N9Y_CARS.indexOf(n9nCar(S.room)))===1?.25:0;
    if(near){const p=em.room===S.room?clamp((n9nR(em.room).ox+em.x-P.x)/8,-1,1):0;try{A.tone(1175,.42,'triangle',.06*near,{verb:true,pan:p});A.tone(1568,.3,'sine',.03*near,{delay:.04,verb:true,pan:p});A.tone(1175,.3,'triangle',.04*near,{delay:.5,verb:true,pan:p});}catch(e){}}}}
  if(S.mode!=='play'||!n9nIs(S.room))return;
  // the gangways (walk into the outer end of a vestibule), as by night
  const k=S.room,R=n9nR(k);if(!R)return;const lx=P.x-R.ox,lz=P.z-R.oz,nx=N9Y_NEXT[k];
  if(nx){if(lx<.5&&lz>.5&&lz<2.6){if(nx[0])n9nGo(nx[0],17.3,lz,'W');else if(!N9Y.endT){N9Y.endT=4;toast('The end door is locked. Through its glass the observation car is shut up, its blinds down.',3.2);}}
    else if(lx>R.w-.5&&lz>.5&&lz<2.6){const dd=n9jDayDef(t.d);
      if(nx[1]==='n9n_dining'&&dd&&dd.diningShutTo&&h<dd.diningShutTo){if(!N9Y.endT){N9Y.endT=4;toast('The dining car door is shut. Through the glass Winifred the maid is on her knees with a bucket at the kitchen end. “Not till eight, love. Cleaning.”',4.2);}P.x=R.ox+R.w-.6;}
      else if(nx[1])n9nGo(nx[1],.7,lz,'E');else if(!N9Y.endT){N9Y.endT=4;toast('The kitchen car’s door. STAFF ONLY. Behind it, pans, and Bastien swearing in French.',3.2);}}}
  // a shut vestibule door (the barrier, after half past nine)
  for(const id in N9N.doors){const D=N9N.doors[id];if(D.room!==k||D.kind!=='part'||D.open)continue;
    if(Math.abs(lx-D.x)<.46&&lz>.5&&lz<2.5&&((P.fx>.3&&lx<D.x)||(P.fx<-.3&&lx>D.x))&&P.spd>0){if(D.locked){if(!N9Y.endT){N9Y.endT=3;toast(D.chained?'Chained shut, a padlock on the chain. Something has scratched the inside of it.':'Locked for the night. FIRST CLASS PASSENGERS ONLY.',2.6);SFX.deny&&SFX.deny();}}else{D.open=true;try{n9nDoorRect(D);}catch(e){}}}}}
// each frame of a day aboard: the train's clock, your lantern kept shut in your bag, the timetable, the crew
{const _u=update;update=function(dt){const on=n9yOn();const h0=S.hour,f0=S.fuel;_u.apply(this,arguments);
  const want=!!n9jTrip();if(want!==N9Y.rectOn)n9yRect(want);
  if(!on||!N9J.day)return;const t=n9jTrip();if(!t)return;
  S.fuel=f0;S.hour=Math.min(22,h0+dt/Math.max(.05,N9J.opt.rate));
  n9yTimetable(t);if(!N9J.day)return;n9yTick(dt);n9yHudTick();};}
// by day aboard your lantern is put away (the car lamps are lit in the evening)
{const _lp=liPowered;liPowered=function(){if(n9yOn()&&n9nIs(S.room))return false;return _lp.apply(this,arguments);};}
// leaving a cabin by its door puts you in the corridor in front of it (by night n9nrooms.js does this)
{const _lr=leaveRoom;leaveRoom=function(){if(n9yOn()&&/^n9n_c[SF]/.test(S.room||'')){const id='C_'+S.room.slice(5),D=N9N.doors[id];if(D){D.open=true;D.t=2.2;n9nGo('n9n_sleeper',D.x,1.05,'S');}return;}
  return _lr.apply(this,arguments);};}
// ---------------------------------------------------------------- drawing by day: the cars' doors and curtains (as by night), the crew, the props
function n9yDrawNpc(id,w,t){const key=n9ySheet(id);if(!key)return;const R=n9nR(w.room),X=Math.round(sx(R.ox+w.x)),Y=Math.round(sz(R.oz+w.z));
  ctx2.fillStyle='rgba(20,12,10,.35)';ctx2.fillRect(X-8,Y,16,2);ctx2.fillRect(X-6,Y+2,12,1);
  const spd=w.rate||1.2,fr=w.mv?1+Math.floor(t*9*Math.min(2.4,Math.max(.6,spd/1.3)))%8:Math.floor(t*3)%4;
  /* (P1 art) the crew's own clips: Emmanuel walks ringing the handbell (it is in his sheet), Hester pushes the trolley while it rolls */
  const m=SPR[key],cl=w.mv&&w.what==='bell'&&m.clips&&m.clips.bell?'bell':w.mv&&w.what==='trolley'&&N9Y.trol&&N9Y.trol.live&&m.clips&&m.clips.push?'push':w.mv?'walk':'idle';
  drawSpr(key,X,Y,cl,w.dir,fr);
  if(w.what==='bell'&&w.mv&&cl!=='bell'){const sw=Math.sin(t*6);ctx2.fillStyle='#cca450';ctx2.fillRect(X+(w.dir==='W'?-9:7),Y-30+Math.round(sw),3,4);ctx2.fillStyle='#6e4e18';ctx2.fillRect(X+(w.dir==='W'?-8:8),Y-33+Math.round(sw),1,3);}}
{const _ld=lifeDrawables;lifeDrawables=function(D,t){_ld.apply(this,arguments);try{const tr=n9jTrip();if(!tr||!n9nIs(S.room))return;const k=S.room,R=n9nR(k);
  const day=N9J.day,h=S.hour;
  // boarding (2 a.m.): Emmanuel at your berth with your trunk, before he wheels it forward to the baggage car
  if(tr.ph==='board'&&k==='n9n_third'){const w={room:k,x:11.3,z:1.8,dir:'E',mv:false};D.push({z:R.oz+w.z,mind:1,draw(){n9yDrawNpc('emmanuel',w,t);}});
    D.push({z:R.oz+2.1,mind:1,draw(){const X=sx(R.ox+10.5),Y=sz(R.oz+2.1);ctx2.fillStyle='rgba(20,12,10,.4)';ctx2.fillRect(Math.round(X)-13,Math.round(Y),26,2);drawSpr('n9n_trunk',X,Y);}});}
  if(day){for(const id in N9N.doors){const d=N9N.doors[id];if(d.room!==k)continue;
      if(d.kind==='part'){D.push({z:R.oz+.02,mind:1,draw(){n9nDrawPart(d,R,'back');}});D.push({z:R.oz+.5,mind:1,draw(){n9nDrawPart(d,R,'open');}});D.push({z:R.oz+2.5,mind:1,draw(){n9nDrawPart(d,R,'leaf');}});D.push({z:R.oz+R.d+.4,mind:1,draw(){n9nDrawPart(d,R,'front');}});}
      else D.push({z:R.oz+.01,mind:1,draw(){n9nDrawCabDoor(d,R);}});}
    for(const id in N9N.spots){const s=N9N.spots[id];if(s.room!==k)continue;if(s.kind==='berth')D.push({z:R.oz+.03,mind:1,draw(){const sv=N9N.sconces;N9N.sconces={};try{n9nDrawCurtain(s,R);}finally{N9N.sconces=sv;}}});}
    for(const id in N9N.lamps){const l=N9N.lamps[id];if(l.room===k)D.push({z:R.oz+l.z+.03,mind:1,draw(){n9nDrawLamp(l,R);}});}
    if(h>=18)(N9N.sconces[k]||[]).forEach(([x],i)=>{D.push({z:R.oz+.004,mind:1,draw(){n9nBlit('lamp_'+k.slice(4)+'_'+i,Math.round(sx(R.ox+x))-45,Math.round(sz(R.oz))-56);}});});
    for(const id in N9Y_NPC){const w=N9Y.lastNpc[id];if(w&&w.room===k)D.push({z:R.oz+w.z,mind:1,draw(){n9yDrawNpc(id,w,t);}});}}
  // the props stand day and night while a trip is on
  for(const [room,x] of N9Y_AT.boards)if(room===k)D.push({z:R.oz+.02,mind:1,draw(){drawSpr('n9y_board',sx(R.ox+x),sz(R.oz)-50);}});
  if(k===N9Y_AT.counter.room)D.push({z:R.oz+N9Y_AT.counter.z,mind:1,draw(){const X=sx(R.ox+N9Y_AT.counter.x),Y=sz(R.oz+N9Y_AT.counter.z);drawSpr('n9y_buffet',X,Y);}});   /* (P1 art: its floor shadow is in the sprite) */
  const tw=day?N9Y.trol:{room:N9Y_AT.park.room,x:N9Y_AT.park.x,z:N9Y_AT.park.z,dir:'E'};if(tw&&tw.room===k)D.push({z:R.oz+tw.z,mind:1,draw(){const X=sx(R.ox+tw.x),Y=sz(R.oz+tw.z);drawSpr('n9y_trolley',X,Y,null,null,0,{flip:tw.dir==='W'});}});   /* (P1 art: its shadow is in the sprite) */
  }catch(e){}};}
// ---------------------------------------------------------------- the daylight treatment (until the day relights are drawn)
// The shells are painted for night. By day each window's night glass (found in the shell's own pixels: the blue-black of the glass,
// in panes wider than a door's light) shows the country going by, and the day's light lies on the floor from the near windows.
function n9yMask(key){if(N9Y.masks[key]!==undefined)return N9Y.masks[key];const m=SPR[key],im=m&&IMG[m.src];if(!im||!im.width)return null;
  try{const W=im.width,H=Math.min(m.top||100,im.height);const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');g.drawImage(im,0,0);const d=g.getImageData(0,0,W,H),A=d.data;
    const glass=new Uint8Array(W*H);for(let i=0;i<W*H;i++){const r=A[i*4],gg=A[i*4+1],b=A[i*4+2];if(A[i*4+3]>0&&b>=1.5*r&&b>=gg+4&&b<140)glass[i]=1;}
    const lab=new Int32Array(W*H),keep=[];let n=0;const st=[];
    for(let i=0;i<W*H;i++){if(!glass[i]||lab[i])continue;n++;let x0=1e9,x1=-1,y0=1e9,y1=-1,cnt=0;st.push(i);lab[i]=n;
      while(st.length){const j=st.pop(),x=j%W,y=(j/W)|0;cnt++;if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y;for(const q of [j-1,j+1,j-W,j+W]){if(q<0||q>=W*H||lab[q]||!glass[q])continue;if((q%W)-(x)>1||(x)-(q%W)>1)continue;lab[q]=n;st.push(q);}}
      if(x1-x0+1>=12&&cnt>=40&&y1<=80)keep.push({n,x0,x1,y0,y1});}
    const mk=document.createElement('canvas');mk.width=W;mk.height=H;const mg=mk.getContext('2d'),md=mg.createImageData(W,H);const ok=new Set(keep.map(p=>p.n));const cols=new Uint8Array(W);
    for(let i=0;i<W*H;i++)if(ok.has(lab[i])){md.data[i*4+3]=255;cols[i%W]=1;}mg.putImageData(md,0,0);
    const ys=keep.map(p=>(p.y0+p.y1)/2);const hz=keep.length?Math.round(ys.reduce((a,b)=>a+b,0)/ys.length)+3:66;
    return N9Y.masks[key]={mask:mk,W,H,hz,cols:[...cols.keys()].filter(x=>cols[x]),panes:keep};}catch(e){return N9Y.masks[key]=null;}}
const n9yMix=(a,b,k)=>[0,1,2].map(i=>Math.round(a[i]+(b[i]-a[i])*k));
const n9yRgb=c=>`rgb(${c[0]},${c[1]},${c[2]})`;
// the light by the hour: [sky top, sky at the horizon, the far hills, the near country, the ground]
function n9ySky(h){const K=[[5.5,[60,52,90],[200,120,110],[70,60,80],[40,44,40],[34,38,30]],[7,[120,150,200],[240,190,150],[110,120,140],[60,80,60],[60,70,44]],[9,[110,160,220],[200,220,236],[120,140,160],[62,96,62],[80,104,56]],
  [16,[104,150,214],[214,220,226],[124,138,156],[66,98,62],[86,104,58]],[18,[110,120,170],[250,180,120],[110,100,120],[60,70,50],[70,74,44]],[19.4,[60,50,90],[220,110,80],[60,48,70],[34,36,34],[30,32,26]],[20.5,[18,20,40],[40,30,50],[20,20,30],[12,14,16],[10,12,12]]];
  let i=0;while(i<K.length-2&&K[i+1][0]<=h)i++;const a=K[i],b=K[i+1],k=clamp((h-a[0])/(b[0]-a[0]),0,1);return [1,2,3,4,5].map(j=>n9yMix(a[j],b[j],k));}
const n9yHash=x=>{const v=Math.sin(x*127.1+311.7)*43758.5453;return v-Math.floor(v);};
const n9yNoise=x=>{const i=Math.floor(x),f=x-i,u=f*f*(3-2*f);return n9yHash(i)*(1-u)+n9yHash(i+1)*u;};
function n9yScenery(M,h,d,t){if(!N9Y.sc){N9Y.sc=document.createElement('canvas');N9Y.scg=N9Y.sc.getContext('2d');}const c=N9Y.sc,g=N9Y.scg;if(c.width!==M.W||c.height!==M.H){c.width=M.W;c.height=M.H;}
  const dd=n9jDayDef(d)||{},scene=dd.scene||'pines';let [top,hor,far,near,gr]=n9ySky(h);
  const fog=dd.fogTo&&h<dd.fogTo?clamp((dd.fogTo-h)/1.5,0,1):0,FOG=[196,198,196];
  if(fog){top=n9yMix(top,FOG,fog);hor=n9yMix(hor,FOG,fog);far=n9yMix(far,FOG,fog*.95);near=n9yMix(near,FOG,fog*.7);gr=n9yMix(gr,FOG,fog*.5);}
  const hz=M.hz;const sk=g.createLinearGradient(0,0,0,hz);sk.addColorStop(0,n9yRgb(top));sk.addColorStop(1,n9yRgb(hor));g.fillStyle=sk;g.fillRect(0,0,M.W,hz);g.fillStyle=n9yRgb(gr);g.fillRect(0,hz,M.W,M.H-hz);
  const s1=t*3,s2=t*16,s3=t*70;   // px a second: far, middle, near (the train runs right, so the country goes left)
  for(const x of M.cols){const fx=(x+s1)/40,mx=(x+s2);
    // far: the rim's ridges (Day 1), a low line of hedges and a windmill now and then (Day 2), mountains (Day 3)
    const fh=scene==='range'?6+Math.round(n9yNoise(fx)*10+n9yNoise(fx*3)*4):scene==='plains'?1+Math.round(n9yNoise(fx*2)*2):3+Math.round(n9yNoise(fx)*5+n9yNoise(fx*2.7)*2);
    g.fillStyle=n9yRgb(far);g.fillRect(x,hz-fh,1,fh);
    if(scene==='plains'){const wm=((mx/3)%260+260)%260;if(wm<1.2){g.fillRect(x,hz-11,1,11);}else if(wm<6&&wm>=1.2){const k=Math.round(wm);g.fillRect(x,hz-11+((k+Math.floor(t*2))%4),1,1);}}
    // middle: pines (Day 1), stubble and stooks (Day 2)
    if(scene==='pines'){const p=((mx%9)+9)%9,tall=3+Math.round(n9yHash(Math.floor(mx/9))*5),w=Math.abs(p-4.5);const ph=Math.max(0,tall-Math.round(w*1.3));if(ph>0){g.fillStyle=n9yRgb(near);g.fillRect(x,hz-ph+1,1,ph);}}
    else if(scene==='plains'){g.fillStyle=n9yRgb(n9yMix(gr,[214,180,90],.5*(1-fog)));g.fillRect(x,hz,1,2);const st=((mx%23)+23)%23;if(st<3){g.fillStyle=n9yRgb(n9yMix(near,[170,140,70],.6));g.fillRect(x,hz-2+(st===1?-1:0),1,3);}}
    else {g.fillStyle=n9yRgb(near);const p=((mx%14)+14)%14;if(p<7)g.fillRect(x,hz-Math.round(3-Math.abs(p-3.5)),1,3);}
    // near: the telegraph poles and the sagging wire
    const pp=(((x+s3)%150)+150)%150;g.fillStyle=n9yRgb(n9yMix(near,[20,16,14],.6));if(pp<2)g.fillRect(x,0,1,M.H);
    g.fillRect(x,Math.round(hz-20+Math.sin(pp/150*Math.PI)*4),1,1);}
  if(scene==='range'&&h<17){g.fillStyle='rgba(200,210,230,.35)';for(let i=0;i<40;i++){const x=Math.floor(n9yHash(i+Math.floor(t*12))*M.W),y=Math.floor(n9yHash(i*3.1+Math.floor(t*12))*M.H);g.fillRect(x,y,1,3);}}
  g.globalCompositeOperation='destination-in';g.drawImage(M.mask,0,0);g.globalCompositeOperation='source-over';return c;}
// how much of the day shows in the glass: none before first light or after dark
const n9yDayK=h=>clamp((h-5.6)/.6,0,1)*clamp((20.6-h)/1.0,0,1);
function n9yDaylight(){const t=n9jTrip();if(!t)return;const k=S.room,R=n9nR(k);const key=R.shell||('room_'+k);const m=SPR[key];if(!m)return;const M=n9yMask(key);if(!M)return;
  const h=S.hour,v=n9yDayK(h),now=performance.now()/1000;if(v<=0)return;const X=Math.round(sx(R.ox))-m.side,Y=Math.round(sz(R.oz))-m.top;
  const da=v*clamp((18-h)/.4,0,1),dm=SPR[key+'_day'],dim=dm&&IMG[dm.src];if(dim&&da>0){ctx2.globalAlpha=da;ctx2.drawImage(dim,X,Y);ctx2.globalAlpha=1;}   /* the rooms artist's day relight over the night shell (lamps unlit, the light from the windows), until the lamps are lit at six */
  const sc=n9yScenery(M,h,t.d,now);ctx2.globalAlpha=v*.94;ctx2.drawImage(sc,X,Y);ctx2.globalAlpha=1;
  // the glass: a faint pale streak across each pane
  ctx2.fillStyle=`rgba(255,255,255,${.08*v})`;for(const p of M.panes){for(let i=0;i<4;i++)ctx2.fillRect(X+p.x0+2+i,Y+p.y0+(p.y1-p.y0)-i*2-3,2,1);}
  // the day's light on the floor, from the near windows (the cut-away wall), leaning with the hour and moving a little as the line curves
  const sun=clamp((h-6.4)/1.2,0,1)*clamp((18.6-h)/1.4,0,1);if(sun<=0||(dim&&da>0))return;   /* (the day relight has its own window light) */const dd=n9jDayDef(t.d)||{};const fog=dd.fogTo&&h<dd.fogTo?.35:1;const lean=Math.round((h-12)*3),sway=Math.round(Math.sin(now*.13)*5);
  const warm=h>15.5?[255,200,140]:[255,240,210];ctx2.save();ctx2.globalCompositeOperation='lighter';ctx2.fillStyle=`rgba(${warm[0]},${warm[1]},${warm[2]},${.075*sun*fog})`;
  const cab=/^n9n_c[SF]/.test(k);const xs=cab?[1.4]:[];if(!cab)for(let x=2.2;x<R.w-1.8;x+=2.6)xs.push(x);
  for(const x of xs){const X0=Math.round(sx(R.ox+x))+sway,Y0=Math.round(sz(R.oz+R.d))-2;ctx2.beginPath();ctx2.moveTo(X0,Y0);ctx2.lineTo(X0+40,Y0);ctx2.lineTo(X0+40+lean,Y0-30);ctx2.lineTo(X0+lean,Y0-30);ctx2.closePath();ctx2.fill();}
  ctx2.restore();}
{const _ig=interiorGround;interiorGround=function(){const r=_ig.apply(this,arguments);try{if(n9yOn()&&n9nIs(S.room))n9yDaylight();}catch(e){}return r;};}
// the evening: the car lamps are lit from six (their own light, all of them burning, a warm lift over the car)
{const _il=interiorLight;interiorLight=function(L){const r=_il.apply(this,arguments);try{if(n9yOn()&&n9nIs(S.room)&&S.hour>=18){const k=S.room,R=n9nR(k);const lit=clamp((S.hour-18)/.2,0,1);
  lctx.fillStyle=`rgba(255,200,140,${.22*L*lit})`;lctx.fillRect(Math.round(sx(R.ox)),Math.round(sz(R.oz))-100,Math.round(R.w*PPM),Math.round(R.d*PPM)+100);
  (N9N.sconces[k]||[]).forEach(([x])=>{const X=sx(R.ox+x),Y=sz(R.oz)-33,fl=.94+.06*Math.sin(performance.now()/300+x*3);glowAt(X,Y,16,[255,214,150],.8*fl*lit);glowAt(X,Y+20,50,[255,170,90],.34*fl*lit);nightPool(lctx,X,sz(R.oz+.6),2.2*PPM,.5*fl*lit,NIGHT_LCOL,.5);});}}catch(e){}return r;};}
// ---------------------------------------------------------------- the day's HUD: which day, the class, what is next on the timetable
function n9yHud(on){let el=N9Y.hud;if(!el&&on){el=N9Y.hud=document.createElement('div');el.id='n9yhud';
    el.style.cssText="position:fixed;left:50%;transform:translateX(-50%);top:calc(env(safe-area-inset-top,0px) + 6px);z-index:28;background:rgba(30,16,10,.88);border:2px solid #8a5a2a;color:#f0e2c0;font-family:'Hollow Pixel',ui-monospace,monospace;font-size:12px;line-height:1.35;padding:4px 8px;text-align:center;pointer-events:none;max-width:94vw;width:max-content";   /* one line, as narrow as its text */
    el.innerHTML='<div id="n9yTop"></div>';document.body.appendChild(el);}
  if(el)el.style.display=on?'block':'none';if(on||N9Y.hudShown){try{$('objective').style.visibility=on||N9N.on?'hidden':'';}catch(e){}}N9Y.hudShown=on;if(on)n9yHudTick(1);}   /* the valley's objective bar steps aside while you ride */
function n9yHudTick(force){const el=N9Y.hud,t=n9jTrip();if(!el||!t||!N9J.day)return;N9Y.hudT++;if(!force&&N9Y.hudT%12)return;
  try{if(force||N9Y.hudT%60===0){let top=0;if(innerWidth<700)for(const id of ['clock','inv']){const e=$(id);if(!e||e.hidden)continue;const q=e.getBoundingClientRect();if(q.width&&q.bottom>0)top=Math.max(top,q.bottom);}
    el.style.top=top?(Math.round(top)+4)+'px':'calc(env(safe-area-inset-top,0px) + 6px)';}}catch(e){}
  const dd=n9jDayDef(t.d)||{name:''},h=S.hour;const nx=N9Y_SHOW.find(([eh])=>eh>h+1e-6);
  // the day and what is next, on one line (on a phone, under 700 px, the day's name goes first)
  const a=`Day ${t.d} of 6${dd.name&&innerWidth>=700?': '+dd.name:''}`+(nx?` · Next: ${nx[1]}, ${n9jFmt(nx[0])}`:'');
  const A_=el.querySelector('#n9yTop');if(A_.textContent!==a)A_.textContent=a;}
setTimeout(()=>{try{n9yLoad();}catch(e){}},0);
// dev and tests: move the train's clock to h, the timetable's beats before it counted as done (no backlog of calls); lamps out still fires
function n9ySkip(h){const t=n9jTrip();if(!t||!N9J.day)return false;for(const ev of N9Y_TT)if(ev.h<h&&ev.id!=='out')t.fired[ev.id]=1;S.hour=h;n9yTick(0);return true;}
window.__n9y={N9Y,skip:n9ySkip,where:(id,h)=>n9yWhere(id,h==null?S.hour:h),sheet:n9ySheet,portrait:n9yPortrait,buffetOpen:()=>n9yBuffetOpen(S.hour),eat:n9yEat,sit:()=>n9ySitting(),board:()=>n9yBoardCv(),mask:k=>n9yMask(k),FOOD:N9Y_FOOD};
