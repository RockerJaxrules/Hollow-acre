/* The character maker and the wardrobe on the player sheet v2 (src/wardui2.js, tools/art2x/V2_UI.md). Opens a readable build and checks:
   - flag off: the module is not there; the figure is today's 48x64 canvas; every thumbnail keeps today's 1x crop and sizes itself as today;
   - flag on, composing: wardui2's frames are the world's own, pixel for pixel: for looks on both bodies (patterns, face items, a dye, a hat,
     the new tops and bottoms with tall boots) the idle facing you (one frame and the row), and the walk facing W, equal pl2Compose's sheet,
     composed whole and composed on the layers kept from a neighbour's compose (hairstyles, beards, hats over cut hair, dyes, tops, bottoms,
     shoes, glasses, patterns);
   - flag on, the maker: the figure is a 96x128 v2 canvas, never blank, and changes at once with the body and with an item; every tile on the
     Hair, Tops, Bottoms and Headwear tabs is drawn from v2 (its own crop, not today's), never blank, at a whole number of device pixels per
     v2 pixel; the crop top, the low-cut top and the tank top differ, and so do the mini skirt and the skirt, the short shorts and the shorts;
     choosing the low-cut top shows the "Low-cut neckline" row at once (W6), its two tiles differ on the female body, and the male body
     (where the option draws nothing) has no such row; the hairstyles and beards with no v2 art of their own (V2_PLAYER_QA B1) come out
     drawn (the engine's stand-ins), not blank;
   - a look v2 can't draw keeps today's thumbnail (a sheet that won't load);
   - the saved outfits and the photo maker draw from v2; no page errors.
   And it prints (no PASS/FAIL) the time to fill the Tops and Hair tabs with the CPU slowed 4x.
   Usage: node test_wardui2.js <url of the build> [outdir for pictures]       PASS/FAIL per check; exit code 1 on any FAIL. */
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const url=process.argv[2]||'http://localhost:8766/test2d_rel367.html',OUT=process.argv[3]||null;if(OUT)fs.mkdirSync(OUT,{recursive:true});
let fails=0;const ok=(name,c,info)=>{if(!c)fails++;console.log((c?'PASS ':'FAIL ')+name+(info!==undefined?'  '+JSON.stringify(info).slice(0,600):''));};
const FACE=path.join(__dirname,'..','photo','faces','t01.jpg');
const B1_HAIR=['undercut','quiff','pompadour','fauxhawk','receding','cornrows','bowl','sideshave','waist','lank','sidetail','lowtail','plait','locs','gibson'],B1_BEARD=['mutton','walrus','horseshoe','long','braided','scruffy'];
const open=async(b,q,o)=>{o=o||{};const ctx=await b.newContext({viewport:o.vp||{width:1280,height:720},deviceScaleFactor:o.dpr||1,isMobile:!!o.mobile,hasTouch:!!o.mobile});
  await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  await ctx.addInitScript(()=>{window.WebSocket=function(){return {readyState:0,send(){},close(){},addEventListener(){},removeEventListener(){}};};});
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.message).slice(0,200)));
  pg.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|net::ERR|favicon|fonts\.g|WebSocket/.test(m.text()))errs.push('console: '+m.text().slice(0,200));});
  await pg.goto(url+(q?(url.includes('?')?'&':'?')+q:''),{timeout:120000});
  await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:150000});
  const ev=c=>pg.evaluate(c=>__game.ev(c),c);
  await ev(`(()=>{const T=window.__t={};T.sleep=ms=>new Promise(r=>setTimeout(r,ms));T.raf=()=>new Promise(r=>requestAnimationFrame(()=>r()));
    T.vis=c=>{const P=document.getElementById('wdPanel').getBoundingClientRect(),r=c.getBoundingClientRect();return r.bottom>P.top&&r.top<P.bottom&&r.width>0;};
    T.tiles=async(t0,all,lim)=>{const sig=wduSig();let tv=null;const end=performance.now()+(lim||30000);while(performance.now()<end){const L=[...document.querySelectorAll('#wdPanel canvas[data-th]')];
        const V=L.filter(T.vis);if(tv==null&&V.every(c=>c.dataset.ok===sig))tv=performance.now()-t0;if(tv!=null&&(!all||L.every(c=>c.dataset.ok===sig)))return {vis:Math.round(tv),all:Math.round(performance.now()-t0),n:L.length};await T.raf();}
      return {timeout:true,left:[...document.querySelectorAll('#wdPanel canvas[data-th]')].filter(c=>c.dataset.ok!==sig).map(c=>c.dataset.th).slice(0,12)};};
    T.tab=async(id,all)=>{const b=document.querySelector('#cTabs button[data-tab="'+id+'"]');const t0=performance.now();if(!b.classList.contains('on'))b.click();return T.tiles(t0,all);};
    T.pick=async(pos,id)=>{const b=document.querySelector('#wdPanel .wdi[data-pos="'+pos+'"][data-id="'+id+'"]');if(!b)return false;b.click();await T.sleep(30);return true;};
    T.body=async bd=>{document.querySelector('.wdId button[data-bd="'+bd+'"]').click();await T.sleep(30);};
    T.px=c=>c.getContext('2d').getImageData(0,0,c.width,c.height).data;T.opaque=c=>{const d=T.px(c);let n=0;for(let i=3;i<d.length;i+=4)if(d[i])n++;return n;};
    T.diff=(a,b)=>{if(!a||!b||a.width!==b.width||a.height!==b.height)return -1;const x=T.px(a),y=T.px(b);let n=0;for(let i=0;i<x.length;i+=4)if(x[i]!==y[i]||x[i+1]!==y[i+1]||x[i+2]!==y[i+2]||x[i+3]!==y[i+3])n++;return n;};
    T.copy=c=>{const o=document.createElement('canvas');o.width=c.width;o.height=c.height;o.getContext('2d').drawImage(c,0,0);return o;};
    T.tile=(pos,id,sec)=>{const L=[...document.querySelectorAll('#wdPanel canvas[data-th="'+pos+':'+id+'"]')];return sec==null?L[0]:L.find(c=>{const s=c.closest('.wdSec');return s&&+s.dataset.si===sec;});};
    return 1;})()`);
  return {ctx,pg,errs,ev};};
