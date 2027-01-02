/* ================= W4, Chapter Three part G1 (story plan, chapter 3, beat 11): Marrow Halt's flag lamp. Ordinary work, done with
   people: you lift the smashed lamp off the platform post (WORLD's Look), Gideon makes the body good, Hale gives you a shard of
   red glass from the church window that broke the night your grandmother left, Caitlyn gives you lamp oil, and Hollis and Wes come up
   with a bar and free the rusted signal lever with you (a small mg4 game of its own, S4.lever). Then you hang the lamp and light it
   (mg4's lantern light). The night that follows is G2. ================= */
const w4S9=()=>{if(!S.w4||typeof S.w4!=='object')S.w4={};return S.w4;};
const w4H=()=>{const s=w4S9();if(!s.halt||typeof s.halt!=='object')s.halt={};return s.halt;};
const w4Fear9=(n,why)=>{try{if(typeof fearAdd==='function')return fearAdd(n,why);if(typeof mindHit==='function')mindHit(Math.max(1,Math.round(n/2)));}catch(e){}};
const w4HaltOpen=()=>{const s=w4S9();return !!(s.gran||s.granTold);};
const w4LampReady=()=>{const h=w4H();return !!(h.lamp&&h.body&&h.glass&&h.oil&&h.lever&&!h.hung);};
// ---- the lever, freed by three of you on a bar: press when the needle swings into the bite, six times; a miss jars it faster
if(typeof S4==='object'){S4.lever=(sp,K)=>{const N=sp.n||6,st={ph:0,spd:1.7,got:0,miss:0,flakes:[],t:0,end:0,ang:0};
  const zone=.16;
  return {title:sp.t||'Free the signal lever',how:(K.fine?'Click or press Space':'Tap')+' when the needle swings into the bite. Hollis and Wes lean on the bar with you.',hint:'Wait for the bite: the middle of the swing.',st,
    update(dt,I){st.t+=dt;if(st.end){st.end+=dt;if(st.end>.9){st.done=true;st.score=Math.max(0,Math.min(1,st.got/(st.got+st.miss*.5)));}return;}
      st.ph+=dt*st.spd;const n=Math.sin(st.ph);st.ang+=((st.got/N)-st.ang)*Math.min(1,dt*6);
      for(const f of st.flakes){f.x+=f.vx*dt;f.y+=f.vy*dt;f.vy+=60*dt;f.l-=dt;}st.flakes=st.flakes.filter(f=>f.l>0);
      if(I.pressed){I.pressed=false;if(Math.abs(n)<zone){st.got++;K.judge(1-Math.abs(n)/zone*.4,160,52,true);try{A.hiss(.18,.08,'bandpass',1400,{q:3});A.tone(140,.12,'square',.05);}catch(e){}
          for(let i=0;i<8;i++)st.flakes.push({x:150,y:96,vx:(Math.random()-.5)*60,vy:-20-Math.random()*40,l:.6+Math.random()*.4});if(st.got>=N){st.end=.001;try{MS.good();}catch(e){}}}
        else{st.miss++;st.spd=Math.min(3.4,st.spd+.25);K.judge(0,160,52,true);try{A.tone(90,.1,'square',.04);}catch(e){}}}},
    draw(t){const P=(x,y,w,h,c)=>K.px(x,y,w,h,c);
      for(let y=0;y<180;y++)P(0,y,320,1,y<90?'#141a26':y<100?'#1a2030':'#22262a');   /* night over the platform's edge */
      P(0,118,320,62,'#2a2622');for(let x=0;x<320;x+=16)P(x,118,1,62,'#221e1a');P(0,118,320,2,'#4a443c');
      const cx=150,cy=96;for(let a=0;a<=40;a++){const r=a/40*Math.PI*.75+Math.PI*1.1;P(cx+Math.cos(r)*46,cy+Math.sin(r)*46,3,3,'#3a3a40');P(cx+Math.cos(r)*42,cy+Math.sin(r)*42,2,2,'#5a5a62');}   /* the cast quadrant */
      K.label('STOP',cx+40,cy-44,'#c86a50',1,'c');K.label('GO',cx-46,cy-40,'#8ac070',1,'c');
      P(cx-14,cy,28,26,'#3a3a40');P(cx-14,cy,28,2,'#5a5a62');P(cx-6,cy-6,12,12,'#4a3a30');P(cx-6,cy-6,12,2,'#7a5a40');   /* the frame foot and its rusted pivot */
      const a0=-1.0,a1=-2.15,a=a0+(a1-a0)*st.ang;for(let i=0;i<60;i++){const x=cx+Math.cos(a)*i,y=cy+Math.sin(a)*i;P(x,y,3,3,i%11===5?'#6a3a24':'#4e4e56');P(x,y,1,1,'#7a7a84');}
      const hx=cx+Math.cos(a)*62,hy=cy+Math.sin(a)*62;P(hx-3,hy-3,7,7,'#7a2018');P(hx-3,hy-3,7,2,'#a83a2a');   /* the lever and its red handle */
      for(let i=0;i<40;i++)P(cx-20+i*1.6,cy+8-i*.55,2,2,'#2a2a30');   /* the bar under the pivot */
      for(const f of st.flakes)P(f.x,f.y,2,2,'#8a4a2a');
      // the swing: a needle over the bite
      const n=Math.sin(st.ph);P(80,150,160,8,'#1a1614');P(80,150,160,1,'#3a342c');P(160-zone*80,150,zone*160,8,'#4a6a3a');P(160-1,148,2,12,'#2a3a22');
      P(160+n*80-1,146,3,16,'#e8d8a8');K.meter(st.got/N,st.got/(st.got+st.miss||1));},
    auto(dt,AP){if(Math.abs(Math.sin(st.ph))<.06)AP.press=true;},
    stop(){}};};}
