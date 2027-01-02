# W1: the world layout plan (physical world and the map screen)

Owner: "rebuild the map and use Sun Haven's map as an example. I mean the physical world, and also use Sun Haven's map map as
reference, so redo both." This is the plan only. Nothing in the world is built until the owner approves it.

The drawn plan is in `judge/world_w1/`:
- `today_map_paper.png`: today's world, as the game's own map draws it (all of it uncovered);
- `plan_layout.png`: this plan drawn over the same frame;
- `plan_mapscreen_mock.png`: the new map screen's look, on the farm, the town and the Crossroads. It is a look sample:
  its geometry is simplified, not the real ground.

Sun Haven's maps (444 images, scratchpad only, never in the repo) were studied for layout quality and measured. Nothing is
traced or copied: no shape, road, building or icon of theirs.

## 0. Where the world is defined today

| What | Where |
|---|---|
| The old valley (x -74..72, z -42..40): the farm, its pond, Marrow Creek, the ridge, Route 9, the covered bridge, the footbridge, Marrow Hollow's lots (`TB`), the green, the graveyard and your grave, Church Hill | `src/world.js` |
| Marrow Hollow's people and its finishing pass | `town.js`, `newtown.js` |
| East and south (B grows to x 218, z 124): Old County Road, the Hollow Woods and the hollow tree, the quarry, Black Lake, Mill Road, Quill Orchard, the Marsh place, the river, the mill, the Tithe House | `expand.js` (and its `ROADS`) |
| Wickham Crossing (x 96..150, z 46..60) and its own look | `wickham.js`, `wick2.js` |
| The eight outer regions (`REGS`: Route 9 West, Greyfield, the Fen, the Deep Corn, the Drowned Village, Pine Ridge, Old Marrow, the Weeping Birches), their landmarks (`RGP`), the blend between them (`rgWeights`), the milestones (`RG_MILES`) | `regions.js` |
| What each region means in the story, and the journal's Places tab | `regionstory.js`, `rgplaces.js`, `rgfolk.js`, `rgnight.js`, `rgfest.js`, `rgrooms.js` |
| The Low Fields (z 290..410), the land to buy (`LAND_PARCELS`) | `land335.js`, `land335_main.js` |
| The bus loop, the Crossroads station ("Marrow Halt", the No. 9's end of the line), the Wickham, Deep Corn and Low Fields stations, the railway down the west side of Mill Road | `transit341.js`, `transit380.js`, `rail380.js`, `n9trip.js` |
| The map screen: the paper (built in slices and cached), its terrain samples (shipped, keyed by the world's bounds and step), the labels, the fog (saved, packed by the grid's size), your pins (by x, z), the cards | `map366.js`, `mapterr366.js` (made by `tools/mapterr.js`), `mapx.js`, `mapfog.js`, `mapmarks.js`, `mappop.js` |
| The save: every key of `S` (land by parcel id, pins by position, fog packed, the region flags), the farm's `tiles` by array index, altars by index, the bench and the greenhouse by position | `save.js` |

## 1. Today's world, read as a layout

Measured on `today_map_paper.png`: 528 x 610 paces (x -310..218, z -200..410), about 26 x 54 desktop screens.

What works:
- two clear spines: Route 9 east-west and Mill Road north-south;
- a dense town in the middle;
- every region has its own ground and trees;
- the story reaches every corner.

What doesn't:
1. **The regions are rectangles.** Old Marrow, Pine Ridge, the Deep Corn and the Low Fields read as squares on the map. On the
   ground their borders are long straight seams, softened only by a 14-pace blend.
2. **The roads are ruled lines** with right-angle turns. There are few paths between them, and the long runs (Route 9 West,
   Lookout Road, the Greyfield lane, the Fen road) are two to four screens with nothing on them.
3. **Big empty fields.** The west fields between the farm and Greyfield, the Low Fields' grid and the square of crop round the
   Deep Corn's maze are open grass with little to find.
4. **Landmarks don't pull you on.** The tall things (the water tower, the fire lookout, the drowned steeple, the dam, the
   windpump, the hollow tree) are not framed by a road's end or a gap in the trees, so you never see the next place from this one.
5. **The map screen draws the ground, not the places.** Every sample of terrain and every tree is drawn small, so the map is a
   busy green-brown texture. The names sit on tags, the places are tiny sprites, and the regions show as colour blocks with
   straight edges.

