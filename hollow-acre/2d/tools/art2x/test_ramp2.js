/* The player sheet v2's ramp (wardrobe378.js rampV2, wdRamp2, wdKeys2): the game and hd_index.py (ramp2, keys2, kind2, which pl2x.py
   keys the v2 layers with) must give the same numbers. Opens a readable build at the title, with and without ?hd=1, and checks:
   - wdRamp2 equals hd_index.ramp2 for every slot base, shirt phase and swatch, as skin, hair and cloth;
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
    for x in H.ramp2(c,k): own.setdefault(x,set()).add((n,'v2'))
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
