/* ================= N9 night, slice 1 (n9night.js): the night run, your side. A dev entry only for now: ?n9night=1 in the address
   boards you at night (0:40 AM) in your berth in the Third-class coach, the ghoul out in the dining car; window.__n9n.board() does the
   same from a test. Optional: ?n9lvl=1|2|3 (the ghoul's level; otherwise Third class is level 1, and 3 survivals lift it to 2),
   ?n9len=seconds (the night's length to dawn, default 480), ?n9debug (the dev trap on the ghoul's fairness, and its thoughts on screen).
   - The valley clock is held while you ride; your lantern burns slower than in the valley (a fill lasts about 6 minutes) and you can
     shade it (L, or the button): shaded it burns nothing and the ghoul has to be within about 2 tiles to see you, but you see nothing.
   - Hiding: the berths behind their curtains, the luggage locker, the linen press, the cabins' berths and wardrobes. Hidden you watch
     through the gap; any move brings you out. It finds you only by checking the place you are in.
   - Things to take: lamp oil (a flask for your lantern), bandages (H: 40 health, and the bleeding stops), the guard's keys (they open
     the First-class barrier in the sleeper), the porter's whistle (G: three blasts).
   - Counters (none of them hurts it): a lamp lit in a cabin or the dining car draws it there, it snuffs it and loses your track; the
     steam cock in a vestibule scalds it back for 15 s; the whistle drives it back toward the couplings for 20 s; a bolted door holds
     it (it bangs, and forces the bolt after 9-14 s when it is sure you are behind it; otherwise it gives up on that door tonight).
   - Caught: the game's first catch (death.js, world379r.js): 58 x (1 - armour) off your health, the gash, the lens blood by the Gore
     setting; after the close-up you are seen held, its claw on your shoulder, struggling, and it lets you go: it wants you to run. If
     that would kill you, it drags you off by the collar into the dark at the end of the car (your lantern left rolling on the floor,
     a smear after you) and you die the game's death (die(): you wake on the morning of this day). Toned: no runs or drips, only the
     pool and the sound. Your held and dragged poses are your own sprite (owner: the characters are adults, small only by the game's
     style): every player layer drawn in both by the player generator (spr/lpc/n9pose/, sp/n9char/gen), composed for your look by
     wardrobe378.js's own composer.
     Adult victims only; nothing of a child anywhere; every gore call asks goreChildNear first, and the lens blood keeps bldNearKid.
   - Dawn: the ghoul goes, the No. 9 sets you down at Marrow Halt, and the next day starts (newDay). That is a survival.
   - Saved: S.n9night {nights, surv, deaths, caught, seed, hab{spot:[hid,caught]}}, made only when you first board (n9pSave(); every
     field defaults when missing), so a save that never rode at night is untouched. Nothing else of the run is saved: a save made aboard
     reloads at Marrow Halt's platform like Sleeper A's.
   - Single player only in this slice: refused in a shared world (host or farmhand); nothing here runs unless a night run is on. ====== */
const N9P={face:false,faceT:0,kit:{bandage:0,whistle:0,key:0},shade:false,left:0,hour:24.67,el:null,hideCv:null,hidAt:null,spotT:0,dimT:0,stepT:0,deathT:0,ended:null,fuelBurn:.28,darkT:0};
const N9P_Q=(()=>{try{return new URLSearchParams(location.search);}catch(e){return new URLSearchParams('');}})();
function n9pSave(){if(!S.n9night||typeof S.n9night!=='object')S.n9night={};const s=S.n9night;if(!s.hab||typeof s.hab!=='object')s.hab={};
  for(const k of ['nights','surv','deaths','caught'])if(!(s[k]>=0))s[k]=0;return s;}
const n9pFear=(n,why)=>{try{if(typeof fearAdd==='function')return fearAdd(n,why);if(typeof mindHit==='function')mindHit(n);}catch(e){}};
const n9pGore=()=>window.GORE_TONED?0:window.GORE_EXTREME?2:1;
const n9pLocal=()=>n9nL(S.room,P.x,P.z);
// ---------------------------------------------------------------- boarding
N9P.board=function(o){o=o||{};
  if(n9Shared()){toast('The night run on the No. 9 is single player for now.',3.4);return false;}
  if(N9N.on||S.mode!=='play')return false;
  n9nLoad();n9nReset();const sv=n9pSave();
  for(const k in sv.hab){const h=sv.hab[k];sv.hab[k]=[Math.floor((h[0]||0)/2),Math.floor((h[1]||0)/2)];}   // old habits fade: halved each night
  sv.nights++;if(!sv.seed)sv.seed=(Date.now()%1e9)|0;
  const q=+N9P_Q.get('n9lvl');const lvl=o.lvl||(q>=1&&q<=3?q:(sv.surv>=3?2:1));N9N.lvl=lvl;
  N9P.left=o.len||+N9P_Q.get('n9len')||480;N9P.len=N9P.left;N9P.kit={bandage:1,whistle:0,key:0};N9P.shade=false;N9P.ended=null;N9P.dimT=70;N9P.spotT=0;N9P.darkT=0;
  S.flasks=(S.flasks||0)+1;if(S.fuel<60)S.fuel=100;   /* the Third-class kit: one bandage, one flask of oil */
  S.hour=N9P.hour;N9N.on=true;N9N.t=0;N9N.gore=[];N9P.drop=null;N9P.smear=null;N9P.held=null;n9pAftermath();try{n9pPosePrep();}catch(e){}
  N9G.start(lvl,(sv.seed^(sv.nights*7919)^(S.day*131))>>>0);
  n9nGo('n9n_third',12.65,1.7,'S',()=>{toast('You wake in berth seven. The car lamps are turned low, and the No. 9 is very quiet for a train.',4.2);
    setTimeout(()=>{if(N9N.on){SFX.thud(.6,.12);toast('Two cars down, in the dining car, something knocks a tray to the floor.',3.4,true);}},6500);});
  n9pHud(true);return true;};
// the night ends: at dawn (a survival), at your death, or when the game is reloaded
N9P.end=function(why){if(!N9N.on)return;N9N.on=false;N9P.ended=why;N9G.stop();N9N.hid=null;N9P.held=null;N9P.drop=null;N9P.smear=null;n9pUncine();n9pHud(false);const sv=n9pSave();
  if(why==='dawn'){sv.surv++;S.fuel=Math.max(S.fuel,40);try{addLore&&addLore('I rode the No. 9 by night and lived to see the light come up at Marrow Halt.');}catch(e){}
    newDay('Grey light in the windows. The thing in the dining car is gone, the way the dark goes. The No. 9 sets you down at Marrow Halt, and nobody else gets off.',[14.7,8.4]);}
  if(why==='dead')sv.deaths++;};
// ---------------------------------------------------------------- the clock, the lantern's oil, your footsteps, the dawn, the lamps going out
{const _u=update;update=function(dt){const on=N9N.on,f0=S.fuel,fl0=S.flasks;_u.apply(this,arguments);if(!on||!N9N.on)return;
  S.hour=N9P.hour;   // the valley clock is held aboard
  // the oil: shaded, none burns; lit, a fill lasts about six minutes; a dry lantern takes a flask by itself, as in the valley
  if(S.flasks>=fl0){S.fuel=N9P.shade?f0:Math.max(0,f0-dt*N9P.fuelBurn);}
  if(S.fuel<=0&&!N9P.shade){N9P.darkT+=dt;if(N9P.darkT>2.4&&S.flasks>0){S.flasks--;S.fuel=100;N9P.darkT=0;SFX.refill();toast('You refill the lantern with shaking hands.',2.2);N9N.sound(S.room,n9pLocal().x,n9pLocal().z,6,'lantern');}}else N9P.darkT=0;
  if(S.mode!=='play'||!n9nIs(S.room))return;
  if(!N9N.hid&&P.spd>0){N9P.stepT-=dt;if(N9P.stepT<=0){N9P.stepT=.5;const l=n9pLocal();N9N.sound(S.room,l.x,l.z,P.spd>3.6?14:6,P.spd>3.6?'run':'walk');}}
  N9P.left-=dt;if(N9P.left<=0){N9P.end('dawn');return;}
  N9P.dimT-=dt;if(N9P.dimT<=0){N9P.dimT=70;const L=N9N.sconces.n9n_dining;const lit=L.filter(s=>s[1]);if(lit.length>1){lit[0][1]=0;if(S.room==='n9n_dining')toast('One of the dining car’s lamps goes out. Then it is darker at that end.',2.8);}}
  n9pHideTick(dt);n9pHudTick();};}
