"""people_m_g.py: the townsmen's grids (people_m.py composes, checks and sheets them): HALE, HOLLIS, SILAS at rest, S E N W.

Every pixel is typed by hand, in rows of runs: a line is a frame row, then pairs of (frame column, run of letters):
    47 16 oollll33221lllloo          row 47: that run from column 16
Margin notes after '|'. Letters are slots of named ramps (people_m.SLOTS). Each man is layers: BODY, TOOL (what he carries: a
scene can leave it out), ARMS (apart, so a breath or a gesture moves them alone), HEAD, HAT. Facing W is drawn for W: the
light is top left in every facing, and on that side the outline is the material's own deep step (I, B, 1, l, G, W), not the
dark brown.

Round 2 (critics r1: "all four share one face mask", BLOCKING): four men, four pairs of eyes. The MAN (man_c.py) level brows, lids,
blue irises, one glint; HALE no lids but square dark rims, brows pinched up in the middle, irises to one side; HOLLIS two dark
dots under brows two rows thick, a broad nose, ruddy cheeks; SILAS half-shut lids over slits, hollows, stubble.
people_m.mask() measures it."""


def R(text):
    """rows of runs -> one part, full width (x0 0), from its first row to its last"""
    rows, bad = {}, []
    for line in text.strip('\n').split('\n'):
        t = line.split('|')[0].split()
        if not t:
            continue
        ys, runs = t[0], t[1:]
        a, b = (ys.split('-') + [ys])[:2]
        for y in range(int(a), int(b) + 1):
            row = rows.setdefault(y, ['.'] * 48)
            for x, run in zip(runs[0::2], runs[1::2]):
                x = int(x)
                if x + len(run) > 48 or len(runs) % 2:
                    bad.append(line)
                    continue
                row[x:x + len(run)] = run
    if bad:
        raise ValueError('\n'.join(bad))
    y0, y1 = min(rows), max(rows)
    return 0, y0, [''.join(rows.get(y, ['.'] * 48)) for y in range(y0, y1 + 1)]


