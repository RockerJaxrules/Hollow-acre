#!/usr/bin/env python3
"""creatures_judge.py: the critic folder for the creatures, in the reset format.

    python3 -I creatures.py judge <folder>      (tools/art2x/judge/<name>, gitignored, or the scratchpad)

  hollow_1x / _4x, hollow_grey_4x, hollow_night_4x     the Hollow: rows post, house, lane, stand, step; columns S E N W; transparent
                                                       (night: on the farm's own grass under the moon grade)
  hollow_rounds_1x / _4x       each redrawn pose three deep: this round, round 4 (locked/creatures_r4), today's
  hollow_scale_1x / _3x        by day on the farm's grass, her locked idle frame beside it, for its size
  hollow_lantern_1x / _3x      full night as the game lights it (creatures.night_game): she stands in her lantern's pool, the Hollow
                               at four distances: this round standing S, stepping S and stepping W, round 4, today's in its light
  crow_*, tuck_*, *_rounds_*   the same sheets for the crow (one row) and Tuck (rows S, E); crow_fly.gif the beat at the game's pace
  scale_all_1x / _3x           all three beside her on the farm's grass
  hollow_walk_1x / _3x         the walk frame by frame, S E N W, each over today's; hollow_idle_*, hollow_off_* the standing idle and
                               coming off the post; tuck_clips_*, crow_clips_* every clip of theirs, a row each
  *.gif                        each clip at the game's pace, the ground going by under a walk by the clip's own track
Nothing from any reference library is copied here; the comparisons are added by the coordinator. The brief is by hand.
"""
import os
import numpy as np
from PIL import Image, ImageDraw
import core as C
import creatures as K
import creatures_clips as Q

BG = (0, 0, 0, 0)


def label(d, x, y, t):
    d.text((x, y), t, fill=(236, 232, 222, 255), stroke_width=1, stroke_fill=(40, 34, 30, 255))


def grid(rows, labels, cols, s, tw=70, pad=4):
    h, w = max(a.shape[0] for r in rows for a in r if a is not None), max(a.shape[1] for r in rows for a in r if a is not None)
    im = Image.new('RGBA', (tw + len(cols) * (w * s + pad), 14 + len(rows) * (h * s + pad)), BG)
    d = ImageDraw.Draw(im)
    for i, c in enumerate(cols):
        label(d, tw + i * (w * s + pad) + 2, 1, c)
    for j, r in enumerate(rows):
        y = 14 + j * (h * s + pad)
        label(d, 2, y + 2, labels[j])
        for i, a in enumerate(r):
            if a is not None:
                b = Image.fromarray(a)
                im.alpha_composite(b.resize((b.width * s, b.height * s), Image.NEAREST), (tw + i * (w * s + pad), y))
    return im


def on_grass_night(a):
    g = K.farm_ground(a.shape[1], a.shape[0])
    K.over(g, a, 0, 0)
    return C.night(np.dstack([g.astype(np.uint8), np.full(g.shape[:2], 255, np.uint8)]))


