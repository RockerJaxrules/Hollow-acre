# The character maker and the wardrobe on the player sheet v2

V2_PLAYER_QA B4 (the maker, the wardrobe, the Outfits presets and the photo maker showed today's 1x sprite with `?hd=1`) and W6 (the
"Low-cut neckline" row only appeared after a tab switch). Installed behind `?hd=1` in `src/wardui2.js` (the build's LATE369 list, after
hudface2.js). Without the flag the module returns at once and the maker is exactly today's (last part).

## What you see with ?hd=1

- **The figure** (maker and wardrobe) is the v2 player from the v2 sheets: the clip and facing you choose (walk, idle, run in all four
  facings; the hoe, can, axe, pick and rod swings with the tool's own v2 art, its back part behind and its front part in front). It
  changes at once when anything changes, the body included: the new look shows standing (one frame) in the same frame, and the clip's
  whole row follows when the page is idle (a walk row is 8 frames, 0.4 s on a phone slowed 4x).
- **Every thumbnail** (the maker's and wardrobe's tabs, the saved outfits, the photo maker's two pictures) comes from v2: the idle frame
  facing you with the item on, cropped to its part and scaled by a whole number:

  | Tiles | Crop of the 96x128 frame | Scale |
  |---|---|---|
  | hair, two-tone, hats, on your head | the head with room for the tallest crowns (hats from y 0, hair from y 10), 96x80 | 1 |
  | beards, glasses, masks | the face, 48x40 | 2 |
  | tops, outerwear, top patterns | the torso from under the chin (y 71), 48x40 | 2 |
  | bottoms, bottom patterns | hips to feet (y 88), 48x40 | 2 |
  | shoes, socks, belts, wrists, gloves, neckwear, earrings | their own part, 48 wide | 2 |
  | eyes, brows, liner, shadow | the eyes and brows, 32x22-24 | 3 |
  | lips, nose and lip piercings | the mouth or nose, 24x16-18 | 4 |
  | bags | the back, seen facing N (where a bag is worn) | 2 |
  | the "Low-cut neckline" row | the scoop close up, 24x20 | 4 |

  The crops come from every item's own extent in that frame on both bodies (the hair within x 21-74 from y 24, the hats from y 4, the
  tops x 26-70 from y 69, the bottoms from y 94, the glasses y 46-74).
- **Whole screen pixels.** The maker is zoomed by the interface size (`#creator`'s zoom, `--tu`: 1.16 on a 1280x720 desktop) and many
  phones have a pixel ratio of 2.625, so "2x" in css came out as 2.32 or 5.25 device pixels and every third column was wider. Each v2
  canvas gets the largest whole number of DEVICE pixels per v2 pixel that fits its box (zoom x pixel ratio), so the pixels are even at
  any interface size or phone. On a 390x844 phone at DPR 3 the sizes are the same as plain 1x/2x/3x css; on a desktop a tile is up to
  14% smaller than a fractional stretch would make it. The figure's framed box keeps today's size (its padding takes up the rest).
- **The new items read as themselves.** Crop top, low-cut top and tank top differ; mini skirt and short shorts differ from the skirt and
  shorts; Body: Female and Body: Male differ everywhere.
- **The cleavage option.** Its art is one 1 px line, 4 px long, in the skin's mid step, on the female body only (CLOTHES2.md). In the
  Tops grid the low-cut top's torso crop at 2x can't show it, so the neckline row is the scoop close up at 4x, where the line is clear
  (judge/v2_ui `04_...`, `24_...`). On the male body the two sheets are pixel-identical (the option draws nothing), so there the row isn't
  offered: two identical pictures were the inspector's complaint. Switching body shows or hides the row at once.
- **W6.** Any section that comes or goes with what you wear or your body (the neckline row, a pattern grid for a top that takes one)
  appears at once: after each change the tab's shape (each section's items, the pattern grid, the body) is compared with the one drawn,
  and the tab is drawn again where it was scrolled to (`wduRender(true)`).
- **A look v2 can't draw** (`pl2Ok`, as the world decides, e.g. a sheet that won't load) keeps today's thumbnail and today's figure, as the
  world then draws today's 1x player. So does a window too small for v2 (`HD.k` 1).
