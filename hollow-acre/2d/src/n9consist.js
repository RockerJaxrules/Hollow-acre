/* ================= N9 consist (n9consist.js): the whole No. 9, 190 cars (sp/n9plan/consist_v5.txt), walkable end to end on a trip.
   - The order is hand-written: the head end (cab, tender, baggage, mail, crew dormitory), four class blocks of 20-22 cars (Suite,
     First, Second, Third: coaches, a dining car, a bar car and activity cars each), the observation car, two helper engines and 97
     freight cars (the lair at 115, the hearse car at 155, the show-props car at 175), the guard's van at 190.
   - The built cars are in it: the Third coach (86), the Third dining car (87), the sleeper (49: its barrier is the Second/First line),
     the lounge (24) and the observation car (90). Every other car is composed: its type's shell (the kit in spr/lpc/obj/n9f/kit.json
     when the artists have written it; until then the existing coach, sleeper, dining and lounge shells, and placeholder freight
     shells drawn here), pieces laid out from the car's seed into cells, and a detail set from the same seed (number plate, colour
     variant, lamps lit or dead, belongings, wear, the window view's offset; freight: number and owner stencil, damage, light gaps,
     chalk, a tarp, how full). Class looks are a palette map on the shared shells (Suite white and gold, First claret, Second bottle
     green, Third plain wood). No two cars share both a layout and a detail set (the test checks all 190).
   - Rooms are made when you come to them, not at load.
   - By day you walk the train end to end; a class block above your ticket is locked unless you hold the guard's keys or the
     First-class key; the dining cars of your block, the observation car and the freight are open; at the curfew bell the freight is
     chained off. From any end door, by day, you can walk to any car you have already been in (a short fade; the clock moves).
   - By night you stay in your class's block (the Third block: 21 cars), and the ghoul's graph is that block's, made per car from its
     layout (the built Third coach is the template: door nodes at each end, corridor points, every hiding place).
   Only while a trip is on. ================= */
const N9K={rooms:{},built:{},kit:null,cg:null,kitReady:0,kitP:null,on:false,base:0,saved:null,breathT:0,
  allClass:true};   // the test pass (owner: "for the test run I should be able to access all classes... we don't have a way of upgrading yet"): by day every class's door opens to any ticket; the night still starts in your own berth; false once upgrades exist
// ---------------------------------------------------------------- the order (front to rear)
const N9C_FA=['BHHFBTGHBFHBTGFHBH','L','GFBHTBHGFHBTBGFHHBTFGBHT'].join('');   // 97-139 (115 the lair)
const N9C_FB=['HHGHTHBFGHHTHB','E','HGHFBHTGHHFBHGTHHBF','P','GFHBTHHGFBHTHG'].join('');   // 141-189 (155 the hearse car, 175 the props)
const N9C_LET={B:'boxcar',H:'hopper',G:'gondola',F:'flat_timber',T:'tank',L:'lair',E:'hearse',P:'props'};
function n9cUnits(){const U=[null];const add=(type,cls,name,o)=>U.push(Object.assign({u:U.length,type,cls,name},o||{}));
  add('cab','crew','The locomotive cab');add('tender','crew','The tender');add('baggage','crew','The baggage car');add('mail','crew','The mail and post-office car');add('dorm','crew','The crew dormitory');
  for(let i=0;i<16;i++)add('suite','suite','Suite car '+(i+1));add('dining','suite','The Suite dining car');add('bar','suite','The champagne bar');add('lounge','suite','The lounge',{room:'n9n_lounge'});
  add('library','suite','The library car');add('bath','suite','The bath and barber car');
  for(let i=0;i<17;i++)add('sleeper','first','Sleeper '+(i+1));add('dining','first','The First dining car');add('bar','first','The club bar');add('smoking','first','The smoking room');
  add('cards','first','The card room');add('parlour','first','The ladies’ parlour');
  add('sleeper','second','The sleeper',{room:'n9n_sleeper'});for(let i=0;i<16;i++)add('second','second','Coach '+(i+1)+', Second');add('dining','second','The Second dining car');add('bar','second','The Second bar car');add('games','second','The games and reading car');
  for(let i=0;i<17;i++)add('third','third','Coach '+(i+1)+', Third');add('third','third','Coach 18, Third (your berth)',{room:'n9n_third'});add('dining','third','The Third dining car',{room:'n9n_dining'});
  add('tavern','third','The tavern car');add('games','third','The games car');
  add('obs','shared','The observation car',{room:'n9n_obs'});add('helper','freight','Helper engine 1');
  add('stock','freight','Stock car (horses)');add('stock','freight','Stock car (cattle)');add('stock','freight','Stock car (horses)');add('goods','freight','The goods car');add('reefer','freight','The reefer');
  for(const ch of N9C_FA)add(N9C_LET[ch],'freight','');add('helper','freight','Helper engine 2');for(const ch of N9C_FB)add(N9C_LET[ch],'freight','');add('guards_van','freight','The guard’s van');
  for(const x of U)if(x&&!x.name)x.name={boxcar:'Boxcar',hopper:'Hopper',gondola:'Ore gondola',flat_timber:'Timber flat',tank:'Tank car',lair:'Boxcar 4409',hearse:'The hearse car',props:'The show-props car'}[x.type]+' '+x.u;
  return U;}
const N9C_U=n9cUnits();
const N9C_N=N9C_U.length-1;   // 190
const N9C_RANK={crew:9,suite:4,first:3,second:2,third:1,shared:0,freight:0};
const n9cOpenType=t=>t==='dining'||t==='obs';   // (dining cars and the observation car: every class by day, through your own side)
// ---------------------------------------------------------------- the kits (spr/lpc/obj/n9f/): kit.json, the rooms artist's shells, pieces and class palettes;
// cg_pieces.json, the character artist's pieces and sets. Both are read as they are (top-level keys starting "_" are not car types).
// Fetched when a trip is first on, so a game without a trip never loads them.
const N9C_DIR='spr/lpc/obj/n9f/';
const N9C_KITT={boxcar:['box_wood','box_steel'],lair:['box_wood'],hearse:['goods'],props:['box_wood'],baggage:['box_wood','box_steel'],hopper:['coal'],tender:['coal'],gondola:['ore'],flat_timber:['timber'],
  tank:['tank'],stock:['cattle'],helper:['helper'],cab:['helper'],guards_van:['guard'],goods:['goods'],reefer:['reefer'],mail:['mail'],second:['second_coach'],suite:['suite'],bath:['bath_barber'],dorm:['coach_bare'],
  dining:['dining_bare'],tavern:['dining_bare'],bar:['lounge_bare'],library:['lounge_bare'],smoking:['lounge_bare'],cards:['lounge_bare'],parlour:['lounge_bare'],games:['lounge_bare'],third:['coach_bare'],sleeper:['coach_bare']};
const N9C_FAM={dining_bare:'dining',lounge_bare:'lounge',coach_bare:'coach',second_coach:'coach'};   // which class palette a shell takes
const N9C_BUILT={third:'room_n9n_third',sleeper:'room_n9n_sleeper'};   // the built shells serve the Third coaches (their berths) and the First sleepers (their cabin doors)
// the wall lamps of each shell (as the built cars'): their lit overlays are the built cars' own
const N9C_SCON={room_n9n_third:['third',[4.95,9.85,13.6]],coach_bare:['third',[4.95,9.85,13.6]],room_n9n_sleeper:['sleeper',[2.4,5.0,8.0,10.4,13.2,15.8]],dining_bare:['dining',[2.3,5.4,9.4,12.47,14.84]],lounge_bare:['lounge',[4.19,7.69,10.44,13.5]]};
const N9C_HIDE=new Set(['n9n_locker','n9n_press']);
const N9C_DECAL=/^cg_(dmg_|rust_|paintloss_|chalk_|owner_|numbers)/;
const N9C_TALL=/bar_back|bookcase|piano|sorting_rack|hooks|basin_mirror/;
N9K.asked={};N9K.nofw={};N9K.decals=[];
function n9cLoad(L){for(const src of L){if(!src||IMG[src]||N9K.asked[src])continue;N9K.asked[src]=1;const im=new Image();
  im.onload=()=>{IMG[src]=im;for(const id of N9K.nofw[src]||[]){SPR[id].fw=im.width;SPR[id].fh=im.height;}};im.src=(typeof PACK!=='undefined'&&PACK[src])||(src+'?b='+BUILD_ID);}}
