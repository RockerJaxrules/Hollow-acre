# Crafting and the house, remade

**APPROVED (owner, Dec 6).** All five questions in §16 were answered as proposed. It fits the approved story
(`STORY_V2.md`) and the approved world map (W1 v3, `tools/art2x/world/LAYOUT_PLAN_V3.md`). It is built in its turn in the
approved order, not now.

The owner asked: "Same with house customization and crafting, use their crafting and stuff for reference." This plan
redesigns crafting, the house, decorating and storage, using the lessons in `SYSTEMS_STUDY.md`. It fits the new story in
`STORY_V2.md`: Grandpa's order book, the Keeper's lamp and chores, the run-down farmhouse you bring back to life, the
valley's districts and the No. 9. Nothing is copied from Sun Haven. The art comes later, in the art rebuild's UI and
world steps; this is the design. Old saves start over.

---

## 0. The plan in one page

- **Every bench is a trade with a person behind it.** Grandpa's workbench in the shed makes the rest. Each other bench
  is taught by the person who owns that trade, through Grandpa's promises: Gideon's forge, Nell's carpentry, Iris's
  sewing, Ida's kitchen, Ezra's farm bench, and Agnes's **lamp bench**, where you make the oil and candles the nights run
  on.
- **Two ways to make anything:**
  - **By hand:** today's making games. It's done at once and done well gives a bonus.
  - **Set it going:** the bench works for some game hours while you farm, and you pick it up later. Each bench holds a
    queue of three.
- **Benches take from your storage** in the same room or yard. Real **storage chests** arrive (today there are none):
  chests, a larder, a wardrobe, a dresser. You can name them and colour them.
- **The house matters at night.** Lamps, the hearth, shutters, curtains and covered mirrors change how the night goes.
  Each room gets a small **Home** rating (light, warmth, lived-in). A good one means you sleep better and fear fades
  faster, and the Hollow stands further back from your windows.
- **The farmhouse comes back to life** room by room. Nell restores Grandpa's place in eight stages, and nothing you've
  placed is ever moved or lost. The outside is mix-and-match: roof, walls, door, windows and porch.
- **Decorating is one clean mode:** a grid, green and red footprints, paper wall by wall, floors room by room, rotate,
  pick up with one tap, and a **night preview**. Every seat can still be sat on.
- **Buy or make:** Coyle's sells a few pieces each day from a stock that changes; Nell takes orders for anything you've
  seen (it comes next day); benches make it cheapest.
- **About 80 furniture pieces at launch** in 12 groups, then a set for each friend and each region.

---

## 1. What Hollow Acre has today

| System | Today (files) | In this plan |
|---|---|---|
| Benches | Six: farming bench, furnace, weapon bench, armour bench, furniture bench, the stove, plus hand crafting (`benches.js`) | Kept and regrouped into nine trades, each with a teacher (section 2) |
| Recipe screen | A grid of recipe cards; the one you pick shows what it needs in green or red (`craftui.js`) | Kept; adds tabs, search, a "can make" filter, time, a queue and a quantity |
| Making games | Every recipe has one (`craftgames*.js`, `craftrecipes.js`, `mg4craft.js`, `mg4build.js`, `pantry.js`) | Kept as **By hand**; **Set it going** is added beside it |
| Recipes from skills | Locked recipes show greyed (`skillrecipes.js`) | Kept; more recipe sources (section 4) |
| Furniture | About 20 pieces, some with a choice of finish (`benches.js` FURN, `furn2.js`) | Restyled and grown to about 80 (section 9) |
| Placing | Carried in your hand; outline green or red; an eighth-of-a-metre grid; R to rotate; click twice to pick up (`carry.js`, `snug.js`, `furnrot.js`) | Kept, inside one Decorate mode |
| Building mode | Outdoors, with a survey grid; buildings can be moved (`buildmode.js`) | Kept |
| Wallpaper and floors | A pattern book: buy once, use in any room; Ward paper (`decor.js`) | Kept; paper goes wall by wall; more patterns |
| House upgrades | Nell's nine steps over days, with scaffolding (`houseup.js`, `housex.js`) | Reordered for the new story (section 7) |
| Sitting | On everything meant for sitting (`seat.js`) | Kept; seats by a lit hearth calm you |
| Lights | Lights you own: the tin lantern, Walt's brass lantern, Dunn's flashlight (`lights364.js`, `lights365.js`) | Kept for carrying; new placed lights for the house and yard |
| Storage | None: storage crates are only decoration; the bag can grow | **New:** real chests and larders |
| Friends' cabins | Each farmhand's own cabin, built up by Nell (`mpcabin.js`, `fhouse.js`) | Kept |
| Shops | Shops you walk into, with stock (`stores330.js`, `shops.js`, `shopsbig.js`) | Coyle's adds a rotating furniture corner; Nell's catalogue |
| The Ward bundles | Six bundles at the church that gated the old story (`progress.js`) | Gone with the old story; replaced by the Names (STORY_V2) |

