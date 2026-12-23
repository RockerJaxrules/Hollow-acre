"""people_m_g.py: the townsmen's grids (people_m.py composes, checks and sheets them): HALE, HOLLIS, SILAS at rest, S E N W.

Every pixel is typed by hand, in rows of runs: a line is a frame row, then pairs of (frame column, run of letters):
    47 16 oollll33221lllloo          row 47: that run from column 16
Margin notes after '|'. Letters are slots of named ramps (people_m.SLOTS). Each man is layers: BODY, ARMS (apart, so a
breath or a gesture moves them alone), HEAD, HAT. Facing W is drawn for W: the light is top left in every facing."""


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
# PASTOR HALE. The upright line: a tall black hat with a red band, thick white hair at the sides, round glasses, a black
# frock coat to the calf buttoned to a clerical collar, his hands folded in front. The narrowest man and the tallest.
# ==================================================================================================================
HALE_HAT = R("""
5 18 oooooooooooo
6 16 ooPOOOOOOLLLLIoo
7-8 16 oPSPOOOOOOLLLLIo
9-13 17 oPSPOOOOOLLLIo      | the crown waisted a px: a stovepipe, not a bucket
14-16 17 oPPPOOOOOLLLIo
17 17 ovvyyyyyyyxxxo        | the red band
18 14 ooo 17 oyyyyyyxxxxxxo 31 ooo
19 12 ooPPPOOOOOOOOOOOOLLLLLoo
20 11 oPPOOOOOOOOOOOOOLLLLLLLIIo
21 12 oooooooooooooooooooooooo
""")
HALE_HEAD_S = R("""
22 13 oEDC22222222222222CCBo      | the brim's shade, one row; four rows from the brim to the lids
23 12 oEEDC3BBBB33333BBBBCCCBo
24 12 oEDDC33333333333333CCCBo
25 12 oEDDC3KKKK33333KKKKCCCBo
26 12 oEDDCKooooK333KooooKCCBo
27 12 oEDDCKwgiwKKKKKwgiwKCCBo
28 12 oEDDCKwiiwK333KwiiwKCCBo
29 13 oEDC3KKKK33323KKKK2CBo
30 14 oo3333333322333332oo
31 16 o32333333333322o           | the folds of his cheeks; the jaw long and narrow
32 16 o33233ppppp3322o
33 17 o333332223322o
34 18 o3333333322o
35 19 oooooooooo
""")
HALE_BODY_S = R("""
36 18 oqnuuuttsmlo                | the clerical collar
37 15 oooqqnluutslmmmooo
38 14 oqqqqnnnlnnlmmmmmmlo
39 17 lqqnnnnlnnmmll
40 17 lqqnnnqlnnmmll
41-42 17 lqqnnnnlnnmmll
43 17 lqqnnnqlnnmmll
44-47 17 oqqnnnnlnnmmlo
48 17 ollllllllllllo
49-50 17 oqqnnnnlnnmmlo
51-52 16 oqqqnnnnlnnmmmlo
53-55 16 oqqnnmnnlnnmmllo
56 16 olmmmmmmllmmlllo
57 16 oooooooooooooooo
58 17 oMMHHo 25 oHHGGo
59 17 oZYYXo 25 oYXXWo
60 16 oZYYYXo 25 oYXXXWo
61 16 ooooooo 25 ooooooo
""")
HALE_ARMS_S = R("""
39-43 14 oqnl 30 nmlo
44 14 oqnno 29 onmlo
45 14 oqnnno 28 onnmlo
46 15 oqqnnnl43332lnnmmo          | his hands folded over the coat's front
47 16 oollll33221lllloo
48 21 o22221o
49 22 ooooo
""")
HALE_HEAD_N = R("""
22 13 oEEEDDDDDDDDDDDDDDCCBo      | clipped to the nape: three soft tips, the ears clear, the neck under it
23 12 oEEEDDDDDDDDDDDDDDDCCCBo
24-25 12 oEEDDDDDDDDDDDDDDDDCCCBo
26 12 o3CDDDDDDDDDDDDDDDDCCC2o
27 12 o33CDDDDDDDDDDDDDDCCC21o
28 13 ooCDDDDDDDDDDDDDDCCBoo
29 14 oCDDDDCDDDDDDCDDCCBo
30 15 oCCDDCCDDDDDCCDCBo
31 16 ooCCCBBCCCBBCCoo
32-34 18 o2222222211o
35 18 o1111111111o
""")
HALE_BODY_N = R("""
36 18 ouuttttttsso
37 15 oooqqnllllllmmmooo
38 14 oqqqqnnnnnnmmmmmmmlo
39-43 17 lqqqnnnmnmmmll
44-47 17 oqqqnnnmnmmmlo
48 17 ollllllllllllo
49-50 17 oqqnnnnlnnmmlo
51-52 16 oqqqnnnnlnnmmmlo
53-55 16 oqqnnmnnlnnmmllo
56 16 olmmmmmmllmmlllo
57 16 oooooooooooooooo
58 17 oMMHHo 25 oHHGGo
59 17 oZYYXo 25 oYXXWo
60 16 oZYYYXo 25 oYXXXWo
61 16 ooooooo 25 ooooooo
""")
HALE_ARMS_N = R("""
39-44 14 oqnl 30 nmlo
45 14 oqno 30 omlo
46 15 ooo 30 ooo
""")
HALE_HEAD_E = R("""
22 15 oEEDDDDDDC2222222o
23 15 oEDDDDDDDC33BBBB3o
24 15 oEDDDDDDC33333333o
25 15 oEDDDDDDC3333KKK3o
26 15 oDDDDDDC3333KoooKo
27 15 oDDDDDDC32KKKwgiKo         | the arm of his glasses to the ear
28 16 oDDDDDC3233KwiiK3o
29 16 oCDDDCC23333KKK333o
30 17 oCCCCB3333333322o
31 18 oBBB2333332333o
32 19 o2223333323ppo
33 20 o22233333333o
34 20 o1122233322oo
35 20 o11222oooooo
""")
HALE_BODY_E = R("""
36 19 oquutttso
37 17 ooqqnnlllmooo
38 16 oqqqnnnnnmmmmlo
39-47 17 oqqqnnnnnmmmmlo
48 17 olllllllllllllo
49-50 17 oqqnnnnnnmmmmlo
51-52 16 oqqqnnnnnnmmmmllo
53-55 16 oqqnnnmnnnmmmmllo
56 16 olmmmmmmmmmlllllo
57 16 ooooooooooooooooo
58 19 oMMHHHGo
59 19 oZYYXXXWoo
60 19 oZYYXYYXXXWo
61 19 oooooooooooo
""")
HALE_ARMS_E = R("""
39-42 19 lqqnnml
43 19 lqqnnmll
44 19 lqqqnnnnlll 32 oo
45 20 lqqqnnnnnmo433o
46 21 llnnnnmmmo3321o
47 23 lllllllo221o
48 31 ooo
""")
HALE_HEAD_W = R("""
22 16 o2222222CEDDDDDCBo
23 16 o3BBBB33CDDDDDDCBo
24 16 o44333333CDDDDDCBo
25 16 o3KKK3333CDDDDDCBo
26 16 oKoooK3333CDDDDCBo
27 16 oKgiwKKK23CDDDDCBo
28 15 o3KiiwK3323CDDDCBo
29 14 o333KKK33332CCDDCBo
30 15 o2233333333BCCCBo
31 16 o3332333332BBBo
32 16 opp3233333222o
33 16 o33333333222o
34 16 oo2233322211o
35 17 oooooo22211o
""")
HALE_BODY_W = R("""
36 21 ouutttsmo
37 19 oooqqnnnmmloo
38 18 oqqqnnnnnmmmmlo
39-47 17 oqqqnnnnnmmmmlo
48 17 olllllllllllllo
49-50 17 oqqnnnnnnmmmmlo
51-52 16 oqqqnnnnnnmmmmllo
53-55 16 oqqnnnmnnnmmmmllo
56 16 olmmmmmmmmmlllllo
57 16 ooooooooooooooooo
58 22 oMMHHHGo
59 19 oooZYXXXXWo
60 18 oZYYYYXXXXWo
61 18 oooooooooooo
""")
HALE_ARMS_W = R("""
39-42 23 lqnnmml
43 22 llqnnmml
44 15 oo 19 lllnnnnmmml
45 14 o433oqnnnnnmmml
46 13 o4332onnnmmmmll
47 14 o322olllllll
48 15 ooo
""")

