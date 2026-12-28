"""Draws the sheets of the benches and of everything they make: spr/v3/pieces_bench.png, pieces_house.png, pieces_small.png, and writes their table into src/pieces3.js.
   python3 tools/art2x/pieces/make.py            all three
   python3 tools/art2x/pieces/make.py look out.png [names]   the drawings at 3x with their list pictures at 1x and 3x
On a sheet lie, side by side: a piece from the front, turned (_e east, _w west where it isn't the mirror of east, _bk its back), by lamplight (_n), its cold edge by night (what
stands outdoors; +moon in the table) and its picture for the lists (+i). A new piece: a drawing with its foot in one of the *_f.py, its list picture in pics2.py, a line in SETS."""
import os, re, sys, json
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); R = os.path.join(H, '../../..')
import numpy as np
from base import K, to_im
import bench_f, sides_f, bench2_f, furn2_f, small2_f, pics, pics2
from yard2_f import moon
from PIL import Image
D, F = {}, {}
for m in (bench_f, sides_f, bench2_f, furn2_f, small2_f):
    D.update(m.MAKE); D.update(getattr(m, 'LIT', {})); F.update(m.FEET)
# the foot goes to the middle of what stands on the ground, so that a piece covers as much to its left as to its right
MID = {'bench3_sew': 12, 'bench3_brew': 10, 'bench3_press': -6, 'bench3_furn': 4}
DIR = {'E': '_e', 'W': '_w', 'N': '_bk', 'r': '_r'}
# the game's name: its drawing, what its other sides are called there, 1 = it can stand outdoors
SETS = {
    'bench': {'bench3_work': ('in_bench', '', 1), 'bench3_furn': ('bench_furn', '', 1), 'bench3_lamp': ('bench_lamp', '', 1), 'bench3_farm': ('bench_farm', 'farm', 1), 'bench3_forge': ('bench_forge', 'forge', 1),
              'bench3_sew': ('bench_sew', '', 1), 'bench3_brew': ('bench_brew', '', 1), 'bench3_press': ('bench_press', '', 1), 'bench3_still': ('bench_still', '', 1), 'bench3_butcher': ('bench_butcher', 'butcher', 1)},
    'house': {'in_rock3': ('chair_S', 'chair', 0), 'in_bookcase3': ('case', 'case', 0), 'in_desk3': ('desk', 'desk', 0), 'in_table3': ('table', 'table', 0), 'in_clock3': ('clock', 'clock', 0), 'in_piano3': ('piano', 'piano', 0),
              'in_shelf3': ('shelf', 'shelf', 0), 'in_rug3': ('rug', 'rug', 0), 'in_pumpkin3': ('pumpkin', 'pumpkin', 0), 'in_crates3': ('crates', 'crates', 0), 'in_chess3': ('chess', '', 0), 'in_globe3': ('globe', 'globe', 0),
              'in_cradle3': ('cradle', '', 0), 'in_ciderkeg3': ('cider', 'cider', 0)},
    'small': {'in_keg3': ('keg', '', 1), 'in_cask3': ('cask', '', 1), 'in_larder3': ('larder', '', 1), 'in_dresser3': ('dresser', '', 1), 'in_seedcab3': ('seedcab', '', 1), 'in_chest3': ('chest', '', 1), 'in_bigchest3': ('bigchest', '', 1),
              'in_oillamp3': ('oillamp', '', 0), 'in_walllamp3': ('walllamp', '', 0), 'lamp_post3': ('post', '', 1), 'in_candles3': ('candles', '', 0), 'bell3': ('bell', '', 1), 'chimes3': ('chimes', '', 1), 'rattle3': ('rattle', '', 1),
              'curtains3': ('curtains', '', 0), 'shutters3': ('shutters', '', 0), 'mcloth3': ('mcloth', '', 0)}}


def parts(name, spec):
    """[(name on the sheet, picture, foot)]"""
    d, sides, out = spec; L = [(name, d)] + [(name + DIR[s], sides + '_' + s) for s in 'EWNr' if sides and sides + '_' + s in D]; o = []
    for n, k in L:
        c = D[k](); f = (F[k][0] + MID.get(n, 0), F[k][1]); o.append((n, to_im(c), f))
        if out: o.append((n + '+moon', Image.fromarray(moon(c)), None))
        if k + '_n' in D: o.append((n + '_n', to_im(D[k + '_n']()), f))
    p = pics.pic if d in pics.NAMES else pics2.pic; o.append((name + '+i', to_im(p(d)), None)); return o


def sheet(k):
    L = [q for n, s in SETS[k].items() for q in parts(n, s)]; W = 512; x = y = h = 0; T = {}; at = {}
    for n, im, f in sorted(L, key=lambda q: -q[1].size[1]):
        w, t = im.size
        if x + w > W: x = 0; y += h; h = 0
        at[n] = (x, y, im); x += w; h = max(h, t)
    S = Image.new('RGBA', (W, y + h))
    for n, im, f in L:
        X, Y, _ = at[n]; S.paste(im, (X, Y)); T[n] = [X, Y, *im.size, *(f or ())]
    p = os.path.join(R, 'spr/v3/pieces_%s.png' % k); S.save(p, optimize=True); print(p, S.size, len(L), 'pictures', os.path.getsize(p) // 1024, 'KB'); return T


def look(out, names):
    L = [q for s in SETS.values() for n, v in s.items() if not names or n in names for q in parts(n, v)]; k = 3; W = 1000; x = y = h = 0; at = []
    for n, im, f in L:
        w, t = im.size
        if x + w * k + 8 > W: x = 0; y += h + 8; h = 0
        at.append((x, y, im)); x += w * k + 8; h = max(h, t * k)
    S = Image.new('RGB', (W, y + h), (112, 84, 62))
    for X, Y, im in at: q = im.resize((im.width * k, im.height * k), 0); S.paste(q, (X, Y), q)
    S.save(out); print(out, S.size)


if __name__ == '__main__':
    if sys.argv[1:2] == ['look']: look(sys.argv[2], sys.argv[3:])
    else:
        p = os.path.join(R, 'src/pieces3.js'); s = open(p).read()
        for k in SETS:
            T = json.dumps(sheet(k), separators=(',', ':')).replace('"', "'"); s, n = re.subn(r"(?m)^PC3\.T\.%s=.*$" % k, lambda m: 'PC3.T.%s=%s;' % (k, T), s); n or print('  no line PC3.T.%s in src/pieces3.js: not in the game yet' % k)
        open(p, 'w').write(s)
