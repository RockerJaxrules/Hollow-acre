/* ================= the cutscene player, behind ?v3=1 (docs/V3_BUILD.md; docs/STORY_V2.md §10). cut3Play(id,done) plays one scene;
   done(skipped) runs once, at its end or on a skip, with the screen black, so whatever comes next can set its stage unseen. It returns
   false, and calls nothing, when there is no such scene.
   A scene is data (cut3scenes.js): the set it plays on, the people with their marks, and a list of beats played one after another. A beat
   starts everything it names at once, then holds until what it says is over:
     cam:{x,z,k,t,e}     the camera moves there: k zoom, t seconds (0: a cut), e ease. kp: the zoom on an upright phone, xp, zp the same; up:0 keeps the picture where it is while they talk
                         on:'you' with it: x and z are counted from them, and the camera goes on with them once it is there. k comes to rest on whole screen dots by itself (cut3Snap)
     at:{id:[x,z,dir]}   put someone there · walk:{id:[[x,z],...]} walks that path (sp:{id:paces a second}, face:{id:dir} once there)
     dir, pose, emo, hold  {id:value}: turns, poses (CUT3_POSE), a sign over the head, a thing in the hand
     take:{id:thing}, put:[ids]   out of a coat or a book into the hand, and away again (0.6 s)
     say:[who,text,face]   a line, typed, with the speaker's portrait; it waits for a tap, a key or A
     ask:[[answer,beats],...]  two answers, then the beats that answer them
     set, wide, card     the set; the painted wide shot the camera pulls back to (from:{x,z} the thing on the set that stays put); a close-up
     sfx, mus, light, wx, shake, flash, fade, fx, off, title, run(C)  sounds, music, the light, the weather, and the rest
     wait                seconds, 'walk' (not for those who go their own way, a.own), 'cam', 'wide', 'fade', or a list of them
   Where it plays: on a set of its own, drawn from the game's sprites into its own canvas, so nothing of the world moves, is hidden or has to be
   put back. When the valley has the real place (a scene's place and mark: the spot its [0,0] lands on), the same beats play there
   instead, in the world, with the townsfolk out of the way until it ends.
   Tap, click, Space, Enter, E or A: on. Hold Esc, Start or the button: skip. Tap Esc, P, or the pause button: pause; so does leaving the
   page. ================= */
const CUT3={scenes:{},sets:{},wides:{},cur:null,ui:null,black:0,speed:1,auto:0,pick:0,manual:false,skins:new Map(),errs:0};
const CUT3_POSE={hold:['hold',[0],.3],lift:['lift',[0],.3],lamp:['lamp',[0],.3],both:['both',[0],.3],raise:['raise',[0],.3],sithold:['sit',[0,1],.9],sitlift:['sit',[0,1],.9],sitraise:['sit',[0,1],.9],sitlamp:['sit',[0,1],.9],sitboth:['sit',[0,1],.9],sitgive:['sit',[0,1],.9],reach:['slash',[1,2],.14],kneel:['slash',[1,2,3],.16],earth:['slash',[1,2,3,3,2,1,0],.17,1],up:['hurt',[0,1,0,1],.3],point:['hurt',[1],.2],hush:['spellcast',[0],.2],clasp:['hurt',[4],.2],blow:['slash',[0,1,2,3,4,5],.075,1],play:['idle',[0,1,2,3],.4],fiddle:['idle',[0,1,2,3],.4],free:['idle',[0,1,2,3],.4],
  head:['spellcast',[1,2,3],.16],sit:['sit',[0,1],.9],give:['slash',[1],.2],eat:['slash',[0,0,0,0,1,1,0,0,0],.28],push:['thrust',[1,2,3,4],.12],write:['spellcast',[0,1],.35]};
const cut3E={lin:u=>u,io:u=>u*u*(3-2*u),out:u=>1-(1-u)*(1-u)*(1-u),in:u=>u*u*u,soft:u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2};
const cut3Cl=(v,a,b)=>v<a?a:v>b?b:v,cut3Dir=(dx,dz)=>Math.abs(dx)>Math.abs(dz)*1.05?(dx>0?'E':'W'):(dz>0?'S':'N');
const cut3Tall=()=>VH>VW*1.12;
const cut3Mid=()=>cut3Tall()?.5:.44;   // where the camera's spot sits in the frame: higher on a wide screen, over the words
const cut3Less=k=>{try{return !!SET7[k];}catch(e){return false;}};
// the picture's own frame inside the screen, in game pixels: the letterbox's height on a wide screen; on an upright phone the picture sits high
// and the words go under it
function cut3Frame(){const W=VW;if(cut3Tall()){const H=Math.min(Math.round(W*1.34),VH-150);return {W,H,Y:Math.round((VH-H)*.3)};}
  const b=Math.round(VH*.08);return {W,H:VH-b*2,Y:b};}
// ---- steady (OWNER_QUEUE 141). One pixel of the art is a whole number of the screen's own dots whenever a shot rests. cut3Css: how many css px one of the game's
// pixels is; cut3Dots: how many dots (a phone with 3.5 dots to a css px has 3.5 here, and its shots rest at 4 or 7)
const cut3Css=()=>{const a=SCALE/Math.min(3,devicePixelRatio||1),n=innerWidth/VW;return Math.abs(a/n-1)<.012?a:n;},cut3Dots=()=>cut3Css()*(devicePixelRatio||1);
// a zoom that lands on whole dots, never so far out that the set is narrower than the picture
const cut3Snap=(k,C)=>{const R=cut3Dots(),D=C&&!C.real&&C.set;let n=Math.max(1,Math.round(R*k+1e-6));if(D&&D.c&&!D.room){const F=C.frame||cut3Frame();n=Math.max(n,Math.ceil(R*F.W/D.c.width-1e-6),Math.ceil(R*F.H/D.c.height-1e-6));}return n/R;};
// the same for a painting: its zoom at rest, big enough to fill the picture
const cut3SnapW=(z,W)=>{const R=cut3Dots(),F=cut3Frame();return Math.max(1,Math.round(R*(z||1)+1e-6),W.w?Math.ceil(R*F.W/W.w-1e-6):1,W.h?Math.ceil(R*F.H/W.h-1e-6):1)/R;};
const cut3Whole=s=>Math.abs(s-Math.round(s))<1e-4;
const cut3Name=()=>{try{if(typeof tk3Name==='function')return tk3Name();}catch(e){}return ((S.look&&S.look.name)||'').trim()||'Wren';};
const cut3Fill=s=>{s=String(s).replace(/\{name\}/g,()=>cut3Name());try{return typeof prText==='function'?prText(s):s;}catch(e){return s;}};

// ---------------------------------------------------------------- the screen: a canvas of its own, the bars, the words, the buttons
function cut3Ui(){if(CUT3.ui)return CUT3.ui;const old=$('cut3');if(old)old.remove();
  if(!$('cut3Css')){const s=document.createElement('style');s.id='cut3Css';document.head.appendChild(s);}
  $('cut3Css').textContent=`
#cut3{position:fixed;inset:0;z-index:900;overflow:hidden;display:none;cursor:pointer;touch-action:none;user-select:none;-webkit-user-select:none;font-family:'Hollow Pixel',ui-monospace,monospace;-webkit-font-smoothing:none}
#cut3.on{display:block}
#cut3C,#cut3G,#cut3S{position:absolute;left:0;top:0;image-rendering:pixelated;image-rendering:crisp-edges;display:none}#cut3S{transform-origin:0 0;will-change:transform}
#cut3V{position:absolute;left:0;right:0;display:none;pointer-events:none;background:radial-gradient(ellipse 72% 72%,rgba(8,4,10,0) 45%,rgba(8,4,10,.62) 100%)}
#cut3 .bar{position:absolute;left:0;right:0;background:#050406;height:0}#cut3 .bar.t{top:0}#cut3 .bar.b{bottom:0}
#cut3Fade{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none}
#cut3Title{position:absolute;left:0;right:0;text-align:center;color:#f0a040;opacity:0;pointer-events:none;line-height:1;text-shadow:.09em .09em 0 #1a0e06}
#cut3Title small{display:block;color:#d8c8a0;font-size:.3em;letter-spacing:.3em;margin-top:.9em;text-shadow:.12em .12em 0 #1a0e06}
#cut3Say{position:absolute;left:50%;transform:translateX(-50%);width:min(94vw,740px);display:none;gap:14px;align-items:stretch;box-sizing:border-box;padding:12px 14px;color:#f4e6c8;background:#2a1a0e;
  box-shadow:0 0 0 2px #1a0e06,0 0 0 5px #c89858,0 0 0 7px #1a0e06,0 10px 30px rgba(0,0,0,.5);font-size:18px;line-height:1.35;zoom:var(--su,1)}
#cut3Say.on{display:flex}#cut3Say.rt{flex-direction:row-reverse}
#cut3Say .face{flex:none;width:112px;height:112px;align-self:center;background:linear-gradient(#e0b070,#b07a44);box-shadow:0 0 0 2px #1a0e06,0 0 0 4px #c89858,0 0 0 6px #1a0e06;margin:5px;overflow:hidden}
#cut3Say .face canvas{width:112px;height:112px;image-rendering:pixelated;display:block}
#cut3Say.dusk .face{background:linear-gradient(#54405e,#2a1e34)}#cut3Say.grey .face{background:linear-gradient(#a89a88,#6e6054)}
#cut3Say.none .face{display:none}
#cut3Say .in{flex:1;min-width:0;display:flex;flex-direction:column;min-height:92px}
#cut3Say .nm{color:#ffd27a;font-size:15px;letter-spacing:.05em;margin-bottom:5px}
#cut3Say .tx{flex:1;text-wrap:pretty}#cut3Say .go{position:absolute;right:12px;bottom:7px;color:#e8923f;font-size:14px;height:16px;animation:cut3Go .9s steps(2) infinite}#cut3Say.rt .go{right:auto;left:12px}@keyframes cut3Go{50%{transform:translateY(2px)}}
#cut3Say .ans{display:flex;flex-direction:column;gap:9px;margin-top:4px}
#cut3Say .ans button{font:inherit;color:#f4e6c8;background:#3a2414;border:0;text-align:left;padding:10px 14px;min-height:44px;cursor:pointer;box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 4px #7a5430}
#cut3Say .ans button.on{background:#a04a22;box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 4px #ffd27a}
#cut3Ctl{position:absolute;right:calc(env(safe-area-inset-right,0px) + 10px);top:calc(env(safe-area-inset-top,0px) + 8px);display:flex;gap:8px;opacity:0;transition:opacity .35s;zoom:var(--su,1)}
#cut3Ctl.show{opacity:1}
#cut3Ctl button{position:relative;font:14px/1 'Hollow Pixel',monospace;color:#f4e6c8;background:rgba(42,26,14,.86);border:0;min-height:36px;padding:0 14px;cursor:pointer;box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 3px #7a5430;overflow:hidden;touch-action:none}
#cut3Ctl button i{position:absolute;left:3px;top:3px;bottom:3px;width:0;background:#b8521c}#cut3Ctl button span{position:relative;pointer-events:none}
#cut3Pause{position:absolute;inset:0;background:rgba(6,4,8,.72);display:none;flex-direction:column;align-items:center;justify-content:center;gap:12px;color:#ffd27a;font-size:24px}
#cut3Pause.on{display:flex}#cut3Pause button{font:17px/1 'Hollow Pixel',monospace;color:#f4e6c8;background:#3a2414;border:0;min-width:220px;min-height:46px;cursor:pointer;box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 4px #7a5430}
#cut3Pause button.on{background:#a04a22;box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 4px #ffd27a}
@media (max-width:600px),(max-height:480px){#cut3Say{font-size:16px;padding:9px 11px;gap:10px}#cut3Say .face,#cut3Say .face canvas{width:84px;height:84px}#cut3Say .in{min-height:74px}#cut3Say .nm{font-size:14px;margin-bottom:3px}}
body.gp-pad #cut3{cursor:none}`;
  const r=document.createElement('div');r.id='cut3';
  r.innerHTML='<canvas id="cut3C"></canvas><canvas id="cut3G"></canvas><canvas id="cut3S"></canvas><div id="cut3V"></div><div id="cut3Fade"></div><div class="bar t"></div><div class="bar b"></div><div id="cut3Title"></div>'+
    '<div id="cut3Say"><div class="face"><canvas width="128" height="128"></canvas></div><div class="in"><div class="nm"></div><div class="tx"></div><div class="ans"></div></div><div class="go">▼</div></div>'+
    '<div id="cut3Ctl"><button type="button" class="pz" aria-label="Pause"><span>II</span></button><button type="button" class="sk"><i></i><span>Hold to skip</span></button></div>'+
    '<div id="cut3Pause"><div>Paused</div><button type="button" class="rs">Go on</button><button type="button" class="sc">Skip this scene</button></div>';
  document.body.appendChild(r);const q=s=>r.querySelector(s);
  const U=CUT3.ui={r,cv:q('#cut3C'),gl:q('#cut3G'),cs:q('#cut3S'),vg:q('#cut3V'),fade:q('#cut3Fade'),bt:q('.bar.t'),bb:q('.bar.b'),title:q('#cut3Title'),say:q('#cut3Say'),face:q('.face canvas'),nm:q('.nm'),tx:q('.tx'),ans:q('.ans'),go:q('.go'),
    ctl:q('#cut3Ctl'),pz:q('.pz'),sk:q('.sk'),skI:q('.sk i'),skT:q('.sk span'),pause:q('#cut3Pause'),rs:q('.rs'),sc:q('.sc')};
  U.bust=port3New(r,U.say,'auto');U.g=U.cv.getContext('2d');U.cs.g=U.cs.getContext('2d');
  const stop=e=>e.stopPropagation();for(const ev of ['touchstart','touchmove','touchend','mousedown','mouseup','click','contextmenu','wheel'])r.addEventListener(ev,stop,{passive:true});
  r.addEventListener('contextmenu',e=>e.preventDefault());
  r.addEventListener('pointerdown',e=>{e.stopPropagation();const C=CUT3.cur;cut3CtlShow();try{A.init&&A.init();}catch(_){}
    if(!C||C.paused||(e.target.closest&&e.target.closest('button')))return;e.preventDefault();cut3Next();});
  r.addEventListener('pointermove',()=>cut3CtlShow());
  U.sk.addEventListener('pointerdown',e=>{e.stopPropagation();e.preventDefault();cut3CtlShow();if(CUT3.cur)CUT3.cur.holdBtn=true;try{U.sk.setPointerCapture(e.pointerId);}catch(_){}});
  for(const ev of ['pointerup','pointercancel','lostpointercapture'])U.sk.addEventListener(ev,()=>{if(CUT3.cur)CUT3.cur.holdBtn=false;});
  U.pz.addEventListener('click',()=>cut3Pause(true));U.rs.addEventListener('click',()=>cut3Pause(false));U.sc.addEventListener('click',()=>{cut3Pause(false);cut3Skip();});
  return U;}
function cut3CtlShow(){const C=CUT3.cur;if(C)C.ctlT=2.6;}
// in full screen the game's own X has the corner (fsx.js), whatever its size: the two buttons stand to its left, clear of a thumb
function cut3CtlAt(){const U=CUT3.ui,x=$('fsX'),q=x&&x.getBoundingClientRect(),v=q&&q.width&&q.left>innerWidth/2?((innerWidth-q.left+12)/(+getComputedStyle(U.ctl).zoom||1)).toFixed(1)+'px':'';if(U.ctl.style.right!==v)U.ctl.style.right=v;}
// the keys, heard before anything else in the game while a scene is on
function cut3Key(e){const C=CUT3.cur;if(!C)return;const dn=e.type==='keydown';e.stopImmediatePropagation();
  if(/^(F\d+|Tab)$/.test(e.code||''))return;e.preventDefault();
  if(e.code==='Escape'){if(dn){if(!C.esc){C.esc=true;C.escT=0;cut3CtlShow();}}else if(C.esc){C.esc=false;if(C.escT<.35)cut3Pause(!C.paused);}return;}
  if(!dn||e.repeat)return;cut3CtlShow();
  if(C.paused){if(/^(ArrowUp|ArrowDown|KeyW|KeyS)$/.test(e.code)){C.pz=C.pz?0:1;cut3PauseSel(C);}else if(/^(Space|Enter|KeyE|KeyP)$/.test(e.code)){const sk=C.pz&&e.code!=='KeyP';cut3Pause(false);if(sk)cut3Skip();}return;}
  if(e.code==='KeyP'){cut3Pause(true);return;}
  if(C.ask){const m=/^(?:Digit|Numpad)([1-9])$/.exec(e.code);if(m&&C.ask[m[1]-1]){cut3Answer(m[1]-1);return;}
    if(/^(ArrowUp|KeyW|ArrowDown|KeyS)$/.test(e.code)){C.sel=(C.sel+1)%C.ask.length;cut3AskSel(C);return;}}
  if(/^(Space|Enter|NumpadEnter|KeyE|KeyX)$/.test(e.code))cut3Next();}
if(V3.on){for(const ev of ['keydown','keyup'])window.addEventListener(ev,e=>cut3Key(e),true);
  document.addEventListener('visibilitychange',()=>{if(document.hidden&&CUT3.cur&&!CUT3.manual)cut3Pause(true);});}
// the pad: A and B come as Space (gamepad361.js, a cutscene's keys); the answers' up and down, and holding Start or Back, are read here
function cut3Pad(C,dt){let on=false,B=[];try{on=typeof GP!=='undefined'&&GP.on&&GP.mode==='pad';B=on?GP_CUR:[];}catch(e){}
  const pv=C.pad||[],ed=i=>B[i]&&!pv[i];
  if(on){let ax=0;try{const p=gpPad();ax=p?gpStick(p,0)[1]:0;}catch(e){}const st=ax>.6?1:ax<-.6?-1:0,mv=ed(12)||ed(13)||(st&&!C.padSt);C.padSt=st;
    if(mv){if(C.paused){C.pz=C.pz?0:1;cut3PauseSel(C);}else if(C.ask){C.sel=(C.sel+1)%C.ask.length;cut3AskSel(C);}}}
  C.pad=B.slice();C.padHold=on&&!!(B[9]||B[8]);if(C.padHold)cut3CtlShow();
  const t=on?'pad':'kb';if(C.ctlFor!==t){C.ctlFor=t;const U=CUT3.ui;U.skT.innerHTML=on?gpFmt('Hold {START} to skip'):TOUCH?'Hold to skip':'Hold Esc to skip';U.go.innerHTML=on?gpGlyph('a'):'▼';}
  // holding fills the button
  if(C.esc)C.escT+=dt;const h=C.holdBtn||C.padHold||(C.esc&&C.escT>.2);if(h)C.ctlT=2;C.holdT=h?(C.holdT||0)+dt:Math.max(0,(C.holdT||0)-dt*3);
  CUT3.ui.skI.style.width='calc('+Math.round(cut3Cl(C.holdT/.75,0,1)*100)+'% - 6px)';if(C.holdT>=.75){C.holdT=0;C.holdBtn=false;C.esc=false;cut3Pause(false);cut3Skip();}}
