# W1 v2: the valley, redesigned

Owner: "I want a full redesign for map layout inspired off the beauty and detail of the layout of Sun Haven. It's fine if it
forces everyone to start over."

This replaces the constrained plan (`LAYOUT_PLAN.md`, W1 v1). The coordinate frame, the anchors and the parcels are no longer
fixed, and old saves may be given up. Everything else is kept:
- every place, person and story location;
- every quest, cutscene, festival and gameplay need;
- the horror story's logic of near and far, hidden and opened later.

The ground is new. It is a plan for approval: **nothing is built until the owner approves it.**

**The drawings** are in `judge/world_w1_v2/`, all drawn from the same data (`world/w1v2_world.py`) by `world/w1v2_render.py`
and `world/w1v2_sheets.py`:

| File | What it shows |
|---|---|
| `world_overview.png` | the whole valley, painted at 4 px a pace |
| `close_farm.png` | Hollow Acre at 16 px a pace |
| `close_crossroads.png` | the Crossroads at 20 px a pace |
| `close_town.png` | Marrow Hollow and Church Hill at 12 px a pace |
| `close_oldmarrow.png` | Old Marrow and the falls (a wild district) at 10 px a pace |
| `close_drowned.png` | Wickham Crossing and the Drowned Village (a wild district) at 10 px a pace |
| `mapscreen.png` | the new map screen |
| `today_vs_new.png` | today's valley beside the new one |

These are layout paintings: the shape of the land, where everything stands, what you see from where. They are not the game's
art. The game's art is W0's standard (`STANDARD.md` §12) at 64 px a pace. Sun Haven was studied for layout only (scratchpad,
never in the repo). No shape, road, building or icon of theirs is used.

## 1. The valley in one look

A bowl under a northern escarpment, about **288 x 256 paces**: 14 desktop screens across and 23 down. That is a quarter of
today's 528 x 610, so every screen has something on it.

**Elevation, five levels:**

| Level | Where |
|---|---|
| 3, the high plateaus | Old Marrow (north middle); Pine Ridge (north-east) |
| 2, the escarpment | the north band: the Weeping Birches on its western shoulder |
| 1, terraces and hills | the farm's terrace; Church Hill; Greyfield's rise; the eastern hills (the Hollow Woods, Black Lake, the quarry floor); the reservoir's eastern hills; the southern rim |
| 0, the valley floor | the Crossroads, the town, Wickham, the Deep Corn |
| -1, the low ground | the Fen's basin (south-west); the Low Fields under the dam (south) |

Every drop is a stone face with a ragged grass lip and fallen boulders at its foot. Every way that crosses one climbs it:
- by a ramp cut into the face;
- by stone steps (the paths);
- by switchback stairs: the falls stair to Old Marrow, the lookout stair to Pine Ridge, the stair up Church Hill.

**Water is the backbone.**
- **The Marrow River** rises at Old Marrow's spring. It falls off the plateau and off the escarpment beside the farm, runs
  under the covered bridge at the Crossroads, passes the mill and the town's meadows, and comes out at Wickham into the
  reservoir.
- **The reservoir** is held by the dam. Its spillway falls into the Low Fields' stream.
- **Black Lake's stream** falls from the eastern hills past Wickham's chapel.
- **Greyfield's brook** falls twice into the Fen.
- **The Fen** is black pools.
- **The ponds:** the farm pond, the Low Fields pond, the falls' plunge pool.

**The ways.**
- **Route 9** crosses the valley west to east. It comes in from the county line, passes under the farm's terrace (the crash
  site), crosses the covered bridge, and becomes Main Street. Then it climbs into the eastern hills to Lusk's and leaves to
  the east.
- **Mill Road** runs south from the Crossroads to the Low Fields.
- **Two railway lines** run from Marrow Halt:
  - the south line, past Deep Corn and Low Fields stations to the tunnel in the southern rim;
  - the east branch, along the river's north bank to Wickham station.
- **The lanes** fork about every two screens, each fork with a landmark or a sign:
  - the farm lane;
  - the Greyfield lane;
  - the Birches lane;
  - the quarry lane;
  - the Black Lake lane;
  - the shore road to the dam;
  - the corn lanes;
  - the Low Fields lanes.
- **The footpaths and shortcuts:**
  - the footbridge from the farm straight to town;
  - the ridge path from the Birches to Old Marrow;
  - the lake path round Black Lake;
  - the Fen boardwalk;
  - the dam walk;
  - the ferry.

