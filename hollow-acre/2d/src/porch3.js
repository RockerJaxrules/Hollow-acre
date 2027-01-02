/* ================= Agnes's porch as it always is, behind ?v3=1 (the owner's decision 209): the wood box, the spare lamp on the rail, the little table with the oil
   can, the bottles she gives you, and her front door, which stands open behind her while she's out on her porch. All of it used to be there only while a scene
   ran (cut3scenes.js). Nothing changes while it is in the picture, but for what somebody does: you fill the box, you light the lamp, you take the bottles, and
   the door is heard.   PO3.now() says how things stand; tools/v3/test_porch.js looks at the place before, in and after each scene
   ================= */
const PO3={on:V3.on,o:null,st:{},dt:0};
if(PO3.on){
  const F=[-.62,-.3,.62,0],B=[-.56,-.34,.56,0];
  for(const [k,q,foot] of [['door_half',[28,50,14,50]],['door_eve',[28,50,14,50]],['door_day',[28,50,14,50]],['box_low',[38,36,19,33],B],['box_full',[38,36,19,33],B],['lamp',[13,22,6,47]],['lamp_lit',[13,22,6,47]],['oil',[22,20,11,18]],['table',[46,38,23,35],F],['table_bare',[46,38,23,35],F]])
    art3('agp_'+k,q,{foot:foot||[0,0,0,0],moon:/^door/.test(k)?0:1});
  const V3CHAIR=[143.4,45.2];
  const X=V3AG.x,Z=V3AG.z,DOOR=[X+1/PPM,Z-22/PPM];   // the doorway: three dots before the wall her house stands on
  const scene=()=>{const C=typeof CUT3!=='undefined'&&CUT3.cur;return C&&C.real&&C.phase!=='in'&&C.def.place==='agnes_house'?C:null;},q=id=>{try{return cp3Ch()&&cp3S().q[id]||null;}catch(e){return null;}},did=id=>{try{return cp3Ch()&&cp3S().done[id]||0;}catch(e){return 0;}};
  // she's out on her porch, or a scene has her there: then the door behind her is open
  const out=()=>{const C=scene();if(C)return !!C.act.agnes;if(S.hour<6.3||S.hour>=20.6)return false;const n=npcById('agnes');return !!n&&n.vis!==false&&n.loc!=='in'&&Math.abs(n.x-X)<3.4&&n.z>Z-1.2&&n.z<Z+2.6;};
  PO3.now=()=>{const C=scene(),k=q('ch2_promise_agnes'),d=did('ch2_promise_agnes'),h=S.hour;
    return {door:!out()?'':q('ch3_keeping')||C&&C.id==='ch3_14_keeping'||h>=11&&h<15.4?'day':'eve',   // (of an afternoon she airs Ruth's room)
      box:C&&C.wood||k&&k.i>=2||d&&S.day-d<8?'full':'low',lamp:k&&k.i===2&&k.n===2&&!C?'_lit':'',oil:C&&C.oil!==undefined?!!C.oil:!!k,table:C&&C.pour?'_bare':''};};
  const near=(r)=>!S.room&&Math.hypot(P.x-X,P.z-Z)<r,snd=s=>{if((S.mode==='play'||S.mode==='cine')&&near(11))cut3Sfx(null,s);};
  function put(k,v){PO3.st[k]=v;const o=PO3.o;if(k==='box')o.box.spr='v3_agp_box_'+v;else if(k==='lamp')o.lamp.spr='v3_agp_lamp'+v;else if(k==='oil')o.oil.hide=!v;else if(k==='table')o.table.spr='v3_agp_table'+v;}
  const leaf=v=>{PO3.st.leaf=v;PO3.o.door.hide=!v;if(v)PO3.o.door.spr='v3_agp_door_'+v;};
  PO3.tick=dt=>{if(!PO3.o)return;const n=PO3.now(),C=scene(),seen=!S.room&&S.mode!=='title'&&onScreen(X+1,Z,150)&&!(C&&C.fade&&C.fade.v>.98),s=PO3.st;
    for(const k of ['box','lamp','oil','table'])if(s[k]!==n[k]&&(!seen||C||k==='lamp'||k==='oil'&&!n.oil||k==='box'&&n.box==='full'))put(k,n[k]);   // (what somebody does is seen; the rest waits until you've gone)
    if(s.door!==n.door&&!(seen&&s.door&&n.door)){s.door=n.door;if(seen&&!C){leaf('half');PO3.dt=.22;snd(n.door?'latch':'wood');}else{leaf(n.door);PO3.dt=0;}}   // (which of the two halls is behind it changes only while you aren't looking)
    if(PO3.dt>0&&(PO3.dt-=dt)<=0)leaf(s.door);};
  {const _b=val3Boot;val3Boot=function(){const was=VAL3.built,r=_b.apply(this,arguments);if(was||PO3.o)return r;
    PO3.o={door:val3Obj('v3_agp_door_eve',...DOOR,{noCol:1,shw:0}),box:val3Obj('v3_agp_box_low',106.45,20.85),lamp:val3Obj('v3_agp_lamp',105.875,20.5,{noCol:1,shw:0}),oil:val3Obj('v3_agp_oil',103.72,20.3,{noCol:1,shw:0}),table:val3Obj('v3_agp_table',101.5,21.6)};
    val3Obj('v3_nh_chair_E',V3CHAIR[0],V3CHAIR[1]);   // (the empty chair at the head of the square's tables: the supper in chapter two is laid before it)
    addRect(105.89,20.51,107.01,20.85);addRect(100.88,21.3,102.12,21.6);v3Marks('agnes_house',{table:[101.5,21.6],table_stand:[101.76,22.15],box:[106.45,20.85],box_stand:[106.15,21.7]});PO3.st={};PO3.tick(0);return r;};}
  {const _r=render;let t0=0;render=function(dt,now){try{PO3.tick(Math.min(.1,+dt||.016));}catch(e){if(!PO3.err){PO3.err=1;console.warn('porch3',e);}}return _r.apply(this,arguments);};}
  // in the dark the hall's own light comes out over the sill, and the spare lamp, once it burns, has its glow
  {const _l=lifeLight;lifeLight=function(t,L){const r=_l.apply(this,arguments);if(S.room||S.mode==='title'||L<.05||!PO3.o)return r;const x=Math.round(sx(X)),y=Math.round(sz(Z));if(x<-200||x>VW+200||y<-60||y>VH+200)return r;
    if(PO3.st.leaf){const f=.94+.04*Math.sin(t*9.7)+.03*Math.sin(t*23.1+1);lctx.save();lctx.beginPath();lctx.rect(x-12,y-73,27,110);lctx.clip();glowAt(x+2,y-40,30,[255,190,110],.5*f*L);lctx.fillStyle=`rgba(255,206,130,${.6*f*L})`;lctx.fillRect(x-2,y-41,8,1);lctx.restore();}
    if(PO3.st.lamp)glowAt(x+60,y-38,34,[255,204,130],.8*L);return r;};}
  v3Part('porch3');
}
