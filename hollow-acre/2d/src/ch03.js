/* ================= chapter 3's own words, behind ?v3=1: "The Lamp in the Window" (docs/script/CH03.md). The chapter is data (docs/script/CH03.q.json)
   and chap3.js plays it; here is only what no other chapter has: the flame you carry from your window to a porch in town, the porches, what
   the evening still wants, Everett's drawing, and the hat. Kept in S.v3.porch: {lit:{who:day}, fl:{from}, first, egg}.
   lm3Lit(who)   whether that porch lamp has been lit off yours      lm3N()   how many have been
   Notice given: porch {who, n} ================= */
const LM3={run:0,g:null,gt:9,out:0,who:'',step:{}};
function lm3S(){const v=v3S();let k=v.porch;if(!k||typeof k!=='object')k=v.porch={v:1};if(!k.lit)k.lit={};return k;}
// whose lamp hangs where: the place, and where beside its door if the valley hasn't a mark for it yet
const LM3_P={mae:['coyle_store',2.3,-.2],agnes:['agnes_house',1.6,-.1],june:['post',1.7,0],hollis:['garage',1.7,0],ezra:['feed',1.7,0],gideon:['forge',1.7,0],dunn:['sheriff',1.7,0],ida:['parsonage',1.7,0],nell:['nell_yard',1.7,0],cora:['school',1.7,0],
  silas:['church',2.2,0],otto:['pond',1.5,0,'shop'],orla:['orchard',1.7,0],abel:['mill',1.7,0],maud:['quarry',1.6,0,'hut'],iris:['post',-1.8,0]};
const LM3_ST=['june','hollis','ezra','gideon','dunn'];   // Main Street's own
function lm3At(id){const L=LM3_P[id],M=L&&PLACE_MARKS[L[0]];if(!M)return null;const m=id==='iris'?M.side_lamp:M.porch_lamp||(id==='mae'||id==='agnes'?M.light:null);if(m)return {x:m[0],z:m[1],h:m[2]||0};const d=M[L[3]||'door'];return d?{x:d[0]+L[1],z:d[1]+L[2]}:null;}
function lm3Stand(id){const L=LM3_P[id],M=L&&PLACE_MARKS[L[0]],m=M&&(id==='iris'?M.side_stand:M.porch_stand);if(m)return {x:m[0],z:m[1]};const p=lm3At(id);return p&&{x:p.x,z:p.z+.95};}
const lm3All=()=>Object.keys(LM3_P).filter(id=>lm3At(id));
const lm3Pic=id=>lm3Own(id)&&!!(PLACE_MARKS[LM3_P[id][0]]||{}).porch_lamp;   // already drawn, and lit, in the house's own picture
const lm3Own=id=>id==='mae'||id==='agnes';   // these two have been lit all along
const lm3Lit=id=>lm3Own(id)||!!lm3S().lit[id];
const lm3N=()=>Object.keys(lm3S().lit).length;
// the porches that burn this evening, hers and Agnes's with them. A number somebody says aloud is the one you can count: Cora's four, Everett's four new ones and his nine are said when it's so, or not at all
const lm3Burn=()=>lm3All().filter(id=>lm3Lit(id)&&!(id==='ida'&&typeof lm3Windy==='function'&&lm3Windy())).length;
// they'd light theirs off yours if you've kept their promise, or done them a job off the board. If that makes too few to get by on, or two days have gone, all of Main Street would
const lm3Did=id=>id==='abel'&&!!(st3S().kept.della||cp3S().seen.job_della)||!!st3S().kept[id]||!!cp3S().seen['job_'+id]||!!cp3S().done[{iris:'ch3_iris',nell:'ch3_nell_kitchen',maud:'ch3_maud'}[id]||'-'];
function lm3Ok(id){if(lm3Did(id))return true;if(!LM3_ST.includes(id))return false;const q=cp3S().q.ch3_relight,c=lm3All().filter(i=>!lm3Own(i)&&(lm3Did(i)||lm3S().lit[i])).length;return c<4||!!(q&&S.day>=q.d+2);}
const lm3Name=id=>{const n=npcById(id);return n?n.def.name.split(' ')[0]:'';};
const lm3Of=id=>id==='silas'?'the churchyard’s':lm3Name(id)+'’s';
const lm3On=()=>cp3On()&&(cp3Ch()>3||!!cp3S().done.ch3_relight||!!(cp3S().q.ch3_relight&&cp3S().q.ch3_relight.i>0));
const lm3Hour=()=>S.hour>=15.5&&S.hour<22;
// the nearest of a list
const lm3Near=L=>{let b=null,d=1e9;for(const id of L){const p=lm3Stand(id);if(!p)continue;const e=Math.hypot(p.x-P.x,p.z-P.z);if(e<d){d=e;b=p;}}return b;};

// ================= the flame. It's your window's, or it's a porch's that was lit off your window's: it's all the same one
function lm3Take(from,p){startAnim('grab',.7,p,()=>{const k=lm3S();k.fl={from};k.first=k.first||S.day;S.fuel=Math.max(S.fuel,30);LM3.run=0;LM3.gt=9;LM3.g=null;SFX.ignite&&SFX.ignite();try{updateHud();}catch(e){}CP3.gt=0;
  if(from==='mae'&&k.out&&!cp3S().seen.flame_out){cp3S().seen.flame_out=S.day;cp3Play('ch3_flame_out');}else kp3Say(from==='window'?'Your lantern’s lit from the window. Walk, don’t run.':'The same flame. Walk, don’t run.',3);try{saveGame(true);}catch(e){}});}
function lm3Out(why){const k=lm3S();if(!k.fl)return;k.fl=null;k.out=S.day;LM3.g=null;SFX.sputter&&SFX.sputter();CP3.gt=0;kp3Say(why+' The flame’s gone. Take it again from the nearest lit porch.',4,true);}
function lm3Light(id){const p=lm3Stand(id),k=lm3S();if(!k.fl||CP3.busy)return;CP3.busy=true;kp3Say('Hold still.',1.1);startAnim('grab',1.3,lm3At(id),()=>{CP3.busy=false;if(!k.fl||lm3Lit(id))return;k.lit[id]=S.day;SFX.ignite&&SFX.ignite();if(A.ok){A.tone(523,1.4,'sine',.03,{verb:true});A.tone(659,1.8,'sine',.026,{verb:true,delay:.16});}
    try{addFriend(id,100);}catch(e){}CP3.gt=0;KP3.wl=null;v3Tell('porch',{who:id,n:lm3N()});try{saveGame(true);}catch(e){}
    // they come to the door to look at it
    const D=cp3D(),R=D&&D.b.ch3_lit&&D.b.ch3_lit[2].filter(r=>r[0]===id&&(id!=='cora'||lm3Burn()===4)),n=npcById(id);if(n&&!ST3.cast[id]&&lm3Out3(id,p.x-1.3,p.z-.15))LM3.step[id]=performance.now()+14000;if(R&&R.length)setTimeout(()=>{if(S.mode==='play'&&!TK3.on)cp3Say(cp3Rows(R.slice(0,1)));},650);});}
