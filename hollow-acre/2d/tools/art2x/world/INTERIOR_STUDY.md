# How the reference world does interiors and furniture (I0 study)

The owner: "Use Sun Haven interiors for reference for our interiors as well, same with Sun Haven furniture, use it all for
reference."

**Sources.** I studied about 50 reference interiors in the scratchpad (`references/sunhaven/`):
- homes and spouse rooms;
- shops, the café, the inn lobby, the tavern;
- barns, the town hall, the library, the museum;
- the furniture sheets (`img_props_furniture`).

I measured where I could. Nothing is copied, and nothing from the references goes in the repo.

**Scale first.**
- The reference's art is about 24 px to a tile, and a character stands about two tiles tall. A small wooden chair is
  23 x 41 px.
- Ours is 32 game px to a tile (64 art px at 2x), and the style-2 player stands 88 art px: 1.4 tiles.

So sizes in tiles do not carry over as they are. They carry over as fractions of the character's height. The tile figures
below are the reference's; I0's check (`judge/interiors_i0/check.txt`) tests our pieces against the player:

| Piece | Our target, as a fraction of the player's height |
|---|---|
| chair seat | 0.22-0.45 |
| table top | 0.30-0.55 |
| counter | 0.45-0.75 |
| shelves | 1.6-2.3 |
| bed (on screen, foreshortened) | 1.2-2.4 |

## 1. The room: shape, walls and camera

**Room shapes.**

| Room | Floor size in tiles |
|---|---|
| homes | about 10-14 wide x 8-12 deep |
| a spouse or bedroom | about 9 x 8 |
| shops and the café | about 16-30 wide |

Rooms are rarely a plain box:
- an L, or a step in the back wall;
- an alcove for the bed;
- a stair going up;
- a second room through a doorway;
- one curved corner.

**The camera.** It looks down at the same angle as outdoors.
- **The back (north) wall** shows its face: about **2.5-3 tiles tall in a home** and 4 in a café or hall. Windows, shelves,
  paintings, clocks and plants hang on it. Tall furniture stands against its foot and overlaps it.
- **The side walls and the front wall** show only as a **thick dark band** (about 0.4 tile) along the top of the cut. The
  front wall's band has a gap for the door, and a mat or a step marks the doorway.
- **The room floats in black.** Nothing is drawn outside the walls.

**The back wall's read.** From top to bottom:
1. the top band;
2. the wall face, in its own pattern: wallpaper, boards, plaster, panelling;
3. a darker wainscot or skirting for its last 0.3-0.5 tile;
4. a dark contact line where it meets the floor.

The floor is a different value and pattern from the wall (planks, tiles, stone), so the corner reads at once.

## 2. Furniture, against the character

| Piece | Footprint, and height in character heights |
|---|---|
| chair | 1 x 1 tile, seat at knee height (about 0.45), back to the shoulders |
| stool | 0.7 x 0.7 |
| bench | 2-3 x 1 |
| table | 2 x 1.5, or a round one 1.5 across |
| sofa | 3 x 1.3; arms and a back cushion that read at once |
| armchair | 1.3 x 1.3, deep and soft |
| bed | single 1.5 x 2.5, double 2.5 x 3. The head against the back wall, the pillow and blanket the biggest shapes, the blanket folded at the foot |
| counter | 1 tile deep, waist high (about 0.5). The keeper stands behind with head and shoulders over it. The till on top, goods in front |
| shelves and bookcases | 1-2 wide, 2-2.5 tall, 0.6 deep, against the back wall; goods as rows of small colour blocks |
| fireplace or stove | 2-3 wide, with the brightest light in the room |

## 3. Clutter, rugs, light and personality

**Clutter is dense but clustered.**
- Each wall run carries 3-6 things: a shelf, its pots, a painting, a plant.
- Corners get a plant, barrels or a crate.
- Tables carry 2-4 small things: cups, a book, a vase.
- A little floor clutter (papers, books) gathers by desks and chests.

There is about one object per 1.5-2 floor tiles, and lanes about 2 tiles wide stay clear from the door to every piece you
use.

**Rugs anchor groups.** A rug sits under the bed, the seating group or the table, never alone in the middle of the floor.
Rugs are the room's second colour.

**Light.** By day:
- windows are the brightest thing on the back wall;
- a soft warm glow falls on the floor below each window.

At night:
- lamps, candles and the fireplace each throw a warm pool;
- windows go deep blue;
- the corners fall into shade.

Every room has one warm focal light.

**Personality.** Every home has one palette and three or four signature objects that say who lives there:
- a sailor: maps, a globe, a ship's wheel;
- a scholar: books to the ceiling, a desk drowned in papers;
- a vampire: red and black, a portrait, candles.

The bed's blanket, the rug and the curtains carry the palette.

## 4. Sitting, sleeping, counters and shelves

**Seats.**
- Every seat is drawn in four facings.
- A sitting character's hips sit on the seat, its legs bent forward and its feet on the floor.
- Facing away, the chair's back draws over the character's lower back. Facing the camera, the seat's front edge shows under
  the knees.
- A sofa holds two. An armchair's arms rise above the hips.

**Beds.** The sleeper's head lies on the pillow with the blanket up to the shoulders, and the blanket keeps its fold.

**Counters and shop shelves.**
- Counters are L-shaped or long. Goods on them face the customer, and the till is the counter's brightest small thing.
- Shop shelves show goods as repeating rows with small variations (no two shelves alike), with a few price tags and signs.

## 5. Five takeaways

1. **Back wall 2.5-3 tiles tall** (4 in halls) with things hung on it; side and front walls as a thick band; the room in
   black. The wall and floor differ in both value and pattern, and the corner has a dark contact line.
2. **Furniture against the character's height** (the reference's tiles, as fractions of a two-tile character):
   - chair 1x1 with the seat at the knee;
   - table 2x1.5;
   - bed 2.5x3;
   - sofa 3x1.3;
   - counter 1 deep at the waist;
   - shelves 2.5 tall.

   Seats in four facings, so you really sit in them: hips on the seat, the back drawn over you when you face away.
3. **Dense clusters, clear lanes.** About one object per 1.5-2 floor tiles, gathered on wall runs, corners and tabletops,
   with rugs anchoring each group and 2-tile lanes left clear to the door and to everything you use.
4. **One warm focal light per room.** Windows bright by day and pooling light below; lamps, candles and the stove pooling at
   night.
5. **Personality:** one palette and three or four signature objects per home, carried by the bed, rug and curtains. Rooms
   are shaped (alcoves, an L, a stair, a second room), not boxes.

## 6. The same rules for the No. 9 (noted for the train work)

A car is a narrow room: 3-4 tiles deep and long.
- The back wall is a row of windows, with the luggage racks hung above them.
- Seats face each other in pairs; berths are in tiers.
- A clear corridor lane runs its length.
- Each class gets its own palette and signature objects:
  - the third: wooden slats;
  - the sleeper: curtained berths;
  - the dining car: lamps and white cloths;
  - the mail car: sacks and pigeonholes.
- Lamps along the ceiling band pool their light at night.

Sitting and sleeping work as in §4, for every passenger.
