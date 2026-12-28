"""people_m3_g.py: ROUND 3 of the four men (people_m.py composes, checks and sheets them): THE MAN, HALE, HOLLIS, SILAS at rest, S E N W.

Typed by hand in rows of runs (people_m_g.R): a line is a frame row, then pairs of (frame column, run of letters). Each man is
layers: BODY, TOOL, ARMS (apart, so a breath or a step moves them alone), COLLAR, HEAD, HAT.

THE LINE (LESSONS, P3 people r3): where the outline goes is typed, as `o`; its colour is the fill's it bounds, given here by ink():
the fill's deep step on the left and on top, its darkest on the right and underneath, the dark brown only under the soles. A shine
that meets the upper left edge is typed right to the edge, no line. The line's letters: skin a A, hair h V, beard e f, shirt d c,
trousers z @, boots ( ), coat < >, collar [ ], hat { }, accent / =, tool + -.
Bodies: weight on one leg and the other foot turned out, air between arm and side, a bent elbow, a shoulder down."""
import re

from people_m_g import R

INK = {'skin': 'aA', 'hair': 'hV', 'beard': 'ef', 'shirt': 'dc', 'trousers': 'z@', 'boots': '()', 'coat': '<>', 'collar': '[]',
       'hat': '{}', 'accent': '/=', 'tool': '+-'}
FILL = {'skin': '12347', 'hair': 'BCDEF', 'beard': '560', 'shirt': 'QRTU', 'trousers': 'GHMN', 'boots': 'WXYZ', 'coat': 'lmnq',
        'collar': 'rstu', 'hat': 'ILOPS', 'accent': 'xyv', 'tool': '89'}
SLOT = {c: s for s, v in FILL.items() for c in v}
AT = [(-1, 0), (0, -1), (1, 0), (0, 1), (-1, -1), (1, -1), (-1, 1), (1, 1)]


def ink(part, face=False):
    """every outline px of a part takes the step of the fill it bounds: lit where it looks up or left, dark where it looks down or right.
    A line inside the part (between two legs, a seam) is that fill's darkest; on a face it stays as typed: lids and lashes"""
    x0, y0, rows = part
    g = [list(r) for r in rows]
    h, w = len(g), len(g[0])
    at = lambda x, y: g[y][x] if 0 <= x < w and 0 <= y < h else '.'
    out = [list(r) for r in rows]
    for y in range(h):
        for x in range(w):
            if g[y][x] != 'o':
                continue
            air = [(dx, dy) for dx, dy in AT if at(x + dx, y + dy) == '.']
            if not air and face:
                continue
            near = [SLOT[at(x + dx, y + dy)] for dx, dy in AT[:4] if at(x + dx, y + dy) in SLOT] or \
                   [SLOT[at(x + dx, y + dy)] for dx, dy in AT[4:] if at(x + dx, y + dy) in SLOT] or \
                   [SLOT[at(x + a, y + b)] for a in range(-3, 4) for b in range(-3, 4) if at(x + a, y + b) in SLOT]
            if not near:
                continue
            slot = max(near, key=near.count)
            if slot == 'boots' and y0 + y > 55 and at(x, y + 1) == '.':       # the weight sits here
                continue
            v = sum(dx + dy for dx, dy in air)
            out[y][x] = INK[slot][0 if air and v < 0 else 1]
    return x0, y0, [''.join(r) for r in out]


LIT = {v[0]: v[1] for v in INK.values()}


def seam(over, under):
    """where an arm (or a book) lies over his own body its lit edge is a seam, so it takes the dark step; over the air it stays lit"""
    def at(part, x, y):
        x0, y0, rows = part
        return rows[y - y0][x - x0] if 0 <= y - y0 < len(rows) and 0 <= x - x0 < len(rows[0]) else '.'
    x0, y0, rows = over
    return x0, y0, [''.join(LIT[c] if c in LIT and any(at(u, x0 + i, y0 + j) != '.' for u in under) else c for i, c in enumerate(r)) for j, r in enumerate(rows)]


def turn(part, pivot=48, light='GWlq1oazh<{(d['):
    """a leg or a sleeve typed for one side, turned to the other (x' = pivot - x): the outline is turned round, the colours inside keep
    their order, so the light still falls from the left. Never a face, a book or a scarf"""
    x0, y0, rows = part
    out = []
    for r in rows:
        r = ('.' * x0 + r).ljust(49, '.')
        new, x = ['.'] * 49, 0
        while x < 49:
            if r[x] == '.':
                x += 1
                continue
            e = x
            while e < 49 and r[e] != '.':
                e += 1
            run = r[x:e]
            edge = [c == 'o' for c in run][::-1]
            it = iter([c for c in run if c != 'o'])
            new[pivot - e + 1:pivot - x + 1] = ['o' if o else next(it) for o in edge]
            x = e
        out.append(''.join(new[:48]))
    return 0, y0, out


