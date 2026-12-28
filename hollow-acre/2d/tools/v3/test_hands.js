/* The player's hands and small movements (src/hands3.js, spr/sh/hands): in the running game, him and her. Every layer that has the new art has its frames;
   a look keeps its own colours and its feet where they stood; a page comes up when the paper is open in the hands, and any press shows it at once; three
   raps and then the door answers; a lantern that fills itself is seen filled and never holds you; standing about, one of them after six to twelve seconds,
   never the same twice running, over at any key; and nothing at all without the redrawn figure.
   Usage: node tools/v3/test_hands.js <url of a build, no query> [m|f] (playwright; the build served over http) */
const {chromium}=require('playwright');const A=process.argv,url=(A[2]||'http://127.0.0.1:8941/test2d_rel367.html').replace(/\?.*$/,''),WHO=A[3]&&/^[mf]$/.test(A[3])?[A[3]]:['f','m'];
let bad=0;const say=(ok,t,x)=>{if(!ok)bad++;console.log((ok?'ok    ':'FAIL  ')+t+(x===undefined||ok?'':'  '+(typeof x==='string'?x:JSON.stringify(x)).slice(0,700)));};
(async()=>{const b=await chromium.launch();
  const open=async q=>{const c=await b.newContext({viewport:{width:1280,height:720}});await c.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());const pg=await c.newPage(),errs=[],req=[];
    pg.on('request',r=>{if(/sh\/hands\//.test(r.url()))req.push(r.url());});pg.on('pageerror',e=>errs.push(String(e.stack||e).slice(0,300)));pg.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|net::ERR|favicon|WebSocket|fonts\.g|bad HTTP response/.test(m.text()))errs.push(m.text().slice(0,260));});
    await pg.goto(url+q,{timeout:120000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:120000});await pg.waitForTimeout(400);const ev=x=>pg.evaluate(x=>__game.ev(x),x);
    await ev("if(typeof ST3!=='undefined'){ST3.lamp=true;ST3.skip=true;}1");await pg.evaluate(()=>document.getElementById('begin').click());await pg.waitForTimeout(400);await pg.evaluate(()=>document.getElementById('cGo').click());await pg.waitForTimeout(900);
    await pg.evaluate(()=>{try{__game.skip();}catch(e){}});await pg.waitForFunction(()=>__game.S.mode==='play',null,{timeout:30000});await pg.waitForTimeout(400);return {c,pg,ev,errs,req};};
  const G=await open('?v3=1&sh=1'),{ev,pg}=G,W=t=>pg.waitForTimeout(t),until=(x,t)=>pg.waitForFunction(x=>__game.ev(x),x,{timeout:t||8000}).then(()=>true,()=>false);
  await ev(`if(typeof ST3_BEATS!=='undefined')for(const b of ST3_BEATS)delete b.h;S.tut.off=true;ST3.busy=false;S.day=3;S.hour=12;S.storm=false;
    window.__knock=interact.find(i=>{try{return i.label()==='Knock';}catch(e){return 0;}});window.__spot=[__knock.x+1.6,__knock.z+3.2];for(const n of npcs)n.vis=false;
    window.__go=(x,z,d)=>{P.x=x;P.z=z;P.dir=d;P.fx=d==='E'?1:d==='W'?-1:0;P.fz=d==='S'?1:d==='N'?-1:0;P.anim=null;P.walkTo=null;S.room=null;S.paused=false;hnStop();HN.rest=0;HN.want=99;HN.still=0;};
    window.__look=(b,it)=>{S.look=Object.assign({},LOOK_DEF,JSON.parse(JSON.stringify(SH.body[b].look)),{body:b,gender:b==='f'?'w':'m'});applyLook();if(it){Object.assign(S.look.w.it,it);applyLook();}return 1;};
    window.__ready=b=>!!HN.ok&&HN.ok.bd===b&&SH.pl&&SH.pl.bd===b&&!HN.job&&!SH.pend;
    window.__px=(im,x,y)=>{const c=document.createElement('canvas');c.width=48;c.height=64;const g=c.getContext('2d');g.drawImage(im,x,y,48,64,0,0,48,64);return g.getImageData(0,0,48,64).data;};
    window.__seen=[];{const _f=hnFrame;hnFrame=function(){const r=_f.apply(this,arguments);if(r&&r[5]){const k=r[5]+HN.cur.seq.length+':'+r[1]+r[2];if(__seen[__seen.length-1]!==k)__seen.push(k);}return r;};}
    window.__raps=0;{const _r=hnRap;hnRap=function(){__raps++;return _r.apply(this,arguments);};}1`);
  // the files: every layer listed is there, whole, and the table names only frames that are drawn
  say(await until('HN.on'),'the table is in');
  let r=await ev(`(async()=>{const e=[];for(const b of ['f','m']){const T=HN.T[b],R=T.rows.length;for(const n of T.layers.concat('things')){const k=await fetch('spr/sh/hands/'+n+'_'+b+'.png').then(r=>r.ok?r.blob():null).then(b=>b&&createImageBitmap(b)).catch(()=>null);
      if(!k||(n==='things'?k.width!==9*HN.T.tw||k.height%HN.T.th:k.width!==432||k.height!==R*64))e.push(b+' '+n);if(n!=='things'&&!SH.spr['pl_'+n+'_'+b])e.push('no plain sheet '+n+'_'+b);}
    for(const [c,D] of Object.entries(T.clips))for(const [d,L] of Object.entries(D))for(const q of L){if(!T.head[q[0]])e.push('no frame '+c+d);if(T.rows[q[0]/9|0]!==d)e.push('facing '+b+c+d);}}return e;})()`);
  say(!r.length,'every layer has its sheet and every picture its frame, in its own facing',r);
  r=await ev(`(()=>{const e=[];for(const b of ['f','m']){const have=new Set(HN.T[b].layers),n=Object.keys(SH.spr).filter(k=>k.endsWith('_'+b)&&/^pl_(base|bottom|hair|outer|shoes|top)_?/.test(k)&&!/_(hoe|can|axe|pick|rod|hands|uh)_[fm]$/.test(k)&&Object.values(SH.spr[k].frames).some(m=>m)).map(k=>k.slice(3,-2)).filter(k=>!have.has(k));if(n.length)e.push(b+': '+n.join());}return e;})()`);
  say(!r.length,'every garment and haircut that has the new art has the movements',r);
  for(const b of WHO){await ev(`__look('${b}');__go(__spot[0],__spot[1],'E');1`);say(await until(`__ready('${b}')`,30000),b+': the look’s frames are laid');
    // each piece worn in turn: the colours of the movement are the standing figure's own, dyed the same; the feet stay where they were
    r=await ev(`(async()=>{const e=[],w0=JSON.stringify(S.look.w),W2=t=>new Promise(r=>setTimeout(r,t)),T=HN.T.${b};let n=0;
      const L={};for(const c of Object.values(WD.cats))for(const i of c||[])if(i&&i.layer&&T.layers.includes(i.layer.replace(/^pl_/,''))&&['hair','top','bottom','outer','shoes'].includes(i.cat))(L[i.cat]=L[i.cat]||{})[i.layer]=i.id;
      const list=[];for(const c in L)for(const l in L[c])list.push([c,L[c][l]]);
      for(const [c,id] of list){__look('${b}');S.look.w.it[c]=id;applyLook();await W2(150);let k=0;while((!__ready('${b}')||S.look.w.it[c]!==id)&&k++<120)await W2(50);if(k>119){e.push('not laid '+c+' '+id);continue;}n++;
        const col=new Set();for(const s of ['farmer','farmer_axe','farmer_hoe','farmer_can','farmer_pick','farmer_rod']){const im=IMG[SPR[s].src],c=document.createElement('canvas');c.width=im.width;c.height=im.height;const g=c.getContext('2d');g.drawImage(im,0,0);const a=new Uint32Array(g.getImageData(0,0,c.width,c.height).data.buffer);let l=0;for(const v of a)if(v!==l){l=v;if(v>>>24)col.add((v&255)<<16|v&65280|v>>16&255);}}
        for(const [clip,D] of Object.entries(HN.ok.C))for(const [d,Q] of Object.entries(D)){const st=__px(IMG[SPR.farmer.src],0,SPR.farmer.clips.idle[d][0]*64);
          Q.forEach((q,k)=>{const a=__px(IMG[HN_IM],q[0]%9*48,(q[0]/9|0)*64);let x=0,m=0,f=0;for(let i=0;i<a.length;i+=4){if(!a[i+3])continue;m++;if(!col.has(a[i]<<16|a[i+1]<<8|a[i+2]))x++;}
            if(clip!=='lantern')for(let i=57*48*4;i<a.length;i+=4)if(a[i+3]!==st[i+3])f++;if(m<380||x>3||f)e.push([id,clip,d,k,m,x,f].join(' '));});}}
      __look('${b}');return [n,e];})()`);
    say(r[0]>8&&!r[1].length,`${b}: ${r[0]} pieces, each worn in turn: its own colours in every movement, and the feet where they stood`,r[1].length+' '+r[1].slice(0,12).join('; '));
    await until(`__ready('${b}')`,30000);
    // a paper
    for(const [d,h,bt,k] of [['E','<p>A scrap.</p>','','note'],['N','<p>A scrap.</p>','','note'],['N','<p>Grandpa’s ledger of the farm.</p>','Close the book','book'],['W','<div class="bk3"><h3>Grandpa’s order book</h3></div>','Close the book','journal']]){
      r=await ev(`__go(__spot[0],__spot[1],'${d}');openNote(${JSON.stringify(h)}${bt?`,'${bt}'`:''});[HN.hold>0,getComputedStyle($('note')).opacity,!$('note').hidden,S.paused]`);await W(250);const mid=await ev('HN.cur&&HN.cur.kind');const up=await until('!HN.hold',3000),st=await ev("[HN.cur&&HN.cur.kind,getComputedStyle($('note')).opacity,HN.cur&&HN.cur.seq[0][0]]");
      await pg.evaluate(()=>document.getElementById('noteClose').click());await W(150);const off=await ev('[HN.cur&&HN.cur.kind,S.paused]'),end=await until('!HN.cur',3000);
      say(r[0]&&r[1]==='0'&&r[2]&&r[3]&&mid==='page'&&up&&st[0]==='read'&&st[1]==='1'&&st[2]===k&&off[0]==='off'&&!off[1]&&end,`${b}, facing ${d}, ${k}: taken up, opened, then the page; read; put away`,[r,mid,up,st,off,end]);}
    // a press shows the page and does no more; a step breaks the putting away off
    await ev("__go(__spot[0],__spot[1],'E');openNote('<p>A scrap.</p>');1");await W(200);await pg.keyboard.press('Enter');r=await ev("[HN.hold,$('note').hidden,getComputedStyle($('note')).opacity]");say(!r[0]&&!r[1]&&r[2]==='1',b+': a key shows the page at once and doesn’t put it down',r);
    await pg.evaluate(()=>document.getElementById('noteClose').click());await W(120);await pg.keyboard.down('KeyD');await W(260);r=await ev('[HN.cur,P.clip]');await pg.keyboard.up('KeyD');say(r[0]===null&&r[1]==='walk',b+': a step breaks it off',r);
    await ev("__go(__spot[0],__spot[1],'E');openNote('<p>A scrap.</p>');1");await W(200);const bx=await pg.evaluate(()=>{const q=document.getElementById('noteClose').getBoundingClientRect();return [q.x+q.width/2,q.y+q.height/2];});await pg.mouse.click(bx[0],bx[1]);r=await ev("[HN.hold,$('note').hidden]");await pg.waitForTimeout(500);await pg.mouse.click(bx[0],bx[1]);const shut=await ev("$('note').hidden");say(!r[0]&&!r[1]&&shut,b+': so does a click, even on its button; the next one closes it',[r,shut]);
    r=await ev("__go(__spot[0],__spot[1],'E');openNote('<p>Pick</p><button class=\"btn\">One</button>','Done');const h=HN.hold;$('noteClose').click();h");say(!r,b+': a menu isn’t held up');
    // a door
    r=await ev("__go(__knock.x+.3,__knock.z+.5,'E');__raps=0;S.hour=21;window.__said=0;{const _t=toast;window.__t0=_t;toast=function(){__said++;return _t.apply(this,arguments);};}__knock.act();1");await until("HN.cur&&HN.cur.kind==='knock'",5000);r=await ev('[__said,HN.cur&&HN.cur.kind,!!P.anim,P.dir]');const went=await until('__said>0',4000),raps=await ev('__raps');await W(300);const once=await ev('[__said,HN.cur]');
    say(!r[0]&&r[1]==='knock'&&r[2]&&r[3]==='N'&&went&&raps===3&&once[0]===1&&!once[1],b+': three raps, a wait, and then the door answers, once',[r,went,raps,once]);
    await ev("__go(__knock.x,__knock.z+.5,'N');__said=0;__knock.act();1");await W(250);await pg.keyboard.press('KeyX');await W(150);r=await ev('__said');say(r===1,b+': a press cuts it short',r);await ev('toast=__t0;S.hour=12;1');
    // the lantern
    await ev("__go(__spot[0],__spot[1],'W');S.hour=22.5;S.night.phone=1;S.lanternStowed=false;S.flasks=2;S.fuel=0;H.state='gone';window.__gl=[];{const _g=hnGlow;window.__g0=_g;hnGlow=function(){const v=_g();if(__gl[__gl.length-1]!==v)__gl.push(v);return v;};}1");
    const oil=await until("HN.cur&&HN.cur.kind==='oil'",6000);r=await ev('[S.flasks,S.fuel>95]');await until('!HN.cur',3000);const gl=await ev('__gl.join()');say(oil&&r[0]===1&&r[1]&&/0\.14,0\.4,0\.75,1$/.test(gl),b+': the dry lantern is filled, the oil is in at once, and the light comes up with the wick',[oil,r,gl]);
    await ev("__go(__spot[0],__spot[1],'S');S.flasks=2;S.fuel=0;1");await until("HN.cur&&HN.cur.kind==='oil'",6000);await pg.keyboard.down('KeyA');await W(220);r=await ev('[HN.cur,S.flasks,S.fuel>95,P.clip,hnGlow()]');await pg.keyboard.up('KeyA');say(!r[0]&&r[1]===1&&r[2]&&r[3]==='walk'&&r[4]===1,b+': running off breaks it off, nothing is lost',r);await ev('hnGlow=__g0;S.hour=12;1');
    // standing about
    r=await ev(`(()=>{const L=[];H.state='gone';danger=0;for(const d of ['E','S','W']){__go(__spot[0],__spot[1],d);for(let i=0;i<5;i++){hnStop();HN.rest=0;L.push(HN.want);HN.want=0;HN.px=P.x;HN.pz=P.z;HN.pd=P.dir;let k=0;const pn=performance.now;try{let t=pn.call(performance);performance.now=()=>t;while(!HN.cur&&k++<900){t+=20;hnTick();}}finally{performance.now=pn;}L.push(HN.cur&&HN.cur.kind==='idle'?HN.last:'none '+d);}}return L;})()`);
    const wait=r.filter((q,i)=>!(i&1)),got=r.filter((q,i)=>i&1);say(wait.every(q=>q>=6&&q<=12)&&got.every((q,i)=>/^(small|journal)$/.test(q)&&q!==got[i-1]),b+': one of them after six to twelve seconds, never the same twice running',r);
    r=[];for(const [t,x] of [['hunted',"H.state='stalk'"],['fishing',"fish.state='wait'"],['paused','S.paused=true'],['talking','talkingTo=npcs[0]'],['sitting','P.sit={}'],['a scene',"cine={}"]]){r.push(await ev(`(()=>{const K=[H.state,fish.state,S.paused,talkingTo,P.sit,cine];__go(__spot[0],__spot[1],'E');HN.want=0;HN.still=1;HN.px=P.x;HN.pz=P.z;HN.pd='E';let v=0;try{${x};for(let i=0;i<40&&!HN.cur;i++)hnTick();v=HN.cur?'${t}':0;}catch(e){v='${t} '+e;}[H.state,fish.state,S.paused,talkingTo,P.sit,cine]=K;hnStop();return v;})()`));}
    say(!r.some(q=>q),b+': not while hunted, fishing, in the menu, talking, sitting or in a scene',r);
    await ev("__go(__spot[0],__spot[1],'E');HN.test='journal';HN.last='small';HN.want=0;1");const idl=await until('HN.cur',9000);await W(700);r=await ev("typeof MK3!=='undefined'&&MK3.on?MK3.list.filter(q=>q.k==='o'&&(q.im===IMG[HN_IM]||q.im===IMG[hnThing(HN.ok.bd)])).length:0");say(!r,b+': nothing of it is marked as old art',r);await pg.keyboard.press('KeyK');r=await ev('HN.cur');say(idl&&r===null,b+': any key ends it at once',[idl,r]);await ev("HN.test=0;1");
    // the whole of a movement, once, as it is drawn
    await ev("__seen.length=0;__go(__spot[0],__spot[1],'S');HN.test='small';HN.last='';HN.want=0;1");await until('HN.cur',9000);await until('!HN.cur',9000);r=await ev('__seen.map(q=>q.split(":")[1])');say(r.length>=7&&new Set(r).size===3,b+': every picture of a movement is drawn',r);await ev("HN.test=0;1");}
  // a look with a piece that has no such sheet: everything as it was
  await ev("__look('f');window.__l=HN.T.f.layers;HN.T.f.layers=__l.filter(n=>!n.startsWith('top_'));HN.sig='';1");await W(3500);r=await ev("__go(__spot[0],__spot[1],'E');openNote('<p>A scrap.</p>');const q=[!!HN.ok,HN.hold,getComputedStyle($('note')).opacity];$('noteClose').click();let n=0;const s=S.hour;S.hour=21;const t=toast;toast=()=>{n++;};__knock.act();toast=t;S.hour=s;q.concat(n)");
  say(!r[0]&&!r[1]&&r[2]==='1'&&r[3]===1,'a look with a piece that has no such sheet: no movements, the page and the door at once',r);
  say(!G.errs.length,'no errors',G.errs);await G.c.close();
  const O=await open('?sh=1&v3=0');if(await O.ev('V3.on'))console.log('skip  this page has the rebuild switched on for good: without it is for the release’s test');else{r=await O.ev("!HN.on&&!HN.T");say(r&&!O.req.length&&!O.errs.length,'without the rebuild: nothing asked for, nothing changed',[r,O.req,O.errs]);}
  await b.close();console.log(bad?bad+' FAILED':'all good');process.exit(bad?1:0);})().catch(e=>{console.log('FAIL  '+String(e.stack||e).slice(0,900));process.exit(1);});
