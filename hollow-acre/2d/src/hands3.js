/* ================= the player's hands and small movements (decisions 180, 186), with the redrawn figure (?v3=1&sh=1) only.
   The drawings: tools/art2x/reset/idle.py and hands.py, written as sheets by hands_sheets.py: spr/sh/hands/<layer>_<f|m>.png, the things in the hands on
   things_<f|m>.png, and hands.json, which says for each movement, facing and picture [frame, thing or -1, the lantern's glow].
   - A look has the movements when every layer it wears has such a sheet; else nothing is played and every page, door and flask is as it always was. The
     colours, the brows and the face paint are the look's own: the same composer lays the frames (wdComposeRows), one row of nine at a time while you stand about.
   - Standing about for six to twelve seconds he rubs his chin or she strokes her hair, or takes the journal out and reads in it: never the same twice running,
     and over at once at any key, touch or step. Not while something hunts you, not in a scene, sitting, riding, fishing, placing.
   - A paper or a book you take up is seen taken up and opened, then its page comes up (HN.hold: the page is there at once, as before, only not yet seen; any
     press shows it). Closed, it goes to the pocket or back to its shelf, unless you walk off.
   - At a door you knock: three raps, the hand down, a look up, and then the door answers. A press cuts it short.
   - A lantern that fills itself is seen filled; walking off breaks it off, the oil is in.
   - The menu opens at once; on its Items page your figure takes the journal out and reads, and when it closes you put the journal away.
   ================= */
const HN={on:false,T:null,sig:'',job:null,ok:null,cur:null,still:0,want:9,last:'',t:0,hold:0,at:null,open:0,oil:null,rest:0,test:0,eat:0,pad:0,pd:0};
const HN_IM='hn:farmer';
// ---- the sheets
function hnLoad(){if(!SH.on||HN.T)return;fetch('spr/sh/hands/hands.json?b='+BUILD_ID).then(r=>r.ok?r.json():null).catch(()=>null).then(T=>{if(!T||T.v!==1)return;HN.T=T;HN.on=true;});}
// what a look's frames are laid from: {bd, srcs, T: the body's table}, or null when a layer has none
function hnPlan(w){const P=shPlan(w),T=P&&HN.T[P.bd];if(!T)return null;const has=new Set(T.layers),srcs=[];
  for(const l of shBald(SH.base.wdLayers(w,''),w,P.bd)){const b=l.e&&l.e.layer,n=b+'_hands_'+P.bd,own=SH.spr[b+'_'+P.bd];if(l.kind==='toolf')continue;if(!b||!own||!has.has(b.replace(/^pl_/,'')))return null;
    if(!SH.spr[n])SH.spr[n]=Object.assign({},own,{src:'spr/sh/hands/'+b.replace(/^pl_/,'')+'_'+P.bd+'.png',rows:[0,T.rows.length],frames:{}});srcs.push(SH.spr[n].src);}
  return {bd:P.bd,srcs,T};}
// the places of the face on a frame: where they are standing, moved with the head
{const _a=wdAnchor;wdAnchor=function(tool,row,col){if(!HN.at||tool!=='_hands')return _a.apply(this,arguments);
  const h=HN.at.T.head[HN.at.r*9+col],B=SH.body[HN.at.bd],A=h&&B&&B.anc&&B.anc[row]&&B.anc[row][0];return A?[A[0]+h[0],A[1]+h[1],A[2],A[3]]:null;};}
function hnRow(J){const r=J.r,R=SPR.farmer.clips.idle[J.T.rows[r]][0],d=new ImageData(432,64),src={};SH.cur={bd:J.bd,per:{}};HN.at=J;
  try{for(const l of wdLayers(J.w,'_hands'))src[l.name]={im:HD.img[l.m.src],sx:0,sy:r*64};SH.base.wdComposeRows(J.w,'_hands',R,R+1,d.data,null,{x0:0,w:432,src});}finally{SH.cur=null;HN.at=null;}
  J.c.getContext('2d').putImageData(d,0,r*64);J.r++;}
