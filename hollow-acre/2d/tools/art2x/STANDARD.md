# Hollow Acre art standard 2x

This is the bar for the whole art rebuild. The owner asked for "better pixel art, more detailed" at the level of Sun
Haven, keeping "a similar character model shape". Every sprite we redraw is drawn by us, in our own dark autumn horror
style. The first sample is the player (`sample/`, made by `player2x.py`).

**Scope (owner, Dec 4):** "rebuild everything... animations to match Sun Haven, better icons, all of it, still with our
run-down style that works with our game. Maybe animations can stay the same... you should probably keep them the same."

- The rebuild covers every sprite, tile, icon and UI piece, at this standard and in our run-down style.
- **Animations keep today's motion.** Each action keeps the same frame count, timing and poses; only the drawing is
  redone at the new detail (section 8).

## 0. What makes high-detail farm-game pixel art read as rich (research, Dec 4)

**Sources.** In round 1 the network blocked every reference host. For round 2 the owner allowed them, and six official
Steam screenshots were measured. They are kept in the scratchpad only. No pixel was taken from any game.

**Measured on Sun Haven's official screenshots (1920x1080):**
- One art pixel is about 3 screen pixels.
- A world character is about 40 art px tall, with a chibi head about half of that.
- Outlines are near-black warm brown, 1 px, all the way round.
- Colours are saturated, in 3-4 tone clusters per material, with crisp 1-2 px highlights on hair and metal.

So their world sprites have about today's pixel density. Their richness is finish, not pixel count. At 2x we must keep
that finish (dark outlines, clean clusters, readable faces), or the extra pixels just read as soft. Round 1's critic said
exactly that.

- **Sun Haven (Pixel Sprout Studios).** The studio's artist job post says sprites are drawn at a 24x24 and 32x32 pixel
  density. A fan guide credits the look to a brighter palette and more detailed portraits.
  - Its polish comes from these things:
    - coloured outlines (never flat black) that lighten on lit edges;
    - hue-shifted ramps (shadows go cool and violet, lights go warm);
    - big readable faces with a clear eye glint;
    - hair in large clumps with a shine band;
    - clean clusters, so nothing speckles while walking;
    - large, fully rendered chat portraits that show the upper body.
- **Contrast: Sea of Stars (Sabotage)** uses the same "hi-bit" approach: more pixels per character, one consistent light,
  and lights in the world that grade the sprites at night instead of repainted night sprites.
- **Contrast: Eastward (Pixpil)** is dense hand detail: texture only where the eye reads a material, quiet flat interiors,
  and strong cast shadows.
- **What we take, as rules (not designs):**
  - double the pixel density;
  - 6-step hue-shifted ramps;
  - a coloured selective outline;
  - one light;
  - clusters big enough not to flicker;
  - every item drawn for every facing;
  - night handled by the engine's light.
- **What we keep as ours:** our silhouette and on-screen height, now with adult proportions (section 2), the dark
  autumn palette, our own faces, hair, clothes and characters.

Reference rule (owner): official screenshots, trailers, press kits, wiki images and, for side-by-side measuring only,
sprite and texture sheets. These are kept in the scratchpad only, never in the repo or a commit. They are for measuring and
comparing, never for tracing, copying, recolouring or closely imitating a sprite, face, outfit or design.

## 1. The five numbers

| | Today | 2x standard |
|---|---|---|
| Player frame | 48x64, anchor 24,60 | **96x128, anchor 48,120** (exactly twice the 1x frame; the feet land where the 1x feet do) |
| Player height | 45 px | **about 90 px** (top of the hair at y 33, a crest up to y 26; soles at y 121); **head about 1/3 of the height** |
| Tile | 32 units, 32 px | **32 units drawn at 64 art px** (1 art px = half a game unit) |
| Colours | 5-step ramps, ~70 per sheet | **6-step ramps per material; 26-40 colours per character sheet** |
| Smallest cluster | none | **5 px on skin, 3 px elsewhere; no lone pixel except a deliberate glint** |