**Sight lines.** Each road's end faces a landmark:
- from the farm: the falls, and the church steeple across the river;
- from the Crossroads: the water tower up Main Street, and Old Marrow's lip and the falls up the river;
- from Wickham: the drowned steeple across the water;
- from the corn: the maze's watchtower and the windpump;
- from everywhere: the fire lookout on the skyline.

## 2. The districts

Each district has its own ground, trees and edge. Each also has a landmark you can see from the next district, something to
find, and its story places. Story beats keep their chapter gates exactly as today (`regionstory.js`: a beat opens at its
chapter, wherever its place now stands). The **closed ways** below are proposed physical gates, for the owner to decide;
nothing in the story depends on them.

**1. Hollow Acre (the farm).** A terrace (level 1) under the escarpment, with the river's two falls on its east side.
- **What's there:**
  - Grandpa's cabin (cabin_s0, then its tiers) in a yard of trodden earth;
  - the shed, the well, the big oak, the woodpile, the flower beds;
  - the fenced plots and the scarecrow; the hay;
  - the pond with its dock and reeds;
  - a belt of mixed woods on the west, the birches above;
  - the lane down a ramp to Route 9.
- **Story:** the opening (the note on the door), the house upgrades. The crash site is just below on Route 9, as today.
- **Ways out:**
  - the lane;
  - the footbridge path east to town;
  - the falls stair up to Old Marrow (closed until mended: proposed).