# ==================================================================================================================
# PASTOR HALE. The upright line: a black hat with a dull red band, grey hair cropped at the ear, a wide square jaw, square dark
# glasses, brows pinched up in the middle and a look that goes past you (he is uneasy). A black coat to the calf, a wide white
# collar, a Bible held in front of him, its dark cover outward with a cream cross, in every facing that shows his front or
# side. The narrowest man and the tallest. (Rounds 1 and 2: an undertaker with "something pale"; hair to the jaw an old
# woman's bob.)
# ==================================================================================================================
HALE_HAT = R("""
9 18 oooooooooooo
10 16 ooPOOOOOOLLLLIoo
11 16 IPSPOOOOOOLLLLIo
12-13 17 IPSPOOOOOLLLIo      | the crown waisted a px: a stovepipe, not a bucket
14-16 17 IPPPOOOOOLLLIo
17 17 ovvyyyyyyyxxxo        | the band
18 14 ooo 17 oyyyyyyxxxxxxo 31 ooo
19 12 ooPPPOOOOOOOOOOOOLLLLLoo
20 11 oPPOOOOOOOOOOOOOLLLLLLLIIo
21 12 oooooooooooooooooooooooo
""")
HALE_HEAD_S = R("""
22 14 BED22222222222222CBo      | the brim's shade
23 13 BEDC3333BB33BB3333CCBo      | the brows pinched up in the middle: uneasy
24 13 BEDC3BBB333333BBB3CCBo
25 13 BDCBKKKKKK33KKKKKKCBBo      | square dark rims
26 12 132CBKwwijKKKKwwijKBB21o      | he looks past you, never at you; the hair stops at his ears
27 12 1332BK2wiiK33K2wiiKB221o
28 12 13233K2222K34K2222K3221o
29 13 oo33KKKKKK34KKKKKK32oo
30 15 o3333333342233322o
31 15 o3333333223333322o
32 15 o333333pppp333322o          | the lips thin and dull, pressed
33 15 o3333333223333322o
34 15 oo33333333333322oo  | a wide square jaw
35 16 oooooooooooooooo
""")
HALE_BODY_S = R("""
36 17 oqtttttttttsmo                | a wide white collar, its tab below
37 15 ooqqltttttttslmmoo
38 14 oqqqnnnlttttlnnmmmlo
39 17 lqnnnssssnnmml
40 17 lqnnnnnlnnnmml
41 17 lqnnnnqlnnnmml                | a button
42-49 17 lqnnnnnlnnnmml
50 17 oqnnnnnlnnnmmo
51 16 lqqnnnnnlnnnmmlo            | folds that start and stop: no stripes
52 16 lqnnmnnnlnmnmmlo
53 16 lqnnmnnnlnmmnmlo
54 16 lqnnmmnnlnnmnmlo
55 16 lqnnnmnnlnnmmmlo
56 16 olmmmmmmllmmlllo
57 16 oooooooooooooooo
58 17 oMMHHo 25 oHHGGo
59 17 oZYYXo 25 oYXXWo
60 16 oZYYYXo 25 oYXXXWo
61 16 ooooooo 25 ooooooo
""")
HALE_ARMS_S = R("""
39 14 oqn 31 mlo
40-43 14 lqnl 30 lmmo
44 14 lqnno 29 onmlo
45 14 lqqno 29 onmlo
41 19 oooooooooo                  | the Bible: a dark cover outward, a cream cross 3 x 5, the pages only an edge
42 19 o9999998so
43 19 o988t888so
44 19 o98ttt88so
45 19 o988t888so
46 14 oqqoo4988t8883oonlo
47 15 olo43888t8833olo
48 16 oo4388888833oo
49 17 oo2ssssssss2oo
50 19 ooooooooo
""")
HALE_HEAD_N = R("""
22 14 BEDDDDCDDDDDDCDDCCBo      | cropped: ears and neck clear, short tips on the nape
23 13 BEDDDDCDDDDDCDDDDCCCBo
24 13 BEDDCDDDDCDDDDCDDDCCBo
25 13 BDDCDDDDCDDDDCDDDDCBBo
26 12 o3BDDCDDDCDDDDCDDDCCBB2o
27 12 o32BDCDDDCDDDDCDDCCBB21o
28 12 oo2BCDDCDDDCDDDCDCCBB1oo
29 14 oBCCDCCDDCCDDCCCBBBo
30 15 oBBCBCCBCCBBCCBBBo
31 16 o2BB2BB22BB2BB1o
32-33 17 o222222222211o
34 17 o122222222111o
35 17 o111111111111o
""")
HALE_BODY_N = R("""
36 18 ouuttttttsso
37 15 oooqqnllllllmmmooo
38 14 oqqqqnnnnnnmmmmmmmlo
39-40 17 lqqnnnnnnnmmml
41 17 lqnnnmnnnnmmml
42 17 lqnnnnmnnmnmml                | two folds between the shoulder blades
43 17 lqnnnnnmmnnmml
44-46 17 oqnnnnnnnnnmmo
47 17 oqnnnnnnnnmmlo
48 17 ollllllllllllo
49 17 oqnnnnnlnnnmmo
50 17 oqnnmnnlnnnmmo
51 16 lqqnnnnnlnnnmmlo
52 16 lqnnmnnnlnmnmmlo
53 16 lqnnmnnnlnmmnmlo
54 16 lqnnmmnnlnnmnmlo
55 16 lqnnnmnnlnnmmmlo
56 16 olmmmmmmllmmlllo
57 16 oooooooooooooooo
58 17 oMMHHo 25 oHHGGo
59 17 oZYYXo 25 oYXXWo
60 16 oZYYYXo 25 oYXXXWo
61 16 ooooooo 25 ooooooo
""")
HALE_ARMS_N = R("""
39-44 14 lqnl 30 nmlo
45 14 oqno 30 omlo
46 15 ooo 30 ooo
""")
HALE_HEAD_E = R("""
22 15 BEDDCDDDCC2222222o
23 15 BEDCDDDDCC3333BB3o         | the brow climbs toward the nose
24 15 BDDCDDCDC333BB333o
25 15 BDCDDDCDB33KKKKK3o
26 15 BDCDB44KKKKKwwiK3o  | the arm of his glasses to the ear
27 15 oCCDB421333KKwiK3oo
28 16 oCCB321333KKKKK333o
29 17 oBCB1133333333334o
30 18 oBB233333333322o
31 19 o223333333332o
32 19 o2223333333ppo
33 19 o1222333333333o
34 19 o111222333333o
35 19 o1122ooooooooo
""")
HALE_BODY_E = R("""
36 19 otttttso
37 17 ooqqlttttsooo
38 16 oqqqnnnnnmmmmlo
39-41 17 lqqnnnnnnmmmmlo
42-44 17 lqnnnnnnnnmmmlo
45-47 17 lqqnnnnnnmmmmlo
48 17 olllllllllllllo
49-50 17 oqnnnnnnnmmmmlo
51 16 lqqnnnnnnnmmmmmlo
52 16 lqnnmnnnnnnmmmmlo
53 16 lqnnmnnnmnnmmmmlo
54 16 lqnnmmnnmnnnmmmlo
55 16 lqnnnmnnnmnnmmmlo
56 16 olmmmmmmmmmlllllo
57 16 ooooooooooooooooo
58 18 oMMHo 25 oHGo                | two shoes
59 17 oZYYXXooYXXWo
60 17 oZYYYXXoYXXXXWo
61 17 ooooooooooooooo
""")
HALE_ARMS_E = R("""
41 25 ooooooooo                  | the Bible against his chest, its cover to us
42 25 o9999998o
43 25 o988t888o
44 25 o98ttt88o
45 25 o988t888o
46 25 o988t888o
47 25 o988t888o
48 25 ossssssso
49 25 ooooooooo
39-43 19 lqqnnml
44 19 lqqnnnl
45 19 lqqqnnl
46 20 lqqnnnl
47 20 llnnnnno
48 22 llnnn4333o
49 24 ooo43322o
50 27 ooooo
""")
HALE_HEAD_W = R("""
22 16 12222222CCDDDCDDBo
23 16 13BB3333CCDDDDCDBo
24 16 1433BB33BCDCDDCDBo
25 16 13KKKKK33BDCDDDCBo
26 16 13KiwwKKKK42BDDCBo
27 15 oo3KiwKK333421BDCCo
28 14 o333KKKKK333321BCCo
29 14 o4333333333321BCBo
30 15 o223333333332BBo
31 16 o333333333322o
32 16 opp3333333222o
33 16 o333333332221o
34 16 o333333322111o
35 16 ooooooooo2211o
""")
HALE_BODY_W = R("""
36 22 ottttsso
37 19 oolttttsnmmoo
38 18 oqqqnnnnnmmmmlo
39-41 17 lqqnnnnnnmmmmlo
42-44 17 lqnnnnnnnnmmmlo
45-47 17 lqqnnnnnnmmmmlo
48 17 olllllllllllllo
49-50 17 oqnnnnnnnmmmmlo
51 16 lqqnnnnnnnmmmmmlo
52 16 lqnnmnnnnnnmmmmlo
53 16 lqnnmnnnmnnmmmmlo
54 16 lqnnmmnnmnnnmmmlo
55 16 lqnnnmnnnmnnmmmlo
56 16 olmmmmmmmmmlllllo
57 16 ooooooooooooooooo
58 19 ooHGo 26 oMMHo
59 18 oYYXXWooZYYXXo
60 17 oYYXXXWoZYYYXXo
61 17 ooooooooooooooo
""")
HALE_ARMS_W = R("""
41 15 ooooooooo
42 15 o9999998o
43 15 o988t888o
44 15 o98ttt88o
45 15 o988t888o
46 15 o988t888o
47 15 o988t888o
48 15 ossssssso
49 15 ooooooooo
39-43 23 lqnnmml
44 23 lnnnmml
45 23 lnnmmml
46 22 lnnnmml
47 21 onnnnmll
48 17 o4333nnnll
49 16 o43322ooo
50 17 ooooo
""")

