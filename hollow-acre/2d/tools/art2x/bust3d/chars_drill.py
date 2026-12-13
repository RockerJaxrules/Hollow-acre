"""The drill variants (plan F5): a character with one kit piece swapped for the one being drilled, rendered and judged beside the
matching Sun Haven crop. A variant that passes its drill goes back into chars.py as the character itself."""


def clump_paint(s):
    import kit_clumps   # (scipy: not in Blender's Python, so imported at finish time)
    kit_clumps.paint(s)


def drill2(s):
    """hair (drill 1) then the hands (drill 2)"""
    import kit_clumps
    if s.C.get('clumps'): kit_clumps.paint(s)
    if s.C.get('buzz2d'): kit_clumps.buzz(s)
    if s.C.get('hands2d'): kit_clumps.hands2d(s)
    elif s.C.get('fingers2d'): kit_clumps.fingers2d(s)


def buzz_paint(s):
    import kit_clumps
    kit_clumps.buzz(s)


def wave(p0, p1, n=4, amp=.1, ph=0.0):
    """points from p0 to p1 with a sideways wave (head units): long hair's S-curves"""
    import math
    out = []
    for i in range(n + 1):
        t = i / n; x = p0[0] + (p1[0] - p0[0]) * t; y = p0[1] + (p1[1] - p0[1]) * t
        out.append((x + amp * math.sin(math.pi * (2 * t + ph)) * (t > 0), y))
    return out


def C(p, w, layer='mid', **k): return dict(p=p, w=w, layer=layer, **k)


def edge_locks(pts, out, n, seed=0, ln=(.22, .4), w=(.08, .13), layer='back'):
    """small locks along an outline (pts: the edge, head units), each leaving it outward and down: a broken, tapered edge"""
    import math, random
    rnd = random.Random(seed); res = []
    for i in range(n):
        t = (i + .5) / n; k = t * (len(pts) - 1); j = min(int(k), len(pts) - 2); f = k - j
        x = pts[j][0] + (pts[j + 1][0] - pts[j][0]) * f; y = pts[j][1] + (pts[j + 1][1] - pts[j][1]) * f
        L = rnd.uniform(*ln); a = math.radians(rnd.uniform(25, 60))
        dx, dy = out * math.sin(a) * L, math.cos(a) * L
        res.append(C([(x - out * .12, y - .1), (x + dx * .5, y + dy * .45), (x + dx, y + dy)], rnd.uniform(*w), layer, root=.9, taper=1.0,
                     no_shine=True, k=rnd.uniform(.85, 1.08)))
    return res


