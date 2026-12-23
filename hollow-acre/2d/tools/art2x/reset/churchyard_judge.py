#!/usr/bin/env python3
"""churchyard_judge.py: the critic's folder for the churchyard, round 1 (judge/churchyard_r1, gitignored), with the two pieces of the farmhouse
yard that had one round more.

    python3 churchyard_judge.py <folder of today's screenshots>            builds the folder
    python3 churchyard_judge.py <the same> verify [tmp dir]                builds it again beside it and compares every file it wrote
Every piece has today's whole piece beside it, today_<name>, at 1x and 4x. Study pictures are the coordinator's to add."""
import filecmp, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from PIL import Image, ImageOps
import yard as Q1
import yard_judge as J1
import yard2_judge as J2
import yard4_judge as J4
import yard3_f as W
import yard4_f as X4
import yard5_f as X5
import churchyard_f as F
import churchyard as Q

OUT = os.path.join(HERE, '..', 'judge', 'churchyard_r1')
OBJ = os.path.join(HERE, '..', '..', '..', 'spr', 'lpc', 'obj')
I, zoom, over, beside, cut = Q.I, J1.zoom, J2.over, J2.beside, J2.cut
FRAME = (180, 212, 820, 572)

BRIEF = """THE CHURCHYARD, ROUND 1

What this is
  A 2D farming game with a horror story. This is the first place the player ever stands: Grandpa's funeral, on the hill behind the
  town, in a drizzle. After the scene the player walks here, and comes back by day and at night all through the game.
  One picture pixel is one game pixel; a square of ground is 32; a grown woman stands 46. The game shows it at 2x.
  The woman is finished work, there for scale, and is not being judged.

The files
  frame_rain, frame_night .png           what a player sees on a 1280 x 720 screen
  frame_rain_grey, frame_night_grey      the same in grey
  place_rain, place_day, place_night     the whole place at 2x: the coffin going down, the grave closed, the grave left open
  today_scene, today_play .png           the same place in the game now: the funeral scene, and the play after it
  Pieces, at 1x and 4x. today_<name> is the whole of the same thing in the game now.
    grave          open, the coffin at its mouth on its ropes, boards laid for the bearers
    grave_closed   the same grave after
    coffin, heap
    stones         three kinds, some kept, some let go
    crosses        for those who had no stone
    fence          iron on a stone foot, running across, with the gate standing open
    fence_going    the same fence going away from us
    gate           shut
    wall           the wall along the back
    church, bench, lamp, tree, ground
  And two from the farmhouse yard, two versions of each, one above the other:
    yard_fence     the run going away from us, with the run across for company
    yard_woodpile
  Any other piece in the folder is judged the same way, on its own, without asking where it comes from.

How to judge
  1. Before anything else, look at each picture for two seconds at 1x and write what you think it shows. A wrong guess matters
     more than any flaw of finish.
  2. Score each piece 0-10 as finished pixel art for a game sold today: silhouette, values, clusters, colour, material you can
     name at 1x, light from one side, calm where it should be calm. Use the whole scale. Where a picture holds two versions,
     score BOTH and say which is better, or that you can't tell.
  3. Score the place as one picture in the rain, by day and at night: does the eye go to the grave, does the ground stay under what
     stands on it, does anything repeat that you can see, does the rain feel wet, does the night feel dark and the lamps warm?
  4. For each piece: does it beat today's?
  5. Mark anything BLOCKING if it reads as something else, breaks the picture, or can't be used.
  6. For each piece, the ONE fix that would lift it most, then up to three smaller ones, with where they are.

What the story asks
  A small town that has buried a good many people and looks after some of them. The church is loved and short of money. Something is
  watching from the wall. Say if you can tell, and what told you.
"""


def old(*names, gap=6):
    ims = [Image.open(os.path.join(OBJ, n + '.png')).convert('RGBA') for n in names]
    ims = [m.crop(m.getbbox()) for m in ims]
    t = Image.new('RGBA', (sum(m.width for m in ims) + gap * (len(ims) - 1), max(m.height for m in ims)))
    x = 0
    for m in ims:
        t.alpha_composite(m, (x, t.height - m.height))
        x += m.width + gap
    return t


def line(*cs, gap=8):
    ims = [cut(c) for c in cs]
    t = Image.new('RGBA', (sum(m.width for m in ims) + gap * (len(ims) - 1), max(m.height for m in ims)))
    x = 0
    for m in ims:
        t.alpha_composite(m, (x, t.height - m.height))
        x += m.width + gap
    return t


def run(parts, w, h):
    """pieces end to end: (picture, x, y)"""
    t = Image.new('RGBA', (w, h))
    for (m, x, y) in parts:
        q = Image.new('RGBA', (w, h))
        q.paste(m, (x, y))
        t.alpha_composite(q)
    return t.crop(t.getbbox())