# ==================================================================================================================
# HOLLIS PRUITT. The broad line: shoulders and belly, both fists on his hips with the elbows out. A worn oxblood cap with a
# dark greasy bill, a near-black beard on the lower face only, a red neckerchief under it, a grey shirt in a big check,
# charcoal-brown canvas overalls with oil on them, dull buttons, a rag hanging from his left pocket. (Round 1's bright red cap
# over blue dungarees with gold buttons read as a famous plumber, BLOCKING in both critiques.)
# ==================================================================================================================
HOLLIS_HAT_S = R("""
13 19 oooooooooo
14 17 ooPPPOOOOOOLoo
15 16 IPSPPOOOOOOOLLIo
16 15 IPPSPPOIOOOOIOLLIo          | the front panel's two seams
17 14 IPPPPPOOIOOOOOILLLIo
18 14 IPPPPOOIOOOOOOOILLIo
19 14 oIIIIIIIIIIIIIIIIIIo
20 13 oOPPPOOOLLLLLLLLLLLLIo      | the bill: flat, dark with grease, one shine on it
21 12 oLLLLLLLLLLLLLLLLIIIIIIo
22 12 ooIIIIIIIIIIIIIIIIIIIIoo
23 14 oooooooooooooooooooo
""")
HOLLIS_HEAD_S = R("""
23 13 oC 33 Bo
24 13 BCB2222222222222222CBo
25 13 BCBBBBBBB2333BBBBBBCBo          | brows like two brushes, two rows, low over the eyes
26 13 BCB3BBBBB3333BBBBB3CBo
27 12 B3CB3333gi3333gi3333BC2o        | small dark eyes, no whites: a glint each
28 12 B3CB3222ii3443ii2223BC1o        | the lines beside them: he laughs easily
29 12 B22C3777334443337773C21o
30 13 BCB3777331221337773CBo         | a broad flat nose; ruddy cheeks
31 13 BCB5333333223333335CBo
32 14 oB5533666655553355Bo       | the beard: his jaw and chin, no more
33 14 o555666666555555555o
34 14 o5566655%%%%5655555o
35 14 o56665556655666555o
36 15 o5566655666556555o
37 16 oo555655556555oo
38 18 oooooooooooo
""")
HOLLIS_BODY_S = R("""
37 15 o 32 o
38 10 oooo 14 ovvvyyyyyyyyyyyyxxxo 34 oooo
39 14 qqvvvyyyyyyyyyyxxxxnm       | the neckerchief under the beard, tied in front
40 14 mqNvvvyyyyyyyyxxxHnmm
41 14 nqNMvvvyyyyyyxxxMHnmm
42 14 oqNMnqvvyyyyxxmmMHnmo
43 14 oqNMqqnnvyyxnnmmMHnmo
44 14 omJNNNNNNvxMMMMMMJHmo       | the bib, its buttons dull
45 14 omNNMMMMMMMMMMMMMHHmo
46 14 oqNMMHHHHHHHHHHMMHHGo
47 14 oqNMMHMMMMMMMMHMMHHGo
48 14 oNNMMHMMMMMGGMHMMHHGo       | oil
49 14 oNNMMHHHHHHHHHHMMHHGo
50 14 oNNMMMMMMMMMMMMHHHGGo
51 15 GNNMMMMMMGHHHHHHGGo
52 15 GNNMGGMHHoHMHHHHGGo
53 16 GNMGGGHHoHMHHHGGo
54 16 GNMMGMHHoHMHHHGGo
55 16 GNMMMMHHoHMHHHGGo
56 16 oHHHHHHGoGHHHHGGo
57-58 15 WZYYYYXXo 25 oXYYXXXWo
59 14 WZYYYYYXXo 25 oXYYXXXXWo
60 14 oZZYYYYXXo 25 oYYYXXXXWo
61 14 oooooooooo 25 oooooooooo
50 28 rutr                        | the rag
51 28 rutts
52 28 rutsr
53 28 ruts
54 29 rtr
55 29 rr
""")
HOLLIS_ARMS_S = R("""
39 10 oqqmm 34 llnno
40 9 oqqqmm 34 lllnno             | a big check, three px a square
41 8 oqqqmmm 34 lllnnno
42 8 lmmmqqo 34 onnnllo
43 7 lmmmqqo 35 onnnllo
44 7 lmmmqo 36 onnllo
45 6 lqqqmo 37 olnnno
46 6 lqqqmo 37 olnnno
47 6 lqqqmmo 36 ollnnno
48 7 lmmmqqo 35 onnnllo
49 8 oommqqo 34 oonnllo
50 9 o44322o 33 o33221o
51 10 o3321o 34 o2211o
52 11 oooo 35 oooo
""")
HOLLIS_HAT_N = R("""
13 19 oooooooooo
14 17 ooPPPOOOOOOLoo
15 16 IPSPPOOIOOOLLLIo            | one seam down the back
16 15 IPPSPPOOIOOOOLLLIo
17 14 IPPPPPOOOIOOOOLLLLIo
18 14 IPPPPOOOOIOOOOOLLLIo
19 14 IPPPPOoooooooOLLLIIo        | the gap over the strap, his hair in it
20 14 IPPPOoBBBBBBBoOLLIIo
21 14 IPPPOoCCCCCCCoOLLIIo
22 14 IPPPLLLLLLLLLLLLLIIo        | the strap
23 14 oooooooooooooooooooo
""")
HOLLIS_HEAD_N = R("""
24 13 BDCCCCCCCCCCCCCCCCBBBo
25-26 13 BDDCCCCCCCCCCCCCCCBBBo
27 12 o33BDCCCCCCCCCCCCCCBB22o
28 12 o32BCCCCCCCCCCCCCCCBB21o
29 12 o325BCCCCCCCCCCCCCBB521o
30 12 oo55BBCCCBCCCBCCCBBB55oo
31 13 o555BCBBCBBBCBBCBB555o       | the beard shows past the jaw both sides
32 13 o5551BB2BB222BB2B1555o       | his hair ends in uneven tips on a bare neck, three rows of it
33 14 o551122222222221155o
34 14 oo5112222222211115oo
35 15 oovvvyyyyyyyyyxxoo
36 14 ovvvyyyyyyyyyyyyxxxo
37 14 ovvyyyyyyyyyyyyyxxxo
38 14 oovvyyyyyyyyyyyyxxoo         | the neckerchief's folded corner down his back
39 16 oovvyyyyyyyyxxoo
40 18 oovvyyyyxxoo
41 20 oovyyxoo
42 22 oooo
""")
HOLLIS_BODY_N = R("""
38 10 oooo 34 oooo
39-40 14 nqqMNqqqnnnqqqnnMHmmm
41 14 omnMMnnnlllnnnllMHmmo       | the straps run in to the back panel
42 14 omnnMNnnlllnnnlMHmmmo
43 14 omnnmMNnlllnnMMHmmmmo
44 14 oqqqnnMNNNMMMHnnnmmmo
45 14 oqqqnnMNMMMMMHnnnmmmo
46 14 omNNNNNMMMMMMMMHHHGlo
47 14 oNNMMMMMMMMMMMMHHHGGo
48 14 oNNHHHHHMMMMHHHHHHGGo
49 14 oNNHMMMHMMMMGHHHGHGGo
50 14 oNNMHHHMMMMMHGGGHHGGo
51 15 GNNMMMMMMGHHHHHHGGo
52 15 GNNMMMMHHoHMHHHHGGo
53-55 16 GNMMMMHHoHMHHHGGo
56 16 oHHHHHHGoGHHHHGGo
57-58 15 WZYYYYXXo 25 oXYYXXXWo
59 14 WZYYYYYXXo 25 oXYYXXXXWo
60 14 oZZYYYYXXo 25 oYYYXXXXWo
61 14 oooooooooo 25 oooooooooo
48 17 ruutr                       | the rag in the back of the same pocket
49 17 ruttr
50 17 rutts
51 18 rttr
52 18 rutr
53 18 rtr
54 19 rr
""")
HOLLIS_ARMS_N = HOLLIS_ARMS_S
HOLLIS_HAT_E = R("""
13 19 ooooooooo
14 17 ooPPPOOOOOoo
15 16 IPSPPOOOOOOLLo
16 15 IPPPPOOOOOIOOLLo
17 15 IPPPOOOOOOOIOOLIo
18 15 IPPPOOOOOOOOIOLLIo
19 15 IPPOOOOOOOOOILLLIooo
20 15 IPPOOOOOOOOOLLLIOOLLooo
21 15 oIIIIIIIIIIIIIIILLLLLLIoo     | the bill runs seven px past the brow
22 15 ooooooooooooooooIIIIIIIIo
23 30 oooooooo
""")
HOLLIS_HEAD_E = R("""
23 15 BDCCCCCCCCC222222o
24 15 BDCCCCCCCCBB22222o
25 15 BDCCCCCCCB3BBBBBBo
26 15 BCCCCCCCCB33BBBB3o
27 16 BCCCCC33B33333gi3o
28 16 oBCCC323533222ii3o
29 17 oBCC2553777333344o
30 18 oBBB555377733221o
31 19 o5555553333332o
32 19 o55655555336665o
33 20 o5566555666655o
34 20 o5666655555%%5o
35 20 o5566655566555o
36 21 o556665566655o
37 22 oo555665555oo
38 24 ooooooooo
""")
HOLLIS_BODY_E = R("""
34 18 ooo
35 17 ovvy
36 16 ovvyyy
37 16 ovvyyyyyyyyy
38 14 oooovvyyyyyyyyyyyyxxo
39 14 lqqqnnvvvyyyyyyyyyxxo
40 14 lqqqnnnnvvvyyyyyyxxmo
41 14 lqqqnnnqqqnvvyyyxxMHo
42 14 lnnnlllnnnllNvyxMMHHo
43 14 lnnnlllnnnNNNMJMMMHGo
44 14 lnnnlllnNNNMMMMMMMHHGo      | the belly, a px past the chest
45 14 lqqqnnNNNMMMMMMMMMHHGo
46 14 GNNNNNNMMMMMMMMMMHHGGo
47 14 GNNMMMMMMMMMMMMMHHHGGo
48 14 GNNMMMMMMHHHHHMMHHHGGo
49 14 GNNMMMMMMHMMMMMMHHHGGo
50 15 GNNMMMMMHMMMMMMHHHGGo
51 16 ooNNMMMMMMMMHHHGGo
52 18 GNMMGGMMHoHHHGGo
53 18 GNMGGGMHHoHHHGo
54 18 GNMMGMMHHoHHHGo
55 18 GNMMMMHHHoHHGGo
56 18 GHHHHHHGGoGGGGo
57 18 WZYYYYXXooXXXWo
58 18 WZYYYYXXXoXXXWoo
59 18 WZYYYYYXXXoXXXWWo
60 18 oZZYYYYYXXXoXXXWWo
61 18 oooooooooooooooooo
""")
HOLLIS_ARMS_E = R("""
39 19 lqqqmml
40 18 lqqqqmml
41 18 lqqqqmml
42 17 lmmmqqqo
43 16 ommmmqqqo
44 16 ommmmqqqo
45 16 oqqqqmmol
46 16 oqqqqmmmqqo                 | the elbow, then the forearm to his hip
47 17 ooqqmmmqqo43o
48 19 oooollqq4332o
49 23 oo43321o
50 24 oo3221o
51 26 oooo
""")
HOLLIS_HAT_W = R("""
13 21 ooooooooo
14 20 ooPPPOOOLLoo
15 19 IPSPPOOOOOLLLo
16 18 IPPPOIOOOOOOLLLo
17 17 IPPPOIOOOOOOOLLIo
18 16 IPPPOIOOOOOOOOLLIo
19 14 oooPPPIOOOOOOOOLLLIo
20 11 oooPPOOPPPOOOOOOOLLLIIo
21 10 ooOOLLLLIIIIIIIIIIIIIIIo
22 9 oLLLIIIIIooooooooooooooo
23 10 oooooooo
""")
HOLLIS_HEAD_W = R("""
23 16 1222222CCCCCCCCCBo
24 16 122222BBCCCCCCCCBo
25 16 1BBBBBB3BCCCCCCCBo
26 16 13BBBB33BCCCCCCBBo
27 15 o33gi3333B33CCCCBo
28 15 o43ii22335323CCCBo
29 14 o4433337773552CCBo
30 14 o122337773555BBBo
31 15 o2333333555555o
32 14 o56663355555655o
33 14 o5566665556655o
34 14 o5%%5555566665o
35 14 o5556655566655o
36 14 o556665566655o
37 14 oo555566555oo
38 16 ooooooooo
""")
HOLLIS_BODY_W = R("""
34 28 ooo
35 28 yxxo
36 27 yyyxxo
37 21 yyyyyyyyyxxo
38 14 ovvyyyyyyyyyyyyxxoooo
39 14 ovvyyyyyyyyyyxxxnnmmo
40 14 oqvvyyyyyyxxxqqqnnnmo
41 14 GNMvvyyyxxnqqqnnnmmmo
42 14 GNNMMvyxNllnnnlllmmmo
43 14 GNNMMMJMNNNnnnlllmmmo
44 13 GNNNMMMMMMMNNnnnlllmmo
45 13 GNNNMMMMMMMMNNnnnmmmmo
46 13 GNNNMMMMMMMMMMMMHHHHGo
47 13 GNNNMMMMMMMMMMMMHHHGGo
48 13 GNNNMMMHHHHHMMMMHHHGGo
49 13 GNNNMMMMMMMHMMMMHHHGGo
50 13 ooNNMMMMMMMMMMMHHHGGo
51 15 oNNMMMMMMMMHHHGGo
52 15 oMHHGoNMMMMMHHGo
53-54 16 oMHGoNMMMMMHHGo
55 16 oHHGoNMMMMHHHGo
56 16 oGGGoHHHHHHGGGo
57 16 oXXWooZYYYYXXWo
58 15 ooXXWoZYYYYXXXWo
59 14 oXXXWoZYYYYYXXXWo
60 13 oXXXWWoZYYYYYYXXWo
61 13 oooooooooooooooooo
49 28 ruutr
50 28 rutts
51 28 ruttr
52 28 rttr
53 28 rutr
54 28 rtr
55 29 rr
""")
HOLLIS_ARMS_W = R("""
39 23 lqqqmml
40 23 lqqqmmml
41 23 lqqqmmml
42 24 ommmqqqo
43 25 ommmqqqo
44 25 ommmqqqo
45 24 loqqqmmmo
46 22 oqqoqqmmmo
47 19 o43oqqmmqqqoo
48 19 o4332mmlloooo
49 19 o33321oo
50 19 oo2221o
51 21 oooo
""")

