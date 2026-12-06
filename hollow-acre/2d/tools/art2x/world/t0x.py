"""t0x: the No. 9 seen from outside (T0): the engine and two carriages on the viaduct, by day and at night, at the game's
2x scale in the locked rim postcard's look (W1 v3 r4: the stone viaduct, the gorge falling away into a cool haze, the
valley far below with mist lying in it), with the player on the bank for scale.

The engine is a 4-4-0 of about 1905 (pilot, cylinders, two pairs of drivers with their rods, a straight stack, the box
headlamp, bell, sand and steam domes, the cab) and its tender lettered for the Company; the carriages are drawn from their
own floor plans (t0.py): the mail car (car 4: the sliding door with the catcher arm, few windows) and the Third
open-section sleeper (car 13: one window per section on its near side, where the sections are). One Company livery, the
class in the lining (Third and the head end plain); clerestory roofs with deck lights, bellows gangways, 4-wheel bogies.
By night (the plan's night-horror state) the lamps are out along the train but for the one by berth 197 and the mail
clerk's desk; the cab's fire lights the steam from below and the headlamp throws its beam ahead.
"""
import os, sys, math
import numpy as np
from PIL import Image
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from wk import Sprite, RAMPS, hx, poly, ellipse, soft_ellipse, hash2, vnoise, poisson
import t0
import pc2x as P

R_ = t0.R_
RAIL = 4                                   # px from a sprite's bottom to the rail top


def rodwheel(S, x, y, cx, cy, r, mat='castiron', spokes=12, ang=0.0, counter=True, rim='iron'):
    """a spoked wheel side on: the tyre lit along its upper-left arc and dark under, the rim, the spokes each with a lit
    edge, the dark between them, the hub with its brass cap, a counterweight on a driver"""
    d = np.hypot(x - cx, y - cy)
    a = np.arctan2(y - cy, x - cx)
    lit = np.cos(a + 2.3)                                         # +1 toward the upper left
    tyre = (d < r) & (d >= r - 4)
    S.put(tyre, rim, np.where(lit > .55, 5, np.where(lit > 0, 4, np.where(lit > -.6, 2, 1))))
    S.put((d < r - 4) & (d >= r - 6), mat, np.where(lit > .3, 3, 2))
    k = ((a - ang) * spokes / (2 * np.pi)) % 1
    sp = (d < r - 6) & (d > 6) & (np.abs(k - .5) > .36)
    S.put((d < r - 6) & (d > 6) & ~sp, 'band', 0)
    S.put(sp, mat, np.where(k < .14, 4, 3))
    if counter:
        cw = (d < r - 6) & (d > r * .4) & (np.cos(a - ang - np.pi) > .7)
        S.put(cw, mat, np.where(lit > 0, 3, 2))
    S.put(d <= 7, mat, np.where(lit > 0, 4, 3))
    S.put(d <= 3, 'brass', np.where(lit > 0, 5, 3))


def smoke_column(out, x0, y0, n=16, seed=0, scale=1.6, drift=1.0, col_lit=(.86, .84, .84), col_mid=(.68, .67, .7),
                 col_sh=(.5, .5, .55), alpha=.9, t=0.0, W=None, H=None):
    """S0's smoke (STANDARD 12.5 and 12.8): solid lumpy puffs, never a blur, each overlapping the next so the smoke is
    one column, lit on the upper left and shaded on the lower right, leaning back off the stack as the train runs"""
    H, W = out.shape[:2]
    rng = np.random.RandomState(seed)
    params = []
    for _ in range(n):
        lobes = [(0.0, 0.0, 1.0)] + [((rng.rand() - .5) * 1.3, (rng.rand() - .6) * 1.0, .45 + rng.rand() * .35) for _ in range(2 + rng.randint(2))]
        params.append((rng.rand() * 2 * math.pi, .85 + rng.rand() * .3, lobes, (rng.rand() - .5) * .5 / n))
    order = sorted(range(n), key=lambda i: -((t + i / n + params[i][3]) % 1.0))
    for i in order:
        wob, sz, lobes, jit = params[i]
        f = ((t + i / n + jit) % 1.0)
        r = (7 + 26 * f ** .8) * sz * scale
        cx = x0 + (40 + 520 * drift) * f ** 1.25 + 10 * math.sin(f * 4.2 + 1.0) * f + 3 * math.sin(wob + f * 6)
        cy = y0 - 130 * f ** .7 * scale - 2
        a = alpha * (1 - f) ** 1.1
        for (lx, ly, lr) in lobes:
            ccx, ccy, rr_ = cx + lx * r, cy + ly * r, r * lr
            xx0, xx1 = max(0, int(ccx - rr_ - 1)), min(W, int(ccx + rr_ + 2))
            yy0, yy1 = max(0, int(ccy - rr_ - 1)), min(H, int(ccy + rr_ + 2))
            if xx0 >= xx1 or yy0 >= yy1:
                continue
            YY, XX = np.mgrid[yy0:yy1, xx0:xx1].astype(np.float32) + .5
            m = ((XX - ccx) / rr_) ** 2 + ((YY - ccy) / rr_) ** 2 <= 1
            gu, gv = (XX - cx) / (r * 1.2), (YY - cy) / (r * 1.2)
            c = np.where(((gu * -.6 + gv * -.8) > .2)[..., None], np.array(col_lit),
                         np.where(((gu * .6 + gv * .8) > .3)[..., None], np.array(col_sh), np.array(col_mid)))
            reg = out[yy0:yy1, xx0:xx1]
            out[yy0:yy1, xx0:xx1] = np.where(m[..., None], reg * (1 - a) + c * a, reg)
    return out


