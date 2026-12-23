# What the tables need

The quest tables for chapters 4 on (`CHxx.q.json`) use the steps the engine has. This is the rest: words the engine hasn't got yet, the few things that are a new kind of play, and every place, prop, cutscene and pose, in the order the player meets them.

A word in `backticks` in part 1 is already used in a table. Until it's built it does nothing, and the errand waits for it. `node tools/v3/walk_quests.js CH04` counts these words as built; add `--today` to see how far each chapter gets without them.

**Nothing here stops the main line except what's marked ●.** Everything marked ○ can come later, and the table already has a plain version of it that works.

---

## 1. Small words for the engine

| | Word | Where | What it means | Used by |
|---|---|---|---|---|
| ● | `ship` | a condition: `{"ship": 150}` | `S.shipped` is at least that. It counts everything since day 1, the Supper's pumpkins too | ch 4's main line; seeds at 50, 60 coins at 100 |
| ● | `count: "ship"` | a step | the goal line's `{n}` is `S.shipped` | "Ship a hundred and fifty crops. {n} so far." |
| ○ | `gift` | a condition: `{"gift": ["gift_marble", "left"]}` | how far that gift has got: `left` (it's lying there, or it's further on), `taken` (or home), `home`. `gifts3.js` already tells all three | every gift from ch 4 on |
| ○ | `mday` | a condition: `{"mday": [21, 21]}` | the day of the month, so a table never needs to know which month it is | the Lantern Dance, the Hollow Fair; ch 12's Harvest Night ● |
| ○ | `brass` | `fx.call` | the window lamp is mended in brass: two nights on one fill, and its light reaches further down the yard | `ch4_lamp_brass` |
| ○ | `forgebench` | a spot: `{"is": "forgebench"}` | the forge you've set down on the farm, or Grandpa's workbench until there is one, like `farmbench` | `ch4_posts_and_bells` |

**October has 31 days in the script.** Today's months have 28 (`hearts.js`, `dayOfMonth`). The bible, chapter 12 and the endings all happen on the 31st. The simplest way: 31 days for as long as `?v3=1` and the story isn't finished; `seasons.js` has the only other 28 I found.

## 2. Things that belong to every chapter

1. **● A chapter's card throws away every open errand** (`cp3Chapter` empties `s.q` and `s.jobs`). A player who hasn't got round to Tuck, the bench lessons or a gift loses it for good, and the script says nothing is lost that matters. *Simplest:* keep the ones that are open, and look their quest up in the chapter it came from. Until then: every table puts the card on the very last main errand, and chapter 4 on let you make friends with Tuck at Bell's if you never did.
2. **● Chapters 5, 6 and 7 are open at the same time, in any order,** and 8 opens the day after the third. The engine plays one chapter at a time. *Simplest:* play them 5, 6, 7, one after another, which is what it does today, and it holds together. *As written:* three chapters' files loaded together, one list of quests, three cards.
3. **● A step with several spots can lock.** If the last spot is used and the game is closed while its words are still up, every spot is marked used and the step can't finish. *Simplest:* on loading, a step whose count is full finishes. The tables here avoid it by never putting words on such a step.
4. **○ A scene in your sleep.** Dreams and 3 a.m. scenes play when you wake, because a table can only start at dawn. *Simplest:* if a step has `"sleep": 1` and you lie down, play it before the day turns.
5. **○ Somebody stood in a room** by a table's `cast` counts as out of doors (`cp3Who` looks for `loc:'in'`), so the marker points at a wall outside. The tables use a thing in the room instead. *Simplest:* the cast remembers the room it was put in.
6. **○ The line when there's nothing to do.** Each table has an `idle` line; the engine says its own. *Simplest:* say the table's.
7. **○ Children go home by six** on every day, festivals too. The tables say so in their hours. Today's festivals keep them out till 19:45.
8. **○ `harvest_eve`** is nobody's chapter: any night of the 31st from chapter 2 to 11, three times at most, while the story isn't finished. At midnight the clock goes the other way, and the calendar says October 1. Crops, promises, hearts and counts all stand; it costs a little energy and leaves one gray streak in the glass. The words are `harvest_eve_1` to `_3` in `CH04.json`. *Simplest:* a small part of its own that turns the calendar back, and lets those people say those lines the next day.
9. **○ Nights in town after chapter 4** (`CH04.md` §5): some nights at three the bell rings once and it walks the town till four. Lit porches are walls to it. *Simplest:* the farm's own night rules, with porches where the farm has posts.

## 3. New kinds of play

Each of these has a plain version in the table already, so the chapter plays without it.

### Chapter 4 · Paper under paper (`ch4_board`) ○
- **You do:** the corkboard fills the screen. Drag a notice up by its corner, and there's a poster under it, and another under that. Then put them back, each pin in its own hole.
- **When it goes wrong:** a pin in the wrong hole. Everett takes it out and holds it over the right one, and waits. It can't be failed.
- **Simplest:** one picture of the board in three depths (notices, posters, clean cork), and a tap on each of six. *In the table now:* six touches at the board, then six to pin them back.