// a kit piece as a sprite of the game's (its night picture as the night variant, as interior.js's lamps): kit.json's own pieces give
// their anchor and a foot in tiles about it; cg_pieces.json's give a foot in image px (its front edge is the contact row)
function n9cPiece(p){if(!p||!p.id||!p.img||SPR[p.id])return;let ax,ay,hw,dz;
  if(p.ax!=null){ax=p.ax;ay=p.ay;const f=p.foot||[-.5,-.3,.5,0];hw=(f[2]-f[0])/2;dz=Math.max(.15,-f[1]);}
  else{const f=p.foot||[0,0,p.w,p.h];ax=Math.round(f[0]+f[2]/2);ay=f[1]+f[3]-1;hw=Math.max(.15,f[2]/64);dz=Math.max(.15,f[3]/32);}
  const z=String(p.zone||'').toLowerCase(),fw=p.w||0,fh=p.h||0;
  const kind=N9C_DECAL.test(p.id)?'decal':/corner/.test(z)?'corner':/wall/.test(z)?(N9C_TALL.test(p.id)||fh>36||!fh?'wall':'hung'):(fw&&fw<=18&&fh<=18?'small':'floor');
  SPR[p.id]={src:N9C_DIR+p.img,fw:fw||64,fh:fh||64,ax,ay,foot:[0,0,0,0],n9c:{hw:Math.min(1.2,hw),dz,kind,max:p.max||2}};
  if(!fw)(N9K.nofw[N9C_DIR+p.img]=N9K.nofw[N9C_DIR+p.img]||[]).push(p.id);
  if(p.night)SPR[p.id+'_n']=Object.assign({},SPR[p.id],{src:N9C_DIR+p.night});
  if(kind==='decal'||kind==='hung'||kind==='small')N9K.decals.push(p.id);}
// the night slice's own furniture, as pieces (against the back wall; the extinguisher hangs on it)
function n9cMeta(id){const m=SPR[id];if(!m)return {hw:.3,dz:.3,kind:'wall',max:1};if(m.n9c)return m.n9c;
  return m.n9c={hw:Math.max(.15,Math.min(1.1,(m.fw||30)/64-.04)),dz:.3,kind:id==='n9n_extinguisher'?'ext':'wall',max:/chair/.test(id)?2:1};}
function n9cKitLoaded(){const K=N9K.kit||{},G=N9K.cg||{},L=[];
  for(const t in K){if(t[0]==='_')continue;for(const p of K[t].pieces||[])n9cPiece(p);}
  for(const t in G.types||{}){if(t[0]==='_')continue;for(const p of G.types[t]||[])n9cPiece(p);}
  for(const t in G.sets||{}){if(t[0]==='_')continue;for(const p of G.sets[t]||[])n9cPiece(p);}
  const V=K._variation||{};for(const w of V.wear||[])L.push(N9C_DIR+w.img);for(const d of V.lamp_dead||[])L.push(N9C_DIR+d.img);
  if(V.plates)L.push(N9C_DIR+V.plates.blank3,N9C_DIR+V.plates.blank4,N9C_DIR+V.plates.digits);
  for(const id of N9K.decals)L.push(SPR[id].src,SPR[id+'_n']&&SPR[id+'_n'].src);n9cLoad(L);}
function n9cKitFetch(){if(N9K.kitP)return N9K.kitP;const get=f=>fetch(N9C_DIR+f+'?b='+BUILD_ID).then(r=>r.ok?r.json():null).catch(()=>null);
  return N9K.kitP=Promise.all([get('kit.json'),get('cg_pieces.json')]).then(([k,g])=>{N9K.kit=k;N9K.cg=g;try{n9cKitLoaded();}catch(e){console.warn('n9c kit',e);}N9K.kitReady=1;});}
// a shell with its class palette and the car's upholstery variant (_variation: exact [from, to] colour pairs), made once per combination
const n9cHex=s=>typeof s==='string'?parseInt(s.replace('#','').slice(0,6),16):((s[0]<<16)|(s[1]<<8)|s[2]);
function n9cMapped(src,maps){const im=IMG[src];if(!im||!im.width){n9cLoad([src]);return null;}if(!maps.length)return src;const key='mem:n9c|'+src+'|'+maps.join('+');if(IMG[key])return key;
  const P=(N9K.kit&&N9K.kit._variation&&N9K.kit._variation.palettes)||{};const M=new Map();for(const m of maps)for(const pr of P[m]||[])M.set(n9cHex(pr[0]),n9cHex(pr[1]));
  const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const g=c.getContext('2d');g.drawImage(im,0,0);
  if(M.size){const d=g.getImageData(0,0,c.width,c.height),A=d.data;for(let i=0;i<A.length;i+=4){if(!A[i+3])continue;const t=M.get((A[i]<<16)|(A[i+1]<<8)|A[i+2]);if(t!==undefined){A[i]=t>>16;A[i+1]=(t>>8)&255;A[i+2]=t&255;}}g.putImageData(d,0,0);}
  IMG[key]=c;return key;}
const n9cCls=x=>/^(suite|first|second|third)$/.test(x.cls)?x.cls:'';
// the picture of car u's shell, by night (the room's own) or by day (n9day.js draws it over by day, as the built cars' relights)
function n9cShellSrc(u,night){const x=N9C_U[u],C=N9K.rooms[u];if(!C||!C.D)return null;const D=C.D,K=N9K.kit||{},V=K._variation||{},cls=n9cCls(x),CL=cls&&V.classes&&V.classes[cls];
  const built=N9C_BUILT[x.type];let file,fam=null;
  if(built){file=SPR[built+(night?'':'_day')].src;fam=x.type==='third'?'coach':null;}
  else{const k=K[C.kt];if(!k||!k.shell){if(!night)return null;const fk=n9cFreightShell(x.type);return SPR[fk].src;}
    const sh=(D.sv&&k.shell.variants&&k.shell.variants[D.sv-1])||k.shell;file=N9C_DIR+(night?sh.night:sh.day);fam=N9C_FAM[C.kt]||null;}
  const maps=[];if(CL){if(fam&&CL.shell&&CL.shell[fam])maps.push(CL.shell[fam]);const up=CL.upholstery&&CL.upholstery[(D.v||0)%CL.upholstery.length];if(typeof up==='string'&&up)maps.push(up);}
  return n9cMapped(file,maps);}
function n9cShellTick(u){const k='room_'+n9cKey(u);if(!SPR[k]||!/^mem:/.test(SPR[k].src))return;for(const night of [1,0]){const key='mem:'+k+(night?'':'_day');if(IMG[key])continue;const s=n9cShellSrc(u,night);if(s&&IMG[s])IMG[key]=IMG[s];}}
// placeholder freight shells (only if the kit could not be read): drawn once per type
const n9cH=(a,b)=>{const v=Math.sin(a*12.9898+b*78.233)*43758.5453;return v-Math.floor(v);};
function n9cFreightShell(type){const key='room_n9c_'+type;if(SPR[key])return key;const w=18,fw=24+w*32,fh=208;const c=document.createElement('canvas');c.width=fw;c.height=fh;const g=c.getContext('2d');
  const P=(x,y,ww,hh,col)=>{g.fillStyle=col;g.fillRect(x,y,ww,hh);};P(0,0,fw,fh,'#140c0a');for(let x=12;x<fw-12;x+=8){const k=n9cH(x,type.length);P(x,18,8,82,k<.5?'#5a3a24':'#4a2e1c');}
  for(let y=100;y<196;y+=8)for(let x=12;x<fw-12;x+=32)P(x+(y/8%2)*16,y,32,8,n9cH(x,y)<.5?'#3a2a1e':'#33251a');P(0,0,12,fh,'#2a1a14');P(fw-12,0,12,fh,'#2a1a14');P(0,196,fw,12,'#3a2418');
  IMG['mem:'+key]=c;SPR[key]={src:'mem:'+key,fw,fh,ax:0,ay:0,foot:[0,0,0,0],side:12,top:100,room:{w,d:3,door:-6,theme:'coach',windows:[]}};return key;}
