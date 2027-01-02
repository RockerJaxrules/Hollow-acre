/* ================= W4, Chapter Three part C (story plan, chapter 3, beat 3): Hale's church book. "Keep the Ward, two bundles,
   and I'll show you the book." Its columns are NAME FAMILY YEAR, a line every October back to 1871; the last line is yours,
   family Marsh, the year struck through and LATE written under it in Grandpa's hand. Shown, never explained: the Ward ledger's
   paragraph that used to say all this is kept for saves that already read it. Text and ink only. ================= */
const w4S5=()=>{if(!S.w4||typeof S.w4!=='object')S.w4={};return S.w4;};
const w4Wards=()=>{try{return typeof wardDone==='function'?wardDone():0;}catch(e){return 0;}};
const w4TitheOn=()=>{try{return !!(S.st&&S.st.started&&!S.st.done);}catch(e){return false;}};
// the book shows it now; the ledger's first-open paragraph stays only for saves that already read it
setInterval(()=>{try{if(w4TitheOn()&&!S.parishRead&&!w4S5().book)S.parishRead=1;}catch(e){}},1000);
{const _t=talk;talk=function(n){const r=_t.apply(this,arguments);try{w4OnTalk5(n);}catch(e){console.warn('w4e',e);}return r;};}
function w4OnTalk5(n){if(!n||!n.def||n.def.id!=='hale'||isNight()||!w4TitheOn())return;const line=$('talkLine'),box=$('talk');if(!line||!box||box.hidden)return;const s=w4S5();
  const add=t=>line.insertAdjacentHTML('beforeend',`<br><span class="ldsay">${t}</span>`);
  if(s.book)return;
  if(w4Wards()>=2){s.bookOpen=1;add('“You kept the Ward,” says Hale. “I said I’d show you the book.” He takes it down from the lectern and opens it at the end.');return;}
  if(!s.bookTold){s.bookTold=S.day;add('“Keep the Ward,” says Hale. “Two bundles. Then I’ll show you the book.” He doesn’t say which book.');}}
setInterval(()=>{try{const s=w4S5();if(!s.bookOpen||S.mode!=='play'||!$('talk').hidden||(typeof RU!=='undefined'&&RU.on))return;s.bookOpen=0;const n=npcById('hale');
  sgtOpen(n?{x:n.x,z:n.z}:{x:P.x,z:P.z},w4Book(),'“There.” He doesn’t say anything else.',{},()=>{s.book=S.day;
    try{if(typeof fearAdd==='function')fearAdd(4,'the church book');else if(typeof mindHit==='function')mindHit(2);}catch(e){}
    try{addLore('Pastor Hale showed me the church book: a line every October back to 1871. The last line is mine, family Marsh, the year struck through. Under it, in Grandpa’s hand: LATE.');}catch(e){}});}catch(e){}},400);
if(typeof leadsHtml==='function'){const _lh=leadsHtml;leadsHtml=function(){let h=_lh.apply(this,arguments);try{const s=w4S5();if(!s.bookTold)return h;const d=!!s.book;
    const row=`<p class="ldrow${d?' lddone':''}"><b>Pastor Hale said</b> Keep the Ward, two bundles, and he’ll show me the book. (${Math.min(2,w4Wards())}/2)${d?' <span class="ldtick">✓</span>':''}</p>`;
    if(d)h=h.includes('<h4>Followed</h4>')?h.replace('<h4>Followed</h4>','<h4>Followed</h4>'+row):h+'<h4>Followed</h4>'+row;
    else h=h.replace(/(<h4>To follow<\/h4>)(<p class="jsub">Nothing right now\.<\/p>)?/,'$1'+row);}catch(e){}return h;};}
window.__w4e={s:w4S5,wards:w4Wards};
