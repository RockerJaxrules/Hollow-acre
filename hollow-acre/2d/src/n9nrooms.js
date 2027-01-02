/* ================= N9 night, slice 1 (n9nrooms.js): the three cars of the No. 9 at night, at the realistic scale (1 px = 0.0389 m, so
   a 32 px tile is 1.244 m and the 64 px wall is 2.5 m; the player is 45 px, 1.75 m). Registered through the ROOMS system the way
   n9rooms.js registers Sleeper A: a shell entry in SPR (the fields objects.json holds for the other shells) and a ROOMS entry, built by
   buildInteriors (walls, furniture). interior.js is not edited. Left to right along the train:
   - n9n_third: the Third-class coach (18 tiles, 22 m): berths 4, 6 and 7 (yours) in the back wall with curtains, seats, a luggage locker.
   - n9n_sleeper: the sleeper corridor: cabins S1 and S2, then the First-class barrier (locked; the guard's key opens it), cabins F1, F2,
     and a linen press.
   - n9n_dining: the dining car: tables, the kitchen hatch, the pantry, the guard's key ring where the guard was taken.
   - four cabins (n9n_cS1, cS2, cF1, cF2), each a room of its own behind its door in the sleeper corridor (4 by 2 tiles, 5 m by 2.5 m).
   Each car has a 1.5-tile vestibule at each end, behind a door you can shut and bolt; the gangway between two cars is walked through.
   Every room's out is Marrow Halt's platform, so a save made aboard reloads there (save.js), as for Sleeper A. The shells (wave 1,
   pass 10) and the furniture (wave 2) are in spr/lpc/obj/n9n/; the doors, curtains, open cupboards and lamps are drawn here by state.
   N9N holds the night's state in memory only; nothing here is saved (the saved part is S.n9night, n9night.js). This module only
   registers and draws: nothing runs unless a night run is on (N9N.on). ================= */
const N9N={on:false,t:0,lvl:1,sounds:[],doors:{},spots:{},items:{},lamps:{},valves:{},nodes:{},adj:{},hid:null,imgs:0,
  cars:['n9n_third','n9n_sleeper','n9n_dining'],cabins:['n9n_cS1','n9n_cS2','n9n_cF1','n9n_cF2']};
const n9nIs=k=>typeof k==='string'&&k.indexOf('n9n_')===0;
const n9nHere=()=>N9N.on&&n9nIs(S.room);
const N9N_DIR='spr/lpc/obj/n9n/';
// ---- the drawn architecture (doors, partitions, curtains, lamp light): sprites, each drawn by its state below; until one is loaded the
// old flat drawing stands in for it
const N9N_ART={leaf_chained:[26,60],locker_open:[42,62],press_open:[40,62],wardrobe_open:[40,62],table_lamp:[12,16],table_lamp_lit:[12,16],wall_lamp:[9,12],wall_lamp_lit:[9,12],cabdoor_f:[24,53],cabdoor_f_ajar:[24,53],cabdoor_f_ajar_lit:[24,53],cabdoor_s:[24,53],cabdoor_s_ajar:[24,53],cabdoor_s_ajar_lit:[24,53],curtain_c:[53,44],curtain_c_lit:[53,44],curtain_c_open:[53,44],curtain_c_open_lit:[53,44],curtain_c_sway:[53,44],curtain_c_sway_lit:[53,44],curtain_t:[53,44],curtain_t_lit:[53,44],curtain_t_open:[53,44],curtain_t_open_lit:[53,44],curtain_t_sway:[53,44],curtain_t_sway_lit:[53,44],lamp_dining_0:[90,128],lamp_dining_1:[90,128],lamp_dining_2:[90,128],lamp_dining_3:[90,128],lamp_dining_4:[90,128],lamp_sleeper_0:[90,128],lamp_sleeper_1:[90,128],lamp_sleeper_2:[90,128],lamp_sleeper_3:[90,128],lamp_sleeper_4:[90,128],lamp_sleeper_5:[90,128],lamp_third_0:[90,128],lamp_third_1:[90,128],lamp_third_2:[90,128],leaf_bolted:[26,60],leaf_locked:[20,120],leaf_open_l:[26,56],leaf_open_r:[26,56],leaf_shut:[26,60],part_back:[18,84],part_back_barrier:[18,84],part_front:[16,30]};
for(const n in N9N_ART)SPR['n9n_a_'+n]={src:N9N_DIR+'n9_'+n+'.png',fw:N9N_ART[n][0],fh:N9N_ART[n][1],ax:0,ay:0,foot:[0,0,0,0],lazy:1};
function n9nBlit(n,x,y){const s=SPR['n9n_a_'+n],im=s&&IMG[s.src];if(!im)return false;ctx2.drawImage(im,Math.round(x),Math.round(y));return true;}
// ---- the shells and the furniture (placeholders): loaded by this module itself, since boot's image list is made before it runs
const n9nShell=(f,w,d,door)=>({src:N9N_DIR+f,fw:24+w*32,fh:112+d*32,ax:0,ay:0,foot:[0,0,0,0],side:12,top:100,lazy:1,room:{w,d,door,theme:'coach',windows:[]}});
SPR.room_n9n_third=n9nShell('third.png',18,3,-6);SPR.room_n9n_sleeper=n9nShell('sleeper.png',18,3,-6);SPR.room_n9n_dining=n9nShell('dining.png',18,3,-6);   /* door -6: the near wall is whole (no way off a moving train) */
for(const c of ['s1','s2','f1','f2'])SPR['room_n9n_cabin_'+c]=n9nShell('cabin_'+c+'.png',4,2,2);
SPR.room_n9n_lounge=n9nShell('lounge.png',18,3,-6);SPR.room_n9n_obs=n9nShell('obs.png',18,3,-6);   /* batch A1 (J6): the lounge and the observation car */
for(const k of ['third','sleeper','dining','lounge','obs'])SPR['room_n9n_'+k+'_day']=n9nShell(k+'_day.png',18,3,-6);for(const c of ['s1','s2','f1','f2'])SPR['room_n9n_cabin_'+c+'_day']=n9nShell('cabin_'+c+'_day.png',4,2,2);   /* the day relights (batch A): n9day.js draws them by day */   /* (wave 2 pass 4: one shell per cabin, each with its own furniture's floor shadows baked in) */
// the furniture (wave 2): name -> [w, h, ax, ay]; each sprite is anchored at the middle of the piece (ax) and its contact row at the
// front foot (ay; its shadow falls below and right of it). The extinguisher hangs on the wall 0.47 m up and the things on the First
// cabin's folding table (wave 2 pass 3: a piece of its own, ftable_*) stands at the wall under the window.
const N9N_FURN={bay:[55,58,25,49],bay_2:[55,58,25,49],locker:[38,62,16,57],trunk:[30,29,13,22],luggage_stand:[42,44,18,38],coat_rack:[22,57,9,53],press:[34,62,15,57],side_table:[23,32,9,26],extinguisher:[13,24,5,31],table:[38,42,17,35],table_2:[38,42,17,35],table_3:[38,42,17,35],chair_l:[21,42,8,36],chair_l2:[21,42,8,36],chair_out:[21,44,10,38],chair_r:[21,42,10,36],chair_r2:[21,42,10,36],chair_r3:[21,42,10,36],pantry:[34,62,15,57],wardrobe:[34,62,15,57],washstand:[26,62,11,58],ftable_s:[32,34,15,28],ftable_s2:[32,34,15,28],ftable_f:[32,34,15,28],ftable_f2:[32,34,15,28],ladder:[14,56,6,51],ladder_t:[14,56,6,51],case_stack:[29,33,12,28],bar_counter:[72,46,34,40],stool_a:[16,34,7,30],stool_b:[16,34,7,30],stool_c:[16,34,7,30],piano:[46,48,21,42],piano_stool:[18,22,8,18],club_r:[30,40,15,36],club_l:[30,40,15,36],club_w:[30,40,15,36],club_b:[30,40,15,36],card_table:[34,34,16,30],settee:[60,34,29,30],std_lamp:[16,50,7,47],news_rack:[24,40,11,36],palm:[40,56,19,52],side_table2:[20,30,9,26],writing_desk:[32,44,15,40],ash_stand:[12,34,5,30],loveseat:[42,34,20,30],tea_table:[32,22,15,18],back_club:[28,38,14,34],back_wing:[28,38,14,34],back_tub:[28,38,13,34],mag_basket:[18,22,8,18],footstool:[22,16,10,13],round_table:[24,36,11,32],umbrella:[14,34,6,30],easel:[26,48,12,44],spittoon:[12,12,5,9],obs_g:[28,40,13,36],obs_u:[28,40,15,36],obs_f:[28,40,13,36],obs_w:[28,40,13,36],rolltop:[48,50,22,44],desk_chair:[22,36,10,32],draughts:[32,32,15,28],cane_r:[20,38,9,34],cane_l:[20,38,10,34],mag_table:[32,26,15,22],fern:[36,50,17,46],fire_bucket:[12,18,6,28]};
for(const n in N9N_FURN){const [w,h,ax,ay]=N9N_FURN[n];SPR['n9n_'+n]={src:N9N_DIR+'n9_'+n+'.png',fw:w,fh:h,ax,ay,foot:[0,0,0,0],lazy:1};}
SPR.n9n_ghoul={src:N9N_DIR+'ghoul.png',fw:54,fh:64,ax:27,ay:61,foot:[0,0,0,0],lazy:1,
  clips:{idle:{N:[0,4],W:[1,4],S:[2,4],E:[3,4]},walk:{N:[4,9],W:[5,9],S:[6,9],E:[7,9]},run:{N:[8,9],W:[9,9],S:[10,9],E:[11,9]},listen:{N:[12,4],W:[13,4],S:[14,4],E:[15,4]},
    reach:{N:[16,7],W:[17,7],S:[18,7],E:[19,7]},drag:{N:[20,8],W:[21,8],S:[22,8],E:[23,8]},hold:{N:[24,4],W:[25,4],S:[26,4],E:[27,4]},stagger:{N:[28,8],W:[29,8],S:[30,8],E:[31,8]}}};
