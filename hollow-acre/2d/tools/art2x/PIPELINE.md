# 2x art in the game: the pipeline

How a sprite drawn at twice today's detail gets into the game, next to the old art, at the same size on screen and with
sharp pixels. The art itself (proportions, palette, light, outlines) is in `STANDARD.md`. This file covers files, sizes,
anchors, JSON fields, previewing and the rules that keep 2x art crisp.

**Status:** the 2x path is built and tested. It is OFF unless the page is opened with `?hd=1`, so the released game does
not change.
- The 2x art in the game: the two base bodies from rollout phase 1a, every row and tool sheet. The male body is `pl_base`;
  the female body is `pl_base_f` (§5, Bodies).
- The first placeholder (`placeholder.py`, Scale2x on the silhouette plus a rim light, idle rows only) is retired.
  `preview_hd_placeholder.png` still shows how it looked in the game: the player with 2x off on the left, on on the right,
  beside a 1x villager. Captured at 1280x720 and enlarged 3x.

## 1. How the game draws (and what changes with ?hd=1)

- Today the world is drawn into a small canvas, one canvas pixel per game pixel (`VW x VH`, e.g. 640x360). The browser
  stretches it to the screen by a whole number, `SCALE` (2 on a 720p desktop, 3 on a phone and at 1080p, 4 at 1440p, ...).
  World zoom and resolution in the Display menu change `SCALE`. Interface size only scales the HTML menus, not the world.
- With `?hd=1` the canvas has **2 real pixels per game pixel** and draws through a 2x transform. Game units do not change:
  positions, collisions, anchors, tiles (32 units) and `VW`/`VH` are the same. Old 1x art is drawn doubled, exactly as the
  screen stretch did before. A 2x sprite is laid in pixel for pixel at half size, so it is the same size as its 1x version.
- Where a game pixel is only 1 screen pixel (`SCALE` 1, a very small window), a half pixel can't be shown. The canvas
  stays 1x and the 1x art is drawn.
- At odd scales (3 on phones and at 1080p, 5 at 4K), a 2x pixel covers 1.5 (or 2.5) screen pixels. The browser's
  nearest-neighbour stretch makes neighbouring rows of 2x pixels 1 and 2 screen pixels wide. It never blurs. 1x art stays
  exact (2 canvas pixels = 3 screen pixels).
- Every 2x sheet upgrades a 1x sheet of the same name, and the 1x sheet stays. The 1x art is used for:
  - any row the 2x sheet doesn't have yet;
  - `SCALE` 1;
  - shadows, reflections, silhouettes, the character maker's preview and thumbnails, and friends in multiplayer
    (these read the 1x sheet). Reflections are 1x except the player's water reflection, which with `?hd=1` mirrors the v2
    figure (src/mind.js, commit ae7a5afb; V2_PLAYER_QA.md, W4).
- The night light map is still made at 1x and laid over the frame. Lights and shadows don't get finer; the art under them
  does.

## 2. Files

| What | Where | Made by |
|---|---|---|
| a 2x sheet | `2d/spr/hd/<name>.png`, `<name>` = the 1x sprite's name (`farmer`, `mae`, `oak_1`, `pl_hair_short`, ...) | the artist |
| optional notes for it | `2d/spr/hd/<name>.json`, e.g. `{"placeholder": true, "note": "..."}` | the artist |
| the list the game reads | `2d/spr/hd/index.json` | `python3 tools/art2x/hd_index.py` |

Never edit `index.json` by hand. Run `hd_index.py` after adding or changing any sheet. It checks every sheet and writes
the index; `--check` checks without writing.

## 3. Sizes, layout and anchors

**The rule:** a 2x sheet is its 1x sheet at double size. It has the same columns, rows and frame order. Every frame is
exactly twice as wide and tall, and the anchor is exactly twice the 1x anchor. So a 2x frame covers exactly the 1x
frame's box, and the feet land where the 1x feet do.

- `hd_index.py` refuses a sheet that isn't exactly 2x the 1x sheet each way.
- It warns when the lowest solid pixel of a frame is more than 2 px from twice the 1x one (the sprite would float or
  sink).

**Rows can be drawn one at a time.** A row counts as 2x only when every frame that has art in the 1x row is drawn. Until
then the game keeps that row 1x, and the index tool lists partly drawn rows. Leave undrawn rows fully transparent. A
character can go into the game one clip at a time (idle first, then walk, ...).

**The player:** frame 48x64 becomes **96x128, anchor (24,60) becomes (48,120)**. A sheet is 9 columns x 29 rows, so
432x1856 becomes **864x3712**:

| Rows | Clip (facings N, W, S, E) | Frames used |
|---|---|---|
| 0-3 | walk | 9 (0 = standing, 1-8 the cycle) |
| 4-7 | run | 9 |
| 8-11 | idle | 4 |
| 12-15 | thrust (hoe, can, pick, axe, rod swings) | 8 |
| 16-19 | slash (grab, plant, ...) | 6 |
| 20 | hurt (S only) | 6 |
| 21-24 | spellcast | 7 |
| 25-28 | sit | 4 |

- A row's frame count comes from the 1x JSON's `clips`. A 2x row has the same number of frames.
- Changing a clip's frame count (`STANDARD.md` §8 has an 8-frame walk and an 8-frame heavy swing) means changing the 1x clip
  and the game code that times it. That is engine work: ask for it, don't just draw it. The style 2 player does this with
  its own layout and clip data: §10.

**Other sprites** (people, objects, trees, buildings): take `fw`, `fh`, `ax`, `ay` from the 1x JSON (`spr/lpc/<name>.json`
or `spr/lpc/objects.json`) and double each. A single-frame sprite is one frame. A sprite the game makes at runtime has no
1x file, so its `<name>.json` must give `"fw"` and `"fh"` (the 2x frame size).

## 4. JSON fields

An entry in `spr/hd/index.json` (written by the tool):

| Field | Meaning |
|---|---|
| `src` | `spr/hd/<name>.png` |
| `scale` | always `2` |
| `fw`, `fh` | the 2x frame size (twice the 1x) |
| `rows` | the rows of the 1x sheet this sheet has complete (the player's rows are numbered as in the table above) |
| `row0` | only for the player's short tool sheets: the 1x row the sheet's first row stands for (12) |
| `of` | only for one body's sheet (`pl_base_f`): the 1x layer it upgrades (`pl_base`) |
| anything from `<name>.json` | e.g. `placeholder`, `note` |

The game drops an entry whose `fw`/`fh` isn't twice its 1x sprite's.

## 5. Player layers (the character maker)

The player isn't one sheet. The game builds it from layers (`pl_base`, `pl_top_shirt`, `pl_hair_short`, `pl_shoes_shoes`,
...), recoloured for the look, then adds the face items painted at runtime.

- **Names.** A 2x layer has the layer's own name: `spr/hd/pl_<part>_<id>.png`. It is the same 864x3712 layout.
- **Tool sheets.** The tool variants (`pl_hair_short_axe`, `..._can`, `..._pick`, `..._hoe`, `..._rod`) and the fists over a
  handle (`pl_toolf_<tool>`) hold only rows 12-15. They are 432x256 at 1x, so they are **864x512** at 2x (`row0` 12).
- **Bodies.** The player picks a body, Female or Male, in the creator and the wardrobe (`S.look.body`, `f` or `m`). It is
  separate from gender, which only sets the words the town uses.
  - **The rule, for every layer:** when the Female body is chosen and `spr/hd/<name>_f.png` exists, the composer uses it;
    otherwise it uses `spr/hd/<name>.png`, and with neither, the 1x layer doubled. `<name>` is the layer's full name,
    tool included, so the suffix goes last. This applies to:
    - bodies: `pl_base_f`, `pl_base_axe_f`, `pl_base_can_f`, ...;
    - hair: `pl_hair_short_f`, `pl_hair_short_axe_f`, ...;
    - tops, bottoms, shoes, hats and accessories: `pl_top_shirt_f`, `pl_bottom_trousers_f`, `pl_hat_cap_f`, ...;
    - the fists over a tool's handle: `pl_toolf_hoe_f`, `pl_toolf_axe_f`, ...
  - `_m` works the same way for the Male body, should a garment ever need a male cut; today the plain sheets are drawn for
    men. So `pl_base` (the male 2x body) is also what a look with no body chosen draws.
  - A garment only needs an `_f` sheet where it has to fit the female body differently (the bust, the hips, a bodice's cut).
    Hair and hats only need one where the head differs.
  - The 1x side works the same way: a 1x `pl_<...>_f` in `spr/lpc/pl` would be picked for the female body. None exists:
    both bodies draw today's 1x body, so without `?hd=1` nothing changes.
  - `hd_index.py` checks a body's sheet against the layer without its suffix and lists it with `"of"`.
  - Installed: `spr/hd/pl_base_f*.png` are phase 1a's `tools/art2x/game/pl_base_f*.png`, renamed (`pl_base_f_axe` →
    `pl_base_axe_f`). Copy them again when that art changes.
- **How the composer uses them.**
  - For each row where any layer of the look has 2x art, it builds that row at 2x. Layers with no 2x art are doubled pixel
    for pixel, so a look can mix 2x and 1x layers.
  - The 1x sheets are still built, for everything in §1 that reads them.
