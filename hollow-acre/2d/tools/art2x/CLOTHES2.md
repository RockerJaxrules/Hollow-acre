# P1 clothes and accessories on player sheet v2 (CLOTHES2: pipeline notes, until merged into PIPELINE.md §10)

## CLOTHES SUMMARY (Dec 12): every clothing batch DONE, everything behind ?hd=1, today's game unchanged without it

| Batch | What | Status |
|---|---|---|
| s0/s1 style sample | hoodie, crop top, low-cut top (+ cleavage option), mini skirt, short shorts, shorts, scarf | approved 6.0, installed (the cowboy hat went to the hats artist) |
| 1 shoes | shoes, sneakers, wellies, riding boots | LOCKED, installed (tall boots drawn over the bottoms) |
| 2 everyday tops | shirt, tee, long tee, sweater, turtleneck, tank, polo, raglan, blouse, western, uniform | LOCKED, installed |
| 3 bottoms and socks | trousers, work trousers, skirt, pleated, long skirt; ankle, crew and knee socks | LOCKED, installed |
| 4 one-pieces and outers | dress, nightgown, robe, pinafore; jacket, cardigan, long coat, vest, open shirt, overalls, barn coat, puffer, trench, apron, peacoat, shawl, raincoat | LOCKED, installed |
| 5 hats | all 29 | HANDED OFF to the hats artist (hats2.py, src/hats2.js, HATS2.md) |
| 6 glasses and accessories | the 4 + 8 glasses, the 8 accessories, the 8 wardrobe_acc pieces, gloves and cuff | LOCKED, installed |
| 7 patterns | plaid 6.5, stripes 6.5 (round 3), dots 6 (round 4, with the lock polish) | LOCKED, SHIPPED with ?hd=1 (`SHIP3` in src/clothes2.js); other tiles keep round 2's per-part tile (?pat2=1 shows round 3's rule on them) |
| 8 today's 14 one-piece outfits | split into v2 parts on load (`WARDROBE_OUTFIT_MAP`) | done, test_outfit2 |

**Final polish list** (one eye pass at the end; details in "The rollout batches" and "The final polish list" below): the raglan's nape lit edge
62% (line 60%); the long tee's night gap 0.082 and the blouse collar's band 0.082; the brick sweater's back view, 185 skin px against 200; the
mini skirt's and the open shirt's night gaps 0.082; the HAIR note (long hair's ends on the shirt's back 0.012-0.071 by moonlight, the plain shirt
as well: a hair-side fix); the pale and cream plain and dotted shirts 0.001-0.022 from the palest skin by moonlight (§11.9); long hair on the plaid
back at 0.012.

**Known accepted leftovers:** boot-gap fails on one held frame (wellies, her hoe N5, 3 px under the short shorts and shorts; approved as is). The
patterns: only the default shirt red takes the dark navy Auto plaid colour (every other dye keeps Auto, two steps down); the dotted trousers'
leg columns fit standing but mostly not on the front-on walk (steady per clip, plain while walking); a short sleeve carries one dot side on, and
the run side on two; the round 3 rule is not shipped for the 19 other tiles (pinstripe, tartan, the art tiles); the dots' trouser colour is the
cream a step down.

Status, Dec 12 (latest): batch 7 LOCKED and SHIPPED (plaid and stripes approved in round 3, the dots locked at 6 in round 4 and shipped with the
lock polish); every clothing batch done.
Earlier, Dec 7: round 2 (s1) is built: judge/pl2_p1g_clothes_s1/ (local), 141 checks, all PASS; see "Round 2 (s1)" at the end.
Earlier, Dec 6 (late): the STYLE SAMPLE (s0) was built and sent to the critic: `clothes2.py`, the judge folder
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

## Round 2 (s1): the critic's 5.5 and what changed (Dec 6-7)

Approved in round 1: the crop top, the low-cut top (option off and on), the short shorts, and modesty everywhere. Round 2's
items, in the coordinator's order, and what was done (judge folder judge/pl2_p1g_clothes_s1/, local):

1. **The tool split** (committed 91980c6b, see above): a tool the rig draws behind the torso goes to the BACK part wherever no
   body lies under it. `toolsplit2.py` proves the locked tools unchanged (the stacked composite 0 px from today's, every clip,
   frame, facing and body) before it installs. From here a garment may have shapes past the body's outline.
2. **Mini skirt.** Side on it read as shorts (its hem followed each thigh in). Now `skirt_drape`: each row reaches back as far as
   any row above it, so the back hangs straight down from the seat and stands 2 px off the thigh at the hem (SKIRT_DROP), the
   front 1 px past the front thigh (SKIRT_FLARE_FRONT), the back half of the hem a row longer (it hangs over the seat), and the rows
   between the thighs fill, so the hem is one line across both legs. `lit_hem`: one lit row along the hem's whole width (front and
   side), so the hanging arm doesn't split it into two lumps; `hem_shadow`: the skin under the hem a step darker. What the drape
   adds yields to any tool there, grown 1 px (the can held at the far hip lies over the far leg, so the split stacks it over the
   layer though the rig draws the skirt over it: 3 px apart at W4 otherwise). Side on the scarf's tails do the same past the body.
3. **Cowboy hat.** It read gaucho from the front and bowler side on. Now the brim is drawn as seen a little from above: its top
   surface an ellipse (a lens side on), lit, its near edge (the thickness) a step darker, the crown hiding its far half; facing S
   and N the sides curl up and the front dips over the brows (the lowest edge still above them); side on only the back flips up a
   touch and the front dips a touch (both ends hooking up read as a bowler). The crown is a cattleman's: tapering sides, two humps
   either side of the crease's dent, front pinches; from behind a shallower dent (the deep one near-missed the pick's head at
   the back wind-up). The brim is bound: a ribbon along its under edge in the hat's second colour (`bound`; all round, the thin brim read as a pale one), lit, cream by
   default, the lit edge that parts the brim from the hair under it at night (the dark brown's own light step sat on the hair's
   values). Side on the brim is 48 px long against the front's 64 (HAT_R 32: at 30 its curled tip near-missed the rod's back-cast at N2 by
   1 px; at 32 it crosses it): its front reach stops 2 px short of the axe's and
   the pick's haft at the wind-up side on (at 57 px the brim's front ran into the haft, 32 px within 2 px, and reached the
   frame's edge on the reach). At the back wind-up (N) the axe's head stands 10 rows clear above the crown's humps, the part
   behind the hat a crossing. First pick a dark brown (#3a2416) with a cream binding (the band the felt's deep step); mid browns fell under 0.08 from
   the skin on the night plate.
4. **Hoodie.** The cords are drawn on the bust too (on her the bust is drawn over the torso and hid them) and side on one cord
   hangs from the neckline down the chest's front. Side on the hood is a full lump bunched behind the neck, standing about 5 px
   past the back's outline; it yields to the far arm raised behind the back (the strike's wind-up: hidden part way, the arm
   check read its hand as cut off) and to a tool the game stacks over the layer (`front_tools`). The hood's opening has a cream lining (`top2`) and the hood's top edge a lit row (`lit_top`): facing
   S along the roll's inner edge, facing N across the pouch's opening, side on at the nape.
5. **Scarf.** On him it read as a necktie. Now a wider wrap (past the neck onto the collarbones), the knot well off to the
   wearer's left by the collarbone's end, the knot's two ends short (6 and 3.6 px) and splayed a little; a stripe in the trim
   colour along the wrap's top edge (`wrap_mat`, the night edge against the hair). Side on the tails hang free past the outline,
   straight down the screen by their own weight (so on the bent-over hit they hang off the chest, STANDARD 8.5), and on the run
   each tail's end stays where its root was a frame before (RUN_LAG 3 px) and streams 2 px back.
