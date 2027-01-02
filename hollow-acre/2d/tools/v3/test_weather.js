/* The weather comes and goes little by little: no picture differs from the one before it by more than a small step of light, and it is really there in between.
   The drizzle of the day of the funeral (story3.js), and the rain of a rainy day (routines.js), each as it begins and as it ends.
   (The rainy day's clock runs about four times as fast here as in play.)
   Usage: node test_weather.js <url of the build>        prints ok / FAIL lines and ends OK or FAIL n (playwright; the build served over http) */
const {chromium}=require('playwright');const url=process.argv[2].replace(/\?.*$/,''),sleep=t=>new Promise(r=>setTimeout(r,t));
(async()=>{const b=await chromium.launch();let bad=0;const say=(ok,t,x)=>{if(!ok)bad++;console.log((ok?'ok    ':'FAIL  ')+t+(x!==undefined?'  '+JSON.stringify(x):''));};const errs=[];
 const c=await b.newContext({viewport:{width:1280,height:720},serviceWorkers:'block'}),p=await c.newPage();p.on('pageerror',e=>errs.push(String(e).slice(0,240)));
 await c.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());await p.goto(url+'?v3=1&sh=1&mark=0',{waitUntil:'domcontentloaded',timeout:120000});
 await p.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:140000});const ev=s=>p.evaluate(s=>__game.ev(s),s);
 await ev("document.querySelector('#begin').click()");await sleep(700);await ev("document.querySelector('#cGo').click()");for(let i=0;i<60;i++){await sleep(200);if(await ev("S.mode==='play'&&!STG&&!CUT3.cur"))break;await ev('STG&&stgEnd()');await p.evaluate(()=>{try{__game.skip();}catch(e){}});}
 await ev("st3Go('towed');S.room=null;S.mode='play';S.hour=11;S.energy=100;P.walkTo=null;1");await sleep(2500);
 await p.evaluate(()=>{let T=performance.now(),q=[],id=1;performance.now=()=>T;window.requestAnimationFrame=f=>{q.push(f);return id++;};window.__step=()=>{T+=1000/30;const k=q;q=[];for(const f of k)f(T);};});await sleep(150);
 await ev("window.__lum=()=>{const c=window.__gc||(window.__gc=document.createElement('canvas'));c.width=VW;c.height=VH;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(view,0,0,VW,VH);const d=g.getImageData(0,0,VW,VH).data;let m=0;for(let i=0;i<d.length;i+=164)m+=d[i]+d[i+1]+d[i+2];return m/((d.length/164|0)*3);};{const _u=update;update=function(){const q=_u.apply(this,arguments);if(window.__h!==undefined)S.hour=window.__h;return q;};}1");   // (__h: the hour, also where the story holds the clock)
 // n pictures with something set before each of them: the greatest step of light between two, and how far the light went in all
 const run=async(nm,start,each,n,far)=>{await ev(start+';1');for(let i=0;i<30;i++){await ev(each.replace(/\bI\b/g,'0')+';1');await p.evaluate(()=>__step());}const L=[];for(let i=0;i<n;i++){await ev(each.replace(/\bI\b/g,String(i))+';1');await p.evaluate(()=>__step());L.push(await ev('__lum()'));}
  let m=0,at=0;L.forEach((v,i)=>{if(i&&Math.abs(v-L[i-1])>m){m=Math.abs(v-L[i-1]);at=i;}});const d=Math.abs(L[0]-L[L.length-1]);say(m<1.2&&d>far,nm,{'greatest step':+m.toFixed(2),at,'in all':+d.toFixed(1),now:JSON.parse(await ev('JSON.stringify([S.day,+S.hour.toFixed(2),S.mode,S.room||0,!!CUT3.cur,raining()])'))});};
 const hold="S.hour=11;S.mode='play';S.paused=false";
 await run('the drizzle of the funeral ends little by little','window.__w=1',hold+';ST3.wet=Math.max(0,1-I*.12/30)',260,6);
 await run('and it begins little by little','window.__w=0',hold+';ST3.wet=Math.min(1,I*.2/30)',160,6);
 const day=await ev("(()=>{for(let d=3;d<60;d++)if(rainDay(d))return d;return 0;})()");
 await run('the rain of a rainy day begins little by little','1','ST3.wet=0;S.room=null;S.day='+day+';S.mode="play";window.__h=9.48+I*.0032',150,6);
 await run('and it ends little by little','1','ST3.wet=0;S.room=null;S.day='+day+';S.mode="play";window.__h=15.05+I*.0032',150,6);
 say(!errs.length,'no error in the page',errs.slice(0,3));console.log(bad?'FAIL '+bad:'OK');await b.close();process.exit(bad?1:0);})().catch(e=>{console.log('FAIL  '+String(e).slice(0,400));process.exit(1);});