// ---- the people
{const _t=talk;talk=function(n){const r=_t.apply(this,arguments);try{w4OnTalk9(n);}catch(e){console.warn('w4i',e);}return r;};}
function w4OnTalk9(n){if(!n||!n.def||isNight())return;const line=$('talkLine'),box=$('talk');if(!line||!box||box.hidden)return;const h=w4H(),id=n.def.id;
  const nm=typeof ldName==='function'?ldName(n):n.def.name.split(' ')[0];const add=t=>line.insertAdjacentHTML('beforeend',`<br><span class="ldsay">${t}</span>`);
  if(id==='dunn'&&w4S9().gran&&!h.told){h.told=S.day;add(`“Marrow Halt?” says ${nm}. “The station at the Crossroads, where the line ends. Line still runs. Doesn’t stop. Hasn’t since your grandmother.”`);try{if(typeof ldTell==='function')ldTell({x:13.55,z:2.95});}catch(e){}return;}
  if(!h.lamp)return;
  if(id==='gideon'&&!h.body){h.body=S.day;add(`${nm} turns the lamp over in his hands. “I can make the body good. The red glass I can’t. Nobody’s made that glass here in fifty years.” He has it back to you by the time you’ve finished talking.`);return;}
  if(id==='hale'&&h.body&&!h.glass){h.glass=S.day;add('“The church’s east window broke the night your grandmother left,” says Hale. “I kept the pieces.” He puts a shard of red glass in your hand, wrapped in a handkerchief.');return;}
  if(id==='mae'&&!h.oil){h.oil=S.day;add('“Lamp oil? For that lamp?” She doesn’t ask which lamp. “Take it. Don’t tell me what it’s for.”');return;}
  if(id==='hollis'&&!h.leverTold){h.leverTold=S.day;add('“That lever’s rusted at STOP,” says Hollis. “Somebody wired it there, too. Wes and I’ll bring a bar. Meet us at the signal.”');return;}}
