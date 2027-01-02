/* Chapter 5, "Wickham Crossing", played by a robot that knows only what the goal line and its marker say (docs/script/CH05.md, CH05.q.json; the robot
   and its flags are in play3.js).   node test_ch05.js <url> [main] [--mobile] [--shots <dir>] [--v] [--keep <dir>] [--from <n>] [--to <n>] [--quick] [--reload]
   The planks and the iron bars are put in the bag: sawing and smelting are test_ch04's. Everything else is done by hand. */
const done=q=>`!!cp3S().done.${q}`,past=(q,i)=>`(${done(q)}||((cp3S().q.${q}||{}).i|0)>=${i})`,give=o=>`(()=>{const o=${JSON.stringify(o)};for(const k in o)if(bn3InBag(k)<o[k])sto3Give(k,o[k]-bn3InBag(k));syncSlots();renderHotbar();return 1;})()`;
const bag=o=>async H=>{await H.pg.J(give(o));return '';};
require('./play3.js')(5,{day:31,dawn:"S.energy=S.energyMax",
  legs:[
    ['Nell, about a bridge',done('ch5_page'),150],
    ['two pines, thirty planks, four iron bars, and Hollis’s truck',done('ch5_beam'),300,{do:bag({'I:plank':40,'I:iron_bar':4})}],
    ['the beams over, the spikes in, and the planks laid but one',done('ch5_bridge'),400],
    ['Caitlyn’s box off the step, and the last plank',done('ch5_welcome'),240],
    ['the inn: Tess has her box, and the lamps are done with her, ferry stage last',done('ch5_inn'),300],
    ['a cough, and a door shut politely',past('ch5_polite_door',4),300],
    ['ten, eleven and twelve, in Quinn’s chapel',done('ch5_ring'),300],
    ['Dr Ashby, with the cough still on you',done('ch5_polite_door'),240],
    ['eight planks to Moss, and the boardwalk mended',done('ch5_boardwalk'),240,{do:bag({'I:plank':8})}],
    ['Greyfield: the door wedged, the rooms, and the Company’s book',done('ch5_greyfield'),300],
    ['out by the cellar, on Quinn’s bell',done('ch5_cellar'),240],
    ['Everett reads the book, it goes with Grandpa’s, and chapter 6','cp3Ch()===6',300]]});
