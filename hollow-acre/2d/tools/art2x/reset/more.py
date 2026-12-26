#!/usr/bin/env python3
"""more.py: more_f.py's pieces stood where they stand: Agnes's door open by day and at dusk, the empty chair at the Supper, the square on the days it's put back.
The ground, the shade and the light are street.py's and town.py's.

  python3 more.py show <dir> | check | export <dir>
"""
import os, sys, json, contextlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
import yard2_f as Z
import town_f as T
import town as Q
import street_f as S
import street as M1
import more_f as U
from touch import touch

I, put = Q.I, Q.put
AG, SQ = M1.AG, Q.SQ
HEAD_AT = (143.72, 45.26)                                                                                # pushed in close: its seat is under the end of the table
SET = {'chair': False}
_rows = Q.rows


def rows(p, sky='day', who=True):
    A = _rows(p, sky, who)
    if p is SQ and SET['chair']:
        put(A, 'chair', Q.piece('headchair', U.chair), *p.at(*HEAD_AT), U.CHX, U.CHF)
    return A


Q.rows = rows


@contextlib.contextmanager
def swapped(pieces, emit=None, chair=False):
    """these pieces in place of the finished ones, for one picture"""
    was, em = dict(Q._C), dict(Q.EMIT)
    Q._C.update(pieces)
    Q.EMIT.update(emit or {})
    SET['chair'] = chair
    try:
        yield
    finally:
        Q._C.clear()
        Q._C.update(was)
        Q.EMIT.clear()
        Q.EMIT.update(em)
        SET['chair'] = False


def put_back(stage):
    """the square's own names for its tables, with the oilcloth on: which cloth goes where, and the place that isn't laid"""
    return {'table_laid0': U.oilcloth(stage, 0), 'table_laid1': U.oilcloth(stage, 1), 'table_laid2': U.oilcloth(stage, 2), 'table_laid22': U.oilcloth(stage, 2), 'table_laid02g': U.oilcloth(stage, 0, True),
            'table_laid12': U.oilcloth(stage, 1)}


FRAMES = {'agnes_day': (AG, 'day', lambda: {'agnes': U.agnes_open('day')}, None, False), 'agnes_dusk': (AG, 'night', lambda: {'agnes_lit': U.agnes_open('dusk', True)}, lambda: {'agnes': U.burns_open()}, False),
          'supper_day': (SQ, 'day', lambda: {'table_laid22': U.headed('laid')}, None, True), 'supper_dusk': (SQ, 'dusk', lambda: {'table_lit22': U.headed('lit')}, None, True),
          'back_1': (SQ, 'day', lambda: put_back(1), None, False), 'back_3': (SQ, 'day', lambda: put_back(3), None, False)}


def view(n):
    p, sky, pc, em, ch = FRAMES[n]
    with swapped(pc(), em() if em else None, ch):
        return Q.grade(p, Q.compose(p, sky, True), sky, True)


def pieces():
    """name: (piece, foot, note)"""
    a, t = (S.ADX, S.AFT), (64, 70)
    P = {'agnes_open': (U.agnes_open('day'), a, 'by day: the hall, and the room at its end open too: a bed made, a school coat on a low hook, a lamp on the sill (ch. 3, ch. 4)'),
         'agnes_open_dusk': (U.agnes_open('dusk'), a, 'the day house, the hall gone dark and a shut door at its end with light under it: before the lamps are lit (ch. 2). Not once ruthdoor is set'),
         'agnes_open_lit': (U.agnes_open('dusk', True), a, 'the same on the lit house'), 'agnes_open_out': (U.agnes_open('dusk', False, False), a, 'the same with the porch lamp out'),
         'agnes_open_fire': (U.underdoor_fire(), a, 'only the light under the shut door: draw it again after the dark is laid over the house. Not over agnes_open'),
         'headchair': (U.chair(), (U.CHX, U.CHF), 'the empty chair at the head: 24 px wide. It goes before the table is drawn: its seat is under the end of it'),
         'table_laid_head': (U.headed('laid'), t, 'table_laid_c2 with the head laid: a full plate, a glass of cider, a loaf under a cloth'), 'table_lit_head': (U.headed('lit'), t, 'table_lit_c2, the same'),
         'table_lit_head_after': (U.headed('lit', True), t, 'after Ida has carried the plate and the loaf away: the glass is still there'), 'table_laid_head_after': (U.headed('laid', True), t, 'the same, candles out')}
    for s_ in range(4):
        for v in range(3):
            P['table_oil%d_%s' % (s_, 'abc'[v])] = (U.oilcloth(s_, v), t, ('under oilcloth, nothing laid', 'plates, on their faces', 'and glasses', 'and knives')[s_])
        if s_:
            P['table_oil%d_ringed' % s_] = (U.oilcloth(s_, 0, True), t, 'the one with a place not laid: the second seat on its near side, as ever')
    return P


BOX = {'headchair': [-9, -11, 9, 0]}


