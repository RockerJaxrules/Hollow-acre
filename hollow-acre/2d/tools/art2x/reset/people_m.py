#!/usr/bin/env python3
"""people_m.py: the men, redrawn on the reset's body (P3, "the people of the first evening", artist B).

    python3 -I people_m.py check [folder]     the grids, the face and mouth rulings, the outlines apart, the ramp swaps; then the
                                              critic's folder rebuilt and compared byte for byte (default ../judge/people_m_r4)
    python3 -I people_m.py review <folder>    write the critic's folder (brief.txt included)

Who: the MAN and the townsmen drawn on his proportions (round 3's grids: people_m3_g.py; rounds 1 and 2: man_c.py, people_m_g.py). Each is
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
import people_m3_g as G3

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(HERE, '..', 'judge', 'people_m_r4')
ROUND3 = os.path.join(HERE, 'locked', 'people_m_r3')              # and round 3, as it stands in the game
T, mix = C.T, C.mix

# ---- ramps --------------------------------------------------------------------------------------------------------
SLOTS = {'skin': '1234', 'hair': 'BCDEF', 'beard': '56', 'shirt': 'QRTU', 'trousers': 'GHMN', 'boots': 'WXYZ',
         'coat': 'lmnq', 'collar': 'rstu', 'hat': 'ILOPS', 'accent': 'xyv'}
LINE = {s: v for s, v in G3.INK.items() if s != 'tool'}          # slot -> its line's two letters, the lit and the dark (people_m3_g.ink)
_m = man_c.PAL
# a true black, a breath of navy in it: the warm outline still reads round it, and no step looks like a blue coat
# (its deepest step goes down to the women's: in the grave's grey light a black that stops at L17 reads as slate)
_black = ['#1d1922', mix(T('cloth', 'black', 2), T('cloth', 'navy', 1), 0.35),
          mix(T('cloth', 'black', 3), T('cloth', 'navy', 1), 0.3), mix(T('cloth', 'black', 4), T('cloth', 'navy', 4), 0.3)]
RAMPS = {
    # the man's own (core.PAL['m'], man_c)
    'skin.tan': [_m[c] for c in '1234'], 'hair.brown': [_m[c] for c in 'BCDEF'], 'beard.auburn': [_m[c] for c in '56'],
    'shirt.teal': [_m[c] for c in 'QRTU'], 'jeans.faded': [_m[c] for c in 'GHMN'], 'boots.brown': [_m[c] for c in 'WXYZ'],
    'jacket.oxblood': [_m[c] for c in 'lmnq'], 'fleece.cream': [_m[c] for c in 'rstu'], 'straw': [_m[c] for c in 'ILOPS'],
    'gold': [_m[c] for c in 'xyv'],
    # Hale: pale, grey-haired, in black
    'skin.pale': [T('skin', 'light', 1), T('skin', 'light', 2), T('skin', 'light', 3), T('skin', 'light', 5)],
    'hair.grey': [mix(T('hair', 'grey', 1), T('hair', 'grey', 2), 0.25), T('hair', 'grey', 2), mix(T('hair', 'grey', 2), T('hair', 'grey', 3), 0.7), mix(T('hair', 'grey', 3), T('hair', 'grey', 4), 0.7), T('hair', 'grey', 4)],
    'hair.silver': ['#6b6870', '#949198', '#b9b6b8', '#d9d6d2', '#f3f0e8'],      # Hale's: white, with body
    'coat.black': _black,
    'hat.black': [_black[0]] + _black,
    'trousers.black': ['#1d1922', T('cloth', 'black', 2), T('cloth', 'black', 3), T('cloth', 'black', 4)],
    'trousers.ash': [T('cloth', 'black', 2), mix(T('cloth', 'grey', 1), T('cloth', 'black', 3), 0.3), mix(T('cloth', 'grey', 1), T('cloth', 'grey', 2), 0.5), T('cloth', 'grey', 2)],      # Hale's: a step off his coat, so his legs show
    'boots.black': ['#17151b', T('cloth', 'black', 2), T('cloth', 'black', 3), T('cloth', 'black', 4)],
    'boots.worn': [mix(a, b, 0.5) for a, b in zip((T('cloth', 'black', 1), T('cloth', 'black', 2), T('cloth', 'black', 3), T('cloth', 'black', 4)), [_m[c] for c in 'WXYZ'])],      # Hale's: old brown shoes, off his trousers
    'linen.white': [T('cloth', 'white', 1), T('cloth', 'white', 2), T('cloth', 'white', 4), T('cloth', 'white', 5)],
    'band.red': [mix(T('cloth', 'red', 1), T('cloth', 'black', 1), 0.45), mix(T('cloth', 'red', 2), T('cloth', 'black', 2), 0.45), mix(T('cloth', 'red', 3), T('cloth', 'black', 3), 0.4)],
    # Hollis: a worn oxblood cap, a red neckerchief, a grey check, charcoal-brown canvas with dull buttons; hair near black
    'cap.oxblood': ['#371618', '#55272a', mix(T('cloth', 'oxblood', 3), T('cloth', 'brown', 3), 0.3), mix(T('cloth', 'oxblood', 4), T('cloth', 'brown', 4), 0.35), mix(T('cloth', 'oxblood', 4), T('cloth', 'tan', 4), 0.45)],
    'kerchief.red': [T('cloth', 'red', 1), mix(T('cloth', 'red', 2), T('cloth', 'red', 3), 0.6), T('cloth', 'red', 4)],
    'check.grey': [T('cloth', 'grey', 1), T('cloth', 'grey', 2), T('cloth', 'grey', 3), T('hair', 'grey', 4)],
    'canvas.brown': [mix(T('cloth', 'brown', 1), T('cloth', 'black', 1), 0.4), mix(T('cloth', 'brown', 2), T('cloth', 'black', 3), 0.5),
                     mix(T('cloth', 'brown', 3), T('cloth', 'black', 4), 0.45), mix(T('cloth', 'brown', 4), T('cloth', 'grey', 3), 0.4)],
    'rag.blue': [mix(T('cloth', 'navy', 2), T('cloth', 'grey', 1), 0.5), mix(T('cloth', 'denim', 2), T('cloth', 'grey', 2), 0.45), mix(T('cloth', 'denim', 3), T('cloth', 'grey', 3), 0.5), mix(T('cloth', 'denim', 4), T('cloth', 'grey', 4), 0.5)],      # a cloth from the workshop
    'hair.dark': [mix(T('hair', 'brown', 1), T('hair', 'black', 1), 0.55), mix(T('hair', 'brown', 1), T('hair', 'black', 2), 0.35),
                  mix(T('hair', 'brown', 2), T('hair', 'black', 2), 0.35), T('hair', 'brown', 3), T('hair', 'brown', 4)],
    # Silas: sallow, dark hair going dusty, a green coat close to black, a grey scarf
    'skin.sallow': [T('skin', 'medium', 1), mix(T('skin', 'medium', 2), T('skin', 'tan', 2), 0.35), T('skin', 'medium', 3), T('skin', 'medium', 5)],
    'hair.dusty': [mix(T('hair', 'black', 1), T('hair', 'brown', 1), 0.4), mix(T('hair', 'black', 2), T('hair', 'brown', 2), 0.4),
                   mix(T('hair', 'black', 3), T('hair', 'brown', 3), 0.4), T('hair', 'black', 4), T('hair', 'grey', 4)],
    'coat.moss': [mix(mix(T('cloth', 'moss', 1), T('cloth', 'green', 1), 0.5), T('cloth', 'black', 1), 0.5),
                  mix(mix(T('cloth', 'moss', 1), T('cloth', 'green', 2), 0.5), T('cloth', 'black', 2), 0.35),
                  mix(mix(T('cloth', 'moss', 3), T('cloth', 'green', 2), 0.45), T('cloth', 'black', 3), 0.35),
                  mix(mix(T('cloth', 'moss', 4), T('cloth', 'green', 4), 0.5), T('cloth', 'black', 4), 0.15)],
    'coat.slate': [mix(T('cloth', 'navy', 1), T('cloth', 'black', 1), 0.55), mix(T('cloth', 'navy', 2), T('cloth', 'black', 2), 0.4),
                   mix(T('cloth', 'navy', 3), T('cloth', 'grey', 2), 0.7), mix(T('cloth', 'denim', 4), T('cloth', 'grey', 3), 0.75)],      # cold, never the grass's own green
    'cap.charcoal': [T('cloth', 'black', 1), T('cloth', 'black', 2), mix(T('cloth', 'black', 2), T('cloth', 'black', 3), 0.7), T('cloth', 'black', 4), T('cloth', 'grey', 3)],
    'wool.ochre': [mix(T('cloth', 'ochre', 1), T('cloth', 'brown', 1), 0.3), mix(T('cloth', 'ochre', 2), T('cloth', 'brown', 2), 0.25), mix(T('cloth', 'ochre', 3), T('cloth', 'tan', 3), 0.25), mix(T('cloth', 'ochre', 4), T('cloth', 'tan', 4), 0.3)],
    'wool.amber': ['#7a4c1c', '#a06d2a', '#cc9139', '#f0bc5c'],      # Silas's scarf: the one warm thing on him
    'wool.grey': [mix(T('cloth', 'grey', 1), T('cloth', 'grey', 2), 0.4), T('cloth', 'grey', 2), T('cloth', 'grey', 3), T('hair', 'grey', 4)],
    'trousers.brown': [mix(T('cloth', 'brown', 1), T('cloth', 'black', 2), 0.3), mix(T('cloth', 'brown', 2), T('cloth', 'grey', 1), 0.3), mix(T('cloth', 'brown', 3), T('cloth', 'grey', 1), 0.25), mix(T('cloth', 'brown', 4), T('cloth', 'grey', 2), 0.3)],      # they must hold on the grass by night
    'clay': [T('cloth', 'ochre', 1), T('cloth', 'ochre', 2), mix(T('cloth', 'ochre', 1), T('cloth', 'brown', 1), 0.5)],
    'boots.dark': [mix(T('wood', 'dark', 1), T('cloth', 'black', 1), 0.6), mix(T('wood', 'dark', 2), T('cloth', 'black', 1), 0.6),
                   mix(T('wood', 'dark', 3), T('cloth', 'black', 2), 0.5), mix(T('wood', 'dark', 4), T('cloth', 'black', 3), 0.5)],
    # mourning
    'fleece.black': [T('cloth', 'black', 1), T('cloth', 'grey', 1), mix(T('cloth', 'grey', 1), T('cloth', 'grey', 2), 0.7), T('hair', 'grey', 2)],
    'fleece.dusk': [T('cloth', 'grey', 1), mix(T('cloth', 'grey', 1), T('cloth', 'grey', 2), 0.5), mix(T('cloth', 'grey', 2), T('cloth', 'grey', 3), 0.35), T('cloth', 'grey', 4)],      # the man's collar: one lighter edge
    'canvas.black': ['#1d1922', T('cloth', 'black', 2), T('cloth', 'black', 3), mix(T('cloth', 'grey', 2), T('cloth', 'grey', 3), 0.4)],      # Hollis's bib: the same
    'plaid.dusk.black': ['#26222a', mix(T('cloth', 'black', 4), T('cloth', 'grey', 1), 0.6), mix(T('cloth', 'grey', 1), T('cloth', 'grey', 2), 0.6), mix(T('cloth', 'grey', 2), T('cloth', 'grey', 3), 0.35)],      # Hollis's sleeves in mourning: a step off his overalls, so the bent arm shows
    'plaid.black': ['#1d1922', T('cloth', 'black', 2), T('cloth', 'grey', 1), mix(T('cloth', 'grey', 1), T('cloth', 'grey', 2), 0.7)],
    'band.black': ['#1d1922', T('cloth', 'black', 2), T('cloth', 'black', 3)],
    # round 3: his beard goes with his hair, not with his jacket
    'beard.brown': [mix(T('hair', 'brown', 1), T('hair', 'brown', 2), 0.35), mix(T('hair', 'brown', 2), T('hair', 'brown', 3), 0.65)],
    'beard.dark': [mix(T('hair', 'brown', 1), T('hair', 'black', 1), 0.35), mix(T('hair', 'brown', 2), T('hair', 'brown', 1), 0.45)],
}
LOOK = {
    'man': {'skin': 'skin.tan', 'hair': 'hair.brown', 'beard': 'beard.brown', 'shirt': 'shirt.teal', 'trousers': 'jeans.faded',
            'boots': 'boots.brown', 'coat': 'jacket.oxblood', 'collar': 'fleece.cream', 'hat': 'straw', 'accent': 'gold'},
    'hale': {'skin': 'skin.pale', 'hair': 'hair.silver', 'beard': 'beard.auburn', 'shirt': 'linen.white', 'trousers': 'trousers.ash',
             'boots': 'boots.worn', 'coat': 'coat.black', 'collar': 'linen.white', 'hat': 'hat.black', 'accent': 'band.red'},
    'hollis': {'skin': 'skin.tan', 'hair': 'hair.dark', 'beard': 'beard.dark', 'shirt': 'linen.white', 'trousers': 'canvas.brown',
               'boots': 'boots.brown', 'coat': 'check.grey', 'collar': 'rag.blue', 'hat': 'cap.oxblood', 'accent': 'kerchief.red'},
    'silas': {'skin': 'skin.sallow', 'hair': 'hair.dusty', 'beard': 'beard.dark', 'shirt': 'linen.white', 'trousers': 'trousers.brown',
              'boots': 'boots.dark', 'coat': 'coat.slate', 'collar': 'wool.amber', 'hat': 'cap.charcoal', 'accent': 'clay'},
}
# the funeral: the same drawings in mourning. Each black is its own ramp, so a coat, a collar and trousers still part
FUNERAL = {
    'man': {'coat': 'coat.black', 'collar': 'fleece.dusk', 'shirt': 'plaid.black', 'trousers': 'trousers.black', 'boots': 'boots.black'},
    'hale': {'accent': 'band.black'},
    'hollis': {'coat': 'plaid.dusk.black', 'trousers': 'canvas.black', 'boots': 'boots.black', 'hat': 'hat.black', 'accent': 'band.black', 'collar': 'fleece.black'},
    'silas': {'coat': 'coat.black', 'collar': 'fleece.black', 'trousers': 'trousers.black', 'boots': 'boots.black', 'hat': 'hat.black'},
}


# each man's own eyes: the whites, the iris in two steps, the glint; and his lip
EYES = {
    'man': {'w': mix(T('cloth', 'white', 4), T('skin', 'tan', 4), 0.3)},                     # tired: the whites dimmed
    'hale': {'w': '#e9ece6', 'g': '#ffffff', 'i': '#27304a', 'j': '#6f8fb4', '7': mix(T('skin', 'light', 3), T('cloth', 'red', 4), 0.2),
             'p': mix('#c98d7c', T('skin', 'light', 2), 0.45),
             '8': mix(T('cloth', 'brown', 3), T('cloth', 'oxblood', 2), 0.35), '9': mix(T('cloth', 'brown', 4), T('cloth', 'oxblood', 4), 0.3)},   # his Bible's cover
    'hollis': {'w': '#efe9dc', 'g': '#ffffff', 'i': '#1f4a5c', 'j': '#5fa0ae', '7': mix(_m['3'], T('cloth', 'red', 4), 0.3),
               'J': T('cloth', 'grey', 3), '8': mix(T('metal', 'iron', 4), T('cloth', 'grey', 3), 0.5), '9': mix(T('metal', 'iron', 5), T('cloth', 'white', 3), 0.35)},       # and his ruddy cheeks; his spanner
    'silas': {'w': '#dcd9ca', 'g': '#e9e6d4', 'i': '#36402a', 'j': '#78894f', '7': mix(T('skin', 'medium', 3), T('cloth', 'red', 4), 0.17),
              '0': mix(mix(T('skin', 'medium', 2), T('skin', 'tan', 2), 0.35), T('hair', 'black', 2), 0.17),                       # a light stubble
              'p': mix(T('skin', 'medium', 2), T('skin', 'medium', 1), 0.6), '8': T('metal', 'iron', 3), '9': T('metal', 'iron', 4)},     # his spade
}


def line(ramp, black):
    """a fill's own outline. The weight side is one firm, warm, near-black line (L10), whatever it bounds; the lit side keeps a little
    of the fill's own colour (L19). Black cloth 14 and 7"""
    def at(h, want):
        a, b = (h, '#efe6da') if lstar(h) < want else (h, '#0c0810')
        return min((mix(a, b, t / 50) for t in range(51)), key=lambda c: abs(lstar(c) - want))
    if black:
        return [at(ramp[1], 14), '#17151b']
    return [at(mix(ramp[0], C.OUTLINE, 0.35), 19), at(mix(ramp[0], C.OUTLINE, 0.8), 10.5)]


