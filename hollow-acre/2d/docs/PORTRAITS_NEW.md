# The new talk-box portraits: the way, on one page

A portrait is a bust of 128 x 200 px that stands on the talk box, unframed, at the box's outer edge. It is the same
person as their newest walking figure. It is drawn in four stages, each shown to the coordinator before the next:
**measures, sketch, lit forms, typed pixels.** Then the six faces, then the critics. The reference game's busts are for
study and measuring only: never traced, copied, committed or shipped. Every outline, ramp and pixel is ours.

Tools (`tools/art2x/reset/`): `bust_sketch.py` (curves), `bust_lit.py` (volumes and light), one file a person
(`bust_mae4.py` Caitlyn, `bust_hale.py` Hale: copy the nearer one). Compare first with the person's newest sprite.

## 1. The measures (px in the 128 x 200 cell; measured on ruler zooms of the reference, six of each)

| | women | men | old man (Hale) |
|---|---|---|---|
| face width at the eyes, skin only | 35 to 36 | 33 to 36.5 | 36 |
| larger eye, width x height with lash | 11 to 15 x 7 to 9 | 8 to 12 x 4 to 6 | 11 x 5, lids low |
| far eye, width | 8 to 11 | 5.5 to 8.5 | 8 |
| iris width | 6 to 7 | 5 to 6 | 5.5 |
| chin to crown of the hair | 56 to 75 (mean 64) | 62 to 75 (mean 68) | 72 under his hat |
| mouth width | 10 to 14 | 12 to 14 | 14, thin lips |
| neck width; neck seen in front | 13 to 14; 5 to 8 | 14 to 21; mostly in a collar | 19 in a 28 px collar |
| shoulders, deltoid to deltoid | 70 to 82 (mean 75) | about 96 to 100 | 89 |
| shoulders with upper arms or sleeves | 95 to 100 | 105 to 121 | 100 |
| upper arm; wrist | 16 to 18; 8 to 9 | sleeve 22 to 25 | sleeve 23 |

- Brow to nose tip and nose tip to chin are about equal. A woman has 7 to 8 px of chin under her mouth.
- **Children and teenagers have a table of their own**, read off their finished drawings; never the adults' columns:

| | nine and ten | twelve | sixteen, girl | seventeen, boy |
|---|---|---|---|---|
| chin to the top of the hair | 61 to 68 | 67 | 63 | 71 |
| face width at the eyes, skin only | 37 to 39 | 35 | 34 | 35 |
| eye row above the chin (a grown man 32 to 34) | 21 to 23 | 25 | 25 | 28 |
| nearer eye, width x height | 11 x 8 | 11 x 7 | 11 x 7 | 11 x 6 |
| nose, bridge to base (a grown man 20) | 4.5 to 6.5 | 9 | 8.5 | 15 |
| mouth above the chin | 7 to 8 | 9 | 9 | 9 |
| neck width | 12 to 12.5 | 16 | 13, in a roll collar | 18 |
| shoulders, deltoid to deltoid | 54 to 58 | 64 | 62 | 81 |
| sleeve, upper arm | 14 to 16 | 16 | 15 | 19 |
| top of the hair in the cell, y | 44 to 56 | 36 | 33 | 15 |

- Nine: round cheeks, the widest place low, a button nose. Twelve: the widest place at the eyes, a nose with a bridge. Seventeen: a jaw,
  a grown nose, narrow shoulders still. The head sits on a neck that is seen. They are fully covered, always, and dressed as children of
  their age. What they share is in `bust_kids.py`: the heads, the moods (the head tilts and one shoulder moves with each) and which
  sets each has. Ruth has two: her ribbon is in once Agnes has tied it (`ruth_bow` in chapter 12; `port3Bow` in `src/cut3.js`).
- Old people: the adult column of their sex, with the shoulders at its slim end and sloping, a looser neck, lower lids.
- Young adult women: natural figure, everyday clothes, an open or low neckline, nothing enlarged, nothing sexual.

## 2. The sketch (curves, flat shapes, at 4x; beside two reference busts at one scale)

Type the head once in its own coordinates and place it with a tilt (5 to 15 degrees); type the body in the cell.
Size the head **against the shoulders from the table, never by eye**, and print your numbers beside the table's.
Hair is six to nine big locks, each ending in its own curved point, each with a typed flow line; the fringes are the
crown (no cap, no notch). People use their own limbs: an arm that holds something runs from shoulder to elbow to
wrist. A hand may be cut by the frame only below the wrist. A thing nobody holds is the first thing the owner sees.

## 3. The lit forms (`bust_lit.py`; hard-edged steps on your own ramps of five to seven colours)

Every shape is a volume: blown up like a cushion from its own outline (a limb becomes a cylinder, a lock a ribbon with
a belly), with typed bumps (a breast under cloth, a cheekbone, the ball of a nose, a fold, a hollow when negative).
Cloth lies on the body's surface and turns with it. Light comes from the upper left. A form in front throws its shape down and right on what is behind it (chin on neck, hair on forehead and shoulder, arm
on cloth). The line is one pixel: dark brown outside, a darker tone of the form's own material inside, lighter on skin
where the light falls. Black cloth gets its form from folds and a cold rim on the lit side, never from an oval shine.

