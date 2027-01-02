# Building the new Hollow Acre: how the parts fit together

The owner approved the new story (docs/STORY_V2.md), the new valley (tools/art2x/world/LAYOUT_PLAN_V3.md) and the new
crafting and house (docs/SYSTEMS_V2.md). This is the contract for building them side by side.

## The switch

- Everything is behind **`?v3=1`** (`src/v3.js`, `V3.on`). With it off, the game is exactly as before: no new request, no
  wrapper that changes anything, no new key in a save. Every part proves that before each commit.
- The new character art has its own switch, `?sh=1`. Play the rebuild with both: `?v3=1&sh=1`.
- The rebuild's own save is one object, **`S.v3`** (`v3S()`). Each part keeps to its own key inside it (`v3S().story`,
  `.keep`, `.store`, ...). Old saves are never changed or deleted.

## First goal: the first evening, playable

One path from **New game** to **the first morning** (STORY_V2 §3.1, 0:00 to 0:30, then night one):

1. the last lamp and the drive in (cutscenes 1-2);
2. the funeral, then Caitlyn and Everett (3-4);
3. the wake at Coyle's: say hello to three people, get Everett's map and the turnip seed (5);
4. the lane home, the farmhouse, the stove, the window lamp, Grandpa's order book;
5. Caitlyn's truck and the farming lesson (6), then the kindling;
6. the will at dusk (7);
7. night one, and the ring of prints in the dew.

A part is useful as soon as its piece of that path works, even rough. Finish the path first, then go deeper. After it:
day 2's road home (8-9), then the promises of chapter 2.

## Who owns what

| Part | Files | Owns |
|---|---|---|
| The switch | `v3.js`, `place2.js` (the table) | the notice board, the place ids |
| The valley | `terrain3.js`, `valley3.js`, `PLACE_MARKS` | ground, levels, water, roads, collision, buildings and interiors where the ids say, walking routes for townsfolk |
| The story | `story3.js`, `talk3.js` | the order book, quests, who says what, the day's schedule for the first evening |
| The cutscenes | `cut3.js` (the player), `cut3scenes.js` | the scenes, the camera, the skip |
| The Keeper and the Hollow | `keep3.js`, `gifts3.js` | the lamp, the share, the bounds, the hunt, the gifts, Everett's rules |
| Crafting and the house | `store3.js`, `bench3.js`, `night3.js` | storage, the bench screen and its queue, the night things, the Home rating |
| The redrawn people | `people3.js`, `spr/v3/people/` | one line a person: their new sheets in place of today's wherever they are drawn, their step (frames to a metre, `ns` where N and S differ) and their drawn mourning clothes (art: `tools/art2x/reset/people_f.py`) |
| The redrawn creatures | `creatures3.js`, `spr/v3/creatures/` | the Hollow's pictures and candle for the hunt and the scenes (the hunt itself is `keep3.js`), the crows, and Max's `tuck3Draw` for the chapter that places him. Pictures and table are written by `tools/art2x/reset/creatures_clips.py install`; test: `tools/v3/test_creatures.js` |
| The chapters | `chap3.js`, `docs/script/CHxx.q.json`, `tools/v3/mkscript.py`, `spr/v3/script/` | plays the written script: quests, the one goal line, everyday talk, who stands where. A chapter is data: its words come from `CHxx.json`, its quests, places and hours from `CHxx.q.json` (checked by hand); `python3 tools/v3/mkscript.py` makes the file the game fetches. Test: `tools/v3/test_chap.js` |

- `tools/build_release.py` `V3FILES` lists the files in load order; a file not written yet is left out. The whole game is one
  script scope, so every top-level name must be unique: start yours with your part's prefix (`t3`, `val3`, `st3`, `tk3`,
  `cut3`, `kp3`, `gf3`, `sto3`, `bn3`, `nt3`).
- Never edit another part's file. If you need something from it, use the calls below, and guard them with `v3Has('part')` so
  yours works alone.
- Today's files in `src/` are shared. Prefer wrapping a function from your own file, inside `if(V3.on)`, over editing it.

## Calls between the parts

| Call | From | Does |
|---|---|---|
| `v3At(id, mark)` | place2.js | `{x,z}` of a place, or of a mark in it (`door`, `stand1`..., `view`); null if unknown |
| `cut3Play(id, done)` | cut3.js | plays scene `id` ('last_lamp', 'drive_in', 'funeral', 'his_chin', 'wake', 'hoe_seed_water', 'the_will', 'road_home', ...); `done(skipped)` runs once, at the end or on a skip |
| `st3Is(step)` / `st3Done(step)` | story3.js | whether the story is at, or past, a step ('funeral', 'wake', 'home', 'lesson', 'kindling', 'will', 'night1', 'day2') |
| `kp3Lamp()` | keep3.js | `{lit, oil}` for the farmhouse window |
| `kp3Kept(day)` | keep3.js | whether the Hollow was kept that night |
| `sto3Count(item)` / `sto3Take(item, n)` | store3.js | what the farm's chests hold, and taking from them |
| `cp3Is(cond)` / `cp3F(flag)` | chap3.js | whether a condition of the chapters' tables holds; whether a flag of the script is set. `st3Is` / `st3Done` answer for the script's quest ids too |

Notices (`v3Tell` / `v3On`): `newgame`, `step` {id}, `scene` {id, phase}, `dusk`, `night`, `dawn` {day}, `lamp` {lit}, `share`, `bounds`
{stone}, `gift` {id}, `craft` {item, n}, `lesson` {id}, `house` {k, step}, `chapter` {n}, `quest` {id, phase: 'open' | 'step' | 'done', i}.

