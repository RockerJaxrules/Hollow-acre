/* ================= the new valley itself, ?v3=1 only (docs/V3_BUILD.md; the ground is terrain3.js). What stands on the new ground, and the
   change-over from the old valley:
   - the old valley is taken off the map once it has been set up (its rooms stay: they are the insides of the new buildings), and what
     belonged to a building goes with it: V3MOVE says where each old front stands now, and its door, its room, its notices and its people's
     places move by the same step, so the shops, the homes and the townsfolk's days work as they always have, in the new streets;
   - V3B lists the buildings, val3Farm, val3Hill, val3Town, ... set out each place by hand; the woods, the corn and the undergrowth are grown
     a patch of 24 paces at a time near the camera, the same every time, and taken away again behind you;
   - PLACE_MARKS (place2.js) is filled in here: v3At('churchyard','grave');
   - a new game starts here, and saves apart from the old farm, which is never touched.
     val3Path(x,z,tx,tz)   the way on foot between two spots, as points (the streets, round what is in the way)
     val3Walk(n,id,mark)   send a townsperson there on foot      val3Redo()  lay the patches near you again
   ================= */
const VAL3={W:24,pat:new Map(),built:false,stat:[],night:0,t:0};
// every mark: where to stand, look from, or put something. In rooms the marks are found when they are asked for (the farmhouse's room changes as it grows)
const v3Marks=(id,o)=>{const m=PLACE_MARKS[id]||(PLACE_MARKS[id]={});Object.defineProperties(m,Object.getOwnPropertyDescriptors(o));return m;};
const val3Furn=(room,re,dx,dz)=>{const R=ROOMS[room];if(!R)return null;const o=OBJ.find(q=>q.room===room&&re.test(q.spr)&&!q.hide);return o?[o.x+(dx||0),o.z+(dz===undefined?.55:dz)]:[R.ox+(R.w||6)/2,R.oz+(R.d||6)/2];};
const val3Room=(room,lx,lz)=>{const R=ROOMS[room];return R?[R.ox+lx,R.oz+lz]:null;};
const val3Ring=(cx,cz,rx,rz,n,a0,a1)=>{const o=[];for(let i=0;i<n;i++){const a=a0+(a1-a0)*(n>1?i/(n-1):0);o.push([+(cx+Math.cos(a)*rx).toFixed(2),+(cz+Math.sin(a)*rz).toFixed(2)]);}return o;};
const val3Named=(pre,L)=>Object.fromEntries(L.map((p,i)=>[pre+(i+1),p]));
{ // ---- the first evening's places (positions in paces; +z is toward the camera)
  const G=[178.4,-42.2];   // the grave: its middle
  // the mourners stand round the grave in two arcs, open at the front so the camera sees the coffin go down; Hale at its head
  const near=val3Ring(G[0],G[1]+.2,3.1,2.1,11,Math.PI*.86,Math.PI*2.14),far=val3Ring(G[0],G[1]+.1,4.9,3.5,14,Math.PI*.9,Math.PI*2.1);
  v3Marks('churchyard',Object.assign({view:[178.4,-42.6],grave:G,grave_edge:[178.4,-40.7],pastor:[178.4,-44.1],coffin:[178.4,-42.2],gate:[178,-35.2],in:[178,-36.8],start:[172,-33.6],you:[178.4,-40.7],silas:[175.9,-43.2],hollis:[181,-43.2],caitlyn:[181.2,-40.3],everett:[182.1,-40.5],bearer1:[176.6,-42.6],bearer2:[180.2,-42.6],shed:[186,-38.6],dug1:[173.6,-47],dug2:[171.8,-47]},
    val3Named('stand',near.concat(far)),val3Named('crow',[[171.6,-49.6],[173.4,-49.6],[175.2,-49.6],[177.6,-49.6],[179.2,-49.6],[181.6,-49.6],[183.5,-49.6],[185.4,-49.6]])));
  v3Marks('church',{door:[158,-32.9],step:[158,-32],stair_top:[152,-29.6],stair_foot:[151,-19.6],view:[156,-33.6]});
  v3Marks('parsonage',{door:[142,-30.9],step:[142,-30.2],view:[142,-32]});
  v3Marks('coyle_store',{door:[116,21],step:[116,21.7],porch1:[113.4,21.7],porch2:[118.6,21.7],light:[118.4,20.9],truck:[122.6,23],view:[116,21.4],back:[116,15.4],
    get in_door(){const R=ROOMS.store;return R?[R.ox+(R.door||R.w/2||6.5),R.oz+(R.d||8)-.7]:null;},get in_counter(){return val3Furn('store',/counter/);},get in_till(){return val3Furn('store',/counter/,0,-.9);},
    get in_view(){const R=ROOMS.store;return R?[R.ox+(R.w||13)/2,R.oz+(R.d||8)/2]:null;},get in_window(){const R=ROOMS.store;return R?[R.ox+(R.w||13)*.5,R.oz+.9]:null;},get in_board(){const R=ROOMS.store;return R?[R.ox+(R.door||6.5)+2,R.oz+(R.d||8)-1]:null;}});
  v3Marks('coyle_home',{door:[116,21],step:[116,21.7]});
  v3Marks('square',{view:[150,42],fountain:[150,38],board:[143.4,39],table1:[145.5,42.2],table2:[150,42.2],table3:[154.5,42.2],table4:[145.5,45.4],table5:[150,45.4],table6:[154.5,45.4],stage:[150,47.6]});
  v3Marks('farm_lane',{sign:[-6.6,5.4],gate:[-3.9,5.7],start:[-3.9,8.4],road:[-3.9,8.4],view:[1,1.4],post_view:[2.2,1.2],mailbox:[-2.2,5.5],in:[-5.2,3.4]});
  v3Marks('farmhouse',{door:[0,-10.1],step:[0,-8.8],porch:[1.06,-9.96],porch1:[-2.16,-9.96],porch2:[1.06,-9.96],porch3:[-.53,-9.96],porch4:[.31,-9.96],chair:[-1.23,-9.9],window:[2.85,-9.4],lamp:[2.85,-9.4],view:[1,-8],prints:[2.85,-8.6],
    get in_door(){const R=ROOMS.cabin;return R?[R.ox+(R.door||3),R.oz+(R.d||6)-.7]:null;},get in_stove(){return val3Furn('cabin',/stove/);},get in_table(){return val3Furn('cabin',/table|desk/);},get in_bed(){return val3Furn('cabin',/bed/,1.3,-.2);},
    get in_window(){const R=ROOMS.cabin;return R?[R.ox+(R.w||6)*.5,R.oz+.85]:null;},get in_hook(){const R=ROOMS.cabin;return R?[R.ox+.8,R.oz+(R.d||6)-1.1]:null;},get in_view(){const R=ROOMS.cabin;return R?[R.ox+(R.w||6)/2,R.oz+(R.d||6)/2]:null;}});
  v3Marks('farm_yard',{truck:[-9.6,-3.4],caitlyn:[-7.4,-3.6],everett:[-6.6,-2.6],box:[-7.8,3.9],box_stand:[-7.8,4.7],well:[-8,-7.4],well_stand:[-8,-6.3],shed:[14,-10.9],shed_stand:[14,-10.2],barn:[-16,-12.9],stump:[6,-7],woodpile:[6.5,-8.9],view:[-2,-6]});
  v3Marks('farm_field',{gate:[-24.8,-21.8],stand1:[-26.4,-24.6],stand2:[-25,-24],teacher:[-23.2,-24.4],pump:[-18.6,-23],pump_stand:[-18.8,-22.4],corner:[-25,-28],view:[-24,-26]});
  v3Marks('the_acre',{post:[8,-3.4],share:[8,-2.7],stand:[8,-1.9],foot:[8,-1.6],view:[4.5,-4.4],crow1:[7.2,-3.4],crow2:[8.8,-3.4]});
  v3Marks('bounds_path',{stone1:[8,-8],stone2:[13.7,-6.4],stone3:[16,-2.4],stone4:[13.7,1.6],stone5:[8,3.2],stone6:[2.3,1.6],stone7:[0,-2.4],stone8:[2.3,-6.4],view:[8,-2.4]});
  // the rest of the town and beyond: a door and a step at least, so a scene or an errand can always find its feet
  v3Marks('agnes_house',{door:[104,21],step:[104,21.7],porch:[103,21.7],light:[105.6,20.9]});v3Marks('post',{door:[128,21],step:[128,21.7]});v3Marks('sheriff',{door:[138,21],step:[138,21.7]});
  v3Marks('garage',{door:[90,31],step:[91.4,31.5],pump:[96.4,30.6],truck:[84,31.4]});v3Marks('feed',{door:[184,21],step:[184,21.7],pen:[190.4,18]});v3Marks('forge',{door:[122,43],step:[122,43.8],anvil:[125.8,44.2]});
  v3Marks('school',{door:[178,53],step:[178,53.8]});v3Marks('nell_yard',{door:[164,65],step:[164,65.8],lumber:[159,65.4]});v3Marks('pond',{dock:[126,60.4],dock_end:[126,61.8],shop:[114.6,56.4],step:[114.6,57.1],view:[126,61]});
}
// ---------------------------------------------------------------- where each old front stands now: [old x, old z, new x, new z, half width]
const V3MOVE=[[0,-9.4,0,-9.4,3.4],[28,-9.6,116,20.6,5.4],[38,-9.2,128,20.6,3.2],[57.4,-10.8,154,19.6,5.2],[68,-11.4,170,20.6,5.2],[38.5,-28.4,142,-31.4,3.2],[50,-28.2,158,-33.4,5.2],[61.5,-27.4,126,2.6,3.7],[25.5,22.2,188,40.6,2.8],
  [33,21.2,100,45.6,3.2],[46.4,25.6,178,52.6,4.2],[58.5,24.8,138,20.6,3.7],[31.6,9.8,122,42.6,3.2],[68.4,8.6,164,64.6,3.2],[24.6,8.8,114.6,56,2.8],[50.5,44,184,20.6,3.2],[-36,-10.6,90,30.6,4.2],[-46,-9.6,104,20.6,3.2],
  [40,44,66,83.6,2.8],[6,96,139,2.6,3.2],[156,-26,30,-169.4,3.6],[203.13,-9.6,-150,29,5],[106.5,43.4,230,30.6,5],[115.4,43.4,241,30.6,3.2],[132.6,43.4,252,30.6,3.2],[140,43.4,250,50.6,3.2],[103.5,57.4,186,110.6,2.8],[124,35.4,266,22.6,5],[111,57.4,233,50.6,3.2],
  [-138,-16.6,-182,30.6,5.4],[-205,52.6,258,-7.4,6.6],[-200.25,193.4,234,-87.4,2.6],[168,-138.6,218,-169.4,2.8]];