// the shade: your lantern dark while N9P.shade (a read of the light everywhere goes through liPowered)
{const _lp=liPowered;liPowered=function(){if(N9N.on&&N9P.shade)return false;return _lp.apply(this,arguments);};}
N9P.toggleShade=function(){if(!N9N.on)return;N9P.shade=!N9P.shade;SFX.click&&SFX.click();toast(N9P.shade?'You close the lantern’s shutter. The dark comes right up to you.':'You open the shutter. The light swings out across the floor.',2.4);
  if(!N9P.shade&&n9nIs(S.room)){const l=n9pLocal();N9N.sound(S.room,l.x,l.z,8,'lantern');}n9pHudTick(1);};
// ---------------------------------------------------------------- hiding
function n9pUncine(){try{if(cine&&cine.n9)cine=null;}catch(e){}}
N9P.hide=function(s){if(N9N.hid||S.mode!=='play')return;const sv=n9pSave();const h=sv.hab[s.id]||(sv.hab[s.id]=[0,0]);h[0]++;
  N9N.hid=s;N9P.hidAt={x:P.x,z:P.z};if(s.kind==='berth'){s.shut=1;s.t=N9N.t;}else s.open=0;
  if(!cine)cine={hidePlayer:true,n9:1};N9N.sound(s.room,s.x,s.z,s.kind==='berth'?5:6,'hide');SFX.thud(0,.14);
  toast(s.text+' '+(typeof w79hHow==='function'?w79hHow():'Move to come out.'),3.6);};
N9P.unhide=function(quiet){const s=N9N.hid;if(!s)return;N9N.hid=null;n9pUncine();if(!quiet){N9N.sound(s.room,s.x,s.z,5,'unhide');SFX.thud(0,.12);}
  const R=n9nR(s.room);P.x=R.ox+s.x;P.z=R.oz+Math.max(s.z,1.35)+.25;P.dir='S';P.fx=0;P.fz=1;};
function n9pHideTick(dt){const s=N9N.hid;if(!s)return;if(S.room!==s.room){N9P.unhide(true);return;}
  const a=N9P.hidAt;if(Math.hypot(P.x-a.x,P.z-a.z)>.05){P.x=a.x;P.z=a.z;N9P.unhide();}}
// what you see from inside: black, but for the gap in the curtain or the crack of the wardrobe door, through which the car shows
function n9pHideLayer(){if(N9P.hideCv)return N9P.hideCv;const v=document.getElementById('view');if(!v)return null;const c=document.createElement('canvas');c.id='n9hide';
  c.style.cssText='position:absolute;inset:0;width:100%;height:100%;pointer-events:none;image-rendering:pixelated;image-rendering:crisp-edges;display:none';v.insertAdjacentElement('afterend',c);return N9P.hideCv=c;}
function n9pHideDraw(){const c=n9pHideLayer();if(!c)return;const s=N9N.hid,on=!!(s&&N9N.on&&S.room===s.room&&S.mode!=='dead');if(on!==N9P.hideOn){N9P.hideOn=on;c.style.display=on?'block':'none';}if(!on)return;
  if(c.width!==VW||c.height!==VH){c.width=VW;c.height=VH;}const g=c.getContext('2d');g.clearRect(0,0,VW,VH);const t=N9N.t;
  if(s.kind==='berth'){const gy=Math.round(VH*.56-46),gh=Math.round(80+2*Math.sin(t*.8));   /* wide enough to watch the aisle from the berth */   // the curtain, a finger's width open at your eye
    for(let x=0;x<VW;x++){const f=Math.sin(x*.21+Math.sin(x*.05)*2)*.5+.5;g.fillStyle=f>.7?'#2e0c10':f>.35?'#220810':'#16050a';g.fillRect(x,0,1,gy);g.fillRect(x,gy+gh,1,VH-gy-gh);}
    g.clearRect(Math.round(VW*.12),gy,Math.round(VW*.76),gh);g.fillStyle='#3a1016';g.fillRect(Math.round(VW*.12),gy-1,Math.round(VW*.76),1);g.fillRect(Math.round(VW*.12),gy+gh,Math.round(VW*.76),1);
    g.fillStyle='#0a0306';g.fillRect(0,gy,Math.round(VW*.12),gh);g.fillRect(Math.round(VW*.88),gy,VW,gh);}
  else{const gw=Math.round(Math.max(30,VW*.09)+Math.sin(t*.7)),gx=Math.round(VW*.5-gw/2);   // the wardrobe door, pulled to: one bright crack
    g.fillStyle='#0b0604';g.fillRect(0,0,gx,VH);g.fillRect(gx+gw,0,VW-gx-gw,VH);g.fillStyle='#1a0f08';for(let y=0;y<VH;y+=9)g.fillRect(gx-30,y,26,1);
    g.fillStyle='#0b0604';g.fillRect(gx,0,gw,Math.round(VH*.18));g.fillRect(gx,Math.round(VH*.86),gw,VH);}
  g.fillStyle='rgba(244,230,200,.75)';g.font='8px monospace';}
{const loop=()=>{try{n9pHideDraw();}catch(e){}requestAnimationFrame(loop);};requestAnimationFrame(loop);}
// ---------------------------------------------------------------- the things you can use in the cars
const n9pOn=k=>()=>N9N.on&&S.room===k&&!N9N.hid&&S.mode==='play';
for(const id in N9N.spots){const s=N9N.spots[id];interact.push({x:n9nR(s.room).ox+s.x,z:n9nR(s.room).oz+s.z,r:.9,on:n9pOn(s.room),label:()=>s.label,ok:()=>true,act(){N9P.hide(s);}});}
for(const id in N9N.items){const it=N9N.items[id];interact.push({x:n9nR(it.room).ox+it.x,z:n9nR(it.room).oz+Math.max(it.z,1.2),r:.95,on:()=>n9pOn(it.room)()&&!it.taken,label:()=>it.label,ok:()=>true,act(){N9P.take(it);}});}
N9P.take=function(it){if(it.taken)return;it.taken=true;const l={x:it.x,z:it.z};N9N.sound(it.room,l.x,l.z,4,'take');SFX.coin&&SFX.coin();
  if(it.kind==='oil')S.flasks=(S.flasks||0)+1;else if(it.kind==='bandage')N9P.kit.bandage++;else if(it.kind==='key')N9P.kit.key=1;else if(it.kind==='whistle')N9P.kit.whistle=3;
  toast(it.text,3.6);n9pHudTick(1);};
for(const id in N9N.lamps){const l=N9N.lamps[id];interact.push({x:n9nR(l.room).ox+l.x,z:n9nR(l.room).oz+Math.max(l.z,1.0),r:.95,on:n9pOn(l.room),label:()=>l.lit>0?'Turn the lamp down':'Light the lamp',ok:()=>true,act(){N9P.lamp(l);}});}
N9P.lamp=function(l){if(l.lit>0){l.lit=0;toast('You turn the lamp down. The dark comes back in from the corners.',2.4);return;}
  if(S.fuel<25&&!(S.flasks>0)){toast('Not enough oil in your lantern to fill the lamp.',2.6);SFX.deny&&SFX.deny();return;}
  if(S.fuel>=25)S.fuel-=25;else{S.flasks--;S.fuel=75;}
  l.lit=75;l.seenBy=0;SFX.ignite&&SFX.ignite();N9N.sound(l.room,l.x,Math.max(1.2,l.z),8,'lamp');
  toast('You pour in oil from your lantern and light the lamp. It burns bright and steady. Anything awake on this car will see it.',3.6);};
for(const id in N9N.valves){const v=N9N.valves[id];interact.push({x:n9nR(v.room).ox+v.x,z:n9nR(v.room).oz+v.z-.4,r:1.0,on:n9pOn(v.room),label:()=>'Steam cock',ok:()=>true,act(){N9P.steam(v);}});}
N9P.steam=function(v){if(v.cd>0){toast('The cock hisses and spits. The pressure is still building in the pipe.',2.4);SFX.sputter&&SFX.sputter();return;}
  v.cd=35;N9N.steam.push({room:v.room,x:v.x-1.2,z:1.8,t:2.4});const w=n9nW(v.room,v.x-.6,1.8);for(let i=0;i<3;i++)setTimeout(()=>{try{burst(w.x-i*.5,w.z,22,'#dfe6ea',2.2,1.4,1.4,2);}catch(e){}},i*140);
  SFX.screech&&SFX.screech();SFX.sputter&&SFX.sputter();n9Cap('Steam roars from the pipe');N9N.sound(v.room,v.x,v.z,12,'steam');
  const hit=N9G.stagger(v.room,v.x-.4,1.9,15,3.2,'steam');
  toast(hit?'Steam roars out of the cock into its face. It reels back, scalded, and goes off down the car. It will be back.':'Steam roars out of the cock and fills the vestibule, white and scalding.',3.4,hit);if(hit)n9pFear(2,'passed');};