function cut3Pause(on){const C=CUT3.cur;if(!C||!!C.paused===!!on||C.phase==='out')return;C.paused=!!on;C.pz=0;CUT3.ui.pause.classList.toggle('on',C.paused);cut3PauseSel(C);
  try{if(A.ctx){if(on)A.ctx.suspend();else A.ctx.resume();}}catch(e){}}
function cut3PauseSel(C){CUT3.ui.rs.classList.toggle('on',!C.pz);CUT3.ui.sc.classList.toggle('on',!!C.pz);}

// ---------------------------------------------------------------- playing one
// a scene in one of the game's own rooms: {room:'garage',mark:[x,z]} counts its paces from there, off the room's top left corner
function cut3Real(def){if(def.room&&Array.isArray(def.mark)){const R=typeof ROOMS!=='undefined'&&ROOMS[def.room];return R&&R.w?{cut:[R.ox+def.mark[0],R.oz+def.mark[1]],room:def.room}:null;}
  if(CUT3.stage||!def.place||!def.mark||typeof PLACE_MARKS==='undefined'||!PLACE_MARKS[def.place])return null;try{const M=PLACE_MARKS[def.place],p=M[def.mark],o=def.off;if(!p||def.need&&!M[def.need])return null;return {cut:o?[(p[0]!==undefined?p[0]:p.x)+o[0],(p[1]!==undefined?p[1]:p.z)+o[1]]:p,room:def.room};}catch(e){return null;}}   // (CUT3.stage: on its own set, for a test. `off`: the scene counts from this far off its mark. `need`: only once the place has that mark too)
function cut3Play(id,done){const def=CUT3.scenes[id];if(!V3.on||!def)return false;
  if(CUT3.cur){CUT3.cur.after.push([id,done]);return true;}
  const M=cut3Real(def);if(def.real&&!M)return false;const U=cut3Ui();   // `real`: only on the valley's own ground, there is no set to fall back on
  const C=CUT3.cur={id,def,done,after:[],t:0,phase:'in',pt:0,i:-1,beats:def.beats.slice(),bt:0,act:{},cam:{x:0,z:0,k:1},shot:null,fade:{v:1,to:1,r:3},light:null,wx:'',mus:'',fx:[],shake:0,flash:0,flashC:'#000',
    title:{v:0,to:0},up:0,upTo:0,upT:0,upCut:0,say:null,ask:null,sel:0,ctlT:2.5,bars:0,real:M,frame:cut3Frame(),seq:[],save:null};
  C.save={mode:S.mode,paused:S.paused,hour:S.hour,storm:S.storm,room:S.room,cine,H:H.vis,hid:[],out:[],npc:null,P:null};
  if(CUT3.black>0)CUT3.black=0;else C.fade.v=0;
  C.fade.r=1/.32;for(const k of ['hud','buttons','title','creator','hotbar','skip']){const e=$(k);if(e){C.save.hid.push([e,e.hidden]);}}
  try{C.save.obj=[ui.obj.hidden,ui.arrow.style.display];}catch(e){}
  S.mode='cine';S.paused=false;
  cine={cut3:true,get hidePlayer(){return C.phase!=='in';},update(dt){if(!CUT3.manual)cut3Tick(dt);}};
  U.r.classList.add('on');U.say.classList.remove('on');U.title.style.opacity=0;U.pause.classList.remove('on');
  try{keysClear();joy.x=joy.y=0;if(joy.id!==null)joy.id=null;$('joy').classList.remove('on');}catch(e){}
  cut3Fetch(C.beats);if(def.cutIn){cut3Open(C);C.fade.v=C.fade.to=0;C.bars=1;}   // (cut into: straight from the picture before, with no dark between)
  cut3Paint();return true;}
const cut3Nought=()=>{};
// the game's own view goes dark first, then the stage is set behind the black
function cut3Open(C){for(const [e] of C.save.hid)e.hidden=true;try{ui.obj.hidden=true;ui.arrow.style.display='none';ui.toast.style.visibility='hidden';const T=$('tut');if(T)T.style.visibility='hidden';}catch(e){}   // (nor does a line of the game's own show through)
  cut3Big();if(CUT3.glBack){CUT3.glBack=0;CUT3.glm=undefined;}if(cut3Gl())cut3GlSize();   // (the large canvases are made in the dark, not with the first picture that moves)
  C.phase='play';C.pt=0;C.fade.v=1;C.fade.to=C.def.open==='dark'?1:0;C.fade.r=1/(C.def.fadeIn||.9);
  if(C.real){const o=C.real.cut;C.o={x:o[0]!==undefined?o[0]:o.x,z:o[1]!==undefined?o[1]:o.z};C.save.npc=npcs.map(n=>[n,n.vis]);C.save.P=P.sit||null;C.save.at=[P.x,P.z];S.storm=false;H.vis=false;if(C.def.hour!==undefined)S.hour=cut3Ahead(S.hour,C.def.hour);
    S.room=C.real.room||null;   // (a scene out of doors may start while you're in a house)
    for(const L of [typeof WILD!=='undefined'&&WILD,typeof WEYES!=='undefined'&&WEYES])if(L){const w=L.splice(0);(C.save.undo=C.save.undo||[]).push(()=>{L.length=0;L.push(...w);});}   // the valley's animals stand still while a scene runs: they are out of it, and where they were when it ends
    if(!CUT3.crow&&typeof kp3CrowDraw==='function'){CUT3.crow=1;const _k=kp3CrowDraw;kp3CrowDraw=function(D){if(!(CUT3.cur&&CUT3.cur.def.post))_k(D);};}   // a scene with a `post` of its own puts the scarecrow there itself (cut3Post)
    // and what the story keeps standing about for play (a parked car, the truck, what its people hold) waits: the scene brings its own
    if(!CUT3.life&&typeof lifeDrawables==='function'){CUT3.life=1;const _l=lifeDrawables;lifeDrawables=function(){if(!(CUT3.cur&&CUT3.cur.real)||typeof ST3==='undefined')return _l.apply(this,arguments);
      const v=[ST3.cast,ST3.truck,ST3.b];ST3.cast={};ST3.truck=ST3.b=null;try{return _l.apply(this,arguments);}finally{[ST3.cast,ST3.truck,ST3.b]=v;}};}
    for(const [n,x,z] of C.def.out||[])for(const o of OBJ)if(o.spr===n&&!o.hide&&(C.def.room?o.room===C.def.room:Math.hypot(o.x-x,o.z-z)<1.5)){o.hide=true;C.save.out.push(o);}   // what stands in the picture's way, left out while it runs
    cine.cam={x:C.o.x,z:C.o.z};cine.drawables=D=>cut3Drawables(C,D);cine.light=L=>cut3RealLight(C,L);cine.draw=()=>cut3RealSoft(C);
    Object.defineProperty(cine,'custom',{configurable:true,get:()=>C.wide&&(C.wide.W.J||C.wide.W.full)&&C.phase==='play'?cut3Nought:undefined});}   // (a painting covers the place from edge to edge: meanwhile the game needn't draw it)
  else cine.custom=()=>{};   // (the engine draws nothing: the scene has its own canvas)
  C.hour=C.def.hour;C.ltn=typeof C.def.light==='string'?C.def.light:'';C.light=C.lightA=C.lightB=C.def.light?cut3LightOf(C.def.light):[255,255,255];C.wx=C.def.wx||'';
  if(C.def.set)cut3Set(C,C.def.set);
  for(const [id,a] of Object.entries(C.def.cast||{}))cut3Actor(C,id,a);
  if(C.def.mus)cut3Mus(C,C.def.mus);cut3Beat(C);}
const CUT3_AMB={day:[255,252,244],rain:[176,188,204],morn:[236,224,214],noon:[255,250,238],lamps:[214,176,140],gold:[255,214,160],dusk:[176,116,116],late:[104,84,118],night:[44,50,88],dark:[24,28,56],dawn:[150,140,168]};
const cut3LightOf=l=>typeof l==='string'?CUT3_AMB[l]||CUT3_AMB.day:l;
function cut3Set(C,n){const D=CUT3.sets[n];if(!D)throw new Error('no set '+n);C.set=D;C.setN=n;if(!C.real&&D.make&&!D.c)D.c=D.make();if(D.enter)D.enter(C);C.props=(D.props||[]).slice();cut3Cut(C);}
function cut3Actor(C,id,a){const o=C.act[id]={id,s:a.s||(id==='you'?'farmer':id),x:a.at?a.at[0]:0,z:a.at?a.at[1]:0,dir:a.at&&a.at[2]||'S',clip:'idle',t:Math.random()*3,path:null,sp:a.sp||1.5,d:0,ph:Math.random()*4,pose:null,emo:null,
    hold:a.hold||null,vis:a.vis!==false,skin:a.skin||null,lift:a.lift||0,alpha:a.alpha===undefined?1:a.alpha,sh:a.sh!==false};
  for(const k in a)if(!(k in o)&&k!=='at')o[k]=a[k];if(a.pose)cut3Pose(o,a.pose);return o;}
// (someone seated who is asked to hold, raise or give does it from the chair. An arm goes up, and comes down again, by way of `lift`: cut3Stg)
// (down on a seat and up again: the knees bend first. a.bend: cut3Who)
function cut3Pose(a,p,off){const o=a.pose,sat=!!o&&/^sit/.test(o.n),sits=typeof p==='string'&&/^sit/.test(p)||sat&&!!p&&/^(hold|lift|raise|give|both)$/.test(p);if(sat!==sits&&a.dd&&!a.draw&&cut3Sits(a))a.bend={t:0,T:.3,down:sits};
  if(off){a.pose=null;return;}const was=o&&/raise$/.test(o.n)?o.n.replace('raise','lift'):'';if(!p){a.pose=null;if(was&&!/^sit/.test(was)&&cut3Able(a.id,was)){cut3Pose(a,was);a.pose.end=.13;}return;}
  if(o&&/^sit/.test(o.n)&&/^(hold|lift|raise|give|both)$/.test(p))p='sit'+p;const q=typeof p==='string'?CUT3_POSE[p]:p;if(!q)return;a.pose={c:q[0],f:q[1],sp:q[2]||.15,once:q[3]||0,t:0,n:typeof p==='string'?p:'',from:was};}
const cut3Sits=a=>{const m=cut3Sheet(a.id),F=m&&(m.use&&SPR[m.use]?SPR[m.use]:m).clips;return !!(F&&F.sit);};
const cut3XZ=(C,p)=>typeof p==='string'?(C.act[p]?[C.act[p].x,C.act[p].z]:(C.set&&C.set.marks&&C.set.marks[p])||[0,0]):p;
// a beat: everything it names starts now
function cut3Beat(C){C.i++;C.bt=0;const b=C.beats[C.i];if(!b){cut3End(false);return;}C.b=b;
  if(b.set){cut3Set(C,b.set);if(b.clear)C.act={};}
  if(b.cast)for(const [id,a] of Object.entries(b.cast))cut3Actor(C,id,a);
  if(b.gone)for(const id of [].concat(b.gone))delete C.act[id];
  if(b.at)for(const [id,p] of Object.entries(b.at)){const a=C.act[id]||cut3Actor(C,id,{});a.x=p[0];a.z=p[1];if(p[2])a.dir=p[2];a.dd=null;a.path=null;a.clip='idle';a.vis=true;}
  if(b.dir)for(const [id,d] of Object.entries(b.dir)){const a=C.act[id];if(a){a.dir=d;if(!a.path)a.clip='idle';}}
  if(b.enter)for(const [id,p] of Object.entries(b.enter)){const a=C.act[id]||cut3Actor(C,id,{});a.x=p[0];a.z=p[1];if(p[2])a.dir=p[2];a.dd=null;a.path=null;a.clip='idle';a.vis=true;a.alpha=0;cut3Fade(a,1);}
  if(b.leave)for(const id of [].concat(b.leave))if(C.act[id])cut3Fade(C.act[id],0);
  if(b.rise)for(const [id,p] of Object.entries(b.rise)){const a=C.act[id]||cut3Actor(C,id,{});a.x=p[0];a.z=p[1];if(p[2])a.dir=p[2];a.dd=null;a.path=null;a.clip='idle';a.vis=true;a.rise={t:0,T:.7,up:1};}
  if(b.sink)for(const id of [].concat(b.sink))if(C.act[id])C.act[id].rise={t:0,T:.6,up:0};
  if(b.exit)for(const [id,k] of Object.entries(b.exit))if(C.act[id])C.act[id].exit=k;
  if(b.walk)for(const [id,p] of Object.entries(b.walk)){const a=C.act[id];if(!a)continue;a.path=(Array.isArray(p[0])?p:[p]).map(q=>q.slice());a.sp=(b.sp&&(typeof b.sp==='number'?b.sp:b.sp[id]))||1.6;a.face=b.face&&b.face[id]||null;cut3Pose(a,null,1);}
  if(b.pose)for(const [id,p] of Object.entries(b.pose))if(C.act[id])cut3Pose(C.act[id],p);
  if(b.take)for(const [id,h] of Object.entries(b.take)){const a=C.act[id];if(a){cut3Pose(a,h.need||'hold');a.hold=null;a.tk={t:0,h};}}
  if(b.put)for(const id of [].concat(b.put)){const a=C.act[id];if(a&&a.hold)a.tk={t:0,h:null};}
  if(b.hold)for(const [id,p] of Object.entries(b.hold))if(C.act[id])C.act[id].hold=p||null;
  if(b.skin)for(const [id,p] of Object.entries(b.skin))if(C.act[id])C.act[id].skin=p||null;
  if(b.emo)for(const [id,k] of Object.entries(b.emo))if(C.act[id])C.act[id].emo=k?{k,t:0}:null;
  if(b.cam)cut3Cam(C,b.cam);
  if(b.wide!==undefined)cut3Wide(C,b);
  if(b.card!==undefined){cut3Card(C,b);cut3Cut(C);}
  if(b.light)cut3Light(C,b.light,b.lt);
  if(b.wx!==undefined)C.wx=b.wx;
  if(b.mus!==undefined)cut3Mus(C,b.mus,b.mt);
  if(b.sfx)for(const s of (Array.isArray(b.sfx)?b.sfx:[b.sfx]))cut3Sfx(C,s);
  if(b.shake&&!cut3Less('lessMotion'))C.shake=Math.max(C.shake,b.shake);
  if(b.flash){const l=cut3Less('lessFlash');C.flash=l&&b.flash!=='#000'?0:(b.ft||.12);C.flashC=b.flash;if(C.flash>0)cut3Cut(C);}
  if(b.fade){C.fade.to=b.fade[0];C.fade.r=1/Math.max(.01,b.fade[1]||.6);if(!b.fade[1])C.fade.v=b.fade[0];}
  if(b.fx)for(const f of [].concat(b.fx))C.fx.push(Object.assign({t:0},f));
  if(b.off)for(const k of [].concat(b.off))C.fx=C.fx.filter(f=>f.key!==k);
  if(b.title!==undefined)cut3Title(C,b.title);
  if(b.pre)C.pre=[].concat(b.pre);
  if(b.run)b.run(C);
  if(CUT3.cur!==C||C.b!==b)return;
  if(b.say)cut3Line(C,b.say);else if(b.ask)cut3Ask(C,b.ask);else if(!b.keep&&C.say)cut3Hush(C);}
function cut3Cam(C,q){C.still=q.up===0;const p=cut3Tall(),x=p&&q.xp!==undefined?q.xp:q.x,z=p&&q.zp!==undefined?q.zp:q.z,k=p&&q.kp?q.kp:q.k;
  const to={x:x===undefined?q.on?0:C.cam.x:x,z:z===undefined?q.on?0:C.cam.z:z,on:q.on||null,k:cut3Snap(k===undefined?C.cam.k:k,C)};let T=q.t===undefined?1.4:q.t;C.fol=q.on?{on:q.on,x:to.x,z:to.z}:null;
  if(!T){cut3Cut(C);Object.assign(C.cam,cut3To(C,to),{k:to.k});C.shot=null;C.upCut=1;C.upT=C.upTo=0;return;}C.shot={a:Object.assign({},C.cam),b:to,t:0,T,e:cut3E[q.e||'soft']||cut3E.io};}
// where a shot is going: a spot, or (on:'you', with x and z counted from them) somebody who is walking. Once there, the camera goes on with them (C.fol)
const cut3To=(C,q)=>{const a=q.on&&C.act[q.on];return a?{x:a.x+q.x,z:a.z+q.z}:{x:q.x,z:q.z};};
const CUT3_HR={dusk:18.3,late:18.9,night:19.55,dark:21,day:12,noon:12,gold:17.2,dawn:6.1,morn:8};   // the real place has the real hour's light: a light is a time of day there
// the hour a scene asks for, from the hour it is: on, never back (only out of the night into the morning that follows it)
const cut3Ahead=(h,to)=>to>=h||to<9&&h>=17?to:h;
function cut3Light(C,l,T){if(typeof l==='string')C.ltn=l;if(C.real){const h=typeof l==='string'&&CUT3_HR[l]?cut3Ahead(S.hour,CUT3_HR[l]):null;if(h)C.hr=T?{a:S.hour,b:h,t:0,T}:(S.hour=h,null);return;}C.lightA=C.light.slice();C.lightB=cut3LightOf(l);C.lightT=0;C.lightD=T||0;if(!T)C.light=C.lightB.slice();}
// the pull-back: the set shrinks away under the camera while the painted wide shot, found behind the same spot, comes up through it
function cut3Wide(C,b){if(b.wide){const W=CUT3.wides[b.wide];if(!W)throw new Error('no wide '+b.wide);cut3WideMake(W);W.used=1;const v=cut3Tall()&&W.tall||W.rest;
    C.wide={W,n:b.wide,dir:1,t:0,T:b.t||0,from:b.from||[0,0],k0:C.cam.k,v:Object.assign({},v,{z:cut3SnapW(v.z,W)}),w:b.w||{},pan:null};if(!b.t)C.wide.t=C.wide.T=1e-6;}
  else if(C.wide){if(b.t)Object.assign(C.wide,{dir:-1,t:0,T:b.t,from:b.from||C.wide.from});else{C.wide=null;}}}
