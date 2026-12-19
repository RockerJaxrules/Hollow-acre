/* The flag-off comparison (P1_ROLLOUT.md §4.6): without ?sh=1 (and without ?hd=1) the candidate build must be today's game, pixel for
   pixel. Opens the parent commit's build and the candidate's, both served the same way (PIPELINE §10.6c, the gate build), and compares:
   - the composed player sheets (the walking sheet and the five tool sheets) for 12 looks, each on both bodies, once the look is
     installed with every layer in;
   - each look holding its tools: every frame of the five tool swings in all four facings (her axe included), drawn as the game draws
     a swing (toolOverlay back, the body, toolOverlay front, fistOverlay, hitFx at the returned tip), at the first grade and at an
     upgraded one (the stamps' grade recolour), and the tips toolOverlay returns;
   - the HUD face, deterministic: once the look is installed with every layer in, the face's random motions are held still (the blink
     and glance timers stopped, no blink showing) and its cache emptied (a face composed while a layer was still loading would stay
     until the next blink drew it again: the old flake), then the calm face the HUD's own loop draws, read until it holds for n reads
     in a row, and the blink face, drawn by the HUD's own painter (fearFaceDraw) at the same tier with the blink on. Both must be the
     same picture in both builds;
   - the wardrobe's lists (every item's id, defaults, slots and flags) and its tabs;
   - the requests: none to spr/sh or sh1 (and the 2x art's, as before: spr/hd, pl2, hudface, clothes2, hats2);
   - the page errors.
   A copy of the coordinator's qa/js/runN.js and runN2.js (V2_PLAYER_QA.md, "Without ?hd=1"), with the URLs as arguments, both bodies
   and the reset art's requests added.
   Usage: node test_flagoff.js <old build url> <new build url> [outdir] [--looks a,b] [--hud n]
          prints DIFFS n; exit code 1 on any difference or error. --looks runs only those looks; --hud n: the calm HUD face must read
          the same n times in a row, 100 ms apart (default 12) */
const {chromium}=require('playwright');const fs=require('fs');
const ARGS=process.argv.slice(2),opt=k=>{const i=ARGS.indexOf(k);if(i<0)return null;const v=ARGS[i+1];ARGS.splice(i,2);return v;};
const ONLY=(opt('--looks')||'').split(',').filter(Boolean),HUDN=+(opt('--hud')||12);
const OLD=ARGS[0],NEW=ARGS[1],OUT=ARGS[2]||null;if(!OLD||!NEW){console.error('usage: node test_flagoff.js <old url> <new url> [outdir]');process.exit(2);}
if(OUT)fs.mkdirSync(OUT,{recursive:true});
const LOOKS={default:{},longhat:{hair:'long',hat:'cowboy'},beardgl:{beard:'full',glasses:'round'},dress:{top:'dress',bottom:null,shoes:'ridingboots'},coat:{outer:'longcoat'},hood:{hat:'hood'},sack:{hat:'sackhood'},afro:{hair:'afro'},
  stripes:{top:'tee'},undercut:{hair:'undercut',beard:'mutton'},skirt:{bottom:'skirt',top:'blouse'},
  // her reset sample's costume (the look the reset art is drawn for): today's art with the flag off
  reset_f:{hair:'bob',top:'blouse',bottom:'trousers',outer:'apron',shoes:'ridingboots'}};