(async()=>{const b=await chromium.launch();
  // ---- flag off: today's maker, untouched
  {const P=await open(b,'');await P.pg.click('#begin');await P.pg.waitForTimeout(700);
    const r=JSON.parse(await P.ev(`(async()=>{await __t.tiles(performance.now(),true);const out={mod:typeof window.__wu2,css:!!document.getElementById('wu2css'),pv:[$('cPrev').width,$('cPrev').height]};
      const bad=[];for(const tab of ['hair','tops','bottoms','head']){await __t.tab(tab,true);for(const c of document.querySelectorAll('#wdPanel canvas[data-th]')){const k=c.dataset.th.split(':')[0],cr=WDU_CROP[k==='pat'?'pat':k]||WDU_CROP.hair;
          const s=Math.max(1,Math.floor(Math.min(96/cr[2],80/cr[3])));if(c.width!==cr[2]||c.height!==cr[3]||c.dataset.wu2||c.style.width!==cr[2]*s+'px')bad.push(c.dataset.th);}}
      out.bad=bad.slice(0,8);out.nbad=bad.length;out.items=Object.fromEntries(['top','bottom'].map(p=>[p,(WD.cats[p]||[]).map(e=>e.id).filter(id=>/^(crop|lowcut|lowcut_cl|miniskirt|shortshorts)$/.test(id))]));return JSON.stringify(out);})()`));
    ok('flag off: wardui2 does not run (no module, no style sheet)',r.mod==='undefined'&&!r.css,r);
    ok('flag off: the figure is today\'s 48x64 canvas',r.pv[0]===48&&r.pv[1]===64,r.pv);
    ok('flag off: every thumbnail keeps today\'s 1x crop and its own inline size',r.nbad===0,r.bad);
    ok('flag off: the v2-only items are not offered',!r.items.top.length&&!r.items.bottom.length,r.items);
    ok('flag off: no page errors',P.errs.length===0,P.errs.slice(0,3));await P.ctx.close();}
  // ---- flag on
  const P=await open(b,'hd=1');const ev=P.ev;await P.pg.click('#begin');await P.pg.waitForTimeout(800);
  ok('flag on: wardui2 runs and v2 is on',await ev(`typeof window.__wu2==='object'&&!!pl2D()`));
  // composing: the frames equal pl2Compose's sheet, whole and on kept layers
  {const r=JSON.parse(await ev(`(async()=>{const d=pl2D(),bad=[];let n=0;const px=__t.px;
      const faceIds=Object.keys(WDF).slice(0,5).map(k=>k.split(':'));
      const base=[{},{pat:{top:'dots'}},{pat:{top:'stripes',bottom:'stripes'}},{it:Object.fromEntries(faceIds)},{it:{hat:'cowboy',glasses:'round'}},{it:{dye:'tips',hair:'long'}},{it:{top:'lowcut_cl',bottom:'miniskirt',shoes:'ridingboots'}}];
      const varies=[['hair',['short','afro','undercut']],['beard',['','full','mutton']],['top',['crop','lowcut','dress']],['hat',['','cowboy','hood']],['dye',['','tips']],['bottom',['miniskirt','shortshorts']],['shoes',['ridingboots','sneakers']],['glasses',['','round']],['pat:top',['','plaid','dots']]];
      for(const bd of ['m','f'])for(const B of base)for(const [vk,ids] of varies)for(const id of ids){const w=__wu2.w(S.look.w,bd);Object.assign(w.it,B.it||{});if(B.pat)w.pat=Object.assign({},B.pat);
        if(vk.startsWith('pat:')){if(id)w.pat.top=id;else delete w.pat.top;}else{if(id)w.it[vk]=id;else delete w.it[vk];const e=id&&wdItem(vk,id);if(e&&e.def)for(const k in e.def)w.c[k]=e.def[k];}
        if(!pl2Ok(w,'idle'))continue;const G=pl2Group(w,'move'),srcs=[...new Set(G.hl.map(x=>pl2Src(x.e)))];await hdNeed(srcs);const full=pl2Compose(w,'move',G.hl);if(!full)continue;const fg=full.getContext('2d');
        for(const [clip,dir,nn] of [['idle','S',1],['idle','S',4],['walk','W',8]]){if(nn===1&&(w.pat.top==='dots'||w.pat.bottom==='dots'))continue;   // (dots are decided across a clip's frames)
          for(const vary of [null,vk]){let c=null;for(let k=0;k<200&&!c;k++){c=__wu2.rows(w,clip,dir,nn,vary);if(!c)await __t.sleep(25);}if(!c){bad.push([bd,vk,id,clip,'none']);continue;}
            const C=d.clips[clip],fi=d.facings.indexOf(dir),ref=fg.getImageData(0,(C.row+fi)*128,nn*96,128).data,a=px(c);let diff=0;for(let i=0;i<a.length;i++)if(a[i]!==ref[i])diff++;n++;
            if(diff)bad.push([bd,JSON.stringify(B).slice(0,40),vk,id,clip,dir,nn,vary,diff]);}}}
      return JSON.stringify({n,bad:bad.slice(0,10),nbad:bad.length,hit:__wu2.st().hit});})()`));
    ok('composing: the idle facing you (one frame and the row) and the walk facing W equal pl2Compose, whole and on kept layers',r.nbad===0&&r.n>300&&r.hit>0,r);}
  // the figure
  {const r=JSON.parse(await ev(`(async()=>{const cv=$('cPrev');await __t.body('f');for(let k=0;k<200&&(cv.width!==96||__t.opaque(cv)<500);k++)await __t.sleep(25);await __t.sleep(200);const f=__t.copy(cv);
      await __t.body('m');let dm=0;for(let k=0;k<100;k++){await __t.raf();dm=__t.diff(f,cv);if(dm>200)break;}const m=__t.copy(cv);
      await __t.tab('hair');await __t.pick('hair','afro');let di=0;for(let k=0;k<100;k++){await __t.raf();di=__t.diff(m,cv);if(di>200)break;}
      return JSON.stringify({size:[cv.width,cv.height],opaque:__t.opaque(f),body:dm,item:di});})()`));
    ok('the figure is a 96x128 v2 canvas, drawn',r.size[0]===96&&r.size[1]===128&&r.opaque>1500,r);
    ok('the figure changes at once with the body (female to male) and with an item',r.body>200&&r.item>200,r);}
  // the body in every copy of the look (B3: a copy without it composes the male body)
  {const r=JSON.parse(await ev(`(async()=>{const b0=S.look.body,h0=S.look.w.it.hat;S.look.body='f';S.look.w.it.hat='cowboy';const tw=__wu2.toolW(S.look.w,'axe');
      const o={low:tw!==S.look.w,axe:pl2Body(tw),hoe:pl2Body(__wu2.toolW(S.look.w,'hoe')),tile:pl2Body(__wu2.tileW('top:tee').w)};S.look.body=b0;if(h0)S.look.w.it.hat=h0;else delete S.look.w.it.hat;
      await __t.body('f');await __t.tab('tops',true);const f=__t.copy(__t.tile('top','tee',0));await __t.body('m');await __t.tiles(performance.now(),true);o.fm=__t.diff(f,__t.tile('top','tee',0));return JSON.stringify(o);})()`));
    ok('Body: Female in every copy: the figure\'s low-hat tool swings, the tiles; a tile on Female differs from Male',r.low&&r.axe==='f'&&r.hoe==='f'&&r.tile==='f'&&r.fm>50,r);}
  // the tabs: every tile from v2, drawn, at whole device pixels
  const tabCheck=async(tab,bd)=>JSON.parse(await ev(`(async()=>{await __t.body('${bd}');const r=await __t.tab('${tab}',true);const L=[...document.querySelectorAll('#wdPanel canvas[data-th]')],bad=[],blank=[],frac=[];const z=(parseFloat(getComputedStyle($('creator')).zoom)||1)*devicePixelRatio;
      for(const c of L){if(__t.opaque(c)<40)blank.push(c.dataset.th);if(!c.dataset.wu2){if(pl2Ok(__wu2.tileW(c.dataset.th).w,'idle'))bad.push(c.dataset.th);continue;}const k=c.getBoundingClientRect().width*devicePixelRatio/c.width;if(Math.abs(k-Math.round(k))>0.02||k<0.98)frac.push([c.dataset.th,k.toFixed(3)]);}
      return JSON.stringify({r,n:L.length,bad:bad.slice(0,8),nbad:bad.length,blank,frac:frac.slice(0,5),nfrac:frac.length});})()`));
  for(const [tab,bd] of [['hair','m'],['hair','f'],['tops','f'],['tops','m'],['bottoms','f'],['head','m']]){const r=await tabCheck(tab,bd);
    ok(`${tab} (${bd==='f'?'female':'male'}): every tile v2 can draw is drawn from v2, none blank, at whole device pixels`,!r.r.timeout&&r.n>3&&r.nbad===0&&!r.blank.length&&r.nfrac===0,r);}
  // the new items read as themselves; W6; the cleavage option
  {const r=JSON.parse(await ev(`(async()=>{await __t.body('f');await __t.tab('tops',true);const t=id=>__t.tile('top',id,0);
      const o={crop_tank:__t.diff(t('crop'),t('tank')),lowcut_tank:__t.diff(t('lowcut'),t('tank')),crop_lowcut:__t.diff(t('crop'),t('lowcut'))};
      await __t.pick('top','lowcut');o.rowNow=!!__t.tile('top','lowcut_cl');await __t.tiles(performance.now(),true);
      const a=[...document.querySelectorAll('#wdPanel canvas[data-th="top:lowcut"]')].pop(),c=__t.tile('top','lowcut_cl');o.neck=__t.diff(a,c);o.neckSize=c&&[c.width,c.height];
      await __t.body('m');await __t.tiles(performance.now(),true);o.rowMale=!!__t.tile('top','lowcut_cl');await __t.body('f');await __t.tiles(performance.now(),true);o.rowBack=!!__t.tile('top','lowcut_cl');
      await __t.pick('top','tee');o.rowGone=!__t.tile('top','lowcut_cl');
      await __t.tab('bottoms',true);const u=id=>__t.tile('bottom',id);o.mini_skirt=__t.diff(u('miniskirt'),u('skirt'));o.ss_shorts=__t.diff(u('shortshorts'),u('shorts'));return JSON.stringify(o);})()`));
    ok('the crop top, the low-cut top and the tank top tiles differ',r.crop_tank>30&&r.lowcut_tank>30&&r.crop_lowcut>30,r);
    ok('W6: choosing the low-cut top shows the neckline row at once; choosing another top takes it away',r.rowNow&&r.rowGone,r);
    ok('the neckline row: the low-cut top and the cleavage option differ (female), close up',r.neck>0&&r.neckSize&&r.neckSize[0]===24,r);
    ok('the male body, where the cleavage option draws nothing, has no neckline row; back on female it returns',r.rowMale===false&&r.rowBack===true,r);
    ok('the mini skirt and the short shorts tiles differ from the skirt and the shorts',r.mini_skirt>30&&r.ss_shorts>30,r);}
  // B1: the hairstyles and beards with no v2 art of their own
  {const r=JSON.parse(await ev(`(async()=>{const out={};for(const bd of ['m','f']){await __t.body(bd);await __t.tab('hair',true);const bad=[];
      for(const [pos,ids] of [['hair',${JSON.stringify(B1_HAIR)}],['beard',${JSON.stringify(B1_BEARD)}]])for(const id of ids){if(!wdItem(pos,id))continue;const c=__t.tile(pos,id);if(!c){bad.push(id+':no tile');continue;}
        const w=__wu2.tileW(pos+':'+id).w,v2=pl2Ok(w,'idle');if(__t.opaque(c)<200)bad.push(id+':blank');else if(v2&&!c.dataset.wu2)bad.push(id+':v2 can draw it, but not drawn from v2');else if(!v2&&c.dataset.wu2)bad.push(id+':drawn from v2, but v2 cannot');
        if(v2)out['v2_'+bd]=(out['v2_'+bd]||0)+1;}out[bd]=bad;}return JSON.stringify(out);})()`));
    ok('the 15 hairstyles and 6 beards with no v2 sheets of their own are drawn (from the engine\'s v2 stand-ins where it draws them, else today\'s), never blank',!r.m.length&&!r.f.length,r);}
  // a look v2 can't draw: today's thumbnail
  {const r=JSON.parse(await ev(`(async()=>{await __t.tab('hair',true);const w=__wu2.tileW('hair:afro').w,G=pl2Group(w,'move'),x=G.hl.find(x=>x.n.includes('hair_afro'));if(!x)return JSON.stringify({skip:1});const s=pl2Src(x.e),was=HD.bad[s];
      HD.bad[s]=performance.now();PL2.grp.clear();const c=__t.tile('hair','afro');delete c.dataset.ok;wduThumbsAll();await __t.tiles(performance.now(),true);const o={v2:!!c.dataset.wu2,size:[c.width,c.height],ok:pl2Ok(w,'idle')};
      if(was)HD.bad[s]=was;else delete HD.bad[s];PL2.grp.clear();delete c.dataset.ok;wduThumbsAll();await __t.tiles(performance.now(),true);o.back=!!c.dataset.wu2;return JSON.stringify(o);})()`));
    ok('a look v2 can\'t draw (a sheet that won\'t load) keeps today\'s thumbnail, and v2 comes back',r.skip||(!r.ok&&!r.v2&&r.size[0]===48&&r.size[1]===40&&r.back),r);}
  // the saved outfits
  {const r=JSON.parse(await ev(`(async()=>{S.look.wpre=[{n:'A',w:wduSig()},{n:'B',w:(()=>{const x=wdDec(wduSig());x.it.top='crop';x.it.bottom='miniskirt';return wdEnc(x);})()}];wduOutfits();
      let L=[];for(let k=0;k<200;k++){L=[...document.querySelectorAll('.wdSheet canvas[data-ps]')].slice(0,2);if(L.every(c=>c.width===96&&__t.opaque(c)>1500))break;await __t.sleep(25);}
      const o={sizes:L.map(c=>[c.width,c.height]),opaque:L.map(__t.opaque),diff:__t.diff(L[0],L[1])};document.getElementById('wdOutClose').click();return JSON.stringify(o);})()`));
    ok('the saved outfits are drawn from v2 (96x128), each its own look',r.sizes.every(s=>s[0]===96&&s[1]===128)&&r.opaque.every(n=>n>1500)&&r.diff>100,r);}
  // the photo maker
  {await P.pg.click('#wdPhoto');await P.pg.waitForTimeout(300);await P.pg.setInputFiles('#phGal',FACE);await P.pg.waitForFunction(()=>document.getElementById('phBody'),null,{timeout:30000}).catch(()=>{});
    const r=JSON.parse(await ev(`(async()=>{let o={};for(let k=0;k<200;k++){const a=document.getElementById('phPrev'),c=document.getElementById('phBody');o={head:a&&[a.width,a.height,__t.opaque(a)],body:c&&[c.width,c.height,__t.opaque(c)]};if(o.body&&o.body[0]===96&&o.body[2]>1500)break;await __t.sleep(25);}phClose();return JSON.stringify(o);})()`));
    ok('the photo maker\'s two pictures are drawn from v2 (the head 64x64, the figure 96x128)',r.head&&r.head[0]===64&&r.head[2]>800&&r.body&&r.body[0]===96&&r.body[2]>1500,r);}
  if(OUT){await ev(`__t.tab('tops',true)`);await P.pg.screenshot({path:path.join(OUT,'wardui2_tops.png')});}
  ok('flag on: no page errors',P.errs.length===0,P.errs.slice(0,3));await P.ctx.close();
  // ---- the time to fill the Tops and Hair tabs, the CPU slowed 4x (a phone, 390x844 at DPR 3), after the title has settled
  {const Q=await open(b,'hd=1',{vp:{width:390,height:844},dpr:3,mobile:true});const cdp=await Q.ctx.newCDPSession(Q.pg);await Q.pg.waitForTimeout(8000);await cdp.send('Emulation.setCPUThrottlingRate',{rate:4});
    const r=JSON.parse(await Q.ev(`(async()=>{const o={};const t0=performance.now();document.getElementById('begin').click();o.hair_first=await __t.tiles(t0,true);await __t.sleep(300);o.tops_first=await __t.tab('tops',true);await __t.sleep(300);
      o.hair_again=await __t.tab('hair',true);await __t.sleep(300);o.tops_again=await __t.tab('tops',true);return JSON.stringify(o);})()`));
    console.log('TIMES (ms, CPU 4x, phone; vis: the tiles on screen, all: every tile): '+JSON.stringify(r));await Q.ctx.close();}
  console.log(fails?`${fails} FAIL`:'ALL PASS');await b.close();process.exit(fails?1:0);})();
