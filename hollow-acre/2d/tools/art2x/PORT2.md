# Chat portraits v2 (P2): the spec

The owner: "For chat sprites make them full, Sun Haven as an example, and make the tits big but still natural. Use reference." Then:
"your not using sun haven for a reference enough look at the sun haven chat sprites they need to look more like those ones". So the
chat portrait becomes a bust in the manner of Sun Haven's chat busts (reference only, never traced): the head to the hips, a fixed pose
with the hands showing, adult proportions (children drawn as children), our own characters, colours and signature clothes. The adult
rules are STANDARD.md §2 (Caitlyn and Everett: the likeness rule; Everett is a child and always modest).

Status: SAMPLE ONLY (Caitlyn `mae`, Everett `pip`, Gideon `gideon`; neutral, happy, scared; day, night, wet). Not approved, NOT
passing: round 3 scored 4.5 beside Sun Haven where the real Sun Haven control scored 8.5 (it must match), 6 against TODAY.
The engine hookup is committed DORMANT: `spr/hd/port2/port2.json` lists no character, so nobody gets a v2 portrait even with
`?hd=1`; the sample sheets are not committed (the round-3b ones are held in the gitignored `judge/p2_held_r3b/`). `bust3d.py install`
writes the sheets and the list once the owner approves the art. Everyone keeps today's portrait.

## 1. The cell and the screen

- **Cell 176x224 art px.** Measured on Sun Haven's native busts (172x210, 192x220, 135x198): about 170-190 wide and 210-220 tall, cut
  at the hips. 224 = 7 tiles of 32, so the night and wet sheets stay on the same grid as the rest of the 2x art.
- **On screen** it stands on the talk box's top edge, 12 px in from its right, unframed (no tan panel), so the words keep the box's whole
  width. Target heights: 224 css px on a desktop, 150 in the phone layout, 128 on a short landscape screen, each times the talk box's own
  interface scale, then snapped so one art px is a whole number of device px where that is within a quarter step (else a half step):
  - 1280x720 desktop: 1 device px per art px (176x224);
  - 1920x1080: 1.5 (the interface scale is 1.59 there; 2 made the box cover the speakers);
  - 2560x1440: 2; 4K: 3;
  - a 390x844 phone (device pixel ratio 3): 2 device px per art px (117.3x149.3 css px, 352x448 device px).
- The talk box scrolls its own overflow, so while a v2 bust is shown the `#talkPortrait` element is moved out beside the box (fixed,
  placed on its edge, following it as the box grows, hidden with it) and moved back inside for today's portraits.
- Small canvases (the social list, a heart scene's 64 px, the stage caption's 112 px) get the head and shoulders: a square crop a whole
  multiple of the canvas (1:1 for 112 and 128, 2:1 smoothed for 64), from `crop_y`.

## 2. Files

| What | Where | Made by |
|---|---|---|
| a character's sheet | `spr/hd/port2/<id>.png`: its faces in columns (the order `port2.json` lists), day, night, wet in rows | `bust3d.py install` |
| the list | `spr/hd/port2/port2.json`: `{v:1, cw, ch, vars, crop_y, ids:{id:{src, expr:[...]}}}` | `bust3d.py install` |
| the generator | `tools/art2x/bust3d/bust3d.py` (`render`, `sample`, `install`, `check`, `measure`); section 7 | |
| the round-1 generator (shapes lit by formula; kept for its `today_cell`) | `tools/art2x/portrait2.py` | |
| the engine | `src/port2.js` (LATE369 in `tools/build_release.py`), one guard in `src/portlive378.js` | |
| the test | `tools/art2x/test_port2.js` | |

`spr/hd/port2/` is a subfolder, so `hd_index.py` does not list it and `index.json` is untouched. A sheet is about 20 KB (3 faces x 3
variants); the full set of 12 faces would be about 60-80 KB each, 2-3 MB for 33 characters, loaded only when someone speaks.

## 3. The engine (behind ?hd=1; without it nothing runs)

- At boot only `port2.json` is read. A character's sheet loads the first time they are drawn; the talk box shows an empty frame of the new
  size for that moment instead of jumping between sizes; a sheet that fails stays on today's portrait. Six sheets are kept decoded.
- `drawPortrait(cv, id, expr)` draws the v2 cell for a listed id, today's portrait otherwise. A face not drawn yet falls back along
  `PT2_FALL`: laugh, love, smug to happy; cry to sad to scared; sad, angry, think to neutral; surprised and wrong to scared.