What Sun Haven's maps do well (studied, measured, not copied):
- one central hub where the roads meet;
- districts parted by terrain (rivers, cliffs, belts of forest), never by straight lines;
- roads that curve and fork, with a junction about every two screens;
- a landmark at each road's end or junction, so the next place is in view;
- water as the backbone;
- something to find about every screen of travel;
- forests as walls between districts, with one or two ways through.

Their map screen is an illustrated miniature:
- flat regions with a texture of their own;
- canopy masses at the edges instead of every tree;
- roads as clear tan ribbons with dark edges;
- every place a readable little icon;
- names in a banner face;
- clouds or a frame round the edge.

## 2. Rules for the rebuild (so nothing breaks)

1. **The coordinate frame stays.** World units, bounds (x -310..218, z -200..410) and every anchor below keep their positions.
   This keeps old saves working:
   - pins and the bench are saved by x, z;
   - the farm's tiles are saved by index;
   - the fog is saved packed by its grid's size;
   - land is owned by parcel id with fixed rectangles;
   - quests, cutscenes, NPC routes, bus stops and stations all point at coordinates.
2. **Every place, story location and gameplay need is kept** (section 3). An anchor moves only through the moved-anchors
   table (section 5), with every code reference updated in the same change and a migration for saves that hold it.
3. **What changes is what lies between the anchors:**
   - the borders between regions;
   - the line of roads that no station or stop pins;
   - new paths and shortcuts;
   - terrain features (banks, cliffs, streams, tree belts);
   - fill: points of interest in the empty runs.
