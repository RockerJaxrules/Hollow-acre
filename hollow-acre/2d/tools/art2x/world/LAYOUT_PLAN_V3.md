# W1 v3: the valley (vast, alive, every district its own)

**APPROVED (owner, Dec 6)** as the layout to build, in its turn (P4 of the approved order), not now. The flags in §6 are
answered:
1. Far sightlines by **(a)** camera pull-back moments (the cold open, the drive in, the lookout; the approved story also
   uses one for Harvest Night's ring and the November epilogue) **and (b)** light and sound (the 3 a.m. bell heard; the
   No. 9 heard, and its lit windows seen where the ring runs near the farm's north slope). The farm does not move.
2. The Deep Corn's edges are walkable with things to find before ch. 12; the corn turns you back after a few paces.
3. The Fen and Greyfield move east of the river.
4. Black Lake becomes the reservoir over the drowned village (one place).

The story bible it was built round (`docs/STORY_V2.md`) is approved too, and now carries these answers.

**Why v3.** The owner rejected v2: "I think it doesn't really capture the uniqueness, aliveness, terrain and vast open world
need and beauty as Sun Haven." The brief for v3:
- vast, not small;
- every district a biome you know from one screenshot;
- real terrain drama;
- alive;
- beautiful in the game's own view.

**Built round the new story.** It is designed round the story bible draft (`docs/STORY_V2.md`, not yet approved):
- §0 the story;
- §11 how the valley opens;
- §12 the 34 places and 7 sightlines.

The places are data, so the story can still move, add or drop them. The study behind this design is `WORLD_STUDY.md`.

**This is a plan. Nothing is built until the owner approves it.**

## The drawings (`judge/world_w1v3/`)

| File | What it is |
|---|---|
| `postcard_farm.png` | Hollow Acre at golden hour: the farmhouse with its lamp lit, the Acre's low rise with its eight stones, the Hollow on its post with crows on the crossbar, the field, the corn wrapping the Acre's east side |
| `postcard_falls.png` | the falls off Old Marrow's plateau: the burnt plateau on top, a natural rock face with caves, the river dropping into spray with a faint rainbow, the falls stair under its rockfall, Thorne's quarry stepping down, Maud's hut, a heron, a deer |
| `postcard_square.png` | the town square at dusk, laid for the Harvest Supper: long tables under strings of lamps, the dry fountain, the chalk seating board, Main Street with Coyle's store, Church Hill and its bell tower |
| `postcard_lake.png` | Black Lake at dusk: the drowned spire standing in the water, roofs under the surface, Nan's ferry house and dock, the ferry going out with its lamp, paper lanterns on the water, lanterns along the north shore |
| `postcard_fen.png` | the Fen in mist: boardwalks over black water (a stretch broken), white dead trees, lights over the water, the cutter's hut on stilts, Greyfield Rest's chained gate |
| `postcard_rim.png` | the drive in: Route 9 at the rim's pull-off, the valley far below in haze, the road's ramp down the face, the No. 9 on its viaduct |
| `world_overview.png` | the whole valley painted as an illustrated world |
| `mapscreen.png` | the new map screen: Everett's hand-drawn map |
| `sightlines.png` | the story's sightlines and gates, checked |
| `today_vs_new.png` | today's valley and the new one at the same scale |

How they are made:
- The postcards are 2560 x 1536 art px, the same frame as W0: two desktop screens across and two down. They use the game's
  real 2x scale and W0's approved kit (`postcards.py`), plus new 2x parts:
  - `pc2x.py`: natural rock faces, falls, foam, flow, mist, smoke, light shafts and grades;
  - `pcsprites.py`: buildings, birches, dead and burnt trees, the steeple, the fountain, stalls, lamps, critters.
- The overview, the map screen and the sightlines are drawn from the data by `w1v3_render.py` and `w1v3_sheets.py`; the data
  is in `w1v3_world.py`.
- People are the player sprite's frames standing in for townsfolk.
- The critters (crows, rabbits, deer, heron, frogs, a cat) are first drafts.
- No critic has seen any of this yet.

## 1. The valley in one look

**Size.** It is **600 x 640 paces**, larger than today's 528 x 610 and over four times v2's 288 x 256. That is about 30 x 58
desktop screens.

**Shape.** The valley is a bowl. A rim of high, dark woods runs right round it, and **the No. 9's line runs on top of the
rim**, a ring that never leaves the valley. The ring has:
- the viaduct over the Birches' ravine;
- two tunnels;
- **Marrow Halt** on the east rim, reached by the rim road;
- **the Unlit Halt** on a dead spur running out into the dark.

**The north.** Old Marrow's burnt plateau juts in from the north rim.
- The Marrow River rises at its spring and falls off its lip into a plunge pool.
- Beside the falls are the falls stair and Thorne's quarry.
- The river runs south-east past the corn and the town, and under the Wickham bridge.
- It ends in **Black Lake**, the Company's reservoir over the drowned village.
- Below the dam, the outflow crosses the Low Fields and is swallowed by **the Sink**.

**The middle.** **The Acre**, the Hollow's hill, sits near the middle:
- the farm faces it from the north;
- the Deep Corn wraps its east side;
- the roads run round the corn and the Acre like a wheel, with spokes out to every district (sightline 5).

**Levels.** There are six:

| Level | Where |
|---|---|
| 3 | the rim, and Old Marrow's plateau |
| 2 | the slopes under the rim (the Weeping Birches, the Pine heights) |
| 1 | the Acre, Church Hill, the west rise, Black Lake's east bank, the quarry's rim |
| 0 | the valley floor |
| -1 | the Fen's basin, the Low Fields |
| -2 | the Sink's throat and the quarry's pit |

Every drop is a rock face with a grass lip, ledges, moss and fallen boulders at its foot (`postcard_falls.png`). Every way
that crosses a drop climbs it by a ramp, a stair or switchbacks.

**How v3 answers the owner.**

| The owner said | v3 |
|---|---|
| uniqueness | 15 districts, each a biome with its own palette, ground, trees, buildings, creatures and sound, and one signature silhouette you know from one screenshot (§2). The study measured that the reference keeps its areas apart by structures and silhouettes, so ours do both: silhouette and hue |
| aliveness | life planned per district: day life, night life, the horror's life, and things that move (§4). The postcards show crows, deer, a heron, rabbits, frogs, a cat, people, smoke, mist, flowing and falling water, lanterns and fireflies |
| terrain | a rim all round with faces, a plateau with a waterfall and caves, a quarry pit and a sinkhole stepping down, terraces, ramps and stairs, a viaduct, islands, a dam and its spillway, rapids under the falls (§5) |
| vast open world | bigger than today, with long views at the set pieces (the rim, the falls, the lake, the lookout) and something on every screen (§3) |
| beauty | judged in the game's own view: six postcards at real scale. Each is composed like the reference's set pieces: one lit focal thing, a dark frame, a way leading in, and a shaft or pool of light |

## 2. The districts

Each entry gives:
- **look:** the one-screenshot identity;
- **ground and flora;**
- **built:** what is built there;
- **terrain;**
- **story:** chapters and places from STORY_V2;
- **opens:** STORY_V2 §11.

The life in each district is in §4.

**1. Hollow Acre (the farm).** *Honey light on green; the farmhouse facing the Acre; the scarecrow on its post.*
- **Ground and flora:** the warmest greens in the valley, russet oaks, a big oak by the house.
- **Built:**
  - the farmhouse, its lamp window facing the Acre;
  - the hen barn, the shed, the well, the woodpile;
  - the field, fenced;
  - the shipping box, the mailbox and the HOLLOW ACRE sign at the lane's end.
- **Terrain:** the woods behind it climb to the Birches' slope.
- **Story:** all chapters; the farmhouse, the yard, the field and the lane.
- **Opens:** from day 1.

**2. The Acre.** *A bare low rise never ploughed: eight stones round it, one post on its crown.*
- **Ground:** pale dry grass nobody mows, wildflowers round its foot, the bounds path worn round it.
- **Built:** the post; the share stone at its foot.
- **Terrain:** a rise of one level with a bank on its near side.
- **Story:** ch. 2 (Walking the Bounds), ch. 3 and ch. 12 (the town stands round it with lamps).
- **Opens:** seen on day 1; walked in ch. 2.

**3. The Deep Corn.** *A gold-brown sea of corn taller than you, with the wind running across it in waves.*
- **Ground and flora:** corn plants (each its own, `corn_stalk`) in rows, and the maze in its heart.
- **Built:**
  - lamp hooks along its edge, for ch. 12;
  - a watchtower over the maze.
- **Story:** ch. 4 (a nightmare) and ch. 12.
- **Opens:** in ch. 12. It is the Hollow's, and **closed** till then: the corn closes behind you and you come out where you
  went in.

**4. Marrow Hollow (the town).** *Slate roofs and ochre walls round a cobbled square, with lamps strung over it.*
- **Ground:** cobbles worn in the middle, weeds in the joints, picket fences, planters.
- **Built:**
  - **Main Street (Route 9):** Agnes's (its porch light always on), Coyle's store (its back window toward the corn, the
    Coyles' rooms above), the post office, Dunn's office, the town hall, the tavern, Bell's Feed, Pruitt's garage;
  - **the square:** the dry fountain, the Supper's long tables, the chalk board, stalls, lamp strings;
  - **the lanes:** the forge, Cora's school, Nell's yard, the millpond with Otto's dock and bait shop;
  - **Church Hill**, up a stone stair: the church and its bell tower, the parsonage, the churchyard with its wall for crows.
- **Story:** ch. 1, 2, 4, 10 and 11, and the festivals.
- **Opens:** from day 1. The vestry opens in ch. 11.

**5. Wickham Crossing.** *A lamp on every post all night, the chapel bell, the river.*
- **Built:**
  - the Lantern Inn (your room), Dr Ashby's surgery, the chapel with its bell, the noticeboard;
  - the Wickham bridge, out in the flood and then rebuilt with Nell (two states).
- **Story:** ch. 5.
- **Opens:** in ch. 4-5, by the bridge.

**6. Greyfield Rest.** On the Fen's edge, past Wickham.
- **Look:** a brick house behind a wall, its iron gate chained.
- **Built:** the register in the office, and an escape through the cellar. It held adults only.
- **Story:** ch. 5.
- **Opens:** with Dr Ashby's key.

**7. The Fen.** *Black water, white dead trees, boardwalks into the mist, lights that move.*
- **Ground and flora:** peat in teal-grey, sedge, lilies, reeds, bone-white dead trees (`dead_tree(bone=True)`).
- **Built:** a boardwalk on posts, with one stretch gone; the cutter's hut on stilts.
- **Terrain:** a basin one level down, drained by a stream to the river.
- **Story:** the way to Greyfield, and optional stories.
- **Opens:** with Wickham.

**8. Black Lake and the drowned village.** *Indigo water with a church spire standing in it; the dam.*
- **Built:**
  - Nan's ferry house with its loft, the dock, the ferry;
  - the north shore, where the Lantern Dance is held;
  - the drowned street and church under the water, the spire above it and roofs breaking it;
  - islands;
  - the Company dam, with its walkway and spillway.
- **Story:** ch. 2 (the north shore) and ch. 6.
- **Opens:** the north shore from ch. 2; the water once Nan will row (her rope mended, her lamp full).

**9. The falls and Thorne's quarry.** *The river dropping off the plateau into spray; pale stepped stone.*
- **Built:**
  - the falls stair beside the falls, buried by a rockfall;
  - the quarry's benches, crane and pool;
  - Maud's hut;
  - caves in the face.
- **Story:** ch. 3 (optional mining) and ch. 7.
- **Opens:** the quarry in ch. 2-3; the stair in ch. 7 (you mine through with Maud).

**10. Old Marrow.** *Black trunks on grey ash, fog, nine footings, a stone with words on it.*
- **Ground and flora:** ash with soot and green coming back in drifts; burnt trees with ember seams.
- **Built:** the nine house footings, Josiah Hollow's hearthstone, the Covenant stone, the spring, and the lookout at the
  plateau's lip over the whole valley.
- **Story:** ch. 7 (rule 7: fog).
- **Opens:** in ch. 7.

**11. The Weeping Birches** (an optional wild). *White trunks in pale gold, close together, dolls in the branches.*
- **Flora:** birches drawn their own way (`birch`): white bark with black lenticels, gold crowns that let the light through.
- **Terrain:** the north-west slope. The Birch Run falls through it past the farm.
- **Built:** the viaduct over its ravine is on the rim above.
- **Story:** none required. It is a place for side stories and gifts' owners.

**12. The Pine heights** (an optional wild). *Dark blue-green spires under the rim.*
- **Built:** the ranger's cabin. Marrow Halt is on the rim above.

**13. Route 9 West.** *Dusty grass, the motel's sign, the road that turns back on itself.*
- **Built:** the Pine Rest (Room 6 is free for a side story), the dead cars, the county-line sign where the road loops.
- **Story:** ch. 1.
- **Opens:** the county line opens only in the good ending.

**14. Quill Orchard** (a want). *Twisted apple trees gone wild, windfalls in long grass.*
- **Built:** the cider house in ruins.
- **Story:** the Pumpkin Weigh-in, if the fair moves there.

**15. The Rot and the Sink** (an optional wild; see flag 5). *Red-brown dead wood, fungus in rings, the Sink that drinks the
river.*
- **Terrain:** a sinkhole stepping down two levels, rotten pumpkins on vines at its bottom, an old mine adit.

**16. The Low Fields.** *Open straw fields under the dam, hedgerows, a windpump.*
- **Built:** the farmland to buy, as fields of different sizes; the dam's outflow running across them.

**The rim (all round).** *Dark woods on high ground; the No. 9 on its line.* It holds:
- the ring line, the viaduct and two tunnels;
- Marrow Halt (station house, platform, signal box);
- the Company gate on the rim road;
- the Unlit Halt's dead spur.

The rim and Marrow Halt open in ch. 8 with Dunn's key.

## 3. Vast, and never empty

**A screen is 20 x 11 paces** (desktop) or 12 x 26 (phone, upright).

Every screen gets something to find or do. The study measured about 15-25 things on a wild screen and 30-40 on a town
screen. Each district's data carries its points of interest:
- forage and fishing spots;
- a ruin or footing;
- a gift's owner;
- a bench with a view;
- a shrine (a doll in a tree, fresh flowers on an old grave);
- a cave;
- an island.

Each also carries its small things in clusters, by its own rules (`decor` in the renderer):
- flowers at tree feet;
- rock families under faces;
- mushroom rings;
- reeds on the banks;
- lilies on still water;
- rubble and new shoots on burnt ground.

**Landmarks pull you on.** Each road ends at, or forks toward, a landmark: the falls, the church tower, the windpump, the
crane, the spire, the watchtower over the corn, the viaduct.

**Long views** are set pieces where the camera may pull back for a moment, as the reference does at its viewing points:
- the rim's pull-off (the drive in);
- the Old Marrow lookout;
- the falls' pool;
- the north shore at dusk.

## 4. Alive: the life in each district

Shared by every district:
- the townsfolk on their routines;
- wind in the grass and trees, falling leaves;
- the day's light and weather;
- the Hollow's rules as the story has them.

| District | By day | At dusk and night | The horror's life | Moving things and sound |
|---|---|---|---|---|
| Hollow Acre and the Acre | hens, Tuck (if added), rabbits at the field's edge, crows on the post | fireflies over the field, the lamp in the window | the scarecrow's head turned toward the house; prints in the dew; crickets that stop | chimney smoke, the well's creak, wind in the corn |
| The Deep Corn | crows lifting together | — | stalks moving where nothing is; a hum; your name said from inside | the corn's waves (drawn as bands of light running across) |
| Marrow Hollow | 4-8 people on a screen, a cat on a step, pigeons on the square | lamps strung over the square, lit windows | the bell at 3 a.m.; porches lit as walls | smoke from every chimney, the fountain's still water, voices |
| Wickham | boats, the ferryman, washing on lines | a lamp on every post all night | voices in Wickham (ch. 5) | the chapel bell on the hour, the river |
| The Fen | herons, frogs, dragonflies | will-o'-wisps (green lights that drift) | the boardwalk creaks behind you; a light that keeps pace | mist banks crawling, bubbles in the black water |
| Black Lake | fish rising, a heron, ducks on the islands | lanterns on the shore and paper lanterns on the water | the reflection that moves (rule 6); the bell under the water | ripples, the spillway's roar, the ferry's oars |
| The falls and the quarry | swallows round the spray, a deer drinking | — | something in the caves | the falls, foam, a rainbow in the spray, rapids |
| Old Marrow | crows only, nothing else | embers in the ash | fog banks (rule 7) | fog rolling, wind with no birdsong |
| The Weeping Birches | a woodpecker, deer | — | dolls that face you; whispering in the leaves | gold leaves falling all day |
| The Pine heights | owls by day, squirrels | — | eyes at the treeline | wind in the pines |
| Route 9 West | a hawk over the dry grass | the motel's sign buzzing | the road turning you back | dust devils, a car radio playing in a dead car |
| Quill Orchard | wasps at windfalls, a fox | — | an apple bitten while you weren't looking | windfalls dropping |
| The Rot and the Sink | flies, beetles | candle-eyes in the dark wood | the Sink breathing | mist rising from the Sink |
| The Low Fields | the windpump turning, sheep, rooks | — | a scarecrow in every field, one too many | the windpump's clank, hedges in the wind |
| The rim | — | the No. 9's lit windows passing at 2 a.m. | the ghoul's train, its whistle | the train's smoke and sound |

## 5. Terrain drama: the set pieces

| Set piece | What it is |
|---|---|
| The falls | off Old Marrow's lip: a drop of three levels, caves either side, the falls stair cut into the face, rapids below |
| Thorne's quarry | a pit stepping down four benches to a pool, with a crane on its rim |
| The Sink | a sinkhole stepping down two levels that swallows the outflow |
| The rim | faces all round, with Route 9's ramp down the west face and the rim road's switchbacks to Marrow Halt |
| Church Hill | a terrace with a stone stair from the square |
| The Acre | a low rise with a bank |
| Black Lake | islands, the drowned village, the dam with its spillway falling into the Low Fields |
| Bridges | the Wickham bridge (two states), the viaduct, the Fen's boardwalk, footbridges over the Birch Run |

The rope bridge sprite (`rope_bridge`) is ready for a gorge if the story wants one: for example, the way from the Pine
heights to Old Marrow.

## 6. The story's needs, and what fights the brief

**Every place on the §12.2 list has a spot.** The table `STORY` in `w1v3_world.py` gives each place id its position. They are
records, so a place moves by editing one line, and the overview, the map and the checks follow.

**Gates.** Every §11 gate is an obstacle in the world:

| Gate | What stands in the way |
|---|---|
| Wickham | the bridge out |
| Greyfield | a chained gate |
| the lake | Nan won't row |
| Old Marrow | the rockfall on the stair |
| Marrow Halt | the Company gate on the rim road |
| the corn | it closes behind you |
| the county line | the road turns back |

They show as padlocks on `sightlines.png` and on the map.

**Sightlines, checked against a top-down screen** (`sightlines.png`). The check counts a pair as seeing each other when both
fit on one desktop screen: 20 paces across and 11 down.

| Sightline | Result |
|---|---|
| 1. The lamp window and the post | 8 across, 9 down: **on one screen** |
| 2. The post from where the lane meets Route 9 | 12 across, 10.6 down: **on one screen** |
| 6. Coyle's back window toward the corn | 12 across, 6 down: **on one screen** |
| 7. The drowned spire from the shore | 4 across, 11 down: **on one screen** |
| 3. The rim line on the skyline from the farm and the square | **flag 1** |
| 4. The church bell tower seen from the farm | **flag 1** |
| 5. The whole valley from the lookout | **flag 1** |

**Flags for the story lead and the owner:**

1. **A top-down camera has no skyline.** From the farm, the rim is 260 paces away and the church 158: 13 to 25 screens. Three
   ways to keep sightlines 3, 4 and 5:
   - **(a) camera moments.** The cold open, the drive in and the lookout pull the camera back to a painted wide shot
     (`postcard_rim.png` is that shot);
   - **(b) light and sound.** The 3 a.m. bell is heard, not seen. The No. 9 is heard, and its lit windows show only where
     the ring runs near the farm's north slope;
   - **(c) move the farm under the north rim**, which would break sightline 5 (the Acre near the middle).

   I recommend (a) and (b). If the owner wants the train seen from the farm in play, the ring can dip to the Birches'
   ravine viaduct about 40 paces north of the farm. That is still two to three screens away.
2. **The Deep Corn is closed until ch. 12.** A big district closed for most of the game fights "vast and alive". Proposal:
   let its edges be walkable with things to find (lamp hooks, the watchtower, a scarecrow's coat on a fence), and the corn
   turns you back after a few paces.
3. **The Fen and Greyfield moved east of the river** ("past Wickham, in the fen edge"). Today they are in the south-west.
4. **Black Lake is now the reservoir over the drowned village,** as the story merges them. Today they are two places.
5. **Optional wilds the story doesn't use yet:** the Weeping Birches, the Pine heights, the Rot and the Sink, Route 9 West's
   dead cars, the Low Fields (land to buy). They are what make the valley vast and alive. The Rot and the Sink are drawn as
   the place where the hunger first came out of the rim woods (§2.1, 1871): the story lead may use them or not.
6. **Charrow, Gloamwater and Ninefathom are gone.** The Unlit Halt is on a dead spur off the ring, at the south-east.

## 7. The map screen: Everett's map

The story makes the world map Everett's own hand-drawn map ("It's better than the real one"). `mapscreen.png` draws it:
- the same painted valley, warmed onto paper;
- district banners, and place tags kept clear of each other;
- padlocks at the story's obstacles;
- his hatching and doodles over the places you haven't been (a fish over the lake, a "?" over Old Marrow, a spiral over the
  Sink): the shapes still show faintly under them, and they are erased as you go;
- the tall thin man he drew on the hill behind the farm, erased last;
- the compass, and his signature.

The live layer is kept from today's map: you, friends, the goal and its road, the bus and the train, the people you've met,
and your pins.

## 8. Build and migration (saves start over)

**Scale.** 600 x 640 paces. A pace stays one world unit: 32 game px, 64 art px at 2x. The bounds become x 0..600,
z 0..640, or shifted so the farmhouse sits near the origin.

**The place table.** Step one is one table, `PLACES` (a new `src/place2.js`). It is the `STORY` ids from §12.2 plus the
wilds' points of interest, each with an x and z. Every file that holds a position reads it.

**Files to change.** About 70 of the 304 files in `src/` hold literal world positions; the groups are as listed in v2's plan
(`LAYOUT_PLAN_V2.md` §4). The story remake rewrites most of the quest and cutscene files anyway, so the two jobs should land
together.

**New for v3:**
- a terrain module: the six levels, the faces and their collision, the ramps and stairs, the water, the falls, the bridges in
  two states, the dam;
- the rim ring for the No. 9 (`rail380.js` today runs along Mill Road);
- the map's paper drawn from the data (`map366.js`; `mapterr366.js` goes).

**The save.**
- It moves to `v: 2`, with a new `S.layoutV = 2` key.
- An old save gets the fresh-start card: "the valley was rebuilt". The character's look and name (`S.look`) carry over.
- The old save is kept aside under a backup key, never deleted.

**Multiplayer.** The guest's `hello` gains `layoutV` and the build. A host refuses a guest on another layout, with a message
to update.

**Order of work, after approval:**
1. The terrain module and `PLACES`; the valley built in today's art behind `?v3=1`, walked end to end.
2. The story's places moved and the chapters re-run (with the story lead's rewrite).
3. Save v2, the fresh start and the multiplayer gate.
4. Everett's map.
5. The art at the 2x standard, district by district, the farm first. Each set piece is judged against its postcard. The new
   kinds of art:
   - rock faces, falls, foam and mist;
   - corn plants;
   - birches, burnt trees and white dead trees;
   - cobbles, the fountain, lamp strings;
   - the steeple and drowned roofs;
   - boardwalks, the viaduct, the train on the ring;
   - critters.

   "Nothing stamped" (STANDARD §12) applies to all of it.

**Rough size.**

| Step | Sessions |
|---|---|
| 1 | 4-5 |
| 2 | 8-12, shared with the story work |
| 3 | 1-2 |
| 4 | 2-3 |
| 5 | 25-35: the valley is bigger and every district is a new biome |
| QA | about 4 |

That is **45-60 worker sessions** in all. The valley is playable in today's art after about 15 of them.

**Checks at each step:**
- every `PLACES` id is reachable on foot;
- every quest target, stop and station is on walkable ground;
- no building overlaps another, a face or the water;
- the four on-screen sightlines hold (`w1v3_world.SIGHTLINES`);
- old saves get the fresh-start card;
- a new host refuses an old guest.
