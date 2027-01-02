/* Chapter 4, "The Missing Board", played by a robot that knows only what the goal line and its marker say (docs/script/CH04.md, CH04.q.json; the robot
   and its flags are in play3.js).   node test_ch04.js <url> [main] [--mobile] [--shots <dir>] [--v] [--keep <dir>] [--from <n>] [--to <n>] [--quick] [--reload]
   What the field and the quarry give is put in the bag. Shipping it, building the forge, making and setting down are done by hand. */
const done=q=>`!!cp3S().done.${q}`,give=o=>`(()=>{const o=${JSON.stringify(o)};for(const k in o)if(bn3InBag(k)<o[k])sto3Give(k,o[k]-bn3InBag(k));syncSlots();renderHotbar();return 1;})()`;
const forge=async H=>{const pg=H.pg;if(await pg.J("!!(S.benches&&S.benches.furnace)"))return '';await pg.J(give({'I:stone':25,'I:plank':10}));let e=await H.make('work','furnace');if(e)return 'the forge: '+e;const at=await pg.J("(()=>{const p=st3At('farm_yard','view');return [p.x,p.z];})()");e=await H.set('K:furnace',at[0]+1,at[1]+1);return e||(await pg.J("S.benches.furnace?'':'the forge isn’t standing'"));};
// the first lump of copper is dug where the goal line says; the rest is put in the bag
const bars=async H=>{const pg=H.pg;if(await pg.J('bn3InBag("I:copper_bar")>=3'))return '';const e=await forge(H);if(e)return e;await pg.J(give({'I:copper':9,'I:coal':3}));const e2=await H.make('furnace','cb',3);if(e2)return e2;await H.collect('furnace');const n=await pg.J('[bn3InBag("I:copper_bar"),bn3InBag("I:copper"),bn3InBag("I:coal")]');return n[0]>=3?'':'three times at the forge, and in the bag: bars, ore, coal '+n;};
require('./play3.js')(4,{day:14,
  dawn:"for(let i=0;i<30;i++)S.basket.push({kind:'turnip',value:12});syncSlots();S.energy=S.energyMax",
  hands:{
    'The seam':async H=>{if(!await H.pg.J('bn3InBag("I:copper")||bn3InBag("I:copper_bar")>=3'))return false;H.ok(true,'copper, dug where the goal line says it is');const e=await bars(H);if(!H.ok(!e,'three copper bars, as the goal line says to',e))throw new Error(e);},
    // three copper bars: the errand waits in the book till you have them
    ch4_posts_and_bells:async(H,s)=>{const pg=H.pg;let e=await forge(H);if(!e&&/:0$/.test(s.q)){await pg.J(give({'I:plank':6,'I:iron_bar':2,'I:lamp_oil':1}));e=await H.make('furnace','post');if(!e){const p=await pg.J("(()=>{const p=st3At('farm_yard','view');return [p.x+2,p.z+2.5];})()");e=await H.set('N:post',p[0],p[1]);}}
      else if(!e){await pg.J(give({'I:copper_bar':2}));e=await H.make('furnace','chimes');if(!e){const p=await pg.J("(()=>{const p=st3At('farm_yard','view');return [p.x-3,p.z+3];})()");e=await H.set('N:chimes',p[0],p[1]);}}H.ok(!e,'made at the forge and set down: '+s.q,e);}},
  parts:{
    dance:H=>H.side('ch4_lantern_dance',21,15.8,{t:'the Lantern Dance: a lantern on the water, somebody asked, and home'}),
    fair:H=>H.side('ch4_fair',28,8.8,{t:'the Hollow Fair: three rings, three stones, the bell, and Nell’s tin crow'})},
  legs:[
    ['the first crops go in the bin, and Caitlyn’s at the gate with the chalk at fifty',done('ch4_fifty')+"||S.shipped>=100",200],
    ['the forge is built at Grandpa’s workbench, and three copper bars melted in it','bn3InBag("I:copper_bar")>=3||'+done('ch4_lamp_brass'),60,{do:bars}],
    ['a hundred and fifty, and a card for her corkboard',done('ch4_big_harvest'),300],
    ['the board: the card up, the notices down and back in their holes, and ten names',done('ch4_board'),240],
    ['three stones in the churchyard, and Silas about the grass',done('ch4_box'),240],
    ['Tuck digs, the board comes up, and the diary’s read',done('ch4_floorboard'),200],
    ['the dream in the corn',done('ch4_the_corn'),200],
    ['Agnes’s room: the curtain down, and folded, and the clean one up',done('ch4_agnes_hooks'),240],
    ['Hale, in the church, till eight',done('ch4_hale'),240],
    ['the bell, at three in the morning',done('ch4_bell'),200],
    ['a white sheet on the board, three corners turned down, and chapter 5','cp3Ch()===5',240]]});
