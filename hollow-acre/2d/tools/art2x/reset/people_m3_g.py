"""people_m3_g.py: ROUND 3 of the four men (people_m.py composes, checks and sheets them): THE MAN, HALE, HOLLIS, SILAS at rest, S E N W.

Typed by hand in rows of runs (people_m_g.R): a line is a frame row, then pairs of (frame column, run of letters). Each man is
layers: BODY, TOOL, ARMS (apart, so a breath or a step moves them alone), COLLAR, HEAD, HAT.

THE LINE (LESSONS, P3 people r3): where the outline goes is typed, as `o`; its colour is the fill's it bounds, given here by ink():
the fill's deep step on the left and on top, its darkest on the right and underneath, the dark brown only under the soles. A shine
that meets the upper left edge is typed right to the edge, no line. The line's letters: skin a A, hair h V, beard e f, shirt d c,
trousers z @, boots ( ), coat < >, collar [ ], hat { }, accent / =, tool + -.
Bodies: weight on one leg and the other foot turned out, air between arm and side, a bent elbow, a shoulder down."""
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
15 20 oooooooo
16 18 ooDDEEEEDDoo
17 17 oDDEEEEDDCDDDoo
18 16 oDDEEEEDDCCDEEDCo
19 15 oDDEEEDDDCCDEEDDCBo
20 15 DDDEEDDDCCBDEDDDCCBo
21 14 oDDDDDDCCBBDDDDDCCBBo
22 14 oCDDCCBB333BDDCCBBCBo
23 14 oCCBBB3333333BBBB3CBo
24 14 oCB333333333333333CBo
25 14 oCB3BBBBB333BBBBB2CBo
26 13 o1B33333333333333332B2o
27 12 o32B33222233333222232B22o
28 12 o32B32oooo33333oooo22B21o
29 12 o32532wgiw34333wjiw22B21o
30 12 o32532wiiw24332wiiw25521o
31 13 o155322223432222222551o
32 14 o5553333332223333355o
33 14 o5553366666555533555o
34 15 o566655%%%%5566555o
35 15 o56665555555566555o
36 16 oo5666666666555oo
37 18 ooooooooooooo
""")
MAN_HEAD_N = R("""
15 20 oooooooo
16 18 ooDDEEEEDDoo
17 17 oDDEEEEDDDCDoo
18 16 oDEEEEDDDCCDEEDCo
19 15 oDEEEEDDDCCDEEEDDCo
20 14 oDEEEDDDDCCDEEEDDDCBo
21 14 DDEEDDDDCCBDDEEDDDCBo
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
32 14 o5533BB3BBB222BB2215o
33 15 o53333332222222155o
34 15 oo33322222222111ooo
""")
MAN_HEAD_E = R("""
16 20 oooooooo
17 18 ooDEEEEDDDDoo
18 17 oDDEEEEDDDCCDDo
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
35 20 o5566666655555o
36 21 oo5566665555o
37 23 oooooooooo
""")
MAN_HEAD_W = R("""
16 21 oooooooo
17 18 ooDEEEEDDDDoo
18 17 oDDEEEDDDDCCDDo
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
35 14 o5555566666655o
36 15 o5555666655oo
37 16 oooooooooo
""")
MAN_COLLAR_S = R("""
36 16 ruu 30 tso
37 15 ouutt 28 ttsso
38 15 outtttTTTTTRRttssso
39 15 rutttttTTTTRtttssso
40 15 rsttttttTTRttttssso
41 16 rrsttttttTttttssso
42 17 rrsssttttttssssoo
43 19 orrssssssssoo
44 21 ooooooooo
""")
MAN_COLLAR_N = R("""
35 17 oruuttttttttoo
36 16 ouuttttttttttssoo
37 15 ouutttttttttttttsso
38 15 outtttttttttttttsso
39 15 rsttttttttttttsssso
40 16 rrssttttttttssssoo
41 18 orrsssssssssoo
42 20 oooooooooo
""")
MAN_COLLAR_E = R("""
33 17 oor
34 16 ouuto
35 15 ouutttto
36 15 outtttttt
37 15 osttttttttttttto
38 16 osstttttttttttto
39 17 orssstttttttsso
40 19 rrrsssttttso
41 22 oooosssso
42 26 oooo
""")
MAN_COLLAR_W = R("""
33 29 ooo
34 28 ottso
35 27 ttttsso
36 25 ttttttsso
37 18 ruutttttttttttso
38 17 ouuttttttttttsso
39 17 ouutttttttsssoo
40 18 outttttsssoo
41 18 ottttsooo
42 19 oooo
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
44-46 8 oqnnmo
47 8 ollllo
48 8 ottsro
49-50 8 o4332o
51 8 o321o
52 9 ooo
""")
MAN_ARM_POCKET = R("""
39 33 ooo
40 33 nnmoo
41 33 nnnmmo
42 32 oonnmmo
43 34 onnmmo
44-45 35 onnmmo
46 34 onnnmlo
47 32 oonnnmlo
48 31 onnnmmlo
49 29 o3snnmooo
50 29 oloooo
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
44 16 oqnnnmo
45 15 oqnnnmo
46 14 oqnnnmo
47 14 oqnnnnmo
48 14 olqnnnnnmo
49 15 oolqnnnns3o
50 17 oooollsooo
""")
MAN_ARMS_W = R("""
41 23 oqnnmmo
42 24 oqnnmmo
43 25 oqnnmmo
44 26 oqnnmmo
45 27 oqnnmmo
46 28 oqnnmmo
47 27 oqnnnmmo
48 25 oqnnnnmmlo
49 23 oqnnnnmmloo
50 21 o3snnmmlooo
51 21 o3ollooo
52 21 ooo
""")
HALE_HAT = R("""
9 18 oooooooooooo
10 16 ooPOOOOOOLLLLIoo
11 16 oPSPOOOOOOLLLLIo
12-13 17 oPSPOOOOOLLLIo      | the crown waisted a px: a stovepipe, not a bucket
14-16 17 oPPPOOOOOLLLIo
17 17 ovvyyyyyyyxxxo      | the band, a dull red
18 14 ooo 17 oyyyyyyxxxxxxo 31 ooo
19 12 ooPPPOOOOOOOOOOOOLLLLLoo
20 11 oPPOOOOOOOOOOOOOLLLLLLLIIo
21 12 oooooooooooooooooooooooo
""")
HALE_HEAD_S = R("""
22 14 oED22222222222222CBo      | the brim's shade
23 13 oEDC3333BB33BB3333CCBo      | the brows pinched up in the middle: uneasy
24 13 oEDC3BBB333333BBB3CCBo
25 13 oDCBKKKKKK33KKKKKKCBBo      | square dark rims
26 12 o32CBKwwijKKKKwwijKBB21o      | he looks past you, never at you; the hair stops at his ears
27 12 o332BK2wiiK33K2wiiKB221o
28 12 o3233K2222K34K2222K3221o
29 13 oo33KKKKKK34KKKKKK32oo
30 15 o3333333342233322o
31 15 o3333333223333322o
32 15 o333333pppp333322o
33 15 o3333333223333322o
34 15 oo33333333333322oo      | a wide square jaw
35 16 oooooooooooooooo
""")
HALE_HEAD_N = R("""
22 14 oDDEEDDDDCDEEEDDDCBo
23 13 oDDEEEDDDCCDEEEDDDCCBo
24 13 DDDEEDDDCCBDDEEDDDDCBo
25 13 DDDDDDDCCBCDDDEDDDDCBo
26 12 o3BDDDDDCCBCDDDDDDCCBB2o
27 12 o32BCDDCCBBCCDDDDCCCB21o
28 12 oo2BCCCCBBCDCCCCDCCCB1oo
29 14 oBCCCBB2BCCCBBCCCCBo
30 15 oBBCB2222BCBB22CBo
31 16 o22222222222211o
32-33 17 o222222222211o
34 17 o122222222111o
35 17 o111111111111o
""")
HALE_HEAD_E = R("""
22 15 oEDDCDDDCC2222222o
23 15 oEDCDDDDCC3333BB3o      | the brow climbs toward the nose
24 15 oDDCDDCDC333BB333o
25 15 oDCDDDCDB33KKKKK34o      | a hooked nose, high at the bridge
26 15 oDCDB44KKKKKwwiK334o
27 15 oCCDB421333KKwiK3334o
28 16 oCCB321333KKKKK3334o
29 17 oBCB11333333333322o
30 18 oBB2333333333322o
31 19 o2233333333322o
32 19 o22233333333ppo
33 19 o1222333333333o
34 19 o1112223333333o
35 19 o1122oooooooooo
""")
HALE_BODY_S = R("""
36 17 oqtttttttttsmo      | a wide white collar, its tab below
37 15 ooqqltttttttslmmoo
38 15 oqqqnnnlttttlnnmmo
39 16 oqqnnnnsssslnmmo
40-41 17 oqqnnnnlnnnmmo
42 17 oqnnnnnlnnnmmo
43 17 oqnnnnqlnnnmmo
44-46 17 oqnnnnnlnnnmmo
47 17 oqnnnnqlnnnmmo
48 17 oqnnnnnlnnnmmo
49 17 olllllllllllmo
50 16 oqqnnnnlnnnnmmmo
51 16 oqqnnnloolnnmmmo      | a frock coat to mid thigh, open over his trousers
52 16 oqqnnloHHGolnmmo
53 15 oqqnnloMHHHGolnmmo
54 15 oooooooMHHHGoooooo
55 19 oMMMHooHHGGo
56 19 oMMHo 26 oHGGo
57-58 19 oMMHo 26 oHGGo
59 18 oZYYXo 26 oYXXWo
60 17 oZYYYXo 26 oYYXXXoo
61 17 ooooooo 26 oooooooo
""")
HALE_ARM_HANG = R("""
37 13 ooo
38 12 oqqn
39 11 oqqnn
40 11 oqnnmo
41 10 oqnnmo
42-46 10 oqnmo
47 10 ottso
48 10 o433o
49 10 o432o
50 10 o32o
51 11 oo
""")
HALE_ARM_BOOK = R("""
37 32 ooo
38 32 nmmo
39 32 nnmmo
40 32 onnmmo
41 33 onmmo
42 33 onnmmo
43 34 onmmo
44-45 34 onnmmo
46 33 onnnmmo
47 32 onnnmoo
48 30 ooooooo
""")
HALE_BOOK_S = R("""
40 22 oooooooooo
41 22 o9999998so
42 22 o988t888so
43 22 o98ttt88so
44-46 22 o988t888so
47 22 o9888888so
48 21 o4333sssso
49 21 o33322oonnnmmoo
50 22 ooo33tsllmoo
51 25 ooooooo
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
45-47 17 oqnnnnnmnnnmmo
48 17 ollllllllllllo
49 17 oqnnnnnlnnnmmo
50 16 oqqnnnnnlnnnmmmo
51 16 oqnnnnnnlnnnnmmo
52 16 oqnnmnnnlnnmnmmo
53 15 ommmmmmmmllmmmmllo
54 15 oooooooooooooooooo
55 17 oMMHo 24 oHHGGo
56-58 17 oMMHo 25 oHGGo
59 16 oZYYXo 25 oYXXWo
60 14 ooYYYXXo 25 oYXXXWo
61 14 oooooooo 25 ooooooo
""")
HALE_BODY_E = R("""
36 19 otttttso
37 17 ooqqltttsmoo
38-39 17 oqqnnnnnnmmmo
40-43 17 oqnnnnnnnmmlo
44 18 oqnnnnnnmmlo
45-47 18 oqnnnnnmmlo
48 18 olllllllllo
49 17 oqnnnnnnmmlo
50 17 oqnnnnnnnmmlo
51 16 oqnnnmnnnnmmlo
52 16 oqnnnmnnnnnmmlo
53 15 ommmmmmmmmmmlllo
54 15 oooooooooooooooo
55 18 oMMHo 25 oHGo
56-57 18 oMMHo 26 oHGo
58 17 oMMHo 27 oHGo
59 16 oZYYYXoo 27 oYXXooo
60 16 oZYYYYXXo 27 oYXXXXWo
61 16 ooooooooo 27 oooooooo
""")
HALE_ARM_E = R("""
38 20 oqqnmo
39-40 19 oqqnnmo
41-44 19 oqnnmo
45 19 oqnnnmo
46 20 oqnnnmo
47 21 oqnnnmo
48 22 ottsso
49 22 o433o
50 22 o4332o
51 23 o32o
52 23 ooo
""")
HALE_BOOK_E = R("""
41 24 ooooooooo
42 24 o9999998o
43 24 o988t888o
44 24 o98ttt88o
45-47 24 o988t888o
48 23 o43332ssso
49 23 o33322oooo
50 24 ooooo
""")
HALE_BOOK_W = R("""
40 16 ooooooooo
41 16 o9999998o
42 16 o988t888o
43 16 o98ttt88o
44-46 16 o988t888o
47 16 o9888888o
48 16 ossssssso
49 16 ooooooooo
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
13 19 oooooooooo
14 17 ooPPPOOOOOOLoo
15 16 oPSPPOOOOOOOLLIo
16 15 oPPSPPOOIOOOOOLLIo
17 14 oPPPPPOOOIOOOOOLLLIo
18 14 oPPPPOOOOIOOOOOOLLIo
19 14 oPPPOIIIIIIIIIIIILIo      | the crown's front seam, over the peak
20 13 ooIIISSPPPPPPPOOOOIIoo      | the peak: lit on top, drooping at the sides, dark underneath
21 13 oIPSSPPPPPPOOOOOOOLLIo
22 12 oIPPPPOOOOOOOOOLLLLLLIIo
23 12 ooooIIIIIIIIIIIIIIIIoooo
""")
HOLLIS_HAT_E = R("""
13 19 ooooooooo
14 17 ooPPPOOOOOoo
15 16 oPSPPOOOOOOLLo
16 15 oPPPPOOOOOIOOLLo
17 15 oPPPOOOOOOOIOOLIo
18 15 oPPPOOOOOOOOIOLLIo
19 15 oPPOOOOOOOOOILLLIooo
20 15 oPPOOOOOOOOOLLLIOOLLooo
21 15 oIIIIIIIIIIIIIIILLLLLLIoo
22 15 ooooooooooooooooIIIIIIIoo
23 30 oooooooo
""")
HOLLIS_HAT_W = R("""
13 21 ooooooooo
14 20 ooPPPOOOLLoo
15 19 oPSPPOOOOOLLLo
16 18 oPPPOIOOOOOOLLLo
17 17 oPPPOIOOOOOOOLLIo
18 16 oPPPOIOOOOOOOOLLIo
19 14 oooPPPIOOOOOOOOLLLIo
20 11 oooPPOOPPPOOOOOOOLLLIIo
21 10 ooOOLLLLIIIIIIIIIIIIIIIo
22 9 oLLLIIIIIooooooooooooooo
23 10 oooooooo
""")
HOLLIS_HAT_N = R("""
13 19 oooooooooo
14 17 ooPPPOOOOOOLoo
15 16 oPSPPOOIOOOLLLIo
16 15 oPPSPPOOIOOOOLLLIo
17 14 oPPPPPOOOIOOOOLLLLIo
18 14 oPPPPOOOOIOOOOOLLLIo
19 14 oPPPPOoooooooOLLLIIo
20 14 oPPPOoCDDCBCCoOLLIIo
21 14 oPPPOoCDCCBCCoOLLIIo
22 14 oPPPLLLLLLLLLLLLLIIo
23 14 oooooooooooooooooooo
""")
HOLLIS_HEAD_S = R("""
23 13 oC 33 Bo
24 13 oCB2222222222222222CBo
25 13 oCB33BBBB3333BBBB33CBo      | the brows up and arched, their outer ends lower: kind
26 13 oCB3BB3333333333BB3CBo
27 12 o2CB3333gi3333gi3333BC2o
28 12 o2CB3333ji3333ji3333BC1o
29 12 o22C3777334443337773C21o
30 13 oCB3777331221337773CBo
31 13 oCB5333333223333335CBo
32 14 oB5536666666666355Bo
33 14 o555666665566666555o
34 14 o5566555%%%%5556655o
35 14 o556665555555566655o
36 15 o5566666666666555o
37 16 oo556666666555oo
38 18 oooooooooooo
""")
HOLLIS_HEAD_W = R("""
23 17 o22222BCCCBCCCCBo
24 17 o2BBB3BCCCBCCCCBo
25 17 o3333B3BCCBBCCCBo
26 16 o3333333BCCCBBCCBo
27 15 o33gi3333B33CBCCBo
28 14 o443ji333335332BCBo
29 13 o44333337773552BCBo
30 13 oo2223337773555BBo
31 15 o2333333555555o
32 14 o56666665555565o
33 13 o56666665566665o
34 13 o5%%55555666655o
35 13 o56665566666655o
36 13 o5566666666655o
37 14 oo556666655oo
38 16 ooooooooo
""")
HOLLIS_BODY_S = R("""
37 15 o 32 o
38 14 oovvvyyyyyyyyyyyyxxooo
39 14 qqvvvyyyyyyyyyyxxxxnm
40 14 mqNvvvyyyyyyyyxxxHnmm
41 14 nqNMvvvyyyyyyxxxMHnmm
42 14 oqNNnqvvyyyyxxmmMHnmo
43 14 oqNNqqnnvyyxnnmmMHnmo
44 14 omJNNNNNNvxMMMMMMJHmo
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
58-59 11 oZYYYYYXXXo 25 oYYYYXXXWo
60 10 oZZYYYYYXXXo 25 oYYYYXXXXWo
61 10 oooooooooooo 25 ooooooooooo
""")
HOLLIS_ARM_HIP = R("""
38 12 ooo
39 10 ooqnm
40 9 oqqnnm
41 8 oqqnnmo
42 7 oqqnnoo
43-44 6 oqqnmo
45-46 5 oqqnnmo
47 6 oqqnmo
48 7 ooqnnnoo
49 8 ooqqqqnoo
50 10 oo4432o
51 11 o3321o
52 12 oooo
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
35 17 ovvy
36 16 ovvyyy
37 16 ovvyyyyyyyyy
38 15 ooovvyyyyyyyyyyyyxxo
39 15 oqqnnvvvyyyyyyyyyxxo
40 15 oqqnnnnvvvyyyyyyxxmo
41 16 oqqnnnnnnvvyyyxxMHo
42 16 oqqnnnnnNNvyxMMMHHo
43 17 oqnnnnnNNNMJMMMHGo
44 17 oqnnnnNNNMMMMMMMHGo
45 18 oqnnNNNMMMMMMMHHGo
46 18 oNNNNNMMMMMMMMHHGo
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
37 17 oooo
38 16 ooqqnmo
39 15 oqqqqnnmo
40 14 oqqqqnnmo
41 13 oqqqqnnmo
42 12 oqqqnnnmo
43 10 oqqqnnooo
44 9 oqqnnmo
45 9 oqqnmo
46 9 oqqnnmo
47 10 ooqqnnoo
48 12 ooqqnnnmo
49 14 ooqqqnoo
50 17 oo4432o
51 18 o3321o
52 19 oooo
""")
HOLLIS_ARMS_W = R("""
39 22 oqqqnmo
40 22 oqqqnnmo
41 23 oqqnnmo
42 23 oqqnnmo
43-44 23 oqqnnmo
45-46 22 oqqnnmo
47 21 oqqnnmo
48 20 omqnnmo
49 20 oqqnmo
50 19 o4332o
51 19 o4321o
52 20 oooo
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
15 22 oooooooooo
16 18 ooooPPPOOOOOLLoo
17 16 ooPPPPOOOOOOOLLLLoo
18 15 oPPPPOOOOOOOOOLLLLIoo
19 15 oPPPOOOOOOOOOLLLLLIPPoo
20 15 ooOOOOOOOLLLLLLIIIPPPPOo
21 16 ooIIIIIIIIIIIIoooOOLLLo
22 17 ooooooooooooooooooooo
""")
SILAS_HAT_W = R("""
15 17 oooooooooo
16 15 ooPPPPOOOOLLoooo
17 14 ooPPPPOOOOOOOLLLLoo
18 13 ooPPPPPOOOOOOOLLLLLIo
19 11 ooPPIPPPPOOOOOOOLLLLLIo
20 10 oPPPPOIIIOOOOOLLLLLLLIoo
21 10 oPPPOoooIIIIIIIIIIIIIoo
22 11 ooooooooooooooooooooo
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
22 13 oDDCB222222222222BCCBo
23 13 oDDCCCBBB222222222BCBo      | the hair falls across to one side: no horns
24 13 oDDCCBBCBB33333332BCBo
25 13 oDDCBBB333333BBBB2BCBo
26 13 oDCBBBBB3333332222BCBo
27 13 oDCB2oooo3333oooo2BCBo
28 13 oDCB2wjiw3343wjiw2BCBo
29 13 oCCB2jiij3443jiij2BCBo
30 13 oCCB32112334321123BCBo
31 13 oBCB23333334333332BCBo
32 14 oCB02333332133320BBo
33 14 ooo03300000003300ooo
34 16 o00000pppp00000o
35 17 o000002200000o
36 18 oo00000000oo
37 20 oooooooo
""")
SILAS_HEAD_N = R("""
22 13 oC 33 Bo
23 13 oCDDDCCCBCDDDDCCBCDDBo
24 13 oDDDDCCBBCDDEDCCBCDCBo
25 13 oDDEDCCBCDDEDCCBBCDCBo
26 13 oDDDCCBBCDDDDCCBCCDCBo
27 13 oCDDCCBCCDDDCCBBCCDCBo
28 13 oCCCCBBCCCDDCCBCCCCBBo
29 13 oBCCCBCCCCDCCBBCCCCBBo
30 13 oBCCBBCCCCCCCBCCCCCBBo
31 13 oBBCBBBCCCCCBBBCCCBBBo
32 14 oBCB22BCCCCB2BCCCB2o
33 14 ooB222BBCCB222BCB2oo
34 16 o22222BB2222221o
""")
SILAS_HEAD_E = R("""
23 16 oDDCCCBCCB2222222o
24 16 oDDDCCBCCCB222222o
25 16 oDDCCBBCDCB3BBBB2o
26 16 oDCCCBCDDCB333322o
27 16 oDCCBBCDCB3333ooo3o
28 16 oCCCBCCDCB3333jiw34o
29 16 oCCCBCCCB23333jiw34o
30 17 oCCBCCB03321123334o
31 17 oCBCCB000333333332o      | a long nose that droops
32 18 oBCCB00000003332o
33 19 oBo000000000000o
34 21 o000000000pp0o
35 21 o1100000000000o      | and a chin that stands out
36 21 o1122oooooooooo
""")
SILAS_HEAD_W = R("""
23 15 o2222222BCCCBCCCBo
24 15 o222222BDDCCBCCCBo
25 15 o2BBBB3BDDCBBCCCBo
26 15 o223333BDDCCBCCCBo
27 14 o3ooo3333BDCBBCCCBo
28 13 o43wij3333BDCCBCCCBo
29 13 o43wij33332BCCCBCCBo
30 13 o43332112330BCCBCCo
31 13 o233333333000BCCBCo
32 14 o23330000000BCCBo
33 14 o000000000000oBo
34 14 o0pp000000000o
35 13 o0000000000011o
36 13 oooooooooo2211o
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
42 14 oqn
43 13 oqnn
44 12 oqnno
45-46 11 oqnno
47 10 oqnno
48 10 oqnmo
49 10 olllo
50 9 o433o
51 9 o432o
52 10 o32o
53 10 ooo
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
44 15 oqnnnnnnnnmmmlo
45 15 oqnnnnnnnmmmlo
46 16 oqnnnnnnnmmlo
47 16 oqnnnnnnmmlo
48 16 oxyxxxxxxxvo
49 16 oooooooooooo
50-51 17 oNMHo 24 oHGo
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
40 15 oooo
41 14 oqqnnmo
42 14 oqqnnmo
43 13 oqqnnmo
44 13 oqnnnmo
45 14 oqnnnmo
46 15 oqnnnmo
47 17 oqnnmo
48 18 oqnnmo
49 19 olllo
50 19 o4332o
51 20 o332o
52 21 ooo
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
HALE_HEAD_W = R("""
22 16 o2222222CCDDDCDDBo
23 16 o3BB3333CCDDDDCDBo
24 16 o433BB33BCDCDDCDBo
25 15 o43KKKKK33BDCDDDCBo
26 14 o433KiwwKKKK42BDDCBo
27 13 o4333KiwKK333421BDCCo
28 13 o4333KKKKK333321BCCo
29 13 o223333333333321BCo
30 14 o2233333333332BBo
31 15 o2233333333322o
32 15 opp33333333322o
33 15 o3333333333221o
34 15 o3333333222111o
35 15 oooooooooo2211o
""")
HOLLIS_HEAD_N = R("""
24 13 oCDDDCCCBCDDDCCCBCDCBo
25 13 oDDDDCCBBCDDDCCBBCDCBo
26 13 oDDDCCCBCCDDCCCBCCCCBo
27 12 o3BDDCCBBCCDDCCBBCCCB22o
28 12 o32BCCCBCCCDCCCBCCCCB21o
29 12 o325BCCBCCCCBCCCBCCB521o
30 12 oo55BBCBBCCCBBCCBBCB55oo
31 13 o5552BB22BCB22BB22555o
32 13 o55512222222222221555o
33 14 o551122222222221155o
34 14 oo5112222222211115oo
35 15 oovvvyyyyyyyyyxxoo
36 14 ovvvyyyyyyyyyyyyxxxo
37 14 ovvyyyyyyyyyyyyyxxxo
38 14 oovvyyyyyyyyyyyyxxoo
39 16 oovvyyyyyyyyxxoo
40 18 oovvyyyyxxoo
41 20 oovyyxoo
42 22 oooo
""")
HOLLIS_HEAD_E = R("""
23 15 oDDCCCBCCCB22222o
24 15 oDDCCCBCCCB3BBB2o
25 15 oDCCCBBCCB3B3333o
26 15 oCCCBBCCCB3333333o
27 16 oCCCBC33B33333gi3o
28 16 oBCCB323533333ji34o
29 17 oBCB25537773333344o      | a short round nose
30 18 oBBB555377733322oo
31 19 o5555553333332o
32 19 o55655555666665o      | the beard stands out in front of him
33 20 o55666655666665o
34 20 o55666655555%%5o
35 20 o55666666556665o
36 21 o5566666666655o
37 22 oo556666655oo
38 24 ooooooooo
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
26 18 3333 26 3333
27 18 oooo 26 oooo
"""), 'E': R("""
26 27 333
27 27 ooo
"""), 'W': R("""
26 19 333
27 19 ooo
""")}, 'hollis': {'S': R("""
27 20 33 26 33
28 19 ooo 26 ooo
"""), 'E': R("""
27 30 33
28 29 ooo
"""), 'W': R("""
27 18 33
28 18 ooo
""")}, 'silas': {'S': R("""
27 18 3333 26 3333
28 18 2222 26 2222
29 18 oooo 26 oooo
"""), 'E': R("""
27 30 333
28 30 222
29 30 ooo
"""), 'W': R("""
27 16 333
28 16 222
29 16 ooo
""")}}


