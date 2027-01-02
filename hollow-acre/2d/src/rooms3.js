/* ================= the rooms drawn again at the new valley's own size, behind ?v3=1 (docs/V3_BUILD.md; the owner's decision 102): one
   entry a room, and the few lines that hang them. Today's game keeps its rooms.
   The pictures are spr/v3/*.png, drawn by tools/art2x/reset (rest_f.py is the pattern: its room() draws the shell, its PLACE says what
   stands where, rest.py checks that everything can be walked to). 32 px a pace; (0,0) is the floor's far left corner.
   RM3   room: {
     shell   [picture, w, h, side, top]: the walls and the floor in one picture; the floor's corner is at (side, top) in it. <picture>_n.png
             is the same by night and is laid over it as the dark comes
     size    [paces across, paces deep, the way out's x]
     windows [[x,0],...] in the far wall, for the light that falls in
     art     picture: [w,h,foot x,foot y]. The foot is the px that stands on the floor; every other px that touches it is in spr/v3/touch.json
     furn    [picture, x, z, what's solid round its foot in paces | null, 'flat' when it lies on the floor]
     looks   {n:[x,z]}: where the room's nth line is read now (the words themselves are words3.js's)
     lights  {picture:[strength,px over its foot]}: a stove, a lamp, a candle that lights the room by night (interior.js's ROOM_LIGHTS)
     glow    [[x,z,px over it,how far,[r,g,b],strength],...]: every light in here after dark; with it, none of the old room's are lit
     move    [[x,z,to x,to z],...]: what's read or used at the first spot is read at the second now
     folk    {browse:[[x,z],...], spots:{who:[x,z]}}: where customers stop, and where the keepers stand
     when    [[picture,the other picture,is it?],...]: a thing that looks different while something is so
     as      {piece:'in_altar',...}: what the story's lines call it (story3.js st3Obj)
     seat    {piece:1 | {f:'S',at:[..],dz,lift}}: a seat (seat.js's SEATS); 1 is a pew you can sit in, three to a pew, facing the altar
     walls   [[x,z,to x,to z],...]: a wall inside the room, cut low, that you can't walk through
     gone    [[x,z],...]: touches of the old room whose thing isn't there any more
     home    {who:[x,z],...}: where the people who live here stand when they're in; with it the old bedroom behind the house is shut, they're never in it
     name    what's said as you come in
     shut    rooms nobody can get into from here any more }
   rm3Set(room,entry)  hangs one entry: once for a room that never changes, again before a room is built anew in another state ================= */
