/* ================= the benches and what they make, each drawn for itself, behind ?v3=1 (the owner's decisions 151, 153 and 191). One drawing for a thing wherever you meet
   it: standing in the room or the yard, turned, by lamplight, in the hand while you look for its place, and small in every list. The sheets and the table below come from
   tools/art2x/pieces/make.py; nothing here draws.
   PC3.T.<sheet>   name: [x,y,w,h,foot x,foot y] on spr/v3/pieces_<sheet>.png. <name>_e _w _bk _r its other sides, _n by lamplight, +moon its cold edge by night, +i its list picture.
                   The names are the game's own with a 3 behind (in_desk3, in_table3): whoever asks for /^in_desk/ or /^in_table/ in the house still finds one
   PC3_FP          the ground each side covers, [wide, deep] in paces, by the sprite's name
   Other rooms keep their own furniture: only what you make, place and carry is changed here, never a sprite's picture under its old name.
   An old save: a piece that was set down when it was smaller (nothing says g:1 on it) keeps its place, can be used and moved as ever, and grows only as far as there is room. It never
   closes a way that was open and never reaches into a wall or a neighbour (pc3Grow). Anything you set down now stands on its whole ground. ================= */
const PC3={T:{},fresh:false,OUT:.56,in:{}};
PC3.T.bench={'bench3_work':[392,232,110,96,55,86],'bench3_work+moon':[0,334,110,96],'bench3_work+i':[308,620,32,32],'bench3_furn':[104,620,102,84,49,73],'bench3_furn+moon':[206,620,102,84],'bench3_furn+i':[340,620,32,32],'bench3_lamp':[110,334,96,96,47,88],'bench3_lamp+moon':[206,334,96,96],'bench3_lamp_n':[302,334,96,96,47,88],'bench3_lamp+i':[372,620,32,32],'bench3_farm':[102,430,102,94,50,86],'bench3_farm+moon':[204,430,102,94],'bench3_farm_e':[0,0,60,122,28,112],'bench3_farm_e+moon':[60,0,60,122],'bench3_farm_bk':[306,430,102,94,50,86],'bench3_farm_bk+moon':[408,430,102,94],'bench3_farm+i':[404,620,32,32],'bench3_forge':[0,122,108,110,52,100],'bench3_forge+moon':[108,122,108,110],'bench3_forge_e':[248,0,82,116,30,102],'bench3_forge_e+moon':[330,0,82,116],'bench3_forge_bk':[216,122,108,110,56,100],'bench3_forge_bk+moon':[324,122,108,110],'bench3_forge+i':[436,620,32,32],'bench3_sew':[384,526,104,92,54,82],'bench3_sew+moon':[0,620,104,92],'bench3_sew+i':[468,620,32,32],'bench3_brew':[398,334,102,96,52,88],'bench3_brew+moon':[0,430,102,96],'bench3_brew+i':[0,712,32,32],'bench3_press':[0,232,88,102,34,92],'bench3_press+moon':[88,232,88,102],'bench3_press+i':[32,712,32,32],'bench3_still':[176,232,108,100,52,90],'bench3_still+moon':[284,232,108,100],'bench3_still+i':[64,712,32,32],'bench3_butcher':[0,526,96,94,47,86],'bench3_butcher+moon':[96,526,96,94],'bench3_butcher_e':[120,0,64,120,30,110],'bench3_butcher_e+moon':[184,0,64,120],'bench3_butcher_bk':[192,526,96,94,47,86],'bench3_butcher_bk+moon':[288,526,96,94],'bench3_butcher+i':[96,712,32,32]};
PC3.T.house={};
PC3.T.small={};
const PC3_FP={bench3_work:[2.7,.6],bench3_furn:[2.3,.6],bench3_lamp:[2.3,.6],bench3_farm:[2.6,.6],bench3_farm_e:[1.3,1.15],bench3_forge:[2.9,.65],bench3_forge_e:[1.25,1.2],bench3_sew:[2.7,.6],bench3_brew:[2.5,.65],bench3_press:[1.9,.6],
  bench3_still:[2.9,.65],bench3_butcher:[2.4,.6],bench3_butcher_e:[1.1,1.4]};
