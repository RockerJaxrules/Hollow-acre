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
- **Children and teenagers have no table yet.** Finn, Tobias and Ruth (9), Everett and Bram (12), Vera (16) and Wes
  (17) are never drawn from the adults' columns. Measure the reference's children, or the children's own walking
  figures, before the first of them is sketched. They are fully covered, always, and dressed as children of their age.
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
Cloth lies on the body's surface and turns with it. Light comes from the upper left. Each lock is split into ribbons
by its flow lines; each ribbon has a lit side, a mid tone, a shade side and one narrow band of light on a typed crest.
A form in front throws its shape down and right on what is behind it (chin on neck, hair on forehead and shoulder, arm
on cloth). The line is one pixel: dark brown outside, a darker tone of the form's own material inside, lighter on skin
where the light falls. Black cloth gets its form from folds and a cold rim on the lit side, never from an oval shine.

## 4. The typed pixels (rows of `'y x0 letters'` over the lit forms)

Type the face by hand: glasses (a two-pixel top bar at most, one pixel elsewhere, never across an iris), each eye (the
upper lid cuts the iris, the lash heaviest at the outer corner, one light), brows with a row of skin above the frame,
a nose one can find (a light on the tip, a small shadow under it), the mouth on the face's own axis. A tilted head
climbs: one pixel in seven at 8 degrees. Then the darks inside the forms: under the chin, armpits, where hair lies on
skin, the elbow's crease. Then step the long edges and take out loose single pixels.

## 5. The six faces

`neutral`, `warm`, `laughing`, `worried`, `cold`, `afraid` (the moods the script's lines ask for). Neutral first; the
other five only after the neutral bust has passed its critics. Only the typed face rows change. Pose, hair and clothes
stay, unless a mood moves a hand: then the whole arm moves with it.

## 6. Clothes

Clothes are a layer of their own: face, hair and pose stay, and a portrait wears what that person's walking figure
wears in the scene (mourning at the funeral). Not built yet: Caitlyn's mourning dress is the first.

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
