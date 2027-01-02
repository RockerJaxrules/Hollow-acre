/* ================= W4, Chapter Three part G2 (story plan, chapter 3, beat 12): the night at the platform. With the flag lamp lit,
   you wait at Marrow Halt into the small hours. In the woods behind the platform the Hands stand between the trees: tall, long arms,
   burlap faces, and still for as long as your light is on them; look away and one is nearer. Then a headlamp comes round the bend
   and the train stops for the lamp (rail380.js's @@STORY run, outside the timetable, never saved). Its cab is dark; nobody is seen.
   Chapter card. The night is held short of two while the train stands, then goes on as nights do. ================= */
const w4S10=()=>{if(!S.w4||typeof S.w4!=='object')S.w4={};return S.w4;};
const w4H2=()=>{const s=w4S10();if(!s.halt||typeof s.halt!=='object')s.halt={};return s.halt;};
const W4_PLAT={x:14.4,z:8.5};
try{if(typeof SG_CH==='object')SG_CH.halt=['Marrow Halt','The night train stops'];}catch(e){}
// ---- a Hand: tall as a door, a long coat, arms to the knee, fingers too long, a burlap sack for a face, stitched shut
function w4HandArt(){if(SPR.w4hand)return;const c=document.createElement('canvas');c.width=26;c.height=84;const g=c.getContext('2d');const P=(x,y,w,h,col)=>{g.fillStyle=col;g.fillRect(x,y,w||1,h||1);};
  const K='#141012',C='#2a2224',CL='#4a3e40',B='#948a66',BL='#b4aa80',BD='#6a5840';
  P(9,6,9,12,B);P(10,5,7,1,B);P(9,6,2,12,BL);P(16,7,2,11,BD);P(11,17,6,2,BD);   /* the sack head */
  P(12,9,1,1,K);P(14,10,1,1,K);P(13,12,3,1,BD);P(10,8,1,8,BD);   /* stitches where a face would be */
  P(8,19,11,34,C);P(7,24,13,30,C);P(7,24,2,30,CL);P(18,22,1,32,K);P(6,52,15,4,C);P(6,55,15,1,K);   /* the coat, long */
  P(4,22,3,34,C);P(4,22,1,34,CL);P(20,22,3,32,C);P(22,22,1,32,K);   /* arms, too long */
  for(let i=0;i<4;i++){P(3+i,56+i%2,1,6+i,'#6a5a4e');P(20+i,54+(i%2),1,7+i,'#5a4a40');}   /* fingers, longer still */
  P(9,56,3,24,'#1e1a1a');P(14,56,3,24,'#1e1a1a');P(8,80,5,3,K);P(14,80,5,3,K);   /* legs, boots */
  IMG.w4hand=c;SPR.w4hand={src:'w4hand',fw:26,fh:84,ax:13,ay:83};}
// ---- the night
const W4N={on:false,hands:[],t:0,card:false,trainAt:0,hold:false};
const W4_HANDS0=[[10.6,2.6],[9.4,6.6],[10.9,10.2],[9.2,13.6],[10.4,17.0]];
const w4Host=()=>{try{return typeof t41Host==='function'?t41Host():true;}catch(e){return true;}};   /* solo, or the farm's host: the clock is the host's (#263) */
const w4NightDue=()=>{const h=w4H2();return !!(w4Host()&&h.hung&&!h.night&&S.day>=h.hung&&S.hour>=25.0&&!S.room&&S.mode==='play'&&Math.hypot(P.x-W4_PLAT.x,P.z-W4_PLAT.z)<22);};
const w4Lit=(x,z)=>{try{if(typeof liPowered==='function'&&!liPowered())return false;return Math.hypot(x-P.x,z-P.z)<5.2;}catch(e){return false;}};   /* inside your light: a lit lamp or torch, near enough */
function w4NightStart(){W4N.on=true;W4N.t=0;W4N.card=false;W4N.trainAt=0;W4N.cardT=0;w4HandArt();W4N.hands=W4_HANDS0.map(([x,z])=>({x,z,nx:x,step:0}));
  try{if(typeof cap7Show==='function')cap7Show('Something moves between the trees',0);}catch(e){}}
