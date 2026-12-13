"""Each character's own hand touches on top of the finish (folds, seams, buttons, pockets, the beard's clumps, the glasses).
Positions are in the figure frame (px), so they wrap the 3D form through the position pass."""
import numpy as np


def rivet(s, x, y, metal):
    m = s.mats[s.mid[metal]]
    for (dx, dy), st in (((0, 0), 5), ((1, 0), 3), ((0, 1), 3), ((1, 1), 2)):
        X, Y = x + dx, y + dy
        if 0 <= X < s.M.shape[1] and 0 <= Y < s.M.shape[0] and s.M[Y, X]:
            s.M[Y, X] = s.mid[metal]; s.S[Y, X] = st; s.keep[Y, X] = True


def gideon(s):
    P = lambda *a: np.array(a, float)
    # hands: the gaps between the fingers
    s.finger_lines('armR'); s.finger_lines('armL')
    # the apron: three long folds from the waist, a pocket with a stitched hem and two rivets, the strap rivets
    px0, px1, pz0, pz1 = 4, 30, 14, 40
    inside = lambda Q: (Q[:, 0] > px0) & (Q[:, 0] < px1) & (Q[:, 2] > pz0) & (Q[:, 2] < pz1)
    s.decal(inside, ['apron'], edge=True, rel=-2)
    s.decal(lambda Q: (Q[:, 0] > px0 + 1) & (Q[:, 0] < px1 - 1) & (Q[:, 2] > pz1 - 3) & (Q[:, 2] < pz1 - 1), ['apron'], rel=1)
    for x, z in ((px0 + 1, pz1 - 1), (px1 - 2, pz1 - 1), (-19, 113), (19, 113)):
        u, v = s.proj(P(x, -40, z)) if False else (None, None)
    # rivets: find the apron pixel nearest each point's x, z
    sel = s.ids('apron') & (s.S > 0)
    ys, xs = np.nonzero(sel); Q = s.pos[sel]
    for x, z in ((px0 + 2, pz1 - 2), (px1 - 2, pz1 - 2), (-18, 114), (18, 114)):
        i = np.argmin((Q[:, 0] - x) ** 2 + (Q[:, 2] - z) ** 2 + (Q[:, 1] < -1e3))
        if (Q[i, 0] - x) ** 2 + (Q[i, 2] - z) ** 2 < 9: rivet(s, xs[i], ys[i], 'metal')
    # the shirt: a seam along each shoulder, folds from each armpit, a stitched line inside the apron's edge
    for sx in (-1, 1):
        s.seam(lambda Q, sx=sx: Q[:, 2] - (128 - np.abs(Q[:, 0]) * .18), ['torso'], only=['shirt'], deep=-2, light=1,
               rng=lambda Q, sx=sx: (Q[:, 0] * sx > 16) & (Q[:, 0] * sx < 52))
        s.fan(P(sx * 42, -16, 100), [P(sx * 30, -24, 84), P(sx * 26, -27, 94), P(sx * 33, -22, 76)], only=['shirt'])
    s.decal(lambda Q: ~((Q[:, 0] > -44) & (Q[:, 0] < 44) & (Q[:, 2] > -10) & (Q[:, 2] < 115)), ['apron'], edge=False, rel=0)
    for x0, x1 in ((-30, -36), (-12, -14), (14, 18), (32, 40)):
        s.fan(P(x0, -34, 64), [P(x1, -36, 30), P((x0 + x1) / 2 + 3, -36, 44)], only=['leather'], bow=2)
    # the kerchief: two folds from the knot into the triangle
    for x1 in (-6, 8):
        s.seam(lambda Q, x1=x1: Q[:, 0] - (4 + (x1 - 4) * (130 - Q[:, 2]) / 16), ['kerch'], light=1,
               rng=lambda Q: (Q[:, 2] < 129) & (Q[:, 2] > 116))
    # the beard: strands down the lower beard
    for x0 in (-13, -6, 1, 8, 14):
        s.seam(lambda Q, x0=x0: Q[:, 0] - (x0 + .25 * (150 - Q[:, 2])), ['beard'], light=1,
               rng=lambda Q: (Q[:, 2] < 156) & (Q[:, 2] > 136))


