#!/usr/bin/env python3
"""view.py: look at hand-typed frames while drawing: 1x, 4x and an 8x zoom with a pixel grid and frame coordinates.

    python3 -I view.py <out.png> <body>:<module>.<NAME> [<body>:<module>.<NAME> ...] [--crop x0,y0,x1,y1] [--lint]
e.g. python3 -I view.py /tmp/x.png f:grids_f.IDLE_S m:grids_m.IDLE_S
"""
import importlib, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
import core as C


def frame_of(spec):
    body, ref = spec.split(':')
    mod, name = ref.split('.')
    m = importlib.import_module(mod)
    obj = getattr(m, name)
    layers = obj if isinstance(obj, list) else [obj]
    chars = C.compose([(C.part(r), x0, y0) for x0, y0, r in layers])
    return body, chars


def main():
    args = sys.argv[1:]
    out = args[0]
    crop = (12, 14, 37, 63)
    do_lint = '--lint' in args
    specs = [a for a in args[1:] if ':' in a]
    if '--crop' in args:
        crop = tuple(int(v) for v in args[args.index('--crop') + 1].split(','))
    x0, y0, x1, y1 = crop
    Z = 8
    tiles = []
    for s in specs:
        body, chars = frame_of(s)
        a = C.render(chars, C.PAL[body])
        if do_lint:
            pr = C.lint(chars)
            print(s, 'colours', len(C.colours(chars, C.PAL[body])), 'edge issues', [(x, y, ch) for _, x, y, ch in pr][:30])
        sub = a[y0:y1, x0:x1]
        big = Image.new('RGBA', ((x1 - x0) * Z, (y1 - y0) * Z), (58, 56, 62, 255))
        big.alpha_composite(Image.fromarray(sub, 'RGBA').resize(((x1 - x0) * Z, (y1 - y0) * Z), Image.NEAREST))
        d = ImageDraw.Draw(big)
        for i in range(x1 - x0 + 1):
            d.line([(i * Z, 0), (i * Z, big.height)], fill=(0, 0, 0, 60) if (x0 + i) % 5 else (255, 255, 255, 90))
        for j in range(y1 - y0 + 1):
            d.line([(0, j * Z), (big.width, j * Z)], fill=(0, 0, 0, 60) if (y0 + j) % 5 else (255, 255, 255, 90))
        one = Image.new('RGBA', (x1 - x0, y1 - y0), (58, 56, 62, 255))
        one.alpha_composite(Image.fromarray(sub, 'RGBA'))
        tiles.append((big, one))
    W = sum(b.width + one.width * 4 + 24 for b, one in tiles)
    H = max(b.height for b, _ in tiles)
    canvas = Image.new('RGBA', (W, H), (40, 38, 44, 255))
    x = 0
    for big, one in tiles:
        canvas.alpha_composite(big, (x, 0))
        x += big.width + 6
        canvas.alpha_composite(one, (x, 0))
        canvas.alpha_composite(one.resize((one.width * 4, one.height * 4), Image.NEAREST), (x, one.height + 6))
        x += one.width * 4 + 18
    canvas.save(out)


if __name__ == '__main__':
    main()
