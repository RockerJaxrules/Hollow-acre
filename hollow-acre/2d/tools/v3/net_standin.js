/* A stand-in for the relays, FOR TESTS ONLY: nothing of it is in the game. Every page of a run hangs on one hub in this process, so two to four pages, each in a
   browser context (so a save) of its own, find each other with no connection. The game asks HollowNet.joinRoom as ever (src/net.js) and doesn't know.
     const net=require('./net_standin.js')({delay:40});  await net.put(context) before its first page;  net.cut(page) takes a page off the line as a lost connection does,
     net.mend(page) lets it back on;  net.log counts what was sent, by kind, net.bytes how much;
     net.drop=m=>true loses a message on its way;  net.rooms: who is on which line;  await net.stranger(room) is somebody on a line who isn't a game at all: {id, got, send(kind, data, to), leave()} */
module.exports=function hub(o){o=Object.assign({delay:40},o||{});const pages=new Map(),rooms=new Map(),N={log:{},bytes:0,o,rooms,drop:null};
  const say=(id,m)=>{const q=pages.get(id);if(!q||q.off)return;setTimeout(()=>{if(!q.off)q.page.evaluate(m=>window.__netIn&&window.__netIn(m),m).catch(()=>{});},o.delay);};
  N.put=async ctx=>{await ctx.exposeBinding('__netOut',({page},m)=>{let q=pages.get(m.id);if(!q){q={page,id:m.id,off:false};pages.set(m.id,q);}if(q.off)return;if(!rooms.has(m.room))rooms.set(m.room,new Set());const R=rooms.get(m.room);
      if(m.t==='join'){for(const k of R){say(k,{t:'in',room:m.room,from:m.id});say(m.id,{t:'in',room:m.room,from:k});}R.add(m.id);}
      else if(m.t==='bye'){R.delete(m.id);for(const k of R)say(k,{t:'out',room:m.room,from:m.id});}
      else if(!R.has(m.id)||N.drop&&N.drop(m))return;   // (not on the line yet: nobody hears it)
      else{const w=m.a+(m.a==='evt'&&m.d?':'+m.d.t:'');N.log[w]=(N.log[w]||0)+1;N.bytes+=JSON.stringify(m.d||null).length;for(const k of R)if(k!==m.id&&(!m.to||m.to===k))say(k,{t:'d',room:m.room,from:m.id,a:m.a,d:m.d});}});
    await ctx.addInitScript(()=>{const id='p'+Math.random().toString(36).slice(2,9),R={};window.__netId=id;const out=m=>{try{window.__netOut(Object.assign({id},m));}catch(e){}};
      window.__netIn=m=>{const r=R[m.room];if(!r)return;if(m.t==='in'){if(r.O.onPeerJoin)r.O.onPeerJoin(m.from);}else if(m.t==='out'){if(r.O.onPeerLeave)r.O.onPeerLeave(m.from);}else for(const f of r.A[m.a]||[])f(m.d,{peerId:m.from});};
      const H={selfId:id,joinRoom(c,room){const A={},O={onPeerJoin:null,onPeerLeave:null,makeAction(a,c){if(c&&c.onMessage)(A[a]=A[a]||[]).push(c.onMessage);return {send:(d,o)=>{out({t:'d',room,a,d,to:(o&&o.target)||null});return Promise.resolve();}};},
          leave(){out({t:'bye',room});delete R[room];return Promise.resolve();}};R[room]={A,O};setTimeout(()=>out({t:'join',room}),30);return O;}};
      Object.defineProperty(window,'HollowNet',{value:H,writable:false,configurable:false});addEventListener('pagehide',()=>{for(const r in R)out({t:'bye',room:r});});});};
  const of=page=>[...pages.values()].filter(q=>q.page===page),each=(q,f)=>{for(const [r,R] of rooms)if(R.has(q.id))for(const k of R)if(k!==q.id)f(r,k);};
  N.cut=page=>{for(const q of of(page)){each(q,(r,k)=>say(k,{t:'out',room:r,from:q.id}));q.off=true;}};
  N.mend=page=>{for(const q of of(page)){q.off=false;each(q,(r,k)=>{say(k,{t:'in',room:r,from:q.id});say(q.id,{t:'in',room:r,from:k});});}};
  N.stranger=async room=>{const id='x'+Math.random().toString(36).slice(2,9),got=[];pages.set(id,{id,off:false,page:{evaluate:(f,m)=>{got.push(m);return Promise.resolve();}}});if(!rooms.has(room))rooms.set(room,new Set());const R=rooms.get(room);for(const k of R)say(k,{t:'in',room,from:id});R.add(id);
    return {id,got,send:(t,d,to)=>{for(const k of R)if(k!==id&&(!to||to===k))say(k,{t:'d',room,from:id,a:t==='pres'?'pres':'evt',d:t==='pres'?d:{t,d}});},leave(){R.delete(id);for(const k of R)say(k,{t:'out',room,from:id});}};};
  return N;};