**2. The Crossroads (the hub).** On the valley floor where Route 9 meets Mill Road.
- **What's there:**
  - Marrow Halt (the No. 9's end of the line) with its platform and water tank;
  - the railway junction;
  - Pruitt's;
  - the signpost to every district; the bus stop;
  - the covered bridge just west over the river.
- **Story:** the No. 9's journeys and the train's arrivals, as today.

**3. Marrow Hollow (the town).** On the valley floor east of the Crossroads. Its north side is Church Hill, a terrace
reached by a stone stair.
- **Main Street (Route 9):**
  - the store, the post office, the town hall with its clock, the tavern;
  - lamps along the street.
- **The square:**
  - a cobbled ring round the green, with the long-dry fountain;
  - the market stalls;
  - the water tower beside it.
  - The festivals keep their ground: the Harvest Market, the Pumpkin Weigh-in, the Lantern Dance and the Hollow Fair.
- **The lanes south:** the houses with their picket fences, and the school.
- **Church Hill:**
  - the church; the parsonage;
  - the graveyard, with YOUR GRAVE in it;
  - the hidden garden behind the parsonage.
- **People:** the twelve townsfolk keep their homes and their days on the new lots.
- **Quill Orchard:** rows of apple trees at the town's south-east edge, on the way to Wickham.

**4. Wickham Crossing.** A waterside village on the reservoir's north shore, where the river comes out.
- **What's there:**
  - the waterfront lane: the inn, the houses, the drowned bell's frame, the boats, the dock;
  - the chapel with its copper roof, above the stream's fall;
  - the station at the end of the east branch.
- **People:** the ten townsfolk keep their homes and days.
- **Festival:** the Lantern Float is held along this north shore, either side of the dock, as it is written.
- **The ferry** crosses to the drowned village's landing.

**5. The Drowned Village.**
- **What's there:**
  - the reservoir;
  - the old church's steeple standing in the water, with roofs breaking the surface;
  - the drowned street's houses, seen under the water;
  - the landing;
  - the dam at the south end, with its walkway, spillway and gatehouse.
- **Story:** Chapter Two (the drowned street).
- **Ways:** the shore road along the west side; the dam walk to the east shore (the gate is locked: proposed).

**6. The Hollow Woods and Black Lake.** The eastern hills (level 1) of oak, russet and pine. Route 9 climbs into them.
- **What's there:**
  - the hollow tree in its clearing, off the road;
  - the charcoal camp;
  - Black Lake, with the lake path round it;
  - Lusk's.
- **Story:** the hollow tree beats; fishing.

**7. Pine Ridge and the quarry.** The north-east plateau (level 3) of dense pine.
- **What's there:**
  - the fire lookout on the skyline, reached by the switchback stair from Route 9;
  - the ranger's cabin;
  - the quarry on its own floor, with terraces, a pool, the crane and the mine.
- **Story:** Chapter Two (the wheel seen from the lookout); the quarry's mining.

**8. Old Marrow.** The burnt plateau (level 3) north of the farm.
- **What's there:**
  - ash ground with green coming back in drifts;
  - dead trees, charred stumps and rubble;
  - the standing chimneys over their foundations;
  - the roofless chapel (the Covenant's altar);
  - the spring where the river rises, and the river's two falls over the plateau's lip and the escarpment.
- **Story:** Chapter Two (the Covenant).
- **Ways:** the falls stair from the farm (proposed closed); the ridge path from the Birches.

**9. The Weeping Birches.** The escarpment's western shoulder (level 2): a pale, gold birch wood.
- **What's there:** the dolls in their clearing; the den; the lane down to Route 9 West.
- **Story:** Chapter Two (the dolls).

**10. Route 9 West.** Dry grass between the west rim and Greyfield.
- **What's there:** the county line sign; the dead cars; the Pine Rest motel; the dead oak where you crashed, under the
  farm's terrace.
- **Story:** Chapter One (the register, the stranded quest, the intro drive).

**11. Greyfield.** A rise (level 1) south of Route 9 West.
- **What's there:**
  - the Home behind its iron fence and gate;
  - the numbered graves;
  - the brook that falls into the Fen;
  - the lane from Route 9.
- **Story:** Chapter Two (the intake book). The gore rules hold: nothing tied to children gets gore, on the ground or on the
  map.
- **Ways:** the Fen boardwalk starts at its south gate (rotten: proposed closed).

**12. The Fen.** The south-west basin (level -1): black pools, willows and dead trees.
- **What's there:** the cutter's hut on its island; the boardwalk.
- **Story:** Chapter Two (what the fen keeps).

**13. The Deep Corn.** The valley floor south of the river.
- **What's there:**
  - fields of corn of different shapes, with hedgerows;
  - Harlan's farm and barn;
  - the maze, with the scarecrow ring and a watchtower;
  - Deep Corn station;
  - the mill on the river;
  - the Marsh place;
  - west of the corn, in a clearing in the woods, the Tithe House (the Tithe).
- **Story:** Chapter Three (the scarecrow that wears your clothes); the Tithe.

**14. The Low Fields.** The low ground (level -1) under the dam and the southern rim.
- **What's there:**
  - the land to buy, as fields of different sizes with hedgerows;
  - the windpump and its pond; the plough;
  - a farmstead ruin;
  - Low Fields station;
  - the railway's tunnel out through the rim;
  - the dam's spillway falling in.
- **Gameplay:** land to buy keeps its parcel ids; the parcels get new rectangles.

**The world's edge** is dark woods on every side, as in W0: the back rows a step darker, and eyes at night. There are two ways
out: the county line on Route 9 West, and the tunnel.

## 3. The map screen

`mapscreen.png` is the same valley, drawn as a map in a timber frame with iron corners. On it:
- **district banners**;
- **place tags**, kept clear of each other (a tag moves aside or waits for zoom);
- **the compass**;
- **the legend**, on the unwalked parchment;
- **the fog**: hatched parchment with a torn, inked edge;
- **padlocks** where a way opens later;
- **two of Grandpa's notes** pinned on, and his red X on the maze;
- **your mark**.

Today's live layer is kept: you, friends, your goal and its road, the bus and the train, people met, milestones, your pins.

**Code.** `map366.js` keeps its frame, zoom, cards and caching. Its paper is drawn from the valley's data (the levels, water,
roads, districts and places), not sampled from terrain, so `mapterr366.js` and its shipped samples go. The notes' wording is
a placeholder for the writer.

## 4. Build and migration

**Scale.**
- 288 x 256 paces. A pace stays one world unit (32 game px, 64 art px at 2x).
- The valley is laid so the cabin keeps its spot near the origin: world x = tile x - 80, z = tile y - 81.4. The bounds become
  x -80..208, z -81..175.
- The farm's own systems (FIELD, the tiles grid, the greenhouse, the bench) keep their local frame. Their rectangles are set
  again for fresh saves.

**Source files that hold coordinates and must change.** Seventy of the 304 files in `src/` hold literal world positions.
Rather than editing seventy files by hand, first add one table, `PLACES` (`place2.js`): every place's name and x, z. Then
change each file to read it.

| Group | Files |
|---|---|
| Ground, buildings and collision | `world.js`, `expand.js`, `town.js`, `newtown.js`, `wickham.js`, `wick2.js`, `world379*.js`; a new terrain module for the levels, faces, ramps, stairs, water and bridges |
| Regions and their story | `regions.js` (`REGS`, `RGP`, `RG_MILES`, `RBLOCK`), `regionstory.js`, `rgplaces.js`, `rgnight.js`, `rgcount.js`, `rgfest.js` |
| Quests, cutscenes and chapters | `story.js`, `story337.js`, `w4ch1.js`, `w4ch2.js`, `w4ch3d.js`, `w4ch3g1.js`, `w4ch3g2.js`, `leads.js`, `guide.js`, `guides314.js`, `progress.js`, `heartstage.js`, `heartmae.js`, `darkpath.js` |
| People | `routines.js`, `social.js`, `folk2.js`, `homesdress.js`, `npcpath.js` (the nav grid is rebuilt from the new ground) |
| Stations, bus and train | `transit341.js` (`T41_STATIONS`), `transit380.js`, `rail380.js`, `n9trip.js`, `n9day.js`, `n9rooms.js`, `n9nrooms.js`, `n9consist.js` |
| Land and the farm | `land.js`, `land335.js`, `land335_main.js` (`LAND_PARCELS`: ids kept, rectangles new), `farm.js`, `farm339.js`, `housex.js`, `interior.js`, `buildmode.js`, `place.js` |
| Shops, festivals and the rest | `shops.js`, `stores330*.js`, `econ.js`, `empire.js`, `bizwar.js`, `bizx.js`, `butchery.js`, `fest324.js`, `festival.js`, `ambient.js`, `stage.js`, `hands333.js`, `growguide.js`, `mpworld.js` |
| The map screen | `map366.js`, `mapx.js` (banner positions), `mapfog.js` (new grid size), `mapmarks.js`, `mappop.js`; `mapterr366.js` removed |

`ending_story.js` also holds positions. It is not this job's to touch: its owner maps it from `PLACES`.

**The save.**
- `saveData` writes `v: 2` and `S.layoutV = 2`. (`S.world` is already the multiplayer settings, so the key is a new one.)
- Today `readSave` accepts only `v === 1`, so an older build ignores a new save; nothing half-loads.
- An old save on the new build: the title says the valley was rebuilt and offers a fresh start. That start keeps the
  character's look and name (`S.look`) and the settings, and nothing tied to the old ground:
  - not the tiles, parcels, pins, fog or quest state.
- The old save is kept aside under a backup key, not deleted, so it is never lost.

**Multiplayer.**
- Today the `hello` a guest sends carries only its farm name and id. It gains `layoutV` and the game's build.
- A host on the new valley answers a guest without `layoutV: 2` with a message to update, instead of a snapshot.
- A new guest that gets a snapshot from an old host tells the player the host needs to update.
- Both players then always build the same valley.

**The order of work, after approval.**
1. **The terrain module.** The levels, faces, ramps and stairs, water and bridges, walking and collision, and `PLACES`. The new
   valley is built in today's art behind `?v2=1`, walked end to end, and judged against these paintings.
2. **The move.** Every file in the table reads `PLACES`. NPC days, bus and train routes, the guide arrow, cutscenes and
   festivals are re-run on the new ground.
3. **The save v2, the fresh start and the multiplayer gate.**
4. **The map screen** drawn from the data.
5. **Art at the 2x standard, district by district**, the farm first, each judged and shown. These are new kinds of thing:
   - cliffs and their lips;
   - falls; bridges; stairs; the dam;
   - the steeple and the drowned roofs;
   - the dense small things: flowers, stones, logs, stumps, ferns, reeds, lilies, rubble.
   STANDARD §12's "nothing stamped" applies to all of it.

**The rough size of the work.**

| Step | Worker sessions |
|---|---|
| 1. the terrain module | 3-4 |
| 2. the move | 8-12, the biggest and riskiest |
| 3. the save, the fresh start and the multiplayer gate | 1-2 |
| 4. the map screen | 2 |
| 5. the art | 15-25 across the artists |
| QA (every quest, cutscene and festival walked, the phone's frame time) | about 3 |

That is 30-45 sessions in all. The new valley is playable in today's art after about 15 of them.

**Checks at each step.**
- Every place in `PLACES` is reachable on foot from the cabin. A path search on the nav grid reports any that are not.
- Every quest target, bus stop and station is on walkable ground.
- No two buildings overlap, and nothing stands on a face or in water.
- Old saves get the fresh-start card, and the look and name carry over.
- A new host refuses an old guest, with a message.
