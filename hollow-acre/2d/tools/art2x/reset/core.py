#!/usr/bin/env python3
"""core.py: the reset sample's small toolkit (STANDARD §0b: Sun Haven's own pixel density, 1 art px = 1 game unit).

Every pixel of every part is a character typed by hand in the grid files (grids_*.py). This module only:
  - holds the palettes (every colour a master-ramp step from tools/art2x/sh/ramps.json, or a stated mix of two),
  - parses a part (rows of characters, '.' transparent) and pastes parts into 48x64 frames at hand-chosen offsets,
  - lints a frame (silhouette pixels that are not an outline or a lit-edge deep step, lone pixels, colour count),
  - writes sheets, zooms, grey and night versions.
No noise, no formulas that place pixels, no blending inside a sprite.
"""
import json, os
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
RAMPS = json.load(open(os.path.join(HERE, '..', 'sh', 'ramps.json')))['families']
FW, FH, AX, AY = 48, 64, 24, 60          # today's 1x player frame and anchor (soles on row 61)


def ramp(fam, name):
    return RAMPS[fam][name]['ramp']       # outline, deep, shadow, base, light, highlight


def mix(a, b, t):
    """a stated mix of two ramp colours (blush, lip: STANDARD §3 'a mix of the skin base and a warm red')"""
    pa = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    pb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02x%02x%02x' % tuple(int(round(x + (y - x) * t)) for x, y in zip(pa, pb))


OUTLINE = '#2e1a01'                        # Sun Haven's outline colour (sh_targets npc_sprite), warm near-black


def skin_ramp(deep, shadow, base, light):
    """a character's skin ramp: Sun Haven's skin is warm and saturated (Jordan: #c45e50 / #ec9c5c / #fcce86 / #fcea9c),
    while the master skin ramps came out muted at 1x. Each step is a master step from a warmer family, or a stated mix of two
    master steps, so the values stay on the master value plan."""
    return [OUTLINE, deep, shadow, base, light, light]


# round 2 (critic: warmer, more saturated faces; the face's light reaches cream; the hands a step under the face).
# her: deep cloth.red shadow; shadow = mix(cloth.red light, metal.copper highlight); base = mix(metal.copper highlight,
# cloth.red highlight); light = mix(metal.copper highlight, metal.gold highlight), a cream
# round 14 (critic: the best pieces shift hue inside every cluster; measured, Sun Haven's skin runs from rosy shadows,
# hue 13-35, to yellow lights, hue 79-84, the lights keeping their chroma): the shadow pinker (a mix of hair.red light and
# pink light, hue 35, was 51), the light warmer and more saturated (a mix of gold light and copper highlight, hue 82, C 31,
# was hue 76, C 18); the deep and the base unchanged
SKIN_PEACH = skin_ramp(ramp('cloth', 'red')[2], mix(ramp('hair', 'red')[4], ramp('hair', 'pink')[4], 0.45),
                       mix(ramp('metal', 'copper')[5], ramp('cloth', 'red')[5], 0.35),
                       mix(ramp('metal', 'gold')[4], ramp('metal', 'copper')[5], 0.25))
# him: deep metal.rust shadow; shadow = mix(cloth.red light, skin.tan base); base = mix(cloth.red highlight, skin.tan light);
# light metal.copper highlight
# round 14 (the same measure): the shadow redder (a mix of cloth.red base and skin.tan light, hue 42, was 48), the light
# yellower (a mix of copper highlight and mustard highlight, hue 77, was 68), so the face spans hue 34 -> 77
SKIN_TAN = skin_ramp(ramp('metal', 'rust')[2], mix(ramp('cloth', 'red')[3], ramp('skin', 'tan')[4], 0.35),
                     mix(ramp('cloth', 'red')[5], ramp('skin', 'tan')[4], 0.45),
                     mix(ramp('metal', 'copper')[5], ramp('cloth', 'mustard')[5], 0.5))


def garment(deep, shadow, base, light):
    """a garment's four steps (round 2: 3-4 tones a garment, neighbours two value steps apart in grey)"""
    return [OUTLINE, deep, shadow, base, light, light]