// a painting may be made a piece at a time (make is a generator): a scene asks for the next one early ({pre:name}) and it is painted in the
// gaps between frames; whatever is still missing when it is wanted is finished then, under the black
// `pics`: the painting is files, spr/v3/cut/<name>.png (tools/art2x/reset/cutpic.py draws them). They are fetched when the scene that shows them begins; if one is
// wanted before it has come, the scene's clock waits under the black (cut3Wait)
const CUT3_IM={};
function cut3Im(n){let im=CUT3_IM[n];if(!im){const src='spr/v3/cut/'+n+'.png';im=CUT3_IM[n]=new Image();im.onerror=()=>{if(typeof PACK!=='undefined'&&PACK[src]&&im.src!==PACK[src]){im.src=PACK[src];return;}im.bad=1;console.warn('no art: '+src);};im.src=src+'?b='+BUILD_ID;}return im;}
const cut3Got=W=>!W.pics||W.pics.map(cut3Im).every(im=>im.complete&&im.naturalWidth||im.bad);
function cut3Fetch(L){for(const b of L){for(const n of [b.card,b.wide].concat(b.pre||[]))if(n&&CUT3.wides[n])cut3Got(CUT3.wides[n]);if(b.ask)for(const a of b.ask)if(a[1])cut3Fetch(a[1]);}}
const cut3Wait=(C,dt)=>{if(C.act.tuck&&!tuck3Has()&&(C.lateM||0)<8){C.lateM=(C.lateM||0)+dt;return true;}const w=C.wide,D=CUT3.sets[C.setN],u=D&&D.wide&&!C.real&&CUT3.wides[D.wide];   // (a set that lies on a painted picture waits for it the same way: D.wide)
  if(u&&!u.J&&(C.late||0)<8&&!cut3WideMake(u,3)){C.late=(C.late||0)+dt;return true;}if(!w||w.W.J||w.W.full)return false;if(cut3WideMake(w.W,3)){cut3Paint();return false;}w.late=(w.late||0)+dt;if(w.late>8){w.W.L=[];return false;}return true;};
function cut3WideMake(W,ms){if(W.L)return cut3Ready(W,ms);if(!cut3Got(W))return false;if(!W.g){const q=W.make();if(Array.isArray(q)){W.L=q;return cut3Ready(W,ms);}W.g=q;}const t0=performance.now();for(;;){const n=W.g.next();if(n.done){W.L=n.value;W.g=null;return cut3Ready(W,ms);}if(typeof ms==='number'&&performance.now()-t0>ms)return false;}}
// a wide shot's (or a close-up's) own slow move while it holds: {pan:{x,y,z,t,e}}
function cut3Card(C,b){if(!b.card){C.wide=null;return;}cut3Wide(C,{wide:b.card,t:0,w:b.w});}
function cut3PanTo(C,q){const w=C.wide;if(!w)return;const b=Object.assign({},w.v,cut3Tall()&&q.p?q.p:q);b.z=cut3SnapW(b.z,w.W);w.pan={a:Object.assign({},w.v,{z:cut3SnapW(w.v.z,w.W)}),b,t:0,T:q.t||3,e:cut3E[q.e||'soft']};}
function cut3Title(C,t){const U=CUT3.ui;if(!t){C.title.to=0;return;}U.title.innerHTML=t;C.title.to=1;}

// ---------------------------------------------------------------- the words
function cut3Line(C,s){const U=CUT3.ui,[who,text,face]=s;C.say={who,full:cut3Fill(text),n:0,done:false,wt:0};C.ask=null;U.ans.innerHTML='';U.ans.style.display='none';U.tx.style.display='';
  C.say.plain=C.say.full.replace(/<[^>]+>/g,'');U.tx.textContent='';const n=npcs.find(q=>q.def.id===who);
  U.nm.textContent=who==='you'?cut3Name():CUT3.names&&CUT3.names[who]||(n?n.def.name:'');U.nm.style.display=U.nm.textContent?'':'none';
  cut3Face(C,who,face||'neutral');const a=C.act[who];U.say.classList.toggle('rt',!!a&&!C.wide&&cut3Scr(C,a.x,a.z)[0]>C.frame.W*.56);
  U.say.classList.add('on');U.go.style.visibility='hidden';cut3Place();}
// ---- the new chat portraits (spr/v3/portraits/<id>.png: six faces side by side, 128 by 200 each, the ground clear; <id>_night and <id>_mourning the same).
// They have no frame: they stand on the box's top edge, at its left end. One picture pixel is a whole number of the screen's own pixels, on every screen.
// Who has one: spr/v3/portraits/index.json, {"mae":["night","mourning"]}; everybody else keeps the framed picture of the old set. talk3.js uses the same functions
// (<id>_mourning_night is black by night, where there is one. The six: neutral, warm, laughing, worried, afraid, cold)
// The seventh, when something else speaks out of them ('wrong', OWNER_QUEUE 170, 177), is a picture of its own, <id>_wrong.png: by day, at the funeral, by night, at the funeral by night,
// made from their own neutral face (tools/art2x/reset/curse.py). Grown people only; who has none shows the cold one
const PORT3={w:128,h:200,who:{},im:{},face:{neutral:0,think:0,happy:1,love:1,smug:1,laugh:2,sad:3,cry:3,surprised:4,scared:4,angry:5,wrong:5}};
if(V3.on){fetch('spr/v3/portraits/index.json?b='+BUILD_ID).then(r=>r.ok?r.json():{}).then(d=>{for(const k in d)PORT3.who[k]=Object.fromEntries(d[k].map(q=>[q,1]));}).catch(()=>{});
  // behind them it goes dark, so that a post or somebody's hand can't seem to be theirs; and the box's upper edge has a light line, for a dark hem to stand on
  const c=document.createElement('style');c.textContent='.port3b{position:fixed;display:none;pointer-events:none;background:radial-gradient(50% 66% at 50% 80%,rgba(8,6,10,.88) 52%,rgba(8,6,10,.6) 74%,rgba(8,6,10,0) 100%)}#cut3Say.pt::before,#tk3.pt::before{content:"";position:absolute;pointer-events:none;height:2px;background:#f4d08c}#cut3Say.pt::before{left:-5px;right:-5px;top:-7px}#tk3.pt::before{left:-2px;right:-2px;top:-4px}#tk3{overflow:visible}';document.head.appendChild(c);}
function port3Im(id,k){const n=id+(k?'_'+k:'');let im=PORT3.im[n];if(!im){const src='spr/v3/portraits/'+n+'.png';im=PORT3.im[n]=new Image();im.onerror=()=>{if(typeof PACK!=='undefined'&&PACK[src]&&im.src!==PACK[src]){im.src=PACK[src];return;}im.bad=1;console.warn('no art: '+src);};im.src=src+'?b='+BUILD_ID;}return im;}
// Ruth has her ribbon in once Agnes has tied it (chapter 12: the flag is set at that line of ch12_37_ruth; whoever is past the night of the names has it too): <id>_bow and <id>_bow_night
function port3Bow(id){if(id!=='ruth'||typeof cp3S!=='function')return false;try{const s=cp3S();return !!(s.f.ruth_bow||s.done.ch12_names);}catch(e){return false;}}
// what they wear for it: black while their own walking figure is in black; else by night, out of doors, the night's sheet
function port3Kind(id){const C=CUT3.cur;let blk=false,dk=false;if(C){const a=C.act[id]||C.def.cast&&C.def.cast[id];blk=!!a&&a.skin==='black';dk=C.real?!S.room&&isNight():/^(night|dark)$/.test(C.ltn||'');}
  else{try{blk=typeof st3Black1==='function'&&st3Black1()&&st3Mourn.concat(st3Wakers).some(q=>q[0]===id);}catch(e){}dk=!S.room&&isNight();}return blk?dk?'mourning_night':'mourning':dk?'night':'';}
function port3Size(box){const d=devicePixelRatio||1,su=parseFloat(getComputedStyle(box).zoom)||1;let n=Math.max(1,Math.round(su*d));while(n>1&&(PORT3.h*n/d>innerHeight*.42||PORT3.w*n/d>innerWidth*.42))n--;return {n,d,su,w:PORT3.w*n/d,h:PORT3.h*n/d};}
function port3At(cv,box){if(cv.style.display==='none')return;const q=port3Size(box),b=box.getBoundingClientRect(),R=v=>Math.round(v*q.d)/q.d;if(!b.width)return;cv.style.width=q.w+'px';cv.style.height=q.h+'px';cv.style.left=R(b.left)+'px';const y=R(b.top-(box.id==='tk3'?4:7)*q.su-q.h),k=cv.bk.style;cv.style.top=y+'px';k.width=q.w*1.5+'px';k.height=q.h*1.1+'px';k.left=R(b.left)-q.w*.25+'px';k.top=y-q.h*.1+'px';}
function port3New(into,box,z){const cv=document.createElement('canvas');cv.width=PORT3.w;cv.height=PORT3.h;cv.className='port3';cv.style.cssText='position:fixed;display:none;pointer-events:none;image-rendering:pixelated;z-index:'+z;into.insertBefore(cv,box);const bk=cv.bk=document.createElement('div');bk.className='port3b';bk.style.zIndex=z;into.insertBefore(bk,cv);cv.box=box;const at=()=>port3At(cv,box);addEventListener('resize',at);if(typeof ResizeObserver!=='undefined')new ResizeObserver(at).observe(box);return cv;}
function port3Hide(cv){if(cv){cv.style.display=cv.bk.style.display='none';cv.port='';cv.box.classList.remove('pt');}}
function port3Show(cv,box,id,expr){const q=PORT3.who[id];if(!q||expr==='none'){port3Hide(cv);return false;}if(q.wrong)port3Im(id,'wrong');   // (there before it's wanted: it must not come late)
  const k0=port3Kind(id),w=expr==='wrong'&&q.wrong&&!port3Im(id,'wrong').bad,k=w?'wrong':(port3Bow(id)&&!/^mourning/.test(k0)?[k0?'bow_'+k0:'bow','bow',k0]:k0==='mourning_night'?[k0,'mourning','night']:[k0]).find(n=>q[n])||'',im=port3Im(id,k),f=w?['','mourning','night','mourning_night'].indexOf(k0):PORT3.face[expr]||0,key=[id,k,f].join();if(im.bad){port3Hide(cv);return false;}
  cv.port=key;const draw=()=>{if(cv.port!==key)return;const g=cv.getContext('2d');g.imageSmoothingEnabled=false;g.clearRect(0,0,PORT3.w,PORT3.h);g.drawImage(im,f*PORT3.w,0,PORT3.w,PORT3.h,0,0,PORT3.w,PORT3.h);};
  if(im.complete&&(im.naturalWidth||im.width))draw();else{cv.getContext('2d').clearRect(0,0,PORT3.w,PORT3.h);im.addEventListener('load',draw,{once:true});}cv.style.display=cv.bk.style.display='block';box.classList.add('pt');port3At(cv,box);return true;}
function cut3Face(C,who,expr){if(port3Show(CUT3.ui.bust,CUT3.ui.say,who,expr)){CUT3.ui.say.classList.add('none');return;}
  const U=CUT3.ui,g=U.face.getContext('2d');g.imageSmoothingEnabled=false;g.clearRect(0,0,128,128);let ok=false;
  if(who!=='you'&&expr!=='none'&&PORTHD.ready&&PORTHD.row[who]!==undefined){const im=PORTHD.imgs[C.def.port||'day']||PORTHD.imgs.day,e=Math.max(0,PORTRAITS_HD.expr.indexOf(expr)),w=PORTRAITS_HD.pw,h=PORTRAITS_HD.ph;if(im){g.drawImage(im,e*w,PORTHD.row[who]*h,w,h,0,0,128,128);ok=true;}}
  U.say.classList.toggle('none',!ok);U.say.classList.toggle('dusk',C.def.look==='dusk');U.say.classList.toggle('grey',C.def.look==='grey');}
function cut3Hush(C){port3Hide(CUT3.ui.bust);C.say=null;C.ask=null;CUT3.ui.say.classList.remove('on');}
function cut3Ask(C,L){const U=CUT3.ui;port3Hide(U.bust);C.ask=L;C.sel=0;C.say=null;C.askT=0;U.say.classList.add('on','none');U.say.classList.remove('rt');U.nm.style.display='none';U.tx.style.display='none';U.go.style.visibility='hidden';U.ans.style.display='';U.ans.innerHTML='';
  L.forEach((a,i)=>{const b=document.createElement('button');b.type='button';b.textContent=cut3Fill(a[0]);b.addEventListener('click',()=>cut3Answer(i));b.addEventListener('pointerenter',()=>{C.sel=i;cut3AskSel(C);});U.ans.appendChild(b);});
  cut3AskSel(C);cut3Place();}
function cut3AskSel(C){[...CUT3.ui.ans.children].forEach((b,i)=>b.classList.toggle('on',i===C.sel));}
function cut3Answer(i){const C=CUT3.cur;if(!C||!C.ask||C.paused)return;const a=C.ask[i];cut3Sfx(C,'page');cut3Hush(C);C.beats.splice(C.i+1,0,...(a[1]||[]));cut3Beat(C);}
// on: finish the line, then the next beat. A tap while something is only moving hurries nothing: the moves are the scene
function cut3Next(){const C=CUT3.cur;if(!C||C.phase!=='play'||C.paused)return;if(C.ask){if(C.askT>.25)cut3Answer(C.sel);return;}
  if(!C.say)return;if(!C.say.done){C.say.n=1e4;return;}if(C.say.wt>.12&&cut3Free(C))cut3Beat(C);else C.say.go=true;}
function cut3Place(){const C=CUT3.cur,U=CUT3.ui;if(!C)return;const su=parseFloat(getComputedStyle(U.say).zoom)||1,q=innerHeight/VH,F=C.frame;let top;
  const h=U.say.offsetHeight||130;if(cut3Tall()){top=(F.Y+F.H)*q/su+16;top=Math.min(top,innerHeight/su-h-14);}else top=innerHeight/su-h-Math.max(10,F.Y*q/su*.45);U.say.style.top=Math.round(top)+'px';C.boxY=top*su/q-F.Y;port3At(U.bust,U.say);}
// while somebody talks, the picture goes up until they stand on the words and not behind them: the speaker and whoever they stand with. Never so far
// that a head goes out of the top. (On a phone held upright the words are under the picture, and it stays where it is.)
function cut3Folk(C){const F=C.frame,k=C.cam.k,L=[],m=F.H*cut3Mid(),cx=cut3Look(C)[0];for(const a of Object.values(C.act)){if(!a.vis||a.draw||!SPR[a.s])continue;const own=(a.s===a.id||/^k\d$/.test(a.id))?cut3Person(a.s):null,X=F.W/2+(a.x-cx)*PPM*k,Y=m+(a.z-C.cam.z)*PPM*k-a.lift*k,h=(own&&own.h||48)*k;if(X>0&&X<F.W&&Y>0&&Y-h<F.H)L.push({a,X,Y,top:Y-h});}return L;}
function cut3Lift(C,dt){if(C.wide){C.up=C.upTo=C.upT=0;return;}
  if((C.say||C.ask)&&C.boxY!==undefined){C.upT=2.2;const k=C.cam.k,L=cut3Folk(C),me=C.say&&L.find(q=>q.a.id===C.say.who),you=L.find(q=>q.a.id==='you'),fit=q=>{let f=-1e9,h=1e9;for(const p of q){f=Math.max(f,p.Y);h=Math.min(h,p.top);}return q.length?Math.max(0,Math.min(f+5*k-C.boxY,h-17*k)):0;};
    C.upTo=C.still&&!cut3Tall()?0:Math.max(fit(me?L.filter(p=>Math.abs(p.X-me.X)<150*k&&Math.abs(p.Y-me.Y)<56*k):L),me?fit([me]):0,me&&you?fit([me,you]):0)/(PPM*k);}
  else if((C.upT-=dt)<=0)C.upTo=0;
  if(C.upCut){C.up=C.upTo;C.upCut=0;}else{C.up+=(C.upTo-C.up)*(1-Math.exp(-dt*4.5));if(Math.abs(C.upTo-C.up)<.012)C.up=C.upTo;}}

// ---------------------------------------------------------------- time
const cut3Free=C=>{const w=C.b&&C.b.wait;if(w===undefined)return true;for(const q of Array.isArray(w)?w:[w]){if(typeof q==='number'){if(C.bt<q)return false;}
    else if(q==='walk'){for(const a of Object.values(C.act))if(a.path&&!a.own)return false;}else if(q==='cam'){if(C.shot)return false;}else if(q==='wide'){if(C.wide&&(C.wide.t<C.wide.T||C.wide.pan))return false;}
    else if(q==='fade'){if(C.fade.v!==C.fade.to)return false;}else if(typeof q==='function'&&!q(C))return false;}return true;};
function cut3Tick(dt){const C=CUT3.cur;if(!C)return;try{cut3Pad(C,dt);if(CUT3.cur!==C)return;const U=CUT3.ui;
    C.ctlT-=dt;U.ctl.classList.toggle('show',C.ctlT>0);if(!((C.ctlN=(C.ctlN||0)+1)&7)||C.ctlN===1)cut3CtlAt();if(!C.paused){dt*=CUT3.speed;cut3Step(C,dt);}if(CUT3.cur===C)cut3Paint();}
  catch(e){CUT3.errs++;try{console.error('cut3 '+C.id,e);}catch(_){}if(CUT3.cur===C)cut3Close(C,true);}}   // (a broken scene never leaves the player stuck in it)
