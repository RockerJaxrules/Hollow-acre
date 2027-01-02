"""odds_f.py: small things the third chapter goes looking for: Agnes's outhouse, the crop-watch platform in the deep corn, a stripe of wet paint across the road,
a leaf of corn, the clock on the town hall, and a coat buttoned on to a post.

1 art px = 1 game px, 32 px a pace, light from the upper left. Every shape is typed here; canvases and feet are the ones the valley already keeps for them.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import yard_f as Y
import yard3_f as W
import town_f as T
import street_f as S

Cv, M, OUT, poly = Y.Cv, Y.M, Y.OUT, Y.poly
nz, grid, rect, ell = T.nz, T.grid, T.rect, T.ell
OAK, BRS, CRM, RED, IRN = T.OAK, T.BRS, T.CRM, T.RED, T.IRN
CLB, STN, PLM, HNT = S.CLB, T.STN, S.PLM, S.HNT
WTH = ['#33292b', '#51433f', '#716053', '#928069', '#b3a184', '#cfc0a0']                  # timber that has stood in the weather: grey over brown
PNT = ['#8f8f94', '#bfbdb6', '#e0dccb', '#f4f0e0', '#ffffff']                            # white paint
COT = ['#241a1c', '#3d2b28', '#5a4034', '#775642', '#947053', '#b08d6b']                 # Grandpa's coat: brown wool
LEF = ['#243a24', '#3c5a2c', '#5c7c38', '#86a04a', '#b4c26a']                          # a leaf of corn


OW, OH, OX, OF = 43, 85, 21, 81


def outhouse(open_=False):
    """Agnes's outhouse: her house's boards, her shingles, the same blue on its door, and a star cut in it where other people cut a moon. open_: the door back on its
    hinges, a bench with a lid, and the iron press she can't lift. Canvas 43 x 85, foot (21, 81)"""
    w, h, cx = OW, OH, OX
    c = Cv(w, h)
    ys, xs = grid(w, h)
    half, fall, ay = 20, 15, 23
    wall = rect(w, h, 5, 26, 37, OF - 3) & (ys > ay + S.slope(np.abs(xs - cx), half, fall))
    S.boards(c, wall, CLB, 41)
    Y.drop(c, wall & (ys < ay + 6 + S.slope(np.abs(xs - cx), half, fall) + 3), [CLB], 1)
    Y.drop(c, wall & (xs > 32), [CLB], 1)
    c.r(5, 40, 6, OF - 3, CRM[4], wall)
    c.r(7, 40, 7, OF - 3, CRM[1], wall)
    c.r(35, 40, 37, OF - 3, CRM[1], wall)
    c.r(5, OF - 3, 37, OF, STN[2])                                                                     # it stands on stones
    for x, e in ((5, 13), (15, 24), (26, 37)):
        c.r(x, OF - 3, e, OF - 3, STN[4])
        c.r(e, OF - 3, e, OF, STN[0])
    c.box(9, 36, 33, OF - 3, CRM[2])                                                                    # the frame
    c.r(10, 37, 32, 37, CRM[4])
    c.r(10, 37, 10, OF - 4, CRM[4])
    c.r(32, 38, 32, OF - 4, CRM[1])
    if open_:
        c.box(12, 39, 30, OF - 3, '#1c1720')
        c.r(13, 40, 29, OF - 4, '#2a222a')
        for x in (17, 21, 25):
            c.r(x, 40, x, 62, '#221b24')
        c.r(13, 58, 29, 60, OAK[2])                                                                       # the bench, with a pot of dry flowers where the seat was
        c.r(13, 58, 29, 58, OAK[4])
        c.r(13, 61, 29, 70, OAK[1])
        c.grid(14, 58, "ooooooooooooo.\nojjjjjjjjjjio.\nooooookkooooo.\n.....okho.....\n.oooookkooooo.\n.ojjjjjjjjjio.\n.ojooookkooio.\n.oj.oiiiiioio.\n.ojoooooooooo.\n.ojowwowwowio.\n.ojowvowvowio.\n.ojowvowvowio.\n.ojowvowvowio.\n.ojooooooooio.\noooooooooooooo\nojjjjjjjjjjjio\noiiiiiiiiiiiio\nooo........ooo", {'o': '#14121a', 'j': IRN[3], 'i': IRN[1], 'k': IRN[4], 'h': IRN[2], 'w': OAK[4], 'v': OAK[3]})      # the press: a screw, a plate, a slatted tub, a tray
        c.box(28, 40, 32, OF - 2, HNT[1])                                                                  # the door, folded back: its edge
        c.r(29, 41, 29, OF - 3, HNT[3])
    else:
        c.box(12, 39, 30, OF - 3, HNT[2])
        for x in (16, 21, 26):
            c.r(x, 40, x, OF - 4, HNT[1])
            c.r(x + 1, 40, x + 1, OF - 4, M(HNT[2], HNT[3], .55))
        c.r(13, 40, 29, 40, HNT[3])
        c.r(13, 40, 13, OF - 4, HNT[3])
        c.r(29, 41, 29, OF - 4, HNT[1])
        for y in (55, 71):                                                                                  # two ledges across it
            c.r(13, y, 29, y + 3, HNT[2])
            c.r(13, y, 29, y, HNT[3])
            c.r(13, y + 4, 29, y + 4, HNT[0])
        c.grid(18, 44, "...o...\n..ooo..\nooooooo\n.ooooo.\n..ooo..\n.oo.oo.\n.o...o.", {'o': '#15131c'})                         # the star
        c.px(19, 51, HNT[4])
        c.px(23, 51, HNT[4])
        for y in (43, 73):
            c.r(12, y, 16, y + 1, IRN[1])
            c.r(12, y, 16, y, IRN[2])
        c.r(27, 60, 28, 65, OUT)                                                                              # its handle, worn
        c.r(27, 60, 27, 64, BRS[2])
        c.px(27, 61, BRS[3])
    m = S.gable_roof(c, cx, ay, half, fall, 18, PLM, 43, step=6)
    S.rakes(c, cx, ay, half, fall, 3, CRM, PLM)
    W.ring_out(c)
    for (x, y, k) in ((3, 79, 0), (4, 77, 1), (6, 80, 0), (34, 79, 0), (36, 77, 1), (38, 80, 0), (8, 80, 1), (32, 80, 1)):
        c.r(x, y, x, min(h - 1, y + 3), ('#3f5a2c', '#6c8a3e')[k])
    return c