// out of their own door, to the lamp, and in at it again; nobody's put down or taken away in front of you
const lm3Door=id=>{const L=LM3_P[id],d=L&&(PLACE_MARKS[L[0]]||{})[L[3]||'door'];return d?{x:d[0],z:d[1]+.3}:null;};
const lm3Seen=(x,z)=>S.mode==='play'&&!S.room&&onScreen(x,z,64);
function lm3Out3(id,x,z){const n=npcById(id),d=lm3Door(id),o={face:'E',via:d};if(typeof cp3Put==='function')return cp3Put(id,x,z,'E',o);const here=n.loc!=='in'&&n.vis&&lm3Seen(n.x,n.z),q=here?n:d;if(!q)return null;const c=st3Put(id,q.x,q.z,'S',{});if(c)st3Walk(id,x,z,{face:'E'});return c;}
function lm3Home(id){if(typeof cp3Off==='function')return cp3Off(id);const c=ST3.cast[id],d=lm3Door(id);if(!d||!lm3Seen(c.x,c.z))return st3Off(id);st3Walk(id,d.x,d.z,{then:()=>st3Off(id)});}
// carrying it: run and it lies flat and goes out; a gust, and you stand still till it's by. Under a roof it's safe
function lm3Carry(dt){const k=lm3S();if(!k.fl){LM3.g=null;return;}if(!lm3Hour()&&!(S.hour>=22&&S.hour<26)){k.fl=null;return;}if(S.fuel<6)S.fuel=6;if(S.room||S.mode!=='play'||CP3.busy||TK3.on)return;
  const v=P.spd||0,mv=v>.6;if(typeof raining==='function'&&raining()){lm3Out('The rain’s got in.');return;}
  if(v>4.2){LM3.run+=dt;if(LM3.run>.3&&!LM3.told){LM3.told=1;kp3Say('It’s lying flat. Walk.',1.6);}if(LM3.run>1.5){LM3.told=0;LM3.run=0;lm3Out('You ran.');return;}}else{LM3.run=Math.max(0,LM3.run-dt*1.5);if(LM3.run<=0)LM3.told=0;}
  if(!LM3.g){if(mv&&(LM3.gt-=dt)<=0)LM3.g={t:0,m:0};return;}
  const G=LM3.g;G.t+=dt;if(!G.s){G.s=1;A.ok&&A.hiss(3.4,.055,'bandpass',420,{q:.7});kp3Say('A gust coming. Stand still, and put your back to it.',2.2);}
  if(G.t>1.3&&G.t<3.1&&mv){G.m+=dt;if(G.m>.8){LM3.gt=8;lm3Out('The wind had it.');return;}}if(G.t>3.3){LM3.g=null;LM3.gt=11+Math.random()*6;}}

// ================= what the evening still wants: the lamp, then its share
const lm3Dusk=()=>S.hour>=15.5||S.hour<5;
const lm3LampOut=()=>lm3Dusk()&&(!kp3S().lamp.lit||kp3LampWants());   // out, or it won't last till morning and there's oil to fill it
const lm3Egg=()=>{const p=st3At('farm_yard','barn');return {x:p.x+2.6,z:p.z+1.5};};
// (a thing on the ground comes and goes only while its spot is out of the picture)
const LM3_ON={};function lm3Latch(k,want,p){const o=LM3_ON[k];if(!!o!==!!want&&(o===undefined||S.mode!=='play'||S.room||!p||!onScreen(p.x,p.z,30)))LM3_ON[k]=!!want;return !!LM3_ON[k];}
// one is there from the morning on. If you've sold it, and by evening you've nothing for the stone, there's one more
const lm3EggB=()=>lm3S().eggb!==S.day&&lm3Latch('egg',S.hour>=16.5&&!S.basket.length&&!kp3Share().laid,lm3Egg());
const lm3EggOn=()=>cp3Ch()===3&&!S.room&&S.hour>=6&&(lm3S().egg!==S.day||lm3EggB());
Object.assign(CP3_IS,{lamplit:()=>lm3Dusk()&&!!kp3S().lamp.lit,laid:()=>!!kp3Share().laid,haspick:()=>S.basket.length>0,kept1:()=>!!cp3F('kept1'),
  gift:()=>!!gf3S().cur||gf3Done('gift_button'),giftgot:()=>gf3Done('gift_button')||!!(gf3S().cur&&gf3S().cur.i===0&&gf3S().cur.got),gifthome:()=>gf3Done('gift_button'),
  flame:()=>!!lm3S().fl||lm3N()>0,porches:()=>lm3N()>=3,faced:()=>!!kp3S().seen.face&&!KP3.f&&S.day>kp3S().seen.face,chores:()=>lm3LampOut()||kp3Owed(),
  gate3:()=>!!cp3F('gate3'),pages:()=>gf3Has(1),pagesread:()=>!!kp3S().seen.pages,litporch:()=>lm3Lit(LM3.who),nine:()=>S.hour>=17&&lm3Burn()===9,four:()=>lm3Burn()===6,shelf:()=>S.hour>=6});
Object.assign(CP3_AT,{lamp3:()=>kp3LampAt(),stone3:()=>KP3P.share(),bed3:()=>st3Bed(),
  pick3:()=>CP3_AT.ripe()||lm3Egg(),gift3:()=>gf3Where()||gf3Spot('step1'),
  chore3:()=>lm3LampOut()?kp3LampAt():CP3_AT.stone3(),
  // the window, until the flame's been carried once; then whatever's nearest, lit, to take it from, or dark, to take it to
  porch3:()=>{if(lm3S().fl)return lm3Near(lm3All().filter(id=>!lm3Lit(id)&&lm3Ok(id)));const near=lm3S().first&&S.room!=='cabin'&&lm3Near(lm3All().filter(lm3Lit)),w=v3At('farmhouse');return near&&Math.hypot(near.x-P.x,near.z-P.z)<Math.hypot(w.x-P.x,w.z-P.z)?near:kp3LampAt();}});