const PC3_BENCH={work:'bench3_work',farm:'bench3_farm',furnace:'bench3_forge',furn:'bench3_furn',lamp:'bench3_lamp',armor:'bench3_sew',brew:'bench3_brew',press:'bench3_press',still:'bench3_still',butcher:'bench3_butcher'};
const pc3Base=spr=>String(spr||'').split('~')[0];
function pc3Fp(spr){const b=pc3Base(spr);return PC3_FP[b]||PC3_FP[b.replace(/_(bk|w)$/,(m,q)=>q==='w'?'_e':'')]||null;}
// the ground a piece takes: from the old rectangle O outwards to the new one N, each side as far as it may. L: what else is solid there; W: the room's walls, or none
function pc3Grow(O,N,L,W){const G=PC3.OUT,r={x0:Math.min(O.x0,N.x0),x1:Math.max(O.x1,N.x1),z0:Math.min(O.z0,N.z0),z1:N.z1};
  const near=(q,a,b)=>q[a]<O[b]+G&&q[b]>O[a]-G,cap=(old,nw,edge)=>{const g0=old-edge,g1=nw-edge;return g0>=G&&g1<G?Math.min(old,edge+G):g1<0?Math.min(old,edge):nw;};   // all as if growing towards minus
  for(const q of W?L.concat([{x0:-1e6,x1:W.x0,z0:-1e6,z1:1e6},{x0:W.x1,x1:1e6,z0:-1e6,z1:1e6},{x0:-1e6,x1:1e6,z0:-1e6,z1:W.z0}]):L){
    if(near(q,'z0','z1')){if(q.x1<=O.x0+.02)r.x0=Math.max(r.x0,cap(O.x0,r.x0,q.x1));if(q.x0>=O.x1-.02)r.x1=Math.min(r.x1,-cap(-O.x1,-r.x1,-q.x0));}
    if(near(q,'x0','x1')&&q.z1<=O.z0+.02)r.z0=Math.max(r.z0,cap(O.z0,r.z0,q.z1));}
  return r;}
