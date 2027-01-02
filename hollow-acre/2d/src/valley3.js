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
// the churchyard's plan, its artist's own (churchyard.json, `place`): paces from the grave's middle, x to the right and z toward the camera. The funeral scene counts from it too
const V3CY={g:[178.4,-42.2],door:[-13.438,-.75],wall:-4.625,wall0:-7.25,run:'c a b broken c a d a b'.split(' '),gap:[-.5,.375],fence:4.688,left:-15.75,right:9.688,away:4.562,gate:1.312,
  stones:[['stone_slab_c',-3.562,-3.188],['stone_cross_a',-2,-3.25],['stone_slab_a',2.438,-3.375],['stone_block_a',-5.312,1.312],['cross_wood_b',-3.375,1.562],['stone_slab_a',-7.25,1.125],['stone_cross_b',4.5,1.312],
    ['stone_slab_c',6.438,1.312],['stone_block_a',8.375,1.125],['cross_wood_a',5.688,3.625],['stone_slab_b',7.625,3.438],['stone_slab_a',-5.312,4.125],['stone_block_b',-8.125,4.188],['cross_wood_a',9.25,3.55],['stone_slab_c',-10.5,4.062]],
  // ten small stones in one row in the back corner, where nobody cuts the grass and no birds come
  old:Array.from({length:10},(_,i)=>[+(4+i*.57).toFixed(3),+(-3.3+((i*7)%3-1)*.05).toFixed(3)]),
  heap:[5.125,-1.438],tree:[3.688,-5.438],bench:[-9.812,.812],lamps:[[-2.312,5.75],[2.312,5.75],[-2.95,-.95]],crows:[-4.312,-3.25,-2.375,-1.75,1.125,1.75,2.5,5.125,5.938,6.75,8.562],trail:[[-.062,-4.938],[0,-4],[-.562,-3.062],[-.688,-2.188],[-.25,-1.375]],
  num:{a:[27,26],b:[13,27],c:[39,26],d:[23,27],broken:[8,26]},ahead:[[-32.8,-8.2],[-30.3,-7.9]]};
const v3Cy=(x,z)=>[+(V3CY.g[0]+x).toFixed(3),+(V3CY.g[1]+z).toFixed(3)];
// somewhere to stand near a wished-for spot: clear of the stones, the lamps, the heap and the church
const v3CyStand=q=>{const C=V3CY,bad=(x,z)=>{const X=x-C.g[0],Z=z-C.g[1];return Math.abs(X)<1.35&&Math.abs(Z)<1.75||Math.abs(X-C.heap[0])<2&&Z>C.heap[1]-.95&&Z<C.heap[1]+.5||Z<C.wall+.6||X<-4.3&&Z<-.3||X>3.6&&Z<-2.5||C.stones.some(([n,a,b])=>Math.hypot(X-a,(Z-b)*1.2)<(/block/.test(n)?1.1:.8))||C.lamps.some(([a,b])=>Math.hypot(X-a,Z-b)<.6);};
  for(let r=0;r<4;r+=.2)for(let k=0;k<(r?16:1);k++){const a=k/16*6.283,x=q[0]+Math.cos(a)*r,z=q[1]+Math.sin(a)*r;if(!bad(x,z)&&!v3CyStand.had.some(p=>Math.hypot(p[0]-x,p[1]-z)<.72)){const o=[+x.toFixed(2),+z.toFixed(2)];v3CyStand.had.push(o);return o;}}return q;};v3CyStand.had=[];
{ // ---- the first evening's places (positions in paces; +z is toward the camera)
  const G=V3CY.g;   // the grave: its middle
  // the mourners stand round the grave in two arcs, open at the front so the camera sees the coffin go down; Hale at its head
  const near=val3Ring(G[0],G[1]+.2,3.1,2.1,11,Math.PI*.86,Math.PI*2.14),far=val3Ring(G[0],G[1]+.1,4.9,3.5,14,Math.PI*.9,Math.PI*2.1);
  v3Marks('churchyard',Object.assign({view:[178.4,-42.6],plan:G,grave:G,grave_edge:[178.4,-40.2],pastor:[178.4,-44.1],coffin:G,gate:[178.4,-36.7],in:[178.4,-38.6],start:[172,-33.6],you:[178.4,-40.7],silas:[175.9,-44.1],hollis:[180.6,-43.2],caitlyn:[181.2,-40.1],everett:[180.2,-39.4],bearer1:[176.62,-42.6],bearer2:[180.2,-42.2],shed:[192.6,-40.8],heap:v3Cy(...V3CY.heap),
      dug1:v3Cy(V3CY.ahead[0][0],V3CY.ahead[0][1]+1.7),dug2:v3Cy(V3CY.ahead[1][0],V3CY.ahead[1][1]+1.7)},
    val3Named('stand',near.concat(far).map(v3CyStand)),val3Named('crow',V3CY.crows.map(x=>v3Cy(x,V3CY.wall))),val3Named('old',V3CY.old.map(([x])=>v3Cy(x,-2.55))),
    val3Named('wall',V3CY.run.map((k,i)=>v3Cy(Math.min(9.2,V3CY.wall0+i*2+(V3CY.num[k][0]+6)/32),V3CY.wall+.5)))));   // wall1 to wall9: under each length's numbered stone
  {const d=v3Cy(...V3CY.door);v3Marks('church',{door:[d[0],d[1]+.5],step:[d[0],d[1]+1.4],stair_top:[152,-29.6],stair_foot:[151,-19.6],view:[d[0]-1,-43.6]});}
  v3Marks('parsonage',{door:[142,-30.6],step:[142,-29.7],view:[142,-32],porch:[143.3,-30.72],plate:[142.2,-29.7]});
  v3Marks('coyle_store',{plan:[116,20.6],door:[116,19.95],step:[116,21.4],porch1:[115.1,19.9],porch2:[119.85,20.1],light:[115.03,19.7],truck:[122.6,23],view:[116,21.4],back:[116,15.4],
    get in_door(){const R=ROOMS.store;return R?[R.ox+(R.door||R.w/2||6.5),R.oz+(R.d||8)-.7]:null;},get in_counter(){return val3Furn('store',/counter/);},get in_till(){return val3Furn('store',/counter/,0,-.9);},
    get in_view(){const R=ROOMS.store;return R?[R.ox+(R.w||13)/2,R.oz+(R.d||8)/2]:null;},get in_window(){const R=ROOMS.store;return R?[R.ox+(R.w||13)*.5,R.oz+.9]:null;},get in_board(){const R=ROOMS.store;return R?[R.ox+(R.door||6.5)+2,R.oz+(R.d||8)-1]:null;}});
  v3Marks('coyle_home',{door:[116,19.95],step:[116,21.4]});
  v3Marks('square',{plan:[150,42],view:[150,42],fountain:[150,38.9],board:[144.91,38.7],unlaid:[149.4,46],table1:[145.5,42.2],table2:[150,42.2],table3:[154.5,42.2],table4:[145.5,45.4],table5:[150,45.4],table6:[154.5,45.4],stage:[150,47.6]});
  v3Marks('farm_lane',{sign:[-2.2,4.4],gate:[-3.9,5.7],start:[-3.9,8.4],road:[-3.9,8.4],view:[1,1.4],post_view:[2.2,1.2],mailbox:[-3.3,1.5],in:[-5.2,3.4]});
  v3Marks('farmhouse',{door:[0,-10.1],step:[0,-8.8],porch:[1.06,-9.96],porch1:[-2.16,-9.96],porch2:[1.06,-9.96],porch3:[-.53,-9.96],porch4:[.31,-9.96],chair:[-1.23,-9.9],window:[2.85,-9.4],lamp:[2.85,-9.4],view:[1,-8],prints:[2.85,-8.6],
    get in_door(){const R=ROOMS.cabin;return R?[R.ox+(R.door||3),R.oz+(R.d||6)-.7]:null;},get in_stove(){return val3Furn('cabin',/stove/);},get in_table(){return val3Furn('cabin',/table|desk/);},get in_bed(){return val3Furn('cabin',/bed/,1.3,-.2);},
    get in_window(){const R=ROOMS.cabin;return R?[R.ox+(R.w||6)*.5,R.oz+.85]:null;},get in_hook(){const R=ROOMS.cabin;return R?[R.ox+.8,R.oz+(R.d||6)-1.1]:null;},get in_view(){const R=ROOMS.cabin;return R?[R.ox+(R.w||6)/2,R.oz+(R.d||6)/2]:null;}});
  v3Marks('farm_yard',{truck:[-9.6,-3.4],caitlyn:[-7.4,-3.6],everett:[-6.6,-2.6],box:[-7.8,3.9],box_stand:[-7.8,4.7],well:[-8,-7.4],well_stand:[-8,-6.3],shed:[14,-10.9],shed_stand:[14,-10.2],barn:[-16,-12.9],stump:[6,-7],woodpile:[6.5,-11.35],view:[-2,-6]});
  v3Marks('farm_field',{gate:[-24.8,-21.8],stand1:[-26.4,-24.6],stand2:[-25,-24],teacher:[-23.2,-24.4],pump:[-18.6,-23],pump_stand:[-18.8,-22.4],corner:[-25,-28],view:[-24,-26]});
  v3Marks('the_acre',{post:[8,-3.4],share:[8,-2.7],stand:[8,-1.9],foot:[8,-1.6],view:[4.5,-4.4],crow1:[7.2,-3.4],crow2:[8.8,-3.4]});
  v3Marks('bounds_path',{stone1:[10,-8],stone2:[13.7,-6.4],stone3:[15.1,-2.4],stone4:[13.7,1.6],stone5:[8,3.2],stone6:[2.3,1.6],stone7:[0,-2.4],stone8:[2.3,-6.4],view:[8,-2.4]});
  // the rest of the town and beyond: a door and a step at least, so a scene or an errand can always find its feet
  v3Marks('agnes_house',{plan:[104,20.6],door:[104,19.98],step:[104,21.4],porch:[103,21.7],light:[105.6,20.9],boards:[105.4,20.02],chair:[106.45,19.95],porch_lamp:[105.75,20,66],porch_stand:[105.75,20.02],rail:[105.75,21.1]});v3Marks('post',{door:[128,21],step:[128,21.7]});v3Marks('sheriff',{door:[138,21],step:[138,21.7]});
  v3Marks('garage',{door:[90,30],step:[91.4,30.5],pump:[97.3,29.3],truck:[84,29.95]});v3Marks('feed',{door:[184,21],step:[184,21.7],pen:[190.4,18],cart:[188.4,21.5],dogbed:[186.2,21.5]});v3Marks('forge',{door:[122,43],step:[122,43.8],hearth:[122.2,42.6],anvil:[125.8,45],anvil_foot:[125.81,44.19]});
  v3Marks('school',{door:[178,53],step:[178,53.8]});v3Marks('nell_yard',{door:[164,65],step:[164,65.8],lumber:[159,65.4]});v3Marks('route9_w',{sign:[-253.4,11],road:[-252,15.4],loop:[-258,18.6],view:[-250,14.4]});v3Marks('pine_rest',{door:[-182,31],step:[-182,31.7],sign:[-168.8,32.5],lot:[-180,33.4],truck:[-179.4,34.4],road:[-180,37],view:[-178,33.6]});
  v3Marks('bridge',{west:[203.4,32.6],east:[222.6,35.4],mid:[213,34],last:[213,34],far1:[223.4,34.4],far2:[224.4,35.6],far3:[223.6,36.8],nell:[202.4,31.6],lumber:[199.6,29.6],view:[213,34]});
  v3Marks('wickham',{inn:[230,31],inn_step:[230,31.7],inn_garden:[225.4,27],surgery:[241,31],surgery_step:[241,31.7],chapel:[238,11],chapel_step:[238,11.8],bell:[230.6,12],board:[243.6,11.9],ferry:[219.6,45.4],last_lamp:[219,41.2],print:[257.4,31.7],step:[250,51.7],table:[252.6,52],stand1:[234,37],stand2:[236.8,38],stand3:[240,37.4],stand4:[243,38.4],stand5:[232,36],view:[236,36]});
  v3Marks('greyfield',{gate:[258,-.8],door:[258,-7],step:[258,-6.3],yard:[258,-4],boards:[246.4,-8.4],view:[258,-6]});v3Marks('fen',{start:[244,-9.4],end:[234.6,-84.8],hut:[234,-86.8],step:[234,-86.1],board:[243.4,-10.4],view:[240,-30]});PLACES.fen=PLACES.fen||[240,-45.4];
  v3Marks('black_lake',{house:[186,111],step:[186,111.7],dock:[196,111.4],dock_end:[196,116.4],ferry:[197.4,114.4],shore:[206,104.4],stand1:[202,104.6],stand2:[204,105.4],stand3:[208,105.4],stand4:[210.4,104.6],stand5:[212.6,103.6],dam:[228,256.4],view:[206,107]});v3Marks('drowned',{spire:[216,124.4],view:[214,116]});
  v3Marks('falls_stair',{foot:[100,-140.4],rock:[118,-172],stand:[117,-168.6],top:[118,-209],view:[110,-166]});v3Marks('quarry',{hut:[35,-168.4],step:[35,-167.7],ramp:[84,-139],mine:[50,-160],floor:[54,-150],view:[48,-154]});
  v3Marks('old_marrow',{stone:[18,-243.6],stand:[18,-242.4],hearth:[.4,-250.4],spring:[48,-275],lookout:[19,-195],tower:[26,-196],view:[18,-243]});v3Marks('rim_road',{gate:[280,-12],stand:[279,-9.6],view:[280,-14]});
  v3Marks('marrow_halt',{door:[296,-69.6],step:[296,-68.9],platform:[298,-61.6],box:[290.6,-55.4],line:[303,-60],view:[297,-64]});v3Marks('rim_line',{view:[18,-289.4]});v3Marks('unlit_halt',{platform:[307,261.6],lamp:[309.7,261.5],view:[307,262]});
  v3Marks('orchard',{door:[74,83],step:[74,83.7],scale:[80,85.2],gate:[58,88.6],view:[74,84]});
  // what the scripts of chapters 2 to 5 ask for besides
  v3Marks('farmhouse',{back:[-1.2,-12.2]});v3Marks('the_acre',{stile:[2.6,-1.4]});v3Marks('farm_yard',Object.assign({patch7:[-9.6,-14.4],scaffold:[-19.8,-14]},val3Named('patch',[[-18.6,-19.4],[-16.4,-20],[-14.2,-19.2],[-17.6,-21.2],[-15.2,-21.4],[-12.8,-20.8]])));
  v3Marks('farm_lane',val3Named('stand',[...Array(15)].map((_,i)=>[-6+i*1.5,6.5+(i&1)*.5])));v3Marks('square',{head:[143.2,42.4],head2:[143.2,45.6],clock:[156.2,20.5],vane:[179.7,18.3]});v3Marks('garage',{car:[87.6,31.9]});   // (the town hall's clock is looked up at from its foot; the vane on the feed shop's roof, its arrow to the west and your hill, from the yard beside it)
  Object.assign(PLACES,{mill:[139,2.6],della_house:[139,2.6]});for(const k of ['mill','della_house'])v3Marks(k,{door:[139,3],step:[139,3.7],view:[139,5]});   // the mill house on the lane: Abel's, and Della's (one house, one porch)
  v3Marks('pond',{dock:[126,60.4],dock_end:[126,61.8],shop:[114.6,56.4],step:[114.6,57.1],view:[126,61]});
}
// ---------------------------------------------------------------- where each old front stands now: [old x, old z, new x, new z, half width]
const V3MOVE=[[0,-9.4,0,-9.4,3.4],[28,-9.6,116,20.6,5.4],[38,-9.2,128,20.6,3.2],[57.4,-10.8,154,19.6,5.2],[38.5,-28.4,142,-31.4,3.2],[50,-28.2,164.962,-42.95,5.2],[61.5,-27.4,126,2.6,3.7],[25.5,22.2,188,40.6,2.8],
  [33,21.2,114.6,56,3.2],[46.4,25.6,178,52.6,4.2],[58.5,24.8,138,20.6,3.7],[31.6,9.8,122,42.6,3.2],[68.4,8.6,164,64.6,3.2],[24.6,8.8,114.6,56,2.8],[50.5,44,184,20.6,3.2],[-36,-10.6,90,29.6,4.2],[-46,-9.6,104,20.6,3.2],
  [40,44,66,83.6,2.8],[6,96,139,2.6,3.2],[156,-26,35,-168.8,3.6],[203.13,-9.6,-150,29,5],[106.5,43.4,230,30.6,5],[115.4,43.4,241,30.6,3.2],[132.6,43.4,233,50.6,3.2],[140,43.4,250,50.6,3.2],[103.5,57.4,186,110.6,2.8],[124,35.4,238,10.6,5],
  [-138,-16.6,-182,30.6,5.4],[-205,52.6,258,-7.4,6.6],[-200.25,193.4,234,-87.4,2.6]];
// the buildings: [sprite, x, front z, options]
const V3B=[['h_dunn',138,20.6,{}],['townhall',154,19.6,{porch:false}],
  ['v3_church',164.962,-42.95,{porch:false,lit:false}],['schoolhouse',178,52.6,{jack:1}],['shop_carp',164,64.6,{porch:false}],['shop_bait',114.6,56,{}],['h_vance',188,40.6,{}],['house_d',126,2.6,{}],['h_fenn',139,2.6,{}],
  ['house_a2',99,4.6,{lit:false}],
  ['inn',230,30.6,{lit:true}],['wk_house_a',241,30.6,{lit:true}],['wk_house_b',257.4,30.6,{lit:true}],['wk_house_d',250,50.6,{lit:true}],['wk_ward',233,50.6,{lit:true}],['wk_chapel',238,10.6,{lit:true}],['wk_pike',186,110.6,{lit:true}],['rg_home',258,-7.4,{porch:false,lit:false}],['rg_hut',234,-87.4,{porch:false,lit:true}],['h_thorne',35,-168.8,{lit:true}]];
const val3Obj=(s,x,z,o)=>obj(s,x,z,Object.assign({kind:'prop'},o||{}));
// THE SAME RULE FOR WHAT IS SET DOWN BY HAND: a thing's foot stands on firm, level ground, off the ways (a pavement, a square, a yard or a gravel lot may carry it, a road's shoulder may not), and in no
// other thing; if the spot given isn't so, the nearest one that is. {keep:1} in its options leaves it where it was put (a thing that belongs in the water or on the boards)
const V3WAYS=()=>VAL3.wy||(VAL3.wy=new Set([T3W.path,T3W.lane,T3W.tar,T3W.stair,T3W.board,T3W.rail]));
const V3POLE=/^(st_|sign)|lamp|hydrant|_mailbox|trashcan/;
// a road's gravel shoulder is part of the road: gravel within a few paces of its middle (a lot or a halt is gravel too, and may carry things)
function val3Verge(k){let g=VAL3.vg;if(!g){g=VAL3.vg=new Uint8Array(T3.w*T3.h);for(const [kd,P] of T3.ways)if(kd==='road')for(let i=0;i+1<P.length;i++){const a=P[i],b=P[i+1];for(let z=Math.floor(Math.min(a[1],b[1])-5);z<=Math.max(a[1],b[1])+5;z++)for(let x=Math.floor(Math.min(a[0],b[0])-5);x<=Math.max(a[0],b[0])+5;x++){const q=t3I(x,z);if(q>=0&&segDist(x,z,a[0],a[1],b[0],b[1])<4.2)g[q]=1;}}}return g[k]&&T3.way[k]===T3W.gravel;}
const val3Stands=()=>VAL3.stnd||(VAL3.stnd=Object.values(PLACE_MARKS).flatMap(M=>Object.keys(M).filter(k=>/^(stand|you|pastor|teacher|step|start|door)/.test(k)&&Array.isArray(M[k])&&M[k][0]<600).map(k=>M[k])));
function val3Foot(s,x,z){const p=typeof p3pick==='function'&&p3pick(s,x,z),m=SPR[p||s];if(!m)return [x-.2,z-.2,x+.2,z];if(V3POLE.test(s))return t3Way(x,z)===T3W.walk?[x-.2,z-.16,x+.2,z+.05]:[x-.62,z-.45,x+.62,z+.3];if(/car_/.test(s))return [x-1.95,z-1.7,x+1.95,z];if(/truck|lumber|clothesline/.test(s))return [x-m.fw/PPM*.45,z-.7,x+m.fw/PPM*.45,z];const t=m.touch;if(Array.isArray(t)&&t.length&&t[0].length===3){const ax=m.ax!=null?m.ax:m.fw/2;return [x+(Math.min(...t.map(q=>q[0]))-ax)/PPM,z-.28,x+(Math.max(...t.map(q=>q[1]))+1-ax)/PPM,z];}
  const q=m.foot&&(m.foot[0]||m.foot[2])?m.foot:[-Math.min(m.fw,40)/PPM*.4,-.28,Math.min(m.fw,40)/PPM*.4,0];return [x+q[0],z+Math.max(-.7,q[1]),x+q[2],z+q[3]];}
function val3Ground(f,off){const n=Math.max(1,Math.ceil((f[2]-f[0])/.5)),l=t3Lev((f[0]+f[2])/2,f[3]),W=V3WAYS(),on=q=>q>=0&&(W.has(T3.way[q])||val3Verge(q)||off&&T3.way[q]===T3W.walk)?t3Any(q):0;
  for(let i=0;i<=n;i++)for(const z of [f[1],f[3]]){const x=f[0]+(f[2]-f[0])*i/n;if(t3Bi(x,z,on)>=.42||T3.deck.has(t3DK(x,z))||t3Bi(x,z,t3Wc)>=.35||t3Lev(x,z)!==l||t3Rock(x,z))return false;}return true;}
function val3Tread(f){const cx=(f[0]+f[2])/2;if(HOUSES.some(h=>h.x<600&&Math.abs(h.x-cx)<h.w/2+1.6&&f[3]>h.z-.6&&f[3]<h.z+2.8))return false;const on=q=>q>=0&&(T3.way[q]===T3W.path||T3.way[q]===T3W.lane)?t3Any(q):0,x0=f[0]-1,x1=f[2]+1,z0=f[1]-.85,z1=f[3]+.85,n=Math.ceil((x1-x0)/.5);
  for(let i=0;i<=n;i++){const x=x0+(x1-x0)*i/n;if(t3Bi(x,z0,on)>=.46||t3Bi(x,z1,on)>=.46)return true;}for(let i=1;i<4;i++){const z=z0+(z1-z0)*i/4;if(t3Bi(x0,z,on)>=.46||t3Bi(x1,z,on)>=.46)return true;}return false;}
function val3Firm(s,x,z,o){if(o&&(o.keep||o.kind==='flat')||x>=600||/boat|float|dock|reeds|^wk_rope/.test(s))return [x,z];let far=1;const ok=(X,Z)=>{const f=val3Foot(s,X,Z);return !(far&&val3Tread(f))&&!val3Stands().some(m=>m[0]>f[0]-.3&&m[0]<f[2]+.3&&m[1]>f[1]-.3&&m[1]<f[3]+.3)&&val3Ground(f,/^(st_|sign)|trashcan|hydrant/.test(s))&&!(VAL3.set||(VAL3.set=[])).some(q=>f[0]<q[2]-.04&&f[2]>q[0]+.04&&f[1]<q[3]-.03&&f[3]>q[1]+.03);};let r=null;
  for(;far>=0&&!r;far--)if(ok(x,z))r=[x,z];else for(let d=.25;d<=3.5&&!r;d+=.25)for(let i=0;i<16&&!r;i++){const a=((i&1?-1:1)*((i+1)>>1)+(x<0?4:0))*Math.PI/8,X=+(x+Math.cos(a)*d).toFixed(2),Z=+(z+Math.sin(a)*d).toFixed(2);if(ok(X,Z))r=[X,Z];}
  (VAL3.firm||(VAL3.firm=[])).push([s,x,z,r?r[0]:'stays',r?r[1]:'']);if(!r)r=[x,z];if(Math.hypot(r[0]-x,r[1]-z)>.3)(VAL3.shift||(VAL3.shift=[])).push([x,z,r[0]-x,r[1]-z]);VAL3.set.push(val3Foot(s,r[0],r[1]));return r;}
function val3Follow(){const L=VAL3.shift||[],near=(x,z,m)=>{let b=null,bd=m;for(const q of L){const d=Math.hypot(q[0]-x,q[1]-z);if(d<bd){bd=d;b=q;}}return b;};for(const n of VAL3.says||[]){const q=near(n.x,n.z,1.1);if(q){n.x=+(n.x+q[2]).toFixed(2);n.z=+(n.z+q[3]).toFixed(2);}}
  VAL3.marked=[];for(const id in PLACE_MARKS)for(const k in PLACE_MARKS[id]){const m=PLACE_MARKS[id][k];if(!Array.isArray(m)||m.length<2||typeof m[0]!=='number'||/door|step|stair|road|gate|view/.test(k))continue;const q=near(m[0],m[1],.7);if(q){m[0]=+(m[0]+q[2]).toFixed(2);m[1]=+(m[1]+q[3]).toFixed(2);VAL3.marked.push(id+'.'+k+' '+m[0]+','+m[1]);}}{const m=PLACE_MARKS.farm_lane.sign;farmSignPos.x=m[0];farmSignPos.z=m[1];}}
const val3Put=(s,x,z,r,o)=>{const p=val3Firm(s,x,z,o);return put(s,p[0],p[1],r,o);};
const val3Box=(s,x,z,o)=>{const p=val3Firm(s,x,z,o),e=val3Obj(s,p[0],p[1],o);solid(e,.05);return e;};
const val3Wall=(s,x0,x1,z,o)=>{for(let x=x0;x<x1-.05;x+=2)obj(((x*7|0)%5===2&&SPR[s+'_b'])?s+'_b':s,Math.min(x,x1-2),z,Object.assign({kind:'prop',noCol:true},o||{}));addSeg(x0,z-.15,x1,z-.15,.3);};
const val3Tree=(s,x,z)=>{s=val3Oak(s,x,z);if(/^v3_oak/.test(s))T3N.leaf.push([x+.3,z+.1,2.5,1.15,56,(x*7+z*13|0)&1023]);const e=obj(s,x,z,{kind:/^(pine|spruce)/.test(s)?'pine':'tree',solid:1,v3:1});const c={x,z:z-.1,r:.4};circles.push(c);e.col=c;VAL3.trees.push(e);return e;};
const val3Say=(x,z,r,label,act)=>(VAL3.says||(VAL3.says=[])).push(interact[interact.push({v3say:1,x,z,r,label:typeof label==='function'?label:()=>label,ok:()=>true,act:typeof act==='function'?act:()=>toast(act,3.2)})-1]);
// today's art with the lettering taken off it (the old milestones, the old owner's mailbox): the dark marks inside the box take the colour beside them
function val3Plain(from,to,x0,x1,y0,y1){const m=SPR[from],im=m&&IMG[m.src];if(!im||SPR[to])return;const c=document.createElement('canvas');c.width=m.fw;c.height=m.fh;const g=c.getContext('2d');g.drawImage(im,0,0);const D=g.getImageData(0,0,m.fw,m.fh),a=D.data,L=[];
  const at=(x,y)=>(y*m.fw+x)*4,lum=i=>a[i]*.3+a[i+1]*.59+a[i+2]*.11;for(let y=y0;y<=y1;y++)for(let x=x0;x<=x1;x++){const i=at(x,y);if(a[i+3]>200)L.push(lum(i));}if(!L.length)return;L.sort((p,q)=>p-q);const mid=L[(L.length*.62)|0];
  for(let y=y0;y<=y1;y++){let c0=null;for(let x=x0;x<=x1;x++){const i=at(x,y);if(a[i+3]<200)continue;if(Math.abs(lum(i)-mid)<16)c0=[a[i],a[i+1],a[i+2]];else if(c0){a[i]=c0[0];a[i+1]=c0[1];a[i+2]=c0[2];}}for(let x=x1;x>=x0;x--){const i=at(x,y);if(a[i+3]<200)continue;if(Math.abs(lum(i)-mid)<16)c0=[a[i],a[i+1],a[i+2]];else if(c0){a[i]=c0[0];a[i+1]=c0[1];a[i+2]=c0[2];}}}
  g.putImageData(D,0,0);IMG['mem:'+to]=c;SPR[to]=Object.assign({},m,{src:'mem:'+to});}
// the farm's mailbox: today's, with the family's own name on its plate
function val3Plate(){const m=SPR.mailbox,im=m&&IMG[m.src];if(!im||SPR.v3_mailbox)return;const c=document.createElement('canvas');c.width=m.fw;c.height=m.fh;const g=c.getContext('2d');g.drawImage(im,0,0);const px=(x,y)=>{const d=g.getImageData(x,y,1,1).data;return `rgb(${d[0]},${d[1]},${d[2]})`;},face=px(5,22),ink=px(7,22);g.fillStyle=face;g.fillRect(5,22,21,5);g.fillStyle=ink;let x=5;
  for(const L of ['101,101,111,101,101','111,101,101,101,111','10,10,10,10,11','10,10,10,10,11','111,101,101,101,111','101,101,101,111,101']){const R=L.split(',');R.forEach((r,y)=>[...r].forEach((b,i)=>{if(b==='1')g.fillRect(x+i,22+y,1,1);}));x+=R[0].length+1;}
  IMG['mem:v3_mailbox']=c;SPR.v3_mailbox=Object.assign({},m,{src:'mem:v3_mailbox'});}
// the eight boundary stones: each with its count cut in it, worn and mossed in its own way
function val3Bounds(){const m=SPR.v3_bound;if(!m)return;for(let i=1;i<=8;i++){const c=document.createElement('canvas');c.width=m.fw;c.height=m.fh;const g=c.getContext('2d');g.drawImage(IMG[m.src],0,0);const n=i>5?i-5:i,cut=(x,y,h)=>{g.fillStyle='#4a474c';g.fillRect(x,y,1,h);g.fillStyle='rgba(214,208,204,.55)';g.fillRect(x+1,y+1,1,h-1);};
    if(i>5)for(let k=0;k<5;k++)cut(9+k*2,24+(hash(i,k)*2|0),5);for(let k=0;k<n;k++)cut(9+k*2,33+(hash(i,k+9)*2|0),6);
    const D=g.getImageData(0,0,m.fw,m.fh),a=D.data;for(let y=0;y<m.fh;y++)for(let x=0;x<m.fw;x++){const o=(y*m.fw+x)*4;if(a[o+3]<200||a[o]<60)continue;const v=t3Vn(x/5+i*13,y/4+i*7)+(y-30)*.012;if(v>.78){a[o]=a[o]*.45+42;a[o+1]=a[o+1]*.45+58;a[o+2]=a[o+2]*.45+18;}else if(v<.2){a[o]*=.86;a[o+1]*=.86;a[o+2]*=.88;}}g.putImageData(D,0,0);IMG['mem:v3_bound_'+i]=c;SPR['v3_bound_'+i]=Object.assign({},m,{src:'mem:v3_bound_'+i});}}
// the share stone: a flat slab, worn in the middle, drawn here until its own art lands
function val3Slab(){if(SPR.v3_share)return;const W=44,Hh=22,c=document.createElement('canvas');c.width=W;c.height=Hh;const g=c.getContext('2d');val3Plain('rg_mile','v3_bound0',8,20,24,30);val3Plain('v3_bound0','v3_bound',8,20,32,41);val3Bounds();val3Plate();for(let y=0;y<Hh;y++)for(let x=0;x<W;x++){const dx=(x-21.5)/21,dy=(y-9)/8.6,j=(hash(x>>2,y>>2)-.5)*.16,d=Math.pow(Math.abs(dx),2.6)+Math.pow(Math.abs(dy),2.6)+j,lo=Math.pow(Math.abs(dx),2.6)+Math.pow(Math.abs((y-13)/8.6),2.6)+j;
    if(d>1){if(lo<1){const n=.85+hash(x>>1,y)*.2;g.fillStyle=`rgb(${66*n|0},${62*n|0},${68*n|0})`;g.fillRect(x,y,1,1);}continue;}const w=Math.hypot(dx,dy*1.1),n=.92+hash(x>>1,y>>1)*.16,k=(w<.45?.84:1)*n*(d>.86?.72:1)*(dy<-.55?1.12:1);g.fillStyle=`rgb(${Math.min(255,138*k)|0},${Math.min(255,132*k)|0},${Math.min(255,128*k)|0})`;g.fillRect(x,y,1,1);}
  g.fillStyle='rgba(60,84,48,.7)';for(const [x,y,w] of [[4,12,5],[33,14,6],[28,3,4],[9,5,3]])g.fillRect(x,y,w,2);IMG['mem:v3_share']=c;SPR.v3_share={src:'mem:v3_share',fw:W,fh:Hh,ax:W/2,ay:14,foot:[0,0,0,0]};}
// ---------------------------------------------------------------- the night at its full size, one dark pixel for one pixel of the drawing (night362.js
// makes its moonlit picture at a quarter size). Past the light things are dim, cold and sharp: what stands a step paler than the ground, leaves as dark
// as the ground, a line of moon on the yard's own pieces (their *_moon pictures). The farmhouse lamp falls board by board down the wall and opens over
// the grass. Made again when the view moves; while it is still, every second frame. ?v3night=old shows the old one, for comparing
const V3N={on:!/[?&]v3night=old/.test(location.search),rec:0,L:[],k:'',n:0,cls:{},lamp:null,at:null,a:0,slow:0,late:0,gap:16,t0:0};
const V3N_LEAF=/oak|maple|tree|pine|spruce|birch|bush|elder|sumac|holly|willow|apple|corn|wheat|reed|grass|tuft|crop|hedge|fern|tgold|weeds|straw|woodpile|chopping/,V3N_BARE=/dead|burnt|snag|stump|cart|crate/,V3N_FLAT=/shadow|leaves|path|puddle|track|stain|floor/;
const val3NC=(k,d=1)=>{const c=V3N[k]||(V3N[k]=document.createElement('canvas')),w=Math.ceil(VW/d),h=Math.ceil(VH/d);if(!c.g)c.g=c.getContext('2d');if(c.width!==w||c.height!==h){c.width=w;c.height=h;c.g.imageSmoothingEnabled=false;if(d>1)c.g.scale(1/d,1/d);V3N.k='';}return c;};
function val3NRec(name,x,y,clip,dir,frame,o){const n=(!S.room&&typeof SEAS!=='undefined'&&SEAS.map&&SEAS.map[name])||name,m=SPR[n],im=m&&IMG[m.src];if(!im)return;
  let c=V3N.cls[n];if(c===undefined)c=V3N.cls[n]=V3N_FLAT.test(n)?0:V3N_LEAF.test(n)&&!V3N_BARE.test(n)?2:1;if(!c)return;
  let u=0,v=0;if(m.clips){const q=m.clips[clip]||m.clips.idle||Object.values(m.clips)[0],r=q[dir]||q.S||Object.values(q)[0];v=r[0]*m.fh;u=((frame|0)%r[1])*m.fw;}
  const s=o&&o.scale||1,X=Math.round(x-m.ax*s),Y=Math.round(y-m.ay*s),w=Math.round(m.fw*s),h=Math.round(m.fh*s);if(X>VW||Y>VH||X+w<0||Y+h<0)return;
  V3N.L.push({im,u,v,fw:m.fw,fh:m.fh,X,Y,w,h,c,f:o&&o.flip?Math.round(x)*2:0,e:m.moon&&IMG[m.moon],a:o&&o.alpha||1});}
