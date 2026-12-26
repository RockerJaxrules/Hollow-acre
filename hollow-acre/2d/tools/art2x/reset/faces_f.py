"""Her FEAR FACES and HUD HEAD (P1 B9, round 4; round 3's overlays kept below as R3 for the critics' context row, round
2's as R2 and round 1's as R1): every pixel typed by hand, in her own letters (core.body_palette: skin 1-4, lip p, blush
b, sclera w, glint g, iris i j, the outline o, the hair's D C B A) and two fixed water colours (WATER: a, V). Nothing here
draws or computes a pixel: each entry is an overlay (x0, y0, rows) in frame px of her idle S frame 0
(locked/her_r21_idle_S), pasted over her locked face like grids_f's B3A_FACE_S ('.' keeps the face under it). Her locked
frames never change; a face is her idle S frame 0 with a tier's overlays on it.

What the game needs (src/fear378.js, read only):
  - the sprite's fear face (fearSprFace): tiers 1-4 over the face anchor (WD_ANC; hers, body_f.json anc[10][0], is
    [24, 27]: the face axis x24, the lash row y27); it reads a 19x15 patch at (A[0]-9, A[1]-5) = x15-33, y22-36 and
    draws it back over the frame. Tier 1 carries the glance (FEAR.glance +1 to the screen's right, -1 to its left), tier 3
    sweat (st.sweat), tier 4 the tear (st.tear, on 1 s in 3.2). Under ?sh=1 it draws nothing on a reset frame today
    (src/sh1.js), so these overlays are what it will draw there.
  - the HUD face (fearHud, fearFaceDraw): a 19x16 cut of idle S frame 0 at (A[0]-9+shake, A[1]-6) = x15-33, y21-36 (the
    shake -1/0/+1 from tier 3 on), shown at 57x48 css px (3 css px a pixel). States: the tier 0-4, the blink (0.13 s now
    and then), the glance (tier 1), the tear (tier 4) and sweat (tier 3).

Round 4 (both round 3 critics BLOCKED the t3 sweat as a hair clip, a square blue block inside the hairline; critic B the
t3-t4 brows, single dark px touching at their corners under a lifted band of forehead, a beaded, peaked, pushed-back
hairline, and the t4 box mouth, a gasp; both: t0-t2 one face at 1x on the sprite, the eyes barely changing; the
coordinator's round 4 rulings):
  THE LASH STAYS ON ITS ROW (y27) at every tier (round 3); the eye opens inside the lid.
  BROWS, each ONE unbroken 3 px stroke, never single px: its outer 2 px on one row, its inner px a row up, corner to
    corner; skin over and under every brow px; only the skin right over a brow px lifts (no band of lifted forehead),
    the fringe tips under an inner end and beside the right outer end going to skin:
      calm (her locked face)   the fringe tips on y25
      1 uneasy                 the strokes on y25 with the inner px on y24, in the hair's deep (B): up at the inner ends
      2 scared                 the same strokes in the lash's dark (o): solid, darker
      3-4 terrified, breaking  the strokes a row up (outer y24, inner y23) and a px in toward the nose, one skin-shadow px
                               between the inner ends as a crease: raised and drawn together, never one joined arch
  EYES. 1: a SOFT glance (the iris widens a px toward the look, its dark core moved there, a px of white kept on the
    far side), not a side-eye pressed into the corner. 2: her own iris under a HEAVY OUTER LID (the lash a px thicker at
    its outer end). 3-4: the heavy lid, a row of white over the iris, the iris SHRUNK to 2x2 (6 px to 4; i over j, no
    glint: a fixed stare), the lower lid's corners in the skin's shadow so the whites read apart from the skin in grey;
    never pale on three sides. 4: wet px under each iris only (a, the water's pale).
  MOUTH. Never in the outline's brown, never touching the chin's outline. HUD tier 0 and tier 1 a level 3 px line in the
    lip (p); 2 a tight 4 px line with skin-shadow corners; 3 a PRESSED grimace, quiet: clear skin under the nose (y32), a
    4 px plum line (y33), its corners dropped a row in the skin's shadow (y34); 4 a SOB, never a box: a 4 px plum top row
    under the nose (y32), lip-pink under it with a skin-shadow px a row lower outside each end (the corners drop), the
    chin's row clear. Nothing dark two rows tall at any tier.
  PALLOR (4) by draining colour, never by light: the nose tip to the skin's base, the blush gone from tier 2, no light
    step anywhere; the lip-pink only inside the open mouth.
  SWEAT (tier 3) a DROP on forehead skin at the shaded temple, never in or against the hair: a 1 px mid-blue tip over a
    2 px bead (the pale on its lit side, the mid blue on its shaded side) below the right brow's outer end and beside the
    face's shaded edge, the two hair px over and beside its tip lifted to the skin's shadow so skin is on every side of
    it, 3 px from the eye's white.
  TEARS (tier 4, quieter than round 3's): from the wet lid down each cheek to the jaw's line, a pale and a mid-blue px
    on the first row, then a 1 px mid-blue trail to the tip on the jaw; four rows with the wet row.
  BLINKS. The sprite's tier 0 is her locked face and blink. The HUD's tier 0 is NEUTRAL (no smile, no blush) and its
    blink, like tier 1's, is calm: a level 4 px lid line. Tier 2 a tight blink (a 5 px line pressed shut under the
    brows, the tier's mouth kept). From tier 3 she does NOT blink (a fixed stare): a blink there shows the open face.
"""
import grids_f as _F