function n9nLoad(){if(N9N.imgs)return;N9N.imgs=1;const L=new Set();for(const k in SPR)if(/^room_n9n_|^n9n_/.test(k))L.add(SPR[k].src);
  for(const src of L){if(IMG[src])continue;const im=new Image();im.onload=()=>{IMG[src]=im;};im.src=(typeof PACK!=='undefined'&&PACK[src])||(src+'?b='+BUILD_ID);}}
// ---- the rooms: placed past every other room (as W79H places its rooms), the cars 40 apart, the cabins 20 apart
{let ox=Math.max(...Object.values(ROOMS).map(R=>R.ox||0))+40;const out={x:14.7,z:8.4};   /* Marrow Halt's platform, where Sleeper A sets you down */
  const car=(k,name,furn)=>{ROOMS[k]={ox,oz:-60,out,name,furn,knockT:1e9};ox+=40;};
  car('n9n_third','Third-class coach',[['n9n_luggage_stand',2.3,0.44,[-0.5,-0.3,0.5,0]],['n9n_bay',6.45,0.4,[-0.78,-0.4,0.78,0]],['n9n_bay_2',10.8,0.4,[-0.78,-0.4,0.78,0]],['n9n_trunk',14.35,0.7,[-0.36,-0.26,0.36,0]],['n9n_locker',15.8,0.3,[-0.44,-0.3,0.44,0]]]);
  car('n9n_sleeper','The sleeper',[['n9n_coat_rack',1.9,0.42,[-0.2,-0.15,0.2,0]],['n9n_press',7.45,0.37,[-0.42,-0.37,0.42,0]],['n9n_side_table',13.45,0.28,[-0.25,-0.26,0.25,0]],['n9n_extinguisher',2.75,0.12]]);
  car('n9n_dining','The dining car',[['n9n_table',3.4,0.44,[-0.48,-0.44,0.48,0]],['n9n_table_2',7.4,0.44,[-0.48,-0.44,0.48,0]],['n9n_table_3',11.4,0.44,[-0.48,-0.44,0.48,0]],['n9n_chair_l',2.68,0.34,[-0.2,-0.3,0.2,0]],['n9n_chair_r2',4.14,0.36,[-0.2,-0.3,0.2,0]],['n9n_chair_l2',6.7,0.32,[-0.2,-0.3,0.2,0]],['n9n_chair_r',8.12,0.34,[-0.2,-0.3,0.2,0]],['n9n_chair_out',10.42,0.64,[-0.25,-0.25,0.25,0]],['n9n_chair_r3',12.08,0.3,[-0.2,-0.3,0.2,0]],['n9n_pantry',15.8,0.34,[-0.42,-0.34,0.42,0]],['n9n_extinguisher',1.85,0.12]]);
  car('n9n_lounge','The lounge',[['n9n_bar_counter',2.9,0.75,[-1,-0.3,1,0]],['n9n_stool_a',2.2,1.15],['n9n_stool_b',2.95,1.2],['n9n_stool_c',3.65,1.12],['n9n_news_rack',4.35,0.35,[-0.3,-0.2,0.3,0]],['n9n_settee',5.1,0.45,[-0.85,-0.4,0.85,0]],['n9n_club_r',5.55,1.6,[-0.4,-0.4,0.4,0]],['n9n_card_table',6.4,1.55,[-0.4,-0.35,0.4,0]],['n9n_club_l',7.3,1.6,[-0.4,-0.4,0.4,0]],['n9n_std_lamp',7.65,0.45],['n9n_club_b',8.55,1.45,[-0.38,-0.4,0.38,0]],['n9n_piano',9.95,0.5,[-0.6,-0.45,0.6,0]],['n9n_piano_stool',9.95,0.95,[-0.2,-0.15,0.2,0]],['n9n_club_w',11.3,1.0,[-0.4,-0.4,0.4,0]],['n9n_side_table2',12.15,1.05,[-0.2,-0.2,0.2,0]],['n9n_palm',12.0,0.35,[-0.25,-0.25,0.25,0]],['n9n_ash_stand',12.75,0.95],['n9n_loveseat',14.1,1.55,[-0.55,-0.4,0.55,0]],['n9n_tea_table',14.1,2.15,[-0.4,-0.25,0.4,0]],['n9n_writing_desk',15.81,0.4,[-0.42,-0.35,0.42,0]]]);   /* batch A1: First's saloon, the two Suites at its front end */
  car('n9n_obs','The observation car',[['n9n_fire_bucket',1.72,0.12],['n9n_mag_basket',2.2,2.2,[-0.25,-0.2,0.25,0]],['n9n_back_club',2.7,1.15,[-0.38,-0.35,0.38,0]],['n9n_round_table',3.55,1.0,[-0.3,-0.25,0.3,0]],['n9n_back_wing',4.4,1.2,[-0.38,-0.35,0.38,0]],['n9n_footstool',4.0,2.0,[-0.3,-0.2,0.3,0]],['n9n_cane_r',6.4,2.25,[-0.2,-0.25,0.2,0]],['n9n_draughts',7.15,2.3,[-0.4,-0.35,0.4,0]],['n9n_cane_l',7.95,2.25,[-0.2,-0.25,0.2,0]],['n9n_back_tub',6.6,1.1,[-0.36,-0.35,0.36,0]],['n9n_mag_table',7.55,1.25,[-0.4,-0.3,0.4,0]],['n9n_easel',10.3,1.7,[-0.3,-0.2,0.3,0]],['n9n_obs_f',12.3,1.0,[-0.36,-0.35,0.36,0]],['n9n_spittoon',12.7,2.3],['n9n_fern',13.85,0.35,[-0.25,-0.25,0.25,0]],['n9n_rolltop',15.0,0.4,[-0.65,-0.38,0.65,0]],['n9n_desk_chair',15.0,1.0,[-0.22,-0.2,0.22,0]],['n9n_umbrella',15.9,2.3,[-0.15,-0.12,0.15,0]]]);   /* batch A1: every class by day; the chained rear door to the tail platform */
  ox+=0;const cab=(k,name,first)=>{ROOMS[k]={ox,oz:-60,out,name,shell:'room_n9n_cabin_'+k.slice(5).toLowerCase(),knockT:1e9,
    furn:{n9n_cS1:[['n9n_ftable_s',2.56,0.3],['n9n_ladder',1.72,0.35],['n9n_case_stack',0.5,0.62,[-0.36,-0.26,0.36,0]],['n9n_washstand',3.42,0.24,[-0.25,-0.24,0.25,0]]],n9n_cS2:[['n9n_ftable_s2',2.56,0.3],['n9n_ladder',1.72,0.35],['n9n_washstand',3.42,0.24,[-0.25,-0.24,0.25,0]]],n9n_cF1:[['n9n_ftable_f',2.56,0.3],['n9n_ladder_t',1.72,0.35],['n9n_wardrobe',3.45,0.37,[-0.42,-0.37,0.42,0]]],n9n_cF2:[['n9n_ftable_f2',2.56,0.3],['n9n_ladder_t',1.72,0.35],['n9n_wardrobe',3.45,0.37,[-0.42,-0.37,0.42,0]]]}[k]};ox+=20;};
  cab('n9n_cS1','Cabin S1',false);cab('n9n_cS2','Cabin S2',false);cab('n9n_cF1','Cabin F1, First class',true);cab('n9n_cF2','Cabin F2, First class',true);}