for(const k of ['lamp3','bed3'])CP3_RM[k]='cabin';
Object.defineProperty(CP3_RM,'chore3',{enumerable:true,get:()=>lm3LampOut()?'cabin':undefined});
Object.defineProperty(CP3_RM,'porch3',{enumerable:true,get(){const p=CP3_AT.porch3(),w=kp3LampAt();return p&&w&&p.x===w.x&&p.z===w.z?'cabin':undefined;}});

// ================= Everett's drawing of your house, from above. You point: where it stood, and where the light stopped
function lm3Map(){const c=document.createElement('canvas');c.width=132;c.height=96;const g=c.getContext('2d');g.fillStyle='#efe9d8';g.fillRect(0,0,132,96);g.fillStyle='#cdd6dc';for(let i=6;i<132;i+=6)g.fillRect(i,0,1,96);for(let i=6;i<96;i+=6)g.fillRect(0,i,132,1);
  const K='#3a3840',R=(x,y,w,h)=>{g.fillStyle=K;g.fillRect(x,y,w,1);g.fillRect(x,y+h-1,w,1);g.fillRect(x,y,1,h);g.fillRect(x+w-1,y,1,h);};R(40,14,52,30);g.fillRect(40,29,52,1);R(60,43,12,4);g.fillStyle='#e0a040';g.fillRect(78,43,8,2);g.fillStyle=K;   // the house, its step, and the window
  for(let a=0;a<120;a++){const t=a/120*Math.PI;if(a%4<3)g.fillRect(Math.round(82+Math.cos(t)*23),Math.round(45+Math.sin(t)*23),1,1);}R(12,58,9,9);g.fillRect(14,60,5,5);g.font='8px monospace';return c.toDataURL();}
function lm3Draw3(done){let st=0,over=false;const fin=()=>{if(over)return;over=true;S.paused=false;done&&done();},img=lm3Map();
  const Q=[['He puts the pencil down next to it. “Where did it stand?”',[['By the window',82,58,1],['By the door',62,62,0],['By the well',18,76,0]]],['“And where did the light stop?”',[['One pace out',82,54,0],['Three paces out',82,72,1],['All the way to the well',22,74,0]]]];
  const show=no=>{const [q,L]=Q[st];openNote(`<p style="text-align:center;margin:0 0 8px">${no?'He waits. “Not how it felt. Where.”':q}</p><div style="position:relative;width:min(396px,78vw);margin:0 auto"><img alt="Your house, from above, drawn in pencil" src="${img}" style="display:block;width:100%;image-rendering:pixelated">${st?'<i style="position:absolute;left:60%;top:56%;width:14px;height:14px;margin:-7px;border-radius:50%;background:#a8403a"></i>':''}</div><div style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:12px">${L.map((o,i)=>`<button type="button" class="btn lm3q" data-i="${i}" style="min-height:46px;padding:6px 14px">${o[0]}</button>`).join('')}</div>`,'You’re not sure',fin);
    document.querySelectorAll('#noteText .lm3q').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();if(over)return;if(!L[+b.dataset.i][3]){show(1);return;}SFX.page&&SFX.page();if(++st<Q.length)show();else{noteCb=null;$('noteClose').click();S.paused=false;fin();}}));};
  show();}
// the three pages are yours, and they open themselves the first time
function lm3Pages(){for(const n of [1,2,3])gf3Page(n);const t=setInterval(()=>{if(S.mode!=='play'||S.paused||CP3.busy||TK3.on)return;clearInterval(t);gf3Book('pages');},250);}
Object.assign(CP3_FX,{
  lantern3(){S.fuel=100;SFX.refill&&SFX.refill();try{updateHud();}catch(e){}},
  pages3(done){lm3Draw3(()=>cp3Play('ch3_pages/2',()=>{lm3Pages();done&&done();}));},
  hat3(){lm3S().hat=S.day;}});