# the face's anchor in her idle S frame 0 (body_f.json anc[10][0]) and the game's two cuts around it
ANC = (24, 27)
HUD_CUT = (ANC[0] - 9, ANC[1] - 6, 19, 16)   # fearFaceDraw: x, y, w, h (the shake moves x by -1/+1)
SPR_CUT = (ANC[0] - 9, ANC[1] - 5, 19, 15)   # fearSprFace's patch

# two fixed colours for water (sweat and tears), like her sclera and glint never recoloured by the skin or hair pick: a
# pale blue (lighter than her skin's base) and a mid blue (darker than it, so a drop or a streak keeps an edge in grey)
WATER = {'a': '#c8e4f4', 'V': '#6a9ccc'}

# ---- the forehead: the brows and the fringe over them, typed whole, x17-31. Her own rows there, for reference:
#   y22 BDDDDDCCCA3ABDD    y23 DEDDDCCA234ABDD    y24 DDCCA22344332BC    y25 CCA4DD443DDD32B
#   y26 B3444343333322B    y27 Boooo33333ooooB    (the lash at x18-21 and x27-30; the eyes' whites x19-22, x26-29)
# Each brow is ONE unbroken 3 px stroke: its outer 2 px on one row, its inner px a row up, corner to corner. t1 in the
# hair's deep (B), from t2 in the lash's dark (o). Only the skin right over a brow px lifts (the rest of the fringe stays
# down); the fringe tips under an inner end and beside the right outer end go to skin.
#        x 789012345678901
FOREHEAD = {
    1: (17, 23, """
DEDDD3CA234ABDD
DDC33B234B332BC
CCABB34433BB32B
"""),
    2: (17, 23, """
DEDDD3CA234ABDD
DDC33o234o332BC
CCAoo34433oo32B
"""),
    3: (17, 22, """
BDDDDD3C3A3ABDD
DEDD33o2o34ABDD
DDCCoo234oo32BC
CCA43344333332B
"""),
}
FOREHEAD[4] = FOREHEAD[3]

