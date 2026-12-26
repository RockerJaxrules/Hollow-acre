#!/usr/bin/env python3
"""feet_track.py: does a walk pass its feet? The numbers of a walk or a run read off the finished frames, for any body.

A step is contact, down, PASSING, up. Her walk side on once went contact, down, foot still behind, foot in front (13 px in one frame): she
hopped. Nobody saw it in 1x strips for six rounds; this test does.

    python3 -I feet_track.py check             her walk and run (sample.frames), exit 1 if a rule is broken
    python3 -I feet_track.py people [id ...]   the townsfolk's sheets (spr/v3/people), a line each; exit 1 if one fails
    python3 -I feet_track.py tuck              Tuck's walk and trot (spr/v3/creatures)
    python3 -I feet_track.py show <sheet> <row N,W,S,E> [px]     the numbers of one row of a 48 px sheet
    python3 -I feet_track.py faults            planted faults, each must be found

SIDE ON (E and W; W is read mirrored, so x grows the way they walk). The band is the lowest BAND rows over the soles' row; its first
and last column are the legs' reach that frame. Everything is in the body's own frame; `px` is the ground a frame covers.
  passing   between two contacts (the two widest reaches) there is a frame whose feet are together: its reach is at most a foot and 4 px
  back      after the push-off the swinging foot never goes back: the reach's rear edge only comes forward (1 px allowed)
  jump      no foot moves more than JUMP of the whole swing in one frame, and the fastest frame is not the first or the last
  plant     what stands on the ground keeps its place on it within 1 px (heel while it is flat, toe when the heel is up)
FACING US OR AWAY (S and N) a foot's place is its sole's row, the feet either side of the anchor's column.
  stance    the standing foot goes with the ground, up the screen facing us, down it facing away: at most 2 px lost in a stance
  jump      no foot moves more than JUMP_SN rows in one frame
  bob       the top of the head moves at most 1 px between two frames and 2 px in all
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image

ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
BAND = 5            # rows of the boots (more, and a long hem is taken for a foot)
ROWS = {'quinn': 4, 'corwin': 4}      # who has something else in the fifth row: his coat's hem, his petrol can when he sinks
UNLADEN = ('lyle', 'hollis', 'gideon', 'wes', 'corwin', 'finn')  # whose load (or a boy's hand) hangs in front of his feet: measured on the same step with nothing carried (people_t.unladen)
JUMP = 0.75         # of a swing's whole way, in one frame
JUMP_SN = 6


def reach(a, gy, band=BAND):
    """the band's first and last opaque column"""
    x = np.nonzero(a[gy - band + 1:gy + 1].any(0))[0]
    return int(x.min()), int(x.max())


def ground(a, gy):
    """the pieces that stand on the soles' row: [(first, last)], joined over a gap of 1 px"""
    x = np.nonzero(a[gy])[0]
    out = []
    for v in x:
        if out and v - out[-1][1] <= 2:
            out[-1][1] = int(v)
        else:
            out.append([int(v), int(v)])
    return [tuple(q) for q in out]


def side(frames, facing, px, band=BAND):
    """the numbers of a walk side on: frames RGBA, in order, a whole cycle (two steps)"""
    al = [f[..., 3] > 0 for f in frames]
    if facing == 'W':
        al = [a[:, ::-1] for a in al]
    gy = max(int(np.nonzero(a.any(1))[0].max()) for a in al)
    m = {'gy': gy, 'reach': [reach(a, gy, band) for a in al], 'ground': [ground(a, gy) for a in al],
         'head': [int(np.nonzero(a.any(1))[0].min()) for a in al], 'px': px}
    m['width'] = [b - a + 1 for a, b in m['reach']]
    return m