PW, PH, PX, PF = 124, 150, 62, 146
DECK = PF - 88                                                                               # where whoever is up there stands
LADDER = (72, 89)


def platform():
    """the crop-watch platform: a deck on four legs, taller than the corn, with a rail round three sides, a bench for two and a ladder up the front of it. Somebody
    has cut two sets of letters under the rail. Canvas 124 x 150, foot (62, 146); the deck is 88 px over the foot"""
    w, h = PW, PH
    c = Cv(w, h)
    ys, xs = grid(w, h)

    def post(x0, y0, x1, y1, wd, k):
        """a squared leg from (x0, y0) down to (x1, y1)"""
        q = poly(w, h, [(x0, y0), (x0 + wd, y0), (x1 + wd, y1), (x1, y1)])
        c.on(q, WTH[k])
        L = x0 + (x1 - x0) * (ys - y0) / max(1, y1 - y0)
        c.on(q & (xs < L + 1.6), WTH[k + 1])
        c.on(q & (xs > L + wd - 1.7), WTH[k - 1])
        return q

    def brace(x0, y0, x1, y1, wd, k):
        q = poly(w, h, [(x0, y0), (x1, y1), (x1, y1 + wd), (x0, y0 + wd)])
        q2 = poly(w, h, [(x0, y0 - 1), (x1, y1 - 1), (x1, y1 + wd + 1), (x0, y0 + wd + 1)])
        c.on(q2, OUT)
        c.on(q, WTH[k])
        L = y0 + (y1 - y0) * (xs - x0) / (x1 - x0)
        c.on(q & (ys < L + 1.2), WTH[k + 1])

    def lay(fn):
        t = Cv(w, h)
        nonlocal c
        keep = c
        c = t
        fn()
        W.ring_out(t)
        c = keep
        c.over(t)
    # behind: the far legs, in the shade of the deck
    lay(lambda: (post(28, 66, 24, 134, 6, 1), post(90, 66, 94, 134, 6, 1)))
    lay(lambda: brace(28, 108, 96, 108, 3, 1))
    # in front: near legs, their stones, the cross between them
    for x in (9, 105):
        c.box(x - 5, PF - 7, x + 14, PF + 1, STN[3])
        c.r(x - 3, PF - 5, x + 12, PF - 5, STN[5])
        c.r(x + 9, PF - 4, x + 12, PF - 1, STN[2])
        c.r(x - 3, PF - 1, x + 12, PF - 1, STN[1])
    brace(18, 82, 106, 128, 4, 1)
    brace(18, 128, 106, 82, 4, 2)
    lay(lambda: (post(12, 66, 9, PF - 5, 9, 3), post(103, 66, 106, PF - 5, 9, 2)))
    for (x, y) in ((15, 84), (14, 130), (108, 84), (109, 130), (61, 106)):                                      # bolts
        c.r(x - 1, y - 1, x + 1, y + 1, IRN[1])
        c.px(x - 1, y - 1, IRN[4])
    # the rail at the back, the bench against it
    def rail():
        for x in (6, 40, 79, 113):
            c.r(x, 25, x + 4, 52, WTH[3])
            c.r(x, 25, x, 52, WTH[4])
            c.r(x + 4, 25, x + 4, 52, WTH[1])
        c.r(5, 30, 118, 38, WTH[3])
        c.r(5, 30, 118, 30, WTH[4])
        c.r(5, 38, 118, 38, WTH[1])
        for (x, z) in ((10, 30), (84, 108)):
            c.r(x, 34, z, 34, WTH[2])
    lay(rail)

    def top():
        c.r(3, 21, 120, 25, WTH[4])
        c.r(3, 21, 120, 21, WTH[5])
        c.r(3, 25, 120, 25, WTH[2])
        for (a, z) in ((30, 44), (66, 80), (96, 105)):
            c.r(a, 23, z, 23, WTH[3])
    lay(top)
    # E.H. and, next to it, E.H., cut small in the board under the rail
    EH = "bbb...b.b..\nb.....b.b..\nbb....bbb..\nb.....b.b..\nbbb.b.b.b.b"
    for x in (47, 64):
        c.grid(x + 1, 33, EH, {'b': WTH[5]})
        c.grid(x, 32, EH, {'b': WTH[0]})
    # ---- the deck: seen from a little above
    def deck():
        dk = rect(w, h, 3, 50, 120, 65)
        c.on(dk, WTH[3])
        for i, y in enumerate((50, 54, 58, 62)):
            c.r(3, y, 120, y + 2, WTH[(4, 3, 4, 3)[i]])
            c.r(3, y, 120, y, M(WTH[4], WTH[5], .5))
            c.r(3, y + 3, 120, y + 3, WTH[1])
            for x in ((38, 88), (61, ), (24, 97), (52, 109))[i]:
                c.r(x, y, x, y + 3, WTH[1])
                for q in (-3, 3):
                    c.px(x + q, y + 1, WTH[1])
        c.r(3, 50, 120, 51, WTH[1])                                                                        # the rail's foot
        c.r(3, 66, 120, 73, WTH[2])                                                                       # the beam along its front
        c.r(3, 66, 120, 66, WTH[4])
        c.r(3, 72, 120, 73, WTH[1])
        for (a, z) in ((14, 40), (56, 66), (94, 112)):
            c.r(a, 69, z, 69, WTH[1])
    lay(deck)

    def seat():
        for x in (24, 56):
            c.r(x, 47, x + 3, 54, WTH[2])
            c.r(x, 47, x, 54, WTH[3])
        c.r(20, 43, 63, 47, WTH[4])
        c.r(20, 43, 63, 43, WTH[5])
        c.r(20, 47, 63, 47, WTH[2])
        c.r(34, 45, 48, 45, WTH[3])
    lay(seat)
    c.r(22, 56, 62, 57, WTH[1])
    # ---- the ladder: leans on the front of the deck, its tops standing over it
    a, z = LADDER

    def ladder():
        for x in (a, z - 2):
            c.r(x, 48, x + 2, PF - 2, WTH[4])
            c.r(x, 48, x, PF - 2, WTH[5])
            c.r(x + 2, 48, x + 2, PF - 2, WTH[2])
        for y in range(70, PF - 6, 10):
            c.r(a + 3, y, z - 3, y + 2, WTH[4])
            c.r(a + 3, y, z - 3, y, WTH[5])
            c.r(a + 3, y + 2, z - 3, y + 2, WTH[2])
            c.r(a + 6, y, z - 6, y, '#e6d9b8')                                                               # worn where feet go
    lay(ladder)
    return c


