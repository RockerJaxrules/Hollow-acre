# P4 Source of Truth slice: the plan

**Status:** a plan for the owner to approve. Nothing new is drawn, and nothing in `src/` or `spr/` changes. The owner sheet is
`tools/art2x/judge/p4_sot_owner/` (gitignored; start with its README.txt).

**Where this comes from:** SH_PARITY_PLAN §11. Sun Haven's studio polishes one "Source of Truth" area first, then grows that
look outward ("In Withergate, the SOT area was one L-shaped alleyway"). Ours is the farmhouse yard plus one stretch of the
town street, polished in every kind of art. The owner approves it before anything else in P4. After that, every P4 piece is
judged beside it as well as beside Sun Haven.

---

## 1. The slice

Two screens. A desktop screen at the game's camera is 20 x 11 tiles (1280 x 720 art px at 2x; a tile is one pace).

| Screen | What it holds | Today's game (tiles) | Map v3 (tiles) |
|---|---|---|---|
| **A. The farmhouse yard** | the farmhouse front and porch, the yard, the shipping crate, the well, the woodpile and chopping block, the notice board, the big tree, bushes, and the starter plot with turnips and pumpkins in every stage, dry and watered | x -8..12, z -14..3: **20 x 17** | x 272..292, y 295..306: **20 x 11** |
| **B. Main Street at Coyle's** | Coyle's store front and the post office front, the street, the pavement and kerb, two street lamps each side, the town props, a hedge and picket fence, and Caitlyn | x 22..42, z -15..-3: **20 x 12** | x 392..412, y 323..334: **20 x 11** |

A piece whose foot is inside the bounds belongs to the slice, even where it rises above the top edge (the tree, the roofs).

**Why this slice.**
- **A is the farm's whole daily loop on one screen:** till, plant, water at the well, harvest, put the crop in the crate,
  sleep in the house. It also holds the story's heart: the lamp window that faces the Acre, and the Hollow on its post at
  the edge.
- **B is the town's look on one screen:** two different fronts (brick and awning; painted clapboard), the street, lamps,
  street props and a townsperson. Coyle's is the store the player visits most, and Caitlyn is the first portrait sample (P2).
- **Together they hold every kind of world art:** ground, path, fence, crops in stages, a tree, bushes, rocks, building
  fronts, doors and windows, signs, props, a townsperson and light sources. Water is the one kind missing (owner question 4).
- **Both exist in today's game,** so they can be built, installed behind `?hd=1` and screenshotted now. Both exist in map v3
  too, so nothing is thrown away when v3 is built.

**Today vs map v3.**
- **Map v3 is planned and approved (Dec 6), not built.** There is no `src/place2.js`, no `?v3=1` and no `layoutV` in the game.
- **Today** the farm and Main Street are neighbours on Route 9, about 10 tiles apart: the farmhouse (`cabin_s0`) at (0, -9.4),
  the barn at (16, -9.6), then Coyle's store at (28, -9.6) and the post office at (38, -9.2).
- In today's layout, screen A needs 17 tiles of height, because the starter plot (x -2..2, z 0..3) lies 9 tiles south of the
  porch.
- **In v3** the farm does not move in the story, but Main Street is about 100 tiles east of it, so the slice is two separate
  screens.
- v3's data puts the field plots north of the house. Its approved farm postcard draws the kitchen garden beside the house,
  and screen A follows the postcard, so the loop fits one screen there. P4.0 should keep a starter bed inside screen A.

