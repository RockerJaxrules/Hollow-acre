/* ================= the soundtrack (OWNER_QUEUE 187): six pieces written for this game (tools/ui3/score.py), one tune of the valley's own in all of them.
   Which one plays goes by where you are, the hour, the weather and what is behind you:
     morning  the farm and the open valley by day      town   among the houses by day      evening  from half past four
     rain     while it rains                            night  after dark                    chase    when the thing is close behind you
   A piece plays once, and then the valley is left to itself for a while. Indoors the same piece goes on, from outside: quieter, and through the walls.
   A file is fetched when it is first wanted (spr/v3/audio/<name>.json), opened at 24 kHz and let go when it has been played. The scenes' cues (mus3Play) use the same pieces.
   The title's and the bag's music stay title3.js's; the made-up notes of reactive.js and the night's own are still while this plays. ================= */
const MUS3={on:V3.on,now:'',o:null,rest:0,want:'',since:0,cue:null,log:[],err:0,gone:{}};
if(MUS3.on){
  // how loud, how long (seconds, without the half second at either end of the chase, which goes round); how long it is quiet afterwards
  const N={morning:{v:.34,q:[45,85]},town:{v:.30,q:[40,75]},evening:{v:.36,q:[40,75]},rain:{v:.40,q:[25,60]},night:{v:.42,q:[70,140]},chase:{v:.5,loop:51.2}},
    CUE={valley:'morning',supper:'evening',dread:'night',harvest:'town'},buf={};let busy=false;
  const load=n=>buf[n]||(buf[n]=fetch('spr/v3/audio/'+n+'.json?b='+BUILD_ID).then(r=>{if(!r.ok)throw new Error(r.status);return r.json();}).then(o=>{const s=atob(o.mp3),a=new Uint8Array(s.length);for(let k=0;k<s.length;k++)a[k]=s.charCodeAt(k);return a.buffer;})
    .catch(e=>{delete buf[n];MUS3.gone[n]=(MUS3.gone[n]||0)+1;console.warn('no music: '+n);return null;}));
  const open=b=>{const O=window.OfflineAudioContext||window.webkitOfflineAudioContext,a=b.slice(0);try{const c=new O(2,1,24000);return new Promise((y,n)=>{const p=c.decodeAudioData(a,y,n);if(p&&p.catch)p.catch(n);});}catch(e){return A.ctx.decodeAudioData(b.slice(0));}};
  const stop=T=>{const o=MUS3.o;MUS3.o=null;MUS3.now='';if(!o||o.c!==A.ctx)return;try{const t=o.c.currentTime;o.g.gain.cancelScheduledValues(t);o.g.gain.setValueAtTime(o.g.gain.value,t);o.g.gain.linearRampToValueAtTime(0,t+T);o.s.onended=()=>{try{o.g.disconnect();o.f.disconnect();}catch(e){}};o.s.stop(t+T+.05);}catch(e){}};
  const start=n=>{if(busy||!A.ok||!A.ctx||A.ctx.state!=='running'||(MUS3.gone[n]||0)>2)return;busy=true;const c=A.ctx;
    load(n).then(b=>b&&A.ctx===c&&MUS3.want===n?open(b):null).then(b=>{busy=false;if(!b||A.ctx!==c||MUS3.want!==n)return;const s=c.createBufferSource(),f=c.createBiquadFilter(),g=c.createGain(),k=N[n],t=c.currentTime;s.buffer=b;
      if(k.loop){s.loop=true;s.loopStart=.5;s.loopEnd=.5+k.loop;}f.type='lowpass';f.frequency.value=S.room?1100:9000;f.Q.value=.3;g.gain.value=0;s.connect(f);f.connect(g);g.connect(A.master);s.start(0,k.loop?.5:0);
      const o={s,f,g,c,n,t,v:0,len:b.duration};s.onended=()=>{if(MUS3.o===o){MUS3.o=null;MUS3.now='';MUS3.rest=performance.now()+1000*(k.q?k.q[0]+Math.random()*(k.q[1]-k.q[0]):0);}try{g.disconnect();f.disconnect();}catch(e){}};
      MUS3.o=o;MUS3.now=n;MUS3.log.push(n);if(MUS3.log.length>40)MUS3.log.shift();}).catch(e=>{busy=false;MUS3.err++;});};
  const town=()=>{const x=P.x,z=P.z,k=MUS3.want==='town'?3:0;return x>78-k&&x<170+k&&z>-6-k&&z<62+k;};   // (three paces past the edge before it turns over)
  // close behind you, and coming: from then until it has let go of you for four seconds
  let hot=0;const danger=()=>{const W=typeof KP3!=='undefined'?KP3.w:null,t=performance.now();if(W&&!S.room&&(W.mode==='come'&&(W.dan>.25||(W.press>.35&&Math.hypot(P.x-W.x,P.z-W.z)<5.5))))hot=t+4000;return S.mode==='play'&&t<hot;};
  function pick(){if(document.hidden||S.mode==='title')return '';if(typeof CUT3!=='undefined'&&CUT3.cur)return MUS3.cue||'';MUS3.cue=null;if(S.mode!=='play'&&S.mode!=='talk'&&S.mode!=='scare')return S.mode==='sleep'?'':MUS3.want;
    if(S.mode==='scare')return '';for(const e of ['title','creator']){const d=$(e);if(d&&!d.hidden&&d.getClientRects().length)return '';}
    if(danger())return 'chase';if(isNight())return 'night';if(typeof raining==='function'&&raining())return 'rain';if(S.hour>=16.5||S.hour<5)return 'evening';return (S.room?MUS3.want==='town':town())||(S.room&&S.room!=='cabin'&&!MUS3.want)?'town':'morning';}
  let next='',at=0;
  MUS3.tick=()=>{const t=performance.now();if(MUS3.o&&MUS3.o.c!==A.ctx){MUS3.o=null;MUS3.now='';}
    const w=pick();if(w!==next){next=w;at=t;}
    if(w!==MUS3.want&&t-at>(w==='chase'||!w||MUS3.want==='chase'||(typeof CUT3!=='undefined'&&CUT3.cur)?150:2500)){const was=MUS3.want;MUS3.want=w;if(MUS3.o&&MUS3.now!==w)stop(w==='chase'?.6:was==='chase'?3:4);MUS3.rest=w==='chase'||was===''?0:t+(was==='chase'?6000:1200);}
    if(!A.ok||!A.ctx)return;if(MUS3.want&&!MUS3.o&&t>MUS3.rest)start(MUS3.want);
    const o=MUS3.o;if(!o)return;const bag=$('bag'),low=(bag&&!bag.hidden)||(S.paused&&!(typeof CUT3!=='undefined'&&CUT3.cur)),v=N[o.n].v*(S.room&&o.n!=='chase'?.62:1)*(low?.5:1)*(typeof TK3!=='undefined'&&TK3.on?.7:1),c=o.c.currentTime;
    if(v!==o.v){o.g.gain.setTargetAtTime(v,c,o.v?.5:(o.n==='chase'?.25:.8));o.v=v;}const F=S.room?1100:9000;if(F!==o.F){if(o.F)o.f.frequency.setTargetAtTime(F,c,.35);o.F=F;}};
  setInterval(()=>{try{MUS3.tick();}catch(e){if(!MUS3.err++)console.error('music',e);}},200);
  // the scenes' cues: a piece of the soundtrack where there is one; false: the scene keeps its own sound (wind, the organ, the train)
  window.mus3Play=n=>{MUS3.cue=CUE[n]||null;return !!MUS3.cue;};
  // the notes made up as the game goes along, by day and by night, are still
  {const _n=SFX.note;SFX.note=function(f,v,night){if(typeof night==='boolean'&&S.mode==='play'&&!(typeof CUT3!=='undefined'&&CUT3.cur))return;return _n.apply(this,arguments);};}
}
