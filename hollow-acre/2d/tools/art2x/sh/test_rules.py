#!/usr/bin/env python3
"""test_rules.py: rules.py (and the ramps and measures it leans on) on small synthetic images. No library needed.

    python3 -I test_rules.py          PASS / FAIL per test; exit code 1 on any FAIL
"""
import os, sys, traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from scipy import ndimage as ndi  # noqa: E402
import rules as R  # noqa: E402
import ramps as RP  # noqa: E402
import shcore as S  # noqa: E402


def canvas(h=24, w=24):
    return np.zeros((h, w, 4), np.uint8)


def rect(img, y0, y1, x0, x1, c):
    img[y0:y1, x0:x1, :3] = c
    img[y0:y1, x0:x1, 3] = 255
    return img


def disc(h, w, cy, cx, r):
    yy, xx = np.mgrid[0:h, 0:w]
    return (yy - cy) ** 2 + (xx - cx) ** 2 <= r * r


CLOTH = RP.ramp('cloth', 'denim')
SKIN = RP.ramp('skin', 'medium')
WOOD = RP.ramp('wood', 'mid')


# ---------------------------------------------------------------------------------------------------- the ramps
def test_ramps_six_steps_values_apart():
    for fam, ns in RP.names().items():
        for n in ns:
            r = RP.ramp(fam, n)
            assert len(r) == 6, (fam, n)
            v = [float(R.value(c)) for c in r]
            assert all(b - a >= 0.024 for a, b in zip(v, v[1:])), (fam, n, v)   # every step lighter than the one below
            assert 0.08 <= v[0] <= 0.16, (fam, n, 'outline value', v[0])         # the outline: Sun Haven's dark warm brown


def test_ramps_hue_shift():
    # a coloured ramp's shadows lean toward violet and its lights toward warm yellow (STANDARD §3)
    lab = S.lch(S.srgb_to_lab(np.array(RP.ramp('cloth', 'green'), float)))
    h = lab[:, 2]
    turn = lambda a, t: abs((t - a + 540) % 360 - 180)
    assert turn(h[2], RP.VIOLET_H) < turn(h[3], RP.VIOLET_H), 'shadow nearer violet than the base'
    assert turn(h[4], RP.WARM_H) < turn(h[3], RP.WARM_H), 'light nearer warm yellow than the base'


def test_ramps_cloth_skin_stop_at_light():
    import json
    J = json.load(open(RP.RAMPS))
    assert all(e.get('stop') == 'light' for e in J['families']['cloth'].values())
    assert all(e.get('stop') == 'light' for e in J['families']['skin'].values())
    assert all('stop' not in e for e in J['families']['hair'].values())


# ---------------------------------------------------------------------------------------------------- outline
def test_outline_brown_and_lit_edges():
    img = rect(canvas(), 4, 20, 4, 20, CLOTH[3])
    mat = np.where(R.opaque(img), 0, -1)
    out = R.outline(img, mat, {0: CLOTH})
    edge = R.ring(R.opaque(img))
    lit = R.lit_edges(R.opaque(img))
    dark = edge & ~lit
    assert (out[dark][:, :3] == R.OUTLINE).all(), 'the unlit edge is the outline brown'
    assert (out[lit][:, :3] == CLOTH[1]).all(), 'the lit edge (top and left) takes the deep step'
    assert lit[4, 10] and lit[10, 4] and not lit[19, 10] and not lit[10, 19], 'lit = open to the top or left only'
    assert (out[~edge] == img[~edge]).all(), 'nothing but the edge changes'
    assert abs(float(R.value(R.OUTLINE)) - 0.116) < 0.01, 'outline value as Sun Haven (about .116)'


def test_outline_skin_keeps_dark():
    img = rect(canvas(), 4, 20, 4, 20, SKIN[3])
    mat = np.where(R.opaque(img), 7, -1)
    out = R.outline(img, mat, {7: SKIN}, skin=(7,))
    edge = R.ring(R.opaque(img))
    assert (out[edge][:, :3] == R.OUTLINE).all(), 'skin keeps the dark outline even on lit edges'


