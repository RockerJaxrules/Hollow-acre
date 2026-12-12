# V2 player QA: integration sweep with ?hd=1 (Dec 12)

What this covers: the player sheet v2 (body, tools, 26 hairstyles, 4 beards, every clothing piece, patterns, 29 hats and the HUD
portrait) in real play with `?hd=1`. The question was where the v2 player looks wrong, breaks, or falls back to old art, and whether
the game is unchanged without the flag. I only inspected. No game code or art was changed, and nothing was committed.

Screenshots are in `tools/art2x/judge/v2_player_qa/` (gitignored). In this file a bare file name means that folder. The capture
scripts are in `judge/v2_player_qa/scripts/`.

## How it was run

- **Builds.** HEAD (`eabda688`) was built with `tools/build_release.py` in a scratch build folder (PIPELINE §6) and served as
  `test2d_rel367.html`. For the flag-off comparison I built the commit just before the v2 engine landed (`e7259c5b~1`) the same way.
- **Playwright scripts** (in `scripts/`): `h.js` and `qa.js` are the shared harness. It starts a new game, skips the tutorial, sets a
  look, composes every group and crops the view canvas around the player. It also logs every draw of the player's sheets and every
  v2 blit (`pl2Blit`), so each frame can be classed as "v2" or "old art".
- **Bodies and looks.** Both bodies, with these looks:
  - the default;
  - long hair with a cowboy hat;
  - full beard with round glasses;
  - a dress with riding boots;
  - a long coat;
  - the hood;
  - the sack hood;
  - dark skin with an afro.
  
  The crop top, low-cut top, mini skirt and short shorts were added where they mattered.
- **Viewports.** 1280x720 at DPR 1 (SCALE 2); 390x844 at DPR 3; 360x640 at DPR 2; and a window small enough for SCALE 1.
- **Tour bot.** `tools/inspect/tour.js --quick` ran with `?hd=1`: 40 stops, 0 page errors, 54-62 fps (headless). There are no
  v2-specific findings from the tour; its empty-screen and overlap flags are about the world, not the player.
- **Multiplayer.** Friends were simulated locally by injecting `CO.peers` presences, the same way `test_peers2x.js` does. No real
  network session was used.

## Blocking

### B1. When v2 is not available, the player falls back to broken art, and that happens all the time

When a look can't be drawn from v2, "today's path" with `?hd=1` is not today's clean 1x player. It is the old 2x hybrid: the adult
2x body with today's 1x hair and clothes doubled. PIPELINE §9 already says "a clothed look looks wrong, and the hair covers the adult
face".

- **What it looks like:**
  - the hair is a helmet down over the eyes;
  - the shirt is a band at the hips;
  - a grey undershirt shows across the chest.
  
  The HUD switches to today's 19x16 face at the same time.

  See `04_fallback_art_first_swing_and_unsupported_items.png`, `04b_fallback_undercut_zoom.png` and `04c_fallback_hud_faces.png`.
- **When it happens:**
  1. **The first swing of every tool after each load, and after any look change for a tool not yet composed.** Tool groups are only
     composed on first use (`pl2Start`: a group not built yet stays "today's swing from start to end").
     - Measured on a fresh game at full speed:
       - hoe: 24 of 24 frames old;
       - watering can: 38 of 44;
       - axe: 39 of 40;
       - pick: 39 of 40.
     - With the CPU slowed 4x the result is the same (`scripts/runR3.js`).
     - Picture: `04_...`, first cell (the first axe swing) beside the second swing (v2).
  2. **Wardrobe items with no v2 sheets.** These are offered in the maker and wardrobe with `?hd=1`, and wearing any one of them
     drops the whole player to this art (`unsupported_items.txt`, `04d_maker_hair_tab.png`):
     - 15 hairstyles: undercut, quiff, pompadour, fauxhawk, receding, cornrows, bowl, sideshave, waist, lank, sidetail, lowtail,
       plait, locs, gibson;
     - 6 beards: mutton, walrus, horseshoe, long, braided, scruffy.
     
     "Surprise me" landed on one of them in 29 of 60 tries (`scripts/dbg5.js`). The photo maker can also pick some of them
     (`photo381.js` `PH_STYLES` includes undercut, receding and bowl).
  3. **Any v2 sheet that fails to load** (`HD.bad`) gives the same result.
