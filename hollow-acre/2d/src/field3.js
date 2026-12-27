/* ================= Grandpa's field, gone wild, behind ?v3=1 (decision 135)
   The old field's weeds and stones went when the new valley was built over them (valley3.js, val3Sweep), but the squares still counted them as lying there,
   and the hoe passed over 254 of 312. Here the field is laid out anew once the valley stands. A square shows what lies on it, or it can be hoed.
     - about half of the squares are grown over, in clumps: a clear patch inside the gate and on the house's side, big enough for the nine squares of the first
       lesson with a ring round them; from there outward thicker. A clump is mostly weeds with a stone or a twig in it. Holes everywhere. Never on a path, never on a place the story uses;
     - weeds are pulled for fibre (with a sickle or a machete the ones beside them come too), a stone breaks under the pick, a twig is wood for the axe;
     - the save keeps each square's thing by its own name, not by the new drawing's (plants3.js), and it lies there again when you come back. A save from before
       this has an empty field in it: that one grows over once, except where you had tilled or planted. */
const FD3={share:.47,stone:.2,twig:.17,n:0,
  clear:(x,z)=>{const g=v3At('farm_field','gate')||{x:-24.8,z:-21.8},e=FIELD.z0+FIELD.h,q=(cx,cz,a,b)=>Math.hypot((x-cx)/a,(z-cz)/b);return Math.min(q(g.x+.3,e-.5,4.2,4.6),q(FIELD.x0+FIELD.w-1.5,e-.5,3.2,3.2));},   // 1 on its edge
  // a slow, smooth unevenness, 0 to 1, a few squares across: what makes clumps of it
  wave:(x,z,k,s)=>{const X=x/s+k*17.3,Z=z/s-k*9.1,i=Math.floor(X),j=Math.floor(Z),f=X-i,h=Z-j,u=f*f*(3-2*f),v=h*h*(3-2*h),n=(a,b)=>hash(a*31+k*7,b*17+k*13);return (n(i,j)*(1-u)+n(i+1,j)*u)*(1-v)+(n(i,j+1)*(1-u)+n(i+1,j+1)*u)*v;}};
// where nothing may lie: paths, whatever stands there already, and every place the story knows by name
function fd3Free(t){if(t3Way(t.x,t.z)!==FD3.soil)return false;const p={x:t.x,z:t.z};collide(p,.3);if(Math.hypot(p.x-t.x,p.z-t.z)>.02)return false;
  for(const id in PLACE_MARKS)for(const m of Object.values(PLACE_MARKS[id]))if(Array.isArray(m)&&typeof m[0]==='number'&&typeof m[1]==='number'&&Math.hypot(m[0]-t.x,m[1]-t.z)<1.3)return false;return true;}
// how long a straight run this square stands in, along its row or its column, counting the squares f says yes to; and what lies round it: [stones and twigs, weeds]
const fd3Run=(M,q,f)=>Math.max(...[[1,0],[0,1]].map(([a,b])=>{let n=1;for(const s of[1,-1])for(let k=1;;k++){const o=M.get(tileAt(q.t.i+a*k*s,q.t.j+b*k*s));if(!o||!f(o))break;n++;}return n;}));
const fd3Round=(M,q)=>{const r=[0,0];for(let a=-1;a<2;a++)for(let b=-1;b<2;b++){const o=(a||b)&&M.get(tileAt(q.t.i+a,q.t.j+b));if(o&&o.k)r[o.k==='weeds'?1:0]++;}return r;};
const fd3Off=(i,j)=>(hash(i,j)<.5?-1:1)*(2+hash(j+5,i+3)*3)/PPM;   // 2 to 5 pixels off the middle, one way or the other
// (nor on the planks over the stream, or so near that it would hang over them)
const fd3Dry=t=>{for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)if(T3.deck.has(t3DK(t.x+a,t.z+b))||t3InWet(t.x+a*.7,t.z+b*.7))return false;return true;};
function fd3Lay(){const L=[],W={},M=new Map();for(const t of tiles){const w=t3Way(t.x,t.z);W[w]=(W[w]||0)+1;}FD3.soil=+Object.keys(W).sort((a,b)=>W[b]-W[a])[0];   // (the ground counts the tilled soil as a way of its own: a path is what differs from it)
  for(const t of tiles){if(t.parcel||t.gh||t.tilled||t.crop)continue;t.debris=null;const c=FD3.clear(t.x,t.z);if(c>1&&fd3Free(t)&&fd3Dry(t)){const q={t,c};L.push(q);M.set(t,q);}}
  const far=Math.max(...L.map(q=>q.c)),N=Math.round(tiles.filter(t=>!t.parcel&&!t.gh).length*FD3.share);let n=0;
  // which squares: in clumps, thicker outward, with holes: never more than four full ones in a straight run
  for(const q of L){q.d=(q.c-1)/(far-1);q.s=FD3.wave(q.t.x,q.t.z,1,3.1)*1.6+hash(q.t.i*7,q.t.j*11)*.1+q.d*.3;q.o=hash(q.t.i*13,q.t.j*7)+q.d*.7;}
  for(const q of L.sort((a,b)=>b.s-a.s))if(n<N&&fd3Run(M,q,o=>o.k)<=(hash(q.t.i*3+1,q.t.j*5)<.25?3:4)){q.k='weeds';n++;}
  // what on them: weeds, and here and there among them a stone or a twig, more of them outward: never three of a kind in a row, always weeds round it
  const left={rock:Math.round(n*FD3.stone),twig:Math.round(n*FD3.twig)},A=L.filter(q=>q.k);
  for(const q of A.filter(q=>q.d>.12).sort((a,b)=>b.o-a.o)){let k=hash(q.t.i*5+2,q.t.j*3)<FD3.stone/(FD3.stone+FD3.twig)?'rock':'twig';if(!left[k])k=k==='rock'?'twig':'rock';if(!left[k])break;
    const [c,w]=fd3Round(M,q);if(c>2||w<=c||fd3Run(M,q,o=>o.k===k)>2)continue;q.k=k;left[k]--;}
  for(const q of A)if(q.k!=='weeds'&&!fd3Round(M,q)[1])q.k='weeds';
  for(const q of A.sort((a,b)=>a.t.z-b.t.z)){const {t}=q,{i,j}=t;makeDebris(q.k==='twig'?'twig':q.k+'_'+(hash(i*5,j*3)*2|0),t.x+fd3Off(i*7+1,j*3),t.z+.17+fd3Off(i*3,j*7+2),t);}
  FD3.n=n;CGRID.dirty=true;if(typeof NAV!=='undefined')NAV.sig='';}
