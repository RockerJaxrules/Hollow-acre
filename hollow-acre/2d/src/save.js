/* ================= saving: the game autosaves every 30 seconds of play, on going in or out of a building, whenever it is closed or
   switched away from, and at the start of each day. Continue on the title screen resumes exactly where you were. ================= */
const SAVE_KEY='hollowSave1'+ACCT_SUFFIX+(/[?&]v3=1(&|$)/.test(location.search)||window.HOLLOW_V3===1?'|v3':'');   // each profile keeps its own farm (account.js); the rebuild (?v3=1, v3.js) keeps its own beside it, so trying it never touches today's
const SAVE_SKIP=new Set(['mode','paused','room','night','introDrive','storm','autoCol']);
function saveGame(mid){try{const data=saveData(mid);localStorage.setItem(SAVE_KEY,JSON.stringify(data));return true;}catch(e){return false;}}
function saveData(mid){const s={};for(const k of Object.keys(S)){if(SAVE_SKIP.has(k))continue;const v=S[k];if(typeof v==='function')continue;try{s[k]=JSON.parse(JSON.stringify(v));}catch(e){}}
  const data={v:1,t:Date.now(),S:s,tiles:tiles.map(t=>[t.tilled?1:0,t.crop||null,t.debris&&t.debris.hide?1:0,t.wet?1:0]),altars:altars.map(a=>a.lit?1:0),
    bench:typeof BENCH_POS!=='undefined'?BENCH_POS:null,gh:{x:GH.x,z:GH.z},mind:M.v,
    mid:mid?{hour:S.hour,x:P.x,z:P.z,dir:P.dir,room:S.room||null}:null};
  return data;}
function readSave(){try{const d=JSON.parse(localStorage.getItem(SAVE_KEY)||'null');return d&&d.v===1?d:null;}catch(e){return null;}}
function loadGame(d){const s=d.S;for(const k of Object.keys(s)){const v=s[k];if(v&&typeof v==='object'&&!Array.isArray(v)&&S[k]&&typeof S[k]==='object'&&!Array.isArray(S[k]))S[k]=Object.assign(S[k],v);else S[k]=v;}
  S.mode='play';S.paused=false;S.room=null;S.night={};S.storm=false;S.introDrive=false;
  if(d.bench&&typeof BENCH_POS!=='undefined')Object.assign(BENCH_POS,d.bench);
  if(S.greenhouse&&!loadGame.gh){loadGame.gh=1;GH.x=d.gh.x;GH.z=d.gh.z;ROOMS.greenhouse.out={x:GH.x,z:GH.z+.8};buildGreenhouse();}
  d.tiles.forEach((a,i)=>{const t=tiles[i];if(!t)return;t.tilled=!!a[0];t.crop=a[1];t.wet=!!a[3];if(a[2]&&t.debris){const o=t.debris;o.hide=true;if(o.col){const k=circles.indexOf(o.col);if(k>=0)circles.splice(k,1);}}});
  d.altars.forEach((l,i)=>{if(altars[i])altars[i].lit=!!l;});
  if(S.coop||S.fieldLamps)rebuildFarm();if(!loadGame.b){loadGame.b=1;benchesBoot();}applyLook();M.v=d.mind==null?100:d.mind;
  S.hour=6;P.x=0;P.z=-7.6;P.fx=0;P.fz=1;P.dir='S';P.anim=null;H.state='gone';H.timer=6;H.vis=false;
  if(d.mid){const m=d.mid;S.hour=Math.min(m.hour,25.5);const R=m.room&&ROOMS[m.room];if(R&&R.out){P.x=R.out.x;P.z=R.out.z;}else if(isFinite(m.x)&&isFinite(m.z)){P.x=m.x;P.z=m.z;collide(P,.3);}P.dir=m.dir||'S';}
  if(!S.bound){scare.vis=true;placeScarecrow(S.day);}placeNPCs();spawnMushrooms();if(S.cat==='lost')resetCat();
  try{syncSlots&&syncSlots();renderHotbar&&renderHotbar();}catch(e){}}
