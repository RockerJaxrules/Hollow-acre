#!/usr/bin/env python3
"""The No. 9's people until they're drawn (docs/PEOPLE_LOOKS.md): each is one of the town's new sheets washed in one colour, so nobody meets a
neighbour on the train. And the thing in the greatcoat, in four small pictures. All of them are stand-ins: spr/v3/standin.json says 'train/*'.
  python3 -I train_standins.py <2d folder>      writes spr/v3/train/<id>.png (walk N W S E, 9 frames; idle N W S E, 4) and spr/v3/train/it.png
When somebody's real sheet is in src/people3.js, src/chap8.js uses that, and the file here can go."""
import sys, os
from PIL import Image
R = sys.argv[1]; B = os.path.join(R, 'spr/v3/people'); O = os.path.join(R, 'spr/v3/train')
WHO = {'rook': ('hale', (104, 122, 176), .5), 'emmanuel': ('gideon', (120, 140, 196), .34),
  'lyman': ('ezra', (150, 142, 160), .6),
  'horace': ('otto', (112, 146, 204), .5), 'stroud': ('quinn', (158, 178, 142), .5), 'bellweather': ('abel', (196, 150, 104), .5), 'gedge': ('dunn', (96, 116, 176), .55),
  'hargis': ('wes', (230, 214, 172), .42), 'fell': ('silas', (232, 234, 238), .5), 'bastien': ('lyle', (238, 236, 230), .4)}
for who, (base, tint, k) in WHO.items():
    im = Image.open(os.path.join(B, base + '.png')).convert('RGBA').crop((0, 0, 432, 512)); p = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = p[x, y]
            if not a: continue
            l = (r * 3 + g * 6 + b) / 10 / 200; p[x, y] = tuple(min(255, round(c * (1 - k) + t * l * k)) for c, t in zip((r, g, b), tint)) + (a,)
    im.save(os.path.join(O, who + '.png'))
# it: 64 x 112 a frame, the feet at 32,108. Facing us, facing W, facing E, sitting
K, D, M, L, H = (14, 13, 20), (30, 33, 48), (44, 50, 70), (62, 70, 94), (84, 94, 120)
SK, SD, BR = (170, 162, 148), (118, 110, 102), (176, 138, 60)
S = Image.new('RGBA', (256, 112), (0, 0, 0, 0))
def fr(i, f):
    im = Image.new('RGBA', (64, 112), (0, 0, 0, 0)); px = im.load()
    def row(y, x0, x1, c):
        for x in range(int(x0), int(x1) + 1):
            if 0 <= x < 64 and 0 <= y < 112: px[x, y] = c + (255,)
    f(row, px); S.paste(im, (i * 64, 0)); return im
def coat(row, y0, y1, top, bot, cx=32, lit=1):
    for y in range(y0, y1):
        u = (y - y0) / max(1, y1 - y0 - 1); w = top + (bot - top) * u; row(y, cx - w - 1, cx + w + 1, K); row(y, cx - w, cx + w, D)
        row(y, cx - w + 1, cx - w + 2 + w * .5, M)
        if lit and y % 7 != 3: row(y, cx - w + 1, cx - w + 2, L)
        for fx in (-.35, .3): row(y, cx + w * fx, cx + w * fx, K if (y + int(fx * 9)) % 9 else D)
def cap(row, cx, y, w=8, brim=0):
    for j in range(4): row(y + j, cx - w - 1 + (j == 0), cx + w + 1 - (j == 0), K); row(y + j, cx - w + (j == 0), cx + w - (j == 0), M if j < 2 else D)
    row(y, cx - w + 2, cx, L); row(y + 4, cx - w - 1 + min(0, brim), cx + w + 1 + max(0, brim), K); row(y + 3, cx - 1, cx + 1, BR)
def hand(row, x, y):
    for j in range(9): row(y + j, x - 1, x + 2, SD if j > 6 else SK)
    for k in (-1, 1): row(y + 9, x + k, x + k, SD); row(y + 10, x + k, x + k, SD)
def front(row, px):
    for y in range(100, 109): row(y, 24, 29, K); row(y, 35, 40, K)
    coat(row, 26, 101, 13, 16)
    for y in range(28, 74):                                   # the sleeves, down past where the knees would be
        for s in (-1, 1): x = 32 + s * (17 + (y - 28) * .07); row(y, x - 4, x + 4, K); row(y, x - 3, x + 3, D); row(y, x - 3, x - 2, M)
    hand(row, 11, 74); hand(row, 52, 74)
    for y in range(34, 92, 11): row(y, 31, 33, BR); row(y + 1, 31, 32, (120, 92, 40))
    for y in range(20, 30): row(y, 24, 40, K)                 # the collar up
    row(22, 22, 25, L); row(22, 39, 42, M)
    for y in range(12, 24): row(y, 25, 39, K)                 # and the dark under the cap
    cap(row, 32, 8)
def side(row, px):
    for y in range(100, 109): row(y, 26, 36, K)
    coat(row, 26, 101, 9, 12, 33)
    for y in range(29, 76): row(y, 27, 35, K); row(y, 28, 34, D); row(y, 28, 29, L)
    hand(row, 30, 76)
    for y in range(18, 30): row(y, 25, 39, K)
    for y in range(12, 24): row(y, 25, 38, K)
    cap(row, 32, 8, 7, -4)
def sit(row, px):
    for y in range(62, 84): u = (y - 62) / 21; row(y, 20 - 2 * u, 44 + 2 * u, K); row(y, 21 - 2 * u, 43 + 2 * u, D); row(y, 22 - 2 * u, 27 - u, M)
    for y in range(80, 108): row(y, 12, 52, K); row(y, 13, 51, D); row(y, 14, 22, M)
    for x0 in (16, 38):                                       # the knees, drawn up
        for y in range(76, 108): row(y, x0 - 1, x0 + 11, K); row(y, x0, x0 + 10, D); row(y, x0 + 1, x0 + 3, L if y < 84 else M)
    for y in range(50, 66): row(y, 24, 40, K)
    cap(row, 32, 44)
    for x in (24, 38):                                        # its chin on its hands
        for y in range(62, 78): row(y, x - 1, x + 3, SD if y > 74 else SK)
    for y in range(76, 80): row(y, 22, 28, D); row(y, 36, 42, D)
fr(0, front); w = fr(1, side); S.paste(w.transpose(Image.FLIP_LEFT_RIGHT), (128, 0)); fr(3, sit)
S.save(os.path.join(O, 'it.png')); print('train:', len(WHO), 'people and it')
