#!/usr/bin/env python3
"""yard2_judge.py: the critic's folder for the farmhouse yard, round 2 (judge/yard_r2, gitignored).

    python3 yard2_judge.py            builds the folder
    python3 yard2_judge.py verify     builds it again beside it and compares every file it wrote
The yard as played by day, at dusk and at night; each redrawn piece over its round 1 self (new above, round 1 below); each polish
variant beside its lock (lock left, variant right); the new pieces alone; today's yard. The yard pictures wear the variants. The
brief says none of this to the critic: it asks for a score each and which is better. Study pictures are the coordinator's to add."""
import filecmp, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from PIL import Image
import yard as Q1
import yard_f as Y
import yard_judge as J1
import yard2 as Q
import yard2_f as Z

J = os.path.join(HERE, '..', 'judge')
OUT = os.path.join(J, 'yard_r2')
I, zoom = Q.I, J1.zoom

BRIEF = """THE FARMHOUSE YARD, ROUND 2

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
    grass          the open field
    grass_edge     the field where it meets bare ground
    dirt           the bare ground of the yard and the lane
    soil           tilled ground, dry and watered
    fence          the run going away from us, with the run across for company
  Side by side, two versions of the same thing:
    house_day, house_night
    house_shadow   the house's shadow on the ground
    night_edges    how the things out of the lamp's reach show at night
    well
  Alone:
    oak            three trees of one kind
    bush           two of each kind
    woodpile, chopping_block, shipping_box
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
  work. Say if you can tell.
"""


def over(a, b, gap=8):
    im = Image.new('RGBA', (max(a.width, b.width), a.height + gap + b.height))
    im.paste(a, (0, 0))
    im.paste(b, (0, a.height + gap))
    return im


def beside(*c, gap=12, foot=True):
    h = max(q.height for q in c)
    im = Image.new('RGBA', (sum(q.width for q in c) + gap * (len(c) - 1), h))
    x = 0
    for q in c:
        im.paste(q, (x, h - q.height if foot else 0))
        x += q.width + gap
    return im


def scene(mode, box, **pol):
    old = dict(Q.POLISH)
    Q.POLISH.update(pol)
    try:
        return Q.lit(Q.unlit(sun=1.0 if mode == 'day' else .30, who=False), mode, False).convert('RGBA').crop(box)
    finally:
        Q.POLISH.update(old)


def cut(c):
    c = I(c)
    return c.crop(c.getbbox())


def pieces():
    P1, _ = J1.pieces()
    g = Q.GROUND()
    P = {}
    P['grass'] = over(g.crop((20, 0, 220, 120)), P1['grass'].crop((0, 0, 200, 120)))
    P['grass_edge'] = over(g.crop((384, 204, 576, 336)), P1['grass_edge'].crop((0, 0, 192, 132)))
    P['dirt'] = over(g.crop((260, 212, 452, 320)), P1['dirt'].crop((0, 0, 192, 108)))
    s = g.crop((416, 0, 640, 160))
    wet = {(i, j) for i in (3, 4, 5) for j in range(4)}
    for j in range(4):
        for i in range(6):
            ed = (j > 0, j < 3, i > 0, i < 5)
            wn = tuple((i + a, j + b) in wet for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0)))
            s.alpha_composite(I(Z.soil2(i, j, *ed, wn if (i, j) in wet else None)), (16 + i * 32, 16 + j * 32))
            s.alpha_composite(I(Q.rim2(i, j, *ed)), (12 + i * 32, 12 + j * 32))
    P['soil'] = over(s, P1['soil'])
    F, V = Y.fence(), Z.fence_away()
    f = Image.new('RGBA', (232, 138))
    for (k, x, fy) in (('h_a', 8, 36), ('h_down', 72, 36), ('h_b', 136, 36), ('end', 200, 36), ('v_a', 6, 100), ('v_b', 198, 100)):
        c = V[k] if k[0] == 'v' else F[k]
        z = 99 if k[0] == 'v' else Y.FFOOT
        f.alpha_composite(I(c), (x, max(0, fy - z)), (0, max(0, z - fy)))
    P['fence'] = over(f.crop(f.getbbox()), P1['fence'])
    P['house_day'] = beside(I(Y.house()['whole']), I(Z.house2()['whole']))
    lock = dict(house=False, well=False, shadow=False, moon=False)
    b = (Q.HX - 14, 0, Q.HX + Y.HW + 14, Q.HY + Y.HH + 24)
    P['house_night'] = beside(scene('night', b, **lock), scene('night', b, **{**lock, 'house': True, 'moon': True}))
    b = (Q.HX - 20, 60, 470, 260)
    P['house_shadow'] = beside(scene('day', b, **lock), scene('day', b, **{**lock, 'shadow': True}))
    b = (400, 0, 640, 240)
    P['night_edges'] = beside(scene('night', b, **lock), scene('night', b, **{**lock, 'moon': True}))
    P['well'] = beside(cut(Y.well()), cut(Z.well2()))
    P['oak'] = beside(*[cut(Z.oak(s)) for s in (5, 2, 7)])
    P['bush'] = beside(cut(Z.bush('gold', 2)), cut(Z.bush('gold', 5)), cut(Z.bush('green', 3)), cut(Z.bush('green', 6)))
    P['woodpile'], P['chopping_block'], P['shipping_box'] = cut(Z.woodpile()), cut(Z.block()), cut(Z.box())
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
