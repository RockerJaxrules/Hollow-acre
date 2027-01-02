/* ================= the mark on every placeholder, behind ?v3=1 (docs/V3_BUILD.md; the owner's decisions 102 and 103). A magenta badge with a
   white O is old art; a yellow one with an S is a stand-in that hasn't passed. On by default; the key O, a small button on a touch screen,
   both sticks of a controller pressed in, or the switch in Settings, Display, hide it, and ?mark=0 leaves the whole file out. The switch off: nothing here runs.
   NEW is a picture from spr/v3 or spr/sh, and what the rebuild's own files draw in code. Everything else is old. A stand-in is a line in
   spr/v3/standin.json: {"<path under spr/v3, no .png; sh/... for spr/sh; * for any>": "why" or {"why","h":<row height>,"rows":"30-45,47"}}.
   HOW: a picture is followed from its file, not from its sprite's name. drawImage, getImageData, putImageData and toDataURL are listened
   to, so a recolour, a composed sheet or a baked piece of ground still knows which old pictures are in it, and where. A canvas nobody drew
   a picture into is code: its age is the age of the file that asked for its context (the line in the page: the rebuild's files come last).
   The badges go on at the very end of the frame, over the light and the fog. In the menus they lie over each old <img> and <canvas>.
   MK3.log, when a Map, keeps the register: what was old, how often, where, and which new pictures were drawn (k 'n'). MK3.fresh(id,piece)
   is called the first time each is met; MK3.hook(badges,pieces) after each frame's badges; MK3.bare keeps them off the picture (all three
   for tools/v3/oldart.js). ================= */
const MK3={on:false,list:[],now:0,log:null,tag:'',err:0,n:0,stand:null};
if(V3.on){try{MK3.on=new URLSearchParams(location.search).get('mark')!=='0';}catch(e){MK3.on=true;}}
if(MK3.on){
const P2=CanvasRenderingContext2D.prototype,CP=HTMLCanvasElement.prototype,R0={di:P2.drawImage,gi:P2.getImageData,pi:P2.putImageData,cr:P2.clearRect,gc:CP.getContext,tu:CP.toDataURL};
// the page's lines a call came through; mark3.js's own are left out
const lines=()=>{const L=[];for(const s of String(new Error().stack||'').split('\n')){const m=/:(\d+):\d+\)?\s*$/.exec(s);if(m)L.push(+m[1]);}return L;};
const A=lines()[0]||0;let Z=Infinity;
const caller=()=>{for(const n of lines())if(n<A||n>Z)return n;return 0;};
const oops=e=>{if(!MK3.err++)console.warn('mark',e);};
// ---------------------------------------------------------------- the stand-ins
let stand=[];
fetch('spr/v3/standin.json?b='+BUILD_ID,{cache:'no-store'}).then(r=>r.ok?r.json():{}).catch(()=>({})).then(d=>{
  stand=Object.keys(d).map(k=>{const v=d[k],o=typeof v==='string'?{why:v}:v||{},rows=o.rows?String(o.rows).split(',').map(s=>{const [a,b]=s.split('-').map(Number);return [a,b===undefined?a:b];}):null;
    return {re:new RegExp('^'+k.replace(/[.+?^${}()|[\]\\]/g,'\\$&').replace(/\*/g,'.*')+'$'),rows,h:o.h|0,why:o.why};});
  MK3.stand=stand;imgs=new WeakMap();}).catch(oops);
// ---------------------------------------------------------------- a picture's old parts: [{x,y,w,h,k:'o'|'s',id}], or null when it is new
let imgs=new WeakMap();const cvs=new WeakMap(),idt=new WeakMap(),strs=new Map();
const skey=s=>s.length+s.slice(s.length>>1,(s.length>>1)+64)+s.slice(-72);
function pathOf(im){const s=im.src||'';if(s&&!/^(data|blob):/.test(s)){const p=s.split('?')[0],i=p.indexOf('/spr/');return i>=0?p.slice(i+1):p.split('/').pop();}
  for(const k in IMG)if(IMG[k]===im)return k;
  if(typeof PORTHD!=='undefined')for(const v in PORTHD.imgs)if(PORTHD.imgs[v]===im)return 'portraits_hd_'+v;if(typeof PORT!=='undefined'&&PORT.img===im)return 'portraits';return '';}
