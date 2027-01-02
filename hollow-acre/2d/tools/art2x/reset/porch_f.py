"""porch_f.py: what stands on and by Agnes's porch all the time, where it used to come and go with a scene (decision 209): her front door standing open, the wood box,
low and full, the lamp on the rail, the two bottles of oil, the little table she fills lanterns at.

1 art px = 1 game px, 32 px a pace, light from the upper left, in the colours of her house (spr/v3/agnes.png).
    python3 porch_f.py <out dir>      every piece as a png with its moon, and porch.json: size, foot, what touches the ground
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import yard_f as Y
from yard2_f import moon
from touch import touch

Cv, poly = Y.Cv, Y.poly
O = '#2e1a01'                                                                                 # her house's own outline
TEAL = ['#2b444d', '#3a5d66', '#5d8890', '#8db4b5', '#c0d9d3']
CREAM = ['#a4937e', '#cbbb9b', '#e5d8b6', '#f6eed4']
WOOD = ['#33282a', '#544543', '#75625a', '#a4937e', '#cbbb9b']
OAK = ['#3a2418', '#5a3a26', '#7c5436', '#a07448', '#c49a66', '#dfc08c']


def door(k):
    """the doorway, 28 x 50, its foot (14, 50) where the step begins. k 1: the leaf half way; 2: wide open, the hall in the evening, Ruth's door at its end shut and a light
    under it; 3: wide open of an afternoon, Ruth's door open too and the light of her window down the hall"""
    c = Cv(28, 50); day = k == 3; wall = ['#4a3a44', '#3c2f39', '#30262f', '#241c25'] if not day else ['#a58f8a', '#927c7a', '#7c6868', '#655556']
    c.r(0, 0, 27, 49, O); c.r(1, 1, 26, 49, wall[2])
    # the hall: two walls that run together, its ceiling, its boards, a strip of carpet. The far end is x 9 to 21, y 9 to 31
    L, R, T, B = 9, 21, 9, 31
    for y in range(1, 50):
        for x in range(1, 27):
            fx = (x - 1) / (L - 1) if x < L else (26 - x) / (26 - R) if x > R else 1; fy = (y - 1) / (T - 1) if y < T else (49 - y) / (49 - B) if y > B else 1
            if fx >= 1 and fy >= 1: k_ = wall[2]
            elif fx <= fy and x < L: k_ = wall[2 if fx > .6 else 1] if not day else wall[1]
            elif fx <= fy and x > R: k_ = wall[1 if fx < .5 else 2] if not day else wall[0]                     # (the right wall looks to the left, at what light there is)
            elif y < T: k_ = wall[3]
            else:                                                                             # the floor
                mid = 15 + (x - 15) / max(.3, 1 - fy * .55); car = abs(mid - 15) < 7
                k_ = ('#6a3a38' if (y * 3 + x) % 7 else '#7e4a42') if car else ('#4c3a2e' if y % 4 else '#3a2c24')
                if day: k_ = ('#a05a4c' if (y * 3 + x) % 7 else '#b8705c') if car else ('#9a7450' if y % 4 else '#7c5c40')
                if car and abs(mid - 15) > 5.6: k_ = '#b08a5c' if day else '#7a5a40'
            c.px(x, y, k_)
    for y in range(6, 30, 5):                                                                  # the paper on the left wall, a sprig every hand; a wainscot rail
        for x in (3, 6):
            if y > 4 + x * .6: c.px(x, y + (x == 6) * 2, '#5c4650' if not day else '#c08c88')
    # Ruth's door
    if not day:
        c.r(L + 1, T + 2, R - 1, B, '#1c1420'); c.r(L + 2, T + 3, R - 2, B - 1, '#4a3a40'); c.r(L + 2, T + 3, L + 2, B - 1, '#5c4a4e')
        for (y0, y1) in ((T + 5, T + 10), (T + 13, B - 3)): c.r(L + 4, y0, L + 5, y1, '#382b31'); c.r(L + 8, y0, L + 9, y1, '#382b31')
        c.px(R - 3, T + 12, '#b08a48'); c.r(L + 2, B, R - 2, B, '#ffd688'); c.r(L + 1, B + 1, R - 1, B + 1, '#a87440'); c.r(L + 2, B + 2, R - 1, B + 2, '#8a5444'); c.r(L + 3, B + 3, R - 1, B + 3, '#7a4a40')
    else:
        c.r(L + 1, T + 2, R - 1, B, '#4a3430'); c.r(L + 2, T + 3, R - 2, B, '#d8c4a4'); c.r(L + 2, T + 3, L + 3, B, '#8a6a58')                       # the leaf, seen from its edge
        c.r(L + 5, T + 5, R - 3, T + 12, CREAM[3]); c.r(L + 6, T + 6, R - 4, T + 11, '#cfe2ea'); c.r(L + 7, T + 6, L + 7, T + 11, CREAM[3]); c.r(L + 6, T + 8, R - 4, T + 8, CREAM[3])   # her window
        c.r(L + 5, B - 6, R - 2, B - 1, '#a84c50'); c.r(L + 5, B - 6, R - 2, B - 5, '#f0e4cc'); c.r(L + 5, B, R - 2, B, '#5a3a30')                                              # the foot of a made bed
        for y in range(B + 1, B + 9): c.r(L + 2 - (y - B) // 4, y, R - 2 + (y - B) // 4, y, '#e0a87c' if (y * 3) % 7 else '#d09468') if y % 3 else None
    c.r(1, 1, 26, 1, wall[3] if not day else wall[2])
    # the leaf: hung on the left, swung in
    if k == 1:
        q = poly(28, 50, [(1, 1), (14, 4), (14, 46), (1, 49)]); c.on(q, TEAL[2]); c.r(1, 1, 1, 49, TEAL[4])
        for x in range(1, 15): c.px(x, 1 + (x - 1) * 3 // 13, O); c.px(x, 49 - (x - 1) * 3 // 13, O)
        c.r(14, 4, 14, 46, O); c.r(13, 5, 13, 45, TEAL[1])
        for (a, b) in ((7, 19), (25, 42)): c.r(4, a, 11, b, O); c.r(5, a + 1, 10, b - 1, '#243247' if a == 7 else TEAL[1])
        c.r(5, 8, 6, 18, CREAM[2]); c.r(9, 8, 10, 18, CREAM[1]); c.r(12, 23, 12, 24, '#cfa445')
    else:
        q = poly(28, 50, [(1, 1), (5, 3), (5, 46), (1, 49)]); c.on(q, TEAL[1]); c.r(1, 1, 1, 49, TEAL[2]); c.r(2, 2, 2, 48, TEAL[2]); c.r(5, 3, 5, 46, O); c.px(4, 24, '#cfa445'); c.px(4, 25, '#98763f')
        for (a, b) in ((7, 19), (26, 42)): c.r(3, a, 3, b, TEAL[0])
    c.r(0, 0, 27, 0, O); c.r(0, 0, 0, 49, O); c.r(27, 0, 27, 49, O); return c


def box(full):
    """the wood box: planks, iron at its corners; low: a few sticks at the bottom show over the edge, full: bundles tied with string, standing. 38 x 36, foot (19, 33)"""
    c = Cv(38, 36); top = 17
    st = [(4, 9, 1), (8, 13, 0), (12, 8, 2), (16, 12, 1), (20, 10, 0), (24, 14, 2), (28, 9, 1), (31, 12, 0), (6, 11, 2), (14, 14, 0), (22, 8, 1), (26, 11, 2), (10, 10, 0), (18, 15, 1), (30, 13, 2)] if full else [(7, 4, 1), (13, 3, 0), (22, 5, 2), (27, 3, 1)]
    for (x, h, s) in sorted(st, key=lambda q: -q[1]):
        y0 = top - h + 1; w = 3 + (s == 1)
        c.r(x, y0, x + w, top + 2, O); c.r(x + 1, y0 + 1, x + w - 1, top + 2, OAK[2]); c.r(x + 1, y0 + 1, x + 1, top + 2, OAK[3 + (s == 2)]); c.r(x + 1, y0, x + w - 1, y0, O); c.r(x + 1, y0 + 1, x + w - 1, y0 + 1, OAK[5]); c.px(x + w - 1, y0 + 2, OAK[4])
        if s == 0 and h > 7: c.r(x + 2, y0 + 5, x + 2, y0 + 7, OAK[1])
    if full:
        for (x0, x1, y) in ((4, 12, 11), (14, 23, 10), (25, 33, 12)):                          # the string round each bundle
            for x in range(x0, x1 + 1):
                if c.m[y, x] and tuple(c.a[y, x, :3]) != Y.rgb(O): c.px(x, y, '#e5d8b6'); c.px(x, y + 1, '#a4937e')
    c.r(1, top, 36, 33, O); c.r(2, top + 1, 35, 32, OAK[2]); c.r(2, top + 1, 35, top + 1, OAK[5]); c.r(2, top + 2, 35, top + 2, OAK[3])
    for y in (top + 6, top + 11): c.r(2, y, 35, y, OAK[0]); c.r(2, y + 1, 35, y + 1, OAK[3])
    for (x, y, n) in ((7, top + 4, 6), (20, top + 4, 9), (11, top + 9, 8), (26, top + 9, 5), (6, top + 14, 9), (22, top + 14, 7)): c.r(x, y, x + n, y, OAK[1])
    for x in (2, 33):
        c.r(x, top + 1, x + 2, 32, '#4a4650'); c.r(x, top + 1, x, 32, '#77747a'); c.px(x + 1, top + 3, '#b3b0b0'); c.px(x + 1, 30, '#b3b0b0')
    c.r(3, 34, 8, 34, O); c.r(29, 34, 34, 34, O); return c


def lamp(lit):
    """the lamp on the rail. 13 x 22, foot (6, 20)"""
    c = Cv(13, 22)
    for (x, y) in ((4, 2), (5, 1), (6, 0), (7, 1), (8, 2), (3, 3), (9, 3), (3, 4), (9, 4)): c.px(x, y, '#34333f')
    c.r(4, 4, 8, 4, O); c.r(3, 5, 9, 7, O); c.r(4, 5, 8, 6, '#77747a'); c.r(4, 5, 5, 5, '#b3b0b0')
    c.r(2, 7, 10, 16, O); g = ['#3a4450', '#566270', '#8a98a4'] if not lit else ['#c8783a', '#e8a64c', '#fbd27a']
    c.r(3, 8, 9, 15, g[1]); c.r(3, 8, 4, 15, g[2]); c.r(9, 8, 9, 15, g[0]); c.r(6, 11, 6, 15, '#2e2a30')
    if lit: c.r(5, 9, 7, 13, '#fbd27a'); c.r(6, 9, 6, 12, '#fff6d4')
    else: c.px(6, 10, '#1c1a20'); c.r(4, 8, 5, 9, '#b9c4cc')                                     # a cold wick
    c.r(1, 17, 11, 20, O); c.r(2, 17, 10, 19, '#4a4650'); c.r(2, 17, 10, 17, '#77747a'); c.r(3, 18, 4, 19, '#77747a'); return c


def oil():
    """two bottles of lamp oil, their necks tied together. 22 x 20, foot (11, 18)"""
    c = Cv(22, 20)
    for x in (1, 11):
        c.r(x + 3, 0, x + 6, 3, O); c.r(x + 4, 1, x + 5, 2, '#a07448'); c.px(x + 4, 1, '#c49a66')
        q = poly(22, 20, [(x + 3, 3), (x + 6, 3), (x + 6, 5), (x + 9, 8), (x + 9, 18), (x, 18), (x, 8), (x + 3, 5)]); c.on(q, O); i = q & ~Y.edge(q)
        c.on(i, '#c8893a'); c.r(x + 1, 8, x + 2, 16, '#e8b458', i); c.r(x + 7, 8, x + 8, 16, '#98602c', i); c.r(x + 4, 4, x + 5, 7, '#a9bcae', i); c.r(x + 1, 8, x + 8, 8, '#f2d27a', i)
        c.r(x + 2, 11, x + 7, 14, CREAM[2]); c.r(x + 2, 14, x + 7, 14, CREAM[0]); c.r(x + 3, 12, x + 6, 12, '#75625a'); c.px(x + 1, 9, '#fff0c0')
    c.r(4, 5, 17, 5, '#e5d8b6'); c.r(7, 6, 14, 6, '#a4937e'); c.px(10, 7, '#e5d8b6'); c.px(12, 7, '#e5d8b6'); c.px(9, 8, '#cbbb9b'); return c


def table(things=True):
    """the little table by her window, an oil can with a long spout and a funnel on it; or nothing, while she has them in her hands. 46 x 38, foot (23, 35)"""
    c = Cv(46, 38)
    for x in (4, 37): c.r(x, 22, x + 4, 35, O); c.r(x + 1, 22, x + 3, 34, OAK[2]); c.r(x + 1, 22, x + 1, 34, OAK[3]); c.r(x + 1, 22, x + 3, 23, OAK[1])
    c.r(8, 29, 37, 31, O); c.r(9, 30, 36, 30, OAK[2])
    c.r(1, 15, 44, 23, O); c.r(2, 16, 43, 20, OAK[3]); c.r(2, 16, 43, 16, OAK[5]); c.r(2, 18, 43, 18, OAK[2]); c.r(2, 21, 43, 22, OAK[1]); c.r(5, 19, 14, 19, OAK[4]); c.r(20, 17, 33, 17, OAK[4]); c.r(2, 16, 2, 22, OAK[4])
    if not things: return c
    # the can
    q = poly(46, 38, [(28, 8), (40, 8), (41, 18), (27, 18)]); c.on(q, O); i = q & ~Y.edge(q); c.on(i, '#8a3c26'); c.r(29, 9, 31, 17, '#bd6040', i); c.r(38, 9, 39, 17, '#5e2a20', i); c.r(28, 12, 40, 14, '#dfc38e', i); c.r(36, 12, 40, 14, '#a4875a', i)
    c.r(31, 4, 37, 8, O); c.r(32, 5, 36, 7, '#77747a'); c.r(32, 5, 33, 7, '#b3b0b0')
    for i in range(8): c.r(27 - i, 9 - i, 28 - i, 10 - i, O); c.px(27 - i, 9 - i + (i < 7), '#9a989c')
    for (x, y) in ((40, 8), (42, 9), (43, 11), (43, 13), (42, 15), (41, 16), (43, 10), (43, 12), (43, 14)): c.px(x, y, O)
    # the funnel, upside down
    q = poly(46, 38, [(9, 17), (18, 17), (15, 11), (12, 11)]); c.on(q, O); i = q & ~Y.edge(q); c.on(i, '#9a989c'); c.r(11, 12, 12, 16, '#d0ced0', i); c.r(13, 6, 14, 11, O); c.px(13, 8, '#b3b0b0'); c.px(13, 9, '#b3b0b0'); c.px(13, 10, '#9a989c')
    return c


PIECES = {'agp_door_half': (lambda: door(1), (14, 50), 0), 'agp_door_eve': (lambda: door(2), (14, 50), 0), 'agp_door_day': (lambda: door(3), (14, 50), 0), 'agp_box_low': (lambda: box(False), (19, 33), 1), 'agp_box_full': (lambda: box(True), (19, 33), 1),
          'agp_lamp': (lambda: lamp(False), (6, 20), 0), 'agp_lamp_lit': (lambda: lamp(True), (6, 20), 0), 'agp_oil': (oil, (11, 18), 1), 'agp_table': (table, (23, 35), 1), 'agp_table_bare': (lambda: table(False), (23, 35), 1)}

if __name__ == '__main__':
    D = sys.argv[1]; os.makedirs(D, exist_ok=True); J = {}
    for n, (f, foot, t) in PIECES.items():
        c = f(); Image.fromarray(c.a).save(os.path.join(D, n + '.png')); J[n] = dict(w=c.w, h=c.h, foot=list(foot), touch=touch(c, foot) if t else [])
        if not n.startswith('agp_door'): Image.fromarray(moon(c)).save(os.path.join(D, n + '_moon.png'))
    json.dump(J, open(os.path.join(D, 'porch.json'), 'w'), default=int); print(J)