def test_outline_outside_grows_one_px():
    img = rect(canvas(), 6, 18, 6, 18, CLOTH[3])
    out = R.outline(img, mode='outside')
    assert R.opaque(out).sum() == (14 * 14 - 4), 'a 1 px ring added round a 12x12 square (corners open)'
    assert (out[6:18, 6:18] == img[6:18, 6:18]).all()


# ---------------------------------------------------------------------------------------------------- inner lines
def test_inner_lines_front_part_edge():
    img = canvas()
    rect(img, 4, 20, 2, 12, CLOTH[3])
    rect(img, 4, 20, 12, 22, WOOD[3])
    mat = np.full(img.shape[:2], -1)
    mat[4:20, 2:12], mat[4:20, 12:22] = 0, 1                 # material 1 (wood) is in front
    out = R.inner_lines(img, mat, {0: CLOTH, 1: WOOD})
    assert (out[4:20, 12, :3] == R.OUTLINE).all(), 'different materials: an outline-coloured line on the front edge'
    assert (out[4:20, 11] == img[4:20, 11]).all(), 'the back part is left alone'
    # same material, two parts (an arm over the torso): the deep step
    parts = np.where(mat >= 0, mat, -1)
    mat2 = np.where(mat >= 0, 0, -1)
    img2 = canvas()
    rect(img2, 4, 20, 2, 22, CLOTH[3])
    out2 = R.inner_lines(img2, mat2, {0: CLOTH}, parts=parts, z={0: 0, 1: 1})
    assert (out2[4:20, 12, :3] == CLOTH[1]).all(), 'one material, two parts: the deep step'
    # a hard overlap of one material: the outline colour
    out3 = R.inner_lines(img2, mat2, {0: CLOTH}, parts=parts, z={0: 0, 1: 1}, hard=[(0, 1)])
    assert (out3[4:20, 12, :3] == R.OUTLINE).all()


# ---------------------------------------------------------------------------------------------------- clusters
def test_melt_clusters():
    img = rect(canvas(), 2, 22, 2, 22, CLOTH[3])
    img[10, 10, :3] = CLOTH[4]                                # a lone speck
    img[5, 5:7, :3] = CLOTH[2]                                # a 2 px speck
    rect(img, 15, 17, 15, 17, CLOTH[2])                       # a 4 px cluster: kept
    img[18, 6, :3] = (250, 250, 250)                          # a glint, protected
    prot = np.zeros(img.shape[:2], bool)
    prot[18, 6] = True
    out = R.melt_clusters(img, 3, protect=prot)
    assert tuple(out[10, 10, :3]) == tuple(CLOTH[3]) and tuple(out[5, 5, :3]) == tuple(CLOTH[3]), 'specks melted'
    assert (out[15:17, 15:17, :3] == CLOTH[2]).all(), 'a cluster at the minimum is kept'
    assert tuple(out[18, 6, :3]) == (250, 250, 250), 'the protected glint is kept'
    rgb = out[..., :3].astype(np.int64)
    key = (rgb[..., 0] << 16) | (rgb[..., 1] << 8) | rgb[..., 2]
    for k in np.unique(key[R.opaque(out) & ~prot]):
        lab, n = ndi.label(key == k, np.ones((3, 3)))
        assert np.bincount(lab.ravel())[1:].min() >= 3


def test_melt_respects_material():
    img = canvas()
    rect(img, 2, 22, 2, 12, CLOTH[3])
    rect(img, 2, 22, 12, 22, WOOD[3])
    img[10, 11, :3] = (200, 30, 30)                           # a speck on the cloth side, touching the wood
    mat = np.full(img.shape[:2], -1)
    mat[2:22, 2:12], mat[2:22, 12:22] = 0, 1
    out = R.melt_clusters(img, 3, mat=mat)
    assert tuple(out[10, 11, :3]) == tuple(CLOTH[3]), 'melts into its own material, not the neighbour'