# ---- the eyes (left x19-22, right x26-29, rows y28-30 under the lash on y27). The glint stays on the iris's top left in
# both eyes (one light, top left). 1: a soft glance: the iris widens a px toward the look with its dark core moved there,
# a px of white kept on the far side ('r' looks to the screen's right, FEAR.glance +1; 'l' to its left). 2: her own
# iris under a HEAVY OUTER LID (the lash a px thicker at its outer end). 3-4: the lid as 2, a row of white over the iris,
# the iris shrunk to 2x2 (i over j, no glint: a fixed stare), the lower lid's corners in the skin's shadow under the
# whites (with the lash over them, the whites read apart from the skin in grey); 4 wet px under each iris only
EYE = {
    '1r': [(19, 28, """
wgjj...wgjj
wjii...wjii
.jjj...jjj.
""")],
    '1l': [(19, 28, """
gjjw...gjjw
iijw...iijw
jjj....jjj.
""")],
    2: [(19, 28, "o.........o")],
    3: [(19, 28, """
owww...wwwo
wiiw...wiiw
2jj2...2jj2
""")],
}
WET = [(20, 31, "aa.....aa")]
EYE[4] = EYE[3] + WET

# ---- the mouth (her smile: corners y32 at x23 and x26, its middle y33 at x24-25; the nose at (25,31); the chin's row
# y34 over its outline y35, the outline's corners at (19-20,34) and (28-29,34))
MOUTH = {
    0: [(23, 32, """
3..3
p...
""")],
    1: [(23, 32, """
3..3
p...
""")],
    2: [(22, 32, """
.3..3.
2pppp2
""")],
    3: [(22, 32, """
.3..3.
.1111.
2...32
""")],
    4: [(22, 32, """
.1111.
2pppp2
""")],
}

# ---- the cheeks: the blush gone (HUD tier 0, tiers 2-4); at 4 the colour drained: the nose tip to the skin's base; no
# light step
NOBLUSH = [(18, 31, "33"), (29, 31, "32")]
DRAIN = [(25, 31, "3")]

# ---- the layers the game puts over a tier: sweat (tier 3) a DROP on forehead skin at the shaded temple, a px inside the
# hairline (the two hair px over and beside its tip lifted to the skin's shadow), below the right brow's outer end and
# beside the face's shaded edge: a 1 px mid-blue tip over a 2 px bead (the pale on its lit side, the mid blue on its
# shaded side), skin on every side of it, 3 px from the eye's white; the tear (tier 4) from each wet lid down the cheek
# to the jaw's line: a pale and a mid-blue px on its first row, then a 1 px mid-blue trail to its tip on the jaw
SWEAT = [(28, 23, """
.2.
.V2
aV.
""")]
TEAR = [(19, 32, """
aV........aV
.V........V.
.V........V.
""")]

# ---- the blinks: hers (locked, grids_f.BLINK['S']) for the sprite's tier 0; calm (the HUD's tier 0, tier 1) a level 4 px
# lid line across each eye's lower middle; tight (tier 2) a 5 px line pressed shut; none from tier 3 (a fixed stare)
BLINK = _F.BLINK['S']
BLINK_CALM = (18, 27, """
3333.....3332
33333...33332
.oooo...oooo.
..33.....33..
""")
BLINK_TIGHT = (18, 26, """
3333.....3332
33333...33332
33333...33332
ooooo...ooooo
.4333...3333.
""")


def tier(t, glance=1, blink=False, sweat=False, tear=False, hud=False):
    """the overlays for one state, in paste order: the forehead (brows), the eyes (or the blink), the mouth, the cheeks,
    then the layers. Tier 0 on the sprite is her locked face (and her locked blink); hud=True gives the HUD's neutral
    tier 0. From tier 3 a blink is ignored: she stares"""
    if t == 0:
        if not hud:
            return [BLINK] if blink else []
        return MOUTH[0] + NOBLUSH + ([BLINK_CALM] if blink else [])
    key = ('1' + ('r' if glance > 0 else 'l')) if t == 1 else t
    out = [FOREHEAD[t]]
    if blink and t <= 2:
        out.append(BLINK_TIGHT if t == 2 else BLINK_CALM)
    else:
        out += EYE[key]
    out += MOUTH[t]
    if t >= 2:
        out += NOBLUSH
    if t == 4:
        out += DRAIN
    if sweat:
        out += SWEAT
    if tear and t == 4:
        out += TEAR
    return out


