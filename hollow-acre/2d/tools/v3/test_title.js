/* The title's places, the loading screen, the music, the new day and the car of a long wait (src/title3.js, load3.html, wait3.js; decision 175).
   node tools/v3/test_title.js <url of a build, no query> [shots dir or ''] [d,p,l,off]     d the computer, p a phone upright, l a phone on its side (each on its own: about half a minute) */
const {chromium}=require('playwright');const [,,URL0,SH='',PARTS='d,p,l,off']=process.argv,sleep=ms=>new Promise(r=>setTimeout(r,ms));let n=0,bad=0;
const ok=(t,v,got)=>{n++;if(!v)bad++;console.log((v?'ok   ':'FAIL ')+t+(v?'':'  got '+JSON.stringify(got===undefined?v:got).slice(0,600)));return !!v;};
const DEV={d:{viewport:{width:1280,height:720}},p:{viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true},l:{viewport:{width:844,height:390},deviceScaleFactor:2,isMobile:true,hasTouch:true}};
async function open(b,dev,q){const c=await b.newContext({...DEV[dev],serviceWorkers:'block'}),p=await c.newPage(),E=[];await c.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());p.on('pageerror',e=>E.push(String(e.stack||e).slice(0,220)));
  await p.goto(URL0+q,{timeout:120000,waitUntil:'commit'});let load=null;for(let k=0;k<400;k++){const s=await p.evaluate(()=>{const L=document.getElementById('loadScr');if(!L)return window.__game&&__game.S&&__game.S.mode==='title'?'title':'';const t=L.querySelector('.lt'),r=t&&t.getBoundingClientRect();return {x:window.LOAD3&&LOAD3.x,n:window.LOAD3&&LOAD3.n,l:r&&r.left,r:r&&r.right,w:innerWidth};}).catch(()=>null);
    if(s==='title')break;if(s&&s.n)load=load?{...s,x0:load.x0}:{...s,x0:s.x};await sleep(200);}
  const ev=s=>p.evaluate(s=>__game.ev(s),s),J=async s=>JSON.parse(await ev(`JSON.stringify(${s})`)),till=async(s,ms)=>{for(let t=0;t<ms;t+=150){if(await ev(s).catch(()=>false))return true;await sleep(150);}return false;};
  const shot=async f=>{if(SH)await p.screenshot({path:`${SH}/title_${dev}_${f}.png`});};return {c,p,ev,J,till,E,load,shot};}