- **Repro:**
  - Start a new game with `?hd=1`.
  - Press 1 (hoe) and use it on soil. The whole first swing is the broken figure, and the second is v2.
  - Or open the wardrobe, go to Hair, pick Undercut and close it. The player and the HUD face both change.
- **Fix:**
  - Compose every tool group in idle time right after the move group, both at load and after each look change.
  - Either hide the 21 items while `?hd=1` is on, or draw them.
  - While a v2 group is missing, show the v2 idle or walk, or today's real 1x sheet, never the 2x hybrid.

### B2. Characters can turn invisible: two composes sharing a sheet

`pl2Get` lets go of every source sheet once its compose finishes (`pl2.js:74`, `hdFree`, which also closes the ImageBitmap).
`hdNeed` and `hdFree` keep no count of who still needs a sheet. So when two composes that share a sheet are pending at once, the
first one to finish frees the shared images. The second then composes with no layers (`pl2.js:87` skips a missing image), caches a
blank sheet under the right signature, and draws nothing until the look changes.

- **Friends (confirmed).** Three friends with the same body arrived together:
  - 2 of the 3 were invisible: only their shadow and name label showed.
  - `PL2.built` had `peer2|move` and `peer3|move` with 0 opaque pixels.
  - See `01_invisible_friends_race_full.png` and `01b_invisible_friends_crop.png`.
  - Repro: `scripts/runR.js`, part R2. In real play this is two friends with the same body coming on screen in the same moment, or a
    friend arriving while you recompose.
- **You (confirmed).** I changed tool grade while a straw-hat axe sheet was still composing. After that, the axe, pick and hoe
  swings drew only the tool and the shadow, with no body (`02_invisible_body_after_grade_change.png`, top row). The low-hat sheets
  are keyed per grade (`hats2.js:58`), so they can overlap like this.
- **Fix:**
  - Count references to each source in `hdNeed`/`hdFree`, or free them only when no pending compose lists them.
  - Never cache a compose that skipped a layer; retry it instead.

### B3. A female player wearing any of 27 hats swings with the male body

`hats2.js:58` composes the axe, pick and hoe groups from a copy of the look (`Object.assign({},w,{h2g:gr})`). The local player's body
lives in `S.look.body`, not in `S.look.w`. `wdBodyOf` only reads `S.look.body` when it is given `S.look.w` itself, so the copy reads
as body-less, which means male. `PL2.built` confirms it: `farmer|h2iron|axe = pl2_base_axe_m` for a female look.

- **What it looks like.** Every axe, pick and hoe swing pops to the male body: broader shoulders and chest, his hair cut, no lashes.
  It pops back on idle. `03_female_lowhat_draws_male_body.png` shows:
  - row 1: female, no hat;
  - row 2: female with a cowboy hat;
  - row 3: male with a cowboy hat, identical to row 2;
  - row 4: the witch hat, which is not a low hat, for comparison.
- **The 27 hats affected:** cowboy, straw, beret, toque, beanie, watch cap, slouch, fur hat, cap, trucker, backward cap, peaked,
  flat cap, newsboy, fedora, bowler, tricorn, bucket, boater, alpine, hard hat, sack hood, balaclava, miner's helmet, hood, earmuffs,
  deerstalker.
- **Repro:**
  - Pick Body: Female and Headwear: Cowboy hat.
  - Chop, mine or till. Watch the shoulders and face during the swing.
- **Fix:** carry the body into the copy (`Object.assign({},w,{h2g:gr,body:pl2Body(w)})`).

### B4. The character maker and wardrobe don't show the v2 player, and the new items can't be told apart

