/* ================= the reset art behind ?sh=1 (tools/art2x/reset/P1_ROLLOUT.md §4). The player redrawn at Sun Haven's own density, in
   today's 1x sheets: spr/sh/pl/pl_<part>_<id>[_<tool>]_<f|m>.png, listed with their keys and the frames they draw in spr/sh/index.json
   (tools/art2x/reset/sh_index.py). Without ?sh=1 nothing here runs: no request, no wrapper, the game exactly as before.
   With it:
   - a look uses the reset sheets only when every layer it wears has one for its body, in every tool group; otherwise today's sheets,
     whole (?sh=1&shforce=1 leaves the missing layers out instead, for judging). The tables go by the composed look's own body
     (wdBodyOf), a friend's too; a look with no body takes the male body's;
   - row by row (the complete-row rule): a row of the sheet, one clip in one facing, is composed from the reset sheets only when every
     layer the look wears draws every frame the game plays in it (shNeed: the clip table's, but the run's unplayed col 0); any other
     row is today's, whole, so no loop mixes the two styles, and today's art fills the clips still to come;
   - the same composer builds them (wdComposeRows): only the layer names change, each reset layer recolours by its own keys (shMaps:
     at the item's first-pick colours it draws exactly as drawn, the outline never recolours, any other colour goes through v2's
     ramps, wdRamp2 and hairV2), the face anchors are the body's own (body_<f|m>.json), the hats cut no hair by their top row (the
     reset hair is drawn for them), and the old art's rest-mouth fix (fear378.js) is left off: it rewrites today's grin, and on a
     reset face its pattern test matches the cheek beside the lip;
   - the tools drawn per frame (P1 B4, P1_ROLLOUT §4.4 item 4): a tool's rows 12-15 are part of its tool group, and with the body's layer
     sheets the row needs the body's per-frame tool sheets, pl_tool_<kind>_<back|front|smear>_<f|m>, whole too (the complete-row rule
     extended); a row they all draw is drawn per frame: toolOverlay lays the drawn back part before the body and the front part after it,
     the smear at its own z ('back': first; 'top': last, over the crown), each recoloured by the metal grade through TOOL_PAL's keys (the
     outline and the haft's lit edge never), no fists over it (the drawn fists hold the drawn haft) and its tip (body_<f|m>.json) where
     hitFx throws the chips; a tool whose drawn frames carry their own hit (the hoe: its clods, trough and lip) gets none of hitFx's over
     them; the can's tip, the rose's mouth, is where the engine's water starts, returned by the front part alone so the stream is drawn
     once, over the drawn can; the rod has no metal grade: its shaft is recoloured by the rod's own level (S.rod) through ROD_COL, as
     today's drawRod is, its grip and reel never, and its tip, the rod's last pixel, is where the engine's line and float start (the
     fishing drives its frames, toolfx.js rodFrame). Any other tool row is today's, body and stamp, whole;
   - the axe facing S and N (P1 B4) were drawn for a stump at one spot, so a swing at a stump walks her there (the game's own short walk,
     body_<f|m>.json tools._axe.target): facing S the stump's base 15 px under her feet on her anchor's column, facing N 16 px west of its
     centre line with its base 17 px north of her feet. Facing S the stump is nearer the camera and draws over her, so on the hit (5-6,
     tools._axe.over) her front part, its bite and its smear are drawn again over it; facing N it draws first, behind her. The bite (the
     cut and the chips, painted for the felled maple's stump there) is its own part, pl_tool_axe_bite_<f|m>, drawn only when the swing
     hits a stump it fits (tools._axe.bite) at that spot; then hitFx throws no chips over it (SH_OWNHIT). A swing with no such stump
     there (a tree, another stump, a weapon swing) draws the head and the haft alone, and hitFx throws its chips as before;
   - the sprite's fear face is not painted on a reset frame yet (its painters read today's face; the per-body grids come with the
     faces, P1 B9); the HUD face is cut from the reset frame at the body's own anchor;
   - with ?hd=1 as well, ?sh=1 wins for the player: no v2 sheets and no 2x player rows (the world stays 2x);
   - the maker's and the wardrobe's figure draws the look's reset frames too, and a new character's default look on the female body is her
     sample costume (P1_ROLLOUT §5.6; the male body's stays today's until his costume is approved). Saves are never changed.
   The sheets are fetched and decoded with the 2x loader's hdNeed (spr/sh is in no pack), only when a look needs them and only those it has
   a frame to compose from (a sheet that draws nothing is never fetched), and each is let go once no compose has read it for a few seconds
   (shSweep). ================= */
const SH={on:false,force:false,idx:false,spr:{},body:{},cur:null,pl:null,maps:new Map(),plans:new Map(),pend:null,ver:0,pv:false,opening:false,use:new Map(),inst:{},freed:0,
  cvP:new WeakMap(),tc:new Map(),pvc:null,own:new WeakSet()};
try{const q=new URLSearchParams(location.search);SH.on=q.get('sh')==='1';SH.force=SH.on&&q.get('shforce')==='1';}catch(e){}
// the index and the bodies' data; resolves when both are in (or failed: then nothing changes)
function shLoad(){if(!SH.on)return Promise.resolve();
  return fetch('spr/sh/index.json?b='+BUILD_ID,{cache:'no-store'}).then(r=>r.ok?r.json():null).catch(()=>null).then(L=>{if(!L||L.v!==1||!L.pl)return;
    for(const [n,e] of Object.entries(L.pl)){if(!e||typeof e.src!=='string'||!/^spr\/sh\/pl\/pl_[a-z0-9_]+\.png$/.test(e.src))continue;
      const fr={};for(const r in e.frames||{})fr[+r]=e.frames[r]|0;SH.spr[n]={src:e.src,fw:48,fh:64,ax:24,ay:60,rows:e.rows||[0,29],frames:fr,keys:e.keys||{},derive:e.derive||[]};
      if(typeof e.tool==='string')Object.assign(SH.spr[n],{kind:e.tool,part:e.part,z:e.z||null,shaft:Array.isArray(e.shaft)&&e.shaft.length===2?e.shaft:null});}   // (a per-frame tool sheet: its kind, its part, the smear's z, the rod's shaft)
    return Promise.all(Object.entries(L.body||{}).map(([b,src])=>typeof src!=='string'?null:fetch(src+'?b='+BUILD_ID).then(r=>r.ok?r.json():null).catch(()=>null)
      .then(d=>{if(d&&d.body===b&&d.v===1)SH.body[b]=d;})));}).then(()=>{SH.idx=true;SH.ver++;SH.plans.clear();SH.maps.clear();if(typeof WD!=='undefined')WD.sheets.clear();
      if(typeof WDU!=='undefined')WDU.pvKey='';try{shDefLook();}catch(e){}});}
// ---- which reset sheet a layer of today's wears: its own name plus the tool and the body. Head items use their own hoe and rod
// sheets where they exist (today's head layers have none: they read the plain rows), else the plain sheet's rows 12-15
function shNameOf(l,tool,bd){const e=l.e;if(!e||!e.layer)return null;const b=e.layer;
  if(tool){const n=b+tool+'_'+bd;if(SH.spr[n])return n;if(!(e.v==='head'&&(tool==='_hoe'||tool==='_rod')))return null;}
  const n=b+'_'+bd;return SH.spr[n]?n:null;}
// (P1 B8) a head item's under-hair part: a second sheet of the item, its name plus _uh, found as shNameOf finds the item's own. The composer
// draws it at the hair's depth less one, so whatever hair the look wears covers it (a temple arm running back to the ear, a hoop seen from
// behind, a scarf's turn at the nape) and a short cut or a bald head shows the item whole; no hair needs a mask for an item
function shUhOf(l,tool,bd){const e=l.e;if(!e||!e.layer||e.v!=='head')return null;const b=e.layer+'_uh';
  if(tool){const n=b+tool+'_'+bd;if(SH.spr[n])return n;if(!(tool==='_hoe'||tool==='_rod'))return null;}
  const n=b+'_'+bd;return SH.spr[n]?n:null;}
