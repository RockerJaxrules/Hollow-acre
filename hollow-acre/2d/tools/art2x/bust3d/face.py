"""The face kit: eyes, brows, nose, mouth, blush, tears and glasses, drawn pixel by pixel at 1x over the rendered head, placed from the
3D head's landmarks (so the far eye foreshortens with the turn). Fixed face colours (STANDARD 3), never shaded by the ramp.

A face = the character's face params (chars.py 'face') + one expression overlay from EXPR. The 12 expressions of the full set are here;
the sample installs neutral, happy and scared. Styles: 'woman' (almond eyes, a heavy upper lash flicking out, coloured lips), 'man'
(narrower eyes, a thinner lash, heavy brows, a plain mouth line), 'child' (rounder, bigger irises, short lashes).
"""
import math
import numpy as np

import kit
from pal import hexc, mix

# expression overlays: brow (inner end down +/up -, whole brow raise -), lid (upper lid drop, + lower), iris (dx toward the viewer's
# right, dy), iris_r (scale), eye ('open', 'smile', 'arc', 'squint'), mouth, blush, sweat, tears
EXPR = {
    'neutral':   dict(),
    'happy':     dict(brow=(-.5, -1), eye='smile', mouth='grin', blush=1.0),
    'scared':    dict(brow=(-2.5, -2), lid=-1.2, iris_r=.72, mouth='gasp', sweat=True, lid_lo=-.5),
    'sad':       dict(brow=(-2.5, 0), lid=1.2, iris=(0, 1), mouth='frown'),
    'angry':     dict(brow=(2.5, 1), lid=1.5, mouth='tight'),
    'surprised': dict(brow=(0, -3), lid=-1.2, iris_r=.8, mouth='o'),
    'think':     dict(brow=(1, -1), iris=(1, -1), mouth='side'),
    'laugh':     dict(brow=(-1, -1), eye='arc', mouth='laugh', blush=1.4),
    'love':      dict(brow=(-1, -1), eye='smile', mouth='smile', blush=2.0),
    'smug':      dict(brow=(1, -.5), lid=1.8, mouth='smirk'),
    'cry':       dict(brow=(-3, 0), eye='arc_down', mouth='wail', tears=True),
    'wrong':     dict(brow=(-2, -2), iris=(-1, 0), mouth='wavy', sweat=True),
}
STYLE = {
    # Sun Haven scale (their eyes measure 8-11 px wide on heads of this size; the lash line with its flick 10-15)
    'woman': dict(w=11, hu=4.8, hl=3.4, ri=3.1, lash=2, flick=3, lash_lo=True, brow_th=(2, 1), brow_gap=3, crease=True),
    'man':   dict(w=10, hu=3.6, hl=2.6, ri=2.7, lash=2, flick=1, lash_lo=False, brow_th=(3, 2), brow_gap=2, crease=True),
    'child': dict(w=11, hu=4.8, hl=3.8, ri=3.3, lash=2, flick=1, lash_lo=False, brow_th=(2, 2), brow_gap=3, crease=False),
}


