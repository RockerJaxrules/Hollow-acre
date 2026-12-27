"""garage_f.py: Pruitt's garage from inside. Hollis has the bench, Wes sweeps, and the sheriff's old cruiser has been up on its blocks for longer than anybody says.

15 paces by 9. roomkit_f.py gives the beam, the side walls and the floor's joints; every piece of furniture and everything on the wall is drawn here by itself: its own
silhouette, its own iron, wood or enamel, its own wear. Light from the upper left.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import roomkit_f as K
import street2_f as ST2

Cv, M, OUT, grid, rect, ell, poly, say = K.Cv, K.M, K.OUT, K.grid, K.rect, K.ell, K.poly, K.say
BRS = K.BRS
FLOORC = '#6f6b6a'
CON = ['#3f3b3f', '#575356', '#6f6b6a', '#86807a', '#a29a8c']                                 # the floor
STL = ['#1f222b', '#363c48', '#525b68', '#76828c', '#a3aeb1', '#d6ddd8']                       # bare steel
OAK = ['#2f1d17', '#4d3123', '#6e4a31', '#906642', '#b28757', '#d3ae78']                       # the bench: oak, oiled black at its edges
RUB = ['#15141a', '#24232b', '#35333c', '#4b4851', '#6a6670']
PAP = ['#a09478', '#c6b994', '#ded3b0', '#f0e8cc']
WP, DP, DOOR, WIN = 15, 9, 7.5, (4.2, 9.6)


def bar(c, p, q, w, a, b=None, d=None):
    """a straight bar from p to q, w px thick, outlined; a its colour, b its lit edge, d its far edge"""
    n = max(abs(q[0] - p[0]), abs(q[1] - p[1]), 1)
    flat = abs(q[0] - p[0]) > abs(q[1] - p[1])
    P = [(int(round(p[0] + (q[0] - p[0]) * t / n)), int(round(p[1] + (q[1] - p[1]) * t / n))) for t in range(n + 1)]
    for x, y in P:
        c.r(x - (0 if flat else 1), y - (1 if flat else 0), x + (0 if flat else w), y + (w if flat else 0), OUT)
    for x, y in P:
        for i in range(w):
            c.px(x + (0 if flat else i), y + (i if flat else 0), b if b and i == 0 else d if d and i == w - 1 and w > 1 else a)


def disc(c, x, y, rx, ry, col, line=OUT):
    if line:
        c.on(ell(c.w, c.h, x, y, rx + 1.25, ry + 1.25), line)                                        # (.25: no nipple at the four ends)
    c.on(ell(c.w, c.h, x, y, rx + .25, ry + .25), col)


def hang(c, w, x, y, s=.66, foot=98):
    """what hangs on a wall, and its thin shade down and to the right"""
    a = np.zeros((c.h, c.w), bool)
    a[y:y + w.h, x:x + w.w] = w.m
    k = np.zeros_like(a)
    k[2:, 2:] = a[:-2, :-2]
    k[foot:] = False
    K.shades(c, k & ~a, s, '#1e1518')
    c.over(w, x, y)


# ---------------------------------------------------------------- his bench
def bench():
    """Hollis's workbench: three oak planks on fence posts, black with thirty years of sump oil, a vice on its left end, a drawer that never shuts, a carburettor in pieces on
    last week's paper. Canvas 104 x 88, foot (54, 82)"""
    c = Cv(104, 88)
    F = 82
    # the back legs, in the shade under it
    for x in (22, 82):
        c.box(x, 50, x + 6, F - 7, OAK[1])
        c.r(x + 1, 51, x + 1, F - 8, OAK[2])
    c.r(16, 50, 92, 60, '#1c1316')                                                                      # the dark beneath
    # the shelf below: two boards that don't quite meet
    c.r(10, 65, 97, 73, OUT)
    c.r(11, 66, 96, 68, OAK[2])
    c.r(11, 66, 96, 66, OAK[3])
    c.r(11, 69, 96, 69, OAK[0])
    c.r(11, 70, 96, 72, OAK[1])
    c.r(12, 70, 95, 70, OAK[2])
    # on it: a gearbox case, a box of odd bolts, a tin with a brush stuck in it for good
    g = poly(104, 88, [(24, 66), (24, 56), (28, 52), (37, 52), (40, 55), (47, 55), (49, 58), (49, 66)])
    c.on(g, OUT)
    g = poly(104, 88, [(25, 65), (25, 57), (29, 53), (36, 53), (39, 56), (46, 56), (48, 59), (48, 65)])
    c.on(g, STL[2])
    c.r(26, 57, 27, 64, STL[4])
    c.r(29, 53, 36, 53, STL[4])
    c.r(40, 56, 46, 56, STL[3])
    c.r(38, 57, 38, 65, STL[1])
    c.r(47, 59, 48, 65, STL[1])
    disc(c, 32, 60, 4, 4, STL[1])
    disc(c, 32, 60, 1.6, 1.6, STL[4], None)
    for (x, y) in ((28, 56), (36, 56), (28, 64), (36, 64), (42, 59), (45, 63)):
        c.px(x, y, STL[5])
    c.box(54, 55, 72, 66, OAK[3])
    c.r(55, 56, 71, 56, OAK[4])
    c.r(55, 60, 71, 60, OAK[1])
    c.r(56, 53, 70, 55, STL[1])
    for (x, y, q) in ((57, 53, 4), (60, 52, 3), (62, 53, 5), (65, 52, 4), (67, 53, 3), (69, 53, 5)):
        c.r(x, y, x + 1, y + 1, STL[q])
        c.px(x, y - 1, OUT)
    c.box(77, 57, 85, 66, '#8c4a2c')
    c.r(78, 58, 78, 65, '#c0744a')
    c.r(78, 61, 84, 62, PAP[1])
    c.r(79, 57, 84, 57, '#3c2a2a')
    bar(c, (83, 57), (86, 47), 1, OAK[4])
    # front legs: split posts, the bark side turned in
    for x in (10, 90):
        c.box(x, 46, x + 8, F, OAK[2])
        c.r(x + 1, 47, x + 2, F - 1, OAK[4])
        c.r(x + 7, 47, x + 7, F - 1, OAK[1])
        c.r(x + 4, 52, x + 4, 63, OAK[1])
        c.r(x + 5, 66, x + 5, 76, OAK[1])
        c.r(x + 1, F - 3, x + 7, F - 1, OAK[1])
        c.r(x + 3, 49, x + 4, 50, STL[4])                                                                # the bolt through it
        c.px(x + 4, 51, STL[1])
    # the apron: a drawer that shuts, one that doesn't
    c.box(9, 38, 99, 47, OAK[2])
    c.r(10, 39, 98, 40, OAK[0])                                                                          # the top's own shade
    c.r(10, 46, 98, 46, OAK[1])
    for a, b in ((22, 43), (74, 95)):
        c.r(a, 41, b, 45, OAK[1])
        c.r(a + 1, 41, b - 1, 44, OAK[3])
        c.r(a + 1, 41, b - 1, 41, OAK[4])
        c.r(a + 8, 42, a + 13, 43, OUT)
        c.r(a + 9, 42, a + 12, 42, STL[4])
    c.box(47, 39, 71, 52, OAK[3])                                                                         # pulled out, and stuck so
    c.r(48, 40, 70, 42, '#1c1316')
    c.r(48, 43, 70, 43, OAK[5])
    c.r(48, 44, 48, 51, OAK[4])
    c.r(49, 49, 70, 49, OAK[2])
    c.r(48, 51, 70, 51, OAK[1])
    c.r(56, 46, 62, 47, OUT)
    c.r(57, 46, 61, 46, BRS[2])
    c.r(48, 53, 71, 54, '#1c1316')                                                                        # what it shades
    c.r(50, 40, 55, 41, STL[3])                                                                           # a ring spanner, a rag over the lip
    c.px(50, 40, STL[5])
    c.on(poly(104, 88, [(63, 39), (69, 39), (70, 50), (66, 48), (64, 51)]), OUT)
    c.on(poly(104, 88, [(64, 40), (68, 40), (69, 48), (66, 46), (64, 49)]), '#a8483c')
    c.r(64, 41, 64, 47, '#cf7258')
    c.r(67, 42, 67, 46, '#74302c')
    # the top: three planks, the front one newest and already worst
    c.r(5, 16, 102, 38, OUT)
    for (y0, y1, a, b) in ((17, 22, 2, 3), (24, 29, 3, 4), (31, 34, 3, 4)):
        c.r(6, y0, 101, y1, OAK[a])
        c.r(6, y0, 101, y0, OAK[b])
        c.r(6, y1 + 1, 101, y1 + 1, OAK[0])
    c.r(6, 35, 101, 37, OAK[2])                                                                            # its front edge
    c.r(6, 35, 101, 35, OAK[4])
    c.r(6, 37, 101, 37, OAK[1])
    for (x, y, n) in ((33, 19, 16), (70, 20, 12), (31, 26, 9), (84, 27, 13), (40, 33, 18), (76, 32, 11), (12, 20, 8)):
        c.r(x, y, x + n, y, OAK[1])
    for (x, n) in ((31, 3), (38, 2), (61, 4), (88, 3), (96, 2)):                                               # saw nicks out of the edge
        c.r(x, 35, x + n - 1, 36, OAK[1])
    for x in (9, 98):
        for y in (19, 26, 32):
            c.px(x, y, OAK[0])
    # rings where the oil can always stands, a pale one where the mug does
    for (x, y, rx, ry) in ((89, 26, 5, 3), (93, 28, 5, 3), (38, 22, 5, 2.6)):
        c.on(ell(104, 88, x, y, rx, ry) & ~ell(104, 88, x, y, rx - 1.3, ry - 1.2) & rect(104, 88, 6, 17, 101, 34), OAK[0])
    c.r(72, 25, 84, 26, M(OAK[2], OAK[3], .45)); c.r(74, 27, 82, 27, M(OAK[2], OAK[3], .45))
    # the paper, and what was a carburettor
    n = poly(104, 88, [(43, 19), (68, 18), (72, 30), (45, 32)])
    c.on(n, PAP[2])
    c.on(n & ~np.roll(n, 1, 0), PAP[3])
    for (x, y, w) in ((46, 21, 8), (57, 20, 9), (47, 24, 5), (48, 29, 8), (64, 28, 5), (60, 26, 4)):
        c.r(x, y, x + w, y, PAP[0])
    c.r(56, 19, 58, 31, PAP[1])
    c.on(ell(104, 88, 55, 22, 6, 3), PAP[1])
    c.box(50, 14, 59, 24, STL[3])                                                                           # its bowl
    c.r(51, 15, 52, 23, STL[5])
    c.r(58, 15, 58, 23, STL[2])
    c.r(51, 19, 58, 19, STL[1])
    c.box(52, 10, 57, 14, STL[4])
    c.r(53, 11, 56, 11, STL[1])
    c.box(60, 18, 63, 22, BRS[2])
    c.r(61, 19, 61, 21, BRS[3])
    c.box(63, 24, 67, 28, STL[4])
    c.px(65, 26, OUT)
    c.r(48, 27, 53, 27, BRS[1])
    c.r(48, 26, 49, 28, BRS[2])
    c.px(56, 28, STL[1]); c.px(58, 27, STL[1]); c.px(59, 30, BRS[1])
    # the oiler on its ring: a flat-bottomed can, a loop to hold it by, a stub of a spout
    c.on(ell(104, 88, 90, 26, 6.4, 2.6), OAK[1])
    c.r(83, 17, 86, 24, OUT); c.r(84, 18, 86, 23, OAK[3])
    c.r(85, 15, 95, 27, OUT); c.r(86, 17, 94, 26, '#4e6e60'); c.r(86, 17, 88, 26, '#7c9c88'); c.r(93, 17, 94, 26, '#33493f'); c.r(86, 26, 94, 26, '#33493f'); c.r(86, 21, 94, 22, PAP[1]); c.r(93, 21, 94, 22, PAP[0])
    c.on(poly(104, 88, [(85, 16), (88, 11), (92, 11), (95, 16)]), OUT); c.on(poly(104, 88, [(87, 15), (89, 12), (91, 12), (93, 15)]), '#7c9c88')
    bar(c, (91, 11), (98, 7), 2, STL[4], STL[5])
    # a mug nobody's washed
    c.box(75, 16, 81, 24, '#d8d2c0')
    c.r(76, 17, 76, 23, '#f4efe0')
    c.r(80, 17, 80, 23, '#a59f90')
    c.r(76, 17, 80, 17, '#3a2320')
    c.r(82, 18, 83, 18, OUT); c.r(83, 19, 83, 21, OUT); c.r(82, 22, 83, 22, OUT)
    c.r(76, 20, 80, 20, '#5c86a0')
    # the vice: older than the bench. Its jaws are bright, nothing else is
    c.r(12, 27, 32, 31, OUT)
    c.r(13, 28, 31, 29, STL[2])
    c.r(13, 28, 31, 28, STL[4])
    c.r(13, 30, 31, 30, STL[1])
    c.r(15, 28, 16, 29, STL[1]); c.r(28, 28, 29, 29, STL[1])
    c.on(poly(104, 88, [(16, 27), (19, 20), (29, 20), (31, 27)]), OUT)
    c.on(poly(104, 88, [(18, 26), (20, 21), (28, 21), (29, 26)]), STL[1])
    c.on(poly(104, 88, [(18, 26), (20, 21), (22, 21), (21, 26)]), STL[3])
    c.r(3, 16, 34, 21, OUT); c.r(4, 17, 33, 20, STL[2]); c.r(4, 17, 33, 17, STL[4]); c.r(4, 20, 33, 20, STL[1])      # the slide
    c.r(13, 9, 20, 13, OUT)                                                                                 # its screw, in the open between the jaws
    for x in range(13, 21):
        c.px(x, 10, STL[5] if x % 2 else STL[3]); c.px(x, 11, STL[4] if x % 2 else STL[2]); c.px(x, 12, STL[1])
    a = poly(104, 88, [(5, 5), (14, 5), (14, 8), (11, 11), (11, 21), (4, 21), (4, 9)])                        # the jaw that moves, its lip leaning in
    c.on(a, OUT); e = a & ~K.C.Y.edge(a); c.on(e, STL[2]); c.r(5, 9, 6, 20, STL[4]); c.r(10, 11, 10, 20, STL[1])
    a = poly(104, 88, [(19, 5), (28, 5), (30, 9), (29, 21), (21, 21), (21, 11), (19, 8)])                     # the one that stays
    c.on(a, OUT); e = a & ~K.C.Y.edge(a); c.on(e, STL[2]); c.r(22, 9, 23, 20, STL[3]); c.r(28, 10, 28, 20, STL[1])
    c.r(6, 6, 13, 7, STL[5]); c.r(20, 6, 27, 7, STL[5]); c.px(13, 7, STL[3]); c.px(20, 7, STL[3]); c.r(12, 8, 12, 8, STL[3]); c.r(20, 8, 21, 8, STL[3])
    c.box(27, 9, 36, 13, STL[3])                                                                            # the little anvil at its back
    c.r(28, 10, 35, 10, STL[5])
    c.r(28, 12, 35, 12, STL[1])
    c.box(0, 15, 4, 20, STL[3])                                                                             # the screw's head, and its bar
    c.px(1, 16, STL[5])
    c.r(1, 5, 3, 31, OUT)
    c.r(2, 6, 2, 30, STL[4])
    c.r(2, 19, 2, 29, STL[3])
    for y in (4, 30):
        c.r(0, y, 4, y + 3, OUT)
        c.r(1, y + 1, 3, y + 2, STL[4])
        c.px(1, y + 1, STL[5])
    return c