def today_crow(pose):
    """today's crow (src/crows.js crwPaint, read only), its boxes painted by the same rules"""
    B, BK = ['#0e0c12', '#1c1a24', '#2e2c3a', '#4a4a5e'], '#5a5a64'
    a = np.zeros((20, 24, 4), np.uint8)

    def P(px, py, w, h, col):
        a[max(0, py):max(0, py + h), max(0, px):max(0, px + w)] = C.hexrgb(col) + (255,)
    fly = pose.startswith('fly')
    x, y = 12, 7 if fly else 10
    for j in range(5):
        for i in range(-4, 4):
            if abs(i + .5) + abs(j - 2) * .8 <= 4.6:
                P(x + i, y + j, 1, 1, B[2] if j < 1 else B[1])
    if fly:
        P(x - 5, y + 1, 1, 3, B[1]); P(x - 6, y + 1, 1, 3, B[0]); P(x - 7, y, 1, 2, B[0]); P(x - 7, y + 3, 1, 1, B[0])
    else:
        P(x - 5, y + 3, 1, 1, B[1]); P(x - 6, y + 4, 2, 1, B[0]); P(x - 7, y + 5, 1, 1, B[0])
    P(x + 3, y - 2, 3, 3, B[1]); P(x + 4, y - 2, 1, 1, B[3]); P(x + 6, y - 1, 2, 1, BK)
    if not fly:
        P(x - 2, y + 2, 3, 1, B[3]); P(x - 1, y + 5, 1, 2, B[0]); P(x + 1, y + 5, 1, 2, B[0])
    else:
        far = {'fly0': [(-1, 1, 2), (-2, 0, 2), (-3, 0, 1), (-4, -1, 0), (-5, -1, -1)], 'fly1': [(-1, -3, 1), (-2, -4, -2), (-3, -5, -5), (-3, -3, -3)],
               'fly2': [(5, 1, 2), (6, 1, 1)]}[pose]
        near = {'fly0': [(-1, -2, 1), (-2, -3, 0), (-3, -4, -1), (-4, -4, -2), (-5, -5, -5), (-5, -3, -3), (-6, -6, -6), (-6, -4, -4)],
                'fly1': [(4, -4, 1), (5, -5, 0), (6, -6, -3), (7, -7, -7), (7, -5, -5)],
                'fly2': [(5, -2, 1), (6, -3, 0), (7, -4, -1), (8, -5, -5), (8, -3, -3)]}[pose]
        for dy, p, q in far:
            P(x + p, y + dy, q - p + 1, 1, B[0])
        for dy, p, q in near:
            P(x + p, y + dy, q - p + 1, 1, B[1]); P(x + q, y + dy, 1, 1, B[2])
        P(x - 2, y + 1, 3, 1, B[3])
    op = a[..., 3] > 0
    o = np.pad(op, 1)
    ring = (o[:-2, 1:-1] | o[2:, 1:-1] | o[1:-1, :-2] | o[1:-1, 2:]) & ~op
    a[ring] = (8, 6, 10, 255)
    return a


def day(items, w, h, base, s_her=30):
    """a strip of the farm's grass by day: (sprite, its anchor, x, shadow, lift)"""
    g = K.farm_ground(w, h)
    for a, (ax, ay), x, r, lift in items:
        if r:
            K.foot_shadow(g, x, base, *(r if isinstance(r, tuple) else (r,)))
        K.over(g, a, x - ax, base - ay - lift)
    return g.astype(np.uint8)


def both(a, out, name, big=3):
    im = Image.fromarray(a)
    im.save(os.path.join(out, name + '_1x.png'))
    im.resize((im.width * big, im.height * big), Image.NEAREST).save(os.path.join(out, '%s_%dx.png' % (name, big)))


def rounds(who, cols, rows, s, tw):
    """rows: (label, [(pose, facing) or None, ...]); each row three deep: this round, round 4, today's. An empty layer is left out"""
    def today(p, f):
        if who == 'crow':
            return today_crow('perch' if p == 'turned' else p)
        return K.today_hollow(p, f) if who == 'hollow' else None
    R, L = [], []
    for lab, cells in rows:
        for nm, fn in (('this round', K.rgba), ('round 4', K.earlier), ('today', None)):
            r = [None if c is None else (fn(who, *c) if fn else today(*c)) for c in cells]
            if any(a is not None for a in r):
                R.append(r)
                L.append((lab + '\n' if lab else '') + nm)
    return grid(R, L, cols if s > 1 or who == 'hollow' else [''] * len(cols), s, tw)


WAY = {'E': (1, 0), 'W': (-1, 0), 'S': (0, 1), 'N': (0, -1)}


# the shadow under four hooves: half its width, and how flat it lies
HOOVES = {'cow': (25, .18), 'goat': (16, .2), 'sheep': (16, .2), 'horse': (24, .19)}