4. **Land the player can change is frozen**: the farm's clearing, its tilled grid, every land parcel, the greenhouse and bench
   spots, and every object a save refers to.
   - The new layout runs after the old build, on its own dice, like `regions.js` and `land335.js` (LESSONS "New land and
     fields": the old ground is kept identical; new things are laid round it).
   - `REGS` itself is NOT changed. Adding a region changed `rgAtJ` and moved trees across the valley once. Region keys stay
     the journal's and the save's keys.
   - The new borders are a separate terrain mask that only shapes the ground's blend and the new decor.
   - Check: an object-by-object dump (sprite, x, z) of all player-reachable land, before and after, identical on the farm
     and every parcel.
5. **One layout version for everyone.**
   - The new layout is `S.worldV = 2`. New games start on 2.
   - An old save loads on 2, because the anchors, the farm and the parcels are unchanged. Its fog is re-estimated from the
     places it has seen (`fogEstimate`, as when the map grew before), and its pins stay where they were.
   - In multiplayer both sides must build the same valley. Today the `hello` a guest sends (host.js) carries only its farm
     name and id. It gains the game build and `worldV`. The host answers a guest on another `worldV` with a message to
     update, rather than letting it join a different valley.
6. **Built at the 2x standard, behind `?hd=1` first**, region by region, each judged and shown to the owner, like W0.

## 3. Kept, every one (the anchors)

| Place | Anchor (x, z) | Why it can't move |
|---|---|---|
| Hollow Acre: Grandpa's shack (cabin_s0, then its tiers) | 0, -9.4 | the farm, the save's tile grid, the opening quest (the note on the door), the house upgrades |
| The farm's field and tilled grid | FIELD -5..5, 0..8 | `tiles` saved by index |
| The farm pond, dock and fishing spot | -30, 24.5 (r 7.5) | fishing, the dock |
| The crash site on Route 9 | about -57, 1 | the intro cutscene, the stranded quest |
| The covered bridge on Route 9; the footbridge | -24.5, -2.8; -35, 12.4 | Marrow Creek's crossings, reflections switched off on decks |
| Marrow Hollow: every lot in `TB` (the store, post office, town hall, tavern, church, houses, school), the green, the market, the alley, Church Hill's terrace and stairs | x 20..74, z -42..46 | twelve townsfolk's homes and days, shops, story |
| The graveyard and YOUR GRAVE; the hidden garden | 54..72, -41.6..-33; 66.6, -37.2 | story beats |
| The Crossroads station "Marrow Halt" (the No. 9's end of the line) and the railway down the west side of Mill Road | platform 14.3..16.15, 1.5..9.5; Marrow Halt 14.7, 8.4 | the No. 9 journeys, the train's arrivals |
| Mill Road (x 20) from Route 9 to the Low Fields; the Deep Corn and Low Fields stations | z 181..189, 283..291 | the railway and the bus run along it |
| The Hollow Woods and the hollow tree; the quarry; Black Lake and Lusk's | 108, 14; 128..166, -40..-20; 186, 16 | story, the quarry's mining, fishing |
| Wickham Crossing, its station, the drowned bell, the ferry | x 96..150, z 46..60; station 86..95, 49..50 | ten townsfolk, the bus loop |
| Quill Orchard, the Marsh place, the mill, the Tithe House | 47, 72; -25, 70; 20, ~100; -26, 88 | story, homes |
| Route 9 West: the Pine Rest Motel (the register), the dead cars, the county line | -140, -17; -232, -27; -292, -10.6 | Chapter One beats |
| Greyfield: the Home for Children, its gate, the numbered graves | -205, 52; -205, 62.3; -176, 48 | Chapter Two (the intake book) |
| The Fen: the cutter's hut, the bog | -200, 193; -236, 226 | Chapter Two (what the fen keeps) |
| The Deep Corn: the maze, the scarecrow ring, Harlan's | -26, 196; 44, 150 | Chapter Three (the scarecrow that wears your clothes) |
| The Drowned Village: the reservoir, the steeple, the dam, the dock, the view | 140, 205; 132, 207; 140, 246; 122, 178; 122, 256 | Chapter Two (the drowned street) |
| Pine Ridge: the fire lookout, the ranger's | 150, -150; 168, -139 | Chapter Two (the wheel seen from the lookout) |
| Old Marrow: the roofless chapel and the Covenant's altar, the spring | -30, -128; -20, -104 | Chapter Two (the Covenant) |
| The Weeping Birches: the dolls, the den | -215, -125; -238, -98 | Chapter Two (the dolls) |
| The Low Fields: the windpump and its pond, the plough, the junction, the fallen fence | 63.6, 375.6; 70, 380; 4.25, 334.4; 20, 302; 68.8, 372.6 | land to buy, the windpump |
| Every land parcel, every bus stop, every milestone (`RG_MILES`) | as defined | saves (owned land), the bus, fast travel from milestones |

## 4. The physical world: districts, edges, roads, landmarks, fill

The valley becomes eight districts round one hub. Each has a natural edge, one landmark you can see from the next district,
one secret, and something to gather daily. The hub is **the Crossroads**: Route 9 meets Mill Road at the station, between the
farm and the town. Every road starts there, as in a good farm game's town square, and the station already sits on it.

| District | Edge (replaces the straight line) | Landmark seen from afar | Added (fill, a reason to walk) |
|---|---|---|---|
| **Hollow Acre** (the farm, the creek, the ridge) | Marrow Creek on the west; the ridge's foot on the north (a low cliff with the falls); a belt of woods round the clearing (as in W0) | the oak by the shack; the falls | a path up beside the falls to Old Marrow (a stair, mended for a fee); the pond's reeds and a fishing rock; berry bushes along the lane |
| **The Crossroads** (the hub) | the four roads; the creek's bridge | the station's water tank and signal post | a square at the junction (the bus stop, the notice board, a trough); a signpost that points to every district |
| **Marrow Hollow** | Church Hill's terrace on the north; the river's meadows on the south | the water tower; the church steeple | unchanged inside (its lots are anchors); the town's edges become gardens and allotments instead of open grass |
| **The east road** (the Hollow Woods, the quarry, Black Lake) | the woods as a wall either side of Old County Road, with clearings at the quarry and the lake | the quarry's crane; Black Lake's water through a gap | the road curves round the hollow tree (a clearing you see from the road); a charcoal burners' camp; a lakeside path round Black Lake to Lusk's |
| **Wickham and the river** | the river itself, its banks, the ferry | the chapel's copper roof; the drowned bell's frame | a towpath along the river from Wickham to the mill (the river becomes the south road's twin); fishing jetties; the ferry across to the reservoir shore |
| **The north** (Old Marrow, Pine Ridge, the Weeping Birches) | the ridge: one long escarpment with three passes (the falls stair from the farm, Lookout Road, the motel path) instead of three rectangles | the fire lookout on the skyline; Old Marrow's standing chimneys; the white birches | a ridge trail joining all three along the top; ash flats round the chapel shrinking to grass at the edge; a burned orchard between Old Marrow and the birches |
| **The west** (Route 9 West, Greyfield, the Fen) | Route 9 curving through a belt of woods; Greyfield's iron fence and its brook; the Fen's edge where the ground goes to peat | the Pine Rest's sign; Greyfield's brick chimney; the cutter's hut on stilts | the empty west fields become Greyfield's old allotments and a ruined barn; a boardwalk across the Fen from Greyfield to the hut |
| **The south** (the Deep Corn, the Drowned Village, the Low Fields) | the river on the north; the reservoir's shore and the dam on the east; the windbreak and the stream on the south | the maze's watchtower (new); the drowned steeple; the windpump | the corn round the maze grows in fields of varied shape with hedgerows, not one square; a dam walkway to the reservoir's far shore; the Low Fields' grid becomes fields of different sizes along the stream, with a farmstead ruin and copses |

**Roads.**
- Kept where something pins them:
  - Route 9 through the old valley (the crash site, the bridge, Pruitt's, the town's main street);
  - Mill Road and the railway (the stations);
  - Old County Road's line past the quarry and the lake;
  - the lanes in town and Wickham.
- Bent where nothing pins them:
  - Route 9 West, Lookout Road, the Greyfield lane, the Fen road and the Drowned Village road follow the ground. They curve
    round hills, woods and water, and fork every two screens or so;
  - each fork has a landmark or a sign.
- New ways (footpaths, so the roads stay few):
  1. the falls stair, from the farm to Old Marrow;
  2. the ridge trail, along the top of the north;
  3. the Fen boardwalk;
  4. the towpath, from Wickham to the mill;
  5. the dam walk;
  6. a hedgerow lane from the Low Fields to the Deep Corn;
  7. the lake path round Black Lake.
- Three of these open later and show as "closed" until then (the stair needs mending, the boardwalk is rotten, the dam's
  gate is locked): something to come back for, as a good farm game's map does.

**Density.**
- Something to find about every screen of travel: a point of interest every 20-25 paces along a road, and one per open
  screen off it. Points of interest are:
  - a forage patch;
  - a ruin or a cairn;
  - a shrine (our horror: a ring of stones, a doll in a tree, a grave with fresh flowers);
  - a fishing spot, an ore outcrop, a bench with a view;
  - a note.
- The long empty runs get them first: Route 9 West, the west fields, the Low Fields, the corn.

**Sight lines.**
- Every road's end and every fork faces a landmark, and the tree belts open where a landmark should show. From the
  Crossroads you see the water tower (east) and the lookout on the ridge (north). From the farm you see the falls. From
  Wickham you see the drowned steeple across the water.

**The edges of the world.**
- The valley's outer edge is dark woods: a wall of trees with a few paths that end in signs or fences. The county line on
  Route 9 West is the only road out, and the railway's tunnel in the south.
- The woods' edge is drawn as in W0: back rows a step darker, the dark under them, eyes at night.

## 5. What moves (the moved-anchors table)

Nothing in section 3 moves in this plan. Changes:

| Change | Kind | Quests | Saves | Multiplayer |
|---|---|---|---|---|
| Region borders drawn by terrain, not straight lines | ground blend and decor only; `REGS` and region keys unchanged | none (beats trigger at anchors) | none | both build the same mask (`worldV`) |
| Route 9 West, Lookout Road, the Greyfield lane, the Fen road and the Drowned Village road re-routed (their ends unchanged) | road data in `ROADS`; the bus loop and stations don't use them | the guide arrow and the map's route to the goal are re-checked on the new roads; townsfolk walk on the nav grid (`npcpath.js`), rebuilt from the new ground | a save standing on an old road keeps its spot (it is still ground) | same |
| The seven new footpaths (three closed at first) | new ground, collision, gates | none at first; the three openings become small jobs later (owner's call) | a new flag per opened way (`S.ways`) | each opening is shared on a shared farm |
| Points of interest in the empty runs | new decor, forage, ore | none | forage and ore regrow as today | as today |
| The Low Fields' grid becomes fields of different sizes | ground and hedgerows ONLY outside owned parcels; every parcel's rectangle unchanged | none | parcels by id, unchanged | same |
| The corn round the maze becomes varied fields | the maze itself unchanged | none | none | same |
| The maze's watchtower, the station's water tank, the quarry's crane (new landmarks) | new sprites | none | none | same |

If the owner wants a bigger move (for example the Low Fields brought closer, or the west fields cut down so the valley is
smaller), that is a coordinate change. It would need:
- a migration of every save's tiles, pins, parcels and fog in that land;
- a list of every quest and cutscene that points there.

That is outside this plan unless asked.

## 6. The map screen, redrawn as an illustrated map

Today the paper is the valley's ground sampled at 2.4 paces a pixel (`mapterr366.js`), with every tree and building as a
miniature. The new map is **drawn**, not sampled. Its look is on `plan_mapscreen_mock.png`.

**Layers, back to front:**
1. **Paper and frame.** Old parchment in our palette, darker at the edges. A frame of dark timber with iron corners. Grandpa's
   hand: a few notes in ink in the margins ("don't go in the corn after dark", "she's in the water") and a coffee ring. The
   paper is a picture, like a good farm game's map frame, in our own design.
2. **Regions.**
   - Each district is a flat field of its own colour, with a quiet texture of its own: furrows for fields, ripples for water,
     dots of ash for Old Marrow, peat hatching for the Fen.
   - Their edges follow the new terrain borders, inked with a soft brown line.
   - No ground noise.
3. **Forest masses.** Woods are drawn as canopy: rows of small hand-drawn crowns (three or four tree icons, olive, russet and
   pine) packed along the woods' edges and thinning inward. They are not every tree, so the woods read as walls between the
   districts.
4. **Water.** The river and the creek are blue ribbons with a lighter middle line and a dark bank line. The lakes and the
   reservoir are blue with a ripple pattern and a pale shore.
5. **Roads and paths.**
   - Roads are tan ribbons with a dark ink edge, wider for Route 9 and Mill Road.
   - Footpaths are a dashed line. Closed ways are dashed with a small gate mark.
   - The railway is black with ties.
6. **Places.**
   - Every place has its own little pixel icon, 16-24 px, outlined and lit from the top left like the sprites: the shack
     (its tier), the church, the water tower, the station, the hollow tree, the quarry, the lookout, the steeple in the water,
     the dam, the maze, the windpump, the motel, the Home, the hut, the chapel, the dolls' tree, Wickham's chapel and bell,
     the mill, the Tithe House.
   - Shops show their open sign as today.
   - The town keeps its blocks of roofs, a few icons wide, so it reads as a town.
7. **Labels.**
   - District names in a banner face (Hollow Pixel bold, letter-spaced) on painted ribbons.
   - Place names in the regular face on small tags, never overlapping (as today), fewer when zoomed out.
8. **Live layer (as today).** You and your facing, friends, your goal and the road there, the bus and train with their times,
   the people you've met, the milestones, your pins with notes.
9. **Fog.**
   - The unexplored is blank parchment with the old surveyor's hatching (as today), its edge torn and inked. A place's icon
     and name appear once found or told of (as today).
   - What you can't see yet is still shaped: the districts' outlines show faintly, so the map invites you out.
10. **Legend and compass.** A compass rose in the corner. A small legend that opens from a button: roads, paths, closed ways,
    railway, shops, people, pins.

**Zoom.**
- Two looks: the whole valley (districts, landmarks, names) and close (roads, paths, buildings, people).
- Zoom eases between them as today. The paper is still built once and cached, now from drawn layers instead of terrain
  samples, so it is faster.

**Night and the horror.**
- The map is the same by day. As the story turns, Grandpa's notes appear.
- A red X marks where something happened. Once you know the stories, the Fen and the corn get dark stains.
- No gore on the map.

**Code:**
- `map366.js` keeps its frame, zoom, cards, layers and caching. Its paper is now drawn from the district shapes, road data,
  water data and the icon set.
- `mapterr366.js` is only needed for the woods' and water's outlines (or is replaced by the shapes).
- `mapx.js REGIONS` gains the districts' banner positions.
- `mapfog.js` is unchanged apart from the faint district outlines under the fog.
- Old saves' fog loads on the same grid (same bounds and step).

## 7. Order of work (after approval)

1. The district shapes and the new road and path data, with the guide arrow and the bus checked on them. No art yet: the
   world in today's art with the new layout, captured and judged against today's map.
2. The map screen: the icon set, the region fields, the forest masses, the labels and the frame. Judged beside today's map.
3. District by district at the 2x standard (the farm first: W0 becomes its ground, trees and shack), each judged and shown.
4. The landmarks and points of interest, then the three opening ways as small jobs (owner's call).

Tests at each step:
- the object dump of the farm and the parcels, identical;
- an old save loaded on the new layout (pins, fog, tiles, parcels, quest targets reached by the guide arrow);
- a host on the new build with a guest on the new build, and a guest on an old build refused with a message;
- the phone's frame time with the new map paper.