const n9nR=k=>ROOMS[k];
const n9nW=(k,lx,lz)=>({x:ROOMS[k].ox+lx,z:ROOMS[k].oz+lz});   // room-local to world
const n9nL=(k,x,z)=>({x:x-ROOMS[k].ox,z:z-ROOMS[k].oz});         // world to room-local
const N9N_CAB={C_S1:['n9n_cS1',3.54],C_S2:['n9n_cS2',6.54],C_F1:['n9n_cF1',11.94],C_F2:['n9n_cF2',14.94]};   // cabin door id: [cabin room, door x in the corridor]
// ---- doors: the four vestibule doors of each car (part), the First-class barrier (locked until the guard's key), the cabin doors
// open, bolted, locked; a closed door's leaf is a collider (the rect is kept and moved, not spliced)
function n9nDoor(id,room,x,kind,o){const D=Object.assign({id,room,x,kind,open:kind!=='cabin',bolted:false,locked:false,broken:false,t:0,ajar:0,rect:null},o||{});N9N.doors[id]=D;return D;}
for(const [c,p] of [['n9n_third','T'],['n9n_sleeper','S'],['n9n_dining','D']]){n9nDoor(p+'.L',c,1.5,'part');n9nDoor(p+'.R',c,16.5,'part');}
n9nDoor('S.B','n9n_sleeper',9.0,'part',{open:false,locked:true,barrier:1});
n9nDoor('L.L','n9n_lounge',1.5,'part');n9nDoor('L.R','n9n_lounge',16.5,'part');n9nDoor('O.L','n9n_obs',1.5,'part',{open:false,bolted:true,locked:true,chained:1});n9nDoor('O.R','n9n_obs',16.5,'part');   /* batch A1 */
for(const id in N9N_CAB)n9nDoor(id,'n9n_sleeper',N9N_CAB[id][1],'cabin',{cab:N9N_CAB[id][0]});
function n9nDoorRect(D){if(D.kind!=='part')return;const R=n9nR(D.room);const shut=!D.open;
  if(!D.rect){D.rect={x0:0,z0:0,x1:0,z1:0};rects.push(D.rect);}
  const x=R.ox+D.x;if(shut){D.rect.x0=x-.12;D.rect.x1=x+.12;D.rect.z0=R.oz+.5;D.rect.z1=R.oz+2.5;}else{D.rect.x0=D.rect.x1=-9999;D.rect.z0=D.rect.z1=-9999;}
  try{CGRID.dirty=true;}catch(e){}}
// the partitions' fixed posts (back and front of the doorway), added once the rooms' own walls are built
{const _bi=buildInteriors;buildInteriors=function(){_bi.apply(this,arguments);try{for(const id in N9N.doors){const D=N9N.doors[id];if(D.kind!=='part'||D.posts)continue;D.posts=1;const R=n9nR(D.room);if(!R)continue;
    const x=R.ox+D.x;addRect(x-.12,R.oz,x+.12,R.oz+.5);addRect(x-.12,R.oz+2.5,x+.12,R.oz+R.d);n9nDoorRect(D);}}catch(e){console.warn('n9n doors',e);}};}
