#!/usr/bin/env python3
"""rooms.py: a room of the new game stood up as interior.js stands it (the shell, a step of shade on the floor, a shadow at each foot, the pieces by their foot), checked, and
written out. A room is a module <name>_f.py with shell(night), MAKE, FEET, FLAT, BOX, PLACE, SPOTS, GLOW, WP x DP paces, DOOR, WIN, KEY (rooms3.js's name for it), PIC, PRE.

  python3 rooms.py <name> show <dir> [who stands there: her | wake] | check | export <spr/v3> | entry | install <src/rooms3.js>
"""
import importlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageDraw

_C = {}
SHIPPED = {'coal': "whole, looked at: only the outline of the shovel's grip lies on the top row, the wood under it is closed on both sides",
           'bales': 'whole, looked at: the right end of the bale lies on its last column'}


def art(C, n):
    """its picture's name in the game; SAME: a thing that is drawn and shipped already keeps its own (decision 151)"""
    return getattr(C, 'SAME', {}).get(n, C.PRE + n)


def piece(C, n):
    return _C.setdefault((C.__name__, n), C.MAKE[n]())


def view(C, night=False, folk=((9, 7.2),), swap=()):
    import yard as Q1
    c = C.shell(night)
    im = Image.fromarray(c.a)
    sh = Image.new('RGBA', im.size)
    d = ImageDraw.Draw(sh)
    x1, y1 = c.w - 13, 100 + C.DP * 32 - 1
    d.rectangle((12, 100, x1, y1), fill=(16, 10, 14, 41))
    d.rectangle((12, 100, x1, 109), fill=(16, 10, 14, 90))
    P = [(dict(swap).get((n, i), n + '_n' if night and n + '_n' in C.MAKE else n), x, z) for i, (n, x, z) in enumerate(C.PLACE)]
    for n, x, z in P:
        if n not in C.FLAT and n not in getattr(C, 'DECO', ()):
            X, Y = 12 + x * 32, 100 + z * 32 + 2
            d.ellipse((X - piece(C, n).w * .45, Y - 3, X + piece(C, n).w * .45, Y + 3), fill=(50, 33, 37, 158))
    im.alpha_composite(sh)
    her = Image.fromarray(np.asarray(Q1.her()))
    L = [(n not in C.FLAT, z, n, x) for n, x, z in P] + [(True, z, None, x) for x, z in folk]
    for _, z, n, x in sorted(L, key=lambda q: q[:2]):
        X, Y = int(round(12 + x * 32)), int(round(100 + z * 32))
        f, q = ((24, 61), her) if n is None else (C.FEET[n], Image.fromarray(piece(C, n).a))
        a, b = X - f[0], Y - f[1]
        im.alpha_composite(q.crop((max(0, -a), max(0, -b), q.width, q.height)), (max(0, a), max(0, b)))
    return im


def lamplight(C, folk=((9, 7.2),), dark=(74, 68, 88), swap=()):
    im = np.asarray(view(C, True, folk, swap)).astype(float)
    ys, xs = np.mgrid[:im.shape[0], :im.shape[1]]
    L = np.zeros(im.shape[:2] + (3,)) + np.array(dark, float)
    for (x, z, up, r, col, a) in list(C.GLOW) + [(folk[0][0], folk[0][1], 20, 70, (255, 214, 170), .5)] if folk else C.GLOW:
        d = np.hypot(xs - 12 - x * 32, ys - 100 - z * 32 + up) / r
        g = np.where(d < .45, a - (a * .55) * d / .45, a * .45 * np.clip(1 - (d - .45) / .55, 0, 1))
        L += g[..., None] * np.array(col, float)
    im[..., :3] *= np.clip(L, 0, 255) / 255
    return Image.fromarray(im.astype(np.uint8))


