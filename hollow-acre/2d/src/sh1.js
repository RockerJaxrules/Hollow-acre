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
     fishing drives its frames, toolfx.js rodPose). Any other tool row is today's, body and stamp, whole;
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
     sample costume, on the male body his own (P1_ROLLOUT §5.6: his tee, trousers and boots, tousled hair). Saves are never changed.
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
      const fr={};for(const r in e.frames||{})fr[+r]=e.frames[r]|0;SH.spr[n]={src:e.src,fw:48,fh:64,ax:24,ay:60,rows:e.rows||[0,29],frames:fr,keys:e.keys||{},derive:e.derive||[],brim:e.brim};   // (brim: the mark of the shade under a hat's brim, head3.js)
      if(typeof e.tool==='string')Object.assign(SH.spr[n],{kind:e.tool,part:e.part,z:e.z||null,shaft:Array.isArray(e.shaft)&&e.shaft.length===2?e.shaft:null,cell:Array.isArray(e.cell)&&e.cell.length===2?e.cell:null});}   // (a per-frame tool sheet: its kind, its part, the smear's z, the rod's shaft, a kind's own cell)
    return Promise.all(Object.entries(L.body||{}).map(([b,src])=>typeof src!=='string'?null:fetch(src+'?b='+BUILD_ID).then(r=>r.ok?r.json():null).catch(()=>null)
      .then(d=>{if(d&&d.body===b&&d.v===1)SH.body[b]=d;})));}).then(()=>{SH.idx=true;shClips();shIcons();SH.ver++;SH.plans.clear();SH.maps.clear();if(typeof WD!=='undefined')WD.sheets.clear();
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
// (P1 B6) bald: a look without hair has no hair layer, but the brows live in the hair's sheets. Where the body has a sheet for it, pl_hair_bald (his brows;
// her brows and her head without her bob's shadow), that sheet is worn as the hair of such a look; the list is unchanged for every other look
const SH_BALD={id:'bald',cat:'hair',pos:'hair',label:'Bald',layer:'pl_hair_bald',v:'head',slots:['hair'],tags:['short'],flags:[],legacy:{style:'bald'}};
function shBald(L,w,bd){const h=wdGet(w,'hair'),m=SH.spr['pl_hair_bald_'+bd];if(!m||!h||h.id!=='bald'||h.layer||L.some(l=>l.kind==='hair'))return L;
  const o=L.slice(),i=o.findIndex(l=>l.z>WD_Z.hair);o.splice(i<0?o.length:i,0,{e:SH_BALD,name:'pl_hair_bald',z:WD_Z.hair,kind:'hair',m});return o;}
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
// ---- (OWNER_QUEUE 152) the axe and the pick swing by the height of what they strike. The swing at the ground is a tool sheet's rows 12-15; the low one (a
// stump, a rock) lies on rows 4-7 and the tall one (a standing tree) on 16-19, which nothing ever drew from a tool's sheet (they held the walking sheet's
// run and act). A file holds the blocks it has art for one after the other (index.json "rows": [12,16,4,8,16,20]); each is a clip of the tool's
// sprite, 'low' and 'tall' beside 'thrust'. A body whose sheets have no such rows swings the one it has. The rod's: 'low' waits, answers the bite and lands
// the catch, 'tall' winds it in (toolfx.js rodPose)
const SH_CLIP={low:4,tall:16},SH_OWN={_axe:[12,4,16],_pick:[12,4],_rod:[12,4,16]};
const shOwn=(t,r)=>!!t&&(SH_OWN[t]||[12]).some(b=>r>=b&&r<b+4),shOwnRows=t=>(SH_OWN[t]||[12]).flatMap(b=>[b,b+1,b+2,b+3]);
const shRowAt=(s,r)=>{let n=0;for(let i=0;i+1<s.rows.length;i+=2){if(r>=s.rows[i]&&r<s.rows[i+1])return n+r-s.rows[i];n+=s.rows[i+1]-s.rows[i];}return -1;};
function shClips(){for(const t in SH_OWN){const C=SPR['farmer'+t]&&SPR['farmer'+t].clips;if(C&&!C.low)for(const [k,b] of Object.entries(SH_CLIP))if(SH_OWN[t].includes(b))C[k]={N:[b,8],W:[b+1,8],S:[b+2,8],E:[b+3,8]};}}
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
  for(const t of SH_TOOLS){const L=shBald(SH.base.wdLayers(w,t),w,bd),cover={},own=[];let first=true,n=0;
    for(const l of L){if(l.kind==='toolf')continue;const nm=shNameOf(l,t,bd),s=nm&&SH.spr[nm];
      if(!s){if(SH.force)continue;P=null;break;}own.push(s.src);n++;{const u=shUhOf(l,t,bd);if(u)own.push(SH.spr[u].src);}   // (its under-hair part, fetched with it)
      const rows=[];for(let r=0;r<29;r++)if(!t||shOwn(t,r))rows.push(r);
      for(const r of rows){const m=s.frames[r]|0;cover[r]=first?m:(cover[r]&m);}first=false;}
    if(!P)break;if(!n){for(const r in cover)cover[r]=0;}
    if(t){const T=shToolSet(t,bd);if(T){for(const p of shParts(T)){for(const r of shOwnRows(t))cover[r]=(cover[r]|0)&(T[p].frames[r]|0);own.push(T[p].src);}P.tl[t]=T;}
      else if(!SH.force)for(const r in cover)cover[r]=0;}
    for(const r in cover){const need=shNeed(t?12+r%4:+r);if(((cover[r]|0)&need)!==need)cover[r]=0;}   // (the complete-row rule)
    P.per[t]=cover;
    if(Object.values(cover).some(m=>m))for(const s of own)srcs.add(s);}
  if(P){P.srcs=[...srcs];let any=0;for(const t in P.per)for(const r in P.per[t])any|=P.per[t][r];if(!any)P=null;}
  if(SH.plans.size>40)SH.plans.clear();SH.plans.set(sig,P);return P;}
// is (tool, row, col) a reset frame for this plan? (a tool sheet's own rows are 12-15, the axe's and the pick's shOwn's; its others are the walking sheet's)
const shOwnIn=(P,t,r)=>shOwn(t,r)&&(r>=12&&r<16||!!(P&&P.per[t]&&P.per[t][r]));   // (rows 4-7 and 16-19 only where this look has them)
function shCov(P,tool,row,col){const t=shOwnIn(P,tool,row)?tool:'',c=P&&P.per[t];return !!c&&!!((c[row]|0)>>col&1);}
const shReady=P=>P.srcs.every(s=>IMG[s]&&IMG[s].width);
// fetch a plan's sheets (decoded once, through the 2x loader), then build the looks again
function shFetch(srcs){const need=srcs.filter(s=>!(IMG[s]&&IMG[s].width)&&!(HD.bad&&HD.bad[s]));if(!need.length)return;
  const tok=SH.pend={need};hdNeed(need).then(()=>{const now=performance.now();for(const s of need)if(HD.img[s]){IMG[s]=HD.img[s];SH.use.set(s,now);}if(SH.pend!==tok)return;SH.pend=null;SH.plans.clear();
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
  const c=document.createElement('canvas');c.width=im.width;c.height=im.height;c.getContext('2d').drawImage(im,0,0);E={c,gr:null,gc:null,px:PX.noisy?PX.get(im,0,0,im.width,im.height):null};SH.tc.set(s.src,E);return E;}
function shToolCv(s,grade,lvl){const E=shToolCopy(s);if(!E)return null;const pal=Object.assign({},TOOL_PAL,METAL[grade]||{}),M=new Map();
  for(const [k,hex] of Object.entries(s.keys||{})){const to=pal[k];if(!Array.isArray(to))continue;const fr=hexRGB(hex);if(fr[0]!==to[0]||fr[1]!==to[1]||fr[2]!==to[2])M.set(wdKey(fr),to);}
  if(s.shaft&&typeof ROD_COL!=='undefined'){const pr=ROD_COL[Math.max(0,Math.min(3,(lvl||1)-1))];s.shaft.forEach((hex,i)=>{const fr=hexRGB(hex),to=pr[i];if(to&&(fr[0]!==to[0]||fr[1]!==to[1]||fr[2]!==to[2]))M.set(wdKey(fr),to);});
    grade=grade+'|'+Math.max(1,Math.min(4,lvl||1));}
  if(!M.size)return E.c;if(E.gr===grade&&E.gc)return E.gc;
  const d=E.px?new ImageData(new Uint8ClampedArray(E.px),E.c.width,E.c.height):E.c.getContext('2d').getImageData(0,0,E.c.width,E.c.height),D=d.data;for(let i=0;i<D.length;i+=4){if(!D[i+3])continue;const to=M.get(wdKey([D[i],D[i+1],D[i+2]]));if(to){D[i]=to[0];D[i+1]=to[1];D[i+2]=to[2];}}
  const c=document.createElement('canvas');c.width=E.c.width;c.height=E.c.height;c.getContext('2d').putImageData(d,0,0);E.gr=grade;E.gc=c;return c;}
// is this frame of a tool sprite (the player's 'farmer_axe', a friend's, the maker's figure) a row drawn per frame? The sheet drawn for it
// knows the plan it was composed with (SH.cvP: wdSheets notes it; the maker's figure: SH.pvc, the row it composed last); a row is drawn per
// frame only where that plan covers it with the tool's set. -> {S: the set, row, f, tip} or null (today's stamp)
// (clip: 'low' or 'tall', the swing at what stands higher than the ground; none: thrust)
function shToolAt(nm,dir,f,clip){const m=SPR[nm];if(!m||!m.toolKind||!m.clips||!m.clips.thrust)return null;const C=(m.clips[clip||'thrust']||{})[dir];if(!C)return null;
  const row=C[0],t='_'+m.toolKind;f=f|0;let P=null;
  if(SH.pv){const V=SH.pvc;if(V&&V.t===t&&V.row===row)P=V.P;}else{const im=IMG[m.src];P=im&&typeof im==='object'&&SH.cvP.get(im)||null;}
  if(!P||!P.tl||!P.tl[t]||!shCov(P,t,row,f))return null;
  const B=SH.body[P.bd],T=B&&B.tools&&B.tools[t],tr=T&&T.tip&&T.tip[row],tip=Array.isArray(tr)&&Array.isArray(tr[f])&&tr[f].length===2?tr[f]:null;
  // (P1 B4 can S and N) a row's own water: body_<b>.json tools._can "stream" (per row: where the stream ends from the tip, [dx,dy];
  // dy null = the row the game aims at, the watered square's) and "water" (per row, per frame: 'first', 'full', 'last' or null)
  const sr=T&&T.stream&&T.stream[row],wr=T&&T.water&&T.water[row];
  return {S:P.tl[t],row,f,tip,stream:Array.isArray(sr)&&sr.length===2?sr:null,water:Array.isArray(wr)&&wr[f]||null,T:T||null};}
// ---- (OWNER_QUEUE 142, 148, 151) the tools of a body whose data says so (body_<b>.json tools._hoe and so on, from reset/farm_m.py): "stand" (per
// row: the feet from the middle of the square, or from the foot of the stump or rock, px), "ms" (the eight frames' times), "hit" (when the square
// changes, ms), the can's "pour" (per row: the rose's mouth in the frame) and "flow" (when the water starts and how long it runs, ms). He goes to
// that spot in a step of at most .18 s, walking (to a thing further off he walks first, as ever), faces it and swings: the tool then lands on it
const SH_STEP=.18,SH_NEAR=.55,SH_REACH=.95,SH_FARM={hoe:'farmer_hoe',water:'farmer_can',axe:'farmer_axe',pick:'farmer_pick'};
const shFarmT=(nm,dir,sw)=>{const R=shToolAt(nm,dir,0,sw),T=R&&R.T;return T&&Array.isArray(T.ms)&&T.stand&&T.stand[R.row]?{R,T,sw:sw||'',st:T.stand[R.row],all:T.ms.reduce((a,b)=>a+b,0)/1000}:null;};
// where he stands for it, and whether he can: a rock on the next square would push him off it, and the tool would land beside its mark
// (a tall swing bites into the trunk's side: drawn for a trunk 12 px wide, so he stands further off by what this one is wider)
const shTrunk=o=>{if(!o.trunkW){const k=typeof makeStump==='function'&&makeStump(o.spr);o.trunkW=k?Math.round((SPR[k].foot[2]||.2)*PPM)-1:6;}return o.trunkW;};
const shWide=(F,dir,o)=>F.sw==='tall'?(shTrunk(o)-6)*(dir==='E'||dir==='S'?-1:1):0;
const shSpot=(F,o,dir)=>({x:o.x+(F.st[0]+shWide(F,dir,o))/PPM,z:o.z+F.st[1]/PPM}),shFree=p=>{const q={x:p.x,z:p.z};collide(q,.3);return Math.hypot(q.x-p.x,q.z-p.z)<.045&&(!!S.room||typeof waterAt!=='function'||!waterAt(p.x,p.z));};
// the side he works from: the one he is on; if something stands there, the free one with the shortest way to it (`path`, round what is between)
function shSide(nm,dir,o,sw,near){let best=null,bd=1e9;for(const d of [dir,...['S','E','N','W'].filter(q=>q!==dir)]){const F=shFarmT(nm,d,sw);if(!F)continue;const at=shSpot(F,o,d);if(!shFree(at))continue;
  const n0=Math.hypot(at.x-P.x,at.z-P.z);if(d===dir&&n0<=(near||SH_REACH))return {dir:d,F,at,path:null};
  const path=tapRoute(P.x,P.z,at.x,at.z);if(!path)continue;let n=0,x=P.x,z=P.z;for(const q of path){n+=Math.hypot(q[0]-x,q[1]-z);[x,z]=q;}
  if(d===dir)return {dir:d,F,at,path};if(n<bd){best={dir:d,F,at,path};bd=n;}}return best;}
// the hoe and the can at a square (round doTill, doWater, waterSoil): if his own side is not free he walks to the one that is, at his own
// pace, the square stays marked, and only there the game's own function runs. With no free side nothing is swung or spent: the word the game
// has for a square he can't get to. Any input on the way cancels it, as every walk of the game's
function shWork(_f,self,args,nm){const t=args[0],go=()=>_f.apply(self,args),W=SH.work;if(W&&P.walkTo&&P.walkTo===W.w)return;SH.work=null;
  if(!t||P.anim||P.walkTo||!SH.pl)return go();const dx=t.x-P.x,dz=t.z-P.z,dir=Math.hypot(dx,dz)>=.3?dirOf(dx,dz):P.dir;if(!shFarmT(nm,dir))return go();
  const q=shSide(nm,dir,t),no=()=>{SH.work=null;faceTo(t.x,t.z);TAP.mark=null;tSay('Can’t get there from here.',1);};if(!q)return no();
  const swing=()=>{SH.work={t,w:null};SH.went={o:t,dir:q.dir};SH.spot={t,x:q.at.x,z:q.at.z,dir:q.dir};try{return go();}finally{SH.went=null;}};if(!q.path)return swing();
  shRound(q,SH.work={t,w:null},swing,no);}
function shRound(q,K,swing,no){const step=i=>{const c=q.path[i];if(!c)return Math.hypot(q.at.x-P.x,q.at.z-P.z)<.12?swing():no();K.w=P.walkTo={x:c[0],z:c[1],t:0,then:()=>step(i+1)};};step(0);}
// ---- the five tools' icons (OWNER_QUEUE 151): drawn from the same models as what he holds (tools/art2x/reset/tool_icons.py), in the grade's
// colours, the rod in its level's. Every place that shows a tool's picture asks iconOf, and that asks gradeIcon (toolfx.js)
const SH_ICONS='spr/sh/icons.png',SH_ICON=['hoe','can','axe','pick','rod'];
function shIcon(k){const i=SH_ICON.indexOf(k),im=IMG[SH_ICONS];if(i<0||!SH.on||!im||!im.width)return null;const rod=k==='rod',lv=rod?Math.max(1,Math.min(4,S.rod||1)):toolGrade(k),key='sh:'+k+'@'+lv;if(GRADE_ICON[key])return GRADE_ICON[key];
  const c=document.createElement('canvas');c.width=c.height=32;const g=c.getContext('2d',{willReadFrequently:true}),M=new Map(),to=METAL[lv]||{};g.drawImage(im,i*32,0,32,32,0,0,32,32);
  if(rod)ROD_COL[0].forEach((q,j)=>M.set(wdKey(q),ROD_COL[lv-1][j]));else for(const q of 'sbmle')if(to[q])M.set(wdKey(TOOL_PAL[q]),to[q]);
  const d=g.getImageData(0,0,32,32),D=d.data;for(let p=0;p<D.length;p+=4){const t=D[p+3]&&M.get(wdKey([D[p],D[p+1],D[p+2]]));if(t){D[p]=t[0];D[p+1]=t[1];D[p+2]=t[2];}}
  g.putImageData(d,0,0);return GRADE_ICON[key]=icMid(c).toDataURL();}
function shIcons(){const im=new Image();im.onload=()=>{IMG[SH_ICONS]=im;const hb=$('hotbar');if(hb)for(const q of hb.querySelectorAll('img[data-ic]'))q.removeAttribute('src');try{renderHotbar();}catch(e){}};im.onerror=()=>{if(typeof PACK!=='undefined'&&PACK[SH_ICONS]&&im.src!==PACK[SH_ICONS])im.src=PACK[SH_ICONS];};im.src=SH_ICONS+'?b='+BUILD_ID;
  const _g=gradeIcon;gradeIcon=function(k){return shIcon(k)||_g.apply(this,arguments);};}
// ---- what an axe or a pick strikes (OWNER_QUEUE 152): how high it stands ('': on the ground, 'low': up to his knee, 'tall': above his belt) and what
// it is made of, which gives the colours of what flies from the edge
const SH_WHAT=[[o=>o.choppable||o.kind==='tree'||o.kind==='pine','tall','wood'],[o=>o.debris==='stump'||o.block,'low','wood'],
  [(o,clip)=>clip==='pick'&&!!(o.col||o.debris==='rock'),'low','stone'],[o=>o.debris==='twig','','wood'],[()=>true,'','earth']];
const SH_CHIP={wood:['#d8b478','#8a5c34'],stone:['#ceccd4','#8a8690'],earth:['#7a563a','#543a2a']};
const shWhat=(o,clip)=>{const w=SH_WHAT.find(q=>q[0](o,clip));return {h:w[1],m:w[2]};};
// the game's own act at a tree, a stump, a rock (econ.js, regen.js, quarry.js, field3.js, story3.js) asks this before it spends anything. false: go on as
// ever (no sheets for it, or he is there and this is the act's own second call); true: taken over. He goes to a free side of it, his own first,
// round what is between, and there the act runs. With no free side nothing is swung or spent
function shGo(clip,o,act,cost){const nm=SH_FARM[clip],W=SH.went;if(W&&W.o===o)return false;
  if(!SH.on||!SH.pl||!o||P.anim||P.weaponSwing&&performance.now()<(P.weaponSwingT||0)||cost&&S.energy<cost)return false;
  const K=SH.work;if(K&&P.walkTo&&P.walkTo===K.w)return true;SH.work=null;
  const dx=o.x-P.x,dz=o.z-P.z,sw=shWhat(o,clip).h,A=SH.at,F=shFarmT(nm,P.dir,sw);if(!F)return false;
  // (the side he faces, if its place is a step away: a trunk's is beside it, so the way to the trunk itself says less; else the side he comes from)
  const s=shSpot(F,o,P.dir),dir=shHere(o)?A.dir:Math.hypot(s.x-P.x,s.z-P.z)<.8||Math.hypot(dx,dz)<.3?P.dir:dirOf(dx,dz);if(!shFarmT(nm,dir,sw))return false;
  const q=shSide(nm,dir,o,sw,SH_NEAR),no=()=>{SH.work=null;faceTo(o.x,o.z);TAP.mark=null;tSay('Can’t get there from here.',1);};if(!q){no();return true;}
  const swing=()=>{SH.work=null;SH.went={o,dir:q.dir};SH.at={o,x:q.at.x,z:q.at.z,dir:q.dir};try{act();}finally{SH.went=null;}};
  if(q.path)shRound(q,SH.work={t:null,w:null},swing,no);else swing();return true;}
// he stands where he has just struck it from (a tree's side is further off than the game's own reach): the next blow is at the same thing, or at the
// stump it left, till he moves or turns
const shHere=o=>{const A=SH.at;return !!A&&P.dir===A.dir&&Math.hypot(P.x-A.x,P.z-A.z)<.04&&(!o||A.o===o||A.o.stump===o);};
// (the axe that stands in the yard's chopping block is his own: while he has the axe in his hands, or someone in the same game swings one there, the block is bare)
function shBlock(){const o=typeof VAL3!=='undefined'&&VAL3.block;if(!o||!SPR.v3_chopping_block_bare)return;const m=P.anim,near=p=>Math.hypot(p.x-o.x,p.z-o.z)<2.2;
  const out=heldKind()==='axe'||m&&m.clip==='axe'&&near(P)||typeof PEER_RS!=='undefined'&&Object.values(PEER_RS).some(p=>p.anim&&p.anim.clip==='axe'&&performance.now()-p.at<4000&&near(p));o.spr=out?'v3_chopping_block_bare':'v3_chopping_block';}
function shSame(){const A=SH.at;if(!A||!shHere())return null;const o=A.o.hide?A.o.stump:A.o;return o&&!o.hide&&interact.find(i=>i.hew===o&&(!i.on||i.on()))||null;}
// what an axe or a pick will strike: the game's own choice (game.js's walk-in)
function shAhead(){let best=null,bd=1.8;for(const o of OBJ){if(!o.col||o.hide)continue;const dx=o.col.x-P.x,dz=o.col.z-P.z,d=Math.hypot(dx,dz);if(d>bd||d<.01)continue;
  if((dx*P.fx+dz*P.fz)/d<.6)continue;best=o;bd=d;}return best;}
function shFarm(a,F,dir,at){let pre=0;
  if(at){const dx=at.x-P.x,dz=at.z-P.z,d=Math.hypot(dx,dz);if(d>2/PPM)pre=Math.min(SH_STEP,Math.max(.06,d/PACE.run));a.step={dx,dz,sh:Math.max(pre,.06)/(pre+F.all)};}
  P.dir=dir;P.fx=dir==='E'?1:dir==='W'?-1:0;P.fz=dir==='S'?1:dir==='N'?-1:0;a.pre=pre;a.sw=F.sw;a.dur=pre+F.all;a.fireAt=(pre+F.T.hit/1000)/a.dur;
  if(typeof MPV!=='undefined'&&MPV.an&&MPV.an.c===a.clip){MPV.an.d=+a.dur.toFixed(2);MPV.an.dir=dir;MPV.an.h=F.sw||undefined;}}
// what the blow throws up starts where the head went in, and flies back from the edge, up and to both sides: the game's own bits (`burst`, the tree's
// chips), moved there, in the colours of what was struck
function shBits(a,F,dir,m){const f=a.fire,C=SH_CHIP[m],tip=F.T.tip[F.R.row][4];if(!f)return;
  a.fire=function(){const n0=parts.length,r=f.apply(this,arguments),x=P.x+(tip[0]-24)/PPM,z=P.z,h=(60-tip[1])/PPM,sx=dir==='E'?-1:dir==='W'?1:0;
    for(let i=n0;i<parts.length;i++){const p=parts[i];if(p.size>2)continue;const u=Math.random();Object.assign(p,{x,z:z+.02,y:h,vx:sx*(.2+u*.9)+(Math.random()-.5)*(sx?.9:2.2),vz:0,vy:.9+Math.random()*1.3,col:C[i%3?0:1],size:i%4?1:2});
      if(h<0){p.z=z-h+.02;p.y=0;}}return r;};}
// the swing itself, round the game's startAnim
function shSwing(_sa,self,args){const clip=args[0],nm=SH_FARM[clip],go=()=>_sa.apply(self,args);
  if(!nm||P.anim||P.walkTo||!SH.pl||P.weaponSwing&&performance.now()<(P.weaponSwingT||0))return go();   // (a weapon's swing in the mine: as ever)
  const t=args[2],hew=clip==='axe'||clip==='pick',was=P.dir,W=SH.went;let o=W?W.o:t||null;SH.went=null;
  if(hew&&!o)o=typeof OBJ!=='undefined'?shAhead():null;const what=hew&&o?t?{h:'',m:'earth'}:shWhat(o,clip):null,sw=what?what.h:'';
  const dx=o?o.x-P.x:0,dz=o?o.z-P.z:0,dir0=W&&o&&W.o===o?W.dir:o&&Math.hypot(dx,dz)>=.3?dirOf(dx,dz):was,F0=shFarmT(nm,dir0,sw);if(!F0)return go();
  const dir=dir0,F=F0;let at=o?shSpot(F,o,dir):null;const d=at?Math.hypot(at.x-P.x,at.z-P.z):0;
  if(d>(hew?SH_NEAR:SH_REACH)){if(!W&&hew){P.walkTo={x:at.x,z:at.z,t:0,then(){faceTo(o.x,o.z);SH.went={o,dir};startAnim.apply(self,args);}};return;}at=null;}
  let r;if(hew){const K={x:P.x,z:P.z};P.walkTo=K;try{r=go();}finally{if(P.walkTo===K)P.walkTo=null;}}else r=go();   // (game.js's walk-in passed over)
  const a=P.anim;if(!a||a.clip!==clip)return r;shFarm(a,F,dir,at);if(hew&&at)shBits(a,F,dir,what.m);
  if(hew&&at&&F.T.over)SH.chop={o,dir,row:F.R.row,at:[Math.round(o.x*PPM)-Math.round(at.x*PPM),Math.round(o.z*PPM)-Math.round(at.z*PPM)],over:F.T.over[F.R.row]||null,bite:false,anim:a};
  return r;}
// the frame such a swing shows now (main.js, coop.js): [clip, frame], the step's as walking; null: any other row, by the caller's own times
function shTimes(nm,dir,a){if(!a||!SH_FARM[a.clip]||a===P.anim&&a.pre===undefined)return null;const F=shFarmT(nm,dir,a.sw);if(!F)return null;const cl=F.sw||'thrust';
  let x=(a.t-(a.pre!==undefined?a.pre:Math.max(0,a.dur-F.all)))*1000;if(x<0)return ['walk',1+Math.floor(a.t*1000/60)%8];
  for(let k=0;k<8;k++){if(x<F.T.ms[k])return [cl,k];x-=F.T.ms[k];}return [cl,F.T.ms.findLastIndex(m=>m>0)];}
// the pour: strands from the rose's mouth on a bow to the plant's middle, bright runs moving down them, broken on the leaves with drops
// hopping off, and the soil going dark under it (patch: that alone). X, Y his feet on the screen, tx, ty the square's middle
function shPour(g,nm,dir,a,X,Y,tx,ty,patch){const F=shFarmT(nm,dir),R=F&&F.R,m=F&&F.T.pour&&F.T.pour[R.row],W=F&&F.T.flow;if(!m||!W)return;
  const LAND=110,t=(a.t-(a.pre!==undefined?a.pre:Math.max(0,a.dur-F.all)))*1000-W[0],dur=W[1];if(t<0||t>dur+176)return;
  if(patch){if(t<=LAND)return;const k=Math.min(1,(t-LAND)/260),rx=4+7*k,ry=2+2.6*k;g.fillStyle='rgba(24,12,6,.3)';
    for(let j=-5;j<6;j++){const w=Math.floor(rx*Math.sqrt(Math.max(0,1-j*j/ry/ry)));if(Math.abs(j)<=ry)g.fillRect(tx-w,ty+2+j,2*w+1,1);}return;}
  const x0=X-24+m[0],y0=Y-60+m[1],top=ty-3,bow=dir==='N'?5:dir==='S'?0:2,n=Math.max(6,Math.floor(Math.hypot(tx-x0,top-y0)+bow*1.6)),b=Math.min(1,t/LAND),[w0,w1]=dir==='S'?[3.5,4.5]:dir==='N'?[3,3]:[1.5,3];
  const dot=(x,y,c,w)=>{g.fillStyle=c;g.fillRect(x,y,w||1,1);},A='#e6f4ff',B='#a8d4f0',C='#7ab8e0',E='#4a86b8';
  if(t<dur)[[-1,3,1],[1,6,1],[-.5,1,2],[.5,5,2],[0,0,2]].forEach(([o,ph,w],s)=>{for(let j=0;j<=Math.floor(b*n);j++){const u=j/n,r=((Math.trunc(j-t*.24+ph*3)%9)+9)%9;if(s<4&&r<2&&j>2)continue;
    const x=Math.round(x0+(tx-x0)*u+o*(w0+(w1-w0)*u)),y=Math.round(y0+(top-y0)*u-bow*4*u*(1-u));dot(x,y,r===3||r===4?A:r===5||r===6?B:C);if(w===2)dot(x+1,y,r===3||r===4?C:E);}});
  if(t<=LAND)return;if(t<dur){const k=Math.floor(t/50)%2;dot(tx-4+k,top+1,B,8);dot(tx-2,top,A,3+k);dot(tx-5+2*k,top+2,C,3);dot(tx+2-k,top+2,C,4);}
  for(const [vx,h,ph] of [[-8,5,0],[7,4,.35],[-5,7,.6],[9,6,.8],[4,8,.15],[-10,3,.45]]){const q=((t-LAND)/240+ph)%1;if(t-LAND-q*240<0||t-q*240>dur+LAND)continue;
    const x=Math.round(tx+vx*(.25+.75*q)),y=Math.round(top-h*4*q*(1-q)+5*q);dot(x,y,A);dot(x,y+1,C);}}
// a friend's pour, right after their figure (coop.js)
function shPourPeer(nm,dir,a,X,Y){const F=a&&a.clip==='water'&&shFarmT(nm,dir);if(!F)return;const tx=Math.round(X)-F.st[0],ty=Math.round(Y)-F.st[1];for(const p of [true,false])shPour(ctx2,nm,dir,a,Math.round(X),Math.round(Y),tx,ty,p);}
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
// (fishDraw, src/main.js d.player, after both layers) from the tip the layers returned: both return the same one, the frame's own, in every row
// (body_<f|m>.json tools._rod "tip"; "hand" is the reel hand's place). The rod's frames are the fishing's (toolfx.js rodPose), never a timer
// (P1 B4 axe S and N) bite: draw the bite part too, with the part its z names (the S front part, the N back part), before a 'top' smear
function shToolDraw(g,R,ox,oy,layer,o,bite){const S=R.S,gr=o&&o.grade||toolGrade(S.kind),lv=shRodLv(),zr=S.smear.z&&S.smear.z[R.row],z=zr&&zr[R.f];
  const br=bite&&S.bite&&S.bite.z&&S.bite.z[R.row],bz=br&&br[R.f]||null;
  // a tool kind's own cell (the sheet's "cell":[w,h] in index.json, absent = 48x64; read here and nowhere else): wider by the same number
  // of columns on each side of her 48, taller by rows at the bottom, so her anchor stays where it is
  const put=s=>{const c=shToolCv(s,gr,lv),cw=s.cell?s.cell[0]:WD_FW,ch=s.cell?s.cell[1]:WD_FH;if(c)g.drawImage(c,R.f*cw,shRowAt(s,R.row)*ch,cw,ch,ox-((cw-WD_FW)>>1),oy,cw,ch);else if(!SH.pend)shFetch([s.src]);};   // (no copy yet: decoded again)
  if(layer==='back'){if(z==='back')put(S.smear);put(S.back);if(bz==='back')put(S.bite);}else{put(S.front);if(bz==='front')put(S.bite);if(z==='top')put(S.smear);}
  if(R.T&&R.T.pour)return null;   // (its water is shPour's)
  if(!R.tip||(SH_TIPAT[S.kind]&&SH_TIPAT[S.kind]!==layer))return null;const tip=[ox+R.tip[0],oy+R.tip[1]],own=SH_OWNHIT[S.kind];if(own===1||own==='bite'&&bz||R.T&&R.T.stand)SH.own.add(tip);   // (stand: the swing's own bits fly, shBits)
  if(R.stream)tip.sh={d:R.stream,ph:R.water};return tip;}
// (P1 B4 can S and N) the stream of a row that has its own water table (the tip carries it, .sh): it ends where the art says from the tip, and has
// weight: 'first' its upper half only, nothing landed yet; 'full' the engine's own stream to that end; 'last' one short piece still falling over
// the wet patch and the puddle it left, no hopping drops; a pour frame the table leaves out draws none. The dabs, their path and their colours are
// toolfx.js waterStream's own. Every other tip (today's can, the drawn can E and W) goes to the engine's stream unchanged
function shWater(g,from,to,t,ph){const [x0,y0]=from,[x1,y1]=to,lo=ph==='first'?0:.62,hi=ph==='first'?.5:.82;
  if(ph==='last'){g.fillStyle='rgba(28,16,8,.32)';g.fillRect(Math.round(x1)-4,Math.round(y1),9,2);g.fillRect(Math.round(x1)-3,Math.round(y1)+2,7,1);g.fillStyle='#a8d4f0';g.fillRect(Math.round(x1)-2,Math.round(y1)+1,5,1);}
  const n=Math.max(16,Math.ceil(Math.hypot(x1-x0,y1-y0)/1.5));
  for(let i=0;i<n;i++){const u=((i/n)+t*2.2)%1;if(u<lo||u>hi)continue;const x=x0+(x1-x0)*Math.sqrt(u),y=y0+(y1-y0)*u*u,hh=Math.max(1,Math.min(3,Math.round(y1)-Math.round(y)));
    g.fillStyle=(i+Math.floor(t*13.3))%4===0?'#e6f4ff':'#7ab8e0';g.fillRect(Math.round(x),Math.round(y),2,hh);if(hh>1){g.fillStyle='#4a86b8';g.fillRect(Math.round(x)+1,Math.round(y)+1,1,hh-1);}}}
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
  const M=new Map();ks.forEach((k,i)=>{const K=s.keys[k],v=cs[i],W=K.was;
    // (a sheet whose own colours are new, his shirt: a look saved in the old ones, or with none of its own, stays as it was)
    if(W&&(!v||v===W[K.steps.findIndex(q=>q[0]===K.first)])){K.steps.forEach((q,j)=>M.set(wdKey(hexRGB(q[0])),hexRGB(W[j])));return;}
    if(!v||v===K.first)return;const R=wdRamp2(v,K.kind==='skin'?'skin':K.kind==='hair'?'hair':'cloth');
    for(const [hex,st] of K.steps)M.set(wdKey(hexRGB(hex)),R[Math.max(1,Math.min(5,st|0))]||R[3]);
    for(const d of s.derive)if(d[1]===k)M.set(wdKey(hexRGB(d[0])),shMix(R[d[2]]||R[3],hexRGB(d[3]),+d[4]||0));});
  r={M,D:new Map()};if(SH.maps.size>200)SH.maps.clear();SH.maps.set(sig,r);return r;}
// the body's face anchors for a reset frame ([cx, eye row, flags, torso top], as WD_ANC's)
// (a tool's rows 12-15: its own, body_<f|m>.json tools[tool].anc, as WD_ANC keeps 4 rows a tool; else the body's plain rows)
function shAnc(P,tool,row,col){if(!shCov(P,tool,row,col))return null;const B=SH.body[P.bd];if(!B)return null;const T=shOwnIn(P,tool,row)&&B.tools&&B.tools[tool]&&B.tools[tool].anc;
  const R=T&&T[row]||B.anc&&B.anc[row],A=R&&R[col];return Array.isArray(A)&&A.length===4?A:null;}
// the reset sample's costume for a body, at its first picks (P1_ROLLOUT §5.6), for the creator and the tests
function shSampleLook(bd){const B=SH.body[bd];return B&&B.look?JSON.parse(JSON.stringify(B.look)):null;}
// ---- the default look (P1_ROLLOUT §5.6): a new character's default on the female body is her sample costume, at its first picks, and on
// the male body his (body_m.json's look; while a body has none, today's). Only in a new game's maker, and only while the look is a default one,
// untouched: as the body is picked (or the maker opens on it), today's default or the other body's costume becomes that body's own.
// Any other look (one you've changed, or one kept from before that isn't exactly a default) and the wardrobe of a game in play are never
// changed, and a save is never touched
const shSig=w=>{const o=wdClean(w);wdSplit(o);return wdEnc(o);};   // (a look as the maker holds it: tidied and split as wdSync splits it)
function shDefLook(){if(!SH.on||!SH.idx||typeof WDU==='undefined'||!WDU.on||WDU.edit||!S.look||!S.look.w)return false;const her=shSampleLook('f'),him=shSampleLook('m');if(!her)return false;
  const today=wdMigrate(Object.assign({},LOOK_DEF)),own=S.look.body==='f'?her:him||today,cur=shSig(S.look.w);
  if(cur===shSig(own)||![today,her,him].some(w=>w&&shSig(w)===cur))return false;const to=own;
  S.look.w=to;wdSync();
  // nothing changed in the maker yet: it is the starting look (the body isn't an undo step either); else one more step to undo
  if(WDU.hist.length<2){WDU.start=wduSig();WDU.hist=[WDU.start];WDU.fut=[];}else wduPush();
  wduChanged(true);return true;}
// his own first colours where the wardrobe's (hers too) are wrong for his drawing: the raglan a light body with dark sleeves. A picked garment brings them, on the male
// body in the reset art only; hers and every saved look keep theirs
const SH_HIS={top:{raglan:{top:'#a8a297',top2:'#335a45'}}};
const shFirst=(bd,pos,e)=>{const h=e&&bd==='m'&&SH.idx&&SH_HIS[pos]&&SH_HIS[pos][e.id];return h?Object.assign({},e.def,h):e&&e.def;};
const SH_TALL={wellies:1,ridingboots:1},SH_OVERBOOT={skirt:1,pleated:1,longskirt:1,miniskirt:1};   // (the order of tall boots: wdLayers below)
SH.base={};
if(SH.on&&typeof WD!=='undefined'){
  // the composer's own functions, kept, each wrapped once
  SH.base={wdLayers,wdMaps,wdAnchor,wdSheets,wdFrame,wdComposeRows,wdFromLook,wdInstall};
  // the layers a reset compose draws: today's list, each swapped for its reset sheet (none missing unless shforce; the fists over a tool
  // are today's own pass), a hat's top-row cut left off
  wdLayers=function(w,tool){const out=SH.base.wdLayers(w,tool),P=SH.cur;if(!P)return out;const r=[];
    for(const l of shBald(out,w,P.bd)){if(l.kind==='toolf')continue;const nm=shNameOf(l,tool,P.bd),s=nm&&SH.spr[nm];if(!s)continue;
      let e=l.e;if(e&&e.flags&&e.flags.includes('hatTop'))e=Object.assign({},e,{flags:e.flags.filter(f=>f!=='hatTop')});r.push(Object.assign({},l,{e,name:nm,m:s,sh:s}));
      // (P1 B8) its under-hair part, a layer of its own just under the hair (a piece split by facing keeps its rows on both)
      const u=shUhOf(l,tool,P.bd);if(u)r.push(Object.assign({},l,{e,name:u,m:SH.spr[u],sh:SH.spr[u],z:WD_Z.hair-1}));}
    // tall boots are worn over the trousers, the leg tucked in, and over the overalls' legs; a skirt's hem hangs over them (as src/clothes2.js
    // lays the old art; the boots' reset sheets carry the shaft: reset/tallboot.py)
    const tb=r.find(l=>l.kind==='shoes'&&l.e&&SH_TALL[l.e.id]),bt=tb&&r.find(l=>l.kind==='bottom');
    if(bt&&!(bt.e&&SH_OVERBOOT[bt.e.id]))tb.z=(r.find(l=>l.kind==='outer'&&l.e&&l.e.id==='overalls')||bt).z+.5;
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
  // ---- (P1 B8) the maker's cards. A card draws its item on you (wduThumb: your look with it on, idle, facing you) through wdFrame with a source
  // table of its own, and the reset path leaves such a call to today's art: the figure showed the reset art and every card today's. Here a
  // card whose look has reset art for the idle row (the same complete-row rule, shPlan) is composed from the reset sheets, else today's as
  // before. Not from the decoded sheets (3.2 MB each and let go after a few seconds: a tab of cards would decode them all again at every
  // colour picked) but from a 48x64 copy of each sheet's idle frame facing you (SH.cell), made when the sheet is first decoded and kept.
  // A card whose sheets are still coming keeps its picture and is drawn when they are in. Her reset face sits higher in the frame than
  // today's: a face card's cut moves up by as much (SH_CARD_UP). SH.cards notes each card drawn, 1 the reset art and 0 today's (a look
  // with a piece that has no reset sheet yet), for the register of old art still shown
  SH.cell=new Map();SH.cellW=new Set();SH.cards=new Map();
  const SH_CARD_UP={glasses:3,ear:2,beard:3,brows:3,eyes:3,liner:3,shadow:3,lips:4,blush:3,freckles:3,mole:3,scar:3,paint:3,tattoo:2,pnose:3,pbrow:3,plip:4};
  const shCell=s=>{let c=SH.cell.get(s);if(c)return c;const im=IMG[s];if(!im||!im.width)return null;c=wdCanvas(WD_FW,WD_FH);c.getContext('2d').drawImage(im,0,10*WD_FH,WD_FW,WD_FH,0,0,WD_FW,WD_FH);if(PX.noisy){const d=PX.get(im,0,10*WD_FH,WD_FW,WD_FH);if(d)c.__px=d;}SH.cell.set(s,c);return c;};
  // the cards' sheets come one at a time, after the figure's own, and each is let go at once when its little picture is copied and nothing else has asked
  // for it (a figure whose sheets began to come meanwhile keeps only its own): eight cuts of hair decoded together were 26 MB for a few seconds, on a phone. A maker that is closed asks for no more
  const shCellFetch=need=>{for(const s of need)if(!(HD.bad&&HD.bad[s]))SH.cellW.add(s);if(!SH.cellB&&SH.cellW.size){SH.cellB=true;shCellNext();}};
  const shCellNext=()=>{if(typeof WDU!=='undefined'&&!WDU.on)SH.cellW.clear();const s=SH.cellW.values().next().value;if(s===undefined){SH.cellB=false;return;}
    if(SH.pend){setTimeout(shCellNext,40);return;}
    const had=HD.img[s]||IMG[s];hdNeed([s]).then(()=>{SH.cellW.delete(s);const im=HD.img[s];if(im){const own=IMG[s]===im;if(!own)IMG[s]=im;shCell(s);
        if(!own&&!had&&!(SH.pend&&(!SH.pend.need||SH.pend.need.includes(s)))&&!(HD.ref&&HD.ref[s]>0)){delete IMG[s];hdFree(s);}else if(!own)SH.use.set(s,performance.now());}
      try{wduThumbsAll();}catch(e){}shCellNext();});};
  if(typeof wduSet==='function'){const _s=wduSet;wduSet=function(pos,id){const e=id?wdItem(pos,id):null,d=e&&e.def,D=shFirst(S.look&&S.look.body,pos,e);if(!e||D===d)return _s.apply(this,arguments);
      e.def=D;try{return _s.apply(this,arguments);}finally{e.def=d;}};}
  if(typeof wduThumb==='function'){const _th=wduThumb;SH.base.wduThumb=_th;wduThumb=function(cv){const t=cv.dataset.th;if(SH.on&&!SH.idx)return false;   // (the list of new sheets is on its way: no card in today's old art meanwhile; it always comes, or fails, shLoad)
    if(!t||!S.look||!S.look.w||(typeof pl2D==='function'&&pl2D()))return _th.apply(this,arguments);
      const old=()=>{const r=_th.apply(this,arguments);if(r)SH.cards.set(t,0);return r;};
      // the look the card shows, as wduThumb builds it
      const Q=t.split(':'),w0=S.look.w,w={v:1,it:Object.assign({},w0.it),pat:Object.assign({},w0.pat),c:Object.assign({},w0.c),body:S.look.body};let crop;
      if(Q[0]==='pat'){w.pat[Q[1]]=Q[2];if(!Q[2])delete w.pat[Q[1]];crop=WDU_CROP.pat;}
      else{const pos=Q[0],id=Q[1],e=id?wdItem(pos,id):null;if(id)w.it[pos]=id;else delete w.it[pos];if(pos==='socks'&&!wdLegacyBody(w)&&wdItem('bottom','shorts'))w.it.bottom='shorts';const D=shFirst(w.body,pos,e);if(D)for(const k in D)w.c[k]=D[k];
        crop=WDU_CROP[pos]||WDU_CROP.hair;const up=SH_CARD_UP[pos];if(up)crop=[crop[0],crop[1]-up,crop[2],crop[3]];}
      let P=null;try{P=shPlan(w);}catch(e){}if(!P||!shCov(P,'',10,0))return old();
      let L;SH.cur=P;try{L=wdLayers(w,'');}finally{SH.cur=null;}
      const src={},need=[];for(const l of L){const c=shCell(l.m.src);if(c)src[l.name]={im:c,sx:0,sy:0};else need.push(l.m.src);}
      if(need.length){shCellFetch(need);return false;}
      let d;SH.cur=P;try{d=SH.base.wdFrame(w,'',10,0,src);}finally{SH.cur=null;}
      const g=cv.getContext('2d');g.clearRect(0,0,cv.width,cv.height);g.putImageData(d,-crop[0],-crop[1],crop[0],crop[1],crop[2],crop[3]);
      const k=Math.max(1,Math.floor(Math.min(96/crop[2],80/crop[3]))),ws=crop[2]*k+'px',hs=crop[3]*k+'px';if(cv.dataset.ws!==ws){cv.dataset.ws=ws;cv.style.setProperty('width',ws,'important');cv.style.setProperty('height',hs,'important');}
      cv.dataset.ok=wduSig();SH.cards.set(t,1);return true;};}
  // compose one reset frame (or a whole row) of a look into rgba out
  // (a low or a tall swing's row: from where the file has it)
  const shCompose=(P,w,tool,row,c0,n,out)=>{SH.cur=P;try{let src;if(shOwn(tool,row)&&(row<12||row>=16)){src={};for(const l of wdLayers(w,tool)){const im=IMG[l.m.src],at=shRowAt(l.m,row);if(im&&im.width&&at>=0)src[l.name]={im,sx:c0*WD_FW,sy:at*WD_FH};}}
    SH.base.wdComposeRows(w,tool,row,row+1,out,null,{x0:c0*WD_FW,w:n*WD_FW,src});}finally{SH.cur=null;}};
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
  // While the look's new sheets are still on their way the figure keeps its last picture: today's old one is never put in for a moment (decision 102)
  const shPvWait=()=>{if(!WDU.on||!S.look||!S.look.w)return false;if(SH.on&&!SH.idx)return true;const [,t,c]=WDU_ANIM[WDU.anim],m=SPR['farmer'+t];if(!m)return false;const C=m.clips[c]||m.clips.walk,row=(C[WDU_DIRS[WDU.dir]]||C.S)[0];
    if(WDU.pvKey===wduSig()+'|'+t+'|'+row)return false;let P=null;try{P=shPlan(S.look.w);}catch(e){}if(!P||shReady(P)||(HD.bad&&P.srcs.some(s=>HD.bad[s])))return false;
    if(!SH.pend)shFetch(P.srcs);SH.pvWaits=(SH.pvWaits|0)+1;return true;};
  if(typeof wduPreview==='function'){const _pv=wduPreview;wduPreview=function(){if(shPvWait()){requestAnimationFrame(wduPreview);return;}SH.pv=true;try{return _pv.apply(this,arguments);}finally{SH.pv=false;}};}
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
        if(t)for(const r of shOwnRows(t)){const m=P.per[t][r]|0;if(m){if(r<12||r>=16)g.clearRect(0,r*WD_FH,WD_FW*9,WD_FH);for(const [x,y,d] of comp(t,r,m))g.putImageData(d,x,y);}}
        // (P1 B4) a tool row drawn per frame: no fists over it (the drawn fists hold the drawn haft), its tool sheets copied; the sheet
        // notes its plan, so toolOverlay knows its rows wherever it is drawn (your sprite, a friend's)
        if(t&&P.tl[t]){let any=0;for(const r of shOwnRows(t)){const m=P.per[t][r]|0;any|=m;if(m&&s.f){const gf=s.f.getContext('2d');for(let c=0;c<9;c++)if(m>>c&1)gf.clearRect(c*WD_FW,r*WD_FH,WD_FW,WD_FH);}}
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
  if(typeof waterStream==='function'){const _ws=waterStream;SH.base.waterStream=_ws;
    waterStream=function(g,from,to,t){const W=from&&from.sh;if(!W)return _ws.apply(this,arguments);
      const end=[from[0]+W.d[0],W.d[1]==null?to[1]:from[1]+W.d[1]];if(W.ph==='full')return _ws.call(this,g,from,end,t);if(W.ph==='first'||W.ph==='last')shWater(g,from,end,t,W.ph);};}
  if(typeof toolOverlay==='function'){const _to=toolOverlay;SH.base.toolOverlay=_to;
    toolOverlay=function(g,nm,dir,f,ox,oy,layer,o){let R=null;try{R=shToolAt(nm,dir,f,o&&o.clip);}catch(e){}if(!R)return _to.apply(this,arguments);
      // (P1 B4 axe S and N) the bite: o.bite forces it (the tests), else only on the chop at a stump it fits; her front part in the world is
      // noted for the draw over the stump (below)
      let bite=false;try{bite=o&&o.bite!==undefined?!!o.bite:shBiteNow(g,nm,R);}catch(e){}
      if(g===ctx2&&layer==='front'&&!SH.pv&&nm==='farmer_'+R.S.kind)SH.last={st:SH.stamp,R,ox,oy,o,bite};
      return shToolDraw(g,R,ox,oy,layer,o,bite);};}
  if(typeof fistOverlay==='function'){const _fo=fistOverlay;SH.base.fistOverlay=_fo;
    fistOverlay=function(g,nm,dir,f,ox,oy,clip){let R=null;try{R=shToolAt(nm,dir,f,clip);}catch(e){}if(R)return;return _fo.apply(this,arguments);};}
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
  // (OWNER_QUEUE 142, 148) his tools: the step to the spot, their own times, the moment the square changes (shSwing)
  if(typeof startAnim==='function'){const _sa=startAnim;
    startAnim=function(){return shSwing(_sa,this,arguments);};}
  // the free side of the square, and the square marked till the swing is over (shWork)
  {const _t=doTill,_w=doWater,_s=waterSoil,_cc=computeContext;doTill=function(){return shWork(_t,this,arguments,'farmer_hoe');};doWater=function(){return shWork(_w,this,arguments,'farmer_can');};
    waterSoil=function(){return shWork(_s,this,arguments,'farmer_can');};
    // (the pick at a tilled square, and at a sprinkler: the same way round to a free side)
    if(typeof untill==='function'){const _u=untill;untill=function(){return shWork(_u,this,arguments,'farmer_pick');};}
    if(typeof sprPick==='function'){const _p=sprPick;sprPick=function(t){if(!S.sprPlaced.some(p=>p[0]===t.i&&p[1]===t.j))return false;return shWork(_p,this,arguments,'farmer_pick')!==false;};}
    // (he stands by the thing he has just struck: the button, a held key and a tap go on with it; a tap from further off lets shGo find the side)
    const hewing=k=>k==='axe'||k==='pick';
    if(typeof frontTarget==='function'){const _f=frontTarget;frontTarget=function(){const it=hewing(heldKind())&&shSame();return it&&toolNeed(it)===heldKind()?{kind:'item',it,x:it.x,z:it.z,r:it.r||1}:_f.apply(this,arguments);};}
    if(typeof tapGo==='function'){const _g=tapGo;tapGo=function(T){const it=T&&T.kind==='item'&&T.it,k=heldKind();if(it&&it.hew&&hewing(k)&&T.mode==='tool'&&toolNeed(it)===k&&SH.pl&&shFarmT(SH_FARM[k],P.dir,shWhat(it.hew,k).h)&&Math.hypot(T.x-P.x,T.z-P.z)<9){tapDo(T);return;}return _g.apply(this,arguments);};}
    computeContext=function(){shBlock();let c=_cc.apply(this,arguments);const K=SH.work,I=SH.at&&S.mode==='play'&&!S.paused&&(!c||!c.act||hewing(heldKind()))&&shSame();if(I)c={label:I.label(),ok:I.ok?I.ok():true,act:()=>I.act()};
      if(K){if(K.w?P.walkTo===K.w:P.anim){if(K.t&&S.mode==='play'&&!S.paused&&/^(hoe|can|pick)$/.test(heldKind())){hlTile=K.t;TAP.hlCol='rgba(255,240,200,.8)';}}else SH.work=null;}return c;};
    // (he stands beside it: while he hasn't moved or turned, the square in front of him is the one he has just worked at)
    const _tt=targetTile;targetTile=function(){const q=SH.spot;if(q&&P.dir===q.dir&&Math.hypot(P.x-q.x,P.z-q.z)<.01)return q.t;return _tt.apply(this,arguments);};}
  if(typeof actStepE==='function'){const _ae=actStepE;actStepE=function(st,k){return st.sh?Math.min(1,k/st.sh):_ae.apply(this,arguments);};}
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
    lifeDrawables=function(D,t){const r=_ld.apply(this,arguments);try{SH.stamp++;const C=SH.chop;if(C&&C.over&&shChopOn(C)&&C.o.z>P.z)D.push({z:C.o.z+1e-6,mind:1,draw:shOverDraw});
        const a=P.anim,F=a&&a.clip==='water'&&S.mode!=='title'&&!(cine&&cine.hidePlayer)&&shFarmT('farmer_can',P.dir);
        if(F&&F.T.pour){const w=a.tgt||{x:P.x-F.st[0]/PPM,z:P.z-F.st[1]/PPM},dr=p=>()=>shPour(ctx2,'farmer_can',P.dir,a,Math.round(sx(P.x)),Math.round(sz(P.z)),Math.round(sx(w.x)),Math.round(sz(w.z)),p);
          D.push({z:w.z+.199,mind:1,draw:dr(true)},{z:P.dir==='N'?Math.max(P.z-.001,w.z+.2):Math.max(P.z,w.z+.2)+.001,mind:1,draw:dr(false)});}}catch(e){}return r;};}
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
    8:R4([13,45,17,51]),9:R4([22,45,27,49]),10:R4([31,45,35,51]),11:R4([21,45,26,49])},
  // his (tools/art2x/reset/him.py hold)
  m:{
    0:[[12,45,17,48],[13,46,17,49],[12,48,16,51],[13,48,17,51],[15,49,19,52],[15,50,20,53],[16,50,20,53],[15,48,19,51],[13,47,17,50]],
    1:[[21,45,25,48],[25,45,30,48],[24,46,28,49],[21,45,25,48],[19,45,24,48],[16,45,22,48],[19,46,24,49],[21,45,25,48],[24,45,28,48]],
    2:[[29,46,35,49],[28,50,33,53],[30,50,34,53],[31,48,35,51],[31,47,35,50],[31,46,35,49],[30,48,34,51],[29,48,33,51],[29,49,33,52]],
    3:[[24,45,28,48],[19,45,24,48],[21,46,25,49],[24,45,28,48],[25,45,30,48],[27,45,33,48],[25,46,30,49],[24,45,28,48],[21,45,25,48]],
    4:[0,[19,44],[18,45],[13,45,17,49],[14,46,18,50],[14,47,18,51],[15,47,19,51],[15,45,19,49],[19,43]],
    5:[0,[25,44,29,48],[22,45,26,49],[16,43,20,47],[14,40,18,44],[13,40,17,44],[15,43,19,47],[19,44,23,48],[24,43,28,47]],
    6:[0,[28,42,32,46],[30,45,34,49],[31,45,35,49],[30,45,34,49],[30,47,34,51],[29,47,33,51],[28,45,32,49],[28,42,32,46]],
    7:[0,[20,44,24,48],[23,45,27,49],[29,43,33,47],[32,40,36,44],[32,40,36,44],[30,43,34,47],[26,44,30,48],[21,43,25,47]],
    8:R4([12,45,17,48]),9:R4([21,45,25,48]),10:R4([29,46,35,49]),11:R4([24,45,28,48])}};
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
  // ---- the act rows (16-19, the slash clip: sowing, picking up, laying down). The game draws the seed handful at the lead hand's point
  // (main.js plantFx through handAt: farmer.json's hands, measured on today's art, and facing away a pin beside the shoulder). On a
  // row that is her own drawing the handful sits IN HER FIST. SH_ACT: the working hand's box in each of the row's six frames,
  // [x0,y0,x1,y1] in the 48x64 frame, measured from her locked frames (reset/locked/slash_N_r1 and slash_S_r1: her left hand, a
  // closed fist on 1 and 2, open on 3). His four rows from
  // him_a.py (him.py hold). No table for a body or a row (her E and W): today's points and today's pin
  const SH_ACT={f:{16:[[14,48,16,50],[13,52,16,53],[15,56,18,57],[14,55,18,57],[14,52,16,53],[14,48,16,50]],
    18:[[32,48,34,50],[32,52,35,53],[32,58,35,59],[32,57,37,59],[32,52,34,53],[32,48,34,50]]},
   m:{16:[[13,45,16,47],[13,51,15,53],[12,54,15,56],[10,54,14,56],[13,51,15,53],[13,45,16,47]],
    17:[[22,45,24,47],[13,50,19,52],[12,56,15,58],[11,56,15,58],[17,51,20,53],[22,45,24,47]],
    18:[[31,46,34,48],[33,52,35,54],[34,57,37,59],[33,57,37,59],[33,52,35,54],[31,46,34,48]],
    19:[[25,45,27,47],[30,50,36,52],[34,56,37,58],[34,56,38,58],[29,51,32,53],[25,45,27,47]]}};
  SH.act=SH_ACT;
  const shActBox=f=>{const m=SPR.farmer,C=m&&m.clips&&m.clips.slash,v=C&&C[P.dir];if(!v)return null;
    const pl=S.look&&shPlan(S.look.w),T=pl&&SH_ACT[pl.bd],b=T&&T[v[0]]&&T[v[0]][f|0],I=SH.inst[''];return b&&I&&IMG[m.src]===I.c&&shCov(pl,'',v[0],f|0)?b:null;};
  SH.actBox=shActBox;
  let shActOn=null;      // the box while plantFx runs on such a frame: handAt gives the fist then, and main.js drops its pin (HAND_OWN)
  if(typeof handAt==='function'){const _ha=handAt;handAt=function(X,Y,f,which){const b=which===1&&shActOn;if(!b)return _ha.apply(this,arguments);
    const m=SPR.farmer;return [Math.round(X-m.ax)+((b[0]+b[2]+(P.dir==='S'?1:0))>>1),Math.round(Y-m.ay)+b[3]];};}
  if(typeof plantFx==='function'&&typeof HAND_OWN!=='undefined'){const _pf=plantFx;plantFx=function(X,Y,f){shActOn=shActBox(f);HAND_OWN=!!shActOn;try{return _pf.apply(this,arguments);}finally{shActOn=null;HAND_OWN=false;}};}
}
// ---- her feet hold the ground (nobody slides, nobody walks on the spot). The walk's and the run's frames come by the ground she has really
// covered, not by the clock. SH_GAIT, per body and clip: her pace (paces of 32 px a second); the px of ground one drawn frame carries, facing by
// facing, for frames 1 to 4 and again 5 to 8 (the run's 3 and 4 push off and fly: they carry more, no foot holds them); the frames she may stop
// from (both feet down, or the passing one); the passing frames. She steps off from a passing frame, its planted foot is where her standing feet
// are, and turns on one. Let go in mid-stride she finishes the step, never into a wall; from both feet down she closes them, then stands. Against
// a wall she stands. Each body has its own px: both are drawn for 4 px of ground a frame side on (LEGS_E4 and him_w.PX).
// A body with no table, or a look with no reset plan, keeps today's speeds and today's clock; a row a plan leaves to today's sheets goes by the
// distance at today's rate (SH_GAIT.today). The camera shortens nothing: a pace is 32 px facing any way. Facing S and N their legs hold 2 px a
// frame, so those facings carry 3
const SH_GAIT={f:{walk:{pace:2.6,px:{E:[4,4,4,4],W:[4,4,4,4],S:[3,3,3,3],N:[3,3,3,3]},end:[1,3,5,7],pass:[3,7]},
  run:{pace:4.8,px:{E:[4,4,5,9],W:[4,4,5,9],S:[3,3,5,9],N:[3,3,5,9]},end:[1,2,5,6],pass:[3,7]}},
 m:{walk:{pace:2.6,px:{E:[4,4,4,4],W:[4,4,4,4],S:[3,3,3,3],N:[3,3,3,3]},end:[1,3,5,7],pass:[3,7]},
  run:{pace:4.8,px:{E:[4,4,5,9],W:[4,4,5,9],S:[3,3,5,9],N:[3,3,5,9]},end:[1,2,5,6],pass:[3,7]}},
 today:c=>(c==='run'?5:3)*PPM/FPS_CLIP[c][2]};
if(SH.on){const T=SH.step={on:false,n:2,dir:'S',clip:'walk',v:0,fx:0,fz:1,close:0},gait=()=>SH.pl&&SH_GAIT[SH.pl.bd]||null;
  const show=clip=>{P.clip='walk';P.t=(Math.floor(T.n)+.5)/FPS_CLIP[clip][2];},fr=()=>Math.floor(T.n)%8+1;
  const near=L=>{const f=Math.floor(T.n);for(const d of [0,1,-1,2,-2,3,-3,4])if(f+d>=0&&L.includes((f+d)%8+1))return f+d;return f;};
  const go=(px,c,G)=>{const own=shCov(SH.pl,'',(c==='run'?4:0)+'NWSE'.indexOf(T.dir),1);for(let i=0;px>0&&i<9;i++){const q=own?G[c].px[T.dir][Math.floor(T.n)%4]:SH_GAIT.today(c),left=(Math.floor(T.n)+1-T.n)*q;if(px<left){T.n+=px/q;return;}T.n=Math.floor(T.n)+1;px-=left;}};
  const stand=G=>{T.on=false;T.close=0;T.n=near(G.walk.pass)%8;P.clip='idle';};
  const _up=update;update=function(dt){const G=gait();PACE.walk=G?G.walk.pace:3;PACE.run=G?G.run.pace:5;const x=P.x,z=P.z,r=_up.apply(this,arguments);if(!G)return r;
    const gone=(x,z)=>Math.max(Math.abs(P.x-x),Math.abs(P.z-z))*PPM,px=gone(x,z);
    if(P.anim||P.sit||S.mode!=='play'||px>PPM){T.on=false;T.close=0;return r;}   // (working, seated, a story's own steps, or put somewhere else through a door)
    if(P.clip==='walk'&&px>.02){const c=P.spd>3.6?'run':'walk',was=T.on&&!T.close;
      if(!was||T.dir!==P.dir)T.n=near(G[c].pass);T.dir=P.dir;if(was)go(px,c,G);T.on=true;T.close=0;T.clip=c;T.v=px/PPM/dt;T.fx=P.fx;T.fz=P.fz;show(c);return r;}
    const wall=P.clip==='walk';if(!T.on){if(wall)P.clip='idle';return r;}
    if(!T.close&&!wall&&!G[T.clip].end.includes(fr())){const x=P.x,z=P.z,m=Math.max(Math.abs(T.fx),Math.abs(T.fz))||1;P.x+=T.fx/m*T.v*dt;P.z+=T.fz/m*T.v*dt;collide(P,.3);
      const e=gone(x,z);if(e>.02){go(e,T.clip,G);if(T.clip==='run')P.spd=G.run.pace;show(T.clip);return r;}}
    if(!T.close){if(T.clip==='walk'&&G.walk.pass.includes(fr())){stand(G);return r;}T.close=.07;T.n=near(G.walk.pass);T.clip='walk';}
    T.close-=dt;if(T.close<=0)stand(G);else show('walk');return r;};}