// ---- hiding places (the player fits): berths behind their curtains, the wardrobes and lockers. Under the seats does not fit (plan v3).
// Each has its graph node (the ghoul checks it from there), its curtain or door state for the picture, and a fixed id for the habit counts.
function n9nSpot(id,room,x,z,kind,label,text){N9N.spots[id]={id,room,x,z,kind,label,text,shut:kind==='berth'?0:1,t:0};}
n9nSpot('T.b4','n9n_third',3.95,1.0,'berth','Hide in berth four','You climb into berth four and pull the curtain across. The rail rings once.');
n9nSpot('T.b6','n9n_third',8.95,1.0,'berth','Hide in berth six','Berth six. You draw the curtain. The mattress is still warm on one side.');
n9nSpot('T.b7','n9n_third',12.65,1.0,'berth','Hide in your berth','Your own berth, seven. You pull the curtain to and lie still.');
n9nSpot('T.lk','n9n_third',15.85,1.05,'ward','Hide in the luggage locker','You fold yourself in among the cases and pull the locker door to.');
n9nSpot('S.press','n9n_sleeper',7.45,1.05,'ward','Hide in the linen press','The linen press. Sheets, and the smell of starch, and your own breath.');
for(const [k,first] of [['n9n_cS1',0],['n9n_cS2',0],['n9n_cF1',1],['n9n_cF2',1]]){const p=k.slice(4);
  n9nSpot(p+'.berth',k,1.0,.95,'berth','Hide in the berth','You lie down in the berth and draw its curtain.');
  if(first)n9nSpot(p+'.ward',k,3.45,1.05,'ward','Hide in the wardrobe','You step into the wardrobe among somebody’s coats and pull the door shut.');}
N9N.spots['T.b4'].shut=1;   // berth four's curtain is drawn when you wake: somebody drew it
// ---- things to take: lamp oil, bandages, the guard's keys (the First-class barrier), the porter's whistle
function n9nItem(id,room,x,z,kind,label,text){N9N.items[id]={id,room,x,z,kind,label,text,taken:false};}
n9nItem('T.aid','n9n_third',17.35,.75,'bandage','First-aid tin','A first-aid tin on the vestibule wall. One roll of bandage left in it.');
n9nItem('D.oil','n9n_dining',15.55,1.25,'oil','Pantry','The pantry. Tins, a ham bone, and a flask of lamp oil for the car lamps. You take the oil.');
n9nItem('D.key','n9n_dining',8.6,2.35,'key','The guard’s keys','The guard’s ring of keys, sticky, by the pool. One is stamped FIRST.');
n9nItem('S1.whistle','n9n_cS1',3.4,1.1,'whistle','A brass whistle','The porter’s brass whistle, on its chain. Emmanuel Osei, stamped on the side. Three good blasts left in it, by the look of the pea.');
n9nItem('S2.band','n9n_cS2',3.4,1.1,'bandage','Washstand','In the cupboard under the washstand: a clean bandage, still in its paper.');
n9nItem('F1.band','n9n_cF1',2.7,1.15,'bandage','Washstand','A First-class washstand. Lint and a bandage under the basin.');
n9nItem('F2.oil','n9n_cF2',2.7,1.15,'oil','Lamp locker','A spare flask of lamp oil in the First-class lamp locker.');
// ---- lamps you can light (the lantern lure): the cabin lamps, and the dining car's table lamp
function n9nLamp(id,room,x,z,y){N9N.lamps[id]={id,room,x,z,y:y||0,lit:0};}
n9nLamp('S1.lamp','n9n_cS1',1.97,.2,34);n9nLamp('S2.lamp','n9n_cS2',1.97,.2,34);n9nLamp('F1.lamp','n9n_cF1',1.97,.2,34);n9nLamp('F2.lamp','n9n_cF2',1.97,.2,34);n9nLamp('D.lamp','n9n_dining',7.4,.44,26);
// ---- the steam cocks on the heating pipe (a counter): in the Third coach's far vestibule and the dining car's kitchen-end vestibule
N9N.valves={'T.steam':{id:'T.steam',room:'n9n_third',x:17.6,z:2.55,cd:0},'D.steam':{id:'D.steam',room:'n9n_dining',x:17.6,z:2.55,cd:0}};
// ---- the wall lamps (sconces): which burn tonight. A car is lit within 1.6 tiles of a burning one (the ghoul sees further there)
N9N.sconces={n9n_third:[[4.95,1],[9.85,0],[13.6,1]],n9n_sleeper:[[2.4,0],[5.0,1],[8.0,0],[10.4,1],[13.2,0],[15.8,1]],n9n_dining:[[2.3,1],[5.4,0],[9.4,1],[12.47,0],[14.84,1]],
  n9n_lounge:[[4.19,1],[7.69,1],[10.44,1],[13.5,1]],n9n_obs:[[4.75,1],[7.88,0],[11.0,1],[13.94,1]],n9n_cS1:[[1.94,0]],n9n_cS2:[[1.94,0]],n9n_cF1:[[1.94,0]],n9n_cF2:[[1.94,0]]};
const N9N_POOL={n9n_third:[[31,14],[24,20],[35,23]],n9n_sleeper:[[26,16],[33,21],[23,12],[23,18],[38,24],[30,13]],n9n_dining:[[34,17],[26,14],[31,19],[23,17],[29,16]],n9n_lounge:[[24,24],[29,31],[20,19],[26,27]],n9n_obs:[[25,26],[20,18],[28,30],[23,22]]};   // each wall lamp's pool at the wall's foot: [half width, depth] px (in the order of N9N.sconces)
function n9nLitAt(room,lx,lz){const L=N9N.sconces[room]||[];for(const [x,on] of L)if(on&&Math.abs(x-lx)<1.6)return true;for(const id in N9N.lamps){const l=N9N.lamps[id];if(l.lit>0&&l.room===room)return true;}return false;}
/* ---- the graph the ghoul walks and searches (brakeman_ai.txt section 2): one node about every 4 tiles of aisle, one in each vestibule,
   one at each cabin door and inside each cabin, one in front of each hiding place. Edges carry the door they pass (if any); the gaps
   between cars are edges between two rooms. 41 nodes. */
