# Old systems under the new game

Every system the rebuild (`?v3=1`) still runs from the old game, and what becomes of it. The old plot itself (meetings, omens, letters, night events) has its own list with a test: the table `OLD3` in `src/old3.js`.

- **Keep:** it is good and fits the new story. The reason is given.
- **Rebuild:** the player needs it, but not like this.
- **Remove:** the new story has no place for it. `src/out3.js` takes it out behind the switch; the old game keeps it.

**These verdicts are the ruling (decision 125).** What goes is only taken out behind the switch, one block each in `src/out3.js`, so that any of it can come back if it's missed: the shares, the bank and the branches above all.

What a player can reach was read from the running game, with the first evening behind you: every door, sign, counter and shop row.

## The ten worst

| # | System | What is wrong today | Verdict |
|---|---|---|---|
| 1 | **Weapons and armour** (`benches.js`, forge rows `sickle`, `machete`, `a_jacket`, `a_coat`, `a_mail`) | Gideon sells a machete for 240 and mail for 280. The story's rule is "You can't hurt it. You can only hold it" | **Remove** the fighting: the blades stay at the forge as tools, the coats at the sewing table as clothes, neither with a number |
| 2 | **"Is the Hollow bound?"** (`S.bound`, read 87 times in 38 files) | One old flag decides whether nights are dangerous, whether people sleep, and which lines they say. The new story never sets it, so nothing would change after its ending | **Rebuild:** one question, "what has the story reached", asked everywhere |
| 3 | **A friend in the new story** (`host.js`, `mpstory.js`) | On a shared farm only the old story moves on together. A friend on the other story is told so and sent home | **Rebuild:** one shared order book (STORY_V2 9.3) |
| 4 | **Shares, mortgages and a shop empire** (`bizx.js`, `bizgrow.js`, `empire.js`, `stores330.js`) | At the town hall you can buy shares in the town's shops, open branches with staff and borrow from a bank. A second game that has nothing to do with the lamp | **Remove** shares, branches, bank and staff. **Rebuild** "your own shop" as the promise STORY_V2 names |
| 5 | **Land for sale** (`land.js`, `land335.js`) | Fifteen fields at 1,100 to 8,350 coins, laid out for the old map | **Rebuild:** two or three pieces beside the farm, on the new map, by a promise from the land office |
| 6 | **Skill levels** (`skills.js`, `skillrecipes.js`) | They count in silence since the panel is gone, still have a "combat" skill that raises health, and still lock recipes by a level nobody can see | **Rebuild:** a recipe comes from the person who teaches it (SYSTEMS_V2 4). Then remove the levels |
| 7 | **Heart scenes and the wedding** (`hearts*.js`, `heartstage.js`, `romance*.js`, `spouse.js`) | Dozens of scenes written for the old plot, in old art. Two rings on sale, at 300 and at 220 | **Rebuild** person by person with the chapters; until then no old scene starts. One ring, one price |
| 8 | **The old lessons** (`tutorial.js`, `growguide.js`, `guides314.js`, `shoptut.js`) | A coach bubble and lesson chains beside the promises that teach the same things | **Remove** each lesson when its promise is in |
| 9 | **Fishing's catch bar** (`fish2.js` to `fish5.js`) | The old bar. Otto teaches "Wait for the third tug", and the bar has no tugs | **Rebuild** the bite; keep the fish, their hours and the rods |
| 10 | **The mine's floors** (`econ.js`, `mine2.js`) | Several Hollows walk its floors and are beaten with a club. It can't be reached in the new valley, but it's still in the save and the skills | **Remove** the floors and the fights. The quarry's seams with Maud take their place |

## The day and your body

