/* ================= W4, Chapter Three part D (story plan, chapter 3, beat 6): Greyfield. Dunn knows where the valley's records went
   ("Some of it's out at Greyfield. The old children's home. Shut in '51."). The intake book is read where it lies, on the matron's
   desk in the office behind the dormitory (WORLD's w79_matron; the desk's Look is the story's), as a page you see, not a paragraph:
   MARROW HOLLOW down the SENT column, a receipt stamped M&N R&L CO, and under 1951, in another hand, IT SENT THEM BACK / IT WANTS ITS
   OWN. Then, once, something comes down from the dormitory: hide behind the cabinets or be thrown out. Text and objects only. ==== */
const w4S6=()=>{if(!S.w4||typeof S.w4!=='object')S.w4={};return S.w4;};
// the sheriff knows (anyone does, if he isn't in the valley)
try{if(typeof LD2_ASK==='object'&&LD2_ASK.greyfield){const G=LD2_ASK.greyfield;G[0]=['dunn'];G[1]='The valley’s old records have to be kept somewhere. The sheriff would know where.';
  G[2]=n=>`“Some of it’s out at Greyfield,” says ${n}. “The old children’s home. Shut in ’51. Off Route 9 West.”`;G[3]='some of the valley’s old records are out at Greyfield, the old children’s home off Route 9 West. The matron’s office is at the back.';}}catch(e){}
// the beat waits for the matron's desk; at the door it only points you in
const W4_GF=()=>{try{return SAGA.find(b=>b.id==='greyfield')||null;}catch(e){return null;}};
try{const b=W4_GF();if(b){b.goal='Greyfield, the old Home for Children, shut in 1951. Its records would be in the matron’s office, through the dormitory at the back.';
  b.text='Upstairs, very quietly, something is walking from one end of the dormitory to the other. And back.';}}catch(e){}
{const _p=sgPlay;sgPlay=function(b){if(b&&b.id==='greyfield'&&!w4S6().intake)return;return _p.apply(this,arguments);};}
// the desk
const W4_DESK=()=>{try{return rp('w79_matron',4.0,2.55);}catch(e){return {x:-9999,z:-9999};}};
interact.push({get x(){return W4_DESK().x;},get z(){return W4_DESK().z;},r:.9,on:()=>S.room==='w79_matron'&&!(typeof W79H!=='undefined'&&W79H.th),
  label:()=>w4S6().intake?'The intake book':'Look at the desk',ok:()=>true,
  act(){const s=w4S6(),first=!s.intake;sgtOpen(W4_DESK(),w4Intake(),first?'The intake book is on the matron’s desk, where she left it.':'The intake book.',{},()=>{if(!first)return;s.intake=S.day;
    try{addLore('Greyfield’s intake book: MARROW HOLLOW down the column for where they were sent, every autumn, paid for, stamped M&N R&L CO. Under 1951, in another hand: It sent them back. It wants its own.');}catch(e){}
    try{const b=W4_GF();if(b&&!S.saga.done[b.id]&&typeof sgCurrent==='function'&&sgCurrent()===b)sgPlay(b);}catch(e){}s.gfThreat=1;});}});
// once, after the book: something comes down from the dormitory (WORLD's threat; hidden behind the cabinets, it passes)
setInterval(()=>{try{const s=w4S6();if(s.gfThreat!==1||S.mode!=='play'||S.room!=='w79_matron'||!$('note').hidden||(typeof RU!=='undefined'&&RU.on)||typeof W79H==='undefined'||W79H.th)return;
  s.gfThreat=2;setTimeout(()=>{try{if(S.room!=='w79_matron'||W79H.th)return;W79H.threat('w79_matron',{warn:'Upstairs, the footsteps stop.',inside:'Something comes down from the dormitory and stands in the office doorway.',
    pass:'It stands there a long time. Then the footsteps go back up the stairs.',caught:'It sees you.',secs:5});}catch(e){}},2500);}catch(e){}},400);
window.__w4f={s:w4S6,desk:W4_DESK};
