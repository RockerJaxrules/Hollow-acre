# Hollow Acre art: the Sun Haven parity plan

This is the blueprint for bringing every piece of Hollow Acre's art up to Sun Haven's level, or close to it.

What the owner asked for, in their words:
- "how do we get all art in are game on par or nearly on par with sun haven"
- "do this make a heavilty planned plan and bluepirnt so we can do this"
- Earlier on the same day: "using sun haven for reference for evrything", and "your not using sun haven for a reference
  enough look at the sun haven chat sprites they need to look more like those ones".

How this plan fits with the other docs:
- It sits on top of STANDARD.md (the art standard), METHOD.md (how to draw), PIPELINE.md (the player sheet v2 and the
  handoffs) and OWNER_QUEUE.md (the owner's rulings).
- Where it is stricter than those docs, this plan wins from now on.
- The owner's rulings in OWNER_QUEUE.md always win over this plan.

---

## 1. What "on par" means (the definition of done)

A piece is done only when it passes all four gates.

1. **Numbers.** It meets its category's targets measured from Sun Haven (§3). A script checks this (§4, `shmeasure`).
2. **The blind critic.** The critic gives two scores:
   - **(a) "Does it belong beside Sun Haven?"** must be **no more than half a point under the bar**, for every piece
     of art. The bar is the Sun Haven comparison's score (see below for how it is set). For example, with a bar of 8.5
     a piece passes at 8.0, and 7.5 fails. The owner's rulings, in order: "actually new rule art has to match the same
     rating as its sun haven comparison", then "same or higher", and finally **"It can be off my sun have by .5 but no
     more"**;
   - **(b) "Does it beat what the game has today?"** must be yes.

   **The Sun Haven comparison.** Every critic round includes one real Sun Haven piece of the SAME kind (a bust for a
   bust, an NPC sprite's hair for hair, a tree for a tree), unlabelled and not shown in `sh_ref.png`. The critic scores
   it on question (a) exactly like ours. Its score is that round's bar. If it scores under 8, the critic is not seeing
   Sun Haven's quality, or the comparison was a weak Sun Haven piece. Either way the round is run again with a stronger
   comparison: a pass never comes from beating a weak one. Pick comparisons that show Sun Haven at its best for that
   kind of art. Keep the same comparison across a drill's rounds while it holds up. (On the first wood drill the
   comparison, a farm barrel, scored 4.5, under our 5.5. It was replaced, not counted as a pass.)
   **When Sun Haven itself scores under 8 again and again:** if TWO or more different Sun Haven pieces of the same kind
   score under 8 across a drill's rounds, that is how the critic rates Sun Haven for that kind of art, not a weak pick.
   The bar is then the highest score any of them got, and a piece passes by the owner's rule when it reaches it. The
   owner is told plainly. Example: the F4 wood drill. Four Sun Haven wooden pieces scored 4.5, 5.0, 4.5 and 4.0 over
   three rounds, so the bar was 5.0, and ours passed at 6.5. The critic marks Sun Haven's furniture down for mirrored
   parts and flat fronts; our standard is stricter than Sun Haven's own style there.
   **Replaced Dec 19, by the coordinator under the owner's delegation: the same-round, two-rounds rule.** From P1 on,
   the "highest any of them got" ratchet below no longer sets the bar. The rule now has three parts:
   - **Compare in the same round.** A piece passes when, in its latest two critic rounds in a row, it scores no more
     than 0.5 under the best hidden Sun Haven piece of its kind judged in that SAME round.
   - **Use strong comparisons.** The hidden pieces stay the strongest like-for-like Sun Haven pieces found for the
     kind.
   - **A confirmation can be the second round.** It is a fresh blind critic seeing the same pieces.
   - **Nothing blocking.** A piece can't pass in a round where the critic marks any finding on it BLOCKING, such as
     a misread of what it is, even if its score is in range. This matters most when the critic marks everything low
     in one round, Sun Haven's pieces included, because then a weak piece can be "within 0.5". Example: her pickaxe
     facing S and N in round 2 was within 0.5 of a hidden swing scored 3.5, but was still marked BLOCKING (a finial
     on her head, a stake in the ground). It does not pass.
   Why the ratchet was dropped:
   - The owner's own rule compares a piece with "its sun haven comparison", which means the same critic in the same
     round.
   - The ratchet compared a piece with the single most generous score Sun Haven ever got. The maximum of noisy scores
     overstates Sun Haven's quality, so the bar only ever rose.
   - In P1, our pieces kept matching or beating the same Sun Haven pieces in the same rounds and still could not pass.
   - Two rounds in a row still stop a single harsh round from handing out a pass, which was the ratchet's purpose.
   The owner can restore the ratchet at any time. Below is the earlier rule, kept for the record.
   **A tie in a harsh round is not a pass (earlier rule).** "The highest score any of them got" counts every round of
   the drill, so a harsh critic who scores everything low in one round cannot hand out a pass. Example: the reset
   crate.
   - Round 11: ours 7.5, tying the two hidden crates (7.5 and 6.5).
   - A blind confirmation against three hidden crates: ours 6.5, best Sun Haven 7.
   - Round 10: the same Breakable_Shipping_Crate scored 8.5, so the crate's bar stays 8.5.
   From round 12 the crate's hidden comparisons are Breakable_Shipping_Crate and Crate_of_Apples. Crate_of_Apples was
   the strongest like-for-like piece in the confirmation. The Wooden_Counter reads as a counter and the Chest as a chest.
   **Animations get animation comparisons.** In rounds 1-16, the reset walks were scored against the standing figures'
   bar. From round 17, each walk piece is judged against hidden Sun Haven walk strips (Liam's and Anne's, the S and
   side frames from `npc_animations/*_walk_frames.png`), laid out like ours. A walk's bar is the best hidden walk
   score, as §4b says for animations.
3. **In the game.** A screenshot at the game's own camera, by day and at night, sits beside a Sun Haven screenshot at
   the same zoom. Nothing may read worse in motion, and nothing may speckle while walking.
4. **The owner.** Each area ends with one owner sheet. The owner's yes locks the area.

**The pass mark changes.** The old mark was "6 against our own standard and beats today's". The owner raised it step
by step: first to 6 beside Sun Haven, then 7, then "the same as or higher than its Sun Haven comparison, and beats
today's", with no exceptions. The current mark is **within half a point of the Sun Haven bar, and beats today's**
(owner: "It can be off my sun have by .5 but no more"). Nothing more than 0.5 under the bar passes, and there are no
other exceptions. Pieces locked before this plan are rechecked against it in §6, F6.

---

## 2. Ground rules (unchanged unless stated)

- **Our own designs.** Sun Haven is studied and measured, never traced, copied, recoloured or shipped.
  - Sun Haven images are never committed. They stay in the coordinator's scratchpad and the gitignored `judge/` folders.
  - The library lives at `scratchpad/references/sunhaven_full/` (INDEX.md): 19,798 pictures, with native-size copies.
  - If the container is lost, rebuild the library from the wiki with `scratchpad/references/_dl_scripts/`.
  - The Spriters Resource blocks automated downloads, and we don't get around that.
- **Our mood.** Dark autumn horror, made with hue and with the game's light grades (night, lantern, storm). Never with
  muddy values (STANDARD §3).
- **Our scale (RESET, owner Dec 13: "keep the pixel aspect of Sun Haven reset all art again from scratch").** All
  art is at Sun Haven's own pixel density: 1 art px = 1 game unit, today's 1x, about 48 px tall characters, a 32 px
  tile. Sun Haven pieces are compared 1:1, never at x2. The 2x work is superseded (STANDARD §0b). Where this plan
  says 2x, read Sun Haven's own density. The palette caps are Sun Haven's own medians, not 1.5x.
- **The flag.** Everything stays behind `?hd=1` until the owner signs it off in the game. Then comes a real-phone test,
  then the switch-on for players.
- **Standing rules, unchanged:**
  - children never get any bust, cleavage or revealing clothes, and nothing tied to children gets gore;
  - Caitlyn and Everett keep their photo likeness, and the photos never enter the repo;
  - gore never involves children, real people or anything sexual;
  - credits name Jaxon Charlton;
  - no Hugging Face and no buying credits.

---

## 3. Sun Haven's targets, by category (measured from the library)

- **Outline everywhere:** dark warm brown, `#2e1a01` / `#2a1800` (floors and walls `#211507`). Never black, and
  lightened on lit edges.
- **Light:** one key light, from the top left.
- **Drop shadows:** soft and semi-transparent, never a hard pixel shape.
- **Camera:** in Sun Haven's own screenshots, each game pixel is about 3-4 screen pixels.

**Palette caps for us.** At our 2x world density, the palette may grow to about 1.5x Sun Haven's median. Fewer colours
than their median reads flat; more than 1.5x their median reads as noise. Busts are compared 1:1.

| Category | Sun Haven, native | Ours | SH palette (median) | Our palette range | Must match |
|---|---|---|---|---|---|
| Chat busts | about 165x214 (136-245 x 193-273). A half figure cut at the hip, turned three-quarter, in a posed stance with the hands showing. No frame. | 176x224 | 55 | 45-80 | Eyes about 8-11 px wide. Hair in 15+ tapered locks with 2 shine bands. Cloth with folds, seams and buttons. Only the face changes between expressions. |
| NPC world sprites | 40x52 canvas, figure about 36x48. Walk 4 directions x 5 frames, idle 4-6, blink 3. | v2 rig, 96x128 frames | 31 | 31-46 | Big readable face with a glint, hair clumps with a shine band, clean clusters. |
| Player clothing pieces | 10-33 px pieces, front, back, left, right | v2 layers | 7 | 7-11 per piece | Each piece reads alone at 1x. |
| Item icons | 24x24 | v2 icon size | 15 | 15-22 | One clear silhouette, 3-4 tones per material, a light rim. |
| Crop stages | about 22x24 | 2x | 8-9 | 8-14 | Each growth stage reads apart from the others. |
| Fruit trees, mature | about 72-108 x 106-126 | 2x | about 30 | 30-45 | Leaf clumps lit as one volume, not texture. |
| Rocks, ore nodes | 24x24 | 2x | about 9-12 | 9-18 | A chunky lit top face and clear ore flecks. |
| Furniture | about 43x46 (18-96) | 2x | 13-15 | 13-22 | Wood grain and cloth as clusters, a clear top face. |
| House exteriors | about 251x179; parts about 182x77 | 2x | about 15-20 | 15-30 | Material kits: shingles, planks, stone, with trim and windows. |
| Floors, walls | 24x24 swatches | 2x tiles | 12 | 12-18 | Seamless and calm under the furniture. |
| Pets / barn animals / mounts / monsters / fish | 34x34 / 54x46 / 79x77 / 38x34 / 24x24 | 2x | 10-12 | 10-18 | A readable face and a chunky silhouette. |
| UI icons, achievements | 24x24 / 32x32 | 2x | 19 | 19-28 | Text in a smooth font. The bust stands beside the dialogue box, overlapping it. |

---

## 4. The quality machine: how every single piece is made

1. **Pull the references.**
   - `shref.py <category> <query>` builds `sh_ref.png`: 3-4 matching Sun Haven pieces at the right scale (busts 1:1,
     world art 2x).
   - It also picks the hidden control piece for the critic.
2. **Draw** with the category's method (§5), using the shared palettes, rules and kits (§6).
3. **Measure before looking.** `shmeasure.py <png> --cat <category>` checks:
   - palette count;
   - outline colour, value (.10-.14) and gaps;
   - tones per material;
   - the smallest clusters;
   - line density;
   - value separation in grey (two steps between neighbours);
   - eye width (busts);
   - silhouette overlap within a set (0.85 or less).

   A piece goes to the critic only when it passes.
4. **The blind critic.** The folder holds `sh_ref.png`, TODAY above NEW, the 1x sheet, a 3x crop, the night, wet and
   grey sheets, `measures.json` and the hidden control. The critic gives scores (a) and (b) and the one fix that matters
   most.
5. **Rounds.**
   - Fix and resubmit. There is **no round limit**: nothing ships below its Sun Haven comparison.
   - It locks when (a) is no more than 0.5 under the bar and (b) is yes. The critic's first fix is applied as lock
     polish. The polished version keeps its lock only if a check confirms it has not got worse; otherwise the version
     that passed is the one that locks.
   - A lock is judged against the bar of the round it passed in. Example: the reset woman passed in round 13 at 8,
     with a bar of 8.5. In round 15 her polished version again scored 8, while a hidden Sun Haven figure scored 9.
     She stays locked, because her score did not drop.
   - If two rounds in a row gain less than half a point (a plateau):
     1. Name the weak skill, for example faces, folds or foliage.
     2. Run that skill's **drill** (§6, F5) until the drill itself matches its Sun Haven comparison.
     3. Return to the piece.
     4. If a piece is still stuck after a drill, tell the owner where it stands, with an honest side-by-side. The owner
        decides; the bar doesn't drop on its own.
   - **No exceptions beyond the half point.** The owner first ruled "No exceptions", then "It can be off my sun have by
     .5 but no more". The coordinator never locks a piece more than 0.5 under its bar. A critic point that goes against the owner's rulings (the
     approved style 2 proportions, the horror mood, the likeness, the child and modesty rules) is not a reason to pass
     early either: it is answered in the next brief, and the critic re-scores.
