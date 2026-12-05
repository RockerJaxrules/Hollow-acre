/* ================= the player's gender and body. Owner: "there should probably be some gender setting so people know which gender you
   are". GENDER is how the town speaks of you: a woman, a man, or "they" for anyone who prefers it (S.look.gender 'w', 'm' or 't'),
   chosen in the creator and the wardrobe and kept in the save with the rest of your look. Every line that speaks of you goes through one
   helper: PRN('they') is she, he or they; a line written as data carries the same words as {they} {them} {their} {theirs} {themself}
   {title} (Ms/Mr/Mx) {sir} (ma'am/sir/friend) {kid} {grandkid} {grandchild} {spouse} {person} and the verb endings {s} {es} {is} {was}
   {has} ({They}, {Sir} capitalised), filled in where the line is shown (toasts, notes, scenes, close-ups and the talk box). Without a
   choice the words are today's: they, friend, kid. BODY (S.look.body 'f' or 'm') is separate: it picks which body layers the composer
   uses (wardrobe378.js). An old save asks once, and friends in multiplayer see your pronouns by your name. ================= */
const GD={w:['Woman','she/her'],m:['Man','he/him'],t:['They','they/them']};
const GD_BODY={f:'Female',m:'Male'};
const PRW={they:['she','he','they'],them:['her','him','them'],their:['her','his','their'],theirs:['hers','his','theirs'],themself:['herself','himself','themself'],
  title:['Ms','Mr','Mx'],sir:['ma’am','sir','friend'],kid:['girl','boy','kid'],grandkid:['granddaughter','grandson','grandkid'],grandchild:['granddaughter','grandson','grandchild'],
  spouse:['wife','husband','spouse'],person:['woman','man','person'],s:['s','s',''],es:['es','es',''],is:['is','is','are'],was:['was','was','were'],has:['has','has','have']};
function gdOf(look){const g=look&&look.gender;return g==='w'||g==='m'||g==='t'?g:'';}
function bdOf(look){const b=look&&look.body;return b==='f'||b==='m'?b:'';}
function PRN(k){const g=gdOf(typeof S!=='undefined'&&S.look),i=g==='w'?0:g==='m'?1:2,lk=String(k).toLowerCase(),r=PRW[lk];if(!r)return k;const v=r[i];
  return k[0]!==lk[0]?v[0].toUpperCase()+v.slice(1):v;}
function prText(s){if(typeof s!=='string'||s.indexOf('{')<0)return s;return s.replace(/\{([A-Za-z]+)\}/g,(m,k)=>PRW[k.toLowerCase()]?PRN(k):m);}
// a friend's pronouns from the look their game sends (nothing for an older build that has no choice)
function prTag(look){const g=gdOf(look);return g?GD[g][1]:'';}
// what a look suggests, for the old save's question: a beard says man; a skirt, a dress, makeup or long hair says woman; else man
function gdSuggest(look){try{const w=look&&look.w,it=(w&&w.it)||{};
    if(it.beard||look.beard)return 'm';
    if(/skirt|dress|gown|pinafore|nightgown/.test([it.bottom,it.top,it.outer,look.outfit].join(' '))||it.lips||it.liner||it.shadow||it.blush)return 'w';
    if(/long|ponytail|pigtail|bun|braid|curlylong|halfup|bob|lob|swoop|pixie|spacebun|lowtail/.test(String(it.hair||look.style||'')))return 'w';}catch(e){}
  return 'm';}
// ---- the words reach every place a line is shown
{const _t=toast;toast=function(msg){if(typeof msg==='string'&&msg.indexOf('{')>=0)arguments[0]=prText(msg);return _t.apply(this,arguments);};
 const _n=openNote;openNote=function(html){if(typeof html==='string'&&html.indexOf('{')>=0)arguments[0]=prText(html);return _n.apply(this,arguments);};
 const _p=playScene;playScene=function(id,title,html){if(typeof html==='string'&&html.indexOf('{')>=0)arguments[2]=prText(html);return _p.apply(this,arguments);};
 if(typeof ruOpen==='function'){const _r=ruOpen;ruOpen=function(o,cap){if(typeof cap==='string'&&cap.indexOf('{')>=0)arguments[1]=prText(cap);return _r.apply(this,arguments);};}
 // the talk box: its line is set from a dozen places, so the box itself fills the words in, before the letters are typed out
 const el=$('talkLine'),d=Object.getOwnPropertyDescriptor(Element.prototype,'innerHTML');
 if(el&&d)Object.defineProperty(el,'innerHTML',{configurable:true,get(){return d.get.call(this);},set(v){d.set.call(this,typeof v==='string'?prText(v):v);}});}
