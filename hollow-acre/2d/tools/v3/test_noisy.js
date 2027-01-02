// A browser that guards against fingerprinting (Safari, Brave, Firefox's private windows) hands a canvas's pixels back a little changed, a few in
// every picture. The clothes are dyed by exact colour, so those pixels kept their own colour: light specks all over the black funeral clothes
// (the owner's photo, Dec 27). This page has such a browser's noise, with a switch. Every garment and every hair of a body, dyed the funeral's
// black, is composed twice, as an ordinary browser gives it and with the noise, and must come out the same, pixel for pixel, standing, walking
// and with every tool in hand.
//   node tools/v3/test_noisy.js <page url> [m|f] [1/2|2/2|rest]      (half of the garments each: two runs side by side; rest: only the other pictures,
//                                                                    the townspeople in black, the field's soil, plants out of season)
const {chromium}=require('playwright');
const url=process.argv[2]||'http://127.0.0.1:8123/test2d.html',bd=process.argv[3]==='f'?'f':'m',rest=process.argv[4]==='rest',[pt,of]=(rest?'1/1':process.argv[4]||'1/1').split('/').map(Number);
const noise=()=>{const P=CanvasRenderingContext2D.prototype,g=P.getImageData;let n=0;window.__noise=true;
  P.getImageData=function(){const d=g.apply(this,arguments);if(!window.__noise)return d;const D=d.data;let q=Math.imul(++n,0x9E3779B1);for(let i=0;i<D.length;i+=4){q=(q+0x6D2B79F5)|0;let r=Math.imul(q^q>>>15,1|q);r=r+Math.imul(r^r>>>7,61|r)^r;r=(r^r>>>14)>>>0;
    if(D[i+3]&&r%100<4){const c=(r>>>8)%3;D[i+c]+=((r>>>12)&1)?1:-1;}}return d;};};