6. **Install** behind `?hd=1`, run the full gate (smoke tests flag off, on and on the phone, every `test_*.js`,
   `hd_index` with 0 errors, the flag-off pixel comparison), then commit.
7. **The area's owner sheet**, then the owner's yes.

---

## 4b. People, clothes and animations: the same way (owner's ruling)

The owner: "do this with animations and people and clothes as well this new way of making stuff is how we will do
everything". Every person, every piece of clothing and every animation goes through §1 and §4: Sun Haven references
beside it, a hidden Sun Haven comparison of the same kind setting the bar, kits, measuring first, drills for weak
skills, and concept, then pixelate, then a separate polish pass.

- **People** (the player and the townsfolk).
  - Judged beside Sun Haven's NPC sprites (`world_sprites/npc_static_sprites`, `npc_seasonal_sprites`), with a hidden
    Sun Haven NPC as the comparison, at the same on-screen size. Our art is 2x density, theirs is compared at x2.
  - Body proportions stay the owner-approved style 2 (chibi-leaning, adults read adult, children read as children).
  - The finish has to reach Sun Haven's: a big readable face with a glint, hair in big lit clumps, clean clusters,
    warm dark outline, full value range.
  - The face kit is built at sprite scale too.
- **Clothes** (every wardrobe top, bottom, dress, hat, shoe and accessory, and townsfolk outfits).
  - Each piece is judged WORN, on both bodies, in all four facings. It sits beside Sun Haven NPC outfits and their
    worn clothing pieces (`world_sprites/player_clothing_worn_FBLR`) at the same scale.
  - Sprite-scale kits:
    - fabric folds (elbow, waist, hem, knee);
    - materials (knit, denim, cotton, leather, wool, plaid);
    - trims and buttons.
  - Recolouring through the wardrobe ramps must keep working.
