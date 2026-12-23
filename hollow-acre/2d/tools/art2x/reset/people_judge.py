#!/usr/bin/env python3
"""people_judge.py: the critic folder for the townsfolk, in the reset format.

    python3 -I people.py judge <folder>      (tools/art2x/judge/<name>, gitignored, or the scratchpad)

  cold_1x / _4x               every person facing S and E in a mixed order, no names: the cold read
  <person>_1x / _4x           the new sprite over today's own, columns S E N W
  <person>_values_4x          the same sheet in four flat values; <person>_grey_4x in grey; <person>_night_4x under the moon grade
  <person>_idle_4x, .gif      the idle's four frames (rest, the breath twice, the blink) facing S E N W; the loop as the game plays it (3 a second, one blink in three)
  <person>_walk_1x / _4x, gif the walk's 8 frames, new over today's, and its loops at the town's 17 a second (only the facings drawn so far)
  outlines_1x / _4x           her and them as solid shapes, S E N W
  scale_1x / _3x              them beside her on the farm's grass, S and then E; the row under it the same people as today draws them
  funeral_1x / _3x            the line-up in black on the same grass, by day and under the moon grade (a swap of ramps, no redraw)
Nothing from any reference library is copied here; the comparisons are added by the coordinator. The brief is by hand.
"""
import os
import numpy as np
from PIL import Image
import core as C
import creatures as K
import people as P
from creatures_judge import grid

F = 'SENW'
VAL = (30, 92, 160, 232)


def values(a):
    """four flat values, cut on the grey (dark, mid-dark, mid-light, light)"""
    g = C.grey(a)
    v = np.digitize(g[..., 0], (56, 118, 188))
    for i in range(3):
        g[..., i] = np.array(VAL, np.uint8)[v]
    return g


def solid(a):
    s = a.copy()
    s[a[..., 3] > 0] = (18, 14, 20, 255)
    return s


def night(a):
    """on the farm's grass under the moon grade"""
    g = K.farm_ground(a.shape[1], a.shape[0])
    K.over(g, a, 0, 0)
    return C.night(np.dstack([g.astype(np.uint8), np.full(g.shape[:2], 255, np.uint8)]))


def strip(items, step=40, h=62, base=56):
    """sprites in a row on the farm's grass, their soles on one line, each with the engine's foot shadow"""
    g = K.farm_ground(step * len(items) + 8, h)
    for i, a in enumerate(items):
        if a is None:
            continue
        x = 4 + step // 2 + i * step
        K.foot_shadow(g, x, base, 9)
        K.over(g, a, x - 24, base - 60)
    return g.astype(np.uint8)


def save(a, out, name, big):
    im = Image.fromarray(a)
    im.save(os.path.join(out, name + '_1x.png'))
    im.resize((im.width * big, im.height * big), Image.NEAREST).save(os.path.join(out, '%s_%dx.png' % (name, big)))


def gif(rows, path, ms, s=4):
    """rows[facing][frame] -> one loop with the facings side by side on the farm's grass"""
    n, fr = len(rows[0]), []
    for k in range(n):
        g = K.farm_ground(48 * len(rows), 64)
        for i, r in enumerate(rows):
            K.over(g, r[k], i * 48, 0)
        fr.append(Image.fromarray(g.astype(np.uint8)).resize((48 * len(rows) * s, 64 * s), Image.NEAREST))
    fr[0].save(path, save_all=True, append_images=fr[1:], duration=ms, loop=0)


def main(out):
    os.makedirs(out, exist_ok=True)
    j = lambda n: os.path.join(out, n)
    mixed = [P.rgba(w, f) for f in 'SE' for w in reversed(P.IDS)]
    for s in (1, 4):
        grid([mixed], [''], [''] * len(mixed), s, 4).save(j('cold_%dx.png' % s))
    for w in P.IDS:
        name = P.NAMES[w].lower()
        rows = [[P.rgba(w, f) for f in F], [P.today(w, f) for f in F]]
        labs = ['new', 'today']
        for s in (1, 4):
            grid(rows, labs, list(F), s, 40).save(j('%s_%dx.png' % (name, s)))
        for tag, fn in (('values', values), ('grey', C.grey), ('night', night)):
            grid([[fn(a) for a in r] for r in rows], labs, list(F), 4, 40).save(j('%s_%s_4x.png' % (name, tag)))
        idle = [[P.rgba(w, f, k) for k in range(4)] for f in F]
        grid(idle, list(F), ['rest', 'breath', 'breath', 'blink'], 4, 40).save(j(name + '_idle_4x.png'))
        gif([[r[k] for k in (0, 1, 2, 3, 0, 1, 2, 0, 0, 1, 2, 0)] for r in idle], j(name + '_idle.gif'), 333)
        walks = [f for f in F if P.has_walk(w, f)]
        if walks:
            rows, labs = [], []
            for f in walks:
                rows += [[P.walk_rgba(w, f, k) for k in range(1, 9)], [P.today(w, f, k, 'walk') for k in range(1, 9)]]
                labs += ['new ' + f, 'today']
            for s in (1, 4):
                grid(rows, labs, [str(k) for k in range(1, 9)], s, 40).save(j('%s_walk_%dx.png' % (name, s)))
            gif(rows[::2], j(name + '_walk.gif'), 60)
            gif(rows[1::2], j(name + '_walk_today.gif'), 60)
    people = [[P.her(f) for f in F]] + [[P.rgba(w, f) for f in F] for w in P.IDS]
    for s in (1, 4):
        grid([[solid(a) for a in r] for r in people], ['her'] + [P.NAMES[w] for w in P.IDS], list(F), s, 50).save(j('outlines_%dx.png' % s))
    order = ['her'] + P.IDS
    pic = lambda w, f, old: P.her(f) if w == 'her' else P.today(w, f) if old else P.rgba(w, f)
    save(np.vstack([strip([pic(w, f, old) for f in 'SE' for w in order]) for old in (False, True)]), out, 'scale', 3)
    black = strip([P.rgba(w, f, 0, 'funeral') for f in F for w in P.IDS])
    dark = C.night(np.dstack([black, np.full(black.shape[:2], 255, np.uint8)]))[..., :3]
    save(np.vstack([black, dark]), out, 'funeral', 3)
    print('wrote', len(os.listdir(out)), 'files:', ' '.join(sorted(os.listdir(out))))