N9P.whistle=function(){if(!N9N.on||S.mode!=='play'||N9P.kit.whistle<=0||N9N.hid)return;N9P.kit.whistle--;SFX.horn&&SFX.horn();n9Cap('A whistle shrieks');const l=n9pLocal();N9N.sound(S.room,l.x,l.z,30,'whistle');
  const hit=N9G.stagger(S.room,l.x,l.z,20,4.5,'whistle');toast((hit?'The whistle shrieks down the car. It flinches from the sound as if it were struck, and backs away toward the couplings.':'The whistle shrieks down the car. Nothing answers it.')+(N9P.kit.whistle?'':' The pea cracks on the last blast.'),3.4,hit);n9pHudTick(1);};
N9P.bandage=function(){if(!N9N.on||S.mode!=='play'||N9P.kit.bandage<=0)return;if(S.hp>=S.hpMax-1){toast('You are not hurt enough to waste it.',2);return;}
  N9P.kit.bandage--;S.hp=Math.min(S.hpMax,S.hp+40);try{if(S.hp/S.hpMax>.55&&S.gore)S.gore.gash=0;}catch(e){}const l=n9pLocal();N9N.sound(S.room,l.x,l.z,3,'bandage');
  toast('You bind it tight. It holds. Health '+Math.round(S.hp)+'.',2.6);n9pHudTick(1);};
// the vestibule doors and the barrier: shut, bolt, draw back, unlock
for(const id in N9N.doors){const D=N9N.doors[id];if(D.kind!=='part')continue;
  interact.push({x:n9nR(D.room).ox+D.x,z:n9nR(D.room).oz+1.5,r:1.0,on:n9pOn(D.room),label:()=>D.locked?(N9P.kit.key?'Unlock the barrier':'First class'):D.open?'Shut the door':D.bolted?'Draw the bolt back':'Bolt the door',ok:()=>true,act(){N9P.door(D);}});}
N9P.door=function(D){const R=n9nR(D.room),l=n9pLocal();
  if(D.locked){if(!N9P.kit.key){toast('Locked. FIRST CLASS PASSENGERS ONLY, on a brass plate. The guard has the key.',3);SFX.deny&&SFX.deny();return;}
    D.locked=false;D.open=true;n9nDoorRect(D);N9N.sound(D.room,D.x,1.5,7,'unlock');SFX.click&&SFX.click();toast('The guard’s key turns stiffly. The First-class barrier swings open.',3);return;}
  if(D.open){const g=N9G.g;if(g&&g.room===D.room&&Math.abs(g.x-(R.ox+D.x))<.7){toast('Something is standing in the doorway.',2,true);return;}
    if(Math.abs(l.x-D.x)<.3){P.x=R.ox+D.x+(l.x<D.x?-.45:.45);}
    D.open=false;n9nDoorRect(D);const slam=P.spd>3.6;N9N.sound(D.room,D.x,1.5,slam?12:9,'door');SFX.thud(0,slam?.4:.25);return;}
  if(D.bolted){D.bolted=false;N9N.sound(D.room,D.x,1.5,6,'bolt');SFX.click&&SFX.click();toast('You draw the bolt back.',1.6);return;}
  if(D.broken){toast('The bolt is torn half out of the frame. It will not hold again.',2.6);return;}
  D.bolted=true;N9N.sound(D.room,D.x,1.5,10,'bolt');SFX.thud(0,.3);toast('You shoot the bolt. It is a good bolt, brass, as thick as your thumb.',2.6);};
// the cabin doors from the corridor, and the bolt inside each cabin
for(const id in N9N_CAB){const D=N9N.doors[id],k=N9N_CAB[id][0];
  interact.push({x:n9nR('n9n_sleeper').ox+D.x,z:n9nR('n9n_sleeper').oz+.75,r:.95,on:n9pOn('n9n_sleeper'),label:()=>'Cabin '+k.slice(5),ok:()=>true,act(){
    D.open=true;D.ajar=0;D.t=2.2;N9N.sound('n9n_sleeper',D.x,1.0,8,'door');n9nGo(k,2.0,1.45,'N');}});
  interact.push({x:n9nR(k).ox+2.0,z:n9nR(k).oz+1.55,r:.7,on:n9pOn(k),label:()=>D.bolted?'Draw the bolt back':'Bolt the cabin door',ok:()=>true,act(){
    if(D.bolted){D.bolted=false;N9N.sound(k,2.0,1.7,6,'bolt');toast('You draw the bolt back.',1.6);return;}
    if(D.broken){toast('The bolt hangs off the frame by one screw.',2.4);return;}
    D.bolted=true;D.open=false;D.ajar=0;N9N.sound(k,2.0,1.7,10,'bolt');SFX.thud(0,.3);toast('You bolt the cabin door. On the other side, the corridor is quiet.',2.6);}});}
interact.push({x:n9nR('n9n_dining').ox+13.7,z:n9nR('n9n_dining').oz+1.15,r:1.0,on:n9pOn('n9n_dining'),label:()=>'Look',ok:()=>true,act(){
  toast('The kitchen hatch. Behind it the galley is black. Something has been dragged across the hatch’s sill, and the sill is wet.',3.6);}});
// ---------------------------------------------------------------- what is left of the guard (the aftermath beat of no9_gore_design_v4): an adult,
// gone, never shown. By the Gore setting: Toned the pool only, Full the pool, the smear toward the kitchen and the handprint on the hatch,
// Extreme a bigger pool and runs down the hatch. Every piece asks goreChildNear first (nothing in the train is tied to a child).
function n9pAftermath(){N9N.gore=[];const lv=n9pGore();const R=n9nR('n9n_dining');try{if(typeof goreChildNear==='function'&&goreChildNear(R.ox+8.6,R.oz+2.3,12))return;}catch(e){return;}
  if(typeof bldPool!=='function')return;const pool=bldPool(11,lv===2?20:14,lv===2?8:6,1);
  N9N.gore.push({room:'n9n_dining',z:2.0,draw(R){ctx2.drawImage(pool.cv,Math.round(sx(R.ox+8.75))-pool.ax,Math.round(sz(R.oz+2.25))-pool.ay);}});
  if(lv>=1){N9N.gore.push({room:'n9n_dining',z:2.0,draw(R){const g=ctx2;const x0=Math.round(sx(R.ox+9.3)),y0=Math.round(sz(R.oz+2.2));   // the smear: heavy, then thinning, toward the kitchen end
      for(let i=0;i<120;i++){const k=i/120,w=Math.max(1,Math.round(4*(1-k)+(i%7===0?1:0))),y=y0+Math.round(Math.sin(i*.07)*3-k*14);g.fillStyle=k<.6?'rgba(96,10,14,.85)':'rgba(70,10,12,'+(.85-(k-.6)*1.5).toFixed(2)+')';g.fillRect(x0+i,y,1,w);}}});
    N9N.gore.push({room:'n9n_dining',z:.05,draw(R){const g=ctx2,X=Math.round(sx(R.ox+13.75)),Y=Math.round(sz(R.oz))-38;g.fillStyle='rgba(110,12,14,.9)';   // a hand, pressed flat to the hatch, and dragged down
      g.fillRect(X,Y,5,5);for(let f=0;f<4;f++)g.fillRect(X+f,Y-3-(f===1||f===2?1:0),1,3);g.fillRect(X+5,Y+1,2,1);g.fillStyle='rgba(90,10,12,.8)';g.fillRect(X+1,Y+5,3,lv===2?16:9);}});}}
