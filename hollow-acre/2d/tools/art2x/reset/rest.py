#!/usr/bin/env python3
"""rest.py: rest_f.py's room stood up as the game stands it (interior.js: the shell, a step of shade on the floor, a shadow at each foot, the pieces by their foot).

  python3 rest.py show <dir> | check | export <dir>
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageDraw
import rest_f as R
from touch import touch

NOTE = {'linen': "sheets to the ceiling. The way out is behind the pile at the bottom left", 'counter': 'the ledge of the ticket window, and the drawer', 'bed': 'eleven of the twelve', 'bed_boots': "the ninth: a man's boots under it, his days scratched on the post at the right, in fives",
        'supper': 'laid for twelve', 'chairs_far': "six, beyond the table: draw them before it (they stand further up the room)", 'chairs_near': 'five, and room for the sixth', 'chair_out': 'the one pulled out', 'bench': 'the waiting room: two of them, one behind the other',
        'halltable': 'by the front door', 'halltable_wedge': "the same with the cedar wedge on it, standing on its end: from when the door won't open"}
BOX = {'linen': (-36, -14, 36, 0), 'counter': (-46, -12, 46, 0), 'bed': (-15, -68, 15, 0), 'bed_boots': (-15, -68, 15, 0), 'supper': (-74, -40, 74, 0), 'chairs_far': (-64, -14, 64, 0), 'chairs_near': (-64, -14, 64, 0), 'chair_out': (-13, -12, 13, 0), 'bench': (-32, -12, 32, 0),
       'halltable': (-14, -12, 14, 0), 'halltable_wedge': (-14, -12, 14, 0)}                                      # px round the foot: solid
STAND = {'linen': (0, .62), 'counter': (0, .62), 'supper': (2.75, -.45), 'bed_boots': (0, .45), 'bench': (0, .5), 'halltable': (-.9, -.1), 'chair_out': (0, .4)}      # paces from the foot to where somebody stands to look at it
_C = {}


def piece(n):
    return _C.setdefault(n, R.MAKE[n]())


def view(night=False, her=(7.0, 5.6)):
    im = Image.fromarray(R.room(night).a)
    sh = Image.new('RGBA', im.size)
    d = ImageDraw.Draw(sh)
    d.rectangle((12, 100, 459, 355), fill=(16, 10, 14, 41))
    d.rectangle((12, 100, 459, 109), fill=(16, 10, 14, 90))
    for n, x, z in R.PLACE:
        X, Y = R.X0 + x * 32, R.Y0 + z * 32 + 2
        rw = piece(n).w * .45
        d.ellipse((X - rw, Y - 3, X + rw, Y + 3), fill=(50, 33, 37, 158))
    im.alpha_composite(sh)
    L = [(z, n, x) for n, x, z in R.PLACE]
    if her:
        import yard as Q1
        L.append((her[1], 'her', her[0]))
    for z, n, x in sorted(L):
        X, Y = int(round(R.X0 + x * 32)), int(round(R.Y0 + z * 32))
        if n == 'her':
            im.alpha_composite(Image.fromarray(np.asarray(Q1.her())), (X - 24, Y - 61))
        else:
            f = R.FEET[n]
            im.alpha_composite(Image.fromarray(piece(n).a), (X - f[0], Y - f[1]))
    return im


def check():
    ok, n_ = True, 0

    def t(c, s):
        nonlocal ok, n_
        n_ += 1
        ok &= bool(c)
        print(('ok    ' if c else 'FAIL  ') + s)
    A, N = R.room(), R.room(True)
    g = lambda c: c.a[..., :3].astype(float) @ np.array([.299, .587, .114])
    t((A.w, A.h) == (472, 368) and A.m.all() and N.m.all(), 'the shell is 472 x 368 and has no holes')
    q = {n: len(np.unique(piece(n).a[piece(n).m][:, :3], axis=0)) for n in R.MAKE}
    t(max(q.values()) <= 40, 'few colours: %d at most in a piece' % max(q.values()))
    beds = [p for p in R.PLACE if p[0].startswith('bed')]
    b9 = sorted(beds, key=lambda p: (p[2], p[1]))[8]
    t(len(beds) == 12 and b9[0] == 'bed_boots', 'twelve beds, and the boots are under the ninth')
    t(len({R.hook_at(k) for k in range(1, 73)}) == 72 and all((g(A)[y + 3:y + 7, x] > 140).all() for x, y in map(R.hook_at, range(1, 73))), 'seventy-two hooks, every one of them to be seen')
    x, y = R.hook_at(44)
    v = g(A)[y + 3:y + 8, x].mean(), np.mean([g(A)[b + 3:b + 8, a].mean() for a, b in map(R.hook_at, range(1, 73)) if (a, b) != (x, y)])
    t(v[0] > 1.35 * v[1], 'forty-four is worn bright: %.0f, the others %.0f' % v)
    S = np.zeros((8 * 32, 14 * 32), bool)                                                                # what's solid; then everywhere somebody can stand, from the door
    for n, x, z in R.PLACE:
        a, b, c, d = BOX[n]
        X, Z = int(round(x * 32)), int(round(z * 32))
        S[max(0, Z + b):max(0, Z + d), max(0, X + a):X + c] = True
    from scipy import ndimage as ndi
    S[:10] = True
    r = 7                                                                                                # she is .22 of a pace round the feet
    yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
    F = ~ndi.binary_dilation(np.pad(S, 8, constant_values=True), yy ** 2 + xx ** 2 <= r * r)[8:-8, 8:-8]
    lab, _ = ndi.label(F)
    me = lab[int(7.55 * 32), 7 * 32]
    bad = []
    for n, x, z in R.PLACE:
        if n in STAND:
            u, w = x + STAND[n][0], z + STAND[n][1]
            if lab[int(w * 32), int(u * 32)] != me:
                bad.append((n, round(u, 2), round(w, 2)))
    for n, u, w in (('the hooks', 7, .9), ('the beds', 11.4, 4.2), ('the front door', 7, 7.6), ('the front door', 7, 6.8), ('the far door', 12.58, .75)):
        if lab[int(w * 32), int(u * 32)] != me:
            bad.append((n, u, w))
    t(me and not bad, 'you can walk from the door to everything there is to look at: %s' % (bad or 'all of it'))
    f = g(Image_cv(view(False, None)))
    v = f[Rw(8.0, 1.0, 13.6, 1.4)].mean(), np.mean([f[Rw(x - .3, z - 1.85, x + .3, z - 1.6)].mean() for n, x, z in beds]), f[Rw(.9, 4.4, 5.2, 5.2)].mean()
    t(v[1] > 1.6 * v[0] and v[2] > 1.6 * v[0], 'the sheets and the cloth stand out from the boards: %.0f, %.0f, %.0f' % (v[1], v[2], v[0]))
    df = (A.a != N.a).any(-1)
    t(df.any() and not df[60:100].any() and not df[:, 240:].any(), 'by night only the window and what it threw on the floor are different')
    print('%d ok, %d failed' % (n_, 0) if ok else 'FAILED')
    return ok


class Image_cv:
    def __init__(s, im):
        s.a = np.asarray(im.convert('RGBA'))


def Rw(x0, z0, x1, z1):
    return slice(int(R.Y0 + z0 * 32), int(R.Y0 + z1 * 32)), slice(int(R.X0 + x0 * 32), int(R.X0 + x1 * 32))


def export(out):
    os.makedirs(out, exist_ok=True)
    J = {'about': "Greyfield Rest in one room, in place of rg_dorm's picture and furniture. 1 px = 1 game px, 32 px a pace. foot = the point inside the picture that stands at (x, z); touch = [x0, x1, y] of whatever touches the floor; place = paces from the floor's top left corner; box = solid px round the foot; "
                  "stand = paces from the foot to where somebody stands to look at it",
         'shell': {'room_greyfield': {'src': 'room_greyfield.png', 'night': 'room_greyfield_n.png', 'fw': 472, 'fh': 368, 'side': 12, 'top': 100, 'room': {'w': 14, 'd': 8, 'door': 7, 'windows': [[3.3, 0]]}}}, 'pieces': {}, 'place': [list(p) for p in R.PLACE],
         'wall': {'hooks': {'x': [2.6, 8.3], 'forty_four': round((R.hook_at(44)[0] - R.X0) / 32, 2)}, 'clock': 6.0, 'slate': 7.6, 'hands_wanted': 4.67, 'far_door': round((sum(R.DOOR) / 2 - R.X0) / 32, 2)}}
    Image.fromarray(R.room().a).save(os.path.join(out, 'room_greyfield.png'))
    Image.fromarray(R.room(True).a).save(os.path.join(out, 'room_greyfield_n.png'))
    for n in R.MAKE:
        c = piece(n)
        Image.fromarray(c.a).save(os.path.join(out, 'rest_%s.png' % n))
        J['pieces'][n] = {'src': 'rest_%s.png' % n, 'w': c.w, 'h': c.h, 'foot': list(R.FEET[n]), 'touch': touch(c, R.FEET[n], 6 if n == 'chair_out' else 3), 'box': list(BOX[n]), 'note': NOTE[n], **({'stand': list(STAND[n])} if n in STAND else {})}
    json.dump(J, open(os.path.join(out, 'rest.json'), 'w'), indent=1)
    print('%d pieces, %d files' % (len(J['pieces']), len(os.listdir(out))))


if __name__ == '__main__':
    if sys.argv[1] == 'show':
        os.makedirs(sys.argv[2], exist_ok=True)
        view().save(os.path.join(sys.argv[2], 'rest_day.png'))
    elif sys.argv[1] == 'check':
        sys.exit(0 if check() else 1)
    else:
        export(sys.argv[2])
