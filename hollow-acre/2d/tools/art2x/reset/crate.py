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
    # round 6 (critic: a little less sunny for the autumn mood): the board body a stated mix of copper base and rust base;
    # wood.mid deep (the soft gap, the shadow rows' ends), rust shadow (each board's shadow row, the old board, grain),
    # copper light (the top plane, each board's lit bevel), a mix of copper light and ochre highlight (the top's lit
    # edges), wood.mid highlight (the rim's corner, the broken faces, the splinter). Hard gaps are the outline itself.
    'a': R('wood', 'mid')[1], 'b': R('metal', 'rust')[2], 'c': C.mix(R('metal', 'copper')[3], R('metal', 'rust')[3], 0.5),
    'd': R('metal', 'copper')[4], 'e': C.mix(R('metal', 'copper')[4], R('cloth', 'ochre')[5], 0.25), 'E': R('wood', 'mid')[5],
    # the posts, a step darker (rust light, base, shadow) and their shaded edge (wood.dark deep)
    'h': R('metal', 'rust')[4], 'g': R('metal', 'rust')[3], 'f': R('metal', 'rust')[2], 'q': R('wood', 'dark')[1],
    # round 6 (critic: the irons sat near the wood's value in grey): DARK iron, two value steps under the board body:
    # its edge (iron's outline step), the body (iron deep), a lit top edge (iron shadow and base), a light rivet
    'i': R('metal', 'iron')[0], 'j': R('metal', 'iron')[1], 'k': R('metal', 'iron')[2], 'm': R('metal', 'iron')[3], 'l': R('metal', 'iron')[5],
    # the ground shadow (a separate layer, 60 %)
    's': '#322125',
}

# round 6 (critic, 7 against 8, BLOCKING: the hasp and the overhanging lid made it a CHEST): a plank crate again. The top
# boards sit flush (their lit front edge, one near-black seam, then the front: no lid face, no underside); no hasp; a
# diagonal brace from the lit post's foot to the shaded post's top, lit along its top edge, stepping 1 row in 2 columns.
# The three front boards differ (critic: the same bevel-then-gap banded): the top board with a pale bevel and a hard
# gap, the middle one wider with a knot and a soft gap, the bottom one an old darker board with a broken bevel. The right
# third of every board and of the top a step darker (the light is top-left); the right post in shade.
# Columns: 0 and 33 the outline; 1-4 the lit post; 5-28 the boards; 29-32 the shaded post. Rows: 0-8 the top plane
# (two boards, the lit front edge), 9 the seam, 10-25 the front, 26 the outline.
BODY = (2, 1, """
.ooooooooooooooooooooooooooooo....
oEeeeeeeeeeeedeeeeeeeeeeddeeeEo...
oeddeeeddddcccdddddddddeeddcccEo..
oedddcccddddddddddddddcccddcccbEo.
oeaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaao
oEeeeeeeedddeeeeeeeeeeeddeeeeeeedo
oeddddcccdddeeeddddddddddcccdcccco
oedddddddddddcccdddddddddddddccbco
oEeeeeeeeeeeeeeeeeeeeeeddeeeeeeedo
oooooooooooooooooooooooooooooooooo
ohhhgaeeeedddddddddcdddddccccgffqo
ohggfacccccbbbbcccccccccdcbbbgffqo
ohggfacccccccccccdddccccccbbbgffqo
ohgffabbbbbbbbbbbbbbbbbbbbaaagffqo
ohggfoooooooooooooooooooooooogffqo
ohggfadddddddcdddddddddddccccgffqo
ohggfaccccbbbcccccccccbbbcbbbgffqo
ohggfacccccbbccccccccccbaabbbgffqo
ohggfacccccccccccccccccdbbdbbgffqo
ohgffabbbbbbbbbbbbbbbbbbbbaaagffqo
ohggfaaaaaaaaaaaaaaaaaaaaaaaagffqo
ohggfaccccdddcccccccccddccbbbgffqo
ohggfabbbbccccbbbbbbbccccbbaagffqo
ohggfabbcccbbbbbbccccbbbbbbaagffqo
ohgffabbbbbbbccccbbbbbbbbbbaagffqo
offfqaaaaaaaaaaaaaaaaaaaaaaaaffqqo
oooooooooooooooooooooooooooooooooo
""")
# the diagonal brace over the boards (grid column 0 = board column 5): its top edge outlined, the lit edge, the body, the
# shadow edge, its lower outline; 2 columns a row, from the lit post's foot to the shaded post's top
BRACE = (7, 11, """
......................oo
....................oodd
..................ooddcc
................ooddccbb
..............ooddccbboo
............ooddccbboo..
..........ooddccbboo....
........ooddccbboo......
......ooddccbboo........
....ooddccbboo..........
..ooddccbboo............
ooddccbboo..............
ddccbboo................
ccbboo..................
bboo....................
oo......................
""")
# front top-left: an L-strap along the top board and down the lit post, a lit top edge, one rivet on each arm
BRACKET_TL = (3, 11, """
immmmmmi
ijjljjji
ijji....
ijli....
ijji....
iiii....
""")
# front top-right: a triangular gusset over the shaded post's top, one rivet
BRACKET_TR = (28, 11, """
ikkkkki
.ijjlji
..ijjji
...ijji
....iii
""")
# front bottom-left: a band round the lit post's foot, its rivet off centre
BRACKET_BL = (3, 22, """
iiiii
imjli
ijjji
iiiii
""")
# front bottom-right: a vertical strap down the shaded post, two rivets
BRACKET_BR = (31, 18, """
iiii
ikli
ijji
ijji
ijji
ikli
ijji
iiii
""")
# the focal flaw on the top board (clear of the brace): a diagonal break, deep on its top and left inner edges, the lower
# lip lit on the board's shadow row, a pale splinter on the bevel
HOLE = (11, 11, """
...ooooE
..ooaab.
.ooabb..
..ddd...
""")
# the contact shadow: a ground layer behind the crate, pushed down and right
SHADOW = (5, 24, """
....ssssssssssssssssssssssssssssss..
..ssssssssssssssssssssssssssssssssss
..ssssssssssssssssssssssssssssssssss
.....sssssssssssssssssssssssssss....
""")

W, H = 40, 30
EDGE_OK = set('oabfghiq')


def compose(shadow=True):
    layers = [BODY, BRACE, BRACKET_TL, BRACKET_TR, BRACKET_BL, BRACKET_BR, HOLE]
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
    for nm, arr in (('crate_4x.png', a), ('crate_grey_4x.png', C.grey(a)), ('crate_night_4x.png', C.night(a))):
        bg = Image.new('RGBA', (W, H), (58, 56, 62, 255))
        bg.alpha_composite(Image.fromarray(arr, 'RGBA'))
        bg.resize((W * 4, H * 4), Image.NEAREST).save(os.path.join(outdir, nm))
    return pr


if __name__ == '__main__':
    sys.exit(1 if main(sys.argv[1]) else 0)
