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
    # round 14 (critic: the best pieces shift hue inside every cluster; measured, Sun Haven's crate wood runs from a dull
    # red-brown deep, hue 33, to an orange-yellow lit edge, hue 68, over about 25-40 L*): the boards' deep a cooler
    # red-violet (a mix of auburn deep and plum deep, hue 4), the shadow a mix of auburn and autumn shadow (hue 36), the
    # base a browner mix of auburn base and copper base (hue 49, was 44), the second bevel row a mix of autumn base and
    # ochre base (hue 59), every board's lit top edge a mix of autumn light and ochre light (hue 68, was 62): one ramp
    # from hue 4 to 68 over 48 L*
    'a': C.mix(R('hair', 'auburn')[1], R('cloth', 'plum')[1], 0.3), 'b': C.mix(R('hair', 'auburn')[2], R('leaves', 'autumn')[2], 0.5),
    'c': C.mix(R('hair', 'auburn')[3], R('metal', 'copper')[3], 0.5),
    'd': R('hair', 'auburn')[4],
    # round 17 (critic: brighten the orange lit edges on the front boards): the edge a mix of autumn light and highlight
    # (L* 71, C 55, was L* 65), the second bevel row a mix of autumn base and light (L* 56, C 48, was L* 53, C 40)
    'e': C.mix(R('leaves', 'autumn')[3], R('leaves', 'autumn')[4], 0.4),
    'E': C.mix(R('leaves', 'autumn')[4], R('leaves', 'autumn')[5], 0.5),
    # the lid, the lightest plane, in three steps (round 14: it was 84 % one colour, flat): shadow copper light (the grain,
    # the far right), base a mix of copper light and ochre highlight, light a mix of that base and ochre highlight (the lit
    # back edge and front board's top row), hue 62 -> 79
    # round 19: the splinter's lit top (the lid's light step; on the silhouette with no outline, see EDGE_OK)
    'S': C.mix(C.mix(R('metal', 'copper')[4], R('cloth', 'ochre')[5], 0.35), R('cloth', 'ochre')[5], 0.5),
    'p': R('metal', 'copper')[4], 'P': C.mix(R('metal', 'copper')[4], R('cloth', 'ochre')[5], 0.35),
    'Q': C.mix(C.mix(R('metal', 'copper')[4], R('cloth', 'ochre')[5], 0.35), R('cloth', 'ochre')[5], 0.5),
    # the posts a step darker than the boards: lit edge rust base (hue 46), body rust shadow, deep a violet mix of copper
    # deep and plum deep (round 14: hue 341 -> 46, was 29 -> 40)
    'h': R('metal', 'rust')[3], 'g': R('metal', 'rust')[2], 'f': C.mix(R('metal', 'copper')[1], R('cloth', 'plum')[1], 0.4),
    # iron (round 14, measured: Sun Haven's crate iron is a mid blue-grey body, L* 39, between a violet deep and a warm
    # light, hue 325 -> 217 -> 118; ours was near-black, L* 11-21, so it led the eye as dark slabs): edge iron deep
    # (violet), body a mix of iron deep and iron base (L* 39, hue 275), lit top edge iron light (warm, L* 59), the rivet a
    # mix of iron light and highlight
    # round 15 (critic: in grey the irons sat within a step of the wood): the body a step lighter, iron base (L* 50)
    'i': R('metal', 'iron')[1], 'j': R('metal', 'iron')[3], 'k': R('metal', 'iron')[4],
    'l': C.mix(R('metal', 'iron')[4], R('metal', 'iron')[5], 0.5),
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
# Round 14 (critic: scattered dark pixels as wear): the lid's three lone dark pixels gone; its grain one dash wandering
# down into ONE knot on the back board, the lit back edge and the front board's top row in the lid's new light step.
# Round 15 (critic: the brightest shape, the raised top-left plank, read as a loose board lying on top): the lid flush at
# one level (its top edge y3 right across), the smashed break now a jagged hole INSIDE the lid's outline (a shaded strip
# of the back board over it, a pale splinter hanging from that edge, the lit face of the far side), the lid one lit top
# plane: its light step an L over both boards' top-left, the base across, the shade at the right end and the break.
# Round 16 (critic: at 1x the hole near the middle merged with the seam into a handle slot or lock notch, a CHEST; a pale
# gap in the bottom outline): the hole moved into the lid's right third with two teeth in its edge (a pale splinter
# hanging from the back board, a tooth of the front board rising), its lower lip lit, the lid's lit front lip unbroken
# below it; the bite out of the bottom board's foot filled. The lid otherwise as round 15.
# Round 17 (critic: at 1x the hole is a notch or a knot, damage only at 4x; the lid's two grain rows run parallel): the
# hole 10 x 4 px in the lid's right third, its top and left inner edges the darkest wood, a near-black core with a solid
# 4 x 3 block, crossed by a 2 px pale splinter hanging from the back board's edge to the lit front lip, the far face lit,
# one bite up into the back board so the top edge is not a straight slot;
# the back board's grain one dash wandering down into the knot, the front board's one short dash rising the other way
# at a different place (no two parallel rows). The one lit plane, the lip and the shaded right end as round 16
# Round 18 (critic: ten rounds at 7.5; at 1x every interior hole reads as a slot or a notch and the splinter is lost; the
# r11 smashed corner was the one damage that read at both 1x and 4x, because it broke the outline): the interior hole
# gone (the lid whole again there), and the lid's top-right corner broken off instead: a bite of 1-3 px out of the
# outline whose edge goes in and out (no even stair), the back board's end splintering, the near-black inside showing
# through the break above the front board's broken end (the darkest wood on it), the far face and the lower lip lit, and
# one 2 px pale splinter from the back board's end sticking up and out past the top outline. The one lit plane, the
# brighter orange edges, the single grain dashes, the irons and the ground shadow as round 17.
# Round 19 (critic: the 1-3 px bite vanished at 1x and the 1 px outlined rod read as a PEG; r7: break by whole corners):
# a 4 x 3 px bite out of the corner (the top outline stops 4 px short, the right outline 3 rows lower) with one tooth of
# board left standing in it, the near-black inside below the bite, and the splinter a separate wedge (SPLINTER): 2 px
# at its root on the corner post, tapering to a 1 px tip, leaning OUT past the right outline at a shallow angle, lit
# along its top with no outline there (S, in EDGE_OK), its underside outlined
# Columns: 0 and 33 the outline; 1-4 the lit post; 5 and 28 the joints; 6-27 the boards; 29-32 the shaded post.
BODY = (3, 1, """
...................................
...................................
.ooooooooooooooooooooooooooooo.....
oQQQQQQQPPppPPPPPPPpppppppppao.....
oQQQPPPpdpPPPPPPPPPPPPppppaoooobo..
ooooooooooooooooooooooooooaoooooeo.
oQQQQQQQQQPPPPPppPPPPPPPPPPaoooePo.
.oPPPPPPPPPPPppPPPPPPPPPPPPPeeeedo.
..oEEEEEEEEEEEEEEEEEEEEEEEEEEEeddo.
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
.ohgfabbbbbbbbbbbbbbbbbbbbaaaggffo.
..oofaaaaaaaaaaaaaaaaaaaaaaaafgffo.
....oooooooooooooooooooooooooooooo.
""")
# the diagonal brace, a step darker than the boards (its body their shadow, its underside their deep), lit along its
# top edge in the same orange as every board's edge, from the lit post's foot to the shaded post's top. Round 12 (critic:
# too close to the boards in value): its body the boards' deep and its underside the posts' deep, two steps under them.
# Round 14 (critic: its alternating light and dark pixels read as a CHAIN): a solid dark plank, its body all the boards'
# deep, ONE lit top edge (2 px a row, so the edge is one unbroken stair) and the outline only along its lower edge
BRACE = (8, 11, """
......................ee
....................eeaa
..................eeaaaa
................eeaaaaoo
..............eeaaaaoo..
............eeaaaaoo....
..........eeaaaaoo......
........eeaaaaoo........
......eeaaaaoo..........
....eeaaaaoo............
..eeaaaaoo..............
eeaaaaoo................
aaaaoo..................
aaoo....................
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
# round 19: the splinter wedge, rooted on the corner post under the bite, leaning out past the right outline.
# Round 20 (critic r19: the bite reads as damage at 1x now, but the splinter reads as a straight PEG or stick): a wedge
# 3 px deep at its root on the post (its lit top, its body and a shadow row under it), reaching 3 px past the right
# outline and tapering, its tip turned up 1 px; the shadow row (the boards' shadow) along its underside
SPLINTER = (36, 4, """
...So
SSSPo
PPbo.
bbo..
oo...
""")
# the contact shadow: a ground layer behind the crate, pushed down and right. Round 13 (critic: it showed only as a small
# block by the right foot, so the crate floated): a 2 px strip along the whole foot, reaching a little down and right.
# Round 14 (critic: it ran up the whole right side like a UI drop shadow): only a band on the ground along the base,
# reaching 3-4 px out past the right side at ground level, nothing up the side
SHADOW = (4, 27, """
.................................sss.
.ssssssssssssssssssssssssssssssssssss
...ssssssssssssssssssssssssssssssss..
""")

W, H = 42, 30
EDGE_OK = set('oabfghiS')   # round 19: S, the splinter's lit top, sits on the silhouette unoutlined (the critic's ruling)


def compose(shadow=True):
    layers = [BODY, BRACE, BRACKET_TL, BRACKET_BR, SPLINTER]   # round 9: the band at the lit post's foot dropped; round 11: the split and the post cap dropped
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