// ---- WORLD's Looks at the platform: the lamp on its post, the signal lever
{const lampAt=i=>{try{return Math.abs(i.x-13.55)<.01&&Math.abs(i.z-2.95)<.01;}catch(e){return false;}},leverAt=i=>{try{return Math.abs(i.x-12.4)<.01&&Math.abs(i.z-1.35)<.01;}catch(e){return false;}};
 const wrap=()=>{const L=interact.find(i=>lampAt(i)&&!i._w4),V=interact.find(i=>leverAt(i)&&!i._w4);
  if(L){L._w4=1;const _a=L.act,_l=L.label;L.label=()=>{const h=w4H();if(h.hung)return 'Look';if(w4LampReady())return 'Hang the lamp';if(w4HaltOpen()&&!h.lamp)return 'Take the lamp down';return typeof _l==='function'?_l():'Look';};
    L.act=function(){const h=w4H();if(w4LampReady()){w4HangLamp();return;}if(h.hung){toast('The flag lamp burns red on its post. Now you wait.',3);return;}
      if(w4HaltOpen()&&!h.lamp){h.lamp=S.day;SFX.thud&&SFX.thud(0,.2);toast('You lift the smashed lamp off its bracket. The iron is sound. The glass is gone, and it’s dry.',4);w4Fear9(1,'the lamp');return;}return _a.apply(this,arguments);};}
  if(V){V._w4=1;const _a=V.act,_l=V.label;V.label=()=>{const h=w4H();if(h.leverTold&&!h.lever)return 'Free the lever';return typeof _l==='function'?_l():'Look';};
    V.act=function(){const h=w4H();if(h.leverTold&&!h.lever&&typeof mg4Run==='function'){mg4Run({scene:'yard',icon:'wrench',steps:[{k:'lever',n:6,t:'Free the signal lever'}]},'The signal lever',sc=>{h.lever=S.day;
        toast('With Hollis and Wes on the bar, the lever comes over with a shriek of rust. The signal arm drops.',4);},'wrench');return;}
      if(h.lever){toast('The lever stands at GO. The rust has bled down the frame where it moved.',3);return;}return _a.apply(this,arguments);};}
  return !!(L&&V);};
 if(!wrap()){const iv=setInterval(()=>{try{if(wrap())clearInterval(iv);}catch(e){}},1500);}}
function w4HangLamp(){const h=w4H();const fin=()=>{h.hung=S.day;toast('The flag lamp burns red on its post, for the first time in a long time. Now you wait.',4);w4Fear9(2,'the lamp lit');
    try{addLore('With Gideon’s mending, Hale’s red glass, Caitlyn’s oil and the lever freed with Hollis and Wes, the flag lamp at Marrow Halt burns again.');}catch(e){}};
  if(typeof mg4Run==='function'&&typeof S4==='object'&&S4.light)mg4Run({scene:'yard',icon:'lantern',steps:[{k:'light',look:'lantern',t:'Light the flag lamp'}]},'The flag lamp',fin,'lantern');else fin();}
// ---- the Leads tab: the lamp and what it needs
if(typeof leadsHtml==='function'){const _lh=leadsHtml;leadsHtml=function(){let h0=_lh.apply(this,arguments);try{const h=w4H(),s=w4S9();if(!h.told&&!h.lamp)return h0;
    const tick=b=>b?' <span class="ldtick">✓</span>':'';const parts=[['the body made good (a smith)',h.body],['red glass',h.glass],['oil',h.oil],['the signal lever freed',h.lever]];
    let txt=h.lamp?'The flag lamp from the platform post. It needs '+parts.map(([t,d])=>d?`<s>${t}</s>`:t).join(', ')+'.':'Marrow Halt is the station at the Crossroads. Its flag lamp is smashed.';
    if(h.hung)txt='The flag lamp burns on its post at Marrow Halt. Now I wait for the night.';
    const row=`<p class="ldrow${h.hung?' lddone':''}"><b>${h.lamp?'Marrow Halt':'Sheriff Dunn said'}</b> ${txt}${tick(h.hung)}</p>`;
    h0=h.hung?(h0.includes('<h4>Followed</h4>')?h0.replace('<h4>Followed</h4>','<h4>Followed</h4>'+row):h0+'<h4>Followed</h4>'+row):h0.replace(/(<h4>To follow<\/h4>)(<p class="jsub">Nothing right now\.<\/p>)?/,'$1'+row);}catch(e){}return h0;};}
window.__w4i={h:w4H,ready:w4LampReady,hang:w4HangLamp};
