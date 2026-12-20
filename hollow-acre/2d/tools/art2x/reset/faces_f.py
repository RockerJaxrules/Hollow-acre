"""Her FEAR FACES and HUD HEAD (P1 B9, round 2; round 1's overlays kept below as R1 for the critic's context row): every
pixel typed by hand, in her own letters (core.body_palette: skin 1-4, lip p, blush b, sclera w, glint g, iris i j, the
outline o, the hair's D C B A). Nothing here draws or computes a pixel: each entry is an overlay (x0, y0, rows) in frame px
of her idle S frame 0 (locked/her_r21_idle_S), pasted over her locked face like grids_f's B3A_FACE_S ('.' keeps the face
under it). Her locked frames never change; a face is her idle S frame 0 with a tier's overlays on it.

What the game needs (src/fear378.js, read only):
  - the sprite's fear face (fearSprFace): tiers 1-4 over the face anchor (WD_ANC; hers, body_f.json anc[10][0], is
    [24, 27]: the face axis x24, the lash row y27); it reads a 19x15 patch at (A[0]-9, A[1]-5) = x15-33, y22-36 and
    draws it back over the frame. Tier 1 carries the glance (FEAR.glance +1 to the screen's right, -1 to its left), tier 3
    sweat (st.sweat), tier 4 the tear (st.tear, on 1 s in 3.2). Under ?sh=1 it draws nothing on a reset frame today
    (src/sh1.js), so these overlays are what it will draw there.
  - the HUD face (fearHud, fearFaceDraw): a 19x16 cut of idle S frame 0 at (A[0]-9+shake, A[1]-6) = x15-33, y21-36 (the
    shake -1/0/+1 from tier 3 on), shown at 57x48 css px (3 css px a pixel). States: the tier 0-4, the blink (0.13 s now
    and then), the glance (tier 1), the tear (tier 4) and sweat (tier 3).

Round 2 (both round 1 critics: the t3/t4 mouth a MOUSTACHE, a bar in the hair's brown under the nose; the fringe tips
stood in for brows and nothing moved; the coordinator's rulings):
  BROWS that move, clear of the hair. Her fringe's tips lie on the brow line (y25), so from tier 1 they LIFT: the tips
    and the locks' ends over each brow go to forehead skin (the skin's base, never its shadow step, which reads as hair
    beside her auburn), and the brows are drawn on that skin in the hair's deep (B), a value the fringe's edge there is
    not (the hair right over a brow's inner end is lit to D). Fear brows go up and in, never down:
      calm (her locked face)   the fringe tips, level, y25
      1 uneasy                 y25, the inner ends a row up (y24): up a touch
      2 scared                 a row up (y24), the inner ends at y23: two rows over calm; the lid raised under them
      3-4 terrified, breaking  y24, the inner ends at y23 and run a px in toward the nose (pinched)
  EYES. 1: the irises to one side (the glance), with the brows up and the mouth level it reads as unease, not a sly
    side-eye. From 2 the upper lid is RAISED (the lash a row up, y26, thick over the outer corner) so white shows over
    the iris; from 3 the iris shrinks to 2x2 (dark over light, no glint: a fixed stare) with white all round it (the
    white's corners left in lash or skin so the eye stays a rounded eye, not a box or a lens); 4 wet along the lower
    lids' outer half.
  MOUTH. Never in the outline's brown, never touching the chin. HUD tier 0 and tier 1 a level 3 px line in the lip (p);
    2 a tight 4 px line with skin-shadow corners; 3 an open mouth, a tall upside-down U (3 px at the top, 4 at the
    bottom, 2 rows) in the skin's deep plum (1, the darkest plum-red on her face) over a lip-pink lower lip (the chin's
    shadow under its right corner lifted to the base, so the dark touches nothing of the chin); 4 the U opened wider
    (4 px at the top), its corners pulled a row down in the skin's shadow (2), its lower middle the lip's warm red in a
    lower lip in the skin's light step: three rows, from under the nose to the chin's row. Her nose (y31) and her chin's
    outline (y35) leave three rows for a mouth, so the U's top row sits right under the nose (no skin row between).
  PALLOR. The blush goes from tier 2 (and from the HUD's tier 0); at 4 the cheeks drain a step paler (the skin's light
    step over the cheeks, the rosy shadow under the eyes and along the jaw lifted to the base).
  SWEAT (tier 3) a 4-row drop down the lit cheek's edge from the temple, one skin px between it and the eye. TEARS (tier
    4) streaks down each cheek from the wet lower lid's outer corner to the jaw (4 rows), a pale core (g) with a pale-blue
    edge (w) on the outer side and at the tip.
  BLINKS. The sprite's tier 0 is her locked face and blink. The HUD's tier 0 is NEUTRAL (no smile, no blush) and its
    blink, like tier 1's, is calm: a level 4 px lid line. From tier 2 a tight frightened blink: a 5 px line pressed
    shut under the tier's raised brows, the tier's mouth kept (no bunched lower lid, which read as a wince).
"""
import grids_f as _F

# the face's anchor in her idle S frame 0 (body_f.json anc[10][0]) and the game's two cuts around it
ANC = (24, 27)
HUD_CUT = (ANC[0] - 9, ANC[1] - 6, 19, 16)   # fearFaceDraw: x, y, w, h (the shake moves x by -1/+1)
SPR_CUT = (ANC[0] - 9, ANC[1] - 5, 19, 15)   # fearSprFace's patch

