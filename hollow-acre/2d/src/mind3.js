/* ================= the quiet horror, behind ?v3=1 (OWNER_QUEUE 200, 208): one thing at a time in a place you know, and nobody says a word about it.
   Each of these happens once in a farm, can be missed, and leaves nothing in the save but that it was (S.v3.mind {done:{id:day}, last}). None of them is in
   the way of anything you have to do; none begins in a scene, a talk, a menu or a making game; and what they change is set while it can't be seen.
   MIND3_EV  the list: {id, when() it may begin, set(e) what is put there, tick(dt,e) true when it's over, off(e) all as it was, draw(D,e), look:{at,r,label,say}, gap}
             in:'cabin' (or another room): it may only begin as you come through that room's door, before the dark has lifted
   MIND3.cur the one that is going on     MIND3.only an id, or '-' for none (the tests)     md3Done(id)
             sign:{t,at(e)}: md3Leaf(), t seconds after it has begun, from there     stay:1 with in: it isn't over when you leave the room
   MIND3.restDay(day) true for the days on which nothing of this kind begins, neither by day nor in the night after it, whoever has it to give; without a day: now
   What is heard with them is music3.js's: mus3Mood('still'|'hush'|'dread'|'wrong', seconds).
   ONE: a step too many, his chair, three knocks, a handful of earth, the word in the book, the bell at Coyle's. TWO: the chair by the bed, the wet boards,
   the glass that is late, the man by the corn, two sugars, the tune through the wall. ================= */
const MIND3={on:V3.on,cur:null,only:'',room:undefined,inT:0,walk:0,px:0,pz:0,still:0,err:0,log:[],refl:[]};
const md3S=()=>{const v=v3S();let m=v.mind;if(!m||typeof m!=='object')m=v.mind={v:1};if(!m.done)m.done={};return m;};
// one whole day and night in each chapter with nothing, from six in the morning to six the next. The story's scenes come as ever; what would have come then comes later, or not at all
MIND3.restDay=d=>[2,6,11].includes(d===undefined?S.hour<6?S.day-1:S.day:d);
const md3Done=id=>!!(S.v3&&S.v3.mind&&S.v3.mind.done&&S.v3.mind.done[id]);
// the sign: one dry corn leaf drawn over another, once, hardly louder than the stove, from the side where it will be. It comes before what the Hollow does, and before nothing else in the game
function md3Leaf(x,z){if(!A.ok)return;const pan=clamp((x-P.x)/6,-.8,.8),far=clamp(1.15-Math.hypot(x-P.x,z-P.z)/26,.4,1);MIND3.leaf=(MIND3.leaf||0)+1;
  for(let i=0;i<7;i++)A.hiss(.016+(i%3)*.006,.021*far*Math.sin(Math.PI*(i+1)/8),'bandpass',3300+(i*733)%1500,{q:2.4,pan,delay:i*.041+(i%2)*.013});A.hiss(.11,.009*far,'bandpass',2500,{q:1.6,slide:3600,pan,delay:.33});}
