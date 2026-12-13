/* ================= P2, the chat portraits v2 (tools/art2x/PORT2.md, drawn by tools/art2x/portrait2.py), behind ?hd=1 only. A bust in
   the manner of Sun Haven's (the head to the hips, a pose), 176x224 art px, for each character spr/hd/port2/port2.json lists; it stands
   on the talk box's top edge at its right, unframed, so the words keep the box's whole width (the box scrolls its own overflow, so the
   bust is moved out beside it while shown, placed on its edge and following it, and back inside for today's portraits). Everyone else keeps today's portrait. Only the list is read
   at boot; a character's sheet (its faces in columns, day, night and wet in rows) loads the first time they are drawn, and the talk box
   shows an empty frame of the new size for that moment instead of jumping between sizes. A face that is not drawn yet falls back along
   PT2_FALL to one that is (laugh to happy, cry to sad to neutral...). In the talk box the portrait is shown at whole device pixels where it
   can be: 1 device px per art px on a 720p desktop, 2 on a phone (PORT2.md). Today's live blink and mouth (portlive378.js) skip these
   portraits; v2 gets its own with the rollout. Without ?hd=1 nothing here runs. ================= */
const PT2={on:false,list:null,img:{},st:{},cw:176,ch:224,use:{}};
const PT2_FALL={laugh:['happy'],love:['happy'],smug:['happy'],cry:['sad','scared'],sad:['neutral'],angry:['neutral'],surprised:['scared'],wrong:['scared'],think:['neutral'],happy:['neutral'],scared:['neutral']};
function port2Has(id){return !!(PT2.on&&PT2.list&&PT2.list.ids[id]&&PT2.st[id]!=='bad');}
// the face to show: the one asked for when drawn, otherwise along its fallbacks, otherwise neutral
function port2Expr(e,expr){const seen=new Set();let q=[expr||'neutral'];while(q.length){const x=q.shift();if(seen.has(x))continue;seen.add(x);if(e.expr.indexOf(x)>=0)return x;q=q.concat(PT2_FALL[x]||[]);}
  return e.expr.indexOf('neutral')>=0?'neutral':e.expr[0];}
function port2Load(id){if(PT2.st[id])return;const e=PT2.list.ids[id];PT2.st[id]='loading';const im=new Image();
  im.onload=()=>{PT2.img[id]=im;PT2.st[id]='ok';PT2.use[id]=performance.now();
    // keep a handful of sheets decoded; the least recently used goes
    const k=Object.keys(PT2.img);if(k.length>6){k.sort((a,b)=>(PT2.use[a]||0)-(PT2.use[b]||0));const o=k[0];delete PT2.img[o];delete PT2.st[o];}
    try{if(!$('talk').hidden&&typeof talkWho!=='undefined'&&talkWho&&talkWho.def.id===id)talkFace();}catch(err){}};
  im.onerror=()=>{PT2.st[id]='bad';try{if(!$('talk').hidden&&typeof talkWho!=='undefined'&&talkWho&&talkWho.def.id===id)talkFace();}catch(err){}};
  im.src=e.src+'?b='+BUILD_ID;}
// the talk box's portrait: its target height in css px (224 on a desktop, 150 in the phone layout, 128 on a short landscape screen),
// snapped so each art px is a whole number of device px where that is within a quarter step (else a half step)
function port2Css(cv){const box=$('talk');let s=1;try{const r=box.getBoundingClientRect();if(box.offsetWidth)s=r.width/box.offsetWidth;}catch(err){}
  const dpr=window.devicePixelRatio||1;
  const tgt=matchMedia('(max-width:600px),(pointer:coarse) and (orientation:portrait)').matches?150:matchMedia('(orientation:landscape) and (max-height:540px)').matches?128:224;
  let m=tgt*s*dpr/PT2.ch;if(m>=1){m=Math.round(m*2)/2;if(Math.abs(m-Math.round(m))<=.25)m=Math.round(m);}
  const w=Math.ceil(PT2.cw*m/dpr*64-.01)/64,h=Math.ceil(PT2.ch*m/dpr*64-.01)/64;   // (layout keeps 1/64 px: up to the next, so it lands on the whole device px)
  cv.style.setProperty('width',w+'px','important');cv.style.setProperty('height',h+'px','important');
  cv.dataset.p2m=String(m);cv.dataset.p2s=String(s);}