# Caitlyn: long, side-parted on the near side, a fringe swept across to the far temple, volume at the crown, waves through the lengths,
# dirty blonde turning magenta-pink below the shoulders; tips flick out
MAE_CLUMPS = [
    # back: three wide clumps behind the head and shoulders
    C([(.6, -.85), (1.12, -.4), (1.34, .5)] + wave((1.34, .5), (1.24, 3.4), 3, .16)[1:] + [(1.46, 3.9)], .42, 'back', taper=2.2, belly=.4),
    C([(.7, -.5), (.98, .2)] + wave((.98, .2), (.92, 3.7), 3, -.14)[1:] + [(.78, 4.15)], .34, 'back', taper=2.2, belly=.4, k=.8),
    C([(-.5, -.6), (-1.06, .3)] + wave((-1.06, .3), (-1.08, 3.3), 3, .14)[1:] + [(-1.3, 3.7)], .38, 'back', taper=2.2, belly=.4, k=.85),
    # the crown: from the part (near side) back over the skull, above the ear
    C([(.42, -1.08), (.9, -.95), (1.2, -.5), (1.32, -.02)], .36, root=.5),
    C([(.5, -.95), (.86, -.6), (1.04, -.18), (1.14, .12)], .26, root=.5, k=.86),
    # the top sweeping to the far side
    C([(.32, -1.2), (-.1, -1.3), (-.62, -1.08), (-1.0, -.58), (-1.12, .0)], .38, root=.5),
    C([(.3, -1.08), (-.2, -1.1), (-.68, -.8), (-1.02, -.3), (-1.08, .4)], .3, root=.5, k=.88),
    # the far curtain beside the face, down in front of the far shoulder
    C([(-.86, -.6), (-1.16, .2), (-1.2, 1.0)] + wave((-1.2, 1.0), (-1.1, 3.2), 3, .14)[1:] + [(-1.28, 3.65)], .3, 'front', taper=3.0, belly=.45),
    # the fringe: two clumps swept from the part across the forehead to the far temple, the tips pointing there
    C([(.34, -1.04), (-.1, -.86), (-.52, -.6), (-.86, -.36), (-1.04, -.18)], .3, root=.6, taper=1.8),
    C([(.42, -.96), (.16, -.7), (-.18, -.48), (-.5, -.3)], .24, root=.6, taper=1.6, k=.92),
    # the near curtain behind the ear, down in front of the near shoulder onto the chest
    C([(.88, .3), (.8, 1.0)] + wave((.8, 1.0), (.72, 3.3), 3, .14)[1:] + [(.56, 3.8)], .34, 'frontb', taper=3.0, belly=.45, root=.8),
    # breaks: one cowlick at the crown, two tips flicking out at the back
    C([(.15, -1.25), (.25, -1.48), (.48, -1.56), (.62, -1.46)], .09, root=.85, taper=1.0, no_shine=True),
    C([(1.2, -.3), (1.42, .3), (1.5, .8), (1.7, 1.0)], .17, 'back', taper=1.2, k=1.05),
    C([(1.25, .5), (1.44, 1.1), (1.46, 1.55), (1.68, 1.75)], .16, 'back', taper=1.2, k=.9),
    C([(-1.1, .3), (-1.36, .9), (-1.4, 1.3), (-1.62, 1.5)], .15, 'back', taper=1.2, k=1.0),
    # wide pointed locks along the outline (a broken edge without stray curls)
    *edge_locks([(1.2, -.75), (1.42, -.1), (1.52, .7), (1.52, 1.7)], 1, 3, seed=13, ln=(.36, .5), w=(.13, .16)),
    *edge_locks([(-1.05, -.8), (-1.3, -.2), (-1.42, .7)], -1, 2, seed=14, ln=(.34, .46), w=(.12, .15)),
]
# the shine: one 2 px band over the upper-left crown, across the clumps it meets
MAE_BAND = dict(arc=[(-.95, -.38), (-.75, -.72), (-.42, -.98), (-.02, -1.1), (.32, -1.1)], thick=2, taper=2)
# Everett: short, a full side-swept fringe from a part on the near side over the forehead toward the far brow, a messy top, short sides
PIP_CLUMPS = [
    # the back and nape, behind the head
    C([(.8, -.45), (1.12, .3), (1.02, .8)], .3, 'back', taper=1.2),
    # the crown: wide clumps from a whorl at the back of the top, down over the sides
    C([(.55, -.85), (1.05, -.6), (1.2, -.12), (1.14, .22)], .32, root=.5),
    C([(.5, -.86), (.88, -.35), (.96, .2)], .24, root=.5, k=.88),
    # the top, forward from the whorl
    C([(.55, -.92), (.1, -1.14), (-.42, -1.1), (-.86, -.8)], .32, root=.5),
    # the full fringe: three wide clumps swept from the part across the forehead toward the far brow
    C([(.12, -1.02), (-.3, -.78), (-.72, -.46), (-1.02, -.16), (-1.08, .08)], .3, root=.6, taper=1.6),
    C([(.42, -.94), (.1, -.62), (-.32, -.36), (-.66, -.1), (-.8, .02)], .3, root=.6, taper=1.6, k=1.05),
    C([(.5, -.78), (.32, -.42), (.06, -.14), (-.16, .0)], .22, root=.6, taper=1.4, k=.92),
    # short at the near side, above the ear
    C([(.62, -.62), (.78, -.22), (.76, .14)], .18, root=.7, taper=1.1, k=.9),
    # breaks: two tips flicking out at the back
    C([(1.1, -.45), (1.36, -.5), (1.46, -.28)], .1, root=.85, taper=1.0, no_shine=True),
    C([(1.06, .1), (1.3, .14), (1.38, .36)], .1, 'back', root=.85, taper=1.0, no_shine=True),
    *edge_locks([(.9, -1.0), (1.2, -.55), (1.22, .1)], 1, 3, seed=15, ln=(.3, .42), w=(.12, .15)),
    *edge_locks([(-.6, -1.12), (.0, -1.32), (.6, -1.15)], 1, 3, seed=16, ln=(.22, .3), w=(.11, .13), layer='mid'),
]
PIP_BAND = dict(arc=[(-.9, -.5), (-.6, -.8), (-.22, -.98), (.18, -1.0), (.45, -.9)], thick=2, taper=2)
PIP_SHINE = [dict(rho=1.0, w=.14, c=(.05, .05), ax=(1.0, 1.0), xmax=.5, vmin=.25)]
# Gideon: a matte buzz tight to the skull, an M hairline with the temples receding
GIDEON_BUZZ = dict(mat='buzz', hairline=[(-1.2, -.25), (-.75, -.42), (-.45, -.62), (-.2, -.5), (.1, -.62), (.35, -.4), (.6, -.1), (1.3, .3)],
                   ear_x=.62, nape_y=.75, fuzz=.35, strokes=.06, crown=(.15, -.8), lit=.6, minsz=3, tufts=dict(every=2, length=(2, 5)))