// your look changed: its frames are laid anew, a row at a time. The layers' sheets are held (hdHold) while that lasts and let go after it
const hnThing=bd=>'spr/sh/hands/things_'+bd+'.png';
function hnDone(){const J=HN.job;HN.job=null;if(J)J.held.then(()=>{if(HN.job&&HN.job.srcs.some(s=>J.srcs.includes(s)));else for(const s of J.srcs)if(IMG[s]===HD.img[s])delete IMG[s];hdDrop(J.srcs);});}
function hnBuild(){if(!HN.on||!S.look||!S.look.w||!SPR.farmer.clips.idle)return;const w=S.look.w,sig=SH.ver+wdSig(w);if(sig!==HN.sig)HN.ok=null;if(SH.pend||!SH.pl)return;let J=HN.job;
  if(sig!==HN.sig){HN.sig=sig;hnDone();const Q=hnPlan(w);if(!Q)return;J=HN.job=Object.assign(Q,{w,r:0,c:wdCanvas(432,64*Q.T.rows.length),go:0});
    J.held=hdHold(J.srcs);const th=hnThing(J.bd);Promise.all([J.held,IMG[th]?0:hdHold([th])]).then(()=>{for(const s of [th,...J.srcs])if(HD.img[s])IMG[s]=HD.img[s];J.go=1;});return;}
  if(!J||!J.go)return;if(!IMG[hnThing(J.bd)]||!J.srcs.every(s=>HD.img[s]&&HD.img[s].width))return hnDone();   // (a sheet didn't come: no movements in this look)
  hnRow(J);if(J.r<J.T.rows.length)return;hnDone();
  const clips={};for(let r=0;r<J.T.rows.length;r++)clips['h'+r]={S:[r,9]};IMG[HN_IM]=J.c;SPR.farmer_hands={src:HN_IM,fw:48,fh:64,ax:24,ay:60,clips};
  if(typeof SILF!=='undefined')for(const k in SILF)if(k.startsWith('farmer_hands'))delete SILF[k];HN.ok={bd:J.bd,T:J.T,C:J.T.clips};}

// ---- when
const hnBusy=()=>S.mode!=='play'||!!P.sit||!!(typeof TR!=='undefined'&&TR.ride)||fish.state!=='off'||!!(typeof cine!=='undefined'&&cine)||!!(typeof STG!=='undefined'&&STG)||!!(typeof CUT3!=='undefined'&&CUT3.cur)
  ||!!(typeof ST3!=='undefined'&&ST3.busy)||!!(typeof CP3!=='undefined'&&CP3.busy)||!!(typeof PLACE!=='undefined'&&PLACE.on)||!!(typeof VS!=='undefined'&&VS&&VS.on);
const hnCan=()=>!!HN.ok&&!hnBusy()&&!P.anim;
const hnTalk=()=>!!talkingTo||!!(typeof TK3!=='undefined'&&TK3.on);
const hnTorch=()=>typeof liS==='function'&&liS().cur==='flash'&&typeof lanternShown==='function'&&lanternShown();   // (the flashlight is held in the hand: it stays there)
const hnHunted=()=>danger>0||H.state==='stalk'||H.state==='lunge'||H.state==='scream';
const hnOpen=()=>{const n=$('note');return !!n&&!n.hidden;};

// ---- the movements: [clip, facing, picture, ms]; a clip with its own facing keeps it, whichever way you stand
const hnSeq=(c,d,l)=>l.map(q=>[c,d,q[0],q[1]]);
const HN_LEAF=[[4,90],[5,110],[6,100]];
const hnRd=n=>Math.random()*n;
function hnRead(d,turns){const o=[];for(let i=0;i<turns;i++)o.push([3,1300+hnRd(1100)],[7,130],[3,700+hnRd(900)],...HN_LEAF);o.push([3,1100+hnRd(700)]);return hnSeq('journal',d,o);}
const HN_IDLE={
  journal:d=>[...hnSeq('journal',d,[[0,140],[1,190],[2,130]]),...hnRead(d,1+(hnRd(3)|0)),...hnSeq('journal',d,[[2,120],[1,170],[0,150]])],
  small:d=>hnSeq('small',d,HN.ok.bd==='m'?[[0,150],[1,300],[2,190],[1,190],[2,190],[1,700+hnRd(900)],[2,190],[1,190],[0,150]]:[[0,150],[1,220],[2,280],[1,200],[2,300],[1,200],[0,150]])};
