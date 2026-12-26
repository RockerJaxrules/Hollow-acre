/* ================= the valley's plants, redrawn, behind ?v3=1 (docs/V3_BUILD.md; the owner's orders of Dec 25: no old art left in).
   Written by tools/art2x/reset/plants.py install from the pictures in spr/v3/plants/ (art: plants_f.py). Do not edit by hand.
   An old tree keeps its place, its solid part and what it does; only its picture changes: one of three of the new kind, chosen by where it
   stands. Under it, on the ground, its own shadow (into the sun's layer by day, flat under a grey sky) and its own fallen leaves; a little
   wind now and then (its outer clusters 1 px over for a moment, each tree at its own time); felled, it leaves its own stump.
   P3OLD   old name: kind
   P3TAB   piece: [w, h, foot x, foot y, touch, ground w, ground h, ground foot x, ground foot y]; touch = [[x0, x1, y], ...], the px that
           stand on the ground (spr/v3/touch.json's form); the ground is the shadow's and the fallen leaves' canvas, anchored at the foot
   P3WOOD  stump_<wood> and log_<wood>: [w, h, foot x, foot y, touch]; P3COL kind: [dark, light] for the chips and leaves of a chop
   ================= */
const P3OLD={"maple_gold":"maple_gold","maple_gold_b":"maple_gold","maple_green":"maple_green","maple_green_b":"maple_green","maple_red":"maple_red","maple_red_b":"maple_red","oak_green":"oak_green"};
const P3TAB={"maple_gold_a":[168,196,84,188,[[71,76,191],[77,78,190],[79,81,189],[82,83,188],[87,88,188],[89,90,189],[91,94,190],[95,97,191],[98,98,190]],190,70,81,24],"maple_gold_b":[168,196,84,188,[[78,78,189],[79,79,190],[80,81,191],[82,87,192],[88,89,191],[90,90,189]],190,70,81,24],"maple_gold_c":[168,196,84,188,[[79,79,189],[80,81,190],[82,83,191],[84,89,192],[90,90,191],[91,91,190]],190,70,81,24],"maple_green_a":[168,196,84,188,[[71,76,191],[77,78,190],[79,81,189],[82,83,188],[87,88,188],[89,90,189],[91,94,190],[95,97,191],[98,98,190]],190,70,81,24],"maple_green_b":[168,196,84,188,[[78,78,189],[79,79,190],[80,81,191],[82,87,192],[88,89,191],[90,90,189]],190,70,81,24],"maple_green_c":[168,196,84,188,[[79,79,189],[80,81,190],[82,83,191],[84,89,192],[90,90,191],[91,91,190]],190,70,81,24],"maple_red_a":[168,196,84,188,[[71,76,191],[77,78,190],[79,81,189],[82,83,188],[87,88,188],[89,90,189],[91,94,190],[95,97,191],[98,98,190]],190,70,81,24],"maple_red_b":[168,196,84,188,[[78,78,189],[79,79,190],[80,81,191],[82,87,192],[88,89,191],[90,90,189]],190,70,81,24],"maple_red_c":[168,196,84,188,[[79,79,189],[80,81,190],[82,83,191],[84,89,192],[90,90,191],[91,91,190]],190,70,81,24],"oak_green_a":[184,176,92,168,[[74,74,170],[75,81,171],[82,85,170],[86,88,169],[89,91,168],[96,98,168],[99,102,169],[103,106,170],[107,111,171],[112,112,170]],190,70,81,24],"oak_green_b":[184,176,92,168,[[86,86,169],[87,87,170],[88,90,171],[91,99,172],[100,101,171],[102,102,170],[103,103,169]],190,70,81,24],"oak_green_c":[184,176,92,168,[[87,87,169],[88,89,170],[90,92,171],[93,100,172],[101,102,171],[103,103,170],[104,104,169]],190,70,81,24]};
const P3WOOD={"stump_maple":[64,40,32,34,[[18,18,37],[19,22,38],[23,25,37],[26,27,36],[28,29,35],[32,33,35],[34,35,36],[36,38,37],[39,42,38],[43,43,37],[44,44,36]]],"log_maple":[110,38,52,32,[[10,10,30],[11,11,32],[12,13,33],[14,52,32],[53,90,31],[91,92,30]]],"log_maple_shadow":[116,44,56,35],"stump_oak":[64,40,32,34,[[12,12,37],[13,17,38],[18,22,37],[23,25,36],[26,28,35],[33,35,35],[36,37,36],[38,41,37],[42,48,38],[49,49,37],[50,50,36]]],"log_oak":[118,44,56,38,[[9,9,36],[10,10,37],[11,11,38],[12,13,39],[14,44,38],[45,76,37],[77,98,36]]],"log_oak_shadow":[124,50,60,41]};
const P3COL={"maple_gold":["#8a5d2c","#dfc068"],"maple_green":["#4c5f3b","#dfc068"],"maple_red":["#77292d","#c86545"],"oak_green":["#435532","#cc8646"]};
const P3={live:[],t:0,sun:{},seen:0};
function p3img(src){if(IMG[src])return;const im=new Image();im.onload=()=>{IMG[src]=im;};
  im.onerror=()=>{if(typeof PACK!=='undefined'&&PACK[src]&&im.src!==PACK[src]){im.src=PACK[src];return;}console.warn('no art: '+src);};im.src=src+'?b='+BUILD_ID;}