// ---------------------------------------------------------------- the layouts: planned, not scattered (owner). For each car type two or three PLANS, written like
// a car's floor plan: the aisle along the car (z 1.55 to 2.3) is the walk line and never has anything on it; furniture in working groups
// (seats facing across a table, chairs turned to the windows, stools along the counter, cargo stacked against both walls and lashed in
// rows with the access path down the middle); a service end (the pantry, the bar's back, the stove); lamps at even spacing; luggage on
// the racks and under the seats. Each plan is a row of SLOTS, "role x row" (x in tiles from the car's west end, 0 to 18):
//   row  b  against the back wall        c  the chair line before it (chairs turned to the windows, stools at a counter)
//        f  along the near wall           e  hung on the back wall low (the extinguisher)
//        u  on the floor under a seat     r  on the luggage rack (high on the back wall)    wNN  hung on the wall, NN px up
//   role!  the slot is never left empty (the bed, the counter, the pantry, a place to hide in the night block)
// The seed chooses only: the plan, the piece in each slot (from its role's pieces below), which slots stay empty (at most one in five),
// and the detail set (palette, lamps, wear, number, the belongings set on seats, tables and racks). Re-plan here (Friday).
const N9C_PLAN={
  third:['luggage 2.3 b|ext 2.75 e|bay 6.45 b|bay 10.8 b|trunk 14.35 b|hide! 15.8 b|under 6.45 u|under 10.8 u|rack 3.95 r|rack 8.95 r|rack 12.65 r',
         'hide! 2.25 b|ext 2.9 e|bay 6.45 b|side 10.3 b|trunk 11.25 b|coat 14.1 b|luggage 15.55 b|under 6.45 u|under 11.0 u|rack 3.95 r|rack 8.95 r|rack 12.65 r',
         'luggage 2.3 b|bay 6.45 b|bay 10.8 b|coat 14.0 b|hide! 15.3 b|ext 16.1 e|under 6.45 u|under 10.8 u|rack 3.95 r|rack 8.95 r|rack 12.65 r'],
  sleeper:['coat 1.95 b|ext 2.75 e|press 7.5 b|trunk 10.35 b|side 13.45 b|umbrella 16.0 b|case 5.0 f|case 11.0 f',
           'umbrella 1.95 b|ext 2.6 e|side 7.6 b|press 10.4 b|coat 13.45 b|trunk 15.9 b|case 8.0 f|case 13.0 f',
           'trunk 2.2 b|coat 7.5 b|side 8.2 b|coat 10.0 b|press 13.45 b|ext 16.1 e|case 4.5 f|case 15.0 f'],
  second:['coat 3.2 b|case 5.7 b|ext 8.2 e|case 10.7 b|umbrella 13.2 b|case 15.6 b|case 6.0 f|case 12.0 f|hat 8.2 w44',
          'case 3.2 b|ext 5.7 e|coat 8.2 b|case 13.2 b|umbrella 15.6 b|case 3.5 f|case 9.5 f|case 14.5 f|hat 10.7 w44',
          'umbrella 3.2 b|case 5.7 b|coat 10.7 b|ext 13.2 e|case 15.6 b|case 8.0 f|case 11.0 f|hat 5.7 w44'],
  suite:['plant 3.25 b|settee 4.5 b|teaTable 4.5 c|desk 5.85 b|bed! 8.0 b|club 10.3 b|side 11.15 b|club 12.0 b|lamp 12.85 b|bed! 15.0 b|trunk 15.0 f|case 2.0 f',
         'club 3.15 b|teaTable 4.0 b|club 4.85 b|plant 5.85 b|bed! 8.0 b|screen 7.2 f|lamp 10.0 b|settee 11.5 b|teaTable 11.5 c|desk 12.95 b|bed! 15.0 b|case 16.0 f',
         'desk 3.2 b|lamp 4.05 b|settee 5.3 b|bed! 8.0 b|trunk 8.0 f|plant 10.15 b|club 11.15 b|teaTable 12.0 b|club 12.85 b|bed! 15.0 b|screen 15.0 f|case 2.0 f'],
  dining:['ext 1.85 e|chairL 2.68 b|table! 3.4 b|chairR 4.14 b|chairL 6.68 b|table! 7.4 b|chairR 8.12 b|chairL 10.68 b|table! 11.4 b|chairR 12.12 b|pantry! 15.8 b',
          'pantry! 2.2 b|chairL 4.28 b|table! 5.0 b|chairR 5.72 b|chairL 8.28 b|table! 9.0 b|chairR 9.72 b|chairL 12.28 b|table! 13.0 b|chairR 13.72 b|ext 16.1 e',
          'ext 1.85 e|chairL 2.48 b|table! 3.2 b|chairR 3.92 b|chairL 5.78 b|table! 6.5 b|chairR 7.22 b|chairL 9.08 b|table! 9.8 b|chairR 10.52 b|chairL 12.38 b|table! 13.1 b|chairR 13.82 b|pantry! 15.8 b'],
  bar:['barBack! 2.6 b|counter! 4.6 b|stool 3.95 c|stool 4.6 c|stool 5.25 c|club 7.2 b|barTable 8.0 b|club 8.8 b|club 10.7 b|barTable 11.5 b|club 12.3 b|plant 13.7 b|ash 14.5 b|club 15.4 b',
       'club 2.6 b|barTable 3.4 b|club 4.2 b|club 6.1 b|barTable 6.9 b|club 7.7 b|plant 9.4 b|ash 10.2 b|counter! 13.0 b|stool 12.35 c|stool 13.0 c|stool 13.65 c|barBack! 15.2 b',
       'barBack! 2.6 b|counter! 4.6 b|stool 3.95 c|stool 4.6 c|stool 5.25 c|faceWin 7.6 c|barTable 8.4 b|faceWin 9.2 c|faceWin 11.0 c|barTable 11.8 b|faceWin 12.6 c|plant 14.0 b|club 15.3 b'],
  tavern:['barBack! 2.6 b|counter! 4.6 b|stool 3.95 c|stool 4.6 c|stool 5.25 c|tavTable 8.3 b|tavBench 8.3 c|dart 9.9 w44|tavTable 11.5 b|tavBench 11.5 c|hide! 13.55 b|barrels 15.3 b',
          'barrels 2.45 b|hide! 3.85 b|tavTable 6.0 b|tavBench 6.0 c|dart 7.6 w44|tavTable 9.2 b|tavBench 9.2 c|counter! 12.6 b|stool 11.95 c|stool 12.6 c|stool 13.25 c|barBack! 14.8 b'],
  library:['bookcase 2.4 b|bookcase 3.5 b|desk 5.1 b|globe 6.2 b|faceWin 8.0 c|teaTable 8.8 b|faceWin 9.6 c|reading 11.3 b|lamp 12.1 b|bookcase 13.4 b|bookcase 14.5 b|reading 15.6 b',
           'reading 2.4 b|lamp 3.2 b|bookcase 4.1 b|bookcase 5.2 b|bookcase 6.3 b|desk 8.2 b|globe 9.3 b|faceWin 11.0 c|teaTable 11.8 b|faceWin 12.6 c|bookcase 14.2 b|bookcase 15.3 b'],
  smoking:['club 2.6 b|ash 3.4 b|club 4.2 b|humidor 6.0 b|club 7.6 b|ash 8.4 b|club 9.2 b|club 11.4 b|ash 12.2 b|club 13.0 b|plant 15.0 b',
           'plant 2.5 b|faceWin 4.0 c|ash 4.8 c|faceWin 5.6 c|faceWin 7.2 c|club 10.0 b|humidor 10.9 b|club 11.8 b|club 13.8 b|ash 14.6 b|club 15.4 b'],
  cards:['club 2.5 b|cards 3.4 b|club 4.3 b|club 6.7 b|cards 7.6 b|club 8.5 b|club 10.9 b|cards 11.8 b|club 12.7 b|hide! 15.0 b',
         'barTable 2.6 b|club 4.0 b|cards 4.9 b|club 5.8 b|club 8.1 b|cards 9.0 b|club 9.9 b|club 12.2 b|cards 13.1 b|club 14.0 b|hide! 15.6 b'],
  parlour:['piano 2.7 b|reading 4.2 b|settee 6.0 b|teaTable 6.0 c|plant 7.6 b|faceWin 9.6 c|teaTable 10.4 b|faceWin 11.2 c|hat 12.6 w46|faceWin 13.4 c|reading 15.3 b',
           'faceWin 2.8 c|teaTable 3.6 b|faceWin 4.4 c|faceWin 6.0 c|plant 6.8 b|settee 9.8 b|teaTable 9.8 c|hat 11.5 w46|reading 12.4 b|piano 14.5 b|plant 15.7 b'],
  bath:['barber! 2.6 b|barber 4.2 b|basin 5.6 b|towel 6.6 w42|plant 8.6 b|ash 9.3 b|towel 12.0 w42',
        'barber! 3.0 b|barber 4.6 b|towel 5.9 w42|basin 7.2 b|ash 8.6 b|towel 13.5 w42'],
  mail:['hamper 2.6 b|mailbags 3.0 f|sortTable! 5.0 c|wallLamp 6.0 w46|sortTable 9.5 c|wallLamp 12.0 w46|hamper 12.8 b|mailbags 14.6 f',
        'hamper 4.0 b|wallLamp 4.5 w46|mailbags 6.2 f|sortTable! 7.6 c|wallLamp 10.5 w46|hamper 11.0 b|sortTable 13.0 c|mailbags 13.5 f'],
  dorm:['crewLocker 2.0 b|kitBag 2.6 f|crewLocker 6.0 b|crewLocker 6.6 b|coat 7.3 b|wallLamp 6.45 w46|kitBag 9.0 f|crewLocker 10.4 b|trunk 11.2 b|wallLamp 10.8 w46|kitBag 14.0 f|crewLocker 14.4 b|coat 15.0 b',
        'trunk 2.3 b|kitBag 4.0 f|coat 6.0 b|crewLocker 6.8 b|wallLamp 6.45 w46|kitBag 10.0 f|crewLocker 10.4 b|kitBag 11.2 b|wallLamp 10.8 w46|crewLocker 14.3 b|crewLocker 14.9 b|trunk 15.8 b'],
  boxcar:['crateStack 2.4 b|crateStack 3.4 b|crate 4.4 b|longCrate 5.9 b|sacks 7.6 b|sacks 9.0 b|barrelsF 10.7 b|crate 12.1 b|crateStack 13.2 b|crate 14.3 b|crateStack 15.4 b|crate 2.5 f|barrelsF 4.0 f|sacks 5.7 f|longCrate 7.6 f|tarp 10.0 f|crate 11.9 f|barrelsF 13.4 f|crate 15.1 f',
          'sacks 2.6 b|sacks 3.9 b|sacks 5.2 b|crateStack 6.6 b|crateStack 7.7 b|barrelsF 9.2 b|barrelsF 10.6 b|crate 12.0 b|crate 12.9 b|longCrate 14.6 b|crate 2.8 f|crate 3.7 f|tarp 6.2 f|barrelsF 9.0 f|sacks 11.4 f|sacks 12.8 f|crate 15.0 f',
          'longCrate 2.8 b|longCrate 4.7 b|longCrate 6.6 b|crateStack 8.4 b|crate 9.5 b|longCrate 11.2 b|longCrate 13.1 b|crateStack 14.8 b|tarp 3.5 f|tarp 5.2 f|sacks 8.2 f|crate 11.0 f|crate 11.9 f|barrelsF 14.2 f'],
  baggage:['trunk 2.4 b|case 3.3 b|trunk 4.2 b|crateStack 5.5 b|case 6.6 b|trunk 7.5 b|mailbagsF 9.0 b|trunk 10.5 b|case 11.4 b|trunk 12.3 b|crate 13.6 b|crateStack 14.8 b|case 3.0 f|trunk 5.0 f|case 9.0 f|trunk 13.0 f|case 15.0 f',
           'crateStack 2.4 b|trunk 3.5 b|trunk 4.4 b|case 5.3 b|mailbagsF 6.8 b|mailbagsF 8.3 b|trunk 9.8 b|case 10.7 b|trunk 11.6 b|crate 12.9 b|trunk 14.0 b|case 14.9 b|trunk 15.8 b|trunk 2.6 f|case 6.0 f|trunk 11.0 f|case 14.0 f'],
  props:['crateStack 2.4 b|prop 3.5 b|crate 4.4 b|prop 5.3 b|longCrate 6.8 b|tarp 8.8 b|prop 10.2 b|crateStack 11.2 b|crate 12.3 b|prop 13.3 b|crateStack 14.4 b|prop 15.5 b|prop 3.0 f|crate 5.0 f|prop 7.5 f|crate 12.5 f|prop 15.0 f',
         'prop 2.3 b|crateStack 3.3 b|crateStack 4.4 b|prop 5.4 b|tarp 7.0 b|prop 8.5 b|longCrate 10.0 b|prop 11.4 b|crate 12.3 b|prop 13.2 b|crateStack 14.3 b|prop 15.4 b|crate 2.6 f|prop 4.5 f|tarp 9.0 f|prop 13.0 f'],
  lair:['crate 2.6 b|sacks 4.0 b|crate 13.2 b|sacks 14.6 b|crate 3.0 f|tarp 15.0 f',
        'sacks 2.7 b|crate 3.9 b|crate 14.2 b|tarp 3.6 f|sacks 14.8 f'],   /* its middle bare: the seal, and what is behind it */
  motorcar:['crate 2.6 b|crate 3.5 b|crateStack 4.6 b|carSheet! 8.0 b|tarp 11.0 b|crate 12.4 b|crateStack 13.5 b|crate 14.6 b|crate 2.8 f|crate 13.5 f|tarp 15.2 f'],
  hearse:['coffin 2.8 b|coffin 4.7 b|coffin 6.6 b|coffin 8.5 b|tarp 10.6 b|coffin 12.4 b|coffin 14.3 b|coffin 4.0 f|coffin 8.0 f|coffin 12.0 f|tarp 15.0 f',
          'coffin 2.8 b|coffin 4.7 b|coffin 6.6 b|tarp 8.9 b|coffin 11.4 b|coffin 13.3 b|coffin 15.2 b|coffin 6.0 f|coffin 10.0 f|tarp 13.6 f'],
  reefer:['ice 2.5 b|ice 3.6 b|hooks 5.2 b|hooks 6.7 b|crate 8.2 b|hooks 9.7 b|hooks 11.2 b|crate 12.6 b|ice 14.0 b|ice 15.1 b|crate 2.8 f|iceS 4.6 f|crate 12.0 f|iceS 14.6 f',
          'crate 2.4 b|crate 3.3 b|hooks 4.9 b|hooks 6.4 b|hooks 7.9 b|ice 9.6 b|ice 10.7 b|hooks 12.3 b|hooks 13.8 b|ice 15.4 b|iceS 3.0 f|crate 6.0 f|iceS 10.0 f|crate 14.0 f'],
  stock:['hayStack 2.6 b|hay 3.9 b|trough 5.5 b|feedbin 7.2 b|trough 9.0 b|feedbin 10.8 b|trough 12.6 b|hay 14.2 b|hayStack 15.4 b|hay 2.8 f|feedbin 9.0 f|hay 15.0 f',
         'hay 2.3 b|hay 3.1 b|hayStack 4.6 b|trough 7.0 b|trough 9.0 b|feedbin 10.6 b|hayStack 13.2 b|hay 14.7 b|sack 15.6 b|hayStack 3.0 f|hay 14.5 f'],
  hopper:['coal 3.2 b|coalS 5.4 b|coal 7.6 b|coalS 9.8 b|coal 12.0 b|coalS 14.3 b|coalS 3.0 f|coal 8.8 f|coalS 14.5 f',
          'coalS 2.4 b|coal 4.2 b|coal 6.6 b|coalS 8.6 b|coal 10.6 b|coal 13.0 b|coalS 15.2 b|coal 4.0 f|coalS 10.0 f|coal 14.0 f'],
  gondola:['ore 3.0 b|oreS 4.8 b|ore 6.6 b|oreS 8.4 b|ore 10.2 b|oreS 12.0 b|ore 13.8 b|oreS 15.5 b|oreS 3.0 f|ore 9.0 f|oreS 14.8 f',
           'oreS 2.4 b|ore 4.0 b|ore 6.0 b|oreS 7.8 b|ore 9.6 b|ore 11.6 b|oreS 13.4 b|ore 15.1 b|ore 5.0 f|oreS 11.0 f'],
  flat_timber:['logs 3.5 b|logs 8.0 b|logs 12.5 b|logs 5.5 f|logs 10.5 f|logs 14.6 f',
               'logs 3.2 b|logs 6.4 b|logs 9.6 b|logs 12.8 b|logs 4.5 f|logs 11.5 f'],
  tank:['valve 5.0 c|dome! 9.0 c|valve 13.0 c|valve 9.0 f',
        'valve 4.0 c|dome! 7.0 c|valve 11.5 c|valve 14.5 f'],   /* (the tank's floor is its catwalk, from z 1.06) */
  guards_van:['gDesk! 2.4 b|wallLamp 3.0 w46|flags 5.0 w48|wallLamp 9.0 w46|crate 9.8 b|barrelG 11.0 b|sackG 12.5 b|crate 14.0 b|wallLamp 15.0 w46|crate 15.2 b|sackG 12.0 f',
              'crate 2.5 b|wallLamp 3.0 w46|crate 3.4 b|sackG 4.6 b|barrelG 6.0 b|wallLamp 9.0 w46|flags 12.4 w48|gDesk! 14.2 b|wallLamp 15.0 w46|crate 15.6 b|sackG 5.0 f'],   /* (its stove is in the shell) */
  helper:['coalS 2.8 b|coalS 4.0 b|wallLamp 4.5 w46|wallLamp 9.0 w46|wallLamp 13.5 w46|coalS 14.0 b|coalS 15.2 b|coalS 3.4 f',
          'coalS 2.6 b|wallLamp 3.5 w46|wallLamp 9.0 w46|coalS 13.6 b|wallLamp 14.5 w46|coalS 14.8 b|coalS 3.0 f|coalS 15.0 f']};