# the states the game shows (fear378: the sprite's st and the HUD's key), as named in the judge folder. From tier 3 the
# HUD's blink shows the open face, so it has no blink state there
SPRITE_STATES = [('t1_glance_r', dict(t=1, glance=1)), ('t1_glance_l', dict(t=1, glance=-1)), ('t2', dict(t=2)),
                 ('t3_sweat', dict(t=3, sweat=True)), ('t4', dict(t=4)), ('t4_tear', dict(t=4, tear=True))]
HUD_STATES = [('t0', dict(t=0, hud=True)), ('t0_blink', dict(t=0, blink=True, hud=True)),
              ('t1_glance_r', dict(t=1, glance=1)), ('t1_glance_l', dict(t=1, glance=-1)), ('t1_blink', dict(t=1, blink=True)),
              ('t2', dict(t=2)), ('t2_blink', dict(t=2, blink=True)),
              ('t3_sweat', dict(t=3, sweat=True)), ('t4', dict(t=4)), ('t4_tear', dict(t=4, tear=True))]


# ======== round 3 (judge/her_faces_r3), kept unchanged for the critics' context row: brows 3 px in the hair's deep on a
# lifted band of forehead (t2 a / \\ slant of single px, t3-4 a px in: read as a dotted, peaked hairline), t2 white over a
# 2x2 iris, t3 a small slit grimace, sweat a square drop on the hairline (read as a hair clip), t4 a 4x2 plum box (a gasp)
R3 = dict(
    FOREHEAD={
        1: (17, 23, "\nDEDDD3CA234ABDD\nDD333B334B332BC\nCC3BB34433BB32B\n"),
        2: (17, 22, "\nBDDDD333333ABDD\nDEDD3B333B4ABDD\nDD33B33344B32BC\nCC3B3344333B32B\n"),
        3: (17, 22, "\nBDDDD333333ABDD\nDEDD33B3B34ABDD\nDD333B323B332BC\nCC33B34433B332B\n"),
    },
    EYE={
        '1r': [(18, 28, "\n.wwgj\n..w.i\n..3.j\n"), (26, 28, "\n.wgj.\n.w.i.\n.3.j.\n")],
        '1l': [(18, 28, "\n.gjww\n.iiww\n.jj33\n"), (26, 28, "\ngjww.\niiw..\njj33.\n")],
        2: [(19, 28, "\nwwww...wwww\nwgiw...wgiw\n")],
        3: [(19, 28, "\nowww...wwwo\nwiiw...wiiw\n4jj3...3jj3\n")],
    },
    WET=[(20, 31, "aa.....aa")],
    MOUTH={
        0: [(23, 32, "\n3..3\np...\n")],
        1: [(23, 32, "\n3..3\np...\n")],
        2: [(22, 32, "\n.3..3.\n2pppp2\n")],
        3: [(22, 32, "\n.3..3.\n211112\n.2pp23\n")],
        4: [(22, 32, "\n.1111.\n.1111.\n233332\n")],
    },
    NOBLUSH=[(18, 31, "33"), (29, 31, "32")],
    DRAIN=[(25, 31, "3")],
    SWEAT=[(30, 24, "\naV\naV\n")],
    TEAR=[(19, 32, "\naV.......aV\naV.......aV\n.V........V\n")],
    BLINK_CALM=(18, 27, "\n3333.....3332\n33333...33332\n.oooo...oooo.\n..33.....33..\n"),
    BLINK_TIGHT=(18, 26, "\n3333.....3332\n33333...33332\n33333...33332\nooooo...ooooo\n.4333...3333.\n"),
)
R3['FOREHEAD'][4] = R3['FOREHEAD'][3]
R3['EYE'][4] = R3['EYE'][3] + R3['WET']


