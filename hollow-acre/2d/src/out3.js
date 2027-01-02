/* ================= the rebuild (?v3=1): what is taken out of the new game (docs/OLD_SYSTEMS.md, the lines that say "remove"). The old plot's own list
   is old3.js; here go the systems. The old game keeps all of it. One block a thing, each with what a player would have met:
   - THE HIRED HANDS (hands333.js, handshed.js, empire.js): nobody is hired, paid or seen in the fields; the
     seed box by the field is gone. A farm that comes in with hands has none from then on. The friends' cabins on
     Homestead Lane are another thing (fhouse.js, mpcabin.js) and stay.
   - FIGHTING (decision 125; benches.js, shops.js, econ.js, skillrecipes.js): nothing is for hitting. The sickle and the machete stay at the forge as tools for the
     field's weeds (field3.js). The coats stay at the sewing table as clothes, without a number. The club and the mail shirt are
     gone, Gideon sells no coats, no recipe waits for a "combat" level, and nothing walks the old mine's floors.
   - SHARES, THE BANK, SHOP BRANCHES AND THEIR STAFF (bizx.js, bizgrow.js, bizwar.js, stores330.js, empire.js): the land office sells deeds and nothing else;
     no ledger, no farm book, no mortgage, and no debt or share works on overnight. To bring one back, take its line out below.
   - THE SQUARE'S PIGEONS (ambient.js), little grey boxes: none until the creatures' artist has drawn birds. Then SPR.pigeon3 is there and they may come back.
   - THE OLD GAMES (decisions 110 and 162; docs/MINIGAMES_V3.md): fest324.js, fest324g.js, festival.js. Nothing of the old fair, market or weigh-in can be
     played: no ring toss, crow shoot, bell, apple bobbing, carving table, judging or card reading, no tickets and no prize booth. Whoever you ask at the
     dance dances with you, without the rhythm game. The market's stall stays. The making games at the benches went out in bench3.js (BN3_PLAY says which
     stayed). The car, the signal lever and the flag lamp belong to the old plot and can't be reached (vs01.js, old3.js).
   ================= */
const OUT3={hands:0,box:0,games:0};
if(V3.on){
  {const _e=EMP;EMP=function(){const E=_e.apply(this,arguments);if(E.hands.length){OUT3.hands+=E.hands.length;E.hands.length=0;}if(E.h33&&E.h33.routes)E.h33.routes={};if(E.work)E.work=null;return E;};}
  empOpen=()=>{};   // (the farm book: hands, bank, town fund. The tractor is Hollis's)
  {const _b=buildWorld;buildWorld=function(){const r=_b.apply(this,arguments);for(let i=OBJ.length;i--;)if(OBJ[i].handbox){const o=OBJ[i];OBJ.splice(i,1);OUT3.box++;
      for(let k=rects.length;k--;){const q=rects[k];if(Math.abs((q.x0+q.x1)/2-o.x)<.01&&Math.abs(q.z1-o.z)<.01&&Math.abs(q.x1-q.x0-.9)<.01)rects.splice(k,1);}}
    for(let i=interact.length;i--;)if(/handBoxOpen/.test(String(interact[i].act)))interact.splice(i,1);return r;};}
  {const _f=ambFlock;ambFlock=function(arr,n,cx,cz,rx,rz,kind){if(kind==='pigeon'&&!SPR.pigeon3){arr.length=0;return;}return _f.apply(this,arguments);};}
  // ---- fighting
  for(const k of ['jacket','coat','mail','hidecoat'])if(ARMORS[k]){ARMORS[k][1]=0;ARMORS[k][2]=0;}
  for(const k of Object.keys(RECIPE_LV))if(RECIPE_LV[k][0]==='combat')delete RECIPE_LV[k];
  const blade={sickle:'A swing takes the weeds beside it too.',machete:'A long swing: it clears the weeds all round you.'},
    coat={jacket:'Waxed canvas, and it keeps the rain off.',coat:'Heavy and lined, with copper rivets at the pockets.',hidecoat:'A long coat cut from your own cowhide, waxed. You put it on as soon as it’s done.'};
  const calm=q=>{const b=q.buy;return ()=>{const h=[S.hp,S.hpMax],r=b.apply(q);[S.hp,S.hpMax]=h;return r;};};   // (clothes: your health stays what it was)
  {const _r=vendors.b_weapon.rows;vendors.b_weapon.rows=()=>_r().filter(q=>blade[q.k]).map(q=>Object.assign({},q,{desc:blade[q.k]}));}
  {const _r=vendors.b_armor.rows;vendors.b_armor.rows=()=>_r().filter(q=>q.k!=='mail').map(q=>coat[q.k]?Object.assign({},q,{desc:coat[q.k],buy:calm(q)}):q);}
  {const _r=vendors.v_forge.rows;vendors.v_forge.rows=()=>_r().filter(q=>!/^a_/.test(q.k)).map(q=>blade[q.k]&&!/^You carry/.test(q.desc)?Object.assign({},q,{desc:blade[q.k]}):q);}
  mobAhead=()=>null;{const _m=mineFloor;mineFloor=function(){const r=_m.apply(this,arguments);MINE.mobs.length=0;return r;};}
  // ---- shares, the bank, branches and their staff
  {const _r=vendors.land.rows;vendors.land.rows=()=>_r().filter(q=>q&&!/^(ledger|farmbook|mort_|transit)/.test(q.k));}
  bizOpen=()=>{};empMortgage=()=>{};bizMorning=()=>null;bgDay=()=>{};{const _e=EMP;EMP=function(){const E=_e.apply(this,arguments);if(E.loans.length)E.loans.length=0;return E;};}
  // ---- the old games
  const old=/f2Play\(|fToss\(|f2Cards\(|f2TableOpen\(|f2WeighEnter\(|f2_prizes|fest\['weigh'/,shut=()=>{for(const it of interact)if(!it.out3&&old.test(String(it.act))){it.out3=1;it.on=()=>false;OUT3.games++;}};
  shut();{const _b=buildWorld;buildWorld=function(){const r=_b.apply(this,arguments);shut();return r;};}
  f2Play=()=>{};fToss=()=>{};f2Chip=()=>{};
  {const _t=f2Tick;f2Tick=function(){shut();if(f2Live())Object.assign(f2D(),{judgedT:1,weighed:1,voted:1});return _t.apply(this,arguments);};}   // (Hale's own old errands: the script has its own)
  fRhythm=id=>{const nm=sgName(id);S.fest['dance'+S.day]=1;addFriend(id,60);toast(`You step on ${nm}’s feet, once. After that it’s easy, and the lanterns turn over your heads like slow moths.`,4.6);};
  v3Part('out');
}
