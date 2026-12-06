"""crops2x: crop stages for the 2x world (W0 sample: turnip and pumpkin, stages 0-3), 64x128 frames, anchor 32,116.

From the crop lessons (LESSONS "Crops"): the turnip is the standard (spoon leaves with a bright midrib and a crinkled edge,
a domed plum shoulder, a round bulb, cut at the soil line, never a soil band under it); a full value range (lights near
210 lum), a soft contact shadow, a darker separation line where one leaf overlaps another; pumpkin leaves are smooth
rounded lobes each ending in one 1 px point with a pale vein per lobe, back leaves a step darker; a ripe pumpkin's grooves
are two steps darker and bow with the form, one highlight mass, the base closed.
"""
import math
import numpy as np
from wk import Sprite, ellipse, poly, step_of, ell_normal, bright, soft_ellipse, LIGHT
from scipy import ndimage as nd

W, H, AX, AY = 64, 128, 32, 116


def stem(S, pts, w, mat='leaf', step=3):
    x, y = S.grid()
    M = np.zeros((S.h, S.w), bool)
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        L = math.hypot(x1 - x0, y1 - y0) or 1
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        sd = (x - x0) * uy - (y - y0) * ux
        t = (x - x0) * ux + (y - y0) * uy
        M |= (np.abs(sd) <= w) & (t >= -.5) & (t <= L + .5)
    S.put(M, mat, step)
    return M


def spoon(S, bx, by, ang, ln, wd, mat='leaf', back=False, crinkle=True):
    """a spoon leaf from its base along `ang` (radians, 0 = right, -pi/2 = up): a short stalk, then a rounded blade with a
    pale midrib; the half facing the light a step lighter; a crinkled edge (1 px notches) on the blade's outer half"""
    x, y = S.grid()
    ux, uy = math.cos(ang), math.sin(ang)
    t = (x - bx) * ux + (y - by) * uy
    sd = (x - bx) * uy - (y - by) * ux           # >0: right of the axis
    st0 = ln * .28                                # the stalk
    tb = (t - st0) / (ln - st0)
    half = wd * np.sqrt(np.clip(np.sin(np.clip(tb, 0, 1) * math.pi * .92 + .1), 0, 1)) * np.clip(tb * 3, 0, 1) ** .5
    blade = (tb >= 0) & (tb <= 1) & (np.abs(sd) <= half)
    if crinkle:
        notch = (np.abs(sd) > half - 1.2) & (((np.round(t) % 5) == 0)) & (tb > .3)
        blade &= ~notch
    stalk = (t >= 0) & (t <= st0 + 1) & (np.abs(sd) <= 1.0)
    # light: the side whose outward normal faces the light is lit
    nx, ny = uy, -ux                              # the axis's right-hand normal
    lit_side = (nx * LIGHT[0] + ny * LIGHT[1]) > 0      # True: the +sd side faces the light
    side_lit = (sd > 0) if lit_side else (sd < 0)
    cup = 1 - np.clip(np.abs(sd) / np.maximum(half, .5), 0, 1)
    st = np.where(side_lit, 4, 3)
    st = np.where((np.abs(sd) > half - 1.3) & ~side_lit, 2, st)
    st = np.where(tb > .82, np.minimum(st, 3) if not back else st, st)
    if back:
        st = np.maximum(2, st - 1)
    rib = blade & (np.abs(sd) < .8) & (tb < .85)
    st = np.where(rib, 5 if not back else 4, st)
    S.put(blade | stalk, mat, st)
    S.put(stalk & ~blade, mat, 3 if not back else 2)
    return blade | stalk


def lobed(S, cx, cy, r, ang, mat='leaf', back=False):
    """a pumpkin leaf seen from above at a slant: three smooth rounded lobes (ellipses), each ending in one 1 px point, a pale
    vein to each lobe, lit rim up-left, shade rim down-right"""
    x, y = S.grid()
    M = np.zeros((S.h, S.w), bool)
    veins = []
    for k, da in enumerate((-.9, 0, .9)):
        a = ang + da
        lx, ly = cx + math.cos(a) * r * .55, cy + math.sin(a) * r * .42
        rr = r * (.62 if k != 1 else .7)
        m = ellipse(x, y, lx, ly, rr, rr * .72, rot=a)
        M |= m
        tip = (int(round(cx + math.cos(a) * r * 1.22)), int(round(cy + math.sin(a) * r * .95)))
        veins.append((lx, ly, tip, a))
    n, _ = ell_normal(x, y, cx - r * .2, cy - r * .25, r * 1.5, r * 1.1)
    st = step_of(bright(n) + .12)
    st = np.clip(st, 2, 4)
    if back:
        st = np.maximum(1, st - 1)
    S.put(M, mat, st)
    e = M & ~nd.binary_erosion(M)
    for (lx, ly, tip, a) in veins:
        S.px(tip[0], tip[1], mat, 2 if not back else 1)
        # a vein from the centre to the lobe
        n_ = int(math.hypot(lx - cx, ly - cy) * 1.4)
        for i in range(n_):
            t = i / max(1, n_)
            vx, vy = cx + (lx - cx) * t * 1.35, cy + (ly - cy) * t * 1.35
            if 0 <= int(vx) < S.w and 0 <= int(vy) < S.h and M[int(vy), int(vx)]:
                S.px(int(vx), int(vy), mat, 5 if not back else 4, lock=False)
    # notches between lobes: a deep step where two lobes meet at the rim
    S.st[e & (S.mat == S.mid(mat))] = np.where(((x - cx) + (y - cy) < 0)[e & (S.mat == S.mid(mat))], 3 if not back else 2, 1)
    return M


