/* What has the story reached (src/reach3.js): node tools/v3/test_reach.js <url of the build, no query> [new,old]
   new: the question answers for the first chapter, a middle one, and each ending; the old flag follows it, can't be set, and survives a save; after the
   last dawn the nights bring back nothing of the old plot. old: with the switch off the flag is a plain flag. */
const {chromium}=require('playwright');const [,,URL0,PARTS='new,old']=process.argv,sleep=ms=>new Promise(r=>setTimeout(r,ms));let n=0,bad=0;
const ok=(t,v,got)=>{n++;if(!v)bad++;console.log((v?'ok   ':'FAIL ')+t+(v||got===undefined?'':'  got '+JSON.stringify(got).slice(0,300)));};
async function open(b,q,phone){const c=await b.newContext(phone?{viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true}:{viewport:{width:1280,height:720}}),p=await c.newPage(),E=[];
  await c.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());p.on('pageerror',e=>E.push(String(e.stack||e).slice(0,220)));
  await p.goto(URL0+q,{timeout:90000,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:90000});
  const ev=s=>p.evaluate(s=>__game.ev(s),s);await p.click('#begin');await sleep(600);await p.click('#cGo');
  for(let k=0;k<24;k++){await sleep(350);if(await ev("S.mode==='play'&&!STG&&!(typeof CUT3!=='undefined'&&CUT3.cur)"))break;await ev('STG&&stgEnd()');await p.evaluate(()=>{try{__game.skip();}catch(e){}});}
  await ev(`(()=>{try{typeof st3Go==='function'&&st3Has()&&st3Go('promises');}catch(e){}for(const e of document.querySelectorAll('.sheet:not([hidden])'))e.hidden=true;S.paused=false;S.hour=12;S.coins=100;return 1;})()`);await sleep(300);return {c,p,ev,E};}
const PART={
  new:async b=>{const G=await open(b,'?v3=1&sh=1'),{ev}=G,js=async s=>JSON.parse(await ev('JSON.stringify('+s+')'));
    const st=()=>js("({c1:v3Reached(1),c2:v3Reached(2),c6:v3Reached(6),c7:v3Reached(7),p5:v3Reached('ch5'),p6:v3Reached('ch6'),end:v3Ending(),e:v3Reached('end'),q:v3Reached('quiet'),b:S.bound})");
    let a=await st();ok('the first days: chapter 1, no ending, no quiet',a.c1&&!a.c6&&!a.p5&&!a.e&&!a.q&&!a.b,a);ok('a step of the first chapter counts',await ev("v3Reached('funeral')")===true);
    await ev('S.bound=true');a=await st();ok('nobody can set the old flag',!a.b,a);
    await ev("(()=>{const c=S.v3.chap=Object.assign({v:1,q:{},f:{},done:{},seen:{},jobs:{}},S.v3.chap||{});c.ch=6;c.done.x_promise=3;})()");a=await st();
    ok('in chapter 6: six has begun, five is behind you, seven is not',a.c6&&!a.c7&&a.p5&&!a.p6&&!a.b,a);ok('a kept promise counts, an open one doesn’t',await ev("v3Reached('x_promise')&&!v3Reached('x_other')")===true);
    for(const [k,done,quiet] of [['keeper',['end_keeper'],false],['last_train',['end_last_train'],false],['burning',['end_burning'],true],['harvest_home',['ch12_hollow','end_harvest_home'],true]]){
      a=await ev(`(()=>{const d=S.v3.chap.done;for(const k of Object.keys(d))if(/^end_|ch12_hollow/.test(k))delete d[k];for(const k of ${JSON.stringify(done)})d[k]=9;return JSON.stringify([v3Ending(),v3Reached('end'),v3Reached('${k}'),S.bound]);})()`);
      ok(k+': its own name, and '+(quiet?'quiet nights':'it still stands there'),a===JSON.stringify([k,true,true,quiet]),a);}
    a=await js("(()=>{const s=JSON.parse(JSON.stringify(S));loadGame.b=1;const keep=S.v3.chap.done;s.bound=false;Object.keys(s).forEach(k=>{if(k==='bound')S[k]=s[k];});return [s.v3.chap.done.ch12_hollow,S.bound,keep===S.v3.chap.done];})()");ok('a save’s own flag changes nothing',a[1]===true,a);
    await ev("(()=>{window.__say=[];const _t=toast;toast=function(m){window.__say.push(String(m));return _t.apply(this,arguments);};S.hour=20.5;S.day=Math.max(S.day,40);placeNPCs();S.mode='play';S.paused=false;})()");
    for(const w of ["S.room=null;P.x=0;P.z=-6","enterRoom('home_dunn')","enterRoom('cabin')"]){await ev(`(()=>{try{${w};}catch(e){return String(e);}S.mode='play';S.paused=false;})()`);await sleep(1600);}
    const o=await js("({o:objective(),say:window.__say,sc:!!(typeof SCENE!=='undefined'&&SCENE),saga:sagaChapter()})");
    ok('after the last dawn no old chapter, no old scene',o.saga===1&&!o.sc&&!/Chapter One|Free play|tithe|altar/i.test(JSON.stringify([o.o,o.say])),o);
    ok('no error',!G.E.length&&!(await ev("(typeof V3BAD!=='undefined'&&V3BAD.length)||0")),G.E);await G.c.close();},
  old:async b=>{const G=await open(b,'?sh=0'),{ev}=G;ok('with the switch off the flag is a flag',await ev("(()=>{const a=S.bound;S.bound=true;const b=S.bound,c=sagaChapter();S.bound=false;return a===false&&b===true&&c===2&&!v3Reached(1)&&S.bound===false;})()")===true);ok('no error',!G.E.length,G.E);await G.c.close();}};
(async()=>{const b=await chromium.launch();for(const k of PARTS.split(','))try{await PART[k](b);}catch(e){ok(k+' ran to its end',false,String(e.stack||e).slice(0,300));}await b.close();console.log(`${n-bad}/${n} passed`);process.exit(bad?1:0);})();
