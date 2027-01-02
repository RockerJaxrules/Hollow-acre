"""The bust characters: one parameter dict each. kit.py builds the figure from it, finish.py paints it, face.py draws the face.
Lambdas here are garment zones (s: the finish, P: figure-frame positions of a part's pixels) and the character's own hand touches."""
import numpy as np
from pal import ramp
from kit import chain_param

CLOTH = (.12, .27, .46, .74, .93)


def bare_from(arm, t0):
    """skin beyond param t0 along an arm's skeleton (1 = the elbow, 2 = the wrist)"""
    return lambda s, P: chain_param(P, s.fig['sk'][arm][:3]) > t0


def neck_v(z0=129, v=10, w=11):
    """the neck above an open collar: z0 at the back and sides, a V of depth v and half width w at the front"""
    return lambda s, P: P[:, 2] > z0 - np.clip(w - np.abs(P[:, 0]), 0, w) * (v / w) * (P[:, 1] < -6)


def gideon_hand(s):
    import hand_touches as ht
    ht.gideon(s)
    # a buzz cut is short hair over the scalp, not a knit cap: short irregular strokes a step lighter, growing out from the crown
    sel = s.where('buzz') & (s.line == 0) & (s.S > 1)
    ys, xs = np.nonzero(sel)
    if len(ys):
        cx = xs.mean(); rnd = np.random.RandomState(11)
        for i in rnd.permutation(len(ys))[:max(1, len(ys) // 11)]:
            y, x = ys[i], xs[i]; dx = 1 if x > cx + rnd.randint(-2, 3) else -1
            for (X, Y) in ((x, y), (x + dx, y + 1)) if rnd.rand() < .7 else ((x, y), (x, y + 1), (x + dx, y + 2)):
                if 0 <= X < s.M.shape[1] and 0 <= Y < s.M.shape[0] and sel[Y, X]:
                    s.S[Y, X] = min(s.S[Y, X] + 1, 5); s.keep[Y, X] = True


def mae_hair(Hd):
    """Caitlyn: a side part on the near side, a fringe swept across to the far side, long locks framing the face and falling past the
    shoulders (the pink starts at the shoulders), the rest falling behind"""
    from kit import lock, hair_cap
    side = [(-40, 198), (-15, 197), (-8, 191), (4, 177), (14, 166), (40, 150), (40, 240), (-40, 240)]
    cap = hair_cap(Hd, side, [(-40, 140), (40, 140), (40, 240), (-40, 240)], th=5.5)
    from kit import curtain
    T = dict(taper=3.0)
    near = [(2, -4, -12), (2, -4, -15), (1, -4, -15), (1, -3, -15), (0, -2, -14), (0, -1, -12)]
    far = [(-1, -3, -12), (-1, -3, -15), (-1, -2, -15), (0, -2, -15), (0, -1, -14), (0, 0, -12)]
    back = [(0, 3, -16), (0, 2, -18), (0, 1, -18), (0, 0, -18), (0, 0, -16)]
    L = [
        # the fringe, swept from the part to the far side
        *curtain(Hd, (78, 30), (72, 46), (30, -56), (44, -28), [(-1, -3, -8)], n=4, r=(4.4, .7), mid=-8, seed=1, off=.2),
        # the far front curtain: frames the far side of the face, down over the far shoulder
        *curtain(Hd, (82, 8), (70, -40), (22, -72), (16, -96), far, n=3, r=(5.6, 1.0), seed=2, **T),
        # the near front curtain: frames the near side of the face, down in front of the near shoulder onto the chest
        *curtain(Hd, (72, 46), (62, 64), (24, 68), (16, 92), near, n=4, r=(5.6, 1.0), seed=3, **T),
        # the back: the rest falls behind the shoulders
        *curtain(Hd, (84, 60), (84, 170), (26, 110), (28, 175), back, n=4, r=(6.0, 1.4), seed=4, off=.22, **T),
        *curtain(Hd, (84, -60), (84, -170), (26, -110), (28, -175), back, n=4, r=(6.0, 1.4), seed=5, off=.22, **T),
    ]
    return cap, L


def pip_hair(Hd):
    """Everett: short sides and back, a side-swept brown fringe from a part on the near side"""
    from kit import lock, hair_cap
    side = [(-40, 181), (-15, 180), (-8, 175), (0, 163), (10, 151), (40, 140), (40, 230), (-40, 230)]
    cap = hair_cap(Hd, side, [(-40, 130), (40, 130), (40, 230), (-40, 230)], th=4.2)
    L = [
        lock(Hd, (76, 42), (30, -40), [(-1, -3, -5), (-1, -1, -3)], r=(4.6, .8), mid=-12, off=.14),
        lock(Hd, (80, 32), (36, -20), [(-1, -3, -5), (0, -1, -3)], r=(4.4, .7), mid=-14, off=.14),
        lock(Hd, (74, 52), (26, -56), [(-2, -2, -5), (-1, -1, -3)], r=(4.4, .8), mid=-10, off=.14),
        lock(Hd, (78, 22), (40, -2), [(0, -3, -5), (0, -1, -2)], r=(4.0, .6), mid=-12, off=.14),
        lock(Hd, (70, 60), (28, -66), [(-2, -1, -6)], r=(4.2, .8), mid=-6, off=.14),
        lock(Hd, (80, 48), (34, 10), [(1, -3, -4)], r=(3.8, .6), mid=-12, off=.14),
        lock(Hd, (72, 66), (40, 70), [(1, -1, -4)], r=(3.6, .7), off=.12),
        lock(Hd, (88, 120), (70, 160), [(0, 3, 2)], r=(3.6, .8), off=.22),      # the messy top: short locks that round the head
        lock(Hd, (86, -150), (66, -120), [(-1, 3, 2)], r=(3.4, .8), off=.22),
        lock(Hd, (80, 0), (30, 160), [], r=(3.6, 1.2), off=.08),
        lock(Hd, (82, 90), (28, 120), [], r=(3.4, 1.2), off=.08),
        lock(Hd, (82, -90), (28, -120), [], r=(3.4, 1.2), off=.08),
        lock(Hd, (74, 130), (22, 175), [], r=(3.2, 1), off=.07),
        lock(Hd, (74, -130), (22, -175), [], r=(3.2, 1), off=.07),
        lock(Hd, (70, 70), (34, 96), [(1, 0, -3)], r=(3.0, .8), off=.09),
        lock(Hd, (70, -70), (34, -96), [(-1, 0, -3)], r=(3.0, .8), off=.09),
        lock(Hd, (85, 45), (52, 80), [], r=(3.4, 1), off=.1),
        lock(Hd, (85, -40), (52, -80), [], r=(3.4, 1), off=.1),
        lock(Hd, (84, 160), (44, -150), [], r=(3.4, 1), off=.08),
    ]
    return cap, L


def tank_mask(s, P):
    """Caitlyn's black tank: a low scoop neck at the front, straps over the shoulders, the armholes cut, down to the belt"""
    x, y, z = P[:, 0], P[:, 1], P[:, 2]; ax = np.abs(x)
    front = y < 1
    neck = np.where(front, 103.5 + 1.25 * ax ** 1.06, 127)
    strap = (ax > 10.5) & (ax < 18.5) & (z < 141)
    arm_edge = 25 - np.clip(z - 110, 0, 40) * .55
    body = (z < neck) & ~((ax > arm_edge) & (z > 106))
    return (body | strap) & (z >= 57)


def mae_pre(s):
    s.notch_tips(('hair', 'pink'))


def mae_hand(s):
    import hand_touches as ht
    ht.mae(s)


def pip_hand(s):
    import hand_touches as ht
    ht.pip(s)


HAIR_K = dict(sh=(.84, .72, .78), sh2=(.7, .56, .66), dp=(.56, .42, .54), lt=.32, hi=.58)


CHARS = {
    'gideon': dict(
        name='Gideon', body='broad', pose='fold', head='gideon', turn=27, head_turn=0, head_tilt=2, head_fwd=6, head_scale=1.24, shift=-4, zoom=1.0, drop=10,
        beard=True, hair='buzz', hand_s=1.35,
        fold=dict(eR=(6, -33, -53), eL=(-6, -31, -55), wR=(14, -47, 86), wL=(-12, -44, 71),
                  fR=(1, .4, .25), nR=(0, -1, .35), fL=(-.85, .2, .5), nL=(-.25, -1, .25)),
        garments3d=[dict(kind='apron'), dict(kind='kerchief'), dict(kind='rolls')],
        mats=dict(
            skin=dict(cols=ramp('#b07a58', sh=(.86, .76, .82), sh2=(.73, .6, .68), dp=(.6, .46, .54), lt=.26, ol=(40, 20, 4), ol_t=.94),
                      kind='skin', thr=(.1, .24, .42, .76, .95), minsz=4),
            shirt=dict(cols=ramp('#c2ab84', lt=.3), thr=CLOTH),
            leather=dict(cols=ramp('#56392a', lt=.2, hi=.34, lift=4), thr=(.1, .22, .4, .7, .9), cap=6),
            kerch=dict(cols=ramp('#b8352b', lt=.26, hi=.45), thr=CLOTH),
            beard=dict(cols=ramp('#2a201b', sh=(.84, .8, .9), sh2=(.72, .66, .8), dp=(.6, .54, .7), lt=.14, hi=.24, lift=9),
                       kind='hair', thr=(.1, .26, .5, .8, .99), cap=5),
            stubble=dict(cols=ramp('#6e5446', lt=.12, hi=.2), kind='hair', cap=5, minsz=2),
            buzz=dict(cols=ramp('#30251f', sh=(.84, .8, .9), sh2=(.72, .66, .8), dp=(.6, .54, .7), lt=.12, hi=.2, lift=9),
                      kind='hair', thr=(.1, .3, .55, .85, .99), cap=5, minsz=4),
            metal=dict(cols=ramp('#9a948c', lt=.4, hi=.7), kind='metal', thr=(.1, .25, .45, .7, .85)),
        ),
        stubble=('buzz', 'skin', 'stubble'),
        zones={
            'torso': ['shirt', ('skin', neck_v())],
            'head': ['skin'],
            'armR': ['shirt', ('skin', bare_from('armR', 1.2))],
            'armL': ['shirt', ('skin', bare_from('armL', 1.2))],
            'apron': ['leather'], 'kerch': ['kerch'], 'rollR': ['shirt'], 'rollL': ['shirt'],
            'beard': ['beard'], 'stache': ['beard'], 'hairbase': ['buzz'],
        },
        lines=dict(depth=2.4, crease=.58, lit_outline=.12, rank={'leather': 3, 'kerch': 3, 'shirt': 2, 'beard': 2, 'buzz': 2}),
        hand=gideon_hand,
        face=dict(style='man', mouth='line', mouth_w=5, mouth_over=('head', 'beard', 'stache'), brow_arch=.5, brow_gap=0, lips=True,
                  cols=dict(lash='#1a100c', sclera='#e6dcd2', iris1='#8a5a36', iris2='#64402a', iris3='#3a2216', pupil='#170c08',
                            glint='#fff6e8', brow='#1c1410', mouth_line='#2a1410', lip1='#9a5a4c', lip2='#7a4036', lip3='#5a2c26')),
    ),
    'mae': dict(
        name='Caitlyn', body='woman', pose='hip', head='mae', turn=24, head_turn=4, head_tilt=1, head_fwd=4, head_scale=1.3, shift=-8, zoom=1.0, drop=16,
        hair_fn=mae_hair, hand_s=1.0,
        hip=dict(eL=(30, 14, -42), wL=(29, 2, 55), fL=(-.15, -.7, -.7), nL=(1, .1, -.15), tL=(0, .9, .4),
                 eR=(-7, 3, -54), wR=(7, -13, -44)),
        mats=dict(
            skin=dict(cols=ramp('#f3d2b8', sh=(.9, .8, .84), sh2=(.8, .66, .72), dp=(.68, .52, .6), lt=.22, ol=(44, 20, 4), ol_t=.94),
                      kind='skin', thr=(.1, .24, .42, .76, .95), minsz=4, cel=dict(hi=.95, hi_amb=.75)),
            hair=dict(cols=ramp('#c9a062', **HAIR_K), kind='hair', cel=dict(hi=.8, hi2=.95)),
            pink=dict(cols=ramp('#d8689e', sh=(.92, .82, .9), sh2=(.84, .7, .82), dp=(.74, .58, .72), lt=.32, hi=.58), kind='hair',
                      cel=dict(hi=.8, hi2=.95)),
            tank=dict(cols=['#160e08', '#15121a', '#1d1a24', '#27232f', '#322d3c', '#4a4258', '#625872'], cel=dict(term=.1, band=.4, hi=.9, sh2=.4)),
            jeans=dict(cols=ramp('#56729e', lt=.24, hi=.4)),
            belt=dict(cols=ramp('#7a4e30', lt=.26, hi=.44), cap=5),
            metal=dict(cols=ramp('#c8ccd4', lt=.4, hi=.7), kind='metal'),
        ),
        zones={
            'torso': ['skin', ('tank', tank_mask), ('belt', lambda s, P: (P[:, 2] < 57) & (P[:, 2] >= 50.5)), ('jeans', lambda s, P: P[:, 2] < 50.5)],
            'head': ['skin'], 'armR': ['skin'], 'armL': ['skin'],
            'hairbase': ['hair'], 'hairback': ['hair', ('pink', lambda s, P: P[:, 2] < 138 + 4 * np.sin(P[:, 0] * .55))],
        },
        pre_lines=mae_pre, rim_inside=['tank'], shine=dict(mats=('hair', 'pink'), bands=((60, 72), (18, 26))),
        lines=dict(depth=2.4, crease=.6, lit_outline=.12, rank={'tank': 3, 'belt': 4, 'jeans': 3}),
        hand=mae_hand,
        face=dict(style='woman', lips=True, lip_full=True, mouth_w=6, brow_arch=1.2, blush_base=.6,
                  cols=dict(lash='#1c1218', sclera='#f4eeea', iris1='#a2b2a2', iris2='#76897d', iris3='#465650', pupil='#1e2622',
                            glint='#ffffff', brow='#8a6048', lip1='#c43a48', lip2='#9a2836', lip3='#6e1a26', mouth_line='#6e1a26'),
                  glasses=dict(col='#141016', w=19, h=15, t=2, r=2.8, far_k=.74, dx=0, dy=0, bridge_y=3, temple_y=3, glare=True)),
    ),
    'pip': dict(
        name='Everett', body='child', pose='fold', head='pip', turn=24, head_turn=4, head_tilt=0, head_fwd=3, head_scale=1.26, shift=-2, zoom=1.0, drop=2,
        hair_fn=pip_hair, hand_s=.95, collar=dict(neck_z=(129, 137), flap=11), sleeve_folds=False,
        fold=dict(eR=(3, -21, -42), eL=(-3, -20, -44), wR=(6, -30, 96), wL=(-8, -28, 88),
                  fR=(1, .55, .2), nR=(0, -.5, 1), fL=(-.85, .25, .45), nL=(-.25, -1, .25), curlL=(.55, .7, .45)),
        mats=dict(
            skin=dict(cols=ramp('#f0cdb2', sh=(.9, .8, .84), sh2=(.8, .66, .72), dp=(.68, .52, .6), lt=.22, ol=(44, 20, 4), ol_t=.94),
                      kind='skin', thr=(.1, .24, .42, .76, .95), minsz=4, cel=dict(hi=.95, hi_amb=.75)),
            hair=dict(cols=ramp('#6a442a', **dict(HAIR_K, lt=.28, hi=.5)), kind='hair', cel=dict(hi=.8, hi2=.95)),
            polo=dict(cols=ramp('#4c8a50', lt=.26, hi=.42)),
            shorts=dict(cols=ramp('#86888e', lt=.24, hi=.4)),
            metal=dict(cols=ramp('#e8e4dc', lt=.3, hi=.6), kind='metal'),
        ),
        zones={
            'torso': ['polo', ('skin', lambda s, P: P[:, 2] > 133), ('shorts', lambda s, P: P[:, 2] < 44)],
            'head': ['skin'], 'collar': ['polo'],
            'armR': ['polo', ('skin', bare_from('armR', .62))], 'armL': ['polo', ('skin', bare_from('armL', .62))],
            'hairbase': ['hair'], 'hairback': ['hair'],
        },
        lines=dict(depth=2.2, crease=.6, lit_outline=.12, rank={'polo': 2, 'shorts': 3}),
        shine=dict(mats=('hair',), bands=((58, 70),)),
        hand=pip_hand,
        face=dict(style='child', lips=False, mouth_w=4, brow_arch=.6, blush_base=.3,
                  expr={'neutral': dict(iris=(-1.6, 0), brow_f=(1.6, .5), brow_n=(-.6, -1), mouth='side', side_dx=-1, lid=.6),
                        'happy': dict(eye='smile', mouth='grin', blush=1.0)},
                  cols=dict(lash='#2a1a16', sclera='#f4eeea', iris1='#98aaa8', iris2='#71878a', iris3='#44565a', pupil='#1c2426',
                            glint='#ffffff', brow='#5a3826', mouth_line='#8a4a42'),
                  glasses=dict(col='#2a2024', w=18, h=16, t=2, r=7.0, far_k=.74, dx=0, dy=0, bridge_y=4, temple_y=4, glare=True)),
    ),
}


import chars_drill   # noqa: E402  (the drill variants, plan F5)
chars_drill.add(CHARS)
