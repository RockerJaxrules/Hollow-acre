/* ================= the rebuild's own words for the things today's game lets you look at (?v3=1; docs/V3_BUILD.md). The old story hung a child's
   shoe or a child's name on a good many doors, shelves and stones; the new one doesn't, so where the rebuild still has the door, it says something
   else. Words only, and only with V3.on: without it this file does nothing, and today's game keeps every line it has. Last in V3FILES.
   W3.look    [what to change, new words]: the thing the words live in is changed once, here
   W3.said    [how the old line begins, new words]: lines written inside a button, changed as they're shown ('' says nothing)
   W3.miss    any of those that no longer finds its line (an old line was moved or reworded): tools/v3/test_words.js fails on it ================= */
const W3={miss:[],n:0};
if(V3.on){
  const look=(name,get,key,txt)=>{let o;try{o=get();}catch(e){}if(!o||o[key]===undefined){W3.miss.push(name);return;}o[key]=txt;W3.n++;};
  const back=(k,txt)=>look('home_'+k,()=>BACKS['home_'+k].look,2,txt),room=(k,i,txt)=>look(k+' '+i,()=>RG_ROOMS[k].looks[i],2,txt),door=(k,w,txt)=>look('door '+k,()=>TOWN_DOORS[k],w,txt);
  // ---- where people sleep, and what they keep there (homes3.js)
  back('agnes','A narrow bed, made this morning. A pair of school shoes, polished. The window’s been cleaned on both sides.');
  back('hale','Hymn sheets on every surface, Ida’s, pencilled all over. On one of them she’s written: too slow. Under it, in his writing: No.');
  back('dunn','A drawer marked WRITE UP. It doesn’t shut. On the wall, a map with four roads out of the valley, and a line through each.');
  back('cora','Report cards in neat stacks, a stack a year. The oldest is forty years old and says: Talks too much. It’s her own.');
  back('june','A box of letters with nowhere to go. She’s sorted them by handwriting. On the lid it says: SOON.');
  back('otto','A photograph pinned under the nets. Two young men in a rowboat, one holding up a very small fish. On the back: Nils says it was bigger.');
  back('silas','Measuring tapes on hooks, a great many. There’s no wear on any of them. He can tell by looking.');
  back('quill','Bram’s drawings, all done from the tops of trees: roofs, roads, washing. He’s put you in. You’re a circle with feet.');
  back('fenn','Della’s births books fill the shelf, one for every ten years. Seven pounds four. Loud. She’s written ‘loud’ a good deal.');
  back('thorne','The quarry’s ledgers, shelf on shelf. One’s been pushed in less far than the others. There’s no dust on top of it.');
  back('vale','Paper patterns, pinned to the wall in order of size. A drawer of thread in every colour. The black’s nearly gone.');
  back('kerrigan','Two beds. Moss’s is a heap. Ada’s is made, corners tucked, a blanket folded square at the foot. Somebody taught her that.');
  back('pike','Finn’s windowsill is lined with river stones, painted with faces. One of them’s you. You look cross.');
  look('back door ashby',()=>HOME_BACKDOOR,'ashby','Locked. There’s a card on it that says KNOCK. Somebody else has written: WHY.');
  look('back door ward',()=>HOME_BACKDOOR,'ward','The schoolroom store. It smells of chalk and apples.');
  // ---- the places out of town (rgrooms.js). Greyfield is the Company's house for grown strangers, and always was
  room('rg_office',0,'The register. Page after page of one-night stays. There’s a column for ‘Reason for leaving’. Nobody’s ever filled it in.');
  room('rg_room6',0,'The bed’s been stripped to the ticking, and the ticking’s been scrubbed until the stripes came off.');
  room('rg_dorm',0,'A bed, made, corners tucked. A folded blanket and a tin mug. Nobody’s slept in it for a long time. Nobody’s let it get dusty.');
  room('rg_dorm',1,'A board, wiped clean. The same thing’s been chalked on it so many times that you can still read it. Cake on the night.');
  room('rg_dorm',2,'A cradle and a rocking horse, never unpacked, still tied with string. The label says: Sent in error. We regret no children can be accommodated.');
  room('rg_hut',0,'Jars of fen water on the shelf, each labelled with a year. There’s a frog in one. The frog’s fine.');
  room('rg_hut',1,'A trapper’s diary. It’s weather, mostly. One page says: Lamps on the boards again. The rest of that page is empty.');
  room('rg_ranger',0,'The fire-danger dial’s rusted at LOW. Somebody’s pencilled a date beside it for every light they saw on the ridge. They’re all in October.');
  room('rg_ranger',1,'A two-way radio, still on, still hissing. Every few minutes a man reads out the weather. It’s always the weather for the thirty-first.');
  // ---- the doors in town, and the green (newtown.js)
  door('pell','day','Boarded up. Somebody still sweeps the step.');
  door('pell','night','Boarded up. It’s dark. The step’s been swept again.');
  door('oakes','day','Mrs. Oakes, through the letterbox: “We’re not taking callers. Not this month.” Then, quieter: “Have you got a lamp? Good.”');
  door('gale','day','Three bicycles, rusted into the lawn. A curtain moves. “It’s only that one from the farm,” somebody says.');
  door('hall','day','Chained shut. A notice on the door: TOWN MEETING, POSTPONED. It’s been postponed so often that there’s no room left for the date.');
  door('school','night','The schoolroom’s dark. The chalk’s in its tray. The chairs are up on the desks.');
  look('the memorial',()=>GREEN_LOOKS.find(g=>g.name==='The memorial'),'text','A plain stone on the green. There’s nothing carved on it. Somebody’s left a jam jar of asters.');
  look('the bandstand',()=>GREEN_LOOKS.find(g=>g.name==='The bandstand'),'text','Somebody’s chalked a hopscotch on the bandstand. It goes up to ten. You could do it in six.');
  // ---- the fair (fest324.js): the white hen is what you mustn't hit; and a card of Ada's
  look('the crow shoot’s rule',()=>F2_OPEN.fair,'h',(()=>{try{return F2_OPEN.fair.h.split('don’t hit the little girl').join('don’t hit the white hen');}catch(e){return '';}})());
  look('a card of Ada’s',()=>F2_FORT[3],0,'The Hare');
  look('what the card says',()=>F2_READ,3,'“A light in the corn. Don’t follow it. If it calls you by your name, it isn’t anybody you know.”');
  // ---- a voice from the dark is never a child's, and never calls one (mind.js)
  if(typeof MIMIC==='object'&&MIMIC.tobias){delete MIMIC.tobias;W3.n++;}else W3.miss.push('voice tobias');
  look('voice agnes',()=>MIMIC,'agnes','Is that you? I’ve got the kettle on. Come back to the house.');
  look('voice hale',()=>MIMIC,'hale','Is that you? The bell. I need your help with the bell. This way.');
  // ---- the Count, a thing left by each of thirty-four drawn children, is not in this story: none of them are put out (rgcount.js)
  if(typeof RGC==='object'&&RGC.length){RGC.length=0;W3.n++;}else W3.miss.push('the Count');
  // and what the old nights put in the Fen, at Greyfield and in the birches doesn't come (rgnight.js: each comes once a night, so tonight's has been)
  {const _r=rgnTick;rgnTick=function(){const n=S.rgNight;if(n)n.fen=n.grey=n.birch=S.day;return _r.apply(this,arguments);};}
  // the Lantern Float (rgfest.js, the 24th): lanterns on the water for whoever the valley took, with everybody's children out at dusk. Not here
  if(FESTS[24]&&FESTS[24].k==='float'){delete FESTS[24];W3.n++;}else W3.miss.push('the Lantern Float');
  // ---- lines written inside a button
  W3.said=[
    ['The sheriff’s old cruiser, up on blocks.','The sheriff’s old cruiser, up on blocks. There’s a road map on the seat. It’s been folded wrong four times.'],
    ['Knocking. Low on the door','Knocking. Three, and then it waits.'],
    ['Boarded. Through a gap: a child’s bedroom','Boarded. Through a gap: a table, two chairs, a calendar that stops at October.'],
    ['Under the stone, a child’s milk tooth','Under the stone, a smaller stone.'],
    ['It stops moving. It was wearing','It stops moving.'],
    ['You drag the wardrobe forward','You drag the wardrobe forward from the wall. Behind it, nailed up edge to edge: drawings, from everybody she’s ever taught. Most of them are horses.'],
    ['The drawings. The newest is still damp','The drawings. Still mostly horses.'],
    ['A child’s shoe, buckled','A boot, in the reeds. It’s not a pair.'],
    ['The boards come off with a sound like','The boards come off with a sound like someone breathing out. Inside it’s only a house: dust, a calendar, a kettle.'],
    // the rooms behind the shops, and under the town: the drawing, the jars and the share were the old story's
    ['Danny’s drawings, kept flat','Drawings of shop fronts, kept flat under the blotter. Every one has a bell over the door.'],
    ['Photographs of Wes','Photographs of Wes, from the year he started at the garage: Wes with grease to the elbows, Wes asleep under a truck. Under the last one, in square capitals: BORROWED MY GOOD SPANNER.'],
    ['A jar on the shelf full of nails','A jar on the shelf, full of bent nails. The tag round the lid says: STRAIGHTEN.'],
    ['Under a sheet, a long pine box','Under a sheet, a long pine box, beautifully made. It’s for blankets. She’s written BLANKETS on it, twice.'],
    ['A ledger of every animal Ezra','A ledger of every animal Ezra’s kept: forty years of names, in pencil. There’ve been eleven hens called Margaret.'],
    ['A 1979 calendar','A 1979 calendar from the Lusk Oil Company. Nobody’s turned the page. He says he likes the truck.'],
    ['The old guest book. Every October','The old guest book. Nobody’s signed it for years. The pen’s been filled this morning.'],
    ['A suitcase under Vera’s bed','A suitcase under Vera’s bed, packed and strapped shut. On top, a bus timetable, forty years old. She’s learned it.'],
    ['A LOST poster, faded','A LOST poster, faded to cream. It’s for an umbrella.'],
    ['A cradle, finished and oiled','A cradle, finished and oiled, with a SOLD tag on it. It’s for a baby in Wickham. Nell’s sanded it twice.'],
    ['Photographs of every regular','Photographs of every regular since 1890, nailed up behind the bar. They’re all laughing at whoever held the camera.'],
    ['The kitchen cabinet is full','The kitchen cabinet is full to the top with tins. Every one of them’s sardines.'],
    ['An altar of Ruth’s things','A white cloth, with a hairbrush on it, and flowers in a jar. They’re today’s.'],
    ['Jars, floor to ceiling, each labelled','Jars, floor to ceiling, each labelled in Ida’s round hand. Plum. Plum. Plum. Damson. Plum.'],
    ['The town’s real records','The town’s records. It’s drains, mostly. Every page has been stamped by somebody who enjoyed it.'],
    ['The platform scale the share','A platform scale. It’s out by half a pound. Somebody’s chalked that on the side.'],
    ['Nine names, cut deep. A tenth','A black stone, half as tall again as you, and narrow at the top. The letters want a better light than this.'],
    ['A hearthstone, swept clean. Every other','The biggest hearth of the nine. Somebody’s swept it.'],
    ['Tallies scratched along the stone','Tallies scratched along the stone, five and five and five. Lamps, by the look of it: carried in full, carried out empty.'],
    ['A jar for every year','A shelf of jars, all of them washed, all of them empty.'],
    ['Chained since the vote','Chained shut. TOWN MEETING, POSTPONED. Through the gap there are rows of chairs facing a stage, every one of them dusted.'],
    ['Plans for mending the town','Plans for mending the town, pinned up and gone yellow. Somebody’s written along the bottom: one thing at a time.'],
    ['Three small stones with no names','Three flat stones, set in a row to sit on. Somebody’s left flowers on the middle one.']];
  const said=m=>{if(typeof m==='string')for(const q of W3.said)if(m.startsWith(q[0]))return q[1];return m;};
  W3.say=said;
  {const _t=toast;toast=W3.toast=function(m){const s=said(m);if(s==='')return;if(s!==m)arguments[0]=s;return _t.apply(this,arguments);};}
  {const _l=addLore;addLore=function(m){const s=said(m);if(s==='')return;return _l.call(this,s);};}
}
v3Part('words3');
