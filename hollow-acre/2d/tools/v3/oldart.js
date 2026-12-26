/* The register of old art still in the rebuild (the owner's decision 102): plays through the new game with the mark's own trace (src/mark3.js:
   a picture is followed from its file) and writes docs/OLD_LEFT.md. Nobody edits that file by hand.
     node tools/v3/oldart.js <url of the build, no query> <part> <out dir>      one part, each its own run, so several can go at once
     node tools/v3/oldart.js parts                                              the parts' names
     node tools/v3/oldart.js write <out dir> <built page .html> [file.md]       every part's findings, put together
   What an artist says about a picture (who redraws it, how far it is) stands in tools/v3/oldart_who.json and is printed beside it.
   What has passed, and on whose word, stands in tools/v3/passed.json.
   Parts: placed (every thing standing in the valley and the rooms, counted without walking there; every item's icon), valley1-4 (each place, by day
   and by night), rooms1-3, scenes1-4, her (each of the player's moves, four ways), talk (every portrait), menus, shops, maker. */
const fs=require('fs'),path=require('path'),[,,A,PART,OUT,OPT]=process.argv,sleep=ms=>new Promise(r=>setTimeout(r,ms));
const NAMES=['placed','valley1','valley2','valley3','valley4','rooms1','rooms2','rooms3','scenes1','scenes2','scenes3','scenes4','her','talk','menus','shops','maker'];
if(A==='parts'){console.log(NAMES.join(' '));process.exit(0);}
// ---------------------------------------------------------------- who redraws it (decision 108), by what the picture is
const GROUP=[
  ['player','the player’s artists (her sheet by rows below; him: the men’s artist)',/^lpc\/(pl\/pl_(base|tool)|farmer|fist|hand)|^lpc\/pl2/],
  ['clothes and hair','the clothes and hair artists',/^lpc\/(pl\/|hat|hair|cloth)/],
  ['portraits','the portrait artist',/^portraits|port_|\/portraits?\//],
  ['icons','unassigned: item icons and menus',/icon|^lpc\/(ui|hud)/],
  ['people','the people’s artist',/^lpc\/(npc|folk|people)|npc_|_npc|^n9.*_p_/],
  ['animals','the creatures’ artist',/scarecrow|crow|hen|chicken|cow|sheep|goat|dog|cat\b|cat_|deer|fox|owl|bat|rabbit|fish|bird|horse|pig|duck|butterfl|creature|hollow|ghoul/],
  ['rooms','the rooms’ artist',/\/(in_|room_|f2_|furn|bed|desk|stove|chair|table_|shelf|counter|rug)|_room/],
  ['trees and plants','the trees’, crops’ and rocks’ artist',/tree|oak|maple|pine|birch|willow|bush|flower|tgrass|tgold|reeds|stump|log\b|fern|ivy|corn|leaf|grass|hay|weed|mushroom|orchard|apple/],
  ['crops','the trees’, crops’ and rocks’ artist',/crop|turnip|pumpkin|jack|wheat|squash|seed|sprout|beet|carrot|potato|berry/],
  ['ground and rocks','the trees’, crops’ and rocks’ artist; the ground: the valley’s builder',/tiles?\b|ground|grit|cliff|rock|stone\b|boulder|ore|vein|water|shore|decor$|path|dirt|sand|terrain/],
  ['houses','the buildings’ and props’ artist',/shop_|house|barn|coop|shed|mill|church|inn\b|tavern|garage|school|station|cabin|roof|chapel|hall|silo|greenhouse|tower|b_[a-z]/],
  ['close-ups','the scenes’ builder',/closeup|cu_|note|letter|photo/]];
const WHO=(()=>{try{return Object.entries(JSON.parse(fs.readFileSync(path.join(__dirname,'oldart_who.json'),'utf8'))).filter(q=>q[0]!=='_').map(([k,v])=>[new RegExp('^'+k.split('*').map(x=>x.replace(/[.+?^${}()|[\]\\]/g,'\\$&')).join('.*')+'$'),v]);}catch(e){return [];}})(),whoOf=id=>{const w=WHO.find(q=>q[0].test(id));return w?w[1]:'';};
const groupOf=id=>{for(const [g,o,re] of GROUP)if(re.test(id))return [g,o];return /^code:/.test(id)?['drawn by old code','whoever rebuilds that file’s part']:['props','the buildings’ and props’ artist'];};
if(A==='write'){write(PART,OUT,OPT);process.exit(0);}
// ---------------------------------------------------------------- one part, in the running game
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch(),c=await b.newContext({viewport:{width:1280,height:720}});await c.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const p=await c.newPage(),E=[];p.on('pageerror',e=>E.push(String(e.stack||e).slice(0,200)));const ev=s=>p.evaluate(s=>__game.ev(s),s),T0=Date.now(),LIM=+process.env.LIMIT||150000,late=()=>Date.now()-T0>LIM;
  await p.goto(A+'?v3=1&sh=1',{timeout:90000,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:90000});
  await p.waitForFunction(()=>__game.ev('!!MK3.stand'),null,{timeout:20000});const left=[],done=[];
  // look until the game has drawn enough frames for the register to have read some
  const look=async(tag,n)=>{await ev(`(MK3.tag=${JSON.stringify(tag)},MK3.f0=FRAME_NO,1)`);for(let i=0;i<40;i++){await sleep(60);if(await ev(`FRAME_NO-MK3.f0>=${n||14}`))break;}done.push(tag);};
  // what old code paints straight on the picture, sampled: which line asks for it
  await ev(`(()=>{MK3.log=new Map();MK3.prim=new Map();let n=0;for(const k of ['fill','stroke','fillRect']){const own=Object.prototype.hasOwnProperty.call(ctx2,k),f=ctx2[k];ctx2[k]=function(){const r=f.apply(this,arguments);if(++n%41===0){const [a,z]=MK3.lines;for(const s of new Error().stack.split('\\n').slice(2)){const m=/:(\\d+):\\d+\\)?\\s*$/.exec(s);if(!m)continue;const L=+m[1];if(L>=a&&L<=z)continue;if(L>1&&L<a){const e=MK3.prim.get(L)||{n:0,at:{}};e.n++;e.at[MK3.tag]=1;MK3.prim.set(L,e);}break;}}return r;};}return 1;})()`);
  const start=async()=>{await p.click('#begin');await sleep(600);await p.click('#cGo');await sleep(800);for(let k=0;k<20;k++){if(await ev("S.mode==='play'&&!STG&&!(typeof CUT3!=='undefined'&&CUT3.cur)"))break;await ev('STG&&stgEnd()');await p.evaluate(()=>{try{__game.skip();}catch(e){}});await sleep(350);}await clear();await clear();};
  const clear=()=>ev(`(()=>{try{typeof st3Go==='function'&&st3Has()&&!st3Is('ch2')&&st3Go('promises');}catch(e){}for(const e of document.querySelectorAll('.sheet:not([hidden])'))e.hidden=true;S.paused=false;P.hp=100;S.energy=100;if(!STG&&!(typeof CUT3!=='undefined'&&CUT3.cur))cine=null;if(S.mode!=='play'&&S.mode!=='cine')S.mode='play';return 1;})()`);
  const to=(x,z,h)=>ev(`(S.room=null,P.x=${x},P.z=${z},camT.x=${x},camT.z=${z},S.hour=${h},1)`),share=(L,i,n)=>L.filter((_,k)=>k%n===i-1);
  const RUN={
    // every thing that stands somewhere, by its picture; the icons the same way
    placed:async()=>{await start();await ev(`(()=>{const near=o=>{if(o.room)return 'room '+o.room;let b='',d=1e9;for(const k in PLACES){const q=Math.hypot(PLACES[k][0]-o.x,PLACES[k][1]-o.z);if(q<d){d=q;b=k;}}return d<60?b:'out past '+b;};
      const put=(im,where,kind)=>{const L=im&&MK3.of(im);if(!L||!L.length)return;const q=L[0];let e=MK3.log.get(q.id);if(!e)MK3.log.set(q.id,e={k:q.k,n:0,at:{},w:q.w,h:q.h,dom:0,placed:0});e.placed=(e.placed||0)+1;e.at[where]=(e.at[where]||0)+1;};
      for(const o of OBJ)if(!o.hide&&o.spr&&SPR[o.spr])put(IMG[SPR[o.spr].src],near(o));for(const k in ITEMS){const i=ITEMS[k].icon||k,m=SPR['icon32_'+i]||SPR['icon_'+i];if(m)put(IMG[m.src],'the bag and the shops');}return 1;})()`);done.push('placed');},
    valley:async i=>{await start();const L=share(JSON.parse(await ev(`JSON.stringify(Object.keys(PLACES).map(k=>[k,PLACES[k][0],PLACES[k][1]]))`)),i,4);for(const h of [12,21.5])for(const [k,x,z] of L){const t=k+(h>20?' by night':'');if(late()){left.push(t);continue;}await clear();await to(x,z+2,h);await look(t);}},
    // the rooms with a door you can stand at
    rooms:async i=>{await start();const L=share(JSON.parse(await ev(`JSON.stringify(Object.keys(ROOMS).filter(k=>{const o=ROOMS[k].out;return k==='cabin'||o&&interact.some(q=>!q.room&&Math.hypot(q.x-o.x,q.z-o.z)<2.6&&(!q.on||(()=>{try{return q.on();}catch(e){return true;}})())&&/enter|knock|go in/i.test((()=>{try{return q.label();}catch(e){return '';}})()));}))`)),i,3);for(const k of L){if(late()){left.push('room '+k);continue;}await clear();await ev(`(S.hour=12,enterRoom('${k}'),1)`);await sleep(650);await look('room '+k,16);}},
    scenes:async i=>{await start();const L=share(JSON.parse(await ev('JSON.stringify(Object.keys(CUT3.scenes))')),i,4);for(const k of L){if(late()){left.push('scene '+k);continue;}await clear();await ev(`(MK3.tag='scene ${k}',CUT3.speed=5,CUT3.auto=1,window.__cd=0,cut3Play('${k}',()=>{window.__cd=1;}))`);
      for(let q=0;q<60&&!late();q++){if(await ev('window.__cd||!CUT3.cur'))break;await p.keyboard.press(await ev('!!CUT3.pick')?'Digit1':'Space');await sleep(130);}await ev('CUT3.cur&&cut3Skip()');await sleep(260);done.push('scene '+k);}},
    her:async()=>{await start();await to(2,-3,12);const K=JSON.parse(await ev("JSON.stringify(Object.keys(SPR.farmer.clips))"));for(const k of K)for(const d of ['N','W','S','E']){if(late()){left.push('her '+k+' '+d);continue;}await clear();await ev(`(()=>{MK3.tag='her ${k} ${d}';const _r=MK3.her||(MK3.her=drawSpr);drawSpr=function(n,x,y,c,q,f,o){if(/^farmer/.test(n))return _r.call(this,n,x,y,'${k}','${d}',FRAME_NO>>2,o);return _r.apply(this,arguments);};return 1;})()`);await look('her '+k+' '+d,13);}},
    talk:async()=>{await start();const L=JSON.parse(await ev("JSON.stringify([...new Set([...Object.keys(typeof PEOPLE3!=='undefined'?PEOPLE3:{}),...PORTRAITS_HD.ids])])"));for(const k of L){if(late()){left.push('face '+k);continue;}await clear();await ev(`(MK3.tag='talking to ${k}',tk3Say([{w:'${k}',t:'“Hello.”'}],()=>{}),1)`);await sleep(620);await ev('tk3End(false)');done.push('talking to '+k);}},
    menus:async()=>{await start();await ev("(['wood','stone','plank','turnip','coal'].forEach(k=>{try{addInv(k,3);}catch(e){}}),syncSlots(),renderHotbar(),1)");await look('the toolbar');await p.click('#btnBag');const n=await p.locator('#bag .tabs button').count();for(let i=0;i<n;i++){const t=p.locator('#bag .tabs button').nth(i),s=(await t.innerText()).split('\n')[0];await t.click().catch(()=>0);await ev(`(MK3.tag=${JSON.stringify('menu: '+s)},1)`);await sleep(900);done.push('menu: '+s);}
      await clear();await ev("(MK3.tag='the order book',openJournal&&openJournal(),1)").catch(()=>0);await sleep(700);done.push('the order book');},
    shops:async()=>{await start();const L=JSON.parse(await ev("JSON.stringify(Object.keys(vendors))"));for(const k of L){if(late()){left.push('shop '+k);continue;}await clear();await ev(`(MK3.tag='shop screen ${k}',(typeof BN3_B!=='undefined'&&BN3_B['${k}']&&typeof bn3Open==='function')?bn3Open('${k}'):openShop('${k}'),1)`).catch(()=>0);await sleep(520);done.push('shop screen '+k);await p.keyboard.press('Escape');}},
    maker:async()=>{await p.click('#begin');await sleep(900);const T=p.locator('#creator button');const S=['Hair','Face','Makeup','Tops','Bottoms','Outerwear','Shoes','Headwear','Eyewear','Jewellery','Accessories','Colours'];for(const s of S){const t=T.filter({hasText:new RegExp('^'+s+'$')}).first();if(!await t.count()){left.push('maker: '+s);continue;}await t.click({timeout:3000}).catch(()=>0);await ev(`(MK3.tag='maker: ${s}',1)`);await sleep(900);done.push('maker: '+s);}}};
  const m=/^([a-z]+?)(\d*)$/.exec(PART),f=m&&RUN[m[1]];if(!f){console.log('no part '+PART);process.exit(2);}
  try{await f(+m[2]||1);}catch(e){E.push('stopped: '+String(e.stack||e).slice(0,300));}
  const got=JSON.parse(await ev("JSON.stringify({log:[...MK3.log],prim:[...MK3.prim],lines:MK3.lines,err:MK3.err})"));fs.mkdirSync(OUT,{recursive:true});
  fs.writeFileSync(path.join(OUT,PART+'.json'),JSON.stringify(Object.assign(got,{part:PART,done,left,errs:E})));console.log(`${PART}: ${got.log.length} old pictures in ${done.length} views, ${left.length} views left out, ${E.length} errors, ${Math.round((Date.now()-T0)/1000)} s`);for(const e of E)console.log('  '+e.slice(0,200));if(left.length)console.log('  left out: '+left.join(', ').slice(0,400));await b.close();process.exit(0);
})().catch(e=>{console.log(PART+' stopped: '+String(e).slice(0,300));process.exit(1);});
// ---------------------------------------------------------------- the page itself
function write(dir,html,out){const R=fs.readdirSync(dir).filter(f=>/\.json$/.test(f)).map(f=>JSON.parse(fs.readFileSync(path.join(dir,f)))),root=path.join(__dirname,'..','..'),page=html&&fs.existsSync(html)?fs.readFileSync(html,'utf8'):'';
  // which file a line of the page came from
  const src=[];if(page)for(const f of fs.readdirSync(path.join(root,'src')).filter(f=>/\.js$/.test(f))){const t=fs.readFileSync(path.join(root,'src',f),'utf8'),i=page.indexOf(t.slice(0,600));if(i<0)continue;const a=page.slice(0,i).split('\n').length;src.push([a,a+t.split('\n').length,f]);}
  const file=n=>{const s=src.find(q=>n>=q[0]&&n<q[1]);return s?s[2]:'';};
  const all=new Map();for(const r of R)for(const [id0,e] of r.log){let id=id0;const c=/^code:(\d+)(?:\|(.*))?$/.exec(id0);if(c)id='code: '+(file(+c[1])||'made while the game loads')+(c[2]?' ('+c[2].replace(/^mem:/,'')+')':'');
    const q=all.get(id)||{k:e.k,placed:0,views:new Set(),at:new Map(),rows:new Set()};all.set(id,q);q.placed+=e.placed||0;for(const w in e.at){if(r.part!=='placed')q.views.add(w);q.at.set(w,(q.at.get(w)||0)+e.at[w]);const h=/^her (\S+) ([NWSE])$/.exec(w);if(h)q.rows.add(h[1]+' '+h[2]);}}
  const views=new Set();for(const r of R)for(const d of r.done)if(r.part!=='placed')views.add(d);const left=R.flatMap(r=>r.left),miss=NAMES.filter(n=>!R.some(r=>r.part===n)),G=new Map();
  for(const [id,q] of all){const [g,o]=/^code: /.test(id)?groupOf('code:'):groupOf(id),key=(q.k==='s'?'s|':'o|')+g;if(!G.has(key))G.set(key,{g,o,k:q.k,L:[]});G.get(key).L.push([id,q]);}
  const ord=[...G.values()].sort((a,b)=>(a.k===b.k?0:a.k==='o'?-1:1)||b.L.length-a.L.length),n=k=>[...all.values()].filter(q=>q.k===k).length,seen=k=>{const s=new Set();for(const q of all.values())if(q.k===k)for(const v of q.views)s.add(v);return s.size;};
  let t=`# Old art left in the rebuild\n\nWritten by \`tools/v3/oldart.js\` from the running game (\`?v3=1&sh=1\`). Nobody edits this file by hand: replace the picture, run the tool again.\n\n`;
  t+=`- **${n('o')} old pictures** are still drawn. They show in ${seen('o')} of the ${views.size} views looked at.\n- **${n('s')} stand-ins** (new, not passed: \`spr/v3/standin.json\`) show in ${seen('s')}.\n- "Placed" is how many stand in the valley and its rooms. "Views" is in how many of the places, rooms, scenes, menus and moves it was seen.\n`;
  if(miss.length)t+=`- **Not looked at this time:** ${miss.join(', ')}.\n`;if(left.length)t+=`- **Views left out for time:** ${left.length} (${left.slice(0,12).join(', ')}${left.length>12?', …':''}).\n`;
  t+=`\n| Kind | Old | Stand-ins | Who redraws it |\n|---|---|---|---|\n`;const K=new Map();for(const q of ord){const e=K.get(q.g)||{o:0,s:0,w:q.o};e[q.k]+=q.L.length;K.set(q.g,e);}for(const [g,e] of [...K].sort((a,b)=>b[1].o-a[1].o))t+=`| ${g} | ${e.o} | ${e.s} | ${e.w} |\n`;
  for(const q of ord){t+=`\n## ${q.k==='s'?'Stand-ins: ':''}${q.g} (${q.L.length})\n\nWho: ${q.o}.\n\n| Picture | Placed | Views | Where | Who, and how far |\n|---|---|---|---|---|\n`;for(const [id,e] of q.L.sort((a,b)=>(b[1].views.size*3+b[1].placed)-(a[1].views.size*3+a[1].placed))){const rows=e.rows.size?'her moves: '+[...e.rows].sort().slice(0,14).join(', ')+(e.rows.size>14?', …':'')+'; ':'',w=[...e.at].filter(x=>!/^her /.test(x[0])).sort((a,b)=>b[1]-a[1]).map(x=>x[0]);t+=`| \`${id}\` | ${e.placed||''} | ${e.views.size||''} | ${rows}${w.slice(0,5).join(', ')}${w.length>5?` and ${w.length-5} more`:''} | ${whoOf(id)} |\n`;}}
  const P=new Map();for(const r of R)for(const [l,e] of r.prim||[]){const f=file(l)||'?';const q=P.get(f)||{n:0,at:new Set()};q.n+=e.n;for(const w in e.at)q.at.add(w);P.set(f,q);}
  {const J=f=>JSON.parse(fs.readFileSync(f,'utf8')),V=J(path.join(__dirname,'passed.json')).passed,st=Object.entries(J(path.join(root,'spr','v3','standin.json'))),hit=(k,f)=>new RegExp('^'+k.split('*').map(x=>x.replace(/[.+?^${}()|[\]\\]/g,'\\$&')).join('.*')+'$').test(f);
    t+=`\n## Passed\n\nWhat no longer wears a mark, and on whose word.\n\n| What | How much of it | Passed by |\n|---|---|---|\n`+V.map(v=>`| ${v[1]}${v[0]?` (\`${v[0]}\`)`:''} | ${v[2]} | ${v[3]} |\n`).join('');
    for(const v of V)if(v[2]==='all of it')for(const [k,s] of st)if(v[0]===k)console.log(`passed whole, but still in standin.json: ${k}`);
    const no=fs.readdirSync(path.join(root,'spr','v3','people')).filter(f=>/^[a-z]+\.png$/.test(f)).map(f=>'people/'+f.slice(0,-4)).filter(f=>!V.some(v=>v[0]&&hit(v[0],f))&&!st.some(([k])=>hit(k,f)));
    if(no.length)t+=`\nNo mark, and no verdict written down here: ${no.map(f=>'`'+f+'`').join(', ')}.\n`;}
  if(P.size){t+=`\n## Effects: painted straight on the picture by old code\n\nNo picture file, so no badge: weather, shadows, lights, water, small signs. Found by sampling one stroke in 41.\n\n| File | Share of it | Views |\n|---|---|---|\n`;const sum=[...P.values()].reduce((a,q)=>a+q.n,0);for(const [f,q] of [...P].sort((a,b)=>b[1].n-a[1].n).slice(0,40))t+=`| \`${f}\` | ${(100*q.n/sum).toFixed(1)}% | ${q.at.size} |\n`;}
  const o=out||path.join(root,'docs','OLD_LEFT.md');fs.writeFileSync(o,t);console.log(`${o}: ${n('o')} old, ${n('s')} stand-ins, ${views.size} views; not run: ${miss.join(' ')||'none'}; left out: ${left.length}`);}
