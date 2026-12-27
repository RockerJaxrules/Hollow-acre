/* ================= the new story's voices, behind ?v3=1 (docs/STORY_V2.md §3, §5, §6; docs/V3_BUILD.md): one talk box for the whole
   rebuild, and everything anyone says in it.
   tk3Say(lines,done,o)  plays lines one after another. A line is {w:id|'you'|null (told, not said), t:text, x:expression} or a prompt
                         {c:[[answer,[lines after it]],...]}. o.scene: it can be skipped (hold Esc, or the Skip button); o.cam:{x,z} looks there
   tk3Talk(n)            what talk(n) does in the rebuild: the story's line for that person if it has one, else one of their own
   TK3_SCN[id]           a scene's words, for when cut3.js can't play it
   The bible's own lines are kept word for word. Nobody says a name outdoors after dark (TK3_NIGHT is checked for it by the test), except
   Pastor Hale, once. Everett is a child: nothing dark is ever aimed at him. ================= */
const TK3={on:false,q:[],i:-1,n:0,full:'',plain:'',done:null,o:null,pick:null,esc:0,said:{}};
// how you are called: your first name, and the family's
const tk3Name=()=>((S.look&&S.look.name)||'').trim()||'Wren';
const tk3Fill=s=>prText(String(s).replace(/\{name\}/g,()=>tk3Name()));