def shadow(S, rx, ry=4.5, a=.45):
    S.under.append((soft_ellipse(S.w, S.h, AX + 2, AY + 1, rx, ry, a=a), 0, 0))


def finish(S):
    # a dark separation line wherever one leaf overlaps another is done by drawing order + outline on the whole
    S.melt(2, mats=['leaf'])
    S.outline(lit_step=1)
    return S


# ---------------------------------------------------------------- turnip
def turnip(stage):
    S = Sprite(W, H)
    x, y = S.grid()
    if stage == 0:
        shadow(S, 9, 3)
        S.put(ellipse(x, y, AX, AY, 7, 2.6), 'soil', np.where(y < AY - .5, 4, 2))      # a little mound where it came up
        stem(S, [(AX, AY - 1), (AX, AY - 10)], 1.0, step=4)
        spoon(S, AX, AY - 9, -2.6, 12, 4.4, crinkle=False)
        spoon(S, AX, AY - 9, -.5, 12, 4.4, crinkle=False)
    elif stage == 1:
        shadow(S, 11, 3)
        for (a, l, w, b) in [(-2.0, 16, 4.0, True), (-1.15, 18, 4.2, True), (-2.7, 13, 3.8, False), (-.4, 14, 4.0, False)]:
            spoon(S, AX, AY - 2, a, l, w, back=b)
    elif stage == 2:
        shadow(S, 14, 3.5)
        sh = ellipse(x, y, AX, AY - 1, 7, 4) & (y < AY)
        n, _ = ell_normal(x, y, AX, AY, 7, 6)
        S.put(sh, 'turnip', step_of(bright(n) + .08))
        for (a, l, w, b) in [(-1.75, 26, 5.4, True), (-1.25, 27, 5.2, True), (-2.35, 22, 5.0, False), (-.75, 23, 5.0, False),
                             (-2.85, 16, 4.6, False), (-.2, 17, 4.6, False)]:
            spoon(S, AX, AY - 4, a, l, w, back=b)
    else:
        shadow(S, 16, 4)
        # the bulb: plum shoulder over a pale root, cut at the soil line (the outline gives it its lip)
        bulb = ellipse(x, y, AX, AY - 7, 11, 9.5) & (y < AY + 1)
        n, _ = ell_normal(x, y, AX, AY - 7, 11, 9.5)
        b = bright(n) + .1
        st = step_of(b)
        purple = y < (AY - 6 + np.sin((x - AX) * .45) * 1.2)
        S.put(bulb & ~purple, 'root', st)
        S.put(bulb & purple, 'turnip', st)
        S.px(AX - 5, AY - 13, 'turnip', 5)
        S.px(AX - 4, AY - 13, 'turnip', 5)
        S.px(AX - 5, AY - 12, 'turnip', 5)
        for (a, l, w, bk) in [(-1.8, 38, 7.0, True), (-1.3, 39, 6.8, True), (-2.4, 33, 6.6, False), (-.75, 34, 6.6, False),
                              (-2.9, 25, 6.0, False), (-.25, 26, 6.0, False)]:
            spoon(S, AX + (1 if a > -1.5 else -1), AY - 15, a, l, w, back=bk)
    return finish(S)