# ==================================================================================================================
# THE MAN, the player. A tired young farmer: brown hair in a side sweep, tired blue eyes under low lids, a short brown beard, a sheepskin
# jacket, faded jeans. His weight is on his right leg, the other foot is turned out, his left hand is in the jacket's pocket.
# ==================================================================================================================
MAN_HEAD_S = R("""
13 27 oooo      | a cowlick, and a tuft over his left ear
14 18 oooooooooDEDCo
15 17 ooDDEEEEDDDDDCoo
16 16 oDDEEEEEDDCDDDDCo
17 15 oDDEEEEEDDCDDEDDDCo
18 14 oDDEEEEEDDCCDEEDDDCoo
19 13 ooDEEEEDDDCCDEEDDDCBooo
20 13 oDDDEEDDDCCBDEDDDCCBCCBo
21 14 oDDDDDDCCBBDDDDDCCBBooo
22 14 oCDDCCBB333BDDCCBBCBo
23 14 oCCBBB3333333BBBB3CBo
24 14 oCB333333333333333CBo
25 14 oCB3BBBBB333BBBBB2CBo
26 13 o1B33333333333333332B2o
27 12 o32B33222233333222232B22o
28 12 o32B32oooo33333oooo22B21o
29 12 o32532wgiw34333wjiw22B21o
30 12 o32532wiiw24332wiiw25521o
31 13 o155334332342232222551o
32 14 o5553333332223332255o
33 15 o55533666656666255o
34 16 o56665%%%%555665o
35 17 o6666555566655o
36 18 oo666666655oo
37 20 ooooooooo
""")
MAN_HEAD_N = R("""
13 17 oooo
14 16 oDEDoooooooooo
15 15 ooDEEEEDDDDDDDoo
16 15 oDDEEEEDDDCDDDDCo
17 14 oDDEEEEDDDCDDEEDDCo
18 13 ooDEEEEDDDCCDEEEDDDCo
19 12 oooDEEEEDDDCCDDEEEDDCCo
20 11 oBDDEEEDDDDCCDEEEDDDCCBo
21 11 oooDDEEDDDDCCBDDEEDDDCBo
22 14 DDDDDDDCCBBDDDDDDCCBo
23 14 oDDDDDCCBBCDDDDDCCCBo
24 14 oCDDDCCBCCCCDDDCCDCBo
25 14 oCCCCCBCDDCCCCCCDDCBo
26 13 oBCCCCBCDDDDCCCDDDCBB1o
27 12 o32BCCCBCCDDDDCCCDDCBBB2o
28 12 o32BCCBBCCDDDCCBCCCCBB21o
29 12 o32oBCBBCCCDCCBBCCCCBo21o
30 13 oo5BCBBBCCCCBBBCCCBB5oo
31 14 o55BB33BCCBB33BBCBB5o
32 15 o533BB3BBB222BB221o
33 16 oo3333222222211oo
34 18 o33222222111o
""")
MAN_HEAD_E = R("""
14 22 ooooo
15 19 ooooDEDooo
16 17 ooDDEEEDDDCoo
17 16 oDDEEEEDDDCDDDo
18 16 oDEEEEDDDCCDDDDo
19 16 oDDEEEEDDDCCDDDDo
20 15 DDDEEDDDDCCDDDDBo
21 15 oDDDEDDDCCBDDDBB3o
22 15 oDDDDDDCCBBDBB333o
23 15 oCDDDDCCBCCB33333o
24 15 oCCDDCCBCCCB33333o
25 16 oCCDCCBCCB3BBBBBo
26 16 oBCCCBCB33333333o
27 16 oBBC3BC333332223o
28 17 oBB32353333ooo3o
29 17 oB332553333wgi33o
30 18 o333555333wii334o
31 18 oo3355553332222o
32 19 oo5555533666655o
33 20 o5566655666655o
34 20 o55666655555%%o
35 21 o566666655555o
36 23 o566666555o
37 24 ooooooooo
""")
MAN_HEAD_W = R("""
14 22 ooooo
15 20 oooDEDoooo
16 19 ooDDEEEDDDCoo
17 18 oDDEEEEDDDCDDCo
18 17 oDDDEEEDDDDCCDCo
19 16 oDDEEEEDDDDCCDDCo
20 17 DDDEEDDDDDCCDDCBo
21 16 o3DDDEDDDDDCCDDCBo
22 16 o333DDDDDDCCBDDCBo
23 16 o43333DDDDCCBDDCBo
24 16 o4333333DDCCBCDCBo
25 16 oBBBBB333CCCBCCBo
26 16 o433333333CBCCCBo
27 16 o3222333333BC3BBo
28 16 o3ooo33335323BBo
29 15 o43giw333355233Bo
30 14 o443iiw333555322o
31 15 o2222333555533oo
32 14 o5666633355555oo
33 14 o5566655666555o
34 14 o%%55555666655o
35 14 o555566666665o
36 15 o555666665o
37 16 ooooooooo
""")
MAN_COLLAR_S = R("""
36 16 ouu 30 tso
37 15 outtu 28 utttso
38 14 outtsutTTTTTRRtutssso
39 15 outtuttTTTTRtuttsso
40 14 ouutsttutTTRttuttssso
41 15 oottuttstTttsttusoo
42 16 oottsuttsttsutsoo
43 17 ooussoottsoosso
44 19 ooo 24 ooo 29 oo
""")
MAN_COLLAR_N = R("""
35 17 ouuuttttttttsoo
36 16 ouuttttttttttsssoo
37 14 ouutttuttttttuttttsso
38 15 outtsttttstttsttsso
39 14 orttttuttttsttttsssso
40 16 orusttstttsttssoo
41 17 oottsoottsoosso
42 19 ooo 24 ooo 29 oo
""")
MAN_COLLAR_E = R("""
33 17 ooo
34 15 ouutuo
35 14 ouuttsut
36 14 oustutttt
37 15 osttsuttuttsutto
38 14 oostutttsttutttsoo
39 16 orsststtutttstso
40 17 oorssoosttsotso
41 19 oooo 24 ossso 29 oo
42 25 ooo
""")
MAN_COLLAR_W = R("""
33 29 oooo
34 28 outtso
35 27 tutttsso
36 26 ttttutsso
37 18 ouuttuttsttuttso
38 17 oouutttutttsttutso
39 17 outtsttuttsttssro
40 17 ottsotutsoosssoo
41 18 oo 20 ossso 26 oooo
42 21 ooo
""")
MAN_BODY_S = R("""
39 14 oo 33 oo
40 15 oqqqnnnnnnnnnmmmmo
41 15 oqqnnnnnlnnnnmmmmo
42 16 oqqnnnnlnnnnmmmo
43 16 oqqnnnnlnnnmmmmo
44 16 oqnnnmnlnnmnmmo
45 17 oqnnnmnlnmnmmo
46 17 oqnnnnnlnnnmmo
47 17 oqlllnlnllllmo
48 16 oqqnnnnlnnnnmmo
49 16 oqnnnnnlnnnmmlo
50 16 olllllllllllllo
51 16 oRTTTTTRRTTRRQo
52 16 oNMMMMMHMMMHHGo
53 16 oNMMMMHoMMMHHGo
54 16 oNNMMMHoMMMHHHGo
55 16 oNMMMHoooMMMHHGo
56 16 oNMMMHo 25 oMMMHHGo
57 16 oMMMHGo 25 oMHHHGGo
58 15 oZYYYXXo 26 oYYYXXXo
59 15 oZYYXXXo 26 oYYYXXXXo
60 15 oZYYXXXo 26 oYYYYXXXXo
61 15 oooooooo 26 oooooooooo
""")
MAN_ARM_HANG = R("""
39 11 ooo
40 10 oqqnm
41 9 oqnnmm
42 9 oqnnmmo
43 8 oqnnnmo
44 8 oqnnmo
45 8 oqnnmo
46 8 oqnnmo
47 8 ollllo
48 8 ottsro
49 8 o43332o
50 8 o43232o
51 8 o3322oo
52 9 oooo
""")
MAN_ARM_POCKET = R("""
39 33 ooo
40 33 nnmo
41 33 nnnmo
42 32 oonnmmo
43 33 onnmmo
44-46 33 onnmmo
47 33 olllmo
48 33 ottsro
49 32 o23333o
50 32 o23232o
51 32 oo3222o
52 34 oooo
""")
MAN_BODY_N = R("""
39 14 oo 32 oo
40 15 oqqqnnnnnnnnnmmmmo
41 15 oqqnnnnnnnnnnmmmmo
42 16 oqnnnlnnnnlnnmmo
43 16 oqnnnnllllnnnmmo
44 17 oqnnnnnnnnnnmmo
45 17 oqnnnnmnnnnmmo
46 17 oqnnnnnnnnnmmo
47 17 ollllllllllllo
48 17 oqqnnnnnnnnnmmo
49 17 oqnnnnnnnnnmmlo
50 17 olllllllllllllo
51 17 oRTTTTTRRTTRRQo
52 17 oNMMMMMHMMMHHGo
53 17 oNGGGMHoMGGGHGo
54 16 oNNMMMHoMMMHHHGo
55 16 oNMMMHoooMMMHHGo
56 15 oNMMMHHo 25 oMMHHGo
57 15 oMMMHHGo 25 oMHHGGo
58 14 oZYYYXXo 25 oYYYXXXo
59 13 oZYYYXXXo 25 oYYXXXXo
60 12 oZYYYYXXXo 25 oYYXXXWo
61 12 oooooooooo 25 oooooooo
""")
MAN_BODY_E = R("""
40-41 16 oqqnnnnnnnnmmlo
42-43 16 oqnnnnnnnnnnmmlo
44 17 oqnnnnnnnnnmmlo
45 18 oqnnnnnnnmmlo
46 18 oqnnnnnnmmlo
47 17 oqnnnnnnnmmlo
48-49 17 oqnnnnnnmmmlo
50 17 olllllllllllo
51 17 oRTTTTTTRRRQo
52 17 oNMMMMMMHHHGo
53 17 oNMMMMMMHHHHGo
54 17 oNMMMMooMHHHGo
55 16 oNMMMHo 24 oMHHGGo
56 16 oNMMMHo 25 oMHHGGo
57 15 oMMMHGo 25 oHHHGGo
58 14 oZYYYXXo 25 oYYXXXWo
59 13 oZYYYXXXo 25 oYYXXXXXoo
60 13 oZZYYYXXXo 25 oYYYXXXXXWo
61 13 oooooooooo 25 ooooooooooo
""")
MAN_ARMS_E = R("""
41 19 oqqnnmo
42 18 oqqnnmo
43 17 oqqnnmo
44-46 17 oqnnmo
47 17 olllmo
48 17 ottsro
49 17 o43332o
50 17 o43232o
51 17 oo3222o
52 19 oooo
""")
MAN_ARMS_W = R("""
41 23 oqnnmmo
42 24 oqnnmmo
43 25 oqnnmmo
44-46 26 oqnnmo
47 26 olllmo
48 26 ottsro
49 25 o43332o
50 25 o43232o
51 25 o4322oo
52 26 oooo
""")
HALE_HAT = R("""
13 19 oooooooooo
14 17 ooPPOOOOLLLLoo
15 16 oPSPOOOOOOLLLLIo
16 16 oPSPOOOOOOLLLLIo
17 16 oPPPOOOOOOLLLIIo
18 16 oLLIIIIIIIIIIIIo
19 12 ooooPPOOOOOOOOOOLLLLoooo
20 11 oPPOOOOOOOOOOOOOLLLLLLLIIo
21 12 oooooooooooooooooooooooo
""")
HALE_HEAD_S = R("""
22 12 oFFED22222222222222DCCBo
23 11 oFFFEDC3344443333332DDCCBo
24 11 oFEFFD3CCCC3333CCCC2EDDCBo
25 11 oFFEEDKKKKKK33KKKKKKDEDCBo
26 11 oFEFDKKwgiwK34KwgiwKKDDCBo
27 11 oEFEDCKwjiwK34KwjiwKCDCBBo
28 12 oEDC3K3jj3K44K3jj3K3CCBo
29 12 ooDC23KKKK3443KKKK32BCoo
30 14 ooo77333422333772ooo
31 16 o73233333323372o
32 16 o33323ppp323322o
33 17 o333332233322o
34 18 oo33333322oo
35 20 oooooooo
""")
HALE_HEAD_N = R("""
22 13 oFEEEDEFEEDDEEDCCCCBo
23 12 oFFEEEDFFEEDDEEDDCCCBBo
24 11 oFFFEEDEFFEEDDEEDDCCCCBBo
25 11 oFFEEEDEFFEEDDEEDDCDCCBBo
26 11 oEFFEEDEFEEDDDEEDCDCCCBBo
27 12 oEFEEDDEEEDCDDDDCCCCBBo
28 12 oDEEEDCEEDDCDDDCCBCCBBo
29 13 oDEEDCDEDDCCDDCCBBBBo
30 14 oDEDCDDDCCDDCCBBBBo
31 15 ooDCCDDCCCDCCBBoo
32 17 oo2CC22CC2Coo
33-34 19 o3222221o
35 18 oo3222221oo
""")
HALE_HEAD_E = R("""
22 14 oFFEEDDCC222222222o
23 13 oFFFEEDDCC333334443o
24 13 oFEFFEDDDCB333CCCC3o
25 13 oFEEFFEDDCB33KKKKK3o
26 13 oEFEEFDDKKKKKKwgiK34o
27 13 oEEFEDC322333KwjiK334o
28 14 oDEDDC312333K3jjK334o
29 15 oDDCC2237733KKK332o
30 16 ooCB237773333332o
31 18 o2233333323332o
32 19 o233333332pppo
33 19 o223333333333o
34 19 o2222223333oo
35 19 o2222ooooooo
""")
HALE_BODY_S = R("""
35 18 oooooooooooo
36 17 oqqnnuuttnnmmo
37 15 ooqqnnnuuttnnnmmoo
38 15 oqqqnnnnllnnnnmmmo
39 16 oqqnnnnnlnnnnmmo
40-41 17 oqqnnnnlnnnmmo
42 17 oqnnnnnlnnnmmo
43 17 oqnnnnqlnnnmmo
44-46 17 oqnnnnnlnnnmmo
47 17 oqnnnnqlnnnmmo
48 17 oqnnnnnlnnnmmo
49 17 olllllllllllmo
50 16 oqqnnnloolnnmmmo
51 16 oqqnnloHHolnnmmo
52 16 ooooooMHHGoooooo
53 19 oNMMHHMHHGGo
54 19 oNMMHooMHHGo
55 19 oMMMHooHHGGo
56-58 19 oMMHo 26 oHGGo
59 18 oZYYXo 26 oYXXWo
60 17 oZYYYXo 26 oYYXXXoo
61 17 ooooooo 26 oooooooo
""")
HALE_ARM_HANG = R("""
38 13 oooo
39 12 oqqnn
40 11 oqqnnm
41 11 oqnnnmo
42-43 10 oqqnnmo
44-45 10 oqnnnmo
46 11 oqnnnmo
47-48 12 oqnnmo
49 12 ottsso
50 12 o4333o
51 12 o43322o
52 13 o3221o
53 14 oooo
""")
HALE_ARM_BOOK = R("""
37 30 nnooo
38 30 nnnmmo
39-41 31 oqnmmo
42-44 32 oqnmmo
45 32 oqnnmo
46 32 oqnnnmo
47 30 ooonnnmmo
48 28 ottsnnnmmo
49 28 ottsnnnmo
50 28 ottsnmmo
51 28 oooooooo
""")
HALE_BOOK_S = R("""
39 20 oooooooooo
40 20 o999999sso
41-42 20 o98tt88sso
43-44 20 o9tttt8sso
45-46 20 o98tt88sso
47 20 o98o444oso
48 20 oooo43322o
49 23 o33322o
50 24 ooooo
""")
HALE_BODY_N = R("""
36 18 ouuttttttsso
37 15 oooqqnllllllmmmooo
38 15 oqqqnnnnnnnnnmmmmo
39 16 oqqnnnnnnnnnmmmo
40 17 oqqnnnnnnnnmmo
41 17 oqnnnnnnnnnmmo
42 17 oqnnnnnnnnnmmo
43 17 oqnnnnnmnnnmmo
44 17 oqnnnnnmnnnmmo
45 17 oqnnnnnmnnnmmo
46 17 oqnnnnnmnnnmmo
47 17 oqnnnnnmnnnmmo
48 17 ollllllllllllo
49 17 oqnnnnnlnnnmmo
50 16 oqqnnnnnlnnnmmmo
51 15 ommmmmmmmllmmmmllo
52 15 oooooooooooooooooo
53 17 oNMMHMMHHGGGo
54 17 oNMHo 22 ooMHGGo
55 17 oMMHo 24 oHHGGo
56 17 oMMHo 25 oHGGo
57 17 oMMHo 25 oHGGo
58 17 oMMHo 25 oHGGo
59 16 oZYYXo 25 oYXXWo
60 14 ooYYYXXo 25 oYXXXWo
61 14 oooooooo 25 ooooooo
""")
HALE_BODY_E = R("""
36 19 ouuuttso
37 17 ooqqnnnnnmoo
38-39 17 oqqnnnnnnmmmo
40-43 17 oqnnnnnnnmmlo
44 18 oqnnnnnnmmlo
45-47 18 oqnnnnnmmlo
48 18 olllllllllo
49 17 oqnnnnnnmmlo
50 16 oqqnnnnnnmmllo
51 16 oqnnnnnnnmmllo
52 16 oooooooooooooo
53 18 oNMMHHHHGGo
54 18 oNMHo 23 ooHGo
55 18 oMMHo 25 oHGo
56-57 18 oMMHo 26 oHGo
58 17 oMMHo 27 oHGo
59 16 oZYYYXoo 27 oYXXooo
60 16 oZYYYYXXo 27 oYXXXXWo
61 16 ooooooooo 27 oooooooo
""")
HALE_ARM_E = R("""
38 19 oqqnmo
39 18 oqqnnmo
40-43 17 oqqnnmo
44 17 oqnnnmo
45-46 18 oqnnnmo
47 19 oqnnmo
48 19 ottsso
49 19 o4333o
50 19 o43322o
51 20 o3221o
52 21 oooo
""")
HALE_BOOK_E = R("""
40 26 oooooooooo
41 26 o999999sso
42 26 o98tt88sso
43-44 26 o9tttt8sso
45 26 o98tt8o44oo
46 26 o98tt8o433o
47 26 o98888o332o
48 26 oooooooo22o
49 33 oooo
""")
HALE_BOOK_W = R("""
39 17 oooooooooo
40 17 oss999999o
41 17 oss98tt88o
42-43 17 oss9tttt8o
44-46 17 oss98tt88o
47 17 oss988888o
48 17 oooooooooo
""")
HALE_ARM_W = R("""
38 23 oqqnmo
39-40 23 oqqnnmo
41 24 oqqnnmo
42 25 oqnnnmo
43-44 26 oqnnnmo
45 25 oqnnnnmo
46 22 oqqnnnnnmmo
47 20 oqqnnnnnmmoo
48 18 o43tsnnmmmoo
49 17 o43322oooo
50 18 ooooo
""")
HOLLIS_HAT_S = R("""
15 19 oooooooooo
16 17 ooPPPOOOOOOLoo
17 16 oPSPPOOOOOOOLLIo
18 15 oPPSPPOOIOOOOOLLIo
19 14 oPPPPPOOOIOOOOOLLLIo
20 14 oPPPPOOOOIOOOOOOLLIo
21 14 oPPPOIIIIIIIIIIIILIo      | the crown's front seam, over the peak
22 13 ooIIISSPPPPPPPOOOOIIoo      | the peak: lit on top, drooping at the sides, dark underneath
23 13 oIPSSPPPPPPOOOOOOOLLIo
24 12 oIPPPPOOOOOOOOOLLLLLLIIo
25 12 ooooIIIIIIIIIIIIIIIIoooo
""")
HOLLIS_HAT_E = R("""
15 19 ooooooooo
16 17 ooPPPOOOOOoo
17 16 oPSPPOOOOOOLLo
18 15 oPPPPOOOOOIOOLLo
19 15 oPPPOOOOOOOIOOLIo
20 15 oPPPOOOOOOOOIOLLIo
21 15 oPPOOOOOOOOOILLLIooo
22 15 oPPOOOOOOOOOLLLIOOLLooo
23 15 oIIIIIIIIIIIIIIILLLLLLIoo
24 15 ooooooooooooooooIIIIIIIoo
25 30 oooooooo
""")
HOLLIS_HAT_W = R("""
15 21 ooooooooo
16 20 ooPPPOOOLLoo
17 19 oPSPPOOOOOLLLo
18 18 oPPPOIOOOOOOLLLo
19 17 oPPPOIOOOOOOOLLIo
20 16 oPPPOIOOOOOOOOLLIo
21 14 oooPPPIOOOOOOOOLLLIo
22 11 oooPPOOPPPOOOOOOOLLLIIo
23 10 ooOOLLLLIIIIIIIIIIIIIIIo
24 9 oLLLIIIIIooooooooooooooo
25 10 oooooooo
""")
HOLLIS_HAT_N = R("""
15 19 oooooooooo
16 17 ooPPPOOOOOOLoo
17 16 oPSPPOOIOOOLLLIo
18 15 oPPSPPOOIOOOOLLLIo
19 14 oPPPPPOOOIOOOOLLLLIo
20 14 oPPPPOOOOIOOOOOLLLIo
21 14 oPPPPOoooooooOLLLIIo
22 14 oPPPOoCDDCBCCoOLLIIo
23 14 oPPPOoCDCCBCCoOLLIIo
24 14 oPPPLLLLLLLLLLLLLIIo
25 14 oooooooooooooooooooo
""")
HOLLIS_HEAD_S = R("""
25 13 oC 33 Bo
26 13 oDC2222222222CCCC22CBo
27 13 oDJ3CCCC33333333C2JBo
28 13 oCJ33oooo3333oooo32JBo
29 12 o2JC3owgiw3443wgiwo2CJ1o
30 12 o32C33wjiw3443wjiw32C21o
31 12 o32C333jj334433jj332C21o
32 13 oCD3777333223337772DBo
33 13 o5J6E33EEEEEEEE33E6J5o
34 14 o6J6EE66666666EE6J5o
35 14 o5666666%%%666666J5o
36 15 o5J66666556666J55o
37 16 o5JJ66666666J55o
38 17 oo5566666555oo
39 19 oooooooooo
""")
HOLLIS_BODY_S = R("""
37 15 oooooooooooooooooo
38 14 oovvvyyyyyyyyyyyyxxooo
39 14 qqvvvyyyyyyyyyyxxxxnm
40 14 mqNvvvyyyyyyyyxxxNnmm
41 14 nqNMvvvyyyyyyxxxNHnmm
42 14 oqNNnqvvyyyyxxmmNHnmo
43 14 oqNNqqnnvyyxnnmmNHnmo
44 14 omJNNNNNNvxNNNNNNJHmo
45 14 omNNNNNNMMMMMMMMHHHmo
46 14 oqNNMHHHHHHHHHHMMHHGo
47 14 oNNNMHNNMMMMMMHMMHHGo
48 14 oNNNMHNMMMMMMMHMMHHGo
49 14 oNNNMHHHHHHHHHHMMHHGo
50 14 oNNNMMMMMMMMMMMMMHHGo
51 14 oNNNMMMMMMHMMMMMHHGo
52 14 oNNMMMMMHoHMMMMMHHGo
53 13 oNNMMMMHHoooMMMHHHHGo
54 13 oNNMMMMHo 25 oMMMMHHGo
55 13 oNMMMMHHo 25 oMMMMHHGo
56 13 oHHHHHHGo 25 oHHHHHGGo
57 12 oZYYYYXXXo 25 oYYYXXXWo
58 11 oZYYYYYXXXo 25 oYYYYXXXWo
59 11 oZYYYYYXXXo 25 oYYYYXXXWo
60 10 oZZYYYYYXXXo 25 oYYYYXXXXWo
61 10 oooooooooooo 25 ooooooooooo
""")
HOLLIS_ARM_HIP = R("""
38 11 oooo
39 10 oqqnm
40 9 oqqnnm
41 8 oqqnnnm
42 7 oqqnnnmo
43 6 oqqnnnmo
44 6 oqnnnmo
45 5 oqqnnmmo
46 5 oqnnnnmmooooo
47 5 oqnnnnnnl443o
48 6 ooqnnnnml4332o
49 8 oolmmml3321o
50 10 oooooo221o
51 15 oooo
""")
HOLLIS_ARM_RAG = R("""
38 34 ooo
39 33 nnmmo
40 33 nnnmmo
41 33 onnnmmo
42 34 onnnmmo
43 36 onnmmo
44-46 37 onnmmo
47 37 onmmmo
48 37 oqqnmo
49-50 37 o4332o
51 37 ottsro
52 36 outsrso
53 36 outsrsso
54 36 ottsrsro
55 36 otsrosso
56 36 osro.oro
57 36 ooo..oo
""")
HOLLIS_BODY_N = R("""
38 14 oo 33 oo
39-40 14 oqNMqqqqnnnnnnmmMHmmo
41 14 oqNMMqqnnnnnmmMMHmmmo
42 14 oqnNMMnnnnnmmMMHmmmmo
43 14 oqqnNMMnnnnMMHmmmmmmo
44 14 oqqnnNMMMMMMHnnmmmmmo
45 14 omNNNNMMMMMMMHHHHHGmo
46 14 oNNNMMMMMMMMMMMHHHHGo
47 14 oNNMMMMMMMMMMMMHHHHGo
48 14 oNNHHHHHMMMMHHHHHHHGo
49-50 14 oNNHMMMHMMMMHHMMMHGGo
51 14 oNNMHHHMMMMMHHHHHHGo
52 14 oNNMMMMMHoHMMMMHHGGo
53 14 oNNMMMMHHoooMMMHHHGGo
54-55 14 oNMMMMHGo 26 oMMMMHHGo
56 14 oHHHHHHGo 26 oHHHHHGGo
57 14 oZYYYYXXo 26 oYYYXXXXWo
58-59 13 oZYYYYYXXo 26 oYYYYXXXXWo
60 12 oZYYYYYYXXo 26 oYYYYYXXXXWo
61 12 ooooooooooo 26 oooooooooooo
""")
HOLLIS_BODY_E = R("""
34 18 ooo
35 17 oyyx
36 16 oyyxxy
37 16 oyxxyyyyyyyyoooooo
38 15 oooNNxyyyyyyyyyyyxxo
39 15 oqqNNHnvvvyyyyyyyxxo
40 15 oqqnNNHnnnvvyyyyxxmo
41 16 oqqnnNNHnnNNvyxMHHo
42 16 oqqnnnNNHoNMMMMMHHo
43 17 oqnnnnnNJNMMMMMHGo
44 17 oqnnnnNNNMHHHHMHGo
45 18 oqnnNNNMMHMMMHMHGo
46 18 oNNNNNMMMHHHHMMHGo
47 17 oNNNMMMMMMMMMMHHHGo
48 16 oNNNMMHHHHMMMMMHHHGo
49 16 oNNNMMMMMMMMMMMHHHGo
50 16 oNNMMMMMMMMMMMHHHGo
51 16 oNNMMMMMMMMMHHHHGo
52 16 oNNMMMMHooHHMHHHGo
53 15 oNNMMMMHo 26 oMHHHHGo
54 15 oNMMMMHHo 26 oMHHHHHGo
55 15 oNMMMMHo 27 oMHHHHGo
56 14 oHHHHHHGo 27 oHHHHGGo
57 14 oZYYYYXXo 28 oYYXXXWo
58 14 oZYYYYYXXoo 28 oYYXXXXXoo
59 14 oZYYYYYXXXo 28 oYYYXXXXXWo
60 14 oZZYYYYYXXXo 28 oYYYXXXXXWo
61 14 oooooooooooo 28 ooooooooooo
""")
HOLLIS_ARMS_E = R("""
37 18 oooo
38 17 oqqnno
39 16 oqqnnnmo
40 15 oqqnnnnmo
41 14 oqqnnnnmo
42 13 oqqnnnnmo
43 12 oqqnnnnmo
44 11 oqqnnnnmo
45 11 oqnnnnmo
46 10 oqqnnnmo
47 10 oqnnnnmmooooo
48 10 ooqnnnnnnnl443o
49 12 ooqnnnnmml4332o
50 14 oollmmml3321o
51 16 ooooooo221o
52 23 oooo
""")
HOLLIS_ARMS_W = R("""
39 22 oqqqnmo
40 22 oqqqnnmo
41 23 oqqnnmo
42 23 oqqnnmo
43 23 oqqnnmo
44 22 oqqnnnmo
45 20 ooqqnnnmo
46 19 omqnnnmoo
47 18 o4432moo
48 18 o43321o
49 18 oo3221o
50 20 oooo
""")
SILAS_HAT_S = R("""
14 19 oooooooooo
15 16 oooPPPOOOOLLLooo
16 14 ooPPPPOOOOOOOLLLLIoo
17 13 oPPPPPOOOOOOOOLLLLLLIo
18 13 oPPPPOOOOOOOOOOLLLLIIo
19 13 ooIIIILLLLLLLLLLIIIIoo
20 14 ooSSSPPPPPPPPOOOOOoo
21 15 oPPPPPPOOOOOOOOLLo
22 16 oooooooooooooooo
""")
SILAS_HAT_E = R("""
15 20 oooooooooo
16 16 ooooPPPOOOOOLLoo
17 14 ooPPPPOOOOOOOLLLLoo
18 13 oPPPPOOOOOOOOOLLLLIoo
19 13 oPPPOOOOOOOOOLLLLLIPPoo
20 13 ooOOOOOOOLLLLLLIIIPPPPOo
21 14 ooIIIIIIIIIIIIoooOOLLLo
22 15 ooooooooooooooooooooo
""")
SILAS_HAT_W = R("""
15 19 oooooooooo
16 17 ooPPPPOOOOLLoooo
17 16 ooPPPPOOOOOOOLLLLoo
18 15 ooPPPPPOOOOOOOLLLLLIo
19 13 ooPPIPPPPOOOOOOOLLLLLIo
20 12 oPPPPOIIIOOOOOLLLLLLLIoo
21 12 oPPPOoooIIIIIIIIIIIIIoo
22 13 ooooooooooooooooooooo
""")
SILAS_HAT_N = R("""
14 19 oooooooooo
15 16 oooPPPOOOOLLLooo
16 14 ooPPPPOOOOOOOLLLLIoo
17 13 oPPPPPOOOOOOOOLLLLLLIo
18 13 oPPPPOOOOOOOOOOLLLLIIo
19 13 oPPPOOOOOOOOOOOOLLLIIo
20 13 ooOOOOOOOOOOLLLLLLIIoo
21 14 oIIIIIIIIIIIIIIIIIIo
22 14 oooooooooooooooooooo
""")
SILAS_HEAD_S = R("""
21 13 oD 33 Bo
22 13 oDDCB2222222222222CCBo
23 13 oDDFECBB3333333332BCBo
24 13 oDFFCBB33333333332BEBo
25 13 oEFCBB333333333322BEBo
26 13 oFEC2BBBB3333BBBB2BEBo
27 13 oFEB1oooo3443oooo1BEBo
28 13 oFEB3wgiw3443wgiw2BEBo
29 13 oFEB33jj334433jj32BEBo
30 13 oEDB32223344332222BDBo
31 13 oCBo23333323333322oBBo
32 13 oBo0223333223333220oBo
33 14 oo0023233333323200oo
34 16 o00033pppp33000o
35 17 o000333333000o
36 18 oo00000000oo
37 20 oooooooo
""")
SILAS_HEAD_N = R("""
22 13 oC 33 Bo
23 13 oCDDDCCCBCDDDDCCBCDDBo
24 13 oDDDDCCBBCDDEDCCBCDCBo
25 13 oDDEDCCBCDDEDCCBBCDCBo
26 13 oEDDCCBBCDDDDCCBCCDDBo
27 13 oEDCCBCCDDDCCBBCCCDDBo
28 13 oFECCBBCCCDDCCBCCCCEBo
29 13 oFECCBCCCCDCCBBCCCCEBo
30 13 oEDCBBCCCCCCCBCCCCCDBo
31 13 oCBCBBBCCCCCBBBCCCBBBo
32 13 ooBCB22BCCCCB2BCCCBBoo
33 14 ooB222BBCCB222BCB2oo
34 16 o32222BB2222222o
""")
SILAS_HEAD_E = R("""
23 14 oDDFCCBCCB2222222o
24 14 oDDFECBCCCB333333o
25 14 oDFFCBBCCCB333333o
26 14 oDFEEBCDCB33BBBB3o
27 14 oDFFEECDCB333ooo3o
28 14 oCFFFECCDB333wgi3o
29 14 oCCFFECCB33333jj33o
30 15 oCCFECB3333322234o
31 15 oCBCCB0322333334o
32 16 oBCCB0032233332o
33 17 oBB00003223333o
34 18 o0000000033ppo
35 19 o1000000000o
36 19 o112oo0000oo
37 25 oooo
""")
SILAS_BODY_S = R("""
36 17 oouuttttttssoo
37 16 ouuttttttttsssro
38 16 ouutttttttssssro
39 17 osssssssssrrro
40 16 oqqoooooooottsmo
41 16 oqqnnnnnnlnnmmmo
42 17 oqqnnnnnlnnmmmo
43 17 oqnnnnnnlnnmmmo
44 17 oqnnnnnnlnnmmo
45-46 18 oqnnnnnlnnmmo
47 18 oqqnnnnlnnmmo
48 17 oxyxxxxxxxxxvo
49 17 oooooooooooooo
50-51 18 oNMHo 25 oMHGo
52-53 18 oNMHo 26 oMHGo
54-56 18 oNMHo 27 oMHGo
57 18 oHHGo 28 oHGGo
58 17 oZYXXo 28 oYXXWo
59 17 oxZYXXo 28 oYXXWvo
60 16 oxyyxYxo 28 oxxYxvvo
61 16 oooooooo 28 oooooooo
""")
SILAS_TAIL_S = R("""
40 25 ottsso
41 26 ottso
42 26 ottsro
43 26 osrrro
44 26 ottso
45 27 ottro
46 27 ososro
47 28 oo.o
""")
SILAS_TOOL_S = R("""
36 37 ooooooo
37 37 oZYYYXo
38 37 oooYooo
39-51 39 oYo
52 36 ooooYoooo
53 36 o9999988o
54-58 36 o9998888o
59 36 oy98888vo
60 37 oyyxvvo
61 38 ooooo
""")
SILAS_ARM_HANG = R("""
40 14 ooo
41 13 oqqn
42 12 oqqnn
43 12 oqnnmo
44 11 oqqnnmo
45 11 oqnnnmo
46 11 oqnnmo
47-49 12 oqnmo
50 12 olllo
51 11 oo433o
52 11 o43322o
53 12 o3221o
54 13 oooo
""")
SILAS_ARM_SPADE = R("""
40 31 ooo
41 31 nnmooo 38 ooooo
42 31 nnnmmmoo433o
43 31 oonnmmmo4332o
44 33 ooommo3321o
45 36 ooooooo
""")
SILAS_BODY_N = R("""
35 17 oouuttttttssoo
36 16 ouuttttttttsssro
37-38 16 ouutttttttssssro
39 17 osssssssssrrro
40 16 oqnnoooooooommmo
41 16 oqqnnnnnnnnnmmmo
42 16 oqqnnnnnnnnmmmo
43 16 oqnnnnnlnnnmmmo
44 17 oqnnnnlnnnmmmo
45 17 oqnnnnlnnnmmo
46 17 olllllllllllo
47 17 oqqnnnnnnnmmo
48 17 oxyxxxxxxxxxvo
49 17 oooooooooooooo
50-51 18 oNMHo 26 oMHGo
52-53 17 oNMHo 26 oMHGo
54-56 16 oNMHo 26 oMHGo
57 16 oHHGo 26 oHGGo
58 15 oZYXXo 26 oYXXWo
59 14 oxZYXXo 25 oxYXXWo
60 13 oxyyxYxo 25 oxxYxvvo
61 13 oooooooo 25 oooooooo
""")
SILAS_BODY_E = R("""
34 19 ooo
35 18 ouutt
36 17 ouutttttssro
37 16 ouuttttttttsssro
38 16 ouutttttttssssrro
39 16 oossssssssssrrroo
40 15 oqqqoooooooommmmo
41-42 14 oqqnnnnnnnnnnmmmlo
43 14 oqqnnnnnnnnnmmmlo
44-45 15 oqnnnnnnnnnmmmlo
46-47 16 oqnnnnnnnnnmmlo
48 16 oxyxxxxxxxxxxvo
49 16 ooooooooooooooo
50-51 17 oNMHo 25 oHGo
52-53 16 oNMHo 25 oHGo
54 16 oNMHo 26 oHGo
55-56 15 oNMHo 26 oHGo
57 15 oHHGo 27 oGGo
58 14 oZYYXXo 27 oXXWo
59 14 oxYYXXXo 27 oXXXWoo
60 13 oyxxYXXxvo 27 oxXXXXxoo
61 13 oooooooooo 27 ooooooooo
""")
SILAS_TAIL_E = R("""
40 26 ottsso
41 27 ottso
42 27 ottsro
43 27 osrrro
44 27 ottso
45 28 ososo
46 28 oo.o
""")
SILAS_ARM_E = R("""
40 17 oooo
41 16 oqqnnmo
42 15 oqqnnnmo
43-44 14 oqqnnnmo
45 14 oqnnnmo
46 15 oqnnnmo
47 16 oqnnnmo
48 17 oqnnmo
49 17 ollllo
50 17 o4333o
51 17 o43322o
52 18 o3322o
53 19 oooo
""")
SILAS_ARM_FAR_E = R("""
42 31 ooo
43 30 mmmoo 36 oooo
44 30 olmmmo433o
45 32 oooo4332o
46 35 oo332o
47 37 ooo
""")
SILAS_ARM_W = R("""
41 23 oqqnnmo
42 22 oqqnnnmo
43 19 ooqqnnnnmo
44 8 oooo 15 oooqqqnnnnnmo
45 7 o433oooqqqnnnnnnmoo
46 7 o4332qqqnnnnoooo
47 7 o3321nnnoooo
48 8 ooooooo
""")
SILAS_ARM_FREE_W = R("""
41 24 oqqnnmo
42-43 25 oqqnnmo
44 25 oqnnnmo
45 24 oqnnnmo
46 23 oqnnnmo
47 22 oqnnmo
48 21 oqnnmo
49 21 olllo
50 20 o4332o
51 20 o332o
52 21 ooo
""")
HOLLIS_HEAD_N = R("""
26 13 oCDDDCCCBCDDDCCCBCDCBo
27 13 oJDDDCCBBCDDDCCBBCDJBo
28 13 oJJDCCCBCCDDCCCBCCCJBo
29 12 o3BJJCCBBCCDDCCBBCCJJ22o
30 12 o32BJCCBCCCDCCCBCCCJB21o
31 12 o325BCCBCCCCBCCCBCCB521o
32 12 oo55BBCBBCCCBBCCBBCB55oo
33 13 o55BBBCBBCCCBBCCBBBB5o
34 13 o55BBCBBCCCBBCCBBCBB5o
35 14 o5BBBCBBCBBBCCBBCB5o
36 14 ooBBoBBBBooBBBBoBBoo
37 15 oovvvyyyyyyyyyyxxo
38 14 ovvvyyyyyyyyyyyyxxxo
39 14 ovvyyyyyyyyyyyyyxxxo
40 14 oovvyyyyyyyyyyyyxxoo
41 16 oovvyyyyyyyyxxoo
42 18 oovvyyyyxxoo
43 20 oovyyxoo
44 22 oooo
""")
HOLLIS_HEAD_E = R("""
25 15 oDDCCCBCC22222222o
26 15 oDDCCBCCB233CCC32o
27 15 oDDCCJJCB33C333C3o
28 15 oDCCJJJCB3333ooo3o
29 16 oCCC332B3333wgi34o
30 16 oCCB321B3333wji334o
31 17 oCB321533333jj334o
32 17 oCBC655377733332o
33 18 oCJ6E6EE3EEEEEo
34 18 oBJJ66666666%%o
35 18 oB2J6666666665o
36 18 oB2566666J655o
37 18 oBB26666JJ55o
38 18 oBBoo55555oo
39 23 ooooo
""")


