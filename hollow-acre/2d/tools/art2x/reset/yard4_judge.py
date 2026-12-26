#!/usr/bin/env python3
"""yard4_judge.py: the critic's folder for the farmhouse yard, round 4 (judge/yard_r4, gitignored).

    python3 yard4_judge.py            builds the folder
    python3 yard4_judge.py verify     builds it again beside it and compares every file it wrote
Each redrawn piece stands over its round 3 self (new above, old below, the ground cut from the same place in both yards); each
correction beside its lock (lock left, correction right). The yard pictures wear the corrections. The brief says none of this to the
critic. Study pictures are the coordinator's to add."""
import filecmp, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from PIL import Image
import yard as Q1
import yard_f as Y
import yard_judge as J1
import yard2 as Q2
import yard2_judge as J2
import yard3 as Q3
import yard3_f as W
import yard3_judge as J3
import yard4 as Q
import yard4_f as X4

J = os.path.join(HERE, '..', 'judge')
OUT = os.path.join(J, 'yard_r4')
I, zoom, over, beside, cut = Q2.I, J1.zoom, J2.over, J2.beside, J2.cut

BRIEF = """THE FARMHOUSE YARD, ROUND 4

What this is
  The first corner of a new world for a 2D farming game with a horror story: Grandpa's yard, in autumn. Everything drawn after
  it will be judged beside it. One picture pixel is one game pixel; a square of ground is 32; a grown woman stands 46.
  The game shows it at 2x: the yard_*.png files are what a player sees on a 1280 x 720 screen.
  The woman is finished work, there for scale. The turnips in the bed are stand-ins from the game as it is now. Neither is
  being judged.

The files
  yard_day, yard_dusk, yard_night .png   the yard as played
  yard_day_grey, yard_night_grey .png    the same in grey
  today_day, today_night .png            the yard the game has now, same camera
  Pieces, at 1x and 4x.
  One above the other, two versions of the same thing:
    grass          the open field, where it grows thick and where it is thin
    grass_edge     the field where it meets bare ground
    dirt           the bare ground of the yard and the lane
    soil           tilled ground, dry and watered
    fence_away     the run going away from us, with the run across for company
    oak            two trees of one kind in each row
    bush           two of each kind in each row
    woodpile
  Side by side, two versions of the same thing:
    house_day, house_dusk, house_night
    standing       how heavy things meet the ground
    fence_posts    the run across
    well, chopping_block
  Any other piece in the folder is judged the same way, on its own, without asking where it comes from.

How to judge
  1. Before anything else, look at each picture for two seconds at 1x and write what you think it shows. A wrong guess matters
     more than any flaw of finish.
  2. Score each piece 0-10 as finished pixel art for a game sold today: silhouette, values, clusters, colour, material you can
     name at 1x, light from one side, calm where it should be calm. Use the whole scale. Where a picture holds two versions,
     score BOTH and say which is better, or that you can't tell.
  3. Score the yard as one picture by day, at dusk and at night: does the eye go where it should, does the ground stay under
     what stands on it, does anything repeat that you can see, does the night feel dark and the lamp warm?
  4. For each piece: does it beat today's?
  5. Mark anything BLOCKING if it reads as something else, breaks the picture, or can't be used.
  6. For each piece, the ONE fix that would lift it most, then up to three smaller ones, with where they are.

What the story asks
  The house is old, loved and a little wrong. He lit a lamp in the front window every night, and he meant to come back to his
  work. Say if you can tell, and what told you.
"""


_V = {}


def scene(mode, box, new):
    q = Q if new else Q3
    if (mode, new) not in _V:
        _V[mode, new] = q.grade(q.compose(.30 if mode == 'night' else 1.0, False), mode, False)
    return _V[mode, new].convert('RGBA').crop(box)


def corral(F, V, bay, vx, names, foot):
    """a corner of fence, the same length going away in both"""
    f = Image.new('RGBA', (240, 210))
    A = [('h_a', 8, 36), ('h_down', 72, 36), ('h_b', 136, 36), ('end', 200, 36)]
    for (k, x, fy) in A:
        f.alpha_composite(I(F[k]), (x, fy - Y.FFOOT))
    n = 160 // bay
    for q in range(n):
        for i, x in enumerate((13, 205)):
            c = V[names[(q + i) % len(names)]]
            t = Image.new('RGBA', f.size)
            t.paste(I(c), (x - vx, 36 + bay * (q + 1) - foot))
            f.alpha_composite(t)
    return f.crop(f.getbbox())


