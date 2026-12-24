# The Script: Index

Every quest from chapter 2 to the end, in play order: its id, what has to be true before it starts, and what it unlocks. The words, the hours, the goal lines and the scenes are in each chapter's own file, under the same id; the `.json` beside it has the same words for the game. Chapter 1 is built already (`story3.js`).

**●** is the main line: the story waits for it. **○** can be done late, or never, and nothing's lost that matters. If a gate says only a chapter, the quest opens with the chapter. "Then" means the one above it is done.

## The road through it

| | Chapter | Opens when | Closes when (the card) | Its big reward |
|---|---|---|---|---|
| 2 | [Grandpa's Promises](CH02.md) | chapter 1's card, day 2 | `ch2_back_door`: turnips picked, 4 of 6 promises, the Supper, the Bounds | the Keeper's lantern |
| 3 | [The Lamp in the Window](CH03.md) | chapter 2's card | `ch3_hat`: 3 kept nights, 3 porches lit, the face | Everett's notebook |
| 4 | [The Missing Board](CH04.md) | chapter 3's card; the main line at **150 crops shipped** | `ch4_bell` | the diary; the brass lamp |
| 5 | [Wickham Crossing](CH05.md) | chapter 4's card, **any order with 6 and 7** | `ch5_cellar` | a room at the Lantern; the register, the ticket |
| 6 | [Black Lake](CH06.md) | chapter 4's card, any order | `ch6_row_home` | Nan's loft, the storm lamp; the drowned register |
| 7 | [Old Marrow](CH07.md) | chapter 4's card, any order | `ch7_down` | Maud's hut and pick; the Covenant |
| 8 | [Marrow Halt](CH08.md) | the day after the **third** of 5, 6 and 7 | `ch8_train` | the rim road |
| 9 | [The No. 9](CH09.md) | the train (six days, six nights) | `ch9_off` | the letters, the manifest, Rook's ticket |
| 10 | [The Long Night](CH10.md) | the same morning | `ch10_first_light` | every name |
| 11 | [The Drawing](CH11.md) | the second morning after the Long Night | `ch11_evening`, or bed, when the board says 1 | the Book of Names |
| 12 | [Harvest Night](CH12.md) | the board's been wiped | `ch12_tea` | everybody |
| | [The Endings](ENDINGS.md) | dusk in chapter 12 | | |
| | [The Epilogue, and After](EPILOGUE.md) | the dawn after Harvest Home | `ep_cup`: the credits | the farm, for good |

**Things that run underneath, in every chapter from 3 to 11:** the lamp, the share and the bounds; a gift some mornings when they're kept (two more kept nights between each); every promise you keep lights a porch; and `harvest_eve` (`CH04.md`) on any 31st before chapter 12, three times at most.

---

## Chapter 2 · Grandpa's Promises

| | id | Title | Gate | Unlocks |
|---|---|---|---|---|
| ● | `ch2_order_book` | The book | chapter 1's card | the six promises |
| ● | `ch2_promise_hollis` | His jack back | the book | promise; the workbench; `ch2_first_chest`, `ch2_car_1` |
| ○ | `ch2_first_chest` | Somewhere to put it | the bench stands | a chest; the bench's list |
| ○ | `ch2_car_1` | It's the car | the day after the jack | `ch3_car_2` |
| ● | `ch2_promise_ezra` | Feed for the hens | the book | promise; three hens; `ch2_tuck`, `ch2_crow_rattle` |
| ● | `ch2_tuck` | He won't eat | you've met Ezra | Tuck, and his growl |
| ○ | `ch2_crow_rattle` | Nobody makes scarecrows | the hens | the farm bench; feed, trays |
| ● | `ch2_promise_gideon` | The tools to sharpen | the book | promise; the forge |
| ● | `ch2_promise_ida` | Pumpkins for the Supper | the book | promise; cooking |
| ● | `ch2_promise_caitlyn` | Nine turnips by Saturday | turnips ripe (day 5) | promise; gifts; better corkboard jobs |
| ○ | `ch2_promise_agnes` | Fill the box | day 3 (already ticked in chapter 1) | tapers and oil at Coyle's |
| ● | `ch2_promise_otto` | Next week | the book | promise; the rod; fishing |
| ○ | `ch2_promise_silas` | The churchyard wall | the book | worms; a heart |
| ○ | `ch2_everett_prints` | Two sticks | day 3, after school | the eight stones on your map |
| ○ | `ch2_corkboard` | Put the pin back | day 3 | corkboard jobs |
| ○ | `ch2_letter_june` | Selling by letter | the post office | selling by post |
| ○ | `ch2_nell_mend` | Eleven foot four | day 4, 7:00 | the house mended; decorating |
| ● | `ch2_supper_word` | Bring a coat | **4 of 6 promises, turnips picked** | the 7th |
| ○ | `ch2_market` | The Harvest Market | the 7th, 9 to 15 | today's prizes |
| ● | `ch2_supper` | The Harvest Supper | the word; the 7th, 16:00 | `ch2_bounds` |
| ● | `ch2_bounds` | Walking the Bounds | the Supper, dusk | the Keeper's lantern; the hill |
| ● | `ch2_back_door` | Monday | the next dawn | **the card**; chapter 3 |

(The six that count: Hollis, Ezra, Gideon, Ida, Caitlyn, Otto. Any three, and Agnes's, will do.)

## Chapter 3 · The Lamp in the Window

| | id | Title | Gate | Unlocks |
|---|---|---|---|---|
| ● | `ch3_every_night` | The last line | chapter 2's card, noon | `ch3_keeping` |
| ● | `ch3_keeping` | The keeping | then | the oil mark; oil for sale; `ch3_first_keeping` |
| ● | `ch3_first_keeping` | Its share | the same evening | the Keeper's chores, nightly; gifts |
| ● | `ch3_gift_button` | On the bottom step | the dawn after the first kept night | *Amos Pruitt*; later gifts |
| ○ | `ch3_lamp_bench` | Seeds and patience | the day after the first kept night | the press: your own oil |
| ● | `ch3_relight` | Three porches | the first kept night, after 17:00 | a porch for every promise, from now on |
| ○ | `ch3_groceries` | Habit | first evening home from day 9 | Caitlyn at 18:20; `ch3_photo` |
| ○ | `ch3_photo` | The photo behind the counter | 2 hearts with Caitlyn | her sister (chapters 5, 9, 10) |
| ● | `ch3_the_face` | The lamp runs dry | 2nd or 3rd night after `ch3_first_keeping` | `ch3_notebook` |
| ● | `ch3_notebook` | Three pages | the day after | the notebook; pages 1 to 3, then 4, 5, 8; `ch3_strange` |
| ○ | `ch3_corn_edge` | Where Tuck stops | day 9, by day | the coat; the corn's edge |
| ○ | `ch3_coat_hook` | The empty hook | the coat | |
| ○ | `ch3_iris` | A cloth for the mirror | day 9 | sewing table; mirror cloths, curtains |
| ○ | `ch3_nell_kitchen` | Through the back wall | day 9 | the kitchen; carpenter's bench |
| ○ | `ch3_maud` | Read the rock | day 9 | the quarry floor |
| ○ | `ch3_car_2` | It's the car, again | `ch2_car_1`, two days on | `ch4_car_3` |
| ○ | `ch3_sprinkler` | Nobody likes the can | day 10; the farm bench | sprinklers |
| ○ | `ch3_gift_knife`, `ch3_gift_whistle` | The next steps | two kept nights each | *Nils Lindqvist*, *Walter Fenn* |
| ○ | `ch3_strange` | Everett's Strange Things | the notebook | the glass, at five found |
| ○ | `ch3_weigh_in` | The Weigh-in | the 14th | |
| ● | `ch3_hat` | The hat | **3 kept nights, 3 porches, the face** | **the card**; chapter 4 |

## Chapter 4 · The Missing Board

| | id | Title | Gate | Unlocks |
|---|---|---|---|---|
| ● | `ch4_big_harvest` | A hundred and fifty | chapter 3's card; **150 shipped** ends it | `ch4_board`, next day |
| ○ | `ch4_fifty`, `ch4_hundred` | On the tailgate | fifty shipped; a hundred | seeds; 60 coins |
| ● | `ch4_board` | No room | then | the last ten names; `ch4_box` |
| ● | `ch4_box` | A box of nothing | then, next day | `ch4_floorboard` |
| ● | `ch4_floorboard` | What Tuck was lying on | then, at home | **the diary**; the next four |
| ○ | `ch4_notches` | Thirty | the diary | |
| ○ | `ch4_caitlyn_knew` | Bread | the diary, 18:20 | she'll talk about him |
| ● | `ch4_agnes_hooks` | Not even me | the diary, next day | the hook; the lamps idea (chapters 10 to 12) |
| ● | `ch4_the_corn` | The corn, at night | the first sleep after the diary | |
| ○ | `ch4_lamp_brass` | The seam | chapter 3 | two nights to a fill; bells |
| ○ | `ch4_posts_and_bells` | Things that ring | the brass lamp, or `ch4_car_3` | posts, door bell, chimes |
| ○ | `ch4_car_3` | It's not the car | chapter 4, day 2 | Hollis builds |
| ○ | `ch4_land_office` | A form for it | chapter 4 | land to buy |
| ○ | `ch4_gift_marble`, `ch4_gift_glasses`, `ch4_gift_key` | Nearer | two kept nights each | *Edwin Vance*, *Harlan Dunn*; the spare key |
| ○ | `ch4_lantern_dance` | The Lantern Dance | the 21st | |
| ○ | `ch4_fair` | The Hollow Fair | the 28th | |
| ● | `ch4_hale` | It was you, or one of them | `ch4_box`, the diary, `ch4_the_corn`, `ch4_agnes_hooks` | tonight |
| ● | `ch4_bell` | Three o'clock | the same night | **the card** |
| ● | `ch4_three_ways` | What he left open | the next morning | chapters 5, 6, 7 |
| ○ | `harvest_eve` | The first of October | any 31st, chapters 2 to 11 | the year handed back; a gray streak |

## Chapter 5 · Wickham Crossing

| | id | Title | Gate | Unlocks |
|---|---|---|---|---|
| ● | `ch5_page` | A polite door | `ch4_three_ways`; diary page 9 | `ch5_beam` |
| ● | `ch5_beam` | Two trees | then | `ch5_bridge` |
| ● | `ch5_bridge` | Three mornings | then | `ch5_order` |
| ○ | `ch5_order` | Good for one bed | the third morning | `ch5_sitter` |
| ○ | `ch5_sitter` | Under the saucer | any time you'll sleep away | somebody keeps your lamp |
| ● | `ch5_welcome` | One nail | the bridge, next morning | Wickham |
| ● | `ch5_inn` | A lamp in every window | then, 17:00 | **a room**; `ch5_brew`, `ch5_press`, `ch5_ring` |
| ○ | `ch5_brew` | Leaving it alone | day 2 there | brewing |
| ○ | `ch5_press` | Ink | day 2 there | ward paper |
| ● | `ch5_polite_door` | With a patient | Wickham | Greyfield's key; `ch5_boardwalk` |
| ● | `ch5_ring` | Three hours | a night there | Quinn's trust, and the bell; chapel candles |
| ○ | `ch5_rabbits` | Don't knock | Moss | snares |
| ● | `ch5_boardwalk` | Things written in mud | the key | the way; the wedge; `ch5_greyfield` |
| ● | `ch5_greyfield` | Be out by five | then, 8 to 15 | **the register, the ticket**; `ch5_cellar` |
| ● | `ch5_cellar` | Walk while it rings | then; `ch5_ring` | **the card** |
| ○ | `ch5_shoe` | What was in the bag | the next day | Ada's porch |
| ● | `ch5_sixty_nine` | That's a hundred | the register, at home | 69 names |
| ○ | `ch5_not_asking` | With a C | the same visit | the letters (chapter 9) |
| ○ | `ch5_gift_tag`, `ch5_gift_pencil` | Off the hook | two kept nights each, at home | *Thomas Arkle*, *Roy Hartley* |
| ○ | `ch5_tuck_fetches` | Somebody should go home | in 5, 6 or 7: your lamp's last morning of oil | |

## Chapter 6 · Black Lake

| | id | Title | Gate | Unlocks |
|---|---|---|---|---|
| ● | `ch6_page` | Good evening to them | `ch4_three_ways`; diary page 7 | `ch6_nan` |
| ● | `ch6_nan` | A lamp and a line | then | the next three |
| ● | `ch6_rope` | A hundred foot | then | the net-line |
| ● | `ch6_glass` | Sand | then | **the storm lamp**: three nights to a fill |
| ● | `ch6_loft` | The top bunk's taken | then, 17:30 | **a bed**; `ch6_reeds` |
| ○ | `ch6_reeds` | Finn's business | the loft | mats |
| ○ | `ch6_otto_boat` | Facing the other way | a still noon | Grandpa's reel |
| ● | `ch6_dam` | For the benefit of the valley | then | six roofs above the water |
| ● | `ch6_row_out` | As far as the spire | the rope, the lamp, the dam; 18:15 | `ch6_spire` |
| ● | `ch6_spire` | Good evening | then | the tin |
| ● | `ch6_row_home` | Faster | then | **the card** |
| ● | `ch6_tin` | Whose turn | the next day | **the drowned register** |
| ● | `ch6_twelve` | Page six | the tin, at home | 12 names; page 6 |
| ○ | `ch6_silence` | She went to the city | the tin | |
| ○ | `ch6_gift_float`, `ch6_gift_corer` | In your boot | two kept nights each, at home | *Jory Pike*, *Hettie Quill* |

## Chapter 7 · Old Marrow

| | id | Title | Gate | Unlocks |
|---|---|---|---|---|
| ● | `ch7_page` | It had an end | `ch4_three_ways`; diary page 8 | `ch7_rockfall` |
| ● | `ch7_rockfall` | Thirty ton | then; three days | the falls stair |
| ● | `ch7_hut` | Gerald | the first evening | **a bunk** |
| ● | `ch7_behind` | Not as bad as it looks | the third afternoon | his stick, his candle ends |
| ● | `ch7_lookout` | All of it | the fourth morning | **Maud's pick**; `ch7_nine_houses` |
| ● | `ch7_nine_houses` | Nine | then | the jar of seed; `ch7_fog` |
| ● | `ch7_fog` | The fires he laid | then, 14:00 | `ch7_covenant` |
| ● | `ch7_covenant` | The end of it | then | **the Covenant** |
| ● | `ch7_down` | Paid twice | then | **the card** |
| ● | `ch7_page_seven` | Rub, don't press | at home | page 7 |
| ○ | `ch7_asked_once` | He'd asked us once | first evening home | |
| ○ | `ch7_slate` | A fire that stays in | the stair's clear | the slate hearth; stone bench |
| ○ | `ch7_lanterns` | For lanterns | the jar | a prize crop |
| ○ | `ch7_gift_bob`, `ch7_gift_bell` | Straight down | two kept nights each, at home | *Saul Thorne*, *Marian Bell* |

## Chapter 8 · Marrow Halt

| | id | Title | Gate | Unlocks |
|---|---|---|---|---|
| ● | `ch8_eleven` | No letters | **5, 6 and 7 all done**, next day | the eleven; `ch8_four_times` |
| ● | `ch8_four_times` | Don't tell Wes | then | the rim road; `ch8_the_halt` |
| ● | `ch8_the_halt` | One passenger, one case | then, by day | the next three |
| ● | `ch8_lever` | Not the car | then | the signal |
| ● | `ch8_red_glass` | It was loose | then | the red lamp |
| ● | `ch8_bearer` | And bearer | then | the ticket made good |
| ○ | `ch8_gift_ribbon` | Your left hand | a kept night, at home | Agnes's bow (chapter 12) |
| ○ | `ch8_things` | What people brought | the three mended | useful things for the train |
| ○ | `ch8_wes` | It wants to go | the last day | |
| ● | `ch8_every_evening` | Five o'clock | the three mended; "tonight" | your lamp kept while you're gone |
| ○ | `ch8_last_round` | Before I go | the last day | |
| ● | `ch8_the_wait` | A quarter to | 23:00 | `ch8_train` |
| ● | `ch8_train` | We don't stop here | 2:00 | **the card**; chapter 9 |

## Chapter 9 · The No. 9

By the train's clock. Six days pass at home, and the farm's looked after.

| | id | Title | Gate | Unlocks |
|---|---|---|---|---|
| ● | `ch9_aboard` | Berth 197 | the platform | the kit |
| ● | `ch9_first_day` | Black, three sugars | day 1 | the next two |
| ○ | `ch9_eleven` | A space for the address | day 1 on | the eleven, finished (night 5 finishes it anyway) |
| ○ | `ch9_window` | Things to look at first | any day | |
| ○ | `ch9_one_true_thing` | It's in the by-laws | 15:00, any day | a hint for tonight |
| ● | `ch9_night_1` | Lights Out | night 1 | |
| ● | `ch9_second_day` | Nobody's asked for black | day 2 | the guard's keys |
| ● | `ch9_night_2` | The Knock | night 2 | |
| ● | `ch9_mail` | Dead letters | day 3 | **Eleanor's three; Caitie-Lynn's 192**; `ch9_panel` |
| ○ | `ch9_panel` | She'd worked it out | the letters | her strip of paper |
| ● | `ch9_night_3` | The Long Tunnel | night 3 | |
| ● | `ch9_slower` | Slower, Ida | day 4 | where to be tonight |
| ● | `ch9_night_4` | The Unlit Halt | night 4 | Horace gets off |
| ● | `ch9_one_over` | Fifty-two | day 5 | tonight, at eleven |
| ● | `ch9_night_5` | The Rounds | night 5 | **the manifest** (*Answers to*) |
| ○ | `ch9_4409` | Something breathing | day 6 | the six, awake in the epilogue either way |
| ● | `ch9_night_6` | The Last Night | night 6 | |
| ● | `ch9_off` | Marrow Halt | dawn, day 7 | **the card; Rook's new ticket**; chapter 10 |

## Chapter 10 · The Long Night

| | id | Title | Gate | Unlocks |
|---|---|---|---|---|
| ● | `ch10_store` | She was late | the same morning, 7:30 | Everett's list |
| ● | `ch10_not_before` | Twenty pounds of mail | then | (her letters wait for tomorrow) |
| ○ | `ch10_yard` | Everything's been watered | then | six days' harvest; Tuck |
| ○ | `ch10_list` | Eight things | then, before dusk | an easier night |
| ● | `ch10_five` | Five o'clock | 17:00 | Caitlyn, and the oil |
| ● | `ch10_night` | The Long Night | 18:40 | six parts, a checkpoint each |
| ● | `ch10_first_light` | Up the lane | then | **the card** |
| ○ | `ch10_eggs` | Forty-one for breakfast | then | a heart with all who came |
| ● | `ch10_her_letters` | She always wrote | that evening, 18:30 | |
| ● | `ch10_addresses` | Nine of them say 'the train' | the day after | **every name**; chapter 11, next morning |
| ○ | `ch10_messages` | Tell her I've changed my mind | then | |

## Chapter 11 · The Drawing

Three days. Each ends when you go to bed, and won't until its ● is done.

| | id | Title | Gate | Unlocks |
|---|---|---|---|---|
| ● | `ch11_black` | Three | the morning after `ch10_addresses` | `ch11_notice` |
| ● | `ch11_notice` | Noon | then | the next two; noon |
| ○ | `ch11_chairs` | Enough for everybody | then, till 11:45 | |
| ○ | `ch11_spelling` | How it's said | then, till 11:45 | |
| ● | `ch11_meeting` | Bring them home | noon | **the Book of Names; every ending** |
| ● | `ch11_last_line` | The last line | then | board: 2 |
| ● | `ch11_poles` | Forty | board says 2 | the ring; board: 1 |
| ● | `ch11_oil` | Whatever you've got | board says 1 | the lamps |
| ○ | `ch11_whose` | Who'll call them | board says 1 | a page in each hand |
| ○ | `ch11_places` | A hundred and thirteen | board says 1 | the table |
| ○ | `ch11_lantern` | His | board says 1 | Grandpa's lantern (it's on your gate if not) |
| ○ | `ch11_red` | It lets one see out | board says 2 or 1 | |
| ○ | `ch11_evening` | The night before | board says 1, 17:00 | chapter 12, when you sleep |

## Chapter 12 · Harvest Night

| | id | Title | Gate | Unlocks |
|---|---|---|---|---|
| ○ | `ch12_day` | The thirty-first | the board's wiped | the last harvest on the table |
| ○ | `ch12_things` | What you'll need | any time before 17:00 | lantern, coat, hat |
| ○ | `ch12_notebook` | The first page | the store, till 17:30 | the names (Caitlyn has them if not) |
| ● | `ch12_see_in` | Everybody in | 17:00; done at 18:00 with or without you | every child indoors |
| ● | `ch12_ring` | The ring of lamps | 18:40. **The dusk save** | `ch12_walk_in` |
| ● | `ch12_walk_in` | Up to the post | the ring's lit | **the choice** |
| ○ | `ch12_big_can` | The big can | the barn, on the 31st | Hollis, at the gate; a third thing at the post |
| ○ | `ch12_train` | One way | Rook's ticket, after dusk | the platform |
| ○ | `ch12_other_way` | Another way | a yes to one of the other three | `ENDINGS.md` |
| ● | `ch12_names` | Bring them home | *Read the names* | 112 of them |
| ● | `ch12_elias` | Thirty paces | one left | Grandpa |
| ● | `ch12_hollow` | Hollow is my name | then | |
| ● | `ch12_main_street` | Good morning | first light | |
| ● | `ch12_tea` | The stove | go home | **the card**; the epilogue |

## The Endings

| | id | Ending | Gate | Unlocks |
|---|---|---|---|---|
| ● | `end_harvest_home` | Harvest Home | `ch11_meeting`, and nothing else. First at the post, always lit | the epilogue; Part 2 when asked for |
| ○ | `end_keeper` | The Keeper | `ch11_meeting`; second at the post; a yes | back to dusk, or October for good |
| ○ | `end_burning` | The Burning | the big can, full, carried past Hollis; a yes | back to dusk, or Part 2 |
| ○ | `end_last_train` | The Last Train | Rook's ticket, at Marrow Halt after dusk, past Dunn; a yes | back to dusk, or Part 2 |
| ○ | `end_taken` | Without a light | your light hung up, and into the corn; three rows (`CH12.q.json`) | back to dusk |

## The Epilogue, and After

| | id | Title | Gate | Unlocks |
|---|---|---|---|---|
| ● | `ep_page` | Turn it over | the dawn after `ch12_tea` | November |
| ○ | `ep_letter_out` | To Coldwater | day 1 | the mail |
| ● | `ep_first_train` | All stations | day 2, 9:00 | the No. 9 by day |
| ○ | `ep_silas` | Filling in | days 2 to 4 | |
| ○ | `ep_with_grandpa` | A few days | days 2 to 4 | **the hill**; the bench |
| ○ | `ep_only_dark` | It's only dark | day 4, 18:40 | |
| ● | `ep_cup` | Still warm | day 5 | the hat; **the credits; the seasons; playing on** |
| ○ | `ep_map` | Finished | the credits | the map; something for the hill |
| ○ | `ep_board` | Eggs, 40 the dozen | the credits | the board's jobs |
| ○ | `ep_hollis_drive` | It's the road | the credits | visitors, buyers, new seed |
| ○ | `ep_corwin` | Back tomorrow | day 6 | peaches |
| ○ | `ep_letter_in` | A letter | three weeks after the credits, **only if you ask for it** | Part 2 |

---

## What the builders can wire first

1. **The order book and the gates** in the tables above: everything else hangs off `st3Is` and `st3Done` with these ids.
2. **The goal line**, from each chapter's JSON.
3. **`@own` talk**, by chapter and column. It needs no scenes, and it makes every day feel written.
4. Scenes, chapter by chapter. Until a scene's staged, its lines play as ordinary talk, and nothing is lost but the camera.