// ---------------------------------------------------------------- caught
// its face in yours: the catch close-up (hand-drawn, sp/n9char/px/closeup_r2t.py; passed blind round 2 at 6/10 and preferred to
// the stand-in). Shown the way the Hollow's scare is (scare2.js): a 192x256 canvas under object-fit cover, a white frame on impact,
// then frames by k: A (the lunge) .07-.3, B (full) .3-.55, then B and D (the claws curl, a drop falls) alternating. The sheet holds
// A B D, then the Toned A B D (no runs, drips or pool; the claws dark-stained). The game's scare pass goes over it as over the Hollow's.
SPR.n9n_closeup={src:'spr/lpc/n9c/ghoul_closeup.png',fw:192,fh:256,ax:0,ay:0,foot:[0,0,0,0],lazy:1};
function n9pFace(k){const c=$('scare'),im=IMG[SPR.n9n_closeup.src];if(!c)return;const W=192,H=256;if(c.width!==W||c.height!==H){c.width=W;c.height=H;}
  const g=c.getContext('2d');g.imageSmoothingEnabled=false;k=k==null?1:k;
  if(k<.07){g.fillStyle='#fff8f0';g.fillRect(0,0,W,H);return;}   /* the white frame on impact */
  g.fillStyle='#050203';g.fillRect(0,0,W,H);if(!im)return;
  const fr=k<.3?0:k<.55?1:(Math.floor(performance.now()/125)%2?2:1),col=fr+(window.GORE_TONED?3:0);
  g.drawImage(im,col*W,0,W,H,0,0,W,H);
  // the scare pass, as scare2.js lays it over the Hollow: torn rows, static (strong in the lunge), the edges dark, every third row darker
  const id=g.getImageData(0,0,W,H),D=id.data;SC.seed=(SC.seed+1)%9973;
  for(let y=0;y<H;y++){const tear=(hash(y>>2,SC.seed)>.94)?Math.round((hash(y,SC.seed+3)-.5)*14):0;
    if(tear){const row=D.slice(y*W*4,(y+1)*W*4);for(let x=0;x<W;x++){const sx_=Math.min(W-1,Math.max(0,x-tear));D[(y*W+x)*4]=row[sx_*4];D[(y*W+x)*4+1]=row[sx_*4+1];D[(y*W+x)*4+2]=row[sx_*4+2];}}
    for(let x=0;x<W;x++){const i=(y*W+x)*4;const n=hash(x+SC.seed*13,y)*(k<.35?.5:.18);if(n>.12){const v=n*255;D[i]=D[i]*.6+v*.4;D[i+1]=D[i+1]*.6+v*.35;D[i+2]=D[i+2]*.6+v*.35;}
      const vg=Math.hypot((x-96)/110,(y-128)/150);if(vg>.75){const m=Math.max(.2,1-(vg-.75)*2.2);D[i]*=m;D[i+1]*=m;D[i+2]*=m;}
      if(y%3===0){D[i]*=.86;D[i+1]*=.86;D[i+2]*=.86;}}}
  g.putImageData(id,0,0);c.style.imageRendering='pixelated';}
{const _ds=drawScare;drawScare=function(k){if(N9P.face){try{n9pFace(k);}catch(e){}return;}return _ds.apply(this,arguments);};}
function n9pSlam(dur){N9P.face=true;clearTimeout(N9P.faceT);N9P.faceT=setTimeout(()=>{N9P.face=false;},(dur||1.1)*1000+2600);try{faceSlam(dur||1.1,true);}catch(e){}}   // the game's slam (scream, sting, flash, shake), with its face
function n9pWound(dies){const lv=n9pGore();let kid=false;try{kid=typeof goreChildNear==='function'&&goreChildNear(P.x,P.z,12);}catch(e){kid=true;}
  try{if(typeof goreS==='function')goreS().gash=S.day;}catch(e){}
  if(kid)return;
  try{if(typeof GORE!=='undefined')GORE.slash=0;if(typeof bldSlash==='function')bldSlash();}catch(e){}   // the claws on the lens (dark scratches at Toned)
  if(lv>=1){try{bldSplash(lv===2?9:7,true);}catch(e){}if(!dies)try{burst(P.x,P.z,22,'#7a0a08',2.6,1.2,2.6);}catch(e){}try{goreDecal(P.x,P.z,.22,lv===2?14:9);}catch(e){}}
  else{try{goreDecal(P.x,P.z,.2,1);}catch(e){}}}   // Toned: the pool only
N9G.onSpot=function(g){if(N9N.t-N9P.spotT<20)return;N9P.spotT=N9N.t;try{SFX.shriek(clamp((g.x-P.x)/8,-1,1));}catch(e){}n9pFear(8,'seen');toast('It has seen you.',1.8,true);};
N9G.onReach=function(g){if(S.mode!=='play'||N9N.hid||g.room!==S.room)return;if(Math.hypot(P.x-g.x,P.z-g.z)<1.25)N9P.caught(g,null);};
N9G.onFound=function(g,s){N9P.caught(g,s);};
N9P.caught=function(g,spot){if(S.mode!=='play'||!N9N.on)return;const sv=n9pSave();sv.caught++;if(spot){const h=sv.hab[spot.id]||(sv.hab[spot.id]=[0,0]);h[1]++;}
  if(N9N.hid){N9P.unhide(true);P.x=g.x+(P.x<g.x?-.6:.6);}
  S.caught=(S.caught||0)+1;try{fish.state='off';}catch(e){}const dmg=Math.round(58*(1-(typeof armorCut==='function'?armorCut():0)));
  const dx=g.x-P.x,dz=g.z-P.z,d=Math.hypot(dx,dz)||1;P.fx=dx/d;P.fz=dz/d;P.dir=dirOf(dx,dz);n9gFace(g,-dx,-dz);
  g.sub='hold';g.clip='hold';g.ft=0;g.path=[];S.mode='scare';n9pSlam();n9pFear(12,'caught');n9pWound(S.hp-dmg<=0);try{n9pPosePrep();}catch(e){}   // (dying: no spray from you, it would hang frozen while particles stop)
  if(S.hp-dmg>0){S.hp-=dmg;N9P.lastCatch={hp:S.hp,death:false,spot:spot?spot.id:null};n9pHeldOn();
    setTimeout(()=>{try{$('scare').hidden=true;$('scare').classList.remove('on');}catch(e){}},1100);   // the close-up gives way to the two of you: held
    setTimeout(()=>{n9pHeldOff();try{$('scare').hidden=true;$('scare').classList.remove('on');}catch(e){}if(!N9N.on)return;S.mode='play';flashT=Math.max(flashT,.4);
      P.x-=P.fx*1.1;P.z=clamp(P.z-P.fz*.4,n9nR(S.room).oz+1.0,n9nR(S.room).oz+n9nR(S.room).d-.4);try{collide(P,.3);}catch(e){}
      if(!(N9G.letGo&&N9G.letGo(6))){g.sub='wait';g.subT=2.4;g.grace=6;g.act='HUNT';g.need=true;g.clip='idle';}   // it lets you go: it backs off into the dark, then searches
      toast(`Its hand closes on your shoulder and opens you down to the hip. Then it lets go. It wants you to run. Health ${Math.round(S.hp)}. If it catches you again, you die.`,4.8,true);},1800);return;}
  N9P.lastCatch={hp:0,death:true,spot:spot?spot.id:null};n9pDeath(g);};
// the second catch: it drags you off to the dark end of the car; the door swings shut; what follows you only hear; then the game's death.
// Your lantern is knocked from your hand where it took you: it falls, rolls a little the other way and lies guttering on the floor,
// its light left behind you; a smear is painted along the floor after you as you go.
function n9pDeath(g){const R=n9nR(S.room),lx=n9nL(S.room,g.x,g.z).x;const toX=R.ox+(S.room==='n9n_sleeper'?(lx<9?.6:17.4):lx<9?.4:17.6);
  const side=g.dir==='W'?-1:g.dir==='E'?1:(P.x>=g.x?1:-1),hx=g.x+side*.5,away=Math.sign(toX-g.x)||1,lz=clamp(P.z-R.oz+.1,.85,R.d-.35);
  let kid=false;try{kid=typeof goreChildNear==='function'&&goreChildNear(P.x,P.z,12);}catch(e){kid=true;}
  const roll=Math.min(.6,Math.max(0,away>0?hx-R.ox-.5:R.ox+R.w-.5-hx));
  N9P.drop={room:S.room,x0:hx,x1:hx-away*roll,z1:R.oz+lz,dir:-away,t0:null,kind:typeof liCur==='function'?liCur():'tin',seed:(Math.random()*997)|0};
  setTimeout(()=>{try{$('scare').hidden=true;$('scare').classList.remove('on');}catch(e){}const d=N9P.drop;if(d){d.t0=performance.now()/1000;try{SFX.thud(-away*.3,.16);setTimeout(()=>{try{SFX.sputter();}catch(e){}},260);}catch(e){}}},1100);
  cine={n9:1,hidePlayer:true,drawables(D){const q=N9G.g;if(q&&q.room===S.room)n9pPoseDraw(D,q);const d=N9P.drop;if(d&&d.room===S.room&&d.t0!=null)D.push({z:d.z1,mind:1,draw(){n9pDropDraw(d);}});}};
  setTimeout(()=>{if(!N9G.g)return;g.sub='drag';g.clip='drag';g.ft=0;
    if(n9pGore()>=1&&!kid){const sm={room:S.room,lv:n9pGore(),p:[[hx,g.z],n9pHips(g)]};N9P.smear=sm;N9N.gore.push({room:S.room,z:.06,draw(){n9pSmearDraw(sm);}});}
    const step=()=>{if(!N9G.g||g.sub!=='drag')return;const dx=toX-g.x;if(Math.abs(dx)<.1){n9pDeathEnd();return;}
    g.x+=Math.sign(dx)*Math.min(Math.abs(dx),N9G_SPD.drag/30);g.fx=-Math.sign(dx);g.fz=0;g.dir=g.fx>0?'E':'W';
    const sm=N9P.smear;if(sm){const h=n9pHips(g),q=sm.p[sm.p.length-1];if(Math.abs(h[0]-q[0])>.06)sm.p.push(h);}
    setTimeout(step,33);};step();SFX.scrape&&SFX.scrape();},1300);
  setTimeout(()=>{if(N9G.g&&g.sub==='drag')n9pDeathEnd();},6500);}