// the buildings: [sprite, x, front z, options]
const V3B=[['store',116,20.6,{jack:1}],['postoffice',128,20.6,{porch:false}],['h_dunn',138,20.6,{}],['townhall',154,19.6,{porch:false}],['tavern',170,20.6,{porch:false}],['shop_feed',184,20.6,{}],['h_widow',104,20.6,{jack:1}],['garage',90,30.6,{lit:true}],
  ['church',158,-33.4,{}],['house_b',142,-31.4,{}],['shop_forge',122,42.6,{porch:false}],['schoolhouse',178,52.6,{jack:1}],['shop_carp',164,64.6,{porch:false}],['shop_bait',114.6,56,{}],['h_vance',188,40.6,{}],['h_lindqvist',100,45.6,{jack:1}],['house_d',126,2.6,{}],['h_fenn',139,2.6,{}],
  ['house_c2',172,2.6,{jack:1}],['house_b2',185,5.6,{}],['house_a2',99,4.6,{lit:false}],['h_harlan',146,70.6,{}],['house_d2',181,73.6,{jack:1}],['house_c',190,62.6,{}]];
const val3Obj=(s,x,z,o)=>obj(s,x,z,Object.assign({kind:'prop'},o||{}));
const val3Box=(s,x,z,o)=>{const e=val3Obj(s,x,z,o);solid(e,.05);return e;};
const val3Wall=(s,x0,x1,z,o)=>{for(let x=x0;x<x1-.05;x+=2)obj(((x*7|0)%5===2&&SPR[s+'_b'])?s+'_b':s,Math.min(x,x1-2),z,Object.assign({kind:'prop',noCol:true},o||{}));addSeg(x0,z-.15,x1,z-.15,.3);};
const val3Tree=(s,x,z)=>{const e=obj(s,x,z,{kind:/^(pine|spruce)/.test(s)?'pine':'tree',solid:1,v3:1});const c={x,z:z-.1,r:.4};circles.push(c);VAL3.trees.push(e);return e;};
const val3Say=(x,z,r,label,act)=>interact.push({x,z,r,label:typeof label==='function'?label:()=>label,ok:()=>true,act:typeof act==='function'?act:()=>toast(act,3.2)});
// today's art with the lettering taken off it (the old milestones, the old owner's mailbox): the dark marks inside the box take the colour beside them
function val3Plain(from,to,x0,x1,y0,y1){const m=SPR[from],im=m&&IMG[m.src];if(!im||SPR[to])return;const c=document.createElement('canvas');c.width=m.fw;c.height=m.fh;const g=c.getContext('2d');g.drawImage(im,0,0);const D=g.getImageData(0,0,m.fw,m.fh),a=D.data,L=[];
  const at=(x,y)=>(y*m.fw+x)*4,lum=i=>a[i]*.3+a[i+1]*.59+a[i+2]*.11;for(let y=y0;y<=y1;y++)for(let x=x0;x<=x1;x++){const i=at(x,y);if(a[i+3]>200)L.push(lum(i));}if(!L.length)return;L.sort((p,q)=>p-q);const mid=L[(L.length*.62)|0];
  for(let y=y0;y<=y1;y++){let c0=null;for(let x=x0;x<=x1;x++){const i=at(x,y);if(a[i+3]<200)continue;if(Math.abs(lum(i)-mid)<16)c0=[a[i],a[i+1],a[i+2]];else if(c0){a[i]=c0[0];a[i+1]=c0[1];a[i+2]=c0[2];}}for(let x=x1;x>=x0;x--){const i=at(x,y);if(a[i+3]<200)continue;if(Math.abs(lum(i)-mid)<16)c0=[a[i],a[i+1],a[i+2]];else if(c0){a[i]=c0[0];a[i+1]=c0[1];a[i+2]=c0[2];}}}
  g.putImageData(D,0,0);IMG['mem:'+to]=c;SPR[to]=Object.assign({},m,{src:'mem:'+to});}
// the share stone: a flat slab, worn in the middle, drawn here until its own art lands
function val3Slab(){if(SPR.v3_share)return;const W=44,Hh=22,c=document.createElement('canvas');c.width=W;c.height=Hh;const g=c.getContext('2d');val3Plain('rg_mile','v3_bound',7,23,6,26);val3Plain('mailbox','v3_mailbox',9,24,14,22);for(let y=0;y<Hh;y++)for(let x=0;x<W;x++){const dx=(x-21.5)/21,dy=(y-9)/8.6,j=(hash(x>>2,y>>2)-.5)*.16,d=Math.pow(Math.abs(dx),2.6)+Math.pow(Math.abs(dy),2.6)+j,lo=Math.pow(Math.abs(dx),2.6)+Math.pow(Math.abs((y-13)/8.6),2.6)+j;
    if(d>1){if(lo<1){const n=.85+hash(x>>1,y)*.2;g.fillStyle=`rgb(${66*n|0},${62*n|0},${68*n|0})`;g.fillRect(x,y,1,1);}continue;}const w=Math.hypot(dx,dy*1.1),n=.92+hash(x>>1,y>>1)*.16,k=(w<.45?.84:1)*n*(d>.86?.72:1)*(dy<-.55?1.12:1);g.fillStyle=`rgb(${Math.min(255,138*k)|0},${Math.min(255,132*k)|0},${Math.min(255,128*k)|0})`;g.fillRect(x,y,1,1);}
  g.fillStyle='rgba(60,84,48,.7)';for(const [x,y,w] of [[4,12,5],[33,14,6],[28,3,4],[9,5,3]])g.fillRect(x,y,w,2);IMG['mem:v3_share']=c;SPR.v3_share={src:'mem:v3_share',fw:W,fh:Hh,ax:W/2,ay:14,foot:[0,0,0,0]};}
// ---------------------------------------------------------------- the yard's own new art (spr/v3, loose files): the farmhouse in its layers, the well, the split-rail fence
const VAL3_ART={farmhouse_back:[244,222,122,172,[-3.72,-1.25,.41,.09]],farmhouse_front:[244,222,122,197,[-3.75,-.5,.45,0]],farmhouse_wing:[244,222,122,206,[.44,-1.44,3.28,0]],farmhouse_lamp:[244,222,122,206],farmhouse_shadow:[278,256,122,206],
  well:[74,92,34,87,[-.875,-.56,.875,0]],fence_h_a:[78,38,5,35],fence_h_b:[78,38,5,35],fence_h_c:[78,38,5,35],fence_h_down:[78,38,5,35],fence_end:[12,38,5,35],fence_v_a:[16,102,8,99],fence_v_b:[16,102,8,99]};