# the lids shut, laid over the rest pose
BLINK = {'man': {'S': R("""
28 18 3333 27 3333
29 18 2222 27 2222
30 18 oooo 27 oooo
"""), 'E': R("""
28 28 333
29 28 222
30 28 ooo
"""), 'W': R("""
28 18 333
29 18 222
30 18 ooo
""")}, 'hale': {'S': R("""
26 18 2222 26 2222
27 18 oooo 26 oooo
28 18 3333 26 3333
"""), 'E': R("""
26 27 222
27 27 ooo
28 27 333
""")}, 'hollis': {'S': R("""
28 18 3333 26 3333
29 17 32222 26 22223
30 17 ooooo 26 ooooo
31 19 33 27 33
"""), 'E': R("""
28 28 333
29 28 222
30 28 ooo
31 29 33
""")}, 'silas': {'S': R("""
27 17 33333 26 33333
28 18 2222 26 2222
29 17 ooooo 26 ooooo
30 19 33 27 33
"""), 'E': R("""
27 27 333
28 27 222
29 27 ooo
30 28 33
""")}}


def about(part, pivot=48, keep='BCDEF'):
    """a head typed facing E, facing W: the px mirrored (x' = pivot - x), but a stretch of hair keeps its order, so the light still falls from the left"""
    x0, y0, rows = part
    out = []
    for r in rows:
        r = (('.' * x0 + r).ljust(49, '.')[:49])[::-1]
        r = (r + '.' * 49)[48 - pivot:][:48]
        out.append(re.sub('[%s]+' % keep, lambda m: m.group()[::-1], r))
    return 0, y0, out


