/* ================= smoke over the roofs (OWNER_QUEUE 222): where a fire burns below, smoke comes out of the chimney above.
   Thick while people cook and heat (early, at noon, from late afternoon on), thin in between, none when the house sleeps or stands empty. The farmhouse smokes once
   its stove has been lit. Drawn in pixels: small tight puffs at the chimney's mouth, which grow, loosen and go off with the wind; by night they are blue, and warm
   underneath while they are still near the fire. Takes the place of life.js's grey circles. ================= */
const SM3={on:V3.on,P:[],t:0};
if(SM3.on){
  // a puff: a few round heaps of cloud, lit from the upper left; five sizes, three shapes of each, by day and by night
  const SH=[[[0,0,1],[-.7,.25,.62],[.72,.2,.66],[.1,-.5,.6]],[[0,0,1],[.6,-.35,.6],[-.62,-.15,.7],[.3,.45,.58]],[[0,0,1],[-.5,-.45,.62],[.66,.3,.62],[-.55,.4,.5]]],R=[2.2,3.3,4.6,6,7.4],
    TONE={d:['#f2eeec','#d9d4d8','#b3aebb'],n:['#8b93b4','#69718f','#4b5170'],w:['#f0c89a','#a98d92','#4f5474']},pic={};
  for(const k in TONE)pic[k]=SH.map(sh=>R.map((r,n)=>{const W=Math.ceil(r*1.75)*2+3,m=W>>1,c=document.createElement('canvas');c.width=c.height=W;const g=c.getContext('2d'),T=TONE[k];
    for(let y=0;y<W;y++)for(let x=0;x<W;x++){let b=9,q=null;for(const h of sh){const d=Math.hypot(x-m-h[0]*r,y-m-h[1]*r)/(h[2]*r);if(d<b){b=d;q=h;}}if(b>1)continue;
      if(n>2&&b>.78&&((x+y)&1))continue;   // the big ones fray at the rim
      const s=(x-m-q[0]*r)*.62+(y-m-q[1]*r)*.78,v=s/(q[2]*r);g.fillStyle=k==='w'?(v>.25?T[0]:v>-.3?T[1]:T[2]):v<-.28?T[0]:v<.38?T[1]:T[2];g.fillRect(x,y,1,1);}
    return c;}));
  // the chimneys' mouths, measured on the pictures (from the picture's foot point), where swap3.js and valley3.js were a little or a whole roof out; two pots smoke in turn
  SM3.at={v3_farmhouse_wing:[[-93,-196]],shop_carp:[[61,-231]],h_fenn:[[-50,-207]],inn:[[-136,-275],[-124,-275]],wk_ward:[[52,-202]],h_thorne:[[-34,-175]],v3_store:[[82,-194]],v3_store_lit:[[82,-194]],v3_agnes:[[69,-185]],v3_agnes_lit:[[69,-185]],v3_agnes_out:[[69,-185]],
    v3_post:[[52,-181]],v3_post_lit:[[52,-181]],v3_garage:[[100,-147]],v3_garage_lit:[[100,-147]],v3_parsonage:[[110,-178],[122,-178]],v3_parsonage_lit:[[110,-178],[122,-178]]};
  const LIFE=6.4,lit=h=>{if(typeof VAL3!=='undefined'&&VAL3.fh&&h.e===VAL3.fh[0]){try{return st3Has()?!!(st3S().f&&st3S().f.stove||st3Done('home')):!!S.foundCabin;}catch(e){return false;}}return true;};
  // how long between two puffs, by the hour; 0: no fire
  SM3.gap=h=>{if(!lit(h))return 0;const q=S.hour;if(q<5.2||q>=23)return 0;return q<9||q>=11&&q<13.5||q>=16.5&&q<21.5?.42:.95;};
  {const _u=lifeUpdate;lifeUpdate=function(dt){puffT=9;PUFFS.length=0;_u.apply(this,arguments);if(S.room){SM3.P.length=0;return;}
    for(const h of HOUSES){const m=h.e&&!h.e.hide&&SPR[h.e.spr];if(!m||!m.chim||!onScreen(h.x,h.z,340))continue;const g=SM3.gap(h);if(!g)continue;h.sm3=(h.sm3===undefined?rand()*g:h.sm3)-dt;if(h.sm3>0)continue;h.sm3=g*(.8+rand()*.4);
      const A=SM3.at[h.e.spr]||[m.chim],q=A[h.sm3n=((h.sm3n||0)+1)%A.length];SM3.P.push({x:h.e.x,z:h.e.z,ox:q[0]+(rand()-.5)*1.6,oy:q[1],t:0,k:(rand()*3)|0,a:.75+rand()*.5,s:g<.6?1:.7});}
    for(let i=SM3.P.length-1;i>=0;i--)if((SM3.P[i].t+=dt)>LIFE)SM3.P.splice(i,1);};}
  {const _o=lifeOver;lifeOver=function(t){PUFFS.length=0;_o.apply(this,arguments);if(S.room)return;const q0=typeof windNow==='function'?windNow(t):null,W=q0&&isFinite(q0.v)?q0.v:1,nt=typeof nightK==='number'?nightK:0;
    for(const p of SM3.P){const k=p.t/LIFE,n=Math.min(4,(k*5.2)|0),up=p.t*17-p.t*p.t*.9,X=Math.round(sx(p.x)+p.ox+k*k*34*W*p.a+Math.sin(p.t*1.3+p.k*2)*k*3),Y=Math.round(sz(p.z)+p.oy-1-up);if(X<-20||X>VW+20||Y<-20||Y>VH+20)continue;
      const a=(k<.08?k/.08:k<.45?1:Math.max(0,1-(k-.45)/.55))*.82*p.s,put=(q,al)=>{const c=pic[q][p.k][n];ctx2.globalAlpha=Math.round(al*8)/8;ctx2.drawImage(c,X-(c.width>>1),Y-(c.height>>1));};
      if(nt<.95)put('d',a*(1-nt));if(nt>.05)put(k<.16?'w':'n',a*nt);}
    ctx2.globalAlpha=1;};}
  v3Part('smoke3');
}