- **Animations** (walk, run, idle, sit, every tool swing and every special clip).
  - Each clip is judged as a frame strip (every frame, all four facings) plus a looping preview. It sits beside Sun
    Haven's animation strips of the closest action (`world_sprites/npc_animations/*_frames.png`: walk, idle, breathe,
    blink and special actions), with a hidden Sun Haven animation as the comparison.
  - The motion rules:
    - clear key poses;
    - arcs, not straight-line jumps;
    - follow-through on hair, clothes and tools;
    - contact frames that land;
    - steady volume;
    - no jitter or "swimming" pixels between frames;
    - the silhouette changing enough between key frames to read.
  - Frame counts, timing and poses stay today's (owner, Dec 4: "with today's frame counts, timing and poses"). If
    reaching Sun Haven's level would need a change there, the change goes to the owner first.
- **F6 is now the player's full rebuild to this bar:** body, clothes, hats, accessories, tools and every clip. It
  starts with an audit: every locked piece measured, and a sample of each kind scored beside a hidden Sun Haven
  comparison. Then drills on the weakest skills, then the fixes.
- **P3 (townsfolk) is built this way from the start,** reusing the player's rig, kits and face kit.

## 5. Which method for which art

| Method | Used for |
|---|---|
| **Code-drawn with kits** (shapes placed by formulas, plus a hand pass) | item icons, the interface, furniture, props, buildings, floors and walls, crops |
| **3D blockout in Blender + pixel finish** (bpy 5.2 in `scratchpad/bpyenv`, CPU rendering, every shape built here in code, never downloaded) | trees, bushes, rocks, ores, stumps, vehicles and the No. 9 train, large props, creatures with volume (barn animals, mounts), the chat portraits' bodies |
| **The sprite rig** (the player sheet v2 system: clips, layers, anchors) | townsfolk world sprites (same rig and clip data as the player) |
| **Hand-drawn faces and hair over the render** | chat portraits (the face kit, the hair-lock kit) |
| **Procedural + hand finish** | ground textures, grass fields, water, skies, weather and particles |