// ---- the valley's trades take your gender too (the skill tree's profession names, ui337.js)
const GD_TRADES={rancher:['Dairywoman','Dairyman','Dairy hand'],tiller:['Ploughwoman','Ploughman','Plough hand'],botanist:['Glowcap-wife','Glowcap-man','Glowcap-keeper'],
  miner:['Quarrywoman','Quarryman','Quarry hand'],fisher:['Riverwoman','Riverman','River hand']};
function gdTrades(){try{const g=gdOf(S.look),i=g==='w'?0:g==='m'?1:2;for(const k of Object.keys(SKILLS))for(const lv of ['p5','p10'])for(const p of (SKILLS[k][lv]||[]))if(GD_TRADES[p[0]])p[1]=GD_TRADES[p[0]][i];}catch(e){}}
gdTrades();
// set them (and anything else that hangs on them)
function gdSet(g,b){if(GD[g])S.look.gender=g;if(GD_BODY[b])S.look.body=b;gdTrades();try{wdSave();}catch(e){}}
// ---- an old save: asked once, the first time it's played, with what its look suggests already picked
const GDA={shown:false};
function gdAsk(){if(GDA.shown||$('gdAsk'))return;GDA.shown=true;const sug=gdSuggest(S.look);S.paused=true;
  const d=document.createElement('div');d.id='gdAsk';d.setAttribute('role','dialog');d.setAttribute('aria-label','How the town speaks of you');
  d.innerHTML=`<div class="gdBox"><h3>One new thing</h3><p>The town talks about you now and then. How should it?</p>
    <div class="gdRow">${Object.entries(GD).map(([k,v])=>`<button data-g="${k}" class="${k===sug?'on':''}"><b>${v[0]}</b><small>${v[1]}</small></button>`).join('')}</div>
    <p class="gdNote">You can change this any time in the wardrobe.</p><button class="gdOk" data-ok="1">That’s me</button></div>`;
  document.body.appendChild(d);let pick=sug;
  const mark=()=>d.querySelectorAll('[data-g]').forEach(b=>b.classList.toggle('on',b.dataset.g===pick));
  d.addEventListener('click',e=>{e.stopPropagation();const b=e.target.closest('button');if(!b)return;if(b.dataset.g){pick=b.dataset.g;mark();SFX.click&&SFX.click();return;}
    if(b.dataset.ok){gdSet(pick,bdOf(S.look)||(pick==='w'?'f':'m'));d.remove();S.paused=false;try{saveGame();}catch(x){}SFX.page&&SFX.page();}});
  d.addEventListener('keydown',e=>{if(e.key==='Enter'){d.querySelector('.gdOk').click();}e.stopPropagation();});
  setTimeout(()=>{const b=d.querySelector('.gdOk');try{b&&b.focus();}catch(x){}},30);}
setInterval(()=>{try{if(gdOf(S.look)||GDA.shown||S.mode!=='play'||S.paused||(typeof cine!=='undefined'&&cine)||!$('talk').hidden||!$('note').hidden||!$('creator').hidden)return;gdAsk();}catch(e){}},700);
{const css=document.createElement('style');css.textContent=`
#gdAsk{position:fixed;inset:0;z-index:1200;display:flex;align-items:center;justify-content:center;background:rgba(6,4,2,.55);padding:16px}
#gdAsk .gdBox{width:min(420px,100%);background:#2a1a0e;color:#f4e6c8;padding:14px 16px;box-shadow:0 0 0 2px #1a0e06,0 0 0 4px #b8521c,0 10px 40px rgba(0,0,0,.6);font:14px/1.4 var(--font-body,'Hollow Pixel',monospace);zoom:var(--su,1)}
#gdAsk h3{margin:0 0 6px;color:#ffd27a;font-size:17px}#gdAsk p{margin:0 0 10px}#gdAsk .gdNote{font-size:12px;opacity:.75;margin:10px 0 8px}
#gdAsk .gdRow{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}
#gdAsk button{font:inherit;color:inherit;background:#3a2210;border:0;box-shadow:inset 0 0 0 1px #120a04,inset 0 2px 0 #5a3a1e;padding:8px 4px;min-height:44px;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:2px}
#gdAsk button small{opacity:.75;font-size:11px}#gdAsk button.on{background:#5a3016;box-shadow:inset 0 0 0 2px var(--ember,#e0a050),inset 0 0 0 3px #140a04}
#gdAsk .gdOk{width:100%;font-size:16px}`;document.head.appendChild(css);}