| System | What it does | What the new game says | Verdict |
|---|---|---|---|
| Energy (`econ.js`) | Work costs energy, food and sleep bring it back | The Keeper pays with it: the top drops a little (STORY_V2) | **Keep:** the story uses it |
| Hunger | There is none in the old game either | "Hunger" is what the Hollow is | **Keep it out** |
| Health (`game.js`, `death.js`) | A second bar for being hurt; you can die | Being caught costs something else (`keep3.js`) | **Rebuild:** with no fights the bar has no job. Take it out with the weapons |
| Falling asleep outdoors (`game.js`; `story3.js` has its words) | You wake at home | Nobody is dragged home by the ankle | **Keep,** with the new words |
| Sleep until (`sleep380.js`) | You choose when to wake | | **Keep:** the owner asked for it |
| Clock and calendar (`game.js`, `seasons.js`) | A day of real minutes, always October while the story lasts | 31 days of October, Harvest Eve on the 31st | **Keep.** The seasons after the story wait for number 2 |
| Weather (`rain366.js`, `weather366.js`) | Rain, fog, storm | | **Keep** |
| The nerve behind the Fear bar (`mind.js`, `fear378.js`) | Still counts; shows and says nothing of its own | The Fear bar stays; the mind games don't | **Keep** the number, `keep3.js` reads it. The tricks are held by `old3.js` |

## The farm

| System | What it does | What the new game says | Verdict |
|---|---|---|---|
| Tilling, sowing, watering, picking (`farm.js`, `crops2.js`, `tapact.js`) | The field | Unchanged | **Keep:** the heart of the farm |
| Crop quality (`quality.js`) | Stars and a better price | | **Keep** |
| Sprinklers, greenhouse, coop (`sprink2.js`, `farm.js`) | Work that does itself | Promise chains with their teachers | **Keep;** they open by promises, not from Hollis's price list |
| Hired hands (`hands333.js`, `handshed.js`) | Paid workers do the field | Decision 117 | **Remove:** done in `out3.js`. The friends' cabins stay |
| Machines (`mach334.js`) | Engines, kerosene and grease | SYSTEMS_V2 names the tractor, the still, the keg and the press | **Keep** those four as promises. **Remove** the upkeep, fuel and grease |
| The tractor (`empire.js`) | Ploughs, drills and reaps; 2,400 coins and up | One of the promises | **Keep** the tractor, not its price list |
| Animals (`world379b.js`, `butchery.js`) | Hens and cows, milk and eggs | Ezra teaches animals | **Keep** |
| Butchering at every gore level (`butchkill.js`, `butchsteps.js`, `butchx.js`) | Done by hand, step by step | A promise chain; the owner asked for it, by choice only | **Keep,** offered by Ezra, never needed |
| The old scarecrow (`game.js`) | Bought and set up | The Hollow is the scarecrow | **Remove:** the bench no longer makes it |

## Making things

| System | What it does | What the new game says | Verdict |
|---|---|---|---|
| Benches, recipes (`benches.js`, `craftrecipes.js`) | How everything is made | A bench works by itself (SYSTEMS_V2 3) | **Keep:** `bench3.js` is their screen |
| The making games (`mg4*.js`, `craftgames*.js`) | 104 recipes, 40 kinds of step | Decision 162 | **Remove,** all but the saw, the dough and Ezra's block, which are made anew with the forge: `MINIGAMES_V3.md` |
| Cooking, preserves, dyeing (`pantry.js`, `dyeing.js`) | More to make | Ida teaches cooking | **Keep** |
| The brewery (`brewing.js`) | Ale, wine and spirits over several stations | One promise, "the still" | **Keep** the still; the rest is found later |
| House steps (`houseup.js`, `housex.js`) | Nell builds the house up | Another order (decision 121) | **Rebuild:** the steps of SYSTEMS_V2 7, the right pictures |
| Furniture, wallpaper, placing, sitting (`carry.js`, `decor.js`, `seat.js`) | Your home | Kept inside Decorate | **Keep** |
| Storage | There was none | Chests (`store3.js`) | Done |

## Town