for _who in ('hale', 'hollis', 'silas'):
    BLINK[_who]['W'] = about(BLINK[_who]['E'])
HALE_HAT_W = turn(HALE_HAT, 48)


def shift(part, dx):
    """a part moved sideways: the spade is one drawing, planted where his hand is"""
    x, y, rows = part
    return 0, y, [('.' * 48 + r + '.' * 48)[48 - dx:96 - dx] for r in rows]


def up_down(part, dy):
    return part[0], part[1] + dy, part[2]


def lower(part, dy):
    """the spade with its grip dy px lower, the blade where it was: side on the grip stands under his chin, not in it"""
    x, y, rows = part
    return x, y + dy, rows[:3] + rows[3 + dy:]


def men():
    """who -> facing -> his parts in drawing order. A name that begins with ARM (and the book in the hand) moves with a breath"""
    g = globals()

    def of(who, f, *names):
        out = []
        for n in names:
            back = n.startswith('<')                              # '<': the front view's part, turned for the view from behind
            n = n.lstrip('<')
            p = (not back and g.get('%s_%s_%s' % (who, n, f))) or (f == 'W' and n == 'HEAD' and about(g['%s_HEAD_E' % who])) or (f == 'W' and '%s_%s_E' % (who, n) in g and turn(g['%s_%s_E' % (who, n)], 48)) or g.get('%s_%s' % (who, n)) or g['%s_%s_S' % (who, n)]
            out.append((n, ink(turn(p, 47) if back else p, face=n == 'HEAD' and f != 'N')))
        return out
    m = {'man': {'S': of('MAN', 'S', 'BODY', 'ARM_HANG', 'ARM_POCKET', 'COLLAR', 'HEAD'),
                 'E': of('MAN', 'E', 'BODY', 'ARMS', 'COLLAR', 'HEAD'),
                 'N': of('MAN', 'N', 'BODY', '<ARM_HANG', '<ARM_POCKET', 'HEAD', 'COLLAR'),
                 'W': of('MAN', 'W', 'BODY', 'ARMS', 'COLLAR', 'HEAD')},
         'hale': {'S': of('HALE', 'S', 'BODY', 'ARM_HANG', 'ARM_BOOK', 'BOOK', 'HEAD', 'HAT'),
                  'E': of('HALE', 'E', 'BODY', 'BOOK', 'ARM', 'HEAD', 'HAT'),
                  'N': of('HALE', 'N', 'ARM_BOOK', 'BODY', '<ARM_HANG', 'HEAD', 'HAT'),
                  'W': of('HALE', 'W', 'BODY', 'BOOK', 'ARM', 'HEAD', 'HAT')},
         'hollis': {'S': of('HOLLIS', 'S', 'BODY', 'ARM_HIP', 'TOOL', 'ARM_HANG', 'HEAD', 'HAT'),
                    'E': of('HOLLIS', 'E', 'TOOL', 'ARM_FAR', 'BODY', 'ARMS', 'HEAD', 'HAT'),
                    'N': of('HOLLIS', 'N', 'BODY', 'ARM_HIP', '<TOOL', '<ARM_HANG', 'HEAD', 'HAT'),
                    'W': of('HOLLIS', 'W', 'BODY', 'TOOL', 'ARMS', 'HEAD', 'HAT')},
         'silas': {'S': of('SILAS', 'S', 'BODY', 'TAIL', 'TOOL', 'ARM_HANG', 'ARM_SPADE', 'HEAD', 'HAT'),
                   'E': of('SILAS', 'E', 'TOOL', 'ARM_FAR', 'BODY', 'TAIL', 'ARM', 'HEAD', 'HAT'),
                   'N': of('SILAS', 'N', '<TOOL', 'ARM_SPADE', 'BODY', '<ARM_HANG', 'HEAD', 'HAT'),
                   'W': of('SILAS', 'W', 'BODY', 'TOOL', 'TAIL', 'ARM', 'HEAD', 'HAT')}}
    for f, dx in (('E', -1), ('W', -31)):
        m['silas'][f] = [(n, lower(shift(p, dx), 4) if n == 'TOOL' else p) for n, p in m['silas'][f]]
    for f, dx, dy in (('E', -1, 0), ('W', -18, 0)):                       # and the spanner hangs from his fist
        m['hollis'][f] = [(n, up_down(shift(p, dx), dy) if n == 'TOOL' else p) for n, p in m['hollis'][f]]
    for who in m:
        for f in m[who]:
            done = []
            for n, p in m[who][f]:
                done.append((n, seam(p, [q for _, q in done]) if n[:3] in ('ARM', 'BOO', 'TAI') else p))
            m[who][f] = done
    return m
