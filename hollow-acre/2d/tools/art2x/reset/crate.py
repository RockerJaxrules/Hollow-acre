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
    # round 5 (critic: saturated wood, a lit bevel on every board, near-black holes): the planks from the saturated
    # copper and rust steps (Sun Haven's crate wood is a red-orange about #995d3a): wood.mid deep (the underside),
    # rust shadow (each board's shadow row and grain strokes), copper base (the board body), copper light (each board's
    # lit top bevel and the lid's body), a stated mix of copper light and ochre highlight (the lid's lit edges), and
    # wood.mid highlight (the lit inner rim's corner, the broken faces, the splinter). Recesses are the outline itself.
    'a': R('wood', 'mid')[1], 'b': R('metal', 'rust')[2], 'c': R('metal', 'copper')[3], 'd': R('metal', 'copper')[4],
    'e': C.mix(R('metal', 'copper')[4], R('cloth', 'ochre')[5], 0.35), 'E': R('wood', 'mid')[5],
    # the posts, a step darker (rust light, base, shadow) and their shaded edge (wood.dark deep)
    'h': R('metal', 'rust')[4], 'g': R('metal', 'rust')[3], 'f': R('metal', 'rust')[2], 'q': R('wood', 'dark')[1],
    # iron, two value steps over the wood: deep edge, shadow, base, light (the body), one glint per piece
    'i': R('metal', 'iron')[1], 'j': R('metal', 'iron')[2], 'k': R('metal', 'iron')[3], 'm': R('metal', 'iron')[4], 'l': R('metal', 'iron')[5],
    # the ground shadow (a separate layer, 60 %)
    's': '#322125',
}

# round 5, redrawn from scratch (critic, 6.5 against 8): every plank and post has a 1 px lit top edge over a near-black
# recess; the grain is short strokes that stop at the knot and at the posts; the inner rim is lit top and left (the
# outline stays near-black); four irons of four shapes (an L-strap, a triangular gusset, a band round the post's foot,
# a vertical strap with two rivets) plus a hasp hanging from the lid; the back right corner of the lid chipped.
# Columns: 0 and 33 the outline; 1-4 the lit post; 5-28 the planks; 29-32 the shaded post. Rows: 1-9 the lid (two
# boards on the top plane, then the lit lip and the lid's front face), 10-11 its underside and the gap, 12-28 the front.
BODY = (2, 1, """
.ooooooooooooooooooooooooooooo....
oEeeeeeeeeeeedeeeeeeeeeeddeeeEo...
oeddeeeddddcccdddddddddeedddddEo..
oedddcccddddddddddddddcccdddddbEo.
oeaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaao
oEeeeeeeedddeeeeeeeeeeeddeeeeeeedo
oeddddcccdddeeeddddddddddcccddddco
oedddddddddddcccddddddddddddddddco
oEeeeeeeeeeeeeeeeeeeeeeddeeeeeeedo
odccccbbbccccccccccccccccccccbbbbo
oaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaao
oooooooooooooooooooooooooooooooooo
ohhhgaeeeedddddddddcdddddddddgggfo
ohggfacccccbbbbcccccccccdddccgffqo
ohggfacccccccccccdddcccbbbcccgffqo
ohgffabbbbbbbbbbbbbbbbbbbbbbagffqo
ohggfoooooooooooooooooooooooogffqo
ohggfaeeeedddddcdddddddddddccgffqo
ohggfaccccccbbbbcccccccccdcccgffqo
ohggfacccbbcbaabcccccccccccccgffqo
ohggfaccccccdbbdcccbbbbccccccgffqo
ohgffabbbbbbbbbbbbbbbbbbbbbbagffqo
ohggfoooooooooooooooooooooooogffqo
ohggfaeeeeddddddddddddcdddddcgffqo
ohggfacccbbbbbcccccccccccdddcgffqo
ohggfaccccccccccdddcccccbbbbcgffqo
ohgffaccbbbccccccccccccccccbcgffqo
ohgffabbbbbbbbbbbbbbbbbbbbbbagffqo
offfqaaaaaaaaaaaaaaaaaaaaaaaaffqqo
oooooooooooooooooooooooooooooooooo
""")
# front top-left: an L-strap along the first plank's bevel and down the lit post, one glint
BRACKET_TL = (3, 13, """
immmlmmi
ikkkkkki
imki....
imji....
iiii....
""")
# front top-right: a triangular gusset over the shaded post's top, one rivet
BRACKET_TR = (28, 13, """
immmmmi
.imlmki
..imkki
...imki
....iii
""")
# front bottom-left: a band round the lit post's foot, its rivet in the middle
BRACKET_BL = (3, 25, """
iiiii
imlmi
ikkji
iiiii
""")
# front bottom-right: a vertical strap down the shaded post, two rivets
BRACKET_BR = (31, 20, """
iiii
imli
imki
imki
imki
imki
imli
imki
ikji
iiii
""")
# the hasp hanging from the lid's front face over the first plank
HASP = (17, 9, """
iiiii
imlki
imkji
.iki.
.iji.
.iii.
""")
# the focal flaw on the second plank: a diagonal break, deep on its top and left inner edges, the lower lip lit, a pale
# splinter attached to the top edge
HOLE = (21, 19, """
...ooooE
..ooaab.
.ooabb..
..ddd...
""")
# the contact shadow: a ground layer behind the crate, pushed down and right
SHADOW = (5, 27, """
....ssssssssssssssssssssssssssssss..
..ssssssssssssssssssssssssssssssssss
..ssssssssssssssssssssssssssssssssss
.....sssssssssssssssssssssssssss....
""")

W, H = 40, 33
EDGE_OK = set('oabfghiq')


def compose(shadow=True):
    layers = [BODY, BRACKET_TL, BRACKET_TR, BRACKET_BL, BRACKET_BR, HASP, HOLE]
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
