# P1h hats on player sheet v2 (HATS2: the hat artist's notes, beside CLOTHES2.md, until merged into PIPELINE.md §10)

## HATS SUMMARY (Dec 12): all 29 hats LOCKED and installed behind ?hd=1; today's game unchanged without it

Every hat the character maker offers (today's 9 in src/custom.js `LOOK_OPTS.hat`, marked *, and the 20 art hats in src/wardrobe_art378.js) has
v2 sheets for both bodies in spr/hd (`pl2_hat_<id>[_<group>]_<m|f>`, 14 a hat, drawn by `hats2.py`; 406 sheets and their packs), each locked
at the critic's blind 6+ and installed with the coordinator's lock polish and the full gate. test_hats2.js checks that every hat in
`WD.cats.hat` (29) has them.

| Batch | Hat (id) | Critic (blind), round locked | First pick: hatColor / hat2 / metal |
|---|---|---|---|
| sample | cowboy* (cowboy) | 6 (s1; lock round, then the final polish: side on at least as long as front on) | #3a2416 / #d8ccb0 |
| sample | witch's hat* (witch) | 6 (s1) | #2a2236 / #7a4a98 (the buckle the look's metal) |
| sample | top hat* (top) | 6.5 (s0) | #1c1a20 / #a83030 |
| sample | straw hat* (straw) | 6 (r3) | #e8cc76 / #7a3a2a |
| 1 soft | beret* (beret) | 6.5 (r2) | #2a2a3a / #e8e2d4 |
| 1 soft | chef's hat (toque) | 6 (r2) | #cfc8b8 |
| 1 soft | beanie* (beanie) | 6 (r3) | #381418 / #9a5a58 |
| 1 soft | watch cap (watchcap) | 6 (r3) | #1c2638 / #5a7088 |
| 1 soft | slouch beanie (slouch) | 6 (r3) | #2c2440 / #5e4a82 |
| 1 soft | fur hat (furhat) | 6 (r4) | #363230 / #7a6e60 |
| 2 caps | cap* (cap) | 6 (r2) | #4a1c1c / #d8d0c0 |
| 2 caps | trucker cap (trucker) | 6.5 (r2) | #1c2636 / #d8d0c0 / #9a9aa2 |
| 2 caps | cap, backward (backcap) | 6 (r2) | #22382a / #d8d0c0 / #9a9aa2 |
| 2 caps | peaked cap (peaked) | 6 (r2) | #2e3448 / #1e1c22 / #c8a040 |
| 2 caps | flat cap* (flatcap) | 6 (r2) | #3a3e38 / #9a8e78 |
| 2 caps | newsboy cap (newsboy) | 6 (r3) | #3a3838 / #9a8e78 |
| 3 brimmed | fedora (fedora) | 6 (r1) | #342e2a / #8a7a62 |
| 3 brimmed | bowler (bowler) | 6.5 (r1) | #1e1c22 / #6a6070 |
| 3 brimmed | tricorn (tricorn) | 6 (r1) | #1e1c22 / metal #c8a040 |
| 3 brimmed | bucket hat* (bucket) | 6 (r2) | #7a7458 / #c8bc9c |
| 3 brimmed | straw boater (boater) | 6 (r2) | #c8a860 / #2a2a3a |
| 3 brimmed | alpine hat (alpine) | 6.5 (r2) | #2c3824 / #9a4430 |
| 4 helmets, coverings | hard hat (hardhat) | 6 (r2) | #b8902c |
| 4 | sack hood (sackhood) | 6 (r2) | #a08a60 / #5a4028 |
| 4 | balaclava (balaclava) | 6 (r2) | #2a2a2e |
| 4 | miner's helmet (minerhat) | 6 (r3) | #3e4a3a / #2a2a2e / #8a8a90 (the lamp's glass a fixed warm ramp) |
| 4 | hood (hood) | 6 (r3) | #4a4458 |
| 4 | earmuffs (earmuffs) | 6 (r3) | #d0a8a0 / #4a3a40 (the wardrobe's grey read as headphones) |
| 4 | deerstalker (deerstalker) | 6.0 (r4; round 3 5.5, blocked) | #9a8a68 / #5a4a38 |

**The rules every hat follows** (the sections below give the measures, the checks and their can-fails; `check_lines` runs them all):
- Drawn like the hair (LESSONS P1f "locked to the head"): rendered once per body, facing and head pitch on the bald head and pasted at the
  head's whole-pixel offset, rigid, no follow-through; hat-drift 0 px. The paste's clean-up only beside a cut (no one-frame flicker).
- The hair under the hat: the layer's #ff00ff cut (in its columns above its lowest row, and `CUT_SIDE` past its sides), read by the composer;
  hair-under checks all 26 styles. The coverings (hood, sack hood, balaclava) gather ALL the hair and beards in (`COVER`, cover-all); the
  earmuffs carry no cut (`NO_CUT`, muffs-on-ears). The bold outline's doubled px take the hat's depth (`ZFIX`).
- Materials keyed (key set (b)): every dye works through hatColor, hat2 and metal. Fixed by design: the near-black brim line (`BRIM_INK`),
  the painted haft's wood, the miner's lamp glass (`h2_glass`).
- Facing N, the hat rule: a tool clears the hat by 2+ px, is wholly hidden, or crosses it (3+ px past both ends along its own axis, wholly in
  front or wholly behind); one depth across a wind-up (`over_of`). A low hat (`over`, 27 of 29) carries the axe, pick and hoe IN FRONT at
  their wind-ups, painted from the shared tool sheet; src/hats2.js regrades that iron to the tool's grade (`LOW`, the grade test). The hoe's
  edge-on blade at its wind-up is wholly hidden or 2+ px over the crown (hoe-lid); crown features stand off the tools' columns (`FREE_X`).
- Side on: the hafts stand at head columns 24-33 to the chin, so a brim or peak past the brow is CROSSED by them (`side_meet` with
  `plus_cross`) or clears them by 2+ px (`side-clear`); over the head every hat px keeps 2 px off the tool (`side_root`). Brims and visors are
  centred on their crown and point the facing's way (`turned`); every frame keeps the hat off the cell's two edge columns (`hat-in-frame`; in
  the reach's two deep frames the front is foreshortened by the least the cell needs, `bow_k`).
- One-sided features on the wearer's left: facing W shows it (`wearer-side`). A brim reads as seen a little from above; side on at least as
  long as front on.
- Per-clip shapes (STANDARD 7) set from the clip's first frame and fixed through it (`CLIP_VAR*`); a covering's px on the bare figure count
  as the body (`ON_FIG`); the hood and earmuffs give way only where that frame's tool passes (`TOOL_CUT`); the hood's drape below the chin
  side on follows the hair's BELOW_CHIN rule.
- Night (CLOTHES2 night rulings): against the skin 0.08 by area, or the boundary test (a line 0.08+ from both medians, or the pair 0.08
  apart, at every contact px); against the hair 0.08 apart or a lit edge along 60%+ of the contact; the band rule on a second colour 3+ px
  thick bordering the skin; the maker's palest dye #e0d8c8 on the palest skin by the boundary test (a NOTE, the coordinator's ruling). First
  picks are chosen on the night plate.
- A cold read at 1x and 3x (brief.txt) before any folder goes to the critic; locked at 6+; installed only on the coordinator's approval, with
  the gate (smoke off and on, test_hd, test_pl2, test_ramp2, test_hats2, test_tile2, test_outfit2, test_face2x, test_hud2, hd_index 0 errors)
  and index.json HEAD's plus the hat's own entries only.
- src/hats2.js runs only with ?hd=1: it drops today's `hatTop` inside a v2 compose (the composer reads the sheet's own cut), gives the v2 straw
  `bk.hatColor 'hat'`, sets the first picks (`HAT_DEF`), offers a second colour where the art adds one the item lacks (`SLOT2`: beret, beanie,
  watch cap, slouch, fur hat, cap, backward cap, flat cap, newsboy, bucket), and regrades the low hats' painted iron. Without the flag the
  maker, today's hats and their picks are exactly as before (test_hats2's flag-off checks).

**Known accepted leftovers:**
- Facing N at the hoe's wind-up the edge-on blade stands exactly 2 px over the crown (the rule's minimum) on the slouch, the cap, the
  backward cap, the newsboy, the boater and the deerstalker, and 3-5 px over the flat cap, watch cap, sack hood, bucket, balaclava and
  earmuffs (no crown: it stands over the band). Every other hat hides it.
- The night-pale NOTE (the coordinator's ruling: the maker's palest #e0d8c8 on the palest skin, a pale hat and the shaded fringe sharing one
  value by moonlight): unparted px over the 16 night frames (both bodies), measured at the end: beanie 132 in 15, slouch 164 in 14, tricorn 164
  in 16, fur hat 123 in 9, flat cap 114 in 10, newsboy 101 in 11, backward cap 86 in 14, bucket 61 in 15, miner's helmet 53 in 9, peaked 48 in
  8, trucker 41 in 16, alpine 39 in 3, deerstalker 35 in 9, fedora 28 in 4, cap 26 in 12, beret 7 in 4, bowler 3 in 3; the other 12 parted
  everywhere. In each hat's first pick every night check passes.
- The cowboy's night gap on him 0.084, FLAGGED (within 5% of 0.08). The witch's parting line in the pale dye is LIT (approved: no dark line
  can pass there).
- The space buns vanish under the top hat; the pick's head drawn flat at N2/N3 is the locked shared tool sheet; the beret's disc is crossed at
  a slant by the pick's head at N3 (a cleaner picture needs its droop on the other side).
- Per-clip shapes change at a clip's first frame, by the approved rule: the hood side on through the strike, the sack hood and balaclava
  (strike, pick, rod), the newsboy's puff through the rod clip.
- The reach's two deep frames foreshorten long fronts to stay in the cell (the witch's brim 0.75-0.4 of its length, the straw's 0.5-0.3, the
  deerstalker's front peak to a stub).
- The deerstalker's front peak is 13 px side on (the side-on tool rule: a peak past the brow must reach head column 23 to be crossed).
- hd_index warns of colours in no slot's ramp on the hat sheets: the near-black line, the #ff00ff cut, the painted tool and the lamp glass,
  all by design.

