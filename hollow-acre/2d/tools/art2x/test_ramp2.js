/* The player sheet v2's ramp (wardrobe378.js rampV2, wdRamp2, wdKeys2): the game and hd_index.py (ramp2, keys2, kind2, which pl2x.py
   keys the v2 layers with) must give the same numbers. Opens a readable build at the title, with and without ?hd=1, and checks:
   - wdRamp2 equals hd_index.ramp2 for every slot base, shirt phase and swatch, as skin, hair and cloth;
   - the hair's ramp (hairV2, from batch 5 on): the six dyes as calibrated, every swatch's outline a dark of its own colour, the first
     v2 hair ramp (wdRamp2v1 = hd_index.ramp2_v1) kept as keys of the hair and the brow;
   - the default skin gives the r4e sample's own skin ramp (style2x.py S2 skin; the outline within a unit);
   - wdKeys2 equals hd_index.keys2 for every slot that has a v2 kind (the eye keeps today's ramp);
   - each v2 key is one slot's and one step's: no colour with two steps in a slot, no v2 step another slot's colour (the skin and
     shin outlines excepted: one colour, the skin mapped last);
   - no page errors.
   Usage: node test_ramp2.js <url of the build>      PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium}=require('playwright');const path=require('path');const {execFileSync}=require('child_process');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html',HERE=__dirname;
let fails=0;const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info):''));};
const py=(code,...args)=>JSON.parse(execFileSync('python3',['-c','import sys,json;sys.path.insert(0,sys.argv[1]);import hd_index as H\n'+code,HERE,...args]).toString());
const HX=`const hx=x=>'#'+x.map(v=>v.toString(16).padStart(2,'0')).join('');`;
(async()=>{const b=await chromium.launch();
  for(const q of ['','hd=1']){const tag=q?' (?hd=1)':' (no flag)';
    const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});
    await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
    const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
    await pg.goto(url+(q?(url.includes('?')?'&':'?')+q:''),{timeout:120000});
    await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
    const ev=c=>pg.evaluate(c=>__game.ev(c),c);
    // every slot base, shirt phase and swatch, as each kind
    const cols=JSON.parse(await ev(`JSON.stringify([...new Set([...Object.values(WD_BASE),...SHIRT_BASES,...['skin','hair','shirt','pants','shoes','extra','hatColor','eye'].flatMap(k=>LOOK_OPTS[k]||[]),'#000000','#ffffff'].map(c=>c.toLowerCase()))])`));
    const exp=py(`cols=json.loads(sys.argv[2]);print(json.dumps({c+'|'+k:['#%02x%02x%02x'%tuple(x) for x in H.ramp2(tuple(int(c[i:i+2],16) for i in (1,3,5)),k)] for c in cols for k in ('skin','hair','cloth')}))`,JSON.stringify(cols));
    let r=JSON.parse(await ev(`(()=>{${HX}return JSON.stringify(Object.fromEntries(${JSON.stringify(Object.keys(exp))}.map(k=>{const [c,kind]=k.split('|');return [k,wdRamp2(c,kind).map(hx)];})));})()`));
    let bad=Object.keys(exp).filter(k=>JSON.stringify(exp[k])!==JSON.stringify(r[k]));
    ok('wdRamp2 and hd_index.ramp2 agree on every slot base and swatch ('+Object.keys(exp).length+' ramps)'+tag,bad.length===0,bad.slice(0,3).map(k=>[k,exp[k],r[k]]));
    // the hair's ramp (PIPELINE 10.6c, after batch 5 round 1: hairV2 = hd_index._hair2): Sun Haven's hair steps, a violet-dark deep step up to
    // a near-white cream shine, the outline a dark of the hair's own colour (L* .08-.14, not near-black #130a08); black's sheen cool (blue over
    // red), ginger's light calmer, a blonde's darks a warm brown; the six dyes as calibrated
    const hx6=a=>a.map(c=>'#'+c.map(v=>v.toString(16).padStart(2,'0')).join(''));
    const NOW={'#14100e':hx6([[27,23,18],[29,27,33],[39,37,42],[54,50,49],[74,81,86],[121,131,139]]),'#c85a24':hx6([[46,26,2],[114,22,30],[165,62,43],[200,90,36],[201,124,66],[255,192,137]]),
      '#6a4224':hx6([[43,28,0],[62,28,22],[89,50,33],[106,66,36],[131,94,53],[217,179,131]]),'#d8c27a':hx6([[40,29,0],[114,81,47],[177,145,94],[216,194,122],[248,210,134],[255,235,201]]),
      '#9a9aa0':hx6([[34,30,25],[73,70,77],[121,119,124],[154,154,160],[177,173,167],[221,217,210]]),'#5a2a5a':hx6([[44,16,33],[36,27,60],[64,39,80],[92,44,92],[134,66,115],[211,133,178]])};
    // the first v2 hair ramp (wdRamp2v1, the HSV steps), which every hair, beard and brow sheet drawn before batch 5 is keyed in
    const OLD={'#6a4224':hx6([[19,10,8],[48,27,17],[75,44,26],[106,66,36],[144,96,50],[193,143,81]]),'#66472a':null};
    const HR=JSON.parse(await ev(`(()=>{${HX}return JSON.stringify(Object.fromEntries(${JSON.stringify(Object.keys(NOW))}.map(c=>[c,wdRamp2(c,'hair').map(hx)])));})()`));
    const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),sat=h=>{const c=rgb(h);return (Math.max(...c)-Math.min(...c))/Math.max(...c);};
    const moved=Object.keys(NOW).filter(c=>JSON.stringify(HR[c])!==JSON.stringify(NOW[c]));
    ok('the six dyes\' hair ramps as calibrated (black, ginger, the default brown, blonde, grey, plum)'+tag,moved.length===0,moved.map(c=>[c,HR[c],NOW[c]]));
    // every hair swatch: the outline at L* 8-14 in the hair's own hue (within 40 degrees of the base's when it has colour), the deep step's
    // hue turned toward violet (Lab 305) from the base's, the shine over at least .35 of the headroom above the base
    const sw=JSON.parse(await ev(`JSON.stringify([...new Set([...LOOK_OPTS.hair,WD_BASE.brow].map(c=>c.toLowerCase()))])`));
    const lc=JSON.parse(await ev(`JSON.stringify(Object.fromEntries(${JSON.stringify(sw)}.map(c=>[c,wdRamp2(c,'hair').map(x=>wdLch(x))])))`));
    const dh=(a,b)=>Math.abs(((a-b+540)%360)-180);
    const badO=sw.filter(c=>{const [o,d,,b,,hl]=lc[c];return o[0]<7.9||o[0]>14||(b[1]>=8&&dh(o[2],b[2])>40)||(b[1]>=8&&dh(d[2],305)>=dh(b[2],305))||hl[0]<b[0]+.35*(100-b[0]);});
    ok('every hair swatch: the outline a dark of its own colour (L* 8-14), the deep step toward violet, a near-white shine ('+sw.length+' swatches)'+tag,badO.length===0,
      badO.map(c=>[c,lc[c].map(x=>x.map(v=>Math.round(v)))]));
    const bk=HR['#14100e'],gi=HR['#c85a24'];
    ok('black hair\'s light and highlight are cool (blue over red)'+tag,rgb(bk[4])[2]>rgb(bk[4])[0]&&rgb(bk[5])[2]>rgb(bk[5])[0],bk);
    ok('ginger\'s light and highlight are calm (saturation under .70 and .65)'+tag,sat(gi[4])<.7&&sat(gi[5])<.65,[gi,sat(gi[4]).toFixed(2),sat(gi[5]).toFixed(2)]);
    // a blonde's dark steps a warm brown, not olive (hue under 40); its first dark step (the long styles' lower lengths) light (b2 r2: an ombre)
    const hue=h=>{const [r,g,b]=rgb(h).map(v=>v/255),mx=Math.max(r,g,b),mn=Math.min(r,g,b),d=mx-mn;if(!d)return 0;let x=mx===r?((g-b)/d)%6:mx===g?(b-r)/d+2:(r-g)/d+4;x*=60;return x<0?x+360:x;};
    const bl=HR['#d8c27a'],val=h=>Math.max(...rgb(h))/255;
    ok('blonde hair\'s dark steps are a warm brown (hue under 40), its first dark step light (value .64 or more), its deep step under .45'+tag,[1,2].every(i=>hue(bl[i])<40)&&
      val(bl[2])>=.64&&val(bl[1])<.45,[bl,val(bl[2]).toFixed(3),val(bl[1]).toFixed(3)]);
    // the first v2 hair ramp kept as keys: wdRamp2v1 = hd_index.ramp2_v1 on every swatch, the default's as it was, and its six in the hair's
    // and the brow's wdKeys2 with their steps (so the sheets drawn in them recolour to the new ramp with no re-render)
    const ev1=py(`cols=json.loads(sys.argv[2]);print(json.dumps({c:['#%02x%02x%02x'%tuple(x) for x in H.ramp2_v1(tuple(int(c[i:i+2],16) for i in (1,3,5)),'hair')] for c in cols}))`,JSON.stringify(sw));
    const r1=JSON.parse(await ev(`(()=>{${HX}return JSON.stringify(Object.fromEntries(${JSON.stringify(sw)}.map(c=>[c,wdRamp2v1(c,'hair').map(hx)])));})()`));
    const bad1=sw.filter(c=>JSON.stringify(ev1[c])!==JSON.stringify(r1[c]));
    ok('the first v2 hair ramp (wdRamp2v1) agrees with hd_index.ramp2_v1, the default\'s as it was'+tag,bad1.length===0&&JSON.stringify(r1['#6a4224'])===JSON.stringify(OLD['#6a4224']),
      bad1.slice(0,3).map(c=>[c,ev1[c],r1[c]]).concat([r1['#6a4224']]));
    const kk=JSON.parse(await ev(`(()=>{const o={};for(const b of [LOOK_BASE.hair,WD_BASE.brow]){const K=new Map(wdKeys2(b,'hair'));o[b]=wdRamp2v1(b,'hair').map((c,i)=>K.get(wdKey(c))===i);}return JSON.stringify(o);})()`));
    ok('the first v2 hair ramp\'s six are keys of the hair and the brow, each at its own step'+tag,Object.values(kk).every(a=>a.every(Boolean)),kk);
    const S2=['#2a0e0c','#9c4838','#ca6e56','#eea078','#fac49a','#ffdcb8'];r=JSON.parse(await ev(`(()=>{${HX}return JSON.stringify(wdRamp2('#e8b48c','skin').map(hx));})()`));
    ok('the default skin gives the r4e sample\'s skin ramp (the outline within a unit)'+tag,JSON.stringify(r.slice(1))===JSON.stringify(S2.slice(1))&&r[0]==='#2b0e0c',r);
    // each slot's v2 keys: the same pairs in the game as in hd_index (what pl2x.py draws the v2 layers in)
    const ek=py(`print(json.dumps({n:[['#%02x%02x%02x'%tuple(c),i] for c,i in H.keys2(tuple(int(h[i:i+2],16) for i in (0,2,4)),H.kind2(n))] for n,h in H._slots() if H.kind2(n)}))`);
    const kinds=py(`print(json.dumps({n:['#'+h.lower(),H.kind2(n)] for n,h in H._slots() if H.kind2(n)}))`);
    r=JSON.parse(await ev(`(()=>{const K=${JSON.stringify(kinds)};return JSON.stringify(Object.fromEntries(Object.entries(K).map(([n,[b,k]])=>[n,wdKeys2(b,k).map(([c,i])=>['#'+c.toString(16).padStart(6,'0'),i])])));})()`));
    bad=Object.keys(ek).filter(n=>JSON.stringify(ek[n])!==JSON.stringify(r[n]));
    ok('wdKeys2 and hd_index.keys2 agree on every slot with a v2 kind ('+Object.keys(ek).length+' slots)'+tag,bad.length===0&&Object.keys(ek).length>10,bad.slice(0,2).map(n=>[n,ek[n],r[n]]));
    // a v2 key is one slot's and one step's: within a slot no colour has two steps (its base is the same step in both ramps), and no v2
    // step is another slot's colour, today's or v2 (but the skin and shin outlines, one colour: the skin is mapped last and wins)
    const clash=py(`S=[(n,tuple(int(h[i:i+2],16) for i in (0,2,4))) for n,h in H._slots()];hx=lambda c:'#%02x%02x%02x'%c;out=[];own={}
for n,c in S:
  k=H.kind2(n);R=H.ramp(c)
  for x in set(R)|{H.outline(x) for x in R}: own.setdefault(x,set()).add((n,'1x'))
  if k:
    d={}
    for x,i in H.keys2(c,k): d.setdefault(x,set()).add(i)
    out+=[[n,hx(x),sorted(s)] for x,s in d.items() if len(s)>1]
    for x in H.ramp2(c,k)+(H.ramp2_v1(c,k) if k=='hair' else []): own.setdefault(x,set()).add((n,'v2'))
for x,o in own.items():
  ns=sorted({a for a,_ in o})
  if len(ns)>1 and any(t=='v2' for _,t in o) and ns!=['shin','skin']: out.append([hx(x),sorted(o)])
print(json.dumps(out))`);
    ok('each v2 key is one slot\'s and one step\'s (only the skin and shin share an outline)'+tag,clash.length===0,clash);
    // the v2 grades (toolfx.js METAL_V2: the v2 tool sheets' and the 2x icons' metal) are icons2x.py's GRADES_V2, which drew the icons
    const gv=JSON.parse(execFileSync('python3',['-c',`import ast,sys,json
t=ast.parse(open(sys.argv[1]).read())
v=[n.value for n in t.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='GRADES_V2'][0]
print(json.dumps({g:{k:list(c) for k,c in zip('sbmlep',r)} for g,r in ast.literal_eval(v).items()}))`,path.join(HERE,'icons2x.py')]).toString());
    r=JSON.parse(await ev(`JSON.stringify(METAL_V2)`));
    ok('METAL_V2 (toolfx.js) and icons2x.GRADES_V2 agree ('+Object.keys(gv).length+' grades)'+tag,JSON.stringify(r)===JSON.stringify(gv),[r,gv]);
    ok('no page errors'+tag,errs.length===0,errs);
    await ctx.close();}
  await b.close();console.log(fails?'FAILED '+fails:'ALL PASS');process.exit(fails?1:0);})().catch(e=>{console.error(e);process.exit(1);});