// the bust beside the box (outside its scrolling), its feet on the box's top edge, 12 px in from its right; hidden with the box
function port2Place(box){const t=$('talk');if(!t||!box)return;if(box.parentElement!==t.parentElement)t.parentElement.insertBefore(box,t.nextSibling);
  const cv=box.querySelector('canvas'),r=t.getBoundingClientRect(),dpr=window.devicePixelRatio||1,s=parseFloat(cv.dataset.p2s)||1;
  const w=parseFloat(cv.style.width)||PT2.cw,h=parseFloat(cv.style.height)||PT2.ch,snap=v=>Math.round(v*dpr)/dpr;
  box.style.position='fixed';box.style.left=snap(r.right-12*s-w)+'px';box.style.top=snap(r.top-h+3*s)+'px';
  box.style.zIndex=getComputedStyle(t).zIndex;box.style.visibility=t.hidden?'hidden':'';}
function port2Home(box){const t=$('talk');if(!t||!box)return;if(box.parentElement!==t)t.insertBefore(box,t.firstChild);
  for(const k of ['position','left','top','zIndex','visibility'])box.style[k]='';}
function port2Size(cv,on){
  const box=cv.parentElement;
  if(on){if(cv.width!==PT2.cw||cv.height!==PT2.ch){cv.width=PT2.cw;cv.height=PT2.ch;}if(box)box.classList.add('p2');port2Css(cv);port2Place(box);return;}
  if(cv.dataset.p2m===undefined)return;
  delete cv.dataset.p2m;delete cv.dataset.p2s;cv.width=128;cv.height=128;cv.style.removeProperty('width');cv.style.removeProperty('height');
  if(box){box.classList.remove('p2');port2Home(box);}}
// one portrait into a canvas: whole at 1:1 when the canvas holds the cell (the talk box), otherwise its head and shoulders, a square
// crop a whole multiple of the canvas (1:1 for 128 and 112, 2:1 smoothed for 64), so a small canvas never gets an uneven scale
function port2Paint(cv,id,expr){const e=PT2.list.ids[id],im=PT2.img[id];const ex=port2Expr(e,expr),col=e.expr.indexOf(ex);
  const row=Math.max(0,PT2.list.vars.indexOf(portraitVariant()));const cw=PT2.cw,ch=PT2.ch;PT2.use[id]=performance.now();
  const g=cv.getContext('2d');g.clearRect(0,0,cv.width,cv.height);
  if(cv.width>=cw&&cv.height>=ch){g.imageSmoothingEnabled=false;g.drawImage(im,col*cw,row*ch,cw,ch,(cv.width-cw)>>1,cv.height-ch,cw,ch);return;}
  const n=Math.min(cv.width,cv.height),q=n>=cw?cw:n*Math.max(1,Math.floor(cw/n));g.imageSmoothingEnabled=q>n;
  const x0=col*cw+((cw-q)>>1),y0=row*ch+(PT2.list.crop_y||6);g.drawImage(im,x0,y0,q,q,(cv.width-n)>>1,cv.height-n,n,n);}
if(HD.on){
  {const c=document.createElement('style');c.textContent=`
#talkPortrait.p2{position:fixed;float:none;margin:0;pointer-events:none}
#talkPortrait.p2 canvas{background:none!important;box-shadow:none!important}
#talkPortrait.p2 .nm{display:none}`;document.head.appendChild(c);}
  fetch('spr/hd/port2/port2.json?b='+BUILD_ID,{cache:'no-store'}).then(r=>r.ok?r.json():null).catch(()=>null).then(L=>{
    if(L&&L.v===1&&L.ids&&L.cw&&L.ch){PT2.list=L;PT2.cw=L.cw;PT2.ch=L.ch;PT2.on=true;}});
  // the box hidden, moved or resized: the bust follows it
  {const t=$('talk');const follow=()=>{const box=$('talkPortrait');if(box&&box.classList.contains('p2')){if(t.hidden)box.style.visibility='hidden';else port2Place(box);}};
   new MutationObserver(follow).observe(t,{attributes:true,attributeFilter:['hidden','style','class']});addEventListener('resize',follow);}
  const _pt2Draw=drawPortrait;
  drawPortrait=function(cv,id,expr){const talk=!!(cv&&cv.closest&&cv.closest('#talkPortrait'));
    if(port2Has(id)){
      if(typeof PLV!=='undefined'&&PLV.live)PLV.live.delete(cv);
      if(talk)port2Size(cv,true);
      if(PT2.img[id]){port2Paint(cv,id,expr);return true;}
      port2Load(id);if(talk){cv.getContext('2d').clearRect(0,0,cv.width,cv.height);return true;}}
    if(talk)port2Size(cv,false);
    return _pt2Draw.apply(this,arguments);};
  window.__pt2={st:()=>({on:PT2.on,ids:PT2.list?Object.keys(PT2.list.ids):[],loaded:Object.keys(PT2.img),state:Object.assign({},PT2.st)}),expr:(id,e)=>PT2.list&&PT2.list.ids[id]?port2Expr(PT2.list.ids[id],e):null};}
