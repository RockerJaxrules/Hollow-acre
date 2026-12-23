#!/usr/bin/env python3
"""town_judge.py: the critic's folder for the square's tables and lanterns, round 2 (judge/square_r2, gitignored). Round 1's folder, all eleven
pieces, was built by this file as it stood then.

    python3 town_judge.py <folder of today's screenshots>            builds the folder
    python3 town_judge.py <the same> verify [tmp dir]                builds it again beside it and compares every file it wrote
Every piece has today's whole piece beside it, today_<name>, at 1x and 4x. Study pictures are the coordinator's to add. The screenshots are
today_square_day and today_square_dusk, 1280 x 720. What round 1 looked like is in locked/town_r1,
and the lanterns as they passed are in locked/town_r2. The folder has been judged; the pieces have had their last small fixes since, so a verify will differ."""
import filecmp, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from PIL import Image
import yard as Q1
import yard_judge as J1
import churchyard_judge as C1
import town_f as T
import town as Q

OUT = os.path.join(HERE, '..', 'judge', 'square_r2')
I, zoom, cut = Q.I, J1.zoom, C1.cut
line, old = C1.line, C1.old

BRIEF = """THE SQUARE'S TABLES AND LANTERNS, ROUND 2

What this is
  A 2D farming game with a horror story. This is the square of Marrow Hollow, where the whole town sits down to the Harvest Supper.
  One picture pixel is one game pixel; a square of ground is 32; a grown woman stands 46. The game shows it at 2x.
  Only the tables (with their bench) and the strings of lanterns are being judged. Everything else in the pictures is there for
  scale.

The files
  frame_square_day, frame_square_dusk         what a player sees on a 1280 x 720 screen: laid for supper; the supper
  frame_..._grey                              the same in grey
  today_frame_... .png                        the same place in the game now, at the same hours, with its menus on
  tables_1x, tables_4x                        laid, with candles burning, and bare; the bench. At 1x this round's are above, the last
                                              round's below; at 4x the last round's are in tables_before_4x
  lanterns_1x, lanterns_4x                    by day over lit. This round's on the left, the last round's on the right
  today_<name>                                the whole of the same thing in the game now, at 1x and 4x
  Any other piece in the folder is judged the same way, on its own, without asking where it comes from.

How to judge
  1. Before anything else, look at each picture for two seconds at 1x and write what you think it shows. A wrong guess matters
     more than any flaw of finish.
  2. Score each piece 0-10 as finished pixel art for a game sold today: silhouette, values, clusters, colour, material you can
     name at 1x, form that turns in the light, light from one side, calm where it should be calm. Use the whole scale. Score this
     round's and the last round's apart.
  3. Does each beat today's? Does it beat the last round's?
  4. The tables: does the top lie flat, with its near edge in shade? Can you count the places? Can you see the flames at dusk?
     The lanterns: are they round, are they paper, does their light reach the ground?
  5. Mark anything BLOCKING if it reads as something else, breaks the picture, or can't be used.
  6. For each piece, the ONE fix that would lift it most, then up to three smaller ones, with where they are.

What the story asks
  The supper is the best night of the year, and somebody won't be at it. The board by the fountain has a ring round one place.
  Say if you can find that place at the tables by day, and how long it took you.
"""


def grid(ims, cols, gap=8):
    ims = [m.crop(m.getbbox()) for m in ims]
    R = [ims[i:i + cols] for i in range(0, len(ims), cols)]
    w = max(sum(m.width + gap for m in r) - gap for r in R)
    t = Image.new('RGBA', (w, sum(max(m.height for m in r) + gap for r in R) - gap))
    y = 0
    for r in R:
        h, x = max(m.height for m in r), 0
        for m in r:
            t.alpha_composite(m, (x, y + h - m.height))
            x += m.width + gap
        y += h + gap
    return t


def last(n):
    return Image.open(os.path.join(HERE, 'locked', 'town_r1', n + '.png')).convert('RGBA')


def pieces():
    """name: (what goes at 1x, what goes at 4x, today's)"""
    a = grid([I(T.table('laid', 0, True)), I(T.table('laid', 1)), I(T.table('laid', 2))] + [I(T.table('lit', v)) for v in range(3)] + [I(T.table('bare', v)) for v in range(2)] + [I(T.form())], 3)
    b = grid([I(T.lanterns()), I(T.lanterns(True))], 1)
    two = grid([b, last('lanterns')], 2, 16)
    return {'tables': (grid([a, last('tables')], 1, 24), a, old('f2_table', 'f2_table2')), 'lanterns': (two, two, old('f_lanterns'))}


def build(out, shots):
    os.makedirs(out, exist_ok=True)
    for (p, sky) in ((Q.SQ, 'day'), (Q.SQ, 'dusk')):
        n = '%s_%s' % (p.name, sky)
        f = Q.view(p, sky).crop(Q.frame(p, sky))
        zoom(f, 2).save(os.path.join(out, 'frame_%s.png' % n))
        zoom(Q1.grey(f), 2).save(os.path.join(out, 'frame_%s_grey.png' % n))
        Image.open(os.path.join(shots, 'today_%s.png' % n)).convert('RGB').save(os.path.join(out, 'today_frame_%s.png' % n))
    for n, (one, four, b) in pieces().items():
        one.save(os.path.join(out, n + '_1x.png'))
        zoom(four, 4).save(os.path.join(out, n + '_4x.png'))
        b.save(os.path.join(out, 'today_%s_1x.png' % n))
        zoom(b, 4).save(os.path.join(out, 'today_%s_4x.png' % n))
    zoom(last('tables'), 4).save(os.path.join(out, 'tables_before_4x.png'))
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