def pieces(shots):
    """name: (new, today's)"""
    P = {}
    box = (Q.GX - 78, Q.GY - 70, Q.GX + 78, Q.GY + 74)
    bare = {}
    for st in ('down', 'filled'):
        g = Q.GROUND(st == 'down')
        Q.flat(g, st)
        Q.grave_top(g, st)
        bare[st] = g.crop(box)
    scene = Image.open(os.path.join(shots, 'cut_funeral0.png')).convert('RGBA')
    play = Image.open(os.path.join(shots, 'funeral_play.png')).convert('RGBA')
    half = lambda m: m.resize((m.width // 2, m.height // 2), 0)
    P['grave'] = (bare['down'], old('g_grave'))
    P['grave_closed'] = (bare['filled'], old('g_grave'))
    P['coffin'] = (cut(F.coffin()), old('in_coffin'))
    P['heap'] = (cut(F.heap()), half(scene.crop((1040, 296, 1232, 416))))
    P['stones'] = (line(F.slab(0), F.slab(1), F.slab(2), F.block(0), F.block(1), F.cross(0), F.cross(1)), old('grave_0', 'grave_1', 'grave_3'))
    P['crosses'] = (line(F.wood(0), F.wood(1)), old('grave_2'))
    B, G = 43, 80
    lv = I(F.leaf_gate(True))
    L, R = 14 + 128 + 14, 14 + 128 + 14 + 84
    A = [(I(F.iron('a')), 2, G - 2 - B), (I(F.iron('b')), 66, G - 2 - B), (I(F.iron('c')), R + 7, G - 2 - B), (I(F.iron('a')), R + 71, G - 2 - B), (I(F.iron('end')), R + 135, G - 2 - B),
         (I(F.pier()), L - 28, 0), (I(F.pier()), R - 14, 0), (lv, L - 5, -3), (ImageOps.mirror(lv), R - 9 - 36, -3)]
    P['fence'] = (run(A, 420, 90), run([(old('rgiron_h'), i * 64, 0) for i in range(4)], 300, 60))
    v = [I(F.iron_away(k)) for k in 'ab']
    P['fence_going'] = (run([(v[(i + 1) % 2], 0, i * 64) for i in range(3)], 24, 300), run([(old('rgiron_v'), 0, i * 32) for i in range(5)], 24, 300))
    lv = I(F.leaf_gate())
    P['gate'] = (run([(lv, 24, -1), (ImageOps.mirror(lv), 53, -1), (I(F.pier()), 0, 0), (I(F.pier()), 84 - 1, 0)], 130, 90), old('rg_gate'))
    P['wall'] = (run([(I(F.wall(k)), i * 64, 0) for i, k in enumerate('acbd')], 270, 50), run([(old(n), i * 64, 0) for i, n in enumerate(('stonewall', 'stonewall', 'stonewall_b', 'stonewall'))], 270, 50))
    P['church'] = (cut(F.church()), old('church'))
    P['bench'] = (cut(F.bench()), old('parkbench'))
    P['lamp'] = (line(F.lamp(), F.lamp(True)), old('lamp'))
    P['tree'] = (cut(F.hilltree(True)), old('deadtree'))
    P['ground'] = (Q.GROUND(False).crop((190, 470, 390, 590)), half(play.crop((400, 470, 640, 604))))
    f4 = J4.corral(W.fence_across(), X4.fence_away(), 80, 12, ('v_a', 'v_c', 'v_b'), 115)
    f5 = J4.corral(W.fence_across(), X5.fence_away(), 80, 12, ('v_a', 'v_c', 'v_b'), 115)
    fo = run([(old('fence_h'), 0, 0), (old('fence_h'), 64, 0)] + [(old('fence_v'), 0, 20 + i * 32) for i in range(4)], 160, 260)
    P['yard_fence'] = (over(f5, f4), fo)
    P['yard_woodpile'] = (over(cut(X5.woodpile()), cut(X4.woodpile())), old('firewood'))
    return P


def build(out, shots):
    os.makedirs(out, exist_ok=True)
    for (sky, st) in (('rain', 'down'), ('day', 'filled'), ('night', 'open')):
        v = Q.view(sky, st)
        zoom(v, 2).save(os.path.join(out, 'place_%s.png' % sky))
        if sky != 'day':
            f = v.crop(FRAME)
            zoom(f, 2).save(os.path.join(out, 'frame_%s.png' % sky))
            zoom(Q1.grey(f), 2).save(os.path.join(out, 'frame_%s_grey.png' % sky))
    for n, (a, b) in pieces(shots).items():
        for (k, im) in ((n, a), ('today_' + n, b)):
            im.save(os.path.join(out, k + '_1x.png'))
            zoom(im, 4).save(os.path.join(out, k + '_4x.png'))
    Image.open(os.path.join(shots, 'cut_funeral0.png')).convert('RGB').save(os.path.join(out, 'today_scene.png'))
    Image.open(os.path.join(shots, 'funeral_play.png')).convert('RGB').save(os.path.join(out, 'today_play.png'))
    open(os.path.join(out, 'brief.txt'), 'w').write(BRIEF)
    return sorted(os.listdir(out))


if __name__ == '__main__':
    shots = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == 'verify':
        import tempfile
        d = tempfile.mkdtemp(dir=sys.argv[3] if len(sys.argv) > 3 else None)
        fs = build(d, shots)
        bad = [f for f in fs if not filecmp.cmp(os.path.join(d, f), os.path.join(OUT, f), shallow=False)]
        print('%d files, %d differ %s' % (len(fs), len(bad), bad))
        sys.exit(1 if bad else 0)
    print('%d files in %s' % (len(build(OUT, shots)), OUT))