if(MIND3.on){
  const beat=(...q)=>!!ST3.b&&q.includes(ST3.b.id),f=()=>st3S().f,mood=(n,t)=>{if(typeof mus3Mood==='function')mus3Mood(n,t);},now=()=>S.day*24+S.hour+(S.hour<5?24:0),dark=()=>S.hour>=19||S.hour<4;
  // nothing else is going on: you walk about, and that's all
  const free=()=>S.mode==='play'&&!S.paused&&st3Has()&&!ST3.busy&&!(typeof CUT3!=='undefined'&&CUT3.cur)&&!TK3.on&&!(typeof CP3!=='undefined'&&CP3.busy)&&!(typeof STG!=='undefined'&&STG)&&!cine&&!S.bound;
  const two=()=>kp3Ch()===2&&st3Is('ch2'),hunt=()=>typeof KP3!=='undefined'&&!!KP3.w&&KP3.w.mode==='come',cab=(x,z)=>({x:ROOMS.cabin.ox+x,z:ROOMS.cabin.oz+z});
  const thing=(re,room)=>OBJ.find(o=>o.room===(room||'cabin')&&!o.hide&&!o.furnKey&&re.test(o.spr));
  // his chair stands somewhere else, or another way round: the chair itself, and the ground it stands on
  const hisChair=()=>{const t=thing(/^in_table$/);let b=null,bd=9;if(t)for(const o of OBJ)if(o.room==='cabin'&&!o.hide&&!o.furnKey&&/^in_chair[NESW]?$/.test(o.spr)){const d=Math.hypot(o.x-t.x,o.z-t.z)-(o.x>t.x?.5:0);if(d<bd){bd=d;b=o;}}return b;};
  const chair=(e,spr,x,z)=>{const o=hisChair();if(!o||P.sit)return false;e.o=o;e.was=[o.spr,o.x,o.z,o.night];o.spr=spr;o.night=null;if(x!==undefined){const r=rects.find(r=>o.x>r.x0&&o.x<r.x1&&o.z-.06>r.z0&&o.z-.06<r.z1+.02&&r.x1-r.x0<.9);o.x=x;o.z=z;if(r){e.r=r;e.rw=[r.x0,r.z0,r.x1,r.z1];r.x0=x-.3;r.x1=x+.3;r.z0=z-.25;r.z1=z;}}return true;};
  const chairBack=e=>{if(!e.o)return;[e.o.spr,e.o.x,e.o.z,e.o.night]=e.was;if(e.r)[e.r.x0,e.r.z0,e.r.x1,e.r.z1]=e.rw;e.o=e.r=null;};
  const next=()=>typeof H3!=='undefined'&&H3.up?H3.cur:'main';   // (which room of the house you are in: house3.js)
  const door=()=>{const R=ROOMS.cabin;return Math.hypot(P.x-(R.ox+R.door),P.z-(R.oz+R.d));};
  const out=e=>S.room!==(e.in||null);
  // where he stands: at the south end of the corn, the rows straight ahead of him
  let spot;const cornSpot=()=>{if(spot!==undefined)return spot;const M=PLACE_MARKS.deep_corn,c=M&&M.edge_s;if(!c||typeof t3Dist!=='function')return null;const corn=(x,z)=>t3Dist(x,z)==='corn'&&!t3Way(x,z);let b=null,bd=99;
    for(let x=c[0]-6;x<=c[0]+26;x+=.5)for(let z=c[1]-4;z<=c[1]+18;z+=.5){const d=Math.hypot(x-c[0],z-c[1]);if(d>=bd||corn(x,z)||corn(x,z+.5)||solid(x,z,.35)||[-1.05,-.6,.6,1.05].some(w=>corn(x+w,z)||corn(x+w,z+.45))||[1,2,3,4,5].some(k=>M['hook'+k]&&Math.hypot(M['hook'+k][0]-x,M['hook'+k][1]-z)<1.3))continue;
      if([1,1.9,2.8,3.7,4.6,5.5,6.4,7.4].every(q=>[-.9,0,.9].every(w=>corn(x+w,z-q)))){b={x,z};bd=d;}}return spot=b;};
  const px=(g,x,y,rows,pal)=>rows.forEach((r,j)=>{for(let i=0;i<r.length;i++)if(pal[r[i]]){g.fillStyle=pal[r[i]];g.fillRect(x+i,y+j,1,1);}});
  const EARTH=['.....kkk.......','...kkabakkk....','..kabcbaabakk..','.kabbaabcbaaak.','kaabkaabbakaabk','.kkakkkaakkkkk.','k..kk..kk...k..'],EP={k:'#24130e',a:'#4a2e1e',b:'#66452e',c:'#8a6040'};

  const MIND3_EV=MIND3.ev=[
    // ---------------- one
    // the road home from the wake, by day: you stop, and a foot comes down behind you
    {id:'step',sign:{t:0,at:()=>({x:P.x-P.fx*3,z:P.z-P.fz*3})},gap:0,when:()=>beat('lane')&&!S.room&&MIND3.walk>9,set(e){mood('still',14);},tick(dt,e){if(out(e))return true;e.t+=dt;if(e.at)return e.t>e.at+2.6;
        if(e.t>11){mood('');return 'later';}if(MIND3.still>.06&&MIND3.walk>12){e.at=e.t;const c=A.ctx;setTimeout(()=>{if(!A.ok||A.ctx!==c)return;SFX.step(false);A.hiss(.1,.085,'lowpass',520);},470);}return false;}},
    // you planted his nine squares; his chair has been turned to the window
    {id:'chair',in:'cabin',sign:{t:.9,at:e=>e.o},gap:0,when:()=>S.day===1&&beat('split','dusk')&&S.hour>=16.5,set(e){if(!chair(e,'v3_cabin_chair_N'))return false;mood('still',6);},tick:(dt,e)=>out(e),off:chairBack,look:{at:e=>e.o,r:.95,say:'His chair. It was at the table.'}},
    // he knocked three times at the door, and has gone; the same three again, from the wall by the bed
    {id:'knock',sign:{t:1,at:()=>cab(-1,2)},gap:.4,when:()=>S.room==='cabin'&&!!f().will&&S.day<=3&&dark()&&!two()&&MIND3.inT>13&&!hunt(),set(e){mood('still',11);},tick(dt,e){e.t+=dt;if(!e.k&&e.t>3.6){e.k=1;for(let i=0;i<3;i++)setTimeout(()=>{if(!A.ok)return;SFX.thud(-.75,.24);A.hiss(.05,.05,'bandpass',900,{pan:-.75});},i*230);}return e.t>9;}},
    // what you let fall on a box that sounded empty
    {id:'earth',in:'cabin',sign:{t:.9,at:()=>cab(4.2,3.7)},gap:0,when:()=>S.day>=2&&S.day<=3&&!!f().earth&&!two(),set(e){if(!thing(/^in_table$/))return false;mood('hush',40);},tick:(dt,e)=>out(e),off(){mood('');},
      draw(D,e){const o=thing(/^in_table$/);if(!o)return;D.push({z:o.z+.03,mind:1,draw(){px(ctx2,sx(o.x),sz(o.z)-33,EARTH,EP);}});},look:{at(){const o=thing(/^in_table$/);return o?{x:o.x+.2,z:o.z+.12}:null;},r:1.1,say:'Earth, on the table. About a handful. It’s still wet.'}},
    // your own line, and two words of it gone
    {id:'mine',page:1,gap:0,when:()=>S.day>=2&&!!f().will},
    // the bell at Coyle's, and nobody has come in
    {id:'bell',gap:0,when:()=>S.room==='store'&&S.day>=2&&S.day<=4&&!two()&&MIND3.inT>4&&!!ST3.cast.mae&&Math.hypot(P.x-(ROOMS.store.ox+ROOMS.store.door),P.z-(ROOMS.store.oz+ROOMS.store.d))>2.2,set(e){mood('still',8);e.c=ST3.cast.mae;},
      tick(dt,e){if(S.room!=='store'||!ST3.cast.mae)return true;e.t+=dt;if(!e.k&&e.t>1.5){e.k=1;CUT3_SFX.doorbell();}if(e.t>1.9&&e.t<4.2){const n=npcById('mae');if(n){n.dir='S';e.c.dir='S';}}return e.t>6;}},
    // ---------------- two
    // somebody has sat up with you
    {id:'watch',in:'cabin',sign:{t:.9,at:e=>e.o},gap:8,when:()=>two()&&S.day>=4&&S.hour>=5&&S.hour<12&&!!thing(/^in_bed$/),set(e){const b=thing(/^in_bed$/);if(!chair(e,'v3_cabin_chair_W',b.x+1.08,b.z-.5))return false;mood('hush',45);},tick:(dt,e)=>out(e),off(e){chairBack(e);mood('');},
      look:{at:e=>e.o,r:1,say:'His chair, pulled up to your bed. The seat’s warm.'}},
    // a hook with nothing on it, and what has run off it in the night
    {id:'hook',in:'cabin',sign:{t:.9,at:e=>e.p},gap:8,when:()=>two()&&S.day>=3&&S.hour>=5&&S.hour<12&&!(typeof raining==='function'&&raining()),set(e){e.p=cab((ROOMS.cabin.door||3)-1.3,(ROOMS.cabin.d||6)-.42);e.n=1.5;mood('still',60);},
      tick(dt,e){if(out(e))return true;e.n-=dt;if(e.n<=0){e.n=4;e.d=.42;}if(e.d>0){e.d-=dt;if(e.d<=0&&A.ok){A.tone(1250,.07,'sine',.05,{slide:640,verb:true});A.tone(520,.09,'sine',.03,{delay:.02,slide:300});}}return false;},off(){mood('');},
      draw(D,e){const X=sx(e.p.x),Y=sz(e.p.z);D.push({z:ROOMS.cabin.oz+.1,mind:1,draw(){const g=ctx2;g.fillStyle='rgba(28,16,12,.5)';for(const [x,y,w] of [[-9,-3,17],[-13,-2,27],[-14,-1,29],[-12,0,26],[-7,1,15],[10,2,5],[-16,2,3]])g.fillRect(X+x,Y+y,w,1);g.fillStyle='rgba(168,190,206,.5)';g.fillRect(X-8,Y-2,7,1);g.fillRect(X+4,Y-1,4,1);g.fillRect(X-3,Y,3,1);
          const r=e.n>3.2?(4-e.n)*12:0;if(r>1){g.fillStyle='rgba(190,210,224,.4)';g.fillRect(X-Math.round(r)+1,Y-1,2,1);g.fillRect(X+Math.round(r)-1,Y-1,2,1);}}});
        if(e.d>0)D.push({z:e.p.z+.05,mind:1,draw(){const u=1-e.d/.42,y=Math.round(Y-34+33*u*u);ctx2.fillStyle='#c0dae2';ctx2.fillRect(X,y-2,1,3);ctx2.fillStyle='#809aa6';ctx2.fillRect(X+1,y-1,1,2);}});},
      look:{at:e=>e.p,r:.9,say:'The hook’s empty. The boards under it are wet.'}},
    // your own face, half a second behind you
    {id:'late',sign:{t:0,at:()=>({x:P.x,z:P.z-1})},gap:8,when:()=>two()&&glass()&&(md3S().gl||0)>=4&&MIND3.still>1.1,set(e){e.t=0;mood('still',12);},tick(dt,e){if(S.room!=='cabin')return true;e.t+=dt;const m=thing(/^in_mirror$/);if(!m)return true;const d=Math.abs(P.x-m.x);if(MIND3.still<.05)e.went=1;return e.t>10||(e.went&&MIND3.still>.9);},late:.62},
    // somebody by the corn with his back to you. You come nearer, and he walks into it, at an old man's pace, and the rows close behind him
    {id:'corn',sign:{t:.2,at:e=>({x:e.x,z:e.z0})},gap:8,when(){if(!two()||S.day<4||S.room||S.hour<17.5||S.hour>19.4||hunt()||typeof cut3ElIn!=='function'||!cut3ElIn())return false;const c=cornSpot();return !!c&&Math.hypot(P.x-c.x,P.z-c.z)<42&&!onScreen(c.x,c.z,80);},
      set(e){const c=cornSpot();e.x=c.x;e.z=e.z0=c.z;e.a=e.v=e.seen=e.up=0;},
      tick(dt,e){if(S.room)return e.seen?true:'later';if(!e.up){if(e.lt>7&&!onScreen(e.x,e.z,80))e.up=1;return e.lt>90?'later':false;}
        const on=onScreen(e.x,e.z-.8,-14),d=Math.hypot(P.x-e.x,P.z-e.z),deep=e.z0-e.z-.9;if(on){if(!e.seen)mood('still',30);e.seen+=dt;}
        if(!e.seen)return S.hour>20.2||S.hour<12?'later':false;if(!on&&e.seen>.5)return true;if(deep>2.4&&(d<1.8||deep>7))return true;   // (he is among the rows by then, and there is nobody to come up with)
        if(!e.go&&(d<3.2||(d<5.2&&e.seen>1.2)||e.seen>16))e.go=e.seen;if(e.go&&e.seen>e.go+.45){e.v=Math.min(deep>1?1.7:.95,e.v+dt*1.5);e.z-=e.v*dt;e.a+=e.v*dt;if(typeof al3Goes==='function')al3Goes(e,e.x,e.z,dt,1.15,1);}return false;},off(e){mood('');if(typeof AR3S!=='undefined')AR3S.mv.delete(e);},
      fr:e=>['v3_elias_back','walk','N',e.v?1+Math.floor(e.a*16)%8:0],
      draw(D,e){if(S.room||!e.up)return;D.push({z:e.z,mind:1,draw(){const q=BY.corn.fr(e),c=cut3Elias(q[3],1,'own'),X=Math.round(sx(e.x)),Y=Math.round(sz(e.z));footShadow(q,X,Y);ctx2.drawImage(c,X-c.ax,Y-c.ay);}});}},
    // she answers what you hadn't asked
    {id:'answer',talk:'agnes',gap:8,when:()=>two()&&S.day>=3,line:{w:'agnes',t:'“Two sugars. He always told people none.”',x:'happy'}},
    // the valley's tune from the next room, where nobody is. You go to look, and it stops
    {id:'tune',sign:{t:.6,at:e=>({x:P.x+(e.rm==='main'?4:-4),z:P.z})},gap:8,when:()=>two()&&S.day>=3&&S.room==='cabin'&&dark()&&MIND3.inT>22&&door()>2.1&&MIND3.still>.8&&st3Lit()&&!hunt()&&houseTier()<2,set(e){e.rm=next();mood('wrong',70);},tick(dt,e){e.t+=dt;return e.t>62||S.room!=='cabin'||next()!==e.rm||door()<1.5||hunt();},off(){mood('still',4);}}];
  const BY={};for(const e of MIND3_EV)BY[e.id]=e;

  // ---- which, and when
  const spaced=e=>{const l=md3S().last;return l===undefined||l>now()||now()-l>=Math.max(.34,e.gap||0);};
  const may=e=>!(e.shut&&MIND3.only!==e.id)&&!md3Done(e.id)&&(MIND3.only?MIND3.only===e.id:!MIND3.restDay()&&spaced(e))&&(()=>{try{return !!e.when();}catch(x){return false;}})();
  const mark=e=>{const m=md3S();m.done[e.id]=S.day;m.last=+now().toFixed(2);MIND3.log.push(e.id);};
  const begin=q=>{const e=Object.assign({},q,{t:0,lt:0});if(e.set&&e.set(e)===false)return false;MIND3.cur=e;mark(e);return true;};
  const end=why=>{const e=MIND3.cur;if(!e)return;MIND3.cur=null;if(e.off)try{e.off(e);}catch(x){console.error(x);}if(why==='later'){delete md3S().done[e.id];MIND3.log.pop();MIND3.wait=performance.now()+20000;}};
  // (a farm is opened, or left: nothing of the last one stays)
  for(const n of ['newgame'])v3On(n,()=>end());{const _l=loadGame;loadGame=function(){end();MIND3.room=undefined;return _l.apply(this,arguments);};}
  {const _u=update;update=function(dt){const r=_u.apply(this,arguments);try{
    if(S.mode==='title'){if(MIND3.cur)end();return r;}
    const mv=Math.hypot(P.x-MIND3.px,P.z-MIND3.pz);MIND3.px=P.x;MIND3.pz=P.z;if(mv>2)MIND3.walk=0;else if(mv>.002){MIND3.walk+=mv;MIND3.still=0;}else{MIND3.still+=dt;if(MIND3.still>1.6)MIND3.walk=0;}
    const R=S.room||null,come=R!==MIND3.room;if(come){MIND3.room=R;MIND3.inT=0;MIND3.walk=0;}else if(free())MIND3.inT+=dt;
    if(R==='cabin'&&glass()){if((MIND3.gt=(MIND3.gt||0)+dt)>.5&&!MIND3.gs){MIND3.gs=1;const m=md3S();if((m.gl||0)<9)m.gl=(m.gl||0)+1;}}else MIND3.gt=MIND3.gs=0;   // (how often you have looked into it)
    refl(R);
    if(MIND3.cur){const e=MIND3.cur;if(e.in&&!e.stay&&R!==e.in)end();else if(free()){e.lt+=dt;if(e.sign&&!e.sg&&e.lt>=e.sign.t){e.sg=1;const q=e.sign.at(e);if(q)md3Leaf(q.x,q.z);}const o=e.tick(dt,e);if(o)end(o);}}
    else if(st3Has()&&S.mode==='play'&&!(MIND3.wait>performance.now())){const ok=free();if(ok||come)for(const e of MIND3_EV){if(e.talk||e.page||!!e.in!==come||(e.in&&e.in!==R))continue;if(!may(e))continue;if(begin(e))break;}}
  }catch(x){if(!MIND3.err++)console.error('mind3',x);if(MIND3.cur)try{end();}catch(y){}}return r;};}

  // ---- what is seen
  {const _e=sunEnd;sunEnd=function(){const e=MIND3.cur;try{if(e&&e.fr&&e.up&&!S.room&&typeof DX!=='undefined'&&DX.sun&&!DX.sun.lamp)sunActor(sx(e.x),sz(e.z),40,{_fr:e.fr(e)});}catch(x){}return _e.apply(this,arguments);};}   // (his shadow, as everybody has one)
  {const _l=lifeDrawables;lifeDrawables=function(D){const r=_l.apply(this,arguments);try{const e=MIND3.cur;if(e&&e.draw&&(!e.in||e.stay||S.room===e.in))e.draw(D,e);if(S.room==='cabin')reflDraw(D);}catch(x){if(!MIND3.err++)console.error('mind3',x);}return r;};}
  {const _l=lifeLight;lifeLight=function(t,L){const r=_l.apply(this,arguments);try{const e=MIND3.cur;if(e&&e.light&&!S.room&&S.mode!=='title')e.light(t,L,e);}catch(x){if(!MIND3.err++)console.error('mind3',x);}return r;};}
  MIND3.lib={beat,f,mood,dark,free,two,hunt,cab,thing,chair,chairBack,next,door};
  st3Use({at:()=>{const e=MIND3.cur;return e&&e.look&&!e.looked&&(e.stay||S.room===(e.in||null))?e.look.at(e):null;},r:1,on:()=>{const e=MIND3.cur;return !!(e&&e.look&&!e.looked&&free());},label:()=>'Look',
    act(){const e=MIND3.cur;if(!e)return;const p=e.look.at(e);if(p)faceTo(p.x,p.z);e.looked=1;tk3Say([{t:typeof e.look.say==='function'?e.look.say(e):e.look.say}]);}});

  // ---- the glass in the kitchen, with no cloth over it, shows who stands in front of it
  const glass=()=>{if(S.room!=='cabin'||!v3Has('rooms3')||CAB3.cloth())return null;const c=typeof nt3S==='function'&&nt3S().mir&&nt3S().mir.cabin;if(c&&c.on)return null;const m=thing(/^in_mirror$/);return m&&Math.abs(P.x-m.x)<.62&&P.z-m.z<2.5?m:null;};
  const refl=R=>{const L=MIND3.refl;if(R!=='cabin'){if(L.length)L.length=0;return;}if(P._fr)L.push([performance.now(),P.x,P.z,P._fr.slice()]);const t=performance.now()-1500;while(L.length&&L[0][0]<t)L.shift();};
  const reflDraw=D=>{const m=thing(/^in_mirror$/),L=MIND3.refl;if(!m||!L.length||CAB3.cloth())return;const c=typeof nt3S==='function'&&nt3S().mir&&nt3S().mir.cabin;if(c&&c.on)return;
    const e=MIND3.cur,t=performance.now()-(e&&e.late?e.late*1000*Math.min(1,e.t/.8):0);let q=L[L.length-1];for(let i=L.length;i--;)if(L[i][0]<=t){q=L[i];break;}
    const [,x,z,fr]=q,dz=z-m.z;if(dz>3.2||Math.abs(x-m.x)>1.1)return;
    D.push({z:ROOMS.cabin.oz-.2,mind:1,draw(){const g=ctx2,X=sx(m.x),Y=sz(m.z),far=clamp((dz-.9)/2.3,0,1);g.save();g.beginPath();g.rect(X-7,Y-59,13,32);g.clip();
      const dir=fr[2]==='N'?'S':fr[2]==='S'?'N':fr[2];g.globalAlpha=.86;drawSpr(fr[0],X+Math.round((x-m.x)*20),Y-8-Math.round(far*5),fr[1],dir,fr[3],{ctx:g});g.globalAlpha=1;g.fillStyle='rgba(190,214,222,.16)';for(let i=0;i<9;i++)g.fillRect(X-7+i,Y-44-i,4,1);g.restore();}});};

  // ---- what is read and said
  {const _b=tk3BookHtml;tk3BookHtml=function(s,w){let h=_b.apply(this,arguments);try{const e=BY.mine;if(MIND3.page>performance.now()||(!MIND3.cur&&S.mode==='play'&&may(e)&&h.includes('Then it’s mine to sell.'))){if(!(MIND3.page>performance.now())){mark(e);MIND3.page=performance.now()+1500;mood('still',7);}h=h.replace('Then it’s mine to sell.','Then it’s mine <s>to sell</s>.');}}catch(x){}return h;};}
  {const _s=tk3Say;tk3Say=function(L,done,o){try{const e=BY.answer;if(!MIND3.cur&&Array.isArray(L)&&L.length&&L.length<4&&!(o&&o.scene)&&!ST3.busy&&S.mode==='play'&&L[0].w===e.talk&&!L.some(l=>l.c||l.ev)&&may(e)){mark(e);mood('still',7);MIND3.ask=performance.now()+120000;L=[e.line,...L];}
    else if(MIND3.ask>performance.now()&&Array.isArray(L)&&L.length&&L[0].w==='agnes'&&!(o&&o.scene)&&!ST3.busy&&S.mode==='play'&&!L.some(l=>l.c||l.ev)){MIND3.ask=0;L=[L[0],{c:[['“Two sugars?”',[{w:'agnes',t:'“In what, dear?”',x:'think'}]],['(Leave it.)',[]]]},...L.slice(1)];}}catch(x){}return _s.call(this,L,done,o);};}
  // ---- and what was frightening before this has its silence, too: the lamp that has burned dry, the post with nothing on it, the face in the glass, the hand that took you
  v3On('lamp',d=>{if(d&&d.dry)mood('still',12);});v3On('mirror',()=>mood('still',7));v3On('hollow',d=>{const q=d&&d.phase;if(q==='gone')mood('still',5);else if(q==='caught')mood('dread',20);});
  v3Part('mind3');
}