- **The 15 hairstyles and 6 beards with no v2 art** (B1) are composed as the engine composes them (`pl2Group`, which draws them from their
  legacy style's v2 sheets, ae7a5afb). Nothing here special-cases them; test_wardui2 checks their tiles are drawn, never blank.

## How it is composed

- **The world's own frames, not a copy of them.** `wu2Rows` composes frames [0, n) of one clip in one facing exactly as `pl2Compose`
  composes the whole group: the same layers and sheets (`pl2Group`, so the engine's stand-ins and fixes come through), the same rows
  (`pl2Row`), the face read from the base frame by frame (`pl2Feat`), and `wdComposeRows` over the four pixel phases with pl2Compose's
  options, in its passes (the layers up to the body; the face items by `WD.facePass` on the v2 anchors; the layers over it). A thumbnail
  is one frame (pl2Compose's whole move group is 1 s on a desktop, 1.3-1.7 s slowed 4x). test_wardui2 compares them with pl2Compose's
  sheet: 0 px different.
  - One exception, handled: the dots pattern is decided across a clip's frames (clothes2.js `dots3`), so with dots worn a thumbnail
    composes the idle row (4 frames) and shows frame 0.
- **Kept, so a phone keeps up:**
  - *Each layer's rows* once read from its sheet (`WU2.raw`, 24 MB at most): they are the sheet's own pixels, whatever the look, so a sheet
    is decoded once, can be let go, and a colour change needs no sheet at all. (Each compose takes a fresh copy of the whole pixels:
    clothes2.js keeps a pattern's plan by that array.)
  - *The layers under the item a tile changes* (`WU2.pre`, 16 MB at most): the body, shoes, trousers and the plaid shirt under every
    hairstyle are composed once (the plaid's plan was half the cost of every hair tile). The key is everything those layers depend on: the
    look without that item, all its colours and patterns, the body, the layers and the sheet each is drawn from. Splitting a compose at a
    layer is pl2Compose's own split between its passes, so the result is the same (test_wardui2, 0 px). What a change can reach beyond
    its own layers is listed (`WU2_VARY`): a hat or a head piece cuts the hair and beard, a dye recolours the hair, and anything not listed
    (gloves, cuffs and socks recolour the body; the face items paint the face) keeps nothing under it. Every colour is in the key, so tabs
    whose items bring their own first colours (tops, hats) compose each tile whole.
  - *Every picture* by its look's signature (480 thumbnails, 16 rows).
- **Drawn lazily**, the tiles on screen first: wardui378's queue (a few per frame) calls `wduThumb`, which wardui2 wraps.
- **Read ahead (follow-up 1, Dec 13).** Once the maker or wardrobe is open and has drawn what it shows (its queue empty, the figure's row
  done), every other tab's tiles are composed in idle time (`requestIdleCallback`), in the order wardui378 will lay them out (the plan is
  its own `wduSecHtml`, parsed for `data-th`). Their sheets go into a second, low queue: four in flight at most, served only while nothing
  the screen wants is waiting (a sheet the screen asks for moves up); each read-ahead tile's own sheets are let go (`hdDrop`) as soon as it
  is made, its rows kept. At the title (v2 data in, nothing open) the Hair and Tops tabs are read ahead the same way for the maker New game
  opens on, with the body it will give (`bdOf`, else from the gender as wduOpen picks it); a game continued without the maker lets all of it
  go. When the maker closes the sheets and rows go; up to 200 thumbnails stay (a wardrobe opened again on the same look draws at once).
- **The sheets** are asked for a few at a time (8), the look's own first (every tile needs them), then in the order the tiles want them:
  forty requests at once kept the body's sheets waiting behind the hairstyles'. They are held with the engine's `hdHold` and let go with
  `hdDrop` (ae7a5afb's counts, so a compose of the world's never loses a sheet the maker holds, nor the other way round); the look's own
  are kept while the screen is open, the others up to 24 MB, least recently used first; everything goes when the maker and the photo
  window close.
- **No inline styles.** A canvas's size is a rule in a style sheet of its own (`#wu2css`), keyed by a data attribute: settings367's popup
  guard (`pop7Fit`) measures the whole page again on every style change, which cost 1.1 s over a hair tab's tiles slowed 4x.

## Files

- `src/wardui2.js`: all of the above; the hooks are wraps of wardui378's and photo381's functions.
- `src/wardui378.js`: `wduSlotDraw` split out of `wduOutfits` (the same code), so a saved outfit's slot can be drawn from v2.
- `src/photo381.js`: `phDraw` split out of `phPaint` (the same code), so the photo maker's two pictures can be drawn from v2.
- `tools/build_release.py`: `wardui2.js` at the end of LATE369.
- `tools/art2x/test_wardui2.js`: the test (flag off untouched; the frames equal pl2Compose's, whole and on kept layers; the figure; every
  tab's tiles from v2, drawn, at whole device pixels; the new items; W6; the neckline row and the male body; B1's styles drawn; the
  fallback; outfits; photo maker; and the tab-open times, printed).

## Measured

Headless Chromium, the CPU slowed 4x (`Emulation.setCPUThrottlingRate`), the title left to settle 12 s before New game, median of 3 runs.
"vis": until every tile on screen is drawn; "all": every tile of the tab. Today's maker is the same build without wardui2 (HEAD), its 1x
thumbnails.

| Phone 390x844 DPR 3, CPU 4x | v2, read ahead (Dec 13) vis / all | v2, 443bba74 vis / all | today's 1x vis / all |
|---|---|---|---|
| New game: the maker opens on Hair | 0.39 / 1.1, 0.52 / 1.3, 0.67 / 1.6 s (3 sets) | 2.7 s / 4.9 s | 0.6 s / 2.0 s |
| Tops, first time, after 3 s on Hair | 55 ms / 0.20 s | 2.1 s / 4.3 s | 0.2 s / 0.4 s |
| Tops, first time, clicked at once | 94 ms / 0.20 s | | |
| Hair again | 63 ms / 0.33 s | 0.12 s / 0.7 s |
| Tops again | 64 ms / 0.22 s | 0.10 s / 0.47 s |
| Hair after a colour change (every tile again) | 0.67 s / 2.4 s | 0.09 s / 0.7 s |
| Pick a top: the figure shows it | 0.11 s | 0.06 s |

The desktop (1280x720, CPU 4x) is in the same range (Hair first 3.0 s, Tops first 3.1 s, again 0.16 s). test_wardui2 prints its own run
of the phone numbers (the gate's run: Hair first 2.0 s, Tops first 1.3 s, again 45-66 ms).

- **Where the first time goes.** A tab's first open loads each item's sheet (fetch, decode, read its row): about a sheet per tile, through
  several main-thread steps each, while the game itself is busy (the world's generation in idle time, and the engine's old 2x hybrid
  compose `wdHD` at New game, one 1-1.5 s task slowed 4x, which isn't this code: gone since follow-up 2, below). After that a tile is a compose of one frame: 5-10 ms slowed
  4x on a kept prefix (hairstyles), 13-35 ms whole (a top with the plaid). Opening a tab again is 30-60 ms.
- **What was cut on the way** (the first version composed every tile whole, from the sheets): the Hair tab's first open went from 4.9 s to
  2.2-2.7 s (the kept prefix: 58 of 62 tiles reuse it; the plaid shirt's pattern plan was half of each tile), a colour change from
  1.5 s to 0.4-0.7 s for the tiles on screen (the kept rows: no sheet at all), the popup guard's 1.1 s (no inline styles), the
  figure's 0.4 s walk row out of the way (idle time). The longest frame while a tab fills is 0.3-0.6 s slowed 4x (one compose of a
  prefix, or the figure's row).
- **Memory while the screen is open:** the look's own sheets (5-7, about 8 MB decoded), the others up to 24 MB, the kept rows up to 24 MB
  (a hair tab's 62 tiles: 7 MB), the kept prefixes up to 16 MB (the hair tab: 3, 0.15 MB), 480 thumbnails (small). All let go on close.

## Without ?hd=1

The module returns at once; wardui378.js and photo381.js have one function each split out with the same code (`wduSlotDraw`, `phDraw`).
Compared with HEAD's build, both without the flag (`cmpoff.js`, scratchpad): the maker's 12 tabs on both bodies (24 tabs) with the same
HTML, all 526 thumbnails the same pixels and sizes, the figure's composed rows for all 8 clips in all 4 facings on both bodies, the saved
outfits and the photo maker's two pictures and rows: 0 differences. The item lists and the tab definitions are the same. The 05f case (the
maker's Tops tab, flag off) is the same screenshot outside the walking figure (an animation frame; its composed rows are the same). The
inspector's runN against HEAD: the composed player sheets for 11 looks, the lists and the requests are the same, no page errors; the HUD
face hashes swap between runs (the random blink, as the inspector found).

## Checked

- The gate on the shared tree with ae7a5afb (Dec 13): smoke off, on and on a phone `state [32,true,true] ERR []`; test_hd 12, test_pl2 44,
  test_ramp2 22, test_hats2 113, test_tile2 23, test_outfit2 9, test_face2x 6, test_hud2 50, test_wardui2 26, test_pl2fix 31: ALL PASS;
  hd_index 0 errors.
- Pictures (`judge/v2_ui/`, gitignored): the maker on both bodies (`01`, `02`), Tops with the crop top, the low-cut top and its neckline row,
  the cleavage chosen, the male body without the row (`03`-`06`), Bottoms with the mini skirt and the short shorts on both bodies (`07`-`09`),
  Headwear (`10`, `11`), Face, Makeup, Hair's dyes and beards, Eyewear, Accessories, Jewellery, Outerwear, Shoes (`12`-`16d`), the figure
  in every facing walking and standing on both bodies and its tool swings (`17`, `18`), the saved outfits (`19`), the photo maker (`20`),
  the world after Drive and the wardrobe (`21`, `22`), and a 390x844 phone at DPR 3 (`23`-`25`).

## Follow-up 2: done, the dead hybrid compose (Dec 13, e66110b2)

With ?hd=1 and v2's data in, wardrobe378's 2x hybrid (`wdHD`) is no longer built: not at the title, not in New game, not at a look
change, not for friends. `src/pl2.js`, after `pl2Me`: `wdHD` returns at once while v2's data is in (`pl2Data()`, pl2D's test without
`HD.k`, since the hybrid was kept out of sight at any `HD.k`), and anything it made before the index was read is let go once it is.
Without v2's data (an index without pl2) it is built and drawn as before; without ?hd=1 nothing of this runs (both parts check `HD.on`).

- **Memory.** The hybrid held 12.2 MB for you and 12.2 MB for each friend on screen (48.9 MB with three friends), and fetched and decoded
  the look's legacy 2x layer sheets at every change (2 for the default look). Now 0 and none. test_peers2x's peak of decoded sheets: 65.6 MB
  before, 42 MB after.
- **Time.** Each compose was one long task. Measured on 3a275fe9 (before) and on this (after), interleaved, both on 3a275fe9's spr/hd (390x844 phone, DPR 3, the
  CPU slowed 4x, 3 runs each; `fu2/js/timing.js`, scratchpad):

  | Phone, CPU 4x | before | after |
  |---|---|---|
  | The hybrid's compose at the title, as the index arrives | 0.26-0.28 s at full speed (1.2-1.5 s slowed 4x) | none |
  | Its compose in New game's startup | 0.94-0.98 s on entering the world (title settled 12 s); New game clicked at once, 1.04-1.27 s, about 3 s after the click while the maker fills Hair (3 runs in 4) or on entering the world | none |
  | Its compose at every look change | 0.85-1.09 s | none |
  | New game, title settled 12 s: long tasks from the click through the maker into the world (35 s) | 137, 24.4 s in all, longest 3.3 s | 146, 24.3 s, longest 3.3 s |
  | the maker's first Hair open (vis / all), title settled 12 s | 317 ms / 751 ms (runs 316-362 / 508-979) | 351 ms / 962 ms (runs 287-390 / 468-1039) |
  | New game clicked at once: the longest task while the maker opens (the hybrid's compose, where it was recorded) | 1.36-1.58 s | 0.30-0.41 s |
  | the maker's first Hair open (vis / all), New game clicked at once | 2.51 s / 4.30 s | 2.11 s / 3.64 s |

  The total of New game's long tasks doesn't fall: slowed 4x, the world's generation in idle time fills the window either way and takes
  the second back. With the title settled the hybrid never ran during Hair's first open (the title had composed that look), so those
  numbers are the same within the runs' spread (another worker's jobs shared the 4 CPUs). The hybrid's task measured 1-1.5 s here, not
  the 1.8 s of the earlier run.
- **Tests.** test_hd, test_face2x and test_peers2x now check what the game draws, v2:
  - test_hd: the move group composed for the look and body from every layer's v2 sheet; a v2 frame laid in pixel for pixel over the 1x
    frame's box; a pose v2 has no clip for (today's thrust) is today's 1x art, whole; the skin colour reaching the v2 sheet; the phone drawing
    from v2. New: **no hybrid is ever built** with v2's data in, from the title through New game and after a change of hair and body
    (`wdHDBuild` counted from the title on, its files, its sheets, its lazy tool builds and fists; the look would use it, `wdHDPlan` > 0).
  - test_face2x: every layer from its body's own v2 sheet in every group, the bodies' sheets differing; a tool swing posed with the body's
    own tool group and tool sheet (`pl2PlayerPose`), every tool; brows and lipstick on the v2 face over every group's composed sheet (442
    frames); the split and streak dyes beside the face's middle on v2 hair; the v2 fear face (`fearSprFaceV2`) at its tiers.
  - test_peers2x: three friends composed from v2 with their own bodies and no hybrid; only their move group at first; drawn from their own
    sheet; a friend's first hoe: their v2 idle at once, then the hoe from their hoe group and the hoe's sheet for their body; let go.
  - Each was run against two broken builds (the body always male; the face items 6 px low and a friend's idle stand-in removed): the checks
    on what was broken failed, the others passed. test_hd's new check fails on 3a275fe9 (2 builds at New game, 3 after the look change).
  - What v2 doesn't draw that the hybrid's checks covered is printed each run as NOTE lines, not counted (below, Left).
- **Without ?hd=1.** runN and runN2 against 3a275fe9's build, both without the flag, plus runN2's 24 samples on runN's two looks whose HUD
  faces differed in 6 (the blink): the composed player sheets of 11 looks, the lists, the tabs, the requests and the errors: 0 differences.
- **Gate**, run twice. On 3a275fe9's tree and this (its spr/hd): smoke off, on and on the phone `state [32,true,true] ERR []`; test_hd 13,
  test_pl2 44, test_ramp2 22, test_hats2 113, test_tile2 23, test_outfit2 9, test_face2x 6, test_hud2 50, test_wardui2 26, test_pl2fix 31,
  test_peers2x 6: ALL PASS; hd_index 0 errors. Then on the committed tree, with the hair batch 4 that landed meanwhile
  (8c0be637): the same, except test_pl2fix 30 of 31. Its B1 check expects the undercut to stand in with the short cut's v2 sheets, and batch
  4 gave the undercut its own (`"own":"real"`), so that check wants updating for batch 4. It isn't this change.

## Left

- **v2 gaps the hybrid's checks covered** (follow-up 2 found them; test_face2x prints them as NOTE lines each run): the "Coloured fringe"
  dye changes no pixel of v2 hair (wardrobe378's `wdDye` places it from the 1x anchor, which v2's rows don't have, so it falls back to fixed
  places above the v2 fringe); the lipstick isn't painted side on (face378's `put` keeps v2 face pixels on the body, by design: the 1x
  profile's mouth would land in the air); on the axe's and the pick's wind-up facing you (frames 2-3) the hands pass over the mouth and the
  lipstick lands on them (4 frames of 8); the v2 fear face's tier 1 shows nothing on the male body (it only lifts brows, and its rule skips a
  brow with more marks than the eye is wide plus 8: the male's v2 brows are thicker), so he shows fear from tier 2 facing you, tier 3 side on.

- **The first open of a tab** is drawing only once it has been read ahead (above). Read-ahead needs idle time: a tab clicked within a
  second or two of the maker opening (other than Hair and Tops, read at the title) can still be composing; a wardrobe opened from the
  world starts cold on its first tab (its sheets were let go when the maker closed) unless the look is unchanged (the kept thumbnails).
  Tops and hats can't share a prefix (every item brings its own first colours, and every colour is in the key).
- **The cleavage option on the male body** draws nothing (the art), so its row is hidden there. A male body wearing `lowcut_cl` (chosen
  on the female body, then switched) shows no tile marked in the Tops grid, as the female body's Tops grid never does (the option is
  out of the grid by clothes2.js's design); the Low-cut top tile puts on the plain one.