// which plans a type takes (one plan list serves several types)
const N9C_PLANOF={games:'cards',tender:'hopper',cab:'helper',goods:x=>x.u===95?'motorcar':'boxcar'};
// the pieces each role may take ({b}: the class's own bar, from the character artist's sets; 'hide' is a locker in the night block)
const N9C_ROLE={
  bay:['n9n_bay','n9n_bay_2'],luggage:['n9n_luggage_stand','n9n_trunk','cg_case_a','cg_case_b'],trunk:['n9n_trunk','cg_case_c','cg_case_a'],press:['n9n_press','n9n_locker'],
  coat:['n9n_coat_rack'],side:['n9n_side_table'],ext:['n9n_extinguisher'],umbrella:['n9n_umbrella','cg_umbrella','cg_guitar_case'],
  case:['cg_case_a','cg_case_b','cg_case_c','cg_basket','cg_hatbox_a','cg_birdcage'],under:['cg_case_a','cg_case_b','cg_case_c','cg_basket'],rack:['cg_case_a','cg_case_b','cg_case_c','cg_hatbox_a','cg_hatbox_b','cg_basket'],
  hat:['cg_coat_rack','cg_shawl'],table:['n9n_table','n9n_table_2','n9n_table_3'],chairL:['n9n_chair_l','n9n_chair_l2'],chairR:['n9n_chair_r','n9n_chair_r2','n9n_chair_r3'],pantry:['n9n_pantry'],
  barBack:['cg_bar_back{b}'],counter:['cg_bar_counter{b}'],stool:['cg_bar_stool','cg_bar_stool_b'],barTable:['cg_bar_table','cg_bar_table_b'],
  club:['cg_club_chair','cg_club_chair_b'],reading:['cg_reading_chair','cg_club_chair'],faceWin:['n9n_back_club','n9n_back_wing','n9n_back_tub'],plant:['cg_fern','n9n_fern','n9n_palm'],ash:['cg_ashtray_stand','n9n_ash_stand'],
  lamp:['n9n_std_lamp'],settee:['cg_settee','n9n_loveseat'],teaTable:['cg_tea_table','n9n_tea_table'],desk:['cg_writing_desk','n9n_writing_desk'],bed:['fx_bed_double'],screen:['fx_bath_screen'],
  bookcase:['cg_bookcase'],globe:['cg_globe'],humidor:['cg_humidor'],cards:['cg_card_table','cg_draughts_table','cg_dice_table'],piano:['cg_piano'],
  tavTable:['cg_tavern_table'],tavBench:['cg_tavern_bench'],barrels:['cg_barrels','cg_barrels_b','cg_barrel'],dart:['cg_dartboard'],
  barber:['cg_barber_chair'],basin:['cg_basin_mirror'],towel:['cg_towel_rack'],sortTable:['cg_sorting_table'],hamper:['cg_mail_hamper'],mailbags:['cg_mailbags'],
  crewLocker:['cg_crew_locker'],kitBag:['cg_kit_bag'],wallLamp:['cg_lamp'],
  crateStack:['cg_crate_stack','cg_crate_l','cg_crate_l_b'],crate:['cg_crate_m','cg_crate_m_b','cg_crate_m_c','cg_crate_s','cg_crate_s_b','cg_crate_s_c'],longCrate:['cg_crate_long','cg_crate_long_b'],
  sacks:['cg_sacks','cg_sacks_b','cg_sack','cg_sack_b','cg_sack_c'],barrelsF:['cg_barrels','cg_barrels_b','cg_barrel','cg_barrel_b','cg_barrel_c'],tarp:['cg_tarp','cg_tarp_b'],mailbagsF:['cg_mailbags'],
  prop:['cg_birdcage','cg_guitar_case','cg_hatbox_a','cg_hatbox_b','cg_case_b','cg_umbrella','cg_basket'],carSheet:['cg_car_sheet'],coffin:['cg_coffins3','cg_coffin'],
  ice:['cg_ice'],iceS:['cg_ice_small'],hooks:['cg_hooks'],hay:['cg_hay'],hayStack:['cg_hay_stack'],trough:['cg_trough'],feedbin:['cg_feedbin'],sack:['cg_sack_b'],
  coal:['cg_coal_1','cg_coal_2'],coalS:['cg_coal_3','cg_coal_4'],ore:['cg_ore_1','cg_ore_2'],oreS:['cg_ore_3'],logs:['cg_logs_1','cg_logs_2','cg_logs_3'],
  dome:['cg_tankdome'],valve:['cg_valvewheel'],stove:['cg_stove'],gDesk:['cg_desk'],flags:['cg_flags'],barrelG:['cg_barrel_b'],sackG:['cg_sack']};
