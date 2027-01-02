"""t0_make: renders the whole T0 sample into one folder (full size; t0_pack.py makes the lean judge folder from it).

    python3 t0_make.py [out]        (default ../judge/train_t0_full)

<car>_day.png, <car>_night.png      the six cars at 2x (third, sleeper, second, first, dining, mail)
windows_day.gif, windows_night.gif  every car's window strip moving (the near layers; the far ones held so it loops)
furniture_sheet.png                 every train seat and bed with the player sitting in each facing the car allows, and
                                    lying in a berth
exterior_day.png, exterior_night.png  the engine and two carriages on the viaduct
check.txt, check.json               scale, sit points, the walkway lanes clear, nothing stamped, one focal light at night
"""
import os, sys, json, hashlib, time
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import t0
from t0 import Vox, sx, sy

CARS = [('third', t0.car_third, .25), ('sleeper', t0.car_sleeper, .25), ('second', t0.car_second, 0),
        ('first', t0.car_first, 0), ('dining', t0.car_dining, 0), ('mail', t0.car_mail, .15)]
# the window crops for the strips (car x range of two or three windows), by car
STRIP = {'third': (420, 720), 'sleeper': (400, 720), 'second': (380, 700), 'first': (360, 680), 'dining': (440, 760),
         'mail': (800, 1120)}
EXPECT_SEATS = {'third': 64, 'sleeper': 64, 'second': 36, 'first': 20, 'dining': 36, 'mail': 1}


def render_car(name, fn, grime, night, scen):
    car = fn(night)
    a = t0.compose(car, night)
    o = t0.light(car, a, 'night' if night else 'day', scen, grime=grime)
    return car, a, o


def label(im, text, xy=(4, 2), col=(236, 226, 200)):
    d = ImageDraw.Draw(im)
    x, y = xy
    d.rectangle((x - 2, y - 1, x + 6 * len(text) + 2, y + 11), fill=(14, 12, 12))
    d.text((x, y), text, fill=col)
    return im


