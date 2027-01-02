/* The redrawn townsfolk's test (src/people3.js, spr/v3/people): each stands in for today's sprite wherever it is drawn. Checked in the running
   game: every frame drawn is the sheet's own; the step keeps to the ground whatever the speed; a pose nobody drew is their standing; the
   mourning clothes are the drawn ones; a person whose picture is missing stays today's, whole; and without the switch nothing at all happens.
   Usage: node tools/v3/test_people.js <url of a build, no query> (playwright; the build served over http) */
const {chromium}=require('playwright');const A=process.argv,url=(A[2]||'http://127.0.0.1:8941/test2d_rel367.html').replace(/\?.*$/,'');
let bad=0;const say=(ok,t,x)=>{if(!ok)bad++;console.log((ok?'ok    ':'FAIL  ')+t+(x===undefined?'':'  '+(typeof x==='string'?x:JSON.stringify(x))));};
(async()=>{const b=await chromium.launch();
  const open=async(q,cut)=>{const c=await b.newContext({viewport:{width:1280,height:720}});await c.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());if(cut)await c.route(cut,r=>r.abort());
    const pg=await c.newPage(),errs=[],req=[];pg.on('request',r=>{if(/v3\/people\//.test(r.url()))req.push(r.url().replace(/^.*people\//,'').replace(/\?.*/,''));});pg.on('pageerror',e=>errs.push(String(e.stack||e).slice(0,260)));
    pg.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|net::ERR|favicon|WebSocket|fonts\.g/.test(m.text()))errs.push(m.text().slice(0,260));});
    await pg.goto(url+q,{timeout:120000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:120000});await pg.waitForTimeout(500);
    return {c,pg,errs,req,ev:x=>pg.evaluate(x=>__game.ev(x),x)};};
  // a frame as the game draws it, on a small canvas, as text
  const KIT=`window.__cell=(name,clip,dir,f)=>{const c=document.createElement('canvas');c.width=64;c.height=80;drawSpr(name,32,68,clip,dir,f,{ctx:c.getContext('2d')});return c.toDataURL();};
    window.__sheet=(src,col,row)=>{const c=document.createElement('canvas');c.width=64;c.height=80;c.getContext('2d').drawImage(IMG[src],col*48,row*64,48,64,8,8,48,64);return c.toDataURL();};1`;
  const G=await open('?v3=1&sh=1'),ev=G.ev;await ev(KIT);const ids=await ev('Object.keys(PEOPLE3)'),town=await ev('Object.keys(PEOPLE3).filter(k=>npcById(k))');   // the train's people aren't of the town: their sheets are checked, nobody walks them here
  say(await ev('Object.keys(PEOPLE3).every(k=>PE3.on[k])'),'every picture is in',ids.join(' '));
  for(const id of ids){const n=await ev(`(()=>{let n=0;const s='spr/v3/people/${id}.png';['N','W','S','E'].forEach((d,r)=>{for(let k=0;k<9;k++)if(__cell('${id}','walk',d,k)!==__sheet(s,k,r))n++;for(let k=0;k<4;k++)if(__cell('${id}','idle',d,k)!==__sheet(s,k,4+r))n++;});return n;})()`);
    const p=await ev(`['slash','thrust','spellcast','hurt','run'].filter(c=>!(PEOPLE3['${id}'].clips||{})[c]&&__cell('${id}',c,'S',0)!==__cell('${id}','idle','S',0)).length`);
    const full=await ev(`(()=>{const g=document.createElement('canvas');g.width=432;g.height=512;const x=g.getContext('2d');let e=[];for(const t of ['','_black']){x.clearRect(0,0,432,512);x.drawImage(IMG['spr/v3/people/${id}'+t+'.png'],0,0);for(let r=0;r<8;r++)for(let k=0;k<(r<4?9:4);k++){const d=x.getImageData(k*48,r*64,48,64).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i])n++;if(n<500)e.push(t+r+','+k);}}return e;})()`);
    say(!n&&!p&&!full.length,`${id}: 52 frames are the sheet's, no frame is empty, a pose not drawn is their standing`,{n,p,full});
    // the step: their own frames to a metre at any speed (fpm; walking N and S ns, if they have one), in order, and it stops when they do
    for(const ax of town.includes(id)?['x','z']:[]){const K=await ev(`${ax==='z'}&&PEOPLE3.${id}.ns||PEOPLE3.${id}.fpm`),V=[.5,.94,1.6,2.4],w=await ev(`(()=>{const n=npcById('${id}'),o=[n.x,n.z,n.vis,n._wt,n.t],out=[],pn=performance.now;let T=pn.call(performance);performance.now=()=>T;n.vis=true;for(const v of [.5,.94,1.6,2.4]){let c=0,last=null,skip=0;const dt=1/60;for(let i=0;i<240;i++){T+=1000*dt;n.${ax}+=v*dt;npcStride(n,v*dt);const f=frameOf('${id}','walk',n.t);if(last!==null&&f!==last){c++;if((f-1)!==(last)%8)skip++;}last=f;}
      const a=frameOf('${id}','walk',n.t);n.t+=5;const b2=frameOf('${id}','walk',n.t);out.push([+(c/(v*4)).toFixed(1),skip,a===b2,+(c/4).toFixed(1)]);}performance.now=pn;[n.x,n.z,n.vis,n._wt,n.t]=o;return out;})()`);
    say(w.every(q=>Math.abs(q[0]-K)<.6&&!q[1]&&q[2]),`${id} walking along ${ax}: ${K} of the walk's frames to the metre at .5, .94, 1.6 and 2.4 m/s, none skipped, still when they stand`,w);}
    say(await ev(`(()=>{const k=cut3Skin('${id}','black');return k.c===IMG['spr/v3/people/${id}_black.png']&&k.rows[2]===2&&Object.values(SPR.${id}.clips).every(c=>Object.values(c).every(r=>k.rows[r[0]]===r[0]));})()`),`${id}: the mourning clothes are the drawn ones`);
    // an iris is under 160 in red (Abel's and Hob's light brown is 58 and 154, and all four px under the glow are iris); the exact places are people_t.py check's to hold
    if(town.includes(id))say(await ev(`(()=>{const s=frameSil('${id}','walk','S',3);const n=npcById('${id}');const e=['S','N','E','W'].map(d=>npcEyePts({_fr:['${id}','idle',d,0]},24,60));const c=document.createElement('canvas');c.width=48;c.height=64;const g=c.getContext('2d');drawSpr('${id}',24,60,'idle','S',0,{ctx:g});
      const dark=p=>{const d=g.getImageData(p[0],p[1],2,2).data;let k=0;for(let i=0;i<16;i+=4)if(d[i+3]&&d[i]<160)k++;return k>1;};return !!s&&s.m.src==='spr/v3/people/${id}.png'&&e[0].length===2&&!e[1].length&&e[2].length===1&&e[3].length===1&&e[0].every(dark);})()`),`${id}: the shadow is cut from them, the night's eyes are on their eyes`);}
  // the hurried step: Caitlyn's and Everett's own frames, by the ground they cover: 8 to the metre side on, 10 2/3 to and from us; nobody else has one
  for(const id of ['mae','pip']){const w=await ev(`(()=>{const q=PE3.on.${id},n=npcById('${id}'),o=[n.x,n.z,n.vis],s='spr/v3/people/${id}.png',out=[];let bad=0;for(const d of ['N','W','S','E'])for(let k=0;k<8;k++)if(__cell('${id}','run',d,k)!==__sheet(s,k,q.clips.run[d][0]))bad++;
      n.vis=true;for(const [ax,v] of [['x',2.5],['z',1.875]]){let last=frameOf('${id}','run',n.t),c=0,skip=0;for(let i=0;i<240;i++){n[ax]+=v/60;const f=frameOf('${id}','run',n.t),e=(f-last+8)%8;c+=e;if(e>1)skip++;last=f;}out.push(+(c/(v*4)).toFixed(1),skip);}[n.x,n.z,n.vis]=o;
      return [bad,...out,pe3Top('${id}','E','run'),pe3Top('${id}','S','run')];})()`);say(!w[0]&&Math.abs(w[1]-8)<.3&&!w[2]&&Math.abs(w[3]-32/3)<.4&&!w[4]&&w[5]===2.5&&Math.abs(w[6]-1.875)<1e-6,`${id} in a hurry: the sheet's frames, by the ground covered, none skipped`,w);}
  say(await ev(`pe3Top('june','E','run')===0`),'who has no hurried step drawn is told so (0)');
  // everybody walks at a pace of their own (v), and nobody faster than their drawn legs step 20 times a second
  say(await ev(`npcs.every(n=>{const q=PE3.on[n.def.id],id=n.def.id,v=npcSpeed(n);return q?v>=.6&&v<=1.5&&(!q.v||v===Math.min(q.v,20/(q.ns||q.fpm),20/q.fpm))&&v*Math.max(q.ns||0,q.fpm)<=20.01&&Math.abs(pe3Top(id,'E')*q.fpm-20)<.01:v===(id==='tobias'?2.2:id==='agnes'?1.1:n.def.kid?1.9:1.7);})`),'everybody redrawn walks at their own pace, never over 20 steps of the picture a second',await ev(`npcs.filter(n=>PE3.on[n.def.id]).map(n=>n.def.id+' '+npcSpeed(n).toFixed(2)).join(', ')`));
  say(!G.errs.length,'no page error with the switch on',G.errs.slice(0,4));await G.c.close();
  // a picture missing: today's sprite, whole
  const M=await open('?v3=1&sh=1',/people\/agnes_black/);say(await M.ev(`!PE3.on.agnes&&SPR.agnes.src==='spr/lpc/agnes.png'&&!!SPR.agnes.clips.sit&&!!PE3.on.mae`)&&!M.errs.length,'a missing picture: that one person stays today’s, the others do not',M.errs);await M.c.close();
  // no switch: nothing
  const O=await open('');say(!O.req.length&&await O.ev(`SPR.mae.src==='spr/lpc/mae.png'&&SPR.agnes.src==='spr/lpc/agnes.png'&&!SPR.p3_mae&&!Object.keys(PE3.on).length&&!/PE3/.test([frameOf,npcSpeed,cut3Skin,npcSeats,npcEyePts,mindNPCOver].join())`)&&!O.errs.length,'without the switch: no request, no sheet, nothing wrapped, no error',O.req.concat(O.errs));await O.c.close();
  await b.close();console.log(bad?bad+' FAILED':'ALL PASS');process.exit(bad?1:0);})();
