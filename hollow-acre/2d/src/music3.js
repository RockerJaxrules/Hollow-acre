/* ================= the soundtrack (OWNER_QUEUE 187): six pieces written for this game (tools/ui3/score.py), one tune of the valley's own in all of them.
   Which one plays goes by where you are, the hour, the weather and what is behind you:
     morning  the farm and the open valley by day      town   among the houses by day      evening  from half past four
     rain     while it rains                            night  after dark                    chase    when the thing is close behind you
     dread    it is about, and the crickets have stopped         hush   one tick in an empty room       wrong  the valley's tune, flat, with a note missing
     sting    a breath drawn in and cut off: three times in a whole game (mus3Sting), never more
   Silence is a cue like the others: 'still' takes away the music, and with it the wind and the crickets (mus3Mood('still',seconds)).
   A piece plays once, and then the valley is left to itself for a while. Indoors the same piece goes on, from outside: quieter, and through the walls.
   A file is fetched when it is first wanted (spr/v3/audio/<name>.json), opened at 24 kHz and let go when it has been played. The scenes' cues (mus3Play) use the same pieces.
   The title's and the bag's music stay title3.js's; the made-up notes of reactive.js and the night's own are still while this plays. ================= */
const MUS3={on:V3.on,now:'',o:null,rest:0,want:'',since:0,cue:null,log:[],err:0,gone:{},mood:'',moodT:0,air:1};
// every scene of the story and what is heard in it (test_music3.js names one that isn't here). A staged scene has its own cues step by step; what stands here is for its steps
// without one. 'valley': the day's own piece goes on under it; 'still': nothing does, on purpose
const MUS3_SCENE={},MUS3_SAYS={
  still:'ch12_windy ch3_16_hat ch4_18_box ch4_19_hale ch4_cait_knew ch6_24_bell ch6_silence ch7_down ch8_no_letters ch8_tell_it ch8_the_lever ch9_roll_5 ch9_roll_6 ch10_34_letters ch10_sheet_back ch11_hear_me ch11_silas_lantern ch12_the_door ch12_the_gap ch12_before_you end_no_light ep_the_hole ep_the_cup ch2_12_bounds funeral his_chin the_will wake wake_end drive_in last_lamp hoe_seed_water road_home ch2_10a_garage ch2_10b_feed ch2_10c_forge ch2_10d_kitchen ch2_10e_nine ch2_10f_lamps ch2_10g_dock ch2_11_supper ch3_14_keeping ch3_15_face/2',
  hush:'ch4_17_board ch4_20_bell ch5_the_book ch6_tin ch7_page_seven ch8_gift_ribbon ch9_29_letters ch9_manifest ch10_voices ch11_last_line ch11_the_night_before ep_only_dark ch3_15_face ch2_13_back_door',
  dread:'ch4_dream ch5_gate ch6_23_spire ch7_26_covenant ch7_crows ch8_27_the_nine ch9_28_berth ch9_30_halt ch9_31_ring ch9_stroud ch10_32_post ch11_gray_posts ch11_35_church end_rook_gate ch12_36_ring end_taken_scene end_burning_scene',
  wrong:'ch4_dance_open ch9_roll_1 end_keeper_scene end_last_train_scene after_harvest',
  valley:'ch3_weigh_keeper ch2_hollis_done ch2_hollis_knock ch2_car1_go ch2_car1_back ch2_ezra_done ch2_tuck_bowl ch2_ezra_knock ch2_rattle ch2_gideon_done ch2_ida_knock ch2_cait_late ch2_silas_wall ch2_silas_done ch2_prints_ask ch2_prints_stick ch2_board ch2_june_letter ch2_nell_measure ch2_nell_done ch2_word ch2_supper_plate ch2_market_open ch3_button ch3_press ch3_dark_porches ch3_groceries ch3_pages ch3_iris_ask ch3_iris_done ch3_nell_ask ch3_nell_kitchen_done ch3_maud_rock ch3_car2_go ch3_car2_back ch3_sprinkler ch3_knife ch3_whistle ch3_weigh_open ch3_weigh_win ch3_photo ch4_ship_done ch4_brass ch4_land ch4_marble ch4_glasses ch4_fair_open ch4_agnes_room ch4_car3 ch5_nell_page ch5_truck ch5_bridge_1 ch5_bridge_pie ch5_bridge_3 ch5_order ch5_agnes_sits ch5_hob ch5_moss ch5_ada ch5_brew_1 ch5_press_1 ch5_type ch5_lyle_1 ch5_moss_rabbits ch5_boardwalk_1 ch5_moss_dawn ch5_tag_everett ch5_pencil ch5_21_welcome ch5_tess_voice ch5_cough ch5_tower ch5_tower_after ch5_22_register ch5_lanterns ch5_quinn_ticket ch5_ada_page ch5_shoe_bag ch5_sixty_nine ch5_not_asking ch6_nan_asks ch6_splice ch6_supper ch6_mat ch6_otto_buoy ch6_corwin ch6_float ch6_corer ch6_otto_tells ch6_glass_pour ch6_row ch6_towel ch6_twelve ch7_maud_page ch7_wedges ch7_silas_digs ch7_potatoes ch7_hearth ch7_bob ch7_cowbell ch7_25_plateau ch7_pick ch7_asked_once ch8_the_other_list ch8_and_bearer ch8_the_bag ch8_the_car ch8_the_drawer ch8_the_gate ch8_red_glass ch8_ribbon_home ch8_every_evening ch8_the_drive ch9_roll_2 ch9_roll_3 ch9_roll_4 ch9_porter ch9_gedge ch9_pie ch9_jean ch9_hester ch9_trolley ch9_lyman ch9_horace ch9_move_three ch9_dunn_wakes ch10_sack ch10_ezra ch10_crate ch10_hale_gate ch10_ada ch10_ida_lyman ch10_rhyme ch10_counter ch10_33_first_light ch11_board ch11_ida_chairs ch11_agnes_page ch11_red_pane ch12_the_first_page end_hollis_can end_dunn_lane ch12_37_first ch12_37_abel ch12_37_otto ch12_37_dunn ch12_37_nell ch12_37_nan ch12_37_orla ch12_37_maud ch12_37_ezra ch12_37_cora ch12_37_strangers ch12_37_twelve ch12_37_ruth ch12_37_elias ch12_last_voice ch12_38_hollow ch12_37_dawn ch12_tea ep_her_letters ep_first_bag ep_points ep_the_map ep_the_sign ep_fallow_bridge ep_39_page ep_39_train ep_39_everybody ep_40_letter'};