const VAL3_HOUSE={x:.97,z:-9.4};   // the foot of its picture: its door comes out over x 0
function val3Art(){let left=2;const done=k=>{if(k!=='farmhouse_wing'&&k!=='farmhouse_lamp'||--left)return;   // the wing with its lamp lit, for the dark (keep3.js finds the window in it)
    const a=IMG['spr/v3/farmhouse_wing.png'],b=IMG['spr/v3/farmhouse_lamp.png'];if(!a||!b)return;const c=document.createElement('canvas');c.width=244;c.height=222;const g=c.getContext('2d');g.drawImage(a,0,0);g.drawImage(b,0,0);IMG['mem:v3_farmhouse_wing_n']=c;SPR.v3_farmhouse_wing_n=Object.assign({},SPR.v3_farmhouse_wing,{src:'mem:v3_farmhouse_wing_n'});};
  for(const [k,q] of Object.entries(VAL3_ART)){const src='spr/v3/'+k+'.png';SPR['v3_'+k]={src,fw:q[0],fh:q[1],ax:q[2],ay:q[3],foot:q[4]||[0,0,0,0]};const im=new Image();im.onload=()=>{IMG[src]=im;done(k);};im.onerror=()=>{if(typeof PACK!=='undefined'&&PACK[src]&&im.src!==PACK[src]){im.src=PACK[src];return;}console.warn('no art: '+src);done(k);};im.src=src+'?b='+BUILD_ID;}
  Object.assign(SPR.v3_farmhouse_wing,{bw:7.6,chim:[-93,-198]});}
// back, porch, front room: three pictures of one house, each sorted where it stands, so you go up the steps and stand on the porch between them
function val3House(){const {x,z}=VAL3_HOUSE,box=(a,b,c,d)=>addRect(x+a/PPM,z+b/PPM,x+c/PPM,z+d/PPM);
  VAL3.fh=[obj('v3_farmhouse_wing',x,z,{kind:'bld',noCol:1,noSteps:1,v3fh:1}),obj('v3_farmhouse_back',x,z-34/PPM,{kind:'bld',noCol:1,noSteps:1,v3fh:2}),obj('v3_farmhouse_front',x,z-9/PPM,{kind:'prop',noCol:1,noSteps:1,v3fh:2})];
  HOUSES.unshift({e:VAL3.fh[0],x,z,lit:false,w:7.6});
  box(-119,-74,13,-31);box(14,-46,105,0);box(-122,-14,-53,-6);box(-10,-14,13,-6);box(-122,-34,-117,-6);box(-79,-30,-62,-23);
  PORCH_DECKS.push({x0:x-122/PPM,x1:x+13/PPM,z0:z-31/PPM,z1:z-10/PPM,h:0,sx:9e3,shw:0,sz0:0,sz1:z-6/PPM},{x0:x-49/PPM,x1:x-13/PPM,z0:z-10/PPM,z1:z+8/PPM,h:0,sx:9e3,shw:0,sz0:0,sz1:z+8/PPM});}   // boards underfoot
// a run of split rail: posts two paces apart, so runs are an even number of paces long; b: which picture lies crooked ('down': a rail has dropped)
function val3Rail(x1,z1,x2,z2,b){addSeg(x1,z1,x2,z2,.14);fenceDefs.push([x1,z1,x2,z2]);const F=(s,x,z)=>obj('v3_fence_'+s,x,z,{kind:'fence',noCol:1});
  if(Math.abs(x2-x1)<Math.abs(z2-z1)){for(let z=Math.max(z1,z2),e=Math.min(z1,z2);z>e+.5;z-=2)F('v_'+(hash(x1*3|0,z|0)<.5?'a':'b'),x1,z);return;}
  const n=Math.round((x2-x1)/2),dn=b?((hash(x1|0,z1|0)*(n-1))|0)+1:-1;for(let i=0;i<n;i++)F(i===dn?'h_down':'h_'+'abc'[(hash((x1|0)+i*7,z1|0)*3)|0],x1+i*2,z1);F('end',x2,z1);}