The job (the coordinator, Dec 12): all 29 hats the maker offers, taken off the clothes artist so the player finishes sooner. Today's 9
(src/custom.js `LOOK_OPTS.hat`: cap, straw, bucket, beanie, cowboy, flat cap, beret, top hat, witch's hat) and the 20 art hats
(src/wardrobe_art378.js: trucker, backcap, hardhat, boater, newsboy, deerstalker, slouch, watchcap, earmuffs, hood, sackhood, fedora,
bowler, tricorn, minerhat, toque, peaked, balaclava, alpine, furhat). Every facing and clip, both bodies, drawn per pitch like the hair;
the hair under the hat; the hat rule facing N; tool-meets-hair on the rest; turned side on; its own outline; a lit edge from the hair at
night; the band rule; a cold read that names the hat at 1x. First a sample of the four hardest (cowboy, witch's hat, top hat, straw),
then the rest in batches, locked at 6+, after about two rounds, or on a plateau. Installed only once the coordinator approves.

Files: `tools/art2x/hats2.py` (the hats, their layers, checks and judge sheets; it imports clothes2.py and hair2v.py read only), at
install `src/hats2.js` (loaded after clothes2.js: one entry in build_release.py's LATE list; ?hd=1 only). clothes2.py, src/clothes2.js
and CLOTHES2.md stay the clothes artist's.

## How a hat is drawn (`hats2.py`)

- **Like the hair** (hair2v.py, LESSONS P1f "locked to the head"): each hat is a function adding its parts on the frame's head in the
  head's design space (hairs2.HC: front and back the face's middle at x 48, the crown at y 36, the brows at about 49; side on W's design,
  E its mirror), rendered ONCE per body, facing and head pitch on the bald head (hair2v.pitch_ref), and pasted on every frame at the
  head's whole-pixel offset, cut only where the frame has a part of a higher depth in front. A hat is rigid on the head: no
  follow-through. Drift is 0 px by construction and checked on 196 comparisons per hat and body.
- **The hair under it**: the layer marks the composer's cut in #ff00ff (wardrobe378.js wdComposeRows): in each of the hat's columns,
  every pixel above its lowest row, within 14 px of the head and hat, that the hat does not cover, and 6 px past the hat's sides the same
  above its end's lowest row (`CUT_SIDE`: the space buns and an afro poked out beside the top hat's narrow brim). What hangs below the
  brim shows. `hair-under` checks every one of the 26 styles on the idle, S W N E. The bold outline's doubled pixels lie outside every
  part and so have no depth: the sprite gives them the hat's (dropped by the paste, they left 1-5 px holes the hair showed through).
- **Materials**: key set (b) in the hat slots, so every dye works: `h2_hat` (hatColor, felt and straw to the light step), held lines
  (`h2_hatl` light, `h2_hatg` highlight, `h2_hatd` deep, `h2_hatb` base), the second colour `h2_hat2*` (hat2), `h2_met` (metal).
- **The brims** are seen a little from above (the 3/4 view): front and back the top surface an ellipse about the crown's foot, its near
  half in front of the crown, its sides curled (cowboy, top hat) or drooping (witch), the front dipping; side on a lens, the crown hiding
  its far half. Each brim's under edge is its night edge (`BIND`).

## The cowboy hat's four parked points (round 3: 5.5, CLOTHES2.md "Hat batch, first item")

1. **The crossing test** (`rule_frame`, the hat rule's check, every tool frame facing N, held or not). A tool clears the hat by 2+ px,
   is wholly hidden, or crosses it: past the hat's outline on two OPPOSITE ends along the tool's OWN axis (the principal axis of the tool
   round the overlap), 3+ px each, in front of the hat or behind it but never both (a tool in front in part and behind in part is
   "partly in the crown"), and no piece of it touching the hat beside the crossing. The crown on both sides of the blade is no crossing.
   `hat-rule-can-fail`: round 3's own frame (clothes2's cached cowboy layer at the axe's wind-up N, the crown yielded) fails "partly in
   the crown"; the same drawn here with the cut and no haft fails the same; round 2's whole hat fails "one side only".
2. **One depth for the tool at the N wind-ups.** DECISION, and why. The rig holds the hands in front of the face; from behind what shows
   of the pose is the arms raised up beside the neck to the nape (the critic read "hands at the nape"), so a raised axe reads as held
   behind the head. A hat sits nearer the camera than an axe held in front of the face, so with the rig's depth the hat hides the part
   of the tool it covers: a tall hat (the top hat, the witch's cone) hides the raised head wholly, which the rule allows, and the swing
   stays the locked swing. A low crown cannot: the axe's head reaches 4 px into the skull's top at the wind-up, so the tool would be
   partly in the crown. For a low hat (`over`: the cowboy, the straw) the tool is drawn IN FRONT on the frames where it would otherwise
   show partly: where nothing of the body lies over it (over the skull's top) the hat and the hair are cut (#ff00ff) and the game's own
   tool shows, its grade's metal; where the body lies over it the layer paints the tool, copied pixel for pixel from the shared tool
   sheet's back part, down over the band, the brim and the back of the head to the nape, where the raised arms show. So the haft runs
   on to the hands the eye sees: physically one picture (the axe swung back over the head, then over the top to land in front, which is
   how an overhead chop looks from behind). Without a hat nothing changes: the layer is the hat's, and today's locked swing is drawn as
   ever. Where a low crown hides the tool wholly (the axe's lift N1 under the crown's top, the hoe's edge-on blade at N2/N3, the haft's
   end as it swings down in front) the tool stays behind, hidden.
   INSTALL NOTE: where the axe's head reaches under the skull's top (axe N1-N3, rows 35-39) the painted copy includes iron-keyed metal
   (TOOL_PAL s b m l e); the engine regrades the tool sheet by the tool's grade (pl2.js pl2Tool), not the hat layer. Either hats2.js
   regrades those keys in a low hat's tool groups (the composed sheet then keyed by the grade too), or the paint keeps to the wood and the
   head's lowest rows hide behind the crown (a mixed depth the rule fails). The coordinator chooses.
3. **The binding a step darker**: the cream (#d8ccb0) held at its base step (round 3's was lit to the light step). Night: the binding
   is the hat's lit edge against the hair (0.349 by moonlight against the hair's 0.147 and the felt's 0.09).
4. **Side on longer than front on**: front on a tighter curl, 43 px across (round 3: 64); side on 48.4 (front 15.4, back 33). The rod
   fixes the front width: raised beside the head at its power and back-cast (front on x 19-23, from behind x 73-76 in the head's
   space) a brim tip 24-29 px out ends on it (a near miss), so a brim keeps 3 px clear (21.4 px half-width) or crosses it (32+). The
   side-on front reach stops 2+ px short of the axe's and pick's lead (15.4; 17 was within 2 px of the pick at W3).

Also changed: the band is the felt's deep step (round 3's), the brim's top surface 4-5 rows deep across the brow, side on the cattleman's
profile (the pinched front lower, a dip along the top where the crease runs, the back the tallest) and the brim's front dipping and back
flipping up a touch more; from behind the crown is as tall as front on and level on top (the raised axe and pick pass in front of it).

## The sample (s0): cowboy, witch's hat, top hat, straw

- **Witch's hat**: a tall cone (convex sides, 33 px over the brim) with a crooked tip bent back and to the wearer's right (one bend in
  3D: front on to the screen's left, from behind to the right, side on toward the back), a soft brim 43 px across (the rod) drooping a
  touch (more and its tip came within 1 px of the club raised beside the face at the strike's wind-up), a
  band in the second colour with a small metal buckle (front on and side on), two creases under the crook. From behind the cone hides
  the raised axe, pick and hoe wholly (hidden: the rule's third case). First pick hatColor #2a2236 (the wardrobe's), hat2 #7a4a98 (a step
  lighter than the wardrobe's #602e78: the brim's under edge in its highlight is the lit edge from the hair at night, 0.272 against the
  hair's 0.147; the wardrobe's purple tops out at 0.225).
- **Top hat**: a silk cylinder flaring a little to its top (25-26 px across, 27 over the brim), its top surface lit, one crisp sheen
  streak on the lit side (the highlight held), a band in the second colour, a narrow brim (37 px) curled at the sides. From behind it hides
  every raised tool wholly. First pick hatColor #1c1a20 (the wardrobe's), hat2 #a83030 (brighter than the wardrobe's #781e1e: its
  highlight under the brim, 0.248 by moonlight, parts the black brim from the hair).
- **Straw**: a wide flat round brim (43 px: the rod), a low rounded crown, a band, the weave as short dashes a step down on the crown and
  rings on the brim, the brim's under edge lit (a dark edge sat on the hair's value at night). Low crown: the tool in front at the wind-ups,
  as the cowboy's. First pick #e8cc76 (the wardrobe's) with a #7a3a2a band.

## Install notes (for after the coordinator's approval)

- Today's 9 hats carry the flag `hatTop` (wardrobe378.js), so the composer cuts the hair by the hat's top row and would DRAW the v2 cut's
  #ff00ff pixels: src/hats2.js must drop `hatTop` from a hat with a v2 sheet while a v2 compose runs (as clothes2.js swaps orders).
- The straw: wdMaps2 maps a straw hat's hatColor keys to the hat2 slot's colour (`e.id==='straw' ? 'hat2' : 'hat'`, the legacy straw
  art's), so the v2 straw would draw in the band's colour; hats2.js gives the v2 straw `bk.hatColor='hat'` inside a v2 compose only.
- First picks as `def` (flag on only): the witch's and top hat's second colours above, the cowboy's {hat '#3a2416', hat2 '#d8ccb0'}.
- The painted tool's metal (point 2's note).

## Status (Dec 12): the sample s0 built, NOT installed

- Folder judge/pl2_p1h_hats_s0/ (local): brief.txt, check.txt, idle_3x.png, hat_rule_N.png (its last row round 3 beside round 4),
  piece_<hat>.png, held.png, hair_under.png, strip_1x.png, today_vs_new.png. `python3 hats2.py judge s0 DIR`; the staged sheets
  `python3 hats2.py layers s0` into judge/_h2run/layers (56 sheets; hd_index --check against pl2.json: 56 of 56 ok, warnings only for
  the #ff00ff cut and, in the low hats' axe/pick/hoe groups, the painted tool's own colours).
- check.txt: 91 PASS, 2 FAIL (the straw's night gap to the skin, 0.032, put to the coordinator: a pale straw by moonlight is skin's value
  as the maker's white tops are; no straw-like pick passes both bodies, facing S the skin reads 0.31 and from behind on him 0.18).
  FLAGGED (threshold rule): the cowboy's night gap on him, 0.084. hat-rule-can-fail reads round 3's frame, the cut alone and round 2's
  whole hat, each a fault.
- Next: the coordinator's verdict on the sample (and the two rulings: the straw at night; the painted metal at install), then the other
  25 in batches: today's cap, bucket, beanie, flat cap, beret, and the art hats, grouped by kind (caps and peaked: trucker, backcap,
  peaked, newsboy, flat cap, cap; brimmed: bucket, boater, fedora, bowler, alpine, tricorn; knit and soft: beanie, slouch, watchcap,
  beret, toque, fur hat; helmets: hardhat, miner's helmet; the head coverings: hood, sack hood, balaclava, earmuffs, deerstalker).
  Each low crown takes `over`; a brim's width is set by the rod (21.4 px half-width or 32+); the hood, sack hood and balaclava cover the
  face and cut the beard too (the composer's cut hides beards), so their mouth and eye openings are drawn on the layer.

## The sample's verdict (the critic, blind: 5.5) and the coordinator's rulings (Dec 12)

TOP HAT 6.5, APPROVED (locked). Cowboy 5, straw 5, witch 5.5. The in-front depth for low hats is kept ("the more physical picture");
round 3's sunk axe is fixed. Notes, no action: the space buns vanish under the top hat (accepted); the pick's head drawn flat at N2/N3
is the locked shared tool sheet.

Rulings:
1. **Pale hats at night** (as the white tops' ruling 2): wherever a pale hat meets skin or hair, a line 0.08+ from BOTH parts them (the
   brim's under edge, the band, the outline), measured as a boundary test with a can-fail, not an area gap. The straw keeps a straw
   colour. BUILT in hats2.py (not yet passing for the straw, see the open item): `boundary()` (a hat px 4-beside a skin or hair px is
   parted when the other's px, or the hat's px or the one in from it, is 0.08+ from both medians, or the pair is 0.08 apart),
   `flat_edge` (its can-fail: every px within 2 px of the hat's edge painted its own median fill: 12 of 12 skin and 6 of 24 hair
   contacts unparted, a fault), `night_regions()` (shared with the area measure), `PALE_HAT` #e0d8c8 on the palest skin for every hat
   (`night-pale` in check_lines), and night-skin falls back to the boundary test where the area gap is under 0.08. Measured on the s0
   hats: every skin contact parted; hair contacts unparted on the straw (about 19 of 24 a frame, at the brim's under edge) and a few
   (5-19) on the other three.
2. **The painted metal: option (a)**. src/hats2.js regrades the TOOL_PAL iron keys (s b m l e) in a low hat's axe, pick and hoe groups
   to the tool's grade (pl2Grade(kind), as pl2Tool does), on v2 composes only, behind ?hd=1; the composed group sheet's cache key then
   carries the grade (pl2Get keys it by the look's sig: wrap it for those groups when the hat is a low one). A test (test_pl2 or a new
   test_hats2.js): with a gold or copper axe, the painted rows of the hat layer in the axe group show the same colours as the tool
   sheet's metal at the same frame. Install-time work.

FOUND AND FIXED while building ruling 1: no held material held its step in s0. The judge's list of held poses was named `HELD` and
overwrote, at import, the held materials' table of the same name, so setup() gave none of them a floor: the cowboy's binding, the
brims' under edges, the top hat's sheen and the held bands rendered across steps 1-4 (s0's sheets were drawn so; at 1x the bindings still
read). The list is now `HELD_POSES`; checked in a fresh process, `X2.FLOOR` holds h2_hatl 4, h2_hat2b 3, h2_hatg 5 and the straw's under
edge renders as one lit line. Round 2's sheets are the first drawn right.
With the floors in place, ruling 1's boundary test on the s0 shapes (both bodies, the eight night frames): top hat 0 of 468 contact px
unparted, witch 16 of 511, cowboy 29 of 580, straw 198 of 596 (all with the hair; every skin contact parted). The straw's lit under
edge is its light step (0.376 by moonlight) against its own median (0.26 front on, 0.35 side on) and the hair's (about 0.11-0.15): side
on it is under 0.08 from the straw, and where the contact is the brim's dark outline over the hair no line lies within a px. Round 2
(the straw redrawn wide and flat anyway, item 2): measure where the unparted px are (a map of `boundary`'s bad mask), then give the
straw a line both ways (its under edge in the band's deep step, about 0.08 by moonlight against the straw's 0.26 and the hair's
0.15+, or a darker notched edge as today's straw has).

## Round 2 (s1): built Dec 12, judge/pl2_p1h_hats_s1/ (local), NOT installed, sent to the coordinator

The coordinator's list was: (1) BLOCKING, side-on brims centred on their crowns; (2) the straw wide and flat; (3) one depth for the hoe at
N2/N3; (4) the witch's band at night. The top hat (approved) was re-checked under the new `turned`. Run with `python3 hats2.py lean s1
DIR` (the lean folder: old_new_idle_3x.png with s0's own rows over s1's, side_held.png with s0's W over s1's W and E, hat_rule_N.png,
strip_1x.png, today_vs_new.png, check.txt; brief.txt is written by hand). check.txt: 90 PASS, 11 FAIL, every FAIL put to the coordinator
(below).

1. **Side on, centred** (`brim_side`, `side_visible`): the brim is a lens centred on the crown's middle column, the same reach in front
   and behind. Cowboy and witch 25 (24.5 as drawn), straw 32 (as across front on), top hat 14 (13.5; s0's was 12 in front, 16 behind).
   The fronts are pulled low: cowboy dip 8 at the tip (`COWBOY_SIDE`), witch droop 6 (`WITCH_SIDE`), straw 4 (`STRAW_SIDE`).
   `turned` is rewritten (`brim_reach`, `CENTRE_TOL` 2): the reach either side of the crown's middle (taken over the crown's lower half,
   since the witch's tip bends) is compared, side on front against back and front on left against right. `turned-can-fail`
   (`cowboy_side_s0`, s0's own side-on brim kept only for this) reads 14.5 in front and 32.5 behind: a fault.
   **The tilt does not give the clearance (measured).** Side on, the axe's, pick's and rod's hafts stand at x 29-33 in the head's space on
   every row from 27 (the crown) to 63 (the chin): axe W3 and pick W3 at 33 on rows 37-40, the axe and pick at 29-30 from the brow down,
   and the rod at 31-33 throughout. No front that reaches past x 35 clears them at any height, so a front tilted down still meets the
   haft. Two choices remained: a short front (about 16 px, which the coordinator ruled out) or a front the haft CROSSES. s1 takes the
   crossing. The game stacks the tool's front part over the hat side on, so the haft is drawn in front from above the brim to below it.
   The side-on check (`side_meet`): within the head's own columns (`side_root`) the tool keeps 2 px off the hat (it would pass through
   the head or the crown). Past the brow it uses hair2v's tool-meets-hair reading (`meet_hat`), plus `plus_cross`. hair2v's `parallel`
   read a thick brim near its tip, as tall as the haft is long across it, as a lock the rod lies along. A plus-shaped overlap is kept as
   a crossing: the tool 3+ px past the hat at both ends along its own axis, the hat 3+ px past the tool on both sides, and meet_kind's
   crossing. `side-meet-can-fail`: the cowboy's brim at 21 px (its tip on the haft) reads kiss or miss at axe W3, pick W3 and axe E3.
   The lengths are the clean windows of a scan (the hafts at W1 24, W2 27, W3 30-33, E3 pick 30 leave narrow gaps): cowboy L 22 leaves a
   1 px gap at pick E3, L 23-24 a kiss or a gap at the W2 wind-ups, and 25 with a dip of 7-9 is clean. The witch is clean at 25 with a
   droop of 6; the straw at 32 with a dip of 4. The top hat's 14 clears everything.
2. **Straw** (`straw`, `STRAW_R` 32, `STRAW_CROWN`, `STRAW_THICK` 3.4, `STRAW_CURL` -0.4): 64 px across, with the rod crossing its tips
   front on and from behind. A low dome crown a step lighter than s0's (its weave every 4th row: s0's sat in the two darker steps and
   read khaki). The brim's top surface is lit, with sparse weave dashes. The rim has two rows of `notches` (2 px blocks every other one,
   h2_hatl and h2_hatm at step 2: today's 1 px checker doubled so it survives the halving). The under edge is lit (h2_hatl) and the
   bottom outline row is drawn in the band's dark (`hat_bind_out`, h2_hat2d). The tips droop 0.4: lifted, the club's top at the
   strike's wind-up kissed the under edge. Night lumas of the straw ramp by moonlight: 0.088, 0.181, 0.262, 0.347, 0.376, 0.396. The
   light end is compressed, so no lit line clears a median of 0.347, which is why the fill is kept mostly at step 2 (0.262) under a lit
   edge, with a dark band line for the hair. Boundary test: every contact parted but 1 px a frame facing S.
3. **One depth** (`COWBOY_BACK_TOP` 8.0; s0: 9.0): from behind, the cowboy's level top is the side view's tallest point. Both low hats
   now draw the tool in front at axe N2/N3, pick N2/N3 and hoe N2/N3 (over_frame), and both hide the axe's lift N1 behind the crown.
4. **Witch**: the band at h2_hat2l (the light step) and the buckle with a lit top and left edge (`hat_buckle_lit`, h2_metg). Side on,
   the cone's foot goes down into the brim (yb + 3.0): centred, the brim met it on a fraction and left a row of holes (hair-under failed
   on buzz and crop W/E).
5. `dark_bottom` (witch, top): the brim's bottom outline row in the band's dark. By day it looks the same; at night it parts a pale dye
   from the hair. `night-pale` on the top hat: 0 unparted (s0: 15-24 a frame); on the witch: 8 px a frame facing S.

**For the coordinator (s1's rulings asked)**
- **The reach and long brims.** The reach's two deepest frames (W2, W3, E2, E3) carry the head 25-28 px forward and bow it 8-10
  degrees, so any brim whose front reaches past the brow runs off the 96 px cell (hat-in-frame: cowboy 3-6 px, witch 3-5, straw 7-9).
  Combined with the hafts, the only side-on brims that both fit the reach and clear the tools are about 16 px either side: 32 px long,
  the head's own width. Either accept the cut on those frames, or use short brims everywhere side on. Short brims would make the straw
  twice as wide front on as it is long side on.
- The straw's last unparted px: 1 a frame facing S. It is the bold outline's doubled pixel below the brim's corner over the temple,
  dark (0.05) beside the shaded hair (0.11).
- night-pale on the cowboy: 15-22 px a frame, as at s0. Its cream band's ramp gives no dark line, so `dark_bottom` does not help it.
  It needs either its own dark key on the brim's bottom row, or a ruling.

Next, once s1 is approved: install behind ?hd=1 per the install notes (`python3 hats2.py layers s0 DIR` stages all four; the painted
metal's regrade, ruling 2), then the other 25 in batches. The side-on limits above apply to every brimmed hat in batch 2 (bucket, boater,
fedora, bowler, alpine, tricorn): front reach about 16 px and clear, or 25+ and crossed.

## The side-on hat rule (the coordinator's ruling 1 on s1, for EVERY brimmed hat)

Side on, the axe's, pick's and rod's hafts stand 29-33 px out from the crown, down to the chin. A brim reaching past the brow is CROSSED:
the haft is drawn in front, from above the brim to below it, with no kiss, no 1 px gap and no sliver (`side_meet` past the brow,
hair2v's reading with `plus_cross`). Over the head itself the tool keeps 2 px off the hat (`side_root`). The brim is centred on its crown
within 2 px (`turned`). Every frame keeps every hat px off the cell's two edge columns (`hat-in-frame`; the reach's bow below).

## s1's verdict and the lock round (Dec 12): STYLE APPROVED at 6.0; cowboy 6, witch 6, top hat 6.5 approved, straw 5.5

The coordinator's rulings, BUILT (hats2.py, tested: the checks below):
- **Ruling 2, the reach's bow**: in the reach's two deepest frames side on (`BOW_FRAMES`: reach 2 and 3, W and E), the brim in front of
  the crown's front foot turns down 40 degrees (`BOW_DEG`) and is drawn a share of its length (`BOW`: cowboy 0.7, witch 0.6, straw 0.4;
  each the most that keeps a px clear of the cell's edge columns). The back stays full. A per-frame shape: `sprite(..., bow)` keys it,
  `bow_of(F)` picks it, drift compares within it (0 px over 192 comparisons). Pivoted on the crown's middle, the turned brim ran across
  the face, so it pivots on the crown's front foot. hat-in-frame now PASSES on all four, both bodies.
- **Ruling 3, the near-black brim line**: every brim's bottom outline row is in `BRIM_INK`, the shared tool sheet's outline (26,16,12),
  which no dye moves (`h2_ink`, `dark_bottom`: cowboy, witch, top; the straw's `hat_bind_out`). INSTALL NOTE: it is an unkeyed colour
  on the hat layers, like the painted haft's wood. night-pale results: top hat PASS. Cowboy PASS on him, but on her facing S 8-16 px are
  unparted (the pixie's shaded fringe under the cream band). Witch: 8 px a frame facing S (the brim front over the fringe in shadow,
  hair median 0.109 by moonlight: a line there must be 0.19-0.20 or 0.36+, and the band's highlight under edge is 0.27 against the pale
  fill's 0.28). Straw: 1 px a frame facing S. Tried and reverted: leaving out the bold outline's doubled row under the brims made the
  straw worse (5 px).
- check run after these (scratchpad hats3/s1b_check.txt): 96 PASS, 5 FAIL (the straw's night-skin x2, night-pale cowboy, witch, straw).

The lock polish (the coordinator's list), as measured before it was built (DONE: "The lock round, built and installed" below):
- **Cowboy, the axe's wind-up E (and W)**: the brim's tip ends UNDER the wind-up haft. hair2v reads it as "behind a broad edge", so
  meet passes, but the critic is right: 0 brim px show past the haft. The wind-up haft stands at x 25-27 (head space), the lead's
  at 30-33 and the lift's at 24. So the tip is a clean plus only at L 30+ (and even at 31-32 only 1-3 px show past it, because the
  dipped tip is thin there), and 2 px clear only at L 19 or less (L 19: one 1 px gap at rod E2; side on 38 against front on 43). A
  strict "every overlap a full plus" rule added to side_meet failed every length 20-34 (plus_cross's axis test with the blade in the
  window, not debugged) and was reverted. Next session: debug plus_cross at axe W2 L 30, or take L 19 and fix rod E2.
- Cowboy hoe N2/N3, the blade lying on the level crown top: not begun (hide it, or show it 2+ px clear: COWBOY_BACK_TOP).
- Cowboy front-on crown, a clearer dent and pinch: not begun.
- Witch cone, the even horizontal ribs (`for yy in (16.0, 21.5)` in witch()): break them up; not begun.
- **INSTALL** of the cowboy, witch and top hat behind ?hd=1 (src/hats2.js, build_release.py's LATE list, the hatTop drop, the
  straw's hatColor map, the first-pick defs, the painted-metal regrade and its grade test, smoke flag off and on, test_hd, test_pl2,
  test_ramp2, hd_index with 0 errors): not begun.
- Straw last pass (uneven weave clusters, plain last 5-6 px of each tip, a taller dome, the reach's two frames at 3x in
  judge/pl2_p1h_hats_straw_r3/): not begun.

How the work was run (to save a fresh session the setup): a persistent worker builds hair2v's frames once and runs job files
(round 2: scratchpad hats3/daemon.py and run.sh, `cat job.py | run.sh name`, `rl()` reloads hats2; lk.py draws quick looks; s0's were
hpol/ and hats/). Without it, `python3 hats2.py judge s0 DIR` runs everything in one process (frames take about 2 minutes to build).

## The lock round, built and installed (Dec 12): cowboy, witch and top hat behind ?hd=1

The coordinator's rulings for the lock, as built (hats2.py; tests only, no critic round):
- **Cowboy, side on: the brim CLEARS the hafts.** Centred, `COWBOY_SIDE` L 17.5 (35 long), dip 6, flip 2. The ruling's 19 was measured
  again with a 2 px clearance (a chessboard distance of 3 from every tool px, both bodies, all 172 side-on tool frames): 19 left a 1 px
  gap at axe E3 and rod E2 and TOUCHED the rod's power frame W2 (the rod stands upright there, so no dip helps); 18 still a 1 px gap at
  rod W2; 17.5 is clear at any dip. New check `side-clear` (`CLEAR_SIDE`: cowboy, top) with its can-fail (the brim at 19 reads axe E3,
  axe W3, rod E2, rod W2). The strict "full plus" check was not revived. Front on `COWBOY_R` 19 (38 across, against side on 35), its
  curl starting early (`COWBOY_FRONT`: depth 5, curl 5.4, dip 3.4, curl_p 1.6), a taco's U sweep: at round 4's late curl the short brim
  left two tabs at the tips. The crown's foot is kept inside the brim (`over_bottom`: the curled tips had shown 3 rows of it).
- **Cowboy, hoe N2/N3, the lid**: the edge-on blade lay on the level top (rows 26-28, the top's own row). `COWBOY_BACK_TOP` 9.5 (was 8):
  the crown covers the blade, the hoe stays behind, hidden (the rule's third case), as the axe's lift N1. Showing it 2 px over needed a
  crown 5.5 px tall from behind. The crease's dent from behind is redrawn under the new top.
- **Cowboy, the front crown**: a V notch where the crease ends (3.4 px deep) between two rounded lobes, the sides drawn in toward the top;
  the pinches two dark strokes from the notch down and out (an inverted V), a lit ridge outside the left one and the left lobe's top lit
  (round 4's pinches were blots and the crown read as a lump).
- **Witch, the ribs**: `witch_creases` replaces the two even rows across the cone: two creases on the bend's INNER side only (front on
  the screen's left, from behind the right, side on the back), from the cone's edge, 62% and 38% of its width, curving down as they wrap
  round, their last third thinning (`WITCH_CREASES`).
- **Pale dyes at night (night-pale)**: under the binding a dark under-edge line (`under_line`: the line on the binding's old row, the
  binding a row up; `line_fix` after the render carries the near-black bottom round the curled tips and, where it is two px deep, gives
  the upper px the line's colour). Measured by moonlight in the pale dye: the cowboy's felt deep step 0.197 against his hat's 0.28-0.35
  and the hair's 0.11-0.15. DEVIATION, for the coordinator: **the witch's line is LIT** (`LINE_MAT`: the hat colour's light step held,
  0.40), because in the pale dye her hat's median is 0.27 and the shaded fringe 0.11: a parting line must be 0.03 or under (even pure
  black reads 0.032 by moonlight) or 0.35 and over, so no dark line can pass. By day her brim's edge reads purple binding, a lighter lip,
  the black line. night-pale now PASSES on the cowboy (459 contacts) and the witch (408); the top hat as before.
- **The straw's 1 px facing S** prints as a NOTE (`NOTE_1PX`, `note1`), the coordinator's ruling.
- Check run (scratchpad h2/lock_check2.txt): cowboy, witch, top: 83 PASS, 0 FAIL (the cowboy's night gap on him 0.084 still FLAGGED).

**Installed** (`hats2.write` of cowboy, witch, top into spr/hd: 42 sheets `pl2_hat_<id>[_<group>]_<m|f>` and their packs; hd_index 0
errors; index.json is HEAD's plus those 42 entries only). `src/hats2.js` (build_release.py's LATE369, after clothes2.js; returns at once
without ?hd=1):
- while a v2 compose runs (wdComposeRows with o.v2), a hat with a v2 sheet for the body drops `hatTop` (its own #ff00ff cut is read; with
  the flag the composer would cut by the top row and paint the cut), and a v2 straw gets `bk.hatColor 'hat'` (inert until the straw is in);
- the first picks (`HAT_DEF`, flag on only): cowboy #3a2416 / #d8ccb0, witch #2a2236 / #7a4a98, top #1c1a20 / #a83030. The witch's
  buckle keeps the look's metal (#c8a040 by default; hats2.py judged #e6be46): her item offers no metal slot, and an item def sets the
  look's shared slot;
- **the painted metal (ruling 2 on s0)**: for a low hat (cowboy, straw) on the axe, pick and hoe groups, `pl2Get` composes under the key
  `who|h2<grade>|group` with a copy of the look carrying the grade, and `wdMaps2` maps TOOL_PAL's iron keys (s b m l e) in the hat layer
  to that grade's metal (METAL_V2, as pl2Tool). The hat layer's wood and the near-black brim line stay unkeyed.
- `tools/art2x/test_hats2.js`: flag off unchanged (today's hats keep hatTop and their picks; hats2.js does not run); flag on the three
  hats have v2 sheets for both bodies and their picks, each worn on the default look is drawn from v2 with no #ff00ff px left and its
  pick showing; **the grade test**: with a copper and with a steel axe, every painted iron px of the cowboy's axe layer (40 at N1-N3)
  shows in the composed sheet the grade's metal and the same colour as the tool sheet's own regraded metal at the same frame and place,
  the two grades composed apart; no regrade for the top hat or the move group; no page errors. ALL PASS.
- Gate: smoke flag off and on (`state [32,true,true] ERR []`), test_hd, test_pl2, test_ramp2, test_hats2 ALL PASS; hd_index 0 errors.

## The straw, round 3 (Dec 12): judge/pl2_p1h_hats_straw_r3/ (local), NOT installed, sent to the coordinator

- The rim's weave as uneven clusters (`weave_clusters`, `STRAW_RUNS`): runs of 1-4 px on and off along the rim, the lower row the same
  runs shifted 3 px, so the clusters are one row here and two there (round 2's 2 px blocks every other one read as a dashed line).
- The last 6 px of each tip plain (`STRAW_TIP`, `tips_of`): no clusters and no dashes on the top surface there.
- The dome raised 2.2 px at its top (`STRAW_DOME`, `raised`), front and side; side on it reads as a crown, not a saucer. From behind it
  now covers the hoe's edge-on blade at N2/N3 (hidden, as the cowboy's), the axe and pick still crossing in front.
- Folder: old_new_idle_3x.png (r2 over r3), side_held.png, reach_deep_3x.png (the reach's two deepest frames side on, W2 W3 E2 E3, each
  body, r2 over r3, at 3x), hat_rule_N.png, strip_1x.png, today_vs_new.png, check.txt (30 PASS, 0 FAIL, 3 NOTE: the 1 px facing S).
  `lean_judge(['straw'], J, old=..., lab=('r2', 'r3'), reach=True)`; r2's renders are kept in scratchpad h2/straw_r2.
- For the coordinator's eye: in the reach's deep frames the bowed front (0.4 of its length, ruling 2) leaves the 32 px back full and
  flat, so the brim sits mostly behind the head there.

## Next: the other 25 in batches

Batch 1, the soft hats: beanie and beret (today's 9: `hatTop` like the sample's), slouch beanie, watch cap, chef's hat (`toque`) and
fur hat (art hats: they already carry `hairCut`, the #ff00ff cut, no hatTop). Today's reads to keep (spr/lpc/pl): the beanie's ribbed
dome with a knit tip; the beret's tilted disc with a stalk, past the head's sides; the slouch's ribbed bag; the watch cap's short dome
over a thick folded cuff; the chef's hat's puff over a band; the fur hat's fur cylinder. Then caps and peaked, brimmed, helmets, the
head coverings (HATS2 "Status" above).

## Batch 1, round 1: the soft hats (Dec 12): judge/pl2_p1h_hats_b1_r1/ (local), NOT installed, sent to the coordinator

Beanie, beret, slouch beanie, watch cap, chef's hat (`toque`), fur hat (hats2.py `BATCH1`; `python3 hats2.py lean b1 DIR` draws them
with `lean_judge(BATCH1, J, old='/nonexistent', lab=('today', 'r1'))`). Shared: `hspace` (textures locked to the head), `light` (the
normals' centre toward the screen's top left in every facing), `band_of_edge`, `radial_ribs` (knit ribs fanning from a point),
`col_ribs`, `soft_clip` (side on nothing in front of x 36.2: the axe's and pick's hafts at W3/E3 stand at 33), `bow_lean` (in the
reach's two deepest frames a tall soft hat leans back on its foot, 0.22 a px of height, to stay in the cell), `night_edge` (a lit row
one px in from a cuff's bottom). First picks: beanie #4a1e22, beret #2a2a3a, slouch #3e3452, watch cap #2a3e56, chef's #cfc8b8, fur
#3e3026. All six are low hats (`over`) and in `CLEAR_SIDE`.

New check `hoe-lid` (its can-fail: the cowboy at round 4's 8.0 from behind): facing N at the hoe's wind-up the edge-on blade wholly hidden
or 2+ px over the hat's top. check.txt after round 1b: 139 PASS, 34 FAIL. Fixed in 1b: side-clear and tool-meets (the fronts pulled
back), hat-in-frame (the lean), turned (the chef's band centred). Open (brief.txt): the lid on the beanie, beret and slouch (a ruling
asked: tops under row 31 there, or the blade crossing a narrow point); the hat rule facing N (axe N1 over the beanie and slouch tops,
hoe N2 into the beret, axe N3 at the fur hat's top: "one side only"); night-hair on the one-colour knits (a dark knit's light step
cannot reach 0.08 from the hair: a lighter pick or a second colour on the cuff) and night-skin 0.055-0.078 on him; the chef's whites
need the pale line along the band. Today's art hats carry `hairCut`, not hatTop, so at install hats2.js needs only their first picks
(their defs live in WARDROBE_ART).

State at the end of this session: the lock round committed and pushed (172a4daf); batch 1's code and lessons committed after it (not
installed). Next: the coordinator's verdict on the straw r3 and batch 1 r1, then batch 1 round 2, then caps and peaked, brimmed,
helmets, the head coverings. The worker (scratchpad hats3/daemon.py) was used throughout; my builds and test runs are in scratchpad h2/.

## The coordinator's rulings after the lock round (Dec 12), and the straw LOCKED (the critic's blind r3: 6)

- The witch's LIT parting line in the pale dye: APPROVED (no dark line can pass there).
- The four sample hats are approved; the straw installed with its lock polish (tests only, below).
- For batch 1: the hoe's lid is solved the topknot's way, a crown feature moved OFF the locked tools' columns (the beret's stalk off
  centre, the beanie's point toward the wearer's free side, the slouch's peak slanted to one side, the same side of the head in every
  facing); a blade lying on a top is never a crossing. The one-colour knits at night get a second-colour cuff or band with a lit edge
  (the band rule's way), or a lighter first pick where it passes; the chef's whites the pale line along the band. And the hat rule from
  behind fixed (axe N1 on the beanie and slouch, hoe N2 on the beret, axe N3 on the fur hat).

**The straw's lock polish, as built:**
1. The rim's weave (the critic: the lower row as the upper shifted 3 px read as a sewn zig-zag trim): each row its OWN uneven runs
   (`STRAW_RUNS`, periods 26 and 36 px, no run of 1 px), and each cluster kept or dropped whole by its place (`STRAW_DENSE`): one in ten
   on the lit left past the crown, most under the crown, all in the shade on the right.
2. With the dark clusters thinned the straw's median by moonlight rose to 0.35, and its lit under edge (0.38) no longer parted it from the
   shaded fringe (0.08): the under edge is now a DARK line front and back (the straw's deep step, 0.18; a part `hat_line`, so `line_fix`
   carries it round the slanted ends) and stays LIT side on, where her straw's median is 0.26 against hair at 0.11 (no dark line has a
   window there). Side on the rim's lower row is in the mid step (`hat_rimlow`), which holds that median off the step boundary (without it
   every line drawn flipped the median the other way). check: 36 PASS, 0 FAIL, 0 NOTE (the old 1 px facing S is parted too).

**The reach's two deep frames, for every brimmed hat** (the critic: the hat looked slid back with its front flopped down): the head's own
pitch there (8-10 degrees about the top of the neck, style2x HC.rot through `hpt`) already turns the whole hat with it, front down and back
up, rigid on the head; round 2's extra 40 degree turn of the front on top of it was the flop. `BOW_DEG` is 0, and the front is only
foreshortened by the least the cell needs in that frame (`bow_k`: the longest share, from 1.0 down by 0.05, that keeps every hat px a px
off the cell's two edge columns): the cowboy needs none (1.0), the witch 0.75-0.4, the straw 0.5-0.3. hat-in-frame still checks it.
The cowboy and witch are re-cut (their move groups only: the reach frames), the top hat unchanged (0 px).

**Note for the remaining batches (the coordinator, note only):** a brim casts no shadow on the forehead or the fringe. A 1-row shade under
the front brim on the face would help every brimmed hat. Cheapest route: a row of see-through dark px (alpha about 60) under the brim's near
half, which the composer already blends over whatever is beneath (wdComposeRows: "a brim's soft shadow"), so it darkens skin or any fringe
alike without knowing the hairstyle. The checks would need to treat such px as shade, not hat (hatmask counts alpha > 0). Not built.

## Batch 1, round 2 (Dec 12): judge/pl2_p1h_hats_b1_r2/ (local), NOT installed, sent to the coordinator

Under the coordinator's rulings (above): crown features on the wearer's left, off the tools' columns from behind (`FREE_X` 33, `free_x`:
the beanie's point with its dome 2 px lower, the slouch's slanted peak, the beret's stalk with a fuller disc that hides the hoe, the fur
hat's level top); second-colour cuffs and bands in cream (`KNIT2` #e8e2d4, `cuff_parts`: the fill at the light step held, ribs every fourth
column a step down, the near-black bottom row, a line over it: the cream itself, or the felt's deep step on the beanie and watch cap,
`CUFF_LINE`); the beret's disc with the cowboy's under line; the chef's whites with a LIT line and a lit row one px in along the lower
silhouette; darker first picks (beanie #381418, slouch #2c2440, watch cap #1c2638). Checks changed for all hats: `turned` only where
there is a brim part; night-skin measured on the hat's own colour (a second colour has the band rule); `line_fix` also gives the line to
the inner px where the bold outline doubles a band's end sideways (`ENDS_FIX`, batch 1 only: the installed hats' sheets are unchanged, 0 px).
check.txt: 166 PASS, 7 FAIL, all the pale-hat boundary test (1-9 px a frame on some frames) and the chef's whites 2 px at the band's corner:
in the maker's palest colour a knit and its cream cuff share one value by moonlight and the window for a parting line is 0.19-0.20 at best,
moving with every line drawn (brief.txt). For the coordinator: more rounds of line-chasing, or a ruling (a NOTE, as the straw's 1 px).

**The coordinator's ruling on round 2 (Dec 12):** the pale-hat boundary test on the soft hats is a NOTE (`NOTE_PALE`), with its counts per
hat in check.txt (beanie 11 px in 2 of 16 frames, beret 7 in 4, slouch 2 in 2, watch cap 13 in 2, chef's hat 8 in 4, fur hat 27 in 3); the
critic's eye decides; do not chase the line window. Regenerated check.txt: 166 PASS, 1 FAIL, 6 NOTE. The one FAIL, not covered by the
ruling: the chef's whites in their own first pick, 2 px a frame on him facing S at the band's corner (`night-skin toque m`, the boundary
test). Batch 1 round 2 is with the critic.

**State at the end of this session (for a fresh session):** installed behind ?hd=1: cowboy, witch's hat, top hat, straw (all locked).
Batch 1 (beanie, beret, slouch, watch cap, chef's hat, fur hat) round 2 drawn and committed, not installed, awaiting the critic's verdict;
on approval: `hats2.write` each into spr/hd, hd_index, index HEAD's plus those entries, HAT_DEF in src/hats2.js for the two today's hats
(beanie, beret: they carry hatTop, dropped in a v2 compose already) and the four art hats' first picks (their defs live in WARDROBE_ART:
set them flag-on only, as clothes2.js does for art items), test_hats2.js extended, the full gate. Then the remaining 19: caps and peaked,
brimmed (the brim-shadow note above), helmets, the head coverings. Tools: the worker scratchpad hats3/daemon.py (`./run.sh name < job.py`,
`rl()` reloads hats2), my build in scratchpad h2/bld (serve it on a free port; h2/runs/gate.sh runs the gate), the batch-1 r1 patch
history in h2/b1r2_patch.py.

## Batch 1 round 2's verdict (the critic, blind: 5.5): BERET 6.5 and CHEF'S HAT 6 APPROVED; watch cap 5.5, beanie 5, slouch 5, fur hat 5

### The beret and the chef's hat LOCKED and installed behind ?hd=1 (Dec 12), with the lock polish (tests only)

- **Chef's hat, the framed label**: the lit line round the band made a box whose corners stuck out past the band. The puff's lit lower
  edge (`low`) now lies only on its row straight over the band (round 2 ran it round the puff's overhanging corners), and in `sprite()`
  (`CORNER_FIX`) a line px on or under the near-black bottom line's row is that line (the bold outline doubled at the band's lower corners
  side on and line_fix lit those px). The band's four corners in its outline columns take the line (front and back only), which also
  clears round 2's last FAIL (night-skin on the whites' own pick, 2 px a frame facing S at the band's corner).
- **Chef's hat, one depth across the wind-up** (`over_of`, `WINDUP` 2 and 3): on a hat outside the locked sample, where a tool is drawn in
  front at one wind-up frame facing N it is drawn in front at the other too (round 2: the pick in front at N2, hidden at N3: it passed
  through the head). The pick's head at N3 then lies over the puff; its tip reached the dip between the third and fourth lobes (1 px under
  the outline), so the dips are 2.0 (round 2: 2.4) and the outer lobes 1.4 px higher (`TOQUE_LOBES`; the four lobes still read at 1x; a
  dip of 1.0 flattened them). The hat rule gains a state, `wholly_front`: the tool wholly in front where it overlaps the hat, running on
  past the outline at one end (the haft to the hands), its other end 2+ rows inside the outline (`FRONT_DEPTH` 3) except where it leaves
  the hat. Can-fail `wholly-front-can-fail`: round 2's lobes (`toque_r2`) read "one side only". The installed sample is unchanged (0 px
  over its 56 sheets: `over_of` skips SAMPLE).
- **Beret (and fur hat) at the pick's N3, the head "resting on the top edge"**, measured. From behind the overhead heads sweep head
  columns 36-55 over rows 13-32 (axe N2 top rows 17-20, axe N3 22-25, pick N2 13-31 on a slant, pick N3 20-32, its underside flat at
  rows 27-29 over columns 43-50), and the hoe's edge-on blade lies at rows 27-28, columns 42-53. A low hat's top must cover the blade
  (row 26 or higher there) or clear it by 2 (row 31), and must leave the axe's head at N3 showing over it: row 26 is the only top that
  does both (the beret's, the fur hat's, the beanie's in round 3), and there the pick's N3 underside lies 1-3 rows inside it. A scan of
  every top row per column against all four heads (3 rows inside, 2 clear, or crossing by 3 each way) leaves only tops at rows 8-15 over
  columns 41-55: no low hat can meet it. What propped the head on the beret was its STALK: round 2's upright stalk (column 38 from behind,
  rows 24-27) stood on the head's left end at N3 and poked 1-2 px over it at N2. `BERET_STALK` (34.5, 2.5, 3.6): on the disc's high
  shoulder, bent out toward the wearer's left, 2 px off the pick's head with its outline at N2 and N3; front on a small bent tail on the
  high side; side on its base set into the disc (round 2's floated a px over the top: a dot). The disc itself is unchanged. FOR THE
  COORDINATOR: the pick's head at N3 still crosses the disc's top edge at a slant (in front, the haft crossing the disc); a cleaner
  picture needs the beret's droop on the wearer's LEFT (its top then rises under the head's rising right end), a change to the approved hat.
- check (scratchpad h3/lock_check.txt): beret and chef's hat 65 PASS, 0 FAIL, 1 NOTE (the beret's pale-dye boundary test, the ruling's
  NOTE: 7 px in 4 of 16 frames).
- **Installed**: `hats2.write` of beret and toque into spr/hd (28 sheets and their packs); hd_index 0 errors; index.json is HEAD's plus
  those 28 entries only. src/hats2.js: HAT_DEF beret #2a2a3a / #e8e2d4, toque #cfc8b8 (an art hat: its entry is in WD.cats via wdArt, the
  def set there, flag on only); the beret (today's, hatTop dropped in a v2 compose already) offers the second colour slot flag on
  (`SLOT2`: its band is drawn in hat2); LOW gains beret and toque (their axe, pick and hoe layers paint the tool's iron, regraded).
  test_hats2.js: flag off the beret keeps its one slot and no def, the chef's hat its art def; flag on both have v2 sheets, their picks,
  hatTop only on today's hats, the beret's hat2 slot, each worn drawn from v2 with no #ff00ff left; the grade test also on the beret's
  axe layer (copper: every painted iron px the tool sheet's own metal); the regrade for the beret and the chef's hat. Gate: smoke flag off
  and on, test_hd, test_pl2, test_ramp2, test_hats2 ALL PASS; hd_index 0 errors.

### Batch 1 round 3 (Dec 12): beanie, watch cap, slouch, fur hat: judge/pl2_p1h_hats_b1_r3/ (local), NOT installed, sent to the coordinator

Built in hats2.py (brief.txt in the folder says it for the critic):
- **The cuffs as a fold** (`sag_poly`, `sag_band`, `proud`, `fold_parts`, `CUFF_SAG` 1.6): the foot and the cuff's top edge sag at the
  middle front and back, the cuff a px proud at its sides, its fill at the second colour's base step (`h2_hat2b`), the screen's left
  third at the light step, the right third at the new held mid step (`h2_hat2m`), the crest lit, ribs a step down; the line and the
  near-black row under it. Tinted picks `KNIT2_OF` (beanie #9a5a58, watch cap #5a7088, slouch #7a6890, fur #8a7258), darker than the
  face by day. DEVIATION (for the coordinator): not the cream's moonlight value (0.41): dropped to its base step the cream reads 0.385,
  under the skin's 0.307 + 0.08; the tints read 0.20-0.21, 0.10 under the skin. `CUFF_LINE`: the light step, the watch cap's the
  highlight step (its deep cuff pulls the hat's median to 0.20, and the light step's 0.25 sat within 0.08 of it at axe S2).
- **Beanie**: `BEANIE_TALL` 5.8 (the dome over round 1's; from behind it covers the hoe's blade and the axe's lift), ribs up the dome,
  the knot dropped. **Watch cap**: `WATCH_CUFF` 8.0 under its short dome.
- **Slouch**: `SLOUCH_DOME_F`, `SLOUCH_BAG_F` (front on, z 48.5: under the head and the ear), `SLOUCH_BAG_N` (from behind, one part with
  the dome, its own normals, over the band), `SLOUCH_S` (side on behind the head), `SLOUCH_FOLDS`.
- **Fur hat**: `FUR_CLUMPS` (two staggered rows of clumps, each its own size; from behind those over head columns 41-51 top out at row
  23.4-23.8: one at 22.4 swallowed the axe's head at N3, "one side only"), the clumps' lit crescents and creases (`hat_furd`, the deep
  step held), the roll (`FUR_ROLL` 6.4, `FUR_ROLL_N` 6 clumps, its middle a band so the scallops show on its edges).
- `lean_judge` takes any old batch (the old folder's hids.txt names its rows); round 2's renders are in scratchpad h3/r2.
- check.txt: 116 PASS, 0 FAIL, 4 NOTE (the pale-dye NOTE; its counts rose on the beanie, slouch and fur hat: a pale knit over a mid fold).

## The paste's clean-up fixed (Dec 12, the coordinator's order; the clothes artist's finding in acc2.py): hair2v.py is now mine

hair2v.paste (hair and beards) and hats2.paste (hats) cleaned up after a cut over the WHOLE sprite: once a part in front (a hand at the
face) dropped any pixel, hair2v recoloured or dropped every lone pixel of the sprite (a glint, a diagonal edge's single step) and hats2
dropped every 1-2 px piece, so those pixels changed on that frame alone, 2-20+ px from the hand: a one-frame flicker in the game. A part
in front cuts some pixel on nearly every frame (buzz: 319 of 324 on him), so the clean-up ran almost everywhere.
- **Fixed**: `hair2v.PASTE_CLEAN` 'near' (the default): the clean-up only on the 8-neighbours of a dropped pixel; 'whole' is the old
  pass (for the can-fails), 'none' the paste with no clean-up (the check's reference). `PASTE_CUT` keeps the last paste's cut. hats2.paste
  takes the same modes (a 1-2 px piece is dropped only where it touches the cut; `CUT_LAST`).
- **Checks**: `paste-clean` per style, beard and hat and body (`hair2v.cleanup_reach`, `hats2.cleanup_reach`: every pixel the clean-up
  changes lies beside the cut); can-fails: buzz (f) at axe S5 pasted the old way (2 lone px recoloured, measured 4 px from the hand;
  `CLEAN_CANFAIL`), and for the hats the cowboy (m) at axe W5 with a lone speck planted over its top (`plant_speck`; no installed hat
  has a 1-2 px piece away from a cut).
- **For the clothes artist (acc2.py, not mine)**: its `paste-cleanup-can-fail` calls `HV.paste(...)` with the default to get "the old
  way"; the default is now the fixed pass, so that call must pass `clean='whole'` (or its can-fail reads clean). acc2's own `paste` calls
  HV.paste with `cut=False` and is unchanged.

**Batch 2's side-on visors, measured (for the next session)**: side on (W, head space) on head rows 38-52 the hafts stand at x 26-30 (axe,
pick and rod at W3) and 30-33 (the rod's power, W2), and the axe's head at its lead (W3) fills x 19-32 on rows 38-46. A cap's visor that
reaches past the brow is crossed by those hafts: it lies at rows 48+ (2 px under the axe's head), reaches x 23 or less (3+ px past the
hafts in front), and the check is `side_meet` with `plus_cross`; otherwise it stops behind x 36 (`SOFT_FRONT`), no visor at all.

**Measured (old 'whole' against the fixed 'near', every frame of every installed layer, both bodies)**: 34 of the 72 layer-bodies
change: 30 hair (bangs, bob m, braids, buzz f, curlylong, halfup, lob, long, mohawk, mullet, pigtails, pixie f, ponytail, shaggy, slick f,
swoop, wavy), 4 beard (full and goatee, each body, 1 frame each), no hat. 1288 frames, 1683 px. EVERY changed px is a lone px (no
same-colour neighbour in the paste before the clean-up): 1483 of them 2-20+ px from the cut (the flicker), 200 beside it (0-1 px: the
old pass's chained changes, a lone px it dropped further out altering what a px beside the cut saw). In the sheets: 176 of the 420 hair
and beard sheets change (1678 px; 5 px of the measure lie under the sheet's cell, rows past FH), exactly the measured ones.
**Checks with the fix**: every hair and beard check (hair2v.main on the 26 styles and 4 beards): 543 PASS, 3 FAIL, the 3 the known queued
polish (LESSONS P1f hair b1 polish: the mohawk's 1 px slivers at pick N1 and hoe N2/N3, shaggy's 3 px hoe sliver at N1), identical with
the old clean-up; paste-clean 60 of 60 and its can-fail PASS; drift 0 px everywhere. Silhouettes (sprite-based, the paste not involved):
the known crop-sidepart 0.86 facing N (b2r2's). The six installed hats: 182 PASS, 0 FAIL, 1 NOTE (the beret's pale-dye NOTE); their
sheets unchanged (0 px). Reinstalled: the 176 sheets and their packs; index.json unchanged (no entry changes: the boxes are the same).

## State at the end of this session (Dec 12, for a fresh session)

- Installed behind ?hd=1 (locked): cowboy, witch's hat, top hat, straw, beret, chef's hat.
- Batch 1 round 3 (beanie, watch cap, slouch, fur hat) is with the critic: judge/pl2_p1h_hats_b1_r3/ (local; brief.txt, 116 PASS,
  0 FAIL, 4 NOTE). On approval: `hats2.write` each into spr/hd, hd_index, index HEAD's plus those entries only, src/hats2.js HAT_DEF
  (beanie {hat #381418, hat2 #9a5a58}; the art hats watch cap {#1c2638, #5a7088}, slouch {#2c2440, #7a6890}, fur hat {#3e3026,
  #8a7258}: their WD.cats entries come from wdArt, the defs set there as the beret's), SLOT2 for the beanie (today's: its fold is hat2)
  and for the art hats whose items offer no hat2 slot (watch cap, slouch, fur hat), LOW gains all four, test_hats2.js extended, the gate.
- Then the remaining 19 in batches, none begun: caps and peaked (trucker, backcap, peaked, newsboy, flat cap, cap: the visor survey
  above), brimmed (bucket, boater, fedora, bowler, alpine, tricorn: the side-on hat rule, the brim-shadow note), helmets (hard hat,
  miner's helmet), the head coverings (hood, sack hood, balaclava, earmuffs, deerstalker). Carry the cuff lesson: any band or cuff a
  fold of the hat. Every low hat's crown from behind: row 26 or higher over head columns 42-53 (the hoe's blade), and its top over
  columns 41-51 no higher than about row 23.5 (the axe's head at N3 must show over it); `over_of` gives one depth across the wind-up.
- Tools: the worker scratchpad hats3/daemon.py (`./run.sh name < job.py`; `rl()` reloads hats2; it holds hair2v as patched in this
  session: a fresh worker loads the committed hair2v), quick looks scratchpad h3/zc.py (`zoomcells`), my build scratchpad h2/bld served
  on port 8793 (8791 is another worker's), the gate scratchpad h3/runs/gate.sh (`ONLY=hats` runs test_hats2 alone).

## Batch 1 round 3's verdict (the critic, blind): BEANIE 6, WATCH CAP 6, SLOUCH 6 APPROVED; fur hat 5.5

### The beanie, the watch cap and the slouch LOCKED and installed behind ?hd=1 (Dec 12), with the lock polish; the beret reinstalled

The coordinator's lock polish (tests only), as built in hats2.py:
- **The pale dye, looked at** (scratchpad h4/out/pale_p1.png, pale_p2.png: the maker's palest #e0d8c8 on the palest skin, by moonlight, at
  4x, the boundary test's unparted px marked). The jump in the counts (round 2 to 3) is the cuff's bottom edge, a whole edge: round 3's
  tinted folds put their lit line at the tint's light step (0.25), within 0.08 of the PALE knit's median (0.30), so the test counts every
  px along it; by eye the tinted fold (0.20) stands over the shaded fringe (0.11) and does not merge with it on the beanie or the watch
  cap. The slouch's pale slack lay straight on the hair from behind and side on: it now has a dark under-edge (`slack_edge`, the felt's
  deep step held, `hat_sline`), one px in from the outline along the slack's lower half wherever the outline lies under it, outward of it
  or diagonally (round 3's under edge alone missed the steep outer side from behind). By day in the pale dye it reads as the slack's
  shadowed edge. MEASURED, for the coordinator: from behind the pale slouch's median is 0.21 by moonlight, so its deep step (0.20) cannot
  part it numerically (a dark line wants 0.13 or under and 0.19 or over at once); the slack's fill (0.20-0.26) stands two steps over the
  hair (0.11). night-pale counts after the polish: beanie 175 px in 15 of 16 frames, watch cap 9 in 2, slouch 207 in 14 (the NOTE).
- **Watch cap, the panels**: `fold_parts` lets the borders between the fold's lit, base and shaded thirds wander row by row
  (`FOLD_WANDER`: two runs of steps of -1 to +2 px in the head's rows, so the two borders interlock and never run parallel). The same fold
  is drawn on the beanie, the slouch and the fur hat's roll.
- **Slouch, the band**: thickened from 4.6 to 6.2 px (`SLOUCH_BAND`, the beanie's) and tinted toward its knit (`KNIT2_OF` #5e4a82, round
  3's pale lavender #7a6890); its line the highlight step (0.256 by moonlight, 0.11 over the hair).
- **Slouch facing E** (STANDARD 7): the wearer's left, where the slack hangs, is the far side: `SLOUCH_S_FAR`, the slack 3.2 px less
  behind the head and 4.8 px shorter than facing W, its own folds (`SLOUCH_FOLDS['E']`).
- **Beanie, the knit tip** (`BEANIE_TIP`, `beanie_tip`): on the wearer's left shoulder (from behind head column 34.6, off the tools'
  columns 36-55, front on mirrored), 5.2 px across at its base, 3.4 px over the outline, leaning out 1.6; side on it shows facing W on the
  top a touch behind the middle, and facing E the dome hides it.
- **Beret, the coordinator's ruling: the droop to the wearer's LEFT** (`BERET_DROOP` 1): front on the disc droops to the screen's right,
  from behind to the left, so from behind its top rises to the right under the pick's head at N3, which rises the same way (round 2 and
  its lock drooped to the wearer's right, and the head slanted across the top edge). The stalk stays where it was measured clear (from
  behind head column 34.5, bent out), now on the drooping side. hat-rule and hoe-lid pass.
- check (scratchpad h4/out/check_p1.txt and check_slouch.txt): the four hats 125 PASS, 0 FAIL, 4 NOTE (the pale-dye NOTE; the beret's 7 px).
- **Installed**: `hats2.write` of beanie, watchcap, slouch and beret into spr/hd (56 sheets and their packs; the chef's hat written to a
  scratch folder for the diff: 0 px, the other installed hats untouched). hd_index 0 errors; index.json is HEAD's plus those 56 entries
  only (checked equal to hd_index's own output). src/hats2.js: HAT_DEF beanie #381418 / #9a5a58, watchcap #1c2638 / #5a7088, slouch
  #2c2440 / #5e4a82; SLOT2 gains the three (their folds are hat2: the beanie is today's, the watch cap and the slouch art hats with one
  slot); LOW gains the three (their axe, pick and hoe layers paint the tool's iron, regraded). test_hats2.js: flag off the beanie keeps its
  one slot and no def, the watch cap and the slouch their art defs and one slot, no hatTop; flag on all nine installed hats have v2 sheets,
  their picks, hatTop only on today's, the hat2 slot on the beret and the knits, each worn drawn from v2 with no #ff00ff left; the regrade
  for the knits on the axe, pick and hoe; the fur hat not yet installed. Gate: smoke flag off and on, test_hd, test_pl2, test_ramp2,
  test_hats2 ALL PASS.

### The fur hat, round 4 (Dec 12): judge/pl2_p1h_hats_fur_r4/ (local), NOT installed, sent to the coordinator

The critic's first fix (METHOD step 3, STANDARD 5): light the crown as ONE mass. Built (`furhat`):
- Each clump's place in the one light (`FUR_LIT` 0.62, `FUR_DARK` 0.95: its centre on the screen against the mass, 0 the top left):
  a lit crescent only on the top-left tufts; the outline lit one px in where it faces the light (top and left, the left 72%); the right
  and lower tufts a step darker (`hat_furdk`, h2_hatm, never under the mid step), no crescent. Creases softened to the held mid step
  (`hat_furs`, h2_hatn) everywhere except where a crease meets the outline (deep creases joined across the lit side read as cracks).
- Tufts (`tuft`, `FUR_TUFT` (1.7, 0.8, 0.7)): each clump drawn out to a tip pointing down and away from the crown's middle; down both
  sides short teeth (`fur_teeth`, `FUR_TEETH`: 2 px, one every 4 px along the outline) point down and out. Front on and from behind no
  fur px past head column 26.5 on the wearer's right (`FUR_ROD`: the rod at its power and cast stands at 19-23; the tufts came within 2 px).
- First pick #363230 (a dark charcoal) with a taupe roll #7a6e60: a mid grey #5c5650 sat 0.046 from his skin by moonlight and #4e4a46
  0.059 from behind (his shaded neck reads 0.177); #363230 clears it by 0.086, her 0.217.
- check.txt: 41 PASS, 0 FAIL, 1 NOTE (pale dye 49 px in 9 of 16 frames; round 3: 99). r3's renders: scratchpad h5/r3_fur (HEAD's
  hats2.py loaded as its own module, `hats2_r3.py`).
- On approval: install as the knits (HAT_DEF furhat {#363230, #7a6e60}, SLOT2 and LOW gain it, test_hats2's not-yet hat moves on).

Tools this session: workers scratchpad h4/daemon.py and h5/daemon.py (`./run.sh name < job.py`, `rl()` reloads hats2), quick looks
h4/lk.py (`zoomcells`, `pale_strip` with the unparted px marked, `pale_counts`), the gate h4/runs/gate.sh (the build h2/bld on 8793:
`python3 build.py` there after a src change).

## Batch 2 round 1, the caps (Dec 12): judge/pl2_p1h_hats_b2_r1/ (local), NOT installed, sent to the coordinator

cap, trucker, backcap, peaked, newsboy, flat cap (hats2.py `BATCH2`; `python3 hats2.py lean b2 DIR` or `lean_judge(BATCH2, J,
old='/nonexistent', lab=('today', 'r1'))`; brief.txt in the folder says it all for the critic). Shared: `visor_side` (`VISOR_SIDE`: root
column 36, row 47.4, 13.6 long, a 2 px drop, 3.6 thick; `back` for the backward cap), `visor_front` (a lens under the crown's foot, its top
plane held at the light step, its front edge a row in the deep step, the near-black bottom row), `visor_parts`, `foot_line` (the lit edge
one px in from the crown's foot, `CAP_LINE`: a second colour's light step, the peaked cap's gold), `seams`, `cap_crown` (side on clipped
behind column 36.2: `soft_clip`), `tweed`. Per hat: `cap(c, hid, back)`, `backcap`, `trucker` (front panel and mesh), `peaked` (`PEAKED`:
the plate, the band, side on the plate behind column 37.2), `newsboy`, `flatcap` (`FLAT_F`, `FLAT_N` from behind higher, `FLAT_S` the wedge).
Also: `seat_line(hat, hid)` with `CUT_SIDE_OF` and `CUT_REACH_OF` (the flat cap and the newsboy: the mohawk's crest, tallest over the brow
side on, stood 14+ px over their low fronts); `TODAY_HATS` gains the six. The installed hats' sheets are unchanged (0 px over 42: cowboy,
slouch, straw written to a scratch folder).
- The side-on survey (scratchpad h4/j14.py): the male rod's power frame (W2) stands at head column 33 on every row 26-59, so a brim either
  stays behind 36.2 or is crossed reaching column 23 or less at rows 48+. Every bill crosses (tool-meets-hat passes); the newsboy's and the
  flat cap's short brims are lips over the brow side on.
- Night: from behind his shaded neck reads 0.177, so a cap's median must be about 0.10 or under, and no dark cap's own light step clears the
  hair by 0.08: every cap has a lit edge in a second colour along the crown's foot (a cream piping, a taupe lining edge, the peaked cap's
  gold piping running on as its chin cord). The cap, backcap, newsboy and flat cap gain a hat2 slot at install (SLOT2).
- check.txt: 162 PASS, 13 FAIL. FOR RULINGS: night-pale on all six (as the knits' NOTE?); night-skin trucker m 0.012 (its cream mesh from
  behind against his shaded neck; a lighter mesh fails the band rule against his face, a dark one loses the night edge). Open for round 2:
  night-hair front on (peaked 0%, newsboy 44-58%, flat cap 24-27% at axe S2: the foot edge stops short of the bill's ends at the temples).

## The fur hat LOCKED (the critic's blind r4: 6) and installed behind ?hd=1 (Dec 12): batch 1 complete

The lock polish (tests only), as built in `furhat`:
- The critic's first fix (METHOD 4): the crown's top edge redrawn (`fur_top`, `FUR_TOP`): from the top centre outward each tuft's root lies
  under the tip of the tuft before it, its hump near the old edge a third of the way out, then it lies down to its tip at the outer end,
  which stands over the next root (round 4's tips rose to a point and read as spikes).
- The side teeth uneven (`FUR_TEETH`: gaps 3-6 px, lengths 1-3, each side its own phase) and the roll's scallops too (`FUR_ROLL_V`: each
  clump's width, shift and height).
- Every clipped side gets its teeth (`FUR_WALL` 2.6: the side is cut that far further in, the teeth reach out to the clip): side on the
  front behind column 36.2 (facing E the shaded front read as a wall), front on and from behind the rod's side.
- The flecks quieted: a soft crease only on the lit top-left tufts, none under 3 px; elsewhere it melts into the tuft.
- check: 42 PASS, 0 FAIL, 1 NOTE (the pale-dye NOTE, 123 px in 9 of 16 frames). Installed: 14 sheets and their packs; index.json is HEAD's
  plus those 14 entries (hd_index also indexed the clothes artist's uncommitted accessory sheets: left out). src/hats2.js: HAT_DEF furhat
  #363230 / #7a6e60, SLOT2 and LOW gain it. test_hats2.js: flag off its art def and one slot; flag on its sheets, pick, hat2 slot and the
  regrade; the not-yet hat is now the trucker. Gate: see the commit.

## Batch 2 round 2, the caps (Dec 12): judge/pl2_p1h_hats_b2_r2/ (local), NOT installed, sent for the critic at 0 FAIL

The coordinator's rulings on round 1, as built:
1. The pale dye on the caps a NOTE (`NOTE_PALE` gains the six).
2. The trucker from behind: the parting-edge rule (`NIGHT_SKIN_EDGE`, `skin_part_share`: where night-skin's area gap fails, a line 0.08+
   from both along 60%+ of the skin contact; can-fail `skin-edge-can-fail`, `skin_flat`: the edge and the skin beside it in the skin's
   commonest lit colour, 0 of 20). A near-black seam (`hat_seam`, h2_ink) round the strap's opening where the mesh meets the skin; the mesh
   keeps its value. (Measured: the scalp seen through the opening is lit, so the contact was already parted locally, 20 of 20.)
3. The night edge at the temples front on: the peaked cap's chin-cord buttons in gold at its peak's ends (`hat_button`); the newsboy's and
   flat cap's lining along the brim's front edge (`visor_parts(edge_mat=)`).
4. The sporty caps' cream piping held at its base step (`CAP_LINE` h2_hat2b), as the cowboy's binding.
- check.txt: 170 PASS, 0 FAIL, 6 NOTE.

## State at the end of this session (Dec 12, for a fresh session)

- Installed behind ?hd=1 (locked): cowboy, witch's hat, top hat, straw, beret (reinstalled, drooping to the wearer's left), chef's hat,
  beanie, watch cap, slouch beanie, fur hat: the sample and batch 1, ten hats.
- With the critic: batch 2 round 2, the caps (judge/pl2_p1h_hats_b2_r2/, 170 PASS, 0 FAIL, 6 NOTE). On approval install as batch 1's:
  HAT_DEF from HATS[hid]['defs'] (the art hats' entries come from wdArt; today's cap and flat cap carry hatTop, dropped in a v2 compose
  already), SLOT2 for the cap, backward cap, newsboy and flat cap (their items offer no hat2), LOW gains all six (the painted iron
  regraded), test_hats2.js extended, the full gate. Unkeyed colours on their layers: BRIM_INK (the bills' bottom rows, the trucker's seam).
- Then the remaining 13: brimmed (bucket, boater, fedora, bowler, alpine, tricorn: the side-on hat rule, centred brims crossed or clear,
  the brim-shadow note), helmets (hard hat, miner's helmet), the head coverings (hood, sack hood, balaclava, earmuffs, deerstalker).
  Carry the caps' night lesson: a dark crown needs a lit edge in a second colour where it sits on the hair.

## Batch 2 round 2's verdict (the critic, blind: 6) and the next steps (Dec 12, written at the end of this session's context)

APPROVED: cap 6, trucker 6.5, backward cap 6, peaked 6, flat cap 6. Newsboy 5.5, BLOCKING. NOTHING of batch 2 is installed yet; the code is
committed (ea3fe41e) and all its checks pass (judge/pl2_p1h_hats_b2_r2/, 170 PASS, 0 FAIL, 6 NOTE). A fresh session does, in order:

1. **Install the five with the coordinator's lock polish (tests only)**, then the full gate:
   - Cap and trucker facing S: the bill read as a 2-3 px strip no wider than the crown with no shadow on the forehead. Widen it past the
     crown (`visor_front` x0/x1 a few px past the crown's foot, the trucker passes its own) and build the brim-shadow note (HATS2 "Note for
     the remaining batches"): one row of see-through dark px (alpha about 60) under the bill's near half on the brow, which the composer
     blends over skin or fringe (wdComposeRows' "brim's soft shadow"). The checks must treat those px as shade, not hat: `hatmask` counts
     alpha > 0, so give hatmask (and `sprite`'s `hat`) an alpha floor or a shade mask; check that the paste, drift and night measures skip them.
   - Peaked cap side on: its peak copies the baseball bill (13.6 px, nearly flat): shorter and steeper. The side-on rule still holds (a front
     past column 36.2 must be crossed and reach column 23 or less at rows 48+, or stay behind 36.2): measure with `side_clear`/`meet`; a steep
     peak dropping below row 52 in front of the face may clear the hafts lower down (the survey h4/j14.py gives the tools' furthest-forward
     column per head row: rod W2 at 33 on every row 26-59).
   - Flat cap facing N: its brown (#463a2c) sits on the default brown hair and reads as darker hair: a first pick off the hair's hue (a grey
     or olive tweed), tested with `night_frame` on both bodies (from behind his shaded neck reads 0.177: the median must stay about 0.10 or
     under, or pass by the parting-edge rule).
   - Trucker side on: the panel-mesh border is dead vertical (`trucker`: `panel = m & (hx < 50.5 - 0.12 * (hy - 25.0))`): slant it with the
     crown (a steeper coefficient, or follow the crown's front curve offset back).
   - The bills' cream outline side on (the top two rows, `visor_parts`'s `hat_visorlit` at the light step of the cap's colour, or the piping
     colour where it borders) is the brightest line on the head by day: calm it a step, as the piping (`CAP_LINE` base step).
   - `turned` reads "no brim" for the caps (`brim_reach` needs a 'hat_brim' part): extend it so a visor ('hat_visor' parts) must point toward
     the facing side on (W: the visor's columns left of the crown's middle; E right; the backcap the other way), with a can-fail (the cap's
     visor drawn with `back=True` must fail).
   - Install: `hats2.write` of cap, trucker, backcap, peaked, flatcap; hd_index; index.json HEAD's plus those entries only (the clothes
     artist's uncommitted sheets get indexed too: merge as this session did, then keep the trailing newline); src/hats2.js HAT_DEF from
     `HATS[hid]['defs']` (hatColor -> hat), SLOT2 for cap, backcap, flatcap (their items offer no hat2; the trucker and peaked do), LOW gains
     the five; today's cap and flat cap carry hatTop (dropped in a v2 compose already); test_hats2.js extended (flag off: today's cap and flat
     cap keep one slot and no def; the art hats their art defs; flag on: sheets, picks, hat2 slots, the regrade; the not-yet hat the newsboy).
2. **Newsboy round 3** (BLOCKING, the critic's first fix, the cold-read rule, STANDARD 7): side on it reads as a beanie. Swell the crown's front
   2-3 px at 1x (4-6 at 2x) past the brim's root so it overhangs the lip, high at the front top and sloping back (`NEWSBOY_S`; the crown may
   not pass column 36.2 side on, so draw the lip lower and further back, or ask whether the overhang may cross the hafts like a bill). Front on
   it must read apart from the flat cap by more than width and colour: the puffy paneled crown (lobes between the eight seams) and a button on
   top (off the tools' columns from behind? a button at the top centre lies inside the outline, not on it: check `hat_rule` and `hoe_lid`).
   Keep night-skin on him at 0.08+ (it is 0.081). Tiny folder judge/pl2_p1h_hats_newsboy_r3/ (`lean_judge(['newsboy'], J, old=<a folder with
   r2's idle_3x.png and held.png made from HEAD's hats2.py as h5/hats2_r3.py was>, lab=('r2', 'r3'))`).
3. Then the remaining 13: brimmed (bucket, boater, fedora, bowler, alpine, tricorn), helmets (hard hat, miner's helmet), the head coverings
   (hood, sack hood, balaclava, earmuffs, deerstalker).

Tools: workers scratchpad h4/daemon.py and h5/daemon.py (may need restarting: `cd h4 && nohup python3 daemon.py <abs>/h4/q > daemon.log 2>&1 &`,
then `./run.sh name < job.py`; `rl()` reloads hats2), h4/lk.py (`zoomcells`, `pale_strip`, `pale_counts`), the gate h4/runs/gate.sh after
`python3 build.py` in h2/bld (served on 8793).

## The five caps LOCKED and installed behind ?hd=1 (Dec 12), with the coordinator's lock polish (tests only)

As built in hats2.py (check: scratchpad h6/check_lock2.txt, the five caps 152 PASS, 0 FAIL, 5 NOTE: the pale-dye NOTE on each):
- **Cap and trucker facing S, the wider bill** (`CAP_BILL_F`): 3 px past the crown's foot each side (cap 27.6-68.4, trucker 27.2-68.8; the rod
  front on stands at head columns 19-23, so a bill keeps to 26.6-69.4), its ends bent down (`droop` 1.4 / 1.0) and 2 px thick (`end_th`: a
  point read as two pale tips). The trucker's bill drops 5.2 at its middle (`TRUCK_DEPTH`, round 2's 3.6 read as a strip) and has a cream
  sandwich edge (`TRUCK_EDGE`, the mesh's base step): the widened dark bill lay over the hair at the temples where the piping had met it
  (night-hair 23-38% lit, the gap 0.017); with the edge, 100% lit. (With the shallow bill and the edge it read as a bowler's brim by moonlight.)
- **The brow shade** (`BROW_SHADE`, `brow_shade`, `SHADE_A` 60, `SHADE_RGB` the brim ink): facing S one row of see-through px straight under
  the bill's lowest px in each of its columns, only over the bald head (never in the air past it), kind 4 in the sprite, the visor's depth
  (a hand in front drops it). The composer blends it (wdComposeRows' soft shadow). The checks treat it as shade: `is_shade` and `hatmask`
  (so drift, hat-in-frame, the tool and hat-rule checks and the night's hat px skip it), the paste's clean-up labels only `hatmask`,
  `figure` blends it as the composer does (`shade_blend`, `FIG_LAST`), and `night_regions` reads the px beneath it as skin or hair at
  their shaded value. Checks `brow-shade` (32 px on each body, 0 read as the hat, all over the figure) and its can-fail `shade-skip-can-fail`
  (`SHADE_SKIP` off: hatmask counts all 32). test_hats2: every shade px in the game's composed sheet is the shade blended over what the
  hatless look has there (32 of 32, cap and trucker).
- **The bills' bright outline** (`CALM_BILL`): it was not the visor's lit top but `line_fix`'s line: where the bill's near-black bottom is
  two px deep (the bold outline doubles it) the upper px took the piping's colour (cream). Side on (and front on for the widened bills) that
  line on a visor is a step down its ramp. The visor's lit top is as round 2.
- **Peaked cap side on** (`PEAKED_PEAK`, `visor_side(p=, taper=)`): L 13.0, drop 6.0, p 0.9, th 3.6, taper 0.5: a stiff wedge sloping down
  25 degrees (round 2: 13.4 long, drop 3, the baseball bill). It must still cross the hafts (they stand at head columns 24-33 on every row to
  the chin, the rod's power at 33): scanned on every side-on tool frame, both bodies (`side_scan` in the worker): L 12.6-13.0 with a drop of
  5.8-6.4 clean; 12 and 11 kiss the pick's lift, 13.4 at 6 and 14 at 6-7.5 kiss or miss the rod's lift and cast; th 2.4 kisses.
- **Flat cap** first pick #3a3e38, a slate grey-green tweed off the hair's hue (round 2's brown read as darker hair from behind); by moonlight
  from behind 0.090 from his shaded neck (olive #3e4034 0.087, #424632 0.082, #4a4c3e 0.075; the brown 0.090).
- **Trucker side on** (`TRUCK_SEAM` (51.0, 0.42)): the panel's seam with the mesh runs from near the button down and forward to the bill's
  root (round 2's 0.12 stood dead vertical).
- **`turned` for visors** (`visor_reach`, `VISOR_PARTS`, HATS['backcap']['back']): side on a visor points the facing's way (the backcap's
  the other way: its middle column against the crown's middle), front on and from behind it is centred within 2 px. Can-fail
  `turned-visor-can-fail`: the cap drawn with its visor backward reads a fault facing W and E.
- Installed: `hats2.write` of cap, trucker, backcap, peaked, flatcap into spr/hd (70 sheets and their packs; cowboy, beret and fur hat
  written to a scratch folder: 0 px changed). hd_index 0 errors; index.json is HEAD's plus those 70 entries only (checked). src/hats2.js:
  HAT_DEF from HATS[hid]['defs'] (the trucker's, the backcap's and the peaked cap's metal too: their items offer the metal slot), SLOT2 gains
  cap, backcap, flatcap, LOW gains the five. test_hats2.js: flag off today's cap and flat cap keep one slot and no def, the art caps their
  art defs and slots; flag on all fifteen installed hats have sheets and picks (defs compared key-order free: an art def merged with a pick
  keeps the art's order), the hat2 slots, the regrade for the caps and the cap's grade test (139 iron px), the brow shade; the newsboy not yet.
- Gate (the coordinator's, Dec 12: test_tile2 and test_outfit2 added): smoke flag off and on (`state [32,true,true] ERR []`), test_hd,
  test_pl2, test_ramp2, test_hats2, test_tile2, test_outfit2 ALL PASS; hd_index 0 errors (scratchpad h6/runs).

## The newsboy, round 3 (Dec 12): judge/pl2_p1h_hats_newsboy_r3/ (local), NOT installed, sent to the coordinator

Built in hats2.py (`newsboy`, `newsboy_side`, `newsboy_front`; round 2's side shape kept as `NEWSBOY_S` / `newsboy_r2` for scans; the
folder's old rows drawn from HEAD's file, scratchpad h6/hats2_r2.py and h6/newsboy_r2/):
- Side on (`NEWSBOY_SWELL` fx 30.0, fy 40.2, under 44.6): high at the front top and sloping back, the front puffed 6.4 px past the lip's
  root (3.2 at 1x), its underside a step darker over the lip, not clipped at 36.2. In the reach's two deep frames its reach is
  foreshortened by `bow_share` (shares 0.85-0.2: hat-in-frame).
- Front on (`NEWSBOY_LOBES` 39.4, 56.6, `NEWSBOY_LOBE_DIP`, `NEWSBOY_TOP_S` 29.8): eight panels radiating from the button (`NEWSBOY_BUTTON`,
  a nub on the top outline front on and side on, inside it from behind), each a lobe lit on its left share and shaded past its right
  (`NEWSBOY_PANEL_LIT`: front 0.38/0.78, behind 0.22/0.62), the seams two steps down. From behind the top stays at 31.2.
- Night: on him from behind 0.105 (round 2: 0.081; with the front's lit share from behind it was 0.081 again).
- check.txt: 44 PASS, 0 FAIL, 3 NOTE (the pale dye; `overhang-cross` on each body).
- **For the coordinator** (the ruling: the overhang crossed like a bill): side on the hafts stand at head columns 24-33 on every row to the
  chin and, on the puff's rows 34-47, the axe's and pick's heads at their leads (W3, E3) fill 19-33 (survey: scratchpad h4/j38.py). A scan
  of the front from column 32 to 21 (`side_scan`): only 29.8-30.2 is clean, and there the tip ends UNDER the tool in 6 frames per body
  (axe W3/E3, pick W3/E3, rod W2/E2: 0 px in front; the new NOTE `overhang-cross`, `cross_show`, measures the hat px in front of the tool),
  which tool-meets-hat reads as "behind the tool". A crossing showing the puff on both sides of a haft needs it past 25-28 for the rods and
  past 19 for the heads at their leads. Asked: accept the hidden tip in those frames, or another ruling.
- On approval: install as the caps (HAT_DEF newsboy {hat #3a3838, hat2 #9a8e78}, SLOT2 (its item offers no hat2), LOW, test_hats2's
  not-yet hat becomes none or the next batch's first, the full gate).

## State at the end of this session (Dec 12, for a fresh session)

- Installed behind ?hd=1 (locked): the sample (cowboy, witch's hat, top hat, straw), batch 1 (beret, chef's hat, beanie, watch cap, slouch
  beanie, fur hat), batch 2's cap, trucker cap, backward cap, peaked cap and flat cap: fifteen hats.
- With the coordinator: the newsboy round 3 (above) and its overhang question.
- (Superseded: see "The critic's verdicts on the newsboy r3 and batch 3 r1" at the end.)
- Next (then): the remaining 7: helmets (hard hat, miner's helmet), the
  head coverings (hood, sack hood, balaclava, earmuffs, deerstalker). Carry the caps' night lesson (a dark crown needs a lit edge in a second
  colour where it sits on the hair) and the newsboy's: nothing past the brow on rows 34-47 side on can be crossed (the axe's and pick's
  heads at their leads fill columns 19-33 there). The hood, sack hood and balaclava cover the face and cut the beard (their openings drawn on
  the layer). On install a batch-3 hat needs SLOT2 where its item offers no hat2 (the bucket is today's: one slot) and LOW (all six).
- The gate is now: smoke flag off and on, test_hd, test_pl2, test_ramp2, test_hats2, test_tile2, test_outfit2, hd_index 0 errors
  (scratchpad h6/runs/gate.sh; the build scratchpad h2/bld on port 8793, `python3 build.py` there after a src change).
- Tools: workers scratchpad h4/daemon.py and h5/daemon.py (`./run.sh name < job.py`, `rl()` reloads hats2), quick looks h4/lk.py
  (`zoomcells`, `pale_strip`), `side_scan(hid)` (defined in the h4 worker's namespace by h4/j31.py: every side-on tool frame's side_meet,
  about 7 s a hat), the side-on tool survey h4/j38.py (per head row and frame, the tool's columns).

## Batch 3 round 1, the brimmed hats (Dec 12): judge/pl2_p1h_hats_b3_r1/ (local), NOT installed, sent to the coordinator

bucket, boater, fedora, bowler, alpine, tricorn (hats2.py `BATCH3`; `lean_judge(BATCH3, J, old='/nonexistent', lab=('today', 'r1'))`;
brief.txt in the folder). Shared: `brim_parts` (a brim's lit top, its near edge a step down, the binding and the dark under-line, as the
cowboy's), `CLEAR_SIDE` gains all six, `TODAY_HATS` gains them, `ZFIX` (sprite(): a hat px over the head part, the hat's outline drawn on
the head, takes the hat's depth; it kept the head's 50 and the paste dropped it, a 1 px hole on the bucket side on; the installed hats keep
theirs), `CROWN_SKIP` (turned: a feather, bow or cockade is no part of the crown's middle), `CUT_REACH_OF['bucket']`.
- Bucket (`BUCKET_F` R 18.6, droop 3.0: from behind at 19.6 or droop 3.8 the tip touched the club's end at strike N3; `BUCKET_CROWN_F/S`,
  `BUCKET_SIDE` L 17), the brim's two stitched rings, the foot's stitched seam; low (from behind its top at 31.4).
- Boater (`BOATER`, `BOATER_BAND`, `BOATER_SIDE_L` 15.4: the flat brim at rows ~41 sits beside the axe's and pick's heads at their leads, 17
  and 16 left 0-1 px), the top 25.4 (covering the hoe's blade), `BOATER_LINE` (the under-line LIT, the straw highlight: the pale straw's
  window for a dark line is empty by moonlight; with the dark line its own pick failed night-skin's boundary test, 6-12 px a frame).
- Fedora (`FEDORA_CROWN_S`, `FEDORA_SIDE` dip 6: at 4.6 the tip came 1 px off the axe's lead W3, `FEDORA_F`, `FEDORA_BACK_TOP`, `FEDORA_BOW`,
  `FEDORA_BIND` the ribbon's light step), first pick #342e2a / #8a7a62 (the wardrobe's #4a4038 / #1e1a18: the felt 0.070 from his skin by
  moonlight and its dark ribbon no lit edge, night-hair 0%).
- Bowler (`BOWLER`, `BOWLER_SIDE_L` 14.4), the binding the band's highlight, first pick #1e1c22 / #6a6070 (the wardrobe's dark band gave no lit
  edge: night-hair 0%).
- Alpine (`ALPINE_CROWN_F/N/S`, `ALPINE_F`, `ALPINE_SIDE`, `ALPINE_FEATHER` on the wearer's left, `ALPINE_BIND` the cord's light step), first
  pick #2c3824 / #9a4430 (the wardrobe's green 0.052 from his skin by moonlight: green reads light; #26321e 0.096).
- Tricorn (`TRICORN_F/N/S`, walls round a low crown, the braid in metal on the walls' top edge (the top edge's row is the outline: the braid
  on the row under it), `TRICORN_LINE` the walls' foot line in the braid's metal, the cockade on the wearer's left), first pick #1e1c22.
- The night measures (`night_regions`) no longer count the tool a low hat's layer paints in front at the N wind-ups as hat (L0's hatmask):
  the boater's last unparted px at axe N2 were the painted haft.
- check.txt: 187 PASS, 5 FAIL: night-pale on the bucket (65 px in 13 of 16 frames), fedora (60 in 8), bowler (5 in 1), alpine (47 in 4),
  tricorn (161 in 16), put to the coordinator (the knits' and caps' NOTE?). The tricorn's: the felt's deep step at the walls' foot parted
  nothing in the pale dye (237), its light step cut it to 41 but broke night-hair in its own black; the metal passes night-hair (161).

## The critic's verdicts on the newsboy r3 (6.0) and batch 3 r1 (5.5), the coordinator's rulings, and the four installed (Dec 12)

APPROVED: newsboy 6, fedora 6, bowler 6.5, tricorn 6. NOT YET: bucket 5.5, boater 5.5, alpine 5.

The coordinator's rulings, as built (hats2.py; tests only for the four):
1. **Night-pale is a NOTE on batch 3 and every remaining hat** (`NOTE_PALE` gains bucket, boater, fedora, bowler, alpine, tricorn and batch 4's
   seven), the counts kept in check.txt (judge/pl2_p1h_hats_b3_r1/check.txt rewritten: 187 PASS, 0 FAIL, 5 NOTE; the sheets unchanged).
2. **The newsboy's hidden tip, split by held and transitional frames** (`cross_show` returns held, `held_pose`: hair2v's `held` plus the
   rod's power, cast and wait): a tip under the tool in a transitional frame is reported (the axe's and pick's leads, frame 3, 60 ms), in a
   held one it fails. **The rod clip's own shape** (STANDARD 7's per-clip rule, `CLIP_VAR` {'newsboy': {'rod': 'clear'}}, `var_of`, `spr`,
   the sprite keyed by it): side on, for the whole rod clip from its first frame, the puff's front rounded at `NEWSBOY_ROD_FX` 37.4 behind
   36.2 (in front of 36.2 nothing keeps 2 px off the rod's power, which stands at 31-33 on every row; at 36.6 the clip cut it flat), fixed
   through the clip (drift 0 over 192). Checks `overhang-cross` (now PASS/FAIL: held frames none; transitional axe W3/E3, pick W3/E3
   reported) and `clip-clear` (every rod frame side on 2+ px off the tool, 18 a body). Applies to any batch-4 hat in the same case.
3. **SIDE-OF-WEARER BUG (blocking, STANDARD 7): facing W shows the wearer's LEFT, facing E the RIGHT.** Round 1 drew the alpine's feather, the
   fedora's bow and the tricorn's cockade (all on the wearer's left) facing E: now facing W (`ALPINE_FEATHER['W']`, the bow and cockade
   `c.fac == 'W'`). New check `wearer-side` (`SIDE_FEATURE`, `wearer_side`): front on the feature on the screen's right of the head's middle,
   from behind on its left, and more of it facing W than E. Can-fail `wearer-side-can-fail`: the alpine with round 1's feather
   (`ALPINE_FEATHER_R1`) reads 0 px facing W, 26 facing E. **The installed hats audited**: none has a one-sided part drawn the wrong way;
   their one-sided shapes are in their crowns, as recorded: the beanie's tip shows facing W (the dome hides it facing E), the beret droops
   to the screen's right front on and its left from behind, the slouch's slack is the far side facing E (`SLOUCH_S_FAR`); the witch's tip
   bends to the wearer's right (front on the screen's left, from behind its right); the cowboy's, straw's, top hat's and caps' bands and
   badges are symmetric. Nothing flipped.
4. **The side-on brim the LONGER view** (LESSONS P1h s0): bowler `BOWLER['R']` 14.2 (curl 3.0) and `BOWLER_SIDE_L` 15.4: side 29 against front
   27 (round 1: 27 against 33; 15.8 side on comes 1 px off the axe's and pick's leads); fedora `FEDORA_F['R']` 16.6: side 34 against 33
   (round 1: 37). FOR THE COORDINATOR, not changed (approved, installed): the cowboy is 34 side on against 37 front on, the top hat 27 against
   37 (measured with brim_reach).
5. **The tricorn's walls in `turned`** (`WALL_PARTS`, `brim_reach(parts, mid=)`, `HEAD_MID_SIDE` 50.5): walls are centred on the head's middle
   (its crown is hidden by them); side on round 1's back corner reached 3.6 px further than the front point: `TRICORN_S['back']` 66.6 (from
   69.0), now within 2 px. **The tricorn in the palest dye** (161 px in 16 of 16 frames, a NOTE): a dark parting line at the walls' foot was
   tried in round 1 and is not cheap: the felt's deep step parted nothing (237 px), its light step cut it to 41 but broke night-hair in the
   black; the line stays in the braid's metal (passes night-hair).
- Check (scratchpad h6/check_lock_b3.txt): newsboy, fedora, bowler, tricorn 138 PASS, 0 FAIL, 4 NOTE (night-pale).
- **Installed**: `hats2.write` of newsboy, fedora, bowler, tricorn (56 sheets and their packs; the trucker re-written to a scratch folder:
  0 px changed). hd_index 0 errors; index.json is HEAD's plus those 56 entries only. src/hats2.js: HAT_DEF newsboy #3a3838 / #9a8e78,
  fedora #342e2a / #8a7a62, bowler #1e1c22 / #6a6070, tricorn #1e1c22 / metal #c8a040; SLOT2 gains the newsboy (its item offers no hat2);
  LOW gains the four. test_hats2.js: the four's flag-off art defs and slots, flag-on sheets, picks, the newsboy's hat2 slot, the regrade; the
  alpine the not-yet hat. Gate: smoke flag off and on (`state [32,true,true] ERR []`), test_hd, test_pl2, test_ramp2, test_hats2, test_tile2,
  test_outfit2 ALL PASS; hd_index 0 errors.

## For a fresh session: batch 3 round 2, then batch 4

**Batch 3 round 2 into judge/pl2_p1h_hats_b3_r2/** (the critic's and the coordinator's points; old rows from batch 3 r1: draw them from
HEAD's file of commit a6014ce3 as h6/hats2_r2.py was for the newsboy, or with `lean_judge(..., old=judge/pl2_p1h_hats_b3_r1)` after writing
hids.txt `bucket,boater,fedora,bowler,alpine,tricorn` and an idle_3x.png/held.png there with zoom_sheet/held_sheet from that file):
- **Boater**: side on it reads as a box (30 against 39 front on, the worst ratio). Make the side the longer view: front on the brim narrower
  (`BOATER['R']` 19.6 down, the curl up a touch) and side on as long as the tools allow (`BOATER_SIDE_L` 15.4 is the most that clears the
  axe's and pick's heads at their leads at its rows ~41: a front lowered (dip) below row 47 could reach further, the cowboy's way).
- **Bucket**: reads as a pork-pie or derby in olive and is close to the fedora. Its brim must droop down ALL ROUND (the bucket's signature)
  so it reads apart at 1x: a deeper, steeper sloped brim (`BUCKET_F` depth, curl more negative, dip; `BUCKET_SIDE` dips) within the club at
  strike N3 from behind (R 18.6 / droop 3.0 was the limit found) and side-clear; a softer, rounder crown than the fedora's.
- **Alpine**: the feather side is fixed (facing W). Give it an outline apart from the fedora: a tapered, PINCHED crown (narrower top, a
  deeper front pinch), the cord band, and the brim turned UP at the back (more flip, `ALPINE_SIDE['flip']`; front on the back brim showing
  over the crown's sides).
- **Night**: the bucket, fedora and bowler look alike by moonlight (dark domes with a light rim). Give them distinct outlines and values: the
  bucket a mid canvas (its whole sloped brim lit), the fedora's tan band (installed), the bowler's dome sheen; test each with night_frame.
- Then install the approved ones as the four were (HAT_DEF; the bucket is today's: one slot, SLOT2; LOW).

**Batch 4** (hard hat, miner's helmet, hood, sack hood, balaclava, earmuffs, deerstalker): none begun. The rules as batch 3, plus: the
held/transitional split and the per-clip shape (CLIP_VAR) for anything that ends under a tool in a held frame; the wearer-side check for any
one-sided feature (the deerstalker's ear flaps tied on top are symmetric; the miner's lamp is centred); night-pale a NOTE. The hood, sack
hood and balaclava cover the face and cut the beard (the composer's cut hides beards): their eye and mouth openings drawn on the layer;
their sides side on reach the shoulders (the tools' hafts at 24-33 on every row to the chin: clear or crossed). Today's art in
spr/lpc/pl/pl_hat_<id>.png for the reads to keep.

## Batch 3 round 2 (Dec 12): bucket, boater, alpine: judge/pl2_p1h_hats_b3_r2/ (local), NOT installed, sent to the coordinator

The critic's and the coordinator's points on round 1, as built in hats2.py (brief.txt in the folder; old rows drawn from the r1 shapes):
- **Bucket** (`bucket`, round 1 kept as `bucket_r1`): the brim a SKIRT (`skirt`: a frustum sloping down all round from the crown's foot, its
  outer edge `h` lower than its root in every facing, only its near half and the slanted sides showing; round 1's dip cancelled its droop, a
  level band). `BUCKET2` (front: root half-width 13.4, outer 16.6, drop 5.6), `BUCKET2_S` (side: 17.0 either side, drop 5.2): side 33 against
  front 33. The crown a softer dome (`BUCKET_CROWN_LY` 36: lit at its own value), the sloped top lit (`BUCKET_LIT` h2_hat, pattern +1), two
  stitched rings, the binding LIT (`BUCKET_BIND` h2_hat2l) straight over the near-black row with NO dark line between (by moonlight the mid
  canvas sits near the skin, and the bottom row beside dark hair needs the lit px in from it); `ENDS_FIX` gains the bucket and an empty
  'hat_line' in the binding's material makes line_fix carry the lit binding round the tips. First pick `#7a7458` / `#c8bc9c` (round 1:
  olive #4a4a34). Night-skin passes by the ruling's boundary test (area gap 0.033: every contact parted).
- **Boater**: `BOATER` R 16.4 (round 1: 19.6), crown 2 px narrower, SHALLOW (top 31.4, round 1 25.4: a 13 px crown over a short brim was the
  box; 31.4 keeps 2+ px over the hoe's blade, the tools in front at the wind-ups), `BOATER_BAND` 3.2, `BOATER_FRONT` depth 4.6. Side on the
  front tip cannot pass column 35.6 (the axe's and pick's heads at their leads, rows ~41), so `BOATER_SIDE_X` (42.2, 63.4) sits the crown 2 px
  further back and `BOATER_SIDE_L` 17.2 (scanned: 16.4-17.2 clear there; at the old place 15.4 was the most): side 34 against front 33.
- **Alpine**: `ALPINE_CROWN_F/N/S` tapered and pinched (front on a 7 px top between two pinched corners, the crease's V notch, a dent either
  side); `ALPINE_UP` the brim turned up at the back (front on the far half rises beside the crown as two bound wings, 'hat_brimup' and
  'hat_upbind'; from behind the near half is the turned-up cuff with its bound edge on top); `ALPINE_SIDE` L 17.2 with the front pulled down
  5.6 (scanned clear) and the back flipped 6.4; `ALPINE_F` R 16.8: side 34 against front 33.
- check.txt: 107 PASS, 0 FAIL, 2 NOTE (night-pale: bucket 47 px in 11 of 16 frames, alpine 39 in 3).

## The final polish (the coordinator's ruling): the cowboy and the top hat, side on at least as long as front on: INSTALLED behind ?hd=1

- Cowboy: `COWBOY_R` 17.2 (the lock's 19), `COWBOY_FRONT` curl 4.6 (5.4 rose as steep tabs on the shorter brim): front 33, side 34 (unchanged:
  17.5 is the most that clears the hafts).
- Top hat: `TOP['R']` 15.6 (the lock's 18.6), side on the crown 1.2 px further back (`TOP_SIDE_XC` 51.8, the lock's 50.6) and `TOP_SIDE_L` 16.2
  (the lock's 14.0; scanned: at the old place 14.8 was the most, 15.2 met the axe's and pick's heads at their leads): front 31, side 31.
- judge/pl2_p1h_hats_polish/ (local): lock over polish, check.txt 78 PASS, 0 FAIL. The renders with the lock's values equal the installed
  sheets (0 px over 28): the code changes nothing else.
- Installed: `hats2.write` of cowboy and top (28 sheets and their packs); hd_index 0 errors; index.json is HEAD's plus only those 28 entries'
  boxes. Gate on a build of HEAD's src (scratchpad h7/bld, port 8799; the clothes artist's uncommitted clothes2.js left out, HEAD's
  test_tile2.js): smoke flag off and on (`state [32,true,true] ERR []`), test_hd, test_pl2, test_ramp2, test_hats2, test_tile2, test_outfit2
  ALL PASS.

## Batch 4 round 1 (Dec 12): hard hat, miner's helmet, hood, sack hood, balaclava, earmuffs, deerstalker: judge/pl2_p1h_hats_b4_r1/ (local), NOT installed

Drawn in hats2.py (`BATCH4`; `lean_judge(BATCH4, J, old='/nonexistent', lab=('today', 'r1'))`):
- **The hair-under rule for the coverings (DECISION)**: `COVER` (hood, sack hood, balaclava) gathers ALL the hair in, today's art's rule
  (today's layers are #ff00ff over the whole cell): `sprite()` cuts every px it does not draw and `layer()` fills the rest of the cell with
  the cut, so no hair and no beard shows anywhere (nothing past the edge, through an opening or below it); the openings show the base's
  face through the cut. Check `cover-all` (every style and beard on ten frames: 0 px). `head_cover` adds the bare head's own silhouette and
  the ears under the brow to a covering's mask (the nose, lips and chin side on, the ears front on, never show past its edge). `on_face`:
  in the tool checks a covering's px on the bare head's own outline are the face's (the rod's power W2 passes the face itself 1 px off).
- **Earmuffs** (`NO_CUT`): no cut at all (its item has no hairCut flag; the composer cuts by any #ff00ff), the band and muffs over the hair;
  check `muffs-on-ears` (every ear that shows 90%+ under a muff; no cut px). Symmetric: side on the near muff only (wearer-side holds).
- **Hard hat** (`HARD_F/S`, `HARD_BRIM`, `HARD_SIDE`, `helmet_shell`): a dome flattened on top (from behind it covers the hoe's blade, the axe's
  head at N3 over it), a ridge front to back, a narrow rim with a short front peak, its under edge lit; first pick #b8902c.
- **Miner's helmet** (`MINER_*`): a rounder dome, a band in hat2 holding a lamp (metal rim, a pale glass: lit glass, not a light), from behind
  the cable's clip; side on the lamp's front at column 37.6.
- **Hood** (`HOOD_*`): round over the head (top 31.4), over the ears, closed under the chin, resting on the shoulders' tops; the turned edge round
  the face lit, its inside in shadow over the forehead; a seam from behind.
- **Sack hood** (`SACK_*`, `ragged`): lumpy burlap (crossed threads in runs the cluster melt keeps, `mincl` 2), two ragged eye holes with frayed
  dark rims (the eyes show through), tied at the neck with a rope (hat2), frayed below; no corners on top (two read as a cat's ears).
- **Balaclava** (`BALA_*`): ribbed knit over the head and neck, an eye slit with a lit turned edge.
- **Deerstalker** (`DEER_*`): a soft check crown, the ear flaps folded up and tied over the top (a flat knot inside the outline), a front peak that
  crosses the hafts side on (the cap's way) and a back peak ('hat_peakb' parts, so `turned` reads the front one).
- Over the coverings from behind the tool is painted in front down to the covering's lowest row (`over_frame`: past the nape). The earmuffs
  are not a low hat (`over` False: no tool painted or cut over them).
- check.txt: 177 PASS, 28 FAIL, 4 NOTE (night-pale). The FAILs: the open items below, plus night-skin by the boundary test (hard hat, miner's
  helmet, earmuffs, deerstalker), night-hair (miner's helmet, hood, earmuffs: a lit edge in a second colour, the caps' lesson), the
  deerstalker's hair-under from behind (1-2 px under the back peak).
- OPEN for round 2 (check.txt lists them): the hood side on at the strike's wind-up (the club raised behind the head meets the hood's back:
  a per-clip shape, CLIP_VAR, hugging the head for the strike clip); the sack hood and balaclava side on at the axe's lift and recover (1-5 px
  at the chin's front: pull the neck in); facing N the axe's lift N1 over the coverings, and the rod held beside the head from behind against
  the coverings' sides; the earmuffs facing N at the strike N3/N4 (the club over the muff); night picks per hat (night_frame) not yet tuned.

## State at the end of this session (Dec 12, for a fresh session)

- Installed behind ?hd=1 (locked): the sample, batch 1, the five caps, the newsboy, fedora, bowler, tricorn (19), the cowboy and top hat
  reinstalled with the final polish.
- With the coordinator: batch 3 round 2 (bucket, boater, alpine: 0 FAIL) and batch 4 round 1 (seven, with open items). On approval install as
  batch 3's four: HAT_DEF from HATS[hid]['defs'], SLOT2 where the item offers no hat2 (the bucket is today's: one slot; the hard hat, hood and
  balaclava keep one colour), LOW gains each low hat; the coverings and the earmuffs need hats2.js and test_hats2.js changes (no hatTop: their
  items carry hairCut or nothing; check the composer cuts beards by the cut in a v2 compose, test with a beard on).
- Tools: workers scratchpad h4/daemon.py and h5/daemon.py (`./run.sh name < job.py`, `rl()` reloads hats2), quick checks scratchpad
  h7/qc.py (`qc`, `look`, `nightq`, `bnd`, `mark`), the clean gate scratchpad h7/runs/gate.sh against h7/bld on port 8799 (HEAD's src
  exported to h7/src_head: re-export after a commit, then `python3 build.py` in h7/bld).

## Batch 3 round 2's verdict (the critic, blind: bucket 6, boater 6, alpine 6.5, all APPROVED) and the lock: INSTALLED behind ?hd=1 (Dec 12)

The coordinator's lock polish (tests only), as built in hats2.py (judge/pl2_p1h_hats_b3_lock/, local: old_new_idle_3x.png r2 over the lock,
side_held.png, reach_deep_3x.png, hat_rule_N.png, strip_1x.png with the fedora and the bowler in the night rows beside the bucket,
today_vs_new.png, check.txt: 107 PASS, 0 FAIL, 2 NOTE, the night-pale NOTE: bucket 61 px in 15 of 16 frames, alpine 39 in 3):
- **Bucket, the critic's first fix (STANDARD 9)**: the crown lit at the skirt's value (`BUCKET_CROWN_PAT` +2: steps 3-4, round 2's 1-3), one
  pale canvas by day and a pale lampshade by moonlight (the night strip: apart from the fedora's and the bowler's dark domes). The skirt at its
  own lighting (`BUCKET_SKIRT_PAT` 0: lit on its left, the base step elsewhere; round 2 +1, all at the light step), and side on both light
  centres at one place on the screen facing W and E (`BUCKET_LX_S`: at round 2's 48/50 in both, E's mirror put them 5 px further right and E
  showed a third more lit canvas). Both were needed for the night: with the whole hat at the light step its median by moonlight rose to 0.265,
  and the binding a step down (0.324) no longer parted it from the hair (15 frames unparted); now the median is 0.21 in every night frame and
  the boundary test parts every contact. The binding a step down (`BUCKET_BIND` h2_hat2b, its base step held; round 2's light step was the
  brightest line on the head). The crown's top centre no longer stands a px over its shoulders (the profile as shares of its height, `yf`).
- **Bucket, the axe's lift N1**: from behind the crown's top lower (`BUCKET_BACK_TOP` 33.6, front on and side on 31.4): the axe's head now
  crosses it by 3-5 rows (round 2: 1-3, laid on it). The fedora's and the newsboy's tops differ by 1.4-1.6 px from behind the same way.
- **Boater, the brim edge (METHOD step 5)**: `EDGE_CLEAN`, `edge_clean`, `clean_profile` (sprite(), after line_fix): the brim's bottom edge
  as its parts draw it (the bold outline's doubling under it dropped), its profile made one clean arc (a notch up between deeper rows filled,
  each side's one-row runs sorted shortest at the tip: front on round 2's 2-1-2 stair at each tip was the bite), the near-black px, the lit
  line straight over it, a line px on the silhouette's side its outline. Side on `BOATER_SIDE_DIP` (0.4, 0.4) (round 2's 0.8 in front
  cancelled the lens's own curve and laid its bottom on a row boundary: the line stepped down and up for 8 px): one unbroken row.
- **Boater, the crown's back corner in the reach**: side on the lit top one row deeper (`BOATER_TOP_S` 2.8: at 1.8 the top's lit row was the
  inner contour, so only in the pitched frames did a lit block show, at the back corner), and a crisper back corner (`BOATER_BACK_CORNER`):
  the reach's deepest frame steps 7, 7, 6 px to the back (round 2: 7, 7, 5); a rounder corner left a 2 px bump.
- **Alpine, the ring**: front on the turned-up far half's edge in the felt's own light step (`ALPINE_UPBIND` h2_hatl), the cord colour only
  on the near edge (the night's lit edge at the hair). **The feather**: at the second colour's light step (`ALPINE_FEATHER_MAT`) and widened
  (`ALPINE_FEATHER_W` 1.5, `widen`: 2 px wide it was all outline, the near-black red), the band's twist calmed (`ALPINE_TWIST_LIT` 0): two
  steps apart where it tucks in, a rib from its foot to its tip in every facing. wearer-side and every tool check pass.
- `reach_sheet` reads an old folder's rows per hat (`reach_<hid>_<b>.png`). The old rows were drawn by a worker holding HEAD's hats2.py.
- **Installed**: `hats2.write` of bucket, boater, alpine (42 sheets and their packs; cowboy, fedora, straw and trucker re-written to a scratch
  folder: 0 px changed over 56 sheets). hd_index 0 errors; index.json is HEAD's plus those 42 entries only (checked: no other entry differs).
  src/hats2.js: HAT_DEF bucket #7a7458 / #c8bc9c, boater #c8a860 / #2a2a3a, alpine #2c3824 / #9a4430; SLOT2 gains the bucket (today's: one
  slot, its binding drawn in the second colour); LOW gains the three. test_hats2.js: flag off the bucket keeps hatTop, one slot and no def,
  the boater and the alpine their art defs and slots; flag on all 22 installed hats have sheets and picks, the bucket's hat2 slot, the regrade
  for batch 3, the bucket's grade test (139 iron px); the hard hat the not-yet hat. Gate on a build of HEAD's src plus src/hats2.js (scratchpad
  h7/bld, port 8799; the clothes artist's uncommitted clothes2.js and test_tile2.js left out): smoke flag off and on (`state [32,true,true]
  ERR []`), test_hd, test_pl2, test_ramp2, test_hats2 (87 PASS), test_tile2, test_outfit2 ALL PASS; hd_index 0 errors.

## The coordinator's rulings on batch 4 round 1 (Dec 12), built in round 2 (below)

1. The hair-under rule for the coverings CONFIRMED: the hood, sack hood and balaclava hide all hair and beards (`COVER`, `cover-all`).
2. A covering's px on the face's own outline count as the face in the tool checks CONFIRMED (`on_face`).
3. The hood's back against the club at the strike's wind-up: APPROVED, a per-clip shape (STANDARD 7): `CLIP_VAR['hood'] = {'strike': 'hug'}`,
   in `hood()` read `c.F.var == 'hug'` (sprite() sets F.var) and side on pull the back in to hug the skull (HOOD_S's back points from ~66.8 to
   ~65.8, its point dropped), from the clip's first frame, fixed through the clip; add `hood` to the `clip-clear` check (check_lines prints it
   for OVERHANG hats only: give it its own line for CLIP_VAR hats). Measure first which px the club meets (scratchpad h7/qc.py `qc('hood')`).
4. Bring batch 4 to 0 FAIL, then send the folder (judge/pl2_p1h_hats_b4_r1 rebuilt as b4_r2 with `lean_judge(BATCH4, J, old=<b4_r1 with
   hids.txt and idle_3x/held from r1>, lab=('r1', 'r2'))`):
   - the sack hood and balaclava side on at axe W1, W7, E7 and pick W1 (1-5 px at the chin's front): pull the front of the neck in (SACK_S,
     BALA_S points under the chin: rows 66-76 toward column 44-46), keeping `head_cover` (the face's own outline stays covered);
   - facing N: axe N1 over the coverings ("partly in the crown" with `over`; with `over` False it read "one side only", worse), the rod N0-N4
     against the coverings' sides ("touching", "one side only": the rod stands at head columns 73-76 from behind: keep every covering px
     at column 70 or less there, the hood's lower flare and the balaclava's ear bumps are the likely px), the club at strike N3/N4 over the
     earmuffs (one side only: shrink or lower the muff from behind, or keep it 2+ px off the club's path);
   - night-skin (boundary test) on the hard hat, miner's helmet, earmuffs, deerstalker and night-hair on the miner's helmet, hood, earmuffs:
     tune the first picks with `nightq(hid, cols=...)` and `bnd(hid, cols)` / `mark(hid, name, cols)` (scratchpad h7/qc.py), and where no pick
     passes give a lit edge in a second colour (the caps' lesson) or a lit binding straight over the near-black row with no dark line between
     (the bucket's lesson: a dark line beside dark hair parts nothing); band rule where a second colour borders the skin;
   - the deerstalker's hair-under from behind (1-2 px on buzz, crop, short, sidepart N): the hair above the back peak's lowest row beside it
     (raise CUT_SIDE_OF['deerstalker'] or CUT_REACH_OF, or extend the crown's foot over the peak's ends from behind).
   The checks for every hat are in check.txt; `qc(hid)` runs the tool checks in ~5 s a body.

## Batch 4 round 2 (Dec 12), the first half (the previous session's notes; finished below in "Batch 4 round 2, finished")

The round 1 check.txt printed only each line's first 4 faults: the real scope was larger (front-on kisses on all three coverings, the club side
on behind the nape on the sack and balaclava, the club and rod from behind on every covering, every overhead tool from behind on the
earmuffs). Built in hats2.py (the installed hats' sheets unchanged: 0 px over 84 re-written):
- **DECISION for the coordinator, ruling 2 carried round the figure**: `fig_of`, `on_fig`, `bare_fig`, `ON_FIG` (the coverings and the
  earmuffs). A covering's px on the bare figure's own silhouette (the frame drawn with no tool, a px round: the face, the neck, the
  shoulders) are the figure's in every tool check and, from behind, in the hat rule (round 1's `on_face` took the head only, facing S W E).
  A tool passing behind a covering where it lies on the body passes behind the body, as with no hat. Alone it cleared the axe's lift N1 on
  all three coverings and most of the rod and club frames. Can-fail `cover-fig-can-fail` (the hood at axe N1 with it off).
- **Per-clip shapes (STANDARD 7)**: `CLIP_VAR` (side on), `CLIP_VAR_S`, `CLIP_VAR_N` (front on, from behind), `var_of`, `hug_keep`: 'auto'
  draws the covering in off the tool through a clip, keeping only px on the bare figure or 3+ px off every frame's tool of that facing and
  pitch (the rendered px too: the bold outline's doubling); 'auto60' only under head row 60 (the pick held under the chin, the sack and
  balaclava). The hood (rod, strike), sack (strike, pick; side on strike; from behind rod, strike), balaclava (likewise), earmuffs (strike
  from behind: the right muff's rim). The hood's strike side on is the coordinator's ruling 3, drawn by hand (`HOOD_S_HUG`: the back hugging
  the skull, the hem drawn up from the shoulder, where the club rests behind the neck at the wind-up). Can-fail `clip-shape-can-fail`.
  `hat_rule` now pastes `spr()` (the clip's shape). New check line `clip-clear` for CLIP_VAR hats.
- **Earmuffs**: a low hat from behind (`over` True: the overhead tools drawn in front at the wind-ups; `muffs_on` counts only the hat's own
  cut); the muffs seen edge on front and back (`MUFF_X` 18.4, `MUFF_RX` 3.4); the whole outline in the near-black (`INK_LINE`, the fill
  measure leaves it out), the band's edges contour 2 so they take it: night-hair 100% lit, the boundary test parts every contact.
- **Hood**: the dark inside over the forehead no longer on the brows (`HOOD_INNER_Y` 45.4): night-hair passes.
- **Miner's helmet**: the rim's under edge in the lamp's metal (`MINER_BIND` h2_met, an empty 'hat_line', ENDS_FIX): night-hair 100% lit,
  the boundary test parts every contact.
- **Deerstalker**: `ZFIX` (its outline px over the head kept the head's depth and the paste dropped them: hair-under from behind now
  passes), `INK_LINE`, the peaks' front edge lit (`DEER_EDGE`).
- `side_root` guarded (a hat lying on the figure can leave no px over the head's rows).
- Last full run (before the last three items; judge/pl2_p1h_hats_b4_r2/, local, r1 over r2): 200 PASS, 6 FAIL, 3 NOTE. Open after it: the
  hard hat's night-skin by the boundary test (3 px at the rim's tips facing W, 1 px at axe S2: `HARD_LINE` tried, it moved them to axe S2,
  9 px) and the deerstalker's (1-5 px a frame at the temples and under the back peak). Next: fix those two, re-run `lean_judge(BATCH4, J,
  old=<scratchpad h8/b4r1_old>, lab=('r1', 'r2'))`, write brief.txt, a cold read, and send to the coordinator. The coverings' new shapes
  should be looked at by eye (scratchpad h8/out/cov_auto.png, muffs9.png).

## The coordinator's rulings on batch 4 round 2's two questions (Dec 12): both APPROVED, now rules

1. **RULE: a covering's px on the bare figure are the body (the coverings and the earmuffs only).** For the hood, sack hood, balaclava
   and earmuffs (`ON_FIG`), a covering px that lies on the bare figure's own outline (the head, the neck, the shoulders: the frame drawn
   with no tool, a px round: `bare_fig`, `fig_of`, `on_fig`) counts as the body in every tool check, in every facing, and in the hat rule
   from behind (`COVER_FIG`). A tool passing behind it passes behind the body, as it would with no hat. Can-fail `cover-fig-can-fail`
   (the hood at the axe's lift N1 with the reading off: "partly in the crown").
2. **RULE: per-clip shapes that pull a covering in off the tool** (STANDARD 7's per-clip rule): `CLIP_VAR` (side on), `CLIP_VAR_S`
   (front on), `CLIP_VAR_N` (from behind); 'auto' (`hug_keep`) is computed from every frame of the clip with that facing and pitch (the
   covering keeps only px on the bare figure or 3+ px off every frame's tool), set from the clip's first frame and fixed through it
   (drift 0). The hood's side-on strike is the hand-drawn `HOOD_S_HUG` (the coordinator's ruling 3 on round 1). The critic judges by eye
   that the change at a clip's first frame does not read as a pop: `clip_start.png` in the judge folder (`clip_sheet`).

## Batch 4 round 2, finished (Dec 12): judge/pl2_p1h_hats_b4_r2/ (local), NOT installed, sent to the coordinator at 0 FAIL

Built in hats2.py on top of the first half (above); the installed hats' sheets unchanged (re-written to a scratch folder, 0 px):
- **check.txt prints EVERY fault** (`check_lines`: no line cuts its list; round 1's printed each line's first four and hid its scope).
- **Hard hat, the brim tips facing W**: side on W and E were lit from mirrored places (`light` at head column 48 in both: W's centre sat
  5 px further toward the front), so facing W the dome showed a third less lit plastic and its moonlight median sat on the step boundary
  (0.134, 2 px from 0.192): the near-black tips (0.06) were 0.074 from it and parted nothing. `HARD_LX_S` {'W': 53, 'E': 48} (the
  bucket's lesson: one place on the screen): W's median 0.192 with 55 px of margin. **The axe's wind-up S2**: the blade's lower corner lay
  over the rim's lit row at its middle and left the near-black px under it beside the shaded fringe: `HARD_BRIM` dip 2.6 (2.2), the lit
  row shows under the corner.
- **Deerstalker, the temples and under the back peak**: its lit edges were in the second colour's light step (`h2_hat2l`), which in the
  first pick reads 0.19 by moonlight, the hat's own median: nothing parted. `DEER_EDGE` and `DEER_LINE` (the peaks' front edge and the
  crown's foot line) in the hat's own light step (0.30); `ENDS_FIX` gains it. The front peak a touch past the crown's foot each side and
  its ends thicker (`DEER_PEAK_F` 31.8-64.2, end 2.0; 33.6-62.4, 1.6): the ear flaps' doubled outline now ends on the peak, not on the
  hair, and the drooped tip no longer doubles into a 2x2 near-black end. Side on the back peak's root column lit over its bottom row
  (lit_rows leaves a shape's side columns out).
- **The night measure, two readings (DECISION, for the coordinator)**: in `night_regions` (1) the game's tool drawn over the hat is not the
  hat (`FIG_LAST['front']`): facing S at the axe's wind-up the blade over the crown was counted as the hat and lifted the median a step
  (0.19 to 0.25), so the hat's own lit edge stopped reading as a line: the contacts and lines are read where the hat shows, and the hat's median over its OWN px, under the tool too (the composite before the tool's front part, `FIG_LAST['pre']`; the shown part alone moved with how much the blade covered, the installed boater's 40% at axe S2: 0.223 to 0.294, and broke its lit line); (2) a px of the head's skin that the hat's render re-shades (the
  head's outline turned skin where the hat's outline now lies outside it, ZFIX's depth) is skin, not the hat (the deerstalker facing W, 3 px
  at the forehead read as "hat against skin" at the skin's own value). Can-fail `night-front-can-fail` (the hard hat at axe S2 with its
  edge painted flat: unparted px found). The installed hats' night lines re-run with both readings: all 22, both bodies, as recorded (night-skin, night-hair, band; the sample four 0 px in the palest dye, the bucket 61 px in 15 frames as at its lock).
- **Earmuffs, round 2b (my cold read: round 2's grey edge-on discs and thick dark band read as HEADPHONES at 1x)**: fluffy puffs
  (`MUFF_LUMPS` (9, 0.9): rounded lumps all round, flat between; side on 3 more), lit clumps and shade tufts through the puff instead of a
  plastic gradient, a fuller puff (`MUFF_RX` 4.0, 3.4), and a warm pale first pick, dusty rose `#d0a8a0` with a dark band `#4a3a40` (the
  wardrobe's `#b8b0a0` / `#4a4a52` was the headphones' grey). A dark red read best by day but sat on the hair's value by moonlight
  (night-hair 0% lit); the pale picks pass (cream `#ded2be` too). Every tool check, muffs-on-ears and night pass.
- **The coverings' shapes, looked at** (`clip_start.png`): the hood's side-on strike hug drops the back drape (198 px) at the clip's first
  frame. Measured: with rule 1 the everyday hood passes every tool check through that clip (clip-clear 12 frames, tool-meets), but then
  its drape is drawn over the hand gripping the club at the shoulder (physically the hand lies over the cloth): the hug stays. Front on the
  strike's and the rod's 'auto' shapes take a clean scoop off the wearer's right side (hood 92 and 43 px, the sack and balaclava a notch at
  the lower left); from behind a notch at the right shoulder (40-68 px); the earmuffs' right muff thins from behind through the strike
  (32 px). These are the approved rule; the critic's eye decides whether any reads as a pop.
- check.txt: **216 PASS, 0 FAIL, 2 NOTE** (night-pale, the ruling's NOTE: miner's helmet 1 px in 1 of 16 frames, deerstalker 2 px in 2).
  Folder: brief.txt, check.txt, old_new_idle_3x.png (r1 over r2), side_held.png, hat_rule_N.png, strip_1x.png, today_vs_new.png,
  clip_start.png. `lean_judge(BATCH4, J, old=<scratchpad h8/b4r1_old>, lab=('r1', 'r2'))` (about 5 minutes in the worker).
- On approval, install as batch 3's: `hats2.write` each, hd_index, index.json HEAD's plus those entries only, src/hats2.js HAT_DEF from
  `HATS[hid]['defs']` (all seven are art hats: their WD.cats entries come from wdArt; the earmuffs' def differs from the wardrobe's), SLOT2
  where the item offers no hat2 (none of the seven: the hard hat, hood and balaclava have one colour and keep it), LOW gains every `over`
  hat (all seven); the coverings carry `hairCut` (no hatTop), the earmuffs nothing (NO_CUT: no #ff00ff in their sheets): test_hats2.js with
  a beard on for a covering (no beard px drawn), the earmuffs drawn over the hair, the full gate.

**The coordinator on round 2's three decisions (Dec 12): all APPROVED.** (1) The night measure's readings: the game's tool drawn over a hat
is not the hat, the hat's median is over its own px including those under the tool, and skin the hat's render re-shades is skin
(`night-front-can-fail`; the 22 installed hats' night results unchanged). (2) The earmuffs redrawn as fluffy puffs, dusty rose #d0a8a0 with
a dark band #4a3a40. (3) The hood keeps its hand-drawn side-on strike shape (`HOOD_S_HUG`): the everyday hood would draw its cloth over the
hand gripping the club; the critic judges whether its 198 px change at the clip's first frame reads as a pop. Batch 4 round 2 is with the
critic; next, the verdict, then the install of the approved hats with the full gate.

## Batch 4 round 2's verdict (the critic, blind: 5.5): HARD HAT 6, SACK HOOD 6, BALACLAVA 6 APPROVED; miner's helmet, hood, earmuffs, deerstalker 5.5

### The hard hat, sack hood and balaclava LOCKED and installed behind ?hd=1 (Dec 12), with the coordinator's lock polish (tests only)

- **Sack hood** (the critic: even dashes over the whole surface read as brick or a pinecone, METHOD step 4): the weave only within `SACK_EDGE`
  6 px of the outline and 2 px round two soft folds gathered up from the tie (`SACK_FOLDS` per facing, each a crease a step down with its lit
  side toward the light); on the shaded side the threads are a step UP (a step down clamps at the ramp's foot and vanished); the inside quiet
  with its lit lump.
- **Balaclava** (a smooth shell with one shade): `BALA_FOLDS`, two sagging folds where the knit bunches under the jaw and at the neck.
- **Hard hat** (at night it sits at the skin's value): the brim's dark under-line (`HARD_UNDER`, the cowboy's) was tried and is NOT cheap: a
  dark line beside dark hair parts nothing, 5-15 px a frame unparted at the temples and the fringe. Left out; the rim stays the lit binding over
  the near-black row (night-skin passes by the boundary test).
- Check (scratchpad h8/lock_check.txt): the three 108 PASS, 0 FAIL, 0 NOTE.
- **Installed**: `hats2.write` of hardhat, sackhood, balaclava (42 sheets and their packs; cowboy, fedora and fur hat re-written to a scratch
  folder: 0 px changed). hd_index 0 errors; index.json is HEAD's plus those 42 entries only (checked: no other entry differs). src/hats2.js:
  HAT_DEF hardhat #b8902c, sackhood #a08a60 / #5a4028, balaclava #2a2a2e (art hats, their WD.cats entries from wdArt; none needs SLOT2); LOW
  gains the three. test_hats2.js: flag off their art defs and slots, no hatTop; flag on their sheets and picks, no #ff00ff left, the regrade on
  the axe, pick and hoe groups; **the coverings' beard test**: worn with a full beard the composed move sheet equals the one without it (the
  sack hood and the balaclava), and its can-fail (a beard shows without a hat); the miner's helmet the not-yet hat.
- Gate on a build of HEAD's src (re-exported after the HUD artist's commit) plus src/hats2.js, HEAD's build_release.py (scratchpad h7/bld, port
  8799): smoke flag off and on (`state [32,true,true] ERR []`), test_hd, test_pl2, test_ramp2, test_hats2, test_tile2 (HEAD's), test_outfit2
  ALL PASS; hd_index 0 errors. The round-3 code (below) leaves every installed sheet as written (70 re-written to a scratch folder: 0 px).

## RULE (the coordinator's ruling, batch 4 round 3): the hood's drape below the chin, side on, follows the hair's BELOW_CHIN rule

For a DRAPE hat (the hood), side on, below the head's own lowest row (the chin; the cloth there lies on the shoulders):
- a tool may pass BEHIND the drape (hair2v's "behind a broad edge");
- a touch (0 px, a kiss) always fails;
- a 1 px near miss passes only if it is BELOW_CHIN (5) px long or less AND lasts one frame (the same near miss in the frame before or after fails
  both);
- in a held frame (`held_pose`: hair2v's held key poses and the rod's power, cast and wait) it is strict: the near miss fails.
Over the head and above the chin the strict 2 px zone stays (`side_root(..., to_head=True)`: every hat px in the head's columns down to the
head's lowest row keeps 2+ px off the tool).
Built: `side_meet_det` (the strict zone's px and hair2v's readings with their detail), `drape_chin` (BELOW_CHIN with `held_pose`), `meet()`
calls them side on for DRAPE hats. Can-fail `drape-chin-can-fail` (`drape_canfail`, drawn cases: a head, the hood round it, its drape 22 px under
the chin, a tool beside it): 1 px off for 4 px in one transitional frame passes; the same in two frames running fails; held fails; 7 px long
fails; edge to edge (0 px) fails; 1 px over the hood on the head (above the chin) fails. Measured on the round-3 hood: no frame needs the
leniency (side on, no kiss or near miss on either body).

## Batch 4 round 3, finished (Dec 12): judge/pl2_p1h_hats_b4_r3/ (local), NOT installed, sent to the coordinator at 0 FAIL

Built in hats2.py (brief.txt in the folder says it all for the critic; my cold read is in it). check.txt: **132 PASS, 0 FAIL, 2 NOTE**
(night-pale, the ruling's NOTE: the miner's helmet 1 px in 1 of 16 frames, the deerstalker 4 px in 3). Every installed hat's sheets are unchanged
by the round's code (cowboy, hard hat, sack hood, balaclava, fedora, cap, straw, beret, boater, fur hat: 140 sheets re-written to a scratch folder, 0 px).
Old rows: round 2's hats2.py (commit 63e88f51) loaded as its own module in a worker, scratchpad h9/b4r2_old; `lean_judge(['minerhat', 'hood',
'earmuffs', 'deerstalker'], J, old=<that folder>, lab=('r2', 'r3'))`.
- **Hood, the folds from behind** (`HOOD_RIDGES_N`, `HOOD_NAPE_N`, `HOOD_FOLD_LIT` h2_hatb held, `HOOD_VALLEY`): tapered ridges fanning from a
  shallow U crease at the nape to the hem, each lit toward the light (two steps over the drape's deep and shadow steps), a valley in the deep
  step on its shadow side, 2 px wide at its widest (1 px at 1x). Round 3's 1 px creases a step down vanished on the dark first colour, and
  1 px lit lines read as claw marks. The first colour is kept (#4a4458); a step lighter (#5c5470) passes night too (0.136 from the skin),
  offered, not taken. **The T-pin**: `HOOD_LIFT` 6.0 (`lift()`): the dome's top raised to head row 25.4 in every facing (a roomier hood), so
  from behind the hoe's edge-on blade at its wind-up is wholly hidden; the axe's head at N3 still shows over it. `cover-fig-can-fail` moved
  to the pick's wind-up N2 (the taller hood hides the axe's lift N1 wholly, the round-2 case).
- **Earmuffs** (`muff_cloud`, `MUFF_PUFF`, `MUFF_FLAT`, `MUFF_BAND_TH`, `MUFF_BAND_EDGE` h2_hatn, `MUFF_BAND_UP`, `MUFF_BAND_INK`,
  `MUFF_SCALP`, `MUFF_BREAK`; `MUFF_X` 17.4): each muff a cloud, a core and round lumps (discs) standing out of it with soft notches between
  (front on 7 lumps on a narrow edge-on core, side on 6 on a round one, about 18 px across), lit as one mass in HELD steps: the fluff at the
  light step, the top-left crests at the highlight, a shade crescent and the lower lumps a step down, a few 2 px tufts at the mid step. The
  band a thin strip in the fluff's colour (the light step held), its edges the mid step held: a step under it, never the near-black (sprite()
  gives the bold outline's near-black on it the same colour). Night: held steps put the hat's moonlight median on the light step (0.35) in
  every facing (lit by the renderer, the band's many edge px pulled it to the mid step facing S and the light step side on, and every line
  failed at one of them). There the band's mid-step edge (0.235) parts it from the hair; the near-black stays only where a muff or the band
  can lie on skin (the cheek, the jaw, the neck, the ear, the temples: the band's rows from 43/44 down, the muff's ring under MUFF_SCALP and
  inside the bald head's silhouette), and is broken at the lumps' crests (the outline px take the fluff's colour beside them) wherever the
  muff lies on the background or the scalp. The front-on arc lowered a px onto the skull's top (its inner edge lay on the skull outline's
  skin px there). Tool checks: the bigger front muff came 1 px off the rod's lift front on and the club at strike S1: front on a narrower
  core, the lumps turned so a notch faces the rod; from behind the rod clip's own shape too (`CLIP_VAR_N['earmuffs']['rod']` 'auto', 17-23 px
  off the right muff's lower lump, the approved rule; clip_start.png).
- **Miner's helmet** (`MINER_LAMP`, `MINER_GLASS_R`, `GLASS_RAMP`, material `h2_glass`): front on the lamp's face 10 px across, its metal rim lit
  on its top-left arc, a warm pale glass with a catch light and its lower-right edge a step down, the bracket to the band. Side on a metal
  barrel from inside the dome to column 36.2 (the rod's power stands at 33 on every row: the tip keeps 2 px off it), its middle at head row
  30, 5.2 px tall, standing 6-7 px forward of the dome's upper front, lit along its top, a narrow bezel ellipse at its front (the face turned
  a touch toward the camera), the glass inside it. INSTALL NOTE: `h2_glass` is an unkeyed fixed warm ramp (as BRIM_INK): no dye moves it.
- **Deerstalker** (`DEER_PEAK_S`, `DEER_BOW`, `DEER_CHK_EDGE`, `DEER_LIFT` 0, `force_ink`): the back peak 6.4 long (round 2: 9.4), 5.0 thick at its
  root, drooping; the front a wedge 5.6 thick at its root tapering to 2.2. Its reach stays 13.0 (FOR THE COORDINATOR: side on the hafts stand at
  head columns 24-33 on every row to the chin, so a front past the brow must reach column 23 to be crossed; a scan of shorter, thicker and
  steeper fronts kissed the pick's lift and the rod's lift, or came 1 px off the rod's wait; a short front needs a ruling). The back peak's tip
  no lower than head row 55: lower, side_root's head columns ran down to the nose's rows and forward to the face (the rod's power at 33 then
  failed 4 px away). The ear flaps' cords run up to a small outlined bow on the crown's top surface (two loops lit, their holes deep, a knot,
  two tails; inside the outline, off the tools' path). The check only within 5 px of the outline (quiet inside). The night parting a step
  lighter: `DEER_EDGE` and `DEER_LINE` the highlight held (round 2: the light step). Side on the foot line stops 2.6 px short of the crown's
  front foot (it lay on the brow's lit skin), the back peak's inner side lit in the highlight over its near-black bottom (over the pixie's
  dark nape), and facing E the front peak's inner end in the near-black (his sideburn's dark hair, her temple's skin), painted after line_fix
  (`force_ink`: line_fix gives the upper of two stacked near-black px the line's colour). The T-pin: tried (crown +5.2: the blade's ends 1 px
  past its shoulders; +6.2: a tall hat), kept as round 2 (the blade 2+ px over it, the rule's clear case).
- The earmuffs have no crown to hide the hoe's blade; it stands on the hair (hair2v's case), as round 2.

On approval, install them as the hard hat, sack hood and balaclava were: `hats2.write` each, hd_index, index.json HEAD's plus those entries only, src/hats2.js HAT_DEF from
`HATS[hid]['defs']` (all four are art hats; the earmuffs' def differs from the wardrobe's), none needs SLOT2, LOW gains all four; test_hats2.js:
flag off their art defs and slots; flag on their sheets and picks, no #ff00ff left (the earmuffs carry none), the regrade on the axe, pick and
hoe groups, the hood's beard test as the sack hood's; the not-yet hat none (all 29 in). The full gate.

## Batch 4 round 3's verdict (the critic, blind): MINER'S HELMET 6, HOOD 6, EARMUFFS 6 APPROVED; deerstalker 5.5 (blocking: never reads as a deerstalker)

### The miner's helmet, the hood and the earmuffs LOCKED and installed behind ?hd=1 (Dec 12), with the coordinator's lock polish (tests only)

- **The frame's own cut, not a per-clip scoop** (`TOOL_CUT`, `tool_cut`; called by `layer()` and by `hat_rule` on the pasted hat): front on and
  from behind the hood's strike and rod scoops (92 px at the strike's first frame front on, before the club rose; a 68 px notch at the right
  shoulder from behind) and the earmuffs' from behind (37 px of the right muff at the strike's first frame) are gone. In each frame, the hat's px
  off the bare figure within 2 px of THAT frame's tool as it shows give way (the cloth or the fluff pushed aside where the club and the rod
  pass); the arm and hand cut the drape by the paste's depth (DRAPE). Nothing changes before the tool arrives. `CLIP_VAR_S` and `CLIP_VAR_N`
  lose the hood and the earmuffs (the sack hood and the balaclava, locked, keep theirs). Every tool check passes on both bodies.
- **Earmuffs side on, the band** (`MUFF_BAND_CURVE` 2.4, `MUFF_BAND_WOB` 0.45): it curves back over the skull as it rises, its edges wobbling
  softly (a fur-covered band), no longer a straight bar. At a 3.6 px curve its back edge lay on the skull outline's skin px (2 a frame unparted).
- **Miner's lamp** (`MINER_LAMP`, `MINER_TILT` 1.6): lowered to the brow front on (its face's centre at head row 35) and side on (the barrel's
  middle at row 37.6, along the dome's lower front), tilted forward and down, the warm glass in the bezel at its tip, the bracket dropped (it
  sits on the band). Its tip stays at column 36.2: 2 px clear of the rod's power at 33. NOTE: the pale-dye night-pale count rose to 53 px in 9 of
  16 frames (the lamp face over the brow's rim in the palest dye; the ruling's NOTE).
- Check (scratchpad h9/lock_check.txt): the three 106 PASS, 0 FAIL, 1 NOTE.
- **Installed**: `hats2.write` of minerhat, hood, earmuffs into spr/hd (42 sheets and their packs; minerhat, hood, earmuffs, sack hood and cowboy
  re-written to a scratch folder after: 0 px over 70 sheets). hd_index 0 errors; index.json is HEAD's plus those 42 entries only (an
  insert-only diff). src/hats2.js: HAT_DEF minerhat #3e4a3a / #2a2a2e / metal #8a8a90, hood #4a4458, earmuffs #d0a8a0 / #4a3a40 (all art hats; none
  needs SLOT2); LOW gains the three. The lamp's glass (`h2_glass`) is unkeyed, a fixed warm ramp, as BRIM_INK. test_hats2.js: the three in the
  installed list with their flag-off art defs and slots and flag-on picks, the regrade for them, the hood in the beard test; the deerstalker the
  not-yet hat. Gate on a build of HEAD's src plus src/hats2.js (scratchpad h7/bld, port 8799; HEAD's build_release.py and test_tile2.js;
  scratchpad h9/runs/gate.sh): smoke flag off and on (`state [32,true,true] ERR []`), test_hd, test_pl2, test_ramp2, test_hats2, test_tile2,
  test_outfit2, test_face2x, test_hud2 ALL PASS; hd_index 0 errors.

### The deerstalker, round 4 (the last pass): DRAWN, NOT PASSING, NOT sent (state at the end of this session's context)

The critic: the 13 px length is not the cause; a point flat at the brow edged in the highlight, a pale level line across the brow (a hatband),
flaps, bow and check that do not show at 1x (the check read as camo at 3x). Built as `deerstalker_r4` behind `DEER_ROUND` (3 in the committed
file: round 3 is what draws, 0 FAIL; set 4 to draw round 4), round 3 kept whole as `deerstalker_r3` so the better can be locked:
- side on BLUNT peaks (`DEER4_PEAK`): front L 13.0, dip 3.6, th 4.6, taper 0.3 (3.2 at the tip), the back L 6.4 as thick, each with a rounded end
  (a disc at the tip, inside the reach); the peaks' top two rows the cloth's light step, the body the base with the tweed;
- front on and from behind no pale line: the peak's top plane in the cloth's tweed, a deep-step seam row under the crown's foot, the near-black
  bottom (`DEER4_PEAK_F`, `DEER4_PEAK_N`: the ends bent down 2.4-2.6, 3 px thick);
- the flaps as plain outlined triangles up the crown's sides (`DEER4_FLAP_F`, `DEER4_FLAP_S`; the left/near one lit), cords from their apexes to
  a bow on the top surface 16 px wide in the second colour (`DEER4_BOW`: lit outlined loops, deep holes, a knot, tails);
- a two-value tweed in HELD steps (`DEER4_TWEED` 4: 1 px lines each way a step under the cloth: base and mid, light and base on the lit
  top-left), the crown's foot line in the light step (skipped over the front peak);
- the T-pin bonus: tried (`DEER4_LIFT` 5.8 and 6.6): the blade's ends still show 3-4 px, and at 6.6 the reach's deep frames cut the crown at the
  cell's edge; left at 0 (the blade 2+ px over the crown, the rule's clear case).
- OPEN (round 4 at DEER_ROUND 4, last run): night-skin's boundary test 1-8 px a frame (from behind along the back peak's seam row and its ends,
  side on at the back peak's root and the crown's foot behind the ear, front on 1 px at a flap's outline by the temple); tool-meets passed once
  the rounded end was kept inside the reach. No judge folder yet (judge/pl2_p1h_hats_deer_r4/: `lean_judge(['deerstalker'], J, old=<round 3's
  rows drawn with DEER_ROUND 3>, lab=('r3', 'r4'))`). Next: the seam from behind only inside the peak (not at its ends), the back peak's root
  lit as round 3's (`root` over its near-black bottom, in the light step), the flap's outline px by the temple; then the folder, a cold read,
  and send. If round 4 does not reach 6 the coordinator locks the better of rounds 3 and 4 (install as the three: HAT_DEF {#9a8a68, #5a4a38},
  LOW, test_hats2's not-yet hat none, the full gate; then the hats summary at the top of this file: all 29 in).

### The deerstalker, round 4b (Dec 12): round 4 with the night fixes: judge/pl2_p1h_hats_deer_r4/ (local), sent to the coordinator at 0 FAIL

A new session (the previous hats artist's context ran out) took over here. Round 4 as committed failed the night boundary test by 75 px over the
16 night frames. Its fill sits on the base step by moonlight (0.247: front on 48% of the fill, side on 30% with 42% lit), so its light-step edges
(0.302) were within 0.08 of the median and parted nothing. A line against the hair (median 0.109-0.147) must be 0.327+ (only the highlight,
0.348) or the pair 0.08 apart. Against skin (0.307 lit, 0.177 from behind) it must be the near-black. Measured per px (scratchpad h10/dq.py
`unparted`, `pxinfo`, `markd`). Built in `deerstalker_r4` (round 3 untouched, `DEER_ROUND` stays 3):
- `DEER4_BRIDGE`, `bridge()`: front on and from behind the peak's top edge reaches up to the crown's foot in the crown's columns. The drooped
  ends had left the temple's or the ear's skin as a 1-2 px fleck between crown and peak (5-8 px a frame from behind; by day a pink speck).
- The tweed off the crown's and the front/back peaks' outline ring (`binary_erosion(m, 1)`). A tweed px (contour 0) on the ring broke the
  near-black outline over the hair, and a mid px sat on the hair's value.
- Side on: `DEER4_FOOT` the crown's foot line in the highlight (round 3's DEER_LINE value). The back peak's inner side lit in the highlight over
  its near-black bottom (`hat_peakroot`, round 3's `root`). Facing E the front peak's root near-black (`hat_visorroot`, force_ink, round 3's).
- From behind: `DEER4_NBOT` 'light', the back peak's bottom row in the cloth's light step, no near-black. The hair under it is lit at the
  top (0.19) and dark lower down (0.08): the near-black failed on the dark hair and the base on the lit hair; the light step clears both by
  0.11+. 'inkhi' (the highlight over the near-black, round 3's way) passes too but draws a cream-on-black stripe across the back (a hatband
  from behind): offered in brief.txt, not taken. `DEER4_SEAM_END` 2: the seam row stops short of the peak's ends.
- Front on: `DEER4_SEND` 'hi', 3 columns: the highlight over the near-black at the front peak's ends (her temple's hair, 1 px a frame). The
  brow between stays free of any pale line.
- Round 4's own faults, found while checking: the blunt tip's disc was not foreshortened at the reach's bowed share (hat-in-frame FAILED:
  reach W2 3 px, E2 1 px), and it was laid in the unpitched head space (`hspace`), so in the bowed-over frames (axe hit, rod cast, can pour)
  it came off the peak as a detached plus behind the head. Now `L_` takes `bow_share` and the disc is `c.ell` (through the head's pitch).
- check (judge folder check.txt): round 4 47 PASS, 0 FAIL, 1 NOTE (night-pale 8 px in 5 of 16 frames); round 3's own lines 26 PASS, 0 FAIL,
  1 NOTE (4 px in 3), as at b4 r3. Installed sheets unchanged (cowboy, earmuffs, hood re-written to a scratch folder: 0 px over 42).
- The folder: old_new_idle_3x.png, side_held.png, reach_deep_3x.png, hat_rule_N.png, strip_1x.png (day and night), today_vs_new.png (each
  r3 over r4), check.txt, brief.txt (the cold read; my pick round 4). Built by a worker job (scratchpad h10/j16.py and j18.py): round 3's rows
  drawn with DEER_ROUND 3 into scratchpad h10/r3_old, then `lean_judge(['deerstalker'], J, old=<that>, lab=('r3', 'r4'), reach=True)` at
  DEER_ROUND 4, the three single sheets stacked r3 over r4.
- Next: the coordinator runs the critic and chooses. Then set DEER_ROUND, `hats2.write('deerstalker')`, hd_index, index.json HEAD's plus
  the deerstalker's entries only, src/hats2.js HAT_DEF deerstalker {#9a8a68, #5a4a38} (an art hat: its WD.cats entry from wdArt), LOW gains it,
  test_hats2.js (in the installed list, flag-off art def, no not-yet hat), the full gate; then the HATS SUMMARY at the top of this file.

### The deerstalker LOCKED (the critic's blind round 4: 6.0; round 3 5.5) and installed behind ?hd=1 (Dec 12), with the lock polish: all 29 done

`DEER_ROUND` 4 (round 3 kept whole behind it). The coordinator's lock polish (tests only, a quick look in judge/pl2_p1h_hats_deer_lock/, local:
round 4b over the lock), as built in `deerstalker_r4`:
1. **The critic's first fix (cold read, STANDARD 7, 11.7): side on the back peak read as a neck flap behind a long bill.** `DEER4_PEAK['back']`
   10.6 long (6.4), dropping 3.4 as the front does (p 1.2; round 4's straight 3.6 over 6.4), its tip's lowest px over head row 55: the two
   peaks nearly equal side on. From behind its depth (3.8) already matches that length against the front's (4.6 for 13).
2. **Front on the peak read as a cap's level dark band.** `DEER4_PEAK_F` a crescent (ends 1.6 thick and not drooped, rising to the crown's
   foot; the middle no lower than round 4's, the eyes clear): `DEER4_FTOP`, its top surface the cloth's light step (plain: warp lines read as a
   ribbed band), its front edge the base step over the near-black, no seam row; the end ticks 5 columns (`DEER4_SEND_N`).
3. **The tweed at one contrast edge to edge (graph paper, a flat dome).** The crown's light and shade placed on the SCREEN (round 4 placed them
   in the head's space, mirrored facing E: its lit patch sat on the screen's right there): the top-left lit, the shaded right a step down
   (`DEER4_SHADE_X`, the border stepping in and out row by row, `DEER4_SHADE_JIT`) with the tweed half as dense there; the shade kept off the
   outline ring (a contour-0 part there replaced the crown's near-black over the forehead facing E). Side on the near flap lit on its upper
   left only: the whole flap lit put the night median 5% off the light step (now 12% clear either side).
- Night: `DEER4_FOOT` (the highlight) in every facing (line_fix paints it where the bold outline doubles at the crescent's rising ends); the
  back peak's underside lit 2 more columns from its root. Boundary test 0 unparted on the first pick.
- check (judge/pl2_p1h_hats_deer_lock/check.txt): 47 PASS, 0 FAIL, 1 NOTE (night-pale 35 px in 9 of 16 frames: the lit crescent in the palest
  dye over the shaded fringe).
- **Installed**: `hats2.write('deerstalker')` into spr/hd (14 sheets), hd_index (0 errors; its packs), index.json HEAD's plus those 14 entries
  only (an insert-only diff). src/hats2.js: HAT_DEF deerstalker #9a8a68 / #5a4a38 (an art hat; its item's def is the same pick), LOW gains it.
  test_hats2.js: the deerstalker in the installed list with its flag-off art def and slots, its regrade on the axe group, no not-yet hat, and
  a new check that every hat the maker offers (WD.cats.hat: 29) has v2 sheets for both bodies and is in the test's list.
- Gate on a build of HEAD's src plus src/hats2.js (scratchpad h7/bld, port 8799; HEAD's build_release.py and test_tile2.js; scratchpad
  h10/runs/gate.sh): smoke flag off and on (`state [32,true,true] ERR []`), test_hd, test_pl2, test_ramp2, test_hats2 (113 PASS), test_tile2,
  test_outfit2, test_face2x, test_hud2 ALL PASS; hd_index --check 0 errors. The installed sheets re-written after the last code change (the
  deerstalker and the cowboy, 28 sheets): 0 px.
