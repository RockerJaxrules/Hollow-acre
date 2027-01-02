#!/usr/bin/env python3
"""cabin.py: cabin_f.py's rooms stood up as the game stands them (interior.js: the shell, a step of shade on the floor, a shadow at each foot, the pieces by their foot).

  python3 cabin.py show <dir> | check | export <spr/v3>
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageDraw
import cabin_f as C

BOX = {'bed': (-.56, -2.1, .56, 0), 'washstand': (-.5, -.4, .5, 0), 'stove': (-.55, -.45, .55, 0), 'stove_lit': (-.55, -.45, .55, 0), 'bucket': (-.25, -.25, .25, .05), 'table': (-.8, -.45, .8, 0), 'chair_W': (-.3, -.25, .3, 0), 'chair_E': (-.3, -.25, .3, 0),
       'counter': (-1.02, -.45, 1.02, 0), 'dresser': (-.47, -.4, .47, 0), 'worktable': (-1.2, -.6, 1.2, 0), 'bench': (-.7, -.3, .7, 0), 'rocker': (-.4, -.35, .4, 0), 'corner': (-.85, -.45, .85, 0), 'hearth': (-.9, -.4, .9, 0), 'hearth_lit': (-.9, -.4, .9, 0),
       'chair_S': (-.3, -.25, .3, 0), 'chair_N': (-.3, -.25, .3, 0), 'woodbox': (-.5, -.4, .5, 0), 'cans': (-.75, -.55, .75, 0)}                            # paces round the foot: solid
_C = {}


def piece(n):
    return _C.setdefault(n, C.MAKE[n]())


def view(t=0, night=False, her=(2.75, 4.4), lit=True):
    c = C.shell(t, night)
    im = Image.fromarray(c.a)
    sh = Image.new('RGBA', im.size)
    d = ImageDraw.Draw(sh)
    x1 = c.w - 13
    d.rectangle((12, 100, x1, 291), fill=(16, 10, 14, 41))
    d.rectangle((12, 100, x1, 109), fill=(16, 10, 14, 90))
    P = [((n + '_lit') if n in ('stove', 'hearth') and lit else n, x, z) for n, x, z in C.PLACE[t]]
    for n, x, z in P:
        if n in C.FLAT or n in ('cup', 'book', 'book_open', 'bowl'):
            continue
        X, Y_ = C.X0 + x * 32, C.Y0 + z * 32 + 2
        rw = piece(n).w * .45
        d.ellipse((X - rw, Y_ - 3, X + rw, Y_ + 3), fill=(50, 33, 37, 158))
    im.alpha_composite(sh)
    L = [(n not in C.FLAT, z, n, x) for n, x, z in P]
    if her:
        import yard as Q1
        L.append((True, her[1], 'her', her[0]))
    for _, z, n, x in sorted(L):
        X, Y_ = int(round(C.X0 + x * 32)), int(round(C.Y0 + z * 32))
        if n == 'her':
            im.alpha_composite(Image.fromarray(np.asarray(Q1.her())), (X - 24, Y_ - 61))
        else:
            f, q = C.FEET[n], Image.fromarray(piece(n).a)
            a, b = X - f[0], Y_ - f[1]
            im.alpha_composite(q.crop((max(0, -a), max(0, -b), q.width, q.height)), (max(0, a), max(0, b)))
    return im


def lamplight(t=0, her=(2.75, 4.4), lamp=True, dark=(51, 48, 70)):
    """after dark, as interior.js, keep3.js and cabin3.js light it: a dark that everything is multiplied by, and rings of light added into it"""
    im = np.asarray(view(t, True, her)).astype(float)
    h, w = im.shape[:2]
    ys, xs = np.mgrid[:h, :w]
    L = np.zeros((h, w, 3)) + np.array(dark, float)

    def glow(x, y, r, col, a):
        d = np.hypot(xs - x, ys - y) / r
        g = np.where(d < .45, a - (a * .55) * d / .45, a * .45 * np.clip(1 - (d - .45) / .55, 0, 1))
        L[:] += g[..., None] * np.array(col, float)
    at = {n: (C.X0 + x * 32, C.Y0 + z * 32) for n, x, z in C.PLACE[t]}
    glow(C.X0 + her[0] * 32, C.Y0 + her[1] * 32 - 20, 70, (255, 214, 170), .55)
    s = at['stove']
    glow(s[0] - 8, s[1] - 10, 84, (255, 132, 52), .8)
    if lamp:
        glow(57, 54, 18, (255, 236, 180), .95)
        glow(57, 70, 130, (255, 184, 100), .62)
    if t == 4:
        q = at['hearth']
        glow(q[0], q[1] - 20, 150, (255, 150, 60), .9)
        glow(q[0], q[1] - 14, 40, (255, 210, 120), .9)
    im[..., :3] = im[..., :3] * np.clip(L, 0, 255) / 255
    return Image.fromarray(im.astype(np.uint8))


def solid(t):
    """what's solid in stage t, at 32 px a pace"""
    w = C.ROOM[t][0]
    S = np.zeros((192, w * 32), bool)
    S[:10] = True
    if t == 0:
        S[int(2.05 * 32):int(2.35 * 32), int(3.45 * 32):int(3.95 * 32)] = True                                # houseup.js's own box round the pail
    for n, x, z in C.PLACE[t]:
        if n in BOX and n != 'bucket':
            a, b, c, d = BOX[n]
            S[max(0, int((z + b) * 32)):max(0, int(round((z + d) * 32))), max(0, int((x + a) * 32)):int(round((x + c) * 32))] = True
    return S