def check(C):
    from scipy import ndimage as ndi
    bad = []
    say = lambda c, s: (print(('ok    ' if c else 'FAIL  ') + s), c or bad.append(s))
    W, D = C.WP * 32, C.DP * 32
    q = {n: len(np.unique(piece(C, n).a[piece(C, n).m][:, :3], axis=0)) for n in C.MAKE}
    say(max(q.values()) <= 96, 'few colours: %d at most in a piece (%s)' % (max(q.values()), max(q, key=q.get)))
    edge = lambda m: m[0].any() or m[:, 0].any() or m[:, -1].any() or m[-1].any()
    cut = [n for n in C.MAKE if edge(piece(C, n).m)]
    for n in [n for n in cut if art(C, n) in SHIPPED]:                                                    # by its own name and for a written reason, never because it is shipped
        print('  by  %s touches the edge of its canvas: %s' % (n, SHIPPED[art(C, n)]))
        cut.remove(n)
    say(not cut, 'nothing is cut off at the edge of its canvas: %s' % (cut or 'nothing'))
    A, N = C.shell(), C.shell(True)
    say((A.w, A.h) == (W + 24, D + 112) and A.m.all() and N.m.all(), 'the shell is %d x %d and has no holes' % (A.w, A.h))
    S = np.zeros((D, W), bool)
    S[:10] = True
    R = {}
    for i, (n, x, z) in enumerate(C.PLACE):
        if C.BOX.get(n):
            a, b, c, d = C.BOX[n]
            y0, y1, x0, x2 = [int(round(v * 32)) for v in (z + b, z + d, x + a, x + c)]
            s = (slice(max(0, y0), max(0, y1)), slice(max(0, x0), x2))
            hit = [k for k, t in R.items() if x0 < t[1] and t[0] < x2 and y0 < t[3] and t[2] < y1]
            say(not hit, '%s stands clear of everything%s' % (n, '' if not hit else ': in ' + ', '.join(hit)))
            R[n + str(i)] = (x0, x2, y0, y1)
            S[s] = True
    for (a, b, e, f) in getattr(C, 'WALLS', ()):
        S[int(b * 32):int(f * 32), int(a * 32):int(e * 32)] = True
    # (world.js, autoCollide) the game puts a solid in the middle of any standing piece whose middle no box covers: a door frame shuts its own door. Such a piece belongs in DECO
    B = [(x + C.BOX[n][0], z + C.BOX[n][1], x + C.BOX[n][2], z + C.BOX[n][3]) for n, x, z in C.PLACE if C.BOX.get(n)] + list(getattr(C, 'WALLS', ()))
    bare = [n for n, x, z in C.PLACE if n not in C.FLAT and n not in getattr(C, 'DECO', ()) and not any(a - .05 < x < e + .05 and b - .05 < z - .1 < f + .05 for a, b, e, f in B)]
    say(not bare, 'no standing piece gets a solid from the game that nobody asked for: %s' % (bare or 'none'))
    d = int(C.DOOR * 32)
    say(not S[D - 40:, d - 28:d + 28].any(), 'nothing stands in the door')
    for r in (10,):
        yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
        F = ~ndi.binary_dilation(np.pad(S, r + 1, constant_values=True), yy ** 2 + xx ** 2 <= r * r)[r + 1:-r - 1, r + 1:-r - 1]
        lab, _ = ndi.label(F)
        me = lab[D - 13, d]
        lost = [k for k, (x, z) in C.SPOTS.items() if lab[min(D - 1, int(z * 32)), min(W - 1, int(x * 32))] != me]
        say(me and not lost, 'from the door, a body of radius %.2f walks to all %d places: %s' % (r / 32, len(C.SPOTS), lost or 'all of them'))
    G = np.zeros((D + 112, A.w), bool)
    for x in C.WIN:
        G[24:54, 12 + int(x * 32) - 12:12 + int(x * 32) + 12] = True
    cov = []
    for n, x, z in C.PLACE:
        m, f = piece(C, n).m, C.FEET[n]
        a, b = int(round(12 + x * 32)) - f[0], int(round(100 + z * 32)) - f[1]
        ys, xs = np.nonzero(m)
        k = (ys + b >= 0) & (ys + b < D + 112) & (xs + a >= 0) & (xs + a < A.w)
        if not n.startswith(('window', 'curtain')) and G[ys[k] + b, xs[k] + a].any():
            cov.append(n + ' covers a window')
        if ((xs + a < 11) | (xs + a > A.w - 12)).any():
            cov.append(n + ' is in the side wall')
    say(not cov, 'nothing stands before a window or in a wall: %s' % (cov or 'nothing'))
    P = list(getattr(C, 'WAKE', {}).items())
    near = ['%s and %s' % (a, b) for i, (a, p) in enumerate(P) for b, t in P[i + 1:] if abs(p[0] - t[0]) < .74 and abs(p[1] - t[1]) < .5]
    say(not near, 'no two people stand in each other: %s' % (near or 'none'))
    print('NOT ALL OK' if bad else 'all ok')
    return not bad