### Chapter 4 · The corn, at night (`ch4_the_corn`) ○
- **You do:** walk after a lantern, down a row of corn, at an old man's pace. People stand between the hooks with their backs to you, one hand held open behind them. A gift you've taken home closes that person's hand.
- **When it goes wrong:** lose the lantern, and the rows close; you're on your own step again, and it's waiting a little way in.
- **Simplest:** one straight row, a lantern that keeps twelve paces ahead and waits when you stop, eight people (grown-ups, all from behind), a bare post at the end. *In the table now:* five lines and the scene, when you wake.

### Chapter 4 · Folding a sheet with Agnes (`ch4_agnes_hooks`) ○
- **You do:** hold two corners, walk toward her, and the corners meet. Three times.
- **When it goes wrong:** the edge drops, she says nothing, you do that fold again.
- **Simplest:** the level game that's already there (`mg4`), three times. *In the table now:* two touches.

## 4. Chapter 4, in the order it's needed

| | What | Kind | For | Until then |
|---|---|---|---|---|
| ○ | Caitlyn's truck at your gate at six, a number in chalk on the tailgate, and it's the real number | prop | `ch4_big_harvest` | she's there without it |
| ○ | `ch4_ship_done`: she chalks it and rings it | cutscene | the same | the words |
| ● | `ch4_17_board`, in three parts (cut 17). The faces are smiling: they're the photographs people had. The poster of Ruth is a name and an age, one breath long, nothing else | cutscene | `ch4_board` | the words |
| ○ | Ten October stones in one row, each with a name: marks `old1` to `old10` in `churchyard`. Long flat grass in front that's never been cut; no birds near them | place | `ch4_box` | three of the stones that are there |
| ● | `ch4_18_box` (cut 18): Silas with his hat off | cutscene | the same | the words |
| ○ | A rug by the stove, and a board under it that lifts; a biscuit tin; Tuck digging (a pose: front paws, head down) | prop, pose | `ch4_floorboard` | no rug; Tuck sits by it |
| ○ | The diary as a book, eleven pages, his hand getting worse, three corners turned down. It stays in the order book after | page | the same; ch 5, 6 and 7 each open one page | six short lines |
| ○ | `ch4_cait_knew`: the kitchen, a bag of shopping, the diary on the table; she sits in his chair | cutscene | `ch4_caitlyn_knew` | the words |
| ● | `ch4_agnes_room`, three parts: the hall, Ruth's room, the curtain, the sun coming in. The coat on the low hook, the pencil marks on the door frame | cutscene | `ch4_agnes_hooks` | the words |
| ○ | Ruth's room open from then on (flag `ruthdoor`; `homes3.js` wants four hearts). **Its old line about the pillow has to go:** "a dent in the pillow, warm, the size of a nine-year-old's head". Use: *The bed's made. The curtain's clean.* | room | the same | the curtain is at the back of Agnes's front room |
| ○ | The same goes for the look lines of `home_dunn`, `home_silas` and `home_kerrigan` in `homes3.js`: slips with Wes's name, tapes for measuring the drawn child, candles the height of a child's shoulder. None of them is in this story any more, and two put a child near harm | words | every chapter | |
| ● | `ch4_dream`: the bare post, a coat and a straw hat from behind | cutscene | `ch4_the_corn` | the words |
| ○ | `ch4_brass`: the lamp on the anvil, Gideon looking at the window | cutscene | `ch4_lamp_brass` | the words |
| ○ | The window lamp in brass | prop | the same | the tin one |
| ○ | `ch4_car3`, two parts. The car goes west out of the picture, and comes up your lane from the house side | cutscene | `ch4_car_3` | the words, and the car standing in the two places |
| ○ | `ch4_land` | cutscene | `ch4_land_office` | the words |
| ○ | The lake's north shore laid out for the dance: lanterns on lines, a fiddle, the floor Nell built; paper lanterns on the water with their reflections drawn on their own, because there's one more of them | place | `ch4_lantern_dance` | the dock as it is. The table turns off the dance in the square on the 21st |
| ○ | `ch4_dance_open`: the children float theirs in daylight and walk home in a line, before six | cutscene | the same | the words |
| ○ | The Hollow Fair: **the crow shoot's little girl has to go.** It must be a tin hen; no child is ever a target, even in tin. The card tent stands empty (*BACK WHEN THERE'S A BRIDGE*), and Hollis runs the shoot | place | `ch4_fair` | today's fair, once the girl is a hen |
| ● | `ch4_19_hale` (cut 19): the church at seven in the evening, two candles, the vestry door, his hand over the key | cutscene | `ch4_hale` | the words |
| ● | `ch4_20_bell` (cut 20): Main Street from above at night, every porch lit, every curtain shut. This shot comes back in chapter 12 | cutscene | `ch4_bell` | the words |
| ○ | One white sheet on the corkboard, dead straight, and the tape on the shelf under it. They stay from now on; chapter 11 uses them | prop | `ch4_three_ways` | the words |

**The Hollow, in chapter 4:** standing, very small, seen from above, its candle lit, in one gap between two lights and then in the next. And the ends of two thin sticks at the edge of Agnes's light, nothing above them. Both are the standing pose that's there, cut small. It's never drawn moving.

**Sounds:** the bell far off; a tape coming off a roll; curtain rings, all at once; an engine going away west and coming back from the wrong side; a dog digging at a floorboard.
