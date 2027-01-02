/* The rebuild's own words (src/words3.js): every one must find the old line it stands in for, nothing you can look at with ?v3=1 may be left saying
   something about a child and the dark, and today's game (no ?v3=1) must keep every line it has.
   It opens the page once each way, then reads what each door, shelf, sign and stone says by pressing it, wherever it is on the map.
   Usage: node test_words.js <url of the build> [--all]     prints what's wrong (--all: every line it read), ends with OK or FAIL (exit 1) */
const {chromium}=require('playwright');
const url=(process.argv[2]||'http://127.0.0.1:8921/test2d_rel367.html').replace(/\?.*$/,''),ALL=process.argv.includes('--all');
const KID=/\b(child(?:ren)?|little (?:girl|boy)|small (?:hand|shoe|voice|feet|foot)|milk (?:tooth|teeth)|baby|nine-year-old|drawn|Tithe|every share|newborn|jar for every year)\b/i;
(async()=>{const b=await chromium.launch();let bad=0;const say=(ok,t,x)=>{if(!ok)bad++;console.log((ok?'ok    ':'FAIL  ')+t+(x!==undefined?'  '+(typeof x==='string'?x:JSON.stringify(x)):''));};
  for(const v3 of [1,0]){const ctx=await b.newContext({viewport:{width:960,height:540}});await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
    const pg=await ctx.newPage(),errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
    await pg.goto(url+(v3?'?v3=1&sh=1':'?sh=1'),{timeout:120000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
    const r=await pg.evaluate(()=>__game.ev(`(()=>{const o={n:W3.n,miss:W3.miss,agnes:BACKS.home_agnes.look[2].slice(0,40),count:RGC.length,said:[]};
      const note=[],keep={openNote,toast};o.shown=[];if(W3.said){const el=ui.toast,cu=t=>typeof u37Curl==='function'?u37Curl(String(t)):String(t),h0=typeof ST3!=='undefined'?ST3.hush:0;const busy=pl37Busy;pl37Busy=()=>false;if(typeof ST3!=='undefined')ST3.hush=0;
        // (on the title a message waits until the menu is closed, and one at a time: here each is said as in play, with nothing else up)
        for(const q of W3.said){el.textContent='';el.classList.remove('show');PL37.q.length=0;toast(q[0]+' and so on');const t=el.textContent;o.shown.push([q[0],t,t===''?(q[1]===''?'new':'silent'):t===cu(q[1])||t===q[1]?'new':t.startsWith(q[0])||t.startsWith(cu(q[0]))?'OLD':'other']);}el.textContent='';el.classList.remove('show');PL37.q.length=0;pl37Busy=busy;if(typeof ST3!=='undefined')ST3.hush=h0;}
      const hear=W3.say||(m=>m);toast=m=>{note.push(String(hear(m)));};openNote=h=>{note.push(String(h).replace(/<[^>]+>/g,' '));};S.first=S.first||{};S.rgLook=S.rgLook||{};
      for(const it of interact){if(!it.act||it.npc!==undefined)continue;const src=it.act.toString();if(!/toast\\(|openNote\\(/.test(src)||/enterRoom|openShop|S\\.coins|addInv|takeInv|startAnim|fade\\(|saveGame|newDay|S\\.mode=/.test(src))continue;
        let l='';try{l=it.label?it.label():'';}catch(e){}note.length=0;let e0='';try{it.act();}catch(e){e0=String(e.message);}const t=note.filter(Boolean).join(' / ');if(t)o.said.push([l,Math.round(it.x),Math.round(it.z),t]);}
      openNote=keep.openNote;toast=keep.toast;return o;})()`));
    if(v3){say(!r.miss.length&&r.n>30,'every new line finds the old one it stands in for',{n:r.n,miss:r.miss});{const w=r.shown.filter(q=>q[2]!=='new');say(r.shown.length>9&&!w.length,'an old line said aloud comes up on the screen as the new one, whoever hears it on the way',w.length?w.slice(0,6):{n:r.shown.length});}say(r.count===0,'the Count is not put out');say(r.agnes.startsWith('A narrow bed'),'Agnes’s back room says the new words');
      const left=r.said.filter(q=>KID.test(q[3])&&!/^A cradle/.test(q[3])&&q[1]!==9000);   // (9000: put away; the cradles are a baby's, and one that was sent in error)
      say(!left.length,`${r.said.length} things pressed, none of them about a child and the dark`,left.length+' left');for(const q of left)console.log('      ',q.join(' | ').slice(0,420));if(ALL)for(const q of r.said)console.log('   .  ',q.join(' | ').slice(0,300));}
    else{say(r.n===0&&!r.miss.length&&r.count===34&&r.agnes.startsWith('Ruth’s bed is made'),'without ?v3=1 the old lines are all still there',{n:r.n,count:r.count,agnes:r.agnes});}
    say(!errs.length,`no page error (${v3?'?v3=1':'plain'})`,errs);await ctx.close();}
  await b.close();console.log(bad?'FAIL':'OK');process.exit(bad?1:0);})();