- **Colours: draw every recolourable part in its slot's base colours.**
  - The character maker recolours by exact colour, so a layer may use only its slot's 5 ramp steps (deep, shadow, mid,
    base, light) and their 5 outline colours. `python3 hd_index.py --ramps` prints all of them for every slot (skin, hair,
    eye, pants, shoes, the shirt's 8 pattern phases, metal, gem, socks, ...).
  - Any other colour stays fixed whatever the player picks. That's right for face colours (sclera, glints) and wrong for
    cloth, skin or hair. `hd_index.py` warns about colours a 2x layer uses that are in neither its 1x layer nor any slot's ramp.
  - `STANDARD.md`'s 6-step ramps map onto the slot ramp as follows:
    - outline → the outline of the step it borders;
    - deep → deep;
    - shadow → shadow;
    - base → base, with mid as the in-between step;
    - light → light;
    - highlight (hair, metal, glass) → light, or a fixed colour where it must not recolour.
- **Face items** (brows, lashes, makeup, freckles, scars, piercings, the second eye colour) are painted by the game onto
  the face. On a 2x body they are painted at 1x detail (2x2 blocks), on the 2x face's own anchors (`wdAnc2` in
  wardrobe378.js):
  - Each frame's eyes are found in the 2x base, by the eye colour ramp, and set against the 1x eyes and the 1x anchor. A
    frame with its eyes shut follows an open frame of the same row.
  - Down the face, the blocks keep the 1x spacing doubled. Across, they are spaced as the 2x eyes are to the 1x eyes, so
    brows and lashes stay over the narrower adult face.
  - Down the face, a frame that shows the mouth is fitted to its own eyes and mouth (the mouth is read as the skin's shadow
    step near the centre line, below the eyes). The other frames use the body's spacing from the idle frame facing you.
  - The rule for the art: draw the eyes in the eye slot's ramp (`hd_index.py --ramps`, slot `eye`), open, in every frame
    that faces S, W or E, and the mouth line in the skin's shadow step. The anchors come from them.
  - Checked by `test_face2x.js`: brows and lipstick on both locked 1a bodies, in every facing and clip that shows the face
    (490 frames of the walking sheet and the five tool sheets). The hurt row is left out, because the forearms come up
    over the face.
  - The 1x face fixes (the rest mouth's grin corners) are never applied to a 2x row.
- **The fear face** (fear378.js: brows up, wide eyes, pallor, sweat, tears, the mouth open) is a 1x patch. On a 2x frame
  it is replaced by a PLACEHOLDER 2x fear face, `fearSprFace2`, until the face or portrait phase draws one. It is painted
  from the adult face's own features (the same reading as above): brows lifted, the lashes up and white above the iris,
  white below it at tier 3, pallor, sweat, tears, the mouth stretched over the teeth (tier 3) and dropped open in a gasp
  (tier 4). A drawn 2x fear face can replace it with the same tiers.
  - The painted face goes on the base and under everything drawn after it (hair, collars, glasses), as at 1x.
- **The HUD portrait** (the face beside the clock, fear378.js) is drawn from the player sheet v2 with `?hd=1` (src/hudface2.js,
  `HUD2.md`): the idle frame facing you composed again in two passes (under the body's layers, over the rest), so it is the sprite's
  own head, with hand-placed fear faces on the under pass. A look the world still draws from today's path keeps today's face.
- **Patterns** (plaid, stripes, dots on tops and bottoms) come from the game's 16-pixel tiles, laid on the garment's
  pattern-phase colours. At 2x they come out as 2x2 blocks. Finer patterns need 2x tiles (engine work).
- **Hats.**
  - New hats mark where they cut the hair with `#ff00ff` pixels. These work at 2x pixel by pixel.
  - Old hats (`hatTop`) cut the hair 2 rows (4 rows at 2x) above their top row.
- **Hair dyes** (tips, ombre, roots, streaks, ...) work at 2x.
  - Tips, ombre and roots follow the hair's own length.
  - The ones placed by the face (fringe, streak, split, and the second eye colour) are placed by the 2x face (`wdAnc2`),
    not the 1x anchor doubled.
  - On 2x hair the fringe is the hair over the adult forehead, from about the brow line down to the eyes. Without that
    limit, the longer hair beside the adult face, which falls inside the fringe's columns, took the colour down to the jaw.

## 6. Previewing in the game

1. Put the sheet in `2d/spr/hd/`, then run `python3 2d/tools/art2x/hd_index.py` and read its warnings.
2. Build a readable test page from the sources (the release build, `tools/build_release.py`, run in its build folder),
   serve it, and open it with `?hd=1`: `http://localhost:8766/test2d_rel367.html?hd=1`. The 2x art loads from `spr/hd/`
   as loose files (never from the packs). Once a release carries this code, the published game does the same with
   `?hd=1`.
3. Look at it beside the old art: the player standing by a 1x villager, by day and at night, on a phone (390x844) and on
   a desktop. The Display menu's world zoom and resolution must all still look sharp.
4. Check it:
   - `node 2d/tools/art2x/test_hd.js <url> [shots dir]` is the 2x path's test: pixel-exact placement, no blur, the 1x
     fallback, recolouring, every zoom, resolution and interface size, phone and desktop;
   - `node 2d/tools/art2x/perf.js <url>` measures frame time with the path off and on;
   - `python3 2d/tools/art2x/style2x.py check` is the arm check (no arm clipping, `STANDARD.md` §8) and the tool's clearance
     on every axe frame and every walk frame (all four facings) of every sample look, with the two-handed rules (the tool never
     across the head or hair nor behind the neck, the hands clear of the face); the rig check on every clip (fixed bones, true
     lengths where the joints' depths are known, joint limits, the elbows near straight at a hit, the grip, planted feet,
     balance on held frames, no joint jumping more than 24 px between frames unless onto a smear frame: `STANDARD.md` §8,
     physics and joints), printed PASS or FAIL per clip; the limp check on every walk, the swing-path check on the axe
     (raised in front, down the front) and its strike check (a loaded wind-up, the hands leading down, a soft pale smear, the
     blade sinking on the target's middle, 2 px chips); exit code 1 on a failure. Run it with the other checks whenever a clip or a body
     changes.

## 7. Rules that keep it crisp

1. **Exactly 2x.** Draw at the final size: 96x128 for the player, twice `fw` x `fh` for anything else. Never scale a
   drawing up or down to fit, never resample, never rotate by anything but 90°.
2. **Solid pixels.** Alpha is 0 or 255. Soft alpha only for glass, gauze or a soft shadow, and never on an outline. A
   semi-transparent edge turns into a halo on every ground.
3. **No checkerboard dither** and no 1-pixel lines alternating with 1-pixel gaps. At the odd scales (phones, 1080p) a 2x
   pixel is 1 or 2 screen pixels, so a 1-on-1-off pattern turns into uneven stripes. Use clusters (`STANDARD.md` §6: at
   least 3 px, 5 on skin).
4. **The anchor is fixed.** Feet on twice the 1x anchor row. Motion inside a frame can use half game pixels (single 2x
   pixels), but the sprite's place in the world always moves in whole game pixels.
5. **One sheet layout for 1x and 2x.** Same frames, same order, same facings. Mirrored facings are drawn, not flipped
   (`STANDARD.md` §5).
6. **Name = the 1x name.** A 2x sheet with no 1x sprite of that name is ignored, so a new sprite needs a 1x sheet too.

## 8. Cost

- With `?hd=1` the canvas has four times the pixels: 780x1688 on a 390x844 phone, 1280x720 on a 720p desktop.

### Loading on demand

At boot only `spr/hd/index.json` is read (and the icons, which are small). A sheet is fetched and decoded only when needed:
- **The player's layers**, when a look is composed: that look's own layers, and the body's sheet (`_f`) or the plain one.
  - They are let go as soon as the look is built, and only the composed sheets are kept.
  - The small PNG files are kept, so the next look decodes them again without a download.
  - The walking sheet is built at once. A tool's swing sheet is built the first time that tool is drawn; its 1x sheet is
    drawn until then (a frame or two), so nothing blanks.
- **Friends in multiplayer** get the same treatment while they are on screen. A friend's look is composed in 2x the first
  time they are drawn, from the look their game sends, body included. Their tools are built on first use too. A friend
  is let go 3 s after they leave the screen or the world.
- **Any other 2x sprite**, the first time it is drawn. It is let go after 30 s unseen.
- While a look's sheets load, it is drawn from its 1x sheets, so it never blanks.
- A sheet that fails to load stays 1x.
- **Packed layers.** `hd_index.py` also writes each player layer's packed copy, `spr/hd/pack/<name>.png`. Each row's
  frames are cropped to the box all of them fit in and laid side by side, then the rows are stacked. The box of each row
  goes in the index (`pack.box`: x, y, w, h and the row's place in the pack).
  - The game loads the packed copy and puts each row back together while composing, one row at a time, letting the
    composer's copies go after each row.
  - Artists keep drawing and installing full sheets; never edit `pack/`. Run `hd_index.py` after any change and commit
    `pack/` with the sheets. An index without packs still works: the game then loads the full sheets.

Measured with `memhd.js` (a new game, with hair batch 1 installed: 106 sheets listed):

| `?hd=1`, phone and desktop alike | Before (all at boot, 106 listed) | On demand (106 listed) | + tools on first use, packed layers (186 listed) |
|---|---|---|---|
| 2x art downloaded | 1.9 MB, 106 files | 0.4 MB, 24 files | 0.1 MB, 11 files (the look's 2 and 9 icons) |
| 2x sheets held decoded | 396 MB | 0.1 MB (the icons) | 0.1 MB |
| Peak while composing | (all of it) | 46 MB of sheets, plus row copies | 5.9 MB of sheets, plus 1.7 MB of row copies |
| The player's composed sheets | 29 MB | 29 MB | 12.2 MB (15.6 MB once a tool is used) |
| The composer's working copies | 19 MB | 0 (let go with the sheets) | 0 |
| Renderer memory over 2x off (PSS) | about +140 MB | within noise (+3 to 8 MB) | within noise |

- With three friends on screen (`test_peers2x.js`: three looks, both bodies, 2x hair), the composed sheets are 52 MB:
  about 12 MB per friend.
- The peak while composing them is 10.5 MB of sheets plus 2.5 MB of row copies.
- When they leave the screen, it goes back to 15.6 MB.

Each hair style adds 8 sheets to the list and costs nothing until a look wears it. 41 styles plus clothes stay at about
the same boot cost.

### Sheet layout (looked at, not changed)

A full player sheet is 864x3712 (12.8 MB decoded) and a tool sheet 864x512 (1.8 MB), however little is drawn on them:

| Hair batch 1 | Decoded as sheets | Rows drawn | Each frame cropped to its row's drawn box | Walk, run and idle rows only |
|---|---|---|---|---|
| 20 full sheets | 257 MB | all 29 rows | 17 MB (7%) | 106 MB (41%) |
| 60 tool sheets | 106 MB | all 4 rows | 10.5 MB (10%) | (all swing rows) |
| Bodies, 2 full + 10 tool sheets | 43 MB | all | 12 MB | |

- Every row is drawn, so trimming empty rows saves nothing.
- Splitting the sheet by clip saves about 60% of a full sheet's decode, but only if the rare clips are composed later.
- Cropping each frame to its drawn box saves about 90%.
- With loading on demand, all of this only changes the brief peak while a look is composed (46 MB now; about 110 MB once a
  look wears six 2x layers) and the decode time. It doesn't change what is held.
- **Done since:**
  - the packed layers (above), with one crop box per row rather than per frame;
  - tool sheets built on first use.
- Packed, the 177 player layers listed decode to 113 MB in all, against 778 MB as full sheets: a hair sheet is 360x1087
  instead of 864x3712. A look only ever decodes its own.
- Measured with `perf.js`: headless Chromium, which has no GPU, so every canvas pass is drawn by the CPU. Each figure is
  the mean frame time (fps), standing on the farm for 5 s.

  | Screen | Day, 2x off | Day, 2x on | Night, 2x off | Night, 2x on |
  |---|---|---|---|---|
  | Desktop 1280x720 (scale 2) | 17.2 ms (58) | 17.9 ms (56) | 16.7 ms (60) | 18.1 ms (55) |
  | Desktop 1920x1080 (scale 3) | 17.2 ms (58) | 17.6 ms (57) | 16.7 ms (60) | 17.7 ms (57) |
  | Phone 390x844 (scale 3) | 17.2 ms (58) | 17.8 ms (56) | 16.7 ms (60) | 22.9 ms (44) |
  | Phone 390x844, CPU slowed 4x | 47.4 ms (21) | 96.5 ms (10) | 53.7 ms (19) | 107.1 ms (9) |

- **What it means.**
  - The game's own work per frame (`render()`) barely changes: about 2 ms by day either way.
  - The cost is pixel fill: each full-screen pass (ground, light map, moonlight, fog, vignette) covers four times the
    pixels. At night on the phone the moonlight pass goes from 2.1 to 7.5 ms.
  - Phone browsers draw canvases on the GPU, where this fill is cheap, so the software figures above are a worst case.
- **Before 2x is turned on for players,** measure it on a real phone. If a phone drops frames, the fallback is a one-line
  rule in `hdView()` (engine.js): keep `k` at 1 on that device, so it draws the 1x art as it does today.

## 9. Agreed with the art standard (`STANDARD.md`)

- Frame 96x128 with anchor (48,120) for the player, and 2x of `fw`/`fh`/`ax`/`ay` for everything else. The same as
  STANDARD §1.
- Game sheets keep the game's 1x layout (§3). The `sample/` sheets (idle S W N E, walk W 0-3) are for judging. Moving a
  sample into the game means laying its frames out in the game's rows.
- Player layers use the slot base colours (§5). Use `hd_index.py --ramps` to map the 6-step ramps.
- Frame counts stay the 1x clips' until the engine changes them (§3).
- Face items and patterns are painted at 1x detail, on the 2x face's own anchors (§5). A 2x face painter (2x item
  shapes) and 2x pattern tiles are follow-ups.
- Body sheets are named `<layer>[_<tool>]_<f|m>` (§5).
- Until phases 1b-1d redraw them, today's clothes and hair (doubled) don't fit the adult 2x bodies. With `?hd=1` a
  clothed look looks wrong, and the hair covers the adult face. That is expected.

## 10. The player sheet v2 (style 2, rollout phase P1)

The spec the style 2 player is drawn to and the engine loads. It replaces §3's LPC layout for the style 2 player only.

- **Where it shows.** Only with `?hd=1`. Without it nothing changes, and the 1x sheets stay the fallback.
  - With `?hd=1`, a look uses v2 only when every layer it wears has a v2 sheet for the clip group being drawn. Otherwise it
    keeps today's path (§3-§5).
  - `?hd=1&pl2=1` forces v2 and leaves out layers that have no v2 sheet yet, so the bodies can be judged in the game before
    hair and clothes are redrawn.
- **What changes from §3.**
  - Clips, frame counts, timings, hit frames and hand points come from data (`pl2.json`). They no longer come from
    `FPS_CLIP`, the tools' `TH` thresholds, `SPR.farmer.hands` or hard-coded rows.
  - Every clip is drawn in all four facings: S, W, N and E. E is drawn and lit on its own, never a flipped W.
  - Tools are drawn frame by frame in their own sheets, never stamped and rotated at runtime.

### 10.1 Frames, anchors and facings

| Sheet | Frame | Anchor | Notes |
|---|---|---|---|
| Body, hair, clothes, accessories | 96x128 | (48,120) | Same as today. Row 120 is the ground under the soles. |
| Tools | 192x224 | (96,176) | The same anchor point with 48 px more on each side, 56 above and 48 below. This fits a blade on the square in front facing S (32 px below the feet) and a rod cast forward. The engine draws a tool frame at the player's anchor, like the body. |

- Every sheet has one row per facing, in the order S, W, N, E.
- Points in the data are frame pixels from the frame's top left, as drawn for that facing. E is not mirrored.

### 10.2 The clips

| Clip | Frames | ms per frame | Plays | Hit and events | The game uses it for |
|---|---|---|---|---|---|
| idle | 4 | 300 each | loop | Frame 3 is the blink, shown one loop in three (frame 0 otherwise). | Standing; sleep380 (S); and every place that wanted walk frame 0 (mind.js, the idle fallback). |
| walk | 8 | 100 each | loop | | Moving at `P.spd` ≤ 3.6; grab's step in and out (grabFrame); the double in mind.js. |
| run | 6 | 85 each | loop | | Moving faster than 3.6. |
| reach | 6 | 90, 110, 120, 140, 110, 90 | once | Hit 3: the hands are at the ground (the seed leaves, the sprinkler lands, the thing is taken). | Plant and grab (sprinklers, debris), and the shove with no weapon. Today's `slash`. |
| hurt | 4 | 80, 120, 160, 140 | once | Held on 2 while the scare lasts, 3 on release. | The scare: today S only, now in the facing you have. n9night's fallen body uses S frame 2. |
| sit | 4 | 500 each | loop | Blink on 3, one loop in three. | Seats and benches (seat.js, stage.js, story337) and the tractor (empire.js). |
| spellcast | 6 | 110 each | once | Held on 5. | No player scene uses it today (the heart scenes pose NPCs). It is drawn last. |
| axe | 8 | 100, 110, 160, 60, 50, 150, 90, 120 | once | Hit 5. Smear 4. Chips 5-6. Jolt 5. | The axe: trees, stumps, debris. |
| pick | 8 | as the axe | once | Hit 5. Smear 4. Stone chips 5-6 and the spark on 5. Jolt 5. | The pick: rocks, ore, lifting things. |
| hoe | 7 | 90, 110, 120, 60, 50, 140, 110 | once | Hit 5. Smear 4. Clods 5-6. | Tilling. |
| can | 5 | 120, 160, 160, 160, 120 | once | Pour 1-3 (the water from `tip`). | Watering. |
| rod | 9 | phases (§10.4) | phases | The line leaves on 5. | Fishing, and friends' fishing in coop.js. |
| strike | 6 | 80, 140, 50, 40, 140, 110 | once | Hit 4. Smear 3. | A weapon swing: club, sickle, machete, blade. It is one-handed and today borrows the axe (benches.js). |

**Timing.**
- A loop plays its ms.
- A one-shot the game times (`startAnim`'s `dur`) is scaled to that length, all frames alike, keeping their proportions.
  This replaces `TH`.
- The natural lengths (the sum of the ms):

  | Clip | Natural length |
  |---|---|
  | axe, pick | 840 ms |
  | hoe | 680 ms |
  | can | 720 ms |
  | reach | 660 ms |
  | strike | 560 ms |
  | hurt | 500 ms |

- At today's 0.72 s floor for tools, the strike frame lasts 43 ms. The natural length reads better. How long the action
  takes in play is the engine's and the owner's call.
- The action fires when the hit frame starts. That is `fireAt` = the hit's start divided by the total, so 0.571 for the
  axe, against today's 0.55.

### 10.3 Per-frame data: hands, anchors, grip, tip, depth and target

For each body, clip, facing and frame, `pl2.json` gives:
- `hand`: `[[rx,ry],[lx,ly]]`, the right and left hands' centres. plantFx, grabSet, handAt and the lantern (left hand) read
  these.
- `face` and `torso`, the anchors for the game's face items, the fear face and the gore wound (body frame pixels, as
  drawn in that frame, so they ride the head's bob, pitch and drop):
  - `face.c`: the face's middle, halfway between the eye line and the mouth. Facing N, the middle of the back of the head.
  - `face.eye`: the eye line's middle. `face.eyes`: each eye's middle (two facing S, one side on, none facing N).
  - `face.mouth`: the mouth's middle (none facing N). Facing N, `eye` and `mouth` are `null`: there is no face to paint.
  - `torso.c`: the chest's middle (the middle of the torso's top 45%). `torso.wound`: the torso's middle, where a wound
    shows (facing N, on the back).
  - Every v2 frame has them: the move group, the axe, the can and the strike so far, each clip as it is drawn.
- For tool clips:
  - `grip`: where the tool is held, at the hand nearest its head;
  - `tip`: the business end, used by hitFx, the water stream and the fishing line;
  - the strike draws four weapons on the same frames over one body layer, so its frames also give `tips` and `depths`,
    `{club, sickle, machete, blade}`: each weapon's own tip and depth (`tip` and `depth` are the club's);
  - `depth`: which of the tool's two parts has art in this frame: `"back"`, `"front"`, `"both"` or `""`.
- For each tool clip and facing, `target`: the middle of the target's top, in body frame pixels. The swing lands there, and
  the blade's sink line and the chips are drawn against it. The engine jolts the target there.
  - axe: where the hit lands (`style2x.axe_target`, written to `pl2.json`).
    - Side on, a stump's top 13.5 px over the ground on the square in front: (16,107.5) W and (80,107.5) E.
    - Front and back, where the hit's bite comes down, 3 px over it, under the middle of the blade as it shows:
      (49.5,136.5) S and (47.5,97) N.
    - The plan had the half square ahead, (48,138.5) S and (48,74.5) N. The reach toward or away from the camera shows at a
      fifth of its depth (the body's `FRONT_K`, `STANDARD.md` §8). P1 b2r makes the hit's bend deeper facing S (32° at the
      hips, the arms straight), so the blade lands about 18 px past the soles, near the plan (round one: 9). Facing N the
      hit is behind the body, so the target is hidden; the squash, the chips thrown up past the head and the engine's jolt
      carry it.
  - pick: a rock's top, where the pick's point lands: side on 4 px past the stump's, (20,107.5) W and (76,107.5) E (its
    head is a bar standing up from the point); front and back under its point, 3 px over the bite (`style2x.axe_target`
    with the kind).
  - hoe: the ground on the same square, where the blade's edge bites: (16,121) W and (80,121) E; front and back under the
    bite.
  - can: the middle of the watered square on the ground: (16,121) W and (80,121) E, the next square ahead as the axe's
    stump; (48,138) S; (48,97) N. The engine runs the water from `tip` to it on the pour frames (1-3; `hit` 1, the first).
  - strike: where the club's tip is on the hit (frame 4), the mob's chest; the engine jolts it there (`jolt` [4]):
    (8,93.5) W, (89,94) E, (61,108) S, (27.5,80.5) N.

**Depth by facing, for two-handed swings** (the per-frame `depth` carries the exceptions):
- **S (toward the camera): front.**
  - Both hands raise the haft up the body's centre line, in front of the face, to upright. The tool head rises above the
    middle of the head and may overlap the hair, since it is in front.
  - The two fists are stacked 7.5 px apart on the haft (the wood shows between them) on the lift, wind-up and lead, the
    upper on the lower face, the lower just under the chin. Each fist is outlined against its own forearm. The hands slide
    back together (4 px) for the strike. The haft's end shows below the lower fist (it runs 12 px past the upper hand
    front and back).
  - The elbows swing out about the shoulder-to-hand line as far as the bones allow: about 9 px from the middle, since the
    chibi's forearm with its hand (11.6 px) is shorter than the shoulders' half width.
  - The axe head is rolled 40° about the haft with its bit flared, so edge on it fans out to one side with a bright edge
    (at 26° it read as a knife). On the lift, held out toward the camera, it is drawn 1.6 times larger, keeping the ready
    and wind-up's near-upright lie and fanning to the same side, foreshortened toward the camera below the mouth (turned
    with the haft it flipped sideways and back in motion, b3). On the wind-up the haft tips back 12° (facing S that lifts
    the head over the hair, clear of the eyes, the fists on the lower face under the nose), and on the lead 20° as the hands
    drop 3 px, so its head stays level with the wind-up's and clear of the eyes, the face 1 px lower. On the ready and recover poses the blade hangs 2 px over the stump's top, not in it.
  - It comes down the centre line, in front of the body, onto the square below.
  - The arms are alike, outlined over the torso. The head foreshortens as it points at the camera.
  - The front part leaves out the hands where they hold the haft.
  - The strike's smear lies over the face and chest, translucent, in the front part. So frame 4 is `front` too. It tapers:
    narrow where it starts at the crown, as wide as the head where it ends, faintest over the eyes.
- **N (away): back.** The mirror of S, from behind.
  - The tool rises up the centre, its head over the crown, partly hidden behind the head on the lift.
  - It comes down onto the square above, mostly hidden by the body, the head showing past the shoulders on the way.
  - The BODY shows the swing (P1 b2 critic: the first back view read as a person standing still). The chibi head is wider
    than the shoulders, and the hands reach only to the face, so each part does its share:
    - The lift and wind-up raise the shoulders 2 px and stretch the body 1 px. The upper arms rise beside the neck. The
      haft leans forward (35° on the wind-up, 27° on the lead): from behind only its height shows, and its head stands
      18-21 rows clear of the head and hair, flared and bright edged.
    - On the strike two smears: the band where the axe head was on the lead, head-wide over the crown, faintest at the
      top and brightest where it goes behind the head (without it the axe vanished after the lead, b3); and the arms',
      the elbows sweeping down past the sides of the head and shoulders. The body's drop starts here, 1 px.
    - The hit squashes: bent 36° at the hips, so the head and shoulders drop 3 px more, the back hunched (one soft lit arc
      across the top of the back and a short spine in shadow; pointed shoulder corners and a dark V to the waist read as
      braces, b3). The chips fly UP past the shoulders and the head, so they read as coming off the stump in front.
    - The ready and recover frames draw each upper arm's outer side over the back's edge (within 3 px), from the shoulder
      toward the elbow: the arms going round the body to the front, not sleeve stubs.
- **A facing may solve a frame again** (`style2x.AXE_FACING`): the same bones and the same rig check, a pose fitted to that
  camera (the hands' spacing on the haft, the elbows swung about the shoulder-to-hand line, the shoulders' raise, the haft's
  lean, the bend at the hips). The swing, smear, sink, chips and jolt stay in every facing.
- **W and E: front.**
  - The haft is at the body's middle, in front of the far arm and the body and behind the near arm and hand. The front part
    leaves those out.
  - The smear goes in the back part (it only shows where the figure doesn't). It runs on past the body's frame into the
    tool frame's room, instead of being cut at the frame's edge.
- **How the parts are made** (`pl2x.py`): each frame is drawn whole, then split.
  - Each pixel goes to the part that draws it.
  - Under a tool in front, the body layer carries the body as drawn without the tool.
  - Behind (N), the back part carries the whole tool, including what the body hides.
  - `pl2x.py check` stacks the files back (back part, body layer, front part) and compares them with the whole frames.
  - Where the translucent smear lies over an outline pixel that the tool's bold edge drew outside its parts, and the body
    layer has its own outline there, that tool pixel goes to the back part with the body layer clear over it. The smear
    then lies over it from the front, as drawn (P1d: the hoe's strike facing S).
- **One-handed (can, strike, the rod's cast):** the right hand. Facing W it is the far hand, facing E the near one. So W and
  E differ in depth as well as light.
- **Chips, slit and smear go in the same part as the blade.** For N that is the back part: the chips show only past the
  body.
- **In every facing** the swing has the smear, the sink and slit, the chips and the jolt, and every check below.

### 10.4 The tool clips, frame by frame

The tool-swing rule of `STANDARD.md` §8 applies, with its five rollout notes. The axe:

| f | ms | Pose | Grip (both hands) | S | W, E | N |
|---|---|---|---|---|---|---|
| 0 | 100 | Ready: the tool out in front, its head low over the target, knees soft, eyes on it. | At the waist, a hand apart. | front | front | back |
| 1 | 110 | Lift (the load): the haft rising, knees giving 1 px. Facing S the head, held out toward the camera, is drawn 1.6 times larger. | Up in front of the chin, 2+ px clear of the face (front and back the fists 7.5 px apart). | front | front | back |
| 2 | 160 | Wind-up, held and loaded: leant back 8° from the hips, the torso stretched 1 px, shoulders up (2 px at most), knees straight, the haft upright, the tool's head at the crown. Facing S the head over the forehead and hair; facing N the haft leant 35° forward, the head clear over the crown. | The grip hand above the chin (facing S the fists on the lower face and the chin). | front | front | back |
| 3 | 60 | Lead: the haft tips BACK 8-10° (drawn at 8°), so the head trails and whips. | 4 px forward and 5 down. | front | front | back |
| 4 | 50 | Strike: past level, the arms reaching; the soft fan smear behind (facing S, over the body). | Forward, chest height. | front | both | back |
| 5 | 150 | Impact, the hit, held: the blade on the middle of the target's top with its lower 2-3 px left out (the sink) and a dark slit; elbows 140°+, bent 16° at the hips (32° facing S, 36° facing N: the reach and the squash), hips back 4.5 px; 4-6 chips of 2 px (a dark chip's lit pixel a step brighter, or 2x3 slivers; facing N thrown up past the head); the engine jolts the target 1 px down. | Pushed down and forward at the waist (facing S, at the hips with the arms straight). | front | front | back |
| 6 | 90 | Settle: the blade still in, the body 1 px lower, the chips further out and the low ones falling; the target back. | As 5. | front | front | back |
| 7 | 120 | Recover: up out of the cut, back to ready. | Rising to the waist. | front | front | back |

- **pick:** the axe's swing (its frames and its per-facing key poses, `AXE` and `AXE_FACING`), point first. Its head
  (`style2x.TOOL_HEADS['pick']`) is a bar across the haft's end: the point toward the edge's side, curving down toward
  the hands, and a short chisel behind (long, on the lead it touched the hair). The point bites where the axe's edge
  does, so it lands and sinks the same 3 px; side on the rock sits under the point. Front and back the bar is drawn
  thinner along the haft and 2.2 times across (pick2b, below), and (pick2 critic: rolled 40 degrees as the axe's, it lay across as a crescent, a
  sickle, on some frames and snapped edge on on others, the owner's "pickaxe sideways") held EDGE ON in every frame:
  in the swing plane, foreshortened, the point toward the rock, turned by ONE constant roll (`PICK_ROLL`, 24 degrees: at 8
  the head edge on read as a pole on the ready frame; at 24 it widens to a hook or a wedge and never becomes a crescent;
  at 30 the lift's head lay across the chest as one. A clear T front on needs 70-90 degrees, and then the lift shows the
  crescent: that trade is the critic's call). The bar
  is a step thicker than round one's (`PICK_TK` 1.3 along the haft; its thickness 6 and 3.6 px front and back: against
  the big chibi heads it was too thin). On the hit, 5 stone chips, each 3 px, in the rock's own stone (`CHIP_RGB` PL
  and PD) and a spark, a 4 px plus of light at the point on the hit frame and the one after (2 px specks vanished at play scale), in
  the front part; the engine jolts the rock. Its smear's two outer rings step down (`rim` 2: its narrow point swept a
  thin bright outer band that ended at the hook, a scythe). The pick's own changes on the axe's swing (`PICK_FACING`):
  facing E on the lead the hands 2.5 px further forward (its bar touched his swept fringe); facing S on the wind-up the
  head 1.1 times larger; from behind on the lift the hands 9 px lower, so the head stays behind the head (over the crown
  it read as a topknot). The judge's rock is a warm stone a step darker than the steel's lit greys, so the point reads
  in it (grey on grey it was lost).
  Pick2b (the critic: keep 24 degrees; more roll can't make it a pick, the head's SHAPE has to): front and back the head
  is drawn as a STRAIGHTER, THINNER bar (`PICK_PROF_FRONT`, 2.2 times across, `PICK_VS`; as thick as round two's it read
  as a wedge, a spade, or a hammer over the crown), each arm thick at the haft and tapering to a 1 px point (`taper`), a
  dark collar where the haft goes through its middle (`collar`), the leading point's tip lit, so the steel shows on both
  sides of the haft. Facing S on the ready and recover (0, 7) the hands are lower and the haft steeper, and the head is
  drawn smaller (`hs` 0.7, a farther thing), so it hangs over the rock with 2+ px of background between it and the shins
  and shoes (along the shin and curling under the foot it read as a hooked stick, a scythe); on the strike (4) it is
  small as well (a flash of sickle beside the shins). From behind: the wind-up leans back further and its head is drawn
  1.3 times larger, the lead's hands sit so a stub of haft shows under the head (a grey nub on the crown read as a
  topknot), and the hit squashes 2 px more, so the body carries the swing; the smear is the arms' sweep alone (the head's
  read as a puff on the crown). The spark shows on the hit and the frame after, a step brighter (at 1x it barely showed).
  The judge's rock is a faceted boulder: a lit top facet, two shaded sides with a dark crease, moss on its top left (a
  rounded block with an oval top read as a stump).
