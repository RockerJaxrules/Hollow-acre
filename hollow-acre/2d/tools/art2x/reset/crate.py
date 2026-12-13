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
    # the planks: the kit's 'mid' plank ramp (wood.mid deep = the red-violet step, shadow, base; copper light = the warm
    # lip; wood.mid highlight, used twice)
    'a': R('wood', 'mid')[1], 'b': R('wood', 'mid')[2], 'c': R('wood', 'mid')[3], 'd': R('metal', 'copper')[4],
    'e': R('wood', 'mid')[5],
    # the frame, a step darker: dark wood deep, shadow, base, and its lit caps
    'f': R('wood', 'dark')[2], 'g': R('wood', 'dark')[3], 'h': R('wood', 'dark')[4], 'q': R('wood', 'dark')[1],
    # iron: deep edge, shadow, base, one glint
    'i': R('metal', 'iron')[1], 'j': R('metal', 'iron')[2], 'k': R('metal', 'iron')[3], 'l': R('metal', 'iron')[5],
    # the ground shadow (a separate layer, 60 %)
    's': '#322125',
}

# round 2 (critic, 5 against 8: banding, posts inset under planks that ran past them, one mid tone, no lit top): the
# corner posts run the full height, proud and lit (the front boards a step down between them, a shadow step where each post stands proud), and carry everything (the boards butt into them, the lid sits between their lit
# caps); the lid's top is the lightest plane; each front board a lit top edge over its body, a red-violet underside and
# a dark seam, the front a value step down; boards of four different heights, one seam warped each way, one streak, one
# knot; the brackets of different shapes, one glint; the one flaw.
BODY = (2, 0, """
.oooooooooooooooooooooooooooooooo.
.oeedoeeeeedddddddddddddddddoddco.
.occbodddddddddddddddddddcccacbbo.
.occbobbbbbbbbbbbbbbbbbbbbbbacbbo.
.occboeeeeeeedddddddddddddddacbbo.
.occbodddddddddddddddddddcccacbbo.
.occboccccccccccccccccccccbbacbbo.
.occboooooooooooooooooooooooacbbo.
.occbbbbbbbbbbbbbbbbbbbaaaaabcbbo.
.occbbddddddddddddddddddcccbbcbbo.
.occbbcccccccccccccccccccbbabcbbo.
.occbbcccccccccccccccccccbaabcbbo.
.occbbbbbbbbbbbbbbbbbbbaaaaabcbbo.
.occboooooooooaaaaaoooooooooacbbo.
.occbbddddddddooooodddddcccbbcbbo.
.occbbcccccccccccccccccccbbabcbbo.
.occbbcccccccccccccccccccbaabcbbo.
.occbbbbbbbbbbbbbbbbbbbaaaaabcbbo.
.occboooooooooooooooooooooooacbbo.
.occbbddddddddddddddddddcccbbcbbo.
.occbbccccccccccccccaoaccbbabcbbo.
.occbbcccaaaaaaacccccccccbaabcbbo.
.occbbcccccccccccccccccccbaabcbbo.
.occbbbboooobbbbbbbbbbbaaaaabcbbo.
.occboooccccooooooooooooooooacbbo.
.occbbddddddddddddddddddccbbbcbbo.
.occbbcccccccccccccccccccbbabcbbo.
.obbabbbbbbbbbbbbbbbbbbaaaaabcbbo.
.oooooooooooooooooooooooooooooooo.
""")
# the top-left bracket: over the left post and along the lid's front edge; the one glint
BRACKET_TL = (3, 5, """
iiiiiiio
ikklkkki
ijjjjjji
ikkio...
ikjio...
iikio...
ikjio...
oiio....
""")
# the bottom-right bracket: up the right post and along the foot, in shade, its rivet lower and to the left
BRACKET_BR = (28, 21, """
...ikki
...ikji
...ikki
...iiki
...ikji
oiiikji
ikkkkji
oiiiiio
""")
# the focal flaw: a board broken in (dark inside, the deep on its top and left inner edges, the lower lip lit, a pale
# splinter attached at the top edge)
HOLE = (20, 14, """
...ooooe.
..ooaabo.
.ooabbo..
..dddo...
""")
# the contact shadow: a ground layer behind the crate, pushed down and right
SHADOW = (5, 26, """
....ssssssssssssssssssssssssssssss..
..ssssssssssssssssssssssssssssssssss
..ssssssssssssssssssssssssssssssssss
.....sssssssssssssssssssssssssss....
""")

W, H = 40, 31
EDGE_OK = set('oabfghiq')


def compose(shadow=True):
    layers = [BODY, BRACKET_TL, BRACKET_BR, HOLE]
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