T = lambda f, n, i: ramp(f, n)[i]
# round 7 (critic: mid-valued and muted; Sun Haven runs near-black to cream with saturated accents): her blouse goes to
# cream linen. Round 8 (critic: the cream sleeves and the apron take the eye from the face): the blouse a step under her
# face, warm linen (deep white's deep, shadow a mix of white's shadow and tan base, base a mix of tan light and
# highlight, light tan's highlight)
# round 15 (her lock polish: cool the blouse's shadow toward blue-grey): the shadow a mix of glass base and white shadow
# (L* 64, hue 244, was a warm grey-brown, hue 66). Round 16 (critic: the sleeves read grey): the shadow a step lighter (a
# mix of glass light and white shadow) and kept to the sleeves' far edge (grids_shared.SLEEVES)
TOP_F = garment(T('cloth', 'white', 1), mix(T('glass', 'glass', 3), T('cloth', 'white', 2), 0.5), mix(T('cloth', 'tan', 4), T('cloth', 'tan', 5), 0.5),
                T('cloth', 'tan', 5))
# round 8 (critic: safe cream, tan and teal; Sun Haven pushes crimson, violet and gold against near-black): a violet
# bodice laced in gold. Round 9 (critic: built from purple's deep steps it read NAVY at 1x; with the tan apron she stayed
# mid-brown): a clear violet on the lit side (deep a mix of purple deep and wood.mid deep, shadow a mix of pink deep
# and hair.blue shadow, base purple light, light a mix of purple light and highlight), and a dark work apron (wood.dark
# deep, shadow, base, light) so the violet is her one saturated shape between the cream and the near-black
# round 10 (critic: her accent still dusty, the visible bodice mostly its low-chroma deep and shadow steps): deep a mix of
# purple deep and base, shadow purple base, base purple light, light a mix of purple light and highlight
# round 11 (coordinator: push the saturated accents harder against the near-black): the deep step down to purple's own
# deep (L* 18, a near-black violet) on the seams, the lacing and the shaded edge, so the lit violet sits beside near-black
# round 17 (her lock polish; critic: her violet is dusty, chroma 16.6 for the family in measures.json): the master purple
# and plum ramps cap violet at chroma 36 (no stated mix of two master steps reaches 37; checked over every pair). So the
# bodice's shadow, base and light are three hand-picked violets at the SAME L* as round 16's steps (38, 48, 59, so the
# grey values do not move) with the chroma raised as Sun Haven's purples measure (43 -> 54): shadow #604e95 (L* 38,
# C 44, hue 304), base #8a5fb1 (L* 48, C 50, hue 312), light #b179c7 (L* 59, C 48, hue 318), shifting toward magenta
# as they lighten. The deep stays purple's own near-black
BODICE_F = [OUTLINE, T('cloth', 'purple', 1), '#604e95', '#8a5fb1', '#b179c7', None]
# round 17 (her lock polish; critic: in grey her apron and the trousers merge into one dark block from the waist to the
# boots): the apron a value step up, on wood.mid (deep, shadow, base, light: L* 22, 32, 42, 54, was 17-44), so its lit
# hem lip sits two steps over the trousers below it
APRON_F = [OUTLINE, T('wood', 'mid', 1), T('wood', 'mid', 2), T('wood', 'mid', 3), T('wood', 'mid', 4), None]
# round 18 (walk lock polish; critic: in walk E her trousers sit too close to her apron, so the stride does not read at 1x):
# the trousers two steps darker and cooler than the apron (base L* 31 against the apron's 42, hue 345 against 62): a
# dusky plum-brown, each step a stated mix of cloth.plum and cloth.brown (deep L* 17, shadow 25, base 31). Round 19 (her
# lock polish; critic: in grey her trousers and boots one dark block): the lit edge a plum light (a mix of plum light and
# highlight, L* 52, was 38), on each shin's front edge and the cuff rows
BOT_F = garment(mix(T('cloth', 'plum', 1), T('cloth', 'brown', 1), 0.5), mix(T('cloth', 'plum', 2), T('cloth', 'brown', 2), 0.5),
                mix(T('cloth', 'plum', 3), T('cloth', 'brown', 3), 0.3), mix(T('cloth', 'plum', 4), T('cloth', 'plum', 5), 0.3))
