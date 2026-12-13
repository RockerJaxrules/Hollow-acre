# Hollow Acre art standard 2x

This is the bar for the whole art rebuild. The owner asked for "better pixel art, more detailed" at the level of Sun
Haven, keeping "a similar character model shape". Every sprite we redraw is drawn by us, in our own dark autumn horror
style. The first sample is the player (`sample/`, made by `player2x.py`).

**Scope (owner, Dec 4):** "rebuild everything... animations to match Sun Haven, better icons, all of it, still with our
run-down style that works with our game. Maybe animations can stay the same... you should probably keep them the same."

- The rebuild covers every sprite, tile, icon and UI piece, at this standard and in our run-down style.
- **Animations are redesigned** (owner, Dec 5; section 8), with the reference's quality of motion in our own cycles.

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
  - **Measured from the reference library** (owner, Dec 13: "using sun haven for reference for evrything"). The
    library is kept in the coordinator's scratchpad at `references/sunhaven_full/` (INDEX.md), for study only: never
    traced, copied, committed or shipped. If the container is lost, rebuild it from the wiki with the scripts in
    `references/_dl_scripts/`.
    - Outline: dark warm brown (about #2e1a01), never black.
    - Palette size: about 15 colours per item icon, about 31 per NPC sprite, about 55 per chat bust.
    - NPC sprites: a 40x52 canvas with a figure about 48 px tall. Walk cycles are 4 directions x 5 frames.
    - Chat busts: about 165x214 native (136-245 wide, 193-273 tall). Half figures cut at the hip, turned three-quarter,
      each in a pose with the hands showing, and no frame.
      - 6 expressions: default, annoyed, blushing, laughing, sad, smirk. Only the face changes; the pose stays fixed.
      - The game has no child busts.
    - Item icons are 24x24, crop stages about 22x24, furniture about 43x46.
    - Every piece is drawn beside real Sun Haven pictures of the same kind. Every critic folder holds `sh_ref.png`, and
      the critic also asks "does it belong beside these?".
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

## 0b. RESET: Sun Haven's own resolution (owner, Dec 13; this replaces the 2x standard below)

The owner: "ours don't seem to be the same resolution and keep the pixel aspect of Sun Haven reset all art again from
scratch with the reference rule so we can try to get it right".

- **All art is drawn at Sun Haven's pixel density.** One art pixel is one game unit, which is today's 1x. This is not
  the 2x below. Sun Haven's NPCs stand about 48 px tall on a 40x52 canvas; today's player is 45 px tall in a 48x64
  frame; the tile is 32 px. Our world sprites match Sun Haven's pixel size, and chat busts stay about Sun Haven's
  native size (about 165x214; ours 176x224).
- **Comparisons are 1:1.** Sun Haven pieces sit beside ours at the same zoom, with no x2.
- **The sheet formats are today's 1x formats:** frames, clips and frame counts. The old 1x path is what the game ships,
  so new art swaps into it behind a flag. No new 2x engine path.
- **The 2x work** (the player sheet v2 at 96x128, the 2x hair, clothes, tools and kits) stays in history only. Nothing
  more is drawn at 2x. What carries over is its LESSONS: one form lit once, a cream band, violet tucks, big clumps,
  rope locs from the parting, 2 px weight where Sun Haven has it, one accent and one flaw, nothing mirrored.
- **Still in force:**
  - the reference rule: a piece passes within half a point of the hidden Sun Haven comparison of the same kind, and
    never more than that (owner: "It can be off my sun have by .5 but no more");
  - the style 2 proportions the owner approved (chibi-leaning; adults read adult; children read as children);
  - the likeness, child and gore rules;
  - the dark-autumn mood.
- **The restart begins with a sample at this resolution,** which the owner sees before any rollout.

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

### 2b. Style 2: chibi-leaning, toward Sun Haven's feel (owner, Dec 5)

The character style moves toward Sun Haven's: smaller, cuter, chibi-leaning proportions with a bigger head, bold dark outlines,
saturated colour, crisp shine and big expressive eyes, in our own designs (never their sprites or characters). The sample is
`style2x.py`; the 2x pipeline, frame sizes and anchors stay as in section 1. Measured on Sun Haven's world sprites (scratchpad
only, never in the repo): figures 41-54 px tall at their density, the head with hair about 55-65% of the height, one near-black
warm-brown outline round everything, 27-46 colours, eyes about 3 px by 3-4 with a dark lash line and a white glint, broad light
bands on the hair.

1. **Chibi is a style, not an age (owner ruling, Dec 5).** The look is STYLE 2 ROUND 1 (`judge/style2_r1/`): the round head,
   full cheeks, big round eyes, the fringe, and its body shape and proportions.
   - Shown round 1 and the "older" round 2, the owner said: "This is ugly, this was the good one", and then: "They look like
     young adults. You're mistaking size for child, and the cute design, because it's a pixel game; it's meant to look like that."
   - Adult characters (the player, adult townsfolk) are drawn in round 1's proportions. Do not narrow, lengthen or point the
     face, lower the lids, or reshape the body to look older. Polish within the shape instead.
   - CHILDREN are designed as children on purpose (shorter than the adults, child clothes and roles), and NEVER get any bust,
     cleavage, low-cut or revealing clothing. Nothing tied to children ever gets gore.
2. **The critic does not judge age from head size, roundness or cuteness.** Those are the style. The critic checks instead that
   world sprites stay within item 3 (modest on everyone), that every child design follows item 1, and the usual craft points.
