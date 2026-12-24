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
| ○ | `open` | `fx` | a place opens a step further, and stays so in a save: `{"open": {"bridge": 1}}`, 1 beams, 2 spiked, 3 whole (`val3Bridge(n)`; only 3 can be walked over ●), `{"greyfield": 1}`, its gate, and `{"lake": 1}`, two foot less water and six roofs showing, and `{"stair": 1}`, the rockfall gone (`val3Open('stair')`) ●, and `{"rim": 1}`, the Company gate ● | ch 5 to 8 |
| ○ | `sleep` | `fx` | you sleep the night there and wake there at 6:18: `{"sleep": ["wickham", "inn_step"]}`. It wins over `hour` and `to` on the same step, which bring you home till it's built | the inn, ch 5; Nan's hut, ch 6; Maud's fire, ch 7; ch 10 ●: the Long Night's over, so it's tomorrow, on your own step (nobody's slept) |
| ○ | `sitter` | `fx.call` | from now on somebody sees to the window lamp on any night you're away. She leaves a note under the saucer (`ch5_sitter_back`) | `ch5_sitter`, and every night away after it; `ch8_every_evening`: from then on it's Caitlyn, and all but the last night |
| ○ | `lastoil` | a condition: `{"lastoil": 1}` | you're not on the farm, nobody's sitting, and there's one night's oil left in the window lamp | Tuck comes to fetch you, ch 5 to 7 |
| ○ | `names` | `fx` | how many of the hundred names Everett's list has: `{"names": 69}` sets it. The notebook shows the count | ch 5; ch 11 and 12 ● |
| ○ | `brass` | `fx.call` | the window lamp is mended in brass: two nights on one fill, and its light reaches further down the yard | `ch4_lamp_brass` |
| ○ | `storm` | `fx.call` | the storm glass on it: three nights on one fill, and it never leans | `ch6_glass` |
| ○ | `hearth` | `fx.call` | the cabin's hearth is slate from now on: the fire's in till dawn, and if the window lamp dies there's still a light behind it (one night's grace, once) | `ch7_slate` |
| ● | `trip` | a condition: `{"trip": [3]}`, `{"trip": [3, 3.4]}` | how far the No. 9 has got, as one number: 1 is the first day, 1.5 its night, 2 the second day, to 7, the last dawn. True from the first number on, and up to the second if there is one. `S.n9.trip` has both halves: `d`, and `ph` (`day`, `night`) | all of ch 9 |
| ● | `n9board` | `fx.call`, and a look's | you're aboard: `n9jBoard` with this chapter's coat on (berth 197; the porter takes no bags; the first morning's bell waits until you've found your berth). Pressed again while you're aboard it does nothing | the start of ch 9; the platform, if a save's come back there |
| ● | `n9off` | `fx.call` | the trip's over: `n9jStepDown`, but `S.day` goes on by six, with the farm looked after (`CH08.md` §1): fed, watered, the ripe things boxed in the barn, the lamp lit for five of the nights | `ch9_off` |
| ● | `date` | `fx` | the calendar reads that day of October from now on, whatever `S.day` says, and stays there till the next `date`: `{"date": 28}`. `{"date": 0}` lets it go again, from the first of November. `mday` reads the same | the three days of ch 11, which wait for you (28, 29, 30); Harvest Night, 31 |
| ○ | `love` | a condition: `{"love": 1}` | you're walking out with somebody, or married | the night before, ch 11 |
| ● | `chapter` | `fx`, with `card` | the chapter the card turns to is this one, not the next: `{"card": 1, "chapter": 14}`. Without it every road out of ch 12 goes to `ch13.json`; its first errand, `end_harvest_home`, passes a player who came home straight on, so the story still plays through today | ch 12's last step (14, the epilogue); the other endings (13) |
| ● | `dusk_save` | `fx.call` | writes a save of its own, *Harvest Night, dusk*, and never writes over it again. It's called at 18:30 on the 31st | `ch12_ring` |
| ● | `ending` | `fx.call` | the last page of an ending, over black: **Go back to Harvest Night, dusk** (lit, first; loads what `dusk_save` wrote) · **Go on** · **Title**. *Go on* closes the page and the table goes on from there. After the Keeper that's October; after the other two the card turns and the letter comes. Until it's built nothing shows, and *Go on* happens by itself | the Keeper, the Burning, the Last Train |
| ○ | `date` with -1 | `fx` | `{"date": -1}`: it's the 1st of October tomorrow, and after every 31st it's the 1st of October again, for good | the Keeper |
| ● | `credits` | `fx.call` | the credits (**Jaxon Charlton**, and nobody else but the players), over `ep_39_everybody` once it's drawn; then it's 6:18 in your own kitchen and the story's finished: `S.st.done`, or what it's called now, which the seasons, the late crops and `mending.js` look for. The goal line and the arrow go | `ep_cup` |
| ● | `part2` | `fx.call` | saves, and starts Part 2 as the game does it today (the letter, the goodbye if you're married, the car). `S.end` is `home`, `burning` or `train` | `ep_letter_in` |
| ● | `elias` | a person | your grandfather: old, thin, a hat. Standing, sitting on a step, on a kitchen chair, with a mug. The table stands him in the churchyard, on the hill and on your step, from day 1 to day 4; nothing waits for him, so the errands work without him | the epilogue, ch 12's last scene |
| ○ | `forgebench` | a spot: `{"is": "forgebench"}` | the forge you've set down on the farm, or Grandpa's workbench until there is one, like `farmbench` | `ch4_posts_and_bells` |

**October has 31 days in the script**, for as long as `?v3=1` runs and the story isn't finished (decided). Today's months have 28: `dayOfMonth` in `hearts.js`, and `seasons.js` has the only other 28 I found.

## 2. Things that belong to every chapter

1. **● Open errands go with you when a chapter's card comes** (decided; `cp3Chapter` empties `s.q` and `s.jobs` today). Keep the open ones, and look their quest up in the chapter it came from. Every table is written as if it's there: whatever's optional is given *before* the card, so it's open and comes along.
2. **Chapters 5, 6 and 7 are played one after another** (decided). The first errand of each has no gate. The script's lines for "if it's second or third" aren't in the tables.
3. **● What an earlier chapter gave you keeps its name.** After a reload only the chapter you're in is fetched, so a thing from two chapters back (the ticket, page seven, the letters) has no entry in `ITEMS`: no icon, no name. *Simplest:* `mkscript.py` puts the `items` (and `odd`) of every earlier table into each chapter's file.
4. **Several spots in one step.** Out of doors a step can have several; in rooms it can't yet (`cp3Spots` takes a list of marks, not of `{r:…}`), so the tables give each its own step there. (A full step that was closed while its words were up now finishes by itself: done in `chap3.js`.)
5. **○ A scene in your sleep.** Dreams and 3 a.m. scenes play when you wake, because a table can only start at dawn. *Simplest:* if a step has `"sleep": 1` and you lie down, play it before the day turns.
6. **○ Somebody stood in a room** by a table's `cast` counts as out of doors (`cp3Who` looks for `loc:'in'`), so the marker points at a wall outside. The tables use a thing in the room instead. *Simplest:* the cast remembers the room it was put in.
7. **○ The line when there's nothing to do.** Each table has an `idle` line; the engine says its own. *Simplest:* say the table's.
8. **○ Children go home by six** on every day, festivals too. The tables say so in their hours. Today's festivals keep them out till 19:45.
9. **○ `harvest_eve`** is nobody's chapter: any night of the 31st from chapter 2 to 11, three times at most, while the story isn't finished. At midnight the clock goes the other way, and the calendar says October 1. Crops, promises, hearts and counts all stand; it costs a little energy and leaves one gray streak in the glass. The words are `harvest_eve_1` to `_3` in `CH04.json`. *Simplest:* a small part of its own that turns the calendar back, and lets those people say those lines the next day.
10. **○ Nights in town after chapter 4** (`CH04.md` §5): some nights at three the bell rings once and it walks the town till four. Lit porches are walls to it. *Simplest:* the farm's own night rules, with porches where the farm has posts.

## 3. Gestures

The owner's rule: people use their own arms. Beside standing, walking and sitting, everybody gets three: **`hold`** a thing, **`raise`** an arm, **`give`** (reach out). The scenes are written so that these are enough, and each is marked where it happens: `pose: nell hold (tape)` in a row of staging, `| hold (tape)` at the end of a spoken line (both end up in `CHxx.json`; a player never reads them), and `"hold": "lamp"` on somebody a table puts in a place. Without the drawing the scene plays as it is, and the line says what they're doing.

`raise` is also: up on a hook, up to the light, on a door, on a wall. `give` is also: taking, putting down, a hand laid on something. In brackets, the chapters.

| Who | `hold` | `raise` | `give` |
|---|---|---|---|
| **you** | taper (2) · hat (3) · curtain (4) · hammer (5) · bucket (6) · line (6) · pick (7) · lever (8) · urn (9) · letter (9) · sack (9) · lantern (12) · oil can (end) · spade (ep) · cup (ep) | card (4) · curtain (4) · bell rope (5) · the ladder (8) · lantern (12, end) · match (12) · lamp (end) | bowl (2) · salt (2) · hook (4) · oil can (5) · register (5) · the gate (8) · ribbon (8) · key (8) · ticket (8, 9) · humbug (9) · the lid (9) · page (10, 11) · your hand, behind you (12) · hat (12) |
| **caitlyn** | page (3) · duster (3) · pencil (5, ep) · bag (7) · knife (8) · keys (8) · sandwich (8) · oil can (10) · letter (10) · lamp (12) | tin (5) · wool (8) · letter (10) | photograph (3) · her hand, on the frame (3) · tea (4) · her hand (7, 10) · her hand, on the pew (11) · their hand (11) · his collar (12) · her hand, on your shoulder (12) |
| **agnes** | knitting (2) · lantern (2, 3) · curtain (4) · hook (4) · key (5) · bowl (8) · ribbon (8, end) · lamp (8, 12) · page (11) | lamp (11, end) | oil (2) · lantern (2, 3) · her hand, on the post (11) · her hand, on the lantern (12) · ribbon (12) |
| **everett** | pencil (2, 5, 6, 10) · tag (5) · ruler (5) · paper (7) · notebook (10, end) · oil can (end) · map (ep) | his hand, on the glass (10) | his hand, on the page (7, 10) · paper (8) · pages (11) · rubber (11) |
| **june** | button (3) · lid (8) · half a name (12) · hat (12) · sack (ep) · letter (ep) | her hand, on the pigeonholes (8) | letter (2, ep) · stamp (ep) · mail bag (ep) |
| **hale** | key (4) · page (6) · book (11) · rubber (11) · hat (12) | chalk (2) · screwdriver (8) · pane (11) | pane (8) · lamp (10) · book (11) · rubber (11) |
| **dunn** | key (8) · oil can (8) · hat (9) | cloth (2) · glasses (4) · lamp (8) | the drawer (8) · key (8) · his hand, on your arm (9) · glasses (12) |
| **lyle** | brass tube (5) · key (5) · lamp (5) · shoe (5) · pen (8) · bag (12) | the door (5) | shoe (5) · tin (8) |
| **maud** | pencil (7) | plumb bob (7, 12) | knife (7) · her hand, on the stone (7) · pick (7) |
| **hollis** | jack (2) · rope (2) · brush (3) · lever (8) · lamp (10) · keys (end) | – | his hand, on the bonnet (4) · his hand (12) |
| **nan** | rope (6) · knitting (6) · oars (6) · lantern (6) | – | her hand (12) |
| **hester** | cup (9) · tin (9) | – | photograph (9) |
| **ida** | plate (2) · chair (11) | – | turnip (2) · salt (2) |
| **otto** | rod (6, ep) · bucket (6) · tin (6) | – | rod (2) |
| **nell** | pencil (3) | her arm (4, 5) · pencil (5) | her hand (5) |
| **rook** | step (8) · ticket (8) · punch (9) · ticket stub (9) | – | ticket (8) |
| **gideon** | glass rod (6) · hammer (12) | glass (6) | his hand (4) |
| **elias** | pencil (ep) | one finger (4) · his hat (12) | his hand (12) |
| **silas** | hat (4) · spade (7) | lantern (11) | his hat (ep) |
| **quinn** | ticket (5) | watch (5) · bell rope (5) | candles (5) |
| **emmanuel** | pie (9) · bags (9) · trunk (9) | – | – |
| **cora** | – | marble (4) | marble (4, 12) |
| **vera** | pencil (5) · suitcase (5) | suitcase (5) | – |
| **tess** | note (5) | lamp (5) | her hands, to your arms (5) |
| **wes** | rolling pin (12) | the door (12) | bag (8) |
| **ada** | – | her hands (10) | her hand, to his face (5) |
| **orla** | – | – | apple (6) · corer (12) |
| **ezra** | – | cowbell (12) | cowbell (7) |
| **horace** | – | the wheel (9) · his hand (9) | – |
| **hargis** | – | flag (ep) | sheet (9) |
| **iris** | bag (5) | – | – |
| **hob** | – | – | blanket (5) |
| **moss** | – | – | his hand, over the writing (5) |
| **finn** | rope (6) | – | – |
| **rand** | lamp (9) | – | – |
| **tobias** | – | jar (10) | – |
| **abel** | whistle (12) | – | – |
| **harlan** | – | glasses (12) | – |
| **roy** | pencil (12) | – | – |
| **hettie** | corer (12) | – | – |
| **marian** | – | – | her hand, to the cow (12) |
| **arkle** | bowl (12) | – | – |
| **corwin** | – | – | his hand (ep) |
| **all** | lantern (2) · lamp (10) | lamp (12) | their hands (ep) |

**More than the three.** Few, on purpose. Each has what will do instead.

| Chapter | Who | What | Will do |
|---|---|---|---|
| 2 | Hollis | on his back under the truck; he slides out | drawn already with the garage |
| 2 | Ezra | bent down to a hen, nose to beak | the hen's on the counter, so he can stand |
| 2, 4, 5, 6 | Agnes, Nan, Otto, Moss, Vera | sitting with something in their hands | sit, with the thing in the lap |
| 4 | Tuck | digging: front paws, head down | the play bow he has |
| 4 | Agnes and you | folding a sheet between you | both `hold`, a cloth between them, walking together |
| 4 | Silas | leaning on his shovel | `hold` |
| 5, 8 | Tess, Hale | up a ladder | from behind, standing, the ladder drawn behind them |
| 5 | Quinn, you | ringing: down, and let it rise | `raise`, and the rope moves, not the arm |
| 5 | Quinn | asleep on the tower floor | sitting, eyes shut |
| 6 | Nan, you | rowing | sitting in the boat, seen from above; the oars belong to the boat |
| 7 | Silas, you | digging | your own hoe swing; Silas only `hold`s the spade |
| 8 | Dunn, you | in the car: his hands on the wheel | one picture through the windshield, drawn whole |
| 9 | you | lying in a berth | the sleeper in bed that's there |
| 9 | Dunn | asleep on a bench, sitting | sit, eyes shut, his hat down |
| 9 | Emmanuel | your trunk, by its handle | `hold` |
| 11 | Hale | leaning over the page to rub a line out | standing at the table, `hold` |
| 12 | Agnes, Ruth | she ties a bow in the girl's hair, from behind | `give`, and the bow's there |
| 12 | you, Elias | you put his hat on him; he's sitting | `give`, and the hat's on |
| Epilogue | Corwin, you | shaking hands | both `give` |

## 4. New kinds of play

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

### Chapter 5 · The winch (`ch5_bridge`) ○
- **You do:** hold to let the cable out. The beam goes over the river. Nell's on the bank with her back to you; when her arm goes up, let go.
- **When it goes wrong:** too long, and the end dips in the water. She lowers her arm, you wind it back, and she doesn't say anything. It can't be lost.
- **Simplest:** the crank game that's there (`crank`), with Nell's raised arm for the mark. *In the table now:* four touches, the last one is *Stop. Her hand's up*. The spikes are three touches in time with Hollis; as written, the `hammer` game with his blow between yours.

### Chapter 5 · The lamp round (`ch5_inn`) ○
- **You do:** thirty-one lamps up the street and down again, you with the can, Tess on the ladder, talking the whole way.
- **When it goes wrong:** you spill some. She's got a cloth.
- **Simplest:** eight lamps, one touch each, and she says a line at every other one. *In the table now:* three, and the last on the ferry stage.

### Chapter 5 · The bell (`ch5_ring`) ●
- **You do:** press to pull, let go to let it rise. The bell's slow, and if you wait for it, it comes. Between the hours you look out through the slats: a small steady light, a long way out, that never moves while you look, and is nearer when you look back.
- **When it goes wrong:** too soon, and it clanks. You've woken Quinn, and he goes back to sleep in the middle of a word.
- **Simplest:** the trace game's hold and let go, ten times, with the rope moving; the slats are one picture with the light in four places. *In the table now:* touches, and the words.

### Chapter 5 · Out by the cellar (`ch5_cellar`) ●
- **You do:** walk while the chapel rings, and stand by a lamp while it doesn't. Three old lamps in the wall, twenty paces apart; one you've lit is a wall, and it won't pass it. At the end two people call you. One says something it's said before.
- **When it goes wrong:** you walk in the quiet, and two sticks on brick, one, then the other, come nearer and stop. The second time, everything goes black, and you're back at the last lamp you lit. The third time, Moss: the boards at dawn, his coat on you, the book in your arms (`ch5_moss_dawn`), and the chapter goes on.
- **Simplest:** one straight passage, a bell that rings for eight seconds and rests for five, three lamps. If you move in the rest, you're back at the lamp. It's **never seen**: a light on the wall, and the sound. *In the table now:* the same walk in touches, in the room that's there.

### Chapter 6 · Sand and glass (`ch6_glass`) ○
- **You do:** keep the bellows steady; then the rod's in your hands, and you turn it, and don't stop turning, from orange to honey to nothing at all.
- **When it goes wrong:** it droops. You bring it round. If it drops, he puts it back in: "It knows."
- **Simplest:** the bellows game, then the crank game with a glass bubble drawn for the wheel. *In the table now:* the bellows.

### Chapter 6 · The stroke (`ch6_row_out`, `ch6_row_home`) ●
- **You do:** the boat from straight above, Nan at the oars, you in the bow. Tap each time her blades come clear. Everything on the lake is there twice.
- **When it goes wrong:** you've missed one, and the boat turns a little. She says nothing. It can't be lost.
- **Simplest:** the water's a flat picture with a second boat drawn upside down under the first, and it copies her a set time later: in time with you, half a beat late by the spire, not turning when you turn, not there on the way home. *In the table now:* touches at the end of the dock.

### Chapter 6 · The lamp and the line (`ch6_spire`) ●
- **You do:** hold, and the lamp goes down. While you hold, you're looking at the water, and in the water somebody in a long coat walks from roof to roof. Let go, look up at the roof Nan's just named, and there it stands, as still as a chimney, for as long as you look. Four lengths of line; five roofs.
- **When it goes wrong:** it gets to the spire. Both lanterns go down to blue, straw on the water, and you wake in the loft at dawn with the lamp dry on its hook. "Tomorrow," says Nan. The lengths you'd let down are chalked, and go twice as quick. The third time it can't get past the lych-gate.
- **Simplest:** the lake as one wide picture and two buttons, *hold: down* and *look up*; the walker upside down in five places, the standing one in the same five the right way up, never drawn moving. Nan's calls (`ch6_calls`) are the warning, and every one comes in time. *In the table now:* seven touches, down and up by turns, and it can't be lost.
- **For whoever finds it too much:** the Fear setting stops the bend at the knees, and *hold* can be *tap once*.

### Chapter 6 · Splicing, weaving (`ch6_rope`, `ch6_reeds`) ○
- **You do:** over one, under one, pull. The `braid` game, slowly.
- **When it goes wrong:** Nan waits. Finn says BANG again.
- **Simplest:** `braid` and `knot` as they are. *In the table now:* four touches, three touches.

### Chapter 6 · Rowing it yourself (`ch6_otto_boat`) ○
- **You do:** noon, a flat lake, Otto facing the shore. Row to the buoy; you can rest the oars, and he goes on talking.
- **When it goes wrong:** it doesn't. Nothing's there. It's only him.
- **Simplest:** the stroke again, on your own, with no second boat. *In the table now:* one touch, and the words.

### Chapter 7 · Wedges (`ch7_rockfall`, day one) ○
- **You do:** six wedges in a chalk line. Tap them down the row, one each, never the same one twice running. The note goes up a little each time round, till one's low and long, and the rock says yes.
- **When it goes wrong:** the same one twice, and it jumps out. "It heard you being in a hurry," says Maud, and you start that round again.
- **Simplest:** six spots on one picture, three rounds, six notes. *In the table now:* six touches along the rock.

### Chapter 7 · Props before digging (`ch7_rockfall`, days two and three) ○
- **You do:** look at the overhang, and stand a timber where it's thickest. Then take the stones out, any you like. Wood talks before it goes: a creak, and that prop wants a wedge.
- **When it goes wrong:** a creak you didn't answer, and a bit comes down in front of you, never on anybody. That's that hour's work again.
- **Simplest:** the `level` game four times for the props; the digging as it is. *In the table now:* four touches, then six.

### Chapter 7 · The fog (`ch7_fog`) ●
- **You do:** it comes in thick for ten seconds and thins for six, and the falls tell you which: quiet when it's coming, back when it's going. Thick, stand in the ring of a lit fire. Thin, look where it is, and go to the next hearth. A lit fire's four paces of clear air for good. Lost: knock on a stone, three, and Maud knocks back from the stair. If you hear two, that isn't her.
- **When it goes wrong:** it gets to you in the open. White, a rush of straw, and you wake on the second bunk at Maud's. The fires you lit are still lit, and the next clear morning's tomorrow.
- **Simplest:** a white sheet over the screen with a hole round you (two paces thick, eight thin) and one round each fire. The Hollow stands in one of nine places, always a doorway you aren't at, and changes only while it's thick; it's drawn standing, never between. Five fires reach Josiah's; all nine light the town's evening. *In the table now:* eight touches in any order, then Josiah's, by day, and it can't be lost.
- **For whoever finds it too much:** the Fear setting makes the thin longer and the smudge fainter, and draws a line on the ground between lit fires.

### Chapter 7 · A step for every line (`ch7_covenant`) ●
- **You do:** hold the light on a line of the stone and it comes clear. You're looking at the stone, so you aren't looking at it. Six lines, six steps on the ash behind you. Then dig, and the pick rings on every stroke; then read the last three, which play as yours.
- **When it goes wrong:** it can't. Turn round whenever you like: it's still, a step nearer, with its head on one side, listening.
- **Simplest:** the scene as written, with a tap for each line, and the glow at its edge a little bigger each time. The step back happens behind a drift of white. *In the table now:* the scene, five touches, the second half of the scene.

### Chapter 8 · Two on a lever (`ch8_lever`) ○
- **You do:** lean while Hollis leans, rest when he rests. An inch. An inch. Then the arm goes down with a bang.
- **When it goes wrong:** you're leaning by yourself, and nothing moves. "Don't force her."
- **Simplest:** the trace game's hold and let go, four times. *In the table now:* four touches.

### Chapter 8 · The wait (`ch8_the_wait`) ●
- **You do:** six lamps on a platform at the top of the world, from a quarter to midnight to two. Light them. Sit, and hold to make the clock run; it always stops by itself a few seconds before anything happens. The far lamp goes low, and comes up, low, and up: that's the warning, always the same one, and you've twenty seconds to walk down and trim it. Four times: the sixth; the sixth; the fifth and the sixth; the red one, up its ladder. In between, a bell in the signal box, two beats, and you answer one, and pull the lever.
- **When it goes wrong:** a lamp goes out, and it's standing where that lamp's light would have been, its back to the rail, like somebody waiting for a train. Light it, and it isn't there. If the red light's out at two, or the lever's up, the train goes by, and Dunn says "same time tomorrow". Walk off the lit end, and you wake on the bench under his coat.
- **Simplest:** six lamps with a state each (lit, dipping, out), a timer, a bench that speeds the clock. The Hollow is one standing picture under whichever lamp is out, or a glow in the trees. *In the table now:* the same evening in touches, one after another, and it can't be missed.
- **For whoever finds it too much:** the Fear setting keeps it to two dips, and Dunn offers to do the far end himself, whistling.

### Chapter 9 · The train that's there (all of it) ●
The No. 9 is built and it plays: 190 cars, six days, six nights. The table is a coat on top of it. It asks for the three small words above, and for two things that go with them:

- **The day** is the built day, with its bells and meals. Its toasts can stay; the roll call is in the talk box now (`ch9_roll_1` to `_6`, a touch at your berth), so the built one, with its "{Title} Marsh", goes quiet.
- **The nights** are the built nights, whole: every rule, every checkpoint. The table only says what tonight's is, in one line, and waits for morning (`until {"trip": [n]}`). Nothing in it can be missed for good: whatever a player didn't get to by day comes to them (the hamper outside the berth, the page on the bunk).
- **Sitting it out.** Berth four, from ten to half past five: the night at four times the speed, and nothing finds you.
- **The people aboard are people to the engine:** Rook, Emmanuel, Hester, Jean, Winifred, Bastien, Lyman, Thrale, Bellweather, Rand, Horace, Stroud, Gedge, Hargis, Fell. Then they say their day's line (`d1` to `d6`) when you talk to them, and `wait` works. *In the table now:* their scenes are touches at the spot where they are, so none of it waits for this.
- **Rooms.** `n9n_third`, `n9n_sleeper`, `n9n_dining`, `n9n_lounge`, `n9n_obs`; `n9n_u3` is the baggage car, `n9n_u4` the mail, `n9n_u115` Boxcar 4409, made when you come to them.

### Chapter 9 · Sorting (`ch9_mail`) ○
- **You do:** read the address, throw it in its slot. Eleven slots, and a hamper on the floor. It speeds up. Then there's a hand you know, and it stops.
- **When it goes wrong:** a letter in the wrong slot. Emmanuel moves it without a word.
- **Simplest:** four slots, twelve letters, a swipe or an arrow for each. *In the table now:* five touches, each with its town on.

### Chapter 9 · The Unlit Halt (`ch9_night_4`) ●
- **You do:** out along the line, a knot every ten feet; thirty feet of platform, a post, a bench; one blast, and back, hand over hand, with something tall keeping pace inside the lit windows.
- **When it goes wrong:** late, and Emmanuel's got hold of the line, and he pulls.
- **Simplest:** one outdoor strip, dark, forty paces long, and two sounds. *In the table now:* the scene, two touches, the words.

### Chapter 9 · The Rounds (`ch9_night_5`) ○
- **You do:** get three people to the galley ahead of a man with a punch: tap back to one, hold out a humbug to one, carry an urn for the third.
- **When it goes wrong:** he meets you, and walks you to your berth. You've lost two minutes. Whoever you didn't reach is in 4409 in the morning with a blanket on.
- **Simplest:** the built night, with these three touches in it, and the three taps as three touches in time. *In the table now:* that, without the clock.

### Chapter 9 · Corn on a doorstep (`ch9_night_6`) ○
- **You do:** put it down. It stops, sits, and looks at it, for four minutes. Once.
- **When it goes wrong:** you can only do it once.
- **Simplest:** a lure of the built kind that it never tires of for four minutes. *In the table now:* a touch, and the words.

### Chapter 10 · The Long Night (`ch10_night`) ●
- **You do:** six windows, a lamp in each, burning down. A flame leans over before it goes: fill it and it stands up. Caitlyn takes the one you point at. Tuck faces the side it's on. Six parts, each with one page of the notebook for its rule, a save at the start of each (`CH10.md` §5 has the table, with the clock).
- **When it goes wrong:** a window goes dark and there's a carved grin at it; leave it and that room's shut for the night, with a chair under the handle. Lose the kitchen: black, straw, a match, "I've got it", and it's an hour later. Never an ending.
- **Simplest that would still work:** three windows in the one room (lane side, yard side, the door), a lamp each with three heights of flame, and Tuck turning. Parts 2 to 5 as they are in the table. Part 6 is chapter 3's stare with "Yours" and "Mine" called out.
- *In the table now:* the whole night in six steps, with the clock held for each. It can be played to the end today, and nothing can be lost.
- **While it runs** (`{"step": ["ch10_night", 0, 6]}`): the usual night's knocks and visits stay away, the bed says *Not tonight*, and `Fear effects` low burns the lamps at half speed.
- **Sitting it out** is in the table: "Sit down with your back to it", from part 2 on, and Caitlyn does the rest up to the last hour.

### Chapter 11 · Days that wait ●
- **You do:** three days, and the board in the school window counts them, 3, 2, 1. The board doesn't go down till the day's one main thing is done. If you'd rather farm for a week at 2, it says 2 for a week.
- *In the table now:* all of it, with marks. The word it wants is `date`.
- **The nights are quiet**, from the church on: `{"done": "ch11_meeting"}` and no `ch12`: no walk, no prints, no knock. It's on its post, facing you.

### Chapter 11 · Forty poles (`ch11_poles`) ○
- **You do:** dig, and somebody drops a pole in and stamps it down. Then along again with the hooks. When the spade goes in, the rustling stops; when it comes out, it starts.
- **Simplest:** six touches, twice. *In the table now.* They're set out from the post, 2.6 to 5.2 paces south of it; if the ground there can't be stood on, give `the_acre` its own `peg1` to `peg6`.

### Chapter 11 · Everybody stands up (`ch11_35_church`) ○
- Between Quinn's line and the noise, up to three more people get a line, whoever's at six hearts, most hearts first (`ch11_and_these`, one row a person). *Simplest:* leave it out. *In the table now:* left out, and `mkscript.py` keeps the block.

### Chapter 12 · Everyday talk in the ring ●
- Outdoors after 19:48 the engine only lets people say the rows marked `dark`. On Harvest Night everybody's out, on purpose, saying names. *Simplest:* a table's own `when` words that come true count after dark too, before `dark` does. Chapter 12's are `ring` and `ring2`, and the epilogue's is `night`.

### Chapter 12 · Calling them home (`ch12_names`, `ch12_elias`) ●
- **You do:** hold the lantern up to the corn beside somebody. The page opens. They say what they've got to say. A stalk moves, and there's a pair of boots in the light. Then the next.
- **When it goes wrong:** lamps lean over, one, then two, never side by side unless you've let them. Fill one and it stands up. If two side by side are out, there's a side nobody's looking from, and the next time you look, it's three paces nearer whoever you like best. Light one and it stays where it's got to. If it reaches somebody, it's dusk, and you go on from the name you were at.
- **Simplest that would still work:** the ring is forty lights; the lamp that leans is the one in the table's next step ("Fill it"); nothing can go out. *In the table now:* exactly that. Seventeen people to call, with a lamp to fill between, the clock held, and nothing to lose.
- **Its voices** (`CH12.md` §5): it says one thing in the voice of whoever's coming, just before they do, and afterwards it hasn't got it. Never Edwin's or Ruth's: it doesn't use a child's voice. *Now:* three beats in words.
- **`Fear effects` low:** half as many lamps lean, it says nothing, and it doesn't leave its post. Holding **wait** between two names has Hollis do the lamps.
- **No walk, no knock, no prints** all night (`{"flag": "ch12"}` and not `{"done": "ch12_hollow"}`), and the bed says *Not tonight* from dusk.

### Chapter 12 · The other three ways (`ch12_big_can`, `ch12_train`, `end_taken`) ●
- At the post: one errand (**Read the names**, always lit), and beside it two things to touch, **Take up the lamp** and, with the big can, **Put a light to it**. Each asks, with "no" first. *In the table now:* all of it, and it works. The walker plays all three.
- The questions have to put the first answer under the finger, so a tap in a hurry is always "no".
- **The big can takes both hands**: nothing else can be carried or used while you've got it. *Now:* it's a flag, and only Hollis minds.
- **Without a light:** the lantern's hung on a hook at the corn's edge and you go in a row at a time, with a smaller light behind you each time. *Now:* five touches at `the_acre.post` +8.6 to +13 east. Touching the lantern again takes it down, and says so. If the ground there can't be stood on, the corn wants its own `row1` to `row4`.

### The endings · What's kept, and what isn't ●
- `ch13.json` is four small errands, and only the one you've earned is ever given: `keeper`, `burning` and `train12` are flags set by a yes in chapter 12, and Harvest Home is `ch12_tea` done.
- **Go back to dusk** has to put those flags back as well. A save written at dusk hasn't got them, so loading it is enough.
- After the Keeper the lamp, the share, the walk at night and everything else go on as in chapter 11, every night. It's facing you, and it's got your lantern. Chapter 13 has one line each for thirteen people (`kept_on`); on other days they fall back on the game's own talk. *Better:* the `day`, `evening` and `rain` rows of chapter 4.
- **Going on from the Burning or the Last Train** is the letter (`ep_letter_in`), straight away: no epilogue.

### The epilogue · Five days that wait ●
- The page turns on the first morning; the train is any day after that; the cup is the fifth morning, or the morning after you've seen the train off, if that's later. Grandpa stays till then. Nothing in it can be missed by being slow. What's still open when the cup comes (the grave, the hill, the step) is closed: they've done it without you.
- **The nights are only dark.** From `ch12_hollow` on: no walk, no knock, no prints, no share, no oil to run out, no Fear bar. The lamp and the stone can still be used, and nobody asks.

### The epilogue · Playing on ●
- After the credits it's the farm, for good (`EPILOGUE.md` §5): real months from November, everybody home, the hill to plant on, the No. 9 by day, `mending.js`'s seven jobs with their new words, the board's jobs. The table has the first errands of it and 334 everyday lines for all the seasons (`winter`, `spring`, `summer`, `fall`, `night`).
- **○ The chair at the Lantern** (*Tell the lake · the bell · the fog · the house · the train*): plays a night again from a copy: nothing spent, nothing lost. Never the last night, and never one with a child in it. *Simplest:* leave it out.
- **○ Corwin away nine days:** Wes does his pumps. *Now:* he's still at the garage, and the errand counts the days.

## 5. Chapter 4, in the order it's needed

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
| ○ | Ruth's room open from then on (flag `ruthdoor`; `homes3.js` wants four hearts). Its words are changed already (`words3.js`) | room | the same | the curtain is at the back of Agnes's front room |
| ● | `ch4_dream`: the bare post, a coat and a straw hat from behind | cutscene | `ch4_the_corn` | the words |
| ○ | `ch4_brass`: the lamp on the anvil, Gideon looking at the window | cutscene | `ch4_lamp_brass` | the words |
| ○ | The window lamp in brass | prop | the same | the tin one |
| ○ | `ch4_car3`, two parts. The car goes west out of the picture, and comes up your lane from the house side | cutscene | `ch4_car_3` | the words, and the car standing in the two places |
| ○ | `ch4_land` | cutscene | `ch4_land_office` | the words |
| ○ | The lake's north shore laid out for the dance: lanterns on lines, a fiddle, the floor Nell built; paper lanterns on the water with their reflections drawn on their own, because there's one more of them | place | `ch4_lantern_dance` | the dock as it is. The table turns off the dance in the square on the 21st |
| ○ | `ch4_dance_open`: the children float theirs in daylight and walk home in a line, before six | cutscene | the same | the words |
| ○ | The Hollow Fair: the crow shoot is right as it is (sixteen stones, tin crows, and a white tin hen you mustn't hit). The card tent stands empty (*BACK WHEN THERE'S A BRIDGE*), and Hollis runs the shoot | place | `ch4_fair` | today's fair |
| ● | `ch4_19_hale` (cut 19): the church at seven in the evening, two candles, the vestry door, his hand over the key | cutscene | `ch4_hale` | the words |
| ● | `ch4_20_bell` (cut 20): Main Street from above at night, every porch lit, every curtain shut. This shot comes back in chapter 12 | cutscene | `ch4_bell` | the words |
| ○ | One white sheet on the corkboard, dead straight, and the tape on the shelf under it. They stay from now on; chapter 11 uses them | prop | `ch4_three_ways` | the words |

**The Hollow, in chapter 4:** standing, very small, seen from above, its candle lit, in one gap between two lights and then in the next. And the ends of two thin sticks at the edge of Agnes's light, nothing above them. Both are the standing pose that's there, cut small. It's never drawn moving.

**Sounds:** the bell far off; a tape coming off a roll; curtain rings, all at once; an engine going away west and coming back from the wrong side; a dog digging at a floorboard.

## 6. Chapter 5, in the order it's needed

| | What | Kind | For | Until then |
|---|---|---|---|---|
| ● | The bridge in three states, and people on the far bank in the same picture. Only the finished one can be walked over | place | `ch5_bridge` | `val3Bridge(n)` has the states |
| ○ | Two pines behind the house with a chalk mark on, and their stumps after | prop | `ch5_beam` | two of today's pines |
| ○ | The tow truck at the river, its cable out over the water | prop | `ch5_bridge` | `towtruck.png`, standing |
| ○ | A flowerpot on a rope, and a basket with a cloth on, crossing the river hand over hand | cutscene | `ch5_bridge_pie` | the words |
| ● | `ch5_21_welcome` (cut 21): new planks from above, the last gap, the street up to the chapel with every lamp lit in daylight, Tess, Quinn and Vera at the end of the planks | cutscene | `ch5_welcome` | the words |
| ● | Faces, six each: Tess, Hob, Lyle, Vera, Quinn, Moss, Ada | portraits | from `ch5_welcome` on | today's |
| ○ | Everybody of Wickham about, once the bridge is up, in every chapter from here | place | the same | the table's hours |
| ○ | Travel. The farm to the bridge is two and a half hours on foot; Hob's cart goes past your gate at nine and comes back at five | play | every day in Wickham | the script's `to` brings you home after the long nights |
| ● | Wickham's lamps count as light at night, like the farm's posts | rule | `ch5_ring` | the walk's in the script, not on foot |
| ○ | The Lantern's kitchen with the crock in it, and your room upstairs: a bed, a chest, the press (bench `press`) | rooms | `ch5_brew`, `ch5_press`, sleeping there | `home_harlow`, and the crock's the linen trunk |
| ● | `ch5_tess_voice`: the ferry stage at dusk, Tess up the ladder with her back to the river | cutscene | `ch5_inn` | the words |
| ○ | The print shop: the press, the drawers of type, two words tied up with string, backwards | room | `ch5_press` | its door |
| ○ | A second notice board, on the chapel door, for the Wickham jobs | board | six of the jobs | they're on Coyle's corkboard |
| ○ | `ch5_cough`: the surgery | cutscene | `ch5_polite_door` | the words |
| ● | `ch5_tower`, `ch5_tower_after`: a small round room, a rope, slats, one ring in the soot of the ceiling | cutscene, room | `ch5_ring` | the words, at the chapel's step |
| ● | **Greyfield without the children's things.** `rg_dorm` has a doll's cot, a cradle, a rocking horse and small pegs in it. In this story only grown-ups were ever sent there. It wants: the hall and a brass plate where the handle would be; the waiting room, seventy-two hooks and a round clock stopped at two; the supper room laid for twelve, with one chair pulled out; the office with its ticket window; the linen room; twelve beds upstairs | room | `ch5_greyfield` | the same room, touched in six places; its words are changed already |
| ● | `ch5_22_register` (cut 22): a tall book on a counter, five ruled columns, and a stamp. The square of sun moves across it | cutscene | the same | the words |
| ● | Eleven steps, a passage with three hollows in the wall, the door to the boards | room | `ch5_cellar` | six touches in `rg_dorm` |
| ● | `ch5_lanterns` (the card): every lamp in Wickham on the boardwalk, and Dr Ashby at the back in his slippers, up to his ankles | cutscene | the same | the words |
| ○ | `ch5_shoe_bag`: Ada's step, a bag, a shoe that's been mended | cutscene | `ch5_shoe` | the words |
| ○ | `ch5_sixty_nine`: the cellar steps at Coyle's, a fresh sheet, ruled | cutscene | the same | the words |
| ○ | `ch5_not_asking`: Caitlyn's back | cutscene | the same | the words |
| ○ | Two gifts: `gift_tag` (*M. & N. 44*, on a string, on the window lamp's handle, the lamp lit), `gift_pencil` (on the kitchen chair, sharpened) | gifts (`GF3_LIST`) | their errands | the errands wait |
| ○ | Tuck, muddy, on a step that isn't yours, a bit of chewed string on his collar | prop, pose | `ch5_tuck_fetches` | the Tuck that's there |

**The Hollow, in chapter 5:** never seen. A small steady light between the reeds, low down; the same light behind a painted pane, going along. No new pose.

**The count.** The posters in chapter 4 and the register have to agree: sixty-nine in the Company's book (three of the seventy-two walked out), thirty-one after it, a hundred.

**Sounds:** Wickham's bell, near, and a mile off, struck well, tired, and badly; frogs, and frogs stopping; a round clock starting up; a shutter coming down slowly; two sticks on bare boards behind a door; a voice across water, and the very same voice again, breath and all; a man reading a list.

## 7. Chapter 6, in the order it's needed

| | What | Kind | For | Until then |
|---|---|---|---|---|
| ○ | Otto's bench on the end of his dock with its back to the water, a bucket beside it; the bench turned round after `ch6_otto_boat` | prop | `ch6_page` | he stands on the dock |
| ● | `ch6_otto_tells`: the bucket from above. For one frame, somebody a head taller behind your shoulder | cutscene | the same | the words |
| ● | Nan's boathouse: the front (a nail by the door for her papers; a rail with thirty-nine floats on it and one bare nail) and the loft (two bunks, a ladder, a hatch, Finn's shelf: a doorknob, a hinge, a spoon, a boot, half a plate with half a bird on) | place, room | from `ch6_nan` on | `black_lake`'s house; `home_pike` |
| ○ | Faces, six each: Nan and Finn | portraits | the same | today's |
| ○ | A line, a hundred foot of it, from the boathouse along the shore, Finn on the end | prop | `ch6_rope` | he stands there |
| ○ | `ch6_glass_pour`, two parts: the crucible, white; Gideon's eye through the new glass | cutscene | `ch6_glass` | the words |
| ○ | The storm lamp in your window | prop | the same | the one that's there |
| ○ | The reed bed | prop | `ch6_reeds` | the shore |
| ○ | The boat, and the red and white buoy | prop | `ch6_otto_boat` | the end of the dock |
| ● | **The lake with a street under it.** Two levels of water, two feet apart. Six dry places in a line once it's down (the mill, the baker's, two chimneys, the inn, the lych-gate), then the spire with its ball and a hole in the slates; a road sign, LOWER MARROW · DRIVE SLOW; a weathercock | place | `ch6_dam` on | the words |
| ○ | The dam: a walkway, a wheel on a post, a brass plate. Corwin's pump with a calendar in the window | place | the same | the mark `dam`; the wheel isn't drawn |
| ● | `ch6_row`, two parts; `ch6_23_spire` (cut 23): straight down the side of a steeple into dark water | cutscene | `ch6_row_out`, `ch6_spire` | the words |
| ● | Six long windows, red and blue and yellow, lighting up one after another a hundred foot down. One stays lit for the rest of the game, seen from the dock after dusk | place | `ch6_spire` on | the words, and a line at the dock |
| ● | `ch6_24_bell` (cut 24): the bell, and one round ring going out over all the stars | cutscene | `ch6_row_home` | the words |
| ● | `ch6_towel` (the card): Caitlyn on the end of the dock in her good coat, a lantern held up, a towel | cutscene | the same | the words |
| ○ | `ch6_tin`: a tin on a bench, four people round it; the book, and its fourth column | cutscene | the same | the words |
| ○ | `ch6_twelve`: the counter, and page six: a duck, and the same duck upside down, waving | cutscene, page | the same | the words |
| ○ | `ch6_silence`: an empty church, the front pew | cutscene | the same | the words |
| ○ | Your own window, upside down in the water at dusk, off the end of Nan's dock. Lit, shaking or dark, as your lamp is | prop | `ch6_loft` on | a line at the dock (it says lit or dark) |
| ○ | Two gifts: `gift_float` (red and white, in the toe of your left boot), `gift_corer` (in the pocket of the coat on the hook) | gifts (`GF3_LIST`) | their errands | the errands wait |

