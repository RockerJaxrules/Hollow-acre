/* ================= a picture stands in the middle of its frame, on whole pixels, every thing in the same place.
   - icMid: a thing's picture (bag, toolbar, chests, benches, shops, gifts, the paper beside them) was drawn as it stands on the ground, so a low one hung at the
     foot of its slot. Here what is drawn is moved to the middle of its cell; where one pixel is over, it is over on the right and below.
   - The wardrobe's small pictures show a part of you. Their windows were cut for the figure of before: heads without a chin, trousers in the air, hair across the
     frame. Each fills its frame to the edge now, with your middle (x 24) in its middle; 2, 3 or 4 screen pixels to one of yours.
   - A saved outfit stands in its slot at twice its size (it was one and a half, so its pixels were uneven), on your own body.
   - A thing you drag hangs by its middle from the pointer.
   The test: tools/v3/test_mid.js, over every thing there is. ================= */
function icMid(c){const w=c.width,h=c.height,s=Math.max(1,w/32|0);if(!w||!h)return c;let d;try{d=c.getContext('2d').getImageData(0,0,w,h).data;}catch(e){return c;}
  let a=w,b=h,A=-1,B=-1;for(let y=0;y<h;y++)for(let x=0;x<w;x++)if(d[(y*w+x)*4+3]>16){if(x<a)a=x;if(x>A)A=x;if(y<b)b=y;if(y>B)B=y;}if(A<0)return c;
  const dx=(Math.floor((w-A-1+a)/2/s)*s)-a,dy=(Math.floor((h-B-1+b)/2/s)*s)-b;if(!dx&&!dy)return c;const o=document.createElement('canvas');o.width=w;o.height=h;o.getContext('2d').drawImage(c,dx,dy);return o;}
if(V3.on&&SK3.on&&SH.on){
  const HEAD=[0,6,48,40],SKIN=[8,16,32,26],FACE=[12,20,24,20],BODY=[8,33,32,26],LEGS=[8,38,32,26],FEET=[12,44,24,20];
  Object.assign(WDU_CROP,{hair:HEAD,dye:HEAD,headacc:HEAD,ear:HEAD,hat:[0,4,48,40],beard:SKIN,glasses:SKIN,mole:SKIN,scar:SKIN,paint:SKIN,blush:SKIN,freckles:SKIN,
    brows:FACE,eyes:FACE,lips:FACE,liner:FACE,shadow:FACE,pnose:FACE,pbrow:FACE,plip:FACE,top:BODY,outer:BODY,pat:BODY,bottom:LEGS,shoes:FEET,socks:FEET,
    neck:[8,30,32,26],waist:[8,36,32,26],wrist:[8,36,32,26],hand:[8,36,32,26],tattoo:[8,30,32,26],back:[0,24,48,40]});
  const st=document.createElement('style');st.id='mid3';st.textContent=`html.ui3 #creator#creator .wdr .wdi .wdT canvas{clip-path:inset(5px)}html.ui3 #creator#creator .wdr .wdi .wdT canvas[height="26"]{clip-path:inset(4px 5px)}
html.ui3 #creator#creator .wdr .wdSlot canvas{width:96px!important;height:112px!important;object-fit:cover;object-position:50% 100%}html.ui3 #dragGhost{margin:calc(20px - 16px*var(--u)) 0 0 calc(20px - 16px*var(--u))!important}html.ui3 :is(#sto3Ghost,#sbGhost){width:calc(32px*var(--u));height:calc(32px*var(--u))}`;document.head.appendChild(st);
  // (kept without its body, every outfit was drawn on the man of before)
  const _d=wduSlotDraw;wduSlotDraw=function(cv,w){if(w&&!w.body&&S.look.body)w.body=S.look.body;return _d.apply(this,arguments);};}
