#!/usr/bin/env python3
"""sideface.py: a woman's face from the side on the small figures (OWNER_QUEUE 192): a small nose a pixel before the brow, lips, a round chin.
The heads typed in people_f.py, people_w_g.py and women_g.py share one profile whose nose is a spike two pixels long over a cut-back mouth. This goes over the
finished sheets (spr/v3/people/<id>.png and _black.png), finds that profile in every frame by its outline, wherever the step has moved it, and puts the
new one there. Nothing else of a frame is touched; run twice, it finds nothing left. After any people tool has written a sheet again: run it again.
  python3 -I sideface.py <spr/v3/people> [who ...]          write      --check: only say what is left and where a head was not found"""
import sys, os
from PIL import Image
# F skin, H light, R shade, D deep shade, o line, s the line where it is soft, L lip, l lip in the light
WHO = {'mae': 'F fdceb3 H ffe6cc R e08a7c D a34a43 o 5c2b1f s 9c5546 L c23a50 l eca196',
       'june': 'F fbc9a6 H ffe3c2 R dd8f78 D a34a43 o 5c2b1f s 9c5542 L c04a50 l ea9e88',
       'iris': 'F fccdb0 H ffe8d0 R ec9c97 D a34a43 o 5c2b1f s 9c5546 L b8305a l ec9c97',
       'nell': 'F f6c09a H fedcb4 R e89a82 D a34a43 o 5c2b1f s 96503c L b84a48 l e89a82',
       'tess': 'F f8c4a0 H ffdfbe R e6987f D a34a43 o 5c2b1f s 9a5c4a L c24648 l e6987f',
       'silence': 'F fbcfb6 H ffe9d6 R eaa79c D a34a43 o 5c2b1f s a2675a L c9606a l eaa79c',
       'maud': 'F e0a274 H f6c99a R d08160 D 965640 o 5c2b1f s 90523c L ad3d39 l d08160',
       'ida': 'F fbcab0 H ffe6d2 R eaa293 D a34a43 o 5c2b1f s 9c6153 L d57575 l eaa293',
       'jean': 'F ecb988 H ffddb2 R cf8468 D 83452e o 5c2b1f s 905340 L b44c43 l cf8468',
       'marian': 'F f7c6a2 H ffe2c4 R e8a08e D 96523c o 5c2b1f s 9b6051 L be5352 l e8a08e',
       'mercy': 'F f7c6a2 H ffe2c4 R e8a08e D 96523c o 5c2b1f s 9b6051 L c25a5a l e8a08e',
       'orla': 'F eeb48a H fdd8ae R dd8f70 D 8a4028 o 5c2b1f s 965843 L d47b62 l dd8f70',
       'nan': 'F d29766 H ecbd8a R c17857 D 8e523b o 5c2b1f s 894e38 L b35748 l c17857',
       'rand': 'F fad8c8 H fff0e6 R e3a49c D a34a43 o 5c2b1f s 996157 L c5747c l e3a49c',
       'cora': 'F f6c6aa H f6c6aa R e29689 D a34a43 o 5c2b1f s 977c86 L bd3e4e l e29689 G 5a6684',
       'thrale': 'F fdd8c4 H fff0e2 R eaa79c D a34a43 o 5c2b1f s a2675a L c06a6a l eaa79c G 8a6832',
       'della': 'F c48a60 H e2b184 R b66e55 D 7e3e2a o 5c2b1f s 844a36 L aa4e49 l b66e55 G f4d884',
       'hester': 'F fbccb6 H ffe6d6 R eaa598 D a34a43 o 5c2b1f s a47363 L cc6a62 l f0a69c',
       'agnes': 'F fbccb4 H ffe6d4 R e8a598 D a34a43 o 5c2b1f s a47363 L d98a80 l f2b0a2 G 2f5f70',
       'hettie': 'F eeb48a H fdd8ae R dd8f70 D 8a4028 o 5c2b1f s 965843 L c4705a l dd8f70'}
