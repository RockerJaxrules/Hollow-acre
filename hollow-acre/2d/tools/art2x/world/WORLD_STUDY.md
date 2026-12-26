# What makes Sun Haven's world feel unique, alive, vast and beautiful (W1 v3 study)

I studied the reference maps and scenes in the scratchpad (`references/sunhaven/`): the island map, about 20 area maps,
single-screen shots, and the ground, tree and building sheets. Nothing was copied, and nothing from them goes in the repo.
These are the principles, each measured where I could, with what we do about each one.

## 1. Every area has one idea you can see in a single screenshot

Each area has one signature form:
- the canyon: stacked rock pillars;
- the town: canals and statues on cobbled squares;
- the orchard: rows of trees under a waterfall;
- the river crossing: stepping stones;
- the wishing well: a glowing pool in a ring of cliffs;
- the elf wood: night trees in blue and violet;
- the sea: plank piers on stilts.

On the home island the season ties every area together. In fall, 40-74% of the saturated pixels in every area are 0-30°
hues. Between two areas of the island, the hue histograms differ by only 0.07-0.23 (0 is the same, 1 is nothing shared).
So on the island, areas differ by their **structures and silhouettes**, not by palette. The other worlds change hue
entirely (0.74-0.98).

**For us:**
- each district gets one signature silhouette;
- each district also gets its own hue key (we can push hue further, because our light is darker);
- the season and the horror tie them together.

## 2. Terrain drama sits at the edges, and the walking space stays in the middle

- **Terraces:** in two or three tiers. Each face is 1-2 tiles of clean stone or earth, lit along its top, with a stair cut
  in. A stair is 3-4 tiles wide, often in the middle of the face.
- **Rock pillars:** stacked 3-6 tiles tall. They overlap the walkway and cast long shadows.
- **Trunks:** giant ones climb out of the frame.
- **Water** sits below the ground behind a visible bank face. Falls drop off a face into a pool with a ring of foam.
- **Crossings:** stepping stones, plank bridges and rope bridges.
- **Frames:** every scene is framed by its highest, darkest things (canopy, cliffs, pillars). The open middle is where you
  walk.

**For us:** real levels with tall faces, caves and ledges, gorges cut by the river, falls, bridges, and paths that climb.

## 3. Vast, but never empty: density, clusters and pull

- **Small detail.** Edge density (the mean light/dark change per pixel at the same viewing scale, a proxy for small detail):

  | Frame | Edge density |
  |---|---|
  | their towns and wilds | 6-9 |
  | their sea and night areas | 2.5-3.3 |
  | our W0 day frame | 3.1 |
  | today's game | 5.4 |

  We need about twice our small detail in the open, gathered into clusters. Flowers grow at the feet of trees, rocks lie in
  families, mushrooms grow in rings, and the ground between them is quiet.
- **Things per screen.** One town screen holds about 30-40 things: four houses, fences, lamps, a plaza, five figures, four
  NPCs. A wild screen holds 15-25. Every screen has at least one thing to do: a chest, a forage patch, a fishing spot, an
  NPC, a puzzle.
- **Size.** The whole home island is on the order of 70-100 screens. Ours today is about 1,400. Theirs feels vast through:
  - height, which shows depth;
  - framing, which hides the edges;
  - a new idea every one or two screens;
  - landmarks at the ends of paths: a waterfall, a statue, a tower, the dragon's mesa;
  - light shafts and haze that put distance into a single screen.

**For us:** keep the world big (at least today's footprint), and make it feel vast:
- a landmark on the skyline from every district;
- a new idea every couple of screens;
- clusters of detail on every screen.

## 4. Set-piece vistas are composed like postcards

Their set pieces:
- the waterfall over the orchard pool;
- the viewing point over the canyon, with light shafts;
- the statue on the town square;
- the dragon's stepped mesa with its stairs;
- the pier at sea.

Each one has:
- one focal object, lit;
- a dark frame in the foreground (crowns, cliffs);
- a path leading in;
- a pool of warm light or a shaft through the trees.

## 5. It is alive

- **People:** the town is full of people going about their day, four to eight on a screen.
- **Critters:** in every area (rabbits, birds, butterflies, frogs).
- **Moving water:** falls, foam, sparkle, stilt reflections.
- **Light that moves:** light shafts, fireflies, lantern glow, glowing pools at night.
- **Small motion everywhere:** grass, leaves, smoke from chimneys.
- **Value:** they are bright and saturated (saturation 0.45-0.83, value 0.41-0.60). Our W0 day is saturation 0.53 and value
  0.36. We keep our darker mood, but every frame needs its focal light: a brighter path, a window glow, a lit clearing.

**For us** (the horror life):
- something watching from every treeline at dusk;
- things moving under the water;
- crows that go quiet;
- mist that crawls;
- sounds that are wrong at night;
- the Hollow keeping to the dark (t364).

The life is planned per district in `LAYOUT_PLAN_V3.md`.