**The Hollow, in chapter 6:** two drawings that must never be one. The standing pose, small, on a roof, its candle lit. And its reflection, upside down, in five places along the roofs; once it's stopped, and bent, with its hands on its knees, looking up. The standing one never moves. Between two places the reflection isn't drawn walking either: it's in one, and then in the next.

**Sounds:** oars, dripping; the wind stopping; line running over wood; solder tearing; a small clean note off new glass; a dock board, and then the next one; a bell under water, felt first, a shade flat. No music from the bell to the dock.

## 8. Chapter 7, in the order it's needed

| | What | Kind | For | Until then |
|---|---|---|---|---|
| ● | The rockfall in four sizes: whole; split, with a chalk line and six wedges in it; propped, eight timbers; gone, with steps going up into spray, and ten of them missing near the top | place | `ch7_rockfall` | the fall that's there, whole or gone |
| ○ | Wedges, props, a heap that gets smaller by itself if you leave it to Maud | props | the same | nothing drawn |
| ○ | Maud's hut to go into: a stove, two bunks, a slab for a table, nineteen stones along the window ledge (Gerald's the nineteenth), a nail by the door and a wall that's half an inch out | room | `ch7_hut`, the bob, every night up there | its step, and the words |
| ○ | A stone bench beside the hut, to square a stone at | prop | `ch7_slate` | a touch by the step |
| ○ | `ch7_potatoes`' ledger page: two entries in two inks, and a drawing of a tall stone with a line ruled two-thirds of the way down | close-up | `ch7_hut` | the words |
| ○ | The way behind the water: a wet ledge, pencil on the wall at an old man's shoulder, a walking stick stood in the last corner | place | `ch7_behind` | the rock beside the falls, four touches |
| ● | `ch7_25_plateau` (cut 25): **the painted valley.** The town, the river, the lake with one bright dot of steeple, the corn going over in the wind; the roads, bending, a wheel; a bare round hill at the hub with a post on it, thin as a pin; a bright thread round the rim and a scrap of smoke on it. The same painting comes back in the epilogue | cutscene | `ch7_lookout` | the words |
| ● | Nine footings about the stone, each a doorstep with a name cut in it, a hearth laid (sticks, crossways, a twist of newspaper) or lit, and its one thing to see: a flour jar, a slate, a door bar, eight flat stones, a notched post, a boat in frame, a chisel, a planed plank | place | `ch7_nine_houses`, `ch7_fog` | the nine chimneys that are there; the words |
| ● | Josiah's: the biggest hearth, J.H. and M.H. (nearly worn away), a clean tall shape on a sooty wall with two small burnt rings under it, a shelf with a jar | place | the same | the hearthstone that's there |
| ○ | A burnt oak, forty crows in it, and the same oak with none | prop | the lookout on | the words |
| ● | The old stone, half as tall again as you, narrow at the top, black, with deep square letters; and with a hole dug at its foot. (The one that's there now says *nine names, a tenth chiselled out*: that line belongs to today's story, and mustn't show in the rebuild) | place | `ch7_covenant` | the memorial that's there |
| ● | `ch7_crows`: Josiah's doorstep from inside; the oak, half the oak, white | cutscene | `ch7_fog` | the words |
| ● | `ch7_26_covenant` (cut 26), two parts: the stone by firelight, line by line, and a yellow smudge in the white behind it; then the last three lines, and the coat at the edge of the fire with its candle gone down to a blue bead | cutscene | `ch7_covenant` | the words |
| ● | `ch7_down` (the card): Maud in the hole with her palm on the stone; then the lookout at dusk, and every door in the valley open | cutscene | `ch7_down` | the words |
| ○ | Nine smokes on the plateau, seen from the square, from then on | place | after `ch7_fog` | a line in the square |
| ○ | `ch7_page_seven`: the rubbing on the counter with a tin on each corner; page seven, grey edge to edge with a small arrow | cutscene, page | `ch7_page_seven` | the words |
| ○ | The cabin's hearth in two states: brick, slate. And banked: grey with one red eye | prop | `ch7_slate` on | the stove that's there |
| ○ | Your window from the lookout after dusk, one yellow grain: steady, blinking on its last night, or out, and then there's one on the hill behind the house | prop | `ch7_lookout` on | a line at the lookout |
| ○ | A row of Josiah's pumpkins, very good ones, each with one rib that's a bit flat | prop | `ch7_lanterns` | the field's own |
| ○ | Two gifts: `gift_bob` (a mason's plumb line from the beam over your bed, not swinging), `gift_bell` (a cowbell on Tuck, who's delighted) | gifts (`GF3_LIST`) | their errands | the errands wait |
| ○ | Faces, six each: Maud; Silas laughing | portraits | from `ch7_page` | today's |

**The Hollow, in chapter 7:** in white, a coat with no edges and a soft yellow hole where its head is. Standing in a doorway; standing with one bone hand flat on Hale's plank; standing at the stone with its head on one side; the same with its candle blue. Four drawings, no walk.

**Sounds:** a rock saying yes; props creaking; forty crows, and then not; the falls shut off like a door, and let back in; three knocks, and two, dull; one stick on ash, and the other; a pick on slate; a crayon; a cowbell, G.

## 9. Chapter 8, in the order it's needed

| | What | Kind | For | Until then |
|---|---|---|---|---|
| ○ | Everett's list of eleven, very small, a space beside each | close-up | `ch8_eleven` | the words |
| ● | Dunn's car: parked outside the station, at your gate at night with its lights on; and from inside, through the windshield, his hands at ten and two | prop, cutscene picture | `ch8_the_car`, `ch8_the_drive` | he stands outside the station; the words |
| ○ | `ch8_the_drawer`: three bags side by side, the smallest red with a bear on it, a sleeve sticking out | cutscene | `ch8_four_times` | the words |
| ● | The rim road: nine bends, a white-topped post at each; the Company gate, shut and open (outward), a padlock with DUNN on. One extra post, tall, once | place | `ch8_the_gate`, the drive | the gate that's there |
| ● | **Marrow Halt:** a platform with six lamps in a row (lit, dipping, out), from the station house to the signal; a fresh-painted board; a long bench and its sign; a ticket window; a clock stopped at two; a signal box up a stair, with a lever as tall as you, a brass bell and a button; a signal with an arm (up, down), a ladder of eleven rungs, a lamp on it with no glass and a scrap of pink wool tied round the bracket; and the same lamp lit, red | place | `ch8_the_halt` to `ch8_train` | the platform that's there, three lamps |
| ○ | The station house to go into: a stove, a drawer under the lamps | room | `ch8_the_halt` | a touch at its door |
| ○ | Harlan's notebook, one spread | close-up | the same | the words |
| ○ | `ch8_red_glass`, two parts: Pastor Hale up a ladder in his shirtsleeves, looking round; a red patch on the floor, and then a plain one. The church window with one pane out, from then to chapter 11 | cutscene, place | `ch8_red_glass` | the words |
| ○ | `ch8_and_bearer`: the ticket, close, and two words in brown ink | close-up | `ch8_bearer` | the words |
| ○ | A gift: `gift_ribbon`, in your own shut hand when you wake (`ch8_gift_ribbon`, two parts). And a blue bow round the handle of Agnes's porch lamp, for good | gift (`GF3_LIST`), prop | `ch8_gift_ribbon` | the errand waits |
| ○ | A heap of things on your step: line, a bell, a pie in a cloth, socks | prop | `ch8_things` | sacks |
| ○ | `ch8_the_bag`: Wes on the step; an office door open two inches with a hat in the gap | cutscene | `ch8_wes` | the words |
| ● | `ch8_every_evening`: the counter, bread, a ring of keys, a scrap of red wool held up to a window with the light coming through it | cutscene | `ch8_every_evening` | the words |
| ○ | The post facing the rim: from behind, by day | pose | `ch8_last_round` | a line |
| ○ | The case from your own hall, packed, on a bench | prop | `ch8_the_wait` | the words |
| ● | `ch8_27_the_nine` (cut 27), two parts: a pebble walking on a rail; trees going white from behind, trunk by trunk; the engine, much too big; wheels; a lit door. Then from the train: Dunn with his hat against his chest; six lamps put out one by one; headlights going down nine bends; a thread of lit windows along the rim, and one window on a hill | cutscene | `ch8_train` | the words |
| ● | **Conductor Rook:** sixty, a black coat brushed very clean, a cap with a wheel on, a lamp that throws light and no shadow. His breath doesn't show. Standing, `hold`, `give`, a hand to his cap | person, portrait | the same | the No. 9's conductor that's there |
| ○ | Faces, six each: Dunn, Hollis (one of them laughing), Hale, June, Lyle, Wes | portraits | the chapter | today's |

**The Hollow, in chapter 8:** a post at a bend with a coat on, gone by in a second; a yellow glow in the trees; standing under a dead lamp with its back to the rail; from above, at the edge, one hand up flat as if to shade its eyes. Four drawings, no walk.

**Sounds:** a signal arm dropping; a lock giving; a key on string; gravel; a radio that isn't on, being turned off; a small brass bell, two beats, one beat; a hum in a rail; iron going by, and going by; brakes, a long note; a bell from five miles down, one, two, three.

## 10. Chapter 9, in the order it's needed

| | What | Kind | For | Until then |
|---|---|---|---|---|
| ● | `ch9_28_berth` (cut 28): a door shutting by itself; a punch, and a round of card on a carpet; a dark corridor of curtains; a brass plate, **197**; four letters scratched in wood, lit from the side | cutscene | `ch9_aboard` | the words |
| ● | Your own berth, with its plate changed to 197, a panel with a slot behind it, the case on the rack and a clean shirt a day on the end of the bunk | place | all chapter | berth seven |
| ○ | Your ticket, from the bag, with one more punched letter each morning: H, HO, HOL… | close-up (`n9art.js` has the alphabet) | the roll calls | the words, on day 6 |
| ○ | A tray; a trolley with a second handle | props | `ch9_first_day`, `ch9_second_day` | the built trolley |
| ○ | Everett's sheet with its addresses going in | close-up | `ch9_eleven` | the words |
| ○ | Six drawings, in pencil, two to a page: a bridge and a house; corn and white stones; rock and a hut; a town with its lamps lit; boards on a bog; nine smokes. And the first again | pages | `ch9_window` | the words |
| ○ | The same six things outside the real windows, once a day each | place | the same | the built country |
| ● | `ch9_29_letters` (cut 29): letters flicked past; one stopped; a hamper full to the top; big round writing whose dots stop being circles; June's sack, full | cutscene | `ch9_mail` | the words |
| ○ | Three letters to read, in Eleanor's hand; her strip of six squares | close-ups | `ch9_panel` | the words |
| ● | `ch9_30_halt` (cut 30): a rear platform; frost; bright rails that bend, and brown rails that don't; one far yellow light; an old man walking away down them, one hand up | cutscene | `ch9_night_4` | the words |
| ○ | The Unlit Halt: a post with pink wool on, a bench, no lamp | place | the same | the words |
| ○ | The manifest: six columns, the last one *Answers to* | close-up | `ch9_night_5`; chapters 11, 12 | the words |
| ● | **The bridge at two in the morning:** a hill, a house, a lamp. Lit for five nights, dark on the sixth | place, one picture | every night; `ch9_night_6` | the words |
| ○ | Boxcar 4409 through a grille: a row of coach seats, sleepers with their hats on their knees and a blanket each, the thing from the night lying down asleep | one picture | `ch9_4409` | the words |
| ● | `ch9_31_ring` (cut 31): a red light past the glass; a board sliding in a letter at a time; hats on, and nobody moving; a little step; a porter's foot six inches off the ground; a face at every window; Dunn asleep on a bench | cutscene | `ch9_off` | the words |
| ○ | Faces, six each: Rook, Emmanuel, Hester, Jean, Lyman. One each: the other ten | portraits | the chapter | theirs from the train, or none |

**The one on the train** isn't the Hollow, and it's built. One new pose for it: lying down with its chin on its hands. **The Hollow** isn't aboard at all.

**Sounds:** a punch, three clicks; a pencil; eight bars of a hymn; a song about a boat, through a door; a whistle through somebody's teeth; one blast, two blasts; brakes; three strokes from five miles down.

## 11. Chapter 10, in the order it's needed

The chapter's card belongs to first light, but the chapter goes on after it (breakfast, the letters, Everett's sheet), so the card is the staged scene's own, and the table turns the chapter at `ch10_addresses`. Till cut 33 is staged, the card comes there too.