SILAS_ARM_SPADE_N = R("""
40 14 ooo
41 5 ooooo 11 oqqnnm
42 5 o433oqqnnnom
43 4 o4332oqnnoo
44 4 o3321ommo
45 5 ooooooo
""")
HOLLIS_ARM_HANG = R("""
38 34 oooo
39 33 nnnmoo
40 33 nnnnmmo
41 33 onnnnmmo
42 34 onnnmmo
43 34 onnnnmmo
44-45 35 onnnmmo
46 35 ollllllo
47-48 36 o4332o
49 36 o44332o
50 36 o43322o
51 36 oo3221o
52 38 oooo
""")
HOLLIS_RAG_S = R("""
47 30 oooo
48 30 otso
49 29 ottsro
50 29 ottsrso
51 28 outtsrso
52 28 outtrsso
53 28 outtsrsso
54 28 outtsrsso
55 28 otttsrso
56 28 oottsoo
57 30 ooo
""")
HOLLIS_RAG_W = R("""
46 29 oooo
47 29 otso
48 28 ottsro
49 28 ottsrso
50 28 outtsrso
51 27 outttrsso
52 27 outttsrso
53 27 outttsrso
54 28 otttssro
55 30 ottsro
56 31 oooo
""")
SILAS_TAIL_W = R("""
40 16 ottsso
41 17 ottso
42 16 ottsro
43 16 osrrro
44 17 ottso
45 16 ososo
46 17 o.o
""")


