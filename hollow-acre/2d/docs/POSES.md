# Real poses, in the order they are needed (OWNER_QUEUE 87: people use their own limbs)

HOLD, RAISE and GIVE are the three everyone gets (four facings; the arm that hung down is gone; the hand's place is noted for each frame).
Until somebody has a pose, they stand and the thing isn't shown. Tick a line when it is in the game.

## The player
Main line of chapter 3
- [ ] RAISE, N, the lantern in the hand held up to a lamp at head height (about 1.3 s): lighting a porch lamp, taking the flame back
- [ ] RAISE, N, one hand to shoulder height: lighting or filling the window lamp, taking the flame from it
- [ ] HOLD LOW, all four facings, the lantern held down and out: touching it to a boundary stone
Small errands of chapter 3
- [ ] RAISE, N, both hands: hanging the coat on its hook, hanging the mirror cloth, taking the coat off the fence post
- [ ] CLIMB, N, about four frames: the ladder in the corn
- [ ] KNOCK, N, a fist at chest height: Maud's rock

## The townspeople
Chapter 3
- [ ] Everett: HOLD his notebook, and WRITE in it (S, E, W)
- [ ] June: GIVE (takes the brass button), then HOLD it (S or E)
- [ ] Otto: HOLD in both hands (the knife)
- [ ] Abel: HOLD in the palm (the whistle)
- [ ] Hollis: HOLD the paint brush
- [ ] Caitlyn: RAISE, N, to a kitchen shelf
- [ ] Maud: GIVE, N, one hand flat on the rock

## Tuck
- [ ] standing and walking with a leaf in his mouth (E, W)

## The scenes of chapters 1 to 3, in the artists' order (from the cutscene builder; "black" = the mourning sheet)

| Scene | Person, facing | Pose | Thing |
|---|---|---|---|
| Funeral | Hollis E, Gideon E, Silas W, Abel W, black | HOLD, both fists before the belly | a rope (when all four have it, the ropes go from the stakes to their hands) |
| Funeral | Agnes S, Otto E, June W, Everett W, black | HOLD, the fist beside the face, not in front of it | an umbrella |
| Funeral | Orla E, black | HOLD | an umbrella |
| Wake | Hollis E, Otto E, black | HOLD | a mug |
| Wake | Silas W, black | HOLD | a plate |
| Wake's end | Everett E, black | GIVE | his map |
| The will | Pastor Hale S (his book stays in the other hand) | HOLD | the paper |
| Hoe, seed, water | Mae E | GIVE, open hand | nothing (at the crate) |
| Hoe, seed, water | Everett E | GIVE, straight arm | nothing (he points) |
| Nine turnips | Everett E | HOLD | a slip and a pencil |
| Supper | Pastor Hale W | RAISE | his mug |
| Supper | Dunn N | RAISE | nothing (he takes down the lamps) |
| The bounds | Agnes W and N; Dunn, Hollis, June N | HOLD, or that arm hanging free | a lantern |

Work poses, later: Ida S kneading; Ezra kneeling E and W, and S pushing a sack; Hollis kneeling. Agnes, Dunn and Quinn have folded hands, Hollis, June and
Corwin full ones: until they have a free arm their lanterns stand on the ground beside them.

How a pose arrives (people3.js, no scene is touched): `clips:{hold:{N:[row,frames],...}}, poses:{hold:['hold',[0],.3]}, hand:{..., hold:{S:[x,y],...}}`: the
middle of the fist, from the feet; a list of points if it moves from frame to frame. `raise` and `give` the same.