3. **World sprites:** women can have a modest bust shape and a subtle neckline on low-cut tops, as Sun Haven's sprites do. The
   large natural bust with clear cleavage lives in the CHAT PORTRAITS, which are adult-proportioned (as Sun Haven's are).
4. **Short skirts and shorts:** ordinary mini lengths. Nothing that shows underwear.
5. **Caitlyn and Everett** keep their photo likeness and true proportions (the likeness rule below).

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
- **Per-clip shape (owner ruling, P1f b3 r2).** A raised arm pushes the hair on its side back, so a length may hang
  differently per clip, never within one. Pigtails and braids hang BOTH in front of the shoulders wherever the tools leave
  room; only in the clips and facings where a right-hand tool raised on that side needs it (measured, b3 r3: never the can
  hanging low) does the right one hang behind the shoulder, and its root still shows front on (the pigtail's tied knob, a
  lit bump of 2-3 px at 1x; the braid's tied start). The change falls on a clip's first frame, where the whole pose
  changes; within a clip the hair is one block (drift 0 px). Every shape keeps the style's one length and its sides in every
  facing (PIPELINE 10.6b: `hairs2.VARIANT`).

## 8. Animation: redesigned (owner, Dec 5: "redo animations, use Sun Haven animations and tools as references as well")

This replaces the Dec 4 rule that animations keep today's motion. Every clip (walk, run, idle, every tool swing, hurt, sit and
the rest) is redesigned in our own cycles, with the quality of the reference: a clear bounce, squash on contact and stretch on
the rise, anticipation before a swing, a fast strike, a held impact and follow-through. The reference is studied, never copied
(no frame, pose or tool of theirs is traced or reused). The tools are redrawn in the new people style, chunky and readable, using
the reference's tool designs only as a guide to size and shape language.

Measured on the reference (scratchpad only): its walk previews are a standing frame plus a 4-frame cycle, the body rising and
dropping 1 px at its density (2 px at ours) on alternate frames; its idles are 6-9 slow frames (150-370 ms) with a 1-2 px breath.

**Physics and joints, for every animation (owner, r4c: "Make sure to use physics and logic with joints so it looks right
when making all animations").** Every clip, now and in the rollout, is posed on a skeleton and moves like a body:

1. *One rig per body, fixed bones.* Shoulder, elbow, wrist and hand; hip, knee, ankle and foot; neck and the head's pivot.
   Each bone keeps its length in every frame, within 1 px, and changes only by foreshortening (turned toward or away from the
   viewer it may look shorter, never longer). A hand that can't reach its grip is a pose to change, never a bone to stretch.
   Side on the arms are 10.4, 9.0 and 2.6 px (upper arm, forearm, hand) at 2x, so a hand reaches at most 22 px from its
   shoulder; the legs 9.4 and 9.0. Front and back the rest pose's lengths hold, and a swing toward or away from the viewer may
   only shorten them. *Two hands on one tool hold it at the body's middle* (owner, r4d: "arms are coming from both sides ... how
   is it being held with both arms"): side on, each arm reaches in from its own shoulder, which sits a collarbone's length from
   the middle (11-14 px at 2x), so each arm spans that depth and a hand reaches only about 17-19 px from its shoulder in the
   picture. The shoulders may come forward (the collarbones swing forward, up to about a quarter turn) or back, each on its own:
   with the hands apart on a haft, the lower hand's shoulder sits back to match.
2. *Joint limits.* Knees bend only backward and elbows only forward, never past straight. Knee and elbow 0-150 degrees,
   the hip -30 (behind) to 120 (forward) from the body's line (the rig allows 150 for a chest folded over a raised knee, as in
   the half-kneel: its torso is one straight bone, so its hip angle also carries the lower back's curl), the shoulder up to about 180 forward (an arm raised up and back
   behind the head is turned out to the side, so it is drawn a little foreshortened, both bones by the same depth), the head
   and neck within 30 degrees of the chest bowed and 45 lifted back (P1c move3: bent over, the face lifts toward the hands) (the body may also bend at the hips, the head going with it), the shoulders raised
   2 px at most. The wrist stays in line with the grip. At a tool's hit both elbows open to 140 degrees or more (near straight,
   r4d critic): a chop lands with the arms extended, the hands pushed down and forward, the haft carrying on from their line.
3. *Contacts.* A hand on a tool stays on its grip, and two hands keep the same spacing on the haft. A planted foot does not
   move against the ground (side on in the in-place view it moves back 4.6 px a frame with the ground; front and back a fifth
   of that, up the screen in S); a tool swing's feet stay on their spots.