// ---- the scenes' words
const TK3_SCN={
  funeral:[
    {w:'hale',t:'“...our brother, who kept us. He was up before any of us, and he was up after all of us.”'},
    {w:'hale',t:'“He didn’t like a fuss. So I’ll be brief, and then he can have his quiet.”'},
    {t:'The coffin goes down on two ropes. It bumps the side. It sounds like an empty cupboard.'},
    {w:'hollis',t:'“Easy, your end.”'},
    {w:'silas',t:'“I am being easy.”',x:'think'},
    {t:'They share a look. Neither of them says anything else.'},
    {t:'On the wall, the crows turn their heads, all at once, toward the north.'},
    {w:'hale',t:'“A handful of earth, each of us. Family first.”'}],
  his_chin:[
    {w:'mae',t:'“You’re his. You’ve got his chin.”',x:'sad'},
    {w:'pip',t:'“Is it true he died in the—”',x:'think'},
    {w:'mae',t:'“Everett.”',x:'angry'},
    {w:'pip',t:'“I was only asking.”',x:'neutral'},
    {c:[['“He can ask.”',[{w:'mae',t:'“Oh, he will. Give him a minute.”',x:'happy'}]],['“It was good of you to come.”',[{w:'mae',t:'“Everybody came. He’d have hidden in the barn.”',x:'happy'}]]]},
    {w:'mae',t:'“There’s a wake at mine. Hot food, warm stove. Follow me down.”',x:'happy'}],
  wake:[
    {w:'hollis',t:'“—so I told him, that jack’s older than the truck, and he says—”'},
    {t:'The talk stops. Every face turns to you. Then it starts again, a little too loud.'},
    {w:'mae',t:'“Everybody, this is Elias’s. Be nice. Say hello to three people, then there’s pie. That’s the toll.”',x:'happy'}],
  wake_end:[
    {w:'hale',t:'“A good turnout. He’d have hated it.”',x:'neutral'},
    {w:'hale',t:'“There’s a will. I’ll read it to you on your porch this evening.”',x:'neutral'},
    {w:'pip',t:'“I made you this. It’s better than the real one.”',x:'happy'}],
  wake_map:[
    {c:[['“Who’s that on the hill?”',[{w:'pip',t:'“That’s just the scarecrow. He came out tall.”',x:'think'}]],['“It is better than the real one.”',[{w:'pip',t:'“I know. I did the trees one at a time.”',x:'happy'}]]]},
    {w:'mae',t:'“He bought seed every week like he’d live forever. This week’s is paid for, so it’s yours.”',x:'sad'},
    {w:'mae',t:'“West along the road, till you see the sign. Get the stove lit. I’ll bring you something proper to eat.”',x:'happy'}],
  hoe_seed_water:[
    {w:'mae',t:'“Leftovers. Groceries. Don’t argue, it’s mostly pie.”',x:'happy'},
    {w:'mae',t:'“He had me down for nine turnips by Saturday, and I’m not crossing it out.”',x:'happy'},
    {w:'mae',t:'“Hoe, seed, water. That’s all farming is. The rest is weather.”',x:'happy'},
    {w:'mae',t:'“His tools are in the shed. I’ll lean on the truck and be no help at all.”',x:'happy'}],
  truck_goes:[
    {w:'mae',t:'“Look at that. He’d have said the rows were crooked, and then said nothing for an hour.”',x:'happy'},
    {w:'mae',t:'“When they’re up: box at the gate, I collect at six. Here’s twenty on account.”',x:'happy'},
    {w:'pip',t:'“It was facing the road this morning.”',x:'think'},
    {t:'He is pointing up the hill.'},
    {w:'mae',t:'“Everett. Truck.”',x:'angry'},
    {t:'She doesn’t look where he’s pointing.'},
    {w:'mae',t:'“There’s kindling owed to Agnes in that book of his, if you’ve the arms for it. The stump’s by the woodpile.”',x:'happy'}],
  the_will:[
    {w:'hale',t:'“Good evening. I won’t come in. It’s a short paper.”'},
    {t:'He holds it close to the window, to have the light.'},
    {w:'hale',t:'“‘Kid. The farm is yours if you keep it through the Harvest.’”'},
    {w:'hale',t:'“‘The house, the yard, the field, and the hill.’ He’s underlined the hill.”'},
    {w:'hale',t:'“Then there are three lines by themselves.”'},
    {w:'hale',t:'“‘Keep the field.’”'},
    {w:'hale',t:'“‘Keep the lamp lit.’”'},
    {w:'hale',t:'“‘Never let it hear your name.’”'},
    {c:[['“Let what hear it?”',[{w:'hale',t:'“It doesn’t say.”',x:'think'}]],['“That’s a strange will.”',[{w:'hale',t:'“He was a particular man.”',x:'think'}]]]},
    {w:'hale',t:'“After the Harvest you may sell, or stay, or do as you like. That’s all of it.”'},
    {t:'He folds the paper along its old creases. It takes him two tries.'},
    {t:'Then he looks up at the hill.'},
    {w:'hale',t:'“{name} Hollow keeps Hollow Acre now.”',x:'wrong',ev:'name'},
    {t:'The crows lift off the hill, all at once.',ev:'crows'},
    {w:'you',t:'“Why did you say it like that?”'},
    {w:'hale',t:'“Habit. Keep the lamp lit.”',x:'scared'},
    {t:'He lights his lantern, and goes down the lane faster than he came up it.',ev:'leave'}],
  road_home:[
    {t:'West on Route 9. The garage goes by, then the Pine Rest Motel, then the sign for the county line.'},
    {t:'Then another sign comes up ahead. HOLLOW ACRE.'},
    {t:'You turn round and try it again. The same crack in the road. The same gate.'},
    {t:'The car stalls there, and won’t start.'},
    {w:'hollis',t:'“It’s the car.”'},
    {w:'hollis',t:'“Road’s funny in October. It’ll let you go after the Harvest.”',x:'sad'}]};

// ---- the wake: six people, one line each, each a promise he left. Your own line for the book goes with it
const TK3_WAKE={
  hollis:['“He’s got my good jack. Said he’d bring it back Saturday. He always said Saturday.”','“No hurry on the jack. Well. Some hurry.”'],
  agnes:['“He did my kindling every October, before the frost. He never once let me say thank you.”','“You walk like him, you know. Not the legs. The stopping.”'],
  otto:['“Twelve years he was coming fishing with me. ‘Next week,’ he says. His rod’s still on my wall.”','“I had one this long once. Had to let the pond out to land him.”'],
  silas:['“He was to help me with the churchyard wall, before the ground goes hard. I’ve dug ahead. October’s busy.”','“Good service. Short. The short ones are the good ones.”'],
  ida:['“He promised us the pumpkins for the Supper. I’ve the pie tins out already. I put them out before I remembered.”','“Eat, please. If there’s any left, my brother will make me carry it home.”'],
  ezra:['“The hens know. They’ve been quiet since. His feed’s been sitting at mine with his name on it.”','“Animals’ll tell you a thing once. People tell you nine times and it’s still wrong.”']};