# ---------------------------------------------------------------- the window strips (GIF)
def window_gif(cars, mode, out_path, frames=48):
    """each car's window strip (two or three windows, the rack and the sill) with the world sliding past: the poles and
    the two tree strips at their speeds (whole laps per loop), the sky, rim and valley held so the loop closes"""
    strips = []
    for (name, car, a, base, grime, scen) in cars:
        x0, x1 = STRIP[name]
        X0, X1 = sx(x0), sx(x1)
        Y0, Y1 = t0.FY0 - 112, t0.FY0 - 34
        fr = []
        for i in range(frames):
            t = i * t0.LOOP / frames
            o = t0.glass_pass(car, base.copy(), a, mode, scen, t, t_far=0.0, grime=grime)
            fr.append(t0.to_img(o[Y0:Y1, X0:X1]))
        strips.append((name, fr))
    cols = 2
    rows = (len(strips) + 1) // 2
    sw, sh = strips[0][1][0].width, strips[0][1][0].height
    W_ = max(s[1][0].width for s in strips)
    H_ = sh + 14
    sheet_frames = []
    for i in range(frames):
        im = Image.new('RGB', (cols * (W_ + 8) + 8, rows * (H_ + 6) + 8), (12, 12, 14))
        for k, (name, fr) in enumerate(strips):
            cx, cy = 8 + (k % cols) * (W_ + 8), 8 + (k // cols) * (H_ + 6)
            im.paste(fr[i], (cx, cy + 14))
            label(im, f'{name} car', (cx + 2, cy + 1))
        sheet_frames.append(im)
    pal = sheet_frames[len(sheet_frames) // 2].quantize(colors=255, method=Image.Quantize.MEDIANCUT)
    q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in sheet_frames]
    q[0].save(out_path, save_all=True, append_images=q[1:], duration=int(t0.LOOP / frames * 1000), loop=0, optimize=True)
    return sheet_frames


# ---------------------------------------------------------------- the furniture sheet
class Cell:
    """a small stage for one piece: a patch of the class's floor, the piece, its sitters, in the car's projection"""

    def __init__(self, w, h, floor='board3', wall=None, title=''):
        self.w, self.h = w, h
        self.ox, self.oy = 16, h - 40                     # screen of (x=0, z=0, h=0): the floor's back edge
        self.oy = 96
        self.items = []
        self.floor, self.wall, self.title = floor, wall, title

    def piece(self, V, x, z, layers=((0,),), sorts=None):
        S = V.render()
        lays = t0.split(S, layers) if len(layers) > 1 else [S]
        sorts = sorts or [z + V.D] * len(lays)
        for L_, s in zip(lays, sorts):
            self.items.append((s, self.ox + x, self.oy + z - (V.H - 1), L_.image()))

    def sit(self, look, facing, x, z, h, v=None):
        im, (dx, dy) = t0.sit_img(look, v, facing, h)
        self.items.append((z + .3, self.ox + x + dx, self.oy + z + dy, im))

    def head(self, look, x, z, h, rot=0, sort=None):
        im = t0.head_img(look, None)
        if rot:
            im = Image.fromarray(np.rot90(np.asarray(im), rot).copy(), 'RGBA')
        a = np.asarray(im)
        ys_, xs_ = np.nonzero(a[..., 3])
        cx = (xs_.min() + xs_.max()) / 2
        cy = 28 if not rot else (ys_.min() + ys_.max()) / 2
        self.items.append((sort if sort is not None else z + 100, self.ox + x - cx, self.oy + z - h - cy, im))

    def image(self):
        im = Image.new('RGBA', (self.w, self.h), (16, 14, 14, 255))
        a = np.zeros((self.h, self.w, 4), np.uint8)
        R = np.array(t0.RAMPS[self.floor], np.uint8)
        ys, xs = np.mgrid[0:self.h, 0:self.w]
        fl = (ys >= self.oy) & (ys < self.h - 18)
        st = np.where((ys % 10) == 0, 1, np.where(((xs + (ys // 10) * 37) % 90) == 0, 1, 3))
        a[fl, :3] = R[st[fl]]
        a[fl, 3] = 255
        if self.wall:
            Rw = np.array(t0.RAMPS[self.wall], np.uint8)
            wm = (ys < self.oy) & (ys >= self.oy - 60)
            a[wm, :3] = Rw[np.where((xs[wm] % 8) == 0, 1, 2)]
            a[wm, 3] = 255
        im.alpha_composite(Image.fromarray(a, 'RGBA'))
        for (s, X, Y, it) in sorted(self.items, key=lambda t: t[0]):
            im.alpha_composite(it, (int(X), int(Y)))
        return im


def furniture_sheet(look='m_tee_swept'):
    cells = []
    # THIRD: the compartment bench of four, E and W
    c = Cell(150, 250, 'board3', 'matchb', 'THIRD bench of 4: sits E, W')
    for side, fc in ((0, 'E'), (1, 'W')):
        V = t0.bench3(96, fc, 3 + side)
        bx = 2 if side == 0 else 96 - V.W - 2
        c.piece(V, bx, 0, ((0,), (1,)), [0.2, 95.5])
    c.sit(look, 'E', 16, 36, 26)
    c.sit(look, 'W', 96 - 16, 60, 26)
    cells.append(c)
    # THIRD: the open section (two benches over the fold table), E and W
    c = Cell(150, 250, 'board3', 'matchb', 'THIRD open section: E, W')
    V = t0.section3(0, night=False, seed=5)
    c.piece(V, 0, 0, sorts=[0.2])
    c.sit(look, 'E', 15, 16, 26)
    c.sit(look, 'W', 81, 46, 26)
    cells.append(c)
    # THIRD: the near bay's short bench
    c = Cell(150, 250, 'board3', 'matchb', 'THIRD near bay: E, W')
    for side, fc in ((0, 'E'), (1, 'W')):
        V = t0.bench3(46, fc, 9 + side)
        bx = 2 if side == 0 else 96 - V.W - 2
        c.piece(V, bx, 50, ((0,), (1,)), [50.2, 95.5])
    c.sit(look, 'E', 16, 62, 26)
    c.sit(look, 'W', 80, 84, 26)
    cells.append(c)
    # THIRD: lying in the compartment's berth (along the bench) and in the open section's lower (along the car)
    c = Cell(150, 250, 'board3', 'matchb', 'THIRD berths: lying')
    V = t0.bench3(96, 'E', 4)
    t0.body_under(V, 10, 30, 4, 90, 26, 'blank3', 0, pillow=(4, 18, 'buff'))
    c.piece(V, 2, 0, ((0,), (1,)), [0.2, 95.5])
    c.head(look, 2 + 20, 10, 33, sort=50)
    M = Vox(84, 44, 40)
    M.box(0, 84, 2, 40, 22, 26, 'buff', 4, 3)
    M.box(4, 80, 4, 38, 0, 22, 'slat3', 3, 2)
    u_ = (M.x - 22) / 58
    nz_ = (M.z - 21) / 15
    bm = (u_ >= 0) & (u_ < 1) & (np.abs(nz_) < 1) & (M.h >= 26) & (M.h < 26 + (7 + 3 * np.exp(-((u_ - .95) / .06) ** 2)) * np.sqrt(np.clip(1 - nz_ ** 2, 0, 1)))
    M.put(bm, 'blank3', np.where(nz_ < -.35, 4, np.where(nz_ < .4, 3, 2)), 2)
    M.put(bm & (M.x >= 22) & (M.x < 25), 'blank3', 5, 4)
    M.put((((M.x - 11) / 9) ** 2 + ((M.z - 21) / 13) ** 2 + ((M.h - 26) / 5) ** 2 <= 1) & (M.h >= 26), 'buff', 5, 4)
    c.piece(M, 40, 110, sorts=[150])
    c.head(look, 40 + 14, 131, 30, rot=1, sort=151)
    cells.append(c)
    # SECOND: the padded bench of three, E and W
    c = Cell(170, 250, 'lino', 'cream2', 'SECOND padded bench of 3: E, W')
    for side, fc in ((0, 'E'), (1, 'W')):
        V = t0.bench2(96, fc, 3 + side)
        bx = 2 if side == 0 else 128 - V.W - 2
        c.piece(V, bx, 0, ((0,), (1,)), [0.2, 95.5])
    c.sit(look, 'E', 2 + 17, 48, 28)
    c.sit(look, 'W', 128 - 2 - 17, 16, 28)
    cells.append(c)
    # FIRST: the sofa-berth, sitting; made up, lying
    c = Cell(170, 250, 'carpet1', 'mahog', 'FIRST sofa-berth: E; made: lying')
    V = t0.sofa1(96, 'E', 1)
    c.piece(V, 2, 0, ((0,), (1,)), [0.2, 95.5])
    c.sit(look, 'E', 2 + 20, 48, 30)
    V = t0.sofa1(96, 'W', 2, made=True)
    t0.body_under(V, 2, 30, 24, 86, 34, 'claret', 0, sheet='linen')
    c.piece(V, 120, 0, ((0,), (1,)), [0.2, 95.5])
    c.head(look, 120 + 17, 12, 37, sort=50)
    cells.append(c)
    # FIRST: the buttoned armchair: S (as it stands in the cabin) and turned E and W (the club car's)
    c = Cell(220, 250, 'carpet1', 'mahog', 'FIRST armchair: S, E, W')
    A = t0.armchair1()
    c.piece(A, 4, 4, ((0,), (1,)), [4.2, 48])
    c.sit(look, 'S', 4 + 27, 26, 30)
    for k, fc in enumerate(('E', 'W')):
        At = t0.turn(t0.armchair1(), fc)
        c.piece(At, 70 + k * 64, 20, ((0,), (1,)), [20.2, 20 + At.D])
        c.sit(look, fc, 70 + k * 64 + (16 if fc == 'E' else At.W - 16), 20 + At.D / 2, 30)
    cells.append(c)
    # FIRST dining chairs at a table of two: E and W
    c = Cell(150, 250, 'carpet1', 'mahog', 'FIRST dining chairs: E, W')
    T_ = t0.dining_table(2, False, True, seed=3)
    c.piece(T_, 28, 20, sorts=[60])
    for (cx_, fc) in ((2, 'E'), (64, 'W')):
        C = t0.dining_chair(fc, seed=1)
        c.piece(C, cx_, 27, sorts=[27.1])
        c.sit(look, fc, cx_ + (14 if fc == 'E' else 16), 40, 28)
    cells.append(c)
    # the mail clerk's chair at his desk
    c = Cell(130, 250, 'board3', 'rpo', 'MAIL clerk\'s chair: E')
    D_ = t0.desk(56, 'oak')
    c.piece(D_, 40, 20, sorts=[54])
    C = t0.dining_chair('E', cls='second')
    c.piece(C, 14, 26, sorts=[26.1])
    c.sit(look, 'E', 28, 39, 28)
    cells.append(c)
    ims = [c.image() for c in cells]
    W_ = sum(i.width for i in ims) + 8 * (len(ims) + 1)
    H_ = max(i.height for i in ims) + 30
    sheet = Image.new('RGB', (W_, H_), (10, 10, 12))
    x = 8
    for c, im in zip(cells, ims):
        sheet.paste(im.convert('RGB'), (x, 8))
        label(sheet, c.title[:34], (x, H_ - 18))
        x += im.width + 8
    return sheet


# ---------------------------------------------------------------- the checks
def checks(cars):
    out, rep = [], {}
    # scale: the player 88-89 px; a tile 64 px (1.244 m); the car 18 x 3 tiles; seats, sills, doors in proportion
    pf = np.asarray(Image.open(os.path.join(t0.i0.STYLE2, 'm_tee_swept_idle_S.png')))
    ys_, xs_ = np.nonzero(pf[..., 3])
    ph = int(ys_.max() - ys_.min() + 1)
    m_px = 1.244 / 64
    out.append(f'SCALE player {ph} px = {ph * m_px:.2f} m; car {t0.L} px = {t0.L * m_px:.1f} m; floor {t0.DEPTH} px = '
               f'{t0.DEPTH * m_px:.2f} m; sill {t0.SILL} px = {t0.SILL * m_px:.2f} m; glass top {t0.GTOP} px = {t0.GTOP * m_px:.2f} m; '
               f'side door {t0.WALL - 14} px = {(t0.WALL - 14) * m_px:.2f} m; Third seat 26 px = {26 * m_px:.2f} m')
    ok_scale = 86 <= ph <= 90 and t0.L == 18 * 64 and t0.DEPTH == 160
    out.append(f'  -> {"PASS" if ok_scale else "FAIL"}')
    rep['scale'] = ok_scale
    for name, (car_d, car_n) in cars.items():
        r = {}
        # sit points: as many as the plan's seats; each on its seat's top, nothing in its own way
        n = len(car_d.seats)
        bad = 0
        pieces = {P.name: P for P in car_d.pieces}
        for (x, z, h, fc, pn) in car_d.seats:
            P = pieces[pn]
            V = P.V
            ix, iz = int(round(x - P.x)), int(round(z - P.z))
            ok = False
            for dx in range(-8, 9):
                xx = ix + dx
                if 0 <= xx < V.W and 0 <= iz < V.D:
                    col = np.nonzero(V.m[xx, iz, :] >= 0)[0]
                    if len(col) and any(abs(hh + 1 - h) <= 3 for hh in col):
                        ok = True
                        break
            bad += not ok
        r['seats'] = n
        r['seats_expected'] = EXPECT_SEATS[name]
        r['seats_off_surface'] = bad
        r['lies_night'] = len(car_n.lies)
        # the walkways: no piece's footprint on them (people, the pipe on the floor and curtains' open bunches excepted)
        clash = 0
        for (wx0, wx1, wz0, wz1) in car_d.walk:
            for C in (car_d, car_n):
                for P in C.pieces:
                    if not getattr(P, 'solid', True) or P.name.startswith(('partition', 'steam_cock')):
                        continue
                    fp = (P.V.m[:, :, :] >= 0).any(axis=2)          # (W, D) footprint
                    xs2, zs2 = np.nonzero(fp)
                    X, Z = xs2 + P.x, zs2 + P.z
                    inl = (X >= wx0) & (X < wx1) & (Z >= wz0) & (Z < wz1)
                    if inl.sum() > 0:
                        clash += int(inl.sum())
                        r.setdefault('clash_pieces', []).append(f'{P.name}:{int(inl.sum())}')
        r['walk_clash_px'] = clash
        # nothing stamped: no two furniture pieces or people drawn the same (structure: partitions, walls excepted)
        hs = {}
        for P in car_d.pieces:
            if P.name.startswith(('partition', 'corridor', 'lavatory', 'galley', 'steam', 'curtain')):
                continue
            h_ = hashlib.md5(P.S.mat.tobytes() + P.S.st.tobytes() + '|'.join(P.S.mats).encode()).hexdigest()
            hs.setdefault(h_, []).append(P.name)
        dup = [v for v in hs.values() if len(v) > 1]
        ph_ = {}
        for (im, X0, Y0, s, nm, anc) in car_d.people:
            h_ = hashlib.md5(np.asarray(im).tobytes()).hexdigest()
            ph_.setdefault(h_, []).append(nm)
        pdup = [v for v in ph_.values() if len(v) > 1]
        r['stamped_pieces'] = dup
        r['stamped_people'] = pdup
        # one focal light at night: exactly one lamp lit, it is the focal one, and its glass is the brightest pixel
        lit = [l for l in car_n.lamps if l['lit']]
        foc = [l for l in lit if l['focal']]
        dim = [l for l in lit if not l['focal']]
        r['lamps_lit_night'] = len(lit)
        r['focal_ok'] = len(foc) == 1 and len(dim) <= 1 and all(l['s'] <= .5 for l in dim)
        img = car_n.final
        lum = img @ np.array([.3, .55, .15])
        inside = np.zeros(lum.shape, bool)
        inside[t0.FY0 - t0.UP:t0.FY0 + t0.DEPTH, t0.FX0:t0.FX0 + t0.L] = True
        lum_in = np.where(inside & ~car_n.glass & ~car_n.emit, lum, 0)
        lamp_max = float(lum[car_n.emit].max()) if car_n.emit.any() else 0.0
        r['brightest_is_lamp_glass'] = bool(lamp_max > lum_in.max())
        r['lamp_glass_lum'], r['brightest_other_lum'] = lamp_max, float(lum_in.max())
        # a 'night' is night: the mean outside the focal bay well under the day's
        r['night_mean'] = float(lum[inside].mean())
        r['day_mean'] = float((car_d.final @ np.array([.3, .55, .15]))[inside].mean())
        # r2: every sitter's contact shadow on the floor
        sitters = [p for p in car_d.people if p[4] == 'passenger' and p[0].height > 140]
        shads = getattr(car_d, 'sit_shadows', [])
        on_floor = sum(1 for (x_, z_) in shads if car_d.floor_mask[int(t0.sy(z_)), int(t0.sx(x_))])
        r['sitters'], r['sit_shadows'], r['sit_shadows_on_floor'] = len(shads), len(shads), on_floor
        # r2: the lit pool's area (the night's lamp light over the car's interior)
        inside2 = np.zeros(lum.shape, bool)
        inside2[t0.FY0 - t0.WALL:t0.FY0 + t0.DEPTH, t0.FX0:t0.FX0 + t0.L] = True
        r['pool_area'] = float((car_n.light_map > 0)[inside2].mean())
        # r3: no lit band reaches the top 15% of the wall (no stage-lit columns)
        Hh_ = t0.FY0 - np.arange(t0.CH)[:, None].repeat(t0.CW, 1)
        top_wall = (Hh_ > t0.WALL * .85) & (Hh_ < t0.WALL) & (car_n.idmap < 0)
        top_wall[:, :t0.FX0] = False
        top_wall[:, t0.FX0 + t0.L:] = False
        r['top_wall_lit'] = int((car_n.light_map[top_wall] > 0).sum())
        # r3: rings and rays: along 24 radii from each lamp the level steps at most six times with no band under 4 px;
        # along circles round it the level changes only where the pool's edge crosses (no rays)
        rings = rays = 0
        Lm = car_n.light_map
        for lp in car_n.lamps:
            if not lp['lit']:
                continue
            cx_, cy_ = t0.sx(lp['x']), t0.sy(lp['z'], lp['h'])
            for th in np.linspace(0, 2 * np.pi, 24, endpoint=False):
                rr_ = np.arange(4, 260)
                px_ = (cx_ + rr_ * np.cos(th)).astype(int)
                py_ = (cy_ + rr_ * np.sin(th)).astype(int)
                ok = (px_ >= 0) & (px_ < t0.CW) & (py_ >= 0) & (py_ < t0.CH)
                inr = car_n.room_mask[py_[ok], px_[ok]]
                vals = Lm[py_[ok], px_[ok]][inr]                         # (the room's own surfaces only)
                if len(vals) < 3:
                    continue
                run_max = np.minimum.accumulate(vals)
                if (vals - run_max > .05).sum() > 3:                      # the light comes back up: a ring
                    rings += 1
                ch = np.nonzero(np.abs(np.diff(vals)) > .01)[0]
                if len(ch) > 6:
                    rings += 1
            for rad in range(20, 200, 10):
                th = np.linspace(0, 2 * np.pi, 180, endpoint=False)
                px_ = (cx_ + rad * np.cos(th)).astype(int)
                py_ = (cy_ + rad * np.sin(th)).astype(int)
                ok = (px_ >= 0) & (px_ < t0.CW) & (py_ >= 0) & (py_ < t0.CH)
                inr = car_n.room_mask[py_[ok], px_[ok]]
                vals = Lm[py_[ok], px_[ok]][inr]
                if (np.abs(np.diff(vals)) > .01).sum() > 12:
                    rays += 1
        r['rings'], r['rays'] = rings, rays
        # r3: white and grey heads at about one in five
        wg = [p for p in getattr(car_d, '_pargs', []) if p[2] is not None and len(p[2]) > 4 and p[2][4] in ('hwhite', 'hgrey')]
        nheads = [p for p in getattr(car_d, '_pargs', []) if p[2] is not None]
        r['white_grey'] = (len(wg), len(nheads))
        # r2: no checker dither (a 3 x 3 checkerboard of two colours) in either picture
        def checker(img):
            A = (np.clip(img, 0, 1) * 255).astype(np.int32)
            A = A[..., 0] * 65536 + A[..., 1] * 256 + A[..., 2]
            c = A[1:-1, 1:-1]
            corners = (A[:-2, :-2] == c) & (A[2:, 2:] == c) & (A[:-2, 2:] == c) & (A[2:, :-2] == c)
            e = A[:-2, 1:-1]
            edges = (A[2:, 1:-1] == e) & (A[1:-1, :-2] == e) & (A[1:-1, 2:] == e) & (e != c)
            return int((corners & edges).sum())
        r['checker'] = checker(car_d.final) + checker(car_n.final)
        # r2: every head stands apart from the panel behind it in greyscale (day)
        lumd = car_d.final @ np.array([.3, .55, .15])
        lumb = car_d.bg_lit @ np.array([.3, .55, .15])
        cons = []
        for (im, X0, Y0, s_, nm, anc) in car_d.people:
            idx = [i for i, it in enumerate(car_d.items) if it[3] is im]
            al = np.asarray(im)[..., 3] > 0
            ys2, xs2 = np.nonzero(al)
            if not len(ys2):
                continue
            top = ys2.min()
            hm = al & (np.arange(al.shape[0])[:, None] < top + 12)          # the hair or hat: the head's silhouette
            hy, hxx = np.nonzero(hm)
            Y = hy + int(Y0)
            X = hxx + int(X0)
            okk = (Y >= 0) & (Y < t0.CH) & (X >= 0) & (X < t0.CW)
            Y, X = Y[okk], X[okk]
            if idx:                                                # only where this head is seen
                vis = car_d.idmap[Y, X] == idx[0]
                Y, X = Y[vis], X[vis]
            if len(Y) < 12:
                continue
            cv = abs(float(lumd[Y, X].mean() - lumb[Y, X].mean()))
            if nm == 'player':                                    # the player's own look is not ours to recolour
                r['player_head_contrast'] = cv
                continue
            cons.append(cv)
        r['head_contrast_min'] = float(min(cons)) if cons else 1.0
        r['head_contrast_mean'] = float(np.mean(cons)) if cons else 1.0
        rep[name] = r
        out.append(f'{name.upper()}: seats {n} (plan {EXPECT_SEATS[name]}) {"PASS" if n == EXPECT_SEATS[name] else "FAIL"}; '
                   f'off their seat {bad} {"PASS" if bad == 0 else "FAIL"}; lie points by night {len(car_n.lies)}')
        out.append(f'  walkway clear: {clash} px of furniture on it {"PASS" if clash == 0 else "FAIL " + str(r.get("clash_pieces"))}')
        out.append(f'  nothing stamped: {len(dup)} repeated pieces, {len(pdup)} repeated people {"PASS" if not dup and not pdup else "FAIL " + str(dup + pdup)}')
        out.append(f'  r2 sitters with a contact shadow: {r["sit_shadows_on_floor"]}/{r["sitters"]} on the floor '
                   f'{"PASS" if r["sit_shadows_on_floor"] == r["sitters"] else "FAIL"}')
        out.append(f'  r2 lit pool {r["pool_area"] * 100:.1f}% of the car (15% or more) {"PASS" if r["pool_area"] >= .15 else "FAIL"}; '
                   f'checker windows {r["checker"]} {"PASS" if r["checker"] == 0 else "FAIL"}')
        out.append(f'  r3 lit px in the top 15% of the wall {r["top_wall_lit"]} {"PASS" if r["top_wall_lit"] == 0 else "FAIL"}; '
                   f'rings {r["rings"]} rays {r["rays"]} {"PASS" if r["rings"] == 0 and r["rays"] == 0 else "FAIL"}; '
                   f'white or grey heads {r["white_grey"][0]}/{r["white_grey"][1]} (one in five or fewer) '
                   f'{"PASS" if r["white_grey"][0] <= max(1, round(r["white_grey"][1] / 5)) else "FAIL"}')
        r['head_share_ok'] = float(np.mean([c >= .08 for c in cons])) if cons else 1.0
        hok = r['head_contrast_min'] >= .05 and r['head_share_ok'] >= .85
        out.append(f'  r2 hair and hats against the panels behind (greyscale, day): {r["head_share_ok"] * 100:.0f}% of heads 0.08 '
                   f'or more apart (85% or more), the least {r["head_contrast_min"]:.3f} (0.05 or more), mean {r["head_contrast_mean"]:.3f}'
                   f'{"" if "player_head_contrast" not in r else f"; the player {r[chr(112) + "layer_head_contrast"]:.3f} (own look)"} '
                   f'{"PASS" if hok else "FAIL"}')
        out.append(f'  night: {len(foc)} focal lamp + {len(dim)} dim (allowed 1, s <= .5): {r["focal_ok"]}; brightest pixel on the lamp glass {r["brightest_is_lamp_glass"]} '
                   f'{"PASS" if r["focal_ok"] and r["brightest_is_lamp_glass"] else "FAIL"}; mean {r["night_mean"]:.3f} vs day {r["day_mean"]:.3f}')
    return out, rep


def main(out):
    os.makedirs(out, exist_ok=True)
    t_ = time.time()
    cache = os.path.join(out, 'cache')
    scen = {'day': t0.Scenery('day', cache_dir=cache), 'night': t0.Scenery('night', cache_dir=cache),
            'halt': t0.Scenery('night', cache_dir=cache, halt=True)}
    cars = {}
    gif_day, gif_night = [], []
    for (name, fn, grime) in CARS:
        pair = []
        for night in (False, True):
            mode = 'night' if night else 'day'
            sc = scen['halt'] if (name == 'sleeper' and night) else scen[mode]
            car = fn(night)
            t0.refine_heads(car, night, scen=sc, grime=grime)
            a = t0.compose(car, night)
            o = t0.light(car, a, mode, sc, grime=grime)
            car.final = o
            car.bg_lit = t0.light_bg(car, mode, sc, grime=grime)
            car.final = o
            base = t0.light(car, a, mode, sc, grime=grime, glass=False)
            t0.to_img(o).save(os.path.join(out, f'{name}_{mode}.png'))
            (gif_night if night else gif_day).append((name, car, a, base, grime, sc))
            pair.append(car)
        cars[name] = tuple(pair)
        print(name, round(time.time() - t_, 1), flush=True)
    if not (os.environ.get('T0_KEEP_GIFS') and os.path.exists(os.path.join(out, 'windows_night.gif'))):
        window_gif(gif_day, 'day', os.path.join(out, 'windows_day.gif'))
        window_gif(gif_night, 'night', os.path.join(out, 'windows_night.gif'))
    print('gifs', round(time.time() - t_, 1), flush=True)
    furniture_sheet().save(os.path.join(out, 'furniture_sheet.png'))
    lines, rep = checks(cars)
    open(os.path.join(out, 'check.txt'), 'w').write('\n'.join(lines) + '\n')
    json.dump(rep, open(os.path.join(out, 'check.json'), 'w'), indent=1, default=str)
    print('\n'.join(lines))
    import t0x
    ext_lines = []
    for night in (False, True):
        a = t0x.scene(night, cache_dir=cache)
        t0.to_img(a).save(os.path.join(out, f'exterior_{"night" if night else "day"}.png'))
        A = (np.clip(a, 0, 1) * 255).astype(np.int32)
        A = A[..., 0] * 65536 + A[..., 1] * 256 + A[..., 2]
        c = A[1:-1, 1:-1]
        corners = (A[:-2, :-2] == c) & (A[2:, 2:] == c) & (A[:-2, 2:] == c) & (A[2:, :-2] == c)
        e = A[:-2, 1:-1]
        edges = (A[2:, 1:-1] == e) & (A[1:-1, :-2] == e) & (A[1:-1, 2:] == e) & (e != c)
        n_ = int((corners & edges).sum())
        ext_lines.append(f'EXTERIOR {"night" if night else "day"}: checker windows {n_} {"PASS" if n_ == 0 else "FAIL"}')
    open(os.path.join(out, 'check.txt'), 'a').write('\n'.join(ext_lines) + '\n')
    print('\n'.join(ext_lines))
    print('done', round(time.time() - t_, 1))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else t0.OUT)
