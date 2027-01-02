/* ================= nobody teleports (?v3=1). In the new game everybody walks to where they go: along the roads, up to the door, in at it, over the
   floor to where they stand, and back the same way. They set out in time, start, stop and turn like people. A person's place changes at once only
   when nobody can see it: in the dark between two pictures, or while neither they, nor where they're going, nor any of the way is on the screen.
   - wk3Way(x,z,to): the whole way as [x, z, cut] points. `cut` is a door: the step from its outside to its inside.
   - cp3Put(id,x,z,dir,o) sends one of the chapter's people to a place and keeps them there; o.via={x,z}: where they set out from if you can't see them now.
     o.done(c) when they're there. It takes the place of st3Put wherever the player may be looking. cp3Off(id) lets them go: they walk on into their own day.
   - wk3Town: everybody's day (who wants to be where is still wantFor's say). It takes the place of town.js's townTick, which put people into rooms, out
     of doors and home at the evening bell from one frame to the next.
   tools/v3/jumps.js watches every frame of the robot's play for somebody who jumps, appears or is gone in sight. */
const WK3={t:0,room:null,day:0,mode:'',px:0,pz:0,cut:true,ids:{}};
// ---- what can be seen
// a cut: since the last step of play the picture went dark or changed (a door, a night, a scene, a loaded farm), or you were moved far
const wk3Dark=()=>S.mode!=='play'||+$('fade').style.opacity>=.95||typeof CUT3!=='undefined'&&!!CUT3.cur;
function wk3Look(){WK3.cut=wk3Dark()||WK3.room!==(S.room||null)||WK3.day!==S.day||WK3.n!==WK3.seen||Math.hypot(P.x-WK3.px,P.z-WK3.pz)>5;
  WK3.room=S.room||null;WK3.day=S.day;WK3.px=P.x;WK3.pz=P.z;WK3.seen=WK3.n;}
const wk3Sees=(x,z)=>!WK3.cut&&!wk3Dark()&&onScreen(x,z-.9,46);
// ---- rooms and their doors
function wk3Room(x,z){if(x<600)return null;for(const k in ROOMS){const R=ROOMS[k];if(R.w&&x>=R.ox-.6&&x<=R.ox+R.w+.6&&z>=R.oz-.6&&z<=R.oz+R.d+.6)return k;}return null;}
const wk3In=k=>{const R=ROOMS[k];return [R.ox+R.door,R.oz+R.d-.45];};
// over a room's floor, round the furniture: a grid of .4, then the corners that aren't needed taken out
function wk3Floor(k,x,z,tx,tz){const R=ROOMS[k],g=.4,W=Math.ceil(R.w/g),H=Math.ceil(R.d/g),at=(i,j)=>[R.ox+(i+.5)*g,R.oz+(j+.5)*g],fr=(a,b)=>{const q={x:a,z:b};collide(q,.24);return Math.hypot(q.x-a,q.z-b)<.04;},cl=(v,n)=>Math.max(0,Math.min(n-1,v));
  const cell=(a,b)=>{const i0=cl(Math.floor((a-R.ox)/g),W),j0=cl(Math.floor((b-R.oz)/g),H);let best=null,bd=1e9;for(let r=0;r<5&&!best;r++)for(let i=i0-r;i<=i0+r;i++)for(let j=j0-r;j<=j0+r;j++){if(i<0||j<0||i>=W||j>=H)continue;const [u,v]=at(i,j),d=Math.hypot(u-a,v-b);if(d<bd&&fr(u,v)){bd=d;best=j*W+i;}}return best;};
  const s=cell(x,z),e=cell(tx,tz);if(s===null||e===null||s===e)return [[tx,tz]];const from=new Map([[s,-1]]),Q=[s];
  for(let h=0;h<Q.length&&!from.has(e);h++){const c=Q[h],i=c%W,j=(c/W)|0;for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]]){const u=i+a,v=j+b,n=v*W+u;if(u<0||v<0||u>=W||v>=H||from.has(n))continue;if(!fr(...at(u,v)))continue;from.set(n,c);Q.push(n);}}
  if(!from.has(e))return [[tx,tz]];const c=[];for(let q=e;q!==-1;q=from.get(q))c.push(at(q%W,(q/W)|0));c.reverse();
  const open=(a,b)=>{const n=Math.ceil(Math.hypot(b[0]-a[0],b[1]-a[1])/.15);for(let i=1;i<n;i++)if(!fr(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n))return false;return true;};
  const o=[];let i=0;while(i<c.length-1){let j=c.length-1;while(j>i+1&&!open(c[i],c[j]))j--;o.push(c[j]);i=j;}o.push([tx,tz]);return o;}