# ==================================================================================================================
# HOLLIS PRUITT. The broad line: shoulders and belly, both fists on his hips with the elbows out, a red cap with a peak, a
# full near-black beard down on to the chest, blue overalls over a grey plaid shirt, a red neckerchief. The player is
# bearded too, so Hollis's beard is three times as deep, nearly black and never apart from the cap.
# ==================================================================================================================
_CAP = """
13 19 oooooooooo
14 17 ooPSPPOOOOOLoo
15 16 oPSSPPOOOOOOLLIo
16 15 oPPSPPPOOOOOOLLLIo
17 14 oPPPPPPOOOOOOOLLLLIo
18 14 oPPPPPOOOOOOOOLLLLIo
"""
HOLLIS_HAT_S = R(_CAP + """
19 14 oIIIPPOOOOOOOOLLIIIo
20 13 oPPPIIIIIIIIIIIIIILLLo      | the seam bows down over the brow: a peak, not a turn-up
21 13 oPPSSSPPPPOOOOOOOLLLLo      | the peak, a px wider than the crown each side
22 13 ooPPPPOOOOOOOOOOLLLLoo
23 15 oooooooooooooooooo
""")
HOLLIS_HEAD_S = R("""
23 13 oC 33 Bo
24 13 oCB2222222222222222CBo
25 13 oCB3BBBBB3333BBBBB2CBo
26 13 oCB3333333333333332CBo
27 12 o32B33oooo33333oooo2B22o
28 12 o32B33owgiw333wgiwo2B21o
29 12 o325333wiiw333wiiw22521o
30 13 o55332222333222222555o
31 13 o55533333322333335555o
32 12 o5555333666655553335555o
33 12 o5655666666555555555555o
34 12 o5665566665%%%565555555o
35 12 o5665555566655555555555o
36 12 o5566655666665555565555o
37 13 o55666566666655566555o
38 14 o555665666655566555o
39 15 o55555666655555555o
40 17 oo5555555555oo
41 19 oooooooooo
""")
HOLLIS_BODY_S = R("""
38 10 oooo 34 oooo
39 14 nqqvvvyyyyyyyyyxxxnmm       | the neckerchief either side of the beard, its point under it
40 14 mqNvvyyyyyyyyyyyxxHmm
41 14 nqMNvvyyyyyyyyyxxMHmm
42 14 oqMNlvvyyyyyyyxxlMHmo
43 14 omMNlqqvvyyxxnnmlMHlo
44 14 oqJNNNNNNvyxMMMMMJHmo       | the bib and its brass buckles
45 14 oqNNMMMMMMyMMMMMMHHmo
46 14 omNMMHHHHHHHHHMMHHGlo
47-48 14 oqNMMHMMMMMMMHMMHHGmo
49 14 oNNMMHHHHHHHHHMMHHGGo
50 14 oNNMMMMMMMMMMMMHHHGGo
51 15 oNNMMMMMMGHHHHHHGGo
52 15 oNNMMMMHHoHMHHHHGGo
53-55 16 oNMMMMHHoHMHHHGGo
56 16 oHHHHHHGoGHHHHGGo
57-58 15 oZYYYYXXo 25 oXYYXXXWo
59 14 oZYYYYYXXo 25 oXYYXXXXWo
60 14 oZZYYYYXXo 25 oYYYXXXXWo
61 14 oooooooooo 25 oooooooooo
""")
HOLLIS_ARMS_S = R("""
39 10 oqqnm 34 mnnmo
40 9 oqqmnn 34 nnmnmo
41 8 oqqnmnl 34 lnmnmmo
42 8 omnnlmo 34 omllnlo             | the plaid: a line every five rows and every five columns
43 7 oqqnmno 35 onmnmmo
44 7 oqnnmo 36 onmnmo
45 6 oqqnmo 37 onmmmo
46 6 oqnnmo 37 onmnmo
47 6 omnnlmo 36 omllnlo
48 7 oqnnmmo 35 onnmmmo
49 8 oqqqnmo 34 oonmmmo
50 9 o44322o 33 o33221o
51 10 o3321o 34 o2211o
52 11 oooo 35 oooo
""")
HOLLIS_HAT_N = R(_CAP + """
19 14 oPPPPOoooooooOLLLIIo        | the gap over the strap, his hair in it
20 14 oPPPOoBBBBBBBoOLLIIo
21 14 oPPPOoCCCCCCCoOLLIIo
22 14 oPPPPOOOOOOOOOLLLIIo
23 14 oooooooooooooooooooo
""")
HOLLIS_HEAD_N = R("""
24 13 oDCCCCCCCCCCCCCCCCBBBo
25-26 13 oDDCCCCCCCCCCCCCCCBBBo
27 12 o33BDCCCCCCCCCCCCCCBB22o
28 12 o32BCCCCCCCCCCCCCCCBB21o
29 12 o325BCCCCCCCCCCCCCBB521o
30 12 oo55BCCCCCCCCCCCCCBB55oo
31 12 o5555BCCCCCBCCCBCCBB555o     | the beard shows past the jaw both sides
32 12 o5655BBCCCBBBCCBBCBB5555o     | his hair down to the neckerchief in uneven tips (a level strip of neck read as a mouth)
33 12 o56555BBCBB1BBB1BBB55555o
34 12 o565555BB1111B1111B55555o
35 13 o55oooooooooooooooo55o
36 13 o5ovvvyyyyyyyyyyxxxo5o
37 13 oovvvyyyyyyyyyyyyxxxoo
38 14 ovvyyyyyyyyyyyyyxxxo
39 15 oovvyyyyyyyyyyxxoo         | the neckerchief's folded corner down his back
40 17 oovvyyyyyyxxoo
41 19 oovvyyxxoo
42 21 oovxoo
43 23 oo
""")
HOLLIS_BODY_N = R("""
38 10 oooo 34 oooo
39 14 nqqMNnnnnnnnnnnnMHmmm
40 14 mmmMNmmmmmmmmmmmMHlll
41 14 oqqnMNnnmnnnmnnMHnmmo       | the straps run in to the back panel
42 14 oqqnmMNnnnnnnnMHmnmmo
43 14 ommmlmMNmmmmmMHlmlllo
44 14 oqqnmnnMNNNMMHmnmmmmo
45 14 oqqnmnMNMMMMMHHnnmmmo
46 14 omNNNNNMMMMMMMMHHHGlo
47 14 oNNMMMMMMMMMMMHHHHGGo
48 14 oNNHHHHHMMMMHHHHHHGGo
49 14 oNNHMMMHMMMMGHHHGHGGo
50 14 oNNMHHHMMMMMHGGGHHGGo
51 15 oNNMMMMMMGHHHHHHGGo
52 15 oNNMMMMHHoHMHHHHGGo
53-55 16 oNMMMMHHoHMHHHGGo
56 16 oHHHHHHGoGHHHHGGo
57-58 15 oZYYYYXXo 25 oXYYXXXWo
59 14 oZYYYYYXXo 25 oXYYXXXXWo
60 14 oZZYYYYXXo 25 oYYYXXXXWo
61 14 oooooooooo 25 oooooooooo
""")
HOLLIS_ARMS_N = HOLLIS_ARMS_S
HOLLIS_HAT_E = R("""
13 19 ooooooooo
14 17 ooSSPPOOOOoo
15 16 oPSPPPOOOOOLLo
16 15 oPPPPPOOOOOOLLLo
17 15 oPPPPOOOOOOOLLLIo
18 15 oPPPOOOOOOOOLLLIo
19 15 oPPPOOOOOOOLLLLIooo
20 15 oPPOOOOOOOOLLLIIPPOooo
21 15 oIIIIIIIIIIIIIIIOOOOLLoo     | the peak runs seven px past the brow
22 15 ooooooooooooooooLLLLIIIo
23 30 oooooooo
""")
HOLLIS_HEAD_E = R("""
23 15 oDCCCCCCCCC222222o
24 15 oDCCCCCCCCB222222o
25 15 oDCCCCCCCB33BBBBBo
26 15 oCCCCCCCCB3333333o
27 16 oCCCCC335333ooo3o
28 16 oBCCCC325333wgi3o
29 17 oBCCC325533wii33o
30 18 oBBB555553322233o
31 19 o2255555533322o
32 19 o255565555366665o
33 20 o55665555666655o
34 20 o566665555%%555o
35 20 o566666555555555o
36 20 o556666665565555o
37 21 o55666665665555o
38 22 o5566665665555o
39 23 oo555665555oo
40 25 oo555555oo
41 27 oooooo
""")
HOLLIS_BODY_E = R("""
34 18 ooo
35 17 ovvyyy
36 16 ovvyyyyy
37 16 ovyyyyyy
38 14 ooxyyyyyyy
39 14 oqqnnnyyyyyyyyyyyyymo
40 14 oqnnmnnvvyyyyyyyxxnmo
41 14 oqnnmnnnmnnnvyyxMHHmo
42 14 ommmlmmmlmmmlvyNNMHHo
43 14 oqnnmnnnmnnNNNJJMHHGo
44 14 oqnnmnnnmnNNMMMMMHHGGo      | the belly, a px past the chest
45 14 oqnnmnnNNNMMMMMMMHHGGo
46 14 ommNNNNNMMMMMMMMMHHGGo
47 14 oNNMMMMMMMMMMMMMHHHGGo
48 14 oNNMMMMMMHHHHHMMHHHGGo
49 14 oNNMMMMMMHMMMMMMHHHGGo
50 15 oNNMMMMMHMMMMMMHHHGGo
51 17 oNNMMMMMMMMHHHGGo
52 18 oNMMMMMMHoHHHGGo
53-54 18 oNMMMMMHHoHHHGo
55 18 oNMMMMHHHoHHGGo
56 18 oHHHHHHGGoGGGGo
57 18 oZYYYYXXooXXXWo
58 18 oZYYYYXXXoXXXWoo
59 18 oZYYYYYXXXoXXXWWo
60 18 oZZYYYYYXXXoXXXWWo
61 18 oooooooooooooooooo
""")
HOLLIS_ARMS_E = R("""
39 20 lqqnnml
40 19 lqqnnnml
41 18 lqqnmnnml
42 17 lmmmllmml
43 16 lqqnmnnl
44 14 ooqqnmnnl
45 13 oqqnnmnnl
46 12 oqqnnnmnml
47 12 oqnnmmmll
48 12 ommllmmll
49 13 ooqqqnnl
50 15 o44332l
51 16 o3321o
52 17 oooo
""")
HOLLIS_HAT_W = R("""
13 21 ooooooooo
14 20 ooSSPPOOOLoo
15 19 oPSPPPOOOOOLLo
16 18 oPPPPPOOOOOOLLLo
17 17 oPPPPPOOOOOOLLLIo
18 17 oPPPPOOOOOOOLLLIo
19 15 oooPPPOOOOOOOLLLLIo
20 12 oooPPPPPOOOOOOOLLLLIIo
21 10 ooPPPOOOIIIIIIIIIIIIIIIo
22 10 oPOOOLLLoooooooooooooooo
23 11 oooooooo
""")
HOLLIS_HEAD_W = R("""
23 16 o222222CCCCCCCCCBo
24 16 o222222BCCCCCCCCBo
25 16 oBBBBB33BCCCCCCCBo
26 16 o4333333BCCCCCCBBo
27 16 o3ooo333533CCCCBo
28 16 o3giw333523CCCBBo
29 15 o33iiw335523CCCBo
30 14 o432223355555BBBo
31 15 o2233355555522o
32 14 o66665355655552o
33 13 o556666655555555o
34 13 o555%%556666555o
35 13 o56555556666655o
36 13 o66555666666555o
37 13 o6655666665555o
38 13 o566566665555o
39 13 oo555665555oo
40 14 oo555555oo
41 16 oooooo
""")
HOLLIS_BODY_W = R("""
34 28 ooo
35 26 yyyxxo
36 25 yyyyyxxo
37 25 yyyyyyxo
38 25 yyyyyyyxoo
39 14 oqvvyyyyyyyyyyynnnmmo
40 14 oqnvvyyyyyyyxxnnmnnmo
41 14 oqNNMvyyxnnnmnnnmnnmo
42 14 oNNNMMvylmmmlmmmlmmmo
43 14 oNNNMJJMMMnnmnnnmnnmo
44 13 oNNNMMMMMMMMnmnnnmnnmo
45 13 oNNNMMMMMMMMMMMnnmnnmo
46 13 oNNNMMMMMMMMMMMMHHHmmo
47 13 oNNNMMMMMMMMMMMMHHHGGo
48 13 oNNNMMMHHHHHMMMMHHHGGo
49 13 oNNNMMMMMMMHMMMMHHHGGo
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
""")
HOLLIS_ARMS_W = R("""
39 22 lqqnnml
40 22 lqqnnnml
41 22 lqnnmnnml
42 23 lmmllmmml
43 25 lnnmnnml
44 26 lqnmnnmoo
45 27 lqnnmnnmo
46 27 lqnnmnnmmo
47 28 lqnnmmnmo
48 28 lmmllmmmo
49 28 lqqnnmoo
50 27 l43322o
51 27 o3221o
52 28 oooo
""")

