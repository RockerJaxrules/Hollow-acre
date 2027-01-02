/* ================= playing together, one story for all pages (?v3=1, decisions 211, 227). What the older files do for co-op (net, coop, host, the mp files)
   goes on underneath; here is what the new game does differently.
   1. MEETING ONLY BY A FARM CODE. The valley everybody shared is gone: no line is opened until you open your farm or join one. On a farm's line nobody is
      heard, seen or told a thing until the host has let them in: the first time the host is asked; after that two keys, one kept by each side, say that it is
      the same friend, and the same host. Whatever arrives is cleaned of markup and measured before anything reads it (co3Guard, co3In).
   2. ONE STORY. The host's page holds it (S.v3) and decides. A friend's page shows a copy, starts nothing by itself, and asks: v3do {s, k, ...}. The host looks
      whether it can be so, counts it once, and sends the change with a running number: v3st {e, n, p:[[path, value]]}. Who misses a number asks for the whole
      story part (v3ask, v3all). v3ack says what came of a deed; until it's there, the deed is sent again.
   3. CHESTS are live, and the host settles them: v3sto. What you take is yours when the host has given it; what you put in comes back if it couldn't go in.
   4. The story's people stand and walk where the host's do (v3cast). The clock stays inside the hours of the story's moment on every page.
   Alone nothing of this runs, and nothing is asked from outside. ================= */
const CO3={in:new Map(),mem:new Map(),gate:new Map(),no:new Map(),n:0,ep:'',base:null,pend:new Map(),seq:0,ses:'',hold:0,any:0,cast:null,ling:{},by:null,told:null,snap:null,ghost:new Map(),outT:0,pre:null,askT:0,rate:new Map()};
const CO3_LIM={snap:6e6,v3all:3e6,mine:3e5,fog:3e5,world:2e5};
const CO3_MATE=new Set(['v3pr','tile','deb','tree','coin','world','fog','f2ent','mlprop','mlyes','mlno','story8']);   // what a friend may say to another friend; all else comes from the host
const CO3_OWN=['caught','caughtDay','hung','stared','voice','face'];   // (of the Keeper's nights: what happened to you, not to the farm)
const co3Live=()=>V3.on&&(HOST.role==='guest'?!!HOST.joined:HOST.role==='host'&&CO3.in.size>0);
const co3G=()=>V3.on&&HOST.role==='guest'&&!!HOST.joined;
const co3H=()=>V3.on&&HOST.role==='host'&&CO3.in.size>0;
const co3J=v=>v===undefined?undefined:JSON.parse(JSON.stringify(v));
const co3Obj=v=>!!v&&typeof v==='object'&&!Array.isArray(v);
const co3Rnd=n=>{const a=new Uint8Array(n);crypto.getRandomValues(a);return [...a].map(x=>x.toString(16).padStart(2,'0')).join('');};
const co3May=p=>HOST.role==='host'?CO3.in.has(p):HOST.role==='guest'&&((!!CO3.ok&&p===HOST.hostPeer)||CO3.mem.has(p));
const co3Who=()=>HOST.role==='host'?[...CO3.in.keys()]:HOST.role==='guest'&&CO3.ok?[...new Set([HOST.hostPeer,...CO3.mem.keys()])]:[];

// ================= 1. the line
// a line that leads nowhere until there is a code. (net.js and coop.js ask for it while the page is still being read: nothing in here may touch what stands above until it is used)
function co3Lobby(via){const no=()=>Promise.resolve();let cur=null;const L={net:!via,claude:!!via,co3:1,presence:no,emit:no,leave:no,on:()=>()=>{},peers:()=>[],connected:()=>true,
    onPeers(f){setTimeout(()=>{try{f({peers:[],joined:[],left:[],updated:[]});}catch(e){}},0);return ()=>{};},onConnection(f){setTimeout(()=>f(true),0);return ()=>{};},
    async join(n){await L.rejoin();if(!/^farm-host-[a-z0-9]{4,12}$/.test(n))return L;cur=co3Guard(via?await via.join(n):netRoom(n));return cur;},
    async rejoin(){const c=cur;cur=null;if(c)try{await c.leave();}catch(e){}return L;},get current(){return L;}};return L;}
// what comes in is taken apart and put together again: no markup, no odd keys, no end of it
function co3Clean(v,B,d){if(v===null||typeof v==='boolean')return v;if(typeof v==='number')return isFinite(v)?v:0;
  if(typeof v==='string'){B.n-=v.length+2;if(B.n<0)throw 0;return v.indexOf('<')<0&&v.indexOf('>')<0?v:v.replace(/<(?!\/?(?:b|i|em|p|h3|h4|small|br)>)[^>]*>?/gi,'').replace(/(^|[^a-z0-9])>/gi,'$1');}
  if(typeof v!=='object'||d>24)return null;B.n-=2;if(B.n<0)throw 0;if(Array.isArray(v))return v.map(x=>co3Clean(x===undefined?null:x,B,d+1));
  const o={};for(const k of Object.keys(v)){if(k==='__proto__'||k==='constructor'||k==='prototype'||k.length>80||/[<>]/.test(k))continue;if(v[k]===undefined)continue;B.n-=k.length+3;o[k]=co3Clean(v[k],B,d+1);}return o;}
