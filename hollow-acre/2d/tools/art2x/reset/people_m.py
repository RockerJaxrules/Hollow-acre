#!/usr/bin/env python3
"""people_m.py: the men, redrawn on the reset's body (P3, "the people of the first evening", artist B).

    python3 -I people_m.py check [folder]     the grids, the face and mouth rulings, the outlines apart, the ramp swaps; then the
                                              critic's folder rebuilt and compared byte for byte (default ../judge/people_m_r1)
    python3 -I people_m.py review <folder>    write the critic's folder (brief.txt included)

Who: the MAN (man_c.py: head option C on his jacket body) and the townsmen drawn on his proportions (people_m_g.py). Each is
layers of hand-typed letters in the game's 48x64 frame (anchor 24,60, soles on row 61), composed by core.py.

COLOURS ARE NAMED RAMPS. A letter is a SLOT and a step (SLOTS); a person's look names one ramp per slot (LOOK); the
funeral's black clothes are the same drawings with other ramps named (FUNERAL). Nobody's pixels change."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
import core as C
import man_c
import people_m_g as G

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(HERE, '..', 'judge', 'people_m_r1')
T, mix = C.T, C.mix

# ---- ramps --------------------------------------------------------------------------------------------------------
SLOTS = {'skin': '1234', 'hair': 'BCDEF', 'beard': '56', 'shirt': 'QRTU', 'trousers': 'GHMN', 'boots': 'WXYZ',
         'coat': 'lmnq', 'collar': 'rstu', 'hat': 'ILOPS', 'accent': 'xyv'}
_m = man_c.PAL
# a true black, a breath of navy in it: the warm outline still reads round it, and no step looks like a blue coat
_black = [mix(T('cloth', 'black', 1), T('cloth', 'navy', 1), 0.3), mix(T('cloth', 'black', 2), T('cloth', 'navy', 1), 0.35),
          mix(T('cloth', 'black', 3), T('cloth', 'navy', 1), 0.3), mix(T('cloth', 'black', 4), T('cloth', 'navy', 4), 0.3)]
RAMPS = {
    # the man's own (core.PAL['m'], man_c)
    'skin.tan': [_m[c] for c in '1234'], 'hair.brown': [_m[c] for c in 'BCDEF'], 'beard.auburn': [_m[c] for c in '56'],
    'shirt.teal': [_m[c] for c in 'QRTU'], 'jeans.faded': [_m[c] for c in 'GHMN'], 'boots.brown': [_m[c] for c in 'WXYZ'],
    'jacket.oxblood': [_m[c] for c in 'lmnq'], 'fleece.cream': [_m[c] for c in 'rstu'], 'straw': [_m[c] for c in 'ILOPS'],
    'gold': [_m[c] for c in 'xyv'],
    # Hale: pale, white-haired, in black
    'skin.pale': [T('skin', 'light', 1), T('skin', 'light', 2), T('skin', 'light', 3), T('skin', 'light', 5)],
    'hair.white': [T('hair', 'white', 1), T('hair', 'white', 2), T('hair', 'white', 3), T('hair', 'white', 4), T('hair', 'white', 5)],
    'coat.black': _black,
    'hat.black': [_black[0]] + _black,
    'trousers.black': [T('cloth', 'black', 1), T('cloth', 'black', 2), T('cloth', 'black', 3), T('cloth', 'black', 4)],
    'boots.black': [T('cloth', 'black', 1), T('cloth', 'black', 2), T('cloth', 'black', 3), T('cloth', 'black', 4)],
    'linen.white': [T('cloth', 'white', 1), T('cloth', 'white', 2), T('cloth', 'white', 4), T('cloth', 'white', 5)],
    'band.red': [T('cloth', 'red', 1), T('cloth', 'red', 2), T('cloth', 'red', 3)],
    # Hollis: the cap and the neckerchief in one true red (hand-picked: no master ramp is as saturated as today's cap), blue
    # denim, a grey plaid, hair and beard near black
    'cap.red': ['#5c1520', '#8a2427', '#b0342c', '#c9503a', '#e28a62'], 'kerchief.red': ['#8a2427', '#b0342c', '#d0573c'],
    'plaid.grey': [T('cloth', 'grey', 1), T('cloth', 'grey', 2), T('cloth', 'grey', 3), T('hair', 'grey', 4)],
    'denim.blue': [T('hair', 'blue', 1), T('hair', 'blue', 2), mix(T('hair', 'blue', 3), T('cloth', 'denim', 3), 0.4),
                   mix(T('hair', 'blue', 4), T('cloth', 'denim', 4), 0.5)],
    'hair.dark': [mix(T('hair', 'brown', 1), C.OUTLINE, 0.5), mix(T('hair', 'brown', 1), T('hair', 'black', 2), 0.35),
                  mix(T('hair', 'brown', 2), T('hair', 'black', 2), 0.35), T('hair', 'brown', 3), T('hair', 'brown', 4)],
    # Silas: sallow, dark hair going dusty, a green coat close to black, a grey scarf
    'skin.sallow': [T('skin', 'medium', 1), mix(T('skin', 'medium', 2), T('skin', 'tan', 2), 0.35), T('skin', 'medium', 3), T('skin', 'medium', 5)],
    'hair.dusty': [mix(T('hair', 'black', 1), T('hair', 'brown', 1), 0.4), mix(T('hair', 'black', 2), T('hair', 'brown', 2), 0.4),
                   mix(T('hair', 'black', 3), T('hair', 'brown', 3), 0.4), T('hair', 'black', 4), T('hair', 'grey', 4)],
    'coat.moss': [mix(mix(T('cloth', 'moss', 1), T('cloth', 'green', 1), 0.5), T('cloth', 'black', 1), 0.5),
                  mix(mix(T('cloth', 'moss', 1), T('cloth', 'green', 2), 0.5), T('cloth', 'black', 2), 0.35),
                  mix(mix(T('cloth', 'moss', 2), T('cloth', 'green', 2), 0.4), T('cloth', 'black', 2), 0.4),
                  mix(mix(T('cloth', 'moss', 3), T('cloth', 'green', 3), 0.3), T('cloth', 'black', 3), 0.4)],
    'cap.charcoal': [T('cloth', 'black', 1), T('cloth', 'black', 2), mix(T('cloth', 'black', 2), T('cloth', 'black', 3), 0.7), T('cloth', 'black', 4), T('cloth', 'grey', 3)],
    'wool.grey': [T('cloth', 'grey', 1), mix(T('cloth', 'grey', 1), T('cloth', 'grey', 2), 0.6), T('hair', 'grey', 2), T('cloth', 'grey', 4)],
    'trousers.brown': [T('cloth', 'brown', 1), mix(T('cloth', 'brown', 1), T('cloth', 'brown', 2), 0.5), T('cloth', 'brown', 2), T('cloth', 'brown', 3)],
    'boots.dark': [mix(T('wood', 'dark', 1), T('cloth', 'black', 1), 0.6), mix(T('wood', 'dark', 2), T('cloth', 'black', 1), 0.6),
                   mix(T('wood', 'dark', 3), T('cloth', 'black', 2), 0.5), mix(T('wood', 'dark', 4), T('cloth', 'black', 3), 0.5)],
    # mourning
    'fleece.black': [T('cloth', 'black', 2), T('cloth', 'grey', 1), mix(T('cloth', 'grey', 1), T('cloth', 'grey', 2), 0.7), T('hair', 'grey', 2)],
    'plaid.black': [T('cloth', 'black', 1), T('cloth', 'black', 2), T('cloth', 'grey', 1), mix(T('cloth', 'grey', 1), T('cloth', 'grey', 2), 0.7)],
    'band.black': [T('cloth', 'black', 1), T('cloth', 'black', 2), T('cloth', 'black', 3)],
    'beard.dark': [mix(T('hair', 'brown', 1), C.OUTLINE, 0.5), mix(T('hair', 'brown', 2), T('hair', 'brown', 1), 0.45)],
}
LOOK = {
    'man': {'skin': 'skin.tan', 'hair': 'hair.brown', 'beard': 'beard.auburn', 'shirt': 'shirt.teal', 'trousers': 'jeans.faded',
            'boots': 'boots.brown', 'coat': 'jacket.oxblood', 'collar': 'fleece.cream', 'hat': 'straw', 'accent': 'gold'},
    'hale': {'skin': 'skin.pale', 'hair': 'hair.white', 'beard': 'beard.auburn', 'shirt': 'linen.white', 'trousers': 'trousers.black',
             'boots': 'boots.black', 'coat': 'coat.black', 'collar': 'linen.white', 'hat': 'hat.black', 'accent': 'band.red'},
    'hollis': {'skin': 'skin.tan', 'hair': 'hair.dark', 'beard': 'beard.dark', 'shirt': 'linen.white', 'trousers': 'denim.blue',
               'boots': 'boots.brown', 'coat': 'plaid.grey', 'collar': 'linen.white', 'hat': 'cap.red', 'accent': 'kerchief.red'},
    'silas': {'skin': 'skin.sallow', 'hair': 'hair.dusty', 'beard': 'beard.dark', 'shirt': 'linen.white', 'trousers': 'trousers.brown',
              'boots': 'boots.dark', 'coat': 'coat.moss', 'collar': 'wool.grey', 'hat': 'cap.charcoal', 'accent': 'gold'},
}
# the funeral: the same drawings in mourning. Each black is its own ramp, so a coat, a collar and trousers still part
FUNERAL = {
    'man': {'coat': 'coat.black', 'collar': 'fleece.black', 'shirt': 'plaid.black', 'trousers': 'trousers.black', 'boots': 'boots.black'},
    'hale': {'accent': 'band.black'},
    'hollis': {'coat': 'plaid.black', 'trousers': 'trousers.black', 'boots': 'boots.black', 'hat': 'hat.black', 'accent': 'band.black'},
    'silas': {'coat': 'coat.black', 'collar': 'fleece.black', 'trousers': 'trousers.black', 'boots': 'boots.black', 'hat': 'hat.black'},
}


def palette(who, funeral=False):
    """a person's letters -> colours: the shared letters (the outline, the eyes), then every slot's named ramp"""
    p = dict(_m)
    look = dict(LOOK[who], **(FUNERAL[who] if funeral else {}))
    for slot, letters in SLOTS.items():
        p.update(zip(letters, RAMPS[look[slot]]))
    p['K'] = mix(T('metal', 'iron', 1), T('metal', 'iron', 2), 0.45)                      # the rims of glasses
    p['p'] = mix(p['2'], T('cloth', 'red', 2), 0.42)
    p['0'] = mix(p['2'], p['B'], 0.42)                                                             # stubble
    p['%'] = mix(mix(p['2'], T('cloth', 'red', 2), 0.42), p['6'], 0.15)
    return p


PEOPLE = ['man', 'hale', 'hollis', 'silas']                          # in the order they were drawn
MIXED = ['silas', 'man', 'hale', 'hollis']                           # the cold-read sheet's order, left to right (told to the coordinator, not in the brief)
TODAY = {'hale': 'hale', 'hollis': 'hollis', 'silas': 'silas'}                                # spr/lpc/<id>: the figure the game has now (the man is the player: no row of his own)
LPC = os.path.join(HERE, '..', '..', '..', 'spr', 'lpc')
TODAY_ROW = {'N': 8, 'W': 9, 'S': 10, 'E': 11}            # the idle rows of today's sheets, frame 0


def layers(who, f, pose='rest'):
    """pose: rest; breath (the arms, or the scarf's end where the hands are in the pockets, settle 1 px: their first row is
    kept where it was, so the shoulder does not open); blink (the lids shut)"""
    if who == 'man':
        L = man_c.layers(f, 1 if pose == 'breath' else 0)
    else:
        parts = G.GRIDS[who][f]
        L = [(rows, x, y) for x, y, rows in parts]
        if pose == 'breath' and len(parts) == 4:
            rows, x, y = L[1]
            L[1:2] = [(rows, x, y + 1), (rows[:1], x, y)]
    if pose == 'blink' and f in G.BLINK[who]:
        x, y, rows = G.BLINK[who][f]
        L = L + [(rows, x, y)]
    return L


def frame(who, f, pose='rest'):
    return C.compose(layers(who, f, pose))


# ---- drawing ------------------------------------------------------------------------------------------------------
_HER = {}


def her(f):
    """her locked idle, read only"""
    if not _HER:
        import sample
        _HER.update(sample.build('f'))
    return _HER['idle_' + f]


def lstar(h):
    r, g, b = [(v / 255 / 12.92 if v / 255 <= 0.04045 else ((v / 255 + 0.055) / 1.055) ** 2.4) for v in C.hexrgb(h)]
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    return 116 * y ** (1 / 3) - 16 if y > 0.008856 else 903.3 * y


DARK, MID, LIGHT, SKIN, SKIN2 = '#2a2530', '#7c7479', '#d9d2c6', '#dfa27c', '#b06f55'     # the concept rounds' values


def values(pal):
    """letters -> three values plus skin in two steps, by L* (33 and under dark, 66 and over light)"""
    v = {ch: (DARK if lstar(h) < 33.5 else LIGHT if lstar(h) >= 65.5 else MID) for ch, h in pal.items()}
    v.update({'3': SKIN, '4': SKIN, '2': SKIN2, '1': SKIN2, '0': SKIN2, 'w': LIGHT, 'g': LIGHT, 'i': DARK, 'j': MID})
    return v


def draw(who, f, kind='colour', pose='rest'):
    """kind: colour, values, grey, outline, funeral, funeral_grey"""
    if who == 'her':
        ch, pal = her(f), C.PAL['f']
    else:
        ch, pal = frame(who, f, pose), palette(who, kind.startswith('funeral'))
    if kind == 'outline':
        return C.render(ch, {k: DARK for k in pal})
    a = C.render(ch, values(pal) if kind == 'values' else pal)
    return C.grey(a) if kind.endswith('grey') else a


def today(who, f, grey=False):
    im = Image.open(os.path.join(LPC, TODAY[who] + '.png')).convert('RGBA')
    y = TODAY_ROW[f] * C.FH
    a = np.array(im.crop((0, y, C.FW, y + C.FH)))
    return C.grey(a) if grey else a


# ---- the critic's folder --------------------------------------------------------------------------------------------
BRIEF = '''FOUR MEN, ROUND 1, standing, in four facings. Pixel art for a farming game with a horror story, seen at 1x on a 640 x 360 screen
(shown enlarged on the player's display). Each frame is 48 x 64 px with the soles on one row; the light is top left in every facing.
Every sheet's rows or columns run S (facing us), E, N (from behind), W.

FIRST, COLD, at 1x and before anything else: cold_read_1x.png, four men in four facings.
  A. Each man in one line: who is he, how old, what does he do, what mood is he in?
  B. Anything you see that can't be meant (an animal, an object, a child, a woman, another trade, another period). At 1x a misread
     is BLOCKING: say which man, which facing, what it reads as and which px cause it.
  C. Which two are easiest to mix up, and in which facing?

THEN, man by man. They should be: the PLAYER, a farmer in his thirties (man); HALE, the pastor, old, upright, uneasy (hale); HOLLIS,
the mechanic, broad, gruff and kind (hollis); SILAS, the sexton who digs the graves, lean and tired (silas).
  <who>_1x, _4x               his four facings; for the three townsmen the row under them is the same person as the game shows him today
  <who>_values_grey_1x, _4x   the same in three values plus skin, then in grey (and today's in grey)
  <who>_head_8x               the four heads
  <who>_idle_1x, _4x          rest, breath, blink (S, E, W)
  D. Is he the same person as today, better drawn? What of him got lost?
  E. The mouth: closed and calm in values and in grey at 1x? The eyes, the brows?
  F. From behind: a man, and this man? What does the back of the head read as?
  G. Finish at 4x: outline, light, cloth, hands, boots.

TOGETHER.
  outlines_1x, _4x                shapes alone, with the woman who is the other player character: does each have his own?
  scale_on_grass_1x, _3x          all beside her on the farm's grass, by day; ..._night by moonlight: one hand, one scale?
  funeral_1x, _4x                 the same drawings in mourning: does anyone's shape or face sink into the black?

Give each man a score out of 10 and one FIRST FIX, and name the best and the weakest facing of each. Don't soften anything.
'''


def grid(rows, crop=None, pad=2, bg=(0, 0, 0, 0)):
    """rows of frames (RGBA; None leaves a gap) -> one image, on a transparent ground unless told otherwise"""
    x0, y0, x1, y1 = crop or (0, 0, C.FW, C.FH)
    w, h = x1 - x0, y1 - y0
    im = Image.new('RGBA', (pad + max(len(r) for r in rows) * (w + pad), pad + len(rows) * (h + pad)), bg)
    for j, r in enumerate(rows):
        for i, a in enumerate(r):
            if a is not None:
                im.alpha_composite(Image.fromarray(a[y0:y1, x0:x1].copy(), 'RGBA'), (pad + i * (w + pad), pad + j * (h + pad)))
    return im


def save(im, out, scales=(1, 4)):
    for s in scales:
        im.resize((im.width * s, im.height * s), Image.NEAREST).save('%s_%dx.png' % (out, s))


def on_grass(row, night=False, step=44):
    """a line of figures standing on the farm's own grass (spr/lpc/obj/tex_grass.png, read only), at the game's size"""
    w, h = step * len(row) + 12, 76
    t = np.array(Image.open(os.path.join(LPC, 'obj', 'tex_grass.png')).convert('RGB'))
    yy, xx = np.mgrid[0:h, 0:w]
    im = Image.fromarray(np.dstack([t[yy % t.shape[0], xx % t.shape[1]], np.full((h, w), 255, np.uint8)]), 'RGBA')
    for i, a in enumerate(row):
        im.alpha_composite(Image.fromarray(a, 'RGBA'), (4 + i * step, 6))
    return Image.fromarray(C.night(np.array(im)), 'RGBA') if night else im


def review(out):
    os.makedirs(out, exist_ok=True)
    p = lambda n: os.path.join(out, n)
    F = 'SENW'
    for w in PEOPLE:
        new = [draw(w, f) for f in F]
        save(grid([new] + ([[today(w, f) for f in F]] if w in TODAY else [])), p(w))
        save(grid([[draw(w, f, 'values') for f in F], [C.grey(a) for a in new]] +
                  ([[today(w, f, True) for f in F]] if w in TODAY else [])), p(w + '_values_grey'))
        save(grid([new], (0, 2, 48, 44)), p(w + '_head'), (8,))
        save(grid([[draw(w, f, pose=k) for k in ('rest', 'breath', 'blink')] for f in 'SEW']), p(w + '_idle'))
    save(grid([[draw(w, f) for w in MIXED] for f in F]), p('cold_read'))
    line = PEOPLE + ['her']
    save(grid([[draw(w, f, 'outline') for w in line] for f in F]), p('outlines'))
    save(on_grass([draw(w, 'S') for w in line]), p('scale_on_grass'), (1, 3))
    save(on_grass([draw(w, 'S') for w in line], night=True), p('scale_on_grass_night'), (1, 3))
    save(grid([[draw(w, f, 'funeral') for w in PEOPLE] for f in F]), p('funeral'))
    with open(p('brief.txt'), 'w') as fh:
        fh.write(BRIEF)


# ---- checks ---------------------------------------------------------------------------------------------------------
LIDS = {'man': (27, {'S': ((18, 21), (27, 30)), 'E': ((28, 30),), 'W': ((18, 20),)}),      # the row and the columns
        'hale': (26, {'S': ((18, 21), (27, 30)), 'E': ((28, 30),), 'W': ((18, 20),)}),
        'hollis': (27, {'S': ((18, 21), (27, 30)), 'E': ((28, 30),), 'W': ((18, 20),)}),
        'silas': (26, {'S': ((18, 21), (27, 30)), 'E': ((30, 32),), 'W': ((16, 18),)})}


def face(who, f):
    """the eyes: each lid one solid stroke, one glint with the iris's dark beside or under it"""
    ch, bad = frame(who, f), []
    y, cols = LIDS[who]
    for a, b in cols.get(f, ()):
        if set(ch[y, a:b + 1]) != {'o'}:
            bad.append('the lid on x%d-%d is not one solid stroke: %s' % (a, b, ''.join(ch[y, a:b + 1])))
        g = [(yy, x) for yy in (y + 1, y + 2) for x in range(a - 1, b + 3) if ch[yy, x] == 'g']
        if len(g) != 1:
            bad.append('%d glints under the lid on x%d-%d' % (len(g), a, b))
        elif 'i' not in (ch[g[0][0] + 1, g[0][1]], ch[g[0][0], g[0][1] - 1], ch[g[0][0], g[0][1] + 1]):
            bad.append('the glint has no dark iris beside or under it')
    return bad


