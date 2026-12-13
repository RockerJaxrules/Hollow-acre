"""The drill variants (plan F5): a character with one kit piece swapped for the one being drilled, rendered and judged beside the
matching Sun Haven crop. A variant that passes its drill goes back into chars.py as the character itself."""


def clump_paint(s):
    import kit_clumps   # (scipy: not in Blender's Python, so imported at finish time)
    kit_clumps.paint(s)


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
    # back: the long mass behind the head and shoulders, clumps alternating light and dark so each reads, tips flicking out
    C([(.55, -.85), (1.12, -.4), (1.34, .5)] + wave((1.34, .5), (1.26, 3.4), 3, .18)[1:] + [(1.5, 3.9)], .32, 'back', taper=1.6),
    C([(.7, -.6), (1.0, .1)] + wave((1.0, .1), (.98, 3.7), 3, -.16)[1:] + [(.82, 4.2)], .28, 'back', taper=1.5, k=.8),
    C([(.9, -.3), (1.22, .4)] + wave((1.22, .4), (1.16, 2.6), 2, -.14)[1:] + [(1.4, 2.95)], .2, 'back', taper=1.4, k=1.05),
    C([(-.6, -.6), (-1.08, .3)] + wave((-1.08, .3), (-1.14, 3.3), 3, .16)[1:] + [(-1.36, 3.7)], .28, 'back', taper=1.5),
    C([(-.3, -.4), (-.86, .6)] + wave((-.86, .6), (-.84, 3.6), 3, -.14)[1:] + [(-.6, 4.0)], .24, 'back', taper=1.5, k=.8),
    # the crown: from the part (near side) back over the skull, above the ear
    C([(.42, -1.08), (.9, -.95), (1.2, -.48), (1.32, -.02)], .3, root=.5),
    C([(.38, -1.15), (.75, -1.14), (1.08, -.8), (1.22, -.2)], .24, root=.5, k=1.08),
    C([(.5, -.95), (.85, -.62), (1.02, -.2), (1.12, .08)], .2, root=.5, k=.85),
    # the top sweeping to the far side
    C([(.32, -1.2), (-.1, -1.3), (-.62, -1.08), (-1.0, -.58), (-1.1, .0)], .32, root=.5),
    C([(.3, -1.1), (-.2, -1.14), (-.7, -.82), (-1.02, -.28), (-1.06, .45)], .25, root=.5, k=.88),
    # the far curtain beside the face, two clumps down past the jaw
    C([(-.86, -.6), (-1.16, .2), (-1.2, 1.0)] + wave((-1.2, 1.0), (-1.1, 3.2), 3, .16)[1:] + [(-1.3, 3.65)], .25, 'front', taper=3.0, belly=.45),
    C([(-1.0, -.3), (-1.18, .5), (-1.12, 1.25)] + wave((-1.12, 1.25), (-.9, 3.0), 2, -.14)[1:] + [(-.78, 3.35)], .14, 'front', taper=2.6, belly=.45, k=1.1),
    C([(-1.04, .4), (-1.3, 1.2)] + wave((-1.3, 1.2), (-1.36, 2.8), 2, .12)[1:] + [(-1.56, 3.1)], .14, 'front', taper=2.6, belly=.45, k=.85),
    # the fringe: swept from the part across the forehead to the far temple
    C([(.3, -1.02), (-.05, -.86), (-.42, -.6), (-.72, -.2), (-.82, .22)], .25, root=.6, taper=1.6),
    C([(.36, -.98), (.12, -.68), (-.14, -.42), (-.36, -.16)], .2, root=.6, taper=1.4, k=.92),
    C([(.42, -.95), (.4, -.6), (.3, -.32)], .14, root=.7, taper=1.2, k=1.05),
    # the near curtain behind the ear, down in front of the near shoulder onto the chest
    C([(.85, .3), (.78, 1.0)] + wave((.78, 1.0), (.72, 3.3), 3, .16)[1:] + [(.56, 3.8)], .28, 'frontb', taper=3.0, belly=.45, root=.8),
    C([(.7, .5), (.6, 1.3)] + wave((.6, 1.3), (.5, 3.0), 2, -.12)[1:] + [(.34, 3.35)], .16, 'frontb', taper=2.6, belly=.45, root=.8, k=1.1),
    C([(1.0, .4), (1.02, 1.2)] + wave((1.02, 1.2), (1.06, 3.1), 3, -.16)[1:] + [(1.3, 3.5)], .22, 'frontb', taper=3.0, belly=.45, root=.8, k=.85),
    # a lock tucked behind the near ear (the ear and the star earring show)
    C([(.45, -.95), (.6, -.55), (.68, -.12)], .16, root=.7, taper=1.2),
    # flyaways that break the outline
    C([(.1, -1.22), (.32, -1.44), (.52, -1.4)], .07, root=.9, taper=1.0, no_shine=True),
    C([(.75, -1.0), (1.02, -1.02), (1.2, -.88)], .07, root=.9, taper=1.0, no_shine=True),
    C([(-.45, -1.15), (-.72, -1.32), (-.95, -1.24)], .06, root=.9, taper=1.0, no_shine=True),
    C([(1.25, -.2), (1.48, .0), (1.56, .3)], .07, 'back', root=.9, taper=1.0, no_shine=True),
    C([(-1.08, -.5), (-1.3, -.36), (-1.42, -.1)], .06, 'back', root=.9, taper=1.0, no_shine=True),
    C([(1.3, .9), (1.52, 1.2), (1.58, 1.55)], .06, 'back', root=.9, taper=1.0, no_shine=True),
    C([(-1.16, .9), (-1.38, 1.15), (-1.45, 1.5)], .06, 'back', root=.9, taper=1.0, no_shine=True),
    # short outer clumps whose tips flick out at different heights: the long hair's broken edge
    C([(1.2, -.3), (1.42, .3), (1.5, .8), (1.68, 1.0)], .14, 'back', taper=1.2, k=1.05),
    C([(1.25, .5), (1.44, 1.1), (1.46, 1.55), (1.66, 1.75)], .13, 'back', taper=1.2, k=.9),
    C([(-1.1, .2), (-1.36, .8), (-1.4, 1.25), (-1.6, 1.45)], .12, 'back', taper=1.2, k=1.05),
    C([(-1.12, 1.2), (-1.36, 1.8), (-1.36, 2.2), (-1.56, 2.45)], .12, 'back', taper=1.2, k=.9),
    *edge_locks([(1.1, -.9), (1.4, -.2), (1.5, .6), (1.5, 1.8)], 1, 4, seed=3),
    *edge_locks([(-1.0, -.9), (-1.3, -.2), (-1.42, .6), (-1.5, 1.8)], -1, 4, seed=4),
    # hooks: thin locks that leave the mass and curl back, the reference's broken outline (gaps of ground between lock and mass)
    C([(.15, -1.25), (.25, -1.48), (.48, -1.56), (.62, -1.46)], .07, root=.85, taper=1.0, no_shine=True),
    C([(1.32, -.45), (1.56, -.42), (1.68, -.2), (1.6, .0)], .065, 'back', root=.85, taper=1.0, no_shine=True),
    C([(-1.22, -.55), (-1.46, -.52), (-1.56, -.3), (-1.48, -.1)], .065, 'back', root=.85, taper=1.0, no_shine=True),
    C([(-1.4, .55), (-1.72, .7), (-1.8, .98), (-1.68, 1.18)], .06, 'front', root=.85, taper=1.0, no_shine=True),
]
# Everett: short, a full side-swept fringe from a part on the near side over the forehead toward the far brow, a messy top, short sides
PIP_CLUMPS = [
    # the back and nape, behind the head
    C([(.85, -.4), (1.12, .3), (1.02, .78)], .26, 'back', taper=1.2),
    C([(.55, -.6), (.95, .2), (.8, .7)], .2, 'back', taper=1.2, k=.8),
    # the crown: clumps from a whorl at the back of the top, back and down over the sides
    C([(.55, -.85), (1.05, -.6), (1.2, -.12), (1.14, .2)], .26, root=.5),
    C([(.58, -.88), (.98, -1.0), (1.22, -.72)], .2, root=.5, k=1.06),
    C([(.5, -.86), (.88, -.35), (.96, .2)], .2, root=.5, k=.88),
    # the top, forward from the whorl
    C([(.55, -.92), (.1, -1.28), (-.4, -1.22), (-.82, -.9)], .3, root=.5),
    C([(.5, -.8), (.0, -1.06), (-.55, -.96), (-.96, -.6), (-1.06, -.22)], .27, root=.5, k=.9),
    # the full fringe, swept from the part on the near side across the forehead to the far brow
    C([(.1, -1.0), (-.3, -.76), (-.7, -.46), (-1.0, -.18), (-1.06, .08)], .24, root=.6, taper=1.4),
    C([(.4, -.92), (.1, -.62), (-.3, -.36), (-.64, -.1), (-.8, .02)], .26, root=.6, taper=1.5, k=1.05),
    C([(.46, -.76), (.3, -.42), (.06, -.14), (-.16, .0)], .2, root=.6, taper=1.4, k=.92),
    C([(.52, -.7), (.5, -.36), (.36, -.06)], .14, root=.7, taper=1.2),
    # short at the near side, above the ear
    C([(.62, -.62), (.78, -.22), (.76, .14)], .14, root=.7, taper=1.1, k=.9),
    # breaks: a cowlick at the crown, a tip flicking out at the back, small locks along the top
    C([(.68, -1.0), (.82, -1.28), (1.06, -1.34), (1.16, -1.2)], .07, root=.85, taper=1.0, no_shine=True),
    C([(1.14, -.4), (1.38, -.48), (1.48, -.28)], .07, root=.85, taper=1.0, no_shine=True),
    C([(-.86, -.82), (-1.12, -.88), (-1.26, -.7)], .065, root=.85, taper=1.0, no_shine=True),
    C([(1.1, .05), (1.34, .1), (1.42, .32)], .065, 'back', root=.85, taper=1.0, no_shine=True),
    C([(1.0, .5), (1.24, .62), (1.28, .86)], .06, 'back', root=.85, taper=1.0, no_shine=True),
    C([(-.98, -.42), (-1.24, -.4), (-1.34, -.2)], .06, root=.85, taper=1.0, no_shine=True),
    C([(.2, -1.2), (.28, -1.46), (.5, -1.52)], .065, root=.85, taper=1.0, no_shine=True),
    C([(-.5, -1.12), (-.62, -1.4), (-.86, -1.44)], .06, root=.85, taper=1.0, no_shine=True),
    *edge_locks([(-.7, -1.1), (.0, -1.3), (.8, -1.1)], 1, 4, seed=6, ln=(.14, .24), w=(.06, .09), layer='mid'),
    *edge_locks([(1.1, -.7), (1.24, -.1), (1.15, .5)], 1, 3, seed=7, ln=(.16, .26), w=(.07, .1)),
]
PIP_SHINE = [dict(rho=1.0, w=.14, c=(.05, .05), ax=(1.0, 1.0), xmax=.5, vmin=.25)]
# Gideon: a matte buzz tight to the skull, an M hairline with the temples receding
GIDEON_BUZZ = dict(mat='buzz', hairline=[(-1.2, -.25), (-.75, -.42), (-.45, -.62), (-.2, -.5), (.1, -.62), (.35, -.4), (.6, -.1), (1.3, .3)],
                   ear_x=.62, nape_y=.75, fuzz=.4, strokes=.18, crown=(.15, -.8), tufts=dict(every=2, length=(2, 5)))