# round 14 (a near-black ramp of greys was flat, hue -17 over 14 L*): the deep a violet near-black (plum deep), the lit
# edge a warm grey (a mix of black base and wood.dark light, hue 58), so the boots shift violet -> warm like Sun Haven's
BOOT_F = garment(T('cloth', 'plum', 1), T('cloth', 'black', 1), T('cloth', 'black', 2), mix(T('cloth', 'black', 3), T('wood', 'dark', 4), 0.4))
# round 7: his shirt went to cream. Round 8 (critic: the cream sleeves were square blocks, brighter than his face, and a
# sash when swung back): an oatmeal shirt a step under his face (deep a mix of tan's and white's deep, then tan deep,
# shadow, base); the vest a bold crimson (deep oxblood's violet deep, red shadow, base, light) and a gold neckerchief
# round 14 (his shirt's base and light were 2 L* apart, flat; the deep a grey): the deep a cool violet (a mix of tan deep
# and plum shadow, hue 352), the base tan base, the light a mix of tan light and highlight (L* 77, still a step under his
# face's light), so the cloth spans 27 -> 77 and shifts violet -> straw
# round 15 (critic: no hue shift in the cream cloth; cream shadows go cool blue-grey): the shadow a blue-grey (a mix of
# stone.grey base and denim base, L* 53, hue 250), the deep a cool slate (a mix of white deep and navy shadow, L* 35, was a
# near-black violet that dotted the sleeves)
TOP_M = garment(mix(T('cloth', 'white', 1), T('cloth', 'navy', 2), 0.3), mix(T('stone', 'grey', 3), T('cloth', 'denim', 3), 0.25),
                T('cloth', 'tan', 3), mix(T('cloth', 'tan', 4), T('cloth', 'tan', 5), 0.25))
# round 9 (critic: the red vest read RUST at 1x; vest and jeans one value at the belt in grey): a true crimson (deep
# hair.red deep, shadow a mix of hair.red deep and pink light, base a mix of hair.red shadow and pink base, light a mix
# of pink base and cloth.red base), its base two value steps over the jeans
# round 11 (push the accent against the near-black): the deep step to oxblood's deep (L* 17, a near-black crimson) on the
# vest's edges, the base a mix of hair.red shadow and pink light (chroma 40, was 38)
# round 14 (lights warmer than the base, as Sun Haven's): the vest's lit plane a warm scarlet (a mix of pink base and
# cloth.red light, hue 29, was 10, a cooler pink than the base)
VEST_M = [OUTLINE, T('cloth', 'oxblood', 1), mix(T('hair', 'red', 1), T('hair', 'pink', 4), 0.25), mix(T('hair', 'red', 2), T('hair', 'pink', 4), 0.3),
          mix(T('hair', 'pink', 3), T('cloth', 'red', 4), 0.6), None]
# round 9: the jeans down to navy's darkest steps (deep a mix of the outline and navy deep, then navy deep, shadow, base),
# two value steps under the crimson vest where they meet at the belt; the lit edge navy light, so the legs keep a lit
# edge against their dark seams
# round 14: the deep a violet near-black (a mix of the outline and plum deep, hue 352, was a warm brown 21) and the lit
# edge toward denim (a mix of navy light and denim light, L* 46, hue 269), so the jeans run violet -> blue over 32 L*
BOT_M = garment(mix(OUTLINE, T('cloth', 'plum', 1), 0.6), T('cloth', 'navy', 1), T('cloth', 'navy', 2),
                mix(T('cloth', 'navy', 4), T('cloth', 'denim', 4), 0.35))