**Recommendation: build the slice now, in today's world, behind `?hd=1`.**
- The pieces are sprites and tiles, so they don't depend on where things stand.
- P4.0 (v3's terrain module, then the places) is code work in today's art. It can run alongside the slice.
- When v3 lands, the two screens move to their v3 places unchanged.

## 2. Today's art, measured

`shmeasure.py` at 1x on today's 41 slice sprites: **30 fail at least one measure.**
- **17 have a near-black outline,** `#070508` (value .015), where Sun Haven uses warm brown, `#2e1a01` (value about .11).
  Most are the Blender "fhd" props: the crate, sacks, firewood, chopping block, bucket, pumpkin, jack-o'-lantern, hydrant,
  trash can, planter, phone booth, street lamp and street sign.
- **8 are over the palette cap:** turnip 2-3 and pumpkin 1-3 (21-30 colours, cap 14 at 1x), the well (58), the notice board
  (50) and the planter (52).
- **7 are the wrong size or shape:**
  - The fronts are wide and low: the store is 346 x 153, the farmhouse 169 x 124 and the post office 204 x 125, against
    Sun Haven's 158-271 x 162-231.
  - Sun Haven's shops are tall and narrow: the General Store is 127 x 197 and the Hardware Store 194 x 199, about four
    people tall. Today's store is three people tall and seven wide.
- The numbers are only the floor. The real gap is the critic's: our 2x world samples scored 6-7 against our own standard,
  while hidden Sun Haven pieces score about 8-8.5.

**Earlier 2x drafts are concept starts only:**
- W0 (ground, trees, the fence): `ground2x.py`, `nature2x.py`, `props2x.py`.
- B0 (the farmhouse scored 7, the store 6): `house2x.py`, `b0.py`.
- C0 (crops 7): `crops2x.py`.

They passed the old mark, not the new one, and they go through the quality machine again.

## 3. The pieces: 43 in all

**Codes for library paths.** Paths are under `references/sunhaven_full/`. Each name is its `_native.png` or `_native_fit.png`
file.

| Code | Folder |
|---|---|
| `FD/` | `buildings/furniture_decor/` |
| `HE/` | `buildings/house_exteriors/` |
| `OB/` | `buildings/outdoor_buildings_stalls_bridges/` |
| `HP/` | `buildings/house_custom_parts/` |
| `CS/` | `nature/crop_growth_stages/` |
| `TG/` | `nature/tree_growth_stages/` |
| `TB/` | `nature/trees_bushes/` |
| `RK/` | `nature/rocks_ore_nodes/` |
| `PT/` | `tiles_textures/patios/` |
| `LOC/` | `maps_screens/locations/` (full file names; these are renders) |
| `SS/` | `maps_screens/steam/sun_haven_main/1432860_ssNN_*.jpg` |
| `NPC/` | `world_sprites/npc_seasonal_sprites/Fall/` |
| `NS/` | `world_sprites/npc_static_sprites/` |

**Codes for methods (SH_PARITY_PLAN §5):**
- **code** = code-drawn with kits;
- **3D** = Blender blockout plus pixel finish;
- **proc** = procedural plus finish;
- **rig** = the sprite rig.

Bands are in §4, and kits K1-K11 are in §4 too.

### Screen A: the farmhouse yard (27)

| # | Piece | Kind | Today's art (main generator) | Category | Method | Sun Haven references | Kits |
|---|---|---|---|---|---|---|---|
| 1 | grass, its banks and lips | ground tile | `tex_grass` (`px/grass9.py`); edges in `engine.js groundPixels`; draft `ground2x.py` | ground* | proc | `LOC/Sun_Haven_Farm.png`, `LOC/SunHavenMaps_Leftoffarm_fall_1.png`, `SS/ss01` | K2 |
| 2 | yard dirt and the farm lane | path | `tex_dirt` (`px/tex.py` + `tiles.js`); worn mask in `world.js` | ground* | proc | `LOC/SunHavenMaps_Orchard_fall_1.png`, `LOC/SunHavenMaps_WheatFieldRevamp_fall_1.png` | K1 |
| 3 | tilled soil, dry and wet (16 neighbour cases) | ground tile | `soilTile()` in `main.js`; draft `ground2x.soil_tile` | ground* | proc | `LOC/SunHavenMaps_Orchard_fall_1.png` (beds), `SS/ss01`, `SS/ss11` | K1 |
| 4 | ground decals: tufts, leaves, pebbles, mud | ground tile | `decor`, `leaves`, `mud_a` (`px/install_fhd.py`); draft `ground2x` | ground* | proc | `LOC/Sun_Haven_Farm.png`, `LOC/SunHavenMaps_Orchard_fall_1.png` | K1, K2 |
| 5 | turnip: seed and stages 0-3 | crop | `turnip_0..3` (`px/crops.py`); draft `crops2x.py` | crop_stage | code | `CS/Beet_stages_0..4`, `CS/Potato_stages_0..4`, `CS/Carrot_stages_0..4` | K6, K1 |
| 6 | pumpkin: seed and stages 0-3 | crop | `pumpkin_0..3` (`px/crops.py`); draft `crops2x.py` | crop_stage | code | `CS/Pumpkin_stages_0..4`, `CS/Corn_stages_0..4` | K6 |
| 7 | the big tree, a russet oak (also the street oak, by seed) | tree | `maple_orange`, `oak_russet` (`px/nature.py`); draft `nature2x.oak` | tree | 3D | `TG/Oak_Tree_stages_5`, `TB/Orange_Tree`, `LOC/SunHavenMaps_Orchard_fall_1.png` | K6, K7 |
| 8 | bushes (gold and green) | bush | `bush_gold`, `bush_green` (`px/nature.py`); draft `nature2x.bush` | tree* | 3D | `LOC/SunHavenMaps_Orchard_fall_1.png` (shrubs), `LOC/SunHavenMaps_Town10_fall_1.png`, `FD/Potted_Bush_Plant` | K6 |
| 9 | weeds (field debris) | bush | `weeds_0/1` (`px/props.py`) | furniture | code | `nature/forageables_flowers/`, `LOC/Sun_Haven_Farm.png` | K6 |
| 10 | field stones, 2 sizes | rock | `rock_0/1` (`px/props.py`, `px/nature.py`); draft `nature2x.rock` | rock_ore | 3D | `RK/Stone_Node`, `RK/Large_Stone_Node`, `RK/Elven_Stone_Rock_Size_1` | K5 |
| 11 | Grandpa's farmhouse front, day and night | building front | `cabin_s0`, `cabin_s0_n` (`px/buildings_all.py`); draft `house2x.py` (B0) | house | code (concept at 2-3x) | `HE/Fall_House_Tier_1`, `HE/Log_Cabin_House_Tier_1`, `HE/Old_Stone_House_Tier_1` | K3, K4, K5, K8 |
| 12 | farmhouse door, porch steps and windows (with the lamp window) | door/window | part of `cabin_s0` | house parts* | code | `HP/Log_Cabin_Door1`, `HP/Basic_Door1`, `HP/Log_Cabin_Windows2` | K3, K8 |
| 13 | split-rail fence | fence | `fence_h/v` (runtime, `world379c.js`); draft `props2x.py` | furniture | code | `FD/Wooden_Fence`, `FD/Farmer's_Fence`, `FD/Deadwood_Fence` | K3 |
| 14 | lane signpost (HOMESTEAD LANE) | sign | runtime label sign (`src`) | furniture | code | `FD/Arrow_Sign`, `FD/Elven_Wood_Sign`, `FD/Deadwood_Sign` | K3 |
| 15 | shipping crate | prop | `crate` (fhd: `px/furn3d_pieces.py` > `render_fhd.py` > `install_fhd.py`) | furniture | code | `FD/Shipping_Box`, `FD/Breakable_Shipping_Crate` | K3 |
| 16 | barrel | prop | `barrel` (`px/props3d.py`) | furniture | code | `FD/Wooden_Barrel`, `FD/Farm_Barrel`, `FD/Barrel_Cluster` | K3, K9 |
| 17 | feed sacks | prop | `sacks` (fhd) | furniture | code | `FD/Sack_of_Flour`, `FD/Sack_Of_Grains`, `FD/Hay_Sack` | K11 |
| 18 | firewood stack | prop | `firewood` (fhd) | furniture | code | `FD/Log_Pile` | K7 |
| 19 | chopping block with axe | prop | `choppingblock` (fhd) | furniture | code | `FD/Log_Pile`, `FD/Wooden_Pull_Cart` | K7, K9 |
| 20 | the well | prop (large) | `well` (fhd) | furniture | 3D | `FD/Withergate_Water_Well` | K5, K3, K4 |
| 21 | bucket | prop | `bucket` (fhd) | furniture | code | `FD/Tin_Bucket` | K3, K9 |
| 22 | pumpkins, 2 shapes | prop | `pumpkin`, `pumpkin_b` (fhd) | furniture | code | `FD/Pumpkin_Trio`, `FD/Pumpkin_Filled_Wheelbarrow`, `CS/Pumpkin_stages_4` | K6 |
| 23 | notice board | prop | `board` (fhd) | furniture | code | `FD/Withergate_Bulletin_Board`, `FD/Elven_Wood_Sign` | K3 |
| 24 | seed box | prop | `hand_seedbox` (runtime, `handshed.js`) | furniture | code | `FD/Crate_of_Apples`, `FD/Wool_Crate` | K3 |
| 25 | twigs (field debris) | prop | `twig` (`px/forest_floor.py`) | furniture | code | `LOC/Sun_Haven_Farm.png`, `FD/Log_Pile` | K7 |
| 26 | jack-o'-lanterns, 2 faces, with their glow | light source | `jack`, `jack_c` (`px/props.py`) | furniture | code + glow | `FD/Big_Jack-O-Lamp`, `FD/Jack-O-Stack`, `SS/ss07` | K6 |
| 27 | the lit windows at night (the lamp window that faces the Acre) | light source | inside `cabin_s0_n` | house | code + glow | `SS/ss07`, `SS/ss24` | K8 |

### Screen B: Main Street at Coyle's (16)

| # | Piece | Kind | Today's art (main generator) | Category | Method | Sun Haven references | Kits |
|---|---|---|---|---|---|---|---|
| 28 | the street: cobbles (v3) or asphalt (today), with its marks | ground tile | `tar` layer in `engine.js groundPixels`; `tar_*` decals (`px/tar_decals.py`) | ground* | proc | `LOC/SunHavenMaps_NorthTownCenter_fall_1.png`, `LOC/SunHavenMaps_Town10_fall_1.png`, `SS/ss16` | K5 |
| 29 | pavement and kerb | path | `walk` layer and `GPAL.curb` in `engine.js` | ground* | proc | `PT/Brown_Cobblestone_Patio1`, `PT/Brown_Stone_Patio1`, `LOC/SunHavenMaps_Town10_fall_1.png` | K5 |
| 30 | stepping stones | path | `stepstone_0/2` (`px/install_fhd.py`) | ground* | code | `PT/Brown_Stone_Patio1`, `LOC/SunHavenMaps_NorthTownCenter_fall_1.png` | K5 |
| 31 | Coyle's store front, day and night (two storeys: the Coyles live above) | building front | `store`, `store_n` (`px/buildings_all.py`); draft `b0.py` (B0) | house | code (concept at 2-3x) | `OB/General_Store`, `OB/Hardware_Store`, `OB/Farming_Store` | K3, K4, K5, K8, K11 |
| 32 | store door, display windows and striped awning | door/window | part of `store` | house parts* | code | `HP/Basic_Door1`, `HP/Basic_Windows1`, `OB/General_Store` | K3, K8, K11 |
| 33 | store sign board (COYLE'S GENERAL STORE) | sign | part of `store` | furniture | code | `FD/Elven_Wood_Sign`, `FD/Sandwich_Sign`, `OB/General_Store` | K3 |
| 34 | the post office front, day and night | building front | `postoffice`, `postoffice_n` (`px/buildings_all.py`) | house | code | `OB/Post_Office_Shed`, `OB/Bakery`, `HE/Charming_House_Tier_1` | K3, K4, K8 |
| 35 | post office door and windows | door/window | part of `postoffice` | house parts* | code | `HP/Basic_Door1`, `HP/Basic_Windows1` | K3, K8 |
| 36 | hedge | bush | `hedge_v`, `hedge_v_b` (`px/install_fhd.py`) | tree* | 3D | `LOC/SunHavenMaps_Town10_fall_1.png`, `LOC/SunHavenMaps_NorthTownCenter_fall_1.png` | K6 |
| 37 | picket fence | fence | `picket_h` (`px/props.py`) | furniture | code | `FD/Wooden_Fence`, `FD/Wooden_Fence_Gate`, `FD/Pillar_Fence` | K3 |
| 38 | MAIN ST street sign | sign | `st_main` (`px/install_fhd.py`) | furniture | code | `FD/Street_Sign_Collage`, `FD/Arrow_Sign` | K9 |
| 39 | fire hydrant | prop | `hydrant` (fhd) | furniture | code | none in Sun Haven; by material: `FD/Metal_Trash_Can`, `FD/Double_Lamp_Post` | K9 |
| 40 | trash can | prop | `trashcan` (fhd) | furniture | code | `FD/Metal_Trash_Can`, `FD/Tough_Trash_Bag` | K9 |
| 41 | planter | prop | `planter` (fhd) | furniture | code | `FD/Flower_Planter`, `FD/Empty_Planter`, `FD/Mini_Lattice_Planter` | K3, K6 |
| 42 | phone booth, day and night | prop (large) | `phone_booth`, `phone_booth_n` (`px/props3d.py`) | furniture | 3D | none in Sun Haven; by material: `FD/Double_Lamp_Post`, `OB/Post_Office_Shed` | K9, K8 |
| 43 | street lamp, day and lit | light source | `lamp`, `lamp_n` (fhd `lamp_st`) | furniture | 3D + glow | `FD/Double_Lamp_Post`, `FD/Spooky_Lamp_Post`, `SS/ss07` | K9, K8 |

**In the slice, but owned by other areas** (checked in context, not redrawn here):
- **Caitlyn Coyle** (P3, the v2 rig, today `spr/lpc/mae.png`). References: `NPC/Fall_Sprite_Lynn`, `NPC/Fall_Sprite_Anne`,
  `NS/Lester`.
  - P3 comes before P4, so she should arrive locked.
  - If P3 hasn't reached her, she is drawn here as P3's first sample: 5-8 rounds instead of 1.
  - She is inside the store at 11:00. Everett, Tobias and June pass on the street, and they are in the day shot.
- The player (P1), the Hollow on its post at the edge of A (P3), and the hens in their run (P4.9).
- Barrels, sacks and pumpkins at the store's door, which reuse pieces 15-22.

`*` These have no band in `sh_targets.json`; §4 says what stands in.

### Count by kind

| Kind | Count | Pieces |
|---|---|---|
| ground tile | 4 | 1, 3, 4, 28 |
| path | 3 | 2, 29, 30 |
| water | 0 | owner question 4 (a small pond would add 1) |
| fence | 2 | 13, 37 |
| crop (10 stage frames) | 2 | 5, 6 |
| tree (2 placed by seed) | 1 | 7 |
| bush | 3 | 8, 9, 36 |
| rock | 1 | 10 |
| building front (each with a night layer) | 3 | 11, 31, 34 |
| door or window | 3 | 12, 32, 35 |
| sign | 3 | 14, 33, 38 |
| prop | 15 | 15-25, 39-42 |
| light source | 3 | 26, 27, 43 |
| **total** | **43** | plus Caitlyn from P3 |

## 4. Targets and kits

**Bands from `sh_targets.json` (`target`, for our 2x world art).**
- Size is Sun Haven's native band; at our density, multiply it by 2.
- Every piece also needs the smallest clusters at 3 px or more (2x), and the warm outline near `#2e1a01` (hue 20-110).

| Category | Used for | Palette | Outline value (dark share) | Tones per material | Small clusters | Line density | Value separation | Size, native |
|---|---|---|---|---|---|---|---|---|
| house | fronts, lit windows | 50-74 | .03-.20 (≥ .90) | ≥ 4 | ≤ 17/1000 | 101-252 | ≥ .08 | 158-271 x 162-231 |
| tree | the oak; bushes and hedge (size band ignored) | 18-27 | .06-.20 (≥ .90) | ≥ 4 | ≤ 348 | 31-192 | ≥ .027 | 50-153 x 83-159 |
| crop_stage | turnip, pumpkin | 9-14 | .03-.40 (≥ .23) | ≥ 2 | ≤ 232 | 0-300 | ≥ .011 | 8-34 x 8-45 |
| rock_ore | field stones | 9-14 | .06-.20 (≥ .86) | ≥ 3 | ≤ 75 | 10-278 | ≥ .03 | 17-41 x 18-40 |
| furniture | props, fences, signs, lamp, weeds | 13-20 | .06-.20 (≥ .74) | ≥ 3 | ≤ 75 | 0-285 | ≥ .035 | 13-111 x 14-111 |
| floor_wall | stands in for ground, path and street | 16-24 | no outline; seam ≤ 1.6 | ≥ 2 | ≤ 297 | 0-235 | ≥ .042 | a tile |

**Gaps in the measuring.** Closing them is step 0.
- **Ground.** Sun Haven's ground exists only in map renders and screenshots, and those are resampled. A 96 px grass patch from
  `LOC/Sun_Haven_Farm.png` holds 136-185 colours, a street patch 161-299, and a planted bed 1,483. No real tile has that many,
  so they give no palette target.
  - Ground uses the floor/wall band as a floor and is judged by eye beside the renders.
  - Real numbers would need Sun Haven's terrain sheets. Per SH_PARITY_PLAN §11, only the owner can download those, in their
    own browser (owner question 7).
- **Doors and windows.** These get a band measured from `buildings/house_custom_parts/` with `derive_targets.py`.
- **Bushes.** These use the tree band without its size.
- **Shop fronts.** These are tall and narrow in Sun Haven (127-194 x 197-243). Add a `shop` size band from
  `outdoor_buildings_stalls_bridges/`, because the house band (251 x 179) would push the store the wrong way.

**Phase F material kits for the slice (F4, each with its drill, F5).**
- Each kit is drawn alone beside its Sun Haven match and judged until it matches. Only then is it used.
- Drafts named below are starting code, not finished kits.

| Kit | What it makes | Used by | Start from |
|---|---|---|---|
| K1 soil | yard dirt, tilled furrows, dry and wet, clods, crumb rims | 2-5, 9 | `ground2x.soil_tile`, C0 soil |
| K2 grass | big soft zones, blades, lips and banks, tufts | 1, 4 | `ground2x` (W0), `px/grass9.py` |
| K3 planks and grain | clapboard, porch, rails, crates, boards, staves | 11-16, 20-24, 31-35, 37, 41 | `house2x.py`, `props2x.py` |
| K4 shingles | the three roofs, the well's hood | 11, 20, 31, 34 | `house2x.py` (B0) |
| K5 stone and brick | foundations, store brick, well, kerb, pavement, cobbles, field stones | 10, 11, 20, 28-31 | `b0.py` (store brick) |
| K6 leaf clumps | oak crown, bushes, hedge, weeds, crop leaves, pumpkins | 5-9, 22, 26, 36, 41 | `nature2x.clump`, `crown_clumps` |
| K7 bark | oak trunk, firewood, chopping block, twigs | 7, 18, 19, 25 | `nature2x.trunk`, `bark_texture` |
| K8 glass and lit windows | day reflections, night lamp-light, the lamp window | 11, 12, 27, 31-35, 42, 43 | B0 night windows |
| K9 metal | lamp post, hydrant, trash can, bucket bands, sign post, phone booth | 16, 19, 21, 38-43 | new |
| K10 water ripples | only with the pond (owner question 4); the well's water and the wet sheen use the water ramp | (20, 3) | `ground2x` pond (W0) |
| K11 cloth | sacking, the store's striped awning | 17, 31, 32 | new |

## 5. Order of work, and the estimate

**What a critic round is.** One blind-critic pass (SH_PARITY_PLAN §4) on one folder: a big piece alone, or a batch of up to
5 small ones. Every round includes a hidden real Sun Haven piece of the same kind. A piece locks only when its score is the
same as, or higher than, that piece's score in the same round, and it beats today's art. There is no round limit and no
exception.

**What the estimate rests on:**
- B0 gained about half a point per round (farmhouse 6.5 to 7, store 5.5 to 6).
- Hidden Sun Haven pieces score about 8-8.5.
- So world pieces must climb about 1.5-2 points from where our drafts stood.
- Kits come first, and each batch reuses them, so later steps go faster.

| Step | Work | Critic rounds |
|---|---|---|
| 0 | **Set-up, no critic:** (1) `world/sot_stage.py` composes both screens at 2x from the pieces, using today's art where a piece isn't done, with day, dusk, night, rain and grey sheets, so every round sees its piece in place (it reuses `w0.py` and `postcards.py`); (2) the measuring gaps in §4; (3) the reference sheets and hidden controls with `shref.py`; (4) the code path that loads world sprites under `?hd=1` (today only the player and tool icons use it) | 0 |
| 1 | Kits K1-K9 and K11 as drills, two small kits to a folder where they fit | 12-18 |
| 2 | Screen A ground: grass, yard and lane, tilled soil dry and wet, decals | 4-6 |
| 3 | Crops: turnip and pumpkin, every stage, on the new soil | 4-6 |
| 4 | Nature: the russet oak (4-6); bushes and weeds (3-4); field stones (2-3) | 9-13 |
| 5 | The farmhouse front, door, windows and night layer: concept at 2-3x, then pixels, then a second artist's polish (§11) | 5-7 |
| 6 | Farm props in 2 batches of 5 (pieces 15-19, then 20-25), then the fence, signpost and jack-o'-lanterns | 8-11 |
| | **Owner check 1:** screen A finished, in the game, by day and at night, beside Sun Haven. The owner can redirect before the town is built | |
| 7 | Screen B ground: street, pavement and kerb, stepping stones | 3-5 |
| 8 | Coyle's store front (two storeys), awning and sign (5-7); then the post office, from the same kits (3-4) | 8-11 |
| 9 | Town props, picket, hedge, MAIN ST sign and the street lamp, 2 batches | 5-7 |
| 10 | Caitlyn in the slice (from P3) | 1 (5-8 if drawn here) |
| 11 | The whole slice: install behind `?hd=1`; a second artist's polish over both screens; the full gate; in-game shots by day, at night and in rain at the game's camera beside a Sun Haven screen (A beside the Orchard render and `SS/ss01`, B beside North Town Center and `SS/ss16`); the critic on each whole screen | 2-4 |
| | **Owner check 2:** the slice locks, and every later P4 piece is judged beside it | |
| | **Total** | **61-89** (65-96 if Caitlyn is drawn here) |

**What can add rounds:**
- A plateau sends a piece to a drill of its weak skill, adding 2-4 rounds each.
- The pond adds 3-4 rounds.
- A change of night look (morning list item 4, P4.8) would mean re-checking the night sheets.

**Why this order:**
- Kits come first because every piece is made of them.
- Ground comes next because it lies under every later critic folder.
- Crops sit on the soil.
- The tree proves the Blender method on foliage.
- The fronts are the biggest pieces, and they use most of the kits.
- Props are fast once the kits exist.
- Screen A ends with an owner check, so a wrong turn costs half a slice, not all of it.

## 6. Questions for the owner

1. **The slice:** is it two screens, A (the farmhouse yard) and B (Main Street at Coyle's), with the bounds in §1?
2. **When:** should we build it now in today's world behind `?hd=1` (recommended)? Or wait for v3's terrain module (P4.0)?
3. **Main Street's surface:** cobbles, as v3 says (recommended; Sun Haven's towns are paved stone too), or asphalt as today?
4. **Water:** should a small pond be added to screen A, so water has its own Source of Truth (recommended, +3-4 rounds)?
5. **Coyle's store:** should it be rebuilt taller, with the Coyles' rooms above (v3 says they live over it, and Sun Haven's shops
   are about four people tall) (recommended)?
6. **The big tree:** should it be a russet oak, as v3 says (recommended), or stay a maple as today?
7. **Ground numbers:** will the owner download Sun Haven's terrain sheets from The Spriters Resource in their own browser
   (optional)? Without them, ground is judged by eye beside the renders.

## 7. Files

- **The owner sheet:** `tools/art2x/judge/p4_sot_owner/`, with README.txt and sheets 01-15. It is gitignored and holds Sun
  Haven pixels for study only.
- **The facts here came from a build of today's game,** driven with Playwright the same way as `tools/smoke.js`.
  - The bounds use the engine's own mapping: screen y = (z - camera z) x 32 + 0.56 x the view height.
  - The measures came from `tools/art2x/sh/shmeasure.py` at 1x on the build's sprites.
- **The places in v3** are from `world/w1v3_world.py`: the farmhouse at (282, 300) and Coyle's store at (398, 330).