// the way from here to there, through every door between
function wk3Way(x,z,to){const up=k=>{const L=[];for(let i=0;k&&i<4;i++){const R=ROOMS[k];if(!R||!R.out)break;L.push(k);k=wk3Room(R.out.x,R.out.z);}return L;};const A=up(wk3Room(x,z)),B=up(wk3Room(to.x,to.z));
  while(A.length&&B.length&&A[A.length-1]===B[B.length-1]&&(A.length>1||B.length>1)){if(A.length===1||B.length===1)break;A.pop();B.pop();}
  const W=[];let p=[x,z];const go=(tx,tz)=>{const k=wk3Room(p[0],p[1]);let L;if(k)L=wk3Floor(k,p[0],p[1],tx,tz);else{L=routeTo(p[0],p[1],tx,tz);if(!L||!L.length){if(Math.hypot(tx-p[0],tz-p[1])>1.6)return false;L=[[tx,tz]];}const e=L[L.length-1];if(Math.hypot(e[0]-tx,e[1]-tz)>.05)L=L.concat([[tx,tz]]);}for(const q of L)W.push([q[0],q[1],0]);p=[tx,tz];return true;},door=(a,b)=>{W.push([a,b,1]);p=[a,b];};
  const same=A.length&&B.length&&A[0]===B[0];if(!same){const join=A.length&&B.length&&A[A.length-1]===B[B.length-1]?A[A.length-1]:null;   // (two rooms of one house meet in the room they both open from)
    for(const k of A){if(k===join)break;if(!go(...wk3In(k)))return null;door(ROOMS[k].out.x,ROOMS[k].out.z);}
    for(const k of (join?B.slice(0,B.indexOf(join)):B).slice().reverse()){if(!go(ROOMS[k].out.x,ROOMS[k].out.z))return null;door(...wk3In(k));}}
  return go(to.x,to.z)?W:null;}
// how much of a way needn't be walked, for nobody sees it: up to the last spot before the first one that's in sight. All of it: null
function wk3Skip(x,z,W){if(wk3Sees(x,z))return W;let px=x,pz=z,last=[x,z],li=0;for(let i=0;i<W.length;i++){const q=W[i];if(!q[2]){const n=Math.max(1,Math.ceil(Math.hypot(q[0]-px,q[1]-pz)/.7));for(let k=1;k<=n;k++){const a=px+(q[0]-px)*k/n,b=pz+(q[1]-pz)*k/n;if(wk3Sees(a,b))return [[last[0],last[1],1]].concat(W.slice(li));last=[a,b];li=i;}}else{if(wk3Sees(q[0],q[1])){return [[last[0],last[1],1]].concat(W.slice(i));}last=[q[0],q[1]];li=i+1;}px=q[0];pz=q[1];}return null;}
const wk3Len=(x,z,W)=>{let d=0;for(const q of W){if(!q[2])d+=Math.hypot(q[0]-x,q[1]-z);x=q[0];z=q[1];}return d;};

// ---------------------------------------------------------------- the chapter's people
function wk3Legs(id,c){const W=c.way;if(!W)return;while(W.length&&W[0][2]){const q=W.shift(),n=npcById(id);c.x=q[0];c.z=q[1];if(n){n.x=c.x;n.z=c.z;}}
  if(!W.length){c.way=null;c.go=null;c.sp=c.pace;const f=c.done;c.done=null;if(c.end)c.dir=c.end;if(f)f(c);return;}
  const L=[];while(W.length&&!W[0][2]){const q=W.shift();L.push([q[0],q[1]]);}c.go=L;c.sp=.3;c.then=()=>wk3Legs(id,c);}