const SH_TOOLS=['','_hoe','_can','_pick','_axe','_rod'],SH_TPARTS=['back','front','smear'],SH_TPARTS4=SH_TPARTS.concat('bite');
// a body's per-frame tool sheets for a tool group ('_axe': pl_tool_axe_back_<bd>, _front_, _smear_), or null unless all three are listed;
// (P1 B4 axe S and N) and its bite, _bite_, where the body's data gives the tool one (tools[t].bite): then the set is whole only with it
function shToolSet(t,bd){if(!t)return null;const k=t.slice(1),o={kind:k};for(const p of SH_TPARTS){const s=SH.spr['pl_tool_'+k+'_'+p+'_'+bd];if(!s||s.kind!==k)return null;o[p]=s;}
  const B=SH.body[bd],D=B&&B.tools&&B.tools[t];if(D&&D.bite){const s=SH.spr['pl_tool_'+k+'_bite_'+bd];if(!s||s.kind!==k)return null;o.bite=s;}return o;}
const shParts=T=>T&&T.bite?SH_TPARTS4:SH_TPARTS;
// ---- the complete-row rule. A row of the sheet is one clip in one facing, a loop the game plays through. It takes the reset art only when
// every frame the game plays in it is drawn by every worn layer; else the whole row is today's, so no loop mixes the two styles (an idle
// that went new rest, today's breath, new blink). A row's frames are the clip table's (farmer.json: its frame count from col 0), but the
// run's col 0, which nothing plays: the run loops 1-8 in the world and in the maker's figure, and today's sheet keeps an unused frame there
const SH_NEED=new Map();
function shNeed(r){let m=SH_NEED.get(r);if(m!==undefined)return m;m=0;const C=SPR.farmer&&SPR.farmer.clips;
  if(C)for(const [clip,F] of Object.entries(C))for(const v of Object.values(F))if(Array.isArray(v)&&v[0]===r)m|=((1<<v[1])-1)&~(clip==='run'?1:0);
  if(!m)m=511;if(C)SH_NEED.set(r,m);return m;}
// a look's plan: its body, for each tool group the frames every worn layer draws (row -> 9-bit mask) in the rows complete by shNeed (any
// other row 0), and the files; null when a layer has no reset sheet (shforce: that layer is left out). Only a group with a frame to compose
// has its files fetched: a sheet that draws nothing (her tool sheets, until the tools are drawn) empties its group's frames, so no sheet of
// that group is ever read, and none is fetched or decoded (the index lists each sheet's frames)
// (P1 B4) a tool group's rows 12-15 are drawn per frame: the body's per-frame tool sheets of that tool join the group's layers there, so a
// row takes the reset art only when the body's layers AND the tool's back, front and smear sheets all draw every frame of it; a tool with no
// such sheets keeps its rows today's (shforce: the body's rows with today's stamps, for judging). P.tl: the tool groups' sets
function shPlan(w){if(!SH.on||!SH.idx||!w)return null;const bd=wdBodyOf(w)||'m',sig=SH.ver+'|'+wdEnc(w)+'|'+bd+'|'+(SH.force?1:0);
  if(SH.plans.has(sig))return SH.plans.get(sig);let P={bd,per:{},srcs:[],tl:{}};const srcs=new Set();
  // a second hair colour or a pattern isn't drawn by the reset keys yet: such a look stays today's, whole (shforce draws it plain)
  if(!SH.force&&((w.it&&w.it.dye)||['top','bottom','outer'].some(g=>w.pat&&w.pat[g])))P=null;
  if(P)
  for(const t of SH_TOOLS){const L=SH.base.wdLayers(w,t),cover={},own=[];let first=true,n=0;
    for(const l of L){if(l.kind==='toolf')continue;const nm=shNameOf(l,t,bd),s=nm&&SH.spr[nm];
      if(!s){if(SH.force)continue;P=null;break;}own.push(s.src);n++;{const u=shUhOf(l,t,bd);if(u)own.push(SH.spr[u].src);}   // (its under-hair part, fetched with it)
      const rows=[];for(let r=0;r<29;r++)if(!t||(r>=12&&r<16))rows.push(r);
      for(const r of rows){const m=s.frames[r]|0;cover[r]=first?m:(cover[r]&m);}first=false;}
    if(!P)break;if(!n){for(const r in cover)cover[r]=0;}
    if(t){const T=shToolSet(t,bd);if(T){for(const p of shParts(T)){for(let r=12;r<16;r++)cover[r]=(cover[r]|0)&(T[p].frames[r]|0);own.push(T[p].src);}P.tl[t]=T;}
      else if(!SH.force)for(const r in cover)cover[r]=0;}
    for(const r in cover){const need=shNeed(+r);if(((cover[r]|0)&need)!==need)cover[r]=0;}   // (the complete-row rule)
    P.per[t]=cover;
    if(Object.values(cover).some(m=>m))for(const s of own)srcs.add(s);}
  if(P){P.srcs=[...srcs];let any=0;for(const t in P.per)for(const r in P.per[t])any|=P.per[t][r];if(!any)P=null;}
  if(SH.plans.size>40)SH.plans.clear();SH.plans.set(sig,P);return P;}
// is (tool, row, col) a reset frame for this plan? (a tool sheet's own rows are 12-15; its others are the walking sheet's)
function shCov(P,tool,row,col){const t=tool&&row>=12&&row<16?tool:'',c=P&&P.per[t];return !!c&&!!((c[row]|0)>>col&1);}
const shReady=P=>P.srcs.every(s=>IMG[s]&&IMG[s].width);
// fetch a plan's sheets (decoded once, through the 2x loader), then build the looks again
function shFetch(srcs){const need=srcs.filter(s=>!(IMG[s]&&IMG[s].width)&&!(HD.bad&&HD.bad[s]));if(!need.length)return;
  const tok=SH.pend={};hdNeed(need).then(()=>{const now=performance.now();for(const s of need)if(HD.img[s]){IMG[s]=HD.img[s];SH.use.set(s,now);}if(SH.pend!==tok)return;SH.pend=null;SH.plans.clear();
    if(typeof WD!=='undefined')WD.sheets.clear();if(typeof CO!=='undefined'&&CO.sprites)for(const k in CO.sprites)if(CO.sprites[k]&&CO.sprites[k]!=='pending')delete CO.sprites[k];
    if(typeof WDU!=='undefined')WDU.pvKey='';   // (the maker's figure, composed again with them)
    try{if(S.look&&S.look.w)applyLook();}catch(e){}});}
// ---- letting go. A decoded reset sheet (3.2 MB a walking sheet) is needed only while looks are composed from it: the world's sheets of
// your look and your friends', the maker's figure, a frame of a look that isn't yours (a saved outfit's picture). Each compose marks the
// sheets it read; one no compose has read for SH_KEEP ms is freed, never while a fetch is pending (a burst of composes, a look applied and
// its friends' sprites rebuilt, falls well inside it). The file stays in the 2x loader's blob cache, so a later look that needs it
// decodes it again with no download; a frame of your installed look is read back from its installed sheet (wdFrame), never decoded again
const SH_KEEP=3000;
const shUse=P=>{const now=performance.now();for(const s of P.srcs)SH.use.set(s,now);};
function shSweep(){if(!SH.on||SH.pend)return;const now=performance.now();
  for(const [s,t] of SH.use){if(now-t<SH_KEEP||(HD.ref&&HD.ref[s]>0))continue;SH.use.delete(s);if(IMG[s]===HD.img[s])delete IMG[s];if(HD.img[s]){hdFree(s);SH.freed++;}}}
if(SH.on)setInterval(shSweep,1000);
// ---- the tools drawn per frame (P1 B4). A per-frame tool sheet is copied when a look is composed with it (wdSheets, the maker's figure), so
// its decoded sheet is let go like any other (shSweep) while the copy serves every swing after: 432x256, 0.4 MB a sheet, one copy per body
// and tool part, kept. Drawn recoloured by the metal grade through TOOL_PAL's keys: each key's colour as drawn goes to the grade's colour of
// that key (METAL[grade] over TOOL_PAL, as the stamps' palette); the outline and the fixed colours (the haft's lit edge) are no key and never
// change. At a grade that changes no key (the first: iron) the copy is drawn as drawn; one recolour is kept a sheet, the grade in hand
// (P1 B4 rod) the rod has no metal grade (TOOL_TIER has none: toolGrade gives iron, which changes no key): its shaft goes by the rod's own
// level (S.rod), as today's drawRod takes it. Its per-frame sheets list the shaft's two colours as drawn ("shaft": [lit edge, dark side],
// ROD_COL's first rod, bamboo), never a key and never fixed, and each goes to ROD_COL's pair for the rod in hand: bamboo, ash, greenheart,
// Hollow-glass. The grip's charcoal, the reel's greys and the outline are fixed and never change. The recolour kept is the grade and level
const shRodLv=()=>typeof S!=='undefined'&&S&&S.rod||1;
function shToolCopy(s){let E=SH.tc.get(s.src);if(E)return E;const im=IMG[s.src];if(!im||!im.width)return null;
  const c=document.createElement('canvas');c.width=im.width;c.height=im.height;c.getContext('2d').drawImage(im,0,0);E={c,gr:null,gc:null};SH.tc.set(s.src,E);return E;}