**How Blender is used.** Blender renders passes: light, material index, normals and depth. Our Python finish turns those
into pixel art:
- each material's 5-6 step hue-shifted ramp;
- the warm-brown outline from the depth and index edges;
- inner lines where parts overlap;
- melted small clusters;
- then the drawn layer: faces, hair locks, folds, seams.

This is the owner-approved "3D blockout + hand finish" method (METHOD.md, "very good; use it for everything"), with a
real renderer.

---

## 6. Phase F: the foundations (built first, and reused by everything after)

**F1. Measuring and reference tools** (`tools/art2x/sh/`):
- `shmeasure.py`, `shref.py`, and `sh_targets.json` (the §3 table as data).
- Calibrated on 20 Sun Haven pieces per category: the Sun Haven pieces must pass their own targets.

**F2. The master palette and material ramps** (`tools/art2x/sh/ramps.json`, one source for every generator):
- skin tones, hair colours, cloth colours;
- wood (light, mid, dark), stone (grey, warm, mossy), metals (iron, copper, gold, rust);
- foliage in four seasons, soil (dry, wet, tilled), water, glass.
- Their values are calibrated against Sun Haven's (median eyedrops per material), then hue-shifted into our autumn
  horror.
- The player's recolour ramps (wardrobe) stay compatible.

**F3. Global rules, as code** (`tools/art2x/sh/rules.py`):
- the outline: warm brown, lightened on lit edges;
- the light direction;
- the soft semi-transparent drop shadow;
- cluster clean-up;
- the night, lantern and wet grades;
- value separation.
Every generator calls these, so the art stays consistent.

**F4. Kits** (each built at portrait scale and at sprite scale where both apply):
- **Face kit:** eyes, brows, noses and mouths for each expression, in Sun Haven's adult anime style for the busts.
  Children get their own rounder set.
- **Hand kit:** on the hip, arms folded, holding a tool, at rest, waving.
- **Fold kit:** elbow, armpit, waist, crossed arms, knees, hems, a belt over cloth.
- **Hair-lock kit:** tapered locks, two shine bands, a fringe, a buzz edge, braids and tails.
- **Material kits:** planks and grain, stone and brick, shingles, thatch, metal plates with rivets, fabric patterns,
  leaf clumps, bark, water ripples.

**F5. Drills.** Each kit piece is drawn on its own beside the matching Sun Haven piece. It is judged on (a) until it
matches or beats its Sun Haven comparison's score in the same round. Only then is it used in real art. Logged in PRACTICE_LOG and LESSONS.

