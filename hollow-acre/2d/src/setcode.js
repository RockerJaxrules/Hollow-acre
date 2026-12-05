/* ================= The code entry on the Settings page (setcode.js). The old Settings list (menu366.js) had an "Enter a code"
   row; the settings menu rebuilt in t367 (settings367.js, set7Render) left it out, and the backpack's own Code button was hidden
   earlier (ui337.js), so on a phone there was no way to type a code (owner: "the codes button disappeared, in the backpack").
   The row sits at the top of every Settings group, above the No. 9 test row, and opens the same code box as the T key.
   ================= */
function scodeRow(){const bag=$('bag'),B=$('bagBody');if(!bag||!B||bag.hidden||!bag.classList.contains('m66set'))return;
  if($('scodeRow'))return;
  const p=document.createElement('p');p.id='scodeRow';p.style.cssText='margin:0 0 10px';
  const ic=(typeof M66_IC==='object'&&M66_IC&&M66_IC.code)||'';
  p.innerHTML=`<button class="m66row" id="scodeBtn" style="min-height:44px;width:100%"><svg viewBox="0 0 28 28" aria-hidden="true">${ic}</svg><span><b>Enter a code</b><small>From a friend, or one of the game's own</small></span></button>`;
  B.prepend(p);
  $('scodeBtn').addEventListener('click',e=>{e.stopPropagation();try{SFX.page&&SFX.page();}catch(_){}
    try{m66Close();}catch(_){try{$('bag').hidden=true;S.paused=false;}catch(__){}}
    setTimeout(()=>{try{if(typeof cheatOpen==='function')cheatOpen();}catch(_){}},80);});}
{const _r=set7Render;set7Render=function(){const r=_r.apply(this,arguments);try{scodeRow();}catch(e){console.warn('scode row',e);}return r;};}
