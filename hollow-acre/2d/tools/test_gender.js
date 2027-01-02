/* The gender and body test. Opens a readable build and checks:
   - the creator and the wardrobe offer Gender (Woman, Man, They) and Body (Female, Male), and Done keeps them in the look and the save;
   - three sample lines speak of you in the matching words for each gender: Caitlyn's greeting (granddaughter/grandson/grandkid),
     Hollis at night (ma'am/sir/friend) and the train conductor's roll call (Ms/Mr/Mx), plus a he/she/they line with its verb;
   - an old save (a look with no gender) asks once on Continue, with what the look suggests picked, and never again;
   - the body choice: without ?hd=1 both bodies wear today's body; with ?hd=1 each body is drawn from its own 2x layers in the player sheet v2
     (pl2_base_f / pl2_base_m: what the game draws since ae7a5afb; since e66110b2 the old 2x hybrid sheet, HD.spr.farmer, isn't even built),
     and the brows sit on that 2x face;
   - multiplayer: a friend's pronouns show in the players list and on their name tag.
   Usage: node test_gender.js <url of the build> [outdir for screenshots]       PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html',OUT=process.argv[3]||null;if(OUT)fs.mkdirSync(OUT,{recursive:true});
let fails=0;const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info):''));};
const W=ms=>new Promise(r=>setTimeout(r,ms));
async function page(b,u,opt){const ctx=await b.newContext(opt||{viewport:{width:1280,height:720},deviceScaleFactor:1});await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));await pg.goto(u,{timeout:120000});
  await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  return {ctx,pg,errs,ev:c=>pg.evaluate(c=>__game.ev(c),c)};}
const shot=async(pg,name,clip)=>{if(OUT)await pg.screenshot({path:path.join(OUT,name),clip}).catch(()=>{});};
(async()=>{const b=await chromium.launch();
  // ---- a new game: the creator
  const A=await page(b,url);await A.pg.click('#begin');await W(900);
  let r=await A.ev(`(()=>{const g=[...document.querySelectorAll('#wdRoot [data-gd]')].map(e=>e.textContent+(e.classList.contains('on')?'*':'')),bd=[...document.querySelectorAll('#wdRoot [data-bd]')].map(e=>e.textContent+(e.classList.contains('on')?'*':''));return {g,bd};})()`);
  ok('creator offers Woman, Man, They and Female, Male, one of each picked',r.g.length===3&&r.g.filter(x=>x.endsWith('*')).length===1&&r.bd.length===2&&r.bd.filter(x=>x.endsWith('*')).length===1&&/^Woman/.test(r.g[0])&&/^Man/.test(r.g[1])&&/^They/.test(r.g[2]),r);
  const box=await A.pg.evaluate(()=>{const e=document.querySelector('#wdRoot .wdLf');const q=e.getBoundingClientRect();return {x:q.x,y:q.y,width:q.width,height:q.height};});
  await A.pg.click('#wdRoot [data-gd="w"]');await A.pg.click('#wdRoot [data-bd="f"]');await W(200);await shot(A.pg,'creator_gender_body.png',box);
  await A.pg.click('#cGo');await W(900);await A.ev('try{__game.skip()}catch(e){};1');await W(1500);
  r=await A.ev(`({g:S.look.gender,b:S.look.body,stored:JSON.parse(localStorage.getItem('hollowLook'+ACCT_SUFFIX)||'{}').gender,saved:(saveGame(),readSave().S.look.gender),ask:!!document.getElementById('gdAsk')})`);
  ok('Done keeps gender and body in the look and the save; no question on a new game',r.g==='w'&&r.b==='f'&&r.stored==='w'&&r.saved==='w'&&!r.ask,r);
  // ---- three sample lines (and a he/she/they line) for each gender
  const lines={};
  for(const g of ['w','m','t']){await A.ev(`gdSet('${g}');S.paused=false;$('talk').hidden=true;1`);
    lines[g]=await A.ev(`(()=>{const out={};
      const mae=npcById('mae');$('talkLine').innerHTML='<q>'+mae.def.lines[0]+'</q>';out.caitlyn=$('talkLine').textContent;
      const h=npcById('hollis'),L=h.def.night.length;S.hour=23;S.talked.hollis=((L-S.day%L)%L);talk(h);out.hollis=$('talkLine').textContent;$('talk').hidden=true;S.paused=false;S.hour=11;
      out.trade=JSON.stringify(Object.values(SKILLS).map(k=>[...(k.p5||[]),...(k.p10||[])]).flat().filter(p=>p[0]==='rancher'||p[0]==='botanist').map(p=>p[1]));return out;})()`);
    // two toasts (they show one at a time): the conductor's roll call and a he/she/they line
    await A.ev(`(()=>{const T=Object.values(N9TRIPS).find(t=>t&&t.days&&t.days[0]&&t.days[0].roll);toast(T.days[0].roll,1.2);})()`);await A.pg.waitForFunction(()=>/Breakfast for Third/.test(document.getElementById('toast').textContent),null,{timeout:8000}).catch(()=>{});
    lines[g].train=await A.ev(`$('toast').textContent`);
    await A.ev(`toast('“Don’t open the door to the new one. {They} look{s} like Elias.”',1.2);1`);await A.pg.waitForFunction(()=>/like Elias/.test(document.getElementById('toast').textContent),null,{timeout:8000}).catch(()=>{});
    lines[g].marr=await A.ev(`$('toast').textContent`);
    // one dialogue line on screen per gender
    await A.ev(`(()=>{const mae=npcById('mae');S.hour=11;talk(mae);$('talkLine').innerHTML='<q>'+mae.def.lines[0]+'</q>';})()`);
    await W(1800);const tb=await A.pg.evaluate(()=>{const q=document.getElementById('talk').getBoundingClientRect();return {x:q.x,y:q.y,width:q.width,height:q.height};});
    await shot(A.pg,`dialogue_${g}.png`,tb.width>0?tb:undefined);await A.ev(`$('talk').hidden=true;S.paused=false;1`);}
  const has=(g,k,s)=>(lines[g][k]||'').includes(s);
  ok('Caitlyn: granddaughter / grandson / grandkid',has('w','caitlyn','Elias’s granddaughter?')&&has('m','caitlyn','Elias’s grandson?')&&has('t','caitlyn','Elias’s grandkid?'),[lines.w.caitlyn,lines.m.caitlyn,lines.t.caitlyn].map(s=>s.slice(0,40)));
  ok('Hollis at night: ma’am / sir / friend',has('w','hollis','out here, ma’am.')&&has('m','hollis','out here, sir.')&&has('t','hollis','out here, friend.'),[lines.w.hollis,lines.m.hollis,lines.t.hollis]);
  ok('the conductor: Ms / Mr / Mx Marsh',has('w','train','“Ms Marsh.')&&has('m','train','“Mr Marsh.')&&has('t','train','“Mx Marsh.'),[lines.w.train,lines.m.train,lines.t.train].map(s=>s.slice(70,120)));
  ok('she looks / he looks / they look',has('w','marr','She looks like')&&has('m','marr','He looks like')&&has('t','marr','They look like'),[lines.w.marr,lines.m.marr,lines.t.marr].map(s=>s.slice(-28)));
  ok('the trades follow: Dairywoman / Dairyman / Dairy hand',/Dairywoman/.test(lines.w.trade)&&/Dairyman/.test(lines.m.trade)&&/Dairy hand/.test(lines.t.trade),[lines.w.trade,lines.m.trade,lines.t.trade]);
  // ---- the wardrobe (edit): the same choices, and Cancel puts them back
  await A.ev(`gdSet('m','m');wduOpen(true);1`);await W(900);
  await A.pg.click('#wdRoot [data-gd="t"]');await A.pg.click('#wdRoot [data-bd="f"]');await W(200);
  const wb=await A.pg.evaluate(()=>{const e=document.querySelector('#wdRoot .wdLf');const q=e.getBoundingClientRect();return {x:q.x,y:q.y,width:q.width,height:q.height};});await shot(A.pg,'wardrobe_gender_body.png',wb);
  r=await A.ev(`(()=>{const mid=[S.look.gender,S.look.body];wduCancel();const back=[S.look.gender,S.look.body];wduOpen(true);document.querySelector('#wdRoot [data-gd="t"]').click();document.querySelector('#wdRoot [data-bd="f"]').click();document.querySelector('#cGo').click();return {mid,back,done:[S.look.gender,S.look.body]};})()`);
  ok('wardrobe: choices apply on Done, Cancel puts them back',r.mid.join()==='t,f'&&r.back.join()==='m,m'&&r.done.join()==='t,f',r);
  // ---- the body: without ?hd=1 both bodies wear today's body
  r=await A.ev(`(()=>{const w=S.look.w;const px=b=>{S.look.body=b;const s=wdSheets(w,['']);const c=s[''].c;return c.getContext('2d').getImageData(0,0,c.width,c.height).data;};const f=px('f'),m=px('m');let d=0;for(let i=0;i<f.length;i++)if(f[i]!==m[i])d++;return {d,len:f.length,layers:wdLayers(w,'').map(l=>l.name)};})()`);
  ok('body without ?hd=1: female and male wear the same 1x body today',r.d===0&&r.layers[0]==='pl_base',{diff:r.d,base:r.layers[0]});
  // ---- multiplayer: a friend's pronouns in the list and on the name tag
  r=await A.ev(`(()=>{CO.peers=[{peer:'t1',presence:{n:'Robin',x:P.x+1.2,z:P.z,lk:Object.assign({},lookMini(),{gender:'w'}),day:2,r:S.room||''},updatedAt:Date.now()},{peer:'t2',presence:{n:'Sam',x:P.x-1.2,z:P.z,lk:Object.assign({},lookMini(),{gender:'t'}),day:2,r:S.room||''},updatedAt:Date.now()},{peer:'t3',presence:{n:'Old',x:P.x,z:P.z+1.4,lk:{style:'short'},day:2,r:S.room||''},updatedAt:Date.now()}];
    openBag('coop');renderCoop();const list=$('bagBody').innerText;$('bag').hidden=true;S.paused=false;
    const seen=[];const f=ctx2.fillText;ctx2.fillText=function(t){seen.push(String(t));return f.apply(this,arguments);};try{for(const p of CO.peers){const q=p.presence;drawPeer(q.x,q.z,q.lk,'S','idle',0,q.n);}}finally{ctx2.fillText=f;}
    return {list,seen,mine:lookMini().gender};})()`);
  ok('multiplayer: pronouns in the players list (none for an older build)',/Robin\s*she\/her/.test(r.list)&&/Sam\s*they\/them/.test(r.list)&&!/Old\s*(she|he|they)\//.test(r.list),r.list.split('\n').slice(0,6));
  ok('multiplayer: pronouns on the name tag; your own look sends yours',r.seen.includes('Robin · she/her')&&r.seen.includes('Sam · they/them')&&r.seen.includes('Old')&&r.mine==='t',{tags:r.seen,mine:r.mine});
  await W(500);await shot(A.pg,'friends_nametags.png');await A.ev(`CO.peers=[];1`);
  ok('no page errors (new game)',A.errs.length===0,A.errs.slice(0,3));
  // ---- an old save: a look with no gender asks once on Continue
  await A.ev(`(()=>{const sk=WD.reg.find(e=>e.pos==='bottom'&&/skirt/.test(e.id));if(sk)S.look.w.it.bottom=sk.id;delete S.look.gender;delete S.look.body;wdSave();saveGame();return 1;})()`);
  await A.pg.reload();await A.pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await A.pg.click('#cont');await W(2600);
  r=await A.ev(`(()=>{const d=document.getElementById('gdAsk');return {shown:!!d,picked:d&&[...d.querySelectorAll('[data-g].on')].map(e=>e.dataset.g).join(),paused:S.paused,g:S.look.gender||null};})()`);
  ok('old save: asked once on Continue, the look\'s suggestion picked, game paused',r.shown&&r.picked==='w'&&r.paused&&!r.g,r);
  await shot(A.pg,'old_save_prompt.png');
  await A.pg.click('#gdAsk [data-g="t"]');await A.pg.click('#gdAsk .gdOk');await W(400);
  r=await A.ev(`({g:S.look.gender,b:S.look.body,ask:!!document.getElementById('gdAsk'),paused:S.paused,saved:readSave().S.look.gender})`);
  ok('old save: the answer is kept and the game goes on',r.g==='t'&&r.b&&!r.ask&&!r.paused&&r.saved==='t',r);
  await A.pg.reload();await A.pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await A.pg.click('#cont');await W(3000);r=await A.ev(`({ask:!!document.getElementById('gdAsk'),g:S.look.gender})`);
  ok('old save: never asked again',!r.ask&&r.g==='t',r);
  ok('no page errors (old save)',A.errs.length===0,A.errs.slice(0,3));await A.ctx.close();
  // ---- with ?hd=1: each body is drawn from its own 2x layers, and face items sit on the 2x face. The game draws the player sheet v2 (pl2.js):
  // since ae7a5afb never the old 2x hybrid sheet, and since e66110b2 (follow-up 2) that sheet (HD.spr.farmer, hd:farmer) isn't built while v2's
  // data is in, so these checks read the v2 move group the world draws, composed for the look and body as they are
  const H=await page(b,url+(url.includes('?')?'&':'?')+'hd=1');await H.pg.click('#begin');await W(700);await H.pg.click('#cGo');await W(900);await H.ev('try{__game.skip()}catch(e){};1');
  await H.pg.waitForFunction(()=>__game.ev('!!(pl2D()&&PL2.built.get("farmer|move"))'),null,{timeout:30000}).catch(()=>{});
  r=await H.ev(`(async()=>{const d=pl2D(),F=d.frame,C=d.clips.idle,y=(C.row+d.facings.indexOf('S'))*F.fh;PL2.noPre=true;   // (the tool groups made ahead would only compete with these composes)
    const fresh=async()=>{const w=S.look.w,t0=performance.now();while(performance.now()-t0<20000){const c=pl2Get('farmer',w,'move',true),B=PL2.built.get('farmer|move');
      if(c&&B&&B.c===c&&B.sig===wdSig(w)+pl2Body(w))return c;await new Promise(r=>setTimeout(r,50));}return null;};
    const grab=async()=>{const c=await fresh();return c?c.getContext('2d').getImageData(0,y,F.fw,F.fh).data:new Uint8ClampedArray(F.fw*F.fh*4);};   // idle, facing you, frame 0
    const eyeTop=d=>{const E=new Set(lookRamp(LOOK_BASE.eye).map(wdKey));for(let y=0;y<F.fh;y++)for(let x=0;x<F.fw;x++){const i=(y*F.fw+x)*4;if(d[i+3]&&E.has(d[i]<<16|d[i+1]<<8|d[i+2]))return y;}return -1;};
    const hair=S.look.w.it.hair,kb=S.look.body,bald=WD.reg.find(e=>e.pos==='hair'&&!e.layer);S.look.w.it.hair=bald?bald.id:'bald';   // (no fringe over the brows)
    const out={base:{},own:{}};for(const b of ['m','f']){S.look.body=b;delete S.look.w.it.brows;applyLook();const plain=await grab();S.look.w.it.brows='raised';applyLook();const br=await grab();delete S.look.w.it.brows;applyLook();
      const G=pl2Group(S.look.w,'move'),B=G.hl.find(x=>x.base);out.base[b]=B&&B.n;out.own[b]=G.all&&G.hl.length>=4&&G.hl.every(x=>x.n.endsWith('_'+b)&&x.e.body===b);
      let y0=999,y1=-1;for(let i=0;i<plain.length;i+=4)if(plain[i]!==br[i]||plain[i+1]!==br[i+1]||plain[i+2]!==br[i+2]){const y=(i>>2)/F.fw|0;y0=Math.min(y0,y);y1=Math.max(y1,y);}
      out[b]={eyeTop:eyeTop(plain),browRows:[y0,y1],drawn:plain.filter((v,i)=>i%4===3&&v).length};out[b].px=plain;}
    let diff=0;for(let i=0;i<out.m.px.length;i++)if(out.m.px[i]!==out.f.px[i])diff++;delete out.m.px;delete out.f.px;out.bodyDiff=diff;
    out.hybrid=!!(HD.spr.farmer||HD.img['hd:farmer']);S.look.w.it.hair=hair;S.look.body=kb;applyLook();out.bald=bald&&bald.id;return out;})()`);
  ok('?hd=1: Female and Male bodies are different 2x art, each composed from its own v2 layers (pl2_base_f, pl2_base_m)',
    r.bodyDiff>500&&r.base.f==='pl2_base_f'&&r.base.m==='pl2_base_m'&&r.own.f&&r.own.m&&r.m.drawn>500&&r.f.drawn>500&&!r.hybrid,{diff:r.bodyDiff,base:r.base,own:r.own,drawn:[r.m.drawn,r.f.drawn],hybrid:r.hybrid});
  ok('?hd=1: brows sit just above the 2x eyes on both bodies (not where the 1x face doubled would put them)',['m','f'].every(b=>r[b].eyeTop>0&&r[b].browRows[1]>=0&&r[b].browRows[1]<=r[b].eyeTop+1&&r[b].browRows[0]>=r[b].eyeTop-12),{m:r.m,f:r.f});
  ok('no page errors (?hd=1)',H.errs.length===0,H.errs.slice(0,3));await H.ctx.close();
  await b.close();console.log(fails?`${fails} FAILED`:'ALL PASS');process.exit(fails?1:0);})();
