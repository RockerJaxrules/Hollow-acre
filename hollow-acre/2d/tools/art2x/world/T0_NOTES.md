# T0, the No. 9 train style sample: PARKED (Dec 6)

The owner chose "Park train, do clothes" (OWNER_QUEUE.md, 53d6217e). The train is last in the approved order.
Pick it up from here when it comes round again.

## Where it stands

- **Committed:** round 3 at 40aa2227, scored 5.5/10. It beat round 2 everywhere, and First and Dining reached 6.
- **Code:**
  - `world/t0.py`: the cars, furniture, people and light;
  - `world/t0x.py`: the exterior;
  - `world/t0_make.py`: the renders and check.txt;
  - `world/t0_pack.py`: the judge pack.
- **Lessons:** `tools/px/LESSONS.md`, the T0 sections (rounds 2-4).
- **Round 4 is not committed.** It was parked mid-round and never judged.
  - The work in progress is saved as a patch: `/tmp/claude-0/s/888419612130/scratchpad/t0r4_wip.patch`. There is a copy beside it at `/tmp/claude-0/s/888419612130/scratchpad/t0/t0r4_wip.patch.bak`.
  - The patch applies cleanly to 40aa2227: `git apply <patch>`.
  - The scratchpad is temporary. If the patch is gone, redo round 4 from the notes below.

## The two open STYLE faults (the fixes sent for round 4)

### 1. The light (BLOCKING)

**The fault.** The falloff's band edges draw one visible ring per car. In First's claret the ring reads as a target, or blood.

**The fix asked for:**
- Break every band edge where it crosses a surface seam: wall panels, the dado/wall joint, floor planks, the carpet border, furniture edges. No arc may run unbroken for more than about 12 px.
- Make the last two steps small, about 5 lum each.
- Desaturate the outer bands: they grey and darken toward the ambient.
- Look at the locked I0 night lamp and reuse it if it holds.

**The new check asked for:**
- Trace each band boundary and fail on any unbroken run of 12 px or more that follows a circle.
- Fail if the ring's edge contrast at 1x is above the small-step limit.

**Round 4 work in the patch:**
- `seam_cells()` labels each surface's own cells:
  - floor boards, lino squares and carpet cells with the border;
  - wall panels by zone (dado, windows, frieze);
  - each piece of furniture, with wide pieces split every 24 px.
- The falloff distance is averaged per cell and banded on that average. Every band edge then lies on a seam, and the ellipse survives as a staircase of whole cells.
- The levels: EDGE = [.36, .58, .78, .9, 1.0]; LEV = [1, .6, .3, .08, .035, 0].
- Colour greys with distance from the lamp.
- The I0 lamp holds for the same reason: its falloff is smooth with a tail of small steps (.16, .07, .02, 0), and the planks break it.
- Checks: the arc runs (counted only on edges inside one surface), and the outer two edges at 1x at 6 lum or less.
- The r3 monotone ring/ray test is retired: seam-stepped bands are not monotone by design.
- The last render had 0 FAIL and 63 PASS. Visually, First's red ring and the sleeper car's floor ring were gone.

**Open question for the critic.** In greyscale, the lit cells read as rectangles. Check whether that reads as "stepped light" or as "blocky".

### 2. Lying down

**The fault.** Sleepers across the car read as a face on an upright slab.

**The fix asked for:**
- Where a berth can run along the car (First's sofa-berths, and Third/Second compartment benches made up), draw it along the car so the sleeper lies across the screen.
- Where a bed must run across the car, draw it seen from above. It needs:
  - a lit mattress top plane with its edges showing;
  - a headboard or partition;
  - a pillow wider than the head, with the head tipped back;
  - a blanket to the shoulders with a shoulder line, a fold and a foot bump;
  - an arm on some.

**The new check asked for:** every lying figure lies on a horizontal top plane, with the pillow 2 px or more wider than the head.

**Round 4 work in the patch:**
- `berth_x()` draws a berth along the car:
  - a lit top plane and its near edge;
  - a pillow with a dent;
  - a blanket with the sheet's shoulder line, a fold, a foot bump and its hang over the edge;
  - an arm on some;
  - uppers on chains;
  - First's mahogany frame with gilt scrolled ends.
- `lower_berth_x()` places the berth and the rotated sleeping head.
- `sofa1s()` is First's sofa along the car by day (so First's DAY layout changes too: the sofa faces the cabin).
- The check measures each head's own width across the bed against its pillow:
  - heads are 37-39 px and pillows 42-44 px;
  - the sleeper car's voxel sleepers are counted too.
- Two bugs found in the cold read, both fixed in the patch:
  - **Sleepers with open eyes.** Pale hair had been taken for the eyes, so the lids were drawn in the hair. The eyes are now found as white in both halves of the face.
  - **Heads dressed anew on every render.** Python's salted `hash()` was used as a seed. It is now `zlib.crc32`.
- The last edit is NOT rendered:
  - each berth varied: some sleepers turned to the wall (back of the head only), some heads at the other end, some berths made but empty, because the round-4 berths made a grid of round faces in greyscale;
  - First's gold front plate cut to one gilt line.
- Render the patch and look at it before sending.

## Production polish (noted by the critic, not for the style rounds)

- Hair: the one-in-five rule must measure lightness, not the dye name. Flax reads white at 1x; First 1/4 and Mail 1/2 slipped through.
- Third: 3-4 heads still stacked in two compartments (x ≈ 180-300 and 545-590).
- Third: the seat backs are paler than the seats (the owner's bench rule).
- Sleeper: the striped curtain strip along the bottom at night.
- Third: the even blinds.
- Exterior:
  - the arches still read as nine pale rings, and the fallen stone as a black notch;
  - the headlamp beam is still grey-green, not warm;
  - the firebox is a hard double oval;
  - the bridge stone's patchwork is louder than the train;
  - the carriage windows are grey at night, not warm.

## To resume

1. Apply the patch to t0.py, t0_make.py and t0_pack.py:
   `git apply /tmp/claude-0/s/888419612130/scratchpad/t0r4_wip.patch`
2. Render:
   `python3 t0_make.py <dir>` (env T0_KEEP_GIFS skips the GIFs)
3. Pack:
   `T0_NIGHTS_ONLY=1 python3 t0_pack.py <full> <today_dir> ../judge/train_t0r4 <round-3 full dir>`
   This gives oldnew for the six nights and the furniture sheet, plus nights_greyscale.
4. Do a cold read, then send to the critic.
