/* ================= what has the story reached: one question for everybody, behind ?v3=1 (docs/OLD_SYSTEMS.md 2; decision 126)
     v3Reached(6)               chapter 6 has begun (1 to 14)
     v3Reached('ch6')           chapter 6 is behind you
     v3Reached('ch08_window')   a promise is kept, or a step of the first chapter is done
     v3Reached('end')           the story has come to an ending; v3Ending() says which: harvest_home, keeper, burning, last_train
     v3Reached('quiet')         the Hollow is gone for good: it walked home, or the corn burned. After The Keeper and The Last Train it still stands there
   The old game kept one flag for all of this, S.bound, and reads it in 38 files for "the nights are quiet now". In the new game the flag is that last answer:
   nobody sets it, and everything that reads it is right from the dawn after Harvest Night on. An old save keeps its own. */
const REACH3_ENDS=['harvest_home','keeper','burning','last_train'],reach3Has=()=>V3.on&&typeof st3Has==='function'&&st3Has(),reach3Done=k=>!!(S.v3.chap&&S.v3.chap.done&&S.v3.chap.done[k]);
function v3Ending(){return reach3Has()&&REACH3_ENDS.find(k=>reach3Done('end_'+k))||'';}
function v3Reached(w){if(!reach3Has())return false;const ch=Math.max(1,(S.v3.chap&&S.v3.chap.ch)|0,st3Done('road')?2:1);
  if(typeof w==='number')return ch>=w;if(w==='quiet')return reach3Done('ch12_hollow')||reach3Done('end_burning');if(w==='end')return !!v3Ending();
  const m=/^ch(\d+)$/.exec(w);if(m)return ch>+m[1];return REACH3_ENDS.includes(w)?reach3Done('end_'+w):st3Done(w);}
if(V3.on){
  let was=!!S.bound;Object.defineProperty(S,'bound',{configurable:true,enumerable:true,get:()=>reach3Has()?v3Reached('quiet'):was,set:v=>{was=!!v;}});
  // the old plot took the same flag for its second chapter: it has none here, and its night scenes at Agnes's and Dunn's don't start
  {const _c=sagaChapter;sagaChapter=function(){return reach3Has()?1:_c.apply(this,arguments);};}
  {const _d=dkScene;dkScene=function(){if(!reach3Has())return _d.apply(this,arguments);};}
  v3Part('reach');
}
