/* Chapter 9, the No. 9, played by a robot that knows only what the goal line and its marker say (docs/script/CH09.md, CH09.q.json; the robot
   and its flags are in play3.js).   node test_ch09.js <url> [main] [--mobile] [--shots <dir>] [--v] [--keep <dir>] [--from <n>] [--to <n>] [--quick] [--reload]
   It walks the train from car to car by the doors. At night it doesn't know it should look behind it, so it's caught as somebody careless would be: no
   night can be lost for good, and the chapter must come to its end all the same. */
const done=q=>`!!cp3S().done.${q}`;
const past="for(const c in CP3.D)if(+c<9)for(const q of CP3.D[c].q){cp3S().done[q.id]=cp3S().done[q.id]||2;delete cp3S().q[q.id];}";   // no old errands on the way: this is about the chapter
require('./play3.js')(9,{day:56,dawn:"S.energy=S.energyMax",given:past,
  legs:[
    ['berth 197',done('ch9_aboard'),240],
    ['the first day: roll call, Gedge’s tea, the cars',done('ch9_first_day'),400],
    ['the first night: three lamps',done('ch9_night_1'),300],
    ['the second day, behind Hester’s trolley',done('ch9_second_day'),400],
    ['the second night: three knocks',done('ch9_night_2'),300],
    ['the mail',done('ch9_mail'),300],
    ['the third night: past it, in the tunnel',done('ch9_night_3'),400],
    ['the fourth day',done('ch9_slower'),300],
    ['the fourth night: Horace, to the back of the train',done('ch9_night_4'),400],
    ['one trunk over',done('ch9_one_over'),300],
    ['the fifth night: ahead of the punch',done('ch9_night_5'),500],
    ['the last night: corn',done('ch9_night_6'),400],
    ['off, at Marrow Halt, and chapter 10','cp3Ch()===10',300]]});
