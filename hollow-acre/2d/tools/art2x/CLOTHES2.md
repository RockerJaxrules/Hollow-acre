# P1 clothes and accessories on player sheet v2 (CLOTHES2: pipeline notes, until merged into PIPELINE.md §10)

Status, Dec 6: the plan and the survey only. No art and no scripts yet. The world artist reached this job at the end of a long
session, so a fresh session starts it from these notes.

## The job (from the coordinator, Dec 6)

**Scope.**
- Every outfit, pattern, hat, pair of glasses and accessory the maker offers:
  - src/custom.js `LOOK_OPTS`: 14 one-piece outfits, 4 patterns, 9 hats, 4 glasses, 8 accessories;
  - the v2 split in src/wardrobe_body378.js:
    - base;
    - 16 tops: tee longtee shirt sweater turtleneck hoodie tank polo dress blouse raglan western uniform nightgown robe pinafore;
    - 13 outers: jacket cardigan longcoat vest openshirt overalls barncoat puffer trench apron peacoat shawl raincoat;
    - 6 bottoms: trousers skirt worktrousers shorts longskirt pleated;
    - 4 shoes: shoes wellies sneakers ridingboots;
  - src/wardrobe_art378.js: 20 more hats and 8 more glasses;
  - src/wardrobe_acc378.js: hoops, flowercrown, antlers, plaguemask, porcelain, clothmask, satchel, backpack;
  - the gloves, cuff and socks recolours.
- PLUS the owner's new items (OWNER_QUEUE 2026-12-04 #4): crop tops, a low-cut top with a cleavage option, a very short mini
  skirt, short shorts and normal shorts, on both bodies.
- Every facing (S W N E), every clip and frame of the body (PIPELINE §10.6), and key set (b) v2 ramps, so the dyes work.
- Beards stay with the hair worker.

**The owner's complaints are the checks** (OWNER_QUEUE 2026-12-04 #3):
- Every item turned right in all four facings (STANDARD §7).
- No drift or flicker frame to frame: 0 px, as the hair's drift check.
- Every garment read on the night plate. In round 1 the crop top read as skin at night, and hair and shirt merged at night.
- Garments move with the joints, sleeves and hems follow the physics, and nothing clips in any tool swing (STANDARD §8).

**Hard rules** (STANDARD §2b):
- The cleavage option is one gentle 1 px line, about 4 px long, in the skin's mid step. Never a hard dark Y.
- The mini skirt and the shorts are ordinary mini lengths, and no underwear shows in any frame (sit and the swings
  included).
- Never on a child.
- Nothing copied from outside art.

