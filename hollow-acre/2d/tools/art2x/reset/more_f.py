"""more_f.py: what the story still needs from places that are finished: the empty chair at the head of the Harvest Supper, Agnes's front door standing open, the
six tables when the Supper is put back, and nails on the forge's board that hold something (that one is in street3_f.py).

1 art px = 1 game px, 32 px a pace. Every shape is typed here. A picture that stands in for another one has its canvas and its foot, so the two can be swapped by name.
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
nz, grid, rect = T.nz, T.grid, T.rect
OAK, BRS, CRM, RED = T.OAK, T.BRS, T.CRM, T.RED
CUS = ['#33413a', '#4d6052', '#6c806a', '#92a284']                                          # the cushion: green once
CHW, CHH, CHX, CHF = 36, 60, 17, 54


# ---------------------------------------------------------------- the head of the table
def chair():
    """a high-backed chair from the side, its seat toward the right: it goes under the left end of the table. 24 px wide. Canvas 36 x 60, foot (17, 54)"""
    w, h, FT = CHW, CHH, CHF
    c = Cv(w, h)
    back = lambda y: 9 - int(round(max(0, 40 - y) * .19))                                                 # how far it leans: at the seat x 9, at the top x 5
    for y in range(44, FT + 1):                                                                         # legs: the two at the back, then the two in front
        c.r(8 - (y - 44) // 5, y, 10 - (y - 44) // 5, y, OAK[2])
        c.px(8 - (y - 44) // 5, y, OAK[3])
        c.r(23, y, 25, y, OAK[2])
        c.px(23, y, OAK[3])
        c.px(25, y, OAK[1])
    c.r(11, 44, 13, 46, OAK[0])
    c.r(12, 49, 22, 50, OAK[1])                                                                          # a rail between them
    c.r(12, 49, 22, 49, OAK[2])
    for y in range(6, 33):                                                                              # the inside of the back, seen past the near post: it leans away from us
        x = back(y + 11) + 2
        c.r(x, y, x + 3, y, OAK[4])
        c.px(x + 3, y, OAK[3])
        c.px(x, y, OAK[5])
    for y in range(8, 33):                                                                              # a line of shade where the board is let into the post
        c.px(back(y + 11) + 3, y, OAK[2] if y > 15 else OAK[3])
    for y in range(17, 44):                                                                             # the near post
        x = back(y)
        c.r(x, y, x + 2, y, OAK[2])
        c.px(x, y, OAK[3])
        c.px(x + 2, y, OAK[1])
    x = back(6)
    c.r(x, 4, x + 5, 5, OAK[5])                                                                          # the top rail, running away from us
    for y in range(6, 17):
        q = back(y)
        c.r(q, y, q + 2, y, OAK[5])
        c.px(q + 2, y, OAK[4])
    c.r(12, 31, 26, 40, OAK[4])                                                                          # the seat
    c.r(12, 31, 26, 31, OAK[5])
    c.r(12, 41, 26, 43, OAK[2])
    c.r(12, 43, 26, 43, OAK[1])
    c.r(13, 32, 25, 38, CUS[2])                                                                          # and its cushion: nobody has sat the shape out of it
    c.r(13, 32, 24, 33, CUS[3])
    c.r(13, 39, 25, 39, CUS[0])
    c.r(25, 33, 25, 38, CUS[1])
    c.r(18, 35, 19, 35, CUS[0])
    c.r(12, 32, 12, 40, OAK[2])                                                                          # in the shade of the back
    Y.tidy(c, [c], 6)
    W.ring_out(c)
    return c


FULL = ("""
...ooooo...
.oohggmhoo.
ohggmmnmheo
ohgpqmnmneo
ohppqqnnheo
.oehqqeeeo.
...ooooo...
""", {'o': '#6c7681', 'e': '#c3cbcc', 'h': '#ffffff', 'g': '#5f8a3c', 'm': '#a8552f', 'n': '#743420', 'p': '#ffe9a0', 'q': '#e0b050'})                # beans, meat, potatoes
GLASS = (".aaa.\naohoa\nahwba\n.wwb.\n.wwb.\n.wbb.\n.bbb.", {'a': '#cfe0e2', 'o': '#93adb4', 'h': '#ffffff', 'w': '#c8823a', 'b': '#9a5a28'})          # cider
LOAF = ("""
...oooooo......
.oowwwwwwooo...
owwwwwwwwwobbo.
owrrrrrrrrvobcbo
owwwwwwwwwvobbbo
owwwwwwwwvvobcco
orrrrrrrrrrobcdo
owwwwwwwvvvodddo
.owuowwuowuooo.
""", {'o': OUT, 'w': '#fffaf0', 'v': '#dcd2c4', 'u': '#b3a698', 'r': RED[3], 'b': '#dfa75c', 'c': '#b87838', 'd': '#8a5228'})                    # a loaf under a cloth, its end showing
HEAD = (2, True)                                                                                        # the table at (145.5, 45.61): the third cloth, its second spread


def headed(state='laid', after=False):
    """the head's table: at its left end, where nobody sits, a full plate, a glass and a loaf under a cloth. after: Ida has carried the plate and the loaf away, and the glass is still there"""
    v, two = HEAD
    keep = T.SPREAD
    mine = [list(q) for q in keep]
    mine[v][two] = tuple(q for q in keep[v][two] if q[0] not in ('pie', 'cheese'))
    T.SPREAD = tuple(tuple(q) for q in mine)
    try:
        c = T.table(state, v, False, two)
    finally:
        T.SPREAD = keep
    K = T.CLOTH[v][0]
    g, P = GLASS
    c.r(28, 40, 31, 40, K[0])
    c.grid(27, 33, g, P)
    if not after:
        c.r(17, 37, 25, 37, K[0])
        c.r(25, 33, 26, 36, K[0])
        c.grid(15, 30, *FULL)
        c.r(42, 39, 56, 39, K[0])
        c.grid(40, 30, *LOAF)
    return c