| | What | Kind | For | Until then |
|---|---|---|---|---|
| ● | `ch10_32_post` (cut 32): Caitlyn behind the counter with her hands flat; Tobias on a stair with a tooth in a jar; a boy turning pages by the corner; a page torn along a ruler; a bare post at dusk | cutscene | `ch10_store` | the words |
| ● | The hill without it: the post, the crossbar, a rope in a bow, all day, until first light. Then it's back, head down | place, creature | `ch10_yard` | it's on its post, and the words say it isn't |
| ○ | Sheriff Dunn's car at `marrow_halt` | prop | `ch10_store` | the words |
| ○ | Boxes stacked in the barn, with labels; a hose out of the shed door | props | `ch10_yard` | the words |
| ○ | Two marks in the frost on your step | prop | a look | the words |
| ○ | A washing line with one shirt too many, gray, patched with corn silk | prop | `ch10_list` | chapter 3's sheet |
| ○ | Everett's list, in crayon, with boxes to tick | close-up | the same | the goal lines |
| ○ | Two chairs at a window; a towel at a door; a cloth on a kettle; an armful of wood | props, indoors | the same | the words |
| ○ | A crate of oil; a rolling pin | props | `ch10_five` | the words |
| ● | A lamp in every window, seen from outside and in | place | `ch10_five`, `ch10_night` | the one window |
| ● | Its face at your window: lit from inside, close, one eye bigger than the other | creature, still | `ch10_night`, parts 1, 5 and 6 | chapter 3's |
| ○ | The room mirrored in black glass, with the door open in it | effect | part 3 | the words |
| ○ | Fog that comes in under a door, knee high | effect | part 4 | the words |
| ○ | `ch10_rhyme`, `ch10_counter`: the store full of lamps, blankets on the floor, a boy on a counter in his socks, forty people on a porch | two short scenes | the same | the words |
| ● | `ch10_33_first_light` (cut 33): two backs and one small flame; lights coming up out of a dip in the lane, one at a time; from above, a ring closing six feet apart; the sky going pink; the scarecrow on its post. **And the card** | cutscene | `ch10_first_light` | the words |
| ● | Thirteen people in your yard at breakfast with their lamps lit in daylight; Agnes with no shoes; Hale at the gate | cast (in the table) | `ch10_eggs` | they're there; no plates |
| ● | `ch10_34_letters` (cut 34): the shop floor by one lamp, letters all round Caitlyn like a skirt; two boys on a stair with a hanky | cutscene | `ch10_her_letters` | the words |
| ○ | Eleven stamps in a row | prop | `ch10_addresses` | the words |