def judge_side(m, run=False):
    n = len(m['reach'])
    w, out = m['width'], []
    h = n // 2
    c = max(range(h), key=lambda k: w[k] + w[k + h])                      # the contact: the widest reach, half a cycle apart
    foot = max([b - a + 1 for g in m['ground'] for a, b in g if b - a + 1 <= 14] or [8])
    for s in (c, c + h):
        ks = [(s + i) % n for i in range(h + 1)]
        name = 'step from frame %d' % (ks[0] + 1)
        mid = min(ks[1:-1], key=lambda k: w[k])
        if not run and w[mid] > foot + 4:
            out.append('%s: no passing pose: the narrowest reach is %d px at frame %d, a foot is %d' % (name, w[mid], mid + 1, foot))
        # the swinging foot: the rear edge up to the passing frame, the front edge after it
        rear = [m['reach'][k][0] for k in ks]
        front = [m['reach'][k][1] for k in ks]
        i = ks.index(mid)
        for j in range(1, i + 1):
            if rear[j] < rear[j - 1] - 1 and not run:
                out.append('%s: the swinging foot goes back %d px at frame %d' % (name, rear[j - 1] - rear[j], ks[j] + 1))
        length = min(foot, w[ks[0]] // 2)
        toe = [rear[j] + length - 1 for j in range(i)] + [max(front[i], rear[i] + length - 1)] + front[i + 1:]
        way = max(toe) - min(toe)
        steps = [toe[j + 1] - toe[j] for j in range(len(toe) - 1)]
        if not run and way and max(steps) > max(4, JUMP * way):
            out.append('%s: the swinging foot jumps %d of its %d px into frame %d (%s)' % (name, max(steps), way, ks[steps.index(max(steps)) + 1] + 1, steps))
        m.setdefault('toe', []).append(toe)
    # what stands on the ground: each frame's pieces, against the frame before's carried back by the ground
    for k in range(n):
        g0, g1 = m['ground'][k], m['ground'][(k + 1) % n]
        for a, b in g0:
            for c0, d in g1:
                if c0 <= b - m['px'] + 2 and d >= a - m['px'] - 2 and d - c0 <= b - a + 3:
                    heel, toe = c0 - (a - m['px']), d - (b - m['px'])
                    if min(abs(heel), abs(toe)) > 1:
                        out.append('frame %d to %d: the planted foot slides %+d px' % (k + 1, (k + 1) % n + 1, min((heel, toe), key=abs)))
    return out


def front(frames, facing, px):
    """the numbers of a walk facing us or away: each foot's sole row, the feet standing either side of the anchor's column"""
    al = [f[..., 3] > 0 for f in frames]
    m = {'px': px, 'facing': facing, 'head': [int(np.nonzero(a.any(1))[0].min()) for a in al], 'sole': []}
    c, low = al[0].shape[1] // 2, max(int(np.nonzero(a.any(1))[0].max()) for a in al)
    for a in al:
        q = []
        for b in (a[low - 14:low + 1, c - 12:c], a[low - 14:low + 1, c:c + 12]):
            y = np.nonzero(b.sum(1) >= 2)[0]                              # (a sole is two px at least)
            q.append(int(y.max()) + low - 14 if len(y) else 0)
        m['sole'].append(tuple(q))
    return m


def judge_front(m, run=False):
    out, n, way = [], len(m['sole']), {'S': -1, 'N': 1}[m['facing']]
    h, feet = n // 2, [[s[i] for s in m['sole']] for i in (0, 1)]
    m['stance'] = []
    for y, who in zip(feet, ('screen left', 'screen right')):
        d = [y[(k + 1) % n] - y[k] for k in range(n)]
        for k in range(n):
            if abs(d[k]) > JUMP_SN:
                out.append('frame %d to %d: the %s foot jumps %d rows' % (k + 1, (k + 1) % n + 1, who, d[k]))
        # its stance: the half cycle (in a run two frames) in which it goes furthest with the ground
        t = 2 if run else h
        got = max(sum(way * d[(k + i) % n] for i in range(t)) for k in range(n))
        m['stance'].append(got)
        if abs(got - t * m['px']) > 2:
            out.append('the %s foot slides: it goes %d px with the ground while it stands, the ground %.1f' % (who, got, t * m['px']))
    return out


def judge_bob(m):
    h, n = m['head'], len(m['head'])
    out = ['frame %d to %d: the head moves %d px' % (k + 1, (k + 1) % n + 1, h[(k + 1) % n] - h[k]) for k in range(n) if abs(h[(k + 1) % n] - h[k]) > 1]
    if max(h) - min(h) > 2:
        out.append('the head moves %d px in all' % (max(h) - min(h)))
    return out


def judge(frames, facing, px, run=False, band=BAND):
    if facing in 'EW':
        m = side(frames, facing, px, band)
        return m, judge_side(m, run) + judge_bob(m)
    m = front(frames, facing, px)
    return m, judge_front(m, run) + judge_bob(m)


def line(m):
    if 'reach' in m:
        return 'reach %s  width %s  ground %s  head %s' % (m['reach'], m['width'], m['ground'], m['head'])
    return 'soles %s  stance %s  head %s' % (m['sole'], m['stance'], m['head'])


def her(clip):
    import core as C, sample as SM
    fr = SM.frames('f') if clip == 'walk' else SM.frames_run('f')
    return {f: [C.render(C.compose(fr['%s_%s_%d' % (clip, f, k)]), C.PAL['f']) for k in range(1, 9)] for f in 'NWSE'}


HER_PX = {'walk': {'E': 4, 'W': 4, 'S': 2, 'N': 2}, 'run': {'E': 4, 'W': 4, 'S': 3, 'N': 3}}


def cells(path, row, cols, fw=48, fh=64):
    im = np.array(Image.open(path).convert('RGBA'))
    return [im[row * fh:(row + 1) * fh, c * fw:(c + 1) * fw] for c in cols]


def check_her(say=print):
    bad = 0
    for clip in ('walk', 'run'):
        fr = her(clip)
        for f in 'EWSN':
            m, out = judge(fr[f], f, HER_PX[clip][f], clip == 'run')
            say('her %s %s: %s' % (clip, f, 'ok' if not out else ''))
            say('    ' + line(m))
            for r in out:
                say('    ' + r)
            bad += len(out)
    return bad


def rate(n, f):
    """the px of ground a frame carries for one of the town: 32 over the frames to a metre in his or her row of src/people3.js (fpm side on, ns facing
    us and away; fpm where there is no ns, 3 px where there is neither)"""
    m = re.search(r"pe3Row\('%s',\{(.*)" % re.escape(n), open(os.path.join(ROOT, 'src', 'people3.js')).read())
    v = {k: float(x) for k, x in re.findall(r'\b(fpm|ns):([\d.]+)', m.group(1))} if m else {}
    r = v.get('fpm') if f in 'EW' else v.get('ns', v.get('fpm'))
    return 32 / r if r else 3


def bare(n, f):
    """the walk of somebody whose skirt, lantern or bag would be taken for a foot, without it: women.unladen(id, facing, k) or people_t.unladen, a
    frame's rgba or None"""
    for mod, use in (('people_t', n in UNLADEN), ('women', n not in UNLADEN)):
        if use:
            try:
                fr = [getattr(__import__(mod), 'unladen')(n, f, k) for k in range(1, 9)]
            except (ImportError, AttributeError, KeyError):   # (KeyError: a man, women.py doesn't know him)
                continue
            if all(a is not None for a in fr):
                return fr
    return None


def people(ids, say=print):
    d, bad = os.path.join(ROOT, 'spr', 'v3', 'people'), 0
    for n in ids or sorted(f[:-4] for f in os.listdir(d) if f.endswith('.png') and not f.endswith('_black.png')):
        for row, f in enumerate('NWSE'):
            fr = cells(os.path.join(d, n + '.png'), row, range(1, 9))
            if not all(a[..., 3].any() for a in fr):
                continue
            m, out = judge(bare(n, f) or fr, f, rate(n, f), band=ROWS.get(n, BAND))
            say('%-8s walk %s %s' % (n, f, 'ok' if not out else 'FAILS: ' + '; '.join(out)))
            bad += bool(out)
    return bad


def paws(frames, facing, px, gy):
    """a beast side on: every paw that stands goes back with the ground, px a frame, until it is lifted (1 px allowed)"""
    al = [f[..., 3] > 0 for f in frames]
    if facing == 'W':
        al = [a[:, ::-1] for a in al]
    g, out = [ground(a, gy) for a in al], []
    for k, g0 in enumerate(g):
        for a, b in g0:
            near = [c - (a - px) for c, d in g[(k + 1) % len(g)] if abs(c - a + px) <= 3 and abs(d - b + px) <= 3]
            if near and min(map(abs, near)) > 1:
                out.append('frame %d to %d: a paw slides %+d px' % (k + 1, (k + 1) % len(g) + 1, near[0]))
    return g, out


def tuck(say=print):
    """rows and ground a frame as src/creatures3.js has them (CRT3_T.tuck)"""
    p, bad = os.path.join(ROOT, 'spr', 'v3', 'creatures', 'tuck.png'), 0
    for clip, f, row, n, px in (('walk', 'E', 7, 8, 2), ('walk', 'W', 8, 8, 2), ('trot', 'E', 11, 6, 6), ('trot', 'W', 12, 6, 6)):
        g, out = paws(cells(p, row, range(n), 48, 40), f, px, 37)
        say('tuck     %s %s %s' % (clip, f, 'ok' if not out else 'FAILS: ' + '; '.join(out)))
        bad += bool(out)
    return bad


def faults():
    """a hop (her walk before its passing pose: the swinging boot of 3 and 7 back at the push-off's place), a slide, a stuck foot
    facing us, a nod: each must be found, and the frames without them pass"""
    fr = her('walk')

    def moved(a, dx=0, dy=0, y0=0):
        b = a.copy()
        b[y0:] = np.roll(np.roll(a[y0:], dx, 1), dy, 0)
        return b
    hop = list(fr['E'])
    for k in (2, 6):                                        # the passing frame gives way to the frame before it, a px on
        hop[k] = moved(hop[k - 1], -3)
    slide = list(fr['E'])
    slide[1] = moved(slide[1], 3, y0=54)
    stuck = [fr['S'][0]] * 8
    nod = list(fr['W'])
    nod[3] = moved(nod[3], 0, -2)
    bad = 0
    for name, f, q, word in (('hop', 'E', hop, 'passing'), ('slide', 'E', slide, 'slides'), ('stuck', 'S', stuck, 'slides'), ('nod', 'W', nod, 'head')):
        px = HER_PX['walk'][f]
        clean, out = judge(fr[f], f, px)[1], judge(q, f, px)[1]
        ok = not clean and any(word in r for r in out)
        print('fault %-6s %s: %s' % (name, f, 'found: ' + next(r for r in out if word in r) if ok else 'MISSED %s %s' % (clean, out)))
        bad += not ok
    return bad


if __name__ == '__main__':
    a = sys.argv[1:] or ['check']
    if a[0] == 'check':
        sys.exit(1 if check_her() else 0)
    if a[0] == 'people':
        sys.exit(1 if people(a[1:]) else 0)
    if a[0] == 'show':
        for r, f in enumerate('NWSE'):
            if f in a[2]:
                m, out = judge(cells(a[1], r, range(1, 9)), f, float(a[3]) if len(a) > 3 else 3)
                print(f, line(m), out)
    if a[0] == 'tuck':
        sys.exit(1 if tuck() else 0)
    if a[0] == 'faults':
        sys.exit(1 if faults() else 0)