# ==================================================================================================================
# SILAS CRANE. The bowed line: a lean man with his head forward and his hands deep in his pockets, a wide flat cap, a grey
# scarf with one end hanging, a long dark green coat widening to the hem. A day's stubble, brows down at the outer ends.
# ==================================================================================================================
SILAS_HAT_S = R("""
14 19 oooooooooo
15 16 oooPPPOOOOLLLooo
16 14 ooPPPPOOOOOOOLLLLIoo
17 13 oPPPPPOOOOOOOOLLLLLLIo
18 13 oPPPPOOOOOOOOOOLLLLIIo
19 13 ooIIIILLLLLLLLLLIIIIoo        | the crown sags over the peak
20 13 oooSSSPPPPPPPPOOOOOooo        | the peak, narrower than the crown and lit
21 15 oPPPPPPOOOOOOOOLLo
22 16 oooooooooooooooo
""")
SILAS_HEAD_S = R("""
21 13 oB 33 Bo
22 14 oB 32 Bo
23 14 oB2222222222222222Bo
24 14 oB33BBBB33333BBBB2Bo
25 14 oB3B3333333333333BBo          | the brows' outer ends hang a row
26 13 o2B33oooo33333oooo2B2o
27 13 o2B33owgiw333wgiwo2B1o
28 13 o20333wiiw333wiiw2001o
29 14 o003222233322222200o          | the bags under his eyes
30 15 o0033333222333300o            | the cheeks' skin lower at the sides than under the nose (no smile)
31 15 o0033300000003300o            | stubble: the upper lip, the jaw, the chin
32 16 o03000000000000o
33 16 o00000pppp00000o              | the mouth, level
34 17 o000000000000o
35 18 oo00000000oo
36 20 oooooooo
""")
SILAS_BODY_S = R("""
36 16 oout 28 tsoo
37 15 ouutttttttttttssro
38 14 ouutttttttttttsssrro
39 14 oosssssssssssrrrrroo
40 15 oqoooooooooooooomo            | the shoulders slope: a px in under the scarf
41 14 oqqnnnnnnnlnnmmmmmlo
42-47 14 oqnlnnnnnnlnnmmlmmlo
48 14 ollllnnnnnlnnmmllllo          | the cuffs, a sliver of wrist, the pockets
49 14 o432lnnnnnlnnmml321o
50 14 oollllnnnnlnnmlllloo
51 15 oqnnnnnnnlnnmmmmlo
52 15 oqqnnnnnnlnnnmmmlo
53 14 oqqnnnnnnnlnnnmmmmlo
54 14 oqqnnmnnnnonnmmlmmlo
55 14 oqqnnmnnnoHonmmlmmlo
56 13 oqqnnmnnnnoHonnmmlmmlo
57 13 ommmmmmmmmoHommmmmlllo
58 13 oooooooooooooooooooooo
59 16 oZYYXXo 25 oYXXWWo
60 15 oZYYYXXo 25 oYXXXWWo
61 15 oooooooo 25 oooooooo
""")
SILAS_ARMS_S = R("""
40-42 26 ottso                      | the scarf's end, off the middle: it is no tie
43 26 osrro
44 26 ottso
45 26 osrro
46 26 ottso
47 26 ooooo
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
22 15 oooooooooooooooooo
""")
SILAS_HEAD_N = R("""
22 14 oC 32 Bo
23 14 oCCCCCCCCCCCCCCCBBBo
24-25 14 oDCCCCCCCCCCCCCCBBBo
26 13 o2BCCCCCCCCCCCCCCBBB2o
27 13 o2BCCCCCCCCCCCCCCBBB1o
28 13 o20BCCCCCCCCCCCCBBB01o
29 14 oo0BCCCCCCCCCCBBB0oo
30 15 o0BCCCCCCCCCCBBB0o
31 15 o00BBCCCCCCBBBB00o
32-33 16 o02222222222110o
34 16 o02222222221110o
""")
SILAS_BODY_N = R("""
35 16 oouuutttttttssoo
36 15 ouuutttttttttsssro
37 14 ouuttttttttttssssrro
38 14 ouutttttttttttsssrro
39 14 oossssssssssssrrrroo
40 15 oqoooooooooooooomo
41 14 oqqnnnnnnnmnnmmmmmlo
42-48 14 oqnlnnnnnnmnnmmlmmlo
49 14 oqnollllllllllllomlo          | the half belt
50 14 ooolnnnnnnmnnmmllooo
51 15 oqnnnnnnnmnnmmmmlo
52 15 oqqnnnnnnmnnnmmmlo
53 14 oqqnnnnnnnmnnnmmmmlo
54-55 14 oqqnnmnnnnonnmmlmmlo          | the vent
56 13 oqqnnmnnnnnonnnmmlmmlo
57 13 ommmmmmmmmmommmmmmlllo
58 13 oooooooooooooooooooooo
59 16 oZYYXXo 25 oYXXWWo
60 15 oZYYYXXo 25 oYXXXWWo
61 15 oooooooo 25 oooooooo
""")
SILAS_HAT_E = R("""
15 22 oooooooooo
16 18 ooooPPPOOOOOLLoo
17 16 ooPPPPOOOOOOOLLLLoo
18 15 oPPPPOOOOOOOOOLLLLIoo
19 15 oPPPOOOOOOOOOLLLLLIPPoo
20 15 ooOOOOOOOLLLLLLIIIPPPPOo
21 16 ooIIIIIIIIIIIIoooOOLLLo
22 17 oooooooooooooo 33 ooooo
""")
SILAS_HEAD_E = R("""
22 17 oooooooooooooooooo
23 17 oCCCCCCCB22222222o
24 17 oDCCCCCCB333BBBB3o
25 17 oDCCCCCB333B33333o
26 18 oCCCCB333333ooo3o
27 18 oBCCCB323333wgi3o
28 19 oBCCB233333wii33o
29 20 oBBB003332223333o
30 21 o0000033333322o
31 21 o200000330000o
32 22 o000000000ppo
33 22 o00000000000o
34 22 o1100000000o
35 22 o1112ooooooo
""")
SILAS_BODY_E = R("""
34 19 ooo
35 18 ouutt
36 17 ouuttttttttssro
37 16 ouutttttttttssrro
38 16 ouuttttttttsssrro
39 15 ooosssttttttssrrroo
40 15 oqqqooooooooonmlo
41-45 14 oqqqnnnnnnnmmmmmlo         | the bowed back
46-48 15 oqqqnnnnnnmmmmmlo
49-50 15 oqqnnnnnnnmmmmmlo
51-53 15 oqqnnnnnnnnmmmmmlo
54-55 14 oqqnnnnnnnnnmmmmmllo
56 13 oqqnnnnmnnnnnmmmmmllo
57 13 ommmmmmmmmmmmlllllllo
58 13 ooooooooooooooooooooo
59 18 oZYYXXWWoo
60 18 oZYYYXXXXWWo
61 18 oooooooooooo
""")
SILAS_ARMS_E = R("""
40 27 ottso
41 27 ottso
42 19 lqqnnl 27 osrro
43 18 lqqnnml 27 ottso
44 18 lqqnnml 27 osrro
45 18 lqqnnml 27 ooooo
46 18 lqqnnml
47 19 lqqnnml
48 20 lllllll
49 21 l4332l
50 21 lllllll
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
22 14 oooooooooooooooooo
23 14 o22222222BCCCCCCBo
24 14 o3BBBB333BCCCCCCBo
25 14 o43333B333BCCCCCBo
26 14 o3ooo333333BCCCBo
27 14 o3giw333323BCCCBo
28 13 o33iiw333332BCCBo
29 12 o433322233300BBBo
30 13 o2233333300000o
31 14 o000033000002o
32 14 opp000000000o
33 14 o00000000000o
34 15 o0000000011o
35 15 oooooooo211o
""")
SILAS_BODY_W = R("""
34 26 ooo
35 25 ttsro
36 17 ouuttttttttssro
37 16 ouutttttttttssrro
38 16 ouuttttttttsssrro
39 15 oouuttttttssssrrroo
40 17 oqnooooooooonmmlo
41-45 17 oqqqnnnnnnnmmmmmlo
46-50 17 oqqqnnnnnnmmmmmlo
51-53 16 oqqqnnnnnnnmmmmmlo
54-55 15 oqqqnnnnnnnnmmmmmllo
56 15 oqqqnnnnmnnnnmmmmmllo
57 15 ommmmmmmmmmmmlllllllo
58 15 ooooooooooooooooooooo
59 20 oZYYXXWWWo
60 18 ooZYYYXXXWWo
61 18 oooooooooooo
""")
SILAS_ARMS_W = R("""
40 17 ottso
41 17 ottso
42 17 osrro 24 lqnnml
43 17 ottso 24 lqnnmml
44 17 osrro 24 lqnnmml
45 17 ooooo 24 lqnnmml
46 24 lqnnmml
47 23 lqnnmml
48 22 lllllll
49 22 l4321l
50 21 lllllll
""")