def stripe():
    """a line of white paint right across the road, put down by hand with a wide brush: thick where it was loaded, thin where it ran out, still wet. Lies flat.
    Canvas 14 x 116, foot (7, 58)"""
    w, h = 14, 116
    c = Cv(w, h)
    ys, xs = grid(w, h)
    n1, n2 = nz(w, h, 7, 61), nz(w, h, 7, 62)
    lo = 2.2 + 1.1 * n1[:, 2] + (np.sin(np.arange(h) * .11) > .55)                                          # its edges wander: nobody snapped a line first
    hi = 11.0 + 1.1 * n2[:, 9] + (np.sin(np.arange(h) * .09 + 2) > .6)
    k = (xs >= lo[:, None]) & (xs <= hi[:, None]) & (ys >= 2) & (ys <= h - 4)
    k &= ~((ys < 4) & ((xs < 4) | (xs > 9))) & ~((ys > h - 9) & ((xs * 5) % 7 > (h - 4 - ys)))                          # it starts square and ends ragged
    c.on(k, PNT[3])
    for x, a, b in ((4, 8, 30), (7, 14, 26), (9, 20, 49), (5, 40, 63), (8, 58, 78), (4, 70, 92), (6, 88, 104), (9, 84, 106), (4, 99, 108)):      # the bristles' tracks
        c.r(x, a, x, b, PNT[2], k)
    for x, a, b in ((5, 33, 38), (8, 51, 55), (6, 66, 69), (8, 93, 99), (5, 103, 107), (7, 100, 105)):                                       # where it was running out: the road, through it
        c.a[a:b, x] = 0
    e = k & ~np.roll(k, -1, 1)
    c.on(e & (c.a[..., 3] > 0), PNT[1])
    c.on(k & (ys == 2), PNT[2])
    for x, a, b in ((6, 6, 15), (5, 44, 52), (7, 72, 81)):                                                                       # and still wet
        c.r(x, a, x, b, PNT[4], k)
        c.r(x + 1, a + 1, x + 1, b - 3, PNT[4], k)
    for (x, y) in ((13, 20), (13, 21), (0, 47), (13, 71), (0, 92), (1, 93), (13, 99)):                                               # drips off the brush
        c.px(x, y, PNT[3])
    return c


