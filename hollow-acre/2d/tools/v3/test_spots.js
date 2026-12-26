/* Can you stand where the quest tables send you? For every step, look, person and prop of every chapter it finds the spot on the real map (src/chap3.js,
   cp3Pos), and asks: is there such a mark, is there ground to stand on close enough to touch it, and is there a way there from your own gate.
   It opens the page once, plays nothing and draws nothing. The tables are read from this tree, whatever the build has.
   Usage: node test_spots.js <url of a build> [CH04 CH05 ...] [--v]     ends with OK or FAIL (exit 1) */
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const A=process.argv.slice(2),url=A[0].replace(/\?.*$/,'')+'?v3=1&sh=1',V=A.includes('--v'),DIR=path.join(__dirname,'../../spr/v3/script');
const NAME=n=>n===13?'ENDINGS':n===14?'EPILOGUE':'CH'+String(n).padStart(2,'0'),want=A.slice(1).filter(a=>!a.startsWith('--'));
const L=[];for(let n=2;n<15;n++){const f=path.join(DIR,`ch${String(n).padStart(2,'0')}.json`);if(!fs.existsSync(f)||(want.length&&!want.includes(NAME(n))))continue;const D=JSON.parse(fs.readFileSync(f,'utf8'));
  const add=(w,at,r)=>{if(!at)return;if(Array.isArray(at)&&Array.isArray(at[0])){at.forEach((a,i)=>add(w+'#'+(i+1),a,r));return;}if(at.row){for(let i=1;i<=at.row[2];i++)L.push([NAME(n),w+'#'+i,[at.row[0],at.row[1]+i],r]);return;}L.push([NAME(n),w,at,r]);};
  for(const q of D.q||[])(q.steps||[]).forEach((s,i)=>add(q.id+':'+i,s.at,s.do==='go'?s.r||3:1.5));
  for(const k of ['looks','cast','props'])(D[k]||[]).forEach((x,i)=>{if(!Array.isArray(x.who))add(k+' '+(i+1)+(x.who?' '+x.who:''),x.at,k==='looks'?1.5:k==='cast'?.6:0);});}
(async()=>{const b=await chromium.launch(),ctx=await b.newContext({viewport:{width:640,height:360}});await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage(),errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));await pg.goto(url,{timeout:120000,waitUntil:'commit'});
  await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  const R=await pg.evaluate(L=>{window.__L=L;return __game.ev(`(()=>{const out=[],free=(x,z)=>{const q={x,z};collide(q,.3);return Math.hypot(q.x-x,q.z-z)<.05;},g=st3At('farm_lane','gate'),memo={};
    for(const [c,w,at,r] of __L){const o={c,w,at:JSON.stringify(at)};out.push(o);let p=null;try{p=cp3Pos(at);}catch(e){o.no='the engine throws: '+e.message;continue;}
      if(Array.isArray(at)&&at[1]&&!st3Mark(at[0],at[1]))o.no='no such mark';if(!p||!isFinite(p.x)){o.no=o.no||'nowhere';continue;}o.p=[+p.x.toFixed(1),+p.z.toFixed(1)];if(!r)continue;
      let best=null,bd=1e9;for(let a=0;a<=r;a+=.25)for(let k=0;k<(a?16:1);k++){const x=p.x+Math.cos(k*Math.PI/8)*a,z=p.z+Math.sin(k*Math.PI/8)*a;if(free(x,z)&&a<bd){bd=a;best=[x,z];}}
      if(!best){o.no=o.no||'nowhere to stand within '+r;continue;}o.d=bd;if(!Array.isArray(at)&&(at.r||at.is)||p.x>250)continue;
      const k=best.map(v=>v.toFixed(1)).join();if(!(k in memo)){let R=null;try{R=routeTo(g.x,g.z,best[0],best[1]);}catch(e){R=null;}const e=R&&R[R.length-1];memo[k]=e?Math.hypot(e[0]-best[0],e[1]-best[1]):99;}o.far=+memo[k].toFixed(1);if(o.far>1.6)o.way=o.far;}
    return JSON.stringify(out);})()`);},L);
  let bad=0;const later=[],O=JSON.parse(R),W={};for(const o of O){if(V)console.log(JSON.stringify(o));if(o.no&&/^\{"(is|r)":"(?!cabin|store|church|home)/.test(o.at)&&!/no such mark/.test(o.no)){later.push(o.c+' '+o.w);continue;}if(o.no){bad++;console.log(`  FAIL ${o.c} ${o.w}  ${o.at}: ${o.no}`);}else if(o.way){const p=JSON.parse(o.at)[0];(W[p]=W[p]||[]).push(o.c+' '+o.w+' '+o.at);}}
  for(const p in W)console.log(`  note no way found on foot to ${p} (${W[p].length} spots; a bridge or a gate the story opens?): ${W[p].slice(0,3).join(', ')}`);
  if(later.length)console.log(`  note not there on the title screen (a thing the player makes, or a room that comes with the train): ${later.length}: ${later.slice(0,6).join(', ')}`);
  console.log(O.length+' spots',errs.length?JSON.stringify(errs):'');await b.close();console.log(bad?`FAIL: ${bad}`:'OK');process.exit(bad?1:0);})();