function cut3Step(C,dt){cut3Step1(C,dt);if(CUT3.cur!==C)return;for(const a of Object.values(C.act))cut3Round(a,dt);if(C.phase!=='in'){if(C.upCut)cut3Lift(C,0);cut3Eye(C,dt);}}
function cut3Step1(C,dt){if(cut3Wait(C,dt))return;C.t+=dt;C.pt+=dt;if(C.pre&&C.pre.length&&C.phase==='play'){const W=CUT3.wides[C.pre[0]];if(!W||cut3WideMake(W,3))C.pre.shift();}const f=C.fade;f.v=f.v<f.to?Math.min(f.to,f.v+dt*f.r):Math.max(f.to,f.v-dt*f.r);
  const want=C.phase==='out'?0:1;C.bars+=cut3Cl(want-C.bars,-dt*2.2,dt*2.2);
  if(C.phase==='in'){f.to=1;if(f.v>=1)cut3Open(C);return;}
  if(C.phase==='out'){if(f.v>=1)cut3Close(C,C.skipped);return;}
  C.bt+=dt;
  if(C.shot){const s=C.shot;s.t+=dt;const u=s.e(cut3Cl(s.t/s.T,0,1)),b=cut3To(C,s.b);C.cam.x=s.a.x+(b.x-s.a.x)*u;C.cam.z=s.a.z+(b.z-s.a.z)*u;C.cam.k=s.a.k*Math.pow(s.b.k/s.a.k,u);if(s.t>=s.T){C.cam.k=s.b.k;C.shot=null;}}
  if(C.wide){const w=C.wide;w.t+=dt;if(w.pan){const p=w.pan;p.t+=dt;const u=p.e(cut3Cl(p.t/p.T,0,1));for(const k of ['x','y'])w.v[k]=p.a[k]+(p.b[k]-p.a[k])*u;w.v.z=u>=1?p.b.z:p.a.z*Math.pow(p.b.z/p.a.z,u);if(p.t>=p.T)w.pan=null;}
    if(w.W.tick)w.W.tick(C,w,dt);if(w.dir<0&&w.t>=w.T)C.wide=null;}
  if(C.hr){const q=C.hr;q.t+=dt;S.hour=q.a+(q.b-q.a)*cut3Cl(q.t/q.T,0,1);if(q.t>=q.T)C.hr=null;}
  if(C.lightD){C.lightT+=dt;const u=cut3Cl(C.lightT/C.lightD,0,1);C.light=C.lightA.map((v,i)=>v+(C.lightB[i]-v)*u);if(u>=1)C.lightD=0;}
  if(C.shake>0)C.shake=Math.max(0,C.shake-dt);if(C.flash>0)C.flash-=dt;
  const T=C.title;T.v+=cut3Cl(T.to-T.v,-dt*1.1,dt*.7);
  for(const a of Object.values(C.act))cut3Move(a,dt);if(C.fol&&!C.shot)Object.assign(C.cam,cut3To(C,C.fol));
  for(const q of C.fx){q.t+=dt;if(q.tick)q.tick(q,dt,C);}C.fx=C.fx.filter(q=>!(q.life&&q.t>q.life));
  if(C.set&&C.set.tick)C.set.tick(C,dt);if(C.def.tick)C.def.tick(C,dt);
  cut3MusTick(C);cut3Lift(C,dt);
  if(C.real){const y=C.act.you;if(y){P.x=C.o.x+y.x;P.z=C.o.z+y.z;}for(const [n] of C.save.npc)n.vis=false;H.vis=false;}
  // the line types itself; then a tap, or (in a test) a moment
  if(C.say){const s=C.say;if(!s.done){const was=Math.floor(s.n);let sp=1;try{sp=SET7_TS[SET7.textSpeed]||1;}catch(e){}s.n+=dt*42*sp;if(s.n>=s.plain.length){s.n=s.plain.length;s.done=true;CUT3.ui.go.style.visibility='';}
      if(Math.floor(s.n)!==was){CUT3.ui.tx.innerHTML=typeof stgSlice==='function'?stgSlice(s.full,Math.floor(s.n)):s.plain.slice(0,Math.floor(s.n));if(Math.floor(s.n)%3===0)cut3Voice(C,s.who);}}
    else{s.wt+=dt;if((s.go||(CUT3.auto&&s.wt>CUT3.auto))&&cut3Free(C))cut3Beat(C);}}
  else if(C.ask){C.askT+=dt;if(CUT3.auto&&C.askT>CUT3.auto)cut3Answer(Math.min(CUT3.pick,C.ask.length-1));}
  else{let n=0;while(CUT3.cur===C&&C.phase==='play'&&!C.say&&!C.ask&&cut3Free(C)&&n++<60)cut3Beat(C);}}
// Nobody teleports (the owner, OWNER_QUEUE 106). Every change of place is walked: up to their pace in a third of a second and down again before the end of the
// path, on their own feet: a sheet's step covers so much ground, and the frames are counted off the ground they cover. Nobody goes faster than their drawn legs
// can (CUT3_LEGS frames a second). Whoever has to go the other way turns round first, by way of the side (cut3Round), and whoever sits gets up first (a.bend).
const CUT3_LEGS=20,CUT3_ACC=5.5,CUT3_OPP={N:'S',S:'N',E:'W',W:'E'};
const cut3Fpm=(a,d)=>{const q=(a.s===a.id||/^k\d$/.test(a.id))&&(CUT3.people||(typeof PEOPLE3!=='undefined'?PEOPLE3:{}))[a.id];return q&&cut3Has(q.s)?(d==='N'||d==='S')&&q.ns||q.fpm||10.7:a.clip==='run'?6.9:6.54;};   // frames a metre: a townsperson's, and today's player's as they walk in play
// out of a coat, a bag or a book, and away again (take: {id: thing}, put: [ids]): the hand is there first, in the person's own drawn pose, then the thing comes up into it,
// opening as it comes (a.open, 0 to 1: a thing's own `draw` may read it). Putting away is the same backwards. Six tenths of a second either way
function cut3Take(a,dt){const q=a.tk;q.t+=dt;if(q.h){if(q.t>=.3&&!a.hold)a.hold=q.h;a.open=cut3Cl((q.t-.3)/.3,0,1);if(q.t>=.6){a.tk=null;a.open=undefined;}}
  else{a.open=cut3Cl(1-q.t/.3,0,1);if(q.t>=.3)a.hold=null;if(q.t>=.6){a.tk=null;a.open=undefined;cut3Pose(a,null);}}}
function cut3Move(a,dt){a.t+=dt;if(a.tk)cut3Take(a,dt);if(a.pose){a.pose.t+=dt;if(a.pose.once&&a.pose.t>a.pose.sp*a.pose.f.length||a.pose.end&&a.pose.t>a.pose.end)a.pose=null;}if(a.emo){a.emo.t+=dt;if(a.emo.t>2.2)a.emo=null;}
  if(a.bend&&(a.bend.t+=dt)>=a.bend.T)a.bend=null;if(a.rise&&(a.rise.t+=dt)>=a.rise.T){if(!a.rise.up)a.vis=false;a.rise=null;}if(a.lf){const l=a.lf;l.t+=dt;const u=cut3Cl(l.t/l.T,0,1);a.lift=l.a+(l.b-l.a)*u;if(u>=1)a.lf=null;}
  if(a.fad){const f=a.fad;f.t+=dt;const u=cut3Cl(f.t/f.T,0,1);a.alpha=f.a+(f.b-f.a)*u;if(u>=1){a.fad=null;if(f.gone)a.vis=false;}}
  if(!a.path){a.v=0;return;}if(a.bend||a.tn){a.v=0;return;}
  let way=0,go=true;{let x=a.x,z=a.z;for(const q of a.path){way+=Math.hypot(q[0]-x,q[1]-z);x=q[0];z=q[1];}}
  if(a.exit&&way<.5&&!a.fad){cut3Fade(a,0,.28);if(typeof a.exit==='string'&&CUT3.cur)cut3Sfx(CUT3.cur,a.exit);a.exit=null;}
  {const q=a.path[0],d=cut3Dir(q[0]-a.x,q[1]-a.z);if(way>.02&&(a.v||0)<.3&&!a.draw&&a.dd&&CUT3_OPP[a.dir]===d){a.dir=d;a.clip='idle';a.v=0;return;}   // about first (cut3Round), then off
    const top=a.draw?a.sp:Math.min(a.sp,CUT3_LEGS/cut3Fpm(a,d));a.v=Math.max(.12,Math.min(top,(a.v||0)+CUT3_ACC*dt,Math.sqrt(2*CUT3_ACC*way)));}
  let left=a.v*dt;const on=(d,q)=>{a.d+=q;a.st=(a.st||0)+q*cut3Fpm(a,d);};
  while(left>0&&a.path&&go){const q=a.path[0],dx=q[0]-a.x,dz=q[1]-a.z,d=Math.hypot(dx,dz);
    if(d<=left+1e-6){a.x=q[0];a.z=q[1];on(a.dir,d);left-=d;if(q[2])a.dir=q[2];a.path.shift();if(!a.path.length){a.path=null;a.clip='idle';a.v=0;if(a.face)a.dir=a.face;if(a.then){const f=a.then;a.then=null;f(a);}go=false;}}
    else{a.x+=dx/d*left;a.z+=dz/d*left;a.dir=cut3Dir(dx,dz);a.clip=a.sp>3.2&&!cut3Person(a.id)?'run':'walk';on(a.dir,left);left=0;}}}
// right about: a tenth of a second side on (from side to side: face on). a.dd is the way they were drawn last; none after a cut (cut3Cut), where they may face any way
function cut3Round(a,dt){const w=a.dir;if(a.draw&&!a.turns||!a.dd){a.dd=w;a.tn=null;return;}
  if(a.tn){const n=a.tn;if(w!==n.mid)n.to=w;n.t-=dt;if(n.t<=0||n.to===n.mid){a.dir=n.to;a.tn=null;}else a.dir=n.mid;}
  else if(CUT3_OPP[a.dd]===w){const q=a.path&&a.path[0],mid=w==='E'||w==='W'?'S':q&&Math.abs(q[0]-a.x)>.1?(q[0]>a.x?'E':'W'):(a.x+a.ph)%2<1?'E':'W';a.tn={to:w,mid,t:.12};a.dir=mid;}
  a.dd=a.dir;}
const cut3Cut=C=>{C.cuts=(C.cuts||0)+1;for(const a of Object.values(C.act)){a.dd=null;a.tn=a.bend=null;}};
// in at a door or out of one: {t:0,T,a,b}: into the dark of it, as they step through
// (exit: {id:'latch'}: they walk to a door, and are through it as they get there. rise: {id:[x,z,dir]}: up out of a car's seat, from behind the car. sink: down into it)
const cut3Up=(a,b,T)=>{a.lf={t:0,T:T||.3,a:a.lift||0,b};};
const cut3Fade=(a,b,T)=>{a.fad={t:0,T:T||.3,a:a.alpha,b,gone:!b};};

// ---------------------------------------------------------------- the end, and a skip: the same place either way
function cut3Skip(){const C=CUT3.cur;if(!C||C.phase==='out')return;cut3End(true);}
function cut3End(sk){const C=CUT3.cur;if(!C||C.phase==='out')return;if(!sk&&C.def.cutOut&&C.phase==='play'){C.phase='out';cut3Hush(C);cut3Mus(C,'',.05);cut3Quiet(C);cut3Close(C,false);return;}if(C.phase==='in')cut3In0(C);C.phase='out';C.skipped=!!sk;C.fade.to=1;C.fade.r=1/(sk?.28:C.def.fadeOut||.6);cut3Hush(C);C.title.to=0;cut3Mus(C,'',sk?.3:1);cut3Quiet(C);}
function cut3In0(C){for(const [e] of C.save.hid)e.hidden=true;try{ui.obj.hidden=true;ui.arrow.style.display='none';}catch(e){}}
function cut3Close(C,sk){const sv=C.save,U=CUT3.ui;if(!CUT3.keepArt)for(const W of Object.values(CUT3.wides))if(W.used){W.L=W.A=W.J=null;W.used=0;}cut3Mus(C,'',.05);cut3Quiet(C);
  if(C.real){if(sv.at){const st=C.def.stay;P.x=st?C.o.x+st[0]:sv.at[0];P.z=st?C.o.z+st[1]:sv.at[1];if(st&&st[2])P.dir=st[2];}for(const [n,v] of sv.npc||[])n.vis=v;S.room=sv.room;}for(const o of sv.out)o.hide=false;for(const f of sv.undo||[])f();H.vis=sv.H;S.hour=C.real&&!C.def.past?C.hr?C.hr.b:S.hour:sv.hour;S.storm=sv.storm;view.style.transform=view.style.transformOrigin=view.style.imageRendering='';
  cine=null;S.mode=/^(play|title)$/.test(sv.mode)?sv.mode:'play';S.paused=sv.paused;cam.shake=0;flashT=0;
  for(const [e,h] of sv.hid)e.hidden=h;try{ui.toast.style.visibility='';ui.obj.hidden=sv.obj[0];ui.arrow.style.display=sv.obj[1];const T=$('tut');if(T)T.style.visibility='';}catch(e){}
  try{keysClear();joy.x=joy.y=0;}catch(e){}
  for(const D of Object.values(CUT3.sets))if(D.c&&!D.keepC)D.c=null;for(const W of Object.values(CUT3.wides))W.L=W.J=null;cut3GlFree();CUT3.skins.clear();   // the painted pictures are let go
  U.say.classList.remove('on');U.pause.classList.remove('on');U.title.style.opacity=0;U.ctl.classList.remove('show');U.bt.style.height=U.bb.style.height='0';U.cv.style.display=U.gl.style.display=U.cs.style.display=U.vg.style.display='none';U.cv.width=U.cv.height=U.cs.width=U.cs.height=U.gl.width=U.gl.height=1;
  const cut=C.def.cutOut&&!sk;CUT3.cur=null;CUT3.black=cut?0:1;U.fade.style.opacity=cut?0:1;
  const fin=[[C.done]].concat(C.after.map(a=>[null,a]));try{if(C.done)C.done(!!sk);}catch(e){try{console.error('cut3 done '+C.id,e);}catch(_){}}
  for(const [id,dn] of C.after)cut3Play(id,dn);
  // nothing came straight after: the black lifts off the game
  if(!CUT3.cur&&cut)U.r.classList.remove('on');else if(!CUT3.cur){U.r.style.pointerEvents='none';let t=performance.now();const lift=now=>{if(CUT3.cur){U.r.style.pointerEvents='';return;}CUT3.black=Math.max(0,1-Math.max(0,now-t-60)/500);U.fade.style.opacity=CUT3.black;if(CUT3.black>0)requestAnimationFrame(lift);else{U.r.classList.remove('on');U.r.style.pointerEvents='';}};requestAnimationFrame(lift);}}

// ---------------------------------------------------------------- drawing
const CUT3_B={};   // the working canvases: the stage at the game's own pixels, and its light
function cut3Buf(n,w,h){let c=CUT3_B[n];if(!c){c=CUT3_B[n]=document.createElement('canvas');c.g=c.getContext('2d');}if(c.width<w||c.height<h){c.width=Math.max(c.width,w);c.height=Math.max(c.height,h);}c.g.setTransform(1,0,0,1,0,0);c.g.globalAlpha=1;c.g.globalCompositeOperation='source-over';c.g.imageSmoothingEnabled=false;return c;}
// where a spot on the set is in the frame, in game pixels
function cut3Scr(C,x,z){const F=C.frame,k=C.cam.k,c=cut3Look(C);return [F.W/2+(x-c[0])*PPM*k,F.H*cut3Mid()+(z-c[1])*PPM*k];}
// what the camera looks at, in paces: its own spot, and as far up as the words need, but never past the edge of the set
function cut3Look(C){const D=C.set,c=C.cam;let x=c.x,z=c.z+C.up;if(!C.real&&D&&D.c&&!D.room){const F=C.frame,s=1/c.k/PPM,m=cut3Mid(),w=D.c.width/PPM,h=D.c.height/PPM,q=1/PPM,l=F.W/2*s+q,a=F.H*m*s+q,b=F.H*(1-m)*s+q;
    x=w<2*l?D.x0+w/2:cut3Cl(x,D.x0+l,D.x0+w-l);z=h<a+b?D.z0+h/2+(a-b)/2:cut3Cl(z,D.z0+a,D.z0+h-b);}return [x,z];}
// ---- the eye: that spot in the art's own pixels, and what the picture is shown at (C.eye: x, z; s dots to a pixel; cx, cy the frame's middle, in dots).
// Figures stand on whole pixels. A camera that glides in fractions beside somebody who walks makes them tremble by up to a pixel against the frame, 60 times a
// second. So whoever it goes along with (C.fol, C.ride, or whose pace is nearest to its own; for left and right and for up and down apart) is taken for whole: their own rounded place, and the distance to them on top, which
// changes slowly or not at all. Where the camera is slower than they are it moves only as they step: w is the share of their pace it makes, and with just that much of
// their rounding on top it stands still between two of their steps. So neither they nor the ground ever go back a pixel. The rest is moved by whole dots
function cut3Eye(C,dt){const F=C.frame=cut3Frame(),R=C.R=cut3Dots(),k=C.cam.k,s=R*k,o=C.real?C.o:null,ox=o?o.x*PPM:0,oz=o?o.z*PPM:0,L=cut3Look(C),W=[ox+L[0]*PPM,oz+L[1]*PPM];
  let e=C.eye;const cut=!e||e.cuts!==C.cuts;if(cut)e=C.eye={cuts:C.cuts,W:W.slice(),q:[0,0],w:[1,1],c:[0,0],D:null,a:[null,null],r:0};
  const mv=[W[0]-e.W[0],W[1]-e.W[1]],by=C.fol&&C.fol.on||C.ride&&!C.ride.hold&&'car',A=[null,null],dA=[1e9,1e9];
  for(const a of Object.values(C.act)){const x=ox+a.x*PPM,z=oz+a.z*PPM,p=a.e0;a.e0=[x,z];a.ev=p&&!cut?[x-p[0],z-p[1]]:[0,0];if(!a.vis)continue;const far=Math.hypot(x-W[0],z-W[1])/300;
    for(const i of [0,1]){const v=Math.abs(a.ev[i]);if(v<1e-3||v>24)continue;const r=Math.min(4,Math.abs(a.ev[i]-mv[i])/Math.max(.05,Math.abs(mv[i]))),d=a.id===by?-9:r+far-(a===e.a[i]?.6:0)-(a.id==='you'&&r<.35?.5:0);if(d<dA[i]){dA[i]=d;A[i]=a;}}}
  const moves=Math.abs(mv[0])+Math.abs(mv[1])>1e-4;
  if(moves)for(const i of [0,1]){const a=A[i];if(a){const v=a.ev[i],was=e.q[i];e.w[i]+=(cut3Cl(mv[i]/v,0,1)-e.w[i])*Math.min(1,dt*50);e.q[i]=e.w[i]*(Math.round(a.e0[i])-a.e0[i]);if(a!==e.a[i]){if(e.a[i])e.c[i]+=was-e.q[i];e.a[i]=a;}}e.c[i]*=Math.exp(-dt*6);}
  // somebody else going much the same way: drawn a whole number of pixels from the first, so that the two do not tremble against each other
  for(const a of Object.values(C.act)){const q=a.wi||(a.wi=[null,null]),r=[0,0];for(const i of [0,1]){const b=A[i],v=b&&b.ev[i];if(!moves||!b||a===b||!a.vis||e.w[i]<.5||Math.abs(v)<1e-3||Math.abs(a.ev[i]-v)>.5*Math.abs(v)){q[i]=null;continue;}
      const d=a.e0[i]-b.e0[i];if(q[i]===null||Math.abs(d-q[i])>=.8)q[i]=Math.round(d);r[i]=(Math.round(b.e0[i])+q[i]-a.e0[i])/PPM;}a.rx=r[0];a.rz=r[1];}
  e.W=W;const E=[W[0]+e.q[0]+e.c[0],W[1]+e.q[1]+e.c[1]];
  // at rest and in a glide by whole dots, no dot to and fro; while the zoom moves the picture is shrunk smoothly anyway (cut3Soft), and may lie anywhere.
  // The real place at zoom 1 is drawn just as wide as the screen: there it goes left and right by whole pixels, as it does in play
  e.soft=!cut3Whole(s);e.s=e.soft?s:Math.round(s);e.k=k;
  const U=[o&&VW*(k-1)*e.s<4*e.s?e.s:1,1],D=[E[0]*e.s,E[1]*e.s];
  if(e.soft){e.x=E[0];e.z=E[1];e.D=null;}
  else{if(e.D&&e.r===e.s)e.D=e.D.map((d,i)=>{const n=d+Math.round((D[i]-e.d[i])/U[i])*U[i];return Math.abs(n-D[i])<.62*U[i]?n:Math.round(D[i]/U[i])*U[i];});else e.D=D.map((v,i)=>Math.round(v/U[i])*U[i]);e.d=D;e.r=e.s;e.x=e.D[0]/e.s;e.z=e.D[1]/e.s;}
  e.cx=Math.round(F.W/2*R);e.cy=Math.round(F.H*cut3Mid()*R);
  // the real place: the game's own picture is taken round a whole pixel, and laid where that belongs. e.view: its left, top and right edge on the screen, in dots
  if(o){const sh=cut3Shk(C),mid=F.Y+F.H*cut3Mid(),row=Math.round(VH*.56),px=Math.round(e.x),pz=Math.round(e.z+row-mid),wide=innerWidth*(devicePixelRatio||1);
    let x=e.cx+sh[0]-(e.x-px+(VW>>1))*e.s,y=Math.round(F.Y*R)+e.cy+sh[1]-(e.z-pz+row)*e.s;x=Math.min(0,Math.max(Math.min(0,wide-VW*e.s),x));e.view=[x,y,x+VW*e.s];
    if(cine&&cine.cam){cine.cam.x=px/PPM;cine.cam.z=pz/PPM;camT.x=cine.cam.x;camT.z=cine.cam.z;}}}   // (at once: the game's own camera drifts to its mark, and a cut has to be a cut)
