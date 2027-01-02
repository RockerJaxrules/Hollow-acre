/* ================= new pictures in old things' places, behind ?v3=1 (docs/V3_BUILD.md; the owner's decision 102). A table, and the few
   lines that read it. Whatever stood in the valley under an old name keeps its place, its solid part and what it does; only its picture
   changes, everywhere at once.
   art3(name,[w,h,foot x,foot y],more)   the game's sprite v3_<name>, from spr/v3/<name>.png. more: any of a sprite's own fields;
                                         moon:1 when there is a <name>_moon.png (its cold edge by night)
   SWAP3   old name: [new picture,w,h,foot x,foot y,more]. foot = the px of the picture that stands on the ground at the thing's place;
           what else touches the ground is in spr/v3/touch.json. more.n = the picture for the night (a lit window), or none.
           The old picture's own steps and smoke go with it: a new house has its step drawn on, and more.chim says where it smokes
   Old names that share a picture are written side by side: 'a b c'. Not in here: people, animals, the ground, the rooms (rooms3.js).
   ================= */
function img3(src,then){if(IMG[src]){then&&then(IMG[src]);return;}const im=new Image();im.onload=()=>{IMG[src]=im;then&&then(im);};
  im.onerror=()=>{if(typeof PACK!=='undefined'&&PACK[src]&&im.src!==PACK[src]){im.src=PACK[src];return;}console.warn('no art: '+src);};im.src=src+'?b='+BUILD_ID;}
function art3(k,q,more){const m=Object.assign({src:'spr/v3/'+k+'.png',fw:q[0],fh:q[1],ax:q[2],ay:q[3],foot:[0,0,0,0]},more||{});if(m.moon===1)m.moon='spr/v3/'+k+'_moon.png';SPR['v3_'+k]=m;
  for(const src of [m.src,m.moon])if(src)img3(src);return m;}
