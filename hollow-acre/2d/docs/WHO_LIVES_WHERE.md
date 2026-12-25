# Who lives where

For whoever draws or builds the houses and rooms of the new valley. It comes from the story's own tables (chapters 2 to 12, the endings, the epilogue) and from the hours the townspeople keep in them.

- **Chapter:** the first one where the place matters.
- **Inside:** **yes** = an errand, a scene or somebody's working day needs it. **No** = the story never goes in; a lit window and a shut door are enough.
- Places are in paces, as in `src/valley3.js`.

## 1. Take these out: nobody lives there

| Picture | Where | Why |
|---|---|---|
| `h_lindqvist` | 100, 45.6 | Otto lives over his bait shop. His room is already called "Otto's net loft" |
| `h_harlan` | 146, 70.6 | Harlan Dunn's people are the sheriff's: they have the Dunn house |
| `house_b2` | 185, 5.6 | the old story's Oakes house |
| `house_c` | 190, 62.6 | the old story's Pell house |
| `house_c2` | 172, 2.6 | the old story's Marr house |
| `house_d2` | 181, 73.6 | the old story's Gale house |
| `tavern` | 170, 20.6 | nobody keeps it, no errand goes there. It leaves a gap on Main Street: a fence and a tree will do |
| `rg_logcabin` | 218, −169.4 | the old story's ranger |

Their "Knock" touches (`TOWN_DOORS` in `src/newtown.js`) go with them, and so do the ones on the houses that stay: those lines are the old story's, and some are about children.

## 2. The farm and Marrow Hollow

| Picture | Where | Who | Chapter | Inside |
|---|---|---|---|---|
| the farmhouse | 0, −9.4 | you | 1 | **yes**, `cabin` |
| `v3_store` | 116, 20.6 | Caitlyn, Everett (12) and Tobias (9). They live upstairs | 2 | **yes**, `store`. Upstairs: no |
| `v3_agnes` | 104, 20.6 | Agnes. Ruth's room is at the back, and Ruth (9) comes home to it | 2 | **yes**, `home_agnes` (ch. 4) |
| `v3_post` | 128, 20.6 | June. Iris lodges upstairs till the bridge is mended (ch. 5) | 2 | **yes**, `home_june` |
| `h_dunn` | 138, 20.6 | Sheriff Dunn and Wes (17): the office below, their rooms above | 4 | no: the step and the door |
| `townhall` | 154, 19.6 | nobody. Dunn works there nine to three | 4 | **yes**, `hall` |
| `v3_garage` | 90, 30.6 | Hollis. Wes works there | 1 | **yes**, `garage` |
| `v3_forge` | 122, 42.6 | Gideon, behind it | 2 | **yes**, `shop_forge` |
| `v3_feed` | 184, 20.6 | Ezra. Tuck, till you take him home | 2 | **yes**, `shop_feed` |
| `shop_carp` | 164, 64.6 | Nell, over the workshop | 2 | **yes**, `shop_carp` |
| `shop_bait` | 114.6, 56 | Otto, over the shop | 2 | no: he's on the dock. The door only |
| `schoolhouse` | 178, 52.6 | nobody. Cora works there eight to four | 2 | **yes**, `school` |
| `v3_church` | 164.96, −42.95 | nobody. Hale is there most of the day | 2 | **yes**, `church` (ch. 4), and the vestry (ch. 11) |
| `v3_parsonage` | 142, −31.4 | Hale and Ida | 2 | **yes**, `home_hale`: the kitchen |
| `h_vance` | 188, 40.6 | Cora. Edwin (10) comes home to it | 4 | no |
| `house_d` | 126, 2.6 | Silas | 2 | no: he's in the churchyard by day |
| `h_fenn`, the mill house | 139, 2.6 | Abel and Della | 3 | no: the step only |
| `house_a2` | 99, 4.6 | **empty, and it stays.** Dark and shuttered until the epilogue opens it up; the marks on its door are heights | epilogue | no |

## 3. Outside the town