if(V3.on){
  // your lamp gives you its flame; a lit porch gives it back; a dark one takes it
  kp3Use({r:1.25,on:()=>S.room==='cabin'&&lm3On()&&!!kp3S().lamp.lit&&!lm3S().fl&&lm3Hour()&&!kp3LampWants(),finger:()=>kp3LampAt(),at:()=>kp3LampAt(),label:()=>'Take a flame from the lamp',act:()=>lm3Take('window',kp3Sill())});
  // (twice over for a finger: the lamp itself, up on its wall, and the spot below it where the marker is)
  for(const id in LM3_P)for(const F of [()=>lm3Stand(id),()=>{const p=lm3At(id);return p&&{x:p.x,z:p.z-(p.h||37)/PPM*.6};}]){const near=()=>!S.room&&lm3Hour()&&lm3On()&&!!lm3At(id);
    kp3Use({r:1.5,on:()=>near()&&!lm3S().fl&&lm3Lit(id)&&!!lm3S().first,finger:F,at:()=>lm3Stand(id),label:()=>`Take the flame from ${lm3Of(id)} lamp`,act:()=>lm3Take(id,lm3At(id))});
    kp3Use({r:1.5,on:()=>near()&&!!lm3S().fl&&!lm3Lit(id),finger:F,at:()=>lm3Stand(id),label:()=>`Light ${lm3Of(id)} lamp`,act:()=>{if(lm3Ok(id))lm3Light(id);else{SFX.deny&&SFX.deny();kp3Say(`Clean, and dark. Nobody comes to the door. Do ${lm3Name(id)} a good turn first.`,3.2);}}});}
  // the basket's empty, and there's still the stone
  kp3Use({r:1.4,on:()=>!S.basket.length&&!!cp3F('taught3')&&lm3EggOn(),at:lm3Egg,label:()=>'Pick up the egg',act:()=>startAnim('plant',.5,lm3Egg(),()=>{if(lm3S().egg!==S.day)lm3S().egg=S.day;else if(lm3EggB()){lm3S().eggb=S.day;LM3_ON.egg=false;}else return;S.basket.push({kind:'egg',value:8});SFX.harvest&&SFX.harvest();try{updateHud();}catch(e){}CP3.gt=0;kp3Say('An egg, in the grass. One of them isn’t particular where.',2.6);})});
  // the hat's on the hook, over the coat. You can't wear it
  kp3Use({r:1.2,on:()=>S.room==='cabin'&&!!lm3S().hat,at:()=>lm3Peg(),label:()=>'Grandpa’s hat',act:()=>kp3Say('Your hand goes up, and stops.',2.6)});
  {const _w=cp3When;cp3When=function(id){LM3.who=id;return _w.apply(this,arguments);};}
  {const _b=gf3Book;gf3Book=function(tab){if(tab==='pages'&&gf3Has(1))kp3S().seen.pages=kp3S().seen.pages||S.day;return _b.apply(this,arguments);};}
  // a full push of the thumb is a run. Not with a flame in your hand
  {const _u=update;update=function(dt){if(cp3Ch()>=3&&lm3S().fl&&!S.room&&typeof TOUCH!=='undefined'&&TOUCH&&!(keys.ShiftLeft||keys.ShiftRight)){const m=Math.hypot(joy.x,joy.y);if(m>.8){joy.x*=.8/m;joy.y*=.8/m;}}
      const r=_u.apply(this,arguments);if(S.mode==='title'||cp3Ch()<3)return r;try{lm3Tick(dt);}catch(e){if(!LM3.err){LM3.err=1;console.error('ch03',e);}}return r;};}
  let slow=0;
  function lm3Tick(dt){lm3Carry(dt);if((slow-=dt)>0)return;slow=.3;for(const id in LM3.step)if(performance.now()>LM3.step[id]&&!TK3.on){delete LM3.step[id];if(ST3.cast[id])lm3Home(id);}
    lm3Chalk();if(cp3Ch()!==3)return;const s=cp3S(),D=cp3D(),h=s.q.ch3_hat,r=s.q.ch3_relight,f=s.q.ch3_first_keeping;if(h&&h.i===0)h.n=Math.min(3,kp3S().kept||0);if(r&&r.i===2)r.n=Math.min(3,lm3N());
    if(f&&f.i===2&&!S.basket.length&&!kp3Share().laid&&!CP3.busy&&D)cp3At(D.q.find(q=>q.id==='ch3_first_keeping'),1);}   // sold what you'd picked: something else, then
  // each dawn, told before the story hears it: was it kept, and is it time for the hat
  v3On('kept',d=>{if(!cp3On()||cp3Ch()!==3||!cp3D())return;const s=cp3S(),k=kp3S(),q=id=>cp3D().q.find(q=>q.id===id);lm3S().fl=null;if(!cp3F('taught3'))return;if(d.ok)s.f.kept1=s.f.kept1||S.day;
    else if(s.q.ch3_first_keeping&&s.q.ch3_first_keeping.i>0)cp3At(q('ch3_first_keeping'),0);
    if(d.ok&&s.q.ch3_hat&&s.q.ch3_hat.i===0&&(k.kept||0)>=3&&lm3N()>=3&&k.seen.face&&k.seen.face<d.day){s.f.gate3=S.day;cp3At(q('ch3_hat'),1);}});
  // ---- the lamps on the porches, the egg, the hat on its hook
  {const _l=lifeDrawables;lifeDrawables=function(D,t){_l.apply(this,arguments);if(S.mode==='title'||cp3Ch()<3||(typeof CUT3!=='undefined'&&CUT3.cur))return;
      if(!S.room)for(const id in LM3_P){const p=lm3At(id);if(!p||lm3Pic(id)||!onScreen(p.x,p.z,60))continue;D.push({z:p.z+.02,mind:1,draw(){const X=Math.round(sx(p.x)),Y=Math.round(sz(p.z))-(p.h||37)+7;ctx2.fillStyle='#1a1210';ctx2.fillRect(X-1,Y-19,2,6);ctx2.fillRect(X-1,Y-20,7,2);ctx2.drawImage(kp3TinCv(lm3Lit(id)&&(S.hour>=16||S.hour<8)?1:0),X-5,Y-14);}});}
      if(lm3EggOn()){const p=lm3Egg();D.push({z:p.z,mind:1,draw(){const X=Math.round(sx(p.x)),Y=Math.round(sz(p.z));if(itm3Lie('egg',X,Y))return;ctx2.fillStyle='rgba(10,8,6,.3)';ctx2.fillRect(X-3,Y-1,7,2);ctx2.fillStyle='#3a2a20';ctx2.fillRect(X-3,Y-7,7,7);ctx2.fillRect(X-2,Y-8,5,9);ctx2.fillStyle='#f0e4cc';ctx2.fillRect(X-2,Y-7,5,7);ctx2.fillStyle='#fffaf0';ctx2.fillRect(X-1,Y-6,2,2);}});}};}
  // the flame is the one in the lantern you're already carrying, in your own hand: run, or walk on into a gust, and it lies flat and its light with it
  // (the lantern's in your hand for as long as the flame is, dark yet or not)
  {const _s=lanternShown;lanternShown=function(){return (S.mode==='play'&&!!S.v3&&!!S.v3.porch&&!!S.v3.porch.fl)||_s.apply(this,arguments);};}
  {const _f=lanternFlicker;lanternFlicker=function(t){const v=_f.apply(this,arguments);if(!S.v3||!S.v3.porch||!S.v3.porch.fl||S.room)return v;const G=LM3.g,b=G&&G.t>1?Math.sin(Math.min(1,(G.t-1)/2.3)*Math.PI):0,l=Math.max(b,Math.min(1,LM3.run));return v*(1-l)-l*(.85+.15*Math.sin(t*31));};}
  {const _l=lifeLight;lifeLight=function(t,L){_l.apply(this,arguments);if(S.room||S.mode==='title'||cp3Ch()<3||L<.05||(typeof CUT3!=='undefined'&&CUT3.cur))return;for(const id in LM3_P){if(!lm3Lit(id)||lm3Pic(id))continue;const p=lm3At(id);if(!p||!onScreen(p.x,p.z,200))continue;const f=.93+.04*Math.sin(t*6.7+p.x)+.03*Math.sin(t*11.9+p.x);
        glowAt(sx(p.x),sz(p.z)-(p.h||37),26,[255,214,140],.9*L*f);glowAt(sx(p.x),sz(p.z)-(p.h||37)+10,92,[255,176,92],.5*L*f);nightPool(lctx,sx(p.x),sz(p.z)+16,2.7*PPM,.5*L*f,NIGHT_ICOL,.6);}};}
  {const _w=kp3Walls;kp3Walls=function(){const L=_w.apply(this,arguments);if(cp3Ch()>=3&&!L.lm3){L.lm3=1;for(const id in LM3_P)if(lm3Lit(id)){const p=lm3At(id);if(p&&Math.abs(p.x-P.x)<22&&Math.abs(p.z-P.z)<16)L.push([p.x,p.z+.6,3.2]);}}return L;};}
  v3Part('ch03');window.__lm3={S:lm3S,L:LM3,P:LM3_P,at:lm3At,stand:lm3Stand,ok:lm3Ok,lit:lm3Light,take:lm3Take,n:lm3N};}