const n9pHips=g=>[g.x+(g.fx||(g.dir==='W'?-1:1))*.82,g.z];   // where your hips are on the floor (the smear is laid from there)
// ---------------------------------------------------------------- your held and dragged poses
// The pose sheets (432x384 per layer: rows 0-3 held N W S E in 48x64 cells; row 4 dragged laid head-left, row 5 head-right, 64x48
// cells in 64-px slots) composed once for your look by wdComposeRows with its source override and no portrait face.
const N9P_POSE={key:null,cv:null,lifted:null,pfeet:null,ring:{}};
// the laid body's lift per column (head-left; r4): the crown 4 px, the chin and collar 6 (the head tipped back, chin up), down to the hips 0
const N9P_LIFT=col=>col<=22?8:col<=38?8+Math.round(2*(col-22)/16):col<=42?10:col>=54?0:Math.round(10*(54-col)/12);   /* r5: hauled up by the collar, the collar 10 px off the floor, the crown 8 */
// the new grip (sp/n9char/px/grip.py, drawn for these poses only; the locked sheet is untouched): 54x64 cells, rows 0-1 held E W
// grip, 2-3 dragged E W grip (8), 4-5 held E W bases (its frame without its hand), 6-7 dragged E W bases (without its arm), 8-11 the
// shadows under its feet for those, 12-13 its head over your crown (held E W). W is E mirrored about the anchor (x' = 54 - x)
SPR.n9n_grip={src:'spr/lpc/n9pose/n9g_grip.png',fw:54,fh:64,ax:27,ay:61,foot:[0,0,0,0],lazy:1};   // the laid body's lift per column (head-left): head and collar 4 px, to the hips 0
function n9pPosePrep(){let w;try{w=S.look&&(S.look.w||wdFromLook(S.look));}catch(e){return;}if(!w)return;const key=JSON.stringify(w);if(N9P_POSE.key===key)return;
  N9P_POSE.key=key;N9P_POSE.cv=null;let names;try{names=wdLayers(w,'').map(L=>L.name);}catch(e){return;}
  const ov={},Wd=432,Hd=384;let left=names.length;
  const done=()=>{if(--left>0||N9P_POSE.key!==key)return;try{const d=new Uint8ClampedArray(Wd*Hd*4);
    for(const n of names)if(!ov[n]){const c=document.createElement('canvas');c.width=Wd;c.height=Hd;ov[n]={im:c,sx:0,sy:0};}   // a piece with no pose sheet: left out
    wdComposeRows(w,'',25,31,d,null,{src:ov,noFace:true});const c=document.createElement('canvas');c.width=Wd;c.height=Hd;c.getContext('2d').putImageData(new ImageData(d,Wd,Hd),0,0);
    // dragged: each laid frame lifted into the grip (head and collar up, slanting to the hips; only the hips and heels on the floor),
    // with each column's lowest row and lift (for the shadow) and the collar's own colour (for its point pulled up into the fist)
    const lifted={};for(const [row,y0] of [[4,272],[5,336]]){lifted[row]=[];for(let f=0;f<4;f++){const o=document.createElement('canvas');o.width=64;o.height=58;const og=o.getContext('2d'),cols=[];
      for(let x=0;x<64;x++){const lf=N9P_LIFT(row===4?x:63-x);og.drawImage(c,f*64+x,y0,1,48,x,10-lf,1,48);let yb=-1,yt=-1;for(let y=47;y>=0;y--)if(d[((y0+y)*Wd+f*64+x)*4+3]){if(yb<0)yb=y+10-lf;yt=y+10-lf;}cols.push([yb,lf,yt]);}
      lifted[row].push({cv:o,cols,id:og.getImageData(0,0,64,58).data});}}
    // held, side on: the lowest row under each of your feet (for its contact shadow)
    const pfeet={};for(const row of [1,3]){pfeet[row]=[];for(let f=0;f<4;f++){const L=[];for(let x=0;x<48;x++){for(let y=63;y>=52;y--)if(d[((row*64+y)*Wd+f*48+x)*4+3]){L.push([x,y]);break;}}pfeet[row].push(L);}}
    N9P_POSE.pfeet=pfeet;N9P_POSE.ring={};
    N9P_POSE.cv=c;N9P_POSE.lifted=lifted;}catch(e){N9P_POSE.cv=null;}};
  if(!names.length){left=1;done();return;}
  // (B6) the pieces that exist only with ?hd=1 have no pose sheets: each takes its stand-in's (clothes2.js STAND), so a crop top and a mini skirt
  // are held and dragged as a tank top and a skirt, not in underwear. Real v2 held and dragged poses come later, with the train
  const N9P_STAND={pl_top_crop:'pl_top_tank',pl_top_lowcut:'pl_top_tank',pl_top_lowcut_cl:'pl_top_tank',pl_bottom_miniskirt:'pl_bottom_skirt',pl_bottom_shortshorts:'pl_bottom_shorts'};
  for(const n of names){const im=new Image();im.onload=()=>{ov[n]={im,sx:0,sy:0};done();};im.onerror=()=>done();im.src='spr/lpc/n9pose/n9pose_'+(N9P_STAND[n]||n)+'.png';}}
// the ghoul's own pixels drawn again over you (its locked frames are not changed; these are cut from them): holding, its head over
// your crown and its claw on your shoulder, so its forearm passes behind your head; dragging, its hand over your collar (the pixels
// beyond its front leg's trouser)
const N9P_OV={done:false,hold:{},drag:{}};
function n9pOvPrep(){if(N9P_OV.done)return true;const im=IMG[SPR.n9n_ghoul.src];if(!im||!im.width)return false;
  const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const g=c.getContext('2d');g.drawImage(im,0,0);const A=g.getImageData(0,0,im.width,im.height).data,W=im.width;
  const TR=[[0x3b,0x32,0x30],[0x25,0x1f,0x1c],[0x1a,0x14,0x16]],isTr=i=>TR.some(t=>A[i]===t[0]&&A[i+1]===t[1]&&A[i+2]===t[2]);
  const cut=(row,f,keep)=>{const o=document.createElement('canvas');o.width=54;o.height=64;const og=o.getContext('2d'),D=og.createImageData(54,64);
    for(let y=0;y<64;y++)for(let x=0;x<54;x++){const i=((row*64+y)*W+f*54+x)*4;if(A[i+3]&&keep(x,y,i)){const j=(y*54+x)*4;D.data[j]=A[i];D.data[j+1]=A[i+1];D.data[j+2]=A[i+2];D.data[j+3]=A[i+3];}}
    og.putImageData(D,0,0);return o;};
  const rows=SPR.n9n_ghoul.clips;
  const inHand=(h,x,y)=>Math.abs(x-h[0])<=4&&y>=h[1]-2&&y<=h[1]+6;N9P_OV.base={};N9P_OV.claw={};
  N9P_OV.hold.S=[];for(let f=0;f<4;f++){const h=N9P_HANDS.hold.S[f];N9P_OV.hold.S.push(cut(rows.hold.S[0],f,(x,y)=>inHand(h,x,y)));}
  for(const dir of ['E','W']){N9P_OV.hold[dir]=[];N9P_OV.base[dir]=[];N9P_OV.claw[dir]=[];for(let f=0;f<4;f++){const h=N9P_HANDS.hold[dir][f],r=rows.hold[dir][0];
    N9P_OV.base[dir].push(cut(r,f,(x,y)=>!inHand(h,x,y)));   // its frame without its hand (the hand is set down on your shoulder instead)
    N9P_OV.hold[dir].push(cut(r,f,(x,y)=>y<=h[1]-9&&(dir==='E'?x>=h[0]-6:x<=h[0]+6)));   // its head, over your crown
    let y1=-1,x0=99,x1=-1;for(let y=0;y<64;y++)for(let x=0;x<54;x++){const i=((r*64+y)*W+f*54+x)*4;if(A[i+3]&&inHand(h,x,y)){y1=Math.max(y1,y);}}
    const cl=cut(r,f,(x,y)=>inHand(h,x,y)&&y>y1-7);for(let y=0;y<64;y++)for(let x=0;x<54;x++){const i=((r*64+y)*W+f*54+x)*4;if(A[i+3]&&inHand(h,x,y)&&y>y1-7){x0=Math.min(x0,x);x1=Math.max(x1,x);}}
    N9P_OV.claw[dir].push({cv:cl,bx:(x0+x1)>>1,by:y1});}}   // its claws alone, and their bottom-centre
  for(const dir of ['E','W']){N9P_OV.drag[dir]=[];for(let f=0;f<8;f++){const h=N9P_HANDS.drag[dir][f],lim={};
    for(let y=h[1]-7;y<h[1]+6;y++){let e=null;for(let k=-10;k<3;k++){const x=dir==='E'?h[0]+k:h[0]-k,i=((rows.drag[dir][0]*64+y)*W+f*54+x)*4;if(A[i+3]&&isTr(i))e=e==null?x:(dir==='E'?Math.max(e,x):Math.min(e,x));}lim[y]=e;}
    N9P_OV.drag[dir].push(cut(rows.drag[dir][0],f,(x,y)=>{if(!(y in lim))return false;const e=lim[y];return dir==='E'?(x>=(e==null?h[0]-6:e+2)&&x<h[0]+7):(x<=(e==null?h[0]+6:e-2)&&x>h[0]-7);}));}}
  N9P_OV.done=true;return true;}
