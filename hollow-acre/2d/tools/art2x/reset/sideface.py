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
       'nell': 'F f6c09a H fedcb4 R e89a82 D a34a43 o 5c2b1f s 96503c L b84a48 l e89a82'}
LONG = [(33, 28), (34, 29), (34, 30), (32, 31), (33, 32), (32, 33), (33, 34)]        # the old outline, facing E, standing: the player's nose
SOFT = [(33, 28), (34, 29), (32, 30), (32, 31), (33, 32), (32, 33), (33, 34)]        # women_g.NOSES 'soft'
NEW = {28: (31, 'Fo..'), 29: (31, 'FFo.'), 30: (31, 'FHs.'), 31: (31, 'Fs..'), 32: (31, 'lL..'), 33: (30, 'FFs.'), 34: (30, 'FFo.'), 35: (28, 'Dooo.')}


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
                        w = face(f, WHO[who], who == 'mae')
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