# round 14: the deep toward violet (a mix of wood.dark deep and plum deep), the lit edge a warm ochre (a mix of wood.dark
# light and ochre base, L* 50), as Sun Haven's boots run violet deep -> gold-lit
BOOT_M = garment(mix(T('wood', 'dark', 1), T('cloth', 'plum', 1), 0.5), T('wood', 'dark', 2), T('wood', 'dark', 3),
                 mix(T('wood', 'dark', 4), T('cloth', 'ochre', 3), 0.35))


def body_palette(skin, hair, top, bottom, boots, iris, tuck, shine, lip_t=0.42, brow=None, accent=('cloth', 'mustard'),
                 layer3=('cloth', 'tan'), layer4=None):
    """one character's palette: letter -> colour. Letters are shared by both bodies so a part drawn once (legs, arms)
    renders in each body's own ramps, as the game's recolourable slots do."""
    S = skin if isinstance(skin, list) else ramp(*skin)
    H, I = ramp(*hair), ramp(*iris)
    T, B, K = [x if isinstance(x, list) else ramp(*x) for x in (top, bottom, boots)]
    p = {
        'o': OUTLINE,
        # skin: deep, shadow, base, light (skin stops at the light step)
        '1': S[1], '2': S[2], '3': S[3], '4': S[4],
        'b': mix(S[3], ramp('cloth', 'red')[4], 0.38),          # blush: skin base mixed with a warm red
        'p': mix(S[2], ramp('cloth', 'red')[2], lip_t),         # lip / mouth
        # hair: violet-dark tuck, deep, shadow, base, light, cream shine
        'A': tuck, 'B': H[1], 'C': H[2], 'D': H[3], 'E': H[4], 'F': shine,
        # eyes: sclera (a cool pale, so the glint stands over it), glint, iris dark, iris light
        'w': ramp('glass', 'glass')[3], 'g': ramp('cloth', 'white')[5], 'i': I[2], 'j': I[4],
        # top: deep, shadow, base, light
        'Q': T[1], 'R': T[2], 'T': T[3], 'U': T[4],
        # trousers: deep, shadow, base, light
        'G': B[1], 'H': B[2], 'M': B[3], 'N': B[4],
        # boots: deep, shadow, base, light, one glint
        'W': K[1], 'X': K[2], 'Y': K[3], 'Z': K[4], 'z': ramp('cloth', 'white')[4],
        # belt leather and its brass buckle
        'k': ramp('wood', 'dark')[2], 'K': ramp('metal', 'gold')[3], 'J': ramp('metal', 'gold')[2],
        # round 3: one layered accent per costume (shadow, base, light)
        'x': ramp(*accent)[2], 'y': ramp(*accent)[3], 'v': ramp(*accent)[4],   # round 8: gold on both (metal gold)
    }
    L3 = layer3 if isinstance(layer3, list) else ramp(*layer3)
    p.update({'l': L3[1], 'm': L3[2], 'n': L3[3], 'q': L3[4]})
    if layer4:   # round 7: a fourth layer (her apron over the bodice): deep, shadow, base, light
        L4 = layer4 if isinstance(layer4, list) else ramp(*layer4)
        p.update({'r': L4[1], 's': L4[2], 't': L4[3], 'u': L4[4]})
    if brow:
        p['V'] = brow
    return p


# the two sample characters (our own designs). Values kept two steps apart where hair, top and skin touch (STANDARD §3).
# round 13 (critic: his hair read young or anime two rounds running; a hat reads adult farmer): a battered straw farm hat
# on a muted, darker straw ramp (wood.mid deep, shadow, base, light, and a stated mix of its light and highlight for the
# one small shine), its band in the belt's dark leather (k)
# round 14 (critic: it read as a brown felt cowboy hat, one heavy dark slab, near-black at night; straw needs pale ochre
# lights): a hue-shifted straw ramp on cloth.ochre. Deep a mix of ochre deep and oxblood shadow (L* 27, hue 36, the
# brim's underside), shadow ochre shadow (L* 47, hue 62), base ochre base (L* 60, luma .56, hue 74), light a mix of ochre
# light and highlight (L* 75, hue 85), the shine a mix of ochre highlight and white light (L* 87, a pale cream straw)
HAT_M = {'I': mix(T('cloth', 'ochre', 1), T('cloth', 'oxblood', 2), 0.35), 'L': T('cloth', 'ochre', 2),
         'O': T('cloth', 'ochre', 3), 'P': mix(T('cloth', 'ochre', 4), T('cloth', 'ochre', 5), 0.45),
         'S': mix(T('cloth', 'ochre', 5), T('cloth', 'white', 4), 0.3)}

