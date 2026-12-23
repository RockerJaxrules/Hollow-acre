#!/usr/bin/env python3
"""yard3_judge.py: the critic's folder for the farmhouse yard, round 3 (judge/yard_r3, gitignored).

    python3 yard3_judge.py            builds the folder
    python3 yard3_judge.py verify     builds it again beside it and compares every file it wrote
Each redrawn piece stands over its round 2 self (new above, round 2 below, the ground cut from the same place in both yards); each
variant beside its lock, and round 2's night beside round 3's (old left, new right). The yard pictures wear the variants. The brief
says none of this to the critic. Study pictures are the coordinator's to add."""
import filecmp, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from PIL import Image
import yard as Q1
import yard_f as Y
import yard_judge as J1
import yard2 as Q2
import yard2_f as Z
import yard2_judge as J2
import yard3 as Q
import yard3_f as W

J = os.path.join(HERE, '..', 'judge')
OUT = os.path.join(J, 'yard_r3')
I, zoom, over, beside, cut = Q.I, J1.zoom, J2.over, J2.beside, J2.cut

BRIEF = """THE FARMHOUSE YARD, ROUND 3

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
    night_edges    how the things out of the lamp's reach show at night
    night_lamp     the lamp's light on the wall and the grass
    house_day, house_night, house_shadow
    fence_posts    the run across
    well, chopping_block, shipping_box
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


def scene(mode, box, new):
    if new:
        im = Q.grade(Q.compose(1.0 if mode == 'day' else .30, False), mode, False)
    else:
        im = Q2.lit(Q2.unlit(sun=1.0 if mode == 'day' else .30, who=False), mode, False)
    return im.convert('RGBA').crop(box)


def bed(soil2, rim2, ground):
    s = ground.crop((416, 0, 640, 160))
    wet = {(i, j) for i in (3, 4, 5) for j in range(4)}
    for j in range(4):
        for i in range(6):
            ed = (j > 0, j < 3, i > 0, i < 5)
            wn = tuple((i + a, j + b) in wet for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0)))
            s.alpha_composite(I(soil2(i, j, *ed, wn if (i, j) in wet else None)), (16 + i * 32, 16 + j * 32))
            s.alpha_composite(I(rim2(i, j, *ed)), (12 + i * 32, 12 + j * 32))
    return s


def corral(F, V, x0, names):
    f = Image.new('RGBA', (232, 138))
    for (k, x, fy) in (('h_a', 8, 36), ('h_down', 72, 36), ('h_b', 136, 36), ('end', 200, 36), (names[0], x0, 100), (names[1], x0 + 192, 100)):
        c = V[k] if k[0] == 'v' else F[k]
        z = 99 if k[0] == 'v' else Y.FFOOT
        f.alpha_composite(I(c), (x, max(0, fy - z)), (0, max(0, z - fy)))
    return f.crop(f.getbbox())


def pieces():
    a, b = Q.GROUND(), Q2.GROUND()
    P = {}
    for n, box in (('grass', (20, 0, 220, 120)), ('grass_edge', (384, 204, 576, 336)), ('dirt', (260, 212, 452, 320))):
        P[n] = over(a.crop(box), b.crop(box))
    P['soil'] = over(bed(Q.soil2, Q.rim2, a), bed(Z.soil2, Q2.rim2, b))
    P['fence_away'] = over(corral(Y.fence(), W.fence_away(), 4, ('v_a', 'v_c')), corral(Y.fence(), Z.fence_away(), 6, ('v_a', 'v_b')))
    P['oak'] = over(beside(cut(W.oak(2)), cut(W.oak(3))), beside(cut(Z.oak(5)), cut(Z.oak(2))))
    P['bush'] = over(beside(*[cut(W.bush(k, s)) for k, s in (('gold', 1), ('gold', 2), ('green', 3), ('green', 4))]),
                     beside(*[cut(Z.bush(k, s)) for k, s in (('gold', 2), ('gold', 5), ('green', 3), ('green', 6))]))
    P['woodpile'] = over(cut(W.woodpile()), cut(Z.woodpile()))
    P['house_day'] = beside(I(Z.house2()['whole']), I(W.house3()['whole']))
    box = (Q.HX - 14, 0, Q.HX + Y.HW + 14, Q.HY + Y.HH + 24)
    P['house_night'] = beside(scene('night', box, 0), scene('night', box, 1))
    box = (450, 60, 640, 240)
    P['night_edges'] = beside(scene('night', box, 0), scene('night', box, 1))
    box = (320, 70, 520, 330)
    P['night_lamp'] = beside(scene('night', box, 0), scene('night', box, 1))
    g = a.crop((Q.HX - 20, 60, 470, 260))                                                                  # the same house and ground, its shadow the lock's and the variant
    q = []
    for sh in (Z.gable_shadow(), W.house_shadow3()):
        t = g.copy()
        for k in (Image.fromarray(sh), I(Z.house2()['whole'])):
            t.alpha_composite(k.crop((0, 60 - Q.HY, min(k.width, t.width - 20), k.height)), (20, 0))
        q.append(t)
    P['house_shadow'] = beside(*q)
    F = W.fence_across()
    row = []
    for f in (Y.fence(), F):
        t = Image.new('RGBA', (208, 38))
        for i, k in enumerate(('h_b', 'h_a', 'h_c')):
            t.alpha_composite(I(f[k]), (i * 64, 0))
        t.alpha_composite(I(f['end']), (192, 0))
        row.append(t.crop(t.getbbox()))
    P['fence_posts'] = beside(*row)
    P['well'] = beside(cut(Z.well2()), cut(W.well3()))
    P['chopping_block'] = beside(cut(Z.block()), cut(W.block2()))
    P['shipping_box'] = beside(cut(Z.box()), cut(W.box2()))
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