# ==================================================================================================================
# SILAS CRANE. The lean line: sloped shoulders, a short narrow coat over thin legs, long arms, a planted spade in his left hand
# (the TOOL layer: a scene can leave it out). A wide flat cap, a grey scarf with one end hanging, shaggy hair to the jaw,
# heavy lids, stubble; clay on his hem and his boots.
# ==================================================================================================================
SILAS_HAT_S = R("""
14 19 oooooooooo
15 16 oooPPPOOOOLLLooo
16 14 ooPPPPOOOOOOOLLLLIoo
17 13 IPPPPPOOOOOOOOLLLLLLIo
18 13 IPPPPOOOOOOOOOOLLLLIIo
19 13 ooIIIILLLLLLLLLLIIIIoo        | the crown sags over the peak
20 14 ooSSSPPPPPPPPOOOOOoo        | the peak, narrower than the crown and lit
21 15 oPPPPPPOOOOOOOOLLo
22 16 oooooooooooooooo
""")
SILAS_HEAD_S = R("""
21 13 oB 33 Bo
22 13 BCBB22222222222222BCBo
23 13 BDCBB22B22222222BBBCBo      | strands over his forehead
24 13 BDCBB33B33333333BBBCBo
25 13 BDCB3BBB333333BBB2CCBo
26 13 BDCB32222333322222CCBo         | heavy lids, down over half the eye
27 13 BCCB3oooo3333oooo2BCBo
28 13 BCBB2jiij2342jiij2BCBo         | a slit under them, no glint
29 13 BBCB21112343221112BBCo         | hollows under the eyes
30 13 BBoB23333344233332BoBo         | a long nose
31 14 oBo02333321123320oBo           | the strands end unevenly
32 16 o03330000003320oBo             | stubble: it arches over the mouth, the cheeks' skin lower at the sides (no smile)
33 16 o00330000003200oo
34 16 o00000pppp00000o
35 17 o000002200000o
36 18 oo00000000oo
37 20 oooooooo
""")
SILAS_BODY_S = R("""
36 17 oouuttttttssoo
37 16 ouutttttttttssro
38 16 ouuttttttttsssro
39 17 oossssssssrroo
40 17 oqnoooooooommo 26 ottso                | the shoulders fall away under the scarf
41 16 oqqnnnnnnlnnmmmo
42 15 oqqnnnnnnnlnnmmmmo
43-45 17 lqnnnnnnlnnmml
46 17 oqnnnnnnlnnmmo
47 17 oqqnnmnnlnnmlo
48 17 oxyxxnxxoxxvvo              | clay on the hem
49 17 oooooooooooooo
50-51 18 GNMHo 25 oMHGo             | thin legs
52 18 GMMHo 25 oHHGo
53-55 18 GNMHo 25 oMHGo
56 18 GNHHo 25 oMGGo
57 18 GHHGo 25 oHGGo
58 17 oZYXXo 25 oYXXWo
59 17 oxZYXXo 24 oYXXWvoo          | and on his boots
60 16 oxyyxYxo 24 oyxxYxvvo
61 16 oooooooo 24 ooooooooo
""")
SILAS_TOOL_S = R("""
38 34 ooooo
39 34 oZYXo
40 34 ooYoo
41-52 35 WYo
53 33 ooWYooo
54 33 o99888o
55-58 33 o98888o
59 33 oy888vo
60 34 oyxvo
61 35 ooo
""")
SILAS_ARMS_S = R("""
41 15 o 26 ottso 32 o
42 14 oq 26 ottso 32 mo           | the scarf's end, off the middle: it is no tie
43 13 lqnl 26 osrro 31 lmmo
44 13 lqnl 26 ottso 31 lmmo
45 13 lqnl 26 osrro 31 lmmo
46 12 lqnlo 26 ooooo 31 ommlo
47 12 lqnlo 31 ommlo
48 12 lqnmo 31 ollllo
49 12 ollo 32 o4332o
50 11 o433o 32 o3321o
51 11 1332o 33 o21oo
52 12 o22o 34 oo
53 13 oo
""")
SILAS_HAT_N = R("""
14 19 oooooooooo
15 16 oooPPPOOOOLLLooo
16 14 ooPPPPOOOOOOOLLLLIoo
17 13 IPPPPPOOOOOOOOLLLLLLIo
18 13 IPPPPOOOOOOOOOOLLLLIIo
19 13 IPPPOOOOOOOOOOOOLLLIIo
20 13 ooOOOOOOOOOOLLLLLLIIoo
21 14 oIIIIIIIIIIIIIIIIIIo
22 14 oooooooooooooooooooo
""")
SILAS_HEAD_N = R("""
22 13 oC 33 Bo
23 13 BDCCCCCCCCCCCCCCCCBBBo
24 13 BDDCCCBCCCCCCBCCCCBBBo          | shaggy, to the jaw: long strands, uneven tips
25 13 BDDCCCBCCCCCCBCCCBCBBo
26 13 BDCCBCCCCCBCCCCCCBCBBo
27 13 BDCCBCCCCCBCCCBCCBCBBo
28 13 BCCCCCBCCCCCCBCCCCBBBo
29 13 BCCBCCBCCCBCCBCCBCBBBo
30 13 BCBCCBCCCBCCCCCBCCBBBo
31 13 BCBCCBBCCBCCBCCBCBBoBo
32 13 oBoCCB2BCCBB2BCBB1oBBo
33 13 oBoB222CB222BB2211ooo
34 14 o 16 o22222B222B2111o
""")
SILAS_TOOL_N = R("""
38 9 ooooo
39 9 oZYXo
40 9 ooYoo
41-52 10 WYo
53 8 ooWYooo
54 8 o99888o
55-58 8 o98888o
59 8 oy888vo
60 9 oyxvo
61 10 ooo
""")
SILAS_BODY_N = R("""
35 17 oouuttttttssoo
36 16 ouutttttttttssro
37 16 ouutttttttttssro
38 16 ouuttttttttsssro
39 17 oossssssssrroo
40 17 oqnoooooooommo
41 16 oqqnnnnnnnnnmmmo
42 15 oqqnnnnnnnnnnmmmmo
43-45 17 lqnnnnnmnnnmml
46 17 olllllllllllmo                | the half belt
47 17 oqnnnnnmnnnmmo
48 17 oxynxxxxoxxnvo
49 17 oooooooooooooo
50-51 18 GNMHo 25 oMHGo
52 18 GMMHo 25 oHHGo
53-55 18 GNMHo 25 oMHGo
56 18 GNHHo 25 oMGGo
57 18 GHHGo 25 oHGGo
58 17 oZYXXo 25 oYXXWo
59 17 oxZYXXo 24 oYXXWvoo
60 16 oxyyxYxo 24 oyxxYxvvo
61 16 oooooooo 24 ooooooooo
""")
SILAS_ARMS_N = R("""
41 15 o 32 o
42 14 oq 32 mo
43 13 oqnl 31 lmmo
44 13 oqnl 31 lmmo
45 13 oqnl 31 lmmo
46 12 oqnlo 31 ommlo
47 12 oqnlo 31 ommlo
48 11 ollllo 31 ommlo
49 10 o4332o 32 ollo
50 10 o3321o 32 o322o
51 10 oo21o 32 o2211
52 12 oo 33 o21o
53 34 oo
""")
SILAS_HAT_E = R("""
15 22 oooooooooo
16 18 ooooPPPOOOOOLLoo
17 16 ooPPPPOOOOOOOLLLLoo
18 15 IPPPPOOOOOOOOOLLLLIoo
19 15 IPPPOOOOOOOOOLLLLLIPPoo
20 15 ooOOOOOOOLLLLLLIIIPPPPOo
21 16 ooIIIIIIIIIIIIoooOOLLLo
22 17 oooooooooooooo 33 ooooo
""")
SILAS_HEAD_E = R("""
22 16 ooooooooooooooooooo
23 16 BDCCCCCCCB2222222o
24 16 BDCCCBCCCCB222222o
25 16 BDCCCBCCCB3B3BBB2o
26 16 BDCCBCCCCB3333222o
27 16 BCCCBCCCB33333ooo3o
28 16 BCCBCCCCB32333jii3o
29 16 BCCBCCCB33233211234o
30 17 oCBCCBB033233333332o
31 17 oBoCBB000233333221o
32 20 oBo 23 00000233000o
33 21 oo 23 000000000ppo
34 22 o00000000000o
35 22 o11000000000o
36 22 o1122oooooooo
""")
SILAS_TOOL_E = R("""
40 34 ooooo
41 34 oZYXo
42 34 ooYoo
43-52 35 WYo
53 33 ooWYooo
54 33 o99888o
55-58 33 o98888o
59 33 oy888vo
60 34 oyxvo
61 35 ooo
45 30 lmlo                       | the far arm and its hand on the shaft
46 30 ommlo
47 31 ollo
48 33 o332o
49 33 o321o
50 34 oooo
""")
SILAS_BODY_E = R("""
34 19 ooo
35 18 ouutt
36 17 ouutttttttssro
37 16 ouuttttttttssrro
38 16 ouutttttttsssrro
39 16 oossssssssrrrroo
40 16 lqqqoooooooommo
41-45 15 lqqnnnnnnnnmmmlo         | the bowed back
46 16 lqqnnnnnnnmmmlo
47 16 lqnnmnnnnnmmmlo
48 16 oxyxxnnxxxxnvvo
49 16 ooooooooooooooo
50-56 19 GNMHoHGo
57 19 GHHGoGGo
58 19 oZYXXoWWo
59 19 oxYXXXoXWooo
60 18 oyxxYXXXoXxvvo
61 18 oooooooooooooo
""")
SILAS_ARMS_E = R("""
40 27 ottso
41 19 lqqnnl 27 ottso
42 18 lqqnnml 27 osrro
43 18 lqqnnml 27 ottso
44 18 lqqnnml 27 osrro
45 18 lqqnnml 27 ooooo
46 19 lqqnml
47 19 lqnnml
48 20 olllo
49 20 o433o
50 20 o4321o
51 21 o221o
52 22 ooo
""")
SILAS_HAT_W = R("""
15 17 oooooooooo
16 15 ooPPPPOOOOLLoooo
17 14 ooPPPPOOOOOOOLLLLoo
18 13 ooPPPPPOOOOOOOLLLLLIo
19 11 ooPPIPPPPOOOOOOOLLLLLIo
20 10 oPPPPOIIIOOOOOLLLLLLLIoo
21 10 oPPPOoooIIIIIIIIIIIIIoo
22 11 ooooo 18 oooooooooooooo
""")
SILAS_HEAD_W = R("""
22 14 ooooooooooooooooooo
23 15 12222222BCCCCCCCBo
24 15 1222222BCCCCBCCCBo
25 15 12BBB3B3BCCCBCCCBo
26 15 12223333BCCCCBCCBo
27 14 o3ooo33333BCCCBCCBo
28 14 o3iij33323BCCCCBCBo
29 13 o43211233233BCCCBCBo
30 12 o233333332330BBCCBBo
31 13 o122333332000BBCoBo
32 14 o00033200000 26 oBo
33 14 opp000000000 26 oo
34 14 o00000000000o
35 14 oo0000000011o
36 14 oooooooo2211o
""")
SILAS_TOOL_W = R("""
40 9 ooooo
41 9 oZYXo
42 9 ooYoo
43-52 10 WYo
53 8 ooWYooo
54 8 o99888o
55-58 8 o98888o
59 8 oy888vo
60 9 oyxvo
61 10 ooo
""")
SILAS_BODY_W = R("""
34 26 ooo
35 25 ttsro
36 18 ouuttttttttsro
37 17 ouutttttttttssro
38 17 ouuttttttttsssro
39 17 oosssssssssrrroo
40 18 oqnoooooooommlo
41-45 18 lqnnnnnnnnmmmmlo
46 18 lqnnnnnnnnmmmlo
47 18 lqnnnnnnmnmmmlo
48 18 oxynnxxxxnnvvvo
49 18 ooooooooooooooo
50-56 22 GHGoNMHo
57 22 GGGoHHGo
58 21 oWWoZYXXo
59 18 oooWXoZYYXXo
60 17 ovxXXoxYYXxxvo
61 17 oooooooooooooo
""")
SILAS_ARMS_W = R("""
40 17 ottso
41 17 ottso 24 lqnnml
42 17 osrro 23 lqqnnml
43 17 ottso 23 lqqnnml
44 17 osrro 22 lqqnnmml
45 17 ooooo 21 lqqnnmml
46 17 oolqqnnnmml
47 12 oooolqqqnnnmll
48 10 o433olnnnmll
49 10 o4332ollll
50 10 o3321o
51 11 oooo
""")


