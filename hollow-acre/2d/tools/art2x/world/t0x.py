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
    """a spoked wheel side on: the tyre lit at the top left, the spokes, the hub, a counterweight on a driver"""
    d = np.hypot(x - cx, y - cy)
    a = np.arctan2(y - cy, x - cx)
    tyre = (d < r) & (d >= r - 4)
    S.put(tyre, rim, np.where((x - cx) + (y - cy) < -r * .5, 4, np.where((x - cx) + (y - cy) > r * .6, 1, 2)))
    S.put((d < r - 4) & (d >= r - 7), mat, 2)
    sp = (d < r - 6) & (d > 6) & (np.abs(((a - ang) * spokes / (2 * np.pi)) % 1 - .5) > .38)
    S.put(sp, mat, 3)
    S.put((d < r - 7) & ~sp & (d > 6), 'band', 0)
    if counter:
        cw = (d < r - 7) & (d > r * .42) & (np.cos(a - ang - np.pi) > .72)
        S.put(cw, mat, 2)
    S.put(d <= 6, mat, 4)
    S.put(d <= 2.5, 'brass', 4)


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
    S.put(boiler, 'slate', np.where(tb < -.55, 5, np.where(tb < -.1, 4, np.where(tb < .5, 3, 2))))
    for bx in (210, 280, 350, 420):
        S.put(R_(x, y, bx, u(bc + br), bx + 3, u(bc - br)) & boiler, 'brass', np.where(tb < -.3, 5, 3))
    sbox = R_(x, y, 96, u(bc + br + 4), 172, u(bc - br - 2))
    S.put(sbox, blk, np.where(tb < -.5, 4, np.where(tb < .3, 3, 2)))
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
    S.put((np.abs(y - (p1[1])) < 3) & (x >= p1[0] - 3) & (x < p2[0] + 3), 'iron', 4)          # the side rod
    xh = 186 + 24 * (1 + math.cos(phase)) / 2
    yy0 = u(52)
    mr = poly(x, y, [(xh, yy0 - 3), (p2[0], p2[1] - 3), (p2[0], p2[1] + 3), (xh, yy0 + 3)])
    S.put(mr, 'iron', 3)
    S.put(R_(x, y, xh - 6, yy0 - 6, xh + 6, yy0 + 6), 'iron', 4)                             # the crosshead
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
    for wx in car.near_windows:
        gw = K['glass_w'] - 6
        w0 = R_(x, y, wx - gw / 2 - 3, u(FL + t0.GTOP + 4), wx + gw / 2 + 3, u(FL + t0.SILL - 4))
        S.put(w0, 'livery', 4)
        g = R_(x, y, wx - gw / 2, u(FL + t0.GTOP), wx + gw / 2, u(FL + t0.SILL))
        on = night and any(abs(wx - lx) < 70 for lx in lit_x)
        S.put(g, 'lit' if on else 'glass', np.where(y < u(FL + t0.GTOP - 10), 5, 4) if on else (1 if night else np.where((x - wx) + (y - u(FL + t0.GTOP)) * .5 < 0, 5, 4)))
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
    # the vestibule doors, the class numeral, the car number at both ends
    for vx in (0, W - t0.T):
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