def palette(who, funeral=False):
    """a person's letters -> colours: the shared letters (the outline, the eyes), then every slot's named ramp"""
    p = dict(_m)
    look = dict(LOOK[who], **(FUNERAL[who] if funeral else {}))
    for slot, letters in SLOTS.items():
        p.update(zip(letters, RAMPS[look[slot]]))
        p.update(zip(LINE[slot], line(RAMPS[look[slot]], '.black' in look[slot])))
    p['K'] = mix(T('metal', 'iron', 1), T('metal', 'iron', 2), 0.45)                      # the rims of glasses
    p['p'] = mix(p['2'], T('cloth', 'red', 2), 0.42)
    p['0'] = mix(p['2'], p['B'], 0.42)                                                             # stubble
    p['%'] = mix(mix(p['2'], T('cloth', 'red', 2), 0.42), p['6'], 0.15)
    p.update(EYES[who])
    p.update({'+': mix(T('metal', 'iron', 2), '#0c0810', 0.15), '-': mix(T('metal', 'iron', 1), '#0c0810', 0.35)})     # a tool's line
    return p


PEOPLE = ['man', 'hale', 'hollis', 'silas']                          # in the order they were drawn
TODAY = {'man': 'farmer', 'hale': 'hale', 'hollis': 'hollis', 'silas': 'silas'}               # spr/lpc/<id>: the figure the game draws now (the man: the player's own first look)
LPC = os.path.join(HERE, '..', '..', '..', 'spr', 'lpc')
TODAY_ROW = {'N': 8, 'W': 9, 'S': 10, 'E': 11}            # the idle rows of today's sheets, frame 0


