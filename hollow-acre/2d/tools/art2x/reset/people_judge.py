#!/usr/bin/env python3
"""people_judge.py: the critic folder for the townsfolk, in the reset format.

    python3 -I people.py judge <folder>      (tools/art2x/judge/<name>, gitignored, or the scratchpad)

  cold_1x / _4x               every person facing S and E in a mixed order, no names: the cold read
  <person>_1x / _4x           three rows, columns S E N W: the new sprite, the round before (git, PREV) and today's own
  <person>_values_4x          the same sheet in four flat values; <person>_grey_4x in grey; <person>_night_4x under the moon grade
  <person>_idle_4x, .gif      the idle's four frames (rest, the breath twice, the blink) facing S E N W; the loop as the game plays it (3 a second, one blink in three)
  <person>_walk_1x / _4x      the walk's 8 frames facing S E N W, each new row over the round before's (where it had one)
  <person>_walk_SN.gif, _EW   the walks at the frame rate asked for (FPS), the farm's grass going by at GROUND px a frame, so a sliding foot shows
  <person>_today_1x / _4x     today's own sprite, every frame whole: standing and the walk's eight, facing S E N W
  ground_track_4x, .txt       side on, the feet of each frame laid where they fall on the ground: a planted foot stays between the same two lines
  outlines_1x / _4x           her and them as solid shapes, S E N W
  scale_1x / _3x              them beside her on the farm's grass, S and then E; then the round before, then today's
  funeral_1x / _3x            the line-up in black on the same grass, by day and under the moon grade
Nothing from any reference library is copied here; the comparisons are added by the coordinator. The brief is by hand.
"""
import importlib.util, os, subprocess, types
import numpy as np
from PIL import Image
import core as C
import creatures as K
import people as P
from creatures_judge import grid

F = 'SENW'
PREV = '389ea55e'                              # the round before, read from git
FPS = {'mae': 10, 'agnes': 8}                  # the walk's frames a second
# px of ground a frame, as the game steps them (src/people3.js: fpm and ns, frames to a metre of 32 px)
GROUND = {'mae': {'E': 3, 'W': 3, 'S': 2.4, 'N': 2.4}, 'agnes': {'E': 2.4, 'W': 2.4, 'S': 1.7, 'N': 1.7}}