const val3NBlit=(g,q)=>{if(q.f){g.save();g.translate(q.f,0);g.scale(-1,1);}g.drawImage(q.im,q.u,q.v,q.fw,q.fh,q.X,q.Y,q.w,q.h);if(q.f)g.restore();};
function val3NGrab(){const m=NIGHT.moon=nightMoonLevel();if(!(m>.002))return;
  {const t=performance.now(),d=t-V3N.t0;V3N.t0=t;if(!V3N.slow&&d<250&&S.mode==='play'){V3N.gap+=(d-V3N.gap)*.02;if(V3N.gap>26&&++V3N.late>150)V3N.slow=1;else if(V3N.gap<=26)V3N.late=0;}}   // under 38 pictures a second for some seconds: the plainer dark from here on
const C=val3NC('C'),T=val3NC('T'),M=val3NC('M',2),g=C.g;
  let edge=false;const key=cam.px+','+cam.pz+','+Math.round(m*300);if(key===V3N.k&&(++V3N.n)&1)return;V3N.k=key;
  const fill=(op,c)=>{g.globalCompositeOperation=op;g.fillStyle=c;g.fillRect(0,0,VW,VH);};
  g.globalCompositeOperation='copy';g.drawImage(view,0,0,VW*HD.k,VH*HD.k,0,0,VW,VH);
  fill('saturation','rgba(128,128,128,.86)');   // its colour mostly gone
  T.g.globalCompositeOperation='copy';T.g.drawImage(C,0,0);g.globalCompositeOperation='multiply';g.globalAlpha=.76;g.drawImage(T,0,0);g.globalAlpha=1;   // near enough to the power of 1.7: the dark ground falls away
  // the ground and the leaves take less of the moon than what stands (kept at half size: it's only a shade; a phone the game has found slow goes without this and the line of moon)
  const lite=PGQ.lite||V3N.slow>0,G=M.g;if(!lite){G.clearRect(0,0,VW,VH);
  for(const q of V3N.L){G.globalCompositeOperation=q.c===2?'destination-out':'source-over';G.globalAlpha=q.a;val3NBlit(G,q);if(q.e)edge=true;}G.globalAlpha=1;
  G.globalCompositeOperation='source-out';G.fillStyle='rgba(0,0,0,.31)';G.fillRect(0,0,VW,VH);g.globalCompositeOperation='source-over';g.imageSmoothingEnabled=true;g.drawImage(M,0,0,M.width*2,M.height*2);g.imageSmoothingEnabled=false;}
  const l=(lite?.18:.215)*255*clamp(m/.053,.25,1.5);fill('multiply',`rgb(${Math.round(l*.73)},${Math.round(l*.97)},${Math.round(l*1.74)})`);fill('lighter','rgb(1,1,2)');
  if(edge&&m>.05){const E=val3NC('E').g,w=V3N.at;E.clearRect(0,0,VW,VH);const R=[];
    for(const q of V3N.L){if(R.some(r=>q.X<r.X+r.w&&q.X+q.w>r.X&&q.Y<r.Y+r.h&&q.Y+q.h>r.Y)){E.globalCompositeOperation='destination-out';val3NBlit(E,q);}
      if(q.e){const d=w&&V3N.a?Math.hypot(q.X+q.w/2-w.X,q.Y+q.h/2-w.Y):600;E.globalCompositeOperation='source-over';E.globalAlpha=(.34+.66*Math.exp(-((d/250)**2)))*.8*q.a;val3NBlit(E,Object.assign({},q,{im:q.e}));E.globalAlpha=1;R.push(q);}}
    if(w&&V3N.a&&V3N.lamp){E.globalCompositeOperation='destination-out';E.globalAlpha=Math.min(1,V3N.a);E.drawImage(V3N.lamp.cut,w.X-V3N.lamp.x,w.Y-V3N.lamp.y);E.globalAlpha=1;}
    g.globalCompositeOperation='screen';g.drawImage(V3N.E,0,0);}
  g.globalCompositeOperation='source-over';}
// the lamp's light on the front of the house and on the yard, painted once
function val3NLamp(){const W=IMG['spr/v3/farmhouse_wing.png'],F=IMG['spr/v3/farmhouse_front.png'],Bk=IMG['spr/v3/farmhouse_back.png'],P0=IMG['spr/v3/farmhouse_lamp.png'];if(!W||!F||!Bk||!P0)return null;
  const w=430,h=300,ox=33,oy=0,wx=182+ox,foot=206+oy,y0=137+oy,cy=(137+181)/2+4+oy,c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d',{willReadFrequently:true});
  for(const i of [Bk,F,W])g.drawImage(i,ox,oy);const H=g.getImageData(0,0,w,h).data;g.clearRect(0,0,w,h);g.drawImage(P0,ox,oy);const N=g.getImageData(0,0,w,h).data;
  const out=g.createImageData(w,h),cut=g.createImageData(w,h),D=out.data,K=cut.data,n=(x,y,s,k)=>t3Vn(x/s+k*17.3,y/s+k*9.1)-.5;
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=(y*w+x)*4;let L;if(N[i+3]>150){D[i]=255;D[i+1]=246;D[i+2]=226;D[i+3]=255;K[i+3]=255;continue;}   // the panes themselves: full
    if(H[i+3]>120){const b=Math.floor((y+n(x,y,26,1)*4)/5)*5+2.5,r=Math.hypot((x-wx)/1.22,b-cy+Math.max(0,y0-b)*.25);L=.88*Math.exp(-Math.pow(r/45,1.45))+(Math.hypot((x-181-ox)/9,(y-93-oy)/11)<1?.15:0);if(y-oy<=117||x-ox>=136)L=Math.max(L,.8*Math.exp(-Math.pow(Math.hypot((x-wx)/1.25,Math.floor(y/5)*5+2.5-159-oy)/54,1.7)));}   // the boards by the window go amber
    else{const dy=y-foot,s=Math.abs(x-wx-Math.max(0,dy)*.05),q=n(x,y,13,2)*9+n(x,y,5,3)*5,o=1/(1+Math.exp(-(dy+1-.3*Math.max(0,s-22)+q*.8)/(5+s*.1))),d=Math.hypot(s/92,Math.max(0,dy+6)/74);
      L=1.12*Math.exp(-Math.pow(Math.max(0,d+q*.008),1.7)*1.9)*o;const k=clamp(dy/100,0,1);if(dy>4)for(const f of [-14,14])L*=1-.16*Math.exp(-(((x-wx-f*(1+1.5*k))/(3+5*k))**2));}
    const sp=Math.exp(-(((x-wx)/165)**2+((y-foot-22)/100)**2)*1.5)*.17;L=clamp(L+sp*(1-L),0,1)*Math.min(1,x/24,(w-1-x)/24,(h-1-y)/20,y/20);
    D[i]=255*L;D[i+1]=189*L;D[i+2]=115*L;D[i+3]=255;K[i+3]=255*Math.min(1,L*2.6);}
  const mk=d=>{const q=document.createElement('canvas');q.width=w;q.height=h;q.getContext('2d').putImageData(d,0,0);return q;};
  // the glow off the panes, softened
  let A=new Float32Array(w*h),Z=new Float32Array(w*h);for(let i=0;i<w*h;i++)A[i]=N[i*4+3]/255*(N[i*4]*.3+N[i*4+1]*.6+N[i*4+2]*.1)/255;
  for(let p=0;p<3;p++)for(const [st,nl,ln,sl] of [[1,h,w,w],[w,w,h,1]]){for(let a=0;a<nl;a++){let s=0;const b=a*sl;for(let k=0;k<ln+8;k++){if(k<ln)s+=A[b+k*st];if(k>=17)s-=A[b+(k-17)*st];const t=k-8;if(t>=0)Z[b+t*st]=s/17;}}[A,Z]=[Z,A];}
  const bl=g.createImageData(w,h);for(let i=0;i<w*h;i++){bl.data[i*4]=255;bl.data[i*4+1]=184;bl.data[i*4+2]=97;bl.data[i*4+3]=A[i]*.42*255;}
  return {c:mk(out),cut:mk(cut),bloom:mk(bl),x:wx,y:cy-4};}
// ---------------------------------------------------------------- you are never lost behind a thing: whatever stands in front of your head and shoulders goes thin, slowly, and comes
// back when you step out. It goes by the picture itself (where it is solid, 4 px at a time), so a crown fades but the gap beside a trunk doesn't. The corn is let be: it is meant to hide you
const V3FD={m:{},was:0,n:0},V3OWN=/^v3_(farmhouse|store|agnes|post|church|garage|feed|parsonage|forge)(?=_(?:lit|out|posts|porch|back|front|wing|moon|shut|low|up|blown|glow)|$)/;
function val3Solid(spr){let c=V3FD.m[spr];if(c)return c;const m=SPR[spr],im=m&&IMG[m.src];if(!im||!im.width)return null;const w=m.fw>>2,h=m.fh>>2,k=document.createElement('canvas');k.width=m.fw;k.height=m.fh;const g=k.getContext('2d',{willReadFrequently:true});g.drawImage(im,0,0,m.fw,m.fh,0,0,m.fw,m.fh);let d;try{d=g.getImageData(0,0,m.fw,m.fh).data;}catch(e){return null;}
  const a=new Uint8Array(w*h);for(let y=0;y<h;y++)for(let x=0;x<w;x++)a[y*w+x]=d[((y*4+2)*m.fw+x*4+2)*4+3]>120?1:0;return V3FD.m[spr]={w,h,a};}
// how much of a person standing at x, z this thing hides, 0 to 1: their head and shoulders
function val3Hides(o,x,z){if(o.hide||o.room||o.kind==='corn'||o.kind==='anim'||o.kind==='flat'||!(o.z>z+.04)||o.z>z+12)return 0;const m=SPR[o.spr];if(!m||m.fh<44||m.clips)return 0;const X=Math.round((x-o.x)*PPM)+m.ax,Y=Math.round((z-o.z)*PPM)+m.ay+(o.lift||0);if(X<-10||X>m.fw+10||Y<26||Y-58>m.fh)return 0;
  const c=val3Solid(o.spr);if(!c)return 0;let n=0,t=0;for(let v=Y-56;v<=Y-24;v+=4)for(let u=X-10;u<=X+10;u+=4){t++;const a=(o.flip?m.fw-1-u:u)>>2,b=v>>2;if(a>=0&&b>=0&&a<c.w&&b<c.h&&c.a[b*c.w+a])n++;}return n/t;}
// a thin house is laid flat first, all its pictures on one canvas (its lit windows are a second picture, its porch a third), and that is what goes thin: one over the other at a half each would be
// three quarters solid, and you'd be lost behind it after all
function val3Blit(G,spr,X,Y,al,flip){const m=SPR[spr],im=m&&IMG[m.src];if(!im||!(al>0))return;G.globalAlpha=al;if(flip){G.save();G.translate(X,0);G.scale(-1,1);G.drawImage(im,0,0,m.fw,m.fh,-m.ax,Y-m.ay,m.fw,m.fh);G.restore();}else G.drawImage(im,0,0,m.fw,m.fh,X-m.ax,Y-m.ay,m.fw,m.fh);G.globalAlpha=1;}
function val3Flat(L,a){let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;const P0=L.map(o=>{const X=Math.round(sx(o.x)),Y=Math.round(sz(o.z)+(o.jolt2||0)-(o.lift||0)),m=SPR[o.spr],l=o.flip?m.fw-m.ax:m.ax;x0=Math.min(x0,X-l-2);x1=Math.max(x1,X-l+m.fw+2);y0=Math.min(y0,Y-m.ay-2);y1=Math.max(y1,Y-m.ay+m.fh+2);return [o,X,Y];});
  const w=x1-x0,h=y1-y0,c=V3FD.c||(V3FD.c=document.createElement('canvas')),g=c.getContext('2d');if(c.width<w||c.height<h){c.width=Math.max(c.width,w);c.height=Math.max(c.height,h);}g.imageSmoothingEnabled=false;g.clearRect(0,0,w,h);
  for(const [o,X,Y] of P0){val3Blit(g,o.spr,X-x0,Y-y0,1,o.flip);if(o.night&&SPR[o.night]&&nightK>0)val3Blit(g,o.night,X-x0,Y-y0,Math.min(1,nightK),o.flip);}
  ctx2.globalAlpha=a;ctx2.drawImage(c,0,0,w,h,x0,y0,w,h);ctx2.globalAlpha=1;}
function val3Fade(D){const flat={};const n=performance.now(),dt=Math.min(.1,(n-V3FD.was)/1000);V3FD.was=n;const f=++V3FD.n,busy=typeof CUT3!=='undefined'&&CUT3.cur||S.room||S.mode==='title';
  const own={};if(!busy)for(const d of D){const o=d.o,m=o&&o.z>P.z&&V3OWN.exec(o.spr);if(m&&val3Hides(o,P.x,P.z)>.34)own[m[1]]=1;}   // (a house in several pictures goes as one)
  for(const d of D){const o=d.o;if(!o)continue;const old=o.v3a!==undefined,body=o.kind==='tree'||o.kind==='pine'||o.kind==='bld';if(!old&&(busy||o.z<=P.z||Math.abs(o.x-P.x)>7.5||o.z-P.z>12))continue;
    const hs=V3OWN.exec(o.spr),to=!busy&&(hs?own[hs[1]]:val3Hides(o,P.x,P.z)>.34)?(hs||o.kind==='bld'?.5:SPR[o.spr].fh<96?.6:.3):1;let a=old?o.v3a:1;if(old&&o.v3f<f-1)a=to;o.v3f=f;a+=(to-a)*(1-Math.exp(-dt*9));if(Math.abs(to-a)<.015)a=to;if(a===1)delete o.v3a;else o.v3a=a;if(busy||a===1&&!body)continue;
    if(o.tilt||o.notch||o.clipw&&o.clipw<1.99||o.kind==='bld'&&a===1&&!(P.z<o.z-.2))continue;   // (a falling tree and a cut one draw themselves)
    if(a<1&&(hs||o.kind==='bld')&&!SPR[o.spr].clips){const k=hs?hs[1]:o.spr+o.x;(flat[k]=flat[k]||[]).push([d,o,a]);d.o=null;d.mind=1;d.draw=()=>{};continue;}
    d.o=null;d.mind=1;d.draw=()=>{const X=sx(o.x),Y=sz(o.z)+(o.jolt2||0);drawSpr(o.spr,X,Y-(o.lift||0),null,null,0,{alpha:a<1?a:undefined,flip:o.flip});if(o.night&&SPR[o.night]&&nightK>0)drawSpr(o.night,X,Y,null,null,0,{alpha:a*nightK});};}
  for(const k in flat){const L=flat[k].sort((p,q)=>p[1].z-q[1].z);L[0][0].draw=()=>val3Flat(L.map(q=>q[1]),L[0][2]);}}
function val3Night(){
  {const _l=lifeDrawables;lifeDrawables=function(D,t){_l.apply(this,arguments);val3Fade(D);};}
  if(typeof nightOccluders==='function'){const _o=nightOccluders;nightOccluders=function(){const L=_o.apply(this,arguments);if(S.room||L===V3N.occ)return L;V3N.occ=L;
      for(const q of L){q.bld=false;const own=q.o&&V3OWN.exec(q.o.spr);q.all=own?OBJ.filter(o=>!o.hide&&o.kind!=='flat'&&Math.abs(o.x-q.o.x)<9&&(e=>e&&e[1]===own[1])(V3OWN.exec(o.spr))):[q.o];}return L;};}   // (a house you're behind with the lantern: no dark square the size of its picture)
  // a house you face keeps your lantern's light on its front: by its own outline, and the ground it stands on is dark like the rest behind it. (By the square of its picture, the grass beside
  // its walls stayed lit too, and ended in a straight line up the dark; so did the corners over its eaves.) Coming round its corner the front takes the light slowly
  {const cv=()=>{const c=document.createElement('canvas');return {c,g:c.getContext('2d')};},A=cv(),B=cv();
    const sil=(G,o)=>{const m=SPR[o.spr],im=m&&IMG[m.src];if(!im||m.clips)return;const X=Math.round(sx(o.x)),Y=Math.round(sz(o.z)-m.ay-(o.lift||0)),fw=Math.min(m.fw,o.clipw?Math.round(o.clipw*PPM):m.fw);if(o.flip){G.save();G.translate(X,0);G.scale(-1,1);G.drawImage(im,0,0,fw,m.fh,-m.ax,Y,fw,m.fh);G.restore();}else G.drawImage(im,0,0,fw,m.fh,X-m.ax,Y,fw,m.fh);};
    NIGHT.keep=(g,L,lz,draw,x0,y0,x1,y1)=>{g.globalCompositeOperation='destination-out';g.fillStyle='rgba(0,0,0,.88)';for(const q of L){const a=sx(q.x0),b=sz(q.z0);g.fillRect(a,b,sx(q.x1)-a,sz(q.z1)-b);}
      // (k: how far you're round to its front. From behind, the side you see has none of your light, unless the house has gone thin because it hides you)
      let a0=1e9,b0=1e9,a1=-1e9,b1=-1e9;const F=[];for(const q of L){const k=clamp((lz-q.z1+.65)/.5,0,1);for(const o of q.all||[q.o]){const m=SPR[o.spr];if(!m)continue;if(k<1){g.globalAlpha=.88*(1-k)*clamp(((o.v3a===undefined?1:o.v3a)-.5)*2,0,1);if(g.globalAlpha>.01)sil(g,o);}
        if(k>0){F.push([o,k]);const X=Math.round(sx(o.x)),Y=Math.round(sz(o.z)-m.ay-(o.lift||0)),l=o.flip?m.fw-m.ax:m.ax;a0=Math.min(a0,X-l);a1=Math.max(a1,X-l+m.fw);b0=Math.min(b0,Y);b1=Math.max(b1,Y+m.fh);}}}
      g.globalAlpha=1;x0=Math.max(x0,a0);y0=Math.max(y0,b0);const w=Math.min(x1,a1)-x0,h=Math.min(y1,b1)-y0;if(F.length&&w>0&&h>0){for(const q of [A,B]){if(q.c.width!==VW||q.c.height!==VH){q.c.width=VW;q.c.height=VH;}q.g.globalCompositeOperation='source-over';q.g.clearRect(x0,y0,w,h);}
        for(const [o,k] of F){A.g.globalAlpha=k;sil(A.g,o);}A.g.globalAlpha=1;B.g.save();B.g.beginPath();B.g.rect(x0,y0,w,h);B.g.clip();draw(B.g);B.g.globalCompositeOperation='destination-in';B.g.drawImage(A.c,x0,y0,w,h,x0,y0,w,h);B.g.restore();
        g.globalCompositeOperation='destination-out';g.drawImage(A.c,x0,y0,w,h,x0,y0,w,h);g.globalCompositeOperation='lighter';g.drawImage(B.c,x0,y0,w,h,x0,y0,w,h);}g.globalCompositeOperation='source-over';};}
  // the older houses: the light is in their panes, found where their night picture is brighter than the day's, and only a little of it lies on the ground under the low ones. (The engine guesses
  // where the windows are, and its pools lay on the ground beside them, brighter than any window)
  {const K={},C=[[0,[255,206,156]],[.35,[255,180,120]],[.75,[240,146,90]],[1,[206,118,74]]];
    const panes=VAL3.panes=spr=>{if(K[spr])return K[spr];const a=SPR[spr],b=SPR[spr+'_n'],i=a&&IMG[a.src],j=b&&IMG[b.src];if(!a||!b)return K[spr]=[];if(!i||!j)return [];const px=(m,im)=>{const c=document.createElement('canvas');c.width=a.fw;c.height=a.fh;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(im,0,0,m.fw,m.fh,a.ax-m.ax,a.ay-m.ay,m.fw,m.fh);return g.getImageData(0,0,a.fw,a.fh).data;};
      const p=px(a,i),q=px(b,j),w=a.fw,h=a.fh,on=new Uint8Array(w*h),L=[];for(let k=0;k<w*h;k++){const o=k*4;if(q[o+3]>120&&q[o]>150&&q[o]>q[o+2]+30&&q[o]+q[o+1]>(p[o+3]>120?p[o]+p[o+1]:0)+70)on[k]=1;}
      for(let k=0;k<w*h;k++){if(on[k]!==1)continue;let n=0,x0=w,x1=0,y0=h,y1=0;const st=[k];on[k]=2;while(st.length){const c=st.pop(),x=c%w,y=(c/w)|0;n++;if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y;for(let v=-3;v<=3;v++)for(let u=-3;u<=3;u++){const X=x+u,Y=y+v;if(X<0||Y<0||X>=w||Y>=h||on[Y*w+X]!==1)continue;on[Y*w+X]=2;st.push(Y*w+X);}}if(n>=24)L.push({x:x0-a.ax,y:y0-a.ay,w:x1-x0+1,h:y1-y0+1});}
      return K[spr]=L;};
    // (they still count as lit for everything else; only the engine's own light pass doesn't see it)
    const back=()=>{if(V3N.hid){V3N.hid=0;for(const h of HOUSES)if(h.v3h){h.v3h=0;h.lit=true;}}};{const _n=nightDeep;nightDeep=function(){const r=_n.apply(this,arguments);back();if(!S.room){V3N.hid=1;for(const h of HOUSES)if(h.v3w&&h.lit){h.v3h=1;h.lit=false;}}return r;};const _r=render;render=function(){try{return _r.apply(this,arguments);}finally{back();}};}
    const _l=lifeLight;lifeLight=function(t,L){back();const r=_l.apply(this,arguments);if(S.room||S.mode==='title'||L<.05)return r;for(const h of HOUSES){if(!h.v3w||!h.lit||h.e.hide)continue;const X=Math.round(sx(h.x)),Y=Math.round(sz(h.e.z));if(X<-260||X>VW+260||Y<-140||Y>VH+300)continue;
        for(const q of panes(h.e.spr)){const x=X+(h.e.flip?-q.x-q.w:q.x)+q.w/2,y=Y+q.y+q.h/2;lctx.fillStyle=`rgba(255,206,140,${.62*L})`;lctx.fillRect(x-q.w/2,Y+q.y,q.w,q.h);glowAt(x,y,Math.max(q.w,q.h)*.8+12,[255,186,116],.42*L);if(q.y+q.h>-78&&q.h>12)nightPool(lctx,x,Y+8,46+q.w*.4,.22*L,C,.46);}}return r;};}
  let shade=null;const {x,z}=VAL3_HOUSE;{const _l=lifeDrawables;lifeDrawables=function(D,t){_l.apply(this,arguments);if(S.room||S.mode==='title')return;const a=smooth(clamp((S.hour-16.6)/1.6,0,1))*(1-nightK);if(a<.02||!onScreen(x,z-3,160))return;
    if(!shade){const im=IMG['spr/v3/farmhouse_back.png'];if(!im)return;shade=document.createElement('canvas');shade.width=136;shade.height=222;const g=shade.getContext('2d');g.drawImage(im,0,117,136,105,0,117,136,105);g.globalCompositeOperation='source-in';g.fillStyle='#26264a';g.fillRect(0,0,136,222);}
    D.push({z:VAL3.fh[1].z+.004,mind:1,draw(){ctx2.globalAlpha=.42*a;ctx2.drawImage(shade,Math.round(sx(x))-122,Math.round(sz(z))-206);ctx2.globalAlpha=1;}});};}   // at dusk the wall under the porch roof is turned from the sun
  {const _s=sunBegin;sunBegin=function(){const r=_s.apply(this,arguments);V3N.L.length=0;V3N.rec=V3N.on&&!S.room&&S.mode!=='title'&&nightK>.5?1:0;return r;};}
  {const _p=partsDraw;partsDraw=function(){V3N.rec=0;return _p.apply(this,arguments);};}
  {const _d=drawSpr;drawSpr=function(name,x,y,clip,dir,frame,o){if(V3N.rec&&(!o||(!o.ctx||o.ctx===ctx2)&&!(o.alpha<.6)))val3NRec(name,x,y,clip,dir,frame,o);return _d.apply(this,arguments);};}
  {const _g=nightMoonGrab;nightMoonGrab=function(DK){if(S.room||!V3N.on)return _g.apply(this,arguments);if(DK>0)val3NGrab();};}
  {const _a=nightMoonAdd;nightMoonAdd=function(DK){if(S.room||!V3N.on)return _a.apply(this,arguments);const m=NIGHT.moon;NIGHT.moon=0;try{_a.apply(this,arguments);}finally{NIGHT.moon=m;}
    const w=V3N.at,l=V3N.lamp;ctx2.save();if(m>.002&&V3N.C){ctx2.globalCompositeOperation='lighter';ctx2.globalAlpha=DK;ctx2.drawImage(V3N.C,0,0);}
    if(w&&l&&V3N.a>0){ctx2.globalCompositeOperation='screen';ctx2.globalAlpha=Math.min(1,V3N.a*DK);ctx2.drawImage(l.bloom,w.X-l.x,w.Y-l.y);}ctx2.restore();};}
  // the lamp in the window (the Keeper's part says whether it burns, and how high): its light is this one instead of the round glow
  // the street lamps' pools: amber enough that grass under them stays grass, not olive
  {const C=[[0,[255,206,156]],[.3,[255,180,120]],[.7,[246,150,92]],[1,[212,122,76]]];nightLamp=function(X,footY,bulbY,a){nightPool(lctx,X,footY-4,3.6*PPM,.95*a,C,.7);glowAt(X,bulbY+8,70,[255,176,112],.3*a);glowAt(X,bulbY,14,[255,230,184],.9*a);};}
  // the board over the churchyard's gate, MARROW HOLLOW. Its oak hangs just where a face is when you stand inside, by his grave: it goes clear while you're behind it
  {let a=1,was=0;const _l=lifeDrawables;lifeDrawables=function(D,t){_l.apply(this,arguments);if(S.room||S.mode==='title')return;const x=V3CY.g[0],z=V3CY.g[1]+4.72;if(!onScreen(x,z,140))return;const n=performance.now(),d=Math.min(.1,(n-was)/1000);was=n;
    const to=Math.abs(P.x-x)<2.2&&P.z<z-.15&&P.z>z-3.4?(typeof CUT3!=='undefined'&&CUT3.cur?0:.15):1;a+=(to-a)*(1-Math.exp(-d*9));if(Math.abs(to-a)<.01)a=to;D.push({z,mind:1,draw(){drawSpr('v3_gate_arch',sx(x),sz(z),null,null,0,a<1?{alpha:a}:undefined);}});};}
  // Coyle's at night, the one lit front on the street: its panes in their own shapes, the lamp by the door, and what falls from them over the boards, the steps and the footway
  {const C=[[0,[255,206,156]],[.35,[255,180,120]],[.75,[240,146,90]],[1,[206,118,74]]],PN=[[53,156,50,32],[185,156,50,32],[125,156,15,29],[150,156,14,29]];const _l=lifeLight;lifeLight=function(t,L){const r=_l.apply(this,arguments);if(S.room||S.mode==='title'||L<.05||!val3StLit())return r;const X=Math.round(sx(V3ST.x))-144,Y=Math.round(sz(V3ST.z))-236;if(X<-420||X>VW+160||Y<-330||Y>VH+60)return r;
    for(const [x,y,q,a] of [[70,230,112,.5],[144,226,92,.42],[218,230,112,.5],[144,258,190,.34]])nightPool(lctx,X+x,Y+y,q,a*L,C,.42);
    for(const [x,y,w,h] of PN){lctx.fillStyle=`rgba(255,212,150,${.8*L})`;lctx.fillRect(X+x,Y+y,w,h);}lctx.fillStyle=`rgba(255,206,140,${.78*L})`;lctx.fillRect(X+119,Y+71,17,23);
    for(const [x,y,q,a] of [[78,176,58,.4],[210,176,58,.4],[144,172,40,.34],[127,84,30,.3],[113,161,20,.8]])glowAt(X+x,Y+y,q,[255,186,116],a*L);return r;};}
  // Pruitt's: the lamp over the board, under the red edge of the roof's arch and never on the roof itself, a light turned low behind the doors, the pump's globe; Bell's: the seed window, and a line between the doors
  {const C=[[0,[255,206,156]],[.35,[255,180,120]],[.75,[240,146,90]],[1,[206,118,74]]];const _l=lifeLight;lifeLight=function(t,L){const r=_l.apply(this,arguments);if(S.room||S.mode==='title'||L<.05||!VAL3.garage||!val3Dark())return r;const at=q=>[Math.round(sx(q.x)),Math.round(sz(q.z))],on=(X,Y)=>X>-320&&X<VW+320&&Y>-130&&Y<VH+240;
    {const [X,Y]=at(V3GA);if(on(X,Y)){lctx.fillStyle=`rgba(255,190,112,${.5*L})`;for(const [x,w] of [[-118,18],[-97,18],[-76,18],[-54,18]])lctx.fillRect(X+x,Y-65,w,15);
      lctx.save();lctx.beginPath();lctx.moveTo(X-136,Y+8);for(let d=-58;d<=58;d+=4)lctx.lineTo(X-78+d,Y-116+30*(d/58)**2);lctx.lineTo(X-20,Y+8);lctx.closePath();lctx.clip();glowAt(X-77,Y-106,70,[255,190,122],.7*L);glowAt(X-77,Y-70,86,[255,184,116],.42*L);lctx.restore();glowAt(X-77,Y-110,7,[255,236,196],.9*L);
      nightPool(lctx,X-76,Y+10,118,1.05*L,C,.55);lctx.fillStyle=`rgba(255,206,130,${.7*L})`;lctx.fillRect(X-130,Y-3,83,2);const p=[X+214,Y+13];lctx.fillStyle=`rgba(255,214,120,${.55*L})`;lctx.beginPath();lctx.arc(p[0],p[1]-73,9,0,7);lctx.fill();glowAt(p[0],p[1]-72,26,[255,206,130],.5*L);nightPool(lctx,p[0],p[1],44,.42*L,C,.6);}}
    {const [X,Y]=at(V3FE);if(on(X,Y)){lctx.fillStyle=`rgba(255,210,146,${.72*L})`;lctx.fillRect(X+63,Y-57,41,32);glowAt(X+83,Y-42,46,[255,186,116],.34*L);nightPool(lctx,X+83,Y+8,78,.8*L,C,.6);lctx.fillStyle=`rgba(255,196,120,${.6*L})`;lctx.fillRect(X-1,Y-56,2,54);nightPool(lctx,X,Y+4,36,.55*L,C,.6);}}return r;};}
  // the parsonage: the kitchen, under the porch roof, and the oven banked. The forge: its fire, breathing with the bellows and stopped by the arch; or, shut, the line of it between the doors
  {const C=[[0,[255,206,156]],[.35,[255,180,120]],[.75,[240,146,90]],[1,[206,118,74]]],F=[[0,[255,196,120]],[.35,[255,160,84]],[.75,[232,116,60]],[1,[190,84,44]]];const _l=lifeLight;lifeLight=function(t,L){const r=_l.apply(this,arguments);if(S.room||S.mode==='title'||L<.05||!VAL3.forge)return r;const at=q=>[Math.round(sx(q.x)),Math.round(sz(q.z))],on=(X,Y)=>X>-340&&X<VW+340&&Y>-150&&Y<VH+240;
    {const [X,Y]=at(V3PA);if(on(X,Y)&&val3Dark()){lctx.save();lctx.beginPath();lctx.rect(X-400,Y-74,900,500);lctx.clip();lctx.fillStyle=`rgba(255,208,142,${.72*L})`;lctx.fillRect(X+41,Y-63,34,27);glowAt(X+58,Y-50,52,[255,186,116],.4*L);nightPool(lctx,X+60,Y+4,92,.62*L,C,.54);lctx.restore();nightPool(lctx,X+116,Y+2,34,.36*L,F,.53);}}
    {const [X,Y]=at(V3FO),k=val3FoNow(),open=k==='low'||k==='up'||k==='blown';if(on(X,Y)&&k!=='shut'){const im=IMG['mem:v3_'+(open?'fire_'+k:'shut_fire')],a=(k==='low'?.6:k==='blown'?1.2:1)*(open?1+Math.sin(t*1.9)*.06+Math.sin(t*11.3)*.025:1);if(open){lctx.save();lctx.beginPath();lctx.rect(X-400,Y-76,900,500);lctx.clip();
          nightPool(lctx,X+6,Y+10,178,.8*a*L,F,.49);lctx.beginPath();lctx.rect(X-36,Y-76,80,78);lctx.clip();glowAt(X+22,Y-40,70,[255,170,92],.75*a*L);lctx.restore();}else nightPool(lctx,X,Y+2,48,.5*L,F,.54);
        if(im){lctx.save();lctx.globalAlpha=Math.min(1,L*a);lctx.drawImage(im,X-138,Y-200);lctx.restore();}}}return r;};}
  // Agnes's porch light: the strongest on that side. It hangs under the porch roof, so nothing of the house over the roof's edge has any of it; her windows are turned low
  {const C=[[0,[255,214,158]],[.3,[255,186,118]],[.7,[244,150,90]],[1,[206,118,74]]];const _l=lifeLight;lifeLight=function(t,L){const r=_l.apply(this,arguments);if(S.room||S.mode==='title'||L<.05)return r;
    {const X=Math.round(sx(V3AG.x)),Y=Math.round(sz(V3AG.z));if(X>-260&&X<VW+260&&Y>-120&&Y<VH+200){const f=1+Math.sin(t*7.3)*.015+Math.sin(t*3.1)*.02;
      lctx.fillStyle=`rgba(255,176,110,${.2*L})`;for(const [x,y,w,h] of [[-88,-66,8,31],[-81,-66,33,31],[-47,-66,8,31]])lctx.fillRect(X+x,Y+y,w,h);
      if(V3AG.on){lctx.save();lctx.beginPath();lctx.rect(X-400,Y-79,900,500);lctx.clip();nightPool(lctx,X+56,Y+2,176*f,.98*L,C,.5);nightPool(lctx,X+56,Y-44,62*f,.6*L,C,.8);glowAt(X+56,Y-68,26,[255,226,176],.95*L);lctx.fillStyle=`rgba(255,214,150,${.34*L})`;lctx.fillRect(X+8,Y-66,19,16);lctx.restore();}}}
    if(val3PostLit()){const X=Math.round(sx(V3PO.x)),Y=Math.round(sz(V3PO.z));if(X>-240&&X<VW+240&&Y>-120&&Y<VH+200){lctx.fillStyle=`rgba(255,206,140,${.5*L})`;lctx.fillRect(X-81,Y-67,39,36);nightPool(lctx,X-62,Y+6,70,.3*L,C,.45);nightPool(lctx,X+32,Y+4,84,.5*L,C,.5);glowAt(X+32,Y-54,22,[255,214,150],.85*L);}}
    return r;};}
  // the square after five: each table's candles throw their pool on the stones behind it, the lanterns hang over all of it and are the brighter
  {const C=[[0,[255,210,152]],[.35,[255,184,118]],[.75,[240,146,90]],[1,[204,116,74]]];const _l=lifeLight;lifeLight=function(t,L){const r=_l.apply(this,arguments);if(S.room||S.mode==='title'||L<.05)return r;const X0=sx(150),Y0=sz(44);if(X0<-420||X0>VW+420||Y0<-260||Y0>VH+330)return r;
    if(val3TabNow()==='lit')V3SQ.T.forEach(([x,z],i)=>{const X=sx(x),Y=sz(z)-48;if(X<-90||X>VW+90||Y<-60||Y>VH+60)return;const f=1+Math.sin(t*8+i*2.1)*.02+Math.sin(t*13.7+i)*.015;nightPool(lctx,X,Y,86*f,.84*L,C,.535);nightPool(lctx,X,Y+14,70,.42*L,C,.5);for(const a of [-31,20])glowAt(X+a,Y-12,15*f,[255,206,140],.8*L);});
    if(V3SQ.l[0].spr.endsWith('_lit'))for(const [x,z] of V3SQ.L){const X=sx(x),Y=sz(z);if(X<-100||X>VW+100||Y<-70||Y>VH+130)continue;nightPool(lctx,X,Y-20,150,.8*L,C,.46);nightPool(lctx,X,Y-14,84,.36*L,C,.5);for(const [a,b,q] of [[-46,-92,26],[-16,-84,28],[16,-84,28],[46,-92,26]])glowAt(X+a,Y+b,q,[255,196,120],.62*L);}
    return r;};}
  // the church at night: a lamp left burning behind two of its windows, the fan over the door and the round one; what falls out of them lies on the grass
  {const _l=lifeLight;lifeLight=function(t,L){const r=_l.apply(this,arguments);if(S.room||S.mode==='title'||L<.05||!val3ChLit())return r;const X=sx(PLACE_MARKS.church.door[0]),Y=sz(PLACE_MARKS.church.door[1]-.5);if(X<-420||X>VW+160||Y<-90||Y>VH+260)return r;
    for(const [x,y,q,a] of [[80,-50,20,.95],[118,-50,20,.95],[80,-34,15,.7],[118,-34,15,.7],[1,-68,24,.95],[1,-121,19,.95]])glowAt(X+x,Y+y,q,[255,206,140],a*L);for(const x of [80,118])glowAt(X+x+3,Y+16,34,[240,150,92],.42*L);glowAt(X+1,Y+12,40,[240,150,92],.34*L);return r;};}
  let hung=false;const hang=()=>{hung=true;{const _i=interiorLight;interiorLight=function(L){const r=_i.apply(this,arguments),k=NIGHT.dk||0;if(!S.room&&V3N.on&&k>0){lctx.globalCompositeOperation='multiply';lctx.fillStyle=`rgb(255,${255-14*k|0},${255-44*k|0})`;lctx.fillRect(0,0,VW,VH);lctx.globalCompositeOperation='lighter';}return r;};}   // close to a flame the light runs to white and grass turns green: it stays amber
    const _l=lifeLight;lifeLight=function(t,L){const w=typeof KP3!=='undefined'&&KP3.win,h=HOUSES[0];V3N.a=0;V3N.at=null;if(!V3N.on||!w||!h||S.room||S.mode==='title'||typeof kp3Flame!=='function')return _l.apply(this,arguments);
    if(!V3N.lamp)V3N.lamp=val3NLamp();if(!V3N.lamp)return _l.apply(this,arguments);KP3.win=null;try{_l.apply(this,arguments);}finally{KP3.win=w;}
    const f=kp3Flame(t);if(!f)return;const q=V3N.lamp,X=Math.round(sx(h.x))+60,Y=Math.round(sz(h.z))-47;V3N.at={X,Y};V3N.a=Math.min(1,f*Math.min(1,L*6)*(.4+.6*L));if(X-q.x>VW||Y-q.y>VH||X-q.x+430<0||Y-q.y+300<0){V3N.a=0;return;}lctx.globalAlpha=V3N.a;lctx.drawImage(q.c,X-q.x,Y-q.y);lctx.globalAlpha=1;};};
  {const _r=render;render=function(){if(!hung)hang();return _r.apply(this,arguments);};}}
