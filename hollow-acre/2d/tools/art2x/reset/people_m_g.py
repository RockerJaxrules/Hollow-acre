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

HALE = {f: [globals()['HALE_%s_%s' % (part, f)] for part in ('BODY', 'ARMS', 'HEAD')] + [HALE_HAT] for f in 'SENW'}
GRIDS = {'hale': HALE}
