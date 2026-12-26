/* ================= the rebuild (?v3=1): what is taken out of the new game (docs/OLD_SYSTEMS.md, the lines that say "remove"). The old plot's own list
   is old3.js; here go the systems. The old game keeps all of it. One block a thing, each with what a player would have met:
   - THE HIRED HANDS (hands333.js, handshed.js, empire.js): nobody is hired, paid or seen in the fields; the farm book has no Hands and no Fields page; the
     seed box by the field is gone. A farm that comes in with hands has none from then on. The friends' cabins on
     Homestead Lane are another thing (fhouse.js, mpcabin.js) and stay.
   - THE SQUARE'S PIGEONS (ambient.js), little grey boxes: none until the creatures' artist has drawn birds. Then SPR.pigeon3 is there and they may come back.
   ================= */
const OUT3={hands:0,box:0};
if(V3.on){
  {const _e=EMP;EMP=function(){const E=_e.apply(this,arguments);if(E.hands.length){OUT3.hands+=E.hands.length;E.hands.length=0;}if(E.h33&&E.h33.routes)E.h33.routes={};if(E.work)E.work=null;return E;};}
  {const _o=empOpen;empOpen=function(tab){const r=_o.call(this,tab==='hands'||tab==='fields'?'land':tab);const N=$('noteText');if(N)for(const b of N.querySelectorAll('[data-emtab="hands"],[data-emtab="fields"]'))b.remove();return r;};}
  {const _r=vendors.land.rows;vendors.land.rows=()=>_r().map(q=>q&&q.k==='farmbook'?Object.assign(q,{desc:'Your land and what you owe on it, the tractor, and the town fund.'}):q);}
  {const _b=buildWorld;buildWorld=function(){const r=_b.apply(this,arguments);for(let i=OBJ.length;i--;)if(OBJ[i].handbox){const o=OBJ[i];OBJ.splice(i,1);OUT3.box++;
      for(let k=rects.length;k--;){const q=rects[k];if(Math.abs((q.x0+q.x1)/2-o.x)<.01&&Math.abs(q.z1-o.z)<.01&&Math.abs(q.x1-q.x0-.9)<.01)rects.splice(k,1);}}
    for(let i=interact.length;i--;)if(/handBoxOpen/.test(String(interact[i].act)))interact.splice(i,1);return r;};}
  {const _f=ambFlock;ambFlock=function(arr,n,cx,cz,rx,rz,kind){if(kind==='pigeon'&&!SPR.pigeon3){arr.length=0;return;}return _f.apply(this,arguments);};}
  v3Part('out');
}