function cut3Paint(){const C=CUT3.cur;if(!C)return;const U=CUT3.ui,F=C.frame=cut3Frame(),q=innerHeight/VH;
  if(C.vw!==VW||C.vh!==VH){C.vw=VW;C.vh=VH;if(C.say||C.ask)cut3Place();}
  const b=C.wide&&C.wide.W.full?0:cut3E.io(C.bars);U.bt.style.height=Math.ceil(F.Y*q*b)+'px';U.bb.style.height=Math.ceil((VH-F.Y-F.H)*q*b)+'px';
  U.fade.style.opacity=C.flash>0&&C.phase==='play'?1:C.fade.v;U.fade.style.background=C.flash>0&&C.phase==='play'?C.flashC:'#000';
  U.title.style.opacity=C.title.v;if(C.title.v>0){const fs=cut3Tall()?Math.round(innerWidth*.13):Math.round(innerHeight*.13);U.title.style.fontSize=fs+'px';U.title.style.top=Math.round((F.Y+F.H*(cut3Tall()?.16:.13))*q)+'px';}
  if(C.phase==='in'||!C.light)return;   // (skipped before the stage was even set)
  if(!C.eye||C.eye.cuts!==C.cuts||C.R!==cut3Dots())cut3Eye(C,0);
  // a set is drawn at the game's own size into a canvas the page enlarges, dot for dot. On the big canvas (drawn at the screen's own dots) are the paintings, a set
  // that lies on one, and everything while a zoom moves
  const pure=!C.wide,E=C.eye,on=C.set&&C.set.wide&&!C.real&&CUT3.wides[C.set.wide],sty=(e,v)=>{if(e.style.display!==v)e.style.display=v;};let big=!pure||on||E.soft;CUT3.glOn=false;
  const mz=big&&(pure?E.soft:C.wide.soft),nw=performance.now();if(mz&&CUT3.mz&&!CUT3.manual&&!CUT3.slow&&!cut3Gl()){CUT3.lag=nw-CUT3.mz>36?(CUT3.lag||0)+1:0;if(CUT3.lag>=5)CUT3.slow=1;}
  if(mz&&CUT3.mz&&!CUT3.manual&&!CUT3.glAny&&cut3Gl()){CUT3.glLag=nw-CUT3.mz>50?(CUT3.glLag||0)+1:0;if(CUT3.glLag>=5)CUT3.glm=false;}CUT3.mz=mz?nw:0;   // (a chip that is slower than that is none: from here on the other way)
  const css=C.real&&pure&&big&&(CUT3.slow||cut3Few()<1)&&HD.k>1&&!cut3Gl();if(css)big=false;const ir=css?'auto':'';if(C.real&&view.style.imageRendering!==ir)view.style.imageRendering=ir;   // (such a machine: the place's own canvas, enlarged by the page itself)
  sty(U.cs,pure&&!C.real&&!big?'block':'none');sty(U.cv,big?'block':'none');const rs=C.real&&pure&&big;   // (rs: cut3RealSoft paints, after the game has)
  const back=!pure&&on&&C.wide.W===on?1-cut3E.soft(cut3Turned(C.wide)):0;sty(U.vg,pure||back?'block':'none');U.vg.style.opacity=pure?1:back.toFixed(3);if(pure||back){U.vg.style.top=F.Y*q+'px';U.vg.style.height=F.H*q+'px';}
  if(C.real&&pure){const d=devicePixelRatio||1,v=E.view;view.style.transformOrigin='0 0';view.style.transform=`translate(${(v[0]/d).toFixed(4)}px,${(v[1]/d).toFixed(4)}px) scale(${(E.s/d*VW/innerWidth).toFixed(6)},${(E.s/d*VH/innerHeight).toFixed(6)})`;if(!big){sty(U.gl,'none');return;}}   // (while its zoom moves: cut3RealSoft, once the game has drawn it)
  if(pure&&!big){sty(U.gl,'none');cut3Stage(C,null,cut3Shk(C));return;}
  const R=C.R,[W,Hh]=cut3Big();if(rs)return;
  try{cut3PaintBig(C,W,Hh,pure,on,E,F,R);}finally{sty(U.gl,CUT3.glOn?'block':'none');}}
function cut3Big(){const cv=CUT3.ui.cv,R=cut3Dots(),W=Math.ceil(VW*R),H=Math.ceil(VH*R),cp=devicePixelRatio||1;if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H;}const a=W/cp+'px',b=H/cp+'px';if(cv.style.width!==a||cv.style.height!==b){cv.style.width=a;cv.style.height=b;}return [W,H];}
// how much of its dots a large screen can have of a moving picture without a chip: as many as 1920 by 1080
const cut3Few=()=>{const R=cut3Dots(),n=VW*R*VH*R;return n>2.12e6?Math.sqrt(2.0736e6/n):1;};
function cut3PaintBig(C,W,Hh,pure,on,E,F,R){const U=CUT3.ui;
  const g=U.g;g.setTransform(1,0,0,1,0,0);g.imageSmoothingEnabled=false;g.globalAlpha=1;g.fillStyle=CUT3.bare||'#050406';g.fillRect(0,0,W,Hh);   // (bare: tools/v3/scene_check.js looks for it at the edges)
  if(pure){const sh=cut3Shk(C);if(on){const V={x:on.anchor[0]+E.x,y:on.anchor[1]+E.z+(F.H/2*R-E.cy)/E.s,z:E.s/R};cut3WideDraw(C,g,{W:on,w:{},v:{}},V,V,0,sh,0);}else cut3Stage(C,g,sh);return;}
  // the pull-back: the spot that stays put goes from its place on the set to its place in the painting
  const w=C.wide,e=cut3E.soft(cut3Turned(w)),V=w.v,pn=w.pan,an=w.W.anchor||[w.W.w/2,w.W.h/2];if(e>=1){cut3WideDraw(C,g,w,pn?pn.a:V,pn?pn.b:V,pn?pn.e(cut3Cl(pn.t/pn.T,0,1)):0,cut3Shk(C),e);return;}
  const x0=E.cx+((w.from[0]*PPM)-E.x)*E.s,y0=E.cy+((w.from[1]*PPM)-E.z)*E.s;cut3WideDraw(C,g,w,{x:an[0]-(x0/R-F.W/2)/w.k0,y:an[1]-(y0/R-F.H/2)/w.k0,z:w.k0},V,e,cut3Shk(C),e);}
const cut3Turned=w=>{const u=cut3Cl(w.t/w.T,0,1);return w.dir<0?1-u:u;};
function cut3Shk(C){if(!(C.shake>0))return [0,0];const s=Math.ceil(C.shake*9);return [Math.round((Math.random()*2-1)*s)*Math.round(C.R),Math.round((Math.random()*2-1)*s)*Math.round(C.R)];}
// a picture at a size between two whole steps: enlarged pixel for pixel by a whole number (half the size it will have, from three dots to a pixel up: the eye can't tell
// on the move, and it is a quarter of the work), and that brought to its size smoothly, so that no pixel crawls. draw: what puts it there, given a canvas on which one
// of its pixels is one unit. This is the way of a machine without a graphics chip; with one, cut3Gl does the same at once
function cut3Soft(G,s,x0,y0,w,h,X,Y,draw){const N=s>=3?Math.ceil(s/2-1e-6):Math.ceil(s-1e-6);w=Math.ceil(w);h=Math.ceil(h);const B=cut3Buf('soft',w*N+2,h*N+2),b=B.g;b.clearRect(0,0,w*N+2,h*N+2);b.save();b.setTransform(N,0,0,N,-x0*N,-y0*N);draw(b);b.restore();b.setTransform(1,0,0,1,0,0);
  G.imageSmoothingEnabled=true;G.imageSmoothingQuality='low';G.drawImage(B,0,0,w*N,h*N,X,Y,w*s,h*s);G.imageSmoothingEnabled=false;}
// ---- the moving picture, by the graphics chip (OWNER_QUEUE 155: "really laggy"). Every still layer lies there at its own size, once; for each frame it is only told
// where the layer is and how large. The shader takes the nearest pixel and blends over the one dot where two pixels meet: at a whole size and place that is the plain
// picture dot for dot, and between two sizes nothing crawls. No large buffer is filled, cleared or shrunk. Only what moves by itself is drawn anew and sent, at 1x
function cut3Gl(){let M=CUT3.glm;if(M)return M.lost||M.g.isContextLost()?null:M;if(M===false)return null;const c=CUT3.ui.gl;let g=null;CUT3.glm=false;
  try{g=c.getContext('webgl',{alpha:false,antialias:false,depth:false,stencil:false,failIfMajorPerformanceCaveat:!CUT3.glAny});if(!g||!(g.getShaderPrecisionFormat(g.FRAGMENT_SHADER,g.HIGH_FLOAT).precision>0))return null;
    if(!c.lst){c.lst=1;c.addEventListener('webglcontextlost',e=>{e.preventDefault();if(CUT3.glm)CUT3.glm.lost=1;if(CUT3.cur&&CUT3.glOn)cut3Paint();});c.addEventListener('webglcontextrestored',()=>{CUT3.glBack=1;});}   // (lost in the middle of a picture: painted the other way at once, and so to the scene's end)
    const sh=(k,t)=>{const o=g.createShader(k);g.shaderSource(o,t);g.compileShader(o);return o;},p=g.createProgram();
    g.attachShader(p,sh(g.VERTEX_SHADER,'attribute vec2 a;uniform vec4 q,m;uniform vec2 S;varying highp vec2 v;void main(){vec2 d=mix(q.xy,q.zw,a);v=(d-m.xy)/m.zw;gl_Position=vec4(d.x/S.x*2.-1.,1.-d.y/S.y*2.,0.,1.);}'));
    g.attachShader(p,sh(g.FRAGMENT_SHADER,'precision highp float;varying highp vec2 v;uniform sampler2D T;uniform vec2 z;uniform float k,o;void main(){vec2 p=v;if(k>0.){vec2 i=floor(p),f=p-i;p=i+clamp(f*k,0.,.5)+clamp((f-1.)*k+.5,0.,.5);}gl_FragColor=texture2D(T,p/z)*o;}'));
    g.linkProgram(p);if(!g.getProgramParameter(p,g.LINK_STATUS))return null;g.useProgram(p);const b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]),g.STATIC_DRAW);const l=g.getAttribLocation(p,'a');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);
    g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,1);g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);g.enable(g.SCISSOR_TEST);M={g,u:{},T:[]};for(const n of ['q','m','S','z','k','o'])M.u[n]=g.getUniformLocation(p,n);
    const t=document.createElement('canvas');t.width=t.height=2;t.getContext('2d').fillRect(0,0,2,2);cut3GlQuad(M,cut3GlTex(M,{},t),0,0,1,1,0,0,2,2,1,1);CUT3.glm=M;return M;}catch(e){return null;}}
function cut3GlSize(){const a=CUT3.ui.cv,c=CUT3.ui.gl;if(c.width!==a.width||c.height!==a.height){c.width=a.width;c.height=a.height;}if(c.style.width!==a.style.width||c.style.height!==a.style.height){c.style.width=a.style.width;c.style.height=a.style.height;}}
// own: what the texture belongs to. again: its picture has changed
function cut3GlTex(M,own,c,again){const g=M.g;let t=own.tx;if(t&&t.M!==M)t=null;if(t&&!again){g.bindTexture(g.TEXTURE_2D,t.t);return t;}const w=c.naturalWidth||c.width,h=c.naturalHeight||c.height;
  if(!t){t=own.tx={M,own,t:g.createTexture(),w:0,h:0};M.T.push(t);g.bindTexture(g.TEXTURE_2D,t.t);for(const [k,v] of [[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR]])g.texParameteri(g.TEXTURE_2D,k,v);}else g.bindTexture(g.TEXTURE_2D,t.t);
  if(t.w===w&&t.h===h)g.texSubImage2D(g.TEXTURE_2D,0,0,0,g.RGBA,g.UNSIGNED_BYTE,c);else g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,c);t.w=w;t.h=h;return t;}
function cut3GlBad(M){if(M.g.isContextLost())M.lost=1;else CUT3.glm=false;}
function cut3GlFree(){for(const n of ['soft','half'])if(CUT3_B[n])CUT3_B[n].width=CUT3_B[n].height=1;const M=CUT3.glm;if(!M)return;for(const t of M.T){try{M.g.deleteTexture(t.t);}catch(e){}t.own.tx=null;}M.T.length=0;}
function cut3GlStart(M,F,R){const g=M.g,c=CUT3.ui.gl;cut3GlSize();g.viewport(0,0,c.width,c.height);g.scissor(0,0,c.width,c.height);const b=CUT3.bare||'#050406';g.clearColor(parseInt(b.slice(1,3),16)/255,parseInt(b.slice(3,5),16)/255,parseInt(b.slice(5,7),16)/255,1);g.clear(g.COLOR_BUFFER_BIT);
  M.x1=Math.min(c.width,Math.ceil(F.W*R));M.y0=Math.round(F.Y*R);M.y1=M.y0+Math.round(F.H*R);g.scissor(0,c.height-M.y1,M.x1,M.y1-M.y0);}
// a picture whose first pixel lies at (x,y), kx by ky dots to a pixel, in the rows from y0 to y1; sharp: 0 for a soft one. o: how solid
function cut3GlQuad(M,t,x,y,kx,ky,x0,y0,x1,y1,o,sharp){const g=M.g,u=M.u,c=CUT3.ui.gl;x0=Math.max(x0,Math.floor(x));x1=Math.min(x1,Math.ceil(x+t.w*kx));y0=Math.max(y0,Math.floor(y));y1=Math.min(y1,Math.ceil(y+t.h*ky));if(x1<=x0||y1<=y0)return;CUT3.glDots=(CUT3.glDots||0)+(x1-x0)*(y1-y0);
  g.uniform2f(u.S,c.width,c.height);g.uniform4f(u.q,x0,y0,x1,y1);g.uniform4f(u.m,x,y,kx,ky);g.uniform2f(u.z,t.w,t.h);g.uniform1f(u.k,sharp?kx:0);g.uniform1f(u.o,o);g.drawArrays(g.TRIANGLE_STRIP,0,4);}
function cut3GlEnd(M){if(M.g.isContextLost())throw new Error('lost');CUT3.glOn=true;const U=CUT3.ui;if(CUT3.flat){U.g.setTransform(1,0,0,1,0,0);U.g.globalAlpha=1;U.g.imageSmoothingEnabled=false;U.g.drawImage(U.gl,0,0);}}   // (flat: a test that reads the picture finds it on the plain canvas)
// the real place while its zoom moves: the game has just drawn it (cine.draw)
function cut3RealSoft(C){const E=C.eye;if(CUT3.cur!==C||C.phase==='in'||C.wide||!E||!E.soft||view.style.imageRendering==='auto')return;const U=CUT3.ui,g=U.g,W=U.cv.width,H=U.cv.height,h=view.width/VW,[x,y]=E.view,x0=Math.max(0,Math.floor(-x/E.s)),y0=Math.max(0,Math.floor(-y/E.s)),w=Math.min(VW-x0,Math.ceil(W/E.s)+2),hh=Math.min(VH-y0,Math.ceil(H/E.s)+2);
  const M=cut3Gl();if(M){try{cut3GlStart(M,{W:W/C.R,H:H/C.R,Y:0},C.R);cut3GlQuad(M,cut3GlTex(M,CUT3.glV||(CUT3.glV={}),view,1),x,y,E.s/h,E.s/h,0,0,W,H,1,1);cut3GlEnd(M);if(U.gl.style.display!=='block')U.gl.style.display='block';return;}catch(e){cut3GlBad(M);}}if(U.gl.style.display!=='none')U.gl.style.display='none';
  g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.fillStyle='#050406';g.fillRect(0,0,W,H);cut3Soft(g,E.s,x0,y0,w,hh,x+x0*E.s,y+y0*E.s,b=>b.drawImage(view,x0*h,y0*h,w*h,hh*h,x0,y0,w,hh));}