def without_spanner():
    """Hollis with his hands empty: in mourning, and wherever a scene puts something in them"""
    return {f: [(n, p) for n, p in L if n not in ('TOOL', 'ARM_FAR')] for f, L in men()['hollis'].items()}


def without_book():
    """Hale with his Bible at the lectern: both arms hang"""
    hang = {'S': ink(turn(HALE_ARM_HANG, 47)), 'N': ink(HALE_ARM_HANG), 'W': ink(turn(HALE_ARM_E))}
    out = {}
    for f, have in men()['hale'].items():
        out[f] = [(n, p) for n, p in have if n not in ('BOOK', 'ARM_BOOK', 'ARM' * (f == 'W'))]
        if f in hang:
            i = [n for n, _ in out[f]].index('HEAD')
            out[f].insert(i, ('ARM' if f == 'W' else 'ARM_BOOK', seam(hang[f], [q for _, q in out[f][:i]])))
    return out


def without_spade():
    """Silas as the scenes use him: the spade left at home, both arms hanging"""
    hang = {'S': ink(turn(SILAS_ARM_HANG, 47)), 'N': ink(SILAS_ARM_HANG), 'W': ink(turn(SILAS_ARM_E))}
    out = {}
    for f, have in men()['silas'].items():
        out[f] = []
        for n, p in have:
            if n in ('TOOL', 'ARM_FAR'):
                continue
            if n == 'ARM_SPADE' or (n == 'ARM' and f == 'W'):
                p = hang[f]
                p = seam(p, [q for _, q in out[f]]) if f != 'N' else p
            out[f].append((n, p))
    return out