const N9C_BAR={suite:'_suite',first:'',second:'_second',third:'_tavern'};
const N9C_HOSTROLE=new Set(['bay','table','barTable','tavTable','cards','teaTable','desk','sortTable','counter','trunk','settee','side','bed','gDesk']);
// the small things set on seats, tables, counters and bunks (the character artist's: marked "floor", too small to stand alone)
const n9cSmall=x=>/bar|tavern/.test(x.type)?['cg_bottles','cg_newspaper']:x.type==='library'?['cg_book','cg_newspaper']:x.type==='mail'?['cg_parcel']:n9cFreightish(x)?[]:['cg_newspaper','cg_book','cg_bottles','cg_hatbox_a','cg_hatbox_b','cg_parcel'];
function n9cRolePool(role,x){const L=role==='hide'?(x.block?['n9n_locker']:['cg_fern','n9n_fern','n9n_palm']):(N9C_ROLE[role]||[]);const b=N9C_BAR[x.type==='tavern'?'third':x.cls]||'';return L.map(id=>id.replace('{b}',b)).filter(id=>SPR[id]);}
function n9cPlans(x){const p=N9C_PLANOF[x.type];const k=typeof p==='function'?p(x):p||x.type;return N9C_PLAN[k]||N9C_PLAN.boxcar;}
const n9cSlots=s=>s.split('|').map(t=>{const [r,xx,row]=t.trim().split(/\s+/);return {role:r.replace('!',''),req:r.endsWith('!'),x:+xx,row};});
// the seed (mulberry32)
function n9cRng(s){let a=s>>>0;return ()=>{a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return ((t^(t>>>14))>>>0)/4294967296;};}
const n9cTop=id=>{const m=SPR[id];return m?Math.max(6,Math.min(24,Math.round(m.ay*.45))):12;};   // how high a piece's top is (px), for what is set on it
const n9cFreightish=x=>x.cls==='freight'||/^(cab|tender|baggage)$/.test(x.type);
const N9C_Z={b:.48,c:1.15,f:2.78,e:.14};
// a car's layout and detail set from its own seed (and nothing else: a car is the same whenever it is first walked into)
function n9cCompose(x){const kts=N9C_KITT[x.type]||['box_wood'],K=N9K.kit||{},V=K._variation||{},fr=n9cFreightish(x);
  const R=n9cRng(x.u*7919+13),pick=a=>a[Math.floor(R()*a.length)];const kv=Math.floor(R()*kts.length),kt=kts[kv];
  const plans=n9cPlans(x),ti=Math.floor(R()*plans.length),slots=n9cSlots(plans[ti]);
  const opt=slots.map((s,i)=>i).filter(i=>!slots[i].req),empty=new Set();for(let n=Math.floor(R()*(Math.floor(slots.length/5)+1));n>0&&opt.length;n--)empty.add(opt.splice(Math.floor(R()*opt.length),1)[0]);
  const small=n9cSmall(x).filter(id=>SPR[id]),pieces=[],on=[],hung=[];let filled=0;
  slots.forEach((s,i)=>{const pool=n9cRolePool(s.role,x),id=pool.length?pick(pool):null,bel=R(),bi=R();if(empty.has(i)||!id)return;filled++;const rw=s.row[0];
    if(rw==='w'||rw==='r'){hung.push({id,x:s.x,y:rw==='r'?54:(+s.row.slice(1)||40),role:s.role});return;}
    if(rw==='u'){on.push({id,x:s.x,z:.66,h:0});return;}
    const z=rw==='b'&&N9C_HIDE.has(id)?.32:N9C_Z[rw]||.48;pieces.push({id,cx:s.x,row:rw==='f'?'front':rw==='c'?'mid':rw==='e'?'ext':'back',z,role:s.role});
    if(N9C_HOSTROLE.has(s.role)&&small.length&&bel<.6)on.push({id:small[Math.floor(bi*small.length)],x:+(s.x+(bel-.3)*.6).toFixed(2),z,h:n9cTop(id)});});
  const lay=x.type+'/'+kt+'|plan '+ti+'|'+slots.map((s,i)=>empty.has(i)?'-':((pieces.find(p=>p.cx===s.x&&p.role===s.role)||hung.find(h=>h.x===s.x&&h.role===s.role)||{}).id||'')).join(',');
  const kitIds=(K[kt]&&K[kt].pieces||[]).map(p=>p.id).filter(id=>SPR[id]&&n9cMeta(id).kind==='decal');
  let D;if(fr){const own=kitIds.filter(id=>/^cg_owner_/.test(id)),oth=kitIds.filter(id=>!/^cg_owner_|^cg_numbers/.test(id)),dd=[];
      for(let i=1+Math.floor(R()*5);i>0&&oth.length;i--)dd.push([pick(oth),+(2.2+R()*13.6).toFixed(1),10+Math.floor(R()*44)]);
      D={sv:Math.floor(R()*3),num:x.type==='lair'?'4409':String(1000+(x.u*7331)%8999),owner:own.length?pick(own):null,dec:dd,gaps:/tank|hopper|gondola|flat_timber|tender/.test(x.type)?0:Math.floor(R()*4),full:+(filled/slots.length).toFixed(2)};}
  else{const nW=(V.wear||[]).length,wear=[];for(let i=Math.floor(R()*3);i>0&&nW;i--)wear.push([Math.floor(R()*nW),+(2.2+R()*13.6).toFixed(1),Math.floor(R()*60)]);
      D={v:Math.floor(R()*3),plate:String(x.u),dead:[0,1,2,3,4,5].filter(()=>R()<.2),wear,view:Math.floor(R()*400),bel:on.map(o=>o.id+'@'+o.x)};}
  return {kt,plan:ti,pieces,on,hung,lay,D,det:JSON.stringify(D)};}
// ---------------------------------------------------------------- the rooms, made when you come to them
for(let u=69;u<=89;u++)N9C_U[u].block=1;   /* the Third block (the test ticket is Third; the other blocks' nights come with their tickets) */
const n9cKey=u=>{const x=N9C_U[u];return x.room||'n9n_u'+u;};   // (every car is a night-slice room by its prefix: the day's light, the crew, no way off)
const N9C_UOF={};for(let u=1;u<=N9C_N;u++)N9C_UOF[n9cKey(u)]=u;
function n9cBlock(){const L=[];for(let u=1;u<=N9C_N;u++)if(N9C_U[u].block)L.push(u);return L;}
function n9cSconce(u){const C=N9K.rooms[u];if(!C||!C.D||!C.sc)return;const [tm,xs]=C.sc,k=n9cKey(u);N9N.sconces[k]=xs.map((x,i)=>[x,(C.D.dead||[]).includes(i)?0:1]);
  xs.forEach((x,i)=>{const a=SPR['n9n_a_lamp_'+tm+'_'+i];if(a)SPR['n9n_a_lamp_'+k.slice(4)+'_'+i]=a;});}