// ================= the corn's edge. Max goes ahead of you along it, hook by hook, and sits down where there's something to see. He never goes in
const lm3EdgeAt=()=>{const q=cp3S().q.ch3_corn_edge;return q?q.i:-1;};
const lm3Hook=k=>{const p=st3Mark('deep_corn','hook'+k);return p&&st3At('deep_corn','hook'+k);};
// the side of a post that isn't corn: the edge turns, so it's looked for (kept once found)
const lm3Free=(x,z)=>{const q={x,z};collide(q,.3);return Math.hypot(q.x-x,q.z-z)<.05;};
// the empty hook at home: a bare piece of the wall, clear of the windows, the mirror and whatever stands tall in front of it, in whichever cabin it is by now.
// Back: where you stand to reach it, and px, pz: the peg itself, up pixels over the foot of the wall
let LM3_PG=null;function lm3Peg(){const R=ROOMS.cabin,k=[houseTier(),R.ox,OBJ.length].join();if(LM3_PG&&LM3_PG.k===k)return LM3_PG;const m=nt3Mirror('cabin'),up=74,B=[];for(const w of nt3Wins('cabin'))B.push([w-.85,w+.85]);if(m)B.push([m.x-R.ox-.6,m.x-R.ox+.6]);
  for(const o of OBJ){if(o.room!=='cabin'||o.hide||o.kind==='flat')continue;const s=SPR[o.spr];if(!s)continue;const z=(o.z-R.oz)*PPM-s.ay;if(z<up*-1+34&&o.z-R.oz<2)B.push([o.x-R.ox-s.ax/PPM-.08,o.x-R.ox+(s.fw-s.ax)/PPM+.08]);}
  let b=null,bd=-1e9;for(let x=.5;x<=R.w-.5;x+=.1){let c=1;for(const [p,q] of B){if(x+.33>p&&x-.33<q)c=Math.min(c,0,-(Math.min(x+.33,q)-Math.max(x-.33,p)));}const v=c*9-Math.abs(x-R.w*.56)*.1;if(v>bd){bd=v;b=x;}}
  let z=.7;while(z<2.4){const q={x:R.ox+b,z:R.oz+z};collide(q,.28);if(Math.hypot(q.x-R.ox-b,q.z-R.oz-z)<.05)break;z+=.1;}return LM3_PG={k,x:R.ox+b,z:R.oz+z,px:R.ox+b,pz:R.oz+.03,up};}
const LM3_SD={};function lm3Side(p,n){if(!p)return p;n=n||1.1;const k=p.x+','+p.z+','+n;if(LM3_SD[k])return LM3_SD[k];let b=null,bd=1e9;for(let i=0;i<16;i++){const a=i*Math.PI/8,x=p.x+Math.cos(a)*n,z=p.z+Math.sin(a)*n;if(t3Dist(x,z)==='corn'||t3Dist(p.x+Math.cos(a)*n*.5,p.z+Math.sin(a)*n*.5)==='corn'||!lm3Free(x,z))continue;
  let c=0;for(let j=0;j<8;j++)if(t3Dist(x+Math.cos(j*Math.PI/4)*.8,z+Math.sin(j*Math.PI/4)*.8)==='corn')c++;const d=c*2+Math.hypot(x+10,z+10)*.02;if(d<bd){bd=d;b={x,z};}}return LM3_SD[k]=b||p;}
const lm3Coat=()=>st3At('deep_corn','coat');
Object.assign(CP3_AT,{leaf3:()=>st3At('farm_yard','view',2,1),bright3:()=>lm3Side(st3Mark('deep_corn','hook_bright')?st3At('deep_corn','hook_bright'):lm3Hook(19),.9),coat3:()=>lm3Side(lm3Coat(),.9),deck3:()=>st3At('deep_corn',st3Mark('deep_corn','platform_foot')?'platform_foot':'platform'),
  hook3:()=>lm3Peg()});
CP3_RM.hook3='cabin';
for(const [n,i] of [['knife',1],['whistle',2]])Object.assign(CP3_IS,{['gift_'+n]:()=>!!(gf3S().cur&&gf3S().cur.i===i)||gf3Done('gift_'+n),['got_'+n]:()=>gf3Done('gift_'+n)||!!(gf3S().cur&&gf3S().cur.i===i&&gf3S().cur.got),['home_'+n]:()=>gf3Done('gift_'+n)});
// a sprinkler that's made is in your bag; it does its work once it's standing in the field. The best square: bare, with the most growing round it
const lm3Spr=()=>(S.sprPlaced||[]).length>0;
function lm3Spot(){let b=null,bs=-1e9;for(const t of tiles){if(t.gh||t.crop||t.spr||t.debris&&!t.debris.hide)continue;let n=0;for(const q of tiles)if(q.crop&&!q.gh&&Math.abs(q.i-t.i)<2&&Math.abs(q.j-t.j)<2)n++;const v=n*3+(t.tilled?1:0)-Math.hypot(t.x-P.x,t.z-P.z)*.05;if(v>bs){bs=v;b=t;}}return b;}
// Hollis shows you how, so you can make it, whatever the old levels say
if(V3.on&&vendors.b_farm){const _r=vendors.b_farm.rows;vendors.b_farm.rows=function(){const L=_r.apply(this,arguments),s=cp3Ch()&&cp3S(),q=s&&s.q.ch3_sprinkler;if(!s||!(q&&q.i>0||s.done.ch3_sprinkler)||!Array.isArray(L))return L;
    return L.map(r=>r&&r.k==='spr'&&r.locked?Object.assign({},r,{can:sprCount()<SPR_MAX,locked:undefined,desc:`Waters the eight squares around it every morning. Set it down anywhere on the field. You have ${sprCount()}.`}):r);};}
CP3_AT.spot3=()=>{const t=lm3Spot();return t&&{x:t.x,z:t.z,t};};
Object.assign(CP3_IS,{mae2:()=>hearts('mae')>=2,sprmade3:()=>(S.sprinklers|0)>0||inv('sprinkler')>0||lm3Spr(),spr3:()=>lm3Spr()});
Object.assign(CP3_FX,{line_w3(){try{val3Stripe(1);}catch(e){}const p=st3At('farm_lane','gate',2.2,0);if(!ST3.cast.hollis&&st3Put('hollis',p.x,p.z,'S',{}))CP3.put.hollis=1;},   // (the screen's dark: he's there already, with his brush)
  // from the deck: the corn stops, all together, and one line of it goes on
  line3(){LM3.line={t:0};A.ok&&A.hiss(3.2,.05,'lowpass',500,{slide:160});}});