const hnSide=()=>P.dir==='W'||P.dir!=='E'&&P.fx<-.2?'W':'E';
// taken up (from the wall or the table before you when you face away), unfolded; read; folded and put into the pocket
const HN_UP={
  note(){const d=hnSide(),r=P.dir==='N';return {go:[...(r?hnSeq('book','N',[[0,110],[1,220]]):[]),...hnSeq('note',d,[...(r?[]:[[0,120],[1,200]]),[2,260],[3,150],[4,130]])],
    on:hnSeq('note',d,[[5,2100],[6,130],[5,1500]]),off:hnSeq('note',d,[[4,120],[3,130],[2,200],[7,200],[8,200]])};},
  book(){const r=P.dir==='N';return {go:[...(r?[...hnSeq('book','N',[[0,110],[1,220],[2,170],[3,150]]),['book',hnSide(),0,160]]:[]),...hnSeq('book','S',[[0,230],[1,130]])],
    on:hnSeq('book','S',[[2,1900],...[[3,90],[4,110],[5,100]],[2,1500]]),off:[...hnSeq('book','S',[[1,120],[0,180]]),...(r?[['book',hnSide(),0,150],...hnSeq('book','N',[[3,140],[2,140],[1,190],[0,110]])]:[])]};},
  journal(){const d=P.dir==='N'?'S':P.dir;return {go:hnSeq('journal',d,[[0,140],[1,190],[2,130]]),on:hnRead(d,2),off:hnSeq('journal',d,[[2,120],[1,170],[0,150]])};}};
// the short filling, 1.2 s: it never holds you
const hnOil=()=>hnSeq('lantern',hnSide(),[[1,80],[2,90],[3,70],[4,110],[5,110],[6,90],[7,70],[8,70],[9,70],[10,90],[11,120],[12,170],[13,90]]);
const HN_KNOCK=[[0,120],[1,150],[2,90],[1,130],[2,90],[1,130],[2,90],[1,150],[0,120],[3,430]],HN_KNOCKT=HN_KNOCK.reduce((a,q)=>a+q[1],0);

function hnStart(kind,seq,o){HN.cur=Object.assign({kind,seq,i:0,t0:performance.now(),x:P.x,z:P.z,dir:P.dir,room:S.room},o||{});HN.still=0;}
function hnStop(){const c=HN.cur;HN.cur=null;HN.still=0;HN.want=6+hnRd(6);if(c&&(c.kind==='idle'||c.kind==='off'))HN.rest=performance.now()+2600;hnShow();}
// the page behind the movement is shown
function hnShow(){if(!HN.hold)return;clearTimeout(HN.hold);HN.hold=0;const n=$('note');if(n)n.classList.remove('hnhold');}
// a press: what's being played for its own sake is over; a page waiting for the hands shows itself and takes the press; a knock is cut short
function hnPress(e,move){const c=HN.cur;HN.still=0;if(HN.hold){hnShow();if(e&&e.type==='pointerdown')HN.eat=performance.now()+1500;if(c&&c.kind==='page'){c.seq=c.on;c.i=0;c.t0=performance.now();c.kind='read';}if(e&&!move){e.preventDefault();e.stopImmediatePropagation();}return;}
  if(c&&c.kind==='knock'){if(!move&&P.anim===c.a)c.a.t=Math.max(c.a.t,c.a.dur-.02);return;}
  if(c&&(c.kind==='idle'||c.kind==='off'||c.kind==='oil'&&move))hnStop();}
const HN_MOVE=/^(Key[WASD]|Arrow|Shift|Control|Alt|Meta)/;
addEventListener('keydown',e=>{if(!e.repeat)hnPress(e,HN_MOVE.test(e.code||''));},true);
addEventListener('pointerdown',e=>{HN.pd=performance.now();HN.eat=0;hnPress(e,false);},true);
addEventListener('click',e=>{if(HN.hold){if(HN.pd>HN.open||!e.isTrusted&&typeof GP!=='undefined'&&GP.mode==='pad')hnPress(e,false);}else if(performance.now()<HN.eat){HN.eat=0;e.preventDefault();e.stopImmediatePropagation();}},true);   // (the press that showed the page doesn't put it down as well; the click that ends the press that opened it is no press)
// (the pad's buttons are no keys: read here, for the prompts' own reading of them is over by the time the player is drawn)
function hnPad(){if(typeof GP==='undefined'||GP.mode!=='pad'||typeof gpDown!=='function')return;let b=0;for(let i=0;i<16;i++)if(gpDown(i))b|=1<<i;if(b&~HN.pad)hnPress(null,false);HN.pad=b;}
{const st=document.createElement('style');st.textContent='#note.hnhold{opacity:0!important}';document.head.appendChild(st);}