def nearest_px(s, part, x, z, front=True, tol=3.0):
    """the pixel of a part whose figure-frame (x, z) is nearest the given point (the front-most where several are)"""
    sel = s.ids(part) & (s.S > 0)
    ys, xs = np.nonzero(sel)
    if not len(ys): return None
    Q = s.pos[sel]; d = (Q[:, 0] - x) ** 2 + (Q[:, 2] - z) ** 2 + (0 if not front else np.clip(Q[:, 1], 0, None) * .2)
    i = np.argmin(d)
    return (xs[i], ys[i]) if d[i] < tol * tol else None


def cord(s, pts, col, over=('torso', 'head')):
    """a thin cord through figure-frame points on the body, one pixel wide, only where the body is seen"""
    from finish import line_px
    uv = [s.proj(p) for p in pts]
    for a, b in zip(uv, uv[1:]):
        for (x, y) in line_px(a, b):
            if 0 <= x < s.M.shape[1] and 0 <= y < s.M.shape[0] and s.S[y, x] > 0 and s.id[y, x] in [s_id(o) for o in over]:
                s.extra[(y, x)] = col


def s_id(o):
    import kit
    return kit.ID[o]


def star(s, x, y, light, dark):
    for (dx, dy) in ((0, -1), (-1, 0), (0, 0), (1, 0), (0, 1)):
        s.extra[(y + dy, x + dx)] = light if (dx, dy) != (0, 0) or True else dark
    s.extra[(y + 1, x + 1)] = dark


def mae(s):
    P = lambda *a: np.array(a, float)
    s.finger_lines('armR'); s.finger_lines('armL')
    # the tank: a fold under each breast, bunching above the belt; jeans whiskers from the fly toward the hips
    for sx in (-1, 1):
        s.fan(P(sx * 4, -12, 62), [P(sx * 18, -12, 66), P(sx * 22, -10, 60), P(sx * 12, -14, 70)], only=['tank'], bow=1.2)
        s.fan(P(sx * 3, -20, 44), [P(sx * 20, -18, 40), P(sx * 24, -16, 34), P(sx * 16, -19, 30)], only=['jeans'], bow=1.0)
        s.fan(P(sx * 28, -6, 100), [P(sx * 20, -16, 92), P(sx * 22, -14, 84)], only=['tank'], bow=1.0)
    s.draw_locks(('hair', 'pink'), pink=('pink', 138))
    # the cleavage: one soft line from the neckline up, the inner curve of each breast shaded beside it
    s.seam(lambda Q: Q[:, 0] + .2, ['torso'], only=['skin'], deep=-2, light=0, rng=lambda Q: (Q[:, 2] > 101) & (Q[:, 2] < 112.5) & (Q[:, 1] < -8))
    s.seam(lambda Q: Q[:, 0] + 2.2, ['torso'], only=['skin'], deep=-1, light=0, rng=lambda Q: (Q[:, 2] > 101) & (Q[:, 2] < 108) & (Q[:, 1] < -8))
    # the pendant: ONE thin cord round the base of the neck, the pendant at the hollow of the throat
    for sx in (-1, 1):
        cord(s, [P(sx * 8.8, 0, 138), P(sx * 7.6, -6, 135), P(sx * 4.2, -10, 132.5), P(0, -11.2, 131.5)], (52, 30, 34))
    pd = nearest_px(s, 'torso', 0, 130.5)
    if pd:
        x, y = pd
        for (dx, dy, c) in ((0, 0, (226, 230, 238)), (0, 1, (170, 176, 190)), (-1, 1, (210, 214, 224)), (1, 1, (120, 124, 140)), (0, 2, (120, 124, 140))):
            s.extra[(y + dy, x + dx)] = c
    # the star earring on the near ear
    Hd = s.fig['head']; e = Hd['ear'][0]
    u, v = s.proj((e[0], e[1] - 1, e[2] - 7), head=True)
    x, y = int(u + .5), int(v + 2.5)
    for dy in range(0, 6):     # only where the lobe shows (skin): under hair it would be a stray white pixel
        if s.mats[s.M[y + dy, x]] is not None and s.mats[s.M[y + dy, x]].kind == 'skin' and s.mats[s.M[y + dy + 1, x]] is not None:
            star(s, x, y + dy, (236, 238, 244), (150, 156, 172)); break
    # jeans: the fly seam, the front pocket curves, the belt's loops and buckle
    s.seam(lambda Q: Q[:, 0] - 1.5, ['torso'], only=['jeans'], deep=-2, light=1, rng=lambda Q: Q[:, 2] > 18)
    for sx in (-1, 1):
        s.seam(lambda Q, sx=sx: (Q[:, 0] * sx - 16) - (50 - Q[:, 2]) * .55, ['torso'], only=['jeans'], deep=-2, light=1,
               rng=lambda Q: (Q[:, 2] > 26) & (Q[:, 2] < 50))
    for x0 in (-22, -10, 12, 24):
        s.decal(lambda Q, x0=x0: np.abs(Q[:, 0] - x0) < .9, ['torso'], rel=-2) if False else \
            s.seam(lambda Q, x0=x0: Q[:, 0] - x0, ['torso'], only=['belt'], deep=-2, light=0)
    b = nearest_px(s, 'torso', 2, 54)
    if b:
        x, y = b
        for dx in range(-2, 3):
            for dy in range(-2, 3):
                edge = abs(dx) == 2 or abs(dy) == 2
                if s.M[y + dy, x + dx] == s.mid['belt']:
                    s.M[y + dy, x + dx] = s.mid['metal']; s.S[y + dy, x + dx] = (5 if (dy < 0 or dx < 0) else 3) if edge else 1
                    s.keep[y + dy, x + dx] = True