MEN = G3.men()
SCENES = {'silas': G3.without_spade(), 'hollis': G3.without_spanner()}


def parts(who, f):
    return MEN[who][f]


def posed(parts, pose='rest', blink=None):
    """pose: rest; breath (the arms, and the book in the hand, settle 1 px: their first rows are kept where they were, so the
    shoulder does not open); blink (the lids shut)"""
    L = []
    for name, (x, y, rows) in parts:
        L += [(rows, x, y + 1), (rows[:6], x, y)] if name[:3] in ('ARM', 'BOO') and pose == 'breath' else [(rows, x, y)]
    if pose == 'blink' and blink:
        x, y, rows = blink
        L.append((rows, x, y))
    return L


def layers(who, f, pose='rest'):
    return posed(parts(who, f), pose, G3.BLINK[who].get(f))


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
        black = kind.startswith('funeral')                                                       # Silas leaves the spade at home for it
        ch, pal = C.compose(posed(SCENES[who][f], pose, G3.BLINK[who].get(f))) if black and who in SCENES else frame(who, f, pose), palette(who, black)
    if kind == 'outline':
        return C.render(ch, {k: DARK for k in pal})
    a = C.render(ch, values(pal) if kind == 'values' else pal)
    return C.grey(a) if kind.endswith('grey') else a