function shToolCv(s,grade,lvl){const E=shToolCopy(s);if(!E)return null;const pal=Object.assign({},TOOL_PAL,METAL[grade]||{}),M=new Map();
  for(const [k,hex] of Object.entries(s.keys||{})){const to=pal[k];if(!Array.isArray(to))continue;const fr=hexRGB(hex);if(fr[0]!==to[0]||fr[1]!==to[1]||fr[2]!==to[2])M.set(wdKey(fr),to);}
  if(s.shaft&&typeof ROD_COL!=='undefined'){const pr=ROD_COL[Math.max(0,Math.min(3,(lvl||1)-1))];s.shaft.forEach((hex,i)=>{const fr=hexRGB(hex),to=pr[i];if(to&&(fr[0]!==to[0]||fr[1]!==to[1]||fr[2]!==to[2]))M.set(wdKey(fr),to);});
    grade=grade+'|'+Math.max(1,Math.min(4,lvl||1));}
  if(!M.size)return E.c;if(E.gr===grade&&E.gc)return E.gc;
  const d=E.c.getContext('2d').getImageData(0,0,E.c.width,E.c.height),D=d.data;for(let i=0;i<D.length;i+=4){if(!D[i+3])continue;const to=M.get(wdKey([D[i],D[i+1],D[i+2]]));if(to){D[i]=to[0];D[i+1]=to[1];D[i+2]=to[2];}}
  const c=document.createElement('canvas');c.width=E.c.width;c.height=E.c.height;c.getContext('2d').putImageData(d,0,0);E.gr=grade;E.gc=c;return c;}
// is this frame of a tool sprite (the player's 'farmer_axe', a friend's, the maker's figure) a row drawn per frame? The sheet drawn for it
// knows the plan it was composed with (SH.cvP: wdSheets notes it; the maker's figure: SH.pvc, the row it composed last); a row is drawn per
// frame only where that plan covers it with the tool's set. -> {S: the set, row, f, tip} or null (today's stamp)
function shToolAt(nm,dir,f){const m=SPR[nm];if(!m||!m.toolKind||!m.clips||!m.clips.thrust)return null;const C=m.clips.thrust[dir];if(!C)return null;
  const row=C[0],t='_'+m.toolKind;f=f|0;let P=null;
  if(SH.pv){const V=SH.pvc;if(V&&V.t===t&&V.row===row)P=V.P;}else{const im=IMG[m.src];P=im&&typeof im==='object'&&SH.cvP.get(im)||null;}
  if(!P||!P.tl||!P.tl[t]||!shCov(P,t,row,f))return null;
  const B=SH.body[P.bd],T=B&&B.tools&&B.tools[t],tr=T&&T.tip&&T.tip[row],tip=Array.isArray(tr)&&Array.isArray(tr[f])&&tr[f].length===2?tr[f]:null;
  return {S:P.tl[t],row,f,tip};}
// draw it: 'back' the smear if its z is 'back', then the back part; 'front' the front part, then the smear if its z is 'top'. Returns the tip
// (where hitFx throws the chips): the drawn edge, in her cell, never today's reach into the next tile
// (P1 B4 hoe) the tools whose drawn frames carry their own hit: the hoe's strike and drag draw its clods, its trough and its lip, so hitFx's
// clods (HIT_FX.hoe at the tip) would be a second set over the drawn bite. Its tip is noted (SH.own) and hitFx throws none from it; the
// square is tilled and bursts as before (doTill), and on any row of today's hitFx throws as it always has
// (P1 B4 axe S and N) the axe's drawn hit is its bite (the cut and the chips): hitFx throws none from a tip whose frame draws it, and
// throws as before from every other (the axe E and W, and the S and N swings that hit no stump the bite fits)
const SH_OWNHIT={hoe:1,axe:'bite'};
// (P1 B4 can) the tools whose tip starts the engine's water: the caller draws the stream (waterStream, the pour frames 3-6) from the tip each
// layer returns (src/main.js d.player, coop.js), so the drawn can returns its tip, the rose's mouth, from one layer only, the front part's:
// the stream is drawn once a frame, over the drawn can and her body, as judge.py drew it for the critics (every drawn can frame is a front
// part, with no back part and no smear: sheet.py holds it). It still lands where the game aims it, the square in front (main.js wto), and
// the watering is the game's own (doWater). Every other tool's tip comes from both layers, as before (hitFx reads the last)
const SH_TIPAT={can:'front'};
// (P1 B4 rod) the rod's tip, the rod's last pixel, is where the engine's line starts: the caller draws the line and the float once a frame
// (fishDraw, src/main.js d.player, after both layers) from the tip the layers returned; every rod frame is a front part (no back part, no
// smear: sheet.py's locks), so both layers return the same drawn tip. The rod's frames are the fishing's (toolfx.js rodFrame), never a timer
// (P1 B4 axe S and N) bite: draw the bite part too, with the part its z names (the S front part, the N back part), before a 'top' smear
function shToolDraw(g,R,ox,oy,layer,o,bite){const S=R.S,gr=o&&o.grade||toolGrade(S.kind),lv=shRodLv(),zr=S.smear.z&&S.smear.z[R.row],z=zr&&zr[R.f];
  const br=bite&&S.bite&&S.bite.z&&S.bite.z[R.row],bz=br&&br[R.f]||null;
  const put=s=>{const c=shToolCv(s,gr,lv);if(c)g.drawImage(c,R.f*WD_FW,(R.row-12)*WD_FH,WD_FW,WD_FH,ox,oy,WD_FW,WD_FH);else if(!SH.pend)shFetch([s.src]);};   // (no copy yet: decoded again)
  if(layer==='back'){if(z==='back')put(S.smear);put(S.back);if(bz==='back')put(S.bite);}else{put(S.front);if(bz==='front')put(S.bite);if(z==='top')put(S.smear);}
  if(!R.tip||(SH_TIPAT[S.kind]&&SH_TIPAT[S.kind]!==layer))return null;const tip=[ox+R.tip[0],oy+R.tip[1]],own=SH_OWNHIT[S.kind];if(own===1||own==='bite'&&bz)SH.own.add(tip);return tip;}
// ---- (P1 B4 axe S and N) the stump the swing was drawn for. body_<f|m>.json tools._axe: "target" per row (the target's anchor from hers,
// px: S [0, 15], N [16, -17]), "over" (S: frames 5-6, drawn over the stump) and "bite" (the stump sprites the bite fits: the felled
// maple's, and the one the same in every pixel's place). SH.chop: the swing at a stump there ({o, dir, row, at, over, bite, anim})
const SH_STUMP=o=>!!o&&(o.debris==='stump'||/^stump/.test(o.spr||''));
// is she where the row was drawn to stand? (the stump's anchor and hers, in the world's pixels: sx and sz round each)
const shAt=C=>Math.round(C.o.x*PPM)-Math.round(P.x*PPM)===C.at[0]&&Math.round(C.o.z*PPM)-Math.round(P.z*PPM)===C.at[1];
// is this frame of the world's swing the chop at its stump? (the swing it started, the stump still standing, her facing and spot)
const shChopOn=C=>!!(C&&P.anim&&P.anim===C.anim&&!C.o.hide&&P.dir===C.dir&&shAt(C));
// the bite is drawn on her own sprite in the world only (never the maker's figure, a friend's, a picture), on the chop at a stump it fits
const shBiteNow=(g,nm,R)=>{const C=SH.chop;return !!(C&&C.bite&&g===ctx2&&!SH.pv&&R.S.kind==='axe'&&nm==='farmer_axe'&&R.row===C.row&&shChopOn(C));};
// a swing that will chop a stump in a facing the axe was drawn to stand for: where she stands for it (the spot), or null (today's way).
// The target is the game's own (game.js's walk-in: the nearest thing with a collision circle within 1.8 m, ahead of her); her facing is
// today's (toward it, as the act's faceTo and the walk-in's turn it), or the facing whose spot she already stands on
function shChopAt(clip,t){if(clip!=='axe'||t||P.walkTo||P.anim||!SH.pl||typeof OBJ==='undefined'||!SPR.farmer_axe)return null;
  if(P.weaponSwing&&performance.now()<(P.weaponSwingT||0))return null;   // (a weapon swing in the mine)
  const B=SH.body[SH.pl.bd],T=B&&B.tools&&B.tools._axe;if(!T||!T.target)return null;
  let best=null,bd=1.8;for(const o of OBJ){if(!o.col||o.hide)continue;const dx=o.col.x-P.x,dz=o.col.z-P.z,d=Math.hypot(dx,dz);if(d>bd||d<.01)continue;
    if((dx*P.fx+dz*P.fz)/d<.6)continue;best=o;bd=d;}
  if(!SH_STUMP(best))return null;
  const spot=dir=>{const C=SPR.farmer_axe.clips.thrust[dir],row=C&&C[0],at=T.target[row];if(!Array.isArray(at)||!shToolAt('farmer_axe',dir,0))return null;
    return {o:best,dir,row,at,over:T.over&&T.over[row]||null,bite:Array.isArray(T.bite)&&T.bite.includes(best.spr),
      x:(Math.round(best.x*PPM)-at[0])/PPM,z:(Math.round(best.z*PPM)-at[1])/PPM};};
  const S_=spot('S'),N_=spot('N'),on=C=>C&&Math.hypot(P.x-C.x,P.z-C.z)<.02;if(on(S_))return S_;if(on(N_))return N_;
  const d=dirOf(best.x-P.x,best.z-P.z);return d==='S'?S_:d==='N'?N_:null;}
