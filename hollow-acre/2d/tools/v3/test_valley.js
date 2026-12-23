/* The new valley's own test (docs/V3_BUILD.md): opens the game with ?v3=1, starts a new game with the mouse, and checks the valley as a player meets it.
   Walking is the game's own: the keys are held and update() is run at 30 steps a second, so every wall, face, fence and stretch of water counts.
   Usage: node test_valley.js <url of the build> [--shots <folder>]     prints one line per check and ends with OK or FAIL (exit 1) */
const {chromium}=require('playwright');
const url=(process.argv[2]||'http://127.0.0.1:8921/test2d_rel367.html').replace(/\?.*$/,'');
(async()=>{const b=await chromium.launch();let bad=0;const say=(ok,t,x)=>{if(!ok)bad++;console.log((ok?'ok    ':'FAIL  ')+t+(x!==undefined?'  '+(typeof x==='string'?x:JSON.stringify(x)):''));};
  const ctx=await b.newContext({viewport:{width:1280,height:720}});await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(String(e.stack||e.message).slice(0,240)));pg.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|net::ERR|favicon|fonts\.g|WebSocket/.test(m.text()))errs.push('console: '+m.text().slice(0,200));});
  const ev=c=>pg.evaluate(c=>__game.ev(c),c);
  // an old farm on this machine: it must come through untouched
  await pg.addInitScript(()=>{if(!localStorage.getItem('hollowSave1'))localStorage.setItem('hollowSave1',JSON.stringify({v:1,t:1,S:{day:9,coins:77,look:{name:'Old'}},tiles:[],altars:[],mid:null}));});
  await pg.goto(url+'?v3=1&sh=1',{timeout:120000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:90000});
  const old=await pg.evaluate(()=>localStorage.getItem('hollowSave1'));
  await pg.click('#begin');await pg.waitForTimeout(600);if(await pg.$('#cGo'))await pg.click('#cGo');await pg.waitForTimeout(1500);
  // the story's own opening may take over from here: this test is about the ground, so it goes on from the churchyard whatever is playing
  await ev(`S.paused=true;if(typeof cine!=='undefined'&&cine){cine=null;}S.mode='play';1`);
  say(await ev(`Object.keys(PLACES).every(k=>!!v3At(k))`),'every place id is on the table',await ev(`Object.keys(PLACES).length`));
  say(await ev(`Object.keys(PLACE_MARKS).every(k=>PLACES[k])`),'every marked place is one of them',await ev(`Object.keys(PLACE_MARKS).length`));
  // a walk: follow the way on foot from here to a mark, keys held, until within reach; says how far short it stopped
  await ev(`window.__walk=(x,z,far)=>{const R=val3Path(P.x,P.z,x,z);if(!R)return {ok:false,why:'no way',at:[+P.x.toFixed(1),+P.z.toFixed(1)]};const K=['KeyW','KeyS','KeyA','KeyD'],up=()=>{for(const k of K)keys[k]=false;};let n=0,len=0;S.energy=100;const md=S.mode;S.mode='play';S.paused=false;H.state='gone';H.timer=99;
    for(const q of R){let still=0;const tol=q===R[R.length-1]?Math.min(.9,(far||1.2)*.55):.3;while(Math.hypot(q[0]-P.x,q[1]-P.z)>tol){const dx=q[0]-P.x,dz=q[1]-P.z;up();if(Math.abs(dx)>.16)keys[dx>0?'KeyD':'KeyA']=true;if(Math.abs(dz)>.16)keys[dz>0?'KeyS':'KeyW']=true;keys.ShiftLeft=Math.hypot(dx,dz)>1;const ox=P.x,oz=P.z;update(1/30);if(S.mode==='trans')break;n++;const m=Math.hypot(P.x-ox,P.z-oz);len+=m;still=m<.01?still+1:0;if(still>25||n>3600)break;}if(still>25||n>3600||S.mode==='trans')break;}
    up();keys.ShiftLeft=false;S.paused=true;const d=Math.hypot(x-P.x,z-P.z);return {ok:d<=(far||1.2),short:+d.toFixed(2),paces:Math.round(len),seconds:Math.round(n/30)};};1`);
  const at=(id,m)=>ev(`(()=>{const p=v3At('${id}'${m?`,'${m}'`:''});return p&&[p.x,p.z];})()`);
  const walk=async(id,m,far)=>{const p=await at(id,m);const r=await ev(`__walk(${p[0]},${p[1]},${far||1.2})`);say(r.ok,`walk to ${id}${m?' '+m:''}`,r);return r.ok;};
  const door=async(name,room,id)=>{const l=await ev(`(()=>{H.state='gone';P.fx=0;P.fz=-1;P.dir='N';S.readLetter=true;S.hour=12;S.paused=false;const v=npcs.map(n=>n.vis);for(const n of npcs)n.vis=false;const c=computeContext();npcs.forEach((n,i)=>{n.vis=v[i];});if(c.ok&&c.act)c.act();return c.label;})()`);await pg.waitForTimeout(1200);   // (anyone standing at the door is looked past: they would be spoken to first)
    const r=await ev(`[S.room,S.mode,+(P.x-(ROOMS['${room}']||{ox:0}).ox).toFixed(1)]`);say(r[0]===room,`go in at ${name} (${l})`,r);if(r[0]!==room)return;
    const n=await ev(`(()=>{const R=ROOMS['${room}'];let n=0;for(let x=.8;x<R.w-.4;x+=1.1)for(let z=1;z<R.d-.4;z+=1.1){const p={x:R.ox+x,z:R.oz+z};collide(p,.3);if(Math.hypot(p.x-R.ox-x,p.z-R.oz-z)<.05)n++;}return n;})()`);say(n>=(room==='store'?14:5),`room to stand in ${room}`,n+' people');
    const mk=await ev(`Object.keys(PLACE_MARKS['${id}']).filter(k=>k.startsWith('in_')).filter(k=>{const p=PLACE_MARKS['${id}'][k],R=ROOMS['${room}'];return !p||p[0]<R.ox-1||p[0]>R.ox+R.w+1||p[1]<R.oz-1.5||p[1]>R.oz+R.d+1;})`);say(mk.length===0,`the marks inside ${id} are in the room`,mk);
    await ev(`(()=>{const R=ROOMS['${room}'];P.x=R.ox+R.door;P.z=R.oz+R.d-1.2;P.dir='S';P.fx=0;P.fz=1;S.paused=false;return 1;})()`);await pg.keyboard.down('KeyS');await pg.waitForFunction(()=>__game.S.mode!=='play'||!__game.S.room,null,{timeout:6000,polling:20}).catch(()=>{});await pg.keyboard.up('KeyS');await pg.waitForTimeout(900);const o=await ev(`[S.room,+P.x.toFixed(1),+P.z.toFixed(1)]`),d=await at(id,'door');say(!o[0]&&Math.hypot(o[1]-d[0],o[2]-d[1])<1.6,`come out again at ${name}'s own door`,o);await ev(`S.paused=true;1`);};
  // the first evening, on foot, from the churchyard to bed
  await ev(`(()=>{const p=v3At('churchyard','start');P.x=p.x;P.z=p.z;return 1;})()`);
  if(await walk('churchyard','grave_edge')){}await walk('church','stair_top');await walk('church','stair_foot');await walk('square','board',1.6);if(await walk('coyle_store','step',.5))await door('Coyle’s','store','coyle_store');
  await walk('agnes_house','step');await walk('farm_lane','start');await ev(`S.hour=12;1`);await walk('farm_yard','box_stand');await walk('farm_yard','well_stand');await walk('farm_yard','shed_stand');await walk('farm_field','teacher');await walk('the_acre','stand');for(let i=1;i<=8;i++)await walk('bounds_path','stone'+i,1.5);
  if(await walk('farmhouse','step',.5))await door('the farmhouse','cabin','farmhouse');
  // every place where people stand is open ground, and nobody stands in anybody else
  const st=await ev(`(()=>{const o=[];for(const [id,M] of Object.entries(PLACE_MARKS))for(const k of Object.keys(M)){if(!/^(stand|you|pastor|porch|teacher|caitlyn|everett|step|start)/.test(k)||/^in_/.test(k))continue;const q=M[k],p={x:q[0],z:q[1]};collide(p,.25);if(Math.hypot(p.x-q[0],p.z-q[1])>.3)o.push(id+'.'+k+' pushed '+Math.hypot(p.x-q[0],p.z-q[1]).toFixed(1));}return o;})()`);say(st.length===0,'people’s stands are open ground',st);
  const cr=await ev(`(()=>{const L=Object.entries(PLACE_MARKS.churchyard).filter(e=>/^stand/.test(e[0])).map(e=>e[1]);let m=9;for(let i=0;i<L.length;i++)for(let j=0;j<i;j++)m=Math.min(m,Math.hypot(L[i][0]-L[j][0],L[i][1]-L[j][1]));return [L.length,+m.toFixed(2)];})()`);say(cr[0]>=25&&cr[1]>.6,'room for the mourners round the grave',cr);
  // no building on another, on a road or in water
  const ov=await ev(`(()=>{const o=[],B=HOUSES.filter(h=>h.x<600).map(h=>{const f=SPR[h.e.spr].foot;return [h.e.spr,h.x+f[0],h.z+f[1],h.x+f[2],h.z+f[3]];});for(let i=0;i<B.length;i++){for(let j=0;j<i;j++){const a=B[i],b=B[j];if(Math.min(a[3],b[3])-Math.max(a[1],b[1])>.1&&Math.min(a[4],b[4])-Math.max(a[2],b[2])>.1)o.push(a[0]+' on '+b[0]);}
    const a=B[i];for(let x=Math.ceil(a[1]);x<=a[3];x++)for(let z=Math.ceil(a[2]);z<=a[4]-.4;z++){const w=t3Way(x,z);if(w===T3W.tar||w===T3W.lane||w===T3W.rail){o.push(a[0]+' on a road at '+x+','+z);x=1e9;break;}if(t3Wet(x,z)){o.push(a[0]+' in water');x=1e9;break;}if(t3Rock(x,z)){o.push(a[0]+' on a face at '+x+','+z);x=1e9;break;}}}return [B.length,o];})()`);say(ov[1].length===0,'no building overlaps another, a road, water or a face',ov);
  // the approved sightlines that must hold on one screen (20 x 11.25 paces)
  const sl=await ev(`(()=>{const w=v3At('farmhouse','window'),p=v3At('the_acre','post'),l=v3At('farm_lane','start');return [[Math.abs(w.x-p.x),Math.abs(w.z-p.z)],[Math.abs(l.x-p.x),Math.abs(l.z-p.z)],[scare.x-p.x,scare.z-p.z,scare.vis||typeof KP3!=='undefined']];})()`);
  say(sl[0][0]<=20&&sl[0][1]<=11.25,'sightline 1: the lamp window and the post on one screen',sl[0]);say(sl[1][0]<=20&&sl[1][1]<=12,'sightline 2: the post from where the lane meets Route 9',sl[1]);say(sl[2][0]===0&&sl[2][1]===0&&sl[2][2],'the scarecrow is on its post',sl[2]);
  // nothing of the old valley left standing out of doors
  const lf=await ev(`OBJ.filter(o=>o.x<600&&!o.room&&/^(sign:|cbridge|rg_motelsign|mineportal|car_wreck|phone_booth)/.test(o.spr||'')&&o.label===undefined).length`);say(lf===0,'nothing left of the old valley',lf);
  // save, reload, continue: the same spot; the old farm as it was
  await ev(`P.x=4;P.z=-7;S.paused=false;S.coins=33;1`);const sv=await ev(`[saveGame(true),SAVE_KEY]`);const wrote=await pg.evaluate(k=>!!localStorage.getItem(k),sv[1]);
  say(await pg.evaluate(o=>localStorage.getItem('hollowSave1')===o,old),'the old farm’s save is untouched');
  if(sv[0]&&/v3$/.test(sv[1])){await pg.goto(url+'?v3=1&sh=1',{timeout:120000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:90000});await pg.click('#cont');await pg.waitForTimeout(1200);
    const r=await ev(`[S.coins,+P.x.toFixed(1),+P.z.toFixed(1),S.mode,!!(S.v3&&S.v3.val)]`);say(r[0]===33&&Math.abs(r[1]-4)<1&&Math.abs(r[2]+7)<1&&r[4],'save and continue in the new valley',r);}
  else say(false,'save and continue in the new valley','this build keeps no farm of its own for the rebuild (save.js SAVE_KEY '+sv[1]+'), so nothing is saved: '+sv[0]+' '+wrote);
  say(errs.length===0,'no page error',errs.slice(0,4));console.log(bad?'FAIL '+bad:'OK');await b.close();process.exit(bad?1:0);})().catch(e=>{console.log('FAIL  '+(e.stack||e));process.exit(1);});