**The Hollow:** off its post from the start of the chapter until first light. By night: at the glass (still), by the well (still, from above). Never seen between. By day: nowhere. **Its voice** is only ever things people really said, no child among them; Caitlyn's sister was eighteen.

**Sounds:** a flame leaning over; chimes on four sides; a stick on a door; paper in a man's voice; a bell a long way off, twice and once more; forty wicks turned up, one after another; a rooster, late; a thumb under a flap; an organ, much too fast.

## 12. Chapter 11, in the order it's needed

| | What | Kind | For | Until then |
|---|---|---|---|---|
| ● | The Acre's corn, black: standing, dry, to the last row | place | `ch11_black`, to the end of ch 12 | the corn as it is, and the words say black |
| ● | The school window, with a figure the width of the wall: 3, 2, 1, wiped | place, close-up | every day of it | the words |
| ○ | A notice with a ruled border; four pinholes and a daisy after | prop | `ch11_notice` | the words |
| ○ | Chairs along the walls of the church, and one at the front by itself | props, indoors | `ch11_chairs` | the words |
| ● | `ch11_35_church` (cut 35): the church full, two towns; a square of plain daylight on the third pew and a boy standing in it; ten people getting up, one at a time, each close; then all of them; an organ lid; a hat on a table; a book put in your hands | cutscene, the big one | `ch11_meeting` | the words |
| ● | The Book of Names, open: a year to a line, two hands' writing, thirty blank, one in pencil | close-up | `ch11_last_line`; ch 12 | the words |
| ○ | `ch11_last_line`: a small vestry; a boy holding out an eraser; a line going, from the last letter to the first | scene | the same | the words |
| ● | A ring of poles round the hill, new, with hooks; a gray post beside every third, with a number scratched on its hook. After `ch11_poles` they're there for good | place | `ch11_poles`; ch 12 | the words |
| ○ | `ch11_gray_posts`: two posts, close; people stopped along a row; Agnes reaching up with a lamp | scene | the same | the words |
| ● | Lamps down the six tables in the square, all sorts, a name on every handle | props | `ch11_oil` | the empty tables |
| ○ | A cloth, plates and cups down the same tables, afterwards. WELCOME HOME across the street | props | `ch11_places` | the words |
| ○ | A page with one name on it, big | close-up | `ch11_whose` | the words |
| ○ | Grandpa's lantern: a dent the shape of a knee | item, prop | `ch11_lantern`; ch 12 | the lantern |
| ○ | A ladder in the church; a plain pane in a colored window | place | `ch11_red`, and cut 35 | the words |
| ○ | `ch11_the_night_before`: two bowls, one lamp, a window with its shutters open; at the door of whoever you're walking out with | scene | `ch11_evening` | the porch |