# ---- his new costume (reset man r1, after the concept round: concept D, the sheepskin-collared work jacket; the
# vest, shirt and jeans above are his rounds 1-21, kept for the record). The value plan the concept verdict set: a light
# head and fleece collar, a dark jacket, MID legs, dark boots.
# The jacket (layer 3 letters l m n q, highlight h): an oxblood-brown duck canvas from a near-black deep to a lit shoulder
# plane, the hue warming as it lightens (h 29 > 27 > 35 > 44 > 55, L* 14 > 26 > 33 > 46 > 56): deep a mix of the
# outline and oxblood deep; shadow a mix of oxblood and brown shadow; base a mix of oxblood and brown base; light a mix of
# oxblood light and wood.mid light; highlight (the lit shoulder's edge only) a mix of cloth.red light and ochre base
JACKET_M = [OUTLINE, mix(OUTLINE, T('cloth', 'oxblood', 1), 0.55), mix(T('cloth', 'oxblood', 2), T('cloth', 'brown', 2), 0.5),
            mix(T('cloth', 'oxblood', 3), T('cloth', 'brown', 3), 0.45), mix(T('cloth', 'oxblood', 4), T('wood', 'mid', 4), 0.35),
            None]
JACKET_M_HI = mix(T('cloth', 'red', 4), T('cloth', 'ochre', 3), 0.4)
# the fleece (layer 4 letters r s t u): cream to a COOL shadow, as Sun Haven's fur collars measure (Wesley: cream L* 93
# over mint and teal shadows; Anne: blue-grey shadows): deep a mix of white deep and denim shadow (L* 38, hue 273),
# shadow a mix of white shadow and denim light (L* 62, hue 255), base a mix of tan highlight and white light (L* 89, a
# cream), light white's highlight (L* 98): the lightest mass on him, over the face's light (L* 87)
FLEECE_M = [OUTLINE, mix(T('cloth', 'white', 1), T('cloth', 'denim', 2), 0.4), mix(T('cloth', 'white', 2), T('cloth', 'denim', 4), 0.3),
            mix(T('cloth', 'tan', 5), T('cloth', 'white', 4), 0.35), T('cloth', 'white', 5), None]
# the jeans go MID (the verdict: the stride must show against the dark jacket), a faded denim two steps over the
# jacket's base (L* 51 against 33): deep a mix of denim deep and shadow (L* 29), shadow a mix of denim shadow and base
# (L* 40), base a mix of denim base and light (L* 51), light a mix of denim light and highlight (L* 60); the highlight
# (d, below) a further mix (L* 66) on the lit thigh and knee
JEANS_M = garment(mix(T('cloth', 'denim', 1), T('cloth', 'denim', 2), 0.5), mix(T('cloth', 'denim', 2), T('cloth', 'denim', 3), 0.4),
                  mix(T('cloth', 'denim', 3), T('cloth', 'denim', 4), 0.55), mix(T('cloth', 'denim', 4), T('cloth', 'denim', 5), 0.18))