# ---- the blink ---------------------------------------------------------------------------------------------------
# pasted over the resting frame: the lid down in the skin's shade, the lashes one solid stroke on the eye's lowest row, so
# a shut eye is not a missing one. Hale's lids stay lit inside his rims (a shaded lid in a dark frame reads as a red eye);
# Silas's eyes are half shut already, so his only drop a row. Nothing facing N
BLINK = {
    'man': {'S': R("27 18 3333 27 3333\n28 18 2222 27 2222\n29 18 oooo 27 oooo"),
            'E': R("27 28 333\n28 28 222\n29 28 ooo"), 'W': R("27 18 333\n28 18 222\n29 18 ooo")},
    'hale': {'S': R("26 18 3333 26 3333\n27 18 oooo 26 oooo"), 'E': R("26 27 333\n27 27 ooo"), 'W': R("26 19 333\n27 19 ooo")},
    'hollis': {'S': R("27 20 33 26 33\n28 19 ooo 26 ooo"), 'E': R("27 30 33\n28 29 ooo"), 'W': R("27 18 33\n28 18 ooo")},
    'silas': {'S': R("27 18 2222 26 2222\n28 18 oooo 26 oooo"), 'E': R("27 30 222\n28 30 ooo"), 'W': R("27 16 222\n28 16 ooo")},
}


def figure(who):
    """facing -> its parts in drawing order, each with its name: the arms are what a breath moves"""
    def part(name, f):
        return globals().get('%s_%s_%s' % (who, name, f)) or globals().get('%s_%s' % (who, name))
    return {f: [(n, part(n, f)) for n in ('BODY', 'TOOL', 'ARMS', 'HEAD', 'HAT') if part(n, f)] for f in 'SENW'}


GRIDS = {'hale': figure('HALE'), 'hollis': figure('HOLLIS'), 'silas': figure('SILAS')}