// facing S her spot is inside the stump's collision circle (0.37 m from its middle, the circle 0.3-0.36 m round her 0.3 m): the walk
// there and her moves after it keep her where she is, never pushed out and never let closer, until she is outside the circle again
function shRelax(C){const c=C.o.col;if(!c)return;const d=Math.hypot(C.x-c.x,C.z-c.z);SH.relax=d<c.r+.3?{c,o:C.o,r0:c.r,d,done:false}:null;}
// ---- a reset layer's colour map: each slot's keys go to the look's colour of that slot through v2's ramp (the hair through hairV2);
// a slot at its first pick, or left unset, keeps the art's own colours. The outline and the fixed colours never change; a derived colour
// (the blush, the lip) is mixed again from its slot's new step
const shMix=(a,b,t)=>[0,1,2].map(i=>Math.round(a[i]+(b[i]-a[i])*t));
function shMaps(w,L){const s=L.sh,ks=Object.keys(s.keys),cs=ks.map(k=>wdCol(w,s.keys[k].look)||''),sig=L.name+'|'+cs.join(',');let r=SH.maps.get(sig);if(r)return r;
  const M=new Map();ks.forEach((k,i)=>{const K=s.keys[k],v=cs[i];if(!v||v===K.first)return;const R=wdRamp2(v,K.kind==='skin'?'skin':K.kind==='hair'?'hair':'cloth');
    for(const [hex,st] of K.steps)M.set(wdKey(hexRGB(hex)),R[Math.max(1,Math.min(5,st|0))]||R[3]);
    for(const d of s.derive)if(d[1]===k)M.set(wdKey(hexRGB(d[0])),shMix(R[d[2]]||R[3],hexRGB(d[3]),+d[4]||0));});
  r={M,D:new Map()};if(SH.maps.size>200)SH.maps.clear();SH.maps.set(sig,r);return r;}
// the body's face anchors for a reset frame ([cx, eye row, flags, torso top], as WD_ANC's)
// (a tool's rows 12-15: its own, body_<f|m>.json tools[tool].anc, as WD_ANC keeps 4 rows a tool; else the body's plain rows)
function shAnc(P,tool,row,col){if(!shCov(P,tool,row,col))return null;const B=SH.body[P.bd];if(!B)return null;const T=tool&&row>=12&&row<16&&B.tools&&B.tools[tool]&&B.tools[tool].anc;
  const R=T&&T[row]||B.anc&&B.anc[row],A=R&&R[col];return Array.isArray(A)&&A.length===4?A:null;}
// the reset sample's costume for a body, at its first picks (P1_ROLLOUT §5.6), for the creator and the tests
function shSampleLook(bd){const B=SH.body[bd];return B&&B.look?JSON.parse(JSON.stringify(B.look)):null;}
// ---- the default look (P1_ROLLOUT §5.6): a new character's default on the female body is her sample costume, at its first picks; the male
// body's stays today's until his costume is approved. Only in a new game's maker, and only while the look is a default one, untouched: as the
// body is picked (or the maker opens on it), today's default worn on the female body becomes hers, and hers on the male body today's again.
// Any other look (one you've changed, or one kept from before that isn't exactly a default) and the wardrobe of a game in play are never
// changed, and a save is never touched
const shSig=w=>{const o=wdClean(w);wdSplit(o);return wdEnc(o);};   // (a look as the maker holds it: tidied and split as wdSync splits it)
function shDefLook(){if(!SH.on||!SH.idx||typeof WDU==='undefined'||!WDU.on||WDU.edit||!S.look||!S.look.w)return false;const her=shSampleLook('f');if(!her)return false;
  const today=wdMigrate(Object.assign({},LOOK_DEF)),cur=shSig(S.look.w),f=S.look.body==='f',to=f&&cur===shSig(today)?her:!f&&cur===shSig(her)?today:null;if(!to)return false;
  S.look.w=to;wdSync();
  // nothing changed in the maker yet: it is the starting look (the body isn't an undo step either); else one more step to undo
  if(WDU.hist.length<2){WDU.start=wduSig();WDU.hist=[WDU.start];WDU.fut=[];}else wduPush();
  wduChanged(true);return true;}