// where you stand while held (your anchor from its anchor, px) and the row of your held pose: turned away from it, its claw on the
// shoulder nearest it, on its ground line; facing us you are in front of it, facing away behind it
const N9P_HELD={E:[19,0,3],W:[-17,0,1],S:[-2,2,2],N:[6,-2,0]};   // (r5: 3 px further from it, so its head does not stack on yours; W: E mirrored a pixel over)
function n9pShadow(X,Y,w,a){ctx2.fillStyle=`rgba(16,10,9,${a||.75})`;ctx2.fillRect(X-(w>>1),Y,w,1);ctx2.fillRect(X-(w>>1)+2,Y+1,w-4,1);}
function n9pPoseDraw(D,g){const cv=N9P_POSE.cv;if(!cv||!n9pOvPrep()){if(g.sub==='drag'||g.sub==='hold')D.push({z:g.z-.01,mind:1,draw(){n9pVictim(g);}});return;}
  const f=n9gFrame(g),dir=g.dir||'S';
  const GI=IMG[SPR.n9n_grip.src],side=dir==='E'||dir==='W',gr=(r,ff)=>[ff*54,r*64],W_=dir==='W'?1:0;
  if(g.sub==='hold'&&side&&GI){const H=N9P_HELD[dir],ff=f%4;g.n9own=1;   // side on, it is drawn here: without its hand, its new grip on your shoulder
    D.push({z:g.z-.02,mind:1,draw(){const X=Math.round(sx(g.x)),Y=Math.round(sz(g.z)),[sx0,sy0]=gr(8+W_,ff);ctx2.drawImage(GI,sx0,sy0,54,64,X-27,Y-61,54,64);
      ctx2.fillStyle='rgba(16,10,9,.8)';const px=X+H[0]-24,py=Y+H[1]-60;for(const [x,y] of N9P_POSE.pfeet[H[2]][ff])ctx2.fillRect(px+x,py+y+1,1,1);
      ctx2.fillStyle='rgba(16,10,9,.37)';for(const [x,y] of N9P_POSE.pfeet[H[2]][ff])ctx2.fillRect(px+x,py+y+2,1,1);}});
    D.push({z:g.z,mind:1,draw(){const [sx0,sy0]=gr(4+W_,ff);ctx2.drawImage(GI,sx0,sy0,54,64,Math.round(sx(g.x))-27,Math.round(sz(g.z))-61,54,64);}});
    D.push({z:g.z+.01,mind:1,draw(){const X=Math.round(sx(g.x)),Y=Math.round(sz(g.z));const rg=n9pRing(dir,ff,H);if(rg)ctx2.drawImage(rg,X-27,Y-61);
      ctx2.drawImage(cv,ff*48,H[2]*64,48,64,X+H[0]-24,Y+H[1]-60,48,64);let [a0,b0]=gr(12+W_,ff);ctx2.drawImage(GI,a0,b0,54,64,X-27,Y-61,54,64);[a0,b0]=gr(W_,ff);ctx2.drawImage(GI,a0,b0,54,64,X-27,Y-61,54,64);}});return;}
  if(g.sub==='hold'){const H=N9P_HELD[dir]||N9P_HELD.S,ff=f%4;g.n9own=0;   // facing us or away: its own frame, your pose, its hand on your shoulder
    D.push({z:g.z-.02,mind:1,draw(){const X=Math.round(sx(g.x)),Y=Math.round(sz(g.z));n9pShadow(X-1,Y+1,22);n9pShadow(X+H[0],Y+H[1]+1,12);}});
    D.push({z:dir==='N'?g.z-.01:g.z+.01,mind:1,draw(){const X=Math.round(sx(g.x)),Y=Math.round(sz(g.z));ctx2.drawImage(cv,ff*48,H[2]*64,48,64,X+H[0]-24,Y+H[1]-60,48,64);
      const o=N9P_OV.hold[dir];if(o&&o[ff])ctx2.drawImage(o[ff],X-27,Y-61);}});return;}
  if(g.sub==='drag'&&GI){const L=dir!=='W',row=L?4:5,ff=f%4,f8=f%8,h0=N9P_HANDS.drag.E[f8][0],B=N9P_POSE.lifted[row][ff];g.n9own=1;
    const geo=()=>{const X=Math.round(sx(g.x)),Y=Math.round(sz(g.z));return {X,Y,bx:L?X-27+h0-33:X-3-h0,by:Y-43};};   /* r5: 3 px further from it */
    D.push({z:g.z-.02,mind:1,draw(){const {X,Y,bx,by}=geo(),[a0,b0]=gr(10+(L?0:1),f8);ctx2.drawImage(GI,a0,b0,54,64,X-27,Y-61,54,64);
      if(n9pGore()>=1&&N9P.smear)n9pPool(L?bx+40:bx+10,Y+1);   // the heavy lobed pool under your lifted shoulders
      // the contact shadow under your hips and heels only (bare floor under the lifted shoulders)
      ctx2.fillStyle='rgba(50,33,37,.6)';for(let x=0;x<64;x++){const [yb,lf]=B.cols[x];if(yb>=0&&lf===0)ctx2.fillRect(bx+x,by+yb+1,1,1);}
      ctx2.fillStyle='rgba(50,33,37,.28)';for(let x=0;x<64;x++){const [yb,lf]=B.cols[x];if(yb>=0&&lf===0)ctx2.fillRect(bx+x,by+yb+2,1,1);}}});
    D.push({z:g.z,mind:1,draw(){const [a0,b0]=gr(6+(L?0:1),f8);ctx2.drawImage(GI,a0,b0,54,64,Math.round(sx(g.x))-27,Math.round(sz(g.z))-61,54,64);}});
    D.push({z:g.z+.01,mind:1,draw(){const {X,Y,bx,by}=geo();ctx2.drawImage(B.cv,bx,by);
      // the collar pulled up in a 3 px peak into the fist (its own colour, outlined)
      const fxs=L?X-27+h0+8:X+19-h0,cx_=fxs-bx,m=L?1:-1;if(cx_>=0&&cx_<64){const yt=B.cols[cx_][2];if(yt>=0){const i=((Math.min(57,yt+1))*64+cx_)*4,id=B.id;
        ctx2.fillStyle=`rgb(${id[i]},${id[i+1]},${id[i+2]})`;ctx2.fillRect(fxs-m,by+yt-3,1,3);ctx2.fillRect(fxs-2*m,by+yt-1,1,1);ctx2.fillRect(fxs,by+yt-1,1,1);
        for(const k of [-5,3]){const X_=fxs+k*m;ctx2.fillRect(X_,by+yt-2,1,2);}   /* the collar bunched up on both sides of the fist */
        ctx2.fillStyle='#0d0b10';ctx2.fillRect(fxs-2*m,by+yt-2,1,1);ctx2.fillRect(fxs,by+yt-2,1,1);for(const k of [-5,3])ctx2.fillRect(fxs+k*m,by+yt-3,1,1);}}
      const [a0,b0]=gr(2+(L?0:1),f8);ctx2.drawImage(GI,a0,b0,54,64,X-27,Y-61,54,64);}});return;}
  g.n9own=0;
  if(g.sub==='drag'){const L=dir!=='W',row=L?4:5,ff=f%4,h=N9P_HANDS.drag[L?'E':'W'][f%8],B=N9P_POSE.lifted[row][ff];   // (only while the grip sheet loads)
    D.push({z:g.z+.01,mind:1,draw(){const X=Math.round(sx(g.x)),Y=Math.round(sz(g.z));ctx2.drawImage(B.cv,L?X-27+h[0]-36:X-27+h[0]-27,Y-39);const o=N9P_OV.drag[L?'E':'W'];if(o&&o[f%8])ctx2.drawImage(o[f%8],X-27,Y-61);}});}}
