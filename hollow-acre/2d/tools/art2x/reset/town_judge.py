#!/usr/bin/env python3
"""town_judge.py: the critic's folder for the store front and the square, round 1 (judge/square_r1, gitignored).

    python3 town_judge.py <folder of today's screenshots>            builds the folder
    python3 town_judge.py <the same> verify [tmp dir]                builds it again beside it and compares every file it wrote
Every piece has today's whole piece beside it, today_<name>, at 1x and 4x. Study pictures are the coordinator's to add. The screenshots are
today_store_day, today_store_night, today_square_day, today_square_dusk and today_square_night, 1280 x 720."""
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

OUT = os.path.join(HERE, '..', 'judge', 'square_r1')
I, zoom, cut = Q.I, J1.zoom, C1.cut
line, old = C1.line, C1.old

BRIEF = """THE STORE FRONT AND THE SQUARE, ROUND 1

What this is
  A 2D farming game with a horror story. This is the town of Marrow Hollow: Coyle's general store on Main Street, where the player buys
  seed and hears the news, and the square, where the whole town sits down to the Harvest Supper.
  One picture pixel is one game pixel; a square of ground is 32; a grown woman stands 46. The game shows it at 2x.
  The people, the two oaks, the bushes, the street lamps and the park bench are finished or judged elsewhere. They are there for
  scale and are not being judged. The houses each side of the store aren't drawn yet, so there is grass where they will stand.

The files
  frame_store_day, frame_store_night                          what a player sees on a 1280 x 720 screen
  frame_square_day, frame_square_dusk, frame_square_night     the square laid for supper; the supper; the square left empty
  frame_..._grey                                              the same in grey
  today_frame_... .png                                        the same places in the game now, at the same hours, with its menus on
  Pieces, at 1x and 4x. today_<name> is the whole of the same thing in the game now.
    store          the building by day
    store_lit      the same at night, before the dark is laid over it. The game now has one drawing for both
    fountain       it hasn't run in years
    tables         three bare, three laid, three with candles burning, and the bench that goes with them
    lanterns       the string by day and lit
    board          the seating for the supper
    stalls         two
    memorial
    goods          what is set out on the porch
    planter, hydrant
  Any other piece in the folder is judged the same way, on its own, without asking where it comes from.

How to judge
  1. Before anything else, look at each picture for two seconds at 1x and write what you think it shows. A wrong guess matters
     more than any flaw of finish.
  2. Score each piece 0-10 as finished pixel art for a game sold today: silhouette, values, clusters, colour, material you can
     name at 1x, form that turns in the light, light from one side, calm where it should be calm. Use the whole scale.
  3. Score each place as one picture, at each hour: where does the eye go first, does the ground stay under what stands on it, does
     anything repeat that you can see, is the dusk warm, does the night feel dark and its lamps warm?
  4. For each piece and each place: does it beat today's?
  5. Mark anything BLOCKING if it reads as something else, breaks the picture, or can't be used.
  6. For each piece, the ONE fix that would lift it most, then up to three smaller ones, with where they are.

What the story asks
  A town that is kind, and frightened, and doesn't say so. The store is the warm place: its lights are on when the street's are not.
  Somebody lives above it. The supper is the best night of the year, and one place on the board has a ring round it.
  Say if you can tell, and what told you.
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


def pieces():
    """name: (new, today's)"""
    P = {'store': (cut(T.store()), old('store')), 'store_lit': (cut(T.store(True)), old('store')), 'fountain': (cut(T.fountain()), old('fountain'))}
    P['tables'] = (grid([I(T.table(s, v)) for s in ('bare', 'laid', 'lit') for v in range(3)] + [I(T.form())], 3), old('f2_table', 'f2_table2'))
    P['lanterns'] = (grid([I(T.lanterns()), I(T.lanterns(True))], 1), old('f_lanterns'))
    P['board'] = (cut(T.chalkboard()), old('board'))
    P['stalls'] = (line(T.stall(), T.stall('squash')), old('wk_stall'))
    P['memorial'] = (cut(T.memorial()), old('memorial'))
    P['goods'] = (grid([I(c) for c in (T.barrel(0), T.barrel(1), T.crate(), T.crate('potatoes'), T.sacks(), T.pumpkins())], 4), old('barrel', 'crate', 'sacks', 'pumpkin'))
    P['planter'] = (cut(T.planter()), old('planter'))
    P['hydrant'] = (cut(T.hydrant()), old('hydrant'))
    return P


def build(out, shots):
    os.makedirs(out, exist_ok=True)
    for (p, sky) in Q.FRAMES:
        n = '%s_%s' % (p.name, sky)
        f = Q.view(p, sky).crop(Q.frame(p, sky))
        zoom(f, 2).save(os.path.join(out, 'frame_%s.png' % n))
        zoom(Q1.grey(f), 2).save(os.path.join(out, 'frame_%s_grey.png' % n))
        Image.open(os.path.join(shots, 'today_%s.png' % n)).convert('RGB').save(os.path.join(out, 'today_frame_%s.png' % n))
    for n, (a, b) in pieces().items():
        for (k, im) in ((n, a), ('today_' + n, b)):
            im.save(os.path.join(out, k + '_1x.png'))
            zoom(im, 4).save(os.path.join(out, k + '_4x.png'))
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
