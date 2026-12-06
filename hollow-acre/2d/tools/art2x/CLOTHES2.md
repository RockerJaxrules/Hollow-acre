# P1 clothes and accessories on player sheet v2 (CLOTHES2: pipeline notes, until merged into PIPELINE.md §10)

Status, Dec 6 (late): the STYLE SAMPLE (s0) is built and sent to the critic: `clothes2.py`, the judge folder
judge/pl2_p1g_clothes_s0/ (local). Its layers are staged in judge/_c2run/layers (local), NOT installed in spr/hd until the sample
is approved. All 140 checks pass (judge/pl2_p1g_clothes_s0/check.txt). The plan and survey below still hold; "The style sample
(s0)" at the end records what was built and decided.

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

## The style sample (s0): what was built (Dec 6)

**The script.** `python3 clothes2.py run [garments|all] [hats]` (4 processes, about 15 minutes for the sample), then
`python3 clothes2.py report` (check.txt into the judge folder), `sheets`, `layers` (the staged sheets). The run caches the base
frames and each garment's layers in judge/_c2run/cache.

**Garments as rig parts.** Each garment is the base outfit with its own slot material (`MATS`: key set (b), the slot's six v2
steps) and a `dress(F)` step that edits the figure's parts after style2x's `front()`/`side()` has built them: re-materials a
region (`remat`), adds pattern lines (`addpat`), or adds parts with their own depth (the hood 29 behind the neck from the front and
41.5 on the back, the skirt 41, the scarf 44-45.5). style2x and pl2x are not edited; this process only extends `S.OUTFITS`,
`S.OUTLINE_COLS` and `S.BODY_OCC` (the arm check counts the skirt, hood and scarf as body, like the torso).

**The layer.** B (the frame with the garment on) against A (the base as the game's sheet has it: the move frame, or a tool clip's
body layer with the tool split off by `pl2x.tool_layers`), keeping B's pixels that differ and are in the garment's or the skin's
keys. Two things a layer cannot do, and how they are handled:
- It cannot take a pixel away. `style2x.bolden` doubles the base's dark edge into the empty pixel beside it; where a garment moves
  the silhouette, that base pixel stays. Under a skirt it was the base shorts' dark edge (1-2 px in 23 frames: the no-underwear check
  caught it). `extract` now paints such a pixel with the outline it touches in B (or that ramp's outline step).
- It cannot shade the base's greys: those pixels are left to the base (they lie under any top or bottom; cloth-fit counts them
  apart).

**One waistline.** The top layer is drawn over the bottom layer (WD_Z), so every bottom covers the torso from `WAIST` (94.6, the
crop's midriff end) down, rigid with the hips (no follow-through lag at the waist: the lag left a band of undershirt on hit frames
when a tucked top met a bottom), and a top that bares the midriff stops its skin there.