// a 1 px dark ring round you where you lie over it (a value gap between your hair and its coat), made once per frame of your look
function n9pRing(dir,ff,H){const key=dir+ff,R=N9P_POSE.ring;if(key in R)return R[key];R[key]=null;const GI=IMG[SPR.n9n_grip.src],cv=N9P_POSE.cv;if(!GI||!cv)return null;
  try{const W_=dir==='W'?1:0,t=document.createElement('canvas');t.width=54;t.height=64;const tg=t.getContext('2d');tg.drawImage(GI,ff*54,(4+W_)*64,54,64,0,0,54,64);const ga=tg.getImageData(0,0,54,64).data;
    const u=document.createElement('canvas');u.width=54;u.height=64;const ug=u.getContext('2d');ug.drawImage(cv,ff*48,H[2]*64,48,64,27+H[0]-24,61+H[1]-60,48,64);const pa=ug.getImageData(0,0,54,64).data;
    const o=document.createElement('canvas');o.width=54;o.height=64;const og=o.getContext('2d'),od=og.createImageData(54,64),A=(x,y)=>x>=0&&y>=0&&x<54&&y<64&&pa[(y*54+x)*4+3]>0;
    for(let y=0;y<64;y++)for(let x=0;x<54;x++){if(A(x,y)||!ga[(y*54+x)*4+3])continue;if(A(x+1,y)||A(x-1,y)||A(x,y+1)||A(x,y-1)){const i=(y*54+x)*4;od.data[i]=13;od.data[i+1]=11;od.data[i+2]=16;od.data[i+3]=255;}}
    og.putImageData(od,0,0);R[key]=o;}catch(e){}return R[key];}
// the heavy lobed pool under your lifted shoulders (moves with you; the smear behind is laid along your track)
const N9P_POOL=['..aabba.abba..','.abbccbbccbba.','abccccccccccba','.abbcbbbcbbba.','..aa.aa..aa...'];
function n9pPool(X0,yf){const C={a:N9P_SPAT[0],b:N9P_SPAT[1],c:N9P_SPAT[2]};N9P_POOL.forEach((r,j)=>{for(let i=0;i<r.length;i++){const ch=r[i];if(C[ch]){ctx2.fillStyle=C[ch];ctx2.fillRect(X0+i,yf-2+j,1,1);}}});}
// held for a moment after the first catch's close-up: you are drawn in its grip in place of your sprite (your sprite stays until
// your pose sheet has loaded)
function n9pHeldOn(){N9P.held=1;if(cine&&!cine.n9)return;cine={n9:1,get hidePlayer(){return !!N9P_POSE.cv;},drawables(D){const q=N9G.g;if(N9P.held&&q&&q.room===S.room&&q.sub==='hold'&&N9P_POSE.cv)n9pPoseDraw(D,q);}};}
function n9pHeldOff(){N9P.held=null;if(N9G.g)N9G.g.n9own=0;n9pUncine();}
// your lantern, knocked from your hand: it falls from your hip and tips onto its side, bounces, rolls on a little and rocks still,
// guttering (its light is drawn in place of the light you carry)
function n9pDropAt(d){const a=Math.max(0,performance.now()/1000-d.t0),ease=v=>1-(1-v)*(1-v),rl=Math.abs(d.x1-d.x0);let x=d.x1,y=0,rot=1;
  if(a<.12){x=d.x0;y=Math.round(-10+(a/.12)*7);rot=0;}
  else if(a<.24){x=d.x0;y=-3+Math.round(((a-.12)/.12)*3);}
  else if(a<1.05){const u=ease((a-.24)/.81);x=d.x0+(d.x1-d.x0)*u;y=a<.36?-2:0;rot=1+Math.floor(u*rl*5)%4;}
  else y=(a<1.5&&Math.floor(a*10)%3===0)?-1:0;
  return {x,y,rot,a};}
const N9P_ROT={};
function n9pRotCv(cv,r){r=((r%4)+4)%4;if(!r)return cv;const key=(cv.__k||(cv.__k=Math.random().toString(36).slice(2)))+r;if(N9P_ROT[key])return N9P_ROT[key];
  const c=document.createElement('canvas');c.width=r%2?cv.height:cv.width;c.height=r%2?cv.width:cv.height;const g=c.getContext('2d');g.imageSmoothingEnabled=false;
  g.translate(c.width/2,c.height/2);g.rotate(r*Math.PI/2);g.drawImage(cv,-cv.width/2,-cv.height/2);return N9P_ROT[key]=c;}
function n9pDropLit(d,t){let k=.82+.18*lanternFlicker(t);if(hash(Math.floor(t*8),d.seed)>.84)k*=.4;if(d.t0!=null&&performance.now()/1000-d.t0<.5)k*=.45+.55*Math.random();return Math.max(0,k);}
function n9pDropDraw(d){const p=n9pDropAt(d),t=performance.now()/1000,lit=d.kind==='flash'||S.fuel>0,fk=lanternFlicker(t),X=Math.round(sx(p.x)),Y=Math.round(sz(d.z1));
  let cv;try{if(d.kind==='flash')LI_OWNFIST=true;   /* on the ground: nobody's fist is round it */
    cv=d.kind==='flash'?liFlashCanvas('E',lit).c:liLanternCanvas(d.kind,'S',false,lit,lit?fk:0);}catch(e){cv=lanternCanvas(lit,lit?fk:0);}finally{LI_OWNFIST=false;}
  const c=n9pRotCv(cv,d.kind==='flash'?0:p.rot*(d.dir>0?1:-1));ctx2.fillStyle='rgba(0,0,0,.35)';ctx2.fillRect(X-(c.width>>1),Y,c.width,1);ctx2.drawImage(c,X-(c.width>>1),Y-c.height+p.y);}
{const _pl=liPlayerLight;liPlayerLight=function(t,L,DK){const d=N9P.drop;if(!d||!N9N.on||d.t0==null)return _pl.apply(this,arguments);if(d.room!==S.room)return;
  const p=n9pDropAt(d),k=n9pDropLit(d,t)*L*(S.fuel>0||d.kind==='flash'?1:.12);const fk=lanternFlicker(t),X=sx(p.x),Y=sz(d.z1),Rp=6.5*PPM*(.94+.06*fk);
  if(d.kind==='flash'){if(DK<1)liBeamDraw(lctx,X,Y-2,d.dir,0,.8*k*(1-DK));if(DK>0)nightPool(lctx,X+d.dir*.6*PPM,Y,Rp*.6,1.0*k*DK,LI_FCOL);glowAt(X,Y-2,7,[236,242,255],.9*k);return;}
  if(DK>0)nightPool(lctx,X,Y,Rp,1.2*k*DK,NIGHT_LCOL);if(DK<1)lanternPool(X,Y,Rp,[255,186,104],.95*k*(1-DK));
  glowAt(X,Y-3+p.y,14+2*fk,[255,232,170],.9*k);glowAt(X,Y-3+p.y,34,[255,170,80],.5*k*(.85+.15*fk));};}
// the smear where you were pulled (r4, the critics: heavy and lobed under the shoulders, then streaked into 2-3 lanes that thin out
// with distance): from your hips back along your track, three lanes (the middle one 2 px near you, then 1), the outer two ending one
// after the other, the middle one breaking up far back; the pool under your shoulders is drawn with you (n9pPool)
const N9P_SPAT=['#2c0306','#5e070a','#8a0e12','#b8323a'];
function n9pSmearDraw(f){const g=ctx2,C=N9P_SPAT,p=f.p;if(p.length<2)return;const seg=[];let tot=0;
  for(let j=1;j<p.length;j++){const X0=sx(p[j-1][0]),Y0=sz(p[j-1][1]),X1=sx(p[j][0]),Y1=sz(p[j][1]),n=Math.max(1,Math.round(Math.abs(X1-X0)));seg.push([X0,Y0,X1,Y1,n]);tot+=n;}
  const lanes=[[-2,34+(f.lv===2?16:0)],[0,1e9],[2,52+(f.lv===2?20:0)]];let run=0;
  for(const [X0,Y0,X1,Y1,n] of seg){for(let i=0;i<n;i++){const u=i/n,X=Math.round(X0+(X1-X0)*u),Y=Math.round(Y0+(Y1-Y0)*u)+1,r=run+i,d=tot-r;
      for(const [off,ln] of lanes){if(d>ln)continue;if(off===0&&d>70&&((r/3|0)%3===0))continue;
        g.fillStyle=d<25?C[1]:C[0];g.fillRect(X,Y+off,1,1);if(off===0&&d<40){g.fillStyle=C[0];g.fillRect(X,Y+off+1,1,1);}
        if(off===0&&d<30&&(r*7)%5===0){g.fillStyle=C[2];g.fillRect(X,Y+off,1,1);}}}
    run+=n;}}