The preview figure and every thumbnail are today's 1x LPC sprite, even with `?hd=1`. `wduPreview` composes 1x rows, and the
thumbnails use `wdFrame`.

- **The new items show as their stand-ins** (`clothes2.js:11` `STAND`):
  - the Crop top and Low-cut top tiles are tank tops;
  - in the "Low-cut neckline" row, "Low-cut top" and "Low-cut cleavage" look identical (both are drawn from the tank stand-in);
  - the Mini skirt tile is today's skirt;
  - the Short shorts tile is today's shorts.
- **Body choice is invisible.** Body: Female and Body: Male look the same in the preview, because there is no 1x female body.
- **After Drive,** the world shows a quite different character: the v2 chibi with the real low-cut top.
- **Pictures:**
  - `05_maker_preview_is_1x_lowcut.png`
  - `05b_maker_neckline_row_identical_thumbs.png`
  - `05c_wardrobe_preview_is_1x.png`
  - `05e_maker_bottoms_mini_shortshorts.png`
  - `05d_world_after_drive_is_v2.png`
- **Also 1x, by the same route (from the code; I did not open these screens):** the Outfits presets' thumbnails
  (`wardui378.js:268`) and the photo maker's candidates (`photo381.js:283`).
- **What is right.** The four new items are offered only with `?hd=1`. The cleavage option stays out of the main Top grid. Without
  the flag the lists are exactly today's (`05f_maker_tops_flag_off.png`, and see "Without ?hd=1" below).
- **Repro:**
  - New game with `?hd=1`.
  - Body: Female.
  - Tops: Crop top, then Low-cut top.
  - Bottoms: Mini skirt.
- **Fix:** preview and thumbnail from `pl2Compose` (the idle and walk rows of the move group). The HUD portrait already
  re-composes v2 frames this way.

### B5. Friends without ?hd=1 see a v2-only outfit as a shirt and underwear

A friend whose game has the flag off (or an older build) decodes `crop`, `lowcut`, `miniskirt` and `shortshorts` as unknown items:

- the top falls back to the shirt (`wdGet`'s default);
- the bottom is dropped, so the base's underwear shows.

See `06_friend_with_new_items_seen_flag_on_vs_off.png`: left is flag on, where the friend is drawn from v2 and swings v2; right is
flag off.

- **Repro:** `scripts/runP.js`. Make a look with crop top and mini skirt on an `?hd=1` page, then inject it as a friend on a page
  without the flag.
- **Fix:**
  - Register the four ids with their stand-ins in every build, hidden from the menus.
  - Or send the stand-in ids in the presence alongside the real ones.

### B6. The No. 9 held and dragged poses drop the new garments

The train night's grab and drag poses come from separate 1x pose sheets per layer (`spr/lpc/n9pose/n9pose_<layer>.png`, loaded at
`n9night.js:236`). A layer with no pose sheet is "left out". There are no pose sheets for:

- `pl_top_crop`
- `pl_top_lowcut` and `pl_top_lowcut_cl`
- `pl_bottom_miniskirt`
- `pl_bottom_shortshorts`

So in that scene a player in a crop top and mini skirt is shown in white underwear (`07_no9_pose_sheet_crop_mini_vs_default.png`:
top half is crop top with mini skirt, bottom half is the default look).

These poses are also today's 1x art, so this scripted pose falls back to old art for every look.

- **Repro:** I composed the pose sheet the way the game does (`N9P_POSE.key=null; n9pPosePrep()`, `scripts/runC2.js n9pose`). I did
  not play the No. 9 night to that point.
- **Fix (minimum):** map the four layers to their stand-ins' pose sheets. The real fix is v2 held and dragged poses.

## Worth fixing

### W1. The first swing after a look change starts with the previous look

While a changed look's tool group is composing, `pl2Get` returns the previous build (`pl2.js:69`). `pl2Start` treats that as ready
(`pl2.js:157`), so the opening frames of that swing show the old outfit, or the old body.

