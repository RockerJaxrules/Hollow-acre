/* None of the old game's plot under the new story. test_chap.js uses this in every run (watch, verdict) and by itself as --old (attack, days).
   watch: from here on each line, note and picture is kept with the line of the page that said it, and src/old3.js's list is asked twice a second whether
   one of its old things is on. verdict: what an old plot file said, or what was on, is a fault. Words from the rest of the old game (a tool, a shop, a crop)
   are only listed, for docs/OLD_SYSTEMS.md. attack: every name on the list is set off by hand, by day and by night. days: fourteen days let go by, every
   hour of them, in the fields, the town, the cabin and the church, with a steady nerve and with none. */
const fs=require('fs'),path=require('path'),http=require('http');
// the old files that are plot from end to end
const PLOT=/^(guide|gore\w*|found298\w*|drowned302|butch\w*|rgnight|rgcount|rgfest|regionstory|world379[pqst]|mind|doubt373|fear378|horror|darkpath|story|story337|saga|leads2?|w4\w*|sights\w*|ringscare|eyes|crows|vs01|n9\w*|spouse|social|flaws|mending|progress|skills|homesdress|hollow364|goodend|demo381|bizwar|empire)\.js$/;
const NEW=/3\.js$|^(v3|cut3scenes|place2|ch\d\d)\.js$/;
const get=u=>new Promise((ok,no)=>http.get(u,r=>{let b='';r.setEncoding('utf8');r.on('data',d=>b+=d);r.on('end',()=>ok(b));}).on('error',no));
let LINES=null,WHERE=null;
// which file a line of the built page came from: the same text in src/, asked of its neighbours too when a line stands in more than one
async function where(url,line){if(!LINES){LINES=(await get(url.split('?')[0])).split('\n').map(l=>l.trim());WHERE=new Map();const D=path.join(__dirname,'../../src');for(const f of fs.readdirSync(D))if(f.endsWith('.js'))for(const l of fs.readFileSync(path.join(D,f),'utf8').split('\n')){const t=l.trim();if(t.length>20){const s=WHERE.get(t)||new Set();s.add(f);WHERE.set(t,s);}}}
  for(let d=0;d<40;d++)for(const i of [line-1-d,line-1+d]){const s=WHERE.get(LINES[i]);if(s&&s.size===1)return [...s][0];}return '?';}
const watch=ev=>ev(`(()=>{if(window.__old)return 0;const W=window.__old={said:new Map(),on:new Map(),t:0};const note=(k,m)=>{if(!st3Has())return;const t=String(m).replace(/<[^>]*>/g,' ').replace(/\\s+/g,' ').trim().slice(0,110);if(!t||W.said.has(t))return;const e=new Error().stack.split('\\n').slice(3,9).map(l=>+(l.match(/:(\\d+):\\d+\\)?$/)||[])[1]).filter(Boolean);W.said.set(t,[k,'day '+S.day+' '+S.hour.toFixed(1),e]);};
  {const _t=toast;toast=function(m){const t=String(m),held=!t.trim()||!ST3.mine&&(performance.now()<ST3.hush&&!window.__oldAll||ST3_MUTE.test(t))||typeof O3_SAY!=='undefined'&&O3_SAY.test(t);const r=_t.apply(this,arguments);if(!held)note('line',m);return r;};}
  {const _o=openNote;openNote=function(h){const r=_o.apply(this,arguments);if(!$('note').hidden)note('note',h);return r;};}
  {const _g=sgtOpen;sgtOpen=function(){const r=_g.apply(this,arguments);if(r!==false&&st3Has())note('picture','a close picture '+S.day);return r;};}
  {const _u=update;update=function(dt){const r=_u.apply(this,arguments);W.t+=dt;if(W.t>.5){W.t=0;window.__oldAsk();}return r;};}
  window.__oldAsk=()=>{if(!st3Has())return;for(const [n,f,k,w,by,on] of OLD3){let x;try{x=on&&on();}catch(e){x='threw '+e.message;}if(x&&!W.on.has(n))W.on.set(n,'day '+S.day+' '+S.hour.toFixed(1)+(typeof x==='string'?' '+x:'')+': '+w);}};return 1;})()`);
async function verdict(ev,url){const [said,on]=JSON.parse(await ev('JSON.stringify([[...__old.said],[...__old.on]])')),bad=[],look=[];
  for(const [n,w] of on)bad.push('the old plot is on: '+n+', '+w);
  for(const [t,[k,at,lines]] of said){const f=await where(url,lines[0]||1);if(NEW.test(f)||f==='social.js'&&/^[^♥]+ ♥ \d+$/.test(t))continue;   // (friendship is still counted: "Ezra Bell ♥ 1", and nothing else of social.js)
    (PLOT.test(f)?bad:look).push((PLOT.test(f)?'the old plot speaks: ':'')+f+', '+at+', '+k+': '+t);}
  return {bad,look};}