// the stand-in (the flinch frame laid flat), only while your pose sheet is still loading
function n9pVictim(q){const fr=SPR.n9n_ghoul,hd=N9P_HANDS[q.clip];if(!hd||!SPR.farmer)return;const f=n9gFrame(q),h=(hd[q.dir]||hd.S)[f%hd.S.length]||[27,40];
  const X=Math.round(sx(q.x))-fr.ax+h[0],Y=Math.round(sz(q.z))-fr.ay+h[1];const side=q.dir==='W'?-1:1;   // you, limp, your head in its hand, your feet trailing (the flinch frame laid flat: placeholder for a dragged pose)
  ctx2.save();ctx2.translate(X+side*44,Y+14);ctx2.rotate(side>0?-Math.PI/2:Math.PI/2);drawSpr('farmer',0,0,'hurt','S',3);ctx2.restore();}
const N9P_HANDS={drag:{N:[[47,32],[47,32],[47,32],[47,36],[47,32],[47,32],[47,32],[47,36]],W:[[17,45],[21,46],[19,45],[18,45],[17,45],[21,46],[19,45],[18,45]],S:[[21,44],[21,44],[21,44],[21,42],[21,44],[21,44],[21,44],[21,42]],E:[[36,44],[32,45],[34,44],[35,44],[36,44],[32,45],[34,44],[35,44]]},
  hold:{N:[[41,40],[41,39],[45,35],[43,37]],W:[[17,34],[15,34],[15,37],[11,36]],S:[[17,31],[17,32],[19,40],[17,35]],E:[[38,34],[40,34],[40,37],[44,36]]}};   // the grip points from the locked sheet's json
function n9pDeathEnd(){if(N9P.deathT)return;N9P.deathT=1;fade(.92);SFX.thud(0,.5);
  setTimeout(()=>{SFX.scrape&&SFX.scrape();},700);setTimeout(()=>SFX.thud(0,.6),1500);setTimeout(()=>{SFX.scream();},2000);setTimeout(()=>{SFX.tinnitus&&SFX.tinnitus();},2700);
  setTimeout(()=>{N9P.end('dead');N9P.deathT=0;try{sessionStorage.setItem('n9nDied','1');}catch(e){}S.mode='play';fade(0);N9P.face=true;clearTimeout(N9P.faceT);N9P.faceT=setTimeout(()=>{N9P.face=false;},6000);die();
    setTimeout(()=>{try{const el=$('death');const t=el&&el.querySelector('.t');if(t)t.textContent='It takes you down the car by the collar, into the dark at the end, and the door swings shut on its spring. In the morning there is a handprint on the outside of it, dragged down the panel, and the bolt is on your side.'+(typeof HOST!=='undefined'&&HOST.role==='guest'?' You will wake at the farm.':' You will wake on the morning of this day. Everything since then is gone.');}catch(e){}},2450);},3300);}
// ---------------------------------------------------------------- the HUD: what is left of the night, what you carry, three buttons
function n9pHud(on){let el=N9P.el;if(!el&&on){el=N9P.el=document.createElement('div');el.id='n9hud';
    el.style.cssText="position:fixed;left:50%;transform:translateX(-50%);top:calc(env(safe-area-inset-top,0px) + 6px);z-index:28;background:rgba(30,16,10,.88);border:2px solid #8a5a2a;color:#f0e2c0;font-family:'Hollow Pixel',ui-monospace,monospace;font-size:12px;line-height:1.35;padding:4px 8px;text-align:center;pointer-events:none;max-width:94vw;width:max-content";   // J1 hook: as narrow as its text
    el.innerHTML='<div id="n9hTop"></div><div id="n9hDbg" style="color:#8ab;font-size:10px;display:none;text-align:left"></div>';   // J1 hook: no button row (shade, bandage, whistle: the toolbar, and L H G)
    document.body.appendChild(el);}
  if(el)el.style.display=on?'block':'none';try{$('objective').style.visibility=on?'hidden':'';}catch(e){}if(on)n9pHudTick(1);}   /* the valley's objective bar steps aside while you ride */
// the kit line's icons, in the game's current 32 px icon style (sp/n9char/px/icons32.py: the bandage, the guard's keys, the
// First-class key, the porter's whistle); lamp oil is the valley's own flask (icon32_it_flask). Drawn at their own pixel size
// (32 px, as the hotbar draws them); the alt text says what each is
const N9P_ICO={oil:'obj/icon32_it_flask',bandage:'n9icons/icon32_n9bandage',keys:'n9icons/icon32_n9keys',first:'n9icons/icon32_n9firstkey',whistle:'n9icons/icon32_n9whistle'};
const n9pIco=(k,t)=>`<img src="spr/lpc/${N9P_ICO[k]}.png" alt="${t}" title="${t}" style="width:32px;height:32px;image-rendering:pixelated;vertical-align:middle;margin:0 1px 0 0">`;
function n9pHudTick(force){const el=N9P.el;if(!el||!N9N.on)return;N9P.hudT=(N9P.hudT||0)+1;if(!force&&N9P.hudT%10)return;
  try{if(force||N9P.hudT%60===0){let top=0;if(innerWidth<700)for(const id of ['clock','inv']){const e=$(id);if(!e||e.hidden)continue;const q=e.getBoundingClientRect();if(q.width&&q.bottom>0)top=Math.max(top,q.bottom);}
    el.style.top=top?(Math.round(top)+4)+'px':'calc(env(safe-area-inset-top,0px) + 6px)';}}catch(e){}   /* on a narrow screen it sits under the clock and the bars, not over them */
  const s=Math.max(0,Math.ceil(N9P.left)),m=Math.floor(s/60),ss=String(s%60).padStart(2,'0');
  el.querySelector('#n9hTop').textContent='Dawn in '+m+':'+ss;   // J1 hook: only the countdown (a trip night adds its name, n9trip.js)
  // J1 hook: no kit line here; what you carry (oil, bandages, the keys, the whistle) is in the inventory and on the toolbar (n9trip.js)
  const dbg=el.querySelector('#n9hDbg');if(/[?&]n9debug/.test(location.search)&&N9G.g){dbg.style.display='block';const g=N9G.g;
    dbg.textContent=`ghoul ${g.room.slice(4)} ${g.act}/${g.sub} node ${g.node} seen ${g.mem.seen?Math.round(N9N.t-g.mem.seen.t)+'s':'-'} heard ${g.mem.heard?Math.round(N9N.t-g.mem.heard.t)+'s '+g.mem.heard.kind:'-'} lvl ${N9N.lvl} tick ${N9G.stat.maxMs.toFixed(2)}ms`;}}
addEventListener('keydown',e=>{if(!N9N.on)return;const t=e.target;if(t&&(t.tagName==='INPUT'||t.tagName==='TEXTAREA'))return;
  if(e.code==='KeyL'){N9P.toggleShade();e.preventDefault();}else if(e.code==='KeyH'){N9P.bandage();e.preventDefault();}else if(e.code==='KeyG'){N9P.whistle();e.preventDefault();}});
// a load in the middle of a run ends the run (the save holds no run: you are at the platform)
{const _lg=loadGame;loadGame=function(){if(N9N.on){N9N.on=false;N9G.stop();N9N.hid=null;n9pUncine();n9pHud(false);}return _lg.apply(this,arguments);};}
// ---------------------------------------------------------------- the dev entry: ?n9night=1 boards once the game is in play
if(N9P_Q.get('n9night')==='1'){n9nLoad();let died=false;try{died=sessionStorage.getItem('n9nDied')==='1';sessionStorage.removeItem('n9nDied');}catch(e){}
  if(!died){const go=()=>{try{if(S.mode==='play'&&!$('loadScr')&&$('title').hidden&&!N9N.on&&($('note')||{}).hidden!==false){setTimeout(()=>{if(S.mode==='play'&&!N9N.on)N9P.board();},800);return;}}catch(e){}setTimeout(go,500);};setTimeout(go,1500);}}
window.__n9n={board:o=>N9P.board(o),end:w=>N9P.end(w),P:N9P,N:N9N,G:N9G,save:n9pSave};