def today(who, f):
    im = Image.open(os.path.join(LPC, TODAY[who] + '.png')).convert('RGBA')
    y = TODAY_ROW[f] * C.FH
    return np.array(im.crop((0, y, C.FW, y + C.FH)))


# ---- the critic's folder --------------------------------------------------------------------------------------------
BRIEF = '''FOUR MEN, ROUND 4. World sprites for a farming game with a horror story, one art pixel per game unit, every pixel typed by
hand, seen at 1x on a 640 x 360 screen (shown enlarged on the player's display). Each frame is 48 x 64 px with the soles on one row; the
light is top left in every facing. Columns run S (facing us), E, N (from behind), W, unless a sheet says otherwise.

PART ONE is mixed. Each man is drawn three times by different hands or at different times, each drawing whole, in its full frame. The
order changes from sheet to sheet and nothing tells you which is which. Name a drawing by its sheet and its row (or column), counted from 1.

  1. cold_1x, before anything else (then cold_4x). Twelve figures side by side, columns 1 to 12; rows S, E, N, W. For each figure, in one
     line: who is he, how old, what is his work, what mood is he in? Name anything that can't be meant (an animal, an object, a woman, a
     child, another trade, odd or torn clothes, an open mouth, a sore): column, facing, and which px cause it. At 1x a misread is BLOCKING.
  2. Then each man. They should be: the PLAYER, a farmer in his thirties, tired, square, in a work jacket with a sheepskin collar (man);
     HALE, the pastor, old, upright and uneasy, his Bible in his hand (hale); HOLLIS, the mechanic, broad, gruff and kind (hollis);
     SILAS, the sexton who digs the graves, lean and tired (silas).
     By day Hollis carries a spanner and Silas a spade: does each name his trade at 1x?
       <who>_1x, _4x      <who>_grey_1x, _4x      <who>_values_1x, _4x      <who>_night_1x, _4x (on grass by moonlight)      <who>_head_8x
     Score every row of <who>_4x out of 10 as a world sprite at this density: one score a facing (S, E, N, W) and one overall. Which row
     would you put in the game, and what does that row still lack?
  3. The body: does he stand like someone, with his weight on a leg, or like a post? Is there air where an arm leaves the side, and
     does it read as air at 1x? Has a bent arm an elbow and a hand, or is it a loop? Do two men share a pose?
  4. The line round him: is it firm and dark enough to hold him on the grass, by day and by night, or so heavy that it shuts him in?
     Does any part dissolve?
  5. The hair, from behind above all: locks with a light of their own, or noise? What does the back of the head read as?
  6. The face, S and in profile: is it only his (brow, eyes, nose, jaw)? Does the jaw narrow to a chin, or is it as wide as the skull?
     The mouth: closed and calm at 1x?

PART TWO shows only the drawings now proposed. Finish Part One first.

  7. outlines_1x, _4x: shapes alone, with the woman who is the other player character: does each have his own?
     scale_on_grass_1x, _3x and _night: all beside her: one hand, one scale? She is finished and not judged.
  8. <who>_idle_1x, _4x: rest, breath, blink (S, E, W). Does the breath read? Is the blink a blink?
  9. walk_<who>_1x, _4x (hale, hollis, silas): standing, then the eight steps; rows S, E, N, W. Can you see both feet in every step? Does
     each walk, or slide, or hop on one leg? Do the arms, and what is in the hand, go with the step? Is it his own walk? Score each walk out of 10. ground_track shows the feet, side on, where they
     fall on the ground: a planted foot should stay between the same two lines.
 10. funeral_1x, _4x: the same drawings in mourning, men across, facings down. Does anyone's shape or face sink into the black? Can you still
     see the bib and the sheepskin collar? They leave the spade and the spanner at home for it (Silas's walk shows him without, too).
 11. sit_1x, _4x: Hollis and Silas on a chair that isn't drawn; rows S, E, N, W. Do they sit?

Give each man one FIRST FIX, name the best and the weakest facing of each, and mark anything BLOCKING. Don't soften anything.
'''