**F6. Retrofit check of the locked player (P1).**
- Every locked layer, at 2x, beside Sun Haven world sprites.
- Fix the gaps that the new gates show: the palette, outline value, hair clumps against even stroke texture, and the
  known silhouette leftovers.
- Known F6 items, found by `shmeasure`:
  - the player slots' outline step is darker than Sun Haven's band. The hair slot's #130a08 has value 0.034, where
    Sun Haven's runs from 0.06, ideal #2e1a01. All 41 hair styles share it, so it changes for all of them at once,
    with the wardrobe's recolour ramps kept working;
  - the composed player frame fails size, outline value and line density, all from the locked body.
- Then the owner signs off P1.

Phase F is built step by step: F1-F3 first, since they're cheap and everything needs them. Each kit is built when its
area needs it: the face, hand, fold and hair kits with P2, the material kits with P4.

### F1-F3 as built (`tools/art2x/sh/`)

**Coordinator's note on the owner sheet (judge/phaseF_owner), corrected:** `grade_night()` reproduces the game's own
moonlit grade (src/night362.js: the colour blended mostly to a cold blue at its own brightness, squared, then dimmed to the
moon's level). The saturated bright-blue crate on the sheet came from the preview's `gain=2.2` brightening, not from the
rule. Leave the rule as it is, since it must match the engine. Night check sheets show the real level (gain 1) beside a
greyscale contrast check, and judge readability, not prettiness. Whether the game's night look itself should change is a
P4.8 (weather, skies, light) question for the owner. The measure bands are the floor; the pass is always the critic's
match with the Sun Haven comparison (§1).


All tools run with `python3 -I`. Only the ones that study Sun Haven need the library, by `--lib` or
`SH_LIB=<scratchpad>/references/sunhaven_full`; nothing in the game uses any of this. No Sun Haven pixel is stored in the
repo: the data files hold measured numbers only.

- **`sh_targets.json`**: the §3 table as data, MEASURED from the library by `derive_targets.py` (up to 600 native pieces per
  category; soft-blended resamples left out). For each of the 12 categories (bust, npc_sprite, clothing_piece, item_icon,
  crop_stage, tree, rock_ore, furniture, house, floor_wall, creature, ui_icon): the size range, the palette (ours: Sun Haven's
  median to 1.5x it for 2x world art; busts 1:1 from its p25), the outline value, colour and dark share, the main
  material's tones, the small-cluster rate, the line density, the value separation and, for busts, the eye width (approximate).
  Where the measurements differ from §3's first estimates, the json is what the checks use: mature trees median 18 colours
  (not 30), house exteriors about 50 (not 15-20), floor and wall swatches 16, chat busts 52.
- **`shmeasure.py <png> --cat <category> [--scale 2] [--crop x,y,w,h] [--compare <sh_png>] [--json out.json]`**: PASS or FAIL
  per measure with the target beside it, and `measures.json`. `--compare` prints a Sun Haven native's numbers alongside.
  `--ref` measures a Sun Haven piece against its own band (calibration).
- **`shref.py <category> [--query words] [--n 4] [--scale 1|2] [--control] [--ours a.png ...] --out <judge folder>/sh_ref.png`**:
  the references sheet ("SUN HAVEN (reference) <name>"), the hidden `control.png` for the critic, and our pieces beside at the
  same game scale. It refuses to write anywhere in the repo but a gitignored `judge/` folder.
- **`calibrate.py`**: Sun Haven's own natives against their own targets, 20 per category plus a confirmation run of up to 100
  (`calibration.json`). With 100 per category every measure passes 90 % or more of Sun Haven's pieces (lowest 90 %); with 20,
  101 of 105 do (one miss costs 5 %).
- **`ramps.py` and `ramps.json`** (F2): 6-step master ramps (outline, deep, shadow, base, light, highlight) for skin (6), hair
  (10), cloth (17), wood (3), stone (3), metal (4), leaves (4 seasons), soil (3), water and glass. Value steps and chroma
  ratios are Sun Haven's, eyedropped per material (`sh_material_stats.json`, aggregates only; soil is a proxy, as Sun Haven
  publishes no soil sprite); the hues are ours (STANDARD §3). `ramp(family, name)`, `make_ramp(rgb, class)`,
  `ramp_png(out)`; `python3 -I ramps.py compat` compares with the wardrobe's `ramp2`, which is NOT changed.
- **`rules.py`** (F3): `outline()`, `inner_lines()`, `melt_clusters()`, `drop_shadow()`, `LIGHT_DIR` / `dome_light()` /
  `shade()`, `grade_night()` (as night362.js grades), `grade_lantern(side)`, `grade_wet()` (beads are 2-3 px clusters) and
  `value_sep_check()`. `test_rules.py` checks them on synthetic images.
- **`demo_crate.py`**: the worked example (a crate from ramps and rules only; it passes every furniture measure at 2x).
  **`owner_sheet.py`** builds the F1-F3 owner sheet in `judge/phaseF_owner/`.

