"""The pixel finish: Blender passes -> a pixel-art bust cell (176x224 RGBA).

Stages (each one a function, every number a parameter in chars.py):
  1. materials   each pixel's material from its part index and the garment zones (painted over the 3D form by figure-frame position)
  2. light       key and fill (day) or lantern and fill (night) -> 0..1; faces flattened toward the base (STANDARD 5)
  3. steps       light -> the material's ramp step (deep, shadow 2, shadow, base, light, highlight), so bands follow the form
  4. melt        clusters of a step under the minimum (3-5 px) join their neighbours
  5. lines       a near-black warm outline outside the silhouette (lighter on lit edges); inner lines where one part overlaps another
                 (depth jump), at garment edges and at hard creases; a lit rim just inside dark tops on the lit side
  6. hand layer  folds (deep and light pairs from anchors), seams, hems, buttons, pockets, the hair locks' shine bands, the face
  7. colour      ramp[material][step]; night and wet are grades of the same steps plus their overlays
Steps: 0 outline, 1 deep, 2 shadow 2, 3 shadow, 4 base, 5 light, 6 highlight.
"""
import math
import numpy as np
from scipy import ndimage

import kit

CW, CH = kit.CW, kit.CH
from px import N4, shift, line_px, bez_px   # noqa: E402,F401


from pal import hexc, mix, lum, ramp   # noqa: F401


CEL = dict(term=.16, band=.2, hi=.84, hi2=.97, bounce=.8, sh2=.52, deep=.26, hi_amb=.6)
CEL_FACE = dict(term=.05, band=.12, hi=.975, hi2=2, bounce=.55, sh2=.3, deep=.2, hi_amb=.8)


class Mat:
    def __init__(s, name, cols, kind='cloth', thr=(.12, .27, .46, .74, .93), cap=None, minsz=3, outline=None, cel=None):
        s.name, s.cols, s.kind, s.thr = name, [hexc(c) for c in cols], kind, thr
        s.cel = dict(CEL, **(cel or {}))
        s.cap = cap if cap is not None else (5 if kind in ('skin', 'cloth') else 6)
        s.minsz = minsz
        s.outline = hexc(outline) if outline is not None else s.cols[0]


# ---------------------------------------------------------------- geometry helpers on the passes
seg_param, chain_param = kit.seg_param, kit.chain_param