4. *Balance.* On a held frame or a hit (an idle, a wind-up, an impact, a reach's touch, a seat) the centre of mass is over
   what holds it up: the feet, a kneeling knee, a seat (P1c move2: a reach bent over from standing stopped 3 px short of the
   ground and would have tipped; it is a half-kneel now). A lean is balanced by
   the hips and the tool; a heavy action loads first (the knees give, the body draws back) before it goes.
5. *Motion.* Joints travel in arcs; anticipation before a big move; follow-through and overlap (after a hit the body sinks
   1 px more over the next frame and stops, and the hair and loose cloth settle a frame after it: the hair drawn 1 px forward and
   down and the shirt's hem 1 px lower on the hit and that frame, back on the next; on the fast strike the hair trails 1 px up and
   back); a move bigger than about an arm's reach (24 px at 2x) between two
   frames gets an in-between, or where no pose can sit between (a chibi's arms can't carry a tool over its big head) lands on
   a frame drawn with a smear of the move's arc; the tool's path makes physical sense (below).

`python3 style2x.py check` tests this from the rig on every frame of every clip and prints PASS or FAIL per clip: bones
(rest lengths from the idle, foreshortening allowed where the limb turns in depth; where the joints' depths are known, as for
a two-handed grip, the true length with the depth, the collarbone included), joint limits and bend direction (side on, in the
picture's plane, with the true bend where the depth is known; front and back the knees and elbows must stay on their limb's
line), both elbows at 140 degrees or more on a hit frame, grips, planted feet locked frame to frame, the centre of mass inside
the planted shoes on held frames, and no joint moving more than 24 px between frames unless onto a smear frame. `judge_style2.py` draws the rig over every walk and axe frame (`skeleton_4x.png`).

**Tool swings: raised in front, down the front (owner, r4c: "make it realistic, you wouldn't do a whole 360 with the axe";
r4d: "why is the axe only on one side instead of going over the head").** Every two-handed swing (axe, pick, hoe, and the rest
when they come) is one arc there and back, and the tool is RAISED IN FRONT (the owner's choice): from the ready pose the arms
lift it up the FRONT of the body, both hands coming up in front of the chin and clear of the face by 2 px or more (the near arm
in front and outlined, the far arm behind but joining the haft; the knees give a little as it loads), to the wind-up, held and
LOADED (r4e critic: upright with straight knees and the head at the brow read as holding up a torch): the body leant back 2-3 px
from the hips, the torso stretched up and the shoulders raised as far as the rig allows, the haft upright (or a few degrees back,
never crossing the head) with the tool's head up at the crown, the grip hand above the chin, the knees extended; then the HANDS
lead down (3-4 px forward and down while the haft stays near upright, so the head lags), the tool tips forward and comes back
DOWN the same arc onto the target, to the hit (arms near straight, bent at the hips), the settle and the recover. Two-handed tools are never off to one side or behind the neck: the haft sits at the body's middle
between the hands, so side on it can never cross the head's or hair's silhouette (it would pass through the head). Front and
back (S, N, when the rollout gets there) the haft rises up the body's centre line over the head, both arms alike. Its angle only
rises from ready to wind-up and only falls from wind-up to impact; it never drops below the hips behind the body and never goes
round the body. The fast strike is drawn with a smear. **Smears, for every tool: pale fading tones, never the tool's own
colour or a hard edge** (r4e critic: a hard crescent in the steel's colour read as an object, a sickle blade standing up off the
axe head). The smear is the ground the tool swept since the frame before, so it trails BEHIND the head along its real path (with
the haft level after a fall it sweeps from above down to the head and the haft): a soft fan, the head's sweep a band as wide as
the head, the haft's a fainter wash inside it, translucent pale desaturated steps fading out toward the frame before, the outer
ring a step fainter, behind the figure only; it is the loudest frame and never reads as a halo round the head. The lift needs
none (it is reachable in front). At the hit the blade lands on the MIDDLE of the target's top and SINKS: the sprite leaves out
the 2-3 px of blade under the top's middle line (the target drawn under it shows through, as the hammer's nail sinks), with a
dark slit where it goes in; 4-6 wood chips, each a whole 2 px square in the target's light and dark browns (never 1 px yellow
specks, which read as sparks, never white), fly up and away from the cut, further out on the next frame with the low ones
falling, gone on the one after. `style2x.py check` measures the haft's angle
per frame: the turns each way over the loop are at most about 200 degrees, no two frames differ by more than 110 degrees unless
the second is a smear frame (the in-between), and the head stays above the hips behind the body; on every frame the tool
(haft and head, drawn in front or behind) never overlaps the head or hair and its grip and head are never behind the neck,
and the hands keep 2 px of background from the face and hair. Its strike check (r4e) tests the held wind-up is loaded (the
tool's head within 4 px of the crown, the grip hand 2+ px above the chin, the other no lower), the next frame leads with the
hands (3+ px down, 2+ forward, the haft within 10 degrees of upright), the smear is soft (pale, desaturated, translucent, never
the tool's colours, the brightest step never on its rim), the hit sinks (the blade as it shows centred within 2 px of the
target's middle, its edge 2-3.5 px under the top) and 4-6 whole 2 px chips fly. `axe_path_3x.png` traces the head's path.

**Front and back (P1b, the axe; owner: "every clip is drawn in S W N E").** These are the side view's swing turned to the
camera.
- **The geometry.** Each joint keeps its place in the swing plane and its depth across the body, and the bones the side
  view's rig checks are the same ones. Depth shows as height:
  - up to the grip, at a fifth (`FRONT_K`);
  - along the haft beyond the grip, at the tool's full scale, so a haft reaching toward the camera reads long, as it would on
    the ground;
  - across the head's breadth and thickness, at the body's fifth, so a blade pointing at the camera foreshortens.
  The head is turned 40 degrees about the haft, its bit flared, and drawn with its thickness, so edge on it fans out to one
  side with a bright edge (at 26 degrees it read as a knife). The haft stays on the centre line, within 1 px.
- **The body shows the swing in every facing (P1 b2 critic).** One swing turned to every camera is the start. A facing may
  solve a frame again with the same bones and rig check, fitted to its camera. A limit is never only written in the brief:
  it is solved through the body first. Every facing must pass the silhouette check (PIPELINE 10.7): its outline changes
  130+ px from the ready pose to the wind-up and from the wind-up to the hit.
- **Facing S.** The tool is in front of the body and under the hands and arms: the hands are over the haft, and the arms are
  outlined over the torso. Two fists stack 7.5 px apart on the haft (wood between them), each outlined against its forearm,
  on the lower face and under the chin, never steepled at the nose. The elbows swing out as far as the bones allow. The axe
  head keeps one lie through the lift (foreshortened toward the camera, never turned across the face). Its head is
  over the forehead and hair on the wind-up, clear of the eyes, and the hit, bent deep at the hips with the arms straight, lands about 18 px past
  the soles. The strike's smear lies over the face and chest, translucent and tapered (narrow at the crown, as wide as the
  head at the bottom, faintest over the eyes): the one place a smear is not behind the figure.
- **Facing N.** The tool is behind everything. The chibi head is wider than the shoulders, and the hands reach only to the
  face, so the body carries the swing: the shoulders rise 2 px and the body stretches on the lift and wind-up, with the upper
  arms rising beside the neck. The haft leans forward, which from behind shows only as height, so its head stands clear over
  the crown. On the strike the band where its head was fades down to the crown, and the arms' smear sweeps down past the
  head and shoulders. The hit squashes, the head and shoulders dropping 3 px with the back softly rounded, and the chips fly
  up past the head. On the ready pose, the upper arms show
  over the back's edges, going round to the front.
- **Every facing its own key pose (P1c move2 critic, 5.5/10: "never project the side pose").** For every clip and tool from
  here on, S, W, N and E are each designed as a key pose for what that camera must read, then solved on the same bones and
  rig check. The side pose turned to the camera is only a start, and it fails where the move runs toward or away from the
  lens: from behind, a reach or a cower turned from the side showed a figure standing still. Design each facing first:
  - *Facing S:* the face must read, so the hands stay clear of the eyes and mouth (a fist under the chin, not over the mouth).
    Hands meeting in front of the belly read as folded arms; keep them apart, or one high and one low.
  - *Facing N:* the back carries the move. The big head hides anything at its height, so arms must show out beside it
    (elbows out to the sides, hands over the ears) or below it. A bend away from us drops the head into the shoulders, hiding
    the neck. Split legs give the back view a shape.
  - *Side on:* the arms keep clear of the face's profile.
  - *Every facing:* one hand beside the head reads as a wave or a salute in any clip (P1c move3). Keep raised hands in front
    of the body, or below the head's height.
  - *Every facing, every clip:* the BODY carries the move, the tool alone never does (P1c onehand2 critic, 5/10: from the
    front and behind the strike's body stood still while the weapon moved). From the front and behind the torso sways
    toward the swing with the hips following the other way, a shoulder rises or drops, the body bends into the hit and the
    face turns toward it; from behind the striking upper arm shows round the back's edge. The body-only silhouette check
    (PIPELINE 10.7) measures it.
  The silhouette check fails a facing whose outline only sinks. Each move's shape-change minimum is in PIPELINE 10.7.
- **The smear's fade, front and back.** The body hides most of the sweep, so the fade runs over the part that shows: from the
  faintest step where the smear starts to the brightest where it goes out of sight.
- **The target** is where the hit's bite lands (PIPELINE 10.3).
- **Side on, in the game's sheets,** the smear runs on past the body's frame into the tool frame's room. The frame is a window
  on the scene: the smear is cut at its border, never ringed there.

**Proposed clips (frames and timing per frame), for the engine's clip tables, tool timing and hit frames.** Today's are in
`main.js` FPS_CLIP (walk 8 frames at 17 fps, run 8 at 18, idle 4 at 3, hurt 6 at 10, spellcast 7 at 8, sit 4 at 2; swings
timed by the tool).

| Clip | Frames | Timing | The motion |
|---|---|---|---|
| walk | 8 | 100 ms (2.5 steps a second; GIF delays are whole centiseconds, so 100 shows exactly where 95 cannot) | contact, down, passing, up, then the mirror with the other leg leading (owner, r4b: "the legs weren't actually doing the full movement"; 4 frames read as feet paddling under the body). The stride comes from the angles, never longer legs: at contact the front leg swings about 28 degrees forward of the hip, heel down and toe up, the back leg about 34 degrees behind on its toe, the feet a leg's length apart; down, the front knee bends to take the weight and the body drops 2 px (1 px at contact); passing, the free knee lifts forward and its foot hangs 4 px off the ground, toe down, ahead of the planted foot, never hidden behind it or stacked on it; up, the planted leg pushes off on its toe and the body rises 1 px over standing. The planted foot moves back with the ground (4.6 px a frame at 2x). The arms swing against the legs from the SHOULDER, about 20 degrees each way (r4d critic: never swung from the elbow with the forearm up level, like carrying a tray), the elbow bent 20-30 degrees on the forward swing and nearly straight on the back one: at contact the forward hand about 12 px ahead of its shoulder and the back one about 6 behind, outlined and lit along their edge where they cross the torso. Side on the pelvis turns toward the forward foot (each hip up to 1.2 px), so at passing the free hip comes forward and its knee clears the planted thigh with every bone its length; the far leg is drawn a little lighter where it crosses in front. The two passing frames match (the limp check: the free foot's lift and lead over the planted foot as they show, and the free knee's lead over its own hip, within 1 px). Front and back (S, N): the side view's stride seen from the front, each foot's ground point a fifth of its depth lower on the screen toward the viewer (S) or higher away (N), holding still in x while the hips sway 1 px over the planted leg and the shoulders and head 1 px the other way, with the same bob; the back foot on its toe; the free foot lifts about 6 px with its knee, which catches the light (from behind, its crease); against the planted foot that shows as 4 px in S, where the free foot is also nearer the viewer, and 8 in N (at least 3, checked); the arms swing 33 degrees each way at the shoulder (wider than side on, as the lift is, because there the swing shows only through depth), the forward elbow bending a fifth of its swing more (more bend lifts the forward hand in S and hides the swing), foreshortened in depth: the hands 5 px apart in height in S and 6 in N (r4d and r4e critics: 3 and 4 px barely showed at game scale), the nearer sleeve and hand lit, the far ones shaded |
| run | 6 | 85 ms | contact, support, flight, then the mirror with the other leg leading. Contact: the foot lands flat under the hips, the body 1 px down. Support: the lowest (3 px down), the knee giving, the free foot tucked up behind under the hips. Flight: the highest, BOTH feet off the ground, the back leg pushed off and pointed, the free knee forward. The upper body is leant 10 degrees from the hips throughout; the planted foot travels 6 px a frame. The arms pump from the shoulder: the forward arm 28-30 degrees with the elbow bent 70-72, the hand just under chest height (level at the chest reads as a jab; higher, a boxer's guard); the back arm swung 64-66 degrees with the elbow opened to a 46 degree bend, so the hand trails 3-5 px behind the buttock (a tighter fold or a smaller swing reads as a hand on the hip); passing at support, 70-80. No hand jumps more than 20 px a frame. Front and back (S, N): the side view's legs and arms seen from the front (each bone's angle projected, its depth showing as height, a fifth), a planted foot on its ground point; the free foot tucked 8-10 px up at support (at least 3, checked) and both soles 5 px off the ground in flight (side on 4; at least 2, checked); the forearm swings in toward the chest's middle as it comes forward (up to 6 px, only past 15 degrees), or the pumping arms read stubby; the back arm keeps its bend in view: the forearm shortened by its depth, the hand 3 px higher than a hanging arm's (S), and the elbow kinked out up to 2.6 px from the side as it swings back past 20 degrees, so it never hangs straight like the idle's. The two flight frames match (the limp check). |
| idle | 4 | 300 ms | a breath: the chest rises 1 px on frames 1-2 and the head follows a frame later (held back 1 px on frame 1); frame 3 is the blink, shown one loop in three (frame 0 otherwise; PIPELINE 10.2). Nothing on a still figure moves more than 1 px, or it reads as bobbing |
| axe, pick (heavy swing) | 8 | 100, 110, 160, 60, 50, 150, 90, 120 ms | raised in front, down the front (the rule above): 0 ready, the tool held out in front, its head low over the target, knees soft, the eyes on it; 1 lift (the load), both hands up in front of the chin and clear of the face, the haft rising, the knees giving 1 px more, the eyes still on the target; 2 wind-up, held and loaded: the body leant back 8 degrees from the hips (the neck about 2.6 px behind the pelvis), the torso stretched up 1 px and the shoulders raised (about 1.7 px, the rig's 2 px shrug limit with the lean), the knees extended, the haft upright (4 degrees back) with the axe head up at the crown, the grip hand above the chin, both hands in front of the face, the head tipped up to the tool; 3 the lead: the hands drop 3 px forward and 5 down while the haft stays upright (the head lags), the body coming forward over the hips; 4 the strike, past level, the arms reaching forward, drawn with the soft fan smear (the axe's sweep since frame 3); 5 impact (held: the hit frame, the 6th): the blade on the middle of the stump's top, its lower 3 px sunk under it with a dark slit, the arms near straight (the elbows 140 degrees or more), the hands pushed down and forward at the waist, the haft carrying on from their line, the body bent 16 degrees at the hips with the hips pushed back 4.5 px and the knees soft, the lower hand's shoulder drawn back, the head tipped to the target, five 2 px wood chips off the cut; 6 settle, the blade still in the wood, the body sinking 1 px more and stopping, the hair and hem still down, the chips further out and the low ones falling; 7 recover, up out of the cut back to ready, the hair and hem settled. The feet stay planted throughout; the tool never behind the neck, never across the head or hair, never an arm through the head. The chibi limit: the two-handed grip in front of the face holds the hands at about the mouth, so the axe head reaches the crown only with the lean back, the stretch and the raised shoulders |
| hoe | 7 | 90, 110, 120, 60, 50, 140, 110 ms | the same shape with a lower arc, raised in front and down the front (the rule above); hit frame 5 |
| watering can | 5 | 120, 160, 160, 160, 120 ms | tilt, pour (three frames with the water), return; water on frames 1-3 |
| rod (cast) | 6 | 100, 140, 120, 70, 160, 140 ms | ready, wind back, held, cast forward (fast), follow-through, settle; the line leaves on frame 3 |
| slash (grab, plant, harvest) | 4 | 90, 110, 110, 90 ms | reach, grab, lift, settle |
| hurt | 4 | 80, 120, 160, 140 ms | flinch (squash), recoil, hold, recover |
| spellcast | 6 | 110 ms | arms rise, hold, release |
| sit | 2 | 500 ms | settle, breathing |

**No arm clipping (owner, Dec 5).** Every arm shows as one connected limb from the shoulder to the hand. In front of the
torso or head it is drawn on top with a dark inner outline all along the overlap, lit a little above the cloth behind it so
a sleeve never melts into its own shirt: one step up overall, and a lit edge one step up just inside the outline on its
top and left (a bare forearm over bare skin, the crop top's midriff, parts by the outline and that edge). Behind, the hidden part is hidden and what shows still runs from where the arm
leaves the body to the hand, outside the silhouette. Never a hand on the chest whose arm is behind the chest (a flat block
of two forearms), never a forearm out of the face or chin, never arms hidden in the head with the hands and tool sprouting
from the skull. A held tool clears the head and hair by 2 px of background at least (3 px from the outline's centre)
and leaves a gap to the shoes. `python3 style2x.py check` tests every axe frame (W and E), every walk frame in all four
facings and the idles, of every sample look (with the rig, limp and swing-path checks above), and exits 1 on a failure: per arm, from the parts' own masks and depths, (1) no part both hides some of the arm and lies under another bit
of it, (2) along the bones from the shoulder the arm may start hidden behind the body or the other arm, then stays shown to
the hand (only the other arm or the tool may cross it) and the shown pixels joined to the hand reach that point, (3) it
never lies against the face or tucks behind the head's edge, (4) at least 90% of its edge over a part behind it is the
outline step; and the tool's clearance from the head, hair and shoes. Any new clip or generator runs it before a sheet is
shown.

The style sample (`style2x.py`) draws the new walk (8 frames at 100 ms in all four facings) and the new axe swing (side, 8
frames at the timings above, the hit on the 6th); the rest are designed when the rollout reaches them. Walking speed: the player moves 3 tiles a
second, 192 px/s at 2x, 19.2 px per 100 ms frame, while the planted foot steps 4.6 px a frame, so at the game's speed the feet
slide about four times their step. That is accepted, as in every 2D farm game: a cadence that matched the speed would be about
9 steps a second, a scurry, so the rate is chosen to look like an easy walk instead. The sample's GIFs show each walk in place
over a ground line that scrolls with the planted foot (it holds the ground), and side on and front on at the game's speed over
still ground (what the player will see). Until the engine's tables change, the game's sheets keep today's frame counts
(`hd_index.py` checks a 2x sheet against its 1x sheet).

**For the rollout: the real axe and every other tool swing (r4e critic, 8/10).** The sample's swing is the base; carry these
into the real clips, which the sample does not yet do:
1. *The tip whips.* On the frame after the wind-up (the sample's axe 3) tip the haft BACK about 8-10 degrees (inside the
   strike check's 10) while the hands drop, so the head trails the hands and whips down after them; the sample tips it 2
   degrees forward, so the head slides down with the hands.
2. *Chips that read on any ground.* The dark bark chips vanish on olive ground: brighten each dark chip's lit pixel a step,
   or draw one or two of them as 2x3 slivers; keep them in the target's browns.
3. *The jolt.* On the hit frame the target (the stump's top, the tree) shakes 1 px, back on the next frame.
4. *A smear, not a beam.* Its outer band is never the palest step: the palest sits inside the head's band, and the outer
   ring steps down from it, so the edge can't read as a beam of light.
5. *Judge E too.* E is lit again, not flipped: every swing's judge sheets show E beside W (the sample's showed W only).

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
8. Animation: the 8-frame walk's contact, down, passing and up read in every facing (a full stride side on; stepping feet,
   lifting knees and a 1 px counter-sway front and back); arms swing against the legs; 2 px bob; feet never stack; no arm
   clipping (every arm one connected limb from the shoulder to the hand, never through the head, face or body, outlined
   where it crosses in front); a body that moves like one (fixed bones, joints within their limits and bending the right
   way, planted feet holding the ground, balanced holds, no limp; arms swung from the shoulder; follow-through on the hair
   and cloth); two-handed tools raised in front and brought down the front, held at the body's middle (never off to one side,
   behind the neck or across the head), loaded at the wind-up (leant back, the tool's head at the crown), led down by the
   hands, landing on the target's middle and sinking into it with the arms near straight and the body bent at the hips, 2 px
   wood chips; smears in pale fading tones, never the tool's colour or a hard edge (`style2x.py check` passes).
9. Night: reads under moonlight (hair, skin and clothes stay three apart; clothes never vanish into skin); warm and
   correct under a lamp.
10. Identity and taste: our own characters and designs, not a copy of any game; adults drawn realistically and clothed;
    the likeness rule kept.

## 12. The world at 2x: production rules (W0 sample, rounds 1-3b, Dec 5-6)

The world track's sample, `judge/world_w0_r3/` (critic 7/10, clearly over TODAY, ground included), drawn by `world/*.py`
(`wk.py` is the kit). Every world sprite is 2x its 1x frame and anchor (PIPELINE 3). Light, palette and outline as in
sections 3-5. `world/w0_check.py` tests the rules below; any new world art runs it.

**12.1 Nothing stamped (owner, Dec 6, verbatim: "All trees should not have a hole in them and look identical, you realize
that, right."). A hard rule.**
- **Every tree is its own composite**, seeded by its world position (`w0.tree_seed`). It is built from parts, never picked
  from a few fixed sprites:
  - its crown's shape, size and clumps;
  - its trunk's height, thickness and lean;
  - how many limbs, and which side the fork goes;
  - its bark marks, roots and moss;
  - a slight hue, saturation and value shift of its ramps (`wk.shifted_ramp`).
- **Never flipped**: a flipped tree is lit from the wrong side.
- **Knotholes are rare.** At most one tree in six of a species, never two within 600 px, never the same spot on the trunk
  twice. The layout deals them out (`w0.trees`); a tree never rolls for one.
- **The same in production for bushes, rocks, crops and grass**: every repeated thing composed or seeded by its position.
- **Checks:**
  - no two trees on one screen look alike: their seeds differ; and any pair whose silhouettes, set on their anchors,
    overlap 90% or more must differ inside (clumps and hue) by 12 or more on average. Cones overlap easily, so pines get
    whole-range height, width and tier count, lopsided or thinned tiers, and now and then a dead top;
  - knotholes: how often, how far apart, and on which spots;
  - no row or grid in where things stand:
    - six-fold order of the neighbours' directions at most .55;
    - a pair-vector lattice peak no higher than random positions in the same bands, plus .5 (a narrow band piles pair
      vectors along it even when random);
    - at most 20% of nearest neighbours at one height.
  - A Poisson disc run to saturation is a packed, near-regular layout: thin it with random acceptance.

**12.2 Ground**
- The ground is quieter than anything that stands on it: close-toned ground palettes, zones only 2-4 lum apart.
- Its life comes from drifts. One world-position drift field drives:
  - short blade strokes, 2-4 px and one tone off the base;
  - grass clumps, as a cluster process (parents with one to four clumps, four shapes, graded big at a drift's core and
    small at its rim). A packed Poisson disc settles into brick rows;
  - dense cores and truly bare stretches.
- The clump check: nearest-neighbour spread at least .35, six-fold order at most .5, lattice peak at most 3.5.
- Lanes and yards sit a value step (15-25 lum) off the grass. Ruts wobble and break; there are a few stones at the edges.
- Edges show height:
  - a lit grass lip over a bank face, and blades poking into the dirt;
  - the pond's clay bank, a broken two-tone waterline, a dark reflection band, and depth in smooth bands.
- Tilled soil is dug in:
  - every ridge has its own wobble and phase, laid in world coordinates so every join holds (checked directly against the
    formula);
  - crests are broken by clods;
  - the watered edge soaks into the dry squares raggedly;
  - the plot's edge wobbles smoothly, never an even sawtooth.
- Every distinct mark is placed by world position. Never red specks (they read as blood). Leaves lie in graded drifts of
  three sizes.

**12.3 Things that stand**
- **Crowns** are clumps lit by the crown's volume:
  - leaf texture only where the light changes step;
  - dark gaps with limbs showing;
  - the deepest step only on the underside;
  - every clump inside the frame.
- **Foliage highlights under the moon**: reds at most 70% value, other foliage at most 75%.
- **Pines** are tiers of drooping needle clumps, each hem darkening the tier below; their height, lean and tier count vary
  widely.
- **Buildings** show neglect in the outline first (a sagging ridge, an uneven eave, a lifted shingle). Each roof has one
  lit block at its upper left. They cast a shadow down and to the right, and carry their story props (the shack's note and
  claw marks).
- **Crops** keep the full value range, with the leaf light steps high so they read by lantern. Sprouts sit on a little
  mound. A ripe pumpkin is at least today's size.

**12.4 Light**
- **Night** follows section 9 and the engine. Things on the glow layer are hidden behind any sprite that stands in front
  (the engine needs the same occlusion):
  - lit windows and the lantern;
  - fireflies: never two within 90 px across and 12 px down of each other, or they read as eyes;
  - the red eyes;
  - the moon on water: a few glint lanes of different lengths, and a broken two-tone waterline.
- **The grass hue** stays cool enough that the lantern's amber never turns it chartreuse.
- **Dusk is a split grade, not one flat multiply** (the flat amber multiply reads as a mustard filter;
  `judge/world_w0_r3b/dusk_flat_vs_split.png`). For the engine:
  - `L = 0.299 r + 0.587 g + 0.114 b`, the unlit frame's luminance (0-1);
  - `t = smoothstep(0.14, 0.56, L)`;
  - `out = c * (SHADE * (1 - t) + LIT * t)`;
  - at the dusk peak (18.1 h), `LIT = (242, 178, 124) / 255` and `SHADE = (132, 116, 172) / 255`;
  - toward day and toward night both blend to the ambient (`AMB`) by the engine's own hour curve.
  - On a canvas, compute it at quarter size like the moon wash: `out = frame x SHADE + (frame x (LIT - SHADE)) x mask`, with
    `mask = t` drawn from a desaturated copy. In WebGL it is three lines of shader.
  - `w0.dusk_split` is the reference.
- **Rain** is darker and cooler (ambient 150, 160, 182), with a grey-blue haze thickening toward the far edge.

**12.5 Buildings (B0, locked Dec 6: farmhouse 7, Agnes 6.5, store 6, church 6, hut 6; every building beats TODAY)**

`judge/buildings_b0_r2/` is the reference, drawn by `world/b0.py` (the house2x craft as a kit). `b0.checks` tests the
rules marked *(checked)*.

- **One view.** Every building is drawn in the same 3/4 view as the world. A deck or porch is a plane seen from above:
  planks lit on their top lips, deep enough to stand on, a beam face below with the plank ends.
- **Story first.** Three or four story props at the door and in the windows say who lives there. Draw each at least
  6-8 art px.
- **Nothing stamped** *(checked)*. Every window, door and roof is composed from parts and seeded. The check compares every
  pair of windows, doors and roofs.
- **Roofs:**
  - They are not flat slabs. Courses run along the eave line you can see (on a front gable, the front rake). Each course
    has a dark line under it. Joints and weathered shingles appear only near the eaves, hips and ridge; the middles stay
    quiet.
  - Visible planes are a full value step apart.
  - One lit block sits at the upper left, at least 8 levels brighter than the rest of the roof *(checked)*.
  - The ridge dips toward its middle, by about 1.5% of its length, and tips a little *(checked: 2 px or more off a
    straight line)*.
- **Siding:**
  - Clapboard is not evenly ruled: butt joints are staggered by seed, and boards differ in tone.
  - Peeled paint comes off along the seams, as runs of grey boards with ragged ends.
  - Brick is quiet in the middle of a wall; its variation gathers at the edges and in a few patches.
- **Eaves** cast a solid shadow on the wall below: three rows in the darkest step, then a step lighter.
- **Cast shadows** fall down and to the right: the silhouette, sheared away from the top-left light *(checked)*.
- **Props:**
  - Every prop drawn onto a building has its own dark outline.
  - Small props get an extra value step (a lit top, a dark underside) so they read at 1x.
  - Shapes must read as what they are:
    - a lamp has its chimney's bulb and neck;
    - a chair has a seat plane and a curved top rail;
    - a swing hangs clear of the rail;
    - wicker is dark, never a waffle cone;
    - peat is loose turves, never a brick pyramid.
- **Signs:** each word is set by hand so its spaces and apostrophes hold. Wear fades letters a step; it never knocks
  pixels out of them.
- **No dither, ever** *(checked: no 3x3 checkerboard inside a material)*. Lace is a pale panel, a scalloped hem and two or
  three pattern blocks.
- **Glass:** stained glass is a few big panes per window (a border, tall panes, a roundel) with leading between them.
- **Walkways:** every building the player can enter has a walkway from the bank or the path. The hut needs one: a raised
  walk on poles from the bank to its deck.
- **Animals on roofs:** crows sit on the rake line, against the sky or the grass, with a one-step cool sheen on the back.
  Each crow has its own pose, size and spacing. Never put one inside a dark roof plane, where it reads as a hole.
- **Smoke** is solid round puffs in three greys, lit on the upper left. The puffs overlap, are lumpy, grow as they rise,
  and follow a curving line. Never a blur.
- **Night:**
  - One light per building *(checked)*: the focal is at least 1.5x every other source (windows, door glass, porch lamps).
  - Lit glass is emissive: it keeps its own colour through the night grade.
  - Only the focal blooms.
  - Halos are soft and stay on the walls and the ground. They never climb onto a roof, and are never cut off hard along an
    eave.
  - There are no spotlight ovals on water. A light on water is a broken reflection or a few glints.
- **Scale:** every door opening is at least the player's height, 88 art px *(checked)*.

**12.6 Crops and plants (C0, locked Dec 6: field 7, stages 7, icons 6.5, soil 7, apple tree 6.5, blight 6.5; beats TODAY on
everything)**

`judge/crops_c0_r2/` (with the crown fix in `crops_c0_r2b/`) is the reference, drawn by `world/c0.py` on the W0 crop kit
(`crops2x`). `c0.checks` tests the rules marked *(checked)*.

- **Every plant is its own** *(checked)*. Each is seeded by its square, with every random number drawn in a fixed order.
  The variation shows in the OUTLINE: leaf count, fan width, leaf lengths, and the fruit's size and place. Any two ripe
  plants of a kind overlap 85% at most in silhouette.
- **No mirrored, evenly spaced leaf pairs** on any stage. Strict alternation reads as a fern or a Christmas tree. Pick each
  leaf's side at random and space the leaves unevenly.
- **Volume:**
  - Every plant gets one bold lit mass (the reference's strength): a leaf cluster or fruit lit as a form, top left.
  - A body in one tone with only a midrib, or thin outlined ribbons, is not enough.
  - A full value range (lum 45 or under to 170 or over on a ripe plant) *(checked)*.
  - Early stages get one step more saturation and size than feels needed, or they vanish at play scale.
- **The ripe stage is a reward** *(checked)*. It must differ from the stage before at 1:1. Corn: ears about 1.5x,
  angled out with the husk parted; a gold tassel; fewer, longer leaves.
- **Fruit:**
  - One highlight per fruit, on its lit side.
  - A bunch is overlapping berries of different sizes with ONE highlight for the cluster, never a grid.
  - Grooves bow with the form, are spaced unevenly, and some stop short.
- **Vines join the leaves to the fruit** (a pumpkin's stem runs into its vine, a vine into its leaves); nothing floats.
- **Trellises:** the crossbar shows as a T at 1:1, its ends clear of the leaves. A fruitless vine on a post must not read as a
  tree on a stick: keep the post bare between leaf clumps.
- **Shadows:** a soft contact shadow under every plant, never a soil dish or a band.
- **Seeds** are sown in a short dibbled slot, with the seeds lying in and beside it. A round hole with a pale seed beside it
  reads as an eye, and seeds clustered on a mound read as beetles.
- **Soil:**
  - W0's tilled soil.
  - Watered is a value step darker *(checked: 10 or more lum apart)*.
  - The watered/dry seam is ragged (the water soaks in unevenly), never a straight soft band.
- **Story variants are generated, never one sprite.** The blight (ch. 11) is built per square from the plant that grew
  there *(checked: its height matches the healthy plant's exactly)*: blackened, every blade swung one way, limp to its own
  depth. No two match *(checked)*.
- **Trees:**
  - Fruit clusters where the light is, on lit and middle clumps, never spread evenly or in the deep step.
  - A crown's lit step must be darker than the moonlit ground's highlights *(checked on the night plate)*. A passing value
    cap is not a working read: if the crown is the palest thing under the moon, it reads as snow.
- **Icons** follow the P1e tool icons:
  - 64 px at 2x, 48+ px on the long side;
  - one dark outline (90%+ of the edge);
  - few flat steps (16 colours or fewer) *(checked)*;
  - each icon keeps its own hue at 1x (ghost corn cold blue-white, never corn yellow);
  - a dark item on a dark slot gets a lit rim strong enough to read at 1x, plus a pale accent (the black cob's white silk).
- **Seed packets:** wear (creases, stains) goes under the crop picture, never through it.
- **Night:** only what is within two paces of the lantern reads *(checked)*, so stage the player among the crops that
  matter.

**12.7 Animals and creatures (A0: round 2 scored 6, every blocker fixed, and it locks once r2b lands; the cow, deer,
rabbit and hens clearly beat TODAY)**

`judge/animals_a0_r2b/` is the reference, drawn by `world/a0.py`. Its `check.txt` tests the rules below.
- **Every moving animal is a rig** (joints, IK legs sized from the standing pose), so every facing and frame is drawn.
  W is never E flipped *(checked)*: a flipped sprite is lit from the wrong side.
- **Front and back views are their own key poses, never the side pose turned to the camera:**
  - Facing S, the head is raised off the chest on its neck. Facing N, the head and ears are at the far end, above the
    back.
  - The legs lift 5+ px in pairs, the knees bending out *(checked: every foot of every S/N walk)*.
  - The body sways and rolls 1-2 px each way *(checked)*.
- **Walks:**
  - Four-legged animals use the lateral sequence. Each foot is planted for about 60% of the cycle, and a foot is always on
    the ground *(checked)*.
  - A bird's head holds still in space, then thrusts forward.
  - A walk's cycle closes *(checked)*.
- **Idles bounce and squash (production note).** An idle breathes: the body rises and settles 1-2 px, and squashes a
  little on the settle. It is never a held frame.
- **Heads side on are bigger and more expressive (production note).** Style 2 leans chibi: give the head the room for a
  face to read at play scale.
- **Shading is massed (METHOD 5):** one lit shape, one small highlight and one shade crescent per volume. Never shade in
  bands by the ellipse's normal: that makes parallel diagonal stripes.
- **A leg is one tapered piece:** a haunch or forearm, through the knee, to a slim cannon and the hoof. No seams at the
  joints.
- **Each kind its own shape:**
  - A cow's face is long, with no nose disc.
  - A breed is its own shape, not a recolour. The Jersey is smaller, finer and hornless, with a dished face, a dark
    muzzle in a soft pale ring and big dark eyes.
  - A hen is a pear with its hackles running up into the head, never a ball on a ball.
  - A folded wing is one mass with fanned tips, never stripes.
- **Faces with character are small marks:**
  - an arched lid reads soft, and a flat brow reads as a scowl;
  - heavy lids for an old dog;
  - pale eye rings for a deer or a rabbit;
  - a cold yellow eye with a stripe for a heron;
  - a bar pupil for a frog.
- **Footing:**
  - Birds sit ON their perch, with their feet on the rail's top row read from its sprite *(checked)*. Each has its own
    pose, height and facing; four alike in a row at one height read as stamped (12.1).
  - Wading birds stand in rings of ripple.
  - Frogs sit on a pad or the bank, never on open water.
  - A leaping fish leads its arc with its head.
- **Birds in flight** are drawn from above, as the camera sees them. At the level frame the wings are broad blades, fully
  spread, with the primaries fingered. Side on, a level wing is edge-on and the bird reads as a torpedo or a bar.
- **Horror creatures keep TODAY's look, in shape AND value** *(checked against today's frame, doubled, on the same ground
  line)*:
  - shape: the face's cuts (the eyes lean the same way), the grin's width, the shoulder line, the silhouette's IoU;
  - hue;
  - value: the Hollow's shroud is near-black indigo with violet only on its lit rim (its lum quartiles within 10 of
    today's); its rind is brown-orange with its highlight under 0.70 in value; the carved cuts are the brightest thing on
    it.
  A shape that matches but is lit brighter is less scary than TODAY.
- **Threat is in the pose.** A horror creature leans in and reaches in its idle (the ghoul's elbows are out, its claws
  spread and flexing at chest height), never limp on hanging arms.
- **Each creature has its own palette.** The ghoul is black, sallow grey and red, never the Hollow's violet.
- **Gore levels.** Where the game has gore levels, draw both. FULL is the creature's locked look; LOW implies it *(checked:
  no bright red at LOW, the wound present at FULL)*. The owner's limits hold at every level: no children, nothing tied to
  children, nothing sexual, no real people, and the Tithe offscreen.
- **Emissive parts at night go on the glow layer (PIPELINE 11).** The Hollow's carved face is never dimmed by the night
  grade. The watcher is never a lamp: its mask shows at about 30% of its day value, its eye holes darker than the night
  *(checked)*.

**12.8 Sky, weather, light and effects (S0, locked Dec 6: hours 6, light 6, backdrop 6, story fog 7 at r2; weather 6,
particles 6.5 at r3)**

`locked/s0/` is the record, drawn by `world/s0.py` (the judge folder is built by `world/s0_pack.py`). Its `check.txt`
tests the rules below.
- **One unlit stage, everything over it.** Every hour, weather and effect is a grade, an overlay, a particle system or a
  glow pass over the unlit frame, as the engine draws it. Effects are DRAWN shapes at 1x, never filters: fog is banks
  with clear gaps, mist a translucent drift, rays shafts, smoke a column.
- **The hours:**
  - dawn and golden hour are split grades with long shadows away from the sun;
  - dusk is 12.4's split grade;
  - night is section 9;
  - 3 a.m. turns the night pass (a sick grey-green moon, the lamps out, the colour drained, the edges sunk).
- **The sky shows only where the camera sees it:** in the water, and past the map's rim as a parallax backdrop (the far
  valley at 1/3 of the ground's speed, the haze at 2/3). Far things lose contrast: furrows not brickwork, banked haze
  not a flat tint, no two far houses alike. In the dark keep a faint silhouette and a few dying lights.
- **Water is ONE material at every hour.**
  - The sky's clouds reflect as long, thin, horizontal bands (3-6 px tall, soft-stepped ends), never round lobes
    *(checked)*.
  - A broken pale waterline and a few glints at every hour, 3 a.m. included *(checked)*.
  - Under a low sun the far half takes the warm horizon and the near half the deep sky.
- **Reflections rise out of the waterline:** faded in at the feet, broken by uneven thin ripples, nudged row by row, the
  silhouette's gaps closed (a flipped hem reads as a crown). The 3 a.m. reflection must read as THE HOLLOW without a
  caption: its claws hang beside the face, and its face burns, the only warm point on the screen.
- **Puddles take the SKY and read lighter than the mud.**
  - The far-half sky band is lighter than the mud, and the puddle's body only one step darker than the mud.
  - A soaked dark-mud rim and rain rings.
  - Flat (wider than tall). Never near-black with a hard rim: that reads as stones.
- **Lightning:** one hard cold frame (lift the lights, keep the darks), a dark frame, a smaller second flash, the fade.
  The bolt shows only in the water and is the LIGHTEST stroke there. The water drops a step to a pale cold blue under
  it, with the storm's bands dark across it, so it never reads as a crack in ice or as snow.
- **Fog** is drawn over the glow layer, so it hides what glows. Its banks have thick cores and clear gaps, and soft
  wisps at the edges (never stepped contours, never squares).
- **Frost is rime and varies by place:** thicker in the shade and on low ground, thin in the open, none under the eaves.
  - Pale crystals on the lit blade tips and ridges, the ground's colour still showing; never one salt-sprinkle over
    everything, never an outline on an edge.
  - A roof's frost is patchy: thick in its shade, thawed round the chimney. Never even zinc, never white rectangles
    (they read as paper patches).
- **Light pools** follow W0's fall curve.
  - A pool never stops at a material edge: the grass and the path under the same lamp share one warm falloff.
  - Lamp light is WARMED (section 9) on grass too: amber-neutral on a part-greyed green, never mint, never chartreuse
    *(checked: hue and saturation)*.
  - Window light spills in the window's own shape, glazing bars and all.
- **Any lift applied to a sprite's mask uses its OPAQUE pixels.** A soft shadow baked into its image never takes moonlight,
  or the shadows invert.
- **Particles are never stamped.** Each one has its own size, speed, phase and path from a seed, and every loop closes
  *(checked)*.
  - Leaves are 5-7 px on screen however they turn, tumbling (spin and turn-over), in varied autumn hues. Never pure
    red at 1x: red specks read as blood.
  - Breath is a soft, cool, pale puff about 3x what you'd guess, in front of the mouth, swelling and fading out softly.
    Never square specks, never a warm stick (a cigarette).
  - Smoke is one translucent column with a lit and a shaded side, the puffs overlapping with uneven gaps. Never opaque
    cotton, never a string of beads.
  - Fireflies follow 12.4's spacing. Embers cool along a colour ramp. Tool chips continue the player sheet's CHIP_SIZE
    and CHIP_RGB in the world.

**12.9 The UI (U0, locked Dec 6: round 2 scored 6.5 and clearly beats TODAY; r2b restored phone parity)**

`locked/u0/` is the record. The UI is real HTML and CSS on the pixel kit (`ui/u0_kit.py`: 9-slice frames, buttons, slots,
icons), the way the game builds its UI. `ui/u0_shots.js` and `ui/u0_check.py` test the rules below from the rendered DOM.
- **Sizes:** desktop 1280x720 and phone 390x844 css px (the phone rendered at DPR 2).
  - Touch targets are 44x44 css px or more on the phone, 32 on the desktop; none overlap *(checked)*.
  - Text is Hollow Pixel at whole-number scales only (20, 30 or 40 px), always on a panel or plate, never straight on the
    world, at 4.5:1 contrast or more *(checked)*.
  - Use only glyphs the font draws *(checked)*.
  - Art at its own size, or exactly half on the phone (1:1 device px) *(checked)*.
  - No text runs out of its button or card, and NO TAG WRAPS: a tag such as ORDER BOOK is one line, or it is shortened.
- **States come from DATA, never set by hand** *(checked)*:
  - a recipe card's dot, and its make buttons, from have/need ("Need 8 boards", greyed, when short);
  - Buy from the price against your coins;
  - counts from the game (the bag: 24 slots and a locked row);
  - the toolbar row from the hotbar;
  - a filtered list from its lit tab.
- **The active tab or option is the LIT button** (light wood, dark text), never the darkest one marked only by amber
  text.
- **Phone parity:** every text and control of a desktop page exists on its phone page, on screen or reachable by scroll
  with a "more below" cue *(checked)*. The cue shows only when a list really runs on *(checked)*.
  - On the phone, a two-panel screen becomes a list that opens a sheet.
  - The phone bag's item card is a BOTTOM SHEET that rises when an item is tapped, never buried two scrolls down.
  - The phone HUD is two slim rows: secondary meters fold into a chip that opens on a tap, and every meter has a 20 px
    icon label.
- **Handmade wood and paper, not a dark web theme:**
  - frames are stained boards with a 2 px lit top edge and a dark bottom, iron brackets with a nail;
  - buttons stand up (lit top, dark 3 px bottom);
  - panel interiors are never flat voids: a subtle board texture and inner shading, low enough to keep text contrast;
  - wear is VISIBLE at 1x and differs per panel (seeded decals: scuffs, cracks, knots, nails, scorches), anchored to the
    edge it sits on;
  - paper has worn, uneven edges, and its stains (cup rings, foxing, blooms) vary per page and stay off the text;
  - big empty areas get useful content or a tighter layout.
- **Icons:** one style (a darkest outline and a lit inner rim on the top and left), warm metal on the warm UI. Meter
  labels are a 20 px set, bold and simple. The locked tool and crop icons at their own 64 px.
- **Maps:** labels are real text at 20 px on plates, never baked small into the image; they never collide or get cut
  by the frame. Every legend entry is marked on the map. A thing outside the view gets an EDGE TAB (its icon, a word, an
  outward arrow), never a mark pinned to the frame.
- **Palette PNGs** are checked against the full-colour render (saturated colours must not shift).