if(V3.on){
  const REACH={sickle:1.6,machete:2.6},off=o=>{o.hide=true;o.goneDay=S.day;const i=circles.indexOf(o.col);if(i>=0)circles.splice(i,1);};
  // four fallen twigs (tools/art2x/field/twigs.py)
  const TW={a:[34,22,17,17],b:[32,22,16,17],c:[34,22,16,15],d:[30,20,15,13]};for(const k in TW)p3spr('v3p_twig_'+k,'twig_'+k,...TW[k]);
  {const _m=makeDebris;makeDebris=function(spr,x,z,t){const o=_m.apply(this,arguments),it=interact[interact.length-1];o.fd0=spr;if(!it||it.x!==x||it.z!==z)return o;const on=it.on;it.on=()=>!FD3.skip&&on();
    if(o.debris==='twig'){o.spr='v3p_twig_'+'abcd'[hash(x*7|0,z*11|0)*4|0];o.flip=hash(x*3|0,z*5|0)<.5;
      it.label=()=>'Chop';it.act=()=>{if(P.anim||typeof shGo==='function'&&shGo('axe',o,()=>it.act(),axeCost())||!spend(axeCost()))return;faceTo(o.x,o.z);startAnim('axe',.5,null,()=>{SFX.thud(0,.25);burst(o.x,o.z,9,'#7d5636',1.3,.6,2);off(o);addInv('wood',2);updateHud();});};}
    if(o.debris==='weeds'){const a=it.act;it.act=function(){const free=!P.anim;a.apply(this,arguments);const r=S.gear&&REACH[S.gear.weapon];if(!free||!P.anim||!r)return;
      setTimeout(()=>{for(const s of tiles){const q=s.debris;if(!q||q===o||q.hide||q.debris!=='weeds'||Math.hypot(q.x-o.x,q.z-o.z)>=r)continue;off(q);addInv('fiber');burst(q.x,q.z,8,'#4a8a32',1.2,.6,2);}updateHud();},470);};}
    return o;};}
  // the hoe in your hand and a bare square straight ahead: that is what you mean, not the stone beside it
  {const _c=computeContext;computeContext=function(){const r=_c.apply(this,arguments);if(!r||S.room||!/^(Pull|Break|Chop)$/.test(r.label)||heldKind()!=='hoe')return r;
    const t=tileAt(Math.floor(P.x+P.fx*.8-FIELD.x0),Math.floor(P.z+P.fz*.8+.1-FIELD.z0));if(!t||t.tilled||t.crop||t.debris&&!t.debris.hide)return r;
    FD3.skip=true;let q;try{q=_c.apply(this,arguments);}finally{FD3.skip=false;}return q&&q.label==='Till'?q:r;};}
  fieldDebris=()=>{};{const _b=val3Boot;val3Boot=function(){const was=VAL3.built,r=_b.apply(this,arguments);if(!was)fd3Lay();return r;};}
  {const _d=saveData;saveData=function(){const d=_d.apply(this,arguments);try{d.fdeb=fdBase().map(t=>{const o=t.debris;return t.gh||!o||o.stumpOf||!FD_SPR.test(o.fd0||o.spr)?0:[o.fd0||o.spr,+o.x.toFixed(3),+o.z.toFixed(3)];});d.fdeb3=1;}catch(e){}return d;};}
  {const _l=loadGame;loadGame=function(d){if(d&&d.fdeb&&!d.fdeb3){d=Object.assign({},d);delete d.fdeb;}const r=_l.call(this,d),O=new Set(OBJ);for(const t of tiles)if(t.debris&&!t.parcel&&!O.has(t.debris))t.debris=null;return r;};}
  v3Part('field');
}