LONG = [(33, 28), (34, 29), (34, 30), (32, 31), (33, 32), (32, 33), (33, 34)]        # the old outline, facing E, standing: the player's nose
SOFT = [(33, 28), (34, 29), (32, 30), (32, 31), (33, 32), (32, 33), (33, 34)]        # women_g.NOSES 'soft'
FIRM = LONG[:-1] + [(34, 34)]                                                          # women_g.NOSES: a chin a pixel longer
FLAT = [(33, 28), (33, 29), (32, 30), (32, 31), (33, 32), (33, 33), (32, 34)]          # the short nose
NEW = {28: (31, 'Fo..'), 29: (31, 'FFo.'), 30: (31, 'FHs.'), 31: (31, 'Fs..'), 32: (31, 'lL..'), 33: (30, 'FFs.'), 34: (30, 'FFo.'), 35: (28, 'Dooo.')}
# the others (OWNER_QUEUE 192, second lot): which old outline, how many of its points the glasses leave to be seen, the rows that differ
# (G the rim of their glasses; whoever has rows of her own keeps the glass itself)
OLD = {'tess': FIRM, 'silence': FIRM, 'maud': FLAT, 'ida': FLAT, 'jean': FLAT, 'marian': FLAT, 'mercy': FLAT, 'orla': FLAT, 'nan': LONG, 'rand': LONG, 'cora': FIRM, 'thrale': LONG, 'della': FIRM, 'hester': FLAT, 'agnes': LONG, 'hettie': FIRM}
SEEN = {'cora': 4, 'della': 5, 'thrale': 6, 'agnes': 6}
ROWS = {'cora': {28: (31, 'FG'), 29: (31, 'FGo'), 30: (31, 'FGs'), 31: (29, 'GGGs')},
        'thrale': {27: (31, 'FG'), 28: (31, 'FG'), 29: (31, 'FGo'), 30: (31, 'GHs'), 31: (30, 'GFs')},
        'della': {27: (31, 'FGo'), 28: (31, 'FG'), 29: (31, 'FGo'), 30: (31, 'GHs'), 31: (30, 'GFs')},
        'agnes': {31: (30, 'GGs')}}


def rgba(h):
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)


def find(px, sig, line, west):
    """where the old outline stands in this frame: (dx, dy) or None"""
    for dy in sorted(range(-10, 12), key=abs):
        for dx in sorted(range(-14, 15), key=abs):
            ok = True
            for x, y in sig:
                X, Y = (49 - x if west else x) + dx, y + dy
                if not (0 <= X < 48 and 0 <= Y < 64) or px[X, Y] != line:
                    ok = False
                    break
            if ok:
                return dx, dy
    return None


def face(im, pal, glasses):
    """one frame, changed in place: 'E', 'W' or None"""
    px, c = im.load(), {k: rgba(v) for k, v in zip(pal.split()[::2], pal.split()[1::2])}
    for west in (False, True):
        for sig in (LONG, SOFT):
            at = find(px, sig, c['o'], west)
            if not at:
                continue
            for y, (x0, row) in NEW.items():
                for i, k in enumerate(row):
                    x = x0 + i
                    X, Y = (49 - x if west else x) + at[0], y + at[1]
                    if not (0 <= X < 48 and 0 <= Y < 64) or (glasses and x <= 31 and y <= 29):
                        continue
                    if k == '.':
                        if px[X, Y] == c['o'] or (x, y) in ((33, 29), (33, 30)) or px[X, Y] in (c['H'], c['F']):
                            px[X, Y] = (0, 0, 0, 0)
                    else:
                        px[X, Y] = c[k]
            return 'W' if west else 'E'
    return None


def face2(im, who):
    """the second lot: the old edge goes away whole, then the new rows"""
    p = WHO[who].split()
    px, c, sig = im.load(), {k: rgba(v) for k, v in zip(p[::2], p[1::2])}, OLD[who]
    need, own = SEEN.get(who, len(sig)), ROWS.get(who, {})
    for west in (False, True):
        for dy in sorted(range(-10, 12), key=abs):
            for dx in sorted(range(-14, 15), key=abs):
                at = lambda x, y: ((49 - x if west else x) + dx, y + dy)
                inside = lambda q: 0 <= q[0] < 48 and 0 <= q[1] < 64
                if sum(inside(at(*q)) and px[at(*q)] == c['o'] for q in sig) < need:
                    continue
                for y in range(27, 35):
                    for x in range(32, 36):
                        q = at(x, y)
                        if inside(q) and (len(own) > 1 and x < 35 and y >= min(own) or y > 27 and px[q] in [c[k] for k in 'oFHRLl']):
                            px[q] = (0, 0, 0, 0)
                for y, (x0, row) in {**NEW, **own}.items():
                    for i, k in enumerate(row):
                        q = at(x0 + i, y)
                        if k != '.' and inside(q):
                            px[q] = c[k]
                return 'W' if west else 'E'
    return None


def main(a):
    dry, a = '--check' in a, [x for x in a if x[:2] != '--']
    left = 0
    for who in a[1:] or WHO:
        for suffix in ('', '_black'):
            p = os.path.join(a[0], who + suffix + '.png')
            im = Image.open(p).convert('RGBA')
            got = {}
            for r in range(im.height // 64):
                for k in range(im.width // 48):
                    box = (k * 48, r * 64, k * 48 + 48, r * 64 + 64)
                    f = im.crop(box)
                    if f.getbbox():
                        w = face2(f, who) if who in OLD else face(f, WHO[who], who == 'mae')
                        got.setdefault(r, []).append(w or '-')
                        if w:
                            im.paste(f, box[:2])
                            left += 1
            print(who + suffix, ' '.join('%d:%s' % (r, ''.join(v)) for r, v in got.items()))
            if not dry:
                im.save(p, optimize=True)
    return left


if __name__ == '__main__':
    n = main(sys.argv[1:])
    sys.exit(1 if n and '--check' in sys.argv else 0)