// the stage, on its own canvas or (G) on the big one
function cut3Stage(C,G,sh){const F=C.frame,E=C.eye,z=E.s/C.R,bw=Math.ceil(F.W/z)+4,bh=Math.ceil(F.H/z)+4,cs=CUT3.ui.cs,B=G?cut3Buf('a',bw,bh):cs,g=B.g,D=C.set;if(!G){const mw=F.W+4,mh=F.H+4;if(cs.width<bw||cs.height<bh||cs.width>mw+8){cs.width=Math.max(mw,bw);cs.height=Math.max(mh,bh);}g.setTransform(1,0,0,1,0,0);g.imageSmoothingEnabled=false;}
  // the buffer's top left corner on the set, in game pixels
  const X0=E.x-E.cx/E.s,Y0=E.z-E.cy/E.s,ix=Math.floor(X0)-1,iy=Math.floor(Y0)-1,t=C.t;C.bx=ix;C.by=iy;C.bw=bw;C.bh=bh;
  g.fillStyle=D&&D.bg||'#0a090c';g.fillRect(0,0,bw,bh);CUT3.dry=[];const px=x=>Math.round(x*PPM)-ix,py=y=>Math.round(y*PPM)-iy;C.px=px;C.py=py;
  if(D&&D.c)g.drawImage(D.c,px(D.x0),py(D.z0));if(D&&D.under)D.under(g,C,t);
  for(const f of C.fx)if(f.ground)f.draw(g,px(f.x||0),py(f.z||0),t,C,f);
  const L=[];for(const p of C.props||[]){if(p.if&&!p.if(C))continue;const x=px(p.x);if(x<-420||x>bw+420)continue;L.push([p.z+(p.dz||0),0,p]);}
  for(const a of Object.values(C.act))if(a.vis)L.push([a.z+(a.dz||0),1,a]);for(const f of C.fx)if(f.draw&&!f.ground&&!f.over)L.push([(f.z||0)+(f.dz||0),2,f]);
  cut3Wx(g,C,bw,bh,t,ix,iy,2);L.sort((a,b)=>a[0]-b[0]);
  for(const [,k2,o] of L){if(k2===1)CUT3.dry.push(cut3Dry(px(o.x||0),py(o.z||0)));const x=px((o.x||0)+(o.rx||0)),y=py((o.z||0)+(o.rz||0));if(k2===0){if(o.draw)o.draw(g,x,y,t,C,o);else{drawSpr(o.s,x,y-(o.lift||0),o.clip,o.dir||'S',o.f||0,{ctx:g,flip:o.flip,scale:o.scale,alpha:o.alpha});if(o.n&&SPR[o.n])drawSpr(o.n,x,y-(o.lift||0),null,null,0,{ctx:g,flip:o.flip,scale:o.scale,alpha:typeof o.na==='function'?o.na(C):o.na===undefined?1:o.na});}}
    else if(k2===1)cut3Who(g,o,x,y,C);else o.draw(g,x,y,t,C,o);}
  cut3Wx(g,C,bw,bh,t,ix,iy,0);
  // the light: the hour's own, with every lamp in it
  const lit=C.light,dark=(lit[0]+lit[1]+lit[2])/3;C.night=cut3Cl((190-dark)/140,0,1);
  if(dark<253){const Q=cut3Buf('l',bw,bh),lg=Q.g;lg.fillStyle=`rgb(${lit[0]|0},${lit[1]|0},${lit[2]|0})`;lg.fillRect(0,0,bw,bh);lg.globalCompositeOperation='lighter';C.lg=lg;
    if(D&&D.glow)D.glow(C,t);for(const f of C.fx)if(f.glow)f.glow(C,t,f);for(const a of Object.values(C.act))if(a.vis&&a.hold&&a.hold.glow)a.hold.glow(C,a,t);
    lg.globalCompositeOperation='source-over';g.globalCompositeOperation='multiply';g.drawImage(Q,0,0,bw,bh,0,0,bw,bh);g.globalCompositeOperation='source-over';}
  if(D&&D.over)D.over(g,C,t);for(const f of C.fx)if(f.over)f.draw(g,px(f.x||0),py(f.z||0),t,C,f);
  cut3Wx(g,C,bw,bh,t,ix,iy,1);
  for(const a of Object.values(C.act))if(a.vis)cut3Sign(g,a,px(a.x),py(a.z)-a.lift,C);
  const ox=(ix-X0)*E.s+sh[0],oy=Math.round(F.Y*C.R)+(iy-Y0)*E.s+sh[1];
  if(G){const M=E.soft&&cut3Gl();if(M){try{cut3GlStart(M,F,C.R);cut3GlQuad(M,cut3GlTex(M,CUT3.glS||(CUT3.glS={}),B,1),ox,oy,E.s,E.s,0,M.y0,M.x1,M.y1,1,1);cut3GlEnd(M);return;}catch(e){cut3GlBad(M);}}
    cut3Soft(G,E.s,0,0,bw,bh,ox,oy,b=>b.drawImage(B,0,0,bw,bh,0,0,bw,bh));return;}
  const u=1/(devicePixelRatio||1);B.style.width=B.width+'px';B.style.height=B.height+'px';B.style.transform=`translate(${(Math.round(ox)*u).toFixed(4)}px,${(Math.round(oy)*u).toFixed(4)}px) scale(${(E.s*u).toFixed(6)})`;}
function cut3VigC(F,a){const k=F.W+'x'+F.H+a.toFixed(1);let v=CUT3.vig;if(!v||v.k!==k){const c=document.createElement('canvas');c.width=F.W>>1;c.height=F.H>>1;const g=c.getContext('2d'),r=g.createRadialGradient(c.width/2,c.height/2,Math.min(c.width,c.height)*.42,c.width/2,c.height/2,Math.max(c.width,c.height)*.72);r.addColorStop(0,'rgba(8,4,10,0)');r.addColorStop(1,`rgba(8,4,10,${a})`);g.fillStyle=r;g.fillRect(0,0,c.width,c.height);v=CUT3.vig={c,k};}return v;}
function cut3Vig(G,F,a){const v=cut3VigC(F,a);G.imageSmoothingEnabled=true;G.drawImage(v.c,0,F.Y*cut3Dots(),F.W*cut3Dots(),F.H*cut3Dots());G.imageSmoothingEnabled=false;}
// a lamp's light on the set (paces, lifted up px; r in px)
function cut3Glow(C,x,z,up,r,col,a){const g=C.lg;if(!g)return;cut3GlowPx(g,C.px(x),C.py(z)-up,r,col,a);}
function cut3GlowPx(g,X,Y,r,col,a){const q=g.createRadialGradient(X,Y,0,X,Y,r),c=col.join();q.addColorStop(0,`rgba(${c},${a})`);q.addColorStop(.45,`rgba(${c},${a*.45})`);q.addColorStop(1,`rgba(${c},0)`);g.fillStyle=q;g.fillRect(X-r,Y-r,r*2,r*2);}
const cut3Flick=t=>.94+.04*Math.sin(t*9.7)+.03*Math.sin(t*23.1+1);

// ---- the redrawn people: one line each in people3.js. PEOPLE3[id]={s: their sheet, black: the same in the mourning clothes drawn for them, fpm: walk
// frames to a metre, walk:[first frame, how many], idle:[how many, a second], the fourth a blink, seen one time in three (no idle: the walk's frame 0, held), h: how tall in px, hand:{S:[x,y],...} the
// right hand from the feet, poses:{kneel:[clip,[frames],seconds a frame],...}}. cut3Person(id,black) gives that line back with `use`, the sheet to draw
// now, or null while today's is the one (nobody has drawn them yet, or the picture isn't in). A pose nobody has drawn for them: they stand
const cut3Has=n=>{const m=n&&SPR[n],im=m&&m.clips&&IMG[m.src];return !!(im&&im.width);};
function cut3Person(id,black){const T=CUT3.people||(typeof PEOPLE3!=='undefined'?PEOPLE3:null),o=T&&T[id];if(!o||!cut3Has(o.s))return null;const b=!!black&&cut3Has(o.black);return Object.assign({},o,{use:b?o.black:o.s,black:b});}
// ---- the owner's rule (OWNER_QUEUE 87): a person's arms are the ones drawn in their own sheet, and nothing is drawn beside a hand that isn't holding it.
// So a scene ASKS: pose:{mae:'hold'} (a fist before the chest), 'raise' (the arm up), 'give' (the arm out) or 'both' (two fists before the belly, for a rope), and
// hold:{mae:CUT3_H.plate} for the thing. Whoever's sheet has the pose gets both; whoever's hasn't stands as they were, without the thing. No scene is touched when a
// pose comes in: it is one line in people3.js, `use` (pe3Use there says what is in it, and `people_t.py table <id>` writes it). From it we read, by pose and facing, in
// px from the feet: hand [x,y], the middle of the fist; hang [x,y,y2], for a lantern, a bag, a bucket: the row its wire lies on over the knuckles, and the row its top is
// in, plumb below; pair [x,y,x2,y2], both's two fists. A 1 at the end of any: that hand is on their far side. Four frames on in the same row is the hand alone. So it is
// drawn: the person, the thing, the hand alone, the wire over it; or, on the far side, the thing and then the person. (A sheet with poses and no hand of its own, where
// hand[pose][facing] may be a list, a place for each frame: the thing, then 5x5 px of the person again at the fist; facing N, the thing first)
const cut3Sheet=id=>cut3Person(id)||SPR[id==='you'?'farmer':id]||null,cut3Able=(id,p)=>{const o=p&&cut3Sheet(id);return !!(o&&o.poses&&o.poses[p]&&o.hand&&o.hand[p]);};
// where that hand is now: k 'hang' or 'pair' for those lists (where a sheet has none, its hand)
function cut3Hand(a,k){const o=a&&a.id&&cut3Sheet(a.id),h=o&&o.hand||CUT3_HAND,n=a.pose&&cut3Stg(a,o),T=n&&(k&&o&&o[k]&&o[k][n]||h[n]),q=T&&(T[a.dir]||T.S);if(q)return typeof q[0]==='number'?q:q[Math.min(q.length-1,a.pose.i||0)];return h[a.dir]||CUT3_HAND[a.dir]||CUT3_HAND.S;}
// the pose as it is this moment: on its way up or down an arm is half raised for an eighth of a second. What hangs is never raised beside the head: it is held
// further out (`lamp`), or low until somebody has drawn that
function cut3Stg(a,o){const p=a.pose,n=p.n,P=o&&o.poses;if(!P||!n)return n;const up=/raise$/.test(n);if(a.hold&&a.hold.on)return up?[n.replace('raise','lamp'),n.replace('raise','hold'),n].find(q=>P[q])||n:n;const l=up?n.replace('raise','lift'):p.from;return p.t<.13&&l&&P[l]?l:n;}
const cut3Far=(a,k)=>{const o=a.id&&cut3Sheet(a.id),h=cut3Hand(a,k);return o&&o.hang&&a.pose?h[h.length-1]===1:a.dir==='N';};   // the thing goes behind them (every y in the lists is above the feet, less than 0)
// their own fingers, over what they hold
function cut3Fingers(g,a,nm,x,y,c,d,f){if(/^(use|sup)2?$/.test(c)){if(f<4)drawSpr(nm,x,y,c,d,f+4,{ctx:g});return;}const q=cut3Hand(a);g.save();g.beginPath();g.rect(Math.round(x+q[0])-2,Math.round(y+q[1])-2,5,5);g.clip();drawSpr(nm,x,y,c,d,f,{ctx:g});g.restore();}
// the same, for something a scene draws over them by itself (the ropes at the grave)
function cut3Grasp(g,a,x,y,C){const own=cut3Person(a.id,a.skin==='black');if(own)cut3Fingers(g,a,own.use,x,y,...cut3FrmOwn(a,own,C));}
// is this pose really in their sheet (then the arms are where it puts them)? And a hand that hangs down free, for a lantern: not where they're folded in the
// drawing, or have something in them already
const cut3Posed=a=>{const o=a.pose&&cut3Sheet(a.id);if(!o)return false;const F=(o.use?SPR[o.use]:o).clips||{};return !!(o.poses&&o.poses[a.pose.n]||F[a.pose.c]);};
const CUT3_FULL=['agnes','dunn','quinn','hollis','corwin','june'],cut3Hangs=a=>!!a.id&&!CUT3_FULL.includes(a.id)&&!cut3Posed(a);
function cut3FrmOwn(a,o,C){const F=SPR[o.use].clips,w=o.walk||[1,8],n=o.idle&&F.idle?o.idle:null;let c,f;const p=a.pose,q=p&&(o.poses&&o.poses[cut3Stg(a,o)]||(F[p.c]?[p.c,p.f,p.sp]:null));
  if(q&&F[q[0]]){c=q[0];const L=q[1],j=Math.floor(p.t/(q[2]||.2)),i=p.once||p.n==='kneel'||p.n==='head'?Math.min(L.length-1,j):j%L.length;f=L[i];p.i=i;}
  else if((a.clip==='walk'||a.clip==='run')&&F.walk){c='walk';f=w[0]+Math.floor(a.st||0)%w[1];}
  else if(n){c='idle';const i=Math.floor(a.t*n[1]+a.ph);f=i%n[0];if(n[0]===4&&f===3&&Math.floor(i/4)%3)f=0;}else{c='walk';f=0;}
  const k=F[c]||F.walk,d=k[a.dir]?a.dir:'S';return [c,d,f%(k[d]||[0,1])[1]];}

// ---- one person
// how far the knees are bent, px: 1 2 3 and then they sit; up again: 3 2 1. 0: draw them as they are
const cut3Knee=a=>{const b=a.bend,u=cut3Cl(b.t/b.T,0,1);return b.down?Math.min(3,1+Math.floor(u*3)):Math.max(1,3-Math.floor(u*3));};
function cut3Frm(a,m,C){const F=m.clips;let c,f;const Q=a.pose&&m.poses&&m.poses[cut3Stg(a,m)];if(Q&&F[Q[0]]){c=Q[0];const L=Q[1],i=Math.floor(a.pose.t/(Q[2]||.2))%L.length;f=L[i];a.pose.i=i;}
  else if(a.pose&&F[a.pose.c]){c=a.pose.c;const p=a.pose,i=Math.floor(p.t/p.sp);f=p.f[p.once?Math.min(p.f.length-1,i):p.f.length>2&&(p.n==='kneel'||p.n==='head')?Math.min(p.f.length-1,i):i%p.f.length];}
  else if(a.clip==='run'&&F.run){c='run';f=1+Math.floor(a.st||0)%8;}else if(a.clip==='walk'||a.clip==='run'){c='walk';f=1+Math.floor(a.st||0)%8;}else{c=F.idle?'idle':'walk';f=c==='idle'?Math.floor(a.t*(1.6+a.ph*.12)+a.ph)%4:0;}
  const q=F[c]||F.idle||F.walk,d=q[a.dir]?a.dir:'S';return [c,d,f%(q[d]||[0,1])[1]];}
function cut3Who(g,a,x,y,C){if(a.rise){const q=a.rise,u=cut3Cl(q.t/q.T,0,1),h=Math.round(44*(q.up?1-cut3E.io(u):cut3E.io(u))),sh=a.sh;a.rise=null;a.sh=false;g.save();g.beginPath();g.rect(Math.round(x)-50,Math.round(y)-140,100,141);g.clip();cut3Who(g,a,x,y+h,C);g.restore();a.sh=sh;a.rise=q;return;}
  if(a.draw){a.draw(g,x,y,C.t,C,a);return;}const own=(a.s===a.id||/^k\d$/.test(a.id))?cut3Person(a.s,a.skin==='black'):null,nm=own?own.use:a.s,m=SPR[nm];if(!m)return;const h=a.hold,ask=h&&(h.need||(h.on&&CUT3_FULL.includes(a.id)?'hold':0));
  if(a.pose&&a.pose.auto&&(a.pose.auto!==ask||a.clip!=='idle'))a.pose=null;if(ask&&!a.pose&&a.clip==='idle'&&cut3Able(a.id,ask)){cut3Pose(a,ask);a.pose.auto=ask;}
  const [c,d,f]=own?cut3FrmOwn(a,own,C):cut3Frm(a,m,C);y-=a.lift;
  if(a.sh){g.fillStyle='rgba(14,10,20,.32)';g.beginPath();g.ellipse(x,y+1,10,4,0,0,6.3);g.fill();}
  if(h&&h.back)h.back(g,x,y,C,a,d,f);
  const sk=a.skin&&!(own&&(own.black||m.fw!==48))?cut3Skin(nm,a.skin):null;if(sk){const r=(m.clips[c][d]||m.clips[c].S)[0],q=sk.rows[r];if(q!==undefined){if(a.alpha<1)g.globalAlpha=a.alpha;g.drawImage(sk.c,f*m.fw,q*m.fh,m.fw,m.fh,Math.round(x-m.ax),Math.round(y-m.ay),m.fw,m.fh);g.globalAlpha=1;}else drawSpr(nm,x,y,c,d,f,{ctx:g});}
  else{const o=a.alpha<1?{ctx:g,alpha:a.alpha}:{ctx:g},n=a.bend?cut3Knee(a):0;if(!n)drawSpr(nm,x,y,c,d,f,o);
    else{const q=own&&own.idle?['idle',d,0]:SPR[nm].clips.idle?['idle',d,0]:['walk',d,0];y=Math.round(y);for(const [t0,h,dy] of [[y-10+n,16,0],[y-70,60+n,n]]){g.save();g.beginPath();g.rect(Math.round(x)-32,t0,64,h);g.clip();drawSpr(nm,x,y+dy,...q,o);g.restore();}}}   // their own standing frame, let down over its own legs
  if(h&&h.front)h.front(g,x,y,C,a,d,f);
  if(h&&(h.need||h.on)&&a.pose&&cut3Able(a.id,a.pose.n)&&!cut3Far(a,h.on&&'hang')){cut3Fingers(g,a,nm,x,y,c,d,f);if(h.over)h.over(g,x,y,C,a);}}
