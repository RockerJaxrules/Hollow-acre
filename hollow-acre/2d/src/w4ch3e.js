/* ================= W4, Chapter Three part E (story plan, chapter 3, beat 8): the Tithe House. Silas, digging, nods down Mill Road:
   "You'll want to see your house." Its door, nailed shut a hundred and fifty times, shows close the first time you look at it:
   every nail head stamped CHARROW IRONWORKS (Charrow's second thread, after Doc Ashby's mill). Wood and iron only. ========== */
const w4S7=()=>{if(!S.w4||typeof S.w4!=='object')S.w4={};return S.w4;};
const w4TitheOn7=()=>{try{return !!(S.st&&S.st.started&&!S.st.done);}catch(e){return false;}};
{const _t=talk;talk=function(n){const r=_t.apply(this,arguments);try{w4OnTalk7(n);}catch(e){console.warn('w4g',e);}return r;};}
function w4OnTalk7(n){if(!n||!n.def||n.def.id!=='silas'||isNight()||!w4TitheOn7())return;const line=$('talkLine'),box=$('talk');if(!line||!box||box.hidden)return;const s=w4S7();
  if(s.silasHouse||(S.st.seen&&S.st.seen.tithe))return;s.silasHouse={d:S.day,n:typeof ldName==='function'?ldName(n):'Silas'};
  line.insertAdjacentHTML('beforeend','<br><span class="ldsay">“You’ll want to see your house,” says Silas. He nods down Mill Road and goes back to his digging.</span>');
  try{if(typeof ldTell==='function')ldTell({x:TITHE.x,z:TITHE.z+3});}catch(e){}}
// the door: the first time you look at it in the Tithe chapter, you see the nails close
{const it=interact.find(i=>{try{return Math.abs(i.x-TITHE.x)<.01&&Math.abs(i.z-(TITHE.z-1.15))<.01&&i.label()==='Door';}catch(e){return false;}});
 if(it){const _a=it.act;it.act=function(){const s=w4S7();if(w4TitheOn7()&&S.day<20&&!s.nails){s.nails=S.day;
     sgtOpen({x:TITHE.x,z:TITHE.z-1.15},w4Nails(),'Nailed shut, from the outside. The nail heads are warm.',{},()=>{try{if(typeof fearAdd==='function')fearAdd(3,'the nails');else if(typeof mindHit==='function')mindHit(3);}catch(e){}
       try{addLore('Every nail in the Tithe House door is stamped CHARROW IRONWORKS.');}catch(e){}});return;}
   return _a.apply(this,arguments);};}}
if(typeof leadsHtml==='function'){const _lh=leadsHtml;leadsHtml=function(){let h=_lh.apply(this,arguments);try{const s=w4S7(),rows=[];
    if(s.silasHouse&&!(S.st.seen&&S.st.seen.tithe))rows.push(`<p class="ldrow"><b>${s.silasHouse.n} said</b> I’ll want to see my house. He nodded down Mill Road.</p>`);
    if(s.nails&&!s.charrow)rows.push('<p class="ldrow"><b>I saw</b> Every nail in the Tithe House door is stamped CHARROW IRONWORKS.</p>');
    if(rows.length)h=h.replace(/(<h4>To follow<\/h4>)(<p class="jsub">Nothing right now\.<\/p>)?/,'$1'+rows.join(''));}catch(e){}return h;};}
window.__w4g={s:w4S7};