const RM3={
 rg_dorm:{shell:['room_greyfield',472,368,12,100],size:[14,8,7],windows:[[3.3,0]],
  art:{
    rest_linen:[80,104,40,98],rest_counter:[100,40,50,36],rest_bed:[34,84,17,79],rest_bed_boots:[34,84,17,79],
    rest_supper:[164,72,82,66],rest_chairs_far:[164,44,82,40],rest_chairs_near:[164,44,82,40],rest_chair_out:[40,48,20,43],
    rest_bench:[72,38,36,34],rest_halltable:[36,38,18,34],rest_halltable_wedge:[36,38,18,34]},
  furn:[
    ['rest_linen',1.4,.15,[-1.12,-.44,1.12,0]],['rest_counter',10.41,.25,[-1.44,-.38,1.44,0]],['rest_bench',5,1.05,[-1,-.38,1,0]],
    ['rest_bench',5,2.35,[-1,-.38,1,0]],['rest_chairs_far',3,4.55,[-2,-.44,2,0]],['rest_supper',3,5.95,[-2.31,-1.25,2.31,0]],
    ['rest_chairs_near',3,6.6,[-2,-.44,2,0]],['rest_chair_out',4.3,7.25,[-.41,-.38,.41,0]],['rest_halltable',5.62,7.72,[-.44,-.38,.44,0]],
    ['rest_bed',8.38,3.95,[-.47,-2.12,.47,0]],['rest_bed',9.38,3.95,[-.47,-2.12,.47,0]],['rest_bed',10.38,3.95,[-.47,-2.12,.47,0]],
    ['rest_bed',11.38,3.95,[-.47,-2.12,.47,0]],['rest_bed',12.38,3.95,[-.47,-2.12,.47,0]],['rest_bed',13.38,3.95,[-.47,-2.12,.47,0]],
    ['rest_bed',8.38,7.1,[-.47,-2.12,.47,0]],['rest_bed',9.38,7.1,[-.47,-2.12,.47,0]],['rest_bed_boots',10.38,7.1,[-.47,-2.12,.47,0]],
    ['rest_bed',11.38,7.1,[-.47,-2.12,.47,0]],['rest_bed',12.38,7.1,[-.47,-2.12,.47,0]],['rest_bed',13.38,7.1,[-.47,-2.12,.47,0]]],
  looks:{0:[11.4,4.3],1:[7.6,.75]},shut:['w79_matron']},
 // Coyle's: rooms.py store prints this entry down to its furniture
 store:{shell:['room_coyle',600,464,12,100],size:[18,11,9],windows:[[6.8,0],[10.7,0]],
  art:{coyle_drygoods:[112,104,56,98],coyle_cloth:[74,104,37,98],coyle_backbar:[122,104,61,98],coyle_counter:[112,66,56,60],coyle_shelves:[112,72,56,66],coyle_crate:[23,17,11,15],
    coyle_shelves_lamps:[112,72,56,66],coyle_shelves_wake:[112,72,56,66],coyle_produce:[104,74,52,68],coyle_stove:[48,136,24,130],coyle_stove_n:[48,136,24,130],
    coyle_checkers:[92,50,46,44],coyle_board:[84,74,42,68],coyle_tools:[52,88,26,82],coyle_barrels:[98,54,49,48],coyle_sacks:[62,56,31,50],coyle_cat:[40,26,20,20],
    coyle_mat:[78,30,39,26],coyle_seeds:[44,78,22,72],coyle_display:[124,48,62,43],coyle_display_gifts:[124,48,62,43],coyle_table:[66,50,33,44]},
  furn:[['coyle_stove',.95,1,[-.6,-.5,.6,0]],['coyle_drygoods',3.95,.62,[-1.6,-.4,1.6,0]],['coyle_cloth',8.6,.62,[-1.02,-.4,1.02,0]],
    ['coyle_backbar',13.95,.62,[-1.8,-.4,1.8,0]],['coyle_counter',14,3.3,[-1.6,-.6,1.6,0]],['coyle_checkers',1.6,3.2,[-1.3,-.4,1.3,0]],
    ['coyle_shelves',3.1,5.6,[-1.56,-.5,1.56,0]],['coyle_crate',1.79,5.74,[-.33,-.22,.33,0]],['coyle_shelves_lamps',3.1,7.75,[-1.56,-.5,1.56,0]],['coyle_produce',7.35,5.9,[-1.5,-.6,1.5,0]],
    ['coyle_seeds',5.6,4.2,[-.4,-.3,.4,0]],['coyle_barrels',16.45,6.95,[-1.4,-.45,1.4,0]],['coyle_tools',17.1,4.5,[-.46,-.4,.46,0]],['coyle_sacks',16.95,9.4,[-.86,-.4,.86,0]],
    ['coyle_cat',.72,5.35,null],['coyle_table',11.6,6.05,[-.8,-.5,.8,0]],['coyle_board',11,9,[-1.2,-.2,1.2,0]],['coyle_mat',9,10.75,null,'flat'],
    ['coyle_display',3.6,10.95,[-1.85,-.4,1.85,0]],['coyle_display_gifts',14.4,10.95,[-1.85,-.4,1.85,0]]],
  glow:[[2.02,-1.85,0,190,[255,200,116],.62],[9.86,-1.85,0,230,[255,200,116],.7],[16.1,-1.85,0,200,[255,200,116],.66],[.95,1,14,100,[255,140,60],.75],[9,6.5,0,260,[255,190,120],.26]],
  move:[[2.6,10.9,1.6,3.75],[16.9,7.6,.72,5.9],[16.9,.4,5.86,.4]],shut:['priv_store'],
  folk:{browse:[[3.95,1.3],[8.6,1.3],[5.6,4.9],[7.35,6.7],[4.2,6.4],[11.6,6.8],[16.3,7.65],[9.6,1.5]],spots:{pip:[15.15,2.6]}},
  when:[['coyle_shelves_lamps','coyle_shelves_wake',()=>typeof st3Has==='function'&&st3Has()&&(st3Is('funeral')||st3Is('wake')||S.v3.story.beat==='lane')]]},
 // the church
 church:{shell:['room_church',344,496,12,100],size:[10,12,5],windows:[[5,0]],
  art:{church_window:[80,86,40,82],church_window_n:[80,86,40,82],church_window_plain:[80,86,40,82],church_window_plain_n:[80,86,40,82],church_altar:[88,66,44,60],
    church_altar_n:[88,66,44,60],church_rail:[56,40,28,34],church_rail2:[56,40,28,34],church_stand:[38,78,19,73],church_stand_n:[38,78,19,73],church_organ:[88,104,44,98],
    church_bench:[48,30,24,25],church_pulpit:[56,76,28,70],church_pew:[110,56,55,50],church_pew2:[110,56,55,50],church_pew3:[110,56,55,50],church_pew4:[110,56,55,50],
    church_lantern:[22,74,12,70],church_lantern_n:[22,74,12,70],church_lantern2:[22,74,9,70],church_lantern2_n:[22,74,9,70],church_harvest:[62,60,31,54],
    church_font:[44,56,22,50],church_table:[66,54,33,48]},
  furn:[['church_window',5,-.5,null,'deco'],['church_altar',5,1.2,[-1.2,-.6,1.2,0]],['church_rail',3.72,1.92,[-.7,-.26,.7,0]],['church_rail2',6.28,1.92,[-.7,-.26,.7,0]],
    ['church_stand',3.36,.95,[-.3,-.25,.3,0]],['church_stand',6.64,.95,[-.3,-.25,.3,0]],['church_organ',1.62,.72,[-1.24,-.6,1.24,0]],['church_bench',1.62,1.74,[-.6,-.26,.6,0]],
    ['church_pulpit',7.75,1.75,[-.7,-.45,.7,0]],['church_harvest',2.6,2.75,[-.8,-.4,.8,0]],['church_pew',2.6,4.3,[-1.55,-.42,1.55,0]],
    ['church_pew2',7.4,4.3,[-1.55,-.42,1.55,0]],['church_pew3',2.6,6.1,[-1.55,-.42,1.55,0]],['church_pew4',7.4,6.1,[-1.55,-.42,1.55,0]],
    ['church_pew2',2.6,7.9,[-1.55,-.42,1.55,0]],['church_pew3',7.4,7.9,[-1.55,-.42,1.55,0]],['church_pew4',2.6,9.7,[-1.55,-.42,1.55,0]],
    ['church_pew',7.4,9.7,[-1.55,-.42,1.55,0]],['church_lantern',4.3,4.46,[-.1,-.12,.1,0]],['church_lantern2',5.7,4.46,[-.1,-.12,.1,0]],
    ['church_lantern',4.3,8.06,[-.1,-.12,.1,0]],['church_lantern2',5.7,8.06,[-.1,-.12,.1,0]],['church_table',1.35,11.35,[-.9,-.5,.9,0]],['church_font',8.75,11.3,[-.5,-.4,.5,0]]],
  glow:[[3.36,0.95,58,170,[255,190,104],0.62],[6.64,0.95,58,170,[255,190,104],0.62],[5,1.2,40,120,[255,206,130],0.4],[4,4.46,50,130,[255,194,110],0.55],[4,8.06,50,130,[255,194,110],0.55],[6,4.46,50,130,[255,194,110],0.55],[6,8.06,50,130,[255,194,110],0.55]],
  as:{church_altar:'in_altar'},seat:{church_pew:1,church_pew2:1,church_pew3:1,church_pew4:1},
  folk:{browse:[[2.6,3.5],[7.4,3.5],[2.6,5.3],[7.4,5.3],[2.6,7.1],[7.4,7.1],[1.7,3.5],[8.3,3.5],[1.7,5.3],[8.3,5.3],[3.5,3.5],[6.5,3.5]],spots:{hale:[5,2.3]}},
  // the red pane Hale took out for the halt's lamp; he leaves it plain
  when:[['church_window','church_window_plain',()=>typeof cp3S==='function'&&!!cp3S().done.ch8_red_glass]]},
 //<rooms.py install> what stands between these two lines is written by tools/art2x/reset/rooms.py from the rooms' own drawing files
 home_agnes:{shell:['room_agnes',408,336,12,100],size:[12,7,4],windows:[[2.5,0],[7.6,0]],
  art:{ag_stove:[56,128,28,122],ag_stove_n:[56,128,28,122],ag_sink:[66,60,33,54],ag_dresser:[70,104,35,98],ag_table:[68,60,34,54],ag_table_n:[72,64,36,56],ag_chair:[34,54,17,48],ag_chair_high:[34,54,17,48],ag_mat:[60,28,30,24],ag_bench:[76,60,38,54],ag_settle:[92,68,46,60],ag_armchair:[64,66,28,60],ag_bigrug:[132,70,66,66],ag_radio:[54,74,27,68],ag_fern:[46,66,23,60],ag_bed:[56,98,28,90],ag_shelf:[58,84,29,78],ag_coat:[30,52,15,60],ag_rug:[86,46,43,42],ag_curtain:[56,60,28,88],ag_pole:[56,60,28,88],ag_curtain_clean:[56,60,28,88],ag_doorway:[62,80,31,76]},
  furn:[['ag_stove',.95,.95,[-.75,-.5,.75,0]],['ag_sink',2.55,.62,[-.85,-.4,.85,0]],['ag_dresser',4.42,.62,[-1,-.4,1,0]],['ag_table',2.35,4,[-.9,-.6,.9,0]],['ag_chair',.92,4.02,[-.32,-.25,.32,0]],['ag_chair_high',3.78,4.02,[-.32,-.25,.32,0]],['ag_mat',4,6.8,null,'flat'],['ag_bench',1.25,6.6,[-1.05,-.45,1.05,0]],['ag_curtain',7.6,-.45,null,'flat'],['ag_coat',9.98,-.45,null,'flat'],['ag_shelf',9,.62,[-.78,-.4,.78,0]],['ag_rug',8.3,2.75,null,'flat'],['ag_bed',11.05,2.85,[-.7,-2.2,.7,0]],['ag_doorway',6.66,3.9,null,'deco'],['ag_settle',9.2,4.42,[-1.25,-.5,1.25,0]],['ag_bigrug',8.8,6.45,null,'flat'],['ag_armchair',8,6.36,[-.75,-.5,.95,-.1]],['ag_radio',11.2,4.7,[-.72,-.4,.72,0]],['ag_fern',11.35,6.6,[-.35,-.3,.35,0]]],
  walls:[[5.44,0,5.8,3.75],[5.44,3.4,6.14,3.9],[7.18,3.4,12,3.9],[5.44,5.9,5.8,7]],
  glow:[[.95,.95,24,110,[255,150,70],.6],[2.3,-1.3,0,100,[255,206,124],.55],[2.35,4,46,170,[255,206,134],.62],[8.6,5.4,20,190,[255,190,120],.34]],
  home:{agnes:[4.75,4.6]},gone:[[2.3,3.35]],seat:{ag_chair:{f:'E',dx:.04},ag_armchair:{f:'S',lift:2},ag_settle:{f:'S',at:[.1],lift:1}},
  when:[['ag_curtain','ag_pole',()=>typeof cp3S==='function'&&!!cp3S().q&&!!cp3S().q.ch4_agnes_hooks&&cp3S().q.ch4_agnes_hooks.i===3],
    ['ag_curtain','ag_curtain_clean',()=>typeof cp3S==='function'&&!!cp3S().done.ch4_agnes_hooks]]},
 home_june:{shell:['room_post',408,336,12,100],size:[12,7,4],windows:[[2.05,0]],
  art:{po_pigeon:[100,100,50,94],po_counter:[196,100,98,92],po_grille:[196,100,98,92],po_dead:[50,66,25,61],po_desk:[70,56,35,49],po_stove:[40,130,20,124],po_stove_n:[40,130,20,124],po_cage:[40,96,20,90],po_cage_n:[40,96,20,90],po_bike:[80,62,40,56],po_sacks:[62,52,31,46],po_parcels:[70,62,35,56],po_postbox:[38,72,19,66],po_runner:[54,84,27,81]},
  furn:[['po_stove',.6,.85,[-.5,-.5,.5,0]],['po_desk',2.12,.95,[-.95,-.45,.95,0]],['po_pigeon',6.1,.62,[-1.45,-.4,1.45,0]],['po_dead',11.1,1.85,[-.68,-.4,.68,0]],['po_counter',8.35,4,[-2.92,-.55,2.92,0]],['po_grille',8.35,4.01,null,'deco'],['po_cage',11.55,5.15,[-.3,-.25,.3,0]],['po_postbox',2.55,6.6,[-.46,-.4,.46,0]],['po_runner',4,6.85,null,'flat'],['po_bike',1.35,4.6,[-1.15,-.25,1.15,0]],['po_sacks',7.1,6.55,[-.9,-.45,.9,0]],['po_parcels',9.9,6.6,[-1.02,-.5,1.02,0]]],
  walls:[[8.14,0,12,1.2]],
  glow:[[.6,.85,16,100,[255,150,70],.6],[4.45,-1.75,0,170,[255,206,130],.6],[11.6,-.55,0,150,[255,206,130],.55],[10.65,3.9,56,130,[240,230,150],.55]],
  as:{po_desk:'in_table'},home:{june:[2.3,1.5]},gone:[[2.5,3.73]]},
 garage:{shell:['room_garage',504,400,12,100],size:[15,9,7.5],windows:[[4.2,0],[9.6,0]],
  art:{ga_bench:[108,92,56,84],ga_oilrack:[54,88,27,80],ga_chest:[52,62,26,54],ga_drum:[34,50,17,45],ga_till:[66,70,33,62],ga_compressor:[64,60,31,52],ga_stove:[52,124,24,116],ga_stove_n:[52,124,24,116],ga_cruiser:[146,120,73,112],ga_cruiser_n:[146,120,73,112],ga_broom:[28,78,15,72],tyres:[58,46,28,41]},
  furn:[['ga_oilrack',.95,.78,[-.7,-.4,.7,0]],['ga_compressor',2.65,.92,[-.86,-.42,.9,0]],['ga_bench',6.6,1.05,[-1.5,-.5,1.5,0]],['ga_chest',8.98,1,[-.64,-.4,.64,0]],['ga_till',10.72,1.02,[-.92,-.5,.92,0]],['ga_stove',12.28,.95,[-.62,-.5,.62,0]],['ga_cruiser',3.95,5,[-2.05,-1.3,2.05,0]],['ga_drum',.85,6.6,[-.42,-.35,.42,0]],['tyres',1.25,8.2,[-.82,-.45,.86,0]],['ga_broom',14.55,.4,null,'deco']],
  glow:[[8.2,-1.6,0,150,[255,224,160],.62],[2.75,5,40,92,[255,226,160],.6],[10.65,-2.2,0,150,[255,226,170],.55],[12.2,.95,24,96,[255,146,70],.6],[10.6,6.2,0,230,[226,204,172],.26]]},
 shop_forge:{shell:['room_forge',504,400,12,100],size:[15,9,7.5],windows:[[5.35,0],[9.75,0]],
  art:{fo_hearth:[138,142,74,133],fo_hearth_n:[138,142,74,133],fo_hearth_cold:[138,142,74,133],fo_hearth_b0:[138,142,74,133],fo_hearth_b1:[138,142,74,133],fo_hearth_b2:[138,142,74,133],fo_anvil:[54,48,27,43],fo_counter:[112,72,56,64],fo_counter_n:[112,72,56,64],fo_tub:[102,56,40,49],fo_bench:[92,58,40,50],fo_vane:[58,86,28,78],fo_leather:[96,76,47,68],coal:[78,54,39,48],grindstone:[60,62,29,56],cartwheel:[60,62,28,57],firewood:[62,40,31,36],barrel:[34,40,17,36]},
  furn:[['fo_hearth',2.2,1.3,[-2.12,-.7,1.3,0]],['fo_tub',4.5,3.1,[-.95,-.4,1.72,0]],['fo_anvil',3,3.9,[-.5,-.35,.5,0]],['fo_bench',6.6,1.2,[-1.2,-.5,1.18,0]],['grindstone',11.3,1.35,[-.78,-.45,.75,0]],['fo_counter',10.4,4.6,[-1.62,-.6,1.62,0]],['fo_leather',13.5,5.8,[-1.35,-.5,1.3,0]],['fo_vane',12.75,8.3,[-.55,-.4,.55,0]],['coal',1.32,5.95,[-1.15,-.5,1.15,0]],['firewood',1.12,7.7,[-.92,-.4,.92,0]],['cartwheel',4.35,8.35,[-.8,-.3,.9,0]],['barrel',14.45,1.25,[-.45,-.4,.45,0]]],
  glow:[[2.45,1.3,48,230,[255,150,72],.95],[11.6,4.6,50,130,[255,206,130],.6],[7.5,5.4,0,260,[220,160,116],.22]],
  as:{fo_hearth:'in_forgehearth',fo_tub:'in_quench'}},
 school:{shell:['room_school',440,336,12,100],size:[13,7,6.5],windows:[[3.5,0],[10.05,0]],
  art:{sc_desk1:[40,50,20,45],sc_desk1b:[40,50,20,45],sc_desk2:[46,58,23,51],sc_desk2b:[46,58,23,51],sc_desk3:[74,56,37,50],sc_desk3b:[74,56,37,50],sc_hers:[76,64,38,58],sc_globe:[38,62,19,57],sc_primers:[62,62,31,57],sc_nature:[80,62,40,55],sc_abacus:[56,66,28,59],sc_boots:[76,48,38,43],sc_stove:[62,134,31,126],sc_stove_n:[62,134,31,126]},
  furn:[['sc_stove',5,1,[-.88,-.62,.88,0]],['sc_boots',1.4,.7,[-1.06,-.4,1.06,0]],['sc_primers',12.05,.7,[-.88,-.4,.88,0]],['sc_hers',9.85,1.95,[-1.1,-.55,1.1,0]],['sc_globe',8.1,2.1,[-.4,-.35,.4,0]],['sc_desk1',2.95,4.2,[-.56,-.6,.56,.02]],['sc_desk2',4.65,4.2,[-.6,-.62,.6,.02]],['sc_desk3',9.1,4.2,[-1.05,-.6,1.05,.02]],['sc_desk3b',3.8,5.95,[-1.05,-.6,1.05,.02]],['sc_desk2b',8.3,6,[-.6,-.62,.6,.02]],['sc_desk1b',10,5.95,[-.56,-.6,.56,.02]],['sc_nature',1.25,3.1,[-1.12,-.5,1.12,0]],['sc_abacus',12.1,4,[-.74,-.35,.74,0]]],
  glow:[[1.35,-2.2,0,170,[255,226,170],.7],[12,-2.2,0,190,[255,226,170],.75],[5,1,34,96,[255,146,70],.6],[6.5,4.6,0,250,[224,190,150],.3]],
  folk:{browse:[[2.95,4.78],[4.65,4.78],[9.1,4.78],[3.8,6.42],[8.3,6.45],[10,6.42],[1.3,3.75],[12.05,1.4]],spots:{cora:[6.4,1.6]}},move:[[4.3,.6,7.45,.75]]},
 shop_feed:{shell:['room_feed',504,400,12,100],size:[15,9,7.5],windows:[[5.3,0]],
  art:{fe_bins:[128,82,64,74],fe_drawers:[100,112,50,105],fe_counter:[128,86,64,75],fe_counter_n:[128,86,64,75],fe_lamp:[28,46,14,40],fe_lamp_n:[28,46,14,40],fe_scale:[66,100,33,90],fe_saddle:[84,88,42,79],fe_chicks:[78,82,35,72],fe_chicks_n:[78,82,35,72],fe_eggs:[54,70,27,61],fe_roots:[86,58,43,50],fe_pails:[76,70,38,61],fe_truck:[70,90,35,80],fe_pallet:[108,76,54,65],fe_tools:[54,108,27,99],fe_ladder:[42,124,20,117],fe_blanket:[86,66,42,36],fe_blanket_f:[86,66,42,52],fe_bowl:[32,24,16,17],fe_sack:[48,56,24,48],bales:[70,50,34,44],barrel_apples:[32,38,15,35]},
  furn:[['bales',1.05,1.2,[-1,-.5,1.05,0]],['fe_ladder',2.66,.4,[-.45,-.25,.45,0]],['fe_bins',5.22,1,[-1.85,-.5,1.85,0]],['fe_drawers',11.2,.62,[-1.4,-.4,1.4,0]],['fe_scale',8.35,2.45,[-.85,-.45,.85,0]],['fe_saddle',13.7,2.95,[-1.05,-.4,1.05,0]],['fe_counter',11.4,4.4,[-1.8,-.6,1.8,0]],['fe_pails',1.2,3.15,[-1,-.4,.7,0]],['fe_chicks',4.1,4.6,[-.95,-.6,1.2,0]],['fe_eggs',6.35,4.6,[-.6,-.4,.6,0]],['fe_truck',1.2,5.75,[-.8,-.45,.8,0]],['fe_pallet',1.95,8.35,[-1.5,-.55,1.45,0]],['fe_tools',14.2,6.05,[-.55,-.4,.55,0]],['barrel_apples',14.45,7.2,[-.42,-.35,.42,0]],['fe_roots',13.45,8.55,[-1.2,-.5,1.2,0]],['bales',10.3,7.95,[-1,-.5,1.05,0]],['fe_blanket',6.2,7.22,null,'deco'],['fe_blanket_f',6.2,7.72,[-.98,-.7,.9,.02]],['fe_lamp',4.4,7.55,[-.28,-.25,.28,0]]],
  glow:[[3.85,-1.65,0,150,[255,206,124],.6],[14.5,-1.7,0,150,[255,206,124],.6],[4.27,4.6,40,105,[255,176,96],.75],[10.2,-.6,0,130,[255,206,130],.35],[12.85,4.4,14,235,[255,206,124],.74],[4.4,7.55,14,175,[255,206,124],.7],[7.6,6.4,0,330,[226,188,136],.3]],
  folk:{browse:[[6.6,3],[4.9,5.6],[14.2,4.2]],spots:{ezra:[11.4,3.4]}}},
 home_hale:{shell:['room_hale',536,368,12,100],size:[16,8,8],windows:[[4,0],[11.45,0]],
  art:{ha_chimney:[120,150,60,140],ha_chimney_n:[120,150,60,140],ha_dresser:[86,118,43,110],ha_sink:[70,78,35,70],ha_worktable:[118,78,59,68],ha_rack:[70,100,35,92],ha_rack_12:[70,100,35,92],ha_rack_11:[70,100,35,92],ha_supper:[130,92,65,81],ha_supper_n:[130,92,65,81],ha_chair_E:[40,58,20,51],ha_chair_W:[40,58,20,51],ha_chair_S:[40,58,20,51],ha_chair_N:[40,58,20,51],ha_harmonium:[96,92,48,82],ha_harmonium_n:[96,92,48,82],ha_bench:[56,46,28,39],ha_desk:[108,88,54,78],ha_desk_n:[108,88,54,78],ha_deskchair:[44,76,22,69],ha_books:[92,126,46,116],ha_kneeler:[48,66,24,59],ha_chess:[52,58,26,51],ha_armchair:[74,78,37,68],ha_nurse:[62,76,31,66],ha_knit:[40,38,20,29],ha_coats:[60,108,30,99],ha_flourbin:[50,66,25,57],ha_rug:[170,96,85,88],ha_ragmat:[80,34,40,29],ha_dough:[48,58,24,55],ha_dough2:[48,58,24,55],ha_plate:[60,60,30,57],ha_plate_loaf:[60,60,30,57],ha_plate_cloth:[60,60,30,57]},
  furn:[['ha_books',1.42,.62,[-1.25,-.4,1.25,0]],['ha_harmonium',4,.98,[-1.28,-.5,1.28,0]],['ha_bench',3.9,1.95,[-.7,-.22,.7,0]],['ha_kneeler',6.02,2.65,[-.62,-.4,.6,0]],['ha_dresser',9.2,.62,[-1.25,-.4,1.25,0]],['ha_sink',11.45,.85,[-.98,-.5,.98,0]],['ha_chimney',14.25,1,[-1.72,-.7,1.7,.05]],['ha_ragmat',9.18,7.28,null,'flat'],['ha_deskchair',2.3,3,[-.5,-.18,.5,0]],['ha_desk',2.3,3.85,[-1.45,-.55,1.45,0]],['ha_flourbin',8.45,2.75,[-.5,-.4,.5,0]],['ha_worktable',11.7,3.75,[-1.65,-.6,1.65,0]],['ha_rack',14.85,4.35,[-.98,-.4,.9,0]],['ha_rug',2.98,7.2,null,'flat'],['ha_armchair',1.35,6.35,[-.85,-.45,.85,0]],['ha_chess',3,6.25,[-.55,-.4,.55,0]],['ha_nurse',4.68,6.35,[-.62,-.4,.66,0]],['ha_knit',3.95,7.3,[-.45,-.3,.45,0]],['ha_coats',6.58,7.75,[-.5,-.35,.5,0]],['ha_chair_S',12.05,5.75,[-.45,-.25,.45,0]],['ha_chair_S',13.75,5.75,[-.45,-.25,.45,0]],['ha_supper',12.9,6.75,[-1.78,-.7,1.78,0]],['ha_chair_E',10.6,6.6,[-.42,-.25,.42,0]],['ha_chair_W',15.2,6.6,[-.42,-.25,.42,0]],['ha_chair_N',12.9,7.65,[-.45,-.2,.45,0]]],
  glow:[[3.4,3.85,62,150,[255,214,140],.7],[4,.98,62,120,[255,206,130],.66],[15.1,1,34,130,[255,142,66],.7],[12.5,6.75,60,175,[255,208,136],.72],[8.6,4.6,0,280,[226,176,130],.22]],
  home:{hale:[4.75,3.7],ida:[11.7,2.75]},as:{ha_worktable:'in_table',ha_harmonium:'in_piano'},
  seat:{ha_chair_E:{f:'E',dx:.04},ha_chair_W:{f:'W',dx:.04},ha_chair_S:{f:'S',lift:1},ha_chair_N:{f:'N',dz:.2},ha_armchair:{f:'E',dx:.12,lift:2},ha_nurse:{f:'W',dx:.1,lift:2},ha_bench:{f:'N',dz:-.06,lift:3},ha_deskchair:{f:'S',lift:10}}},
 home_harlow:{shell:['room_inn',568,432,12,100],size:[17,10,8.5],windows:[[1.3,0],[7.2,0]],
  art:{ln_hearth:[112,138,56,132],ln_hearth_n:[112,138,56,132],ln_hearthrug:[96,44,48,37],ln_counter:[120,76,60,68],ln_counter_n:[120,76,60,68],ln_rack:[72,88,36,82],ln_kegs:[78,70,39,62],ln_clock:[38,112,19,106],ln_bent_E:[32,52,16,47],ln_bent_W:[32,52,16,47],ln_ladder_E:[32,56,16,51],ln_ladder_W:[32,56,16,51],ln_ladder_N:[32,56,16,51],ln_bench:[108,32,54,26],ln_longtable:[140,74,70,68],ln_longtable_n:[140,74,70,68],ln_round:[66,60,33,54],ln_cards:[58,52,29,46],ln_wing:[60,68,30,62],ln_rocker:[58,66,29,58],ln_piano:[86,76,43,70],ln_stool:[30,34,15,29],ln_trunk:[60,58,30,52],ln_trunk_crock:[60,58,30,52],ln_plant:[56,86,28,79],ln_rug:[154,80,77,72]},
  furn:[['ln_hearth',4,1,[-1.7,-.7,1.7,.05]],['ln_clock',8.6,.55,[-.5,-.35,.5,0]],['ln_rack',10.15,.62,[-1.05,-.4,1.05,0]],['ln_kegs',13,.95,[-1.1,-.45,1.1,0]],['ln_counter',12.45,3,[-1.78,-.6,1.78,0]],['ln_hearthrug',3.9,2.35,null,'flat'],['ln_wing',1.55,2.75,[-.72,-.42,.72,0]],['ln_rocker',6.75,2.45,[-.7,-.4,.7,0]],['ln_round',3,5,[-.86,-.45,.86,0]],['ln_bent_E',1.62,4.95,[-.42,-.35,.42,0]],['ln_bent_W',4.38,4.95,[-.42,-.35,.42,0]],['ln_bench',5.4,6.93,[-1.65,-.32,1.65,0]],['ln_longtable',5.4,8.05,[-2.12,-.62,2.12,0]],['ln_bench',5.4,8.75,[-1.65,-.32,1.65,0]],['ln_trunk',1.1,7.5,[-.88,-.45,.88,0]],['ln_rug',11.7,8.3,null,'flat'],['ln_cards',11.7,7.2,[-.86,-.45,.86,0]],['ln_ladder_E',10.35,7.15,[-.42,-.35,.42,0]],['ln_ladder_W',13.05,7.15,[-.42,-.35,.42,0]],['ln_ladder_N',11.7,7.95,[-.42,-.35,.42,0]],['ln_piano',15.45,5.7,[-1.3,-.55,1.3,0]],['ln_stool',15.3,6.4,[-.32,-.25,.32,0]],['ln_plant',16.15,9.2,[-.45,-.35,.45,0]]],
  glow:[[4,1,22,190,[255,150,76],.9],[6.3,-2.2,0,130,[255,206,124],.6],[14.4,-2.2,0,130,[255,206,124],.6],[13.6,3,48,130,[255,206,130],.62],[5.3,8.05,48,150,[255,206,130],.66],[8.5,6,0,270,[226,170,120],.2]],
  as:{ln_trunk:'in_linentrunk',ln_hearth:'in_hearth'},folk:{browse:[[3,5.8],[7,6.2],[3.2,9.1],[7.7,9.1],[5.4,2.9]],spots:{tess:[12.4,2]}},
  when:[['ln_trunk','ln_trunk_crock',()=>typeof cp3Is==='function'&&cp3Is({step:['ch5_brew',2,4]})]]},
 shop_carp:{shell:['room_carp',504,400,12,100],size:[15,9,7.5],windows:[[4.4,0],[11.2,0]],
  art:{nh_bench:[128,88,64,80],nh_bench_bare:[128,88,64,80],nh_rack:[82,116,41,106],nh_stove:[56,136,28,128],nh_stove_n:[56,136,28,128],nh_lathe:[120,84,60,76],nh_counter:[128,92,64,83],nh_counter_n:[128,92,64,83],nh_horses:[128,70,64,60],nh_stages:[122,72,61,64],nh_cradle:[86,74,43,62],nh_rocker:[66,76,32,66],nh_table:[74,66,37,58],nh_chair_E:[42,62,21,54],nh_chair_W:[42,62,20,54],nh_drafting:[92,90,46,82],nh_drafting_n:[92,90,46,82],nh_lumber:[106,58,53,50],nh_chest:[78,74,39,66],nh_shutters:[74,88,37,80],nh_offcuts:[62,64,31,56]},
  furn:[['nh_rack',1.35,.5,[-1.2,-.4,1.2,0]],['nh_bench',4.4,1.65,[-1.85,-.5,1.8,0]],['nh_stove',7.95,.9,[-.8,-.45,.8,0]],['nh_lathe',10.6,1.3,[-1.68,-.45,1.66,0]],['nh_counter',11.4,4.6,[-1.85,-.6,1.85,0]],['nh_horses',5.7,3.8,[-1.5,-.4,1.6,0]],['nh_chest',1.35,3.1,[-1.1,-.5,1.1,0]],['nh_rocker',1.3,5.05,[-.6,-.4,.6,0]],['nh_cradle',3,6.85,[-1.05,-.45,1,0]],['nh_drafting',5.6,7.2,[-1.2,-.6,1.2,0]],['nh_lumber',1.85,8.65,[-1.55,-.5,1.5,0]],['nh_chair_E',11.4,6.85,[-.42,-.35,.42,0]],['nh_table',12.8,6.85,[-.95,-.55,.95,0]],['nh_chair_W',14.2,6.85,[-.42,-.35,.42,0]],['nh_stages',10.7,8.75,[-1.85,-.3,1.85,0]],['nh_offcuts',14.05,8.75,[-.85,-.45,.85,0]],['nh_shutters',13.85,3,[-.95,-.3,.95,0]]],
  glow:[[12.15,4.6,70,165,[255,214,140],.72],[6.3,7.2,68,135,[255,206,130],.7],[7.95,.9,34,150,[255,150,76],.72],[8.2,5,0,300,[222,184,140],.26]],
  folk:{browse:[[4.6,5],[13,7.8],[8.6,1.7]],spots:{nell:[11.4,3.6]}},
  seat:{nh_rocker:{f:'E',dx:.06,lift:4},nh_chair_E:{f:'E',dx:.04},nh_chair_W:{f:'W',dx:.04}}},
 shop_bait:{shell:['room_bait',408,368,12,100],size:[12,8,6],windows:[[3.05,0]],
  art:{ot_rods:[66,112,33,104],ot_tank:[112,84,56,76],ot_spools:[96,112,48,104],ot_stove:[58,134,29,126],ot_stove_n:[58,134,29,126],ot_counter:[134,94,64,84],ot_counter_n:[134,94,64,84],ot_chair:[54,66,27,58],ot_cooler:[76,66,38,58],ot_floats:[96,70,48,62],ot_nets:[62,92,31,84],ot_boat:[146,76,73,68],ot_motor:[62,78,31,70],ot_oilskin:[62,104,31,96],ot_pots:[86,68,43,60],ot_pails:[62,52,31,44],ot_tackle:[74,60,37,52]},
  furn:[['ot_rods',1,.5,[-.95,-.4,.95,0]],['ot_spools',8.6,.62,[-1.35,-.4,1.35,0]],['ot_stove',11.1,.95,[-.8,-.5,.8,0]],['ot_tank',4.05,2.2,[-1.6,-.5,1.6,0]],['ot_pails',6.62,2.45,[-.85,-.4,.85,0]],['ot_cooler',1.2,3.2,[-1.08,-.45,1.08,0]],['ot_counter',8.6,4,[-1.8,-.6,1.9,0]],['ot_chair',11.15,2.6,[-.68,-.42,.68,0]],['ot_oilskin',10.98,5.65,[-.85,-.4,.85,0]],['ot_floats',3.7,4.8,[-1.4,-.5,1.4,0]],['ot_nets',.95,5.75,[-.7,-.4,.7,0]],['ot_boat',2.4,7.5,[-2,-.55,1.95,0]],['ot_tackle',8.98,5.95,[-.95,-.4,.95,0]],['ot_motor',11,7.7,[-.85,-.4,.85,0]],['ot_pots',8.7,7.75,[-1.15,-.45,1.15,0]]],
  glow:[[9.85,4,58,165,[255,214,140],.74],[4.15,2.2,45,120,[140,226,190],.55],[11,.95,30,130,[255,146,72],.72],[6.2,5.6,0,290,[196,190,160],.26]],
  folk:{browse:[[1.4,1.2],[3.6,5.6],[9.7,6.8]],spots:{otto:[8.6,3]}},
  seat:{ot_chair:{f:'S',lift:2}}},
 home_otto:{shell:['room_otto',408,368,12,100],size:[12,8,6],windows:[[5.45,0]],
  art:{ol_clock:[46,124,23,116],ol_boxbed:[100,120,50,112],ol_stove:[66,140,33,132],ol_stove_n:[66,140,33,132],ol_cupboard:[92,118,46,110],ol_birch:[40,48,20,41],ol_wicker:[66,72,33,63],ol_table:[92,84,46,76],ol_table_n:[92,84,46,76],ol_chair:[44,64,21,56],ol_horse:[82,84,41,76],ol_wash:[62,96,31,88],ol_bed:[122,78,60,70],ol_bed_made:[122,78,60,70],ol_loom:[122,82,61,74],ol_stool:[38,46,19,39],ol_chest:[84,74,42,66],ol_keg:[44,54,22,47],ol_runner:[56,132,28,126]},
  furn:[['ol_clock',.74,.7,[-.6,-.35,.6,0]],['ol_boxbed',2.98,.85,[-1.45,-.7,1.45,0]],['ol_stove',8.3,1.15,[-.95,-.55,.95,0]],['ol_cupboard',10.55,.62,[-1.3,-.4,1.3,0]],['ol_birch',6.72,.95,[-.55,-.35,.55,0]],['ol_wicker',5.45,2.15,[-.8,-.4,.85,0]],['ol_table',2.3,3.85,[-1.3,-.6,1.3,0]],['ol_chair',4.35,3.8,[-.5,-.35,.5,0]],['ol_horse',8.4,3.3,[-1.1,-.35,1.1,0]],['ol_wash',11.05,3.32,[-.8,-.4,.8,0]],['ol_keg',.8,5.45,[-.55,-.4,.55,0]],['ol_bed',2.1,7.45,[-1.75,-1.2,1.75,0]],['ol_loom',9.95,5.85,[-1.7,-.3,1.7,0]],['ol_stool',8,6.75,[-.45,-.35,.45,0]],['ol_chest',10.6,7.7,[-1.15,-.5,1.15,0]],['ol_runner',6,7.8,null,'flat']],
  glow:[[1.68,3.85,62,165,[255,214,140],.76],[8.3,1.15,34,150,[255,150,76],.74],[5.73,-1.55,0,90,[255,206,124],.5],[6.2,5.4,0,290,[206,180,150],.24]],
  home:{otto:[5.6,3.2]},seat:{ol_wicker:{f:'E',dx:.12,lift:4},ol_chair:{f:'W',dx:-.04}},
  when:[['ol_bed','ol_bed_made',()=>typeof cp3Is==='function'&&cp3Is({since:['poles11',1]})]]},
 home_silas:{shell:['room_silas',440,368,12,100],size:[13,8,6.5],windows:[[5.7,0]],
  art:{sx_hearth:[124,140,62,132],sx_hearth_n:[124,140,62,132],sx_cup:[66,124,33,116],sx_spades:[96,112,48,104],sx_pew:[92,62,46,54],sx_bed:[78,116,39,108],sx_table:[126,78,62,70],sx_table_n:[126,78,62,70],sx_stump:[42,44,21,37],sx_chair:[74,76,37,68],sx_lamps:[104,92,52,84],sx_lamps_n:[104,92,52,84],sx_mums:[86,74,43,66],sx_turnips:[66,56,33,48],sx_coats:[62,116,31,108],sx_boots:[64,50,32,42],sx_fleece:[80,46,40,40]},
  furn:[['sx_spades',1.55,.5,[-1.4,-.4,1.4,0]],['sx_pew',5.7,.95,[-1.35,-.4,1.35,0]],['sx_hearth',9.45,1.05,[-1.8,-.7,1.8,0]],['sx_cup',12.12,.8,[-.65,-.4,.75,0]],['sx_fleece',9.2,2.6,null,'flat'],['sx_chair',6.7,3.2,[-1,-.5,1,0]],['sx_table',3.75,4.3,[-1.65,-.55,1.65,0]],['sx_stump',4.5,5.42,[-.45,-.35,.45,0]],['sx_bed',11.72,5.35,[-1,-2.2,1,0]],['sx_lamps',1.95,7.55,[-1.5,-.45,1.5,0]],['sx_mums',9.4,7.7,[-1.2,-.45,1.2,0]],['sx_turnips',4.55,7.65,[-.9,-.4,.9,0]],['sx_coats',1,4.3,[-.7,-.35,.7,0]],['sx_boots',11.8,7.6,[-.8,-.35,.8,0]]],
  glow:[[9.2,1.05,20,185,[255,150,76],.84],[3.65,4.3,58,150,[255,200,126],.66],[2.92,7.55,54,120,[255,204,130],.58],[6.8,5.4,0,290,[210,178,146],.24]],
  home:{silas:[8.3,3.7]},seat:{sx_pew:{f:'S',at:[-.6,.5],lift:2},sx_chair:{f:'S',lift:3},sx_stump:{f:'N',dz:-.03,lift:4}}},
 home_dunn:{shell:['room_dunn',504,368,12,100],size:[15,8,7.5],windows:[[7.7,0]],
  art:{dn_stair:[80,144,40,136],dn_radio:[72,76,36,68],dn_files:[80,112,40,104],dn_bench:[68,60,34,52],dn_range:[68,142,32,134],dn_range_n:[68,142,32,134],dn_cot:[100,62,50,54],dn_bars:[134,172,67,164],dn_desk:[124,96,62,88],dn_desk_clear:[124,96,62,88],dn_lamp:[34,40,17,84],dn_lamp_n:[34,40,17,84],dn_swivel:[60,74,30,66],dn_table:[90,72,45,64],dn_chair:[44,56,21,48],dn_lost:[112,84,56,76],dn_dog:[66,42,33,34],dn_road:[78,66,39,58],dn_forms:[66,66,33,58],dn_wheel:[82,50,41,42],dn_mat:[104,60,52,30]},
  furn:[['dn_stair',1.26,1.3,[-1.15,-1.3,1.1,0]],['dn_radio',3.72,.5,[-1,-.4,1,0]],['dn_files',5.92,.6,[-1.15,-.45,1.15,0]],['dn_bench',8.04,.8,[-.92,-.4,.92,0]],['dn_range',9.98,1,[-.9,-.6,.9,0]],['dn_cot',12.95,1.05,[-1.4,-.75,1.4,0]],['dn_bars',12.93,2.1,[-.55,-.2,1.95,0]],['dn_swivel',3.55,3.05,[-.6,-.35,.6,0]],['dn_desk',3.6,4.35,[-1.8,-.7,1.8,0]],['dn_lamp',2.35,4.36,null,'deco'],['dn_mat',9.5,2.35,null,'flat'],['dn_table',9.5,5.3,[-1.2,-.6,1.2,0]],['dn_chair',11.75,5.25,[-.5,-.35,.5,0]],['dn_dog',1.05,4.5,[-.75,-.4,.75,0]],['dn_lost',2,7.7,[-1.65,-.4,1.65,0]],['dn_road',5.15,7.7,[-1.15,-.35,1.15,0]],['dn_forms',10.1,7.7,[-.95,-.45,.95,0]],['dn_wheel',13.3,7.7,[-1.15,-.4,1.15,0]]],
  walls:[[10.9,0,11.12,2.1]],
  glow:[[9.8,1,34,130,[255,150,76],.7],[2.35,4.36,58,185,[255,206,130],.82],[12.45,0,54,120,[255,200,122],.6],[7.5,5.4,0,300,[214,180,148],.3]],
  home:{dunn:[3.5,5.1],wes:[7.8,6.1]},seat:{dn_bench:{f:'S',at:[-.42,.42],lift:2},dn_chair:{f:'S',lift:2}},
  when:[['dn_desk','dn_desk_clear',()=>typeof cp3Ch==='function'&&cp3Ch()>=4&&cp3Ch()!==12]]},
 home_fenn:{shell:['room_fenn',504,400,12,100],size:[15,9,7],windows:[[5.55,0]],
  art:{fn_oven:[128,142,64,134],fn_oven_n:[128,142,64,134],fn_trough:[96,66,48,58],fn_sacks:[68,66,34,58],fn_gear:[128,142,64,134],fn_tun:[92,140,46,132],fn_table:[84,72,42,64],fn_table_n:[84,72,42,64],fn_chair_s:[36,60,18,52],fn_chair_w:[42,58,20,50],fn_scales:[92,86,46,78],fn_stone:[110,78,55,70],fn_bed_a:[84,128,42,120],fn_books:[98,82,49,74],fn_go:[92,78,46,70],fn_go2:[92,78,46,70],fn_light:[26,40,12,62],fn_light_n:[26,40,12,62],fn_cradle:[64,76,32,68],fn_cradle_hat:[64,76,32,68],fn_nurse:[64,62,27,54],fn_bed_d:[82,126,41,118],fn_basin:[58,88,29,80],fn_basin_over:[58,88,29,80],fn_rug:[112,60,56,30],fn_pegs:[58,66,29,58],fn_pegs_home:[58,66,29,58]},
  furn:[['fn_oven',2.02,1.1,[-1.75,-.75,1.65,0]],['fn_trough',5.6,.85,[-1.3,-.45,1.3,0]],['fn_pegs',7.42,-.95,null,'flat'],['fn_sacks',8,.95,[-.95,-.45,.95,0]],['fn_gear',11.12,.95,[-1.95,-.6,1.15,0]],['fn_tun',13.6,1.5,[-1.3,-.6,1.3,0]],['fn_scales',7.1,3.9,[-.9,-.3,.9,0]],['fn_chair_s',2.7,3.38,[-.45,-.35,.45,0]],['fn_table',2.75,4.7,[-1.05,-.55,1.05,0]],['fn_chair_w',4.55,4.65,[-.45,-.35,.45,0]],['fn_stone',11.3,3.95,[-1.45,-.7,1.45,0]],['fn_basin',14.1,4.7,[-.7,-.4,.7,0]],['fn_bed_a',1.3,8.72,[-1.15,-2.5,1.15,0]],['fn_books',4,8.72,[-1.4,-.45,1.4,0]],['fn_go',9.85,8.72,[-1.3,-.4,1.3,0]],['fn_light',10.72,8.73,null,'deco'],['fn_rug',10.45,5.85,null,'flat'],['fn_nurse',9.3,6,[-.7,-.4,.95,0]],['fn_cradle',11.5,6.3,[-.85,-.5,.85,0]],['fn_bed_d',13.75,8.72,[-1.15,-2.45,1.15,0]]],
  glow:[[1.95,1.1,48,165,[255,150,76],.84],[2.5,4.7,56,165,[255,204,134],.68],[10.72,8.73,44,130,[255,200,122],.58],[8.2,5,0,310,[214,184,152],.25]],
  home:{abel:[8.9,3.2],della:[6.5,6.6]},seat:{fn_chair_s:{f:'S',lift:3},fn_chair_w:{f:'W',dx:-.04},fn_nurse:{f:'S',lift:2}},
  when:[['fn_cradle','fn_cradle_hat',()=>typeof cp3Ch==='function'&&cp3Ch()>=4],['fn_go','fn_go2',()=>typeof cp3Ch==='function'&&cp3Ch()>=5],['fn_basin','fn_basin_over',()=>typeof cp3Ch==='function'&&cp3Ch()>=6],['fn_pegs','fn_pegs_home',()=>typeof cp3Ch==='function'&&cp3Ch()>=14]]},
 home_vale:{shell:['room_vale',440,368,12,100],size:[13,8,6.5],windows:[[5.62,0],[6.75,0]],
  art:{iv_stove:[52,134,26,126],iv_stove_n:[52,134,26,126],iv_bolts:[80,90,40,82],iv_bolts_y:[80,90,40,82],iv_machine:[64,64,32,56],iv_trestle:[68,58,34,50],iv_stool:[26,30,13,22],iv_chest:[70,68,35,60],iv_chest_black:[70,68,35,60],iv_lamp:[14,22,6,57],iv_lamp_n:[14,22,6,57],iv_iron:[70,48,35,40],iv_cut:[108,68,54,60],iv_cut_bells:[108,68,54,60],iv_cut_small:[108,68,54,60],iv_form:[36,64,18,56],iv_mirror:[48,76,24,68],iv_mirror_over:[48,76,24,68],iv_arm:[52,54,26,46],iv_sleeves:[62,46,31,38],iv_stand:[34,70,17,62],iv_stand_n:[34,70,17,62],iv_rug:[116,62,58,31],iv_bed:[54,112,27,104],iv_wool:[30,28,14,21],iv_rail:[96,72,48,64],iv_rail_coats:[96,72,48,64],iv_trunk:[56,58,28,50],iv_trunk_home:[56,58,28,50],iv_shoes:[30,20,15,15],iv_shoes_mud:[30,20,15,15],iv_screen:[80,76,40,68],iv_hats:[60,62,30,54],iv_hats_slip:[60,62,30,54],iv_window:[86,41,41,69],iv_window_n:[86,41,41,69],iv_window_main:[86,41,41,69],iv_window_main_n:[86,41,41,69]},
  furn:[['iv_window',6.1,-.45,null,'deco'],['iv_stove',1.05,.8,[-.65,-.5,.65,0]],['iv_bolts',3.05,.75,[-1.15,-.45,1.15,0]],['iv_lamp',5.04,.03,null,'deco'],['iv_machine',6.1,1,[-.9,-.5,.9,0]],['iv_stool',6.25,1.75,[-.32,-.3,.32,0]],['iv_chest',9.05,.78,[-1,-.45,1,0]],['iv_iron',1.5,2.55,[-.75,-.35,.75,0]],['iv_cut',2.55,4.95,[-1.6,-.75,1.6,0]],['iv_form',5,3.35,[-.4,-.35,.4,0]],['iv_rug',9,4.55,null,'flat'],['iv_arm',7.95,4.35,[-.72,-.45,.72,0]],['iv_stand',9.1,3.55,[-.3,-.3,.3,0]],['iv_sleeves',10.45,4.15,[-.95,-.3,.95,0]],['iv_bed',11.75,2.85,[-.78,-2.1,.78,0]],['iv_mirror',12.2,5.35,[-.65,-.35,.65,0]],['iv_wool',4.75,5.55,[-.36,-.3,.36,0]],['iv_rail',1.75,7.7,[-1.4,-.4,1.4,0]],['iv_trunk',4.3,7.7,[-.8,-.45,.8,0]],['iv_shoes',7.85,7.75,null,'deco'],['iv_screen',9.75,7.7,[-1.15,-.4,1.15,0]],['iv_hats',12,7.7,[-.75,-.45,.75,0]]],
  glow:[[1.05,.8,22,170,[255,158,84],.8],[5.04,0,48,165,[255,208,136],.84],[9.1,3.55,46,165,[255,204,134],.84],[6.4,5.4,0,290,[214,180,150],.25]],
  home:{iris:[7.35,2.35]},seat:{iv_arm:{f:'S',lift:2}},
  when:[['iv_machine','iv_trestle',()=>((S.v3&&S.v3.val||{}).bridge|0)<3&&typeof cp3Is==='function'&&cp3Is({any:[{step:['ch3_iris',2,9]},{done:'ch3_iris'}]})],['iv_trunk','iv_trunk_home',()=>((S.v3&&S.v3.val||{}).bridge|0)>=3],['iv_window','iv_window_main',()=>((S.v3&&S.v3.val||{}).bridge|0)<3],
   ['iv_chest','iv_chest_black',()=>typeof cp3Ch==='function'&&cp3Ch()>=4&&cp3Ch()<8],['iv_mirror','iv_mirror_over',()=>typeof cp3Ch==='function'&&cp3Ch()>=6&&cp3Ch()<14],['iv_cut','iv_cut_bells',()=>typeof cp3Ch==='function'&&cp3Ch()>=7&&cp3Ch()<12],['iv_cut','iv_cut_small',()=>typeof cp3Ch==='function'&&cp3Ch()>=12],
   ['iv_rail','iv_rail_coats',()=>typeof cp3Ch==='function'&&cp3Ch()>=8],['iv_shoes','iv_shoes_mud',()=>typeof cp3Ch==='function'&&cp3Ch()>=10],['iv_hats','iv_hats_slip',()=>typeof cp3Ch==='function'&&cp3Ch()>=12],['iv_bolts','iv_bolts_y',()=>typeof cp3Ch==='function'&&cp3Ch()>=14]]},
 home_thorne:{shell:['room_thorne',408,368,12,100],size:[12,8,6],windows:[[4.5,0]],
  art:{tq_hearth:[112,134,56,126],tq_hearth_n:[112,134,56,126],tq_ledge:[128,32,64,34],tq_ledge_moss:[128,32,64,34],tq_nail:[20,62,8,75],tq_nail_bob:[20,62,8,75],tq_banker:[84,66,42,58],tq_banker_slate:[84,66,42,58],tq_ledgers:[72,72,36,64],tq_trough:[88,72,44,64],tq_coal:[34,30,16,23],tq_slab:[104,60,52,52],tq_slab_two:[104,60,52,52],tq_seat:[40,40,20,32],tq_log:[32,36,14,28],tq_chair:[50,60,25,52],tq_skin:[78,46,39,23],tq_bunks:[104,84,52,76],tq_bunks_made:[104,84,52,76],tq_split:[76,48,38,41],tq_tools:[100,78,50,70],tq_tools_less:[100,78,50,70],tq_barrow:[62,40,31,32],tq_flags:[66,52,33,45],tq_rope:[48,42,22,34],tq_boots:[24,22,12,17],tq_lamp:[16,24,7,58],tq_lamp_n:[16,24,7,58],tq_candle:[20,22,8,48],tq_candle_n:[20,22,8,48]},
  furn:[['tq_hearth',1.75,.9,[-1.55,-.7,1.55,0]],['tq_ledge',5.35,-.55,null,'flat'],['tq_nail',8.2,-.45,null,'flat'],['tq_lamp',3.62,.03,null,'deco'],['tq_coal',4,.97,[-.35,-.3,.35,0]],['tq_banker',5.65,1.15,[-1.2,-.5,1.2,0]],['tq_ledgers',8.2,.75,[-.95,-.4,.95,0]],['tq_trough',10.62,.95,[-1.15,-.5,1.15,0]],['tq_skin',2.35,1.95,null,'flat'],['tq_chair',1.2,3.15,[-.58,-.42,.58,0]],['tq_bunks',10.2,3.35,[-1.45,-.7,1.45,0]],['tq_slab',5.1,4.55,[-1.4,-.65,1.4,0]],['tq_candle',6.05,4.58,null,'deco'],['tq_seat',3,4.6,[-.42,-.4,.42,0]],['tq_log',7.25,4.6,[-.36,-.35,.36,0]],['tq_split',10.1,5.7,[-1.05,-.45,1.05,0]],['tq_tools',1.75,7.7,[-1.4,-.35,1.4,0]],['tq_barrow',4.2,6.7,[-.8,-.35,.8,0]],['tq_flags',8.35,7.7,[-.95,-.45,.95,0]],['tq_rope',10.85,7.7,[-.6,-.4,.6,0]],['tq_boots',7,7.8,null,'deco']],
  glow:[[1.75,.9,22,175,[255,150,76],.84],[3.62,0,44,140,[255,206,134],.78],[6.05,4.55,40,150,[255,200,126],.74],[8.4,4.4,0,310,[220,186,150],.4]],
  home:{maud:[3.3,2.6]},seat:{tq_chair:{f:'S',lift:2},tq_seat:{f:'S',lift:2}},
  when:[['tq_bunks','tq_bunks_made',()=>typeof cp3S==='function'&&!!cp3S().done.ch7_hut],['tq_slab','tq_slab_two',()=>typeof cp3S==='function'&&!!cp3S().done.ch7_hut],['tq_tools','tq_tools_less',()=>typeof cp3S==='function'&&!!cp3S().done.ch7_lookout],['tq_nail','tq_nail_bob',()=>typeof cp3S==='function'&&!!cp3S().done.ch7_gift_bob],
   ['tq_banker','tq_banker_slate',()=>typeof cp3Ch==='function'&&cp3Ch()===11],['tq_ledge','tq_ledge_moss',()=>typeof cp3Ch==='function'&&cp3Ch()>=14]]},
 home_cora:{shell:['room_cora',440,368,12,100],size:[13,8,6.5],windows:[[8.6,0]],
  art:{cv_range:[60,134,30,126],cv_range_n:[60,134,30,126],cv_holes:[86,88,43,80],cv_board:[60,72,30,64],cv_window:[66,50,33,86],cv_window_n:[66,50,33,86],cv_window_board:[66,50,33,86],cv_window_slate:[66,50,33,86],cv_low:[66,70,33,62],cv_low_n:[66,70,33,62],cv_desk:[66,66,33,58],cv_desk_n:[66,66,33,58],cv_chair:[38,46,19,38],cv_globe:[36,46,18,38],cv_frame:[58,52,29,44],cv_tea:[48,50,24,42],cv_wicker:[48,46,22,38],cv_paint:[80,58,40,50],cv_paint_cards:[80,58,40,50],cv_tree:[48,72,20,64],cv_tree_rope:[48,72,20,64],cv_bed:[58,108,29,100],cv_settle:[82,56,41,48],cv_settle_his:[82,56,41,48],cv_puppets:[42,46,21,38],cv_hop:[46,98,23,95],cv_abc:[118,62,59,48],cv_pupil:[80,48,40,40],cv_leaf:[28,32,14,78],cv_leaf_slate:[28,32,14,78]},
  furn:[['cv_window',8.6,0,null,'deco'],['cv_leaf',3.45,-.45,null,'flat'],['cv_range',1.05,.85,[-.82,-.5,.82,0]],['cv_holes',5.35,.75,[-1.2,-.45,1.2,0]],['cv_low',8.45,.72,[-.92,-.42,.92,0]],['cv_board',10.4,1,[-.7,-.35,.7,0]],['cv_bed',12.05,2.95,[-.82,-2.05,.82,0]],['cv_desk',2.6,4.35,[-.95,-.55,.95,0]],['cv_chair',2.6,3.25,[-.36,-.32,.36,0]],['cv_globe',4.45,3.95,[-.4,-.35,.4,0]],['cv_abc',9.5,4.6,null,'flat'],['cv_wicker',8.65,3.8,[-.62,-.42,.62,0]],['cv_tea',10.3,3.9,[-.62,-.5,.62,0]],['cv_frame',4.35,5.95,[-.8,-.3,.8,0]],['cv_hop',6.5,7.75,null,'flat'],['cv_puppets',4.65,7.6,[-.4,-.32,.4,0]],['cv_settle',11.6,5.95,[-1.2,-.5,1.2,0]],['cv_paint',1.95,7.55,[-1.15,-.6,1.15,0]],['cv_tree',8.55,7.6,[-.42,-.35,.42,0]],['cv_pupil',11.35,7.7,[-1.05,-.5,1.05,0]]],
  glow:[[1.05,.85,20,160,[255,158,84],.8],[3.3,4.35,48,165,[255,208,136],.84],[9.3,.72,42,165,[255,214,150],.84],[6.6,5.2,0,290,[214,184,150],.28]],
  home:{cora:[3.9,2.2]},seat:{cv_wicker:{f:'S',lift:2},cv_chair:{f:'S',lift:2}},
  when:[['cv_window','cv_window_slate',()=>isNight()&&typeof cp3Ch==='function'&&cp3Ch()>=4&&cp3Ch()<=7],['cv_window','cv_window_board',()=>isNight()&&typeof cp3Ch==='function'&&cp3Ch()===8],['cv_paint','cv_paint_cards',()=>typeof cp3Ch==='function'&&cp3Ch()===11],['cv_tree','cv_tree_rope',()=>typeof cp3Ch==='function'&&cp3Ch()===7],
   ['cv_settle','cv_settle_his',()=>typeof cp3Ch==='function'&&cp3Ch()>=14],['cv_leaf','cv_leaf_slate',()=>typeof cp3Ch==='function'&&cp3Ch()>=8]]},
 hall:{shell:['room_townhall',536,400,12,100],size:[16,9,8],windows:[[1.75,0],[8.65,0]],
  art:{hl_cards:[72,80,36,72],hl_safe:[54,66,27,58],hl_plans:[72,62,36,54],hl_counter:[124,74,62,66],hl_counter_n:[124,74,62,66],hl_plat:[66,74,33,66],hl_level:[48,64,24,56],hl_doors:[86,94,43,88],hl_doors_o:[86,94,43,88],hl_doors_o_n:[86,94,43,88],hl_clock:[34,92,17,84],hl_clock_go:[34,92,17,84],hl_works:[76,78,38,70],hl_works_o:[76,78,38,70],hl_works_all:[76,78,38,70],hl_stand:[40,56,20,48],hl_model:[94,72,47,64],hl_model_n:[94,72,47,64],hl_bench:[78,48,39,40],hl_chairs:[52,58,26,50],hl_chairs_out:[52,58,26,50],hl_ladder:[50,78,25,70],hl_lost:[50,66,25,58],hl_chair:[42,54,21,46],hl_desk:[74,60,37,52],hl_desk_n:[74,60,37,52],hl_vote:[72,62,36,54],hl_palm:[62,76,31,68],hl_banner:[54,96,27,88],hl_seal:[110,60,55,56],hl_p_west:[66,74,33,67],hl_p_west_own:[66,74,33,67],hl_p_east:[66,74,33,67],hl_p_east_own:[66,74,33,67],hl_p_south:[66,74,33,67],hl_p_south_own:[66,74,33,67],hl_p_long:[66,74,33,67],hl_p_long_own:[66,74,33,67]},
  furn:[['hl_cards',1.15,.65,[-1,-.45,1,0]],['hl_safe',3,.7,[-.7,-.45,.7,0]],['hl_plans',5.3,.75,[-.95,-.45,.95,0]],['hl_counter',4.2,3.2,[-1.85,-.4,1.85,0]],['hl_plat',7.2,1.7,[-.85,-.35,.85,0]],['hl_p_west',7.2,1.73,null,'deco'],['hl_p_east',7.2,1.73,null,'deco'],['hl_p_south',7.2,1.73,null,'deco'],['hl_p_long',7.2,1.73,null,'deco'],['hl_level',9.35,3.45,[-.55,-.35,.55,0]],['hl_works',10.2,1.7,[-1.08,-.32,1.08,0]],['hl_doors',13,-.45,null,'deco'],['hl_clock',15.3,.6,[-.45,-.35,.45,0]],['hl_stand',11.05,4.3,[-.45,-.35,.45,0]],['hl_lost',15.15,3.2,[-.68,-.4,.68,0]],['hl_bench',13.2,5.1,[-1.1,-.42,1.1,0]],['hl_chairs',15.1,6,[-.6,-.4,.6,0]],['hl_model',8,5.35,[-1.35,-.65,1.35,0]],['hl_chair',2.75,5.4,[-.5,-.4,.5,0]],['hl_desk',2.75,6.55,[-1.05,-.55,1.05,0]],['hl_banner',.8,8.7,[-.42,-.3,.42,0]],['hl_seal',8,8.55,null,'flat'],['hl_vote',12.3,8,[-1,-.55,1,0]],['hl_palm',15.1,8.75,[-.5,-.4,.5,0]],['hl_ladder',5,8.35,[-.6,-.4,.6,0]]],
  glow:[[5.7,3.1,48,175,[255,212,140],.86],[3.6,6.45,44,165,[255,206,132],.84],[5.6,0,58,120,[255,206,136],.66],[11.5,0,58,130,[255,206,136],.7],[8,5.6,0,320,[206,190,166],.3],[13,4.4,0,230,[214,190,158],.3]],
  folk:{browse:[[12.6,4.2],[9,6],[8,6.2]],spots:{agnes:[4.7,2.45],dunn:[2.75,5.45]}},seat:{hl_bench:{f:'S',at:[-.6,.6],lift:2}},
  when:[['hl_doors','hl_doors_o',()=>mendOpen()],['hl_works','hl_works_o',()=>mendOpen()],['hl_works_o','hl_works_all',()=>mendOpen()&&MEND.every(m=>mendS()[m.k])],['hl_clock','hl_clock_go',()=>typeof cp3Ch==='function'&&cp3Ch()>=14],['hl_chairs','hl_chairs_out',()=>typeof cp3Ch==='function'&&cp3Ch()===11],
   ...['west','east','south','long'].map(k=>['hl_p_'+k,'hl_p_'+k+'_own',()=>!!(S.land&&S.land.own&&S.land.own[k])])]},
 //</rooms.py>
};
/* ================= his farmhouse: his room as you find it, as Nell mends it, and as it grows. The pictures are room_farmhouse*.png and cabin_*.png, drawn by
   tools/art2x/reset (cabin_f.py; cabin.py checks and exports them, and prints this table: PLACE is the furniture's plan). The house's own steps stay houseup.js's:
   this only says what each of them looks like.
   CAB3.skin   what the old names look like while you're in here. The scripts, the scenes and the tests find his bed, his table and his stove by these names, so the
               things keep them; only their pictures change, and only in this room
   CAB3.furn   step: [name or picture, x, z, what's solid round its foot | null, 'flat' when it lies on the floor or hangs on the wall]
   CAB3.rooms  the shell the house asks for: [picture, paces across, the front door's x, the windows] ================= */