def pieces():
    a, b = Q.GROUND(), Q3.GROUND()
    P = {}
    for n, box in (('grass', (20, 0, 220, 120)), ('grass_edge', (384, 204, 576, 336)), ('dirt', (260, 212, 452, 320))):
        P[n] = over(a.crop(box), b.crop(box))
    P['soil'] = over(J3.bed(Q.soil2, Q.rim2, a), J3.bed(Q3.soil2, Q3.rim2, b))
    V3 = {k: Q3.Z.short_bay(c, 53) for k, c in W.fence_away().items()}
    P['fence_away'] = over(corral(W.fence_across(), X4.fence_away(), 80, 12, ('v_a', 'v_c', 'v_b'), 115), corral(W.fence_across(), V3, 53, 9, ('v_a', 'v_c', 'v_b'), 99))
    P['oak'] = over(beside(cut(X4.oak(2)), cut(X4.oak(3))), beside(cut(W.oak(2)), cut(W.oak(3))))
    P['bush'] = over(*[beside(*[cut(M.bush(k, s)) for k, s in (('gold', 1), ('gold', 2), ('green', 3), ('green', 4))]) for M in (X4, W)])
    P['woodpile'] = over(cut(X4.woodpile()), cut(W.woodpile()))
    P['house_day'] = beside(I(W.house3()['whole']), I(X4.house4()['whole']))
    box = (Q.HX - 14, 0, Q.HX + Y.HW + 14, Q.HY + Y.HH + 24)
    for m in ('dusk', 'night'):
        P['house_' + m] = beside(scene(m, box, 0), scene(m, box, 1))
    t = []
    for q in (0, 1):                                                                        # the same things on the same ground, with their feet as they were and as they are
        c0 = Q.contact
        if not q:
            Q.contact = lambda: 0 * c0()
        s = Q.shadows(False)
        Q.contact = c0
        g = a.copy()
        g.alpha_composite(Image.fromarray(s))
        for (n, y, c, x, yy) in sorted(Q.rows(), key=lambda r: r[1]):
            if n in ('woodpile', 'log', 'block', 'well'):
                Q.paste(g, I(c), x, yy)
        t.append(g.crop((446, 118, 612, 236)))
    P['standing'] = beside(*t)
    row = []
    for f in (W.fence_across(), X4.fence_across()):
        t = Image.new('RGBA', (212, 40))
        for i, k in enumerate(('h_b', 'h_a', 'h_c', 'end')):
            t.alpha_composite(I(f[k]), (1 + i * 64 - (f[k].w in (80, 14)), 1))
        row.append(t.crop(t.getbbox()))
    P['fence_posts'] = beside(*row)
    P['well'] = beside(cut(W.well3()), cut(X4.well4()))
    P['chopping_block'] = beside(cut(W.block2()), cut(X4.block3()))
    return P


def build(out):
    os.makedirs(out, exist_ok=True)
    P, v = pieces(), Q.views()
    for n, im in v.items():
        zoom(im, 2).save(os.path.join(out, 'yard_%s.png' % n))
    for n in ('day', 'night'):
        zoom(Q1.grey(v[n]), 2).save(os.path.join(out, 'yard_%s_grey.png' % n))
    for n, im in P.items():
        im.save(os.path.join(out, n + '_1x.png'))
        zoom(im, 4).save(os.path.join(out, n + '_4x.png'))
    t = Image.open(os.path.join(J, 'p4_sot_owner', '03_today_farm_day_night.png')).convert('RGB')
    t.crop((12, 80, 1292, 800)).save(os.path.join(out, 'today_day.png'))
    t.crop((12, 1180, 1292, 1900)).save(os.path.join(out, 'today_night.png'))
    open(os.path.join(out, 'brief.txt'), 'w').write(BRIEF)
    return sorted(os.listdir(out))


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'verify':
        import tempfile
        d = tempfile.mkdtemp(dir=sys.argv[2] if len(sys.argv) > 2 else None)
        fs = build(d)
        bad = [f for f in fs if not filecmp.cmp(os.path.join(d, f), os.path.join(OUT, f), shallow=False)]
        print('%d files, %d differ %s' % (len(fs), len(bad), bad))
        sys.exit(1 if bad else 0)
    print('%d files in %s' % (len(build(OUT)), OUT))
