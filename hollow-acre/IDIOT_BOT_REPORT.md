# Idiot bot report

The owner asked for a bot that plays the game like a complete idiot, to find the flaws that hit people who make dumb
decisions, don't read anything and try to skip what matters. This is what it found. Nothing in the game was changed: the
findings are for triage.

The bot is `2d/tools/idiot_bot.js`. It is built on the playthrough bot (`2d/tools/review/`). It does these things:

- skips every note, talk line, tip and cutscene without reading;
- ignores the goal bar and wanders off;
- mashes the talk and tool keys on people, furniture, doors, water and the bin;
- opens and closes menus fast, clicking whatever is in them;
- throws away, eats and sells things in the wrong order, and uses the wrong tool on the wrong thing;
- sleeps at silly hours, or stays out past 2 AM;
- runs into walls and wiggles into corners;
- quits mid-scene or mashes F5, then presses Continue;
- changes settings while walking;
- types junk into every text box (HTML, very long text, emoji);
- on a phone, taps at random, multi-taps, drags off the screen and turns the phone.

With two players, both play like this on one farm: a host and a farmhand, over a local relay. Now and then the bot takes
one careful story step, so it gets past the first goals.

## How it was run

`node hollow-acre/2d/tools/idiot_bot.js <url of a readable build> <outdir> --seeds 1-30 --mins 3.5 --par 3`

- **The build:** the shipped game, without `?hd=1`. Its game code is commit e7259c5b; the later commits change only the
  `?hd=1` art.
- **Main run:** 30 seeds and 1,925 actions. Each run had 3.5 minutes of careless play:
  - 18 on a desktop, 6 on a phone (touch, iPhone 13 size), and 6 with two players.
- **Checks after every action:**
  - page errors;
  - NaN or negative values;
  - key items, tools, car parts or story progress going backwards;
  - what the goal needs being thrown away or sold with no question asked;
  - broken UI (two panels at once, the game paused with nothing on screen, a key or the joystick stuck down);
  - every few actions, whether the player can still walk.
- **At the end of each run:**
  - quit and Continue, checking that the save loads and loads what was saved;
  - a careful player, the playthrough's own story driver, tries to carry the story on for 100 s;
  - every fourth seed also tries "New game" over the saved farm.
- **Re-checks:**
  - seeds 4 to 9 were run again with the final bot, after the bot's own false alarms were fixed (listed at the end);
  - each finding marked *verified* was also reproduced by a short scripted test.

A seed repeats the bot's choices, and the game's `Math.random` is seeded too. Seed 2 run twice made the same first 14
moves, then drifted as timings differed (see the end). To look again at a finding, run its seed:
`--seed N --mins 3.5`, and add `--mode desktop|touch|coop` if it isn't a mixed run. The bot writes
`<outdir>/findings.md`, ranked, with a screenshot and the last actions for every finding.

**What it did not find:**

- **No unwinnable state.** After all 27 runs it could judge, the careful player carried the story on. It got to "Ruth's
  ribbon" in 20 of them. The other 3 runs were aboard the No. 9 test ride (finding 4), where it can't judge.
- **No soft-lock, no player stuck in the world, no NaN or negative value.**
- **No save that loaded something other than what was saved, and no key item lost.** The bag's bin refuses tools
  ("Grandpa would know").
- **No name or typed text put on the page as HTML.** The bot tried `<b class="idn">`, `<img onerror>`, right-to-left
  marks and 300-letter strings in the name box, the chat and every other box.

## Findings, worst first

### 1. New game on the title silently replaces the saved farm
*Lost progress, no question asked. Verified in 7 of 7 runs that tried it: run 2 seeds 1, 5, 13, 17, 21, 25 and run 3
seed 5.*

With a farm saved, the title offers Continue and New game. The trigger is a mis-tap on New game, which is the big button
under Continue:

1. New game opens the creator and the drive in with no question.
2. As soon as the new farm's letter is read and its scene ends, the old farm's save is overwritten.

Nothing keeps a copy the player can get back:
- The only other copy is `hollowSave1_morning`, which death.js uses.
- The new farm's first morning overwrites that too.
- The title never offers it.

A question before New game, when a save exists, would close this; so would keeping the old save one step back.

Screenshot: `idiot_bot/01_new_game_overwrites.jpg` (the new farm, minutes after the old one was replaced).