| Picture | Where | Who | Chapter | Inside |
|---|---|---|---|---|
| the orchard house | 66, 83.6 | Orla and Bram (12) | 2 | no |
| `h_thorne`, the quarry hut | 35, −168.8 | Maud | 3 | no: the step only |
| `wk_pike`, the boathouse | 186, 110.6 | Nan and Finn (9) | 4 | **yes**, `home_pike`: the front room and the loft (ch. 6) |
| the gas station | −150, 29 | Corwin | 2 | no |
| the Pine Rest Motel | −182, 30.6 | nobody. It's a landmark on the drive | 1 | no |

## 4. Wickham, the Fen and Greyfield

| Picture | Where | Who | Chapter | Inside |
|---|---|---|---|---|
| `inn`, the Lantern Inn | 230, 30.6 | Tess and Hob. You have a room there | 5 | **yes**, `home_harlow`: the front room and the kitchen. Your own room: wanted |
| `wk_house_a`, the surgery | 241, 30.6 | Dr Lyle Ashby and Vera (16) | 5 | **yes**, `home_ashby` |
| `wk_house_b` | 257.4, 30.6 | **the print shop.** Vera works there; nobody lives in it | 5 | wanted: a press and drawers of type. No room yet; it's played at the door |
| `wk_house_d` | 250, 50.6 | Ada and Moss Kerrigan | 5 | **yes**, `home_kerrigan` |
| `wk_ward` | 233, 50.6 | **Iris**, once the bridge is mended. It was a school in the old story; it should be a house | 5 | no |
| `wk_chapel` | 238, 10.6 | Quinn, behind the chapel | 5 | **yes**, `home_quinn`: the chapel. The bell room: wanted |
| `rg_hut` | 234, −87.4 | Moss's hut, where he works | 5 | no |
| `rg_home`, Greyfield Rest | 258, −7.4 | nobody | 5 | **yes**, `rg_dorm`. The passage behind the linen: wanted |

## 5. The rim and the No. 9

| Place | Who | Chapter | Inside |
|---|---|---|---|
| Marrow Halt: the station house and the signal box | nobody | 8 | wanted, both small. They're played at the door |
| The No. 9 | the crew and passengers, grown-ups only | 9 | **yes**: `n9n_third`, `n9n_sleeper`, `n9n_dining`, `n9n_lounge`, `n9n_obs`, `n9n_u3`, `n9n_u4`, `n9n_u115`. The galley, the buffet and the baggage car are in scenes |

## 6. The rooms, in one list

**Needed:** `cabin`, `store`, `home_agnes`, `home_june`, `home_hale`, `hall`, `school`, `church`, `garage`, `shop_forge`, `shop_feed`, `shop_carp`, `home_pike`, `home_harlow`, `home_ashby`, `home_kerrigan`, `home_quinn`, `rg_dorm`, and the eight cars of the No. 9 above.

**In the order the chapters need them:** ch. 2 `cabin`, `store`, `garage`, `home_june`, `home_hale`, `shop_forge`, `shop_feed`, `shop_carp` · ch. 4 `hall`, `church`, `home_agnes`, `school` · ch. 5 `home_harlow`, `home_ashby`, `home_quinn`, `home_kerrigan`, `rg_dorm` · ch. 6 `home_pike` · ch. 9 the train.

**Wanted, not there yet:** the print shop, the chapel's bell room, Greyfield's passage, your room at the inn, the vestry, the station house, the signal box. The story can be played without them.

**Not needed by the story, so their doors can stay shut:** `home_dunn`, `home_cora`, `home_otto`, `home_silas`, `home_quill`, `home_fenn`, `home_thorne`, `home_lusk`, `home_vale`, `home_ward`, `shop_bait`, every `back_…` and `priv_…` room, `tavern`, `rg_office`, `rg_room6`, `rg_ranger`, `rg_lookout`, `rg_hut`, and every `w79_…` room. People who go home at night can go in at the door and be gone.

**Not mine to say:** `mine`, `greenhouse`, the barns and the farm's cellar. They belong to the farming game; no errand goes there.

## 7. What moves, for the valley's builder

1. Otto's home door: from `h_lindqvist` to `shop_bait`.
2. Iris's home door: over the post office till the bridge is mended, then `wk_ward`. It's at `wk_house_b` now, and that's the print shop.
3. The names on the two Wickham houses change with that.