# Part One's order, sheet by sheet: n the new drawing, b the round before, t what the game draws today (the key is not in the folder)
ORDER = {'man': {'': 'bnt', '_grey': 'btn', '_values': 'ntb', '_night': 'ntb', '_head': 'nbt'},
         'hale': {'': 'tnb', '_grey': 'nbt', '_values': 'bnt', '_night': 'tnb', '_head': 'tbn'},
         'hollis': {'': 'tbn', '_grey': 'tnb', '_values': 'tbn', '_night': 'bnt', '_head': 'ntb'},
         'silas': {'': 'tnb', '_grey': 'tbn', '_values': 'btn', '_night': 'nbt', '_head': 'tbn'}}
COLD = [('hollis', 'b'), ('silas', 't'), ('hollis', 't'), ('hale', 't'), ('man', 't'), ('hale', 'n'), ('man', 'n'),
        ('silas', 'n'), ('man', 'b'), ('silas', 'b'), ('hale', 'b'), ('hollis', 'n')]


def drawing(which, who, f):
    return {'n': draw, 'b': round3, 't': today}[which](who, f)


def round3(who, f):
    i = 'SENW'.index(f)
    return np.array(Image.open(os.path.join(ROUND3, who + '.png')).convert('RGBA').crop((i * C.FW, 0, (i + 1) * C.FW, C.FH)))