const SWAP3={
  'barn_b barn':['barn',268,248,134,238,{moon:1,foot:[-3.6,-3.4,3.6,0]}],
  'silo':['silo',76,214,38,206,{moon:1}],
  'windpump':['windpump',84,200,36,192,{moon:1}],
  'blades':['blades',72,72,36,64,{moon:1,clips:{a:{S:[0,48]}}}],
  'shed':['shed',118,134,57,124,{moon:1,foot:[-1.2,-1.1,1.2,0]}],
  'shed_b':['woodshed',118,104,57,95,{moon:1,foot:[-1.5,-1,1.5,0]}],
  'cart':['cart',104,72,54,66,{moon:1}],
  'plough l35_plough':['plough',78,50,36,46,{moon:1}],
  'hay hay_b':['bale',70,50,34,44,{moon:1}],
  'barrel barrel_b':['barrel',34,40,17,36,{moon:1}],
  'crate crate_b':['crate',38,38,19,34,{moon:1}],
  'sacks':['sacks',52,44,24,41,{moon:1}],
  'firewood':['firewood',62,40,31,36,{moon:1}],
  'lumber':['lumber',66,34,33,30,{moon:1}],
  'bucket':['bucket',26,30,13,26,{moon:1}],
  'choppingblock':['chopping_block',56,50,22,45,{moon:1}],
  'pumpkin':['pumpkin',30,28,15,24,{moon:1}],
  'pumpkin_b':['pumpkin_pale',30,28,15,24,{moon:1}],
  'jack':['jack',30,28,15,24,{moon:1}],
  'drum':['drums',50,46,25,41,{moon:1}],
  'tyres':['tyres',58,46,28,41,{moon:1}],
  'wheel':['cartwheel',60,62,28,57,{moon:1}],
  'clothesline clothesline_b':['clothesline',142,78,71,72,{moon:1}],
  'anvil':['anvil',54,48,26,43,{moon:1}],
  'parkbench':['bench',72,48,36,43,{moon:1}],
  'lamp':['lamp_post',32,92,16,88,{moon:1,n:'lamp_post_lit'}],
  'st_church':['sign_church',60,84,29,80,{moon:1}],
  'st_hill':['sign_hill',60,84,29,80,{moon:1}],
  'st_main':['sign_main',60,84,29,80,{moon:1}],
  'birdbath':['birdbath',38,50,19,45,{moon:1}],
  'g_coffins':['coffins',100,66,50,61,{moon:1,foot:[-1.5,-.7,1.5,0]}],
  'trashcan':['bin',32,44,16,40,{moon:1}],
  // the houses (docs/WHO_LIVES_WHERE.md); tools/art2x/reset/town2_f.py
  'house_d':['silas',252,214,122,202,{moon:1,n:'silas_lit',foot:[-3,-3.3,3.8,0],chim:[-67,-193]}],
  'schoolhouse':['school',304,296,152,284,{moon:1,foot:[-3.9,-3.3,3.9,0]}],   // nobody there after four: dark by night
  'shop_carp':['nell',236,256,122,244,{moon:1,n:'nell_lit',foot:[-3.1,-3.3,3.1,0],chim:[61,-236]}],
  'h_dunn':['sheriff',260,250,130,238,{moon:1,n:'sheriff_lit',foot:[-3.3,-3.3,3.4,0],chim:[24,-227]}],
  'h_fenn':['mill',304,268,118,256,{moon:1,n:'mill_lit',foot:[-2.9,-3.3,5.7,0],chim:[-50,-199]}],
  'h_vance':['cottage',236,222,112,210,{moon:1,n:'cottage_lit',foot:[-2.6,-3.2,2.9,0],chim:[62,-197]}],
  'h_thorne':['hut',268,196,104,184,{moon:1,n:'hut_lit',foot:[-2.8,-3,5,0],chim:[42,-153]}],
  'wk_pike':['boathouse',280,236,112,224,{moon:1,n:'boathouse_lit',foot:[-2.5,-3.2,4.9,0],chim:[-57,-177]}],
  'barn_c':['ciderbarn',296,256,148,244,{moon:1,foot:[-3.5,-3.4,3.5,0]}],
  'watertower':['watertower',176,444,88,434,{moon:1,n:'watertower_lit'}],
  'inn':['inn',400,304,200,292,{moon:1,n:'inn_lit',foot:[-5.3,-3.5,5.4,0],chim:[-130,-272]}],
  'wk_house_a':['surgery',248,256,124,244,{moon:1,n:'surgery_lit',foot:[-3,-3.3,3,0],chim:[62,-228]}],
  'wk_house_b':['printer',240,256,120,244,{moon:1,foot:[-2.9,-3.3,3.1,0]}],   // nobody lives over the press: dark by night
  'wk_house_d':['kerrigan',292,214,136,202,{moon:1,n:'kerrigan_lit',foot:[-3.4,-3.2,4.6,0],chim:[71,-190]}],
  'wk_ward':['iris',212,262,106,250,{moon:1,n:'iris_lit',foot:[-2.2,-3.2,2.3,0],chim:[52,-204]}],
  'wk_chapel':['chapel',300,400,150,388,{moon:1,n:'chapel_lit',foot:[-3.6,-3.6,3.6,0]}],
  'rg_hut':['mosshut',208,206,96,194,{moon:1,n:'mosshut_lit',foot:[-2.3,-2.4,2.5,0],chim:[45,-173]}],
  'rg_home':['rest',468,348,234,336,{moon:1,foot:[-6.5,-4,6.5,0]}],   // nobody: not one light in it
  'townhall':['hall',372,340,186,326,{moon:1,n:'hall_lit',foot:[-5.1,-4,5.1,0]}],
  'rg_motel':['motel',420,196,210,184,{moon:1,n:'motel_lit',foot:[-5.9,-3.4,5.9,0]}],
  'rg_motelsign':['motelsign',104,172,52,166,{moon:1,n:'motelsign_lit'}],
  'rg_countysign':['countysign',116,100,58,95,{moon:1}],
  'phone_booth':['booth',44,94,22,89,{moon:1,n:'booth_lit'}],
  'rg_car_a':['car_sedan',134,66,67,60,{moon:1}],
  'rg_car_b':['car_wagon',134,66,67,60,{moon:1}],
  'rg_car_c':['car_coupe',134,66,67,60,{moon:1}],
  // by the roads, the water and the old places (reset/wayside_f.py)
  'rg_marker_0':['marker_a',26,38,13,34,{moon:1}],'rg_marker_1':['marker_b',30,36,14,32,{moon:1}],'rg_marker_2':['marker_c',28,34,14,30,{moon:1}],
  'rg_chimney':['hearth',72,130,36,122,{moon:1}],'rg_den':['den',100,72,50,65,{moon:1}],'rg_oldwell':['oldwell',76,58,38,52,{moon:1}],'rg_peat':['peat',54,40,27,35,{moon:1}],
  'stonewall':['drywall_a',72,42,0,36,{moon:1}],'stonewall_b':['drywall_b',72,42,0,36,{moon:1}],'tarp':['tarp',80,48,40,42,{moon:1}],'rg_swing':['swing',112,96,56,90,{moon:1}],
  'wk_boat':['boat',96,44,48,38,{moon:1}],'wk_nets':['nets',92,76,46,70,{moon:1}],'wk_trap':['eeltrap',40,30,20,25,{moon:1}],'wk_rope':['coil',34,22,17,18,{moon:1}],
  'wk_rack':['rack',84,70,42,64,{moon:1}],'wk_stall':['stall',108,100,54,94,{moon:1}],'wk_lamp':['wlamp',40,96,14,90,{moon:1,n:'wlamp_lit'}],'wk_bell':['bell',80,122,40,116,{moon:1}],
  'dock':['dock',70,140,35,70,{moon:1}],'deck':['halt_deck',212,100,106,92,{moon:1}],'rg_gate':['gate_iron',152,124,76,118,{moon:1}],
  'mineportal':['mineportal',112,108,56,102,{moon:1}],'mine_lift':['minelift',96,112,48,106,{moon:1}],'memorial':['obelisk',68,122,34,115,{moon:1}],
  'f_scale':['applescale',60,82,30,76,{moon:1}],'applespill':['applespill',66,38,33,33,{moon:1}],'gardenbed':['bed_a',88,54,44,49,{moon:1}],'gardenbed_b':['bed_b',88,54,44,49,{moon:1}],
  'picket_h':['picket',70,34,0,31,{moon:1}],'picket_v':['picket_v',16,72,7,69,{moon:1}],'f_lanterns':['lanternline',144,124,72,118,{moon:1,n:'lanternline_lit'}],
  // the rim and the empty house (reset/halt_f.py). empty_open is the empty house after the epilogue: v3Empty(true) hangs it
  'house_c2':['halt',300,214,150,202,{moon:1,n:'halt_lit',foot:[-4,-3.2,4,0]}],
  'house_a2':['empty',252,236,126,224,{moon:1,foot:[-3,-3.3,3,0]}],
  'shop_bait':['bait',220,236,106,224,{moon:1,n:'bait_lit',foot:[-2.9,-3.3,3.2,0],chim:[42,-198]}],
  'board':['noticeboard',84,80,42,75,{moon:1}],'f2_table':['trestle',72,52,36,46,{moon:1}],'f2_table2':['trestle_b',72,52,36,46,{moon:1}],'hydrant':['hydrant',28,36,13,32,{moon:1}],
  'rg_scare_a':['scare_a',72,98,36,92,{moon:1}],'rg_scare_b':['scare_b',72,98,36,92,{moon:1}],'rg_scare_c':['scare_c',72,98,36,92,{moon:1}],'rg_dolltree_a':['dolltree',212,176,106,164,{moon:1}],'rg_dolltree_b':['dolltree_b',124,128,62,118,{moon:1}],
  'rg_tower':['firewatch',150,356,75,348,{moon:1,n:'firewatch_lit'}],
};
/* The boards along the roads: put together here, whatever they say, from two small sheets (tools/art2x/reset/signs_f.py): the board (sign_bits) and the letters
   (sign_letters). Long words go on two lines. SIGN3.own = a board that has a picture of its own. */