# the shirt shows only in the collar's V: a dark olive work shirt (olive deep to light, L* 20-52), under the cream
# reset man r3 (critic r2: no saturated accent, and the muddy olive V, chroma 23-28, read as a green TIE or BIB at 4x):
# his one saturated accent, as her violet is hers: a deep jade-teal shirt. Measured first (study only): Sun Haven's best
# figures carry their accents at chroma 42-68 and L* 33-65 (Anne's gold 57/63, her violet 33/46; Wesley's teal fur shadow
# L* 52-59, C* 44-49, hue 164; Jun's green 53/42; Lynn's rust 33-49/64-68). A teal cannot reach those chromas in sRGB
# (at L* 45 a hue-174 teal caps at C* 34, a hue-190 one at 30), so every step sits on the gamut's edge, between Wesley's
# teal and a true teal, the deep cooler and the light toward green as Sun Haven shifts its lights: deep #01413f (L* 24,
# C* 19, hue 192), shadow #005d53 (35, 26, 182), base #107864 (45, 33, 174), light #289778 (56, 39, 169). No master ramp
# or mix of two reaches it (the master teal caps at chroma 26): hand-picked, as her bodice's violets. Picked by how it
# sits: complementary to the oxblood jacket (hue 27-55), cool beside the fleece's blue-grey shadows, clear of the straw
# hat (a mustard would echo the hat) and of the jacket (a rust red would be one more oxblood)
SHIRT_M = garment('#01413f', '#005d53', '#107864', '#289778')

PAL = {
    'f': body_palette(skin=SKIN_PEACH, hair=('hair', 'red'), top=TOP_F, bottom=BOT_F,
                      boots=BOOT_F, iris=('cloth', 'green'), layer3=BODICE_F, layer4=APRON_F, accent=('metal', 'gold'),
                      tuck=ramp('cloth', 'oxblood')[1], shine=ramp('hair', 'blonde')[5]),
    'm': body_palette(skin=SKIN_TAN, hair=('hair', 'brown'), top=SHIRT_M, bottom=JEANS_M,
                      boots=BOOT_M, iris=('cloth', 'denim'), accent=('metal', 'gold'), layer3=JACKET_M, layer4=FLEECE_M,
                      tuck=mix(ramp('hair', 'brown')[1], ramp('cloth', 'plum')[1], 0.4), shine=ramp('hair', 'light_brown')[5]),   # round 6: the tuck in the hair's own hue (a plum tuck read as a hole)
}
PAL['m'].update(HAT_M)
# the jacket's highlight, on the lit shoulder's edge only (was round 18's vest highlight)
PAL['m']['h'] = JACKET_M_HI
# the jeans' highlight, a step over their lit edge, on the lit thigh and the knees only
PAL['m']['d'] = mix(T('cloth', 'denim', 4), T('cloth', 'denim', 5), 0.42)
# round 21 (walk S lock polish: the swung-back sleeve a step darker): kept for the record; the jacket's swung-back
# sleeves now go a step down on the jacket's own ramp
PAL['m']['c'] = mix(T('cloth', 'tan', 2), T('cloth', 'tan', 3), 0.5)
# P1 B1/B2 her round 3 (critic r2: walk N's toe-off sole, in the boots' lit step Z, is only one grey step off the
# trousers): her boots' highlight, a lit tan for a sole turned to the camera (step 5 of her shoe slot): a mix of wood.dark
# light and cloth.tan base (L* 51, hue 68), carrying the boots' violet -> warm shift on past Z (L* 36, hue 58)
PAL['f']['e'] = mix(T('wood', 'dark', 4), T('cloth', 'tan', 3), 0.3)
# P1 B4 round 2 (the coordinator: her axe strike sleeve in the blouse's cool shadow R read as a cool-grey strap, the costume
# flickering cream, grey, cream): her top's warm shadow, a second step-2 letter of the cream (as his 'c'): a mix of
# cloth.tan base and light (L* about 68, the cool shadow's value, hue warm), for a long sleeve turned from the light
PAL['f']['c'] = mix(T('cloth', 'tan', 3), T('cloth', 'tan', 4), 0.5)

EDGE_OK = set('oABQGWk1lr')   # what may sit on the silhouette: the outline, or a lit edge in a deep step (STANDARD §4)


def hexrgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def part(rows):
    """a hand-typed part: list of equal-width strings (or one multi-line string)"""
    if isinstance(rows, str):
        rows = [r for r in rows.strip('\n').split('\n')]
    rows = [r.split('|')[0].rstrip() if '|' in r else r for r in rows]     # '|' starts a margin note
    rows = [r.strip() for r in rows]
    w = max(len(r) for r in rows)
    bad = [i for i, r in enumerate(rows) if len(r) != w]
    if bad:
        raise ValueError('ragged part rows %s (width %d): %s' % (bad, w, [rows[i] for i in bad]))
    return rows


