/* ================= new pictures in old things' places, behind ?v3=1 (docs/V3_BUILD.md; the owner's decision 102). A table, and the few
   lines that read it. Whatever stood in the valley under an old name keeps its place, its solid part and what it does; only its picture
   changes, everywhere at once.
   art3(name,[w,h,foot x,foot y],more)   the game's sprite v3_<name>, from spr/v3/<name>.png. more: any of a sprite's own fields;
                                         moon:1 when there is a <name>_moon.png (its cold edge by night)
   SWAP3   old name: [new picture,w,h,foot x,foot y,more]. foot = the px of the picture that stands on the ground at the thing's place;
           what else touches the ground is in spr/v3/touch.json. more.n = the picture for the night (a lit window), or none.
           The old picture's own steps and smoke go with it: a new house has its step drawn on, and more.chim says where it smokes
   Old names that share a picture are written side by side: 'a b c'. Not in here: people, animals, the ground, the rooms (rooms3.js).
   ================= */
function img3(src,then){if(IMG[src]){then&&then(IMG[src]);return;}const im=new Image();im.onload=()=>{IMG[src]=im;then&&then(im);};
  im.onerror=()=>{if(typeof PACK!=='undefined'&&PACK[src]&&im.src!==PACK[src]){im.src=PACK[src];return;}console.warn('no art: '+src);};im.src=src+'?b='+BUILD_ID;}
function art3(k,q,more){const m=Object.assign({src:'spr/v3/'+k+'.png',fw:q[0],fh:q[1],ax:q[2],ay:q[3],foot:[0,0,0,0]},more||{});if(m.moon===1)m.moon='spr/v3/'+k+'_moon.png';SPR['v3_'+k]=m;
  for(const src of [m.src,m.moon])if(src)img3(src);return m;}
const SWAP3={
  'barn_b barn':['barn',268,248,134,238,{moon:1,foot:[-3.6,-3.4,3.6,0]}],
  'silo':['silo',76,214,38,206,{moon:1}],
  'windpump':['windpump',84,200,36,192,{moon:1}],
  'blades':['blades',72,72,36,64,{moon:1,clips:{a:{S:[0,48]}}}],
  'shed':['shed',118,134,57,124,{moon:1,foot:[-1.2,-1.1,1.2,0]}],
  'shed_b':['woodshed',118,104,57,95,{moon:1,foot:[-1.5,-1,1.5,0]}],
  'cart':['cart',104,72,54,66,{moon:1}],
  'plough l35_plough':['plough',78,50,36,46,{moon:1}],
  'hay hay_b':['bale',70,50,34,44,{moon:1}],
  'barrel barrel_b':['barrel',34,40,17,36,{moon:1}],
  'crate crate_b':['crate',38,38,19,34,{moon:1}],
  'sacks':['sacks',52,44,24,41,{moon:1}],
  'firewood':['firewood',62,40,31,36,{moon:1}],
  'lumber':['lumber',66,34,33,30,{moon:1}],
  'bucket':['bucket',26,30,13,26,{moon:1}],
  'choppingblock':['chopping_block',56,50,22,45,{moon:1}],
  'pumpkin':['pumpkin',30,28,15,24,{moon:1}],
  'pumpkin_b':['pumpkin_pale',30,28,15,24,{moon:1}],
  'jack':['jack',30,28,15,24,{moon:1}],
  'drum':['drums',50,46,25,41,{moon:1}],
  'tyres':['tyres',58,46,28,41,{moon:1}],
  'wheel':['cartwheel',60,62,28,57,{moon:1}],
  'clothesline':['clothesline',142,78,71,72,{moon:1}],
  'anvil':['anvil',54,48,26,43,{moon:1}],
  'parkbench':['bench',72,48,36,43,{moon:1}],
  'lamp':['lamp_post',32,92,16,88,{moon:1,n:'lamp_post_lit'}],
  'st_church':['sign_church',60,84,29,80,{moon:1}],
  'st_hill':['sign_hill',60,84,29,80,{moon:1}],
  'birdbath':['birdbath',38,50,19,45,{moon:1}],
  'g_coffins':['coffins',84,62,42,57,{moon:1}],
  'trashcan':['bin',32,44,16,40,{moon:1}],
};
/* The boards along the roads: put together here, whatever they say, from two small sheets (tools/art2x/reset/signs_f.py): the board (sign_bits) and the letters
   (sign_letters). Long words go on two lines. SIGN3.own = a board that has a picture of its own. */