function n9nNode(id,room,x,z,k,o){N9N.nodes[id]=Object.assign({id,room,x,z,k},o||{});N9N.adj[id]=N9N.adj[id]||[];}
function n9nEdge(a,b,door,extra){const A=N9N.nodes[a],B=N9N.nodes[b];const d=A.room===B.room?Math.hypot(A.x-B.x,A.z-B.z):1.5;const c=d/4+(door?.5:0)+(extra||0);
  N9N.adj[a].push({to:b,cost:c,door:door||null});N9N.adj[b].push({to:a,cost:c,door:door||null});}
{const Z=1.95;
  // the Third coach
  n9nNode('T.vL','n9n_third',.75,Z,'gap');n9nNode('T.a1','n9n_third',2.8,Z,'aisle');n9nNode('T.a2','n9n_third',6.4,Z,'aisle');n9nNode('T.a3','n9n_third',10.2,Z,'aisle');n9nNode('T.a4','n9n_third',13.6,Z,'aisle');n9nNode('T.vR','n9n_third',17.25,Z,'gap');
  n9nNode('T.b4','n9n_third',3.95,1.3,'spot',{spot:'T.b4'});n9nNode('T.b6','n9n_third',8.95,1.3,'spot',{spot:'T.b6'});n9nNode('T.b7','n9n_third',12.65,1.3,'spot',{spot:'T.b7'});n9nNode('T.lk','n9n_third',15.85,1.4,'spot',{spot:'T.lk'});
  n9nEdge('T.vL','T.a1','T.L');n9nEdge('T.a1','T.b4');n9nEdge('T.a1','T.a2');n9nEdge('T.a2','T.b4');n9nEdge('T.a2','T.b6');n9nEdge('T.a2','T.a3');n9nEdge('T.a3','T.b6');n9nEdge('T.a3','T.b7');n9nEdge('T.a3','T.a4');
  n9nEdge('T.a4','T.b7');n9nEdge('T.a4','T.lk');n9nEdge('T.a4','T.vR','T.R');
  // the sleeper corridor
  n9nNode('S.vL','n9n_sleeper',.75,Z,'gap');n9nNode('S.a1','n9n_sleeper',2.5,Z,'aisle');n9nNode('S.dS1','n9n_sleeper',3.54,1.25,'door',{door:'C_S1'});n9nNode('S.a2','n9n_sleeper',5.0,Z,'aisle');
  n9nNode('S.dS2','n9n_sleeper',6.54,1.25,'door',{door:'C_S2'});n9nNode('S.press','n9n_sleeper',7.45,1.4,'spot',{spot:'S.press'});n9nNode('S.a3','n9n_sleeper',7.9,Z,'aisle');
  n9nNode('S.a4','n9n_sleeper',10.3,Z,'aisle');n9nNode('S.dF1','n9n_sleeper',11.94,1.25,'door',{door:'C_F1'});n9nNode('S.a5','n9n_sleeper',13.4,Z,'aisle');n9nNode('S.dF2','n9n_sleeper',14.94,1.25,'door',{door:'C_F2'});
  n9nNode('S.a6','n9n_sleeper',15.8,Z,'aisle');n9nNode('S.vR','n9n_sleeper',17.25,Z,'gap');
  n9nEdge('S.vL','S.a1','S.L');n9nEdge('S.a1','S.dS1');n9nEdge('S.a1','S.a2');n9nEdge('S.a2','S.dS1');n9nEdge('S.a2','S.dS2');n9nEdge('S.a2','S.a3');n9nEdge('S.a3','S.dS2');n9nEdge('S.a3','S.press');
  n9nEdge('S.a3','S.a4','S.B');n9nEdge('S.a4','S.dF1');n9nEdge('S.a4','S.a5');n9nEdge('S.a5','S.dF1');n9nEdge('S.a5','S.dF2');n9nEdge('S.a5','S.a6');n9nEdge('S.a6','S.dF2');n9nEdge('S.a6','S.vR','S.R');
  // the cabins: inside each, its door (the corridor's door node), the middle, the berth, the wardrobe
  for(const id in N9N_CAB){const [k]=N9N_CAB[id];const p=k.slice(4);n9nNode(p+'.in',k,2.0,1.35,'cabin',{door:id});n9nNode(p+'.berth',k,1.0,1.2,'spot',{spot:p+'.berth'});
    n9nEdge('S.d'+k.slice(5),p+'.in',id);n9nEdge(p+'.in',p+'.berth');if(N9N.spots[p+'.ward']){n9nNode(p+'.ward',k,3.45,1.25,'spot',{spot:p+'.ward'});n9nEdge(p+'.in',p+'.ward');}}
  // the dining car
  n9nNode('D.vL','n9n_dining',.75,Z,'gap');n9nNode('D.a1','n9n_dining',2.8,Z,'aisle');n9nNode('D.a2','n9n_dining',6.4,Z,'aisle');n9nNode('D.a3','n9n_dining',10.2,Z,'aisle');n9nNode('D.a4','n9n_dining',13.6,Z,'aisle');
  n9nNode('D.pan','n9n_dining',15.55,1.5,'aisle');n9nNode('D.vR','n9n_dining',17.25,Z,'gap',{post:1});
  n9nEdge('D.vL','D.a1','D.L');n9nEdge('D.a1','D.a2');n9nEdge('D.a2','D.a3');n9nEdge('D.a3','D.a4');n9nEdge('D.a4','D.pan');n9nEdge('D.pan','D.vR','D.R');n9nEdge('D.a4','D.vR','D.R');
  // the gangways
  n9nEdge('T.vR','S.vL',null,1);n9nEdge('S.vR','D.vL',null,1);
  // the service passage behind the cabins (plan v3 section 4): a crawlway from the hatch at the back of the linen press to the back of
  // cabin F1's wardrobe, round the First-class barrier. Narrow and slow; the ghoul uses it, you do not fit with a lantern (slice 1)
  n9nEdge('S.press','cF1.ward','SVC',4);}
// the car a room belongs to (a cabin is in the sleeper), and the car's place along the train
const n9nCar=k=>/^n9n_c[SF]/.test(k||'')?'n9n_sleeper':k;
const n9nCarIx=k=>N9N.cars.indexOf(n9nCar(k));
// the nearest node in a room to a room-local point (straight distance; the aisle nodes win a tie)
function n9nNear(room,lx,lz,kinds){let best=null,bd=1e9;for(const id in N9N.nodes){const n=N9N.nodes[id];if(n.room!==room)continue;if(kinds&&!kinds.includes(n.k))continue;const d=Math.hypot(n.x-lx,(n.z-lz)*.8);if(d<bd){bd=d;best=id;}}return best;}
// a sound: where, how loud (brakeman_ai.txt section 1). The ghoul reads the queue on its tick; it keeps the loudest few
N9N.sound=function(room,lx,lz,loud,kind){if(!N9N.on||!room)return;N9N.sounds.push({room,x:lx,z:lz,loud,kind,t:N9N.t});if(N9N.sounds.length>24)N9N.sounds.splice(0,N9N.sounds.length-24);};
// ---- moving between rooms: a short fade, as n9rooms.js's car-to-car walk; side 'L' puts you at the left end of the room
function n9nGo(to,lx,lz,dir,after){const T=n9nR(to);if(!T)return;if(N9N.on)N9N.exit={from:S.room,to,x:lx,z:lz,t:N9N.t,fx:dir==='E'?1:dir==='W'?-1:0};S.mode='trans';try{fade(1);SFX.thud(0,.22);}catch(e){}
  setTimeout(()=>{S.room=to;P.x=T.ox+lx;P.z=T.oz+lz;P.dir=dir||'S';P.fx=dir==='E'?1:dir==='W'?-1:0;P.fz=dir==='N'?-1:dir==='S'?1:0;P.anim=null;S.mode='play';try{fade(0);}catch(e){}
    if(!S.first['room_'+to]){S.first['room_'+to]=1;toast(T.name+'.',2);}after&&after();},380);}