HOLLIS_LAP_S = R("""
50 13 oNNMMMHHHHHHHHMMMHHHGo
51 12 oNNNNMMMHHHHHHMMMMMHHHGo
52 12 oNNNNNMMMHHoHMMNNMMMHHGo
53 12 oNNNNNMMMHGoHMNNMMMMHHGo
54 12 oNNNMMMMMHGoMMMMMHHHHGGo
55 12 oHHHHHHHHGGoHHHHHHHHGGGo
56 13 oNMMMMHGo 22 oooo 26 oMMMMHHGo
57 13 oHHHHHHGo 26 oHHHHHGGo
58 12 oZYYYYXXXo 26 oYYYYXXXWo
59 11 oZYYYYYXXXo 26 oYYYYXXXXWo
60 10 oZZYYYYYXXXo 26 oYYYYXXXXXWo
61 10 oooooooooooo 26 oooooooooooo
""")
HOLLIS_LAP_N = R("""
50 13 oNNMMMMMMMMMMMMHHHHHGo
51 12 oNNNMMMMMMMHMMMMMHHHHHGo
52 12 oNNMMMMMMMMHMMMMMMHHHHGo
53 12 oNMMMMMMMMHGMMMMMHHHHHGo
54 12 ooHHHHHHHHGGGHHHHHHHHGoo
55 13 oooooooooooooooooooooo
56 15 oMMMHGo 27 oMMHHGo
57 15 oHHHHGo 27 oHHHGGo
58 14 oYYYYXXo 27 oYYXXXWo
59 14 oYYYXXXo 27 oYYXXXWo
60 14 oYYYXXXo 27 oYXXXXWo
61 14 oooooooo 27 oooooooo
""")
HOLLIS_LAP_E = R("""
51 16 oNNNMMMMMMMMMMMMHHHGoo
52 16 oNNMMMMMMMMMMMMMMHHHHGo
53 16 oNMMMMMMMMMMMMMMHHHHHGo
54 16 oHHHHHHHHHHHMMMMMHHHHGo
55 16 ooooooooooooNMMMMHHHHGo
56 27 ooNMMMHHHGo
57 28 oHHHHHHGGo
58 28 oZYYYYXXXoo
59 28 oZYYYYXXXXXoo
60 28 oZZYYYYXXXXXWo
61 28 oooooooooooooo
""")
HOLLIS_SIT_ARM = R("""
41 11 oooo
42 10 oqqnm
43 9 oqqnnm
44 8 oqqnno
45 7 oqqnnoo
46 6 oqqnmo
47-48 5 oqqnnmo
49 6 oqqnnnoo
50 7 ooqqnnmo
51 8 oooqqnno
52 10 oo4432o
53 11 o3321o
54 12 oooo
""")
HOLLIS_SIT_ARM_E = R("""
40 17 oooo
41 16 ooqqnmo
42 15 oqqqqnmo
43 15 oqqqnnmo
44 14 oqqqnnmo
45-46 14 oqqnnnmo
47 14 ooqqnnnmooo
48 15 oqqqqqnnnnmoo
49 16 oooqqqqnnnnnmoo
50 18 ooooooqnnnm4433o
51 23 oooooo43321o
52 28 oooooo
""")
SILAS_LAP_S = R("""
52 15 oNNMMMMHooMMMMHHGo
53 14 oNNNMMMHGooMMMMHHHGo
54 14 oNNMMMHHGooMMMHHHGGo
55 14 oHHHHHHGoooHHHHHHGGo
56 15 oNMMHo 21 ooooooo 28 oMMHGo
57 15 oNHHGo 28 oMHGGo
58 14 oZYYXXo 28 oYXXWo
59 13 oxZYYXXo 28 oYYXWvo
60 12 oxyyxYXxo 28 oxxYxvvo
61 12 ooooooooo 28 oooooooo
""")
SILAS_LAP_N = R("""
51 15 oNNMMMMMMMMMHHHHGo
52 15 oNMMMMMMHMMMMHHHGo
53 15 oHHHHHHHGHHHHHHGGo
54 15 oooooooooooooooooo
55-57 17 oMMHo 27 oMHGo
58-59 16 oYYXXo 27 oYXXWo
60 15 oxxyxxo 27 oxxxvvo
61 15 ooooooo 27 ooooooo
""")
SILAS_LAP_E = R("""
52 16 oNNNMMMMMMMMMMHHGo
53 16 oNNMMMMMMMMMMMHHHGo
54 16 oHHHHHHHHHHMMMMHHGo
55 16 ooooooooooooNMMHHGo
56 27 ooNMMHGo
57 28 oHHHGoo
58 28 oZYYXXo
59 28 oxYYXXXoo
60 27 oyxxYXXXXvo
61 27 ooooooooooo
""")
SILAS_SIT_ARM = R("""
44 14 ooo
45 13 oqqn
46 13 oqnn
47 12 oqnno
48-49 11 oqnno
50 11 oqnnnoo
51 11 ooqnnnnoo
52 13 oooqnnno
53 15 oooooo
""")
SILAS_SIT_HANDS = R("""
51 20 oooooooo
52 20 o443332o
53 20 o433321o
54 20 oo3221oo
55 21 oooooo
""")
SILAS_SIT_ARM_E = R("""
43 15 oooo
44 14 ooqnnmo
45-46 14 oqqnnmo
47 14 oqqnnnmo
48 15 oqqnnnnmo
49 16 ooqqqnnnnmoo
50 17 oooqqqnnnnno44o
51 19 ooooooooo4332o
52 27 oo321o
53 28 oooo
""")