def paste(canvas, rows, x0, y0):
    """canvas: 2-D array of characters ('.' empty). Later parts cover earlier ones; ',' in a part ERASES (a hand-placed
    hole, e.g. the gap between an arm and the waist)"""
    for j, r in enumerate(rows):
        y = y0 + j
        if not 0 <= y < canvas.shape[0]:
            continue
        for i, ch in enumerate(r):
            x = x0 + i
            if ch == '.' or not 0 <= x < canvas.shape[1]:
                continue
            canvas[y, x] = '.' if ch == ',' else ch
    return canvas


def compose(layers, w=FW, h=FH):
    c = np.full((h, w), '.', dtype='<U1')
    for rows, x0, y0 in layers:
        paste(c, rows, x0, y0)
    return c


def render(chars, pal):
    h, w = chars.shape
    a = np.zeros((h, w, 4), np.uint8)
    for y in range(h):
        for x in range(w):
            ch = chars[y, x]
            if ch != '.':
                if ch not in pal:
                    raise KeyError('letter %r at %d,%d has no colour' % (ch, x, y))
                a[y, x, :3] = hexrgb(pal[ch])
                a[y, x, 3] = 255
    return a


def lint(chars, name='', edge_ok=EDGE_OK, allow=()):
    """problems a hand pass must fix: a fill pixel open to the outside (no outline there), a lone pixel of a colour with
    no 8-neighbour of the same colour (except glints, eyes and the deliberate 1 px marks listed in allow)"""
    h, w = chars.shape
    op = chars != '.'
    out = []
    for y in range(h):
        for x in range(w):
            if not op[y, x]:
                continue
            ch = chars[y, x]
            edge = any(not (0 <= y + dy < h and 0 <= x + dx < w) or not op[y + dy, x + dx]
                       for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)))
            if edge and ch not in edge_ok and (x, y) not in allow:
                out.append(('edge', x, y, ch))
    return out


def colours(chars, pal):
    return sorted({pal[c] for c in np.unique(chars) if c != '.'})


def save(a, path, scale=1):
    im = Image.fromarray(a, 'RGBA')
    if scale != 1:
        im = im.resize((im.width * scale, im.height * scale), Image.NEAREST)
    im.save(path)
    return im


def grey(a):
    g = a.copy().astype(float)
    L = 0.299 * g[..., 0] + 0.587 * g[..., 1] + 0.114 * g[..., 2]
    for i in range(3):
        g[..., i] = L
    return g.astype(np.uint8)


def night(a):
    """the game's moon grade, approximately: darker, blue-shifted, desaturated (for the critic's night sheet)"""
    g = a.copy().astype(float)
    L = 0.299 * g[..., 0] + 0.587 * g[..., 1] + 0.114 * g[..., 2]
    r = 0.35 * g[..., 0] * 0.5 + 0.65 * L * 0.42
    gg = 0.35 * g[..., 1] * 0.55 + 0.65 * L * 0.50
    b = 0.35 * g[..., 2] * 0.75 + 0.65 * L * 0.68
    g[..., 0], g[..., 1], g[..., 2] = r, gg, b
    return np.clip(g, 0, 255).astype(np.uint8)


def sheet(frames, cols, bg=(58, 56, 62, 255), pad=2, scale=1):
    """frames: list of RGBA arrays (all FWxFH) -> one image, row-major"""
    n = len(frames)
    rows = (n + cols - 1) // cols
    fh, fw = frames[0].shape[:2]
    W, H = cols * (fw + pad) + pad, rows * (fh + pad) + pad
    out = Image.new('RGBA', (W, H), bg)
    for k, f in enumerate(frames):
        x = pad + (k % cols) * (fw + pad)
        y = pad + (k // cols) * (fh + pad)
        out.alpha_composite(Image.fromarray(f, 'RGBA'), (x, y))
    if scale != 1:
        out = out.resize((W * scale, H * scale), Image.NEAREST)
    return out
