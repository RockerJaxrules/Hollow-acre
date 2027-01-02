/* ================= what was still left standing of the old valley, behind ?v3=1 (the owner's decisions 215, 217): things that had gone out of sight but
   could still be touched, and the last old pictures on the ground. tools/v3/objects.js lists everything that stands anywhere, tools/v3/test_world.js
   fails when something old comes back.
   ================= */
if(V3.on){
  // at the back wall of Coyle's store one could still look at a board that hasn't hung there since the store was drawn anew (Caitlyn's own hangs by the door, chap3.js)
  {const i=interact.findIndex(i=>/w4BoardOpen\(\)/.test(String(i.act)));if(i>=0)interact.splice(i,1);}
  // the cat of the old errand sat in the corn and never moved again: the new story has no such errand, so she isn't there
  {const _c=catUpdate;catUpdate=function(){if(S.cat==='lost'||S.cat==='home'){cat.vis=false;return;}return _c.apply(this,arguments);};cat.vis=false;}
  // a fallen twig in the woods is one of the field's four (field3.js), not the old one
  {const twig=o=>{if(o&&o.spr==='twig'){const k='v3p_twig_'+'abcd'[hash(o.x*7|0,o.z*11|0)*4|0];if(SPR[k]){o.spr=k;o.flip=hash(o.x*3|0,o.z*5|0)<.5;}}return o;},all=()=>{for(const o of OBJ)twig(o);};
    const _o=obj;obj=function(){return twig(_o.apply(this,arguments));};const _b=val3Boot;val3Boot=function(){const r=_b.apply(this,arguments);all();return r;};all();}
  v3Part('world3');
}