# ---- the blink ---------------------------------------------------------------------------------------------------
# pasted over the resting frame: the lid down in the skin's shade, the lashes one solid stroke on the eye's lowest row, so
# a shut eye is not a missing one. Hale's stay lit inside his rims (a shaded lid in a dark frame reads as a red eye). Nothing facing N
_BLINK_S = """
27 18 3333 27 3333
28 18 o2222 26 2222o
29 19 oooo 26 oooo
"""
BLINK = {
    'man': {'S': R(_BLINK_S), 'E': R("27 28 333\n28 28 222\n29 28 ooo"), 'W': R("27 18 333\n28 18 222\n29 18 ooo")},
    'hollis': {'S': R(_BLINK_S), 'E': R("27 28 333\n28 28 222\n29 28 ooo"), 'W': R("27 18 333\n28 18 222\n29 18 ooo")},
    'hale': {'S': R("26 18 3333 27 3333\n27 18 3333 27 3333\n28 18 oooo 27 oooo"),
             'E': R("26 28 333\n27 28 333\n28 28 ooo"), 'W': R("26 18 333\n27 18 333\n28 18 ooo")},
    'silas': {'S': R("26 18 3333 27 3333\n27 18 o2222 26 2222o\n28 19 oooo 26 oooo"),
              'E': R("26 30 333\n27 30 222\n28 30 ooo"), 'W': R("26 16 333\n27 16 222\n28 16 ooo")},
}


def figure(who):
    hat = lambda f: globals().get('%s_HAT_%s' % (who, f)) or globals()[who + '_HAT']
    return {f: [globals()[n] for n in ('%s_%s_%s' % (who, part, f) for part in ('BODY', 'ARMS', 'HEAD')) if n in globals()] + [hat(f)] for f in 'SENW'}


GRIDS = {'hale': figure('HALE'), 'hollis': figure('HOLLIS'), 'silas': figure('SILAS')}