function n9cBuild(u){const x=N9C_U[u];if(!x)return null;const k=n9cKey(u);if(N9K.built[u])return k;
  if(x.room&&ROOMS[x.room]){N9K.built[u]=1;N9K.rooms[u]={k,lay:'built:'+k,det:'built:'+k,D:null};return k;}
  if(!N9K.kitReady)return null;
  if(!N9K.base){let mx=0;for(const r of Object.values(ROOMS))mx=Math.max(mx,r.ox||0);N9K.base=mx+200;}
  const C=n9cCompose(x);const sk='room_'+k;
  SPR[sk]={src:'mem:'+sk,fw:600,fh:208,ax:0,ay:0,foot:[0,0,0,0],side:12,top:100,room:{w:18,d:3,door:-6,theme:'coach',windows:[]}};SPR[sk+'_day']=Object.assign({},SPR[sk],{src:'mem:'+sk+'_day'});
  const ox=N9K.base+u*40,oz=-60,R=ROOMS[k]={ox,oz,out:{x:14.7,z:8.4},name:x.name,furn:[],knockT:1e9,w:18,d:3,door:-6};
  const x0=ox,z0=oz,x1=x0+18,z1=z0+3;addRect(x0-3,z0-4,x1+3,z0+.3);addRect(x0-3,z0-4,x0+.12,z1+3);addRect(x1-.12,z0-4,x1+3,z1+3);addRect(x0-3,z1,x1+3,z1+3);
  const sh=N9K.kit&&N9K.kit[C.kt]&&N9K.kit[C.kt].shell;
  if(sh&&!N9C_BUILT[x.type])for(const w of sh.walls||[]){const tx=x0+(w.x-12)/32,ga=(w.gap_y[0]-100)/32,gb=(w.gap_y[1]-100)/32;addRect(tx-.1,z0,tx+.1,z0+ga);addRect(tx-.1,z0+gb,tx+.1,z1);}   /* the suite's and the bath's partitions */
  for(const p of C.pieces){const m=SPR[p.id],M=n9cMeta(p.id);n9cLoad([m.src,SPR[p.id+'_n']&&SPR[p.id+'_n'].src]);const o=obj(p.id,ox+p.cx,oz+p.z,{kind:'furn',room:k,night:SPR[p.id+'_n']?p.id+'_n':null});
    if(M.kind!=='ext'&&p.row!=='ext')addRect(o.x-M.hw,o.z-M.dz,o.x+M.hw,o.z);}
  for(const q of C.on.concat(C.hung)){const m=SPR[q.id];if(m)n9cLoad([m.src,SPR[q.id+'_n']&&SPR[q.id+'_n'].src]);}
  C.sc=N9C_SCON[N9C_BUILT[x.type]||C.kt]||null;N9K.rooms[u]=Object.assign({k},C);N9K.built[u]=1;n9cSconce(u);
  if(x.block)n9cNight(u,k,C);N9K.view=N9K.view||{};N9K.view[k]=C.D.view||0;n9cShellTick(u);
  try{CGRID.dirty=true;}catch(e){}return k;}
// the night's own reset puts the composed cars' lamps back as they are (dead ones stay dead)
{const _nr=n9nReset;n9nReset=function(){const r=_nr.apply(this,arguments);try{for(const u in N9K.rooms)n9cSconce(+u);}catch(e){}return r;};}
// a composed Third coach's berth curtains are the Third coach's (lit by its own lamps)
{const _dc=n9nDrawCurtain;n9nDrawCurtain=function(s,R){const u=N9C_UOF[s.room];if(!u||!/^n9n_u/.test(s.room)||N9C_U[u].type!=='third')return _dc.apply(this,arguments);
  const r0=s.room,sc=N9N.sconces.n9n_third;N9N.sconces.n9n_third=N9N.sconces[r0]||[];s.room='n9n_third';try{return _dc.call(this,s,R);}finally{s.room=r0;N9N.sconces.n9n_third=sc;}};}
// ---------------------------------------------------------------- the night graph of a car in the block (the built Third coach is the template)
function n9cNight(u,k,C){const P='u'+u,R=ROOMS[k],Z=1.95,coach=N9C_U[u].type==='third';
  n9nDoor(P+'.L',k,1.5,'part');n9nDoor(P+'.R',k,R.w-1.5,'part');
  for(const id of [P+'.L',P+'.R']){const D=N9N.doors[id];const xx=R.ox+D.x;addRect(xx-.12,R.oz,xx+.12,R.oz+.5);addRect(xx-.12,R.oz+2.5,xx+.12,R.oz+R.d);D.posts=1;n9nDoorRect(D);}
  const ax=coach?[2.8,6.4,10.2,13.6]:[4.5,9,13.5];n9nNode(P+'.vL',k,.75,Z,'gap');ax.forEach((x,i)=>n9nNode(P+'.a'+i,k,x,Z,'aisle'));n9nNode(P+'.vR',k,R.w-.75,Z,'gap');
  n9nEdge(P+'.vL',P+'.a0',P+'.L');for(let i=1;i<ax.length;i++)n9nEdge(P+'.a'+(i-1),P+'.a'+i);n9nEdge(P+'.a'+(ax.length-1),P+'.vR',P+'.R');
  const near=x=>{let b=0;ax.forEach((a,i)=>{if(Math.abs(a-x)<Math.abs(ax[b]-x))b=i;});return P+'.a'+b;};
  const spot=(id,x,z,kind,label,text)=>{n9nSpot(id,k,x,z,kind,label,text);n9nNode(id,k,x,kind==='berth'?1.3:1.4,'spot',{spot:id});n9nEdge(near(x),id);
    const s=N9N.spots[id];interact.push({x:R.ox+x,z:R.oz+z+.25,r:.9,on:n9pOn(k),label:()=>s.label,ok:()=>true,act(){N9P.hide(s);}});};
  if(coach)for(const [b,x] of [['b4',3.95],['b6',8.95],['b7',12.65]])spot(P+'.'+b,x,1.0,'berth','Hide in a berth','You climb into a stranger’s berth and pull the curtain across.');
  for(const p of C.pieces)if(N9C_HIDE.has(p.id)&&p.row==='back')spot(P+'.h'+String(p.cx).replace('.','_'),p.cx,1.05,'ward','Hide in the '+(p.id==='n9n_press'?'linen press':'locker'),'You fold yourself in and pull the door to.');
  // what lies about in the block by night (your inventory takes it, as anywhere aboard)
  const it={80:['whistle','A brass whistle','The porter’s brass whistle, on its chain, left on a seat. Three good blasts in the pea.'],75:['bandage','A first-aid tin','A first-aid tin under a seat: one bandage.'],83:['oil','A lamp locker','A flask of lamp oil in the coach’s lamp locker.'],71:['bandage','A dropped bag','Somebody’s bag, under the berth: a clean bandage.']}[u];
  if(it){const id=P+'.it';n9nItem(id,k,7.4,1.55,it[0],it[1],it[2]);const I=N9N.items[id];interact.push({x:R.ox+7.4,z:R.oz+1.75,r:.95,on:()=>n9pOn(k)()&&!I.taken,label:()=>I.label,ok:()=>true,act(){N9P.take(I);}});}}
// ---------------------------------------------------------------- the night block: its cars, its gangways and its graph (while a trip is on)
const N9C_GW=[['T.vR','S.vL'],['S.vR','D.vL']];   // the night slice's own gangways (third - sleeper - dining), put back after the trip
const N9C_TOUR='Emmanuel stops at your berth. “Timetable’s on the board at the end of every car. Buffet is Hester’s, back of this coach. The dining car is the next car back: Third sits at half past eight and at six.” He lowers his voice. “Berth four has a false back. If they ever come, that’s the one to take.”';
function n9cApply(){if(N9K.on||!N9K.kitReady)return;const B=n9cBlock();for(const u of B)n9cBuild(u);
  N9K.saved={cars:N9N.cars.slice(),next:{n9n_third:N9N_NEXT.n9n_third,n9n_sleeper:N9N_NEXT.n9n_sleeper,n9n_dining:N9N_NEXT.n9n_dining},adj:{},ynext:Object.assign({},N9Y_NEXT),ycars:N9Y_CARS.slice()};
  for(const id of ['T.vR','S.vL','S.vR','D.vL','D.vR','T.vL'])N9K.saved.adj[id]=N9N.adj[id].slice();
  for(const [a,b] of N9C_GW){N9N.adj[a]=N9N.adj[a].filter(e=>e.to!==b);N9N.adj[b]=N9N.adj[b].filter(e=>e.to!==a);}
  const W=B.slice().sort((a,b)=>b-a);   // west to east (a higher number is further back)
  N9N.cars.length=0;for(const u of W)N9N.cars.push(n9cKey(u));
  const vL=u=>u===86?'T.vL':u===87?'D.vL':'u'+u+'.vL',vR=u=>u===86?'T.vR':u===87?'D.vR':'u'+u+'.vR';
  for(let i=0;i<W.length;i++){const u=W[i],west=W[i-1],east=W[i+1];N9N_NEXT[n9cKey(u)]=[west?n9cKey(west):null,east?n9cKey(east):null];if(east)n9nEdge(vR(u),vL(east),null,1);}
  // by day the consist's own end doors take over from the slice's gangways; the crew walk your coach and the two ahead of it
  for(const k in N9Y_NEXT)delete N9Y_NEXT[k];N9Y_CARS.length=0;N9Y_CARS.push('n9n_third',n9cKey(85),n9cKey(84));
  const tt=N9Y_TT.find(e=>e.id==='tour');if(tt){N9K.saved.tour=tt.fn;tt.fn=function(){toast(N9C_TOUR,8);};}
  N9K.on=true;
  // a night already under way when the block is wired (a checkpoint reloaded before the kit was read): the ghoul, still at the slice's
  // own start, goes to the block's
  try{const nt=N9J.night,g=N9G.g,raw=nt&&nt.row&&nt.row.start;if(N9N.on&&g&&raw&&g.node===raw){const st=n9cStart(raw),nd=N9N.nodes[st];if(st!==raw&&nd){const w=n9nW(nd.room,nd.x,nd.z);Object.assign(g,{room:nd.room,x:w.x,z:w.z,node:st,path:[],job:null});}}}catch(e){}}
