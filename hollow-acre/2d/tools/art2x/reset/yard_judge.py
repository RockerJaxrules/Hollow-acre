#!/usr/bin/env python3
"""yard_judge.py: the critic's folder for the farmhouse yard, round 1 (judge/yard_r1, gitignored).

    python3 yard_judge.py            builds the folder
    python3 yard_judge.py verify     builds it again beside it and compares every file it wrote
The folder holds the yard by day, at dusk and at night at the game's camera, each piece alone at 1x and 4x, today's yard at the
same camera (cut from the capture of the running game in judge/p4_sot_owner) and a brief. Study pictures are the
coordinator's to add; none is read or written here."""
import filecmp, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
import yard as Q
import yard_f as Y

J = os.path.join(HERE, '..', 'judge')
OUT = os.path.join(J, 'yard_r1')

BRIEF = """THE FARMHOUSE YARD, ROUND 1

What this is
  The first corner of a new world for a 2D farming game with a horror story: Grandpa's yard, in autumn. Everything drawn after
  it will be judged beside it. One picture pixel is one game pixel; a square of ground is 32; a grown woman stands 46.
  The game shows it at 2x: the yard_*.png files are what a player sees on a 1280 x 720 screen.
  The woman is finished work, there for scale. She is not being judged.

The files
  yard_day, yard_dusk, yard_night .png   the yard as played
  yard_day_grey, yard_night_grey .png    the same in grey
  today_day, today_night .png            the yard the game has now, same camera
  Each piece alone, at 1x and 4x:
    grass          the field, with the clumps that are scattered over it
    grass_edge     the field where it meets bare ground
    dirt           the bare ground of the yard and the lane
    soil           tilled ground, dry and watered
    house_day, house_night
    fence          the run across, one rail down, and the run going away
    well
  Any other piece in the folder is judged the same way, on its own, without asking where it comes from.

How to judge
  1. Before anything else, look at each picture for two seconds at 1x and write what you think it shows. A wrong guess matters
     more than any flaw of finish.
  2. Score each piece 0-10 as finished pixel art for a game sold today: silhouette, values, clusters, colour, material you can
     name at 1x, light from one side, calm where it should be calm. Use the whole scale.
  3. Score the yard as one picture by day and at night: does the eye go where it should, does the ground stay under what
     stands on it, does the night feel dark and the lamp warm?
  4. For each piece: does it beat today's?
  5. Mark anything BLOCKING if it reads as something else, breaks the picture, or can't be used.
  6. For each piece, the ONE fix that would lift it most, then up to three smaller ones, with where they are.

What the story asks
  The house is old, loved and a little wrong. He lit a lamp in the front window every night. Say if you can tell.
"""


def zoom(im, k):
    return im.resize((im.width * k, im.height * k), 0)


def pieces():
    P = {}
    I = lambda c: Image.fromarray(c.a)
    g = Image.fromarray(np.tile(Y.grass(), (1, 2, 1))[:160, :256]).convert('RGBA')
    for (w, h, s, t, x, y) in ((72, 28, 8, 0, 24, 30), (30, 14, 9, 0, 92, 24), (52, 20, 21, 1, 150, 104), (58, 24, 14, 0, 172, 20), (34, 16, 17, 0, 60, 112)):
        g.alpha_composite(I(Y.clump(w, h, s, (3, 3), False) if t else Y.clump(w, h, s)), (x, y))
    g.alpha_composite(I(Y.tussock(0)), (112, 84))
    g.alpha_composite(I(Y.tussock(1)), (124, 87))
    P['grass'] = g
    rows = ('0000000', '0011100', '0111110', '0111110', '0110010', '0000000')                        # which corners are bare ground
    e = Image.fromarray(np.tile(Y.dirt(), (1, 2, 1))[:160, :192]).convert('RGBA')
    for y in range(5):
        for x in range(6):
            q = [int(rows[y + b][x + a]) for b in (0, 1) for a in (0, 1)]
            e.alpha_composite(I(Y.edge_tile(*q, var=(x + y) % 2)), (x * 32, y * 32))
    P['grass_edge'] = e
    P['dirt'] = Image.fromarray(np.tile(Y.dirt(), (1, 2, 1))[:160, :256]).convert('RGBA')
    s = Image.fromarray(np.tile(Y.grass(), (1, 2, 1))[:160, :224]).convert('RGBA')
    wet = {(3, 0), (4, 0), (3, 1), (4, 1), (5, 1), (4, 2), (5, 2), (3, 2), (5, 0), (5, 3), (4, 3), (3, 3)}
    for j in range(4):
        for i in range(6):
            ed = (j > 0, j < 3, i > 0, i < 5)
            wn = tuple((i + a, j + b) in wet for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0)))
            s.alpha_composite(I(Y.soil(i, j, *ed, wn if (i, j) in wet else None)), (16 + i * 32, 16 + j * 32))
            s.alpha_composite(I(Y.soil_rim(i, j, *ed)), (12 + i * 32, 12 + j * 32))
    P['soil'] = s
    P['house_day'] = I(Y.house()['whole'])
    v = Q.views()
    n = Q.lit(Q.unlit(sun=.35, who=False), 'night').convert('RGBA')
    P['house_night'] = n.crop((Q.HX - 14, 0, Q.HX + Y.HW + 14, Q.HY + Y.HH + 44))
    F = Y.fence()
    f = Image.new('RGBA', (232, 138))
    for (k, x, fy) in (('h_a', 8, 36), ('h_down', 72, 36), ('h_b', 136, 36), ('end', 200, 36), ('v_a', 5, 100), ('v_b', 197, 100)):
        c = F[k]
        f.alpha_composite(I(c), (x, max(0, fy - (99 if k[0] == 'v' else Y.FFOOT))), (0, max(0, (99 if k[0] == 'v' else Y.FFOOT) - fy)))
    P['fence'] = f.crop(f.getbbox())
    w = I(Y.well())
    P['well'] = w.crop(w.getbbox())
    return P, v


def build(out):
    os.makedirs(out, exist_ok=True)
    P, v = pieces()
    for n, im in v.items():
        zoom(im, 2).save(os.path.join(out, 'yard_%s.png' % n))
    for n in ('day', 'night'):
        zoom(Q.grey(v[n]), 2).save(os.path.join(out, 'yard_%s_grey.png' % n))
    for n, im in P.items():
        im.save(os.path.join(out, n + '_1x.png'))
        zoom(im, 4).save(os.path.join(out, n + '_4x.png'))
    t = Image.open(os.path.join(J, 'p4_sot_owner', '03_today_farm_day_night.png')).convert('RGB')      # the game's own frames, 1280 wide from (12, 80) and (12, 1180)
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