def tier_r3(t, glance=1, blink=False, sweat=False, tear=False, hud=False):
    """round 3's overlays for one state (its HUD tier 0 neutral; no blink from tier 3)"""
    if t == 0:
        if not hud:
            return [BLINK] if blink else []
        return R3['MOUTH'][0] + R3['NOBLUSH'] + ([R3['BLINK_CALM']] if blink else [])
    key = ('1' + ('r' if glance > 0 else 'l')) if t == 1 else t
    out = [R3['FOREHEAD'][t]]
    if blink and t <= 2:
        out.append(R3['BLINK_TIGHT'] if t == 2 else R3['BLINK_CALM'])
    else:
        out += R3['EYE'][key]
    out += R3['MOUTH'][t]
    if t >= 2:
        out += R3['NOBLUSH']
    if t == 4:
        out += R3['DRAIN']
    if sweat:
        out += R3['SWEAT']
    if tear and t == 4:
        out += R3['TEAR']
    return out


# ======== round 2 (judge/her_faces_r2), kept unchanged for the critics' context row: the lash raised a row from tier 2,
# brows lifted level with the inner ends a row up (on t3-4 meeting over the nose in one arch), a 2x2 iris ringed in white,
# a tall plum U on t3, sweat down the lit cheek's edge, white-cored tears, pallor by the light step, tight blinks to t4
R2 = dict(
    FOREHEAD={
        1: (17, 23, "\nDEDDDDCA234ABDD\nDDC33B234B332BC\nCC3BB34433BB32B\n"),
        2: (17, 22, "\nBDDDDDCCCD3ABDD\nDED33B322B43BDD\nDD3BB32344BB2BC\nCC343344333332B\nBoooo34333ooooB\n"
                    "Booww33333wwooB\n"),
        3: (17, 22, "\nBDDDDDDCDD3ABDD\nDED33BB2BB43BDD\nDD3BB32344BB2BC\nCC343344333332B\nBoooo34333ooooB\n"
                    "Booww33333wwooB\n"),
    },
    LID_FIX=[(18, 28, "3"), (30, 28, "2")],
    EYE={
        '1r': [(18, 28, "\n.wwgj\n..w.i\n..3.j\n"), (26, 28, "\n.wgj.\n.w.i.\n.3.j.\n")],
        '1l': [(18, 28, "\n.gjww\n.iiww\n.jj33\n"), (26, 28, "\ngjww.\niiw..\njj33.\n")],
        2: [],
        3: [(19, 28, "\nwiiw\nwjjw\n4ww3\n"), (26, 28, "\nwiiw\nwjjw\n3ww3\n")],
        4: [(19, 28, "\nwiiw\nwjjw\nggw3\n"), (26, 28, "\nwiiw\nwjjw\n3wgg\n")],
    },
    MOUTH={
        0: [(23, 32, "\n3..3\np...\n")],
        1: [(23, 32, "\n3..3\np...\n")],
        2: [(22, 32, "\n.3..3.\n2pppp2\n")],
        3: [(23, 32, "\n3111.\n1111.\n.pp33\n")],
        4: [(22, 32, "\n.1111.\n211112\n.4pp4.\n")],
    },
    NOBLUSH=[(18, 31, "33"), (29, 31, "32")],
    PALE=[(16, 29, "\n.44..\n434..\n.344.\n..44.\n...4.\n"), (27, 30, "\n...3.\n444..\n.4433\n.33..\n"), (26, 34, "33")],
    SWEAT=[(16, 28, "\n.w\n.w\nwg\n.w\n")],
    TEAR=[(18, 31, "\nwg\nwg\n.g\n.w\n"), (29, 31, "\ngw\ngw\ng.\nw.\n")],
    BLINK_CALM=(18, 27, "\n3333.....3332\n33333...33332\n.oooo...oooo.\n..33.....33..\n"),
    BLINK_TIGHT=(18, 26, "\n3333.....3332\n33333...33332\n33333...33332\nooooo...ooooo\n.4333...3333.\n"),
)
R2['FOREHEAD'][4] = R2['FOREHEAD'][3]