MAE_SHINE = [dict(rho=1.06, w=.15, c=(.05, .1), ax=(1.0, 1.0), xmax=.55, vmin=.25), dict(t=.6, w=.06, vmin=.25), dict(t=.3, w=.05, vmin=.3)]


def add(CHARS):
    m = CHARS['mae']
    from pal import seven, MASTER
    mats = dict(m['mats'])
    mats['hair'] = dict(mats['hair'], cols=seven(MASTER['mae_hair']))
    mats['pink'] = dict(mats['pink'], cols=seven(MASTER['mae_pink']))
    d = dict(m, hair_fn=None, pre_lines=clump_paint, mats=mats,
             clumps=dict(seed=1, gamma=1.8, thr=(.08, .2, .4, .7), clumps=MAE_CLUMPS, shine=MAE_SHINE, mats=('hair', 'pink'), ends=dict(y=2.05, mat='pink', amp=.1)))
    d.pop('shine', None)
    CHARS['mae_d1'] = d
    p = CHARS['pip']
    mats = dict(p['mats']); mats['hair'] = dict(mats['hair'], cols=seven(MASTER['pip_hair']))
    d = dict(p, hair_fn=None, pre_lines=clump_paint, mats=mats, clumps=dict(seed=2, gamma=1.8, thr=(.08, .2, .4, .7), clumps=PIP_CLUMPS, shine=PIP_SHINE))
    d.pop('shine', None)
    CHARS['pip_d1'] = d
    g = CHARS['gideon']
    mats = dict(g['mats']); mats['buzz'] = dict(mats['buzz'], cols=list(mats['beard']['cols']) if isinstance(mats['beard']['cols'], list) else mats['beard']['cols'])
    lines = dict(g['lines'], rank=dict(g['lines']['rank'], buzz=0))   # no line where the buzz meets the skin (a crisp edge reads as a cap)
    d = dict(g, hair=None, pre_lines=buzz_paint, buzz2d=GIDEON_BUZZ, mats=mats, lines=lines)
    CHARS['gideon_d1'] = d