## Rules that always hold

- **Children:** never hurt or shown in danger, never near gore, no romance. Everett is never in danger. A child taken is only ever
  offscreen and implied, in the past.
- Nothing sexual, no real people or places, no brand names. Gore only where the story asks, never tied to children.
- Text: short lines, plain words, in the voices of STORY_V2. At most 25 lines in a scene.
- It must work on a phone held either way, with a controller, and in co-op (a guest without the switch is refused politely; the full
  co-op pass comes later).
- Today's art stands in until the new art lands. Never block on art.
- `src/ending_*.js`, `hollow-acre/unreal/**`, `PART2_*.md` and `SEQUEL_NOTES.md` are off-limits.

## Checks before a commit

1. The build is clean (`tools/art2x` gate build; scratchpad only).
2. `node tools/smoke.js` with the switch off, and with `?v3=1&sh=1`: no page error in either.
3. Flag off: the title, a new game's first minute and a save round trip are the same as the parent commit's.
4. Your part's own test, `tools/v3/test_<part>.js`, driven through the real game (keys and clicks, not just calls).
   The map: `node tools/v3/lint_valley.js <url>` looks at every thing on it, in every state, and ends with 1 (no release) if one tree, sign, post, pump, car or prop stands on a road, its gravel shoulder or a path, or is drawn over one. `test_valley.js` runs it too.
   What stands there: `docs/WORLD_LIST.md` lists every thing by place, old art first (written by `tools/v3/objects.js`; remarks go into `tools/v3/world_state.json`).
   `node tools/v3/test_world.js <url> [place ...]` ends with 1 if an old picture stands where the list has none, or a thing stands anywhere without a line in it: run objects.js again.
5. Watch it play: look at your own screenshots, on a desktop and a phone size.

**People use their own limbs (the owner, OWNER_QUEUE 87).** Never draw an arm, a hand or a sleeve over a person, and never put a thing beside a hand that
isn't holding it. A gesture is a drawn pose in the person's own sheet (`clips` and `poses` in people3.js, or the player's own clips), with that frame's hand
in the `hand` table; the thing is drawn at that hand, behind the fingers where they close round it. No pose yet: no gesture.
The old scenes of the normal game (`stage.js`) keep to it too. In the church the hand on your shoulder is now a dark shape in the empty pew behind you. The
coordinator's call, on three conditions: he sits in the shadow and is only a dark shape (no face, no second design of the Hollow), he is gone the moment you
turn, and nobody else reacts.

**Nobody teleports in a scene (cut3).** People start, brake and turn by way of the side view by themselves; a beat only says where to. Coming and going:
- `enter: {id: [x, z, dir]}` comes in through a door or from the edge of the picture; `leave: [ids]` goes out of sight where they stand (a doorway, the dark).
- `exit: {id: 'latch'}` with a `walk` to a door: they're through it as they get there, with that sound (`1`: no sound). Several people can share one beat.
- `rise: {id: [x, z, dir]}` gets up out of a car's seat, on its far side; `sink: [ids]` sits down into one.
- `take: {id: CUT3_H.paper}` takes a thing out (the hand first, then the thing opens in it), `put: [ids]` puts it away; 0.6 s each. A bare `hold` is only for a cut, or
  for a thing somebody has from the scene's start: the watch lists every other one as "out of nowhere".
- `gone` and a changed `x`/`z` are only for a cut: a dark screen, or a new shot (`flash:'#000'` with a `cam` that has `t: 0`). A `fade` has to be down before
  anybody is moved: its `wait` is at least as long as the fade.
- `wait: 'walk'` waits for the longest walk. Don't count seconds for a walk: the pace is a person's now, at most about 1.9 paces a second.

`node tools/v3/test_cut.js <url> --desktop --watch [scene ...]` plays the scenes frame by frame and lists every jump, slide, sudden start, stop and turn, whoever
or whatever is there or gone at once, things in a hand that weren't taken up, and whoever stands right behind the talk box's portrait. It has to say 0.

**A steady picture (cut3).** Nothing is shown at a crooked size and nothing trembles; the player sees to it (`cut3Eye`, `cut3Soft`), a scene has only to know:
- A shot rests where one pixel of the art is a whole number of the screen's dots: ask for `k` 1, 1.5, 2 or 3 and the nearest one that fits is taken. While the zoom
  moves, the picture is enlarged by the next whole step and that is shrunk smoothly. The layers of a painting do the same, each for itself.
- What moves must cost what rests costs. The moving picture goes through WebGL (`cut3Gl`): every still layer is sent to the chip once, before the scene fades in, and only
  what moves by itself is drawn again for each picture. Without a chip, or when it is slow or lost in the middle, the plain way takes over in the same picture.
  So a painting's layers are still ones (`c`) wherever they can be; a moving one (`draw`) says in `box` the only part it ever covers, and `mix:1` when it lays light or
  shade over what is under it (such a painting always goes the plain way). `node tools/v3/test_speed.js <url>` measures it, on the clock.
- Whoever the camera goes along with is its measure: it keeps to their own whole pixel. `cam:{on:'you',x,z,k,t}` follows somebody, x and z counted from them.
- The camera never shows past the edge of a set (`cut3Look`), but it can't go where there is no set: make it a frame wider than the last shot needs.

`node tools/v3/scene_check.js <url> [scene ...] [--desktop|--phone|--side] [--part 1/3]` plays the scenes on three screens, frame by frame, and lists what trembles,
crooked sizes, bare edges, jumps, sliding feet, people inside a thing or one another, a face behind something for over a second, under the talk box, or cut off.