HANDS = {'mae': dict(hands=(('handL', 'armL'),), w=1.5), 'gideon': dict(w=1.9), 'pip': dict(w=1.4)}
# the hip hand: the back of the hand to the viewer, fingers down and forward over the hip, the thumb behind it
HANDS2D = {'mae': [dict(arm='armL', ang=-34, L=27, curl=8, mirror=-1, dx=-1, dy=-4, palm_w=.25, fw=.07, k=1.18, spread=1.35, fan=4, len=1.08)],
           # the hand on the far bicep (folded arms): its fingers over the sleeve, toward the elbow
           'gideon': [dict(arm='armR', ang=100, L=31, curl=16, curl_side=1, mirror=-1, dx=-4, dy=-1, palm_w=.23, fw=.068, k=1.12, spread=1.15, fan=2, len=1.15)]}
MAE_SHINE = [dict(rho=1.06, w=.15, c=(.05, .1), ax=(1.0, 1.0), xmax=.55, vmin=.25), dict(t=.6, w=.06, vmin=.25), dict(t=.3, w=.05, vmin=.3)]


def add(CHARS):
    m = CHARS['mae']
    from pal import seven, MASTER
    mats = dict(m['mats'])
    mats['hair'] = dict(mats['hair'], cols=seven(MASTER['mae_hair']))
    mats['pink'] = dict(mats['pink'], cols=seven(MASTER['mae_pink']))
    d = dict(m, hair_fn=None, pre_lines=clump_paint, mats=mats,
             clumps=dict(seed=1, gamma=1.8, thr=(.04, .2, .4, .7), deep_n=2, band=MAE_BAND, clumps=MAE_CLUMPS, shine=[dict(t=.6, w=.06, vmin=.3)], mats=('hair', 'pink'), ends=dict(y=2.05, mat='pink', amp=.1)))
    d.pop('shine', None)
    d['lines'] = dict(d['lines'], lit_outline_hair=1.0)
    CHARS['mae_d1'] = d
    p = CHARS['pip']
    mats = dict(p['mats']); mats['hair'] = dict(mats['hair'], cols=seven(MASTER['pip_hair']))
    d = dict(p, hair_fn=None, pre_lines=clump_paint, mats=mats, clumps=dict(seed=2, gamma=1.8, thr=(.04, .2, .4, .7), deep_n=2, band=PIP_BAND, clumps=PIP_CLUMPS, shine=[]))
    d.pop('shine', None)
    d['lines'] = dict(d['lines'], lit_outline_hair=1.0)
    CHARS['pip_d1'] = d
    g = CHARS['gideon']
    mats = dict(g['mats']); mats['buzz'] = dict(mats['buzz'], cols=list(mats['beard']['cols']) if isinstance(mats['beard']['cols'], list) else mats['beard']['cols'])
    lines = dict(g['lines'], rank=dict(g['lines']['rank'], buzz=0), lit_outline_hair=1.0)   # no line where the buzz meets the skin (a crisp edge reads as a cap)
    d = dict(g, hair=None, pre_lines=buzz_paint, buzz2d=GIDEON_BUZZ, mats=mats, lines=lines)
    CHARS['gideon_d1'] = d
    # drill 2, the hands: the 3D hand posed as before, its fingers drawn again in 2D
    for c in ('mae', 'pip', 'gideon'):
        CHARS[c + '_d2'] = dict(CHARS[c + '_d1'], pre_lines=drill2, hands2d=HANDS2D.get(c, []))
    # drill 4, the figure: a wider stance that fills the frame, the face narrowed by a stronger head turn
    m2 = CHARS['mae_d2']
    import kit
    H = dict(kit.HEADS['mae'])   # a narrower round face: the skull and jaw 14 % narrower, the cheeks kept full
    def nx(t, k=.86): return (t[0] * k,) + tuple(t[1:])
    H['cran'] = (H['cran'][0], nx(H['cran'][1])); H['occ'] = (H['occ'][0], nx(H['occ'][1])); H['jaw'] = (H['jaw'][0], nx(H['jaw'][1], .84))
    H['cheek'] = (nx(H['cheek'][0], .88), H['cheek'][1]); H['ear'] = (nx(H['ear'][0], .87), H['ear'][1])
    H['eyes'] = tuple(nx(e, .92) for e in H['eyes']); H['brow'] = (H['brow'][0], nx(H['brow'][1], .9))
    kit.HEADS['mae_n'] = H
    # the far hand raised to the glasses, in front of the face, its elbow out to the frame's edge
    hip = dict(m2['hip'], eL=(36, 16, -40), eR=(-36, -30, 18), wR=(36, -26, 22), fR=(.25, -.35, .9), nR=(-.2, -1, .2), curlR=(.25, .35, .25))
    CHARS['mae_d4'] = dict(m2, hip=hip, head='mae_n', head_turn=6, hands2d=[])