**The Hollow:** on its post, all three days and nights, tied at the wrists, always facing you, and always already facing you when it comes into sight. It isn't drawn turning.

**Sounds:** dry corn, with no wind, that stops when you dig; a cough; a pew; an organ that stops in the middle of a bar; its lid; a churchful of people getting up; an eraser; a pole going into a hole.

## 13. Chapter 12, in the order it's needed

| | What | Kind | For | Until then |
|---|---|---|---|---|
| ○ | `ch12_the_first_page`: a counter, brown paper, a list of instructions with numbers | scene, small | `ch12_notebook` | the words |
| ○ | Everett's notebook: the first page; the twelve in old letters; a last page with one name; after it a blank one, with one small line | close-ups | from `ch12_notebook` on | the words |
| ○ | `ch12_the_door`: a store with twenty heads in it, a door shutting, two bolts and a third, light round the edge of it like an oven | scene | `ch12_see_in` | the words |
| ● | Forty people at forty lamps in a ring, a face at each; the gap facing the house. The table stands eighteen of them by name, from `the_acre.post` out to six and a half paces; the rest are a crowd | place, people | `ch12_ring` to `ch12_hollow` | the eighteen, and the poles from ch 11 |
| ● | `ch12_36_ring` (cut 36): one lamp, the next, the next; then **back, and back**: porches, river, bridge, Wickham, all lit; then every face looking at you, and at the gap | cutscene, the big one | the end of `ch12_ring` | the words |
| ● | It, on its post, untied, as tall as you are: close, and from below, four feet away | close-up | `ch12_before_you` | the one that's on the post |
| ● | `ch12_37_first` (cut 37): a stalk moved aside, a long way in; then the next; boots in the light; a blue coat a button short; June with a cap she can't lift, and then can | cutscene | `ch12_names` | the words |
| ● | The people who come home: Amos, Walter, Nils, Harlan, Roy, Jory, Hettie, Saul, Marian, Edwin (10) and Ruth (9), Tam Arkle, Silence, Job, Mercy, Elias. Standing, walking, facing. The clothes are the year they went; straw in their hair; **nobody's hurt, and the two children are just as they were that afternoon** | people | `ch12_names`, and in town for good afterwards | the words |
| ○ | `ch12_37_abel` to `_cora`: nine short ones, each two people and a thing: a whistle, glasses, a pencil, a float, a corer, a plumb bob, a cow bell, a marble | scenes, one framing for all | the same | the words |
| ○ | `ch12_37_strangers`: a bedsheet with letters as big as your hand, a lamp behind it, two people holding it up; a long thin man with a whip in his belt; then a crowd coming, all sorts, all years | cutscene | the same | the words |
| ○ | A dozen strangers in old clothes that can be mixed; eight or nine founders in gray | people | the same, and the breakfast | nobody |
| ● | `ch12_37_twelve`, `ch12_37_ruth`: a slap and a collar put straight; two men the same size; a small girl with her back turned, a blue ribbon, and an old hand tying it | cutscene | the end of `ch12_names` | the words |
| ● | `ch12_37_elias` and `/2`: chapter 4's straight row again, thirty paces, hooks both sides; a man at the foot of a bare post counting on his fingers; Tuck, at a run; a hat | cutscene | `ch12_elias` | the words |
| ● | `ch12_38_hollow` (cut 38), **six still pictures, and only the straw moves**: at the post with one shoulder gone; tipped forward; the candle out and a thread of smoke; the pumpkin caved in, as on a step in November; a coat on a stick with the straw going up; the corn lying down, from the post outward, to the trees; then stars | cutscene, the big one | `ch12_hollow` | the words |
| ● | The Acre with its corn lying flat, all pointing outward, and a bare post | place | from `ch12_hollow` on | the field |
| ● | The Deep Corn lying down: a meadow with a row of old posts across it | place | the same, for good | the corn |
| ● | `ch12_37_dawn`: a door with three bolts; Everett in it; a long table down the whole street, and the sun behind it; a crowd who don’t like to come any further; a small girl getting down off a bench | cutscene | `ch12_main_street` | the words |
| ○ | The table laid and full, coats over chairs, both neon signs on an extension cord | place | the same | the tables from ch 11 |
| ● | `ch12_tea`: Grandpa at your door, wiping his feet; at the stove; at the table, with Tuck on both your feet. Every lamp in every window | cutscene, the last | `ch12_tea` | the words |
| ○ | The No. 9 standing at Marrow Halt with its doors open and one line lit on the timetable; Rook on the step; the ticket with no hole in it | place, close-up | `ch12_train` | the halt |
| ○ | `end_hollis_can`, `end_dunn_lane`, `end_rook_gate`, `end_no_light` | small scenes | the other ways | the words |
| ○ | `end_taken_scene`: rows, getting lighter; grown men and women with their backs to you, a hand's breadth apart; a space your size; a sheet on the corkboard with your name on it; then white | cutscene | `end_taken` | the words |
| ○ | The big can: two hands, LAMPS ONLY in crayon | prop, item | `ch12_big_can` | the words |

