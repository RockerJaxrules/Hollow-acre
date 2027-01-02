# The close-ups, to be redrawn at the game's own density

The 24 smooth close-ups of the cutscenes, in the order the player meets them. One picture pixel is one sprite pixel of the game: hand-placed pixels in the
game's own ramps and outlines, no gradients, no blur, no fine noise. A picture of each as it is now: ask the cutscene builder for `closeups.png`.

**What the screen shows.** Desktop: 640 by 321 picture pixels between the bars. A phone held upright: 390 by 512. The camera drifts a little, so draw the whole
size given. The speech box covers the lowest quarter while someone speaks; nothing that matters goes there. Things that move are drawn as their own frames or layers.

**They move, and people are seen in them** (decisions 202, 203; this replaces the old rule of no painted hands or faces). Each is a small animation of six or more drawn frames or layers. Faces match the talking pictures (`spr/v3/portraits`), the player is the one made in the maker, the dog is Max, the creature is the Hollow's own art. Drawn by `tools/art2x/reset/closeup.py`, played by `src/close3.js`; `tools/v3/test_figures.js` fails on an old dog or an old player. Done: `back_shut` with Max (13).

**Rules that hold for all of them.** The scarecrow and the pumpkin
are the Hollow's own art and keep their design. The coffin plate and every card say Elias Hollow or nothing.

**Order.** First: valley_rain, seat_card, acre_dusk, last_night. (agnes_face is out: until her new chat portrait exists the scene shows her own figure in her
open door.) Second: ag_hall, pond_water, forge_day. Third: back_shut, back_dawn, back_noon, acre_day (13), ag_room (14), lamp_low, curtain, dawn_glass (15),
front_shut, back_morn, hat_table, hat_in, hat_hill (16); with them supper_sky (11) and bounds (12), which share the sky and the hill of acre_dusk.
**Kept as they are:** the pumpkin at the window (`glass`, 15) and the lit hill.

## valley_rain (the drive in), 900 by 640, about 16 s
- **Seen:** from behind you at the wire fence of the pull-off, your red car beside you, the whole valley at once: fields, the river, the town round its white church, a lane running down to it from your feet. On a low mound in the fields, thumb-high, a dark figure on a post with one spark of orange. Nobody points at it. It has just stopped raining: puddles, wet stones.
- **Moves:** the picture opens out of the game's own view, so car and figure stand at the game's size with your feet at (420, 492). Then: thin mist sliding over the fields (3 layers), smoke from six chimneys, the waterfall far off, and a long black train with lit windows crossing at the back from the left. You and the car are the game's own sprites; leave their place empty.
- **Colours:** morning after rain, soft: grass `#5d6149` `#7d7e64`, stubble and straw `#978463` `#b0a782`, wet road `#706756` `#302d2a`, haze `#c9cfc6`, sky from `#54667e` up to `#f8ebcb` at the horizon. The only strong red is the car (`#723a34`); the only strong orange is the spark on the mound.
- **Drawn:** `tools/art2x/reset/valleypic.py` (into the game: `python3 -I cutpic.py valley`). Seven layers: sky, range, land, via, slope, near, boughs. The land is the game's own plan seen from the rim; mountain, tunnel, bridge and train lie on one layer. Of the church in the lake only the ball on its steeple shows, until the water falls (CH04).

## seat_card (the drive in), 760 by 560, 4.4 s
- **Seen:** the passenger seat from right above: a black-edged funeral card with a small cross, "Elias Hollow" and under it "Service at ten.", lying on a folded road map. The card is the biggest and brightest thing. Both lines must be readable on a phone.
- **Moves:** nothing on the seat. The light does: pale bars from the side window slide over the card and the leather as the car drives, and the whole picture gives a one-pixel jolt now and then.
- **Colours:** dark red leather with lighter stitching `#1a0f12` `#2a1517` `#3b1e1e` `#7a342a`, card `#e1d8be` with `#1a161e` edge and ink `#2a2028`, map in faded green `#c4ccb0` `#76926a` with one red road `#b0543c` and one blue river `#6e92a6`.

## acre_dusk (the will), 760 by 560, 2.9 s
- **Seen:** what the two on the porch turn round to: the hill at sunset and on it the scarecrow from behind (he stands with his back to the house, so no face), pumpkin head, arms out along the pole, black against the brightest band of the sky. Eight standing stones in a ring round him; crows on his arms, on the stones and at his foot; stubble, a line of autumn trees and far hills behind. He is only a scarecrow here: no light in him.
- **Moves:** half a second in, the eleven crows go up all at once and fly out at the top; after that nothing at all, for a full second. Clouds stand still. The camera drifts up by a few pixels.
- **Colours:** sky from `#1b1225` and `#35223d` at the top through `#773d4d` and `#b1684e` to `#d68850` behind him; clouds dark plum with an orange lower edge; land `#261a31` to `#533246`; scarecrow nearly black `#120c14` with one lit edge, pumpkin a dull `#6a3420`. The same hill comes back by night, by day and at dawn (`bounds`, `acre_day`, `hat_hill`): draw hill, scarecrow and stones as layers so the sky can change behind them.

## last_night (the last lamp, the game's first picture; again after the Supper), 860 by 680, about 37 s, one held picture
- **Seen:** the farmhouse end-on by moonlight: the porch with its door, boots on the step, the window with an oil lamp standing in it, dry vine on the wall; to the right the bare hill going up, and on it the scarecrow on his post, small, with his back to us (548, 344). First only the dark window is in the frame (at double size), at the end the whole picture.
- **Moves:** a match, then the lamp catches in three flickers and lights a man at the glass, seen only as a dark shape; he turns away; the latch; he comes round the end of the house with a lantern and walks up the hill to the post, from behind, getting smaller; the lantern's light goes with him over grass and scarecrow. There the lantern goes out. A cloud crosses the moon. The window goes on burning, smaller and smaller in the dark. Needed as layers: window dark and lit (52 by 49 at 157, 135 of the house), the light it throws on sill, vine and grass, thin mist (2), the man's own walking figure from behind.
- **Colours:** night blues `#04060d` `#080e19` `#0a0f1b` for land and sky, boards `#1d202b` `#2f313a` with a moonlit edge `#54709a`; the only warm colours in the picture are the lamp and the lantern: `#ffd688` core, `#ffbe68` glow, `#8a4a20` where it dies out on the boards.
