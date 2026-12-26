/* Chapter 8, "Marrow Halt", played by a robot that knows only what the goal line and its marker say (docs/script/CH08.md, CH08.q.json; the robot
   and its flags are in play3.js).   node test_ch08.js <url> [main] [--mobile] [--shots <dir>] [--v] [--keep <dir>] [--from <n>] [--to <n>] [--quick] [--reload]
   It begins on the morning after chapter 7 ended (ch8_eleven waits for it). The lamp oil is put in the bag. Everything else is done by hand. */
const done=q=>`!!cp3S().done.${q}`,give=o=>`(()=>{const o=${JSON.stringify(o)};for(const k in o)if(bn3InBag(k)<o[k])sto3Give(k,o[k]-bn3InBag(k));syncSlots();renderHotbar();return 1;})()`,bag=o=>async H=>{await H.pg.J(give(o));return '';};
const past="for(const c in CP3.D)if(+c<8)for(const q of CP3.D[c].q){cp3S().done[q.id]=cp3S().done[q.id]||2;delete cp3S().q[q.id];}";   // no old errands on the way: this is about the chapter
require('./play3.js')(8,{day:52,dawn:"S.energy=S.energyMax",given:past+"const T=setInterval(()=>{const f=cp3S().f;if(f['@ch8']){f['@ch8']=S.day-1;clearInterval(T);}},50)",
  legs:[
    ['Everett’s eleven, and June',done('ch8_eleven'),240],
    ['Dunn, his father’s door, and the Company’s gate oiled',done('ch8_four_times'),400],
    ['the Halt: the platform, the book, and the signal',done('ch8_the_halt'),300],
    ['the lever freed with Hollis',done('ch8_lever'),300,{do:bag({'I:lamp_oil':6})}],
    ['the red glass out of the church window',done('ch8_red_glass'),300],
    ['the ticket shown to Dr Ashby',done('ch8_bearer'),240],
    ['a heap of things on the step',done('ch8_things'),200],
    ['Caitlyn’s told',done('ch8_every_evening'),240],
    ['the lamp, the share, and a look at the hill',done('ch8_last_round'),300,{do:bag({'I:lamp_oil':6})}],
    ['the platform lit, the red glass in, and two beats answered',done('ch8_the_wait'),500],
    ['two o’clock, the train stands, and chapter 9','cp3Ch()===9',300]]});
