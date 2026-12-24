#!/usr/bin/env python3
"""street3_judge.py: the critics' folder for the parsonage and the forge, round 1 (judge/street3_r1, gitignored).

    python3 street3_judge.py <folder of today's pictures> <key file>          builds the folder, and writes who is who to a file OUTSIDE it
    python3 street3_judge.py <the same> verify [tmp dir]                      builds it again beside it and compares every file it wrote
Read cold: every sheet has a number and no name, and what is in the game today is among them, not marked. The numbers leave gaps for the coordinator's hidden
pieces. Today's pictures are clean_parsonage_day, clean_parsonage_night, clean_forge_day and clean_forge_night: 1280 x 720, the menus off."""
import filecmp, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from PIL import Image
import yard as Q1
import yard_judge as J1
import churchyard_judge as C1
import town_judge as TJ
import street3_f as S
import street3 as M

OUT = os.path.join(HERE, '..', 'judge', 'street3_r1')
I, zoom, cut, old, grid = M.I, J1.zoom, C1.cut, C1.old, TJ.grid

BRIEF = """BUILDINGS, THEIR YARDS AND WHAT STANDS IN THEM

What this is
  Pictures for a 2D farming game with a horror story, sold today. One picture pixel is one game pixel; a square of ground is 32; a grown woman
  stands 46. The game shows it at 2x. The pictures come from more than one hand. Judge each by itself; don't ask where it comes from.

The files. They have numbers, not names, and the numbers mean nothing.
  b..   one building, at 1x and 4x. A night one is shown before the dark is laid over it.
  s..   a sheet of small things, at 1x and 4x
  v..   a place as the player sees it, 1280 x 720, and the same in grey
  The woman, the trees, the bushes and the street lamps in the places are there for scale and are not being judged.

FIRST, before you open anything else in this folder but the pictures
  1. Look at each picture for two seconds at 1x and write down what you think it is, and what each thing in it is. A wrong guess matters more than
     any flaw of finish.
  2. Write down for each building what gives it away: its door, its windows, what stands before it. Say if you could not find the way in.
Then
  3. Score each b and each s from 0 to 10 as finished pixel art for a game sold today: silhouette, values, clusters, colour, material you can name at
     1x, form that turns in the light, light from one side, calm where it should be calm. Use the whole scale.
  4. Score each v as one picture: where does the eye go first, does the ground stay under what stands on it, does anything repeat that you can see,
     do the night ones feel dark and their lights warm?
  5. Mark anything BLOCKING if it reads as something else, breaks the picture, or can't be used.
  6. For each picture, the ONE fix that would lift it most, then up to three smaller ones, with where they are.
When all of that is written, and not before, open after.txt.
"""

AFTER = """OPEN THIS LAST, when your cold read and your scores are written. Don't change them.

  %(PAR)s are a parsonage: the pastor lives there with his sister Ida, who bakes for the whole town.
  %(FOR)s are a blacksmith's forge.

What the story asks
  Ida's kitchen is the warmest room in the town, and the player is sent there to learn to knead bread: the door and the kitchen's window have to be found
  at once. Something Ida bakes is always put by for somebody she doesn't name. The smith never looks up, and every job is ready on the same day. After dark
  nobody in this town opens to a knock; the forge is open late on a few nights only.

  1. For each of the two places, put its pictures in order: which would you have in the game? Why?
  2. Say what you can tell from the pictures alone, and what told you. At night, is anybody awake in the parsonage, and where? What has been put out,
     and what for, do you think? What do you make of the board of nails on the forge's wall?
  3. %(FIRE)s is the forge's fire at four strengths. Do they read as one fire?
"""


def fires():
    """the mouth of the forge with the fire out, banked, up and blown"""
    s = Image.new('RGBA', (4 * 104 + 8, 108), (0, 0, 0, 0))
    for q in range(4):
        s.paste(I(S.forge('day', q)).crop((86, 104, 190, 206)), (4 + q * 104, 3))
    return s


def pieces():
    """number: (what it is, whose, picture)"""
    a = [S.clothesline(), S.barrow(), S.barrow(False), S.herbs()]
    b = [S.anvil(), S.tub(), S.coal(), S.cartwheel(), S.grindstone()]
    return {'b03': ('parsonage', 'new', cut(S.parsonage())), 'b11': ('parsonage_lit', 'new', cut(S.parsonage(True))), 'b08': ('parsonage', 'today', old('house_b')), 'b14': ('parsonage_lit', 'today', old('house_b_n')),
            'b05': ('forge', 'new', cut(S.forge('day', 2))), 'b17': ('forge_shut', 'new', cut(S.forge('night'))), 'b12': ('forge', 'today', old('shop_forge')), 'b02': ('forge_lit', 'today', old('shop_forge_n')),
            's04': ('small_parsonage', 'new', grid([I(c) for c in a], 2)), 's01': ('small_parsonage', 'today', old('clothesline_b', 'gardenbed_b')),
            's02': ('small_forge', 'new', grid([I(c) for c in b], 5)), 's06': ('small_forge', 'today', old('anvil', 'barrel', 'wheel')), 's07': ('forge_fires', 'new', fires())}


VIEWS = {'v04': (M.PA, 'day'), 'v09': (M.PA, 'night'), 'v02': (M.FO, 'day'), 'v07': (M.FO, 'night'), 'v11': (M.FL, 'night'),
         'v06': 'clean_parsonage_day', 'v01': 'clean_parsonage_night', 'v10': 'clean_forge_day', 'v05': 'clean_forge_night'}


def key():
    k = {n: '%s, %s' % (t, w) for n, (t, w, _) in pieces().items()}
    k.update({n: v[6:] + ', today' if isinstance(v, str) else M.frame_name(*v) + ', new' for n, v in VIEWS.items()})
    return dict(sorted(k.items()))


def build(out, shots):
    os.makedirs(out, exist_ok=True)
    for n, v in VIEWS.items():
        f = Image.open(os.path.join(shots, v + '.png')).convert('RGB') if isinstance(v, str) else zoom(M.view(*v).crop(v[0].frame), 2)
        f.convert('RGB').save(os.path.join(out, n + '.png'))
        Q1.grey(f).save(os.path.join(out, n + '_grey.png'))
    for n, (_, _, im) in pieces().items():
        im.save(os.path.join(out, n + '_1x.png'))
        zoom(im, 4).save(os.path.join(out, n + '_4x.png'))
    k = key()
    w = lambda t: ', '.join(n for n in k if k[n].startswith(t) and n[0] != 's')
    open(os.path.join(out, 'brief.txt'), 'w').write(BRIEF)
    open(os.path.join(out, 'after.txt'), 'w').write(AFTER % {'PAR': w('parsonage'), 'FOR': w('forge'), 'FIRE': 's07'})
    return sorted(os.listdir(out))


if __name__ == '__main__':
    shots = sys.argv[1]
    if sys.argv[2] == 'verify':
        import tempfile
        d = tempfile.mkdtemp(dir=sys.argv[3] if len(sys.argv) > 3 else None)
        fs = build(d, shots)
        bad = [f for f in fs if not filecmp.cmp(os.path.join(d, f), os.path.join(OUT, f), shallow=False)]
        print('%d files, %d differ %s' % (len(fs), len(bad), bad))
        sys.exit(1 if bad else 0)
    print('%d files in %s' % (len(build(OUT, shots)), OUT))
    json.dump(key(), open(sys.argv[2], 'w'), indent=1)