def engine(night=False, phase=0.0):
    """the No. 9's engine, facing left; (Sprite, (W, H, AX, AY), firebox point, headlamp point, stack top)"""
    W, H = 600, 260
    S = Sprite(W, H)
    x, y = S.grid()
    Rl = H - RAIL                                   # the rail
    u = lambda hh: Rl - hh                           # height above the rail -> y
    blk = 'castiron'
    # the pilot: slats raked forward from the beam to the rail
    pil = poly(x, y, [(4, u(4)), (70, u(4)), (70, u(58)), (40, u(58))])
    S.put(pil, blk, 2)
    S.put(pil & (((x + (Rl - y) * .55).astype(int) % 7) < 2), blk, 4)
    S.put(R_(x, y, 30, u(66), 98, u(54)), 'livery', np.where(y < u(64), 4, 3))           # the buffer beam
    S.put(R_(x, y, 20, u(62), 32, u(56)), 'iron', 3)                                      # the coupler
    # frames, running board, cylinders
    S.put(R_(x, y, 70, u(70), 450, u(50)), blk, 1)
    S.put(R_(x, y, 92, u(80), 452, u(72)), blk, np.where(y < u(79), 4, 2))
    S.put(R_(x, y, 92, u(73), 452, u(72)), 'brass', 3)
    cyl = R_(x, y, 104, u(78), 184, u(36))
    S.put(cyl, blk, np.where(x < 110, 4, np.where(y < u(74), 4, 3)))
    S.put(R_(x, y, 104, u(60), 184, u(58)) | R_(x, y, 104, u(46), 184, u(44)), 'brass', 3)
    S.put(R_(x, y, 112, u(92), 178, u(78)), blk, 3)                                       # the steam chest
    # boiler and smokebox
    bc, br = 136, 40
    boiler = R_(x, y, 160, u(bc + br), 440, u(bc - br))
    tb = (y - u(bc)) / br
    # a cylinder lit from above-left: a bright line a third of the way down, the jacket rolling into shade below
    S.put(boiler, 'slate', np.where(tb < -.8, 3, np.where(tb < -.55, 4, np.where(tb < -.38, 5, np.where(tb < .05, 4,
                                    np.where(tb < .45, 3, np.where(tb < .8, 2, 1)))))))
    soot = boiler & (hash2((x // 3).astype(int), np.zeros_like(x, dtype=int), 41) > .7) & (tb < -.2) & (x < 260)
    S.put(soot & (hash2((x // 3).astype(int), (y // 9).astype(int), 42) > .4), 'slate', 2)
    for bx in (210, 280, 350, 420):
        S.put(R_(x, y, bx, u(bc + br), bx + 3, u(bc - br)) & boiler, 'brass', np.where(tb < -.3, 5, 3))
    sbox = R_(x, y, 96, u(bc + br + 4), 172, u(bc - br - 2))
    S.put(sbox, blk, np.where(tb < -.7, 3, np.where(tb < -.4, 4, np.where(tb < .2, 3, np.where(tb < .7, 2, 1)))))
    S.put(sbox & (hash2((x // 2).astype(int), np.ones_like(x, dtype=int), 43) > .75) & (tb < .3), blk, 1)      # soot runs
    S.put(R_(x, y, 92, u(bc + br + 2), 98, u(bc - br)), blk, 4)
    S.put(ellipse(x, y, 132, u(bc), 10, 10) & sbox, 'brass', 3)                           # the number plate boss
    t0.stamp_text(S, '9', 131, u(bc) - 3, 'iron', 1)
    # the stack, the headlamp, the bell, the domes, the whistle, the handrail
    stack = R_(x, y, 120, u(232), 146, u(bc + br))
    S.put(stack, blk, np.where(x < 126, 4, np.where(x > 140, 2, 3)))
    S.put(poly(x, y, [(114, u(236)), (152, u(236)), (148, u(226)), (118, u(226))]), blk, np.where(x < 124, 4, 3))
    S.put(R_(x, y, 112, u(240), 154, u(235)), blk, 2)
    S.put(R_(x, y, 96, u(214), 128, u(182)), blk, 3)                                      # the headlamp's box
    S.put(R_(x, y, 92, u(210), 100, u(186)), 'lit' if night else 'glass', 5 if night else 4)
    S.put(R_(x, y, 100, u(222), 124, u(214)), blk, 4)
    S.put(R_(x, y, 104, u(212), 122, u(204)), 'brass', 4)
    bell = ellipse(x, y, 214, u(bc + br + 12), 9, 10) & (y < u(bc + br + 4))
    S.put(bell, 'brass', np.where(x < 211, 5, np.where(x > 218, 3, 4)))
    S.put(R_(x, y, 205, u(bc + br + 6), 223, u(bc + br)), blk, 3)
    for (dx, dr, dh) in ((270, 18, 22), (350, 20, 28)):
        dm = (((x - dx) / dr) ** 2 + ((y - u(bc + br)) / dh) ** 2 <= 1) & (y < u(bc + br - 2))
        S.put(dm, blk, np.where(x < dx - 6, 4, np.where(x > dx + 8, 2, 3)))
        S.put(dm & (y < u(bc + br + dh - 6)), 'brass', np.where(x < dx - 4, 5, 4))
    S.put(R_(x, y, 410, u(bc + br + 26), 414, u(bc + br)), 'brass', 4)
    S.put(R_(x, y, 160, u(bc + 10), 440, u(bc + 8)), 'brass', 4)
    # the cab
    cab = R_(x, y, 440, u(214), 566, u(76))
    S.put(cab, 'livery', np.where(x < 446, 4, 3))
    S.put(cab & ((np.abs(x - 448) < 1) | (np.abs(x - 558) < 1) | (np.abs(y - u(84)) < 1) | (np.abs(y - u(160)) < 1)), 'gold', 4)
    S.put(R_(x, y, 452, u(200), 498, u(166)) | R_(x, y, 508, u(200), 552, u(166)), 'lit' if night else 'glass', 3 if night else 4)
    S.put(R_(x, y, 432, u(224), 574, u(214)), blk, np.where(y < u(222), 4, 2))             # the roof
    S.put(R_(x, y, 520, u(76), 528, u(30)), 'iron', 3)                                     # the step
    m = t0.text_mask('9', scale=3)
    for (r, c) in zip(*np.nonzero(m)):
        S.px(int(498 + c), int(u(140) + r), 'gold', 4)
    S.put(R_(x, y, 440, u(84), 566, u(76)), 'livery', 2)
    for wx0 in (452, 508):                                                       # the cab windows' sashes
        S.put(R_(x, y, wx0 + 21, u(200), wx0 + 23, u(166)) | R_(x, y, wx0, u(184), wx0 + 44, u(182)), 'livery', 2)
    fb = R_(x, y, 432, u(86), 470, u(40))                                        # the firebox under the cab
    S.put(fb, blk, np.where(x < 436, 4, 2))
    S.put(R_(x, y, 438, u(56), 464, u(46)), 'flame' if night else blk, 3 if night else 1)
    S.put(R_(x, y, 440, u(88), 566, u(84)), blk, 3)
    # the wheels: leading truck and drivers, the rods
    for cx in (62 + 40, 162):
        rodwheel(S, x, y, cx, u(23), 23, ang=phase, counter=False)
    for cx in (268, 382):
        rodwheel(S, x, y, cx, u(45), 45, ang=phase)
    cr = 22
    p1 = (268 + cr * math.cos(phase), u(45) + cr * math.sin(phase))
    p2 = (382 + cr * math.cos(phase), u(45) + cr * math.sin(phase))
    srod = (np.abs(y - (p1[1])) < 3) & (x >= p1[0] - 3) & (x < p2[0] + 3)
    S.put(srod, 'iron', np.where(y < p1[1] - 1.5, 5, np.where(y > p1[1] + 1.5, 2, 4)))      # the side rod, lit on top
    S.put(R_(x, y, 184, u(60), 238, u(57)) | R_(x, y, 184, u(47), 238, u(44)), 'iron', 4)   # the crosshead guides
    xh = 186 + 24 * (1 + math.cos(phase)) / 2
    yy0 = u(52)
    mr = poly(x, y, [(xh, yy0 - 3), (p2[0], p2[1] - 3), (p2[0], p2[1] + 3), (xh, yy0 + 3)])
    S.put(mr, 'iron', 3)
    S.put(mr & (np.abs(y - (yy0 + (p2[1] - yy0) * (x - xh) / max(1, p2[0] - xh)) + 1.5) < .8), 'iron', 5)   # its lit edge
    S.put(R_(x, y, xh - 7, yy0 - 7, xh + 7, yy0 + 7), 'iron', np.where((x < xh - 4) | (y < yy0 - 4), 5, 3))   # the crosshead
    S.put(R_(x, y, 184, yy0 - 1, xh, yy0 + 1), 'iron', 5)                                    # the piston rod
    S.outline(lit_step=None)
    fire = (480, u(56))
    return S, (W, H, 0, Rl), fire, (92, u(198)), (133, u(240))


def tender(night=False, phase=0.0):
    W, H = 380, 220
    S = Sprite(W, H)
    x, y = S.grid()
    Rl = H - RAIL
    u = lambda hh: Rl - hh
    body = R_(x, y, 10, u(160), 370, u(60))
    S.put(body, 'livery', np.where(x < 16, 4, np.where(y > u(66), 2, 3)))
    for k_ in range(9):                                                # rust and grime run down from the rivet seams
        rx_ = 30 + k_ * 38 + (k_ * 13) % 17
        S.put(body & (np.abs(x - rx_) < 1) & (y > u(150)) & (y < u(150) + 10 + (k_ * 7) % 22), 'livery', 1)
    S.put(body & ((np.abs(y - u(152)) < 1) | (np.abs(y - u(70)) < 1) | (np.abs(x - 18) < 1) | (np.abs(x - 362) < 1)), 'gold', 4)
    S.put(R_(x, y, 4, u(166), 376, u(158)), 'castiron', np.where(y < u(164), 4, 2))
    coal = (y < u(160)) & (y > u(160) - 22 + 14 * ((x - 190) / 180) ** 2) & (x > 14) & (x < 366)
    S.put(coal, 'castiron', np.where(hash2((x // 3).astype(int), (y // 3).astype(int), 5) > .6, 3, 1))
    m = t0.text_mask('MARROW & NORTHERN', scale=2)
    for (r, c) in zip(*np.nonzero(m)):
        S.px(int(70 + c), int(u(124) + r), 'gold', 4)
    m = t0.text_mask('NO. 9', scale=3)
    for (r, c) in zip(*np.nonzero(m)):
        S.px(int(160 + c), int(u(102) + r), 'gold', 4 if r % 3 else 5)
    S.put(R_(x, y, 4, u(62), 376, u(52)), 'castiron', 2)
    for (b0) in (40, 260):
        S.put(R_(x, y, b0, u(48), b0 + 80, u(30)), 'castiron', 3)
        S.put(R_(x, y, b0 + 30, u(40), b0 + 50, u(26)), 'castiron', 2)
        for cx in (b0 + 14, b0 + 66):
            rodwheel(S, x, y, cx, u(23), 23, ang=phase, counter=False, spokes=10)
    S.outline(lit_step=None)
    return S, (W, H, 0, Rl)


def carriage(car, night=False, lit_x=(), phase=0.0):
    """a carriage from its floor plan, its near side toward us: the windows where its near windows are, doors at the
    vestibules with the class numeral, the car number at both ends, the Company's name on the letterboard, the lining by
    class, the clerestory with its deck lights, the truss rods, two 4-wheel bogies"""
    W, H = t0.L, 250
    S = Sprite(W + 12, H)
    x, y = S.grid()
    Rl = H - RAIL
    u = lambda hh: Rl - hh
    FL = 62                                           # the floor above the rail
    top = FL + 150
    side = R_(x, y, 0, u(top), W, u(FL - 6))
    tg = (x.astype(int) % 6) < 1
    S.put(side, 'livery', np.where(tg, 2, np.where(x < 4, 4, 3)))
    K = car.K
    lin = K['lining']
    for bx in range(t0.T, W - t0.T, 48):                          # the panels' beading
        S.put(side & (np.abs(x - bx) < .6) & (y > u(top - 16)) & (y < u(FL + 30)), 'livery', 1)
    S.put(side & (np.abs(y - u(FL + 30)) < 1.5), 'livery', np.where(y < u(FL + 30), 4, 2))
    S.put(side & (y < u(top - 2)) & (y >= u(top)), 'livery', 1)
    S.put(side & (y >= u(top - 2)) & (y < u(top - 6)), 'livery', 2)
    if lin:
        mat = 'gold' if lin == 'gold' else 'yline'
        frame = side & ((np.abs(y - u(FL + 34)) < 1) | (np.abs(y - u(top - 14)) < 1))
        S.put(frame, mat, 4)
    S.put(R_(x, y, 0, u(top + 4), W, u(top - 2)), 'livery', np.where(y < u(top + 2), 4, 2))   # the eaves
    S.put(R_(x, y, 20, u(top + 14), W - 20, u(top + 4)), 'slate', np.where(y < u(top + 12), 4, 3))   # the lower roof
    cl = R_(x, y, 60, u(top + 32), W - 60, u(top + 14))
    S.put(cl, 'livery', 3)
    for k in range(int((W - 140) / 48)):
        cx = 90 + k * 48
        S.put(R_(x, y, cx - 8, u(top + 28), cx + 8, u(top + 18)), 'lit' if (night and any(abs(cx - lx) < 60 for lx in lit_x)) else 'glass',
              4 if night else 4)
    S.put(R_(x, y, 50, u(top + 38), W - 50, u(top + 32)), 'slate', np.where(y < u(top + 36), 4, 2))
    # the letterboard
    S.put(R_(x, y, 120, u(top - 2), W - 120, u(top - 18)), 'livery', 2)
    m = t0.text_mask('MARROW & NORTHERN', scale=2)
    for (r, c) in zip(*np.nonzero(m)):
        S.px(int(W / 2 - m.shape[1] / 2 + c), int(u(top - 6) + r), 'gold' if lin == 'gold' else 'yline', 4)
    # windows from the near side of its floor plan
    S.put(side & ((np.abs(y - u(FL + 36)) < .6) | (np.abs(y - u(top - 12)) < .6)) & (x > 70) & (x < W - 70), 'livery', 5)  # lining
    rw = np.random.RandomState(car.number)
    faces = []
    for j, wx in enumerate(car.near_windows):
        gw = K['glass_w'] - 6
        w0 = R_(x, y, wx - gw / 2 - 3, u(FL + t0.GTOP + 4), wx + gw / 2 + 3, u(FL + t0.SILL - 4))
        S.put(w0, 'livery', 4)
        g = R_(x, y, wx - gw / 2, u(FL + t0.GTOP), wx + gw / 2, u(FL + t0.SILL))
        on = night and any(abs(wx - lx) < 70 for lx in lit_x)
        S.put(g, 'lit' if on else 'glass', np.where(y < u(FL + t0.GTOP - 10), 5, 4) if on else (1 if night else np.where((x - wx) + (y - u(FL + t0.GTOP)) * .5 < 0, 5, 4)))
        kind_ = rw.choice(['clear', 'clear', 'blind', 'half', 'face']) if not on else 'clear'
        if kind_ in ('blind', 'half'):                                 # a blind drawn (all or half way)
            bl_ = R_(x, y, wx - gw / 2, u(FL + t0.GTOP), wx + gw / 2, u(FL + t0.GTOP - (40 if kind_ == 'blind' else 20)))
            S.put(bl_, 'buff', np.where((y.astype(int) % 6) == 0, 2, 3 if night else 4))
            S.put(bl_ & (np.abs(y - u(FL + t0.GTOP - (40 if kind_ == 'blind' else 20))) < 1.2), 'cloth', 2)
        elif kind_ == 'face' and not night:
            faces.append((wx, u(FL + t0.SILL + 12)))
        if night and not on:                                             # rain on the dark glass
            drops = g & (hash2(x.astype(int), y.astype(int), 31 + j) > .985)
            S.put(drops, 'glass', 5)
        if car.cls in ('third', 'sleep3', 'mail'):
            S.put(R_(x, y, wx - gw / 2, u(FL + t0.SILL + 27), wx + gw / 2, u(FL + t0.SILL + 25)), 'livery', 3)
    if car.cls == 'mail':                               # the sliding door, the catcher arm, MAIL
        S.put(R_(x, y, 470, u(top - 24), 600, u(FL - 4)), 'livery', np.where(x < 474, 4, 2))
        S.put(R_(x, y, 470, u(top - 26), 600, u(top - 24)), 'iron', 3)
        S.put(R_(x, y, 534, u(top - 24), 536, u(FL - 4)), 'livery', 1)
        S.put(R_(x, y, 606, u(top - 10), 612, u(FL + 6)), 'castiron', 3)
        S.put(poly(x, y, [(612, u(top - 30)), (650, u(top - 42)), (652, u(top - 36)), (612, u(top - 22))]), 'castiron', 3)
        m = t0.text_mask('RAILWAY POST OFFICE', scale=2)
        for (r, c) in zip(*np.nonzero(m)):
            S.px(int(160 + c), int(u(FL + 84) + r), 'yline', 4)
    for (fx_, fy_) in faces:                                            # a passenger looking out
        S.put(ellipse(x, y, fx_, fy_, 7, 8) & (y < fy_ + 5), 'skin2', np.where(x < fx_ - 1, 4, 3))
        S.put(ellipse(x, y, fx_, fy_ - 4, 8, 5) & (y < fy_ - 3), 'hblack', 2)
        S.put(R_(x, y, fx_ - 9, fy_ + 5, fx_ + 9, u(FL + t0.SILL)), 'iron', 2)
    # a lettered class panel by each door, handles and grab rails
    cls_txt = {'third': 'THIRD', 'sleep3': 'THIRD', 'second': 'SECOND', 'first': 'FIRST', 'dining': 'DINING', 'mail': 'MAIL'}[car.cls]
    m = t0.text_mask(cls_txt, scale=1)
    for px_ in (t0.T + 12, W - t0.T - 12 - m.shape[1] - 6):
        S.put(R_(x, y, px_, u(FL + 30), px_ + m.shape[1] + 6, u(FL + 20)), 'livery', 2)
        for (r, c) in zip(*np.nonzero(m)):
            S.px(int(px_ + 3 + c), int(u(FL + 28) + r), 'gold' if lin == 'gold' else 'yline', 4)
    # the vestibule doors, the class numeral, the car number at both ends
    for vx in (0, W - t0.T):
        S.put(R_(x, y, vx + t0.T - 18, u(FL + 70), vx + t0.T - 14, u(FL + 64)), 'brass', 5)           # the handle
        for gx_ in (vx + 8, vx + t0.T - 9):                                                               # grab rails
            S.put(R_(x, y, gx_, u(FL + 110), gx_ + 2, u(FL + 20)), 'brass', np.where(x < gx_ + 1, 5, 3))
        d = R_(x, y, vx + 12, u(top - 20), vx + t0.T - 12, u(FL - 4))
        S.put(d, 'livery', np.where(x < vx + 15, 4, 2))
        S.put(R_(x, y, vx + 18, u(FL + 96), vx + t0.T - 18, u(FL + 56)), 'lit' if night and False else 'glass', 4 if not night else 1)
        num = {'third': '3', 'sleep3': '3', 'second': '2', 'first': '1', 'dining': '1', 'mail': ''}[car.cls]
        if num:
            m = t0.text_mask(num, scale=2)
            for (r, c) in zip(*np.nonzero(m)):
                S.px(int(vx + 29 + c), int(u(FL + 40) + r), 'gold' if lin == 'gold' else 'yline', 4)
        m = t0.text_mask(str(car.number), scale=2)
        for (r, c) in zip(*np.nonzero(m)):
            S.px(int(vx + (t0.T + 8 if vx == 0 else -16 - m.shape[1]) + c), int(u(top - 30) + r), 'yline', 4)
        for k in range(3):                              # the steps
            S.put(R_(x, y, vx + 14, u(FL - 10 - k * 14), vx + t0.T - 14, u(FL - 12 - k * 14)), 'iron', 3)
    # the underframe: the sole bar, truss rods, queen posts, the bogies
    S.put(R_(x, y, 0, u(FL - 4), W, u(FL - 14)), 'castiron', np.where(y < u(FL - 6), 3, 1))
    for (a_, b_) in ((150, 520), (630, 1000)):
        S.put(poly(x, y, [(a_, u(FL - 14)), (a_ + 70, u(FL - 40)), (b_ - 70, u(FL - 40)), (b_, u(FL - 14)), (b_ - 3, u(FL - 14)),
                          (b_ - 72, u(FL - 38)), (a_ + 72, u(FL - 38)), (a_ + 3, u(FL - 14))]), 'iron', 2)
    for b0 in (110, W - 230):
        S.put(R_(x, y, b0, u(50), b0 + 120, u(32)), 'castiron', 3)
        S.put(poly(x, y, [(b0, u(32)), (b0 + 20, u(44)), (b0 + 100, u(44)), (b0 + 120, u(32))]) & (y > u(46)), 'castiron', 2)
        S.put(R_(x, y, b0 + 50, u(46), b0 + 70, u(26)), 'castiron', 2)
        for cx in (b0 + 22, b0 + 98):
            rodwheel(S, x, y, cx, u(23), 23, ang=phase, counter=False, spokes=10)
    S.put(R_(x, y, W, u(top - 10), W + 12, u(FL + 6)), 'iron', np.where(((x.astype(int)) % 4) < 2, 2, 1))   # the bellows
    S.outline(lit_step=None)
    return S, (W + 12, H, 0, Rl)


def viaduct(w, h, seed=0):
    """the rim postcard's viaduct, laid by hand: courses of their own heights, every stone its own length and tone with a
    lit top edge and a dark mortar joint, quoins at the piers, the voussoirs fanned round each arch; nine arches, each
    its own span and rise, one patched, one with ivy, the stains and moss under the deck; the gorge shows through"""
    rr = np.random.RandomState(seed)
    S = Sprite(w, h)
    x, y = S.grid()
    S.put(R_(x, y, 0, 0, w, 44), 'stone', np.where(y < 4, 5, np.where(y < 22, 4, 3)))   # the parapet's coping, laid
    cj = R_(x, y, 0, 0, w, 44) & ((((x + (y > 22) * 31) % 62) < 1) | (np.abs(y - 22) < .6))
    S.put(cj, 'stone', 2)
    S.put(R_(x, y, 0, 40, w, 44), 'stone', 1)
    tone = np.full((h, w), 3, np.int8)
    joint = np.zeros((h, w), bool)
    yy = 44
    while yy < h:
        ch = int(rr.choice([14, 16, 18, 18, 20, 22]))
        xx = -int(rr.randint(0, 30))
        while xx < w:
            L_ = int(rr.choice([20, 24, 28, 32, 36, 40, 48]))
            t_ = int(rr.choice([3, 3, 3, 3, 3, 4, 2, 3]))
            x0_, x1_ = max(0, xx), min(w, xx + L_)
            if x0_ < x1_:
                tone[yy:yy + ch, x0_:x1_] = t_
                if rr.rand() < .4:
                    tone[yy:yy + 1, x0_:x1_] = min(5, t_ + 1)           # a weathered top edge catches the light
                joint[yy + ch - 1:yy + ch, x0_:x1_] = True
                joint[yy:yy + ch, max(0, x1_ - 1):x1_] = True
            xx += L_
        yy += ch
    body = R_(x, y, 0, 44, w, h)
    st = np.where(joint, 2, tone)
    deep = y > h * .62
    st = np.where(deep & (st > 1), st - 1, st)
    S.put(body, 'stone', st)
    for k in range(int(w / 60)):                                       # water stains run down from the deck's drains
        sx_ = rr.randint(w)
        ln = rr.randint(30, 140)
        S.put(R_(x, y, sx_, 44, sx_ + rr.randint(3, 7), 44 + ln) & body & (S.st > 1), 'stone', 2)
    for k in range(int(w / 140)):                                       # moss in a few clumps under the coping
        mx_ = rr.randint(w)
        S.put((((x - mx_) / rr.uniform(8, 18)) ** 2 + ((y - 46) / 4) ** 2 <= 1) & (y >= 44), 'moss', np.where(x < mx_, 4, 3))
    n = 9
    pier = 70
    sp_ = (w - pier * (n + 1)) / n                                      # real viaducts space their arches evenly
    arch_m = np.zeros(x.shape, bool)
    xx = pier
    weather = ['soot', 'stain', 'plain', 'patch', 'fallen', 'ivy', 'soot2', 'stain2', 'moss']
    rr2 = np.random.RandomState(seed + 5)
    for i in range(n):
        cx = xx + sp_ / 2
        ax_, ay_ = sp_ / 2, h - 130
        spring = h + 20
        arch = (((x - cx) / ax_) ** 2 + ((y - spring) / ay_) ** 2) < 1
        ring = ((((x - cx) / (ax_ + 18)) ** 2 + ((y - spring) / (ay_ + 18)) ** 2) < 1) & ~arch & (y > 44)
        vous = ((np.arctan2(y - spring, x - cx) * 13 / np.pi) % 1) < .12
        S.put(ring, 'stone', np.where(vous, 2, np.where(x < cx, 4, 3)))            # the voussoirs a step under paper pale
        kind = weather[i]
        side = (x - cx) * (1 if rr2.rand() < .5 else -1) > 0
        if kind.startswith('soot'):                                     # smoke from the engines has blackened it
            S.put(ring & side, 'stone', np.where(vous, 1, 2))
            sx_ = cx + rr2.uniform(-ax_ * .5, ax_ * .5)
            streak = body & ~arch & ~ring & (np.abs(x - sx_ - 3 * np.sin(y * .04)) < 10 + (y - 44) * .05) & (y < spring - ay_ - 4)
            S.put(streak & ~joint[:h, :w], 'stone', np.maximum(S.st - 1, 1))
        elif kind.startswith('stain'):                                  # water down the spandrel from the deck drain
            dx_ = cx + rr2.uniform(-ax_ * .6, ax_ * .6)
            S.put(body & ~arch & (np.abs(x - dx_ - 2 * np.sin(y * .05)) < 4 + (y - 44) * .02) & (y < spring - ay_ * .4), 'stone', 2)
        elif kind == 'patch':                                           # rebuilt in newer, paler stone
            S.put(body & ~arch & ~ring & (np.abs(x - cx - ax_ * .5) < 30) & (y > 70) & (y < 140) & ~joint[:h, :w], 'stone', 4)
            S.put(ring & side, 'stone', np.where(vous, 2, 4))
        elif kind == 'fallen':                                          # a voussoir gone, the dark of the hole
            hole = ring & (np.abs(np.arctan2(y - spring, x - cx) + 1.1) < .1)
            S.put(hole, 'band', 0)
        elif kind == 'ivy':
            for k_ in range(16):
                vx = cx + rr2.uniform(-ax_ - 30, ax_ + 30)
                ln = rr2.randint(40, 150)
                S.put((np.abs(x - vx - 2 * np.sin(y * .2 + k_)) < 2.4) & (y > 44) & (y < 44 + ln) & ~arch, 'moss', np.where(x < vx, 4, 3))
        elif kind == 'moss':
            S.put(ring & (y > spring - ay_ * .7) & (hash2((x // 3).astype(int), (y // 3).astype(int), 7) > .6), 'moss', 3)
        arch_m |= arch & (y > 44)
        xx += sp_ + pier
    S.mat[arch_m] = -1
    S.outline(lit_step=None)
    return S, arch_m


def scene(night=False, phase=0.0, t=0.0, cache_dir=None):
    """the frame, cropped to the train: the far bank behind the line (grass in soft patches, no speckle; a few pines and
    russet oaks set back so the train holds the frame), the line on the viaduct over the gorge, the valley far below in
    stepped bands of haze, the bank at the left (its rock in facets) with the player by a mile post"""
    import nature2x as N
    import pcsprites as SP
    from scipy.spatial import cKDTree
    W, H = 3720, 700
    RAILY = 360
    img = np.zeros((H, W, 3), np.float32)
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    cdir = cache_dir or os.path.join(t0.OUT, 'cache')
    f = os.path.join(cdir, 'far_valley_full.npy')
    if os.path.exists(f):
        fv = np.load(f)
    else:
        import postcards as PC
        fv = PC.far_valley(2560, 640, f=.2, seed=3)
        fv = fv / 255 if fv.max() > 1.5 else fv
        os.makedirs(cdir, exist_ok=True)
        np.save(f, fv)
    # far below: the valley at the rim postcard's own drawing, small (the gorge is deep), under stepped bands of haze
    fvi = Image.fromarray((np.clip(fv, 0, 1) * 255).astype(np.uint8)).resize((1536, 384), Image.BOX)
    fvv = np.asarray(fvi).astype(np.float32) / 255
    tile = np.concatenate([fvv, fvv[:, ::-1], fvv, fvv[:, ::-1]], axis=1)[:, :W]
    vt = RAILY + 230
    hh = min(H - vt, tile.shape[0])
    img[vt:vt + hh] = tile[:hh]
    gk = np.clip((ys - RAILY) / (vt + 80 - RAILY), 0, 1)
    band = np.floor(gk * 4) / 4                                        # flat stepped bands, never a smooth ramp
    hazec = np.array([.62, .68, .78])
    deepc = np.array([.16, .18, .22])
    gcol = deepc * (1 - band[..., None]) + hazec * band[..., None]
    img = np.where(((ys > RAILY) & (ys < vt))[..., None], gcol, img)
    hz = np.where(ys >= vt, .55 - .1 * np.floor(np.clip((ys - vt) / 40, 0, 3)), 0)[..., None]
    img = np.where((ys >= vt)[..., None], img * (1 - hz) + hazec * hz, img)
    # the far bank behind the line: grass in soft patches (no single-pixel speckle), a few blade tufts
    bank = ys < RAILY - 6
    gr = np.array([hx(c) for c in ['#141e18', '#2a3c2c', '#344834', '#384c36', '#3e523a', '#5a6c4c']], np.float32) / 255
    n_ = nd.gaussian_filter(vnoise(W, H, 120, 11, wrap=False), 2)
    gi = np.clip((2 + (n_ > .56) + (n_ > .74) - (n_ < .3)).astype(int), 1, 5)
    img = np.where(bank[..., None], gr[gi], img)
    card = P.Card(W, H)
    for (px_, py_) in poisson(W, 120, 260, seed=21):
        if abs(px_ - 2100) < 200:
            continue
        kind = 'pine' if hash2(int(px_), int(py_), 3) < .7 else 'russet'
        if kind == 'pine':
            S_, meta = N.pine(seed=int(px_ * 7 + py_) % 997 + 11)
        else:
            S_, meta = N.oak_variant('russet', seed=int(px_) % 5)
        card.add(S_, meta, px_, py_ + 40, 'tree')
    for (px_, py_) in poisson(W, RAILY - 150, 90, seed=31):            # blade tufts: small strokes, not specks
        X, Y = int(px_), int(py_ + 140)
        for k in range(5):
            hb = 3 + (k % 3)
            img[max(0, Y - hb):Y, min(W - 1, X + k - 2)] = gr[5] if k % 2 else gr[4]
    # the bank at the left: grass to a lip, then the rock in facets falling into the haze
    lipy = RAILY + 110 + 20 * np.sin(xs * .02)
    left = (xs < 330) & (ys >= RAILY - 6) & (ys < lipy)
    img = np.where(left[..., None], gr[np.clip(gi, 2, 4)], img)
    face = (xs < 330) & (ys >= lipy)
    pts = np.array(poisson(330, H, 34, seed=5))
    tree = cKDTree(pts)
    _, cell = tree.query(np.stack([xs[:, :330].ravel(), ys[:, :330].ravel()], 1))
    cell = cell.reshape(H, 330)
    d2 = tree.query(np.stack([xs[:, :330].ravel(), ys[:, :330].ravel()], 1), k=2)[0]
    edge = ((d2[:, 1] - d2[:, 0]).reshape(H, 330) < 1.4) & (hash2(cell, np.full_like(cell, 2), 9) > .35)
    cl = np.array(RAMPS['cliff'], np.float32) / 255
    ctone = np.clip((2 + (hash2(cell, np.zeros_like(cell), 7) > .55) + (hash2(cell, np.ones_like(cell), 8) > .8)), 1, 5).astype(int)
    rock = cl[np.where(edge, 1, ctone)]
    fadek = np.floor(np.clip((ys[:, :330] - lipy[:, :330]) / 200, 0, 1) * 3)[..., None] / 3
    rock = rock * (1 - fadek * .8) + hazec * fadek * .8
    sub = img[:, :330]
    img[:, :330] = np.where(face[:, :330, None], rock, sub)
    base = card.compose((np.clip(img, 0, 1) * 255).astype(np.uint8))
    out = base
    # the viaduct
    V, arch = viaduct(W - 300, H - RAILY - 8, seed=2)
    vimg = np.asarray(V.image()).astype(np.float32) / 255
    X0, Y0 = 300, RAILY + 8
    al = vimg[..., 3:4]
    out[Y0:Y0 + vimg.shape[0], X0:X0 + vimg.shape[1]] = out[Y0:Y0 + vimg.shape[0], X0:X0 + vimg.shape[1]] * (1 - al) + vimg[..., :3] * al
    # the line: ballast, sleepers and rails across the bank and the deck
    rl = (ys >= RAILY - 6) & (ys < RAILY + 10)
    sl = rl & (((xs.astype(int)) % 22) < 12)
    out = np.where(rl[..., None], np.array([.30, .27, .24]), out)
    out = np.where(sl[..., None], np.array([.24, .17, .12]), out)
    for ry in (RAILY - 4, RAILY + 6):
        out = np.where(((ys >= ry) & (ys < ry + 2))[..., None], np.array([.5, .5, .54]), out)
    # the train
    ex = 420
    E, emeta, fire, hl, stk = engine(night, phase)
    Tn, tmeta = tender(night, phase)
    mail = t0.Car('mail', 4, '', 0)
    mail.near_windows = [400, 760, 1040]
    sl3 = t0.Car('sleep3', 13, '', 0)
    sl3.near_windows = [128 + 96 * k + 48 for k in range(8)]
    C1, c1meta = carriage(mail, night, lit_x=(1040,) if night else (), phase=phase)
    C2, c2meta = carriage(sl3, night, lit_x=(128 + 96 * 4 + 48,) if night else (), phase=phase)
    parts = [(E, emeta, ex), (Tn, tmeta, ex + 580), (C1, c1meta, ex + 580 + 372), (C2, c2meta, ex + 580 + 372 + C1.w)]
    # the train's shadow on the deck and the parapet below it (the light from the upper left)
    trx0, trx1 = ex + 30, ex + 580 + 372 + C1.w + C2.w - 10
    shd = (xs >= trx0 + 10) & (xs < trx1 + 10) & (ys >= RAILY + 4) & (ys < RAILY + 30)
    out = np.where(shd[..., None], out * np.where((ys < RAILY + 14)[..., None], .45, .7), out)
    tr = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
    for (S_, meta, px_) in parts:
        im = S_.image()
        tr.alpha_composite(im, (int(px_), int(RAILY + 4 - meta[3])))
    person = Image.open(os.path.join(t0.i0.STYLE2, 'm_tee_swept_idle_E.png')).convert('RGBA')
    tr.alpha_composite(Image.fromarray(soft_ellipse(40, 12, 20, 6, 15, 4, a=.5), 'RGBA'), (150 - 20, RAILY + 64))
    tr.alpha_composite(person, (150 - 48, RAILY + 70 - 121))
    S_, meta = SP.post_sprite(3, h=46)
    tr.alpha_composite(S_.image(), (230 - meta[2], RAILY + 66 - meta[3]))
    out = np.asarray(tr.convert('RGB')).astype(np.float32) / 255
    fire_xy = (ex + fire[0], RAILY + 4 - emeta[3] + fire[1])
    hl_xy = (ex + hl[0], RAILY + 4 - emeta[3] + hl[1])
    stk_xy = (ex + stk[0], RAILY + 4 - emeta[3] + stk[1])
    if not night:
        out = P.split_grade(out, (276, 246, 200), (168, 170, 204), .1, .6) * 1.05
        out = smoke_column(out, stk_xy[0], stk_xy[1], n=16, seed=5, t=t, scale=1.5, drift=1.0)
        mist = P.mist_layer(W, H, [((ys > RAILY + 300), (226, 230, 238), .5)], seed=4, t=t)
        out = P.over(out, mist)
    else:
        import w0
        a8 = (np.clip(out, 0, 1) * 255).astype(np.uint8)
        out = out * np.array([.2, .22, .34], np.float32) + w0.moon_wash(a8)          # W0's night: dark ambient + moon
        # the smoke lit from below by the firebox, then the fire's glow under the cab and the headlamp's beam ahead
        out = smoke_column(out, stk_xy[0], stk_xy[1], n=16, seed=5, t=t, scale=1.5, drift=1.0,
                           col_lit=(.36, .34, .4), col_mid=(.24, .23, .28), col_sh=(.5, .3, .18), alpha=.85)
        fx, fy = fire_xy
        d = np.hypot((xs - fx) / 90, (ys - fy) / 40)
        k = np.floor(np.clip(1 - d, 0, 1) * 3) / 3 * 1.1                # stepped, not a smooth glow
        out = out + k[..., None] * np.array([1.0, .5, .18]) * (out + .12)
        hx_, hy_ = hl_xy
        dist = hx_ - xs
        slope = (RAILY + 6 - hy_) / 380                                   # the beam dips to meet the line ahead
        ahead = (dist > 0) & (np.abs(ys - hy_ - dist * slope) < 4 + dist * .16)
        kb = ahead * np.ceil(np.clip(1 - dist / 520, 0, 1) * 3) / 3              # three stepped bands, warm
        warm = np.array([1.0, .78, .46], np.float32)
        out = out * (1 + kb[..., None] * warm * 1.6) + kb[..., None] * warm * .06
        # what it reaches on the line gleams: the rails, the coping's lip
        reach = (dist > 0) & (dist < 520) & (np.abs(ys - hy_ - dist * slope) < 10 + dist * .3)
        rails_ = (np.abs(ys - (RAILY - 4)) < 1.5) | (np.abs(ys - (RAILY + 6)) < 1.5)
        lip = (ys >= RAILY + 8) & (ys < RAILY + 12)
        band_ = np.ceil(np.clip(1 - dist / 520, 0, 1) * 3) / 3
        pl_ = (xs >= 150 - 48) & (xs < 150 + 48) & (ys >= RAILY + 70 - 121) & (ys < RAILY + 70)     # not over the player
        out = np.where((rails_ & reach & ~pl_)[..., None], np.maximum(out, warm * (.45 + .5 * band_[..., None])), out)
        out = np.where((lip & reach)[..., None], out * (1 + warm * band_[..., None]), out)
        mist = P.mist_layer(W, H, [((ys > RAILY + 300), (120, 130, 160), .45)], seed=4, t=t)
        out = P.over(out, mist)
    return dechecker(np.clip(out, 0, 1))


def dechecker(img):
    """no dither (STANDARD 12.5): any 3 x 3 two-colour checkerboard left by a kit sprite has its centre filled flat"""
    A8 = (img * 255).round().astype(np.int32)
    A = A8[..., 0] * 65536 + A8[..., 1] * 256 + A8[..., 2]
    c = A[1:-1, 1:-1]
    corners = (A[:-2, :-2] == c) & (A[2:, 2:] == c) & (A[:-2, 2:] == c) & (A[2:, :-2] == c)
    e = A[:-2, 1:-1]
    edges = (A[2:, 1:-1] == e) & (A[1:-1, :-2] == e) & (A[1:-1, 2:] == e) & (e != c)
    ys, xs = np.nonzero(corners & edges)
    out = img.copy()
    out[ys + 1, xs + 1] = img[ys, xs + 1]
    return out