def tier_r2(t, glance=1, blink=False, sweat=False, tear=False, hud=False):
    """round 2's overlays for one state (its HUD tier 0 neutral, as this round's)"""
    if t == 0:
        if not hud:
            return [BLINK] if blink else []
        return R2['MOUTH'][0] + R2['NOBLUSH'] + ([R2['BLINK_CALM']] if blink else [])
    key = ('1' + ('r' if glance > 0 else 'l')) if t == 1 else t
    out = [R2['FOREHEAD'][t]]
    if t >= 2:
        out += R2['LID_FIX']
    if blink:
        out.append(R2['BLINK_TIGHT'] if t >= 2 else R2['BLINK_CALM'])
    else:
        out += R2['EYE'][key]
    out += R2['MOUTH'][t]
    if t >= 2:
        out += R2['NOBLUSH']
    if t == 4:
        out += R2['PALE']
    if sweat:
        out += R2['SWEAT']
    if tear and not blink:
        out += R2['TEAR']
    return out


# ======== round 1 (judge/her_faces_r1), kept unchanged: the brows were the fringe tips (darkened a step, the inner ends a
# px up beside the parting), the t3/t4 mouth a dark slit or gap in the outline (read as a moustache), 1x2 tears, the
# blush kept to tier 3, the tight blink a bunched lower lid (read as a wince)
R1 = dict(
    BROW={
        1: [(23, 25, "C"), (25, 25, "C")],
        2: [(21, 24, "\n..B\nBBC\n"), (25, 24, "\nB..\nCBB\n")],
        3: [(21, 24, "\n..B.\nBBB2\n"), (25, 24, "\nB..\nBBB\n")],
        4: [(20, 24, "\n...B.\nBBBB2\n"), (25, 24, "\nB...\nBBBB\n")],
    },
    EYE={
        '1r': [(18, 28, "\n.wwgj\n..w.i\n..3.j\n"), (26, 28, "\n.wgj.\n.w.i.\n.3.j.\n")],
        '1l': [(18, 28, "\n.gjww\n.iiww\n.jj33\n"), (26, 28, "\ngjww.\niiw..\njj33.\n")],
        2: [(18, 28, "\n.wwww\n3wgjw\n3wiiw\n.4jj3\n"), (26, 28, "\nwwww.\nwgjw2\nwiiw2\n3jj..\n")],
        3: [(18, 28, "\n.wwww\n3wgiw\n3wijw\n.4jj3\n"), (26, 28, "\nwwww.\nwgiw2\nwijw2\n3jj..\n")],
        4: [(18, 28, "\n.wwww\n3wgiw\n3wijw\n.ggj3\n"), (26, 28, "\nwwww.\nwgiw2\nwijw2\n3jgg3\n")],
    },
    MOUTH={
        '1r': [(21, 32, "\n..3..3..\n.....p..\n")],
        '1l': [(21, 32, "\n..3..3..\n..p.....\n")],
        2: [(21, 32, "\n..3..3..\n.2pppp2.\n")],
        3: [(21, 32, "\n..3pp3..\n.2oooo2.\n...pp...\n")],
        4: [(21, 32, "\n..3pp3..\n.poooop.\n.1poop1.\n")],
    },
    PALE={4: [(17, 30, "\n3.\n33\n"), (29, 31, "33")]},
    SWEAT=[(30, 29, "\ng\nw\nw\n")],
    TEAR=[(19, 32, "\nw\nw\n"), (29, 32, "\nw\nw\n")],
    BLINK_TIGHT=(18, 27, "\n3333333333332\n3333333333332\n33ooo333ooo32\n3o222333222o2\n"),
)


def tier_r1(t, glance=1, blink=False, sweat=False, tear=False, hud=False):
    """round 1's overlays for one state (its tier 0 was her locked face in the HUD too)"""
    if t == 0:
        return [BLINK] if blink else []
    g = ('r' if glance > 0 else 'l') if t == 1 else None
    key = '1' + g if g else t
    out = list(R1['BROW'][t])
    out += ([R1['BLINK_TIGHT']] if t >= 2 else [BLINK]) if blink else R1['EYE'][key]
    out += R1['MOUTH'][key] + R1['PALE'].get(t, [])
    if sweat:
        out += R1['SWEAT']
    if tear and not blink:
        out += R1['TEAR']
    return out
