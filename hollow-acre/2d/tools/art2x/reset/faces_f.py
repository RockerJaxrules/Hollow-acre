"""Her FEAR FACES and HUD HEAD (P1 B9, round 1): every pixel typed by hand, in her own letters (core.body_palette: skin
1-4, lip p, blush b, sclera w, glint g, iris i j, the outline o, the hair's deep B and shadow C). Nothing here draws or
computes a pixel: each entry is an overlay (x0, y0, rows) in frame px of her idle S frame 0 (locked/her_r21_idle_S),
pasted over her locked face like grids_f's B3A_FACE_S ('.' keeps the face under it). Her locked frames never change; a
face is her idle S frame 0 with a tier's overlays on it.

What the game needs (src/fear378.js, read only):
  - the sprite's fear face (fearSprFace): tiers 1-4 over the face anchor (WD_ANC; hers, body_f.json anc[10][0], is
    [24, 27]: the face axis x24, the lash row y27); it reads a 19x15 patch at (A[0]-9, A[1]-5) = x15-33, y22-36 and
    draws it back over the frame. Tier 1 carries the glance (FEAR.glance +1 to the screen's right, -1 to its left), tier 3
    sweat (st.sweat), tier 4 the tear (st.tear, on 1 s in 3.2). Under ?sh=1 it draws nothing on a reset frame today
    (src/sh1.js), so these overlays are what it will draw there.
  - the HUD face (fearHud, fearFaceDraw): a 19x16 cut of idle S frame 0 at (A[0]-9+shake, A[1]-6) = x15-33, y21-36 (the
    shake -1/0/+1 from tier 3 on), shown at 57x48 css px (3 css px a pixel). States: the tier 0-4, the blink (0.13 s now
    and then), the glance (tier 1), the tear (tier 4) and sweat (tier 3).
Tier 0 is her locked face as it is (the HUD cut of it frames the face from the fringe to the neck, centred on the axis):
it works as calm and is used unchanged.

The tiers (each a stronger fear than the one before at 1x; dread, never comic, never cute-shocked):
  1 uneasy: the brows' inner ends drawn in (the fringe-brows run on a px toward the nose in the hair's shadow C), the eyes
    aside (the iris against one corner, the glint still on its left), the smile gone, the mouth a flat 3 px line pulled to
    the side the eyes look
  2 scared: the brows' inner ends up a row and darker (B: the fringe tip over each eye and a px up beside the parting, a
    slant up toward the middle), the eyes wide (the upper lid held up: a row of white over the iris, the iris whole a row
    lower with its foot on the cheek row), the lips pressed into one tight 4 px line with the corners stretched (a skin
    shadow px each end), the smile gone
  3 terrified: the brows pinched (the inner ends thicker, a skin-shadow crease between them), the eyes wide with the iris
    small (glint, dark, light foot: the pupil fixed), the mouth parted in a dark 4 px slit (breathing through it) under
    the upper lip, the lower lip under it; sweat (a layer) on the shaded cheek's edge
  4 breaking: the brows long and dark from the outer fringe tip to the raised inner end (anguish), the eyes wide and wet
    (the glint's white welling along the lower lid's outer half), the mouth open over a dark gap with its corners pulled
    down (a sob), the cheeks pale (the blush drained to the skin's base); the tear (a layer) a streak down each cheek
The blink: tiers 0 and 1 her locked lids (grids_f.BLINK['S']); from tier 2 on the lids squeezed (her lids with the lower
lid bunched in the skin's shadow under each lash), the tier's brows and mouth kept.
"""
import grids_f as _F

# the face's anchor in her idle S frame 0 (body_f.json anc[10][0]) and the game's two cuts around it
ANC = (24, 27)
HUD_CUT = (ANC[0] - 9, ANC[1] - 6, 19, 16)   # fearFaceDraw: x, y, w, h (the shake moves x by -1/+1)
SPR_CUT = (ANC[0] - 9, ANC[1] - 5, 19, 15)   # fearSprFace's patch

# ---- the brows (her fringe tips at y25, x21-22 and x26-28, are her brows' outer parts; the forehead's skin between and
# above them, x23-25 y25 and x22-29 y24, takes the inner ends)
BROW = {
    1: [(23, 25, "C"), (25, 25, "C")],
    2: [(21, 24, """
..B
BBC
"""), (25, 24, """
B..
CBB
""")],
    3: [(21, 24, """
..B.
BBB2
"""), (25, 24, """
B..
BBB
""")],
    4: [(20, 24, """
...B.
BBBB2
"""), (25, 24, """
B...
BBBB
""")],
}

