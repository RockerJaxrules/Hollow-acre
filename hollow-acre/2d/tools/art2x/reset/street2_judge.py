#!/usr/bin/env python3
"""street2_judge.py: the critic's folder for the garage and the feed shop, round 1 (judge/street2_r1, gitignored).

    python3 street2_judge.py <folder of today's screenshots>           builds the folder
    python3 street2_judge.py <the same> verify [tmp dir]               builds it again beside it and compares every file it wrote
Every building has today's whole building beside it, today_<name>, at 1x and 4x. Study pictures are the coordinator's to add. The screenshots are
today_garage_day, today_garage_night, today_feed_day and today_feed_night, 1280 x 720."""
import filecmp, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from PIL import Image
import yard as Q1
import yard_judge as J1
import churchyard_judge as C1
import town_judge as TJ
import street2_f as S
import street2 as M

OUT = os.path.join(HERE, '..', 'judge', 'street2_r1')
I, zoom, cut, old, grid = M.I, J1.zoom, C1.cut, C1.old, TJ.grid

BRIEF = """A GARAGE AND A FEED SHOP, ROUND 1

What this is
  A 2D farming game with a horror story. These are two places in the town of Marrow Hollow: Hollis Pruitt's garage, where the main road
  comes in, and Ezra Bell's feed shop, the last house on Main Street.
  One picture pixel is one game pixel; a square of ground is 32; a grown woman stands 46. The game shows it at 2x.
  The woman, the oaks, the bushes, the fence, the street lamps, the pumpkins and the barrel of flowers are finished or judged elsewhere.
  They are there for scale and are not being judged.

The files
  frame_garage_day, frame_garage_night        what a player sees on a 1280 x 720 screen
  frame_feed_day, frame_feed_night
  frame_..._grey                              the same in grey
  today_frame_... .png                        the same places in the game now, at the same hours, with its menus on
  Pieces, at 1x and 4x. today_<name> is the whole of the same thing in the game now.
    garage         the garage by day
    garage_lit     the same at night, before the dark is laid over it
    feed           the feed shop by day
    feed_lit       the same at night, before the dark is laid over it
    towtruck       what stands before the garage. Today's game has a police car on blocks there
    small_garage   a petrol pump (its globe dark, then lit), tyres, drums
    small_feed     a hand cart (loaded, then empty), hay (three, then one), a dog's bed and bowl, a trough
  Any other piece in the folder is judged the same way, on its own, without asking where it comes from.

How to judge
  1. Before anything else, look at each picture for two seconds at 1x and write what you think it shows. A wrong guess matters
     more than any flaw of finish.
  2. Score each piece 0-10 as finished pixel art for a game sold today: silhouette, values, clusters, colour, material you can
     name at 1x, form that turns in the light, light from one side, calm where it should be calm. Use the whole scale.
  3. Score each place as one picture, at each hour: where does the eye go first, does the ground stay under what stands on it, does
     anything repeat that you can see, does the night feel dark and its lamps warm?
  4. For each piece and each place: does it beat today's?
  5. Mark anything BLOCKING if it reads as something else, breaks the picture, or can't be used.
  6. For each piece, the ONE fix that would lift it most, then up to three smaller ones, with where they are.

What the story asks
  The mechanic is always under his truck, and he has propped it on whatever would hold it. The man at the feed shop talks to his animals
  before he talks to you, and somebody's dog is waiting at his door. After dark nobody in this town opens to a knock.
  Say what you can tell from the pictures alone, and what told you. What is the truck standing on? At night, is anybody in the garage?
"""


def pieces():
    """name: (new, today's)"""
    a = [S.pump(), S.pump(True), S.tyres(), S.drums()]
    b = [S.feedcart(), S.feedcart(False), S.bales(), S.bales(1), S.dogbed(), S.trough()]
    return {'garage': (cut(S.garage()), old('garage')), 'garage_lit': (cut(S.garage(True)), old('garage_n')), 'feed': (cut(S.feed()), old('shop_feed')), 'feed_lit': (cut(S.feed(True)), old('shop_feed_n')),
            'towtruck': (cut(S.towtruck()), old('police_blocks')), 'small_garage': (grid([I(c) for c in a], 4), old('gas_pump', 'gas_pump_n', 'tyres', 'drum')), 'small_feed': (grid([I(c) for c in b], 6), old('cart', 'hay'))}


def build(out, shots):
    os.makedirs(out, exist_ok=True)
    for (p, sky) in M.FRAMES:
        n = '%s_%s' % (p.name, sky)
        f = M.view(p, sky).crop(p.frame)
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
