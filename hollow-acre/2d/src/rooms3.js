/* ================= the rooms drawn again at the new valley's own size, behind ?v3=1 (docs/V3_BUILD.md; the owner's decision 102): one
   entry a room, and the few lines that hang them. Today's game keeps its rooms.
   The pictures are spr/v3/*.png, drawn by tools/art2x/reset (rest_f.py is the pattern: its room() draws the shell, its PLACE says what
   stands where, rest.py checks that everything can be walked to). 32 px a pace; (0,0) is the floor's far left corner.
   RM3   room: {
     shell   [picture, w, h, side, top]: the walls and the floor in one picture; the floor's corner is at (side, top) in it. <picture>_n.png
             is the same by night and is laid over it as the dark comes
     size    [paces across, paces deep, the way out's x]
     windows [[x,0],...] in the far wall, for the light that falls in
     art     picture: [w,h,foot x,foot y]. The foot is the px that stands on the floor; every other px that touches it is in spr/v3/touch.json
     furn    [picture, x, z, what's solid round its foot in paces | null, 'flat' when it lies on the floor]
     looks   {n:[x,z]}: where the room's nth line is read now (the words themselves are words3.js's)
     lights  {picture:[strength,px over its foot]}: a stove, a lamp, a candle that lights the room by night (interior.js's ROOM_LIGHTS)
     shut    rooms nobody can get into from here any more }
   rm3Set(room,entry)  hangs one entry: once for a room that never changes, again before a room is built anew in another state ================= */
const RM3={
 rg_dorm:{shell:['room_greyfield',472,368,12,100],size:[14,8,7],windows:[[3.3,0]],
  art:{
    rest_linen:[80,104,40,98],rest_counter:[100,40,50,36],rest_bed:[34,84,17,79],rest_bed_boots:[34,84,17,79],
    rest_supper:[164,72,82,66],rest_chairs_far:[164,44,82,40],rest_chairs_near:[164,44,82,40],rest_chair_out:[40,48,20,43],
    rest_bench:[72,38,36,34],rest_halltable:[36,38,18,34],rest_halltable_wedge:[36,38,18,34]},
  furn:[
    ['rest_linen',1.4,.15,[-1.12,-.44,1.12,0]],['rest_counter',10.41,.25,[-1.44,-.38,1.44,0]],['rest_bench',5,1.05,[-1,-.38,1,0]],
    ['rest_bench',5,2.35,[-1,-.38,1,0]],['rest_chairs_far',3,4.55,[-2,-.44,2,0]],['rest_supper',3,5.95,[-2.31,-1.25,2.31,0]],
    ['rest_chairs_near',3,6.6,[-2,-.44,2,0]],['rest_chair_out',4.3,7.25,[-.41,-.38,.41,0]],['rest_halltable',5.62,7.72,[-.44,-.38,.44,0]],
    ['rest_bed',8.38,3.95,[-.47,-2.12,.47,0]],['rest_bed',9.38,3.95,[-.47,-2.12,.47,0]],['rest_bed',10.38,3.95,[-.47,-2.12,.47,0]],
    ['rest_bed',11.38,3.95,[-.47,-2.12,.47,0]],['rest_bed',12.38,3.95,[-.47,-2.12,.47,0]],['rest_bed',13.38,3.95,[-.47,-2.12,.47,0]],
    ['rest_bed',8.38,7.1,[-.47,-2.12,.47,0]],['rest_bed',9.38,7.1,[-.47,-2.12,.47,0]],['rest_bed_boots',10.38,7.1,[-.47,-2.12,.47,0]],
    ['rest_bed',11.38,7.1,[-.47,-2.12,.47,0]],['rest_bed',12.38,7.1,[-.47,-2.12,.47,0]],['rest_bed',13.38,7.1,[-.47,-2.12,.47,0]]],
  looks:{0:[11.4,4.3],1:[7.6,.75]},shut:['w79_matron']}
};
function rm3Set(k,q){const R=ROOMS[k];if(!R)return;const was=(SPR[R.shell||'room_'+k]||{}).room,[sh,w,h,side,top]=q.shell,[W,D,door]=q.size,room=Object.assign({},was,{w:W,d:D,door,windows:q.windows||[]});
  for(const n of [sh,sh+'_n'])art3(n,[w,h,0,0],{side,top,room});for(const [n,a] of Object.entries(q.art))art3(n,a);
  for(const [n,l] of Object.entries(q.lights||{}))ROOM_LIGHTS['v3_'+n]=l;ROOM_SHADE_OK.add(k);
  R.shell='v3_'+sh;R.furn=q.furn.map(f=>['v3_'+f[0],...f.slice(1)]);}
if(V3.on){for(const [k,q] of Object.entries(RM3))rm3Set(k,q);
  // the lines of Greyfield's rooms move to where their things stand now; a door that isn't there any more isn't drawn, and can't be opened
  const _bw=buildWorld;buildWorld=function(){for(const [k,q] of Object.entries(RM3)){const D=typeof RG_ROOMS!=='undefined'&&RG_ROOMS[k];if(D)for(const i in q.looks||{})if(D.looks[i]){D.looks[i][0]=q.looks[i][0];D.looks[i][1]=q.looks[i][1];}
      for(const s of q.shut||[])for(let i=interact.length;i--;)if(String(interact[i].act).includes("enterRoom('"+s+"')"))interact.splice(i,1);}
    return _bw.apply(this,arguments);};
  const _bi=buildInteriors;buildInteriors=function(){const r=_bi.apply(this,arguments);if((RM3.rg_dorm.shut||[]).includes('w79_matron')&&typeof W79G!=='undefined'&&W79G.door)W79G.door.hide=true;return r;};
  v3Part('rooms3');}