function kindOf(path,w,h){const m=/^spr\/(v3\/|(?=sh\/))(.*?)(\.png)?$/.exec(path);if(!m)return [{x:0,y:0,w,h,k:'o',id:path.replace(/^spr\//,'').replace(/\.png$/,'')}];
  for(const s of stand)if(s.re.test(m[2]))return s.rows&&s.h?s.rows.map(([a,b])=>({x:0,y:a*s.h,w,h:(b-a+1)*s.h,k:'s',id:m[2]})):[{x:0,y:0,w,h,k:'s',id:m[2]}];
  return null;}
function regs(im){
  if(im instanceof HTMLCanvasElement){if(im===view)return null;const r=cvs.get(im);if(r){if(r.g.length)return r.g;if(r.nw||r.f>=A)return null;}
    const q=r||rec(im);if(!q.all||q.all[0].w!==im.width||q.all[0].h!==im.height)q.all=[{x:0,y:0,w:im.width,h:im.height,k:'o',id:'code:'+Math.max(0,q.f),code:im}];return q.all;}
  if(!im||!im.width||(typeof HTMLVideoElement!=='undefined'&&im instanceof HTMLVideoElement))return null;
  let L=imgs.get(im);if(L!==undefined)return L;const w=im.naturalWidth||im.width,h=im.naturalHeight||im.height,p=pathOf(im);
  if(p)L=kindOf(p,w,h);else{const k=strs.get(skey(im.src||''));L=k===undefined?[{x:0,y:0,w,h,k:'o',id:'data'}]:k&&[{x:0,y:0,w,h,k:k.k,id:k.id}];}
  if(MK3.stand)imgs.set(im,L);return L;}
// ---------------------------------------------------------------- a canvas: g the old parts in it, nw a new picture was drawn in, f the line that asked for it
function rec(c){let r=cvs.get(c);if(!r){r={g:[],m:new Map(),nw:false,f:-1,t:0,all:null};cvs.set(c,r);}return r;}
function wipe(r){r.g=[];r.m.clear();r.nw=false;}
function add(r,x,y,w,h,k,id){if(w<1||h<1)return;const key=Math.round(x)+','+Math.round(y)+','+Math.round(w)+','+Math.round(h)+k+id,o=r.m.get(key);if(o){o.t=MK3.now;return;}if(r.g.length>4000)return;const e={x,y,w,h,k,id,t:MK3.now};r.m.set(key,e);r.g.push(e);}
// the old parts of a canvas, less a rectangle that has been cleared or painted over whole
function cut(r,x,y,w,h){if(!r.g.length)return;const X=x+w,Y=y+h;let hit=0;for(const e of r.g)if(e.x<X&&e.y<Y&&e.x+e.w>x&&e.y+e.h>y){hit=1;break;}if(!hit)return;const G=r.g;r.g=[];r.m.clear();
  for(const e of G){const ex=e.x+e.w,ey=e.y+e.h;if(!(e.x<X&&e.y<Y&&ex>x&&ey>y)){add(r,e.x,e.y,e.w,e.h,e.k,e.id);continue;}const a=Math.max(e.y,y),b=Math.min(ey,Y);
    add(r,e.x,e.y,e.w,a-e.y,e.k,e.id);add(r,e.x,b,e.w,ey-b,e.k,e.id);add(r,e.x,a,x-e.x,b-a,e.k,e.id);add(r,X,a,ex-X,b-a,e.k,e.id);}}
const SKIP=/^(destination-|multiply|lighter|screen|overlay|xor|darken|lighten|color|soft|hard|luminosity|saturation|hue|difference|exclusion)/;
CP.getContext=function(){const r=rec(this);if(r.f<0)r.f=caller();return R0.gc.apply(this,arguments);};
for(const d of ['width','height']){const o=Object.getOwnPropertyDescriptor(CP,d);Object.defineProperty(CP,d,{configurable:true,enumerable:o.enumerable,get:o.get,set(v){o.set.call(this,v);const r=cvs.get(this);if(r)wipe(r);}});}
P2.clearRect=function(x,y,w,h){R0.cr.call(this,x,y,w,h);const r=cvs.get(this.canvas);if(!r||!(r.g.length||r.nw))return;const c=this.canvas;
  if(x<=0&&y<=0&&x+w>=c.width&&y+h>=c.height){wipe(r);return;}cut(r,x,y,w,h);};
// does a picture hide everything under it (a scene's painted backdrop over the valley)?
const scr=document.createElement('canvas');scr.width=scr.height=8;const sg=R0.gc.call(scr,'2d',{willReadFrequently:true}),opq=new WeakMap();
function opaque(im){let o=opq.get(im);if(o&&(o.fix||MK3.now-o.t<1500))return o.v;let v=false;try{R0.cr.call(sg,0,0,8,8);R0.di.call(sg,im,0,0,8,8);const d=R0.gi.call(sg,0,0,8,8).data;v=true;for(let i=3;i<256;i+=4)if(d[i]<255){v=false;break;}}catch(e){}
  opq.set(im,{v,t:MK3.now,fix:!(im instanceof HTMLCanvasElement)});return v;}
const thin=new WeakMap();function sheer(im){let v=thin.get(im);if(v!==undefined)return v;v=true;try{R0.cr.call(sg,0,0,8,8);R0.di.call(sg,im,0,0,8,8);const d=R0.gi.call(sg,0,0,8,8).data;for(let i=3;i<256;i+=4)if(d[i]>190){v=false;break;}}catch(e){}thin.set(im,v);return v;}
P2.drawImage=function(im,a,b,c,d,e,f,g,h){R0.di.apply(this,arguments);if(this===lctx||this===fctx)return;
  try{const cv=this.canvas,n=arguments.length,W=im.naturalWidth||im.width,H=im.naturalHeight||im.height;let sx0=0,sy0=0,sw=W,sh=H,dx=a,dy=b,dw=W,dh=H;if(n===5){dw=c;dh=d;}else if(n===9){sx0=a;sy0=b;sw=c;sh=d;dx=e;dy=f;dw=g;dh=h;}
    const main=cv===view;if(main&&dw>=VW&&dh>=VH&&dx<=0&&dy<=0&&this.globalAlpha>.98&&this.globalCompositeOperation==='source-over'&&opaque(im))MK3.list.length=0;
    const L=regs(im);if(MK3.log&&!L&&im.tagName==='IMG')met(im);if(!L){if(!main)rec(cv).nw=true;return;}
    if(!L.length||this.globalAlpha<.12||SKIP.test(this.globalCompositeOperation))return;if(!sw||!sh)return;
    const T=this.getTransform(),kx=dw/sw,ky=dh/sh,r=main?null:rec(cv);if(main&&Math.abs(T.b)+Math.abs(T.c)>.02)return;   // (leaning: a shadow on the ground)
    for(const q of L){const x0=Math.max(q.x,sx0),y0=Math.max(q.y,sy0),x1=Math.min(q.x+q.w,sx0+sw),y1=Math.min(q.y+q.h,sy0+sh);if(x1-x0<1||y1-y0<1)continue;
      const X0=dx+(x0-sx0)*kx,Y0=dy+(y0-sy0)*ky,X1=dx+(x1-sx0)*kx,Y1=dy+(y1-sy0)*ky;let ax=T.a*X0+T.c*Y0+T.e,ay=T.b*X0+T.d*Y0+T.f,bx=T.a*X1+T.c*Y1+T.e,by=T.b*X1+T.d*Y1+T.f;const fl=bx<ax;
      if(fl)[ax,bx]=[bx,ax];if(by<ay)[ay,by]=[by,ay];if(main){if(bx>0&&by>0&&ax<cv.width&&ay<cv.height&&by-ay>=7&&!(q.code&&sheer(q.code)))MK3.list.push({x:ax,y:ay,w:bx-ax,h:by-ay,k:q.k,id:q.id,code:q.code,im,sx:x0,sy:y0,sw:x1-x0,sh:y1-y0,fl,big:L.length>40});}
      else add(r,ax,ay,bx-ax,by-ay,q.k,q.id);}
  }catch(e){oops(e);}};
// ---------------------------------------------------------------- pixels read out and put back: what was read last is what a fresh ImageData was made from
let last={L:[],used:false,t:0};
function note(e){if(last.used||MK3.now-last.t>3000)last={L:[],used:false,t:0};last.t=MK3.now;if(last.L.length<400)last.L.push(e);}
let quiet=0;
P2.getImageData=function(x,y,w,h){const d=R0.gi.apply(this,arguments);try{const L=regs(this.canvas),g=[];if(L)for(const q of L){const x0=Math.max(q.x,x),y0=Math.max(q.y,y),x1=Math.min(q.x+q.w,x+w),y1=Math.min(q.y+q.h,y+h);if(x1-x0>=1&&y1-y0>=1)g.push({x:x0-x,y:y0-y,w:x1-x0,h:y1-y0,k:q.k,id:q.id});}
    const e={g};idt.set(d,e);if(!quiet&&this.canvas!==view)note(e);}catch(e){oops(e);}return d;};
P2.putImageData=function(d,x,y){R0.pi.apply(this,arguments);try{if(this.canvas===view)return;const r=rec(this.canvas),own=idt.get(d);if(arguments.length<7)cut(r,x,y,d.width,d.height);
    const put=(q,ox,oy)=>{const x0=Math.max(x,q.x+ox),y0=Math.max(y,q.y+oy),x1=Math.min(x+d.width,q.x+ox+q.w),y1=Math.min(y+d.height,q.y+oy+q.h);if(x1-x0<1||y1-y0<1)return false;add(r,x0,y0,x1-x0,y1-y0,q.k,q.id);return true;};
    if(own){if(!own.g.length)r.nw=true;for(const q of own.g)put(q,x,y);return;}
    if(!last.L.length||MK3.now-last.t>3000)return;last.used=true;let any=0;for(const e of last.L)for(const q of e.g){any=1;if(!(e.abs&&put(q,0,0)))put(e.abs?{x:0,y:0,w:d.width,h:d.height,k:q.k,id:q.id}:q,x,y);}
    if(!any)r.nw=true;}catch(e){oops(e);}};
// the player's layers are read through one function, in the whole sheet's own rows (wardrobe378.js)
if(typeof wdRaw==='function'){const _r=wdRaw;wdRaw=function(im,x,y,w,h,ov){quiet++;let d;try{d=_r.apply(this,arguments);}finally{quiet--;}
  try{if(d&&ov){const L=regs(ov.im),g=[];if(L)for(const q of L){const x0=Math.max(q.x,ov.sx),y0=Math.max(q.y,ov.sy),x1=Math.min(q.x+q.w,ov.sx+w),y1=Math.min(q.y+q.h,ov.sy+h);if(x1-x0>=1&&y1-y0>=1)g.push({x:x0-ov.sx+x,y:y0-ov.sy+y,w:x1-x0,h:y1-y0,k:q.k,id:q.id});}note({g,abs:1});}
    else if(d){const L=regs(im),off=im.height<WD_FH*29?12*WD_FH:0,g=[];if(L)for(const q of L){const x0=Math.max(q.x,x),y0=Math.max(q.y+off,y),x1=Math.min(q.x+q.w,x+w),y1=Math.min(q.y+off+q.h,y+h);if(x1-x0>=1&&y1-y0>=1)g.push({x:x0,y:y0,w:x1-x0,h:y1-y0,k:q.k,id:q.id});}note({g,abs:1});}}catch(e){oops(e);}return d;};}
// one frame of a look (a card of the maker, a saved outfit's picture) is a picture of its own: it carries what its own layers were, and nothing that was read just
// before for something else (the hotbar's icons, once, on every hair card)
if(typeof wdFrame==='function'){const own=f=>function(){const keep=last;last={L:[],used:false,t:MK3.now};try{const d=f.apply(this,arguments);try{if(d&&d.width){const g=[],ids=new Set();for(const e of last.L)for(const q of e.g)if(!ids.has(q.k+q.id)){ids.add(q.k+q.id);
      g.push({x:0,y:0,w:d.width,h:d.height,k:q.k,id:q.id});}idt.set(d,{g});}}catch(e){oops(e);}return d;}finally{last=keep;}};
  const b=typeof SH!=='undefined'&&SH.base&&SH.base.wdFrame;if(b)SH.base.wdFrame=own(b);if(!b||wdFrame!==b)wdFrame=own(wdFrame);}
// the maker's figure: a row is put together from today's sheets first and then, if the look has it drawn anew, painted over whole (sh1.js, shOverRow). Then only
// the new sheets' own notes count
if(typeof wdComposeRows==='function'&&typeof shPlan==='function'&&SH.on){const _c=wdComposeRows;wdComposeRows=function(w,tool,r0,r1){const fresh=last,n=last.used?0:last.L.length,r=_c.apply(this,arguments);
  try{if(!SH.cur&&SH.pv&&r1===r0+1){const P=shPlan(w),need=shNeed(r0);let all=!!P&&shReady(P);for(let c=0;c<9&&all;c++)if(need>>c&1&&!shCov(P,tool||'',r0,c))all=false;
    if(all)last.L=last.L.filter((e,i)=>last===fresh&&i<n||e.g.every(q=>/^sh\//.test(q.id)));}}catch(e){oops(e);}return r;};}
CP.toDataURL=function(){const s=R0.tu.apply(this,arguments);try{const L=regs(this);if(strs.size>6000)strs.clear();strs.set(skey(s),L&&L.length?{k:(L.find(q=>q.k==='o')||L[0]).k,id:(L.find(q=>q.k==='o')||L[0]).id}:null);}catch(e){oops(e);}return s;};
// ---------------------------------------------------------------- the badges, 9 x 9
const badge=k=>{const c=document.createElement('canvas');c.width=c.height=9;const g=R0.gc.call(c,'2d');rec(c).f=A;g.fillStyle='#1a0010';g.fillRect(0,0,9,9);g.fillStyle=k==='o'?'#ff1fc8':'#ffd800';g.fillRect(1,1,7,7);g.fillStyle=k==='o'?'#fff':'#1a0e00';
  (k==='o'?['.###.','#...#','#...#','#...#','.###.']:['.####','#....','.###.','....#','####.']).forEach((s,y)=>{for(let x=0;x<5;x++)if(s[x]==='#')g.fillRect(2+x,2+y,1,1);});return c;};
const BG={o:badge('o'),s:badge('s')};
// where a frame's picture starts, at its top left: found once for each frame, a few a frame
const box=document.createElement('canvas');box.width=box.height=16;const bg=R0.gc.call(box,'2d',{willReadFrequently:true}),boxes=new WeakMap();let left=0;
function corner(q){if(q.sw*q.sh>250000)return [0,0];let m=boxes.get(q.im);if(!m)boxes.set(q.im,m=new Map());const w=Math.ceil(q.sw),h=Math.ceil(q.sh),key=q.sx+','+q.sy+','+w+','+h;let c=m.get(key);if(c)return c;if(left--<=0)return null;
  c=[0,0];try{if(box.width<w)box.width=w;if(box.height<h)box.height=h;R0.cr.call(bg,0,0,w,h);R0.di.call(bg,q.im,q.sx,q.sy,q.sw,q.sh,0,0,w,h);const d=R0.gi.call(bg,0,0,w,h).data;let top=-1,lx=w,rx=0;
    for(let y=0;y<h&&(top<0||y<top+10);y++)for(let x=0;x<w;x++)if(d[(y*w+x)*4+3]>60){if(top<0)top=y;if(x<lx)lx=x;if(x>rx)rx=x;}if(top>=0)c=[lx,top,rx];else c=[-1,-1];}catch(e){}
  if(m.size>900)m.clear();m.set(key,c);return c;}
const shown=()=>SET7.markOld!==false;
const where=()=>MK3.tag||(typeof CUT3!=='undefined'&&CUT3.cur?'scene '+(CUT3.cur.id||''):S.room?'room '+S.room:S.mode==='title'?'title':'valley');
const paths=new WeakMap();function met(im){let id=paths.get(im);if(id===undefined)paths.set(im,id=(/^spr\/(?:v3\/)?(.*?)(\.png)?$/.exec(pathOf(im))||[])[1]||'');if(!id)return;let e=MK3.log.get(id);if(!e)MK3.log.set(id,e={k:'n',n:0,at:{}});e.n++;e.at[where()]=1;}
function logged(q,dom){const L=MK3.log,id=q.id==='data'||!q.code?q.id:q.id+'|'+(()=>{for(const k in IMG)if(IMG[k]===q.code)return k;return '';})();let e=L.get(id);if(!e)L.set(id,e={k:q.k,n:0,at:{},w:Math.round(q.w),h:Math.round(q.h),dom:dom?1:0});if(!e.n&&MK3.fresh)MK3.fresh(id,q,dom);e.n++;const w=where();e.at[w]=(e.at[w]||0)+1;}
// one mark a thing: its shadow on the ground gets none, nor do its leaves drawn over it; and no two of one picture's family (by night, in the wind) within 20 px
const FAM=new Map(),fam=id=>{let f=FAM.get(id);if(!f)FAM.set(id,f=id.replace(/(_(moon|night|shadow|leaves|w2?))+$/,''));return f;},SHADE=/_shadow(_(moon|night|w2?))*$/,OVER=/_leaves(_(moon|night|w2?))*$/;MK3.fam=fam;
function draw(){const K=HD.k||1,L=MK3.list;MK3.n=0;if(MK3.log&&FRAME_NO%6===0)for(const q of L)if(!(q.code&&q.w>=VW*K&&q.h>=VH*K))logged(q);if(!L.length||!shown()){if(MK3.hook)MK3.hook([],L);return;}
  left=4;const put=[],seen=new Set(),cx=Math.round(cam.px||0),cz=Math.round(cam.pz||0);
  // (the bars at the top of the screen would hide a badge: a tall picture's goes under them)
  const under=X=>S.mode==='play'?(X<VW*.17||X>VW*.83?46:16):1;
  for(const q of L.length>1?L.slice().sort((a,b)=>b.w*b.h-a.w*a.h):L){if(put.length>170)break;const x=q.x/K,y=q.y/K,w=q.w/K,h=q.h/K,F=fam(q.id);if(w<6||(q.code&&w>=VW&&h>=VH)||SHADE.test(q.id))continue;   // (a wash over the whole view, made in code, is the weather's or the light's)
    if(OVER.test(q.id)&&L.some(p=>p!==q&&p.k===q.k&&!OVER.test(p.id)&&!SHADE.test(p.id)&&fam(p.id)===F&&p.x<q.x+q.w&&p.y<q.y+q.h&&p.x+p.w>q.x&&p.y+p.h>q.y))continue;
    const small=w<=40&&h<=40;if(small){const P=q.big?128:64,key=q.k+F+P+','+Math.floor((x+w/2+cx)/P)+','+Math.floor((y+h/2+cz)/P);if(seen.has(key))continue;seen.add(key);}
    const c=corner(q);if(!c||c[0]<0)continue;const sx1=w/q.sw,sy1=h/q.sh;let X=q.fl&&c.length>2?x+w-(c[2]+1)*sx1:x+c[0]*sx1,Y=y+c[1]*sy1;X=Math.round(clamp(X-1,1,VW-10));Y=Math.round(clamp(Y-1,1,VH-10));
    const u=under(X);if(Y<u&&y+h>u+14)Y=u;if(put.some(p=>Math.abs(p[0]-X)<10&&Math.abs(p[1]-Y)<10||p[5]===F&&p[2]===q.k&&Math.abs(p[0]-X)<20&&Math.abs(p[1]-Y)<20||!small&&p[3]===q.id&&Math.abs(p[0]-X)<20&&Math.abs(p[1]-Y)<h+30))continue;put.push([X,Y,q.k,q.id,q,F]);}
  if(!MK3.bare){ctx2.save();ctx2.setTransform(K,0,0,K,0,0);ctx2.globalAlpha=1;ctx2.globalCompositeOperation='source-over';ctx2.filter='none';ctx2.imageSmoothingEnabled=false;for(const [X,Y,k] of put)R0.di.call(ctx2,BG[k],X,Y);ctx2.restore();}MK3.n=put.length;if(MK3.hook)MK3.hook(put,L);}
{const _l=loop;loop=function(now){MK3.now=performance.now();MK3.list.length=0;const r=_l.apply(this,arguments);try{draw();}catch(e){oops(e);}return r;};}
// a plain wash that hides the whole view hides what was under it
{const _f=P2.fillRect;ctx2.fillRect=function(x,y,w,h){_f.call(this,x,y,w,h);if(w>=VW&&h>=VH&&x<=0&&y<=0&&MK3.list.length&&this.globalAlpha>.98&&this.globalCompositeOperation==='source-over'&&/^#/.test(this.fillStyle))MK3.list.length=0;};}
// ---------------------------------------------------------------- the menus, the talk box, the close-ups: a badge over the corner of each old picture on the page
const lay=document.createElement('div');lay.id='mk3';{const c=document.createElement('style');c.textContent=`#mk3{position:fixed;left:0;top:0;width:0;height:0;z-index:2147483000;pointer-events:none}
#mk3 i{position:fixed;width:12px;height:12px;box-sizing:border-box;border:1px solid #1a0010;background:#ff1fc8;color:#fff;font:bold 10px/10px Arial,Helvetica,sans-serif;text-align:center;font-style:normal}#mk3 i.s{background:#ffd800;color:#1a0e00}`;document.head.appendChild(c);}
document.body.appendChild(lay);const pool=[],srcs=new WeakMap();
function domOld(el,r){if(el.tagName==='IMG'){const s=el.getAttribute('src')||'';if(!s||/^data:image\/svg/.test(s))return null;let o=srcs.get(el);if(!o||o.s!==s||!o.v){const L=el.naturalWidth?regs2(el,s):undefined;if(L===undefined)return null;o={s,L,v:!!MK3.stand};srcs.set(el,o);}return o.L&&o.L.length?[{x:r.left,y:r.top,k:o.L[0].k,id:o.L[0].id,w:o.L[0].w,h:o.L[0].h}]:null;}
  const c=cvs.get(el);if(!c)return null;const kx=r.width/(el.width||1),ky=r.height/(el.height||1);if(!c.g.length){if(c.nw||c.f>=A||c.f<=0)return null;return [{x:r.left,y:r.top,k:'o',id:'code:'+c.f,w:el.width,h:el.height}];}
  let t=0;for(const q of c.g)if(q.t>t)t=q.t;const out=[],seen=new Set();for(const q of c.g){if(q.t<t-400)continue;const x=r.left+q.x*kx,y=r.top+q.y*ky,P=r.width<170?170:128,key=q.k+Math.floor((x-r.left)/P)+','+Math.floor((y-r.top)/P);if(seen.has(key)&&!MK3.log)continue;out.push({x:Math.max(x,r.left),y:Math.max(y,r.top),x1:x+q.w*kx,y1:y+q.h*ky,k:q.k,id:q.id,w:q.w,h:q.h,dup:seen.has(key)});seen.add(key);}return out;}
function regs2(el,s){if(!/^data:/.test(s))return kindOf((p=>{const i=p.indexOf('spr/');return i>=0?p.slice(i):p.split('/').pop();})(s.split('?')[0]),el.naturalWidth,el.naturalHeight);
  const k=strs.get(skey(s));if(k!==undefined)return k&&[{k:k.k,id:k.id,w:el.naturalWidth,h:el.naturalHeight}];for(const q in IMG)if(IMG[q]&&IMG[q].src===s)return kindOf(q,el.naturalWidth,el.naturalHeight);return [{k:'o',id:'data',w:el.naturalWidth,h:el.naturalHeight}];}
// (a scene's picture is larger than its frame: what lies off the screen or under the bars gets no mark, and none piles up at the edge)
const band=el=>{const C=typeof CUT3!=='undefined'&&CUT3.cur,F=C&&C.frame;if(!F||!CUT3.ui||!CUT3.ui.r.contains(el))return [0,innerHeight];const q=innerHeight/VH;return [F.Y*q,(F.Y+F.H)*q];};
function scan(){let n=0;const on=shown();if(on||MK3.log)for(const el of document.querySelectorAll('img,canvas')){if(el===view||el.id==='car3'||n>220)continue;const r=el.getBoundingClientRect();if(r.width<10||r.height<10||r.right<4||r.bottom<4||r.left>innerWidth-4||r.top>innerHeight-4)continue;
    if(el.checkVisibility&&!el.checkVisibility({opacityProperty:true,visibilityProperty:true}))continue;const L=domOld(el,r);if(!L)continue;
    const [y0,y2]=band(el);for(const q of L){if(q.x>innerWidth-8||q.y>y2-8||q.x1<8||q.y1<y0+8)continue;const x=clamp(q.x,0,innerWidth-12),y=clamp(q.y,y0,y2-12),top=document.elementFromPoint(x+4,y+4);if(top&&top!==el&&!top.contains(el)&&!el.parentElement.contains(top))continue;   // (something lies over it)
      if(MK3.log)logged(q,el);if(!on||q.dup)continue;let b=pool[n];if(!b){b=document.createElement('i');pool.push(b);lay.appendChild(b);}n++;const cl=q.k==='s'?'s':'';if(b.className!==cl||!b.textContent){b.className=cl;b.textContent=q.k==='s'?'S':'O';}b.style.left=Math.round(x)+'px';b.style.top=Math.round(y)+'px';b.hidden=false;b.style.display='';}}
  for(let i=n;i<pool.length;i++)if(pool[i].style.display!=='none')pool[i].style.display='none';MK3.dom=n;}
let due=0;const soon=()=>{if(due)return;due=1;requestAnimationFrame(()=>{due=0;try{scan();}catch(e){oops(e);}});};
setInterval(soon,280);addEventListener('scroll',soon,true);
// ---------------------------------------------------------------- the switch, Settings, Display
SET7_DEF.markOld=true;if(SET7.markOld===undefined)SET7.markOld=true;SET7_GK.display.push('markOld');
// four ways to take the marks off and put them back, all the same switch, kept on this device: the key O; on a touch screen a small button at the left edge,
// there only while the marks are; on a controller both sticks pressed in at once; and the switch in Settings and in the Display panel
const touch=()=>document.body.classList.contains('in-touch'),padded=()=>typeof GP!=='undefined'&&GP.mode==='pad';
const flip=()=>{SET7.markOld=!shown();try{set7Save();}catch(x){oops(x);}soon();const on=shown();
  toast('Symbols '+(on?'on. ':'off. ')+(padded()?'Both sticks in '+(on?'hides them.':'shows them again.'):touch()?(on?'The small button hides them.':'Display, at the top, shows them again.'):on?'<b>O</b> hides them.':'<b>O</b> shows them again.'),2.6);};MK3.flip=flip;
addEventListener('keydown',e=>{if(e.code!=='KeyO'||e.repeat||e.ctrlKey||e.metaKey||e.altKey||typing(e))return;flip();});
{const _r=set7Rows;set7Rows=function(g){const R=_r.apply(this,arguments);if(g==='display')R.unshift({k:'markOld',type:'toggle',label:'Symbols on unfinished art',sub:'O: a picture from the old game. S: a stand-in, not finished. '+(touch()?'':padded()?'Quick way: press both sticks in':'Key: O')});return R;};}
if(typeof dispPick==='function'){const _d=dispPick;dispPick=function(){const r=_d.apply(this,arguments);try{const d=$('dispPick'),h=d&&d.querySelector('.hd');if(h&&!d.querySelector('.mksec')){const sec=document.createElement('div'),row=document.createElement('div');sec.className='dsec mksec';sec.textContent='Symbols';
    row.className='drow';row.innerHTML='<button class="dopt" id="mkDisp"><b>On unfinished art</b><small></small></button>';h.after(sec,row);const q=row.firstChild,lab=()=>{q.classList.toggle('on',shown());q.lastChild.textContent=shown()?'on':'off';};lab();q.addEventListener('click',e=>{e.stopPropagation();flip();lab();});}}catch(e){oops(e);}return r;};}
// the small button, under whatever the screen has at its top left; in a scene it lies over the scene, whose top left is empty
{const c=document.createElement('style');c.textContent=`#mkBtn{position:fixed;scroll-margin-top:env(safe-area-inset-top,0px);left:calc(env(safe-area-inset-left,0px) + 4px);top:60px;width:48px;height:44px;z-index:32;display:none;align-items:center;justify-content:center;gap:3px;padding:0;margin:0;border:0;background:none;cursor:pointer;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
#mkBtn i{width:14px;height:14px;box-sizing:border-box;border:1px solid #1a0010;background:#c01896;color:#fff;font:bold 11px/12px Arial,Helvetica,sans-serif;text-align:center;font-style:normal}#mkBtn i+i{background:#d8b400;color:#1a0e00}
#mkBtn::before{content:"";position:absolute;inset:8px 4px;z-index:-1;background:#2a1a0e;box-shadow:0 0 0 1px #1a0e06,0 0 0 2px #6a4a2a}`;document.head.appendChild(c);
  const B=document.createElement('button');B.id='mkBtn';B.type='button';B.setAttribute('aria-label','Hide the symbols on unfinished art');B.innerHTML='<i>O</i><i>S</i>';for(const k of ['pointerdown','pointerup','mousedown','mouseup','touchstart','touchend'])B.addEventListener(k,e=>e.stopPropagation(),{passive:true});
  B.addEventListener('click',e=>{e.stopPropagation();flip();spot();});document.body.appendChild(B);
  const TOP='#clock,#objective,#stat,#hudC,#sndBtn,#dispBtn,#fsBtn,#fsX,#skip,#title h1,#title .kicker,#title .tag,#title button,#acctBar,#mpScr h1,#mpScr .kicker,#mpScr .tag,#mpScr button,#mpScr input,#mpScr .mwrap',scene=()=>{const c=document.getElementById('cut3');return !!c&&c.getClientRects().length>0;};let y0=-1,z0='';
  const free=()=>{for(const e of document.querySelectorAll('.sheet:not([hidden]),#creator:not([hidden])'))if(e.id!=='talk'&&e.id!=='title'&&e.getClientRects().length)return false;return true;};
  function spot(){const on=shown()&&touch()&&free(),d=on?'flex':'none';if(B.style.display!==d)B.style.display=d;if(!on)return;
    const cut=scene(),z=cut?'905':'';if(z!==z0)B.style.zIndex=z0=z;const m=B.getBoundingClientRect(),L=[];for(const e of document.querySelectorAll(cut?'#cut3 button,#fsX':TOP)){const r=e.getBoundingClientRect();if(r.width&&r.height&&r.left<m.right+2&&r.right>m.left-2&&r.top<innerHeight*.6&&(!e.checkVisibility||e.checkVisibility({opacityProperty:true,visibilityProperty:true})))L.push(r);}
    L.sort((a,b)=>a.top-b.top);let y=6+Math.ceil(parseFloat(getComputedStyle(B).scrollMarginTop)||0);for(const r of L)if(r.top<y+44&&r.bottom>y)y=Math.ceil(r.bottom)+4;if(y!==y0){y0=y;B.style.top=y+'px';}}
  setInterval(()=>{try{spot();}catch(e){oops(e);}},300);}
// both sticks in, wherever you are. The left one alone starts a run and the right one alone opens decorating at home, so the right one waits a moment for the left
if(typeof GP_CTX!=='undefined'){const Q={run:null,t:0};for(const k of Object.keys(GP_CTX)){const f=GP_CTX[k];GP_CTX[k]=function(){
    if(gpEdge(10))Q.run=GP.runLatch;
    if(gpDown(10)&&gpDown(11)){if(Q.run!==null)GP.runLatch=Q.run;Q.run=null;Q.t=0;GP.block.add(10);GP.block.add(11);flip();return f.apply(this,arguments);}
    const now=performance.now();if(gpEdge(11))Q.t=now;if(!Q.t)return f.apply(this,arguments);
    const c=GP_CUR[11];if(c&&now-Q.t<200){GP.block.add(11);try{return f.apply(this,arguments);}finally{GP.block.delete(11);}}
    Q.t=0;GP_CUR[11]=true;GP.prev[11]=false;try{return f.apply(this,arguments);}finally{GP_CUR[11]=c;}};}
  // said once, the first time a controller is in hand and there are marks to see
  let hint=0;setInterval(()=>{try{if(hint||SET7.markTold||!shown()||!padded()||!GP.told||S.mode!=='play'||S.paused||gpModal()||!MK3.n)return;const t=$('toast');if(t&&t.classList.contains('show'))return;hint=1;SET7.markTold=true;set7Save();toast('Press both sticks in to hide the symbols.',3.2);}catch(e){oops(e);}},900);
  if(typeof GP_MAP!=='undefined')GP_MAP[0][1].push(['{L3} {R3}','Both in at once: hide or show the symbols on unfinished art']);}
MK3.path=im=>pathOf(im);MK3.of=im=>regs(im);   // (what is old in a picture or a canvas, for the tests and the register)
MK3.lines=[A,0];Z=lines()[0]||A;MK3.lines[1]=Z;
}
v3Part('mark');