# ---------------------------------------------------------------- Agnes's front door, open
HAL = ['#1c1520', '#33262f', '#4c3a40', '#6a5353', '#8b7068']                                 # her hall by day, out of the sun
HDK = ['#0e0b14', '#17121e', '#221a26', '#30262e', '#443640']                                 # and at dusk
ROOM = ('#a9b9be', '#c6d0ca', '#b46a74')                                                    # the paper in the room at the end: pale blue, with roses
NVY = ('#1c2744', '#33446c', '#5f73a0')
DOX, DOY, DOW, DOH = S.ADX - 13, 162, 27, 50                                                 # the opening, inside its frame


def doorway(state='day'):
    """what's seen through her front door when it stands open. day: down the hall into the room at its end, that door open too: a small bed, made, a school coat on a low
    hook, a lamp on the sill. dusk: the hall dark, that door shut, and light under it. The door's own area and nothing else, on the house's canvas"""
    c = Cv(S.AW, S.AH)
    D = Cv(DOW, DOH)
    day = state == 'day'
    H = HAL if day else HDK
    ys, xs = grid(DOW, DOH)
    D.r(0, 0, 26, 49, H[2])
    D.r(0, 0, 26, 2, H[1])
    D.on(poly(DOW, DOH, [(23, 0), (27, 0), (27, 44), (23, 37)]), H[3] if day else H[2])                         # the wall on the right, and two photographs
    D.on((xs == 23) & (ys < 37), H[1])
    for y in (11, 20):
        D.r(24, y, 25, y + 5, H[0])
        D.px(24, y, BRS[2] if day else H[4])
    fl = poly(DOW, DOH, [(4, 37), (23, 37), (27, 44), (27, 50), (0, 50), (0, 44)])                               # the boards, and a runner down the middle
    D.on(fl, OAK[2] if day else H[1])
    D.on(fl & ((xs + (49 - ys) // 4) % 6 == 0), OAK[1] if day else H[0])
    ru = poly(DOW, DOH, [(10, 37), (20, 37), (23, 50), (7, 50)])
    D.on(ru, RED[1] if day else '#2a1a22')
    D.on(ru & (xs - (ys - 37) * .23 > 18.2), M(RED[0], RED[1], .5) if day else H[1])
    if day:                                                                                             # what sun gets over the step
        D.on(fl & (ys >= 45), OAK[4])
        D.on(fl & (ys >= 45) & ((xs + (49 - ys) // 4) % 6 == 0), OAK[2])
        D.on(ru & (ys >= 45), RED[2])
    x0, x1, y0, y1 = 9, 20, 7, 36                                                                         # the door at the end of the hall
    D.r(x0 - 1, y0 - 1, x1 + 1, y1, CRM[2] if day else H[4])
    D.r(x1 + 1, y0 - 1, x1 + 1, y1, CRM[1] if day else H[3])
    D.r(x0, y0, x1, y1, OUT if day else H[0])
    if day:
        D.r(x0, y0, x1, 29, ROOM[0])
        D.r(x0, y0, x1, y0 + 1, M(ROOM[0], HAL[3], .4))
        for (x, y) in ((9, 10), (9, 16), (20, 9), (18, 12), (9, 22), (20, 27)):
            D.px(x, y, ROOM[2])
        D.r(11, 9, 17, 18, '#fbf6e6')                                                                     # the window, the day in it, and the lamp on the sill
        D.r(12, 10, 16, 16, '#d6ecf2')
        D.r(12, 10, 12, 16, '#f2f7f2')
        D.r(16, 10, 16, 15, '#f2f7f2')
        D.r(10, 18, 18, 18, CRM[1])
        D.r(14, 11, 14, 12, '#fff3c0')
        D.r(13, 13, 15, 15, '#ffc64e')
        D.px(14, 14, '#fff6cc')
        D.r(13, 16, 15, 17, '#a86a28')
        D.r(17, 20, 20, 20, CRM[2])                                                                       # the coat, on a hook at the height for it
        D.grid(17, 20, ".cb.\nabbn\nabbn\nabnn\nabnn\nabbn\nabbn", {'a': NVY[2], 'b': NVY[1], 'n': NVY[0], 'c': '#e8c070'})
        D.r(9, 30, 20, 36, OAK[5])                                                                        # the floor in there shines
        D.r(9, 33, 20, 33, OAK[4])
        D.r(9, 20, 9, 34, '#4a4a56')                                                                      # the bed: an iron head, the pillow plumped, the quilt pulled tight
        D.r(10, 23, 12, 25, '#ffffff')
        D.r(10, 25, 12, 25, '#cfd6da')
        for i in range(4):
            for j in range(4):
                D.r(12 + i, 24 + j * 2, 12 + i, 25 + j * 2, ('#c4d0de', '#7d92b6', '#f2eee2', '#c0707a')[(i + j * 3) % 4])
        D.r(10, 26, 11, 31, '#a5b4ca')
        D.r(10, 32, 16, 32, '#5b4a4a')
        D.px(16, 33, '#4a4a56')
        D.px(16, 23, '#4a4a56')
        D.r(16, 24, 16, 32, '#4a4a56')
    else:
        D.r(x0 + 1, y0, x1 - 1, y1 - 1, H[3])
        D.r(x0 + 1, y0, x0 + 1, y1 - 1, H[4])
        for (a, z) in ((y0 + 3, y0 + 11), (y0 + 14, y1 - 5)):
            for x in (x0 + 3, x0 + 7):
                D.r(x, a, x + 2, z, H[1])
                D.r(x, z, x + 2, z, H[4])
        D.r(x1 - 2, 21, x1 - 2, 22, BRS[2])
        D.over(underdoor())
    lf = Cv(DOW, DOH)                                                                                      # the front door, swung in on its hinges at the left: her blue, side on
    p = poly(DOW, DOH, [(0, 0), (7, 4), (7, 44), (0, 50)])
    lf.on(p, S.HNT[2] if day else S.HNT[1])
    lf.on(p & (xs == 0), S.HNT[1] if day else S.HNT[0])
    lf.r(2, 7, 4, 20, OUT)
    lf.r(3, 8, 3, 19, CRM[2] if day else S.DIM[0])
    lf.r(2, 25, 4, 41, S.HNT[1] if day else S.HNT[0])
    lf.r(4, 26, 4, 41, S.HNT[3] if day else S.HNT[2])
    lf.on(p & (xs == 6), S.HNT[4] if day else S.HNT[2])                                                      # the edge of it, toward us
    lf.r(5, 25, 6, 26, BRS[3])
    D.over(lf)
    D.on(poly(DOW, DOH, [(7, 4), (8, 4), (8, 45), (7, 45)]) & ~lf.m, H[0])
    c.over(D, DOX, DOY)
    return c


def underdoor():
    """what gets out under the shut door, and through the crack at its side: the only light in her hall. On the opening's own small canvas"""
    D = Cv(DOW, DOH)
    D.r(10, 38, 19, 38, '#c07c3a')
    D.r(9, 39, 20, 39, '#8a5630')
    D.r(9, 40, 20, 41, '#5c3a28')
    D.r(8, 42, 21, 44, '#3c2824')
    D.r(9, 36, 20, 36, '#ffd688')
    D.r(12, 36, 17, 36, '#fff0be')
    D.r(9, 37, 20, 37, '#e2963f')
    for (y, q) in ((14, 1), (16, 4), (24, 6), (32, 2)):
        D.r(20, y, 20, y + q, '#b06c34')
    return D


def underdoor_fire():
    """the same on the house's canvas, only what burns: drawn again after the dark"""
    c = Cv(S.AW, S.AH)
    u = underdoor()
    k = np.zeros_like(u.m)
    k[36:39] = True
    u.a[~k] = 0
    c.over(u, DOX, DOY)
    return c


def agnes_open(state='day', lit_=False, lamp=True):
    """her house with its front door standing open. Nothing changes but the door"""
    c = S.agnes(lit_, lamp)
    q = Cv(c.w, c.h)
    q.over(c)
    q.over(doorway(state))
    return q


def burns_open():
    """what burns on it: everything that burns on the house but the glass of the door, and the light under the other one"""
    k = S.burns() & ~rect(S.AW, S.AH, 131, 166, 149, 182)
    return k | underdoor_fire().m


# ---------------------------------------------------------------- the Supper, put back
OIL = (['#1f2c26', '#2e4136', '#40594a', '#567260', '#7f9a82'], ['#2f1c1c', '#472a28', '#603a34', '#7c5044', '#a57c66'], ['#1f2636', '#2e394e', '#415066', '#5a6b80', '#8798a4'])
PLATE = ("""
...ooooo...
.oohhhhhoo.
ohhhhhhhheo
ohhheeeeeao
oheeaaaaeao
.oeeeeeaao.
...ooooo...
""", {'o': '#77828c', 'a': '#a3afb6', 'e': '#cdd4d4', 'h': '#f7f8f4'})                                                    # on its face, its foot up
TUMB = (".ooo.\nohhho\nahwba\nahwba\nawwba\n.aaa.", {'o': '#c4d8dc', 'h': '#ffffff', 'w': '#a9c3c8', 'b': '#7f9ca4', 'a': '#8fabb2'})              # and so is the glass
KNIFE = "h\nh\nh\nh\nh\nh\nk\nk\nk"


def oilcloth(stage=0, v=0, gap=False):
    """a table for the Supper under oilcloth, since they've put it back. stage 0: covered and no more; 1: plates; 2: and glasses; 3: and knives. Plates and glasses are set
    face down, as you do out of doors. gap: the place that isn't laid isn't laid on any day. Canvas and foot of T.table"""
    w, h, FT = 128, 76, 70
    legs = T.table('bare', 1)
    legs.a[:52] = 0                                                                                       # of the table itself only the trestles show
    c = Cv(w, h)
    ys, xs = grid(w, h)
    K = OIL[v]
    cl = rect(w, h, 7, 16, 120, 49)
    c.on(cl, K[2])
    c.on(cl & (xs + (ys - 16) * .6 > 92), M(K[1], K[2], .45))
    sh = xs * .5 + ys                                                                                    # the sky on it: it's waxed
    c.on(cl & (np.abs(sh - (48, 60, 54)[v]) < 5 + nz(w, h, 9, 80 + v) * 1.5), K[3])
    for x in ((34, 63, 92), (29, 60, 90), (38, 66, 95))[v]:                                                  # it came out of a drawer: the folds are still in it
        c.on(cl & (xs == x), M(K[1], K[2], .45))
        c.on(cl & (xs == x + 1), M(K[2], K[3], .4))
    c.on(cl & (ys == 32), M(K[1], K[2], .45))
    c.on(cl & (ys == 16), K[3])
    c.on(cl & (xs == 7), K[3])
    hang = np.zeros_like(cl)
    for x in range(7, 121):                                                                              # stiff: it hangs in flat faces, and sticks out at the corners
        t = (x - 7 + v * 5) % 23 / 23
        hang[50:50 + 11 + int(round(2.2 * abs(t - .5) * 2)) + (2 if x < 12 or x > 115 else 0), x] = True
    c.on(hang, K[1])
    f = (xs - 7 + v * 5) % 23
    c.on(hang & (f < 8), M(K[1], K[2], .55))
    c.on(hang & (f > 17), K[0])
    c.on(hang & (ys == 50), K[4])
    c.on(hang & ~np.roll(hang, -1, 0), K[0])
    for (x, y) in ((10, 28), (110, 30)):                                                                   # a stone at each end
        c.r(x + 1, y + 7, x + 9, y + 7, K[0])
        c.grid(x, y, "..oooo..\n.ohhhso.\nohhssssd\nohsssddd\nosssdddd\n.odddddo\n..ooooo.", {'o': OUT, 'h': '#c9c5ba', 's': '#9c978f', 'd': '#6d6865'})
    if stage:
        for i, x in enumerate(T.PLACES):
            for (py, u) in ((20, 0), (40, 3)):
                if gap and u and i == 1:
                    continue
                q = x + u + 4
                c.r(q + 3, py + 7, q + 10, py + 7, K[0])
                c.r(q + 10, py + 3, q + 11, py + 6, K[0])
                c.grid(q, py, *PLATE)
                if stage > 1:
                    c.r(q + 13, py + 3, q + 17, py + 3, K[0])
                    c.grid(q + 12, py - 3, *TUMB)
                if stage > 2:
                    c.r(q - 2, py, q - 2, py + 8, K[0])
                    c.grid(q - 3, py - 1, KNIFE, {'h': '#f2f6f6', 'k': '#17100f'})
    Y.tidy(c, [c], 5)
    W.ring_out(c)
    legs.over(c)
    return legs
