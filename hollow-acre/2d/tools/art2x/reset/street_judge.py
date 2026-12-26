#!/usr/bin/env python3
"""street_judge.py: the critic's folder for the houses either side of Coyle's, round 1 (judge/street_r1, gitignored).

    python3 street_judge.py <folder of today's screenshots>            builds the folder
    python3 street_judge.py <the same> verify [tmp dir]                builds it again beside it and compares every file it wrote
Every building has today's whole building beside it, today_<name>, at 1x and 4x. Study pictures are the coordinator's to add. The screenshots are
today_agnes_day, today_agnes_night, today_post_day and today_post_night, 1280 x 720. The folder has been judged; the pieces have had
their last fixes since, so a verify will differ."""
import filecmp, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from PIL import Image
import yard as Q1
import yard_judge as J1
import churchyard_judge as C1
import town_judge as TJ
import street_f as S
import street as M

OUT = os.path.join(HERE, '..', 'judge', 'street_r1')
I, zoom, cut, old, grid = M.I, J1.zoom, C1.cut, C1.old, TJ.grid

BRIEF = """TWO HOUSES ON MAIN STREET, ROUND 1

What this is
  A 2D farming game with a horror story. This is Main Street in the town of Marrow Hollow: the house of an old woman, Agnes, and the
  post office. The general store stands between them; it shows at the edge of each picture.
  One picture pixel is one game pixel; a square of ground is 32; a grown woman stands 46. The game shows it at 2x.
  The store, the woman, the oaks, the bushes, the street lamps, the sacks, the barrel of flowers and the hydrant are finished or judged
  elsewhere. They are there for scale and are not being judged.

The files
  frame_agnes_day, frame_agnes_night          what a player sees on a 1280 x 720 screen
  frame_post_day, frame_post_night
  frame_..._grey                              the same in grey
  today_frame_... .png                        the same places in the game now, at the same hours, with its menus on
  Pieces, at 1x and 4x. today_<name> is the whole of the same thing in the game now.
    agnes          the house by day
    agnes_lit      the same at night, before the dark is laid over it
    post           the post office by day
    post_lit       the same at night, before the dark is laid over it
    small          what stands before them: a mail box, a bin (full, then empty), a hand cart, two groups of flower pots. Today's game
                   has a mail box, mail sacks and a planter to set beside these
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
  Agnes has kept one light burning for thirty years, day and night, for somebody who hasn't come home. The room that was theirs is
  kept as it was. At the post office there are letters that can't leave the valley.
  Say what you can tell from the pictures alone, and what told you. Which light would you say is the one she keeps?
"""


def pieces():
    """name: (new, today's)"""
    small = [S.mailbox(), S.deadbox(), S.deadbox(False), S.trolley(), S.pots(0), S.pots(1)]
    return {'agnes': (cut(S.agnes()), old('h_widow')), 'agnes_lit': (cut(S.agnes(True)), old('h_widow_n')), 'post': (cut(S.post()), old('postoffice')),
            'post_lit': (cut(S.post(True)), old('postoffice_n')), 'small': (grid([I(c) for c in small], 6), old('mailbox', 'in_mailsacks', 'planter'))}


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