- **hoe:** its own swing (`style2x.HOE`, the haft 30 px, the far hand 5 px down it on the ready and the strike):
  | 4 | strike, with the smear |
  | 5 | hit: into the soil 3 px, a dark slit, 4-6 clods |
  | 6 | recover |

  As drawn (hoe2; round one moved exactly like an axe chop: it lifted as far, and its drag was the bite with the clods
  moved 1.4 px): 0 the blade resting just over the soil ahead; 1 the lift up the front; 2 the wind-up, held, a LOWER
  arc: the hands at the chin, the haft 41 degrees forward of upright, the blade at or under the crown, so the lift
  turns 20+ degrees less than the axe's; 3 the lead, the hands 4 px down and 2.5 forward, the haft tipped 10 degrees
  back; 4 the strike past level with the smear; 5 the bite: the blade's edge into the soil on the next square 3 px
  deep, the arms near straight, bent 21 degrees at the hips, 5 clods thrown ahead; 6 the DRAG: the blade pulled 4-5 px
  back along the soil toward the feet, out of the cut and in view on it, the hips back, the elbows bent, a dark furrow
  left from where it bit to where it is, the clods further out. The clods are 3 px, a step brighter than the soil, so
  they read on olive ground (STANDARD 8 r4e item 2). The head (`TOOL_HEADS['hoe']`): a flat blade across the haft's end, angled back toward the hands, its edge down;
  side on it shows as a thin plate, front and back its full 10 px breadth, drawn as a FLAT plate in one tone with a pale
  cutting edge and a dark back row (lit as a dome it read as a rounded blob, a spade), never cut away on the bite (on the
  axe's stump line its whole blade vanished, a bare handle on the soil). Front and back the blade is square to the
  camera (`roll` 0: turned 40 as the axe's its edge lay slanted, a diamond), wider than tall with its straight edge
  across. Facing S and N (`HOE_FACING`, hoe3: round two left them as the axe's chop with the hoe's head on) each is its
  own hoe key pose, the lift 20+ degrees less than the axe's in that facing. Facing S (hoe4, the critic's option 2:
  tipped toward the soil, centred, under the chin) the arms are UNCROSSED (crossed forearms said "hugging a box"): the
  fists 7.5 px apart along the haft, the upper at the sternum and the lower at the navel, the elbows out; the haft
  tipped 35 degrees toward the camera, wood showing above the upper fist and the butt below the lower; the blade drawn
  as the plate it is seen as (`plate`): about 12x5 px, its sides flaring a little toward the straight edge, a dark spine
  along its top and a dark 2 px neck to the haft, the flat one mid tone, the brightest step only on the edge (a lit top
  band read as a lid or a screen); on the bite and drag the same plate with its edge in the soil; the body leant back,
  the shoulders up, the head tipped down to the soil. From behind the haft is held forward near level, so the blade
  stays hidden behind the head; the BODY carries the swing (hoe4: no exemption from the silhouette check): the ready
  swayed left with the elbows out, the wind-up leant back toward the camera with the head tipped back, the shoulders up
  and the upper body swayed right, the bite a deep bend with the head dropped into the shoulders and the hips back, the
  drag's elbows flared past the waist (`sway` and `drop` now apply to the hoe as to the rod; the legs stay planted: split
  apart they slid the feet and stretched the hips' bones). From behind its sweep is dropped (its tufts at the shoulders
  read as ears or steam), and the path sheet outlines the target over the N panel. The drag (6) is carried by the body in every facing: the hips back, the head and shoulders up 2
  px, the elbows out; facing S the blade comes 5 px up the screen. The furrow is a 2 px dark cut from where the blade
  bit on the hit to where it is (hoe4 polish: facing S the plate sits off the chin with 4 px of lit haft between it and
  the upper fist, `HOE_HAFT_SHOW`, a trapezoid 10 px across its spine and 13 at its edge, and the haft runs on behind it, its
  neck curving over the spine into it, `HOE_NECK` (P1e r2: a dark 2 px cord under the plate made it a pendant on the
  shirt); from behind the wind-up's haft rises 3-4 px over the hair's crown and the blade lies across it edge on, a 2 px
  bar lit on top, `plate='edge'`, `HOE_BAR_HALF`: a T (P1e r2: a centred box over the crown read as a hat or a hair clip);
  side on the blade's top edge is lit in the grade's glint in every frame, so in the soil at the hit rust and copper still
  show; and from behind a stance planted apart from frame 0, the legs hung from the hips, not the swayed shoulders, so they
  have a shape and the feet never slide), with a lit lip of turned soil (side on along its far side, front and back on the
  light's side), the darkest brown, 3 px wide side on and 3-4 front and back (hoe4: at 2 px it was lost at 1x). The
  judge's square starts as UNTILLED ground (dry rough earth, a warm light brown with darker clods and green tufts: near
  the olive background it read as a shadow), so the cut is the change. From
  behind the clods flick out past the hips, at shoulder height or lower (thrown up past the head as the axe's chips,
  hoe2).

- **can** (right hand; the left a little out, for balance; `hit` 1, the first pour frame):

  | f | Pose |
  |---|---|
  | 0 | lifted from the right hip toward the square |
  | 1-3 | pour: the spout over the square and the rose down; the engine runs the water from `tip` to the target |
  | 4 | back to the hip |

  Each facing its own key pose (onehand3: side on, held low at the waist with the knees bent, the pour read as a boy
  peeing). On the pour the right arm reaches FORWARD and the can is held out in front by its back handle (`canback`,
  `CAN_GRIP`), tipped so the spout points down: side on its rose is 20-27 px ahead of the belly and above the knees, the
  legs straight with the left foot a step ahead, the bend at the hips, the other arm hanging relaxed. Facing S it is out
  at the right side (the screen's left), its spout turned in toward the square's middle; facing N out at the right
  side, tipped so the spout is its lowest point. The pour bobs: frame 2 is tipped further and a pixel lower than 1 and
  3. Front and back the can's depth is drawn at the body's camera (`kt`, FRONT_K), so it keeps its size as it tips (at
  the tools' camera it stretched 40% longer); facing S the hanging can is turned so its spout shows, as on the pour.
  The judge sheets draw a stand-in for the engine's water on the pour frames (`pl2x.water_path`, `water_layer`): DROPS
  falling from the rose (a 2x3 px drop at every other point of the path, never one line) and a SPLASH on the soil where
  they land. It leaves the rose already falling and only ever descends; side on it drifts toward the target; facing S
  and N it falls straight down from the rose onto the square (carried toward the square's middle facing S it crossed his
  shin, the last shape that could read as peeing, onehand3b; toward the middle from behind it ran flat into his back).
  Facing S the can is out at his right side with its rose 10+ px clear of the legs; the hanging can (0 and 4) turns its
  spout out to the side, away from him (turned in, it crossed his thigh toward the crotch). Facing N the can is turned
  (roll -40) so its spout shows to the right, down to the rose (at -25 it hid behind the can).
  - **For the engine (onehand3b):** the real water effect must be drops plus a splash on the target tile, never a line
    across the body. Draw it from `tip` straight down to the target tile facing S and N, and toward the target side on.
  - `can_check` (every facing): on each pour frame the stream starts above the knees and only falls, and side on it
    starts 8+ px ahead of the body's outline at its height (the "ahead" part is side on only: front and back the stream
    falls beside the body, toward or away from the camera, so "ahead of the outline" has no screen meaning there); the
    can's longest extent stays within 10% across a facing's frames; and (`can-stream-clear`, onehand3b, every facing)
    the stream's path, 2 px wide, crosses none of the figure's own pixels (the body, legs and arms, outlined).

- **rod:** the frames are phases, and the engine maps the fishing states onto them.

  | Phase | Frames | ms | The fishing state |
  |---|---|---|---|
  | (ready) | 0 | 200 | Dropped (P1d): no fishing state drives it. The rod up in front, both hands; in the sheet, unused. |
  | power | 1, 2, 3 | 120, 120, 140 | `fish.power` 0-1 maps to frame 1 + ⌊power × 3⌋, capped at 3: drawn back over the right shoulder as the bar fills. |
  | cast | 4, 5 | 70, 160 | 4 is the fast cast with the smear; on 5 the line leaves from `tip`, forward and low. |
  | wait | 6 | 400 | The rod out, tip low, the line from `tip`. |
  | bite | 7, 6 | 110 | The tip dipped and the arms pulled, alternating. |
  | reel | 8, 7 | 90 | The minigame: the rod raised and leaning back, alternating. |

  As drawn (P1d, `style2x.ROD`): a two-handed rod 34 px long, tapering from 3 px at the grip (its own colour down the
  middle, the outline either side) to a dark tip, held at the body's middle with the far hand 6 px down its grip (7.5
  front and back while it is raised), a steel reel under it by the upper hand. 0 the rod up in front
  at the waist; 1-3 power, raised up the front to the face, leaning back and loaded on 3 (held while the bar fills), the
  rod a few degrees back of upright (side on, drawn further back it would cross the head); 4 the cast, whipped forward
  over the head with the smear of the rod's own sweep; 5 the release, pointed out forward, bent 10° into it (the line
  leaves from `tip`); 6 the wait, the rod out and its tip low; 7 the bite, the tip dipped and the arms pulled back; 8 the
  reel, the rod raised and the body leaning back. Front and back (rod2, the owner's yes: a cast goes over the dominant
  shoulder) the rod leaves the centre line: both hands stay together on the grip at the butt, by the body's right side
  (`ROD_GZ`, the grip's depth, 3-4.5 px across; the left hand reaches no further), and the rod leans out to the right
  along its length (`ROD_LZ`), so it rises past the right side of the head on the back-cast, whips forward on the cast,
  and points out and forward to the right on the wait, bite and reel. Side on: the reel hand turns the crank on the reel
  frame (8, `crank`), and the bite (7) tugs the tip down with the body leaning back. Rod3 (the critic, 5/10): each front
  and back frame has its own pose (`ROD_FRONT`), its lean fitted to a screen angle, so the rod stays 2+ px clear of the
  head and hair (from behind it rose out of the crown, an antenna); the right hand high and the left low on the grip (fk
  +6-7, the elbows out: the left forearm straight across the chest read as folded arms), the grip 4.5-5.5 px to the
  right. Front and back the rod's reach on the screen is never longer than the rod (the camera's 1:1 depth stretched it up
  to 30%), and no frame points it at the camera as a stub. On the release and the bite (5, 7) its top third flexes 10
  degrees (`flex`, `ROD_BEND_AT`), in every facing. From behind the wait points it out forward and to the right at its
  full length, its tip right of the head, and the judge's line drops from the tip to a float on the water beyond him
  (`rod_water`; the line ran back into his back in a white V). The path sheet traces the rod's TIP. Rod4 (the critic,
  5.5/10): the rod is 38 px (34 could not reach over the big head, so the back-cast never read; 44 ran off the 96 px
  frame on the side cast, which now rises a little higher). Front and back the hands are swapped onto the rod (`hswap`):
  the RIGHT hand on the grip, at the right hip about 10 px off centre on its own side, the LEFT low on the butt toward the
  middle, its hand below the belt (the left forearm across the chest to a grip over the breastbone read as folded arms);
  a hand down the leaning rod takes that point's own depth. On the back-cast (2-3) the right hand ALONE raises the rod
  upright beside the head, its tip over the crown, and the left lets go, down at its side (`free`, `ROD_FREE`): held in
  both hands at one shoulder, the left forearm crossed the chest to a hand at the chin and the rod hid behind the head
  with only its tip showing, a stick out of the crown. A light rod is cast in one hand; side on both hands stay on it.
  The cast (4) whips it forward past the right shoulder with the smear, the left hand back on the butt. From behind each
  frame has its own angle: the release (5) low and nearly level, the wait (6) at 45 degrees, the bite (7) pulled down to
  the water and bent (`flex` 25), the reel (8) raised at the right shoulder with the left hand at the reel in front of
  him. Keep a big lean (`lz`) under about 1.5: past it the butt reaches far across the body. `rod-head` takes the
  back-cast (`ROD_BACKCAST`) as its own case: the 2 px gap AND the tip 2+ px over the crown; `head-roll` is exempt for the
  rod, by reason: its "head" is the reel, a drum under the grip with no blade or lie to keep. Polish: facing S the release
  (5) points the rod down and out toward the float, above the wait (level across the waist it read as a bar); the cast (4)
  bends the rod's top third 12 degrees back, lagging the sweep (`ROD_CAST_FLEX`, a negative bend); and the rod's smear is
  filled between one in-between pose and the next (its thin haft left a line per pose, a striped paper fan). The body still carries the
  cast: drawn back the upper body turns to the right with the right shoulder up, on the cast it
  swings through to the left with the right shoulder let down and the hips following. `tip` is the rod's tip in every
  frame. There is no target: the engine draws the line and the bobber.
  - **The ready phase (P1d): dropped.** The engine has no state for it: `fish.state` goes from `off` straight to `power`
    on the press, so the mapping begins at power 1 (1-3, 3 held while the bar fills); the cast (`power` to `wait`) plays 4
    then 5; `wait` 6; `bite` 7 and 6; the minigame (`reel`) 8 and 7. Frame 0 (the rod held out at the waist, nothing
    charging) stays in the sheet, unused, for a later state that holds the rod out before the press.

