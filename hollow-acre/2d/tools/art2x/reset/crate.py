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
    # board edges over near-black gaps): the boards a saturated red-brown (a mix of copper base and rust base; grain
    # copper base; shadow rust shadow; deep copper deep), every board's top edge and the brace's a saturated orange
    # (autumn base), the lid's front lip autumn light; hard gaps the outline
    'a': R('metal', 'copper')[1], 'b': R('metal', 'rust')[2], 'c': C.mix(R('metal', 'copper')[3], R('metal', 'rust')[3], 0.5),
    'd': R('metal', 'copper')[3], 'e': R('leaves', 'autumn')[3], 'E': R('leaves', 'autumn')[4],
    # the lid, the lightest plane: base copper light, light a stated mix of copper light and ochre highlight
    'p': R('metal', 'copper')[4], 'P': C.mix(R('metal', 'copper')[4], R('cloth', 'ochre')[5], 0.35),
    # the posts a step darker than the boards: lit edge (copper shadow), base (rust shadow), shadow (copper deep)
    'h': R('metal', 'copper')[2], 'g': R('metal', 'rust')[2], 'f': R('metal', 'copper')[1],
    # dark iron: edge, body, lit top edge, rivet
    'i': R('metal', 'iron')[0], 'j': R('metal', 'iron')[1], 'k': R('metal', 'iron')[2], 'l': R('metal', 'iron')[4],
    # the ground shadow (a separate layer, 60 %)
    's': '#322125',
}

# round 7: three top boards, wandering grain with a knot, a seam hard in most places and tight in two; three front
# boards of different heights, a soft and a hard gap. Round 8 (critic: at 1x the outline still read as a clean
# rectangle): the outline broken by whole corners. Round 9 (critic: the corner cut as an even stair read as a bevel; the
# small breaks were lost at 1x and the front was busy): one big jagged break at the lid's top-right corner, opening onto
# the crate's near-black inside, the darkest wood on its top and left inner edges, a lit orange lower lip with a pale
# splinter; the lit post's foot broken off unevenly; the bite and the bottom chunk gone (fewer, bigger breaks).
# Columns: 0 and 33 the outline; 1-4 the lit post; 5 and 28 the joints; 6-27 the boards; 29-32 the shaded post.
BODY = (3, 1, """
.ooooooooooooooooooooooo...........
oPppppppppPPppppppppppaPo..........
oppddpppppppppddddpppaoooooo.......
opppppdccpppppppppppaoooooooooo....
oppppdcbcdppppppppppppeeePeeaoooo..
ooooooooobbbooooooooooooobbooooooo.
oPpppPPpppppppppPPpppppppppppppddo.
oppppppddddppppppppppddpppppppdddo.
oEEEEEEEEEEEEEEEEEEEEEEEeeeeeedddo.
oooooooooooooooooooooooooooooooooo.
ohggfaeeeeeeeeeeeeeeeeedddddaggffo.
ohggfadcccccccbbcccccccccbbbaggffo.
ohggfaccdccbbcccccccdddcccbbaggffo.
ohggfacccccccccbbccccccccbbbaggffo.
ohggfabbbbbbbbbabbbbbbbbbaaaaggffo.
ohggfooooooooooooooooooooooooggffo.
ohggfaeeeeeeeeeeeeeeeeedddddaggffo.
ohggfacccccccccccccccccccbbbaggffo.
ohggfacccccbbbbccccccccccbbbaggffo.
ohggfaccccccccccccdddccccbbbaggffo.
ohggfabbbbbbbbbbbbbbbbbbbbaaaggffo.
ohggfaaaaaoaaaaaaaaaoaaaaaaaaggffo.
ohggfaeeedeeeeebbeeeeeddcbbbaggffo.
ohggfabbbbcbbbbbbbbbbcbbbbbaaggffo.
.ohgfabbbbbbbbbcbbbbbbbbbbaaaggffo.
..oofaaaaaaaaaaaaaaaaaaaaaaaafgffo.
....oooooooooooooooooooooooooooooo.
""")
# the diagonal brace, a step darker than the boards (its body their shadow, its underside their deep), lit along its
# top edge in the same orange as every board's edge, from the lit post's foot to the shaded post's top
BRACE = (8, 11, """
......................oo
....................ooee
..................ooebbb
................ooebbbaa
..............ooebbbaaoo
............ooebbbaaoo..
..........ooebbbaaoo....
........ooebbbaaoo......
......ooebbbaaoo........
....ooebbbaaoo..........
..ooebbbaaoo............
ooebbbaaoo..............
ebbbaaoo................
bbaaoo..................
aaoo....................
oo......................
""")
# four irons, each its own shape: a long L over the lit post's top and the top board (two rivets on the arm, one on the
# post); a small square cap on the shaded post's top (one rivet); a band round the lit post's foot running onto the old
# board (three rivets, its end bent up off the wood); a triangular gusset at the shaded post's foot (no rivet showing)
BRACKET_TL = (4, 11, """
ikkkkkkkki
ijljjjjlji
ijji......
ijji......
ijli......
iiii......
""")
BRACKET_TR = (32, 11, """
ikki
ijli
iiii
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
# round 8: a jagged break through the middle board, clear of the brace. Round 9 (bigger, to read at 1x): a 4 px chunk
# gone from the board's lit edge with a pale splinter, a near-black core zigzagging down, its left walls the darkest
# wood, its lower-right lips lit orange
HOLE = (26, 17, """
.ooooP
.aoooe
..aooe
.aoooe
..aoe.
...o..
""")
# the contact shadow: a ground layer behind the crate, pushed down and right
SHADOW = (6, 24, """
....ssssssssssssssssssssssssssssss..
..ssssssssssssssssssssssssssssssssss
..ssssssssssssssssssssssssssssssssss
.....sssssssssssssssssssssssssss....
""")

W, H = 40, 30
EDGE_OK = set('oabfghi')


def compose(shadow=True):
    layers = [BODY, HOLE, BRACE, BRACKET_TL, BRACKET_TR, BRACKET_BR]   # round 9: the band at the lit post's foot dropped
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