# the lip's letter, its px facing S and side on, and what may touch it (the beard, the stubble; for a shaven man, skin)
MOUTH = {'man': ('%', 3, 2, '56o'), 'hollis': ('%', 3, 2, '56o'), 'silas': ('p', 4, 2, '0o'), 'hale': ('p', 5, 2, '32o')}


def mouth(who, f):
    """a closed mouth: one level row, nothing pale or hair-coloured touching it, and in a beard or stubble a lip darker than
    the shaded skin under a moustache whose ends never turn up (an open grin was the head concepts' BLOCKING fault)"""
    ch, bad, pal = frame(who, f), [], palette(who)
    lip, front, side, near = MOUTH[who]
    px = [(int(y), int(x)) for y, x in np.argwhere(ch == lip)]
    if len(px) != (front if f == 'S' else side) or len({y for y, _ in px}) != 1:
        return ['the lip is %d px on %d rows' % (len(px), len({y for y, _ in px}))]
    if not 34 <= lstar(pal[lip]) <= lstar(pal['2']) - 5:
        bad.append('the lip is L* %.0f beside shaded skin of %.0f: pale, or lost' % (lstar(pal[lip]), lstar(pal['2'])))
    by = sorted({str(ch[y + j, x + i]) for y, x in px for j in (-1, 0, 1) for i in (-1, 0, 1)} - set(near + lip + '.'))
    if by:
        bad.append('%s touches the lip: an open mouth or a moustache by accident' % by)
    if f == 'S' and who != 'hale':
        fur = near.replace('o', '')
        top = {x: min(y for y in range(30, 37) if ch[y, x] in fur) for x in range(18, 30)}         # x30 on is the jaw
        mid = min(top[x] for x in range(22, 27))
        up = [x for x in (18, 19, 20, 28, 29) if top[x] < mid]
        if up:
            bad.append('the moustache turns up at its ends (a grin), x%s' % up)
    return bad


