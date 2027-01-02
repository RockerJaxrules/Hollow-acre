# Everything that lies on the screen, drawn anew (decision 163)

One kit for all of it: `tools/ui3/` (`kit.py` the frames, buttons, slots and bars; `icons.py` the small pictures; `letters.py` the two letters; `screens.py` the
proofs over real pictures). Old farm joinery: walnut rails with four iron straps, Coyle's green for the painted title board, brass pins, paper for
whatever is read, and a lamp's light for the one thing that is chosen.

**Rules of the kit**
1. One kit pixel is one screen pixel at 1280x720 and at 390x844, and a whole number of them on every larger screen (never 1.16 or 1.25: that is what smears today's frames). The world's own pixel is the same size there.
2. A thing to pick stands on paper, light, so that a dark tool can be read; an empty place is dark. The chosen one is lit amber. Red is for the one button that does the thing, once a window; the open tab is paper; iron closes, always on the top right corner.
3. Letters: TEXT (capitals 10 px) for reading, BIG (the same letter, capitals 12) for reading on a wide screen, SIGN (capitals 13) for titles, prices and numbers. Text stands on a flat ground: paper or dark, never on grain.
4. In play the screen covers at most 11 % of the picture on a desktop and 20 % on a phone (the proofs: 7 and 19, 22 while a thumb is on the stick), and the middle stays free. The thumb's buttons never lie over a person, a prompt or a door (checks: S/hen).
5. Kept as they are: O hides both marks, the gate sign's fade, the fear faces beside the clock, every touch area (44 px at least), all words and keys.

**How it goes in:** `tools/ui3/mkskin.py` writes the pieces and the three letters (TrueType, one pixel a square, right only at 16 and 20 px) into `src/skin3art.js`; `src/skin3.js`, loaded last, lays them
over the game's own boxes as `border-image`. On for everybody with `?v3=1`; `?ui3=0` shows the old boxes, for comparing. **Around them (decision 175):** `src/title3.js` the title's three places (the valley on the first evening, Hollow Acre, the night road), another one each time, painted out of the game's own pictures and alive; `src/load3.html` (written by `tools/ui3/mkload.py` from `load3.js`) the loading screen, the drive with the bar of what has really come; `src/wait3.js` the new day's picture and the small car when a black lasts; `spr/v3/audio/title.json` and `menu.json` their music (`tools/ui3/music.py`). `tools/v3/test_title.js` watches all of it. The size is chosen in `sk3Size()`: the whole number of screen pixels nearest to the window. The face by the clock is the
head of the figure that walks the valley, doubled with its steps cut finer. In it so far: play, the shop and the talk box (`skin3.js`), every page of the bag and the map's windows (`skin3b.js`), benches, chests, the shipping bin and its slip, letters, sound, display, controller, questions, the words, pause and card of a scene (`skin3c.js`), playing with friends, the maker, the profiles, and everything that is met seldom: a tip, setting a thing down, decorating, death, the end of a chapter, the names at the end, fishing, signs and graves, the mirror, captions, the letters for a controller, whoever is at the gate (`skin3d.js`); nothing with the old letters or the old frame is left. `tools/v3/test_ui3.js` opens each at up to eleven sizes, and a watch in it goes over the whole page four times a second and fails on any old letter or old button it sees, also in a box that is made later: a new box gets its look in `skin3d.js` and a line in the test's list SELDOM. What comes up over play moves by whole steps and never grows, and what stands in the middle is put on a whole pixel the moment its words change. So "CSS" below
means: the same boxes, a new skin. "Pixels" means a canvas or a picture that has to be drawn again.

| Screen or piece | Drawn by | Today | Made new by |
|---|---|---|---|
| **In play** | | | |
| Clock, day, his or her face with the fear bar | `hud2.js`, `fear378.js`, `hudface2.js` | CSS box, face is pixels | small panel, `day` and weather pictures, SIGN for the hour; the face stays |
| Health, strength | `hud2.js` (`#stat #bars`) | CSS | `bar_red`, `bar_straw` with heart and loaf at the head |
| Lamp oil, water | `hud2.js` chips, `keep3.js` (`cLamp`) | CSS | `bar_lamp`, `bar_blue`, shown only while they matter |
| Coins and the small counts | `hud2.js` (`#inv .chip`) | CSS and a drawn coin | `coin` and TEXT on the small panel |
| Goal line | `story3.js`, `hud2.js` (`#objective`) | CSS | small panel, name in amber, one line, two on a phone |
| Hotbar | `farm.js`, `hud2.js` (`#hotbar`) | CSS frame, old and new pictures | `slot`, `slot_on`, `slot_empty`; the new tools at 32 px |
| Menu, act and use buttons, the stick | `hud2.js`, `tapact.js`, `head_src.html` (`#joy`) | CSS | `button`, `go`, the stick's ring and knob |
| Prompt over a thing | `actchip.js`, `tapact.js`, `field3.js` | CSS | `key_*` and TEXT on the small panel; on touch the hand |
| Toast, lines under the picture | `head_src.html` (`#toast`, `#subs`), `keep3.js` (canvas) | CSS and canvas | small panel; TEXT |
| O and S marks | `mark3.js` | pixels | stay (they go with the last old picture) |
| Words over a crop, a chest, a station | `field3.js`, `store3.js`, `bench3.js` | canvas | TEXT on the small panel |
| Mouse pointer | none, the browser's | none | `i_arrow`, `i_hand` |
| **The bag** | | | |
| Frame, tab row | `menu.js`, `menu366.js` | CSS, system signs | `panel`, `title`, `tab`, `tab_on` with seven pictures; Skills goes out (OLD_SYSTEMS 6) |
| Items | `econ.js` (`openBag`), `menu.js` | CSS | `slot` in rows, the page beside them on `sheet` |
| Social | `social.js`, `menu366.js`, `gifts3.js` | CSS and portraits | people on a tray, `heart`, half, empty |
| Map | `map366.js`, `mapx.js`, `mapmarks.js`, `mappop.js` | pixels | the paper map is its own work (Everett's map); frame, buttons, legend from the kit |
| Calendar | `menu.js`, `seasons.js` | CSS | `sheet` with 28 days, today lit, `moon`, a birthday, a fair |
| Order book (Journal) | `journal2.js`, `menu366.js`, `talk3.js` | CSS | Everett's ledger: `sheet` with a green cover, TEXT; done lines struck in pencil |
| Together | `accountui.js`, `coop.js`, `host.js` | CSS | rows on a tray, `button` |
| Settings, key list, controller | `settings367.js`, `gamepad361.js` | CSS | `tick`, `slider`, `key_*`, headings in SIGN |
| Saves | `save.js`, `savekeep.js`, `cloud.js` | CSS | three rows with day, coins and a small picture; `go` for the newest |
| **Counters** | | | |
| Shop | `shop3.js` | CSS | goods on shelves with paper tags, the thing you picked on a page |
| Benches | `bench3.js` | CSS | as the shop; what it needs as small slots, red where it lacks |
| Chests | `store3.js` | CSS | two fields of slots, the box's own wood on the title |
| Shipping bin, gifts, buildings to choose | `shipbin.js`, `gifts3.js`, `buildmode.js` | CSS | as the chests |
| **Talk and paper** | | | |
| Talk box and choices | `talk3.js`, `cut3.js` | CSS, bust is pixels | `panel` with `name` board, TEXT, choices on `button` with a lamp's mark; the bust keeps its place |
| Letters, notes, signs | `game.js` (`openNote`), `night3.js` | CSS paper | `sheet`, `fold`; signs on wood |
| Chapter card, the day's end, "A moment" | `story3.js` (`chCard`, `st3wait`, `st3black`), `chap3.js` (`cp3End`) | CSS | SIGN on black, a thin brass line, one small picture |
| Sleep card, morning | `sleep380.js`, `countsight.js` | CSS | `sheet` with the day's sums, `moon` and `sun` |
| **Around the game** | | | |
| Loading | `loader.html` | CSS | the lamp that fills, TEXT |
| Title | `head_src.html`, `titlefx.js` | CSS over the picture | name in its own drawn letters (not in this kit yet), buttons from the kit |
| Maker's frame and wardrobe | `wardui378.js`, `wardui2.js` | CSS | `panel`, `tab`, `slot`; its pictures are others' work |
| Pause, "Go on, Skip" in scenes | `cut3.js` (`cut3Pause`, `cut3Ctl`) | CSS | small panel, `button` |
| Asking twice, updates, errors | `save.js` (`askShade`), `update.js`, `account.js` | CSS | small panel, `go` and `button` |
| Small games' frames and gauges | `mg4core.js`, `mgpolish363.js`, `craftgames3.js`, `fish3.js` | CSS and canvas | `panel`, bars; the games themselves are another order |

**What is wrong today** (seen in the finished page): one box style for everything, so a goal, a shop and a warning look alike; frames of 6 to 8 px in one orange with no material; letters at 12, 13, 14, 15 and
17 px out of a letter made for 10 and 20, so their strokes come out uneven; dark tools on dark slots; a strip across the whole top of the picture; four sizes of icon pixel in one row; the phone's bag needs
three lines for eight tabs; Skills is still among them.

**Not part of the kit:** pictures of goods (they are being drawn as items), portraits, the map's drawing, the title's picture.