const CAB3=(()=>{const his=[
    ['in_bed',1.4,2.4,[-.56,-1.85,.56,0]],['v3_cabin_washstand',4.08,.62,[-.5,-.4,.5,0]],['v3_cabin_bowl',4.64,.93,null],['in_stove',5.36,.95,[-.55,-.45,.55,0]],
    ['v3_cabin_rug',5,2.05,null,'flat'],['in_table',4.2,3.7,[-.8,-.45,.8,0]],['v3_cabin_book',4.2,3.71,null,'deco'],['v3_cabin_cup',4.2,3.71,null,'deco'],
    ['in_chair',5.5,3.75,[-.3,-.25,.3,0]],['v3_cabin_woodbox',5.45,5.35,[-.5,-.4,.5,0]],['v3_cabin_cans',.95,5.45,[-.75,-.55,.75,0]],['v3_cabin_hatch',1,3.6,null,'flat']],
  big=[
    ['in_bed',1.4,2.4,[-.56,-1.85,.56,0]],['v3_cabin_washstand',4.08,.62,[-.5,-.4,.5,0]],['in_table',4.2,3.7,[-.8,-.45,.8,0]],['v3_cabin_book',4.2,3.71,null,'deco'],
    ['v3_cabin_cup',4.2,3.71,null,'deco'],['in_chair',5.5,3.75,[-.3,-.25,.3,0]],['v3_cabin_cans',.95,5.45,[-.75,-.55,.75,0]],['v3_cabin_bowl',8.63,.93,null],
    ['in_stove',9.35,.95,[-.55,-.45,.55,0]],['v3_cabin_dresser',8.35,.5,[-.47,-.4,.47,0]],['v3_cabin_worktable',9.45,3.75,[-1.2,-.6,1.2,0]],
    ['v3_cabin_bigrug',7.3,5.4,null,'flat'],['v3_cabin_rocker',6.95,4.65,[-.4,-.35,.4,0]],['in_mirror',.45,-.45,null,'flat'],['in_chairE',2.95,3.75,[-.3,-.25,.3,0]],
    ['v3_cabin_hatch',1,3.6,null,'flat']],
  rest=[['v3_cabin_bench',7.22,.62,[-.7,-.3,.7,0]],['v3_cabin_woodbox',11.4,2.35,[-.5,-.4,.5,0]],['v3_cabin_rug',5,2.2,null,'flat']];
  return {art:{
      cabin_bed:[46,88,23,83],cabin_table:[62,52,31,47],cabin_cup:[62,52,31,47],cabin_book:[62,52,31,47],cabin_book_open:[62,52,31,47],cabin_chair_S:[30,46,15,41],
      cabin_chair_W:[30,46,15,41],cabin_chair_N:[30,46,15,41],cabin_chair_E:[30,46,15,41],cabin_stove:[44,130,22,125],cabin_stove_lit:[44,130,22,125],
      cabin_washstand:[40,58,20,53],cabin_bowl:[18,12,9,9],cabin_bucket:[26,28,13,20],cabin_rug:[62,32,31,27],cabin_woodbox:[42,42,21,37],cabin_cans:[56,52,28,46],
      cabin_mirror:[28,48,14,67],cabin_mirror_bare:[28,48,14,67],cabin_counter:[74,66,37,60],cabin_dresser:[38,90,19,85],cabin_worktable:[84,62,42,56],
      cabin_bench:[52,34,26,29],cabin_rocker:[40,54,20,48],cabin_bigrug:[104,62,52,57],cabin_wallshelf:[34,44,17,75],cabin_braid:[16,40,8,72],cabin_corner:[60,50,30,45],
      cabin_hearth:[66,126,33,121],cabin_hearth_lit:[66,126,33,121],cabin_hatch:[46,32,23,28]},
    furn:{0:his.concat([['in_mirror',.45,-.45,null,'flat'],['v3_cabin_bucket',3.7,2.3,null]]),1:his.concat([['in_mirror',.45,-.45,null,'flat'],['in_chairE',2.95,3.75,[-.3,-.25,.3,0]]]),
      2:big.concat(rest),
      3:big.concat(rest,[['v3_cabin_braid',6.42,-.45,null,'flat']],[
        ['in_kcounter',10.86,.95,[-1.02,-.45,1.02,0]],['v3_cabin_wallshelf',11.45,-.45,null,'flat'],['v3_cabin_corner',11,5.45,[-.85,-.45,.85,0]]]),
      4:big.concat([
        ['in_kcounter',10.86,.95,[-1.02,-.45,1.02,0]],['v3_cabin_wallshelf',11.45,-.45,null,'flat'],['v3_cabin_corner',11,5.45,[-.85,-.45,.85,0]]],[
        ['v3_cabin_rug',5.85,2.2,null,'flat'],['in_hearth',5.87,.85,[-.9,-.4,.9,0]],['v3_cabin_woodbox',7.31,.7,[-.5,-.4,.5,0]],['v3_cabin_bench',11.2,2.3,[-.7,-.3,.7,0]]])},
    rooms:{room_cabin0:['room_farmhouse0',6,3,[1.4,4.6]],room_cabin0m:['room_farmhouse1',6,3,[1.4,4.6]],room_cabin1:['room_farmhouse3',12,3,[1.4,4.6,7.22,10.5]],room_cabin2:['room_farmhouse3',12,3,[1.4,4.6,7.22,10.5]]},was:null,look:''};})();