def three(a):
    """any drawing in three values, by L* alone"""
    out = a.copy()
    for y, x in np.argwhere(a[..., 3] > 0):
        v = lstar('#%02x%02x%02x' % tuple(int(c) for c in a[y, x, :3]))
        out[y, x, :3] = C.hexrgb(DARK if v < 33.5 else LIGHT if v >= 65.5 else MID)
    return out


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
    import people_m_w as W
    os.makedirs(out, exist_ok=True)
    p = lambda n: os.path.join(out, n)
    F = 'SENW'
    save(grid([[drawing(k, w, f) for w, k in COLD] for f in F]), p('cold'))
    for w in PEOPLE:
        rows = lambda sheet: [[drawing(k, w, f) for f in F] for k in ORDER[w][sheet]]
        save(grid(rows('')), p(w))
        save(grid([[C.grey(a) for a in r] for r in rows('_grey')]), p(w + '_grey'))
        save(grid([[three(a) for a in r] for r in rows('_values')]), p(w + '_values'))
        dark = [on_grass(r, night=True) for r in rows('_night')]
        im = Image.new('RGBA', (dark[0].width, sum(d.height for d in dark)))
        for i, d in enumerate(dark):
            im.paste(d, (0, i * d.height))
        save(im, p(w + '_night'))
        save(grid(rows('_head'), (0, 2, 48, 44)), p(w + '_head'), (8,))
        save(grid([[draw(w, f, pose=k) for k in ('rest', 'breath', 'blink')] for f in 'SEW']), p(w + '_idle'))
    line = PEOPLE + ['her']
    save(grid([[draw(w, f, 'outline') for w in line] for f in F]), p('outlines'))
    save(on_grass([draw(w, 'S') for w in line]), p('scale_on_grass'), (1, 3))
    save(on_grass([draw(w, 'S') for w in line], night=True), p('scale_on_grass_night'), (1, 3))
    save(grid([[draw(w, f, 'funeral') for w in PEOPLE] for f in F]), p('funeral'))
    save(grid([[W.rgba(w, f, k, 'sit') for w in ('hollis', 'silas') for k in (0, 1, 3)] for f in F]), p('sit'))
    W.strip(out)
    W.track(out)
    with open(p('brief.txt'), 'w') as fh:
        fh.write(BRIEF)