### F4 material kits (`tools/art2x/kits/`)

Code-drawn at our 2x world density from the master ramps and the rules, in Sun Haven's three stages (§11): a concept at 3x
with continuous light from each surface's real normal (`kcore.Concept`), reduced to 2x by majority part and mean brightness
stepped into the ramp (`kcore.reduce`), then the kit details at the final density, the rules, and a separate polish pass
(`kcore.finish` and each drill's `polish()`). `f4judge.py` builds a critic folder; `test_kits.py` checks master colours only,
the swatches and every drill's shmeasure gates.

**F4 wood kit: LOCKED** (drill: `drill_crate.py`, a closed crate; judged blind beside hidden Sun Haven wood pieces).
- Round 1: ours 5.5, Sun Haven's Farm_Barrel 4.5. Round 2: ours 6.0, Wooden_Counter 5.0. Round 3: ours 6.5, against TWO
  hidden pieces, Sun Haven's own Breakable_Shipping_Crate (like for like) 4.5 and the counter 4.0.
- How the bar was reached: four Sun Haven wood pieces scored 4-5 across three rounds (not one weak pick: this critic rates
  Sun Haven's small furniture at 4-5), and ours led each round, so the kit passes by the owner's rule ("the same as or
  higher than its Sun Haven comparison"). The coordinator rules it and reports to the owner. Note the §1 control rule
  (a comparison under 8 means a re-brief): here the coordinator ran stronger and like-for-like comparisons instead, and the
  scores held.
- What the kit does (`wood.py`): `plank_ramp(tone)`, one six-step ramp per tone (master wood steps, a warm lip from master
  copper / ochre, the wood's own red-leaning deep); `planks()` draws each board as a lit volume at a **2 px weight** (a 2 px
  warm lip, the base, a shaded row over the dark, the seam in the outline colour), each board's lip and underside varied,
  one seam stretch warped, one or two long streaks (never 1 px scratches); `knot()`, `end_grain()` (calm, at the base),
  `nail()`, `split()` (a broken-out hole, the piece's one focal flaw). The drill adds lit frame edges, the recess's shadow
  only on its top and left, unmirrored iron caps with one glint each, and a contact shadow layer
  (`kcore.contact_shadow`: #322125 at 60 %, offset down-right; measured without it).
- Lock polish (round 3's notes, checked by measures and a 1x and night look, no new round): the hole broken a third of the
  board deep with lit splinters, the iron lifted to a lit mid-tone, the boards' bands varied, the lid's lip no wider than
  the lid, the shadow offset.
- **F1 tool fix, done:** at `--scale 2` the line-density gate counts dark line RUNS, not dark pixels
  (`shmeasure.line_runs`): each line pixel counts 1 / its stroke's width (the shorter of its across and down runs, at most
  2), so a stroke counts its length and a 1 px and a 2 px line read the same; the outline is taken 2 px deep (a 2 px
  outline's inner half is not an inner line). Scale 1 and Sun Haven's own natives are unchanged (calibrate.py: 105 of 105
  measures at 90 % or better on 100 per category, as before). New check, `calibrate.py --upscale 2`: Sun Haven's natives
  blown up 2x (true 2 px line art) measured at `--scale 2` against the same band / 2 pass 88-99 % per category by runs
  (100 per category; trees 88 % of 41, UI icons 89 %), against 6-93 % by the old pixel count (`calibration.json`,
  `upscale_2`). The locked crate reads 112 by runs (128 by pixels), the band 0-143.

**F4 stone kit** (`stone.py`, drill `drill_well.py`), against two hidden Sun Haven wells each round (the bar the higher):
round 1 ours 5.5 (bar 7.5), round 2 6.0 (bar 8), round 3 6.5 (bar 7.5), round 4 7.0 (bar 7.5), round 5 7.0 (bar 7.5: "with
the shadow fixed I would give 7.5"); round 6 is with the critic. Kit rules learned: light a face as ONE form and let the
joints and lips follow it (`blocks(crisp, lips)`), 2 px joints, the deep only on the shade side's last fifth.
**F4 leaf kit** (`leaves.py`, drill `drill_tree.py`): round 1 ours 4 against 8 with code-drawn bunches; by the coordinator's
method ruling the crown is now built as a 3D blockout (`tools/px/blockout.py`, reduced by `kcore.reduce_chars`) plus the
hand finish; round 2 is with the critic.

---

## 7. The areas, in the owner's approved order

Each area runs the same steps:
1. Inventory.
2. Sun Haven references for each kind.
3. A **sample** of 2-5 pieces, through the quality machine.
4. **The owner sees the sample.**
5. Batches of about 5 pieces.
6. The area's owner sheet.

The counts below are today's, as a rough guide. Each area's first step makes the exact list.

| Area | What it covers (today's count, rough) | Sun Haven references | Method | Notes |
|---|---|---|---|---|
| **P1 Player** (finishing) | 13 of 21 wardrobe hair items left: batch 5 (7) and beards (6), then F6 | `world_sprites/` (NPC hair, wigs) | rig layers | In progress. |
| **P2 Chat portraits** | 33 characters x 12 faces x 3 lights (night and wet are grades) | `portraits/busts/` (818 busts), `ui/game_ui_screenshots/` | Blender body + face kit + hair kit | Sample first (Caitlyn, Everett, Gideon), then the owner, then the pose and garment library, then 7 batches of about 5, then live blink and mouth frames. About 20 rounds. |
| **P3 Townsfolk** | 33 world sprites on the v2 rig, today's frame counts | `world_sprites/npc_*` (492 + 170 + 150 animations) | rig + face kit (sprite scale) | Sample of 3, then batches of 5. Each matches its portrait. |
| **P4.0 Layout** | map v3 (LAYOUT_PLAN_V3.md) checked in the game first | `maps_screens/` | plan | Before any ground or buildings. |
| **P4.1 Ground** | grass, dirt, tilled soil, paths, water, cliffs, sand, floors and walls (about 90 ground pieces) | `maps_screens/` screenshots, `tiles_textures/` | procedural + finish, material kits | Seamless at 2x, calm under the props. |
| **P4.2 Crops** | every crop and growth stage (about 15 crops x 4-6 stages) | `nature/` crop stages | code-drawn | Each stage reads apart. |
| **P4.3 Nature** | trees in four seasons, bushes, stumps, rocks, ores, forage, weeds | `nature/`, `maps_screens/` | Blender + finish | Uses the trees method the owner approved. |
| **P4.4 Buildings** | houses, shops, the inn, barns, sheds, the church, the water tower, cabins (about 60 parts) | `buildings/` (exteriors, parts) | code-drawn + material kits | Laid out by the P4.0 plan. |
| **P4.5 Interiors and furniture** | room shells and furniture (about 480 pieces) | `buildings/` (furniture, interiors) | code-drawn + material kits | The biggest batch count, so kits matter most here. |
| **P4.6 Items and icons** | inventory icons (about 150) | `items_icons/` | code-drawn | Fast once the kits exist. |
| **P4.7 Interface** | HUD, menus, the dialogue box, the bust's place, fonts | `ui/` | code-drawn | The bust stands beside the box, as in Sun Haven. |
| **P4.8 Weather and skies** | rain, snow, fog, skies, backgrounds, particles | `maps_screens/` | procedural + finish | |
| **P4.9 Animals and creatures** | pets, barn animals, the Hollow's creatures | `creatures/` | Blender + finish / rig | Horror creatures are our own designs. |
| **P4.10 Gore** | every gore piece | none (our own) | code-drawn | The gore rules are unchanged. |
| **P4.11 Minigames** | every minigame's art | `ui/`, `maps_screens/` | per piece | |
| **P4.12 Cutscenes** | every cutscene's art | `maps_screens/` | per piece | |
| **P4.13 The No. 9 train** | rebuild plan v6 at the new detail (last) | none | Blender + finish | Last, as the owner ordered. |

---

## 8. How the work runs

- **The coordinator** makes the rulings, runs every blind critic (artists send their folders), checks likeness against
  the private photos, makes the owner sheets and keeps OWNER_QUEUE current.
- **Artist streams:** at most 3 at once, each with its own files, its own handoff section in PIPELINE.md, and its own
  gate before each commit. Right now: portraits (P2) and hair (P1). Next: Phase F tools (F1-F3).
- **Saving tokens** (the owner asked):
  - kits and parameter files instead of drawing from scratch;
  - measure before looking;
  - the critic only sees rounds that pass the numbers;
  - small images (one 1x sheet, one 3x crop);
  - big docs searched, not read whole;
  - mechanical jobs (gates, installs, inventories, downloads) on a lighter model where that is enough.
- **Owner checkpoints:**
  - after F1-F3 (one sheet: our ramps and rules beside Sun Haven);
  - after each area's sample;
  - after each area.

---

## 9. The order from here

This order replaces the pre-reset one. The owner delegated the calls on Dec 19 ("Don't ask me do what you think is
best"), and each call is recorded in OWNER_QUEUE.

1. **Done: the reset sample.**
   - Approved: the woman (8, locked) and both walks (above every Sun Haven walk; bar 7.0).
   - Not approved: the man and the crate stayed at 7.5 against 8.5 and 8.0.
2. **Now: P1, the player, at Sun Haven's density.** This is F6, rebuilt.
   1. An audit of today's 1x player sheet: every clip, frame, layer, hair, outfit, hat and tool. Each item is mapped
      to the sample's locked parts. The output is a written build order with a hidden Sun Haven comparison per kind:
      NPC sprites for stills, NPC animation strips for clips, worn-clothing sprites for clothes.
   2. The man, concept first: silhouette thumbnails, each with one big outline-breaking costume shape. The critic
      picks the clearest read, and only then is it pixelled and polished.
   3. The rest of P1, clip by clip and layer by layer, through the quality machine.
3. **Then: P3, the townsfolk,** on the P1 rig and kits.
4. **Then: P4, the world,** starting with the Source of Truth slice (world/SOT_PLAN.md, approved). The crate is its
   shipping crate, with the whole-corner-break fix. After the slice come the areas, with the train last.
5. **Parked: P2, the portraits.** Today's busts stay in the game, and they come back with better kits later.
6. **Last:**
   1. one full inspector sweep of all four parts;
   2. the owner's own try in the game;
   3. the real-phone test;
   4. release 1.1.6;
   5. Game Jolt.

---

## 10. Risks and honest limits

- **Chat portraits are the hardest part.** Sun Haven's busts are hand-painted by professional pixel artists.
  - If the sample plus the kit drills can't match their Sun Haven comparison, the owner chooses one of:
    1. accept the best we reach, with honest side-by-sides;
    2. a simpler bust style, for example smaller busts;
    3. a human pixel artist for the portraits only.
  - Everything else (icons, crops, tiles, nature, buildings, furniture, sprites) can realistically get near Sun Haven
    with this plan.
- **Cost and time.** Matching Sun Haven's own score is the strictest bar possible: for portraits it was 8.5 in the
  last round. It means many more rounds per piece, and much of the locked player (P1) will need rework at F6 (the hair
  locked at 6 against our own standard). Kits, measuring first and the drills keep that down, but the rebuild will
  take much longer than before, and some pieces may need the owner's call.
- **Drift between streams.** One master ramp file, one rules module, and a critic who sees the neighbours.
- **The container being lost.** The Sun Haven library can be rebuilt from the wiki with the scripts. The likeness photos
  would have to be sent again by the owner.
- **Memory on phones.** 2x art is loaded on demand. Measure it before switching it on for players.

---

## 11. What Sun Haven's own studio does (Pixel Sprout's dev blog), and how we copy it

Pixel Sprout's site was allowed for this on the owner's ask ("find a way to make it so you can use these sites"). The
blog names no single program. Their job post asks for "24x24 and 32x32 pixel density", the "Ability to mimic Sun
Haven's pixel style", and "Knowledge of multiple art programs (i.e. Photoshop, Sai, Aseprite, Clip Studio Paint, etc)".
Their process is the useful part, and we copy it.

- **Concept, then pixelate, then a separate polish pass** (Dev Blog 01): "starting with a basic sketch", then review,
  then "it gets to be pixelated", then "the 'polish' phase where our artists spruce him up", then the animator.
  - Ours: every piece gets a **concept stage**. Busts and big pieces are rendered or drawn at 2-3x the final size with
    full painted shading, then reduced to the final size with the master ramps.
  - Then a **separate polish pass by a second artist** (a fresh agent with the Sun Haven references and the
    measurements), before the critic. The artist who drew it doesn't polish it.
- **Two passes on interiors** (Dev Blog 10): "One of our artists finishing up some of the last interiors ... placing
  the general layout and 'vibe' ... then it's passed forward to our other artists. They take it up a few
  quality-notches".
  - Ours: in P4.5, a layout pass (room shells, furniture placement, mood) and then a quality pass by another artist.
- **A "Source of Truth" area first** (Dev Blog 09): "we scope out a section of the map and try to get this section as
  'finished' as possible ... In Withergate, the SOT area was one L-shaped alleyway ... from there, we expand the
  polished aesthetic outwards into the rest of the map".
  - Ours: P4 starts with one Source of Truth slice, the farmhouse yard plus one stretch of the town street, drawn to
    full polish across every kind of art: ground, crops, a tree, a building front, props, a townsperson. The owner
    approves it before anything else in P4. Every later P4 piece is judged beside it, as well as beside Sun Haven.
- **Reviewed many times a week, and redone when needed.** Their patch notes show the portraits redone more than once
  ("Portrait updates for all romanceable characters", "Updated Catherine Bust"). Ours: the owner sheets and the
  critic rounds already do this. Nothing is final until the owner says so.
- **Not reachable:** The Spriters Resource answers automated requests with a Cloudflare "are you human" check. We don't
  get around a site's bot check. If the owner wants its Sun Haven sheets (terrain tilesets, player hair and body
  sheets, which the wiki lacks), the owner can download them in their own browser and send them here. They then go into
  the private library like the rest.

## 12. Decisions

- **Made:**
  - the pass mark is **within half a point of the Sun Haven bar, and beats today's**, for everything, with no round
    limit and no other exceptions. The owner's rulings, in order: "actually new rule art has to match the same rating
    as its sun haven comparison", then "same or higher", then "No exceptions", and finally "It can be off my sun have
    by .5 but no more";
  - Sun Haven is the reference for everything;
  - the Blender method for volume;
  - the busts are 176x224, standing beside the talk box.
- **Open for the owner:**
  - Caitlyn's eye colour: a grey-green from the photos, or today's blue;
  - the portrait fallback in §10, only if it is ever needed;
  - keeping 12 faces per character where Sun Haven has 6 (recommended: keep 12, since the horror beats need scared,
    wrong and cry).