// ---- once a frame, from where the player is drawn: what the hands do now, or null
function hnTick(){const now=performance.now(),dt=Math.min(.1,(now-(HN.t||now))/1000);HN.t=now;if(!HN.on)return null;hnPad();
  if(!P.anim||HN.job&&HN.job.go)hnBuild();
  hnFig(now);
  // the lantern filled itself, or you filled it from the flask
  {const f=S.flasks|0,u=S.fuel,o=HN.oil;HN.oil=[f,u];if(o&&f===o[0]-1&&u-o[1]>4&&u>=99)HN.oilT=now+2500;
    if(HN.oilT){if(now>HN.oilT||LI_ON&&liS().cur==='flash')HN.oilT=0;else if(hnCan()&&!S.paused&&P.clip==='idle'&&!P.walkTo&&!hnTalk()){HN.oilT=0;hnStart('oil',hnOil());}}}
  let c=HN.cur;
  if(c){const moved=Math.hypot(P.x-c.x,P.z-c.z)>.02||S.room!==c.room;
    if(c.kind==='knock'){if(P.anim!==c.a){HN.cur=null;return null;}let t=c.a.t*1000,i=0;while(i<HN_KNOCK.length-1&&t>=HN_KNOCK[i][1]){t-=HN_KNOCK[i][1];i++;}
      if(i!==c.i){c.i=i;if(HN_KNOCK[i][0]===2)hnRap();}return ['knock','N',HN_KNOCK[i][0]];}
    if(moved||!HN.ok||hnBusy()||P.anim||c.kind!=='page'&&c.kind!=='read'&&(P.clip!=='idle'||S.paused||P.dir!==c.dir||hnTalk())||(c.kind==='page'||c.kind==='read')&&hnTalk()){hnStop();return null;}
    if((c.kind==='page'||c.kind==='read')&&!hnOpen()){hnShow();c.kind='off';c.seq=c.off;c.i=0;c.t0=now;}
    while(now-c.t0>=c.seq[c.i][3]){c.t0+=c.seq[c.i][3];if(now-c.t0>4000)c.t0=now;if(++c.i<c.seq.length)continue;
      if(c.kind==='page'){hnShow();c.kind='read';c.seq=c.on;c.i=0;}else if(c.kind==='read')c.i=0;else{hnStop();return HN.rest?['','',0]:null;}}
    return c.seq[c.i];}
  // standing about
  if(S.paused||!hnCan()||P.clip!=='idle'||P.walkTo||hnTalk()||hnHunted()||hnTorch()||(P.weaponSwingT||0)>now||typeof panelUp==='function'&&panelUp()){HN.still=0;return null;}
  if(P.x!==HN.px||P.z!==HN.pz||P.dir!==HN.pf){HN.px=P.x;HN.pz=P.z;HN.pf=P.dir;HN.still=0;}
  if((HN.still+=dt)<HN.want||frameOf('farmer','idle',now/1000))return null;
  const L=Object.keys(HN_IDLE).filter(k=>k!==HN.last&&HN.ok.C[k]&&HN.ok.C[k][P.dir]);if(!L.length)return null;
  const k=HN.test&&L.includes(HN.test)?HN.test:L[hnRd(L.length)|0];HN.last=k;hnStart('idle',HN_IDLE[k](P.dir));return HN.cur.seq[0];}
// main.js asks here which frame to draw: [sprite, clip, frame, the thing in the hands]; null: what it would draw anyway
function hnFrame(){let q=null;try{q=hnTick();}catch(e){console.error&&console.error('hands',e);HN.on=false;hnShow();return null;}
  if(!q){if(HN.rest&&HN.rest>performance.now()&&!P.anim&&P.clip==='idle'&&S.mode==='play'&&frameOf('farmer','idle',performance.now()/1000))return ['farmer','idle',0,-1];HN.rest=0;return null;}   // (put away, they stand as they stood until the next breath begins)
  if(!q[0])return ['farmer','idle',0,-1];
  const c=HN.ok&&HN.ok.C[q[0]]&&HN.ok.C[q[0]][q[1]],f=c&&c[q[2]];if(!f)return null;return ['farmer_hands','h'+(f[0]/9|0),f[0]%9,f[1],f[2]|0,q[0]];}