for(const c in MUS3_SAYS)for(const i of MUS3_SAYS[c].split(' '))MUS3_SCENE[i]=c;
const mus3Scene=id=>MUS3_SCENE[id]||MUS3_SCENE[String(id).split('/')[0]]||'';
if(MUS3.on){
  // how loud, how long (seconds, without the half second at either end of the chase, which goes round); how long it is quiet afterwards
  const N={morning:{v:.34,q:[45,85]},town:{v:.30,q:[40,75]},evening:{v:.36,q:[40,75]},rain:{v:.40,q:[25,60]},night:{v:.42,q:[70,140]},chase:{v:.5,loop:51.2},
      dread:{v:.5,q:[14,30]},hush:{v:3,q:[6,12]},wrong:{v:.5,q:[200,300]},sting:{v:.62,q:[30,40]}},SOFT={dread:1,hush:1,wrong:1,sting:1,'':1},
    CUE={valley:'morning',supper:'evening',dread:'dread',hush:'hush',wrong:'wrong',harvest:'town'},buf={};let busy=false;
  const load=n=>buf[n]||(buf[n]=fetch('spr/v3/audio/'+n+'.json?b='+BUILD_ID).then(r=>{if(!r.ok)throw new Error(r.status);return r.json();}).then(o=>{const s=atob(o.mp3),a=new Uint8Array(s.length);for(let k=0;k<s.length;k++)a[k]=s.charCodeAt(k);return a.buffer;})
    .catch(e=>{delete buf[n];MUS3.gone[n]=(MUS3.gone[n]||0)+1;console.warn('no music: '+n);return null;}));
  const open=b=>{const O=window.OfflineAudioContext||window.webkitOfflineAudioContext,a=b.slice(0);try{const c=new O(2,1,24000);return new Promise((y,n)=>{const p=c.decodeAudioData(a,y,n);if(p&&p.catch)p.catch(n);});}catch(e){return A.ctx.decodeAudioData(b.slice(0));}};
  const stop=T=>{const o=MUS3.o;MUS3.o=null;MUS3.now='';if(!o||o.c!==A.ctx)return;try{const t=o.c.currentTime;o.g.gain.cancelScheduledValues(t);o.g.gain.setValueAtTime(o.g.gain.value,t);o.g.gain.linearRampToValueAtTime(0,t+T);o.s.onended=()=>{try{o.g.disconnect();o.f.disconnect();}catch(e){}};o.s.stop(t+T+.05);}catch(e){}};
  const start=n=>{if(busy||!A.ok||!A.ctx||A.ctx.state!=='running'||(MUS3.gone[n]||0)>2)return;busy=true;const c=A.ctx;
    load(n).then(b=>b&&A.ctx===c&&MUS3.want===n?open(b):null).then(b=>{busy=false;if(!b||A.ctx!==c||MUS3.want!==n)return;const s=c.createBufferSource(),f=c.createBiquadFilter(),g=c.createGain(),k=N[n],t=c.currentTime;s.buffer=b;
      if(k.loop){s.loop=true;s.loopStart=.5;s.loopEnd=.5+k.loop;}f.type='lowpass';f.frequency.value=S.room?1100:9000;f.Q.value=.3;g.gain.value=0;s.connect(f);f.connect(g);let bus=A.master;try{aud7Build();if(A.b7Music&&A.b7Music.context===c)bus=A.b7Music;}catch(e){}g.connect(bus);s.start(0,k.loop?.5:0);
      const o={s,f,g,c,n,t,v:0,len:b.duration};s.onended=()=>{if(MUS3.o===o){MUS3.o=null;MUS3.now='';MUS3.rest=performance.now()+1000*(k.q?k.q[0]+Math.random()*(k.q[1]-k.q[0]):0);}try{g.disconnect();f.disconnect();}catch(e){}};
      MUS3.o=o;MUS3.now=n;MUS3.log.push(n);if(MUS3.log.length>40)MUS3.log.shift();}).catch(e=>{busy=false;MUS3.err++;});};
  const town=()=>{const x=P.x,z=P.z,k=MUS3.want==='town'?3:0;return x>78-k&&x<170+k&&z>-6-k&&z<62+k;};   // (three paces past the edge before it turns over)
  // close behind you, and coming: from then until it has let go of you for four seconds
  let hot=0;const danger=()=>{const W=typeof KP3!=='undefined'?KP3.w:null,t=performance.now();if(W&&!S.room&&(W.mode==='come'&&(W.dan>.25||(W.press>.35&&Math.hypot(P.x-W.x,P.z-W.z)<5.5))))hot=t+4000;return S.mode==='play'&&t<hot;};
  // what something wrong asks for (mind3.js, and the scenes that are played in the talk box): while it lasts nothing else is chosen, but the chase
  const mood=()=>{if(MUS3.mood&&performance.now()>MUS3.moodT)MUS3.mood='';return MUS3.mood;};
  // it is about, not yet close: the crickets have gone, or it looks in at the window
  let cold=0;const close=()=>{const W=typeof KP3!=='undefined'?KP3.w:null,t=performance.now();if(W&&!S.room&&W.mode==='come'&&typeof HZ4!=='undefined'&&HZ4.quiet>.6)cold=t+9000;return S.mode==='play'&&t<cold;};
  function pick(){if(document.hidden||S.mode==='title')return '';if(typeof CUT3!=='undefined'&&CUT3.cur)return MUS3.cue||'';MUS3.cue=null;const M=mood();if(S.mode!=='play'&&S.mode!=='talk'&&S.mode!=='scare')return S.mode==='sleep'?'':MUS3.want;
    if(S.mode==='scare')return '';for(const e of ['title','creator']){const d=$(e);if(d&&!d.hidden&&d.getClientRects().length)return '';}
    if(danger())return 'chase';if(M)return M==='still'?'':M==='valley'?MUS3.want:M;if(close())return 'dread';if(isNight())return 'night';if(typeof raining==='function'&&raining())return 'rain';if(S.hour>=16.5||S.hour<5)return 'evening';return (S.room?MUS3.want==='town':town())||(S.room&&S.room!=='cabin'&&!MUS3.want)?'town':'morning';}
  let next='',at=0;
  MUS3.tick=()=>{const t=performance.now();if(MUS3.o&&MUS3.o.c!==A.ctx){MUS3.o=null;MUS3.now='';}
    const w=pick();if(w!==next){next=w;at=t;}
    if(w!==MUS3.want&&t-at>(w==='chase'||!w||MUS3.want==='chase'||SOFT[w]||SOFT[MUS3.want]||(typeof CUT3!=='undefined'&&CUT3.cur)?150:2500)){const was=MUS3.want;MUS3.want=w;if(MUS3.o&&MUS3.now!==w)stop(w==='chase'?.6:was==='chase'?3:w==='sting'||MUS3.mood==='still'?1.1:SOFT[w]?2.2:4);MUS3.rest=w==='chase'||was===''||SOFT[w]?0:t+(was==='chase'?6000:1200);}
    if(!A.ok||!A.ctx)return;if(MUS3.want&&!MUS3.o&&t>MUS3.rest)start(MUS3.want);
    const o=MUS3.o;if(!o)return;const bag=$('bag'),low=(bag&&!bag.hidden)||(S.paused&&!(typeof CUT3!=='undefined'&&CUT3.cur)),v=N[o.n].v*(S.room&&o.n!=='chase'?.62:1)*(low?.5:1)*(typeof TK3!=='undefined'&&TK3.on?.7:1),c=o.c.currentTime;
    if(v!==o.v){o.g.gain.setTargetAtTime(v,c,o.v?.5:(o.n==='chase'?.25:.8));o.v=v;}const F=S.room?1100:9000;if(F!==o.F){if(o.F)o.f.frequency.setTargetAtTime(F,c,.35);o.F=F;}};
  setInterval(()=>{try{MUS3.tick();}catch(e){if(!MUS3.err++)console.error('music',e);}},200);
  // the scenes' cues: a piece of the soundtrack where there is one; false: the scene keeps its own sound (wind, the organ, the train)
  // (a step without a name: what the table has for the scene; a murmuring room is the scene's own)
  window.mus3Play=n=>{const C=typeof CUT3!=='undefined'?CUT3.cur:null;if(!n&&C&&!C.mus)n=mus3Scene(C.id);MUS3.cue=CUE[n]||null;return !!MUS3.cue;};
  // mus3Mood(cue,seconds): 'still', 'hush', 'dread', 'wrong'; mus3Mood('') lets go. mus3Sting(): true if there was one left
  window.mus3Mood=(n,T)=>{MUS3.mood=n||'';MUS3.moodT=n?performance.now()+1000*(T||8):0;};
  window.mus3Sting=()=>{const m=v3S().mind||(v3S().mind={v:1,done:{}});if((m.sting||0)>=3)return false;m.sting=(m.sting||0)+1;mus3Mood('sting',7.5);return true;};
  // a scene of the chapters that is played in the talk box has its cue for as long as it lasts
  if(typeof cp3Play==='function'){const _p=cp3Play;cp3Play=function(ref,done){const c=typeof ref==='string'&&!(typeof CUT3!=='undefined'&&CUT3.scenes[ref])?mus3Scene(ref):'';if(!c||c==='valley')return _p.apply(this,arguments);mus3Mood(c,600);return _p.call(this,ref,function(){mus3Mood(c,2);return done&&done.apply(this,arguments);});};}
  // while it is still, so is the air: no crickets, and the wind lies down
  {const _c=SFX.cricket;if(_c)SFX.cricket=function(){if(mood()==='still'||MUS3.mood==='hush')return;return _c.apply(this,arguments);};}
  {const _u=update;update=function(){const r=_u.apply(this,arguments),q=mood()==='still'||MUS3.mood==='hush'||MUS3.mood==='sting';if(q&&A.ok&&A.wind){try{const t=A.ctx.currentTime;A.wind.gain.setTargetAtTime(.0001,t,.25);if(A.drone)A.drone.gain.setTargetAtTime(.0001,t,.25);}catch(e){}}MUS3.air=q?0:1;return r;};}
  // the notes made up as the game goes along, by day and by night, are still
  {const _n=SFX.note;SFX.note=function(f,v,night){if(typeof night==='boolean'&&S.mode==='play'&&!(typeof CUT3!=='undefined'&&CUT3.cur))return;return _n.apply(this,arguments);};}
}