# ---- checks ---------------------------------------------------------------------------------------------------------
# each man's own eyes: the lid's row (None: rims or brows instead), the eye's rows, the columns, the glints in a facing
EYE = {'man': (28, (29, 30), {'S': ((18, 21), (27, 30)), 'E': ((28, 30),), 'W': ((18, 20),)}, 1),       # lidded, one eye's glint out
       'hale': (None, (26, 27), {'S': ((18, 21), (26, 29)), 'E': ((28, 29),), 'W': ((19, 20),)}, 0),    # wide, looking past you
       'hollis': (None, (29, 30), {'S': ((20, 21), (26, 27)), 'E': ((30, 31),), 'W': ((18, 19),)}, 2),  # two dark dots
       'silas': (27, (28, 29), {'S': ((18, 21), (26, 29)), 'E': ((30, 32),), 'W': ((16, 18),)}, 0)}     # low lids


def face(who, f):
    """the eyes: a lid is one solid stroke, every eye has its dark iris, and only the glints that are his"""
    ch, bad = frame(who, f), []
    lid, (y0, y1), cols, glints = EYE[who]
    for a, b in cols.get(f, ()):
        if lid and set(ch[lid, a:b + 1]) != {'o'}:
            bad.append('the lid on x%d-%d is not one solid stroke: %s' % (a, b, ''.join(ch[lid, a:b + 1])))
        eye = ''.join(ch[y0:y1 + 1, a:b + 1].ravel())
        if eye.count('i') < 2 or set(eye) - set('wgij2'):
            bad.append('the eye on x%d-%d reads %s' % (a, b, eye))
    n = int((ch == 'g').sum())
    if cols.get(f) and n != min(glints, len(cols[f])):
        bad.append('%d glints' % n)
    return bad


def mask(a, b):
    """how far apart two men's eyes are, S: the share of px from the brows to the lower lids (16 x 6, set on the eyes' first
    row) whose L* differs by more than 12. Measured on round 1: the man, Hollis and Silas 4 to 23% (one mask, as both critics
    said); Hale, in glasses, 60 to 67%"""
    box = []
    for w in (a, b):
        y, pal = EYE[w][1][0], palette(w)
        box.append(np.array([[lstar(pal[c]) if c in pal else 0 for c in r[16:32]] for r in frame(w, 'S')[y - 4:y + 2]]))
    return 100 * float((abs(box[0] - box[1]) > 12).mean())


# the lip's letter, its px facing S and side on, and what may touch it (the beard, the stubble; for a shaven man, skin)
MOUTH = {'man': ('%', 4, 2, '56o'), 'hollis': ('%', 4, 2, '56o'), 'silas': ('p', 4, 2, '02o'), 'hale': ('p', 4, 2, '32o')}


def mouth(who, f):
    """a closed mouth: one level row, nothing pale or hair-coloured touching it, and in a beard or stubble a lip darker than
    the shaded skin under a moustache whose ends never turn up (an open grin was the head concepts' BLOCKING fault)"""
    ch, bad, pal = frame(who, f), [], palette(who)
    ch = np.where(np.isin(ch, list(INKS)), 'o', ch)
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
        fur = near.replace('o', '').replace('2', '')
        top = {x: min(y for y in range(30, 37) if ch[y, x] in fur) for x in range(18, 30)}         # x30 on is the jaw
        mid = min(top[x] for x in range(22, 27))
        up = [x for x in (18, 19, 20, 28, 29) if top[x] < mid]
        if up:
            bad.append('the moustache turns up at its ends (a grin), x%s' % up)
    return bad