// where he wants you: the yard, then each find in turn
function lm3Lead(){const i=lm3EdgeAt();if(i<0||i>3||S.room||S.hour<7||S.hour>=17.6)return null;return i===0?CP3_AT.leaf3():i===1?CP3_AT.bright3():i===2?CP3_AT.deck3():CP3_AT.coat3();}
if(V3.on){const _d=cp3Dog;cp3Dog=function(dt){const T=lm3Lead(),d=CP3.dog;if(!T||!d||d.room||Math.hypot(d.x-P.x,d.z-P.z)>24)return _d.apply(this,arguments);
    d.tr.length=0;const i=lm3EdgeAt(),far=Math.hypot(d.x-P.x,d.z-P.z);let t=T;
    if(i>0){let b=0,bd=1e9;for(let k=1;k<=40;k++){const h=lm3Hook(k);if(!h)continue;const e=Math.hypot(h.x-d.x,h.z-d.z);if(e<bd){bd=e;b=k;}}let g=0,gd=1e9;for(let k=1;k<=40;k++){const h=lm3Hook(k);if(!h)continue;const e=Math.hypot(h.x-T.x,h.z-T.z);if(e<gd){gd=e;g=k;}}
      if(Math.abs(g-b)>0){const n=bd>2.4?b:b+Math.sign(g-b),h=lm3Hook(n);if(h)t=lm3Side(h,1.4);}else t=lm3Side(T,1.2);}   // post by post, on this side of them
    else t={x:T.x-.7,z:T.z};
    // the stream lies across the line of the posts: where he can't go straight, he goes the way anybody would, by the planks
    if(Math.hypot(t.x-d.x,t.z-d.z)>2&&typeof val3Path==='function'){const k=Math.round(t.x)+','+Math.round(t.z);if(d.lk!==k){d.lk=k;let clear=true;const n=Math.ceil(Math.hypot(t.x-d.x,t.z-d.z)/.5);for(let j=1;j<n&&clear;j++)clear=lm3Free(d.x+(t.x-d.x)*j/n,d.z+(t.z-d.z)*j/n);d.lr=clear?null:val3Path(d.x,d.z,t.x,t.z);}
      while(d.lr&&d.lr.length&&Math.hypot(d.lr[0][0]-d.x,d.lr[0][1]-d.z)<.4)d.lr.shift();if(d.lr&&d.lr.length)t={x:d.lr[0][0],z:d.lr[0][1]};}
    const dx=t.x-d.x,dz=t.z-d.z,D=Math.hypot(dx,dz);if(D>.25&&far<7){const st=Math.min(D,dt*(far<4?5:3.4));{const c=(x,z)=>t3Dist(x,z)==='corn',nx=d.x+dx/D*st,nz=d.z+dz/D*st;if(!c(nx,nz)){d.x=nx;d.z=nz;}else if(!c(d.x-st,d.z))d.x-=st;else if(!c(d.x,nz))d.z=nz;}if(Math.abs(dx)>.05)d.d=dx<0?-1:1;d.f=Math.abs(dx)>=Math.abs(dz)?(dx<0?'W':'E'):dz<0?'N':'S';d.fast=far<4;d.mv=1;d.s=0;d.w=(d.w||0)+st;}
    else{d.mv=0;d.s=Math.min(9,Math.max(1.5,(d.s||0)+dt));d.d=P.x<d.x?-1:1;}};}   // he sits down and looks back at you
// left a long way behind, he comes running in from the edge of the picture; he's never beside you all at once
if(V3.on){const _d=cp3Dog;cp3Dog=function(){const d=CP3.dog;if(d&&!d.room&&!S.room&&S.mode==='play'&&Math.hypot(d.x-P.x,d.z-P.z)>25&&t3Dist(P.x,P.z)!=='corn'&&typeof val3Path==='function'){
    const L=[[d.x,d.z]].concat(val3Path(d.x,d.z,P.x,P.z)||[]).concat([[P.x,P.z]]),T=[];for(let i=1;i<L.length;i++){const [a,b]=L[i-1],[e,f]=L[i],n=Math.max(1,Math.ceil(Math.hypot(e-a,f-b)/.4));for(let j=1;j<=n;j++)T.push([a+(e-a)*j/n,b+(f-b)*j/n]);}
      let k=T.length-1;while(k>0&&onScreen(T[k][0],T[k][1],40))k--;if(!onScreen(d.x,d.z,40)&&k<T.length-1){d.x=T[k][0];d.z=T[k][1];d.tr=T.slice(k+1);d.s=0;}}
    return _d.apply(this,arguments);};}
// he never sets a paw in the corn, following you or leading you: what would take him in, he goes round, or waits a moment for you
if(V3.on){const _d=cp3Dog,c=(x,z)=>t3Dist(x,z)==='corn';cp3Dog=function(){const o=CP3.dog,x=o&&o.x,z=o&&o.z,r=_d.apply(this,arguments),d=CP3.dog;if(cp3Ch()>=3&&d&&!d.room&&c(d.x,d.z)){if(d===o&&!c(x,z)){if(!c(d.x,z))d.z=z;else if(!c(x,d.z))d.x=x;else{d.x=x;d.z=z;}}else{d.x=P.x;d.z=P.z;}}return r;};}
if(V3.on){
  // the leaf lies at his feet (never in a mouth that isn't holding it), and the coat's on its post, then on you to carry, then on the hook at home
  const cx=()=>{const m=(PLACE_MARKS.deep_corn||{}).coat;return m?{x:m[0],z:m[1]}:null;};let post=null,look=null;
  const coat=()=>{const c=cx();if(!c)return;if(!post||!OBJ.includes(post))post=OBJ.find(o=>/^(v3_coat_post|g_p_coat)$/.test(o.spr)&&!o.room&&Math.hypot(o.x-c.x,o.z-c.z)<1)||null;if(post)post.hide=cp3Ch()>=3&&!!cp3F('coat3');
    if(!look){look=interact.find(i=>i.label&&!i.v3&&Math.hypot(i.x-c.x,i.z-c.z)<1&&/^Look/.test(String(typeof i.label==='function'?i.label():i.label)))||0;if(look){const on=look.on;look.on=()=>!cp3F('coat3')&&(!on||on());}}};
  const _l=lifeDrawables;lifeDrawables=function(D,t){_l.apply(this,arguments);if(S.mode==='title'||cp3Ch()<3||(typeof CUT3!=='undefined'&&CUT3.cur))return;coat();
    const pic=(k,p,dz,up)=>{if(SPR[k])D.push({z:p.z+dz,mind:1,draw(){drawSpr(k,Math.round(sx(p.x)),Math.round(sz(p.z+dz))-up);}});};
    if(lm3EdgeAt()!==0)LM3_ON.leaf=false;else if(lm3Latch('leaf',S.hour>=5.5&&S.hour<16.5,CP3_AT.leaf3())&&!S.room)pic('v3_cornleaf',CP3_AT.leaf3(),-.3,0);
    if(S.room==='cabin'&&(cp3F('coat3')||cp3S().q.ch3_coat_hook||lm3S().hat)){const p=lm3Peg(),X=()=>Math.round(sx(p.px)),Y=()=>Math.round(sz(p.pz))-p.up;D.push({z:p.pz,mind:1,draw(){const g=ctx2,x=X(),y=Y();g.fillStyle='#1a120c';g.fillRect(x-3,y-3,7,6);g.fillStyle='#6a4424';g.fillRect(x-2,y-2,5,4);g.fillStyle='#8a6038';g.fillRect(x-2,y-2,5,1);
      if(cp3F('hung3')&&SPR.v3_coat_hook)drawSpr('v3_coat_hook',x,y);if(lm3S().hat&&typeof cut3HatArt==='function'){const h=cut3HatArt();g.drawImage(h,x-Math.round(h.width/2),y-Math.round(h.height*.6));}}});}};}