**Process.**
1. A STYLE SAMPLE comes first, judged blind, at judge/pl2_p1g_clothes_s0/. It shows both bodies, all facings, the full move
   and the tool clips, in these items:
   - a shirt or a hoodie;
   - the crop top;
   - the low-cut top, with the option on and off;
   - the mini skirt;
   - the short shorts;
   - the cowboy or straw hat (it must clear the axe's wind-up);
   - the scarf.
2. Then batches, locked at 6+ or after about 2 rounds or a plateau.

## What the survey found

- **The garments must come from the body generator, not be painted over its frames.**
  - The v2 body (`style2x.py`, built by `pl2x.py`) is a rig renderer. Each frame is a list of parts (mask, material, normals,
    depth), with the outfit chosen by an `OUTFITS` dict:
    - `top` material, `kind` (tee, shirt, crop);
    - `hem` height, `sleeve` length;
    - `bottom` material, `bot` (long, short);
    - shoes, belt and bust weight.
  - So a garment drawn as parts of the figure moves with the joints, the bend, the lean and the follow-through lag
    (`F.lag`, which the hem already uses) in every clip and facing, and is depth-sorted against the arms and hands.
- **The base body wears a grey undershirt and shorts** (`base_f`, `base_m` in `pl2x.setup`: materials `undl` and `undl2`,
  sleeve .36, short legs). A layer goes OVER it with no masks. So a garment that bares more than the base must paint that
  skin itself:
  - the crop top's midriff;
  - the short shorts' and the mini skirt's thighs;
  - the low-cut neckline;
  - the crop top's shorter sleeves.
  Otherwise the grey shows, and under a skirt it reads as underwear.
- **The plan for a layer.**
  - Render each frame with the garment on, and keep the pixels that differ from the base frame AND are in the garment's own
    slot keys or the skin slots' keys (skin, hand, wrist, knee, shin, ankle, with their outlines).
  - That brings the bared skin and the garment, and leaves out what lies in front (an arm over the torso is the same as
    the base's, so it stays a hole and the base shows).
  - It also drops the shading the garment throws onto the base's own greys.
  - Check every layer by composing base + layer against the full render: 0 px apart where nothing else covers.
- **The new kinds to add** (as parts and rules in a new `clothes2.py` that wraps style2x's `front()` and `side()`; do not edit
  the locked body code):
  - the low-cut neckline, a deeper scoop, with the cleavage line as a stamp, option on or off;
  - a skirt part: a flared trapezoid from the waist past the hips. Its hem swings with the legs and lags a frame (`F.lag`).
    It covers the thighs in every frame, sit and the swings included, with skin, never grey, under any lift;
  - a shorter `bot`, for the short shorts and the normal shorts;
  - a hood for the hoodie;
  - the scarf: a neck wrap with tails that trail a frame on the walk, run and swings.
- **Hats and head accessories** should be drawn the way the hair is (`hair2v.py`):
  - drawn once per body, facing, head pitch and lag, and pasted on the head's whole-pixel offset, so they cannot drift;
  - cut only where a higher-depth part is in front (a hand at the face);
  - put through the `tool-meets-hair` test (cross or hide, never a kiss), so the brim clears the axe's wind-up, which raises
    the axe head over the middle of the head.
  - The hair under a hat: today's new hats mark their cut in `#ff00ff` (PIPELINE §5). The v2 composer needs the same.
- **Engine work** (behind `?hd=1`, with smoke, test_hd and test_pl2 passing):
  - `src/pl2.js` does not read per-clip hide lists yet. PIPELINE §10.6 specifies `hide: {clip: "all" | [frames]}` in
    `index.json`.
  - The new items (crop top, low-cut top with its option, mini skirt, short shorts, shorts) go into the wardrobe and the
    maker.
- **Colours.**
  - Key set (b): each slot in its six v2 steps of the default colour (`hd_index.ramp2`, `kind2`).
  - The slots: top (`top_phase0-7` for the patterns), `pants` (bottom), `extra` (outer), `shoes`, `hatColor`/`hat2`,
    `acc`/`acc2` (neck and head), `metal`, `frame`/`lens` (glasses), `gem`.
  - `python3 hd_index.py --ramps` lists them.
- **Order** (`WD_Z`): socks 18, shoes 20, bottom 30, top 40, waist 45, outer 50, back 55, neck 70, glasses 75, hat 80,
  headacc 85.
- **Install sheets into spr/hd only when they pass** (the hair worker's index rebuild must never pick up work in progress).
  Rebuild hd_index right before each commit.

## The checks to build (each runs on both bodies, every clip, every facing)

- `cloth-drift`: each frame's layer against its clip's first frame at the same pose part. Planted parts move 0 px.
  `cloth-drift-can-fail` is a planted 1 px shift that must measure.
- `cloth-fit`: base + layer against the full render, 0 px where nothing covers.
- `no-underwear`: no `undl2` (the base shorts) pixel shows under a skirt or past a hem in any frame, sit and the swings
  included.
- `cleavage-line`: the option adds at most a 1 px line of 3-5 px, in the skin's mid step, and no dark Y.
- `night`: every garment against the skin and the hair on the night plate, with a luma gap of 0.08 or more (round 1's
  crop top read as skin).
- `tool-meets-hat`: as `tool-meets-hair`.
- `in-frame`: nothing past the frame's sides.
