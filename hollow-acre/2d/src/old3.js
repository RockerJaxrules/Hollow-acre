/* ================= the old game's plot, held under the new story (?v3=1). One list: every chance meeting, omen, body, animal's death, night event,
   letter, errand, quest and panel of the old game, by the name of the function that starts it. While a story is in this save, that function does
   nothing. In a save without one, and with the switch off, everything is as it was.
   A line is [name, its file, kind, what it was, who holds it, is it on?]. `who holds it` is empty when this file does; a part of the rebuild that already
   held it is named there. `is it on?` is true when one is running all the same: tools/v3/test_chap.js --old asks each, sets each off, and lets
   fourteen days go by; every other run of the robot fails too when a line of the old plot is said. A new hold: add a line, with its setter in O3_HOLD. */
const OLD3=[
  // ---- people met by chance, and what they ask
  ['encPick','guide.js','meeting','the chance meetings by day (a second Otto who dares you, Hale at the graves, Dunn and his list)','',()=>!!S.enc],
  ['postRequest','guide.js','errand','“Help wanted” on the board','',()=>!!S.req],
  ['rxOverheard','reactive.js','talk','the old valley’s words over people’s heads','story3.js',()=>RX.bub.length>0],
  ['socialTalk','social.js','talk','the old talk: friendship scenes, gaslighting, the old gift button','talk3.js',null],
  ['ldOnTalk','leads.js','talk','the old leads (candles, the diary’s pages), heard in talk','talk3.js',null],
  ['spMoveInNews','spouse.js','talk','whoever you married by the old rules moves in overnight','',null],
  // ---- bodies and animals
  ['gorePersonAdd','gore.js','body','people found dead in the woods, from day 4','',()=>goreS().kills.some(k=>k.person||/^(coat|boots|tree|hiker)$/.test(k.kind))],
  ['goreKillAdd','gore.js','animal','animals found dead, from day 2','',()=>goreS().kills.length>0],
  ['goreDecal','gore.js','body','what they left on the ground','',null],
  ['goreSplat','gore.js','body','and on the snow and the corn','',null],
  ['goreSight','sights.js','body','the close picture of a dead thing','',null],
  ['goreSightP','gore.js','body','the close picture of a dead person','',null],
  // ---- the one who is taken
  ['missing','routines.js','plot','one of the town missing each few days, Everett lost in the woods','valley3.js',()=>missingNow().length>0||npcs.some(n=>['gone','woods','undercroft'].includes(n.loc))],
  // ---- the night
  ['horrorUpdate','horror.js','night','steps behind you, the tall one, the silence, “it has been watching for 34”','keep3.js',()=>HZ.follow>0||HZ.silence>0||!!HZ.tall],
  ['hollowUpdate','game.js','night','the old Hollow Man’s walk','keep3.js',()=>H.vis],
  ['jumpScare','game.js','night','the face that jumps at you','',null],
  ['ruthUpdate','game.js','night','the girl at dusk','story3.js',()=>!!ruth.vis],
  ['answerPhone','game.js','night','the telephone that rings at night','keep3.js',()=>!!phone.ring],
  ['rgnTick','rgnight.js','night','the heads in the water, the child at Greyfield, the dolls','',null],
  ['rgnOnce','rgnight.js','night','what each of those says','',null],
  ['w79pStart','world379p.js','night','three knocks at the cabin’s door','',()=>!!W79P.on],
  ['w79pBOk','world379p.js','night','the knock that wakes you, and the mirror','',()=>!!W79P.b],
  ['w79qOk','world379q.js','night','the lamp in the lane that follows you','',()=>!!(typeof W79Q!=='undefined'&&W79Q.on)],
  ['w79tOk','world379s.js','night','the false message, the bell in the afternoon, the face at the glass','',()=>!!W79T.win],
  ['nightRooms','homesdress.js','night','the door that was never there, the church without its pews','',()=>[NIGHTROOM.cabinDoor,O3.door].some(d=>d&&!d.hide)||NIGHTROOM.pews.some(p=>p.o.hide)],
  ['sgCurrent','saga.js','quest','the old story’s next step','story3.js',()=>!!sgCurrent()],
  // ---- your nerve
  ['mindUpdate2','mind.js','omen','friends’ voices from the dark, the watcher, the false death, the false clock','',()=>!!M.watcher||M.hudLie>0],
  ['mindInput','mind.js','omen','your hands turning left and right about','',null],
  ['mindBlackout','mind.js','omen','losing the night and waking elsewhere','keep3.js',()=>!!M.blackout],
  ['fakeDeath','mind.js','omen','the false “you died”','',null],
  ['mindFigures','mind.js','omen','the shapes in the corn, your double, the one that runs at you','keep3.js',()=>M.figs.length>0||!!M.dop||!!M.rush],
  ['mindNPCOver','mind.js','omen','people with no faces','',null],
  ['mindCropOver','mind.js','omen','crops with eyes','',null],
  ['doubt','doubt373.js','omen','the mind games: a chair turned, a clock put back, a name spelled wrong, a word changed','',()=>D373.o3n!=null&&D373.log.length>D373.o3n],
  ['fearFumble','fear378.js','omen','your hands shake and you drop your tool','',null],
  // ---- letters
  ['stStart','story.js','letter','“Chapter Two: The Tithe”, the letters in the mailbox, the last week','',()=>!!(S.st&&(S.st.started||S.st.mail||S.st.tithe))],
  ['storyUpdate','story.js','plot','everyone stops, the table laid for two, the lit windows','',null],
  ['stEnding','story.js','plot','the old endings','',()=>!!(S.st&&S.st.done)],
  ['st37Card','story337.js','letter','the old chapters’ cards','',()=>{const c=$('chCard');return !!c&&c.classList.contains('on')&&Object.values(SG_CH).some(q=>q[1]===c.querySelector('.t').textContent);}],
  ['dkExileAsk','darkpath.js','letter','the dark path: gifts on the step, who is to be sent away','',()=>!!(S.dk&&(S.dk.exile||S.dk.taken))],
  ['sgPlay','saga.js','quest','the old story’s scenes','',null],
  ['sagaTick','saga.js','quest','the old story’s clock','story3.js',null],
  // ---- quests and lessons
  ['lessonsUpdate','progress.js','quest','Caitlyn’s old lessons','story3.js',null],
  ['maeUpdate','progress.js','quest','and Caitlyn coming up the lane with them','',null],
  ['openWard','progress.js','quest','the Ward ledger','',()=>wardDone()>0],
  ['mendOpen','mending.js','quest','the mending ledger','story.js',()=>mendOpen()],
  ['rgForageRoll','regionstory.js','quest','the old outer lands and their milestones','valley3.js',()=>RG_MILES.length>0],
  // ---- panels
  ['showLevelUps','skills.js','panel','“Level up”, “Choose a profession. It’s for good.”','',()=>!!($('lvlUp')&&!$('lvlUp').hidden)||!!(S.skPending&&S.skPending.length)],
  ['levelUp','skills.js','panel','the bell and the line when a skill goes up (it still counts)','',()=>SK_FLOAT.length>0],
  // ---- lines said by the way
  ['say','(a line)','omen','what your nerve says of itself, the nightmares, your initials in the heartwood, tally marks in the mine, the pews gone','',null]];