def viaduct(w, h, span=300, pier=80, seed=0):
    """the rim postcard's viaduct, longer: dressed courses each block its own tone, voussoirs fanned round each arch,
    the lit parapet, moss and water stains under the deck, the piers darker toward their feet; the gorge shows through
    the arches"""
    S = Sprite(w, h)
    x, y = S.grid()
    S.put(R_(x, y, 0, 0, w, 44), 'stone', np.where(y < 6, 5, np.where(y > 38, 2, 4)))
    S.put(R_(x, y, 0, 6, w, 8) | R_(x, y, 0, 30, w, 32), 'stone', 3)
    bh = ((y - 44) % 18).astype(int)
    row = ((y - 44) // 18).astype(int)
    col = ((x + (row % 2) * 14) // 28).astype(int)
    tone = hash2(col, row, 77 + seed)
    st = np.where(tone > .88, 4, np.where(tone < .1, 2, 3))
    st = np.where(y > h * .6, np.maximum(st - 1, 1), st)
    S.put(R_(x, y, 0, 44, w, h), 'stone', st)
    S.put(R_(x, y, 0, 44, w, h) & ((bh == 17) | (((x + (row % 2) * 14) % 28) < 1)), 'stone', 1)
    stain = (hash2((x // 6).astype(int), np.zeros_like(x, dtype=int), 78) > .86) & (y > 44) & (y < 44 + 150 * hash2((x // 6).astype(int), np.ones_like(x, dtype=int), 79))
    S.put(stain, 'stone', 1)
    moss = (y > 40) & (y < 56) & (hash2((x // 3).astype(int), (y // 3).astype(int), 80) > .55)
    S.put(moss, 'moss', 3)
    n = int(w // (span + pier)) + 2
    arch_m = np.zeros(x.shape, bool)
    for i in range(-1, n):
        cx = pier / 2 + i * (span + pier) + span / 2 + pier / 2
        ax_, ay_ = span / 2, h - 110
        spring = h
        arch = (((x - cx) / ax_) ** 2 + ((y - spring) / ay_) ** 2) < 1
        ring = ((((x - cx) / (ax_ + 16)) ** 2 + ((y - spring) / (ay_ + 16)) ** 2) < 1) & ~arch & (y > 44)
        vous = ((np.arctan2(y - spring, x - cx) * 11 / np.pi) % 1) < .12
        S.put(ring, 'stone', np.where(vous, 2, np.where(x < cx, 5, 4)))
        arch_m |= arch & (y > 44)
    S.mat[arch_m] = -1
    S.outline(lit_step=None)
    return S, arch_m


def scene(night=False, phase=0.0, t=0.0, cache_dir=None):
    """the frame: the far bank behind the line (grass, pines and the russet oaks), the line on the viaduct over the gorge,
    the valley far below in its haze, the bank at the left with the player by a mile post"""
    import nature2x as N
    import pcsprites as SP
    W, H = 3720, 1060
    RAILY = 430
    img = np.zeros((H, W, 3), np.float32)
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    # the valley below (the rim postcard's own drawing) under its haze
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
    # far below: the valley at the rim postcard's own scale and smaller (the gorge is deep), tiled with a mirror
    fvi = Image.fromarray((np.clip(fv, 0, 1) * 255).astype(np.uint8)).resize((1536, 384), Image.BOX)
    fvv = np.asarray(fvi).astype(np.float32) / 255
    tile = np.concatenate([fvv, fvv[:, ::-1], fvv, fvv[:, ::-1]], axis=1)[:, :W]
    vt = RAILY + 300
    hh = min(H - vt, tile.shape[0])
    img[vt:vt + hh] = tile[:hh]
    hz = np.clip(1 - (ys - vt) / 600, 0, 1) ** 1.1 * .55 + .25
    img = np.where((ys >= vt)[..., None], img * (1 - hz[..., None]) + np.array([.66, .72, .82]) * hz[..., None], img)
    gz = (ys > RAILY) & (ys < vt)                               # the gorge's depth above the valley floor: haze
    gk = np.clip((ys - RAILY) / (vt - RAILY), 0, 1)[..., None]
    img = np.where(gz[..., None], np.array([.16, .18, .22]) * (1 - gk) + np.array([.62, .68, .78]) * gk, img)
    # the far bank behind the line: grass falling to the rim, its trees
    import ground2x as G
    bank = ys < RAILY - 6
    gr = np.array([hx(c) for c in ['#141e18', '#2a3c2c', '#344834', '#384c36', '#3e523a', '#5a6c4c']], np.float32) / 255
    n_ = vnoise(W, H, 90, 11, wrap=False)
    gi = np.clip((2 + (n_ > .55) + (n_ > .75) - (n_ < .3)).astype(int), 1, 5)
    img = np.where(bank[..., None], gr[gi], img)
    tufts = bank & (hash2((xs // 3).astype(int), (ys // 4).astype(int), 4) > .93)
    img = np.where(tufts[..., None], gr[5] * 1.05, img)
    card = P.Card(W, H)
    for (px_, py_) in poisson(W, 300, 150, seed=21):
        if py_ < 250:
            kind = 'pine' if hash2(int(px_), int(py_), 3) < .65 else 'russet'
            if kind == 'pine':
                S_, meta = N.pine(seed=int(px_ * 7 + py_) % 997 + 11)
            else:
                S_, meta = N.oak_variant('russet', seed=int(px_) % 5)
            card.add(S_, meta, px_, py_ + 60, 'tree')
    # the bank at the left: the line comes off it onto the viaduct; a mile post; the player
    left = (xs < 330) & (ys >= RAILY - 6) & (ys < RAILY + 120 + 30 * np.sin(xs * .02))
    img = np.where(left[..., None], gr[np.clip(gi + 0, 1, 5)], img)
    face = (xs < 330) & (ys >= RAILY + 120 + 30 * np.sin(xs * .02)) & (ys < RAILY + 520)
    cl = np.array(RAMPS['cliff'] if 'cliff' in RAMPS else RAMPS['stone'], np.float32) / 255
    fct = nd.gaussian_filter(hash2((xs // 10).astype(int), (ys // 16).astype(int), 21).astype(np.float32), 1.2)
    rock = cl[np.clip((3 + (fct > .6) - (fct < .25)).astype(int), 0, 5)]
    fadek = np.clip((ys - RAILY - 150) / 260, 0, 1)[..., None]
    rock = rock * (1 - fadek) + np.array([.62, .68, .78]) * fadek
    img = np.where(face[..., None], rock, img)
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
    tr = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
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
    for (S_, meta, px_) in parts:
        im = S_.image()
        tr.alpha_composite(im, (int(px_), int(RAILY + 4 - meta[3])))
    person = Image.open(os.path.join(t0.i0.STYLE2, 'm_tee_swept_idle_E.png')).convert('RGBA')
    tr.alpha_composite(person, (150 - 48, RAILY + 70 - 121))
    S_, meta = SP.post_sprite(3, h=46) if hasattr(SP, 'post_sprite') else (None, None)
    if S_ is not None:
        tr.alpha_composite(S_.image(), (230 - meta[2], RAILY + 66 - meta[3]))
    out = np.asarray(tr.convert('RGB')).astype(np.float32) / 255
    fire_xy = (ex + fire[0], RAILY + 4 - emeta[3] + fire[1])
    hl_xy = (ex + hl[0], RAILY + 4 - emeta[3] + hl[1])
    stk_xy = (ex + stk[0], RAILY + 4 - emeta[3] + stk[1])
    if not night:
        out = P.split_grade(out, (276, 246, 200), (168, 170, 204), .1, .6) * 1.05
        sm = P.smoke(W, H, stk_xy[0], stk_xy[1], n=18, seed=5, t=t, col=(232, 228, 224), rise=220, drift=560)
        out = P.over(out, sm)
        mist = P.mist_layer(W, H, [((ys > RAILY + 420), (226, 230, 238), .5)], seed=4, t=t)
        out = P.over(out, mist)
    else:
        import w0
        a8 = (np.clip(out, 0, 1) * 255).astype(np.uint8)
        out = out * np.array([.2, .22, .34], np.float32) + w0.moon_wash(a8)          # W0's night: dark ambient + moon
        sm = P.smoke(W, H, stk_xy[0], stk_xy[1], n=18, seed=5, t=t, col=(96, 90, 98), rise=220, drift=560)
        out = P.over(out, sm)
        # the fire lights the steam and the ground under the cab; the headlamp throws its beam ahead
        fx, fy = fire_xy
        d = np.hypot((xs - fx) / 90, (ys - fy) / 40)
        k = np.clip(1 - d, 0, 1) ** 1.5 * 1.2
        out = out + k[..., None] * np.array([1.0, .5, .18]) * (out + .12)
        hx_, hy_ = hl_xy
        ahead = (xs < hx_) & (np.abs(ys - hy_ - (hx_ - xs) * .18) < 6 + (hx_ - xs) * .2)
        kb = ahead * np.clip(1 - (hx_ - xs) / 420, 0, 1) * .35
        kb = nd.gaussian_filter(kb.astype(np.float32), 3)
        out = out + kb[..., None] * np.array([1.0, .9, .7])
        mist = P.mist_layer(W, H, [((ys > RAILY + 420), (120, 130, 160), .45)], seed=4, t=t)
        out = P.over(out, mist)
    return np.clip(out, 0, 1)
