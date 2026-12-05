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
    (these read the 1x sheet).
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
  and the game code that times it. That is engine work: ask for it, don't just draw it.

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