const TK3_WAKE_SIX=Object.keys(TK3_WAKE);

// ---- what people say at each step of the first evening, when they have something for it. A list: the first time, then the rest in turn
const TK3_STEP={
  funeral:{hale:['“Come and stand with us. He kept a place for you, and so did we.”'],mae:['“Go on up. They’re holding it for you.”'],silas:['“Mind the edge. It’s deeper than it looks.”'],
    hollis:['“Sorry for your loss.” He looks at the ropes again.'],agnes:['“He was good to me. He was good to all of us.”'],ida:['“I left the organ going a little. He liked the low notes.”'],pip:['“That’s eleven crows. I counted twice.”'],
    ezra:['“He’d sooner have had the hens here.”'],otto:['“Dry ground for it, anyhow.”'],cora:['“The children made a card. It’s mostly tractors.”']},
  wake:{hale:['“Eat something. We’ll talk when you’ve met people.”'],mae:['“Three hellos, then pie. I don’t make the rules. I do, actually.”','“Mind the stove. It bites.”'],pip:['“I’m working on something. Don’t look yet.”','“Nearly. I’m doing the trees.”'],
    tobias:['“The tall man came, and the tall man stood...” He stops. “That’s all I know of it.”'],june:['“He used to write, you know. Every autumn, the same address. They all came back.”'],
    gideon:['(He doesn’t look up from his plate.) “His tools want sharpening.”'],cora:['“Everybody’s so sorry for you, and so pleased you’re here. It makes a funny sort of face.”'],
    dunn:['“If you need the law, it’s me. If it’s after dark, it’ll keep till morning.”'],nell:['“That door’s thirty-two inches. We measured, for the coffin. Thirty-two. We needn’t have worried.”'],wes:['“Did you see the train, coming in? Up on the rim? Nobody ever says when it stops.”']},
  home:{mae:['“Get that stove lit. I’ll be along.”']},
  lesson:{mae:['“Hoe, seed, water. You’re doing fine. He’d never say so, so I will.”','“Nine squares. Straight-ish.”'],pip:['“I’m counting crows. It’s eleven again.”','“You missed a bit. It’s all right. He always missed that bit too.”']},
  will:{hale:['“On the porch, if you would. It won’t take long.”']}};

