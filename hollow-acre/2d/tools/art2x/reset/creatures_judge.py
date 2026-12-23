#!/usr/bin/env python3
"""creatures_judge.py: the critic folder for the creatures, in the reset format.

    python3 -I creatures.py judge <folder>      (tools/art2x/judge/<name>, gitignored, or the scratchpad)

  hollow_1x / _4x, hollow_grey_4x, hollow_night_4x     the Hollow: rows post, stand, step; columns S E N W; transparent (night: on
                                                       the farm's own grass under the moon grade)
  hollow_scale_1x / _3x        by day on the farm's grass, her locked idle frame beside it, for its size
  hollow_lantern_1x / _3x      full night as the game lights it (creatures.night_game): she stands in her lantern's pool, the Hollow
                               at three distances. Top row the light as the game places it today, second row the same drawing with
                               the candle on the light layer, third row today's creature in today's light
  crow_*, tuck_*               the same sheets for the crow (one row) and Tuck (rows S, E); crow_fly.gif the beat at the game's pace
  scale_all_1x / _3x           all three beside her on the farm's grass
  today_vs_new_1x / _4x        the Hollow's frames beside today's own; the crow's beside today's bird (painted by src/crows.js's own
                               rules, ported here); Tuck has no version today
Nothing from any reference library is copied here; the comparisons are added by the coordinator. The brief is by hand.
"""
import os
import numpy as np
from PIL import Image, ImageDraw
import core as C
import creatures as K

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
            K.foot_shadow(g, x, base, r)
        K.over(g, a, x - ax, base - ay - lift)
    return g.astype(np.uint8)


def both(a, out, name, big=3):
    im = Image.fromarray(a)
    im.save(os.path.join(out, name + '_1x.png'))
    im.resize((im.width * big, im.height * big), Image.NEAREST).save(os.path.join(out, '%s_%dx.png' % (name, big)))


def main(out):
    os.makedirs(out, exist_ok=True)
    sets = {
        'hollow': ([[K.rgba('hollow', p, f) for f in 'SENW'] for p in K.POSES['hollow']], ['on its post', 'standing', 'a close step'], list('SENW')),
        'crow': ([[K.rgba('crow', p, 'E') for p in K.POSES['crow']]], ['crow'], ['perched', 'turned', 'flight 1', 'flight 2', 'flight 3']),
        'tuck': ([[K.rgba('tuck', p, f) for p in K.POSES['tuck']] for f in 'SE'], ['S', 'E'], ['standing', 'sitting', 'growl']),
    }
    for who, (rows, labs, cols) in sets.items():
        tw = 80 if who == 'hollow' else 40
        for s in (1, 4):
            cc = cols if s > 1 or who == 'hollow' else [''] * len(cols)
            grid(rows, labs, cc, s, tw).save(os.path.join(out, '%s_%dx.png' % (who, s)))
        grid([[C.grey(a) for a in r] for r in rows], labs, cols, 4, tw).save(os.path.join(out, who + '_grey_4x.png'))
        grid([[on_grass_night(a) for a in r] for r in rows], labs, cols, 4, tw).save(os.path.join(out, who + '_night_4x.png'))
    her, HA = K.her('S'), (24, 60)
    H, T, B = (48, 171), (24, 37), (12, 17)
    row = [(her, HA, 30, 9, 0)] + [(K.rgba('hollow', p, 'S'), H, 100 + i * 100, 15, 0) for i, p in enumerate(K.POSES['hollow'])]
    both(day(row, 360, 196, 182), out, 'hollow_scale')
    allr = [(her, HA, 30, 9, 0), (K.rgba('tuck', 'sit', 'S'), T, 72, 13, 0), (K.rgba('tuck', 'stand', 'E'), T, 118, 15, 0),
            (K.rgba('tuck', 'growl', 'E'), T, 170, 15, 0), (K.rgba('crow', 'perch', 'E'), B, 214, 4, 0), (K.rgba('crow', 'turned', 'E'), B, 240, 4, 0),
            (K.rgba('crow', 'fly0', 'E'), B, 150, 0, 70), (K.rgba('crow', 'fly1', 'E'), B, 184, 0, 84), (K.rgba('crow', 'fly2', 'E'), B, 218, 0, 74),
            (K.rgba('hollow', 'post', 'S'), H, 304, 14, 0)]
    both(day(allr, 356, 196, 182), out, 'scale_all')
    D = [3, 5.5, 8.5]
    both(np.vstack([K.hollow_scene(D, 'W'), K.hollow_scene(D, 'W', candle=True), K.hollow_scene(D, 'W', art=K.today_hollow)]), out, 'hollow_lantern')
    tv = [[K.rgba('hollow', p, f) for f in 'SENW'] + [K.today_hollow(p, f) for f in 'SENW'] for p in K.POSES['hollow']]
    cols = ['new ' + f for f in 'SENW'] + ['today ' + f for f in 'SENW']
    ct = [[K.rgba('crow', p, 'E') for p in K.POSES['crow']], [today_crow('perch' if p == 'turned' else p) for p in K.POSES['crow']]]
    for s in (1, 4):
        grid(tv, ['on its post', 'standing', 'a step'], cols, s, 80).save(os.path.join(out, 'today_vs_new_hollow_%dx.png' % s))
        grid(ct, ['new', 'today'], ['perched', 'turned', 'flight 1', 'flight 2', 'flight 3'] if s > 1 else [''] * 5, s, 50).save(
            os.path.join(out, 'today_vs_new_crow_%dx.png' % s))
    fr = []
    for p in ('fly0', 'fly1', 'fly2', 'fly1'):
        g = K.farm_ground(40, 32)
        K.over(g, K.rgba('crow', p, 'E'), 8, 6)
        fr.append(Image.fromarray(g.astype(np.uint8)).resize((160, 128), Image.NEAREST))
    fr[0].save(os.path.join(out, 'crow_fly.gif'), save_all=True, append_images=fr[1:], duration=100, loop=0)
    print('wrote', sorted(os.listdir(out)))