// ---------------------------------------------------------------- the yard's own new art (spr/v3, loose files): the farmhouse in its layers, the well, the split-rail fence
const VAL3_ART={farmhouse_back:[244,222,122,172,[-3.72,-1.25,.41,.09]],farmhouse_front:[244,222,122,197,[-3.75,-.5,.45,0]],farmhouse_wing:[244,222,122,206,[.44,-1.44,3.28,0]],farmhouse_lamp:[244,222,122,206],farmhouse_shadow:[334,282,122,206],
  well:[74,92,34,87,[-.875,-.56,.875,0]],well_shadow:[75,39,28,18],woodpile:[74,50,36,44,[-1,-.312,1,0]],woodpile_shadow:[78,26,32,9],chopping_block:[56,50,22,45,[-.5,-.312,.5,0]],chopping_block_bare:[56,50,22,45,[-.5,-.312,.5,0]],chopping_block_shadow:[48,26,18,12],shipping_box:[60,58,30,53,[-.75,-.375,.75,0]],shipping_box_shadow:[64,26,25,10],
  tex_soil_dry:[320,256,0,0],tex_setts:[384,384,0,0],tex_walk:[384,384,0,0],tex_tar:[384,384,0,0],soil_mask:[512,288,0,0],soil_shade:[512,288,0,0],soil_wet_mask:[512,288,0,0],
  g_grass:[768,768,0,0],g_dirt:[512,512,0,0],g_bits:[560,457,0,0],g_leaf:[256,512,0,0],g_grit:[256,256,0,0],g_wood:[512,512,0,0],g_bank:[256,60,0,0],leaves:[35,18,0,0],oak_shadow:[190,90,78,34],fence_h_a:[80,38,6,35],fence_h_b:[80,38,6,35],fence_h_c:[80,38,6,35],fence_h_down:[80,38,6,35],fence_end:[14,38,6,35],fence_v_a:[18,102,7,99],fence_v_b:[18,102,7,99]};for(let i=1;i<=8;i++)VAL3_ART['oak_'+i]=[176,184,88,176,[-.406,-.281,.406,.062]];for(const c of ['gold','green'])for(const v of 'abc')VAL3_ART['bush_'+c+'_'+v]=[56,46,28,41,[-.625,-.281,.625,0]];
Object.assign(VAL3_ART,{church:[344,376,56,360,[-1.47,-1.875,8.66,0]],church_lit:[344,376,56,360,[-1.47,-1.875,8.66,0]],gate_arch:[112,116,56,112],gate_pier:[28,84,14,80],gate_leaf_open:[36,84,2,80],iron_end:[14,46,5,43],hill_tree:[168,172,84,164],lamp_post:[32,92,16,88],lamp_post_lit:[32,92,16,88],
  grave_open:[124,128,62,64],grave_filled:[124,128,62,64],grave_heap:[112,76,56,68],grave_ahead_a:[92,84,46,42],grave_ahead_b:[92,84,46,42],coffin:[40,70,20,31],grave_boards:[124,128,62,64]});
for(const k of 'abc')VAL3_ART['iron_'+k]=[78,46,5,43];for(const k of ['a','b','last'])VAL3_ART['iron_away_'+k]=[24,114,11,111];for(const k of ['a','b','c','d','broken'])VAL3_ART['wall_'+k]=[66,48,0,43];
for(const k of ['stone_slab_a','stone_slab_b','stone_slab_c','stone_block_a','stone_block_b','stone_cross_a','stone_cross_b','cross_wood_a','cross_wood_b'])VAL3_ART[k]=[60,64,30,58];
// Coyle's store (its picture stands on its own wall line, .1 of a pace behind where the boardwalk begins, so whoever is on the boards is drawn over it) and Main Street's things
Object.assign(VAL3_ART,{store:[288,252,144,204,[-4.03,-1.81,4,0]],store_lit:[288,252,144,204,[-4.03,-1.81,4,0]],store_posts:[288,252,144,226],store_posts_lit:[288,252,144,226],barrel_apples:[32,38,15,35],crate_apples:[38,34,18,31],crate_potatoes:[38,34,18,31],sacks:[52,44,24,41],pumpkins:[50,34,24,31],planter:[38,40,18,37,[-.45,-.4,.45,0]],hydrant:[28,36,13,32],
  post:[232,212,116,200,[-3.19,-1.875,3.19,0]],post_lit:[232,212,116,200,[-3.19,-1.875,3.19,0]],mailbox:[30,46,15,41],deadbox:[48,46,24,40],deadbox_empty:[48,46,24,40],trolley:[64,54,30,49],pots:[46,42,23,37],pots_b:[46,42,23,37],slabs:[56,22,28,2]});
for(const k of ['','_lit','_out']){VAL3_ART['agnes'+k]=[252,252,140,211,[-3.75,-1.1,3.19,-.3]];VAL3_ART['agnes_porch'+k]=[252,252,140,230];}   // her house on its own wall line, and the front of her porch
// the square
Object.assign(VAL3_ART,{fountain:[132,128,66,124],fountain_ring:[176,92,88,76],form:[120,24,60,20],chalkboard:[76,84,38,78],stall_apples:[108,112,54,104],stall_squash:[108,112,54,104],memorial:[56,116,28,110]});
for(const k of ['lanterns','lanterns_lit','lanterns_b','lanterns_b_lit'])VAL3_ART[k]=[164,128,82,122];for(const k of ['laid_a','laid_b','laid_b2','laid_c','laid_c2','laid_ringed','lit_a','lit_b','lit_b2','lit_c','lit_c2','lit_ringed','bare_a','bare_b','bare_c'])VAL3_ART['table_'+k]=[128,76,64,70];
// what the third chapter's small jobs need: Agnes's outhouse, the crop-watch platform, a line of white paint across a road, a ring of chalk on a rock (put together by tools/v3/tiles3.py)
Object.assign(VAL3_ART,{outhouse:[43,85,21,81,[-.64,-1,.64,0]],platform:[124,150,62,146],burnt_a:[104,146,52,134],burnt_b:[112,112,56,100],burnt_c:[96,134,48,122],roadcrack:[60,30,30,15],fingerpost:[52,64,25,60],stripe:[14,116,7,58],coat_post:[34,54,16,51],coat_hook:[20,30,9,3],cornleaf:[26,9,13,6],clock:[25,25,12,12],chalk_a:[18,18,9,9],chalk_b:[18,18,9,9],chalk_c:[18,18,9,9]});
// Pruitt's garage and Bell's feed shop
{const g=[-4.25,-1.875,4.125,0],f=[-3.5,-1.875,3.5,0];Object.assign(VAL3_ART,{garage:[304,216,154,202,g],garage_lit:[304,216,154,202,g],feed:[272,266,136,250,f],feed_lit:[272,266,136,250,f],pump:[40,92,19,86],pump_lit:[40,92,19,86],tyres:[58,46,28,41],drums:[50,46,25,41],trough:[66,34,32,29]});
  for(const k of ['','_alone'])VAL3_ART['towtruck'+k]=[192,116,92,104];for(const k of ['','_empty']){VAL3_ART['feedcart'+k]=[78,66,30,60];VAL3_ART['dogbed'+k]=[98,44,54,39];}for(const k of ['bale','bales'])VAL3_ART[k]=[70,50,34,44];}
// the parsonage (its porch's front is a picture of its own, for whoever stands on it) and Brannock's forge (open by day, shut at night; the coals and the flames are laid on). Both are sorted at the back of
// what you see into: the parsonage at its wall, the forge at the back of its open mouth, so a person on the porch or at the hearth stands before them
{for(const k of ['parsonage','parsonage_lit'])VAL3_ART[k]=[288,230,132,200,[-3.0625,-1.1875,4.21875,.25]];for(const k of ['parsonage_front','parsonage_lit_front'])VAL3_ART[k]=[288,230,132,208];for(const k of ['forge','forge_shut'])VAL3_ART[k]=[292,214,138,140,[-3.5,0,4.0625,1.875]];
  for(const k of ['coals_low','coals_up','coals_blown','fire_low','fire_up','fire_blown','shut_glow','shut_fire'])VAL3_ART['forge_'+k]=[292,214,138,140];Object.assign(VAL3_ART,{clothesline:[142,78,71,72],barrow:[82,55,41,49],barrow_empty:[82,55,41,49],herbs:[86,50,43,44],anvil:[54,48,26,43],tub:[42,42,21,37],coal:[78,54,39,48],cartwheel:[60,62,28,57],grindstone:[60,62,29,56]});}
// Lower Marrow under Black Lake, the dam and its wheel, Nan's rail, and the ten small stones (tools/v3/tiles3.py puts them together)
{const W={spire_high:[84,71],spire_low:[84,97],roof_church:[128,54],roof_mill:[120,51],roof_baker:[98,49],roof_inn:[128,55],roof_gate:[64,38],stack_a:[64,50],stack_b:[64,37],sign_lower:[70,56],weathercock:[42,46]};for(const [k,[w,h]] of Object.entries(W))VAL3_ART[k]=[w,h,w>>1,h-4];
  Object.assign(VAL3_ART,{sluice_a:[34,44,17,41],sluice_b:[34,44,17,41],float_rail:[86,44,43,43],dam:[568,180,284,174]});for(let i=1;i<=10;i++)VAL3_ART['old_'+i]=[20,26,10,24];}
// (a line of moon on each, for the night: the same size, laid over the dark in the piece's own place)
for(const k of Object.keys(VAL3_ART))if(/^(farmhouse_(back|wing)|well|woodpile|chopping_block|shipping_box|fence_(h_.+|v_.|end)|oak_\d|bush_.+|church|church_lit|iron_.+|gate_.+|wall_.+|stone_.+|cross_wood_.|lamp_post|lamp_post_lit|hill_tree|store.*|barrel_.+|crate_.+|sacks|pumpkins|planter|hydrant|post|post_lit|mailbox|deadbox|deadbox_empty|trolley|pots|pots_b|agnes.*|fountain|form|chalkboard|stall_.+|memorial|lanterns.*|table_.+|garage.*|feed.*|towtruck.*|pump|pump_lit|tyres|drums|trough|dogbed.*|bales?|parsonage(_lit)?|forge(_shut)?|clothesline|barrow(_empty)?|herbs|anvil|tub|coal|cartwheel|grindstone|burnt_.|fingerpost|outhouse|coat_post|coat_hook)$/.test(k))VAL3_ART[k+'_moon']=VAL3_ART[k].slice(0,4);
const VAL3_HOUSE={x:.97,z:-9.4};   // the foot of its picture: its door comes out over x 0
// where a heavy thing meets the ground: a few dark rows right under its foot, a touch to the right, painted into its own picture (the moon's sheet is only made the same size)
function val3Under(k,src,q){const w=q[0]+6,h=q[1]+5,cv=()=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c;},c=cv(),g=c.getContext('2d'),im=IMG[src];if(!/_moon$/.test(k)){const s=cv(),t=s.getContext('2d'),y0=q[3]-12;t.drawImage(im,0,y0,q[0],14,0,y0,q[0],14);t.globalCompositeOperation='source-in';t.fillStyle='#261a2c';t.fillRect(0,0,w,h);
    for(const [a,L] of [[.26,[[1,3],[3,3],[4,2]]],[.4,[[0,1],[1,2],[2,1]]]]){const u=cv(),v=u.getContext('2d');for(const [x,y] of L)v.drawImage(s,x,y);g.globalAlpha=a;g.drawImage(u,0,0);}g.globalAlpha=1;const m=SPR['v3_'+k];m.src='mem:v3_'+k;m.fw=w;m.fh=h;IMG[m.src]=c;}
  else IMG[src]=c;g.drawImage(im,0,0);}
// the town hall's clock, stopped at two, where its little round window was
function val3Clock(){const m=SPR.townhall,a=m&&IMG[m.src],b=IMG['spr/v3/clock.png'];if(!a||!b||a.v3clock)return;const c=document.createElement('canvas');c.width=a.width;c.height=a.height;const g=c.getContext('2d');g.drawImage(a,0,0);g.drawImage(b,169,97);c.v3clock=1;IMG[m.src]=c;}
// the forge with its fire in it, one picture for each strength; and its flames in white, to keep them bright once the dark is on
function val3FoArt(){for(const [to,a,b] of [['low','forge','coals_low'],['up','forge','coals_up'],['blown','forge','coals_blown'],['glow','forge_shut','shut_glow']]){const p=IMG['spr/v3/'+a+'.png'],q=IMG['spr/v3/forge_'+b+'.png'];if(!p||!q)continue;const c=document.createElement('canvas');c.width=292;c.height=214;const g=c.getContext('2d');g.drawImage(p,0,0);g.drawImage(q,0,0);IMG['mem:v3_forge_'+to]=c;SPR['v3_forge_'+to]=Object.assign({},SPR['v3_'+a],{src:'mem:v3_forge_'+to});}
  for(const k of ['fire_low','fire_up','fire_blown','shut_fire']){const p=IMG['spr/v3/forge_'+k+'.png'];if(!p)continue;const c=document.createElement('canvas');c.width=292;c.height=214;const g=c.getContext('2d');g.drawImage(p,0,0);g.globalCompositeOperation='source-in';g.fillStyle='#fff';g.fillRect(0,0,292,214);IMG['mem:v3_'+k]=c;}}
function val3Art(){let left=2,all=Object.keys(VAL3_ART).length;const done=k=>{if(!--all||/^g_/.test(k)&&t3GArt()){T3N.ok=true;t3Pave();t3Redo();}if(!all){val3CyArt();val3FoArt();}if(k!=='farmhouse_wing'&&k!=='farmhouse_lamp'||--left)return;   // the wing with its lamp lit, for the dark (keep3.js finds the window in it)
    const a=IMG['spr/v3/farmhouse_wing.png'],b=IMG['spr/v3/farmhouse_lamp.png'];if(!a||!b)return;const c=document.createElement('canvas');c.width=244;c.height=222;const g=c.getContext('2d');g.drawImage(a,0,0);g.drawImage(b,0,0);IMG['mem:v3_farmhouse_wing_n']=c;SPR.v3_farmhouse_wing_n=Object.assign({},SPR.v3_farmhouse_wing,{src:'mem:v3_farmhouse_wing_n'});};
  for(const [k,q] of Object.entries(VAL3_ART)){const src='spr/v3/'+k+'.png';SPR['v3_'+k]={src,fw:q[0],fh:q[1],ax:q[2],ay:q[3],foot:q[4]||[0,0,0,0]};if(VAL3_ART[k+'_moon'])SPR['v3_'+k].moon='spr/v3/'+k+'_moon.png';const im=new Image();im.onload=()=>{IMG[src]=im;if(/^(well|woodpile|chopping_block|chopping_block_bare|shipping_box)(_moon)?$/.test(k))val3Under(k,src,q);done(k);};im.onerror=()=>{if(typeof PACK!=='undefined'&&PACK[src]&&im.src!==PACK[src]){im.src=PACK[src];return;}console.warn('no art: '+src);done(k);};im.src=src+'?b='+BUILD_ID;}
  SPR.v3_church_n=SPR.v3_church_lit;for(const k of ['v3_store','v3_store_lit'])Object.assign(SPR[k],{bw:8,chim:[82,-198]});for(const k of ['v3_garage','v3_garage_lit'])Object.assign(SPR[k],{bw:8,chim:[96,-152]});for(const k of ['v3_feed','v3_feed_lit'])SPR[k].bw=7;for(const k of ['v3_agnes','v3_agnes_lit','v3_agnes_out'])Object.assign(SPR[k],{bw:7,chim:[72,-183]});for(const k of ['v3_post','v3_post_lit'])Object.assign(SPR[k],{bw:6.4,chim:[44,-186]});Object.assign(SPR.v3_farmhouse_wing,{bw:7.6,chim:[-93,-198]});
  for(const k of ['v3_parsonage','v3_parsonage_lit'])Object.assign(SPR[k],{bw:6.2,chim:[116,-180]});for(const k of ['v3_forge','v3_forge_shut'])Object.assign(SPR[k],{bw:7,chim:[84,-138]});}
// back, porch, front room: three pictures of one house, each sorted where it stands, so you go up the steps and stand on the porch between them
function val3House(){const {x,z}=VAL3_HOUSE,box=(a,b,c,d)=>addRect(x+a/PPM,z+b/PPM,x+c/PPM,z+d/PPM);
  VAL3.fh=[obj('v3_farmhouse_wing',x,z,{kind:'bld',noCol:1,noSteps:1,v3fh:1}),obj('v3_farmhouse_back',x,z-34/PPM,{kind:'bld',noCol:1,noSteps:1,v3fh:2}),obj('v3_farmhouse_front',x,z-9/PPM,{kind:'prop',noCol:1,noSteps:1,v3fh:2})];
  HOUSES.unshift({e:VAL3.fh[0],x,z,lit:false,w:7.6});
  box(-119,-74,13,-31);box(14,-46,105,0);box(-122,-14,-53,-6);box(-10,-14,13,-6);box(-122,-34,-117,-6);box(-79,-30,-62,-23);
  PORCH_DECKS.push({x0:x-122/PPM,x1:x+13/PPM,z0:z-31/PPM,z1:z-10/PPM,h:0,sx:9e3,shw:0,sz0:0,sz1:z-6/PPM},{x0:x-49/PPM,x1:x-13/PPM,z0:z-10/PPM,z1:z+8/PPM,h:0,sx:9e3,shw:0,sz0:0,sz1:z+8/PPM});}   // boards underfoot
T3N.at=()=>1;   // the new ground, everywhere
const val3ChLit=()=>S.hour>=17&&S.hour<=24||S.hour<1;   // Hale keeps a lamp in there till late
const V3NEWOAK={maple_orange:1,maple_red:1,oak_russet:1};
// a tree on the farm's new ground is drawn from the new oaks, no two beside each other alike; its leaves lie under it
const V3BUSH={bush_gold:'gold',bush_red:'gold',sumac:'gold',bush_green:'green',elder:'green',holly:'green',juniper:'green'};
const val3Oak=(s,x,z)=>T3N.at(x,z)<=.5?s:V3NEWOAK[s]?'v3_oak_'+(1+((hash(x*3|0,z*5|0)*8)|0)%8):V3BUSH[s]?'v3_bush_'+V3BUSH[s]+'_'+'abc'[(hash(x*7|0,z*3|0)*3|0)%3]:s;
// the farm's field, tilled: long furrows that run on from square to square, sampled from one big piece of turned earth, with ragged edges; water darkens it and stops short of a dry neighbour
const V3SOIL={d:null,no:0,dry:['#573c36','#6b4a3c','#805b45','#986f51','#ab8462'],wet:['#35262d','#443234','#543d3b','#664b45','#7c5f56']};
function val3SoilData(){if(V3SOIL.d||V3SOIL.no)return V3SOIL.d;const D={};for(const n of ['tex_soil_dry','soil_mask','soil_shade','soil_wet_mask']){const m=SPR['v3_'+n],im=m&&IMG[m.src];if(!im||!im.width)return null;const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(im,0,0);const a=PX.read(g,0,0,c.width,c.height).data,o=new Uint8Array(c.width*c.height);for(let i=0;i<o.length;i++)o[i]=a[i*4];D[n]={w:c.width,o};}
  const hex=L=>L.map(h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)));D.dry=hex(V3SOIL.dry);D.wet=hex(V3SOIL.wet);return V3SOIL.d=D;}
function val3Soil(){const _t=soilTile;soilTile=function(i,j,up,dn,lf,rt,wet){const F=FIELD,D=i>=0&&j>=0&&i<F.w&&j<F.h?val3SoilData():null;if(!D)return _t.apply(this,arguments);
    const W=(a,b)=>{const q=tileAt(i+a,j+b);return !!(q&&q.tilled&&((q.crop&&q.crop.watered)||q.wet));},ed=(up?1:0)+(dn?2:0)+(lf?4:0)+(rt?8:0),wn=wet?(W(0,-1)?1:0)+(W(0,1)?2:0)+(W(-1,0)?4:0)+(W(1,0)?8:0):-1,key='v3:'+i+','+j+','+ed+','+wn;let c=SOIL_CACHE.get(key);if(c)return c;if(SOIL_CACHE.size>4000)SOIL_CACHE.clear();
    c=document.createElement('canvas');c.width=c.height=32;const g=c.getContext('2d'),im=g.createImageData(32,32),o=im.data,r=((j%3)*3+i%3)*32,tx=(i%10)*32,ty=(j%8)*32;
    for(let y=0;y<32;y++)for(let x=0;x<32;x++){const a=(r+y)*512+ed*32+x;if(!D.soil_mask.o[a])continue;const L=D.tex_soil_dry.o[(ty+y)*320+tx+x];let t=0;for(let k=1;k<5;k++)if(Math.abs(D.dry[k][0]-L)<Math.abs(D.dry[t][0]-L))t=k;t=Math.max(0,Math.min(4,t+Math.trunc((D.soil_shade.o[a]-128)/40)));
      const q=(wn>=0&&D.soil_wet_mask.o[(r+y)*512+wn*32+x]?D.wet:D.dry)[t],p=(y*32+x)*4;o[p]=q[0];o[p+1]=q[1];o[p+2]=q[2];o[p+3]=255;}
    g.putImageData(im,0,0);SOIL_CACHE.set(key,c);return c;};}
function val3Bushes(){for(const o of OBJ)if(!o.room&&o.kind==='bush'&&V3BUSH[o.spr])o.spr=val3Oak(o.spr,o.x,o.z);}   // the farm's bushes: gold and green, three of each
// a run of split rail: posts two paces apart, so runs are an even number of paces long; b: which picture lies crooked ('down': a rail has dropped)
function val3Rail(x1,z1,x2,z2,b){addSeg(x1,z1,x2,z2,.14);fenceDefs.push([x1,z1,x2,z2]);const F=(s,x,z)=>obj('v3_fence_'+s,x,z,{kind:'fence',noCol:1});
  if(Math.abs(x2-x1)<Math.abs(z2-z1)){for(let z=Math.max(z1,z2),e=Math.min(z1,z2);z>e+.5;z-=2)F('v_'+(hash(x1*3|0,z|0)<.5?'a':'b'),x1,z);return;}
  const n=Math.round((x2-x1)/2),dn=b?((hash(x1|0,z1|0)*(n-1))|0)+1:-1;for(let i=0;i<n;i++)F(i===dn?'h_down':'h_'+'abc'[(hash((x1|0)+i*7,z1|0)*3)|0],x1+i*2,z1);F('end',x2,z1);}
// ---------------------------------------------------------------- Hollow Acre: the house, its yard, the Acre, the field, the lane
function val3Farm(){val3Slab();
  // the shipping box at the gate, the sign, the mailbox, the gate itself
  obj('v3_shipping_box',-7.8,4,{kind:'bin',noCol:1});addRect(-8.55,3.6,-7.05,4);put('signpost',-2.2,4.4,.2,{label:'HOLLOW ACRE'});val3Put(SPR.v3_mailbox?'v3_mailbox':'mailbox',-3.3,1.5,.15,{keep:1});
  val3Rail(-19.4,5.3,-7.4,5.3);val3Rail(-2.6,5.3,9.4,5.3);
  // the yard: the well, the tool shed, the woodpile and its stump, the hen barn
  obj('v3_well',-8,-7.4,{kind:'prop',noCol:1});addRect(-8.875,-7.96,-7.125,-7.4);val3House();val3Put('barrel',-4.1,-9.55,.33);val3Put('barrel',-4.75,-9.95,.33);val3Put('sacks',-5.35,-8.9);obj('v3_woodpile',6.6,-11.8,{kind:'prop',noCol:1});addRect(5.6,-12.15,7.6,-11.8);VAL3.block=obj('v3_chopping_block',5.7,-7.6,{kind:'prop',noCol:1});addRect(5.25,-7.9,6.15,-7.6);
  building('shed',14,-11.4,{porch:false,lit:false});building('barn_b',-16,-13.4,{porch:false,lit:false});val3Put('silo',-11.2,-15.4,.8);{const h=val3Put('hay',-20.15,-9.4);addRect(h.x-.7,h.z-1.2,h.x+.7,h.z);}{const h=val3Put('hay',-21.75,-9.2);addRect(h.x-.7,h.z-1.2,h.x+.7,h.z);}val3Put('cart',18.4,-10.4);addRect(17.2,-11,19.6,-10.4);
  val3Rail(-21,-8.6,-15,-8.6,'c');val3Rail(-21,-8.6,-21,-4.6);val3Rail(-21,-4.6,-13,-4.6);val3Rail(-13,-8.6,-13,-4.6);
  val3Put('pumpkin',-1.1,-9.02,.2);val3Put('jack',1.05,-9.02,.2,{glow:1});val3Put('pumpkin_b',-1.75,-9.1,.2);
  // two old trees by the house, a stand behind it, the big oak
  for(const [n,x,z] of [['maple_orange',-6.4,-13],['maple_gold',5.6,-15.2],['maple_red',-1.8,-17.4],['oak_russet',8.8,-17],['oak_green',-20,-1.2],['maple_red',-12.4,1.6],['oak_russet',20.8,-13.2],['maple_orange',19.6,2.6],['pine_1',-24.4,-6],['pine_3',-25.6,-12.4],['spruce_0',-10.4,-19.6],['maple_green',12.4,-16.2]])val3Tree(n,x,z);
  for(const [s,x,z] of [['red',-14.6,-1.4],['red',11.2,4],['gold',6.6,-12.4],['green',-7.8,-12],['green',10.6,-12.6]]){obj('bush_'+s,x,z,{kind:'bush'});addCircle(x,z-.15,.5);}
  // the Acre: never ploughed. The post's crown is the scarecrow's (scare); a flat stone at its foot; eight stones round it
  obj('v3_share',8,-2.55,{kind:'flat',v3share:1});
  for(let i=1;i<=8;i++){const p=PLACE_MARKS.bounds_path['stone'+i],o=obj(SPR['v3_bound_'+i]?'v3_bound_'+i:'rg_mile',p[0],p[1],{kind:'prop',bound:i});addCircle(o.x,o.z-.1,.24);}
  for(let k=0;k<130;k++){const a=hash(k,411)*6.283,r=Math.sqrt(hash(k,412)),x=8+Math.cos(a)*6.2*r,z=-2.4+Math.sin(a)*3.9*r;if(Math.hypot(x-8,(z+2.9)*1.2)<1.5||Math.abs(x-8)<1.5&&z<-5)continue;obj('tgold',x,z,{kind:'anim',grass:1,fps:1.4,ph:hash(k,413)*2});}
  // the field: fenced, a gap for its gate at the corner nearest the house, a pump and a trough beside it. The stream cuts its far corner: the rails run to the water and stop, and the lane goes over the planks there, north to the quarry and the corn
  const F=FIELD,x0=F.x0-.8,x1=x0+28,z0=F.z0-.8,z1=z0+14;val3Rail(x0,z0,x0+18,z0);val3Rail(x0,z0,x0,z1);val3Rail(x1,z0+2,x1,z1);obj('v3_fence_end',x1,z0+2,{kind:'fence',noCol:1});val3Rail(x0,z1,x0+18,z1,'b');val3Rail(x0+24,z1,x1,z1);
  val3Put('windpump',-16.4,-23.4,.45);obj('blades',-16.4,-23.38,{kind:'anim',fps:6,yoff:135});val3Box('barrel',-18.4,-23.2);val3Obj('bucket',-18.95,-22.95);val3Box('l35_plough',-10.8,-21.4);val3Put('hay',-47.6,-26,0);addRect(-48.3,-27.2,-46.9,-26);
  interact.push({x:-18.5,z:-22.8,r:1.3,label:()=>S.water>=S.waterMax?'Full':'Refill',ok:()=>S.water<S.waterMax,act(){S.water=S.waterMax;SFX.refill();toast('The can is full.',1.6);}});
  val3Say(-2.2,4.9,1.6,'Read','HOLLOW ACRE. E. Hollow, prop. Somebody has scratched a tally into the post.');
}
// what is written on a thing, read up close: this family's name, never the old valley's
function val3Words(){{const _g=ruGraveWords;ruGraveWords=function(o){const w=_g.apply(this,arguments);return Object.assign({},w,{lines:w.lines.map(l=>l==='MARSH'?'THORNE':l)});};}
  {const _k=ruKind;ruKind=function(o){const m=/^v3_(stone_slab|stone_block|stone_cross|cross_wood)/.exec(o.spr||'');return m?{stone_slab:'stone',stone_block:'slab',stone_cross:'cross',cross_wood:'cross'}[m[1]]:_k.apply(this,arguments);};}
  {const _c=crwDraw;crwDraw=function(x,y,f,dir,h){return _c.call(this,x,!S.room&&(f==='perch'||f==='peck')&&Math.abs(y-sz(V3CY.g[1]+V3CY.wall+.03))<1.5&&x>sx(V3CY.g[0]+V3CY.wall0)&&x<sx(V3CY.g[0]+11)?y-30:y,f,dir,h);};}   // (a crow on the wall sits on its coping)
  {const _s=ruSignWords;ruSignWords=function(o){const w=_s.apply(this,arguments);return w&&w.sub?Object.assign({},w,{sub:w.sub.map(l=>l.replace('E. MARSH','E. HOLLOW'))}):w;};}}
