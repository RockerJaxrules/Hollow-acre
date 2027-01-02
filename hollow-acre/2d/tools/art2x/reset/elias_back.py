#!/usr/bin/env python3
"""elias_back.py: Elias Hollow from behind, standing and walking away: a figure of his own (decisions 103, 208, 216).

    python3 -I elias_back.py <out.png>            the sheet: one row, 9 frames of 48 x 64 (standing, then eight steps), the feet at 24,60 as in src/people3.js
    python3 -I elias_back.py <out.png> check      and the rules: the planted boot goes back 2 px a frame, nothing see-through between hat and hem, every frame closed by its edge

Nobody is ever shown his face, so there is this side of him and no other. 78, very thin, long bones, a little bent: narrow sloping shoulders, a long thin neck in the
brown coat's collar, short white hair, the straw hat with the red band gone nearly to pink. The coat is the one on the post by the corn (the same ramp).
Every px is set here, row by row; the light comes from the upper left."""
import sys
from PIL import Image
FW, FH = 48, 64
PAL = {
    'o': '#1d1417',
    # the coat (coat_post.png)
    'A': '#33241f', 'B': '#4a372e', 'C': '#5d4738', 'D': '#7a5a46', 'E': '#8f6c59',
    # straw
    'a': '#3a2a1c', 'b': '#6a4c31', 'c': '#8c6e42', 'd': '#a88a5c', 'e': '#c3a76f',
    # the band
    'r': '#5a2c2c', 'R': '#8a443c', 'p': '#9d6355',
    # short white hair
    'h': '#e9e2d9', 'i': '#c8c8c8', 'j': '#a4a8aa', 'k': '#7a7b84', 'l': '#54525c',
    # skin
    's': '#d0a88c', 't': '#aa8169', 'u': '#7e5644',
    # cords, boots
    'm': '#3b2a26', 'n': '#57403a', 'q': '#6e5044', 'x': '#2a201c', 'y': '#46342c', 'z': '#665040', 'w': '#7d6350'}

# hat and head: x 10, rows 11 to 32
HEAD = (10, 11, """
..........oooooo............
........ooeeddccoooo........
.......oeeddcbbcddccbo......
.......oeddccbbbcddcbbo.....
.......oeddcccbbccccbbo.....
.......oeddcccccccccbbo.....
.......opppRRRRRRRRrrro.....
.......oRRRRRRRRRrrrrro.....
...oooooabbbbbbbbbbbaaooooo.
..oeedddedcddcdccdcbccbbcbbo
.oeddddcddcccdcccbccbbcbbbo.
oeddcdccccbccccbccbbbbbbao..
oabbbbbbbaaaaaaaaaaaaaaaaao.
.ooooaaaaaaaaaaaaaaaaaoooo..
....ohhihjiihhjiijikjklo....
...oohhiijhhiijiijjkjkloo...
...osthhijhiijjiijjkkktuo...
...ottihijhiijiijjkkjltuo...
....oohiijiijjijjkkjklloo...
.....olijjijkjjkjkklkllo....
......oolkjkkjkkkklloo......
........oolkkjkklloo........
""")
# the coat's back: x 10, rows 33 to 57 (the nape, the collar, the half belt with its two buttons, the slit)
COAT = (10, 33, """
.........outtttuuo..........
.........osssttttuo.........
.......ooouttttuuooo........
......oEoEEDDDCCCoCBo.......
.....oEDoDDDDCCCCCoCBo......
....oEEDDAAAAAAAAAACBBo.....
....oEDDDDDDDCCCCCCCBBo.....
......oDDDDDDCCCCCCCBo......
......oDDDDDCCCCCCCCBo......
......oDDDDDCCCCCCCBBo......
......oDDDDCCCCCCCCBBo......
......oDDCCCCCCCCCCBBo......
......oAAAAAAAAAAAAAAo......
......oDEDDCCCCCCCBDBo......
......oAAAAAAAAAAAAAAo......
......oDDCDDCCCCCCBBBo......
......oDDCDDDCCCCCBABo......
......oDDCDDDCBCCCBABo......
.....oDDDCDDDCACCCCBABo.....
.....oDDDCDDDCACCCCBABo.....
.....oDDCCDDDCACCCCBABo.....
.....oDDCCDDCCACCCBBABo.....
.....oDCCBDDCCACCCBABBo.....
.....oDCCBDCCCACCCBABBo.....
.....oooooooooooooooooo.....
""")
ARM_L = """
..ooo
.oEDo
oEDDo
oEDCo
oEDCo
oEDCo
oDDCo
oDDCo
oDDCo
oDCCo
oDCCo
oDCBo
oAAAo
osstu
ossto
.oto.
"""
ARM_R = """
ooo..
oCBo.
oCCBo
oCCBo
oCCBo
oCCBo
oCCBo
oCCBo
oCBBo
oCBBo
oCBBo
oCBBo
oAAAo
osstu
ossto
.oto.
"""
# one leg below the hem: the boot from behind, flat on the ground; the boot with its heel up; the boot going forward, off the ground
FLAT = """
onqmo
onqmo
ozzyo
owzyo
owzyxo
oooooo
"""
HEEL = """
onqmo
onqmo
ozzyo
owzyo
ozyxo
oaaao
.ooo.
"""
AIR = """
onqmo
ozzyo
owzyo
oaaao
ooooo
"""
def rows(t):
    return [r for r in t.strip('\n').split('\n')]