def pip(s):
    P = lambda *a: np.array(a, float)
    s.finger_lines('armR'); s.finger_lines('armL')
    # the polo: folds from the armpits, folds pressed above and below the folded arms, wrinkles at the sleeve hems
    for sx in (-1, 1):
        s.fan(P(sx * 24, -12, 112), [P(sx * 14, -19, 104), P(sx * 15, -18, 96)], only=['polo'], bow=3.5, depth=-1, wedge=False)
        s.fan(P(sx * 20, -20, 74), [P(sx * 6, -22, 70), P(sx * 4, -21, 62), P(sx * 10, -20, 56)], only=['polo'], bow=3)
    s.elbow_folds('armR', 'polo', n=2, spread=(.42, .52)); s.elbow_folds('armL', 'polo', n=2, spread=(.42, .52))
    s.draw_locks(('hair',), far_dim=0)
    # the polo's placket and its two buttons, the sleeve hems
    s.seam(lambda Q: Q[:, 0] + 2.5, ['torso'], only=['polo'], deep=-2, light=1, rng=lambda Q: (Q[:, 2] > 116) & (Q[:, 2] < 133) & (Q[:, 1] < 0))
    s.seam(lambda Q: Q[:, 0] - 2.5, ['torso'], only=['polo'], deep=-2, light=0, rng=lambda Q: (Q[:, 2] > 116) & (Q[:, 2] < 133) & (Q[:, 1] < 0))
    s.seam(lambda Q: Q[:, 2] - 116.5, ['torso'], only=['polo'], deep=-2, light=0, rng=lambda Q: (np.abs(Q[:, 0]) < 2.5) & (Q[:, 1] < 0))
    for z in (129, 122):
        b = nearest_px(s, 'torso', 0, z)
        if b:
            x, y = b
            s.M[y, x] = s.mid['metal']; s.S[y, x] = 5; s.keep[y, x] = True
            if s.M[y + 1, x] == s.mid['polo']: s.S[y + 1, x] = max(1, s.S[y + 1, x] - 2)