# ---------------------------------------------------------------------------------------------------- drop shadow
def test_drop_shadow_soft():
    img = rect(canvas(32, 32), 8, 32, 10, 22, WOOD[3])        # standing on the canvas's bottom edge
    out = R.drop_shadow(img, opacity=0.32)
    assert out.shape[0] > img.shape[0], 'padded below so the shadow is whole'
    al = out[..., 3]
    sh = (al > 0) & (al < 255)
    assert sh.sum() > 20, 'a shadow is drawn'
    assert al[sh].max() <= int(0.32 * 255) + 1, 'semi-transparent: at most the opacity'
    assert len(np.unique(al[sh])) >= 6, 'soft: many alpha levels, not a hard shape'
    assert (out[:32][R.opaque(img)] == img[R.opaque(img)]).all(), 'the sprite is untouched'
    ys = np.nonzero(sh.any(1))[0]
    assert ys.min() >= 26, 'the shadow sits at the feet'


# ---------------------------------------------------------------------------------------------------- the light
def test_light_from_top_left():
    assert R.LIGHT_2D[0] < 0 and R.LIGHT_2D[1] < 0 and abs(np.hypot(*R.LIGHT_2D) - 1) < 1e-9
    assert R.light_dir == R.LIGHT_DIR
    m = disc(32, 32, 16, 16, 12)
    b = R.dome_light(m)
    assert b[9, 9] > b[16, 16] > b[23, 23], 'brightest at the top left, darkest at the bottom right'
    st = R.step_for(np.array([0.05, 0.3, 0.6, 0.9, 0.99]))
    assert list(st) == [1, 2, 3, 4, 5], 'STANDARD §5 steps'
    sh = R.shade(m, CLOTH)
    assert R.opaque(sh).sum() == m.sum()
    assert not (sh[m][:, :3] == CLOTH[5]).all(-1).any(), 'cloth stops at the light step'


# ---------------------------------------------------------------------------------------------------- the grades
def _figure():
    img = canvas(40, 40)
    m = disc(40, 40, 20, 20, 13)
    img[m, :3] = R.shade(m, WOOD)[m, :3]
    img[m, 3] = 255
    mat = np.where(m, 0, -1)
    return R.outline(img, mat, {0: WOOD}), m


def test_grade_night():
    img, m = _figure()
    n = R.grade_night(img, gain=2.0)
    assert (n[..., 3] == img[..., 3]).all(), 'alpha unchanged: nothing drawn outside the silhouette (no halo)'
    two = canvas(10, 20)
    rect(two, 0, 10, 0, 10, RP.ramp('cloth', 'red')[3])
    rect(two, 0, 10, 10, 20, RP.ramp('cloth', 'green')[3])
    hh = S.lch(S.srgb_to_lab(R.grade_night(two, gain=2.0)[5, [5, 15], :3].astype(float)))[:, 2]
    assert abs((hh[0] - hh[1] + 540) % 360 - 180) < 12, 'colour mostly gone: red and green both turn the moon\'s blue'
    bl = n[m][:, 2].astype(int) - n[m][:, 0].astype(int)
    assert bl.mean() > 0, 'shifted blue'
    l0, l1 = R.luma(img[m][:, :3]), R.luma(n[m][:, :3])
    o = np.argsort(l0)
    assert np.all(np.diff(l1[o]) >= -1.0), 'value order kept (the grade is per pixel and monotonic)'
    edge = R.ring(m)
    inner = m & ~edge
    assert R.luma(n[edge][:, :3]).mean() <= R.luma(n[inner][:, :3]).mean(), 'no bright rim'