// ---------------------------------------------------------------- Hollow Acre: the house, its yard, the Acre, the field, the lane
function val3Farm(){val3Slab();
  // the shipping box at the gate, the sign, the mailbox, the gate itself
  put('crate',-7.8,4,0,{kind:'bin'});addRect(-8.3,3.4,-7.3,4);put('signpost',-6.6,5.4,.2,{label:'HOLLOW ACRE'});put(SPR.v3_mailbox?'v3_mailbox':'mailbox',-2.2,5.5,.15);
  val3Rail(-19.4,5.3,-7.4,5.3);val3Rail(-2.6,5.3,-.6,5.3);
  // the yard: the well, the tool shed, the woodpile and its stump, the hen barn
  obj('v3_well',-8,-7.4,{kind:'prop',noCol:1});addRect(-8.875,-7.96,-7.125,-7.4);val3House();put('barrel',-4.1,-9.55,.33);put('barrel',-4.75,-9.95,.33);put('sacks',-5.35,-8.9);put('firewood',6.5,-9.5);addRect(5.8,-10,7.2,-9.4);put('choppingblock',6,-7.7,.3);
  building('shed',14,-11.4,{porch:false,lit:false});building('barn_b',-16,-13.4,{porch:false,lit:false});put('silo',-11.2,-15.4,.8);put('hay',-19.4,-10.6);addRect(-20.1,-11.8,-18.7,-10.6);put('hay',-21,-9.8);addRect(-21.7,-11,-20.3,-9.8);put('cart',18.4,-10.4);addRect(17.2,-11,19.6,-10.4);
  val3Rail(-21,-8.6,-15,-8.6,'c');val3Rail(-21,-8.6,-21,-4.6);val3Rail(-21,-4.6,-13,-4.6);val3Rail(-13,-8.6,-13,-4.6);
  put('pumpkin',-1.1,-9.02,.2);put('jack',1.05,-9.02,.2,{glow:1});put('pumpkin_b',-1.75,-9.1,.2);
  // two old trees by the house, a stand behind it, the big oak
  for(const [n,x,z] of [['maple_orange',-6.4,-13],['maple_gold',5.6,-15.2],['maple_red',-1.8,-17.4],['oak_russet',8.8,-17],['oak_green',-20,-1.2],['maple_red',-12.4,1.6],['oak_russet',20.8,-13.2],['maple_orange',19.6,2.6],['pine_1',-24.4,-6],['pine_3',-25.6,-12.4],['spruce_0',-10.4,-19.6],['maple_green',12.4,-16.2]])val3Tree(n,x,z);
  for(const [s,x,z] of [['red',-14.6,-1.4],['red',11.2,4],['gold',6.6,-12.4],['green',-7.8,-12],['green',10.6,-12.6]]){obj('bush_'+s,x,z,{kind:'bush'});addCircle(x,z-.15,.5);}
  // the Acre: never ploughed. The post's crown is the scarecrow's (scare); a flat stone at its foot; eight stones round it
  obj('v3_share',8,-2.55,{kind:'flat',v3share:1});
  for(let i=1;i<=8;i++){const p=PLACE_MARKS.bounds_path['stone'+i],o=obj(SPR.v3_bound?'v3_bound':'rg_mile',p[0],p[1],{kind:'prop',bound:i});addCircle(o.x,o.z-.1,.24);}
  for(let k=0;k<130;k++){const a=hash(k,411)*6.283,r=Math.sqrt(hash(k,412)),x=8+Math.cos(a)*6.2*r,z=-2.4+Math.sin(a)*3.9*r;if(Math.hypot(x-8,(z+2.9)*1.2)<1.5)continue;obj('tgold',x,z,{kind:'anim',grass:1,fps:1.4,ph:hash(k,413)*2});}
  // the field: fenced, a gap for its gate at the corner nearest the house, a pump and a trough beside it
  const F=FIELD,x0=F.x0-.8,x1=x0+28,z0=F.z0-.8,z1=z0+14;val3Rail(x0,z0,x1,z0);val3Rail(x0,z0,x0,z1);val3Rail(x1,z0,x1,z1);val3Rail(x0,z1,x0+20,z1,'b');val3Rail(x0+22,z1,x1,z1);
  put('windpump',-16.4,-23.4,.45);obj('blades',-16.4,-23.38,{kind:'anim',fps:6,yoff:135});val3Box('barrel',-18.4,-23.2);val3Obj('bucket',-18.95,-22.95);val3Box('l35_plough',-16.4,-27);put('hay',-47.6,-26,0);addRect(-48.3,-27.2,-46.9,-26);
  interact.push({x:-18.5,z:-22.8,r:1.3,label:()=>S.water>=S.waterMax?'Full':'Refill',ok:()=>S.water<S.waterMax,act(){S.water=S.waterMax;SFX.refill();toast('The can is full.',1.6);}});
  val3Say(-6.6,5.9,1.3,'Read','HOLLOW ACRE. E. Hollow, prop. Somebody has scratched a tally into the post.');
}
// ---------------------------------------------------------------- Church Hill: the church, the parsonage, the churchyard
function val3Hill(){const F='rgiron';
  fenceLine(169,-36,177,-36,0,F);fenceLine(179,-36,187.6,-36,0,F);fenceLine(169,-50.4,169,-36,0,F);fenceLine(187.6,-50.4,187.6,-36,0,F);val3Wall('stonewall',169,187.6,-50);   // the wall at the back is the crows'
  // the stones: rows along the back and down the west side, the middle left clear for the town to stand
  for(let r=0;r<2;r++)for(let c=0;c<8;c++){const x=170.6+c*2.2+(r&1)*.6,z=-48.2+r*1.7;if(r===1&&c>1&&c<6||x>187)continue;if(Math.hypot(x-173.6,z+47)<1.5||Math.hypot(x-171.8,z+47)<1.5)continue;put('grave_'+((r*5+c*3)%4),x+hash(c,r)*.4,z+hash(r,c)*.3,.32);}
  for(const [i,x,z] of [[1,170.6,-43.6],[0,170.4,-41],[2,171.2,-38.6],[3,186.2,-44],[1,186.4,-41.6],[2,173.2,-38.2],[0,183.8,-37.8]])put('grave_'+i,x,z,.32);
  obj('g_grave',178.4,-41.6,{kind:'flat',v3grave:1});for(const [x,z] of [[173.6,-46.6],[171.8,-46.6]])obj('g_grave',x,z,{kind:'flat'});   // Grandpa's, and two dug ahead ("October's busy")
  addRect(177.7,-42.5,179.1,-41.9);
  building('shed_b',185.6,-39.2,{porch:false,lit:false});val3Obj('g_coffins',182.6,-46.8);addRect(181.7,-47.3,183.5,-46.8);
  for(const [n,x,z] of [['deadtree',170.4,-51.6],['deadoak',188.8,-46.6],['maple_red',165.8,-46.4],['oak_russet',148.6,-40.6],['maple_orange',134.6,-34.4],['pine_1',137,-43],['spruce_0',163.6,-51.2],['pine_4',156.4,-52.2],['spruce_1',150,-49.6],['maple_gold',190.4,-38.6],['birch_gold',134.4,-41.6],['pine_0',176,-53.4],['pine_3',183,-53.6]])val3Tree(n,x,z);
  for(const [x,z] of [[154.6,-31],[161.6,-31.2],[149.6,-29],[176.2,-34.8],[179.8,-34.8],[147,-28.6]])lamp(x,z);
  val3Box('parkbench',164.6,-31.8);val3Box('parkbench',171.6,-34.2);val3Box('birdbath',146.8,-32.8);hedgeLine(137.6,-34.8,-29.6);val3Obj('gardenbed_b',138.6,-28.8,{kind:'flat'});val3Obj('vines',144.6,-31.38,{noCol:true});val3Obj('cellardoor',146,-31.2,{kind:'flat'});val3Obj('clothesline_b',134.8,-29.4);
  put('st_hill',149.2,-18.6,.12);put('st_church',149.8,-28.8,.12);
  for(const [x,z] of [[153.4,-20.4],[148.4,-20]])lamp(x,z);
}
// ---------------------------------------------------------------- Marrow Hollow: Main Street, the square, the lanes, the pond
function val3Town(){
  for(const x of [100.4,107.4,121.6,133.4,144.2,160.4,176.6,190])lamp(x,22.5);for(const x of [105.6,117,128.6,140,157.4,169.6,182])lamp(x,27.2);
  put('hydrant',123.4,22.3,.18);put('trashcan',121.9,20.4,.22);put('trashcan',176,21.4,.22);for(const x of [150.6,157.4,132.2,164,176.4])val3Box('planter',x,21.4);put('st_main',145,27.4,.12);put('signpost',98,31.4,.2,{label:'MARROW HOLLOW'});
  // Coyle's: goods out on the porch; Agnes's step; the hall's lawn; the tavern's tables
  put('sacks',112.2,21.2,.3);put('barrel',111.6,21,.3);put('crate',119.9,21.1,.3);put('pumpkin',119.2,21.4,.2);val3Box('parkbench',114,21.4);val3Box('parkbench',101.6,21.6);
  val3Box('f2_table',167.2,22);val3Box('f2_table2',172.8,22);put('barrel',164.6,20.9,.3);put('firewood',176.6,17.8);addRect(175.9,17.3,177.3,17.9);val3Box('cart',179.6,16.8);
  fenceLine(188,20.4,194,20.4);fenceLine(194,14.4,194,20.4);fenceLine(188,14.4,194,14.4);put('hay',189.4,16.2);addRect(188.7,15,190.1,16.2);val3Obj('cow_1',191.6,18.4,{kind:'cow'});addRect(190.8,18,192.4,18.4);
  // Pruitt's: a pump, tyres, a car up on its blocks
  put('gas_pump',96.4,30.4,0,{night:'gas_pump_n'});addCircle(96.4,30.1,.4);val3Box('tyres',94.9,29.4);val3Box('drum',85.2,30.4);val3Box('drum',84.6,30);val3Obj('police_blocks',80.4,30.4,{kind:'prop'});addRect(78,29.2,82.8,30.4);
  // the square: cobbles, the dry fountain, long tables under strings of lamps, the chalk board, stalls round it
  val3Box('fountain',150,38.2);for(const x of [145.5,150,154.5])for(const z of [42.4,45.6]){for(const d of [-.82,.82]){val3Obj(['f2_table','f2_table3','f2_table2','f2_table4'][((x*2+z*3+d*2)|0)&3],x+d,z);}addRect(x-1.6,z-.4,x+1.6,z);}
  for(const [x,z] of [[143,40.8],[150,40.6],[157,40.8],[143,47.6],[157,47.6]])val3Obj('f_lanterns',x,z,{glow:1,noCol:true});
  put('board',143.4,37.8,0);addSeg(142.6,37.8,144.2,37.8,.12);val3Say(143.4,38.3,1.4,'Read','The Harvest Supper. Every name in town, chalked against a seat. The chalk is fresh.');
  val3Box('wk_stall',140.4,39.4);val3Box('wk_stall',140.6,46);val3Box('wk_stall',160,46.4);val3Box('w52_goods_apples',142,40.6);put('crate',159.4,39.4,.3);put('crate',160.2,39.8,.3);val3Obj('applespill',158.4,41,{kind:'flat'});put('barrel',161,43,.3);
  for(const [x,z] of [[139.6,36.6],[160.4,36.6],[139.6,48.4],[160.4,48.4],[131.8,34],[131.8,45.4],[167.4,38],[168,52],[164.6,56],[156.4,61.2],[133.4,51.6],[118,57.6],[180.2,55]])lamp(x,z);
  for(const [x,z] of [[146.4,37.4],[153.6,37.4],[136.8,41],[163,43.6]])val3Box('parkbench',x,z);val3Box('memorial',163,37.4);
  put('watertower',171,35.6,0,{night:'watertower_n',kind:'prop',glow:1});addRect(169.5,34.5,172.5,35.6);
  // the trades: the forge, Nell's yard, the school
  put('anvil',125.8,43.6,.35);val3Box('wheel',118,43.4);val3Box('barrel',126.8,42.2);val3Box('crate',117.4,42.4);val3Box('lumber',158.6,64.6);val3Box('lumber',159.6,66.2);val3Box('firewood',168.6,64.8);val3Box('cart',169.8,68);
  fenceLine(171.6,56.8,176.6,56.8,0,'picket');fenceLine(179.4,56.8,184.6,56.8,0,'picket');val3Box('rg_swing',186.4,55.4);val3Box('parkbench',173.2,54.6);
  // the pond: Otto's dock, his shop, boats and nets
  put('dock',126,60.6,0,{kind:'flat'});val3Obj('wk_boat',129.4,59.4);addRect(128.3,58.8,130.5,59.4);val3Obj('wk_nets',117.8,57);val3Box('barrel',111,56.6);val3Box('wk_trap',118.4,58.6);
  // the houses' own yards: hedges, a clothesline, beds, a mean fence
  hedgeLine(96.6,-1,5);hedgeLine(102.6,-1,5);hedgeLine(130.6,-1.6,3.4);hedgeLine(134.6,-1.6,3.4);fenceLine(168.6,5.6,171,5.6,0,'picket');fenceLine(173,5.6,176,5.6,0,'picket');fenceLine(96.4,48.6,99,48.6);fenceLine(101,48.6,104.6,48.6);val3Obj('clothesline',107.4,46);val3Obj('clothesline_b',192,8);val3Obj('gardenbed',103.4,47.4,{kind:'flat'});val3Obj('gardenbed_b',175.6,4.6,{kind:'flat'});val3Box('birdbath',169.4,4.4);val3Obj('wheel',187.4,64);val3Obj('tarp',98.2,4.58,{noCol:true});for(let k=0;k<9;k++)obj('weeds_'+(k&1),95.4+(k*29%7),6+(k*41%5)*.5,{kind:'deco2'});
  // street trees, never in a row
  for(const [n,x,z] of [['maple_orange',99.6,13.6],['oak_green',122.4,16.8],['maple_gold',146.8,16.4],['oak_russet',161.8,16.4],['maple_red',177.4,12.8],['birch_gold',133,17],['maple_red',137.6,34.6],['maple_gold',163.4,33.8],['oak_russet',136.4,49.8],['maple_orange',165.4,48.4],['maple_green',112.4,39.4],['willow',133.6,58.2],['willow',112.6,66],['birch_green',139.4,64.6],['oak_green',106,36.4],['maple_orange',93.6,40.4],['oak_russet',190,48.8],['maple_red',182.4,34.6],['apple_tree',195.6,40.2],['maple_gold',148.6,57],['maple_orange',157.6,74.6],['oak_green',172,71],['maple_red',119.6,-1.6],['birch_gold',146,-3.4],['maple_gold',157,-6],['oak_russet',132.8,-8.4],['maple_orange',164.6,-2],['maple_green',178.6,-2.4],['pine_1',110.4,2.4],['maple_orange',86.8,20.6],['oak_russet',80.6,24.8]])val3Tree(n,x,z);
}
// ---------------------------------------------------------------- what grows: a patch of 24 paces at a time
const V3GROW={pine:['pine_0','pine_1','pine_2','pine_3','pine_4','spruce_0','spruce_1','pine_0','pine_4'],olive:['oak_green','maple_green','maple_green_b','tree_green','oak_green'],russet:['oak_russet','maple_orange','maple_red','maple_orange_b','maple_red_b','maple_gold','pine_o1'],
  birch:['birch_green','birch_green_b','birch_gold','birch_gold_b'],birchgold:['birch_gold','birch_gold_b'],burnt:['rg_burnt_a','rg_burnt_b','snag','rg_burnt_a'],dead:['deadtree','deadoak','snag'],willow:['willow'],apple:['apple_tree','apple_gold'],rot:['deadoak','snag','deadtree','oak_russet'],bush:['elder','sumac','holly','bush_red']};
