/* ================= N9 coach A: the room the Chapter Four ride walks through (the shell is spr/lpc/obj/room_n9_coachA.png, drawn in
   tools/px: an aisle 8 by 3 tiles, four windows, the bench, berth 3 under its brass plate, the platform door at tile 1.6). Registered
   here, not in interior.js: its shell entry carries the fields objects.json holds for the other room shells, and its ROOMS entry is
   the room. Sleeper A in every text (the ticket says SLEEPER A). Its door is the platform: R.out is where the No. 9 sets you down.
   The room exists only on the ride; S.room is cleared on every load (save.js), so nothing here is saved. N9C is in memory only. ================= */
SPR.room_n9_coachA={src:'spr/lpc/obj/room_n9_coachA.png',fw:280,fh:208,ax:0,ay:0,foot:[0,0,0,0],side:12,top:100,
  room:{w:8,d:3,door:1.6,theme:'coach',windows:[[.94,0],[2.84,0],[4.8,0],[6.75,0]]}};
ROOMS.n9_coachA={ox:1020,oz:-60,out:{x:14.7,z:8.4},name:'Sleeper A',furn:[]};
// the ride's state while you are aboard: {taken, berth()} from n9ch4a.js; null when no ride is on
const N9C={ride:null};
const n9RealLeave=leaveRoom;   // the leave as it stood before this module (its own facing and timing check is skipped by force)
const n9Leave=()=>n9RealLeave(true);   // the ride's end: set you down at the platform
const n9In=()=>S.room==='n9_coachA';
// Look at the window (the country going by), and Berth 3: the brass plate starts the rest of the ride as pictures
interact.push({x:ROOMS.n9_coachA.ox+2.84,z:ROOMS.n9_coachA.oz+.7,r:1.1,on:n9In,label:()=>'Look',ok:()=>true,act(){
  toast('Through the glass: a ridge, the telegraph poles and their wire going down the slope, and the line shut past the viaduct.',4.2);}});
interact.push({x:ROOMS.n9_coachA.ox+6.8,z:ROOMS.n9_coachA.oz+.8,r:1.1,on:n9In,label:()=>'Berth 3',ok:()=>true,act(){
  const R=N9C.ride;if(!R){toast('Berth three. Nobody has booked it on this journey.',3);return;}
  if(R.taken){toast('The curtain is drawn across berth three.',2.6);return;}
  R.taken=true;R.berth();}});
// the rear door: you may step down until Berth 3 is taken; after that the No. 9 has you until the viaduct turn-back. A leave that
// the game refuses (you are not facing the door) changes nothing here: only a leave that starts ends the ride before Berth 3.
{const _lr=leaveRoom;leaveRoom=function(){
  if(n9In()&&N9C.ride){const R=ROOMS.n9_coachA;
    if(N9C.ride.taken){toast('The No. 9 is moving. You stay aboard until the viaduct turn-back.',3);P.z=R.oz+R.d-.7;return;}
    const r=_lr.apply(this,arguments);
    if(S.mode==='trans'){N9C.ride=null;setTimeout(()=>toast('You step down at the rear door. The No. 9 goes on without you.',3.4),450);}   /* once you are out on the platform: the game holds messages during a change of room */
    return r;}
  return _lr.apply(this,arguments);};}
// the valley clock stays held while you are aboard (the hour is put back after each update)
{const _u=update;update=function(dt){const h0=S.hour;const r=_u.apply(this,arguments);if(N9C.ride&&n9In())S.hour=h0;return r;};}
// the load hook (the one place a save touches this module): save.js sets S.room null and puts you at ROOMS[mid.room].out, so a save
// made in Sleeper A reloads at the platform; the ride's state is cleared too, so no stale ride comes back with the load
{const _lg=loadGame;loadGame=function(){N9C.ride=null;return _lg.apply(this,arguments);};}
