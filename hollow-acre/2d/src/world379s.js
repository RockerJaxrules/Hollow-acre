/* ================= #379s W6, door scares, the same pattern beyond the door (story plan 6.3: "the fakes go beyond the door, shown and
   never explained, more often the more afraid you are"). Once the thing in the doorway has come (stage C), now and then, at night:
   - the message: your phone, which never has a signal out here, buzzes once in your pocket: one message, from Caitlyn, "come quick,
     please", and then no signal again. Nothing is sent and nothing comes of it. The next time you talk to her she shows you her phone:
     nothing sent. She was asleep. She is fine. (In the game's own words, in its own toast: no phone screen, nothing outside the game.)
   - the bell at the wrong hour: in the middle of the afternoon the church bell rings, slowly, by hand, the way it was rung the night
     the thing came, on past twelve, and stops. Nobody else seems to have heard it. Ask Hale, the next day or two, and he says nobody
     rang it. (The game's own bell sound.)
   How often goes with the Fear bar's tier: never at the bottom, about one day in eight at the next, up to one in two at the top (one
   fake a day at most), and each no sooner than four days after its last. Not in a shared game. Fear through the Fear bar ('fake'). ================= */
const W79T={};
function w79tS(){S.w79t=S.w79t||{};return S.w79t;}
function w79tOk(){try{if(typeof mpOn==='function'&&mpOn())return false;if(!(S.w79p&&S.w79p.c))return false;
  if(S.mode!=='play'||S.paused||(typeof SCENE!=='undefined'&&SCENE))return false;
  if((typeof W79Q!=='undefined'&&W79Q.on)||(typeof W79P!=='undefined'&&(W79P.on||W79P.b))||(typeof W79H!=='undefined'&&W79H.hid))return false;return true;}catch(e){return false;}}
function w79tTier(){try{return typeof fearTier==='function'?fearTier():1;}catch(e){return 1;}}
const W79T_P=[0,.12,.25,.38,.5];   /* the chance of a fake on a night, by fear tier */
// ---- the message
W79T.banner=function(){const s=w79tS();s.d_banner=S.day;s.bq=S.day;w79Fear(8,'fake');
  toast('Your phone buzzes once in your pocket, out here where it never has a signal. One message, from Caitlyn: “come quick, please.” Then no signal again.',6,true);return true;};
// she is fine: the next time you talk to her (within a few days), she shows you her phone
{const _t=talk;talk=function(n){_t.apply(this,arguments);try{if(!n||!n.def||n.def.id!=='mae')return;const s=w79tS();if(s.bq==null)return;if(S.day-s.bq>3){s.bq=null;return;}s.bq=null;
  const el=$('talkLine');if(!el)return;const line='(You ask about the message. She takes out her phone and shows you: nothing sent. “There’s no signal past the church,” she says. “I was asleep. I’m fine.” Then, more quietly: “Are you?”)';
  const cur=el.innerHTML||'';if(!cur.includes(line))el.innerHTML=cur+(cur?'<br>':'')+`<span class="w79j">${line}</span>`;}catch(e){}};}
// ---- the bell at the wrong hour
W79T.bell=function(){const s=w79tS();s.d_bell=S.day;s.lq=S.day;w79Fear(6,'fake');W79T.ringing=1;
  toast('The church bell. In the middle of the afternoon, rung slowly, by hand, the way it was rung the night it came.',5,true);
  for(let i=0;i<4;i++)setTimeout(()=>{try{SFX.bell&&SFX.bell();}catch(e){}},i*6600);
  setTimeout(()=>{W79T.ringing=0;let n=0;const end=()=>{try{if(S.mode==='play')toast('It goes on past twelve, and then it stops. Nobody else seems to have heard it.',4.4,true);else if(++n<30)setTimeout(end,1000);}catch(e){}};end();},4*6600+800);return true;};
// Hale, asked about it the next day or two
{const _t=talk;talk=function(n){_t.apply(this,arguments);try{if(!n||!n.def||n.def.id!=='hale')return;const s=w79tS();if(s.lq==null)return;if(S.day-s.lq>2){s.lq=null;return;}if(S.day===s.lq&&W79T.ringing)return;s.lq=null;
  const el=$('talkLine');if(!el)return;const line='(You ask who rang the bell in the afternoon. He looks at you for a long moment. “Nobody rang it,” he says. “The rope is tied off. I tie it off myself.”)';
  const cur=el.innerHTML||'';if(!cur.includes(line))el.innerHTML=cur+(cur?'<br>':'')+`<span class="w79j">${line}</span>`;}catch(e){}};}
// ---- when: a roll once a day, one fake picked and a moment in its own hours, and the fake then if nothing else is happening
W79T.kinds=[['banner',4,21.6,25],['bell',4,13,17.4]];
setInterval(()=>{try{const h=S.hour;if(h<6)return;const s=w79tS(),key=S.day;
    if(s.n!==key){if(!w79tOk())return;s.n=key;W79T.plan=null;const p=W79T_P[Math.max(0,Math.min(4,w79tTier()))]||0;if(rand()>=p)return;
      const ok=W79T.kinds.filter(([k,cd,h0,h1])=>S.day-(s['d_'+k]==null?-99:s['d_'+k])>=cd&&h<h1-.2);if(!ok.length)return;const c=ok[Math.floor(rand()*ok.length)];
      W79T.plan={k:c[0],at:Math.max(h+.05,c[2]+rand()*(c[3]-c[2])),end:c[3]};}
    const q=W79T.plan;if(!q||h<q.at)return;if(h>q.end+.4){W79T.plan=null;return;}if(!w79tOk())return;W79T.plan=null;W79T[q.k]&&W79T[q.k]();}catch(e){}},1000);