function hnThings(h,X,Y){if(!h||!(h[3]>=0)||!HN.ok)return;const T=HN.T,im=IMG[hnThing(HN.ok.bd)];if(im)ctx2.drawImage(im,h[3]%9*T.tw,(h[3]/9|0)*T.th,T.tw,T.th,Math.round(X-24)-T.tx,Math.round(Y-60),T.tw,T.th);}
// while it stands open on the ground the light is out; it comes up with the wick
function hnGlow(){const c=HN.cur;if(!c||c.kind!=='oil'||!HN.ok)return 1;const q=c.seq[c.i],g=q&&HN.ok.C.lantern[q[1]][q[2]][2]|0;return [.14,.4,.75,1][g];}
{const _l=lanternDraw;lanternDraw=function(){const c=HN.cur;if(c&&(c.kind==='oil'||hnTorch()))return;return _l.apply(this,arguments);};}
if(typeof fearSprFace==='function'){const _s=fearSprFace;fearSprFace=function(nm){return nm==='farmer_hands'?null:_s.apply(this,arguments);};}

// ---- a paper, a book: what a page is, told by its button and its first words. A menu that only looks like a page has buttons of its own and is none
function hnPaper(h,b){if(typeof h!=='string'||typeof M66!=='undefined'&&(M66.jrOpening||M66.jr))return null;if(/class="bk3"><h3>Grandpa’s order book/.test(h))return 'journal';
  if(/mending ledger|Grandpa’s ledger of the farm/.test(h.slice(0,200)))return 'book';
  return (!b||/^(Put it down|Fold it up|Fold it away|Keep it|Go in)$/.test(b))&&!/<button|<input|<canvas(?! class="mp3")/.test(h)?'note':null;}
{const _o=openNote;openNote=function(h,b){const was=hnOpen()||S.paused,k=!was&&hnCan()&&!hnTalk()&&!hnTorch()&&performance.now()-HN.open>600?hnPaper(h,b):null,r=_o.apply(this,arguments);HN.open=performance.now();
  if(k&&hnOpen()&&S.paused)try{const m=HN_UP[k]();hnStop();HN.rest=0;P.clip='idle';P.walkTo=null;hnStart('page',m.go,m);$('note').classList.add('hnhold');clearTimeout(HN.hold);HN.hold=setTimeout(hnShow,2600);}catch(e){hnShow();}
  return r;};}

// ---- the journal with the menu: it opens at once, as ever, and in the free lower right corner of the Items page (not on a phone held upright, where there is none)
// your figure takes the journal out, opens it and reads in it, turning a page now and then. When the menu closes, you put it away in the world, in .4 s
const HNF={c:null,seq:null,i:0,t0:0,open:0,at:0,k:0,key:''};
function hnFigK(){const b=$('bag'),c=HNF.c,no=[...b.querySelectorAll('button,#invGrid,#invTip,.invstats,.trash,#bagBody h3,#bagBody p')].map(e=>e.getBoundingClientRect()).filter(q=>q.width>2&&q.height>2);
  const acts=b.querySelector('.acts'),B=b.getBoundingClientRect(),z=B.height/(b.offsetHeight||1)||1,up=acts&&acts.offsetWidth?Math.ceil((B.bottom-acts.getBoundingClientRect().top)/z)+2:14;   // (on a phone held sideways the buttons lie in the corner: over them, under the paper)
  for(const k of [3,2])for(const y of [14,up]){c.style.width=36*k+'px';c.style.height=54*k+'px';c.style.bottom=y+'px';c.style.display='block';const a=c.getBoundingClientRect(),t=a.top+3*k*z;
    if(t>B.top+8&&!no.some(q=>q.left<a.right+4&&q.right>a.left-4&&q.top<a.bottom&&q.bottom>t))return k;}
  c.style.display='none';return 0;}
