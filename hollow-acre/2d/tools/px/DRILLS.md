# Drills (deliberate practice)

Small studies of the basic forms everything is built from. Draw one, critique it blind, log it, redo until it scores
7/10, then save the passing version (and its modules) in `exemplars/`. Drill the form a failing sprite depends on.

| # | Drill | Size | Passes when |
|---|-------|------|-------------|
| 1 | A lit ball (one light, top-left; crescent shadow; no pillow shading) | 32x32 | reads round at 1x, survives greyscale |
| 2 | One leaf bundle (rim, body, shade, notched edge, 4-5 colours) | 32x24 | reads as foliage, not a ball or a fruit |
| 3 | A bush from 3 bundles, outlined once, with a contact shadow | 48x40 | one mass, no bread rolls, grounded |
| 4 | An autumn broadleaf tree (bundles, trunk with flare, shadow, fallen leaves) | 96x112 | 7/10 and beats the game's tree |
| 5 | A pine tier, then a pine (tiers top to bottom, each shading the one below) | 64x96 | tiers differ, ragged hems, no shiny cone |
| 6 | A rock (top face lit, sides darker, cracks, moss line, brown at the foot) | 32x24 | reads as stone at 1x |
| 7 | A tree stump and a log | 32x24 | rings on top, bark on the side |
| 8 | A brick wall tile and a clapboard tile that tile seamlessly | 32x32 | no visible repeat in a 3x3 |
| 9 | A shingle roof patch and a window | 32x32 | crisp, 1:2 diagonals |
| 10 | A wooden crate and a barrel (LPC: strong top vs side lighting) | 32x32 | strong top/side difference, shadow |
| 11 | Grass tuft, fallen-leaf cluster, small flower (ground decoration) | 16x16 | readable, not noise |
| 12 | A crate, a barrel and a lamp post through the blockout, then the material pass (seams, grain, nails, rims) | 32x40 | beats the drawn one side by side |
| 13 | A sack, a firewood stack and a mailbox with its name plate | 40x40 | beats the drawn one; labels kept |
| 14 | A chibi head: face-on, 3/4 and profile, with crisp eyes, brows, mouth, jaw | 24x24 | reads at 1x as well as the drawn head |
| 15 | Chibi hair: three styles with outlined clumps and a shine band, front/side/back | 24x28 | as clean as the drawn hair |
| 16 | A chibi body in a tee and jeans: seams, belt, hands, shoes; then a walk cycle | 48x64 | as readable as the drawn body |
| 17 | Short hair from big tapered clumps (the reset, her head): one cut facing S and N, drawn three ways (clumps 4-6 px, a bold shine band broken per clump, tips breaking the outline, a strong back view) | 48x64 (her locked idle frame 0) | within 0.5 of its Sun Haven comparison, then back to the hair pieces |
| 18 | A long-handled tool swung toward and away from the camera (her front and back swings, S and N): STAGING first, as flat silhouettes (her body, the tool, the smear in three values), then pixels on the winner | 48x64 (her locked thrust body) | the critic reads the tool as the tool and the action as a swing at 1x in every frame, nothing BLOCKING; then the pixelled winner within 0.5 of its bar |
| 19 | Short hair designed apart by its silhouette (her four short cuts): flat four-facing shapes, one hair value inside one outline, three options per cut, before any pixel | 48x64 (her locked idle frame 0, bald) | the critic picks one option per cut and the four picks part by outline alone in every facing, each a woman's cut, nothing BLOCKING; then pixels on the picks |

## Drill log

- **17, d1** (P1 B6 hair, after rounds 1-2 stalled at 5.0-6.0 against Sun Haven hair at 7.0-8.0): her `short`, S and N,
  three variants in `tools/art2x/reset/hair_f.py` (HAIR `short_dA`, `short_dB`, `short_dC`; `hair.py drill <folder>`
  builds the critic folder, judge/her_hair_d1). A: the drill's rules as written (5 clumps from the parting, a 2-row band
  of F with E ends broken per clump, 6 tips, the round 2 selective outline). B: the same rules, the clumps flowing from a
  crown whorl behind, the fringe in two big swept clumps. C: the hair's own darkest A as one outline all round, lit
  clump bodies with wide shine pieces (the measured approach). Measurements: LESSONS "P1 B6 hair drill d1, measured
  first". Verdict: A 5.0, B 4.5, C 5.0 against Sun Haven hair at 8.0-8.5 (C's back BLOCKING, stripes): the clumps a
  mid mass cut by 1 px dark strokes (stroke texture), the shine dashes (glitter), the backs a point, texture or stripes;
  C's single outline the crisper (the coordinator's ruling since: one outline all round in the hair's darkest).