function cp3Put(id,x,z,dir,o){const n=npcById(id);if(!n)return null;o=o||{};const old=ST3.cast[id];let from=old?[old.x,old.z]:[n.x,n.z];const seen=(old||n.vis&&n.loc)&&wk3Sees(from[0],from[1]);
  if(!seen&&o.via)from=[o.via.x,o.via.z];const set=(a,b)=>{const c=st3Put(id,a,b,old&&old.dir||n.dir||dir,o);c.end=dir||'S';c.pace=o.sp||(typeof npcSpeed==='function'?npcSpeed(n):1.7);c.to=[x,z];c.done=o.done||null;delete c.via;return c;};
  const cut=WK3.cut||wk3Dark();let W=cut&&!o.via?null:wk3Way(from[0],from[1],{x,z});if(W)W=wk3Skip(from[0],from[1],W);
  else if(!cut&&(seen||wk3Sees(x,z)))return null;   // no way there, and you're looking: they come when you aren't
  const c=W?set(...from):set(x,z);c.dir=W?c.dir:c.end;if(!W){if(n)n.dir=c.dir;const f=c.done;c.done=null;if(f)f(c);return c;}
  c.way=W;c.heel=c=>{const d=Math.hypot(P.x-c.x,P.z-c.z);return TK3.on&&talkingTo===n||d<.8&&(c.held=(c.held||0)+1)<240;};wk3Legs(id,c);return c;}
function cp3Off(id){const c=ST3.cast[id],n=npcById(id);delete ST3.cast[id];if(!n)return;n.route=n.wk=n.target=null;n._v=0;n.vis=true;n.loc=null;if(ST3.only){n.loc='v3off';n.vis=false;}}
// starting and stopping: the pace grows over a third of a second, and falls in the last half step
function wk3Cast(dt){for(const id in ST3.cast){const c=ST3.cast[id];if(!c.pace)continue;if(!c.go||!c.go.length){continue;}const l=c.go[c.go.length-1],d=Math.hypot(l[0]-c.x,l[1]-c.z);let v=Math.min(c.pace,(c.sp||0)+c.pace*3.2*dt);if(c.go.length===1&&!(c.way&&c.way.length))v=Math.min(v,Math.max(.45,d*2.4));c.sp=v;
    // out of sight now, and so is the rest of the way: they're there
    if((c.sk=(c.sk||0)-dt)<=0){c.sk=.8;if(!wk3Sees(c.x,c.z)){const W=c.go.map(q=>[q[0],q[1],0]).concat(c.way||[]),r=wk3Skip(c.x,c.z,W);if(r!==W){c.way=r||[[c.to[0],c.to[1],1]];c.go=null;c.then=null;wk3Legs(id,c);}}}}}

// ---------------------------------------------------------------- everybody's day
// where somebody's hour wants them: {k, x, z, room, face}. An hour of the chapter's own counts after dark too; otherwise at eight people are at home
function wk3Want(n,h){const h0=S.hour;S.hour=h;try{const c=typeof cp3Want==='function'&&cp3Want(n);if(h>=20||h<5.9)return c||'home';return wantFor(n);}catch(e){return 'home';}finally{S.hour=h0;}}
function wk3Spot(n,w){const L=LIFE[n.def.id];if(w==='route'){n.ri=((n.ri||0)+1)%L.route.length;w=L.route[n.ri];const p=placeXY(w,n);return p&&{k:w,x:p[0],z:p[1]};}
  if(w==='home'){const h=HOMES[L.home],p=homeRoomPos(n);return p?{k:w,x:p[0],z:p[1],in:h.door,home:1}:{k:w,x:h.door[0],z:h.door[1]+(h.door[1]>0?.6:.4),in:h.door,home:1,gone:1};}
  if(INDOOR[w]){const J=INDOOR[w],R=ROOMS[J.room],s=J.spots[n.def.id]||J.browse[(npcs.indexOf(n)*3)%J.browse.length];return {k:w,x:R.ox+s[0],z:R.oz+s[1],in:J.door,job:w};}
  const p=placeXY(w,n);return p&&{k:w,x:p[0],z:p[1]};}