const SIGN3={o:"ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.-&?$'",w:'444444441444544444454554444244444444135441',own:{'HOLLOW ACRE':['sign_farm',74,78,12,74,{moon:1}]},cw:7,bw:160};
function sign3(label,flip){const red=label[0]==='!',L=(red?label.slice(1):label).toUpperCase().replace(/[’‘]/g,"'").replace(/[^A-Z0-9 .\-&?$'·]/g,''),key='sign:'+label+(flip==='plain'?':P':flip?':L':'');if(SPR[key])return key;
  const own=SIGN3.own[L];if(own){SPR[key]=art3(own[0],own.slice(1,5),Object.assign({foot:[-.15,-.1,.15,0]},own[5]));return key;}
  const cw=c=>c===' '?4:+SIGN3.w[SIGN3.o.indexOf(c)]+1,wd=s=>[...s].reduce((n,c)=>n+cw(c),0)-1;let T=L.split('·').map(s=>s.trim()).filter(Boolean).slice(0,2);
  if(T.length===1&&wd(T[0])>92){const s=T[0];let k=-1;for(let i=0;i<s.length;i++)if(s[i]===' '&&(k<0||Math.abs(i-s.length/2)<Math.abs(k-s.length/2)))k=i;if(k>0)T=[s.slice(0,k),s.slice(k+1)];}
  const two=T.length>1,H=two?27:17,bw=Math.min(SIGN3.bw,Math.max(34,...T.map(wd))+16),tip=flip==='plain'?0:11,bx=flip===true||flip==='left'||(flip&&flip!=='plain')?tip:0,w=bw+tip,h=two?62:58,posts=bw>66?[bx+Math.round(bw*.2)-5,bx+Math.round(bw*.8)-5]:[bx+Math.round(bw/2)-5];
  const make=night=>{const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d'),e=night?'_moon':'';
    img3('spr/v3/sign_bits'+e+'.png',B=>img3('spr/v3/sign_letters.png',A=>{const y=two?20:0,n=Math.floor(bw/2);for(const x of posts)g.drawImage(B,0,50,10,56,x,h-56,10,56);
      if(night)g.clearRect(bx,1,bw,H);g.drawImage(B,0,y,n,H,bx,1,n,H);g.drawImage(B,SIGN3.bw-(bw-n),y,bw-n,H,bx+n,1,bw-n,H);
      if(tip){if(bx)g.drawImage(B,180,y,12,H,0,1,12,H);else g.drawImage(B,164,y,12,H,bw-1,1,12,H);}if(night)return;
      T.forEach((s,i)=>{let X=bx+Math.round((bw-wd(s))/2);for(const ch of s){if(ch!==' ')g.drawImage(A,SIGN3.o.indexOf(ch)*SIGN3.cw,0,SIGN3.cw,9,X,(two?4+i*13:6),SIGN3.cw,9);X+=cw(ch);}});
      if(red){const d=g.getImageData(0,1,w,H),D=d.data;for(let i=0;i<D.length;i+=4)if(D[i]>205&&D[i+1]>195){D[i]=196;D[i+1]=44;D[i+2]=34;}g.putImageData(d,0,1);}}));return c;};
  IMG[key]=make(0);IMG[key+':moon']=make(1);SPR[key]={src:key,moon:key+':moon',fw:w,fh:h,ax:posts.length>1?(posts[0]+posts[1])/2+5:posts[0]+5,ay:h-2,foot:[-.15,-.1,.15,0]};return key;}
if(V3.on&&typeof signSprite==='function')signSprite=sign3;   // every board the world asks for, from here on
if(V3.on){for(const [ks,[to,w,h,x,y,more]] of Object.entries(SWAP3)){const o=Object.assign({},more),n=o.n;delete o.n;const m=art3(to,[w,h,x,y],o),N=n?art3(n,[w,h,x,y],Object.assign({},o,o.moon?{moon:m.moon}:{})):null;
    for(const k of ks.split(' ')){const was=SPR[k];if(!was)continue;SPR[k]=Object.assign({},was,m,{foot:o.foot||was.foot,steps:null,door_w:0,chim:o.chim||null});if(N)SPR[k+'_n']=Object.assign({},SPR[k],N,{foot:SPR[k].foot});else delete SPR[k+'_n'];
      if(typeof HD!=='undefined'){if(HD.spr)delete HD.spr[k];if(HD.lazy)delete HD.lazy[k];}}}
  // old fences and boxes whose new pictures have hung elsewhere in the valley from the start (their tables: valley3.js)
  for(const [k,to] of Object.entries({fence_h:'fence_h_a',fence_v:'fence_v_a',rgiron_h:'iron_a',rgiron_v:'iron_away_a',planter:'planter',mailbox:'mailbox'})){const m=SPR['v3_'+to];if(SPR[k]&&m)SPR[k]=Object.assign({},SPR[k],m);}
  // the empty house once somebody lives in it again: the same foot, shutters back, its windows lit by night
  {const Q=[252,236,126,224],f=[-3,-3.3,3,0];art3('empty_open',Q,{moon:1,foot:f});SPR.v3_empty_open_n=art3('empty_open_lit',Q,{moon:'spr/v3/empty_open_moon.png',foot:f});}
  window.v3Empty=on=>{for(const o of OBJ)if(o.spr==='house_a2'||o.spr==='v3_empty_open'){o.spr=on?'v3_empty_open':'house_a2';o.night=on?'v3_empty_open_n':null;}};
  if(typeof val3Clock==='function')val3Clock=function(){const a=IMG[SPR.townhall.src];if(a)a.v3clock=1;};   // the new town hall has its own clock, stopped at two
  // pictures the valley asks for by these names (it drew its own stand-ins for the stones), or that the code below hangs: [w,h,foot x,foot y]
  const MORE3={halt_deck_b:[212,100,106,92],boat_w:[96,44,48,38],share:[52,30,26,19],bound_1:[44,62,21,56],bound_2:[44,62,21,56],bound_3:[44,62,21,56],bound_4:[44,62,21,56],bound_5:[44,62,21,56],bound_6:[44,62,21,56],bound_7:[44,62,21,56],bound_8:[44,62,21,56],workbench:[100,76,50,71],ninenames:[96,84,48,78]};
  for(const [n,q] of Object.entries(MORE3))art3(n,q,{moon:1});
  // things put beside a swapped one, that no old thing stands for: [picture,w,h,foot x,foot y,x,z,solid half width]
  const ADD3=[['signal',56,176,20,168,306.4,-55.6,.2],['coffin_lean',36,60,14,54,190.86,-41.5,.3]];   // Silas's third, against his shed's wall
  // houses no old one stood for: [picture,w,h,foot x,foot y,x,z,its solid foot,the chimney's mouth]. They close at night like the others; the way in is shut, there's no room behind them
  const HOUSE3=[['orchard',272,250,128,238,66,83.6,[-3.2,-3.3,4.1,0],[64,-224]],['gas',312,216,126,204,-150,29,[-3.4,-3.2,5.5,0],null],['signalbox',172,226,76,214,290.6,-56.2,[-1.8,-2.2,2.9,0],null]];
  for(const [n,w,h,fx,fy,,,f,ch] of HOUSE3){art3(n,[w,h,fx,fy],{moon:1,foot:f,chim:ch});SPR['v3_'+n+'_n']=art3(n+'_lit',[w,h,fx,fy],{moon:'spr/v3/'+n+'_moon.png',foot:f,chim:ch});}
  for(const [n,,,,,x,z] of HOUSE3)V3B.push(['v3_'+n,x,z,{porch:false}]);   // built with the valley's own houses, so what grows wild keeps clear of them
  for(const [n,w,h,fx,fy] of ADD3)art3(n,[w,h,fx,fy],{moon:1});{const e=V3B.find(q=>q[0]==='house_a2');if(e)e[3].porch=false;}   // no pumpkins on an empty house's step
  {const _vg=val3Bushes;val3Bushes=function(){for(const [n,,,,,x,z,b] of ADD3){obj('v3_'+n,x,z,{kind:'prop',noCol:1});if(b)addRect(x-b,z-.3,x+b,z);}
    for(const o of OBJ)if(o.spr==='deck'&&OBJ.some(q=>q.spr==='deck'&&q!==o&&Math.abs(q.x-o.x)<.1&&q.z>o.z&&q.z-o.z<3.3))o.spr='v3_halt_deck_b';   // a platform two rows deep has one front edge
    for(const o of OBJ)if(!o.room&&o.x<600){if(o.spr==='in_bench')o.spr=SPR.bench3_work?'bench3_work':'v3_workbench';else if(o.spr==='l35_plough'&&SPR.v3_plough)o.spr='v3_plough';else if(o.spr==='memorial'&&o.z<-200){o.spr='v3_ninenames';addRect(o.x-1.3,o.z-.5,o.x+1.3,o.z);}}   // a room's bench out in the yard, and Lower Marrow's own stone
    // a boat lies on the bank or in the water, never half of each: one that is half and half is pushed off, to the nearest place clear of the docks and of the rest
    {const wet=(x,z)=>[-1.4,0,1.4].every(d=>t3Wet(x+d,z-.1)&&t3Wet(x+d,z-.7)),clear=(x,z,o)=>!OBJ.some(q=>q!==o&&Math.abs(q.x-x)<(q.spr==='dock'?3:1.9)&&q.z>z-1.2&&q.z<z+(q.spr==='dock'?4.6:1));
    for(const o of OBJ)if(o.spr==='wk_boat'){if(![-1.2,0,1.2].some(d=>t3Wet(o.x+d,o.z-.2)))continue;let b=null;for(let j=-8;j<=8;j++)for(let i=-10;i<=10;i++){const x=o.x+i*.25,z=o.z+j*.25,d=Math.hypot(i,j*1.2);if((!b||d<b[2])&&wet(x,z)&&clear(x,z,o))b=[x,z,d];}
      if(!b)continue;const R=rects.find(q=>Math.abs((q.x0+q.x1)/2-o.x)<.2&&Math.abs(q.z1-o.z)<.1);if(R){R.x0+=b[0]-o.x;R.x1+=b[0]-o.x;R.z0+=b[1]-o.z;R.z1+=b[1]-o.z;}o.x=b[0];o.z=b[1];o.spr='v3_boat_w';}}
    for(let i=OBJ.length;i--;)if(OBJ[i].spr==='shed_b'&&Math.hypot(OBJ[i].x-290.6,OBJ[i].z+56)<.6)OBJ.splice(i,1);return _vg.apply(this,arguments);};}   // the halt's signal box stands where that shed stood
  // one sun: the light comes from the top left at every hour, so every shadow falls down and to the right, a building's, a stone's and a tree's alike. This is the
  // only place that says which way (depth.js throws them, and keeps a tree's a little shorter). A room's own light and a lantern's shadows are left as they are
  if(typeof sunState==='function'){const _ss=sunState;sunState=function(){const s=_ss.apply(this,arguments);if(s&&!s.lamp&&!S.room){const t=Math.min(1,Math.abs(S.hour-12.5)/6);s.sx=.42+t*.26;s.sy=.3+t*.05;}return s;};}
  // lights that aren't windows (a house's panes are lit by valley3.js): the motel's sign keeps every lit part of its night picture bright; the sheriff's lamp is blue.
  // [the thing's old name, its pictures by day and by night (or none), [dx,dy,radius,colour,strength] from its foot]
  const GLOW3=[['rg_motelsign','motelsign','motelsign_lit',[[-27,-132,34,[90,220,140],.4],[14,-132,40,[255,206,130],.42],[0,-86,34,[255,70,50],.5]]],['v3_gas','gas','gas_lit',[[124,-131,44,[255,120,80],.5],[110,-78,26,[255,226,160],.45],[138,-78,26,[255,226,160],.45]]],['watertower',null,null,[[0,-429,26,[255,70,50],.7]]],['h_dunn',null,null,[[0,-78,26,[120,190,255],.75],[0,-40,54,[90,150,220],.3]]]];
  const GLP={};const glow3Pic=(a,b)=>{const k=a+'/'+b;if(GLP[k])return GLP[k];const A=IMG['spr/v3/'+a+'.png'],B=IMG['spr/v3/'+b+'.png'];if(!A||!B)return null;const c=document.createElement('canvas');c.width=A.width;c.height=A.height;const g=c.getContext('2d',{willReadFrequently:true}),px=im=>{g.clearRect(0,0,c.width,c.height);g.drawImage(im,0,0);return g.getImageData(0,0,c.width,c.height);};
    const p=px(A).data,q=px(B),D=q.data;for(let i=0;i<D.length;i+=4){const on=D[i+3]&&(D[i]!==p[i]||D[i+1]!==p[i+1]||D[i+2]!==p[i+2])&&Math.max(D[i],D[i+1])>110;D[i]=D[i+1]=D[i+2]=255;D[i+3]=on?255:0;}g.putImageData(q,0,0);return GLP[k]=c;};
  if(typeof lifeLight==='function'){let at=null,n=-1;const _ll=lifeLight;lifeLight=function(t,L){const r=_ll.apply(this,arguments);if(S.room||S.mode==='title'||L<.05)return r;
    if(!at||n!==OBJ.length){n=OBJ.length;at=[];for(const g of GLOW3)for(const o of OBJ)if((o.spr===g[0]||o.spr===g[0]+'_n')&&!o.hide){o.glow=0;at.push([o,g]);}}
    for(const [o,g] of at){const X=Math.round(sx(o.x)),Y=Math.round(sz(o.z)),m=SPR[g[0]];if(o.hide||!m||X<-200||X>VW+200||Y<-20||Y>VH+260)continue;const f=1+Math.sin(t*2.3)*.02+(Math.sin(t*1.7)>.985?-.35:0),c=g[1]&&glow3Pic(g[1],g[2]);
      if(c){lctx.save();lctx.globalAlpha=Math.min(1,.86*L*f);lctx.drawImage(c,X-m.ax,Y-m.ay);lctx.restore();}for(const [a,b,q,k,v] of g[3])glowAt(X+a,Y+b,q,k,v*L*(g[1]?f:1));}return r;};}
  if(typeof S98!=='undefined')S98.memDone=true;   // the memorial is its own new picture, not the read-up's old drawing made small
  if(typeof w4SignVar==='function')w4SignVar=()=>false;   // the old first night's trick with that sign (its NO painted out) knows only the old picture
  v3Part('swap3');}