### 2. Sound off and on again breaks most of the game's sounds, and throws an error every time one plays
*Page error. Seed 3 (phone), where the idiot tapped the Sound button; it threw 80 times in that run. Verified.*

To reproduce: switch Sound off, then on (the speaker button, or `sndSet('off')` then `sndSet('on')`), then play.

- 24 of the 37 sound effects throw "Failed to execute 'connect' on 'AudioNode': cannot connect to an AudioNode belonging
  to a different audio context":
  - every footstep, till, plant, water, harvest and coin;
  - the swing, the page and heart sounds, the stingers, the car.
- They stay silent from then on.

The cause:
- Switching back on makes a new audio context.
- The Settings volume buses `A.b7Fx`, `A.b7Ui` and `A.b7Amb` (settings367.js) stay on the old, closed one.
- sfx376.js rebuilds them only on one path through `A_out`, which the failing sounds don't take.

Screenshot: `idiot_bot/02_sound_toggle_errors.jpg`.

### 3. A movement key gets stuck after the code box: the player walks on by themselves
*Broken UI. Seed 9, the host, with A; seed 25 with Enter. Verified.*

To reproduce, walking with any direction key:
1. Press T, which opens the code box ("A code from the valley"); Settings → Enter a code does the same.
2. Let go of the key while the box is open, then press Escape.
3. The player keeps walking with no key held. In the test it walked 4.4 m in 1.5 s, until that key is pressed and let go
   again.

The cause: the box's input stops `keyup` (fixes310.js, `#cheatIn`: `inp.addEventListener('keyup',e=>e.stopPropagation())`),
so the game never hears the key let go. Any key released in the box stays down: the Enter case in seed 25 is the same thing.

Screenshot: `idiot_bot/03_code_box_stuck_key.jpg`.

### 4. One press in Settings boards the No. 9 for its six-day test ride, with no question
*Lost progress, no question asked. Seen in run 2 seeds 15, 21, 24, 28, run 3 seeds 6 and 9, and in a trial run. Verified.*

"Test: ride the No. 9 (6 days)" is the first row of the Settings page (n9test.js). One press or tap boards at once:
- the porter takes every tool and everything that isn't food or the lantern;
- the farm waits for six in-game days.

An idiot found it within minutes in most runs that were allowed to press it. Only one seed in three was, so the bot didn't
spend every run on the train. Seed 28 got there by random tapping. Meanwhile the goal bar still shows the farm's goal: "Sell
— harvest ripe crops…" at 2 AM, in the third-class coach.

If the row is meant to ship, a question first ("Six days aboard, away from the farm?") would stop the accident. If it isn't
meant to ship, it should be hidden outside test builds.

Screenshot: `idiot_bot/04_test_ride_one_press.jpg`.

### 5. A farmhand on a friend's farm can board the "single player" No. 9
*Two players. Run 2 seed 24 and run 3 seed 9, both the farmhand.*

The No. 9's guards ask `mpOn()`, which is `S.world.mp`:
- the test row (n9test.js), the trip (n9trip.js) and the night run (n9night.js) all use it;
- a world made with "Play with friends → Make a world" sets it;
- a farm shared with `hostStart` (the "you're hosting, farm code …" path) doesn't.

So on a shared farm the farmhand boards the test ride, and the porter takes their tools on someone else's farm. In run 3
seed 9, after quitting, "Join farm" on the title didn't get them back in.

Screenshot: `idiot_bot/05_farmhand_on_test_ride.jpg`.

### 6. When the host quits and continues, the farm isn't shared again and the friend is sent home
*Two players. Seen in run 2 seeds 4, 9 and 19; verified with a focused test.*

When the host reloads or quits and presses Continue:
- they come back to their farm, no longer hosting (`HOST.role` null, no farm code);
- the farmhand sees "The host's game has gone quiet. Waiting for them to come back.";
- about 75 s later the farmhand is sent home;
- the host is never told the farm closed, or that a friend was waiting.

Continuing as the host could share the farm again under the same code, or say that it no longer is.

The run 2 versions of this said "told: nothing". That part was the bot's relay, which didn't signal a closed page. It is
fixed; the focused test uses the fixed relay.

