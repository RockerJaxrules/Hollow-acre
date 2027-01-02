/* ================= the rebuild (?v3=1): no minigame in the old look (decision 176). Until its new one is in, whatever a game stood in front of goes on
   without it, with the fair ordinary result a middling hand would have had: the bench makes the thing in its hours, the block is done, Gideon's bellows and
   Ida's dough are a moment's work with your own hands. Nothing waits for a game and nothing is lost by it. Fishing stays on, the old game until its new one is drawn (decision 184).
   A new game takes itself out of here with GAMES3.new.add('forge'|'saw'|'dough'|'bite'|'butcher'). ?games=1 shows the old ones again, for a look at them. ================= */
const GAMES3={on:false,new:new Set(['bite']),skipped:[],Q:.6};
try{GAMES3.on=V3.on&&new URLSearchParams(location.search).get('games')!=='1';}catch(e){}
if(GAMES3.on){
  // at the benches: "by hand" goes where the hand's work was a game (the block stays: there it's the question who does it)
  const ways={saw:'saw',knead:'dough'};for(const k of Object.keys(BN3_PLAY))if(ways[BN3_PLAY[k]]&&!GAMES3.new.has(ways[BN3_PLAY[k]]))delete BN3_PLAY[k];
  // the four doors every old game went through: each is over before it began
  const pass=(name,done,q)=>{GAMES3.skipped.push(String(name||''));setTimeout(()=>{try{done&&done(q===undefined?GAMES3.Q:q);}catch(e){console.error('games3 '+name,e);}},30);};
  mg4Run=(def,name,done)=>pass(name,done);cg3Run=(def,name,done)=>pass(name,done);craftGame2=(v,r,steps,done)=>pass(r&&r.name,done);craftGame=(type,r,done)=>pass(r&&r.name,done);
  // a step of the story that was a game: three pulls or three turns of the dough, bent over it, then it's done
  {const _t=cp3Touch;cp3Touch=function(q,p,k){if(p.do!=='game'||!cp3S().q[q.id]||CP3.busy||!cp3Need(q,p))return _t.apply(this,arguments);
    cp3S().cur=q.id;CP3.busy=true;const at=cp3Pos(cp3Spots(p)[k]||cp3Spots(p)[0]),forge=p.scene==='forge';if(at)faceTo(at.x,at.z);GAMES3.skipped.push(p.name);let n=0;
    const turn=()=>{if(!cp3S().q[q.id]||S.mode!=='play'){CP3.busy=false;return;}if(n++>=3){CP3.busy=false;CP3.gt=0;cp3Do(q,p);return;}
      if(A.ok){if(forge){A.hiss(.7,.13,'bandpass',420,{slide:900,q:.8,a:.18});A.hiss(.5,.05,'highpass',1800,{a:.1,delay:.25});}else{SFX.thud&&SFX.thud(0,.16);A.hiss(.25,.04,'lowpass',500,{delay:.12});}}
      startAnim('grab',.75,at,()=>setTimeout(turn,90));};turn();};}
  // on the line, if fishing should ever be off: the press at the bite is all there is; a moment's pull, and it's landed
  if(!GAMES3.new.has('bite')){startMG=f=>{GAMES3.skipped.push('fish');Object.assign(MG,{on:true,f,sp:f?FISH_SP[f[0]]:null,hold:false,perfect:false,landed:0,snapped:false,tn:0,prog:1,d:f?f[2]:.2,beh:f?f[3]:'smooth',horror:false,scare:false,last:performance.now()});
    fish.state='reel';SFX.splash&&SFX.splash(.5);setTimeout(()=>{if(MG.on)endMG(true);},750);};
    // and the throw is one press too, without the bar beside you: a plain good throw
    const _a=fishAct;fishAct=function(){const r=_a.apply(this,arguments);if(fish.state==='power'){fish.power=Math.max(.3,FC.lo-.08);_a.apply(this,arguments);}return r;};}
}
