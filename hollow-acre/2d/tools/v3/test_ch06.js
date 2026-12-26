/* Chapter 6, "Black Lake", played by a robot that knows only what the goal line and its marker say (docs/script/CH06.md, CH06.q.json; the robot
   and its flags are in play3.js).   node test_ch06.js <url> [main] [--mobile] [--shots <dir>] [--v] [--keep <dir>] [--from <n>] [--to <n>] [--quick] [--reload]
   The flax and the fish are put in the bag: cutting grass and fishing have tests of their own. The rope is made at the bench by hand. */
const done=q=>`!!cp3S().done.${q}`,give=o=>`(()=>{const o=${JSON.stringify(o)};for(const k in o)if(bn3InBag(k)<o[k])sto3Give(k,o[k]-bn3InBag(k));syncSlots();renderHotbar();return 1;})()`;
require('./play3.js')(6,{day:38,dawn:"S.energy=S.energyMax",
  hands:{
    'ch6_rope:0':async H=>{const e=await H.make('work','rope');H.ok(!e,'a coil of rope, made at Grandpa’s workbench',e);},
    'ch6_loft:0':async H=>{await H.pg.J(give({'P:fish':3}));}},
  legs:[
    ['Otto, at the pond, about Grandpa and the lake',done('ch6_page'),200],
    ['Nan, at her boathouse',done('ch6_nan'),240],
    ['a rope made, and spliced with Nan',done('ch6_rope'),400,{do:async H=>{await H.pg.J(give({'I:fiber':9}));return '';}}],
    ['a glass for the lamp: ash, sand, and the bellows held steady',done('ch6_glass'),400],
    ['three fish, and supper in the loft',done('ch6_loft'),300],
    ['two foot of water out of Black Lake',done('ch6_dam'),300],
    ['rowed out, as far as the spire',done('ch6_row_out'),300],
    ['good evening to them, and up with the line',done('ch6_spire'),240],
    ['home, to a lamp held high',done('ch6_row_home'),200],
    ['the tin, at Nan’s, with Otto',done('ch6_tin'),240],
    ['Everett reads it, page six goes with the diary, and chapter 7','cp3Ch()===7',300]]});