**Poses for it:** untied, facing you; the same with one shoulder gone; the same, tipped forward, a bead of candle; out, with smoke; caved in; a coat on a stick. All stills. It's never drawn going from one to the next.

## 14. The endings, in the order they're needed

| | What | Kind | For | Until then |
|---|---|---|---|---|
| ○ | A bracket on the post, rubbed bright, and his lantern on it | prop | `end_keeper` | the words |
| ○ | `end_keeper_scene`: a lantern going up; **its head, tipped forward, then lifted: two stills, a cut between**; forty lamps from above, turning round one at a time and going home down the hill | cutscene | the same | the words |
| ○ | `end_keeper_scene/2`: the window and the lane, framed as in the cold open, in the rain; you, old, at the lamp; Everett at forty, with a beard and a can; a drawer; one small light on the hill, answering | cutscene | the same | the words |
| ○ | `end_burning_scene/2`: a hill going up like a curtain, the sound after the light; it, in the fire, looking at you; gray ash, flat to the trees; Main Street at dusk with every porch lamp going out on its own, one by one, and one left. **Nobody's in the fire, and nothing's found** | cutscene | `end_burning` | the words |
| ○ | The Acre, gray and flat, with a hole where the post was | place | the same, if you go on | the field |
| ○ | `end_last_train_scene`: a seat and a window; the ring on the hill going past; the Unlit Halt; a track with one lamp a long way along it; a calendar page turning by itself; a blank sheet on the corkboard, dead straight | cutscene | `end_last_train` | the words |