// ---- everybody's own lines, for any other day: warm on top
const TK3_OWN={
  mae:['“Eggs are fresh. Bread’s yesterday’s. I’m honest about bread.”','“I checked the porch light. Then I checked it again. Don’t count, it’s rude.”','“He used to stand right there and read me the backs of the seed packets. Like I’d never seen one.”'],
  hale:['“The bell is at eight. I don’t believe I’ve ever been late.”','“You’re sleeping, I hope. And the lamp?”','“People here are glad of you. I’d like you to know that.”'],
  agnes:['“Thirty years, that light’s been on. You get used to buying wicks.”','“You walk like him. Not the legs. The stopping.”','“I’ve soup on. I always make for two. It’s only a habit.”'],
  hollis:['“It’s the car.”','“Everything’s fixable but October.”','“You hear a knock in the engine, bring it in. You hear a knock at the door, it’s after eight, leave it.”'],
  silas:['“October’s busy.”','“That one? That’s for later.”','“Ground’s softer on the north side. It’s all the same ground, mind.”'],
  ida:['“My brother rings that bell to the second. I time the bread by him.”','“Take a loaf. Take two. That’s a big kitchen to be alone in.”','“I play the low notes for the church and the high ones for me.”'],
  otto:['“Had one this long once. Had to let the pond out to land him.”','“Ask me about the fish. Don’t ask me about the pond.”','“Best time’s dawn. Dusk’s no good. Fish are no company at dusk.”'],
  ezra:['(To a hen.) “No, you’re not. No. Oh. Hello. Not you.”','“Animals’ll tell you a thing once. People tell you nine times and it’s still wrong.”','“That dog of his won’t eat. He’s waiting on someone.”'],
  gideon:['(He doesn’t look up.) “You’re in the light.”','(He doesn’t look up.) “Leave it. Tuesday.”','(He doesn’t look up.) “Morning.” It is not the morning.'],
  nell:['“Thirty-two inches. Thirty-two. There. Now it’s a door.”','“Your porch has a lean. Everybody’s porch has a lean. Yours leans at the hill.”'],
  june:['“Nothing for you today. Write to someone, if you like. It won’t go anywhere, but I’ll stamp it.”','“I’ve a box at the office for the ones that come back. I ought to get a bigger box.”'],
  dunn:['“I’ll write it up. Eventually.”','“Any trouble out your way? No? Good. I’ve only the one pencil.”'],
  maud:['“Read the rock before you hit it.”','“Good stone in this valley. It cuts easy. My grandfather said it cut too easy.”'],
  nan:['“I row as far as the spire. I don’t row past it.”','“He’d come down every autumn, your grandfather. Sat right there in the bow. Never brought a rod.”'],
  cora:['“I write the date up every morning. Some mornings it’s already there.”','“Mind the wet paint. It’s been wet since spring.”'],
  wes:['“I’m going, you know. Soon as there’s a train that stops.”','“They say the road’s closed. It doesn’t look closed. That’s what gets me. It looks open.”'],
  tobias:['“The tall man came, and the tall man stood...” He stops. “That’s all I know of it.”','“I have to be in by the light. I’m always in by the light.”'],
  pip:['“That’s eleven crows today. Yesterday was eleven as well.”','“I write it down if it’s odd. You’d be surprised how little that leaves out.”','“Did you use the map? Did you see I did your gate?”'],
  orla:['“Take an apple. There’s never anything wrong with them. I do look.”','“Every year’s a good year. You’d think you’d get tired of that.”'],
  bram:['“I can throw one right over the barn. Not now. Mum counts me at dusk.”'],
  abel:['“Corn’s in. Ours, I mean. Not that other.”','“The mill runs itself, this time of year. I just stand by it.”'],
  della:['“You’re pale. Eat a plum. Sit down. Not there.”','“I’ve delivered most of this town. They were all in such a hurry, and then they stopped here.”'],
  corwin:['“Pump’s dry. Been dry. You can stand next to it if you want.”'],
  tess:['“There’s a lamp in every window at mine. You’d be welcome to one.”'],hob:['“Rabbit stew. Tuesday’s stew. It’s better on Thursday.”'],
  lyle:['“If anything aches, tell me. If you can’t sleep, tell me sooner.”'],vera:['“Is it true you came from outside? What’s the first thing you see?”'],
  quinn:['“Every hour, on the hour. It’s not for telling the time.”'],finn:['“Seven skips. Eight if you’re not looking.”'],
  iris:['“Hold still. Your hem’s down. It’s been bothering me since the church.”'],moss:['“Deer won’t cross your hill. They go right round it. Look at the path.”'],ada:['“That’s a Hollow’s step. I’d know it anywhere. Mind the third stair.”']};
// after dark, out of doors: no names, from anyone
const TK3_NIGHT=['“You shouldn’t be out. Nor should I. Good night.”','“Not here. Not now. In the morning.”','(They shake their head, and touch a finger to their lips.)','“Walk with me as far as the light.”'];