def test_grade_lantern():
    img, m = _figure()
    out = R.grade_lantern(img, 'left')
    assert (out[..., 3] == img[..., 3]).all()
    L = R.luma(out[..., :3])
    left, right = m.copy(), m.copy()
    left[:, 20:], right[:, :20] = False, False
    assert L[left].mean() > L[right].mean() * 1.3, 'the side by the lantern is lit'
    lit = left & (L > np.percentile(L[left], 60))
    assert (out[lit][:, 0].astype(int) - out[lit][:, 2].astype(int)).mean() > 15, 'warm amber light'
    edge = R.ring(m)
    inner1 = ndi.binary_erosion(m) & ~ndi.binary_erosion(m, iterations=2)
    assert L[edge & left].mean() <= L[inner1 & left].mean() + 2, 'the outline stays dark: no halo rim'
    out_r = R.grade_lantern(img, 'right')
    Lr = R.luma(out_r[..., :3])
    assert Lr[right].mean() > L[right].mean() * 1.3, 'moved to the right, the lantern lights the right side'


def test_grade_wet_beads():
    img, m = _figure()
    out = R.grade_wet(img, density=0.03, seed=3)
    assert (out[..., 3] == img[..., 3]).all()
    base = R.grade_wet(img, density=0.0)
    assert R.luma(base[m][:, :3]).mean() < R.luma(img[m][:, :3]).mean(), 'wet is darker'
    bead = m & (np.abs(out[..., :3].astype(int) - base[..., :3].astype(int)).sum(-1) > 0)
    assert bead.sum() > 0, 'beads drawn'
    lab, n = ndi.label(bead, np.ones((3, 3)))
    sizes = np.bincount(lab.ravel())[1:]
    assert sizes.min() >= 2 and sizes.max() <= 3, f'beads are 2-3 px clusters, never single ({sorted(set(sizes))})'
    assert not (bead & R.ring(m)).any(), 'no bead on the silhouette edge (no rim)'


# ---------------------------------------------------------------------------------------------------- value separation
def test_value_sep_check():
    img = canvas(20, 30)
    rect(img, 2, 18, 2, 15, SKIN[3])
    rect(img, 2, 18, 15, 28, SKIN[2])                         # one step apart: too close
    mat = np.full(img.shape[:2], -1)
    mat[2:18, 2:15], mat[2:18, 15:28] = 0, 1
    r = R.value_sep_check(img, mat, min_dv=0.14)
    assert not r['ok'] and r['pairs'][0][:2] == (0, 1)
    img2 = img.copy()
    rect(img2, 2, 18, 15, 28, RP.ramp('cloth', 'navy')[3])    # a dark top on medium skin
    r2 = R.value_sep_check(img2, mat, min_dv=0.14)
    assert r2['ok'], r2
    img3 = img2.copy()
    img3[2:18, 15, :3] = R.OUTLINE                            # across a 1 px line it still counts as touching
    m3 = mat.copy()
    m3[2:18, 15] = -1
    assert R.value_sep_check(img3, m3)['pairs'], 'pairs found across a line'
    assert R.value_sep_check(img2, mat, night=True)['pairs'], 'the night check runs'


# ---------------------------------------------------------------------------------------------------- the measures
def test_shmeasure_on_a_ruled_sprite():
    # a sprite finished with the rules passes the measures that the rules are for (outline, clusters)
    import shmeasure as M
    img, m = _figure()
    T = S.load_targets()
    res, sc = M.measure(img, 'item_icon', 1, ref=False)
    chk = {c[0]: c[3] for c in M.check(res, 'item_icon', T, sc)}
    assert chk['outline value'] == 'PASS' and chk['outline colour'] == 'PASS', chk
    assert chk['small clusters'] == 'PASS', chk


def main():
    tests = [(k, v) for k, v in globals().items() if k.startswith('test_') and callable(v)]
    bad = 0
    for name, fn in tests:
        try:
            fn()
            print('PASS', name)
        except Exception:
            bad += 1
            print('FAIL', name)
            traceback.print_exc()
    print(f'{len(tests) - bad} of {len(tests)} passed')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
