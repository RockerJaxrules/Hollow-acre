# Drills (deliberate practice)

Small studies of the basic forms everything is built from. Draw one, critique it blind, log it, redo until it scores
7/10, then save the passing version (and its modules) in `exemplars/`. Drill the form a failing sprite depends on.

| # | Drill | Size | Passes when |
|---|-------|------|-------------|
| 1 | A lit ball (one light, top-left; crescent shadow; no pillow shading) | 32x32 | reads round at 1x, survives greyscale |
| 2 | One leaf bundle (rim, body, shade, notched edge, 4-5 colours) | 32x24 | reads as foliage, not a ball or a fruit |
| 3 | A bush from 3 bundles, outlined once, with a contact shadow | 48x40 | one mass, no bread rolls, grounded |
| 4 | An autumn broadleaf tree (bundles, trunk with flare, shadow, fallen leaves) | 96x112 | 7/10 and beats the game's tree |
| 5 | A pine tier, then a pine (tiers top to bottom, each shading the one below) | 64x96 | tiers differ, ragged hems, no shiny cone |
| 6 | A rock (top face lit, sides darker, cracks, moss line, brown at the foot) | 32x24 | reads as stone at 1x |
| 7 | A tree stump and a log | 32x24 | rings on top, bark on the side |
| 8 | A brick wall tile and a clapboard tile that tile seamlessly | 32x32 | no visible repeat in a 3x3 |
| 9 | A shingle roof patch and a window | 32x32 | crisp, 1:2 diagonals |
| 10 | A wooden crate and a barrel (LPC: strong top vs side lighting) | 32x32 | strong top/side difference, shadow |
| 11 | Grass tuft, fallen-leaf cluster, small flower (ground decoration) | 16x16 | readable, not noise |
| 12 | A crate, a barrel and a lamp post through the blockout, then the material pass (seams, grain, nails, rims) | 32x40 | beats the drawn one side by side |
| 13 | A sack, a firewood stack and a mailbox with its name plate | 40x40 | beats the drawn one; labels kept |
| 14 | A chibi head: face-on, 3/4 and profile, with crisp eyes, brows, mouth, jaw | 24x24 | reads at 1x as well as the drawn head |
| 15 | Chibi hair: three styles with outlined clumps and a shine band, front/side/back | 24x28 | as clean as the drawn hair |
| 16 | A chibi body in a tee and jeans: seams, belt, hands, shoes; then a walk cycle | 48x64 | as readable as the drawn body |
| 17 | Short hair from big tapered clumps (the reset, her head): one cut facing S and N, drawn three ways (clumps 4-6 px, a bold shine band broken per clump, tips breaking the outline, a strong back view) | 48x64 (her locked idle frame 0) | within 0.5 of its Sun Haven comparison, then back to the hair pieces |

## Drill log

- **17, d1** (P1 B6 hair, after rounds 1-2 stalled at 5.0-6.0 against Sun Haven hair at 7.0-8.0): her `short`, S and N,
  three variants in `tools/art2x/reset/hair_f.py` (HAIR `short_dA`, `short_dB`, `short_dC`; `hair.py drill <folder>`
  builds the critic folder, judge/her_hair_d1). A: the drill's rules as written (5 clumps from the parting, a 2-row band
  of F with E ends broken per clump, 6 tips, the round 2 selective outline). B: the same rules, the clumps flowing from a
  crown whorl behind, the fringe in two big swept clumps. C: the hair's own darkest A as one outline all round, lit
  clump bodies with wide shine pieces (the measured approach). Measurements: LESSONS "P1 B6 hair drill d1, measured
  first". Pending the critic.