// ---------------------------------------------------------------- Church Hill: the church, the parsonage, the churchyard
function val3Hill(){const C=V3CY,G=C.g,O=(n,x,z,o)=>obj('v3_'+n,G[0]+x,G[1]+z,Object.assign({kind:'prop',noCol:1},o||{})),box=(a,b,c,d)=>addRect(G[0]+a,G[1]+b,G[0]+c,G[1]+d);
  // the wall at the back is the crows'. Each length has one dressed stone with a small number cut in it: Silas's nine. It has a gap, and something uses it
  C.run.forEach((k,i)=>O(SPR['v3_wall_n'+(i+1)]?'wall_n'+(i+1):'wall_'+k,C.wall0+i*2,C.wall,{v3wall:i+1,v3k:k}));box(C.wall0,C.wall-.34,C.gap[0],C.wall);box(C.gap[1],C.wall-.34,C.wall0+18,C.wall);
  // iron across the front, up the far side to the wall, and round to the church on the near one; the gate in it, and a way through under the church's own door
  const bay=(x,k)=>O('iron_'+k,x,C.fence,{kind:'fence'}),run=(a,b)=>{addSeg(G[0]+a,G[1]+C.fence,G[0]+b,G[1]+C.fence,.14);fenceDefs.push([G[0]+a,G[1]+C.fence,G[0]+b,G[1]+C.fence]);T3N.lines.push([G[0]+a,G[1]+C.fence,G[0]+b,G[1]+C.fence]);};
  for(let i=0;i<5;i++)bay(-3.75-i*2,'abaca'[i]);bay(-15.75,'c');bay(-13.75,'end');run(-15.75,-13.75);run(-11.75,-1.75);for(let i=0;i<4;i++)bay(1.688+i*2,'caba'[i]);bay(9.688,'end');run(1.688,9.688);
  const side=(x,n)=>{for(let i=0;i<n;i++)O('iron_away_'+(i===n-1?'last':'ab'[i&1]),x,C.away-2*i);const e=C.away-2*(n-1)-38/32;addSeg(G[0]+x,G[1]+C.fence,G[0]+x,G[1]+e,.14);fenceDefs.push([G[0]+x,G[1]+C.fence,G[0]+x,G[1]+e]);};side(C.right,5);side(C.left,3);
  for(const x of [-C.gate,C.gate]){O('gate_pier',x,4.75);addCircle(G[0]+x,G[1]+4.68,.36);}O('gate_leaf_open',-.969,4.656,{shw:0});O(SPR.v3_gate_leaf_open_r?'gate_leaf_open_r':'gate_leaf_open',.969,4.656,{shw:0});
  for(const [n,x,z] of C.stones){O(n,x,z,{v3stone:1,shw:/block/.test(n)?26:/wood/.test(n)?8:15});const w=/block/.test(n)?.8:/wood/.test(n)?.2:.36;box(x-w,z-.32,x+w,z);}
  for(const [x,z] of C.lamps){lamp(G[0]+x,G[1]+z);const l=lamps[lamps.length-1];l.dead=false;l.e.spr='v3_lamp_post';l.e.night='v3_lamp_post_lit';}
  O('hill_tree',...C.tree,{kind:'tree'});addCircle(G[0]+C.tree[0],G[1]+C.tree[1]-.1,.4);val3Box('parkbench',G[0]+C.bench[0],G[1]+C.bench[1]);val3Trail();
  // his grave (the story opens and fills it) and the earth out of it; and two dug ahead ("October's busy"), boarded over, at the back of the hill beyond the church: further off than the widest screen is wide, so none ever shows them with his
  obj('v3_grave_open',G[0],G[1],{kind:'flat',v3grave:1});VAL3.heap=O('grave_heap',...C.heap);C.ahead.forEach(([x,z],i)=>{O('grave_ahead_'+'ab'[i],x,z,{kind:'flat',v3dug:1});box(x-.66,z-.9,x+.66,z+.9);});
  C.old.forEach(([x,z],i)=>O('old_'+(i+1),x,z));addRect(G[0]+C.old[0][0]-.3,G[1]-3.55,G[0]+C.old[9][0]+.3,G[1]-3.2);
  for(let i=0;i<26;i++){const x=C.old[0][0]-.35+i*.245,b=i%2;obj('tgrass',G[0]+x+(hash(i,61)-.5)*.2,G[1]-3.02+b*.42+hash(i,62)*.2,{kind:'anim',grass:1,fps:1.4,ph:hash(i,63)*2});}
  VAL3.church=OBJ.find(o=>o.spr==='v3_church');building('shed_b',192.6,-41.6,{porch:false,lit:false});val3Obj('g_coffins',189.9,-44.6);addRect(189,-45.1,190.8,-44.6);   // Silas's shed, on the new ground
  for(const [n,x,z] of [['deadoak',192.8,-47.6],['maple_red',157.6,-39.4],['oak_russet',148.6,-40.6],['maple_orange',134.6,-34.4],['pine_1',137,-43],['spruce_0',163.6,-51.2],['pine_4',156.4,-52.2],['spruce_1',150,-49.6],['maple_gold',193.8,-37.2],['birch_gold',134.4,-41.6],['pine_0',176,-53.4],['pine_3',182.4,-54.2]])val3Tree(n,x,z);
  for(const [x,z] of [[156.2,-33.6],[163.4,-33.8],[149.6,-29],[147,-28.6]])val3L0(x,z);
  val3Box('parkbench',160,-34.6);val3Box('birdbath',146.8,-32.8);hedgeLine(137.6,-34.8,-29.6);
  val3Put('st_hill',148.1,-18.2,.12);val3Put('st_church',155.1,-27,.12);
  for(const [x,z] of [[153.4,-20.4],[148.4,-20]])val3L0(x,z);
}
// the yard's own footpaths, one square wide: the gate to the grave, the grave to the church door, and the way in under the door; and the ring the whole town trod round him
function val3Trod(){const G=V3CY.g,no=new Set(V3CY.lamps.flatMap(([x,z])=>[-2,-1,0,1,2].flatMap(a=>[-1,0,1].map(b=>t3I(G[0]+x+a,G[1]+z+b))))),set=(x,z)=>{const k=t3I(x,z);if(k>=0&&!T3.wat[k]&&!no.has(k))T3.way[k]=T3W.path;},row=(x0,x1,z)=>{for(let x=x0;x<=x1;x++)set(x,z);},col=(x,z0,z1)=>{for(let z=z0;z<=z1;z++)set(x,z);};
  col(178,-41,-35);col(179,-41,-35);row(165,178,-39);col(165,-43,-39);col(166,-39,-35);for(let z=-46;z<=-39;z++)for(let x=174;x<=183;x++)if(Math.hypot((x-G[0])/2.5,(z-G[1]-.2)/2.5)<1+(hash(x*7,z*5)-.5)*.3)set(x,z);}
// where something comes through the wall's gap and goes back, often enough to flatten the grass: to his grave
function val3Trail(){const T=V3CY.trail.slice(0,4),c=document.createElement('canvas');c.width=64;c.height=132;const g=c.getContext('2d'),X=q=>32+(q+.34)*32,Y=q=>(q+5.1)*32;for(let i=0;i+1<T.length;i++)for(let k=0;k<70;k++){const u=k/70,x=X(T[i][0]+(T[i+1][0]-T[i][0])*u),y=Y(T[i][1]+(T[i+1][1]-T[i][1])*u),h=hash(i*91+k,7),w=(hash(k,i*13)-.5)*13;if(h>.86)continue;g.fillStyle=Math.abs(w)<3.6?(h<.4?'#937252':'#8a7a4e'):(h<.45?'#80734a':'#6f763b');g.fillRect(Math.round(x+w),Math.round(y),2+(h*4|0),1);}
  IMG['mem:v3_trail']=c;SPR.v3_trail={src:'mem:v3_trail',fw:64,fh:132,ax:32,ay:0,foot:[0,0,0,0]};obj('v3_trail',V3CY.g[0]-.34,V3CY.g[1]-5.1,{kind:'flat'});}
// what is painted onto the pieces themselves: the numbers one to nine on the wall's dressed stones, and the gate's other leaf
function val3CyArt(){const D=['010110010010111','110001010100111','110001010001110','101101111001001','111100110001110','011100111101111','111001010010010','111101111101111','111101111001110'];
  const mk=(from,to,fn)=>{for(const e of ['','_moon']){const m=SPR['v3_'+from],im=IMG['spr/v3/'+from+e+'.png'];if(!im)continue;const c=document.createElement('canvas');c.width=m.fw;c.height=m.fh;const g=c.getContext('2d');fn(g,im,e,m);IMG['mem:v3_'+to+e]=c;if(!e)SPR['v3_'+to]=Object.assign({},m,{src:'mem:v3_'+to,moon:'mem:v3_'+to+'_moon'});}};
  V3CY.run.forEach((k,i)=>mk('wall_'+k,'wall_n'+(i+1),(g,im,e)=>{g.drawImage(im,0,0);if(e)return;const [x,y]=V3CY.num[k];[...D[i]].forEach((b,j)=>{if(b!=='1')return;const X=x+5+j%3,Y=y+2+(j/3|0);g.fillStyle='rgba(226,222,214,.55)';g.fillRect(X+1,Y+1,1,1);});[...D[i]].forEach((b,j)=>{if(b==='1'){g.fillStyle='#38343e';g.fillRect(x+5+j%3,y+2+(j/3|0),1,1);}});}));
  mk('gate_leaf_open','gate_leaf_open_r',(g,im,e,m)=>{g.translate(m.fw,0);g.scale(-1,1);g.drawImage(im,0,0);});if(SPR.v3_gate_leaf_open_r)SPR.v3_gate_leaf_open_r.ax=34;
  if(VAL3.built)for(const o of OBJ){if(o.v3wall&&SPR['v3_wall_n'+o.v3wall])o.spr='v3_wall_n'+o.v3wall;if(o.spr==='v3_gate_leaf_open'&&o.x>V3CY.g[0])o.spr='v3_gate_leaf_open_r';}}
// the story draws his grave: open with the coffin down in it, then filled. Here with the new pictures; and the earth stands beside it only while it's open
function val3Grave(){const _a=typeof st3GraveArt==='function'&&st3GraveArt;if(!_a)return;const K={};st3GraveArt=function(open,earth){const I=n=>IMG['spr/v3/'+n+'.png'];if(!open)return I('grave_filled')||_a.apply(this,arguments);const k='o'+!!earth;if(K[k])return K[k];const a=I('grave_open'),b=I('coffin');if(!a||!b)return _a.apply(this,arguments);
    const c=document.createElement('canvas');c.width=124;c.height=128;const g=c.getContext('2d');g.drawImage(a,0,0);g.save();g.beginPath();g.rect(37,26,50,76);g.clip();g.drawImage(b,42,63);g.fillStyle='rgba(6,3,8,.42)';g.fillRect(37,26,50,76);if(earth)for(let i=0;i<16;i++){g.fillStyle=i%3?'#6a4a2c':'#80603a';g.fillRect(46+(i*11)%31,70+(i*7)%26,3,2);}g.restore();return K[k]=c;};}
// ---------------------------------------------------------------- Coyle's General Store: its foot is the middle of the steps at the boardwalk's front edge
const V3ST={x:116,z:20.6,posts:[-111,-37,37,111]};
const val3StLit=()=>S.hour>=16.5&&S.hour<23;   // the shop, and the room above it
const val3Lamp3=(x,z,on)=>{[x,z]=val3Firm('v3_lamp_post',x,z);if(!on){val3Obj('v3_lamp_post',x,z,{kind:'lamp'});addCircle(x,z,.15);return;}lamp(x,z);const l=lamps[lamps.length-1];l.dead=false;l.e.spr='v3_lamp_post';l.e.night='v3_lamp_post_lit';};
function val3Store(){const {x,z}=V3ST,w=z-32/PPM,at=(px,py)=>[x+px/PPM,z+py/PPM];
  VAL3.store=building('v3_store',x,w,{porch:false,lit:false,night:null,noSteps:1});
  PORCH_DECKS.push({x0:x-137/PPM,x1:x+137/PPM,z0:w-.1,z1:z,h:0,sx:9e3,shw:0,sz0:0,sz1:z+.5});
  VAL3.posts=val3Obj('v3_store_posts',...at(0,-10),{noCol:1,shw:0});for(const p of V3ST.posts)addCircle(...at(p,-10),.13);
  addSeg(...at(-137,-3),...at(-44,-3),.06);addSeg(...at(44,-3),...at(137,-3),.06);for(const p of [-137,137])addSeg(...at(p,-32),...at(p,-3),.06);   // up by the steps, not over the edge
  // the goods out on the boards, against the front; they keep the door clear
  for(const [n,p,q,r] of [['barrel_apples',-92,-15,.34],['crate_apples',-60,-17,.42],['crate_potatoes',63,-17,.42],['pumpkins',88,-12,.5]]){val3Obj('v3_'+n,...at(p,q),{noCol:1});const [a,b]=at(p,q);addRect(a-r,b-.32,a+r,b);}
  for(let [n,a,b,r] of [['sacks',110.91,20.63,.5],['hydrant',123.41,22.78,.2],['planter',143.15,21.2,.42]]){if(n==='hydrant')[a,b]=val3Firm('v3_hydrant',a,b);val3Obj('v3_'+n,a,b,{noCol:1});addRect(a-r,b-.34,a+r,b);}
  // the two street lamps here are out at night: the store is the lit place
  val3Lamp3(125.31,22.51);val3Tree('v3_oak_4',109.12,19.29);val3Tree('v3_oak_7',123.88,18.98);
  for(const [n,a,b] of [['gold_c',109.5,20.1],['gold_b',142.7,18.9],['green_c',126.62,19.85],['gold_a',106.38,19.79]]){val3Obj('v3_bush_'+n,a,b,{kind:'bush'});addRect(a-.5,b-.28,a+.5,b);}
  // leaves in the gutter and blown up against the front
  T3N.leaf.push([109.25,23.4,3.75,.16,34,11],[122.1,23.4,2.8,.16,22,12],[116.4,23.5,1.9,.13,8,13],[109.6,20.3,2.8,.8,26,14],[123.6,20,3.1,.9,26,15],[112.4,21.5,1.9,.5,7,16],[125.5,21.9,1.9,.6,8,17],[120.5,20.75,.5,.16,9,18]);for(let k=0,a=131;a<192;k++,a+=5+hash(k,4)*7)T3N.leaf.push([a,hash(k,9)<.6?23.4:26.5,1.2+hash(k,5)*2.4,.17,8+(hash(k,6)*20|0),30+k]);}
// Agnes's house, her porch light burning at every hour (val3AgLamp(false) puts it out, if a scene must), and the post office. The two street lamps by her are out: hers is
// the light on that side of the street
const V3AG={x:104,z:20.6,on:true},V3PO={x:128,z:20.6};
const val3AgLamp=on=>{V3AG.on=!!on;},val3PostLit=()=>S.hour>=16.5&&S.hour<22,val3Dark=()=>S.hour>=17.5||S.hour<6.4;
function val3Agnes(){const {x,z}=V3AG,at=(px,py)=>[x+px/PPM,z+py/PPM],box=(a,b,c,d)=>addRect(...at(a,b),...at(c,d));
  VAL3.agnes=val3Obj('v3_agnes',...at(0,-25),{kind:'bld',noCol:1,noSteps:1});VAL3.agPorch=val3Obj('v3_agnes_porch',...at(0,-6),{noCol:1,shw:0});HOUSES.push({e:VAL3.agnes,x,z,lit:false,w:7});reserve(x-6,z-5,x+5,z+1.6);
  box(-120,-60,-28,0);box(-28,-60,102,-35);for(const p of [-24.5,20.5,99.5])addCircle(...at(p,-8),.1);addSeg(...at(27,-2.5),...at(103,-2.5),.02);addSeg(...at(104,-34),...at(104,-2.5),.04);
  PORCH_DECKS.push({x0:x-26/PPM,x1:x+102/PPM,z0:z-35/PPM,z1:z,h:0,sx:9e3,shw:0,sz0:0,sz1:z+.4});
  val3Obj('v3_slabs',103.97,20.48,{kind:'flat'});for(const [n,a,b,r] of [['pots',102.81,20.79,.55],['pots_b',105.31,20.79,.55]]){val3Obj('v3_'+n,a,b,{noCol:1});addRect(a-r,b-.3,a+r,b);}
  val3Lamp3(99,22.51);val3Lamp3(108.7,22.51);}
// Pruitt's garage at the street's west end and Bell's feed shop at the other. By day the bay and the feed doors stand open; from dusk both are shut: a lamp over Hollis's board and somebody standing behind
// his doors, a light in Ezra's seed window. The boots under the truck are Hollis's: they're there in working hours while he's at the garage, never while he's out in the valley
const V3GA={x:90,z:29.6},V3FE={x:184,z:20.6};
const V3PU=[97.3,28.3];   // the petrol pump
// its island: a raised slab with a kerb, wide enough to stand on; gravel round it runs out to the road
function val3Island(){const [x,z]=V3PU;if(!SPR.v3_island){const W=88,H=40,c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d'),px=(a,b,q)=>{g.fillStyle=q;g.fillRect(a,b,1,1);},L=['#7d7672','#8b847d','#978f86'],K=['#a89f92','#b9af9f'],F=['#5c5654','#4a4648'];
    const cut=(a,b)=>{const u=Math.min(a,W-1-a),v=Math.min(b,H-7-b);return v<0?0:u+v<5?0:u+v<8||u<3||v<3?1:2;};
    for(let b=0;b<H;b++)for(let a=0;a<W;a++){const k=cut(a,b);if(k===2){const n=vnoise(a*.16,b*.22)+(hash(a,b)-.5)*.3;px(a,b,L[n<.38?0:n<.72?1:2]);}else if(k===1)px(a,b,K[(b<4?1:0)^(hash(a>>1,b>>1)<.2?1:0)]);else if(b>H/2)for(let d=1;d<=6;d++)if(cut(a,b-d)){px(a,b,d>4?'#332f35':F[d>2?1:0]);break;}}
    for(const a of [29,58]){for(let b=3;b<H-10;b++)if(hash(a,b)<.86)px(a,b,'#615b5a');px(a,H-5,'#3b373b');px(a,H-4,'#3b373b');}   // (its two joints, a stain, a chipped corner)
    g.fillStyle='rgba(52,44,48,.35)';for(const [a,b,w] of [[52,18,14],[50,20,18],[54,22,11],[20,9,6],[18,10,9]])g.fillRect(a,b,w,2);IMG['mem:v3_island']=c;SPR.v3_island={src:'mem:v3_island',fw:W,fh:H,ax:W/2,ay:22,foot:[0,0,0,0]};}
  t3Patch(x-1.7,z-1.2,x+3.4,z+2.6,T3W.gravel,.5);t3Patch(x-1.3,z-.62,x+1.4,z+.5,T3W.walk);val3Obj('v3_island',x,z,{kind:'flat'});}
function val3Street2(){const O={porch:false,lit:false,night:null,noSteps:1},put3=(n,x,z,a,b,c,d,o)=>{const e=val3Obj('v3_'+n,x,z,Object.assign({noCol:1},o));addRect(x+a/PPM,z+b/PPM,x+c/PPM,z+d/PPM);return e;};
  VAL3.garage=building('v3_garage',V3GA.x,V3GA.z,O);VAL3.truck=put3('towtruck_alone',82.94,29.4,-88,-18,84,0);put3('drums',88.88,29.94,-22,-10,21,0);put3('tyres',94.62,29.3,-26,-12,26,0);val3Island();VAL3.pump=put3('pump',V3PU[0],V3PU[1],-16,-8,18,0);val3Obj('v3_slabs',90,29.48,{kind:'flat'});
  VAL3.feed=building('v3_feed',V3FE.x,V3FE.z,O);VAL3.cart=put3('feedcart',188.38,21.04,-26,-10,24,0);VAL3.dogbed=put3('dogbed',186.22,21.01,-50,-16,40,0);put3('bales',189.91,16.41,-31,-20,34,0);put3('bale',192.59,17.41,-16,-14,18,0);put3('trough',191.41,19.29,-28,-14,29,0);
  for(const [n,a,b] of [['green_a',95.6,27.1],['gold_a',79.4,29.7],['green_b',179.05,19.95],['gold_c',177.85,19.4]]){val3Obj('v3_bush_'+n,a,b,{kind:'bush'});addRect(a-.5,b-.28,a+.5,b);}
  T3N.leaf.push([84,32.9,3.4,.2,22,61],[95.6,32.8,2.6,.2,16,62],[180.6,21,1.6,.4,10,63],[190.8,15.6,2.4,.8,12,64]);}
// ---------------------------------------------------------------- the parsonage on the way up to the church, and Brannock's forge by the square
const V3PA={x:142,z:-30.2},V3FO={x:122,z:43};
function val3Street3(){const wall=(x,z,L)=>{for(const [a,b,c,d] of L)addRect(x+a/PPM,z+b/PPM,x+c/PPM,z+d/PPM);},put3=(n,x,z,...b)=>{wall(x,z,[b]);return val3Obj('v3_'+n,x,z,{noCol:1});},
    home=(spr,q,dz,w)=>{const e=val3Obj(spr,q.x,q.z+dz/PPM,{kind:'bld',noCol:1,noSteps:1});HOUSES.push({e,x:q.x,z:q.z,lit:false,w});reserve(q.x-6,q.z-5,q.x+6,q.z+1.6);return e;};
  VAL3.pars=home('v3_parsonage',V3PA,-22,6.2);wall(V3PA.x,V3PA.z,[[-98,-60,135,-14]]);VAL3.parsF=val3Obj('v3_parsonage_front',V3PA.x,V3PA.z-14/PPM,{noCol:1,shw:0});put3('clothesline',129.9,-26.7,-66,-4,64,0);put3('herbs',139.25,-29.75,-39,-12,37,0);VAL3.barrow=put3('barrow_empty',148.3,-31.5,-34,-12,18,0);
  VAL3.forge=home('v3_forge',V3FO,-60,7);wall(V3FO.x,V3FO.z,[[-112,-60,130,0],[-73,0,-50,8],[50,0,73,8]]);
  put3('cartwheel',117.25,43.31,-24,-8,28,0);put3('tub',124.06,43.41,-16,-10,16,0);put3('coal',126.7,43.1,-35,-14,34,0);put3('anvil',125.81,44.19,-13,-10,13,0);put3('grindstone',119.12,44,-24,-10,24,0);}
// the forge's day: the doors back and the fire up while he's at it, banked when he's out; shut from half past five, the fire still showing between the doors till eleven. val3Forge('low'|'up'|'blown'|'shut') holds it
// so (the few nights he works late, or a scene), val3Forge() lets go. val3Barrow(1): the six pumpkins are in the barrow by the parsonage's steps
const val3Forge=k=>{val3St().forge=k||0;},val3Barrow=full=>{val3St().barrow=full?1:-1;};
const val3FoNow=()=>{const k=S.v3&&S.v3.val&&S.v3.val.forge;if(k)return k;if(S.hour>=7&&S.hour<17.5){const g=npcById('gideon');return g&&g.loc==='in'&&g.inWant!=='forge'?'low':'up';}return S.hour>=17.5&&S.hour<23?'glow':'shut';};
function val3St3Set(){if(!VAL3.forge)return;val3FestSet();const n=val3Dark(),V=(S.v3&&S.v3.val)||{},c=S.v3&&S.v3.chap,l=n?'_lit':'',k='v3_forge_'+val3FoNow();VAL3.pars.spr='v3_parsonage'+l;VAL3.parsF.spr='v3_parsonage'+l+'_front';VAL3.forge.spr=SPR[k]?k:'v3_forge';
  VAL3.barrow.spr='v3_barrow'+((V.barrow?V.barrow>0:c&&c.done&&c.done.ch2_pumpkins)?'':'_empty');}
function val3St2Set(){if(!VAL3.garage)return;val3Clock();val3St3Set();const V=(S.v3&&S.v3.val)||{},n=val3Dark(),h=npcById('hollis'),work=h&&h.loc==='in'&&h.inWant==='truck';
  VAL3.garage.spr='v3_garage'+(n?'_lit':'');VAL3.pump.spr='v3_pump'+(n?'_lit':'');VAL3.feed.spr='v3_feed'+(n?'_lit':'');VAL3.truck.spr='v3_towtruck'+(work?'':'_alone');VAL3.cart.spr='v3_feedcart'+(V.cart?'_empty':'');VAL3.dogbed.spr='v3_dogbed'+(V.dogbed?'_empty':'');}
const val3Cart=taken=>{val3St().cart=taken?1:0;},val3DogBed=empty=>{val3St().dogbed=empty?1:0;};   // the two sacks taken home; the bowl by the feed shop's door empty
function val3PostOff(){const {x,z}=V3PO;VAL3.post=building('v3_post',x,z,{porch:false,lit:false,night:null,noSteps:1});val3Obj('v3_slabs',128,20.48,{kind:'flat'});
  for(const [n,a,b,r] of [['mailbox',131.45,21.19,.36],['deadbox',130.06,21.01,.6],['trolley',123.94,20.98,.8]]){const e=val3Obj('v3_'+n,a,b,{noCol:1});addRect(a-r,b-.36,a+r,b);if(n==='deadbox')VAL3.deadbox=e;}
  val3Say(130.06,21.5,.8,'Read','UNSENT. The box is full. June has written the dates on them herself.');}
// ---------------------------------------------------------------- the square: the dry fountain, six long tables under strings of lanterns, the seating board, the stalls.
// The tables are bare planks until the 6th, laid from then by day, their candles lit from five, and bare again once the Supper is over; at the market, on the 7th, the end table is cleared for your own nine things. One place in the whole town is not laid: the
// table at 150,45.61, the second seat on its near side; the board has the same seat ringed. val3Tables('laid'|'lit'|'bare') holds them so for a scene, val3Tables() lets go
const V3SQ={T:[[145.5,42.39,'a','a'],[150,42.39,'b','b'],[154.5,42.39,'c','c'],[145.5,45.61,'c2','c'],[150,45.61,'ringed','a'],[154.5,45.61,'b2','b']],L:[[145.5,40.89,''],[154.5,40.89,'_b'],[145.5,48.79,'_b'],[150,48.79,''],[154.5,48.79,'_b']],hold:null,t:[],l:[]};
const val3Tables=k=>{V3SQ.hold=k||null;},val3SqLit=()=>S.hour>=17&&S.hour<23.5;
const val3TabNow=()=>{if(V3SQ.hold)return V3SQ.hold;const c=S.v3&&S.v3.chap,over=c&&c.done&&c.done.ch2_supper;const f=fToday();return over||S.day<6||f&&f.k!=='market'?'bare':val3SqLit()?'lit':'laid';};
function val3SqSet(){const k=val3TabNow(),l=V3SQ.hold==='lit'||val3SqLit()?'_lit':'';const yours=!V3SQ.hold&&S.day===7&&S.hour>=6&&S.hour<15.2;V3SQ.t.forEach((e,i)=>{const b=k==='bare'||yours&&i===5;e.spr='v3_table_'+(b?'bare':k)+'_'+V3SQ.T[i][b?3:2];});V3SQ.l.forEach((e,i)=>{e.spr='v3_lanterns'+V3SQ.L[i][2]+l;});}
function val3Square(){val3Obj('v3_fountain_ring',150,38.2,{kind:'flat'});val3Obj('v3_fountain',150,38.2,{noCol:1});addRect(148.4,36.9,151.6,38.1);addCircle(148.5,37.5,.35);addCircle(151.5,37.5,.35);
  for(const [x,z] of V3SQ.T){V3SQ.t.push(val3Obj('v3_table_bare_a',x,z,{noCol:1,shb:[50,18]}));addRect(x-1.64,z-.6,x+1.64,z);for(const d of [-1.31,.44]){val3Obj('v3_form',x,z+d,{noCol:1,shb:[46,4]});addRect(x-1.5,z+d-.25,x+1.5,z+d-.18);}}
  V3SQ.L.forEach(([x,z,b],i)=>{V3SQ.l.push(val3Obj('v3_lanterns'+b,x,z,{noCol:1,shw:0,v3string:i+1}));for(const d of [-2.25,2.25])if(!circles.some(c=>Math.hypot(c.x-x-d,c.z-z+.06)<.05))addCircle(x+d,z-.06,.09);});
  val3Obj('v3_chalkboard',144.91,38.01,{noCol:1});addSeg(143.9,37.9,145.92,37.9,.12);val3Say(144.91,38.6,1.3,'Read','The Harvest Supper. Six tables, every name in town chalked against a seat. One place has a ring round it, and no name.');
  for(const [n,x,z] of [['stall_apples',140.91,40.39],['stall_squash',158.91,40.01],['stall_squash',140.59,46.39],['stall_apples',160,46.61]]){val3Obj('v3_'+n,x,z,{noCol:1});addRect(x-1.5,z-.7,x+1.5,z);}
  for(const [n,x,z,r] of [['barrel_apples',157.91,40.7,.34],['crate_potatoes',142.09,41.01,.42],['memorial',162.4,37.6,.72]]){val3Obj('v3_'+n,x,z,{noCol:1});addRect(x-r,z-.36,x+r,z);}
  val3Box('parkbench',153.83,37.39);for(const [x,z] of [[139,36.61],[161,36.61],[139,49.01],[162.2,49.01]])val3Lamp3(x,z,1);val3Tree('v3_oak_2',141,36.51);val3Tree('v3_oak_6',157.59,36.2);
  VAL3.stalls=OBJ.filter(o=>/^v3_stall_/.test(o.spr));
  // the Harvest Market, on the 7th: Caitlyn's stall pays half again, and the barrel by the squash is the one you bob in
  const mk=(x,z,label,act)=>interact.push({x,z,r:1.25,v3:1,on:()=>{const f=fOn();return !!(f&&f.k==='market')&&!S.room;},label,ok:()=>true,act});
  mk(140.91,41.1,()=>'Market stall',()=>openShop('fest_market'));
  mk(157.91,41.3,()=>f2D().bob>=2?'The apple barrel':'Bob for apples',()=>{const D=f2D();if((D.bob||0)>=2){toast('Two goes each, Caitlyn says. Your hair’s still dripping.',2.2);return;}D.bob=(D.bob||0)+1;f2Play('bob');});
  // where the town has walked for a century, and the leaves that blow in
  T3N.worn.push([[[150,30.8],[150,34.3],[147.5,36.8],[147.2,39],[150,40.2],[152.8,39],[152.7,36.8],[150,34.3]],.75],[[[140,40.8],[160,40.8]],.62],[[[140,43.95],[160,43.95]],.44],[[[147.75,40.2],[147.75,48.3]],.41],[[[152.25,40.2],[152.25,48.3]],.41]);
  T3N.leaf.push([142.2,37.1,2.8,.8,34,51],[157.5,37,2.8,.8,26,52],[148.1,38.6,.95,.4,14,53],[152.1,38.7,.95,.3,8,54],[140.6,40,1.25,.25,10,55],[159.1,40.2,1.9,.8,14,56],[145.5,43.3,2.2,.45,7,57],[155,46.5,2.5,.45,9,58],[144.4,47.1,2.5,.6,9,59],[150,44.6,2.8,.25,5,60]);}
// the other days on the square. The Hollow Fair, the 28th: its booths stand where the stalls do on every other day, the bell by the road to the school, and the card reader's tent is up, and empty. The Weigh-in, the 14th: the scale by the fountain.
// The Lantern Dance, the 21st: the boards are laid on the lake's north shore, under the strings there. Whatever each day has is up from morning to night; what you can play keeps the day's own hours
const V3FA={toss:[160,46.61],bell:[160.35,43.4],crows:[140.91,40.39],cards:[140.59,46.39],prizes:[158.91,40.01],scale:[154.5,39.35],floor:[206.4,107]};
const val3Young=id=>kp3Kid(id)||/^(pip|tobias|finn|bram|ruth|vera)$/.test(id);
function val3FestOld(){if(typeof F2P==='undefined'||typeof F_SQ==='undefined')return;const at=(x,z)=>interact.filter(it=>it.story&&it.npc===undefined&&Math.abs(it.x-x)<.03&&Math.abs(it.z-z)<.03);
  VAL3.fe={toss:at(F2P.toss.x,F2P.toss.z+.6),bell:at(F2P.bell.x,F2P.bell.z+.7),crows:at(F2P.crows.x,F2P.crows.z+.7),prizes:at(F2P.prizes.x,F2P.prizes.z+.6),dance:at(F_SQ.x,F_SQ.z+.8)};}