// clothes for the day: 'black' (mourning), or a function(r,g,b,x,y) -> colour. Skin and hair keep their colours: they are read off the head
// first. Only the rows a scene plays are made: standing, walking, kneeling and the hand to the chin
function cut3Skin(s,kind){const key=s+':'+(typeof kind==='string'?kind:kind.n);let k=CUT3.skins.get(key);if(k!==undefined)return k;const m=SPR[s],im=m&&IMG[m.src];if(!im||!m.clips)return null;
  const rs=[];for(const c of ['walk','idle','slash','spellcast','hurt','sit'])for(const v of Object.values(m.clips[c]||{}))if(!rs.includes(v[0]))rs.push(v[0]);
  const c=document.createElement('canvas'),W=m.fw*9,Hh=m.fh;c.width=W;c.height=rs.length*Hh;const g=c.getContext('2d',{willReadFrequently:true}),rows={};rs.forEach((r,i)=>{rows[r]=i;g.drawImage(im,0,r*Hh,W,Hh,0,i*Hh,W,Hh);});
  const id=PX.read(g,0,0,c.width,c.height),d=id.data;const keep=new Set(),hx=(i)=>d[i]<<16|d[i+1]<<8|d[i+2];
  // the head's colours: the whole head of the standing frame, but its hat stays with the clothes when it is black already
  // the face's and the hair's own colours: read off the standing figure, front and back, under any hat
  const rd=(d0,y0,y1)=>{const b=rows[(m.clips.idle||m.clips.walk)[d0][0]]*Hh;for(let y=y0;y<y1;y++)for(let x=14;x<35;x++){const i=((b+y)*W+x)*4;if(d[i+3]>200)keep.add(hx(i));}};let t0=0;{const b=rows[(m.clips.idle||m.clips.walk).S[0]]*Hh;while(t0<40&&d[((b+t0)*W+24)*4+3]<200)t0++;}
  const cap=s==='hollis'||s==='otto',top=t0+(cap?10:7);rd('S',top,t0+17);rd('N',top,t0+15);   // (measured from the top of the head: a child's is lower)   // (a red cap and a yellow one, black for the day)
  const R=['#0e0c14','#17141f','#211e2b','#2e2a3a','#3e3a4c','#55516a'].map(q=>[parseInt(q.slice(1,3),16),parseInt(q.slice(3,5),16),parseInt(q.slice(5,7),16)]);
  for(let y=0;y<c.height;y++){const fy=y%Hh;for(let x=0;x<W;x++){const i=(y*W+x)*4;if(d[i+3]<40)continue;if(typeof kind==='function'){const q=kind(d[i],d[i+1],d[i+2],x%m.fw,fy);if(q){d[i]=q[0];d[i+1]=q[1];d[i+2]=q[2];}continue;}
      const red=d[i]>120&&d[i+1]<d[i]*.42;if(fy<t0+16&&!(cap&&fy<t0+10))continue;if(!red&&keep.has(hx(i))&&d[i]>=d[i+2]*.85&&d[i]>70)continue;const l=d[i]*.3+d[i+1]*.55+d[i+2]*.15,q=R[Math.min(5,Math.floor(l/38))];d[i]=q[0];d[i+1]=q[1];d[i+2]=q[2];}}
  g.putImageData(id,0,0);k={c,rows};CUT3.skins.set(key,k);return k;}
// the sign over a head, and the little one while someone speaks
function cut3Sign(g,a,x,y,C){const own=(a.s===a.id||/^k\d$/.test(a.id))?cut3Person(a.s):null,top=a.top||(own&&own.h?own.h+2:0)||(SPR[a.s]&&a.s!=='farmer'?50:48),sp=C.say&&C.say.who===a.id;
  if(a.emo){const e=a.emo,u=Math.min(1,e.t*7),hop=e.t<.3?Math.round(Math.sin(e.t/.3*3.14)*4):0,Y=y-top-13-hop,al=e.t>1.9?1-(e.t-1.9)/.3:1;g.globalAlpha=cut3Cl(al*u,0,1);cut3Bub(g,x-7,Y,15,13);cut3Ico(g,e.k,x,Y+6);g.globalAlpha=1;return;}
  if(sp&&!C.say.done){const Y=y-top-9,n=Math.floor(C.t*5)%4;cut3Bub(g,x-7,Y,15,9);g.fillStyle='#5a3418';for(let i=0;i<3;i++)if(i<n||n===3)g.fillRect(x-4+i*4,Y+3,2,2);}}
function cut3Bub(g,x,y,w,h){g.fillStyle='#1a0e06';g.fillRect(x+1,y-1,w-2,h+2);g.fillRect(x-1,y+1,w+2,h-2);g.fillRect(x,y,w,h);g.fillStyle='#f4e6c8';g.fillRect(x+1,y,w-2,h);g.fillRect(x,y+1,w,h-2);const m=x+(w>>1);g.fillStyle='#1a0e06';g.fillRect(m-2,y+h+1,5,1);g.fillRect(m-1,y+h+2,3,1);g.fillRect(m,y+h+3,1,1);g.fillStyle='#f4e6c8';g.fillRect(m-1,y+h,3,1);g.fillRect(m,y+h+1,1,1);}
const CUT3_ICO={'!':['.##.','.##.','.##.','.##.','....','.##.','#a02818'],'?':['###.','..##','.##.','.#..','....','.#..','#3a2a50'],'...':['......','......','......','##.##.##','##.##.##','......','#5a3418'],
  tear:['..#..','..#..','.###.','#####','#####','.###.','#2a5aa0'],heart:['.#.#.','#####','#####','.###.','..#..','.....','#b02848'],note:['..###','..#.#','..#..','###..','###..','.....','#3a5a2a'],look:['.###.','#...#','#.#.#','#...#','.###.','.....','#5a3418']};
function cut3Ico(g,k,x,y){const q=CUT3_ICO[k];if(!q)return;const w=q.reduce((m,r)=>Math.max(m,r[0]==='#'&&r.length===7&&/[0-9a-f]{6}/.test(r)?0:r.length),0);g.fillStyle=q[6];for(let j=0;j<6;j++)for(let i=0;i<q[j].length;i++)if(q[j][i]==='#')g.fillRect(x-(w>>1)+i,y-3+j,1,1);}

// ---- the weather over the set: pass 0 under the light, pass 1 over it
// passes: 2 on the ground, under everybody (where the drops land), 0 under the light, 1 over it. A drop in the air is not painted across a person: a pale
// fleck on black clothes looks like something under them poking through. CUT3.dry: the people's boxes this frame, in this canvas's pixels
const cut3Dry=(x,y)=>[x-13,y-60,x+13,y+1];
// C.k: how much of it there is, 0 to 1. Less of it is fewer drops, the last of them faint, and a thinner mist: weather never begins or ends from one picture to the next
function cut3Wx(g,C,w,h,t,ix,iy,pass){const k=C.wx,K=C.k===undefined?1:C.k;if(!k||K<=0)return;const few=(i,n)=>K>=1?1:Math.max(0,Math.min(1,(K*n*1.2-i)/(n*.2)));
  if((k==='drizzle'||k==='rain')&&pass>0){const wet=CUT3.dry||[],n=Math.round(w*h/(k==='rain'?1100:2300)),H2=h+60,len=k==='rain'?7:5;g.fillStyle=k==='rain'?'rgba(190,206,230,.5)':'rgba(206,216,232,.36)';
    if(pass===1)for(let i=0;i<n;i++){const s=300+hash(i,3)*160,wx=hash(i,11)*w*3,y=((hash(i,7)*H2*4+t*s)%H2)-30,x=((wx-ix-y*.22+t*9)%w+w)%w,X=Math.round(x),Y=Math.round(y);if(wet.some(b=>X>=b[0]&&X<=b[2]&&Y+len>b[1]&&Y<=b[3]))continue;if(K<1){const q=few(i,n);if(q<=0)break;g.globalAlpha=q;}g.fillRect(X,Y,1,len);}
    if(pass===2)g.fillStyle='rgba(210,220,236,.4)';if(pass===2)for(let i=0;i<n*.7;i++){const c=Math.floor(t*2.2+hash(i,5)),p=(t*2.2+hash(i,5))%1,X=((hash(i*3+c,17)*w*2-ix)%w+w)%w,Y=((hash(i*7+c,23)*h*2-iy)%h+h)%h,r=1+Math.floor(p*3);if(p>.5)continue;if(K<1){const q=few(i,n*.7);if(q<=0)break;g.globalAlpha=q;}g.fillRect(Math.round(X)-r,Math.round(Y),1,1);g.fillRect(Math.round(X)+r,Math.round(Y),1,1);g.fillRect(Math.round(X),Math.round(Y)-1,1,1);}g.globalAlpha=1;}
  if(k==='leaves'&&pass===0)for(let i=0;i<Math.round(w*h/14000);i++){const sp=16+hash(i,3)*18,y=((hash(i,7)*(h+40)+t*sp-iy)%(h+40)+h+40)%(h+40)-20,x=((hash(i,11)*w*2+Math.sin(t*1.3+i)*14+t*11-ix)%w+w)%w;g.fillStyle=['#b8521c','#d88a30','#8a3a1a','#c8a040'][i&3];g.fillRect(Math.round(x),Math.round(y),Math.sin(t*4+i)>0?3:2,2);}
  if((k==='mist'||k==='drizzle')&&pass===1&&fogTex){g.globalAlpha=(k==='mist'?.55:.28)*K;const ox=((-ix-t*7)%256+256)%256,oy=((-iy)%256+256)%256;for(let y=oy-256;y<h;y+=256)for(let x=ox-256;x<w;x+=256)g.drawImage(fogTex,Math.round(x),Math.round(y));g.globalAlpha=1;}}

// ---- in the real place: the same people, sorted with the world; its own night, with the scene's lamps in it
function cut3Drawables(C,D){const o=C.o,t=C.t;C.px=x=>Math.round(sx(o.x+x));C.py=z=>Math.round(sz(o.z+z));C.bw=VW;C.bh=VH;C.bx=0;C.by=0;
  for(const a of Object.values(C.act))if(a.vis)D.push({z:o.z+a.z+(a.dz||0),mind:1,draw(){cut3Who(ctx2,a,C.px(a.x+(a.rx||0)),C.py(a.z+(a.rz||0)),C);}});
  for(const f of C.fx)if(f.draw)D.push({z:f.ground?-1e6:f.over?1e6:o.z+(f.z||0)+(f.dz||0),mind:1,draw(){f.draw(ctx2,C.px(f.x||0),C.py(f.z||0),t,C,f);}});
  D.push({z:1.1e6,mind:1,draw(){nightUI(()=>{for(const a of Object.values(C.act))if(a.vis)cut3Sign(ctx2,a,C.px(a.x),C.py(a.z)-a.lift,C);});}});
  const wet=typeof ST3!=='undefined'&&ST3.wet>.75;   // (on the day of the funeral the story lays the grey and the drizzle over everything itself)
  if(C.def.look==='grey'&&!wet)D.push({z:8.9e5,mind:1,draw(){ctx2.globalCompositeOperation='multiply';ctx2.fillStyle='rgb(176,188,204)';ctx2.fillRect(0,0,VW,VH);ctx2.globalCompositeOperation='source-over';}});
  if(C.wx&&C.wx!=='mist'&&!wet){D.push({z:-1e6,mind:1,draw(){cut3Wx(ctx2,C,VW,VH,t,cam.px,cam.pz,2);}});CUT3.dry=Object.values(C.act).filter(a=>a.vis).map(a=>cut3Dry(C.px(a.x),C.py(a.z)));}
  if(C.wx&&C.wx!=='mist'&&!wet)D.push({z:9e5,mind:1,draw(){cut3Wx(ctx2,C,VW,VH,t,cam.px,cam.pz,1);}});}
function cut3RealLight(C){C.lg=lctx;for(const f of C.fx)if(f.glow)f.glow(C,C.t,f);for(const a of Object.values(C.act))if(a.vis&&a.hold&&a.hold.glow)a.hold.glow(C,a,C.t);}

// ---- a painted wide shot: layers back to front, {c,x,y,p} a picture or {p,draw(g,t,C,w)} something that moves. p is how near a layer is: 0 the
// sky, 1 what the camera is looking at, more than 1 closer than that; the near ones slide and grow more as the camera moves (v: {x,y,z})
// Every layer rests at a whole number of dots to a pixel, and between two rests its size goes from the one to the other (cut3LayK); on the way it is shrunk smoothly
const cut3LayK=(R,z,p)=>Math.max(1,Math.round(R*(1+(z-1)*Math.min(1.6,p))+1e-6));
// A painting between two views, A and B ({x,y,z}; s: how far along). Each of its planes (all the layers with one p) has a whole size and a whole place at either end,
// and on the way its place follows its size, so that every point of it runs one straight, even course to where it stops: rounding the size, or the place apart from
// the size, is what made the picture shake as it drew back. The layers of a plane are put together first and moved as one: a train can't slide on its bridge
// (what lies behind a nearer layer's solid part is not drawn at all: cut3Ready knows of every layer where it begins, where it ends and from which row down it is solid)
function cut3WideDraw(C,G,w,A,B,s,sh,e){const F=C.frame,W=w.W,R=C.R;w.soft=false;if(W.full){G.save();G.setTransform(R,0,0,R,0,0);W.full(G,C,w);G.restore();return;}   // (its own drawing, from edge to edge)
  if(!W.L){G.fillStyle='#000';G.fillRect(0,F.Y*R,F.W*R,F.H*R);return;}cut3Ready(W);
  const cx=W.rest.x,cy=W.rest.y,fill=W.w&&W.h?Math.ceil(Math.max(R*F.W/W.w,R*F.H/W.h)-1e-6):1,in1=(v,f,l,n)=>{const h=f/2*R/n+1/n;return l>=2*h?cut3Cl(v,h,l-h):l/2;};
  // never past the painting's own edge, nor a plane past its own: a far one moves less and lies smaller, a near one moves more
  const own=W.own||[],at=(V,p)=>{const o=own.includes(p),n=Math.max(o?fill:1,cut3LayK(R,V.z,p)),vz=R*V.z,vx=W.w?in1(V.x,F.W,W.w,vz):V.x,vy=W.h?in1(V.y,F.H,W.h,vz):V.y;
    let X=cx+(vx-cx)*p,Y=cy+(vy-cy)*p;if(o){X=in1(X,F.W,W.w,n);Y=in1(Y,F.H,W.h,n);}return [n,Math.round(F.W/2*R-X*n),Math.round((F.Y+F.H/2)*R-Y*n)];};
  const P=new Map(),pl=p=>{let q=P.get(p);if(q)return q;const a=at(A,p),b=at(B,p),go=a[0]!==b[0],k=go?a[0]*Math.pow(b[0]/a[0],s):a[0],f=go?(k-a[0])/(b[0]-a[0]):s,soft=go&&!cut3Whole(k),mx=a[1]+(b[1]-a[1])*f+sh[0],my=a[2]+(b[2]-a[2])*f+sh[1];
    q={a,b,k:soft?k:Math.round(k),tx:soft?mx:Math.round(mx),ty:soft?my:Math.round(my),soft};if(go)w.soft=true;P.set(p,q);return q;};
  // from the front to the back: which rows of each layer are to be seen
  const fw=Math.ceil(F.W*R),y0=Math.round(F.Y*R),y1=y0+Math.round(F.H*R),D=[];let cov=y1,any=!!CUT3.glForce;
  for(let i=W.J.length-1;i>=0;i--){const j=W.J[i],L=j.L,q=pl(L.p),a=L.a===undefined?1:typeof L.a==='function'?L.a(C,w):L.a;if(q.soft)any=true;if(!(a>0))continue;const b=typeof L.box==='function'?L.box(C,w):L.box;
    if(L.c){const cw=L.c.width,x=Math.round(L.x||0),y=Math.round(L.y||0),dx=L.dx?Math.round((L.dx*C.t)%cw*q.k)/q.k:0,X=L.dx?[x+dx,x+dx-cw,x+dx+cw]:[x],t=Math.max(y0,Math.floor(q.ty+(y+j.y0)*q.k)),z=Math.min(cov,Math.ceil(q.ty+(y+j.y1)*q.k));if(z<=t)continue;D.push({j,L,q,a,X,y,t,z});
      if(a===1&&j.solid<j.y1&&!L.dx&&q.tx+x*q.k<=0&&q.tx+(x+cw)*q.k>=fw&&q.ty+(y+j.y1)*q.k>=cov)cov=Math.min(cov,Math.ceil(q.ty+(y+j.solid)*q.k)+1);}
    else{const t=b?Math.max(y0,Math.floor(q.ty+b[1]*q.k)):y0,z=b?Math.min(cov,Math.ceil(q.ty+(b[1]+b[3])*q.k)):cov;if(z<=t||b&&(q.tx+b[0]*q.k>=fw||q.tx+(b[0]+b[2])*q.k<=0))continue;D.push({j,L,q,a,t,z,b});}}
  D.reverse();
  const M=any&&!W.J.some(j=>j.L.mix)&&cut3Gl();if(M)try{cut3GlStart(M,F,R);
    for(const {j,L,q,a,X,y,t,z,b} of D){const k=q.k;if(L.c){const T=cut3GlTex(M,j,L.c);for(const x of X)cut3GlQuad(M,T,q.tx+x*k,q.ty+y*k,k,k,0,t,fw,z,a,1);continue;}
      // what moves by itself: into a small canvas of its own (box: all it can ever cover), a pixel to a pixel
      const ox=b?b[0]:Math.floor(-q.tx/k)-1,oy=b?b[1]:Math.floor((y0-q.ty)/k)-1,cw=b?b[2]:Math.ceil(F.W)+4,ch=b?b[3]:Math.ceil(F.H)+4;let c=j.dc;if(!c){c=j.dc=document.createElement('canvas');c.g=c.getContext('2d');}if(c.width<cw||c.height<ch){c.width=Math.max(c.width,cw);c.height=Math.max(c.height,ch);}
      const g=c.g;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.clearRect(0,0,c.width,c.height);g.imageSmoothingEnabled=false;g.save();g.setTransform(1,0,0,1,-ox,-oy);L.draw(g,C.t,C,w);g.restore();cut3GlQuad(M,cut3GlTex(M,j,c,1),q.tx+ox*k,q.ty+oy*k,k,k,0,t,fw,z,a,1);}
    if(W.vig!==0&&e>0){const v=cut3VigC(F,W.vig||.5);cut3GlQuad(M,cut3GlTex(M,v,v.c),0,y0,fw/v.c.width,(y1-y0)/v.c.height,0,y0,fw,y1,e,0);}cut3GlEnd(M);return;}catch(err){cut3GlBad(M);}
  // (while it moves, never at more dots than a screen of 1920 by 1080 has; and a machine that has fallen behind, CUT3.slow, gets it at half the dots)
  const hz=any?Math.min(CUT3.slow?.5:1,cut3Few()):1,G0=G,hf=hz<1?cut3Buf('half',Math.ceil(F.W*R*hz)+1,Math.ceil((F.Y+F.H)*R*hz)+1):null;if(hf){G=hf.g;G.setTransform(hz,0,0,hz,0,0);}
  G.save();G.beginPath();G.rect(0,y0,F.W*R,F.H*R);G.clip();if(hf){G.fillStyle=CUT3.bare||'#050406';G.fillRect(0,y0,fw,y1-y0);}
  let made=0;
  for(const d of D){const {j,L,q,b}=d,k=q.k;
    if((q.soft||hf)&&L.mix){G.save();G.globalAlpha=d.a;G.transform(k,0,0,k,q.tx,q.ty);L.draw(G,C.t,C,w);G.restore();continue;}
    if(q.soft||hf){const N=Math.min(q.a[0],q.b[0]);
      // a still layer: once in this zoom, the part of it that the zoom ever shows, enlarged to the smaller of the zoom's two ends; from then on that is only laid down
      if(L.c&&!L.dx){const x=d.X[0],y=d.y,lo=(i,v)=>Math.floor(Math.min((v-q.a[i])/q.a[0],(v-q.b[i])/q.b[0]))-2,hi=(i,v)=>Math.ceil(Math.max((v-q.a[i])/q.a[0],(v-q.b[i])/q.b[0]))+2,x0=Math.max(x,lo(1,0)),x1=Math.min(x+L.c.width,hi(1,fw)),r0=Math.max(y+j.y0,lo(2,y0)),r1=Math.min(y+j.y1,hi(2,y1)),key=[N,x0,x1,r0,r1].join();
        let S=j.sb;if((!S||S.key!==key)&&!made&&x1>x0&&r1>r0){made=1;S=j.sb=document.createElement('canvas');S.width=(x1-x0)*N;S.height=(r1-r0)*N;S.key=key;const g=S.getContext('2d');g.imageSmoothingEnabled=false;g.drawImage(L.c,x0-x,r0-y,x1-x0,r1-r0,0,0,S.width,S.height);}
        if(S&&S.key===key){const a=Math.max(r0,Math.floor((d.t-q.ty)/k)-1),z=Math.min(r1,Math.ceil((d.z-q.ty)/k)+1);if(z>a){G.globalAlpha=d.a;G.imageSmoothingEnabled=true;G.imageSmoothingQuality='low';G.drawImage(S,0,(a-r0)*N,S.width,(z-a)*N,q.tx+x0*k,q.ty+a*k,(x1-x0)*k,(z-a)*k);G.imageSmoothingEnabled=false;G.globalAlpha=1;}continue;}}
      const fx=Math.max(b?b[0]:-1e9,Math.floor(-q.tx/k)-1),fy=Math.max(b?b[1]:-1e9,Math.floor((d.t-q.ty)/k)-1),x1=Math.min(b?b[0]+b[2]:1e9,Math.ceil((fw-q.tx)/k)+1),r1=Math.min(b?b[1]+b[3]:1e9,Math.ceil((d.z-q.ty)/k)+1);if(x1<=fx||r1<=fy)continue;
      cut3Soft(G,k,fx,fy,x1-fx,r1-fy,q.tx+fx*k,q.ty+fy*k,g=>{g.globalAlpha=d.a;if(L.c)for(const x of d.X)g.drawImage(L.c,x,d.y);else L.draw(g,C.t,C,w);g.globalAlpha=1;});}
    else{G.globalAlpha=d.a;if(L.c){const c=L.c,r0=Math.max(0,Math.floor((d.t-q.ty)/k)-d.y),r1=Math.min(c.height,Math.ceil((d.z-q.ty)/k)-d.y);G.setTransform(1,0,0,1,0,0);
        for(const x of d.X){const c0=Math.max(0,Math.floor(-q.tx/k-x)),c1=Math.min(c.width,Math.ceil((fw-q.tx)/k-x));if(c1>c0&&r1>r0)G.drawImage(c,c0,r0,c1-c0,r1-r0,Math.round(q.tx+(x+c0)*k),q.ty+(d.y+r0)*k,(c1-c0)*k,(r1-r0)*k);}}
      else{G.save();G.setTransform(k,0,0,k,q.tx,q.ty);G.imageSmoothingEnabled=false;L.draw(G,C.t,C,w);G.restore();}G.globalAlpha=1;}}
  G.restore();G.imageSmoothingEnabled=false;if(W.vig!==0&&e>0){G.globalAlpha=e;cut3Vig(G,F,W.vig||.5);G.globalAlpha=1;}
  if(hf){G0.save();G0.beginPath();G0.rect(0,y0,fw,y1-y0);G0.clip();G0.imageSmoothingEnabled=true;G0.imageSmoothingQuality='low';G0.drawImage(hf,0,y0*hz,fw*hz,(y1-y0)*hz,0,y0,fw,y1-y0);G0.restore();G0.imageSmoothingEnabled=false;}}