// ---- the box
if(V3.on){const c=document.createElement('style');c.textContent=`
#tk3{position:fixed;left:50%;bottom:calc(env(safe-area-inset-bottom,0px) + 14px);transform:translateX(-50%);width:min(94vw,780px);z-index:62;display:none;gap:12px;align-items:flex-start;box-sizing:border-box;
 background:rgba(30,20,12,.95);border:2px solid #b8742a;box-shadow:0 0 0 2px #120c08,0 6px 18px rgba(0,0,0,.5);padding:10px 14px 12px;color:#efe4cc;font-size:16px;cursor:pointer;touch-action:manipulation}
#tk3.on{display:flex}#tk3 canvas{width:112px;height:112px;image-rendering:pixelated;flex:none;background:linear-gradient(#d9a868,#b8814a);box-shadow:0 0 0 2px #4a3018}
#tk3 .bd{flex:1;min-width:0}#tk3 .nm{color:#ffc870;margin-bottom:4px;letter-spacing:.4px}#tk3 .tx{line-height:1.42;min-height:2.84em}#tk3 .tx i{visibility:hidden;font-style:normal}
#tk3.told{background:rgba(12,11,14,.92);border-color:#4a4452}#tk3.told canvas,#tk3.told .nm{display:none}#tk3.told .tx{color:#d6d0c6}
#tk3 .ro{display:flex;gap:8px;justify-content:flex-end;align-items:center;margin-top:6px}#tk3 .ch{display:none;flex-direction:column;gap:6px;margin-top:4px}
#tk3 button{font:inherit;font-size:15px;color:#f4e6c8;background:#3a2414;border:0;box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 3px #8a5426;padding:7px 14px;min-height:40px;cursor:pointer;touch-action:manipulation}
#tk3 .ch button{text-align:left;width:100%}#tk3 button:hover,#tk3 button:focus-visible{background:#6a3a1a;outline:none;box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 4px #ffb850}
#tk3 .sk{opacity:.7;font-size:13px}#tk3.pick .ch{display:flex}#tk3.pick .go{display:none}#tk3.pick{cursor:default}
@media (max-width:600px),(max-height:480px){#tk3{font-size:14px;padding:8px 10px 10px;gap:9px}#tk3 canvas{width:72px;height:72px}#tk3 button{font-size:14px;padding:6px 12px}}`;document.head.appendChild(c);
  const e=document.createElement('div');e.id='tk3';e.setAttribute('role','dialog');e.setAttribute('aria-live','polite');
  e.innerHTML='<canvas width="112" height="112"></canvas><div class="bd"><div class="nm"></div><div class="tx"></div><div class="ch"></div><div class="ro"><button class="sk" type="button">Skip</button><button class="go hot" type="button">Next</button></div></div>';
  document.body.appendChild(e);
  e.addEventListener('click',ev=>{ev.stopPropagation();if(ev.target.closest('.sk')){tk3Skip();return;}const b=ev.target.closest('.ch button');if(b){tk3Pick(+b.dataset.k);return;}tk3Next();});
  e.addEventListener('pointerdown',ev=>ev.stopPropagation());
  addEventListener('keydown',ev=>{if(!TK3.on)return;const k=ev.code;
    if(k==='Escape'){ev.preventDefault();ev.stopImmediatePropagation();if(TK3.o&&TK3.o.scene&&!TK3.esc)TK3.esc=performance.now();return;}
    if(TK3.pick){const m=/^(?:Digit|Numpad)([1-9])$/.exec(k);if(m){ev.preventDefault();ev.stopImmediatePropagation();tk3Pick(+m[1]-1);return;}
      const bs=[...$('tk3').querySelectorAll('.ch button')],at=Math.max(0,bs.indexOf(document.activeElement));
      if(k==='ArrowDown'||k==='ArrowUp'||k==='KeyW'||k==='KeyS'){ev.preventDefault();ev.stopImmediatePropagation();bs[(at+(k==='ArrowDown'||k==='KeyS'?1:bs.length-1))%bs.length].focus();return;}
      if(k==='Enter'||k==='Space'||k==='KeyE'||k==='KeyX'){ev.preventDefault();ev.stopImmediatePropagation();if(!ev.repeat)tk3Pick(at);return;}}
    else if(k==='Enter'||k==='Space'||k==='KeyE'||k==='KeyX'){ev.preventDefault();ev.stopImmediatePropagation();if(!ev.repeat)tk3Next();return;}
    if(!/^(F\d|Tab)/.test(k))ev.stopImmediatePropagation();},true);
  addEventListener('keyup',ev=>{if(ev.code==='Escape')TK3.esc=0;},true);}
function tk3Who(id){if(id==='you')return tk3Name();const n=npcById(id);return n?n.def.name:({ruth:'Ruth',edwin:'Edwin'})[id]||id;}
function tk3Say(lines,done,o){if(TK3.on){const d=TK3.done;TK3.on=false;try{d&&d();}catch(e){console.error(e);}}   // (never two at once: the first one ends)
  TK3.on=true;TK3.q=lines.slice();TK3.i=-1;TK3.done=done||null;TK3.o=o||{};TK3.pick=null;TK3.esc=0;S.paused=true;for(const k in keys)keys[k]=false;
  const e=$('tk3');e.setAttribute('data-modal','1');e.classList.add('on');e.querySelector('.sk').style.display=TK3.o.scene?'':'none';tk3Line(0);}