const WK3_FACE={store:'N',church:'N',graves:'N',garage:'N',dock:'S',board:'N',porch_agnes:'S',school:'N',bake:'S',corn:'S',road_w:'W',farmgate:'W',bridge:'W'};
// they're where they were going: in a room somebody lives or works in, or out of doors
function wk3There(n,t){n.route=null;n._v=0;n.wk=Object.assign(n.wk||{},{way:null,k:t.k});n.x=t.x;n.z=t.z;n.target=t.k;n.clip='idle';if(t.in){n.loc='in';n.inDoor=t.in;n.inWant=t.job||'home';if(t.home)n.homeKey=LIFE[n.def.id].home;n.vis=!t.gone;n.dir='S';}else{n.loc='out';n.vis=true;n.inWant=null;}n.waitT=n.wk.route?6+rand()*5:9+rand()*14;}
function wk3Set(n,t){const W=wk3Way(n.x,n.z,t);n.wk=Object.assign(n.wk||{},{t,k:t.k,way:W,stuck:0,far:0});n.target=t.k;n.goingHome=t.home?true:t.job||false;n.route=null;if(!W)n.wk.lost=1;else n.wk.lost=0;}
function wk3Town(dt){if(ST3.only)return;WK3.t+=dt;
  for(const n of npcs){const id=n.def.id,L=LIFE[id];if(!L||ST3.cast[id]||n.loc==='v3off'||n.loc==='gone')continue;if(n.loc==='v3')n.loc=null;n.def.path=[[n.x,n.z]];const K=n.wk||(n.wk={ck:Math.random()*.6});
    // who's told where to go: now, and by how long the way is, a little ahead. Whoever a chapter's hour keeps somewhere stays to its end
    if((K.ck=(K.ck||0)-dt)<=0||!n.loc){K.ck=.6;let w=wk3Want(n,S.hour);const own=typeof cp3Want==='function'&&cp3Want(n)===w;if(!own&&n.loc&&S.hour>=6){const q=wk3Want(n,S.hour+.9);if(q!==w&&q!=='route'&&K.want===q)w=q;else if(q!==w&&q!=='route'){const p=INDOOR[q]?INDOOR[q].door:q==='home'?HOMES[L.home].door:PL[q],a=wk3Room(n.x,n.z),o=a&&ROOMS[a].out,x=o?o.x:n.x,z=o?o.z:n.z;
          if(p){const lead=(Math.hypot(p[0]-x,p[1]-z)*1.25/npcSpeed(n)+2)*clockRate();if(wk3Want(n,S.hour+Math.min(.9,lead))===q)w=q;}}}
      const roam=w==='route';if(!n.loc||K.want!==w||(roam||n.loc==='out')&&!K.way&&(n.waitT||0)<=0||K.lost&&!wk3Sees(n.x,n.z)){const t=wk3Spot(n,w);K.want=w;K.route=roam;
        // fresh from a night, a scene or a load: they're where the hour wants them. Else on foot
        if(t){if(!n.loc&&(WK3.cut||!wk3Sees(n.x,n.z)&&!wk3Sees(t.x,t.z)&&!(t.in&&wk3Sees(...t.in)))){wk3There(n,t);continue;}
          if(!n.loc){n.loc=wk3Room(n.x,n.z)?'in':'out';n.vis=true;}
          if(K.lost&&!wk3Sees(t.x,t.z)&&!wk3Sees(n.x,n.z)){K.lost=0;wk3There(n,t);continue;}if(Math.hypot(t.x-n.x,t.z-n.z)>.3)wk3Set(n,t);else wk3There(n,t);}}}
    const W=K.way,near=Math.hypot(P.x-n.x,P.z-n.z)<(W?1.1:1.9),talk=talkingTo===n;
    if(!W||!W.length){n.clip=talk?'talk':'idle';n._v=0;n.waitT=(n.waitT||0)-dt;if(talk||near)n.dir=dirOf(P.x-n.x,P.z-n.z);else if(WK3_FACE[n.target]&&!n.facedT&&!wk3Room(n.x,n.z))n.dir=WK3_FACE[n.target];continue;}
    if(n.vis===false){const kid=typeof kp3Kid==='function'&&kp3Kid(id)&&isNight();if(kid&&!wk3Sees(n.x,n.z)){wk3There(n,K.t);continue;}n.vis=true;}   // (a child is never out while it walks: keep3.js)
    if(talk||near&&(K.held=(K.held||0)+dt)<6){n.clip=talk?'talk':'idle';n._v=0;n.dir=dirOf(P.x-n.x,P.z-n.z);continue;}if(!near)K.held=0;
    const q=W[0];if(q[2]){W.shift();n.x=q[0];n.z=q[1];n.loc=wk3Room(n.x,n.z)?'in':'out';if(n.loc==='out')n.inWant=null;if(!W.length)wk3There(n,K.t);continue;}
    const dx=q[0]-n.x,dz=q[1]-n.z,d=Math.hypot(dx,dz),sp=npcSpeed(n);n._v=Math.min(sp,(n._v||0)+sp*3.5*dt);if(W.length===1)n._v=Math.min(n._v,Math.max(.45,d*2.4));const st=Math.min(d,n._v*dt);
    if(d<=st+1e-6||d<.05){n.x=q[0];n.z=q[1];W.shift();npcStride(n,d);n.clip='walk';if(!W.length)wk3There(n,K.t);continue;}
    const ox=n.x,oz=n.z,rm=wk3Room(ox,oz);n.x+=dx/d*st;n.z+=dz/d*st;if(!rm)collide(n,.3);const m=Math.hypot(n.x-ox,n.z-oz);n.dir=dirOf(dx,dz);npcStride(n,m);n.clip=m>st*.3?'walk':'idle';
    // something in the road: round it. After three tries, once nobody's looking, past it
    if(m<st*.3){K.stuck+=dt;if(K.stuck>.8){K.stuck=0;K.tries=(K.tries||0)+1;const a=wk3Way(n.x,n.z,K.t);if(a)K.way=a;if(K.tries>3){const r=wk3Skip(n.x,n.z,K.way);if(!r)wk3There(n,K.t);else if(r!==K.way){K.way=r;K.tries=0;}WK3.lost=(WK3.lost||[]).concat(id+' '+S.day+'/'+S.hour.toFixed(1)+' '+n.x.toFixed()+','+n.z.toFixed()+' > '+K.k).slice(-9);}}}else{K.stuck=0;if(m>st*.8&&(K.far+=m)>4){K.far=0;K.tries=0;}}}}

if(V3.on){WK3.n=0;
  {const _t=townTick;townTick=function(dt){if(!(typeof st3Has==='function'&&st3Has()))return _t.apply(this,arguments);if(typeof wcFresh==='function'&&wcFresh()&&!wcStaged())return;return wk3Town(dt);};}
  // whoever was let go (a scene's end, the chapter's) is given back to their day where they stand; the bell sends nobody home in one frame
  {const _p=placeNPCs;placeNPCs=function(){if(!(typeof st3Has==='function'&&st3Has())||wk3Dark())return _p.apply(this,arguments);for(const n of npcs)if(n.wk)n.wk.ck=0;};}
  {const _o=st3Off;st3Off=function(id){if(ST3.only||wk3Dark()||!st3Has())return _o.apply(this,arguments);cp3Off(id);};}
  {const _u=update;update=function(dt){if(st3Has())wk3Look();const r=_u.apply(this,arguments);if(st3Has()&&S.mode==='play')wk3Cast(dt);return r;};}
  {const _r=render;render=function(){if(S.mode!=='play')WK3.n++;return _r.apply(this,arguments);};}   // a picture drawn that wasn't play: what comes after it is a new shot
}