(async()=>{const t0=Date.now(),b=await chromium.launch();let bad=0;const say=(ok,s)=>{console.log((ok?'ok   ':'FAIL ')+s);if(!ok)bad++;};
  const c=await b.newContext({viewport:{width:640,height:400}});await c.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json|\.(ogg|mp3|m4a)/,r=>r.abort());
  const p=await c.newPage();p.setDefaultTimeout(240000);await p.addInitScript(noise);
  await p.goto(url+(url.includes('?')?'&':'?')+'v3=1&sh=1',{waitUntil:'domcontentloaded',timeout:240000});
  await p.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:240000});const t1=Date.now();
  const r=await p.evaluate(async([bd,pt,of,rest])=>{const ev=s=>__game.ev(s),wait=async(f,ms)=>{const t=performance.now();while(!f()&&performance.now()-t<ms)await new Promise(r=>setTimeout(r,40));return !!f();};
    if(!await wait(()=>ev('!!SH.idx'),60000))return {err:'the list of the new sheets never came'};
    const px=ev("typeof PX!=='undefined'"),out={px,known:px&&ev('PX.noisy')===true,n:0,sheets:0,miss:[],wrong:[],bad:0};window.__noise=false;out.plain=px&&ev('PX.test()')===false;window.__noise=true;
    const all=JSON.parse(ev(`JSON.stringify(Object.keys(SH.spr).filter(k=>/^pl_(top|bottom|outer|shoes|hair)_.*_${bd}$/.test(k)&&!/_(axe|can|hoe|pick|rod)_${bd}$/.test(k)))`)),L=rest?[]:all.filter((k,i)=>i%of===pt-1);
    out.L=L.length;const tools=['','_can','_hoe','_axe','_pick','_rod'];
    const comp=(t,r0,r1,on)=>{window.__noise=on;if(px)ev('(PX.noisy='+on+',1)');ev('(WD_RAWC.clear(),1)');const d=ev(`(()=>{const d=new ImageData(WD_FW*9,WD_FH*${r1-r0});SH.cur=window.__P;try{SH.base.wdComposeRows(window.__W,'${t}',${r0},${r1},d.data,null,{x0:0,w:WD_FW*9});}finally{SH.cur=null;}return d;})()`).data;return d;};
    // each garment (and each hair) with the rest of the body's first look; the next two garments' sheets are sent for ahead,
    // and one that was let go meanwhile (nobody read it for 3 s) is asked for again, as the game does
    const put=k=>{const [,slot,id]=k.match(new RegExp('^pl_([a-z]+)_(.+)_'+bd+'$'));if(px)ev('(PX.noisy=true,1)');window.__noise=true;
      ev(`(()=>{const l=shSampleLook('${bd}');l.body='${bd}';l.it=Object.assign({},l.it,{${slot}:${JSON.stringify(id)}});l.c=Object.assign({},l.c,ST3_INK,{hair:'#3a2a6a'});l.pat={};window.__W=l;window.__P=shPlan(l);if(window.__P)shFetch(window.__P.srcs);return 1;})()`);};
    for(let i=0;i<L.length;i++){const k=L[i];for(const j of [i+2,i+1])if(L[j])put(L[j]);put(k);
      if(!ev('!!window.__P')){out.miss.push(k);continue;}
      if(!await wait(()=>ev('shReady(window.__P)||(SH.pend||shFetch(window.__P.srcs),false)'),60000)){out.miss.push(k+' (sheets never came)');continue;}
      for(const t of tools){const r0=t?12:0,r1=t?16:12,a=comp(t,r0,r1,false),q=comp(t,r0,r1,true);let n=0;for(let i=0;i<a.length;i+=4){if(a[i+3])out.n++;if(a[i]!==q[i]||a[i+1]!==q[i+1]||a[i+2]!==q[i+2]||a[i+3]!==q[i+3])n++;}out.sheets++;if(n){out.bad+=n;out.wrong.push(k+' '+(t||'plain')+' '+n);}}}
    window.__noise=false;return out;},[bd,pt,of,rest]);
  // the other pictures whose colours are matched one by one: the townspeople's mourning, the soil, a plant in winter and spring
  const q=pt!==of?null:await p.evaluate(async()=>{const ev=s=>__game.ev(s),px=ev("typeof PX!=='undefined'"),out={n:0,wrong:[]},pix=c=>{window.__noise=false;const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;return d;};
    const twice=(name,run)=>{const r=[false,true].map(on=>{window.__noise=on;if(px)ev('(PX.noisy='+on+',1)');const v=run();return v&&v.getContext?pix(v):v;});window.__noise=false;if(!r[0]||!r[1])return;out.n++;let n=0;for(let i=0;i<r[0].length;i++)if(r[0][i]!==r[1][i])n++;if(n)out.wrong.push(name+' '+n);};
    const who=ev("Object.entries(SPR).filter(([k,m])=>m&&m.fw===48&&m.clips&&m.clips.walk&&m.clips.walk.S&&m.clips.walk.N&&(m.clips.idle||m.clips.walk).S&&!/^farmer|^pl_/.test(k)&&IMG[m.src]&&IMG[m.src].width).map(e=>e[0])");
    for(const s of who)twice(s+' in black',()=>ev(`(()=>{if(typeof cut3Skin!=='function')return null;CUT3.skins.clear();const k=cut3Skin('${s}','black');CUT3.skins.clear();return k&&k.c;})()`));
    for(const k of ['soil_mask','soil_shade','soil_wet_mask','tex_soil_dry'])twice(k,()=>ev(`(()=>{if(typeof val3SoilData!=='function')return null;V3SOIL.d=null;const d=val3SoilData();V3SOIL.d=null;return d&&d['${k}'].o;})()`));
    for(const [sea,k] of [['spring','v3p_maple_gold_a'],['summer','v3p_maple_gold_a'],['spring','v3p_apple_gold_a'],['summer','v3p_bush_gold_a']])twice(k+' in '+sea,()=>ev(`(()=>{if(typeof p3wear!=='function'||!SPR['${k}'])return null;const s0=P3.sea,f=P3.fall['${k}'],m=SPR['${k}'];P3.sea='${sea}';delete IMG['mem:p3_${k}'];try{p3wear('${k}');return IMG['mem:p3_${k}']||null;}finally{P3.sea=s0;SPR['${k}']=m;if(f)P3.fall['${k}']=f;else delete P3.fall['${k}'];}})()`));
    return out;}).catch(e=>({n:0,wrong:[String(e).slice(0,200)]}));
  await b.close();if(r.err){console.log('FAIL '+r.err);process.exit(1);}
  say(r.px&&r.plain,'an ordinary browser is known as one (the canvas is read there as ever)');say(r.known,'a browser that changes pixels is noticed');
  if(!rest)say(!r.miss.length&&r.L>0,`every garment and hair of ${bd} came (${r.L}, part ${pt} of ${of})`+(r.miss.length?': not '+r.miss.slice(0,6).join(', '):''));
  if(!rest)say(!r.wrong.length&&r.n>0,`dyed black they are the same in both (${r.sheets} sheets, ${r.n} pixels)`+(r.wrong.length?`: ${r.bad} pixels wrong in ${r.wrong.length}, ${r.wrong.slice(0,5).join('; ')}`:''));
  if(q)say(!q.wrong.length&&q.n>12,`mourning, soil and plants out of season are the same in both (${q.n} pictures)`+(q.wrong.length?': '+q.wrong.slice(0,6).join('; '):''));const N=(q?5:4)-(rest?2:0);
  console.log(`${N-bad}/${N} passed (page ${Math.round((t1-t0)/1000)} s, looks ${Math.round((Date.now()-t1)/1000)} s)`);process.exit(bad?1:0);})().catch(e=>{console.log('FAIL '+String(e).slice(0,300));process.exit(1);});