// where the glows of two lamps lie over each other red stops at 255 and green goes on rising: the amber went yellow-green on the floor between them. Held here, last of all the lights of a room (light3.js does the same at a post)
function rm3Cap(L){if(!V3.on||!S.room||typeof n9nHere==='function'&&n9nHere())return;const q=v=>Math.round(255-(255-v)*L);lctx.save();lctx.globalCompositeOperation='darken';lctx.fillStyle=`rgb(255,${q(226)},${q(184)})`;lctx.fillRect(0,0,VW,VH);lctx.restore();}
function rm3Set(k,q){const R=ROOMS[k];if(!R)return;const was=(SPR[R.shell||'room_'+k]||{}).room,[sh,w,h,side,top]=q.shell,[W,D,door]=q.size,room=Object.assign({},was,{w:W,d:D,door,windows:q.windows||[]});
  for(const n of [sh,sh+'_n'])art3(n,[w,h,0,0],{side,top,room});for(const [n,a] of Object.entries(q.art))art3(n,a);
  for(const [n,l] of Object.entries(q.lights||{}))ROOM_LIGHTS['v3_'+n]=l;ROOM_SHADE_OK.add(k);
  for(const n in q.seat||{})SEATS['v3_'+n]=q.seat[n]===1?{f:'N',at:[-.95,0,.95],dz:.3}:q.seat[n];if(q.name)R.name=q.name;
  R.shell='v3_'+sh;R.furn=q.furn.map(f=>['v3_'+f[0],...f.slice(1)]);q.stands=R.furn;}