def spots(t):
    """where the game, the scenes and the errands have somebody stand"""
    at = {n: (x, z) for n, x, z in C.PLACE[t]}
    s, b = at['stove'], at['table']
    Q = {'the front door': (3, 5.4), 'the lamp': (2.45, 1.4), 'beside the bed': (2.6, 2.9), 'the back door': (2.35, .8), 'the hook': (3.3, .9), 'the mirror': (.45, 1.1), 'the table': (b[0], b[1] + .9), "Caitlyn's place at the table": (b[0] + 1.1, b[1] + .6), 'the stove': (s[0], s[1] + .9),
         'the loose board': (s[0] - .45, s[1] + .8), 'the biscuit tin': (s[0] - 1.2, s[1] + .6), "Grandpa's diary": (s[0] - 1.2, s[1] + 1.1), "Tuck's bowl": (at['bowl'][0], at['bowl'][1] + .6), 'the leak': (3.1, 2.5), 'the oil cans': (.95, 4.55), 'the wood box': (at['woodbox'][0] - (.9 if t < 3 else 0), at['woodbox'][1] + (-.1 if t < 3 else .5))}
    if t == 0:                                                                                 # chapter 4's, and the house is mended in chapter 2
        for k in ('the loose board', 'the biscuit tin', "Grandpa's diary"):
            Q.pop(k)
    if t >= 3:
        Q.update({'the sink': (10.7, 1.5), 'the dresser': (8.3, 1.1), 'the worktable': (at['worktable'][0], at['worktable'][1] + .4), 'behind the worktable': (at['worktable'][0], at['worktable'][1] - 1.1), 'the rocker': (at['rocker'][0], at['rocker'][1] + .4), 'the bench': (at['bench'][0] - (0 if t == 3 else 1.1), at['bench'][1] + (.5 if t == 3 else 0)), 'the flour': (9.75, 5.5)})
    if t == 4:
        Q['the hearth'] = (at['hearth'][0], at['hearth'][1] + .5)
    return Q