INKS = set(''.join(G3.INK.values()))


def edges(ch):
    """the silhouette carries a line (any fill's own, people_m3_g.ink, or the soles') but where a shine breaks it: there a fill may meet
    the air, only upward or to the left. Returns the px open anywhere else"""
    op = np.pad(ch != '.', 1)
    out = []
    for _, x, y, c in C.lint(ch, edge_ok=INKS | {'o'}):
        right, below = op[y + 1, x + 2], op[y + 2, x + 1]
        if not (right and below) or c not in 'NMqnDECPOS234utyv':
            out.append((x, y, str(c)))
    return out


def contour(who, f):
    """how firm the line is, in per cent: the px under L16 on the weight side (open to the right or below), and under L22 on the lit one"""
    ch, pal = frame(who, f), palette(who)
    op, side = np.pad(ch != '.', 1), ([], [])
    for _, x, y, c in C.lint(ch, edge_ok=set()):
        side[bool(op[y + 1, x + 2] and op[y + 2, x + 1])].append(lstar(pal[c]))
    return 100 * np.mean(np.array(side[0]) < 16), 100 * np.mean(np.array(side[1]) < 22)


def lone(ch, table, y1=37):
    """a head pixel whose value no neighbour shares (the eyes, the lip and the glasses left out): speckle"""
    v = np.array([[table.get(c, '') for c in r] for r in ch])
    return [(x, y, str(ch[y, x])) for y in range(y1) for x in range(C.FW) if v[y, x] and ch[y, x] not in 'wgijpK%' and ch[y, x] not in INKS and not any(
        0 <= y + j < C.FH and 0 <= x + i < C.FW and v[y + j, x + i] == v[y, x]
        for j in (-1, 0, 1) for i in (-1, 0, 1) if i or j)]


def check(folder=None):
    bad, dark = 0, {}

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
            e = edges(ch)
            if e:
                fail(w, f, 'a fill open to the outside', e[:12])
            dark[w, f] = contour(w, f)
            if dark[w, f][0] < 85:
                fail(w, f, 'the line lets go on his weight side: %d%% of it is under L16' % dark[w, f][0])
            n = lone(ch, values(pal))
            if n:
                fail(w, f, 'lone px on the head', n)
            for t in face(w, f):
                fail(w, f, t)
            ys, xs = np.nonzero(ch != '.')
            if ys.max() != 61:
                fail(w, f, 'the soles are on row %d, not 61' % ys.max())
            legs = np.array([list(r) for r in dict(parts(w, f))['BODY'][2][-2:]])
            fx = np.nonzero(legs != '.')[1]                          # the boots, not a planted spade
            if f in 'SN' and not 21.5 <= (fx.min() + fx.max()) / 2 <= 26.5:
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
                e = edges(ch)
                if e or (ch[60:] != rest[60:]).any():
                    fail(w, f, k, 'open to the outside, or the feet move', e[:8])
                d = int((ch != rest).sum())
                if (d == 0) != (k == 'blink' and f == 'N'):
                    fail(w, f, k, '%d px change' % d)
    print('the line, weight side under L16 / lit side under L22:  ' + ', '.join('%s %s' % (w, ' '.join('%d/%d%%' % dark[w, f] for f in 'SENW')) for w in PEOPLE))
    print('outlines: how far apart each pair is, the whole figure')
    line = PEOPLE + ['her']
    for f in 'SENW':
        m = {w: (frame(w, f) if w != 'her' else her(f)) != '.' for w in line}
        d = {(a, b): 100 * (1 - (m[a] & m[b]).sum() / (m[a] | m[b]).sum()) for i, a in enumerate(line) for b in line[i + 1:]}
        print('  %s ' % f + ', '.join('%s-%s %d%%' % (a, b, round(v)) for (a, b), v in d.items()))
        near = [k for k, v in d.items() if v < 15]
        if near:
            fail(f, 'two outlines under 15% apart', near)
    d = {(a, b): mask(a, b) for i, a in enumerate(PEOPLE) for b in PEOPLE[i + 1:]}
    print('eyes and brows: how far apart each pair is, S  ' + ', '.join('%s-%s %d%%' % (a, b, round(v)) for (a, b), v in d.items()))
    near = [k for k, v in d.items() if v < 40]
    if near:
        fail('two men under 40% apart: one mask', near)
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