// ================= the press, the mirror's cloth, Maud's rock, and what Everett writes down
const lm3Q=id=>{const q=cp3Ch()===3&&cp3S().q[id];return q?q.i:-1;};
const lm3Kn=()=>{const k=lm3S();return k.kn=k.kn||{};},lm3Kp=i=>st3Mark('quarry','knock'+i)?st3At('quarry','knock'+i):null;
// what he keeps a list of: [which of his lines, where, what you see]. The two that aren't in the valley yet come by themselves when their marks do
const LM3_ODD={fence:[1,()=>st3At('school','step',-1.6,.6),'The school fence. The paint’s wet. It comes off on your finger.'],fountain:[2,()=>st3At('square','fountain'),'The fountain’s dry, all but the middle.'],
  rounds:[3,()=>{const p=KP3P.post();return {x:p.x+1.2,z:p.z+1.2};},'Round patches in the grass. It’s dead inside them, and only inside them.'],eh:[5,()=>cp3S().done.ch3_corn_edge?CP3_AT.deck3():null,'E.H. And next to it: E.H.'],gate:[6,()=>lm3Hook(12),'You walk along the fence and look for the gate. There isn’t one.'],
  vane:[0,()=>st3Mark('square','vane')?st3At('square','vane'):null,'The weathervane points at your hill. There’s no wind.'],clock:[4,()=>st3Mark('square','clock')?st3At('square','clock'):null,'The clock says two. It’s not two.']};
const lm3Odd=()=>{const k=lm3S();return k.odd=k.odd||{};},lm3Untold=()=>Object.keys(LM3_ODD).find(k=>lm3Odd()[k]===1),lm3Told=()=>Object.values(lm3Odd()).filter(v=>v===2).length;
Object.assign(CP3_IS,{pressed3:()=>!!cp3F('press3'),mcloth3:()=>(sto3S().bag.mcloth|0)>0,mircov:()=>!!nt3S().mir.cabin,knocked:()=>[1,2,3].every(i=>lm3Kn()[i]),odd3:()=>lm3Told()>0,oddseen3:()=>lm3Told()>0||!!lm3Untold()});
Object.assign(CP3_AT,{odd3:()=>{let b=null,bd=1e9;for(const id in LM3_ODD){const p=!lm3Odd()[id]&&LM3_ODD[id][1](),d=p?Math.hypot(p.x-P.x,p.z-P.z):1e9;if(d<bd){bd=d;b=p;}}return b;},pip3:()=>{const n=npcById('pip');return n&&n.vis&&n.loc!=='in'?{x:n.x,z:n.z}:st3At('school','step');},lampbench:()=>bn3Pos('lamp'),sewbench:()=>bn3Pos('armor'),mirror3:()=>{const m=nt3Mirror('cabin');return m&&{x:m.x,z:m.z+.8};},knock3:()=>{for(const i of [1,3,2])if(!lm3Kn()[i])return lm3Kp(i);return lm3Kp(2);}});
CP3_RM.mirror3='cabin';
Object.assign(CP3_IS,{nokitchen:()=>houseTier()<3,kitchen:()=>houseTier()>=3&&!S.house.build,shut3:()=>nt3Wins('cabin').some((x,i)=>nt3W('cabin',i).s)});
Object.assign(CP3_FX,{kitchen3(){S.house.build={tier:3,done:S.day+2};},   // hers from the morning after next, as at her counter
  heaviest(){let b=-1;S.basket.forEach((q,i)=>{if(q.kind==='pumpkin'&&(b<0||(q.value||0)>(S.basket[b].value||0)))b=i;});if(b<0)return;S.basket.splice(b,1);try{syncSlots();updateHud();}catch(e){}toast('Yours goes on the bench, with the others.',2.4);},
  chalk1(){lm3S().kn={};if(!val3St().chalk)try{val3Chalk(1);}catch(e){}},chalk0(){}});
