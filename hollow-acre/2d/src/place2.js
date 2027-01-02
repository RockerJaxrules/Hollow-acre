/* ================= the new valley's places (docs/V3_BUILD.md; tools/art2x/world/LAYOUT_PLAN_V3.md §8): every place the story needs
   (docs/STORY_V2.md §12.2) with where it stands, [x,z] in paces. The map's own numbers are tools/art2x/world/w1v3_world.py STORY, moved by
   (-282,-309.4) so Grandpa's farmhouse stays where it is today, at (0,-9.4). Every rebuild file that needs a position asks v3At(id): no
   literal world position anywhere else, so a place can move. The world part fills in each place's own marks (a door, a stand, a view):
   v3At('coyle_store','door'). An id that isn't here gives null, never a throw. ================= */
const PLACES={
  farmhouse:[0,-9.4],farm_yard:[0,-6.4],farm_field:[-32,-23.4],the_acre:[8,-3.4],bounds_path:[8,-2.4],deep_corn:[80,-69.4],farm_lane:[-4,7.2],
  church:[158,-33.4],churchyard:[178,-41.4],coyle_store:[116,20.6],coyle_home:[116,16.6],square:[150,42.6],garage:[90,30.6],agnes_house:[104,20.6],
  pond:[126,62.6],forge:[122,42.6],feed:[184,20.6],parsonage:[142,-31.4],school:[178,52.6],post:[128,20.6],sheriff:[138,20.6],nell_yard:[164,64.6],
  route9_w:[-252,14.6],bridge:[214,35.6],wickham:[242,34.6],greyfield:[258,-7.4],black_lake:[218,170.6],drowned:[216,121.6],falls_stair:[116,-179.4],
  quarry:[48,-157.4],old_marrow:[18,-243.4],rim_road:[284,-29.4],marrow_halt:[302,-71.4],rim_line:[18,-289.4],orchard:[74,82.6],pine_rest:[-182,30.6],
  unlit_halt:[312,262.6]
};
const PLACE_MARKS={};   // id -> {mark:[x,z]}, from the world part
function v3At(id,mark){const m=mark&&PLACE_MARKS[id]&&PLACE_MARKS[id][mark],p=m||PLACES[id];return p?{x:p[0],z:p[1]}:null;}