def engine(c):
    """what is under the bonnet, by hand: a dark iron block, the round tin of its air filter on top, three hoses, the radiator's brass cap. (Drawn in the kit's own faces it went to
    crumbs, twice: it is twenty dots wide)"""
    KO, DK, I = '#1c0f14', '#15141a', ['#23232b', '#3a3c46', '#585b66', '#7f848c']
    A = ['#77766f', '#a3a298', '#cfccbe', '#efecdf']
    bay = poly(c.w, c.h, [(20, 39), (30, 38), (33, 44), (36, 49), (38, 54), (40, 58), (42, 62), (43, 63), (34, 63), (28, 64), (22, 65), (19, 66), (19, 45)])
    k = Cv(c.w, c.h)
    k.r(0, 0, c.w - 1, c.h - 1, DK)
    ys, xs = grid(c.w, c.h)
    # the radiator behind the grille, its cap
    k.r(20, 47, 22, 66, I[1]); k.r(20, 47, 22, 47, I[3]); k.r(22, 48, 22, 66, I[0])
    k.r(20, 45, 22, 46, '#b08c50'); k.px(20, 45, '#e0c288')
    # the block: its lit top edge, the ribs of the cover
    k.r(25, 58, 43, 58, I[3]); k.r(25, 59, 43, 66, I[1])
    for x in range(28, 43, 3):
        k.r(x, 59, x, 61, I[2]); k.r(x + 1, 59, x + 1, 61, I[0])
    k.r(25, 62, 43, 62, I[0]); k.r(25, 63, 43, 63, I[2])
    H = []
    # the hoses: one over the top into the block, one low down, one behind the tin
    for P in (((23, 49), (25, 48), (28, 48), (30, 50)), ((23, 54), (24, 55), (24, 58), (26, 61)), ((35, 51), (36, 50), (37, 52), (38, 55), (38, 60))):
        for (a, b), (e, f) in zip(P, P[1:]):
            n = max(abs(e - a), abs(f - b))
            for q in range(n + 1):
                x, y = int(round(a + (e - a) * q / n)), int(round(b + (f - b) * q / n))
                H.append((x, y))
    for x, y in H:
        k.r(x - 1, y - 1, x + 2, y + 2, DK)
    for x, y in H:
        k.r(x, y, x + 1, y + 1, '#3d3c49')
    for x, y in H:
        k.px(x, y, '#8c919a')
    # the air filter: a round flat tin, seen a little from above
    e = lambda y, rx, ry: ((xs - 31) / rx) ** 2 + ((ys - y) / ry) ** 2 <= 1
    side = e(56, 7.4, 3.4) | ((np.abs(xs - 31) <= 7.3) & (ys >= 53) & (ys <= 56)) | e(53, 7.4, 3.6)
    k.on(side, KO)
    side = e(55, 6.4, 2.8) | ((np.abs(xs - 31) <= 6.3) & (ys >= 53) & (ys <= 55))
    k.on(side, A[0]); k.on(side & (xs < 30), A[1]); k.on(e(52.6, 6.4, 2.8), A[2]); k.on(e(52.6, 6.4, 2.8) & ((xs - 31) + (ys - 52.6) * 2 < -4), A[3]); k.on(e(52.6, 6.4, 2.8) & ((xs - 31) + (ys - 52.6) * 2 > 6), A[1])
    k.r(30, 52, 31, 53, I[1]); k.px(30, 52, I[3])
    k.a[~bay] = 0
    c.over(k)
    for x, y in ((32, 37), (38, 49), (38, 50)):   # (crumbs of light along the bonnet's edge)
        if c.a[y, x, :3].astype(int).sum() > 300:
            c.px(x, y, DK)