# ---------------------------------------------------------------- the finish
class Bust:
    def __init__(s, cid, passes, C, fig, var='day'):
        s.cid, s.C, s.fig, s.var = cid, C, fig, var
        d = passes
        s.alpha = d['alpha'].astype(bool); s.id = d['id'].astype(int); s.pos = d['pos']; s.nrm = d['nrm']; s.dep = d['dep']
        s.key, s.amb, s.lan = d['key'], d['amb'], d['lan']
        s.turn, s.shift = float(d['turn']), float(d['shift']); s.zoom = float(d.get('zoom', 1.0)); kit.ZOOM[0] = s.zoom
        kit.DROP[0] = float(d.get('drop', 0.0))
        s.mats = [None]; s.mid = {}
        for name, spec in C['mats'].items():
            s.mid[name] = len(s.mats); s.mats.append(Mat(name, **spec))
        s.M = np.zeros((CH, CW), int)       # material per pixel (0 = empty)
        s.S = np.zeros((CH, CW), int)       # step per pixel
        s.keep = np.zeros((CH, CW), bool)   # hand-placed pixels the melt must not touch
        s.extra = {}                        # (y, x) -> fixed RGB (face colours, metal, glints)
        s.outside = np.zeros((CH, CW), int)  # material of an outline drawn outside the silhouette

    # -- helpers
    def proj(s, p, head=False):
        p = np.asarray(p, float)
        if head:
            M = np.asarray(s.fig['headM']); p = M[:3, :3] @ p + M[:3, 3]
        u, v, y = kit.project(p, s.turn, s.shift)
        return u, v

    def m(s, name): return s.mid[name]

    def where(s, *names): return np.isin(s.M, [s.mid[n] for n in names if n in s.mid])

    def ids(s, *names):
        m = np.isin(s.id, [kit.ID[n] if isinstance(n, str) else n for n in names if n != 'locks'])
        return m | (s.id >= kit.ID['lock0']) if 'locks' in names else m

    # 1. materials
    def materials(s):
        C = s.C
        for part, rules in C['zones'].items():
            sel = (s.id >= kit.ID['lock0']) if part == 'locks' else (s.id == (kit.ID[part] if isinstance(part, str) else part))
            if not sel.any(): continue
            P = s.pos[sel]
            for rule in rules:
                name, fn = rule if isinstance(rule, tuple) else (rule, None)
                msk = np.ones(len(P), bool) if fn is None else np.asarray(fn(s, P), bool)
                cur = s.M[sel]; cur[msk] = s.mid[name]; s.M[sel] = cur
        s.M[~s.alpha] = 0

    # 2-3. light and steps: a cel rule on the key (or lantern) and the fill. The terminator is one narrow band, the shadow side one
    # step with a bounce where it faces the open sky, the deep step only in contact and occlusion: bands follow the form without the
    # concentric rings a straight light-to-step map makes on big round forms (LESSONS P2a r1)
    def light(s):
        if s.var == 'night':
            L = s.C.get('night', {})
            s.k = np.clip(s.lan * L.get('lan', 1.0) + s.key * L.get('moon', .0), 0, 1); s.a = s.amb * L.get('amb', .85)
        else:
            s.k = s.key; s.a = s.amb
        s.face = s.ids('head') & s.where(*[n for n, mm in s.C['mats'].items() if mm.get('kind') == 'skin'])
        s.lit = np.clip(s.k * .75 + s.a * .35 - .06, 0, 1)

    def steps(s):
        for i, mt in enumerate(s.mats):
            if mt is None: continue
            sel = s.M == i
            if not sel.any(): continue
            fc = dict(CEL_FACE, **s.C.get('face_cel', {}))
            if s.var == 'night': fc.update(term=.08, band=.55, hi=2)
            bc = dict(mt.cel)
            if s.var == 'night': bc.update(band=max(bc['band'], .5), hi=max(bc['hi'], .9))   # the lantern falls off: no hard split
            for part, c in ((sel & ~s.face, bc), (sel & s.face, fc)):
                if not part.any(): continue
                k, a = s.k[part], s.a[part]
                st = np.full(k.shape, 2)
                st[k > c['term']] = 3
                st[k > c['term'] + c['band']] = 4
                st[(k > c['hi']) & (a > c['hi_amb'])] = 5
                st[(k > c['hi2']) & (a > c['hi_amb'] + .12)] = 6
                st[(k <= c['term']) & (a > c['bounce'])] = 3
                st[(st == 2) & (a < c['sh2'])] = 2
                st[(st >= 3) & (a < c['sh2'] * .72)] -= 1
                st[a < c['deep']] = 1
                s.S[part] = np.minimum(st, mt.cap)

    # 4. melt
    def melt(s, rounds=3):
        for _ in range(rounds):
            changed = 0
            for i, mt in enumerate(s.mats):
                if mt is None: continue
                sel = (s.M == i)
                if not sel.any(): continue
                for st in np.unique(s.S[sel]):
                    if st <= 0: continue
                    lab, n = ndimage.label(sel & (s.S == st))
                    if not n: continue
                    sz = ndimage.sum(np.ones_like(lab), lab, np.arange(1, n + 1))
                    for k in np.nonzero(sz < mt.minsz)[0] + 1:
                        isl = lab == k
                        if (isl & s.keep).any(): continue
                        ring = ndimage.binary_dilation(isl) & ~isl & sel & (s.S > 0)
                        if not ring.any(): continue
                        vals = s.S[ring]; vals = vals[vals != st]
                        if not len(vals): continue
                        s.S[isl] = np.bincount(vals).argmax(); changed += 1
            if not changed: break

    # 5. lines
    def lines(s):
        C = s.C.get('lines', {})
        dep = s.dep; fig = s.alpha
        thr = C.get('depth', 2.4)
        line = np.zeros((CH, CW), int)     # 0 none, 1 deep line, 2 outline line
        hairy = (s.id >= kit.ID['lock0']) | np.isin(s.M, [i for i, mt in enumerate(s.mats) if mt is not None and mt.kind == 'hair'])
        for dx, dy in N4 + ((1, 1), (-1, -1), (1, -1), (-1, 1)):
            q_id = shift(s.id, dx, dy, 0); q_dep = shift(dep, dx, dy, 1e9); q_al = shift(fig, dx, dy, False)
            q_M = shift(s.M, dx, dy, 0)
            diag = dx != 0 and dy != 0
            front = fig & q_al & (dep < q_dep - (thr * (1.4 if diag else 1)))
            if diag: continue_ok = front
            other = front & (q_id != s.id)
            same = front & (q_id == s.id)
            hard = other & (q_M != s.M)
            line = np.maximum(line, np.where(hard, 2, np.where(other | same, 1, 0)))
        # the gaps between hair locks: the front lock's edge gets the deep step even where the depths are close
        lk = s.id >= kit.ID['lock0']
        for dx, dy in N4:
            q_id = shift(s.id, dx, dy, 0); q_dep = shift(dep, dx, dy, 1e9)
            g = lk & (q_id >= kit.ID['lock0']) & (q_id != s.id) & (dep < q_dep - C.get('lock_gap', 1.5))
            g |= lk & (q_id == kit.ID['hairbase']) & (dep < q_dep - 1.0)
            line = np.maximum(line, np.where(g, 1, 0))
        # seams where two parts meet without a depth jump (a sleeve into the trunk, the collar on the shirt): the nearer side
        if C.get('part_seams', True):
            for dx, dy in N4:
                q_id = shift(s.id, dx, dy, 0); q_dep = shift(dep, dx, dy, 1e9); q_al = shift(fig, dx, dy, False)
                sm = fig & q_al & (q_id != s.id) & (q_id > 0) & (dep <= q_dep) & ~hairy & ~shift(hairy, dx, dy, False)
                line = np.maximum(line, np.where(sm, 1, 0))
        # garment edges within one part: the garment side gets the line (cloth over skin)
        for dx, dy in N4:
            q_M = shift(s.M, dx, dy, 0); q_id = shift(s.id, dx, dy, 0)
            e = fig & (q_M != s.M) & (q_M > 0) & (q_id == s.id)
            mine = np.array([0] + [C.get('rank', {}).get(mt.name, 1 if mt.kind != 'skin' else 0) for mt in s.mats[1:]])
            win = e & (mine[s.M] > mine[q_M])
            line = np.maximum(line, np.where(win, C.get('zone_line', 2), 0))
        # hard creases (normal turns sharply within one part): cleavage, under the bust, the elbow; never on hair (locks read as
        # dreadlocks, a buzz cut as a cap)
        hairy = (s.id >= kit.ID['lock0']) | np.isin(s.M, [i for i, mt in enumerate(s.mats) if mt is not None and mt.kind == 'hair'])
        ca = C.get('crease', .5)
        if ca:
            n = s.nrm
            for dx, dy in N4:
                qn = shift(n, dx, dy, 0.0); q_id = shift(s.id, dx, dy, 0); q_al = shift(fig, dx, dy, False)
                dot = (n * qn).sum(-1)
                cr = fig & q_al & (q_id == s.id) & (dot < ca) & (dep <= shift(dep, dx, dy, 1e9)) & ~hairy
                line = np.maximum(line, np.where(cr, 1, 0))
        s.line = line
        for i, mt in enumerate(s.mats):
            if mt is None: continue
            sel = (s.M == i)
            s.S[sel & (line == 2)] = 0
            dl = sel & (line == 1)
            s.S[dl] = np.minimum(s.S[dl], 1) if mt.kind not in ('skin',) else np.where(s.S[dl] > 3, 2, 1)
        # outline outside the silhouette, in the material it touches; lighter where the edge faces the light (top, left)
        out = np.zeros((CH, CW), int); lit = np.zeros((CH, CW), bool)
        for dx, dy in N4:
            q_al = shift(fig, dx, dy, False); q_M = shift(s.M, dx, dy, 0)
            e = ~fig & q_al & (out == 0)
            out[e] = q_M[e]
            if (dx, dy) in ((0, 1), (1, 0)): lit |= e      # the figure lies below or to the right: a top or left edge
        out[CH - 1, :][out[CH - 1, :] > 0] = 0
        s.outside = out; s.outside_lit = lit & (out > 0)
        if s.var != 'night' and s.C.get('rim', True):
            e = fig & (shift(~fig, -1, 0, False) | shift(~fig, -1, -1, False)) & (line == 0)
            rim = e & (s.S >= 1) & (s.S <= 3)
            s.S[rim] = np.minimum(s.S[rim] + 1, 4)
        # inside the silhouette the very edge of dark tops gets a lit rim on the lit side so the edge reads on a dark ground
        for name in s.C.get('rim_inside', []):
            if name not in s.mid: continue
            sel = s.M == s.mid[name]
            edge = sel & (shift(~fig, 0, 1, False) | shift(~fig, 1, 0, False)) & (s.S > 0)
            inner = sel & ~edge & (shift(edge, 0, -1, False) | shift(edge, -1, 0, False) | edge)
            s.S[edge & (s.lit > .35)] = np.maximum(s.S[edge & (s.lit > .35)], 4)

    # 6. hand layer helpers
    # 7. colour
    def colour(s, grade=None):
        img = np.zeros((CH, CW, 4), np.uint8)
        for i, mt in enumerate(s.mats):
            if mt is None: continue
            cols = [grade(c, mt.kind, j) if grade else c for j, c in enumerate(mt.cols)]
            for st in range(7):
                sel = (s.M == i) & (s.S == st)
                if sel.any(): img[sel, :3] = cols[st]; img[sel, 3] = 255
            o = s.outside == i
            if o.any():
                oc = grade(mt.outline, mt.kind, 0) if grade else mt.outline
                lo = s.C.get('lines', {}).get('lit_outline_hair' if mt.kind == 'hair' else 'lit_outline', s.C.get('lines', {}).get('lit_outline', .45))
                lc = mix(oc, cols[1], lo) if mt.kind != 'skin' else oc
                img[o & ~s.outside_lit, :3] = oc; img[o & s.outside_lit, :3] = lc; img[o, 3] = 255
        for (y, x), c in s.extra.items():
            img[y, x, :3] = grade(c, 'face', 4) if grade else c; img[y, x, 3] = 255
        return img

    def colour_at(s, x, y):
        if (y, x) in s.extra: return s.extra[(y, x)]
        mt = s.mats[s.M[y, x]]
        return mt.cols[s.S[y, x]] if mt else (0, 0, 0)

    def run(s):
        s.materials(); s.light(); s.steps(); s.melt()
        hook = s.C.get('pre_lines')
        if hook: hook(s)
        s.lines()
        if s.C.get('stubble'):   # a stubble edge: the skin within 2 px of a buzz cut turns to stubble, the outer pixel every other one
            a, b_, st_ = s.C['stubble']; A = s.where(a); Bm = s.where(b_) & s.ids('head')
            d1 = Bm & (shift(A, 0, 1, False) | shift(A, 0, -1, False) | shift(A, 1, 0, False) | shift(A, -1, 0, False))
            A2 = A | d1
            d2 = Bm & ~d1 & (shift(A2, 0, 1, False) | shift(A2, 0, -1, False) | shift(A2, 1, 0, False) | shift(A2, -1, 0, False))
            s.keep[d2] = True
            yy, xx = np.nonzero(d2); d2[yy[(xx + yy) % 2 == 1], xx[(xx + yy) % 2 == 1]] = False
            for m in (d1, d2):
                s.M[m & (s.line == 0)] = s.mid[st_]; s.keep[m] = True
        for a, b in s.C.get('fuzz', []):   # a soft hairline: every other pixel of A on its border with B steps toward B
            A = s.where(a); Bm = s.where(b)
            e = A & (shift(Bm, 0, 1, False) | shift(Bm, 0, -1, False) | shift(Bm, 1, 0, False) | shift(Bm, -1, 0, False))
            yy, xx = np.nonzero(e)
            for y, x in zip(yy, xx):
                if (x + y) % 2 == 0 and s.line[y, x] == 0: s.M[y, x] = s.mid[b]; s.S[y, x] = min(s.S[y, x] + 1, 3); s.keep[y, x] = True
        hook = s.C.get('hand')
        if hook: hook(s)
        if s.C.get('grids'):   # the drills' method change: hand-placed pixel grids over the 3D underlay (grids.py)
            import grids
            for g in s.C['grids']: grids.apply(s, g)
        s.shine()
        s.melt(1)
        if s.C.get('face'):
            import face
            face.draw(s, s.C['face'], getattr(s, 'expr', 'neutral'))
        return s


# the kits' finish halves become Bust methods (plan F4: the face, hand, fold and hair kits are modules of their own)
import kit_hands, kit_folds, kit_hair   # noqa: E402
for _m in (kit_hands, kit_folds, kit_hair):
    for _n in _m.METHODS: setattr(Bust, _n, getattr(_m, _n))