- **How long:** 2 of 41 frames at full speed; 6 of 14 frames (about 40% of the swing) with the CPU slowed 4x, as on a phone.
- **Pictures:**
  - `08_stale_previous_look_on_first_swing.png`: the new look idles, then the first hoe frame shows the old short hair and red plaid.
  - `08b_stale_sheets_on_swings_after_hat_change.png`: the axe drawn with the previous look's long hair and cowboy hat, then the
    previous straw hat on a cap look.
- **Repro:**
  - Use the hoe once.
  - Open the wardrobe and change hair and top.
  - Use the hoe again. Throttle the CPU in devtools to see it clearly.
- **Fix:** the pre-compose in B1. Also, don't let a swing start on a stale build: check `B.sig` there.

### W2. The lantern rides your hands during two-handed swings

`pl2Hip` moves the lantern to the data's left hand on every frame (`pl2.js:211`), and that includes the axe, pick and hoe.

- Facing S at the wind-up, the lit lantern is drawn over the chin and chest.
- Facing E or W, it hangs from the raised haft.
- Today's art keeps it at the hip.

See `09_lantern_rides_hands_in_swings.png`, `09b_lantern_swings_flag_on.png` and `09c_lantern_swings_flag_off.png`.

- **Repro:** at night with the lantern lit, chop facing down.
- **Fix:** follow the hand only on one-handed clips (walk, idle, can, strike, reach). On two-handed swings, keep the hip anchor or
  hang the lantern from the belt.

### W3. The cabin mirror close-up shows today's 1x player

`fixes313.js:36` `mirFrameImg` reads the 1x composed `SPR.farmer`. In the mirror, a v2 player with a crop top and cowboy hat appears
as the old LPC figure in a green tank top (`10_mirror_closeup_is_1x.png`; `10b_mirror_before.png` is the world just before).

- **Repro:** Grandpa's cabin, walk to the mirror, press E.

### W4. The water reflection is today's 1x figure

`mind.js:177` draws the reflection with `{ctx:g}`, and `pl2.js` skips any other context. The reflection under a big-headed v2 player
is the small-headed old figure, wearing the stand-in garments (`11_water_reflection_is_1x.png`). PIPELINE §1 lists reflections as 1x
on purpose, but next to v2 it reads as a different person.

- **Repro:** stand on a shore facing the water.

### W5. The wound is drawn soft and overhangs the v2 body

The gash (`gore.js:33-34`, `ctx2.stroke`) is anti-aliased on the 2x canvas, which breaks the hard-alpha rule (DESIGN_GUIDE §9). Its
fixed diagonal, sized for the 1x torso, sticks out in front of the narrow side-on v2 chest facing W or E
(`12_gash_on_v2_vs_flag_off.png`: top flag on, bottom flag off).

- **Repro:** `goreS().gash=S.day` in the console, then turn W.
- **Fix:** pixel rects, clipped to the frame's own torso, sized from `torso.wound`.

### W6. The "Low-cut neckline" row only appears after switching tabs

Choosing the Low-cut top doesn't re-render the Tops tab's sections. The row only shows up once you leave the tab and come back.
Compare `05_maker_preview_is_1x_lowcut.png` (no row) with `05b_...` (after a tab switch).

- **Repro:** Tops, Low-cut top. No neckline row appears. Go to Bottoms and back to Tops, and it is there.
- **Fix:** call `wduRender(true)` when the top changes to or from a low-cut top.

## Notes

- **Phone at DPR 3.** A v2 pixel covers 1.5 screen pixels, so 1-px details such as the cowboy hat's beaded band come out as uneven
  dashes, as PIPELINE §1 predicts. It is still readable. At 360x640 DPR 2 it is exact, and the HUD face is exact at every DPR.
  Pictures: `14_phone_390x844_dpr3.png`, `14b_phone_player_zoom.png`, `14c_phone_wardrobe.png`, `14d_phone_night_fear.png`,
  `14e_phone_360x640_dpr2_axe.png`.