def before():
    """the round before: this composer over that round's people_f.py"""
    path = 'hollow-acre/2d/tools/art2x/reset/people_f.py'
    top = subprocess.run(['git', '-C', P.HERE, 'rev-parse', '--show-toplevel'], capture_output=True, text=True).stdout.strip()
    src = subprocess.run(['git', '-C', top, 'show', '%s:%s' % (PREV, path)], capture_output=True, text=True, check=True).stdout
    old = types.ModuleType('people_f_before')
    exec(compile(src, path, 'exec'), old.__dict__)
    spec = importlib.util.spec_from_file_location('people_before', os.path.join(P.HERE, 'people.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.P = old
    return m


def loop(who, faces, path, s=3):
    """two walks side by side, the ground going by under each: whole walks, until the 192 px grass has come round"""
    d = {'S': (0, 1), 'E': (1, 0), 'N': (0, -1), 'W': (-1, 0)}
    fr, px = [], GROUND[who][faces[0]]
    for k in range(int(round(192 / px))):
        out = []
        for f in faces:
            g = K.farm_ground(56, 72, int(round(d[f][0] * px * k)) % 192, int(round(d[f][1] * px * k)) % 192)
            K.foot_shadow(g, 28, 64, 9)
            K.over(g, P.walk_rgba(who, f, k % 8 + 1), 4, 4)
            out.append(g)
        im = Image.fromarray(np.hstack(out).astype(np.uint8))
        fr.append(im.resize((im.width * s, im.height * s), Image.NEAREST))
    fr[0].save(path, save_all=True, append_images=fr[1:], duration=1000 // FPS[who], loop=0)


def track(out):
    """side on: each frame's feet at their place on the ground, one row a frame, a line for each frame's ground"""
    s, rows, text = 4, [], []
    for who in P.IDS:
        for f in 'EW':
            g, px = 1 if f == 'E' else -1, GROUND[who][f]
            far = int(round(7 * px))
            im = np.full((8 * 9, 48 + far, 3), 236, np.uint8)
            im[:, [int(round(i * px)) for i in range(int((47 + far) / px))]] = (214, 210, 202)
            soles = []
            for k in range(8):
                a = P.walk_rgba(who, f, k + 1)[55:63]
                x = int(round(px * k)) if g > 0 else far - int(round(px * k))
                cell = im[k * 9:k * 9 + 8, x:x + 48]
                m = a[..., 3] > 0
                cell[m] = a[..., :3][m]
                xs = np.where(P.walk_chars(who, f, k + 1)[P.SOLE] != '.')[0]
                runs = [(int(r[0]), int(r[-1])) for r in np.split(xs, np.where(np.diff(xs) > 1)[0] + 1)] if len(xs) else []
                soles.append([(p + x, q + x) for p, q in runs])
            rows.append(im)
            text.append('%s facing %s, %g px of ground a frame, %d frames a second (%.2f m/s): what touches the ground (first and last px '
                        'on the ground\'s own ruler), frame by frame' % (P.NAMES[who], f, px, FPS[who], px * FPS[who] / 32))
            text += ['  frame %d  %s' % (k + 1, '  '.join('%d-%d' % r for r in v)) for k, v in enumerate(soles)]
        for f in 'SN':
            v = [int(np.where((P.walk_chars(who, f, k) != '.').any(1))[0].max()) for k in range(1, 9)]
            text.append('%s facing %s, %g px of ground a frame: the lower sole\'s row by frame %s' % (P.NAMES[who], f, GROUND[who][f], v))
    w = max(r.shape[1] for r in rows)
    pad = [np.pad(r, ((0, 0), (0, w + 6 - r.shape[1]), (0, 0)), constant_values=110) for r in rows]
    im = Image.fromarray(np.vstack([np.hstack(pad[i:i + 2] + ([] if i + 1 < len(pad) else [pad[i]])) for i in range(0, len(pad), 2)]))
    im.resize((im.width * s, im.height * s), Image.NEAREST).save(os.path.join(out, 'ground_track_4x.png'))
    open(os.path.join(out, 'ground_track.txt'), 'w').write('\n'.join(text) + '\n')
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
    O = before()
    mixed = [P.rgba(w, f) for f in 'SE' for w in reversed(P.IDS)]
    for s in (1, 4):
        grid([mixed], [''], [''] * len(mixed), s, 4).save(j('cold_%dx.png' % s))
    for w in P.IDS:
        name = P.NAMES[w].lower()
        rows = [[P.rgba(w, f) for f in F], [O.rgba(w, f) for f in F], [P.today(w, f) for f in F]]
        labs = ['new', 'before', 'today']
        for s in (1, 4):
            grid(rows, labs, list(F), s, 44).save(j('%s_%dx.png' % (name, s)))
        for tag, fn in (('values', values), ('grey', C.grey), ('night', night)):
            grid([[fn(a) for a in r] for r in rows], labs, list(F), 4, 44).save(j('%s_%s_4x.png' % (name, tag)))
        idle = [[P.rgba(w, f, k) for k in range(4)] for f in F]
        grid(idle, list(F), ['rest', 'breath', 'breath', 'blink'], 4, 40).save(j(name + '_idle_4x.png'))
        gif([[r[k] for k in (0, 1, 2, 3, 0, 1, 2, 0, 0, 1, 2, 0)] for r in idle], j(name + '_idle.gif'), 333)
        rows, labs = [], []
        for f in F:
            for m, tag in ((P, 'new '), (O, 'before ')):
                if m.has_walk(w, f):
                    rows.append([m.walk_rgba(w, f, k) for k in range(1, 9)])
                    labs.append(tag + f)
        for s in (1, 4):
            grid(rows, labs, [str(k) for k in range(1, 9)], s, 48).save(j('%s_walk_%dx.png' % (name, s)))
        for faces in ('SN', 'EW'):
            loop(w, faces, j('%s_walk_%s.gif' % (name, faces)))
        own = [[P.today(w, f)] + [P.today(w, f, k, 'walk') for k in range(1, 9)] for f in F]
        for s in (1, 4):
            grid(own, list(F), ['stand'] + [str(k) for k in range(1, 9)], s, 40).save(j('%s_today_%dx.png' % (name, s)))
    track(out)
    people = [[P.her(f) for f in F]] + [[P.rgba(w, f) for f in F] for w in P.IDS]
    for s in (1, 4):
        grid([[solid(a) for a in r] for r in people], ['her'] + [P.NAMES[w] for w in P.IDS], list(F), s, 50).save(j('outlines_%dx.png' % s))
    order = ['her'] + P.IDS
    pic = lambda w, f, m: P.her(f) if w == 'her' else P.today(w, f) if m is None else m.rgba(w, f)
    save(np.vstack([strip([pic(w, f, m) for f in 'SE' for w in order]) for m in (P, O, None)]), out, 'scale', 3)
    black = strip([P.rgba(w, f, 0, 'funeral') for f in F for w in P.IDS])
    dark = C.night(np.dstack([black, np.full(black.shape[:2], 255, np.uint8)]))[..., :3]
    save(np.vstack([black, dark]), out, 'funeral', 3)
    print('wrote', len(os.listdir(out)), 'files:', ' '.join(sorted(os.listdir(out))))