function tk3Line(i){const L=TK3.q[i],e=$('tk3');if(!L){tk3End(false);return;}TK3.i=i;
  if(L.ev&&TK3.o.on)try{TK3.o.on(L.ev);}catch(x){console.error(x);}
  if(L.c){TK3.pick=L.c;const ch=e.querySelector('.ch');ch.innerHTML='';L.c.forEach((q,k)=>{const b=document.createElement('button');b.type='button';b.dataset.k=k;b.textContent=q[0];ch.appendChild(b);});e.classList.add('pick');ch.firstChild.focus();return;}
  TK3.pick=null;e.classList.remove('pick');const w=L.w||null,cv=e.querySelector('canvas');e.classList.toggle('told',!w);e.querySelector('.nm').textContent=w?tk3Who(w):'';
  const t=tk3Fill(L.t);let ok=false;const B=typeof port3Show==='function'&&(TK3.bust||(TK3.bust=port3New(document.body,e,61)));   // (a new portrait stands on the box; the old ones are framed in it)
  if(w&&w!=='you'){try{ok=!(B&&port3Show(B,e,w,L.x||'neutral'))&&drawPortrait(cv,w,L.x||'neutral');}catch(x){}}else if(B)port3Hide(B);cv.style.display=ok?'':'none';
  TK3.full=t;TK3.n=(typeof SET7!=='undefined'&&SET7.textSpeed==='instant')?t.length:0;tk3Type();try{e.querySelector('.go').focus({preventScroll:true});}catch(x){}}
function tk3Type(){const n=Math.floor(TK3.n),tx=$('tk3').querySelector('.tx'),a=TK3.full.slice(0,n),b=TK3.full.slice(n);tx.textContent=a;if(b){const i=document.createElement('i');i.textContent=b;tx.appendChild(i);}}
function tk3Next(){if(!TK3.on||TK3.pick)return;if(TK3.n<TK3.full.length){TK3.n=TK3.full.length;tk3Type();return;}SFX.page&&SFX.page();tk3Line(TK3.i+1);}
function tk3Pick(k){const c=TK3.pick&&TK3.pick[k];if(!c)return;TK3.said[c[0]]=1;TK3.pick=null;$('tk3').classList.remove('pick');if(typeof c[1]==='function'){const f=c[1];tk3End(false);f();return;}
  TK3.q.splice(TK3.i+1,0,...(c[1]||[]));tk3Line(TK3.i+1);}
function tk3Skip(){if(!TK3.on||!TK3.o||!TK3.o.scene)return;const o=TK3.o;for(let i=TK3.i+1;i<TK3.q.length;i++)if(TK3.q[i].ev&&o.on)try{o.on(TK3.q[i].ev);}catch(e){}tk3End(true);}
function tk3End(sk){if(!TK3.on)return;TK3.on=false;TK3.pick=null;const e=$('tk3');e.classList.remove('on','pick');if(TK3.bust)port3Hide(TK3.bust);e.removeAttribute('data-modal');S.paused=false;const d=TK3.done;TK3.done=null;if(d)d(!!sk);}
if(V3.on){let last=performance.now();const tick=now=>{requestAnimationFrame(tick);const dt=Math.min(.1,(now-last)/1000);last=now;if(!TK3.on)return;
    if(TK3.esc&&now-TK3.esc>600){TK3.esc=0;tk3Skip();return;}
    if(!TK3.pick&&TK3.n<TK3.full.length){const sp=typeof SET7!=='undefined'?({slow:26,fast:90}[SET7.textSpeed]||48):48;TK3.n=Math.min(TK3.full.length,TK3.n+dt*sp);tk3Type();}};requestAnimationFrame(tick);}

// ---- talking to someone: the story's line first (story3.js may take the talk over), then the step's, then their own
function tk3Lines(id){const st=typeof st3S==='function'?st3S():{};const s=st.step||'';
  if(!S.room&&typeof isNight==='function'&&(isNight()||S.hour>=19.8))return {k:'night',l:TK3_NIGHT};
  const a=TK3_STEP[s]&&TK3_STEP[s][id];if(a)return {k:s,l:a};return {k:'own',l:TK3_OWN[id]||['“Good day to you.”']};}