**The pieces.** Hoodie (long sleeves, ribbed cuffs and hem, kangaroo pocket, drawstrings in the trim slot top2, the hood down: a roll
behind the neck from the front, a pouch on the back, a roll at the nape side on). Crop top (round 1's scoop and ribbed hem; cap
sleeve 0.24: round 1's 0.18 left one pixel of the far hand unoutlined on the strike). Low-cut top (a crop-kind top tucked at the
waist, cap sleeves, a deep scoop with a narrow trim that stops short of its lowest point; an empire fold on the female body). The
cleavage option is `lowcut_cl`: ONE 1 px line, 4 px long, the skin's shadow step, from the scoop's last skin row up, female body
only (the male body is unchanged by it), and left out where the arms or their cast shadow cross the chest (on the spellcast an arm took
the stamp, and in its shadow the line showed as a lighter streak). Mini skirt (front: straight from the hips to 0.8 px past the thighs; side on: the hips and
thighs as drawn plus the cloth spanning between the thighs in a stride, two folds; the legs under it skin to the hips, so a lifted
thigh shows thigh and nothing else). Short shorts (inseam 4.6 px down the thigh from the hip joint, against the base's 5.9: turned-up
cuffs, a fly, belt loops). Scarf (a two-turn wrap knotted on the wearer's left; the front tail down the chest's side, the back tail
on the back; both hang between the body's line and straight down and trail a frame, up to 2 px, streaming 1-2 px back on the walk
and run). Cowboy hat (drawn like the hair: once per body, facing and pitch on the bald head, pasted on the head's whole-pixel
offset, cut only by parts in front; side on its brim reaches 4.8 px past the brow, inside the axe's lead path; front and back it is
60 px across (`HAT_R` 30), so the rod raised beside the head on the back-cast crosses its tips (at 24-29 a tip ended 1 px from
the rod: a near miss); the hair above the brim, round the head and crown, marked #ff00ff). Stand-in shoes (the rig's shoe in the shoes and shoes2 slots) only so the looks
read dressed; not judged.

**First picks** (`DEF`, each item's wardrobe `def`): navy hoodie with cream cords, green crop top, wine low-cut top, near-black
plum mini skirt, navy short shorts, oxblood scarf with cream stripes, black cowboy hat with an oxblood band. Each clears the skin
by 0.08+ on the night plate; lighter or mid colours fell under it (shading pulls a cloth's median down toward the skin's shadows).

**A last clean pass.** `clean` gives a garment fill pixel the frame changed and left with no same-colour neighbour its
neighbours' colour (a cord or stripe pixel between two forearms, a cloth sliver between outlines), as the renderer does before its
stamps; the layer is cut from the cleaned frame.

**Decisions to know.**
- *Not installed.* The sample's layers stay staged until the critic approves the look; then the wardrobe entries (the crop top,
  the low-cut top with its option, the mini skirt, the short shorts) and the install come together.
- *No hide list needed.* The hat is drawn in every frame of every clip: it clears every tool frame (tool-meets-hat). pl2.js's
  per-clip hide lists are left for the first item that needs one.
- *DONE in round 2: the tool split by depth.* `pl2x.tool_layers` now sends a tool pixel whose part is deeper than the torso to
  the BACK part wherever no body lies under it, in every facing. `python3 toolsplit2.py check|install` proves the bare composite
  (back part, body layer, front part) is pixel-identical to the old sheets' for every tool clip, frame, facing, body and weapon
  (0 px; 950-1,820 px per sheet moved to the back part: the strike's four weapons, the can) before writing the pl2_tool_* sheets
  and pl2.json's tool points (their `depth` reads 'both' or 'back' where a part moved). The old note follows.
- *Far-side tools and the shared tool sheets (for the tools' owner).* `pl2x.tool_layers` puts every tool pixel that shows facing
  S, W and E in the FRONT part, including a tool the rig draws behind the body (the strike's club and the can facing W, depth 15.5).
  For the bare base that is invisible, but anything a layer adds past the body's silhouette there gets the tool drawn over it in the
  game, though the rig puts the tool behind it (the hood, the scarf's tails and the skirt did, 1-7 px; the tool-depth check caught
  each). The sample keeps its garments inside the silhouette on those paths. The lasting fix is in the split: tool pixels whose part
  is deeper than the torso go to the BACK part (and facing N, a tool the rig draws over the body to the front part). Long hair and
  back items in the rollout will meet the same thing.
- *Neck items under the hair facing N* (the composer's `underHairN` flag): the nape's hair falls over the scarf's wrap.
- *Plain colours only.* The sample draws the top in `top_phase0`; patterns (the phase keys or the tile mapping) come with the rollout.
- *Night.* On the night plate (sheets2x.night, moonlight only) the default skin and hair are about 0.16 apart, so no third value can
  sit 0.08 from both. The check asks 0.08 against the skin over the whole figure, and 0.08 at every place a piece touches the skin or
  the hair (its pixels within 3 px of the other's against the other's within 3 px of it); the gap to the hair over the whole figure
  is reported. First-pick colours (`DEF`) were chosen by value to pass it.

**The checks** (`report`; each with a planted-fault self-test): base-match, cloth-fit, cloth-drift, speckle, turned, no-clip
(style2x's arm check with the garment on), tool-depth (the shared tool sheets stacked with base + layer against the rig's whole
frame), tool-meets-cloth, no-underwear (each bottom; every top over every bottom), cleavage-line, night, and for hats hat-drift,
hat-fit, hat-in-frame, tool-meets-hat, turned, hat-shown.