// lines of the old plot that are said from inside something the new game keeps
const O3_RE=/^The pews are gone|^Carved into the heartwood|scratched tally marks|It has been watching for|You should be asleep\. It’s easier|^You’re an? .+ now\.$|More in the morning\.$/;
const O3_SAY={test:m=>O3_RE.test(m)||TIER_MSG.includes(m)||NIGHTMARES.includes(m)};
const O3={held:{},on:()=>typeof st3Has==='function'&&st3Has()};
if(V3.on){
  const hold=(n,f,r)=>function(){if(!O3.on())return f.apply(this,arguments);O3.held[n]=(O3.held[n]||0)+1;return typeof r==='function'?r.apply(this,arguments):r;};
  // (never mindInput: tapact.js hangs the walk to where you tapped on it, and sleep the standing still. Its own trick needs M.invert, which is 0 below)
  // the functions' own names: a setter each, for they are one script's and can't be reached by a string
  const O3_HOLD=[()=>encPick=hold('encPick',encPick,null),()=>postRequest=hold('postRequest',postRequest,null),()=>spMoveInNews=hold('spMoveInNews',spMoveInNews),
    ()=>gorePersonAdd=hold('gorePersonAdd',gorePersonAdd,null),()=>goreKillAdd=hold('goreKillAdd',goreKillAdd,null),()=>goreDecal=hold('goreDecal',goreDecal,null),()=>goreSplat=hold('goreSplat',goreSplat,null),
    ()=>goreSight=hold('goreSight',goreSight,false),()=>goreSightP=hold('goreSightP',goreSightP,false),()=>socialTalk=hold('socialTalk',socialTalk),()=>ldOnTalk=hold('ldOnTalk',ldOnTalk),
    ()=>jumpScare=hold('jumpScare',jumpScare),()=>answerPhone=hold('answerPhone',answerPhone),()=>rgnTick=hold('rgnTick',rgnTick),()=>rgnOnce=hold('rgnOnce',rgnOnce,false),
    ()=>w79pStart=hold('w79pStart',w79pStart),()=>w79pBOk=hold('w79pBOk',w79pBOk,false),()=>w79qOk=hold('w79qOk',w79qOk,false),()=>w79tOk=hold('w79tOk',w79tOk,false),
    ()=>mindUpdate2=hold('mindUpdate2',mindUpdate2),()=>mindBlackout=hold('mindBlackout',mindBlackout),()=>fakeDeath=hold('fakeDeath',fakeDeath),
    ()=>mindNPCOver=hold('mindNPCOver',mindNPCOver),()=>mindCropOver=hold('mindCropOver',mindCropOver),()=>fearFumble=hold('fearFumble',fearFumble),
    ()=>stStart=hold('stStart',stStart),()=>storyUpdate=hold('storyUpdate',storyUpdate),()=>stEnding=hold('stEnding',stEnding),()=>st37Card=hold('st37Card',st37Card),()=>dkExileAsk=hold('dkExileAsk',dkExileAsk),
    ()=>sgPlay=hold('sgPlay',sgPlay),()=>maeUpdate=hold('maeUpdate',maeUpdate),()=>openWard=hold('openWard',openWard),
    // a skill goes on counting, and is worth what it was worth: no bell, no line, no panel, and no trade to choose
    ()=>showLevelUps=hold('showLevelUps',showLevelUps,()=>{S.skPending.length=0;}),()=>levelUp=hold('levelUp',levelUp,k=>{if(k==='combat'){S.hpMax+=5;S.hp=Math.min(S.hpMax,S.hp+5);}})];
  O3.miss=[];for(const f of O3_HOLD)try{f();}catch(e){O3.miss.push(String(f).slice(4,24));console.error('old3',String(f).slice(4,40),e.message);}
  // what no function starts: a list that is looked at, a clock that runs down
  O3.tick=()=>{S.enc=S.req=null;M.invert=0;GORE.huntT=99;const K=S.gore&&S.gore.kills;if(K&&K.length){for(const k of K)goreKillHide(k.id);K.length=0;}
    if(D373.o3n==null)D373.o3n=D373.log.length;if(D373.rec&&D373.rec.gap<200)D373.rec.gap=300;TRAIL.length=0;HZ.sessionT=0;
    if(NIGHTROOM.cabinDoor){NIGHTROOM.cabinDoor.hide=true;O3.door=NIGHTROOM.cabinDoor;NIGHTROOM.cabinDoor=null;}if(!NIGHTROOM.o3){NIGHTROOM.o3=1;if(NIGHTROOM.state.church)for(const p of NIGHTROOM.pews){p.o.hide=false;if(p.r&&!rects.includes(p.r))rects.push(p.r);}}
    NIGHTROOM.state.church=isNight()&&!S.bound;if(S.skPending&&S.skPending.length)S.skPending.length=0;};
  {const _u=update;update=function(){if(O3.on())O3.tick();else if(O3.door){NIGHTROOM.cabinDoor=O3.door;O3.door=null;}return _u.apply(this,arguments);};}
  {const _t=toast;toast=function(m){if(typeof m==='string'&&O3.on()){if(O3_SAY.test(m)){O3.held.say=(O3.held.say||0)+1;return;}
      // “It’s Dr.’s birthday”: a title isn't a name
      if(/^It’s (Dr\.|Pastor|Sheriff|Miss|Mrs\.|Mr\.|Deputy)’s birthday/.test(m)){const w=m.match(/^It’s (\S+)’s/)[1],n=npcs.find(n=>n.def.name.startsWith(w+' ')&&BDAY[n.def.id]===dayOfMonth());if(n&&!(S.friend&&S.friend[n.def.id]>0))return;if(n)arguments[0]=m.replace(w+'’s',n.def.name.split(' ').slice(0,2).join(' ')+'’s');}}
    return _t.apply(this,arguments);};}
}