const co3Str=(s,n)=>typeof s==='string'?s.replace(/[<>&"]/g,'').slice(0,n):'';
// who somebody is and where, as it may be shown
function co3Pres(d){const o={},num=k=>{if(typeof d[k]==='number'&&isFinite(d[k])&&Math.abs(d[k])<1e14)o[k]=d[k];};['v','x','z','vx','vz','day','rf','r2','fa','st','et','h','k3','s3'].forEach(num);
  o.n=clean(d.n);o.d=/^[NESW]$/.test(d.d)?d.d:'S';o.c=co3Str(d.c,12);o.r=typeof d.r==='string'&&Object.prototype.hasOwnProperty.call(ROOMS,d.r)?d.r:'';o.rh=co3Str(d.rh,12);o.pid=co3Str(d.pid,60);o.li=co3Str(d.li,24);
  if(typeof d.s==='string'&&d.s)o.s=d.s.replace(/[<>]/g,'').slice(0,120);if(typeof d.e==='string')o.e=co3Str(d.e,12);
  if(co3Obj(d.an))o.an={c:co3Str(d.an.c,16),d:clamp(+d.an.d||.6,.2,3),s:+d.an.s||0,dir:/^[NESW]$/.test(d.an.dir)?d.an.dir:o.d,k2:co3Str(d.an.k2,12)||undefined,h:co3Str(d.an.h,8)||undefined};
  const L=o.lk={};if(co3Obj(d.lk))for(const k of Object.keys(d.lk).slice(0,80)){const v=d.lk[k];if(/^\w{1,24}$/.test(k)&&(typeof v==='number'||typeof v==='string'&&v.length<60&&!/[<>&"]/.test(v)))L[k]=v;}return o;}
// a farm's line as the game sees it. Underneath, everybody with the code can hear a plain call; so the plain call is only the knock, and the rest goes to each friend by name
function co3Guard(r){const peers=new Map(),H={},subs=[],cb=[];let mine={},t=0,dirty=false,open=true;const G={name:r.name,net:!!r.net,claude:!!r.claude,raw:r,H,a:co3Rnd(8)};
  const me=()=>({peer:'me',by:null,isMe:true,sameTab:true,kind:'viewer',guest:false,presence:mine,updatedAt:Date.now()});
  const list=()=>[me(),...[...peers.values()].filter(p=>co3May(p.peer)||CO3.ghost.has(p.peer))];
  const fire=ch=>{const s=list();for(const f of cb)try{f({peers:s,joined:ch.j||[],left:ch.l||[],updated:ch.u||[]});}catch(e){}};G.fire=()=>fire({});
  const each=(k,d)=>{for(const p of co3Who())r.emit(k,d,p);},flush=()=>{t=0;if(dirty&&open){dirty=false;each('v3pr',mine);}};
  G.each=each;G.peersMap=peers;
  G.presence=p=>{const q=Object.assign({},mine);for(const k in p||{})if(p[k]===null)delete q[k];else q[k]=p[k];mine=q;dirty=true;if(!t)t=setTimeout(flush,50);return Promise.resolve();};
  G.hail=p=>{if(mine.n)r.emit('v3pr',mine,p);};
  G.onPeers=f=>{cb.push(f);setTimeout(()=>fire({j:[me()]}),0);return ()=>{const i=cb.indexOf(f);if(i>=0)cb.splice(i,1);};};G.onConnection=f=>r.onConnection(f,()=>{});G.connected=()=>true;G.peers=list;
  G.emit=(k,d,to)=>{if(!open)return Promise.resolve();
    if(k==='hello'){r.emit('hello',Object.assign({},d,{v3:1,id:co3Id(),a:G.a,in:CO3.ok?1:0}),to);return Promise.resolve();}
    if(k==='rehost'){r.emit(k,{code:HOST.code},to);return Promise.resolve();}
    if(k==='no3'){r.emit(k,d,to);return Promise.resolve();}
    if(k==='time')d=co3Time(d);if(k==='snap')d=co3Snap(d);
    if(to){if(co3May(to))r.emit(k,d,to);}else each(k,d);return Promise.resolve();};
  const hear=k=>{if(!subs.includes(k)){subs.push(k);r.on(k,m=>{try{co3In(G,k,m);}catch(e){}});}};
  G.on=(k,f)=>{(H[k]=H[k]||[]).push(f);hear(k);return ()=>{const i=H[k].indexOf(f);if(i>=0)H[k].splice(i,1);};};
  G.pass=(k,data,peer)=>{const m={topic:k,data,peer,isMe:false};for(const f of (H[k]||[]).slice())try{f(m);}catch(e){console.error('co3 '+k,e);}};
  G.seen=(p,d)=>{const q=co3Pres(d),was=peers.has(p),o={peer:p,by:null,isMe:false,sameTab:false,kind:'viewer',guest:false,presence:q,updatedAt:Date.now()};if(q.pid)for(const [k,g] of CO3.ghost)if(g.pid===q.pid){CO3.ghost.delete(k);peers.delete(k);}
    const gh=CO3.ghost.delete(p);peers.set(p,o);fire(was&&!gh?{u:[o]}:{j:[o]});};
  G.gone=(p,walks)=>{const q=peers.get(p),ok=co3May(p);if(!q){if(ok)fire({l:[{peer:p,isMe:false,presence:{}}]});co3Gone(p);return;}if(ok&&walks)co3Ghost(p,q);else peers.delete(p);if(ok)fire({l:[q]});co3Gone(p);};
  G.leave=()=>{open=false;cb.length=0;for(const k in H)H[k]=[];return r.leave?r.leave():Promise.resolve();};
  for(const k of ['hello','v3gate','v3key','v3wait','v3no','no3','rehost','bye','v3pr','v3do','v3sto','v3ok','v3ack','v3st','v3ask','v3all','v3cast','v3who','v3night'])hear(k);
  r.onPeers(ch=>{for(const p of ch.left||[])if(!p.isMe)G.gone(p.peer,true);});r.presence({k:1});return G;}
// what may be said to us, and by whom
function co3In(G,k,m){if(!m||m.isMe||!m.peer||!HOST.role)return;const p=m.peer,now=performance.now(),host=HOST.role==='host';
  let R=CO3.rate.get(p);if(!R||now-R.t>1000)CO3.rate.set(p,R={t:now,n:0});if(++R.n>400)return;
  let d;try{d=co3Clean(m.data,{n:CO3_LIM[k]||6e4},0);}catch(e){return;}
  if(k==='hello'){if(host)co3Knock(G,d,p);return;}if(k==='v3key'){if(host)co3Key(G,d,p);return;}
  if(k==='v3gate'){if(!host)co3Gate(G,d,p);return;}
  if(k==='v3wait'||k==='v3no'){if(!host&&!CO3.ok&&!HOST.joined)k==='v3no'?co3No(d):co3Waiting();else if(!host&&k==='v3no'&&p===HOST.hostPeer)co3No(d);return;}
  if(k==='no3'){if(!host&&!HOST.joined)G.pass(k,d,p);return;}
  if(k==='rehost'){if(!host&&d&&String(d.code||'').toUpperCase()===HOST.code&&p!==HOST.hostPeer)G.emit('hello',{n:myFarmName()},p);return;}   // (somebody says they're the host again: they have to show it, by our key)
  if(!co3May(p))return;if(!host&&p!==HOST.hostPeer&&!CO3_MATE.has(k))return;if(!host&&p===HOST.hostPeer)CO3.heard=now;if(host)CO3.in.get(p).h=now;
  if(k==='v3pr'){if(co3Obj(d)&&isFinite(d.x)&&isFinite(d.z))G.seen(p,d);return;}
  if(k==='bye'){if(host)G.gone(p,true);else if(p===HOST.hostPeer)G.pass(k,d,p);return;}
  if(k==='tile'&&!(co3Obj(d)&&Number.isInteger(d.i)&&d.i>=0&&d.i<tiles.length&&(d.c===null||co3Obj(d.c)&&Object.prototype.hasOwnProperty.call(SEEDS,d.c.type)&&isFinite(d.c.stage))))return;
  if(k==='coin'&&!(co3Obj(d)&&Number.isInteger(d.d)&&Math.abs(d.d)<=50000))return;
  if(k==='mine'){if(!co3Obj(d)||!co3Obj(d.p))return;const q=CO3.in.get(p);if(q){d.id=q.id;d.n=q.n;}}   // (each only their own bag)
  if(host){if(k==='v3do'||k==='v3sto')co3Do(G,d,p);else if(k==='v3ok')co3Ok(d,p);else if(k==='v3ask')co3Whole(G,p);else if(!/^v3|^(snap|time|npc|zzs|wx|mpw|mpay|who)$/.test(k))G.pass(k,d,p);return;}
  if(k==='v3ack')co3Ack(d);else if(k==='v3st')co3St(d);else if(k==='v3all')co3All(d);else if(k==='v3cast')CO3.cast=co3Obj(d)?Object.assign(d,{at:now}):null;else if(k==='v3night')co3Night(d);
  else if(k==='v3who'){if(co3Obj(d)&&Array.isArray(d.m)){const M=new Map();for(const q of d.m.slice(0,8))if(Array.isArray(q)&&typeof q[0]==='string')M.set(q[0],clean(q[1]));const add=[...M.keys()].filter(x=>!CO3.mem.has(x));CO3.mem=M;add.forEach(x=>G.hail(x));}}
  else if(k==='snap'){if(!d||!co3Obj(d.data)||!co3Obj(d.data.S)||!co3Obj(d.data.S.v3)||!Array.isArray(d.data.tiles)||!Array.isArray(d.data.altars))return;CO3.snap={e:String(d.v3e||''),n:d.v3n|0};G.pass(k,d,p);}
  else G.pass(k,d,p);}

// ---- the gate. The host: who knocks is either known by the key they were given, or the host is asked. The key itself goes over the line once, to that friend;
// after that each side only shows that it has it: a sum (SHA-256) of the key, a number each has just made up, and who is talking to whom. Heard by somebody else it's worth nothing
function co3Sum(t){const b=new TextEncoder().encode(t),K=co3Sum.K||(co3Sum.K=(()=>{const P=[],k=[],h=[];for(let n=2;P.length<64;n++)if(P.every(p=>n%p)){P.push(n);const f=x=>((x-Math.floor(x))*4294967296)|0;if(h.length<8)h.push(f(Math.sqrt(n)));k.push(f(Math.cbrt(n)));}return {k,h};})());
  const n=((b.length+8>>6)+1)*16,M=new Int32Array(n);b.forEach((c,i)=>M[i>>2]|=c<<(24-i%4*8));M[b.length>>2]|=128<<(24-b.length%4*8);M[n-1]=b.length*8;const H=K.h.slice(),w=new Int32Array(64),R=(x,c)=>x>>>c|x<<32-c;
  for(let o=0;o<n;o+=16){let [A,B,C,D,E,F,G,I]=H;for(let i=0;i<64;i++){if(i<16)w[i]=M[o+i];else{const x=w[i-15],y=w[i-2];w[i]=w[i-16]+(R(x,7)^R(x,18)^x>>>3)+w[i-7]+(R(y,17)^R(y,19)^y>>>10)|0;}
      const t1=I+(R(E,6)^R(E,11)^R(E,25))+(E&F^~E&G)+K.k[i]+w[i]|0,t2=(R(A,2)^R(A,13)^R(A,22))+(A&B^A&C^B&C)|0;I=G;G=F;F=E;E=D+t1|0;D=C;C=B;B=A;A=t1+t2|0;}[A,B,C,D,E,F,G,I].forEach((v,i)=>{H[i]=H[i]+v|0;});}
  return H.map(v=>(v>>>0).toString(16).padStart(8,'0')).join('');}
const co3Self=()=>{try{return CO.room.net&&window.HollowNet&&HollowNet.selfId||'';}catch(e){return '';}},co3Proof=(k,who,a,b,host,friend)=>co3Sum([k,who,a,b,CO.room.net?host:'',CO.room.net?friend:'',HOST.code].join('|'));
const co3Ids=()=>(S.fhKeys&&typeof S.fhKeys==='object'?S.fhKeys:(S.fhKeys={}));
function co3Id(){let id=CO3.pid?String(CO3.pid()||''):'';if(!/^[\w:.-]{5,60}$/.test(id)){const K='hollowFriendId';try{id=localStorage.getItem(K)||'';if(!/^[\w:.-]{5,60}$/.test(id)){id='f'+co3Rnd(8);localStorage.setItem(K,id);}}catch(e){id=CO3.tmpId||(CO3.tmpId='f'+co3Rnd(8));}}return id;}
const co3Room=()=>Math.max(1,Math.min(3,(S.world&&S.world.hands|0)||3));
function co3Knock(G,d,p){if(!co3Obj(d))return;if(!d.v3){G.raw.emit('no3',{host:NAME()||'',neu:true},p);return;}
  const id=typeof d.id==='string'&&/^[\w:.-]{5,60}$/.test(d.id)?d.id:'';if(!id)return;const now=performance.now(),q=CO3.in.get(p);
  const K=co3Ids()[id];
  if(q){if(q.id!==id||now-q.t<1500)return;q.t=now;d.id=id;d.n=q.n;if(d.in){G.pass('hello',d,p);return;}   // (asks again: here is the farm)
    if(!K)return;if(q.neu){G.raw.emit('v3gate',{k:K.k,neu:1},p);return;}const a=co3Str(d.a,40),c=co3Rnd(8);CO3.gate.set(p,{id,d,t:now,key:1,a,c});G.raw.emit('v3gate',{c,p:co3Proof(K.k,'host',a,c,co3Self(),p)},p);return;}   // (in, as far as we know, but they don't know it: the word was lost, or their line was)
  const off=CO3.no.get(id);if(off&&(off===Infinity||now<off)||(S.fhNo||{})[id]){G.raw.emit('v3no',{why:(S.fhNo||{})[id]?'sent':'no'},p);return;}
  const W=CO3.gate.get(p);d.id=id;d.n=clean(d.n);if(d.n in {})d.n='Farmhand';
  const a=co3Str(d.a,40);if(K&&K.k&&!(W&&W.lost)){const c=W&&W.key&&W.a===a?W.c:co3Rnd(8);CO3.gate.set(p,{id,d,t:now,key:1,a,c});G.raw.emit('v3gate',{c,p:co3Proof(K.k,'host',a,c,co3Self(),p)},p);return;}
  if(CO3.in.size>=co3Room()){G.raw.emit('v3no',{why:'full'},p);return;}
  if(!W&&[...CO3.gate.values()].filter(w=>!w.key).length>=4)return;
  CO3.gate.set(p,{id,n:clean(d.n),d,t:now,lost:W&&W.lost});G.raw.emit('v3wait',{},p);co3Card();}
function co3Key(G,d,p){const W=CO3.gate.get(p);if(!W||!co3Obj(d))return;const K=co3Ids()[W.id];if(d.lost){W.lost=1;W.key=0;co3Knock(G,W.d,p);return;}if(W.key&&K&&typeof d.p==='string'&&d.p===co3Proof(K.k,'friend',W.a,W.c,co3Self(),p))co3Admit(p);}
function co3Admit(p,neu){const G=CO.room,W=CO3.gate.get(p);if(!W||!G||!G.raw)return;CO3.gate.delete(p);if(CO3.in.size>=co3Room()&&![...CO3.in.values()].some(q=>q.id===W.id)){G.raw.emit('v3no',{why:'full'},p);co3Card();return;}
  for(const [o,q] of [...CO3.in])if(q.id===W.id){G.peersMap.delete(o);CO3.in.delete(o);delete HOST.members[o];}   // (the same friend on a new line)
  if(!CO3.in.size){CO3.base=null;if(!CO3.ep)CO3.ep=co3Rnd(4);}co3Flush();
  if(neu){const k=co3Ids()[W.id]={k:co3Rnd(20),n:W.n};G.raw.emit('v3gate',{k:k.k,neu:1},p);}
  const q={id:W.id,n:W.n||clean(W.d.n),t:performance.now(),neu:neu?1:0,h:performance.now()};CO3.in.set(p,q);if(!CO3.base)CO3.base=co3J(co3Out());G.hail(p);G.pass('hello',W.d,p);q.n=HOST.members[p]||q.n;co3Names();co3Card();try{saveGame(true);}catch(e){}}
function co3Turn(p,ban){const G=CO.room,W=CO3.gate.get(p),q=CO3.in.get(p),id=(W||q||{}).id;if(!id||!G||!G.raw)return;CO3.gate.delete(p);if(ban){(S.fhNo=S.fhNo||{})[id]=1;delete co3Ids()[id];}else CO3.no.set(id,performance.now()+60000);
  G.raw.emit('v3no',{why:ban?'sent':'no'},p);if(q){G.gone(p,true);toast(`${q.n} has gone home. Their key doesn’t fit your gate any more.`,3.4);}co3Card();}
const co3Names=()=>{const G=CO.room;if(HOST.role==='host'&&G&&G.each)G.each('v3who',{m:[...CO3.in].map(([p,q])=>[p,HOST.members[p]||q.n])});};
function co3Gone(p){CO3.gate.delete(p);const q=CO3.in.get(p);if(q){CO3.in.delete(p);delete HOST.members[p];for(const [k,L] of co3Held(q.id))co3Back(k,L);co3Names();if(!CO3.in.size){CO3.base=null;CO3.any=0;}}CO3.mem.delete(p);co3Card();}
// the small card: somebody is at the gate. It waits for you, and nothing waits for it
function co3Card(){let c=$('co3Gate');const W=HOST.role==='host'?[...CO3.gate].find(([p,w])=>!w.key):null;if(!W){if(c)c.remove();return;}
  if(!c){c=document.createElement('div');c.id='co3Gate';c.style.cssText='position:fixed;left:50%;top:calc(env(safe-area-inset-top,0px) + 132px);transform:translateX(-50%);z-index:58;box-sizing:border-box;width:min(360px,90vw);padding:12px 14px;text-align:center;font:15px/1.4 "Hollow Pixel",monospace;color:#f4e6c8;background:#2a1a0e;box-shadow:0 0 0 2px #1a0e06,inset 0 0 0 2px #b8521c,6px 6px 0 rgba(0,0,0,.4)';
    const b=document.createElement('b'),r=document.createElement('div');b.style.cssText='display:block;color:#ffd27a;margin-bottom:10px';r.style.cssText='display:flex;gap:8px;justify-content:center';
    for(const [t,f] of [['Let them in',()=>co3Admit(c.p,1)],['Not now',()=>co3Turn(c.p)]]){const k=document.createElement('button');k.className='btn';k.textContent=t;k.style.cssText='min-height:42px;padding:6px 14px';k.onclick=f;r.appendChild(k);}c.append(b,r);document.body.appendChild(c);SFX.thud&&SFX.thud(0,.25);}
  c.p=W[0];const was=Object.values(co3Ids()).some(k=>k&&k.n===W[1].n);c.firstChild.textContent=was?`Somebody is at your gate who says they’re ${W[1].n}, but not with the key ${W[1].n} had.`:`${W[1].n} is at your gate, with your farm code.`;}
// a friend: the keys of the farms you've been let in to
const co3Keys=v=>{const K=SAVE_KEY+'|keys';try{if(v){localStorage.setItem(K,JSON.stringify(v));return v;}return JSON.parse(localStorage.getItem(K)||'{}')||{};}catch(e){return v||{};}};
function co3Gate(G,d,p){if(!co3Obj(d))return;const A=co3Keys(),K=A[HOST.code];
  if(d.neu){if(typeof d.k!=='string'||d.k.length<20||CO3.ok)return;const take=()=>{if(CO3.ok||HOST.role!=='guest')return;const B=co3Keys();B[HOST.code]={k:d.k};const L=Object.keys(B);if(L.length>20)delete B[L[0]];co3Keys(B);co3Pin(p);G.emit('hello',{n:myFarmName()},p);};
    if(K&&K.k!==d.k)setTimeout(take,2500);else take();return;}   // (we had a key here, and this host doesn't show it: whoever does show it comes first)
  if(!K||!K.k){G.raw.emit('v3key',{lost:1},p);return;}if(typeof d.p==='string'&&typeof d.c==='string'&&d.p===co3Proof(K.k,'host',G.a,d.c,p,co3Self())){if(!CO3.ok||p!==HOST.hostPeer)co3Pin(p);G.raw.emit('v3key',{p:co3Proof(K.k,'friend',G.a,d.c,p,co3Self())},p);}}
function co3Pin(p){HOST.hostPeer=p;CO3.ok=true;CO3.heard=performance.now();CO3.mem.clear();CO3.cast=null;CO3.nope=null;if(!HOST.joined)co3Cover('The gate’s open.','In you go.');try{CO.room.fire();CO.room.hail(p);}catch(e){}}
// the page a friend waits on: the title's valley, and one card that says how things stand and has the way home on it
function co3Cover(h,t){let c=$('co3Wait');if(!c){c=document.createElement('div');c.id='co3Wait';c.style.cssText='position:fixed;inset:0;z-index:60;display:grid;place-items:center;background:#0c0a12';
    try{const v=$('title3Cv');if(v&&v.width){const k=document.createElement('canvas');k.width=v.width;k.height=v.height;k.getContext('2d').drawImage(v,0,0);k.style.cssText='position:absolute;inset:0;width:100%;height:100%;object-fit:cover;image-rendering:pixelated;filter:brightness(.55)';c.appendChild(k);}}catch(e){}
    const q=document.createElement('div'),b=document.createElement('b'),p=document.createElement('div'),k=document.createElement('button');q.className='c';q.setAttribute('data-modal','');q.style.cssText='position:relative;box-sizing:border-box;width:min(380px,88vw);padding:16px 18px;text-align:center;background:#2a1a0e';
    b.style.display='block';p.style.margin='6px 0 12px';k.className='btn';k.textContent='Go home';k.onclick=()=>{HOST.role=null;location.reload();};q.append(b,p,k);c.appendChild(q);document.body.appendChild(c);c.say=(h,t)=>{b.textContent=h;p.textContent=t;};}c.say(h,t);}
function co3Waiting(){CO3.knock=performance.now();if(!HOST.joined)co3Cover('You’re at the gate.','It’s the right code. Your friend only has to let you in, this first time.');}
function co3No(d){const w=d&&d.why;if(CO3.over)return;CO3.over=1;const was=HOST.joined;if(was)try{guestPersist();}catch(e){}mpLastFarm(null);if(w==='sent'){const K=co3Keys();delete K[HOST.code];co3Keys(K);}
  const say=w==='full'?'There’s no room on that farm just now.':w==='sent'?'That gate is closed to you.':'Not just now, they say.';if(was)toast(say+' You head home.',3.4);else co3Cover(say,'You head home.');HOST.role=null;S.mode='paused';setTimeout(()=>location.reload(),3000);}
async function co3Join(code){co3Cover('Looking for the farm…',`Farm code ${code}.`);HOST.role='guest';HOST.code=code;HOST.joined=false;CO3.ok=false;CO3.over=0;const own=readSave();HOST.ownPersonal=own?Object.fromEntries(PERSONAL.filter(k=>own.S[k]!==undefined).map(k=>[k,own.S[k]])):null;
  if(own){const v=own.S.v3||{};HOST.ownPersonal.v3me={bag:(v.store||{}).bag||{}};}else{for(const k in S.seeds)S.seeds[k]=0;S.basket=[];S.water=0;S.sel='turnip';}
  await coopJoin('host-'+code.toLowerCase());hostWire();let n=0;const say=()=>{try{CO.room.emit('hello',{n:myFarmName()});}catch(e){}};
  const t=setInterval(()=>{if(HOST.joined||HOST.role!=='guest'){clearInterval(t);return;}const at=CO3.knock&&performance.now()-CO3.knock<12000;
    if(!at&&n++>15){clearInterval(t);if(HOST.fromCont){try{sessionStorage.setItem('hollowContOffline',code);}catch(e){}co3Cover('That farm isn’t open right now.','You head home. Continue will try it again next time.');}else co3Cover('Nobody answers.','Check the code, and that your friend is playing. You head home.');setTimeout(()=>{HOST.role=null;location.reload();},3200);return;}say();},2000);say();}

// ================= 2. the story
// the part of it that is the farm's (what is each player's own stays out)
function co3Out(w){const v=w||S.v3||{},o={};for(const k in v){const q=v[k];if(k==='v'||!q||typeof q!=='object')continue;
    if(k==='store'){const T={};for(const t of q.things||[])if(t&&t.id!==undefined&&!t.tmp)T['#'+t.id]=t;o.store=T;}
    else if(k==='keep'){const c=Object.assign({},q);for(const x of CO3_OWN)delete c[x];o.keep=c;}else if(k==='chap'){const c=Object.assign({},q);delete c.cur;delete c.pin;o.chap=c;}else if(k==='house'){const c=Object.assign({},q);delete c.t;o.house=c;}else o[k]=q;}return o;}   // (house.t: how far this page's own clock has got with the night)
function co3Diff(a,b,p,o){if(a===b)return o;if(co3Obj(a)&&co3Obj(b)&&p.length<7&&!(p[0]==='store'&&p.length>1)){for(const k in a)if(a[k]!==undefined)co3Diff(a[k],b[k],p.concat(k),o);for(const k in b)if(b[k]!==undefined&&a[k]===undefined)o.push([p.concat(k)]);}
  else if(JSON.stringify(a)!==JSON.stringify(b))o.push([p,co3J(a===undefined?null:a)]);return o;}
const co3Get=(o,p)=>{for(const k of p){if(!o||typeof o!=='object'||!Object.prototype.hasOwnProperty.call(o,k))return undefined;o=o[k];}return o;};
function co3Put(o,p,v){for(let i=0;i<p.length-1;i++){const k=p[i];if(!o[k]||typeof o[k]!=='object')o[k]={};o=o[k];}const k=p[p.length-1];if(v===undefined)delete o[k];else o[k]=v;}
// the host: what has changed since the last word, with its number
function co3Flush(){if(!co3H()||!CO.room||!CO.room.each)return;if(!CO3.base){CO3.base=co3J(co3Out());return;}const o=co3Diff(co3Out(),CO3.base,[],[]);if(!o.length)return;for(const [p,v] of o)co3Put(CO3.base,p,co3J(v));CO3.n++;CO.room.each('v3st',{e:CO3.ep,n:CO3.n,p:o});}
function co3Snap(d){co3Flush();if(!CO3.ep)CO3.ep=co3Rnd(4);const q=Object.assign({},d,{v3e:CO3.ep,v3n:CO3.n}),s=q.data&&q.data.S;if(s)for(const k of ['fhKeys','fhNo','fhDid','farmhands','v3me'])delete s[k];return q;}
function co3Whole(G,p){const q=CO3.in.get(p),now=performance.now();if(!q||now-(q.w||0)<400)return;q.w=now;co3Flush();G.emit('v3all',{e:CO3.ep,n:CO3.n,v:co3Out()},p);}
// a friend: the word, in its order
function co3Ask(){const now=performance.now();if(now-CO3.askT<700)return;CO3.askT=now;try{CO.room.emit('v3ask',{},HOST.hostPeer);}catch(e){}}
function co3St(d){if(!co3G()||!co3Obj(d)||!Array.isArray(d.p)||!CO3.base)return;if(d.e!==CO3.ep){co3Ask();return;}if(!d.p.length){if(d.n>CO3.n)co3Ask();return;}if(d.n<=CO3.n)return;if(d.n!==CO3.n+1){co3Ask();return;}
  CO3.n=d.n;for(const q of d.p)if(Array.isArray(q)&&Array.isArray(q[0])&&q[0].length)co3Set(q[0].map(String),q.length>1?q[1]:undefined);co3After();}
function co3All(d){if(!co3G()||!co3Obj(d)||!co3Obj(d.v)||!co3Obj(d.v.story))return;CO3.ep=String(d.e);CO3.n=d.n|0;const o=co3Diff(d.v,co3Out(),[],[]);CO3.base=co3J(d.v);for(const [p,v] of o)co3Set(p,v);co3After();}
const co3Mine=p=>{for(const w of CO3.pend.values())for(const q of w.paths||[])if(q.every((k,i)=>p[i]===undefined||k===p[i]))return true;return false;};   // (I've said something about this myself, and it isn't settled)
function co3Set(p,v){co3Put(CO3.base,p,co3J(v));if(!co3Mine(p))co3Here(p,co3J(v));}
function co3Here(p,v){if(p[0]==='store'){co3Thing(p[1],v);return;}if(p.length===1){if(v!==undefined)S.v3[p[0]]=Object.assign(p[0]==='keep'?co3Keep():p[0]==='chap'?{cur:(S.v3.chap||{}).cur,pin:(S.v3.chap||{}).pin}:{},v);return;}if(p[0]==='keep'&&CO3_OWN.includes(p[1]))return;co3Put(S.v3,p,v);if(p[1]==='tools')CO3.bar=1;}
const co3Keep=()=>{const k=(S.v3||{}).keep||{},o={};for(const x of CO3_OWN)if(k[x]!==undefined)o[x]=k[x];return o;};
function co3After(){if(typeof CP3!=='undefined')CP3.gt=0;if(typeof KP3!=='undefined')KP3.chipK='';if(CO3.bar){CO3.bar=0;try{syncSlots();renderHotbar();}catch(e){}}co3Stage();}
// ---- the friend asks. What's asked is sent again until there's an answer
function co3Send(m,cb,paths,k){if(!CO3.ses)CO3.ses=co3Rnd(5);const s=CO3.ses+'.'+(++CO3.seq),w={m:Object.assign({s},m),k:k||'v3do',cb,paths:paths||[],t:performance.now(),n:0};CO3.pend.set(s,w);try{CO.room.emit(w.k,w.m,HOST.hostPeer);}catch(e){}if(w.k==='v3sto')co3Air();return s;}
function co3Ack(d){if(!co3Obj(d)||typeof d.s!=='string')return;const w=CO3.pend.get(d.s),a=co3Obj(d.a)?d.a:{};if(a.hold)for(const t of [0,500,2000])setTimeout(()=>{try{CO.room.emit('v3ok',{s:d.s},HOST.hostPeer);}catch(e){}},t);if(!w)return;CO3.pend.delete(d.s);if(w.k==='v3sto')co3Air(1);
  if(a.n>CO3.n)co3Ask();else for(const p of w.paths)if(!co3Mine(p))co3Here(p,co3J(co3Get(CO3.base,p)));if(w.cb)try{w.cb(a);}catch(e){console.error('co3',e);}co3After();}
// (what I've sent to a chest, or asked from one, and not heard about is written down: if the page closes now, it's asked about when I'm back on that farm, and is neither lost nor twice there)
function co3Air(now){const L=[];for(const w of CO3.pend.values())if(w.k==='v3sto'&&/^(in|out)$/.test(w.m.k))L.push(w.m);const K=co3Keys(),k=K[HOST.code];if(k&&(L.length||k.air)){if(L.length)k.air=L;else delete k.air;co3Keys(K);}clearTimeout(CO3.airT);CO3.airT=setTimeout(()=>{if(HOST.role==='guest'&&HOST.joined)guestPersist();},now?600:1500);}
function co3Land(){const k=co3Keys()[HOST.code];for(const m of k&&Array.isArray(k.air)?k.air:[])if(m&&m.s&&!CO3.pend.has(m.s))CO3.pend.set(m.s,{m,k:'v3sto',paths:[],t:0,n:0,cb:a=>{if(m.k==='in'){if(!a.ok)sto3In(m.L);}else if(a.ok&&a.L&&a.L.n>0)sto3In(a.L);}});}
// what the game has changed on this page, as deeds: each part of the story for itself, so that all of it counts or none
function co3Deeds(){const o=co3Diff(co3Out(),CO3.base,[],[]).filter(([p])=>p[0]!=='store'&&!(p[0]==='story'&&/^(beat|step)$/.test(p[1]))&&!co3Mine(p)),T={};
  for(const [p,v] of o){if(p.length<2&&(!S.v3[p[0]]||CO3.base[p[0]]))continue;const k=p[0]==='story'||p[0]==='chap'?p.slice(0,3).join('/'):p[0]==='keep'?p.slice(0,2).join('/'):p[0];(T[k]=T[k]||[]).push([p,co3J(co3Get(CO3.base,p)),v===undefined?null:v]);}return T;}
function co3Tell(){const T=co3Deeds(),N=CO3.nope||(CO3.nope={}),now=performance.now();for(const k in T){const j=JSON.stringify(T[k].map(q=>q[2]));if(N[k]&&N[k].j===j&&now-N[k].t<5000)continue;N[k]={j,t:now};co3Send({k:'set',p:T[k].slice(0,60)},k==='story/f/tied'?a=>{if(!a.ok)co3Untie();}:null,T[k].map(q=>q[0]));}}
const co3Untie=()=>{if(inv('kindling')>0)takeInv('kindling',1);};   // (somebody tied it before you: there's one bundle)

// ---- the host looks at what a friend has done
const CO3_NO={};
const co3Flag=/^(earth|note|stove|lamp|coat|book|hook|wake|map|will|turned|road|tied)$/,co3At=(a,b)=>{const i=ST3.b?ST3_BY[st3S().beat].i:0;return i>=ST3_BY[a].i&&(!b||i<=ST3_BY[b].i);};
const CO3_WHEN={earth:()=>co3At('earth','earth'),note:()=>co3At('lane'),stove:()=>!!st3S().f.note,lamp:()=>!!st3S().f.stove,coat:()=>co3At('house'),book:()=>co3At('house'),wake:()=>co3At('follow','wake'),map:()=>co3At('wake2','wake2'),will:()=>co3At('dusk','dusk'),turned:()=>co3At('goes'),road:()=>co3At('car','car'),tied:()=>(st3S().f.logs||0)>=5};
function co3Fit(v){const s=JSON.stringify(v);return s!==undefined&&s.length<6000;}
function co3Rule(p,cur,old,v){const [a,b,c]=p,J=JSON.stringify,num=Number.isFinite;
  if(a==='story'){
    if(b==='f'&&p.length===3){if(co3Flag.test(c))return v===1&&(cur||!CO3_WHEN[c]||CO3_WHEN[c]())?(c==='tied'&&cur?CO3_NO:1):CO3_NO;
      if(/^hi_/.test(c))return v===1&&TK3_WAKE_SIX.includes(c.slice(3))&&co3At('wake','wake2')?1:CO3_NO;if(/^fo_(mae|pip)$/.test(c))return num(v)?Math.max(cur|0,Math.min(99,v|0)):CO3_NO;
      if(/^cut_/.test(c))return v===1&&(CUT3.scenes[c.slice(4)]||TK3_SCN[c.slice(4)])?1:CO3_NO;
      if(c==='logs'){const k=(v|0)-(old|0);return num(v)&&k>=1&&k<=3&&co3At('split')&&st3S().tools.axe?Math.min(5,(cur|0)+k):CO3_NO;}return CO3_NO;}
    if(b==='odd'&&p.length===2&&Array.isArray(v)){const o=(cur||[]).slice();for(const x of v.slice(0,60))if(typeof x==='string'&&/^[a-z_0-9]{2,24}$/.test(x)&&!o.includes(x)&&o.length<60)o.push(x);return o;}
    if(b==='kept'&&p.length===3)return cur?cur:num(v)&&/^[a-z_]{2,20}$/.test(c)&&(c==='agnes'?co3At('agnes3'):cp3Ch()>=2)?S.day:CO3_NO;
    if(b==='tools')return co3At('tools')&&(p.length===2?co3Obj(v)&&Object.keys(v).every(k=>/^(hoe|can|pick|axe|rod)$/.test(k)&&v[k]===1)&&!(cur&&Object.keys(cur).some(k=>!v[k])):/^(hoe|can|pick|axe)$/.test(c)&&v===1)?v:CO3_NO;
    return CO3_NO;}
  if(J(cur===undefined?null:cur)===J(v===undefined?null:v))return cur;
  if(a==='keep'){if(b==='lamp'&&p.length===3){if(c==='lit')return v===0||v===1?v:CO3_NO;if(c==='oil')return num(v)&&v>(cur||0)&&v<=KP3_FULL?v:CO3_NO;if(c==='can')return num(v)&&v>=0&&v<=40?clamp((cur|0)+(v-(old|0)),0,40):CO3_NO;return CO3_NO;}
    if(b==='b'){if(p.length===2)return co3Obj(v)&&v.day===S.day&&num(v.m)?{day:S.day,m:((cur&&cur.day===S.day?cur.m:0)|v.m)&255}:CO3_NO;if(c==='m')return num(v)&&cur!==undefined?(cur|v)&255:CO3_NO;return c==='day'&&v===S.day?v:CO3_NO;}
    if(b==='share'&&p.length===2)return co3Obj(v)&&v.day===S.day&&!(cur&&cur.day===S.day&&cur.laid)?{day:S.day,kind:co3Str(v.kind,24),laid:co3Str(String(v.laid||''),24)}:CO3_NO;
    if(!/^(share|seen|said|bdoor|round)$/.test(b))return CO3_NO;}
  else if(a==='chap'){const s=cp3S();if(!/^(q|f|seen|jobs|house)$/.test(b)||p.length<3)return CO3_NO;
    if(b==='q'){const st=s.q[c],q=st&&cp3All().find(x=>x.id===c),t=q&&q.steps[st.i],k=p[3];if(!t||p.length!==4)return CO3_NO;if(k==='m')return num(v)?(cur|v)&0xffff:CO3_NO;if(k==='n')return num(v)&&v>(old|0)&&v-(old|0)<=20?Math.min(t.n||99,(cur|0)+v-(old|0)):CO3_NO;return CO3_NO;}}
  else if(a==='store'||a==='v'||!/^[a-z]{2,12}$/.test(a)||cur===undefined&&p.length<2&&(!co3Obj(v)||Object.keys(S.v3).length>40))return CO3_NO;   // (the other parts, and any that come later: whoever saw it as it is may change it)
  if(!co3Fit(v===undefined?null:v))return CO3_NO;
  if(J(cur===undefined?null:cur)!==J(old===undefined?null:old))return num(cur)&&num(old)&&num(v)&&Math.abs(v-old)<=1000?cur+v-old:CO3_NO;
  if(cur!==undefined&&cur!==null&&v!==null&&(typeof cur!==typeof v||Array.isArray(cur)!==Array.isArray(v)))return CO3_NO;return v===null&&cur!==undefined&&cur!==null&&p.length>2?undefined:v;}
function co3Apply(L){if(!Array.isArray(L)||L.length>80)return false;const out=[];for(const q of L){if(!Array.isArray(q)||!Array.isArray(q[0])||!q[0].length||q[0].length>7||!q[0].every(k=>typeof k==='string'&&k.length<61))return false;
    const p=q[0],cur=co3Get(S.v3,p),v=co3Rule(p,cur,q[1]===null?undefined:q[1],q[2]===undefined?null:q[2]);if(v===CO3_NO)return false;out.push([p,v]);}
  for(const [p,v] of out)co3Put(S.v3,p,co3J(v));return true;}
// the story's moments, one after the other, and what has to be so before the next
const co3Near=(q,a,r)=>!!q&&!!a&&!q.r&&Math.hypot(q.x-a.x,q.z-a.z)<r;
const CO3_NEXT={up:q=>co3Near(q,ST3_P.grave(),16),earth:q=>!!st3S().f.earth&&co3Near(q,ST3_P.grave(),16),chin:q=>!!q&&!q.r,follow:q=>q.r==='store',wake:q=>q.r==='store'&&st3Hi()>=3,wake2:q=>q.r==='store',lane:q=>co3Near(q,ST3_P.lane(),22)||co3Near(q,ST3_P.door(),26),
  house:()=>!!(st3S().f.stove&&st3S().f.book&&st3Lit()),truck:q=>co3Near(q,ST3_P.truck(),16),tools:q=>!!st3S().tools.axe&&co3Near(q,ST3_P.shed(),12),grow:()=>{const g=st3Grown();return g.p>=9&&g.w>=9;},goes:()=>true,split:()=>!!st3S().f.tied,dusk:q=>!!st3S().f.will&&co3Near(q,ST3_P.porch(),16),
  prints:q=>co3Near(q,st3PrintEnd(),14),car:q=>!!st3S().f.road,towed:q=>q.r==='store',agnes3:()=>!!st3S().kept.agnes};
const co3At2=a=>Array.isArray(a)&&isFinite(a[0])&&isFinite(a[1])&&typeof a[0]==='number'?{x:+a[0],z:+a[1],d:/^[NESW]$/.test(a[2])?a[2]:'S',r:typeof a[3]==='string'&&Object.prototype.hasOwnProperty.call(ROOMS,a[3])?a[3]:''}:null;   // (where they stood when they did it)
const co3Of=p=>{const q=(CO.peers||[]).find(x=>x.peer===p);return q&&q.presence;};
function co3Deed(d,p,who){
  if(d.k==='set')return {ok:co3Apply(d.p)?1:0};
  if(d.k==='go'){const s=st3S(),a=ST3_BY[d.from],b=ST3_BY[d.to],c=ST3_BY[s.beat];if(!a||!b||!c||b.i!==a.i+1)return {ok:0};if(c.i>=b.i)return {ok:0,late:1};if(c!==a)return {ok:0};
    const was=co3J(s),f=CO3_NEXT[a.id],q=co3At2(d.at)||co3Of(p)||{r:'?'};if(Array.isArray(d.p)&&d.p.length&&!co3Apply(d.p))return {ok:0,late:d.p.some(q=>q&&q[0]&&q[0][2]==='tied')&&s.f.tied?1:0};
    if(!f||!f(q)){S.v3.story=was;return {ok:0};}co3Beat(b.id,q);return {ok:1};}   // (all of it, or none)
  if(d.k==='step'){const st=co3Get(cp3S().q,[String(d.q)]),q=st&&cp3All().find(x=>x.id===d.q);if(!q||st.i!==d.i)return {ok:0,late:1};const t=q.steps[st.i];co3As(co3Of(p),()=>{cp3Fx(co3Fx(t&&t.fx,true),q);if(cp3S().q[q.id])cp3At(q,st.i+1);});return {ok:1};}
  return co3Chest(d,who);}
const co3Did=id=>{const D=S.fhDid&&typeof S.fhDid==='object'?S.fhDid:(S.fhDid={});return Array.isArray(D[id])?D[id]:(D[id]=[]);};
function co3Do(G,d,p){const q=CO3.in.get(p);if(!q||!co3Obj(d)||typeof d.s!=='string'||!/^[a-f0-9]{4,20}\.\d{1,9}$/.test(d.s))return;const D=co3Did(q.id),was=D.find(x=>x[0]===d.s);
  if(was){G.emit('v3ack',{s:d.s,a:was[1]},p);return;}let a={ok:0};try{a=co3Deed(d,p,q)||a;}catch(e){console.error('co3',e);}co3Flush();a.n=CO3.n;if(d.k!=='set'&&!CO3.svT)CO3.svT=setTimeout(()=>{CO3.svT=0;try{if(HOST.role==='host'&&S.mode==='play')saveGame(true);}catch(e){}},1500);D.push([d.s,a]);if(D.length>40)D.shift();G.emit('v3ack',{s:d.s,a},p);}
function co3Ok(d,p){const q=CO3.in.get(p);if(!q||!co3Obj(d))return;const x=co3Did(q.id).find(x=>x[0]===d.s);if(x&&x[1].hold){delete x[1].hold;}}
// (what was lifted out for somebody and never reached them goes back)
const co3Held=id=>co3Did(id).filter(x=>x[1]&&x[1].hold&&x[1].L).map(x=>{const a=x[1];delete a.hold;const L=a.L,t=a.t;a.L={key:L.key,n:0};return [t,L];});
function co3Back(t,L){const T=sto3Boxes().find(x=>x.id===t);if(!(T&&sto3PutLoad(T,L))&&!sto3Stow(L))sto3In(L);sto3Dirty();}

// (what a finished step does to the farm, and what it puts in the hand of whoever finished it)
const CO3_FARM=new Set(['days','flag','mark','teach','odd','kept','names','date','open','trip','card','chapter','sleep','hour']),co3Fx=(f,farm)=>{if(!f)return null;const o={};for(const k in f)if(CO3_FARM.has(k)===farm)o[k]=f[k];return o;};

// ---- a moment of the story on this page: set out when nothing else is going on in front of you
const co3Free=()=>S.mode==='play'&&!ST3.busy&&!TK3.on&&!(typeof CUT3!=='undefined'&&CUT3.cur);
function co3As(q,f){if(!q||!isFinite(q.x))return f();const k=[P.x,P.z,P.dir,P.fx,P.fz,S.room],v=DIRV[q.d]||DIRV.S;P.x=q.x;P.z=q.z;P.dir=q.d||'S';P.fx=v[0];P.fz=v[1];S.room=q.r||null;try{return f();}finally{[P.x,P.z,P.dir,P.fx,P.fz,S.room]=k;}}
function co3Seen(x,z,m){m=m||0;const X=sx(x),Y=sz(z);for(const p of others()){const q=p.presence;if(!q.r&&x<400&&Math.abs(X-sx(q.x))<VW/2+m&&Math.abs(Y-sz(q.z))<VH/2+m)return true;if(q.r&&ROOMS[q.r]&&Math.abs(x-ROOMS[q.r].ox)<24&&Math.abs(z-ROOMS[q.r].oz)<20)return true;}return false;}
function co3Beat(id,p){const s=st3S();s.beat=id;s.step=ST3_BY[id].step;CO3.by=p||null;co3Stage();setTimeout(st3Save,0);}
const co3View=()=>{const o={};for(const id in ST3.cast){const c=ST3.cast[id];if(CO3.seen0(c.x,c.z,30)&&(S.room?st3InRoom(c.x):c.x<400))o[id]=Object.assign({},c);}return o;};
function co3Stage(){if(!co3Live()||!st3Has())return;const s=st3S(),b=ST3_BY[s.beat];if(!b||ST3.b===b||!co3Free())return;const g=co3G();
  if(g&&!(CO3.cast&&CO3.cast.b===b.id)){CO3.want=CO3.want&&CO3.want.b===b.id?CO3.want:{b:b.id,t:performance.now()};if(performance.now()-CO3.want.t<1500)return;}
  const was=CO3.told||(ST3.b&&ST3.b.step),A=co3View(),from=ST3.b&&ST3.b.id,by=CO3.by,t0=ST3.truck;CO3.by=null;CO3.want=null;ST3.b=b;ST3.t=0;ST3.near={};CO3.any++;
  try{if(g){ST3.near.horn=1;if(t0&&t0.st)ST3.truck=null;b.stage&&b.stage(true);}else co3As(by,()=>{if(b.id==='split')st3TruckOut();if(b.id==='bed'&&ST3.cast.hale)st3HaleGoes();b.stage&&b.stage(false);});ST3.turn=!!s.f.turned&&!st3Done('day2')?1:0;}catch(e){console.error('co3 stage '+b.id,e);}finally{CO3.any--;}
  // nobody you can see jumps or is suddenly gone: they walk over from where they stood, or go on as they were until you look away
  for(const id in A){const o=A[id],c=ST3.cast[id],d=c?Math.hypot(c.x-o.x,c.z-o.z):0;if(!c){if(g){ST3.cast[id]=Object.assign(o,{lg:1,go:null});const n=npcById(id);if(n){n.vis=true;n.loc='v3';}}else CO3.ling[id]=o;}else if(d>.25){if(d<14&&(c.x<400)===(o.x<400)){const x=c.x,z=c.z;c.x=o.x;c.z=o.z;if(!g)c.go=[[x,z]].concat(c.go||[]);}else if(!g)CO3.ling[id]=o;}}
  if(was!==b.step){SFX.page&&SFX.page();v3Tell('step',{id:b.step});}CO3.told=b.step;if(b.id==='truck')SFX.horn&&SFX.horn();
  if(b.id==='promises'&&from==='agnes3'&&performance.now()>(ST3.card||0)+6000)st3Card('One','The Funeral');if(!g){co3Flush();co3Cast(true);}}
// ---- the story's people: where the host's are
function co3Cast(now){const G=CO.room;if(!co3H()||!G||!G.each||!ST3.b)return;const c=[];for(const id in ST3.cast){const q=ST3.cast[id];c.push([id,+q.x.toFixed(2),+q.z.toFixed(2),q.dir||'S',q.clip==='walk'?1:0,q.al===undefined?1:+q.al.toFixed(2)]);}
  const T=ST3.truck,t=T?{x:+T.x.toFixed(2),z:+T.z.toFixed(2),v:+(T.v||0).toFixed(2),st:T.st||'',yaw:T.yaw===undefined?null:+T.yaw.toFixed(1),in:Object.assign({},T.in),brd:Object.assign({},T.brd)}:null,d={b:ST3.b.id,o:ST3.only?1:0,c,t},j=JSON.stringify(d),w=performance.now();
  if(!now&&j===CO3.castJ&&w-(CO3.castT||0)<1500)return;CO3.castJ=j;CO3.castT=w;G.each('v3cast',d);}
function co3Follow(dt){const M=CO3.cast,K={};CO3.any++;
  for(const r of Array.isArray(M.c)?M.c.slice(0,40):[]){const [id,x,z,dir,walk,al]=r;if(typeof id!=='string'||!isFinite(x)||!isFinite(z))continue;const n=npcById(id);if(!n)continue;K[id]=1;let c=ST3.cast[id];if(!c)c=st3Put(id,x,z,/^[NESW]$/.test(dir)?dir:'S',{});c.lg=0;c.go=null;c.trail=null;c.then=null;
    const dx=x-c.x,dz=z-c.z,d=Math.hypot(dx,dz);let clip='idle',face=dir;if(d>.02){if(d>9||!CO3.seen0(c.x,c.z,40)&&!CO3.seen0(x,z,40)){c.x=x;c.z=z;}else{const st=Math.min(d,Math.max(2.4,d*3)*dt);c.x+=dx/d*st;c.z+=dz/d*st;if(d>.1||walk){clip='walk';face=dirOf(dx,dz);}try{npcStride(n,st);}catch(e){}}}else if(walk)clip='walk';
    c.dir=face;c.al=al;c.clip=clip;c.go=walk?[[x,z]]:null;co3Npc(n,c,clip);}
  for(const id in ST3.cast)if(!K[id]){const c=ST3.cast[id];if(CO3.seen0(c.x,c.z,30)&&(S.room?st3InRoom(c.x):c.x<400)){c.lg=1;c.clip='idle';co3Npc(npcById(id),c,'idle');}else st3Off(id);}CO3.any--;}
function co3Npc(n,c,clip){if(!n)return;c.d=(c.d||0)+Math.hypot(c.x-n.x,c.z-n.z);n.x=c.x;n.z=c.z;n.vis=true;n.loc='v3';n.route=null;n.def.path=[[c.x,c.z]];n.wait=1;n.clip=clip;n.dir=clip==='idle'&&!c.fix&&Math.hypot(P.x-c.x,P.z-c.z)<2.2?dirOf(P.x-c.x,P.z-c.z):c.dir;}
function co3Truck(dt){const t=CO3.cast.t;if(!co3Obj(t)||!isFinite(t.x)||!isFinite(t.z)){if(ST3.truck&&!(ST3.truck.x<400&&CO3.seen0(ST3.truck.x,ST3.truck.z,90)))ST3.truck=null;veh3Drop('coyle');return;}
  let T=ST3.truck;if(!T)T=ST3.truck={x:t.x,z:t.z,v:0,in:{},brd:{},t:0};const k=1-Math.exp(-dt*8);if(Math.hypot(t.x-T.x,t.z-T.z)>12){T.x=t.x;T.z=t.z;}T.x+=(t.x-T.x)*k;T.z+=(t.z-T.z)*k;T.v=+t.v||0;T.st=t.st==='board'||t.st==='start'||t.st==='roll'?t.st:undefined;if(typeof t.yaw==='number')T.yaw=t.yaw;T.in=co3Obj(t.in)?t.in:{};T.brd=co3Obj(t.brd)?t.brd:{};
  if(T.st)veh3Get('coyle','out');else veh3Drop('coyle');}

// ---- the clock: never past the moment the story is in, whoever is looking at what
const co3Hour=h=>{const b=ST3.b&&ST3_BY[(S.v3.story||{}).beat];return b&&b.h&&!(b.id==='bed'&&S.v3.story.f.free&&h<19)?Math.min(h,b.h[1]):h;};
function co3Time(d){if(st3Has()&&d&&isFinite(d.hour)){WC.hour=co3Hour(WC.hour);d=Object.assign({},d,{hour:+co3Hour(d.hour).toFixed(4)});}return d;}

// ---- gives: what a talk puts in your hand counts once. Somebody else was told the same before you: it goes back
const co3Bag=()=>({c:S.coins,s:Object.assign({},S.seeds),i:Object.assign({},S.inv)});
function co3Undo(b){if(!b)return;const a=co3Bag();S.coins=Math.max(0,S.coins-Math.max(0,a.c-b.c));for(const k in a.s)if(a.s[k]>(b.s[k]||0))S.seeds[k]=b.s[k]||0;for(const k in b.i)if((a.i[k]||0)<b.i[k])S.inv[k]=b.i[k];for(const k in a.i)if(a.i[k]>(b.i[k]||0))S.inv[k]=b.i[k]||0;try{syncSlots();updateHud();}catch(e){}}
const co3Done=f=>typeof f!=='function'||!co3Live()?f:function(){const o=CO3.pre;CO3.pre=co3Bag();try{return f.apply(this,arguments);}finally{CO3.pre=o;}};

// ================= 3. the chests
function co3Load(L){if(!co3Obj(L)||typeof L.key!=='string'||!/^[ISPFKN]:[\w-]{1,40}$/.test(L.key)||!Number.isInteger(L.n)||L.n<1||L.n>9999||!itemInfo(L.key))return null;const o={key:L.key,n:L.n};
  if(L.key[0]==='P'){if(!Array.isArray(L.b)||L.b.length!==L.n)return null;o.b=L.b.map(q=>{const c=co3Obj(q)?co3J(q):{};c.kind=co3Str(c.kind,40);c.value=clamp(+c.value||0,0,5000);return c;});}
  if(Array.isArray(L.q)&&L.q.length===4&&L.q.every(x=>Number.isInteger(x)&&x>=0)&&L.q[1]+L.q[2]+L.q[3]<=L.n)o.q=L.q.slice();return o;}
function co3Chest(d,who){const T=sto3S().things.find(x=>x.id===d.t);
  if(d.k==='place'){const t=d.T,D=co3Obj(t)&&Object.prototype.hasOwnProperty.call(STO3_DEF,t.k)&&STO3_DEF[t.k];if(!D||!isFinite(t.x)||!isFinite(t.z)||t.room&&!Object.prototype.hasOwnProperty.call(ROOMS,t.room)||sto3S().things.length>400)return {ok:0};
    const N={};for(const k of Object.keys(t).slice(0,30))if(!/^(id|s|tmp)$/.test(k)&&(typeof t[k]!=='object'||t[k]===null))N[k]=typeof t[k]==='string'?co3Str(t[k],40):t[k];N.id=sto3S().n++;N.room=t.room||null;if(D.cap)N.s=[];sto3S().things.push(N);sto3Build(N);return {ok:1,id:N.id};}
  if(!T||!STO3_DEF[T.k])return {ok:0,why:'gone'};const cap=STO3_DEF[T.k].cap;
  if(d.k==='out'){if(!cap)return {ok:0};let i=sto3Slot(T,String(d.key));const n=Number.isInteger(d.n)&&d.n>0?d.n:0;if(i<0||!n)return {ok:0,why:'quick'};const L=sto3Lift(T,i,n);if(!L.n)return {ok:0,why:'quick'};sto3Dirty();return {ok:1,L,t:T.id,hold:1};}
  if(d.k==='in'){const L=co3Load(d.L);if(!cap||!L||!sto3PutLoad(T,L))return {ok:0,why:'full'};sto3Dirty();return {ok:1};}
  if(d.k==='use'){let n=0;if(!cap||!Array.isArray(d.u))return {ok:0};const miss=[];for(const q of d.u.slice(0,40)){if(!Array.isArray(q)||typeof q[0]!=='string'||!Number.isInteger(q[1])||q[1]<1)continue;const i=sto3Slot(T,q[0]),L=i<0?{n:0}:sto3Lift(T,i,q[1]);if(L.n<q[1])miss.push([q[0],q[1]-L.n]);n+=L.n;}sto3Dirty();return {ok:1,miss};}
  if(d.k==='sort'){if(!cap)return {ok:0};const o=STO3.open;CO3.sort=1;try{STO3.open=T;CO3.Q.sort();}finally{STO3.open=o;CO3.sort=0;}sto3Dirty();return {ok:1};}
  if(d.k==='lift'){if(cap&&sto3Used(T))return {ok:0,why:'used'};if(STO3.open===T)sto3Close();const f={};for(const k in T)if(typeof T[k]!=='object')f[k]=T[k];sto3Remove(T);return {ok:1,T:f,L:{key:'N:'+T.k,n:1}};}
  if(d.k==='look'){if(!co3Obj(d.f))return {ok:0};let n=0;for(const k of Object.keys(d.f).slice(0,12)){const v=d.f[k];if(/^(id|k|s|x|z|room|tmp)$/.test(k)||!/^\w{1,16}$/.test(k)||v!==null&&typeof v==='object')continue;if(k==='col'&&v!==null&&!STO3_COL.some(c=>c[0]===v))continue;if(T[k]!==undefined&&v!==null&&typeof T[k]!==typeof v)continue;if(v===null)delete T[k];else T[k]=typeof v==='string'?v.replace(/[<>&"]/g,'').slice(0,24):v;n++;}
    if(n){const M=STO3.made.get(T.id);if(M)M.o.spr=sto3Spr(T);sto3Dirty();}return {ok:n?1:0};}
  return {ok:0};}
// a friend's page: a thing as the host has it now
function co3Thing(id,v){const A=sto3S().things,T=A.find(t=>'#'+t.id===id);if(v===undefined||v===null){if(T){if(STO3.open===T)sto3Close();sto3Remove(T);}return;}if(!co3Obj(v)||!STO3_DEF[v.k]||!isFinite(v.x)||!isFinite(v.z))return;
  if(!T){A.push(v);sto3Build(v,true);return;}const b=T.k!==v.k||T.x!==v.x||T.z!==v.z||T.room!==v.room,l=JSON.stringify(Object.assign({},T,{s:0,oil:0}))!==JSON.stringify(Object.assign({},v,{s:0,oil:0}));for(const k in T)if(!(k in v))delete T[k];Object.assign(T,v);if(b||l)sto3Build(T);sto3Dirty();}
const co3Say3=t=>{const e=STO3.open&&$('sto3Say');if(e)e.innerHTML=t;else toast(t.replace(/<[^>]+>/g,''),1.8);};
const CO3_WHY={gone:'It isn’t there any more.',quick:'Somebody was quicker.',full:'There’s no room in it.',used:'Empty it first.'};
function co3Take(T,key,n){co3Send({k:'out',t:T.id,key,n},a=>{if(a.ok&&a.L&&a.L.n>0){sto3In(a.L);const q=itemInfo(a.L.key)||{name:sto3Id(a.L.key)};co3Say3(`<b>${q.name}${a.L.n>1?' ×'+a.L.n:''}</b> to your bag.`);}else{co3Say3(CO3_WHY[a.why]||CO3_WHY.quick);SFX.deny&&SFX.deny();}sto3Dirty();},null,'v3sto');}
function co3PutIn(T,key,n){const L=sto3Out(key,n);if(!L.n)return 0;co3Send({k:'in',t:T.id,L},a=>{if(!a.ok){sto3In(L);co3Say3(CO3_WHY[a.why]||CO3_WHY.full);}sto3Dirty();},null,'v3sto');syncSlots();return L.n;}

// ================= 4. coming, and going
// ---- you come out of the farmhouse; when everybody is a long way off, up the road that leads to them, from where nobody can see you yet
function co3Arrive(){const d=ST3_P.door(),q=co3Of(HOST.hostPeer);S.room=null;let at={x:d.x,z:d.z+.3,door:1};const h=q&&(q.r&&ROOMS[q.r]&&ROOMS[q.r].out?ROOMS[q.r].out:q.r?null:{x:q.x,z:q.z});
  if(h&&Math.hypot(h.x-d.x,h.z-d.z)>45)try{let L=[[d.x,d.z+1.3]].concat((st3Road(d.x,d.z+1.3,h.x,h.z)||routeTo(d.x,d.z+1.3,h.x,h.z)||[]).map(p=>[p[0],p[1]])),b=null;L.push([h.x,h.z]);
      for(let i=1;i<L.length;i++){const a=L[i-1],c=L[i],m=Math.hypot(c[0]-a[0],c[1]-a[1]),k=Math.ceil(m/2);for(let j=0;j<k;j++){const x=a[0]+(c[0]-a[0])*j/k,z=a[1]+(c[1]-a[1])*j/k,t={x,z};collide(t,.3);if(Math.hypot(t.x-x,t.z-z)<.4&&!co3Seen(x,z,70))b={x,z,to:c};}}
      if(b&&Math.hypot(b.x-h.x,b.z-h.z)<Math.hypot(d.x-h.x,d.z-h.z)-8)at=b;}catch(e){}
  P.x=at.x;P.z=at.z;P.dir=at.to?dirOf(at.to[0]-at.x,at.to[1]-at.z):'S';const v=DIRV[P.dir];P.fx=v[0];P.fz=v[1];if(at.door)CO3.out=performance.now()+750;MPV.px=null;if(cam){cam.x=P.x;cam.z=P.z;}}
const co3Side=()=>[1.1,-1.1,2.1][Math.max(0,[...CO3.mem.values()].indexOf(HOST.myName||myFarmName()))%3];   // (in the morning: each a pace from the next)
// ---- somebody who leaves walks to the house and in at the door, or away out of your sight
function co3Ghost(p,q){const s=q.presence;if(!isFinite(s.x)||S.mode==='title')return;const d=ST3_P.door(),room=s.r&&ROOMS[s.r];let L;if(room)L=[[room.ox+room.door,room.oz+room.d-.3]];else{try{L=(routeTo(s.x,s.z,d.x,d.z+.2)||[]).map(a=>[a[0],a[1]]);}catch(e){L=[];}L.push([d.x,d.z]);}
  CO3.ghost.set(p,{L,t:performance.now(),pid:s.pid,x:s.x,z:s.z,r:s.r||''});}
function co3Ghosts(dt){const G=CO.room;if(!CO3.ghost.size||!G||!G.peersMap)return;for(const [p,g] of [...CO3.ghost]){const q=G.peersMap.get(p),now=performance.now();if(!q||now-g.t>45000||!g.L.length||now-g.t>1500&&((S.room||'')!==g.r||!CO3.seen0(g.x,g.z,40))){CO3.ghost.delete(p);G.peersMap.delete(p);G.fire();continue;}
    let st=3.1*dt,d='S',vx=0,vz=0;while(st>0&&g.L.length){const [x,z]=g.L[0],dx=x-g.x,dz=z-g.z,m=Math.hypot(dx,dz);if(m<=st){g.x=x;g.z=z;st-=m;g.L.shift();}else{g.x+=dx/m*st;g.z+=dz/m*st;d=dirOf(dx,dz);vx=dx/m*3.1;vz=dz/m*3.1;st=0;}}
    G.peersMap.set(p,Object.assign({},q,{updatedAt:Date.now(),presence:Object.assign({},q.presence,{x:g.x,z:g.z,vx,vz,d,c:'walk',s:undefined,e:undefined,an:undefined,gone:1,r:g.r})}));CO.peers=G.peers();}}
// ---- the night is one night: dark on every page, and the same morning
function co3Night(d){if(!co3G()||S.mode!=='play')return;S.mode='trans';fade(1);zzCardOff();ST3.hush=performance.now()+9000;let e=null;if(d&&d.bed){e=st3Black();setTimeout(()=>{e.textContent='Two in the morning.';e.style.opacity=1;st3Whistle();},1500);setTimeout(()=>{e.textContent='A train, a long way off.';},3600);setTimeout(()=>{e.style.opacity=0;},5600);setTimeout(()=>e.remove(),6600);}
  clearTimeout(CO3.nt);CO3.nt=setTimeout(()=>{if(S.mode==='trans'&&co3G()){S.mode='play';fade(0);}},d&&d.bed?20000:14000);}

// ================= where it all goes in
if(V3.on){
  CO3.seen0=onScreen;{const _o=onScreen;onScreen=function(x,z,m){return _o.apply(this,arguments)||CO3.any>0&&co3Live()&&co3Seen(x,z,m);};}
  hostJoinNow=co3Join;CO3.pid=myPid;myPid=co3Id;   // (one name for your page, whoever asks)
  {const a='ABCDEFGHJKLMNPQRSTUVWXYZ',_n=newCode;newCode=function(){if(mpOn()&&S.world.code)return _n();const r=new Uint32Array(5);crypto.getRandomValues(r);return [0,1,2,3].map(i=>a[r[i]%a.length]).join('')+(10+r[4]%90);};}
  {const _b=mpBegin;mpBegin=function(rules){return _b.call(this,Object.assign({},rules,{play:'coop'}));};}
  {const _l=loadGame;loadGame=function(d){const r=_l.apply(this,arguments);if(S.world&&S.world.play==='compete')S.world.play='coop';if(HOST.role!=='guest')delete S.v3me;return r;};}
  {const _h=hostLeave;hostLeave=function(){const h=HOST.role==='host',G=CO.room;if(h&&G&&G.each)try{G.each('bye',{});}catch(e){}const r=_h.apply(this,arguments);if(h){CO3.in.clear();CO3.gate.clear();CO3.ghost.clear();CO3.base=null;CO3.ep='';CO3.n=0;co3Card();}return r;};}
  {const _h=hostStart;hostStart=function(){CO3.ep=co3Rnd(4);CO3.n=0;CO3.in.clear();CO3.gate.clear();CO3.base=null;return _h.apply(this,arguments);};}
  hostWait=(f=>function(){CO3.ok=false;CO3.mem.clear();return f.apply(this,arguments);})(hostWait);
  // ---- what is yours goes with you: the things you carry, and which errand you follow
  PERSONAL.includes('v3me')||PERSONAL.push('v3me');
  {const _t=takePersonal;takePersonal=function(){const v=S.v3||{},c=v.chap||{};S.v3me={bag:co3J((v.store||{}).bag||{}),cur:c.cur||'',pin:c.pin||'',keep:co3Keep()};try{return _t.apply(this,arguments);}finally{delete S.v3me;}};}
  {const _p=putPersonal;putPersonal=function(o){const r=_p.apply(this,arguments);if(HOST.role==='guest'){const m=co3Obj(S.v3me)?S.v3me:{};delete S.v3me;sto3S().bag=co3Obj(m.bag)?co3J(m.bag):{};if(S.v3.chap){S.v3.chap.cur=m.cur||'';S.v3.chap.pin=m.pin||'';}const k=S.v3.keep;if(k){for(const x of CO3_OWN)delete k[x];if(co3Obj(m.keep))for(const x of CO3_OWN)if(m.keep[x]!==undefined)k[x]=m.keep[x];}}return r;};}
  guestPersist=function(){const p=takePersonal();try{if(CO.room&&CO.room.emit&&HOST.hostPeer)CO.room.emit('mine',{n:myFarmName(),id:co3Id(),p},HOST.hostPeer);}catch(e){}
    try{const own=readSave();if(!own)return;for(const k in p){if(k==='look'||k==='v3me'||k==='coins'&&mpSplit())continue;own.S[k]=p[k];}if(own.S.v3&&p.v3me){const T=own.S.v3.store||(own.S.v3.store={bag:{},things:[],n:1});T.bag=p.v3me.bag;}localStorage.setItem(SAVE_KEY,JSON.stringify(own));}catch(e){}};
  {const _g=hostGone;hostGone=function(){CO3.pend.clear();return _g.apply(this,arguments);};}
  {const _a=applySnap;applySnap=function(data,first,hand){if(HOST.role!=='guest')return _a.apply(this,arguments);const src=data&&data.S&&co3J(data.S.v3),same=!first&&data&&data.S&&(data.S.day|0)===S.day,k=[P.x,P.z,P.dir,P.fx,P.fz,S.room,S.mode,S.paused];if(hand&&!hand.v3me)hand.v3me={bag:{}};
      const had=CO3.pend;CO3.pend=new Map();for(const [s,w] of had)if(w.k==='v3sto')CO3.pend.set(s,w);CO3.hold=0;CO3.ling={};CO3.told=null;const hush=ST3.hush;if(same||first)ST3.hush=performance.now()+1500;const r=_a.apply(this,arguments);if(!same)ST3.hush=hush;
      if(CO3.snap){CO3.ep=CO3.snap.e;CO3.n=CO3.snap.n;CO3.snap=null;}CO3.base=co3J(co3Out(src||S.v3));if(first)co3Land();sto3S().n=1e6+Math.floor(Math.random()*1e6);
      if(same){[P.x,P.z,P.dir,P.fx,P.fz,S.room]=k;if(k[6]!=='trans')S.mode=k[6]==='paused'?'play':k[6];}else if(first){const w=$('co3Wait');if(w)w.remove();co3Arrive();setTimeout(()=>toast(`You’re on ${HOST.hostName}’s farm. What you carry stays yours.`,3.6),1700);}
      else{const d=ST3_P.door();P.x=d.x+co3Side();P.z=d.z+1.3;P.dir='S';P.fx=0;P.fz=1;S.room=null;clearTimeout(CO3.nt);S.mode='play';fade(0);}S.tut=Object.assign(S.tut||{done:{}},{off:true});MPV.px=null;if(cam&&!same){cam.x=P.x;cam.z=P.z;}return r;};}
  // ---- the story's own steps
  {const _g=st3Go;st3Go=function(id,re){if(re||!co3Live()||!st3Has())return _g.apply(this,arguments);const b=ST3_BY[id],s=st3S(),c=ST3_BY[s.beat];if(!b)return;
      if(c&&c.i>=b.i){co3Undo(CO3.pre);co3Stage();return;}   // (it's been done: by somebody else, a moment ago)
      if(co3H()){CO3.any++;try{const A=co3View();_g.apply(this,arguments);for(const i in A)if(!ST3.cast[i]&&CO3.seen0(A[i].x,A[i].z,0))CO3.ling[i]=A[i];}finally{CO3.any--;}CO3.told=b.step;co3Flush();co3Cast(true);return;}
      if(CO3.hold)return;const pre=CO3.pre,T=co3Deeds(),p=[].concat(...Object.values(T).map(L=>L.filter(q=>q[0][0]==='story'))),tied=p.some(q=>q[0][2]==='tied');
      if(id==='follow'&&st3Cut('his_chin')&&!S.room&&st3Near(ST3_P.grave(),9)){const f=st3By(.1,1.35);P.x=f.x;P.z=f.z;P.dir='S';P.fx=0;P.fz=1;}
      const snap=pre&&{c:S.coins-pre.c,was:pre,now:co3Bag()};CO3.hold=performance.now();
      co3Send({k:'go',from:s.beat,to:id,p,at:[+P.x.toFixed(2),+P.z.toFixed(2),P.dir,S.room||'']},a=>{CO3.hold=a.ok||a.late?0:performance.now()-29200;if(a.ok)return;if(tied)co3Untie();
          if(snap&&a.late){S.coins=Math.max(0,S.coins-Math.max(0,snap.c));for(const k in snap.now.s){const g=snap.now.s[k]-(snap.was.s[k]||0);if(g>0)S.seeds[k]=Math.max(0,(S.seeds[k]||0)-g);}for(const k in snap.was.i){const g=(snap.now.i[k]||0)-snap.was.i[k];if(g<0)S.inv[k]=(S.inv[k]||0)-g;}try{syncSlots();updateHud();}catch(e){}}},p.map(q=>q[0]));};}
  {const _s=st3Scene;st3Scene=function(id,done,o){return _s.call(this,id,co3Done(done),o);};const _t=tk3Say;tk3Say=function(L,done,o){return _t.call(this,L,co3Done(done),o);};}
  {const _r=st3Resume;st3Resume=function(){CO3.told=null;return _r.apply(this,arguments);};}
  const mates=()=>others().map(p=>p.presence).filter(q=>!q.gone),inStore=()=>mates().some(q=>q.r==='store'),nearBy=(c,r)=>!!c&&(S.room?st3InRoom(c.x):c.x<400)&&st3Near(c,r);
  // what each moment waits for on this page, when there are several of you
  const GATE={chin:()=>nearBy(ST3.cast.mae,12),goes:()=>nearBy(ST3.cast.mae,8),
    lane(){if(S.room)return false;if(Object.keys(ST3.cast).length&&(co3G()||inStore())){if(st3Near(ST3_P.lane(),7)||st3Near(ST3_P.door(),13))st3Look(ST3_P.post(),1.5,()=>st3Go('house'));return false;}return true;},
    grow(){const g=st3Grown();if(S.seeds.turnip>0||g.p>=9||!mates().some(q=>q.s3>0)){CO3.idle=0;return true;}CO3.gp===g.p||(CO3.idle=performance.now(),CO3.gp=g.p);return performance.now()-(CO3.idle||(CO3.idle=performance.now()))>40000;},   // (the seeds are in somebody's pocket; if they only stand about with them, Caitlyn has a few spare)
    agnes3:()=>!co3G()&&!mates().some(q=>q.k3>0)};
  for(const b of ST3_BEATS){const t=b.tick,g=b.goal;if(t)b.tick=function(dt){if(co3Live()){if(CO3.hold||st3S().beat!==b.id)return;if(GATE[b.id]&&!GATE[b.id]())return;}return t.apply(this,arguments);};
    if(b.id==='agnes3')b.goal=function(){if(co3Live()&&inv('kindling')<1&&st3S().f.tied){const w=mates().find(q=>q.k3>0);if(w)return ['Kindling',`${w.n} has the kindling for Agnes. The house with the porch light on.`,st3To(ST3_P.agnes())];}return g.apply(this,arguments);};}
  {const _c=st3CastTick;st3CastTick=function(dt){CO3.castAt=performance.now();if(!co3Live())return _c.apply(this,arguments);if(co3G()){const M=CO3.cast;if(M&&ST3.b&&M.b===ST3.b.id&&performance.now()-M.at<5000){ST3.only=!!M.o;co3Follow(dt);return;}return _c.apply(this,arguments);}
      CO3.any++;try{_c.apply(this,arguments);const L=CO3.ling;if(Object.keys(L).length){const K=ST3.cast;ST3.cast=L;try{_c.apply(this,arguments);for(const id in L)if(!CO3.seen0(L[id].x,L[id].z,20))delete L[id];}finally{ST3.cast=K;}for(const id in K)if(!L[id]&&npcById(id)&&npcById(id).loc!=='v3'){const n=npcById(id);n.vis=true;n.loc='v3';}}}finally{CO3.any--;}};
    const _t=st3TruckTick;st3TruckTick=function(dt){if(co3G()&&CO3.cast&&performance.now()-CO3.cast.at<5000)return co3Truck(dt);CO3.any++;try{return _t.apply(this,arguments);}finally{CO3.any--;}};}
  // the lamp burns on the host's page; a friend sees it burn
  {const _b=kp3Burn;kp3Burn=function(){if(!co3G())return _b.apply(this,arguments);};}
  {const _d=nt3DarkH;nt3DarkH=function(){return co3G()?0:_d.apply(this,arguments);};}   // (and what the night wears out it wears out there)
  {const _c=collapse;collapse=function(){if(co3G()){S.hour=Math.min(S.hour,25.95);if(!ZZ.tired){ZZ.tired=true;toast('You can hardly stand. The night’s nearly over.',3);}return;}return _c.apply(this,arguments);};}
  {const _n=newDay;newDay=function(){if(co3G()&&!HOST.applying&&S.mode==='scare'){const d=ST3_P.door();S.room=null;P.x=d.x;P.z=d.z+1.3;P.dir='S';S.hour=Math.min(S.hour,25.9);return;}return _n.apply(this,arguments);};}   // (brought home: the night goes on for the others)
  // ---- everybody in bed, and the night is over
  {const _s=sleep;ZZ.inner=()=>_s();sleep=function(){if(S.mode!=='play'||!co3Live()||!zzShared()||!st3Has())return _s.apply(this,arguments);const b=ST3_BY[st3S().beat];if(b&&(b.i<ST3_BY.bed.i||b.id==='bed'&&!st3Lit())){st3Sleep();return;}
      if(co3G()){ZZ.me=true;ZZ.names={asleep:[],awake:[HOST.hostName||'the host']};zzCardShow();CO.room.emit('zzz',{on:1},HOST.hostPeer);return;}
      const on=zzOnline();if(Object.keys(on).every(p=>ZZ.asleep[p])){ZZ.me=false;zzCardOff();ZZ.asleep={};return _s.apply(this,arguments);}ZZ.me=true;zzTell();zzCardShow();};}
  v3On('night',()=>{if(co3H()&&CO.room.each)CO.room.each('v3night',{bed:st3S().beat==='bed'?1:0});});
  {const _m=mindInput;mindInput=function(a,b){return performance.now()<(CO3.out||0)?[0,.7]:_m.apply(this,arguments);};}
  {const _d=drawPeer;drawPeer=function(x,z){const d=S.room?null:ST3_P.door(),m=d?Math.hypot(x-d.x,z-d.z):9;if(m>=.5)return _d.apply(this,arguments);const g=ctx2.globalAlpha;ctx2.globalAlpha=g*clamp(m/.5,0,1);try{return _d.apply(this,arguments);}finally{ctx2.globalAlpha=g;}};}   // (out of the dark of the doorway, and into it)
  // ---- the chapters' errands: the friend's page says a step is done; the host's moves it on
  {const _n=cp3Next,_a=cp3At,_g=cp3Gates,_c=cp3Chapter,_s=cp3Slow,_k=cp3Keep;
    cp3Next=function(q){if(!co3G())return _n.apply(this,arguments);const st=cp3S().q[q.id];if(!st)return;const i=st.i,p=q.steps[i];co3Send({k:'step',q:q.id,i},a=>{if(a.ok)cp3Fx(co3Fx(p&&p.fx,false),q);else if(p&&p.take){const t=Object.assign({},p.take);delete t['P:'];cp3Give(t);}CP3.gt=0;});};
    cp3At=function(){if(!co3G())return _a.apply(this,arguments);};cp3Gates=function(){if(!co3G())return _g.apply(this,arguments);};cp3Chapter=function(){if(!co3G())return _c.apply(this,arguments);};cp3Keep=function(){if(!co3G())return _k.apply(this,arguments);};
    cp3Slow=function(){if(co3G()&&(S.v3.chap||{}).ch&&!S.v3.chap.start)return;return _s.apply(this,arguments);};}
  // ---- the chests' buttons, on a friend's page
  {const _m=STO3.move,Q=STO3.q,T=()=>STO3.open,A=(n,one)=>one?1:STO3.step==='one'?1:STO3.step==='half'?Math.ceil(n/2):n;CO3.Q={sort:Q.sort};
    STO3.move=function(box,i,one){if(!co3G())return _m.apply(this,arguments);const t=T();if(!t)return false;if(box){const q=(t.s||[])[i];if(!q)return false;if(!sto3Fits(q.key)){co3Say3('<b>Your bag is full.</b>');SFX.deny();return false;}co3Take(t,q.key,A(q.n,one));return true;}
      const key=S.slots[i],it=key&&itemInfo(key);if(!it||it.tool||!sto3Takes(t,key)||!sto3Free(t,key))return _m.apply(this,arguments);const n=co3PutIn(t,key,A(it.qty,one));if(n){co3Say3(`<b>${it.name}${n>1?' ×'+n:''}</b> put away.`);SFX.page&&SFX.page();}sto3Dirty();return true;};
    const on=(k,f)=>{const o=Q[k];Q[k]=function(){return co3G()&&T()?f(T()):o.apply(this,arguments);};};
    on('put',t=>{syncSlots();for(const k of S.slots.slice(0,S.bagSize))if(k&&k[0]!=='T'&&sto3Slot(t,k)>=0)co3PutIn(t,k,1e9);sto3Dirty();});
    on('all',t=>{for(const q of (t.s||[]).slice())if(q&&sto3Fits(q.key))co3Take(t,q.key,q.n);});
    on('sort',t=>{co3Send({k:'sort',t:t.id},null,null,'v3sto');});
    on('lift',t=>{co3PickUp(t,true);});}
  const co3PickUp=(t,hold)=>{if(STO3_DEF[t.k].cap&&sto3Used(t)){toast('Empty it first.',1.6);SFX.deny();return;}if(!sto3Fits('N:'+t.k)){sto3Full();return;}co3Send({k:'lift',t:t.id},a=>{if(!a.ok){co3Say3(CO3_WHY[a.why]||CO3_WHY.gone);return;}const d=STO3_DEF[t.k];try{d.lift&&d.lift(Object.assign({},a.T));}catch(e){}sto3Give('N:'+t.k,1);SFX.page&&SFX.page();if(hold){if(STO3.open)sto3Close();holdItem('N:'+t.k);}},null,'v3sto');};
  {const _p=sto3PickUp;sto3PickUp=function(t){if(!co3G()||t.tmp)return _p.apply(this,arguments);co3PickUp(t);return false;};
    const _l=sto3Lift;sto3Lift=function(t,i,n){const L=_l.apply(this,arguments);if(co3G()&&L.n){const u=CO3.use||(CO3.use=new Map());(u.get(t.id)||u.set(t.id,[]).get(t.id)).push([L.key,L.n]);}return L;};
    const _i=sto3PutLoad;sto3PutLoad=function(t,L){const r=_i.apply(this,arguments);if(r&&co3G())co3Send({k:'in',t:t.id,L:co3J(L)},a=>{if(!a.ok)sto3In(L);},null,'v3sto');return r;};}
  // what was set down here, or changed its looks, on a friend's page
  const things=()=>{const u=CO3.use;CO3.use=null;if(u)for(const [t,L] of u)co3Send({k:'use',t,u:L},a=>{for(const [k,n] of a.miss||[])sto3Out(String(k),n|0);},null,'v3sto');
    const B=CO3.base.store||{};for(const t of sto3S().things.slice()){const b=B['#'+t.id];if(t.tmp)continue;if(!b){if(t.id<1e6)continue;t.tmp=1;co3Send({k:'place',T:Object.assign({},t,{s:undefined,tmp:undefined})},a=>{const was=sto3S().things.find(x=>'#'+x.id==='#'+a.id&&x!==t);if(!a.ok||was){sto3Remove(t);if(!a.ok){sto3Give('N:'+t.k,1);toast('That can’t stand there.',1.8);}return;}sto3Unbuild(t);t.id=a.id;delete t.tmp;sto3Build(t);},null,'v3sto');continue;}
      const f={};let n=0,hard=0;for(const k of new Set([...Object.keys(t),...Object.keys(b)])){if(k==='s'||t[k]===b[k]||typeof t[k]==='object'&&t[k]||/^(id|k|x|z|room)$/.test(k))continue;f[k]=t[k]===undefined?null:t[k];n++;if(typeof t[k]!=='number'||typeof b[k]!=='number'||t[k]>b[k]+.4)hard=1;}
      if(n&&hard&&!co3Mine(['store','#'+t.id])){co3Send({k:'look',t:t.id,f},null,[['store','#'+t.id]],'v3sto');}}};
  // ---- a few times a second
  let hb=0,cast=0,tell=0,pr='',lt=performance.now();
  setInterval(()=>{const now=performance.now(),dt=Math.min(.3,(now-lt)/1000);lt=now;try{const G=CO.room;if(!HOST.role||!G||!G.each)return;co3Ghosts(dt);
      if(HOST.role==='host'){for(const [p,q] of [...CO3.in])if(now-q.h>30000)G.gone(p,true);   // (not a word in half a minute: they're not there any more, and the night doesn't wait for them)
        for(const [p,w] of [...CO3.gate])if(now-w.t>9000){CO3.gate.delete(p);co3Card();}const c=$('co3Gate');if(c){const v=S.mode==='play'?'':'none';if(c.style.display!==v)c.style.display=v;}}
      if(!co3Live()||S.mode==='title'||S.mode==='load')return;
      const q=JSON.stringify([inv('kindling')|0,S.seeds.turnip|0]);if(q!==pr){pr=q;G.presence({k3:inv('kindling')|0,s3:S.seeds.turnip|0});}
      if(HOST.role==='host'){if(st3Has()&&ST3.b&&S.mode==='play'&&now-(CO3.castAt||0)>400)st3CastTick(Math.min(.3,dt));   // (your menu is open: the others' world goes on)
        if(st3S().beat==='dusk'&&ST3.b&&ST3.b.id==='dusk'&&S.hour<18.31){const h=ST3.cast.hale;if(h&&!h.go&&mates().some(q=>co3Near(q,h,3.8))){S.hour=Math.min(18.31,S.hour+dt*.7);WC.hour=Math.max(WC.hour,S.hour);}}
        co3Stage();if(CO3.odd^=1)co3Flush();if((cast-=dt)<0){cast=.2;co3Cast();}if((hb-=dt)<0){hb=2;G.each('v3st',{e:CO3.ep,n:CO3.n,p:[]});co3Names();}return;}
      if(HOST.applying||!CO3.base)return;
      if(now-CO3.heard>6000&&!IDN.wait){if(now-CO3.heard>20000){hostWait();return;}if(now-(CO3.ring||0)>2500){CO3.ring=now;G.emit('hello',{n:myFarmName(),id:myPid()});}}   // (the host says something every two seconds. Nothing at all: perhaps they think we've gone. Knock, and after a while wait with the card that says so)
      if(CO3.hold&&now-CO3.hold>30000)CO3.hold=0;if((tell-=dt)<0){tell=.2;things();co3Tell();}for(const w of CO3.pend.values())if(now-w.t>1400){w.t=now;G.emit(w.k,w.m,HOST.hostPeer);}co3Stage();}catch(e){console.error('co3',e);}},100);
  // ---- the small cards have the boards of every other window (skin3.js)
  if(typeof SK3!=='undefined'&&SK3.on&&SK3.k){const {st,PANEL,btn,imp,T,Z,SH}=SK3.k,Q=['#co3Gate','#co3Wait>.c','#idnWait','#st3Other'];st('co3css',imp(Q.map(q=>`html.ui3 ${q}{${PANEL}${T}box-shadow:none;padding:8px 14px 12px}html.ui3 ${q} div{${T}line-height:18px;color:#d3b987}html.ui3 ${q}>b{display:block;${Z}line-height:22px;color:#f3e9cf;${SH}}`).join('')+'html.ui3 #co3Gate>b{font-size:16px}')+imp(btn(Q.map(q=>q+' button').join(','),'button',40)));}
  // ---- the words, and the page where you meet
  const words=[['The shared valley: everyone playing online right now','Your farm is yours alone. Nobody sees you.'],['Playing alone: no connection. Check your internet, then reopen the game.','Playing alone. There’s no connection.'],['Talk to the valley…','Say something to the others…'],['Nobody else is here right now. Share the game’s link with a friend; when they open it, they appear in your valley.','Nobody else is here yet. Give a friend your farm code.'],[' as farmhands, like Stardew',''],['Farmhands: ','Here now: '],['Farmhand on ','On '],['Each of you keeps your own farm and story. Pick a farm code to play with just your friends.','']];
  const swap=b=>{if(!b)return;const W=document.createTreeWalker(b,NodeFilter.SHOW_TEXT);for(let n;(n=W.nextNode());)for(const [a,c] of words)if(n.nodeValue.includes(a))n.nodeValue=n.nodeValue.replace(a,c);};
  {const _r=renderCoop;renderCoop=function(){const r=_r.apply(this,arguments);try{const B=$('bagBody');swap(B);swap($('bagSub'));const i=$('coIn');if(i)i.placeholder='Say something to the others…';
      if(!HOST.role){for(const e of [B.querySelector('.soc'),$('coChat'),i&&i.parentElement,B.querySelector('.coE')&&B.querySelector('.coE').parentElement])if(e)e.remove();$('bagSub').textContent='Your farm is yours alone. Nobody can see it or come in without your farm code.';return r;}
      if(HOST.role==='host'){const box=document.createElement('div');box.style.cssText='margin-top:10px;padding:8px 10px;background:rgba(0,0,0,.18)';const row=(t,L)=>{const d=document.createElement('div'),s=document.createElement('span');d.style.cssText='display:flex;align-items:center;gap:8px;margin-top:6px';s.style.flex='1';s.textContent=t;d.appendChild(s);for(const [n,f,sure] of L){const b=document.createElement('button');b.className='btn';b.textContent=n;b.style.cssText='font-size:13px;min-height:36px;padding:4px 10px';b.onclick=()=>{if(sure&&!b.s){b.s=1;b.textContent='Sure? Tap again';return;}f();setTimeout(renderCoop,300);};d.appendChild(b);}box.appendChild(d);};
        const h=document.createElement('b');h.textContent='Your gate';box.appendChild(h);for(const [p,w] of CO3.gate)if(!w.key)row(`${w.n} is at the gate`,[['Let them in',()=>co3Admit(p,1)],['Not now',()=>co3Turn(p)]]);for(const [p,q] of CO3.in)row(q.n,[['Send home for good',()=>co3Turn(p,true),1]]);
        if(!CO3.in.size)row('A new code, if somebody has yours who shouldn’t',[['New code',async()=>{if(S.world)S.world.code='';S.fhKeys=S.fhKeys||{};const c=newCode();if(S.world&&S.world.mp)S.world.code=c;hostingRec(null);await hostStart(c);try{saveGame(true);}catch(e){}},1]]);const ho=$('hoStop');if(ho&&ho.parentElement&&ho.parentElement.parentElement===B)ho.parentElement.after(box);else B.appendChild(box);}}catch(e){console.error('co3',e);}return r;};}
  {const _t=toast,say=[[/ has come to the valley\.$/,' is here.'],[/You’re in the shared valley\.$/,'Try again in a moment.'],[/ has joined your farm as a farmhand\.$/,' has come to your farm.']];toast=function(m){if(typeof m==='string'){if(/has your own farm\. To share one farm|each of you has your own farm/.test(m))return;for(const [a,b] of say)if(a.test(m))arguments[0]=m.replace(a,b);}return _t.apply(this,arguments);};CO.toldOwn=true;}
  {const e=$('mpScr'),f=()=>{for(const c of e.querySelectorAll('.mrow [data-k="play"],#vsChip')){const r=c.closest('.mrow');if(r)r.remove();}};if(e){new MutationObserver(f).observe(e,{childList:true,subtree:true});const c=document.createElement('style');c.textContent='#vsChip,#mpScr [data-k="play"]{display:none!important}';document.head.appendChild(c);}}
}
v3Part('coop3');