if(V3.on){
// ---------------------------------------------------------------- the pictures: the table at once, the pixels when their sheet is in
for(const k in PC3.T){const T=PC3.T[k],names=Object.keys(T);if(!names.length)continue;
  for(const n of names){const [,,w,h,ax,ay]=T[n];if(n.includes('+'))continue;SPR[n]={src:'mem:'+n,fw:w,fh:h,ax,ay,foot:[0,0,0,0]};if(T[n+'+moon'])SPR[n].moon='mem:'+n+'+moon';}
  img3('spr/v3/pieces_'+k+'.png',im=>{for(const n of names){const [x,y,w,h]=T[n],c=document.createElement('canvas');c.width=w;c.height=h;c.getContext('2d').drawImage(im,x,y,w,h,0,0,w,h);IMG['mem:'+n]=c;
      if(n.endsWith('+i')){const b=n.slice(0,-2);SPR['icon32_'+b]={src:'mem:'+n,fw:32,fh:32,ax:16,ay:32,foot:[0,0,0,0]};ICON[b]=c.toDataURL();BN3.img[b]=null;}}
    PC3.in[k]=1;pc3Painted();try{if(S.mode==='play')renderHotbar();}catch(e){}});}
// what stands in the valley is told its size; a list its picture
const icon=(v,k,i)=>{for(const d of BN3.R[v]||[])if(d.k===k)d.icon=i;CRAFT_ICON[k]=i;};
if(PC3.T.bench.bench3_work)for(const k in PC3_BENCH){const s=PC3_BENCH[k],d=BENCHES.find(b=>b[0]===k);if(!d||!BN3_B[k])continue;
  PC3['b:'+k]=(BENCH_FP[k]||PC3_FP[s]).slice();BENCH_FP[k]=PC3_FP[s];d[1]=BN3_B[k].art=CRAFT_ART['b_'+k]=s;if(k!=='work')icon('b_kit',k,s);}
}
// a finish asked for before the wood was there (a save that opens faster than the sheet comes)
function pc3Painted(){for(const o of OBJ){const p=o.furnKey&&(S.furnPlaced||[]).find(q=>q.k===o.furnKey&&q.x===o.bx&&q.z===o.z);if(p&&p.fin&&p.fin!=='natural'&&!String(o.spr).includes('~'))o.spr=finishSpr(o.spr,p.fin);}}
if(V3.on){
// ---------------------------------------------------------------- its ground
// everything solid near a piece but itself: walls, trunks, and the other pieces, also those that are only about to be set down
const solids=(x,z,own,room)=>{const L=[],n=(a,b,c,d)=>a<x+5&&c>x-5&&b<z+5&&d>z-5&&L.push({x0:a,z0:b,x1:c,z1:d});for(const r of rects)if(r!==own)n(r.x0,r.z0,r.x1,r.z1);for(const c of circles)n(c.x-c.r,c.z-c.r,c.x+c.r,c.z+c.r);
  for(const s of segs)n(Math.min(s.x1,s.x2)-(s.r||.15),Math.min(s.z1,s.z2)-(s.r||.15),Math.max(s.x1,s.x2)+(s.r||.15),Math.max(s.z1,s.z2)+(s.r||.15));
  const it=(px,pz,f)=>{if(f&&(px!==x||pz!==z))n(px-f[0]/2,pz-f[1],px+f[0]/2,pz);};
  if(room==='cabin')for(const p of S.furnPlaced||[])if(!(FURN[p.k]&&FURN[p.k][4]))it(p.x,p.z,(PC3['f:'+p.k]&&!p.g?furnFoot0:furnFoot)(p.k,p.rot));
  if(!room)for(const k in BENCH_POS)if(S.benches[k])it(BENCH_POS[k].x,BENCH_POS[k].z,PC3['b:'+k]||BENCH_FP[k]);
  for(const q of sto3Things())if((q.room||null)===(room||null)){const d=STO3_DEF[q.k];if(d&&!d.wall&&!d.flat)it(q.x,q.z,PC3['t:'+q.k]||d.fp);}return L;};
// r: the solid the game has just made for it; o0: the ground it had when it was smaller
const lay=(r,x,z,spr,o0,g,room)=>{const f=pc3Fp(spr);if(!r||!f)return;const R=room&&ROOMS[room],box=(w,d)=>({x0:x-w/2,x1:x+w/2,z0:z-d,z1:z-.02}),N=box(f[0],f[1]);Object.assign(r,g?N:pc3Grow(box(o0[0],o0[1]),N,solids(x,z,r,room),R?{x0:R.ox,x1:R.ox+R.w,z0:R.oz}:null));CGRID.dirty=true;};
// set down by hand: startPlace has just checked the whole ground
{const _s=startPlace;startPlace=function(spec){const d=spec&&spec.done;if(d&&!spec._pc3){spec._pc3=1;spec.done=function(){PC3.fresh=true;try{return d.apply(this,arguments);}finally{PC3.fresh=false;}};}const r=_s.apply(this,arguments);size();return r;};}
// the preview: as large as the side it shows
const size=()=>{const sp=PLACE.on&&PLACE.spec,f=sp&&pc3Fp(sp.spr);if(f){sp.w=f[0];sp.d=f[1];}};
{const _r=placeRotate;placeRotate=function(){const r=_r.apply(this,arguments);size();return r;};}
{const _p=placeBench;placeBench=function(k,x,z){const g=PC3.fresh||!!(BENCH_POS[k]&&BENCH_POS[k].g),out=_p.apply(this,arguments),m=BENCH_MADE[k],p=BENCH_POS[k],o=m&&m.objs[0];if(!o||!pc3Fp(o.spr)||!p)return out;if(g)p.g=1;if(SPR[o.spr+'_n'])o.night=o.spr+'_n';
    const o0=PC3['b:'+k],t=/_(e|w)$/.test(o.spr);lay(m.rects[0],p.x,p.z,o.spr,t?TURN_FP(o0[0],o0[1],'E'):o0,g,null);
    const f=pc3Fp(o.spr);for(const it of m.its)it.r=Math.max(it.r||1.2,f[0]/2+.2);return out;};}   // from one end of it to the other
// ---------------------------------------------------------------- after dark: the fire in the forge, under the kettle and the still, and the lamp on its bench stay bright, and throw a little light
const FL=new Set([0x93301f,0xcf4f2a,0xee7f3e,0xfbb45c,0xffe9a4]),fires={};
const fire=n=>{if(fires[n]!==undefined)return fires[n];const A=IMG['mem:'+n],B=IMG['mem:'+n+'_n'];if(!A)return null;const w=A.width,h=A.height,px=c=>c.getContext('2d').getImageData(0,0,w,h),p=px(A),q=B&&px(B).data,D=p.data;let c=0,X=0,Y=0;
  for(let i=0;i<D.length;i+=4){const on=D[i+3]&&(q?(D[i]!==q[i]||D[i+1]!==q[i+1]||D[i+2]!==q[i+2])&&q[i]>150:FL.has(D[i]<<16|D[i+1]<<8|D[i+2]));if(on){c++;X+=i/4%w;Y+=i/4/w|0;}D[i]=D[i+1]=D[i+2]=255;D[i+3]=on?255:0;}
  if(c<12)return fires[n]=0;const v=document.createElement('canvas');v.width=w;v.height=h;v.getContext('2d').putImageData(p,0,0);return fires[n]={v,x:X/c-SPR[n].ax,y:Y/c-SPR[n].ay,k:q?[255,214,140]:[255,140,60],r:q?54:46};};
{const _l=lifeLight;lifeLight=function(t,L){const r=_l.apply(this,arguments);if(S.room||S.mode==='title'||L<.05)return r;
    for(const k in PC3_BENCH){const o=BENCH_MADE[k]&&BENCH_MADE[k].objs[0],m=o&&!o.hide&&SPR[o.spr];if(!m||!onScreen(o.x,o.z,90))continue;const f=fire(o.spr);if(!f)continue;const X=Math.round(sx(o.x)),Y=Math.round(sz(o.z)),w=.94+Math.sin(t*7+o.x)*.03+Math.sin(t*11.3+o.x*2)*.03;
      lctx.save();lctx.globalAlpha=Math.min(1,.9*L*w);if(o.flip){lctx.translate(X,0);lctx.scale(-1,1);lctx.drawImage(f.v,-m.ax,Y-m.ay);}else lctx.drawImage(f.v,X-m.ax,Y-m.ay);lctx.restore();glowAt(X+(o.flip?-f.x:f.x),Y+f.y,f.r,f.k,.5*L*w);}return r;};}
}
function furnFoot0(k,rot){const [w,d]=PC3['f:'+k]||FURN_FP[k];return rot==='E'||rot==='W'?[d,w]:[w,d];}
