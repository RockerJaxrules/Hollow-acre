/* The flag-off comparison (P1_ROLLOUT.md §4.6): without ?sh=1 (and without ?hd=1) the candidate build must be today's game, pixel for
   pixel. Opens the parent commit's build and the candidate's, both served the same way (PIPELINE §10.6c, the gate build), and compares:
   - the composed player sheets (the walking sheet and the five tool sheets) for 11 looks, each on both bodies;
   - the HUD face (calm, sampled over a few seconds once it has taken the look: the blink is random, so the two sets must share a
     face);
   - the wardrobe's lists (every item's id, defaults, slots and flags) and its tabs;
   - the requests: none to spr/sh or sh1 (and the 2x art's, as before: spr/hd, pl2, hudface, clothes2, hats2);
   - the page errors.
   A copy of the coordinator's qa/js/runN.js and runN2.js (V2_PLAYER_QA.md, "Without ?hd=1"), with the URLs as arguments, both bodies
   and the reset art's requests added.
   Usage: node test_flagoff.js <old build url> <new build url> [outdir] [--looks a,b] [--hud n]
          prints DIFFS n; exit code 1 on any difference or error. --looks runs only those looks; --hud takes n HUD samples a look
          (default 12, every 250 ms; the HUD face blinks at random, so a look whose sets don't meet is run again with more) */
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
        for(let k=0;k<40;k++){await new Promise(r=>setTimeout(r,150));out={};let ok=true;for(const t of ['','_hoe','_can','_pick','_axe','_rod']){const m=SPR['farmer'+t];const im=m&&IMG[m.src];out[t||'walk']=hash(im);if(!im)ok=false;}if(ok&&k>5)break;}
        return JSON.stringify(out);})()`);
      R.sheets[key]=JSON.parse(h);
      R.hud[key]=JSON.parse(await ev(`(async()=>{M.v=100;const s=new Set();
        // the HUD face follows the look on its own half-second check (fear378.js): sample it once it has taken this look
        for(let i=0;i<40&&typeof FEAR!=='undefined'&&FEAR.look!==wdEnc(S.look.w);i++)await new Promise(r=>setTimeout(r,100));await new Promise(r=>setTimeout(r,600));for(let i=0;i<${HUDN};i++){await new Promise(r=>setTimeout(r,250));const c=document.querySelector('#clock canvas');if(!c)continue;const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let a=0;for(let j=0;j<d.length;j++)a=(a*31+d[j])>>>0;s.add(c.width+'x'+c.height+':'+a.toString(16));}return JSON.stringify([...s].sort());})()`));}
    if(OUT)await pg.screenshot({path:`${OUT}/flagoff_${tag}_farm.png`});
    R.errs=errs;await ctx.close();}
  const o=res.old,n=res.new;const diffs=[];
  for(const k of new Set([...Object.keys(o.lists),...Object.keys(n.lists)])){const a=o.lists[k]||[],c=n.lists[k]||[];if(JSON.stringify(a)!==JSON.stringify(c))diffs.push(['list',k,a.filter(x=>!c.includes(x)),c.filter(x=>!a.includes(x))]);}
  if(o.tabs!==n.tabs)diffs.push(['tabs',o.tabs,n.tabs]);
  for(const k of Object.keys(o.sheets)){for(const t of Object.keys(o.sheets[k]))if(o.sheets[k][t]!==n.sheets[k][t])diffs.push(['sheet',k,t,o.sheets[k][t],n.sheets[k][t]]);
    const hi=o.hud[k].filter(x=>n.hud[k].includes(x));if(!hi.length)diffs.push(['hud',k,o.hud[k],n.hud[k]]);}
  if(JSON.stringify(o.reqs)!==JSON.stringify(n.reqs))diffs.push(['requests',o.reqs,n.reqs]);
  const shReq=n.reqs.filter(u=>/spr\/sh\/|sh1/.test(u));if(shReq.length)diffs.push(['reset art requested with the flag off',shReq]);
  console.log('hdOn',o.hdOn,n.hdOn,'shOn',o.shOn,n.shOn);console.log('looks',Object.keys(o.sheets).length,'x 6 sheets each');
  console.log('reqs old',JSON.stringify(o.reqs),'new',JSON.stringify(n.reqs));console.log('errs',JSON.stringify(o.errs),JSON.stringify(n.errs));
  console.log('DIFFS',diffs.length);for(const d of diffs)console.log(JSON.stringify(d).slice(0,600));
  if(OUT)fs.writeFileSync(OUT+'/flagoff_report.json',JSON.stringify(res,null,1));await b.close();
  process.exit(diffs.length||o.errs.length||n.errs.length?1:0);})().catch(e=>{console.error(e);process.exit(1);});