- **SCALE 1 (a very small window).** The world draws today's 1x player with stand-ins (crop top as tank, mini skirt as skirt), as
  designed. For 1.5-4 s after the window crosses into SCALE 1, the HUD still shows the v2 face, then it switches to today's face
  (`13_small_window_scale1_hud_stays_v2.png`). Back at SCALE 2, v2 returns.
- **Cast shadow.** The shadow is made from the 1x silhouette (`footShadow(P._fr)`), so it is the old figure's outline. This is by
  design in PIPELINE §1 and hard to notice.
- **Spellcast.** No player scene uses it, so there was nothing to test in play. `pl2Map` maps it if a caller ever appears.
- **Things that don't exist for the player:** boats, swimming, ladder animations, death poses, and mounts other than the tractor. The
  ladder is an action with no pose. Death is the face slam and then the death screen, the same as today.
- **Mae's after-hours dance.** I could not reach the dance beats by script, so its hand-drawn arms between you and Mae are
  unverified. `heartmae.js` `hmArms` draws them at fixed 1x offsets (`ay-24`, `ay-28`), so look at it by hand. The opening beats
  draw v2 correctly (`24_mae_scene_flag_on_vs_off.png`).
- **Bed.** Hats and hoods stay on in bed (`19_bed.png`). That matches today's game.
- **Friends' name labels** overlap when friends stand two squares apart (`01_...`). This is not v2.

## What's good (keep it)

- **Every action in every facing on both bodies** is v2, frame by frame, across 11 look and body pairs:
  - hoe, can, axe, pick, the weapon strike (club) and reach;
  - all the rod phases (power, cast, wait, bite, reel);
  - hurt, held and released.

  Once the groups are composed, the real-time swings never dropped to old art, never flickered and missed no frame. Tool parts sit
  correctly behind and in front of the body, and so does the water stream.
  See `actions/` and `21_swing_on_rock.png`.
- **Idle, walk and run** in every facing for all 8 looks, by day, at night, in Grandpa's cabin, in Coyle's store and in the
  Lamplighter at night. Depth against tables, the counter, stools, pews and the bed is right, and the lighting matches the room
  (`looks/`).
- **Sitting** on a chair, rocker, pew and stool; the tractor in all four views (`17_seats.png`, `18_tractor.png`); the head on the
  pillow in bed (`19_bed.png`).
- **Scripted figures** drawn from v2: the bus-stop stranger, the double from `mind.js`, and the No. 9 fallen stand-in (rotated hurt
  frame) (`20_stranger.png`).
- **The HUD face** matches the sprite and moves through all five fear tiers on both bodies and with:
  - beard and glasses;
  - a brim;
  - the hood;
  - dark skin with an afro.

  The sprite's own fear face follows too (`15_hud_face_fear_tiers.png`, `16_sprite_fear_tiers.png`).
- **The low hats' painted tools** take the right metal at iron, steel and glass grades (`23_lowhat_tool_grades.png`, lower rows).
- **The lantern** is placed right at night in every facing on both bodies while walking or idle (`22_lantern_night_facings.png`).
- **Friends are drawn from v2** with their own bodies, including their swings (`06_...`, left).

## Without ?hd=1

Today's build was compared with the build before the v2 engine (`e7259c5b~1`), both with the flag off (`scripts/runN.js` and
`runN2.js`, `noflag_compare_report.json`):

- **Composed player sheets:** pixel-identical (walk plus the five tool sheets) for 11 looks, including patterns, the dress, coat,
  hats, beard and glasses, and the undercut.
- **Wardrobe:** every category's items, colours, slots and flags are identical, and so are the maker's tabs.
- **HUD face:** identical. One look first looked different, but resampling showed it was the random blink.
- **Requests and errors:** no request to `spr/hd/` or any v2 module, and no page errors.

So with the flag off the player looks and plays as before. One small difference outside the art: the multiplayer presence now always
carries two extra fields (`r2`, `k2`). Older clients never read them.