SH.base={};
if(SH.on&&typeof WD!=='undefined'){
  // the composer's own functions, kept, each wrapped once
  SH.base={wdLayers,wdMaps,wdAnchor,wdSheets,wdFrame,wdComposeRows,wdFromLook,wdInstall};
  // the layers a reset compose draws: today's list, each swapped for its reset sheet (none missing unless shforce; the fists over a tool
  // are today's own pass), a hat's top-row cut left off
  wdLayers=function(w,tool){const out=SH.base.wdLayers(w,tool),P=SH.cur;if(!P)return out;const r=[];
    for(const l of out){if(l.kind==='toolf')continue;const nm=shNameOf(l,tool,P.bd),s=nm&&SH.spr[nm];if(!s)continue;
      let e=l.e;if(e&&e.flags&&e.flags.includes('hatTop'))e=Object.assign({},e,{flags:e.flags.filter(f=>f!=='hatTop')});r.push(Object.assign({},l,{e,name:nm,m:s,sh:s}));
      // (P1 B8) its under-hair part, a layer of its own just under the hair (a piece split by facing keeps its rows on both)
      const u=shUhOf(l,tool,P.bd);if(u)r.push(Object.assign({},l,{e,name:u,m:SH.spr[u],sh:SH.spr[u],z:WD_Z.hair-1}));}
    r.sort((a,b)=>a.z-b.z);return r;};
  wdMaps=function(w,L,v2){return L&&L.sh?shMaps(w,L):SH.base.wdMaps(w,L,v2);};
  // the anchors: a reset frame's are its body's, while it is composed (SH.cur) and, for your own installed look, when it is drawn (SH.pl);
  // never inside another compose of today's art
  wdAnchor=function(tool,row,col){const P=SH.cur||SH.pl;if(P){const A=shAnc(P,tool,row,col);if(A)return A;}return SH.base.wdAnchor(tool,row,col);};
  // (the maker's figure: a row composed for it gets the look's reset frames laid over it, shOverRow below)
  wdComposeRows=function(w,tool,r0,r1,out){const p=SH.pl;if(!SH.cur)SH.pl=null;let r;try{r=SH.base.wdComposeRows.apply(this,arguments);}finally{SH.pl=p;}
    if(SH.pv&&!SH.cur&&r1===r0+1&&out&&out.length===WD_FW*9*WD_FH*4)try{shOverRow(w,tool||'',r0,out,arguments[5]);}catch(e){console.error&&console.error('reset art',e);}
    return r;};
  if(typeof fearRestMouth==='function'){const _rm=fearRestMouth;fearRestMouth=function(){if(SH.cur)return;return _rm.apply(this,arguments);};}
  if(typeof fearSprFace==='function'){const _sf=fearSprFace;fearSprFace=function(nm,row,f){if(SH.pl&&typeof nm==='string'&&nm.startsWith('farmer')&&shCov(SH.pl,nm.slice(6),row,f))return null;return _sf.apply(this,arguments);};}
  // ---- (P1 B8) the face items on a reset face. Today's painters (src/face378.js) hang on today's face: eyes two px wide on the anchor's row,
  // the mouth six rows under it, and skin told by today's base colours. Her reset face is another drawing (the body's anchor is her axis and
  // her lash row: lashes on row 0, the eye three rows under it, four px wide, mirrored about the axis itself; her nose's shade on row 4, her
  // mouth's corners on row 5 and her lip on row 6; side on the eye 4-6 px forward of the axis and the mouth 8), and its skin is the reset
  // base's own key. So on a reset frame each item is painted from its own list for that face (SH_FACE), with the same helpers (wdfCtx: P, M,
  // U, fill, the contrast modes) over the reset base's skin (its key's steps as the look draws them; her blush is skin, her lip and her eyes
  // are not) and M mirroring about the axis. An item with no list here is not painted on a reset frame (never at today's places). An eye
  // item is left off a blinking frame (her lids are drawn shut there). Her brows are drawn in her hair's sheet, so the brow shapes wait
  // for them to move to the base
  const SH_FACE={},shF=(k,f,s)=>{SH_FACE[k]=[f,s];},LA2=WDF_LASH,WH2=[180,203,206];SH.face=SH_FACE;
  const shEyeC=(H,c)=>c==='lid'?H.K.S[1]:c==='wh'?WH2:c;
  const shEye=(F,Sd)=>[H=>{if(H.shut)return;for(const [dx,dy,c] of F)H.M(dx,dy,shEyeC(H,c));},H=>{if(H.shut)return;for(const [u,dy,c] of Sd)H.U(u,dy,shEyeC(H,c));}];
  for(const [id,F,Sd] of [
    ['long',[[-6,-1,LA2],[-4,-1,LA2]],[[7,0,LA2],[6,-1,LA2]]],
    ['wide',[[-5,3,'wh'],[-2,3,'wh']],[[4,3,'wh']]],
    ['cat',[[-6,-1,LA2],[-7,0,LA2],[-2,3,'lid']],[[3,0,LA2],[3,-1,LA2]]],
    ['droopy',[[-6,2,LA2]],[[3,1,LA2]]],
    ['stare',[[-5,3,'wh'],[-4,3,'wh'],[-3,3,'wh'],[-2,3,'wh']],[[4,3,'wh'],[5,3,'wh'],[6,3,'wh']]]]){const [f,sd]=shEye(F,Sd);shF('eyes:'+id,f,sd);}
  const shLine=(F,Sd)=>[H=>{if(H.shut)return;const L=H.K.liner;for(const [dx,dy,k] of F)H.M(dx,dy,L[k],null,'d56');},H=>{if(H.shut)return;const L=H.K.liner;for(const [u,dy,k] of Sd)H.U(u,dy,L[k],null,'d56');}];
  for(const [id,F,Sd] of [
    ['wing',[[-6,0,1],[-5,0,1],[-4,0,1],[-3,0,1],[-6,-1,1],[-5,-1,1]],[[4,0,1],[5,0,1],[6,0,1],[3,0,1],[3,-1,1]]],
    ['kohl',[[-6,0,1],[-5,0,1],[-4,0,1],[-3,0,1],[-5,3,1],[-2,3,1],[-4,4,1],[-3,4,1]],[[4,0,1],[5,0,1],[6,0,1],[4,3,1],[5,4,1],[6,4,1]]],
    ['graphic',[[-6,-1,1],[-5,-1,1],[-4,-1,1],[-3,-1,1],[-6,0,0],[-5,0,0],[-4,0,0],[-3,0,0]],[[4,-1,1],[5,-1,1],[6,-1,1],[4,0,0],[5,0,0],[6,0,0]]],
    ['drip',[[-5,3,1],[-5,4,1],[-5,5,1],[-5,6,2]],[[5,4,1],[5,5,1],[5,6,2]]]]){const [f,sd]=shLine(F,Sd);shF('liner:'+id,f,sd);}
  const shShadow=(F,Sd)=>[H=>{const C=H.K.shadow;for(const [dx,dy,k] of F)if(!(H.shut&&dy<0))H.M(dx,dy,C[k],'skin','c40');},H=>{const C=H.K.shadow;for(const [u,dy,k] of Sd)if(!(H.shut&&dy<0))H.U(u,dy,C[k],'skin','c40');}];
  for(const [id,F,Sd] of [
    ['wing',[[-6,-1,2],[-5,-1,3],[-4,-1,3],[-3,-1,3]],[[3,-1,2],[4,-1,3],[5,-1,3],[6,-1,3]]],
    ['halo',[[-5,-1,3],[-4,-1,3],[-4,4,3],[-3,4,3]],[[5,-1,3],[6,-1,3],[5,4,3]]],
    ['bruised',[[-5,4,1],[-4,4,1],[-3,4,1],[-2,4,2],[-4,5,2],[-3,5,2]],[[4,4,1],[5,4,1],[6,4,1],[5,5,2]]]]){const [f,sd]=shShadow(F,Sd);shF('shadow:'+id,f,sd);}
  {const [f,sd]=wdfLips([[-1,5,1],[2,5,1],[0,6,1],[1,6,1]],[[8,5,1]]);shF('lips:tint',f,sd);}
  {const [f,sd]=wdfLips([[-1,5,1],[2,5,1],[0,5,2],[1,5,2],[0,6,3],[1,6,3]],[[7,5,1],[8,5,2],[8,6,3]]);shF('lips:full',f,sd);}
  {const [f,sd]=wdfBlush([[-7,4,2],[-6,4,3],[-5,4,3],[-6,5,2],[-5,5,2]],[[2,4,2],[3,4,3],[4,4,3],[3,5,2]]);shF('blush:wide',f,sd);}
  {const [f,sd]=wdfBlush([[-7,3,3],[-6,3,3],[-7,4,2],[-6,4,2]],[[2,3,3],[3,3,3],[2,4,2]]);shF('blush:high',f,sd);}
  shF('mole:cheek',H=>H.P(-6,5,H.K.mole,'skin','d64'),H=>{if(H.f>0)H.U(3,5,H.K.mole,'skin','d64');});
  {const [f,sd]=wdfScar([[-4,-2,'r'],[-4,-1,'r'],[-4,4,'r'],[-4,5,'r'],[-4,6,'r'],[-3,5,'g'],[-3,6,'g']],[[5,-1,'r'],[5,4,'r'],[5,5,'r']],[]);shF('scar:eye',f,sd);}
  {const [f,sd]=wdfScar([[3,4,'r'],[4,5,'r'],[5,6,'r'],[3,5,'g'],[4,6,'g']],[],[[3,4,'r'],[4,5,'r'],[3,5,'g']]);shF('scar:cheek',f,sd);}
  // face paint: over her face's skin, a cool step on its shaded right side, under her lashes' row and on her chin
  const shFill=(H,fn,c,m)=>H.fill((dx,dy,k)=>dy>=-6&&dy<=8&&(H.side?dx*H.f>=0:dx>=-8&&dx<=6)?fn(H.side?dx*H.f:dx,dy,k):null,c,'skin',m);
  const shPK=(H,A,dx,dy,k)=>(!H.side&&dx>=4)||dy===-1||dy>=7?wdfCool(A,k-1):k;
  shF('paint:skull',H=>{const A=H.K.paint,B=H.K.paint2;shFill(H,(dx,dy,k)=>shPK(H,A,dx,dy,k),A);for(let dy=-1;dy<=4;dy++)for(let dx=-6;dx<=-2;dx++)if(!((dy===-1||dy===4)&&(dx===-6||dx===-2)))H.M(dx,dy,B[dy===-1||dy===4?1:0],'skin');
      H.P(0,4,B[0],'skin');H.P(1,4,B[0],'skin');for(let dx=-2;dx<=3;dx++)H.P(dx,5,B[1],'opaque');for(const dx of [-2,0,1,3])H.P(dx,6,B[1],'opaque');},
    H=>{const A=H.K.paint,B=H.K.paint2;shFill(H,(u,dy,k)=>shPK(H,A,u,dy,k),A);for(let dy=-1;dy<=4;dy++)for(let u=3;u<=7;u++)if(!((dy===-1||dy===4)&&(u===3||u===7)))H.U(u,dy,B[dy===-1||dy===4?1:0],'skin');
      for(let u=6;u<=8;u++)H.U(u,5,B[1],'opaque');H.U(7,6,B[1],'opaque');});
  shF('paint:grin',H=>{const B=H.K.paint2;for(let dx=-5;dx<=-2;dx++)H.P(dx,5,B[1],'skin','d48');for(let dx=3;dx<=6;dx++)H.P(dx,5,B[1],'skin','d48');for(const dx of [-4,5]){H.P(dx,4,B[1],'skin','d48');H.P(dx,6,B[1],'skin','d48');}},
    H=>{const B=H.K.paint2;for(let u=4;u<=7;u++)H.U(u,5,B[1],'skin','d48');H.U(5,4,B[1],'skin','d48');H.U(5,6,B[1],'skin','d48');});
  shF('paint:tears',H=>{const A=H.K.paint,dk=wdLuma(H.K.S[3])<120;for(const [dx,dy,k] of [[-4,4,3],[-4,5,2],[-4,6,2],[-5,6,1],[4,4,3],[4,5,2],[4,6,2],[4,7,1]])H.P(dx,dy,A[dk?Math.min(4,k+2):k],'skin',dk?'l36':'c48');},
    H=>{const A=H.K.paint,dk=wdLuma(H.K.S[3])<120;for(const [u,dy,k] of [[5,4,3],[5,5,2],[5,6,2],[4,6,1]])H.U(u,dy,A[dk?Math.min(4,k+2):k],'skin',dk?'l36':'c48');});
  shF('paint:mask',H=>{const B=H.K.paint2;shFill(H,(dx,dy,k)=>{const t=-1-((dx*5+3)%3===0?1:0),b=4+((dx*7+1)%3===0?1:0);return dy>=t&&dy<=b?k:null;},B,'d40');},
    H=>{const B=H.K.paint2;shFill(H,(u,dy,k)=>{if(u<2)return null;const t=-1-((u*5+3)%3===0?1:0),b=4+((u*7+1)%3===0?1:0);return dy>=t&&dy<=b?k:null;},B,'d40');});
  shF('paint:half',H=>{const A=H.K.paint;shFill(H,(dx,dy,k)=>dx<=0?shPK(H,A,dx,dy,k):null,A);},H=>{if(H.f<0)return;const A=H.K.paint;shFill(H,(u,dy,k)=>shPK(H,A,u,dy,k),A);});
  shF('paint:jester',H=>{const A=H.K.paint,B=H.K.paint2;shFill(H,(dx,dy,k)=>shPK(H,A,dx,dy,k),A);H.P(0,4,B[3],'skin');H.P(1,4,B[2],'skin');for(let dx=-1;dx<=2;dx++)H.P(dx,5,B[2],'opaque');H.P(0,6,B[3],'opaque');H.P(1,6,B[3],'opaque');
      for(const [dx,dy] of [[-4,4],[-5,5],[-3,5],[-4,6]])H.M(dx,dy,B[2],'skin');},
    H=>{const A=H.K.paint,B=H.K.paint2;shFill(H,(u,dy,k)=>shPK(H,A,u,dy,k),A);H.U(8,5,B[2],'opaque');H.U(8,6,B[3],'opaque');for(const [u,dy] of [[5,4],[4,5],[6,5],[5,6]])H.U(u,dy,B[2],'skin');});
  shF('tattoo:tear',H=>{const T=H.K.tattoo;H.P(-5,4,T[1],'skin','d72');H.P(-5,5,T[0],'skin','d72');H.P(-4,5,T[1],'skin','d56');},H=>{if(H.f<0)return;const T=H.K.tattoo;H.U(5,4,T[1],'skin','d72');H.U(5,5,T[0],'skin','d72');});
  if(WDF['tattoo:armband'])shF('tattoo:armband',WDF['tattoo:armband'].f,WDF['tattoo:armband'].s);
  {const [f,sd]=wdfPin([[-4,-3,'3'],[-4,-2,'c'],[-4,-1,'2']],[[4,-2,'3'],[4,-1,'c']],[]);shF('pbrow:bar',f,sd);}
  // the reset face's colours: today's ramps for the makeup (wdfCols), the skin the reset base's own key as this look draws it
  const shFaceCols=(w,bd)=>{const n='pl_base_'+bd,B=SH.spr[n];if(!B||!B.keys||!B.keys.skin)return null;const K=wdfCols(w,false),Mp=shMaps(w,{sh:B,name:n}).M,st={},skb=new Map(),I={1:0,2:1,3:3,4:4};
    for(const [hex,v] of B.keys.skin.steps){const c=hexRGB(hex);st[v]=Mp.get(wdKey(c))||c;skb.set(wdKey(c),I[v]===undefined?3:I[v]);}
    for(const d of B.derive||[])if(d[1]==='skin'&&d[2]===3)skb.set(wdKey(hexRGB(d[0])),2);
    if(!st[1]||!st[2]||!st[3]||!st[4])return null;return Object.assign({},K,{S:[st[1],st[2],wdfMix(st[2],st[3],.5),st[3],st[4]],skb,hb:new Set()});};
  if(WD.facePass){const _fp=WD.facePass;WD.facePass=function(w,tool,r0,r1,a,dst,W,X0,o){const P=SH.cur;if(!P||(o&&(o.k>1||o.a1||o.v2)))return _fp.apply(this,arguments);
      const items=[];for(const p of WDF_ORDER){const id=w.it[p],d=id&&SH_FACE[p+':'+id];if(d)items.push(d);}if(!items.length)return;const K=shFaceCols(w,P.bd);if(!K)return;
      const EY=new Set([[180,203,206],[254,249,240]].map(wdKey));
      for(let row=r0;row<r1;row++){const dir=WD_ROWDIR[row];if(!dir||dir==='N')continue;
        for(let col=0;col<9;col++){const fx0=col*WD_FW-X0;if(fx0+WD_FW<=0||fx0>=W)continue;const A=wdAnchor(tool,row,col);if(!A||(A[2]&6)||!shCov(P,tool,row,col))continue;
          const H=wdfCtx(a,dst,W,fx0,(row-r0)*WD_FH,A,dir,K);H.M=(dx,dy,c,o2,m)=>{H.P(dx,dy,c,o2,m);H.P(-dx,dy,c,o2,m);};
          // her eyes are open where the pixel under her lashes is a white or her eye's light (a blink draws skin there)
          const e1=H.raw(H.cx+(H.side?5*H.f:-5),H.hy+1),e2=H.raw(H.cx+(H.side?4*H.f:-4),H.hy+1);H.shut=!((e1&&EY.has(wdKey(e1)))||(e2&&EY.has(wdKey(e2))));
          for(const d of items){const fn=H.side?d[1]:d[0];if(fn)try{fn(H);}catch(e){}}}}};}
  // compose one reset frame (or a whole row) of a look into rgba out
  const shCompose=(P,w,tool,row,c0,n,out)=>{SH.cur=P;try{SH.base.wdComposeRows(w,tool,row,row+1,out,null,{x0:c0*WD_FW,w:n*WD_FW});}finally{SH.cur=null;}};
  // the maker's and the wardrobe's figure (wardui378's wduPreview composes the one row it shows, 9 frames wide, with wdComposeRows): each of
  // the look's reset frames in that row composed as wdSheets composes it and put in its place, so the figure is what the world draws after
  // Drive. Its sheets are fetched the first time (the figure is composed again when they're in); the fists over a tool stay today's
  // A tool row drawn per frame: its fists left out of the figure's fist row (fout) and noted (SH.pvc) for the figure's toolOverlay
  const shOverRow=(w,tool,row,out,fout)=>{SH.pvc=null;let P=null;try{P=shPlan(w);}catch(e){}if(!P)return;let m=0;for(let c=0;c<9;c++)if(shCov(P,tool,row,c))m|=1<<c;if(!m)return;
    if(!shReady(P)){shFetch(P.srcs);return;}const W=WD_FW*9;shUse(P);
    if(m===511){const d=new ImageData(W,WD_FH);shCompose(P,w,tool,row,0,9,d.data);out.set(d.data);}
    else for(let c=0;c<9;c++)if(m>>c&1){const d=new ImageData(WD_FW,WD_FH);shCompose(P,w,tool,row,c,1,d.data);for(let y=0;y<WD_FH;y++)out.set(d.data.subarray(y*WD_FW*4,(y+1)*WD_FW*4),(y*W+c*WD_FW)*4);}
    if(tool&&P.tl[tool]){for(const p of shParts(P.tl[tool]))shToolCopy(P.tl[tool][p]);if(fout&&fout.length===out.length)for(let c=0;c<9;c++)if(m>>c&1)for(let y=0;y<WD_FH;y++)fout.fill(0,(y*W+c*WD_FW)*4,(y*W+(c+1)*WD_FW)*4);
      SH.pvc={t:tool,row,P};}};
  if(typeof wduPreview==='function'){const _pv=wduPreview;wduPreview=function(){SH.pv=true;try{return _pv.apply(this,arguments);}finally{SH.pv=false;}};}
  // the default look in a new game's maker (shDefLook): when it opens, and each time the body is picked
  if(typeof wduOpen==='function'&&typeof wduIdMark==='function'){
    const _op=wduOpen;wduOpen=function(){SH.opening=true;let r;try{r=_op.apply(this,arguments);}finally{SH.opening=false;}try{shDefLook();}catch(e){console.error&&console.error('reset art',e);}return r;};
    const _im=wduIdMark;wduIdMark=function(){const r=_im.apply(this,arguments);if(!SH.opening&&WDU.on)try{shDefLook();}catch(e){console.error&&console.error('reset art',e);}return r;};}
  // the sheets of a look: today's, then each reset frame composed over its place (a row drawn whole is composed in one go)
  wdSheets=function(w,tools,o){const res=SH.base.wdSheets(w,tools,o);if(o&&(o.v2||o.src||o.k>1))return res;let P=null;try{P=shPlan(w);}catch(e){}
    if(!P)return res;if(!shReady(P)){shFetch(P.srcs);return res;}shUse(P);
    try{// each reset frame composed once ([x, y, ImageData]), then laid on every canvas it belongs to
      const comp=(tool,r,m)=>{const out=[];if(m===511){const d=new ImageData(WD_FW*9,WD_FH);shCompose(P,w,tool,r,0,9,d.data);out.push([0,r*WD_FH,d]);return out;}
        for(let c=0;c<9;c++)if(m>>c&1){const d=new ImageData(WD_FW,WD_FH);shCompose(P,w,tool,r,c,1,d.data);out.push([c*WD_FW,r*WD_FH,d]);}return out;};
      const walk=[];for(let r=0;r<29;r++){const m=P.per[''][r]|0;if(m)walk.push([r,comp('',r,m)]);}
      for(const t of tools){const s=res[t];if(!s||!s.c)continue;const g=s.c.getContext('2d');for(const [r,L] of walk)if(!t||r<12||r>=16)for(const [x,y,d] of L)g.putImageData(d,x,y);
        if(t)for(let r=12;r<16;r++){const m=P.per[t][r]|0;if(m)for(const [x,y,d] of comp(t,r,m))g.putImageData(d,x,y);}
        // (P1 B4) a tool row drawn per frame: no fists over it (the drawn fists hold the drawn haft), its tool sheets copied; the sheet
        // notes its plan, so toolOverlay knows its rows wherever it is drawn (your sprite, a friend's)
        if(t&&P.tl[t]){let any=0;for(let r=12;r<16;r++){const m=P.per[t][r]|0;any|=m;if(m&&s.f){const gf=s.f.getContext('2d');for(let c=0;c<9;c++)if(m>>c&1)gf.clearRect(c*WD_FW,r*WD_FH,WD_FW,WD_FH);}}
          if(any)for(const p of shParts(P.tl[t]))shToolCopy(P.tl[t][p]);}
        SH.cvP.set(s.c,P);}
      Object.defineProperty(res,'__sh',{value:P,enumerable:true,configurable:true});}catch(e){console.error&&console.error('reset art',e);}
    return res;};
  // one frame (the wardrobe's preview, the HUD face): a reset frame where the look has one (never a thumbnail atlas's read). A frame of
  // your installed look is read back from the sheet installed for it (the same composer, the same pixels), so the HUD face, asked again at
  // each new expression, needs no reset sheet once they've been let go
  const shInstFrame=(w,tool,row,col)=>{const I=SH.inst[tool],m=SPR['farmer'+tool];if(!I||!m||IMG[m.src]!==I.c||I.sig!==wdSig(w)+'|'+SH.ver)return null;
    return I.c.getContext('2d').getImageData(col*WD_FW,row*WD_FH,WD_FW,WD_FH);};
  wdFrame=function(w,tool,row,col,src,o){if(!src&&!(o&&(o.v2||o.k>1))){let P=null;try{P=shPlan(w);}catch(e){}
      if(P&&shCov(P,tool,row,col)){if(!o){const d=shInstFrame(w,tool||'',row,col);if(d)return d;}
        if(!shReady(P)){shFetch(P.srcs);}else{shUse(P);SH.cur=P;try{return SH.base.wdFrame.apply(this,arguments);}finally{SH.cur=null;}}}}
    return SH.base.wdFrame.apply(this,arguments);};
  // your look as installed: its reset frames' anchors serve the sprite's drawing (the HUD face's cut, the breath); each sheet installed
  // with reset frames is noted with the look it was composed for (wdFrame reads frames back from it)
  wdInstall=function(set,tools){const r=SH.base.wdInstall.apply(this,arguments);if(set&&set.__sh!==undefined)SH.pl=set.__sh;else if(set&&tools&&tools.includes(''))SH.pl=null;
    for(const t of tools||[]){const s=set&&set[t];if(s&&s.c&&set.__sh)SH.inst[t]={c:s.c,sig:wdSig(S.look.w)+'|'+SH.ver};else delete SH.inst[t];}
    if(typeof FEAR!=='undefined'&&FEAR.faces){FEAR.faces.clear();FEAR.faceKey=null;}return r;};
  // a friend's look carries the body their game sends
  wdFromLook=function(look){const w=SH.base.wdFromLook.apply(this,arguments);try{const b=look&&look.body;if(w&&(b==='f'||b==='m'))w.body=b;}catch(e){}return w;};
  // (P1 B4) the tools: a row drawn per frame (shToolAt) gets the drawn tool, its tip and no fists; any other, today's stamp and fists. The
  // grip table (farmer_<tool>.json tool) is never changed: today's stamps, the weapon swing's and every other tool's read it as before
  if(typeof toolOverlay==='function'){const _to=toolOverlay;SH.base.toolOverlay=_to;
    toolOverlay=function(g,nm,dir,f,ox,oy,layer,o){let R=null;try{R=shToolAt(nm,dir,f);}catch(e){}if(!R)return _to.apply(this,arguments);
      // (P1 B4 axe S and N) the bite: o.bite forces it (the tests), else only on the chop at a stump it fits; her front part in the world is
      // noted for the draw over the stump (below)
      let bite=false;try{bite=o&&o.bite!==undefined?!!o.bite:shBiteNow(g,nm,R);}catch(e){}
      if(g===ctx2&&layer==='front'&&!SH.pv&&nm==='farmer_'+R.S.kind)SH.last={st:SH.stamp,R,ox,oy,o,bite};
      return shToolDraw(g,R,ox,oy,layer,o,bite);};}
  if(typeof fistOverlay==='function'){const _fo=fistOverlay;SH.base.fistOverlay=_fo;
    fistOverlay=function(g,nm,dir,f){let R=null;try{R=shToolAt(nm,dir,f);}catch(e){}if(R)return;return _fo.apply(this,arguments);};}
  // (P1 B4 hoe) hitFx: no clods from the tip of a row whose drawn frames carry their own (SH_OWNHIT); every other tip as before
  if(typeof hitFx==='function'){const _hf=hitFx;SH.base.hitFx=_hf;
    hitFx=function(g,kind,tip,f){if(tip&&SH.own.has(tip))return;return _hf.apply(this,arguments);};}
  // (P1 B4 axe S and N) a swing at a stump in a facing drawn for one: the game walks her to the spot first (its own short walk, any input
  // cancels it), puts her facing the way the row was drawn, then swings. The game's own walk-in (game.js) is passed over for it (it would
  // walk her on to today's 0.64 m from the stump's middle: facing N that is off the spot). A walk that can't get her there swings today's way
  SH.stamp=0;SH.chop=null;SH.relax=null;SH.last=null;
  if(typeof startAnim==='function'){const _sa=startAnim;SH.base.startAnim=_sa;
    startAnim=function(clip,dur,t,fire){let C=null;try{C=shChopAt(clip,t);}catch(e){C=null;}if(!C)return _sa.apply(this,arguments);
      const self=this,args=arguments;
      if(Math.hypot(P.x-C.x,P.z-C.z)>1e-6){shRelax(C);const W={x:C.x,z:C.z,t:0,then(){   // (turned to the stump again, as game.js's walk-in turns her)
          if(Math.hypot(P.x-C.x,P.z-C.z)<.06){P.x=C.x;P.z=C.z;faceTo(C.o.x,C.o.z);startAnim.apply(self,args);}else{SH.relax=null;faceTo(C.o.x,C.o.z);_sa.apply(self,args);}}};
        P.walkTo=W;if(SH.relax)SH.relax.w=W;return;}
      if(SH.relax&&SH.relax.o===C.o)SH.relax.done=true;
      P.dir=C.dir;P.fx=0;P.fz=C.dir==='S'?1:-1;
      const W={x:P.x,z:P.z};P.walkTo=W;let r;try{r=_sa.apply(this,arguments);}finally{if(P.walkTo===W)P.walkTo=null;}   // (game.js's walk-in passed over)
      SH.chop=P.anim?Object.assign(C,{anim:P.anim}):null;return r;};}
  if(typeof collide==='function'){const _co=collide;SH.base.collide=_co;
    collide=function(p,r){const X=SH.relax;if(p!==P||!X)return _co.apply(this,arguments);const c=X.c,d=Math.hypot(p.x-c.x,p.z-c.z);
      if(!X.done&&P.walkTo!==X.w)X.done=true;   // (the walk there ended or was cancelled)
      if(X.o.hide||X.done&&d>=X.r0+r-1e-6){SH.relax=null;return _co.apply(this,arguments);}
      const was=c.r;c.r=Math.min(X.r0,Math.max(0,X.d-r-1e-4));try{return _co.apply(this,arguments);}finally{c.r=was;}};}
  // facing S the stump is nearer the camera and draws over her: on the hit (tools._axe.over: 5-6) her front part, its bite and its smear
  // are drawn again just after it, from where her own draw this frame put them (SH.last), as judge.py drew the critics' stump view
  const shOverDraw=()=>{const L=SH.last,C=SH.chop;if(!L||L.st!==SH.stamp||!shChopOn(C)||!C.over||!C.over.includes(L.R.f)||L.R.row!==C.row)return;
    try{shToolDraw(ctx2,L.R,L.ox,L.oy,'front',L.o,L.bite);}catch(e){}};
  if(typeof lifeDrawables==='function'){const _ld=lifeDrawables;
    lifeDrawables=function(D,t){const r=_ld.apply(this,arguments);try{SH.stamp++;const C=SH.chop;if(C&&C.over&&shChopOn(C)&&C.o.z>P.z)D.push({z:C.o.z+1e-6,mind:1,draw:shOverDraw});}catch(e){}return r;};}
  // ?hd=1 too: the player stays 1x (no v2 sheets, no 2x layer rows); the world keeps its 2x art
  if(typeof hdLoad==='function'&&HD.on){const _hl=hdLoad;hdLoad=function(){return _hl.apply(this,arguments).then(r=>{HD.pl2=null;for(const n of Object.keys(HD.spr))if(n.startsWith('pl_'))delete HD.spr[n];return r;});};}
  // ---- what she carries hangs from her own hand (OWNER_QUEUE 87: people use their own limbs). Today's lantern hangs from a fixed hook on the
  // hip and the flashlight had a fist painted on: beside the reset body's hand, both. SH_HOLD: the free hand's fist in each frame, [x0,y0,x1,y1]
  // in the 48x64 frame, measured from her sheets (the base's skin that a long sleeve, trousers and boots leave bare); 0: that hand is behind her
  // body there, [x,y] where it is. The thing is drawn at the fist, then her own frame again over it, the fist's box alone (or, where the hand is
  // behind her, the whole of her), so her fingers close round it and nothing is a hand but her hand. No table for a body or a row: today's hook
  const R4=v=>[v,v,v,v],SH_HOLD={f:{
    0:[[13,45,17,51],[15,43,18,49],[14,45,17,51],[12,45,16,51],[13,44,17,51],[15,45,19,53],[14,46,18,53],[14,45,18,51],[15,43,18,49]],
    1:[[22,45,27,49],[30,45,34,50],[28,46,33,51],[22,45,26,51],[20,43,24,49],[14,45,18,50],[20,45,24,51],[22,45,26,51],[28,44,33,49]],
    2:[[31,45,35,51],[29,45,33,53],[30,46,34,53],[30,45,34,51],[30,43,33,49],[30,43,33,49],[29,45,32,51],[28,45,32,51],[29,44,33,51]],
    3:[[21,45,26,49],[15,45,19,50],[16,46,21,51],[23,45,27,51],[25,43,29,49],[31,45,35,50],[25,45,29,51],[23,45,27,51],[16,44,21,49]],
    4:[0,[19,44],[13,46,17,49],[13,46,16,49],[14,45,17,48],[14,45,18,48],[19,44],[20,43],[20,43]],
    5:[0,[30,45,35,49],[27,45,32,50],[13,40,18,45],[12,39,17,44],[13,38,17,44],[12,41,18,46],[13,40,18,45],[27,43,32,47]],
    6:[0,[29,44,33,47],[30,45],[30,44],[30,44],[31,43,35,47],[27,43,32,46],[26,38,30,43],[27,37,31,42]],
    7:[0,[14,45,19,49],[17,45,22,50],[31,40,36,45],[32,39,37,45],[32,38,36,45],[31,41,37,47],[31,40,36,45],[17,43,22,47]],
    8:R4([13,45,17,51]),9:R4([22,45,27,49]),10:R4([31,45,35,51]),11:R4([21,45,26,49])}};
  SH.hold=SH_HOLD;
  const shHoldAt=()=>{const q=P._fr;if(!q||q[0]!=='farmer'||q[2]!==P.dir||P.anim||S.mode==='scare')return null;const m=SPR.farmer,C=m&&m.clips&&m.clips[q[1]],v=C&&C[q[2]];if(!v)return null;
    const pl=S.look&&shPlan(S.look.w),T=pl&&SH_HOLD[pl.bd],b=T&&T[v[0]]&&T[v[0]][q[3]|0];const I=SH.inst[''];if(!b||!I||IMG[m.src]!==I.c||!shCov(pl,'',v[0],q[3]|0))return null;
    const LN=typeof actLean==='function'?actLean():[0,0],up=typeof porchLift==='function'&&!S.room?porchLift(P.x,P.z):0,hid=b.length===2;
    return {q,b,hid,x:hid?b[0]:(b[0]+b[2])>>1,y:hid?b[1]:b[3],m,LN,up};};
  const shHip=fn=>{const h=shHoldAt();if(!h)return fn(null);const d=P.dir,b=h.b,a=LANTERN_HIP[d],LH=typeof LI_HAND!=='undefined'?LI_HAND:null,c=LH&&LH[d];const ox=h.x-h.m.ax+h.LN[0],oy=-h.m.ay+h.LN[1]-h.up;
    LANTERN_HIP[d]=[ox,h.y+oy];if(LH)LH[d]=[ox,oy+(h.hid||d==='S'?h.y:(b[1]+b[3])>>1)];
    const own=typeof LI_OWNFIST!=='undefined',o0=own&&LI_OWNFIST;if(own)LI_OWNFIST=true;try{return fn(h);}finally{LANTERN_HIP[d]=a;if(LH)LH[d]=c;if(own)LI_OWNFIST=o0;}};
  if(typeof lanternPos==='function'){const _lp=lanternPos;lanternPos=function(){return shHip(()=>_lp.apply(this,arguments));};}
  if(typeof lanternDraw==='function'){const _ld=lanternDraw;lanternDraw=function(g){return shHip(h=>{const r=_ld.apply(this,arguments);if(!h||g!==ctx2||!lanternShown())return r;
    const X=sx(P.x)+h.LN[0],Y=sz(P.z)-h.up+h.LN[1],x0=Math.round(X-h.m.ax),y0=Math.round(Y-h.m.ay),q=h.q,b=h.b;
    g.save();g.beginPath();if(h.hid)g.rect(x0,y0,48,64);else g.rect(x0+b[0],y0+b[1],b[2]-b[0]+1,b[3]-b[1]+1);g.clip();try{drawSpr(q[0],X,Y,q[1],q[2],q[3]);}finally{g.restore();}return r;});};}
}