- **17, d2**: the construction measured clump by clump, each pixel by tone role (LESSONS "P1 B6 hair drill d2, measured
  first": Tonya and Claude (the blond NPC); the recipe is there), then `short`, S and N, two ways (HAIR `short_dE`,
  `short_dF`; `hair.py drill <folder>` builds judge/her_hair_d2). E: d1 A's layout as clump shapes (lit E bodies, C
  wedges where a clump tucks under the next, B only in the gaps, one crescent of F per clump lined up in one band, one
  A outline), from behind a lit crown, an arc of four pieces, a calmer lower third and three hem tips on different rows.
  F: d1 C's front (three graded fringe locks, skin between the tips) on E's back. Verdict: E 5.5, F 5.0 against Sun
  Haven hair at 7.0-8.0 (a gap of 2.5 to the best), better than d1, nothing BLOCKING: the clumps now read as shapes; E's
  back shine four lights in a row, about 4-5 tips with the upper half of both silhouettes a smooth arc, and on the front
  her left 5 rows of bare forehead (a pushed-off cap).
- **17, d3**: E's three gaps closed, the top line measured first (LESSONS "P1 B6 hair drill d3, measured first": Sun
  Haven breaks it on the crown and down the side the hair sweeps toward, the other side a smooth staircase, tips 1-3 px
  proud on different rows, every back the mirror of its front), then `short`, S and N, two ways (HAIR `short_dG`,
  `short_dH`; `hair.py drill <folder>` builds judge/her_hair_d3). Both: one crescent of F per clump (a 2-row core 4-5 px
  wide, a stem up the clump's edge, E ends, 1-2 px of D between pieces) lined up in one band; the crown nicked and lock
  ends stepping out down the swept side; the tucked side brought down over the temple to two rows of forehead. G at E's
  volume; H with the top 4-5 px over the skull, the sides a pixel fuller and bolder tips. Verdict: G 5.0, H 5.0 against
  Sun Haven NPC hair at 7.0-8.0, nothing BLOCKING: the clumps as shapes held; H's taller dome read as a kid's mop; G's
  upper outline still a smooth arc at 1x (1 px nicks are faint: tips need 2 px proud over a notch, the crown nick 2 deep
  with outline on three sides), a 5-6 px stretch of mid split the front band, the back's crescents still four lights, a
  level tucked edge over her left eye read as a brim and the back's lower borders ran vertical (the comb).
- **17 closes** (the coordinator, after d3): the comparison for player hair became Sun Haven's own player wigs (decision
  15), against which round 2's items already scored 0.5-1.5 short of the pass (6.5), so the drill's construction (clump
  shapes lit once, crescents in one band, tips on the crown and the swept side only, one outline in the hair's darkest)
  moves into the four items: B6 round 3 (judge/her_hair_r3), measured first against five short wigs (LESSONS "P1 B6
  hair r3, measured first").
- **18, c1** (P1 B4, after her front and back swings parked on every tool: the axe over five rounds, the pick over
  three, the hoe, the can and the rod, each with the tool overhead or in front of her misread): the axe swing facing S
  and N staged four ways as flat silhouettes (`tools/art2x/reset/concepts_fb.py`; `concepts_fb.py review <folder>`
  builds judge/her_fb_concepts_r1): A straight overhead (the classic), B over the shoulder (a diagonal chop across her
  front), C turn into profile (her locked side-on wind-up, square on the chop), D low (never above the shoulders, on her
  right side). Measured first: LESSONS "P1 B4 front/back swing concepts r1, measured first" (Sun Haven keeps front and
  back actions under the crown, reading where a hand or an object leaves the outline at the side). My ranking: C, B,
  A, D. Verdict (blind critic): B S 5.0 / N 4.5, C 4.0 / 3.5, A 2.5 / 2.0, D 2.0 / 1.5; B wins, none near 6;
  BLOCKING A's flag on a bell, B's S5 sash and sideways landing, C's spin; every ready head at the boot a shoe or a
  stone. The critic's first fix: rebuild B's frame 5 in both facings, the head landing in front of her, the smear a
  comet outside her outline.
- **18, c2** (the critic's frame by frame for B, and the coordinator's rulings): staging B only, two versions, all 8
  frames facing S and N (`concepts_fb.py review2 <folder>` builds judge/her_fb_concepts_r2): B1 the critic's notes
  exactly (S2 a fist past the hair, S3 the head higher on an upright handle, S4 the fists at her hip and the head at
  ear height, S5 the head END ON centred in front of her boots, N5 further in with her left fist and the handle), B2
  my own (the axe resting on her shoulder, her elbow out on the wind-up, from behind the chop down her right side so
  the head never crosses her back). Both: the smear a comet; a rest with the head clear of the boot; every frame
  changes. My ranking: B2, B1. Verdict (blind critic): B2 S 5.5 / N 4.5, B1 S 5.0 / N 2.5; B2 the staging (one side, no
  loop over her head, the elbow shows the lift), its S0-S4 kept; NOT READY to pixel. B1 N4, N5 and N7 BLOCKING (a
  sideways swing over her crown, a wing up her left, a hook over her head: a spin); in both the raised head a mushroom
  or torch on a stick, S5's smear a scythe curling under her hem, S6 a stake or shovel; B2 N5 a hatchet hanging from
  her belt, N6 a little flag, and from behind the axe pumps up and down one vertical line; 6 to 7 a 25 px snap; the
  smear almost vanishes on the light ground. The critic's first fix: B2 N5's comet from 4's head down her right outline,
  head-wide into the head, the head half over her outline with the handle from her fist across its eye.
- **18, c3** (the coordinator's round 3 rulings on B2): B2's wind-up kept (S0, S1, S4, N0, N1); the hit and the raised
  head redrawn two ways, all 8 frames facing S and N (`concepts_fb.py review3 <folder>` builds judge/her_fb_concepts_r3,
  every sheet, strip and GIF also on the game's dark ground, the tilled soil): C1 the rulings literally (the raised head
  a new lopsided wedge tilted on an upright handle with more handle under it; S5's comet straight down the handle's
  line, widening steadily into the head; S6 the fists down the handle to the head; S7 halfway up her right side; N4
  further out, N5 the comet down her right outline into the head half over her outline, N6 no stub), C2 my own (the
  wedge square to a handle leaning in toward her crown; the whole hit on her right side facing S as facing N, the head
  in front of her right boot and the comet bowing down outside her outline into it; from behind the head wholly
  outside her outline). check fails a strike that does not arc out (4 within 2 px of the line from 3 to 5) and prints
  the moves after the hit. My ranking: C2, C1. Verdict (blind critic): C2 S 5.5 / N 4.0, C1 S 4.0 / N 3.0; C2 wins (its
  raised axe a hatchet, its hit off her body), NOT READY: facing S ready but for S5-S6 (the head beside her right boot,
  not in front of it; S6 a trowel stuck beside the boot); facing N BLOCKING, N5 a straight cream stick (a candle) and
  the head only dropping (a pump), N6 a hatchet on her belt or a torch held low; C1 a flag on a pole, a spear across
  her, a stone on her boots, a tusk and a pouch; in both the head rolls from side on to end on between 4 and 5. The
  critic's first fix: C2 N5's head 4 px toward her spine, its inner half behind her right hip, the smear bowed from
  4's head and curved in (C1's curve, C2's visibility); then S5-S6 3 px in, checked with the STUMP in the shot.
- **18, c4** (the coordinator's round 4 rulings on C2): C2's S0-S4 and N0-N3 kept; N4-N6 and S5-S6 redrawn two
  ways, all 8 frames facing S and N (`concepts_fb.py review4 <folder>` builds judge/her_fb_concepts_r4), with THE
  TARGET in every frame where the game puts it (today's stump_of_maple_orange at the 'Chop' walk-in spot, a fourth
  flat value; facing S its top 4 rows past her frame, facing N behind her, only its flanks beside her waist; each
  shot her frame and 32 rows of ground under it). The head keeps its side lie through 4-5 (S4 is kept and shows its
  side); N4's head 4 rows higher (the right edge caps the arc). D1 the rulings literally (S5 3 px in, in front of her
  right boot; N5 4 px toward her spine, its inner half behind her right hip, her fist and 3 px of handle under it, the
  comet bowed then diagonal into it), D2 my own (S5 6 px in, nearer the stump's middle; N5 seen past her waist on the
  stump's flank, the handle into her side, no fist). check4 prints the target's place and how the hit meets it. My
  ranking: D1, D2. Verdict (blind critic): D2 S 4.5 / N 2.5, D1 S 4.0 / N 3.0; neither near 6; THE AXE DOES NOT HIT
  THE STUMP in either facing (facing S 4 rows of ground between the head's edge on row 63 and the cut top: the game's
  placement, not the drawing; facing N the head ends at her right waist beside the stump: something hanging at her
  side). BLOCKING: every N frame the stump's flat flanks a skirt opening like a cape; D1 N5 a tusk into a flag, N6 a plumb
  bob; D2 N5-6 a horn into a half-disc, a pouch on her skirt, and a pump down the frame's edge. Worth fixing: S0 a shovel,
  S4 an earring, two eye dots from behind, S5's comet a scythe or a blade across her shin, S6 a trowel. The critic's first
  fix: facing S walk her 8-10 px closer and draw her axe over the stump on the hit; facing N restage the hit behind her
  hair onto the cut top, her elbow out, chips thrown up. The coordinator's decision 17 takes it (facing S, ?sh=1 only).
- **18, c5** (the coordinator's round 5 rulings on D2 S and C2/D1 N): the hit ON the stump, two ways, all 8 frames facing
  S and N (`concepts_fb.py review5 <folder>` builds judge/her_fb_concepts_r5; `verify <judge dir>` rebuilds r1-r5 byte
  for byte), the stump in its OWN colours where decision 17 puts it (facing S its base 15 px under her feet, drawn over
  her but under her axe on 5-6; facing N behind her), two flat marks added (the slit, the chips). Both: S0 and S4 the
  raised wedge with its edge and poll, the handle into it; S5-S6 the strike head on the cut top, its middle over the
  top's middle, sunk in the wood with a slit, the comet outside her side into it from the left (never over her shin);
  N5-N6 her elbow out past her back, the head behind her hair on the cut top (none seen), the comet bowed from N4's head
  into her right shoulder, the chips from behind her hair, nothing at her hip; from behind the neck gaps closed (they
  showed the stump as two eyes). E1 the rulings literally (the locked head with its level stub, sunk 2.5 rows; the elbow
  4 px out); E2 my own (one face of the head S0-S4, the head without its stub so it widens into the wood, sunk 1.5; chips
  facing S too; the elbow 6 px out below the flick; a shorter, fuller comet). check5 prints how each hit meets the stump
  at 14, 15 and 16 px. My ranking: E2, E1. Verdict (blind critic): E2 S 7.0 / N 3.5, E1 S 5.5 / N 3.0; FACING S E2
  READY TO PIXEL (the axe visibly hits the stump; finish work: S0's jaw gaps read as eyes, S2-3 the elbow a bun on her
  hair, S4 near a copy of 0, S5's flat hard crescent a scythe or tusk on the dark ground: fade it); FACING N NOT READY:
  the cold read never names the stump, its top behind her hair (BLOCKING; its roots a skirt or pouches), N2-3 the elbow
  a loop on her head, N4 a repeat of 0 at 1x (a pump), N5 a horn or a feather, N6 only specks, confetti (BLOCKING). The
  critic's first fix (the game): stand her further back or off to one side so the cut top shows, and land the head on
  it. The coordinator's decision 17, refined: facing S the walk-in fixed at 15 px; facing N she stands off to one side.
- **18, c6** (the coordinator's round 6 rulings, facing N only): she stands to the LEFT of the stump's centre line by 8,
  12 and 16 px, three versions F1, F2, F3, all 8 frames (`concepts_fb.py review6 <folder>` builds
  judge/her_fb_concepts_r6, shots 64 wide, round 5's E2 facing S beside them for context; `verify` rebuilds r1-r6), the
  stump behind her at the game's facing-N height (a step back hides more of its top, so none). Shared: E2's N0-N1; N2-3
  the arm off her hair with a gap all the way up; N4 the head trailing back over her crown on a tilted wedge (TILT_N),
  nothing like N0; N7 lifted back. The hit per offset: N5-N6 the head tilted ON the visible cut top (BITE) with the
  slit, its handle down to her fist under the flick, a faded comet on an arc, the chips in one narrow fan straight up.
  check6 prints the top seen per frame, the step back, the arm's gap, the hit (slit, head, handle, fist), the comet's
  fade by thirds, the fan's width and the arc. My ranking: F3, F2, F1. Verdict: pending.
- **19, h1** (P1 B6, after the four short hairs parked (OWNER_QUEUE decision 16) on one cause both final critics named:
  short, crop and pixie shared ONE notched crown silhouette from the side and from behind): the four cuts as FLAT
  SILHOUETTES, three options each, S E N W, one hair value (her base D) inside the fixed reset outline o, on her bald
  head and locked idle frame 0 (`tools/art2x/reset/concepts_hair.py`; `concepts_hair.py review <folder>` builds
  judge/her_hair_concepts_r1, `check` rebuilds it byte for byte). Measured first: LESSONS "P1 B6 hair concepts r1,
  measured first" (Sun Haven's short player wigs as flat silhouettes: no two share a back; each its own width profile
  and hem). Each cut one vocabulary in all four facings: SHORT one-sided length; CROP high and open (the volume on top,
  both ears fully out, a tapered nape); PIXIE low and wispy (the ear tops covered, B trying them out, wisps breaking the
  lower outline, the lowest nape); BUZZ the skull itself (1 px, a high nape). The options vary the volume, the nape, the
  sideburn, the fringe's angle and the asymmetry (PRACTICE_LOG has each). The folder: a cold sheet numbered in a mixed
  order, the line-up at 1x and 4x, the outline alone, and per option letter an overlay of the four cuts' outlines.
  Measured the same way: the parked round 3 notched the crown on short, crop and pixie in every facing; this round only
  crop A (and crop B facing W). My pick: short A, crop A, pixie A, buzz C. Verdict (one blind critic): picks SHORT A
  5.0, CROP B 5.0, PIXIE B 5.0, BUZZ A 4.0; the four NOT told apart by outline alone: they share ONE crown in every
  facing and differ only at the hem. BLOCKING short A's flick at shoulder height (a wing, S and N), crop A facing N
  (a heart), buzz A and B side on (a straight diagonal hairline: a swim cap). First fix: each pick its own CROWN LINE
  within the 2 px allowance (crop B lifted on her right, pixie B fuller at the back, buzz A 1 px inside the others);
  one shape change per pick (PRACTICE_LOG); volume only where it defines the cut. Hair then paused (decision 20).
- **19, h2** (P1 B6, restarted in a freed stream, decision 25): the four picks refined, one shape change each, and one
  alternative per cut that pushes the crown further (short A/A2, crop B/B2, pixie B/B2, buzz A/A2), flat, S E N W
  (`concepts_hair.py review2 <folder>` builds judge/her_hair_concepts_r2; `check` rebuilds both rounds' folders byte
  for byte). Measured first: LESSONS "P1 B6 hair concepts r2, measured first" (the wigs' crown lines: no two share
  one; each puts its top's height in its own place and shape). Each cut its own crown, 0, 1 or 2 px over her skull
  per part and WHERE: the buzz on her skull, the short 1 px over with its weight low, the crop a slope from 2 px over
  her right temple down to her left with the lift at the front side on, the pixie 2 px over and highest at the back
  side on. check prints each option's height over her skull per column and where its volume sits, the shared outer
  crown edge per pair and the closest pair per facing. My pick: short A, crop B, pixie B, buzz A. Verdict (one blind
  critic): picks SHORT A 5.5, CROP B 5.0, PIXIE B2 5.5, BUZZ A 5.0, none at 6; parted by outline facing S, facing E
  only by a 1 px bump (crop and pixie), NOT facing N (pixie and buzz a larger and a smaller ball) or W (crop and pixie
  the same rounded cap); at 1x short's 1 px against pixie's 2 px does not show. BLOCKING short A2 a wing, short A and
  A2 facing W a bowl-cut fringe edge, crop B facing E a quiff (the knob and the curl), buzz A facing S a skullcap.
  First fix: pixie B2 from behind. Short A and buzz A go to pixels (hair_f.py, another artist); crop and pixie to a
  third concept pass.
- **19, h3** (P1 B6, crop and pixie only, short A and buzz A fixed as context): the crop a WEDGE (low at the back and
  on her left, rising 2 px over 4 px to a flat top over her right side and the front; no knob, no curl; a high nape),
  the pixie's long side carried ROUND THE BACK (right ear covered, left out, longest at the front, three staggered
  nape tufts, one lock end on one side); two options each, A3 refined and B3 bolder (`concepts_hair.py review3
  <folder>` builds judge/her_hair_concepts_r3; `check` rebuilds all three rounds' folders byte for byte). Measured: the
  three pairs round 2 could not part, round 2's picks against A3: crop and pixie facing E 66 -> 99 px, facing W
  63 -> 80, pixie and buzz facing N 73 -> 95. My pick: crop A3, pixie A3. Verdict: pending.
- **20, k1** (P1 B4, her watering can facing S and N, concept-first as the axe was, OWNER_QUEUE decisions 16 and 26): the
  whole 8-frame watering staged three ways per facing as flat silhouettes (`tools/art2x/reset/concepts_can.py`;
  `concepts_can.py review <folder>` builds judge/her_can_concepts_r1, `verify` rebuilds it byte for byte, `notes`
  prints the note per option): her body dark, the can mid grey, the engine's water light, drawn flat from each frame's
  tip along the engine's own path. Facing S: SA her right hand, the can beside her hip three quarters to the camera; SB
  both hands, centred, end on; SC her left hand, the locked side view swung in across her front, the rose on her toe.
  Facing N: NA her right hand, held out beside her waist, lifted and tipped away, the rose the highest part; NB her arm
  straight out, the locked side view tipped as side on; NC both hands, the can in front of her, half hidden. Found
  first, in the engine: the watered square has no fixed place against her feet; facing S it lies wholly below her
  frame (a 20-22 px fall); facing N it is behind her head and body, so every N option is shown at the game's own spot
  and with the square at the axe's drawn spot (16 px east, 17 px north), as a proposal. My pick: SC facing S, NA with
  the placement facing N. Verdict (one blind critic, 1x on the soil): SA 5, SB 2, SC 5.5; facing N at the game's own
  spot, then placed: NA 3 / 5, NB 2.5 / 4, NC 3.5 / 5.5; SC and NC picked, neither ready. BLOCKING: SB's water from her
  body and its can a ball; every facing N option at the game's spot waters bare ground while a square behind her head
  darkens; NB a sideways pour; SC's ready pose a handbag, its spout a strap over her lap. The placement is not worth a
  16 px hop. Before pixels: SC with SA's visible spout, 4 px outward and 2 up, the rose on the soil near (31, 58); NC
  restaged with NA's arm and lift, the can turned so its spout goes away and inward, the water landing near (36, 47).
- **21, e1** (P1 B4, her hoe facing S and N, concept-first as the axe was, OWNER_QUEUE decisions 16 and 26; drill 18's
  method on a tool that bites the ground and drags): the whole 8-frame swing staged three ways per facing as flat
  silhouettes (`tools/art2x/reset/concepts_hoe.py`; `review <folder>` builds judge/her_hoe_concepts_r1, `verify`
  rebuilds it byte for byte, `notes` prints the note per option): her body dark, the hoe mid grey (the locked side-on
  hoe's own drawings and the parked plate on its face, placed, never redrawn), the ground mark (a dark cut, turned soil
  in the hoe's two clod tones) on 5-6; no smear. Per option a flat strip, a soil strip and a game-timing GIF on the
  farm's own ground with the square at the tap's stand (TODAY) and at the option's proposed spot (PLACED), and a
  tool-path picture. Facing S: SA both hands, the plate on its face, landing centred in front of her boots; SB both
  hands, the locked side views across her apron, landing in front of and outside her right boot, a 3 px drag; SC her
  right hand alone, the side-on hoe out to her right, a 5 px pull. Facing N: NA both hands, the "7" up beside her
  shoulder, the rest view down beside her right knee; NB her right hand alone on the passed axe's path, the "7" raised
  over her shoulder and landing beside her hair; NC both hands, the "7" set down beside her shoulder and dragged 9 px
  down her side. Found first, in the engine: the square has no fixed place against her feet; facing S a blade kept in
  her frame lands within 3 px of her soles and 6 rows short of the square at the tap's stand; facing N every landing
  that shows is past the square's right edge. So each option is shown with and without a walk-in spot (facing S the
  square's near edge at her heels; facing N she stands 18 px west of its middle line). My pick: SB facing S, NA facing
  N, each with its spot. Verdict (one blind critic): SA 2.0, SB 4.0, SC 3.5; NA 3.5, NB 2.5, NC 3.0; SB and NA picked, neither ready: nothing
  landed inside the square at today's spot, and the placement was then ruled out (decision 30).
- **21, e2** (the coordinator's rulings on e1's verdict; OWNER_QUEUE decision 30, no placement and no step): two options
  per facing at today's spot, two hands everywhere, under neutral names (`concepts_hoe.py review2` builds
  judge/concept_e2: flat strips, soil strips with the engine's soil burst from the square's near edge, contact sheets
  that show the motion without a GIF, path pictures; `check2` measures the grip, the face and the landing). S1 the
  critic's path for SB at one blade angle, the pull up the screen; S2 a longer reach and a 7 px pull; N1 the critic's
  staging, a 4 px lean opening a pocket beside her waist inside the square; N2 the rest view only, a 2 px lean. Not
  judged: the hoe went on to finished frames (the owner: people use their own limbs), drawn from S2's and N2's staging.
- **21, e3** (finished frames, round 1; tools_f HOE['S'] and HOE['N'] on grids_f THRUST_HOE_S and THRUST_HOE_N): one
  rigid hoe at one angle in every frame, both hands on the haft, her own passed head and her passed two-handed poses
  with the haft laid to their fists; facing S the top under her chin with her shoulders up, the bite outside her right
  boot, the pull up the screen as her arms bend; from behind the haft on her shoulder at the wind-up, the bite beside
  her waist inside the square with her fist and the haft showing. judge/hoe_SN_r1 (`hoe_sn_judge.py`): ours and
  today's under neutral names on the same ground. Verdict: pending.
- **22, r1** (P1 B4, her fishing rod facing S and N, concept-first as the axe was, OWNER_QUEUE decisions 16 and 26; drill
  18's method on a tool the ENGINE finishes: the line and float are drawn by the game from the drawn tip): the whole
  cast, frames 0-7, staged three ways per facing as flat silhouettes (`tools/art2x/reset/concepts_rod.py`; `review
  <folder>` builds judge/her_rod_concepts_r1, `verify` rebuilds it byte for byte, `notes` prints the note per option):
  her body one value, the rod a second, the engine's line a third, drawn from each frame's tip as fishDraw draws it;
  the float, the ripples, the power meter and the water and bank the game's own, in their own colours (two stills cut
  from the running game at the pond's north and south banks). Per option a strip on the light ground and on the water's
  tone, the cast and the bite and fight as GIFs at the game's timing at the water's edge, and a picture of the tip per
  frame. Facing S: A tipped down at the water (her right hand, the tip low outside her right boot, the line running
  on); B shortened (both hands, a flick from the hip, held level, the tip at waist height); C swung out and up (her
  left side, about 60 degrees across the tip of her hair, the tip beside her head, the line falling to the float).
  Facing N: A steep beside her head (the fist outside her right hip, the tip over her head's height); B leant in behind
  her head (both hands hidden, only the rod's top showing over her crown); C swung out to the side at 45 degrees (the
  line doubling back, a V). Found first, in the engine: the projection draws a rod pointing at the camera as a dot and
  one pointing away as an upright that never moves; the power meter stands where a wind-up on the right is; the line
  and float are drawn last, over her; facing N a short cast lands the float in her hair. My pick: C facing S, A facing
  N. Verdict: pending.
- **23, f1** (P1 B9, her fear faces, after four pixel rounds plateaued at sprite 5.0-5.5 and HUD 5.5 against hidden
  heads at 8.0 and were parked at round 4, OWNER_QUEUE decision 25, on one cause both critics named in every round: the
  hidden heads change an expression with SOLID DARK STROKES of 2-4 px that read at 1x, ours changed whites, pinks and
  single px under a fringe on the brow line): an expression drawn ONLY with dark strokes (the outline's dark, the mouth's
  plum, her skin's shadow: a brow or the fringe's own edge lifted as one clump, the lid bar, the mouth line), three
  options per tier, t1 uneasy to t4 breaking, on her locked face, no whites, glints, sweat or tears, every tier 20+
  dark px from the one before (`tools/art2x/reset/concepts_faces.py`; `concepts_faces.py review <folder>` builds
  judge/her_faces_concepts_r1, `check` counts the dark px per tier and rebuilds the folder byte for byte). Passes when
  the critic's cold read names each pick as its tier's fear at 1x, the four picks rise as dread, nothing BLOCKING; then
  pixel round 5 on the picks. Measured first: LESSONS "P1 B9 faces concepts r1, measured first" (an expressive Sun
  Haven head moves 18-30 dark px: most at the lid bars, then the brows, least at the mouth). The three sets: A through
  the BROWS (near-black brows on bare skin under a fringe lifted once, their inner ends climbing, a small pressed
  mouth); B through the FRINGE AND THE EYES (the fringe's own edge re-cut as one dark stroke that lifts a row a tier,
  framed eyes, a mouth that shrinks to nothing); C through the MOUTH (A's brows in the softer plum, the mouth turning
  down, widening and opening into a sob). Dark px per tier: A 20, 20, 20, 28; B 20, 22, 21, 22; C 20, 20, 24, 26.
  Found while drawing: with no white allowed the lid bar can only frame the eye (thicker reads stern, lower tired), so
  the brows carry each 20, and only by changing rows; her forehead has three rows, so all three sets meet on the top
  row at t3. My pick: A1, A2, A3, A4. Verdict: pending.
- **20, k2** (the coordinator's round 2 rulings, OWNER_QUEUE decision 30: no placement and no side hop for the can;
  facing N the water inside the part of the square that shows beside her waist, columns 32-39, rows 40-50, from a spout
  that tips down; the stream the engine's own; a contact sheet for the motion; a neutral folder name): two options a
  facing, all 8 frames, where the game stands her today (`concepts_can.py review2 <folder>` builds judge/concept_k2).
  Facing S, her left hand, the whole can side on against the soil with a spout that shows: SC2 (the critic's change,
  tipped about 50 degrees, the rose beside her boot) and SD (carried low, lifted 7-8 px and tipped about 70 degrees).
  Facing N, her right hand: NC2 (the whole can at her right, its spout back in toward her, the water between the can and
  her waist, today's engine numbers) and ND (carried at her side, swung in front of her, the spout out past her side).
  The water in the engine's own colours (stream(), toolfx.js waterStream ported), flowing in the GIFs; a contact sheet
  per option with two onion skins. check2 holds the rulings (the landing inside the strip, the spout down on the pour, no
  snap, the stream off her figure). My pick: SC2 facing S, NC2 facing N. Verdict (one blind critic): SC2 6, picked and
  READY for pixels; SD 5; NC2 4.5, picked, not ready (a bag at the ready, the level arm a shelf, a wing on the tank, the
  puddle on or under the square's line); ND 4. Both facings went to pixels as one round (judge/can_SN_r1), the arm her own.
- **24, m1** (the man's HEAD, restarted concept-first after nine polish rounds, a drill and a costume redesign held him at
  7.5; OWNER_QUEUE decisions 1, 2, 8 and 29): four heads on his parked body, idle S and E, in three values plus skin and
  the same pixels in flat colour (`tools/art2x/reset/concepts_man_head.py`; `review <folder>` builds
  judge/man_head_concepts_r1, `check` holds the misread rulings and rebuilds the folder byte for byte, `notes` prints the
  misread list, the risks and the pick, `parked <png>` sets the parked head beside them for us). Written first: every
  misread his head has had, by cause, and seven Sun Haven men measured; the parked hat's edge sat one row over the lids,
  so no brow or brim shadow had a row to live on. A the hat pushed back; B iron-grey hair over black brows; C a full short
  beard; D a low flat cap, heavy brows and stubble. One face build for all, so only the idea differs. Tried and dropped: a
  brim lifted until it hid the crown (a cone), silver temples in dark hair (a headband side on), a teal ribbon (a boater),
  a cap widest at the top (an officer's), brows resting on the lids (a mask), a V hairline. My pick: C, then D. Verdict:
  pending.
- **25, l1** (P4 the farmhouse yard, before round 4: both critics named leaf-shaped edges as the gap to every hidden tree and shrub): one
  ball of leaves, 32 px, and one three-lobed bush, three ways on one light (`reset/yard4_f.py leaves()`, way = shingle, rosette, dash). Studied
  first, by eye and measure only: a good crown has no dark cracks; its borders between tones are leaves, its lit rim has no black line, its low
  third is in its own shade. SHINGLE: leaves 3-5 px long, each a lit half and an under half, dark ones laid first, lit ones over them. ROSETTE: the
  same with a third of them in whorls of five round a dark eye. DASH: two-tone strokes only. Found on the way: every leaf pointing out from the
  middle is a sea urchin, so inside they hang every way and only the rim points out; one step between a leaf's halves everywhere is noise, so the
  light and the shade stay quiet and the drawing is where they meet. WINNER: shingle for bushes (two sizes, big ones on the rim), rosette for the
  oak (whorls break up a crown 150 px wide). Dash went to wool. Verdict: it worked. Oak 7 / 7 (6.5 / 6 before)
  against a best hidden tree of 7.5 / 7.5, bushes 6.5 / 6.5 (6 / 5.5 before).
- **26, b1** (P2, the typed chat busts, after Caitlyn's round 1: the bust 4 and 4.5 against today's 5 and 5.5 and
  hidden busts at 8 to 8.5; hair 3.5, hands 3 to 3.5, top 3.5 to 4: the gap is form, not finish): three studies typed
  before round 2 is drawn (`tools/art2x/reset/bust_d.py`; `bust.py drills <folder>` writes ONE picture, the drills
  beside today's portrait and round 1's bust, `check` composes them, prints the hair drill's numbers beside the
  reference's and rebuilds the picture byte for byte). Passes when the coordinator believes each beside the reference
  at 1x; then round 2 from a new outline (pose C). Measured first: LESSONS "P2 bust drills d1, measured first" (the
  reference's locks, their ends, the one broken band of shine, its hands and its folds). HAIR: the blonde head, no
  face: a dome and eight overlapping locks that bend twice and end in points, one band of shine in five pieces, a
  deeper blonde, the pink each lock's own end with a border of teeth. HANDS: the two of pose C on their WHOLE ARMS
  (OWNER_QUEUE 87): the near arm from shoulder to an elbow at chest height and up to the hand at her glasses' corner;
  the far arm in one form down to the thumb in her pocket. CLOTH: the tank top on a ribcage, planes in five steps,
  nine wedge folds from six points of tension, a 1 px lit rim. Verdict (the coordinator's own look, no score): "the jump I
  wanted: the hair has form, the arm is an arm"; round 2 is drawn from them, with the blonde lighter (it went mustard),
  two more fringe locks, the chest's light a step down (leather), one long fold and two wedges at the belt, the far
  hand's fingers cut by the pocket's edge.
