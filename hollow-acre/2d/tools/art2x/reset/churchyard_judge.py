#!/usr/bin/env python3
"""churchyard_judge.py: the critic's folder for the churchyard, round 2 (judge/churchyard_r2, gitignored): only what was drawn again, and the frames.

    python3 churchyard_judge.py <folder of today's screenshots>            builds the folder
    python3 churchyard_judge.py <the same> verify [tmp dir]                builds it again beside it and compares every file it wrote
JUDGED: the folder stays as the critics had it. churchyard_f.py has had its four fixes since, so this no longer builds the same pictures.
Round 1's pictures are kept in locked/churchyard_r1. Every piece has today's whole piece beside it, today_<name>, at 1x and 4x. Study pictures are the
coordinator's to add."""
import filecmp, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from PIL import Image, ImageOps
import yard as Q1
import yard_judge as J1
import yard2_judge as J2
import churchyard_f as F
import churchyard as Q

OUT = os.path.join(HERE, '..', 'judge', 'churchyard_r2')
R1 = os.path.join(HERE, 'locked', 'churchyard_r1')
OBJ = os.path.join(HERE, '..', '..', '..', 'spr', 'lpc', 'obj')
I, zoom, over, beside, cut = Q.I, J1.zoom, J2.over, J2.beside, J2.cut
FRAME = (186, 212, 826, 572)

BRIEF = """THE CHURCHYARD, ROUND 2

What this is
  A 2D farming game with a horror story. This is the first place the player ever stands: Grandpa's funeral, on the hill behind the
  town, in a drizzle. After the scene the player walks here, and comes back by day and at night all through the game.
  One picture pixel is one game pixel; a square of ground is 32; a grown woman stands 46. The game shows it at 2x.
  The woman and the four men are finished work, there for scale and to hold the ropes, and are not being judged.

The files
  frame_rain, frame_day, frame_night .png     what a player sees on a 1280 x 720 screen: the coffin going down, the grave closed, the grave left open
  frame_rain_grey, frame_night_grey           the same in grey
  today_scene, today_play .png                the same place in the game now: the funeral scene, and the play after it
  Pieces, at 1x and 4x. today_<name> is the whole of the same thing in the game now. Where a picture holds two versions they are
  one above the other, or side by side.
    fence_going    the iron fence going away from us
    grave_closed   the grave after
    bench
    grave          open, the coffin on its ropes, the bearers holding them
    crows          what sits on the back wall
    puddles        the path in the rain
    gate           shut. The churchyard has no gate in the game now, only a gap in the iron fence with a lamp each side: that is
                   today_gate, whole
    heap, wall, church, lamp, tree
    stones         the two broad stones, two versions
    coffin         two versions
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
  watching from the wall. Say if you can tell, and what told you. The wall has a smooth blank stone in every length: a small number
  will be cut in each.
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


def r1(n):
    return Image.open(os.path.join(R1, n + '.png')).convert('RGBA')


def pieces(shots):
    """name: (new, over its round 1 self where it had one; today's)"""
    P = {}
    box = (Q.GX - 82, Q.GY - 78, Q.GX + 82, Q.GY + 66)
    g = Q.GROUND(True)
    Q.flat(g, 'down')
    Q.grave_top(g, 'down', True)
    for (n, y, c, x, yy) in sorted(Q.bearers(), key=lambda r: r[1]):
        Q.paste(g, I(c), x, yy)
    Q.paste(g, I(F.straps(.3)), Q.GX - 78, Q.GY - 76)
    down = g.crop(box)
    g = Q.GROUND(False)
    Q.flat(g, 'filled')
    fill = g.crop((Q.GX - 78, Q.GY - 70, Q.GX + 78, Q.GY + 74))
    scene = Image.open(os.path.join(shots, 'cut_funeral0.png')).convert('RGBA')
    play = Image.open(os.path.join(shots, 'funeral_play.png')).convert('RGBA')
    half = lambda m: m.resize((m.width // 2, m.height // 2), 0)
    a, b = F.iron_away('a'), F.iron_away('b')
    P['fence_going'] = (beside(run([(I((a, b)[i % 2]), 0, i * 96) for i in range(3)], 24, 350), r1('fence_going')), run([(old('rgiron_v'), 0, i * 32) for i in range(5)], 24, 300))
    P['grave_closed'] = (over(fill, r1('grave_closed')), old('g_grave'))
    P['bench'] = (over(cut(F.bench()), r1('bench')), old('parkbench'))
    P['grave'] = (over(down, r1('grave')), half(scene.crop((440, 200, 840, 560))))
    P['crows'] = (line(*[F.crow(p, f)[0] for (p, f) in (('side', 0), ('half', 0), ('us', 0), ('hunch', 0), ('mantle', 0), ('half', 1), ('back', 0))], gap=10), half(scene.crop((720, 180, 1280, 300))))
    P['puddles'] = (Q.GROUND(True).crop((150, 460, 350, 560)), half(play.crop((400, 470, 640, 604))))
    lv = I(F.leaf_gate())
    G = run([(I(F.arch_sign()), 0, 0), (lv, 24, 31), (ImageOps.mirror(lv), 53, 31), (I(F.pier()), 0, 32), (I(F.pier()), 83, 32)], 130, 120)
    ir, lp = old('rgiron_h'), old('lamp')
    H = max(ir.height, lp.height) + 2
    P['gate'] = (over(G, r1('gate')), run([(ir, 0, H - 26 - ir.height + 24), (ir, 128, H - 26 - ir.height + 24), (lp, 70 - lp.width // 2 - 32, H - lp.height), (lp, 122, H - lp.height)], 200, H + 4))
    P['heap'] = (over(cut(F.heap()), r1('heap')), half(scene.crop((1040, 296, 1232, 416))))
    P['wall'] = (over(run([(I(F.wall(k)), i * 64, 0) for i, k in enumerate('acbd')], 270, 50), r1('wall')), run([(old(n), i * 64, 0) for i, n in enumerate(('stonewall', 'stonewall', 'stonewall_b', 'stonewall'))], 270, 50))
    P['church'] = (cut(F.church()), old('church'))
    P['lamp'] = (over(line(F.lamp(), F.lamp(True)), r1('lamp')), old('lamp'))
    P['tree'] = (beside(cut(F.hilltree(True)), r1('tree')), old('deadtree'))
    P['stones'] = (over(line(F.block(0), F.block(1)), line(F.block(0, 'tree'), F.block(1, 'urn'))), old('grave_0', 'grave_1', 'grave_3'))
    P['coffin'] = (beside(cut(F.coffin()), cut(F.coffin(1))), old('in_coffin'))
    return P


def build(out, shots):
    os.makedirs(out, exist_ok=True)
    for (sky, st) in (('rain', 'down'), ('day', 'filled'), ('night', 'open')):
        v = Q.view(sky, st)
        f = v.crop(FRAME)
        zoom(f, 2).save(os.path.join(out, 'frame_%s.png' % sky))
        if sky != 'day':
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