// Maud has her rings on the rock before you come for the stone, and they're washed off once you've gone: neither while you look
function lm3Chalk(){const q=lm3Q('ch3_maud'),want=q>=0;if(typeof val3Chalk!=='function'||!!val3St().chalk===want)return;for(let i=1;i<4;i++){const p=lm3Kp(i);if(!p||!S.room&&onScreen(p.x,p.z,40))return;}val3Chalk(want?1:0);}
if(V3.on){
  bn3New('b_lamp',{k:'oil_sun',name:'Lamp oil, from sunflowers',desc:'Ten seeds and a bit of patience. One jar.',icon:'oil3',item:'lamp_oil',n:{'I:sunseed':10},out:['I:lamp_oil',1],h:1,sp:true});
  // two small pictures of our own: a pinch of striped seeds, and a boy's magnifying glass
  cicoMake('sunseed3',p=>{const R=['..k..','.kwk.','.kwk.','kwdwk','kwdwk','kwdwk','kwddk','.kdk.','..k..'],C={k:'#1c1410',w:'#e0d4b4',d:'#4e443a'};for(const [x,y] of [[4,14],[11,17],[18,15],[8,5],[15,4],[22,7]])R.forEach((r,j)=>{for(let i=0;i<5;i++)if(C[r[i]])p(x+i,y+j,1,1,C[r[i]]);});});
  cicoMake('lens3',p=>{for(let y=0;y<17;y++)for(let x=0;x<17;x++){const d=Math.hypot(x-8,y-8);if(d<=8.3)p(x+4,y+3,1,1,d>7.2?'#1c1410':d>5.6?(x+y<15?'#e0b860':'#a87a34'):d>4.9?'#5a3f1c':x+y<11&&d>2.6?'#f2fbf4':'#a8ccc8');}
    for(let i=0;i<9;i++){p(17+i,17+i,4,3,'#1c1410');}for(let i=0;i<8;i++){p(18+i,17+i,2,1,'#b07844');p(18+i,18+i,2,1,'#7a4a26');}});
  v3On('craft',e=>{if(e&&e.v==='b_lamp'&&e.item==='lamp_oil'&&cp3Ch())cp3S().f.press3=S.day;});
  // three knocks: two like a door with nothing behind it, and one that rings
  for(const i of [1,2,3])kp3Use({r:1.4,on:()=>!S.room&&lm3Q('ch3_maud')===1&&!lm3Kn()[i]&&!!lm3Kp(i),at:()=>lm3Kp(i),label:()=>'Knock, and listen',act(){startAnim('grab',.5,lm3Kp(i),()=>{lm3Kn()[i]=1;if(i===2){A.ok&&A.tone&&(A.tone(988,1.5,'sine',.08),A.tone(1482,1.1,'sine',.035));}else SFX.thud&&SFX.thud(0,.4);
    const n=[1,2,3].filter(j=>lm3Kn()[j]).length,q=cp3S().q.ch3_maud;if(q)q.n=n;toast(i===2?'It rings, like a plate.':'Dull. It sounds like a door.',2);CP3.gt=0;});}});
  // the cloth for the mirror goes before the mirror itself, while that's what you've come to do
  {const u={r:1.4,on:()=>S.room==='cabin'&&lm3Q('ch3_iris')>=0&&(sto3S().bag.mcloth|0)>0&&!nt3S().mir.cabin&&!PLACE.on,finger:()=>CP3_AT.mirror3(),at:()=>CP3_AT.mirror3(),label:()=>'Hang the cloth',act(){const m=CP3_AT.mirror3();startAnim('grab',.5,m&&{x:m.x,z:m.z-.8},()=>{if(nt3S().mir.cabin||!(sto3S().bag.mcloth>0))return;
      sto3Out('N:mcloth',1);nt3S().mir.cabin={on:1};syncSlots();renderHotbar();SFX.page&&SFX.page();v3Tell('house',{k:'cover'});toast('Covered. It’s only a cloth. The room feels better with it.',2.6);CP3.gt=0;});}};kp3Use(u);
    // a finger goes to the glass itself, or to the marker below it, and there the cloth in your bag comes before a look in the mirror
    const _t=tapTarget;tapTarget=function(wx,wz){const m=S.mode==='play'&&u.on()&&nt3Mirror('cabin');return m&&Math.abs(m.x-wx)<.6&&wz>m.z-1.2&&wz<m.z+1.3?{kind:'item',it:u,x:u.x,z:u.z,r:1.1,reach:2.5}:_t.apply(this,arguments);};}
  // two people on one step (Hollis and his boy Wes): the one the goal names is the one who answers a finger too, unless it points clearly at the other
  {const who=()=>{const e=S.mode==='play'&&!CP3.busy&&CP3.cur,n=e&&e.p.do==='talk'&&typeof e.p.who==='string'&&npcById(e.p.who);return n&&n.vis&&n.loc!=='in'?n:null;},it=n=>interact.find(q=>q.npc!==undefined&&npcs[q.npc]===n&&(!q.on||q.on()));
    const _t=tapTarget;tapTarget=function(wx,wz){const T=_t.apply(this,arguments),o=T&&T.kind==='item'&&T.it.npc!==undefined&&npcs[T.it.npc],n=o&&who();if(!n||n===o)return T;const d=q=>Math.hypot(q.x-wx,Math.max(0,q.z-.3-wz)*.55+Math.max(0,wz-q.z+.3)),i=d(n)<Math.min(1.1,d(o)+.4)&&it(n);return i?{kind:'item',it:i,x:n.x,z:n.z,r:T.r,reach:T.reach}:T;};}
  // the odd things: look for a breath, then tell him
  for(const id in LM3_ODD)kp3Use({r:1.7,on:()=>!S.room&&S.hour>=6&&S.hour<19&&cp3Ch()>=3&&gf3Has(1)&&!lm3Odd()[id]&&!!LM3_ODD[id][1](),at:()=>LM3_ODD[id][1](),label:()=>'Look closely',act(){lm3Odd()[id]=1;toast(LM3_ODD[id][2]+' Everett should know.',3.6);SFX.page&&SFX.page();CP3.gt=0;}});
  kp3Use({r:1.8,on:()=>S.hour>=8&&S.hour<18.2&&!!lm3Untold()&&!!CP3.D[3]&&!CP3.busy&&!cp3S().q.ch3_notebook,at:()=>{const n=npcById('pip');return n&&n.vis?n:null;},label:()=>'Tell Everett what you saw',act(){const id=lm3Untold(),b=CP3.D[3].b.ch3_strange;if(!b)return;
    cp3Say(cp3Rows([b[2][LM3_ODD[id][0]]]),()=>{lm3Odd()[id]=2;S.coins+=5;SFX.coin&&SFX.coin();const n=lm3Told();if(n===5){addInv('lens3',1);st3Say('He gives you his second-best magnifying glass. It’s a good one.',3.4);}else st3Say('Five coins, out of his own pocket. “It’s a wage.”',3);try{updateHud();}catch(e){}CP3.gt=0;});}});}

// ================= Max knows first. On a night when something's about he won't sit or lie down: he stands on watch, turned to where it is. On a kept night he's only a dog
const lm3Watch=(x,z)=>{if(S.room||cp3Ch()<3||!(S.hour>=20.4||S.hour<5)||typeof KP3==='undefined')return '';const W=KP3.w,q=W||(kp3Level()>0?KP3.at:null);if(!q)return '';const dx=q.x-x,dz=q.z-z;return dz>0&&Math.abs(dz)>Math.abs(dx)?'S':dx<0?'W':'E';};
if(V3.on){const _dd=cp3DogDraw;cp3DogDraw=function(X,Y,o){const a=o.act&&(performance.now()-o.act[1])/1000,d=CP3.dog;if(d&&!o.mv&&!(a>=0&&a<3)&&typeof tuck3Has==='function'&&tuck3Has()){const w=lm3Watch(d.x,d.z);if(w&&tuck3Draw(X,Y,'watch',w,performance.now()/1000,{ctx:ctx2}))return;}return _dd.apply(this,arguments);};}