def cornleaf():
    """a long green leaf, off a stalk that ought to have been dry a month ago. Canvas 26 x 9, foot (13, 6)"""
    c = Cv(26, 9)
    c.grid(0, 0, """
..........oooooooo........
......oooohhhhhggggoo.....
...ooohhhhyyyyyyhhgggoo...
.oohhyyyyyhhhgggyyyhhggoo.
ohyyyhhggggggddooooyyyhggo
ohhgggddddoooo....oooohhgo
.oggdooooo...........oogdo
..oooo.................ooo
""", {'o': '#1c2a18', 'd': LEF[1], 'g': LEF[2], 'h': LEF[3], 'y': '#dcdf9a'})
    return c


def clock():
    """the town hall's clock. It stopped at two. Canvas 25 x 25, foot at its middle"""
    c = Cv(25, 25)
    ys, xs = grid(25, 25)
    d = np.hypot(xs - 12, ys - 12)
    lit = xs + ys
    c.on(d < 12.5, OUT)
    c.on(d < 11.6, STN[3])                                                                                   # a stone ring
    c.on((d < 11.6) & (lit < 20), STN[5])
    c.on((d < 11.6) & (lit > 29), STN[2])
    c.on(d < 9.4, OUT)
    c.on(d < 8.7, '#f1e9d0')
    c.on((d < 8.7) & (lit > 29), '#d8cdac')
    c.on((d < 8.7) & (lit < 17), '#fcf7e6')
    for k in range(12):
        a = k * np.pi / 6
        c.px(int(round(12 + 7.4 * np.sin(a))), int(round(12 - 7.4 * np.cos(a))), OUT if k % 3 == 0 else '#9b8a72')
    c.r(12, 5, 12, 12, OUT)                                                                                  # twelve, and two
    c.r(11, 6, 11, 10, '#c9bd9c')
    for (x, y) in ((13, 11), (14, 11), (15, 10), (16, 10), (13, 12), (14, 12)):
        c.px(x, y, OUT)
    c.px(12, 12, RED[2])
    return c


