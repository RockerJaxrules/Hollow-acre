#!/usr/bin/env python3
"""Sheriff Dunn's car until it's drawn by hand (docs/script/NEEDS.md, chapter 8): the wagon that rusts in the wreckers' yard (spr/v3/car_wagon.png), washed: no
grass, no rust, whole glass, the paint two browns, a lamp bar on the roof. A stand-in: spr/v3/standin.json says 'ch8/*'.
  python3 -I dunncar_standin.py <2d folder>      writes spr/v3/ch8/dunn_car.png, 134 x 66, its middle at 67, its wheels at 58, looking left"""
import sys, os, colorsys
from PIL import Image
R = sys.argv[1]; O = os.path.join(R, 'spr/v3/ch8'); os.makedirs(O, exist_ok=True)
im = Image.open(os.path.join(R, 'spr/v3/car_wagon.png')).convert('RGBA'); p = im.load(); W, H = im.size
for y in range(H):
    for x in range(W):
        r, g, b, a = p[x, y]
        if not a: continue
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        if .18 < h < .45 and s > .25 and y > 40: p[x, y] = (0, 0, 0, 0); continue        # grass
        glass = y < 32 and (h > .5 and s > .12)
        if glass or y < 29 and s < .12 and v > .55: p[x, y] = ((92, 116, 132) if (x + y) % 9 > 2 else (128, 154, 166)) + (a,); continue
        if s < .16 or v < .22: continue                                                     # ink, chrome, tyres
        top = y < 31; t = (214, 204, 180) if top else (104, 74, 48); k = min(1.25, .45 + v * .75) if not (.02 < h < .09 and s > .5) else .92
        p[x, y] = tuple(min(255, round(c * k)) for c in t) + (a,)
def R_(x, y, w, h, c):
    for j in range(h):
        for i in range(w): p[x + i, y + j] = c + (255,)
for cx in (29.5, 101.5):                                    # the wheels whole again, where the grass was
    for y in range(48, 62):
        for x in range(int(cx) - 13, int(cx) + 15):
            d = ((x - cx) ** 2 + (y - 48) ** 2) ** .5
            if d <= 12.2 and (d > 7.5 or not p[x, y][3]): p[x, y] = ((23, 21, 26) if d > 11 else (44, 42, 52)) + (255,)
            elif d > 12.2 and y > 54: p[x, y] = (0, 0, 0, 0)
ys = [y for y in range(H) if p[70, y][3]][0]
R_(62, ys - 5, 18, 6, (23, 19, 15)); R_(63, ys - 4, 7, 4, (190, 60, 44)); R_(64, ys - 4, 3, 1, (240, 130, 110)); R_(72, ys - 4, 7, 4, (58, 98, 176)); R_(73, ys - 4, 3, 1, (130, 170, 230)); R_(70, ys - 4, 2, 4, (150, 150, 146))
im.save(os.path.join(O, 'dunn_car.png')); print('car', ys)