## 2. Proportions: adult, at today's height

**Hard rule (coordinator, after round 1):**
- Every adult character must read as an adult at 1x in a cold read. Round 1's chibi proportions (the head as tall as
  the body) read as "kids".
- Revealing outfits ship only on bodies that read as adult.
- A judge's cold read gives each figure an apparent age. Anything that reads under 18 is blocking.

Today's player (front idle, 48x64):

| Part | Rows today | Height today |
|---|---|---|
| head with hair | 15-38 | 24 rows |
| torso | 39-50 | 12 rows |
| legs and shoes | 51-61 | 11 rows |

At 2x we keep the on-screen height (about 90 art px) and the silhouette's width, but the head is about 1/3 of the height.

| 2x part | Front | Side |
|---|---|---|
| Head with hair | rows 33-63 (about 31 of 90 px); skull 24-25 wide, inside the shoulders | |
| Skull | 24-25 wide; jaw tapers from row 52 to a defined chin at 63 | 27 deep; nose 3 px past the face line; a jaw corner under the ear |
| Eyes | 5x3 each, at rows 48-50 (half the head's height), one eye-width apart (x 40-44 and 51-55); brows at 44-46 | one eye, 4 wide, at the front |
| Neck | 8-10 wide, rows 57-67, in the head's shadow | 9 deep |
| Torso | shoulders 65, waist 80, hip 88, crotch 92 | chest front x 41-42, back x 55-56 |
| Arms | tubes 5-7 px wide, 30 px from shoulder to hand; elbow at the waist; hands at mid-thigh (row about 100) | near arm over the torso; far arm behind it, one step darker |
| Legs | 9-11 wide each (thigh tapering to the knee, calf to the ankle), rows 88-115 | hip at 49,88; knee bends toward the facing; locked through an idle breath |
| Shoes | 9 wide, rows 113-121 | heel at the ankle, toe 6 px forward |

Faces are adult:
- a defined jaw and chin;
- eyes at half the head's height, not low in a round face;
- a nose shadow, a mouth line;
- a cheekbone shadow on the shaded side for men.
No round baby face.

- **Female body (corrected after the 1a round-1 critic, Dec 5).** The skull is 25 px wide, clearly inside 30-31 px
  shoulders; waist 20, hips 27; legs 9-10 px wide, arms 5-6 px; the jaw tapers to a narrow chin. A skull as wide as the
  shoulders reads as a child, whatever the height.
  - The bust is large and drawn realistically: natural shape, weight and fall (the fullness sits low, around rows 72-78),
    soft shading from the one light, and a soft under-shadow.
  - In profile it slopes from the collarbone to a low fullest point about 4-5 px past the chest wall, then a rounded
    underside back into the ribs.
  - On a low-cut top, the cleavage is one gentle 1 px shadow line, 4 px long, in the skin's shadow step. Never a hard dark
    streak, and never cartoonish or impossible.
- **Male body.** The skull is 24 px wide inside 35 px shoulders; a straight torso (waist 26, hips 26); legs 10-11 px, arms
  6-7 px; a squarer jaw (chin 10 wide against her 5); thicker, straighter brows, no lash flick.
- **Profiles (both):** a brow, a nose 3 px past the face line, lips, a chin forward of the lips, and the jaw's corner
  under the ear. A smooth curve from forehead to chin reads as an egg or a child.
- **Eyes:** 5x3 for adults. Larger eyes read young.

### Adult figures (owner rulings, Dec 4)

- Adult fictional women, and the player's female body option, have a large bust drawn realistically: natural shape,
  weight and fall, soft shading, and a gentle cleavage line on low-cut tops. Never cartoonish or impossible.
- Clothed always. Nothing explicit. No underwear showing.
- Never on any child or teen-looking character. Vera (16) and every child stay modest.

### Likeness rule (owner, Dec 4)

"Caitlyn still has to look like the Caitlyn photos and Everett still has to look like the Everett photos."

- Caitlyn (portrait id `mae`) and Everett (sprite id `pip`) are based on real people's photos. Their new sprites and
  portraits keep each person's likeness: face shape, features, hair, colouring and build.
- Their body proportions stay true to the photos. No exaggeration of any kind for these two, even where other adult
  characters get curvier designs.
- The cleavage on Caitlyn's tank top stays as it is today, drawn realistically, and is not enlarged beyond her photos.
- The photos are not in the repo (owner's rule). Until the owner re-sends them, the likeness guide is today's in-game
  art, which was built from the photos:
  - Caitlyn: the `mae` entries in `spr/lpc` and the HD portraits;
  - Everett: his sheets and portraits.

## 3. Palette

- **Ramps.** Every material gets one ramp of six: outline, deep, shadow, base, light, highlight.
  - Shadows shift toward violet. Lights shift toward warm yellow. No pure hues.
  - Cloth and skin stop at the light step. The highlight step is only for hair, metal, glass, wet things and eye glints.
- **Mood.** Dark autumn horror: brick red, ochre, moss and olive, bruised denim, oxblood, chestnut and auburn.
  - The values stay full range (crops ran into mud once; never again): skin and pale cloth reach the light step.
  - The mood comes from hue and from the game's own lighting, not from muddy values.
- **Player layers.** Each recolourable slot (hair, skin, top, bottom, shoes...) is drawn with the slot's own 6-step ramp,
  the generator's `outlineRGB` plus `rampRGB` five steps. That way the character maker can still recolour it.
- **Values apart from neighbours.** Hair, top and skin must differ by at least two value steps wherever they touch, so
  they stay apart under the moon grade. Round 1's red bob on a red plaid shirt merged at night.
  - A top is about two steps darker than the skin it borders (a pale top on pale skin reads as unclothed at night).
- **Face colours** are fixed and never shaded: lash, sclera, iris three steps, pupil, glint, lip two steps.
  - Blush is a mix of the skin base and a warm red (a 6 px soft cluster), never a red dot.
- **Check:** each character sheet has at most 40 colours, and no two colours are under 3 Lab apart (`grid.py validate`).

## 4. Outlines

- 1 px, round the whole silhouette, in the darkest step of the material it touches: a near-black warm tone, never pure
  black.
- **Selective, but never on skin.** Where the light hits (an edge open only to the top or left), hair and cloth take the
  deep step, so the figure doesn't look cut out. Skin always keeps the dark outline, so faces and hands read at 1x.
- **Small features are solid.** An ear is a filled shape with no outline ring; a ring reads as a "0".
- **Inner contours.** Only where one part overlaps another (arm over torso, hair over face, jaw over neck):
  - the front part's edge takes its deep step;
  - a different material, or a hard overlap (the jaw, a shoe), takes the outline step.
  - Locks in one hairstyle and segments of one limb get no contour between them. A line at the elbow reads as a doll's
    joint.

## 5. One light, five steps

- **One light** from the top left, slightly in front: vector (-0.45, -0.62, 0.64). Never flip a finished sprite to make the
  other side.
  - E is W's geometry mirrored and lit again from the same top left. A flipped image would be lit from the top right.
- **Each part is a volume** (head, torso, a limb as one bent tube, each hair lock, each bust form). Its brightness
  against the light is stepped into the ramp:

  | Brightness | Step |
  |---|---|
  | under 0.08 | deep |
  | under 0.40 | shadow |
  | under 0.80 | base |
  | under 0.95 | light |
  | above that | highlight |

- **Faces stay mostly base.** The face is a flat volume: light on the upper left of the forehead and cheek, a shadow
  crescent only at the right edge and under the jaw. A face split in half by shadow reads as a bruise.
- **Cast shadows, each one step:**
  - hair onto the forehead (1,2);
  - head onto the neck and chest (1,2);
  - arms onto the torso (1,1);
  - bust onto the ribs (0,1).
- **Highlights:** one broken shine arc on the hair crown, upper left. One eye glint, upper right of the pupil. No
  highlight on cloth.

## 6. Anti-flicker (owner: "lots of flickering on skin")

Flicker is a pixel that changes from frame to frame for no reason. The rules, and the check for each:

1. **Rigid parts are pasted, not redrawn.**
   - The head, face, hair and hats are one block per facing, moved only by the bob.
   - Check: the head and hair box of every walk frame equals the idle side frame shifted by the bob. Expect a 0 px
     difference; `player2x.py check` prints it.
2. **Layers lock to body anchors per facing.**
   - Every garment, hair and accessory is placed from the same skeleton points (skull centre, shoulder, hip, wrist,
     ankle).
   - Patterns (plaid, stripes) are locked to the torso's own origin and move with it, never re-sampled.
   - Check: a pattern band sits on the same torso row in every frame.
3. **Clusters have a minimum size.** At least 5 px on skin and 3 px elsewhere. Smaller islands are melted into their
   neighbours.
   - Then any pixel with no same-colour 8-neighbour takes its neighbours' colour.
   - Check: no pixel without a same-colour 8-neighbour on skin fill (0 allowed). Elsewhere, only the hand-placed
     face pixels and glints.
4. **Limbs shade as tubes.** Light runs along a limb and changes only across it, so a swinging arm keeps the same stripes
   instead of popping.
5. **Bob is exactly 2 px.** No sub-pixel wobble, and no part moves 1 px on its own.

## 7. Accessories and hair: every item, every facing, turned correctly

Owner: "the low hawk goes the wrong way from the sideways view".

- Every item is drawn for S, W, N and E, with its own shape for each. E is the W shape's geometry mirrored, then lit
  again from the top left.
- Asymmetric items (a side part, a hawk's lean, a bag on one hip, an eyepatch) have a defined side on the body. Check
  that side in every facing: from behind it swaps sides on screen; side on, it shows only when that side faces the
  camera.
- **Direction items** (a hawk, a quiff, a cap's brim, a ponytail, a scarf's tails) lead or trail the facing.
  - A hawk's locks lean FORWARD: the tip sits over the lock's front edge, with a long slope behind it. It is tallest over
    the brow and lowest at the crown.
  - Check: in W the tips point left, in E right; from the front the crest is one ridge with shallow notches. Deep
    notches read as a crown.
- One style has one length in every view (front sides to the jaw means the back reaches the collar).
- Faded or shaved hair is short dark hair, never bare skin.
- Hair, hats and hair accessories move with the head on the same frame.

## 8. Frame counts: keep today's motion (owner, Dec 4)

Every action keeps the frame count, timing and poses it has today. The 2x sheet is exactly twice the 1x sheet, row for
row and frame for frame (`hd_index.py` checks this). Only the drawing changes.

| Clip (today's sheet) | Frames per facing | What the redraw must keep |
|---|---|---|
| walk | 9 | frame 0 standing, then 8 steps; bob 2 px at 2x (1 px today); arms swing against the legs |
| run | 9 | the lean held; the free foot tucked behind on the passing frames |
| idle | 4 | a 1 px breath on the torso, a blink; the head never moves alone |
| thrust | 8 | today's poses, with the tool held from the same hand points (doubled) |
| slash | 6 | the same |
| hurt | 6 (S) | head and shoulders knocked back, forearms up |
| spellcast | 7 | the same |
| sit | 4 | the same |

The sample draws the walk's 4 key poses (contact, passing, contact, passing). The sheets for the game redraw all 9.

## 9. Night and lamp light

- Sprites are never repainted for night. The engine (night362.js) grades them.
  - What no light reaches is moonlit: colour mostly gone and shifted blue, low contrast.
  - What a lamp or flashlight reaches keeps its colour, warmed.
- **The art must survive the moon grade.** The silhouette reads through its outline, which is the darkest step. Skin
  stays lighter than the clothes next to it, and the hair is a different value from the top it touches.
  - Check: the night sheets, moonlight only, show three readable value groups: hair, skin, clothes.
- Nothing in the art is self-lit, except a lantern's flame or a glowing eye, which go on their own layer.

## 10. Files

- The generator is `player2x.py`, the "math" method (tools/px/METHOD.md, approved for people):
  - shapes are placed by hand;
  - each is lit as a volume, stepped into its ramp and cleaned;
  - face features are hand-typed grids.
- Outputs go to `sample/`:
  - `<set>_sheet.png` and `.json`, with columns idle S, W, N, E and walk W 0-3;
  - `frames/*.png`, one per frame;
  - `grids/*.pxg`, the same frames as grid.py text grids.
- Sheets for the owner: `sample/compare_day_*.png`, `compare_night_*.png` and `bases_*.png`, made by `sheets2x.py`.
- The game's 2x sheets go in `spr/hd/<name>.png`, each exactly twice its 1x sheet. `hd_index.py` checks them (owned by
  the engine work).

## 10b. Notes after the lock (round 2b critic, 6.5/10, Dec 5)

The standard is locked. These fixes from the last critic run are part of it:

- **Male head from the front:** the skull is at most 24-25 px wide, clearly narrower than the 32 px shoulders. The jaw
  tapers to a 10 px chin, and 2-3 px of shaded neck show under it.
- **Stubble is a beard option** (its own layer), never part of the base body. When drawn, it is a 2 px band along the
  jaw. Side on, it must not merge with the cheek shadow into one patch, which reads as a muzzle or bruise.
- **Cloth has form:** a tee or jeans needs folds and seams (a waistband crease, a pull from the shoulders, a crease at the
  knee), not one tone plus a side shade.
- **Adult arms reach mid-thigh.** In the game the hands hang at twice today's hand points (row about 100), so tools and
  the 1x layers still meet them. Arms hang close to the body; they are not sticks held away from it.
- **Night, from behind too:** hair and the top it touches stay two value steps apart in the back view (the bob and the
  plaid merged there in round 2b).
- **Cleavage line:** 1 px in the skin's mid step, about 4 px long, with no fork. A dark mark that splits reads as a "Y"
  at 3x.
- **Game sheets are posed from today's sheets** (`pose1x.py`): the 1x base paints its joints in their own slots (hand,
  wrist, knee, shin, ankle), so every 2x frame takes its pose from the 1x frame.
  - At body level, hands and feet land on twice the 1x points.
  - A hand at or above the 1x chin is mapped into the adult head's space.
  - Sitting drops the adult hips to today's seat.
  - A crouch leans the torso over the hips.

## 11. Critic checklist (score each 0-2, total out of 20, then the 0-10 overall)

1. Detail: reads as twice today's density without noise; texture only where a material is read.
2. Model shape and age: adult proportions (the head about 1/3 of the height), today's on-screen height and silhouette
   width; every figure reads as an adult in a cold read.
3. Palette: 6-step hue-shifted ramps, full value range, dark autumn mood, at most 40 colours.
4. Outline: near-black warm, selective on hair and cloth only; inner contours only at overlaps; no doll-joint lines, no
   ringed ears.
5. Light: one light from the top left in every facing (E is not a flipped W); clean form shadows; a face not split in half.
6. Anti-flicker: no lone pixels on skin; the head and hair locked across the walk; patterns locked to the torso.
7. Accessories: every item drawn and turned correctly in S, W, N and E (the hawk leads the facing).
8. Animation: walk contact and passing poses read; arms swing against the legs; 2 px bob; feet never stack.
9. Night: reads under moonlight (hair, skin and clothes stay three apart; clothes never vanish into skin); warm and
   correct under a lamp.
10. Identity and taste: our own characters and designs, not a copy of any game; adults drawn realistically and clothed;
    the likeness rule kept.