function val3Fest(){const E=VAL3.fe;if(!E)return;const stand=(o,x,z)=>{if(!o)return;o.x=x;o.z=z;o.noCol=1;if(!OBJ.includes(o))OBJ.push(o);},touch=(k,x,z)=>{for(const it of E[k]){it.x=x;it.z=z;it.v3=1;if(!interact.includes(it))interact.push(it);}},A=V3FA;
  for(const k of ['toss','bell','crows','cards','prizes','scale']){F2P[k].x=A[k][0];F2P[k].z=A[k][1];}for(const p of [...F2P.tables,F2P.apples,F2P.carve,F2P.stall]){p.x=9000;p.z=9000;}
  stand(FDEC.toss,...A.toss);for(const k of ['bell','crows','cards','prizes'])stand(F2DEC[k],...A[k]);stand(FDEC.scale,...A.scale);stand(FDEC.floor,...A.floor);
  touch('toss',A.toss[0],A.toss[1]+.7);touch('bell',A.bell[0],A.bell[1]+.7);touch('crows',A.crows[0],A.crows[1]+.7);touch('prizes',A.prizes[0],A.prizes[1]+.75);touch('dance',A.floor[0],A.floor[1]-.9);
  // who will dance: the grown-ups by the boards who know you well enough. Never a child, whoever likes you
  for(const it of E.dance)it.act=()=>{const L=npcs.filter(n=>PEOPLE[n.def.id]&&n.vis!==false&&!val3Young(n.def.id)&&Math.hypot(n.x-F_SQ.x,n.z-F_SQ.z)<14&&(romDating(n.def.id)||hearts(n.def.id)>=4)).sort((a,b)=>(romDating(b.def.id)?100:0)+hearts(b.def.id)-(romDating(a.def.id)?100:0)-hearts(a.def.id)).slice(0,6);
    if(!L.length){toast('Nobody here knows you well enough to dance with you yet. Make friends (4 hearts), then ask.',3);return;}
    openNote('<h3>Lantern Dance</h3><p>Who will you ask?</p><p style="text-align:center">'+L.map(n=>`<button class="btn fDance" data-id="${n.def.id}" style="margin:3px">${sgName(n.def.id)}${romDating(n.def.id)?' ♥':''}</button>`).join('')+'</p>','Not yet');
    document.querySelectorAll('#noteText .fDance').forEach(b=>b.addEventListener('click',()=>{$('note').hidden=true;noteCb=null;fRhythm(b.dataset.id);},{once:true}));};
  interact.push({x:A.cards[0],z:A.cards[1]+.7,r:1.25,v3:1,on:()=>{const f=fOn();return !!(f&&f.k==='fair')&&!S.room;},label:()=>'Look',ok:()=>true,act(){toast('A tent for a card reader, with nobody in it. There’s a card pinned to the flap: BACK WHEN THERE’S A BRIDGE.',3.6);}});
  // a heap of the ones already weighed, the ribbons, straw
  const W=(W52F.objs&&W52F.objs.weigh)||[],near=[['w52_pumpheap',2,-.35],['w52_ribbons',-1.35,-.5],['w52_hay',3.1,-.9]];for(const [n,dx,dz] of near){const o=W.find(q=>q.spr===n&&!OBJ.includes(q));if(o)stand(o,A.scale[0]+dx,A.scale[1]+dz);}
  // who stands where: by each booth, never in it; round the scale, on clear ground; on the shore for the dance
  Object.assign(PL,{f2_toss:[158.4,48.1,.7],f2_bell:[158.2,43.6,.6],f2_crows:[138.7,41.9,.5],f2_cards:[142.9,47.6,.5],f2_scale:[A.scale[0],A.scale[1]+1.1,.8],f2_judgeW:[A.scale[0]+1.2,A.scale[1]+.5,.15],f2_judgeM:[156.7,46.9,.15],f2_tables:[154.5,47.3,1.4],f2_apples:[157.2,42,.6],f2_carve:[150,48,2],lake_dance:[206,106,4]});
  const free=(x,z)=>{const p={x,z};collide(p,.32);return Math.hypot(p.x-x,p.z-z)<.02;},ring=[];for(const [r,n] of [[1.25,7],[2.05,11],[2.9,15]])for(let i=0;i<n;i++){const a=Math.PI*(i+.5)/n,x=Math.cos(a)*r*1.15,z=Math.sin(a)*r*.62-.05;if(free(A.scale[0]+x,A.scale[1]+z)&&!ring.some(q=>Math.hypot(q[0]-x,(q[1]-z)*1.3)<.72))ring.push([x,z]);}
  if(typeof w52WeighSlots==='function')w52WeighSlots=()=>ring.map(([x,z])=>[A.scale[0]+x,A.scale[1]+z]);
  // (what each day has to say is the chapters' business, and so is what people say at the booths)
  for(const k of Object.keys(F2_SAY))delete F2_SAY[k];{const _t=f2Tick;f2Tick=function(){if(f2Live())Object.assign(f2D(),{open:1,callM:1,callW:1,callC:1});return _t.apply(this,arguments);};}
  Object.assign(FESTS[28],{from:9,say:'It’s the Hollow Fair on the square today, nine to five.'});Object.assign(FESTS[21],{from:16.5,say:'Tonight it’s the Lantern Dance, on the lake’s north shore. Half past four.'});
  VAL3.feC={bell:{x:A.bell[0],z:A.bell[1]-.1,r:.42},scale:{x:A.scale[0],z:A.scale[1]-.12,r:.55}};}
function val3FestSet(){if(!VAL3.feC)return;const f=fToday(),k=f?f.k:'';if(VAL3.feK===k)return;VAL3.feK=k;for(const e of VAL3.stalls)e.hide=k==='fair';for(const [n,d] of [['bell','fair'],['scale','weigh']]){const c=VAL3.feC[n],i=circles.indexOf(c);if(k===d&&i<0)circles.push(c);else if(k!==d&&i>=0)circles.splice(i,1);}CGRID.dirty=true;
  const q=k==='dance'?[206,108]:[150,46];F_SQ.x=q[0];F_SQ.z=q[1];PL.fest=k==='dance'?PL.lake_dance.slice():[150,44,4.6];}
// ---------------------------------------------------------------- Marrow Hollow: Main Street, the square, the lanes, the pond
function val3Town(){
  val3Store();val3Agnes();val3PostOff();val3Put('trashcan',141.95,20.4,.22);for(const x of [134.75,144.2,160.4,176.6,190])val3Lamp3(x,22.5,1);for(const x of [128.6,140,157.4,169.6,182])val3Lamp3(x,27.2,1);
  val3Put('trashcan',176,21.4,.22);for(const x of [150.6,157.4,164,173.4])val3Box('planter',x,21.4);val3Put('st_main',144.4,29.8,.12);val3Put('signpost',77.9,28.5,.2,{label:'MARROW HOLLOW'});
  // Agnes's step; the hall's lawn; the tavern's tables
  val3Rail(164.6,20.2,174.6,20.2,'b');val3Tree('maple_gold',167.4,14.6);val3Tree('oak_green',172.8,16.2);val3Box('cart',179.6,16.8);
  val3Rail(188,19.5,194,19.5);val3Rail(194,14.4,194,19.5);val3Rail(188,14.4,194,14.4);val3Obj('cow_1',191.6,18.4,{kind:'cow'});addRect(190.8,18,192.4,18.4);
  // Pruitt's: a pump, tyres, a car up on its blocks
  val3Street2();val3Street3();
  val3Square();
  for(const [x,z] of [[131.8,34],[131.8,45.4],[167.4,38],[168,52],[164.6,56],[156.4,61.2],[133.4,51.6],[119.7,57.6],[180.2,55]])val3Lamp3(x,z,1);val3Box('parkbench',136.8,41);
  {const w=val3Put('watertower',171.4,42.4,0,{night:'watertower_n',kind:'prop',glow:1});addRect(w.x-1.5,w.z-1.1,w.x+1.5,w.z);}
  // the trades: the forge, Nell's yard, the school
  val3Box('lumber',158.6,64.6);val3Box('lumber',159.6,66.2);val3Box('firewood',168.6,64.8);val3Box('cart',169.8,68);
  fenceLine(171.6,56.8,176.6,56.8,0,'picket');fenceLine(179.4,56.8,184.6,56.8,0,'picket');fenceLine(171.6,53,171.6,56.8,0,'picket');fenceLine(184.6,53,184.6,56.8,0,'picket');val3Box('rg_swing',186.4,55.4);val3Box('parkbench',173.2,54.6);
  // the pond: Otto's dock, his shop, boats and nets
  val3Put('dock',126,60.6,0,{kind:'flat'});val3Obj('wk_boat',129.4,59.4);addRect(128.3,58.8,130.5,59.4);val3Box('wk_nets',108.4,57.6);val3Box('barrel',111,56.6);val3Box('wk_trap',118.4,58.6);
  // the houses' own yards: hedges, a clothesline, beds, a mean fence
  hedgeLine(94.6,-1,4);hedgeLine(103.6,-1,4);hedgeLine(130.6,-1.6,3.4);hedgeLine(134.6,-1.6,3.4);val3Obj('tarp',98.2,4.58,{noCol:true});for(let k=0;k<9;k++)obj('weeds_'+(k&1),95.4+(k*29%7),6+(k*41%5)*.5,{kind:'deco2'});
  // street trees, never in a row
  for(const [n,x,z] of [['maple_orange',99.6,13.6],['maple_gold',151.2,8.4],['oak_russet',161.8,16.4],['maple_red',177.4,12.8],['maple_orange',133,17],['maple_gold',163.4,33.8],['oak_russet',136.4,49.8],['maple_orange',165.4,48.4],['maple_green',112.4,39.4],['willow',133.6,58.2],['willow',112.6,66],['birch_green',139.4,64.6],['oak_green',106,36.4],['maple_orange',93.6,40.4],['oak_russet',190,48.8],['maple_red',182.4,34.6],['apple_tree',195.6,40.2],['maple_gold',148.6,57],['maple_orange',157.6,74.6],['oak_green',172,71],['maple_red',119.6,-1.6],['maple_orange',142.4,-4.4],['maple_gold',157,-6],['oak_russet',132.8,-8.4],['maple_orange',164.6,-2],['maple_green',178.6,-2.4],['pine_1',110.4,2.4],['maple_orange',86.8,20.6]])val3Tree(n,x,z);
}
// ================================================================ beyond the town
// a barrier that belongs there: boulders, juniper and spruce too close to push through, along a line
function val3Thick(P,L){let n=0;for(let i=0;i+1<P.length;i++){const a=P[i],b=P[i+1],l=Math.hypot(b[0]-a[0],b[1]-a[1]);for(let s=0;s<l;s+=1.05){const t=s/l,sd=n&1?.55:-.55,x=lerp(a[0],b[0],t)-(b[1]-a[1])/l*sd+(hash(n,5)-.5)*.24,z=lerp(a[1],b[1],t)+(b[0]-a[0])/l*sd+(hash(5,n)-.5)*.24,k=L[(hash(n*3,71)*L.length)|0];n++;circles.push({x,z:z-.12,r:.72});if(!val3Fits(x,z,.6)||Math.abs(x+253.4)<2.2&&z>7.4&&z<10.6)continue;
    if(/^(spruce|pine)/.test(k))val3Tree(k,x,z);else if(/^rock|^rg_/.test(k))val3Put(k,x,z,0,{noCol:1});else obj(k,x,z,{kind:'bush',noCol:1});}}}
const val3L0=(x,z)=>{[x,z]=val3Firm('lamp',x,z);lamp(x,z);};
const val3Lamp=(x,z)=>{[x,z]=val3Firm('wk_lamp',x,z);lamp(x,z);const l=lamps[lamps.length-1];l.dead=false;if(SPR.wk_lamp){l.e.spr='wk_lamp';l.e.night='wk_lamp_n';l.x+=.34;l.z+=.3;}return l;};
const val3PathTo=(P,k,hw)=>t3Lay(P,k||T3W.path,hw||.8);
// the spots where a way goes over the edge of a level: a gate or a fall of rock stands there
function val3Cross(P){const o=[];let lv=null;for(let i=0;i+1<P.length;i++){const a=P[i],b=P[i+1],l=Math.hypot(b[0]-a[0],b[1]-a[1]);for(let s=0;s<l;s+=.4){const x=lerp(a[0],b[0],s/l),z=lerp(a[1],b[1],s/l),v=t3Lev(x,z);if(lv!==null&&v!==lv)o.push([x,z]);lv=v;}}return o;}
// what stands in the way of a part of the valley until its chapter: val3Open('stair') and it is gone (kept in the save)
//   bridge (0 out, 1 beams, 2 spiked, 3 whole: val3Bridge) · stair (the rockfall below Old Marrow) · greyfield (the chained gate) · rim (the Company gate) · road (Route 9 lets you go)
VAL3.gates={};
const val3St=()=>{const v=S.v3||(S.v3={});const q=v.val||(v.val={});if(!q.open)q.open={};return q;};
function val3Gate(id,x0,z0,x1,z1,objs,label,say){const r={x0,z0,x1,z1},it={x:(x0+x1)/2,z:z1+.3,r:1.6,label:()=>label,ok:()=>true,act:()=>toast(say,3.2)};rects.push(r);interact.push(it);VAL3.gates[id]={r,it,objs,on:true};}
function val3Open(id,shut){val3St().open[id]=shut?0:1;val3Gates();}
function val3Gates(){const V=(S.v3&&S.v3.val)||{},O=V.open||{};val3Ch3Set();for(const [id,g] of Object.entries(VAL3.gates)){const want=!O[id];if(want===g.on)continue;g.on=want;if(want){rects.push(g.r);interact.push(g.it);}else{let i=rects.indexOf(g.r);if(i>=0)rects.splice(i,1);i=interact.indexOf(g.it);if(i>=0)interact.splice(i,1);}for(const o of g.objs)o.hide=!want;VAL3.stale=1;}
  const n=V.bridge|0;if(n!==VAL3.brNow){VAL3.brNow=n;for(let z=28;z<=42;z++)for(let x=204;x<=222;x++){const k=t3I(x,z);if(T3.wat[k])T3.dry[k]=n>=3&&T3.way[k]?1:0;}t3Plank(V3BR.a,V3BR.b,T3HW.bridge,n>=3);t3Redo();VAL3.stale=1;if(VAL3.built)val3Iris();}
  val3LakeSet();
  if(VAL3.stale&&VAL3.built){VAL3.stale=0;VAL3.memo=null;CGRID.dirty=true;val3Occ();}}
// Iris lodges over the post office until the bridge is mended, then in her own house in Wickham
const V3IRIS=[[128,20.95],[233,50.95]];
function val3Iris(){const h=HOMES.vale,R=ROOMS.home_vale;if(!h)return;if(!VAL3.iris)VAL3.iris=interact.filter(it=>{const d=Object.getOwnPropertyDescriptor(it,'x');return it.npc===undefined&&d&&'value' in d&&Math.abs(it.x-h.door[0])<.5&&Math.abs(it.z-h.door[1])<1;}).map(it=>[it,it.z-h.door[1]]);
  const home=((S.v3&&S.v3.val||{}).bridge|0)>=3,d=V3IRIS[home?1:0];h.door=d.slice();if(R&&R.out)R.out={x:d[0],z:d[1]+.35};for(const [it,dz] of VAL3.iris){it.x=d[0]+(home?0:1.3);it.z=d[1]+dz;}}
function val3Bridge(n){val3St().bridge=Math.max(0,Math.min(3,n|0));val3Gates();}
// the Wickham bridge while it is out: the ends hang over the water; then two beams; then every other plank
const V3BR={a:[207.8,33.4],b:[219.2,35.2],s0:3.5,s1:8.1,x0:209.6,x1:217.4};   // its two ends on the banks; s0 to s1 is the gap
T3.gone=(x,z)=>{const A=V3BR.a,B=V3BR.b,l=Math.hypot(B[0]-A[0],B[1]-A[1]),s=((x-A[0])*(B[0]-A[0])+(z-A[1])*(B[1]-A[1]))/l;return (VAL3.brNow|0)<3&&s>V3BR.s0&&s<V3BR.s1;};
(T3.paint=T3.paint||[]).push((g,x0,z0,N)=>{const n=VAL3.brNow|0;if(x0>224||x0+N<202||z0>42||z0+N<28)return;const A=V3BR.a,B=V3BR.b,ux=(B[0]-A[0]),uz=(B[1]-A[1]),l=Math.hypot(ux,uz),dx=ux/l,dz=uz/l,at=(s,o)=>[(A[0]+dx*s-dz*o-x0)*32,(A[1]+dz*s+dx*o-z0)*32];
  const line=(s0,s1,o,w,c)=>{g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(...at(s0,o));g.lineTo(...at(s1,o));g.stroke();},pil=(s,o)=>{const [x,y]=at(s,o);g.fillStyle='#1a120e';g.fillRect((x|0)-5,(y|0)-7,10,16);g.fillStyle='#5a4230';g.fillRect((x|0)-4,(y|0)-6,8,13);g.fillStyle='#84644a';g.fillRect((x|0)-4,(y|0)-6,3,13);};
  for(const s of [2.2,4.1,5.9,7.7,9.4])for(const o of [-2,2])if(n>0||s<3||s>9||s<5&&o>0)pil(s,o);   // (one post of the broken part still stands)
  if(n===1||n===2){for(const o of [-1.5,1.5]){line(2.9,8.7,o,9,'#1a120e');line(2.9,8.7,o,6,'#7a5a3c');line(2.9,8.7,o-.06,2,'#a07c54');}}
  if(n===2)for(let s=3.7;s<8;s+=.62){const [x,y]=at(s,-1.85),[x2,y2]=at(s,1.85);g.strokeStyle='#1a120e';g.lineWidth=8;g.beginPath();g.moveTo(x,y);g.lineTo(x2,y2);g.stroke();g.strokeStyle=hash(s*10|0,3)<.5?'#8a683f':'#7b5a3a';g.lineWidth=5;g.beginPath();g.moveTo(x,y);g.lineTo(x2,y2);g.stroke();}
  if(n>=3)for(const o of [-1.95,1.95]){line(.3,11.2,o,5,'#1a120e');line(.3,11.2,o,3,'#9a7850');for(let s=.35;s<11.4;s+=1.8){const [x,y]=at(s,o);g.fillStyle='#1a120e';g.fillRect((x|0)-3,(y|0)-9,7,12);g.fillStyle='#7a5a3c';g.fillRect((x|0)-2,(y|0)-8,5,10);g.fillStyle='#b08c60';g.fillRect((x|0)-2,(y|0)-8,5,2);}}});
// ---- Route 9 West: dusty grass, the Pine Rest, dead cars, the county line, and the road that brings you home
function val3West(){t3Patch(-189.4,30,-171.4,35.6,T3W.gravel,.6);building('rg_motel',-182,30.6,{porch:false,lit:true});obj('rg_motelsign',-168.8,32.5,{kind:'prop',night:'rg_motelsign_n',glow:1,noCol:1});addCircle(-168.8,32.4,.9);
  val3Put('phone_booth',-174.8,30.9);addRect(-175.35,30.4,-174.25,30.9);val3Box('trashcan',-173.5,30.9);val3Box('rg_car_b',-186.4,32.6);val3Box('crate',-188.6,31);val3Box('drum',-171.4,29.6);val3Box('tyres',-170.6,30);val3L0(-171.4,32.6);val3L0(-190.4,33.6);
  // the dead cars: nosed into the grass where they gave out
  const cp={};for(const [s,x,z] of [['rg_car_a',-207.4,36],['rg_car_c',-205.6,47.3],['rg_car_c',-158.4,31.2],['rg_car_b',-146.2,40.8],['rg_car_a',-124.6,32.7],['rg_car_c',-220.8,24.6],['rg_car_a',-225,46]]){const p=val3Firm(s,x,z);cp[x]=p;obj(s,p[0],p[1],{kind:'prop',noCol:1,flip:hash(x|0,3)<.5});addRect(p[0]-1.85,p[1]-.75,p[0]+1.85,p[1]);}
  val3Say(cp[-207.4][0],cp[-207.4][1]+.6,1.7,'Look','The radio is on, turned low. There’s no key in it.');val3Say(cp[-205.6][0],cp[-205.6][1]+.6,1.7,'Look','Dry grass has come up through the floor. The indicator is still set to turn round.');val3Say(cp[-158.4][0],cp[-158.4][1]+.6,1.7,'Look','A road map on the seat. Route 9 is inked over, end to end, again and again.');
  // the county line, up on the rim road: the sign, and thick woods either side of the way
  obj('rg_countysign',-253.4,10.2,{kind:'prop',noCol:1});addRect(-254.8,9.8,-252,10.2);
  const T=['spruce_0','rock_1','juniper','spruce_1','bush_green','rock_0','spruce_0','elder'];val3Thick([[-245.6,3.4],[-251,7],[-260,12.6],[-272,15.4]],T);val3Thick([[-272,25.6],[-258,24],[-250,20],[-243.4,16.6],[-243.4,24],[-245,32],[-243.6,42],[-239.6,48.6],[-232,50],[-222,51.4]],T);
  obj('v3_roadcrack',-255.4,17,{kind:'flat'});obj('v3_roadcrack',2.6,7.9,{kind:'flat'});}   // the same crack in the road
// ---- Wickham: a lamp on every post, the chapel, the river
function val3Wickham(){val3PathTo([[236.5,36.4],[236.5,24],[238,11.8]]);val3PathTo([[251,38.4],[254.4,43],[254.8,50],[250.4,52]]);val3PathTo([[238,37],[238.6,43],[238,50],[233.4,52]]);val3PathTo([[258,39],[257.4,31.6]]);val3PathTo([[230,36.4],[230,31.4]]);val3PathTo([[241,36.6],[241,31.4]]);t3Patch(218.6,37,224,43,T3W.yard,.7);
  // thirty-one lamps, lit by day too
  for(const [x,z] of [[200.6,30.6],[200.4,35.2],[225,33.2],[224.6,38.6],[228,34.2],[232,38.8],[236,33.8],[240,39],[244,34.4],[247.6,40.4],[251.6,35.6],[255.4,41.4],[260,36.6],[263.6,43],[234.6,28],[238.4,22],[234.6,17.2],[240.6,13],[233.6,12.4],[243.4,17],[248,45.4],[256.8,47.6],[245,52.6],[236.8,42.6],[231.6,46.6],[236.8,51.6],[229.4,52],[219,40.4],[221.4,43.6],[247,26],[253.4,24.4]]){const l=val3Lamp(x,z);if(SPR.wk_lamp_n)l.e.spr='wk_lamp_n';}
  val3Put('board',243.6,11.2,0);addSeg(242.8,11.2,244.4,11.2,.12);val3Say(243.6,11.7,1.4,'Read','Tides, a lost cat, the ferry’s hours. Under them all, in one hand: IF IT CALLS YOU BY NAME, DON’T ANSWER.');
  val3Put('wk_bell',230.6,11.4);addRect(229.85,10.9,231.35,11.4);val3Box('wk_stall',225.8,41.6);val3Box('barrel',228,41.4);val3Box('crate',223.4,42);val3Obj('wk_boat',215.4,46.8);val3Obj('wk_boat',214.8,28);
  val3Obj('wk_nets',221,48.6);addRect(219.8,48.3,222.2,48.6);val3Box('wk_rack',224.8,49.6);val3Box('wk_trap',222.8,44.8);val3Obj('wk_rope',219.8,44.4,{kind:'flat'});val3Put('clothesline',243.6,47.4);val3Put('clothesline_b',262,33.8);val3Box('parkbench',227,29.6+3.2);val3Box('parkbench',246.6,36.2-3.4);val3Box('planter',246.4,31);val3Box('planter',223.6,30.9);
  hedgeLine(245.8,26,31);fenceLine(243.6,54,256.4,54,0,'picket');fenceLine(227,54,239,54,0,'picket');val3Obj('gardenbed',253.6,52.6,{kind:'flat'});val3Obj('gardenbed_b',229,53,{kind:'flat'});val3Box('barrel',262.4,30.2);val3Box('firewood',248.2,29.4);val3Box('memorial',224.4,16);
  for(const [n,x,z] of [['willow',222.6,24.4],['willow',220.6,52.8],['oak_green',246.4,19.6],['willow',226.4,58.6],['maple_gold',242,57.6],['oak_russet',258.6,46.4],['willow',222,12.4],['maple_orange',228,20.6],['oak_green',262.4,55]])val3Tree(n,x,z);}
// ---- Greyfield, behind its wall; the Fen's boards, its hut and its peat
function val3Fens(){t3Level(258.8,-22,269.6,-14,0);t3Level(246.2,-17.6,269.6,.4,0);fenceLine(248,-16,268,-16,0,'rgiron');fenceLine(248,-16,248,-1.6,0,'rgiron');fenceLine(268,-16,268,-1.6,0,'rgiron');fenceLine(248,-1.6,256,-1.6,0,'rgiron');fenceLine(260,-1.6,268,-1.6,0,'rgiron');
  val3Gate('greyfield',256,-2,260,-1.5,[obj('rg_gate',258,-1.5,{kind:'prop',noCol:1})],'Try the gate','The chain is new. The padlock has a wheel stamped on it.');
  val3Box('rg_marker_0',251.6,-3.4);val3Box('rg_oldwell',264.8,-3.6);val3Box('trashcan',251,-7);val3Box('parkbench',263.2,-6);for(const [n,x,z] of [['deadoak',251.6,-11.8],['deadtree',265.8,-12],['snag',246.8,3.4],['deadoak',262.6,3.8]])val3Tree(n,x,z);val3PathTo([[258,-1.4],[258,-6.6]],T3W.cobble,.7);
  // the cutter's hut on its stilts, his peat drying in stacks, lights on posts along the boards
  for(const [x,z] of [[230.6,-86.6],[229.4,-85.6],[238.6,-86.8],[231.2,-84.4],[243,-85.6],[242.4,-83.8]])if(!t3InWet(x,z))val3Box('rg_peat',x,z);val3Box('wk_rack',239.4,-84.8);val3Obj('wk_boat',227.6,-82.4);addRect(226.5,-82.9,228.7,-82.4);val3Box('barrel',237.6,-87);
  for(const [x,z] of [[236.4,-30],[239.6,-46.6],[246.4,-60],[244,-76]])if(!t3InWet(x,z)){const l=val3Lamp(x,z);l.dead=true;l.e.night=undefined;}val3Put('signpost',241.6,-4.2,.2,{label:'THE FEN'});}
// ---- Black Lake: the north shore, Nan's, the spire, the dam
// Lower Marrow. Until the sluice is wound (chapter 6: val3Open('lake')) there's only the spire. Then the lake is two feet down for good: a rim of wet mud all round it, and in a line along the north shore, from the dam's end, the mill, the
// baker's, two chimneys, the inn and the lych-gate, then the church: a hole in its ridge as big as a door
const V3LM=[['spire_high',207.4,118.2,1],['spire_low',207.4,118.2],['roof_church',204.7,118.05],['roof_gate',211.7,117.7],['roof_inn',216.2,117.5],['stack_b',220.6,117.2],['stack_a',223.4,117.5],['roof_baker',227.2,118.1],['roof_mill',232,118.9],['weathercock',214.2,119.7],['sign_lower',201.3,115.7]];
const val3Low=()=>!!(S.v3&&S.v3.val&&S.v3.val.open&&S.v3.val.open.lake);
function val3LakeSet(){const low=val3Low();if(!VAL3.lake||VAL3.lkNow===low)return;const first=VAL3.lkNow===undefined;VAL3.lkNow=low;for(const o of VAL3.lake)o.hide=low?!!o.v3hi:!o.v3hi;VAL3.sluice.spr='v3_sluice_'+(low?'b':'a');if(first&&!low)return;
  if(!VAL3.rim){VAL3.rim=[];const w=T3.w;for(let k=0;k<T3.wat.length;k++){if(T3.wat[k]!==2)continue;let near=false;for(let b=-2;b<=2&&!near;b++)for(let a=-2;a<=2;a++)if(a*a+b*b<=4&&!T3.wat[k+a+b*w]){near=true;break;}if(near)VAL3.rim.push([k,T3.way[k]]);}}
  for(const [k,y] of VAL3.rim){T3.wat[k]=low?0:2;T3.way[k]=low?T3W.yard:y;}t3Redo();VAL3.stale=1;}
function val3Lake(){val3PathTo([[180,111],[184,112.3],[188,112.7],[192,111.2],[196,108.4],[206,105.6],[216,104]]);t3Patch(200,99.6,213,105.6,T3W.yard,.9);
  for(let z=108;z<=117;z++){const k=t3I(196,z);if(T3.wat[k])T3.dry[k]=1;}val3Put('dock',196,112.6,0,{kind:'flat'});val3Put('dock',196,116,0,{kind:'flat'});val3Obj('wk_boat',199,113.6);val3L0(194.6,109.4);
  val3Box('wk_nets',190.6,109);val3Box('wk_trap',183,111.4);val3Box('wk_trap',182.2,111.8);val3Box('barrel',190.7,110.7);val3Obj('v3_float_rail',201.4,108.7,{noCol:1});addRect(200.1,108.45,202.7,108.7);val3Obj('wk_rope',191,111.6,{kind:'flat'});val3Box('wk_rack',180.4,108.6);
  for(const x of [202,206.4,210.8])val3Obj('f_lanterns',x,102.4,{glow:1,noCol:true});val3Box('parkbench',201,106.2);val3Box('parkbench',212.4,105);val3Box('f2_table',206.4,100.4);val3Box('barrel',206.2,98.6,.3);
  // what the water kept: see val3LakeSet
  VAL3.lake=V3LM.map(([n,x,z,hi])=>{const o=obj('v3_'+n,x,z,{kind:'prop',noCol:1,shw:0,hide:!hi});o.v3hi=hi?1:0;return o;});
  interact.push({x:209,z:106.6,r:1.9,v3:1,on:()=>!S.room,label:()=>'Look',ok:()=>true,act(){toast(val3Low()?'Six dry places in the lake, in a line, and the spire at the end of them. The slates are drying.':'A spire, standing up out of the lake. The ball on top is polished on the side that faces your farm.',3.8);}});
  t3Level(217.4,252.4,241,257.8,1);obj('v3_dam',228,255.4,{kind:'bld',noCol:1,noSteps:1});addRect(219.4,254,236.6,255.4);VAL3.sluice=val3Obj('v3_sluice_a',229.3,256.05,{noCol:1});addCircle(229.3,255.95,.3);
  val3Say(224.3,256.1,1.3,'Read','BLACK LAKE RESERVOIR. Built by the Marrow & Northern Railway and Land Company for the benefit of the valley. The village of Lower Marrow was removed by agreement. Somebody has scratched under it, small, with a nail: no it was not.');
  for(const [x,z] of [[229.6,160.8],[238.6,166.4]])val3Tree('willow',x,z);val3Tree('deadoak',208.4,191);val3Tree('willow',252.4,204);}
// ---- the falls stair and its fall of rock; Thorne's quarry
function val3Heights(){const C=val3Cross(T3.ways.filter(w=>w[0]==='stair')[0][1]);const rf=PLACE_MARKS.falls_stair.rock,q=C.sort((a,b)=>Math.hypot(a[0]-rf[0],a[1]+2-rf[1])-Math.hypot(b[0]-rf[0],b[1]+2-rf[1]))[0]||[118,-174];VAL3.rockAt=q;
  val3Gate('stair',q[0]-3.8,q[1]-.4,q[0]+3.4,q[1]+2,[obj('rg_outcrop',q[0]-1.1,q[1]+2,{kind:'prop',noCol:1}),obj('rg_outcrop',q[0]+1.5,q[1]+1.9,{kind:'prop',noCol:1,flip:true}),obj('rg_outcrop',q[0]+.2,q[1]+2.5,{kind:'prop',noCol:1}),obj('rock_1',q[0]-2.6,q[1]+2.7,{kind:'prop',noCol:1}),obj('rock_0',q[0]+2.7,q[1]+2.8,{kind:'prop',noCol:1})],'Look','The stair is under the rock from here up. It would take two of you, and a week.');
  val3Put('signpost',99.4,-137,.2,{label:'THORNE’S QUARRY · THE FALLS'});
  val3Box('lumber',41.4,-167);val3Box('barrel',39.8,-168.6);val3Put('clothesline',25.6,-166.4);val3Box('firewood',30.2,-169);val3Box('cart',70,-139.4);val3Box('crate',72.4,-139);val3Box('crate',73.6,-138.6);val3Box('drum',38.6,-153.4);
  {let z=-172;while(z<-140&&!t3Rock(50,z))z+=.25;while(z<-140&&t3Rock(50,z))z+=.25;val3Put('mineportal',50,z+.5);addRect(48.8,z-.2,51.2,z+.5);VAL3.mineAt=[50,z+.5];val3Box('mine_lift',54.2,z+.7);val3Say(50,z+1,1.3,'Look','Cold air comes out of it in long, slow breaths.');}
  // the falls' foot
  val3Box('parkbench',94.6,-141.6);val3Box('rg_outcrop',100.6,-150.8);
  // the ranger's cabin in the pines
  }
// what the quarry gives: seams in the floor under the face, and the loose rock round them. quarry.js breaks them, grows them back three days later and saves them by their place in this list, so the list only ever gets longer at its end
const V3ORE={iron:[[64.2,-146.6],[65.6,-145.7],[66.9,-146.5],[65.8,-147.9],[51.9,-147.4],[52.8,-146.4],[51.3,-146.1]],copper:[[66.4,-142.6],[67.8,-143.3],[67.3,-141.7],[70.2,-154.6],[71.3,-155.4],[70.9,-153.5]],coal:[[43.4,-148.1],[44.7,-147.4],[43.9,-149.3],[45.6,-146.4],[44.2,-146.1]],
  stone:[[67.9,-156.9],[62.8,-148.6],[69,-145.2],[48.9,-144.4],[42.6,-150.3],[63.4,-156.9]]};