function p3spr(key,file,w,h,x,y,more){const m=Object.assign({src:'spr/v3/plants/'+file+'.png',fw:w,fh:h,ax:x,ay:y,foot:[0,0,0,0]},more||{});SPR[key]=m;
  for(const s of [m.src,m.moon])if(s)p3img(s);return m;}
const p3kind=k=>k.slice(4,-2);
function p3pick(spr,x,z){const k=P3OLD[spr];return k?'v3p_'+k+'_'+'abc'[(hash(x*7|0,z*11|0)*3|0)%3]:null;}
function p3take(e){const p=p3pick(e.spr,e.x,e.z);if(!p||!SPR[p])return;e.spr=p;e.p3=p;e.p3ph=1+hash(e.x*13|0,e.z*7|0)*997;P3.live.push(e);}
// the sun's layer takes a shadow as a dark mask (it is laid over the ground at the sun's own strength): the drawn shadow, solid where it is full
function p3sun(key){if(P3.sun[key]!==undefined)return P3.sun[key];const m=SPR[key+'_sh'],im=m&&IMG[m.src];if(!im||!im.width)return null;
  const c=document.createElement('canvas');c.width=m.fw;c.height=m.fh;const g=c.getContext('2d');g.drawImage(im,0,0);const d=g.getImageData(0,0,m.fw,m.fh),D=d.data;
  for(let i=0;i<D.length;i+=4){const a=D[i+3];D[i]=10;D[i+1]=18;D[i+2]=6;D[i+3]=a>64?255:a>0?130:0;}g.putImageData(d,0,0);return P3.sun[key]=c;}
if(V3.on){
  for(const [k,q] of Object.entries(P3TAB)){const [w,h,x,y,t,gw,gh,gx,gy]=q,x0=Math.min(...t.map(r=>r[0])),x1=Math.max(...t.map(r=>r[1])),wd=P3WOOD[(k.startsWith('oak')?'stump_oak':'stump_maple')],
      foot=[(x0-x)/PPM,-.1,(x1-x)/PPM,0],sk='stump_'+(k.startsWith('oak')?'oak':'maple');
    p3spr('v3p_'+k,k,w,h,x,y,{foot,moon:'spr/v3/plants/'+k+'_moon.png',touch:t});p3spr('v3p_'+k+'_w',k+'_w',w,h,x,y,{foot,moon:'spr/v3/plants/'+k+'_moon.png',touch:t});
    p3spr('v3p_'+k+'_sh',k+'_shadow',gw,gh,gx,gy);p3spr('v3p_'+k+'_lv',k+'_leaves',gw,gh,gx,gy);
    const sx0=Math.min(...wd[4].map(r=>r[0])),sx1=Math.max(...wd[4].map(r=>r[1])),sf=[(sx0-wd[2])/PPM,-.1,(sx1-wd[2])/PPM,0];
    for(const n of ['v3p_'+k,'v3p_'+k+'_w'])p3spr('stump_of_'+n,sk,wd[0],wd[1],wd[2],wd[3],{foot:sf,moon:'spr/v3/plants/'+sk+'_moon.png',touch:wd[4]});
    const c=P3COL[k.slice(0,-2)];if(c){if(typeof TREE_COL!=='undefined')TREE_COL['v3p_'+k]=TREE_COL['v3p_'+k+'_w']=c;if(typeof LEAF_COL!=='undefined')LEAF_COL['v3p_'+k]=LEAF_COL['v3p_'+k+'_w']=[c[1],c[0]];}}
  for(const w of ['maple','oak']){const q=P3WOOD['log_'+w];p3spr('v3p_log_'+w,'log_'+w,q[0],q[1],q[2],q[3],{moon:'spr/v3/plants/log_'+w+'_moon.png',touch:q[4]});
    const s=P3WOOD['log_'+w+'_shadow'];p3spr('v3p_log_'+w+'_sh','log_'+w+'_shadow',s[0],s[1],s[2],s[3]);}
  // every tree the valley puts down under an old name, from here on; and any already down
  {const _o=obj;obj=function(spr,x,z,o){const e=_o.apply(this,arguments);if(P3OLD[spr])p3take(e);return e;};}
  for(const e of OBJ)if(P3OLD[e.spr])p3take(e);
  // the wind: now and then, each tree at its own moment, its outer clusters 1 px over for a moment
  {const _u=update;update=function(dt){const r=_u.apply(this,arguments);P3.t+=dt;const t=P3.t;
      for(const o of P3.live){if(o.hide||o.rock||o.tilt||(o.spr!==o.p3&&o.spr!==o.p3+'_w'))continue;const per=6.5+(o.p3ph%5),f=((t+o.p3ph)%per)/per,k=f<.05?o.p3+'_w':o.p3;if(o.spr!==k)o.spr=k;}return r;};}
  // its shadow and its fallen leaves, on the ground
  {const _cs=castShadow;castShadow=function(o,X,Y){if(!o.p3)return _cs.apply(this,arguments);drawSpr(o.p3+'_lv',X,Y);const s=DX.sun;
      if(s&&s.lamp)return _cs.apply(this,arguments);
      if(s){const c=p3sun(o.p3),m=SPR[o.p3+'_sh'];if(c){const g=DX.sg;g.setTransform(1,0,0,1,0,0);g.drawImage(c,Math.round(X)-m.ax,Math.round(Y)-m.ay);}return;}
      drawSpr(o.p3+'_sh',X,Y);};}
  v3Part('plants3');}