# ---------------------------------------------------------------- pumpkin
def pumpkin(stage):
    S = Sprite(W, H)
    x, y = S.grid()
    if stage == 0:
        shadow(S, 9, 3)
        S.put(ellipse(x, y, AX, AY, 7, 2.6), 'soil', np.where(y < AY - .5, 4, 2))
        stem(S, [(AX, AY - 1), (AX, AY - 8)], 1.0, step=4)
        for a in (-2.7, -.45):
            m = ellipse(x, y, AX + math.cos(a) * 6.5, AY - 10 + math.sin(a) * 3, 6.2, 4.2, rot=a)
            S.put(m, 'leaf', np.where(a < -1.5, 5, 4))
            S.put(m & (y > AY - 10 + math.sin(a) * 3 + 1.5), 'leaf', 3)
    elif stage == 1:
        shadow(S, 14, 3.5)
        stem(S, [(AX - 2, AY), (AX - 6, AY - 3), (AX - 14, AY - 2)], .8, step=3)
        lobed(S, AX + 6, AY - 12, 8, -1.4, back=True)
        lobed(S, AX - 6, AY - 8, 8.5, -1.9)
        lobed(S, AX + 9, AY - 5, 7, -.9)
        # a tendril: from the stem, curving, ending in a curl
        for i in range(14):
            t = i / 13
            S.px(int(AX - 14 - t * 6), int(AY - 2 - math.sin(t * 3.2) * 4), 'leaf', 4, lock=False)
    elif stage == 2:
        shadow(S, 18, 4.5)
        lobed(S, AX - 9, AY - 22, 10, -2.2, back=True)
        lobed(S, AX + 9, AY - 22, 10, -1.0, back=True)
        # a young pumpkin, olive turning: warm olive, a step below the leaves in value at its shade
        fr = ellipse(x, y, AX + 3, AY - 7, 8.5, 6.5)
        n, _ = ell_normal(x, y, AX + 3, AY - 7, 8.5, 6.5)
        S.put(fr, 'pumpkg', step_of(bright(n) + .08))
        for gx in (-3.5, 0, 3.5):
            gm = fr & (np.abs((x - AX - 3) - gx * np.sqrt(np.clip(1 - ((y - AY + 7) / 6.5) ** 2, 0, 1))) < .6) & (y > AY - 12)
            S.st[gm] = np.maximum(1, S.st[gm] - 2)
        S.put(ellipse(x, y, AX + 2, AY - 14, 1.5, 2.2), 'bark', 3)
        lobed(S, AX - 12, AY - 9, 9, -2.6)
        # a flower: a five-pointed old-gold star with a dark heart
        fx, fy = AX + 14, AY - 15
        fl = ellipse(x, y, fx, fy, 3.6, 2.8) | ellipse(x, y, fx, fy - 2, 1.6, 2.2)
        S.put(fl, 'straw', np.where(((x - fx) + (y - fy)) < 0, 5, 4))
        S.px(fx, fy, 'pumpkin', 1)
    else:
        shadow(S, 20, 5)
        lobed(S, AX - 12, AY - 22, 11, -2.3, back=True)
        lobed(S, AX + 11, AY - 24, 10.5, -.9, back=True)
        # the ripe pumpkin: a squat lit ball, grooves two steps darker bowing with the form, one highlight mass
        cx, cy, rx, ry = AX + 1, AY - 13, 22, 15
        fr = ellipse(x, y, cx, cy, rx, ry)
        # dip only the middle joins, by one pixel, at the top
        fr &= ~((y < cy - ry + 1.5) & (np.abs(x - cx) < 2.5))
        n, _ = ell_normal(x, y, cx - 1, cy - 1, rx, ry)
        S.put(fr, 'pumpkin', step_of(bright(n) + .12))
        for gx in (-.62, -.24, .24, .62):
            xs = cx + gx * rx * np.sqrt(np.clip(1 - ((y - cy) / ry) ** 2, 0, 1))
            gm = fr & (np.abs(x - xs) < .7) & (np.abs(y - cy) < ry - 1.5)
            S.st[gm] = np.maximum(1, S.st[gm] - 2)
        hl = ellipse(x, y, cx - 7, cy - 5, 3.2, 2.0)
        S.put(hl & fr, 'pumpkin', 5)
        # the stem: a curved woody stub, lit on its left
        stem(S, [(cx, cy - ry + 1), (cx + 1, cy - ry - 3), (cx + 3, cy - ry - 5)], 1.6, mat='bark', step=3)
        S.px(cx, cy - ry - 1, 'bark', 4)
        S.px(cx, cy - ry - 2, 'bark', 4)
        lobed(S, AX - 15, AY - 6, 8.5, -2.9)
        # a vine from the stem, curving off and ending in a curl
        for i in range(16):
            t = i / 15
            S.px(int(cx + 14 + t * 9), int(cy - 2 + math.sin(t * 3.4) * 3), 'leaf', 3, lock=False)
    return finish(S)


if __name__ == '__main__':
    import sys
    from PIL import Image
    ims = [turnip(i).image() for i in range(4)] + [pumpkin(i).image() for i in range(4)]
    sheet = Image.new('RGBA', (W * 8, 60), (70, 50, 36, 255))
    for i, im in enumerate(ims):
        sheet.alpha_composite(im.crop((0, 70, 64, 128)), (i * W, 0))
    sheet.resize((sheet.width * 3, sheet.height * 3), Image.NEAREST).save(sys.argv[1])
