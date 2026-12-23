/* ================= the rebuild's one switch, ?v3=1 (docs/V3_BUILD.md): the new valley, the new story, its cutscenes, the Keeper and the
   new crafting. Without it nothing below changes a thing: the game exactly as before. This file is only the switch, the rebuild's own
   part of the save, and a small notice board, so each part can be built in its own file and still work when another isn't there yet.
   V3.on         the switch
   v3S()         the rebuild's own save, S.v3 (kept with the farm: every key of S is saved)
   v3On(ev,fn)   hear a notice; v3Tell(ev,data) gives one. A listener that throws never stops the others
   v3Has(part)   whether a part is built (each part calls v3Part('name') once, at its end)
   A page that can't carry a query (a private test page) sets window.HOLLOW_V3=1 before the game's script. ================= */
const V3={on:false,parts:{},ev:{}};
try{V3.on=new URLSearchParams(location.search).get('v3')==='1'||window.HOLLOW_V3===1;}catch(e){}
function v3S(){if(!S.v3||typeof S.v3!=='object')S.v3={v:1};return S.v3;}
function v3On(ev,fn){(V3.ev[ev]||(V3.ev[ev]=[])).push(fn);}
function v3Tell(ev,data){if(!V3.on)return;for(const fn of V3.ev[ev]||[]){try{fn(data);}catch(e){try{console.error('v3 '+ev,e);}catch(_){}}}}
function v3Part(n){V3.parts[n]=1;}
function v3Has(n){return !!V3.parts[n];}