// how much of the canvas is painted: colours in a grid of points
const COL="(id=>{const c=document.getElementById(id),g=c.getContext('2d'),s=new Set();for(let i=0;i<24;i++)for(let j=0;j<24;j++){const d=g.getImageData((i+.5)*c.width/24|0,(j+.5)*c.height/24|0,1,1).data;s.add(d[0]+','+d[1]+','+d[2]);}return s.size;})";
(async()=>{for(const dev of PARTS.split(',')){const b=await chromium.launch({args:['--autoplay-policy=user-gesture-required']});try{console.log('-- '+dev);
  if(dev==='off'){const G=await open(b,'d','?v3=1&sh=1&ui3=0');ok('off: with ui3=0 there is no new place, no new loading screen and no music',await G.ev("!TITLE3.on&&!document.getElementById('title3Cv')&&!window.LOAD3&&!window.WAIT3"));ok('off: no page error',!G.E.length,G.E);continue;}
  const G=await open(b,dev,'?v3=1&sh=1'),{p,ev,J,till}=G,L=G.load;
  ok(dev+': the loading screen: the car drives, and the name is whole',L&&L.n>1&&L.x>L.x0&&L.l>=0&&L.r<=L.w,L);
  ok(dev+': the old night is gone',await ev("!document.getElementById('titleCv')&&!!document.getElementById('title3Cv')"));
  for(const id of ['valley','acre','night']){await ev(`TITLE3.go('${id}')`);const r=await till(`TITLE3.ready('${id}')`,20000);await sleep(700);const k=await ev(COL+"('title3Cv')");ok(`${dev}: ${id} is painted`,r&&k>=({night:12,acre:22,valley:40})[id],[r,k]);await G.shot(id);}
  {const f=await J("(()=>{const n=TITLE3.n,r=document.querySelector('#title h1').getBoundingClientRect(),o=document.createRange();o.selectNodeContents(document.querySelector('#title h1'));const t=o.getBoundingClientRect(),m=[...document.querySelectorAll('#title .tmenu button')].map(e=>e.getBoundingClientRect()).filter(e=>e.width);return {n,l:t.left,r:t.right,w:innerWidth,h:innerHeight,off:m.filter(e=>e.left<0||e.right>innerWidth||e.top<0||e.bottom>innerHeight).length,b:m.length};})()");
   ok(dev+': the name and every button are whole on the screen',f.l>=0&&f.r<=f.w&&!f.off&&f.b>1,f);const n0=f.n;await sleep(600);ok(dev+': the place lives',await ev('TITLE3.n')>n0);}
  // the music
  ok(dev+': silent before the first press',await ev("!TITLE3.mus.now&&!TITLE3.mus.src"));await p.mouse.click(4,DEV[dev].viewport.height/2);ok(dev+': the first press starts the title’s piece',await till("TITLE3.mus.now==='title'&&TITLE3.mus.src.s.loop",25000),await J("({n:TITLE3.mus.now,ok:A.ok,st:A.ctx&&A.ctx.state})"));
  if(dev==='d'){const s=await ev("window.__s0=TITLE3.mus.src.s,1");await sleep(1500);ok('d: one piece, not two',await ev('TITLE3.mus.src.s===window.__s0'));}
  await p.evaluate(()=>document.getElementById('begin').click());await sleep(500);await p.evaluate(()=>document.getElementById('cGo').click());ok(dev+': when the story begins the title’s piece ends',await till("!TITLE3.mus.now",12000),await J("({n:TITLE3.mus.now,m:S.mode})"));
  for(let k=0;k<60;k++){await sleep(200);if(await ev("S.mode==='play'&&!STG&&!(typeof CUT3!=='undefined'&&CUT3.cur)"))break;await ev('STG&&stgEnd()');await p.evaluate(()=>{try{__game.skip();}catch(e){}});}
  // the new day, and a night that went wrong
  await ev("(()=>{for(const e of document.querySelectorAll('.sheet:not([hidden])'))e.hidden=true;S.paused=false;S.hour=22;TITLE3.ready('night');TITLE3.ready('acre');return 1;})()");await till("TITLE3.ready('night')&&TITLE3.ready('acre')",20000);
  const night=async(msg,dark)=>{await ev(`(S.mode='trans',fade(${dark?1:0}),1)`);await sleep(300);const d=await J(`(()=>{window.__d0=performance.now();newDay(${msg});fade(0);S.mode='play';return {day:S.day,on:!!document.getElementById('day3'),t:(document.querySelector('#day3 b')||{}).textContent};})()`);return d;};
  {await ev('WAIT3.hold=1');const d=await night('`Day ${S.day+1}.`',true);ok(dev+': a night slept through: the new day’s picture with its name',d.on&&d.t==='Day '+d.day,d);const k=await till("WAIT3.day&&WAIT3.day.n>2&&(performance.now()-window.__d0)>1900",15000)&&await ev("document.querySelector('#day3 canvas')?(document.querySelector('#day3 canvas').id='day3cv',1):0");ok(dev+': it is painted',k&&await ev(COL+"('day3cv')")>=30);await G.shot('newday');await ev('WAIT3.hold=0,1');ok(dev+': and it goes by itself',await till("!document.getElementById('day3')",9000));}
  {const d=await night('`Day ${S.day+1}.`',true);await p.keyboard.press('KeyE');ok(dev+': a key ends it, and does nothing else',d.on&&await till("!document.getElementById('day3')",2500)&&await ev("$('bag').hidden"));}
  {const d=await night("'You fell asleep on your feet.'",true);ok(dev+': a night that went wrong stays black',!d.on,d);}
  // the car: not at once, but when the black lasts
  await ev("(S.mode='trans',fade(1),1)");await sleep(1500);ok(dev+': no car for a short black',await ev("!document.getElementById('car3')"));ok(dev+': the car when it lasts',await till("!!document.getElementById('car3')",8000));await sleep(500);await G.shot('car');await ev("(fade(0),S.mode='play',1)");ok(dev+': and it is gone with the black',await till("!document.getElementById('car3')",4000));
  // the bag's piece, by day; and the switch
  if(dev==='d'){await ev("(S.hour=10,S.weather='clear',1)");await p.keyboard.press('KeyI');ok('d: the bag has its own quiet piece',await till("TITLE3.mus.now==='menu'",20000),await J("({n:TITLE3.mus.now,bag:!$('bag').hidden,h:S.hour})"));await p.keyboard.press('Escape');ok('d: and it ends with the bag',await till("!TITLE3.mus.now",9000));}
  ok(dev+': no page error',!G.E.length,G.E);
 }catch(e){ok(dev+' ran to its end',false,String(e.stack||e).slice(0,400));}await b.close();}
 console.log(`${n-bad} of ${n} passed`);process.exit(bad?1:0);})();
