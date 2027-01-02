/* a friend joins a farm, in all four pairings of the new story (?v3=1) and today's game: the same story gets in, the other is told why and goes home.
   node test_join.js <url without a query> [--only new-old] [--shots <dir>]   (host-guest; the net is a stand-in between two pages of one browser) */
const {chromium,devices}=require('playwright');const A=process.argv,val=(k,d)=>{const i=A.indexOf(k);return i<0?d:A[i+1];},SH=val('--shots','');
const mock=()=>{const id=Math.random().toString(36).slice(2,8);window.HollowNet={selfId:id,joinRoom(cfg,name){const bc=new BroadcastChannel('net-'+cfg.appId+'-'+name),acts={},join=[],leave=[],known=new Set();
    bc.onmessage=e=>{const m=e.data;if(m.from===id)return;if(m.t==='hello'||m.t==='ack'){if(!known.has(m.from)){known.add(m.from);join.forEach(f=>f(m.from));}if(m.t==='hello')bc.postMessage({t:'ack',from:id});}
      else if(m.t==='bye'){if(known.delete(m.from))leave.forEach(f=>f(m.from));}else if(m.t==='d'&&(!m.to||m.to===id))(acts[m.a]||[]).forEach(f=>f(m.d,m.from));};setTimeout(()=>bc.postMessage({t:'hello',from:id}),50);
    const R={makeAction(a,cfg){if(cfg&&cfg.onMessage)(acts[a]=acts[a]||[]).push((d,from)=>cfg.onMessage(d,{peerId:from}));return {send:(d,o)=>{bc.postMessage({t:'d',a,d,to:(o&&o.target)||null,from:id});return Promise.resolve();}};},onPeerJoin:null,onPeerLeave:null,
      getPeers:()=>Object.fromEntries([...known].map(k=>[k,{}])),leave(){bc.postMessage({t:'bye',from:id});bc.close();return Promise.resolve();}};join.push(p=>R.onPeerJoin&&R.onPeerJoin(p));leave.push(p=>R.onPeerLeave&&R.onPeerLeave(p));return R;}};};
(async()=>{const br=await chromium.launch(),bad=[],errs=[];const url=n=>A[2]+(n==='new'?'?v3=1&sh=1':'');
  for(const pair of ['new-old','old-new','new-new','old-old']){if(val('--only',pair)!==pair)continue;const [h,g]=pair.split('-'),ctx=await br.newContext({...devices['iPhone 13']});await ctx.addInitScript(mock);await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
    const ev=(p,c)=>p.evaluate(c=>__game.ev(c),c),up=async p=>p.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:300000});
    const until=async(p,c,ms)=>{const t=Date.now();while(Date.now()-t<ms){let v=0;try{v=await ev(p,c);}catch(e){}if(v)return v;await p.waitForTimeout(250);}return 0;};
    const open=async(n,who)=>{const p=await ctx.newPage();p.on('pageerror',e=>errs.push(pair+' '+who+': '+e.message));await p.goto(url(n),{timeout:300000,waitUntil:'domcontentloaded'});await up(p);return p;};
    const H=await open(h,'host');
    await H.evaluate(()=>document.getElementById('begin').click());for(let i=0;i<60&&await ev(H,`$('creator').hidden`);i++){await H.waitForTimeout(300);await H.evaluate(()=>{try{__game.skip();}catch(e){}});}
    await H.evaluate(()=>{const n=document.getElementById('cName');n.value='Sam';n.dispatchEvent(new Event('input',{bubbles:true}));const k=document.getElementById('st3Skip');if(k&&!k.checked)k.click();document.getElementById('cGo').click();});await H.waitForTimeout(400);
    if(h==='old')await H.evaluate(()=>__game.skip());if(!await until(H,`S.mode==='play'`,90000))bad.push(pair+': the host never got to play');
    await until(H,`canHost()`,30000);await ev(H,`(async()=>{await hostStart();})();1`);const code=await until(H,`HOST.role==='host'&&HOST.code`,30000);
    const G=await open(g,'guest');await until(G,`canHost()`,30000);
    await G.evaluate(c=>sessionStorage.setItem('hollowJoin',c),code);await G.reload({timeout:300000,waitUntil:'domcontentloaded'});await up(G);const said=[];
    await G.evaluate(()=>[...document.querySelectorAll('#title button')].find(b=>/Join farm/.test(b.textContent)).click());
    // (a friend who has nobody yet makes somebody first)
    for(let i=0;i<12&&await ev(G,`$('creator').hidden`);i++)await G.waitForTimeout(250);if(!await ev(G,`$('creator').hidden`))await G.evaluate(()=>{const n=document.getElementById('cName');n.value='Jo';n.dispatchEvent(new Event('input',{bubbles:true}));document.getElementById('cGo').click();});
    let end='nothing';for(let i=0;i<300;i++){await H.evaluate(()=>{const c=document.getElementById('co3Gate');if(c)c.querySelector('button').click();}).catch(()=>{});let v=null;   // (the host of the new game is asked: let them in)
      try{v=JSON.parse(await ev(G,`JSON.stringify([HOST.role,!!HOST.joined,S.mode,ui.toast&&ui.toast.textContent||''])`));}catch(e){}if(v){if(v[3]&&said[said.length-1]!==v[3])said.push(v[3]);const card=await G.evaluate(()=>{const c=document.getElementById('st3Other');return c?c.innerText.replace(/\n+/g,' '):'';});if(card){said.push(card);if(new RegExp((h==='new'?'new':'old')+' story').test(card))end='told, and sent home';break;}if(v[1]&&v[0]==='guest'){end='in';break;}}await G.waitForTimeout(200);}
    if(SH)await G.screenshot({path:`${SH}/join_${pair}.png`});const want=h===g?'in':'told, and sent home';if(end!==want)bad.push(`${pair}: ${end}, not ${want}`);
    let home='';if(want!=='in'&&end===want){await G.click('#st3Other button');await G.waitForTimeout(800);home=await G.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:120000}).then(()=>'title').catch(()=>'not back at the title');if(home!=='title')bad.push(pair+': '+home);}
    const mem=await ev(H,`JSON.stringify([Object.values(HOST.members||{}),Object.keys(S.world&&S.world.slots||{})])`);if(want!=='in'&&h==='new'&&JSON.parse(mem)[0].length)bad.push(pair+': the host counts them in '+mem);
    console.log(pair,'code',code,'·',end,home,'· host counts',mem,'\n   said:',said.slice(-3).join(' / '));await ctx.close();}
  console.log(bad.length||errs.length?'FAIL':'PASS','join\nbad',JSON.stringify(bad),'\nerrs',JSON.stringify([...new Set(errs)].slice(0,6)));await br.close();process.exit(bad.length||errs.length?1:0);})();