// what the town makes later than this (townhall.js: the school's slate, once the world stands, and its people's places, every time it opens) is moved to where the new room has it
function rm3Late(){for(const [k,q] of Object.entries(RM3)){const R=ROOMS[k];if(!R)continue;for(const [x,z,u,v] of q.move||[])for(const i of interact)if(Math.abs(i.x-R.ox-x)<.02&&Math.abs(i.z-R.oz-z)<.02){i.x=R.ox+u;i.z=R.oz+v;}
  const I=typeof INDOOR!=='undefined'&&q.folk&&INDOOR[k];if(I){if(q.folk.browse)I.browse=q.folk.browse;Object.assign(I.spots=I.spots||{},q.folk.spots);
    const d=typeof val3To==='function'&&TB[k]&&tbDoor(k);if(d&&I.door[0]===d[0]&&I.door[1]===d[1])I.door=val3To(d[0],d[1])||I.door;}}}   // (valley3.js moved everybody's doors to the valley before this one was there: Cora walked to the old town's)
if(V3.on){for(const [k,q] of Object.entries(RM3))rm3Set(k,q);
  // the lines of Greyfield's rooms move to where their things stand now; a door that isn't there any more isn't drawn, and can't be opened
  const _bw=buildWorld;buildWorld=function(){for(const [k,q] of Object.entries(RM3)){const D=typeof RG_ROOMS!=='undefined'&&RG_ROOMS[k];if(D)for(const i in q.looks||{})if(D.looks[i]){D.looks[i][0]=q.looks[i][0];D.looks[i][1]=q.looks[i][1];}
      for(const s of q.shut||[])for(let i=interact.length;i--;)if(String(interact[i].act).includes("enterRoom('"+s+"')"))interact.splice(i,1);
      const R=ROOMS[k],P=typeof PRIV!=='undefined'&&PRIV[k];for(const [x,z,u,v] of q.move||[])for(const i of interact)if(Math.abs(i.x-R.ox-x)<.02&&Math.abs(i.z-R.oz-z)<.02){i.x=R.ox+u;i.z=R.oz+v;}
      for(const [x,z] of q.gone||[])for(const i of interact)if(Math.abs(i.x-R.ox-x)<.02&&Math.abs(i.z-R.oz-z)<.02){i.x=-99;i.z=-99;}
      const B=q.home&&typeof BACKS!=='undefined'&&BACKS[k];if(B&&!B.was3){B.was3=1;B.spots={};for(const i of interact)if(Math.abs(i.x-R.ox-8.35)<.02&&Math.abs(i.z-R.oz-.55)<.02){i.x=-99;i.z=-99;}}
      if(P&&(q.shut||[]).includes(P.key))for(const i of interact)if(Math.abs(i.x-R.ox-P.pdoor)<.02&&Math.abs(i.z-R.oz-.55)<.02){i.x=-99;i.z=-99;}
      const I=typeof INDOOR!=='undefined'&&q.folk&&Object.values(INDOOR).find(v=>v.room===k);if(I){if(q.folk.browse)I.browse=q.folk.browse;Object.assign(I.spots=I.spots||{},q.folk.spots);}}
    const r=_bw.apply(this,arguments);rm3Late();return r;};
  // the parsonage, one room now: where Ida stands stirring and what you touch there (routines.js) are at the new range; her hymn sheets, that lay in the bedroom behind (homes3.js), lie on the harmonium
  if(RM3.home_hale&&typeof MIMICS!=='undefined'){MIMICS.ida.spot=[13.3,1.7];const at=(i,x,z)=>Object.defineProperties(i,{x:{get:()=>ROOMS.home_hale.ox+x},z:{get:()=>ROOMS.home_hale.oz+z}}),n=interact.findIndex(i=>/The parsonage stove/.test(String(i.act)));
    if(n>=0){const {r,on,label,ok,act}=interact[n];interact[n]=at({r,on,label,ok,act},13.3,1.7);}
    interact.push(at({r:1,on:()=>S.room==='home_hale',label:()=>'Look',ok:()=>true,act(){toast(BACKS.home_hale.look[2],5.5,true);SFX.page&&SFX.page();}},5,1.6));}
  // the houses that are one room now: what lay in the bedrooms behind them (homes3.js) is looked at where it hangs now, and Otto's tins (homesdress.js) are in the painted cupboard
  for(const [k,x,z] of [['home_otto',6.95,1.5],['home_silas',3.7,1.4],['home_dunn',5.7,1.4],['home_fenn',3.4,7.8],['home_vale',9.05,1.35],['home_thorne',8.1,1.3],['home_cora',5.35,1.35]])if(RM3[k]&&typeof BACKS!=='undefined')interact.push({get x(){return ROOMS[k].ox+x;},get z(){return ROOMS[k].oz+z;},r:1,on:()=>S.room===k,label:()=>'Look',ok:()=>true,act(){toast(BACKS[k].look[2],5.5,true);SFX.page&&SFX.page();}});
  if(RM3.home_otto&&typeof DRESS!=='undefined')Object.defineProperty(DRESS.home_otto,'cabX',{get:()=>10.55,set(){},configurable:true});
  if(typeof twApply==='function'){const _tw=twApply;twApply=function(){const r=_tw.apply(this,arguments);rm3Late();return r;};}
  const _bi=buildInteriors;buildInteriors=function(){
    for(const [k,q] of Object.entries(RM3))if(q.stands&&ROOMS[k])ROOMS[k].furn=q.stands;   // (world352.js and others hand some rooms the old furniture again)
    const r=_bi.apply(this,arguments);
    for(const [k,q] of Object.entries(RM3))if(q.home)for(const o of OBJ)if(o.room===k&&!o.furnKey&&!/^v3_/.test(o.spr))o.hide=true;   // (homesdress.js's litter was strewn for the old room)
    for(const [k,q] of Object.entries(RM3))for(const w of q.walls||[]){const R=ROOMS[k];addRect(R.ox+w[0],R.oz+w[1],R.ox+w[2],R.oz+w[3]);}
    for(const [k,q] of Object.entries(RM3))for(const n in q.as||{})for(const o of OBJ)if(o.room===k&&o.spr==='v3_'+n)o.as=q.as[n];
    if((RM3.rg_dorm.shut||[]).includes('w79_matron')&&typeof W79G!=='undefined'&&W79G.door)W79G.door.hide=true;return r;};
  // (town.js, homes3.js) who lives here stands where this room says, day and night
  {const _hp=homeRoomPos;homeRoomPos=function(n){const L=LIFE[n.def.id],h=L&&HOMES[L.home],q=h&&RM3[h.room],s=q&&q.home&&q.home[n.def.id];if(!s)return _hp.apply(this,arguments);n.inBack=false;const R=ROOMS[h.room];return [R.ox+s[0],R.oz+s[1]];};}
  // (depth.js) after dark one lamp threw every piece's shape across the floor, from a spot where the old room's lamp stood: dark patches that belonged to nothing.
  // In these rooms a thing's shade lies at its own foot, by day and by night
  {const _s=sunState;sunState=function(){if(!S.room||!RM3[S.room]&&!CAB3.on())return _s.apply(this,arguments);return isNight()||S.hour<6.5||S.hour>19?{sx:0,sy:.1,a:.24}:{sx:.08,sy:.2,a:.17};};}
  // 'deco' in a room's list: a thing that lies on another, or a door frame, open in the middle. It is drawn and sorted like furniture, throws no shape and is no solid
  // (main.js draws the kind 'deco' as fallen leaves, so his book and cup were never seen; world.js puts a solid in the middle of all that has no box)
  {const _o=obj;obj=function(spr,x,z,o){return o&&o.room&&o.kind==='deco'&&/^v3_/.test(spr)?_o.call(this,spr,x,z,Object.assign({},o,{kind:'furn',noCol:true,noShade:true})):_o.apply(this,arguments);};
    const _s=sunShadow;sunShadow=function(o){return o&&o.noShade?true:_s.apply(this,arguments);};}
  // a room that names its own lights has no others; what looks different while something is so
  {const _il=interiorLight;interiorLight=function(L){const q=RM3[S.room];if(!q||!q.glow)return _il.apply(this,arguments);const g=glowAt,R=ROOMS[S.room],f=.94+.06*Math.sin(performance.now()/180);
      glowAt=function(x,y,r,c){if(r===70&&c[1]===214)return g.apply(this,arguments);};try{_il.apply(this,arguments);}finally{glowAt=g;}
      for(const [x,z,up,r,c,a] of q.glow)glowAt(sx(R.ox+x),sz(R.oz+z)-up,r,c,a*L*f);};}
  // (homesdress.js) the old church lost its pews after dark, and said so at the door
  if(typeof NIGHTROOM!=='undefined')Object.defineProperty(NIGHTROOM.state,'church',{get:()=>false,set(){}});
  let rm3In='';
  const rm3When=()=>{const q=RM3[S.room];if(rm3In!==S.room){rm3In=S.room;const R=ROOMS[S.room];   // (fixes313.js hung a looking glass's touch where the old room had one)
      if(q&&R&&q.home)for(const i of interact)if((i._mir||(q.gone||[]).some(g=>Math.abs(i.x-R.ox-g[0])<.02&&Math.abs(i.z-R.oz-g[1])<.02))&&i.x>R.ox-2&&i.x<R.ox+R.w+2&&i.z>R.oz-3&&i.z<R.oz+R.d+2){i.x=-99;i.z=-99;}}
    for(const w of q&&q.when||[]){let on=false;try{on=!!w[2]();}catch(e){}if(w[3]===on)continue;w[3]=on;const [a,b]=on?w:[w[1],w[0]];for(const o of OBJ)if(o.room===S.room&&o.spr==='v3_'+a){o.spr='v3_'+b;o.night=SPR[o.spr+'_n']?o.spr+'_n':null;}}};
  // the store's OPEN card was drawn for the old counter
  {const _ld=lifeDrawables;lifeDrawables=function(D){const n=D.length,r=_ld.apply(this,arguments);if(S.room==='store'){const z=ROOMS.store.oz+3.35;for(let i=D.length;i-->n;)if(Math.abs(D[i].z-z)<.001&&/'CLOSED'/.test(String(D[i].draw)))D.splice(i,1);}return r;};}
  for(const n in CAB3.art)art3(n,CAB3.art[n]);
  for(const [k,[n,w,door,win]] of Object.entries(CAB3.rooms))for(const s of ['','_n']){SPR[k+s]={src:'spr/v3/'+n+s+'.png',fw:w*32+24,fh:304,ax:0,ay:0,foot:[0,0,0,0],side:12,top:100,room:Object.assign({},(SPR[k]||{}).room,{w,d:6,door,windows:win.map(x=>[x,0])})};img3(SPR[k+s].src);}
  {const _cf=cabinFurn;cabinFurn=function(t){const f=CAB3.furn[t];return f?f.map(q=>q.slice()):_cf.apply(this,arguments);};}
  // what he left on the stove, on the glass and on the table: is it lit, is there a cloth over it, is the book open; has Nell dug the cellar
  CAB3.lit=()=>{if(typeof st3Has==='function'&&st3Has()&&!st3S().f.stove)return false;return S.hour>=16.5||S.hour<9;};
  CAB3.cloth=()=>houseTier()===0;
  CAB3.open=()=>false;
  CAB3.dug=()=>typeof hxHas==='function'&&hxHas('cellar');
  CAB3.at=n=>(CAB3.furn[HCAB.built]||[]).find(q=>q[0]===n);
  CAB3.skin=()=>{const q={in_bed:'bed',in_table:'table',in_chair:'chair_W',in_chairE:'chair_E',in_stove:'stove'+(CAB3.lit()?'_lit':''),in_mirror:'mirror'+(CAB3.cloth()?'':'_bare'),in_kcounter:'counter',in_hearth:'hearth_lit'},K={};
    for(const k in q)K[k]=K[k+'_n']='v3_cabin_'+q[k];return K;};
  CAB3.on=()=>S.room==='cabin'&&!!CAB3.furn[HCAB.built];
  // his things put on their own pictures as you come in, and everybody else's things get theirs back as you leave
  // a scene that clears his table (cut3scenes.js) draws the one that stands there
  CAB3.bare=()=>{if(CAB3.tab||typeof cut3Tab==='undefined')return;CAB3.tab=1;const d=cut3Tab.draw;cut3Tab.draw=function(g,X,Y){if(!CAB3.on())return d.apply(this,arguments);drawSpr('v3_cabin_table',X,Y,null,null,0,{ctx:g});};};
  CAB3.dress=()=>{CAB3.bare();const on=CAB3.on(),K=on?CAB3.skin():null,look=on?Object.values(K).join():'';if(look!==CAB3.look){CAB3.look=look;
      if(CAB3.was){for(const k in CAB3.was.s){if(CAB3.was.s[k])SPR[k]=CAB3.was.s[k];else delete SPR[k];}ROOM_LIGHTS.in_stove=CAB3.was.l;CAB3.was=null;}
      if(on){CAB3.was={s:{},l:ROOM_LIGHTS.in_stove};for(const k in K){CAB3.was.s[k]=SPR[k];SPR[k]=SPR[K[k]];}if(!CAB3.lit())ROOM_LIGHTS.in_stove=null;}}
    if(on){const op=CAB3.open(),dug=CAB3.dug(),R=ROOMS.cabin;for(const o of OBJ)if(o.room==='cabin'){if(o.spr==='v3_cabin_book')o.hide=op;else if(o.spr==='v3_cabin_book_open')o.hide=!op;else if(o.spr==='v3_cabin_hatch')o.hide=!dug;}
      if(typeof HX_IT!=='undefined'&&HX_IT.hatch){HX_IT.hatch.x=dug?R.ox+1:-99;HX_IT.hatch.z=dug?R.oz+3.3:-99;}}};
  {const _r=render;render=function(){CAB3.dress();rm3When();return _r.apply(this,arguments);};}
  // the old room's desk is gone, and so is what used to be hung round it; the glass and the stove are read where they stand now
  {const _hf=houseFit;houseFit=function(t){_hf.apply(this,arguments);const F=CAB3.furn[t],R=ROOMS.cabin;if(!F)return;const at=n=>F.find(q=>q[0]===n),put=(it,x,z)=>{if(it){it.x=R.ox+x;it.z=R.oz+z;}};
      const s=at('in_stove'),m=at('in_mirror');put(CAB_IT.stove,s[1],s[2]+.45);put(CAB_IT.mirror,m[1],.55);put(CAB_IT.mirror2,m[1],.55);put(CAB_IT.desk,-99,-99);
      for(const o of OBJ)if(o.room==='cabin'&&!o.furnKey&&/^(in_calendar|in_coatpegs|in_painting|in_stain|t_lamp|t_mug)/.test(o.spr))o.hide=true;
      if(typeof NIGHTROOM!=='undefined'&&NIGHTROOM.cabinDoor){NIGHTROOM.cabinDoor.hide=true;NIGHTROOM.cabinDoor=null;}};}
  // after dark it's as dark as one lamp and a stove leave it: no light in here that nothing makes
  {const _a=ambient;ambient=function(h){const a=_a.apply(this,arguments);if(!CAB3.on())return a;const n=1-clamp((h-6)/1.5,0,1)*clamp((19.5-h)/1.5,0,1);return [a[0]*(1-.44*n),a[1]*(1-.42*n),a[2]*(1-.24*n)];};}
  // (houseup.js lights the hearth where the old one stood)
  {const _il=interiorLight;interiorLight=function(L){if(!CAB3.on())return _il.apply(this,arguments);const g=glowAt,cold=!CAB3.lit(),q=CAB3.at('in_hearth'),R=ROOMS.cabin;
      glowAt=function(x,y,r,c,a){if(r===110&&c[1]===180&&c[2]===100)return;if(r===70&&c[1]===120&&c[2]===40){if(cold)return;return g(x-8,y-4,84,[255,132,52],a);}
        if(q&&c[1]===150&&c[2]===60||q&&c[1]===210&&c[2]===120)return g(sx(R.ox+q[1]),sz(R.oz+q[2])-(r>50?20:14),r,c,a);return g.apply(this,arguments);};
      try{return _il.apply(this,arguments);}finally{glowAt=g;}};}
  // one pillow, in the middle of his bed
  if(typeof ZB_ONEPIL!=='undefined')ZB_ONEPIL.test=function(n){return n==='in_bed'&&CAB3.on()||RegExp.prototype.test.call(this,n);};
  v3Part('rooms3');}