const V3OPEN={farm:['russet','olive'],valley:['olive','russet','olive','pine'],meadow:['olive','russet'],wickham:['willow','olive'],rim:['pine','pine','olive'],dry:['bush','dead','bush'],drowned:['willow','olive'],orchard:['apple'],fen:['dead','willow'],rot:['rot','dead'],ash:['burnt'],birch:['birch','birchgold'],pine:['pine'],quarry:['pine','dead'],town:['russet','olive']};
const val3Hit=(x,z)=>{const k=t3I(x,z);return k<0||VAL3.occ[k]>0;};
function val3Occ(){const g=VAL3.occ=new Uint8Array(T3.w*T3.h),nv=VAL3.nav=new Uint8Array(T3.w*T3.h);   // where a hand-set thing stands (occ, a pace wider than itself: nothing grows there) and where feet can't go (nav)
  const box=(a,x0,z0,x1,z1,v)=>{for(let z=Math.ceil(z0);z<=Math.floor(z1);z++)for(let x=Math.ceil(x0);x<=Math.floor(x1);x++){const k=t3I(x,z);if(k>=0)a[k]=v;}};
  for(const o of OBJ){if(o.room||o.x>=600)continue;const f=footBox(o);if(f)box(g,f[0]-1.1,f[1]-1.4,f[2]+1.1,f[3]+1.1,1);}
  for(const h of HOUSES)box(g,h.x-h.w/2-1.6,h.z-7,h.x+h.w/2+1.6,h.z+2.4,1);
  const R=.34;for(const q of rects)if(q.x0<600)box(nv,q.x0-R,q.z0-R,q.x1+R,q.z1+R,1);for(const c of circles)if(c.x<600)box(nv,c.x-c.r-R,c.z-c.r-R,c.x+c.r+R,c.z+c.r+R,1);
  for(const s of segs)if(s.x1<600){const n=Math.max(1,Math.ceil(Math.hypot(s.x2-s.x1,s.z2-s.z1)*2));for(let i=0;i<=n;i++){const x=lerp(s.x1,s.x2,i/n),z=lerp(s.z1,s.z2,i/n),m=(s.r||.15)+R;box(nv,x-m,z-m,x+m,z+m,1);box(g,x-1,z-1,x+1,z+1,1);}}}
const val3Key=(i,j)=>i+','+j;
function val3Grow(i,j){const W=VAL3.W,x0=i*W,z0=j*W,o0=OBJ.length,c0=circles.length,n0=interact.length,trees=[],D=T3.plan;
  const day=S.v3&&S.v3.val&&S.v3.val.cut||{};
  const tree=(kind,x,z,q)=>{const L=V3GROW[kind]||V3GROW.olive,s=L[(q*L.length)|0];if(!SPR[s])return;if(kind==='bush'){obj(s,x,z,{kind:'bush'});circles.push({x,z:z-.15,r:.45});return;}
    const e=obj(s,x,z,{kind:/^(pine|spruce)/.test(s)?'pine':'tree',solid:1,v3:1}),c={x,z:z-.1,r:.38};e.col=c;const cut=day[objKey(e)];if(cut!==undefined&&S.day-cut<REGROW_DAYS){e.hide=true;e.goneDay=cut;}else circles.push(c);trees.push(e);};
  // the woods and the odd tree in the open
  const st=2.35;for(let a=Math.ceil(x0/st);a*st<x0+W;a++)for(let b=Math.ceil(z0/st);b*st<z0+W;b++){const h1=hash(a*7+1,b*13+5),h2=hash(a*11+3,b*5+9),h3=hash(a*3+17,b*19+2),x=a*st+(h1-.5)*1.7,z=b*st+(h2-.5)*1.5,k=t3I(x,z);if(k<0)continue;
    const w=T3.wood[k],d=T3.dn[T3.dis[k]];let sp=null;if(d==='corn'||d==='acre')continue;
    if(w){const [mix,,dn]=D.WD[w-1],gap=fbm(x*.08+w*9,z*.08);if(h3<dn*(gap<.36?.35:1))sp=mix[(hash(a*5,b*23)*mix.length)|0];}
    else if(d!=='lowfield'){const gr=fbm(x*.055+50,z*.055+20),p=d==='town'?.0:gr>.66?.42:gr>.58?.14:.018;if(h3<p){const L=V3OPEN[d]||V3OPEN.valley;sp=L[(hash(a*5,b*23)*L.length)|0];}}
    if(!sp||val3Hit(x,z)||!t3Free(x,z,1.5))continue;tree(sp,x,z,hash(a*29+7,b*31+11));}
  // the ground's own small things, gathered by slow noises so they come in drifts
  const s2=1.5,near=(x,z,fn)=>fn(x+1.6,z)||fn(x-1.6,z)||fn(x,z+1.6)||fn(x,z-1.6);
  for(let a=Math.ceil(x0/s2);a*s2<x0+W;a++)for(let b=Math.ceil(z0/s2);b*s2<z0+W;b++){const h=hash(a*17+9,b*7+3),q=hash(a*3+1,b*41+8),x=a*s2+(q-.5),z=b*s2+(hash(a,b*3)-.5),d=t3Dist(x,z);if(d==='corn'||val3Hit(x,z)||!t3Free(x,z,.5))continue;
    const wood=LAYERS.dark(Math.round(x),Math.round(z)),wat=near(x,z,(u,v)=>t3Wet(u,v)),edge=near(x,z,(u,v)=>t3Way(u,v)),dr=fbm(x*.13+7,z*.13+21);
    const an=(s,ph)=>obj(s,x,z,{kind:'anim',grass:1,fps:1.4,ph:q*2});
    if(wat){if(h<.42){if(SPR.reeds)an('reeds');}else if(h<.46)obj(q<.5?'rock_0':'rock_1',x,z,{kind:'deco2'});continue;}
    if(wood){if(d==='pine'||d==='rim'){if(h<.05)an('fern_green');else if(h<.062){val3Obj('juniper',x,z,{kind:'bush'});circles.push({x,z:z-.15,r:.5});}else if(h<.07)obj('rock_1',x,z,{kind:'deco2'});}
      else if(h<.09*(dr>.5?1.5:.5))an(q<.5?'fern':'fern_green');else if(h<.105&&dr>.45){const s=['bush_green','bush_red','bush_gold','elder','sumac'][(q*5)|0];obj(s,x,z,{kind:'bush'});circles.push({x,z:z-.15,r:.5});}else if(h<.112)obj(['stump_oak','stump_maple','rock_1'][(q*3)|0],x,z,{kind:'deco2'});continue;}
    if(d==='ash'){if(h<.02)obj(q<.6?'stump_oak':'rock_1',x,z,{kind:'deco2'});else if(h<.05&&dr>.56)an('tgrass');continue;}
    if(d==='fen'){if(h<.16&&dr>.44)an(q<.7?'reeds':'tgold');continue;}
    if(d==='rot'){if(h<.03)obj(q<.5?'mushroom_b':'stump_oak',x,z,{kind:'deco2'});else if(h<.09)an('tgold');continue;}
    const gold=d==='dry'||d==='lowfield'||d==='birch'||d==='acre',thick=dr>.6?.34:dr>.5?.12:.025;
    if(h<(edge?thick*.6:thick)){an(gold||q<.22?'tgold':'tgrass');if(q>.6){const x2=x+.5,z2=z+.3;obj(gold?'tgold':'tgrass',x2,z2,{kind:'anim',grass:1,fps:1.4,ph:h*9});}}
    else if(h>.994&&d!=='town'){const s=['bush_green','bush_red','bush_gold','sumac'][(q*4)|0];obj(s,x,z,{kind:'bush'});circles.push({x,z:z-.15,r:.5});}
    else if(h>.99)obj(q<.6?'rock_0':'rock_1',x,z,{kind:'deco2'});
    else if(h>.982&&(d==='farm'||d==='valley'||d==='town')&&SPR.weeds_0)obj('weeds_'+((q*2)|0),x,z,{kind:'deco2'});}
  // the Deep Corn: taller than you, in rows, no two stalks alike
  if([[0,0],[W-1,0],[0,W-1],[W-1,W-1],[W/2,W/2]].some(([a,b])=>t3Dist(x0+a,z0+b)==='corn'))for(let x=x0+.4;x<x0+W;x+=.95)for(let z=z0+.35;z<z0+W;z+=.84){if(t3Dist(x,z)!=='corn'||t3Way(x,z)||t3Way(x+.8,z)||t3Way(x-.8,z)||t3Wet(x,z)||val3Hit(x,z))continue;const h=hash(x*31|0,z*37|0);if(h<.05)continue;
    obj(['corn_1','corn_2','corn_2','corn_3'][(h*97|0)&3],x+(h-.5)*.24,z+(hash(z*13|0,x*7|0)-.5)*.2,{kind:'corn'});}
  if(trees.length)val3Chop(trees);
  VAL3.pat.set(val3Key(i,j),{o:OBJ.slice(o0),c:circles.slice(c0),n:interact.slice(n0),t:trees});}