// the saved mark in the corner
{const el=document.createElement('div');el.id='saved';el.style.cssText='position:fixed;right:14px;bottom:calc(env(safe-area-inset-bottom,0px) + 118px);z-index:30;font-size:12px;letter-spacing:.08em;color:#f4e6c8;background:rgba(42,26,14,.85);padding:4px 10px;opacity:0;transition:opacity .6s;pointer-events:none';$('app').appendChild(el);}
function savedMark(txt){const el=$('saved');el.textContent=txt;el.style.opacity=1;setTimeout(()=>el.style.opacity=0,2600);}
{const _nd=newDay;newDay=function(msg,pos){_nd(msg,pos);setTimeout(()=>{if(S.mode==='end'||S.mode==='title')return;if(saveGame()){savedMark(typeof saveLine==='function'?saveLine():'Saved');try{localStorage.setItem(SAVE_KEY+'_morning',localStorage.getItem(SAVE_KEY));}catch(e){}
    // (the farm a New game replaced is kept until this first morning of the farm in play: then it's gone, as the title said)
    try{if(localStorage.getItem(SAVE_KEY+'_prev')!==null){localStorage.removeItem(SAVE_KEY+'_prev');localStorage.removeItem(SAVE_KEY+'_prev_morning');}}catch(e){}}},600);};}
// Continue on the title screen
{const d=readSave();if(d){const b=document.createElement('button');b.className='begin';b.id='cont';b.textContent=`Continue · Day ${d.S.day}`+(d.mid?`, ${fmtTime(d.mid.hour)}`:'');b.style.marginBottom='10px';
  $('begin').before(b);$('begin').classList.add('second');$('begin').textContent='New game';
  b.addEventListener('click',()=>{A.init&&A.init();$('title').hidden=true;finishIntro();loadGame(readSave());$('toast').classList.remove('show');
    const dd=readSave();setTimeout(()=>toast(dd&&dd.mid?`Day ${S.day}, ${fmtTime(S.hour)}. Right where you left off. Something kept your place.`:`Day ${S.day}. You wake in Grandpa’s bed. It is exactly as warm as you left it.`,3.6),300);});}}
// ---- asking first: a small box over everything with Cancel already chosen, so Enter (A on a pad) leaves things be, and so do
// Esc and B. Whatever the player typed (a farm's name) goes in as text.
const askEsc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function askFirst(html,yes,no,onYes,onNo){for(const id of ['askFirst','askShade']){const o=$(id);if(o)o.remove();}
  const sh=document.createElement('div');sh.id='askShade';sh.style.cssText='position:fixed;inset:0;z-index:94;background:rgba(0,0,0,.45)';
  const c=document.createElement('div');c.id='askFirst';c.setAttribute('role','dialog');c.setAttribute('aria-modal','true');
  c.style.cssText='position:fixed;left:50%;top:42%;transform:translate(-50%,-50%);z-index:95;width:min(440px,92vw);box-sizing:border-box;padding:16px 18px;text-align:center;font:15px/1.45 "Hollow Pixel",monospace;color:#f4e6c8;background:#2a1a0e;box-shadow:0 0 0 2px #1a0e06,inset 0 0 0 2px #b8521c,6px 6px 0 rgba(0,0,0,.4)';
  c.innerHTML=`<div style="margin-bottom:14px">${html}</div><div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap"><button class="btn" id="askNo" style="min-height:44px;min-width:120px">${askEsc(no)}</button><button class="btn" id="askYes" style="min-height:44px;min-width:120px">${askEsc(yes)}</button></div>`;
  document.body.appendChild(sh);document.body.appendChild(c);
  const done=ok=>{removeEventListener('keydown',key,true);c.remove();sh.remove();const f=ok?onYes:onNo;if(f)f();};
  const key=e=>{if(e.code==='Escape'||e.key==='Escape'){e.preventDefault();e.stopImmediatePropagation();done(false);}};
  addEventListener('keydown',key,true);$('askNo').onclick=()=>done(false);$('askYes').onclick=()=>done(true);sh.onclick=()=>done(false);
  setTimeout(()=>{try{$('askNo').focus();}catch(e){}},0);return c;}