6. **Night rule** (the coordinator's ruling): where a piece meets the hair, the contact passes 0.08 apart OR with a lit edge
   along it: a rim, a lining or a lit top plane, 1 px or more, 0.08+ from both the hair there and the piece over the figure, along
   60% or more of the contact (LIT_SHARE). A contact is 6 px or more on each side (a hood's 2 px corner 3 px from the hair
   across the neck read as one). The skin keeps its 0.08 gap over the whole figure. Can-fail: the hoodie and its lining
   both dyed the hair's colour.
7. **Small fixes.** First picks moved to mid values that still pass the night plate: the skirt a dark plum (#3e1c34), the shorts
   olive (#363c22, away from navy and the base's grey undershorts), the hat brown. The low-cut top has more folds (§10b): drape
   folds from under the bust (under the arms on him) to the waist with a lit ridge, three short tuck folds at the waist, a fold
   and a lit one side on, two back folds facing N (on the chest's own place, so they move with the torso: placed on the hips,
   the walk's sway redrew them 1 px). The cleavage line and its check name STANDARD 10b's "skin's mid step": today's
   skin ramp's mid key (`hd_index.ramp()[2]`) is the step the game's `wdKeys2` maps onto the v2 ramp's step 2, so the line is
   drawn and checked in that key (`SKIN_MID`); STANDARD 2's older wording ("shadow step") names the same key.

**Lesson for the rollout** (for LESSONS.md once its other hunks are committed): mid-value first picks show their folds, but on
the night plate a mid value sits right on the skin's value (the moonlight darkens warm skin to about cloth's mid); pick each
first colour by testing it on the night plate (`nightpick`: the night check with a candidate), not by eye. With the tool split
in, a garment may stand past the body's outline; what it adds must still yield to a tool the rig draws in front of the torso.

## Installed behind ?hd=1 (Dec 11, after round 2's 6.0: the style approved for the rollout)

- **Sheets** (spr/hd, indexed by hd_index): `pl2_top_hoodie`, `pl2_top_crop`, `pl2_top_lowcut`, `pl2_top_lowcut_cl`,
  `pl2_bottom_miniskirt`, `pl2_bottom_shortshorts`, `pl2_bottom_shorts` (the normal-length shorts: the short shorts' cut with
  `SHORTS_INSEAM` 7.4, four fifths down the 9.4 px thigh), `pl2_acc_scarf`; each body, every group. `clothes2.py layers` stages
  them in judge/_c2run/layers; they were copied in only after the checks passed (judge/pl2_p1g_install/check.txt, 141 PASS).
  The cowboy hat is not installed (5.5, see the hat rule).
- **Engine** (`src/clothes2.js`, in build_release.py's LATE369 after pl2.js; it returns at once without ?hd=1):
  - the new wardrobe items, pushed onto `WARDROBE_ART` (so `wdArt` keeps them): `crop`, `lowcut`, `lowcut_cl` (tops),
    `miniskirt`, `shortshorts` (bottoms), with the first picks as their `def`; the normal shorts' `def` becomes `#30364a`
    (their old two-tone default fell under the night gap);
  - today's path has no art of the new items, so each new layer name points at the nearest of today's sheets (every body and
    tool): the tank top for the crop and the low-cut tops, the skirt for the mini, the shorts for the short shorts. It draws only
    while the v2 sheets load or where a look can't be drawn from v2;
  - the maker: the Top grid leaves the cleavage option out (`notag: 'clv'`), and a "Low-cut neckline" row under it, shown only
    while a low-cut top is worn, offers the plain and the cleavage versions (the toggle);
  - no per-clip hide lists: every layer is drawn whole in every frame.
- **Shoes.** A look is drawn from v2 only when every layer it wears has v2 art, and every look wears shoes, which are not
  redrawn yet. Until they are, the clothed v2 player shows with `?hd=1&pl2=1` (v2, the layers without art left out: barefoot).

## The hat rule and the cowboy hat, round 3 (Dec 11)

- **The rule** (the coordinator's, after round 2): facing N, an overhead tool on any tool frame (held or not) clears the hat by
  2 px or more, crosses it (whatever is behind shows on two opposite sides of whatever is in front), or is wholly hidden.
  Never partly in the crown, never touching. `overhead()` checks it, and it replaces `meet_front` for hats facing N. The
  can-fail draws the hat whole at the axe's wind-up.
- **The crown yields** (`crown_yield`): the locked swing puts the axe's head 4 px down into the skull's top at the wind-up, so
  no crown clears it, and one that hid it would stand about 25 px. The axe is tipped 4 degrees back, nearer the camera than the
  crown's top. So wherever a tool in the tool's back part lies above the skull, within 15.5 px of the head's middle, the hat
  is cut there (`#ff00ff`, as it cuts the hair). The tool then shows in front of the crown with the crown on both sides of it.
  Every hat in the rollout gets this for free; the rule's check still runs on each.
- **Cowboy, round 3**: the brim's near half is 4-5 rows deep across the brow (its top surface, lit) with the cream binding
  under it; from behind the crown's humps are lower (CROWN_TOP N 7.2), so the pick's head clears them by 2 px. Side on
  the brim is 50 px (front 17, back 33; back 35 reached the frame's edge on the axe, pick and rod), against the front's 64.
  Lean folder: judge/pl2_p1g_hat_r3/, 35 checks, all PASS.

## The rollout batches (proposed Dec 11; shoes first, the coordinator's order)

Each batch gets a lean judge folder and is locked at 6+, or after about two rounds or a plateau. Carried into every batch, from
the critic: cloth has form (a lit plane, a mid, a shade and one or two folds); first picks that contrast top against bottom;
the pale and white dyes of every top tested at night on pale skin (never read as unclothed); skin gaps aimed at 0.10+.
**Clothes final polish list** (the coordinator, Dec 12: one eye pass over it at the end of the rollout; every reading within 5% of a
line goes here): the raglan's nape lit edge 62% (line 60%; judged by eye in r3 and r4, "passes, but only just"); the long tee's night
gap 0.082 and the blouse collar's band 0.082 (line 0.08); the brick sweater's back view in ruling 1's constant regime, 185 skin px
against the 200 line (judged OK by eye in r3); the mini skirt's night gap 0.082; the open shirt's night gap 0.082 (its off-white `#eae5da`, b4 lock).
**HAIR NOTE (batch 7 round 3, the coordinator: a hair-side issue, not changed by the clothes):** by moonlight LONG hair's ends lie on the shirt's
back 0.012-0.071 from it with no lit edge, the PLAIN shirt as well (0.029-0.071), so no pattern causes it. The contact is where the hair's ends
fall, below the collar, so no collar edge can reach it: the hair's own ends must part them (a night edge or a lit tip on the hair). Short hair and
the bob never touch the shirt from behind (11 px apart, the neck between). Readings: judge/pl2_p1g_patterns_r3/readings.txt (`NOTE hair`).
**Logged after patterns round 3 (the coordinator, Dec 12; not fixed now):** (1) §11.9: the pale and cream PLAIN and DOTTED shirts sit 0.001-0.022
from the palest skin (#fbe4d4) by moonlight, by area (plaid and stripes 0.048-0.076 through their pattern px); (2) long hair lies on the PLAID
shirt's back at 0.012 by moonlight (her run N1; the hair note above).
**The threshold rule** (the coordinator, Dec 12): never tune a piece to sit just under or over a check's line. Any reading within 5%
of a threshold is FLAGGED in the brief for an eye check by the critic, whose verdict decides it. Flagged so far: the long tee's
night gap 0.082 and the blouse collar's band 0.082 (line 0.08); the raglan's lit edge at the nape 62% (line 60%); the brick sweater's
back view, which passes because its thick crew covers the nape and so sits in ruling 1's constant regime (185 skin px from behind
against the 200 line, 7.5% under; the critic judges its night read from behind by eye).

1. **Shoes**: shoes, wellies, sneakers, riding boots. Every facing and clip, the walk's and the run's foot plant, sit, and the
   night plate. They unblock `?hd=1` alone, since every look wears shoes.
2. **Everyday tops, led by the default look** (the coordinator, Dec 11): the SHIRT and the TROUSERS first (the default look
   wears them, so with both installed `?hd=1` alone draws the default player from v2), then tee, long tee, sweater,
   turtleneck, tank, polo, raglan, blouse, western, uniform. Patterns follow in batch 7.
3. **Bottoms and socks**: skirt, work trousers, long skirt, pleated skirt (the trousers moved to batch 2), and the socks' recolour bands. The mini
   skirt's 1x note is carried here: a slight flare or 2-3 clear folds.
4. **One-pieces and outers**: dress, nightgown, robe, pinafore; jacket, cardigan, long coat, vest, open shirt, overalls, barn coat,
   puffer, trench, apron, peacoat, shawl, raincoat. The tool split lets their hems and tails stand past the body.
   **Boots** (the coordinator, Dec 12): dresses, long coats and any one-piece or outer whose hem reaches the boot tops are tagged
   `overBoots` too (src/clothes2.js; `OVER_BOOTS` in clothes2.py), and like the skirts their layers carry no bared skin a boot's top
   can lie under (the cloth covers what the base's shorts drew; `skirt_trim`'s rule). Check them with `boot_under` and `boot_gap`.
   Today a top or an outer is already composed over a tall boot (the boot goes right after the bottom); the tag keeps that true if a
   one-piece is worn with a bottom, and `tallOrder` must test the one-piece as it tests the bottom.
5. **Hats**: today's 9 and the 20 art hats, each under the hat rule (`crown_yield`, `overhead`), the cowboy's brim as the model.
   **HANDED OFF (the coordinator, Dec 12)**: a separate hair-and-hats artist owns batch 5, all 29 hats including the parked cowboy
   hat, in tools/art2x/hats2.py and src/hats2.js, with notes in HATS2.md. That code imports from clothes2.py and does not edit it, so
   keep what it imports stable (the hat rule's checks `overhead`, `crown_yield`, `hat_checks`, `meet_front`; the hat machinery
   `HATS`, `hat_task`, `hat_sprite`, `hat_paste`; the material helpers `setup`, `MATS`, `keys_of`, `slot_step`, `remat`, `part`).
   The clothes worker keeps clothes2.py, src/clothes2.js and this file, and batches 3, 4, 6, 7 and 8; never draw hats here.
6. **Glasses and accessories**: today's 4 glasses and the 8 art glasses; the 8 accessories (bandana, bow, choker, earrings,
   flower, headband, necklace, scarf done), the 8 wardrobe_acc pieces (hoops, flower crown, antlers, plague mask, porcelain,
   cloth mask, satchel, backpack), and the gloves and cuff recolours.
7. **Patterns and dyes**: the 4 old patterns and the tile patterns on the v2 tops, bottoms and outers, and the dyes. Each
   top's pale and white dyes are tested on the night plate on pale skin.
8. **Today's 14 one-piece outfits**: as v2 splits (`WARDROBE_OUTFIT_MAP`), once their pieces exist.

## Hat batch, first item (the cowboy hat parked at 5.5 after three rounds; not installed)

The round-3 blind check: the brim's top surface is fixed and S/N read as cowboy, but the hat rule's fix doesn't hold. At the N
axe wind-up the blade drops in front of the crown and ENDS inside the hat's outline, with no handle under the band: an axe sunk
into the hat. And the depths contradict: the head is in front of the crown while the handle is behind the hair, yet the hands show
at the nape. At the pick wind-up the handle runs down into the crown and stops: partly in the crown. The checker passed both: its
crossing test is too loose. At the start of batch 5 (the fix serves all 29 hats):
1. **The crossing test**: the tool must show past the hat's outline on two OPPOSITE sides along the tool's OWN AXIS (above the crown
   AND below the band or the brim's edge). The crown on both sides of the blade is not a crossing. Fix `overhead()` and add a
   can-fail built from the r3 axe wind-up frame (judge/pl2_p1g_hat_r3/hat_rule_N.png).
2. **One depth for the tool at the N wind-ups** (the critic's suggestion): the tool in front, its handle running from the head down
   over the band and the brim. Work out whether it should also run over the hair to the visible hands, and stay consistent with the
   no-hat look (today: the handle hidden behind the head). Without a hat it must look exactly as today's locked swing. Choose what
   reads as physically true and write down why.
3. **The cream binding** is the brightest value on the head and pulls the eye from the face: a step darker, the night edge still
   0.08 or more.
4. **Side on, a real brim is longer front to back than side to side**: 50 against the front's 64 is the wrong way round. Get the
   side-on length as close as the tool limits allow, or reshape (a tighter side curl) so the front view needs less width.

## Batch 1: shoes, round 1 (Dec 11)

- `SHOE_KINDS` in clothes2.py: shoes, wellies, sneakers and riding boots, on the rig's own shoe (style2x's foot by its pose). The
  sole is the leather's deep step, or the second colour (sneakers). The instep is lit. Boots carry the shoe up the shin to a
  rim: wellies at 0.22 of the shin, riding boots at 0.12 with a turned cuff in the second colour.
- First picks, each tested on the night plate (`nightpick`): shoes `#2e1e14`, wellies `#1a2a1c`, sneakers `#3a1e24` with
  `#c8bca0`, riding boots `#2a2220` with `#8a6a4a`. At install, src/clothes2.js sets these as the items' `def` (flag on only).
- New check: `shoe-plant` (the shoe's lowest row is the bare foot's or one under), with a can-fail.
- New helper: `motion_strip()` (the shoes' foot-plant strips; it will also give the scarf's motion strip).
- Every look in the sheets is shod (`shod`). Lean folder: judge/pl2_p1g_shoes_r1/ (81 checks, all PASS).
- The critic's 5/10: the plain shoes 6, APPROVED; sneakers 5, wellies 5, riding boots 4 (round 2 below).

**The plain shoes installed (Dec 11).** `write_layers(['shoes'])` copied into spr/hd as `pl2_shoes_shoes[_<group>]_<m|f>`
(14 sheets), hd_index rebuilt (its index diff: those 14 entries only), and `SHOE_DEF` in src/clothes2.js gives the item its
first pick (`#2e1e14`, flag on only). Smoke (flag off and on), test_hd, test_pl2 and hd_index pass. With `?hd=1` alone, a look
whose every piece has v2 art now draws from v2 (in game: the hoodie, the shorts, the shoes and short hair, walking). The
DEFAULT look does not yet: it wears a shirt and trousers (`it: hair short, top shirt, bottom trousers, shoes shoes`), which have
no v2 art. The shirt comes in batch 2 and the trousers in batch 3; the default player draws from v2 once both are installed.

## Batch 1: shoes, round 2 (Dec 12; the critic's round 1: 5/10, the plain shoes 6 and approved)

The blocking note: the four kinds were colour changes on one rig shoe, nothing in the outline telling them apart. Round 2 gives
each kind the part of its outline that names it (`SHOE_KINDS`, `BOOT`, `shoe_dress2`). The plain shoes are drawn exactly as in
round 1 (re-cut, 0 px from the installed sheets).
- **Wellies**: the shaft is its own part (`boot`) over the leg: a straight rubber tube 1 px wider than the shin each side (0.8 side
  on), to a hand under the knee (0.42 of the shin), flaring 0.6 px to an open rim seen a little from above: the dark inside beside
  the leg, the front lip on the row under the top edge at the highlight. A broad rounded toe (the foot rebuilt side on with the
  heel and toe grown UP, so the sole keeps its line). A rubber shine down the shaft: a highlight streak beside a light one.
- **Riding boots**: slim leather following the calf (0.5 px past the shin) to just under the kneecap (0.28), the top cut higher at
  the knee's front side on (a Spanish top), a 3-row cuff in the second colour whose top row is the outline the renderer draws
  against the leg (round 1 painted the cuff onto the leg as a material: no outline, so it read as the knee). A crisp 1 px leather
  shine, a long narrow toe, a thin sole and a heel block, the arch under the instep shaded dark side on (cut away, it left the bare foot showing: a layer cannot remove a pixel).
- **Sneakers**: a chunky toe (taller, the sole's line kept), a cream sole in its own material held at the cream's base step and its
  top row (the side edge) lit (facing down, round 1's sole shaded grey-mauve and vanished at 1x), a step wider than the upper from
  the front; two cream lace bars across the tongue (S), lace dots along the instep and a cream toe bumper (side on), a cream heel tab
  (N).
- **First picks** (`DEF`, each by `nightpick`): wellies `#1c3022`, a dark green a notch over round 1's (a hunter green `#2e5a36`
  showed the rubber's shine by day but sat 0.033 from the skin at night on him from behind, where the visible skin is the shaded
  backs of the legs, median 0.18; `#1c3022` clears it by 0.085). The shine and rim are held at the ramp's highlight, so they stay
  the brightest the ramp has. Riding boots `#2a2428` with a wine cuff `#5a1f2e` (hue and value away from the skin: round 1's tan
  `#8a6a4a` sat on the skin's shadow step). Sneakers `#3a1e24` with a sole `#a89c80`, a step under round 1's cream (the lit
  cream sole from behind, walk N2, set the piece's median 0.06 from the skin).
- **The walk's stacked boots** (E2-3, E6-7): side on the near boot over the far one gets a light-step line inside the outline the
  renderer draws between them; the far boot is a step darker with its leg. The shine, the rim and this line are each their own
  material held at one step (`c2_shoeg`, `c2_shoel`): shaded, a line broke into short pieces that the cluster rule melted into
  specks.
- **Sit N's warm line** is skin, and its cause is the layer order. From behind, seated, the base's grey shorts project down onto the
  top of the shin; every bottom bares that skin in its own layer (it must, or the grey shows as underwear), and the bottom layer
  is drawn over the shoes, so one row of the bottom's skin lies over the boot's top under its hem. No boot top can clear it, since
  the bottom's skin covers whatever the boot does there. Round 2 does what a boot can do. Its top is placed per frame against the
  hems of the bottoms drawn so far (`real_hems`: their cached layers), up to 4 px up the shin or 2 px down, and the leg's own
  pixels under the top line belong to the boot (the knee's rounded end peeked out beside it). New check `boot-gap` (every frame
  and facing, under the short shorts, the shorts and the mini skirt; can-fail: round 1's riding boots): PASS/FAIL on the held
  frames, a NOTE for the fast ones. It still FAILS on sit N, the hurt's hold, the reach's kneel and a hoe frame, where the bottom's
  skin covers the boot. **The fix is the engine's** (the coordinator's call): draw boots OVER the bottoms, a per-item order
  (wardrobe378.js `WD_Z` is per slot; pl2.js composes in that order). Then a boot's top lies over a shorts' hem or a skirt's
  edge, as it does on a body, and trousers go into tall boots, which is right for riding boots and wellies. Until then the line
  shows in those frames.
- **The checks**: `cloth-drift` compared nothing in round 1 (the shoes fell through to the scarf's region): now each planted shoe's
  sole (its bottom 2 rows, exactly) on idle, sit and every tool clip against the clip's first frame in that facing, 172 comparisons
  per kind and body, with a can-fail (1 px shift on the axe's W3); zero comparisons is a FAIL. The foot strips have the ground: the
  line under the soles, ticks every 8 px that scroll with the planted foot (`WALK_STEP`, `RUN_STEP`; a fifth front and back) and a
  yellow mark under each planted foot. The piece sheets' titles no longer say "stand-in shoes"; the dye strip shows the legs and feet
  at 3x. `shoes_judge()` builds the lean folder; `old_new_shoes()` sets round 1 over round 2 (round 1's caches kept in
  judge/_c2run/cache_shoes_r1).

**Lessons from shoes round 1** (moved to LESSONS.md, People, Dec 12):
- [P1g shoes r1, 5/10] Four kinds drawn as colour changes on one rig shoe read as one shoe. Give each kind the part of the outline
  that names it: a welly's straight tube past the shin to an open lit rim; a riding boot's calf-hugging shaft under the kneecap, a
  Spanish top, a cuff under a dark line, a long toe and a heel block; a sneaker's chunky toe, its lit cream sole a step wider than
  the upper, and laces.
- [P1g shoes r1] A garment painted onto the leg as a material has no outline against the skin: a cuff in a skin-near value read as
  the knee. Draw a boot as its own part over the leg, so the renderer outlines its top, and keep a second colour away from the skin
  in value and hue.
- [P1g shoes r1] A lit line on a part's top row is lost: the renderer turns that edge into the outline against the part behind. A
  rim or lip light goes on the row under it.
- [P1g shoes r1] On a near-black first pick the v2 ramp's light and highlight steps barely rise over the fill, so no shine or rim
  reads. Pick a mid-dark base whose highlight shows; the night gap is measured on medians, so a small bright shine costs nothing.
- [P1g shoes r1] A thin lit line (a shine, a rim, a line parting two overlapping shapes) shaded with the form breaks into short
  pieces that the cluster rule melts into specks: hold it at one step in its own material.
- [P1g shoes r1] A check that compared nothing ("0 px over 0 comparisons") passed. Print the count, and fail on zero.
- [P1g shoes r2] A 1-row sliver of skin between two outlines (a hem over a boot's top) reads as a seam. And a layer carries the skin
  it bares over everything under it: the bottoms bare the skin under the base's grey shorts, so where those project onto the shin
  (seated from behind) a bottom paints a row of skin over the boot below. Find the cause in the composite (which layer drew the
  pixel) before moving shapes: four rounds of moving the boot's top could not clear it; the layer order can.

## Batch 1: shoes, round 2's result and round 3 (Dec 12)

**The critic, round 2: 5.** SNEAKERS APPROVED at 6 (polish: sitting W and E the pale sole ran past the heel and toe as a slab).
Wellies 5 and riding boots 5: better shapes than round 1, but near-black lumps. Foot plant clean (no float, slide or sink).

**The coordinator's rulings.**
- *Tall boots over the bottoms* (commit 6e84dc84). src/clothes2.js tags wellies and riding boots `overBottom`. On v2 (pl2Layers)
  such a boot is composed right after the bottom: trousers tuck in, and a bottom's bared skin no longer paints over the boot's
  top. It stays under the top, one-pieces and outers. Low shoes and sneakers stay under the bottoms; today's wdLayers order is
  unchanged. test_pl2 checks it. In clothes2.py: `TALL_BOOTS`, `look_layers` and `boot_gap` compose the same order, and the
  top search counts only the boot's own top (`real_hems`).
- *The welly keeps its night-safe base* (`#1c3022`). Its shine moves 1-2 steps brighter in its own colour, since the shoes
  ramp's highlight is already its top step.

**Round 3** (the last for these two; the coordinator then locks the better version). The critic's first fix: the shine, the rim
and the parting line each get their OWN colour, well over the dark fill. The night gap is measured on medians, so this costs
nothing there.
- Wellies: the shine streak and the toe glint in the second colour, a pale grey-green sheen (`c2_sheen`, shoes2 `#a8b8a8`,
  held at its base step). The rim stays on the boot's own highlight (in the sheen it read as piping). The top goes back up to a
  hand under the knee (0.24). The line parting the pair (walk E) is the sheen, along the shaft only. INSTALL NOTE: the maker
  must offer shoes2 on wellies (its slots are `shoes` only today), or the sheen won't follow a dye.
- Riding boots: a lit plane down the shaft's light side, a warm glint (`c2_glint2`: the second colour's highlight step), the
  calf's swell (`swell`), a Spanish top cut 3.2 px higher at the knee's front. The cuff is a taupe-tan `#8a7860`, desaturated so
  it never reads as skin (the wine read as a sock top; on the white dye, as tube socks), under the dark top line.
- Sneakers: side on, the sole lies only under the foot's full height. They install once rerun.
- The judged round 2 was regenerated from commit 3a936425 (judge/_c2r2run) and kept in judge/_c2run/cache_shoes_r2j for old
  beside new: `shoes_judge(J, old='cache_shoes_r2j', old_label='ROUND 2')`.

## Batch 1: shoes, round 4 (Dec 12; the critic's round 3: wellies APPROVED at 6, riding boots 5, blocking on the cold read)

- **Wellies installed** (14 sheets `pl2_shoes_wellies[_<group>]_<m|f>`, the index HEAD's plus only those entries; src/clothes2.js
  gives them their first pick `#1c3022` / `#a8b8a8` and the second colour's slot `shoes2`, so the sheen follows a dye; flag on only).
  Their polish: ONE streak a boot as it shows (the line's largest 8-connected piece left by the parts in front, 3 px or more: the cut
  pieces were the lone sheen pixels that flickered on the walk N), no toe glint where the streak shows, none on the far boot side on
  (it is in the near one's shade), and the line parting the pair in the welly's own green highlight (in the sheen beside the
  streak, idle W and run E2 read as 2-3 parallel dashes of tape). Speckle passes.
- **Riding boots, round 4** (judge/pl2_p1g_riding_r4/, local; not installed): the tan dashes are off the shaft and the second colour
  is on the cuff only; ONE unbroken line down the shin's lit front from under the cuff to the ankle, carried over the foot's upper
  (front on the foot is drawn over the shaft's lower half, which hid it), the shaft held at its base step (`c2_shoeb`) so the line
  is its only light. The line is the leather's HIGHLIGHT step (`line_mat`): its light step is 0.06-0.09 luma over a dark fill and
  did not show (a deviation from the critic's "light step", put to the coordinator). The cuff is a fold: 0.6 px proud of the shaft
  (`cuff_flare`), lit under its top outline, a dark line under it on the shaft. First pick a dark brown `#30241e` (the line shows;
  night 0.085; `#4a362c` read better by day but fell to 0.054 from the shaded backs of his legs at night).
- **The garter** (the male body, mini skirt, sit S, held): the tall boot's own layer painted a row of skin (the knee, re-shaded
  beside the boot's top) over the skirt's hem, since tall boots are drawn over the bottoms. `boot_trim`: a tall boot's layer keeps
  skin only inside the boot; cloth-fit and tool-depth count the trimmed skin as left to the base. The top search (`real_hems`, `ok`)
  now tests the rows themselves, as boot-gap does (the hem's outline under the boot read as the hem). boot-gap still FAILS on one
  held frame: wellies, female, hoe N5 under the short shorts and the shorts, 3 px (approved as is).
- Round 3's caches are in judge/_c2run/cache_shoes_r3 (old beside new).

## Batch 1: the shoes LOCKED (Dec 12): every kind installed behind ?hd=1

- **Riding boots locked at 6** (the critic: jockey boots with a tan fold cuff, no laces, the garter gone; the coordinator approved the
  line on the leather's HIGHLIGHT step). Installed with the lock's polish: a 1 px shadow side down each shaft's right edge as the boot
  shows (`shade_side`, `c2_shoed`, the leather's deep step held; pieces under 2 px dropped), so the shaft reads as a tube and the white
  dye as a stiff boot; no toe glint and no parting line (one shine a piece: `no_toe_glint`; a lit line beside the shadow side melted
  into a lone pixel); seated facing S or N the boot's top rides up to the kneecap (`sit_rise` 2 px); the cuff darkened to `#56442f`.
- **The cuff at night** (the coordinator: male, the knee and the cuff the same grey). `night_measure` now measures a piece's second
  colour where it touches the skin. **The band rule** (the coordinator's ruling, after the lock): it is enforced only on a BAND of the
  second colour, a piece of it 3+ px thick (a 3x3 block fits in it, its outline counted) that borders the skin along 4+ px
  (`BAND_BORDER`), as the cuff did (`band2_skin`: the band's fill within 3 px of the skin against that skin, 0.08 apart); thinner
  trims (a sneaker's sole edge, a hoodie's cords, a scarf's stripe) are NOTE lines (`touch2_skin`). Measured: the riding cuff 0.092
  (a band, passes); the hoodie's cream lining at the hood's opening IS a band (3+ px against the neck and jaw) and clears the skin by
  0.090, so it stays; the sneakers' sole 0.021, the hoodie's cords 0.028, the scarf's stripes 0.020 are trims (notes). No single mid tan
  clears both the lit knee standing (0.305) and the knee in the lap's shadow seated (0.17): with the boot ridden up to the kneecap the
  dark tan `#56442f` clears both (0.092). Can-fail: round 4's `#8a7860`, sit S, read as a band (0.012).
- **Wellies re-cut**: the top search is strict (`ok` allows no column; one column a boot let two boots add up to 3 px on a held
  frame) and reads the top as it shows (style2x.bolden's doubled pixel); the female hoe N5 sliver is gone. boot-gap passes on every
  held frame for both tall kinds.
- judge/pl2_p1g_shoes_lock/ (local): check.txt (59 PASS, no FAIL), lock_3x.png. Ruling 1's can-fail (`night-mid-step-can-fail`) is in.

## Batch 2 state (Dec 12)

- The SHIRT and the TROUSERS (the default look's) are drawn: `shirt_dress` and `trousers_dress`, first picks the default look's
  `#b8402c` and `#3a4e7a`, each worn with the other (LOOKS). Their layers are cut (`run shirt,trousers`); not yet judged.
  - Shirt: style2x's shirt kind (the collar's wings, the placket), cuffs, a stitched hem, light 2 px buttons beside the
    placket; from behind, a collar band and a yoke with a box pleat; side on, a standing collar and the placket.
  - Trousers: the long bottom (fly, pockets, knee folds), a waistband with belt loops, a pressed crease, and a hem band over
    the shoe's top.
- **Finding, the pale-dye night test** (`night_pale`; the report's `night-pale` line for every top): a top dyed white
  `#f4f0e8`, cream `#e8e0d0` or pale `#d8ccb0`, on the palest skin `#fbe4d4`, at night. The INSTALLED tops (hoodie, crop,
  low-cut) measure 0.005-0.037 from the skin, far under 0.08: by moonlight a white top on pale skin is the skin's own value.
  The value gap can't be met for those dyes. The coordinator should rule on what "never reads as unclothed" means there (the
  outline and the folds part them; or a dye floor, a darker pale for the maker's whites).
- **The coordinator's rulings (Dec 12), as built:**
  1. *The default look's night gap from behind is a measuring artifact.* Where a frame shows under `SKIN_LOW` px of skin fill, a piece
     is measured against the skin tone's mid step on the night plate, a constant (`skin_mid_night`: the middle of STANDARD 5's five lit
     steps, the base, v2 step 3, 0.307 on the default skin: what that skin measures facing S). DEVIATION, for a ruling: the ruling said
     60 px; fully clothed from behind the shaded neck, ears and hands come to 123-185 px (facing S, W, E 400-611), so 60 never
     triggered and the default look still failed; `SKIN_LOW` is 200. With it the default shirt (0.127 facing S) and trousers pass in
     every frame: LOOK_BASE kept, no colour changed. Can-fail `night-mid-step-can-fail`.
  2. *Pale dyes on pale skin* (`pale_check`, `pale_edges`): the maker's whites stay. For every dye under 0.08 by area, every frame
     (idle, walk 2, sit; S W N E; both bodies): wherever the top meets skin (4-beside), a line parts them, a pixel 0.08+ on the night plate
     from BOTH the cloth's and the skin's medians (an outline, a seam, a shadow), or the two pixels themselves 0.08 apart; and at least
     one fold shadow on the torso: a LINE (1-2 px wide: what a 3x3 opening removes, so the torso's shaded plane is not a fold) of 3+ px,
     0.08+ under the cloth's median, off the frame's cast shadows (`torso_area`). Can-fail `night-pale-can-fail`: the shirt in white
     painted flat. The seam is drawn twice: `skin_seams` (the cloth's pixel beside the skin re-materialled to its deep step held,
     `c2_topd`, where the renderer draws no outline between: the same part's cloth and skin, the hand at the cuff, the neck under the
     collar line) and `seam_fix` after the render (the despeckle and the clean pass melted lone seam pixels and lone contour pixels
     back into the cloth; a lone seam pixel gets a second along the skin). The low-cut's scoop keeps its lowest point even (no dark
     knot under the cleavage line: STANDARD 2b, `scoop_knot`), and the check leaves those 3 px out.
     Applied to every installed top: the hoodie, the crop top and the low-cut top (both versions) are re-cut with the seams (and the
     low-cut a fold down the back side on, its middle tuck fold longer), so they need re-approval and reinstalling; the old caches are in
     judge/_c2run/cache_tops_installed.
  3. The shirt's tool-depth fault (axe N0/N7, female): the collar band facing N changed the axe head's own edge; the collar yields to a
     tool there, grown 1 px.
- **The shirt, batch 2 round 1** (`shirt_dress`): collar points lying on the chest, lit on top; the placket's line with three
  buttons on the top step (2 px each; in the light step they vanished); on him a chest pocket; the armpit pulls run on as drape folds to
  the hem, the left lit; elbow creases; ribbed cuffs; the hem's last row held deep over the trousers (`hem_edge`: at night the red and
  the blue sit 0.03 apart; this line parts them). From behind: the collar band, the yoke's seam, two folds from the shoulder blades (the
  box pleat read as a tag). Side on: the standing collar, the placket and buttons, a fold down the back.
- **The trousers** (`trousers_dress`): as drawn, plus the pull from the crotch across each thigh's top and the break over the shoe (a
  fold across the shin over the hem band, lit above it).
- **Round 1 judge folder** judge/pl2_p1g_tops_r1/ (local, 0.9 MB): brief.txt, check.txt (117 PASS, no FAIL: the shirt, the trousers
  and the four installed tops re-cut), default_look_old_new.png (today's 1x beside v2, S W N E and the walk, day and night),
  piece_shirt/trousers (+ _3x), pale_whites_night.png, installed_tops_seams.png, scarf_motion_W/S.png, strip_1x.png. Sheets:
  `python3 <scratch>/tops_judge.py default pieces pale scarf installed`; check: `report(gids=['shirt', 'trousers', 'hoodie', 'crop',
  'lowcut', 'lowcut_cl'], hats=[])` with `BOTTOMS += ['trousers']`, `TOPS += ['shirt']`. Not installed: the shirt and trousers, and
  the re-cut hoodie, crop and low-cut tops, wait for the coordinator's approval (then `write_layers`, spr/hd, hd_index, and in
  src/clothes2.js the shirt and trousers need no def: they are the default look's own colours).
- **Next**: the other ten tops (tee, long tee, sweater, turtleneck, tank, polo, raglan, blouse, western, uniform), one GARMENTS
  entry each with `skin_seams` at the end of its dress and `seam_fix` running for every top; each judged on the pale rule.

## Batch 2 round 1's result: the shirt and trousers installed, the hoodie and crop top reinstalled (Dec 12)

**The critic: batch 6/10.** SHIRT 6.5 and TROUSERS 6, both APPROVED; the 200 px threshold of ruling 1 accepted; the hoodie and crop
top re-cuts (the seams of ruling 2) approved to reinstall; both low-cut versions ON HOLD until the coordinator sees a 3x crop of the
neckline. The first fix: quiet the shirt's front (METHOD step 4, STANDARD 10b and 11.1).

**The shirt's polish** (tests only, no new round; `shirt_dress`):
- Kept: the two armpit drape folds and the hem line. Gone: the shirt kind's two short creases at the hem (style2x's tee_folds; undone
  front and side on).
- The elbow creases and her bust's form never under the MID step (v2 step 2): own materials in the top's keys, `c2_topm` (floor 2).
  The bust's cast on the ribs is drawn as a pattern step on `c2_topm` pixels (`quiet_bust`): the renderer's casts run after a material's
  floor, so on the shaded side they reached the deep step.
- The placket a plain band (`placket_band`, `c2_topp`, floor at the base step, columns px-1..px+2, no fold in it): the three buttons
  read as dots at 1x.
- His chest pocket in the shirt's own red: a lit top edge (`c2_topl`, the light step held), a flap line (`c2_topf`, the mid step held)
  and the pocket's cloth at the base step at least, so on the chest's shaded side it shows as a patch; the armpit's pull passes under it.
  Round 1's dark opening and stitching read as a black mark at 1x.
- Side on, the hem's roll: one lit row right across over the deep hem line (at night side on the shirt's and the jeans' backs sat in one
  shadow, one dark column).
- `quiet_zone`: a quiet mark changes a pixel's material only 2 px inside the torso and bust (8-neighbours) from anything else. The
  renderer's despeckle reads its neighbours' material: the placket band beside an arm's outline (female axe S1) left that outline pixel
  with no neighbour of its kind and it melted into the sleeve (the arm check, 12/14). A crease's material stays off the sleeve's edge.

**Installed** (`write_layers(['shirt', 'trousers', 'hoodie', 'crop'])` into spr/hd, 56 sheets; hd_index 0 errors; the index HEAD's plus
the 28 new shirt and trousers entries: the hoodie's and crop's entries are unchanged, same boxes). No JS change: the shirt and trousers
are the default look's own colours. The hoodie and crop layers are the approved re-cuts (cache_b2r1, byte-identical).
- `?hd=1` ALONE now draws the default player from v2 (in game: layers base, shoes_shoes, bottom_trousers, top_shirt, hair_short;
  pl2Ok true, PL2.force false, the walk drawn from v2). The default look carries `pat.top = 'plaid'`, so the engine lays its plaid tile
  on the v2 shirt (wdMaps2's tile path): in game the default player's shirt is plaid. Patterns are batch 7; the plaid on v2 is not judged.
- `test_hd.js`: its checks of today's 2x path (a frame laid pixel for pixel, finer than a game pixel, the 1x fallback) set the v2 table
  aside while they draw (`HD.pl2 = null`, restored after): with the default look on v2, drawSpr handed the farmer to pl2.js and three
  checks compared v2 art with the old path's sheet.
- Checks: judge/pl2_p1g_install_b2/check.txt (shirt, trousers, hoodie, crop: 85 PASS, 0 FAIL), smoke flag off and on
  (`state [32,true,true] ERR []`), test_hd ALL PASS, test_pl2 ALL PASS (43), hd_index 0 errors.

**The low-cut's neckline** (judge/pl2_p1g_lowcut_neck/, local; not reinstalled): 3x crops facing S, INSTALLED | R1 (the judged re-cut)
| EVEN, each version, body, day and white at night. R1 has a 6 px dark bar across the scoop's lowest point right under the cleavage line:
skin_seams kept it even, but `seam_fix` (after the render) painted it deep again. EVEN: `seam_fix(A, B, keep=scoop_knot(F))` for the two
low-cut tops. **The coordinator approved EVEN** (R1's bar showed plainly at night in white; EVEN keeps the single mid-step line with
nothing dark under it, STANDARD 2b). Both versions reinstalled as EVEN: 28 sheets (the index unchanged: same boxes);
judge/pl2_p1g_install_lowcut/check.txt 58 PASS, 0 FAIL (cleavage-line f: one line in 77 frames, 1 px, 3-5 px, the skin's mid step, no
fork; night-pale passes with the lowest point left out); smoke off and on, test_hd and test_pl2 ALL PASS, hd_index 0 errors.

**Lessons**: moved to LESSONS.md (People, the P1g batch 2 rows).

## Batch 2 round 2: the ten everyday tops (Dec 12; judge/pl2_p1g_tops_r2/, local; not installed)

The shirt's lesson from the start (quiet interiors; marks only where they name the garment; one or two folds). `TOPS10` in clothes2.py,
one GARMENTS entry each, worn with the default trousers (LOOKS). Common helpers:
- `quiet_top`: `quiet_front_folds` (style2x's tee_folds swapped for the two armpit pulls alone, each ridge one step up: the tee kind's
  chest line and hem creases gone), the hem band (or `rib_band`), `side_hem` (side on: the hem creases undone, one fold down the back
  from the shoulder blade, the lit roll over the deep hem line), `hem_edge`; `quiet_bust` facing S; `skin_seams(cloth=QUIET_CLOTH)`.
- `collar_points` (the shirt's, scaled, or rounded), `nape_band`, `side_collar`, `col_stamp` (a placket or button only where 2+ px
  of it show), `stud`/`stud_mask` (a metal snap or button, `c2_met`: the metal slot's light step held, whole or not at all),
  `sleeves_to`, `cuff_band` and `rib_cuffs` (off the sleeve's edge: a cuff's outline pixel of its own material alone among the sleeve's
  melted into the cuff, the arm check).
- The pieces: tee (crew rib, short sleeves); long tee (long sleeves, narrow cuffs, the elbows at the mid step); sweater (3-row knit rib
  at the hem, rib cuffs, a two-row crew rib); turtleneck (`neck_roll`, a tube up the neck to under the jaw, the roll's edge a line);
  tank (the crop kind tucked at the waist, straps, armholes cut to above the bust's side; from behind the back up to the nape); polo
  (soft collar points, a short placket with two buttons, the throat's small V); raglan (a ringer: the 3/4 sleeves in top2 carried up to
  the neckline on the armpit-to-neck diagonal, its cuffs and the crew rib in the body's colour); blouse (a rounded flat collar in top2,
  two soft gathers, cuffs); western (the shirt's collar and placket, a top2 yoke with a point over each side of the chest and one at the
  back, three metal snaps); uniform (a top2 standing band collar and belt, a brass buckle and three buttons, top2 cuffs, the hem over the
  hips).
- First picks (`DEF`, each by `nightpick` on the night plate): tee moss `#3e5230` (0.097), long tee white `#f4f0e8` (0.101), sweater
  oatmeal `#ece6da` (0.084), turtleneck khaki `#6a5a3a` (0.087), tank near-black `#222226` (0.094), polo dark teal `#24484a` (0.113),
  raglan `#24242a` with white sleeves `#f4f0e8` (0.089), blouse mauve `#7a4a5a` with a white collar (0.093), western rust `#8a4a2a` with
  a dark brown yoke `#3a2a20` and brass snaps (0.091), uniform olive `#5a6440` with `#2a2018` and brass (0.133). Long-sleeved crew necks
  fail every mid value twice (from behind the reference is the shaded nape; at the axe wind-up from behind the raised sleeves meet the
  hair), so the long tee and the sweater are light; no colour gets a white panel 0.08 from lit skin by moonlight (0.078 at most), so the
  raglan is a ringer (its cuffs and the crew rib in the body's colour: the white never borders the skin). At install, src/clothes2.js
  gives these as each item's `def` (flag on only).
- Fixes the checks forced, kept for the rollout: side on a fold across the chest (hers level along the bust's shaded side, one row,
  6 px: a diagonal 1 px line broke into clusters the renderer's cluster rule melted, and on the lit side a white's light and base steps
  share one value at night) so a pale dye shows a fold (ruling 2); `sliver_fix` (a collar or yoke pixel boxed in by outlines where an
  arm crosses takes its ramp's outline step: the speckle check); the uniform's belt held at its base step (`c2_belt`, its top row
  `c2_beltl`: shaded with the torso it moved 1 px on the breath); the tank's bared shoulder its own part over the torso (`tank_skin`,
  outlined against the cloth only: seated from behind in the arms' shadow the cloth's deep seam sat on the shaded skin's value at night
  in white).
- Lean folder judge/pl2_p1g_tops_r2/ (2.7 MB): brief.txt, check.txt (192 PASS, 0 FAIL), strip_1x.png, old_new_2x.png, piece_<top>.png
  and _3x, pale_whites_night.png. Built by the scratchpad's `tops_r2_judge.py` and `tops_report.py` (report in two halves).
  Not installed: the tops wait for the critic's round.

## Batch 2 round 2's result: seven tops installed behind ?hd=1 (Dec 12)

**The critic: batch 5.5.** The shirt lesson landed, the fronts are quiet. APPROVED: tee 6.5, polo 6.5, uniform 6.5, long tee 6,
turtleneck 6, tank 6, blouse 6. NOT approved: sweater 4.5, raglan 5, western 5.5 (round 3 below). The batch-level gap to Stardew:
all ten share one outline and differ mainly by colour; Stardew changes the OUTLINE per garment (bagginess, cuffs, collars, hem
shape). Carried into every later batch.

**The lock polish** (tests only, no new round):
- *White too bright* (the brightest mass on screen, the eye on the shirt before the face): the long tee's and the blouse collar's first
  pick one step down to an off-white `#eae5da`. That is the darkest light value the night gap allows: the long tee 0.082 and the
  collar's band 0.082 (the next step, `#e8e3d8`, 0.078; cream `#e8e2d4` 0.077). Day median 0.94 to 0.90.
- *The blouse's gathers* (they did not show at 1x): tried as two and three 5 px folds with lit ridges; at 1x they were two faint dashes
  on him and nothing on her bust (its mid-step floor). DROPPED: the collar alone names the blouse. The blouse is re-cut.
- *The turtleneck's khaki on the ground's value* (in game the soil measures 0.34-0.37 by day, the grass 0.33-0.36; the khaki 0.357,
  and its hue sits between them). DECISION, for the coordinator: the night gap pins a crew-necked long sleeve to a day median of about
  0.33-0.37 (lighter fails male sit E against the skin, 0.057 at `#7e6a44`; darker fails the nape contact from behind, 0.069 at
  `#5a4a30`), which IS the ground's value, so no value nudge passes. It leaves the ground by chroma instead: a charcoal grey `#58585c`
  (night 0.091, the nape 0.090; slate `#525a66` and plum `#5e4e6a` also pass). In game on the soil it now reads apart. Reverting is one
  string in DEF and TOP_DEF.

**Installed** (`write_layers` of tee, longtee, turtleneck, tank, polo, blouse, uniform into spr/hd: 98 sheets and their packs; hd_index
0 errors; index.json is HEAD's plus only those 98 entries). `TOP_DEF` in src/clothes2.js gives each its first pick (flag on only; the
tee, long tee, turtleneck, tank and polo had no def before, so today they kept the look's top colour). Checks:
judge/pl2_p1g_install_tops7/check.txt (150 PASS, 0 FAIL), smoke flag off and on (`state [32,true,true] ERR []`), test_hd ALL PASS,
test_pl2 ALL PASS (42), in game with `?hd=1` alone a look in each top draws from v2 with its first pick.

## Batch 2 round 3: the sweater, raglan and western (Dec 12; judge/pl2_p1g_tops_r3/, local; not installed)

The batch note ("change the OUTLINE per garment") carried into each. New helpers: `local_xy` (the cloth's coordinates before the bend
at the hips), `grow_part` (a part grown by pixels that take the nearest old pixel's normal), `fuller_sleeves` (sleeves grown across,
to a cuff or to the sleeve's end), `blouson`, `rib_hem`, `crew_neck`, `shirttail`/`tail_hem`, `yoke_edge`, `pearl`, `tool_clear`
(tools grown 2 px: what an outline change adds keeps 1 px clear of a tool side on). New materials: `c2_rib` (a knit rib, MINCL 2),
`c2_seam2` (the second colour's deep step, held), `c2_pearl` (metal highlight, held), `c2_yokel` (the second colour's light step, held).
- **Sweater** (`sweater_dress`): brick `#9a4434` (night 0.135, hair 0.092); baggy sleeves (+1.2 px) gathered into rib cuffs; the body
  bloused 2 px each side over a 4-row hem rib at the torso's own width (it grows under arms in FRONT of the body, never over one
  behind it); hip length (hem 98.6); a thick crew neck as its own outlined part; two back folds. Round 2's rib had melted: its 1 px
  columns were clusters under MINCL 5, so it read as one grey row.
- **Raglan** (`raglan_dress`): oxblood `#4a1a1e` with heather-grey sleeves `#6a6a6c` (skin 0.085, sleeve band 0.110, nape lit edge
  62%). Round 2's panel lay between the seam and the neck (the waistcoat read); the sleeve colour now lies OUTSIDE the seam. The seam
  is a dark line from the neckline's side to the hanging arm's inner edge, then under the arm to the side seam, locked to the torso
  (placed by the arm frame by frame it drifted 1 px). A body-colour ring wherever a sleeve meets visible skin (not hands: lone ring
  pixels on an edge melted the arm's outline). Fuller sleeves front and back only (side on they covered the only fold strip).
- **Western** (`western_dress`): rust `#8a4a2a`, a buckskin yoke `#a8865a` with clear points, its edge lit over a dark seam line,
  pearl snaps `#d8d0c0` (2 px lit dots), a curved shirttail (`WEST_TAIL` 1.6/0.4 px; centre and width from the rig, `TAIL_HALF`,
  `TAIL_SIDE`); hem kept at 96.4.
- **Measuring changes** (narrower, to what each check describes; the installed tops still pass): night-pale's seam and fold lines
  use the dyed colour's own median (a two-tone piece's second colour pulled the piece median onto the white's deep seam); tool-depth
  leaves out a translucent smear pixel the garment frame draws in empty space (the rig's smear clip follows the silhouette).
- check.txt 68 PASS, 0 FAIL. Old caches: judge/_c2run/cache_tops_r2. Sheets: scratchpad `b4/r3_judge.py`; report: `b4/rep.py`.
- At install, src/clothes2.js `TOP_DEF` gets sweater `{top:'#9a4434'}`, raglan `{top:'#4a1a1e',top2:'#6a6a6c'}`, western
  `{top:'#8a4a2a',top2:'#a8865a',metal:'#d8d0c0'}`.

## Tops r3's result: the sweater and western installed, the raglan's last pass (Dec 12)

**The critic (r3 blind check):** SWEATER 6 and WESTERN 6, APPROVED (the sweater's night read from behind judged OK by eye); RAGLAN 5.5,
one last targeted pass, then lock its better version.

**Installed** (lock polish, tests only): the sweater's crew neck from behind is a rib roll with no outline of its own (at the male
axe wind-up N the outlined band read as a hood or a patch: `crew_neck` facing N, contour 0, a lit top row and a shaded underside); the
western's shirttail dips 3.2 px (`WEST_TAIL`, was 1.6; it shows at 1x and the rigid-torso check passes). `write_layers(['sweater',
'western'])` into spr/hd, 28 sheets plus packs; index.json HEAD's plus only those entries; `TOP_DEF` gets sweater `#9a4434` and
western `#8a4a2a` / `#a8865a` / `#d8d0c0`. Checks: judge/pl2_p1g_install_tops2/check.txt 54 PASS 0 FAIL; smoke off and on, test_hd,
test_pl2 ALL PASS (42), hd_index 0 errors; staged sheets equal a live cut (0 px).

**Raglan round 4** (judge/pl2_p1g_raglan_r4/, 40 PASS 0 FAIL; round 3's caches in judge/_c2run/cache_raglan_r3): the crew rib grown
from the visible skin (1 px), so the grey covers the whole shoulder top at rest and the seam starts at the rib; warm grey `#726a60`
sleeves in their own material `c2_rsl` (CAP 3: no lit stripe, the critic's "metal pauldrons"); side on no lit hem roll (it read as a
belt), the row held at base (`c2_topb`); the crew rib in the sleeves' grey, 2 px, parted from the panels and the seam by a body pixel
(a trim, not a band) so the nape's contact is lit along 100%; side on the panel-to-neck gap held at the body's deep step.
Not installed: the coordinator locks the better of rounds 3 and 4.

**The watering-can notes** (the coordinator asked): check.txt's `tool-parts` NOTE listed can W0-W2 (194-474 px) and strike W frames
on EVERY garment, the same counts whatever the garment. Cause: the base cache (judge/_c2run/cache/base_*.pkl, Dec 6 18:40) predated
the tool split by depth (91980c6b): its tool parts had the can and the club facing W in the FRONT part, where the installed shared
sheets and the current code put them in the BACK part. 474 = 237 px moved, counted in each part. No layer depends on it (a layer is
cut against the body layer A, unchanged), and tool-depth could only have shown a fault where a garment's pixels lay on those moved
pixels, which none did: nothing installed is affected. The base cache's tool parts are refreshed (A asserted unchanged; the old
pickles kept in judge/_c2run/cache_base_dec6); the notes are gone from the r4 report. Installed pieces' cached notes refresh when
next re-cut.

## The raglan LOCKED at 6 and installed: all ten everyday tops done (Dec 12)

Lock polish (tests only, the critic's first fix and the coordinator's notes): each sleeve a broken light-step plane on its top-left side
and one armpit pull, off the middle of the tube (`sleeve_form`: the plane 60-90% of the way from the bone to the edge, broken at the
elbow, in `c2_yokel`, the second colour's light step held; the pull a step down from the armpit up onto the sleeve); the crew rib back in
the body's colour (round 4's grey rib touched the skin at 0.042 by night and made three parallel lines by the neck), its dark seam
against the skin; the male's shoulder eased 1 px (`fuller_sleeves(ease=1.0)`). The nape's contact is again lit along 62% (passes the
60% line; FLAGGED under the threshold rule): a lit edge in the body's colour cannot count there, since oxblood's highlight by moonlight
is 0.156 against the hair's 0.08 (0.076 apart). Installed: `write_layers(['raglan'])`, 14 sheets plus packs, index HEAD's plus only
those; `TOP_DEF` raglan `#4a1a1e` / `#726a60`. Checks: judge/pl2_p1g_install_raglan/check.txt 40 PASS 0 FAIL; smoke off and on,
test_hd, test_pl2 ALL PASS (42), hd_index 0 errors; in game it draws from v2 with its first pick.

## Batch 3: bottoms and socks (planned Dec 12; the coordinator: go on after tops r3)

**The pieces** (wardrobe_body378.js ids, so the sheets are `pl2_bottom_<id>`): `skirt` (knee length; no def today, it keeps the look's
bottom colour), `pleated` (def `#3a4a3a`), `longskirt` (def `#4a3a4a`), `worktrousers` (bottom `#5a5a3a`, bottom2 `#3a3a28`), plus the
mini skirt's 1x note (the critic: a slight flare or 2-3 clear folds) and the socks.
- **Skirt and pleated**: the mini skirt's machinery (`skirt_shape_front`, `skirt_side`, `skirt_drape`, `lit_hem`, `hem_shadow`) with a
  length (to about the knee: the thigh is 9.4 px from the hip, so a hem near SKIRT_LEN 12-13) and its own OUTLINE (the batch note):
  the knee skirt an A-line flare that stands off the knees; the pleated skirt a straighter fall with the pleats as 3-4 vertical
  folds that fan with the stride, and a hem that zigzags 1 px at each pleat. Modesty as the mini's: the legs under it skin to the
  hips, no-underwear in every frame.
- **Long skirt**: to mid-calf. The front shape extrapolates the thigh past the knee, which is wrong when the knee bends (sit, the
  reach's kneel, the run): it needs the shin as well, a hull of the hips, knees and the hem over each shin, and seated the cloth over
  the lap and down the shins. Tool clips: what it adds past the legs yields to the hoe's and the pick's heads at the ground
  (`tool_clear`). The hardest piece; do it last.
- **Work trousers**: `trousers_dress` plus bottom2 patches on the knees (their own outlined part, lit top edge), a cargo pocket on the
  thigh's side, a double seam down the outside, and a fuller cut than the jeans (the outline).
- **Socks** (no layer: today's recolour of the base's leg slots, `wdPut2` in wardrobe378.js: ankle socks the ankle keys, crew the
  ankle and shin keys, knee socks those and the knee keys). On the v2 base the slots lie as bands: knee rows 105-109, shin 110-121
  (the lower leg and foot), ankle 113-115 (idle S; side on knee 105-111, shin 106-121). So socks already draw on v2; the batch checks
  them: a sock sheet (the base's keys recoloured as wdPut2 does, with each shoe kind and with the shorts, mini and short shorts), drift
  (the bands are the base's, so 0), the night read against the skin, and the crew band's top edge against a shoe's top.

## Batch 3 round 1 (Dec 12; judge/pl2_p1g_bottoms_r1/, local; not installed)

- **Code**: the mini's machinery takes a cut (`skirt_cfg`: len, flare, flare_side, drop, flare_front, kind; the defaults are the
  installed mini's, which cuts byte-identically). `KNEE_SKIRT`, `PLEATED` (four knife pleats, each notching the hem), `MINI2` (the mini's
  1x note: three folds with lit ridges, flare +0.4; gid `miniskirt2`, for judging only). A non-mini hem sits at its share of the TRUE
  thigh (`THIGH_LEN` 9.4) plus a fall past a foreshortened knee (`KNEE_FALL`): seated facing S the knee skirt had run down the shins.
  `worktrousers_dress` (the trousers' make with `crease=False`, legs grown 1 px each side, knee patches `trouser_patch` in bottom2,
  cargo flaps, back-pocket flaps).
- **First picks**: bare legs make every mid value fail from behind on the male (the legs' backs are the skin reference), so the skirts
  are dark: `#2e2228` (0.088) and `#2a2030` (0.089). Work trousers `#5a5a3a` / `#3a3a28` (0.144).
- **Socks** (a finding, sent for a ruling): the recolour of the base's slots gives a few-pixel ankle band and a ragged knee top, and no
  line parts a sock from the skin at night (0.056-0.075). Proposed: socks as their own v2 layers (a part on the shin, a ribbed top,
  outlined against the leg), which needs the socks' wardrobe entries to get a layer (they are `v:'none'`, `layer:null` today).
- check.txt 104 PASS, 0 FAIL. Sheets: scratchpad `b4/b3_judge.py`, `b4/socks.py`; report `b4/rep3.py` / `rep3b.py` (BOTTOMS +=
  the new ones, so no-underwear runs every top over them).
- **Still to do in batch 3**: the long skirt (a hull of hips, knees and the hem over each shin; seated over the lap and down the
  shins; `tool_clear` at the ground), and the socks once ruled.
- Flagged (the final polish list): the mini's night gap 0.082.

## Batch 3 round 1's result: the work trousers installed (Dec 12)

**The critic: batch 5.5**, modesty clean everywhere. WORK TROUSERS 6, APPROVED. Knee skirt 5.5, pleated 5, miniskirt2 5: none approved.
Root cause: the near-black first picks that bare legs force at night erase all form; at 1x the knee and pleated skirts are twins, both
black shapes at night (the grey test colour shows the art underneath is sound). The coordinator: miniskirt2 is DROPPED (its folds read
as noise and it doesn't beat the installed mini, which stays byte-unchanged); the skirts go to round 2 (below).

**The work trousers' lock polish** (the critic: at 3x the knee patches were dark rings, so at 1x they read as holes or dirt, STANDARD 4
"a ring reads as a 0"):
- Each patch is FILLED: its own part with no outline (contour 0), the second colour held at its base step (`c2_patch`), its top edge
  the second colour's light step held (`c2_patchl`), a rounded square (a superellipse, 6 x 6 px front on), and under it, down and right,
  the leg a step darker (its small shadow, the light from the top left). A piece of a patch under 4 px as it shows (a hand swung across,
  the run's tucked shoe) is dropped: the run S0 on him left one lone lit-edge pixel (speckle).
- DECISION (for the coordinator): the second colour's first pick is a tan duck `#8a7a50`, not the wardrobe's `#3a3a28`. On the dark pick a
  filled patch read as a dark smudge (dirt again), and its lit edge (the dark colour's light step, (81,79,57), even its highlight
  (105,103,78)) sat UNDER the olive leg's own light step (121,119,80), so no edge showed. A lighter patch reads as cloth at 1x and its lit
  edge shows. src/clothes2.js `BOTTOM_DEF` gives it (flag on only). Reverting is one string there and in `DEF`.
- Night 0.098 (round 1's 0.144: the tan patches lift the median; line 0.08, not within 5%). The patch touches the hand seated facing S
  (0.023, a trim, a NOTE).
- **Installed**: `write_layers(['worktrousers'])`, 14 sheets `pl2_bottom_worktrousers[_<group>]_<m|f>` plus packs; index.json is HEAD's plus
  only those 14 entries (`idxmerge.py`: added 14, nothing else differs). Checks: judge/pl2_p1g_install_worktrousers/check.txt 39 PASS 0 FAIL
  (lock_3x.png, lock_1x.png: round 1 beside the lock); smoke off and on `state [32,true,true] ERR []`; test_hd ALL PASS; test_pl2 ALL PASS
  (42); hd_index 0 errors. In game with `?hd=1` alone a look in the shirt and work trousers draws from v2 (layers base, shoes_shoes,
  bottom_worktrousers, top_shirt, hair; the def reads `#5a5a3a` / `#8a7a50`).
- Round 1's caches of the four bottoms are kept in judge/_c2run/cache_bottoms_r1 (old beside new).

## Engine fix: tall boots really drawn over the bottoms on v2 (Dec 12)

Found while checking the skirts against tall boots: commit 6e84dc84 reordered only `pl2Layers`' list, but `pl2Compose` composes
through wardrobe378's `wdComposeRows`, which walks `wdLayers`' order (each item's z, WD_Z: shoes 20 under bottom 30). So in the game
wellies and riding boots were still composed UNDER the bottoms (trousers over the welly's top, a shorts' bared skin over a boot's top).
Measured on the in-game composite (scratchpad `b5/boot_order.js` + `order_votes.py`, the look dyed so the boot and the bottom part by
colour, at every pixel where the two orders differ): before the fix the shorts and wellies at sit N read 46 of 51 as boots-under; after,
trousers + wellies 11557 to 4, mini + riding boots 1853 to 1, short shorts + wellies 959 to 0 as boots-over.
- src/clothes2.js: while a v2 compose runs (`wdComposeRows` with `o.v2`), `wdLayers` returns the same order as `pl2Layers` (`tallOrder`).
  Today's path (no `o.v2`) keeps its order; nothing runs without `?hd=1`.
- The skirts (`skirt`, `pleated`, `longskirt`) are tagged `overBoots`: with one worn, a tall boot keeps its slot's place under it (a
  skirt hangs over a boot's top). They have no v2 art yet; their layers will carry no bared skin a boot can lie under (round 2 below).
- test_pl2 checks the order the composer uses (`c2V2Order`), not only the list, and that a skirt stays over a tall boot.
- Checks: smoke off and on `state [32,true,true] ERR []`, test_hd ALL PASS, test_pl2 ALL PASS (42).
- Consequence: every boot-gap reading (shoes rounds 2-4) assumed the boots over the bottoms, which is now what the game draws.

## Batch 3 round 2: the skirts (Dec 12; judge/pl2_p1g_bottoms_r2/, local; not installed)

The coordinator's approach: keep the dark night-safe base (`#2e2228`, `#2a2030`), carry form with HELD lines (LESSONS shoes r3). miniskirt2
is dropped (its code, DEF and LOOKS entries removed); the installed mini cuts byte-identically (checked against spr/hd after every change).
- **New materials**: `c2_botg` (the bottom's highlight step held) and `c2_botl` (its light step held), MINCL 1 (each line one pixel a row,
  `row_line`, so 8-connected and never melted); a line piece a part in front cuts to under 3 px is dropped (`keep_shown`, `front_of`).
- **Pleated** (`PLEATED`: len 12.0, a straight box fall, the hem `hem_out` 1.4 px past the hips): four knife pleats, each ONE unbroken
  1 px lit edge in the highlight beside its dark fold, from under the waistband to the hem; the notches 2 rows deep front and back (never
  through the cloth that covers the base's shorts). Side on four pleats spread across the width (the hanging arm hid round 1's three over
  the near thigh) and no notches (four 2-row notches across the narrow side read as a fringe; a 1-row one bared a single leg pixel).
- **Knee skirt** (`KNEE_SKIRT`: len 16.4, `hem_out` 3.0: the A-line front on, narrow at the waist, the hem 3 px past the hips): one lit hem
  edge (the highlight held) and a lit side plane (`cone_plane`: the cone lit from the top left, a light-step band from 14% to 36% of each
  row's width, widening with the flare; a rim along the left outline hid behind the hanging hand). A length past the thigh hangs straight
  down from the knee (front on the hem had been clipped at the knee). The flare yields to a tool grown 3 px (the strike's weapon at the hip
  from behind kissed it); a hem flares at most 1 px a row (`flare_slope`: a stride's foreshortened thigh made a 1-2 row spike).
- **Lengths and outlines at rest** (outline.txt): hem rows front on mini 105, pleated 107, knee 111 (side on 106-107, 109, 113); widths
  24, 29, 31; pixels of one silhouette more than 1 px from the other's: mini/pleated 24-42, pleated/knee 58-105, mini/knee 101-183.
- **Over tall boots** (the skirts are `OVER_BOOTS`; the engine fix above): the skirt's cloth covers everything the base's shorts drew
  (`skirt_dress` cover), so its layer needs no bared skin and `skirt_trim` leaves the skin it only re-shaded to the base (a skin pixel
  hiding the base's shorts stays); the hem shadow falls on the thighs only. `boot_hem`: where a tall boot's TOP (its cached layer) lies two
  rows under the hem with one row of leg between, the hem drops a row there (a garter otherwise). New report lines `boot-under` (no skin
  of the skirt's layer on a boot) and `boot-gap ... over` (no 1-row sliver), held frames PASS/FAIL, fast frames NOTE.
- **Checks**: check.txt 64 PASS, 0 FAIL (no-underwear every top over every bottom; night: knee 0.088, pleated 0.089, unchanged by the lines).
  Sheets: scratchpad `b5/b5_judge.py`; report `b5/rep5.py`; boot readings `b5/gaps.py`. Round 1's caches: judge/_c2run/cache_bottoms_r1.

## Batch 3: the socks as their own v2 layers (Dec 12; the coordinator's ruling; same folder; not installed)

- **Art** (`sock_dress`, GARMENTS `socks_ankle`, `socks_crew`, `socks_knee`, slot `socks`, sheets `pl2_socks_<ankle|crew|knee>`): each sock its
  own part over the leg from its top down over the foot (the shoe covers it), the leg's own outline; the top a straight line across the
  shin that the renderer outlines against the leg; under it the lit edge (the highlight held, `c2_sockl`: on a dark sock the light step
  sat 0.03 over the fill by moonlight), a 2-row band held at the base step (`c2_sockb`: lit by the shin's normal, seated facing S where the
  band is all that shows, it sat on the shaded skin's value) and a rib row (`c2_sockr`). Tops (`SOCK_TOP`, a share of the screen shin from
  the knee): ankle 0.50, crew 0.33, knee 0.11 (min 1 px): the chibi shin shows 6.4 rows over the plain shoe, so the tops step 1.5-2 rows.
  Seated facing S the knee comes toward the camera and the shin shortens on screen: all three show as the band alone there.
- **Keys**: drawn in the ankle band's v2 keys (`MATS` 'ankle'), which wardrobe378's wdMaps2 already maps to the socks' colour (any sock
  worn); `recolour` maps the ankle slot onto the colour's CLOTH ramp, as the game does. `sock_fill`: the layer carries every pixel of the
  sock as it shows (a layer is cut from what differs, and pixels equal to the base's own ankle band went missing); `sock_trim`: it keeps
  only its ankle-key pixels (the knee or shin skin it re-shaded beside the top would turn sock-coloured in the game for a knee or crew sock).
- **Engine** (src/clothes2.js, ?hd=1 only): where a worn sock item's sheet `pl2_socks_<id>_<m|f>` exists, `pl2Layers` and a v2 compose's
  `wdLayers` add the sock layer at WD_Z.socks (under the shoes), and `wdMaps2` maps every other layer as if no sock were worn, so the
  base's leg bands stay skin under the sock. Without the sheet nothing changes (today the bands are recoloured, as before). test_pl2 checks
  both (a stand-in sheet entry). At install: `SOCK_DEF` `#1e2434` as the sock items' def (flag on only), then an in-game check.
- **First pick** `#1e2434`, a dark navy (`sock_night`: the sock's fill, its lit edge and outline left out, against the skin within 3 px;
  0.086 ankle and crew, worst seated facing S, 0.146 knee); navy `#262c40` fell to 0.073 there (the shin above lies in the lap's shadow).
  The slot's cream `#e8e0d0` is 0.013-0.014 (a NOTE: the outline at the top parts it). Cloth-drift: the sock's 2 rows over each planted
  shoe on the planted clips (172 comparisons). judge/pl2_p1g_bottoms_r2/check_socks.txt 65 PASS, 0 FAIL; socks_3x.png (round 1's band
  recolour above the layer, same colour), socks_1x.png (under the short shorts, the mini, the pleated and the knee skirt).

## Batch 3: the long skirt (Dec 12; same folder; not installed)

- `LONG_SKIRT` (len 22.0, `hem_out` 2.0, kind 'long'; GARMENTS `longskirt`, first pick `#22222e`, a cool dark slate apart from the two wines:
  night 0.093; the wardrobe's `#4a3a4a` was 0.045 from behind): front on, past the thigh the hem point follows the SHIN (a share of its
  true 9.0, `SHIN_LEN`), and the polygon takes each knee's outer point too, so a bent knee never pokes out; side on the hull takes the
  knee points and each hem point down the shin, unclipped to the legs (the cloth spans between the shins in a stride; seated it drapes
  over the lap and down the shins). The knee skirt's lit hem and cone plane. What it adds past the legs and torso yields to a tool grown
  4 px front and back (3 left a 1 px gap at the hoe's hit from behind); `hem_out` 2.6 came 1 px from the hoe's clods from behind.
  `OVER_BOOTS` (cover, `skirt_trim`, `boot_hem`): boot-under and boot-gap pass under both tall boots.
- Outlines (outline.txt): hem rows front on 117 (side on 119) against the knee skirt's 111 (113); knee/long 90-137 px apart.
- The installed mini and the knee and pleated skirts cut unchanged by the long skirt's code (0 px). Round 2's skirt caches:
  judge/_c2run/cache_bottoms_r2.
- **The folder is complete**: judge/pl2_p1g_bottoms_r2/ (1.6 MB): brief.txt, check.txt (all six pieces: 122 PASS, 0 FAIL), strip, old/new,
  pieces, over_boots, socks, outline. Built by scratchpad `b5/b5_judge.py`; report `b5/rep5.py JUDGE skirt,pleated,longskirt,socks_ankle,
  socks_crew,socks_knee`.
- **At install** (after the critic): `write_layers` of the approved pieces (the socks' sheets are named `pl2_socks_<kind>`), the index HEAD's
  plus only those; src/clothes2.js `BOTTOM_DEF` skirt `#2e2228`, pleated `#2a2030`, longskirt `#22222e`, and the sock items' def `#1e2434`
  (flag on only); then smoke, test_hd, test_pl2, hd_index, and an in-game check of a skirt over wellies and of each sock (`b5/boot_order.js`).

**Lessons from batch 3**: moved to LESSONS.md (People, the P1g b3 rows, Dec 12), with the lock's and round 3's.

## Batch 3 round 2's result: four pieces installed behind ?hd=1 (Dec 12)

**The critic: batch 5.5**, modesty clean (36,288 frames), the long skirt drapes cleanly over boots and shins. APPROVED: pleated 6, knee
skirt 6, crew sock 6, knee sock 6. NOT approved: long skirt 5.5, ankle sock 5.5 (round 3 below).

**The lock polish** (tests only; judge/pl2_p1g_install_bottoms/lock_3x.png sets round 2 over the lock):
- *Pleated, side on* (four evenly spaced parallel lit lines read as pinstripes): the pleats fan from the waist (`PLEAT_FAN` 0.7: their
  tops drawn in toward the middle) and each fold beside its lit edge is the deep step held (`c2_botd`, new: the bottom's deep step, CAP
  and FLOOR 1, MINCL 1). Front and back unchanged (0 px).
- *Knee skirt* (one tone plus a side shade, STANDARD 10b): two held folds from the hips down to the flare (`flare_folds`, `KNEE_FOLDS`
  front and back, `KNEE_FOLDS_SIDE` side on, one either side of the hanging arm): a lit ridge in the light step held (`c2_botl`) with its
  crease right of it in the deep step held. The flare gathered in the last rows (a bell): front on the polygon now runs fitted over the
  hips to the torso's foot (`KNEE_HIP`, under the hands) and then one straight line out to the hem, so what shows under the hands is
  one slope.
- *Knee and long skirts, walk S2 and run S* (a pointed corner at the hem's lower left, a torn flap): `hem_round`: from each leg's column
  at the hem outward the hem's lowest row stays level or rises (a stride's slanted hem keeps its lowest point over the forward leg), and
  a corner it cut is rounded (its outer column a row shorter). The legs' hem columns come from `skirt_shape_front` (`F._hem_tx`).
- *Knee sock* (at 1x a knee sock and a shoe read as a boot): one straight lit row across the sock just over the plain shoe's top
  (`over_shoe`: the row over the median of the shoe's top under the leg, from its cached layer; where the shoe stands higher, its tongue
  covers the row; following each column's top it broke into a two-row staircase), the sock's highlight held (`c2_sockk`; the light step
  sat among the sock's own lit pixels and did not show). Knee socks only (`SOCK_ANKLE`): the approved crew sock cuts byte-identically.

**Installed**: `write_layers(['skirt', 'pleated', 'socks_crew', 'socks_knee'])` into spr/hd (56 sheets `pl2_bottom_skirt*`,
`pl2_bottom_pleated*`, `pl2_socks_crew*`, `pl2_socks_knee*`, plus their packs); the staged sheets equal a live cut (0 px); index.json is
HEAD's plus only those 56 entries (`idxmerge.py`; the hair worker's beard entries in the working index left out). src/clothes2.js:
`BOTTOM_DEF` skirt `#2e2228`, pleated `#2a2030`; `SOCK_DEF` crew and knee `#1e2434`, set on the wardrobe's own sock items (`WD.cats.socks`,
wardrobe378.js: they are not art items), flag on only. test_pl2's sock check now takes the knee sock's sheet out while it measures "no
sheet" (it assumed none was installed). Checks: judge/pl2_p1g_install_bottoms/check.txt 90 PASS 0 FAIL (no-underwear every top over every
bottom 31,104 frames a body; boot-under and boot-gap under both tall boots; night knee 0.088, pleated 0.089, socks 0.086 / 0.146); smoke
off and on `state [32,true,true] ERR []`; test_hd ALL PASS; test_pl2 ALL PASS (43); hd_index 0 errors. In game (`?hd=1`, the bottom dyed
apart, scratchpad `b6/votes2.py`): the knee skirt over wellies reads 3671 to 0 as the skirt over the boot; knee and crew socks draw as
their own layers under the shoes and the items carry the navy def. The judged round 2 caches of all six pieces are in
judge/_c2run/cache_bottoms_r2j.

## Batch 3 round 3: the long skirt and the ankle sock (Dec 12; judge/pl2_p1g_bottoms_r3/, local; not installed)

- **Long skirt** (the critic's first fix, blocking): side on one straight A from the waist to a hem `hem_flare` (2.6) px further off each
  shin, front and back (`LONG_SKIRT`; the hull's hem points), 23 px across against the knee skirt's 18-19 (round 2: 18). What it adds past
  the body keeps 2 px off every tool side on (the meet check). Its own hem and light (`long_marks`): a faced hem (two rows in the deep step,
  `c2_botd`, under a lit seam line in the light step), the lit plane along the lit side's edge (`LONG_PLANE`: 5-19% of the row front on,
  3-16% side on; centred it read as the gap between two trouser legs), long creases from the thighs to the band (`LONG_CREASES`: three front
  and back, two side on).
- **The watering-can note was real**: at round 2 the hull's straight edge from the waist covered the can's body held at the far hip, so the
  tool split moved 19-20 px of it (can W0 and W4). With the tool yield the note reads 1-2 px (the outline doubling every skirt shows). The
  can's body is behind the legs at W0 and W4 in every look, bare legs included (tools_2x.png).
- **Ankle sock**: `SOCK_TOP` ankle 0.62 (was 0.50): its top 1-1.5 rows over the plain shoe's, 2.5 rows under the crew's. Its fill under the
  lit edge is held at the shadow step (`c2_sockr`): seated facing S the few lit-side pixels beside the shoe sat 0.058 from the shaded shin
  by moonlight; now 0.199. Found on the way: the lowered top lies under the base's own ankle band, and the band's pixels the frame
  re-shaded over it took the sock's colour in the game (a 3-4 px fringe over its top, sit S): `sock_trim(L, F, A)` leaves those to the base
  (ankle keys in the base too, outside the sock parts, not its outline), for the socks in `SOCK_LOW` only (the ankle sock). Tried on all
  three, it also took legitimate pixels of the crew and knee socks in a few run and reach frames (the parts' masks don't hold every pixel
  the render gives the sock): the installed crew and knee socks cut byte-identically.
- check.txt 58 PASS, 0 FAIL (night long 0.106, ankle 0.199). Sheets: scratchpad `b6/r3_judge.py`; report `b5/rep5.py pl2_p1g_bottoms_r3
  longskirt,socks_ankle`. The judged round 2 caches: judge/_c2run/cache_bottoms_r2j.
- At install (after the critic): `write_layers(['longskirt', 'socks_ankle'])`, index HEAD's plus only those; src/clothes2.js `BOTTOM_DEF`
  longskirt `#22222e`, `SOCK_DEF` ankle `#1e2434`.

## Batch 3 LOCKED (Dec 12): the long skirt (6.5) and the ankle sock (6) installed behind ?hd=1

The critic's round 3: LONG SKIRT 6.5 and ANKLE SOCK 6, both APPROVED; with the knee skirt, pleated skirt, crew and knee socks installed
earlier, batch 3 is complete. The lock polish (tests only; judge/pl2_p1g_install_bottoms2/lock_3x.png sets round 3 over the lock):
- *Ankle sock* (the critic's first fix: at the shadow step its band read as the shoe a row taller and vanished at night): the band under
  the lit edge held at the base step (`c2_sockb`), and its top up to 0.55 of the shin (`SOCK_TOP`; 0.62 left no row between the lit edge
  and the shoe), so one row of mid navy shows over the shoe: the outline, the lit edge, a navy row, the shoe. Its top is about 2 rows under
  the crew's. Night 0.087 (the margin spent, not within 5% of the line).
- *Long skirt*: a step lighter first pick, `#2e2e3e` (`#22222e` sat near its outline's value, so its creases and outline vanished at 1x:
  a flat cut-out); night 0.089 (`#323244` 0.085 and `#363648` 0.081 come within 5% of the line). Front and back its hem wider than the
  knee skirt's (`hem_out` 4.6; 31 px was under the knee's 33), the side line straight from the hips (`KNEE_HIP`) to the hem, the knee
  points kept only where they stand outside it (with the wider hem they bent the line in: a bell). Side on, straight lines from the
  waist's front and back to the hem's, the hem at least `hem_min` (19) px across about its middle, and the cloth over the legs where the
  hull reaches them kept: the run's flight keeps its A (the hull followed the legs and read as trousers) and the walk's forward shin no
  longer makes a lump at the hem's front.
- Installed: `write_layers(['longskirt', 'socks_ankle'])`, 28 sheets plus packs (`pl2_bottom_longskirt*`, `pl2_socks_ankle*`), the staged
  sheets equal a live cut; index.json HEAD's plus only those 28; src/clothes2.js `BOTTOM_DEF` longskirt `#2e2e3e`, `SOCK_DEF` ankle
  `#1e2434`. Checks: judge/pl2_p1g_install_bottoms2/check.txt 58 PASS 0 FAIL; smoke off and on; test_hd; test_pl2; hd_index 0 errors; in
  game the long skirt over wellies reads 12021 to 0 as the skirt over the boot, and the ankle sock draws as its own layer under the shoe.
  The judged round 3 caches: judge/_c2run/cache_bottoms_r3j.

## Batch 4 round 1: the one-pieces and the outers (Dec 12; judge/pl2_p1g_outers_r1/, local; not installed)

**How they are built** (clothes2.py, "batch 4"): each reuses the machinery as it stands and then moves its materials to its slot's keys
(`remap`).
- A one-piece (slot top: `ONEPIECES` dress, nightgown, robe, pinafore) is a bodice (the tops' helpers, in c2_top; `bodice`: the armpit
  pulls, her bust at the mid step, the folds side on, and side on one crease down the back in the deep step held for the pale rule) over a
  skirt from the waist (the skirt machinery in the bottom's materials, moved to the top's: `BOT2TOP`; new held lines `c2_topg`, `c2_topl1`).
  It is worn with no bottom (the wardrobe's `onepiece` flag): its skirt covers everything the base's shorts drew (skirt_dress's cover), the
  legs under it skin. no-underwear now runs each one-piece ALONE on the base (shorts and undershirt), and over every bottom.
- An outer (slot outer: the wardrobe's `extra`, `outer2` and `metal` keys; sheets `pl2_outer_<id>`; WD_ORDER 50) is drawn as a top over the
  base and moved to its keys (`TOP2OUT`; a coat's skirt `BOT2OUT`; materials `c2_out*`). Its layer carries NO skin (`noskin`): an outer never
  bares skin, so it never paints the base's skin over a top's sleeve; what it leaves open (a cardigan's front, a vest's armholes and V, an
  open shirt's fronts) is left as the base's undershirt, no key of its own: a hole in its layer where the top shows. The skin its frame only
  re-shaded is left to the base (cloth-fit and tool-depth count it as the trim). A new check `outer-keys`: every pixel of every frame in
  its own keys, so drawn over any top and bottom an outer can only cover them (modesty follows from the tops' and bottoms' own checks).
- `hair_rim`: facing N, where a sleeve rises beside the head (the wind-ups) or a collar meets the nape, a lit edge in the highlight held
  (no mid or dark cloth clears the default hair by 0.08; ruling 1's lit-edge rule). `ring_second`: wherever a second colour meets the skin,
  its pixel beside the skin turns the main colour (the raglan's lesson; the band rule), so the robe's gold cuffs and collar and the
  pinafore's blouse never border the skin. `lone_fix`: a lone fill pixel takes its neighbours' colour (the speckle check).
- The long pieces take the long skirt's lock (`hem_min`: straight lines from the waist to a hem at least that wide side on; front on a
  straight A from the hips): nightgown, robe, long coat, trench, raincoat. They are `OVER_BOOTS`, with the pinafore (its hem reaches the
  boot tops); boot-under and boot-gap run on them.

**The pieces and their outlines** (the batch note: the outline changes per garment):
- dress: a fit-and-flare above the knee (`DRESS`, the knee skirt's kind: its folds and lit hem), puffed short sleeves, a soft scoop.
- nightgown: ankle length with no waist seam (`no_waistband`), full sleeves gathered into rib cuffs, a high gathered collar (the neck roll).
- robe: mid-calf, wide sleeves with cuffs, a wrap front edged in the second colour from the left of the neck to the right hip and down, a
  sash with a knot and tails (`sash`, its own part over the skirt), the collar at the nape.
- pinafore: a pleated skirt to under the knee and a bib with straps (crossed on the back) over a blouse in the second colour (short puffed
  sleeves, a rounded collar).
- jacket: a bomber, the body bloused over a rib waistband, rib cuffs, a big collar, a zip line.
- cardigan: open down the front (the top shows), a lit button band with three buttons, rib hem and cuffs, hip length.
- long coat: mid-calf, a wide collar, one row of buttons on a placket line, fuller sleeves with cuffs.
- vest: sleeveless (the top's sleeves show), a deep V, buttons.
- open shirt: a shirt worn open over the top, its fronts hanging apart, its collar, sleeves rolled to the forearm.
- overalls: a bib and straps over the top (crossed on the back), the trousers' legs, a bib pocket, the strap buttons.
- barn coat: boxy to the hips, a corduroy collar in the second colour, patch pockets with flaps, a placket line, cuffs.
- puffer: the body 2 px fuller each side and fuller sleeves, baffles every 3.6 rows (a deep seam under a lit row), a stand collar.
- trench: mid-calf, double-breasted metal buttons, a belt in the second colour with a metal buckle, wide lapels.
- apron: a bib and a skirt panel down the front with a pocket, a strap round the neck, ties with a bow at the back; side on a strip
  proud of the front.
- peacoat: to the upper thigh (the mini's machinery), double-breasted metal buttons, wide lapels.
- shawl: a knit shawl over the shoulders, its front panels' lower edge a shallow V, open at the neck, a point down the back, a fringe in
  the second colour, the knit's rows.
- raincoat: long and full, the hood down at the back, snaps down a placket line, one unbroken highlight line down the lit side (a
  rubberised cloth's shine).

**First picks** (`DEF`, each by the night check; npick script: scratchpad `b6/npick_all.py`): dress `#221a24` (0.100), nightgown `#4a5a6a`
(0.140), robe `#2e1e26` / gold `#c8a860` (0.091), pinafore `#2a3a5a` / blouse `#2a2228` (0.088), jacket `#5a2626` (0.195), cardigan `#6a3a3a`
(0.122), long coat `#4a3a30` (0.180), vest `#4a3a2a` (0.182), open shirt `#4a5a6a` (0.093), overalls `#28324e` (0.090), barn coat `#6a4a2a` /
`#2a1e16` (0.153), puffer `#7a2e26` (0.174), trench `#8a7450` / `#5a4830` / brass (0.092), apron `#2e2a26` (0.113), peacoat `#2a2e3a` / brass (0.205),
shawl `#262030` / `#8a7a6a` (0.154), raincoat `#9a7a24` (0.089). What forced them:
- With bare legs (the dress, the pinafore) or seen from behind on him (the nape and hands the skin), mid values sit on the skin's value, so
  those are dark. The wardrobe's pale defaults (nightgown `#cfc6b0`, trench `#a08a60`, raincoat `#b08a2a`, shawl `#c8b89a`) fail the night gap.
- A long sleeve raised beside the head at the wind-up from behind meets the hair: a dark piece passes only with `hair_rim`, and a near-black
  piece's own highlight is too dim for it (the robe's rim is in its gold trim). A mid red with a collar from behind passes both.
- The pinafore's blouse was cream (the wardrobe's), and it failed the area gap (0.005) and the band rule. With short puffed sleeves and a
  ring of the main colour where it meets the skin, it still fails the area gap unless dark. A two-colour one-piece whose second colour
  covers the arms has to be dark in both colours.
- The open shirt's rolled sleeves bared the forearms from behind and no colour cleared both the skin and the hair: full sleeves now.
- FLAGGED (within 5% of a line, the threshold rule): the puffer's lit edge at the hair contact from behind, 63% (line 60%); the
  nightgown's 63% (it also passes by value, 0.088).

**STATE AT HANDOVER (Dec 12, context ran low; RESOLVED by the fixes below, the folder rebuilt and sent).** judge/pl2_p1g_outers_r1/ is built (1.5 MB: strip_1x_* and _2x,
piece_<id>_3x.png for all 17, motion_*_2x.png, over_boots_3x.png, pale_whites_night.png, check.txt). check.txt is 331 PASS, 21 FAIL; fix
these first, then rerun and write brief.txt. Scratchpad: cut with `C.run(C.ONEPIECES + C.OUTERS)` (11 min); report in three parts with
`b6/rep_b4.py a|b|c ...` (merge check_a/b/c into check.txt); sheets with `b6/b4_judge.py`. The failures:
- speckle: the robe (rod W8/E8, 1 px), the pinafore (1-2 px in many frames, idle S included). Find the lone pixel (it may be bared skin,
  not cloth: lone_fix only looks at the piece's own keys).
- no-clip (arms), outline over the body under 90% in a few frames: robe m (run S2, S5), pinafore (spellcast S4; m axe/pick/hoe S),
  puffer m (run S0, S3), shawl (walk N3/N7, can N0, strike N3-N5). The fuller sleeves and the shawl's edge sit against the arm's outline.
- cloth-drift: pinafore walk W7/E7 1 px; trench rod S7 2 px; peacoat rod S7 3 px; apron walk W2/W3/W6/W7 1 px (the side strip); shawl 0
  comparisons: `rigid_region`'s cover list counts every `scarf_*` part as a cover, so the shawl's own `scarf_over` part is taken out.
  Give the outer branch its own cover.
- boot-gap: the pinafore over wellies, reach E3 (f) and W3 (m), 3 px.
- night-pale (ruling 2) on the one-pieces: the dress (m idle W0, walk W2), the nightgown, the robe and the pinafore (from behind and side
  on): no fold shadow on the torso. Facing N add held back creases (the tops' back folds); side on the bodice crease is hidden by full
  sleeves, so put it where they leave the torso.
- DECISION (for the coordinator): outers are worn over a top, so the pale rule is reported for them as a NOTE, not ruled. They cannot read
  as unclothed, and outer-keys proves they carry no skin.
- At install (later): src/clothes2.js tags the long one-pieces and coats `overBoots` (the OVERBOOT loop covers only bottoms today), and
  `tallOrder` tests an overBoots top or outer as it tests the bottom; test_pl2 covers it. Each piece gets its first pick as its def.

## Batch 4 round 1: the 21 FAILs fixed, the folder sent (Dec 12; judge/pl2_p1g_outers_r1/, local; not installed)

**The coordinator's ruling (the open question):** for the outers the pale-dye rule (ruling 2) is a NOTE (an outer is always worn over a
top and carries no skin, which outer-keys proves); ruling 2 applies in full to the four one-pieces. The report already printed it so.

**What each FAIL was and the fix** (every cause found in the composite first; the installed pieces cut byte-identically, 1,248 frames
checked, rigid keys unchanged):
- *Tooling.* `garment_task` is split into `cut_frame(gid, body, fac, clip, i, rb, full=False)` (byte-identical): one frame cut exactly as
  the run cuts it, for live probes (scratchpad `b7/h.py`: live cuts, drift, speckle, pale, night and look views).
- *Speckle (robe, pinafore).* Not cloth: bared skin. `skirt_trim` (the OVER_BOOTS rule) dropped every re-shaded skin pixel, the arm's too,
  so a puffed sleeve's 2 px cast on the arm lost its lower pixel. `skirt_trim(legs_only=True)` for the one-pieces keeps the skin where an
  upper-body part (arm, hand, neck, head, torso, bust) is on top; the legs and an outline `extract` paints into empty space are trimmed as
  before (keeping only the legs' trim put that outline over a boot: boot-under, 1 px). `lone_fix(B, keys, A)` also mends a lone skin
  pixel the garment changed (its own ramp's neighbours, then any skin slot's: a 'skin' key the shorter sleeve bared inside the base's
  wrist band, which the game maps to a cuff's colour, so it is a real speck; else the outline its 4-neighbours have).
- *Arms, outline over the body under 90% (robe, pinafore, puffer).* The renderer's despeckle melts an arm's outline pixel whose outline
  neighbours lie in another material (a cuff, the blouse's sleeve, the hand out of a wide cuff). `arm_outline_fix(F, B)` after the render
  paints every arm pixel over a deeper body part its ramp's outline step (STANDARD 8), and for batch 4 the arm check reads the frame that
  ships (B), not the raw render. Can-fail `arm-outline-can-fail`: the robe on him, run S2, raw 17/20, shipped passes.
- *Arms (shawl).* It lay at z 45.5, OVER the arms (45), hid most of the arm's edge from behind, and the base's own single unlined corner
  pixel read as 1 of 3. `SHAWL_Z` 44.5: under the arms, over the torso and bust, as its comment always said.
- *Cloth-drift, shawl 0 comparisons.* `rigid_region`'s outer branch has its own cover (arms, hands, head, ear, hood, skirt): its own parts
  are its region, never a cover. It then measured real drift, all fixed: the knit rows and the fringe on the screen's rows and columns
  (now locked to the torso: rows from 72 + cdy, the fringe's parity from the neck); its normal map on the screen's row 80 (rides the
  torso); its mask cut 1 px round the head, the hands and the whole tool (the head's tilt moved its lit top; the hands changed its step
  clusters, which the renderer's cluster melt flipped far from them; the tool cut showed the axe's hidden haft as a column of the top down
  the back). The shawl lies inside the torso, so none of those cuts is needed. Can-fail `cloth-drift-outer-can-fail`.
- *Cloth-drift, side on (pinafore W7/E7, apron W2-W7).* `local_xy`'s Y is the screen's row WITH the bob, so `Y >= 82.0` sat on a fixed
  screen row while the body bobbed. Every batch 4 side-on row now rides F.dy (pinafore bib, robe front edge, overalls bib, apron strip,
  shawl, barn coat box), and the raincoat's shine starts on the torso's row.
- *Cloth-drift, trench and peacoat rod S7.* The lapels yielded to the rod (`tool_yield`), which at z 53 is drawn over every collar in the
  rig and stacked over the layer in the game: the cut moved the lapel's tip, and the bust's visible clusters with it. `tool_yield(F,
  below=YIELD_Z)` (46; every collar part is 42-45) yields only to a tool deeper than the collar; batch 4 uses it, the installed tops keep
  the old call. Also the drift key for the one-pieces and outers takes the bust's mask and normals (`bust_key`): the bust is a soft part
  the rig poses on its own, so a frame is compared with the first that has the same torso AND bust. (Added while chasing these, before the
  yield was found to be the cause; kept because it is what "the same body shape" means. It can only make fewer comparisons on her body.)
- *Boot-gap (pinafore over wellies, the reach's half-kneel).* The cloth over the sliver was the bodice bent over the thigh, not the skirt
  part `boot_hem` extends. `boot_hem(F, m, above=...)`: for the one-pieces (cfg `hem_torso`) the whole torso is hem too, and the outline
  bolden doubles under it; the hem drops over the sliver. His reach W3 keeps 1 px (the base's own doubled outline over the far leg, the
  same with no pinafore; the line is 2).
- *Night-pale, the one-pieces.* `onepiece_folds(F)`, called after the sleeves: facing N two creases from the shoulder blades in the deep
  step held, the left with a lit ridge; side on one crease a px inside the chest's front edge from under the bust to the waist (the full
  sleeves cover the side's middle and facing W the back strip lies in the arm's cast). The pinafore's back is the dark blouse, so its
  back panel rises `PIN_BACK` 8.6 rows with a dart under each strap's end (at 3 rows its only main cloth there was the straps).
- *The robe's gold rim from behind (the coordinator: shoulder arcs).* The hair contact happens only at the wind-ups (her axe N2); hanging
  sleeves never touch the hair. `hair_rim` now rims only a RAISED sleeve (elbow over the shoulder, `RIM_RAISED`). Every batch 4 piece's
  night reading is unchanged by it.
- *The dress's form at 1x (the coordinator).* Held highlight lines, as the skirts' lock: the flare folds' ridges (cfg `ridge_mat`), the
  waist seam's lit lip, each puff's lit top, and facing S a lit drape down the bodice's lit side (`dress_lines`). On `#221a24` even the
  highlight barely lifted, so the first pick is a deep wine `#3a1a2a` (night 0.089; `#2a1e2c` 0.092 read near-black).

**The folder** judge/pl2_p1g_outers_r1/ (1.6 MB): brief.txt, check.txt (358 PASS, 0 FAIL, 61 NOTE), the strips, piece sheets, motion,
over_boots, pale_whites_night.png, pale_flags_night_4x.png. Run: scratchpad `b7/run_b4.py` (12 min); report `b7/rep_b4.py a|b|c` (parts:
dress,nightgown,robe,pinafore,vest,overalls | jacket,cardigan,longcoat,openshirt,barncoat,puffer | trench,apron,peacoat,shawl,raincoat;
check.txt is the three concatenated); sheets `b7/b4_judge.py` and `b7/t_flags.py`. Round 1's handover caches: judge/_c2run/cache_b4_r1.
- FLAGGED (threshold rule): the puffer's and the nightgown's lit edge at the hair 63% (line 60%, as before); the pinafore in white 0.076 by
  area (line 0.08; the edge and fold rule then applies and passes); side on a 3 px fold (line 3) where full sleeves leave a sliver
  (nightgown her idle, walk 2 and sit E; robe her sit E; pinafore his idle W).
- The tool-parts notes are all smear frames (axe and pick 4, hoe 4, strike 3: the shared smear clipped round a wider figure, up to 77 px);
  tool-depth passes everywhere.
- At install (after the critic): as listed above, plus DEF dress `#3a1a2a`.
- **The coordinator's decisions (Dec 12, the folder with the critic):** the dress's first pick `#3a1a2a` APPROVED; the shawl at z 44.5,
  under the arms, CONFIRMED; the install notes as written (the long pieces tagged `overBoots`, each piece its first pick as its def).
  Waiting for the verdict; nothing installed.

## Batch 4's verdict and the install of 12 (Dec 12)

**The critic: batch 5.5.** Ship: dress 6.5, pinafore 6.5, nightgown 6, robe 6; jacket 6, vest 6.5, overalls 7, barn coat 6.5, puffer 6,
trench 6.5, peacoat 6, raincoat 6.5. Round 2: the cardigan, long coat, open shirt, apron and shawl (the coordinator reversed the shawl's
z 44.5: under the arms the tee's sleeves covered its ends and it read as a vest or bib; it goes OVER the shoulders and upper arms).

**The install checks, as asked:**
- *Jeans between the hem and the welly (long coat, trench, raincoat).* The judge composer (`look_layers`) kept a tall boot under the jeans
  whenever ANY worn piece was overBoots; the game's `tallOrder` (src/clothes2.js) tests only the BOTTOM's tag, so in the game the welly is
  over the trousers and under the coat. `look_layers` now follows the game. test_pl2 checks the composer's order with a trench and a robe.
  The tag on the long tops and outers changes no order (written in clothes2.js); `tallOrder` must never test a top or outer as it tests a
  bottom, or the boot would go under the trousers in the game too.
- *Puffer at the hair from behind (0.053, resting on the lit edge).* By eye at 3x by moonlight the raised sleeves' rim barely read. Its
  first pick a step lighter red, `#a8442e`: the contact now passes by value, 0.097 (skin 0.130; the lit edge 63% as before).
- *Peacoat and robe on the hair's value from behind.* Robe: the collar band's top in the gold's own highlight (`c2_top2g`, held; the
  hair rim had overwritten it with the near-black's), ringed off the nape's skin (`ring_second` takes it too). Peacoat: a step lighter mid
  navy `#3a4258` (skin 0.173, hair 0.140; the near-black had room) and its collar from behind held at the light step under the lit top.
- *The 77 px of the axe moving between its layers (puffer, him, the strike from behind).* Not a stale cache this time (re-rendered: 0 px).
  It is the strike's translucent smear in the axe's BACK part, above the shoulders: STANDARD 8 spreads the smear's fade over the part of
  the sweep that shows, and the puffer's stand collar and bloused shoulders change that part. The game draws the shared (bare body's)
  smear under the player: hidden where the puffer is wider (28 px), a fade step apart in the gap beside the neck (49 px). Over all 12, every
  moved pixel is the smear's fade, the tool's doubled outline beside the garment, or 1-3 px of the hidden back part where it widens; the
  stack against the rig (tool-depth) passes everywhere. No fix.
- *The robe's wide sleeves.* `fuller_sleeves(bell=, over=)`: from the elbow the sleeve widens to an open bell 2.4 px wider each side, 1.2 px
  past the wrist (`ROBE_SLEEVE`), the whole arm part sleeve; the gold cuff spans it (`cuff_band(reach=)`). The hand has no contour against
  its own arm, so where it comes out of the bell the sleeve's cloth takes its ramp's outline step (`cuff_outline`, cfg `cuff_line`; in
  white by moonlight the deep seam had the shaded hand's value). The one-pieces' boots trim (`skirt_trim(legs_only)`) now keeps the upper
  body's skin except where a tall boot's own cached layer draws the boot (shape rules cut half a hand's sliver past the bell).
- Can-fail `arm-outline-can-fail` moved to the pinafore on him, axe S0 (the robe's run S2 no longer fails raw with the bells).

**Installed** (`write_layers` of the 12 into spr/hd: 168 sheets plus packs, staged equal to a live cut; index.json HEAD's plus only those
168 entries). src/clothes2.js: `TOP_DEF` dress `#3a1a2a`, nightgown `#4a5a6a`, robe `#2e1e26`/`#c8a860`, pinafore `#2a3a5a`/`#2a2228`;
`OUTER_DEF` jacket `#5a2626`, vest `#4a3a2a`, overalls `#28324e`, barn coat `#6a4a2a`/`#2a1e16`, puffer `#a8442e`, trench
`#8a7450`/`#5a4830`/brass, peacoat `#3a4258`/brass, raincoat `#9a7a24`; `overBoots` on the nightgown, robe, pinafore, trench and raincoat
(flag on only). Checks: judge/pl2_p1g_install_b4/check.txt 282 PASS, 0 FAIL; smoke off and on `state [32,true,true] ERR []`, test_hd
ALL PASS, test_pl2 ALL PASS (44, with the new coat-and-one-piece order case), hd_index 0 errors; in game a trench over trousers with
wellies reads 4504 to 0 as the boot over the trousers. Commit 06454cef.

## Batch 4 round 2: the shawl, long coat, cardigan, open shirt and apron (Dec 12; judge/pl2_p1g_outers_r2/, local; not installed)

- **Shawl** (`shawl_dress`): over the shoulders and upper arms. Two parts: `scarf_over` on the torso (the ends, the back's triangle) at
  `SHAWL_TORSO_Z` 44.5, under the arms (an arm crossing the chest passes in front), and `shawl_cap` over each upper arm (`SHAWL_ARM`: 55% of
  the upper arm, 1.3 px off it) at `SHAWL_Z` 45.3, over the arm and under the club (45.5: over the club it yielded round it and left 1 px
  windows onto the arm). Each cap lies over its own arm only and yields to every forearm (the strike's wind-up folds one back over its
  shoulder) and to a tool deeper than it. Its own name, as the arm check groups parts by name. A fringe of 2 px tassels (`shawl_fringe`,
  contour 0, `c2_yokel` held) hangs from the lower edges, never a level run (round 1's checkered row). First pick `#5a2a2a` / `#d0c0a0` (0.120;
  mid knits fail him from behind, 0.061-0.079). `arm_outline_fix` now also mends the base undershirt's sleeve pixels under an outer (the
  top's own layer draws that edge in the game; never in an outer's layer).
- **Long coat** (`longcoat_dress`, `lapels`): straight (`LONGCOAT` hem_out 1.2), notched lapels over an open V, one row of buttons, the
  front opening line (lit edge), the hem split at the stride (a wedge `to_under`, width from the knees' and ankles' height difference) and a
  back vent; straight sleeves, lit turned-back cuffs.
- **Cardigan**: blouson over a 4-row rib (`CARD_RIB`), baggy sleeves into rib cuffs, vertical knit ribs 1 px every 3 in `c2_rib` (as pattern
  steps on the shaded cloth the cluster melt flipped them as the arm's shadow moved: drift), a lit 2 px button band, buttons.
- **Open shirt**: hem 98.6 with two curved tails (`OPEN_TAIL`), sleeves to 0.62 with a lit roll, collar points. First pick `#e8eaec`.
- **Apron**: a cone-lit plane on the bib and panel, two held folds, a lit front edge side on, a bigger bow with lit loops. `#3a2e26`.
- Can-fail `cloth-drift-outer-can-fail` moved to the cardigan (the shawl's horizontal knit hides a sideways shift inside it).
- check.txt 132 PASS, 0 FAIL, 19 NOTE. Round 1's judged caches of the five: judge/_c2run/cache_b4_r1j. Sheets: scratchpad `b7/r2_judge.py`;
  report `b7/rep_r2.py a longcoat,cardigan,shawl` and `b ... openshirt,apron`.
- At install: `OUTER_DEF` shawl `#5a2a2a`/`#d0c0a0`, longcoat `#4a3a30`, cardigan `#6a3a3a`, openshirt `#e8eaec`, apron `#3a2e26`; the long
  coat tagged `overBoots` (OVERBOOT_LONG.outer).
- **STATE (Dec 12, the clothes worker's context ran low after round 2):** round 2's folder is with the coordinator for the blind critic
  (commit 56a6aa86); nothing of round 2 is installed. Batch 6 (glasses and accessories: today's 4 glasses and the 8 art glasses, the 8
  accessories, the 8 wardrobe_acc pieces, the gloves and cuff recolours) has NOT been started. Next worker: install what round 2's verdict
  approves (the routine above: write_layers, spr/hd, idxmerge.py with the pieces' prefixes, OUTER_DEF and the long coat's overBoots in
  src/clothes2.js, smoke off and on, test_hd, test_pl2, hd_index), then batch 6, 7 and 8 and the final polish list (add: the open shirt's
  white as the brightest mass, if the critic flags it). The live-probe helpers are in the scratchpad's b7/h.py (lost if it is cleared).

## Batch 4 round 2 LOCKED (Dec 12): the shawl, long coat, cardigan, open shirt and apron installed behind ?hd=1

**The blind critic on round 2: all five APPROVED at 6.** Installed with the coordinator's lock polish (tests only, no new round;
judge/pl2_p1g_install_b4r2/: check.txt 132 PASS, 0 FAIL, 18 NOTE; lock_<id>_3x.png sets round 2 as judged over the lock, lock_1x_2x.png the
five at 1x day and night). Round 2's judged caches: judge/_c2run/cache_b4_r2j.
- *Long coat* (the critic's first fix: drawn almost to the shoe top though the spec says mid-calf). `LONGCOAT` len 15.4 (was 19.4): the
  trousers' fill shows 6 rows front and back, 4 (median) side on, over the shoes; at the legs the hem is 3+ rows over the robe's, the trench's
  and the raincoat's at idle (2 seated). Side on it is `straight` (`straight_coat_line`, `coat_front_fill`): the front hangs straight down from
  the chest's front-most point (her bust), the torso grown forward under the bust (no waist pinch), the back straight from the seat; no drop
  and no back-row kick (`skirt_drape` skips it for `straight`); at a stride the line runs out to the forward leg's hem, leaving an arm behind
  the body to show past it (it covered the far hand at walk W0: the arm check). The stride's split front on and the vent from behind are
  rounded (`wedge_round`: a lone low tooth raised, the hem never dropping toward the opening, the corner beside it a row shorter: the
  torn-flap lesson), and `boot_hem` runs again on what is left (the split reopened the 1-row sliver over a welly's top at the hoe's hit).
- *Cardigan* (from behind and side on it matched the bomber: width, blousing over a hip rib, nearly its red). Its own outline: hip length
  (`CARD_HEM` 103.0, past the seat: `torso_down` carries the torso past its foot at 100.4), hanging straight to a flush 4-row rib (no
  blouson), and front on a deep V-neck (`CARD_V`) whose fronts meet at its point and button down the middle (a lit 2 px band, its right
  edge a deep line, three buttons). First pick a moss `#5e6232` (night 0.134, the hair 0.190); oatmeal fails the night gap (0.012-0.037),
  navy sat on the jeans by day. Shown over the long tee in the judge sheets (`LOOKS`): over the moss tee the V read as one green mass.
- *Open shirt*: first pick the off-white limit `#eae5da` (night 0.082: FLAGGED, within 5% of the line). The readings asked for: `#e4ddd0`
  0.069, `#dcd4c4` 0.054, stone `#c8c0b0` 0.024 and `#b8b0a0` 0.001, pale chambray `#a8b8c8` 0.007, `#b0bccc` 0.015, `#98a8bc` 0.017; mid and
  dark values fail him from behind (idle N, walk N2), where the bared forearms are the skin: `#6a7a8a` 0.040, `#4a5a6a` 0.009, `#2e3a4a`
  0.058. The cut is byte-identical (its colour only).
- *Shawl*: the knit rows are two woven stripes at uneven spacing (`SHAWL_ROWS` 5 and 12 rows down), on the back only (on the ends in front
  the arm's swing cut them to stubs that came and went: drift), 2 px inside its edges, none on the caps, in the second colour's deep step
  held (the second colour's one place now). At a wind-up a raised arm leaves the cap draped down the body's side from the shoulder
  (`SHAWL_DRAPE` 6.5 px), front and back, so the band never reads ruler-straight. Seated facing S the rig draws the arms at 54, over the
  caps: where the arms come that far forward (50+, front and back only) the caps lie just over them. The tassels are the shawl's own colour,
  its light step held (the cream sat 0.019 from the forearm's skin by moonlight); the night-second-colour note is gone.
- *Apron*: a lit edge one px inside the panel's outline down both sides and along the hem (the highlight held, not its top under the tie),
  and a step lighter leather `#4a3a2e` (night 0.095).
- **Installed**: `write_layers` of the five (70 sheets `pl2_outer_<id>*` plus packs; staged equal to a live cut), index.json HEAD's plus only
  those 70 entries (`idxmerge.py`); src/clothes2.js `OUTER_DEF` shawl `#5a2a2a`/`#d0c0a0`, longcoat `#4a3a30`, cardigan `#5e6232`, openshirt
  `#eae5da`, apron `#4a3a2e`, and the long coat tagged `overBoots` (`OVERBOOT_LONG.outer`), flag on only. Smoke off and on `state
  [32,true,true] ERR []`, test_hd ALL PASS (12), test_pl2 ALL PASS (44), hd_index 0 errors; in game the long coat over trousers and wellies
  composes base, trousers, wellies, tee, coat (the boot over the trousers 11557 to 4).
- FLAGGED (threshold rule, for the final polish list): the open shirt's night gap 0.082.

## Batch 6 round 1: the glasses and accessories (Dec 12; judge/pl2_p1g_acc_r1/, local; not installed)

**Two machineries, by what a piece is fixed to.**
- *On the head* (`acc2.py`, a new module of this worker's, like hats2.py; imports hair2v and clothes2 read-only): the 12 glasses
  (`GLASSES`: round, square, shades, monocle, cateye, owl, goggles, welding, eyepatch, thickframe, mirror, blindfold) and the 10 head and
  ear pieces (`HEAD_ACC`: earrings, hoops, bow, flower, headband, flowercrown, antlers, plaguemask, porcelain, clothmask). Each is drawn
  once per body, facing and head pitch on hair2v's reference frame and pasted on every frame at the head's whole-pixel offset (hair2v's
  `paste`: cut only by a part of a higher depth in front, a hand at the face); the pieces worn on the face (the glasses, the masks) ride
  the face's own shift facing S (`face_shift`, as the beards). They are PAINTED, not rendered: solid pixels in each slot's six v2 keys from
  the reference frame's own anchors (each eye's middle, the mouth, the head's and the ear's masks; E laid out from E's anchors and lit
  from the top left, never a flipped W), thin lines held at one step (no cluster rule to melt them), the hair's envelope (the skull grown
  3-4 px) for what lies on or behind the hair. Keys: glasses `frame`/`lens` (the monocle `metal`, the welding specs `metal` rims);
  accessories `acc`/`acc2`/`gem`/`metal`, which wdMaps2 maps to the item's depth colours (ear, headacc). Sheets `pl2_glasses_<id>` and
  `pl2_acc_<id>` (`acc2.write_layers`, staged in judge/_a2run/layers). Run: `python3 acc2.py run all`, `report all <file>`.
- *On the neck and the back* (clothes2.py, `NECKBACK`: bandana, necklace, choker; satchel, backpack): rig parts like the scarf, cut by
  the garment pipeline, so they ride the neck and chest and sort against the arms and tools frame by frame. Slots `neck` and `back`
  (`LAYER_NAME` both 'acc', `WD_ORDER` back 55), `noskin` (a choker's re-shaded neck must never paint skin over a turtleneck). New held
  materials `c2_accl`, `c2_accd`, `c2_acc2l`, `c2_acc2d`, `c2_gem`, `c2_gemg`, `c2_metg`. The installed pieces cut byte-identically.
- **Sides** (STANDARD 7; `acc2.SIDE`, check `turned`): the monocle on the wearer's RIGHT eye (facing S the screen's left; side on only
  facing E), the eyepatch, bow and flower on the LEFT (facing S the screen's right, facing N its left; side on shown facing W, facing E
  only what stands past the head: the eyepatch's strap, the bow's top), the satchel's strap over the LEFT shoulder and its bag at the
  RIGHT hip.
- **The pieces**: glasses round lenses round the eyes with a bridge and temples to the head's edge, side on the near lens edge-on just in
  front of the eye and the temple back to the ear, from behind nothing (the goggles' strap, the eyepatch's strap and the blindfold's knot
  and tails show there); shades and mirror shades filled (a glint streak; the mirror lighter to the top); goggles thick rims round filled
  glass with a 2-row strap round the head; welding specs dark lenses in metal rims with side shields; cat-eye a swept outer top corner;
  owl big round thick rims. Earrings a stud and a drop at each lobe the camera sees; hoops a 1 px ring (under the hair facing N, the
  wardrobe's underHairN). Bow two loops, a knot, two tails on the hair's top; flower five petals over the left ear; headband an arc over the
  crown from ear to ear; flower crown flowers (acc), leaves (acc2) and light centres (gem) along a ring round the head; antlers two
  beams with two tines from the head's top (side on the far one only past the hair); plague mask a leather plate from the brows to the
  chin, glass eyepieces, a beak (front on a foreshortened cone below the chin, side on reaching forward and down), a strap; porcelain mask
  a pale plate with eye holes (the eyes show), painted lips and a tear; cloth mask over the nose and mouth with two folds and ear loops
  (the masks' top edge a deep line against the skin above). Bandana a band and a triangle on the chest with light dots, the knot and
  tails at the nape; necklace a fine chain (the light step held) to a pendant gem; choker a snug band with a gem at the throat; satchel a
  strap across the chest to a bag on the front of the right hip under the hanging arm (a flap, a buckle); backpack straps down the chest,
  the pack over the back from behind (a flap in acc2, a pocket, buckles), a box behind the back side on.
- **First picks** (`acc2.DEF`, clothes2 `DEF`): the wardrobe's own defs (the art glasses' frames, the wardrobe_acc pieces) and today's
  fixed colours for the legacy four glasses (WD_FIX: frame `#403a46`, lens `#c4d4e0`; shades `#221e26`/`#141016`; monocle `#d6b052`/
  `#c8d6e2`), earrings gold `#e6be46`. AT INSTALL: the v2 path maps `frame`/`lens`/`acc` keys to the item's colours or the slot's own
  default, never to WD_FIX, so src/clothes2.js must give the legacy glasses, the earrings and the legacy accessories these first picks as
  `def` (flag on only), and hoops their underHairN as today.
- **Checks** (`acc2.report`, judge/pl2_p1g_acc_r1/check_head.txt; the neck and back pieces by clothes2's report, check_nb.txt):
  `anchor` (every frame's layer against its reference sprite moved by pl2.json's eye line for a face piece, by the head's offset for the
  rest, where nothing lies in front within 2 px; can-fail a 1 px shift), `in-frame`, `turned` (front on the middle on the wearer's side,
  side on the near side's piece at least twice the far side's; can-fail the bow mirrored), `speckle` and `night` as NOTEs. DECISION for
  the coordinator: speckle is a NOTE for the painted head pieces (hand-placed and pasted whole, so a lone pixel cannot flicker: drift
  0; STANDARD 6.3 lets hand-placed face pixels stand); the critic judges the noise by eye.
- **The gloves and the cuff**: no layer (recolours of the base's hand and wrist keys, wardrobe378's wdMaps2), so they already draw on v2:
  gloves_cuff_3x.png shows them day and night (a glove is the whole hand and its wrist band; the cuff the wrist band). Not judged yet.
- **STATE AT HANDOVER (Dec 12, the clothes worker's context ran low).** COMMITTED: acc2.py (the 22 head pieces, their checks; staged
  only, nothing installed) and this file. The folder judge/pl2_p1g_acc_r1/ (local) has check_head.txt, strip_1x_<group>_2x.png,
  pieces_<group>_3x.png, turn_4x.png, gloves_cuff_3x.png and check_nb.txt; NO brief yet and NOT sent to the critic. The goggles' and the
  eyepatch's straps were clipped to the hair's nearest 2 px after the sheets were first built (they stood out past a short cut like a rod
  through the head): re-cut, re-reported and the sheets rebuilt by scratchpad `b8/acc_judge.py` (if that run did not finish, rerun
  `python3 acc2.py run goggles,eyepatch`, `report all judge/pl2_p1g_acc_r1/check_head.txt`, `b8/acc_judge.py`).
  check_head.txt: 115 PASS, 8 FAIL, 63 NOTE. The 8 FAILs are `anchor` on the face pieces at the hurt's covered face (S1, S2, W2) and the
  axe's wind-up (S2, S3): the plague, porcelain and cloth masks 1-7 px and the monocle 1 px (hurt E2) off their reference moved by
  pl2.json's eye anchor, beside the hands. Find the cause before fixing (the hands' depth there against Z_FACE 52, hair2v.paste's clean-up
  beside a cut, or the covered face's anchor in pl2.json).
  NOT COMMITTED (in the working tree's clothes2.py, uncommitted; the installed pieces cut byte-identically with it, checked on the scarf,
  hoodie, long coat and shawl): the five neck and back pieces (`NECKBACK`, the materials, `LAYER_NAME`/`WD_ORDER` back, their DEF and LOOKS
  over the tee). Cut (judge/_c2run/cache) and reported: check_nb.txt 70 PASS, 23 FAIL. To fix before the folder goes out:
  1. cloth-drift "0 comparisons" on all five: `rigid_region` has no branch for their parts (neckband, necktri, necklace, pendant, bagstrap,
     bag, pack, packstrap): give the neck pieces the neck/chest's rigid key and the back pieces the torso's, as the scarf's wrap has.
  2. speckle 1-2 px: strap and chain ends cut by an arm (keep_shown, 3 px), the bandana's dots near the arm at axe/pick S3.
  3. tool-depth bandana 1 px (axe): what it adds past the body must yield to the tool (tool_clear), as the scarf's tails do.
  4. no-clip backpack f, can N0-N2: the pack at z 46.5 covers the arm reaching round the back; it must yield to an arm in front of the
     torso from behind (or lie under the arms, 44.9, where an arm crosses the back).
  5. night: the bandana's red `#7a2e26` 0.063 from his nape from behind (a darker pick or a lit edge on the knot); the necklace 0.029 is a 1 px
     chain and a small gem (the area gap does not apply to a trim: rule it a NOTE, as the band rule's trims).
  Then the brief (my cold read, the decisions: speckle a NOTE for the painted head pieces, the satchel's sides, the legacy first picks at
  install) and the report to the coordinator. Batch 7 (patterns) next: see the finding below.

## Batch 6 round 1: the 31 FAILs fixed, the folder sent (Dec 12; judge/pl2_p1g_acc_r1/, local; not installed)

**The coordinator's rulings:** speckle on the painted head pieces is a NOTE (judged by eye); at install src/clothes2.js gives the legacy glasses,
the earrings and the legacy accessories their first picks as defs (the v2 path never uses WD_FIX).
- **The 8 anchor FAILs were the paste, not the anchor.** The head's offset plus the face's shift equals pl2.json's eye delta in every frame (the hurt's
  covered face included). hair2v.paste's clean-up ("where the frame cut it, no hair pixel is left alone") walks EVERY pixel of the sprite once any is
  cut: on the painted pieces it recoloured the glints and the single steps of diagonal edges 3-19 px from the hand, for that frame only (a flicker
  in the game). `acc2.paste` now pastes uncut (hair2v's `cut=False`), cuts by depth itself and cleans only the pixels beside the cut. Can-fail
  `paste-cleanup-can-fail` (the monocle at hurt E2 pasted the old way reads off). check_head.txt 124 PASS, 0 FAIL, 63 NOTE.
- **The neck and back pieces** (clothes2.py, uncommitted before this round, now committed):
  - drift: `rigid_region` has a branch for them (`NB_PARTS`: their own parts, covers the arms, hands, head, ear, hood and the tool; keyed by the
    torso's shape, the neck's place against its origin, the hips' place (the satchel's bag rides the hips, which move against the torso on the
    axe's lift), lag, blink and the bust);
  - speckle: marks read off the whole shape before any cut (`lit_top` of the uncut box, strap or pack), `pieces_ge` (pieces under 3 px dropped),
    `no_sliver` (1 px columns and rows a cut leaves), and `nb_lone` after the render (lone_fix, then a lone fill with none of its ramp beside it
    left to the base);
  - tool-depth: `tool_behind(F, z)`: a piece yields only to the tool parts deeper than it (a tool in front covers it in the rig and the game
    alike: yielding to the axe's haft in front of the satchel's bag changed the bag's edge frame to frame). The bandana's band grown past the neck
    covered part of the axe head beside it from behind (axe N0) and the renderer's cluster melt re-stepped the tool's own pixels;
  - the arms: from behind the pack lies under the arms (`PACK_Z` 44.9); side on it yields to the far arm swung back (run W3);
  - the bag is never cut by the arm in front (the depth sort hides it; cut, it was not drawn at all on the walk's passing frame facing E);
  - `mat_split` and `remat` let a LATER rule win: the choker's sheen, its gem's glint and the backpack's flap edge had been overwritten.
- **Redrawn**: the choker (its two rows with contour 2 were outline top and bottom, a black slab, the gem's glint lost to the outline): three held
  rows with no outline of its own, a sheen along its own top row (highlight on the lit left, `c2_accg`; light elsewhere), the base (`c2_accb`), a
  deep row; a 2x2 gem facing S (glint pair over base pair). The pendant a filled 2x3 gem with no outline (an outlined 2 px gem read as a dark ring).
  The bandana a lit edge and one fold (its dots never showed); side on its knot and a tail at the nape, so it turns.
- **Sides**: `FEATS['satchel'] = ('bag',)`, `RULES['bag']` (S the screen's left, N its right, W absent, E present), measured where the bag is
  DRAWN (the hanging arm hides it on the walk's passing frames facing E: occlusion, not a side). Can-fail `turned-satchel-can-fail`.
- **Night**: the bandana `#5e221e` (0.095; the wardrobe's `#7a2e26` 0.063 from his nape from behind). The choker wine `#7a2a44` with a gold gem
  `#e0b84a` (DECISION: the black sat 0.008 from the nape's shaded hair, and a near-black ramp's highlight reads 0.118 against the hair's 0.080, so no
  step of it parts them; on the wine its sheen row is the lit edge along 82% of the contact; skin 0.091). The necklace is a trim (`is_trim`: no 3x3
  block of its fill in any idle facing), so its area gap (0.029) is a NOTE under the band rule's logic (DECISION, for the coordinator).
- check_nb.txt 95 PASS, 0 FAIL, 12 NOTE. The installed pieces cut byte-identically (70 frames of the scarf, hoodie, shirt, long coat, shawl, dress and
  trousers against spr/hd). Round 1's caches: judge/_a2run/cache_acc_r1, judge/_c2run/cache_nb_r1. Sheets: scratchpad `b9/acc_judge.py`; report
  `C.report(gids=C.NECKBACK, hats=[])` and `python3 acc2.py report all <file>`.
- **At install** (after the critic): `acc2.write_layers` and clothes2 `write_layers(NECKBACK)` into spr/hd (`pl2_glasses_<id>`, `pl2_acc_<id>`), the
  index HEAD's plus only those; src/clothes2.js the first picks as defs (acc2.DEF; clothes2 DEF for the five), hoops underHairN; the neck slot's
  pieces under the hair facing N as today.

**The coordinator's decisions on batch 6 (Dec 12):** the choker's wine `#7a2a44` with a gold gem `#e0b84a` APPROVED; the necklace's night reading a
NOTE (a thin trim under the band rule) APPROVED. The folder is with the blind critic. The hair2v.paste clean-up finding may touch the installed hair,
beards and hats: the coordinator sent it to the hats artist (who works in that code); hair2v.py is not edited here.

## Batch 6's verdict (5.5) and the install of 17 (Dec 12)

**The critic: batch 5.5.** APPROVED (17): round, square, shades, eyepatch, thick frames, mirror shades, owl, goggles, welding specs, blindfold, bow,
cloth mask, necklace, earrings, flower crown, bandana, choker. Round 2 (10): antlers, headband, monocle, porcelain, plague mask, cat-eye, hoops,
flower, satchel, backpack.
- **Night is a FAIL for head pieces now** (the coordinator: four pieces vanished into the skin, porcelain 0.027, monocle 0.003, earrings 0.015,
  hoops 0.019, while night was a NOTE). `acc2.night_head`: per frame (idle, walk 2, axe 2, sit; S W N E) the fill within 3 px of the skin against that
  skin, 0.08 apart, OR a parting pixel (0.08+ from both the skin's and the fill's medians: a dark edge or a lit glint) within 1 px of 60%+ of the
  contact (the piece's pixels 4-beside skin). True trims (`acc2.is_trim`: no 3x3 block of fill) stay NOTEs, except `NIGHT_SMALL` (earrings, hoops,
  monocle), which must pass. Measured: gold and brass ramps track the skin step for step by moonlight (base 0.32 against the skin's 0.31, the
  highlight only 0.074 over it), so only a dark step parts them: the earrings got a dark edge round the stud and drop (passes, both bodies).
  Still failing, all round 2: monocle, hoops, plague mask (0.069 side on). check_head2.txt (judge/pl2_p1g_acc_r1/): 163 PASS, 6 FAIL (those).
- **The choker's "0.055, lit at least 0%" against the brief's 82%**: both true. night_check's NOTE took the lowest lit share over every frame,
  including axe N2 where the contact passes by value (0.136 apart, 0% lit); in the frames under 0.08 (idle N0, walk N2, sit N0: 0.055) the lit
  edge runs along 82%. The share is now read only where the contact is under 0.08, and the NOTE says so.
- **Polish on the approved** (the critic's notes): the goggles' strap from behind on the hair's nearest px (`env(1)`); bands follow the skull: the
  blindfold front and back dips a px at its middle (a ring seen a little from above), the flower crown's ring dips toward its nearest part (round 1
  arched up: the far half of a ring seen from below) on the skull grown 2 px. The paste can-fail models the old whole-sprite clean-up itself
  (`paste(..., near_only=False)`): the hats artist is fixing hair2v.paste.
- **hd_index** (`UNSEEN`): from behind the head hides a face piece with no strap (`glasses_`, `acc_clothmask` facing N, like the beards), and
  `'*'` (any facing) for `acc_choker` and `acc_necklace`, which the bowed head, the hands at the face or the swinging near arm (side on, the chain
  on the chest's front) hide wholly in some frames. Without it hd_index failed 238 sheets as "missing frames".
- **Installed**: `acc2.write_layers` of the 14 head pieces and clothes2 `write_layers(['bandana','necklace','choker'])` into spr/hd (238 sheets
  `pl2_glasses_<id>*`, `pl2_acc_<id>*` plus packs); index.json HEAD's plus only those 238 entries (checked as JSON). src/clothes2.js `ACC_DEF`: the
  legacy round/square `#403a46`/`#c4d4e0`, shades `#221e26`/`#141016`, earrings `{ear:#e6be46}`, bow `{headacc:#c83a5a}`, bandana `{neck:#5e221e}`,
  necklace `{neck:#c8a84a, gem:#5ab0c8}`, choker `{neck:#7a2a44, gem:#e0b84a}` (the art glasses, the crown and the cloth mask keep the wardrobe's
  defs, which are acc2.DEF). In game ten looks with the 17 draw from v2 with their defs (scratchpad `b9/acc_game.js`).

**Round 2 (judge/pl2_p1g_acc_r2/, NOT STARTED at handover)**, the critic's notes as the coordinator sent them:
- ANTLERS (4, blocking: insect antennae): tapering bone beams 2-3 px wide, lit tops, a burr where they meet the hair, 2-3 tines curving up and
  back; 2 px clear of the axe wind-up (S2 puts the axe head among the tines).
- HEADBAND (5): a halo, 1 px above her crown and past the head's sides (worst at hurt S2), side on its stripe pokes above the hair. It must sit ON
  the hair and follow the skull (`arc_band` uses the skull grown 3 px: use the real hair's top, or env(1-2), per column).
- MONOCLE (5): a 2-3 px rim (a dark outer ring for the night rule) with a glass glint.
- PORCELAIN (5): reads as pale skin at 1x: a dark rim and shadowed eye holes (night 0.027: the edge rule), a cooler white; side on it wraps the
  face's side (STANDARD 7), not a strip at the front.
- PLAGUE (5.5): side on the beak is an 8 px stub where it should be longest; front on foreshorten, not past the chin; night 0.069 side on.
- CAT-EYE (5.5): upswept outer corners (not the square's twin at 1x). HOOPS (5.5): round, not boxy; night 0.019 (a dark edge). FLOWER (5.5): the
  petals facing S. SATCHEL (5.5): the strap shows side on, crossing the near shoulder facing W. BACKPACK (5.5): facing S 3 px straps and the pack's
  top over the shoulders (LESSONS wardrobe accessories r1-r2); the olive merges with the green tee: a new first pick.
- Batch-level: materials read (glass glints, lit metal rims, leather); features 2-3 px where the lessons ask.

## Batch 6 round 2: the 10 pieces redrawn (Dec 12; judge/pl2_p1g_acc_r2/, local; not installed)

The critic's notes (above) built in acc2.py (the eight head pieces) and clothes2.py (the satchel, the backpack). Round 1's judged caches are
kept for old beside new: judge/_a2run/cache_acc_r1j and judge/_c2run/cache_nb_r1j. Sheets: scratchpad `c10/r2_judge.py` (live views:
`c10/hv.py`, `c10/nb.py`). check_head.txt 63 PASS, 2 FAIL (the plague mask's in-frame, below), 12 NOTE; check_nb.txt 57 PASS, 0 FAIL.
- New helpers in acc2: `bone` (a selective outline: the deep step where the light meets the shape, the outline under and right of it, bone at
  a thin end), `taper` (a tube along a polyline with a tapering radius), `skull_band`, `face_plate` (a mask's plate; side on its back edge
  is an arc along the cheek), `rim_steps` (the plate's edge against the face in the outline step: the night edge).
- **Antlers**: deer antlers (`ANT_BEAM`, `ANT_TINES`, side on `ANT_SIDE_*`): a beam 4-5 px at the burr tapering to 2, lit top-left, a knobbly
  burr a step darker, an inner tine and a forked top. New check `tool-clear` (`CLEAR_PIECES`, `CLEAR_GAP` 2): every tool clip, frame
  and facing, the tool's opaque pixels 2+ px from the piece. It passes for the pick's wide head too. The axe's and the pick's heads lie
  over the crown from cx-12 to cx+13, and the rods about 25 px out, so above the burr the antler lies 16.5-22 px off the middle.
  Can-fail: round 1's beams at the axe S2.
- **Headband**: on the skull's own outline (inset 2 rows front on, 1 from behind; side on a meridian inside the skull), never past it.
  Every hair is 0-7 px over the skull. New check `on-hair` (`ON_HAIR`): over the 26 installed hairs, idle S W N E and the scare, no pixel
  past the head and the hair. Can-fail: round 1's band.
- **Monocle**: a 2 px rim (a dark outer ring, gold lit inside), a glass crescent and a 3 px glint; side on (E) a 3 px edge-on oval.
- **Porcelain**: a cooler white `#d6dad8` (lips `#7a2a32`), the rim in the outline step, the eye holes ringed deep. Side on it wraps the
  cheek to just before the ear.
- **Plague mask**: side on a 12 px beak curving down (the longest thing on the head); front on a short cone ending above the chin, its tip
  lit, its cast shadow on the plate; the plate's edge the outline step (side on night was 0.069).
  **FOR A RULING**: at the reach's kneel (W2, W3, E2) the face's front lies 6-7 px from the frame's edge, so the beak's tip is cut by the
  frame (`in-frame` FAIL, both bodies). The options are in the brief: accept the cut, a per-clip shorter beak, or more room.
- **Cat-eye**: the outer top corner swept up and out into a point 3 px past and 3 rows over the lens, a 2 px slanted top bar, a rounded
  narrower bottom; side on a filled wing.
- **Hoops**: round, 7 px across, a 1 px gold ring lit top-left with a glint, a dark edge hugging its outer side from the left round the bottom.
- **Flower**: a 9 px bloom facing the camera: five lobes parted by notches and deep lines, a 2x2 pale heart.
- **Satchel**: facing W the strap crosses the near shoulder (`shoulder_strap`: over the arm's top only while the upper arm hangs; raised,
  it lies on the torso under the arm, or the arm check reads the arm cut part way, spellcast W4); facing E two straps from the bag's top
  front and back.
- **Backpack**: facing S 3 px straps and the pack's rounded top over the shoulders (a part behind the neck and the torso, z 29); first pick
  rust `#7a3a22` (night 0.128; the olive merged with the green tee).
- Night (the head-piece FAIL rule): all pass. By value: headband 0.097, cat-eye 0.219, flower 0.107. By the edge: antlers, monocle and
  plague mask 100%, porcelain 91%+, hoops 88%+. Nothing within 5% of a line.
- The paste can-fail now pastes with hair2v's own old clean-up (`acc2.paste_old`: `HV.paste(..., clean='whole')`, as the hats artist
  asked after their fix in 1d85a1dd). The redrawn monocle has no lone pixel for it to change, so it runs on the installed cloth mask at
  the hurt S2 (4 px).
- The installed pieces cut byte-identically (168 head-piece frames, 18 neck and top frames against spr/hd).
- At install: acc2 `write_layers` and clothes2 `write_layers(['satchel','backpack'])` for the approved, index HEAD's plus only those;
  src/clothes2.js ACC_DEF the monocle `{metal:'#d6b052', lens:'#c8d6e2'}` (legacy), the porcelain `{headacc:...}` / the backpack
  `{back:...}` picks (check the wardrobe item's slot names), hoops underHairN.

## Batch 6 LOCKED (Dec 12): all 10 of round 2 approved and installed behind ?hd=1

**The critic, round 2: all 10 APPROVED** (porcelain 7; antlers, headband, monocle, flower 6.5; plague, cat-eye, hoops, satchel, backpack 6).
Installed with the lock polish (tests only; the checks judge/pl2_p1g_acc_r2/check_lock_head.txt 65 PASS 0 FAIL, check_lock_nb.txt 59 PASS 0 FAIL):
- *Plague beak at the reach* (the coordinator's ruling, then the critic's fix amending it): the beak turns with the head's pitch in every
  frame (rigid on the head), and for the WHOLE reach clip side on, from its first frame, the full 12 px beak is tilted a further fixed angle
  down, the least that keeps every px off the cell's two edge columns at the kneel (`beak_tilt`: her 28 degrees, his 34; STANDARD 7, a shape
  changes only on a clip's first frame). New check `edge-col` (no mask px in the cell's edge columns, any frame).
- *Antlers*: every tine and point ends 2 px wide (1 px read as a twig fork); the wearer's left antler's inner tine sits 1.5 px higher (the
  two were exact mirrors). tool-clear still passes every tool frame.
- *Hoops*: front and back EDGE ON, a thin vertical oval 3 px across, the dark edge on its face side and under it; side on a 1 px ring with
  the skin through it, the dark edge along its lower arc (a full rim read as a gold disc on the cheek); a 2 px lit glint. Night 87%+ edge.
- *Cat-eye*: the wing's point 2 px.
- *Straps* (satchel, backpack): 3 px with a lit line ONE px inside the top-left edge (the edge itself is the outline the renderer draws
  against the shirt, which ate round 1's lit row), in the BAG's highlight held (`STRAP_LIT` c2_accg: the strap's own dark acc2 tops out at
  0.17-0.19 by moonlight, under the tee's 0.14 + 0.08). New check `night-strap` (`strap_night`, `STRAP_PIECES`): the straps against the
  top under them, 0.08 apart or a lit edge along 60%+ (both pass, 0.100 / 0.098, lit 100%). The satchel facing W: the strap runs the
  whole way, down the chest's front, over the shoulder's top, down the back. The backpack side on: down the chest's FRONT (under the
  hanging arm it hid) and over the shoulder.
  DECISION (for the coordinator): `night_measure` leaves a strap's 1 px lit line out of the area median, like a glint: a 3 px strap is
  outline, lit line, outline, so in a frame showing only straps (the satchel facing W) the lit line WAS the median and sat on the skin's
  value (0.045). With it left out the area gaps are round 2's (0.091, 0.128); the strap's own night line is night-strap's.
- *Backpack from behind*: the buckles sit low, on the straps' ends at the pack's bottom corners (on the flap they read as eyes).
- **Installed**: acc2 `write_layers` of the 8 head pieces and clothes2 `write_layers(['satchel','backpack'])`, 140 sheets plus packs (staged,
  equal to a live cut); index.json HEAD's plus only those 140 entries; hd_index `UNSEEN` gains W `glasses_monocle` (the right eye shows
  only facing E) and E `acc_flower` (the left ear only facing W). src/clothes2.js: `ACC_DEF` the monocle `{metal:'#d6b052', lens:'#c8d6e2'}`;
  `ART_ACC_DEF` (on the art's own entries, before wdArt) porcelain `{acc:'#d6dad8', acc2:'#7a2a32'}`, backpack `{acc:'#7a3a22'}`; the rest
  keep the wardrobe's defs. Batch 6 is complete.

## Batch 7 round 2: the patterns (Dec 12; judge/pl2_p1g_patterns_r2/, local; the anchors live behind ?hd=1, the new tiles behind ?pat2=1)

The critic's round 1: plaid 6 and stripes 6 pass on looks, dots 3 (the dots patch NOT applied). One engine fault blocked all three.
- **Engine, the blocking fault (STANDARD 6.2): the tile is laid PER PART.** The table `C2_BONES` in src/clothes2.js (between its /*BONES*/
  markers, written by `python3 clothes2.py bones`, `bone_table`) has each v2 frame's shoulders, elbows, wrists, hips, knees and ankles at v2's
  pixels (doubled), whether each limb is drawn over the torso, the torso's box and her bust's lowest row. `partMap` (clothes2.js) gives each
  pixel its place in its part's own tile:
  - the torso from the torso's origin;
  - each sleeve from its shoulder along the upper arm and on along the forearm (`R_ARM` 4.5 px about the bone; a limb behind the torso only
    outside the torso's box);
  - each trouser leg from its hip along the thigh and the shin (`R_LEG` 5.5, below the torso's box; bottoms other than the skirts, and the
    overalls);
  - a skirt, a dress's or a coat's skirt from the torso's origin.
  The tile shifts at the seams: the sleeve (3, 5), the waist (the bottom a row down) and her bust (a row down under it). The wdComposeRows
  wrapper memoises the origin per frame with its `.map`; wardrobe378's tile path uses `T2.map` when present (v2 only). Today's path is
  byte-identical (b9/cmp1x.js against HEAD's build, flag off and on: the 1x composites and the plain v2 composites SAME).
- **pl2.js** passes each layer's clip at v2's own pixels (`o.full`) to the compose: the quarter compose holds every other v2 pixel, so a
  neighbour test there measured 2-4 px.
- **test_tile2** (extended): the diagnostic tile on the shirt AND the trousers. Every changed pixel is read against its part's own anchor,
  recomputed in the test from the bone table: 104 frames, torso 3,251, sleeves 1,098, legs 1,535 changed px, all on their part's 2. Recall on
  the cloth whose 4-neighbours are the same cloth is 100%. The can-fail reads the legs against the torso origin alone (round 1's sliding)
  and fails in every walk frame.
- **The round 2 tiles, NOT yet approved: shown only with ?pat2=1 (`PAT_R2`)**; `v2Tiles` swaps them in inside a v2 compose only:
  - PLAID: a flannel (`V2_TILE.plaid`): 3 px bands one step under the pattern colour, crossings two under (a new tile char '4'), a pale
    overcheck and a thin dark line;
  - DOTS: whole 2x2 dots in an even half-drop (`V2_TILE.dots`, char 'o') in a FIXED contrasting colour (d[5]: cream on a dark cloth, a deep
    plum on a pale one, or the look's pattern colour), drawn only whole, 2 px inside every edge, line and the placket, never on a line or a
    highlight (`wdTileOk`, `wdMidStep`);
  - the marks show through (`f.marks`): no pattern on a cloth pixel whose 4-neighbours are not the same cloth (an outline, skin, another
    slot). Testing the cloth's own deep step too erased most of the pattern.
- check_pale re-run on the new dots. The hair from behind: with short hair or a bob the hair never touches the shirt (the collar is 11 px
  under it, the neck between), so no collar lit edge is needed. With LONG hair its ends lie on the back at 0.012-0.071 with no lit edge, the
  PLAIN shirt as well: an existing condition (for the coordinator; the hair's ends would have to part them).
- Sheets: scratchpad `c10/p2_folder.py` from the game's own composites (`c10/pat_export2.js`, `p2looks_full.json`, `p2looks_hair.json`,
  url `?pat2=1`), `c10/hairc.py`. At approval: make `PAT_R2` true (or drop the flag) in src/clothes2.js.

## Batch 7 round 3: the patterns (Dec 12; judge/pl2_p1g_patterns_r3/, local; all of it behind ?pat2=1, NOT shipped: PAT_R2 stays false)

The critic's round 2: 5.5. PLAID 6 APPROVED; STRIPES 5.5 and DOTS 5.5, one blocking fault each; the per-part motion fixed. Round 3, all in
src/clothes2.js (`plan3`, `facePlan3`, `dots3`, `v2Tiles`), with a 3-line hook in wardrobe378's tile path (`T2.map.plan`, and the char '0' for a
restored outline: the cloth's own outline colour):
1. **The marks rule (the critic's first fix).** Decided ONCE per layer and facing at v2's own pixels (shared by the four quarter composes). The
   bands run out to the outline: the silhouette, the hem and an arm's contour. A pixel stays plain only beside a DETAIL (an outline in one part
   with this cloth on two opposite sides of it: a collar's edge, a pocket; an outline at skin: a neckline, a sleeve's end; another slot: a metal
   button, the western's yoke), beside skin (a bared pixel, or a hole the base's skin shows through), at a SEAM (where a limb's tile meets the
   torso's in one cloth: the shoulder side on, the top of a trouser leg), and in the named zones below. **Limb parts by connection:** a limb is the
   cloth within its radius nearest its bone AND joined to the bone's core (1.5 px) without crossing an outline, so the torso's column beside a
   sleeve keeps the torso's tile (by distance alone it took the sleeve's: a misregistered column once the rim was gone). **The arm's outline drawn
   back** (LESSONS P1g b4 r1): where a front arm's cloth meets the torso's with no outline between, more than R_ARM + 1.5 px from the shoulder,
   the arm's pixel takes the outline (char '0'); 4-72 px a clip, side on only; never at the shoulder (checked). Stripes: the ladders on the
   sleeves and side views are whole rings again; plaid: the 1 px rim is gone.
2. **DOTS, the blocking blink (STANDARD 6, 11.1).** Each dot is decided per part over the whole clip and facing (`dots3`), from its own part
   alone: its footprint (the pixels its part's tile formula lays on the 2x2 cell) lies whole on the part's cloth, 2 px inside the part's edges,
   zones and seams, in every frame it shows in; a front arm (its cloth, its outline, a bare forearm within its radius) is COVER, never an edge,
   so the margin is never tested against the arm. A dot is drawn only if it was whole in some frame (no permanent half dot where a sleeve
   overlaps the torso at idle), and in a frame only where 2+ of its pixels show (a 1 px fleck would be a speckle; under 2 it counts as covered).
   The step test of round 2 (never on a line or a highlight) is dropped: a front arm's moving cast shadow made it blink. Front views gain dots
   (the placket's plain side columns no longer block a dot's margin, only its line and buttons do).
3. **Buttons and the shirt against the sweater.** The placket band facing S is plain (`PLACKET3`: shirt and western from the V down, the polo's
   short placket; its line and button columns block dots, the side columns do not). A knit's rib is plain (`RIB3`): the sweater's hem (4 rows)
   and cuffs (3.6 px), the cardigan's, the bomber's, the hoodie's, the nightgown's cuffs. A split bottom's own torso part (the waistband and
   seat) is plain: a band there read as a belt.
4. **The default look's pattern colour** (`PAT_AUTO3`, only inside a v2 compose with ?pat2=1): on the default shirt red `#b8402c` with the
   pattern colour on Auto, the plaid's pattern colour is a navy `#2a3048` (Auto was two steps down: the bands inside the red's own shading). Any
   colour the player sets wins; every other dye keeps Auto. By moonlight a band px sits about two steps under the cloth (median 0.082 luma), as
   round 2's did on the lit side, but the bands now cover a third of the shirt against round 2's 9-24% and no longer sit in the shade's own steps
   (darker navies gained under 0.01 at night and merged the crossings into the outlines by day). The plaid tile is moved 12 rows down and 8
   columns across: from the torso's origin its broad bands had fallen on the hem (a navy belt) and under the placket, and 8 rows down its dark
   crossings sat on her bust; now the cross band runs under her bust and across his chest, two bands frame the placket.
5. **The trousers' plaid (note):** on the default trousers' navy, Auto plaid is a dark green `#2e5a3a` (a black watch), so at 1x the legs show
   a band and the crossings apart from the jeans' own folds. Tried and dropped: the legs' tile moved so a band ran down each leg (read as racing
   stripes); a near-black, a red-brown and a pale blue-grey (the green reads most like a tartan).
6. **The hair note** went into the final polish list (above).
- **Checks** (test_tile2, a third page with ?hd=1&pat2=1; in the gate from now on): the marks (each changed px on its labelled part's 2 from the
  test's own anchor math, the bands reaching the silhouette, the hem and the arm's contour 95%+, nothing changed beside skin or another slot or in
  the placket band, no restored outline at the shoulder; can-fail: round 2's rule, `C2_MARKS_R2`, scores 0 at the outline), and the dots (a dot
  shown in a frame still shows in the next unless its place is covered: under another layer, or within the radius of a front arm's bone or
  another limb's; shirt and trousers, both bodies, the move group and the axe; can-fail: round 2's per-frame rule, `C2_DOTS_R2`, blinks, walk
  side on included). The part labels are the engine's (`C2_DBG3`), each pixel's place in its part's tile the test's own.
- **Tools** (scratchpad c11/, lost if cleared): bld (the working tree; its g2d links src file by file, so link a new src file in) on 8797, bldh
  (a HEAD archive, rebuilt when HEAD moves) on 8798, gate.sh and mkcheck.sh (the gate and the folder's check.txt), pat_export3.js,
  p3looks.json, p3_folder.py, cmp.py (old beside new), strip1x.py, dbg3.js and dbgview.py (the plan's labels as an overlay), cmp1x.js.
- At approval: make `PAT_R2` true (or drop the flag) in src/clothes2.js; test_tile2's ?pat2=1 page then tests the shipped path.

## Batch 7 round 3's verdict (6.0): PLAID 6.5 and STRIPES 6.5 APPROVED and SHIPPED behind ?hd=1 (Dec 12)

- **Per pattern** (`SHIP3`, `shipped`): the plaid and the stripes take round 3's plan with ?hd=1 alone (the V2 plaid tile, the default red's navy
  Auto); every other tile keeps round 2's per-part tile, and the new dots (round 4) stay behind ?pat2=1. PAT_R2 still means ?pat2=1.
- **The polish, from the critic:**
  - the default jeans' green Auto dropped (BLOCKING: one band per leg, nothing crossing it, read as a knee patch or a grass stain; t364);
  - side on (walk E 2-5) the navy band filled the torso's 3 px back strip beside the outline, so the back edge read 4-5 px dark (STANDARD 4): a
    check's dark band RUNNING ALONG an edge (an 8-connected run of 4+ band px beside the silhouette, the hem or an arm's contour) keeps 1 px off
    the outline; a band crossing an edge still runs out to it (its end is 3 px). Can-fail `C2_HUG_OFF`;
  - the crossings their darker step (t364: none could be found at 6x): the bands are laid at the pattern colour's own step ('2', P[k]) instead
    of a step under it, so a crossing ('4', P[k-2]) lies two steps under its band on the lit cloth and one in the shade. By moonlight a band
    now sits 0.051-0.083 under the red (lit to shade), a crossing 0.07-0.14.
- **test_tile2** (the ?hd=1 page): the shipped plaid and stripes go through the plan and the dots do not; no navy band runs 4+ px along the
  silhouette in idle, walk or run (can-fail: the gap off, 22 runs on the walk side on); a crossing is darker than its band (120 of 120).

## Batch 7 round 4: the DOTS (Dec 12; judge/pl2_p1g_patterns_r4/, local; behind ?pat2=1, not shipped)

The critic's dots at 5.5 (round 3). All in src/clothes2.js `dots3`:
- **Each sleeve and trouser leg its own layout** (`LDOT` [6, 3], `limbKey`): one column of 2x2 dots on the bone, every 6 px along from 3 px under
  the shoulder or hip; a 1 px margin ALONG the bone only (off the seam and the cuff), and across the dot may touch the sleeve's outline (a
  sleeve is 4-6 px of cloth; hers gave the walk no dot with a margin all round) but lies whole on its cloth. An arm has its own column only
  where it is in front in EVERY frame of the clip and facing (`fa`): from behind the sleeves lie in the torso's box and wear its layout; in the
  run an arm swinging behind switched its dots off and on.
- **Side on (W, E) no torso dots**: the strips beside the arm are 2-3 px and the one hip dot read as a stray button (LESSONS: a near-white 2 px
  row at the hip). The near sleeve carries 3 at idle, 1-3 on the walk; the run side on carries none (the bent arm fails its column).
- **No one-frame dot**: a cell shown in one frame with neither neighbour showing it (idle, walk and run wrap: `LOOP3`) is left out.
- **Stricter**: a cell whose place falls on another part's cloth with nothing covering it fails the clip (her reach N: a leg's dot slid onto the
  plain seat).
- **test_tile2** (?pat2=1 page): the steadiness check reads the limbs' own layout (its own copy) and the engine's limb eligibility; new:
  no dot in one isolated frame (can-fail `C2_DOTS_R3` + `C2_DOTS_ISO1`: round 3's dots with his walk E frame 4's dots hidden in frames 3 and 5,
  both flagged); side on at idle 2+ shirt dots a frame (3 each). Round 3's walk E frame 4, tracked cell by cell, carried on into frame 5 (the hip
  dot at 3 px after hiding under the arm in 2-3): it read as a pop-in, gone in round 4 with the side-on torso dots.
- If the dots can't reach 6: lock round 4 (the better: no fleck, no flicker, dotted sleeves). Tools: c11/p4looks.json, p4_folder.py,
  dots_r4_patch.py, test_r4_patch.py, why.py (a cell's failing frames from a dbg3 dump).

## Batch 7 LOCKED: the dots at 6 (round 4), shipped with the lock polish (Dec 12)

- **Shipped** (`SHIP3.dots`): the round 4 dots with ?hd=1 alone; the trousers' dot the cream a step down (white on navy was the loudest mark).
- **Upright stamps** (`stamps3`, the critic's first fix, STANDARD 6.2): a sleeve's or a trouser leg's dot is an upright 2x2 stamped at its point
  on the bone (round 4 laid it through the rotated sleeve: a 2x2 in walk E 0-2 and 6-7, a 1 px slash in 3-5). Every 5 px along (LDOT [5, 3]:
  at 6 her bent running arm kept one); a sleeve's dots zigzag a pixel either side of the bone (three in a row read as buttons), a leg's run in
  two half-dropped columns 1.5 px either side; each keeps 1 px of its limb's cloth from the silhouette (her walk S nicked it) and may meet the
  arm's contour over the torso. Each dot leads with the offset that fits the most frames and lets a neighbour offset (a pixel across or along)
  stand in a frame it misses; a frame none fits drops it for the clip. Side on the trouser legs overlap: a leg dot that meets another dot gives way
  for the clip (no 8 px blob).
- **Side on the near arm is in front in every frame** (the dots' plan only; plaid and stripes keep the rig's flag): its column shows all clip
  long; the default shirt shows 3-4 dots at idle, 3 on the walk, 2 on the run, both bodies.
- **test_tile2**: the dot check groups dots into clusters and names a limb's by its place on the bone; every sleeve dot is an upright 2x2 in every
  frame (can-fail `C2_DOTS_R4`: round 4's slash in his walk E 3-5); 2+ shirt dots side on in every idle, walk and run frame; the steadiness and
  isolated-frame checks as round 4.

## Batch 8: today's 14 one-piece outfits on v2 (Dec 12)

Found: the split already exists. wardrobe_body378.js's `WARDROBE_OUTFIT_MAP` maps each legacy outfit to its parts, and wardrobe378's
`wdMigrate`/`wdSplit` apply it on load:
- shirt, tee, tank, sweater, turtleneck, hoodie: their own top over the trousers;
- open shirt, cardigan, jacket, long coat: a tee under the outer (the open shirt's colours swapped);
- vest: the shirt under the vest;
- overalls: the long tee under the overalls, in the trousers' colour;
- skirt: a tee over the skirt;
- dress: the one-piece dress;
- each with the shoes.
Every part now has v2 art, so an old save draws from v2. New test `tools/art2x/test_outfit2.js` (with ?hd=1, the real sheets):
- every outfit, from an old save's look, migrates and splits as on load;
- every layer it wears has a v2 sheet in every group, both bodies;
- no legacy body is left;
- the old colours live where the parts are (jacket, the open shirt's swap, the overalls, the skirt);
- the move group composes from v2 for the overalls, the dress and the skirt;
- can-fail: the jacket's sheet taken out of the table is reported missing;
- flag off, v2 is off.
ALL PASS. No map change was needed.

## The final polish list: one eye pass (Dec 12; judge/pl2_p1g_polish/polish_3x.png, local)

Day and night at 3x, each in the frames its reading came from. Nothing reads wrong, so nothing was changed:
- the raglan from behind (the nape's lit edge 62%): the neck's skin parts the hair from the dark body;
- the long tee (0.082): pale blue against the skin by moonlight, the outlines part them;
- the blouse collar (0.082): reads as a pale ring at the neck;
- the brick sweater from behind (185 skin px): the crew roll and the body read;
- the mini skirt (0.082): dark against the legs;
- the open shirt (0.082, #eae5da): reads at night. By day it is the brightest mass in the look, but no critic has flagged it.
All stay on the list as flagged readings (the threshold rule).

## Batch 7 round 1: the patterns judged (Dec 12; judge/pl2_p1g_patterns_r1/, local)

- The judge source is the GAME's own v2 composite (playwright, scratchpad `b9/pat_export.js`: the move group per look, tiles injected under new ids),
  so the judged tile path is the engine's. Every v2 top, bottom and outer carries the pattern flag (16, 6, 13); the maker's patterns are the old
  4 px phase tiles (WD_PAT -> WD_TILE).
- Picks: plaid and stripes at v2's pixels as the fix lays them (crisp at game scale; 8 px alternatives darkened the shirt). DOTS: today's 1 px light
  dot every 4 px reads as speckle, and a light-step dot all but vanishes (a v2 cloth ramp stops at the light step). PROPOSED, not installed: half-drop
  2x2 dots every 8 px in the pattern colour (`'2'`, two steps darker), a v2-only tile swapped inside the v2 compose (patch: scratchpad
  `b9/v2tile_patch.js`, for src/clothes2.js's wdMaps2 wrapper: `V2_TILE`, `v2Tiles`). DECISION for the coordinator: today's dots are light.
- Pale and white dyes on pale skin at night (check_pale.txt, NOTEs on the game composite): plaid and stripes put 28-70% of the shirt's pixels 0.08+
  from the skin; dots and plain read alike on pale dyes (the light dot clamps); by area the white plaid is 0.076 (ruling 2: no area gap for pale dyes).
- Finding: on the trousers a torso-anchored tile cannot follow the swinging legs (today's 1x has the same one anchor for every layer).
- The folder is complete (brief.txt, check.txt) and reported to the coordinator for the blind critic (Dec 12).

**STATE AT HANDOVER (Dec 12, the clothes worker's context ran low).** Committed and pushed: batch 6 round 1's fixes (532172e7), the batch 7
engine fix (6af502d2), the 17 approved batch 6 pieces installed (f06f44f4). NOT STARTED: batch 6 round 2 (the 10 pieces, list above, folder
judge/pl2_p1g_acc_r2/; the night rule already fails the monocle, hoops and plague mask); batch 7's dots tile waits for the coordinator's
decision and the critic (patch described above); batch 8 (today's 14 one-piece outfits as v2 splits, `WARDROBE_OUTFIT_MAP`); job 4 (one eye
pass over the final polish list). Tools: scratchpad `b9/` (h.py live cuts, pat_export.js the game's own v2 composites, acc_game.js the
in-game accessory check, cmp1x.js today's path against HEAD's build, bld/ and bldh/ scratch builds served on 8795 and 8796; lost if cleared).

## Batch 7 engine fix: the pattern tiles locked to the torso at v2's own pixels (Dec 12; behind ?hd=1)

- **pl2.js**: each of pl2Compose's quarter composes (`wdComposeRows` with `v2:true`) also passes its 2x pixel phase `q:[q&1,q>>1]` and the clip.
- **wardrobe378.js**, the tile path: with `o.tile2` (only a v2 compose gets it) the 16 px tile is indexed at the 2x frame's own pixels,
  `tile[(2fy+q1-oy) mod 16][(2fx+q0-ox) mod 16]`, from the frame's torso origin `(ox, oy)`; without it the old expression, unchanged.
- **src/clothes2.js**: the wdComposeRows wrapper gives every v2 compose `o.tile2 = torsoAt(body, clip, facing, frame)` from `C2_TORSO`, a table
  between its `/*TORSO*/` markers written by `python3 clothes2.py torso` (`torso_origins`: the top-left of the rig's torso part in every v2 frame,
  the drift check's own origin, so the pattern moves exactly with the torso; x offset to the torso's middle at idle per body and facing).
- **test_tile2.js** (new): a diagnostic tile (sparse single pixels, `(3x+5y) mod 7`) on the default shirt; in 104 frames (idle, walk, run, the axe;
  S W N E) every changed pixel lies on a tile pixel laid from that frame's torso origin at v2's pixels, and 95%+ of the shirt's tile pixels changed
  (counted on the steps whose pattern colour differs: the pattern ramp clamps at its ends); can-fail: the origin moved 1 px fails every frame;
  without ?hd=1 the hook is absent. ALL PASS.
- **Today's path unchanged**: today's 1x composites (wdSheets: base, axe, can) hash identical to HEAD's build with the flag off and on; the v2
  composites of a plain shirt, its axe group and a tee identical; only a patterned v2 composite changes. Smoke off and on `state [32,true,true]
  ERR []`, test_hd ALL PASS (12), test_pl2 ALL PASS (44), test_hats2 ALL PASS (32), hd_index 0 errors, index.json unchanged.
- In game: the default player's plaid shirt walks with the plaid riding the body (b7 folder).

## Batch 7 finding (Dec 12, before any art): the pattern tiles are not locked to the torso on v2

wardrobe378's tile path (`D.set(k,['tile',...])`, resolved in `wdComposeRows`) indexes the 16x16 tile by `fx = ax % WD_FW` and
`fy = y % WD_FH` (the 1x frame, 48 x 64) from `A = wdAnchor(tool,row,col)`, the 1x sheets' anchor table. pl2.js composes a v2 frame as
four 1x-sized quarters (the 2x pixel phases, `weave`) at rows from `PL2_R0` (200), where `WD_ANCD` has no rows: `A` is null and the tile
hangs at the fixed (23, 39) of each quarter. So on v2 (the default look's plaid shirt included) the tile is fixed to the FRAME, not the
torso: the body bobs 2 px on the walk and the plaid stays (STANDARD 6.2: "patterns are locked to the torso's own origin and move with
it"), and each tile pixel is a 2x2 block (1x density). The fix is an anchor for the v2 rows: src/clothes2.js can wrap `wdAnchor` while a
v2 compose runs (`v2c`) to return each frame's torso origin in quarter units from pl2.json (`torso.c` is a centroid at the half pixel; a
rigid point is better: the torso's top-left from the rig, written per frame), then the batch judges the plaid, stripes and dots and the
tile patterns on the v2 tops, bottoms and outers (the judge composer needs the same tile path), and each top's pale dyes at night.

## Next: batch 2, everyday tops (planned)

- **Where things stand.** Shoes round 1 is waiting for the judgement, and the coordinator was asked whether to install it before
  the judgement (it unblocks `?hd=1` alone). On install: copy `write_layers(SHOES)` into spr/hd as `pl2_shoes_<kind>`, rebuild
  hd_index (only when `git diff` on index.json shows none of the hair worker's hunks), add the shoes' first picks as their `def`
  in src/clothes2.js (`SHOE_DEF`, see batch 1), then run smoke (flag off and on), test_hd and test_pl2, and send a `?hd=1`
  in-game shot (scratchpad `c2/shot_c2.js`, without `pl2=1`).
- **The pieces**: tee, long tee, shirt, sweater, turtleneck, tank, polo, raglan, blouse, western, uniform. Each is a GARMENTS
  entry like the hoodie's: an outfit (style2x `kind` tee/shirt/crop, `hem`, `sleeve`) and a dress function for its features:
  - tee: the sleeve at 0.36;
  - long tee: sleeve 1.0, cuffs;
  - shirt: kind shirt, a collar, a placket with buttons;
  - sweater: knit rib at the hem and cuffs, a soft crew neck;
  - turtleneck: a rolled collar up the neck;
  - tank: no sleeve, a scoop, straps;
  - polo: a collar and a short placket;
  - raglan: the sleeves in `top2` on a diagonal seam;
  - blouse: a `top2` collar and soft gathers;
  - western: a `top2` yoke and `metal` snaps;
  - uniform: a `top2` collar and belt, `metal` buttons.
  The wardrobe ids are already in wardrobe_body378.js, so the sheets are `pl2_top_<id>` and no maker entries are needed.
- **Carry the critic's notes** (see the batches above). Cloth has form: a lit plane, a mid, a shade and one or two folds, as
  the low-cut top now has. First picks are tested with `nightpick` and aimed at 0.10 or more, contrasting with the bottoms. The
  pale and white dyes of every top are tested on the night plate on pale skin. Add a scarf motion strip with `motion_strip`
  (the tails across walk, run and the hit), as the critic asked.
- **Lean folder** judge/pl2_p1g_tops_r1/: brief, check (report(gids=TOPS)), one piece sheet per top (pass `judge=` to
  `sheets`: its default is the s1 folder), strip_1x.