# ---- the forehead: the brows (B) and the lifted fringe, typed whole, x17-31. Her own rows there, for reference:
#   y22 BDDDDDCCCA3ABDD    y23 DEDDDCCA234ABDD    y24 DDCCA22344332BC    y25 CCA4DD443DDD32B
#   y26 B3444343333322B    y27 Boooo33333ooooB    (the lash at x18-21 and x27-30; the eyes' whites x19-22, x26-29)
# From tier 2 the block runs on to y27: the lash a row up (y26), its outer end dropped at (18,27) and (30,27) and thick
# over the eye's outer corner (19,27) and (29,27), white over each iris under it (y27; the inner corner left in skin, so
# the raised eye stays rounded, not a box), the lash's old drop at (18,28) and (30,28) given back to the skin (LID_FIX).
FOREHEAD = {
    1: (17, 23, """
DEDDDDCA234ABDD
DDC33B234B332BC
CC3BB34433BB32B
"""),
    2: (17, 22, """
BDDDDDCCCD3ABDD
DED33B322B43BDD
DD3BB32344BB2BC
CC343344333332B
Boooo34333ooooB
Booww33333wwooB
"""),
    3: (17, 22, """
BDDDDDDCDD3ABDD
DED33BB2BB43BDD
DD3BB32344BB2BC
CC343344333332B
Boooo34333ooooB
Booww33333wwooB
"""),
}
FOREHEAD[4] = FOREHEAD[3]
LID_FIX = [(18, 28, "3"), (30, 28, "2")]

# ---- the eyes (left x19-22, right x26-29, rows y28-30 under the lash or the raised lid's white row). The glint stays on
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
    2: [],
    3: [(19, 28, """
wiiw
wjjw
4ww3
"""), (26, 28, """
wiiw
wjjw
3ww3
""")],
    4: [(19, 28, """
wiiw
wjjw
ggw3
"""), (26, 28, """
wiiw
wjjw
3wgg
""")],
}

# ---- the mouth (her smile: corners y32 at x23 and x26, its middle y33 at x24-25; the nose at (25,31); the chin's row y34
# over its outline y35)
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
    3: [(23, 32, """
3111.
1111.
.pp33
""")],
    4: [(22, 32, """
.1111.
211112
.4pp4.
""")],
}

# ---- the cheeks: the blush gone (HUD tier 0, tiers 2-4); at 4 the pallor, a step paler over both cheeks and the jaw's
# rosy shadow lifted to the base
NOBLUSH = [(18, 31, "33"), (29, 31, "32")]
PALE = [(16, 29, """
.44..
434..
.344.
..44.
...4.
"""), (27, 30, """
...3.
444..
.4433
.33..
"""), (26, 34, "33")]

# ---- the layers the game puts over a tier: sweat (tier 3) a 4-row drop down the lit cheek's edge from the temple, the
# glint's white at its bead, one skin px (x18) between it and the eye's white (x19); the tear (tier 4) a streak from each
# wet lower lid's outer corner down the cheek and over the jaw's line, a glint-white core with the sclera's pale blue
# along its outer edge and at its tip
SWEAT = [(16, 28, """
.w
.w
wg
.w
""")]
TEAR = [(18, 31, """
wg
wg
.g
.w
"""), (29, 31, """
gw
gw
g.
w.
""")]

# ---- the blinks: hers (locked, grids_f.BLINK['S']) for the sprite's tier 0; calm (the HUD's tier 0, tier 1) a level 4 px
# lid line across each eye's lower middle; tight (tiers 2-4, over the raised lid) a 5 px line pressed shut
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
    """the overlays for one state, in paste order: the forehead (brows, lid), the eyes (or the blink), the mouth, the
    cheeks, then the layers. Tier 0 on the sprite is her locked face (and her locked blink); hud=True gives the HUD's
    neutral tier 0"""
    if t == 0:
        if not hud:
            return [BLINK] if blink else []
        return MOUTH[0] + NOBLUSH + ([BLINK_CALM] if blink else [])
    key = ('1' + ('r' if glance > 0 else 'l')) if t == 1 else t
    out = [FOREHEAD[t]]
    if t >= 2:
        out += LID_FIX
    if blink:
        out.append(BLINK_TIGHT if t >= 2 else BLINK_CALM)
    else:
        out += EYE[key]
    out += MOUTH[t]
    if t >= 2:
        out += NOBLUSH
    if t == 4:
        out += PALE
    if sweat:
        out += SWEAT
    if tear and not blink:
        out += TEAR
    return out


# the states the game shows (fear378: the sprite's st and the HUD's key), as named in the judge folder
SPRITE_STATES = [('t1_glance_r', dict(t=1, glance=1)), ('t1_glance_l', dict(t=1, glance=-1)), ('t2', dict(t=2)),
                 ('t3_sweat', dict(t=3, sweat=True)), ('t4', dict(t=4)), ('t4_tear', dict(t=4, tear=True))]
HUD_STATES = [('t0', dict(t=0, hud=True)), ('t0_blink', dict(t=0, blink=True, hud=True)),
              ('t1_glance_r', dict(t=1, glance=1)), ('t1_glance_l', dict(t=1, glance=-1)), ('t1_blink', dict(t=1, blink=True)),
              ('t2', dict(t=2)), ('t2_blink', dict(t=2, blink=True)),
              ('t3_sweat', dict(t=3, sweat=True)), ('t3_blink', dict(t=3, blink=True, sweat=True)),
              ('t4', dict(t=4)), ('t4_tear', dict(t=4, tear=True)), ('t4_blink', dict(t=4, blink=True))]


# ======== round 1 (judge/her_faces_r1), kept unchanged for the critic's context row: the brows were the fringe tips
# (darkened a step, the inner ends a px up beside the parting), the t3/t4 mouth a dark slit or gap in the outline (read
# as a moustache), 1x2 tears, the blush kept to tier 3, the tight blink a bunched lower lid (read as a wince)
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