- `portraitVariant()` picks the row (lantern-lit at night outdoors, wet in a storm, else day), as today.
- `portlive378.js` (today's blink and mouth, painted from `PLV_GEO`) skips v2 portraits. v2 live blink and mouth come with the rollout
  (each face gets its own lid and mouth frames, drawn by the generator, not painted over).

## 4. Faces and variants

- **Faces** are swaps of the face only (brows, lids, irises, mouth, blush); the pose, hair and clothes are one drawing per character.
- **Night** is the same drawing lit by the lantern pass (a warm key from the viewer's right, low) instead of the day key, then graded:
  what the lantern reaches keeps its colour, warmed; what it misses turns cool and dark. No rim (round 1's 1 px cool rim read as a halo).
- **Wet** is a grade (hair soaked darker and warmer toward honey, cloth darker, skin barely) plus beads (a bright pixel over a darker one)
  on skin, hair and cloth. No streaks on the cell's empty ground (they showed the cell's rectangle over the talk box).

## 5. Checks

- `bust3d.py check`: solid pixels; no outline gaps; no cluster under 3 px outside the hand-placed pixels; at most 72 colours a character
  by day (the reference busts use about 55, 30-83 measured); at night hair, skin and clothes at least 0.06 apart in grey where they touch.
- `bust3d.py measure`: tones per material, colours, clusters, outline gaps, inner-line density and outline value, beside the same
  numbers for the reference busts (study only; nothing of theirs is copied or committed).
- `bust3d.py parity`: the pass gates at the reference's MEDIANS (owner: a portrait passes only when the critic rates it the same as or
  higher than the real Sun Haven bust scored in the same round, and it beats TODAY): inner lines ~57 per 1000 px, the figure's width
  ~.83 of the bust height, the head-and-hair silhouette jaggedness ~1.32, the face at most 40 px wide at the eyes. `heads` writes the
  flat head-and-hair silhouette check and the head proportions.
- `test_port2.js`: the committed list names no one (flag on: today's portrait pixel for pixel at 128x128). The engine is checked against
  a FIXTURE: test sheets drawn at run time and a list naming them, served in place of `spr/hd/port2/` by the browser's request routing
  (nothing of it is in the build or the repo). Flag off unchanged (today's portrait pixel for pixel, 128x128, no inline size); flag on: the v2 cell pixel for pixel,
  whole device px per art px, faces falling back, the night row, portlive kept off, an id without v2 keeps today's, small canvases;
  phone 390x844: 2 device px per art px, the bust inside the screen and never over the words or buttons, outside the box's scrolling and
  hidden with it, the box's text and buttons inside it.

## 6. The rollout (after the owner approves the sample)

33 characters x 12 faces x 3 variants. Night and wet are grades (free once a face exists). The work is the 33 drawings and their 12
faces. The sample's critic rounds showed that shapes lit by formula read as "pale flat vector art" beside the reference; the method for
the bodies moves to the approved 3D blockout + hand finish (METHOD.md): pose library (hand on hip, arms folded, hands behind, holding a
tool), garment library (shirts, coats, aprons, dresses, overalls, knits), each blocked in 3D, rendered in toon bands, then finished by
hand (folds, seams, buttons, tapered locks, the face). See the report in the P2a hand-off for the estimate in rounds.

## 7. The method: Blender for form and light, Python for the pixel finish, a kit of parts (`tools/art2x/bust3d/`)

Round 1 showed that shapes lit by formula read as "pale flat vector art" beside the reference. The busts are now blocked out in 3D and
finished as pixel art in code. Nothing outside is loaded: every shape is written in the kit, no models, meshes, scans or photos.

1. **Kit** (`kit.py`). Body types (`broad`, `woman`, `child`; an adult man is `broad` thinned), poses (`fold`: arms folded with a hand
   gripping the far bicep; `hip`: a hand on the hip, elbow out, the other arm relaxed), hands with five jointed fingers (curls per
   joint), heads (cranium, jaw, cheeks, chin, nose, brow, ears), garments in 3D (apron, kerchief, rolled sleeves, polo collar), cloth
   folds as geometry (ridges at the elbow and down the sleeve, apron folds draped on the body), facial hair (a beard shell below a curved
   cheek line, clumps, a moustache), and hair (a cap and tapered locks over the skull; `curtain` lays several side by side, blended
   into one mass with grooves). All of it is signed distance shapes (`sdf.py`), meshed by surface nets.
2. **Scene** (`scene.py`, Blender 5.x as a Python module, Cycles on the CPU; EEVEE needs EGL). The figure is turned `turn` degrees toward
   the talk text and zoomed about the cell's top edge (the reference's framing: a big head, cut at the hip), seen by an orthographic
   camera at one unit per art px. Passes at the cell, each pixel sampled at its centre: part index, figure-frame position, camera
   normal, depth, the key sun (top left, a little in front), a white sky (fill and occlusion) and the lantern (night).
3. **Finish** (`finish.py`). Each pixel's material from its part and the garment zones (painted over the form by position, so a tank's
   neckline or a jeans seam wraps the body); a cel rule on the key and fill gives six steps (a narrow terminator band, one shadow step
   with a bounce, the deep step only in occlusion: no concentric rings on big forms); clusters under 3-4 px melt; a dark warm outline
   outside the silhouette (lighter on lit edges), inner lines where one part overlaps another (depth jumps), at garment edges and hard
   creases, never on hair; a lit rim inside black tops.
4. **Hand layer** (`hand_touches.py`, the character's own, plus `finish.py` helpers): finger gaps, strand lines between locks, two hard
   shine bands on the hair, seams that follow the surface (`seam`), decals (pockets, belt loops), buttons, rivets, buckles, the pendant
   cord, the earring. Then the face (`face.py`): almond eyes with a heavy upper lash flicking out, an iris dark at the top with a light
   spot, a nose by its side shadow and one lit pixel, lips, blush, the glasses' 2 px rims; the far eye foreshortened with the turn; the
   12 expressions are overlays (`EXPR`).
   The kits are modules of their own (plan F4), each with its 3D builders and its finish half: `face.py` (eyes, brows, nose, mouth,
   blush, glasses; the 12 expressions), `kit_hands.py` (the jointed hand, the arm; the finger gaps), `kit_folds.py` (elbow and drape
   ridges, ridges laid on a surface; wedge folds, fans from a press point, seams that follow the surface, decals), `kit_hair.py` (the cap,
   locks, curtains, the buzz cut with its stubble edge, the beard and moustache; the hand-drawn lock ribbons, two shine bands, pointed
   tips). `px.py` holds the pixel helpers both halves share.
5. **A character** is one dict in `chars.py` (body, pose, head, hair locks, garments, colours, zones, face) plus its hand touches. A new
   character from existing parts is about one parameter file and one short touch function; a new pose or garment is a kit function.

Commands: `BUST3D_BPY=<python with bpy> python3 bust3d.py render` (about 10-40 s a figure, cached in `bust3d/.cache/`, gitignored), then
`sample <dir>` (the judge sheets and `measures.json`), `check`, `install`.

## 8. The drills (plan F5): where they stand (the hand-off)

The owner's rule: a piece passes at no more than half a point under its Sun Haven comparison's (a) score, and must beat
TODAY. This replaced "same or higher" when the owner ruled "It can be off my sun have by .5 but no more". Round 3 of the busts stood at 4.5 beside Sun Haven (the comparison 8.5), 6 against TODAY, so the weak skills are
drilled first, each a small piece beside the MATCHING crop of a Sun Haven bust, by the studio's three steps (SH_PARITY_PLAN §11):
concept at 3x, reduced to the cell, then a separate polish pass that REMOVES noise.

**Kit** (`bust3d/kit_clumps.py`): hair as 2D clumps over the 3D head (tapered strokes on Catmull-Rom spines in head units: x right,
y down, 1 = the projected cranium radius; layers `back` (behind the figure), `frontb` (over the body, behind the head), `mid` (over
the head), `front`); cylinder and dome light from the top left; reduced by majority (tips come to points); the polish merges slivers,
keeps the deep line only at the 2-3 longest overlaps, lays ONE 2 px highlight band along an arc (`band`), fades dyed ends, casts the
hair's shadow on the skin. `buzz`: a matte buzz from the skull's own light above an M hairline (no shell, no line at the brow), a lit
top-left area, a few 3 px strokes, a fuzzy 1 px edge; `beard_tufts`. `hands2d`: the back of the hand and four fanning fingers at the
posed 3D wrist (same three steps). Master ramps: `pal.MASTER` (written out from `sh/ramps.py make_ramp`).
**The method change (hair r4, hands r3 on): hand-placed pixel grids** (`bust3d/grids.py`, assets in `bust3d/grids/*.pxg`). The
procedural kit plateaued, so the hair and the hands are typed pixel by pixel as `.pxg` grids (tools/px/grid.py's format; `grid.py view`
shows one alone) over the 3D render, which is only the underlay (placement, form, light). Extra lines: `at X Y` (the grid's top-left in
the cell), `ramp <mat> <7 chars>` (the grid's palette becomes the material's seven steps), `map <ch> <mat> <step>` (skin in a cast
shadow, cloth under a hand), `erase <ch>`, `remap <mat> <from> <to> <part>` (the underlay's steps moved within a body part: Caitlyn's arm onto the middle tones), `front x0 y0 x1 y1` (the grid may paint over the body there; elsewhere the torso, neck, arms
and garments stay in front, so hair hangs behind them). `finish.run` applies `C['grids']` after the hand touches, before the face; the
night and wet grades still work. `grids.py under <cid> out.png x0,y0,x1,y1` shows the underlay at 4x with the cell's coordinates,
`view` the result at 1x, 4x and grey. The grids are drawn in passes (ribbon silhouettes and value masses as hand-placed polygons, then
wedges, crescents, tips and stubble edges typed row by row, then the outline, then the cast shadow on the skin) and baked into plain
rows (`grids/src/*.src` are the authoring sources: polygons, typed rows, `trp` wave bands; `python3 bake.py <name>.src ../<name>.pxg`). Variants: `<id>_px` (the hair grid on the bald head), `<id>_pxh` (plus the hand grid);
`drills.py hair <dir> px` / `hands <dir> px` build the folders. Palettes: the master ramp (`pal.MASTER`) plus a near-black wedge step
in the hair's own hue and the MASTER7 near-white crescent.
**Variants** (`bust3d/chars_drill.py`): `<id>_d1` the drilled hair, `<id>_d2` plus the hands, `mae_d4` the figure (a narrower
round face `mae_n`, the far hand raised beside the face, the hip elbow out). Rendered like any character (`bust3d.py render mae_d1`).
**Harness** (`bust3d/drills.py`): `preview <id> out.png [grid]` (the head at 1x and 4x with a head-units grid), `hair <judge dir>`,
`hands <judge dir>`; `measures()` (jaggedness, face width, colours, lines) and `hair_stats()` (the critic's two hair measures:
interior dark-line px per hair px, the longest highlight run; the same rule on the Sun Haven crop). Also run `sh/shmeasure.py --cat
bust` on each cell. `bust3d.py parity` now measures fill as the figure's width over its own height (the natives are trimmed).

| Drill | Round | Ours (a) beside SH | The SH comparison (the bar) | The critic's first fix / notes |
|---|---|---|---|---|
| 1 hair | r1 | Caitlyn 4.5, Everett 4.5, Gideon 5 (each +1 to +1.5 over 3b) | 7.0 (1x only: advisory) | half the clumps, wide; lines only at the biggest overlaps; one crown band |
| 1 hair | r2 | Everett 5.5, Caitlyn 5.0, Gideon 5.0 (the buzz read as balding) | 8.5 | widen the ramp: a violet WEDGE where each lock tucks under, a near-white crescent per lock; the buzz two steps under the forehead |
| 1 hair | r3 | Caitlyn 5.5, Everett 5.5, Gideon 5.0 | 8.5 | BLOCKING: Caitlyn's far side a herringbone (a braid), Everett's shine one line (a headband), tufts ringed (dreads), Gideon a hood/cap; jaggedness 1.15-1.18; the procedural kit plateaued (+0.5 a round at best) |
| 1 hair | r4 METHOD CHANGE | Caitlyn 5.5, Everett 6.0, Gideon 5.0 | 8.5 | curtains stringy (thin strokes), no S-waves; Gideon a skullcap (peach scalp rim); tufts a crest. Grids: | hand-placed grids `grids/{mae,pip,gideon}_hair.pxg`; jaggedness 1.37 / 1.19 / 1.08; lines .048 / .021 / .001; value range .60 / .44 / .25 |
| 2 hands | r1 | Caitlyn 4.5 (better than 3b), Gideon 3.5 (worse: a striped pad) | 8 | cut the fingers INTO THE OUTLINE: tips of different lengths, the outline colour between every finger, a lit ridge each, a warm red shadow; Gideon from 3b's 3D grip |
| 2 hands | r2 | Caitlyn 4.0, Gideon 4.0 | 6.0 (a swing: the same crop scored 8 in r1) | BLOCKING: Caitlyn's hand two steps under its forearm (a maroon smear); Gideon's tips 6 px short of the sleeve, a comb of stripes |
| 1 hair | r5 | Caitlyn 6.0, Everett 6.0, Gideon 5.5 | 8.5 | Gideon's stair-stepped hairline (a cap); Caitlyn's wedges dabs (flecks); Everett's leaf tuft; silhouettes smooth |
| 1 hair | r6 | Caitlyn 6.0, Everett 6.0, Gideon 5.5 | 8.5 | PLATEAU (about 6 for two rounds): Caitlyn's darks evenly spaced dashes (a ladder); Gideon's dome a smooth gradient (a leather cap's sheen), the beard one near-black fill. DRILLS PAUSED for the owner |
| 2 hands | r4 | Caitlyn 6.0, Gideon 5.0 | 7.0 (Miyeon) | Gideon's fingers level slats, a cut-wrist gap; Caitlyn's forearm near-white, straight sticks |
| 2 hands | r5 | Caitlyn 6.5, Gideon 5.5 | 7.0 | still climbing ~0.5 a round: Caitlyn's fingers a rake (even fan); Gideon's tips in one column on the fold line, a flat back, a mole px. PAUSED with the hair |
| 2 hands | r3 METHOD CHANGE | Caitlyn 5.5 (+1.5), Gideon 4.5 (+0.5) | 6.5 (weak: fingers merge at 1x) | Gideon's fingers bars ending on one line, a mitten knuckle. Grids: | hand-placed grids `grids/{mae,gideon}_hand.pxg`: Caitlyn on her forearm's own steps, Gideon ~25 px over the sleeve, tips curling |
| 3 cloth | not started | | | folds where the body bends and presses, seams, belt, apron; no flat facets; line density ~57 |
| 4 figure | trial | `mae_d4`: fill .74 (SH all-natives median .78), face 48 px at the eyes (gate 40) | | the raised hand reads as a wave; the face kit needs a narrower 3/4 face |

Measures for hair (`drills.hair_stats`, the same rule on the Sun Haven crop): value range in grey (gate it against the comparison),
interior dark-line px per hair px, the longest highlight run. The reference's hair is found by hue, which is rough for warm hair.
**PAUSED (the coordinator's ruling after hair r6 / hands r5): no more rounds until the owner decides.** The hair plateaued at about 6
against the bar of 8.5 for two rounds, and a bust cannot pass while its hair is stuck, so under the owner's rule the portraits go to
the owner. The hands were still climbing about 0.5 a round.

Score history (a), beside each round's Sun Haven comparison:
- Hair (bar 8.5 every round from r2; r1 7.0, advisory): Caitlyn 4.5, 5.0, 5.5, 5.5, 6.0, 6.0; Everett 4.5, 5.5, 5.5, 6.0, 6.0, 6.0;
  Gideon 5.0, 5.0, 5.0, 5.0, 5.5, 5.5 (r1-r3 the procedural clump kit, r4-r6 hand-placed grids).
- Hands (bar 8, 6.0, 6.5, 7.0, 7.0): Caitlyn 4.5, 4.0, 5.5, 6.0, 6.5; Gideon 3.5, 4.0, 4.5, 5.0, 5.5 (r1-r2 the 2D kit and the 3D grip,
  r3-r5 hand-placed grids).
The critic's gap, hair: "their hair is a few wide ribbons in S-curves, each fully shaded; ours is a filled mass with marks laid on
top". Hands: "Sun Haven builds a hand from its structure: a thumb, a knuckle ridge, fingers that touch and turn with the form".
What the next artist would try (from `grids/src/*.src`, re-baked with `bake.py`):
- Caitlyn: three ribbons per curtain, each drawn whole and shaded as one form (lit band, base, shaded side), darks only at 2-3 tucks;
  no wedges, bands or crescents laid on separately.
- Gideon: a matte buzz of short strokes radiating from the crown, not a smooth gradient dome; the beard's own steps and a broken edge.
- Everett: tips breaking the silhouette (jaggedness 1.21 vs 1.32), each the end of a ribbon 5+ px wide.
- Hands: a staggered curve of tips (never one column), the ring and little fingers closed up to the middle, the little finger shorter,
  a thumb, a knuckle ridge.
Still to come after the owner's decision: the cloth drill, the figure drill, then the three busts rebuilt and critic rounds.
Earlier notes: the critic's notes on hair r3 and hands r2 (LESSONS.md has every round's rule, tools/px/PRACTICE_LOG.md the scores); the cloth drill; the figure drill (a narrower 3/4 face for all three, Everett's
child face too); then rebuild the three busts from the passed kit (`bust3d.py sample`), critic rounds against their comparison.
Known in passing: Gideon's kerchief knot pattern can read as letters ("KLR") at 3x.