// the gangways (walk into the outer end of a vestibule) and the cabins' doors (walk out of a cabin): only while a night run is on
const N9N_NEXT={n9n_third:[null,'n9n_sleeper'],n9n_sleeper:['n9n_third','n9n_dining'],n9n_dining:['n9n_sleeper',null]};
N9N.endDoorT=0;
{const _u=update;update=function(dt){_u.apply(this,arguments);if(!n9nHere()||S.mode!=='play')return;const k=S.room,R=n9nR(k);if(!R)return;
  const lx=P.x-R.ox,lz=P.z-R.oz;N9N.endDoorT=Math.max(0,N9N.endDoorT-dt);
  if(N9N_NEXT[k]&&!N9N.hid){const nx=N9N_NEXT[k];
    if(lx<.5&&lz>.5&&lz<2.6){if(nx[0]){N9N.sound(k,.3,lz,7,'gangway');n9nGo(nx[0],17.3,lz,'W',()=>N9N.sound(nx[0],17.6,lz,7,'gangway'));}else if(!N9N.endDoorT){N9N.endDoorT=4;toast('The end door is locked. Through its glass, the next coach is dark all the way down.',3.2);}}
    else if(lx>R.w-.5&&lz>.5&&lz<2.6){if(nx[1]){N9N.sound(k,17.7,lz,7,'gangway');n9nGo(nx[1],.7,lz,'E',()=>N9N.sound(nx[1],.4,lz,7,'gangway'));}else if(!N9N.endDoorT){N9N.endDoorT=4;toast('The kitchen car’s door is locked. Something on the other side has been at the glass.',3.2);}}}
  // a closed vestibule door: walk into it and it opens (unless bolted, or the barrier is locked)
  for(const id in N9N.doors){const D=N9N.doors[id];if(D.room!==k||D.kind!=='part'||D.open)continue;
    if(Math.abs(lx-D.x)<.46&&lz>.5&&lz<2.5&&((P.fx>.3&&lx<D.x)||(P.fx<-.3&&lx>D.x))&&P.spd>0){
      if(D.locked){if(!N9N.endDoorT){N9N.endDoorT=3;toast(D.chained?'Chained shut, a padlock on the chain. Something has scratched the inside of it.':'Locked. FIRST CLASS PASSENGERS ONLY, on a brass plate. The guard has the key.',3);SFX.deny&&SFX.deny();}}
      else if(D.bolted){if(!N9N.endDoorT){N9N.endDoorT=3;toast('Bolted.',1.6);}}
      else{D.open=true;n9nDoorRect(D);SFX.thud(0,.2);N9N.sound(k,D.x,1.5,9,'door');}}}};}
// leaving a cabin by its door puts you in the corridor in front of it, and its door swings shut behind you on its spring
{const _lr=leaveRoom;leaveRoom=function(){if(n9nHere()&&/^n9n_c[SF]/.test(S.room)){const id='C_'+S.room.slice(5);const D=N9N.doors[id];if(!D)return;
    if(D.bolted){D.bolted=false;}D.open=true;D.t=2.2;N9N.sound('n9n_sleeper',D.x,.9,8,'door');n9nGo('n9n_sleeper',D.x,1.05,'S');return;}
  if(n9nIs(S.room))return;   /* the cars have no way off a moving train */
  return _lr.apply(this,arguments);};}
// a cabin door's spring: it swings shut a moment after anyone goes through (not when it was left ajar)
function n9nDoorsTick(dt){for(const id in N9N.doors){const D=N9N.doors[id];if(D.kind==='cabin'&&D.open&&D.t>0){D.t-=dt;if(D.t<=0&&!D.ajar){D.open=false;SFX.thud(0,S.room===D.room||S.room===D.cab?.16:.05);}}}}
/* ---- drawing what changes: the vestibule doors and the barrier (a column like the shell's end walls, its leaf drawn shut or gone),
   the cabin doors' leaves in the corridor wall (shut, ajar with a crack, or open), the berth curtains, the things to take, lit lamps,
   steam. Pushed into the depth sort like everything else, and lit by the light map like everything else. */
const N9N_COL={post:'#4c1c22',postL:'#66262a',edge:'#a07a2c',leaf:'#5a2a1c',leafL:'#7a3a22',leafD:'#3a1c14',brass:'#cca450',iron:'#2a2a30',ironL:'#6a6a74',cur:'#6e2228',curL:'#8e3436',curD:'#4a141a',glass:'#0d1020'};
function n9nPx(g,x,y,w,h,c){g.fillStyle=c;g.fillRect(Math.round(x),Math.round(y),w,h);}
function n9nDrawPart(D,R,part){const g=ctx2,X=Math.round(sx(R.ox+D.x)),y0=Math.round(sz(R.oz))-64,yd0=Math.round(sz(R.oz+.5)),yd1=Math.round(sz(R.oz+2.5)),y1=Math.round(sz(R.oz+R.d));
  const lf=D.x<9&&!D.barrier;   /* the leaf swings back into the vestibule (the barrier's into First class) */
  if(part==='back'&&n9nBlit(D.barrier?'part_back_barrier':'part_back',X-6,y0))return;if(part==='front'&&n9nBlit('part_front',X-6,y1-30))return;
  if(part==='open'){if(D.open)n9nBlit(lf?'leaf_open_l':'leaf_open_r',lf?X-24:X-2,y0+27);return;}
  if(part==='leaf'&&!D.open&&(D.chained?n9nBlit('leaf_chained',X-10,yd0-4):D.locked?n9nBlit('leaf_locked',X-9,y0+28):n9nBlit(D.bolted?'leaf_bolted':'leaf_shut',X-10,yd0-4)))return;
  if(part==='back'){n9nPx(g,X-6,y0,12,yd0-y0-30,N9N_COL.post);n9nPx(g,X-6,y0,2,yd0-y0-30,N9N_COL.postL);n9nPx(g,X+5,y0,1,yd0-y0-30,N9N_COL.edge);   /* the bulkhead above and behind the doorway */
    if(D.barrier){n9nPx(g,X-5,y0+20,11,7,N9N_COL.edge);n9nPx(g,X-4,y0+21,9,5,N9N_COL.brass);n9nPx(g,X-3,y0+23,7,1,N9N_COL.leafD);}
    n9nPx(g,X-6,yd0-30,12,2,N9N_COL.edge);return;}
  if(part==='front'){n9nPx(g,X-6,yd1-4,12,y1-yd1+4,N9N_COL.post);n9nPx(g,X+5,yd1-4,1,y1-yd1+4,N9N_COL.edge);return;}
  // the leaf, shut: a tall panel across the doorway band, glazed at the top, a brass handle; a bolt bar when bolted; a padlock when locked
  if(D.open)return;const top=yd0-28,h=yd1-top;
  n9nPx(g,X-4,top,8,h,N9N_COL.leaf);n9nPx(g,X-4,top,2,h,N9N_COL.leafL);n9nPx(g,X+3,top,1,h,N9N_COL.leafD);n9nPx(g,X-2,top+4,4,14,N9N_COL.glass);
  n9nPx(g,X-3,top+h*.55,2,3,N9N_COL.brass);
  if(D.bolted){n9nPx(g,X-6,top+h*.42,12,3,N9N_COL.iron);n9nPx(g,X-6,top+h*.42,12,1,N9N_COL.ironL);}
  if(D.locked){n9nPx(g,X-2,top+h*.5,5,5,N9N_COL.edge);n9nPx(g,X-1,top+h*.5-2,3,2,N9N_COL.ironL);}}