// A painting made ready to be shown and to move, a layer at a time: of each its first and last row, and from which row down it is solid; and its picture on the graphics chip
function cut3Ready(W,ms){if(W.J&&W.J.L===W.L)return true;let Q=W.jq;if(!Q||Q.L!==W.L){Q=W.jq=[];Q.L=W.L;const o=W.L.filter(L=>L.c);if(!W.own&&o.length)W.own=o.filter(L=>L.c.width===W.w&&L.c.height===W.h&&!L.x&&!L.y&&!L.dx).map(L=>L.p);}const t0=performance.now(),M=W.full?null:cut3Gl();
  while(Q.length<W.L.length){const L=W.L[Q.length],j={L};if(L.c){[j.y0,j.y1,j.solid]=cut3Span(L.c);if(M)try{cut3GlQuad(M,cut3GlTex(M,j,L.c),0,0,1,1,0,0,2,2,1,1);}catch(e){cut3GlBad(M);}}Q.push(j);if(typeof ms==='number'&&performance.now()-t0>ms&&Q.length<W.L.length)return false;}
  W.J=Q;W.jq=null;return true;}
function cut3Span(c){const w=c.width,h=c.height;if(!w||!h)return [0,h,h];try{const b=document.createElement('canvas');b.width=w;b.height=h;const g=b.getContext('2d',{willReadFrequently:true});g.drawImage(c,0,0);const d=new Uint32Array(g.getImageData(0,0,w,h).data.buffer);let a=0,z=h,s=h;
    const row=(y,f)=>{for(let i=y*w,e=i+w;i<e;i++)if(f(d[i]>>>24))return true;return false;};while(a<h&&!row(a,v=>v>0))a++;while(z>a&&!row(z-1,v=>v>0))z--;s=z;while(s>a&&!row(s-1,v=>v<255))s--;return [a,z,s];}catch(e){return [0,h,h];}}   // (a page opened from a folder may not look into its pictures)

// ---------------------------------------------------------------- sound: the game's own effects, a few of the scenes' own, and music by its cue's
// name, a plain stand-in for each until the audio part has the real ones (mus3Play(cue), src/music3.js, plays the piece instead when it has one and says so)
const CUT3_SFX={
  match(){A.hiss(.12,.12,'highpass',3200,{a:.004});A.hiss(.7,.16,'bandpass',1500,{slide:3400,q:1.2,a:.06,delay:.1});},
  flame(){A.hiss(.9,.09,'bandpass',620,{slide:1500,q:1.2,a:.2,verb:true});A.tone(110,1.3,'sine',.08,{verb:true,a:.15});},
  glass(){A.tone(2300,.5,'sine',.045,{verb:true});A.tone(3150,.32,'sine',.025,{delay:.03,verb:true});},
  cloth(){A.hiss(.32,.07,'bandpass',900,{slide:500,q:.8,a:.05});},latch(){A.tone(180,.09,'square',.06,{filter:['lowpass',900]});A.hiss(.06,.12,'bandpass',1700,{delay:.05});},
  creak(){A.tone(250,.6,'sawtooth',.03,{slide:180,filter:['bandpass',800,5]});},gravel(){A.hiss(.9,.13,'bandpass',1500,{q:.7,wobble:true,a:.05});},
  foot(){A.hiss(.07,.05,'lowpass',600+Math.random()*300);},snuff(){A.hiss(.35,.08,'bandpass',900,{slide:260,a:.01,verb:true});A.tone(70,1.8,'sine',.12,{slide:44,verb:true});},
  brake(){A.tone(1500,.5,'sawtooth',.02,{slide:1100,filter:['bandpass',1700,6]});A.hiss(.6,.1,'bandpass',900,{slide:300,a:.02});},splash(){A.hiss(.45,.12,'bandpass',1200,{slide:400,q:1});},
  rope(){A.tone(140,.45,'sawtooth',.045,{slide:110,filter:['bandpass',500,6]});A.hiss(.4,.04,'bandpass',500,{q:3,wobble:true});},
  coffin(){A.tone(128,.5,'triangle',.34,{slide:92});A.tone(212,.35,'sine',.16,{slide:170,verb:true});A.hiss(.1,.2,'lowpass',900,{a:.002});A.tone(122,.3,'triangle',.14,{delay:.24,slide:96});},   // hollow: a cupboard, not a man
  earth(){A.hiss(.3,.14,'lowpass',700,{wobble:true});A.tone(110,.2,'triangle',.08,{delay:.12});},
  heads(){A.hiss(.1,.13,'bandpass',2400,{q:2,a:.003});A.tone(47,1.8,'sine',.3,{slide:36});},caw(){SFX.caw(Math.random()*1.2-.6);},
  crows(){for(let i=0;i<26;i++)A.hiss(.07,.05+Math.random()*.05,'bandpass',500+Math.random()*700,{delay:i*.055+Math.random()*.05,pan:Math.random()*1.4-.7,q:1});for(let i=0;i<4;i++)A.tone(600+Math.random()*90,.22,'sawtooth',.045,{delay:.3+i*.33,slide:430,pan:Math.random()*1.4-.7,filter:['bandpass',1300,2]});},
  whistle(){for(const [f,v] of [[277,.05],[349,.045],[415,.04],[523,.03]])A.tone(f,3.2,'triangle',v,{a:.3,slide:f*.97,verb:true,filter:['lowpass',900]});},
  murmur(){for(let i=0;i<14;i++)A.tone(120+Math.random()*160,.18+Math.random()*.2,'sawtooth',.008,{delay:i*.13+Math.random()*.1,slide:110+Math.random()*120,pan:Math.random()*1.4-.7,filter:['bandpass',500+Math.random()*500,2]});},
  bell1(){for(const [f,v,d] of [[196,.13,5],[541,.05,3.5],[98,.08,5]])A.tone(f,d,'sine',v,{verb:true,a:.005});},doorbell(){A.tone(2100,.5,'sine',.05,{verb:true});A.tone(1660,.7,'sine',.045,{delay:.16,verb:true});},
  horn2(){A.tone(330,.35,'square',.035,{filter:['lowpass',900]});A.tone(415,.35,'square',.03,{filter:['lowpass',900]});},
  stall(){for(let i=0;i<5;i++)A.tone(70-i*6,.14,'sawtooth',.12,{delay:i*.17,filter:['lowpass',320]});A.hiss(.9,.07,'lowpass',500,{delay:.8,slide:120});},crank(){for(let i=0;i<7;i++)A.tone(82+(i&1)*14,.09,'sawtooth',.08,{delay:i*.11,filter:['lowpass',420]});},
  low(){A.tone(41,4.6,'sine',.34,{a:1.1,verb:true});A.tone(61.7,4.6,'triangle',.05,{a:1.4,verb:true});},clink(){A.tone(1900+Math.random()*600,.22,'sine',.03,{verb:true});},chalk(){for(let i=0;i<5;i++)A.hiss(.09,.06,'bandpass',3000+Math.random()*900,{delay:i*.14,q:4});}
};
function cut3Sfx(C,s){if(!A.ok||CUT3.mute)return;try{const n=Array.isArray(s)?s[0]:s,a=Array.isArray(s)?s.slice(1):[];if(n==='engine'){SFX.engine(a[0]!==0);C.eng=a[0]!==0;return;}const f=CUT3_SFX[n]||SFX[n];if(f)f.apply(SFX,a);}catch(e){}}
function cut3Quiet(C){if(C.eng){C.eng=false;try{SFX.engine(false);}catch(e){}}}
function cut3Voice(C,who){if(!A.ok||CUT3.mute)return;const f={mae:270,pip:330,hale:128,hollis:112,silas:104,agnes:232,ida:250,tobias:345,otto:122,ezra:140,gideon:98,you:210}[who]||180;A.tone(f*(1+Math.random()*.1),.045,'triangle',.022,{filter:['lowpass',1200]});}
const cut3N=n=>440*Math.pow(2,(n-69)/12);
// each cue: beats a minute, and what sounds on beat i (v(note, length, kind, volume, delay))
const CUT3_MUS={
  murmur:{b:33,own:1,p(){CUT3_SFX.murmur();}},   // a room full of people talking (not music: it stays this file's)
  wind:{b:12,p(i,v,C){if(A.ok)A.hiss(5.4,.05+.02*Math.sin(i*1.7),'bandpass',320+140*Math.sin(i*2.3),{a:1.8,q:.8});}},
  valley:{b:92,p(i,v){const Ch=[[43,55,59,62],[40,55,59,64],[36,52,55,64],[38,54,57,62]][(i>>3)&3],k=i&7;if(k===0)v(Ch[0],2.6,'triangle',.1);v([Ch[1],Ch[2],Ch[3],Ch[2],Ch[1]+12,Ch[3],Ch[2],Ch[3]][k],1.3,'pluck',.05);
    const m=[74,0,71,0,0,72,74,0, 76,0,74,0,71,0,0,0, 72,0,0,74,76,0,79,0, 78,0,76,0,74,0,0,0][i&31];if(m&&(i&64||i>15))v(m,1.6,'pluck',.045);}},
  organ:{b:40,p(i,v){const Ch=[[45,57,60,64],[41,57,60,65],[38,53,57,62],[40,56,59,64]][(i>>1)&3];if(!(i&1))for(const n of Ch){v(n,3.3,'organ',.028);}}},
  supper:{b:216,p(i,v){const k=i%6,b=(i/6|0)%8,Ch=[43,43,48,43,43,40,45,50][b];if(k===0)v(Ch,.5,'pluck',.12);if(k===3)v(Ch+7,.4,'pluck',.08);if(k===2||k===5)v(Ch+16,.2,'pluck',.04);
    const M=[67,71,74,79,78,74, 76,74,71,67,69,71, 72,76,79,84,83,79, 79,74,71,69,67,0, 67,71,74,79,78,79, 76,79,76,74,71,67, 69,71,72,74,72,71, 69,66,62,66,69,72][i%48];if(M)v(M,.24,'fiddle',.034);}},
  dread:{b:14,p(i,v){v(33,5.6,'pad',.09);v(34,5.6,'pad',.05);if(i%3===2)v(81,2.4,'sine',.006);if(i&1)v(45,3.2,'pad',.03,1.4);}},
  train:{b:150,p(i,v){if(A.ok&&(i&3)<2)A.hiss(.09,.06,'lowpass',420+(i&1)*160);if(!(i&15))v(31,3,'pad',.06);}},
  harvest:{b:72,p(i,v){const Ch=[[43,59,62,67],[48,60,64,67],[40,59,64,67],[38,57,62,66]][(i>>2)&3];if(!(i&3)){v(Ch[0],3.6,'triangle',.12);for(const n of Ch.slice(1))v(n,3.4,'pad',.03);}const m=[79,0,83,81,79,0,76,0,74,0,79,0,81,0,0,0][i&15];if(m)v(m,1.8,'pluck',.06);}}
};
function cut3Mus(C,n,T){if(C.mus===n)return;if(C.mg){const g=C.mg;C.mg=null;try{g.gain.cancelScheduledValues(A.ctx.currentTime);g.gain.setTargetAtTime(0,A.ctx.currentTime,(T===undefined?.9:T)/3);setTimeout(()=>{try{g.disconnect();}catch(e){}},((T||.9)+3)*1000);}catch(e){}}
  C.mus=n;C.mi=0;C.mt=0;const own=CUT3_MUS[n]&&CUT3_MUS[n].own;C.mus3=0;if(typeof mus3Play==='function'){try{C.mus3=mus3Play(own?'':n)&&!own?1:0;}catch(e){}}}
function cut3MusTick(C){const M=CUT3_MUS[C.mus];if(!M||!A.ok||!A.ctx||CUT3.mute||C.mus3||CUT3.manual)return;const c=A.ctx;if(!C.mg){C.mg=c.createGain();C.mg.gain.value=1;C.mg.connect(A.b7Music||A.master);const w=c.createGain();w.gain.value=C.mus==='organ'?.9:.4;C.mg.connect(w);w.connect(A.b7Music&&A.b7Music.echo||A.verb);C.mt=c.currentTime+.05;C.mi=0;}
  const st=60/M.b;while(C.mt<c.currentTime+.25){const t0=C.mt,out=C.mg;M.p(C.mi++,(n,d,k,vol,dl)=>cut3Play1(out,cut3N(n),d,k,vol,t0+(dl||0)),C);C.mt+=st;if(C.mt<c.currentTime-1)C.mt=c.currentTime;}}
function cut3Play1(out,f,d,k,vol,t){const c=A.ctx,o=c.createOscillator(),g=c.createGain(),fl=c.createBiquadFilter();fl.type='lowpass';let a=.008;
  if(k==='pluck'){o.type='triangle';fl.frequency.setValueAtTime(Math.min(6000,f*7),t);fl.frequency.exponentialRampToValueAtTime(f*1.6,t+d*.5);}
  else if(k==='organ'){o.type='square';fl.frequency.value=620;a=.18;const o2=c.createOscillator();o2.type='sine';o2.frequency.value=f*2;const g2=c.createGain();g2.gain.value=.5;o2.connect(g2);g2.connect(g);o2.start(t);o2.stop(t+d+.4);}
  else if(k==='fiddle'){o.type='sawtooth';fl.type='bandpass';fl.frequency.value=1500;fl.Q.value=.8;a=.035;const lf=c.createOscillator(),lg=c.createGain();lf.frequency.value=5.8;lg.gain.value=f*.006;lf.connect(lg);lg.connect(o.frequency);lf.start(t);lf.stop(t+d+.2);}
  else if(k==='pad'){o.type='sawtooth';fl.frequency.value=Math.min(420,f*3.2);a=d*.35;}else{o.type=k||'sine';fl.frequency.value=2400;}
  o.frequency.value=f;g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(vol,t+a);g.gain.setValueAtTime(vol,t+Math.max(a,k==='pluck'||k==='triangle'?a:d*.6));g.gain.exponentialRampToValueAtTime(.0001,t+d+.2);o.connect(fl);fl.connect(g);g.connect(out);o.start(t);o.stop(t+d+.3);}
