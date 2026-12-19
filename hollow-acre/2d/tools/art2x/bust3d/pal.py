"""Ramps and colour helpers (no scipy, so Blender's Python can import the character files)."""


def hexc(h):
    if not isinstance(h, str): return tuple(int(v) for v in h)
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def lum(c):
    return (.299 * c[0] + .587 * c[1] + .114 * c[2]) / 255


def sat(c, k):
    import colorsys
    h, l, s_ = colorsys.rgb_to_hls(*[v / 255 for v in c])
    return tuple(int(round(v * 255)) for v in colorsys.hls_to_rgb(h, l, min(1.0, s_ * k)))


def ramp(base, sh=(.82, .74, .86), sh2=(.67, .57, .74), dp=(.52, .42, .6), lt=.22, hi=.46, warm=(255, 238, 200), ol=(44, 24, 2),
         ol_t=.92, lift=0.0, sat_k=1.14):
    """seven colours: outline, deep, shadow 2, shadow, base, light, highlight. Shadows multiply toward violet, lights mix toward warm
    yellow (STANDARD 3). lift raises the shadows of near-black materials so their steps stay apart."""
    b = hexc(base)
    def mul(t, a=0.0): return tuple(int(round(min(255, c * k + a))) for c, k in zip(b, t))
    d = mul(dp, lift * .6)
    out = [mix(d, ol, ol_t), d, mul(sh2, lift * .8), mul(sh, lift), b, mix(b, warm, lt), mix(b, warm, hi)]
    return [out[0]] + [sat(c, sat_k) for c in out[1:]]   # a step more saturated, toward the reference


def seven(r6):
    """a master ramp (tools/art2x/sh/ramps.json, make_ramp: outline, deep, shadow, base, light, highlight; Sun Haven's value steps,
    our hues) as the finish's seven steps: a second shadow between deep and shadow"""
    r = [hexc(c) for c in r6]
    return [r[0], r[1], mix(r[1], r[2], .5), r[2], r[3], r[4], r[5]]


# master ramps made by sh/ramps.py make_ramp(base, class) for the busts' own bases (written out: Blender's Python reads this file)
MASTER7 = {   # hair drill r2: the ramps widened, a violet wedge to near-white cream (seven steps, outline first); skin with a warm red shadow
    'mae_hair': [(46, 26, 4), (84, 46, 64), (128, 82, 72), (172, 124, 82), (212, 168, 98), (236, 204, 128), (255, 246, 212)],
    'mae_pink': [(46, 25, 17), (78, 34, 70), (118, 52, 96), (156, 72, 120), (190, 92, 142), (218, 120, 164), (250, 214, 226)],
    'pip_hair': [(45, 26, 8), (54, 28, 44), (78, 44, 40), (104, 64, 44), (134, 92, 58), (166, 122, 78), (240, 222, 190)],
    'mae_skin': [(44, 20, 4), (122, 52, 48), (176, 92, 78), (214, 140, 118), (243, 210, 184), (252, 228, 206), (255, 244, 230)],
}
MASTER = {
    'mae_hair': [(47, 26, 3), (112, 67, 41), (170, 123, 78), (208, 165, 97), (223, 186, 106), (255, 220, 153)],     # d2a45a hair (dirty blonde, golden)
    'pip_hair': [(45, 26, 8), (63, 33, 28), (86, 52, 39), (104, 69, 45), (130, 96, 63), (214, 180, 141)],      # 6a442a hair
    'gideon_buzz': [(44, 27, 10), (50, 38, 37), (67, 53, 49), (84, 69, 61), (111, 96, 85), (197, 181, 168)],     # 4a3a32 hair
    'mae_pink': [(46, 25, 17), (93, 50, 93), (157, 86, 134), (211, 108, 157), (242, 121, 161), (252, 199, 209)],     # d8689e hair
}
