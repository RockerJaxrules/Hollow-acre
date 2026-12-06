/* ================= N9, Chapter Four part A (story plan, chapter 4, beats 1-2, cut to a first slice): the line opens to passengers
   once Chapter Three is done. The only input is the save's night at Marrow Halt (S.w4.halt.night). Standing at the platform with
   the No. 9 in, "Try a carriage door" hands over to R80J.start (rail380.js's @@JOURNEY hook): the ticket is punched at the door (the
   name in holes, from the profile; nothing baked in), then you walk Sleeper A (n9rooms.js). Berth 3 (the brass plate) starts the rest
   of the ride: the berth with the country going by, the porter, the dining car, the water stop, and the viaduct with the line shut past
   it. The train turns back there and brings you home to Marrow Halt, where you step
   down. The ride is the morning run only (refused on the afternoon stand); the valley clock does not move on it. Chapter card once. ================= */
const n9S=()=>{if(!S.n9||typeof S.n9!=='object')S.n9={};return S.n9;};
try{if(typeof SG_CH==='object')SG_CH.n9=['Chapter Four','The No. 9'];}catch(e){}
// the line is open for passengers as soon as the night at Marrow Halt is done in the save (the same day), and never before;
// nothing else decides it. S.n9 is this module's one new save key ({rides, last, back}); it defaults to {} when missing.
const n9Open=()=>!!(S.w4&&S.w4.halt&&S.w4.halt.night);
// the profile's name, as the picture's punch holes will spell it; empty when there is none (the picture says PASSENGER)
function n9PassengerName(){try{const p=typeof acctMe==='function'?acctMe():null;return p&&p.name?String(p.name):'';}catch(e){return '';}}
// the hook: R80J.start is always set, R80J.open follows the save; the station's notice and sign are rebuilt when it changes
R80J.start=function(dest){return n9Board(dest);};
setInterval(()=>{try{if(typeof R80J!=='object')return;const o=n9Open();if(R80J.open!==o){R80J.open=o;if(typeof rl80Sync==='function')rl80Sync();}}catch(e){console.warn('n9open',e);}},500);
// the test run: three close-ups in order, each one's end opening the next; the train waits at the platform and you step down there
function n9Board(dest){
  if(!n9Open())return false;
  try{if(typeof t41Host==='function'&&!t41Host()){toast('The conductor only punches the host’s ticket.',3);return false;}}catch(e){}   /* a guest never rides the host's train */
  if(S.room||S.mode!=='play'||(typeof RU!=='undefined'&&RU.on))return false;
  // the morning run only: the afternoon and night trains carry no passengers on this ride (the picture is morning light)
  const standing=rl80Live().filter(r=>rl80Phase(r,S.hour).at==='platform');
  if(!standing.length)return false;
  if(!standing.some(r=>r.t0<12)){toast('The No. 9 is for the morning run.',3);return false;}
  const s=n9S();const first=!s.rides;s.rides=(s.rides||0)+1;s.last=S.day;
  const at={x:P.x,z:P.z},name=n9PassengerName();
  const ride={taken:false,berth:null};   /* in memory only: never in S.n9 or the save */
  const home=()=>{const q=n9S();q.back=S.day;N9C.ride=null;try{addLore('I rode the No. 9 out to the viaduct and back. The line is shut past it. It set me down at Marrow Halt.');}catch(e){}toast('The No. 9 brings you back to Marrow Halt.',4);n9Leave();};
  const viaduct=()=>sgtOpen(at,n9Viaduct(),'The viaduct over the gorge. The barrier is down across the line past it. “Test run. We turn back here, and take you home to Marrow Halt.”',{},home);
  const lake=()=>sgtOpen(at,n9Lake(),'The engine takes water at a lake under the rim. Two whistle blasts when it’s time to be back aboard.',{},viaduct);
  const kitchen=()=>sgtOpen(at,n9Kitchen(),'Bastien Leclair, the chef: “Stew for the dinner sitting. And no bad bread on my train.” The stove is still warm.',{},lake);
  const corridor=()=>sgtOpen(at,n9Porter(),'Emmanuel Osei, the porter, sets his tea tray down in the sleeper corridor: “Berth four has a false back. If they ever come, that’s the one to take.”',{},kitchen);
  const berth=()=>sgtOpen(at,n9Berth(),'The curtain goes back. Berth three. The country goes by: the ridge, the lake, the poles with the wire sagging between them.',{},corridor);
  ride.berth=berth;   /* Berth 3 in the coach (n9rooms.js) starts the pictures from here */
  const coach=()=>{N9C.ride=ride;try{enterRoom('n9_coachA');}catch(e){N9C.ride=null;}};   /* the door opens onto Sleeper A: you walk it */
  const ticket=()=>sgtOpen(at,n9Ticket(name),'“Berth three, Sleeper A.” Conductor Rook punches it. Held to the light, the holes are not in a line: they spell your name.',{},coach);
  if(first){try{sgCard('n9');const c=$('chCard');const wait=()=>{if(c&&c.classList.contains('on'))setTimeout(wait,200);else setTimeout(ticket,350);};setTimeout(wait,300);}catch(e){ticket();}}   /* the card holds 5.2 s; the first picture waits for it */
  else ticket();
  return true;}
window.__n9a={open:n9Open,board:n9Board,S:n9S,name:n9PassengerName};