def _coat(c, cx, y0, L, wide, seed=0):
    """a man's heavy coat with nobody in it: buttoned to the neck, its sleeves hanging. cx: the line of its buttons; y0: its collar; L: how long; wide: at the shoulder"""
    w, h = c.w, c.h
    ys, xs = grid(w, h)
    sh, y1 = wide / 2, y0 + L
    body = poly(w, h, [(cx - 4, y0 + 2), (cx + 4, y0 + 2), (cx + sh - 2, y0 + 7), (cx + sh - 3, y0 + L * .45), (cx + sh - 1, y1), (cx - sh + 1, y1), (cx - sh + 3, y0 + L * .45), (cx - sh + 2, y0 + 7)])
    c.on(body, COT[3])
    c.on(body & (xs < cx - sh * .45), COT[4])
    c.on(body & (xs > cx + sh * .35), COT[2])
    c.on(body & (xs > cx + sh * .72), COT[1])
    for x, a, k in ((cx - 5, .55, 2), (cx + 4, .62, 1), (cx - 2, .7, 2)):                                          # the skirts' folds
        c.r(int(x), int(y0 + L * a), int(x), y1 - 1, COT[k], body)
    c.r(0, y1 - 1, w, y1, COT[1], body)
    for s_ in (-1, 1):                                                                                          # the sleeves, a little out from it, and empty
        q = poly(w, h, [(cx + s_ * (sh - 4), y0 + 5), (cx + s_ * (sh + 1), y0 + 8), (cx + s_ * (sh + 3), y0 + L * .62), (cx + s_ * (sh - 1.5), y0 + L * .64)])
        c.on(Y.edge(q) | q, OUT)
        q = q & ~Y.edge(q)
        c.on(q, COT[4 if s_ < 0 else 2])
        c.on(q & (xs < cx + s_ * (sh - .5) - 1) if s_ < 0 else q & (xs > cx + sh + .5), COT[5 if s_ < 0 else 1])
        yb = int(y0 + L * .62)
        c.r(0, yb - 4, w, yb - 4, COT[1], q)                                                                     # a cuff
    c.r(cx, y0 + 5, cx, y1 - 1, COT[1])
    for y in range(y0 + 10, int(y0 + L * .62), 5):                                                                  # buttoned, every one
        c.r(cx - 2, y, cx - 1, y + 1, BRS[2])
        c.px(cx - 2, y, BRS[3])
        c.px(cx - 1, y + 1, BRS[0])
    yp = int(y0 + L * .6)
    for s_ in (-1, 1):                                                                                          # pockets
        x = cx + (-8 if s_ < 0 else 3)
        c.r(x, yp, x + 5, yp + 2, COT[4 if s_ < 0 else 2], body)
        c.r(x, yp + 3, x + 5, yp + 3, COT[1], body)
    c.grid(cx - 5, y0 - 2, "oo.......oo\nohooooooodo\nohhhododddo\nohhhhhddddo\n.ohhhhdddo.\n..ohhhddo..\n...oocoo...", {'o': OUT, 'h': COT[5], 'd': COT[3], 'c': COT[1]})        # its collar, stood up and shut under the chin
    c.r(cx - 1, y0 + 4, cx, y0 + 5, BRS[2])
    c.px(cx - 1, y0 + 4, BRS[3])