function n9cUnapply(){if(!N9K.on||!N9K.saved)return;const s=N9K.saved;N9N.cars.length=0;for(const c of s.cars)N9N.cars.push(c);
  for(const k in N9N_NEXT)if(/^n9n_u/.test(k))delete N9N_NEXT[k];Object.assign(N9N_NEXT,s.next);for(const id in s.adj)N9N.adj[id]=s.adj[id];
  Object.assign(N9Y_NEXT,s.ynext);N9Y_CARS.length=0;for(const c of s.ycars)N9Y_CARS.push(c);const tt=N9Y_TT.find(e=>e.id==='tour');if(tt&&s.tour)tt.fn=s.tour;
  N9K.on=false;N9K.saved=null;}
// a trip night's start, in the block (n9trip.js asks): behind Third is the block's rear end; the dining car's far end; the middle
function n9cStart(id){if(!N9K.on)return id;if(id==='T.vL')return 'u89.vL';if(id==='S.vL')return 'u78.vL';if(id==='D.vR')return 'D.vL';return id;}
// ---------------------------------------------------------------- by day: through the cars, the class doors, the curfew chain
const n9cKeys=()=>inv('n9_keys')>0||inv('n9_firstkey')>0;
function n9cMayEnter(u,from){const t=n9jTrip();if(!t)return [false,''];const x=N9C_U[u];if(!x)return [false,'The end of the train.'];const h=S.hour,mine=N9C_RANK[t.cls||'third'];
  if(x.cls==='freight'&&(h>=21||h<6.5)&&N9C_U[from].cls!=='freight')return [false,'The door into the freight is chained for the night. A tag on the chain: CREW ONLY AFTER THE BELL.'];
  const dd=n9jDayDef(t.d);if(u===87&&from===86&&dd&&dd.diningShutTo&&h<dd.diningShutTo)return [false,'The dining car door is shut. Through the glass Winifred the maid is on her knees with a bucket at the kitchen end. “Not till eight, love. Cleaning.”'];
  if(n9cOpenType(x.type)&&x.cls===(t.cls||'third'))return [true];
  if(N9K.allClass)return [true];   // the test pass: every class open
  const r=N9C_RANK[x.cls];if(r>mine&&!n9cKeys())return [false,x.cls==='crew'?'STAFF ONLY. The door is locked from the other side.':`${x.cls==='suite'?'SUITE':x.cls==='first'?'FIRST CLASS':'SECOND CLASS'} PASSENGERS ONLY, on a brass plate. Locked.`];
  return [true];}
function n9cGo(u,side){const k=n9cBuild(u);if(!k)return false;const R=ROOMS[k];const t=n9jTrip();let first=false;if(t){if(!Array.isArray(t.visited))t.visited=[];if(!t.visited.includes(u)){t.visited.push(u);first=true;}}
  n9nGo(k,side==='E'?R.w-.7:.7,N9C_U[u].type==='suite'?1.5:1.9,side==='E'?'W':'E',()=>{if(first)toast(N9C_U[u].name+'.',1.8);});return true;}
N9K.endT=0;
{const _u=update;update=function(dt){const r=_u.apply(this,arguments);try{const t=n9jTrip();if(!t){if(N9K.on)n9cUnapply();return r;}if(!N9K.kitReady){n9cKitFetch();return r;}if(!N9K.on)n9cApply();
  {const cu=N9C_UOF[S.room];if(cu)n9cShellTick(cu);}
  N9K.endT=Math.max(0,N9K.endT-dt);if(!N9J.day||S.mode!=='play')return r;const u=N9C_UOF[S.room];if(!u)return r;const R=ROOMS[S.room];const lx=P.x-R.ox,lz=P.z-R.oz;
  if(t.visited&&!t.visited.includes(u))t.visited.push(u);else if(!t.visited)t.visited=[u];
  if(lz>.5&&lz<2.6&&(lx<.5||lx>R.w-.5)){const west=lx<.5,to=west?u+1:u-1;
    if(to<1||to>N9C_N){if(!N9K.endT){N9K.endT=4;toast(west?'The guard’s van’s rear door. Beyond it the line runs away behind you, very fast.':'The front of the engine. Nothing but the line ahead.',3);}P.x=R.ox+(west?.6:R.w-.6);return r;}
    const [ok,why]=n9cMayEnter(to,u);if(!ok){N9K.why=why;if(!N9K.endT){N9K.endT=4;toast(why,3.6);try{SFX.deny&&SFX.deny();}catch(e){}}P.x=R.ox+(west?.6:R.w-.6);return r;}
    if(!n9cGo(to,west?'E':'W'))P.x=R.ox+(west?.6:R.w-.6);}
  // the lair car by day: something breathing behind the seal
  if(u===115){N9K.breathT-=dt;if(N9K.breathT<=0&&Math.abs(lx-R.w/2)<3.2){N9K.breathT=3.2;try{SFX.breath&&SFX.breath(0);}catch(e){}}}}catch(e){console.warn('n9c',e);}return r;};}
// ---------------------------------------------------------------- by day: walk to a car you have been in (any end door)
function n9cTravel(u){const t=n9jTrip();if(!t||!N9J.day||N9N.on)return false;const from=N9C_UOF[S.room];if(!from||u===from)return false;const lo=Math.min(u,from),hi=Math.max(u,from);
  for(let v=lo;v<=hi;v++){if(v===from)continue;const [ok,why]=n9cMayEnter(v,v<from?v+1:v-1);if(!ok){N9K.why=why;toast(why,3.4);return false;}}
  S.mode='trans';fade(1);const steps=Math.abs(u-from);setTimeout(()=>{S.hour=Math.min(21.9,S.hour+steps/4/60);S.mode='play';n9cGo(u,'W');},900);return true;}
function n9cTravelMenu(){const t=n9jTrip();if(!t)return;const here=N9C_UOF[S.room];const L=(t.visited||[]).filter(u=>u!==here).sort((a,b)=>a-b);
  openNote(`<p class="date">Walk to a car you have been in</p>${L.length?L.map(u=>`<button class="chip" data-n9c="${u}" style="margin:3px">${u}: ${N9C_U[u].name}</button>`).join(''):'<p>Nowhere yet: walk the train first.</p>'}<p class="sub">By day only. The clock moves with you: about a minute for every four cars.</p>`,'Stay here');
  for(const b of document.querySelectorAll('#noteText [data-n9c]'))b.addEventListener('click',()=>{$('noteClose').click();setTimeout(()=>n9cTravel(+b.dataset.n9c),150);});}
try{N9K.travelIt={x:0,z:0,r:1.0,dyn:true,on:()=>{const t=n9jTrip();if(!t||!N9J.day||S.mode!=='play')return false;const u=N9C_UOF[S.room];if(!u)return false;const R=ROOMS[S.room];const lx=P.x-R.ox;
    const near=lx<1.8||lx>R.w-1.8;if(near){N9K.travelIt.x=R.ox+(lx<R.w/2?1.0:R.w-1.0);N9K.travelIt.z=R.oz+1.9;}return near;},label:()=>'Walk to a car',ok:()=>true,act(){n9cTravelMenu();}};interact.push(N9K.travelIt);}catch(e){}