Screenshot: `idiot_bot/06_host_quits.jpg` (the farmhand's screen, 2 s after the host continued).

### 7. Quitting in the first minutes loses everything: there is no save until the farm letter is read
*Lost progress. Run 2 seeds 17, 25 and 30, and a trial run.*

The game makes its first save only once the note on the cabin door is read and its scene has ended. A player who quits
before then, by closing the tab, mashing F5 or quitting mid-drive, comes back to a title with only Begin:
- the character they made is gone;
- the drive and the opening are gone too.

This may be by design. It surprises anyone who sets up a character and leaves.

Screenshot: `idiot_bot/07_no_save_before_letter.jpg`.

### 8. A farmhand with no farm of their own gets no Continue back to the friend's farm
*Two players. Run 2 seeds 14, 24 and 29, run 3 seed 9.*

The title's "Continue · <host>'s farm" (host.js) only appears beside the player's own save. A friend who joined straight
away, and never read their own farm's letter, has no save. After quitting they see only Begin, and must find the farm
code and join again.

Screenshot: `idiot_bot/08_farmhand_no_continue.jpg`.

### 9. Escape doesn't close the wardrobe
*Broken UI, minor. Seed 8; checked on desktop and phone.*

The wardrobe (the creator, opened from the menu) ignores Escape, though every other panel closes with it. Only its own
Cancel or Done gets out. An idiot pressing Escape again and again sits there for a minute. The bot first flagged this as a
soft-lock; Cancel works, so it isn't one.

Screenshot: `idiot_bot/09_wardrobe_escape.jpg`.

### 10. Panels open on top of the open menu
*Broken UI, cosmetic. Seeds 12 and 9.*

- The menu's Craft button opens Crafting over the Settings page instead of in its place.
- A farmhand pressing X with the menu open opens the shipping bin over it, because the world doesn't pause for a farmhand.

Both close in turn, so nothing gets stuck. It just looks like two windows at once.

Screenshot: `idiot_bot/10_panels_stacked.jpg`.

### 11. With two players, the farmhand can ship the host's first crop, leaving the host's "Sell" lesson waiting
*Two players. Run 2 seeds 19 and 29.*

The farmhand harvested and shipped the field before the host did. The host's first-day lessons ("Water", then "Sell") then
needed a new crop, and the careful player had to force them. It's not a soft-lock (the host can plant again), but the
host's first-day lessons can be done by the friend and still not count for the host.

### Prompts skipped unread
The bot lists every note, talk line and tip it skipped within 1.8 s whose words it couldn't find again in the journal, the
lore or the goal bar.

None of the ones it listed are lost:
- Caitlyn's lessons stay in the lesson strip;
- the seed box's note shows again on using the box;
- Agnes's belt-for-Whiskers line is repeated when you talk to her again;
- the farm's goals are in the goal bar.

The tutorial's Skip says "Tips are in the journal if you need them", and How to play stays on the title.

## The bot's own false alarms, found and fixed

The bot's first runs reported these, and none of them is a bug in the game:

- **"Two panels open at once"** was the map tab, which lives inside the menu.
- **The wardrobe as "nothing on screen":** it is a screen of its own that the playthrough's helper doesn't name. The bot now
  sees any large layer over the game.
- **"Stuck in the world" in the cabin:** the wardrobe's name box was taking W A S D, as it should.
- **The careful player "forcing" every step:** the player was aboard the No. 9, where only the farm's story is known. Such
  runs are now marked as not judged.
- **"The farmhand is never told the host left":** the relay never signalled a closed page.

Seeds 4 to 9 were run again after these fixes. The false alarms were gone, and findings 1, 4, 5 and 8 showed up again.

## Repeatability and what the bot can't see

Seed 2 run twice made the same first 14 moves, 13 of them alike in every detail. Then the runs drifted: one player stopped
0.4 m from the shipping bin and the other 0.8 m, so different buttons were there to press. Moves depend on what's on
screen, and timings differ between machines and loads. A finding's seed brings the bot back to
the same start and the same choices, and the finding's own record gives the last actions before it, so a short scripted
test can repeat it exactly. That is how the verified findings were checked.

What it can't see:

- **How far the idiot gets:** 3.5 minutes of careless play mostly stays in chapter 1 (the first goals, Sell, and the car).
  Later chapters were reached only by the careful player at the end of each run.
- **The phone is emulated:** Chromium's touch events at iPhone 13 size, not a real device.
- **Two players share a local relay,** not real WebRTC.
- **Nothing is judged by eye:** art, words and how it feels aren't checked. The playthrough bot and its review cover those.
