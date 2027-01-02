# The No. 9 rebuild: owner rulings and status

Kept in the repo so it survives a lost working copy. `rebuild_plan_v6.html` is the approved plan (open it in a browser).

## Status (2026-12-04)
- **Released and playable:** desktop 1.1.5 and the web game. Menu > Settings > "Test: ride the No. 9 (6 days)": six days and
  six nights on the old 190-car placeholder train, every class open by day.
- **Rebuild v6:** plan approved with all six recommended answers. B0 (floor plans as data, window data and scenery layers,
  running numbers, sit points) and B1 (Third coach art, locked at 5.5/10) were built in a working copy that was lost when
  the session's container was replaced before they were committed. They must be rebuilt. **Lesson: commit tested dev-only
  work to the branch (outside the release build) at the end of every batch, so a lost container loses nothing.**
- B2 (Third dining, tavern, games, observation car) had not started.

## Owner rulings for the train (short)
- 190 cars. Four class blocks of 20+ cars (Third, Second, First, Suite), each with its own dining, bar and activity cars;
  head end with mail and crew cars; 97 freight, two helpers, the guard's van. Reversed order: Third behind the head end.
- Every car planned (no random scatter), no copy-paste (layout plus details vary per car), proper size, train-like
  furniture, a visible luxury ladder between classes. Room numbers run along the whole train (berth 7 is now 197).
- Every seat sittable. Every window shows moving scenery, day and night. Cutscenes: approach, boarding, stepping down.
- Days full of fun things to do; nights you can't just hide through (forced tasks, fear while hiding, wearing-out spots).
- Train items live in the normal inventory; tools go into checked baggage on boarding, food and the lantern stay with you.
- The night panel is narrow: no buttons, no "No. 9", only the night's name and the dawn countdown.
- The ghoul is the only monster on the train and hunts only at night. Six days and six nights per trip; for now the trip
  goes nowhere (you step down at Marrow Halt).
- Judging: blind pixel critic, one per round, lock after round 2 or at a 5-5.5 plateau. Show the owner stills and GIFs.
- Light: never a see-through glow overlay; light is painted into walls and floors in hard steps; lamp glass is the
  brightest pixel.

## Lessons from B0 and B1 (rebuild with these)
- Sections 1.5 tiles (48 px) to fit the 16-tile car body; walkway rows 0.75 tile; the player's collision body 0.4 tile
  inside the new cars; trains run left, numbers rise left to right; window panes 24 px; tunnel portal 1.2 m.
- Seats read as seats only with slats, the seat plane the lightest wood, a dark band under the front lip, the back a step
  darker, and the iron end frame at the aisle end. Third stays grey, brown and buff (olive bedding read as Second).
- Compartments read as stalls until they had sliding doors, number plates and enclosed toilets.
- Night: each lamp lifts only its own wall and floor; pieces get two darker night shades by distance to the nearest lamp.
- The buffet car's front walkway in the plan's grid has no straight gap; fix the grid before building it.