// the lair's seal, and the freight's finds (once a trip each)
try{interact.push({x:0,z:0,r:1.1,dyn:true,on:()=>{const t=n9jTrip();if(!t||!N9J.day||S.room!==n9cKey(115))return false;const R=ROOMS[S.room];N9K._lx=R.ox+R.w/2;return Math.abs(P.x-(R.ox+R.w/2))<1.6;},
    get x(){return N9K._lx||0;},get z(){const R=ROOMS[n9cKey(115)];return R?R.oz+.9:0;},label:()=>'Sealed door',ok:()=>true,act(){toast('A lead Company seal on the inner door, and fresh scratches round it. Behind it, something breathes, slow, like a sleeper. You leave it.',4.4,true);}});
  interact.push({x:0,z:0,r:1.2,dyn:true,on:()=>{const t=n9jTrip();if(!t||!N9J.day)return false;const u=N9C_UOF[S.room];if(!u||N9C_U[u].cls!=='freight'||u===115||(u*37)%5!==1)return false;if((t.found||[]).includes(u))return false;
    const R=ROOMS[S.room];N9K._fx=R.ox+R.w/2;N9K._fz=R.oz+1.6;return Math.abs(P.x-N9K._fx)<2.2;},get x(){return N9K._fx||0;},get z(){return N9K._fz||0;},label:()=>'Search the load',ok:()=>true,act(){
    const t=n9jTrip(),u=N9C_UOF[S.room];if(!t)return;if(!Array.isArray(t.found))t.found=[];t.found.push(u);const k=u%4;
    if(k===0){S.flasks=(S.flasks||0)+1;toast('Wedged between the crates: a flask of lamp oil.',2.8);}else if(k===1){addInv('n9_bandage',1);toast('A crew first-aid roll, forgotten in a corner: a bandage.',2.8);}
    else if(k===2){const c=2+u%5;S.coins+=c;toast(`${c} coins in the straw.`,2.4);}else{addInv('n9y_biscuits',1);toast('A twist of biscuits in a crew coat’s pocket.',2.6);}try{SFX.coin();syncSlots();renderHotbar();}catch(e){}}});}catch(e){}
// ---------------------------------------------------------------- the detail set, drawn: the plate, wear, dead lamps and what hangs on the wall; freight's owner
// stencil and number (the digit strip), damage, rust, chalk and the day's light through the gaps; small things set on the furniture
const n9cDark=()=>N9N.on||!N9J.day||S.hour>=18.5||S.hour<6;
function n9cImg(id,night){const m=SPR[id];if(!m)return null;const n=night&&SPR[id+'_n'];return (n&&IMG[n.src])||IMG[m.src]||null;}
function n9cDigits(g,str,X,Y,night){const im=n9cImg('cg_numbers',night);if(!im)return 0;for(let i=0;i<str.length;i++)g.drawImage(im,(+str[i])*6,0,6,9,X+i*7,Y,6,9);return str.length*7;}
function n9cPlate(g,str,X,Y){const V=N9K.kit&&N9K.kit._variation&&N9K.kit._variation.plates;if(!V)return;const b=IMG[N9C_DIR+(str.length>3?V.blank4:V.blank3)],dg=IMG[N9C_DIR+V.digits];if(!b||!dg)return;
  g.drawImage(b,X,Y);for(let i=0;i<str.length;i++)g.drawImage(dg,(+str[i])*V.pitch,0,V.digit_w,V.digit_h,X+V.first_at[0]+i*V.pitch,Y+V.first_at[1],V.digit_w,V.digit_h);}
{const _ld=lifeDrawables;lifeDrawables=function(D,t){_ld.apply(this,arguments);try{const u=N9C_UOF[S.room];if(!u||!n9jTrip())return;const C=N9K.rooms[u];if(!C||!C.D)return;
  const R=ROOMS[S.room],Dt=C.D,g=ctx2,nt=n9cDark(),X=x=>Math.round(sx(R.ox+x)),Y0=Math.round(sz(R.oz)),V=(N9K.kit&&N9K.kit._variation)||{};
  D.push({z:R.oz+.006,mind:1,draw(){
    if(Dt.num){let x=X(2.2);if(Dt.owner){const im=n9cImg(Dt.owner,nt);if(im){g.drawImage(im,x,Y0-78);x+=im.width+8;}}n9cDigits(g,Dt.num,x,Y0-76,nt);
      for(const [id,dx,dy] of Dt.dec){const im=n9cImg(id,nt);if(im)g.drawImage(im,X(dx)-(im.width>>1),Y0-dy-im.height);}
      if(N9J.day&&S.hour>7&&S.hour<18.5&&Dt.gaps){g.save();g.globalCompositeOperation='lighter';for(let i=0;i<Dt.gaps;i++){const gx=X(2.4+((u*41+i*83)%130)/10);
        g.fillStyle='rgba(255,236,190,.10)';g.fillRect(gx,Y0-84,2,84);g.fillStyle='rgba(255,236,190,.06)';g.fillRect(gx-3,Y0+6,9,70);}g.restore();}}
    else{if(Dt.plate)n9cPlate(g,Dt.plate,X(1.9)-7,Y0-60);
      for(const [i,dx,dy] of Dt.wear||[]){const w=(V.wear||[])[i],im=w&&IMG[N9C_DIR+w.img];if(!im)continue;
        if(w.on==='floor')g.drawImage(im,X(dx)-(im.width>>1),Y0+8+dy);
        else if(/glass/.test(w.on)){const M=typeof n9yMask==='function'&&n9yMask(R.shell);const p=M&&M.panes&&M.panes.length&&M.panes[Math.floor(dx*7)%M.panes.length];
          if(p){g.save();g.beginPath();g.rect(X(0)-12+p.x0,Y0-100+p.y0,p.x1-p.x0+1,p.y1-p.y0+1);g.clip();g.drawImage(im,X(0)-12+p.x0+2,Y0-100+p.y0+1);g.restore();}}
        else g.drawImage(im,X(dx)-(im.width>>1),Y0-26);}
      if(C.sc&&V.lamp_dead&&V.lamp_dead.length)(Dt.dead||[]).forEach(i=>{const x=C.sc[1][i];if(x==null)return;const d=V.lamp_dead[i%V.lamp_dead.length],im=IMG[N9C_DIR+d.img];if(im)g.drawImage(im,X(x)+d.at_sconce[0],Y0-46+d.at_sconce[1]);});
      if(N9C_U[u].type==='sleeper')for(const cx of [3.54,6.54,11.94,14.94])n9nBlit('cabdoor_f',X(cx)-12,Y0-52);}
    for(const q of C.hung){const im=n9cImg(q.id,nt);if(im)g.drawImage(im,X(q.x)-(im.width>>1),Y0-q.y-im.height);}}});
  for(const q of C.on){const m=SPR[q.id];D.push({z:R.oz+q.z+.02,mind:1,draw(){const im=n9cImg(q.id,nt);if(im&&m)g.drawImage(im,X(q.x)-m.ax,Math.round(sz(R.oz+q.z))-q.h-m.ay);}});}}catch(e){}};}
// the observation car's big windows and the lounge's (owner): their glass is painted with the country, so n9day.js does not find it by its
// colour and they stood still. Their panes are given here (from the shells' day and night pictures), and the day's view goes by in them as
// in every other car's (the same scenery, the same speed)
const N9C_PANES={room_n9n_obs:[[12,59,40,69],[73,154,47,70],[73,154,72,87],[173,254,47,70],[173,254,72,87],[273,354,47,87],[373,448,47,70],[373,448,72,87]],
  room_n9n_lounge:[[153,173,55,60],[153,173,63,74],[176,194,55,60],[176,194,67,74],[265,285,67,74],[288,306,67,74],[353,370,55,60],[353,370,67,74],[373,388,55,60],[373,388,67,74]]};
{const _mk=n9yMask;n9yMask=function(key){const L=N9C_PANES[key];if(!L)return _mk.apply(this,arguments);if(N9Y.masks[key])return N9Y.masks[key];const m=SPR[key];if(!m)return null;
  const W=m.fw,H=Math.min(m.top||100,m.fh),mk=document.createElement('canvas');mk.width=W;mk.height=H;const g=mk.getContext('2d');g.fillStyle='#fff';const cols=new Set();
  const panes=L.map(([x0,x1,y0,y1],i)=>{g.fillRect(x0,y0,x1-x0+1,y1-y0+1);for(let x=x0;x<=x1;x++)cols.add(x);return {n:i+1,x0,x1,y0,y1};});
  const hz=Math.round(L.reduce((t,p)=>t+(p[2]+p[3])/2,0)/L.length)+3;return N9Y.masks[key]={mask:mk,W,H,hz,cols:[...cols].sort((a,b)=>a-b),panes};};}
// the window view's offset per car (the coaches' country going by)
{const _sc=n9yScenery;n9yScenery=function(M,h,d,t){const o=N9K.view&&N9K.view[S.room]||0;return _sc.call(this,M,h,d,t+o);};}
// a trip ends: the block's wiring goes back to the night slice's own
{const _sd=n9jStepDown;n9jStepDown=function(){const r=_sd.apply(this,arguments);try{n9cUnapply();}catch(e){}return r;};}
window.__n9c={U:N9C_U,N:N9C_N,N9K,key:n9cKey,build:n9cBuild,ready:()=>n9cKitFetch(),buildAll:()=>{for(let u=1;u<=N9C_N;u++)n9cBuild(u);return Object.keys(N9K.built).length;},may:(u,f)=>n9cMayEnter(u,f),
  travel:u=>n9cTravel(u),travelMenu:()=>n9cTravelMenu(),block:()=>n9cBlock(),apply:()=>n9cApply(),start:id=>n9cStart(id),uof:k=>N9C_UOF[k],go:(u,s)=>n9cGo(u,s||'W'),compose:u=>n9cCompose(N9C_U[u])};