def check():
    from scipy import ndimage as ndi
    ok, n_ = True, 0

    def t_(c, s):
        nonlocal ok, n_
        n_ += 1
        ok &= bool(c)
        print(('ok    ' if c else 'FAIL  ') + s)
    q = {n: len(np.unique(piece(n).a[piece(n).m][:, :3], axis=0)) for n in C.MAKE}
    t_(max(q.values()) <= 72, 'few colours: %d at most in a piece (%s)' % (max(q.values()), max(q, key=q.get)))
    for n in C.MAKE:
        m = piece(n).m
        if (m[0].any() and 'hearth' not in n) or m[:, 0].any() or m[:, -1].any() or m[-1].any():
            t_(False, n + ' is cut off at the edge of its canvas')
    for t in C.PLACE:
        w, door, win = C.ROOM[t]
        A, N = C.shell(t), C.shell(t, True)
        t_((A.w, A.h) == (w * 32 + 24, 304) and A.m.all() and N.m.all(), 'stage %d: the shell is %d x %d and has no holes' % (t, A.w, A.h))
        S = solid(t)
        for r in (7, 10):                                                                        # she is .3 round the feet (world.js's collide)
            yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
            F = ~ndi.binary_dilation(np.pad(S, r + 1, constant_values=True), yy ** 2 + xx ** 2 <= r * r)[r + 1:-r - 1, r + 1:-r - 1]
            lab, _ = ndi.label(F)
            me = lab[int(5.6 * 32), door * 32]
            bad = [k for k, (x, z) in spots(t).items() if lab[min(191, int(z * 32)), min(w * 32 - 1, int(x * 32))] != me]
            t_(me and not bad, 'stage %d: from the front door, %.2f wide each way, you can walk to everything: %s' % (t, r / 32, bad or 'all of it'))
        G = np.zeros((304, A.w), bool)
        for x in win:
            G[24:54, C.px_(x) - 12:C.px_(x) + 12] = True
        cov = []
        for n, x, z in C.PLACE[t]:
            m, f = piece(n).m, C.FEET[n]
            a, b = int(round(C.X0 + x * 32)) - f[0], int(round(C.Y0 + z * 32)) - f[1]
            ys, xs = np.nonzero(m)
            k = (ys + b >= 0) & (ys + b < 304) & (xs + a >= 0) & (xs + a < A.w)
            if G[ys[k] + b, xs[k] + a].any():
                cov.append(n)
            if ((xs + a < 11) | (xs + a > A.w - 12)).any():
                cov.append(n + ' is in the side wall')
        t_(not cov, 'stage %d: nothing stands before a window or in a wall: %s' % (t, cov or 'nothing'))
        g = lambda c: c.a[..., :3].astype(float) @ np.array([.299, .587, .114])
        k = C.coat(A.w, A.h)
        rim = ndi.binary_dilation(k, iterations=3) & ~ndi.binary_dilation(k) & (np.mgrid[:A.h, :A.w][0] < 66)
        t_(g(N)[k].mean() > 1.2 * g(N)[rim].mean(), "stage %d: the coat's place stands out from the wall: %.0f against %.0f" % (t, g(N)[k].mean(), g(N)[rim].mean()))
    print('%d checks, %s' % (n_, 'all of them ok' if ok else 'NOT ALL OK'))
    return ok


def export(out):
    """the pictures, by the names src/cabin3.js knows them by"""
    os.makedirs(out, exist_ok=True)
    for t, n in SHELL.items():
        if t in C.PLACE:
            for nt in (0, 1):
                Image.fromarray(C.shell(t, bool(nt)).a).save(os.path.join(out, n + ('_n' if nt else '') + '.png'))
    for n in C.MAKE:
        Image.fromarray(piece(n).a).save(os.path.join(out, 'cabin_%s.png' % n))
    print('%d pieces' % len(C.MAKE))


def table():
    """the sizes and feet, as src/cabin3.js's table has them"""
    return ','.join('cabin_%s:[%d,%d,%d,%d]' % ((n, piece(n).w, piece(n).h) + C.FEET[n]) for n in C.MAKE)


SHELL = {0: 'room_farmhouse0', 1: 'room_farmhouse1', 3: 'room_farmhouse3'}
if __name__ == '__main__':
    if sys.argv[1] == 'show':
        os.makedirs(sys.argv[2], exist_ok=True)
        for t in C.PLACE:
            im = view(t)
            im.save(os.path.join(sys.argv[2], 'cabin%d_day.png' % t))
            im.resize((im.width * 3, im.height * 3), 0).save(os.path.join(sys.argv[2], 'cabin%d_day3.png' % t))
            im = lamplight(t)
            im.save(os.path.join(sys.argv[2], 'cabin%d_lamp.png' % t))
            im.resize((im.width * 3, im.height * 3), 0).save(os.path.join(sys.argv[2], 'cabin%d_lamp3.png' % t))
    elif sys.argv[1] == 'check':
        sys.exit(0 if check() else 1)
    elif sys.argv[1] == 'table':
        print(table())
    else:
        export(sys.argv[2])