**HAIR IS LOCKS, NOT STRIPES.** Five to seven big locks in all on a side at most (Caitlyn: four a side). Each lock is
ONE form with four values across it: a light side toward the light, a middle, a dark side, a dark edge. Between two
locks lies a gap in the hair's deepest tone; the hair behind the neck is in the two deepest. Two locks curve outward
at the shoulder and one crosses another; the silhouette has two or three breaks and no straight side; the crown is a
round dome. A dozen ribbons side by side, each with its own three tones, read as twenty thin stripes of one value.
The rule makes no lights on hair: every light is typed, long and tapered along its own strand, and across the crown
they make one broken band, brightest at the upper left. Dyed ends fade in over the last 14 px, straight across each
lock, in the walking figure's own colours, on both sides.

**THE VALUE STEPS** (dark to light; what each step is for):

| | deepest | dark | half shade | THE TONE | light | shine |
|---|---|---|---|---|---|---|
| skin | under the jaw, under hair at the neck, inside the arms, the inner line | the shade side | where a form turns | most of it | lit planes | tip of the nose, a shoulder |
| hair | gaps between locks, behind the neck | a lock's dark edge | its dark side | its middle | its light side | typed lights only |
| dark cloth | the far edge, deep folds | the far side, under the bust, a fold's dark side | | the cloth | a fold's lit side | a cold rim (black coats) |

A bust whose skin never reaches its deepest step, or whose hair sits in two neighbouring steps, looks soft beside
the reference. Check each material's steps are all used before you show it.

## 4. The typed pixels (rows of `'y x0 letters'` over the lit forms)

Type the face by hand: glasses (a two-pixel top bar at most, one pixel elsewhere, never across an iris), each eye (the
upper lid cuts the iris, the lash heaviest at the outer corner, one light), brows with a row of skin above the frame,
a nose one can find (a light on the tip, a small shadow under it), the mouth on the face's own axis. A tilted head
climbs: one pixel in seven at 8 degrees. Then the darks inside the forms: under the chin, armpits, where hair lies on
skin, the elbow's crease. **Then type outside the face too, at 1x:** the hair's lights, the clothes below the neckline
(the base tone first, then one shadow under a bust, the far side, three or four real folds with a lit and a dark side,
a clean edge), elbows and knuckles, and list the stair runs of the outline where skin meets the ground (each one or
two rows, growing and shrinking evenly). The critics see at once what a rule made and what a hand made: the lit forms
are an underdrawing, and no rule runs over the picture after the hand.

## 5. The six faces

`neutral`, `warm`, `laughing`, `worried`, `cold`, `afraid` (the moods the script's lines ask for). Neutral first; the
other five only after the neutral bust has passed its critics. Only the typed face rows change. Pose, hair and clothes
stay, unless a mood moves a hand: then the whole arm moves with it.

## 6. Clothes

Clothes are a layer of their own: face, hair and pose stay, and a portrait wears what that person's walking figure
wears in the scene (mourning at the funeral). `bust_mae4.build(wear='mourning')` is the pattern: the cloth form's
outline and material change, a sleeve is painted over each arm down to the wrist, and the typed folds are poked again
in the new cloth's own tones.

## 7. The checks, before anything is shown

- Print the measures beside the table. Open your own picture at 1x and 3x and ask what the owner would see at once.
- Put it beside two reference busts at one scale, beside the person's walking figure, and in the talk box on a frame
  of the game, by day and at night.
- The critic's folder is read cold: no labels, no names, today's portrait among the pieces unnamed. Pass mark: within
  half a point of the best hidden reference bust, with both critics.
- Rebuild from a clean export of HEAD plus only your own files; the tools' own `check` commands must come out clean.

## 8. The mistakes we have made

| what went wrong | what it looked like | the rule now |
|---|---|---|
| the head sized by eye | a doll: a face of 53 px on shoulders of 98 | stage 1, the table |
| counting hair at the cheeks as face | a table that said 38 to 40 | measure skin only, on a ruler zoom |
| flat shapes with one shade each | a paper cut-out beside theirs | stage 3 before any pixel |
| pixels typed before the drawing was right | "ugly and deformed" | the sketch is approved first |
| strand lines in the hair | wires; loose single hairs read as feelers | big locks, no strand lines |
| a whole iris under the lid | a stare | the lid cuts the iris |
| lenses down to the nose tip | no nose | the lower rim ends above the tip |
| a head too small on a man's coat | Hale's face lost on 113 px shoulders | measure beside two of theirs |
| the sprite not looked at first | a top hat with a red band: a ringmaster | the newest sprite before the sketch |
| an oval light on black cloth | plastic | folds and a rim |
| age drawn as bumps | blotches | few soft planes, then typed lines |
| a book with no hand | nobody holds it | own limbs, the hand shown |
| the everyday top at a funeral | wrong for the scene | clothes are a layer |
| a dozen hair ribbons with a band of light each | twenty thin stripes, square lights | locks, typed lights |
| trusting the rule's result | "what the rule made, not what the hand made" (craft 5.5 against 8) | type outside the face too |
| a skin ramp that stopped at mid brown | soft, no darks | the deepest step, and use it |