**Who's drawn for these only:** you, old; Everett at forty. No other child is ever drawn grown.

## 15. The epilogue, in the order it's needed

| | What | Kind | For | Until then |
|---|---|---|---|---|
| ● | Snow on everything, from the first of November (`seasons.js` has winter: does it cover the new places?) | place | `ep_page`, and every winter | the words |
| ● | The calendar by the hooks: OCTOBER, with a hymn book's thickness of stubs over it; then NOVEMBER, a hill with snow on | close-up | `ep_page` | the words |
| ○ | `ep_39_page` (cut 39, part one): frost on the glass; breath; Tuck's one paw, and then a dog going round a white yard; people in nightclothes with their hands out | cutscene | the same | the words |
| ○ | `ep_her_letters`, `ep_first_bag`: a kitchen table and a pen; a counter with a slot in it and an empty crate | scenes | `ep_letter_out` | the words |
| ● | The No. 9 at Marrow Halt by day, doors open, snow on its roof; a lever by the line; a green light a long way off | place, prop | `ep_first_train` | the halt |
| ○ | The people off the train, on the platform by day: Emmanuel, Jean, Ada, Gedge, Hargis, Lyman, Hester; Rook with his punch put away; Harlan | people | the same | their lines are there |
| ● | `ep_39_train`: the painted view from the drive in, the very same, under snow, and a line of smoke that doesn't go round: it goes **straight out**, over the edge of the picture | cutscene, the big one | the end of `ep_first_train` | the words |
| ○ | The grave filled: new turf with a dent in it; a flat stone at your back door | place | `ep_silas` | the words |
| ● | The Acre as a field: plowed, then planted like any other; a bench for two at the top, with the road cut in it. What Everett's map says is on the hill (a tree, a pumpkin, a bench or nothing: `hill_tree`, `hill_pumpkin`, `hill_bench`, `hill_white`) | place, prop | `ep_with_grandpa`, `ep_map` | the words |
| ○ | `ep_only_dark`: two on a step with a dog across both, snow, porches coming on down the lane, and your window dark | scene | `ep_only_dark` | the words |
| ● | `ep_the_cup`: an empty chair pushed in; a cup with an E on it, steam; a coat and a hat on a hook; one line of boots across the snow to a gate, and after the gate just snow | cutscene | `ep_cup` | the words |
| ● | `ep_39_everybody`: fifteen short pictures (`EPILOGUE.md` §6), any of them left out if it isn't earned, with the credits over them | cutscene, the last | the same | the words |
| ○ | His hat, on you | clothes | after `ep_cup` | an item |
| ○ | Everett's finished map, for your wall, with a white hill | item, close-up | `ep_map` | the words |
| ○ | The back of the sign: COME BACK. (YOU CAN.) | place | `ep_hollis_drive` | the words |
| ○ | Main Street with bulbs on forty poles; the store's corkboard with silly notices | place | after the credits | the words |
| ○ | Everybody's winter clothes | people | every winter | their own |
| ○ | The ones who came home, with a house each and a day of their own | people | after the credits | nobody |

**It isn’t in the epilogue at all**, in any scene, poster, window or shadow.