- **strike** (one-handed, right; each weapon's art drawn on the same frames: the club, sickle, machete and blade, one
  tool sheet each, `pl2_tool_<weapon>_<m|f>`, over the one body layer `pl2_base_strike_<m|f>`):

  | f | Pose |
  |---|---|
  | 0 | ready, low in the hand, a fighting stance (the left foot 7 px ahead, held through the clip) |
  | 1 | wind-up held, drawn back over the right shoulder, the body turned back and loaded |
  | 2 | lead, the elbow first and the weapon lagging behind the shoulder (lower and further back than the wind-up's) |
  | 3 | strike: diagonal down across the front, with the smear |
  | 4 | hit, held: the arm extended forward at the mob's chest; the engine jolts the target and draws its own burst |
  | 5 | follow-through: the weapon carried on past the target, the body a pixel lower; then back to ready |

  Each facing its own key pose (STANDARD §8). Side on, the weapon points ahead on the hit, and on the wind-up and lead it
  stays back, below the line of the head and hair (pointed up, it touched her bob). Facing S and N (onehand2 critic: the
  body never moved, the tool did all the work) the BODY carries the swing: the upper body sways toward the swing and the
  hips follow the other way (`sway`, `hipx`), the right shoulder rises on the wind-up and drops on the strike and hit
  (`drop`), the body bends into the hit, and facing S the face turns toward it (`fturn`). Facing S the hand travels
  across to the left hip with the arm extended and the weapon points out in front, toward the target, below the feet
  (across the chest it read as a sash); on the strike (3) the elbow is out and the weapon angled out toward us, away
  from the body (shoulder to hip in one line it was a sash). Facing N (onehand3: swung sideways past the left hip the hit
  landed beside him and no arm showed) the weapon comes over the right shoulder and down FORWARD at the square beyond:
  the right arm reaches out past the back's edge with the elbow out and the forearm toward the target, and the weapon's
  end shows above the shoulders toward the middle; the follow-through then carries it down past the left hip. On the
  wind-up and lead the hand is behind the shoulder, not up at the ear (a wave). The smear is the sweep of the weapon's end
  (within 6 px of its tip; the rest of it as the axe's haft), edgeless and fading; facing S it starts below the crown
  and lies only where the figure doesn't (over the chest it read as a pale patch, onehand3); the sickle's and the
  blade's (`TRAIL`) are the path of the point, a clean band widening toward the weapon (the sickle's swept hook filled a
  half-oval, a shield; the blade's end left a speckled spray); facing N the arm's sweep is added. The weapons (as their icons):
  the club a knobbed wood club; the sickle a hooked steel blade on a wooden grip, drawn nearer face on from the front and
  (`roll_n`, 150 degrees) behind (edge on it was a dashed line, from behind a thin line); the machete a broad blade
  widening to its belly and a clipped tip, with a dark grip a third of its length, lit FLAT (one tone for the flat, a
  dark spine and a bright edge line: lit as a dome it read as a grey pipe, onehand3b), turned 90 degrees to the camera
  from the front (at 40 it read as a rod); the blade a narrow point with a guard. On the follow-through facing S (5) the
  wrist turns the weapon's flat to the camera (edge on, a blade was a thin dark stick). The judge's training sack
  stands on the target square; from behind it stands on the square beyond, right of his legs, its chest at the hit's
  tip and a shadow at its foot (centred behind him it hid; at the tip alone it floated beside his head).

- **The tools' finish and icons (P1e, P1 step 4).** Every wooden haft has ONE clear leather wrap band at its butt
  (`WRAP_LEN`; P1e r2: its stripes and the grain's streaks were lost at 1x); the metal keeps its bright edge. The axe's head
  is a step thicker front and back (`AXE_THICK` 5.4 to 0.8, as the pick's) and its chips are 3 px. The pick's point keeps
  a lit tip at the bite, where it goes into the rock.
- **The v2 grades (P1e r2).** The player sheet v2 and its icons take their metal from `METAL_V2` (src/toolfx.js; the same
  table as icons2x.py `GRADES_V2`, test_ramp2.js checks they agree): pl2.js swaps a tool sheet's TOOL_PAL iron for the
  grade's five by exact colour (iron's too), and gradeIcon's 2x branch swaps an icon's v2 iron (the can's v2 tin) the same
  way. The 1x game and today's 2x tools keep METAL and METAL2, pixel for pixel. Each grade reads as its material at 1x
  (LESSONS, upgrade tiers): iron a neutral mid grey; steel darker, a slightly blue grey with a white glint (r1's METAL2
  steel was a saturated periwinkle, enamel); rust a dark red-brown oxide apart from the wood; copper a bright warm
  orange-pink with a hot glint (r1's can was salmon); glass near-black with a hard mint glint (r1's mid teal read as
  verdigris, a sidegrade); tin the can's sage. Polish: glass's light step is a mint, so a glass head has a 2-3 px mint lit
  edge, not only the glint; and a sixth key, `p`, is an icon's oxide patch, drawn in iron's own patch grey, which only rust
  darkens (every other grade maps it to its middle step).
- **The icons (P1e r2).** The 32 px inventory icons (`tools/art2x/icons2x.py`, spr/hd/icon32_<tool>.png, 64x64 2x art)
  have the forms a tool icon reads by, in the held tools' materials, the bold style-2 outline and the shared top-left
  light (r1's close-ups of the held profiles lost on form to today's icons): the axe an eye (the haft's end showing
  through it) and a poll, a waist at the eye flaring to a curved, bearded bit with its bevel's facet (a slab read as a
  cleaver); the pick two thin arms tapering to points (one point and a short chisel read as a beak or the sickle's hook);
  the hoe its broad face, a short trapezoid wider at the edge, on a bent neck (side on it read as an L bracket); the can a
  lit cylinder with its handle meeting its top; the blade a brass guard and pommel. The axe, pick and hoe are close-ups,
  the window set on the head at the upper right and the handle running out at the lower left (the hoe's whole length made
  its blade 7x5 px at 1x); every handle is 3 px of wood at 1x (`ICON_HAFT_R`), lit down its upper side and shaded down its
  lower; the weapons' grips a cord over leather, each turn lit with a dark seam under it (`GRIP_K` thicker). Every metal head is lit flat with 4-5
  value steps placed by hand: a dark eye or collar, a cheek shadow, the face's middle, a light facet or edge, and ONE
  glint. The rod keeps the bamboo's ramp (the game recolours its wood by lightness, as today); the weapons are baked in
  their own v2 metals. `python3 icons2x.py judge DIR [OLD]` draws the icons against today's and against the round before on
  the slot at 1x, 2x and 4x, every tool in every grade as the game recolours it, the held tools in each grade on the hit
  frames, and checks each icon's size, outline, value steps and palette per grade, that no two grades of a tool are
  confusable, and that `GRADES_V2` is the game's `METAL_V2`.

- **Tool paths** (onehand3): every held clip has a path sheet as the axe's, `<clip>_path_3x.png` (the strike one per
  weapon): frame 0 staged, the other frames' tools faint over it, the tip per frame numbered and joined.

- **reach** (right hand; both hands on the sprinkler in 2-4):

  | f | Pose |
  |---|---|
  | 0 | ready, weight forward, the eyes on the square |
  | 1 | the step: the left foot (side on, W's near) lifts forward, bent 14° at the hips, the right hand going down in front |
  | 2 | the half-kneel: the left foot lands 15 px ahead, the back knee drops to the ground with its foot pivoting onto the toes where it stood, the hips back and down 10 px, bent 40° |
  | 3 | the hit: bent 50°, both hands on the soil at the lead toe, the weight between the lead foot and the back knee (balanced); side on the face lifted toward the hands (the neck extended); the hair and hem carry on a frame and settle on 4 |
  | 4 | the knee up, the lead foot back |
  | 5 | settle |

  Each facing is its own key pose (STANDARD §8). Facing S, the same half-kneel, lopsided (the polish pass): the lead leg
  steps out to the side as well as forward, its knee up with its cap lit and its shin near upright under it, its shoe
  tucked under the shin with the toe toward us (a whole shoe below it read as a blob); the kneeling knee down and a
  little out, its shin hidden behind it; on the way down (2) the hands nearer the middle with the elbows in (bowed out
  wide the arms framed the knees); on the hit (3) the hands together on the soil in the middle of the gap between the
  kneeling knee and the lead foot, with 2-3 px of soil on the foot's side; the head tipped down (more crown); on 1 and 4
  the hands on the thighs, apart. (Front on, a knee stays within 1.5 px of its limb's line, the rig's rule, so the lead
  shin keeps a slight slant and the kneeling knee goes out only 1.5 px: on the hit the far hand, at its arm's full reach,
  still touches the kneeling knee's lowest row.) Facing N, the lead foot steps out to the side as well as forward
  (split legs), the elbows bend out past the back with the hands nearer the knees, and the head drops into the shoulders (the
  neck hidden: the back bent away from us). The kneeling foot never slides: from the front and behind, a planted foot sits on
  the ground's own point, not where the shoulders' projection carries it.

- **hurt** (the scare; held on 2 while it lasts, 3 on release; the eyes shut on 0-2):

  | f | Pose |
  |---|---|
  | 0 | the impact: the head and shoulders knocked back, the eyes wide with the brows up, an O mouth, one forearm at the chin and the other flung out low (uneven; nothing beside the head, which reads as a wave); the hair and hem trail a frame |
  | 1 | recoil: the eyes clenched > < with the brows down to the nose, a grimace; side on the forearms angled up before the chest (level across it they read as folded arms) |
  | 2 | cower (held): the knees giving 6-9 px, the shoulders up, the head ducked; the eyes open in fear (wide, the brows up, the teeth set), so they do not pop open on the last frame |
  | 3 | release: one hand still at the chest, the other let down (both at the hips read as hands on hips) |

  Facing S, the recoil has one hand at the cheek, inside the jaw line (past it the hand framed the face), and the other at
  the chest, and the cower is a boxer's guard: fists under the chin (its near one inside the jaw line too) and at the
  chest, 7 px apart, elbows out, the head ducked and tipped down into the shoulders. The face's > < and the grimace stay
  clear. Facing N, the shoulders hunch to the ears and the head ducks between them, tipped down: 2 px on the recoil, 5 on
  the cower, with no stretch up (upright, with the hands over the ears, it read as a stretch). The hands are clapped
  over the ears with the elbows out to the sides: from behind, the big head hides anything at its own height. Side on, the
  forearms are up before the chin, clear of the face's profile, and the body bends 8° with the head pulled back.

- **sit** (a loop, 500 ms a frame, the blink on 3): seated with the hips down 8 px, the thighs level forward, the shins
  straight down to the ground (the feet 9.4 px forward), the hands on the thighs (not meeting between them), the idle's 1 px
  breath. From the front and behind (LESSONS sit), the lap is 2 px wider than the hips, with two knees and a 1 px cleft.
  Facing S the lap must read without the bench (the polish pass): the knees 3.6 px below the hips (the thighs seen from
  above, not the camera's fifth), the lap ending at the knees' front edge, its top lit as a flat surface, a lit cap on each
  knee, a shadow under the edge on the shins (darkest on its first row), and in shorts the knees bare (the shorts end on
  the lap's top); from behind the thighs join across the seat (no seam: it read as a hole in the shorts). The
  engine draws the seat, and the sprite is placed as standing. The judge sheets draw a plank under the hips as a stand-in
  (the rig's seat span). The seat is a support for the balance check.
- **spellcast** (held on 5): 0 ready; 1 the hands gather; 2 the dip (the knees giving 3 px, bent 6°, the hands low): the
  anticipation; 3 they rise to the chin; 4-5 thrust forward, palms out (held). Side on the hands push out ahead at the
  shoulders' height. Facing S and N (each its own key pose): the hands gather apart at the hips' front (meeting before
  the belly they read as folded arms), rise to the chin with the forearms upright (facing S the fists in under the chin, 7 px
  apart, not at the jaw's outer edge), and thrust forward IN FRONT of the chest, staggered: facing S one hand forward at
  the chest and the other clearly lower and further out, past the waist and clear of it (drawn in to the waist with the
  elbow out it read as a hand on the hip); from behind 5-6 px apart, the elbows bowed out to the sides. The body leans
  into the cast (the onehand2 body check): side on bent 4-7° at the hips, front and back 6-10°, swaying 1-3 px toward the
  right hand's side with that shoulder let down (move3: open past the shoulders, one hand read as beside the head, a
  wave).
- **The base body's shorts** (the polish pass): the fork between the legs drops with the hips in the moves (left at its
  standing height under a crouch, it turned over into a dark tick up the middle of the hem), and seated the lap closes
  it. Side on, standing, a far leg's 1 px sliver of shorts behind the near leg joins the near leg's shorts (a garment is
  one piece; the sliver read as a 1x3 tick at the back of the hem). The walk and run are unchanged.
- **How the moves are drawn** (`style2x.POSES`): each frame is a pose like an axe frame (the bend, drop, stretch, lean and
  head pitch), with each hand's target and its depth across the body, solved on the axe's bones and turned to the front
  and back cameras the same way. A hand goes toward its target as far as the arm reaches, never stretched. Facing E the
  hands swap sides, so the right hand leads in both side views (never W mirrored). From the front an arm reaching forward
  is drawn over the body (S) or behind it and the legs (N); one at the side over the torso's edge. The rig allows a bend to
  the ground: the spine leaning to 60° and the hips to 150° (a chest folded over a raised knee); the head may lift back 45°
  from the chest (bowed, 30°). A pose may ask for the hair's and hem's follow-through (`lag`, as the axe's hit). Each facing has its own key
  pose table (`POSES[clip]['side'|'S'|'N']`; E is the side table with the hands swapped). A pose may kneel (`legs`: a leg's
  `kneel`, the other's `foot_abs` step and its `spread` to the side), show a face (`face`: `clench` or `wide`) and tip the
  face down (`ftilt`). The face's marks then paint only on the head's skin, never on the hair. The rig's frame-to-frame jump test wraps the last frame to the
  first only where the clip comes back to it (not on hurt or spellcast, which end held).

### 10.5 Sheets, names and packs

- **Groups.** Each group is one sheet per layer.
  - `move`: idle, walk, run, reach, hurt, sit and spellcast. That is 28 rows of 8 columns, 768x3584, composed at once.
  - One group per tool clip: `axe`, `pick`, `hoe`, `can`, `rod` and `strike`. Each has 4 rows, and its width is the clip's
    frames x 96. It is built the first time it is used, as today.
- **Layer names:** `spr/hd/pl2_<layer>[_<group>]_<m|f>.png`.
  - `<layer>` is today's layer name without `pl_`: `base`, `hair_<id>`, `top_<id>`, `bottom_<id>`, `outer_<id>`,
    `shoes_<id>`, `hat_<id>`, `acc_<id>`, `beard_<id>`, ...
  - No group means `move`. Examples: `pl2_base_m`, `pl2_base_axe_f`, `pl2_hair_bob_rod_f`.
  - Every v2 sheet names its body. A layer that fits both bodies is saved under both names, and the build dedups identical
    files.
- **Tool art:** `spr/hd/pl2_tool_<kind>_<m|f>.png`.
  - `<kind>` is axe, pick, hoe, can or rod, or one of the weapons on the strike clip: club, sickle, machete, blade.
  - The rows are the back part (S, W, N, E), then the front part (S, W, N, E), in 192x224 frames.
  - The metal is drawn in exactly the five iron steps of `TOOL_PAL` (`s b m l e`). The engine swaps those five for the
    grade's `METAL2` ramp by exact colour.
  - The wood (`K D M L`), the smear, the slit and the chips are fixed colours.
  - **The rod's recolour slot (P1d):** the rod's shaft is drawn in the iron's five steps (`s b m l e`), which the engine
    already swaps for the rod's level ramp by exact colour (`pl2.js` `pl2Tool`: for the rod, `ROD_RAMP(S.rod)`, bamboo,
    ash, greenheart or Hollow-glass); its outline is `K`. Its reel is in the fixed steel greys `g h i` (`toolfx.js`
    `TOOL_PAL`), so it never takes the rod's colour. The judge sheets show the shaft as the game draws the bamboo rod
    (`pl2x.rod_level`, `ROD_RAMP1`). No engine change is needed.
- **The clip table:** `spr/hd/pl2.json`, written by the art generator (`tools/art2x`).
  - `hd_index.py` copies it into `index.json` as `pl2`, checks every v2 sheet against it, and lists each sheet under
    `pl2.sheets` with its pack, in §8's format (`pack.src`, and `pack.box[row] = [x,y,w,h,offset]`).
  - The engine reads `index.json` only.
- **Row lookup.** A clip's row for facing `F` is `clips[c].row + facings.indexOf(F)` in its group's sheet, and the column is
  the frame.

```json
{"v": 2, "facings": ["S", "W", "N", "E"],
 "frame": {"fw": 96, "fh": 128, "ax": 48, "ay": 120}, "tool": {"fw": 192, "fh": 224, "ax": 96, "ay": 176},
 "groups": {"move": ["idle", "walk", "run", "reach", "hurt", "sit", "spellcast"], "axe": ["axe"], "pick": ["pick"],
            "hoe": ["hoe"], "can": ["can"], "rod": ["rod"], "strike": ["strike"]},
 "clips": {
   "idle":  {"group": "move", "row": 0, "n": 4, "ms": [300, 300, 300, 300], "loop": true, "blink": 3},
   "walk":  {"group": "move", "row": 4, "n": 8, "ms": [100, 100, 100, 100, 100, 100, 100, 100], "loop": true},
   "hurt":  {"group": "move", "row": 16, "n": 4, "ms": [80, 120, 160, 140], "hold": 2},
   "axe":   {"group": "axe", "row": 0, "n": 8, "ms": [100, 110, 160, 60, 50, 150, 90, 120],
             "hit": 5, "smear": [4], "fx": [5, 6], "jolt": [5], "tool": true},
   "rod":   {"group": "rod", "row": 0, "n": 9, "ms": [200, 120, 120, 140, 70, 160, 400, 110, 90], "tool": true,
             "phases": {"power": [1, 2, 3], "cast": [4, 5], "wait": [6], "bite": [7, 6], "reel": [8, 7]}}},
 "points": {"m": {"axe": {"S": [{"hand": [[52, 96], [44, 96]], "grip": [48, 94], "tip": [48, 120], "depth": "front",
                                  "face": {"c": [48, 59], "eye": [48, 54.5], "eyes": [[39.5, 54.5], [56.5, 54.5]], "mouth": [48.5, 64.5]},
                                  "torso": {"c": [48, 80], "wound": [48, 86]}}]}},
            "f": {}},
 "target": {"axe": {"S": [49.5, 136.5], "W": [16.0, 107.5], "N": [47.5, 97.0], "E": [80.0, 107.5]}}}
```

(The excerpt shows the shape. The points are placeholders; the real file lists every clip, facing and frame.)

### 10.6 How the layers line up

- **The same frames.** Every layer has exactly the body's frames: the same groups, rows and columns, frame by frame. This
  covers the body, hair, clothes, shoes, hats, accessories and beards. A layer drawn for a clip is drawn for all four
  facings and every frame of it.
- **No masks.** Each layer leaves out what lies in front of it in that frame: the near arm and hands where they cross the
  torso, and the hands in front of the face on a wind-up. The composer stacks the layers in §5's order (`WD_Z`) with no masks.
- **Draw order per frame.**
  1. The tool's back part.
  2. The composed player.
  3. The tool's front part. It leaves out the hands and near arm where they hold or cross the tool, so a sleeve shows over
     the haft as it should.
- **A swing that lands in front.** In S, and side on, the front part is drawn after the target it lands on. Y-sorting would
  put a stump in front of the blade; drawn after it, the blade sits on the top and sinks as drawn.
- **Colours.** Body, hair and clothes are drawn in the slot ramps (§5, `hd_index.py --ramps`), so the creator's dyes work, as
  `hair2x.py` does. The v2 sheets use key set (b): each slot in all six steps (outline, deep, shadow, base, light,
  highlight) of the v2 ramp of its default colour, `hd_index.ramp2(base, kind2(slot))` (the same numbers as wardrobe378.js
  `rampV2`), so the highlight has its own key. The eye stays on today's ramp.
- **The face.** The eyes are drawn in the eye ramp and the mouth in the skin's step 1 (the lip and nose step 2, the brows
  the brow slot's step 1), in every S, W and E frame
  (hurt's covered face excepted), so `wdAnc2` finds the face anchors. For v2 frames the anchors are also written per
  frame in `pl2.json` (§10.3: `face`, `torso`), so the engine need not search for them.
- **Per-clip layer visibility (for the clothes and accessories phase).** A layer may list clips on which it is hidden,
  where it would clip through the pose: a hat on the axe's wind-up, a back accessory on sit. The list goes with the layer's
  entry in `index.json`, as `hide: {"<clip>": "all" | [frame, ...]}` (all of its frames, or only some, in every facing).
  The composer leaves the layer out of those frames; nothing else changes (the rows and frames stay the body's). Nothing
  uses it yet: it is drawn when the first such layer is.
- **The age and modesty rules (`STANDARD.md` §2b) and the likeness rule hold for every layer and every frame.** That covers
  the low-cut top's cleavage option, which stays subtle in the world.

### 10.6b The hair layers (P1 step 5)

- **The styles.** Every hairstyle the character maker offers (src/custom.js `LOOK_OPTS.style`, 26 and bald) is a function
  in `tools/art2x/hairs2.py`, registered in style2x's `HAIRS` and drawn on the style-2 heads. Both bodies wear every style
  (the game's styles are unisex), fitted to each head; her close cuts get a softer temple line and nape (`soft`: a wisp in
  front of each ear, two at the nape). They go in batches of 8-10, the simplest first: `hairs2.BATCHES`.
- **How a style is drawn** (b1 round 2). Its mass is a silhouette of its own in every facing (each style's back too), cut
  into a few big clumps along hand-placed seams (`split`), the ends ragged where they hang free (`tips`). Each clump is
  shaded over the head's volume, and where it lies on the one before it a dark crease runs toward its end, the roots
  merging (`put`; cut all the way to one point they read as a melon's ribs). The under-layer, the lower ends, is a step
  darker in every facing. The hair's own light stops at the light step: the highlight step is the shine's alone, one crisp
  crescent band (`arc`, or `ray` along the comb lines for the slick), a px in from each clump's edges. Clipped sides are
  short dark strokes; a fade (`fade`) goes two steps darker down the back, dithered (no ring), then into the skin in an
  ordered dither; shaved hair is SHORT DARK HAIR, the buzz's treatment (the coordinator's ruling, b4 r2; the old "skin with dark specks",
  `specks`, read as a rash and a wound). The shell's thickness is measured in the head's own
  rows (`HC.shell`), so a tipped head's brow keeps its thin layer, and a fringe's free tips can hang (`hang`). Side on,
  the hair keeps 2 px off the axe's and pick's lead path past the brow (`KEEP_W`).
- **Batch 2 and on** (the medium and long cuts). Two to five BIG clumps (`bigput`: a crease 2 px wide along most of each
  seam, the roots merging), each clump's own light capped at the base step (`BIG_CAP`), and ONE crescent shine across all
  of them on the highlight step (`shine_one`, not broken at each seam), so the clumps and the crescent both read at 1x. Each
  back is its own cut: a swept crest and a V nape, a bob's straight turned-under sides and arched hem, wavy locks with
  S-curved seams (`split(..., wig=)`) and scalloped ends (bands across the back read as a stacked helmet), a mullet's clipped
  sides and narrow tail. Curls are a few BIG round clumps (`big_curls`: curly seven, its outline lumpy; the afro a smooth round
  with an edge of small even scallops and nine round masses in it), each lit on top with a darker underside, over the mass
  they make a step darker; holes and 1 px slits closed (each drew an outlined ring).
- **Locked to the head** (`tools/art2x/hair2v.py`; LESSONS 1b). Each style is drawn ONCE per body, facing, head pitch and
  follow-through lag, on the head of the first frame with that pitch, with the head and ears under it, so its contour and
  its shadow on the forehead come out right. The sprite is every pixel that differs from the bare head, plus every pixel the
  hair is on top in. Every frame of every v2 clip pastes it on its head's whole-pixel offset, and cuts it only where the
  frame has a part of a higher depth in front (a hand at the face, the near arm); the tool is its own layer, so the hair
  under it is kept. A forehead shadow stays only on the head.
- **Per-clip shapes** (b3 r2, the owner's ruling; STANDARD 7's note; b3 r3: per clip AND facing). A raised arm pushes the
  hair on its side back, so a style may hang a length differently per clip, never within one. `hairs2.VARIANT[style](clip,
  facing)` gives a clip's facing its shape's key. Pigtails and braids (`right_back`) hang both lengths in front everywhere
  except where the tool check needs the room (`BACK_AT`, measured with both in front: the pigtails' rod S and N and strike
  S, N and E; the braids' can S, rod N and strike S and N), where the right one hangs behind the shoulder, its root still
  showing (b3 r2 critic: the can hanging low gave the swap no reason; the pigtails pass the can in every facing, so it keeps
  both in front). `CLUB_AT` (the braids' strike S, key 'back_club'): there the club's handle crosses the jaw's corner
  where the braid's tied start shows in the can's clip, and moved in clear of it the start sat on the cheek, so the root
  there is the off-centre part alone. A style function asks `hairs2.clip_of(F)` which clip it draws for (hair2v sets
  `F.hclip`: a sprite is drawn on the head of the first frame with its pitch, which may be another clip's). hair2v keys its
  sprites on the facing, pitch, lag AND that key, and `layer`, `meet`, `figure` and `fit` pass the clip. The engine needs
  nothing: it loads one layer sheet per group, frame for frame and facing for facing. Checks: `hair-drift-per-clip` (every
  frame of every drawn clip, the can, pick and strike too, against its clip's first: 0 px) and `hair-clip-shape` (the two
  shapes differ front on, so the key reaches the drawing; it lists which clip and facing takes which shape).
- **Segments** (b3 r2: one bubble chain stamped on the ponytail, the pigtails and the ringlets read alike). A length is drawn
  along a hand-placed path in the head's space (`path_field`: per px the distance along and across it on the screen;
  `ribbon`: a width profile along it): the pigtails' `bunch` (lengthwise locks fanning from the tie, swelling and flaring
  into ragged tips), the ponytail's `tail_locks` (two smooth locks to one point), the braids' `plait` (lobes from each
  side in turn, a herringbone of creases, a tie and a tuft), the ringlets' `corkscrew` (a spring: lobes bulging on
  alternate sides, twists slanting across, lit on the light step so they keep apart on the near-black dye). A long back's
  hanging part is `back_locks`: the locked outline cut into four or five big lengthwise clumps by the nearest of
  hand-placed paths from the crown, each lit on its top left, its own end darker (staggered, no band across), creases 2 px.
- **Sheets.** `spr/hd/pl2_hair_<style>[_<group>]_<m|f>.png`, the move group and every tool group, frame for frame on the
  body's sheets (the layer `pl_hair_<style>` the wardrobe already names).
- **Colours.** The hair slot's key set (b): the six steps of the v2 ramp of its default colour, the shine one broad band on
  the crown's upper left on the top step (its own key), so every dye and the two-tone modes work. The hair ramp's light
  and highlight steps go cool blue-grey on a near-black, so black hair keeps a visible sheen, and are a little less
  saturated on a hot red, so ginger is calmer; on a golden hue its dark steps turn toward a warm brown, so a blonde's shadow is a
  darker blonde, not olive (`rampV2` and `ramp2`, the hair kind only; today's ramps are unchanged).
- **Long ends** (`hairs2.SWING`: the head's row below which a style hangs free): they trail the head a frame, staying where
  it was (up to 2 px) on turns, the walk and run and the swings, moved as one block with the row they leave stretched.
- **Checks** (`python3 hair2v.py <styles|b1> judge DIR`), in every frame of idle, walk, run, reach, hurt, sit, spellcast,
  axe, hoe and rod, all facings: `hair-drift` (LESSONS P1 b1), each frame's layer against its clip's first at the same pitch
  and lag, 0 px, with `hair-drift-can-fail`, a planted 1 px shift that must measure; `hair-fit`, each frame composed as the
  game does it (the bald frame, the layer over it) against the same frame drawn with the style on by itself, over the hair
  where nothing else covers it, at most 4 px (the head's own outline or a brow stamp moving an edge pixel; it caught a fin
  split on the screen's columns); `hair-in-frame`, no hair on the body frame's sides (on the reach's third frame the head
  comes within 6 px of the side, so a front may jut 4 px at most); `tool-meets-hair`, in every frame of the tool clips, all
  facings, as the game stacks them (the tool's front part over the hair facing S, W and E, its back part behind it facing
  N): where a tool meets a crown feature (hair 5+ px past the bald outline: a crest, spikes, a flick, a knot, a bun), they
  cross (the part behind shows on two opposite sides of the part in front), the part behind leaves the front's broad edge,
  or the feature is wholly hidden; never a kiss (a tool resting on a tip, or running along an edge with the part behind on
  one side, or lying along each other: an overlap 6+ px long, three times as long as wide, within 25 degrees of the tool's
  direction) and never a 1 px gap. The tool swings are locked, so the hair makes way: the mohawk's crest fans out at its
  top front and back, so an overhead tool sits behind its broad top or crosses it, and its locks run up (banded across it
  read as the axe's handle); spiky's tufts from behind clear the overhead tools. `tool-meets-hair-can-fail` reads four
  drawn cases. From batch 2 on (`STACK_FROM`), facing N or S a tool head and a crown feature 20 px wide or narrower
  (`STACK_W`: an afro's dome or a lob's curtain is a mass, not a column) whose middles lie within 2 px of one column,
  touching, also fail (`stack`: they read as one shape); the locked batch-1 styles are reported, not changed.
  `haft-line` (b3 r3, from STACK_FROM on): facing N, a tool raised over the crown (its head showing above the hair) and a
  narrow length hanging under the head (a tail or braid, 14 px wide or less) whose middle lies within `HAFT_TOL` (3) px of
  the tool's column (its haft where it goes behind the hair, or its head) fail: the head, the tie and the tail stack on one
  line and the tail reads as the handle (the b3 r2 critic, the ponytail's N wind-ups; LESSONS b1 r3). The stack check
  missed it because a tie and a tail lie inside the head's outline or under the chin, so they are no crown feature;
  `haft-line-can-fail` draws a tail on the column (fails), 8 px off it (passes) and the tool held low (nothing).
  `BELOW_CHIN`: under the chin row (the bald head's lowest; a lob's curtains, wavy's ends, a mullet's tail, and batch 3's
  long hair, tails and braids, which swing and trail a frame) a 1 px near miss passes only when it is 5 px long or less, in
  one frame (the same near miss in the frame before or after it fails both), and not in a held key pose (`held`: the
  wind-up, the hit, the rod's power, cast and wait, the can's pour; on screen 140 ms or more). Everything else holds there
  too: an overlap crosses the hair or sits behind it in the right depth order, never a kiss, and a haft or club lying along a
  lock or braid 6+ px fails wherever it is. Above the chin the rule is as strict as ever. `below-chin-can-fail` draws a 4 px
  near miss under the chin: in one frame it passes, in two frames running it fails, in a held pose it fails, and 0 px contact
  (a tool and the hair edge to edge) fails in one frame: touching is a kiss wherever it is, the allowance is for a 1 px gap
  only. Facing N a tool behind must keep off the hair, not the body (contact and gaps are read against the hair). Lying along
  each other fails even where the tool hides the lock along its length (a club laid over a curtain), and with the hair's own
  run checked an overlap twice as long as it is wide, lying along both, is enough. Only crown
  features stack (the ends under the chin hang beside the body). Lying along each other also needs the hair there to run
  along the tool (a thin rod crossing a narrow lock at an angle overlaps it in a long strip only because the rod is thin:
  that is a crossing), and a slanted tool's few px stepping along an edge just before it crosses it are the crossing's
  corner, not a gap. A tool head showing on both sides of a narrow crown feature crosses it (no column), and a piece of a
  tool 3 px or smaller showing on its own against the hair is a `sliver` (it reads as a speck on the hair: hide the tool there
  or show 6+ px of it). Facing N a tool's head behind the hair is wholly hidden, or shows 6 rows and a third of its own
  height (`HEAD_ROWS`); less is a `nub` whatever its width, 3 rows or fewer always (a 7x3 nub of the axe head over the
  afro's dome read as a hair clip; 7 rows of a 20-row axe head read as the axe). A nub fails in a held frame (`held`, as
  for BELOW_CHIN: the wind-up key pose, the hit, 140 ms or more); in a transitional frame it is on screen for one short
  frame, so check.txt reports it and it passes. Thin parts (a head 6 rows tall or less, the hoe's blade seen edge on) keep
  the rules above (2 px clear, crossing, or hidden). `crossing-can-fail` draws the cases: a thick haft along a lock (kiss),
  a rod across it at 45 degrees (cross), a slanted edge 3 px from a crossing (its corner) and 14 px from one (a near
  miss), a tool tip 3 px over a dome (sliver), a head on a knot's top (stack) and across it (no stack), an axe head behind
  a dome showing 4 of its 20 rows (nub), 7 rows (passes) and none (passes), and the 4-row nub in the axe's held wind-up
  (fails) and in the frame after it (reported). On N every raised tool's head and haft cross the crown's
  middle line, so a tall crown feature there (a knot) goes off-centre on the wearer's side, the same side in every facing.
  b1/b2 polish, queued (one pass after the beards; the batch-1 and batch-2 styles are locked, so these are reported, not
  yet changed; the pass's result follows): the mohawk stacks at axe N1-N3, hoe N2-N3 and pick S2/S3/N3, and shows 1 px slivers of the pick (N1) and
  hoe (N2, N3); shaggy shows a 3 px sliver of the hoe at N1 (male); short stacks at axe S2/S3. No held frame of a locked
  style shows a nub. Low priority, the transitional nubs (a 2-5 row peek of the axe head over the hair facing N, the
  frame before or after the wind-up's key pose): crop, swoop, lob, wavy and shaggy at axe N1; curly and the mohawk at
  axe N3. Space buns (locked in b3; the coordinator queued it after round 2): facing S the left bun (the screen's left)
  passes the club raised beside the face at the strike's wind-up only about 2 px from the club's tip (strike S0-S2, both
  bodies; judge/pl2_p1f_hair_b3r2/spot_spacebuns_club.png), so it reads tight: open the gap there.
  The polish pass (done, Dec 12; judge/pl2_p1f_hair_polish, brief.txt; installed behind ?hd=1): short's quiff lift front on
  0.8-1.6 px further to the wearer's left (no stack at axe S2/S3 or anywhere); the space buns front on a px in (4 px of
  background to the club at strike S1 and the rod at S2-S3, was 3; from behind unchanged). Two false fails removed from the
  checks, each with a crossing-can-fail case: a tool head WHOLLY hidden behind a feature makes no `stack` (the mohawk's axe N1);
  facing N a tool wholly hidden at an overlap, nothing of it showing beside it, is no kiss by lying along (the crest's case,
  the axe's head showing above the haft hidden along it, still fails; both approved by the coordinator). KNOWN, ACCEPTED AT
  LOCK (the coordinator, Dec 12: measured to need a new round, not a polish): the mohawk's 1 px slivers (pick N1, hoe N2/N3) and stacks (axe N3, pick S2/S3, hoe N2/N3: the hoe's edge-on blade
  lies across the fan's middle, its end poking 3 px out; filled notches made the hidden blade lie along the fan, a taller or
  lower fan breaks the axe's N1 and held N2 views); shaggy's hoe N1 sliver (closing its 1 px slit or a longer end made new
  slivers of the tools' ends beside the neck at N0, N4, N7); the transitional nubs; and the batch-1 silhouette pair crop-sidepart
  facing N, male, 0.86 (0.87 at the crop's round 4). With stacking on for every style, 50 of the 52 style-body pairs show no
  fault in any tool frame. The hats (P1h) are drawn next in `hats2.py` (HATS2.md).
  The beards (P1f step 5b; the coordinator's order: stubble, moustache, goatee, full; every facing and clip, with the tool
  checks):
  - The game already has them: src/custom.js `LOOK_OPTS.beard` (stubble, moustache, goatee, full = 'Beard'), each the layer
    `pl_beard_<id>`; its v2 sheets are `spr/hd/pl2_beard_<id>[_<group>]_<m|f>.png` (10.5's names; every group, both
    bodies: the maker offers every option to both, as it does the hair). wardrobe378.js draws the beard UNDER the hair
    (`WD_Z` beard 60, hair 65) and colours a v2 beard as it does the hair (`wdMaps2`: the hair keys map to the `beard`
    slot's colour, which defaults to the hair's), so draw the beards in the hair slot's key set (b) exactly as hair2v does
    (its `HAIR_MAT`, `setup()`); no engine change is expected (check the build with ?hd=1: a look with a beard and no v2
    sheet falls back to today's art, test_pl2's fallback rule).
  - Build them with hair2v's machinery, not a new pipeline: each beard a function like a hairstyle (hairs2's style, e.g. a
    `BEARDS` table registered beside `S.HAIRS`), drawn ONCE per body, facing, pitch and lag on the head and pasted on every
    frame (`sprite`, `paste`, `layer`, `sheets`, `write`), so drift is 0 by construction; then `drift`, `fit`, `edge`
    (in-frame), `meet` (tool-meets-hair with stacking and haft-line) and the IoU sheet run on them unchanged (give them a
    `HAIR_OUT` stage and a judge folder). Facing N only what shows past the jaw and cheeks (a full beard's sides); the face
    marks are stamps the game draws on the base UNDER the layer, so a moustache or full beard must leave the mouth's pixels
    out (the mouth reads; a beard painted over it read as a muzzle). Hands in front of the face (the axe's lift and wind-up
    front on, hurt's covered face) cut the layer already (`paste`: parts of a higher depth in front).
  - The rules that apply: STANDARD 10b (stubble is its own layer, a 2 px band along the jaw; side on it must not merge with
    the cheek's shadow into one patch, read as a muzzle or a bruise), STANDARD 7 (each item in S W N E, its own shape per
    facing, E lit again), LESSONS P1f b1 r2 (clipped or shaved hair is short dark hair in uneven vertical runs, never skin
    and never a grille: hairs2 `stubble()`, `strokes()`; shaved skin with sparse dark specks: `specks()`), b2 (two to five
    big clumps, one crescent shine on the top step, the clumps' own light capped a step under), and b3 r2 (measure the dark
    steps on blonde: a beard mostly in the deep step reads khaki). Adults only: a beard is an adult's (the maker's people
    are adults).
  - Where the tools meet a beard: front on the axe's, pick's and hoe's hands rise under the chin and the hafts run up the
    middle in front of the face (tool front part over the layer), so a full beard's chin is crossed there (a crossing, not
    a kiss: BELOW_CHIN rules under the chin row); the club and the rod raised on the wearer's right pass the right cheek
    front on (keep a full beard's right side inside the jaw's outline there, the lob's lesson); side on the axe's and pick's
    lead path passes the brow and the chin (`KEEP_W`, 2 px clear).
  - Judge folder per round: the beard sheets as the hair's (`style_sheet`: S W N E rows, idle, walk, run, the axe's
    wind-up and hit, sit, both bodies, five dyes, the checks) with a short hairstyle on and bald, since the beard meets the
    hair's sideburns at the temples (hair over beard in the composer: no gap and no step between them), tools_<beard>.png
    for every held pose, the four at the game's 1x, their silhouettes, check.txt and brief.txt; under 3 MB, local only.
  Beards, round 1 (judge/pl2_p1f_beards_r1; staged, NOT installed: the sheets go into spr/hd only once the coordinator approves).
  - Built as planned: `hairs2.BEARDS` (beard_stubble, beard_moustache, beard_goatee, beard_full), each registered as
    S.HAIRS['beard_<id>'], drawn in the hair key set by hair2v's own machinery (`python3 hair2v.py beards judge DIR`, then
    `hair2v.py beards sheets DIR` for the 1x strips, night, every held pose and the silhouettes; HAIR_OUT stages the
    sheets `pl2_beard_<id>[_<group>]_<m|f>.png`). What a beard changes in hair2v: no follow-through (lag 0); facing S it
    rides the face's marks where they move on the head (`face_shift`: ftilt, fturn: the reach, the strike, the hurt), so
    the drift check measures it against the face's offset, on its whole drawing as pasted before the frame's parts cut it
    (every px and its opacity: a one-colour see-through shade eroded to its inside kept nothing to measure); the face's marks never paint over it and it casts no shadow
    (`rend(beard=True)`: in the game they are under the layer); a part may be see-through (`soft_alpha`: the stubble) and
    kept to the frame's own head inside its outline (`inside`); a beard piece of SLIVER px or less cut off by a hand or the
    drawn tool's front part is dropped (`paste`, with each frame's `toolm`). From behind no beard shows (the full beard's
    corners past the jaw were 1-3 px specks beside the neck and the raised shoulders): hd_index's `UNSEEN` lets a beard's
    frames facing N, and only those, be empty.
  - The mouth (`hairs2.mouth_zone`): every mouth the face draws, where this frame's face puts it (the plain one and her
    lower lip, the hurt's grimace and O: head rows 63-66 front on), and a px of skin beside its corners, are kept out of
    every beard in every clip. So the moustache is a bar under the nose (rows 61-62) with its ends drooping past the
    corners, a skin row over the mouth; the full beard's mouth is open; the goatee starts under a bare lower lip.
  - Checks added: `beard-mouth` (no mouth px under the layer in any frame facing S W E; its can-fail moves the layer 2-3
    px), `beard-cells` (no empty frame facing S W E), and the tool check for a beard (`beard_meet`, the tool's front part
    facing S W E; facing N the tool is behind and `meet_frame(beard=True)` judges every beard px as a feature): an overlap
    is judged on the beard as it carries on under the hands (`paste(cut=False)`); a hand holding the tool is no gap; a
    tool lies along a beard only where the beard there is a strip across the tool's line (no wider than the tool and
    `RUN_PAD` 3 px: a broad shade or mass it lies over is no strip); `speck` for a beard piece of 3 px or less.
  - Where the tools fixed a shape (measured): front on the club raised beside the face at the strike passes the face's
    outline a px off it, so the full beard's cheeks keep inside the outline and its sideburns 2 px in down to the jaw's
    corner (row 66; hers, a narrower jaw, a px in on to row 70), and the stubble a px in; at the axe's and pick's lift front on the tool's head lies across the chin
    from head row 68 (67 at its tilt), so the goatee starts at row 68 and is wholly behind it; at their wind-up the fists
    cover the chin's middle; the goatee's point and the full beard's middle lock end 2+ px over the haft's top at the
    axe's recover and the hoe's lead; side on the rod's cast passes the chin's front-bottom corner, rounded off for it.
  - Round 1's checks: 79 PASS, 2 FAIL, both the stubble's tool check in three transitional frames (pick S1 both bodies,
    axe S1 hers: the tool's head across the lower jaw meets the jaw band's ends at the chin's corners). Ending the stubble
    at row 64 front on passes but reads as a mask across the cheeks (judge/.../stubble_alt.png): the coordinator rules.
  Round 1's verdict (blind): moustache (7), full beard (7) and goatee (6) APPROVED; stubble 5. The ruling: keep the band down to
  the chin (higher it read as mutton chops). Round 2 (judge/pl2_p1f_beards_r2), the critic's points:
  - Stubble: a dense 2 px band along the jaw and the chin's outline, rising in front of the ear to the temple (front on up to
    the temple under a style's sideburn, no bare gap; side on down in front of the ear and back under it to the jaw's corner);
    above it only 3-4 rows of shade fading in two steps (no hard top edge); front on a faint shade over the whole chin to its
    outline and the upper lip (the pick's and axe's heads at the lift cross a broad shade: their near misses cleared). Drawn in
    the hair slot's OUTLINE step (`STUBBLE_STEP`, hair2v `beard_keys`): the deep step turned plum to a bruise and ginger and
    blonde to nothing; near-black in every dye with a little of its hue, each reads as stubble. Opacities `STUBBLE_A` (34, 62,
    104): the fade's top, the faint shade, the band; one even value each. Off the outline: 2 px down the cheeks, a px at the
    jaw's corners (the club), on the chin's outline.
  - Lock polish: the moustache and goatee a lit top row and a darker underside (`lit_top`); her goatee from row 69 and his
    from 68, 3 px of skin under the lower lip (at 1x it merged with the mouth); the full beard's sideburns a wedge 3-4 px wide
    narrowing upward (inward of the 2 px kept for the club; a thin stroke read as a helmet's chin strap), their tops ending
    in the stubble's faint shade (paste clips only see-through px to the head's inside).
  Round 2's verdict: stubble 6, LOCKED: all four beards approved. The coordinator's exception for the one fail (her axe and
  pick lead S3, a 2 px haft tip on the chin's band): for a see-through shade layer only (`soft_layer`: every px see-through,
  the stubble), a tool's kiss or near miss in a TRANSITIONAL frame is reported, not failed (`soft_contacts`, `MEET_SOFT`: a
  shade with no outline touched for one short frame does not read as a tool kissing an outlined lock); held frames stay
  strict and specks always fail; `soft-contact-can-fail` reads the drawn cases. The stubble's lock polish: side on its band
  gathers at the jaw and tapers up in front of the ear, 2 px to row 56, 1 px to row 53, then the faint shade to the ear's top
  and the fade above (an even 2 px strap up to the temple read as a strap); front on the chin's shade at `STUBBLE_CHIN_A` 92
  (at night her chin at the faint value read paler than the band round it, a pale muzzle: measured by moonlight, chin 63 to
  55 against the band's 51 and the bare skin's 78-79). The broken fringe at the cheek (optional) was not done.
  Batch 3, round 1 (5/10, judge/pl2_p1f_hair_b3; commit 6e14ea8a): long (6) and space buns (6.5) LOCKED (locked/hair_b3).
  Round 2 (5.5, judge/pl2_p1f_hair_b3r2; commit 5e32d3e4) took the critic's points for the other six:
  1. Pigtails and braids (blocking): the per-clip shapes above. Both lengths in front of the shoulders in the moves, the
     axe, the pick and the hoe (their checks pass); in the can, rod and strike clips the right one behind the shoulder (front
     on its root still shows: the pigtail's knob and tie, the braid's tied start under the ear; from behind it crosses the
     back of the head to the spine; facing E it hangs down the back). Pigtails tied HIGH just under the crown's shoulders
     (at ear height the rod's line left no room for a bump), each bunch springing out from its tie, swelling and flaring
     into ragged tips; braids from under the ears, thin plaits ending in a tie and a tuft; a centre part front on (skin at
     the hairline, a dark seam over the top) and from behind a dark seam low on the back of the head only. One length: the
     pigtails to y 85 front on, side on and from behind (91 down the back facing E, so the club held behind at the strike's
     lead crosses it: accepted by the coordinator, the length hangs differently there); the braids to y 89-90.
  2. Half up: front on the left lengths hang in front of the shoulder from under the drawn-back top (a dark line where the
     top lies over them, long strokes sweeping up and back), and the knot, now OFF the middle on the wearer's left on the
     crown's shoulder, peeks past the crown on the screen's right; from behind the top is combed across to it and the raised
     heads pass clear; side on it stands at the back of the crown facing W and peeks behind facing E. Its length: y 94 front
     on, 93 from behind, 96 side on (within tolerance, the coordinator).
  3. Ponytail: no line down the crown's middle from behind (the strips converge on the tie from the sides and the crown, the
     two strokes from the temples only); the tail is two smooth locks to a point with a slow S, side on to y 86 as from
     behind (the club at the strike's wind-up crosses it, where r1's tip ended on it).
  4. Bun: low at temple height on the wearer's left (from behind over the left ear, side on behind the ear facing W, past the
     back of the head facing E); where it lies behind the head the shell is kept whole (the pale disc facing E was the bare
     skull showing where the shell had been cut away for it).
  5. Long curls: from behind a low crown (the axe and pick heads now show 12+ rows) over three big ringlets fanning out to the
     wearer's left (the right stays close, where the rod's hand and the club pass), six shapes in all; each ringlet a corkscrew
     whose twists are lit on the light step (they read on the black dye).
  6. Batch-wide: each length its own segment (above); the long and half-up backs in big clumps (`back_locks`; long's S and
     side views unchanged); blonde measured on the backs (the r1 long back: 58% of its px in the three darkest steps, the
     blonde mean hue 41, sat 0.28, light 0.46, khaki; r2: 37%, 44, 0.36, 0.56; the half up's 37%, 43, 0.35, 0.55): the khaki
     was the area in the dark steps, the ramp is unchanged. The two spots the critic asked about: the ponytail's tip at the
     club wind-up W/E now crosses the club; the left space bun beside the raised club facing S passes the tool check (2 px
     clear, see the tools sheet).
  Round 2's verdict: ponytail (6.5), pigtails (6), bun (6) and half up (6) LOCKED, 24 of 26. Their lock polish (b3 r3, tests
  only): the ponytail from behind sets its tie and tail on the wearer's left, off the raised tools' column (the new haft-line
  check, which round 2's ponytail failed in 8 frames); the pigtails' knobs a px higher and in, each a lit bump of 2-3 px at 1x,
  3 px off the club's tip at the strike's wind-up front on; the half up from behind gathers its top to the knot (one smooth
  mass, its lower edge rising to the knot, thin strokes curving in to it, no bands across); the swaps only where measured
  (`BACK_AT`). Round 3, the last (6.5, judge/pl2_p1f_hair_b3r3; commit cf0d8c8e), for long curls (5.5) and braids (5.5):
  1. Long curls, blocking (from behind a pale slab lit to the top step over a level seam, read as a hat): three darker curl
     clumps under one thin crescent, the middle one over the two, the ringlets starting inside the crown under them; the
     outline stays low (the raised heads show 12+ rows). On blonde the ringlets' creases one step, not two, and the twists a
     touch lighter: the deep step from 34% of their px to 17% (it read olive beside the lit twists).
  2. Braids, blocking (from behind thin edges, and under the raised heads a plain dome with a part): both plaits drawn over
     the back of the head and the top of the shoulders, so they read from behind in every clip; the part 5 px off the
     middle on the wearer's right (`BR_PART`, front on mirrored); the tied start in the can's clip front on a lit plait stub
     with its tie and tuft under the ear (2-3 px at 1x); at the strike front on only the part (`CLUB_AT`). Accepted by the
     coordinator after round 3: at the strike's wind-up front on the club's handle crosses the jaw's corner under the ear,
     the one place the tied start can show (moved in clear of it, it sat on the cheek and read as a mark), so there the
     right braid's root is the off-centre part alone; the wind-up is brief, and the tie shows in the can's clip.
  Round 3's verdict: long curls (6.5) and braids (6) LOCKED: ALL 26 HAIRSTYLES ARE LOCKED (locked/hair_b3; the owner sheet
  judge/hair_b3_owner). Their lock polish (tests only): each plait lobe its own lit top left (the light step) and its own
  outline, its lower edge two steps down, so the plaits read on the near-black and blonde dyes; the braids swap at the rod
  S too (front on the right plait hung parallel to the rod 1-2 px outside it), their tied start a px in (2+ px off the
  rod's grip); long curls from behind the middle crown curl's top lit (dark all over, it read as a bun), front on one crisp
  crescent 3 px at its middle (the bold 5 px band read as a headband).
  Where the tools crowd the long styles (found in round 1; check every move with the full tool check, both bodies, as
  they differ by a pixel): front on the chest between the hands (x 50-62 in the head's space, y 66-84) is crossed by the
  axe, pick and hoe heads at their wind-ups and the rod's cast, so a length hangs either over the front of the shoulder
  (the braid at x 64-65 passed everything) or under those heads; from behind, a length within about 3 px of the spine at
  the nape shows the hoe's haft through a 1 px slit of neck (gather the nape hair into it); the rod's butt below the hand
  (x 58-64, y 82-88) and the club hanging at the side (x 60-66, y 91-101) bound the wearer's right of a long hem; side on
  the club held behind the back at the strike's wind-up passes under a front length's end at about y 75 (W).
  Found in round 2: front on the club at the strike's settle (S5) lies across y 88-92, so a front length ends 2+ px above it or
  hangs past it (the half up's to y 94); side on the club held behind at the strike's lead (W2, E2) lies across y 80-85, so a
  length in front of the shoulder keeps x 52 or less there and one down the back hangs past it; from behind the rod's hand
  (x 58-74, y 63-80) bounds a length on the wearer's right (cross the back of the head to the spine), and the pick's and hoe's
  hafts at their hits peek 1 px beside a tail whose edge slants in at the collar (keep it straight until under the collar).
  Per batch (`python3 hair2v.py b1 iou DIR`): `hair-silhouettes`, every pair of styles' 1x hair silhouettes
  in every facing and body, IoU at most 0.85, and tighter where a group read alike one way (`IOU_TIGHT`: crop, swept and
  side part facing S, 0.75; curly and afro, bob and lob, wavy and lob, wavy and bob, the same; batch 3's long and long
  curls, long and lob, ponytail and half up, bun and top knot, pigtails and braids, space buns and pigtails, the same), with
  the greyscale sheet. The judge sheet per style: both
  bodies, S W N E, the idle, a walk and a run frame, the axe's wind-up and hit, and sit, stacked as the game stacks them;
  then five dyes on the idle.

### 10.6c The wardrobe's 15 more hairstyles and 6 more beards (P1 last: batches 4, 5 and beards 2)

**Superseded: the owner reset all art to Sun Haven's pixel density** ("reset all art again from scratch with the reference rule"). The 2x hair
work below stops here; nothing more is installed. The lessons (LESSONS.md, the P1f hair rows and the KIT RULE) carry over. Left uncommitted:
hairs2.py's drill-4 edits (untested).

WARDROBE_ART (src/wardrobe_art378.js) offers 15 more hairstyles and 6 more beards; until a style's own v2 sheets are listed in
spr/hd/index.json the game draws it from its `legacy` style's v2 sheets, group by group (engine-fix worker, ae7a5afb), so each sheet
installed takes over with no code change. All are functions in `hairs2.py` (registered in S.HAIRS like the 26), drawn and checked by
hair2v.py's own machinery unchanged.
- **Batch 4** (`BATCHES['b4']`): undercut, quiff, pompadour, fauxhawk, receding, cornrows, bowl, sideshave. **Batch 5** (`b5`): waist, lank,
  sidetail, lowtail, plait (`plait1`, as `plait` is the braid helper), locs, gibson. **Beards 2** (`BEARDS2`, `BATCHES_BEARD2`): mutton,
  walrus, horseshoe, long, braided, scruffy (drafts only, not yet checked).
- **New machinery.** `done4`: side on batch 4's tall tops keep x 37+ over rows 22-40 (`KEEP_W4`: the axe's and pick's heads on the lead,
  W3/E3, reach x 35 there, above KEEP_W's brow). `clipped` (buzzed hair in the skull's outline, the buzz's steps and strokes),
  `shadow_under` (the undercut's disconnect), `cornrow` (a flat row, a lit edge, gentle chevrons), `strings` (lank's thin strings, under the
  jaw behind the shoulders), `locs_set`, `Snap` (thin strands drawn on the head's whole-pixel offset), `tie_acc` and `tie_layer`: the tied
  styles' tie in the acc slot (`TIE_MAT` 's2_tie', keyed in hair2v.setup to the acc slot's v2 ramp, key set (b); wardrobe378's wdMaps2
  maps it to `headacc` for a hair layer, to `neck` for a beard). `fade(..., snap=True)` for new styles (the locked styles keep the old
  phase). hair2v: `STACK_FROM` covers every batch from b2 on; `python3 hair2v.py <batch|styles> batch DIR` builds a round's batch sheets
  (`<tag>_1x.png`, `_idle_3x`, `_axe_3x`, `oldnew_<style>.png` legacy above new, `tools_<style>.png`, dyes, night, silhouettes against all
  41 styles). The locked sheets are unchanged by all of this (42 re-written sheets of the side part, braids and full beard: 0 px).
- **Rulings.** Shaved hair is SHORT DARK HAIR (STANDARD 7; the coordinator, b4 r2): the buzz's steps and flecks, never bare skin (skin
  with specks read as a rash and a wound). Lock at 6+ after two rounds; round 3 is the last, each style then locks at its better round.
  Silhouette pairs at 0.86-0.87 left after round 3 may be recorded as leftovers; the quiff-faux hawk 0.90 must clear.
- **Batch 4, round 1** (judge/pl2_p1f_hair_b4): undercut 6, pompadour 6, faux hawk 6, receding 6, bowl 6, quiff 5, cornrows 5, side shave 4
  (first fix: flatten the cornrows with scalloped rows). **Round 2** (judge/pl2_p1f_hair_b4r2; every per-style check green): bowl 7, faux
  hawk 6.5, receding 6.5, undercut 6, pompadour 6: LOCKED with the lock polish (the bowl's hem ragged at the nape, the faux hawk's profile
  notched deep, receding's horseshoe nape and a clear thinning patch, the undercut's clipped back inside the skull under the top, the
  pompadour's back four broad clumps fanning from the crown with ragged ends, no V); quiff 4.5, cornrows 5.5, side shave 5 go to ROUND 3.
  **The five INSTALLED** behind ?hd=1 (70 sheets `pl2_hair_<style>[_<group>]_<m|f>` and their packs; index.json HEAD's plus those 70
  entries only): their lock checks all green (judge/pl2_p1f_hair_b4lock); under all 29 hats no hair shows past a hat's cut and the
  coverings hide it all (`hats2.hair_under` / `cover_all` with the five: 350 checks, 0 faults); in the game with ?hd=1 each draws from its
  own sheet in every group (the quiff, not yet installed, still from the swept cut's). Gate on a build of HEAD's src: smoke off and on
  `state [32,true,true] ERR []`, test_pl2, test_ramp2, test_hats2, test_tile2, test_outfit2, test_hud2 ALL PASS, hd_index 0 errors;
  test_hd (3: the 2x hybrid "never built" twice, "detail finer than a game pixel") and test_face2x (3: brows and lipstick, the fringe dye,
  the fear face) fail the same with HEAD's own index.json, without these sheets: not this install's. Owner sheet: judge/hair_b4_owner.
- **Round 3, the last** (judge/pl2_p1f_hair_b4r3; blind critic: quiff 6, cornrows 6, side shave 5, round 3 beating round 2 for all three).
  The quiff widened to the brow and swept up and over to the wearer's left (front on a notch under the roll's end; side on a tall wall;
  from behind the top rising toward that side, the back tapered to a narrow nape: quiff-faux hawk 0.90 to 0.84); cornrows: front on seven
  rows from an arched hairline over the top, side on four rows (`CR_W`) in W and E, the braid end behind the LEFT ear in all four facings
  (`CR_BRAID`); side shave: the shaved side as the buzz's short dark hair (`flecks`: a few lighter 2 px runs). **All three LOCKED and
  INSTALLED** (the coordinator's rulings) with the lock polish: the quiff side on comes forward a third down the wall (`QF_LIP`, turned
  back with the head's pitch by `hang` g 4 so the reach's lean keeps it in the frame; its own keep zone `QF_KEEP`, x 37 from row 26,
  measured clear by the tool check), its top at y 22.4 and the crest's front corner rounded back so the hats' cut (CUT_REACH 14 px) still
  reaches it (at y 20-21 it showed over 12 hats); cornrows side on 1 px scalp lines in the skin's own shadow step (a part in `s2_skin`, so
  the game gives them the look's skin), from behind the screen-right rows a step down; side shave (confirm 5.5, beats round 3): the part
  3 px in, a band of buzzed hair inside the skull's outline from it down the temple to the ear (`SS_HOLE_S`), FLAT in the buzz's two
  dark steps inside a crisp hairline, a 1 px shadow under the long hair and a lit rim on its edge; from behind and facing E the clipped
  half inside the skull's outline, the long side's edge 2-3 px proud of it; the flecks a third as many. Checks: 51 PASS, 0 FAIL
  (locked/hair_b4/check_lock_r3.txt); silhouettes at most 0.849 (quiff-faux hawk m W); under all 29 hats no hair shows past a hat's cut
  and the coverings hide it all (780 checks, 0 faults; the hats judge's own rule: hair-under for the cut hats, cover-all for the
  coverings, nothing for the earmuffs); in the game with ?hd=1 each draws its own sheet in every group (not the short cut's, the crop's
  or the swoop's). Owner sheet: judge/hair_b4_owner (all eight). KNOWN LEFTOVERS (for the one full sweep at the end, the coordinator):
  the side shave's lifted top reads as a knob at 1x and its finish is below the legacy swoop's; the quiff from behind shows little of
  the crest; the quiff-pompadour pair side on 0.789 (0.786 at round 3); pairs among the five round-2 locks measured over 0.85 on their installed lock
  polish (found at the owner sheet, Dec 13; their sheets unchanged since 8c0be637): undercut-bowl 0.89 (m N), pompadour-bowl 0.87, undercut-faux
  hawk 0.86, side part-faux hawk 0.86, side part-undercut 0.85; the general gap (even stroke texture over a whole mass instead of
  a few hand-placed clumps lit as one volume).
- **The braided beard's tie** (engine, ?hd=1 only): wardrobe378 `wdMaps2` maps a BEARD layer's acc base to `headacc` as a hair layer's (the
  slot the wardrobe offers it as); today's `wdMaps` keeps 'neck', so the 1x braided beard keeps its colours. Test: test_beardtie2.js
  (PASS on this build; against a build without the change it fails, which is how it was first seen).
- **Batch 5, round 1 drafts** (judge/pl2_p1f_hair_b5, local): every per-style check green after these fixes: lank's back strings shortened
  to y 83-87; locs off the eyes (one face-side loc on the wearer's right, outside the eye; the wearer's left ones' inner edge at x 63+ under
  the chin) and from behind the loc right of the middle shorter (to y 66); gibson's roll side from behind rounded and lower; waist side on a
  heavy straight sheet (`long_side(sheet=)`), its inner edge 3 px off the back over y 72-84.
- **Batch 5, round 1 as judged** (judge/pl2_p1f_hair_b5r1b, local; the coordinator's pair rulings applied first; 122 checks PASS, 0 FAIL;
  all 259 silhouette pairs 0.85 or less, worst 0.849, no far-side exception needed). The plait hangs DOWN THE BACK (`PL_N` from the nape on
  the wearer's left, its lower half a touch out so it hides the club's handle at strike N5; `PL_W` behind the back, `zdown` under the nape;
  front on only its top peeks out beside the neck, `PL_S` at z 29): braids-plait 0.97 to 0.73. Waist to the knee (`WAIST_END` 113, a blunt
  hem `WAIST_TIPS`, from behind 2 px narrower with no flare, `WAIST_NARROW`/`WAIST_FL`; long_N and long_side take `tips_k`, the locked styles'
  defaults unchanged: 0 px on 80 locked sprites): long-waist 0.93 to 0.85, halfup-waist 0.89 to 0.82; front on its length ends 4 px over the
  hem behind and the curtain's inner edge goes out past the hips (the club at strike S4). The low tail is tied at the nape on the wearer's
  RIGHT (`LT_TIE` 55.2; 1.6 px in, the axe's haft at N3 stood on it; 2 px out, the hoe at N4 and the rod at N1 met it), full and short
  (to y 80.6): ponytail-lowtail 0.90 to about 0.75. Gibson from behind: a bare swept-up nape (`GB_NAPE`), the roll full all round (shell 3.4/3.0),
  the knot standing out on the crown's left (`GB_KNOT_N` 32.8, 40.2; higher, the pick's point at N2-N3 passed 2 px off it): short-gibson 0.88
  to 0.83. Side tail facing E: the hair combed round the nape (`ST_E_NAPE`): against plait, slick, space buns 0.74 or less. Locs from behind:
  the crown flatter (`LOCS_TOP_N` 2.4) and the outer loc 4 px longer (the next two longer met the club's handle at strike N5):
  curlylong-locs 0.86 to 0.84. sh_ref.png: Lucia, Anne, Catherine, Iris (hand-picked; shref.py's own picks for those names were a cardboard
  box and hats). shmeasure: the composed frame fails size, outline value and line density (the locked body); the hair layer fails outline
  value for all seven (the hair ramp's outline step #130a08, value 0.034, shared by every style).
  **The blind critic** (hidden Sun Haven comparison: 8, the bar under the owner's final rule "same or higher"): waist 4, lank 4.5, side tail
  5, low tail 4.5, plait 5, locs 3.5 (beats today's: NO), gibson 4.5 (NO). BLOCKING: locs read as straight hair with a blunt fringe; waist
  turns stiff as a plank in the bent hits side on (axe, hoe, pick hits W and E). Worth fixing: gibson N's bare lower skull reads as a cap;
  the plait's and low tail's ties in the acc default red merge with the plaid (side tail's pink barely shows); plait and low tail look the
  same front on. One fix each: waist, in the bent hits W/E hang the back length straight down from the nape (a per-clip shape, `VARIANT`),
  about 3 tapering locks; lank, 4-5 clumps 3+ px wide tapering to points, one hard wet shine on the flat crown; side tail, the tail twice as
  wide, flaring into 2-3 pointed locks; low tail, front on the sides swept back behind the ear and the tie's bump under the jaw; plait,
  front on the drawn-back sides and the braid's root at the neck; locs, no fringe, 6-8 rope locs from a parting, each 3-4 px wide lit as a
  tube, rounded tips, gaps at the hem; gibson, facing N the hairline down to the nape. The general gap (all 41 styles): volume (Sun Haven's
  hair stands well off the skull and makes the silhouette; ours is a 1-2 px shell), value range (violet-dark to near-white cream; ours dark
  brown to tan), locks (a few big pointed locks, each with its own shine crescent, shadow wedges where they tuck under), outline (a dark of
  the hair's own colour, not near-black).
- **The coordinator's rulings after b5 r1 (NEXT, in this order):**
  1. The hair-ramp part of F6 NOW: widen the hair kind's v2 ramp, a violet-dark deep step up to a near-white cream highlight, from the
     Sun Haven-calibrated hair steps in `tools/art2x/sh/ramps.json` (`ramps.make_ramp(base, 'hair')`: values for brown 0.114 / 0.18 / 0.30 /
     0.38 / 0.48 / 0.77 of L*), the outline step a dark of the hair's own colour at value about 0.08-0.14 (browns near #2e1a01). Change it
     where the v2 hair ramp lives: `hd_index._ramp2`/`ramp2` (kind hair, table `R2`), `src/wardrobe378.js` `WD_R2.hair`/`rampV2` (hair only,
     under ?hd=1), test_ramp2's expectations. The art is drawn in KEYS (key set (b): the v2 ramp of the default #6a4224, `pl2x.style_ramp`,
     `wdKeys2`), so changing the ramp changes the keys: keep the OLD v2 hair ramp's six colours as a further key set in `wdKeys2` and
     `hd_index.keys2`/`slot_keys2` (each mapped to its step), so every installed sheet recolours to the new ramp with no re-render (ruling 5),
     and new sheets drawn in the new keys map too. hair2v's `dyed()` and the judge sheets follow `ramp2`. Flag off stays pixel-identical
     (v1 uses `wdRamp`). Full gate before the src commit.
     Measured start (`ramps.make_ramp(c, 'hair')` against `hd_index.ramp2(c, 'hair')`, outline to highlight): the default #6a4224 now
     #130a08 #301b11 #4b2c1a #6a4224 #906032 #c18f51, calibrated #2e1a07 #40201a #563223 #684327 #825f39 #d7b487 (the outline a constant
     warm brown about #2e1a07 for every dye, the highlight cream); blonde #d8c27a calibrated #2d1a03 #705233 #af9262 #d7c280 #f6d28d #ffe6b9;
     near-black #14100e: make_ramp lifts the base to #4b4746 (the wardrobe keeps the chosen colour as the base step: decide which wins).
  2. A DRILL before the rollout: side tail (best, 5) and locs (worst, 3.5) in the new ramp, big pointed locks 3-4+ px wide at 1x with a
     shine crescent each, shadow wedges, 2-4 px of volume off the skull; a folder with idle S W N E both bodies, sh_ref, old vs new, to the
     coordinator. If it reaches 8 or comes close, apply it to the whole batch.
  3. Then batch 5 round 2 with every fix above, the waist hanging straight down in the bent hits, the tied styles' default tie a dark that
     contrasts with the plaid (dark brown or black).
  4. Beards 2: the tool fixes, drawn in the new ramp and the lock approach from the start.
  5. Locked hair (batches 1-4) gets the new ramp through the keys; its lock and volume rework is F6, after batch 5: do not redraw it now.
  The pass mark (owner, final): a style passes when its (a) "belongs beside Sun Haven" is the same or higher than the hidden Sun Haven
  comparison's (a) in the same round, and (b) it beats today's; no round limit, no exception; a plateau (two rounds under half a point)
  means a drill of the weak skill until the drill matches its comparison, then back to the style; still stuck goes to the owner.
- **Ruling 1 DONE: the hair ramp (under ?hd=1 only).** `hd_index._hair2` = wardrobe378.js `hairV2` (one function in both, the same
  operations in the same order, so they agree to the unit on all 276 test ramps): worked in L* (CIE Lab) on the chosen colour, Sun Haven's
  hair steps (`HAIR2`: deep .473 and shadow .788 of the base's L*, at most 6 and 5 under the step above; light .161 and shine .636 of the
  headroom; chroma x .689 .827 1.084 1.063; darks toward Lab hue 305 by 24/12 degrees, lights toward 85 by 10/16), the outline a dark of
  the hair's own colour at L* 11.5 (8 at least; hue the base's turned 15 degrees warm, chroma .75 of it up to 18). The base stays the
  chosen colour; a near-black is lifted to L* 20 + a quarter of its own (black #14100e's base #363231, L* 21: Sun Haven's black hair sits
  near 27) with its shine softened, a near-white lowered to 88, a grey leans (a near-black's sheen cool, blue-grey), a hot red's light 28%
  calmer. The default #6a4224 is now #2b1c00 #3e1c16 #593221 #6a4224 #835e35 #d9b383 (L* 12 15 25 32 43 75); blonde #281d00 #72512f #b1915e
  #d8c27a #f8d286 #ffebc9. The OLD ramp is kept as keys: `ramp2_v1` / `wdRamp2v1` (the HSV steps) and `keys2`/`wdKeys2` for the hair kind
  list today's six, then the old v2 six, then the new six, so every installed hair, beard and brow sheet maps to the new ramp of any dye with
  no re-render (the brow slot is kind hair too: brows follow). `hair2v.dyed` maps both key sets; its `'v1'` shows a layer in today's
  colours (the old-and-new sheets' legacy row, so (b) compares against what the game shows). test_ramp2: the six dyes as calibrated, every
  swatch's outline at L* 8-14 in its own hue, the deep step toward violet, the shine over .35 of the headroom, black's sheen cool, ginger
  calm, blonde's darks warm, the old ramp agreeing with Python and present at its steps in the hair's and the brow's keys, no key in two
  steps or two slots. Gate (build of the working tree): smoke off/on/phone `state [32,true,true] ERR []`, test_hd, test_pl2, test_ramp2,
  test_hats2, test_tile2, test_outfit2, test_face2x, test_hud2, test_wardui2, test_pl2fix, test_peers2x, test_beardtie2, test_port2 ALL
  PASS, hd_index 0 errors (510 warnings, HEAD's count); flag off against a build of HEAD (runN: 11 looks' composed sheets, the HUD face
  sampled 16 times, wardrobe lists, requests): 0 differences.
- **Ruling 2, the DRILL (side tail, locs) with the lock kit** (`hairs2.py`, "the lock kit"): `Kit` paints a style step by step (flat
  normal, pattern = step - 3, so the steps are exactly the ones painted): a dark under-mass (`under`: the deep step, the shadow step on the
  dome's lit upper left) standing off the skull, big pointed locks over it (`plock`: a ribbon tapering to a point, lit as a tube: the far
  third the shadow step, the tip a step down), each later lock casting a wedge down and right on the ones under it (`emit`: the contact a
  deep seam, then a step down; `seam=True` also a step down along its other edges), the shine by the KIT RULE (`lit_mass`, `BANDS`: one
  band per mass at the crown's upper left, broken a px in from each lock's edges; a lock's lit edge takes the light step only where the
  head's light reaches, `LIT_ON`), `rope` (a loc: a tube, its lit half in twist dashes on its own phase, its far edge deep, its top dark, a
  rounded tip at the bottom only), `radial` (a round-1 mass cut into locks along seams fanning from a point and painted the same way),
  `keep4` (side on, done4's brow zone kept clear at every pitch). Volume: the crown 4 art px off the skull at most where overhead tools pass
  (5 px made a "crown feature" the axe's and pick's heads stacked on: hair2v FEATURE 4).
  **Drill 1** (judge/pl2_p1f_hair_drill1): side tail 6 (was 5), locs 4.5 (was 3.5), both beat today's; the hidden comparison 8. The critic's
  points and the KIT RULE in LESSONS and the practice log. **Drill 2** (judge/pl2_p1f_hair_drill2): the fixes: side tail one band per mass,
  the tail over the front of the shoulder in W as in S, facing E the far tie's bump and the tail's tip behind the nape, the tie in its
  dark default (`hair2v.TIE_DEF` #2a1c16 on the judge sheets; WARDROBE_ART's `def` {"acc": ...} for sidetail, lowtail and plait at the
  install, which the wardrobe sets as `headacc` when the style is chosen); locs from the parting as separate tubes with dark gaps (`pr`
  profile narrow at the root), dark tops, offset twists, the crown's edge the shell's (ropes clipped to it side on), the under-mass deep.
  The locs hair-fit (25 px at axe/hoe W3/E3) was the per-lock crescent step flipping with the head's fractional offset: 0 px with the band.
  **Drill 2 verdict** (bar 7.5): side tail 6, locs 5, both beat today's; BLOCKING the locs' crown-edge ropes lit end to end (a headband);
  the KIT RULE additions: the full ramp in every style (the violet deep in tucks and shade sides, cream on the band only), 3-4 big clumps
  per mass. **Drill 3** (judge/pl2_p1f_hair_drill3, committed 5673cd63): the band on the crown and wider (its cream survives at 1x), the
  deep along each lock's shaded edge (`plock`: a < -0.80); side tail W behind the jaw's corner, N three big clumps, the tie flat in two
  steps (`tie_acc`); locs' crown-edge ropes `dark=True` (shade end to end), the shine as four short offset dashes (`BAND_DASHES`), a 1 px
  deep gap along every rope over another (`Kit(seam_step=1)`), no shaded-half creases, widths varied. Both 17 PASS, silhouettes 0.81
  at most; the side tail's palette 11-13 (hair, tie, the cast shadow on the forehead). Sent to the coordinator; NEXT: its verdict, then
  batch 5 round 2 in the kit once the drill reaches the bar or stalls (plateau: two rounds under half a point).
  **Batch 5 round 2 drafts** in the same kit (`waist_d`, `lank_d`, `lowtail_d`, `plait_d`, `gibson_d`, staged in the scratchpad's
  hr/kit.py until drill 2's verdict; the waist's side length `hang`s straight down from the nape at any pitch, the plait's root shows front
  on but tucks as round 1's in the axe's and pick's clips (`VARIANT['plait']`), the low tail's tie bump under the jaw, Gibson's nape a V
  of hair down to the neck), now in hairs2.py as `<style>_d` (unregistered under the real names: hair2v's tools map them when
  checking): full checks waist 17, low tail 17, plait 21 (with `VARIANT['plait'] = PLAIT_TUCK`), Gibson 17 PASS; lank: its cheek strings
  back to round 1's width (hair-fit 5 px at reach S3 / hurt S0), strike W1 a 1 px sliver side on still open. Their bands sit on the crown as
  drill 3's.
- **Beards 2** (drafts in `hairs2.py`, as committed; their first checks ran, judge/pl2_p1f_beards2, local): every check green but the
  tool contacts and two hair-fits. FAIL: mutton axe S1 (m kiss 20 px; f miss 4); horseshoe axe S1 (kiss 8/11); walrus axe S1-S2, pick S1-S2
  (2-3 px), hair-fit f reach S2/S3 5 px; long can W1-W3, rod S1, rod W4 (2-5 px), hair-fit f reach S3 5 px; braided can W1-W3 (4-5 px), rod W0,
  axe/pick W6 (f); scruffy axe S7, hoe S2, rod W4-W5, strike S2. What the frames show (`bdbg`-style ASCII maps: the beard, the tool's front
  and back parts from `tool_frames`): at axe S1 and pick S1 facing S the tool's head sits right under the chin and the face's marks ride 2 px
  down (ftilt), so anything under the mouth touches it: the chops and the horseshoe's bars must END by the frame's row 66 (head space about
  64.6) or run fully under the head; bars that sit beside the axe's left edge (x 43) kiss it, and bars out past x 40 leave the face. Tried and
  NOT kept (reverted to the drafts): the chops cut at y 67.6, the bars to y 67 or flared out (still a kiss at axe S1); the walrus's top
  under the nose (axe/pick S1-S2 went from kiss to a 2 px miss, a new rod W2 contact); the long beard's point narrowed and its W front 2 px
  back (moved the contacts to strike S1-S2, E1 and axe/pick E7); braided's W plait 4 px back and scruffy's whole middle hem (not measured).
  Next: redraw with the new ramp and big locks (ruling 4), measuring each beard's contacts per frame.
  **The axe/pick S1 frame, the choice (ruling 4):** how the locked ones pass it: the full beard is BROAD, so the tool's head crosses it
  (beard showing on both sides: `beard_meet`'s crossing); the goatee is broad at the chin for the same reason; the moustache ends above the
  head's row 64.6; the stubble is a see-through shade (the soft-contact exception). The body: the tool's front part is drawn over the
  chin in that frame (the tool sheets' own split, locked). Of the three ways: a per-frame layer order (the beard over the tool's head in
  S1) needs the locked tool sheets' front/back split or the compositor changed for one frame, and would show the tool's head sinking
  behind the chin; a clip (the beard cut under the tool) is already what the stacking does, and the kiss is the geometry, so it changes
  nothing; a SHORTER BEARD is the least visible, but "in that one frame" breaks the one-block-per-clip rule (hair-drift 0 px within a clip;
  STANDARD 7's per-clip shape): so the narrow beards (mutton chops, horseshoe bars, the walrus's droop) get a per-clip shape, `VARIANT`
  for the axe's and pick's clips facing S, their lower ends at the head's row 64.6 (the change falls on the clip's first frame, where the
  whole pose changes; 2 art px, 1 px at 1x); the broad ones (long, braided, scruffy) are made broad enough at the chin to be crossed.
  Same pattern as the plait's round-2 root (`VARIANT['plait']`). sh_ref for the beards: Albert, Harold,
  Thorian, Wise_Old_Man (npc_static_sprites/*_native.png) are bearded.
- **Gate build:** a scratchpad folder: g2d -> the repo's src; spr/ a folder of links to each of the repo's spr folders but `out`, and spr/out
  holding a link to cat.png and a sprites.json with the cat's entry (the repo has no spr/out/sprites.json; the entry is the one index.html
  carries); px/out -> spr/portraits; vendor, sw.js (or smoke logs a 404) and the icons/manifest linked; base2.html, lintcomments.py and build_release.py (as build.py)
  copied from tools/; t339/farm339_r7.js, t341/transit341_r10.js, t352/world352_r2.js, t360/story337_x1.js and t360/ui337_x1.js copies of
  src/farm339.js, transit341.js, world352.js, story337.js and ui337.js. `python3 build.py`, served with http.server on a FREE port (many
  servers run on this machine: 8799 was someone else's build; check the server's log, and grep the served page for your change).

### 10.7 Checks and judge sheets

- **The facing check.** `hd_index.py` and `style2x.py check` fail any clip in any v2 sheet that is missing a facing, or
  missing a frame in one.
- **The rig checks.** The rig, arm, clearance, limp, swing-path and strike checks run on every clip in all four facings.
- **The silhouette check** (`style2x.silhouette_check`, P1 b2r): in every facing a swing's outline (body and tool, without
  the smear or chips) changes by 130+ px between the ready pose and the wind-up, and between the wind-up and the hit,
  counting only pixels more than 1 px from the other frame's outline. So no facing can look static. The first back view
  scored 41-90 px from ready to wind-up. The other moves are held to it from the ready pose to the frame the move is for
  (`SIL_PAIRS`: reach to the hit, hurt to the cower, spellcast to the cast, the can to the pour; the strike as the axe,
  ready to wind-up and wind-up to hit, for every weapon); sit is a breathing loop. The outline must also
  change its SHAPE (P1c move2 critic: a figure that only sinks reads static). Each outline's rows from its top to its bottom
  are set on 64 rows, with the left and right edges measured from its own middle. The edges' change is summed, so a sink
  or squash scores near nothing. The minimum (`SIL_SHAPE`) is 300 for a whole-body move (the axe, the reach's kneel, the
  strike), 200 for hurt (the arms pull in over the body) and the can (an arm move with the tool beside the body), and 150
  for spellcast (an arm move); the pick 200 (its head a bar seen across over the crown, where the axe's broad bit fans
  out: from the front its ready to wind-up changes the outline's shape less). The committed static versions scored 90-123
  (hurt from the front and behind) and 209-286 (the reach from behind, which only sank): both fail.
- **The swing's own checks (pick2, hoe2)** (`style2x.swing_check`):
  - `head-roll` (front and back, every swing): the head keeps one lie, its width across the swing plane at its drawn
    scale changing by at most `HEAD_ROLL_STEP` (3 px) from one frame to the next, the loop included. Calibrated so the
    committed pick fails (6 and 4 px facing S and N) and the axe passes (1).
  - `hoe-lift` and `hoe-drag` (EVERY facing, hoe3: the standing rule, a check runs in all four facings unless the
    brief gives a written reason): the hoe's lift turns at least `HOE_LIFT_LESS` (20) degrees less than the axe's in that
    facing, from the ready pose to the held wind-up; its last frame drags the blade's edge `HOE_DRAG_MIN` (4)+ px back
    toward the feet from the bite in the swing plane, facing S also 4+ px up the screen, and the head's top rises 2+ px
    (the body carries the drag). `head-roll` runs front and back only: side on the head is drawn in profile, so its roll
    about the haft cannot show.
  - `rod-side` (front and back, rod2): the grip 2+ px to the body's right of the centre line and the rod 8+ px out to
    that side on average (side on the axe's midline check covers it).
  - `rod-size` (every facing, rod3): the rod's length on the screen, grip to tip, within 85-105% of its own 34 px (never
    longer; at most 15% shorter, turned toward the camera), and at least 60% of it in sight (from behind the part in
    front of the body is hidden). `rod-head` (front and back): 2+ px of background between the rod and the head and hair.
  - `hit-chips`: 4-6 whole chips (2 px the axe's, 3 px the pick's and hoe's, `CHIP_SIZE`) in THIS target's own palette
    (the stump's browns, the rock's stone, the soil's browns; it was labelled the wood's for every target and accepted
    any target's colours).
  - The hoe's wind-up load (`windup-load`) is its lower arc: the blade at or under the crown, within 18 px (the hair raises the crown 3-4 px), the grip
    within 2 px of the chin; its lead leans up to 35 degrees from upright.
- **The body-only silhouette check** (`style2x.body_silhouette_check`, P1c onehand2 critic: "the body carries the move in
  every facing; the tool alone never does"): the figure without the tool, the arms and the hands (the torso, shoulders,
  hips, legs and head) must change its outline's shape, size aside, by `BODY_SHAPE` (110) between the frame before the
  move and the move's own frame: a swing's wind-up and hit (the axe, pick, hoe, strike), a pose clip's ready and key
  frame (reach, hurt, spellcast, the can's pour). Calibrated so the committed one-handed strike fails from the front and
  behind (71-92) and the approved axe passes everywhere (115+). Every clip runs it in every facing.
- **The balance check** runs on every held frame and every hit frame. The supports are the planted feet, a kneeling knee
  and a seat.
- **Judge sheets** show every clip in all four facings side by side, S, W, N, E. So do the GIFs. No more single-facing
  sheets.
- **Batches for the critic,** in this order:
  1. idle, walk and run;
  2. the axe;
  3. the other tools;
  4. the rest.

  Each batch is committed once it is tested.

## 11. Glowing parts at night (A0 r2b: the Hollow's carved face)

- **What glows.** The Hollow's carved face glows: its eyes and its grin. That is every pixel of the `glow` material in
  every frame of `hollow.png` at 2x, in all facings and clips (facing N there is none). It is the candle inside it. The
  rind's warm halo round the cuts does not glow: it is lit art and takes the night grade like the rest of the body.
- **How the build draws it.** At night the renderer draws the face on the GLOW layer, after the night grade and the moon
  wash, at about 95% of its unlit colour, so the dark never dims it. It adds one soft warm glow point at the face's centre.
  The A0 plates use (255, 200, 120), strength .55 and a radius of 18 art px at 2x.
- **What the sheet ships.** Ship a glow mask per frame: either a second sheet with the same layout and only the glow
  pixels, or the `glow` palette indices listed in the sheet's JSON. The renderer draws the mask in the light pass. Without
  it, the face goes dark at night like everything else. A0 r2's horror sheet showed exactly that in its night row, because
  only the plates applied the glow; r2b's sheet applies it the way the engine must.
- **Other emissive art follows the same rule,** for example a lit window's panes (B0's `night_light`, which uses an
  emissive mask with an exclusion mask) and lanterns.
- **The watcher is NOT emissive.** At night its pale mask is lifted to about 30% of its day value, so a faint shape shows
  with its eye holes darker than the night. It is never a lamp or a single bright point, which reads as a star.