// timers run at once, and the game's own step by hand
const HAND=`window.__oldAll=1;const T=[],real=window.setTimeout;window.setTimeout=(f,ms)=>{if(typeof f==='function')T.push([ms||0,f]);return 0;};const run=()=>{for(let r=0;r<3;r++)for(const x of T.splice(0).sort((a,b)=>a[0]-b[0])){try{x[1]();}catch(e){}}};
  const tidy=()=>{const n=$('note');if(n&&!n.hidden)n.hidden=true;if(TK3.on)tk3End();if(typeof CUT3!=='undefined'&&CUT3.cur)cut3Skip();S.paused=false;S.mode='play';S.energy=S.energyMax;S.hp=S.hpMax;};`;
const attack=ev=>ev(`(()=>{${HAND}const out=[];const n=npcs.find(n=>n.def.id==='hale'),A={encPick:[],postRequest:[],rxOverheard:[.1],socialTalk:[n],ldOnTalk:[n],spMoveInNews:['mae'],gorePersonAdd:['coat',P.x+1,P.z],goreKillAdd:['deer',P.x+1,P.z],goreDecal:[P.x,P.z],goreSplat:[P.x,P.z],goreSight:[{kind:'deer'}],goreSightP:[{kind:'coat',person:1},0,'x'],
  horrorUpdate:[.1],hollowUpdate:[.1],jumpScare:['turn'],ruthUpdate:[.1],answerPhone:[],rgnTick:[.1],rgnOnce:['fen','x',3],w79pStart:[],w79pBOk:[],w79qOk:[],w79tOk:[],sgCurrent:[],mindUpdate2:[.1],mindInput:[1,0],mindBlackout:[],fakeDeath:[],mindNPCOver:[n,50,50],mindCropOver:[tiles[0],50,50],fearFumble:[.1,4],
  stStart:[],storyUpdate:[.1],stEnding:['taken'],st37Card:[3],dkExileAsk:[],sgPlay:[{id:'x',lines:[]}],sagaTick:[.1],lessonsUpdate:[.1],maeUpdate:[.1],openWard:[],rgForageRoll:[],levelUp:['farming',5],showLevelUps:[]};
  try{for(const [day,h] of [[5,14],[9,22]]){S.day=day;S.hour=h;S.bellRung=true;for(const [name] of OLD3){if(!A[name])continue;tidy();const f=O3_FN(name);const say0=__old.said.size;if(name==='showLevelUps')S.skPending=[['farming',5]];let r;try{r=f&&f(...A[name]);}catch(e){out.push(name+' threw '+e.message.slice(0,80));}
    run();for(let i=0;i<6;i++){if(S.mode!=='play'){out.push(name+' put the game in '+S.mode);S.mode='play';}update(1/30);}run();__oldAsk();if(!$('note').hidden)out.push(name+' opened a note');if(__old.said.size>say0){const L=[...__old.said].slice(say0);for(const [t,x] of L)x.push(name);}}
    tidy();const x0=S.skills.farming;addXP('farming',20000);if(!(S.skills.farming>x0))out.push('the skill does not count');newDay();run();update(1/30);run();__oldAsk();if(!$('lvlUp').hidden)out.push('the level-up panel');S.skills.farming=x0;}}finally{window.setTimeout=real;tidy();}
  return JSON.stringify(out);})()`.replace('O3_FN(name)','({'+['encPick','postRequest','rxOverheard','socialTalk','ldOnTalk','spMoveInNews','gorePersonAdd','goreKillAdd','goreDecal','goreSplat','goreSight','goreSightP','horrorUpdate','hollowUpdate','jumpScare','ruthUpdate','answerPhone','rgnTick','rgnOnce','w79pStart','w79pBOk','w79qOk','w79tOk','sgCurrent','mindUpdate2','mindInput','mindBlackout','fakeDeath','mindNPCOver','mindCropOver','fearFumble','stStart','storyUpdate','stEnding','st37Card','dkExileAsk','sgPlay','sagaTick','lessonsUpdate','maeUpdate','openWard','rgForageRoll','levelUp','showLevelUps'].join(',')+'})[name]'));
const days=(ev,a,b,calm)=>ev(`(()=>{${HAND}const out=[];try{for(let d=${a};d<=${b};d++){S.day=d-1;S.hour=23;S.room=null;tidy();newDay();run();S.room=null;
  for(let h=6.1;h<25.7;h+=.3){S.hour=h;tidy();M.v=${calm}?100:14;const k=Math.floor(h*10)%8,room=k===6?'cabin':k===7?'church':null,at=[[0,6],[70,10],[110,40],[-30,0],[190,20],[60,-30]][k%6];
   if(room&&ROOMS[room]){S.room=room;P.x=ROOMS[room].ox+ROOMS[room].w/2;P.z=ROOMS[room].oz+ROOMS[room].d-1;}else{S.room=null;P.x=at[0];P.z=at[1];}
   for(let i=0;i<10;i++){update(1/30);if(S.mode!=='play'&&i===9&&!(typeof CUT3!=='undefined'&&CUT3.cur))out.push('day '+d+' '+h.toFixed(1)+' the game is in '+S.mode);}run();__oldAsk();}}}catch(e){out.push('threw '+e.stack.slice(0,300));}finally{window.setTimeout=real;S.room=null;tidy();}return JSON.stringify([...new Set(out)].slice(0,8));})()`);
module.exports={watch,verdict,attack,days};