function w4NightEnd(done){W4N.on=false;W4N.hands=[];W4N.hold=false;if(done){const h=w4H2();h.night=S.day;}}
setInterval(()=>{try{
  if(!W4N.on){if(w4NightDue())w4NightStart();return;}
  if(!w4Host()){if(!W4N.card&&typeof R80S==='object')R80S.run=null;w4NightEnd(false);return;}   /* a guest never owns the night, the clock or the train */
  if(S.room||Math.hypot(P.x-W4_PLAT.x,P.z-W4_PLAT.z)>30){if(!W4N.card&&typeof R80S==='object')R80S.run=null;w4NightEnd(!!W4N.card);return;}   /* walked off before the train: it waits for another night */
  W4N.t+=.25;W4N.hold=true;if(S.hour>25.95)S.hour=25.95;   /* the small hours hold while it happens */
  // the Hands: still while your light is on them; look away and one is nearer
  for(const hd of W4N.hands){if(w4Lit(hd.x,hd.z))continue;hd.step+=.25;if(hd.step>=1.4){hd.step=0;const dx=12.6-hd.x;if(dx>.2){hd.x+=Math.min(.7,dx);try{if(typeof fearAdd==='function')fearAdd(1,'the Hands');}catch(e){}try{if(typeof A!=='undefined'&&A.ok)A.hiss(.12,.05,'lowpass',300);}catch(e){}}}}
  // the headlamp: the train, called for the lamp, outside the timetable
  if(!W4N.trainAt&&W4N.t>4.5&&typeof R80S==='object'){W4N.trainAt=W4N.t;W4N.callHour=+S.hour.toFixed(4);   /* W4N.t counts real seconds: the call comes 4.5 s into the night */rl80Path();const lt=r80LegT(R80.sSid-R80.sPlat);   /* anchored: it reaches the platform by 25.82, inside the hold, whenever you came */
    R80S.run={t0:+Math.min(S.hour-.02,25.82-.08-lt).toFixed(4),stand:.45,go:1};R80S.day=S.day;try{W4N.whistle=rl80Phase(R80S.run,S.hour).at!=='platform';if(W4N.whistle&&typeof cap7Show==='function')cap7Show('A train whistle, round the bend',0);}catch(e){}}   /* no whistle round the bend if it is already standing there */
  if(W4N.trainAt&&typeof R80S==='object'&&R80S.run){const ph=rl80Phase(R80S.run,S.hour);
    if(ph.at==='platform'&&!W4N.card){W4N.card=true;W4N.hands=[];try{sgCard('halt');}catch(e){}try{if(typeof fearAdd==='function')fearAdd(3,'the night train');}catch(e){}
      try{addLore('The night train stopped at Marrow Halt for the lamp. The Hands stood in the trees until it came. Its cab was dark. Nobody got off.');}catch(e){}}
    if(ph.at==='platform'&&!W4N.cardT)W4N.cardT=W4N.t;
    if(W4N.card&&(ph.back||W4N.t-W4N.cardT>12))w4NightEnd(true);
    else if(!W4N.card&&W4N.t-W4N.trainAt>60){R80S.run=null;w4NightEnd(false);}}   /* a minute and no train: the night lets go; the lamp stays lit for another night */   /* the run stays its day's: it leaves as the night goes on, and is gone with the day */
}catch(e){console.warn('w4night',e);}},250);
// the hold, every frame: the clock never reaches two (the collapse) while the train is coming or standing
{const _mu=mindUpdate;mindUpdate=function(dt){_mu.apply(this,arguments);try{if(W4N.hold&&S.hour>25.95)S.hour=25.95;}catch(e){}};}
{const _ld=lifeDrawables;lifeDrawables=function(D,t){_ld.apply(this,arguments);try{if(!W4N.on||S.room||!SPR.w4hand)return;for(const hd of W4N.hands){if(!onScreen(hd.x,hd.z,120))continue;
    D.push({z:hd.z,mind:1,draw(){const X=sx(hd.x),Y=sz(hd.z);ctx2.fillStyle='rgba(10,8,10,.35)';ctx2.fillRect(X-9,Y-2,18,3);drawSpr('w4hand',X,Y);}});}}catch(e){}};}
if(typeof leadsHtml==='function'){const _lh=leadsHtml;leadsHtml=function(){let h0=_lh.apply(this,arguments);try{const h=w4H2();if(!h.night)return h0;
    const row='<p class="ldrow lddone"><b>Marrow Halt</b> The night train stopped for the lamp. Its cab was dark. Nobody got off. <span class="ldtick">✓</span></p>';
    h0=h0.includes('<h4>Followed</h4>')?h0.replace('<h4>Followed</h4>','<h4>Followed</h4>'+row):h0+'<h4>Followed</h4>'+row;}catch(e){}return h0;};}
window.__w4j={h:w4H2,N:W4N,start:w4NightStart,art:w4HandArt};