function n9nDrawCabDoor(D,R){const g=ctx2,X=Math.round(sx(R.ox+D.x)-11),Y=Math.round(sz(R.oz))-51;
  if(D.open&&!D.ajar)return;const lit=N9N.lamps[D.cab.slice(5)+'.lamp'];const crack=D.ajar?3:0;
  if(n9nBlit('cabdoor_'+(/F/.test(D.id)?'f':'s')+(D.ajar?'_ajar'+(lit&&lit.lit>0?'_lit':''):''),X-1,Y-1))return;
  n9nPx(g,X+crack,Y,22-crack,51,N9N_COL.leaf);n9nPx(g,X+crack,Y,1,51,N9N_COL.leafL);n9nPx(g,X+21,Y,1,51,N9N_COL.leafD);
  for(const [py,ph] of [[4,18],[27,20]]){n9nPx(g,X+crack+3,Y+py,22-crack-6,ph,N9N_COL.leafD);n9nPx(g,X+crack+4,Y+py+1,22-crack-8,ph-2,N9N_COL.leaf);}
  n9nPx(g,X+crack+2,Y+26,2,3,N9N_COL.brass);
  if(crack&&lit&&lit.lit>0)n9nPx(g,X,Y,crack,51,'#ffcf7a');}   // a lamp lit inside shows in the crack
function n9nDrawCurtain(s,R){const g=ctx2,X=Math.round(sx(R.ox+s.x)-25),Y=Math.round(sz(R.oz))-43;const w=51,h=42;
  const a=N9N.t-(s.t||-9),k=s.room==='n9n_third'?'t':'c';
  const near=(N9N.sconces[s.room]||[]).some(([x,on])=>on&&(on!==2||Math.sin(N9N.t*17+x)>.2)&&Math.abs(x-s.x)<1.2)||Object.values(N9N.lamps).some(l=>l.room===s.room&&l.lit>0&&Math.abs(l.x-s.x)<1.2);   /* a lamp burning beside the berth lights its curtain */
  if(n9nBlit('curtain_'+k+(s.shut?(a<.8&&Math.floor(a*8)%2===0?'_sway':''):'_open')+(near?'_lit':''),X-1,Y-1))return;
  if(s.shut){for(let x=0;x<w;x++){const f=Math.sin(x*.7+(s.t||0)*6)*.5+.5,c=f>.66?N9N_COL.curL:f>.3?N9N_COL.cur:N9N_COL.curD;n9nPx(g,X+x,Y+1,1,h-2,c);}
    n9nPx(g,X,Y+h-2,w,1,N9N_COL.curD);}
  else{for(const sx0 of [0,w-6])for(let x=0;x<6;x++)n9nPx(g,X+sx0+x,Y+1,1,h-4,x%2?N9N_COL.cur:N9N_COL.curD);}   // bunched at the two ends
  n9nPx(g,X-1,Y,w+2,1,N9N_COL.brass);}
const N9N_WARD={'T.lk':['locker',15.8,.3],'S.press':['press',7.45,.37],'cF1.ward':['wardrobe',3.45,.37],'cF2.ward':['wardrobe',3.45,.37]};   // spot: [piece, x, z]
function n9nDrawWard(s,R){if(!s.open)return;const w=N9N_WARD[s.id],m=w&&SPR['n9n_'+w[0]];   // a cupboard standing open: its dark inside and the door swung out, over the shut one
  if(m&&n9nBlit(w[0]+'_open',Math.round(sx(R.ox+w[1])-m.ax),Math.round(sz(R.oz+w[2]))-m.ay))return;
  const g=ctx2,X=Math.round(sx(R.ox+s.x)),Y=Math.round(sz(R.oz+s.z-.2));n9nPx(g,X-12,Y-43,24,40,'#0a0608');n9nPx(g,X+12,Y-43,5,41,N9N_COL.leafL);}
const N9N_ICON={oil:[['..k..','.kgk.','kgGgk','kgggk','.kkk.'],{k:'#2a1a10',g:'#c89438',G:'#ffe08a'}],bandage:[['kkkkk','kwwwk','kwrwk','kwwwk','kkkkk'],{k:'#3a2a20',w:'#e8e0cc',r:'#a01818'}],
  key:[['.kk..','k..k.','.kk..','..k..','..kkk','..k.k'],{k:'#c8a040'}],whistle:[['.kk..','kyyk.','kyyykk','.kk..'],{k:'#4a3010',y:'#d8b050'}]};
function n9nDrawItem(it,R){if(it.taken)return;const ic=N9N_ICON[it.kind];if(!ic)return;const g=ctx2,X=Math.round(sx(R.ox+it.x)),Y=Math.round(sz(R.oz+it.z))-(it.z<1.3?18:6);
  const [rows,pal]=ic;rows.forEach((r,j)=>{for(let i=0;i<r.length;i++){const c=pal[r[i]];if(c)n9nPx(g,X-2+i,Y+j,1,1,c);}});
  if(Math.sin(N9N.t*3+it.x)>.85)n9nPx(g,X,Y-1,1,1,'#fff6d8');}