| System | What it does | What the new game says | Verdict |
|---|---|---|---|
| Shop screens (`game.js` and five files over it) | A list with a price button | One screen for every shop (decision 110) | **Rebuild:** `shop3.js` |
| What the shops sell | Hearse tire, pickaxes on a price list, two rings | Every tool is a gift from a person | **Rebuild:** each shelf goes through once with its chapter |
| The shipping bin and its slip (`shipbin.js`) | Sells overnight | | **Keep** what it does; new panels |
| The town hall's farm book (`empire.js`, `townhall.js`) | Land, bank, hands, tractor, town fund | A land office with Agnes | **Remove** with number 4; the deeds stay |
| Where people are (`town.js`) | Put people into rooms and out of doors between two frames | Nobody teleports (decision 106) | **Rebuild:** `walk3.js` |
| Weekdays (`routines.js`, `world379f.js`) | "Saturday. Saturday market, rain by mid-morning" | A week that repeats helps the town feel lived in | **Keep** the week; the chapters go first |
| Festival games (`fest324g.js`), the dance's rhythm game | Old booths | Three small real games and a dance without it (decision 110) | **Remove** the old ones: done in `out3.js` |
| Festival days (`festival.js`) | The 7th, 14th, 21st and 28th | The same days, other hours | **Keep** the days; the lines come from the script |
| Friendship, gifts, birthdays (`hearts.js`, `gifts.js`) | Hearts, two gifts a week | "Two a week, or folk think you want something" | **Keep** the counting |
| The price war between farms (`bizwar.js`, `mpcompete.js`) | For farms playing against each other | Versus comes back later on new rules | **Remove** |

## Getting about, and the night

| System | What it does | What the new game says | Verdict |
|---|---|---|---|
| Bus, county transit, the long railway (`transit341.js`, `transit380.js`, `rail380.js`) | Lines out of the valley to far towns | The far towns are cut; the No. 9 is a ring round the valley | **Remove.** They can't be reached in the new valley already |
| The No. 9's days and nights (`n9*.js`) | The ride | Chapter 9 is written new | **Rebuild** with chapter 9 |
| The map (`map366.js`, `mapx.js`) | The valley on paper | New valley, new map | **Rebuild:** drawn from the new ground |
| The arrow and leads (`wayfind.js`, `leads.js`) | Where to go next | Leads stay; the arrow points only at places you know | **Keep** the arrow, fed by the chapters |
| The old hunt (`game.js`, `hollow364.js`) | A Hollow that walks at you and jumps in your face | It moves when you don't look; light holds it | **Remove:** `keep3.js` has the new one, the old one is held |
| Lights you carry (`lights364.js`) | Lantern, flashlight, oil, batteries | Agnes teaches it | **Keep** |
| Storm cellar and other old doors (`world379g.js` to `world379o.js`) | Old hiding places and sights | Only what the story uses (`WHO_LIVES_WHERE.md`) | **Remove** each one the list there takes out |

## Around the game

| System | What it does | What the new game says | Verdict |
|---|---|---|---|
| Saving, profiles, cloud (`save.js`, `savekeep.js`, `cloud.js`) | Keeps your farm | Old farms start over | **Keep** |
| The bag and its tabs (`menu.js`, `menu366.js`) | Items, Social, Skills, Map, Calendar, Journal, Together, Settings | The order book is the journal | **Rebuild** the look. Take out Skills with number 6 |
| Controller, touch, keys, screen sizes | Every device | | **Keep** |
| The character maker (`wardui378.js`, `wardrobe378.js`) | Who you are | Its pictures are being redrawn | **Keep** |
| Codes and the console (`perks.js`, `fixes310.js`) | For testing | | **Keep,** never shown by itself |
| A dozen patch files (`fixes*.js`, `hotfix368.js`, `polish337.js` and more) | Repairs laid over older repairs | | **Keep** for now: they go when what they mend goes |

## Order of work

1. Fighting, the shares and bank, the mine's floors (1, 4, 10): `out3.js`.
2. The one shop screen: `shop3.js`.
3. "What has the story reached" in place of the old flag (2; decision 126): before anybody builds past chapter 10.
4. Then from the top: the shared order book (3), the land (5), skills into teachers (6), hearts (7), lessons (8), fishing (9).
5. The rest of the tables, each with its chapter: the shelves, the health bar, machine upkeep, the map.