function tk3Talk(n){const id=n.def.id;n.dir=dirOf(P.x-n.x,P.z-n.z);faceTo(n.x,n.z);
  if(typeof st3Talk==='function'&&st3Talk(n))return;
  const L=tk3Lines(id),T=S.talked||(S.talked={}),key=L.k==='own'?id:id+'|'+L.k,i=T[key]||0;T[key]=i+1;const t=L.l[L.k==='own'||L.k==='night'?(i+S.day)%L.l.length:Math.min(i,L.l.length-1)];
  const q=[{w:id,t}];if(id==='mae'&&L.k==='own'&&!isNight()&&S.room==='store')q.push({c:[['“Let me see the shelves.”',()=>openShop('mae')],['“Just saying hello.”',[]]]});
  tk3Say(q);try{S.talkedToday=S.talkedToday||{};if(!S.talkedToday[id]){S.talkedToday[id]=1;addFriend(id,12);}}catch(e){}}
if(V3.on)talk=function(n){if(n&&n.def)tk3Talk(n);};

// ---- the papers
const TK3_HIS=[['mae','Caitlyn. 9 turnips by Saturday.'],['hollis','Hollis. His jack back.'],['agnes','Agnes. Kindling before frost.'],['ida','The church. Pumpkins for the Supper.'],['ezra','Ezra. Feed for the hens.'],['gideon','Gideon. The tools to sharpen.']];
const TK3_MINE={otto:'Otto. He said he’d go fishing.',silas:'Silas. The churchyard wall, before the ground goes hard.'};
const TK3_ODD={light:'The coffin bumped going down. It sounded empty.',crows:'All the crows looked north at the same time.',tall:'Everett drew the scarecrow taller than the house.',turned:'The scarecrow was facing the road this morning. Now it’s facing the house.',
  said:'The pastor said my whole name to an empty hill.',train:'A train, at two in the morning. Nobody mentioned a train.',prints:'Footprints in the dew, all the way round the house. They stop under the lit window.',road:'Route 9 goes west and comes back to my gate.',same:'Three people have told me the road opens after the Harvest. In the same words.'};
if(V3.on){const c=document.createElement('style');c.textContent=`#noteText .bk3 p{margin:.32em 0}#noteText .bk3 .his{color:#6a3a12}#noteText .bk3 .kept{opacity:.55;text-decoration:line-through}
#noteText .bk3 .old{opacity:.55;text-decoration:line-through;margin-right:.5em}#noteText .bk3 .mine{color:#1f3f66}#noteText .bk3 .now{color:#2a1a0e;border-left:3px solid #b85a1a;padding-left:8px}#noteText canvas.mp3{width:100%;image-rendering:pixelated;display:block}`;document.head.appendChild(c);}
function tk3BookHtml(s,now){const f=s.f||{},odd=s.odd||[],kept=s.kept||{},esc=t=>String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;');let h='<div class="bk3"><h3>Grandpa’s order book</h3>';
  if(now)h+=`<p class="now">${now}</p>`;
  h+='<h4>In his hand</h4>'+TK3_HIS.map(([k,t])=>`<p class="his${kept[k]?' kept':''}">${t}</p>`).join('')+
    '<p class="his"><span class="old">The field.</span><span class="old">The field: its share.</span><span class="old">Its share.</span><br>The field: its share. Every night.</p>';
  const mine=Object.keys(TK3_MINE).filter(k=>f['hi_'+k]).map(k=>`<p class="mine${kept[k]?' kept':''}">${TK3_MINE[k]}</p>`);if(f.will)mine.push('<p class="mine">Keep it through the Harvest. Then it’s mine to sell.</p>');
  if(mine.length)h+='<h4>In yours</h4>'+mine.join('');
  if(odd.length)h+='<h4>Things that aren’t right</h4>'+odd.map(k=>`<p class="mine">${esc(TK3_ODD[k]||'')}</p>`).join('');
  return h+'</div>';}