def turn_arm(part, pivot=48):
    """an arm with its hand turned to the other side: the light stays on the left inside each stretch of sleeve, cuff and skin (turn would leave the
    hand's light at the elbow where the forearm lies in one row with it)"""
    kind = lambda c: None if c in 'ol' else SLOT.get(c, c)
    out = []
    for r in shift((0, part[1], [('.' * part[0] + r).ljust(48, '.') for r in part[2]]), 0)[2]:
        r = r.ljust(49, '.')[:49]
        r = ''.join(r[pivot - x] if 0 <= pivot - x < 49 else '.' for x in range(48))
        x, new = 0, ''
        while x < len(r):
            e = x + 1
            while r[x] != '.' and kind(r[x]) and e < len(r) and r[e] != '.' and kind(r[e]) == kind(r[x]):
                e += 1
            new, x = new + r[x:e][::-1], e
        out.append(new)
    return 0, part[1], out


def sitting():
    """the first three men on a chair: who -> facing -> parts. His own head, hat and coat, 3 px lower; his lap, legs and arms typed for the chair.
    Hollis square, a hand on each knee; Silas bent over, his forearms on his thighs; Hale upright, both hands on the book in his lap"""
    down = lambda p, dx=0, dy=3: (p[0], p[1] + dy, shift(p, dx)[2])
    upto = lambda p, y: (p[0], p[1], p[2][:y - p[1] + 1])
    out = {}
    for who, rest, last in (('hollis', men()['hollis'], 47), ('silas', without_spade(), 49), ('hale', men()['hale'], 47)):
        W, out[who] = who.upper(), {}
        g = globals()
        for f in 'SENW':
            d = dict(rest[f])
            lean = {'E': 2, 'W': -2}.get(f, 0) if who == 'silas' else 0
            low = {'silas': 1, 'hollis': -1, 'hale': 0}[who]
            t = (lambda p: ink(turn(p))) if f == 'W' else ink
            side = f in 'EW'
            lap = t(g['%s_LAP_%s' % (W, 'E' if side else f)])
            body = ('BODY', down(upto(d['BODY'], last)))
            heads = [(n, down(d[n], lean, 3 + low)) for n in ('HEAD', 'HAT')]
            if side:
                x, y, rows = g['%s_LAP_E' % W]                    # the far foot, drawn back under the chair, a step darker
                far = shift((x, 56, [r.translate(str.maketrans('NMHZYXxy', 'MHGYXWvx')) for r in rows[56 - y:]]), -7)
                L = [('FAR', t(far)), body, ('LAP', lap)] + ([('TAIL', down(d['TAIL']))] if 'TAIL' in d else []) + [('ARM', ink(turn_arm(g[W + '_SIT_ARM_E']) if f == 'W' else g[W + '_SIT_ARM_E']))]
            else:
                pair = [('ARM', ink(g[W + '_SIT_ARM'])), ('ARM', ink(turn_arm(g[W + '_SIT_ARM'], 48 if who == 'hollis' else 47)))]
                if f == 'N':
                    L = pair + [body, ('LAP', lap)]
                else:
                    L = [body, ('LAP', lap)] + ([('TAIL', down(d['TAIL']))] if 'TAIL' in d else []) + pair
                    L += [('ARM', ink(SILAS_SIT_HANDS))] if who == 'silas' else []
            if who == 'hale' and f != 'N':                        # the book stands on his lap, under his hands
                at = [n for n, _ in L].index('LAP') + 1
                L[at:at] = [('BOOK', t(g['HALE_SIT_BOOK_%s' % ('E' if side else f)]))]
            done = []
            for n, q in L + heads:
                done.append((n, seam(q, [r for _, r in done]) if n in ('ARM', 'TAIL') and f != 'N' or n == 'LAP' and side else q))
            out[who][f] = done
    return out
HOLLIS_TOOL_S = R("""
50 38 o98o
51-54 38 o98o
55 37 o9988o
56 36 o999888o
57 36 o99oo88o
58 36 o9o 41 o8o
59 36 ooo 41 ooo
""")
HOLLIS_ARM_FAR_E = R("""
44 34 ooo
45 34 nmoo
46 34 onmmo
47 35 onmmo
48 35 oommmo
49 36 o3322o
50 36 o3221o
51 37 oooo
""")
HOLLIS_ARM_HIP_N = R("""
38 33 ooo
39 33 mmmoo
40 33 nnmmmo
41 33 onnnmmo
42 34 onnnmmo
43 35 onnnmmo
44 36 onnnmmo
45 37 onnnmmo
46 33 oooonnnnmmo
47 33 onnnnnnmmlo
48 31 o43nnnmmmloo
49 31 o433lllooo
50 31 oo32oooo
51 32 ooo
""")
HALE_ARM_BOOK_N = R("""
37 14 ooonn
38-40 13 oqqnnn
41 12 oqqnnnn
42 11 oqqnnnnn
43 10 oqqnnnnnn
44 9 oqqnnnnnnn
45 9 oqnnnnnnnn
46 9 oqnnnnnnnm
47 10 oonnnnnmm
48 12 ooonnmm
49 15 oooo
""")
HALE_LAP_S = R("""
50 15 oqqnnnnnllnnnnmmmo
51 14 oqqnnnnnnllnnnnnmmmo
52 14 oqnnnnnnnoonnnnnmmmo
53 14 oqnnnnnnmoonnnnnmmlo
54 14 oqnnnnnmmoonnnnmmllo
55 14 oooooooooooooooooooo
56 15 oNMMHGo 22 oooo 26 oMMHHGo
57 16 oMMHHo 26 oMHGGo
58 16 oMMHHo 26 oHHGGo
59 15 oZYYXXo 26 oYXXWWo
60 14 oZYYYXXo 26 oYYXXXWo
61 14 oooooooo 26 oooooooo
""")
HALE_LAP_N = R("""
50 16 oqqnnnnnlnnnmmmo
51 15 oqqnnnnnnlnnnnmmmo
52 15 oqnnnnnnnlnnnnmmlo
53 15 oqnnnnnnmlnnnmmllo
54 15 oooooooooooooooooo
55-58 17 oMMHo 26 oHGGo
59 16 oZYYXo 26 oYXXWo
60 15 oZYYXXo 26 oYXXXWo
61 15 ooooooo 26 ooooooo
""")
HALE_LAP_E = R("""
50 16 oooooo
51 16 oqqnnnnnnnnnnnnmmoo
52-53 16 oqnnnnnnnnnnnnnnmmlo
54 16 olllllllllllnnnnmmlo
55 16 oooooooooooooooooooo
56 27 oNMMHHGo
57-58 28 oMMHHGo
59 28 oZYYYXoo
60 28 oZYYYXXXoo
61 28 oooooooooo
""")
HALE_SIT_BOOK_S = R("""
43 19 oooooooooo
44 19 o999999sso
45-46 19 o98tt88sso
47-48 19 o9tttt8sso
49-50 19 o98tt88sso
51 19 o998888sso
52 19 oooooooooo
""")
HALE_SIT_BOOK_E = R("""
42 28 oooooooooo
43 28 o999999sso
44 28 o98tt88sso
45-46 28 o9tttt8sso
47-48 28 o98tt88sso
49 28 o998888sso
50 28 oooooooooo
""")
HALE_SIT_ARM = R("""
41 13 ooo
42 12 oqqn
43 11 oqqno
44 10 oqqnno
45 10 oqnnmo
46-47 10 oqqnnmo
48 10 oqqnnnoo
49 11 oqqnnnst443o
50 11 ooqnnnst4332o
51 13 ooonst3322o
52 16 ooo3221o
53 19 oooo
""")
HALE_SIT_ARM_E = R("""
41 18 oooo
42 17 oqqnmo
43 16 oqqnnmo
44-45 15 oqqnnnmo
46 15 oqnnnnmo
47 15 oqnnnnnmoo
48 16 oqnnnnnnnnmooo
49 16 ooqqnnnnnnnst443o
50 18 oooqnnnnnst4332o
51 21 oooooooo3322o
52 28 oooooo
""")