def lone(ch, table, y1=37):
    """a head pixel whose value no neighbour shares (the eyes, the lip and the glasses left out): speckle"""
    v = np.array([[table.get(c, '') for c in r] for r in ch])
    return [(x, y, str(ch[y, x])) for y in range(y1) for x in range(C.FW) if v[y, x] and ch[y, x] not in 'wgijpKz%' and not any(
        0 <= y + j < C.FH and 0 <= x + i < C.FW and v[y + j, x + i] == v[y, x]
        for j in (-1, 0, 1) for i in (-1, 0, 1) if i or j)]


def check(folder=None):
    bad = 0

    def fail(*a):
        nonlocal bad
        bad += 1
        print('   FAIL', *a)
    print('%-8s %s' % ('her', ', '.join('%s %d tall, %d wide' % ((f,) + size(her(f))) for f in 'SENW')))
    for w in PEOPLE:
        pal = palette(w)
        for f in 'SENW':
            ch = frame(w, f)
            miss = set(ch.ravel()) - set(pal) - {'.'}
            if miss:
                fail(w, f, 'letters with no colour', miss)
            e = C.lint(ch, edge_ok=C.EDGE_OK | set('5'))
            if e:
                fail(w, f, 'a fill open to the outside', [t[1:] for t in e][:8])
            n = lone(ch, values(pal))
            if n:
                fail(w, f, 'lone px on the head', n)
            for t in face(w, f):
                fail(w, f, t)
            ys, xs = np.nonzero(ch != '.')
            if ys.max() != 61:
                fail(w, f, 'the soles are on row %d, not 61' % ys.max())
            fx = xs[ys >= 60]
            if f in 'SN' and not 22.5 <= (fx.min() + fx.max()) / 2 <= 25.5:
                fail(w, f, 'the feet stand at x %.1f, not under the anchor' % ((fx.min() + fx.max()) / 2))
        print('%-8s %s' % (w, ', '.join('%s %d tall, %d wide' % ((f,) + size(frame(w, f))) for f in 'SENW')))
    for w in PEOPLE:
        for f in 'SEW':
            for t in mouth(w, f):
                fail(w, f, t)
        for f in 'SENW':
            rest = frame(w, f)
            for k in ('breath', 'blink'):
                ch = frame(w, f, k)
                e = C.lint(ch, edge_ok=C.EDGE_OK | set('5'))
                if e or (ch[60:] != rest[60:]).any():
                    fail(w, f, k, 'open to the outside, or the feet move', [t[1:] for t in e][:8])
                d = int((ch != rest).sum())
                if (d == 0) != (k == 'blink' and f == 'N' or k == 'breath' and w == 'silas' and f == 'N'):
                    fail(w, f, k, '%d px change' % d)
    print('outlines: how far apart each pair is, the whole figure')
    line = PEOPLE + ['her']
    for f in 'SENW':
        m = {w: (frame(w, f) if w != 'her' else her(f)) != '.' for w in line}
        d = {(a, b): 100 * (1 - (m[a] & m[b]).sum() / (m[a] | m[b]).sum()) for i, a in enumerate(line) for b in line[i + 1:]}
        print('  %s ' % f + ', '.join('%s-%s %d%%' % (a, b, round(v)) for (a, b), v in d.items()))
        near = [k for k, v in d.items() if v < 15]
        if near:
            fail(f, 'two outlines under 15% apart', near)
    for w in PEOPLE:                        # the funeral is a ramp swap: the same slots, every ramp the slot's length
        for slot, name in list(LOOK[w].items()) + list(FUNERAL[w].items()):
            if len(RAMPS[name]) != len(SLOTS[slot]):
                fail(w, slot, name, 'has %d steps for %d letters' % (len(RAMPS[name]), len(SLOTS[slot])))
    folder = folder or FOLDER
    if not os.path.isdir(folder):
        print('no critic folder at', folder, '(build it with review)')
        return bad
    import filecmp
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        review(tmp)
        mine, theirs = sorted(os.listdir(tmp)), sorted(os.listdir(folder))
        diff = [n for n in mine if n not in theirs or not filecmp.cmp(os.path.join(tmp, n), os.path.join(folder, n), shallow=False)]
        extra = [n for n in theirs if n not in mine]
        if diff or extra:
            fail('the folder: different or missing %s, not ours %s' % (diff, extra))
        else:
            print('the critic folder: %d files rebuilt, all the same byte for byte' % len(mine))
    return bad


def size(ch):
    ys, xs = np.nonzero(ch != '.')
    return int(ys.max() - ys.min() + 1), int(xs.max() - xs.min() + 1)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'check':
        n = check(sys.argv[2] if len(sys.argv) > 2 else None)
        print('clean' if not n else '%d problems' % n)
        sys.exit(1 if n else 0)
    elif cmd == 'review' and len(sys.argv) > 2:
        review(sys.argv[2])
    else:
        sys.exit(__doc__)
