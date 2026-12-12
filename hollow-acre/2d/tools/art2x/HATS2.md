# P1h hats on player sheet v2 (HATS2: the hat artist's notes, beside CLOTHES2.md, until merged into PIPELINE.md §10)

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

## Round 2 (s1), the coordinator's list, into judge/pl2_p1h_hats_s1/ (not begun; a fresh session takes it)

1. BLOCKING (STANDARD 7, 11.7): side on the cowboy's, witch's and straw's brims stop at the brow in front and run about 17 px past the
   back of the skull (front 15.4, back 33): at 1x a stick through the head, or a cap worn backwards (the owner's "goes the wrong way from
   the side"). Centre every side-on brim on its crown (front and back reach within 1-2 px of each other). The clearance from the side-on
   axe's and pick's lead (2 px, `meet`) comes from TILTING the brim's front down (a pulled-low front: the side-on `cl(x)` drops toward the
   front, the lens rotated about the crown's foot), not from a short front. Rewrite `turned` to fail any side-on brim off its crown's
   centre by more than 2 px (measure the brim mask's reach either side of the crown's middle column on the idle W and E), with a
   can-fail from the s0 frame (the s0 cowboy: front 15.4, back 33). The top hat (approved) is front 12, back 16: check it under the new
   rule too (it may need the same tilt, 2 px either side).
2. The straw at 1x reads as a tan bowler or boater: flatten and widen its brim and make the weave and the brim edge read at 1x as
   today's does (today's still beats it: spr/lpc/pl/pl_hat_straw.png, a broad flat brim, a pale lit top and a dark notched edge). The
   rod fixes 21.4 px half-width or 32+ (cross it): a wide straw means R 32-33 with the rod crossing its tips front on and from behind
   (measure: rod S2/S3 x 19-23, rod N2/N3 x 73-80 in the head's space); then side on as long (centred, item 1).
3. Hoe N2/N3: hidden under the cowboy but in front of the straw: one swing, two depths. Make the low hats consistent: either every low
   hat shows the hoe in front at N2/N3 (lower the cowboy's level back top so the blade at rows 27-28 shows over it and `over_frame`
   applies), or every low hat hides it (raise the straw's crown top to 26.4 or above across x 42-53). Prefer in front (the axe's and pick's
   depth on the same frames).
4. The witch's band nearly vanishes at night: lift it (the band at the second colour's light step, or a lighter hat2) or give the buckle a
   lit edge; check `night-hair` and the boundary test after.
5. Re-run `python3 hats2.py judge cowboy,witch,straw judge/pl2_p1h_hats_s1` (the top hat is locked: its sheets as s0), with the fixed
   held materials and ruling 1's boundary test; then the other 25 in batches after s1 is approved (the plan under "Status").

How the work was run (to save a fresh session the setup): a persistent worker builds hair2v's frames once and runs job files
(scratchpad hpol/daemon.py and run.sh: `echo '<python>' | run.sh name`; look.py in scratchpad hats/ reloads hats2 and draws quick
looks). Without it, `python3 hats2.py judge s0 DIR` runs everything in one process (frames take about 2 minutes to build).