function val3Quarry(){if(typeof QROCKS==='undefined')return;QROCKS.length=0;const add=(o,kind,c)=>{const q={o,kind,c,hits:0};QROCKS.push(q);interact.push({x:o.x,z:o.z,r:.95,v3:1,on:()=>!o.hide&&!S.room,label:()=>q.kind==='stone'?'Break':'Mine',ok:()=>true,act(){quarryHit(q);}});},mine=[];
  for(const [k,L] of Object.entries(V3ORE))L.forEach(([x,z],i)=>{const o=obj(k==='stone'?'rock_'+(i&1):'ore_'+k,x,z,{kind:'prop',noCol:1,v3ore:1,flip:hash(x*9|0,z*9|0)>.5}),c={x,z:z-.1,r:.3};circles.push(c);mine.push([o,k,c]);});
  // whatever else grew there stands back from the seams
  for(const o of OBJ)if(!o.v3ore&&!o.room&&!o.hide&&/^(rock_\d|tgrass|tgold|weeds_\d|fern|bush_|juniper)/.test(o.spr)&&mine.some(([m])=>Math.hypot(m.x-o.x,m.z-o.z)<.95)){o.hide=true;const k=circles.findIndex(c=>Math.hypot(c.x-o.x,c.z-o.z)<.3&&!mine.some(m=>m[2]===c));if(k>=0)circles.splice(k,1);}
  for(const m of mine)add(...m);
  // and the loose rocks on the floor break like any other, nearest first
  const F=PLACE_MARKS.quarry.floor;OBJ.filter(o=>/^rock_[01]$/.test(o.spr)&&!o.v3ore&&!o.room&&!o.hide&&Math.hypot(o.x-F[0]-6,o.z-F[1])<22&&t3Dist(o.x,o.z)==='quarry'&&!t3Stop(o.x,o.z)).sort((a,b)=>a.x-b.x||a.z-b.z).slice(0,24).forEach(o=>add(o,'stone',circles.find(c=>Math.hypot(c.x-o.x,c.z-o.z)<.25)||null));
  v3Marks('quarry',{iron:[65.2,-144.8],copper:[66.2,-143.6],coal:[46,-148]});CGRID.dirty=true;}
// ---- Old Marrow: nine footings on the ash, a hearthstone, the stone with words on it, the lookout
function val3Marrow(){const C=[18,-243.4];
  [[-13,-7],[-6.4,-10.6],[2.6,-11.4],[11.4,-8.6],[15.6,-1.6],[12.6,6.2],[4,9.6],[-6,8.4],[-13.6,2]].forEach(([dx,dz],i)=>{const x=C[0]+dx*1.35,z=C[1]+dz*1.2;val3Put('rg_chimney',x-1.4,z-1.1);addRect(x-2.1,z-1.6,x-.7,z-1.1);if(val3Ground([x-2.4,z+1.2,x-.4,z+1.5])){val3Obj('stonewall',x-2.4,z+1.5,{noCol:1});addSeg(x-2.4,z+1.4,x-.4,z+1.4,.2);}if(val3Ground([x+.6,z+.1,x+2.6,z+.4])){val3Obj('stonewall_b',x+.6,z+.4,{noCol:1});addSeg(x+.6,z+.3,x+2.6,z+.3,.2);}if(i%3===0)val3Box('wheel',x+1.6,z-1.2);if(i%3===1)val3Obj('rock_1',x+1.2,z+1.2,{kind:'deco2'});if(i%4===2)obj('tgrass',x+.4,z+1.4,{kind:'anim',grass:1,fps:1.4,ph:i});});
  obj('v3_share',C[0]-17.6,C[1]-7.6,{kind:'flat'});val3Say(C[0]-17.6,C[1]-7,1.4,'Look','A hearthstone, swept clean. Every other hearth here is full of ash.');
  val3Put('memorial',C[0],C[1]-.4);addRect(C[0]-.8,C[1]-1,C[0]+.8,C[1]-.4);val3Say(C[0],C[1]+.1,1.5,'Read','Nine names, cut deep. A tenth has been chiselled out.');for(const [dx,dz] of [[-2.4,1],[2.4,1],[-3,-2.6],[3,-2.6]])val3Box('rg_marker_1',C[0]+dx,C[1]+dz);
  // the lookout, at the lip
  val3Put('rg_tower',26,-196.6,0,{kind:'bld',noSteps:1,night:'rg_tower_n'});addRect(24.9,-197.8,27.1,-196.6);val3Box('parkbench',19,-196);val3Say(19,-195.4,1.4,'Look','The whole valley, laid out like a wheel. Your field is the hub.');}
// ---- the rim: the Company gate, Marrow Halt, the Unlit Halt
function val3Rim(){let q=[280,-14];{const W=T3.ways.filter(w=>w[0]==='stair')[1][1],up=(x,z)=>{for(let a=-5;a<=5;a++)for(let b=-2;b<=2;b++)if(t3Lev(x+a,z+b)!==3)return false;return true;};let hit=0;const L=[...W];for(const w of T3.ways)if(w!==W&&w[0]!=='rail'&&w[1][0]&&Math.hypot(w[1][0][0]-W[W.length-1][0],w[1][0][1]-W[W.length-1][1])<1)L.push(...w[1].slice(1));
    for(let i=0;i+1<L.length;i++){const a=L[i],b=L[i+1],l=Math.hypot(b[0]-a[0],b[1]-a[1]);for(let s=0;s<l;s+=.5){const x=lerp(a[0],b[0],s/l),z=lerp(a[1],b[1],s/l);if(!up(x,z))hit=0;else if(!hit){q=[x,z];hit=1;}}}}VAL3.rimAt=q;
  val3Gate('rim',q[0]-2.6,q[1]+1.2,q[0]+2.6,q[1]+1.8,[],'Try the gate','MARROW COUNTY RAILWAY COMPANY. Locked. There’s a wheel on the padlock.');{const g=VAL3.gates.rim;for(let i=0;i<3;i++)g.objs.push(obj('rgiron_h',q[0]-2.4+i*1.6,q[1]+1.8,{kind:'prop',noCol:1,clipw:1.7}));}val3Put('v3_fingerpost',q[0]-4.75,q[1]+2.3,.2);
  t3Patch(292,-74.4,301,-61.6,T3W.gravel,.4);building('house_c2',296,-70,{porch:false,lit:false});for(const z of [-60.6,-57.6])obj('deck',297.6,z,{kind:'flat'});val3L0(293.4,-62);val3L0(301,-55.6);for(const l of lamps.slice(-2))l.dead=true;val3Box('parkbench',294,-63);val3Box('parkbench',299,-63.2);val3Box('cart',291,-67);val3Put('signpost',300.6,-66,.2,{label:'MARROW HALT'});val3Box('crate',290.8,-61.6);val3Box('barrel',292,-60.8);
  obj('deck',307,264,{kind:'flat'});val3L0(309.7,261.5);lamps[lamps.length-1].dead=true;val3Box('parkbench',305.4,260.4);}
// ---- the orchard, the Low Fields, the Rot
function val3South(){building('barn_c',74,82.6,{porch:false,lit:false});val3Box('f_scale',80.4,83.8);val3Box('cart',60.2,84.2);val3Box('barrel',82.6,82.6);val3Box('barrel',83.8,82.9);val3Obj('applespill',70.4,84.8,{kind:'flat'});val3Box('crate',85.6,83.4);val3Box('crate',87,83.8);val3PathTo([[58,88.6],[66,86.4],[74,84.8],[78,86.6],[84,87]]);val3Put('signpost',57,86.4,.2,{label:'QUILL ORCHARD'});
  for(let i=0;i<6;i++)for(let j=0;j<3;j++){const x=56+i*6.6+(hash(i,j)-.5)*1.6,z=64+j*6+(hash(j,i)-.5)*1.4;if(t3Free(x,z,1.6)&&hash(i*3,j*7)>.14){val3Tree(hash(i,j*5)<.7?'apple_tree':'apple_gold',x,z);if(hash(i,j*9)<.4)val3Obj('applespill',x+.8,z+.9,{kind:'flat'});}}
  const F=[[-22,200,-4,208,'barley'],[2,202,20,212,'hay'],[26,202,44,214,'plough'],[50,204,70,214,'pump'],[78,204,98,214,'barley'],[106,204,124,212,'stub'],[-14,222,6,234,'pump'],[12,226,34,236,'barley'],[40,226,64,236,'stub'],[72,228,96,238,'hay'],[104,226,124,238,'plough']];
  F.forEach(([x0,z0,x1,z1,t],n)=>{for(let x=x0;x<=x1;x+=2)for(let z=z0;z<=z1;z+=2)if(t3Rock(x,z)||t3InWet(x,z)||t3Way(x,z))return;
    const south=z0>216,gx=x0+2*Math.round((x1-x0)/4),G=south?z0:z1;val3Rail(x0,south?z1:z0,x1,south?z1:z0,'f');val3Rail(x0,G,gx,G);val3Rail(gx+2,G,x1,G);val3Rail(x0,z0,x0,z1);val3Rail(x1,z0,x1,z1);
    if(t==='plough'||t==='pump')t3Patch(x0+1,z0+1,x1-1,z1-1,T3W.field,.5);
    for(let z=z0+1.4;z<z1-.6;z+=t==='hay'?3.4:1.3)for(let x=x0+1.2;x<x1-.8;x+=t==='hay'?4.2:t==='pump'?2.2:.9){const h=hash(x*7|0,z*11|0),px=x+(h-.5)*.4,pz=z+(hash(z*5|0,x*3|0)-.5)*.3;if(h<.12||Math.hypot(px-(x0+x1)/2-1,pz-(z0+z1)/2-.6)<2||n===4&&Math.hypot(px-x0-4,pz-z0-3)<2)continue;
      if(t==='barley')obj('barley_3',px,pz,{kind:'corn'});else if(t==='stub'){if(h>.45)obj('corn_1',px,pz,{kind:'corn'});}else if(t==='hay'){if(h>.4){val3Box('hay',px,pz);}else obj('tgold',px,pz,{kind:'anim',grass:1,fps:1.4,ph:h});}else if(t==='pump'){if(h>.35)obj(h>.7?'pumpkin_2':h>.5?'pumpkin_1':'pumpkin_b',px,pz,{kind:'prop',noCol:1});}}
    val3Box('rg_scare_'+'abc'[n%3],(x0+x1)/2+1,(z0+z1)/2+.6);if(n===4)val3Box('rg_scare_b',x0+4,z0+3);});   // one too many
  val3Put('windpump',100.2,227,.45);obj('blades',100.2,227.02,{kind:'anim',fps:5,yoff:135});val3Box('cart',22.6,222.4);val3Obj('cow_1',88,222.8,{kind:'cow'});val3Obj('cow_2',92.4,224,{kind:'cow'});val3Box('wheel',-26.6,212);val3Put('signpost',164.4,205.6,.2,{label:'THE LOW FIELDS'});
  // the Sink: rotten pumpkins on their vines, the old adit
  for(let k=0;k<26;k++){const a=hash(k,3)*6.28,r=5+hash(k,5)*15,x=-84+Math.cos(a)*r*1.3,z=234.6+Math.sin(a)*r*.7;if(!t3Free(x,z,.8))continue;if(k%3)obj(k%2?'pumpkin_b':'pumpkin',x,z,{kind:'prop',noCol:1});else obj('mushroom_b',x,z,{kind:'deco2'});}
  {let z=214;while(z<232&&!t3Rock(-92,z))z+=.25;while(z<236&&t3Rock(-92,z))z+=.25;if(z<235){val3Put('mineportal',-92,z+.5);addRect(-93.2,z-.2,-90.8,z+.5);}}val3Say(-92,224,2,'Listen','Something under the hill breathes in. It doesn’t breathe out.');}
// ---- the Birches' dolls; the corn's edge
function val3Wilds(){for(let k=0;k<8;k++){const a=k/8*6.283,x=-150+Math.cos(a)*7.4,z=-128+Math.sin(a)*4.6;if(t3Free(x,z,.6)){obj('rg_dolltree_'+(k%2?'a':'b'),x,z,{kind:'tree',noCol:1});addCircle(x,z-.1,.35);}}val3Say(-150,-127.6,2.6,'Look','Rag dolls, hung on strings. There’s no wind, and they are all turning the same way.');val3PathTo([[-152,-109],[-151,-118],[-150,-126]]);
  val3Put('signpost',-155.6,-64,.2,{label:'THE WEEPING BIRCHES'});
  // the corn's edge on the hill's side: forty rusted lamp hooks on posts, one of them bright; the crop-watch platform; a coat on the last post
  val3Hooks();const D=T3.plan.DI[T3.dn.indexOf('corn')][1].map(q=>[q[0]+T3.X,q[1]+T3.Z]),cx=80,cz=-50;let a=0,b=0,da=1e9,db=1e9;D.forEach((p,i)=>{const e=Math.hypot(p[0]-28,p[1]-24),f=Math.hypot(p[0]-46,p[1]+96);if(e<da){da=e;a=i;}if(f<db){db=f;b=i;}});
  const L=[];const st=(b-a+D.length)%D.length<(a-b+D.length)%D.length?1:-1;for(let i=a;;i=(i+st+D.length)%D.length){L.push(D[i]);if(i===b)break;}
  let len=0;for(let i=0;i+1<L.length;i++)len+=Math.hypot(L[i+1][0]-L[i][0],L[i+1][1]-L[i][1]);const M={};let s=0,n=0;const gap=len/40;for(let i=0;i+1<L.length;i++){const p=L[i],q=L[i+1],l=Math.hypot(q[0]-p[0],q[1]-p[1]);for(;n*gap<s+l&&n<40;n++){const t=(n*gap-s)/l;let x=lerp(p[0],q[0],t),z=lerp(p[1],q[1],t);const d=Math.hypot(cx-x,cz-z);x-=(cx-x)/d*.5;z-=(cz-z)/d*.4;
      M['hook'+(n+1)]=[+x.toFixed(2),+z.toFixed(2)];if(val3Fits(x,z,.25)){obj(n===V3BRIGHT?'v3_hook_b':'v3_hook',x,z,{kind:'prop',noCol:1});addCircle(x,z-.05,.14);}}s+=l;}
  const h=k=>M['hook'+k]||[24,-9];v3Marks('deep_corn',Object.assign(M,{edge_s:h(3).slice(),edge_n:h(38).slice(),coat:[h(40)[0]-.4,h(40)[1]-1.6],platform:[h(26)[0]-3.4,h(26)[1]+.4],view:h(20).slice()}));
  const c=PLACE_MARKS.deep_corn.coat,p=PLACE_MARKS.deep_corn.platform;val3Obj('v3_coat_post',c[0],c[1]);val3Say(c[0],c[1]+.4,1.3,'Look','A man’s coat, buttoned on to a post. Moths haven’t touched it.');
  val3Obj('v3_platform',p[0],p[1]);for(const d of [-1.55,1.55])addCircle(p[0]+d,p[1]-.12,.24);v3Marks('deep_corn',{platform_top:[p[0],p[1]-.1,88],platform_foot:[p[0]+.8,p[1]+.4],hook_bright:h(V3BRIGHT+1).slice(),turn1:val3InCorn(h(9)),turn2:val3InCorn(h(33))});val3Ch3();}
const V3BRIGHT=18;
// five paces into the corn from a post on its edge
function val3InCorn(q){const d=Math.hypot(80-q[0],-50-q[1]);return [+(q[0]+(80-q[0])/d*6.3).toFixed(2),+(q[1]+(-50-q[1])/d*6.1).toFixed(2)];}
// Agnes's outhouse on the garage's side of her house; the two white lines (val3Stripe: 1 before your own gate, 2 at the county line, 3 both, 0 none); three rings of chalk where the quarry's face will answer a knock (val3Chalk)
function val3Ch3(){val3Box('v3_outhouse',97.4,15.8);v3Marks('agnes_house',{outhouse:[97.15,15.8],outhouse_stand:[97.15,16.4],hall:[104,19.3],hall_stand:[104,20.02]});v3Marks('farmhouse',{sheet:[-1.2,-11.9]});
  const mid=(x,z)=>{let a=z,b=z;while(t3Way(x,a-.25)===7&&z-a<6)a-=.25;while(t3Way(x,b+.25)===7&&b-z<6)b+=.25;return +((a+b)/2).toFixed(2);};
  const g=[-3.9,mid(-3.9,8.4)],l=[-250.6,mid(-250.6,15.2)];VAL3.stripes=[g,l].map(q=>val3Obj('v3_stripe',q[0],q[1],{kind:'flat',hide:true}));v3Marks('farm_lane',{stripe:g});v3Marks('route9_w',{line:l,line_stand:[l[0]+1.5,+(l[1]-2.3).toFixed(2)]});
  VAL3.chalk=[];const K={};[[44,-158],[51,-160],[60,-160]].forEach(([x,z],i)=>{while(z>-190&&!t3Rock(x,z))z-=.25;K['knock'+(i+1)]=[x,+(z+.55).toFixed(2)];VAL3.chalk.push(val3Obj('v3_chalk_'+'abc'[i],x,z+.3,{lift:30,hide:true}));});v3Marks('quarry',K);val3Ch3Set();}
function val3Ch3Set(){const V=(S.v3&&S.v3.val)||{};(VAL3.stripes||[]).forEach((o,i)=>o.hide=!((V.stripe|0)>>i&1));(VAL3.chalk||[]).forEach(o=>o.hide=!V.chalk);}
function val3Stripe(n){val3St().stripe=n&3;val3Ch3Set();}
function val3Chalk(on){val3St().chalk=on?1:0;val3Ch3Set();}
function val3Hooks(){for(const [k,c] of [['v3_hook',['#5a4a3c','#7a6650','#6e4030','#8a5238']],['v3_hook_b',['#5a4a3c','#7a6650','#b8b0a0','#f0e8d8']]]){if(SPR[k])continue;const C=document.createElement('canvas');C.width=18;C.height=46;const g=C.getContext('2d'),r=(a,b,w,h,f)=>{g.fillStyle=f;g.fillRect(a,b,w,h);};r(6,4,5,42,'#1c1410');r(7,5,3,41,c[0]);r(7,5,1,41,c[1]);r(9,4,7,3,'#1c1410');r(10,5,5,1,c[2]);r(13,6,3,7,'#1c1410');r(14,6,1,5,c[3]);r(12,11,3,3,'#1c1410');r(13,12,1,1,c[3]);IMG['mem:'+k]=C;SPR[k]={src:'mem:'+k,fw:18,fh:46,ax:8,ay:44,foot:[0,0,0,0]};}}
// ---------------------------------------------------------------- small finds: every stretch of open country has one within a screen of the last. A piece: [sprite, x, z, how]
// (b a bush, f lies flat, n nothing to bump into, a sways, t a tree; nothing: solid)
const V3FIND={
  well:[[['rg_oldwell',0,0],['stonewall',1.2,.5,'n'],['fern',-1.4,.6,'a'],['rock_0',-.9,1,'n'],['tgrass',.9,1.1,'a']],'An old well, boarded over. The nails are new.'],
  rick:[[['hay',0,0],['hay',1.9,.5],['wheel',-1.7,.4],['tgold',.8,1.3,'a'],['tgold',-1,1.2,'a']]],
  hearth:[[['rg_chimney',0,0],['stonewall',-2.6,1.4],['stonewall_b',1,1.6],['tgrass',-.6,1.3,'a'],['weeds_0',1.6,.4,'n'],['fern_green',2.6,-.2,'a']],'A house stood here. Somebody still sweeps the hearth.'],
  seat:[[['parkbench',0,0],['maple_gold',-2.1,-.6,'t'],['bush_gold',1.7,-.3,'b'],['tgrass',1.2,.8,'a']],'A tally is cut into the back of the bench, in fives. It stops at thirty-one.'],
  logs:[[['firewood',0,0],['choppingblock',1.7,.7],['stump_oak',-1.6,.8,'n'],['stump_maple',2.8,-.4,'n'],['lumber',-.4,-1.4]]],
  scare:[[['rg_scare_a',0,0],['v3_fence_h_down',1,.6,'n'],['v3_fence_end',3,.6,'n'],['tgold',-.8,.5,'a'],['tgold',.7,.9,'a'],['tgold',-1.4,-.4,'a'],['pumpkin',-1,1.1,'n']]],
  berries:[[['bush_red',0,0,'b'],['bush_green',1.3,.5,'b'],['elder',-1.3,.3,'b'],['fern',.4,1.2,'a'],['fern_green',-1,1.2,'a'],['sumac',.4,-1,'b']]],
  stones:[[['rg_marker_0',0,0],['rg_marker_1',1.2,.3],['rg_marker_2',-1.2,.2],['bush_gold',2.3,-.3,'b'],['tgrass',.6,.9,'a'],['weeds_1',-.4,.8,'n']],'Three small stones with no names. There are fresh flowers on the middle one.'],
  wagon:[[['wheel',0,0],['crate',1.4,.3],['barrel',-1.3,.4],['sacks',2.4,.6],['wheel',-2.2,-.5],['tgold',.6,1,'a']]],
  boulder:[[['rg_outcrop',0,0],['juniper',3,.5,'b'],['fern_green',-2.7,.6,'a'],['rock_1',-1.7,1.5,'n'],['fern',1.4,1.3,'a']]],
  swing:[[['rg_swing',0,0],['tgrass',-1.6,.8,'a'],['tgrass',1.9,.6,'a'],['oak_russet',3.2,-1.2,'t']],'One of the seats is still moving.'],
  camp:[[['lumber',0,-.7],['firewood',1.9,.2],['bucket',-1.5,.6],['stump_oak',.4,1.2,'n'],['crate',-2.1,-.6]],'Somebody has slept here, out of the wind. The moss is still pressed flat.'],
  ring:[[['mushroom',0,-1.1,'n'],['mushroom_b',1.1,-.7,'n'],['mushroom',1.6,.1,'n'],['mushroom_b',1,.9,'n'],['mushroom',0,1.2,'n'],['mushroom_b',-1.1,.8,'n'],['mushroom',-1.6,0,'n'],['mushroom_b',-1,-.8,'n']],'A ring of mushrooms. Inside it the grass lies flat.'],
  den:[[['rg_den',0,0],['stump_oak',1.9,.6,'n'],['fern',-1.7,.5,'a'],['twig',1,1.2,'f']],'A shelter of branches. Big enough for one, curled up.'],
  wreck:[[['rg_car_c',0,0],['tyres',2.8,.4],['tgold',-2.4,.6,'a'],['drum',-2.9,-.4],['tgold',1.6,1,'a']],'No plates. The seat is pushed all the way back.'],
  post:[[['mailbox',0,0],['v3_fence_h_down',.8,.3,'n'],['v3_fence_end',2.8,.3,'n'],['tgold',-.7,.5,'a'],['weeds_0',.4,.8,'n']],'A mailbox with no house. It’s full of leaves.'],
  tyres:[[['tyres',0,0],['drum',1.3,.2],['tyres',-1.4,.5],['tgold',.8,1,'a']]],
  pump:[[['windpump',0,0],['drum',1.4,.4],['bucket',-1.1,.7],['tgold',.8,1.1,'a'],['rock_1',-1.8,.2,'n']]],
  dolls:[[['rg_dolltree_a',0,0],['mushroom_b',1,.7,'n'],['fern',-1.1,.6,'a']],'One doll, on a low branch. It’s turned to face you.'],
  peat:[[['rg_peat',0,0],['rg_peat',1.4,.4],['rg_peat',.6,-.8],['tgold',-1.4,.3,'a'],['tgold',2.6,-.2,'a']]],
  nets:[[['wk_nets',0,0],['wk_trap',1.9,.6],['wk_trap',2.7,.3],['barrel',-1.8,.2],['bucket',-1,.9]]],
  burnt:[[['rg_chimney',0,0],['v3_burnt_b',2.4,-.6,'t'],['stump_oak',-1.5,.8,'n'],['rock_1',1.3,1,'n']],'The bricks are black, and still warm on one side.'],
  graves:[[['rg_marker_1',0,0],['rg_marker_0',1.3,.2],['rg_marker_1',2.5,-.1],['v3_burnt_a',-1.9,-.6,'t'],['rock_0',.7,1,'n']]],
  ore:[[['rock_1',0,0],['rock_0',.9,.5],['rock_1',-1,.4],['crate',2,.2],['lumber',-2.4,-.4]]],
  apples:[[['applespill',0,.6,'f'],['crate',1.2,.2],['crate',1.9,.6],['barrel',-1.2,.1],['apple_tree',-2.6,-.8,'t']]],
  rotten:[[['pumpkin_b',0,0,'n'],['pumpkin',1.1,.5,'n'],['mushroom_b',-1,.6,'n'],['pumpkin_b',-1.7,-.2,'n'],['deadoak',2.7,-.6,'t'],['mushroom',.4,1.1,'n']],'They have gone soft, and they are all facing downhill.'],
  line:[[['drum',0,0],['crate',1.5,.25],['lumber',-1.8,.3],['wheel',2.6,-.2]]]};
const V3FINDS={valley:'well rick hearth seat logs berries stones wagon boulder swing camp ring den berries boulder seat',meadow:'boulder berries seat logs stones ring den hearth camp',farm:'berries logs seat boulder',rim:'boulder den logs line boulder berries stones camp',dry:'wreck post tyres pump rick hearth scare wreck stones',
  birch:'dolls ring logs seat stones den boulder dolls',ash:'burnt graves burnt stones wagon burnt',pine:'boulder den logs camp stones boulder ring',fen:'peat punt peat stones nets',rot:'rotten ring rotten den hearth graves',orchard:'apples rick apples seat wagon',lowfield:'rick wagon scare pump berries',drowned:'punt nets seat boulder punt berries',wickham:'berries seat nets logs',quarry:'ore boulder ore logs'};
function val3FindSet(P_,say,x,z,m){
      for(const [s,dx,dz,how] of P_){const px=x+dx*m+(hash(x|0,dx*9|0)-.5)*.24,pz=z+dz+(hash(z|0,dz*9|0)-.5)*.16;if(!SPR[s])continue;if(how==='t')val3Tree(s,px,pz);else if(how==='a'){if(val3Fits(px,pz,.2)&&val3Whole(s,px,pz))obj(s,px,pz,{kind:'anim',grass:1,fps:1.4,ph:hash(x|0,z|0)*2});}else if(how==='b'){obj(s,px,pz,{kind:'bush'});circles.push({x:px,z:pz-.15,r:.5});}else if(how==='f')obj(s,px,pz,{kind:'flat'});else if(how==='n'){if(/^v3_fence/.test(s)){const x2=px+(m<0&&/_h/.test(s)?2:0);if(val3Ground([x2,pz-.2,x2+2,pz]))obj(s,x2,pz,{kind:'prop',noCol:1});}else val3Put(s,px,pz,0,{kind:'prop',noCol:1});}else val3Box(s,px,pz);}
  if(say)val3Say(x,z+.6,1.5,'Look',say);}
// where a trail stops there's a reason for it: [what, x, z, turned]
const V3ENDS=[['camp',37.4,-267.6],['den',-75.6,-164.6],['logs',179.8,-105.4],['scare',45,-44.6],['apples',82.4,80.4],['hearth',-85.4,236.8]];
function val3Finds(){for(const [k,x,z,m] of V3ENDS)val3FindSet(V3FIND[k][0],V3FIND[k][1],x,z,m||1);val3Box('parkbench',190.6,-34.4);
  const cell=new Set(),K=(x,z)=>Math.floor(x/3)+','+Math.floor(z/3);for(const o of OBJ)if(!o.room&&o.x<600)cell.add(K(o.x,o.z));for(const h of HOUSES)for(let x=h.x-6;x<=h.x+6;x+=3)for(let z=h.z-9;z<=h.z+3;z+=3)cell.add(K(x,z));{const q=VAL3.rimAt;if(q)cell.add(K(q[0]+3,q[1]+2.2));}   // (nothing is sown beside the railway's gate on the rim)
  const clear=(x,z)=>{for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)if(cell.has(K(x+a*3,z+b*3)))return false;return true;};const last={};let n=0;
  // (a punt lies in the water by its bank, with reeds at both ends)
  const punt=(x,z)=>{for(let r=0;r<=7;r++)for(let b=-r;b<=r;b++)for(let a=-r;a<=r;a++){if(Math.max(Math.abs(a),Math.abs(b))!==r)continue;const X=Math.round(x)+a,Z=Math.round(z)+b;if(![-1.5,-.7,0,.7,1.5].every(q=>t3InWet(X+q,Z)&&t3InWet(X+q,Z-.6))||!clear(X,Z))continue;
        let land=null;for(const [u,v] of [[0,1.5],[0,2.2],[2.6,0],[-2.6,0],[0,-1.8]])if(val3Fits(X+u,Z+v,.5)){land=[X+u,Z+v];break;}if(!land)continue;val3Obj('wk_boat',X,Z,{noCol:1});for(const q of [-2.1,2.2])if([[0,0],[.8,0],[-.8,0],[0,.8],[0,-.8]].some(([u,v])=>t3InWet(X+q+u,Z+.2+v))&&(V3EDGE=1,val3Whole('reeds',X+q,Z+.2,1)))obj('reeds',X+q,Z+.2,{kind:'anim',grass:1,fps:1.4,ph:q});val3Box('wk_trap',land[0],land[1]);cell.add(K(X,Z));return true;}return false;};
  const CW=17,CH_=11.5;for(let j=Math.floor(-306/CH_);j*CH_<326;j++)for(let i=Math.floor(-278/CW);i*CW<316;i++){for(let t=0;t<4;t++){const x=(i+.2+hash(i*5+t,j*3)*.6)*CW,z=(j+.2+hash(i*3,j*7+t)*.6)*CH_,L=V3FINDS[t3Dist(x,z)];if(!L)break;const lv=t3Lev(x,z);
      if(!t3Free(x,z,3.4)||!clear(x,z)||t3Lev(x-3.4,z)!==lv||t3Lev(x+3.4,z)!==lv||t3Lev(x,z-2.4)!==lv||t3Lev(x,z+2)!==lv)continue;
      const A=L.split(' ');let k=(hash(i*11+t,j*13)*A.length)|0;if(A[k]===last[i]||A[k]===last.x)k=(k+1)%A.length;if(/^(hearth|burnt|pump|swing|apples|rotten|well)$/.test(A[k])&&val3Veil(x,z,'oak'))continue;last[i]=last.x=A[k];if(A[k]==='punt'){if(punt(x,z)){cell.add(K(x,z));n++;break;}A[k]='nets';}const [P_,say]=V3FIND[A[k]],m=hash(i*7,j*5)<.5?-1:1;cell.add(K(x,z));n++;
      val3FindSet(P_,say,x,z,m);break;}}
  VAL3.finds=n;}
// ---------------------------------------------------------------- what grows: a patch of 24 paces at a time
const V3GROW={pine:['pine_0','pine_1','pine_2','pine_3','pine_4','spruce_0','spruce_1','pine_0','pine_4'],olive:['oak_green','maple_green','maple_green_b','tree_green','oak_green'],russet:['oak_russet','maple_orange','maple_red','maple_orange_b','maple_red_b','maple_gold','pine_o1'],
  birch:['birch_green','birch_green_b','birch_gold','birch_gold_b'],birchgold:['birch_gold','birch_gold_b'],burnt:['v3_burnt_a','v3_burnt_b','v3_burnt_c','snag'],dead:['deadtree','deadoak','snag'],willow:['willow'],apple:['apple_tree','apple_gold'],rot:['deadoak','snag','deadtree','oak_russet'],bush:['elder','sumac','holly','bush_red'],bare:['snag','deadtree']};
const V3OPEN={farm:['russet','olive'],valley:['olive','russet','olive','pine'],meadow:['olive','russet'],wickham:['willow','olive'],rim:['pine','pine','olive'],dry:['bush','dead','bush'],drowned:['willow','olive'],orchard:['apple'],fen:['dead','willow'],rot:['rot','dead'],ash:['burnt'],birch:['birch','birchgold'],pine:['pine'],quarry:['pine','dead'],town:['russet','olive']};
const val3Hit=(x,z)=>{const k=t3I(x,z);return k<0||VAL3.occ[k]===1;};
// THE PLANTING RULE. Whatever grows keeps its foot, r paces to each side, off every way, bridge, stair, water and drop, and out of whatever stands there by hand
const V3RING=[[1,0],[-1,0],[0,1],[0,-1],[.7,.7],[-.7,.7],[.7,-.7],[-.7,-.7]];
let V3EDGE=0;   // (set by val3Fits: something other than plain ground was close)
function val3Whole(s,x,z,wetOk){if(!V3EDGE)return true;const f=val3Foot(s,x,z),l=t3Lev(x,z),n=Math.max(2,Math.ceil((f[2]-f[0])/.4));for(let i=0;i<=n;i++){const X=f[0]+(f[2]-f[0])*i/n;for(const Z of [f[1],f[3],f[3]+.16])if(t3Rock(X,Z)||t3Lev(X,Z)!==l||T3.deck.has(t3DK(X,Z))||t3OnWay(X,Z)>=.45||!wetOk&&t3InWet(X,Z))return false;}return true;}
function val3Fits(x,z,r,wetOk,wr){V3EDGE=0;const k=t3I(x,z),w=T3.w;if(k<w*2||k>=w*(T3.h-2)||T3.way[k]||T3.deck.has(t3DK(x,z))||T3.deck.has(t3DK(x-r,z))||T3.deck.has(t3DK(x+r,z)))return false;let way=0,wat=0,lev=0;const l=T3.lev[k],n=wr>1.5?3:wr||r>.9?2:1;
  for(let b=-n;b<=n;b++)for(let a=-n;a<=n;a++){const q=k+b*w+a;if(T3.way[q]||t3Any(q)>0)way=1;if(T3.wat[q])wat=1;if(T3.lev[q]!==l)lev=1;}
  for(let b=2;b<6&&!lev;b++)if(T3.lev[k-b*w]!==l||T3.lev[k-b*w-1]!==l||T3.lev[k-b*w+1]!==l)lev=1;V3EDGE=way||wat||lev;if(way&&t3OnWay(x,z)>=.42||wat&&!wetOk&&t3Bi(x,z,t3Wc)>=.4||lev&&(t3Rock(x,z)||t3Rock(x,z-.35)))return false;
  if(way||wat||lev)for(const [a,b] of V3RING){const X=x+a*r,Z=z+b*r*.75;if(way&&t3OnWay(X,Z)>=.45||wat&&!wetOk&&t3Bi(X,Z,t3Wc)>=.45||lev&&(t3Lev(X,Z)!==l||t3Rock(X,Z)||t3Rock(x+a*r*.5,z+b*r*.4)))return false;}
  if(wr&&way)for(const [a,b] of V3RING)if(t3OnWay(x+a*wr,z+b*wr*.85)>=.45)return false;return true;}