// today's felling (econ.js) for these trees only: it goes over the whole list of things, so for a moment the list is just them
function val3Chop(trees){const all=OBJ.slice();OBJ.length=0;for(const t of trees)OBJ.push(t);try{treeChop();}finally{OBJ.length=0;for(const o of all)OBJ.push(o);}}
const val3Drop=(arr,set)=>{let w=0;for(let i=0;i<arr.length;i++)if(!set.has(arr[i]))arr[w++]=arr[i];arr.length=w;};
function val3Clear(keys){const so=new Set(),sc=new Set(),sn=new Set(),at=new Set();for(const k of keys){const q=VAL3.pat.get(k);if(!q)continue;VAL3.pat.delete(k);for(const o of q.o)so.add(o);for(const c of q.c)sc.add(c);for(const n of q.n)sn.add(n);for(const t of q.t)if(t.stump){so.add(t.stump);if(t.stump.col)sc.add(t.stump.col);at.add(t.x+','+(t.z+.2));}}
  if(!so.size&&!sc.size)return;for(const n of interact)if(at.has(n.x+','+n.z))sn.add(n);val3Drop(OBJ,so);val3Drop(circles,sc);val3Drop(interact,sn);CGRID.dirty=true;}
// the patches the camera (or you) can see, and a little more; the far ones go
function val3Near(all){if(!VAL3.built||S.room)return;const W=VAL3.W,cx=cam.x,cz=cam.z,hw=VW/PPM/2+7,x0=Math.floor((cx-hw)/W),x1=Math.floor((cx+hw)/W),z0=Math.floor((cz-VH/PPM*.56-4)/W),z1=Math.floor((cz+VH/PPM*.44+13)/W);let n=0;
  for(let j=z0;j<=z1;j++)for(let i=x0;i<=x1;i++)if(!VAL3.pat.has(val3Key(i,j))){val3Grow(i,j);n++;if(!all&&n>=1&&VAL3.pat.has(val3Key(Math.floor(cx/W),Math.floor(cz/W))))return;}
  if(n)return;const far=[];for(const k of VAL3.pat.keys()){const [i,j]=k.split(',').map(Number);if(i<x0-2||i>x1+2||j<z0-2||j>z1+2)far.push(k);}if(far.length)val3Clear(far);}
function val3Redo(){val3Clear([...VAL3.pat.keys()]);val3Near(true);}
// ---------------------------------------------------------------- on foot: the way between two spots, along the streets where there are any,
// one straight run at a time (townsfolk face four ways). A pace to a square; the far side of a wall or the river is gone round
function val3Open(x,z){const k=t3I(x,z);if(k<0||VAL3.nav[k])return false;const m=VAL3.memo||(VAL3.memo=new Uint8Array(T3.w*T3.h));if(!m[k])m[k]=t3Stop(Math.round(x),Math.round(z))?2:1;return m[k]===1;}
function val3Spot(x,z){x=Math.round(x);z=Math.round(z);if(val3Open(x,z))return [x,z];for(let r=1;r<9;r++)for(let b=-r;b<=r;b++)for(let a=-r;a<=r;a++)if(Math.max(Math.abs(a),Math.abs(b))===r&&val3Open(x+a,z+(b)))return [x+a,z+b];return null;}
function val3Path(x,z,tx,tz){const s=val3Spot(x,z),e=val3Spot(tx,tz);if(!s||!e)return null;const M=26,x0=Math.max(T3.x0,Math.min(s[0],e[0])-M),x1=Math.min(T3.x0+T3.w-1,Math.max(s[0],e[0])+M),z0=Math.max(T3.z0,Math.min(s[1],e[1])-M),z1=Math.min(T3.z0+T3.h-1,Math.max(s[1],e[1])+M),W=x1-x0+1,Hh=z1-z0+1,N=W*Hh;
  const gs=new Float32Array(N).fill(1e9),from=new Int32Array(N).fill(-1),dir=new Int8Array(N).fill(-1),done=new Uint8Array(N),heap=[];
  const push=(k,f)=>{heap.push([f,k]);let i=heap.length-1;while(i>0){const p=(i-1)>>1;if(heap[p][0]<=heap[i][0])break;const t=heap[p];heap[p]=heap[i];heap[i]=t;i=p;}};
  const pop=()=>{const top=heap[0],last=heap.pop();if(heap.length){heap[0]=last;let i=0;for(;;){const l=i*2+1,r=l+1;let m=i;if(l<heap.length&&heap[l][0]<heap[m][0])m=l;if(r<heap.length&&heap[r][0]<heap[m][0])m=r;if(m===i)break;const t=heap[m];heap[m]=heap[i];heap[i]=t;i=m;}}return top[1];};
  const S0=(s[1]-z0)*W+s[0]-x0,E0=(e[1]-z0)*W+e[0]-x0,DX=[1,0,-1,0],DZ=[0,1,0,-1];gs[S0]=0;push(S0,0);let ok=false;
  while(heap.length){const k=pop();if(done[k])continue;done[k]=1;if(k===E0){ok=true;break;}const i=k%W,j=(k/W)|0;
    for(let d=0;d<4;d++){const a=i+DX[d],b=j+DZ[d];if(a<0||b<0||a>=W||b>=Hh)continue;const n=b*W+a;if(done[n]||!val3Open(a+x0,b+z0))continue;const g=gs[k]+(t3Way(a+x0,b+z0)?1:2.4)+(dir[k]>=0&&dir[k]!==d?.8:0);if(g<gs[n]){gs[n]=g;from[n]=k;dir[n]=d;push(n,g+Math.abs(a+x0-e[0])+Math.abs(b+z0-e[1]));}}}
  if(!ok)return null;const c=[];for(let k=E0;k!==-1;k=from[k])c.push([k%W+x0,((k/W)|0)+z0]);c.reverse();const o=[];for(let i=1;i<c.length;i++){const p=c[i-1],q=c[i],r=c[i+1];if(!r||(q[0]-p[0])*(r[1]-q[1])!==(q[1]-p[1])*(r[0]-q[0]))o.push(q.slice());}
  if(Math.hypot(tx-e[0],tz-e[1])<1.6)o.push([tx,tz]);return o.length?o:[[tx,tz]];}