// Everett's map: pencil and three crayons, his own notes on it. The tall man stands on the hill behind the farm
function tk3Map(cv){const W=cv.width=320,H=cv.height=208,g=cv.getContext('2d');let r=7;const R=()=>(r=(r*16807)%2147483647)/2147483647;const px=(x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(Math.round(x),Math.round(y),w,h);};
  px(0,0,W,H,'#e6d3a4');for(let i=0;i<520;i++)px(R()*W,R()*H,1,1,R()<.5?'#dcc792':'#efe0b8');for(const x of [107,213])for(let y=0;y<H;y++)if(R()<.8)px(x,y,1,1,'#cdb681');for(let x=0;x<W;x++)if(R()<.8)px(x,104,1,1,'#cdb681');
  const ln=(P_,c,w,j)=>{for(let k=1;k<P_.length;k++){const [a,b]=P_[k-1],[d,e]=P_[k],n=Math.ceil(Math.hypot(d-a,e-b));for(let i=0;i<=n;i++){const u=i/n;px(a+(d-a)*u+(R()-.5)*(j||1),b+(e-b)*u+(R()-.5)*(j||1),w||1,w||1,c);}}};
  const K='#4a3a2c',tx=(s,x,y,c)=>{g.fillStyle=c||K;g.font='10px "Hollow Pixel",monospace';g.textAlign='center';g.fillText(s,x,y);};
  // the railway goes all the way round, and off nowhere
  const ring=[];for(let i=0;i<=40;i++){const a=i/40*Math.PI*2;ring.push([160+Math.cos(a)*147+Math.sin(a*3)*3,103+Math.sin(a)*91+Math.cos(a*4)*3]);}ln(ring,'#6a5a4a',1);for(let i=0;i<40;i+=1){const [x,y]=ring[i];px(x-1,y-1,3,3,'#6a5a4a');}tx('train (I only hear it)',168,186,'#6a5a4a');
  ln([[14,112],[70,110],[130,113],[200,111],[262,114]],'#8a6a44',3,2);ln([[262,20],[256,60],[263,112],[250,150],[256,190]],'#4a86b0',4,2);px(214,150,40,26,'#4a86b0');ln([[212,152],[256,150],[254,178],[214,176],[212,152]],K,1);tx('lake',234,166,'#e8f0f4');
  const house=(x,y,w,h,c)=>{px(x,y,w,h,c);ln([[x,y],[x+w,y],[x+w,y+h],[x,y+h],[x,y]],K);ln([[x-2,y],[x+w/2,y-7],[x+w+2,y]],K);px(x+w/2-1,y+h-5,3,5,K);};
  house(172,92,14,11,'#c8503a');tx('US',179,117);house(152,93,10,10,'#d8b060');house(194,93,10,10,'#7a9a5a');house(196,58,12,13,'#e8e2d0');ln([[202,51],[202,38]],K);ln([[199,42],[205,42]],K);tx('church',202,83);
  house(62,82,17,12,'#d89a4a');px(75,85,3,3,'#ffe27a');tx('YOU',70,107);ln([[70,95],[70,110]],'#8a6a44',2);
  // the hill, and who stands on it
  ln([[84,82],[94,70],[106,66],[118,71],[126,82]],'#5a7a3a',2);for(const [x,y] of [[88,82],[98,74],[112,73],[122,81]])px(x,y,3,2,'#8a8478');
  ln([[105,66],[105,30]],'#2a2018',1,.4);ln([[106,66],[106,30]],'#2a2018',1,.4);ln([[94,42],[117,41]],'#2a2018',1,.6);ln([[94,42],[92,54]],'#2a2018',1,.4);ln([[117,41],[119,55]],'#2a2018',1,.4);ln([[104,66],[101,74]],'#2a2018',1,.4);ln([[107,66],[110,74]],'#2a2018',1,.4);px(103,24,6,7,'#2a2018');
  for(let i=0;i<46;i++){const x=20+R()*46,y=40+R()*34;ln([[x,y+5],[x+2,y],[x+4,y+5]],i%5?'#4f7a3a':'#b8622a',1);}
  for(let i=0;i<70;i++){const x=130+R()*20,y=44+R()*40;ln([[x,y],[x,y+4]],'#b8902a',1);}tx('corn (no)',142,40,'#8a6a1a');tx('by Everett Coyle',52,198,'#6a5a4a');return cv;}
if(V3.on)v3Part('talk3');