function n9nDrawLamp(l,R){const g=ctx2,X=Math.round(sx(R.ox+l.x)),Y=Math.round(sz(R.oz+l.z))-l.y,on=l.lit>0;   // the cabin's wall lamp, or the table lamp (y < 30)
  if(l.y>=30?n9nBlit(on?'wall_lamp_lit':'wall_lamp',X-4,Y-10):n9nBlit(on?'table_lamp_lit':'table_lamp',X-6,Y-14))return;
  n9nPx(g,X-2,Y,5,6,'#6e4e18');n9nPx(g,X-1,Y+1,3,4,on?(Math.sin(N9N.t*13)>0?'#ffe08a':'#ffb446'):'#2a2620');}
{const _ld=lifeDrawables;lifeDrawables=function(D,t){_ld.apply(this,arguments);if(!n9nHere())return;try{const k=S.room,R=n9nR(k);
  for(const id in N9N.doors){const d=N9N.doors[id];if(d.room!==k)continue;
    if(d.kind==='part'){D.push({z:R.oz+.02,mind:1,draw(){n9nDrawPart(d,R,'back');}});D.push({z:R.oz+.5,mind:1,draw(){n9nDrawPart(d,R,'open');}});D.push({z:R.oz+2.5,mind:1,draw(){n9nDrawPart(d,R,'leaf');}});D.push({z:R.oz+R.d+.4,mind:1,draw(){n9nDrawPart(d,R,'front');}});}
    else D.push({z:R.oz+.01,mind:1,draw(){n9nDrawCabDoor(d,R);}});}
  for(const id in N9N.spots){const s=N9N.spots[id];if(s.room!==k)continue;if(s.kind==='berth')D.push({z:R.oz+.03,mind:1,draw(){n9nDrawCurtain(s,R);}});else D.push({z:R.oz+(N9N_WARD[s.id]?N9N_WARD[s.id][2]+.005:s.z+.01),mind:1,draw(){n9nDrawWard(s,R);}});}
  for(const id in N9N.items){const it=N9N.items[id];if(it.room===k&&!it.taken)D.push({z:R.oz+it.z+.02,mind:1,draw(){n9nDrawItem(it,R);}});}
  for(const id in N9N.lamps){const l=N9N.lamps[id];if(l.room===k)D.push({z:R.oz+l.z+.03,mind:1,draw(){n9nDrawLamp(l,R);}});}
  (N9N.sconces[k]||[]).forEach(([x,on],i)=>{if(!on)return;D.push({z:R.oz+.004,mind:1,draw(){if(on===2&&!(Math.sin(N9N.t*17+x)>.2))return;n9nBlit('lamp_'+k.slice(4)+'_'+i,Math.round(sx(R.ox+x))-45,Math.round(sz(R.oz))-56);}});});
  if(N9N.gore)for(const p of N9N.gore)if(p.room===k)D.push({z:R.oz+(p.z||0),mind:1,draw(){p.draw(R);}});}catch(e){}};}
/* ---- the light: the train's own, in place of interior.js's room light while a night run is on. Deep dark (as the mine: the light map
   starts from black), the burning wall lamps (a small warm pool each, one or two flickering), lamps you have lit, and moonlight through
   the near windows in pale bars on the floor. Your lantern is drawn by lights364.js as everywhere. */
{const _nd=nightDeep;nightDeep=function(dt){const k=_nd.apply(this,arguments);if(n9nHere()&&nightK>.5){NIGHT.dk=1;return 1;}return k;};}
{const _ml=nightMoonLevel;nightMoonLevel=function(){if(n9nHere())return .16;return _ml.apply(this,arguments);};}
{const _il=interiorLight;interiorLight=function(L){if(!n9nHere())return _il.apply(this,arguments);try{n9nLight(L);}catch(e){}};}
function n9nLight(L){const k=S.room,R=n9nR(k),t=N9N.t;
  (N9N.sconces[k]||[]).forEach(([x,on],i)=>{if(!on)return;const fl=on===2?(Math.sin(t*17+x)>.2?1:.25):.92+.08*Math.sin(t*5+x*3);const X=sx(R.ox+x),Y=sz(R.oz)-33;
    glowAt(X,Y,16,[255,214,150],.8*fl);glowAt(X,Y+20,46,[255,170,90],.32*fl);nightPool(lctx,X,sz(R.oz+.6),1.9*PPM,.5*fl,NIGHT_LCOL,.5);
    const pp=(N9N_POOL[k]||[])[i]||[28,16];nightPool(lctx,X,sz(R.oz)+pp[1]*.3,pp[0]*1.15,.95*fl,NIGHT_LCOL,Math.max(.3,Math.min(.9,pp[1]*1.4/pp[0])));});   /* the lamp's own pool at the wall's foot, matching the drawn one */
  for(const id in N9N.lamps){const l=N9N.lamps[id];if(l.room!==k||!(l.lit>0))continue;const fl=.9+.1*Math.sin(t*9);const X=sx(R.ox+l.x),Y=sz(R.oz+l.z)-l.y+3;
    glowAt(X,Y,14,[255,230,170],.95*fl);nightPool(lctx,X,sz(R.oz+l.z+.4),3.2*PPM,.85*fl,NIGHT_LCOL,.6);}
  if(!/^n9n_c[SF]/.test(k)){lctx.fillStyle='rgba(120,140,190,.10)';for(let x=1.9;x<R.w-1.5;x+=2.6){const X=Math.round(sx(R.ox+x)),Y=Math.round(sz(R.oz+R.d))-14;lctx.beginPath();lctx.moveTo(X,Y);lctx.lineTo(X+30,Y);lctx.lineTo(X+22,Y-26);lctx.lineTo(X-8,Y-26);lctx.closePath();lctx.fill();}}
  if(N9N.steam)for(const s of N9N.steam){if(s.room!==k)continue;glowAt(sx(R.ox+s.x),sz(R.oz+s.z)-20,60,[200,210,220],.25*Math.max(0,s.t/2));}}
// the doors' springs and the lamps' oil, each frame while a run is on
{const _u=update;update=function(dt){_u.apply(this,arguments);if(!N9N.on)return;if(S.mode==='play'||S.mode==='scare')N9N.t+=dt;
  n9nDoorsTick(dt);for(const id in N9N.lamps){const l=N9N.lamps[id];if(l.lit>0){l.lit-=dt;if(l.lit<=0){l.lit=0;if(S.room===l.room)toast('The lamp gutters out.',2);}}}
  for(const id in N9N.valves){const v=N9N.valves[id];if(v.cd>0)v.cd-=dt;}
  if(N9N.steam){for(const s of N9N.steam)s.t-=dt;N9N.steam=N9N.steam.filter(s=>s.t>0);}};}
// reset the night's furniture to how a run starts: doors, curtains, items, lamps
function n9nReset(){for(const id in N9N.doors){const D=N9N.doors[id];D.open=D.kind!=='cabin'&&!D.barrier&&!D.chained;D.bolted=!!D.chained;D.locked=!!D.barrier||!!D.chained;D.broken=false;D.ajar=0;D.t=0;if(D.rect||D.posts)n9nDoorRect(D);}
  for(const id in N9N.spots){const s=N9N.spots[id];s.shut=s.kind==='berth'?(id==='T.b4'?1:0):1;s.open=0;}N9N.spots['T.b7'].shut=0;
  for(const id in N9N.items)N9N.items[id].taken=false;for(const id in N9N.lamps)N9N.lamps[id].lit=0;for(const id in N9N.valves)N9N.valves[id].cd=0;
  N9N.sconces.n9n_dining=[[2.3,1],[5.4,0],[9.4,1],[12.47,0],[14.84,2]];N9N.sconces.n9n_third=[[4.95,1],[9.85,0],[13.6,2]];N9N.sounds=[];N9N.steam=[];N9N.hid=null;}
window.__n9nRooms={N:N9N,go:n9nGo,near:n9nNear,litAt:n9nLitAt,W:n9nW,L:n9nL};