def entry(C):
    f = lambda v: ('%g' % v).replace('0.', '.', 1) if abs(v) < 1 else '%g' % v
    O = lambda b: '[%s]' % ','.join(f(v) for v in b)
    A, (sh) = C.shell(), C.PIC
    s = " %s:{shell:['%s',%d,%d,12,100],size:[%d,%d,%g],windows:[%s],\n  art:{" % (C.KEY, sh, A.w, A.h, C.WP, C.DP, C.DOOR, ','.join('[%g,0]' % x for x in C.WIN))
    s += ','.join('%s:%s' % (art(C, n), O((piece(C, n).w, piece(C, n).h) + C.FEET[n])) for n in C.MAKE)
    s += '},\n  furn:[' + ','.join("['%s',%s,%s,%s%s]" % (art(C, n), f(x), f(z), O(C.BOX[n]) if C.BOX.get(n) else 'null', ",'flat'" if n in C.FLAT else ",'deco'" if n in getattr(C, 'DECO', ()) else '') for n, x, z in C.PLACE) + ']'
    if getattr(C, 'WALLS', None):
        s += ',\n  walls:[' + ','.join(O(w) for w in C.WALLS) + ']'
    s += ',\n  glow:[' + ','.join('[%s,%s,%d,%d,[%d,%d,%d],%s]' % (f(x), f(z), up, r, *col, f(a)) for x, z, up, r, col, a in C.GLOW) + ']'
    if getattr(C, 'EXTRA', ''):
        s += ',\n  ' + C.EXTRA
    s += '},'
    return s


def install(C, js):
    """write the room's entry into rooms3.js, in place of the one that's there"""
    import re
    t = open(js).read()
    a, b = t.index('//<rooms.py install>'), t.index(' //</rooms.py>')
    a = t.index('\n', a) + 1
    mine, k = t[a:b], ' %s:{shell:' % C.KEY
    parts = [q for q in re.split(r'(?m)^(?= \w+:\{shell:)', mine) if q.strip()]
    new = entry(C) + '\n'
    parts = [new if q.startswith(k) else q for q in parts] if any(q.startswith(k) for q in parts) else parts + [new]
    open(js + '.tmp', 'w').write(t[:a] + ''.join(parts) + t[b:])
    os.replace(js + '.tmp', js)
    print('%s is in %s' % (C.KEY, os.path.basename(js)))


def export(C, out):
    for nt in (0, 1):
        Image.fromarray(C.shell(bool(nt)).a).save(os.path.join(out, C.PIC + ('_n' if nt else '') + '.png'))
    for n in C.MAKE:
        if n not in getattr(C, 'SAME', {}):
            Image.fromarray(piece(C, n).a).save(os.path.join(out, C.PRE + n + '.png'))
    print('%d pieces of %s' % (len(C.MAKE), C.PIC))


if __name__ == '__main__':
    C = importlib.import_module(sys.argv[1] + '_f')
    if sys.argv[2] == 'show':
        for w in sys.argv[4:] or ['her']:
            folk = [C.HER if hasattr(C, 'HER') else (9, 7.2)] if w == 'her' else list(C.WAKE.values())
            sw = getattr(C, 'SWAPS', {}).get(w, ())
            for nt, im in (('day', view(C, False, folk, sw)), ('lamp', lamplight(C, folk, swap=sw))):
                p = os.path.join(sys.argv[3], '%s_%s_%s' % (sys.argv[1], w, nt))
                im.save(p + '.png')
                im.resize((im.width * 3, im.height * 3), 0).save(p + '3.png')
    elif sys.argv[2] == 'check':
        sys.exit(0 if check(C) else 1)
    elif sys.argv[2] == 'entry':
        print(entry(C))
    elif sys.argv[2] == 'install':
        install(C, sys.argv[3])
    else:
        export(C, sys.argv[3])