const SIGN3={o:"ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.-&?$'",w:'444444441444544444454554444244444444135441',own:{'HOLLOW ACRE':['sign_farm',74,78,12,74,{moon:1}]},cw:7,bw:160};
function sign3(label,flip){const red=label[0]==='!',L=(red?label.slice(1):label).toUpperCase().replace(/[’‘]/g,"'").replace(/[^A-Z0-9 .\-&?$'·]/g,''),key='sign:'+label+(flip==='plain'?':P':flip?':L':'');if(SPR[key])return key;
  const own=SIGN3.own[L];if(own){SPR[key]=art3(own[0],own.slice(1,5),Object.assign({foot:[-.15,-.1,.15,0]},own[5]));return key;}
  const cw=c=>c===' '?4:+SIGN3.w[SIGN3.o.indexOf(c)]+1,wd=s=>[...s].reduce((n,c)=>n+cw(c),0)-1;let T=L.split('·').map(s=>s.trim()).filter(Boolean).slice(0,2);
  if(T.length===1&&wd(T[0])>92){const s=T[0];let k=-1;for(let i=0;i<s.length;i++)if(s[i]===' '&&(k<0||Math.abs(i-s.length/2)<Math.abs(k-s.length/2)))k=i;if(k>0)T=[s.slice(0,k),s.slice(k+1)];}
  const two=T.length>1,H=two?27:17,bw=Math.min(SIGN3.bw,Math.max(34,...T.map(wd))+16),tip=flip==='plain'?0:11,bx=flip===true||flip==='left'||(flip&&flip!=='plain')?tip:0,w=bw+tip,h=two?62:58,posts=bw>66?[bx+Math.round(bw*.2)-5,bx+Math.round(bw*.8)-5]:[bx+Math.round(bw/2)-5];
  const make=night=>{const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d'),e=night?'_moon':'';
    img3('spr/v3/sign_bits'+e+'.png',B=>img3('spr/v3/sign_letters.png',A=>{const y=two?20:0,n=Math.floor(bw/2);for(const x of posts)g.drawImage(B,0,50,10,56,x,h-56,10,56);
      if(night)g.clearRect(bx,1,bw,H);g.drawImage(B,0,y,n,H,bx,1,n,H);g.drawImage(B,SIGN3.bw-(bw-n),y,bw-n,H,bx+n,1,bw-n,H);
      if(tip){if(bx)g.drawImage(B,180,y,12,H,0,1,12,H);else g.drawImage(B,164,y,12,H,bw-1,1,12,H);}if(night)return;
      T.forEach((s,i)=>{let X=bx+Math.round((bw-wd(s))/2);for(const ch of s){if(ch!==' ')g.drawImage(A,SIGN3.o.indexOf(ch)*SIGN3.cw,0,SIGN3.cw,9,X,(two?4+i*13:6),SIGN3.cw,9);X+=cw(ch);}});
      if(red){const d=g.getImageData(0,1,w,H),D=d.data;for(let i=0;i<D.length;i+=4)if(D[i]>205&&D[i+1]>195){D[i]=196;D[i+1]=44;D[i+2]=34;}g.putImageData(d,0,1);}}));return c;};
  IMG[key]=make(0);IMG[key+':moon']=make(1);SPR[key]={src:key,moon:key+':moon',fw:w,fh:h,ax:posts.length>1?(posts[0]+posts[1])/2+5:posts[0]+5,ay:h-2,foot:[-.15,-.1,.15,0]};return key;}
if(V3.on&&typeof signSprite==='function')signSprite=sign3;   // every board the world asks for, from here on
if(V3.on){for(const [ks,[to,w,h,x,y,more]] of Object.entries(SWAP3)){const o=Object.assign({},more),n=o.n;delete o.n;const m=art3(to,[w,h,x,y],o),N=n?art3(n,[w,h,x,y],o):null;
    for(const k of ks.split(' ')){const was=SPR[k];if(!was)continue;SPR[k]=Object.assign({},was,m,{foot:o.foot||was.foot,steps:null,door_w:0,chim:o.chim||null});if(N)SPR[k+'_n']=Object.assign({},SPR[k],N,{foot:SPR[k].foot});else delete SPR[k+'_n'];
      if(typeof HD!=='undefined'){if(HD.spr)delete HD.spr[k];if(HD.lazy)delete HD.lazy[k];}}}
  v3Part('swap3');}