function val3Walk(n,id,mark){if(typeof n==='string')n=npcById(n);const p=v3At(id,mark);if(!n||!p)return false;const r=val3Path(n.x,n.z,p.x,p.z);if(!r)return false;n.loc='out';n.vis=true;n.route=r;n.goingHome=false;n.waitT=60;return true;}
// ---------------------------------------------------------------- the change-over
// what stood by an old front goes to the new one by the same step; anything else of the old valley has no place now
function val3To(x,z){for(const m of V3MOVE)if(Math.abs(x-m[0])<=m[4]&&z-m[1]>=-4.6&&z-m[1]<=2.6)return [x-m[0]+m[2],z-m[1]+m[3]];return null;}
const V3PL={square:[150,44,3],graves:[178,-38.8,2],dock:[126,60.2,.2],board:[143.4,38.9,.8],booth:[121,22.2,.4],farmgate:[-4,6.4,.6],road_w:[62,27.6,1.2],bake:[141,48,.5],courtyard:[136.8,42.4,2],corn:[99,12,1.4],farmlane:[-4.8,1.6,.8],bridge:[207,29.4,.6],pen:[190.6,21.4,1],lane:[146,12,1.6],orchard:[74,78,5],orchard_gate:[62,70,1],
  treetop:[80,86,3],mill:[139,4.4,1.2],mill_step:[139,4,.6],river:[203,8,1],quarry:[36,-162,3],quarry_road:[66,-134,1],pump:[-147,30.6,.8],lake_dock:[187,112.4,.5],tithe:[139,4,1],hollow:[99,14,1],millroad:[44,56,3],wk_square:[240,37.2,3],wk_ferry:[188,112.6,.6],wk_river:[222,41,.8],wk_lane:[246,39,5],wk_woods:[262,46,2],wk_gardens:[236,54,2],wk_board:[236,36.4,.6],wk_road:[257,39,2],
  fest:[150,44,4.6],pond:[123,56.8,1.4],market:[141.6,41.8,.6],well_court:[150,39.8,1],trash:[122.4,21.4,.15],lap_a:[136,31,.4],lap_b:[166,31,.4],lap_c:[165.4,49.6,.4],lap_d:[136,49.6,.4],stall_shop:[141.8,40.4,.4],green_bench:[136.8,41.8,.4],farmporch:[1.7,-7.6,.4],farmfield:[-24,-26,1.6],
  rg_birches:[-150,-110,1],rg_greyfield:[254,-3,1],rg_resdock:[187,112.4,.6],rg_marrow:[30,-232,1],rg_ridge:[216,-166,1.2],rg_fen:[238,-60,1],rg_county:[-244,18,1]};
function val3Sweep(){const inside=x=>x>=600;
  const keep=(arr,fn)=>{const k=arr.filter(fn);arr.length=0;for(const q of k)arr.push(q);};
  keep(OBJ,o=>o.room||inside(o.x));keep(circles,c=>inside(c.x));keep(segs,s=>inside(Math.min(s.x1,s.x2)));keep(rects,q=>inside(q.x0));keep(lamps,l=>inside(l.x));keep(HOUSES,h=>h.e&&h.e.room);
  keep(interact,it=>{if(it.npc!==undefined||it.mush||it.cat||it.dyn||(it.x===0&&it.z===0)||it.v3)return true;if(it.x>=600)return true;const d=Object.getOwnPropertyDescriptor(it,'x');if(d&&d.get)return true;
    if(Math.abs(it.x-VAL3.old.well.x)<.1&&Math.abs(it.z-VAL3.old.well.z-.6)<.2){it.x=-8;it.z=-6.8;return true;}if(Math.abs(it.x-VAL3.old.bin.x)<.1&&Math.abs(it.z-VAL3.old.bin.z)<.2){it.x=-7.8;it.z=4.1;return true;}
    if(it===VAL3.door){it.z=doorPos.z;it.r=1.25;return true;}const p=val3To(it.x,it.z);if(!p||(it.x===-3.6))return false;let l='';try{l=String(it.label());}catch(e){}if(/^(Chop|Break|Pull|Pick up|Milestone|Look)/.test(l))return false;it.x=p[0];it.z=p[1];if(l==='Enter')it.r=Math.max(it.r,1.15);return true;});
  BLOCK.length=0;fenceDefs.length=0;crows.length=0;PORCH_DECKS.length=0;pageEnts.length=0;altars.length=0;if(typeof DOCKS!=='undefined')DOCKS.length=0;CGRID.dirty=true;}
function val3Boot(){if(VAL3.built)return;const t0=performance.now();VAL3.trees=[];
  if(typeof LIGHTS!=='undefined'){}val3Sweep();
  for(const [s,x,z,o] of V3B)building(s,x,z,o);val3Farm();val3Hill();val3Town();
  // doors, homes and the week's places, by the same steps
  for(const h of Object.values(HOMES)){const p=val3To(h.door[0],h.door[1]);if(p)h.door=p;}for(const J of Object.values(INDOOR)){const p=val3To(J.door[0],J.door[1]);if(p)J.door=p;}
  for(const R of Object.values(ROOMS))if(R.out&&R.out.x<600){const p=val3To(R.out.x,R.out.z);if(p)R.out={x:p[0],z:p[1]};}
  for(const k of Object.keys(PL)){const p=V3PL[k]||(k.startsWith('f2_')?[PL[k][0]+101.5,PL[k][1]+39.2,PL[k][2]]:null)||(q=>q&&[q[0],q[1],PL[k][2]])(val3To(PL[k][0],PL[k][1]))||V3PL.square;PL[k]=p.slice();}
  Object.assign(PL.church,{0:158,1:-31.6});ROOMS.cabin.out={x:0,z:-9.95};if(HOMES.farm)HOMES.farm.door=[0,-9.95];if(PL.farmporch)PL.farmporch=[.7,-9.96,.2];
  ALTAR_POS.length=0;autoCollide();val3Occ();val3Chop(VAL3.trees);
  for(const [x,z] of [PLACE_MARKS.the_acre.crow1,PLACE_MARKS.the_acre.crow2,...['crow2','crow4','crow5','crow7'].map(k=>PLACE_MARKS.churchyard[k]),[-24,-27],[150,37]])crows.push({x,z,hx:x,hz:z,y:0,state:'perch',t:0,vx:0,vz:0});
  VAL3.built=true;chunks.clear();_litFeet=null;placeScarecrow(S.day);spawnMushrooms();camT.x=0;camT.z=-4;cam.x=0;cam.z=-4;val3Near(true);VAL3.ms=Math.round(performance.now()-t0);}