def cruiser(lit=False):
    """the sheriff's old cruiser, up on blocks: a saloon out of the valley's one kit of vehicles (vehicles_f.py: same angle, same glass, same outline as every car outside), in dull blue
    and dirty white. By hand on top of it: the blocks, the drums where its wheels were, the engine under the open bonnet, the trouble lamp, a road map on the seat, folded wrong, the
    star that was scraped off its door and still shows, the red light"""
    import vehicles as V
    import vehicles_f as VF
    KO = '#1c0f14'                                                                                           # the kit's own outline
    UP = 11                                                                                                  # how high the blocks hold it
    P = dict(VF.SEDAN, body=['#161c28', '#28323f', '#3c4a59', '#546576', '#6e8290', '#a4b5b8', '#7f93a0'], boot=1, gleam=None)
    m = VF.redcar(K=P)
    rg = lambda q: [tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in q]
    m.mats['cream'] = rg(('#45403a', '#726c60', '#9c9584', '#c2bba6', '#dcd6c0', '#f2eedc', '#d0c9b4'))
    m.mats['rust'] = rg(('#24120f', '#43211a', '#663420', '#8a4c28', '#a96838', '#c48a54', '#b0713f'))
    m.wheels = []
    m.f = [f for f in m.f if f['mat'] != 'plate']
    m.l = [l for l in m.l if l['mat'] != 'plate' and not (l['mat'] is None and min(l['p'][0], l['q'][0]) > 23.9 and max(abs(l['p'][1]), abs(l['q'][1])) < 21.5 and l['p'][2] > 26)]     # (the bonnet's own lines go up with it)
    # the bay: a dark well in the top of the wings, an engine in it
    z = lambda x: 31 - (x - 24) * .12 if x < 44 else 28.6 - (x - 44) * .2
    m.face([(26, -19, z(26)), (54, -18, z(54)), (54, 18, z(54)), (26, 19, z(26))], 'black', 'bay', (0, 0, 1), tone=1, lift=.8)
    # the bonnet, stood up on its hinge
    a = math.radians(62)
    H = lambda u, y, t=0: (26 + u * math.cos(a) + t * math.sin(a), y, 32 + u * math.sin(a) - t * math.cos(a))
    m.face([H(0, -19), H(31, -18), H(31, 18), H(0, 19)], 'body', 'lid', (-math.sin(a), 0, math.cos(a)), two=True)
    m.face([H(0, -19), H(31, -18), H(31, -18, 2.4), H(0, -19, 2.4)], 'body', 'lid', (0, -1, 0), tone=2)
    m.face([H(31, -18), H(31, 18), H(31, 18, 2.4), H(31, -18, 2.4)], 'body', 'lid', (0, 0, 1), tone=5)
    for y in (-7, 7):
        m.lines([H(2, y), H(29, y)], None, -1, 1.6)
    for f in m.f + m.inside:
        f['P'] = np.asarray(f['P'], float) + [0, 0, UP]
        if f.get('cut') is not None:
            f['cut'] = lambda Q, g=f['cut']: g(Q - [0, 0, UP])                                               # (the arches go up with it)
    for l in m.l:
        l['p'], l['q'] = np.asarray(l['p'], float) + [0, 0, UP], np.asarray(l['q'], float) + [0, 0, UP]
    w0 = m.warp
    m.warp = lambda Q, cs, sn: w0(Q - [0, 0, UP], cs, sn) + [0, 0, UP]

    def wear(s):
        K_ = s.keys.index
        x, y, zz = s.car[..., 0], s.car[..., 1], s.car[..., 2] - UP
        b = s.mat == K_('body')
        d = b & (x > -30) & (x < 19.5) & (zz < 30.2) & (np.abs(y) > 24) & (zz > 11)
        s.mat[d] = K_('cream')                                                                              # its doors are white
        b = np.isin(s.mat, [K_('body'), K_('cream')])
        n = VF.lumps(x / 9, zz / 6, 5) * .7 + VF.lumps(x / 3.5, zz / 3, 6) * .3
        r = b & (n > .92 - .5 * np.clip((15 - zz) / 9, 0, 1)) & (zz < 17)
        for _ in range(3):
            w = sum(np.roll(r, e, q).astype(int) for e in (1, -1) for q in (0, 1))
            r = b & ((r & (w >= 2)) | (w >= 3))
        s.mat[r] = K_('rust'); s.tone[r] = np.clip(s.tone[r], 1, 4)
        t = s.mat == K_('chr')
        s.tone[t] = np.clip(s.tone[t] - 1, 0, 4)
        g = (s.mat == K_('glass')) & (s.tone >= 4)
        s.tone[g] = 3                                                                                        # dust on the glass
    m.wear = wear
    pic, s = V.render(m, 180)
    ys, xs = np.nonzero(pic[..., 3])
    X0, Y0 = xs.min() - 7, ys.min() - 12
    gy = int(round(s.pt(np.array([0, -28, 0.]))[1]))                                                           # the floor under its near side
    c = Cv(xs.max() - X0 + 8, gy - Y0 + 8)
    at = lambda x, y, zz: tuple(int(round(q)) - o for q, o in zip(s.pt(np.array([x, -y, zz], float))[:2], (X0, Y0)))                       # (nose left: the side we see is its own left, -y)
    BL = ['#3a261c', '#6b4a30', '#946b43', '#b98f5e', '#d6b27e']
    F = gy - Y0
    # under it: its own dark, and four stacks of timber. They're set down first and the car after, so that the sill sits on them
    x0, y0 = at(28, 28, UP + 7); x1, _ = at(-54, 28, UP + 4)
    c.r(x0 - 2, y0 - 6, x1 - 8, y0 + 3, '#17151b')
    for x in (14, -20):                                                                                      # (the far pair: up to the sill and in under it, darker)
        a_, _ = at(x - 5, 0, 0); c.r(a_, y0 - 8, a_ + 13, F - 6, KO); c.r(a_ + 1, y0 - 8, a_ + 12, F - 7, BL[0])
    for k, x in enumerate((15, -18)):
        a_, _ = at(x, 28, 0)
        for (y, e, w, hh) in ((F - 8, a_ - 10, 20, 8), (F - 16, a_ - 7 + k, 15, 8)):
            c.r(e, y - 2, e + w, y + hh, KO); c.r(e + 1, y - 1, e + w - 1, y, BL[4]); c.r(e + 1, y + 1, e + w - 1, y + hh - 1, BL[2]); c.r(e + 1, y + 1, e + 1, y + hh - 1, BL[3]); c.r(e + w - 1, y + 1, e + w - 1, y + hh - 1, BL[1])
            u, v = np.mgrid[:c.h, :c.w]
            r_ = np.hypot(v - (e + (3 if (k + (w > 16)) % 2 else w - 3)), (u - (y + hh + 1)) * 1.1)               # rings of a big tree, its heart below the cut
            face = rect(c.w, c.h, e + 2, y + 1, e + w - 2, y + hh - 1)
            c.on(face & (np.abs((r_ + 1.5) % 4 - 2) < .55), BL[1])
            c.r(e + w // 2, y + 1, e + w // 2, y + 3, BL[0]); c.px(e + w // 2 + 1, y + 4, BL[0])                     # a check in it
    o = Cv(c.w, c.h); o.a[...] = 0
    h = min(pic.shape[0] - Y0, c.h); o.a[:h, :pic.shape[1] - X0] = pic[Y0:Y0 + h, X0:X0 + c.w][:, :pic.shape[1] - X0]
    c.over(o)
    engine(c)
    # brake drums with nothing on them
    gy_, gx = grid(c.w, c.h)
    for x in (39, -38):
        a_, b_ = at(x, 28, UP + 11)
        disc(c, a_, b_, 6, 6, '#6b4430', KO); k = ell(c.w, c.h, a_, b_, 6.25, 6.25)
        c.on(k & (gx + gy_ < a_ + b_ - 3), '#96653f'); c.on(k & (gx + gy_ > a_ + b_ + 5), '#4a2e24'); disc(c, a_, b_, 2, 2, STL[3], KO); c.px(a_ - 1, b_ - 1, STL[5])
        for (u, v) in ((-4, 0), (4, 0), (-2, -4), (2, -4), (-2, 4), (2, 4)):
            c.px(a_ + u, b_ + v, STL[4])
    # where the star was, and under it a line of lettering
    a_, b_ = at(3, 28.5, UP + 17)
    for (y, u, v) in ((-4, 0, 0), (-3, 0, 0), (-2, -1, 1), (-1, -4, 4), (0, -3, 3), (1, -2, 2), (2, -3, 3), (3, -3, -2), (3, 2, 3)):
        c.r(a_ + u, b_ + y, a_ + v, b_ + y, '#f2eedc'); c.px(a_ + v + 1, b_ + y, '#9c9584')
    a_, b_ = at(-14, 28.5, UP + 17)
    c.r(a_ - 1, b_, a_ + 9, b_, '#e6e0cc'); c.r(a_ - 1, b_ + 2, a_ + 6, b_ + 2, '#e6e0cc')
    # the road map against the glass
    a_, b_ = at(2, 23, UP + 34)
    c.on(poly(c.w, c.h, [(a_ - 3, b_ + 3), (a_ - 1, b_ - 2), (a_ + 6, b_ - 1), (a_ + 5, b_ + 3)]), PAP[2]); c.r(a_ + 2, b_ - 1, a_ + 2, b_ + 3, PAP[0]); c.r(a_, b_ + 1, a_ + 4, b_ + 1, '#b8564a'); c.px(a_ + 4, b_, '#5c86a0')
    # a long key scratch, a dent
    a_, b_ = at(-44, 28.5, UP + 24); c.r(a_ - 4, b_, a_ + 8, b_, '#a4b5b8'); c.r(a_ + 8, b_ + 1, a_ + 12, b_ + 1, '#a4b5b8')
    # the light on its roof
    a_, b_ = at(-12, 0, UP + 48)
    c.box(a_ - 7, b_ - 2, a_ + 7, b_ + 3, STL[3], KO); c.r(a_ - 6, b_ - 1, a_ + 6, b_ - 1, STL[5]); c.r(a_ - 6, b_ + 2, a_ + 6, b_ + 2, STL[2])
    c.on(ell(c.w, c.h, a_, b_ - 3, 5.6, 6.4) & (gy_ < b_), KO); c.on(ell(c.w, c.h, a_, b_ - 3, 4.6, 5.4) & (gy_ < b_ - 1), '#8e2f2c'); c.on(ell(c.w, c.h, a_ - 1, b_ - 5, 2.4, 2.6), '#c65a4a'); c.r(a_ - 2, b_ - 7, a_ - 2, b_ - 6, '#eeb096'); c.r(a_ + 3, b_ - 4, a_ + 3, b_ - 2, '#5e2024')
    # its aerial, bent
    a_, b_ = at(-51, -21, UP + 31)
    c.r(a_ - 1, b_ - 1, a_ + 1, b_, KO); c.px(a_, b_ - 1, STL[4])
    c.r(a_, b_ - 14, a_, b_ - 2, KO); c.r(a_ + 1, b_ - 22, a_ + 1, b_ - 14, KO); c.r(a_ + 2, b_ - 27, a_ + 2, b_ - 22, KO); c.px(a_ + 2, b_ - 28, STL[4])
    # the trouble lamp, hooked under the bonnet's lip, its flex over the wing
    a_, b_ = at(*H(31, 17, 2)[:2], H(31, 17, 2)[2] + UP); a_ -= 3; b_ -= 1
    c.r(a_ - 1, b_ + 1, a_ - 1, b_ + 4, KO); c.box(a_ - 3, b_ + 4, a_ + 2, b_ + 7, RUB[2], KO); c.px(a_ - 2, b_ + 5, RUB[4])
    c.box(a_ - 4, b_ + 7, a_ + 3, b_ + 14, '#ffe49a' if lit else '#c9b684', KO); c.r(a_ - 3, b_ + 8, a_ - 1, b_ + 10, '#fffbe6' if lit else '#efe2b8'); c.r(a_ - 2, b_ + 8, a_ - 2, b_ + 13, '#6a5a3a'); c.r(a_ + 1, b_ + 8, a_ + 1, b_ + 13, '#6a5a3a')
    cruiser.foot = (at(0, 0, 0)[0], F)
    return c


def oilrack():
    """the oil: a tin-backed rack, its enamel card bolted to both posts. Glass bottles with tin spouts on top, one hook of them empty; quart tins, dented each its own way; two square gallons and the grease.
    A tray under it for what comes down. Canvas 50 x 84, foot (25, 78)"""
    c = Cv(50, 84)
    F = 78
    wr, wl, wd = STL[3], STL[5], STL[1]
    # the tray, and what's in it
    c.on(poly(50, 84, [(5, 71), (44, 71), (47, 78), (2, 78)]), OUT)
    c.on(poly(50, 84, [(6, 72), (43, 72), (46, 77), (3, 77)]), STL[2])
    c.on(poly(50, 84, [(8, 73), (41, 73), (43, 76), (6, 76)]), '#191318')
    c.r(12, 74, 18, 74, '#5a3f22'); c.r(27, 75, 36, 75, '#4a3848'); c.r(3, 77, 45, 77, STL[3])
    # its back: one sheet of tin, dished where the shelves are screwed to it
    c.r(6, 8, 43, 71, OUT); c.r(7, 9, 42, 70, STL[1]); c.r(7, 9, 9, 70, M(STL[1], STL[2], .6))
    for y in (33, 55):
        c.r(10, y, 42, y + 2, STL[0])
    # posts
    c.r(4, 8, 6, 74, OUT); c.r(5, 9, 5, 73, wl); c.px(5, 30, '#8a5230'); c.r(5, 58, 5, 61, '#8a5230')
    c.r(43, 8, 45, 74, OUT); c.r(44, 9, 44, 73, wr); c.r(44, 44, 44, 46, '#8a5230')

    def shelf(y):
        c.r(4, y, 46, y + 3, OUT)
        c.r(5, y + 1, 45, y + 1, wl)
        c.r(5, y + 2, 45, y + 2, wd)
        for x in range(8, 45, 6):
            c.px(x, y + 2, wr)

    def bottle(x, lev, col, hi):                                                                          # glass, a tall tin spout screwed on
        c.on(poly(50, 84, [(x, 28), (x, 18), (x + 2, 15), (x + 5, 15), (x + 7, 18), (x + 7, 28)]), OUT)
        c.r(x + 1, 18, x + 6, 27, '#8fa6a2'); c.r(x + 2, 16, x + 5, 17, '#8fa6a2')
        c.r(x + 1, lev, x + 6, 27, col); c.r(x + 1, lev, x + 6, lev, hi)
        c.r(x + 2, 17, x + 2, 25, '#dfeae2'); c.px(x + 6, 27, '#4a2c14')
        c.on(poly(50, 84, [(x + 1, 14), (x + 6, 14), (x + 4, 5), (x + 3, 5)]), OUT)
        c.r(x + 2, 12, x + 5, 13, wr); c.r(x + 3, 7, x + 4, 11, wr); c.r(x + 2, 12, x + 2, 13, wl); c.r(x + 3, 6, x + 3, 11, wl)
    bottle(8, 19, '#b0742a', '#e0ac5a')
    bottle(17, 23, '#8c5420', '#c08440')
    c.r(27, 20, 32, 20, wd); c.r(27, 20, 27, 27, wd); c.r(32, 20, 32, 27, wd)                               # an empty ring of wire
    bottle(35, 17, '#4c2c18', '#7c5230')
    shelf(28)
    # quarts: red with a white band and a pushed-in side; one with its lid spiked; a blue one on its side
    c.box(7, 37, 16, 50, '#a4382e'); c.r(8, 38, 8, 49, '#d4685048'[:7]); c.r(15, 38, 15, 49, '#6c2222')
    c.r(8, 42, 15, 45, PAP[3]); c.r(15, 42, 15, 45, PAP[1]); c.r(10, 43, 13, 44, '#28303c')
    c.r(8, 37, 15, 37, wl); c.r(16, 40, 16, 43, OUT); c.r(15, 40, 15, 43, OUT); c.r(14, 41, 14, 42, '#6c2222')
    c.box(18, 36, 27, 50, '#d09a38'); c.r(19, 37, 19, 49, '#f0ca70'); c.r(26, 37, 26, 49, '#8c6020'); c.r(19, 36, 26, 36, wl)
    disc(c, 22.5, 43, 2.6, 2.6, '#2f4a44'); c.r(24, 36, 25, 36, '#191318'); c.r(25, 37, 25, 41, '#3a2618'); c.px(24, 38, '#3a2618')
    c.on(ell(50, 84, 32, 45, 4, 5), OUT); c.r(32, 40, 42, 50, OUT); c.r(32, 41, 41, 49, '#3f6484'); c.r(32, 41, 41, 42, '#7ba0b8'); c.r(32, 48, 41, 49, '#26405a')
    c.on(ell(50, 84, 32, 45, 3, 4), wr); c.on(ell(50, 84, 32, 45, 2, 3), wl); c.px(33, 46, OUT); c.r(36, 41, 38, 49, PAP[2]); c.r(36, 48, 38, 49, PAP[0]); c.r(41, 44, 41, 46, '#26405a')
    shelf(50)
    # two square gallons, handle and cap; the grease with its lid off
    c.box(7, 57, 20, 71, '#3f6250'); c.r(8, 58, 9, 70, '#7ca084'); c.r(19, 58, 19, 70, '#28403a'); c.r(8, 57, 19, 57, '#a4c0a0')
    c.r(9, 54, 14, 56, OUT); c.r(10, 55, 13, 55, wr); c.r(10, 56, 13, 56, '#17151b'); c.box(16, 53, 19, 57, BRS[2])
    c.on(poly(50, 84, [(11, 61), (17, 61), (17, 67), (11, 67)]), PAP[2]); c.r(12, 63, 16, 63, '#28403a'); c.r(12, 65, 15, 65, '#a4382e'); c.r(10, 68, 13, 69, '#28403a')
    c.box(22, 59, 32, 71, '#8a857c'); c.r(23, 60, 23, 70, '#bdb8aa'); c.r(31, 60, 31, 70, '#5a564f'); c.r(23, 59, 31, 59, '#d8d2c0')
    c.r(24, 64, 30, 68, '#c07a34'); c.r(24, 64, 30, 64, '#e0a45c'); c.box(28, 55, 31, 59, wr); c.r(25, 57, 26, 59, OUT)
    c.r(26, 60, 26, 63, '#33231a'); c.r(27, 60, 27, 66, '#33231a'); c.r(29, 60, 29, 61, '#33231a')                 # it has run down its own front
    c.box(34, 62, 43, 71, '#5c3a2c'); c.r(35, 63, 35, 70, '#8c5c44'); c.r(35, 66, 42, 67, PAP[1]); c.on(ell(50, 84, 38.5, 62, 4.6, 2), OUT); c.on(ell(50, 84, 38.5, 62, 3.6, 1.2), '#c8a050')
    shelf(71)
    # drips off the shelves' edges
    for (x, y, n) in ((22, 32, 4), (26, 54, 3), (13, 54, 2), (29, 75, 1)):
        c.r(x, y, x, y + n, '#2c1c14')
    # the card on top, enamel, a corner gone to rust
    c.box(2, 0, 47, 10, '#ddd6c0'); c.r(3, 1, 46, 1, '#f4efdc'); c.r(3, 9, 46, 9, '#a8a08a'); c.r(4, 4, 5, 5, STL[2]); c.px(4, 4, STL[5]); c.r(44, 4, 45, 5, STL[2]); c.px(44, 4, STL[5])
    c.grid(20, 2, 'rrr.rrr.r..\nr.r..r..r..\nr.r..r..r..\nr.r..r..r..\nrrr.rrr.rrr', {'r': '#a4382e'})
    c.r(41, 8, 46, 9, '#7c4428'); c.r(44, 7, 46, 7, '#ab6a3c')
    return c


def chest():
    """his good tools: a red enamel chest on castors, bought once and never again. Lid up, the top tray showing, chips down to grey primer at every corner, a strip of
    tape where one drawer's handle was. Canvas 48 x 58, foot (24, 52)"""
    c = Cv(48, 58)
    F = 52
    R = ['#451820', '#70242a', '#9c342e', '#c04d3a', '#de7c5c', '#f2b08e']
    PR = '#8f918e'                                                                                        # primer
    # castors: the left one turned in
    for (x, w) in ((7, 4), (35, 5)):
        c.r(x + 1, F - 5, x + w - 1, F - 3, STL[3])
        c.on(ell(48, 58, x + w / 2, F - 1.5, w / 2 + 1.4, 3), OUT); c.on(ell(48, 58, x + w / 2, F - 1.5, w / 2 + .3, 1.8), RUB[2]); c.px(x + w // 2, F - 2, STL[4])
    # the lower cabinet: two deep drawers, and a lip of its own top showing round the box that stands on it
    c.box(2, 25, 45, F - 4, R[2]); c.r(3, 26, 44, 28, R[4]); c.r(3, 26, 44, 26, R[5]); c.r(3, 29, 44, 29, OUT)
    c.r(3, 30, 4, F - 5, R[4]); c.r(43, 30, 44, F - 5, R[1]); c.r(3, F - 5, 44, F - 5, R[0])
    for (y0, y1) in ((31, 37), (39, 46)):
        c.r(7, y0, 40, y1, R[0]); c.r(7, y0, 39, y1 - 1, R[3]); c.r(7, y0, 39, y0, R[4]); c.r(7, y1 - 1, 39, y1 - 1, R[2])
        c.r(14, y0 + 2, 33, y0 + 4, OUT); c.r(15, y0 + 2, 32, y0 + 3, STL[4]); c.r(15, y0 + 2, 32, y0 + 2, STL[5])
    c.r(26, 32, 33, 35, PAP[1]); c.r(26, 32, 33, 32, PAP[3]); c.r(27, 34, 31, 34, '#3c4c64')                      # the tape: a word in biro
    # the upper box, shallow drawers, one an inch out
    c.box(5, 11, 42, 26, R[2]); c.r(8, 27, 44, 27, R[2])                                                          # (and the shade it throws on the lip)
    c.r(6, 12, 7, 25, R[4]); c.r(41, 12, 41, 25, R[1]); c.r(6, 25, 41, 25, R[1])
    for (y, o) in ((13, 0), (17, 1), (21, 0)):
        c.r(9, y, 39, y + 3, R[0]); c.r(9 - o, y, 38 + o, y + 2, R[3]); c.r(9 - o, y, 38 + o, y, R[4] if not o else R[5])
        c.r(13, y + 1, 19, y + 2, OUT); c.r(28, y + 1, 34, y + 2, OUT); c.r(13, y + 1, 18, y + 1, STL[5]); c.r(28, y + 1, 33, y + 1, STL[5])
        if o:
            c.r(8, y + 3, 40, y + 3, '#1c1316'); c.r(8, y, 8, y + 2, OUT); c.r(39, y, 40, y + 2, OUT)
    # the open tray: sockets by size, two screwdrivers and a gap between them
    c.r(5, 6, 42, 11, OUT); c.r(6, 7, 41, 10, '#1c1316'); c.r(6, 10, 41, 10, R[4])
    for (i, w) in enumerate((4, 4, 3, 3, 2)):
        x = (8, 13, 18, 22, 26)[i]
        c.r(x, 8 - (i < 2), x + w - 1, 9, STL[3]); c.r(x, 8 - (i < 2), x, 9, STL[5]); c.r(x + w - 1, 9, x + w - 1, 9, STL[1])
    for (x, q, h) in ((31, '#d6a23c', '#f2d080'), (37, '#3f7a64', '#86b89c')):
        c.r(x, 6, x + 2, 10, OUT); c.r(x, 7, x + 1, 9, q); c.px(x, 7, h)
    # the lid thrown back: the inside of it, two spanners in clips, the long and the short, and a snapshot of a car he sold
    c.box(5, 0, 42, 7, R[1]); c.r(6, 1, 41, 1, R[3]); c.r(6, 6, 41, 6, R[0])
    for (x, y, L) in ((8, 2, 15), (8, 4, 10)):
        c.r(x + 1, y, x + L - 1, y, STL[4]); c.r(x, y, x + 1, y + 1, STL[5]); c.r(x + L - 1, y, x + L, y + 1, STL[3])
    c.r(29, 2, 36, 5, PAP[2]); c.r(30, 4, 35, 4, '#46607a'); c.r(31, 3, 34, 3, '#46607a'); c.r(29, 2, 36, 2, PAP[3])
    # what the years took off it
    for (x, y, w, h) in ((6, 24, 3, 2), (39, 12, 3, 2), (3, 46, 4, 2), (40, 47, 4, 1), (20, 39, 4, 1), (6, 1, 3, 1), (33, 39, 3, 1)):
        c.r(x, y, x + w - 1, y + h - 1, PR)
    for (x, y) in ((8, 23), (38, 13), (6, 45), (21, 39), (43, 46), (4, 45)):
        c.px(x, y, '#c4c4bc')
    c.px(4, 47, '#7c4428'); c.px(43, 47, '#7c4428')
    return c


def drum():
    """an oil drum Wes sits on: blue, two rolled ribs, a dent the height of a heel where he kicks it, rust from the foot up. A round red pad on its lid, piped in cream, sat flat.
    Canvas 34 x 50, foot (17, 45)"""
    c = Cv(34, 50)
    ys, xs = grid(34, 50)
    B = ['#18253a', '#27405e', '#3b5f82', '#5a83a2', '#8fb2c4', '#c6dade']
    b = rect(34, 50, 4, 14, 29, 41) | ell(34, 50, 16.5, 41, 13, 5)
    b |= rect(34, 50, 3, 21, 30, 23) | rect(34, 50, 3, 31, 30, 33) | rect(34, 50, 3, 40, 30, 41)
    c.on(b, OUT)
    i = b & ~K.C.Y.edge(b)
    for (a, e, q) in ((4, 5, 3), (6, 8, 4), (9, 14, 3), (15, 22, 2), (23, 26, 1), (27, 30, 0)):                        # it's round: five upright tones
        c.on(i & (xs >= a) & (xs <= e), B[q])
    c.on(i & (xs == 7), B[5])
    for y in (21, 31):                                                                                  # the ribs follow its curve
        for x in range(4, 30):
            d = int(round(2.2 * (1 - ((x - 16.5) / 13.) ** 2) ** .5)) if abs(x - 16.5) < 13 else 0
            q = 5 if 5 < x < 9 else 4 if x < 15 else 3 if x < 23 else 2
            c.px(x, y + d - 1, B[q]); c.px(x, y + d, B[max(0, q - 1)]); c.px(x, y + d + 1, B[0])
    c.r(17, 38, 21, 38, B[1]); c.r(18, 39, 22, 39, B[3])                                                    # the dent: a shade above, a light below
    # stencilled, half gone
    for (x, y, w) in ((11, 27, 3), (15, 27, 2), (18, 27, 3), (11, 29, 1), (15, 29, 1), (20, 29, 1)):
        c.r(x, y, x + w - 1, y, '#d8d4bc')
    # rust
    for (x, y, w, h) in ((6, 42, 4, 2), (11, 44, 7, 1), (22, 42, 5, 2), (25, 39, 3, 2), (8, 35, 1, 3), (27, 24, 2, 2)):
        c.r(x, y, x + w - 1, y + h - 1, '#6e3a24')
        c.r(x, y, x + w // 2, y, '#a4623a')
    # its head: rolled rim, the lid sunk in it, then the pad laid on the lid
    c.on(ell(34, 50, 16.5, 14, 13.6, 6.6), OUT)
    c.on(ell(34, 50, 16.5, 14, 12.6, 5.6), B[4]); c.on(ell(34, 50, 16.5, 14, 12.6, 5.6) & (xs + ys * 2 < 34), B[5]); c.on(ell(34, 50, 16.5, 14.3, 11.3, 4.6), B[2])
    c.on(ell(34, 50, 17.5, 14.8, 10.4, 4.2) & ell(34, 50, 16.5, 14.3, 11.3, 4.6), B[0])                        # the shade it lies in
    c.on(ell(34, 50, 16.5, 12.6, 9.3, 4.2), OUT); c.on(ell(34, 50, 16.5, 11, 9.3, 4.2), OUT)
    c.on(ell(34, 50, 16.5, 12.3, 8.3, 3.4), '#6c2a2a')
    k = ell(34, 50, 16.5, 10.6, 8.3, 3.4)
    c.on(k, '#a8463a'); c.on(k & (xs + ys * 2 < 34), '#c4604c'); c.on(k & ((xs == 12) | (xs == 21) | (ys == 11)), '#d2b890'); c.px(16, 11, '#6c2a2a'); c.px(17, 11, '#6c2a2a')
    return c


def till():
    """where you pay, if he remembers to ask: an army desk of grey steel, a brass-keyed till, a black telephone, bills on a spike
    that nobody has sent. Canvas 62 x 66, foot (31, 60)"""
    c = Cv(62, 66)
    F = 60
    G = ['#2b3331', '#465250', '#66736d', '#87938a', '#abb4a6', '#cfd4c4']
    # one pedestal of drawers at the left, one leg at the right, a board between them
    c.r(24, 38, 54, 52, OUT); c.r(25, 39, 53, 51, G[1]); c.r(25, 39, 53, 40, G[0]); c.r(25, 51, 53, 51, G[0])
    c.r(26, 42, 52, 42, G[2]); c.r(26, 49, 52, 49, G[0])
    c.box(52, 36, 57, F, G[2]); c.r(53, 37, 53, F - 1, G[4]); c.r(56, 37, 56, F - 1, G[1]); c.r(51, F - 1, 58, F, OUT); c.r(52, F - 1, 57, F - 1, RUB[3])
    c.box(4, 36, 24, F - 2, G[2]); c.r(5, 37, 5, F - 3, G[4]); c.r(23, 37, 23, F - 3, G[1])
    c.r(5, F - 2, 8, F, OUT); c.r(20, F - 2, 23, F, OUT)
    for (y0, y1) in ((38, 43), (45, 56)):
        c.r(7, y0, 22, y1, G[0]); c.r(7, y0, 21, y1 - 1, G[3]); c.r(7, y0, 21, y0, G[4]); c.r(7, y1 - 1, 21, y1 - 1, G[2])
    c.r(11, 40, 17, 41, OUT); c.r(11, 40, 17, 40, STL[5]); c.r(11, 50, 17, 51, OUT); c.r(11, 50, 17, 50, STL[5])
    c.r(10, 46, 18, 48, PAP[2]); c.r(11, 47, 16, 47, STL[1])                                                # a card in its holder
    c.r(18, 53, 21, 55, '#7c4428'); c.r(18, 53, 19, 53, '#ab6a3c')
    # the top: brown lino in a steel edge, worn through where an elbow goes
    c.r(1, 23, 60, 36, OUT)
    c.r(2, 24, 59, 32, '#6c4436'); c.r(2, 24, 59, 24, '#8e6048'); c.r(2, 31, 59, 31, '#54342c')
    c.r(2, 33, 59, 35, G[4]); c.r(2, 33, 59, 33, G[5]); c.r(2, 35, 59, 35, G[2])
    c.r(30, 28, 39, 30, '#9c745a'); c.r(32, 29, 37, 29, '#b8947a')
    # the till: a small cast one, its keys brass, its drawer not quite home
    c.box(4, 13, 24, 29, '#4c2a2a'); c.r(5, 14, 6, 28, '#7c4a40'); c.r(23, 14, 23, 28, '#331a1e')
    c.on(poly(62, 66, [(5, 13), (8, 4), (20, 4), (23, 13)]), OUT); c.on(poly(62, 66, [(6, 12), (9, 5), (19, 5), (22, 12)]), '#64383a')
    c.on(poly(62, 66, [(7, 7), (9, 2), (19, 2), (21, 7)]), OUT); c.on(poly(62, 66, [(9, 6), (10, 3), (18, 3), (19, 6)]), '#b48878'); c.r(9, 6, 19, 6, '#8a5c50')      # its lid, seen from above
    c.box(10, 0, 18, 4, BRS[2]); c.r(11, 1, 17, 1, BRS[3]); c.r(12, 2, 16, 3, '#e9e2c8'); c.px(13, 2, OUT); c.px(13, 3, OUT); c.px(15, 2, OUT); c.px(15, 3, OUT)
    for (y, xs_) in ((8, (9, 12, 15, 18)), (11, (8, 11, 14, 17, 20)), (14, (8, 11, 14, 17, 20))):
        for x in xs_:
            c.r(x, y, x + 1, y + 1, BRS[2]); c.px(x, y, BRS[3])
    c.r(20, 14, 21, 15, '#a4382e')                                                                        # one key's a red bead: the brass went down the bench
    c.box(5, 19, 25, 27, '#64383a'); c.r(6, 20, 24, 20, '#a07060'); c.r(12, 23, 17, 24, OUT); c.r(12, 23, 17, 23, BRS[3]); c.r(5, 28, 26, 29, '#331a1e')
    bar(c, (25, 17), (29, 13), 1, STL[4]); c.r(28, 11, 30, 13, OUT); c.r(29, 12, 29, 12, '#a4382e')
    # bills on their spike
    c.r(36, 8, 36, 27, STL[4]); c.px(36, 7, STL[5]); c.r(33, 28, 39, 28, OUT); c.r(34, 27, 38, 27, STL[2])
    for (i, (x, w, q)) in enumerate(((32, 9, PAP[3]), (31, 9, '#d8b0a4'), (33, 8, PAP[2]), (31, 10, PAP[3]), (32, 8, '#b4c4c4'), (31, 9, PAP[1]))):
        y = 14 + i * 2
        c.r(x, y, x + w, y + 2, OUT); c.r(x + 1, y, x + w - 1, y + 1, q); c.r(x + 1, y + 1, x + w - 1, y + 1, M(q, PAP[0], .5))
    c.px(36, 13, STL[5]); c.r(33, 14, 35, 14, '#a4382e')
    # the telephone
    c.on(poly(62, 66, [(43, 30), (45, 21), (55, 21), (58, 30)]), OUT); c.on(poly(62, 66, [(44, 29), (46, 22), (54, 22), (57, 29)]), RUB[2])
    c.r(46, 22, 46, 28, RUB[4]); c.r(45, 27, 45, 29, RUB[4])
    disc(c, 51, 26, 3.4, 2.7, '#d8d2bc', RUB[0])
    for (a, e) in ((-2, 0), (2, 0), (-1, -2), (1, -2), (-1, 2), (1, 2)):
        c.px(51 + a, 26 + e, RUB[1])
    c.px(51, 26, BRS[2])
    c.r(41, 16, 60, 19, OUT); c.r(41, 17, 46, 22, OUT); c.r(55, 17, 60, 22, OUT); c.r(42, 17, 59, 18, RUB[2]); c.r(42, 17, 45, 21, RUB[2]); c.r(56, 17, 59, 21, RUB[2])
    c.r(42, 17, 57, 17, RUB[4]); c.r(42, 18, 42, 20, RUB[4])
    return c


def compressor():
    """the air compressor: a riveted tank lying on two feet and a pair of wheels, a finned pump on its back, the flywheel and its belt, a gauge that has stopped at the wrong number.
    Hammered green, oily where hands go. Canvas 60 x 56, foot (29, 50)"""
    c = Cv(60, 56)
    F = 50
    ys, xs = grid(60, 56)
    G = ['#17282a', '#25423e', '#37605a', '#528076', '#7ea698', '#b9d0ba']
    # behind: the far foot
    c.box(44, 42, 49, F - 2, G[0])
    # the tank: a long capsule, lit along its shoulder
    t = rect(60, 56, 10, 27, 48, 43) | ell(60, 56, 11, 35, 8.3, 8.3) | ell(60, 56, 48, 35, 8.3, 8.3)
    c.on(t, OUT); i = t & ~K.C.Y.edge(t)
    for (a, e, q) in ((27, 28, 3), (29, 30, 4), (31, 34, 3), (35, 38, 2), (39, 41, 1), (42, 43, 0)):
        c.on(i & (ys >= a) & (ys <= e), G[q])
    c.r(9, 30, 40, 30, G[5]); c.on(i & (ys == 41) & (xs > 10), G[1])
    for x in (12, 47):                                                                                      # the welds of its ends, rivets along them
        c.on(i & (xs == x), G[1]); c.on(i & (xs == x + 1), G[4])
        for y in (31, 34, 37, 40):
            c.px(x + 2, y, G[5]); c.px(x + 2, y + 1, G[0])
    # a brass plate, a drain cock and what it's let go
    c.box(24, 33, 35, 39, BRS[2]); c.r(25, 34, 34, 34, BRS[3]); c.r(27, 36, 32, 36, BRS[0]); c.r(27, 37, 30, 37, BRS[0])
    c.r(38, 43, 40, 46, OUT); c.r(39, 43, 39, 45, BRS[2]); c.px(39, 47, '#a4623a')
    for (x, y, w) in ((17, 40, 5), (36, 41, 4), (51, 39, 3), (5, 38, 3)):
        c.r(x, y, x + w - 1, y, '#8a4c2c')
    # its near foot and its wheel
    c.on(poly(60, 56, [(40, 43), (48, 43), (50, F), (38, F)]), OUT); c.on(poly(60, 56, [(41, 43), (47, 43), (48, F - 1), (40, F - 1)]), G[2]); c.r(41, 44, 41, F - 1, G[4])
    disc(c, 14, 43, 7, 7, RUB[2]); c.on(ell(60, 56, 14, 43, 7, 7) & (xs + ys < 53), RUB[4]); disc(c, 14, 43, 4, 4, '#9c3c32'); c.on(ell(60, 56, 14, 43, 4, 4) & (xs + ys < 56), '#cc6a50'); disc(c, 14, 43, 1, 1, STL[4])
    # the pump: a crankcase, a finned cylinder, its head
    c.on(poly(60, 56, [(9, 27), (11, 18), (24, 18), (26, 27)]), OUT); c.on(poly(60, 56, [(10, 26), (12, 19), (23, 19), (25, 26)]), G[2]); c.r(12, 19, 12, 25, G[4]); c.r(11, 26, 25, 26, G[0])
    c.r(12, 5, 23, 18, OUT)
    for y in range(7, 18, 3):
        c.r(11, y, 24, y + 1, OUT); c.r(12, y, 23, y, STL[4]); c.r(12, y + 1, 23, y + 1, STL[2]); c.r(12, y, 14, y, STL[5])
        c.r(13, y + 2, 22, y + 2, STL[0])
    c.box(12, 1, 23, 7, G[3]); c.r(13, 2, 22, 2, G[5]); c.r(13, 6, 22, 6, G[1]); c.r(16, 0, 19, 1, OUT); c.r(17, 0, 18, 1, STL[4])
    # copper pipe down to the tank
    for (a, b, e, f) in ((24, 3, 29, 5), (28, 4, 30, 28)):
        c.r(a, b, e, f, OUT)
    c.r(24, 4, 29, 4, '#d08a54'); c.r(29, 4, 29, 27, '#d08a54'); c.r(28, 9, 28, 9, OUT); c.r(27, 26, 31, 28, OUT); c.r(28, 27, 30, 27, '#e8b078')
    # the motor, and the flywheel it drives
    c.box(34, 17, 50, 28, STL[2]); c.r(35, 18, 49, 18, STL[4]); c.r(35, 19, 49, 20, STL[3]); c.r(35, 27, 49, 27, STL[0])
    for x in (38, 41, 44):
        c.r(x, 20, x, 26, STL[1])
    c.r(50, 21, 52, 24, OUT); c.px(51, 22, STL[4])
    # the gauge on its stalk, and the red knob
    c.r(41, 11, 43, 17, OUT); c.r(42, 12, 42, 17, BRS[2]); disc(c, 42, 8, 4.4, 4.4, '#ece6d2', OUT); c.on(ell(60, 56, 42, 8, 4.4, 4.4) & ~ell(60, 56, 42, 8, 3.4, 3.4), BRS[2])
    c.r(42, 8, 44, 8, '#a4382e'); c.px(42, 8, OUT); c.px(40, 6, STL[2]); c.px(42, 5, STL[2]); c.px(44, 6, STL[2])
    c.r(46, 15, 49, 17, OUT); c.r(47, 15, 48, 16, '#c04a38')
    # the belt's guard: a wire hoop, the belt inside
    w = ell(60, 56, 17, 22, 6.4, 6.4)
    c.on(w, OUT); c.on(ell(60, 56, 17, 22, 5.4, 5.4), G[1]); c.on(ell(60, 56, 17, 22, 5.4, 5.4) & (xs + ys < 37), G[3])
    for (a, e) in ((0, -3), (0, 3), (-3, 0), (3, 0)):
        c.px(17 + a, 22 + e, OUT); c.px(17 + a // 2, 22 + e // 2, G[4])
    disc(c, 17, 22, 1.4, 1.4, STL[4])
    out = ell(60, 56, 17, 22, 7.3, 7.3) | ell(60, 56, 36, 22, 4.5, 4.5) | poly(60, 56, [(17, 15), (36, 18), (36, 26), (17, 29)])           # the belt: once round the big wheel, once round the small
    inn = ell(60, 56, 17, 22, 5.6, 5.6) | ell(60, 56, 36, 22, 2.8, 2.8) | poly(60, 56, [(17, 17), (36, 20), (36, 24), (17, 27)])
    bl = out & ~inn
    c.on(bl, RUB[1]); c.on(bl & (ys < 19), RUB[4]); c.on(bl & (ys < 22) & (xs < 13), RUB[3])
    disc(c, 36, 22, 3, 3, STL[3]); c.px(35, 21, STL[5]); c.px(36, 22, OUT)
    return c


def stove(lit=False):
    """a stove Hollis welded out of a drum lying on its side: angle-iron legs, a door cut from the same steel, a pipe with one patched length, and on its hob a pan with his lunch in it.
    Canvas 48 x 120, foot (22, 114)"""
    c = Cv(48, 120)
    F = 114
    ys, xs = grid(48, 120)
    R = ['#1c1719', '#32282a', '#4c3a36', '#6e5044', '#977055', '#c49a72']                                    # black gone brown with heat
    # pipe: two lengths and an elbow of a third, the patch held with wire
    c.r(27, 0, 36, 74, OUT)
    c.r(28, 0, 35, 74, R[2]); c.r(29, 0, 30, 74, R[4]); c.r(28, 0, 28, 74, R[3]); c.r(33, 0, 35, 74, R[1])
    for (y, q) in ((14, 0), (45, 0)):
        c.r(26, y, 37, y + 3, OUT); c.r(27, y + 1, 36, y + 2, R[3]); c.r(28, y + 1, 31, y + 1, R[5]); c.r(34, y + 1, 36, y + 2, R[1])
    c.r(26, 28, 37, 36, OUT); c.r(27, 29, 36, 35, '#5a4c48'); c.r(28, 29, 30, 35, '#86746a'); c.r(34, 29, 36, 35, '#3c3234')
    c.r(28, 60, 35, 74, R[1]); c.r(29, 60, 30, 74, '#7a4836'); c.r(28, 68, 35, 74, '#5c3030'); c.r(29, 68, 31, 74, '#9a5038')       # blued and reddened near the fire
    # legs
    for (a, b, e, g) in ((9, 97, 5, F), (35, 97, 40, F)):
        bar(c, (a, b), (e, g - 1), 3, R[1], R[3]); c.r(e - 2, g - 1, e + 4, g, OUT)
    c.r(12, 104, 34, 106, OUT); c.r(12, 105, 34, 105, R[3])
    # its body: the drum's round end toward us
    b = ell(48, 120, 22, 88, 19.3, 17.3)
    c.on(b, OUT)
    e = ell(48, 120, 22, 88, 18.3, 16.3)
    c.on(e, R[2]); c.on(e & ((xs - 22) + (ys - 88) < -13), R[3]); c.on(e & ((xs - 22) + (ys - 88) > 12), R[1])
    rim = e & ~ell(48, 120, 22, 88, 16.3, 14.3)
    c.on(rim, R[3]); c.on(rim & ((xs - 22) + (ys - 88) < -10), R[5]); c.on(rim & ((xs - 22) + (ys - 88) > 8), R[1])
    c.on(ell(48, 120, 22, 88, 16.3, 14.3) & ~ell(48, 120, 22, 88, 15.3, 13.3), R[0])
    # the hob: a plate welded flat across the top, its face to us; the flue stands in a collar on it; the pan where it stays warm
    c.on(poly(48, 120, [(8, 66), (38, 66), (42, 74), (42, 78), (3, 78), (3, 74)]), OUT)
    c.on(poly(48, 120, [(9, 67), (37, 67), (41, 74), (4, 74)]), R[3]); c.r(9, 67, 37, 67, R[4]); c.r(4, 75, 41, 77, R[1]); c.r(4, 75, 41, 75, R[4]); c.on(poly(48, 120, [(24, 72), (36, 69), (40, 73), (30, 74)]), R[2])
    c.on(ell(48, 120, 31.5, 70, 7.4, 3.4), OUT); c.on(ell(48, 120, 31.5, 69.6, 6.4, 2.6), R[4]); c.r(27, 60, 36, 69, OUT); c.r(28, 60, 35, 69, R[1]); c.r(29, 60, 30, 69, '#9a5038'); c.r(31, 64, 32, 69, '#5c3030')
    c.on(ell(48, 120, 14, 70, 8.4, 3.4), OUT); c.on(ell(48, 120, 14, 69.4, 7.4, 2.8), STL[4]); c.on(ell(48, 120, 14, 69.4, 5.4, 1.8), '#8c4a2a'); c.r(10, 69, 13, 69, '#c8763a')
    # the door: cut out and hung again, hinges off a gate, a bolt for a latch, a slot for the draught
    d = poly(48, 120, [(12, 80), (32, 80), (32, 97), (12, 97)])
    c.on(d, OUT); c.r(13, 81, 31, 96, R[2]); c.r(13, 81, 31, 81, R[4]); c.r(13, 81, 13, 96, R[4]); c.r(31, 82, 31, 96, R[1]); c.r(14, 96, 31, 96, R[1])
    for y in (83, 92):
        c.r(9, y, 18, y + 2, OUT); c.r(10, y + 1, 17, y + 1, R[4]); c.px(16, y + 1, STL[5])
    c.r(28, 87, 34, 90, OUT); c.r(29, 88, 33, 89, STL[3]); c.r(29, 88, 31, 88, STL[5])
    fire = ('#ffe9a0', '#ffb347', '#e8662c')
    for x in range(19, 28, 3):                                                                              # the slots
        c.r(x, 84, x + 1, 89, OUT)
        c.r(x, 85, x + 1, 88, fire[1] if lit else '#5c2a22'); c.r(x, 87, x + 1, 88, fire[0] if lit else '#8c3c2a')
    c.r(17, 93, 29, 95, OUT); c.r(18, 94, 28, 94, fire[2] if lit else '#4a2420')
    if lit:
        c.r(21, 94, 25, 94, fire[0])
    return c


def pegboard():
    """what hangs over the bench: hardboard on battens, every tool in a line of faded paint, one line with nothing in it. 82 x 38"""
    c = Cv(82, 38)
    H = ['#6a5038', '#8c6c4a', '#b08e64', '#c8a87c', '#dcc298']
    c.box(0, 0, 81, 37, H[2]); c.r(1, 1, 80, 1, H[4]); c.r(1, 1, 1, 36, H[3]); c.r(1, 36, 80, 36, H[1]); c.r(80, 1, 80, 36, H[1])
    for y in range(4, 35, 4):
        for x in range(5, 79, 4):
            c.px(x, y, H[1])
    for (x, y) in ((3, 3), (78, 3), (3, 34), (78, 34)):
        c.px(x, y, STL[4])
    P = {'k': OUT, 'L': STL[5], 'i': STL[4], 'd': STL[3], 'D': STL[2], 'r': '#b07a5e'}
    o = Cv(82, 38)                                                                                           # the tools, on a sheet of their own
    # a claw hammer
    o.r(6, 6, 16, 10, OUT); o.r(7, 7, 15, 9, STL[3]); o.r(7, 7, 15, 7, STL[5]); o.px(6, 10, OUT); o.r(10, 10, 13, 31, OUT); o.r(11, 11, 12, 30, OAK[4]); o.r(11, 11, 11, 30, OAK[5]); o.r(11, 24, 12, 30, '#3c3a48')
    # two spanners, open jaws up, the long and the short; the same outline once more with nothing in it: BORROWED MY GOOD SPANNER
    HD = """\
.k...k.
kLk.kik
kLk.kik
kLikidk
.kLidk.
..kLk.."""
    for (x, L) in ((19, 31), (28, 25)):
        o.grid(x, 4, HD, P); o.r(x + 2, 10, x + 4, L, OUT); o.r(x + 3, 9, x + 3, L - 1, STL[5]); o.r(x + 1, L - 1, x + 5, L + 3, OUT); o.r(x + 2, L, x + 4, L + 2, STL[4]); o.px(x + 3, L + 1, OUT); o.px(x + 4, L + 2, STL[2])
    c.grid(37, 4, """\
.r...r.
r.r.r.r
r.r.r.r
r..r..r
.r...r.
..r.r..""", P)
    c.r(39, 10, 39, 28, P['r']); c.r(41, 10, 41, 28, P['r']); c.r(38, 29, 38, 32, P['r']); c.r(42, 29, 42, 32, P['r']); c.r(39, 33, 41, 33, P['r']); c.px(40, 31, P['r'])
    # a hacksaw
    o.r(47, 5, 66, 7, OUT); o.r(48, 6, 65, 6, STL[4]); o.r(47, 6, 49, 14, OUT); o.r(48, 6, 48, 13, STL[4]); o.r(47, 12, 65, 15, OUT); o.r(48, 13, 65, 13, STL[5]); o.r(48, 14, 65, 14, STL[2])
    o.r(64, 5, 69, 17, OUT); o.r(65, 6, 68, 16, '#2f5e52'); o.r(65, 6, 65, 16, '#6a9c86'); o.r(66, 9, 67, 13, H[2])
    # pliers, jaws up
    o.grid(48, 19, """\
..kkkk..
..kLdk..
.kLkkdk.
.kLikdk.
..kLdk..
..koOk..
.ko..Ok.
.ko..Ok.
ko....Ok
ko....Ok
ko....Ok
.k....k.""", dict(P, o='#e0ac58', O='#b07c34'))
    # a screwdriver rack
    o.r(60, 24, 78, 26, OUT); o.r(61, 25, 77, 25, OAK[4])
    for (x, q, h) in ((62, '#a8463a', '#d47860'), (68, '#b8862c', '#e6c068'), (74, '#46687e', '#7ea2b4')):
        o.r(x, 18, x + 3, 24, OUT); o.r(x + 1, 19, x + 2, 23, q); o.r(x + 1, 19, x + 1, 23, h); o.r(x + 1, 27, x + 2, 33 - (x % 5), STL[3]); o.r(x + 1, 27, x + 1, 33 - (x % 5), STL[5])
    a = o.m
    g = np.pad(a, 2)
    ring = np.zeros_like(a)
    for (u, v) in ((0, 2), (4, 2), (2, 0), (2, 4), (1, 1), (3, 3), (1, 3), (3, 1)):
        ring |= g[u:u + a.shape[0], v:v + a.shape[1]]
    c.on(ring & ~a & rect(82, 38, 2, 2, 79, 35), P['r'])                                                       # the painted lines, two px out
    near = g[1:-3, 2:-2] | g[3:-1, 2:-2] | g[2:-2, 1:-3] | g[2:-2, 3:-1]
    c.on(near & ~a, H[2])
    sh = g[1:-3, 1:-3]
    c.on(sh & ~a, H[0])                                                                                      # each its own shade, a px down and right
    c.over(o)
    return c


def hose():
    """the air line: red rubber in four loops over half a wheel rim, its brass end hanging. 34 x 56"""
    c = Cv(34, 56)
    ys, xs = grid(34, 56)
    R = ['#4e1c20', '#8a302c', '#b84a3c', '#dc8468']
    for (cx, cy, rx, ry) in ((17, 21, 15, 18), (16, 22, 12, 16), (18, 20, 9.5, 15), (17, 22, 6.6, 12)):
        r = np.hypot((xs - cx) / rx, (ys - cy) / ry); k = np.abs(r - .9) * rx
        c.on(k < 2, OUT); c.on(k < 1.1, R[2]); c.on((k < 1.1) & ((xs - cx) + (ys - cy) * .6 < -5), R[3]); c.on((k < 1.1) & ((xs - cx) + (ys - cy) * .6 > 6), R[1])
    c.on(poly(34, 56, [(7, 8), (12, 4), (21, 4), (26, 8), (24, 12), (9, 12)]), OUT); c.on(poly(34, 56, [(8, 8), (12, 5), (21, 5), (25, 8), (23, 11), (10, 11)]), STL[3]); c.r(12, 5, 20, 5, STL[5]); c.r(11, 10, 22, 10, STL[1]); c.r(16, 7, 17, 8, OUT)
    bar(c, (24, 32), (25, 47), 2, R[2], R[3]); c.r(23, 47, 28, 50, OUT); c.r(24, 48, 27, 49, BRS[2]); c.px(24, 48, BRS[3]); c.r(24, 51, 27, 54, OUT); c.r(25, 51, 26, 53, STL[4])
    return c


def belts():
    """fan belts on three nails, every one a different length, a paper tag on each; a hubcap off something that never came back for it. 50 x 34"""
    c = Cv(50, 34)
    ys, xs = grid(50, 34)
    for (x, w, h, sw) in ((1, 9, 31, 0), (12, 8, 25, 1), (22, 10, 21, 0)):
        o = poly(50, 34, [(x + w // 2 - 1, 2), (x + w // 2 + 1, 2), (x + w + sw, h - 7), (x + w - 1, h - 1), (x + w // 2, h), (x + 1, h - 1), (x + sw, h - 7)])
        a = o
        for _ in range(3):
            a = a & ~K.C.Y.edge(a)
        b = o & ~K.C.Y.edge(o)
        c.on(o & ~a, OUT); c.on(b & K.C.Y.edge(b), RUB[3]); c.on(b & K.C.Y.edge(b) & (xs < x + w // 2), RUB[4])
        c.r(x + w // 2 - 1, 0, x + w // 2 + 1, 2, OUT); c.px(x + w // 2, 1, STL[5])
        c.r(x + w - 3, h - 11, x + w + 2, h - 6, OUT); c.r(x + w - 2, h - 10, x + w + 1, h - 7, PAP[2 + sw]); c.r(x + w - 1, h - 9, x + w, h - 9, STL[1])
    disc(c, 42, 12, 6, 6, STL[3]); m = ell(50, 34, 42, 12, 6.25, 6.25)
    c.on(m & (xs + ys < 50), STL[5]); c.on(m & (xs + ys > 59), STL[2]); disc(c, 42, 12, 2.4, 2.4, STL[4], STL[2]); c.px(41, 10, '#ffffff'); c.r(41, 13, 43, 13, STL[2])
    return c


def benchlamp(lit=False):
    """a green enamel shade on a scissor arm that has lost one screw. 34 x 34"""
    c = Cv(34, 34)
    E = ['#1c3a30', '#2f5e4a', '#4e8468', '#8ab898']
    c.box(26, 2, 32, 12, STL[2]); c.r(27, 3, 27, 11, STL[4])
    for (a, b) in (((26, 5), (19, 10)), ((26, 9), (19, 4)), ((19, 5), (12, 10)), ((19, 9), (12, 5))):
        bar(c, a, b, 1, STL[4])
    c.r(11, 6, 13, 14, OUT); c.r(12, 7, 12, 13, BRS[2])
    c.on(poly(34, 34, [(8, 13), (16, 13), (24, 24), (0, 24)]), OUT); c.on(poly(34, 34, [(9, 14), (15, 14), (22, 23), (2, 23)]), E[1]); c.on(poly(34, 34, [(9, 14), (12, 14), (8, 23), (2, 23)]), E[2]); c.r(9, 14, 10, 15, E[3]); c.r(5, 20, 6, 21, E[3])
    c.r(18, 21, 20, 23, '#1c1719')                                                                         # chipped to the iron
    c.r(1, 24, 23, 25, OUT); c.r(2, 24, 22, 24, '#fff2c0' if lit else '#cfc8ac')
    c.on(ell(34, 34, 12, 26, 3.3, 2.3), OUT); c.r(10, 25, 14, 27, '#fffbe0' if lit else '#e8e0c4')
    return c


def keys():
    """whose car is whose: a strip of skirting board with eight cup hooks, tags in three hands, one tag with no key. 38 x 26"""
    c = Cv(38, 26)
    c.box(0, 0, 37, 24, OAK[2]); c.r(1, 1, 36, 1, OAK[4]); c.r(1, 2, 1, 23, OAK[3]); c.r(1, 12, 36, 12, OAK[1]); c.r(1, 23, 36, 23, OAK[1])
    for (i, (q, L)) in enumerate((('#d8d0b0', 5), ('#a84a3c', 6), ('#d8d0b0', 4), ('#5c86a0', 5), ('#d8d0b0', 6), ('#d6a23c', 0), ('#d8d0b0', 5), ('#6a9c70', 4))):
        x, y = 4 + (i % 4) * 9, 3 + (i // 4) * 11
        c.r(x, y, x + 1, y, BRS[3]); c.r(x, y + 1, x + 4, y + 4, OUT); c.r(x + 1, y + 2, x + 3, y + 3, q)
        if L:
            c.r(x, y + 4, x, y + 3 + L, STL[4]); c.px(x + 1, y + 2 + L, STL[4]); c.px(x, y + 4, STL[5])
    return c


def suit():
    """his other boiler suit, hung up by the loop in its collar from one peg: blue once, folded in on itself, both sleeves fallen together in front, both legs in one hang, oil that won't
    boil out. An ochre rag tucked through a side buckle. 22 x 58"""
    c = Cv(22, 58)
    ys, xs = grid(22, 58)
    B = ['#1f2c40', '#30445c', '#456079', '#6c8898', '#9cb0b4']
    # the peg, a turned one on its own rose, the loop over it
    b = poly(22, 58, [(9, 5), (12, 5), (14, 10), (15, 17), (16, 27), (17, 40), (18, 52), (16, 55), (12, 54), (8, 56), (4, 53), (5, 40), (6, 27), (6, 17), (7, 10)])
    c.on(b, OUT); i = b & ~K.C.Y.edge(b)
    c.on(i, B[2])
    for (P, q) in (([(9, 6), (8, 12), (7, 28), (6, 52)], 3), ([(11, 8), (11, 20), (10, 34), (9, 54)], 0), ([(13, 11), (14, 24), (15, 38), (15, 53)], 1), ([(12, 9), (12, 22), (12, 36), (12, 53)], 3), ([(10, 10), (9, 24), (8, 40), (7, 53)], 1), ([(14, 14), (15, 27), (16, 40), (17, 52)], 0)):
        for (a, e), (f, g) in zip(P, P[1:]):                                                            # its folds: they all run down from the one loop
            for t in range(g - e + 1):
                x = int(round(a + (f - a) * t / (g - e)))
                if i[e + t, x]:
                    c.px(x, e + t, B[q])
    # the sleeves, slipped to the front and hanging as they fell: one long, one caught up in itself
    for (Q, q) in (([(8, 12), (11, 12), (11, 34), (9, 38), (7, 36)], 2), ([(12, 13), (14, 14), (15, 30), (13, 32), (12, 30)], 1)):
        k = poly(22, 58, Q); c.on(k, B[0]); e = k & ~K.C.Y.edge(k); c.on(e, B[q]); c.on(e & ~np.roll(e, 1, 1), B[q + 2 if q < 3 else 4])
    c.r(8, 35, 10, 35, B[4]); c.r(13, 30, 14, 30, B[3])                                                   # their cuffs
    c.r(8, 6, 13, 9, B[0]); c.r(8, 6, 11, 6, B[3]); c.r(9, 7, 12, 8, B[1]); c.px(10, 9, B[4])                 # the collar, bunched
    c.r(10, 0, 11, 5, OUT); c.r(9, 1, 12, 4, OUT); c.r(10, 2, 11, 3, OAK[4]); c.px(10, 2, OAK[5]); c.px(9, 5, B[4]); c.px(12, 5, B[4])
    c.r(6, 24, 7, 25, STL[4])                                                                             # a buckle, the rag through it
    c.on(poly(22, 58, [(3, 25), (7, 26), (6, 31), (7, 36), (3, 35), (2, 30)]), OUT); c.on(poly(22, 58, [(4, 26), (6, 27), (5, 31), (6, 34), (4, 34), (3, 30)]), '#b48a34'); c.r(4, 27, 4, 33, '#dcb860'); c.px(5, 33, '#6e5020')
    for (x, y, w) in ((12, 26, 2), (8, 43, 2), (14, 47, 2), (10, 50, 2)):
        c.r(x, y, x + w - 1, y + 1, B[0])
    return c


def broom():
    """what Wes is for: a push broom put away on end, its head on the floor hard by the wall, the handle's end in the angle of the bricks, bristles worn to a slant. Canvas 28 x 78, foot (15, 72)"""
    c = Cv(28, 78)
    bar(c, (2, 2), (12, 64), 2, OAK[4], OAK[5], OAK[2])
    c.r(1, 2, 5, 5, OUT); c.r(2, 3, 4, 4, '#a4382e')                                                      # a turn of red tape at its end
    c.on(poly(28, 78, [(3, 63), (24, 63), (24, 68), (3, 68)]), OUT); c.r(4, 64, 23, 67, '#a4382e'); c.r(4, 64, 23, 64, '#d47860'); c.r(4, 67, 23, 67, '#6c2222'); c.r(11, 63, 14, 66, STL[3]); c.r(11, 63, 14, 63, STL[5])
    for x in range(4, 24):
        h = 73 - (x // 8) - (x % 3 == 0)
        c.r(x, 68, x, h, ('#8c6a34', '#b48c4c', '#d0aa64')[(x * 5) % 3]); c.px(x, h + 1, OUT)
    c.r(3, 68, 3, 73, OUT); c.r(24, 68, 24, 71, OUT)
    return c


def pendant(lit=False):
    """over the till: a white enamel dish on its flex, flyblown, a pull string with a nut on the end. 34 x 30"""
    c = Cv(34, 30)
    c.r(16, 0, 17, 9, OUT); c.r(15, 8, 18, 12, OUT); c.r(16, 9, 17, 11, BRS[2])
    c.on(poly(34, 30, [(12, 12), (21, 12), (32, 19), (32, 21), (1, 21), (1, 19)]), OUT)
    c.on(poly(34, 30, [(13, 13), (20, 13), (30, 19), (3, 19)]), '#c9c6b4'); c.on(poly(34, 30, [(13, 13), (16, 13), (12, 19), (3, 19)]), '#ece8d4'); c.r(24, 18, 30, 19, '#97947f'); c.r(2, 20, 31, 20, '#2f4c66')
    c.r(21, 15, 22, 16, '#3a2620'); c.px(8, 18, '#97947f')
    c.on(ell(34, 30, 16.5, 22, 4.3, 3.3), OUT); c.r(14, 21, 19, 23, '#fff6cc' if lit else '#d8d2b4'); c.r(15, 24, 18, 24, '#ffe08a' if lit else '#b0aa8c')
    c.r(26, 21, 26, 27, '#8a836c'); c.r(25, 27, 27, 29, OUT); c.px(26, 28, BRS[2])
    return c


def swin(c, q, night, card=None):
    """a workshop window: steel bars, four panes by three, puttied by different hands; a pane of card where a stone came in; a deep brick sill with things left on it"""
    x = K.px_(q)
    c.r(x - 23, 15, x + 23, 17, '#4a2a26'); c.r(x - 23, 18, x + 23, 20, OUT)                                    # a lintel of bricks on end
    for i in range(-22, 23, 5):
        c.r(x + i, 12, x + i + 3, 18, '#8a5244'); c.r(x + i, 12, x + i + 3, 12, '#a86c58'); c.r(x + i + 4, 12, x + i + 4, 18, '#4a2a26')
    c.r(x - 21, 19, x + 21, 61, OUT)
    c.r(x - 20, 20, x + 20, 60, '#3d4a48'); c.r(x - 20, 20, x + 20, 20, '#5e6e68'); c.r(x - 20, 20, x - 20, 60, '#5e6e68')
    A = ('#0f1626', '#16203a', '#22304e') if night else ('#6f97a4', '#9cbec0', '#cfe2da')
    for i in range(4):
        for j in range(3):
            a, b = x - 18 + i * 10, 22 + j * 13
            c.r(a, b, a + 7, b + 10, A[1]); c.r(a, b + 7, a + 7, b + 10, A[0])
            if (i, j) == card:
                c.r(a, b, a + 7, b + 10, '#8a6a44' if not night else '#4c3a30'); c.r(a, b, a + 7, b, '#ac8a5c' if not night else '#5e4a3a'); c.r(a + 1, b + 3, a + 5, b + 3, '#6a4c30' if not night else '#3a2a24')
                c.r(a - 1, b - 1, a + 1, b, PAP[2]); c.r(a + 6, b + 9, a + 8, b + 10, PAP[2])
                continue
            for t in range(8):                                                                             # one bright bar over all the panes
                for u in range(11):
                    v = (i * 10 + t) + (j * 13 + u)
                    if v in range(19, 24) or v in range(27, 29):
                        c.px(a + t, b + u, A[2])
            c.r(a, b + 10, a + 7, b + 10, '#4d6266' if not night else '#141a28')                               # dust in the corners
            c.px(a, b + 9, '#4d6266' if not night else '#141a28')
    c.r(x - 24, 61, x + 24, 66, OUT); c.r(x - 23, 62, x + 23, 64, '#a08e80'); c.r(x - 23, 62, x + 23, 62, '#c4b4a2'); c.r(x - 23, 65, x + 23, 65, '#6e5c54')


def slab(c, fl):
    """his floor: poured in bays by a man and a cousin, floated by hand in long arcs, darker where it's been hosed"""
    ys, xs = grid(c.w, c.h)
    rng = np.random.default_rng(11)
    c.on(fl, CON[2])
    for _ in range(26):                                                                                     # clouds in it, soft-edged, wider than they're deep
        a, b, rx, ry = rng.integers(10, c.w - 10), rng.integers(104, c.h - 14), rng.integers(16, 52), rng.integers(4, 11)
        q = M(CON[2], CON[3], .28) if rng.random() < .62 else M(CON[1], CON[2], .72)
        t = np.arctan2(ys - b, xs - a)
        r = np.hypot((xs - a) / rx, (ys - b) / ry) + .13 * np.sin(t * 3 + a) + .08 * np.sin(t * 7 + b)
        c.on(fl & (r < .82), q); c.on(fl & (r >= .82) & (r < 1) & ((xs + ys * 2) % 4 < 2), q)
    for _ in range(150):                                                                                    # trowel marks: short, a pixel's bend in each
        a, b, n = int(rng.integers(14, c.w - 30)), int(rng.integers(103, c.h - 15)), int(rng.integers(5, 17))
        q = M(CON[1], CON[2], .45) if rng.random() < .6 else M(CON[2], CON[3], .6)
        c.on(fl & rect(c.w, c.h, a, b, a + n // 2, b), q); c.on(fl & rect(c.w, c.h, a + n // 2 + 1, b + 1, a + n, b + 1), q)
    for _ in range(90):
        c.on(fl & rect(c.w, c.h, *(lambda a, b: (a, b, a, b))(int(rng.integers(14, c.w - 14)), int(rng.integers(103, c.h - 14)))), CON[0] if rng.random() < .5 else CON[4])
    for x in (132, 252, 372):
        c.on(fl & (xs == x), CON[0]); c.on(fl & (xs == x + 1), M(CON[3], CON[4], .3))
    for y in (196, 292):
        c.on(fl & (ys == y), CON[0]); c.on(fl & (ys == y + 1), M(CON[3], CON[4], .3))


def shell(night=False):
    c = K.room(WP, DP)
    fl = K.floormask(c)
    slab(c, fl)
    ys, xs = grid(c.w, c.h)
    # cars come in from the right: two soft tracks, a yellow line each side of the bay, the drain down its middle
    rng = np.random.default_rng(4)
    n = np.kron(rng.random((c.h // 2 + 1, c.w // 5 + 1)), np.ones((2, 5)))[:c.h, :c.w]
    for z in (4.55, 6.75):
        k = fl & (np.abs(ys - 100 - z * 32 - np.sin(xs / 40.) * 1.6) < 4.5) & (xs > K.px_(8.1) + n * 60)
        c.on(k & (n > .22), M(CON[1], CON[2], .45)); c.on(k & ((xs + (ys % 3)) % 6 < 2) & (n > .45), M(CON[1], CON[2], .1))
    for z in (3.42, 8.42):
        k = fl & (np.abs(ys - 100 - z * 32) < 2.5) & (xs > K.px_(7.7)) & (n > .3)
        c.on(k, '#a98f4c'); c.on(k & (n > .72), '#c2a85e')
    x, y = K.px_(10.9), 100 + int(5.65 * 32)
    c.r(x - 22, y - 5, x + 22, y + 5, OUT); c.r(x - 21, y - 4, x + 21, y + 4, STL[2]); c.r(x - 21, y - 4, x + 21, y - 4, STL[4])
    for i in range(-19, 20, 4):
        c.r(x + i, y - 2, x + i + 1, y + 3, '#15131a')
    # what's been spilled: under the blocks for years, before the bench, from the drain outward
    for (a, z, rx, ry, col, f, s) in ((2.9, 4.75, 22, 7, '#33292c', .55, 1), (5.4, 5.05, 13, 5, '#3a2e2e', .5, 2), (6.9, 1.75, 26, 8, '#453c40', .4, 3), (10.0, 6.35, 20, 7, '#3a3338', .5, 4), (12.3, 5.1, 12, 5, '#3a3338', .45, 5),
                                      (9.0, 7.7, 9, 4, '#5a4636', .35, 6), (2.3, 2.3, 11, 4, '#3e3532', .4, 7), (12.0, 1.35, 20, 6, '#4a3a34', .4, 8)):
        K.stain(c, fl, a, z, rx, ry, col, f, s)
    for (a, z, w) in ((10.0, 6.3, 9), (2.8, 4.7, 8)):                                                          # a skin of colour on two of them
        x, y = K.px_(a), 100 + int(z * 32)
        c.r(x - w, y - 1, x - 1, y - 1, '#5c5a78'); c.r(x - w + 3, y, x + 4, y, '#4e6a72'); c.r(x, y + 1, x + 5, y + 1, '#7a5a68')
    for P in ([(7.4, 2.6), (7.9, 3.1), (7.8, 3.9), (8.5, 4.2)], [(13.2, 8.9), (13.0, 7.9), (13.6, 7.3)], [(.1, 6.2), (1.2, 6.0), (1.6, 6.4)], [(5.9, 8.9), (5.6, 7.9), (6.3, 7.4), (6.2, 6.9)]):
        q = [(K.px_(a), 100 + int(z * 32)) for a, z in P]
        K.crack(c, fl, q, CON[0]); K.crack(c, fl, [(a + 1, b + 1) for a, b in q], M(CON[2], CON[3], .6))
    if not night:                                                                                          # noon through twelve panes
        f = c.a[..., :3].astype(float)
        for q in WIN:
            for i in range(4):
                for j in range(3):
                    if (q, i, j) == (4.2, 2, 1):
                        continue
                    a, b = K.px_(q) - 18 + i * 10, 100 + 14 + j * 15
                    m = fl & (ys >= b) & (ys < b + 12) & (xs >= a + (ys - 100) * .78) & (xs < a + 8 + (ys - 100) * .78)
                    f[m] = f[m] * .72 + np.array([255, 236, 186]) * .28
        c.a[..., :3] = np.clip(f, 0, 255).astype(np.uint8)
    # brick; to the height of a man's shoulder it has had a coat of green gloss, and knocks since
    BRK = ['#3c2422', '#5c3630', '#7c4a3e', '#905a4a', '#a87260']
    K.wall(c, 0, WP, BRK, None, 'brick', None)
    GL = ['#2f3a34', '#4c5a4e', '#64756a', '#7b8c7c', '#96a592']
    A = c.a[66:98, 12:c.w - 12, :3].astype(float)
    lum = A.mean(-1, keepdims=True)
    pt = np.array(K.C.Y.rgb(GL[2]), float) * (.62 + .38 * lum / 100.)
    keep = np.zeros(A.shape[:2], bool)
    for (x, y, w, h) in ((22, 0, 9, 3), (70, 20, 16, 6), (163, 1, 12, 5), (166, 6, 6, 3), (262, 14, 15, 6), (318, 0, 14, 4), (395, 8, 15, 11), (398, 19, 9, 6), (470, 22, 10, 8), (118, 26, 12, 6), (440, 2, 5, 3)):
        keep[max(0, y):y + h, x:x + w] = True
    A2 = np.where(keep[..., None], A, pt)
    c.a[66:98, 12:c.w - 12, :3] = np.clip(A2, 0, 255).astype(np.uint8)
    for x in range(12, c.w - 12):                                                                            # its top edge, brushed by eye
        if not keep[0, x - 12]:
            c.px(x, 66 + (x // 23) % 2, GL[4]); c.px(x, 65 + (x // 23) % 2, GL[1])
    c.r(12, 96, c.w - 13, 98, M(GL[0], '#000000', .2))
    for q, k in zip(WIN, ((2, 1), None)):
        swin(c, q, night, k)
    # left on the sills
    x = K.px_(4.2)
    c.box(x - 17, 54, x - 11, 62, '#8a6a2c'); c.r(x - 16, 55, x - 16, 61, '#c8a04c'); c.box(x + 9, 57, x + 18, 62, PAP[1]); c.r(x + 10, 59, x + 17, 59, '#a4382e')
    x = K.px_(9.6)
    c.box(x + 5, 53, x + 11, 62, '#7ea09a'); c.r(x + 6, 54, x + 6, 61, '#cfe4d8'); c.r(x + 6, 58, x + 10, 61, '#5c4a30')                # a jar of tea he forgot
    for (nm, x, y) in (('belts', 20, 17), ('hose', 80, 17), ('pegboard', 176, 15), ('benchlamp', 262, 14), ('pendant', 348, 8), ('keys', 350, 42)):
        nm = nm + '_n' if night and nm + '_n' in WALLP else nm
        w = WALLP[nm]()
        k = np.zeros((c.h, c.w), bool)                                                                       # what hangs throws a thin shade down and to the right
        a = np.zeros((c.h, c.w), bool); a[y:y + w.h, x:x + w.w] = w.m
        k[2:, 2:] = a[:-2, :-2]
        K.shades(c, k & ~a & (ys < 98), .66, '#2a1a1c')
        c.over(w, x, y)
    # flex from lamp to lamp in steel pipe, a fuse box
    for (a, b) in ((14, 172), (296, 298), (342, 350)):
        pass
    c.r(296, 11, 366, 13, OUT); c.r(296, 12, 366, 12, STL[3]); c.r(294, 11, 296, 18, OUT); c.r(295, 12, 295, 18, STL[3])
    # numbers in pencil by the telephone
    for (x, y, w) in ((372, 70, 9), (374, 73, 6), (371, 76, 11), (373, 79, 5)):
        for i in range(0, w, 2):
            c.px(x + i, y, '#dfe2cc')
    # the back door: steel sheet on a frame, a push plate, his boiler suit on it; behind it is where he lives
    x = K.px_(13.7)
    c.r(x - 20, 17, x + 20, 99, OUT); c.r(x - 19, 18, x + 19, 99, '#54483e'); c.r(x - 19, 18, x + 19, 18, '#8a7866'); c.r(x - 19, 18, x - 19, 98, '#6e5e50')
    c.r(x - 16, 22, x + 16, 99, OUT); c.r(x - 15, 23, x + 15, 98, '#6a5a52'); c.r(x - 15, 23, x + 15, 23, '#96846e'); c.r(x - 15, 23, x - 15, 97, '#8a7866'); c.r(x + 15, 24, x + 15, 97, '#463a36')
    for y in (27, 60, 93):
        for i in range(-13, 15, 4):
            c.px(x + i, y, '#a8947a'); c.px(x + i, y + 1, '#3c302e')
    c.r(x - 15, 84, x + 15, 97, '#7c7468'); c.r(x - 15, 84, x + 15, 84, '#b0a690'); c.r(x - 9, 90, x + 3, 90, '#5c544c'); c.r(x + 5, 93, x + 11, 93, '#5c544c')       # a kick plate, kicked
    w = WALLP['suit'](); a = np.zeros((c.h, c.w), bool); a[27:27 + w.h, x - 13:x - 13 + w.w] = w.m; k = np.zeros_like(a); k[1:, 2:] = a[:-1, :-2]
    K.shades(c, k & ~a & (xs < x + 15), .62, '#1c1416'); c.over(w, x - 13, 27)
    c.r(x + 10, 60, x + 14, 66, OUT); c.r(x + 11, 61, x + 13, 65, BRS[2]); c.r(x + 11, 61, x + 11, 65, BRS[3])
    c.r(x - 16, 98, x + 16, 99, '#17131a')
    if night:
        c.r(x - 14, 98, x + 14, 98, '#c8843a')                                                                # a light under it
    K.frame(c, DOOR, [OUT, '#4a4a52', '#6c6e74', '#92948f'])
    # the big door on the right, seen edge on: steel laths in a channel, daylight round its foot
    y0, y1 = 100 + int(3.2 * 32), 100 + int(8.65 * 32)
    c.r(c.w - 12, y0, c.w - 1, y1, OUT); c.r(c.w - 11, y0 + 1, c.w - 1, y1 - 1, STL[1])
    for y in range(y0 + 1, y1 - 2, 7):
        c.r(c.w - 9, y, c.w - 4, y + 5, STL[2]); c.r(c.w - 9, y, c.w - 4, y, STL[4]); c.r(c.w - 9, y + 5, c.w - 4, y + 5, STL[1])
    for y in range(y0 + 1, y1 - 2, 12):
        c.r(c.w - 11, y, c.w - 10, min(y1 - 1, y + 5), '#c2a040')
    if not night:
        f = c.a[..., :3].astype(float)
        m = fl & (xs > c.w - 21) & (ys > y0 + 3) & (ys < y1 - 3) & (xs > c.w - 21 + ((ys // 7) % 2) * 2)
        a = np.clip((xs - (c.w - 21)) / 8., 0, 1)[..., None] * .4
        f = np.where(m[..., None], f * (1 - a) + np.array([255, 236, 190]) * a, f)
        c.a[..., :3] = f.astype(np.uint8)
    return c


FEET = {'bench': (54, 82), 'oilrack': (25, 78), 'chest': (24, 52), 'drum': (17, 45), 'till': (31, 60), 'compressor': (29, 50), 'stove': (22, 114), 'stove_n': (22, 114), 'cruiser': (73, 112), 'cruiser_n': (73, 112), 'broom': (15, 72)}
MAKE = {'bench': bench, 'oilrack': oilrack, 'chest': chest, 'drum': drum, 'till': till, 'compressor': compressor, 'stove': stove, 'stove_n': lambda: stove(True), 'cruiser': cruiser, 'cruiser_n': lambda: cruiser(True), 'broom': broom}
WALLP = {'pegboard': pegboard, 'hose': hose, 'benchlamp': benchlamp, 'benchlamp_n': lambda: benchlamp(True), 'keys': keys, 'belts': belts, 'pendant': pendant, 'pendant_n': lambda: pendant(True), 'suit': suit}
MAKE['tyres'] = ST2.tyres                                                                    # the very stack that stands outside, by its own name: no second drawing
FEET['tyres'] = (28, 41)
SAME = {'tyres': 'tyres'}
FLAT = ()
DECO = ('broom',)
BOX = {'bench': (-1.5, -.5, 1.5, 0), 'cruiser': (-2.05, -1.3, 2.05, 0), 'oilrack': (-.7, -.4, .7, 0), 'chest': (-.64, -.4, .64, 0), 'drum': (-.42, -.35, .42, 0), 'till': (-.92, -.5, .92, 0),
       'compressor': (-.86, -.42, .9, 0), 'stove': (-.62, -.5, .62, 0), 'tyres': (-.82, -.45, .86, 0)}
PLACE = [('oilrack', .95, .78), ('compressor', 2.65, .92), ('bench', 6.6, 1.05), ('chest', 8.98, 1.0), ('till', 10.72, 1.02), ('stove', 12.28, .95), ('cruiser', 3.95, 5.0), ('drum', .85, 6.6),
         ('tyres', 1.25, 8.2), ('broom', 14.55, .4)]
KEY, PIC, PRE, HER = 'garage', 'room_garage', 'ga_', (6.6, 1.95)
SPOTS = {'the bench': (6.6, 1.7), 'the cruiser': (3.6, 5.6), 'Wes': (1.9, 6.7), 'the till': (10.7, 1.6), 'the stove': (12.2, 1.6), 'the back door': (13.6, .8), 'the bay': (10.8, 6.2), 'the oil': (1.2, 1.4),
         'you, scene': (8.3, 7.8), 'you, by the truck': (9.45, 6.85)}
GLOW = [(8.2, -1.6, 0, 150, (255, 224, 160), .62), (2.75, 5.0, 40, 92, (255, 226, 160), .6), (10.65, -2.2, 0, 150, (255, 226, 170), .55), (12.2, .95, 24, 96, (255, 146, 70), .6), (10.6, 6.2, 0, 230, (226, 204, 172), .26)]
EXTRA = ""

K.roomy(MAKE, FEET, ('bench', 'oilrack', 'chest', 'till', 'compressor', 'stove', 'stove_n'))