---

## 2. The benches (the trades)

| Bench | Makes | Teacher, how you get it | When |
|---|---|---|---|
| **Grandpa's workbench** (in the shed) | Planks, handles, simple tools; it builds every other bench | Grandpa's (it's yours from day 1). Hollis shows it to you: "Use his. It's better than mine." | ch. 2 |
| **The kitchen stove** | Cooking | Ida, on the Supper bread | ch. 2 |
| **The farm bench** | Seed trays, sprinklers, fertiliser, animal feed, **crow rattles** ("Nobody in this valley makes scarecrows") | Ezra | ch. 2 |
| **The forge** (furnace and anvil) | Bars, tool upgrades, hooks, hinges, lamp bodies, bells, keys; blades for the old mine | Gideon, on sharpening Grandpa's tools | ch. 2 |
| **The carpenter's bench** | Furniture, shutters, fences and gates, signs, house fittings | Nell | ch. 3 |
| **The lamp bench** (an oil press and a chandler's pot) | Lamp oil from seeds; candles from wax or tallow; wicks; lamp glass from the furnace | Agnes, as part of the keeping | ch. 3 |
| **The sewing table** (with a loom) | Cloth, curtains, rugs, mirror cloths, coats and work clothes | Iris Vale, a Promise | ch. 3 |
| **The stone bench** | Cut stone, hearths, stone floors, a grindstone | Maud | ch. 7 (Old Marrow) |
| **Hollis's machines** | Today's chained machine lessons: the tractor, the still, the keg, the press machines | Hollis, Promise chains | ch. 3 on |

**Regional benches** (one each, at your base there):
- **Wickham:** the printer's paper (wallpapers) and chapel candles.
- **Black Lake:** sand into glass, reed mats, nets and boat lamps.
- **Old Marrow:** slate and stone.

**On the No. 9:** the baggage-car bench makes the train plan's night prep: door wedges, lure lamps, oiled hinges and
keys. Same screen, a short list (section 12).

**Merged:** today's weapon and armour benches fold into the forge (blades) and the sewing table (coats). Fewer benches,
and each one is a person.

---

## 3. How crafting works

**Since decision 162 (`MINIGAMES_V3.md`):** *By hand* is only there where a person of the story teaches it: the saw at Grandpa's workbench, the dough at the stove, the forge at Gideon's anvil, Ezra's block. Everywhere else the bench makes the thing, and a thing gets better the more of it you've made. What this paper says of "today's making games" below and in sections 0, 11, 12, 15 and 16 (question 1) is read that way.

1. **Walk up to a bench and interact.** The bench screen opens (section 11.1).
2. **Pick a recipe card.** It shows a picture of the thing, one line on what it's for, what it needs (have and need, green
   or red), the time, how many it makes, and **where to get anything missing** ("Coyle's", "the quarry", "the lamp
   bench").
3. **Choose how to make it:**
   - **By hand:** today's making game. It's done at once. Done well, you get a bonus (a spare, a finer finish, more oil).
     Done badly, it still makes the thing.
   - **Set it going:** the bench works by itself (game time, below). The finished thing waits on the bench with a small
     marker over it. Each bench has **three queue slots**. Upgrade a bench at the forge for a fourth.
4. **Ingredients come from your bag and from storage** in the same room or yard. Nothing needs carrying over first.
5. **Pick up the results** by touching the bench (everything that's done comes off at once).

**Bench times** (game time; a game hour is about 42 seconds by day):

| Kind of thing | Time |
|---|---|
| Planks, wicks, simple food | 15-30 min |
| Bars, oil, candles, cloth | 1 h |
| Furniture, tools | 2-4 h |
| Big pieces (a piano, a bed, a hearth) | 8 h, or overnight |

---

## 4. Where recipes come from

| Source | Examples |
|---|---|
| **Each bench's starter set** | taught by its person when you get the bench |
| **Skill levels** (today's system, kept) | a pie at Farming 3, the iron bar at Mining 1 |
| **Grandpa's pattern book** | pages found round the farm: his own chair, his shutters, his lamp's parts |
| **Friends** | each friend's heart scenes give their **furniture set** (Agnes's rocker, Caitlyn's store shelves, Otto's tackle cabinet) |
| **Story** | the Keeper's lamp upgrades; the ring of lamp hooks for Harvest Night |
| **Regions** | each region's chain gives its bench and its recipes |
| **Coyle's recipe cards** | a few for sale each week |
| **Festivals** | the Lantern Dance's paper lanterns; Hollow Fair prizes |

A locked recipe still shows on its bench, greyed, with one line on how to get it ("Nell, at 4 hearts"). The story never
locks anything it needs.

---

## 5. Materials and chains

| Raw | Worked (bench) | Goes into |
|---|---|---|
| Logs | planks (workbench) | furniture, fences, shutters, the house |
| Stone | cut stone (stone bench) | hearths, floors, paths |
| Copper and iron ore | bars (forge) | tools, hinges, bells, hooks, lamp bodies |
| Sand (Black Lake) | glass (forge) | lamp chimneys, windows, jars |
| Sunflower, flax and pumpkin seeds | **lamp oil** (lamp bench) | every lamp, the Keeper's window lamp |
| Wax (bee box) or tallow (Ezra) | candles (lamp bench) | candles, candelabras |
| Flax and wool | cloth (sewing table) | curtains, rugs, mirror cloths, clothes |
| Reeds (Black Lake) | mats | rugs, baskets |
| Slate (Old Marrow) | slates | roofs, floors |

**The night runs on the farm.** Seeds become oil and oil keeps the lamps lit, so a good field means safer nights. Oil is
also sold at Coyle's, at a price.

**Tool tiers** stay as today (rusty, copper, iron, and on), and each opens something: iron for the stumps in the woods
behind the farm, cut stone for the falls stair.

---

## 6. Things that matter at night

The Hollow's rules (STORY_V2 2.2): it can't move while seen, it won't go into light, it hears names, reflections
don't count. You can't hurt it; you can only hold it. So what you make can't fight it. It changes what it can see and
what you can see.

| Thing | Bench | What it does at night |
|---|---|---|
| **Oil lamp, hanging lamp, candelabra** | forge, lamp bench | Lights a room. Burns oil (a lamp about one night per fill; candles last two nights) |
| **Candles** | lamp bench | Cheap, short light; a candle in a window counts as a lit window |
| **The Keeper's window lamp** | story | The chore lamp. Three stages: Grandpa's tin lamp, then mended brass, then a glass storm lamp. Each burns longer, and the brighter it is, the further back it stands |
| **Lamp post** | forge | Outdoors: a ring of light it won't cross. Burns oil; fill it once a week |
| **Hearth or stove** | stone bench, forge | Warmth: cold nights drain energy, and sitting by a lit fire lowers fear |
| **Shutters** | carpenter | Closed: it can't look in, and you can't see out. No faces at the glass, but it can move unwatched (by morning it's a step closer). A real trade-off |
| **Curtains** | sewing table | It can't see in; light still shows out |
| **Mirror cloth** | sewing table | An uncovered mirror at night is a reflection, and it can move in one. A covered mirror can't be used that way. Grandpa covered every mirror (Agnes tells you why) |
| **Door bell and fence chimes** | forge | They ring when something touches the door or the bounds fence: a fair warning |
| **Crow rattles** | farm bench | Keep the crows off the crops (the valley's way; nobody makes scarecrows) |
| **Ward paper** (today's) | Wickham's printer | Decoration only. Everett tests it in his notebook: "Painted knots don't work. (Tried.)" |

**The Home rating** (per room, shown in Decorate mode as up to five small lamps):

| Part | What counts |
|---|---|
| **Light** | lamps lit after dark |
| **Warmth** | a lit stove or hearth |
| **Lived-in** | a bed or seats, a table, a rug, something on the walls |

What it does, all small and clear:
- Sleep in a room rated 4 or 5 and you wake rested (a little more energy), and fear fades faster in that house.
- The Hollow stands further back from the windows of a well-lit house.
- A low rating has no penalty; you just miss the bonus. The dark invites the window scares, as today.

**Where it all pays off: the Long Night** (STORY_V2 ch. 10). With the Hollow unkept while you were on the No. 9, you
and Caitlyn hold the farmhouse until dawn. Everything in this section is tested at once: lamps in every window, the oil
you've pressed, the hearth, shutters, mirror cloths, the door bell, and Tuck at the window it is behind. A house you've
looked after makes the night easier, never impossible; the story gives you enough oil to get through either way.

---

## 7. The farmhouse you bring back to life

Grandpa's farmhouse stands where it stands (approved; the farm doesn't move on the approved map), because the story needs
its window facing the hill field, and it needs windows on more than one side, with shutters, for the Long Night. It starts
run-down but lived in: his cup on the table, one room, the lamp window. Nell restores it in stages. You order at her
counter, pay in coins and materials, and she works on it for a day or three with scaffolding up while you live in it.
**Nothing you've placed is ever moved or lost.** No stage can be skipped.

| Stage | What Nell does | It opens | Story |
|---|---|---|---|
| 1. Mend it | Roof, glass, paper, the door rehung | decorating; one room | ch. 2 (Nell's promise) |
| 2. The kitchen | A kitchen through the back wall; the stove moves in | the kitchen | ch. 3 |
| 3. The hearth | A stone hearth in the front room (Maud's stone) | warmth for the whole ground floor | ch. 3-4 |
| 4. Build it out | A second ground-floor room; the lamp window becomes the front room's | 2 rooms | Act Two |
| 5. The upstairs | Bedrooms | a spouse can move in (their own room) | any time after |
| 6. The porch | A covered porch with a rail and a bench | sitting out at dusk with the lamp | any time |
| 7. The cellar | A stone cellar | the big storage room (and a door you'll listen to at night) | any time |
| 8. The attic | Grandpa's things; a window on the Acre | his trunk (a story room: Grandma's photographs) | after ch. 9 |

**The outside, mix-and-match,** from Nell's catalogue. Each part is bought once and kept through every stage:

| Part | Choices at launch |
|---|---|
| Roof | cedar shingle, tin, slate (after Old Marrow) |
| Walls | clapboard in five colours, log, fieldstone |
| Door | four |
| Windows and shutters | four |
| Porch rail | three |

Everything is rural, weathered, ours.

**Other buildings** (placed and moved freely in building mode, as today): barn, coop, tool shed, and **Grandpa's
workshop** (restored by Nell: a small building with a big inside, for your benches and chests). The greenhouse and
anything else that exists today is kept. Each has a cap per farm.

---

## 8. Decorating

**Decorate mode** (the Decorate button in any house or yard you own):
- The HUD clears and a faint grid lies over the floor.
- The top bar shows the room's name and its Home rating.
- A tray along the bottom has tabs: **Furniture, Walls, Floors, Lights and windows, Storage, Outdoor.** Each card shows
  how many you own.

**Placing (today's rules, kept and gathered here):**
- Drag a piece in. Its footprint shows green where it fits and red where it doesn't. It snaps to the eighth-of-a-metre
  grid, snug against walls and other pieces.
- **Wall pieces** (pictures, shelves, clocks, lamps on brackets, curtains) only go on walls, and snap to the wall.
- **Rotate** (R, or the button) for any piece drawn with more than one facing.
- **Tap a placed piece** to move it, turn it or put it away. Nothing ever breaks when picked up.
- **Fences and gates join up by themselves**; paths and outdoor floors lie flat.
- **Undo** the last five changes.

**Walls and floors:** pick a paper and tap a wall to paper that wall, or hold for the whole room. Pick a floor and tap
the floor. Patterns are bought once and used everywhere (today's pattern book).

**Night preview:** a toggle that shows the room as it looks after dark with your lamps lit, so you can see where the
dark corners are before night does.

**Sitting:** every seat can be sat on (`seat.js`). Sitting rests energy slowly; by a lit hearth it lowers fear. Two
people can share a bench or settee, and your spouse sits with you in the evenings.

---

## 9. The furniture

About 80 pieces at launch, in these groups (today's pieces are restyled into them):

| Group | Examples | At launch |
|---|---|---|
| Seating | rocking chair, kitchen chair, stool, settee, porch bench, church pew (salvaged) | 12 |
| Tables and desks | kitchen table, side table, writing desk, card table | 8 |
| Beds | iron bedstead, quilt bed, cot, the spouse's bed | 4 |
| Storage | chest, larder, wardrobe, dresser, tool rack, seed cabinet | 10 |
| Lights | oil lamp, hanging lamp, candles, candelabra, wall sconce, lamp post | 12 |
| Hearth and warmth | stove, hearth surrounds, a log basket, an outdoor brazier | 6 |
| Windows and mirrors | shutters, curtains, mirror, mirror cloth | 8 |
| Walls | pictures, clocks, calendars, shelves, the **Names board** (each name you return goes on it) | 10 |
| Floors | rag rugs, braided rugs, runners, reed mats | 6 |
| Kitchen | dresser, washtub, pie safe | 4 |
| Outdoor | fences and gates, paths, planters, signs, mailbox, crow rattle, chimes | 15 |
| Patterns | wallpapers 12, floors 10 | 22 |

**Sets come later**, about five pieces each:
- **one per friend**, from their heart scenes (section 4);
- **one per region** (Wickham's printed papers and chapel candles; the lake's boat lamps and reed mats; Old Marrow's
  slate and stone);
- **the train's First-class pieces**, after the story;
- **festival pieces** (Lantern Dance lanterns, Hollow Fair prizes).

**Where furniture comes from:**

| Source | How |
|---|---|
| **Your benches** | cheapest; set it going or make it by hand |
| **Coyle's furniture corner** | four pieces a day from a stock that changes daily, plus the basics always. It grows when Caitlyn's back room is restored (her Promise chain) |
| **Nell's catalogue** | order anything you've seen anywhere (in a shop, a friend's house, a region): dearer, delivered next morning |
| **Friends** | their set's recipes, and a gift piece now and then |
| **Story and festivals** | the Keeper's lamps; the Lantern Dance; the Hollow Fair |
| **Regions** | each region's shop sells its set |

---

## 10. Storage

| Piece | Slots | Notes |
|---|---|---|
| Chest | 24 | name it, pick its colour |
| Big chest (forge-banded) | 36 | |
| Larder | 24 | food only; food in it doesn't spoil |
| Wardrobe | 24 | clothes only; the wardrobe screen (`wardui378.js`) reads it |
| Dresser | 12 | anything |
| Tool rack | 8 | tools only |
| Seed cabinet | 24 | seeds only |

- **Benches take from storage** in the same room or yard (section 3).
- **"Put away" button:** in any storage screen, it puts everything from your bag that this box already holds into it.
- **The bag** still grows as today.
- **On the train:** tools go into checked baggage when you board, as the train plan says; food and your lantern stay
  with you.

---

## 11. The screens (described; the art comes in the UI step)

**Phone rules for all of them:** one pop-up at a time, buttons that never overlap, big touch targets, no flicker. On a
phone, every two-panel screen becomes a list that opens a sheet.

### 11.1 The bench screen
- **Top:** the bench's name and its person's small portrait. Tabs for the bench's kinds of thing (at the carpenter's:
  Furniture, Fittings, Outdoor). A search box. A "Can make" filter. Sort by name or by what's new.
- **Left:** recipe cards in a grid. A green dot means you can make it now; greyed cards are locked, with how to unlock
  them; a small "new" tag marks new ones.
- **Right:** the picked card in full (picture, one line, needs with have and need, where to get what's missing, time,
  yield), a quantity stepper, and two buttons: **By hand** and **Set it going**.
- **Bottom:** the bench's queue, three slots with time left. Tap a done slot to pick it up.

### 11.2 Decorate mode
Section 8. One more thing: the first time you open it, Nell walks you through it in three lines (place, turn, paper a
wall).

### 11.3 Storage
- **Left:** the box's slots, its name (tap to rename) and its colour.
- **Right:** your bag.
- Buttons: **Put away** and **Sort**.

### 11.4 Shops and the catalogue
Shops are the shops you walk into, as today. Coyle's furniture corner and Nell's catalogue use one screen: pictures in a
grid, a price, "owned: 2", and **Try it** (it drops a ghost of the piece into your house so you can see it there before
you buy).

### 11.5 The corkboard (the job board)
- Three notices a day, pinned over the old MISSING posters (STORY_V2, ch. 4).
- Each notice: who, what, by when, the pay.
- Take one and it goes into your order book.
- A small "!" over the board when there's a new one.

---

## 12. Regions and the train

- **Each region's base** (your room at the Lantern Inn, Nan's boathouse loft, Maud's quarry hut) is a small room you can
  decorate, with a bed, a chest and the region's bench.
- **Regional materials** make regional sets, and some feed the night at home: glass from the lake for brighter lamps,
  slate from Old Marrow for the hearth.
- **On the No. 9:** the baggage-car bench lists the train plan's day prep (door wedges from offcuts, lure lamps from tin,
  wick and oil, oil for hinges, keys swapped or bought). It uses the same bench screen, **By hand** only (the train's day
  is short). The train's own rules stand: train items live in the normal bag.

---

## 13. Multiplayer

- **Grandpa's farmhouse is the host's.** The host can let friends decorate it (a setting, off by default).
- **Each farmhand has their own cabin** on Homestead Lane, restored by Nell in the same stages and decorated only by its
  owner (today's `mpcabin.js` and `fhouse.js`).
- **Benches on the farm are shared.** A queue slot belongs to whoever set it going, and its result goes to them. If they
  have left, it goes into the nearest farm chest.
- **Storage is shared by default.** Any chest can be marked "mine".
- **Unlocks:**
  - Recipes are per player.
  - House stages and benches are per farm: built once, for everyone.
  - A friend's set is learned by whoever earned it.
- **Light is for everyone:** a lamp placed by anyone lights for all, and the Hollow obeys every light.
- **The Home rating** belongs to each building.

---

## 14. Progression at a glance

| Chapter | Crafting and the house |
|---|---|
| 1 | Grandpa's tools; the stove (kick it); the window lamp |
| 2 | Grandpa's workbench; the farm bench, the forge and the kitchen through the promises; Nell's first stage, Mend it; Decorate mode opens; the first chest |
| 3 | The lamp bench (oil, candles); the carpenter's bench; the sewing table; shutters, curtains and mirror cloths; the kitchen and hearth stages; the Home rating appears |
| 4 | Lamp posts; door bells and chimes; the Keeper's lamp, second stage |
| 5-7 | The regional benches and sets; glass, slate and stone; the stone bench; the Keeper's lamp, third stage |
| 9 | The baggage-car bench |
| 10 | The Long Night at the farmhouse tests the night things and the Home rating |
| 11-12 | The lamp hooks for the ring (Gideon makes new ones to hang beside Grandpa's rusted ones at the corn's edge); every lamp you own can be carried to the Acre |
| After | Nell's attic; Mending the town (today's `mending.js`); every set |

---

## 15. What changes from today, and old saves

- **Kept:**
  - the making games, as **By hand**;
  - the recipe cards, given tabs, search, a filter, time and a queue;
  - placing by carrying, the green and red outline, the fine grid, rotating, building mode;
  - sitting on everything, the pattern book, Nell's house stages, friends' cabins, the lights you carry, the shops,
    Mending.
- **New:**
  - **Set it going** with a queue;
  - real storage, and benches that take from it;
  - the night things (placed lamps, oil, shutters, curtains, mirror cloths, chimes, lamp posts) and the Home rating;
  - paper wall by wall, the mix-and-match outside, Night preview, Try it;
  - Coyle's rotating corner and Nell's catalogue;
  - sets, regional benches and the train's bench.
- **Merged or gone:** the weapon and armour benches fold into the forge and the sewing table; the Ward bundles go with
  the old story; Ward paper stays as decoration.
- **Old saves:** they start over, as already ruled for the new story and world. The character's look can be carried
  into the new game from the creator. Nothing else carries.

**Suggested build order** (each piece ships on its own, behind the same switch as the rest of the rebuild):
1. The bench screen v2 (filters, search, queue, Set it going) and real storage.
2. The night things and the Home rating.
3. Decorate mode v2 (wall-by-wall paper, outside parts, Night preview, Try it).
4. The furniture list, drawn in the new style (with the art rebuild's world phase).
5. Nell's stages for the new story.
6. Sets, regions and the train's bench.

---

## 16. Questions for the owner: ANSWERED (owner, Dec 6)

| # | Question | Answer |
|---|---|---|
| 1 | Keep the making games as "By hand" beside "Set it going" | **Approved** |
| 2 | Real storage chests, with benches taking from them | **Approved** |
| 3 | The house at night (lamps, hearth, shutters, curtains, covered mirrors) and a small Home rating | **Approved** |
| 4 | Grandpa's house stays where it is; other buildings move freely | **Approved** (and the approved map keeps the farm where it is) |
| 5 | Fold the weapon and armour benches into the forge and the sewing table | **Approved** |