// rain stands on the ways only where there is room for it: not at a lamp's or a bench's foot, on a step, against a bridge, or in the next puddle
function val3Puddles(){const _p=pudCell,ok=new Map();pudCell=function(i,j){const p=_p(i,j);if(!p||VAL3.occ===undefined)return p;const k=(i+2000)*4096+j+2000;let v=ok.get(k);if(v===undefined){const q=t3I(p.x,p.z),a=p.r*1.5,b=p.r*.9;v=q>=0&&VAL3.occ[q]!==1&&V3RING.every(([u,w])=>t3OnWay(p.x+u*a,p.z+w*b)>=.5&&!T3.deck.has(t3DK(p.x+u*(a+.5),p.z+w*(b+.5)))&&T3.way[t3I(p.x+u*a,p.z+w*b)]!==T3W.stair);
      if(v)for(const M of Object.values(PLACE_MARKS))for(const n of ['door','step'])if(M[n]&&Math.hypot(M[n][0]-p.x,M[n][1]-p.z)<1.5)v=false;
      if(v)for(let c=-2;c<=2&&v;c++)for(let d=-2;d<=2;d++){if(!c&&!d||c>0||c===0&&d>0)continue;const n=_p(i+c,j+d);if(n&&Math.hypot(n.x-p.x,(n.z-p.z)*1.6)<(n.r+p.r)*1.6){v=false;break;}}ok.set(k,v);}return v?p:0;};}
// where a tree has its foot: a loose lattice, no two neighbours in line. One that would stand on a way, in water, on a drop, in something set down by hand or over something you read
// moves to the nearest ground that is free (first); two that would stand in each other part, the lesser one moving (then); the wood stays as thick as it was. The same whichever way you come
const V3TS=2.35,V3SH=[[0,0],[.8,.1],[-.8,-.1],[.1,.8],[-.1,-.8],[1.1,.8],[-1.1,.8],[1.1,-.8],[-1.1,-.8],[1.6,0],[-1.6,0],[0,1.5],[0,-1.5],[2.1,.6],[-2.1,-.6],[.7,2.1],[-.7,-2.1],[2.3,-1.3],[-2.3,1.3]];
const V3OFF=1.42;   // a trunk's middle, from the edge of a way
const V3BROAD=/^(russet|olive|rot|apple|willow|dead$|oak|maple|tree|v3_oak|deadoak|v3p_(maple|oak|apple|willow|deadoak))/;
// a crown is as much the tree as its foot is, and a trunk drawn up across a path reads as a tree in the middle of it. So no tree stands where any of it would be drawn over the tread of a road, a lane, a path, planks,
// stairs or rails (their outermost half pace may lie under leaves). VAL3.veil holds the ground that is forbidden for that, half a pace fine: 1 broad crowns, 2 pines and spruces, 4 birches, 8 bare trunks
const V3CROWN=(()=>{const L=[];for(let d=.5;d<=7;d+=.5)for(let a=-3;a<=3;a+=.5){const A=Math.abs(a),e=(d-3.5)/2.6,b=(!a||d>1&&d<5.9&&A<=2.35*Math.sqrt(Math.max(0,1-e*e))?1:0)|(A<=1.45*(1-d/7)||d>3.6&&A<=1.6?2:0)|(!a&&d<6||d>2.2&&d<6&&A<=1.5?4:0)|(A<=.5&&d<=4.3?8:0)|(d>1?16:0);if(b)L.push([a*2,d*2,b]);}return L;})();
const V3WIDE=/pine_[ab]|p_oak_green|deadoak|maple_orange_c|maple_red_a|birch_gold_b/;   // pictures that lean or spread further than their kind (16: the ground where such a one would hang over a tread)
const val3Wide=(x,z)=>{const g=VAL3.veil||(VAL3.veil=val3VeilMap()),i=Math.round((x-T3.x0)*2),j=Math.round((z-T3.z0)*2);return i>=0&&j>=0&&i<T3.w*2&&j<T3.h*2&&!!(g[j*T3.w*2+i]&16);},val3Slim=(C,x,z)=>{if(!val3Wide(x,z))return C;const q=C.filter(c=>!V3WIDE.test(c[1]));return q.length?q:C;};
const V3TREAD=()=>new Set([T3W.path,T3W.lane,T3W.tar,T3W.stair,T3W.board,T3W.rail]);
function val3VeilMap(){const w=T3.w,h=T3.h,W2=w*2,g=new Uint8Array(W2*h*2),T=V3TREAD(),on=q=>q>=0&&T.has(T3.way[q])?t3Any(q):0,K=(x,z)=>t3Bi(x,z,on)>=.5;
  for(let j=1;j<h-1;j++)for(let i=1;i<w-1;i++)if(T.has(T3.way[j*w+i]))for(const [u,v] of [[0,0],[.5,0],[0,.5],[.5,.5]]){const x=T3.x0+i+u,z=T3.z0+j+v;if(!K(x-.45,z)||!K(x+.45,z)||!K(x,z-.45)||!K(x,z+.45))continue;
    const X=(i+u)*2,Z=(j+v)*2;for(const [a,d,b] of V3CROWN){const p=X+a,q=Z+d;if(p>=0&&p<W2&&q<h*2)g[q*W2+p]|=b;}}
  return g;}
function val3Veil(x,z,sp){const g=VAL3.veil||(VAL3.veil=val3VeilMap()),i=Math.round((x-T3.x0)*2),j=Math.round((z-T3.z0)*2);if(i<0||j<0||i>=T3.w*2||j>=T3.h*2)return false;
  return !!(g[j*T3.w*2+i]&(/dead|burnt|snag|bare|doll|hollowtree/.test(sp)?8:/birch/.test(sp)?4:/pine|spruce/.test(sp)?2:1));}
const val3Corn=(x,z)=>t3Dist(x,z)==='corn'||[[1.6,0],[-1.6,0],[0,1.5],[0,-1.5]].filter(([a,b])=>t3Dist(x+a,z+b)==='corn').length>2;   // in the corn, or with it on three sides
const val3Stand=(x,z,sp)=>{const k=t3I(x,z);if(k<0||VAL3.occ[k]&&(VAL3.occ[k]!==3||V3BROAD.test(sp))||!(V3BROAD.test(sp)?val3Fits(x,z,1.3,0,1.8):val3Fits(x,z,.92,0,V3OFF))||val3Veil(x,z,sp))return false;const d=T3.dn[T3.dis[k]];return !val3Corn(x,z)&&d!=='acre'&&!(x>160&&x<196&&z<-33.5&&z>-57);};
const V3SPLIT=/^(dead|burnt|rot|bare)$/;   // (snags lean, and their split feet are wide)
const val3TK=(a,b)=>(a+2000)*4096+b+2000,val3In=(p,q)=>Math.abs(p[0]-q[0])<(V3BROAD.test(p[2])||V3BROAD.test(q[2])?2.45:V3SPLIT.test(p[2])&&V3SPLIT.test(q[2])?1.9:1.75)&&Math.abs(p[1]-q[1])<.72;
function val3Tr1(a,b){const M=VAL3.t1,K=val3TK(a,b);let r=M.get(K);if(r!==undefined)return r;r=null;const D=T3.plan,h3=hash(a*3+17,b*19+2),x=a*V3TS+(b&1?V3TS/2:0)+(hash(a*7+1,b*13+5)-.5)*1.6,z=b*V3TS+(hash(a*11+3,b*5+9)-.5)*1.6,k=t3I(x,z);
  if(k>=0){const w=T3.wood[k],d=T3.dn[T3.dis[k]];let sp=null;if(d!=='corn'&&d!=='acre'){if(w){const [mix,,dn]=D.WD[w-1],gap=fbm(x*.08+w*9,z*.08);if(h3<dn*(gap<.36?.35:1))sp=mix[(hash(a*5,b*23)*mix.length)|0];}
      else if(d!=='lowfield'){const gr=fbm(x*.055+50,z*.055+20),home=VAL3.yard[k]&&(d==='town'||d==='valley'||d==='farm'||d==='wickham'),p=home?.11:d==='town'?0:gr>.66?.42:gr>.58?.14:.018;if(h3<p){const L=home?['russet','olive','russet']:V3OPEN[d]||V3OPEN.valley;sp=L[(hash(a*5,b*23)*L.length)|0];}}}   // (by a house an oak or a maple for its shade)
    if(sp)for(let i=0,s=hash(a,b*7)<.5?-1:1;i<V3SH.length;i++){const X=x+V3SH[i][0]*s,Z=z+V3SH[i][1];if(val3Stand(X,Z,sp)){r=[X,Z,sp,hash(a*29+7,b*31+11),hash(a*37+5,b*41+3),0];break;}}}
  M.set(K,r);return r;}
function val3Tr2(a,b){const M=VAL3.t2,K=val3TK(a,b);let r=M.get(K);if(r!==undefined)return r;r=val3Tr1(a,b);if(r){const N=[];for(let j=-3;j<=3;j++)for(let i=-3;i<=3;i++)if(i||j){const q=val3Tr1(a+i,b+j);if(q)N.push(q);}
    if(N.some(q=>q[4]>r[4]&&val3In(r,q))){const o=r;r=null;for(let i=1;i<V3SH.length;i++){const p=[o[0]+V3SH[i][0],o[1]+V3SH[i][1],o[2],o[3],o[4],1];if(!N.some(q=>val3In(p,q))&&val3Stand(p[0],p[1],p[2])){r=p;break;}}}}
  M.set(K,r);return r;}
function val3Tr(a,b){const M=VAL3.t4,K=val3TK(a,b);let r=M.get(K);if(r===undefined)M.set(K,r=val3Tr3(a,b));return r;}
function val3Tr3(a,b){const r=val3Tr2(a,b);if(!r||!r[5])return r;for(let j=-3;j<=3;j++)for(let i=-3;i<=3;i++)if(i||j){const q=val3Tr2(a+i,b+j);if(q&&q[5]&&q[4]>r[4]&&val3In(r,q))return null;}return r;}
// WHICH PICTURE a tree wears: no two alike within four paces. In the order of the lattice's own hash, so it comes out the same whichever way you come
const V3NEAR=4.05,V3ALSO={birchgold:['birch','bare'],birch:['bare'],pine:['bare'],burnt:['bare'],willow:['bare'],apple:['bare'],dead:['burnt'],rot:['burnt']},_v3sh=new Map();
function val3Shapes(s){let r=_v3sh.get(s);if(r)return r;if(V3NEWOAK[s])r=[1,2,3,4,5,6,7,8].map(n=>['v3_oak_'+n,'v3_oak_'+n]);else{const k=typeof P3OLD!=='undefined'&&P3OLD[s];r=k&&SPR['v3p_'+k+'_a']?['a','b','c'].map(c=>[s,'v3p_'+k+'_'+c]):[[s,s]];}_v3sh.set(s,r);return r;}
function val3Unlike(C,near){let best=C[0],bd=-1;for(const c of C){let d=99;for(const n of near)if(n[0]===c[1]&&n[1]<d)d=n[1];if(d===99)return c;if(d>bd){bd=d;best=c;}}return best;}
function val3Pic(a,b){const M=VAL3.t3||(VAL3.t3=new Map()),K=val3TK(a,b);let p=M.get(K);if(p!==undefined)return p;const r=val3Tr(a,b);p=null;if(r){const near=[],L=V3GROW[r[2]]||V3GROW.olive;
    for(let j=-4;j<=4;j++)for(let i=-4;i<=4;i++)if((i||j)&&hash((a+i)*37+5,(b+j)*41+3)>r[4]){const q=val3Tr(a+i,b+j);if(!q)continue;const d=Math.hypot(q[0]-r[0],q[1]-r[1]);if(d<V3NEAR){const o=val3Pic(a+i,b+j);if(o)near.push([o[1],d]);}}
    for(const h of (VAL3.hpic&&VAL3.hpic.get(Math.floor(r[0]/8)+','+Math.floor(r[1]/8)))||[]){const d=Math.hypot(h[0]-r[0],h[1]-r[1]);if(d<V3NEAR)near.push([h[2],d]);}
    const first=L[(r[3]*L.length)|0],F=val3Shapes(first),k=(r[3]*977|0)%F.length,C=F.slice(k).concat(F.slice(0,k)),seen=new Set(C.map(c=>c[1]));
    for(const s of L.concat((V3ALSO[r[2]]||[]).flatMap(k=>V3GROW[k])))if(s!=='pine_o1')for(const c of val3Shapes(s))if(!seen.has(c[1])){seen.add(c[1]);C.push(c);}p=val3Unlike(val3Slim(C,r[0],r[1]),near);}
  M.set(K,p);return p;}
// the trees set down by hand, by the same rule; those that grow look at them (VAL3.hpic, in squares of 8 paces, each tree in every square it can reach)
function val3HandPics(L){const A=[],G=VAL3.hpic=new Map();VAL3.t3=new Map();for(const o of L){if(o.kind!=='tree'&&o.kind!=='pine')continue;const near=[];for(const q of A){const d=Math.hypot(q[0]-o.x,q[1]-o.z);if(d<V3NEAR)near.push([q[2],d]);}
    if(near.some(n=>n[0]===o.spr)){const m=/^v3p_(.+)_([abc])$/.exec(o.spr),K=m?[m[1]].concat({spruce:['pine'],pine:['spruce'],deadtree:['snag','deadoak'],snag:['deadtree','deadoak'],deadoak:['snag','deadtree'],oak_green:['maple_green'],maple_green:['oak_green'],birch_gold:['birch_green'],birch_green:['birch_gold'],apple_green:['apple_gold'],apple_gold:['apple_green']}[m[1]]||[]):[];
      const C=m?K.flatMap(k=>['a','b','c'].map(c=>['','v3p_'+k+'_'+c])).filter(c=>SPR[c[1]]):/^v3_oak_\d/.test(o.spr)?val3Shapes('oak_russet'):/^v3_burnt_/.test(o.spr)?['a','b','c'].map(c=>['','v3_burnt_'+c]):/^rg_.+_[ab]$/.test(o.spr)?['a','b'].map(c=>['',o.spr.slice(0,-1)+c]):[['',o.spr]],c=val3Unlike(val3Slim(C,o.x,o.z),near)[1];o.spr=c;if(o.p3)o.p3=c;}
    A.push([o.x,o.z,o.spr]);for(const k of new Set([-4.1,0,4.1].flatMap(a=>[-4.1,0,4.1].map(b=>Math.floor((o.x+a)/8)+','+Math.floor((o.z+b)/8))))){if(!G.has(k))G.set(k,[]);G.get(k).push([o.x,o.z,o.spr]);}}}
// is there a trunk within rx, rz of a spot
function val3Trunk(x,z,rx,rz){const A=Math.round(x/V3TS),B=Math.round(z/V3TS);for(let b=B-2;b<=B+2;b++)for(let a=A-2;a<=A+2;a++){const q=val3Tr(a,b);if(q&&Math.abs(q[0]-x)<rx&&Math.abs(q[1]-z)<rz)return true;}return false;}
// a tree or a bush set down by hand that breaks the rule moves to the nearest free ground (its leaves and its round go with it); what isn't a plant stays where it was put
const V3DOCKS=[[126,60.6],[196,112.6],[196,116]];   // the landing stages: no reeds grow up through their planks
function val3Replant(){const cell=new Map(),K=(a,b)=>a*4096+b,put=(f,o)=>{for(let a=Math.floor(f[0]/4);a<=Math.floor(f[2]/4);a++)for(let b=Math.floor(f[1]/4);b<=Math.floor(f[3]/4);b++){const k=K(a,b);if(!cell.has(k))cell.set(k,[]);cell.get(k).push([f,o]);}};
  const pk=o=>/^(pumpkin|pumpkin_b|jack|v3p_pumpkin(white)?_[abc])$/.test(o.spr),plant=o=>o.kind==='tree'||o.kind==='pine'||o.kind==='bush'||pk(o),half=o=>pk(o)?.52:o.kind==='bush'?.5:V3BROAD.test(o.spr)?.95:.62,small=o=>o.grass||o.kind==='flat'||o.kind==='anim'||o.kind==='corn',box=(o,x,z)=>[x-half(o),z-.42,x+half(o),z+.06],L=[];
  for(const o of OBJ){if(o.room||o.x>=600)continue;if(plant(o)){L.push(o);continue;}if(small(o))continue;const f=/^v3_fence_h/.test(o.spr)?[o.x-.1,o.z-.62,o.x+2.1,o.z+.06]:footBox(o);if(f)put(f,o);}for(const h of HOUSES)if(h.x<600)put([h.x-h.w/2-.3,h.z-4,h.x+h.w/2+.3,h.z+1],h);for(const q of rects)if(q.x0<600)put([q.x0,q.z0,q.x1,q.z1],q);
  for(const s of segs)if(s.x1<600)put([Math.min(s.x1,s.x2),Math.min(s.z1,s.z2),Math.max(s.x1,s.x2),Math.max(s.z1,s.z2)],s);
  const free=(o,x,z)=>{const t=o.kind!=='bush'&&!pk(o),k=t3I(x,z);if(k<0||!val3Fits(x,z,pk(o)?.4:t?.92:.55,0,t?V3OFF:0)||t&&(VAL3.view&&VAL3.view[k]||VAL3.occ[k]===2||VAL3.occ[k]===3&&V3BROAD.test(o.spr)||val3Corn(x,z)||val3Veil(x,z,o.spr)))return false;const f=box(o,x,z);for(let a=Math.floor(f[0]/4);a<=Math.floor(f[2]/4);a++)for(let b=Math.floor(f[1]/4);b<=Math.floor(f[3]/4);b++)for(const [q,e] of cell.get(K(a,b))||[])if(e!==o&&f[0]<q[2]+.06&&f[2]>q[0]-.06&&f[1]<q[3]+.04&&f[3]>q[1]-.04)return false;return true;};
  const rounds=new Map();for(const c of circles)rounds.set(c.x+','+c.z,c);VAL3.moved=[];
  for(const o of L){let x=o.x,z=o.z;if(!o.keep&&!free(o,x,z)){let ok=false;for(let r=.5;r<=9&&!ok;r+=.5)for(let i=0;i<16&&!ok;i++){const n=(i&1?-1:1)*((i+1)>>1)*Math.PI/8+hash(o.x|0,o.z|0)*6.28,X=o.x+Math.cos(n)*r,Z=o.z+Math.sin(n)*r;if(free(o,X,Z)){x=+X.toFixed(2);z=+Z.toFixed(2);ok=true;}}
      if(ok){const c=o.col||rounds.get(o.x+','+(o.z-.15))||rounds.get(o.x+','+(o.z-.1));if(c){c.x=x;c.z=z-(o.kind==='bush'?.15:.1);}for(const l of T3N.leaf)if(Math.abs(l[0]-o.x-.3)<.01&&Math.abs(l[1]-o.z-.1)<.01){l[0]=x+.3;l[1]=z+.1;}VAL3.moved.push([o.spr,+o.x.toFixed(2),+o.z.toFixed(2),x,z]);o.x=x;o.z=z;}else VAL3.moved.push([o.spr,+o.x.toFixed(2),+o.z.toFixed(2),'stays']);}
    put(box(o,x,z),o);}
  val3HandPics(L);
  // a tuft set by hand on a way, on a drop or far from its water was a slip: it goes
  let w=0;for(const o of OBJ){const tuft=!o.room&&o.x<600&&/^(v3p_)?(weeds|tgrass|tgold|fern|reeds|mushroom)/.test(o.spr);if(tuft&&(/reeds/.test(o.spr)?!V3RING.some(([a,b])=>t3InWet(o.x+a*.95,o.z+b*.95)):t3OnWay(o.x,o.z)>=.5||t3InWet(o.x,o.z)||t3Rock(o.x,o.z)))continue;OBJ[w++]=o;}OBJ.length=w;CGRID.dirty=true;}
function val3Occ(){VAL3.veil=null;const mine=new Set(),mit=new Set();for(const p of VAL3.pat.values()){for(const o of p.o)mine.add(o);for(const n of p.n)mit.add(n);}VAL3.t1=new Map();VAL3.t2=new Map();VAL3.t3=new Map();VAL3.t4=new Map();const yd=VAL3.yard=new Uint8Array(T3.w*T3.h),g=VAL3.occ=new Uint8Array(T3.w*T3.h),nv=VAL3.nav=new Uint8Array(T3.w*T3.h);   // where a hand-set thing stands (occ, a pace wider than itself: nothing grows there) and where feet can't go (nav)
  const box=(a,x0,z0,x1,z1,v)=>{for(let z=Math.ceil(z0);z<=Math.floor(z1);z++)for(let x=Math.ceil(x0);x<=Math.floor(x1);x++){const k=t3I(x,z);if(k>=0)a[k]=v;}};
  // 2: free of trees, for they would cover what is behind them: the front of every house, a barn, the silo, the pump, a tower, and whatever you read, open or sit on. (yard: round a house, where a shade tree may stand)
  const front=(x,z,w,d,W2,D2)=>{box(g,x-W2,z,x+W2,z+D2,3);F2.push([x-w,z,x+w,z+d]);},F2=[],wide=[];   // (3: free of wide crowns only)
  for(const h of HOUSES)if(h.x<600){box(yd,h.x-h.w/2-5,h.z-9,h.x+h.w/2+5,h.z+9,1);front(h.x,h.z,h.w/2+.5,5.4,h.w/2+2.6,6.6);}
  for(const o of OBJ)if(!o.room&&o.x<600&&/windpump|silo|barn|watertower|water_tower/.test(o.spr)){const m=SPR[o.spr],w=Math.min(5,Math.max(2.6,(m?m.fw:64)/PPM/2+.4));F2.push([o.x-w,o.z-(/barn/.test(o.spr)?4:.5),o.x+w,o.z+6.2]);}
  for(const n of interact){const d=Object.getOwnPropertyDescriptor(n,'x');if(!d||!('value' in d)||mit.has(n)||!(n.x<600))continue;front(n.x,n.z,2.2,6.6,3.5,7.6);}for(const M of Object.values(PLACE_MARKS))for(const k of ['door','step'])if(M[k]&&M[k][0]<600)front(M[k][0],M[k][1],1.8,4.8,3.5,6.4);
  for(const o of OBJ)if(!o.room&&o.x<600&&!mine.has(o)&&/marker|milestone|_bound|chest|_parked_|rg_car_/.test(o.spr))F2.push([o.x-3,o.z-1,o.x+3,o.z+6.4]);
  F2.push([291,-55,304,-48.4],[300.4,267,314,273.8]);   // (the two halts' platforms)
  const vw=VAL3.view=new Uint8Array(T3.w*T3.h);for(const q of F2){box(g,...q,2);box(vw,...q,1);}
  for(const o of OBJ){if(o.room||o.x>=600||mine.has(o))continue;const f=footBox(o),m=SPR[o.spr],mf=m&&m.foot||[0,0,0,0];if(f&&m&&!mf[0]&&!mf[2]&&/outcrop|rock_|sign|tarp|car_|heap/.test(o.spr)){const w=Math.min(2.6,m.fw/PPM*.46);f[0]=Math.min(f[0],o.x-w);f[2]=Math.max(f[2],o.x+w);}if(f){box(g,f[0]-1.1,f[1]-1.4,f[2]+1.1,f[3]+(/rg_car_|_parked_/.test(o.spr)?2.4:1.1),1);wide.push([f[0]-2.1,f[1]-1.6,f[2]+2.1,f[3]+1.5]);}}
  for(const [a,b,c,d] of wide)for(let z=Math.ceil(b);z<=Math.floor(d);z++)for(let x=Math.ceil(a);x<=Math.floor(c);x++){const k=t3I(x,z);if(k>=0&&!g[k])g[k]=3;}   // (an oak's roots reach two paces)
  for(const h of HOUSES)box(g,h.x-h.w/2-1.6,h.z-7,h.x+h.w/2+1.6,h.z+2.4,1);
  for(const [a,b,c,d] of [[198,28,206,38],[218,30,228,41],[292,-64,303,-54],[301,258,313,268]])box(g,a,b,c,d,1);box(g,10,-195,28,-184,2);   // the bridge's ends, the two halts' platforms
  for(const q of rects)if(q.x0<600)box(g,q.x0-.7,q.z0-.7,q.x1+.7,q.z1+1,1);
  const R=.34;for(const q of rects)if(q.x0<600)box(nv,q.x0-R,q.z0-R,q.x1+R,q.z1+R,1);for(const c of circles)if(c.x<600)box(nv,c.x-c.r-R,c.z-c.r-R,c.x+c.r+R,c.z+c.r+R,1);
  for(const s of segs)if(s.x1<600){const n=Math.max(1,Math.ceil(Math.hypot(s.x2-s.x1,s.z2-s.z1)*2));for(let i=0;i<=n;i++){const x=lerp(s.x1,s.x2,i/n),z=lerp(s.z1,s.z2,i/n),m=(s.r||.15)+R,h=Math.abs(s.z2-s.z1)<Math.abs(s.x2-s.x1),u=h?x:Math.round(x),v=h?Math.round(z):z;box(nv,Math.min(x-m,u),Math.min(z-m,v),Math.max(x+m,u),Math.max(z+m,v),1);box(g,x-1,z-1,x+1,z+1,1);}}
  // a barrel or a bench can stand between two whole paces, where neither is blocked: so each step from pace to pace is looked at too (1: the step east, 2: the step south)
  const eg=VAL3.eg=new Uint8Array(T3.w*T3.h),Q=.31,step=(x0,z0,x1,z1,hit)=>{for(let z=Math.floor(z0-Q)-1;z<=Math.ceil(z1+Q);z++)for(let x=Math.floor(x0-Q)-1;x<=Math.ceil(x1+Q);x++){const k=t3I(x,z);if(k<0)continue;if(hit(x,z,1,0))eg[k]|=1;if(hit(x,z,0,1))eg[k]|=2;}};
  for(const q of rects)if(q.x0<600)step(q.x0,q.z0,q.x1,q.z1,(x,z,a,b)=>x<q.x1+Q&&x+a>q.x0-Q&&z<q.z1+Q&&z+b>q.z0-Q);
  for(const c of circles)if(c.x<600)step(c.x-c.r,c.z-c.r,c.x+c.r,c.z+c.r,(x,z,a,b)=>Math.hypot(Math.max(x,Math.min(c.x,x+a))-c.x,Math.max(z,Math.min(c.z,z+b))-c.z)<c.r+Q-.02);}
