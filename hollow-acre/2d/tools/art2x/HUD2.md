# The HUD portrait v2 (P1i, the last part of the player)

The small face of the player beside the clock, top left, over the fear bar. Installed behind `?hd=1` in `src/hudface2.js` (the
build's LATE369 list, after hats2.js). Without the flag the module returns at once and today's face is drawn (fear378.js).

## Today's face (fear378.js), what it replaces

- A 19x16 canvas in `#clock`, shown at 57x48 css px (3x), the fear bar under it; the HUD's zoom (`--u`) scales the box.
- Cut from wardrobe378's 1x frame `wdFrame(S.look.w,'',10,0)` (idle facing S) around the 1x face anchor, so with `?hd=1` it showed
  today's 1x face beside the v2 player.
- Its expressions: five fear tiers (calm, uneasy, scared, terrified, breaking: `fearPaint`), a random blink, uneasy's glance to one
  side, the tear running at tier 4, sweat at tier 3, a 1 px shake. No hurt or sleepy face. The HUD is never dimmed at night.

## How the v2 portrait is made

- **The same layers as the sprite.** `pl2Compose` is wrapped: when the local look's move group is composed, `h2fBuild` composes the
  idle row facing S once more with pl2Compose's own options, in two passes: UNDER (the layers up to the body, then the face items
  by `WD.facePass` on the v2 anchors) and OVER (every layer after the body: beard, hair, glasses, hat, accessories). Under + over is
  the world's composed frame pixel for pixel (test_hud2: 14 looks and bodies, 0 px). Every hairstyle, beard, hat, pair of glasses,
  accessory, dye, skin tone, eye colour and face item comes through, on both bodies.
- **Framing** (approved, s0): the whole head at the art's own size, one v2 pixel per css pixel, 57x48 art px in today's 57x48 box,
  so it is exact at device pixel ratio 1, 2 and 3. The face's axis in the middle (pl2.json's eye point), 8 rows under the mouth at
  the bottom (the chin and the neck), so the tallest crowns clear the top (the afro loses one row). Backdrop `#3a2a1e` with a 1 px
  `#24180f` inset edge top and left (approved, s0).
- **The fear faces** are hand-placed grids per body, `H2F_ART` (a JSON block between `/*ART>*/` and `/*<ART*/`, so the scratchpad
  previewer can read it), in idle S frame 0's pixels. `brow` and `eye` are drawn for the screen's left eye and mirrored (x' = 95 - x;
  the right eye takes the second eye colour); `t1l` and `t1r` look to each side; `mouth` is not mirrored. Letters: `.` keep, `s` the
  bare skin under the face (the base's own skin step there, else the nearest below, else above), `c d q` the skin's base, shadow and
  deep steps, `B` the brow, `F` the lash, `W K` the white and its shade, `G` the glint, `P D J I L` pupil and iris, `T t` a tear, `R`
  the lip (read from the neutral mouth, so lipstick follows), `M` the open mouth (pushed 40 lum under the skin), `E e` the teeth.
  Colours are the look's own: the base's keys mapped as the composer maps them (`wdMaps2`).
- The grids paint on the UNDER pass, so whatever the look wears over the face lies over the expression, as on the sprite, with one
  exception (r2 ruling): where a fringe or brim lies over a tier's brows, the brows are drawn over it in the hair's outline colour, so
  each tier moves the brows 2-4 px that no hair hides (on near-black hair the outline does not show; the eyes and mouth carry it).
- The tiers: calm is the sprite's own face. Uneasy: inner brows up 2, the irises a px to one side, the mouth slanting down to that
  side. Scared: brows up 2-3, the lash up a row with white over the iris, a clenched grimace (5 px of teeth, the corners dropping 2
  px). Terrified: brows up 3-5, the lash up 2, small irises in white all round, the mouth open over the teeth, a sweat drop, pallor
  22%. Breaking: brows' inner ends up 3 and outer ends down 1, the lids tilted, tears, the mouth open with the corners down, pallor
  32%. Pallor keeps the skin's hue (`h2fPaleC`: saturation x 1-1.1k, the value lifted less the darker the skin), on the over pass's
  own skin too (the hair's shadow on the brow). The blink is the idle's own shut eyes (frame 3), a squeezed wince with a crease
  under the eye from scared on (`b2`-`b4`). The shake is 2 art px.
- A look the world still draws from today's path (a hairstyle, beard or hat with no v2 sheet, scale 1) keeps today's face; the
  canvas goes back to 19x16 and returns to 57x48 with a v2 look.

## Checks

- `node tools/art2x/test_hud2.js <url> [dir]`: flag off leaves today's 19x16 face; for 7 looks on both bodies the calm face is the
  world sprite's own frame (0 px), the five tiers each differ from every other by 40+ px at 1x (the closest pair 48), no tier
  changes the over pass where it covers the frame whole (but its brows), the glance, blink and wince show; the today's-path fallback
  and the way back; terrified at night in play; no page errors.
- Judge folders: `judge/pl2_p1i_hud_s0` (the style sample, blind 6.5, the style approved), `judge/pl2_p1i_hud_r2` (the polish).
- Notes from the critic on the sprite art, not the portrait's (s0): the default male and female look alike at 1x; the afro's shine
  is one blob. The shaved-brows item (`brows: none`) leaves marks on the v2 sprite's calm face (a face-item follow-up); the tiers
  draw no brows for it.