class Face:
    def __init__(s, b, F, expr):
        """b: the finish (Bust); F: the character's face params; expr: the expression name"""
        s.b, s.F = b, F
        ex = dict(EXPR.get(expr, {})); ex.update(F.get('expr', {}).get(expr, {}))
        s.ex = ex
        s.st = dict(STYLE[F['style']]); s.st.update(F.get('style_k', {}))
        c = F['cols']
        s.col = {k: hexc(v) for k, v in c.items()}
        sk = b.mats[b.mid[F.get('skin', 'skin')]].cols
        s.skin = sk
        s.col.setdefault('blush', mix(sk[4], (214, 72, 82), .32))
        s.col.setdefault('sclera_sh', mix(s.col['sclera'], sk[3], .45))
        s.col.setdefault('lash2', mix(s.col['lash'], sk[2], .45))
        s.col.setdefault('mouth_in', (58, 18, 24)); s.col.setdefault('teeth', (246, 240, 232))
        s.hd = b.fig['head']

    # -- pixels
    def ok(s, x, y, over=('head',)):
        b = s.b
        if not (0 <= x < kit.CW and 0 <= y < kit.CH): return False
        i = b.id[y, x]
        if over == ('head',) and b.mats[b.M[y, x]] is not None and b.mats[b.M[y, x]].kind != 'skin': return False
        return b.S[y, x] > 0 and (i in [kit.ID[o] for o in over if o in kit.ID] or ('lock' in over and i >= kit.ID['lock0']))

    def px(s, x, y, c, over=('head',)):
        if s.ok(x, y, over): s.b.extra[(y, x)] = c

    def skin_step(s, x, y, st):
        if s.ok(x, y): s.b.S[y, x] = st; s.b.keep[y, x] = True; s.b.extra.pop((y, x), None)

    def P(s, p):
        u, v = s.b.proj(p, head=True)
        return u, v

    # -- eyes
    def eye(s, cx, cy, w, out, near):
        """one eye centred at (cx, cy) (cell px, continuous), w px wide, its outer corner toward out (-1 left, +1 right)"""
        st, ex, C = s.st, s.ex, s.col
        kind = ex.get('eye', 'open')
        hu = st['hu'] + ex.get('lid_up', 0); hl = st['hl'] + ex.get('lid_lo', 0) * -1
        drop = ex.get('lid', 0); ri = st['ri'] * ex.get('iris_r', 1.0) * (1 if near else .9)
        x0 = int(math.floor(cx - (w - 1) / 2 + .5)); y0 = int(math.floor(cy + .5))
        cols = []
        for i in range(w):
            t = i / max(w - 1, 1)                                   # 0 inner corner, 1 outer corner
            X = x0 + (i if out > 0 else (w - 1 - i))
            if kind in ('smile', 'arc', 'arc_down'):
                sgn = -1 if kind != 'arc_down' else 1
                yy = y0 + sgn * round((hu * .55 if kind == 'smile' else hu * .5) * math.sin(math.pi * t) ** .8) + (0 if kind == 'smile' else 1)
                s.px(X, yy, C['lash'])
                if st['lash'] > 1 and .15 < t < .9: s.px(X, yy - 1 if sgn < 0 else yy + 1, C['lash'])
                if kind == 'smile' and .2 < t < .8: s.skin_step(X, yy + 2, 3)       # the cheek lifts: a soft lower lid
                cols.append((X, yy, yy))
                continue
            top = -hu * math.sin(math.pi * t ** .8) ** .75 + drop * math.sin(math.pi * t) ** .5
            bot = hl * math.sin(math.pi * t ** 1.15) ** .9
            if kind == 'squint': top += hu * .4; bot -= hl * .3
            ty = y0 + int(math.floor(top + .5)); by = y0 + int(math.floor(bot + .5))
            cols.append((X, ty, by))
        if kind != 'open' and kind != 'squint':
            s.flick(cols, out, x0, w)
            return
        # the opening: sclera, the iris (dark top, light bottom), the pupil, the glint
        ix = cx + ex.get('iris', (0, 0))[0] * (1 if near else .8) + (.3 * out if not near else 0); iy = cy + ex.get('iris', (0, 0))[1] + .2
        for (X, ty, by) in cols:
            for Y in range(ty + 1, by):
                dx = X - ix; dy = Y - iy
                if (dx / ri) ** 2 + (dy / (ri * 1.2)) ** 2 <= 1.05:
                    f = (Y - (iy - ri * 1.2)) / (ri * 2.4)
                    c = C['iris3'] if f < .38 else (C['iris2'] if f < .72 else C['iris1'])
                    if abs(dx) <= .6 + .4 * (ri > 2.3) and -1.6 <= dy <= .4 and ex.get('iris_r', 1) > .75: c = C['pupil']
                else:
                    c = C['sclera_sh'] if Y == ty + 1 else C['sclera']
                s.px(X, Y, c)
        # the glint: upper left of the pupil (the light comes from the top left)
        gx = int(math.floor(ix - .8)); gy = int(math.floor(iy - ri * .55))
        s.px(gx, gy, C['glint'])
        if near and ri > 2.2: s.px(gx + 2, gy + 2, mix(C['glint'], C['iris1'], .4))
        # the upper lash line (heavy, and two deep on the outer two thirds), the lower lash on the outer half
        for (X, ty, by) in cols:
            s.px(X, ty, C['lash'])
        for k, (X, ty, by) in enumerate(cols):
            t = k / max(len(cols) - 1, 1)
            if st['lash'] > 1 and t > .3: s.px(X, ty - 1, C['lash'])
            if st['lash_lo'] and t > .45: s.px(X, by, C['lash2'])
            elif t > .7: s.px(X, by, C['lash2'])
            if st.get('crease') and .2 < t < .85 and near: s.skin_step(X, ty - (3 if st['lash'] > 1 else 2), 3)
        s.flick(cols, out, x0, w)

    def flick(s, cols, out, x0, w):
        st, C = s.st, s.col
        if not st['flick'] or not cols: return
        X, ty, by = cols[-1]
        for k in range(1, st['flick'] + 1):
            s.px(X + out * k, ty - k + 1, C['lash'])

    def brow(s, cx, cy, w, out, near):
        st, ex, C = s.st, s.ex, s.col
        inner_dn, raise_ = ex.get('brow_n' if near else 'brow_f', ex.get('brow', (0, 0))); th0, th1 = st['brow_th']
        gap = st['brow_gap'] + s.F.get('brow_gap', 0)
        y_in = cy - st['hu'] - gap + inner_dn * .9 + raise_ * 1.2; y_out = cy - st['hu'] - gap - s.F.get('brow_arch', 1) + raise_ * 1.2 - inner_dn * .4
        n = w + 2 - (0 if near else 1)
        for i in range(n):
            t = i / max(n - 1, 1)
            X = int(math.floor(cx - out * (w / 2 + .5) + out * i + .5))
            Y = y_in + (y_out - y_in) * t - math.sin(math.pi * t) * .9
            th = round(th0 + (th1 - th0) * t)
            for k in range(th):
                s.px(X, int(math.floor(Y + .5)) + k, C['brow'])

    # -- nose, mouth, blush
    def nose(s):
        u, v = s.P(s.hd['nose'][1])
        x, y = int(math.floor(u + .5)), int(math.floor(v + .5))
        sk = s.skin
        # the side plane away from the light, the shadow under the tip, one lit pixel on the bridge
        for (dx, dy, st) in s.F.get('nose_px', ((1, -3, 3), (1, -2, 3), (1, -1, 3), (2, -1, 3), (1, 0, 2), (2, 0, 3), (0, 1, 2), (1, 1, 1),
                                                (-1, 1, 3), (0, -4, 5), (-1, -2, 5), (-1, -1, 5), (-1, 0, 4))):
            s.skin_step(x + dx, y + dy, st)
        # the near ear: skin tone with an inner shadow (a small C), where it shows
        eu, ev = s.P(s.hd['ear'][0])
        for (dx, dy, st) in ((0, -2, 3), (-1, -1, 2), (-1, 0, 2), (-1, 1, 3), (0, 2, 3)):
            s.skin_step(int(eu + dx + .5), int(ev + dy + .5), st)
        # the cheek plane: a soft shadow under the near cheekbone, out toward the jaw
        (eL, eR) = s.hd['eyes']; u2, v2 = s.P(eR)
        for (dx, dy) in s.F.get('cheek_px', ((4, 6), (5, 6), (5, 7), (6, 7), (6, 8), (5, 8), (7, 8))):
            X, Y = int(u2 + dx + .5), int(v2 + dy + .5)
            if s.ok(X, Y) and s.b.S[Y, X] >= 4: s.skin_step(X, Y, 3)

    def mouth(s):
        F, ex, C = s.F, s.ex, s.col
        u, v = s.P(s.hd['mouth'])
        x, y = int(math.floor(u + .5)) + ex.get('mouth_dx', 0), int(math.floor(v + .5)) + ex.get('mouth_dy', 0)
        kind = ex.get('mouth', F.get('mouth', 'line'))
        lips = F.get('lips', False); s.mo = tuple(F.get('mouth_over', ('head',)))
        mo = s.mo; px = lambda X, Y, c: s.px(X, Y, c, over=mo)
        L1, L2, L3 = C.get('lip1', s.skin[3]), C.get('lip2', s.skin[2]), C.get('lip3', s.skin[1])
        dark = C.get('mouth_line', s.skin[1])
        w = F.get('mouth_w', 5); hw = w // 2
        if kind in ('line', 'side', 'tight', 'frown', 'smirk', 'smile', 'wavy'):
            for i in range(-hw, hw + 1):
                yy = y
                if kind == 'side': yy = y + (1 if i < -hw + 2 else 0) - (1 if i >= hw else 0); i += ex.get('side_dx', 1)
                if kind == 'frown' and abs(i) == hw: yy = y + 1
                if kind in ('smile',) and abs(i) == hw: yy = y - 1
                if kind == 'smirk' and i >= hw - 1: yy = y - 1
                if kind == 'wavy': yy = y + (i % 2)
                px(x + i, yy, dark if not (kind == 'tight') else s.skin[0])
            if lips:
                for i in range(-hw + 1, hw):
                    if not (i == 0 and F.get('bow', True)): px(x + i, y - 1, L2)        # the upper lip, a cupid's bow at the middle
                    px(x + i, y + 1, L1)
                if F.get('lip_full'):
                    for i in range(-hw + 2, hw - 1): px(x + i, y + 2, L2)
                    px(x - 1, y + 1, C.get('lip_hi', mix(L1, (255, 230, 220), .45))); px(x, y + 1, C.get('lip_hi', mix(L1, (255, 230, 220), .45)))
                else:
                    px(x - 1, y + 1, C.get('lip_hi', mix(L1, (255, 230, 220), .4)))
            else:
                s.skin_step(x, y + 2, 3); s.skin_step(x + 1, y + 2, 3)
        elif kind in ('grin', 'laugh'):
            # an open smile: the upper line curving up at the corners, a full row of upper teeth, the dark mouth, the lower lip
            ww = hw + 2
            for i in range(-ww, ww + 1):
                lift = 1 if abs(i) >= ww - 1 else 0
                px(x + i, y - lift, dark)
            depth = 2 if kind == 'grin' else 3
            for i in range(-ww + 1, ww):
                for r in range(1, depth + 1):
                    if abs(i) == ww - 1 and r > 1: continue
                    c = C['teeth'] if r == 1 else (C['mouth_in'] if r < depth or not lips else C.get('tongue', (170, 70, 76)))
                    px(x + i, y + r - (1 if abs(i) >= ww - 1 else 0), c)
            for i in range(-ww + 2, ww - 1):
                px(x + i, y + depth + 1, L1 if lips else dark)
            if lips: px(x - 1, y + depth + 1, C.get('lip_hi', mix(L1, (255, 230, 220), .4)))
        elif kind in ('gasp', 'o', 'wail'):
            ww = 3 if kind != 'wail' else 4; hh = 4 if kind != 'o' else 3
            for i in range(-ww, ww + 1):
                for r in range(0, hh + 1):
                    edge = abs(i) == ww or r in (0, hh)
                    corner = abs(i) == ww and r in (0, hh)
                    if corner: continue
                    c = dark if edge else (C['teeth'] if (r == 1 and kind == 'gasp') else C['mouth_in'])
                    px(x + i, y + r - 1, c)
            if lips:
                for i in range(-ww + 1, ww): px(x + i, y + hh, L1)

    def blush(s, cx, cy, near, amt):
        if amt <= 0: return
        n = 5 if near else 3
        for i in range(n):
            for j in range(2 if amt > .5 else 1):
                X = int(cx) + i - (n // 2) + (1 if near else -1); Y = int(cy) + 5 + j
                if s.ok(X, Y) and (X, Y) not in [(k[1], k[0]) for k in s.b.extra]:
                    s.b.extra[(Y, X)] = mix(s.col['blush'], s.skin[4], .35 if (i in (0, n - 1) or j == 1) else 0)

    def sweat(s, x, y):
        C = s.col; c = C.get('sweat', (200, 228, 246))
        for (dx, dy, k) in ((0, 0, .0), (0, 1, .0), (-1, 2, .2), (0, 2, 0), (1, 2, .5), (0, 3, .5)):
            s.px(x + dx, y + dy, mix(c, (90, 130, 170), k), over=('head', 'hairbase', 'lock'))

    # -- glasses (2 px rims, softly rounded corners; the far lens foreshortened)
    def glasses(s, eyes):
        G = s.F.get('glasses')
        if not G: return
        C = s.col; fr = hexc(G['col']); hi = mix(fr, (200, 200, 210), .35)
        rects = []
        for (cx, cy, w, out, near) in eyes:
            gw = (G['w'] if near else G['w'] * G.get('far_k', .72)); gh = G['h']
            x0 = cx - gw / 2 + G.get('dx', 0) * (1 if near else .6); y0 = cy - gh / 2 + G.get('dy', 0)
            rects.append((x0, y0, gw, gh, near, out))
        over = ('head', 'hairbase', 'hairback') + tuple('lock%d' % i for i in range(60))
        def put(X, Y, c):
            if 0 <= X < kit.CW and 0 <= Y < kit.CH and s.b.alpha[Y, X] and s.b.id[Y, X] not in (kit.ID['torso'],):
                s.b.extra[(Y, X)] = c
        r = G.get('r', 2.0); t = G.get('t', 2)
        for (x0, y0, gw, gh, near, out) in rects:
            X0, Y0 = int(math.floor(x0 + .5)), int(math.floor(y0 + .5)); X1, Y1 = int(math.floor(x0 + gw - .5)), int(math.floor(y0 + gh - .5))
            for Y in range(Y0, Y1 + 1):
                for X in range(X0, X1 + 1):
                    # distance in from the rounded rectangle's edge
                    dx = min(X - X0, X1 - X); dy = min(Y - Y0, Y1 - Y)
                    if dx < r and dy < r:
                        d = r - math.hypot(r - dx - .5, r - dy - .5)
                        if d < 0: continue
                        inner = d < t
                    else:
                        inner = min(dx, dy) < t
                    if inner:
                        top_lit = (Y - Y0) == 0 and X - X0 > r and X1 - X > r and near
                        put(X, Y, hi if (top_lit and G.get('shine', True) and (X - X0) < gw * .45) else fr)
                    elif G.get('glare') and near and (X - X0) + (Y - Y0) in (t + 2, t + 3) and Y < Y0 + gh * .5:
                        if (Y, X) in s.b.extra: continue
                        s.b.extra[(Y, X)] = mix(s.b.colour_at(X, Y), (236, 240, 250), .45)
        # the bridge over the nose and the near temple arm to the ear
        if len(rects) == 2:
            a, b = sorted(rects, key=lambda q: q[0])
            yb = int(math.floor(a[1] + G.get('bridge_y', 3) + .5))
            for X in range(int(math.floor(a[0] + a[2] - .5)) + 1, int(math.floor(b[0] + .5))):
                for k in range(t):
                    put(X, yb + k, fr)
            near_r = [q for q in rects if q[4]][0]
            ear = s.P((s.hd['ear'][0][0], s.hd['ear'][0][1] - 2, s.hd['ear'][0][2] + 3))
            xe = int(math.floor(near_r[0] + near_r[2] - .5)); ye = int(math.floor(near_r[1] + G.get('temple_y', 3) + .5))
            n = max(1, int(ear[0]) - xe)
            for i in range(n):
                X = xe + i; Y = ye + int(round((ear[1] - ye) * i / n))
                for k in range(t):
                    if s.b.id[min(Y + k, kit.CH - 1), X] == kit.ID['head'] or i < 2: put(X, Y + k, fr)

    def draw(s):
        b = s.b; hd = s.hd; st = s.st
        (eL, eR) = hd['eyes']                        # the figure's right eye (x < 0, the far one), its left eye (near)
        uF, vF = s.P(eL); uN, vN = s.P(eR)
        turn = b.turn + s.F.get('head_turn', 0)
        wN = st['w'] + s.F.get('eye_w', 0); wF = max(4, int(round(wN * s.F.get('far_k', math.cos(math.radians(turn + 18)) / math.cos(math.radians(turn - 18))))))
        eyes = [(uF + s.F.get('far_dx', 0), vF, wF, -1, False), (uN + s.F.get('near_dx', 0), vN, wN, 1, True)]
        s.nose()
        for (cx, cy, w, out, near) in eyes:
            s.eye(cx, cy, w, out, near); s.brow(cx, cy, w, out, near)
            s.blush(cx, cy, near, s.ex.get('blush', 0) * s.F.get('blush', 1.0) + s.F.get('blush_base', 0))
        s.mouth()
        if s.ex.get('sweat'):
            s.sweat(int(uN + wN / 2 + 3), int(vN - st['hu'] - 6))
        if s.ex.get('tears'):
            for (cx, cy, w, out, near) in eyes:
                for k in range(3): s.px(int(cx) + out * 2, int(cy) + 3 + k, (170, 214, 240))
        s.glasses(eyes)
        hook = s.F.get('touch')
        if hook: hook(s)


def draw(b, F, expr):
    Face(b, F, expr).draw()
