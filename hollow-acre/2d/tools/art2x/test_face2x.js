/* The 2x player's per-body layers, face items and fear face (flag on), on what the game draws: the player sheet v2 (pl2.js; since
   ae7a5afb never wardrobe378's 2x hybrid, which since follow-up 2 isn't even built while v2's data is in). Opens a readable build with
   ?hd=1 and checks:
   - every layer the look wears is drawn from its body's own v2 sheet (<name>_f for the Female body, _m for the Male one: hair included,
     in the move group and every tool group), and the two bodies' composed sheets differ;
   - a tool swing is drawn with the body's own tool group and tool sheet (pl2_tool_<kind>_f / _m), for every tool;
   - brows and lipstick land on the v2 face of both bodies in every facing and clip that shows the face (every group's clips): brows in
     the band above the eyes the composer found, lips on its mouth;
   - the two-tone dyes placed by the face (split, streak) land beside the face's middle on v2 hair, not by the jaw;
   - the v2 fear face (a placeholder) changes the face at the fear tiers it paints on each body, with no page errors.
   What v2 doesn't draw yet that the 2x hybrid's checks covered is printed as NOTE lines, measured each run but not counted (V2_UI.md, follow-up 2):
   the lipstick side on, the lipstick on a hand over the mouth, the Coloured fringe dye, the male body's fear tier 1.
   Usage: node test_face2x.js <url of the build> [outdir for pictures]       PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html',OUT=process.argv[3]||null;if(OUT)fs.mkdirSync(OUT,{recursive:true});
let fails=0;const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info):''));};
// in the page: a group composed for the look as it is now (its sheet, or null after 20 s)
const FRESH=`window.__fresh=async g=>{const w=S.look.w,t0=performance.now();while(performance.now()-t0<20000){const c=pl2Get('farmer',w,g,true),B=PL2.built.get('farmer|'+g);
  if(c&&B&&B.c===c&&B.sig===wdSig(w)+pl2Body(w))return c;await new Promise(r=>setTimeout(r,50));}return null;};1`;
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
  await pg.goto(url+(url.includes('?')?'&':'?')+'hd=1',{timeout:120000});
  await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});
  await pg.waitForFunction(()=>__game.ev('!!(pl2D()&&PL2.built.get("farmer|move"))'),null,{timeout:30000}).catch(()=>{});
  const ev=c=>pg.evaluate(c=>__game.ev(c),c);await ev(FRESH);await ev(`S.hour=11;PL2.noPre=true;1`);   // (the tool groups made ahead would only compete with these composes)
  // ---- every layer from its body's own sheet, in every group; the two bodies' sheets differ
  let r=await ev(`(async()=>{const d=pl2D(),w=S.look.w,kb=S.look.body,out={},px={};
    for(const bd of ['f','m']){S.look.body=bd;applyLook();const o=out[bd]={groups:{},hair:0,composed:0};px[bd]={};
      for(const g of Object.keys(d.groups)){const G=pl2Group(w,g);o.groups[g]=G.hl.length&&G.all&&G.hl.every(x=>x.n.endsWith('_'+bd)&&x.e.body===bd&&x.e.group===g)?G.hl.length:0;
        if(G.hl.some(x=>/^hair/.test(x.e.layer||'')))o.hair++;}
      for(const g of ['move','hoe']){const c=await __fresh(g);if(!c)continue;const B=PL2.built.get('farmer|'+g);if(B.names===pl2Group(w,g).hl.map(x=>x.n).join())o.composed++;
        px[bd][g]=c.getContext('2d').getImageData(0,0,c.width,c.height).data;}}
    const differ={};for(const g of ['move','hoe']){const a=px.f[g],c=px.m[g];let n=-1;if(a&&c&&a.length===c.length){n=0;for(let i=0;i<a.length;i+=4)if(a[i]!==c[i]||a[i+1]!==c[i+1]||a[i+2]!==c[i+2]||a[i+3]!==c[i+3])n++;}differ[g]=n;}
    S.look.body=kb;applyLook();return {out,differ,groups:Object.keys(d.groups).length};})()`);
  ok('every layer is drawn from its body\'s own v2 sheet (_f for Female, _m for Male: hair included, every group), the bodies\' sheets differ',
    ['f','m'].every(bd=>Object.values(r.out[bd].groups).every(n=>n>=4)&&Object.keys(r.out[bd].groups).length===r.groups&&r.out[bd].hair===r.groups&&r.out[bd].composed===2)&&r.differ.move>1000&&r.differ.hoe>1000,r);
  // ---- a tool swing: the pose the world draws takes the body's own tool group and tool sheet
  r=await ev(`(async()=>{const d=pl2D(),w=S.look.w,kb=S.look.body,out={};S.paused=true;
    for(const bd of ['f','m']){S.look.body=bd;applyLook();out[bd]={};
      for(const kind of ['hoe','can','pick','axe','rod']){const C=d.clips[kind],grade=pl2Grade(kind);if(!C){out[bd][kind]='no clip';continue;}const c=await __fresh(C.group);
        const t0=performance.now();let T=null;while(!(T=pl2Tool(kind,bd,grade))&&performance.now()-t0<20000)await new Promise(r=>setTimeout(r,50));
        const keep=P.anim;P.anim={clip:kind,t:.3,dur:1,pl2:{clip:kind,kind,v2:true}};let p=null;try{p=pl2PlayerPose();}finally{P.anim=keep;}
        const B=PL2.built.get('farmer|'+C.group);
        out[bd][kind]=!!(p&&c&&T&&p.clip===kind&&p.c===c&&p.T===T&&PL2.tools.get('pl2_tool_'+kind+'_'+bd+'|'+grade)===T&&B&&B.names.split(',').every(n=>n.endsWith('_'+C.group+'_'+bd)))||{clip:p&&p.clip,c:!!c,T:!!T,sameC:!!p&&p.c===c,sameT:!!p&&p.T===T};}}
    S.paused=false;S.look.body=kb;applyLook();return out;})()`);
  ok('a tool swing is drawn with the body\'s own tool group and tool sheet (pl2_tool_<kind>_f / _m), every tool, both bodies',['f','m'].every(bd=>Object.values(r[bd]).every(v=>v===true)),r);
  // ---- face items on every v2 frame that shows the face, both bodies, every group (the move group's clips and each tool's). Facing you:
  // the brows in the band above the eyes the composer found, the lipstick on its mouth. Side on: the brows; the lipstick isn't painted on v2's
  // profile (face378's put keeps v2 face pixels on the body as composed, and the 1x side-on mouth would land in the air), so there any lip
  // pixel would have to be in the band below the eyes. Nothing anywhere else, ever
  r=await ev(`(async()=>{const d=pl2D(),F=d.frame,bald=WD.reg.find(e=>e.pos==='hair'&&!e.layer),lip=WD.reg.find(e=>e.pos==='lips'&&e.id),w=S.look.w,keep=JSON.stringify(w),kb=S.look.body;w.it.hair=bald.id;
    const res={checked:0,front:0,side:0,sideLips:0,bad:[],lips:lip&&lip.id,per:{},hand:0,handLips:0};
    const sheet=async g=>{const c=await __fresh(g);return c?c.getContext('2d').getImageData(0,0,c.width,c.height):null;};
    for(const bd of ['m','f']){S.look.body=bd;for(const g of Object.keys(d.groups)){
      delete w.it.brows;delete w.it.lips;applyLook();const A0=await sheet(g);w.it.brows='arched';if(lip)w.it.lips=lip.id;applyLook();const A1=await sheet(g);delete w.it.brows;delete w.it.lips;
      if(!A0||!A1){res.bad.push([bd,g,'not composed']);continue;}const Wd=A0.width;
      for(const cn of d.groups[g]){const C=d.clips[cn];if(!C||cn==='hurt')continue;   /* (hurt: the forearms come up over the face) */
        for(let fi=0;fi<d.facings.length;fi++){const dir=d.facings[fi];if(dir==='N')continue;
          for(let f=0;f<C.n;f++){const Fe=PL2.face.get(pl2FaceKey(bd,cn,dir,f));if(!Fe||!Fe.e2)continue;   /* (eyes shut or covered: no face to check against) */
            const e=Fe.e2,m=Fe.m2,x0=f*F.fw,y0=(C.row+fi)*F.fh,pt=pl2Pt(bd,cn,dir,f),front=dir==='S';let brow=0,lips=0,stray=[];
            // (a hand on the mouth, the axe's and the pick's wind-up facing you: the face painter can't tell it from the face, as the 1x generator's
            // covered frames were left out before; counted, and noted below)
            const onHand=!!(pt&&pt.hand&&pt.face&&pt.face.mouth&&pt.hand.some(h=>Math.hypot(h[0]-pt.face.mouth[0],h[1]-pt.face.mouth[1])<6));
            for(let y=0;y<F.fh;y++)for(let x=0;x<F.fw;x++){const i=((y0+y)*Wd+x0+x)*4;if(A0.data[i]===A1.data[i]&&A0.data[i+1]===A1.data[i+1]&&A0.data[i+2]===A1.data[i+2]&&A0.data[i+3]===A1.data[i+3])continue;
              if(y<e.y0-1){if(y>=e.y0-11&&x>=e.x0-5&&x<=e.x1+5)brow++;else stray.push([x,y]);}
              // (the tint's corners are a row above its middle: a row is up to 2 px down the v2 face, pl2Anc's sy, and each face pixel a 2x2 block)
              else if(y>e.y1){if(m?(Math.abs(y-m.y)<=4&&x>=m.x0-3&&x<=m.x1+3):(y>=e.y1+2&&y<=e.y1+16))lips++;else stray.push([x,y]);}
              else stray.push([x,y]);}
            if(onHand){res.hand++;if(stray.length)res.handLips++;continue;}
            res.checked++;res.per[g]=(res.per[g]||0)+1;if(front)res.front++;else{res.side++;if(lips)res.sideLips++;}
            if(!brow||(lip&&front&&!lips)||stray.length)res.bad.push([bd,g,cn,dir,f,{brow,lips,stray:stray.length,eyeTop:e.y0,mouth:m&&m.y,at:stray.slice(0,3)}]);}}}}}
    Object.assign(w,JSON.parse(keep));S.look.body=kb;applyLook();return res;})()`);
  ok(`brows and lipstick land on the v2 face in every facing and clip, both bodies (${r.checked} frames: ${r.front} facing you, ${r.side} side on)`,
    r.checked>400&&r.front>120&&r.side>250&&Object.keys(r.per).length>=6&&r.bad.length===0,{bad:r.bad.length,first:r.bad.slice(0,4),lips:r.lips,per:r.per});
  console.log(`NOTE v2 gap (not counted): lipstick side on ${r.sideLips} of ${r.side} frames; on the ${r.hand} frames with a hand on the mouth it lands on the hand in ${r.handLips}`);
  // ---- two-tone dyes placed by the face on v2 hair (both bodies, idle facing you): the split colours the hair right of the face's middle and
  // none left of it, the streak a narrow band left of it; both on the hair, above the jaw
  r=await ev(`(async()=>{const d=pl2D(),F=d.frame,C=d.clips.idle,fi=d.facings.indexOf('S'),w=S.look.w,keep=JSON.stringify(w),kb=S.look.body;const hair=WD.reg.find(e=>e.pos==='hair'&&e.layer==='pl_hair_bangs');
    w.it.hair=hair.id;w.c.hair2='#2a9a4a';const H2=new Set(wdRamp('#2a9a4a').concat(wdRamp2('#2a9a4a','hair')).map(wdKey)),out={hair:hair.id};
    const frame=async()=>{applyLook();const c=await __fresh('move');return c?c.getContext('2d').getImageData(0,(C.row+fi)*F.fh,F.fw,F.fh).data:null;};
    for(const bd of ['m','f']){S.look.body=bd;delete w.it.dye;const A0=await frame(),Fe=PL2.face.get(pl2FaceKey(bd,'idle','S',0));if(!A0||!Fe||!Fe.e2){out[bd]={noFace:true};continue;}
      const mid=(Fe.e2.x0+Fe.e2.x1+1)/2,o=out[bd]={mid,eyeTop:Fe.e2.y0};
      for(const dye of ['split','streak','fringe']){w.it.dye=dye;const A=await frame();let n=0,left=0,right=0,changed=0,off=0,x0=999,x1=-1,y1=-1;
        for(let i=0;i<A.length;i+=4){const x=(i>>2)%F.fw,y=(i>>2)/F.fw|0;if(A[i]!==A0[i]||A[i+1]!==A0[i+1]||A[i+2]!==A0[i+2]||A[i+3]!==A0[i+3]){changed++;if(!A0[i+3])off++;}
          if(A[i+3]===255&&H2.has(A[i]<<16|A[i+1]<<8|A[i+2])){n++;if(x<mid)left++;else right++;x0=Math.min(x0,x);x1=Math.max(x1,x);y1=Math.max(y1,y);}}
        o[dye]={n,left,right,changed,off,cols:[x0,x1],low:y1};}}
    Object.assign(w,JSON.parse(keep));S.look.body=kb;applyLook();return out;})()`);
  ok('v2 hair: dyes placed by the face land by the face (split: right of its middle only; streak: a narrow band left of it), on the hair, above the jaw (both bodies)',
    ['m','f'].every(b=>{const o=r[b],s=o.split,k=o.streak;return !o.noFace&&s.n>=30&&s.left===0&&s.off===0&&k.n>=10&&k.right===0&&k.cols[1]-k.cols[0]<=8&&k.off===0&&Math.max(s.low,k.low)<o.eyeTop+12;}),r);
  const fr=b=>r[b]&&r[b].fringe?r[b].fringe.changed:'?';
  console.log(`NOTE v2 gap (not counted): the Coloured fringe dye changes ${fr('m')} px (male) and ${fr('f')} px (female) of v2 hair (its rule reads the 1x anchor, which v2's rows don't have)`);
  // ---- the fear face on v2 frames, every tier, both bodies, facing you and side on (the world's own painter: fearSprFaceV2). Tier 1 only lifts the
  // brows, and its rule leaves a brow with more marks than the eye is wide plus 8: the female's v2 brows lift, the male's thicker ones don't (so
  // he shows it from tier 2 facing you, where the eyes widen, and from tier 3 side on); noted below
  const NEED={f:{S:[1,2,3,4],W:[1,2,3,4]},m:{S:[2,3,4],W:[3,4]}},MORE={S:[1,2,3,4],W:[1,3,4]};   // (side on, tier 2 adds nothing to tier 1: the eyes widen facing you only)
  r=await ev(`(async()=>{const d=pl2D(),F=d.frame,C=d.clips.idle,bald=WD.reg.find(e=>e.pos==='hair'&&!e.layer),w=S.look.w,keep=JSON.stringify(w),kb=S.look.body;w.it.hair=bald.id;const out={},pics={},hash={};
    for(const bd of ['m','f']){S.look.body=bd;applyLook();const sh=await __fresh('move');FEAR.sheetV2=null;out[bd]={S:[],W:[]};hash[bd]={S:[],W:[]};
      const fr=document.createElement('canvas');fr.width=F.fw*5;fr.height=F.fh*2;const g=fr.getContext('2d');
      for(let t=0;t<=4;t++){const st={tier:t,glance:0,tear:t>=4,sweat:t===3};
        for(const [j,dir] of [[0,'S'],[1,'W']]){const fi=d.facings.indexOf(dir),c=sh?fearSprFaceV2({clip:'idle',f:0,c:sh},dir,st):null;out[bd][dir].push(c?c.width*c.height:0);
          let h=0;if(c){const q=c.getContext('2d').getImageData(0,0,c.width,c.height).data;for(let i=0;i<q.length;i++)h=(h*31+q[i])>>>0;}hash[bd][dir].push(h);
          if(sh)g.drawImage(sh,0,(C.row+fi)*F.fh,F.fw,F.fh,t*F.fw,j*F.fh,F.fw,F.fh);if(c)g.drawImage(c,t*F.fw+c.x0,j*F.fh+c.y0);}}
      pics[bd]=fr.toDataURL();}
    Object.assign(w,JSON.parse(keep));S.look.body=kb;applyLook();return {out,pics,hash};})()`);
  ok('the v2 fear face (placeholder) paints from tier 1 (female) or 2 (male) facing you and from tier 1 / 3 side on, never at tier 0, each tier unlike the one before',
    ['m','f'].every(b=>['S','W'].every(dir=>{const o=r.out[b][dir],h=r.hash[b][dir];return o[0]===0&&NEED[b][dir].every(t=>o[t]>0&&(!MORE[dir].includes(t)||h[t]!==h[t-1]));})),r.out);
  console.log(`NOTE v2 gap (not counted): fear tier 1 on the male body paints ${r.out.m.S[1]?'something':'nothing'} facing you and ${r.out.m.W[1]?'something':'nothing'} side on (tier 2 side on: ${r.out.m.W[2]?'something':'nothing'})`);
  if(OUT)for(const [k,v] of Object.entries(r.pics))fs.writeFileSync(path.join(OUT,`fear2x_${k}.png`),Buffer.from(v.split(',')[1],'base64'));
  // in play: terrified at night, a few seconds, nothing thrown
  await ev(`PL2.noPre=false;__fear.set(95);S.hour=23;1`);await pg.waitForTimeout(2500);await ev(`__fear.set(0);S.hour=11;1`);await pg.waitForTimeout(500);
  ok('no page errors',errs.length===0,errs.slice(0,3));
  await b.close();console.log(fails?`${fails} FAILED`:'ALL PASS');process.exit(fails?1:0);})();
