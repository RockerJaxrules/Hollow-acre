# Chat portraits v2 (P2): the spec

The owner: "For chat sprites make them full, Sun Haven as an example, and make the tits big but still natural. Use reference." Then:
"your not using sun haven for a reference enough look at the sun haven chat sprites they need to look more like those ones". So the
chat portrait becomes a bust in the manner of Sun Haven's chat busts (reference only, never traced): the head to the hips, a fixed pose
with the hands showing, adult proportions (children drawn as children), our own characters, colours and signature clothes. The adult
rules are STANDARD.md §2 (Caitlyn and Everett: the likeness rule; Everett is a child and always modest).

Status: SAMPLE ONLY (Caitlyn `mae`, Everett `pip`, Gideon `gideon`; neutral, happy, scared; day, night, wet). Not approved. Behind
`?hd=1` only. Nobody else has a v2 portrait; the other 30 keep today's.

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
| a character's sheet | `spr/hd/port2/<id>.png`: its faces in columns (the order `port2.json` lists), day, night, wet in rows | `portrait2.py install` |
| the list | `spr/hd/port2/port2.json`: `{v:1, cw, ch, vars, crop_y, ids:{id:{src, expr:[...]}}}` | `portrait2.py install` |
| the generator | `tools/art2x/portrait2.py` (`sample`, `install`, `check`) | |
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
- **Night** is a grade of the day palette (every pixel is a palette entry, so a grade cannot make noise): today a split grade (lit steps
  warmed, shaded steps cooled) and a 1 px cool rim. The critic read that rim as a halo: the next round lights night from one side (a warm
  lantern key, cool shadows on the other), still a grade, no redraw.
- **Wet** is a grade (hair soaked darker and warmer toward honey, cloth darker, skin barely) plus an overlay (beads on the lenses and
  skin, rain streaks on the empty ground of the cell). Clumped wet hair would be a redraw of the hair layer only (a generator setting).

## 5. Checks

- `portrait2.py check`: solid pixels; no skin island under 5 px outside the hand-placed face pixels; at most 40 colours a character by
  day; at night hair, skin and clothes at least 0.06 apart in grey where they touch.
- `test_port2.js`: flag off unchanged (today's portrait pixel for pixel, 128x128, no inline size); flag on: the v2 cell pixel for pixel,
  whole device px per art px, faces falling back, the night row, portlive kept off, an id without v2 keeps today's, small canvases;
  phone 390x844: 2 device px per art px, the bust inside the screen and never over the words or buttons, outside the box's scrolling and
  hidden with it, the box's text and buttons inside it.

## 6. The rollout (after the owner approves the sample)

33 characters x 12 faces x 3 variants. Night and wet are grades (free once a face exists). The work is the 33 drawings and their 12
faces. The sample's critic rounds showed that shapes lit by formula read as "pale flat vector art" beside the reference; the method for
the bodies moves to the approved 3D blockout + hand finish (METHOD.md): pose library (hand on hip, arms folded, hands behind, holding a
tool), garment library (shirts, coats, aprons, dresses, overalls, knits), each blocked in 3D, rendered in toon bands, then finished by
hand (folds, seams, buttons, tapered locks, the face). See the report in the P2a hand-off for the estimate in rounds.
