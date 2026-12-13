#!/usr/bin/env python3
"""crate.py: the reset sample's prop, a wooden crate at 1x (Sun Haven's own line weight: 1 px lips, undersides and seams;
their furniture is about 43x46, their crates 30-37 wide). Every pixel typed by hand; the F4 wood kit's RULES, not its
pixels: planks as lit volumes (a warm lip, the base, a red-violet underside, the seam in the outline colour), boards
varied a px and one seam warped, the frame a step darker with no lit edge, dark iron at a mid-tone with a dark edge and
ONE glint, two brackets of different shapes (nothing mirrored), one focal flaw (a hole a third of a board deep, dark
inside, its lower lip lit, two uneven splinters), a contact shadow as a ground layer offset down and right.

    python3 -I crate.py <outdir>      crate_1x.png, crate_4x.png, crate_grey_4x.png, crate_night_4x.png, crate_noshadow.png
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import core as C

R = C.ramp
PAL = {
    'o': C.OUTLINE,
    # round 8 (critic: the front one dark dull band with no lit edge per board; Sun Haven's crate has saturated orange
    # board edges over near-black gaps). Round 10 (critic: the front still one muted brown behind the brace): the boards
    # on the saturated auburn ramp (deep, shadow, base, light), every front board's full top edge and the brace's a
    # saturated orange (autumn base) over a near-black seam, the lid's front lip autumn light (round 11: the lip toned
    # down to autumn base; round 12: autumn light on the top two front boards' edges, which must survive the night grade);
    # hard gaps the outline
    'a': R('hair', 'auburn')[1], 'b': R('hair', 'auburn')[2], 'c': R('hair', 'auburn')[3],
    'd': R('hair', 'auburn')[4], 'e': R('leaves', 'autumn')[3], 'E': R('leaves', 'autumn')[4],
    # the lid, the lightest plane: base copper light, light a stated mix of copper light and ochre highlight
    'p': R('metal', 'copper')[4], 'P': C.mix(R('metal', 'copper')[4], R('cloth', 'ochre')[5], 0.35),
    # the posts a step darker than the boards: lit edge (copper shadow), base (rust shadow), shadow (copper deep)
    'h': R('metal', 'copper')[2], 'g': R('metal', 'rust')[2], 'f': R('metal', 'copper')[1],
    # dark iron: edge, body, lit top edge, rivet
    # round 13 (critic: the brace and irons still lead the eye over the lid): the iron a step down (body a stated mix of
    # its edge and shadow, the lit edge its shadow, the rivet its base)
    'i': R('metal', 'iron')[0], 'j': C.mix(R('metal', 'iron')[0], R('metal', 'iron')[1], 0.5), 'k': R('metal', 'iron')[1],
    'l': R('metal', 'iron')[2],
    # the ground shadow (a separate layer, 60 %)
    's': '#322125',
}

# round 7: three top boards, wandering grain with a knot, a seam hard in most places and tight in two; three front
# boards of different heights, a soft and a hard gap. Round 8 (critic: at 1x the outline still read as a clean
# rectangle): the outline broken by whole corners. Round 9 (critic: the corner cut as an even stair read as a bevel; the
# small breaks were lost at 1x and the front was busy): one big jagged break at the lid's top-right corner, opening onto
# the crate's near-black inside, the darkest wood on its top and left inner edges, a lit orange lower lip with a pale
# splinter; the lit post's foot broken off unevenly; the bite and the bottom chunk gone (fewer, bigger breaks).
# Round 10 (critic: the break's outer edge a near straight diagonal, a trimmed corner at 1x): its edge cut into teeth
# (a splinter sticking out, a deep notch under it, a jagged spike of board below).
# Round 11 (critic: simplify into fewer, bigger features; a split along a board reads as another seam): the corner break
# and the hole folded into one big smashed-in corner that cuts down across both lid boards and the lip to the front's
# top edge: the back board's corner knocked off to the background, a near-black hole below it, the darkest wood on its
# top and left inner edges, its right inner faces lit, a pale splinter from each side and a tooth of board left at the
# far right; under it the lit edge of the top front board. The bottom split and the post cap removed (two irons). Each
# front board's lit bevel two rows deep (edge, then light), the grain cut to one short dash a board. The lid all in its
# two lightest steps and the lip toned down to the boards' edge orange, so the lid is clearly the lightest plane in grey.
# Round 12 (critics: the front one dull dark-red mass; identical two-row bevels band; level grain bands; an even
# rectangle; the brace too close to the boards; at night only the lid, hole and irons survive): three unequal boards (6,
# 5 and 3 rows), the top board's bevel two rows (a saturated autumn-light edge, then autumn base), the middle board's one
# row of autumn light broken by a dark chip, the shaded bottom board none; grain that wanders down a row and stops at a
# knot; the lid in its lightest step with the darker step as grain; the outline chipped at the lid's front-left corner
# and in a bite out of the bottom board's foot. Round 13: the lid's front lip a step up (autumn light) so the lid leads.
# Columns: 0 and 33 the outline; 1-4 the lit post; 5 and 28 the joints; 6-27 the boards; 29-32 the shaded post.
BODY = (3, 1, """
.ooooooooooooooooooooo.............
oPPpPPPPPPPPpPPPPPPPao.............
oPPPPPPpppPPPPPPPaPoo.......oooooo.
oPPPPPpppPPPdPaoooooooooooooePPPpo.
oPPPPPdPPPppPPPaooooooooooooePPpbo.
oooooooooooooooooooooooooooooooooo.
oPPPPPPPPPPpPPPPPPPPooooooooePPPpo.
.oPPpppPPdPPPPPPPPPaooooooPePPPpdo.
..oEEEEEEEEEEEEEEEEEaoooooEEEEeddo.
.ooooooooooooooooooooooooooooooooo.
ohggfaEEEEEEEEEEEEEEEEEEEEEEaggffo.
ohggfaeeeeeeeeeeeeeeeeeeeeeeaggffo.
ohggfaccccccbbbbcccccccccccbaggffo.
ohggfaccccccccccbbbabcccccbbaggffo.
ohggfacccccccccccccbccccccbbaggffo.
ohggfabbbbbbbbbbbbbbbbbbbaaaaggffo.
ohggfooooooooooooooooooooooooggffo.
ohggfaEEEEEEEEEbabEEEEEEEEEEaggffo.
ohggfacccccccccccccccccccccbaggffo.
ohggfacccbbcccccccccccccccbbaggffo.
ohggfaccccbbbccccccccccccbbbaggffo.
ohggfabbbbbbbbbbbbbbbbbbbaaaaggffo.
ohggfooooooooooooooooooooooooggffo.
ohggfaccbbbbbbbbbbbbbbbbbbaaaggffo.
.ohgfabbbbbbbbbooobbbbbbbbaaaggffo.
..oofaaaaaaaaao...oaaaaaaaaaafgffo.
....ooooooooooo...oooooooooooooooo.
""")
# the diagonal brace, a step darker than the boards (its body their shadow, its underside their deep), lit along its
# top edge in the same orange as every board's edge, from the lit post's foot to the shaded post's top. Round 12 (critic:
# too close to the boards in value): its body the boards' deep and its underside the posts' deep, two steps under them
BRACE = (8, 11, """
......................oo
....................ooee
..................ooeaaa
................ooeaaaff
..............ooeaaaffoo
............ooeaaaffoo..
..........ooeaaaffoo....
........ooeaaaffoo......
......ooeaaaffoo........
....ooeaaaffoo..........
..ooeaaaffoo............
ooeaaaffoo..............
eaaaffoo................
aaffoo..................
ffoo....................
oo......................
""")
# the irons, each its own shape: a long L over the lit post's top and the top board (two rivets on the arm, one on the
# post); a band round the lit post's foot running onto the old board (three rivets, its end bent up off the wood; unused
# since round 9); a triangular gusset at the shaded post's foot (no rivet showing). Round 11: two irons, the L and the gusset
BRACKET_TL = (4, 11, """
ikkkkkkkki
ijljjjjlji
ijji......
ijji......
ijli......
iiii......
""")
BRACKET_BL = (4, 23, """
iiiiiiiiii.ii.
ikkkkkkkkkikki
ijljjljjjljjji
iiiiiiiiiiiii.
""")
BRACKET_BR = (30, 21, """
....ii
...iji
..ijji
.ijkji
ijjjji
iiiiii
""")
# the contact shadow: a ground layer behind the crate, pushed down and right. Round 13 (critic: it showed only as a small
# block by the right foot, so the crate floated): a 2 px strip along the whole foot, reaching a little down and right
SHADOW = (5, 24, """
................................ss.
................................sss
................................sss
................................sss
.sssssssssssssssssssssssssssssssss.
...ssssssssssssssssssssssssssssssss
""")

W, H = 40, 30
EDGE_OK = set('oabfghi')


def compose(shadow=True):
    layers = [BODY, BRACE, BRACKET_TL, BRACKET_BR]   # round 9: the band at the lit post's foot dropped; round 11: the split and the post cap dropped
    ch = C.compose([(C.part(r), x, y) for x, y, r in layers], W, H)
    a = C.render(ch, PAL)
    if not shadow:
        return ch, a
    sh = C.compose([(C.part(SHADOW[2]), SHADOW[0], SHADOW[1])], W, H)
    out = np.zeros_like(a)
    m = sh != '.'
    out[m, :3] = C.hexrgb(PAL['s'])
    out[m, 3] = 153
    op = a[..., 3] > 0
    out[op] = a[op]
    return ch, out


def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    ch, a = compose(True)
    ch0, a0 = compose(False)
    pr = C.lint(ch0, edge_ok=EDGE_OK)
    print('crate colours', len(C.colours(ch0, PAL)), 'edge issues', [(x, y, c) for _, x, y, c in pr][:20])
    C.save(a0, os.path.join(outdir, 'crate_noshadow.png'))
    C.save(a, os.path.join(outdir, 'crate_1x.png'))
    from PIL import Image
    # round 12 (the critic read the grey background behind these views as an opaque border; the comparisons are
    # transparent): saved with their alpha, like the 1x
    for nm, arr in (('crate_4x.png', a), ('crate_grey_4x.png', C.grey(a)), ('crate_night_4x.png', C.night(a))):
        Image.fromarray(arr, 'RGBA').resize((W * 4, H * 4), Image.NEAREST).save(os.path.join(outdir, nm))
    return pr


if __name__ == '__main__':
    sys.exit(1 if main(sys.argv[1]) else 0)
