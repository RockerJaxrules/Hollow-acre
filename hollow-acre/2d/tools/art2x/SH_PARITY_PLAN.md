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
   - **(a) "Does it belong beside Sun Haven?"** must be **7 or more, for every piece of art** (owner: "for portaits
     to pass they need to be 7", then "make eveyrthign 7");
   - **(b) "Does it beat what the game has today?"** must be yes.

   Every critic batch also includes one real Sun Haven piece, unlabelled, as a **control**. If the control scores under
   8, that round's scores don't count and the critic is re-briefed. This stops the critic going soft.
3. **In the game.** A screenshot at the game's own camera, by day and at night, sits beside a Sun Haven screenshot at
   the same zoom. Nothing may read worse in motion, and nothing may speckle while walking.
4. **The owner.** Each area ends with one owner sheet. The owner's yes locks the area.

**The pass mark changes.** The old mark was "6 against our own standard and beats today's". It was first raised to
"6 beside Sun Haven and beats today's" (owner: "do this"). It is now **"7 beside Sun Haven and beats today's" for
everything** (owner: "make eveyrthign 7"). Pieces locked before this plan are rechecked against 7 in §6, F6.

---

## 2. Ground rules (unchanged unless stated)

- **Our own designs.** Sun Haven is studied and measured, never traced, copied, recoloured or shipped.
  - Sun Haven images are never committed. They stay in the coordinator's scratchpad and the gitignored `judge/` folders.
  - The library lives at `scratchpad/references/sunhaven_full/` (INDEX.md): 19,798 pictures, with native-size copies.
  - If the container is lost, rebuild the library from the wiki with `scratchpad/references/_dl_scripts/`.
  - The Spriters Resource blocks automated downloads, and we don't get around that.
- **Our mood.** Dark autumn horror, made with hue and with the game's light grades (night, lantern, storm). Never with
  muddy values (STANDARD §3).
- **Our scale.** World art is drawn at 2x density (the owner's 2x ruling).
  - Sun Haven world art is compared at 2x, nearest neighbour.
  - Chat busts are compared at native size: ours are 176x224, theirs about 165x214.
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
   - Fix and resubmit. There is **no round limit**: nothing ships under 7.
   - It locks at (a) 7+ and (b) yes, with the critic's first fix applied as lock polish.
   - If two rounds in a row gain less than half a point (a plateau):
     1. Name the weak skill, for example faces, folds or foliage.
     2. Run that skill's **drill** (§6, F5) until the drill itself reaches 7.
     3. Return to the piece.
     4. If a piece is still stuck after a drill, tell the owner where it stands, with an honest side-by-side. The owner
        decides; the bar doesn't drop on its own.
   - **The coordinator's exception** (owner: "the rule is 7 unless you feel the ai is being unfair and it will never
     reach 7"). The coordinator may lock a piece below 7 only when at least one of these holds, and writes down which:
     1. **The critic is harsh on that run:** the hidden real Sun Haven control scores under 8.
     2. **The critic's remaining points go against the owner's rulings or against Sun Haven itself.** Examples: it
        marks down the approved style 2 proportions, the horror mood, the likeness, the child or modesty rules, or
        something real Sun Haven art does too.
     3. **A second, fresh blind critic disagrees** with the first by 1 point or more.
     4. **A true plateau:** after a drill and two more rounds with the critic's fixes applied, the piece gained less than
        half a point in total, and the critic's own first fix no longer moves it.
     Even then, the piece must score at least 6 beside Sun Haven and beat today's art. The lock, its score and the
     reason go into the area's handoff notes and the owner sheet, and the owner is told.
6. **Install** behind `?hd=1`, run the full gate (smoke tests flag off, on and on the phone, every `test_*.js`,
   `hd_index` with 0 errors, the flag-off pixel comparison), then commit.
7. **The area's owner sheet**, then the owner's yes.

---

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
reaches 7+. Only then is it used in real art. Logged in PRACTICE_LOG and LESSONS.

**F6. Retrofit check of the locked player (P1).**
- Every locked layer, at 2x, beside Sun Haven world sprites.
- Fix the gaps that the new gates show: the palette, outline value, hair clumps against even stroke texture, and the
  known silhouette leftovers.
- Then the owner signs off P1.

Phase F is built step by step: F1-F3 first, since they're cheap and everything needs them. Each kit is built when its
area needs it: the face, hand, fold and hair kits with P2, the material kits with P4.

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

1. **Now:** P2 sample round 3, then the owner. P1 hair batch 5 and the beards.
2. **Next:** F1-F3 (the tools, the master ramps, the rules), in parallel with the two streams above.
3. **Then:**
   1. F6, the P1 retrofit check, then P1 sign-off.
   2. The F4 kits for portraits, then the P2 rollout.
   3. P3, the townsfolk.
   4. P4 in order: layout first, the train last.
4. **Last:**
   1. one full inspector sweep of all four parts (owner, Dec 13);
   2. the owner's own try in the game;
   3. the real-phone test;
   4. release 1.1.6;
   5. Game Jolt.

---

## 10. Risks and honest limits

- **Chat portraits are the hardest part.** Sun Haven's busts are hand-painted by professional pixel artists.
  - If the sample plus the kit drills can't reach 7 beside Sun Haven, the owner chooses one of:
    1. accept the best we reach, with honest side-by-sides;
    2. a simpler bust style, for example smaller busts;
    3. a human pixel artist for the portraits only.
  - Everything else (icons, crops, tiles, nature, buildings, furniture, sprites) can realistically get near Sun Haven
    with this plan.
- **Cost and time.** A 7 for everything means many more rounds per piece, and much of the locked player (P1) will
  need rework at F6: the hair locked at 6 against our own standard. Kits, measuring first and the drills keep that
  down, but the rebuild will take clearly longer than before.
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
  - the pass mark is **"7 beside Sun Haven and beats today's" for everything**, with no round limit (owner: "for
    portaits to pass they need to be 7", then "make eveyrthign 7"). The one exception is the coordinator's, under the
    written conditions in §4 (owner: "the rule is 7 unless you feel the ai is being unfair and it will never reach
    7"), with 6 as the floor;
  - Sun Haven is the reference for everything;
  - the Blender method for volume;
  - the busts are 176x224, standing beside the talk box.
- **Open for the owner:**
  - Caitlyn's eye colour: a grey-green from the photos, or today's blue;
  - the portrait fallback in §10, only if it is ever needed;
  - keeping 12 faces per character where Sun Haven has 6 (recommended: keep 12, since the horror beats need scared,
    wrong and cry).