if(V3.on){
  // the rooms move out past the rim (today's start at x 300, where the new valley's east woods stand), and everything set in them with them
  for(const R of Object.values(ROOMS)){R.ox+=1000;if(R.out&&R.out.x>=290)R.out.x+=1000;}
  for(const it of interact){const d=Object.getOwnPropertyDescriptor(it,'x');if(d&&'value' in d&&it.x>=290)it.x+=1000;}
  VAL3.door=interact.find(i=>i.x===doorPos.x&&i.z===doorPos.z);doorPos.z=-10.3;val3Art();
  houseExterior=function(){};noteDrawables=function(){};   // the farmhouse is its own new picture, with the note on its door
  {const _cs=castShadow;castShadow=function(o,X,Y){if(o.v3fh&&!DX.sun){if(o.v3fh===1)drawSpr('v3_farmhouse_shadow',X,Y);return;}return _cs.apply(this,arguments);};}
  VAL3.old={well:Object.assign({},wellPos),bin:Object.assign({},binPos)};
  // the farm's own spots, and the old valley's marks out of the way (they are looked at every frame by today's code)
  Object.assign(wellPos,{x:-8,z:-7.4});Object.assign(binPos,{x:-7.8,z:4});Object.assign(farmSignPos,{x:-6.6,z:5.4});Object.assign(squarePos,{x:150,z:42.6});Object.assign(boardPos,{x:143.4,z:37.8});
  for(const q of [pond,carPos,pumpPos,boothPos,crossPos,tsPos,fishSpot])Object.assign(q,{x:9000,z:9000});Object.assign(CORN,{x0:8990,x1:9010,z0:8990,z1:9010});for(const q of [typeof CREEK!=='undefined'?CREEK:[],typeof RIVER!=='undefined'?RIVER:[]])for(const p of q){p[0]=9000;p[1]=9000;}
  // the field: the plan's own size, behind the house
  FIELD.x0=-45;FIELD.z0=-35;FIELD.w=26;FIELD.h=12;tiles.length=0;for(let i=0;i<FIELD.w;i++)for(let j=0;j<FIELD.h;j++)tiles.push({i,j,x:FIELD.x0+i+.5,z:FIELD.z0+j+.5,tilled:false,crop:null});
  // paint the yards and the paved ground onto the grid
  t3Patch(-8.6,-9,8.4,-6.6,T3W.yard,.9);t3Patch(-9.4,-8.6,-6,-5.6,T3W.yard,.5);t3Patch(12.4,-11.4,16,-9.8,T3W.yard,.5);t3Patch(-20.6,-13,-13.4,-5,T3W.yard,.8);t3Patch(-45.4,-35.4,-18.6,-22.8,T3W.field,.4);
  t3Patch(139,36,161,49,T3W.cobble,.5);for(const x of [150])t3Patch(x-2,30,x+2,37,T3W.cobble,.3);t3Patch(144,26,148,34,T3W.lane,.3);
  for(const [x0,x1] of [[100,194]])t3Patch(x0,20.4,x1,23,T3W.walk,0);t3Patch(84,30.2,99,32,T3W.gravel,.6);t3Patch(118,42.6,128,45,T3W.yard,.6);t3Patch(157,64.8,168,67.6,T3W.yard,.7);t3Patch(110.6,56,119,58.4,T3W.yard,.6);t3Patch(123.8,56,128.4,58.4,T3W.yard,.4);t3Patch(173.4,52.8,183,56.4,T3W.yard,.8);t3Patch(188,15,194,20.4,T3W.yard,.5);
  t3Patch(153.4,-33.2,162.6,-31.6,T3W.cobble,.3);t3Patch(140.6,-31.2,143.4,-29.4,T3W.path,.2);t3Patch(177.2,-41,179.6,-35.6,T3W.path,.2);
  for(const P of [[[130,44],[127,50],[126,56]],[[126,56],[115,57.4]],[[166,46.6],[172,52],[178,54]],[[154,62.6],[158,66],[164,66]],[[146,8],[139,3.4]],[[146,8],[126,3.6]],[[146.6,2],[158,4.4],[172,3.6]],[[172,3.6],[185,6.6]],[[126,3.6],[112,5.6],[99,5.4]],[[130,40],[116,41],[102,46.2]],[[116,41],[112,46],[113,56]],[[166,46.6],[178,42],[188,41.6]],[[178,54],[186,60],[190,63.4]],[[164,66],[172,72],[181,74.4]],[[154,62.6],[148,68],[146,71.4]]])t3Line(P,2,(k,d,x,z)=>{if(d<.78+(fbm(x*.7,z*.7)-.5)*.6&&!T3.way[k]&&!T3.wat[k])T3.way[k]=T3W.path;});
  // the dock is planks over the pond
  for(let z=58;z<=62;z++)for(let x=125;x<=127;x++){const k=t3I(x,z);if(T3.wat[k]){T3.dry=T3.dry||new Uint8Array(T3.w*T3.h);T3.dry[k]=x===126?1:0;}}Object.assign(fishSpot,{x:126,z:61.6});
  // the old valley's own days and dangers have no place here: the story's parts tell the new ones
  BREAKS.length=0;MISSING.length=0;HABITS.length=0;for(const k of Object.keys(RGV_BY))delete RGV_BY[k];
  S.visitedTown=true;S.looped=true;S.cat='home';
  placeScarecrow=function(){scare.x=PLACE_MARKS.the_acre.post[0];scare.z=PLACE_MARKS.the_acre.post[1];};resetCat=function(){cat.vis=true;cat.x=138.2;cat.z=22.4;};
  spawnMushrooms=function(){let n=0;for(let i=0;i<4000&&n<mushrooms.length;i++){const x=lerp(-80,60,rand()),z=lerp(-80,60,rand());if(!T3.wood[Math.max(0,t3I(x,z))]||!t3Free(x,z,1))continue;Object.assign(mushrooms[n++],{x,z,taken:false});}};
  routeTo=function(x,z,tx,tz){if(x>=600||tx>=600)return [[tx,tz]];return val3Path(x,z,tx,tz)||[];};
  placeXY=function(key){const p=PL[key];if(!p)return null;for(let i=0;i<8;i++){const x=p[0]+(rand()*2-1)*p[2],z=p[1]+(rand()*2-1)*p[2]*.6;if(VAL3.nav&&val3Open(x,z))return [x,z];}return [p[0],p[1]];};
  navPath=function(x,z,tx,tz){return val3Path(x,z,tx,tz);};navBuild=function(){NAV.g=NAV.g||new Uint8Array(1);NAV.comp=NAV.comp||new Int32Array(1);NAV.w=0;NAV.h=0;NAV.sig=navSig();};
  {const _pn=placeNPCs;placeNPCs=function(){const r=_pn.apply(this,arguments);if(!VAL3.built)val3Boot();
      // nobody stands in the road facing your farm any more: after dark they are at home
      if(S.hour>=20)for(const n of npcs){const L=LIFE[n.def.id];if(!L)continue;n.route=null;goInside(n);n.target='home';}return r;};}
  {const _rn=render;render=function(dt,now){try{val3Near();if(VAL3.fh)VAL3.fh[2].kind=P.z<VAL3_HOUSE.z-2.2?'bld':'prop';}catch(e){if(!VAL3.err){VAL3.err=1;console.error('valley',e);}}return _rn.apply(this,arguments);};}
  // the Deep Corn's edges are open to you; a few paces in, the rows turn you round and you come out where you went in (VAL3.cornOpen lets you through)
  {const _u=update;update=function(dt){const r=_u.apply(this,arguments);if(S.room||S.mode!=='play'||VAL3.cornOpen)return r;const x=P.x,z=P.z;if(t3Dist(x,z)!=='corn'||t3Way(x,z)){VAL3.lx=x;VAL3.lz=z;return r;}
      if(!VAL3.turn&&VAL3.lx!==undefined&&[[6,0],[-6,0],[0,6],[0,-6]].every(([a,b])=>t3Dist(x+a,z+b)==='corn'&&!t3Way(x+a,z+b))){VAL3.turn=1;S.mode='trans';fade(1);setTimeout(()=>{const dx=VAL3.lx-x,dz=VAL3.lz-z,d=Math.hypot(dx,dz)||1;P.x=VAL3.lx;P.z=VAL3.lz;P.fx=dx/d;P.fz=dz/d;P.dir=dirOf(dx,dz);S.mode='play';VAL3.turn=0;fade(0);toast('The rows turn you round. You come out where you went in.',3);},520);}return r;};}
  {const _tf=onTreeFelled;onTreeFelled=function(o){if(o.v3){const v=v3S();v.val=v.val||{v:1};(v.val.cut=v.val.cut||{})[objKey(o)]=S.day;}return _tf.apply(this,arguments);};}
  // ---- a new game: no drive to the old crash. It opens at the foot of the church path on the morning of the funeral; the story takes it from there
  {const _sc=startCine;startCine=function(k){if(k!=='intro')return _sc.apply(this,arguments);S.mode='cine';$('title').hidden=true;fade(1);setTimeout(()=>finishIntro(),60);};
    let load=false;const _lg=loadGame;loadGame=function(){load=true;const r=_lg.apply(this,arguments);val3Settle();return r;};
    const _fi=finishIntro;finishIntro=function(){const r=_fi.apply(this,arguments);load=false;setTimeout(()=>{if(!load)val3New();},0);return r;};}
  // a farm of the new valley is only ever written under the rebuild's own key (save.js puts '|v3' on it). Were that missing, nothing is saved: the old farm is never written over
  if(!/\|v3$/.test(SAVE_KEY))saveGame=function(){return false;};
  // the hens keep to the hen yard: they wander in the numbers life.js gives them, laid over the new yard
  {const _lu=lifeUpdate,ox=-28,oz=-4.4;lifeUpdate=function(dt){for(const h of HENS){h.x-=ox;h.z-=oz;}try{return _lu.apply(this,arguments);}finally{for(const h of HENS){h.x+=ox;h.z+=oz;}}};for(const h of HENS){h.x+=ox;h.z+=oz;}}
  if(typeof st37Free2==='function')st37Free2=function(x,z){return [x,z];};   // (out of a door you stand where its mark says; story337 used to step you off a crowded porch)
  // today's staged scenes are set at the old doors and streets: none starts by itself here (the new ones are cut3's)
  if(typeof playScene==='function')playScene=function(id,title,html,done){try{if(done)done();}catch(e){}};
  v3On('newgame',()=>{const v=v3S();if(!v.val)v.val={v:1,cut:{}};val3Settle();});   // (whoever starts the game: the story, or val3New when it isn't there)
  v3Part('valley');}
function val3Settle(){S.visitedTown=true;S.looped=true;if(S.cat==='lost')S.cat='home';camT.x=P.x;camT.z=P.z-.6;cam.x=camT.x;cam.z=camT.z;}
function val3New(){const v=v3S();v.val={v:1,cut:{}};S.foundCabin=true;S.hour=9.7;const p=v3At('churchyard','start');P.x=p.x;P.z=p.z;P.dir='E';P.fx=1;P.fz=0;P.clip='idle';val3Settle();placeNPCs();$('toast').classList.remove('show');fade(0);v3Tell('newgame',{});}
