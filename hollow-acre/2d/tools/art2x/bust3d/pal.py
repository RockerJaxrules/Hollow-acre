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