def coat_post():
    """Grandpa's coat on the last fence post, buttoned up to the neck. Canvas 34 x 54, foot (16, 51)"""
    c = Cv(34, 54)
    k = rect(34, 54, 12, 1, 20, 51)
    c.on(k, WTH[3])
    c.r(12, 1, 13, 51, WTH[4])
    c.r(18, 1, 20, 51, WTH[2])
    c.r(12, 1, 20, 1, WTH[5])
    c.r(15, 3, 15, 8, WTH[2])
    for y in (45, 48):
        c.r(16, y, 16, y + 2, WTH[1])
    W.ring_out(c)
    q = Cv(34, 54)
    _coat(q, 16, 8, 35, 22)
    W.ring_out(q)
    c.r(12, 45, 20, 46, WTH[1])
    c.over(q)
    for (x, y, g) in ((8, 50, 0), (9, 48, 1), (11, 51, 0), (21, 49, 1), (22, 50, 0), (24, 51, 1), (13, 51, 1), (19, 51, 0)):
        c.r(x, y, x, 53, ('#3f5a2c', '#6c8a3e')[g])
    return c


def coat_hook():
    """the same coat at home, on its hook by the door. Canvas 20 x 30, foot (9, 3): the hook"""
    c = Cv(20, 30)
    c.grid(1, 0, """
......oooooo......
.....oiooooio.....
.....ohhhhddo.....
...ooohhooddooo...
..ohhhohhoddoddo..
.ohhhhhohhddddddo.
.ohhmmmhohdmmmddo.
.ohhommmbbmmmoddo.
.ohhommmBbdmmoddo.
.ohhohmmmcmmdoddo.
.ohhohmmmcmmdoddo.
.ohhohmmbbmmdoddo.
.ohhohmmBbdmdoddo.
.ohhohmmmcmmdoddo.
.ohhohmmmcmmdoddo.
.ohhohmmbbmmdoddo.
.ohhohmmBbdmdoddo.
.occohmmmcmmdocco.
.ohhohhhmcdddoddo.
..ooocccmcccdooo..
...ohhmmmcmmddo...
...ohhmmmcmmddo...
...ohmdmmcmdmdo...
..ohhmdmmcmdmddo..
..ohhmdmmcmdmddo..
..ohhmdmmcmdmddo..
..occcccccccccco..
...oooooooooooo...
""", {'o': OUT, 'h': COT[4], 'm': COT[3], 'd': COT[2], 'c': COT[1], 'b': BRS[2], 'B': BRS[3], 'i': IRN[3]})
    return c


FEET = {'outhouse': (21, 81), 'outhouse_open': (21, 81), 'platform': (62, 146), 'stripe': (7, 58), 'cornleaf': (13, 6), 'clock': (12, 12), 'coat_post': (16, 51), 'coat_hook': (9, 3)}
MAKE = {'outhouse': outhouse, 'outhouse_open': lambda: outhouse(True), 'platform': platform, 'stripe': stripe, 'cornleaf': cornleaf, 'clock': clock, 'coat_post': coat_post, 'coat_hook': coat_hook}