def shift(part, dx):
    """a part moved sideways: the spade is one drawing, planted where his hand is"""
    x, y, rows = part
    return 0, y, [('.' * 48 + r + '.' * 48)[48 - dx:96 - dx] for r in rows]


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
            p = (not back and g.get('%s_%s_%s' % (who, n, f))) or (f == 'W' and '%s_%s_E' % (who, n) in g and turn(g['%s_%s_E' % (who, n)], 48)) or g.get('%s_%s' % (who, n)) or g['%s_%s_S' % (who, n)]
            out.append((n, ink(turn(p, 47) if back else p, face=n == 'HEAD' and f != 'N')))
        return out
    m = {'man': {'S': of('MAN', 'S', 'BODY', 'ARM_HANG', 'ARM_POCKET', 'COLLAR', 'HEAD'),
                 'E': of('MAN', 'E', 'BODY', 'ARMS', 'COLLAR', 'HEAD'),
                 'N': of('MAN', 'N', 'BODY', '<ARM_HANG', '<ARM_POCKET', 'HEAD', 'COLLAR'),
                 'W': of('MAN', 'W', 'BODY', 'ARMS', 'COLLAR', 'HEAD')},
         'hale': {'S': of('HALE', 'S', 'BODY', 'ARM_HANG', 'ARM_BOOK', 'BOOK', 'HEAD', 'HAT'),
                  'E': of('HALE', 'E', 'BODY', 'BOOK', 'ARM', 'HEAD', 'HAT'),
                  'N': of('HALE', 'N', '<ARM_BOOK', 'BODY', '<ARM_HANG', 'HEAD', 'HAT'),
                  'W': of('HALE', 'W', 'BODY', 'BOOK', 'ARM', 'HEAD', 'HAT')},
         'hollis': {'S': of('HOLLIS', 'S', 'BODY', 'RAG', 'ARM_HIP', 'ARM_HANG', 'HEAD', 'HAT'),
                    'E': of('HOLLIS', 'E', 'BODY', 'ARMS', 'HEAD', 'HAT'),
                    'N': of('HOLLIS', 'N', 'BODY', '<RAG', '<ARM_HIP', '<ARM_HANG', 'HEAD', 'HAT'),
                    'W': of('HOLLIS', 'W', 'BODY', 'RAG', 'ARMS', 'HEAD', 'HAT')},
         'silas': {'S': of('SILAS', 'S', 'BODY', 'TAIL', 'TOOL', 'ARM_HANG', 'ARM_SPADE', 'HEAD', 'HAT'),
                   'E': of('SILAS', 'E', 'TOOL', 'ARM_FAR', 'BODY', 'TAIL', 'ARM', 'HEAD', 'HAT'),
                   'N': of('SILAS', 'N', '<TOOL', 'ARM_SPADE', 'BODY', '<ARM_HANG', 'HEAD', 'HAT'),
                   'W': of('SILAS', 'W', 'BODY', 'TOOL', 'TAIL', 'ARM', 'HEAD', 'HAT')}}
    for f, dx in (('E', -1), ('W', -31)):
        m['silas'][f] = [(n, lower(shift(p, dx), 4) if n == 'TOOL' else p) for n, p in m['silas'][f]]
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
38 34 ooo
39 33 nnmmo
40 33 nnnmmo
41 33 onnnmmo
42 34 oonnmmo
43 36 onnmmo
44-46 37 onnmmo
47 37 onmmmo
48 37 oqqnmo
49 37 o4332o
50 37 o4332o
51 37 o332o
52 38 ooo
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


