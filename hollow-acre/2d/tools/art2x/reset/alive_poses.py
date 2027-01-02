#!/usr/bin/env python3
"""alive_poses.py: what the player does with his whole body when he uses the world (decisions 212, 223, 224): hand over hand on a ladder, on one knee beside Max
with a hand on him. Built with hands.py's own means: a table of joints, the arms farm_m.py's (ruler.py: never longer or thicker than his own), him and her from
one table, every garment follows. Written as sheets by alive_sheets.py, played by src/alive3.js.

  climb  N     0 left hand and right knee up, 1 both level, 2 right hand and left knee up (3 is 1 again, so the game plays 0 1 2 1)
  pet    E W   0 he bends, 1 down on one knee, 2 the hand on Max's head, 3 his neck, 4 his shoulders, 5 his back, 6 the hand lifted on its way to the head again,
               7 fingers behind his ear, 8 the same a pixel on"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
import core as C
import him_t as HT
import farm_m as FM
import farm_her as FH
import idle as I
import hands as HD

CLIPS = {'pet': 'EW', 'climb': 'N'}
_s = HD._s


def up_leg(rows, side, n, knee=5):
    """a leg seen from behind with its knee up before him: its boot n px higher, the rows over the knee gone"""
    r = [list(q) for q in rows]; w = max(map(len, r)); r = [q + ['.'] * (w - len(q)) for q in r]; h = len(r)
    own = [x for x in range(w) if any(q[x] != '.' for q in r)]; c = (own[0] + own[-1]) / 2; mid = max((x for x in own if abs(x - c) <= 3), key=lambda x: (sum(q[x] in '.o' for q in r[2:]), -abs(x - c)))
    cols = range(0, mid + (side == 'L')) if side == 'L' else range(mid, w)
    for x in cols:
        c = [q[x] for q in r]; c = c[:knee] + c[knee + n:] + ['.'] * n
        for y in range(h):
            r[y][x] = c[y]
    return [''.join(q) for q in r]


def pet(who):
    him = who == 'him'; d_ = 8 if him else 7
    dip = _s('dip', 4, (2, 0), (2, 1, 0), eyes='down') if him else _s('dip', 3, (2, 0), (2, 1, 0), eyes='down')
    kn = lambda far=0, **k: _s('kneel', d_, (3 + far, 1 if far >= 0 else 0), (3 + far, 2 + far, 1 + far // 2), eyes=k.get('eyes', 'down'))
    y = 0 if him else -.8; rest = (33.6, 53.4 + y); q = lambda s, l, r=rest: dict(s=s, l=l, r=r)
    return {'E': [dict(s=dip, l=(34.4, 47.4 + y), r=None), q(kn(), (37.0, 47.6 + y)),
                  q(kn(2), (39.9, 42.4 + y)), q(kn(2), (39.9, 44.8 + y)), q(kn(1), (39.0, 47.4 + y)), q(kn(1), (38.4, 50.0 + y)), q(kn(1), (38.0, 44.8 + y)),
                  q(kn(2), (39.4, 45.6 + y)), q(kn(2, eyes='shut'), (40.2, 45.0 + y))]}


def climb(who):
    him = who == 'him'; hi, lo = (11.6, 31.6) if him else (11.4, 31.4), (11.4, 37.2) if him else (11.2, 37.4); R = lambda p: (48 - p[0], p[1])
    mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); m = mid(hi, lo); up = dict(head=(0, -1))
    return {'N': [dict(s=_s('climbR', **up), l=hi, r=R(lo)), dict(s=_s('climbM', **up), l=m, r=R(m)), dict(s=_s('climbL', **up), l=lo, r=R(hi))]}


def poses(who):
    P = {'pet': pet(who), 'climb': climb(who)}; P['pet']['W'] = [I.turned(q) for q in P['pet']['E']]
    return P


def arm_mask(who, clip, f, k):
    """the pixels of the near arm, sleeve and hand, whatever it wears: what lies over Max"""
    a = HD.frames(who, clip, f)[k][1]
    return set() if not a or clip != 'pet' else set(a[0]) | (set(a[2]) if who == 'him' else set(FH.sleeve(a, 'long')))


for w in ('him', 'her'):
    HD.POSE[w].update(poses(w))
HD.CLIPS.update(CLIPS)
N = C.part(HT.LEGS_T['N']['stand'])
HT.LEGS_T['N'].update(climbL='\n'.join(up_leg(N, 'L', 4)), climbR='\n'.join(up_leg(N, 'R', 4)), climbM='\n'.join(up_leg(up_leg(N, 'L', 2), 'R', 2)))
_low = FH.low


def low(ch, s):
    l = s['legs']
    if not l.startswith('climb'):
        return _low(ch, s)
    g = [''.join(r) for r in ch[46:62]]; g = up_leg(g, l[-1], 4, 6) if l != 'climbM' else up_leg(up_leg(g, 'L', 2, 6), 'R', 2, 6)
    o = ch.copy(); o[46:62] = np.array([list(r) for r in g]); return o


FH.low = low
for _c, _fs in CLIPS.items():
    FH.FM.PLAN[_c] = {f: [dict() for _ in HD.POSE['her'][_c][f]] for f in _fs}
HD.use(HT)


def look(who, c, f, k):
    """a pose in the plain look -> picture"""
    from PIL import Image
    import hands_sheets as HS
    im = Image.new('RGBA', (48, 64))
    if who == 'him':
        L = HS.plain(c, f, k); L = [C.render(L[l], HS.HI.HM.PAL) for l in HS.HI.SHEETS if l in L]
    else:
        q = FH.layers(c, f, k); L = [C.render(q[i], FH.PAL(i)) for i in ('base', 'boots', 'trousers', 'blouse')] + [FH.hair('wavy', c, f, k)]
    for a in L:
        im.alpha_composite(Image.fromarray(a.astype('uint8'), 'RGBA'))
    return im


if __name__ == '__main__':          # alive_poses.py <png> [max's sheet]: every pose, him and her, in their plain look; with Max as the game lays him
    from PIL import Image
    max_ = Image.open(sys.argv[2]).convert('RGBA') if len(sys.argv) > 2 else None
    S = Image.new('RGBA', (9 * 72, 6 * 64), (110, 128, 92, 255)); j = 0
    for who in ('him', 'her'):
        for c, f in (('pet', 'W'), ('pet', 'E'), ('climb', 'N')):
            for k in range(len(HD.POSE[who][c][f])):
                im = look(who, c, f, k); X = k * 72 + (44 if f != 'E' else 26); Y = j * 64 + 60; S.alpha_composite(im, (X - 24, Y - 60))
                if c == 'pet' and max_:
                    r = (21 if k > 3 else 4) if f == 'W' else (22 if k > 3 else 5); d = -22 if f == 'W' else 22; m = max_.crop((k % 2 * 48 + 96 * (k > 3), r * 40, k % 2 * 48 + 48 + 96 * (k > 3), r * 40 + 40)); S.alpha_composite(m, (X + d - 24, Y - 37))
                    o = Image.new('RGBA', (48, 64)); M = arm_mask(who, c, f, k)
                    for x, y in M:
                        if 0 <= x < 48 and 0 <= y < 64:
                            o.putpixel((x, y), im.getpixel((x, y)))
                    S.alpha_composite(o, (X - 24, Y - 60))
            j += 1
    S = S.convert('RGB'); S.resize((S.width * 2, S.height * 2), 0).crop((0, 0, 1000 if S.width * 2 > 1400 else S.width * 2, S.height * 2)).save(sys.argv[1])
