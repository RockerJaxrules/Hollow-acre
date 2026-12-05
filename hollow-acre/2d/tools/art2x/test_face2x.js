/* The 2x player's per-body layers, face items and fear face (flag on). Opens a readable build with ?hd=1 and checks:
   - a layer's female sheet (<name>_f, here a hair sheet and the hoe's fists made for the test) is used for the Female body and the
     plain one (or the 1x art doubled) for the Male body;
   - brows and lipstick land on the 2x face of both bodies in every facing and clip that shows the face (every row of the walking
     sheet and the five tool sheets): brows in the band above the eyes, lips on the mouth;
   - the 2x fear face (a placeholder) changes the adult face at every fear tier, on both bodies, with no page errors.
   Usage: node test_face2x.js <url of the build> [outdir for pictures]       PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html',OUT=process.argv[3]||null;if(OUT)fs.mkdirSync(OUT,{recursive:true});
let fails=0;const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info):''));};
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
  await pg.goto(url+(url.includes('?')?'&':'?')+'hd=1',{timeout:120000});
  await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  await pg.click('#begin');await pg.waitForTimeout(700);await pg.click('#cGo');await pg.waitForTimeout(900);await pg.evaluate(()=>{try{__game.skip();}catch(e){}});
  await pg.waitForFunction(()=>__game.ev('!!(HD.spr.farmer&&HD.spr.pl_base&&HD.spr.pl_base_f&&HD.spr.pl_toolf_hoe)'),null,{timeout:30000}).catch(()=>{});
  const ev=c=>pg.evaluate(c=>__game.ev(c),c);
  // ---- a female sheet for any layer, with the plain one (or the 1x art doubled) for the male body
  let r=await ev(`(()=>{const MK='#0a8f3c',mk=(n,from)=>{const c=document.createElement('canvas');if(from){const h=HD.spr[from],im=HD.img[h.src];c.width=im.width;c.height=im.height;c.getContext('2d').drawImage(im,0,0);HD.spr[n]=Object.assign({},h,{src:'t:'+n});}
      else{const m=SPR[n.slice(0,-2)],im=IMG[m.src];c.width=im.width*2;c.height=im.height*2;const g=c.getContext('2d');g.imageSmoothingEnabled=false;g.drawImage(im,0,0,c.width,c.height);const rows=[...Array(29).keys()],rm={};rows.forEach(r=>rm[r]=r);HD.spr[n]={src:'t:'+n,fw:96,fh:128,rows,row0:0,rowmap:rm};}
      const g=c.getContext('2d');g.fillStyle=MK;const h=HD.spr[n];for(const r of h.rows)for(let f=0;f<9;f++)g.fillRect(f*96+2,(r-h.row0)*128+2,4,4);HD.img['t:'+n]=c;};
    mk('pl_hair_short_f');mk('pl_toolf_hoe_f','pl_toolf_hoe');
    const count=c=>{if(!c)return -1;const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let i=0;i<d.length;i+=4)if(d[i+3]===255&&d[i]===10&&d[i+1]===143&&d[i+2]===60)n++;return n;};
    const out={};for(const b of ['f','m']){S.look.body=b;applyLook();out[b]={hair:count(HD.img['hd:farmer']),fist:count(HD.fist.farmer_hoe&&HD.fist.farmer_hoe.c)};}
    delete HD.spr.pl_hair_short_f;delete HD.spr.pl_toolf_hoe_f;S.look.body='m';applyLook();return out;})()`);
  ok('a layer\'s _f sheet is drawn for Female, the plain sheet for Male (hair)',r.f.hair>0&&r.m.hair===0,r);
  ok('the fists\' _f sheet (pl_toolf_hoe_f) is drawn for Female, pl_toolf_hoe for Male',r.f.fist>0&&r.m.fist===0,r);
  // ---- face items on every frame that shows the face, both bodies, the walking sheet and the five tool sheets
  r=await ev(`(()=>{const bald=WD.reg.find(e=>e.pos==='hair'&&!e.layer),lip=WD.reg.find(e=>e.pos==='lips'&&e.id),w=S.look.w,keep=JSON.stringify(w);w.it.hair=bald.id;
    const res={checked:0,bad:[],lips:lip&&lip.id};
    const sheets=t=>{const h=HD.spr['farmer'+t],c=HD.img['hd:farmer'+t];return c?c.getContext('2d').getImageData(0,0,c.width,c.height):null;};
    for(const bd of ['m','f']){S.look.body=bd;for(const t of ['','_hoe','_can','_pick','_axe','_rod']){
      delete w.it.brows;delete w.it.lips;applyLook([t]);const A0=sheets(t);w.it.brows='arched';if(lip)w.it.lips=lip.id;applyLook([t]);const A1=sheets(t);delete w.it.brows;delete w.it.lips;
      if(!A0||!A1)continue;const h=HD.spr['farmer'+t],Wd=A0.width,base=wdLayers(w,t).find(L=>L.kind==='base');
      for(const row of h.rows){const dir=WD_ROWDIR[row];if(!dir||dir==='N'||row===20)continue;   /* (hurt: the forearms come up over the face) */const F=wdFace2(base,t,row);
        for(let col=0;col<9;col++){const A=wdAnchor(t,row,col);if(!A||(A[2]&6))continue;const Fc=F[col];if(!Fc||!Fc.e2)continue;const e=Fc.e2,m=Fc.m2,y0=h.rowmap[row]*128;
          let brow=0,lips=0,stray=[];for(let y=0;y<128;y++)for(let x=0;x<96;x++){const i=((y0+y)*Wd+col*96+x)*4;if(A0.data[i]===A1.data[i]&&A0.data[i+1]===A1.data[i+1]&&A0.data[i+2]===A1.data[i+2])continue;
            if(y<e.y0-1){if(y>=e.y0-11&&x>=e.x0-5&&x<=e.x1+5)brow++;else stray.push([x,y]);}
            else if(y>e.y1){if(m?(Math.abs(y-m.y)<=2.5&&x>=m.x0-3&&x<=m.x1+3):(y>=e.y1+2&&y<=e.y1+16))lips++;else stray.push([x,y]);}
            else stray.push([x,y]);}
          res.checked++;if(!brow||(lip&&!lips)||stray.length)res.bad.push([bd,t||'walk',row,col,dir,{brow,lips,stray:stray.length,eyeTop:e.y0,mouth:m&&m.y,at:stray.slice(0,3)}]);}}}}
    Object.assign(w,JSON.parse(keep));S.look.body='m';applyLook();return res;})()`);
  ok(`brows and lipstick land on the 2x face in every facing and clip, both bodies (${r.checked} frames)`,r.checked>200&&r.bad.length===0,{bad:r.bad.length,first:r.bad.slice(0,4),lips:r.lips});
  // ---- the fear face at 2x, every tier, both bodies
  r=await ev(`(()=>{const bald=WD.reg.find(e=>e.pos==='hair'&&!e.layer),w=S.look.w,keep=JSON.stringify(w);w.it.hair=bald.id;const out={},pics={};
    for(const bd of ['m','f']){S.look.body=bd;applyLook();FEAR.cache2=new Map();out[bd]=[];
      const fr=document.createElement('canvas');fr.width=96*5;fr.height=128*2;const g=fr.getContext('2d');const h=HD.spr.farmer,im=HD.img[h.src];
      for(let t=0;t<=4;t++){const st={tier:t,glance:0,tear:t>=4,sweat:t===3};const c=t?fearSprFace2('farmer',10,0,'S',st):null;out[bd].push(c?c.width*c.height:0);
        g.drawImage(im,0,h.rowmap[10]*128,96,128,t*96,0,96,128);if(c)g.drawImage(c,t*96+c.x0,c.y0);
        const c2=t?fearSprFace2('farmer',9,0,'W',st):null;g.drawImage(im,0,h.rowmap[9]*128,96,128,t*96,128,96,128);if(c2)g.drawImage(c2,t*96+c2.x0,128+c2.y0);}
      pics[bd]=fr.toDataURL();}
    Object.assign(w,JSON.parse(keep));S.look.body='m';applyLook();return {out,pics};})()`);
  ok('the 2x fear face (placeholder) paints at tiers 1-4 on both bodies',['m','f'].every(b=>r.out[b][0]===0&&r.out[b].slice(1).every(v=>v>0)),r.out);
  if(OUT)for(const [k,v] of Object.entries(r.pics))fs.writeFileSync(path.join(OUT,`fear2x_${k}.png`),Buffer.from(v.split(',')[1],'base64'));
  // in play: terrified at night, a few seconds, nothing thrown
  await ev(`__fear.set(95);S.hour=23;1`);await pg.waitForTimeout(2500);await ev(`__fear.set(0);S.hour=11;1`);await pg.waitForTimeout(500);
  ok('no page errors',errs.length===0,errs.slice(0,3));
  await b.close();console.log(fails?`${fails} FAILED`:'ALL PASS');process.exit(fails?1:0);})();