for(const k of Object.keys(LOOKS))if(ONLY.length&&!ONLY.includes(k))delete LOOKS[k];
const REQ=/spr\/sh\/|sh1|spr\/hd|pl2|hudface|clothes2|hats2/;
(async()=>{const b=await chromium.launch();const res={};
  for(const [tag,url] of [['old',OLD],['new',NEW]]){
    const ctx=await b.newContext({viewport:{width:1280,height:720}});await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
    await ctx.addInitScript(()=>{window.WebSocket=function(){return {readyState:0,send(){},close(){},addEventListener(){},removeEventListener(){}};};Math.random=(()=>{let s=12345;return ()=>{s=(s*16807)%2147483647;return (s-1)/2147483646;};})();});
    const pg=await ctx.newPage();const reqs=[];pg.on('request',r=>{const u=r.url();if(REQ.test(u))reqs.push(u.replace(/^.*?:\d+\//,''));});const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
    await pg.goto(url,{timeout:120000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
    await pg.click('#begin');await pg.waitForTimeout(1200);
    const ev=c=>pg.evaluate(c=>__game.ev(c),c);
    const lists=await ev(`JSON.stringify(Object.fromEntries(Object.entries(WD.cats).map(([k,v])=>[k,v.filter(Boolean).map(e=>e.id+':'+JSON.stringify(e.def||{})+':'+(e.slots||[]).join('/')+':'+(e.flags||[]).join('/'))])))`);
    const tabs=await ev(`JSON.stringify(WDU_TABS.map(t=>[t[0],t[2].map(s=>s.t+':'+(s.tag||'')+':'+(s.notag||''))]))`);
    await pg.evaluate(()=>document.getElementById('cGo').click());await pg.waitForTimeout(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});await pg.waitForTimeout(1500);
    const R=res[tag]={lists:JSON.parse(lists),tabs,reqs,sheets:{},hud:{},hdOn:await ev('HD.on'),shOn:await ev('typeof SH==="undefined"?"undef":SH.on')};
    for(const bd of ['f','m'])for(const [name,it] of Object.entries(LOOKS)){const key=name+'_'+bd;
      const h=await ev(`(async()=>{S.look.body='${bd}';const w=S.look.w;w.it={hair:'short',top:'shirt',bottom:'trousers',shoes:'shoes'};w.pat={top:'plaid'};w.c=Object.assign({},w.c,{skin:'#e8b48c',hair:'#6a4224',top:'#b8402c',bottom:'#3a4e7a'});
        for(const [k,v] of Object.entries(${JSON.stringify(it)})){if(v==null)delete w.it[k];else w.it[k]=v;}${name==='stripes'?"w.pat={top:'stripes',bottom:'dots'};":''}${name==='afro'?"w.c.skin='#5e3a26';w.c.hair='#14100e';":''}${name==='reset_f'?'w.pat={};':''}
        applyLook();let out={};
        const hash=(c)=>{if(!c||!c.width)return 'none';const g=c.getContext?c.getContext('2d'):null;if(!g){const o=document.createElement('canvas');o.width=c.width;o.height=c.height;o.getContext('2d').drawImage(c,0,0);return hash(o);}const d=g.getImageData(0,0,c.width,c.height).data;let a=0,b2=0;for(let i=0;i<d.length;i++){a=(a*31+d[i])>>>0;b2=(b2+d[i]*(i%97+1))>>>0;}return c.width+'x'+c.height+':'+a.toString(16)+b2.toString(16);};
        // (hashed once the look is installed with every layer in: applyLook keeps the last look's sheets until this one's are composed)
        const done=()=>WD.applied===wdSig(S.look.w)&&!wdNeed(S.look.w,WD_TOOLS).length;
        for(let k=0;k<80;k++){await new Promise(r=>setTimeout(r,150));out={};let ok=true;for(const t of ['','_hoe','_can','_pick','_axe','_rod']){const m=SPR['farmer'+t];const im=m&&IMG[m.src];out[t||'walk']=hash(im);if(!im)ok=false;}if(ok&&k>5&&done())break;}
        out.installed=done();
        // the look holding its tools: each swing frame drawn as the game draws it, at the first grade and an upgraded one, and its tips
        const sw=(lv)=>{const T0=S.tools,R0=S.rod;S.tools=Object.assign({},T0||{},{hoe:lv,pick:lv,axe:lv});S.rod=lv;const tips=[];const c=document.createElement('canvas');c.width=96*8;c.height=96*20;const g=c.getContext('2d');let row=0;
          try{for(const t of ['_hoe','_can','_pick','_axe','_rod'])for(const d of ['N','W','S','E']){const nm='farmer'+t,m=SPR[nm];if(!m||!m.clips||!m.clips.thrust){row++;continue;}const r=m.clips.thrust[d][0];
            for(let f=0;f<8;f++){const ox=f*96+24,oy=row*96+16;const a=toolOverlay(g,nm,d,f,ox,oy,'back');g.drawImage(IMG[m.src],f*48,r*64,48,64,ox,oy,48,64);const b=toolOverlay(g,nm,d,f,ox,oy,'front');fistOverlay(g,nm,d,f,ox,oy);
              const tip=b||a;if(tip&&t!=='_can'&&t!=='_rod')hitFx(g,m.toolKind,tip,f);tips.push(tip?[+(tip[0]-ox).toFixed(2),+(tip[1]-oy).toFixed(2)]:null);}row++;}}
          finally{S.tools=T0;S.rod=R0;}return hash(c)+'|'+JSON.stringify(tips).length+':'+(JSON.stringify(tips).split('').reduce((a,ch)=>(a*31+ch.charCodeAt(0))>>>0,0)).toString(16);};
        out.swing1=sw(1);out.swing3=sw(3);return JSON.stringify(out);})()`);
      R.sheets[key]=JSON.parse(h);
      R.hud[key]=JSON.parse(await ev(`(async()=>{M.v=100;const sl=ms=>new Promise(r=>setTimeout(r,ms));
        const read=()=>{const c=document.querySelector('#clock canvas');if(!c)return 'none';const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let a=0;for(let j=0;j<d.length;j++)a=(a*31+d[j])>>>0;return c.width+'x'+c.height+':'+a.toString(16);};
        // the HUD face follows the look on its own half-second check (fear378.js): read it once it has taken this look, every layer in
        for(let i=0;i<40&&typeof FEAR!=='undefined'&&FEAR.look!==wdEnc(S.look.w);i++)await sl(100);
        for(let i=0;i<100&&wdNeed(S.look.w,WD_TOOLS).length;i++)await sl(100);
        // its random motions held still (no blink showing, none to come; the glance held where it is), its faces composed afresh
        FEAR.blinkT=0;FEAR.blinkCd=1e9;FEAR.glanceCd=1e9;FEAR.faces.clear();FEAR.faceKey=null;
        let calm=null,last=null,run=0;for(let i=0;i<${HUDN}*3+40;i++){await sl(100);const h=read();if(h===last)run++;else{last=h;run=1;}if(run>=${HUDN}){calm=h;break;}}
        // the blink: the HUD's own painter, at the face's tier, the blink on (then the loop draws the calm face again)
        const t=fearTierOf(fearGet());FEAR.faces.clear();fearFaceDraw(t,{blink:true,glance:FEAR.glance,tear:false,sweat:t===3,shake:0},'flagoff-blink');const blink=read();
        FEAR.faces.clear();FEAR.faceKey=null;return JSON.stringify({calm,blink,tier:t});})()`));}
    if(OUT)await pg.screenshot({path:`${OUT}/flagoff_${tag}_farm.png`});
    R.errs=errs;await ctx.close();}
  const o=res.old,n=res.new;const diffs=[];
  for(const k of new Set([...Object.keys(o.lists),...Object.keys(n.lists)])){const a=o.lists[k]||[],c=n.lists[k]||[];if(JSON.stringify(a)!==JSON.stringify(c))diffs.push(['list',k,a.filter(x=>!c.includes(x)),c.filter(x=>!a.includes(x))]);}
  if(o.tabs!==n.tabs)diffs.push(['tabs',o.tabs,n.tabs]);
  for(const k of Object.keys(o.sheets)){for(const t of new Set([...Object.keys(o.sheets[k]),...Object.keys(n.sheets[k])]))if(o.sheets[k][t]!==n.sheets[k][t])diffs.push(['sheet',k,t,o.sheets[k][t],n.sheets[k][t]]);
    for(const [tag,R] of [['old',o],['new',n]]){if(!R.sheets[k].installed)diffs.push(['look never installed with every layer in',tag,k]);if(!R.hud[k].calm)diffs.push(['HUD face never held still',tag,k]);}
    for(const f of ['calm','blink','tier'])if(o.hud[k][f]!==n.hud[k][f])diffs.push(['hud',k,f,o.hud[k][f],n.hud[k][f]]);}
  if(JSON.stringify(o.reqs)!==JSON.stringify(n.reqs))diffs.push(['requests',o.reqs,n.reqs]);
  const shReq=n.reqs.filter(u=>/spr\/sh\/|sh1/.test(u));if(shReq.length)diffs.push(['reset art requested with the flag off',shReq]);
  console.log('hdOn',o.hdOn,n.hdOn,'shOn',o.shOn,n.shOn);console.log('looks',Object.keys(o.sheets).length,'x 6 sheets each, and each holding its 5 tools (4 facings x 8 frames, 2 grades)');
  console.log('reqs old',JSON.stringify(o.reqs),'new',JSON.stringify(n.reqs));console.log('errs',JSON.stringify(o.errs),JSON.stringify(n.errs));
  console.log('DIFFS',diffs.length);for(const d of diffs)console.log(JSON.stringify(d).slice(0,600));
  if(OUT)fs.writeFileSync(OUT+'/flagoff_report.json',JSON.stringify(res,null,1));await b.close();
  process.exit(diffs.length||o.errs.length||n.errs.length?1:0);})().catch(e=>{console.error(e);process.exit(1);});