const val3Key=(i,j)=>i+','+j;
// is there land within four paces of a spot in the water
function val3Shoal(x,z){const k=t3I(x,z),w=T3.w;for(const [a,b] of [[2,0],[-2,0],[0,2],[0,-2],[4,0],[-4,0],[0,4],[0,-4],[3,3],[-3,3],[3,-3],[-3,-3]]){const q=k+b*w+a;if(q<0||q>=T3.wat.length||!T3.wat[q])return true;}return false;}
function val3Grow(i,j){const W=VAL3.W,x0=i*W,z0=j*W,o0=OBJ.length,c0=circles.length,n0=interact.length,trees=[],D=T3.plan;
  const day=S.v3&&S.v3.val&&S.v3.val.cut||{};
  const tree=(kind,x,z,q,pic)=>{const L=V3GROW[kind]||V3GROW.olive,s=kind!=='bush'&&pic?pic[0]:val3Oak(L[(q*L.length)|0],x,z);if(!SPR[s])return;if(kind==='bush'){obj(s,x,z,{kind:'bush'});circles.push({x,z:z-.15,r:.45});return;}
    const e=obj(s,x,z,{kind:/^(pine|spruce)/.test(s)?'pine':'tree',solid:1,v3:1}),c={x,z:z-.1,r:.38};if(pic&&e.p3)e.spr=e.p3=pic[1];e.col=c;const cut=day[objKey(e)];if(cut!==undefined&&S.day-cut<REGROW_DAYS){e.hide=true;e.goneDay=cut;}else circles.push(c);trees.push(e);};
  // the woods and the odd tree in the open: those of the lattice whose foot is in this patch
  for(let b=Math.floor(z0/V3TS)-2;b*V3TS<z0+W+5;b++)for(let a=Math.floor(x0/V3TS)-3;a*V3TS<x0+W+5;a++){const q=val3Tr(a,b);if(q&&q[0]>=x0&&q[0]<x0+W&&q[1]>=z0&&q[1]<z0+W)tree(q[2],q[0],q[1],q[3],val3Pic(a,b));}
  // the ground's own small things, gathered by slow noises so they come in drifts. What is big (a bush, a stone, a stump) stands on every second spot only, and moves off what is in its way
  const s2=1.5,wetBy=(x,z)=>{const k=t3I(x,z),w=T3.w;let c=0;for(let b=-2;b<=2&&!c;b++)for(let a=-2;a<=2;a++)if(T3.wat[k+b*w+a]){c=1;break;}return c&&V3RING.some(([a,b])=>t3InWet(x+a*.85,z+b*.85));};
  for(let a=Math.ceil(x0/s2);a*s2<x0+W;a++)for(let b=Math.ceil(z0/s2);b*s2<z0+W;b++){const h=hash(a*17+9,b*7+3),q=hash(a*3+1,b*41+8),x=a*s2+(q-.5),z=b*s2+(hash(a,b*3)-.5),d=t3Dist(x,z),even=((a+b)&1)===0;if(d==='corn'||val3Hit(x,z))continue;
    const wood=LAYERS.dark(Math.round(x),Math.round(z)),wat=wetBy(x,z);if(!wat&&(!wood||x>160&&x<190&&z>-48&&z<-37)&&!(even&&h>.9))continue;   // (the ground draws its own grass, stones and leaves)
    const dr=fbm(x*.13+7,z*.13+21),an=s=>{if(SPR[s]&&val3Fits(x,z,.66,s==='reeds')&&val3Whole(s,x,z,s==='reeds')&&!val3Trunk(x,z,.75,.4))obj(s,x,z,{kind:'anim',grass:1,fps:1.4,ph:q*2});};
    const big=(s,kind,r,o)=>{if(!even||!SPR[s])return;for(const [u,v] of [[0,0],[.45,.1],[-.45,-.1],[.1,.45],[-.1,-.45]]){const X=x+u,Z=z+v;if(val3Hit(X,Z)||!val3Fits(X,Z,r,0,kind==='bush'?1.15:.8)||!val3Whole(s,X,Z)||val3Trunk(X,Z,r+1.2,.84))continue;val3Obj(s,X,Z,Object.assign({kind},o||{}));if(kind==='bush')circles.push({x:X,z:Z-.15,r:.5});return;}};
    if(wat){if(h<(val3Shoal(x,z)?.42:.012)){if(!V3DOCKS.some(([a,b])=>Math.abs(x-a)<1.6&&Math.abs(z-b)<2.6))an('reeds');}else if(h<.5)big(q<.5?'rock_0':'rock_1','deco2',.6);continue;}
    if(wood){if(d==='pine'||d==='rim'){if(h<.05)an('fern_green');else if(h<.074)big(val3Oak('juniper',x,z),'bush',.55);else if(h<.09)big('rock_1','deco2',.6);}
      else if(h<.09*(dr>.5?1.5:.5))an(q<.5?'fern':'fern_green');else if(h<.12&&dr>.45)big(val3Oak(['bush_green','bush_red','bush_gold','elder','sumac'][(q*5)|0],x,z),'bush',.55);else if(h<.134)big(['stump_oak','stump_maple','rock_1'][(q*3)|0],'deco2',.45);continue;}
    if(d==='ash'){if(h>.96)big(q<.6?'stump_oak':'rock_1','deco2',.45);continue;}if(d==='rot'){if(h>.94)big(q<.5?'mushroom_b':'stump_oak','deco2',.4);continue;}
    if(h>.988&&d!=='town')big(val3Oak(['bush_green','bush_red','bush_gold','sumac'][(q*4)|0],x,z),'bush',.55);else if(h>.978)big(q<.6?'rock_0':'rock_1','deco2',.6);}
  // the Deep Corn: taller than you, in rows, no two stalks alike
  if([[0,0],[W-1,0],[0,W-1],[W-1,W-1],[W/2,W/2]].some(([a,b])=>t3Dist(x0+a,z0+b)==='corn'))for(let x=x0+.4;x<x0+W;x+=.95)for(let z=z0+.35;z<z0+W;z+=.84){if(t3Dist(x,z)!=='corn'||t3Way(x+.8,z)||t3Way(x-.8,z)||val3Hit(x,z)||!val3Fits(x,z,.45))continue;const h=hash(x*31|0,z*37|0);if(h<.05)continue;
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
function val3Clr(x,z){const k=t3I(x,z);if(k<0||VAL3.nav[k])return false;const m=VAL3.memo||(VAL3.memo=new Uint8Array(T3.w*T3.h));if(!m[k])m[k]=t3Stop(Math.round(x),Math.round(z))?2:1;return m[k]===1;}
// the step from one pace to the next, east (s 0) or south (s 1): nothing stands in it, and it isn't over a ledge (both sides of a bank can be walked, and the bank itself can't)
function val3Pace(x,z,s){const k=t3I(x,z);if(k<0||VAL3.eg[k]&(s?2:1))return false;const m=VAL3.memo.e||(VAL3.memo.e=new Uint8Array(T3.w*T3.h)),b=s?4:1;if(!(m[k]&b)){m[k]|=b;for(const t of [.2,.35,.5,.65,.8])if(s?t3Stop(x,z+t):t3Stop(x+t,z)){m[k]|=b<<1;break;}}return !(m[k]&b<<1);}
function val3Spot(x,z){x=Math.round(x);z=Math.round(z);if(val3Clr(x,z))return [x,z];for(let r=1;r<9;r++)for(let b=-r;b<=r;b++)for(let a=-r;a<=r;a++)if(Math.max(Math.abs(a),Math.abs(b))===r&&val3Clr(x+a,z+(b)))return [x+a,z+b];return null;}
function val3Path(x,z,tx,tz,far){const s=val3Spot(x,z),e=val3Spot(tx,tz);if(!s||!e)return null;const M=far?84:26,x0=Math.max(T3.x0,Math.min(s[0],e[0])-M),x1=Math.min(T3.x0+T3.w-1,Math.max(s[0],e[0])+M),z0=Math.max(T3.z0,Math.min(s[1],e[1])-M),z1=Math.min(T3.z0+T3.h-1,Math.max(s[1],e[1])+M),W=x1-x0+1,Hh=z1-z0+1,N=W*Hh;
  const gs=new Float32Array(N).fill(1e9),from=new Int32Array(N).fill(-1),dir=new Int8Array(N).fill(-1),done=new Uint8Array(N),heap=[];
  const push=(k,f)=>{heap.push([f,k]);let i=heap.length-1;while(i>0){const p=(i-1)>>1;if(heap[p][0]<=heap[i][0])break;const t=heap[p];heap[p]=heap[i];heap[i]=t;i=p;}};
  const pop=()=>{const top=heap[0],last=heap.pop();if(heap.length){heap[0]=last;let i=0;for(;;){const l=i*2+1,r=l+1;let m=i;if(l<heap.length&&heap[l][0]<heap[m][0])m=l;if(r<heap.length&&heap[r][0]<heap[m][0])m=r;if(m===i)break;const t=heap[m];heap[m]=heap[i];heap[i]=t;i=m;}}return top[1];};
  const S0=(s[1]-z0)*W+s[0]-x0,E0=(e[1]-z0)*W+e[0]-x0,DX=[1,0,-1,0],DZ=[0,1,0,-1];gs[S0]=0;push(S0,0);let ok=false;
  while(heap.length){const k=pop();if(done[k])continue;done[k]=1;if(k===E0){ok=true;break;}const i=k%W,j=(k/W)|0;
    for(let d=0;d<4;d++){const a=i+DX[d],b=j+DZ[d];if(a<0||b<0||a>=W||b>=Hh)continue;const n=b*W+a;if(done[n]||!val3Clr(a+x0,b+z0))continue;if(!val3Pace(Math.min(i,a)+x0,Math.min(j,b)+z0,d&1))continue;const g=gs[k]+(t3Way(a+x0,b+z0)?1:2.4)+(dir[k]>=0&&dir[k]!==d?.8:0);if(g<gs[n]){gs[n]=g;from[n]=k;dir[n]=d;push(n,g+Math.abs(a+x0-e[0])+Math.abs(b+z0-e[1]));}}}
  if(!ok)return far?null:val3Path(x,z,tx,tz,1);const c=[];   // (first near at hand, then a wider look: the bridge may be well south of both ends)
  for(let k=E0;k!==-1;k=from[k])c.push([k%W+x0,((k/W)|0)+z0]);c.reverse();const o=[];for(let i=1;i<c.length;i++){const p=c[i-1],q=c[i],r=c[i+1];if(!r||(q[0]-p[0])*(r[1]-q[1])!==(q[1]-p[1])*(r[0]-q[0]))o.push(q.slice());}
  // the last run ends level with the spot itself, not on the whole pace behind it: nobody goes past, turns and comes back (at Caitlyn's truck that pace lies inside the truck)
  if(Math.hypot(tx-e[0],tz-e[1])<1.6){const q=o[o.length-1],p=o[o.length-2]||c[0];if(q){const a=q[0]===p[0]?1:0,t=[tx,tz],w=Math.sign(q[a]-p[a]);if((q[a]-t[a])*w>0&&(t[a]-p[a])*w>0)q[a]=t[a];if(Math.abs(t[1-a]-q[1-a])<.45&&Math.abs(q[a]-p[a])>=1&&(t[a]-q[a])*w>=0)o.pop();}o.push([tx,tz]);}return o.length?o:[[tx,tz]];}
// ---- the river has no bridge: until it's mended nobody goes to work, to market or home across it. Where somebody's day would take them over, they do the same thing on their own side.
// What the chapter itself asks for goes before this
const val3Over=(x,z)=>x>215&&x<290&&z>-25&&z<100,V3BANK={w:{square:'wk_square',fest:'wk_square',board:'wk_board',wk_ferry:'wk_river',rg_resdock:'wk_river',church:'wk_chapel',store:'wk_inn'},t:{wk_square:'square',wk_board:'board',wk_river:'river'}};
function val3Bank(n,w){const V=S.v3&&S.v3.val;if(!w||w==='home'||V&&(V.bridge|0)>=3)return w;const L=LIFE[n.def.id],h=L&&HOMES[L.home]&&HOMES[L.home].door;if(!h||h[0]>=600)return w;if(typeof cp3Want==='function'&&cp3Ch()>=2&&cp3Want(n)===w)return w;
  const at=k=>INDOOR[k]?INDOOR[k].door:PL[k],p=at(w),mine=val3Over(h[0],h[1]);if(!p||p[0]>=600||val3Over(p[0],p[1])===mine)return w;const o=V3BANK[mine?'w':'t'][w],q=o&&at(o);return q&&val3Over(q[0],q[1])===mine?o:mine?'wk_square':'home';}
function val3Walk(n,id,mark){if(typeof n==='string')n=npcById(n);const p=v3At(id,mark);if(!n||!p)return false;const r=val3Path(n.x,n.z,p.x,p.z);if(!r)return false;n.loc='out';n.vis=true;n.route=r;n.goingHome=false;n.waitT=60;return true;}
// ---------------------------------------------------------------- the change-over
// an old farm is never opened here: this valley starts its own, and says so on the title
if(V3.on){const _rs=readSave;readSave=function(){const d=_rs.apply(this,arguments);return d&&d.S&&d.S.v3?d:null;};
  if(typeof cloudFetch==='function'){const _cf=cloudFetch,t0=performance.now();cloudFetch=function(){return performance.now()-t0<4000?Promise.resolve(null):_cf.apply(this,arguments);};}   // (the account keeps the old farm: it isn't brought down over this one at the start)
  try{const b=$('begin');if(b&&localStorage.getItem(SAVE_KEY.replace(/\|v3$/,''))){const p=document.createElement('p');p.id='v3Old';p.textContent='Your old farm is safe, just as you left it. This is a new valley, so you start fresh here.';p.style.cssText='margin:10px auto 0;max-width:30em;font-size:15px;line-height:1.4;color:#d8c8a8;text-align:center';b.insertAdjacentElement('afterend',p);}}catch(e){}}
// what stood by an old front goes to the new one by the same step; anything else of the old valley has no place now
function val3To(x,z){for(const m of V3MOVE)if(Math.abs(x-m[0])<=m[4]&&z-m[1]>=-4.6&&z-m[1]<=2.6)return [x-m[0]+m[2],z-m[1]+m[3]];return null;}
const V3PL={square:[150,44,3],graves:[178.4,-39.2,1.1],dock:[126,60.2,.2],board:[143.4,38.9,.8],booth:[119.3,22.2,.4],store:[113.4,22.1,1],farmgate:[-4,6.4,.6],road_w:[62,27.6,1.2],bake:[141,48,.5],courtyard:[136.8,42.4,2],corn:[99,12,1.4],farmlane:[-4.8,1.6,.8],bridge:[207,29.4,.6],pen:[190.6,21.4,1],lane:[146,12,1.6],orchard:[74,78,5],orchard_gate:[62,70,1],
  treetop:[80,86,3],mill:[139,4.4,1.2],mill_step:[139,4,.6],river:[203,8,1],quarry:[36,-162,3],quarry_road:[66,-134,1],pump:[-147,30.6,.8],lake_dock:[187,112.4,.5],tithe:[139,4,1],hollow:[99,14,1],millroad:[44,56,3],wk_square:[240,37.2,3],wk_ferry:[188,112.6,.6],wk_river:[222,41,.8],wk_lane:[246,39,5],wk_woods:[262,46,2],wk_gardens:[236,54,2],wk_board:[236,36.4,.6],wk_road:[257,39,2],
  fest:[150,44,4.6],pond:[123,56.8,1.4],market:[141.6,41.8,.6],well_court:[150,39.8,1],trash:[141.95,21.45,.15],lap_a:[136,31,.4],lap_b:[166,31,.4],lap_c:[165.4,49.6,.4],lap_d:[136,49.6,.4],stall_shop:[141.8,40.4,.4],green_bench:[136.8,41.8,.4],farmporch:[1.7,-7.6,.4],farmfield:[-24,-26,1.6],
  rg_birches:[-150,-110,1],rg_greyfield:[256.4,.8,.8],rg_resdock:[187,112.4,.6],rg_marrow:[30,-232,1],rg_ridge:[216,-166,1.2],rg_fen:[238,-60,1],rg_county:[-244,18,1]};
// ---- the map in the menu: the new valley's roads, names and places; each district in its own colour, a dark line under every drop
function val3Map(){rgWeights=undefined;REGIONS.length=0;REGIONS.push(['HOLLOW ACRE',0,-20],['MARROW HOLLOW',146,56],['CHURCH HILL',170,-54],['THE DEEP CORN',84,-58],['ROUTE 9 WEST',-118,26],['THE COUNTY LINE',-252,6],['THE WEEPING BIRCHES',-170,-110],['THORNE’S QUARRY',46,-150],['PINE HEIGHTS',206,-182],['OLD MARROW',18,-258],
    ['THE FEN',240,-50],['WICKHAM CROSSING',240,20],['BLACK LAKE',226,186],['QUILL ORCHARD',74,72],['THE LOW FIELDS',58,218],['THE SINK',-84,226],['MARROW HALT',292,-82]);
  const by={};for(const h of HOUSES)by[h.e.spr]=h;const own={'Hollow Acre':[0,-9],'Route 9':[60,8],'The pond':[134,60],'The green':[146,42],'Graveyard':[178,-42],'The corn':[80,-20],'Ferry':[220,44]};for(let i=MAP_PLACES.length-1;i>=0;i--){const p=MAP_PLACES[i],h=by[MAP_PIN[p[0]]],o=own[p[0]];if(o){p[1]=o[0];p[2]=o[1];}else if(h){p[1]=h.x;p[2]=h.z;}else MAP_PLACES.splice(i,1);}
  MAP_PLACES.push(['Pine Rest Motel',-182,28],['Greyfield',258,-10],['Nan’s house',186,108],['The well',-8,-8]);const _ml=mapPlacesLive;mapPlacesLive=function(){_ml.apply(this,arguments);for(const p of MAP_PLACES)if(own[p[0]]){p[1]=own[p[0]][0];p[2]=own[p[0]][1];}};
  ROADS.length=0;for(const [k,P] of T3.ways){if(k==='rail'||k==='ferry')continue;const w=T3HW[k]*2*(k==='path'||k==='stair'?.8:1);for(let i=0;i+1<P.length;i++)ROADS.push([P[i][0],P[i][1],P[i+1][0],P[i+1][1],+w.toFixed(1)]);}
  ROADS.push=()=>ROADS.length;
  for(const n of ['low','west','westLow','despeck','mine']){const i=M6STEPS.findIndex(f=>f.name===n);if(i>=0)M6STEPS[i]=()=>true;}
  m6Transit=()=>({stops:[],stations:[],rails:[],veh:[]});
  fogEstimate=function(){try{const y=m6You();fogReveal(y.x,y.z,FOG.R);}catch(e){}fogReveal(0,-6,26);fogReveal(150,40,30);};
  const i=M6STEPS.findIndex(f=>f.name==='tint');if(i>=0)M6STEPS[i]=function tint(J){const c=document.createElement('canvas');c.width=T3.w;c.height=T3.h;const g=c.getContext('2d'),d=g.createImageData(T3.w,T3.h),C={};for(const [k,t] of Object.entries(T3TINT)){const m=Math.max(...t);C[k]=t.map(v=>Math.round(255*Math.pow(v/m,.8)*(m<1?m:1)));}
      for(let z=0;z<T3.h;z++)for(let x=0;x<T3.w;x++){const k=z*T3.w+x,n=T3.dn[T3.dis[k]],w=T3.way[k]||T3.wat[k],q=w?[255,255,255]:C[n]||C.valley,o=k*4,l=T3.lev[k],e=z>1&&(T3.lev[k-T3.w]>l||T3.lev[k-2*T3.w]>l)?.45:T3.lev[k-1]!==l||T3.lev[k+T3.w]!==l?.8:1,h=w?1:.86+l*.045;d.data[o]=q[0]*e*h;d.data[o+1]=q[1]*e*h;d.data[o+2]=q[2]*e*h;d.data[o+3]=255;}
      g.putImageData(d,0,0);const G=J.g,s=MAPX.s;G.save();G.globalCompositeOperation='multiply';G.imageSmoothingEnabled=false;G.beginPath();G.rect(MAPX.pad,MAPX.pad,J.D.FW,J.D.FH);G.clip();G.drawImage(c,m6BX(T3.x0-.5),m6BY(T3.z0-.5),T3.w*s,T3.h*s);G.restore();return true;};}
function val3Loop(){const V=val3St(),n=V.loops=(V.loops||0)+1;VAL3.lp=1;S.mode='trans';fade(1);setTimeout(()=>{const p=v3At('farm_lane','start');P.x=p.x+8.6;P.z=p.z-.3;P.dir='W';P.fx=-1;P.fz=0;P._t3x=undefined;camT.x=P.x;camT.z=P.z-.6;cam.x=P.x;cam.z=P.z-.6;val3Near(true);S.mode='play';fade(0);VAL3.lp=0;
    toast(n===1?'The road runs straight on. Then the sign comes up ahead: HOLLOW ACRE.':n===2?'The same crack in the road. The same sign.':'HOLLOW ACRE. Again.',3.4);v3Tell('loop',{n});},460);}
function val3Sweep(){const inside=x=>x>=600;
  const keep=(arr,fn)=>{const k=arr.filter(fn);arr.length=0;for(const q of k)arr.push(q);};
  keep(OBJ,o=>o.room||inside(o.x));keep(circles,c=>inside(c.x));keep(segs,s=>inside(Math.min(s.x1,s.x2)));keep(rects,q=>inside(q.x0));keep(lamps,l=>inside(l.x));keep(HOUSES,h=>h.e&&h.e.room);
  const kn=typeof TOWN_DOORS==='undefined'?[]:Object.keys(TOWN_DOORS).map(k=>tbDoor(k));   // (the old story's words at the doors)
  keep(interact,it=>{if(it.r===.9&&kn.some(q=>Math.abs(q[0]-it.x)<.01&&Math.abs(q[1]-it.z)<.01))return false;if(it.npc!==undefined||it.mush||it.cat||it.dyn||(it.x===0&&it.z===0)||it.v3)return true;if(it.x>=600)return true;const d=Object.getOwnPropertyDescriptor(it,'x');if(d&&d.get)return true;
    if(Math.abs(it.x-VAL3.old.well.x)<.1&&Math.abs(it.z-VAL3.old.well.z-.6)<.2){it.x=-8;it.z=-6.8;return true;}if(Math.abs(it.x-VAL3.old.bin.x)<.1&&Math.abs(it.z-VAL3.old.bin.z)<.2){it.x=-7.8;it.z=4.1;return true;}
    if(it===VAL3.door){it.z=doorPos.z;it.r=1.65;return true;}const p=val3To(it.x,it.z);if(!p||(it.x===-3.6))return false;let l='';try{l=String(it.label());}catch(e){}if(/^(Chop|Break|Mine|Pull|Pick up|Milestone|Look)/.test(l))return false;it.x=p[0];it.z=p[1];if(l==='Enter')it.r=Math.max(it.r,1.15);return true;});
  BLOCK.length=0;fenceDefs.length=0;crows.length=0;PORCH_DECKS.length=0;pageEnts.length=0;altars.length=0;if(typeof DOCKS!=='undefined')DOCKS.length=0;CGRID.dirty=true;}
// a porch lamp for each house: `porch_lamp` is where it hangs [x, z at the wall, px above the ground], `porch_stand` the clear spot to light it from. The store's and Agnes's are drawn into their
// own pictures; the post office has its lamp by the door and `side_lamp`/`side_stand` for the side door
function val3Porches(){const free=(x,z)=>{const p={x,z};collide(p,.32);return Math.hypot(p.x-x,p.z-z)<.02;};
  const at=(id,n,x,z,h,to)=>{const o={};o[n+'_lamp']=[x,z,h];let b=to||[x,z+.8];if(!free(...b))out:for(const dz of [.8,.6,1,1.25,1.5])for(const dx of [0,-.25,.25,-.5,.5,-.8,.8])if(free(x+dx,z+dz)){b=[x+dx,z+dz];break out;}o[n+'_stand']=b;v3Marks(id,o);};
  at('coyle_store','porch',115.03,19.62,75,PLACE_MARKS.coyle_store.porch1);at('post','porch',129,20.62,54);at('feed','porch',181.95,20.62,64);at('parsonage','porch',143.06,-30.6,46,[143.3,-29.6]);at('forge','porch',119.35,43.02,54);at('post','side',131.25,19.3,54,[131.85,19.6]);
  for(const [id,m,s] of [['sheriff','door',1],['garage','door',.62],['church','door',1.3],['pond','shop',1],['nell_yard','door',1],['school','door',1],['orchard','door',1],['quarry','hut',1],['mill','door',1],['della_house','door',1]]){const d=PLACE_MARKS[id][m];at(id,'porch',d[0]+s*.95,d[1]-.38,50);}}
// a house whose new picture has its own things painted before it (swap3.js) wants no pumpkins on its step
const val3Dressed=s=>typeof SWAP3!=='undefined'&&Object.keys(SWAP3).some(k=>k.split(' ').includes(s));
function val3Boot(){if(VAL3.built)return;if(typeof W79E!=='undefined')W79E.done=1;if(typeof w79CryptBuild==='function')w79CryptBuild=()=>false;const t0=performance.now();VAL3.trees=[];
  if(typeof LIGHTS!=='undefined'){}val3FestOld();val3Sweep();
  {const q=V3B.find(q=>q[0]==='v3_signalbox');if(q&&q[1]===290.6){q[1]=287.2;q[2]=-57.4;}}for(const [s,x,z,o] of V3B)building(s,x,z,val3Dressed(s)?Object.assign({},o,{porch:false}):o);val3Farm();val3Hill();val3Town();val3West();val3Wickham();val3Fens();val3Lake();val3Heights();val3Marrow();val3Rim();val3South();val3Wilds();val3Finds();val3Bushes();val3Gates();
  // doors, homes and the week's places, by the same steps
  for(const h of Object.values(HOMES)){const p=val3To(h.door[0],h.door[1]);if(p)h.door=p;}for(const J of Object.values(INDOOR)){const p=val3To(J.door[0],J.door[1]);if(p)J.door=p;}
  for(const R of Object.values(ROOMS))if(R.out&&R.out.x<600){const p=val3To(R.out.x,R.out.z);if(p)R.out={x:p[0],z:p[1]};}
  for(const k of Object.keys(PL)){const p=V3PL[k]||(k.startsWith('f2_')?[PL[k][0]+101.5,PL[k][1]+39.2,PL[k][2]]:null)||(q=>q&&[q[0],q[1],PL[k][2]])(val3To(PL[k][0],PL[k][1]))||V3PL.square;PL[k]=p.slice();}
  val3Fest();val3Quarry();
  for(const id of ['coyle_store','agnes_house']){const d=PLACE_MARKS[id].door,near=(x,z)=>Math.abs(x-d[0])<.3&&Math.abs(z-20.95)<.6;for(const R of Object.values(ROOMS))if(R.out&&near(R.out.x,R.out.z))R.out={x:d[0],z:d[1]+.25};for(const H of [HOMES,INDOOR])for(const h of Object.values(H))if(h.door&&near(...h.door))h.door=[d[0],d[1]];
    for(const it of interact)if(!it.v3&&it.x<600&&near(it.x,it.z)&&!Object.getOwnPropertyDescriptor(it,'x').get){it.z=d[1]-.1;it.r=Math.max(it.r,1.6);}}   // these two doors are up on the boards, and within reach from the steps
  Object.assign(PL.church,{0:PLACE_MARKS.church.step[0],1:PLACE_MARKS.church.step[1]});ROOMS.cabin.out={x:0,z:-9.95};if(HOMES.farm)HOMES.farm.door=[0,-9.95];if(PL.farmporch)PL.farmporch=[.7,-9.96,.2];
  for(const h of HOUSES)if(h.lit&&h.x<600)h.v3w=1;
  {const _w=wantFor;wantFor=function(n){let w=_w.apply(this,arguments);if(w==='tavern'||w==='rg_marrow'||w==='rg_fen')w='square';return val3Bank(n,w);};}
  if(INDOOR.tavern)INDOOR.tavern.door=[150,44];val3Iris();
  ALTAR_POS.length=0;val3Follow();autoCollide();val3Porches();val3Occ();val3Replant();val3Occ();val3Puddles();val3Chop(VAL3.trees);
  for(const [x,z] of [PLACE_MARKS.the_acre.crow1,PLACE_MARKS.the_acre.crow2,...['crow1','crow3','crow6','crow8','crow10'].map(k=>[PLACE_MARKS.churchyard[k][0],PLACE_MARKS.churchyard[k][1]+.03]),[-24,-27],[146.9,50.2]])crows.push({x,z,hx:x,hz:z,y:0,state:'perch',t:0,vx:0,vz:0});
  VAL3.built=true;chunks.clear();_litFeet=null;placeScarecrow(S.day);spawnMushrooms();camT.x=0;camT.z=-4;cam.x=0;cam.z=-4;val3Near(true);VAL3.ms=Math.round(performance.now()-t0);}
if(V3.on){
  // the rooms move out past the rim (today's start at x 300, where the new valley's east woods stand), and everything set in them with them
  for(const R of Object.values(ROOMS)){R.ox+=1000;if(R.out&&R.out.x>=290)R.out.x+=1000;}
  for(const it of interact){const d=Object.getOwnPropertyDescriptor(it,'x');if(d&&'value' in d&&it.x>=290)it.x+=1000;}
  // the old valley's outer lands, their stories and its milestones' journeys
  rl80Live=()=>[];t41Build=()=>{T41C.bus=null;T41C.train=null;};   // the old branch line ran where your gate is now
  rgAt=()=>null;for(const q of Object.values(RGP))if(q&&typeof q==='object'){if('x' in q)q.x=9000;if('z' in q)q.z=9000;}RGP.loopX=-1e9;RG_MILES.length=0;
  // Route 9 West: past the county line the road runs on, and there is your own gate (until the road lets you go: val3Open('road'))
  {const _u=update;update=function(dt){const r=_u.apply(this,arguments);if(!S.room&&S.mode==='play'&&!VAL3.lp&&P.x<-260&&P.x>-300&&P.z>-14&&P.z<60&&!((S.v3&&S.v3.val&&S.v3.val.open)||{}).road)val3Loop();return r;};}
  VAL3.door=interact.find(i=>i.x===doorPos.x&&i.z===doorPos.z);doorPos.z=-10.3;val3Art();
  houseExterior=function(){};noteDrawables=function(){};   // the farmhouse is its own new picture, with the note on its door
  for(const o of [B,OLDB,NEWB])for(const [k,v] of [['x0',-282],['x1',318],['z0',-309],['z1',330]])Object.defineProperty(o,k,{get:()=>v,set(){},enumerable:true,configurable:true});   // the old lands build late and stretch these: not here
  try{val3Map();}catch(e){console.error('v3 map',e);}val3Night();if(typeof t3Shade==='function')t3Shade();val3Words();val3Soil();val3Grave();
  // the house's shadow is the one drawn for it, by the sun or by night
  {const _cs=castShadow;let sil=null;castShadow=function(o,X,Y){if(o.shb&&!DX.sun){const [w,d]=o.shb;ctx2.fillStyle='rgba(10,12,16,.3)';ctx2.fillRect(Math.round(X)-w,Math.round(Y)-d,w*2+3,d+2);ctx2.fillRect(Math.round(X)-w+3,Math.round(Y)+2,w*2-3,1);return;}   // (a long thing on legs: a flat strip under it)
    if(o.shw!==undefined&&!DX.sun){if(o.shw){ctx2.fillStyle='rgba(8,16,6,.3)';ctx2.beginPath();ctx2.ellipse(X+o.shw*.3,Y+1,o.shw,o.shw*.24,0,0,Math.PI*2);ctx2.fill();}return;}if(!o.v3fh)return _cs.apply(this,arguments);if(o.v3fh!==1||DX.sun&&DX.sun.lamp)return;const m=SPR.v3_farmhouse_shadow,im=IMG[m.src];if(!im)return;if(!DX.sun){if(nightK<.9)drawSpr('v3_farmhouse_shadow',X,Y,null,null,0,{alpha:1-nightK});return;}
    if(!sil){sil=document.createElement('canvas');sil.width=m.fw;sil.height=m.fh;const g=sil.getContext('2d');g.drawImage(im,0,0);g.globalCompositeOperation='source-in';g.fillStyle='#0a1206';g.fillRect(0,0,m.fw,m.fh);g.globalCompositeOperation='source-over';for(let k=0;k<4;k++)g.drawImage(sil,0,0);}
    const g=DX.sg;g.setTransform(1,0,0,1,0,0);g.drawImage(sil,Math.round(X)-m.ax,Math.round(Y)-m.ay);};}
  VAL3.old={well:Object.assign({},wellPos),bin:Object.assign({},binPos)};
  // the farm's own spots, and the old valley's marks out of the way (they are looked at every frame by today's code)
  Object.assign(wellPos,{x:-8,z:-7.4});Object.assign(binPos,{x:-7.8,z:4});Object.assign(farmSignPos,{x:-2.2,z:4.4});Object.assign(squarePos,{x:150,z:42.6});Object.assign(boardPos,{x:143.4,z:37.8});
  for(const q of [pond,carPos,pumpPos,boothPos,crossPos,tsPos,fishSpot])Object.assign(q,{x:9000,z:9000});Object.assign(CORN,{x0:8990,x1:9010,z0:8990,z1:9010});for(const q of [typeof CREEK!=='undefined'?CREEK:[],typeof RIVER!=='undefined'?RIVER:[]])for(const p of q){p[0]=9000;p[1]=9000;}
  // the field: the plan's own size, behind the house
  FIELD.x0=-45;FIELD.z0=-35;FIELD.w=26;FIELD.h=12;tiles.length=0;for(let i=0;i<FIELD.w;i++)for(let j=0;j<FIELD.h;j++)tiles.push({i,j,x:FIELD.x0+i+.5,z:FIELD.z0+j+.5,tilled:false,crop:null});
  // paint the yards and the paved ground onto the grid
  t3Patch(-8.6,-9,8.4,-6.6,T3W.yard,.9);t3Patch(-9.4,-8.6,-6,-5.6,T3W.yard,.5);t3Patch(12.4,-11.4,16,-9.8,T3W.yard,.5);t3Patch(-20.6,-13,-13.4,-5,T3W.yard,.8);t3Patch(-45.4,-35.4,-18.6,-22.8,T3W.field,.4);
  t3Patch(139,36,161,49.4,T3W.cobble,.3);t3Patch(147.7,27.05,152.3,38,T3W.cobble,.12);t3Patch(146,33.4,154,38,T3W.cobble,.5);for(let z=28;z<=36;z++)for(let x=142;x<=153;x++){const k=t3I(x,z),w=T3.way[k];if(w===T3W.lane||w===T3W.path)T3.way[k]=0;}   // the setts run up to the footway; the old lane beside them is gone
  
  for(const [x0,x1] of [[98,194]])t3Patch(x0,20.4,x1,23,T3W.walk,0);{const q=T3.dis[t3I(112,24)];for(let z=12;z<=29;z++)for(let x=95;x<=102;x++)T3.dis[t3I(x,z)]=q;}   // the corn stops short of the street's end, and of Agnes's back yard
  t3Patch(80.4,30.3,99.4,32.4,T3W.gravel,.5);t3Patch(-154.6,29.1,-143.4,33.6,T3W.gravel,.5);t3Patch(188.3,14.6,193.8,20.3,T3W.yard,.3);t3Patch(118,42.6,128,45,T3W.yard,.6);t3Patch(157,64.8,168,67.6,T3W.yard,.7);t3Patch(110.6,56,119,58.4,T3W.yard,.6);t3Patch(123.8,56,128.4,58.4,T3W.yard,.4);t3Patch(173.4,52.8,183,56.4,T3W.yard,.8);t3Patch(188,15,194,20.4,T3W.yard,.5);
  t3Patch(140.6,-31.2,143.4,-29.4,T3W.path,.2);val3Trod();
  for(const P of [[[130,44],[127,50],[126,56]],[[126,56],[115,57.4]],[[166,46.6],[172,52],[178,54]],[[154,62.6],[158,66],[164,66]],[[146,8],[139,3.4]],[[146,8],[126,3.6]],[[126,3.6],[112,5.6],[99,5.4]],[[130,42],[127.4,45.2],[120.4,46.4],[118.8,56.6]],[[166,46.6],[173.6,46.6],[180,42.6],[188,41.6]]])t3Lay(P,T3W.path,.78);
  // the dock is planks over the pond
  for(let z=56;z<=62;z++)for(let x=125;x<=127;x++){const k=t3I(x,z);if(T3.wat[k]){T3.dry=T3.dry||new Uint8Array(T3.w*T3.h);T3.dry[k]=x===126?1:0;}}Object.assign(fishSpot,{x:126,z:61.6});
  // the old valley's own days and dangers have no place here: the story's parts tell the new ones
  BREAKS.length=0;MISSING.length=0;HABITS.length=0;for(const k of Object.keys(RGV_BY))delete RGV_BY[k];
  S.visitedTown=true;S.looped=true;S.cat='home';
  placeScarecrow=function(){scare.x=PLACE_MARKS.the_acre.post[0];scare.z=PLACE_MARKS.the_acre.post[1];};resetCat=function(){cat.vis=true;cat.x=138.2;cat.z=22.4;};
  spawnMushrooms=function(){let n=0;for(let i=0;i<4000&&n<mushrooms.length;i++){const x=lerp(-80,60,rand()),z=lerp(-80,60,rand());if(!T3.wood[Math.max(0,t3I(x,z))]||!t3Free(x,z,1))continue;Object.assign(mushrooms[n++],{x,z,taken:false});}};
  routeTo=function(x,z,tx,tz){if(x>=600||tx>=600)return [[tx,tz]];return val3Path(x,z,tx,tz)||[];};
  placeXY=function(key){const p=PL[key];if(!p)return null;for(let i=0;i<8;i++){const x=p[0]+(rand()*2-1)*p[2],z=p[1]+(rand()*2-1)*p[2]*.6;if(VAL3.nav&&val3Clr(x,z))return [x,z];}return [p[0],p[1]];};
  navPath=function(x,z,tx,tz){return val3Path(x,z,tx,tz);};navBuild=function(){NAV.g=NAV.g||new Uint8Array(1);NAV.comp=NAV.comp||new Int32Array(1);NAV.w=0;NAV.h=0;NAV.sig=navSig();};
  {const _pn=placeNPCs;placeNPCs=function(){const r=_pn.apply(this,arguments);if(!VAL3.built)val3Boot();
      // nobody stands in the road facing your farm any more: after dark they are at home
      if(S.hour>=20)for(const n of npcs){const L=LIFE[n.def.id];if(!L)continue;n.route=null;goInside(n);n.target='home';}return r;};}
  {const _rn=render;render=function(dt,now){try{val3Near();if(VAL3.church)VAL3.church.night=val3ChLit()?'v3_church_n':null;if(VAL3.store){const l=val3StLit()?'_lit':'';VAL3.store.spr='v3_store'+l;VAL3.posts.spr='v3_store_posts'+l;const a=!V3AG.on?'_out':val3Dark()?'_lit':'';VAL3.agnes.spr='v3_agnes'+a;VAL3.agPorch.spr='v3_agnes_porch'+a;VAL3.post.spr='v3_post'+(val3PostLit()?'_lit':'');val3SqSet();val3St2Set();}if(VAL3.heap){const st=S.v3&&S.v3.story;VAL3.heap.hide=!(st&&st.step==='funeral');}if(VAL3.fh)VAL3.fh[2].kind=P.z<VAL3_HOUSE.z-2.2?'bld':'prop';}catch(e){if(!VAL3.err){VAL3.err=1;console.error('valley',e);}}return _rn.apply(this,arguments);};}
  // the Deep Corn's edges are open to you; a few paces in, the rows turn you round and you come out where you went in (VAL3.cornOpen lets you
  // through). The woods on the rim do the same until the Company gate stands open (Old Marrow's ash is not the rim's)
  const shut=(x,z)=>{const k=t3I(x,z);if(k<0)return '';const d=T3.dn[T3.dis[k]];if(d==='corn')return VAL3.cornOpen||T3.way[k]?'':'corn';return T3.lev[k]===3&&(!T3.way[k]||T3.way[k]===T3W.rail)&&d!=='ash'&&!(x<-236&&z>-2&&z<32)&&!((S.v3&&S.v3.val&&S.v3.val.open)||{}).rim?'rim':'';};
  {const _u=update;update=function(dt){const r=_u.apply(this,arguments);if(S.room||S.mode!=='play'||VAL3.turn)return r;const x=P.x,z=P.z,k=shut(x,z);if(!k){VAL3.lx=x;VAL3.lz=z;return r;}const m=k==='corn'?6:4;
      if(VAL3.lx!==undefined&&Math.hypot(VAL3.lx-x,VAL3.lz-z)<16&&[[m,0],[-m,0],[0,m],[0,-m]].every(([a,b])=>shut(x+a,z+b)===k)){VAL3.turn=1;S.mode='trans';fade(1);setTimeout(()=>{const dx=VAL3.lx-x,dz=VAL3.lz-z,d=Math.hypot(dx,dz)||1;P.x=VAL3.lx;P.z=VAL3.lz;P.fx=dx/d;P.fz=dz/d;P.dir=dirOf(dx,dz);S.mode='play';VAL3.turn=0;fade(0);
        toast(k==='corn'?'The rows turn you round. You come out where you went in.':'The woods close in. You come out where you went in.',3);},520);}return r;};}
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
function val3Settle(){val3Gates();S.visitedTown=true;S.looped=true;if(S.cat==='lost')S.cat='home';camT.x=P.x;camT.z=P.z-.6;cam.x=camT.x;cam.z=camT.z;}
function val3New(){const v=v3S();v.val={v:1,cut:{}};S.foundCabin=true;S.hour=9.7;const p=v3At('churchyard','start');P.x=p.x;P.z=p.z;P.dir='E';P.fx=1;P.fz=0;P.clip='idle';val3Settle();placeNPCs();$('toast').classList.remove('show');fade(0);v3Tell('newgame',{});}
