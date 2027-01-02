# P1 rollout: the player at Sun Haven's density

This is the build plan for P1 (SH_PARITY_PLAN §9, step 2).
- **The target:** every piece of the player is redrawn at 1 art px = 1 game unit, in today's 1x formats: 48x64 frames,
  anchor (24,60), and today's clips, frame counts and timings.
- **The judging:** each piece is judged 1:1 beside a hidden Sun Haven piece of the same kind (§1, §4, §4b).
- **The install:** behind a flag, with the default game unchanged.

This file is an audit and a plan. No art or code changed with it.

What was read:
- the plans: STANDARD.md §0b; SH_PARITY_PLAN.md §1, §4, §4b, §9; PIPELINE.md;
- the reset sample: reset/*.py, reset/locked/, and the reset rows of tools/px/PRACTICE_LOG.md;
- the game code: src/wardrobe378.js (and its registries), custom.js, main.js, engine.js, toolfx.js, fear378.js, farm.js,
  lantern.js;
- the art: spr/lpc/farmer*.json, spr/lpc/pl/, spr/hd/;
- the build and gate: tools/build_release.py, tools/mkpacks.py, every test_*.js, the coordinator's gate.sh.

---

## 1. Inventory: what the game draws for the player today (flag off)

### 1.1 The format every player sheet shares (spr/lpc/farmer.json)

| Clip | Rows (N, W, S, E) | Frames per facing | Facings | Frames | Timing (main.js FPS_CLIP) | Used for |
|---|---|---|---|---|---|---|
| walk | 0-3 | 9: col 0 standing (= idle col 0), 1-8 the cycle | 4 | 36 | [1,8,17] | walking; the grab's step in and out |
| run | 4-7 | 9: 1-8 the cycle (col 0 unused) | 4 | 36 | [1,8,18] | speed over 3.6 |
| idle | 8-11 | 4: 0 rest, 1 and 2 one breath pose, 3 the blink (N: 3 = 0) | 4 | 16 | [0,3,3], blink one loop in three | standing |
| thrust | 12-15 | 8 | 4 | 32 | the action's length; TH thresholds for axe, pick and hoe | the five tools (each tool's own sheet replaces these rows); head layers use the plain rows for the hoe and the rod |
| slash | 16-19 | 6 | 4 | 24 | the action's length | grab, plant, the shove |
| hurt | 20 | 6 | S only | 6 | [0,5,10] | the scare |
| spellcast | 21-24 | 7 | 4 | 28 | none | not used by the player (heart scenes pose NPCs) |
| sit | 25-28 | 4: 1 and 2 a breath, 3 the blink | 4 | 16 | [0,3,2] | seats, benches, the stage, the tractor |

- **Full sheet:** 432x1856, which is 9 columns by 29 rows of 48x64 frames, with the feet on row 60. It holds 194 frames;
  the player uses 166 of them.
- **Tool sheets** (`_hoe`, `_can`, `_pick`, `_axe`, `_rod`): 432x256, rows 12-15 only (JSON `{"rows":[12,16]}`), 32
  frames each. The five tool poses are all different drawings.
- **Per body:** 194 + 5 x 32 = **354 frames, 326 used.**
- **W is drawn, not flipped.**
  - drawSpr gets no flip for the player, and every layer has its own W rows.
  - Measured on pl_base: no W frame equals its mirrored E frame. The silhouettes overlap 94-97%, and about 78% of the
    shared pixels match in colour.
  - So W is E mirrored and then lit again.

### 1.2 How the engine builds the player

1. **Registering the sheets.** tools/build_release.py registers:
   - every spr/lpc/pl/pl_*.json in SPR, as a lazy entry;
   - farmer.json, which holds the clip table and 7 hand points per facing;
   - each farmer_<tool>.json, which holds that tool's grip table.
2. **The registry** in wardrobe378.js holds its own old items plus those in wardrobe_art378.js, wardrobe_body378.js,
   wardrobe_acc378.js and wardrobe_pat378.js.
3. **Picking the layers** (wdLayers).
   - It picks each worn item's sheet and sorts the layers by depth: base 10, socks 18, shoes 20, bottom 30, top 40,
     waist 45, outer 50, back and wrist 55, hand 56, beard 60, hair 65, neck and ear 70, glasses 75, hat 80, headacc 85,
     fists 99.
   - It takes `<name>_f` or `<name>_m` whenever SPR has one. None exists at 1x.
   - Body items have the five tool variants. Head items have `_can`, `_axe` and `_pick`, and use the plain rows 12-15 for
     the hoe and the rod.
4. **Composing and recolouring** (wdComposeRows).
   - It recolours by exact colour, using 45 colour slots. Each slot has a 5-step ramp (deep, shadow, mid, base, light),
     plus one outline per step, made from LOOK_BASE (custom.js rampRGB and outlineRGB), with WD_FIX's fixed colours on
     top.
   - It cuts the hair under the hat. Old hats cut above their top row; new hats mark the cut in `#ff00ff`.
   - It applies 8 hair dyes and 22 pattern tiles (14 in wardrobe378.js, 8 in wardrobe_pat378.js).
   - Socks, gloves and the wrist cuff are recolours of the base's keyed regions: hand, wrist, ankle, shin and knee.
   - It paints 14 face-item positions on WD_ANC, the face anchors. WD_ANC has 29 rows, plus 4 rows for each of the 5
     tools.
5. **Building and installing** (wdSheets, wdInstall).
   - The walking sheet is built once; each tool then rebuilds only rows 12-15.
   - The six canvases replace IMG['spr/lpc/farmer*.png'], and the fists go into FISTS.
6. **Drawing** (main.js, d.player). It picks the clip and the frame (frameOf, FPS_CLIP, TH), then draws in this order:
   toolOverlay (the back part), grabSet and plantFx (behind), the body, grabSet and plantFx (in front), the lantern,
   toolOverlay (the front part), fistOverlay, waterStream, hitFx. holdDraw (farm.js) draws the crop held up after a
   harvest.
7. **Everything else reads the composed 1x sheet:** shadows, reflections (mind.js), silhouettes (SILF), the creator and
   wardrobe preview (wardui378.js), friends in multiplayer, and the HUD face.

### 1.3 Layers in the default game

| Kind | Items | Sheets each | Sheets | Frames per body |
|---|---|---|---|---|
| base body | 1 | 6 | 6 | 354 |
| tops | 16 | 6 | 96 | 5,664 |
| bottoms | 6 | 6 | 36 | 2,124 |
| outerwear | 13 | 6 | 78 | 4,602 |
| shoes | 4 | 6 | 24 | 1,416 |
| bags | 2 | 6 | 12 | 708 |
| hair | 41 (+ bald) | 4 | 164 | 11,890 |
| beards | 10 | 4 | 40 | 2,900 |
| hats | 29 | 4 | 116 | 8,410 |
| glasses | 12 | 4 | 48 | 3,480 |
| head accessories | 14 | 4 | 56 | 4,060 |
| fists over the handle | 5 tools | 1 | 5 | 160 |
| **Total** | **148 items** | | **681** | **45,768** |

Today both bodies share all of these.

**The items, by id:**
- **Tops:** tee, longtee, shirt, sweater, turtleneck, hoodie, tank, polo, dress, blouse, raglan, western, uniform,
  nightgown, robe, pinafore.
- **Bottoms:** trousers, skirt, worktrousers, shorts, longskirt, pleated.
- **Outer:** jacket, cardigan, longcoat, vest, openshirt, overalls, barncoat, puffer, trench, apron, peacoat, shawl,
  raincoat.
- **Shoes:** shoes, wellies, sneakers, ridingboots.
- **Bags:** satchel, backpack.
- **Hair, 26 old:** short, crop, sidepart, bangs, shaggy, spiky, buzz, mohawk, topknot, curly, afro, wavy, bob, long,
  ponytail, pigtails, bun, spacebuns, braids, pixie, mullet, lob, swoop, slick, curlylong, halfup.
- **Hair, 15 new:** undercut, quiff, pompadour, fauxhawk, receding, cornrows, bowl, sideshave, waist, lank, sidetail,
  lowtail, plait, locs, gibson.
- **Beards:** stubble, moustache, goatee, full, mutton, walrus, horseshoe, long, braided, scruffy.
- **Hats:** cap, straw, bucket, beanie, cowboy, flatcap, beret, top, witch, trucker, backcap, hardhat, boater, newsboy,
  deerstalker, slouch, watchcap, earmuffs, hood, sackhood, fedora, bowler, tricorn, minerhat, toque, peaked, balaclava,
  alpine, furhat.
- **Glasses:** round, square, shades, monocle, cateye, owl, goggles, welding, eyepatch, thickframe, mirror, blindfold.
- **Head accessories:** bow, flower, headband, scarf, bandana, necklace, earrings, choker, hoops, flowercrown, antlers,
  plaguemask, porcelain, clothmask.

**Items with no art of their own** (recolours or paint):
- socks: ankle, crew, knee;
- gloves and the wrist cuff;
- 8 hair dyes and 22 patterns;
- the face items, painted on at runtime.

**Not drawn in the default game:** pl_body_<14 old one-piece outfits>, 84 sheets. wdSplit turns a saved one-piece into
the base plus garments, because the base exists. They are not rebuilt.

**Other files:**
- pl_wdthumb_<cat>: 9 atlases of 48x64 idle-S thumbnails for the wardrobe, made by tools/wardrobe/thumbs.py.
- spr/lpc/farmer.png and farmer_<tool>.png: placeholders that the composed sheets replace.
- farmer_bangs, farmer_bun, farmer_long and farmer_spiky (with their tools) are the hired hands (handshed.js). They belong
  to P3, not P1.

### 1.4 Parts of the player drawn by code

- **Held tools** (toolfx.js).
  - TOOL_ART has 11 views: axe, axe_f, pick, pick_f, hoe, hoe_f, can, can_f, can_ft, can_b and can_bt.
  - Each frame, a view is stamped at the grip and rotated in 3° steps. The grip comes from farmer_<tool>.json `tool`:
    [x, y, angle, scale, behind], 160 entries (5 tools x 4 facings x 8 frames).
  - The tools are recoloured by their metal grade (METAL). The rod is a drawn line. At 1x, a weapon swing draws the axe.
- **Effects:** the smear (frame 4, side on), chips and the pick's spark (frames 5-6), the water stream (pour frames 3-6),
  the fishing line.
- **Held things:**
  - the lantern: a 7 px canvas at LANTERN_HIP;
  - the seed and the sprinkler being set down: from the hand points;
  - the crop held up after a harvest (holdDraw): drawn 48 px over the feet, at scale 0.7, for 1.1 s.
- **Faces:**
  - the sprite's fear face: fearSprFace, tiers 1-4, on WD_ANC;
  - the HUD face: a 19x16 cut of idle S frame 0 around the face anchor, shown at 57x48 css px. It has five tiers, a
    blink, a glance, a tear and sweat.

### 1.5 What exists only behind ?hd=1 (superseded)

- **Code:**
  - the 2x canvas (HD.k = 2);
  - pl2.js, clothes2.js, hats2.js, hudface2.js, wardui2.js and port2.js: 242 KB, in LATE369;
  - in wardrobe378.js: wdHD, wdMaps2, wdRamp2 and hairV2;
  - in toolfx.js: TOOL_ART2 and the toolTwo branches.
- **Art:** spr/hd holds 2,126 sheets and 2,117 packed copies in pack/: 55 MB.
- **The v2 table** (spr/hd/pl2.json):
  - frames 96x128 with the anchor at (48,120); tool frames 192x224; rows S, W, N, E;
  - 13 clips in 7 groups;
  - frame counts that differ from today's: run 6, hurt 4 (all facings), spellcast 6, hoe 7, can 5, rod 9, and a new
    strike clip of 6.
- **v2 items:**

  | Kind | v2 has |
  |---|---|
  | bodies | 2, each with 7 clip groups |
  | hair | 34 of 41 |
  | beards | 4 of 10 |
  | hats | 29 |
  | tops | 19, including the crop top, the low-cut top and the low-cut top with cleavage |
  | bottoms | 8, including the mini skirt and short shorts |
  | outerwear, shoes | 13 and 4 |
  | socks | 3, as sheets |
  | glasses, accessories | 12 and 16 |
  | tools | 9: axe, pick, hoe, can, rod, club, sickle, machete, blade |

  There are also 106 older 2x entries: pl_base*, ten batch-1 hairs, pl_toolf_* and icon32_*.
- **What still helps:**
  - v2's per-frame points and poses for the clips whose counts match today's (idle 4, walk 8, reach 6 = slash, sit 4,
    axe 8, pick 8), halved to 1x as a start;
  - the depth-by-facing rules for swings (PIPELINE §10.3-10.4);
  - style2x.py's rig, silhouette and swing checks, rescaled to 1x.
- **Needing 1x versions:** the owner's v2-only garments (crop top, low-cut top with the cleavage option, mini skirt,
  short shorts; OWNER_QUEUE 2026-12-04 #4). They have no 1x sheets.

---

## 2. Mapping the approved sample onto the inventory

The sample is two whole figures, typed as parts in reset/grids_*.py, in today's frame. Every letter in the parts is a
colour slot and a step (core.body_palette), and the parts are pasted by tables. Their costumes fall onto registry items:

| Sample letters | Her | Him |
|---|---|---|
| skin 1-4, eyes w g i j, lip p, blush b (head and hands) | base | base |
| hair A-F | hair `bob` | hair, under the hat |
| top Q R T U | `blouse`, cream sleeves (its top2 slot) | top `shirt` |
| layer 3: l m n q | `blouse`, violet bodice (its top slot) | outer `vest` |
| layer 4: r s t u | outer `apron` | none |
| trousers G H M N, belt k K J | bottom `trousers` | bottom `worktrousers` |
| boots W X Y Z z | shoes `ridingboots` | shoes `ridingboots` |
| accent x y v | the lacing (fixed or metal) | neck `bandana` (the neckerchief) |
| hat I L O P S | none | hat `straw` |

**Covered by the sample: locked, re-cut into layers, not redrawn.**
- Her frames:
  - idle frame 0 in S, W, N and E (locked/her_r21_idle_*);
  - walk S 1-8 (locked/walk_S_r21/f_*) and walk E 1-8 (locked/walk_E_r19/f_*);
  - walk col 0 in all four facings, which equals idle frame 0, as today.
- That is **24 of her 326 used frames.**
- They need no critic round, on one condition: base + trousers + ridingboots + blouse + apron + bob, put through the
  game's own composer at the sample's colours, must give the locked frames with 0 px different.

**Motion reused, pixels redone: his walks.**
- His walk S and walk E (walk_S_r21/m_*, walk_E_r19/m_*) passed as walks.
- His figure is not approved: 7.5 against 8.5 for nine rounds.
- He is redesigned concept-first (§9), and his walks are redrawn on the new figure with the same tables.

**Reused directly:**
- **grids_shared.py:**
  - arms: ARM_SL and ARM_SR (5 poses each, back2 to fwd2) with SLEEVES; ARM_EN and ARM_EF (5 side poses each);
  - legs: LEGS_S and LEGS_E (8 walk frames each); LEGS_S_IDLE and _EASY; LEGS_E_IDLE and _REST; LEGS_N_IDLE;
    LEGS_W_IDLE;
  - ARM_WN and ARM_WN_REST, and the AKIMBO and EASY idle arms;
  - the tables BOB, SWAY_S, ARMS_S, ARMS_E, and sample.py's HEM_LAG and APRON_LAG_E.
- **core.py:**
  - OUTLINE `#2e1a01`, SKIN_PEACH and SKIN_TAN;
  - the garment ramps: TOP_F, BODICE_F, APRON_F, BOT_F, BOOT_F, TOP_M, VEST_M, BOT_M, BOOT_M, HAT_M;
  - the letter map, and part, paste, compose, lint and render.
- **sample.py's composition:** head_walk with the lag variants, extra, neck and hat.
- **judge.py's layout:** strips, 4x, grey and night views, ground tracks, today beside new.
- **The reset lessons** in tools/px/LESSONS.md.

**New: the facings and frames the sample lacks.**
- **Walk N:** 8 frames per body. Only the N legs and idles exist.
- **Walk W:** 8 frames per body.
  - Today's game does not mirror E for W (§1.1), so W must be drawn.
  - E mirrored is used only as an underlay. The figure is then lit from the top left, and every one-sided part is
    redrawn: her parting and long lock, the apron's bow, the kerchief's knot.
- **Idle variants:** per body, 4 breath frames and 3 blinks (S, W and E; N's blink is frame 0).
- **Run:** the sample has none. Today's run is 8 cycle frames in 4 facings, none of them a walk frame: 32 frames per body,
  plus col 0.
- **Other clips:** slash 24, hurt 6, sit 16, the plain thrust rows 32 (where the head sits for the hoe and the rod), and
  the five tool sheets 160. Spellcast's 28 frames are unused by the player.
- **Per body:** 302 new frames for her figure and 326 for his.

**New: the wardrobe and the rest.**
- Every wardrobe item on both bodies. The only exception is her six costume pieces on her own body; his pieces are
  redrawn with his new figure.
- The bare base: skin under the clothes, with the keyed hand, wrist, ankle, shin and knee regions, and the bald scalp.
- The tools, the fists, the faces (§1.4) and the HUD portrait.

---

## 3. Build order and batches

### 3.0 Groundwork (no critic)

1. **A sheet writer** (`reset/sheet.py`). It lays the parts into today's layout, per layer and per body: the full sheet
   plus the five tool sheets.
   - **Head items** (hair, beards, hats, glasses, head accessories) are drawn once per head key and placed by a head
     table. The table says, for each clip, facing and frame, which key to use and where.
     - There are about 12 keys per body: 4 facings, each at rest, lagging and pitched in the swing.
     - That is about 1,300 head drawings per body instead of 30,740 head frames.
   - **Body items** are drawn as parts per pose: the torso per facing and bend, a sleeve per arm pose, a leg per leg pose.
2. **Split by letter, with pre-occlusion.**
   - Each pixel goes to the layer its letter names.
   - A garment leaves out the pixels that a front arm, the hair or the head covers in that frame, as LPC sheets do.
   - Sleeves belong to the garment that has them.
3. **The lock check:** her layers, through the game's composer, give her locked frames with 0 px different.
4. **The engine hookup**, committed dormant, with its tests (§4).
5. **Judging tools.**
   - Always run `shref.py <cat> --scale 1`. Its default, 2, shows Sun Haven at twice our size and ours at 1x.
   - Add an animation category for the world_sprites/npc_animations strips.
   - Generalise judge.py to any clip: strips in S, W, N and E, a loop, a ground track, grey and night views, worn on both
     bodies.

### 3.1 Batches, in order: shared parts first

**How the rounds run:**
- Each round holds 4-6 pieces, as the sample's rounds held 5.
- Each piece has a hidden Sun Haven piece of the same kind. All Sun Haven paths below are in the scratchpad library,
  under `world_sprites/` unless named otherwise.
- The bars from the sample:
  - people 9.0, so a piece passes at 8.5;
  - walks 7.0, the best any Sun Haven walk has had, so a walk passes at 6.5.
- Every piece is judged worn, on both bodies, in S, W, N and E. Clips are judged as strips plus a loop.
- A new design goes concept, then pixel, then `shmeasure.py`, then the blind critic, then a second artist's polish.

| # | Batch | Contents | Hidden Sun Haven comparison | Rounds |
|---|---|---|---|---|
| B1 | Bodies and idles | The man, concept-first (silhouette thumbnails, then pixels, then polish). Idle breath and blink on both bodies. Her six layers confirmed. | Stills: npc_seasonal_sprites/Fall/Fall_Sprite_Anne_native.png (9.0 in the sample), npc_static_sprites/Liam_native.png, Lynn_native.png. Idles: npc_animations/Liam_breath_frames.png (4 frames), Lynn_breathe_frames.png (6), Liam_blink_frames.png (3). | 9-17 |
| B2 | Movement | Walk N, walk W and run in 4 facings, on both bodies. His walk S and E on his new figure. | npc_animations/Liam_walk_frames.png, Anne_walk_frames.png, Emma_walk_frames.png, Nathaniel_walk_frames.png (20 frames each: S 0-4, E 5-9, N 10-14, W 15-19), Lynn_walk_frames.png (36). Run: the library has no run strip, so runs use the walk strips, and the owner is told. | 5-8 |
| B3 | Other body clips | Slash, hurt, sit and the plain thrust rows. Spellcast filled from idle (unused). | Reach: npc_animations/Spring_Claude_snowball_throw_native.png (6), Lucia_wave_frames.png (11). Hurt: Pod_trip_frames.png. Sit: Spring_Claude_drinking_sitting_native.png (4), Ettie_rockingChair_frames.png (7). | 4-6 |
| B4 | Tools | The axe first, then the pick and the hoe, the can, the rod. Body sheets, fists and the tool per frame, on both bodies. | Axe, pick, hoe: npc_animations/Lynn_krusty_pickaxe_native.png (14 frames, 48x59, clean 1:1). Rod: Peter_fish_frames.png (17, 54x56). Can: no clean watering strip, so the pickaxe strip, the nearest tool use. Vivi_Water.gif and Vivi_Hoe.gif are in-game captures with ground, about 2x: study only. | 18-30 |
| B5 | Clothes | Skin-showing pieces first, which also judge the bare base: tank, shorts, dress, skirt, nightgown. Then the tops, the outerwear, the bottoms and shoes, the bags. Then the owner's crop top, low-cut top (with cleavage), mini skirt and short shorts. | player_clothing_worn_FBLR/<kind>/<name>_<F,B,L,R>_native*.png of the same kind: shirts/Long_Green_Striped_Sweater, Casual_Rock_Hoodie, Captain_Coat, Fur_Lined_Vest, Froggy_Overall_Top; pants/Overall_Pants, Beach_Shorts; skirts/Snow_Day_Long_Skirt; dresses/Celestial_Dress; shoes/Blue_Puppy_Boots. A whole outfit: npc_seasonal_sprites/<Season>/<Season>_Sprite_<Name>_native.png. | 22-38 |
| B6 | Hair and beards | Her bob from the sample first. Then 6 a round, by family: short, styled short, medium, long, tied, textured. Then the beards. | An NPC's hair: npc_static_sprites/*_native.png for the front, the walk strips' N and side frames for the rest. Wigs, front, back, left and right: Celestial_Braid_Wig, Ice_Spike_Buns_Wig, Long_Elvish_Twintails_Wig, Messy_Doll_Hair_Wig. Beards: npc_static_sprites/Albert, Harold, Thorian, Wise_Old_Man. | 30-47 |
| B7 | Hats | His straw hat from the sample first, then 6 a round. Each hat's cut checked on all 41 hairs. | Hats, front, back, left and right: Candle_Witch_Hat, Pirate_Captain_Hat, Blue_Matey_Bandana, Beanie_(black) (back and sides only), Hood_(purple) (front only). A hat in motion: npc_animations/Catherine_walk_hat_frames.png. | 12-20 |
| B8 | Glasses and head accessories | 12 glasses and 14 head accessories. | hats/Pop_Sensation_Singer_Glasses (front and sides), accessories/Snow_Day_Ninja_Scarf, and NPCs wearing glasses or jewellery, picked with `shref.py npc_sprite --query`. | 8-14 |
| B9 | Faces and the HUD portrait | The HUD head with its five fear tiers, blink and glance. The sprite's fear face per body. The face items on the new anchors. | portraits/npc_face_icons/*_native.png: about 30x30 head crops of Sun Haven's world sprites, the same kind of picture as the HUD head. | 3-6 |
| | **Total** | | | **111-186** |

**How the estimate was made** (from the reset rows of tools/px/PRACTICE_LOG.md):
- **New stills: 8-13 rounds.** Her figure scored 8 from round 8 and locked in round 13 (bar 8.5). Work on her locked
  figure takes 1-3.
- **New clips: 4-8 rounds,** judged against animation strips from round 1.
  - The walks locked in round 17, only because they were scored against the standing figures until then.
  - Against the 7.0 walk bar, walk S's 6.5 in round 5 and walk E's 6.5 in round 6 would have passed.
- **The man is the biggest risk.** He held 7.5 for nine rounds and did not pass. If a drill does not lift him, the owner
  decides (§4).
- **Families get faster.** Later pieces in a family reuse its kit and lessons: 2-4 rounds each, after 6-12 for the
  first.
- **B4, B5 and B6 can run as parallel streams** once B2 has locked the motion. This shortens the wait, not the number of
  rounds.

### 3.2 Per batch

- **Before the critic:**
  - every frame passes the lint (`python3 -I reset/sample.py check`, extended to the new frames);
  - every sheet passes sh_index.py (§4.5);
  - the composite check passes.
- **After a lock:**
  - install behind the flag and run the full gate (§4.6);
  - take in-game shots by day and at night beside a Sun Haven screenshot at the same zoom.
- **At the end:** P1 ends with one owner sheet.

---

## 4. Engine hookup

### 4.1 The flag

- **Recommended: a new flag, `?sh=1`,** for all reset art: P1 now, and P3 and P4 later.
  - The canvas stays 1x (HD.k = 1). The reset art is today's density, and the 2x canvas only costs fill: on the phone
    at night, a frame goes from 16.7 to 22.9 ms (PIPELINE §8).
  - `?hd=1` and its 13 tests stay as they are until the v2 code is retired.
  - With both flags on, `?sh=1` wins for the player (HD.pl2 is off).
- **The alternative** is to switch `?hd=1`'s player path to the reset. It breaks test_hd, test_pl2 and the rest, and it
  keeps the 2x canvas.
- SOT_PLAN's "behind ?hd=1" should follow whichever flag is chosen.
- **Commit it dormant,** as port2 was: spr/sh/index.json lists nothing until a piece locks.

### 4.2 Files: today's layout, in a separate folder

- **Layer sheets:** `spr/sh/pl/pl_<part>_<id>[_<tool>]_<f|m>.png`, each with a `.json` (`{}`, or `{"rows":[12,16]}` for a
  tool sheet).
  - They are exactly today's sheets: 432x1856, or 432x256 for the tool rows.
  - So the existing composer builds them unchanged.
- **Per-body data:** `spr/sh/pl/body_<f|m>.json`. It holds what today lives in farmer*.json and in the code:
  - the 7 hand points per facing;
  - the tool grips, or tips if the tools are drawn per frame (5 x 4 x 8);
  - face anchors in WD_ANC's format;
  - LANTERN_HIP;
  - the head top, for holdDraw;
  - the HUD crop box.
- **The index:** `spr/sh/index.json`, written by `reset/sh_index.py`, a 1x twin of hd_index.py.
- **Never put these in spr/lpc/pl.**
  - build_release.py registers every spr/lpc/pl/pl_*.json in SPR.
  - wdLayers takes `<name>_f` or `<name>_m` whenever SPR has one.
  - So the bodies would change with the flag off. test_gender.js checks exactly this: "without ?hd=1 both bodies wear
    today's body".

### 4.3 Loader

- **The module:** `src/sh1.js`, appended to LATE369 in tools/build_release.py, after the v2 modules. Without `?sh=1` it
  returns at once.
- **The call:** main.js line 485 gets one call beside `hdLoad()`:
  `if(SH.on)shLoad().then(()=>applyLook())`. The first look draws from today's sheets and is rebuilt when the index is
  in.
- **Registering:** shLoad reads spr/sh/index.json and adds an SPR entry for each listed sheet, taking fw, fh and clips
  from the plain 1x layer.
- **Fetching:** the module fetches the sheets itself, with the hd loader's fetch and decode (hdNeed), not with
  loadImages.
  - When packs.json exists, as in the published build, loadImages skips any spr path that is not in a pack.
  - spr/sh is in no pack, because mkpacks.py packs only the paths written in the page.
- **All or nothing:**
  - A look uses the reset sheets only when every layer it wears has one for its body, in every tool group. Otherwise it
    uses today's sheets, whole.
  - `?sh=1&shforce=1` leaves the missing layers out (as `pl2=1` did), for judging in the game.
  - A look with no body draws the male body.
- **Friends:** the same rule applies to each friend's look. The tables are chosen by the composed look's own body
  (wdBodyOf(w)), never globally.

### 4.4 Composer and data changes (all behind the flag)

1. **Colours.**
   - Today's keys are LOOK_BASE's 5-step ramps with one outline per step. The reset art uses Sun Haven's single outline
     (`#2e1a01`) and hand-tuned ramps.
   - So each reset layer's JSON lists its keys: for each slot, its colours by step, taken from the letter map.
   - A wdMaps variant maps the keys onto the look's colour through wdRamp2 and hairV2, v2's 6-step ramp code.
   - At an item's first-pick colours the art draws exactly as drawn. The outline never recolours.
   - The sample's colours become the first picks of her items and his.
   - A recolour set (5 colours per slot) goes to the critic in B1 and in B5.
2. **Head items for the hoe and the rod.** Today, wdLayers' `vr()` gives head items no `_hoe` or `_rod` sheet. Under the
   flag it uses them where they exist, because the reset's swings move the head.
   - **In use for the hoe (B4):** her bob's `_hoe` sheet carries the hoe swing's own head (rows 13 and 15, from the hoe
     locks), so through the drawn hoe rows her hair stays on her head as locked (test_sh1's tool lock check, 0 px). The
     hoe's S and N rows stay today's, whole, and read the plain rows as today.
   - **In use for the can (B4):** head items already have `_can` sheets today, and under the flag her bob takes its
     own: its `_can` sheet carries the pour's own head (rows 13 and 15, from the can locks, split on the can's own table),
     so through the drawn can rows her hair stays on her head as locked (0 px). The can's S and N rows stay today's.
   - **In use for the rod (B4):** her bob's `_rod` sheet carries the cast's own head (rows 13 and 15, from the rod locks,
     split on the rod's own table): the rod moves her head on 1-6, so under the flag her bob takes it, and through the drawn
     rod rows her hair stays on her head as locked (test_sh1's tool lock check, 0 px). The rod's S and N rows stay today's,
     whole, and read the plain rows as today.
   - **In use for the axe S and N (B4):** her bob's `_axe` sheet carries the S and N swings' own head as well (rows 12 and
     14, from the S r4 and N r5 locks, split on the axe's own tables THRUST_AXE_S and THRUST_AXE_N), so through all four
     drawn axe rows her hair stays on her head as locked (0 px).
3. **Anchors.**
   - The per-body WD_ANC tables are generated from the base's eye and mouth letters.
   - fear378's sprite fear face is drawn from hand-placed per-body grids, as hudface2's H2F_ART was.
4. **Tools: per-frame sheets (recommended).**
   - Sheets `pl_tool_<kind>_<back|front>_<f|m>`, in the tool layout, recoloured by grade through TOOL_PAL's keys.
   - toolOverlay draws them under the flag, and reads a tip per frame for hitFx, the water and the line.
   - Today's stamps stay as the fallback. They are rotated in 3° steps, and STANDARD §7 allows no rotation but 90°.
   - **Hooked up (B4: her axe E and W, from locked/thrust_axe_E_r4 and thrust_axe_W_r4; her pick E and W, from
     thrust_pick_E_r3 and thrust_pick_W_r3; her hoe E and W, from thrust_hoe_E_r5 and thrust_hoe_W_r5; her watering can E
     and W, from thrust_can_E_r1 and thrust_can_W_r1; her fishing rod E and W, from thrust_rod_E_r2 and thrust_rod_W_r3; her
     axe S and N, from thrust_axe_S_r4 and thrust_axe_N_r5).**
     - `sheet.py write --install` reads the lock folders only (TOOL_LOCKS): the bodies go into that tool's own sheets
       (`_axe`, `_pick`, `_hoe`, `_can`, `_rod`: rows 13 and 15; the axe's 12 and 14 too), the parts into `pl_tool_<kind>_back_f`, `_front_f` and `_smear_f` (the
       smear's z per frame in its JSON), the tips and the rows' anchors into body_f.json `tools._<kind>`. Keys are
       TOOL_PAL's letters. The outline and the fixed colours a tool's locks draw never recolour; each tool's JSON lists its
       own: `h` (#cc9e62) for the axe, the pick and the hoe, the hoe's clods `c` #c4a27a and `d` #866444, furrow `u`
       #6e5034 and smear `p` #aca6a0 and `q` #7a7674, the can's rose greys `g` #464953, `r` #868a93 and `i` #d7d8da, and the
       rod's grip `k` #3a363c and `a` #5c565c with the reel's `g` and `i` (the can's).
       The grade's recolour maps only the keys' colours, so a fixed colour must be no key's colour (sheet.py
       tool_keys_check and sh_index hold that); it may be one of TOOL_PAL's other colours, as the rose greys are (TOOL_PAL's
       g, h and i).
     - Each lock body is split on the table it was drawn on: the tool's own (grids_f `THRUST_<TOOL>_<F>`, head table
       entries `thrust_<tool>_<F>_<k>`) or the shared `THRUST_<F>`. The sample's write builds each swing tool's rows from
       its own table too (sample.thrust_frame). The can and the rod are no swing tools (sheet.py SWING_TOOLS), so the
       sample's write keeps their rows empty, but the head table places their own tables too (TABLE_TOOLS), so their locks
       split on them.
     - The complete-row rule covers the tools: a tool row is drawn per frame only when the body's layers and the tool's
       back, front and smear sheets (and the axe's bite sheet) all draw every frame of it. Otherwise the row is today's body
       and stamp, whole (the pick's, the hoe's, the can's and the rod's S and N today).
     - On a per-frame row: no fistOverlay (the drawn fists hold the haft), and hitFx throws its chips from the drawn tip.
       The grip table is unchanged.
     - The hoe's drawn strike and drag carry their own hit (its clods, trough and lip). HIT_FX.hoe's clods at the tip would
       be a second set over the drawn bite, so on the hoe's drawn rows hitFx throws none (src/sh1.js SH_OWNHIT). The game's
       own tilling is unchanged: the square is tilled at the strike, with its soil burst. On the hoe's rows of today's,
       hitFx throws as before.
     - The can's water is the engine's (toolfx.js waterStream), and its tip, the rose's mouth, is where it starts.
       The game draws the stream from the tip each toolOverlay layer returns (main.js d.player, coop.js). Today's stamp
       returns it from one layer. A drawn row returns it from both (hitFx reads the last), so a drawn can drew the stream
       twice, once under her body and once over the can, and the wet patch doubled. So the drawn can returns its tip from
       the front part alone (src/sh1.js SH_TIPAT). The stream is drawn once a frame, over the can and her body, from the
       drawn tip, as judge.py drew it for the critics. Every can lock frame is a front part with no smear, and sheet.py
       holds that (WATER_TOOLS).
       The stream still lands on the square in front, aimed as before, and the game waters it (doWater). The can's back
       and smear sheets list its frames and draw nothing, as the hoe's smear sheet does where a frame has no smear.
     - The rod has no metal grade (TOOL_TIER has none, so toolGrade gives iron and no key changes). Its shaft goes by the
       rod's own level, as today's drawRod: the shaft is drawn in toolfx.js ROD_COL's first rod (bamboo: the lit edge `v`
       #e8c470, the dark side `w` #a67c34), and the rod's three sheets list the pair as `"shaft"`, neither keys nor fixed.
       src/sh1.js shToolCv takes the lit edge to ROD_COL's light and the dark side to its dark for the rod in hand (S.rod:
       bamboo, ash, greenheart, Hollow-glass), so every rod shows; the grip, the reel and the outline never change.
       sheet.py tool_keys_check holds the pair to ROD_COL's first and clear of every key, fixed colour and the outline,
       and sh_index holds each sheet's listing the same way (every rod sheet lists it, no other tool's may). At
       Hollow-glass the pair is a dark teal `#285856` edge on a near-black `#081216` side: the shaft reads as a near-black
       rod with a faint teal edge and no glint (today's drawRod adds three mint glints the drawn rod does not have).
     - The rod's line and float are the engine's (fishDraw, toolfx.js fishLine), drawn once a frame after both layers
       from the tip they return: the rod's last pixel. Every rod frame is a front part with no back part and no smear, so
       both layers return the same drawn tip. The fishing drives the rows (toolfx.js rodFrame): 1-3 by the power meter,
       4-6 for 120 ms each from the release, then 7; a bite flicks 6/7, the fight 5/6; 0 is never shown. The rod's back
       and smear sheets list its frames and draw nothing.
     - The axe facing S and N was drawn for a stump at one spot (OWNER_QUEUE decision 17), and the install stages her there.
       body_f.json `tools._axe` holds it, held by sheet.py check to judge.py's own staging: `target` per row (the stump's
       anchor from hers, px: S `[0, 15]`, its base 15 px under her feet on her column; N `[16, -17]`, her anchor 16 px west
       of its centre line, its base 17 px north of her feet), `over` (S: frames 5-6) and `bite` (the stump sprites the
       bite fits). Under the flag a swing at a stump in a facing with a target walks her to the spot first (the game's
       own short walk; input cancels it), turns her to the stump and faces her the way the row was drawn; game.js's own
       walk-in is passed over for it (facing N it would walk her on to 0.64 m, off the spot). Facing S the spot is inside
       the stump's collision circle, so the circle is shrunk for her alone to the spot's distance until she is outside
       it again: no push when she walks off, no closer when she walks in. Facing E and W, and with no such stump, the
       swing is today's way.
     - Facing S the stump is nearer the camera and draws over her; on the hit (`over`: 5-6) her front part, its bite and
       its smear are drawn again just after it (one drawable at the stump's z, from her own draw that frame). Facing N
       the stump draws first, behind her. The world canvas then holds judge.py's stump view at every pixel it draws, on
       all 8 frames of both rows (test_sh1, from stump_views.py).
     - THE BITE: the slit, the fresh wood and the chips the S and N hit frames carry (letters f, y, z, u) were typed for
       the felled maple's stump at that spot. sheet.py splits them out of their part (S the front, N the back; the split
       is lossless: no head or haft pixel is in them or under them) into `pl_tool_axe_bite_f`, its z per frame the part it
       goes with (`front`, before a `top` smear; `back`). The game draws it only on her own chop at a stump whose sprite
       is in `bite` (stump_of_maple_orange and stump_of_maple_red, the same in size, anchor and every pixel's place), at
       the spot. At any other stump the swing keeps the spot and the draw-over and draws the head and the haft alone; a
       weapon swing, a tree, the maker's figure and a friend's sprite never draw it.
     - The axe's drawn hit is its bite: hitFx throws no chips from a tip whose frame draws it (SH_OWNHIT `axe: 'bite'`),
       and throws as before from every other (E and W; S and N with no stump the bite fits). The stump's own burst and
       hits are the game's, unchanged. The axe's fixed colours add the bite's: f #2a1c26, y #ecd29c, z #b08a52 and the
       hoe's u #6e5034 (and the S smear's q #7a7674).
5. **The HUD face.**
   - A 28x24 cut of idle S frame 0, shown at 2 css px per art px: 56x48 in today's 57x48 box.
   - It is composed in two passes, as hudface2.js does, with the fear tiers placed by hand.
6. **holdDraw:** the crop's own sprite at 1:1 (today it is scaled to 0.7), at the body's head top.
7. **Wardrobe thumbnails:** made per body by tools/wardrobe/thumbs.py, into spr/sh/pl/.

### 4.5 Repacking

- **No new sheet format, and no pack/ folder.**
  - 1x sheets load whole, as today. A full sheet decodes to 3.2 MB.
  - A look still holds six composed canvases, as today.
- **What does get repacked:**
  - the sample's per-frame PNGs and parts into today's rows: walk col k goes to rows 0-3, idle to rows 8-11, in the
    order N, W, S, E, and walk col 0 is idle col 0;
  - the letters into layers and keys;
  - the head keys into every frame, by the head table.
- **sh_index.py checks each sheet:**
  - its size;
  - that every frame the plain 1x layer's row has is drawn;
  - that the feet sit on row 60;
  - that colours come only from the layer's keys and the outline;
  - that `#ff00ff` appears only in hats;
  - that there is no soft alpha.

### 4.6 The gate before any src/ or spr/ commit

**Build** the gate build of PIPELINE §10.6c ("Gate build"):
1. Make a scratchpad folder with g2d linked to src file by file, including the new module.
2. Link spr/, including spr/sh.
3. Copy build_release.py in as build.py and run `python3 build.py`.
4. Serve it with `python3 -m http.server <free port>`.

Then, with `U=http://127.0.0.1:<port>/test2d_rel367.html`, run from hollow-acre/2d/tools:

```
node smoke.js $U                                   # flag off: state [32,true,true] ERR []
node smoke.js "$U?sh=1"                            # flag on: the same line
node smoke.js "$U?sh=1" 390 844 --mobile           # flag on, phone: the same line
node smoke.js "$U?hd=1"; node smoke.js "$U?hd=1" 390 844 --mobile   # until ?hd=1 is retired
cd art2x && for t in test_hd test_pl2 test_ramp2 test_hats2 test_tile2 test_outfit2 test_face2x test_hud2 \
  test_pl2fix test_peers2x test_wardui2 test_beardtie2 test_port2; do node $t.js $U || echo FAIL $t; done; cd ..
node test_gender.js $U; node test_idiot_fixes.js $U
python3 art2x/hd_index.py --check                  # 0 errors
python3 art2x/reset/sh_index.py --check            # new, 0 errors
node art2x/test_sh1.js $U                          # new: the reset hookup
```

**The flag-off pixel comparison.**
- Build the parent commit and the candidate the same way. Serve both, and compare them without the flag:
  - the composed player sheets (walk plus the five tools) for 11 or more looks, on both bodies;
  - the HUD face;
  - the wardrobe's lists;
  - the requests: none to spr/sh or sh1;
  - the page errors.
- The result must be 0 differences.
- The scripts are the coordinator's scratchpad qa/js/runN.js and runN2.js (old build on port 8842, new on 8841; the
  method is in V2_PLAYER_QA.md, "Without ?hd=1").
- They are not in the repo. Commit a copy as tools/art2x/reset/test_flagoff.js in step 0.

**test_sh1.js (new, step 0).** With the flag on, it checks:
- each body's reset sheets, composed for a look whose layers all exist;
- the fallback to today's path for a look that lacks one;
- shforce;
- that recolours at the first picks equal the art;
- the anchors on both bodies (brows, lipstick, the fear face);
- the tools per frame, with their tips;
- the HUD face;
- a friend of the other body.

With the flag off, it checks that nothing is requested from spr/sh.

**Also:**
- run memhd.js and perf.js with `?sh=1` against flag off, on the phone and the desktop. The expected result is the same
  as today.
- The coordinator's gate.sh (scratchpad) runs the smoke trio with ?hd=1, 12 of the art2x tests and hd_index. For P1,
  add the ?sh=1 smokes, test_port2, test_gender, test_idiot_fixes, sh_index and test_sh1.

---

## 5. Calls for the coordinator (decided)

The owner said on Dec 19: "Don't ask me do what you think is best". These calls are recorded in OWNER_QUEUE.

1. **The flag:** `?sh=1`. It keeps the canvas at 1x and leaves `?hd=1` and its tests alone.
2. **Tools:** drawn per frame.
3. **Spellcast:** not drawn for the player. It is filled from idle unless a scene needs it.
4. **Run:** judged against the walk strips, since the library has no Sun Haven run.
5. **The owner's garments that exist only in v2:** they get 1x versions in B5. **Weapons** keep the axe art at 1x until
   someone asks otherwise.
6. **Default looks under the flag:** her sample costume for the female body, and the man's new concept for the male
   body.
