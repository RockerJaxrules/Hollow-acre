/* Nobody teleports. watch(ev) looks, after every step of play, at each person who can be seen: from one step to the next, in one shot, nobody may move more
   than a stride, stand where nobody was, or be gone, unless it's at a door or at the picture's edge. A shot ends when the picture goes dark or changes (a room,
   a night, a scene) or you are moved far. verdict(ev) is the list of faults: who, when, where from and to. */
const watch=ev=>ev(`(()=>{if(window.__jump)return 0;const J=window.__jump={bad:[],last:new Map(),n:0,k:'',px:0,pz:0,steps:0,seen:0};
  const see=(x,z)=>{const X=sx(x),Y=sz(z)-28;return X>14&&X<VW-14&&Y>14&&Y<VH-30;},edge=(x,z)=>{const X=sx(x),Y=sz(z)-28;return X<70||X>VW-70||Y<70||Y>VH-80;};
  const door=(x,z)=>{for(const k in ROOMS){const R=ROOMS[k];if(R.out&&Math.hypot(R.out.x-x,R.out.z-z)<1.5)return true;if(R.w&&Math.hypot(R.ox+R.door-x,R.oz+R.d-.45-z)<1.2)return true;}for(const k in HOMES){const d=HOMES[k].door;if(d&&Math.hypot(d[0]-x,d[1]-z)<1.8)return true;}for(const k in INDOOR){const d=INDOOR[k].door;if(Math.hypot(d[0]-x,d[1]-z)<1.8)return true;}return false;};
  {const _r=render;render=function(){if(S.mode!=='play')J.n++;return _r.apply(this,arguments);};}
  {const _u=update;update=function(dt){const r=_u.apply(this,arguments);if(!st3Has())return r;const dark=S.mode!=='play'||+$('fade').style.opacity>=.9||typeof CUT3!=='undefined'&&CUT3.cur,k=J.n+'|'+(S.room||'')+'|'+S.day,moved=Math.hypot(P.x-J.px,P.z-J.pz);J.px=P.x;J.pz=P.z;
    if(dark||k!==J.k||moved>4){J.k=k;J.last.clear();if(!dark)for(const n of npcs)J.last.set(n,[n.vis,n.x,n.z,see(n.x,n.z)]);return r;}J.steps++;
    for(const n of npcs){const q=J.last.get(n)||[false,0,0,false],v=!!n.vis,s=v&&see(n.x,n.z),d=Math.hypot(n.x-q[1],n.z-q[2]);let w='';if(s)J.seen++;
      if(q[0]&&q[3]&&s&&d>Math.max(.4,dt*7))w='jumps';else if(s&&!q[3]&&(!q[0]||d>1)&&!edge(n.x,n.z)&&!door(n.x,n.z))w='is there at once';else if(q[0]&&q[3]&&!s&&(!v||d>1)&&!edge(q[1],q[2])&&!door(q[1],q[2]))w='is gone at once';
      if(w&&J.bad.length<40)J.bad.push(n.def.id+' '+w+', day '+S.day+' '+S.hour.toFixed(2)+(S.room?' in '+S.room:'')+', '+[q[1],q[2],n.x,n.z].map(a=>a.toFixed(1)).join(' ')+' '+(n.loc||'-')+' '+(n.target||'')+(ST3.cast[n.def.id]?' cast':''));J.last.set(n,[v,n.x,n.z,s]);}return r;};}return 1;})()`);
const verdict=async ev=>{const [b,n,s]=JSON.parse(await ev('JSON.stringify([__jump.bad,__jump.steps,__jump.seen])'));return {bad:[...new Set(b)].slice(0,12).map(x=>'nobody teleports: '+x),steps:n,seen:s};};
module.exports={watch,verdict};
