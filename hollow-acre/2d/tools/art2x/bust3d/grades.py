"""Night and wet: grades of the same steps (every pixel is a palette entry, so a grade cannot make noise) plus the wet overlay.
Night is lit by the lantern pass from the viewer's right (finish.py light()), then graded: what the lantern reaches (the base step and
up) keeps its colour, warmed; what it misses turns cool and dark. No rim, so no halo (LESSONS P2a r1)."""
import numpy as np

WARM = np.array([1.0, .86, .68]); MID = np.array([.66, .62, .7]); COOL = np.array([.4, .44, .64])


def night(c, kind, st):
    v = np.array(c, float) / 255
    if kind == 'face':
        L = .299 * v[0] + .587 * v[1] + .114 * v[2]
        k = WARM * .95 if L > .55 else (MID if L > .3 else COOL)
    else:
        k = {0: COOL * .9, 1: COOL, 2: COOL * 1.05, 3: MID, 4: WARM * .9, 5: WARM, 6: WARM}[st]
        if kind == 'hair': k = k * (.94 if st >= 4 else .45)   # dark hair stays darker than the cloth it touches
        if kind == 'hair' and (.299 * v[0] + .587 * v[1] + .114 * v[2]) < .3: k = k * .7   # a black beard even where the lantern finds it
        if kind == 'cloth': k = k * (.74 if (.299 * v[0] + .587 * v[1] + .114 * v[2]) > .3 else 1.0)   # light cloth two steps under the
        # skin the lantern finds; dark leather keeps its value so it stays apart from a black beard
    if kind not in ('face',) and st > 0:
        return tuple(int(round(x)) for x in np.clip(v * k * .9 + (.05 if st <= 2 else .025), 0, 1) * 255)   # a floor: no black flecks
    return tuple(int(round(x)) for x in np.clip(v * k, 0, 1) * 255)


def wet(c, kind, st):
    v = np.array(c, float) / 255
    L = .299 * v[0] + .587 * v[1] + .114 * v[2]
    if kind == 'hair':
        o = v * np.array([.8, .7, .52]) + (.07 if L > .55 else 0)      # soaked: darker and warmer, toward honey, never grey
    elif kind == 'skin':
        o = v * np.array([.94, .93, .96])
    elif kind in ('metal', 'face'):
        o = v * np.array([.92, .95, 1.0])
    else:
        o = v * np.array([.84, .88, .98]) * .84 + (.05 if L > .6 else 0)
    return tuple(int(round(x)) for x in np.clip(o, 0, 1) * 255)


def wet_overlay(b, img, seed=7):
    """beads: a bright pixel over a darker one, on skin, hair and the lenses; seeded so every face of a character matches"""
    rnd = np.random.RandomState(seed)
    H, W = img.shape[:2]
    ys, xs = np.nonzero(b.alpha & (b.S > 1))
    pick = rnd.rand(len(ys)) < .006
    for y, x in zip(ys[pick], xs[pick]):
        if y + 2 >= H or x + 1 >= W: continue
        mt = b.mats[b.M[y, x]]
        if mt is None or mt.kind not in ('skin', 'hair'): continue
        if not (b.alpha[y + 1, x] and b.alpha[y + 2, x] and b.alpha[y + 1, x + 1]): continue
        base = img[y, x, :3].astype(float)                       # a bead: a highlight, its body, a dark rim under it
        img[y, x, :3] = np.clip(base * .55 + np.array([226, 236, 246]) * .45, 0, 255)
        img[y + 1, x, :3] = np.clip(base * .78 + np.array([170, 196, 214]) * .22, 0, 255)
        img[y + 1, x + 1, :3] = np.clip(img[y + 1, x + 1, :3].astype(float) * .8 + 20, 0, 255)
        img[y + 2, x, :3] = np.clip(img[y + 2, x, :3].astype(float) * .72, 0, 255)
    return img