function hnFig(now){const b=$('bag'),menu=!!b&&!b.hidden||typeof M66!=='undefined'&&M66.jr&&hnOpen();
  if(menu&&!HNF.open){HNF.open=now;HNF.seq=null;}
  if(!menu&&HNF.open){const long=now-HNF.open>300;HNF.open=0;HNF.seq=null;if(HNF.c)HNF.c.style.display='none';
    if(long&&hnCan()&&!S.paused&&!hnTalk()&&!hnTorch()&&!hnHunted()&&!HN.cur&&!hnOpen()&&P.clip==='idle'&&!P.walkTo&&HN.ok.C.journal[P.dir])hnStart('off',hnSeq('journal',P.dir,[[2,110],[1,150],[0,140]]));}
  if(!menu||!HN.ok||!b||b.hidden||GM_TAB!=='items'||innerWidth<innerHeight*1.15){if(HNF.c&&HNF.c.style.display!=='none'){HNF.c.style.display='none';HNF.k=0;}return;}
  if(!HNF.c){const c=HNF.c=document.createElement('canvas');c.id='hnFig';c.width=36;c.height=54;c.setAttribute('aria-hidden','true');c.style.cssText='position:absolute;right:44px;bottom:14px;pointer-events:none;image-rendering:pixelated;display:none';}
  if(HNF.c.parentNode!==b)b.appendChild(HNF.c);
  if(!HNF.seq){HNF.seq=hnSeq('journal','S',[[0,150],[1,190],[2,130]]);HNF.i=0;HNF.t0=now;HNF.at=0;}
  if(now-HNF.at>400||!HNF.k){HNF.at=now;HNF.k=hnFigK();}if(!HNF.k)return;
  while(now-HNF.t0>=HNF.seq[HNF.i][3]){HNF.t0+=HNF.seq[HNF.i][3];if(now-HNF.t0>4000)HNF.t0=now;if(++HNF.i>=HNF.seq.length){HNF.seq=hnRead('S',2);HNF.i=0;}}
  const f=HN.ok.C.journal.S[HNF.seq[HNF.i][2]],key=f.join()+HN.sig;if(HNF.key===key)return;HNF.key=key;const g=HNF.c.getContext('2d'),T=HN.T,im=IMG[hnThing(HN.ok.bd)];g.clearRect(0,0,36,54);
  g.fillStyle='rgba(0,0,0,.34)';for(const [x,y,w] of [[8,50,20],[6,51,24],[6,52,24],[9,53,18]])g.fillRect(x,y,w,1);
  g.drawImage(IMG[HN_IM],f[0]%9*48,(f[0]/9|0)*64,48,64,-6,-8,48,64);if(im&&f[1]>=0)g.drawImage(im,f[1]%9*T.tw,(f[1]/9|0)*T.th,T.tw,T.th,-6-T.tx,-8,T.tw,T.th);}

// ---- a door
function hnRap(){try{A.tone(172,.07,'sine',.2,{slide:96});A.hiss(.035,.13,'lowpass',1300);}catch(e){}}
// three raps, and then: false when it can't be shown (then the door answers at once, as it always did)
function hnKnock(then,at){if(!hnCan()||S.paused||hnTalk()||hnTorch()||HN.cur&&HN.cur.kind==='knock'||at&&at.z>P.z+.3&&P.dir!=='N')return false;
  const go=()=>{if(!hnCan())return then();P.dir='N';P.fx=0;P.fz=-1;P.clip='idle';const a=P.anim={clip:'knock',dur:HN_KNOCKT/1000,t:0,fire:then,fired:false,fireAt:.985,tgt:null};hnStart('knock',[],{a,i:-1});};
  const x=at?at.x:P.x;if(at&&Math.abs(x-P.x)>.12){P.walkTo={x,z:P.z,t:0,then:go};return true;}go();return true;}
{const _s=startAnim;startAnim=function(clip,dur,t,fire){if(HN.grab&&clip==='grab'&&hnKnock(fire,t&&{x:t.x,z:Math.min(t.z,P.z)}))return;return _s.apply(this,arguments);};}
if(V3.on){hnLoad();
  for(const it of interact){let l='';try{l=typeof it.label==='function'?it.label():it.label||'';}catch(e){}if(l!=='Knock'&&l!=='Knock, and listen')continue;const _a=it.act;
    if(l!=='Knock'){it.act=function(){HN.grab=1;try{return _a.apply(this,arguments);}finally{HN.grab=0;}};continue;}   // (a wall or a stone you listen at: its own reach becomes the knock)
    it.act=function(){const me=this,ar=arguments,f=()=>_a.apply(me,ar);if(!hnKnock(f,it))return f();};}}
