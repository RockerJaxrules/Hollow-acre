/* ================= N9 test entry (n9test.js): a way aboard the No. 9 journey slice J1 for a normal player, for testing (owner:
   "give me the two night test build"; now the six-day trip). The menu's Settings page starts with "Test: ride the No. 9 (6 days)". It shows only in single
   player, past the title with a farm loaded and in play, never in the demo, and never while a trip, the night run or the story's own
   ride (Chapter Four, N9C.ride) is on. It closes the menu and boards through the trip's own boarding (n9jBoard): the porter takes the
   bags, Day 1 starts. Six days and six nights aboard, then you step down at Marrow Halt. The story's own train is not touched.
   ================= */
function n9tCan(){try{
  if(window.HOLLOW_DEMO)return false;
  if(n9Shared())return false;
  if(n9jTrip()||N9N.on||(typeof N9C==='object'&&N9C&&N9C.ride))return false;
  if($('loadScr')||!$('title')||!$('title').hidden)return false;
  return S.mode==='play';}catch(e){return false;}}
const N9T_IC='<rect x="3" y="8" width="22" height="12" fill="#e8d4a4" stroke="#24140a" stroke-width="2"/><rect x="7" y="11" width="3" height="6" fill="#a8743a"/><rect x="12" y="12" width="9" height="2" fill="#24140a"/><rect x="12" y="15" width="6" height="2" fill="#24140a"/>';
// the row, put back each time the Settings page is drawn (a group change redraws the whole page)
function n9tRow(){const bag=$('bag'),B=$('bagBody');if(!bag||!B||bag.hidden||!bag.classList.contains('m66set'))return;
  const old=$('n9tRide');if(old)old.remove();
  if(!n9tCan())return;
  const p=document.createElement('p');p.id='n9tRide';p.style.cssText='margin:0 0 10px';
  p.innerHTML=`<button class="m66row" id="n9tRideBtn" style="min-height:44px;width:100%"><svg viewBox="0 0 28 28" aria-hidden="true">${N9T_IC}</svg><span><b>Test: ride the No. 9 (6 days)</b><small>Board now: six days and six nights aboard, the whole train to walk by day, then you step down at Marrow Halt</small></span></button>`;
  B.prepend(p);
  $('n9tRideBtn').addEventListener('click',e=>{e.stopPropagation();n9tGo();});}
// (it asks first, with Cancel already chosen: one press used to board, and an accidental one cost the farm six days (the careless-
// player bot's report))
function n9tGo(){if(!n9tCan()){toast('The test ride can’t start right now.',2.6);return;}
  askFirst('<b style="color:#ffd27a">Test ride</b><br>The porter keeps your tools and the farm waits 6 days. Board?','Board','Cancel',()=>{
    if(!n9tCan()){toast('The test ride can’t start right now.',2.6);return;}
    try{SFX.page&&SFX.page();}catch(e){}
    try{m66Close();}catch(e){$('bag').hidden=true;S.paused=false;}
    setTimeout(()=>{if(!n9tCan())return;S.paused=false;n9jBoard({});},250);});}
{const _r=set7Render;set7Render=function(){const r=_r.apply(this,arguments);try{n9tRow();}catch(e){console.warn('n9t row',e);}return r;};}