def check():
    ok, n = True, 0

    def t(c, s):
        nonlocal ok, n
        n += 1
        ok &= bool(c)
        print(('ok    ' if c else 'FAIL  ') + s)
    P = pieces()
    g = lambda c: c.a[..., :3].astype(float) @ np.array([.299, .587, .114])
    q = {k: len(np.unique(c.a[c.m][:, :3], axis=0)) for k, (c, f, s) in P.items() if not k.startswith('agnes')}
    q.update({'the doorway by ' + k: len(np.unique(U.doorway(k).a[U.doorway(k).m][:, :3], axis=0)) for k in ('day', 'dusk')})
    big = {k: v for k, v in q.items() if v > 52}
    t(not big, 'few colours: %s' % (big or max(q.values())))
    w = np.zeros((S.AH, S.AW), bool)
    w[U.DOY:U.DOY + U.DOH, U.DOX:U.DOX + U.DOW] = True
    bad = [k for k, h in (('agnes_open', S.agnes()), ('agnes_open_dusk', S.agnes()), ('agnes_open_lit', S.agnes(True)), ('agnes_open_out', S.agnes(False, False))) if ((P[k][0].a != h.a).any(-1) & ~w).any()]
    t(not bad, 'of her house only the doorway has changed: %s' % (bad or 'four of four'))
    d, k = g(P['agnes_open'][0])[w].reshape(U.DOH, U.DOW), g(P['agnes_open_dusk'][0])[w].reshape(U.DOH, U.DOW)
    v = d[8:35, 10:20].mean(), d[3:36, 21:26].mean(), k[8:34, 10:18].mean(), k[36, 10:20].mean(), k[45:49, 10:20].mean()
    t(v[0] > 1.8 * v[1] and v[3] > 4 * v[2] and v[3] > 4 * v[4], 'by day the room %.0f, the hall %.0f; at dusk the shut door %.0f, the light under it %.0f, the boards by the step %.0f' % v)
    c = P['headchair'][0]
    xs = np.nonzero(c.m.any(0))[0]
    t(np.ptp(xs) + 1 <= 30 and not c.m[U.CHF + 2:].any(), 'the chair is %d px wide, and stands on its foot' % (np.ptp(xs) + 1))
    x, y = SQ.at(*HEAD_AT)
    X, Y_ = SQ.at(145.5, 45.6)
    into = x - U.CHX + 26 - (X - 54)
    t(4 <= into <= 14 and Y_ - 34 < y - 5 < Y_, 'its seat goes %d px under the end of the table, between its two long sides' % into)
    for st in ('laid', 'lit'):
        a, b, z = P['table_%s_head' % st][0], P['table_%s_head_after' % st][0], T.table(st, 2, False, True)
        df, gone = np.nonzero((a.a != z.a).any(-1)), np.nonzero((a.a != b.a).any(-1))
        t(df[1].max() < 62 and df[0].min() >= 28 and df[0].max() < 41 and not (a.a != b.a).any(-1)[33:40, 27:32].any() and gone[1].min() < 26 and gone[1].max() > 45,
          'the head, %s: it changes nothing past the middle of the table or on another plate, and when Ida has been the glass is all that is left' % st)
    base = {v: U.oilcloth(0, v).m for v in range(3)}
    t(all((U.oilcloth(s_, v).m == base[v]).all() for v in range(3) for s_ in (1, 2, 3)), 'every stage has the same outline: they can be swapped')
    L = [U.oilcloth(s_, 0) for s_ in range(4)]
    n_ = [int((L[i + 1].a != L[i].a).any(-1).sum()) for i in range(3)]
    e = [(U.oilcloth(s_, 0, True).a != L[s_].a).any(-1) for s_ in (1, 2, 3)]
    o = [(U.oilcloth(s_, 0, True).a == L[0].a).all(-1)[37:49, 42:64].all() for s_ in (1, 2, 3)]
    t(min(n_) > 120 and all(o) and all(np.nonzero(k_)[1].min() > 40 and np.nonzero(k_)[1].max() < 68 for k_ in e), 'each day lays more (%d, %d, %d px), and one place is bare every day' % tuple(n_))
    lum = [g(U.oilcloth(3, v))[20:27, 24:29].mean() / g(U.oilcloth(0, v))[20:27, 24:29].mean() for v in range(3)]
    t(min(lum) > 2, 'the plates stand out from every cloth: %.1f, %.1f and %.1f times as light' % tuple(lum))
    print('%d ok, %d failed' % (n, 0) if ok else 'FAILED')
    return ok


def export(out):
    os.makedirs(out, exist_ok=True)
    P_ = pieces()
    J = {'about': "what the story still needed from places that were finished: Agnes's front door open, the empty chair at the head of the Supper, the tables when the Supper is put back. 1 px = 1 game px, 32 px a pace. foot = the point that stands at (x, z). "
                  'agnes_open* have the canvas and foot of agnes; table_* those of table_bare_*.', 'pieces': {}}
    for n, (c, ft, note) in P_.items():
        I(c).save(os.path.join(out, n + '.png'))
        m = n != 'agnes_open_fire'
        if m:
            Image.fromarray(Z.moon(c, 1.0)).save(os.path.join(out, n + '_moon.png'))
        J['pieces'][n] = {'src': n + '.png', **({'moon': n + '_moon.png'} if m else {}), 'w': c.w, 'h': c.h, 'foot': list(ft), **({} if n.startswith('agnes') else {'touch': touch(c, ft)}), 'state': 'new', 'note': note, **({'box': BOX[n]} if n in BOX else {})}
    J['place'] = {'headchair': list(HEAD_AT), 'the head table': [145.5, 45.61], 'oilcloth': 'a, b, c on the near three as table_laid_*; b, c2, ringed: the letters and the ringed one go where table_laid_* go'}
    json.dump(J, open(os.path.join(out, 'more.json'), 'w'), indent=1)
    print('%d pieces, %d files' % (len(P_), len(os.listdir(out))))


def show(out, only=()):
    os.makedirs(out, exist_ok=True)
    for n in only or FRAMES:
        view(n).crop(FRAMES[n][0].frame).save(os.path.join(out, n + '.png'))


if __name__ == '__main__':
    if sys.argv[1] == 'show':
        show(sys.argv[2], sys.argv[3:])
    elif sys.argv[1] == 'check':
        sys.exit(0 if check() else 1)
    else:
        export(sys.argv[2])