def put(px, t, x, y, flip=False, upto=99):
    for j, r in enumerate(rows(t)):
        if y + j > upto:
            break
        r = r[::-1] if flip else r
        for i, c in enumerate(r):
            if c != '.' and 0 <= x + i < FW and 0 <= y + j < FH:
                px[(x + i, y + j)] = c
def leg(px, side, kind, sole):
    """the leg on the left (0) or the right (1) of him; sole: the row of the sole's edge"""
    t = {'flat': FLAT, 'heel': HEEL, 'air': AIR}[kind]
    n = len(rows(t))
    x = 17 if side == 0 else 25
    top = sole - n + 1
    for y in range(48, top):                                  # up under the coat
        for i, c in enumerate('onqmo'):
            px[(x + i, y)] = c
    put(px, t, x - (1 if side == 0 and kind == 'flat' else 0), top, flip=(side == 0 and kind == 'flat'))
# the steps. left and right boot: (how it is, the row of its sole). bob: how much lower he is. hands: how far each has gone up (+) or down, and in. roll: head and hat to the side
STEP = [
    {'L': ('flat', 61), 'R': ('flat', 61), 'bob': 0, 'al': 0, 'ar': 0, 'roll': 0, 'hem': 0},
    {'L': ('flat', 56), 'R': ('heel', 62), 'bob': 1, 'al': -1, 'ar': 2, 'roll': 0, 'hem': 1},
    {'L': ('flat', 58), 'R': ('air', 60), 'bob': 0, 'al': -1, 'ar': 1, 'roll': 0, 'hem': 1},
    {'L': ('flat', 60), 'R': ('air', 58), 'bob': 0, 'al': 0, 'ar': 0, 'roll': -1, 'hem': 0},
    {'L': ('flat', 62), 'R': ('air', 56), 'bob': 0, 'al': 1, 'ar': -1, 'roll': 0, 'hem': -1},
]
def draw(k):
    half = k > 4
    s = STEP[k - 4] if half else STEP[k]
    L, R, al, ar, roll, hem = s['L'], s['R'], s['al'], s['ar'], s['roll'], s['hem']
    if half:
        L, R, al, ar, roll, hem = R, L, ar, al, -roll, -hem
    b, px = s['bob'], {}
    for side, (kind, sole) in ((0, L), (1, R)):
        if sole > 58 + b:                                     # a boot of which no more than its sole's edge would show is behind the hem
            leg(px, side, kind, sole)
    x, y, t = COAT
    r = rows(t)
    # the skirt goes with the knee that is forward: its last rows a px to that side
    body = []
    for j, q in enumerate(r):
        d = hem if j >= 19 else 0
        body.append((q, d))
    for j, (q, d) in enumerate(body):
        for i, c in enumerate(q):
            if c != '.':
                px[(x + i + d, y + j + b)] = c
    put(px, ARM_L, 12 + (1 if al < 0 else 0), 38 + b - al)
    put(px, ARM_R, 31 - (1 if ar < 0 else 0), 38 + b - ar)
    # the shoulders lie over the arms
    for j in range(3, 7):
        for i, c in enumerate(r[j]):
            if c != '.' and 4 < i < 23:
                px[(x + i, y + j + b)] = c
    x, y, t = HEAD
    put(px, t, x + roll, y + b)
    for (x, y), c in list(px.items()):                        # his edge is closed all round
        if c not in 'oAax':
            for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                px.setdefault((x + i, y + j), 'o')
    return px
def sheet():
    im = Image.new('RGBA', (FW * 9, FH), (0, 0, 0, 0))
    for k in range(9):
        for (x, y), c in draw(k).items():
            if 0 <= x < FW and 0 <= y < FH:
                h = PAL[c]
                im.putpixel((k * FW + x, y), tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) + (255,))
    return im
def check():
    bad = []
    for k in range(1, 9):
        a, b = (STEP[k - 1], STEP[k]) if 1 < k <= 4 else (None, None)
        if a and a['L'][0] == b['L'][0] == 'flat' and b['L'][1] - a['L'][1] != 2:
            bad.append(f'step {k}: the boot on the ground goes {b["L"][1] - a["L"][1]} px')
    for k in range(9):
        px = draw(k)
        for (x, y), c in px.items():
            if not (0 < x < FW - 1 and 0 < y < FH - 1):
                bad.append(f'{k}: {x},{y} at the edge of its frame')
            elif c not in 'oAax' and any((x + i, y + j) not in px for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                bad.append(f'{k}: {x},{y} has no outline')
        ys = sorted({y for _, y in px})
        for y in range(ys[0], 57):
            r = sorted(x for x, q in px if q == y)
            m = [x for x in range(18, 30) if x not in r and r[0] < x < r[-1]]
            if m:
                bad.append(f'{k}: row {y} is see-through at {m}')
    print('\n'.join(bad) or 'elias_back: nine frames, closed, whole, his boot stays where he puts it')
    return not bad
if __name__ == '__main__':
    sheet().save(sys.argv[1], optimize=True)
    if 'check' in sys.argv and not check():
        sys.exit(1)