# ---- the eyes (left x18-22, right x26-30, from the iris's top row y28; the lash row y27 stays hers). The glint stays on
# the iris's left in both eyes (one light, top left). 'r' looks to the screen's right (FEAR.glance +1), 'l' to its left
EYE = {
    '1r': [(18, 28, """
.wwgj
..w.i
..3.j
"""), (26, 28, """
.wgj.
.w.i.
.3.j.
""")],
    '1l': [(18, 28, """
.gjww
.iiww
.jj33
"""), (26, 28, """
gjww.
iiw..
jj33.
""")],
    2: [(18, 28, """
.wwww
3wgjw
3wiiw
.4jj3
"""), (26, 28, """
wwww.
wgjw2
wiiw2
3jj..
""")],
    3: [(18, 28, """
.wwww
3wgiw
3wijw
.4jj3
"""), (26, 28, """
wwww.
wgiw2
wijw2
3jj..
""")],
    4: [(18, 28, """
.wwww
3wgiw
3wijw
.ggj3
"""), (26, 28, """
wwww.
wgiw2
wijw2
3jgg3
""")],
}

# ---- the mouth (x21-28, from y32: her smile's corners on y32 at x23 and x26, its middle on y33 at x24-25)
MOUTH = {
    '1r': [(21, 32, """
..3..3..
.....p..
""")],
    '1l': [(21, 32, """
..3..3..
..p.....
""")],
    2: [(21, 32, """
..3..3..
.2pppp2.
""")],
    3: [(21, 32, """
..3pp3..
.2oooo2.
...pp...
""")],
    4: [(21, 32, """
..3pp3..
.poooop.
.1poop1.
""")],
}

# ---- pallor at tier 4: the blush drained to the skin's base, the lit cheek's shadow lifted with it
PALE = {4: [(17, 30, """
3.
33
"""), (29, 31, "33")]}

# ---- the layers the game puts over a tier: sweat (tier 3) a 3 px drop running down the shaded cheek's edge, the
# glint's white at its top over the sclera's; the tear (tier 4) a 2 px streak in the sclera's cool white down each cheek from the eye's outer corner
SWEAT = [(30, 29, """
g
w
w
""")]
TEAR = [(19, 32, """
w
w
"""), (29, 32, """
w
w
""")]

# ---- the blink: hers (locked, grids_f.BLINK['S']) for tiers 0 and 1; from tier 2 on squeezed: her lids with the lower
# lid bunched in the skin's shadow under each lash
BLINK = _F.BLINK['S']
BLINK_TIGHT = (18, 27, """
3333333333332
3333333333332
33ooo333ooo32
3o222333222o2
""")


def tier(t, glance=1, blink=False, sweat=False, tear=False):
    """the overlays for one state, in paste order: brows, eyes (or the blink), mouth, pallor, then the layers"""
    if t == 0:
        return [BLINK] if blink else []
    g = ('r' if glance > 0 else 'l') if t == 1 else None
    key = '1' + g if g else t
    out = list(BROW[t])
    out += ([BLINK_TIGHT] if t >= 2 else [BLINK]) if blink else EYE[key]
    out += MOUTH[key] + PALE.get(t, [])
    if sweat:
        out += SWEAT
    if tear and not blink:
        out += TEAR
    return out


# the states the game shows (fear378: the sprite's st and the HUD's key), as named in the judge folder
SPRITE_STATES = [('t1_glance_r', dict(t=1, glance=1)), ('t1_glance_l', dict(t=1, glance=-1)), ('t2', dict(t=2)),
                 ('t3_sweat', dict(t=3, sweat=True)), ('t4', dict(t=4)), ('t4_tear', dict(t=4, tear=True))]
HUD_STATES = [('t0', dict(t=0)), ('t0_blink', dict(t=0, blink=True)),
              ('t1_glance_r', dict(t=1, glance=1)), ('t1_glance_l', dict(t=1, glance=-1)), ('t1_blink', dict(t=1, blink=True)),
              ('t2', dict(t=2)), ('t2_blink', dict(t=2, blink=True)),
              ('t3_sweat', dict(t=3, sweat=True)), ('t3_blink', dict(t=3, blink=True, sweat=True)),
              ('t4', dict(t=4)), ('t4_tear', dict(t=4, tear=True)), ('t4_blink', dict(t=4, blink=True))]
