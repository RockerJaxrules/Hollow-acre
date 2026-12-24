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
    const D=cp3D(),R=D&&D.b.ch3_lit&&D.b.ch3_lit[2].filter(r=>r[0]===id),n=npcById(id);if(n&&!ST3.cast[id]){st3Put(id,p.x-1.3,p.z-.15,'E',{});LM3.step[id]=performance.now()+14000;}if(R&&R.length)setTimeout(()=>{if(S.mode==='play'&&!TK3.on)cp3Say(cp3Rows(R.slice(0,1)));},650);});}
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
const lm3EggOn=()=>cp3Ch()===3&&!!cp3F('taught3')&&!S.room&&!S.basket.length&&!kp3Share().laid&&lm3S().egg!==S.day&&S.hour>=6;
Object.assign(CP3_IS,{lamplit:()=>lm3Dusk()&&!!kp3S().lamp.lit,laid:()=>!!kp3Share().laid,haspick:()=>S.basket.length>0,kept1:()=>!!cp3F('kept1'),
  gift:()=>!!gf3S().cur||gf3Done('gift_button'),giftgot:()=>gf3Done('gift_button')||!!(gf3S().cur&&gf3S().cur.i===0&&gf3S().cur.got),gifthome:()=>gf3Done('gift_button'),
  flame:()=>!!lm3S().fl||lm3N()>0,porches:()=>lm3N()>=3,faced:()=>!!kp3S().seen.face&&!KP3.f&&S.day>kp3S().seen.face,chores:()=>lm3LampOut()||kp3Owed(),
  gate3:()=>!!cp3F('gate3'),pages:()=>gf3Has(1),pagesread:()=>!!kp3S().seen.pages,litporch:()=>lm3Lit(LM3.who),shelf:()=>S.hour>=6});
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
  kp3Use({r:1.4,on:lm3EggOn,at:lm3Egg,label:()=>'Pick up the egg',act:()=>startAnim('plant',.5,lm3Egg(),()=>{if(lm3S().egg===S.day)return;lm3S().egg=S.day;S.basket.push({kind:'egg',value:8});SFX.harvest&&SFX.harvest();try{updateHud();}catch(e){}CP3.gt=0;kp3Say('An egg, in the grass. One of them isn’t particular where.',2.6);})});
  // the hat's on the hook, over the coat. You can't wear it
  const hook=()=>{const o=st3Obj('cabin','in_coatpegs');return o?{x:o.x,z:o.z}:st3Rm('cabin',2.3,.5);};
  kp3Use({r:1.2,on:()=>S.room==='cabin'&&!!lm3S().hat,at:()=>{const p=hook();return {x:p.x,z:p.z+.9};},label:()=>'Grandpa’s hat',act:()=>kp3Say('Your hand goes up, and stops.',2.6)});
  {const _w=cp3When;cp3When=function(id){LM3.who=id;return _w.apply(this,arguments);};}
  {const _b=gf3Book;gf3Book=function(tab){if(tab==='pages'&&gf3Has(1))kp3S().seen.pages=kp3S().seen.pages||S.day;return _b.apply(this,arguments);};}
  // a full push of the thumb is a run. Not with a flame in your hand
  {const _u=update;update=function(dt){if(cp3Ch()>=3&&lm3S().fl&&!S.room&&typeof TOUCH!=='undefined'&&TOUCH&&!(keys.ShiftLeft||keys.ShiftRight)){const m=Math.hypot(joy.x,joy.y);if(m>.8){joy.x*=.8/m;joy.y*=.8/m;}}
      const r=_u.apply(this,arguments);if(S.mode==='title'||cp3Ch()<3)return r;try{lm3Tick(dt);}catch(e){if(!LM3.err){LM3.err=1;console.error('ch03',e);}}return r;};}
  let slow=0;
  function lm3Tick(dt){lm3Carry(dt);if((slow-=dt)>0)return;slow=.3;for(const id in LM3.step)if(performance.now()>LM3.step[id]&&!TK3.on){delete LM3.step[id];if(ST3.cast[id])st3Off(id);}
    if(cp3Ch()!==3)return;const s=cp3S(),D=cp3D(),h=s.q.ch3_hat,r=s.q.ch3_relight,f=s.q.ch3_first_keeping;if(h&&h.i===0)h.n=Math.min(3,kp3S().kept||0);if(r&&r.i===2)r.n=Math.min(3,lm3N());
    if(f&&f.i===2&&!S.basket.length&&!kp3Share().laid&&!CP3.busy&&D)cp3At(D.q.find(q=>q.id==='ch3_first_keeping'),1);}   // sold what you'd picked: something else, then
  // each dawn, told before the story hears it: was it kept, and is it time for the hat
  v3On('kept',d=>{if(!cp3On()||cp3Ch()!==3||!cp3D())return;const s=cp3S(),k=kp3S(),q=id=>cp3D().q.find(q=>q.id===id);lm3S().fl=null;if(!cp3F('taught3'))return;if(d.ok)s.f.kept1=s.f.kept1||S.day;
    else if(s.q.ch3_first_keeping&&s.q.ch3_first_keeping.i>0)cp3At(q('ch3_first_keeping'),0);
    if(d.ok&&s.q.ch3_hat&&s.q.ch3_hat.i===0&&(k.kept||0)>=3&&lm3N()>=3&&k.seen.face&&k.seen.face<d.day){s.f.gate3=S.day;cp3At(q('ch3_hat'),1);}});
  // ---- the lamps on the porches, the egg, the hat on its hook
  {const _l=lifeDrawables;lifeDrawables=function(D,t){_l.apply(this,arguments);if(S.mode==='title'||cp3Ch()<3||(typeof CUT3!=='undefined'&&CUT3.cur))return;
      if(!S.room)for(const id in LM3_P){const p=lm3At(id);if(!p||lm3Pic(id)||!onScreen(p.x,p.z,60))continue;D.push({z:p.z+.02,mind:1,draw(){const X=Math.round(sx(p.x)),Y=Math.round(sz(p.z))-(p.h||37)+7;ctx2.fillStyle='#1a1210';ctx2.fillRect(X-1,Y-19,2,6);ctx2.fillRect(X-1,Y-20,7,2);ctx2.drawImage(kp3TinCv(lm3Lit(id)&&(S.hour>=16||S.hour<8)?1:0),X-5,Y-14);}});}
      if(lm3EggOn()){const p=lm3Egg();D.push({z:p.z,mind:1,draw(){const X=Math.round(sx(p.x)),Y=Math.round(sz(p.z));ctx2.fillStyle='rgba(10,8,6,.3)';ctx2.fillRect(X-3,Y-1,7,2);ctx2.fillStyle='#3a2a20';ctx2.fillRect(X-3,Y-7,7,7);ctx2.fillRect(X-2,Y-8,5,9);ctx2.fillStyle='#f0e4cc';ctx2.fillRect(X-2,Y-7,5,7);ctx2.fillStyle='#fffaf0';ctx2.fillRect(X-1,Y-6,2,2);}});}
      if(S.room==='cabin'&&lm3S().hat){const p=hook();D.push({z:p.z+.05,mind:1,draw(){const X=Math.round(sx(p.x)),Y=Math.round(sz(p.z))-40;for(const [x,y,w,h,c] of [[-9,0,18,4,'#3a2414'],[-8,0,16,3,'#d8b060'],[-5,-6,10,7,'#3a2414'],[-4,-5,8,5,'#e4c070'],[-4,-1,8,2,'#a85a50']]){ctx2.fillStyle=c;ctx2.fillRect(X+x,Y+y,w,h);}}});}};}
  // the flame is the one in the lantern you're already carrying, in your own hand: run, or walk on into a gust, and it lies flat and its light with it
  // (the lantern's in your hand for as long as the flame is, dark yet or not)
  {const _s=lanternShown;lanternShown=function(){return (S.mode==='play'&&!!S.v3&&!!S.v3.porch&&!!S.v3.porch.fl)||_s.apply(this,arguments);};}
  {const _f=lanternFlicker;lanternFlicker=function(t){const v=_f.apply(this,arguments);if(!S.v3||!S.v3.porch||!S.v3.porch.fl||S.room)return v;const G=LM3.g,b=G&&G.t>1?Math.sin(Math.min(1,(G.t-1)/2.3)*Math.PI):0,l=Math.max(b,Math.min(1,LM3.run));return v*(1-l)-l*(.85+.15*Math.sin(t*31));};}
  {const _l=lifeLight;lifeLight=function(t,L){_l.apply(this,arguments);if(S.room||S.mode==='title'||cp3Ch()<3||L<.05||(typeof CUT3!=='undefined'&&CUT3.cur))return;for(const id in LM3_P){if(!lm3Lit(id)||lm3Pic(id))continue;const p=lm3At(id);if(!p||!onScreen(p.x,p.z,200))continue;const f=.93+.04*Math.sin(t*6.7+p.x)+.03*Math.sin(t*11.9+p.x);
        glowAt(sx(p.x),sz(p.z)-(p.h||37),26,[255,214,140],.9*L*f);glowAt(sx(p.x),sz(p.z)-(p.h||37)+10,92,[255,176,92],.5*L*f);nightPool(lctx,sx(p.x),sz(p.z)+16,2.7*PPM,.5*L*f,NIGHT_ICOL,.6);}};}
  {const _w=kp3Walls;kp3Walls=function(){const L=_w.apply(this,arguments);if(cp3Ch()>=3&&!L.lm3){L.lm3=1;for(const id in LM3_P)if(lm3Lit(id)){const p=lm3At(id);if(p&&Math.abs(p.x-P.x)<22&&Math.abs(p.z-P.z)<16)L.push([p.x,p.z+.6,3.2]);}}return L;};}
  v3Part('ch03');window.__lm3={S:lm3S,L:LM3,P:LM3_P,at:lm3At,stand:lm3Stand,ok:lm3Ok,lit:lm3Light,take:lm3Take,n:lm3N};}