def gif(out, who, clip, f, back=False, loops=1):
    """the clip as the game plays it. A walk stays in the middle and the ground goes by under it, by the clip's own track"""
    w, h, ax, ay = K.CELL[who]
    fr, tr = Q.frames(who, clip, f), Q.TRACK.get((who, clip, f))
    lift = Q.CROW_LIFT.get(clip) if who == 'crow' else None
    order = [i for _ in range(loops) for i in range(len(fr))]
    if back:
        order += order[-2:0:-1]
    big, W, H = {'hollow': 2, 'tuck': 4, 'crow': 5, 'hen': 5, 'cow': 3, 'goat': 4, 'sheep': 4, 'horse': 3}[who], w + 24, h + 24
    x = y = 0
    ims, ms = [], []
    for i in order:
        c, pal, t = fr[i]
        g = K.farm_ground(W, H, x, y)
        up = lift[i] if lift else 0
        if not (who == 'hollow' and clip == 'off' and i == 5):
            K.foot_shadow(g, 12 + ax, 12 + ay + (0 if who in HOOVES else 2), *HOOVES.get(who, (w // 7,)))
        K.over(g, C.render(c, pal), 12, 12 - up)
        ims.append(Image.fromarray(g.astype(np.uint8)).resize((W * big, H * big), Image.NEAREST))
        ms.append(t or 900)
        if tr:
            x, y = x + WAY[f][0] * tr[i], y + WAY[f][1] * tr[i]
    ims[0].save(os.path.join(out, '%s_%s_%s.gif' % (who, clip, f)), save_all=True, append_images=ims[1:], duration=ms, loop=0)


def clips(out):
    def save(rows, labs, n, name, big, tw):
        for s in (1, big):
            grid(rows, labs, [str(i) for i in range(n)], s, tw).save(os.path.join(out, '%s_%dx.png' % (name, s)))
    R, L = [], []
    old = np.array(Image.open(K.TODAY['hollow']).convert('RGBA'))
    for f in 'SENW':
        r = 'NWSE'.index(f) * 176
        R += [Q.rgba('hollow', 'walk', f), [old[r:r + 176, i * 96:i * 96 + 96] for i in range(8)]]
        L += [f + '\nthis round', f + '\ntoday']
    save(R, L, 8, 'hollow_walk', 3, 70)
    save([Q.rgba('hollow', 'reach', 'S')], ['S'], 3, 'hollow_reach', 3, 20)
    save([Q.rgba('hollow', 'idle', f) for f in 'SENW'], list('SENW'), 4, 'hollow_idle', 3, 20)
    save([Q.rgba('hollow', 'off', 'S')], ['S'], 6, 'hollow_off', 3, 20)
    for who, names in (('tuck', {'stand': 'breath', 'tail': 'tail', 'walk': 'walk', 'trot': 'trot', 'sit': 'sits', 'lie': 'lies down', 'growl': 'growl'}),
                       ('crow', {'peck': 'peck', 'hop': 'hop', 'off': 'takes off', 'fly': 'flies'})):
        rows = [(Q.rgba(who, k, f), n + ' ' + f) for k, n in names.items() for f in Q.CLIPS[who][k]]
        save([a for a, _ in rows], [b for _, b in rows], max(len(a) for a, _ in rows), who + '_clips', 4, 76)
    for f in 'SENW':
        gif(out, 'hollow', 'walk', f, loops=2)
    gif(out, 'hollow', 'idle', 'S')
    gif(out, 'hollow', 'reach', 'S', back=True)
    gif(out, 'hollow', 'off', 'S', back=True)
    for k, fs, back in (('walk', 'ESN', False), ('trot', 'E', False), ('tail', 'E', False), ('sit', 'E', True), ('lie', 'E', True), ('growl', 'ES', False)):
        for f in fs:
            gif(out, 'tuck', k, f, back=back)
    for k in ('peck', 'hop', 'off', 'fly'):
        gif(out, 'crow', k, 'E')


def main(out):
    os.makedirs(out, exist_ok=True)
    fly = ['perched', 'turned', 'flight 1', 'flight 2', 'flight 3']
    dog = ['standing', 'sitting', 'growl']
    names = {'post': 'on its post', 'house': 'its head to\nthe house', 'lane': 'facing\nthe lane', 'stand': 'standing', 'step': 'a close step'}

    def has(p, f):
        return p in K.poses('hollow', f)
    sets = {
        'hollow': ([[K.rgba('hollow', p, f) if has(p, f) else None for f in 'SENW'] for p in K.POSES['hollow']],
                   [names[p] for p in K.POSES['hollow']], list('SENW')),
        'crow': ([[K.rgba('crow', p, 'E') for p in K.POSES['crow']]], ['crow'], fly),
        'tuck': ([[K.rgba('tuck', p, f) for p in K.POSES['tuck']] for f in 'SE'], ['S', 'E'], dog),
    }
    for who, (rows, labs, cols) in sets.items():
        tw = 80 if who == 'hollow' else 40
        each = lambda fn: [[None if a is None else fn(a) for a in r] for r in rows]
        for s in (1, 4):
            cc = cols if s > 1 or who == 'hollow' else [''] * len(cols)
            grid(rows, labs, cc, s, tw).save(os.path.join(out, '%s_%dx.png' % (who, s)))
        grid(each(C.grey), labs, cols, 4, tw).save(os.path.join(out, who + '_grey_4x.png'))
        grid(each(on_grass_night), labs, cols, 4, tw).save(os.path.join(out, who + '_night_4x.png'))
    for s in (1, 4):
        rounds('hollow', list('SENW'), [(names[p], [(p, f) if has(p, f) else None for f in 'SENW']) for p in K.POSES['hollow']], s, 80).save(
            os.path.join(out, 'hollow_rounds_%dx.png' % s))
        rounds('crow', fly, [('', [(p, 'E') for p in K.POSES['crow']])], s, 70).save(os.path.join(out, 'crow_rounds_%dx.png' % s))
        rounds('tuck', dog, [(f, [(p, f) for p in K.POSES['tuck']]) for f in 'SE'], s, 70).save(os.path.join(out, 'tuck_rounds_%dx.png' % s))
    her, HA = K.her('S'), (24, 60)
    H, T, B = (48, 171), (24, 37), (12, 17)
    row = [(her, HA, 30, 9, 0)] + [(K.rgba('hollow', p, 'S'), H, 104 + i * 98, 15, 0) for i, p in enumerate(K.POSES['hollow'])]
    both(day(row, 556, 196, 182), out, 'hollow_scale')
    allr = [(her, HA, 30, 9, 0), (K.rgba('tuck', 'sit', 'S'), T, 76, 15, 0), (K.rgba('tuck', 'stand', 'E'), T, 124, 17, 0),
            (K.rgba('tuck', 'growl', 'E'), T, 176, 17, 0), (K.rgba('tuck', 'growl', 'S'), T, 226, 16, 0),
            (K.rgba('crow', 'perch', 'E'), B, 264, 8, 0), (K.rgba('crow', 'turned', 'E'), B, 290, 7, 0),
            (K.rgba('crow', 'fly0', 'E'), B, 150, 0, 70), (K.rgba('crow', 'fly1', 'E'), B, 190, 0, 90), (K.rgba('crow', 'fly2', 'E'), B, 230, 0, 74),
            (K.rgba('hollow', 'post', 'S'), H, 356, 14, 0)]
    both(day(allr, 412, 196, 182), out, 'scale_all')
    D = [1.7, 3.4, 5.5, 9]
    old = lambda p, f: K.earlier('hollow', p, f)
    both(np.vstack([K.hollow_scene(D, 'S', candle=True, h=236), K.hollow_scene(D, 'S', 'step', candle=True, h=236), K.hollow_scene(D, 'W', 'step', candle=True, h=236),
                    K.hollow_scene(D, 'S', candle=True, art=old, h=236), K.hollow_scene(D, 'S', art=K.today_hollow, h=236)]), out, 'hollow_lantern')
    clips(out)
    print('wrote', sorted(os.listdir(out)))


def dog(out):
    """round 6, Tuck alone: he eats, he leans on somebody, he lies facing us (asleep, and watching); and the side growl drawn again after
    round 5. The same sheets, small; the poses beside her and by themselves; each clip at the game's pace"""
    os.makedirs(out, exist_ok=True)
    rows = [('eats', 'eat', 'E'), ('leans, on\nhis left', 'lean', 'E'), ('leans, on\nhis right', 'lean', 'W'), ('lies down\nfacing us', 'lie', 'S'), ('lies,\nwatching', 'watch', 'S'),
            ('growl, side\n(redrawn)', 'growl', 'E')]
    clip = lambda c, f: [a[:, ::-1] for a in Q.rgba('tuck', c, 'E')] if f == 'W' else Q.rgba('tuck', c, f)      # W is E mirrored, as in the game
    fr = [clip(c, f) for _, c, f in rows]
    n, lab = max(len(a) for a in fr), [r[0] for r in rows]
    for s in (1, 4):
        grid(fr, lab if s > 1 else [''] * len(lab), [str(i) for i in range(n)] if s > 1 else [''] * n, s, 84 if s > 1 else 4).save(os.path.join(out, 'tuck_new_%dx.png' % s))
    for nm, fn in (('grey', C.grey), ('night', on_grass_night)):
        grid([[fn(a) for a in r] for r in fr], lab, [str(i) for i in range(n)], 4, 84).save(os.path.join(out, 'tuck_new_%s_4x.png' % nm))
    her, HA, T, at = K.her('S'), (24, 60), (24, 37), 22
    P = lambda c, f, i: clip(c, f)[i]
    row = [(her, HA, 62, 9, 0), (P('lean', 'E', 2), T, 62 - at, 15, 0), (her, HA, 132, 9, 0), (P('lean', 'W', 2), T, 132 + at, 15, 0),
           (P('eat', 'E', 0), T, 212, 17, 0), (P('eat', 'E', 5), T, 272, 17, 0), (P('lie', 'S', 2), T, 330, 17, 0), (P('watch', 'S', 0), T, 382, 17, 0)]
    old = [(P('stand', 'E', 0), T, 40, 17, 0), (P('sit', 'E', 2), T, 96, 15, 0), (P('sit', 'S', 1), T, 150, 15, 0), (P('lie', 'E', 2), T, 206, 17, 0),
           (P('growl', 'E', 0), T, 268, 17, 0), (P('growl', 'S', 0), T, 326, 16, 0), (P('stand', 'N', 0), T, 382, 13, 0)]
    both(np.vstack([day(row, 420, 84, 74), day(old, 420, 60, 52)]), out, 'tuck_farm')
    for c, f, back in (('eat', 'E', False), ('lie', 'S', True), ('watch', 'S', False), ('growl', 'E', False)):
        gif(out, 'tuck', c, f, back=back)
    ims, F = [], Q.frames('tuck', 'lean', 'E')
    order = [0, 1, 2, 3, 2, 1]
    for i in order:
        g = day([(her, HA, 52, 9, 0), (C.render(*F[i][:2]), T, 52 - at, 15, 0)], 84, 78, 68)
        ims.append(Image.fromarray(g).resize((84 * 4, 78 * 4), Image.NEAREST))
    ims[0].save(os.path.join(out, 'tuck_lean_E.gif'), save_all=True, append_images=ims[1:], duration=[F[i][2] for i in order], loop=0)
    print('wrote', sorted(os.listdir(out)))


def growl(out):
    """his growl side on, by itself: the bare outline in one flat colour first, then the sheets, beside his own standing picture and the front growl"""
    os.makedirs(out, exist_ok=True)
    R = lambda c, f, i: Q.rgba('tuck', c, f)[i]
    cells, names = [R('stand', 'E', 0), R('growl', 'E', 0), R('growl', 'E', 1), R('growl', 'S', 0), R('growl', 'S', 1)], ['stands', 'growls, 0', 'growls, 1', 'front, 0', 'front, 1']

    def flat(a):
        b = a.copy()
        b[a[..., 3] > 0] = (40, 34, 40, 255)
        return b
    for s in (1, 4):
        lab = lambda t: [t] if s > 1 else ['']
        grid([[flat(a) for a in cells[:3]]], lab('outline'), names[:3] if s > 1 else [''] * 3, s, 60 if s > 1 else 4).save(os.path.join(out, 'growl_outline_%dx.png' % s))
        grid([cells], lab('Tuck'), names if s > 1 else [''] * 5, s, 60 if s > 1 else 4).save(os.path.join(out, 'growl_%dx.png' % s))
    grid([[C.grey(a) for a in cells]], ['grey'], names, 4, 60).save(os.path.join(out, 'growl_grey_4x.png'))      # night: the game's own frames, his collar changes there
    T, W = (24, 37), lambda a: a[:, ::-1]
    row = [(cells[0], T, 34, 17, 0), (cells[1], T, 92, 18, 0), (K.her('S'), (24, 60), 146, 9, 0), (W(cells[2]), T, 204, 18, 0), (cells[3], T, 258, 16, 0)]
    both(day(row, 292, 84, 74), out, 'growl_farm')
    gif(out, 'tuck', 'growl', 'E')
    print('wrote', sorted(os.listdir(out)))


def hen(out):
    """the hens, one drawing in three coats: each clip a row, the coats side by side, and all of them on the farm beside her, Tuck and a crow"""
    os.makedirs(out, exist_ok=True)
    G = K.G
    coat = lambda k: dict(G.HEN_PAL, **list(G.HEN_COATS.values())[k])
    P = lambda c, f, i, k=0: (lambda a: a[:, ::-1] if f == 'W' else a)(C.render(Q.frames('hen', c, 'E' if f == 'W' else f)[i][0], coat(k)))
    rows = [('stands', [('stand', f, 0) for f in 'ESN']), ('walks, side', [('walk', 'E', i) for i in range(4)]), ('walks to us,\naway', [('walk', f, i) for f in 'SN' for i in (1, 3)]),
            ('pecks', [('peck', 'E', i) for i in range(3)]), ('stopped,\nlooking at you', [('caught', f, 0) for f in 'ES']), ('roosts', [('roost', f, i) for f in 'ES' for i in range(2)])]
    fr = [[P(*q) for q in r] for _, r in rows]
    n, lab = max(len(r) for r in fr), [t for t, _ in rows]
    three = [[P(c, f, i, k) for c, f, i in (('stand', 'E', 0), ('stand', 'S', 0), ('stand', 'N', 0), ('peck', 'E', 2), ('caught', 'E', 0), ('caught', 'S', 0), ('roost', 'E', 0), ('roost', 'S', 0))] for k in range(3)]
    for s in (1, 6):
        grid(fr, lab if s > 1 else [''] * len(lab), [str(i) for i in range(n)] if s > 1 else [''] * n, s, 90 if s > 1 else 4).save(os.path.join(out, 'hen_%dx.png' % s))
        grid(three, list(G.HEN_COATS) if s > 1 else [''] * 3, [''] * 8, s, 60 if s > 1 else 4).save(os.path.join(out, 'hen_coats_%dx.png' % s))
    for nm, fn in (('grey', C.grey), ('night', on_grass_night)):
        grid([[fn(a) for a in r] for r in three], list(G.HEN_COATS), [''] * 8, 6, 60).save(os.path.join(out, 'hen_coats_%s_6x.png' % nm))
    her, HA, H, T = K.her('S'), (24, 60), (12, 20), (24, 37)
    day_row = [(P('peck', 'E', 2, 0), H, 26, 6, 0), (P('stand', 'E', 0, 1), H, 58, 6, 0), (her, HA, 100, 9, 0), (P('stand', 'S', 0, 2), H, 138, 6, 0), (P('walk', 'W', 0, 0), H, 170, 6, 0),
               (Q.rgba('tuck', 'stand', 'E')[0], T, 222, 17, 0), (Q.rgba('crow', 'perch', 'E')[0] if 'perch' in Q.CROW else K.small('crow', G.CROW, K.CROW_POSES['perch']), (12, 17), 272, 5, 0), (P('stand', 'N', 0, 1), H, 304, 6, 0)]
    look = [(P('caught', 'E', 0, 0), H, 40, 6, 0), (P('caught', 'W', 0, 1), H, 84, 6, 0), (P('caught', 'S', 0, 2), H, 124, 6, 0), (P('stand', 'E', 0, 2), H, 162, 6, 0),
            (P('roost', 'E', 0, 1), H, 214, 7, 0), (P('roost', 'S', 0, 0), H, 240, 7, 0), (P('roost', 'W', 0, 2), H, 268, 7, 0)]
    both(np.vstack([day(day_row, 330, 84, 74), day(look, 330, 44, 34)]), out, 'hen_farm')
    for c, f, loops in (('walk', 'E', 3), ('walk', 'S', 3), ('peck', 'E', 1), ('stand', 'E', 1), ('roost', 'E', 1)):
        gif(out, 'hen', c, f, loops=loops)
    print('wrote', sorted(os.listdir(out)))


def herd(out, who, rows, two, farm):
    """one animal in two coats: `rows` of (clip, frame), `two` the poses shown in both coats, `farm` its rows on the grass: (clip, frame, coat, turned round, x), or a sprite of
    somebody else's as day() takes it. Nothing is labelled: the critics say what each row is"""
    os.makedirs(out, exist_ok=True)
    G, W = K.G, who.upper()
    w, h, ax, ay = K.CELL[who]
    pals = [dict(getattr(G, W + '_PAL'), **c) for c in getattr(G, W + '_COATS').values()]
    P = lambda c, i, k=0, back=False: (lambda a: a[:, ::-1] if back else a)(C.render(Q.frames(who, c, 'E')[i][0], pals[k]))
    fr = [[P(*q) for q in r] for r in rows]
    for s in (1, 4):
        grid(fr, [''] * len(fr), [''] * 4, s, 4).save(os.path.join(out, '%s_%dx.png' % (who, s)))
    for nm, fn in (('', lambda a: a), ('_grey', C.grey), ('_night', on_grass_night)):
        grid([[fn(P(c, i, k)) for c, i in two] for k in range(2)], [''] * 2, [''] * len(two), 3, 4).save(os.path.join(out, '%s_coats%s_3x.png' % (who, nm)))
    put = lambda q: (P(*q[:4]), (w - ax if q[3] else ax, ay), q[4], HOOVES[who], 0) if isinstance(q[0], str) else q
    both(np.vstack([day([put(q) for q in r], 340, H, base) for r, H, base in farm]), out, who + '_farm')
    for c in ('walk', 'stand', 'look', 'graze', 'lie', 'bleat', 'uneasy'):
        if c in Q.CLIPS[who]:
            gif(out, who, c, 'E', loops=2 if c == 'walk' else 1)
    print('wrote', sorted(os.listdir(out)))


HER = lambda x: (K.her('S'), (24, 60), x, 9, 0)
TUCK = lambda x: (Q.rgba('tuck', 'stand', 'E')[0], (24, 37), x, 17, 0)
HEN = lambda x: (Q.rgba('hen', 'stand', 'E')[0], (12, 20), x, 6, 0)


def cow(out):
    herd(out, 'cow', [[('stand', i) for i in (0, 1, 4, 5)], [('look', 0), ('look', 1)], [('graze', 0), ('graze', 2)], [('walk', i) for i in range(4)], [('walk', i) for i in range(4, 8)],
                      [('lie', 0), ('lie', 1), ('lielook', 0), ('lielook', 1)]],
         [('stand', 0), ('look', 0), ('graze', 0), ('lie', 0), ('lielook', 0)],
         [([('stand', 0, 0, False, 40), HER(112), ('look', 0, 1, True, 186), TUCK(246), HEN(290)], 84, 74),
          ([('graze', 0, 1, False, 40), ('walk', 2, 0, False, 124), ('lie', 0, 0, False, 206), ('lielook', 0, 1, True, 302)], 64, 56)])


def goat(out):
    """the goat, with her bell and without; beside the player, the cow and Tuck"""
    cow1 = (Q.rgba('cow', 'stand', 'E')[0], (31, 50), 118, HOOVES['cow'], 0)
    herd(out, 'goat', [[('stand', i) for i in (0, 1, 5)], [('look', 0), ('look', 1), ('bleat', 0), ('bleat', 1)], [('graze', 0), ('graze', 2)], [('walk', i) for i in range(4)],
                       [('walk', i) for i in range(4, 8)], [('lie', 0), ('lie', 1), ('lielook', 0), ('lielook', 1)]],
         [('stand', 0), ('look', 0), ('graze', 0), ('lie', 0), ('lielook', 0)],
         [([HER(30), ('look', 0, 0, False, 70), cow1, ('stand', 0, 1, True, 206), TUCK(256), HEN(300)], 84, 74),
          ([('graze', 0, 0, False, 24), ('walk', 2, 0, False, 90), ('bleat', 0, 0, True, 160), ('lie', 0, 0, False, 214), ('lielook', 0, 0, True, 290)], 64, 56)])


def sheep(out):
    """the sheep, white and brown; beside the player, the goat, the cow and Tuck"""
    cow1, goat1 = (Q.rgba('cow', 'stand', 'E')[0], (31, 50), 170, HOOVES['cow'], 0), (Q.rgba('goat', 'look', 'E')[0], (22, 44), 112, HOOVES['goat'], 0)
    herd(out, 'sheep', [[('stand', i) for i in (0, 1, 5)], [('look', 0), ('look', 1)], [('graze', 0), ('graze', 2)], [('walk', i) for i in range(4)],
                        [('walk', i) for i in range(4, 8)], [('lie', 0), ('lie', 1), ('lielook', 0), ('lielook', 1)]],
         [('stand', 0), ('look', 0), ('graze', 0), ('lie', 0), ('lielook', 0)],
         [([HER(24), ('stand', 0, 0, False, 62), goat1, cow1, ('look', 0, 1, True, 256), TUCK(306)], 84, 74),
          ([('graze', 0, 0, False, 24), ('walk', 2, 1, False, 88), ('walk', 5, 0, True, 160), ('lie', 0, 0, False, 214), ('lielook', 0, 0, True, 296)], 64, 56)])


def horse(out):
    """Ezra's horse, plain and with ribbons; beside the player, the cow, the sheep and Tuck"""
    cow1, sheep1 = (Q.rgba('cow', 'stand', 'E')[0], (31, 50), 176, HOOVES['cow'], 0), (Q.rgba('sheep', 'stand', 'E')[0], (21, 42), 250, HOOVES['sheep'], 0)
    herd(out, 'horse', [[('stand', i) for i in (0, 1, 4)], [('look', 0), ('look', 1), ('uneasy', 0)], [('uneasy', 2), ('graze', 0), ('graze', 2)], [('walk', i) for i in range(4)],
                        [('walk', i) for i in range(4, 8)]],
         [('stand', 0), ('look', 0), ('graze', 0), ('uneasy', 2)],
         [([HER(26), ('stand', 0, 0, False, 78), cow1, sheep1, TUCK(312)], 92, 82),
          ([('graze', 0, 0, False, 36), ('look', 0, 1, True, 156), HER(200), ('walk', 2, 0, False, 250)], 92, 82)])