def without_spade():
    """Silas as the scenes use him: the spade left at home, both arms hanging"""
    hang = {'S': ink(turn(SILAS_ARM_HANG, 47)), 'N': ink(SILAS_ARM_HANG), 'W': ink(SILAS_ARM_FREE_W)}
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


def sitting():
    """Hollis and Silas on a chair, for the wake: who -> facing -> parts. His own head, hat and coat, 3 px lower; his lap, legs and arms typed for
    the chair. Hollis square, a hand on each knee; Silas bent over, his forearms on his thighs"""
    down = lambda p, dx=0, dy=3: (p[0], p[1] + dy, shift(p, dx)[2])
    upto = lambda p, y: (p[0], p[1], p[2][:y - p[1] + 1])
    out = {}
    for who, rest, last in (('hollis', men()['hollis'], 47), ('silas', without_spade(), 49)):
        W, out[who] = who.upper(), {}
        g = globals()
        for f in 'SENW':
            d = dict(rest[f])
            lean = {'E': 2, 'W': -2}.get(f, 0) if who == 'silas' else 0
            low = 1 if who == 'silas' else 0
            t = (lambda p: ink(turn(p))) if f == 'W' else ink
            side = f in 'EW'
            lap = t(g['%s_LAP_%s' % (W, 'E' if side else f)])
            body = ('BODY', down(upto(d['BODY'], last)))
            heads = [(n, down(d[n], lean, 3 + low)) for n in ('HEAD', 'HAT')]
            if side:
                x, y, rows = g['%s_LAP_E' % W]                    # the far foot, drawn back under the chair, a step darker
                far = shift((x, 56, [r.translate(str.maketrans('NMHZYXxy', 'MHGYXWvx')) for r in rows[56 - y:]]), -7)
                L = [('FAR', t(far)), body, ('LAP', lap)] + ([('TAIL', down(d['TAIL']))] if 'TAIL' in d else []) + [('ARM', t(g[W + '_SIT_ARM_E']))]
            else:
                pair = [('ARM', ink(g[W + '_SIT_ARM'])), ('ARM', ink(turn(g[W + '_SIT_ARM'], 48 if who == 'hollis' else 47)))]
                if f == 'N':
                    L = pair + [body, ('LAP', lap)]
                else:
                    L = [body, ('LAP', lap)] + ([('TAIL', down(d['TAIL']))] if 'TAIL' in d else []) + pair
                    L += [('ARM', ink(SILAS_SIT_HANDS))] if who == 'silas' else []
            done = []
            for n, q in L + heads:
                done.append((n, seam(q, [r for _, r in done]) if n in ('ARM', 'TAIL') and f != 'N' or n == 'LAP' and side else q))
            out[who][f] = done
    return out