// ---- New game over a saved farm asks first, naming the farm it replaces (the careless-player bot's report: one tap on New game
// lost a whole farm). The farm replaced is kept one step back (SAVE_KEY_prev, with its morning copy), and the title offers
// "Restore previous farm" until the next morning save, so an accidental yes can be undone. Restoring swaps the two farms.
const SAVE_PREV=()=>SAVE_KEY+'_prev',SAVE_PREVM=()=>SAVE_KEY+'_prev_morning';
const ngWho=d=>{const n=String((d&&d.S&&d.S.look&&d.S.look.name)||'').trim();return (n?askEsc(n)+'’s, ':'')+'day '+askEsc(d&&d.S?d.S.day:'?');};
let ngGo=false;
addEventListener('click',e=>{const b=e.target&&e.target.closest?e.target.closest('#begin'):null;if(!b||ngGo)return;
  if(/^Cancel/.test(b.textContent||''))return;   // (on the way to a friend's farm, this button cancels)
  const d=readSave();if(!d)return;e.stopImmediatePropagation();e.preventDefault();
  askFirst(`<b style="color:#ffd27a">Start a new game?</b><br>This will replace your farm (${ngWho(d)}).<br>Continue?`,'Replace it','Cancel',()=>{
    try{const L=localStorage,cur=L.getItem(SAVE_KEY),m=L.getItem(SAVE_KEY+'_morning');L.setItem(SAVE_PREV(),cur);if(m)L.setItem(SAVE_PREVM(),m);else L.removeItem(SAVE_PREVM());
      L.removeItem(SAVE_KEY+'|hosting');}catch(x){}   // (the new farm isn't the one that was being hosted)
    ngGo=true;try{b.click();}finally{ngGo=false;}});},true);
{let p=null,d=null;try{p=localStorage.getItem(SAVE_PREV());d=p?JSON.parse(p):null;}catch(e){}
  if(d&&d.v===1&&d.S&&p!==localStorage.getItem(SAVE_KEY)){const rb=document.createElement('button');rb.className='begin second';rb.id='ngRestore';rb.textContent=`Restore previous farm · Day ${d.S.day}`;rb.style.marginBottom='10px';
    $('begin').after(rb);
    rb.addEventListener('click',()=>{const cur=readSave();askFirst(`<b style="color:#ffd27a">Bring back your previous farm</b> (${ngWho(d)})?`+(cur?`<br>The farm you have now (${ngWho(cur)}) takes its place here, so you can swap back.`:''),'Restore it','Cancel',()=>{
      try{const L=localStorage,sw=(a,b)=>{const x=L.getItem(a),y=L.getItem(b);if(y===null)L.removeItem(a);else L.setItem(a,y);if(x===null)L.removeItem(b);else L.setItem(b,x);};
        sw(SAVE_KEY,SAVE_PREV());sw(SAVE_KEY+'_morning',SAVE_PREVM());}catch(x){}
      location.reload();});});}}

// autosave: every 30 seconds of play, on going in or out of a building, and whenever the game is closed, hidden or switched away from
// (from the first moment of play, once the drive in is over: it used to wait for the farm's letter, so a player who left in the first
// minutes came back to a title with only Begin (the careless-player bot's report). Continue runs the end of the drive first.)
let autoT=30;const canAuto=()=>S.mode==='play'&&!S.paused&&!(S.st&&S.st.done&&!$('end').hidden);
function autoSave(){if(!canAuto())return false;return saveGame(true);}
{const _mu=mindUpdate;mindUpdate=function(dt){_mu(dt);autoT-=dt;if(autoT<=0){autoT=30;autoSave();}};}
{const _er=enterRoom;enterRoom=function(){const r=_er.apply(this,arguments);setTimeout(autoSave,700);return r;};const _lr=leaveRoom;leaveRoom=function(){const r=_lr.apply(this,arguments);setTimeout(autoSave,700);return r;};}
const flushSave=()=>{if(S.mode==='play'&&!(S.st&&S.st.done&&!$('end').hidden))saveGame(true);};
addEventListener('pagehide',flushSave);addEventListener('beforeunload',flushSave);document.addEventListener('visibilitychange',()=>{if(document.hidden)flushSave();});
