"""P1h: the hats on the player sheet v2 (HATS2.md; PIPELINE.md 10.6, 10.6b): spr/hd/pl2_hat_<id>[_<group>]_<m|f>.png, one per hat,
body and group, frame for frame on the body's sheets (the layer pl_hat_<id> the wardrobe already names).

Hats are drawn the way the hair is (hair2v.py): each hat is a function of a frame that adds its parts on that frame's head in the head's
own design space (hairs2.HC: front and back the face's middle at x 48, the crown at y 36, the brows at about 49; side on W's, E mirrors
it), rendered ONCE per body, facing and head pitch on the bald head (hair2v.pitch_ref), and pasted on every frame at the head's
whole-pixel offset, cut only where the frame has a part of a higher depth in front (a hand at the face). A hat is rigid on the head: no
follow-through. The hair under it is marked in #ff00ff, the composer's cut (wardrobe378.js wdComposeRows): every pixel above the hat's
lowest row in each of its columns, near the head, that the hat itself does not cover (the hair stays under the hat; what hangs below
the brim shows).

The hat rule (CLOTHES2.md, the coordinator's, after the cowboy's round 2; HATS2.md): facing N, on every frame of an overhead tool (the
axe, pick and hoe raised over the crown), the tool clears the hat by 2+ px, crosses it (shows past the hat's outline on two OPPOSITE
sides along the tool's OWN axis), or is wholly hidden; never partly in the crown, never touching. A hat tall enough (the top hat, the
witch's cone) hides the raised tool as the rig has it, behind the head; a low hat (the cowboy's, the straw's) cannot, so on those frames
its layer carries the tool IN FRONT (`OVER`): the crown and the hair are cut where the tool's head stands over the skull, so the game's
own tool shows there, and below the skull's top the layer paints the tool's haft, copied from the shared tool sheet, down over the band,
the brim and the back of the head to the nape, where the raised arms show. HATS2.md says why.

  python3 hats2.py layers <hat,...|s0> [OUT]   -> the staged sheets (default judge/_h2run/layers; NOT spr/hd)
  python3 hats2.py judge <hat,...|s0> DIR      -> the checks (check.txt) and the judge sheets in DIR
  python3 hats2.py lean <hat,...|s1> DIR       -> round 2's lean folder: s0's own sheets beside the new, the 1x strip, check.txt
"""
import os, sys, math, json, pickle
os.environ.setdefault('ART2X_H', '168')
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
import hair2v as HV
import hairs2
import clothes2 as C2   # (read only: its slot materials' setup and the night plate's measures)
pl2x = HV.pl2x; S = HV.S
import player2x as X2
from player2x import H, W, PX, PY, RAMPS, MAT_ID, MAT_NAME, CAP, Part, poly_mask, ell_mask, n_ell, n_dome
import hd_index as HI

FACINGS, FH = pl2x.FACINGS, pl2x.FH
HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.environ.get('HATS_RUN') or os.path.join(HERE, 'judge', '_h2run')   # (local, gitignored: caches and staged sheets)
K8 = np.ones((3, 3), bool); C4 = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)

# ---------------------------------------------------------------- the materials (key set b: each slot's six v2 steps)
MATS = {'h2_hat': 'hatColor', 'h2_hatl': 'hatColor', 'h2_hatg': 'hatColor', 'h2_hatd': 'hatColor', 'h2_hatb': 'hatColor', 'h2_hatm': 'hatColor',
        'h2_hat2': 'hat2', 'h2_hat2l': 'hat2', 'h2_hat2g': 'hat2', 'h2_hat2b': 'hat2', 'h2_hat2d': 'hat2', 'h2_met': 'metal', 'h2_metg': 'metal',
        'h2_hat2m': 'hat2', 'h2_hatn': 'hatColor'}
HELD = {'h2_hatl': 4, 'h2_hatg': 5, 'h2_hatd': 1, 'h2_hatb': 3, 'h2_hat2l': 4, 'h2_hat2g': 5, 'h2_hat2b': 3, 'h2_hat2d': 1, 'h2_met': 4, 'h2_metg': 5,
        'h2_hat2m': 2, 'h2_hatn': 2}   # (batch 1 round 3: a fold's shaded third, the second colour's mid step; a knit's held mid step)
_SET = []
def setup():
    if _SET: return
    HV.setup(); C2.setup()
    for m, slot in MATS.items():
        RAMPS[m] = pl2x.style_ramp(slot)
        if m not in MAT_ID: MAT_ID[m] = len(MAT_NAME); MAT_NAME.append(m)
        CAP[m] = 4; X2.MINCL[m] = 4   # (felt and straw stop at the light step; a held line or a shine is its own material)
        if m in HELD: CAP[m] = HELD[m]; X2.FLOOR[m] = HELD[m]; X2.MINCL[m] = 1 if HELD[m] in (1, 5) else 2
    X2.FLOOR['h2_hatm'] = 2   # (a crown's shaded side never under the mid step: no deep blot inside the felt)
    RAMPS['h2_ink'] = ['#%02x%02x%02x' % BRIM_INK] * 6
    if 'h2_ink' not in MAT_ID: MAT_ID['h2_ink'] = len(MAT_NAME); MAT_NAME.append('h2_ink')
    CAP['h2_ink'] = 5; X2.MINCL['h2_ink'] = 1; S.OUTLINE_COLS.add(BRIM_INK)
    RAMPS['h2_glass'] = list(GLASS_RAMP)   # (batch 4 round 3b) the miner's lamp glass: a fixed warm pale ramp no dye moves (unkeyed, as BRIM_INK)
    if 'h2_glass' not in MAT_ID: MAT_ID['h2_glass'] = len(MAT_NAME); MAT_NAME.append('h2_glass')
    CAP['h2_glass'] = 5; X2.FLOOR['h2_glass'] = 3; X2.MINCL['h2_glass'] = 1
    S.OUTLINE_COLS.update(X2.hx(RAMPS[m][0]) for m in MATS)
    _SET.append(1)

def keys_of(*slots):
    out = set()
    for s in slots: out |= {tuple(c) for c in HI.ramp2(pl2x.SLOT[s], HI.kind2(s))}
    return out

GLASS_RAMP = ('#3a2a1a', '#6a5232', '#a08454', '#cfb276', '#ead29c', '#fbefca')   # (batch 4 round 3b) lit glass, not a light: by moonlight graded as any px
BRIM_INK = tuple(int(v) for v in pl2x.TOOL_PAL['K'][:3])   # (the coordinator's ruling 3 on s1: every brim's bottom outline row in a near-black no dye moves (the shared
# tool sheet's outline, which the painted haft already brings into a low hat's layer): the band's own dark was near-black only for dark
# bands, and the cowboy's cream band gave none)
HAT_Z = 53.0   # over the head (50) and the ear (49 front on, 51 side on); the frame's hands raised in front of the face cut it

def part(name, m, mat, nrm, z, pat=None, contour=2, mincl=None, nocontour=()):
    p = Part(name, m, mat, nrm, z, contour=contour, pattern=pat, mincl=mincl); p.nocontour = nocontour; return p

def roll(m, dx, dy):
    out = np.zeros_like(m); h, w = m.shape
    ys0, ys1 = max(0, dy), min(h, h + dy); xs0, xs1 = max(0, dx), min(w, w + dx)
    out[ys0:ys1, xs0:xs1] = m[ys0 - dy:ys1 - dy, xs0 - dx:xs1 - dx]; return out

def under_edge(m):
    """a shape's lowest row in each column, one pixel in from its outline (the run along its under edge): a brim's binding"""
    ring = m & ~ndi.binary_erosion(m, iterations=1)
    in1 = m & ~ring & ndi.binary_dilation(ring, iterations=1) & ~ndi.binary_erosion(m, iterations=2)
    dn = roll(ring, 0, -1)   # (the outline under it, straight or on the slant: where a brim's tip curls up its under edge runs on a slope,
    # and only the px straight over the outline left gaps there, where the outline met the hair with no line between: the night's boundary)
    return in1 & (dn | roll(dn, 1, 0) | roll(dn, -1, 0))

def lit_rows(m, n=1):
    """a shape's top n rows one pixel in from its outline (a lit rim: a lit line on the top row itself is lost to the outline)"""
    ring = m & ~ndi.binary_erosion(m, iterations=1); out = np.zeros_like(m); cur = m & ~ring
    for _ in range(n):
        top = cur & ~roll(cur, 0, 1); out |= top; cur = cur & ~top
    return out

# ---------------------------------------------------------------- the brims (seen a little from above: STANDARD's 3/4 view)
def brim_front(c, R, yt, depth, curl, dip, rise=0.0, curl_p=2.4, thick=1.0, cx=48.0, n=61):
    """front and back: the brim's top surface an ellipse about the crown's foot (cx, yt), R px either side, `depth` rows deep at its
    middle, its sides curled up `curl` px at the tips (curl_p: how late the curl starts), its front dipping `dip` at the middle; -> (the
    whole brim, the line of the crown's foot per column: cl(x))"""
    xs = np.linspace(-R, R, n)
    cl = lambda x: yt + dip - (curl + dip) * (abs(x) / R) ** curl_p - rise
    hb = lambda x: 0.3 + depth * math.sqrt(max(0.0, 1.0 - (x / R) ** 2))
    m = c.poly([(cx + x, cl(x) - hb(x)) for x in xs] + [(cx + x, cl(x) + hb(x) + thick) for x in xs[::-1]])
    return m, cl

def near_half(c, m, cl, cx=48.0, R=30.0):
    """the brim's near half (in front of the crown's foot line) as the screen shows it"""
    xs = np.linspace(-R - 1, R + 1, 123); pts = [c.hp(cx + x, cl(max(-R, min(R, x)))) for x in xs]
    lx, ly = np.array([p[0] for p in pts]), np.array([p[1] for p in pts]); o = np.argsort(lx)
    return m & (PY >= np.interp(PX, lx[o], ly[o]) - 0.2)

BOW_FRAMES = {('reach', 2), ('reach', 3)}   # (the coordinator's ruling 2 on s1: side on, the reach's two deepest frames carry the head 25-28 px
# forward and bow it 8-10 degrees, and a brim reaching past the brow ran off the 96 px cell. In those two frames only the brim's FRONT is
# drawn foreshortened, tilted toward the ground with the bow, so the whole hat fits the cell; the back stays full. A per-frame shape, as the
# hair's per-clip ones: the sprite is keyed by it)
BOW_DEG = 0.0   # (the straw's lock, the coordinator: the hat looked slid back with its front flopped down) the head's own pitch in those
# frames (8-10 degrees, about the top of the neck: style2x HC.rot) already turns the whole hat with it, front down and back up, rigid on the
# head; round 2's extra 40 degree turn of the front on top of it was the flop. Now only the front is foreshortened, and only by the least
# the cell needs in that frame (`bow_k`), so the brim does not jump between frames
BOW_KS = [round(1.0 - 0.05 * j, 2) for j in range(17)]   # the shares tried, longest first (1.0 down to 0.2)
def bowed(c): return bool(getattr(c.F, 'bow', False))
def bow_share(c): b = getattr(c.F, 'bow', False); return 1.0 if b is True else float(b)
def brim_side(c, xc, L, yc0, front, back, depth=1.8, thick=1.1, n=61, bow=None):
    """side on (W's design, E mirrors it): the brim a lens CENTRED on the crown's middle column xc, L px either side, the same reach in
    front and behind (round 2, STANDARD 7: s0's brims stopped at the brow and ran 17 px past the back of the skull, a stick through the
    head). Its centre line cl(x) = yc0 + front(u) in front of the crown (u = (xc - x) / L, 0 to 1) and yc0 + back(u) behind it, so a
    brim pulled low in front has front(1) > 0 (down the screen). -> (the whole brim, cl)"""
    def cl(x):
        u = (xc - x) / L
        return yc0 + (front(min(u, 1.05)) if u >= 0 else back(min(-u, 1.05)))
    def hb(x): u = (x - xc) / L; return 0.3 + depth * math.sqrt(max(0.0, 1.0 - u * u))
    xs = np.linspace(xc - L, xc + L, n)
    if not bow: return c.poly([(x, cl(x) - hb(x)) for x in xs] + [(x, cl(x) + hb(x) + thick) for x in xs[::-1]]), cl
    xf, k = bow; ca, sa = k * math.cos(math.radians(BOW_DEG)), k * math.sin(math.radians(BOW_DEG))
    def tw(x, y):   # (ruling 2, the lock) the brim in front of the crown's front foot xf foreshortened: d px out lands d*k out
        d = xf - x
        return (x, y) if d <= 0 else (xf - d * ca, y + d * sa)
    def cl2(x):     # the turned centre line, in the screen's columns
        d = xf - x
        if d <= 0: return cl(x)
        d0 = d / ca; return cl(xf - d0) + d0 * sa
    return c.poly([tw(x, cl(x) - hb(x)) for x in xs] + [tw(x, cl(x) + hb(x) + thick) for x in xs[::-1]]), cl2

def side_visible(c, brim, cl, crown, xc, L):
    """side on, what shows of the brim: its near half (under the crown's foot line, in front of the crown) and whatever lies outside
    the crown"""
    pts = [c.hp(x, cl(x)) for x in np.linspace(xc - L - 1, xc + L + 1, 140)]
    lx, ly = np.array([p[0] for p in pts]), np.array([p[1] for p in pts]); o = np.argsort(lx)
    return brim & ((PY >= np.interp(PX, lx[o], ly[o]) - 0.2) | ~crown)

UNDER_LINE = ('cowboy', 'witch')   # (the lock round, the coordinator's ruling on night-pale: the hats whose binding gets a dark under-edge line)
def under_line(bv):
    """(the lock round) a brim's binding and, under it, its dark under-edge line: the line on the row the binding had (one px in from
    the bottom outline), the binding moved up a row. In the maker's palest hat colour by moonlight the binding (cream 0.35, the witch's
    purple 0.27) sat on the hat's own median and the near-black bottom line (0.06) on the shaded fringe's dark step (0.08), so nothing
    parted the hat from the hair (night-pale: the boundary test wants a px 0.08+ from both medians, 0.19-0.27 here); the felt's deep
    step in the pale dye is 0.197. -> (binding, line)"""
    bot = bv & ~roll(bv, 0, -1); line = under_edge(bv) & ~bot
    return roll(line, 0, -1) & bv & ~line & ~bot, line

LINE_MAT = {'cowboy': 'h2_hatd', 'witch': 'h2_hatl'}   # the under-edge line's material. The witch's is LIT (the hat colour's light step held):
# in the pale dye her hat's median is 0.27 by moonlight and the shaded fringe under the brim 0.11, so a parting line must be 0.03 or under
# (even pure black is 0.032) or 0.35 and over; the pale light step is 0.40. The cowboy's pale median is 0.28-0.35 against hair at 0.11-0.15,
# and his felt's deep step (0.197) parts them

ENDS_FIX = {'beanie', 'beret', 'slouch', 'watchcap', 'toque', 'furhat', 'bucket', 'hardhat', 'minerhat', 'deerstalker'}   # (batch 1 round 2) the sideways rule below: the installed hats keep theirs
CORNER_FIX = {'toque'}   # (the chef's hat's lock polish) sprite(): no lit line px past the band's lower corners
def line_fix(rgba, hat, brim, line_rgb, ends=False):
    """after the render, on the brim's bottom edge (brim: its parts' px, 2 px round): the hat's own outline px there (a curled tip's
    lower end, the bold outline's doubled px) turn the near-black bottom line, so it follows the tip round (ruling 3); then where that
    line is two px deep the upper px takes the under-edge line's colour, so every near-black px meeting the hair has the line beside it"""
    ink_c = np.array(BRIM_INK, np.uint8); out_c = np.array(X2.hx(RAMPS['h2_hat'][0]), np.uint8)
    zone = ndi.binary_dilation(brim, iterations=2)
    for _ in range(3):
        ink = hat & (rgba[..., :3] == ink_c).all(-1)
        out = hat & zone & (rgba[..., :3] == out_c).all(-1) & ~ndi.binary_dilation(~zone, iterations=1)
        conv = out & ((hat & ~roll(hat, 0, -1)) | roll(ink, 0, 1))   # on the hat's bottom edge, or under a near-black px
        if not conv.any(): break
        rgba[conv, :3] = ink_c
    ink = hat & (rgba[..., :3] == ink_c).all(-1)
    up = ink & roll(ink, 0, -1)   # a near-black px with another under it
    rgba[up, :3] = line_rgb
    dark = hat & zone & ((rgba[..., :3] == ink_c).all(-1) | (rgba[..., :3] == out_c).all(-1))   # (batch 1 round 2) a band's END where the bold
    for d in ((1, -1) if ends else ()):   # outline doubles it sideways: the inner of the two dark px takes the line, so the line lies beside the px at the hair
        inner = dark & roll(dark, -d, 0) & ~roll(hat, -2 * d, 0) & ~roll(dark, d, 0)
        rgba[inner & ~lit_rows(hat, 1), :3] = line_rgb
    return rgba

def over_bottom(m):
    """every px at or over m's lowest row in its column (the columns m does not reach: all of them): a crown's foot kept inside its brim"""
    rows = np.where(m.any(0), H - 1 - np.argmax(m[::-1], axis=0), H)
    return PY <= rows[None, :]

def dark_bottom(out):
    """the brim's bottom outline row drawn in the second colour's dark (its outline step: the band's near-black, 0.05 by moonlight), the
    rest of the brim as drawn: in the maker's palest hat colour the hat's own outline (0.10 by moonlight) sits 0.05 from brown hair (0.15)
    and nothing parts them (the coordinator's ruling 1, `night-pale`); the band's dark does, and by day it is the same near-black line"""
    bm = [p for p in out if p.name == 'hat_brim'][0]; bnd = [p for p in out if p.name == 'hat_bind']
    bv = bm.mask | (bnd[0].mask if bnd else False)
    for p in out:
        if p.name == 'hat_line': bv = bv | p.mask   # (the under-edge line lies over the bottom row: without it the binding read as the bottom)
    bot = bv & ~roll(bv, 0, -1)
    bm.mask = bm.mask & ~bot
    if bnd: bnd[0].mask = bnd[0].mask & ~bot
    out.append(part('hat_bind_out', bot, 'h2_ink', bm.normal, bm.z + 0.01)); return out

# ---------------------------------------------------------------- the hats
# Each: hat(c) -> [Part]; c is hairs2.HC on the frame's head. Front on (S) and from behind (N) share a shape where the hat is round;
# side on it is W's design (E mirrors it); the light is the screen's top left in every facing (the renderer's).

BIND = {'cowboy': 'h2_hat2b', 'witch': 'h2_hat2g', 'top': 'h2_hat2g', 'straw': 'h2_hatd'}   # each brim's under edge (the night's lit edge)

COWBOY_R = {'m': 17.2, 'f': 17.2}   # (the final polish, the coordinator's ruling: side on the brim at least as long as front on, within the
# tools' limits: side on it is 34 (17.5 either side, the most that clears the hafts), so front on 17.2 (34 across; the lock's 19 gave 37), its
# curl 4.6 on the shorter brim (5.4 rose as steep tabs))
# (the lock round, the coordinator's ruling: the brim as long across front on as front to back side on,
# a real brim's; 38 px across against side on 35. Round 4 had 43 against 49: side on the brim's front tip ended under the axe's wind-up haft,
# a junction, not a crossing. A smaller hat is fine: its crown's notch, its pinches and the curled sides carry the read)
COWBOY_CROWN_W = [(40.4, 41.0), (40.8, 37.0), (42.2, 33.0), (44.6, 31.0), (47.0, 30.8), (49.6, 31.8), (52.4, 30.6), (56.0, 29.0), (59.6, 28.6),
                  (62.4, 30.2), (63.6, 34.8), (63.8, 41.0)]   # (round 4) the cattleman's profile side on: the pinched front lower, a dip
# along the top where the crease runs, the back the tallest
COWBOY_FRONT = dict(depth=5.0, curl=4.6, dip=3.4, curl_p=1.6)   # front and back: the brim's top surface, its sides' curl and its front's dip
# (the lock round: on the shorter brim the curl starts early, a taco's U sweep; round 4's late curl (2.4) left two tabs at the tips)
COWBOY_BACK_TOP = 9.5   # (the lock round, the critic's lid: from behind at 8.0 the hoe's edge-on blade at its wind-up (N2, N3) lay on the
# crown's level top, rows 26-28 on its top row; the ruling: hide it wholly or show it 2+ px over. 9.5 covers the blade with the crown (the hoe
# behind, hidden, the rule's third case), as the axe's lift N1 is; showing it 2 px over needed a crown 5.5 px tall from behind)
COWBOY_SIDE = dict(L=17.5, dip=6.0, flip=2.0)   # (the lock round, the coordinator's ruling: the brim CLEAR of the hafts side on.
# Centred on its crown, 17.5 px either side (35 long against the front's 37): every side-on tool frame keeps 2+ px (`side_clear`); a scan of
# the length: 19 left a 1 px gap at axe E3 and rod E2 and touched the rod's power frame W2 (the rod stands upright there, so the dip does
# not help), 18 still a 1 px gap at rod W2; 17.5 is clear with any dip. Round 2 crossed the hafts at 25 (the tip ended under the axe's
# wind-up haft, which read as a junction). The front pulled low to the brow, the back flipped up a touch, both scaled to the length)
def cowboy_side_s0(c):
    """s0's side-on brim (front 15.4, back 33: off its crown's middle by 8.8 px), kept only as `turned`'s can-fail"""
    xc, Lf, Lb, yc0 = 52.0, 15.4, 33.0, 40.8
    def cl(x): return yc0 + 1.0 * ((xc - x) / Lf) ** 2 if x < xc else yc0 - 2.4 * ((x - xc) / Lb) ** 2.2
    def hb(x): u = (x - xc) / (Lf if x < xc else Lb); return 0.3 + 1.8 * math.sqrt(max(0.0, 1.0 - u * u))
    xs = np.linspace(xc - Lf, xc + Lb, 57)
    brim = c.poly([(x, cl(x) - hb(x)) for x in xs] + [(x, cl(x) + hb(x) + 1.1) for x in xs[::-1]])
    crown = c.poly(COWBOY_CROWN_W)
    pts = [c.hp(x, cl(x)) for x in np.linspace(xc - Lf - 1, xc + Lb + 1, 120)]
    lx, ly = np.array([p[0] for p in pts]), np.array([p[1] for p in pts]); o = np.argsort(lx)
    bv = brim & ((PY >= np.interp(PX, lx[o], ly[o]) - 0.2) | ~crown)
    return [part('hat_crown', crown, 'h2_hat', n_ell(40, 30, 13, 10, 0.8), HAT_Z), part('hat_brim', bv, 'h2_hat', n_ell(40, 36, 26, 7, 0.6), HAT_Z + 0.5)]

def crown_mid(pts): xs = [p[0] for p in pts]; return (min(xs) + max(xs)) / 2.0

def cowboy(c):
    F = c.F; out = []
    if c.side:
        crown = c.poly(COWBOY_CROWN_W); xc = crown_mid(COWBOY_CROWN_W); yc0 = 40.8; K = COWBOY_SIDE; L = K['L']
        brim, cl = brim_side(c, xc, L, yc0, lambda u: K['dip'] * u ** 1.7, lambda u: -K['flip'] * u ** 2.2, bow=(min(p[0] for p in COWBOY_CROWN_W), bow_share(c)) if bowed(c) else None)
        bv = side_visible(c, brim, cl, crown, xc, L)
        band = c.poly([(39.4, 41.0), (39.8, 37.6), (64.2, 37.6), (64.2, 41.0)]) & crown & ~bv
        pinch = c.poly([(41.6, 34.0), (43.6, 30.8), (45.8, 31.8), (43.6, 35.6)]) & crown
        crease = c.poly([(46.4, 31.8), (59.4, 29.8), (59.0, 31.2), (46.8, 33.0)]) & crown
        hx, hy = c.hp(51.0, 33.0)
        pat = np.zeros((H, W), int); pat[crease | pinch] = -1
        out.append(part('hat_crown', crown & ~band, 'h2_hat', n_ell(hx - (3 if not c.mir else -3), hy - 3, 13, 10, 0.8), HAT_Z, pat))
        out.append(part('hat_band', band, 'h2_hatd', n_ell(hx, hy, 13, 6, 0.6), HAT_Z + 0.1, None, contour=0))
        bz = HAT_Z + 0.5
    else:
        back = c.fac == 'N'; R = COWBOY_R[F.body]; yt = 36.0
        brim, cl = brim_front(c, R, yt, **COWBOY_FRONT)
        if back:   # (round 4: from behind its top level (the crease's dent drawn, not cut): the raised axe and pick pass in front of it,
            # and the axe's head at its lift (N1) and the hoe's blade at its wind-up (N2, N3), under the crown's top, are wholly hidden)
            hx_, hy_ = 6.2, COWBOY_BACK_TOP
            crown = c.poly([(48 - 14.6, yt + 5.0), (48 - 14.2, yt + 0.6), (48 - 12.8, yt - 4.4), (48 - 10.4, yt - 7.6), (48 - hx_, yt - hy_),
                            (48 - 3.6, yt - hy_ - 0.3), (48 - 1.2, yt - hy_ - 0.3), (48 + 1.2, yt - hy_ - 0.3), (48 + 3.6, yt - hy_ - 0.3), (48 + hx_, yt - hy_),
                            (48 + 10.4, yt - 7.6), (48 + 12.8, yt - 4.4), (48 + 14.2, yt + 0.6), (48 + 14.6, yt + 5.0)])
        else:   # (the lock round, the critic: the front crown read as a lump) the cattleman's front: a V notch where the crease ends (3.4 px
            # deep), a rounded lobe either side, the sides drawn in toward the top where the front is pinched
            crown = c.poly([(48 - 14.6, yt + 5.0), (48 - 14.2, yt + 0.6), (48 - 13.0, yt - 4.0), (48 - 10.8, yt - 7.2), (48 - 8.4, yt - 8.8), (48 - 6.0, yt - 9.4),
                            (48 - 3.8, yt - 9.0), (48 - 1.8, yt - 7.6), (48, yt - 6.0), (48 + 1.8, yt - 7.6), (48 + 3.8, yt - 9.0), (48 + 6.0, yt - 9.4),
                            (48 + 8.4, yt - 8.8), (48 + 10.8, yt - 7.2), (48 + 13.0, yt - 4.0), (48 + 14.2, yt + 0.6), (48 + 14.6, yt + 5.0)])
        crown &= over_bottom(brim)   # (the lock round: the short brim's curled tips left the crown's foot showing under them, 3 rows of outline)
        bv = near_half(c, brim, cl, R=R) | (brim & ~crown)
        band = crown & c.below(yt + 0.2) & c.above(yt + 2.8) & ~bv
        pat = np.zeros((H, W), int)
        if not back:   # the pinches: two dents from the notch down and out (an inverted V, the teardrop's sides), each a dark stroke with
            # a lit ridge on its outer side, where the felt between the pinch and the side turns to the light; the left lobe's top lit
            for sg in (-1, 1):
                pat[c.poly([(48 + sg * 1.0, yt - 6.4), (48 + sg * 2.4, yt - 6.8), (48 + sg * 6.2, yt - 1.2), (48 + sg * 4.8, yt - 0.8)]) & crown] = -1
            ridge = c.poly([(48 - 2.6, yt - 7.6), (48 - 3.6, yt - 8.0), (48 - 7.4, yt - 2.6), (48 - 6.4, yt - 2.0)]) & crown & (pat == 0)
            pat[ridge | (lit_rows(crown, 2) & (PX < c.X(46.0)) & (pat == 0))] = 1
        else: pat[c.poly([(46.6, yt - hy_ + 1.6), (49.4, yt - hy_ + 1.6), (49.0, yt - hy_ + 3.0), (47.0, yt - hy_ + 3.0)]) & crown] = -1   # the crease's dent
        hx, hy = c.hp(44.0, yt - 3.0)
        out.append(part('hat_crown', crown & ~band, 'h2_hat', n_ell(hx, hy, 15, 11, 0.8), HAT_Z, pat))
        out.append(part('hat_band', band, 'h2_hatd', n_ell(hx, hy, 15, 6, 0.6), HAT_Z + 0.1, None, contour=0))
        bz = HAT_Z + 0.5
    # the brim: its top surface lit, its near edge (the thickness, toward us) a step darker, a binding along its under edge in the
    # second colour (round 4, the critic's point 3: held at the second colour's base step, a step under round 3's lit cream, so it is
    # no longer the brightest value on the head; it still parts the brim from the hair under it at night)
    edge = bv & ~roll(bv, 0, -2); bind, line = under_line(bv)
    pat = np.where(bv, 1, 0); pat[edge] = -1
    bx, by = c.hp(44.0 if not c.side else 51.0, 30.0)
    out.append(part('hat_brim', bv & ~bind & ~line, 'h2_hat', n_ell(bx, by + 6, 26, 7, 0.6), bz, pat))
    out.append(part('hat_bind', bind, 'h2_hat2b', n_ell(bx, by + 6, 26, 7, 0.6), bz + 0.01, None, contour=0))
    out.append(part('hat_line', line, LINE_MAT['cowboy'], n_ell(bx, by + 6, 26, 7, 0.6), bz + 0.01, None, contour=0))   # (the lock round: the binding's
    # dark under-edge line, the felt's deep step held, under_line)
    return dark_bottom(out)


# ---- the witch's hat: a tall cone with a crooked tip and a wide soft brim (43 px across: the rod, as the cowboy's), a band in the second colour with a small buckle. The tip bends
# back and to the wearer's right (one bend in 3D: front on toward the screen's left, from behind the screen's right, side on toward the
# back of the head: from behind it covers the pick's raised head where it rises to the right). From behind the cone stands over the crown's middle, so the raised axe's head behind the head is wholly hidden by it
# and the pick's head crosses it (its ends past both sides of the cone, along its own bar)
WITCH = dict(R=21.4, yb=37.4, hw=14.2, ytip=4.0, bend=(5.0, 6.5), p=0.55)
WITCH_SIDE = dict(L=25.0, droop_f=6.0, droop_b=1.8)
def cone_pts(c, yb, ytip, hw, p, bend_x, n=24, cx=48.0, lean=0.0):
    """a cone's outline from its base (y yb, half-width hw) to its tip, its sides convex (p < 1), the upper part bent bend_x px
    (quadratic from the base), as a polygon in the head's space"""
    L, R = [], []
    for k in range(n + 1):
        t = k / n; y = yb + (ytip - yb) * t; w = hw * (1.0 - t) ** p; b = bend_x * t ** 2.2 + lean * t
        L.append((cx + b - w, y)); R.append((cx + b + w, y))
    return L + R[::-1]
WITCH_CREASES = ((15.4, 0.62, 1.6), (21.0, 0.38, 0.9))   # (y at the inner edge, the share of the cone's width it runs, how far it drops)
def witch_creases(c, pts):
    """the witch's folds under the crook: per crease a 1 px stroke from just outside the cone's inner edge (the side the tip bends toward)
    curving down toward the middle, its last third thinning to nothing (the head's space)"""
    n = len(pts) // 2; L, R = pts[:n], pts[n:][::-1]
    def edge(side, y):
        ys = np.array([p[1] for p in side]); xs = np.array([p[0] for p in side]); o = np.argsort(ys); return float(np.interp(y, ys[o], xs[o]))
    bend = (L[-1][0] + R[-1][0]) / 2.0 - (L[0][0] + R[0][0]) / 2.0   # the tip's lean: the inner side is the side it leans to
    out = np.zeros((H, W), bool)
    for y0, share, drop in WITCH_CREASES:
        xl, xr = edge(L, y0), edge(R, y0); w = xr - xl
        x0, sgn = (xl - 1.0, 1.0) if bend < 0 else (xr + 1.0, -1.0)
        k = 9; top = []; bot = []
        for j in range(k + 1):
            t = j / k; x = x0 + sgn * t * (share * w + 1.0); y = y0 + drop * t ** 1.6
            th = 1.05 if t < 0.66 else 1.05 * (1.0 - (t - 0.66) / 0.34) + 0.35
            top.append((x, y)); bot.append((x, y + th))
        out |= c.poly(top + bot[::-1])
    return out

def witch(c):
    F = c.F; out = []; Wt = WITCH
    if c.side:
        xc, yc0, K = 52.0, 41.0, WITCH_SIDE; L = K['L']   # (round 2: centred on the cone's foot, 26.5 either side as the cowboy's)
        brim, cl = brim_side(c, xc, L, yc0, lambda u: K['droop_f'] * u ** 1.6, lambda u: K['droop_b'] * u ** 2.0, depth=1.7, bow=(xc - Wt['hw'] + 1.0, bow_share(c)) if bowed(c) else None)   # (a soft brim:
        # both ends droop, the front pulled low to the brow)
        cpts = cone_pts(c, Wt['yb'] + 3.0, Wt['ytip'] + 1.0, Wt['hw'] - 1.0, Wt['p'], Wt['bend'][1], cx=xc, lean=1.0); cone = c.poly(cpts)   # (its foot down into the
        # brim: centred, the brim's top met the cone's foot on a fraction and left a 1 px row of holes where the hair showed)
        bv = side_visible(c, brim, cl, cone, xc, L)
        band = cone & c.below(Wt['yb'] - 2.6) & ~bv
        buckle = c.poly([(40.6, Wt['yb'] - 2.8), (43.4, Wt['yb'] - 2.8), (43.4, Wt['yb'] + 0.6), (40.6, Wt['yb'] + 0.6)]) & band
        lc = (40.0, 20.0)
    else:
        back = c.fac == 'N'; R = Wt['R']; yt = 38.6
        brim, cl = brim_front(c, R, yt, depth=4.2, curl=-0.6, dip=0.8, curl_p=2.0, thick=1.2)   # (a soft brim: its sides droop a touch, curl < 0; more and its tip came within 1 px of the club raised beside the face at the strike's wind-up)
        bx = Wt['bend'][0] * (1 if back else -1)
        cpts = cone_pts(c, Wt['yb'], Wt['ytip'], Wt['hw'], Wt['p'], bx); cone = c.poly(cpts)
        bv = near_half(c, brim, cl, R=R) | (brim & ~cone)
        band = cone & c.below(Wt['yb'] - 3.4) & ~bv
        buckle = (c.poly([(44.4, Wt['yb'] - 3.6), (51.6, Wt['yb'] - 3.6), (51.6, Wt['yb'] + 0.4), (44.4, Wt['yb'] + 0.4)]) & band) if not back else np.zeros((H, W), bool)
        lc = (40.0, 18.0)
    hx, hy = c.hp(*lc)
    cm = cone & ~band
    pat = np.zeros((H, W), int)
    # (the lock round, the critic: two even rows across the whole cone read as ribs, METHOD step 5) the folds where the bend crooks,
    # on its INNER side only (front on the screen's left, from behind the right, side on the back): two short creases of different
    # lengths and heights, each starting at the cone's edge and curving down as it wraps round toward the middle, thinning out
    pat[witch_creases(c, cpts) & cm] = -1
    out.append(part('hat_cone', cm, 'h2_hat', n_ell(hx, hy + 6, 9, 22, 0.75), HAT_Z, pat))
    out.append(part('hat_band', band & ~buckle, 'h2_hat2l', n_ell(hx, hy + 18, 12, 6, 0.6), HAT_Z + 0.1, None, contour=0))   # (round 2, the
    # coordinator's point 4: the band at the second colour's light step (s0's base step nearly vanished on the night plate)
    if buckle.any():
        hole = ndi.binary_erosion(buckle, iterations=1)
        lit_b = buckle & ~hole & (~roll(buckle, 0, 1) | ~roll(buckle, 1, 0))   # (its top and left edge: the buckle's lit edge)
        out.append(part('hat_buckle', buckle & ~hole & ~lit_b, 'h2_met', n_ell(hx, hy, 6, 6, 0.5), HAT_Z + 0.2, None, contour=0))
        out.append(part('hat_buckle_lit', lit_b, 'h2_metg', n_ell(hx, hy, 6, 6, 0.5), HAT_Z + 0.21, None, contour=0))
        out.append(part('hat_buckle_in', hole, 'h2_hat2d', n_ell(hx, hy, 6, 6, 0.5), HAT_Z + 0.2, None, contour=0))
    edge = bv & ~roll(bv, 0, -2); bind, line = under_line(bv)
    pat = np.where(bv, 1, 0); pat[edge] = -1
    bx_, by_ = c.hp(44.0 if not c.side else 51.0, 32.0)
    out.append(part('hat_brim', bv & ~bind & ~line, 'h2_hat', n_ell(bx_, by_ + 6, 26, 7, 0.6), HAT_Z + 0.5, pat))
    out.append(part('hat_bind', bind, BIND['witch'], n_ell(bx_, by_ + 6, 26, 7, 0.6), HAT_Z + 0.51, None, contour=0))   # (its lit edge: the
    # brim's under edge in the band's colour, its highlight held: the line that parts it from the hair at night)
    out.append(part('hat_line', line, LINE_MAT['witch'], n_ell(bx_, by_ + 6, 26, 7, 0.6), HAT_Z + 0.51, None, contour=0))   # (the lock round: its
    # under-edge line for the pale dyes, LIT: under_line, LINE_MAT)
    return dark_bottom(out)

# ---- the top hat: a tall silk cylinder flaring a little to its top, its top seen a little from above, a band in the second colour and
# a narrow brim curled up at the sides. From behind the crown hides every raised tool's head (it stands 27 px over the brim, 25 across)
TOP = dict(hw0=12.2, hw1=13.0, ytop=9.6, yb=37.2, R=15.6)   # (the final polish, the coordinator's ruling: side on the brim at least as long
# as front on: front on R 15.6, 31 across (the lock's 18.6 gave 37 against side on 27))
TOP_SIDE_L = 16.2   # (the final polish: side on 16.2 either side of the crown, 31 long; scanned: with the crown 1.2 px further back 16.2 keeps 2+ px
# off the axe's and pick's heads at their leads; at the lock's place 15.2 met them, 14.8 the most)
TOP_SIDE_XC = 51.8   # side on the crown's middle column (the brim centred on it; the lock's 50.6)
def top(c):
    F = c.F; out = []; T = TOP
    if c.side:
        xc, yc0, L = TOP_SIDE_XC, 40.4, TOP_SIDE_L   # (round 2: the approved hat's brim centred on its crown, 14 either side (s0: front 12,
        # back 16); 14 in front still keeps 2+ px off the axe's and pick's lead, so the narrow brim clears every tool side on)
        brim, cl = brim_side(c, xc, L, yc0, lambda u: -1.6 * u ** 2.4, lambda u: -1.8 * u ** 2.4, depth=1.6)   # (curled at front and back)
        x0, x1 = xc - T['hw0'] + 0.6, xc + T['hw0'] - 0.6
        crown = c.poly([(x0, T['yb'] + 1.6), (x0 - 0.8, T['ytop'] + 1.4), (x0 - 0.4, T['ytop']), (x1 + 0.4, T['ytop']), (x1 + 0.8, T['ytop'] + 1.4), (x1, T['yb'] + 1.6)])
        topm = c.poly([(x0 - 0.6, T['ytop']), (x1 + 0.6, T['ytop']), (x1 + 0.6, T['ytop'] + 1.6), (x0 - 0.6, T['ytop'] + 1.6)]) & crown
        bv = side_visible(c, brim, cl, crown, xc, L)
        band = crown & c.below(T['yb'] - 3.2) & ~bv
        sx0 = x0 + 3.0
    else:
        R = T['R']; yt = T['yb'] + 1.0
        brim, cl = brim_front(c, R, yt, depth=2.6, curl=3.6, dip=1.4, curl_p=2.6)
        crown = c.poly([(48 - T['hw0'], T['yb'] + 1.0), (48 - T['hw1'], T['ytop'] + 1.6), (48 - T['hw1'] + 0.6, T['ytop']), (48 + T['hw1'] - 0.6, T['ytop']),
                        (48 + T['hw1'], T['ytop'] + 1.6), (48 + T['hw0'], T['yb'] + 1.0)])
        topm = c.poly([(48 - T['hw1'] + 0.4, T['ytop']), (48 + T['hw1'] - 0.4, T['ytop']), (48 + T['hw1'] - 0.4, T['ytop'] + 2.0), (48 - T['hw1'] + 0.4, T['ytop'] + 2.0)]) & crown
        bv = near_half(c, brim, cl, R=R) | (brim & ~crown)
        band = crown & c.below(T['yb'] - 3.6) & ~bv
        sx0 = 48 - T['hw0'] + 3.4
    hx, hy = c.hp(40.0, 18.0)
    side = crown & ~band & ~topm
    # the silk's sheen: one crisp vertical streak on the lit side (its own material, the highlight held), a px in from the left edge
    streak = side & c.poly([(sx0, T['ytop'] + 3.0), (sx0 + 2.2, T['ytop'] + 3.0), (sx0 + 2.2, T['yb'] - 5.0), (sx0, T['yb'] - 5.0)])
    out.append(part('hat_crown', side & ~streak, 'h2_hat', n_ell(hx + 4, hy, 10, 30, 0.85), HAT_Z))
    out.append(part('hat_shine', streak, 'h2_hatg', n_ell(hx, hy, 6, 30, 0.6), HAT_Z + 0.05, None, contour=0))
    out.append(part('hat_top', topm, 'h2_hatl', n_ell(hx, hy - 10, 14, 4, 0.5), HAT_Z + 0.06, None))
    out.append(part('hat_band', band, 'h2_hat2', n_ell(hx + 4, hy + 18, 12, 6, 0.6), HAT_Z + 0.1, np.where(lit_rows(band), 1, 0), contour=0))
    edge = bv & ~roll(bv, 0, -2); bind = under_edge(bv)
    pat = np.where(bv, 1, 0); pat[edge] = -1
    bx_, by_ = c.hp(44.0 if not c.side else 51.0, 32.0)
    out.append(part('hat_brim', bv & ~bind, 'h2_hat', n_ell(bx_, by_ + 6, 20, 6, 0.6), HAT_Z + 0.5, pat))
    out.append(part('hat_bind', bind, BIND['top'], n_ell(bx_, by_ + 6, 20, 6, 0.6), HAT_Z + 0.51, None, contour=0))   # (its lit edge at night)
    return dark_bottom(out)

# ---- the straw hat (round 2): a WIDE flat round brim (65 px across front on, the rod crossing its tips; as long side on, centred), a low
# dome crown flaring to its foot, a band in the second colour. It reads at 1x as today's does (spr/lpc/pl/pl_hat_straw.png): a broad flat
# brim with a lit top and a NOTCHED rim, its weave a row of 2 px blocks a step apart (today's 1 px checker, doubled so it survives the
# halving), a dark under edge, the outline. The weave on the crown and the top surface is quiet (long dashes a step down)
STRAW_R = {'m': 32.0, 'f': 32.0}   # (the rod: front on at its power and back-cast it stands at x 19-23 and from behind at 73-80 in the head's
# space; a tip 15.5 px out from the face's middle has it cross the brim 3+ px in from the tip)
STRAW_CROWN = [(48 - 14.8, 40.0), (48 - 14.4, 36.4), (48 - 13.2, 33.4), (48 - 10.6, 30.4), (48 - 6.6, 28.6), (48 - 2.0, 28.0), (48 + 2.0, 28.0),
               (48 + 6.6, 28.6), (48 + 10.6, 30.4), (48 + 13.2, 33.4), (48 + 14.4, 36.4), (48 + 14.8, 40.0)]   # (front and back: a low dome,
# rounder than the cowboy's, its foot a touch wider than the skull)
STRAW_SIDE = dict(crown=[(40.4, 41.2), (40.8, 37.4), (42.2, 33.6), (45.0, 30.6), (49.0, 29.2), (52.0, 29.0), (55.2, 29.2), (59.2, 30.6), (62.0, 33.6),
                         (63.4, 37.4), (63.8, 41.2)], dip=4.0, droop=0.8, depth=2.4)
STRAW_CURL = -0.4   # px the brim's tips lift front on (a touch under 0: soft straw drooping a little at its tips, which hides the club's top raised behind the wearer's right tip at the strike's wind-up; lifted, the club's end kissed the under edge)
STRAW_THICK = 3.4   # px under the top surface: the rim's front face (the under edge, two rows of notched weave, the outline)
def weave(c, m, rings, step=3.0, dash=(3, 2), seed=1):
    """short dashes one step down along rows (`rings`: per row its own phase), locked to the head (the head's columns)"""
    hx = ((W - PX) - c.ox if c.mir else PX - c.ox).astype(int); yy = np.floor(PY - c.hy).astype(int)
    on = ((yy % int(step)) == 0) & (((hx + yy * 2 + seed) % (dash[0] + dash[1])) < dash[0])
    return m & on
def notches(c, m, w=2):
    """(round 2) the rim's weave: blocks w px wide along it, every other one, locked to the head's columns (kept for comparison)"""
    hx = ((W - PX) - c.ox if c.mir else PX - c.ox).astype(int)
    return m & ((hx // w) % 2 == 0)
STRAW_RUNS = ((3, 2, 2, 3, 4, 2, 2, 2, 3, 3, 2, 2),        # (the straw's lock, the critic: the lower row as the upper shifted 3 px read as
              (2, 3, 4, 2, 2, 2, 3, 2, 2, 4, 3, 2, 2, 3))   # a sewn zig-zag trim) each row of the rim its own uneven runs, on and off in
# turn, none of 1 px (a lone px flickers), the two periods different (26 and 36 px) so they never fall into step
STRAW_DENSE = (0.1, 0.85, 1.0)   # the share of clusters kept: on the lit left of the brim, under the crown, in the shade on the right
STRAW_TIP = 6   # px at each tip of the brim left plain (no weave): the plaits end before the edge
STRAW_DOME = 2.2   # px the dome is raised at its top (the lock round, the critic: side on it read as a saucer); from behind it now covers the
# hoe's edge-on blade at its wind-up (N2, N3), as the cowboy's crown does
def weave_clusters(c, face, crown):
    """the rim's weave as clusters: each row of the rim (`face`, two rows) its own runs along the head's columns; a cluster kept or dropped
    whole by its place on the screen (light from the top left in every facing): almost none on the lit left past the crown, most under
    the crown, all in the shade on the right"""
    hx = ((W - PX) - c.ox if c.mir else PX - c.ox).astype(int)
    lower = face & ~roll(face, 0, -1); out = np.zeros((H, W), bool)
    cc = np.nonzero(crown.any(0))[0]
    if not len(cc): return out
    c0, c1 = cc.min(), cc.max()
    for row, runs in ((face & ~lower, STRAW_RUNS[0]), (lower, STRAW_RUNS[1])):
        seq = []; rid = []
        for k, n in enumerate(runs): seq += [k % 2 == 0] * n; rid += [k] * n
        seq, rid = np.array(seq, bool), np.array(rid); per = len(seq)
        on = seq[hx % per]; run = (hx // per) * len(runs) + rid[hx % per]   # each cluster's own id along the head
        ys, xs = np.nonzero(row & on)
        for r in np.unique(run[ys, xs]):
            m = row & on & (run == r); cols = np.nonzero(m.any(0))[0]; xm = cols.mean()
            dense = STRAW_DENSE[0] if xm < c0 else STRAW_DENSE[2] if xm > c1 else STRAW_DENSE[1]
            if ((int(r) * 7919 + (0 if row is lower else 3)) % 100) / 100.0 < dense: out |= m
    return out
def tips_of(bv, n=STRAW_TIP):
    """the last n px of the brim at each end (its screen columns)"""
    cols = np.nonzero(bv.any(0))[0]
    return (PX < cols.min() + n) | (PX > cols.max() - n) if len(cols) else np.zeros((H, W), bool)
def raised(pts, d):
    """a dome's outline raised d px at its top, its foot kept (each point's height over the foot scaled)"""
    foot = max(y for _, y in pts); top = min(y for _, y in pts); k = (foot - top + d) / (foot - top)
    return [(x, foot - (foot - y) * k) for x, y in pts]
def straw(c):
    F = c.F; out = []; R = STRAW_R[F.body]
    if c.side:
        K = STRAW_SIDE; crown = c.poly(raised(K['crown'], STRAW_DOME)); xc = crown_mid(K['crown']); yc0 = 41.2   # (round 2: centred, as long side on as across)
        brim, cl = brim_side(c, xc, R, yc0, lambda u: K['dip'] * u ** 1.5, lambda u: K['droop'] * u ** 2.0, depth=K['depth'], thick=STRAW_THICK, bow=(min(p[0] for p in K['crown']), bow_share(c)) if bowed(c) else None)
        bv = side_visible(c, brim, cl, crown, xc, R)
        band = crown & c.below(37.6) & ~bv
        lc = (46.0, 31.0)
    else:
        yt = 37.6
        brim, cl = brim_front(c, R, yt, depth=4.0, curl=STRAW_CURL, dip=1.2, curl_p=2.2, thick=STRAW_THICK)
        crown = c.poly(raised([(x, y + 0.6) for x, y in STRAW_CROWN], STRAW_DOME))
        bv = near_half(c, brim, cl, R=R) | (brim & ~crown)
        band = crown & c.below(yt - 1.4) & ~bv
        lc = (42.0, 29.0)
    hx, hy = c.hp(*lc)
    cm = crown & ~band
    out.append(part('hat_crown', cm, 'h2_hat', n_ell(hx, hy, 14, 10, 0.8), HAT_Z, np.where(weave(c, cm, None, 4.0, (6, 2), 1), 0, 1)))   # (round 2:
    # the crown a step lighter, its weave rows sparser: s0's crown sat in the straw's two darker steps and read khaki at 1x)
    out.append(part('hat_band', band, 'h2_hat2', n_ell(hx, hy + 6, 14, 5, 0.6), HAT_Z + 0.1, np.where(lit_rows(band), 1, 0), contour=0))
    # the night lines (the coordinator's ruling 1, a pale hat parted from the skin and the hair by a line 0.08+ from both): the straw's light
    # end is compressed by moonlight (steps 3-5 at 0.35-0.40) and its own outline (0.09) sits 0.06 from the hair (0.15), so the brim's
    # bottom outline is drawn in the band's dark (0.05 by moonlight: a line against the hair seen side on and from behind) and the under
    # edge one px in is lit (0.38: a line against the hair in shadow under the brim front on, 0.08, and the straw's 0.26)
    bot = bv & ~roll(bv, 0, -1)                             # the brim's bottom outline row
    bind = under_edge(bv) & ~bot                            # the lit under edge
    face = bv & ~roll(bv, 0, -4) & ~bind & ~bot             # the rim's front face: the two rows over the under edge
    tip = tips_of(bv)
    nt = weave_clusters(c, face, crown) & ~tip
    top_ = bv & ~face & ~bind & ~bot
    pat = np.where(weave(c, top_, None, 4.0, (6, 3), 2) & ~tip, 0, 1)
    bx_, by_ = c.hp(44.0 if not c.side else 51.0, 32.0)
    out.append(part('hat_brim', top_, 'h2_hat', n_ell(bx_, by_ + 6, 26, 7, 0.6), HAT_Z + 0.5, pat))
    low = face & ~roll(face, 0, -1) if c.side else np.zeros((H, W), bool)   # (the lock) side on the rim's lower row in shade, the mid step:
    # it holds the straw's median at 0.26 by moonlight, where the lit under edge parts it from the hair (without it the median sat on the
    # step boundary and every line drawn flipped it)
    out.append(part('hat_rim', face & ~nt & ~low, 'h2_hatl', n_ell(bx_, by_ + 6, 26, 7, 0.6), HAT_Z + 0.5))
    if low.any(): out.append(part('hat_rimlow', low & ~nt, 'h2_hatm', n_ell(bx_, by_ + 6, 26, 7, 0.6), HAT_Z + 0.5, np.full((H, W), -1)))
    out.append(part('hat_notch', nt, 'h2_hatm', n_ell(bx_, by_ + 6, 26, 7, 0.6), HAT_Z + 0.5, np.full((H, W), -3)))
    out.append(part('hat_line', bind, 'h2_hatl' if c.side else BIND['straw'], n_ell(bx_, by_ + 6, 26, 7, 0.6), HAT_Z + 0.51, None, contour=0))   # (the lock: its under
    # edge a DARK line, the straw's deep step held (0.18 by moonlight): with the weave thinned on the lit left the straw's median rose to 0.35
    # and the old lit edge (0.38) no longer parted it from the shaded fringe (0.08). Side on it stays LIT, as round 3 had it: there her straw's
    # median is 0.26 against the hair's 0.11, and no dark line has a window (0.19-0.18); a part named hat_line gets line_fix at the slanted ends)
    out.append(part('hat_bind_out', bot, 'h2_ink', n_ell(bx_, by_ + 6, 26, 7, 0.6), HAT_Z + 0.51))
    return out

# ---------------------------------------------------------------- batch 1: the soft hats (beanie, beret, slouch beanie, watch cap, chef's hat, fur hat)
# Each hugs the skull (head space: front on the skull x 32-63, its top y 36, the brows 49; side on x 34-65, the ear x 52-56 y 53-59) and
# keeps its front at the forehead's line side on (the hafts stand just in front of x 35: `side-clear`). Front and back share an outline
# where the hat is round; side on is W's design (E mirrors it); the light from the screen's top left in every facing.
def hspace(c):
    """each screen px in the head's space (the head's columns, mirrored for E; the rows from the head's offset): textures locked to the head"""
    return ((W - PX) - c.ox if c.mir else PX - c.ox).astype(float), (PY - c.hy).astype(float)
def light(c, x, y, rx, ry, f=0.8):
    """a dome's normals centred on head (x, y), the centre 3 px toward the screen's top left (the light), in every facing"""
    sx, sy = c.hp(x, y); return n_ell(sx - 3, sy - 3, rx, ry, f)
def band_of_edge(c, e0, e1, h, pad=2.5):
    """the band h px tall over the straight bottom edge e0-e1 (head space), a little past both ends"""
    (x0, y0), (x1, y1) = e0, e1; d = -pad if x0 < x1 else pad
    return c.poly([(x0 + d, y0 + 1.0), (x1 - d, y1 + 1.0), (x1 - d, y1 - h), (x0 + d, y0 - h)])
def radial_ribs(c, m, tip, n=26, w=0.26):
    """knit ribs running down from the tip: thin lines at even angles round it (locked to the head), so they fan over the dome"""
    hx, hy = hspace(c); th = np.arctan2(hy - tip[1], hx - tip[0]); r = np.hypot(hx - tip[0], hy - tip[1])
    return m & (((th / (2 * math.pi) * n) % 1.0) < w) & (r > 3.0)
def col_ribs(c, m, period=2, phase=0):
    hx, _ = hspace(c); return m & ((np.floor(hx).astype(int) + phase) % period == 0)

SOFT_FRONT = 36.2   # (round 1b) side on no soft hat reaches in front of this column (W's design): the axe's and pick's hafts at their
# leads (W3, E3) stand at x 33 on rows 37-40 and the rod's at 33-34, so a front at 34-35 kept 0-1 px off them (side-clear wants 2)
def soft_clip(c):
    return ~c.poly([(10.0, 8.0), (SOFT_FRONT, 8.0), (SOFT_FRONT, 66.0), (10.0, 66.0)]) if c.side else np.ones((H, W), bool)
SOFT_BOW = 0.22   # (round 1b) in the reach's two deepest frames side on (the head carried 25-28 px forward, bowed 8-10 degrees) a tall
# soft hat leans back on its foot by this much a px of height (about the bow), so its top stays in the 96 px cell (ruling 2's
# foreshortened brim, for a hat with no brim)
def bow_lean(c, pts, yfoot):
    return [(x + SOFT_BOW * max(0.0, yfoot - y), y) for x, y in pts] if bowed(c) else pts
def night_edge(m):
    """(round 1b) the lit edge along a cuff's or band's bottom, one px in from its outline: the night's line between a knit and the
    hair under it (a dark knit sits on the hair's value by moonlight), as the cowboy's binding and the straw's under edge"""
    return under_edge(m)

KNIT2 = '#e8e2d4'   # (round 2, the coordinator's ruling 3) the knits' cuffs and bands in the second colour, a cream: by moonlight its light step
# is 0.41, 0.10 over the default skin (the band rule) and 0.26 over the hair, where the one-colour dark knits sat on the hair's value
FREE_X = 33.0   # (round 2, the topknot's lesson) from behind the raised tools' heads fill head columns 36-55 (the pick widest, the axe 41-51,
# the hoe's blade 42-53): a crown feature stands at or left of this column from behind, on the wearer's LEFT (front on the screen's right,
# 96 - x), which the rod and the club raised on the wearer's right leave free front on too; the same side of the head in every facing
def free_x(c, x_behind):
    """a head column on the wearer's left: from behind as given, front on mirrored (96 - x); side on not used"""
    return x_behind if c.fac == 'N' else 96.0 - x_behind
def cuff_parts(c, cuff, ln, z=HAT_Z + 0.1, lm='h2_hat2l'):
    """a cuff or band in the second colour: its fill at the light step held, ribs a step down every third column, a dark under-edge line
    row over the near-black bottom row (ruling 3) in the cream itself (round 2: the cream's deep step there, 0.20 by moonlight, sat within
    0.08 of a pale knit's median, 0.20-0.28; the cream at 0.41 parts it from both the knit and the hair), named hat_line so line_fix
    carries the cream round the slanted ends"""
    bot = cuff & ~roll(cuff, 0, -1); line = under_edge(cuff) & ~bot; rib = col_ribs(c, cuff, 4) & ~bot & ~line & ~lit_rows(cuff, 1) & ~roll(line, 0, -1)
    fill = cuff & ~bot & ~line & ~rib
    return [part('hat_cuff', fill, 'h2_hat2l', ln, z, None, contour=0), part('hat_cuffrib', rib, 'h2_hat2b', ln, z + 0.001, None, contour=0),
            part('hat_line', line, lm, ln, z + 0.002, None, contour=0), part('hat_bind_out', bot, 'h2_ink', ln, z + 0.002)]

BERET_DROOP = 1   # front on the screen side the disc droops to (+1 the right: the wearer's left; round 2 and its lock: -1, the wearer's right)
BERET_STALK = (34.5, 2.5, 3.6)   # (the lock polish: the stalk's base column from behind, its lean out, its height) the critic: at the pick's
# N3 the flat head looked as if it rested on the beret's top. From behind the pick's head at N2/N3 spans head columns 36-55, rows 13-32, and
# round 2's upright stalk (column 38, rows 24-27) stood on the head's left end at N3 and poked 1-2 px over it at N2, propping the head on the
# disc. On the disc's high shoulder, bent out toward the wearer's left, it keeps 2 px off the head with its outline (a base at 35.5 kept 1,
# at 37 it touched); front on, mirrored, a small bent tail on the high side.
# The disc's top itself cannot move: from behind it stays at row 26, which hides the hoe's edge-on blade (rows 27-28) and leaves the axe's
# head at N3 (top rows 22-25) showing over it; the pick's head at N3 lies 1-3 rows over that same top (HATS2.md, the lock polish)
def beret(c):
    """a beret: a soft disc, full on top, flatter under, wider than the head and set off toward the wearer's right, where it droops (front
    on the screen's left, from behind the right, side on down to the back); a narrow band hugging the head under it; a short stalk"""
    if c.side:
        xf, xb = 35.0, 70.0; L2 = (xb - xf) / 2; xm = xf + L2
        cl = lambda x: 32.2 + 6.0 * ((x - xf) / (xb - xf)) ** 1.3; hb = lambda x: math.sqrt(max(0.0, 1 - ((x - xm) / L2) ** 2))
        xs = np.linspace(xf, xb, 41)
        lower = [(x, cl(x) + 0.6 + 2.6 * hb(x)) for x in xs]
        disc = c.poly([(x, cl(x) - 0.4 - 4.8 * hb(x)) for x in xs] + lower[::-1])
        sx = 51.0; sy = cl(sx) - 0.4 - 4.8 * hb(sx) + 1.4   # (the lock polish: round 2's stalk stood at rows 24.6-28 over a top at 29.2, a
        # floating dot side on) its base set into the disc's top, leaning back a touch
        hx0, hx1 = 36.0, 64.0; stalk = c.poly([(sx - 1.3, sy), (sx - 0.8, sy - 3.0), (sx + 0.6, sy - BERET_STALK[2]), (sx + 1.6, sy - BERET_STALK[2] + 1.0), (sx + 1.3, sy)]); lc = (50.0, 31.0)
    else:
        sg = BERET_DROOP if c.fac == 'S' else -BERET_DROOP   # the drooping side on the screen (the lock polish, the coordinator's ruling: to the
        # wearer's LEFT, the way berets are worn: front on the screen's right, from behind the left, so from behind the top rises to the right
        # under the pick's head at N3, which rises the same way; round 2 drooped to the wearer's right)
        t = np.linspace(0, 2 * math.pi, 61); rx = 18.2; cx = 48 + sg * 2.2
        def pt(a):
            x = cx + rx * math.cos(a); ry = 7.9 if math.sin(a) < 0 else 3.8   # (round 2: fuller, its top over the hoe's blade from behind)
            return (x, 33.8 + ry * math.sin(a) + 0.13 * sg * (x - cx))
        disc = c.poly([pt(a) for a in t]); lower = [pt(a) for a in np.linspace(0.05, math.pi - 0.05, 31)][::-1]
        sx = free_x(c, BERET_STALK[0])   # (round 2) the stalk on the wearer's left, on the disc's high side (off the hoe's blade, 42-53 from behind)
        sy = 33.8 - 7.9 * math.sqrt(max(0.0, 1 - ((sx - cx) / rx) ** 2)) + 0.13 * sg * (sx - cx) + 1.4
        o = -1.0 if c.fac == 'N' else 1.0; ln_, h_ = BERET_STALK[1], BERET_STALK[2]   # (the lock polish) bent OUT toward the wearer's left
        hx0, hx1 = 35.0, 61.0; lc = (cx - 2.0, 31.0)
        stalk = c.poly([(sx - 1.3, sy), (sx - 1.0 + o * ln_ * 0.7, sy - h_ * 0.7), (sx + o * ln_, sy - h_), (sx + 1.0 + o * ln_ * 0.9, sy - h_ + 1.0), (sx + 1.3, sy)])
    low = [(x, y) for x, y in lower if hx0 <= x <= hx1]
    band = c.poly([(x, y - 1.6) for x, y in low] + [(x, y + 2.4) for x, y in low[::-1]]) & ~disc   # (closed up under the disc: no scalp between)
    disc &= soft_clip(c); band &= soft_clip(c)
    under = disc & ~roll(disc, 0, -2) & ~lit_rows(disc, 3)   # the overhang's lower edge, in shade
    dbot = disc & ~roll(disc, 0, -1) & ~lit_rows(disc, 3); dline = under_edge(disc) & ~dbot & ~lit_rows(disc, 3)   # (round 2, night-pale) its
    # bottom row near-black and the row over it the felt's deep step held: the pale beret's shaded underside sat on the hair's value
    pat = np.zeros((H, W), int); pat[under] = -1; pat[lit_rows(disc, 2) & ~under] = 1
    return [part('hat_crown', (disc | stalk) & ~dbot & ~dline, 'h2_hat', light(c, lc[0], lc[1], 20, 8, 0.6), HAT_Z + 0.2, pat),
            part('hat_line', dline, 'h2_hatd', light(c, lc[0], lc[1], 20, 8, 0.6), HAT_Z + 0.21, None, contour=0),
            part('hat_bind_out', dbot, 'h2_ink', light(c, lc[0], lc[1], 20, 8, 0.6), HAT_Z + 0.21),
            ] + cuff_parts(c, band, light(c, 48.0, 39.0, 14, 4, 0.5), HAT_Z)

TOQUE_DIP = 2.0   # px the puff's top dips between its lobes (round 2: 2.4), and the outer lobes 1.4 px higher (round 2: 17.8 and 17.6 front
# on). The lock polish: with the pick in front at N3 too (one depth across the wind-up), its head lies over the puff and its tip reached the
# dip between the third and fourth lobes from behind (row 20, 1 px under the outline: resting on the top); now 2+ rows of puff lie over it
# (`wholly_front`), and the four lobes still read at 1x (a dip of 1.0 flattened them)
TOQUE_LOBES = {'side': [(39.4, 16.2), (47.0, 15.6), (55.0, 15.4), (62.6, 16.0)], 'front': [(35.6, 16.4), (43.2, 15.6), (51.6, 15.4), (59.6, 16.2)]}
TOQUE_R2 = {'side': [(39.4, 17.6), (47.0, 15.6), (55.0, 15.4), (62.6, 17.4)], 'front': [(35.6, 17.8), (43.2, 15.6), (51.6, 15.4), (59.6, 17.6)]}   # (round 2's: the can-fail)
def toque_r2(c): return toque(c, TOQUE_R2)
def toque(c, lobes=None):
    """a chef's hat: a tall pleated puff, wider than its band, its top in four lobes, pleats running down from the dips between them; a
    plain band over the forehead, lit along its top; its lower edge a near-black line with the band's deep step over it (a pale hat)"""
    if c.side:
        band_pts = [(36.2, 45.0), (36.4, 36.2), (66.6, 36.2), (66.8, 45.0)]   # (round 1b: centred on the puff side on, turned)
        lob = (lobes or TOQUE_LOBES)['side']; x0, x1 = 36.4, 68.4
    else:
        band_pts = [(32.6, 45.0), (33.0, 36.2), (63.0, 36.2), (63.4, 45.0)]
        lob = (lobes or TOQUE_LOBES)['front']; x0, x1 = 29.8, 66.2
    top = [(x0 + 1.4, 37.4), (x0, 32.4), (x0 - 0.2, 26.6), (x0 + 1.0, 21.8)]
    for k, (lx, ly) in enumerate(lob):
        top += [(lx - 3.4, ly + TOQUE_DIP), (lx - 1.8, ly + 0.4), (lx, ly), (lx + 1.8, ly + 0.4), (lx + 3.4, ly + TOQUE_DIP)]
    top += [(x1 - 1.0, 21.8), (x1 + 0.2, 26.6), (x1, 32.4), (x1 - 1.4, 37.4)]
    puff = c.poly(bow_lean(c, top, 37.4)) & soft_clip(c); band = c.poly(band_pts) & soft_clip(c); puff &= ~band
    pat = np.zeros((H, W), int)
    for a, b2 in zip(lob[:-1], lob[1:]):
        xm = (a[0] + b2[0]) / 2; pat[c.poly([(xm - 0.5, (a[1] + b2[1]) / 2 + 2.6), (xm + 0.6, (a[1] + b2[1]) / 2 + 2.6), (xm + 1.2, 36.0), (xm + 0.1, 36.0)]) & puff] = -1
    pat[lit_rows(puff, 1)] = np.where(pat[lit_rows(puff, 1)] == 0, 1, pat[lit_rows(puff, 1)])
    bot = band & ~roll(band, 0, -1); line = band & roll(bot, 0, -1) & ~bot
    whole = puff | band; ring = whole & ~ndi.binary_erosion(whole, iterations=1); ring1 = whole & ~ring & ndi.binary_dilation(ring, iterations=1)
    bc = np.nonzero(band.any(0))[0]
    low = ring1 & ~bot & (PY >= c.hp(48.0, 34.0)[1])   # (round 2, the chef's whites at night: wherever its lower silhouette meets the hair)
    if len(bc): low &= (PX > bc.min()) & (PX < bc.max()) & roll(band, 0, -1)   # (the lock polish, the critic: the lit line round the puff's overhanging lower
    # corners and down the band made a box whose corners stuck out past the band, a framed label: the puff's lit lower edge only on its row
    # straight over the band)
    inner = band & ~bot & ~ndi.binary_erosion(band, iterations=1) & ~lit_rows(band, 1)
    line = line | (band & ~bot & ndi.binary_dilation(inner, iterations=1) & ~ndi.binary_erosion(band, iterations=2) & ~lit_rows(band, 1)) | low   # the ends
    puff &= ~low
    bp = np.zeros((H, W), int); bp[lit_rows(band, 1)] = 1
    return [part('hat_crown', puff, 'h2_hat', light(c, 46.0, 26.0, 18, 14, 0.75), HAT_Z, pat),
            part('hat_band', band & ~bot & ~line, 'h2_hat', light(c, 46.0, 40.0, 18, 6, 0.6), HAT_Z + 0.1, bp),
            part('hat_line', line, 'h2_hatl', light(c, 46.0, 40.0, 18, 6, 0.6), HAT_Z + 0.11, None, contour=0),
            part('hat_bind_out', bot, 'h2_ink', light(c, 46.0, 40.0, 18, 6, 0.6), HAT_Z + 0.11)]

# ---- batch 1 round 3: the knits' cuffs drawn as a FOLD of the hat (the critic's first fix on all four knits; LESSONS P1g shoes r3: a cuff is
# a fold, proud of the shaft, with a dark line under it; HATS2.md "How a hat is drawn"). Round 2's cuffs were dead-straight flat strips held at
# the cream's light step, the brightest value on the head: they read as a separate sweatband
CUFF_SAG = 1.6   # px a cuff's edges sag at the middle front and back (a ring round the head seen a little from above); side on straight
def sag_y(x, e0, e1, sag):
    (x0, y0), (x1, y1) = e0, e1; u = min(1.0, max(0.0, (x - x0) / (x1 - x0)))
    return y0 + (y1 - y0) * u + sag * (1.0 - (2.0 * u - 1.0) ** 2)
def sag_poly(c, pts, sag=CUFF_SAG, n=14):
    """the hat's outline pts (its foot's left end, up over the top, to its foot's right end) closed by a foot sagging `sag` px at the middle"""
    if c.side or not sag: return c.poly(pts)
    e0, e1 = pts[0], pts[-1]
    return c.poly(pts + [(x, sag_y(x, e0, e1, sag)) for x in (e1[0] + (e0[0] - e1[0]) * k / n for k in range(1, n))])
def sag_band(c, e0, e1, h, sag=CUFF_SAG, n=14, pad=2.5):
    """the cuff's zone: h px tall over the sagging foot e0-e1 (head space), a little past both ends; its top edge sags with it"""
    s_ = 0.0 if c.side else sag; x0, x1 = e0[0], e1[0]
    xs = [x0 - pad + (x1 - x0 + 2 * pad) * k / n for k in range(n + 1)]
    return c.poly([(x, sag_y(x, e0, e1, s_) + 1.0) for x in xs] + [(x, sag_y(x, e0, e1, s_) - h) for x in xs[::-1]])
def proud(m, zone):
    """a cuff standing 1 px proud of the knit at its sides (the fold's thickness): the zone within the hat and a px round it"""
    return (m | (zone & ndi.binary_dilation(m, iterations=1))) & zone

FOLD_WANDER = ((0, 1, 2, 2, 1, 0, -1, -1), (0, -1, -1, 1, 2, 1, 0, 1))   # (the knits' lock polish, the coordinator: the watch cap's cuff shifted
# shade in three blocks with hard vertical edges and read as panels; METHOD step 5, borders wander) per row of the head, the columns the lit
# third's border and the shaded third's border step out (+) or in, each its own run, so the two borders interlock and never run parallel
def fold_parts(c, cuff, ln, z=HAT_Z + 0.1, lm='h2_hat2l', rib_period=4, wander=True):
    """(round 3) a cuff as a fold of the hat: its fill at the second colour's BASE step (round 2 held its light step, the brightest value on
    the head; as the cowboy's binding was dropped), the screen's left third at the light step and the right third at the mid step (the
    light's top left: lit on the left, darker on the right, in every facing), the fold's crest lit under its top outline on the lit two
    thirds, ribs a step down every rib_period columns (none in the shade), then the under-edge line and the near-black bottom row (the night).
    wander: the two borders between the thirds step in and out row by row (FOLD_WANDER, in the head's rows: locked to the head)"""
    bot = cuff & ~roll(cuff, 0, -1); line = under_edge(cuff) & ~bot; body = cuff & ~bot & ~line
    cols = np.nonzero(body.any(0))[0]
    out = []
    if len(cols):
        a, b_ = cols.min(), cols.max(); w = b_ - a + 1.0
        if wander:
            r8 = np.floor(PY - c.hy).astype(int) % len(FOLD_WANDER[0])
            wl = np.array(FOLD_WANDER[0])[r8]; ws = np.array(FOLD_WANDER[1])[r8]
        else: wl = ws = 0
        litz = PX < a + w * 0.34 + wl; shz = PX > b_ - w * 0.30 + ws
        crest = lit_rows(cuff, 1) & body & ~shz
        rib = col_ribs(c, body, rib_period) & ~crest & ~shz & ~roll(line, 0, -1) & ~lit_rows(cuff, 2)
        lit = (body & litz & ~rib) | crest; shade = body & shz & ~crest; base = body & ~lit & ~shade & ~rib
        for nm, m, mat in (('hat_cuff', base, 'h2_hat2b'), ('hat_cufflit', lit, 'h2_hat2l'), ('hat_cuffsh', shade, 'h2_hat2m'),
                           ('hat_cuffrib', rib & litz, 'h2_hat2b'), ('hat_cuffrib2', rib & ~litz, 'h2_hat2m')):
            if m.any(): out.append(part(nm, m, mat, ln, z, None, contour=0))
    return out + [part('hat_line', line, lm, ln, z + 0.002, None, contour=0), part('hat_bind_out', bot, 'h2_ink', ln, z + 0.002)]

# KNIT2 picks (round 3): each cuff's second colour tinted toward its knit (round 2: one cream for all)
KNIT2_OF = {'beanie': '#9a5a58', 'watchcap': '#5a7088', 'slouch': '#5e4a82', 'furhat': '#7a6e60'}   # (the lock polish: the slouch's
# fold from round 3's pale lavender #7a6890 to a mid purple nearer its knit, its line the highlight step: 0.256 by moonlight, 0.11 over the hair;
# the fur hat's roll from #8a7258 to a taupe under its round 4 grey)
CUFF_LINE = {'beanie': 'h2_hat2l', 'watchcap': 'h2_hat2g', 'slouch': 'h2_hat2g', 'furhat': 'h2_hat2l'}   # the under-edge line (the night's lit edge over the hair): the
# watch cap's deep cuff pulls the hat's median by moonlight to its own value (0.20), so its line is the highlight step (0.30; the light step's
# 0.25 sat within 0.08 of it at the axe's wind-up S)

BEANIE_F = [(30.6, 46.8), (30.2, 42.6), (31.2, 38.8), (33.6, 35.4), (37.4, 32.8), (42.4, 31.2), (48.0, 30.6), (53.6, 31.2), (58.6, 32.8),
            (62.4, 35.4), (64.8, 38.8), (65.8, 42.6), (65.4, 46.8)]
BEANIE_S = [(34.6, 45.6), (34.2, 41.0), (35.6, 37.0), (38.6, 33.6), (43.0, 31.4), (48.6, 30.4), (54.2, 31.0), (59.6, 33.2), (63.8, 36.8),
            (66.6, 41.6), (67.6, 46.6), (67.4, 52.6)]
BEANIE_TALL = 5.8   # (round 3, the critic: the beanie and the watch cap looked the same at 1x; today's read is a TALL ribbed dome) px the dome
# stands over round 1's (round 2 had it 2 px lower for the hoe's lid). From behind its top now covers the hoe's edge-on blade at the wind-up
# (rows 27-28) and the axe's lift, as the fur hat's and the beret's do; the knot is dropped (a 1-2 px knot read as a stray bump)
BEANIE_CUFF = 5.6
BEANIE_TIP = (34.6, 2.6, 3.4, 1.6)   # (the lock polish, the coordinator: today's knit tip back, if cheap) its base column from behind (the
# wearer's left, off the overhead tools' columns 36-55: FREE_X), its half-width at the base, its height over the dome's outline, its lean
# OUT; front on mirrored; side on it shows facing W (the wearer's left is the near side) on the top a touch behind the middle, and facing E
# the dome hides it (the far shoulder, lower than the top)
def beanie_tip(c, pts):
    if c.side:
        if c.mir: return np.zeros((H, W), bool)
        x0 = 51.0; lean = 0.8
    else:
        x0 = free_x(c, BEANIE_TIP[0]); lean = BEANIE_TIP[3] * (-1.0 if c.fac == 'N' else 1.0)
    top = sorted(pts[2:-1], key=lambda p: p[0]); y0 = float(np.interp(x0, [p[0] for p in top], [p[1] for p in top]))
    hw, h = BEANIE_TIP[1], BEANIE_TIP[2] * (0.8 if c.side else 1.0)
    return c.poly([(x0 - hw, y0 + 1.8), (x0 - hw * 0.5 + lean * 0.5, y0 - h * 0.6), (x0 + lean, y0 - h), (x0 + hw * 0.5 + lean * 0.8, y0 - h * 0.55),
                   (x0 + hw, y0 + 1.8)])
def beanie(c):
    """a tall ribbed knit dome over a folded cuff (round 3): the ribs run up the dome toward its crown; a small knit tip on the wearer's left"""
    pts = raised(BEANIE_S if c.side else BEANIE_F, BEANIE_TALL)
    m = sag_poly(c, pts) & soft_clip(c); cuff = proud(m, sag_band(c, pts[0], pts[-1], BEANIE_CUFF)) & soft_clip(c)
    m = m | (beanie_tip(c, pts) & soft_clip(c) & ~cuff)
    dome = m & ~cuff
    top = min(y for _, y in pts); tip = (50.0 if c.side else 48.0, top - 8.0)
    pat = np.zeros((H, W), int); pat[radial_ribs(c, dome, tip, n=34, w=0.28) & ~lit_rows(dome, 2)] = -1
    return [part('hat_crown', dome, 'h2_hat', light(c, 48.0 if not c.side else 50.0, 36.0, 16, 15), HAT_Z, pat)] + \
        fold_parts(c, cuff, light(c, 48.0, 43.0, 18, 8, 0.6), lm=CUFF_LINE['beanie'])

WATCH_F = [(30.8, 45.0), (30.6, 41.0), (31.6, 37.8), (34.2, 35.4), (38.6, 33.8), (43.4, 33.0), (48.0, 32.8), (52.6, 33.0), (57.4, 33.8),
           (61.8, 35.4), (64.4, 37.8), (65.4, 41.0), (65.2, 45.0)]
WATCH_S = [(34.6, 44.8), (34.2, 40.8), (35.8, 37.2), (39.0, 34.6), (43.6, 33.0), (48.8, 32.4), (54.2, 32.8), (59.4, 34.4), (63.4, 37.0),
           (66.0, 40.6), (67.0, 44.6), (66.8, 49.0)]
WATCH_CUFF = 8.0   # (round 3: 7.2) the watch cap's deep fold, under a short dome, sitting high (the ears show)
def watchcap(c):
    """a short knit dome over a THICK folded cuff standing proud, sitting high (today's watch cap)"""
    pts = WATCH_S if c.side else WATCH_F
    m = sag_poly(c, pts) & soft_clip(c); cuff = proud(m, sag_band(c, pts[0], pts[-1], WATCH_CUFF)) & soft_clip(c)
    dome = m & ~cuff
    pat = np.zeros((H, W), int); pat[col_ribs(c, dome, 4, 1)] = -1
    return [part('hat_crown', dome, 'h2_hat', light(c, 48.0, 38.0, 16, 10), HAT_Z, pat)] + \
        fold_parts(c, cuff, light(c, 48.0, 41.0, 18, 8, 0.6), lm=CUFF_LINE['watchcap'])

# ---- the slouch beanie (round 3, the critic's BLOCKING point, STANDARD 7 and 11.7): front on and from behind round 2's slack rose into a stiff
# peak (a quiff), side on it hung behind. Now one shape in every facing: a moderate dome over the skull and the slack hanging BEHIND the head
# and to the wearer's LEFT, slumping with gravity, never rising over the dome: front on it bulges out past the head's side on the screen's
# right, behind the head (the head and the ear in front of it); from behind it hangs down over the back of the head on the screen's left,
# over the band there; side on it hangs behind the head to the nape
SLOUCH_DOME_F = [(30.6, 46.4), (30.2, 42.0), (31.4, 38.0), (34.0, 34.8), (38.4, 32.6), (43.6, 31.4), (48.4, 31.2), (53.2, 31.6), (57.6, 32.6),
                 (61.4, 34.6), (64.0, 37.8), (65.4, 41.8), (65.4, 46.4)]   # (from behind its top at row 31: 2+ px over the hoe's blade)
SLOUCH_BAG_F = [(58.6, 33.2), (62.2, 34.4), (65.4, 35.8), (68.0, 38.0), (69.8, 41.2), (70.4, 44.8), (69.6, 48.2), (67.6, 50.6), (65.2, 50.8),
                (63.4, 48.6), (62.6, 44.0), (61.4, 39.0)]   # front on: the slack behind the head on the screen's right (the wearer's left)
SLOUCH_BAG_N = [(36.6, 33.4), (33.0, 34.8), (29.8, 37.2), (27.4, 40.6), (26.2, 44.6), (26.6, 48.6), (28.6, 51.8), (31.6, 53.6), (35.0, 53.8),
                (38.0, 52.0), (39.6, 48.6), (39.8, 44.0), (39.4, 39.0), (38.4, 35.4)]   # from behind: down the back of the head on the screen's left
SLOUCH_S = [(34.6, 45.6), (34.2, 41.0), (35.6, 36.8), (38.8, 33.4), (43.4, 31.4), (49.2, 30.8), (55.6, 31.2), (61.0, 32.6), (65.8, 35.2),
            (69.8, 38.6), (72.4, 42.6), (73.2, 47.2), (72.2, 51.4), (69.8, 54.2), (66.8, 54.6), (66.6, 51.4), (67.0, 47.6)]   # side on: behind the head
SLOUCH_S_FAR = [(34.6, 45.6), (34.2, 41.0), (35.6, 36.8), (38.8, 33.4), (43.4, 31.4), (49.2, 30.8), (55.6, 31.2), (61.0, 32.6), (65.4, 35.0),
                (68.4, 38.0), (69.8, 41.8), (70.0, 45.4), (68.8, 48.6), (67.0, 49.8), (66.4, 48.4), (66.8, 46.4)]   # (the lock polish, the
# coordinator, STANDARD 7) facing E the wearer's left, where the slack hangs, is the FAR side: only the part of it that hangs behind the head
# shows past the skull, smaller than facing W (3.2 px less behind, 4.8 px shorter)
SLOUCH_FOLDS = {'S': [[(60.4, 35.2), (64.6, 38.6), (67.4, 43.6), (67.6, 47.8)], [(63.0, 34.8), (66.6, 37.6), (68.8, 41.4)]],
                'N': [[(36.2, 36.0), (32.0, 39.6), (29.6, 44.4), (30.2, 49.4)], [(33.8, 35.4), (29.8, 38.4), (27.8, 42.2)]],
                'W': [[(59.0, 33.6), (64.4, 37.8), (68.4, 43.6), (69.8, 49.4)], [(62.6, 33.4), (67.6, 36.6), (71.0, 41.6)]],
                'E': [[(59.0, 33.6), (63.6, 37.2), (66.8, 42.2), (67.6, 46.4)], [(62.4, 33.4), (66.4, 36.4), (68.6, 40.4)]]}
SLOUCH_BAND = 6.2   # (the lock polish, the coordinator: round 3's band, 4.6 px of pale lavender on the near-black knit, read as a headband) the
# fold thickened to the beanie's and tinted toward the knit (KNIT2_OF['slouch'])
SLACK_ZONE = {'W': 64.6, 'E': 64.6}   # side on, the slack: the hat behind this column (head space, W's design), past the band's end
def slack_edge(whole, slack, sx):
    """the slack's edge where it lies on the hair: the px one in from the hat's outline on the slack's lower half, wherever the outline lies
    under it, outward of it (sx: the screen side the slack hangs to) or diagonally under it (round 3's under edge alone missed the slack's
    steep outer side from behind)"""
    if not slack.any(): return slack
    ring = whole & ~ndi.binary_erosion(whole, iterations=1); in1 = whole & ~ring & ndi.binary_dilation(ring, iterations=1)
    nb = roll(ring, 0, -1) | roll(ring, -sx, 0) | roll(ring, -sx, -1) | roll(ring, sx, -1)
    ys = np.nonzero(slack.any(1))[0]
    return in1 & slack & nb & (PY >= (ys.min() + ys.max()) / 2.0)
def slouch(c):
    """a slouch beanie: a moderate knit dome, its slack hanging behind the head and to the wearer's left (round 3), two soft folds where
    it slumps (one dark crease, its ridge lit over it), a ribbed band as a fold; the slack's under edge a dark line where it lies on the
    hair (the lock polish: the pale slack lay straight on the hair by moonlight, nothing between), as the cowboy's binding has one"""
    fac = ('E' if c.mir else 'W') if c.side else c.fac
    if c.side:   # side on one outline, the slack behind the head; the band runs from the brow to the back of the skull
        pts = SLOUCH_S_FAR if fac == 'E' else SLOUCH_S
        dome = c.poly(pts) & soft_clip(c); bag = None; e0, e1 = pts[0], (66.8, 47.0)
        band = proud(dome, sag_band(c, e0, e1, SLOUCH_BAND)) & soft_clip(c) & ~c.poly([(66.4, 30.0), (80.0, 30.0), (80.0, 60.0), (66.4, 60.0)])
        slack = dome & c.poly([(SLACK_ZONE[fac], 30.0), (80.0, 30.0), (80.0, 60.0), (SLACK_ZONE[fac], 60.0)])
    else:
        dome = sag_poly(c, SLOUCH_DOME_F) & soft_clip(c); bag = c.poly(SLOUCH_BAG_F if fac == 'S' else SLOUCH_BAG_N)
        band = proud(dome, sag_band(c, SLOUCH_DOME_F[0], SLOUCH_DOME_F[-1], SLOUCH_BAND)) & soft_clip(c)
        slack = None
    body = dome & ~band
    tip = (50.0, 22.0) if c.side else (48.0, 22.0)
    out = []
    pat = np.zeros((H, W), int)
    fl = SLOUCH_FOLDS[fac]
    for f in fl[:1]: pat[c.poly(f + [(x + 0.4, y + 1.3) for x, y in f[::-1]])] = -1   # the crease
    for f in fl[1:]: pat[c.poly(f + [(x + 0.4, y + 1.1) for x, y in f[::-1]]) & (pat == 0)] = 1   # its ridge, lit
    rib = radial_ribs(c, np.ones((H, W), bool), tip, n=30, w=0.3)
    if bag is not None:
        bag &= soft_clip(c) & ~body
        bp = pat.copy(); bp[rib & (bp == 0)] = -1
        if fac == 'S':   # front on behind the head: drawn under the head and the ear (they cover it where they lie over it)
            bm = bag & ~band; sl = slack_edge(bm, bm, 1); bn = light(c, 64.0, 38.0, 10, 10)
            out.append(part('hat_bag', bm & ~sl, 'h2_hat', bn, 48.5, np.where(bag, bp, 0)))
            out.append(part('hat_sline', sl, 'h2_hatd', bn, 48.51, None, contour=0))
    pat[rib & (pat == 0) & body] = -1
    nrm = light(c, 50.0 if c.side else 48.0, 37.0, 18, 12)
    if bag is not None and fac == 'N':   # from behind the slack hangs over the back of the head and over the band there, ONE piece with
        # the dome (as a separate part its outline cut it off as a lump), its own roundness where it hangs
        nrm = np.where(bag[None], light(c, 34.0, 42.0, 10, 13), nrm); body = body | bag; pat = np.where(bag, bp, pat); slack = bag
    if slack is not None:   # the slack's under edge where it lies on the hair: the felt's deep step held, one px in from the outline
        whole = body | band; sl = slack_edge(whole, slack & ~band, -1 if (fac == 'N' or fac == 'E') else 1)
        body = body & ~sl; out.append(part('hat_sline', sl, 'h2_hatd', nrm, HAT_Z + 0.05, None, contour=0))
    out.insert(0, part('hat_crown', body, 'h2_hat', nrm, HAT_Z, np.where(body, pat, 0)))
    return out + fold_parts(c, band & ~(bag if (bag is not None and fac == 'N') else np.zeros((H, W), bool)), light(c, 48.0, 43.0, 18, 6, 0.6), lm=CUFF_LINE['slouch'])

# ---- the fur hat (round 3, the critic's BLOCKING point, the cold-read rule: straight sides and horizontal streaks read as a drum or wood).
# Drawn as FUR: a few big round clumps (the afro's lesson, LESSONS P1f b2 r2: each lit on its top left with a darker crease under it, over a
# mass a step darker), two rows over the crown so the outline is lumpy on the top and the sides, and a turned-up roll of smaller clumps at the
# foot in the second colour, as a fold (sagging, proud, lit on the left, its scalloped edge over the night line). The texture is on the
# borders (each clump's rim and crease, METHOD step 4); no rows, no separate top ellipse (round 3a's rimmed top read as a pot's opening)
FUR_CLUMPS = {'front': [(35.2, 28.4, 5.4), (42.8, 28.6, 4.8), (50.6, 28.2, 5.0), (58.4, 28.8, 5.4),        # the upper clumps (x, y, radius)
                        (31.4, 36.2, 4.2), (38.6, 34.2, 5.4), (46.8, 35.2, 4.6), (54.6, 34.0, 5.4), (62.4, 36.0, 4.6)],   # the lower, staggered
# (from behind the clumps over head columns 41-51 top out at row 23.4-23.8: the axe's head at N3, top rows 22-25, shows over them; a
# clump to 22.4 there swallowed it, "one side only")
             'side': [(39.8, 29.6, 4.6), (47.2, 27.8, 5.6), (55.4, 28.8, 4.8), (63.0, 29.0, 5.2),   # (each its own size and height: an
                      (38.6, 36.2, 4.2), (44.0, 34.2, 5.4), (51.8, 35.2, 4.6), (59.6, 34.2, 5.4), (66.0, 36.4, 4.2)]}   # even lattice read as rows)
FUR_MASS = {'front': (30.6, 65.4), 'side': (36.4, 68.2)}   # the mass under the clumps (its sides at the foot)
FUR_FOOT = 46.4
FUR_ROLL = 6.4    # the roll's height at its ends; it sags CUFF_SAG at the middle
FUR_ROLL_N = 6    # its clumps across
FUR_ROLL_V = ((0.9, 0.0, 0.2), (1.15, 0.7, -0.3), (0.82, -0.5, 0.4), (1.1, 0.4, -0.2), (0.88, -0.6, 0.3), (1.05, 0.0, -0.1))   # (the lock polish:
# even scallops read as a saw edge) each roll clump's width share, its shift along the foot, its extra height
FUR_TUFT = (1.7, 0.8, 0.7)   # (round 4, the critic: the lumps on the outline read as lumps) each clump a TUFT: its tip this many radii from
# its centre, pointing down and out (out: away from the crown's middle, at least this share of the way; down this much)
FUR_LIT, FUR_DARK = 0.62, 0.95   # (round 4, the critic's first fix: light the crown as ONE mass, STANDARD 5) a clump's place on the screen (0 the
# mass's top left, about 1.6 its bottom right): under FUR_LIT its lit crescent and deep creases; over FUR_DARK a step darker, its creases softened
# to its own shade; between, the base with no highlight
def tuft(c, x, y, r, xm, hw):
    """a fur tuft: a clump rounded on its top and back, drawn out to a tip pointing down and away from the crown's middle"""
    ox = (x - xm) / hw; sx = 1.0 if ox >= 0 else -1.0
    dx = sx * max(FUR_TUFT[1], min(1.0, abs(ox))); dy = FUR_TUFT[2]; n_ = math.hypot(dx, dy); dx /= n_; dy /= n_; th = math.atan2(dy, dx)
    pts = [(x + r * math.cos(a), y + r * 0.92 * math.sin(a)) for a in np.linspace(th + 0.95, th + 2 * math.pi - 0.95, 23)]
    return c.poly(pts + [(x + r * FUR_TUFT[0] * dx, y + r * FUR_TUFT[0] * 0.92 * dy)])
FUR_WALL = 2.6   # (the lock polish) px a clipped side is cut further in, for its teeth
FUR_ROD = 26.5   # front on no fur px left of this head column (from behind right of 96 - it): the rod at its power and cast stands at 19-23
FUR_TEETH = ((3, 5, 4, 6, 3, 5, 4, 6), (2, 1, 3, 2, 3, 1, 2, 3), (0, 2))   # (the lock polish, the critic: round 4's teeth, one every 4 px and
# 2 long, read as a saw edge) the gaps along the outline (3-6 px), each tooth's length (1-3 px), and each side's phase (the two sides differ)
def fur_teeth(m, xmid, y0, y1, gaps=FUR_TEETH[0], lens=FUR_TEETH[1], phase=FUR_TEETH[2]):
    """short teeth on a mass's two sides (screen rows y0-y1), each starting where the px up and inward of it is the mass and running down and
    outward, spaced and sized unevenly: fur lying down, texture on the border (METHOD step 4)"""
    out = np.zeros_like(m)
    for k_, sd in enumerate((-1, 1)):
        half = (PX < xmid) if sd < 0 else (PX >= xmid)
        cand = ~m & roll(m, sd, 1) & half & (PY >= y0) & (PY <= y1)
        if not cand.any(): continue
        d = PX - sd * PY; ds = d[cand]; p_ = int(ds.min()) + phase[k_]; j = k_ * 3
        while p_ <= int(ds.max()):
            t = cand & (d == p_)
            for _ in range(lens[j % len(lens)] - 1): t = t | (roll(t, sd, 1) & ~m & (PY <= y1 + 1))
            out |= t | (roll(t, 0, 1) & ~m & roll(m, sd, 1) & (d == p_ - sd))
            p_ += gaps[j % len(gaps)]; j += 1
    return out
FUR_TOP = {1: ((6.5, 2.0), (5.5, 2.6), (7.0, 2.2), (5.0, 2.4)), -1: ((6.0, 2.2), (7.0, 2.6), (5.0, 2.0), (6.5, 2.4))}   # (the lock polish, the
# critic's first fix: the top edge's rounded humps) from the top centre outward on each side, each tuft's width and the drop under its tip
def fur_top(m, xmid, ymax, tops=FUR_TOP):
    """the crown's top edge redrawn as tufts lying back and down from the top centre: each tuft's root `drop` + 1 px under the old edge (under
    the tip of the tuft before it), its hump near the old edge a third of the way out, then lying down to its tip at the outer end, which stands
    over the next tuft's root. Only where the old edge is over screen row ymax (the top, not the sides)"""
    out = m.copy(); has = m.any(0); top = np.where(has, np.argmax(m, axis=0), H)
    for sd, tl in tops.items():
        a = float(xmid); k = 0
        while 0 <= a < W and k < 12:
            w_, dr = tl[k % len(tl)]; b = a + sd * w_
            for xx in range(int(round(a)), int(round(b)) + sd, sd):
                if not (0 <= xx < W) or top[xx] >= ymax: continue
                u = (xx - a) / (b - a)   # the root low (under the tuft before's tip), the hump near the old edge, then down to the tip
                dep = (dr + 1.0) * (1.0 - u / 0.3) + 0.3 * (u / 0.3) if u < 0.3 else 0.3 + 0.9 * (u - 0.3) / 0.7
                out[:int(round(top[xx] + dep)), xx] = False
            a = b + sd; k += 1
    return out
def furhat(c):
    """a fur hat (round 4): big fur tufts in two rows over a mass, lit as ONE mass from the top left (the top-left tufts and the outline lit,
    the right and lower tufts a step darker, their creases soft), a roll of smaller clumps at its foot in the second colour"""
    k = 'side' if c.side else 'front'; x0, x1 = FUR_MASS[k]; xm = (x0 + x1) / 2
    cl = FUR_CLUMPS[k]
    if bowed(c): cl = [(x + SOFT_BOW * max(0.0, FUR_FOOT - y), y, r) for x, y, r in cl]
    discs = [tuft(c, x, y, r, xm, (x1 - x0) / 2) for x, y, r in cl]
    mass = sag_poly(c, bow_lean(c, [(x0, FUR_FOOT), (x0 - 0.2, 38.0), (x0 + 2.2, 32.6), (xm, 30.0), (x1 - 2.2, 32.6), (x1 + 0.2, 38.0), (x1, FUR_FOOT)], FUR_FOOT))
    m = mass.copy()
    for d in discs: m |= d
    # (round 4) the tufts keep 4 px off the rod raised on the wearer's right (front on head columns 19-23, from behind 73-76); side on behind
    # column 36.2 (soft_clip). (The lock polish, the critic: a clipped side read as a wall, side on worst facing E, its shaded front) each
    # clipped side is first cut FUR_WALL px further in and given its teeth, which reach out to the clip
    if c.side: lim = lambda d_: c.poly([(SOFT_FRONT + d_, 8.0), (96.0, 8.0), (96.0, 96.0), (SOFT_FRONT + d_, 96.0)])
    elif c.fac == 'S': lim = lambda d_: c.poly([(FUR_ROD + d_, 0.0), (96.0, 0.0), (96.0, 96.0), (FUR_ROD + d_, 96.0)])
    else: lim = lambda d_: c.poly([(0.0, 0.0), (96.0 - FUR_ROD - d_, 0.0), (96.0 - FUR_ROD - d_, 96.0), (0.0, 96.0)])
    m &= lim(FUR_WALL)
    m = fur_top(m, c.hp(xm, 38.0)[0], c.hp(xm, 30.4)[1])
    m |= fur_teeth(m, c.hp(xm, 38.0)[0], c.hp(xm, 31.0)[1], c.hp(xm, FUR_FOOT - FUR_ROLL - 0.5)[1])
    m &= lim(0.0)
    # the roll: clumps along the sagging foot, proud of the mass by a px, scalloped below and above
    s_ = 0.0 if c.side else CUFF_SAG; rr = (x1 - x0) / (FUR_ROLL_N - 1) * 0.62
    roll_ = np.zeros((H, W), bool); rolls = []
    for j in range(FUR_ROLL_N):
        u = j / (FUR_ROLL_N - 1.0); x = x0 + 0.6 + (x1 - x0 - 1.2) * u + FUR_ROLL_V[j][1]; yb = FUR_FOOT + s_ * (1 - (2 * u - 1) ** 2)
        ry = FUR_ROLL / 2.0 + 0.4 + FUR_ROLL_V[j][2]; rj = rr * FUR_ROLL_V[j][0]
        dj = c.poly([(x + rj * math.cos(a), yb - ry + 0.6 + ry * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 21)])
        rolls.append(dj); roll_ |= dj
    core = sag_band(c, (x0, FUR_FOOT - 1.4), (x1, FUR_FOOT - 1.4), FUR_ROLL - 3.2) & ndi.binary_dilation(m, iterations=1)   # (its middle, so the
    # clumps' scallops show on its top and bottom edges only)
    roll_ = (roll_ | core) & soft_clip(c)
    body = (m & ~roll_)
    # each clump lit on its top left (a crescent one px in from its rim) and creased along its lower rim where it lies over the clump under it
    # or the roll (the clumps of the top row are drawn behind the row under them: the lower row's rim over them)
    pat = np.zeros((H, W), int); hs, vs = hspace(c)
    order = sorted(range(len(cl)), key=lambda j: cl[j][1])   # back (top) first
    # each clump's place in the one light: its centre on the screen against the mass's (the light from the screen's top left in every facing)
    sxa, sxb = sorted((c.hp(x0, 38.0)[0], c.hp(x1, 38.0)[0])); sy0 = c.hp(xm, 26.0)[1]
    place = [(c.hp(x, y)[0] - sxa) / max(1.0, sxb - sxa) + (c.hp(x, y)[1] - sy0) / 14.0 for x, y, r in cl]
    seen = np.zeros((H, W), bool); own = [None] * len(cl)
    for j in order[::-1]:   # front (lower) clumps first: what they cover of the clumps behind is theirs
        x, y, r = cl[j]; d = discs[j] & body & ~seen; own[j] = d
        sx, sy = c.hp(x, y); lit_c = d & (((PX - (sx - 1.4)) ** 2 + ((PY - (sy - 1.6)) / 0.92) ** 2) < (r - 1.6) ** 2) & ~(((PX - (sx + 0.6)) ** 2 + ((PY - (sy + 0.6)) / 0.92) ** 2) < (r - 1.0) ** 2)
        if place[j] < FUR_LIT: pat[lit_c] = 1   # (round 4) a crescent only on the top-left tufts
        seen |= d
    dark = np.zeros((H, W), bool)
    for j in range(len(cl)):
        if place[j] > FUR_DARK: dark |= own[j]
    # the outline lit where it faces the light: the px one in from the outline with the outline over it or to its left, on the top and the left
    ring = m & ~ndi.binary_erosion(m, iterations=1); in1 = m & ~ring & ndi.binary_dilation(ring, iterations=1)
    rim = in1 & (roll(ring, 0, 1) | roll(ring, 1, 0) | roll(ring, 1, 1)) & (PX < sxa + 0.72 * (sxb - sxa)) & (PY < c.hp(xm, 37.0)[1]) & body & ~dark
    pat[rim] = 1
    crease = np.zeros((H, W), bool)
    for j in order:   # a clump's lower rim over the clump behind it: a dark crease 1 px wide just outside the front clump
        x, y, r = cl[j]
        for jj in order:
            if cl[jj][1] <= y: continue
            front = discs[jj]; crease |= (ndi.binary_dilation(front, iterations=1) & ~front & discs[j] & body & (PY < c.hp(cl[jj][0], cl[jj][1])[1]))
    crease |= ndi.binary_dilation(roll_, iterations=1) & body & ~roll_   # over the roll
    crease &= ~lit_rows(m, 1) & ~rim
    soft = crease & (dark | ~ndi.binary_dilation(~m, iterations=3)); crease = crease & ~soft   # (round 4) in the shaded tufts the creases soften
    litc = np.zeros((H, W), bool)   # (the lock polish, the critic: the even flecks inside the crown) a soft crease is kept only on the lit
    for j in range(len(cl)):        # top-left tufts, placed by the light; elsewhere it melts into the tuft; and no crease piece under 3 px
        if place[j] < FUR_LIT: litc |= own[j]
    def big(m_, n=3):
        lab_, k_ = ndi.label(m_, structure=K8)
        return np.isin(lab_, [j + 1 for j, v in enumerate(ndi.sum(m_, lab_, range(1, k_ + 1))) if v >= n]) if k_ else m_
    soft = big(soft & litc); crease = big(crease)
    # to their shade (the held mid step), and in the lit ones too away from the outline (deep creases joined across the lit side read as
    # cracks in stone): a deep crease only where it meets the outline, a crease's end
    ln = light(c, xm, 33.0, 19, 15, 0.8)
    out = [part('hat_crown', body & ~crease & ~soft & ~dark, 'h2_hat', ln, HAT_Z, np.where(body, pat, 0)),
           part('hat_furdk', dark & ~soft & ~crease, 'h2_hatm', ln, HAT_Z + 0.01, np.where(dark, -1, 0), contour=0),
           part('hat_furs', soft, 'h2_hatn', ln, HAT_Z + 0.04, None, contour=0),
           part('hat_furd', crease, 'h2_hatd', ln, HAT_Z + 0.05, None, contour=0)]
    return out + fold_parts(c, roll_, light(c, xm, 43.0, 19, 6, 0.6), lm=CUFF_LINE['furhat'], rib_period=99)

# ---- batch 2: the caps (cap, trucker, backcap, peaked, newsboy, flat cap). HATS2.md "Batch 2's side-on visors, measured": side on (W, head
# space) the male rod's power frame (W2) stands at column 33 on every row from 26 to 59, the axe's, pick's and rod's hafts at 26-30 on rows
# 48+ (W3), and the axe's head at its lead fills 19-32 on rows 38-46. So a visor side on is CROSSED: it lies at rows 48+ wherever it is in
# front of column 34 (2 px under the axe's head) and reaches column 23 or less (3+ px past the hafts); a short brim (the newsboy's, the flat
# cap's) cannot reach that far and stays behind column 36.2 (SOFT_FRONT), a lip over the brow. From behind a low crown's top lies at row
# 31+ over head columns 42-53 (2 px over the hoe's edge-on blade) or, tall, at 23.5-26 (covering the blade, the axe's head at N3 over it)
VISOR_SIDE = dict(x0=36.0, y0=47.4, L=13.6, dip=2.0, th=3.6)   # side on (W's design): root column and row, length, the tip's drop, thickness
def visor_side(c, L=None, dip=None, back=False, th=None, p=1.6, taper=0.3):
    """a cap's visor side on: from the crown's front foot (x0, y0) forward L px, its top curving down `dip` at the tip (p: how late the
    drop comes, 1 a straight slope), `th` thick (a stiff bill seen edge on: a lit top, the under edge in shade), thinning by `taper` at the
    tip; back: pointing behind the head (the backcap) from the back of the skull. In the reach's two deep frames the front is foreshortened
    (bow_share) to keep the cell's edges"""
    V = VISOR_SIDE; L = (V['L'] if L is None else L) * (bow_share(c) if bowed(c) and not back else 1.0); dip = V['dip'] if dip is None else dip
    th = V['th'] if th is None else th
    if back: x0, sg = 66.0, 1.0
    else: x0, sg = V['x0'], -1.0
    n = 12; top = []; bot = []
    for k in range(n + 1):
        u = k / n; x = x0 + sg * L * u; y = V['y0'] + dip * u ** p
        top.append((x, y)); bot.append((x, y + th * (1.0 - taper * u)))
    return c.poly(top + bot[::-1] + [(x0 - sg * 1.5, V['y0'] + th), (x0 - sg * 1.5, V['y0'] - 0.6)])
TRUCK_DEPTH = 5.2   # (the caps' lock polish) front on the trucker's flat bill drops this far at its middle (round 2: 3.6, a strip: with its cream
# edge it read as a bowler's brim by moonlight); the lens shows its top plane under the crown
CALM_BILL = ('cap', 'trucker', 'backcap', 'peaked', 'newsboy', 'flatcap')   # (the caps' lock polish, the critic: side on the bill's cream
# outline was the brightest line on the head by day) sprite(): side on, the line line_fix gives a visor's doubled near-black bottom (the
# piping's colour) a step down its ramp
CAP_BILL_F = {'cap': dict(x0=27.6, x1=68.4, droop=1.4, end_th=2.2), 'trucker': dict(x0=27.2, x1=68.8, droop=1.0, end_th=2.0, depth=TRUCK_DEPTH)}   # (the caps' lock polish, the critic: facing S the bill read
# as a 2-3 px strip no wider than the crown) the bill front on reaches 3 px past the crown's foot each side (the trucker's flat bill a touch
# wider); the rod at its power and cast front on stands at head columns 19-23, so a bill keeps to 26.6-69.4 (3 px clear, HATS2 point 4)
BROW_SHADE = ('cap', 'trucker')   # (the caps' lock polish, HATS2 "Note for the remaining batches") facing S one row of see-through dark px
# under the bill on the brow, which the composer blends over the skin or any fringe beneath (wdComposeRows: "a brim's soft shadow")
SHADE_A = 60   # the shade's alpha (of 255)
SHADE_RGB = BRIM_INK   # its colour: the near-black brim line's, keyed to no slot (no dye moves it)
def visor_front(c, x0=30.6, x1=65.4, yt=44.6, sag=0.8, depth=6.0, back=False, droop=0.0, end_th=1.0):
    """front on (or from behind for the backcap): the visor seen a little from above, a lens under the crown's foot from x0 to x1, its top
    edge along the foot (sagging `sag` at the middle), its front edge dropping `depth` at the middle; droop: its ends bent down that far
    (a curved bill wrapping round the brow), end_th: their thickness (1: a point)"""
    n = 16; xs = [x0 + (x1 - x0) * k / n for k in range(n + 1)]; t = lambda x: 2 * (x - x0) / (x1 - x0) - 1
    top = [(x, yt + sag * (1 - t(x) ** 2) + droop * t(x) ** 4) for x in xs]
    bot = [(x, yt + end_th + droop * t(x) ** 4 + (depth + 1.0 - end_th) * math.sqrt(max(0.0, 1 - t(x) ** 2))) for x in xs]
    return c.poly(top + bot[::-1])
def visor_parts(c, vm, mat='h2_hat', z=HAT_Z + 0.3, gloss=False, edge_mat=None):
    """a visor's parts: its top surface lit (a held light row along its top edge one px in: the night's lit plane), the body, the bottom row
    near-black (BRIM_INK, ruling 3); gloss: a crisp sheen streak a step over (the peaked cap's lacquered peak)"""
    bot = vm & ~roll(vm, 0, -1); top1 = lit_rows(vm, 1) & ~bot
    ln = light(c, 40.0 if c.side else 48.0, 46.0, 14, 5, 0.5)
    lm = 'h2_hat2l' if mat.startswith('h2_hat2') else 'h2_hatl'
    if not c.side:   # front on (from behind for the backcap) the bill's top plane faces up, toward the light: held at the light step over
        # the crown's front (no contour between: the value parts them), its front edge (the bill's thickness, a row) a step down over the
        # near-black bottom row
        edge = vm & ~bot & roll(bot, 0, -1)
        dm = edge_mat or ('h2_hat2d' if mat.startswith('h2_hat2') else 'h2_hatd')   # (the bill's front edge in the deep step held: in the maker's palest
        # colour by moonlight it is 0.20, a line between the pale bill and the shaded fringe, the cowboy's under-line)
        out = [part('hat_visor', vm & ~bot & ~edge, lm, ln, z, None, contour=0), part('hat_visoredge', edge, dm, ln, z + 0.005, None, contour=0),
               part('hat_bind_out', bot, 'h2_ink', ln, z + 0.01)]
        if gloss:   # the lacquer's sheen: one crisp streak across the bill's top plane, on its lit left two thirds, in two dashes
            cols = np.nonzero(vm.any(0))[0]
            if len(cols):
                a_, b_ = cols.min(), cols.max(); g = lit_rows(vm & ~edge & ~bot, 2) & ~lit_rows(vm, 1) & (PX > a_ + 3) & (PX < a_ + 0.66 * (b_ - a_)) & ((PX - a_) % 9 < 6)
                out.append(part('hat_visorg', g, 'h2_hat2g' if mat.startswith('h2_hat2') else 'h2_hatg', ln, z + 0.02, None, contour=0))
        return out
    top2 = lit_rows(vm, 2) & ~bot
    out = [part('hat_visor', vm & ~bot & ~top2, mat, ln, z, None, contour=0), part('hat_visorlit', top2, lm, ln, z + 0.01, None, contour=0),
           part('hat_bind_out', bot, 'h2_ink', ln, z + 0.01)]
    if gloss:
        g = top1 & roll(top1, 1, 0) & roll(top1, -1, 0) & (PX % 7 < 3)
        out.append(part('hat_visorg', g, 'h2_hat2g' if mat.startswith('h2_hat2') else 'h2_hatg', ln, z + 0.02, None, contour=0))
    return out
def foot_line(c, crown, mat='h2_hatl', skip=None, skip_n=3):
    """the lit row one px in from a crown's bottom edge where it sits on the hair (the night's lit edge, as the knits' folds have): a cap's
    sweatband edge by day"""
    ln_ = night_edge(crown) & ~lit_rows(crown, 3)
    if skip is not None: ln_ &= ~ndi.binary_dilation(skip, iterations=skip_n)
    return ln_
def seams(c, m, tip, feet, w=0.6):
    """panel seams: from each foot point (head space) up to the crown's top `tip`, a 1 px line a step down (pat -1)"""
    out = np.zeros((H, W), bool)
    for fx, fy in feet:
        out |= c.poly([(fx - w, fy), (tip[0] - 0.3, tip[1]), (tip[0] + 0.3, tip[1]), (fx + w, fy)])
    return out & m
CAP_F = [(31.2, 46.2), (30.8, 42.2), (31.8, 38.6), (34.4, 35.6), (38.6, 33.2), (43.4, 31.8), (48.0, 31.4), (52.6, 31.8), (57.4, 33.2),
         (61.6, 35.6), (64.2, 38.6), (65.2, 42.2), (64.8, 46.2)]   # (from behind its top at row 31.4: 2+ px over the hoe's blade)
CAP_S = [(35.6, 47.6), (35.0, 42.6), (36.4, 38.2), (39.4, 34.6), (43.8, 32.4), (49.0, 31.6), (54.4, 32.0), (59.4, 33.8), (63.4, 37.0),
         (65.8, 41.0), (66.8, 45.4), (66.4, 49.6)]
TRUCK_F = [(31.0, 46.2), (30.4, 40.6), (31.2, 34.8), (33.6, 30.0), (37.8, 26.8), (43.0, 25.4), (48.0, 25.2), (53.0, 25.4), (58.2, 26.8),
           (62.4, 30.0), (64.8, 34.8), (65.6, 40.6), (65.0, 46.2)]   # (tall: from behind its top at 25.2 covers the hoe's blade; the axe's head
# at N3, top rows 22-25, shows over it)
TRUCK_S = [(35.6, 47.6), (34.6, 41.0), (34.8, 34.0), (36.8, 29.0), (41.0, 26.2), (47.0, 25.2), (53.6, 25.8), (59.6, 28.6), (63.8, 33.0),
           (66.2, 38.6), (67.0, 44.2), (66.6, 49.6)]
CAP_LINE = {'cap': 'h2_hat2b', 'trucker': 'h2_hat2b', 'backcap': 'h2_hat2b', 'peaked': 'h2_metg', 'newsboy': 'h2_hat2l', 'flatcap': 'h2_hat2l'}   # the
# crown's foot edge where it sits on the hair (the night's lit edge, the knits' way): from behind his shaded neck reads 0.177 by moonlight, so a
# cap's median must be about 0.10 or under, and a dark cap's own light step cannot clear the hair (0.147) by 0.08: a piping (the sporty caps)
# or a lining edge (the newsboy, the flat cap) in a light second colour, the peaked cap's gold piping on its band. (Round 1's ruling 4: the
# sporty caps' cream piping held a step down, at its base step, as the cowboy's binding was: by day it was the brightest line on them; by
# moonlight the cream's base step still reads 0.35 against hair at 0.15 and the dark caps under 0.10)
def cap_crown(c, pts, tip, nseam=2):
    m = c.poly(pts) & soft_clip(c)   # (side on the crown behind column 36.2: the trucker's tall front came within 2 px of the axe's and pick's
    # heads at their leads; the visor alone reaches forward)
    if c.side: feet = [(42.0, 47.4), (56.0, 47.8)] if nseam == 2 else [(40.0, 47.4), (49.0, 47.6), (58.0, 47.8)]
    else: feet = [(40.6, 46.4), (55.4, 46.4)] if nseam == 2 else [(36.0, 46.2), (44.0, 46.6), (52.0, 46.6), (60.0, 46.2)]
    pat = np.zeros((H, W), int); pat[seams(c, m, tip, feet) & ~lit_rows(m, 1)] = -1
    return m, pat
def cap(c, hid='cap', back=False):
    """a baseball cap: a low six-panel crown (two seams each side from the button), a stiff curved visor; back: worn backward (the backcap),
    the visor behind the head and the strap's opening over the forehead"""
    pts = CAP_S if c.side else CAP_F
    tip = (49.0, 31.8) if c.side else (48.0, 31.6)
    m, pat = cap_crown(c, pts, tip)
    ln = light(c, 48.0 if not c.side else 50.0, 37.0, 17, 12)
    vis_side = c.side; front_vis = (c.fac == 'S') != back
    if c.side: vm = visor_side(c, back=back)
    elif front_vis: vm = visor_front(c, **(CAP_BILL_F.get(hid, {}) if not back else {}))
    else: vm = None
    out = []
    opening = None
    if not c.side and ((c.fac == 'N') != back):   # the strap's opening over the nape (from behind; front on for the backcap): a small arch
        opening = c.poly([(43.6, 46.8), (44.0, 43.6), (46.0, 41.8), (50.0, 41.8), (52.0, 43.6), (52.4, 46.8)])
        strap = c.poly([(43.0, 46.8), (43.0, 45.2), (53.0, 45.2), (53.0, 46.8)])
        m = m & ~(opening & ~strap)
        out.append(part('hat_strap', strap & m, 'h2_hat', ln, HAT_Z + 0.05, np.where(strap, -1, 0)))
        if 'metal' in HATS.get(hid, {}).get('keys', ()):
            bk = c.poly([(46.4, 46.6), (46.4, 44.8), (49.6, 44.8), (49.6, 46.6)]) & m
            out.append(part('hat_buckle', bk, 'h2_met', ln, HAT_Z + 0.06, None, contour=0))
    if vm is not None: m = m & ~(vm if not c.side else np.zeros((H, W), bool))
    fl = foot_line(c, m, skip=vm)
    out.insert(0, part('hat_crown', m & ~fl, 'h2_hat', ln, HAT_Z, np.where(m, pat, 0)))
    out.append(part('hat_line', fl, CAP_LINE[hid], ln, HAT_Z + 0.02, None, contour=0))
    if vm is not None: out += visor_parts(c, vm & ~(m if not c.side else np.zeros((H, W), bool)), z=(HAT_Z + 0.3) if (c.side or front_vis) else HAT_Z - 0.2)
    return out
def backcap(c): return cap(c, 'backcap', back=True)
TRUCK_SEAM = (51.0, 0.42)   # side on the front panel's seam with the mesh: its column at the crown's top (row 25) and how far it runs
# forward a row down (the caps' lock polish, the critic: round 2's 0.12 stood dead vertical; the seam runs from near the button down and
# forward to the bill's root, slanting with the crown's front)
def trucker(c):
    """a trucker cap: a TALL front panel in the hat colour, the mesh sides and back in the second colour (a mesh's open weave: every other px
    a step down), a flat wide visor; from behind the mesh and the snapback's opening, its snaps in metal"""
    pts = TRUCK_S if c.side else TRUCK_F; tip = (47.0, 25.6) if c.side else (48.0, 25.6)
    m, pat = cap_crown(c, pts, tip)
    ln = light(c, 48.0 if not c.side else 50.0, 34.0, 17, 14)
    hx, hy = hspace(c)
    if c.side: panel = m & (hx < TRUCK_SEAM[0] - TRUCK_SEAM[1] * (hy - 25.0))
    elif c.fac == 'S': panel = m & (np.abs(hx - 48.0) < 12.5 - 0.10 * np.maximum(0, hy - 30.0))
    else: panel = np.zeros((H, W), bool)
    mesh = m & ~panel
    mp = np.zeros((H, W), int); mp[((np.floor(hx).astype(int) + np.floor(hy).astype(int)) % 2 == 0)] = -1
    out = []
    vm = visor_side(c, L=14.2, dip=1.2) if c.side else (visor_front(c, sag=0.6, **CAP_BILL_F['trucker']) if c.fac == 'S' else None)
    if c.fac == 'N':
        opening = c.poly([(43.6, 46.8), (44.0, 43.6), (46.0, 41.8), (50.0, 41.8), (52.0, 43.6), (52.4, 46.8)])
        strap = c.poly([(42.6, 46.8), (42.6, 45.0), (53.4, 45.0), (53.4, 46.8)])
        mesh = mesh & ~(opening & ~strap); m = m & ~(opening & ~strap)
        snaps = strap & (np.floor(hx).astype(int) % 3 == 0) & ~lit_rows(strap, 1)
        hole = opening & ~strap; seam = m & ndi.binary_dilation(hole, iterations=1) & ~snaps   # (round 1's ruling 2, the parting-edge rule) a
        # near-black seam round the opening where the cream mesh meets the skin through it: by moonlight the mesh (0.19) sits on his shaded
        # neck's value from behind (0.18), and the seam (0.03) parts them; the mesh keeps its value
        mesh = mesh & ~seam
        out += [part('hat_strap', strap & ~snaps & ~seam, 'h2_hat', ln, HAT_Z + 0.05, None), part('hat_snap', snaps, 'h2_met', ln, HAT_Z + 0.06, None, contour=0),
                part('hat_seam', seam, 'h2_ink', ln, HAT_Z + 0.07, None, contour=0)]
    fl = foot_line(c, m, skip=vm)
    out = [part('hat_crown', panel & ~fl, 'h2_hat', ln, HAT_Z, np.where(panel, pat, 0)),
           part('hat_mesh', mesh & ~fl, 'h2_hat2', ln, HAT_Z + 0.001, np.where(mesh, np.minimum(pat, mp), 0), contour=0),
           part('hat_line', fl & ~mesh, CAP_LINE['trucker'], ln, HAT_Z + 0.02, None, contour=0),
           part('hat_line2', fl & mesh, CAP_LINE['trucker'], ln, HAT_Z + 0.02, None, contour=0)] + out
    if vm is not None: out += visor_parts(c, vm & ~(m if not c.side else np.zeros((H, W), bool)), edge_mat=TRUCK_EDGE if c.fac == 'S' else None)
    return out
TRUCK_EDGE = 'h2_hat2b'   # (the caps' lock polish) front on the trucker's bill edge in the mesh's cream at its base step (a sandwich bill): the
# widened bill's dark ends lay over the hair at the temples where the piping had met it, and nothing lit parted them by moonlight (night-hair
# 23-38% lit, the gap 0.017)
PEAKED = dict(plate=(27.6, 68.4, 28.0, 2.8), band=(41.0, 45.8), side_plate=(37.2, 69.4, 28.2, 2.4))   # the top plate (x0, x1, middle row,
# half-height), the band's rows; side on the plate stays behind column 37 (the rod at its power stands at 33-34 on rows 26-29)
PEAKED_PEAK = dict(L=13.0, dip=6.0, th=3.6, p=0.9, taper=0.5)   # side on the peak (visor_side's). (The caps' lock polish, the critic: round 2's
# copied the baseball bill, 13.4 long and nearly flat, dip 3.) Shorter and steeper: a stiff wedge sloping down 25 degrees, thick at the band and
# thin at its tip. It must still cross the hafts (they stand at head columns 24-33 on every row to the chin, the rod's power at 33 on rows
# 26-59, so a front past 36.2 reaches column 23 or less): scanned on every side-on tool frame, both bodies, L 12.6-13.0 with a drop of 5.8-6.4
# are clean (12 and 11 kiss the pick's lift; 13.4 at 6 and 14 at 6-7.5 kiss or miss the rod's lift and cast)
def peaked(c):
    """a peaked cap: a flat round top plate wider than the band, seen a little from above, the crown flaring up to it; a band in the second
    colour, a badge in metal on the front, a stiff glossy peak in the second colour sloping down"""
    hx, hy = hspace(c)
    if c.side:
        x0, x1, ym, hh = PEAKED['side_plate']; plate = c.poly([(x0 + (x1 - x0) * k / 20, ym - hh * math.sin(math.pi * k / 20)) for k in range(21)] +
                                                           [(x1 - (x1 - x0) * k / 20, ym + hh * 0.9 * math.sin(math.pi * k / 20)) for k in range(21)])
        crown = c.poly([(37.4, 29.0), (68.8, 29.0), (66.6, 41.4), (66.8, 48.8), (36.0, 47.6), (36.2, 41.0)])
        band = crown & (hy >= PEAKED['band'][0] + 0.6) & ~plate
    else:
        x0, x1, ym, hh = PEAKED['plate']; plate = c.poly([(x0 + (x1 - x0) * k / 24, ym - hh * math.sin(math.pi * k / 24)) for k in range(25)] +
                                                       [(x1 - (x1 - x0) * k / 24, ym + hh * math.sin(math.pi * k / 24)) for k in range(25)])
        crown = c.poly([(28.6, 29.0), (67.4, 29.0), (63.6, 41.0), (64.0, 46.0), (32.0, 46.0), (32.4, 41.0)])
        band = crown & (hy >= PEAKED['band'][0]) & ~plate
    m = (plate | crown)
    body = m & ~band & ~plate
    ln = light(c, 48.0 if not c.side else 52.0, 34.0, 18, 12)
    pp = np.zeros((H, W), int); pp[lit_rows(plate, 2)] = 1   # the plate's far rim lit (its top faces up)
    vm = visor_side(c, **PEAKED_PEAK) if c.side else (visor_front(c, x0=33.0, x1=63.0, yt=45.0, depth=5.0) if c.fac == 'S' else None)
    fl = foot_line(c, band)   # (the gold piping on the band's foot runs on across the front over the peak: the chin cord)
    out = [part('hat_crown', body, 'h2_hat', ln, HAT_Z, None), part('hat_plate', plate, 'h2_hat', light(c, 46.0, 26.0, 20, 5, 0.5), HAT_Z + 0.02, pp),
           part('hat_band', band & ~fl, 'h2_hat2', ln, HAT_Z + 0.01, None, contour=0), part('hat_line', fl, CAP_LINE['peaked'], ln, HAT_Z + 0.03, None, contour=0)]
    if c.fac == 'S' or c.side:   # the badge on the front, over the band (side on at the front edge)
        bx, by = (37.6, 38.6) if c.side else (48.0, 37.4)
        bd = c.poly([(bx - (1.0 if c.side else 2.2), by - 1.6), (bx + (1.0 if c.side else 2.2), by - 1.6), (bx + (1.0 if c.side else 2.2), by + 1.6), (bx - (1.0 if c.side else 2.2), by + 1.6)]) & body
        out += [part('hat_badge', bd & ~lit_rows(bd, 1), 'h2_met', ln, HAT_Z + 0.05, None, contour=0), part('hat_badgeg', bd & lit_rows(bd, 1), 'h2_metg', ln, HAT_Z + 0.06, None, contour=0)]
    if vm is not None: out += visor_parts(c, vm & ~(m if not c.side else np.zeros((H, W), bool)), mat='h2_hat2', gloss=True)
    if c.fac == 'S':   # (round 1's ruling 3) the chin cord's two gold buttons at the peak's ends, over the temples: the night's lit edge where
        # the black peak's ends meet the fringe (front on the cord alone stopped short of them, lit 0%)
        for bx in (33.6, 62.4):
            bt = c.poly([(bx - 1.2, 44.6), (bx + 1.2, 44.6), (bx + 1.2, 46.8), (bx - 1.2, 46.8)])
            out += [part('hat_button', bt & ~lit_rows(bt, 1), 'h2_met', ln, HAT_Z + 0.4, None, contour=0), part('hat_buttong', bt & lit_rows(bt, 1), 'h2_metg', ln, HAT_Z + 0.41, None, contour=0)]
    return out
NEWSBOY_F = [(31.4, 46.0), (29.0, 42.6), (27.4, 38.6), (28.4, 35.0), (32.0, 32.6), (38.0, 31.4), (44.0, 31.2), (52.0, 31.2), (58.0, 31.4),
             (64.0, 32.6), (67.6, 35.0), (68.6, 38.6), (67.0, 42.6), (64.6, 46.0)]   # (from behind its top at 31.2: 2+ px over the hoe's blade)
NEWSBOY_S = [(36.4, 46.4), (36.4, 41.6), (37.4, 37.0), (40.4, 33.4), (45.4, 31.2), (52.0, 30.6), (58.6, 31.2), (64.2, 33.6), (68.2, 37.4),
             (69.4, 41.8), (68.0, 46.0), (66.6, 49.0)]   # (round 2's side, a beanie's: kept for the lean folder's old row only)
NEWSBOY_SWELL = dict(fx=30.0, fy=40.2, under=44.6)   # (round 3, the critic's first fix: side on round 2 read as a beanie) side on the crown's
# front puff: its front-most point (head column, row), swelling past the lip's root (36.4) and overhanging it, and the row where its underside
# meets the crown's front at the lip's root. The coordinator's ruling: the overhang is CROSSED by the hafts like a bill (the side-on hat rule)
NEWSBOY_ROD_FX = 37.4   # the rod clip's puff front, rounded just behind 36.2 (in front of it nothing keeps 2 px off the rod's power, at 31-33 on every
# row; at 36.6 the clip cut the puff into a flat wall)
NEWSBOY_LOBES = (39.4, 56.6)   # front on the top outline's junctions between the back panels' lobes (head columns): three lobes, the button
# under the middle one's crest
NEWSBOY_LOBE_DIP = 0.9   # px each junction dips under the lobes either side
NEWSBOY_PANEL_LIT = {'S': (0.38, 0.78), 'N': (0.22, 0.62)}   # each panel lit to this share across it from its left seam, shaded past the
# second (from behind less lit: by moonlight his shaded neck reads 0.177 and the cap's median must stay 0.08 under it)
NEWSBOY_TOP_S = 29.8   # front on the puff's top (round 2: 31.2; from behind it stays at 31.2, over the hoe's blade)
NEWSBOY_BUTTON = {'front': (48.0, 29.9), 'back': (48.0, 33.4), 'side': (46.8, 29.5)}   # the button on top: front on and side on a nub on the
# top outline; from behind inside the outline (it changes no silhouette the overhead tools meet facing N)
def newsboy_side(sw=None):
    """side on (W's design): high at the front top and sloping back, the front puffed out past the lip's root and overhanging it"""
    s = sw or NEWSBOY_SWELL; fx, fy, un = s['fx'], s['fy'], s['under']; k = (36.4 - fx) / 5.8   # (the curve scaled with the swell's reach)
    return [(36.6, 46.4), (36.4, un), (36.4 - 2.2 * k, un - 0.9), (fx + 1.6 * k, fy + 2.4), (fx + 0.2, fy + 1.0), (fx, fy), (fx + 0.4, fy - 2.2),
            (fx + 1.8, fy - 4.6), (fx + 4.4, fy - 7.0), (fx + 8.4, fy - 9.0), (46.0, 29.6), (52.0, 29.8), (58.6, 31.0), (64.0, 33.6), (68.0, 37.4),
            (69.4, 41.8), (68.0, 46.0), (66.6, 49.0)]
def newsboy_front(c):
    """front on (and from behind, lower): the puff wider than the head, its top a row of shallow lobes (the back panels' tops seen over it)"""
    top = NEWSBOY_TOP_S if c.fac == 'S' else 31.2
    xs = np.linspace(31.4, 64.6, 40); J = NEWSBOY_LOBES; pts = []
    for x in xs:
        d = min(abs(x - j) for j in J); dip = NEWSBOY_LOBE_DIP * max(0.0, 1.0 - d / 2.6)
        pts.append((x, top + 0.0055 * (x - 48.0) ** 2 + dip))
    return [(31.4, 46.0), (29.0, 42.6), (27.4, 38.6), (28.4, 35.0)] + pts + [(67.6, 35.0), (68.6, 38.6), (67.0, 42.6), (64.6, 46.0)]
def newsboy(c, side_pts=None):
    """a newsboy cap: an eight-panel puff, wider than the head, its panels' seams meeting at a button on top, each panel a lobe lit on its
    upper left; front on a small lens of brim under the puff; side on high at the front top, the front puffed out over a lip at the brow
    (round 3: the overhang crossed by the hafts as a bill is, the coordinator's ruling)"""
    if c.side:   # (round 3: the puff passes 36.2. In the reach's two deep frames its reach is foreshortened by the least the cell needs, as a
        # brim's front is: ruling 2, bow_k)
        sw = dict(NEWSBOY_SWELL); sw['fx'] = 36.4 - (36.4 - sw['fx']) * (bow_share(c) if bowed(c) else 1.0)
        clear = getattr(c.F, 'var', None) == 'clear'
        if clear: sw['fx'] = NEWSBOY_ROD_FX   # (the rod clip: the puff 2 px clear of the rod, which stands at head columns 28-33 on every row)
        m = c.poly(side_pts or newsboy_side(sw)) & (soft_clip(c) if (side_pts is NEWSBOY_S or clear) else True)
    else: m = c.poly(newsboy_front(c))
    key = 'side' if c.side else ('front' if c.fac == 'S' else 'back'); bx, by = NEWSBOY_BUTTON[key]
    tip = (bx, by)
    feet = [(38.0, 47.4), (46.0, 47.0), (55.0, 47.4), (63.0, 48.0)] if c.side else [(30.6, 41.0), (37.4, 45.4), (44.0, 46.6), (52.0, 46.6), (58.6, 45.4), (65.4, 41.0)]
    if not c.side: feet = feet + [(j, 31.0) for j in NEWSBOY_LOBES if c.fac == 'S']   # (the back panels' seams over the top to the lobes' junctions)
    hx, hy = hspace(c); pat = np.zeros((H, W), int)
    if c.side:
        sm = seams(c, m, tip, feet, w=0.5) & ~lit_rows(m, 1); pat[sm] = -1
        pat[(roll(sm, 1, 0) | roll(sm, 0, 1)) & m & ~sm & (pat == 0)] = 1   # each seam's lit ridge on its upper left (the puff between seams)
    else:   # (round 3) eight panels radiating from the button, each a lobe: lit on its left (the light from the top left), shaded toward its
        # right seam, the seams a step deeper; from behind the same, the button inside the outline
        ang = lambda x, y: math.degrees(math.atan2(x - bx, y - by))
        th = sorted([ang(fx, fy) for fx, fy in feet] + ([ang(j, 30.4) for j in NEWSBOY_LOBES] if c.fac == 'S' else [-110.0, 110.0]))
        A = np.degrees(np.arctan2(hx - bx, hy - by)); near = np.hypot(hx - bx, (hy - by) * 1.4) < 2.6
        sm = np.zeros((H, W), bool)
        for t0 in th:   # the seams: 1 px lines along each seam's angle, from the button out
            d = np.abs(((A - t0 + 180.0) % 360.0) - 180.0) * np.pi / 180.0 * np.hypot(hx - bx, hy - by)
            sm |= m & (d < 0.55) & ~near
        sm &= ~lit_rows(m, 1); pat[sm] = -2
        ths = th + [th[0] + 360.0]
        for t0, t1 in zip(ths[:-1], ths[1:]):
            u = ((A - t0) % 360.0) / (t1 - t0); inp = m & ~sm & ~near & (u >= 0) & (u < 1)
            lo_, hi_ = NEWSBOY_PANEL_LIT[c.fac]; pat[inp & (u < lo_)] = 1; pat[inp & (u > hi_)] = -1
    ln = light(c, 48.0 if not c.side else 50.0, 35.0, 21, 13)
    if c.side: vm = c.poly([(36.4, 44.6), (36.4, 46.4), (37.0, 48.4), (40.0, 48.6), (41.0, 46.0)])
    elif c.fac == 'S': vm = visor_front(c, x0=35.0, x1=61.0, yt=45.2, sag=0.6, depth=3.4)
    else: vm = None
    if vm is not None and not c.side: m = m & ~vm
    if c.side:   # the overhang's underside in shade over the lip (the puff's lower front, a step down)
        und = m & (hy > NEWSBOY_SWELL['fy'] + 0.6) & (hx < 37.4) & ~lit_rows(m, 1)
        pat[und & (pat == 0)] = -1
    fl = foot_line(c, m, skip=vm, skip_n=1)
    bt = c.poly([(bx + 1.9 * math.cos(t_), by + 1.3 * math.sin(t_)) for t_ in np.linspace(0, 2 * math.pi, 13)[:-1]])
    if c.fac == 'N': bt &= m   # (from behind inside the outline)
    btl = bt & (roll(bt, 0, 1) == False) | (bt & (hx < bx - 0.6) & (hy < by))   # the button's lit top and left
    out = [part('hat_crown', m & ~fl & ~bt, 'h2_hat', ln, HAT_Z, np.where(m, pat, 0)), part('hat_line', fl, CAP_LINE['newsboy'], ln, HAT_Z + 0.02, None, contour=0),
           part('hat_button', bt & ~btl, 'h2_hat', ln, HAT_Z + 0.05, None, contour=2), part('hat_buttong', btl, 'h2_hatl', ln, HAT_Z + 0.06, None, contour=0)]
    if vm is not None: out += visor_parts(c, vm & (~m if not c.side else np.ones((H, W), bool)), z=HAT_Z + (0.3 if not c.side else -0.1), edge_mat=CAP_LINE['newsboy'])
    # (round 1's ruling 3) the brim's lining shows along its front edge: the night's lit edge where the fringe meets the brim at the temples
    return out
def newsboy_r2(c):
    """round 2's newsboy (the lean folder's old row is drawn from HEAD's file; this keeps its side shape for the scans)"""
    return newsboy(c, side_pts=NEWSBOY_S) if c.side else newsboy(c)
FLAT_F = [(31.0, 46.0), (30.4, 42.4), (31.4, 39.0), (34.0, 36.4), (38.6, 34.8), (44.0, 34.2), (52.0, 34.2), (57.4, 34.8), (62.0, 36.4),
          (64.6, 39.0), (65.6, 42.4), (65.0, 46.0)]
FLAT_N = [(31.0, 46.6), (30.4, 42.4), (31.4, 38.0), (34.2, 34.8), (39.0, 32.6), (44.0, 31.8), (52.0, 31.8), (57.0, 32.6), (61.8, 34.8),
          (64.6, 38.0), (65.6, 42.4), (65.0, 46.6)]   # (from behind the back stands higher: its top at 31.8, 2+ px over the hoe's blade)
FLAT_S = [(36.4, 46.2), (36.4, 42.6), (37.6, 40.2), (42.0, 38.0), (49.0, 35.6), (56.0, 33.4), (61.6, 32.6), (65.6, 34.4), (67.6, 38.4),
          (67.8, 43.4), (66.8, 48.8)]   # side on a wedge: high at the back, sloping down to the brow
def tweed(c, m):
    """a tweed's flecks: sparse 2 px clusters a step up and a step down, hashed in the head's space (locked to the head)"""
    hx, hy = hspace(c); i = np.floor(hx).astype(int); j = np.floor(hy).astype(int); h_ = (i * 7 + j * 13 + (i * j) % 5) % 17
    up = m & ((h_ == 0) | roll(h_ == 0, 1, 0)); dn = m & ((h_ == 9) | roll(h_ == 9, 0, 1)) & ~up
    return up, dn
def flatcap(c):
    """a flat cap: a low wedge, high at the back and sloping down to a short stiff brim over the brow, in tweed (sparse flecks); front on the
    brim a narrow lens under the front, side on a lip over the brow (behind the hafts' column)"""
    pts = FLAT_S if c.side else FLAT_N if c.fac == 'N' else FLAT_F
    m = c.poly(pts) & soft_clip(c)
    ln = light(c, 48.0 if not c.side else 54.0, 37.0, 18, 10)
    if c.side: vm = c.poly([(36.4, 44.4), (36.4, 46.2), (37.0, 48.2), (40.6, 48.4), (41.4, 45.6)])
    elif c.fac == 'S': vm = visor_front(c, x0=32.4, x1=63.6, yt=45.0, sag=0.6, depth=3.6)
    else: vm = None
    if vm is not None and not c.side: m = m & ~vm
    up, dn = tweed(c, m); pat = np.zeros((H, W), int); pat[up & ~lit_rows(m, 1)] = 1; pat[dn] = -1
    if c.side: pat[c.poly([(37.0, 41.0), (60.0, 33.6), (60.4, 34.6), (37.4, 42.2)]) & m] = -1   # the fold where the top meets the brim's seam
    fl = foot_line(c, m, skip=vm, skip_n=1)
    out = [part('hat_crown', m & ~fl, 'h2_hat', ln, HAT_Z, np.where(m, pat, 0)), part('hat_line', fl, CAP_LINE['flatcap'], ln, HAT_Z + 0.02, None, contour=0)]
    if vm is not None: out += visor_parts(c, vm & (~m if not c.side else np.ones((H, W), bool)), z=HAT_Z + (0.3 if not c.side else -0.1), edge_mat=CAP_LINE['flatcap'])
    return out
# ---- batch 3: the brimmed hats (bucket, boater, fedora, bowler, alpine, tricorn). The side-on hat rule (HATS2.md): a centred brim either
# CLEARS the hafts (2+ px: the cowboy's 17.5 either side) or is crossed (column 23 or less at rows 48+); these all clear (CLEAR_SIDE). Front
# on a brim keeps to 21.4 px either side of the face's middle (the rod at its power and cast stands at head columns 19-23). From behind a low
# crown's top is at row 31+ over head columns 42-53 (2 px over the hoe's blade) or, tall, at 23.5-26 (it covers the blade; the axe's head
# at N3 shows over it). Every brim's under edge is its night edge (a binding in the second colour, the felt's deep under-line), and its
# bottom row the near-black brim ink (dark_bottom)
def brim_parts(c, bv, bz, bind_mat, line_mat, lx=44.0, ly=30.0, under=True, edge_rows=2):
    """a brim's parts: its top surface lit, its near edge (the thickness toward us) a step darker, a binding along its under edge and the
    dark under-line under it (under_line), the near-black bottom row (dark_bottom does it)"""
    edge = bv & ~roll(bv, 0, -edge_rows)
    if under: bind, line = under_line(bv)
    else: bind, line = under_edge(bv), np.zeros((H, W), bool)
    pat = np.where(bv, 1, 0); pat[edge] = -1
    bx, by = c.hp(lx if not c.side else 51.0, ly)
    nm = n_ell(bx, by + 6, 26, 7, 0.6)
    out = [part('hat_brim', bv & ~bind & ~line, 'h2_hat', nm, bz, pat), part('hat_bind', bind, bind_mat, nm, bz + 0.01, None, contour=0)]
    if under: out.append(part('hat_line', line, line_mat, nm, bz + 0.01, None, contour=0))
    return out

ZFIX = ('bucket', 'boater', 'fedora', 'bowler', 'alpine', 'tricorn', 'hardhat', 'minerhat', 'deerstalker', 'earmuffs')   # sprite(): the hats whose outline px over the head take the hat's depth
# (the installed hats keep theirs: their sheets unchanged)
BOATER_LINE = ('h2_hatb', 'h2_hatg')   # the boater's binding and its under-line: the line LIT (the witch's way) where the pale straw's window for
# a dark line is empty by moonlight
BUCKET_F = dict(R=18.6, yt=41.6, depth=5.4, curl=-3.0, dip=3.0, curl_p=1.5, thick=1.6)   # (round 1's scan: from behind at 19.6 or a droop of 3.8
# the brim's tip touched the club's end at the strike's N3)   # front on the brim sloping down all round (its tips
# lower: a soft brim drooping), sitting low on the brow
BUCKET_CROWN_F = [(48 - 14.6, 43.4), (48 - 14.2, 38.0), (48 - 13.4, 34.0), (48 - 11.8, 32.0), (48 - 8.0, 31.4), (48, 31.4), (48 + 8.0, 31.4),
                  (48 + 11.8, 32.0), (48 + 13.4, 34.0), (48 + 14.2, 38.0), (48 + 14.6, 43.4)]   # (from behind its top at 31.4: 2+ px over the hoe's blade)
BUCKET_CROWN_S = [(39.6, 44.6), (39.6, 38.8), (40.6, 34.4), (42.6, 32.2), (46.6, 31.4), (55.6, 31.2), (60.0, 31.8), (62.4, 33.8), (63.6, 38.6),
                  (63.8, 44.6)]
BUCKET_SIDE = dict(L=17.0, yc0=44.0, dip=4.4, dip_b=3.8)   # side on: centred on the crown, sloping down in front and behind
# (round 2, the critic: round 1's brim was a flat ellipse band (its dip cancelled its curl, so its centre line was level) and the hat read as a
# pork-pie or a derby, close to the fedora. A bucket's brim is a SKIRT: a frustum sloping DOWN all round from the crown's foot, so its outer edge
# is lower than its root in every facing; seen a little from above only its near half shows, its sides the frustum's slanted silhouette)
BUCKET2 = dict(rw=13.4, yr=40.4, R=16.6, h=5.6, er=2.6, eo=3.0, th=1.8, top=31.4)   # front and back: the root's half-width and row, the outer
# edge's half-width (16.6: side on the longer view, the rod 3+ px clear), the drop to the outer edge at the sides, the root's and the outer
# edge's near arcs (the 3/4 view), the brim's thickness at its edge, the crown's top (from behind 31.4: 2+ px over the hoe's blade)
BUCKET2_S = dict(x0=39.8, x1=63.4, yr=42.4, L=17.0, h=5.2, er=1.6, eo=2.2, th=1.8, top=31.6)   # side on: the root's ends, its row, the reach
# either side of the crown's middle (its front tip at 34.6: the hafts 2+ px clear), the drop, the arcs
BUCKET_LIT = 'h2_hat'   # (round 2, the coordinator's night note: the bucket, fedora and bowler read alike by moonlight; the bucket a mid canvas
# with its WHOLE sloped brim lit: the brim's top surface a step up, facing the light, its near edge and stitching a step down)
BUCKET_CROWN_LY = 36.0
BUCKET_BIND = 'h2_hat2b'   # (batch 3's lock polish, the critic: the cream binding at its light step was the brightest line on the head: a step down,
# its base step held; round 2's h2_hat2l)
BUCKET_CROWN_PAT = 2   # (the lock polish, the critic's first fix: the crown lit at the skirt's value, one pale canvas by day and a pale lampshade by
# moonlight; round 2's crown sat two steps under the skirt, a darker dome over a light rim) the crown's steps raised, the seam a step under it
BUCKET_SKIRT_PAT = 0   # the skirt's steps over its lighting (round 2: +1, its whole sloped top at the light step; the lock polish: 0, so lit on its left at
# the light step and the base step elsewhere, as the crown is lit, one canvas; with the crown raised and the skirt all at the light step the hat's median
# by moonlight rose to the light step (0.265) and the binding at its base step (0.324) no longer parted it from the hair)
BUCKET_LX_S = {'W': (48.0, 50.0), 'E': (53.0, 51.0)}   # side on the crown's and the skirt's light centres (head columns): the same place on the
# screen facing W and E, toward the screen's left (STANDARD 7: E is W mirrored and lit again from the top left; at round 2's 48 and 50 in both, the
# mirror put E's centres 5 px further right, so E showed a third more lit canvas and its median by moonlight rose to the light step)
BUCKET_BACK_TOP = 33.6   # (the lock polish, the critic: from behind the axe's head at its lift (N1) cleared the crown's top by 1-3 rows and looked
# laid on it) from behind the crown's top lower, so the head crosses it clearly; front on and side on 31.4
def skirt(c, xc, rw, R, yr, h, er, eo, th, n=49):
    """a brim sloping down all round (a frustum) seen a little from above: its root ellipse (half-width rw at row yr, near arc er deep), its
    outer edge R either side and h lower, its near arc eo deep, th thick at the edge; the near half and the slanted sides, as the screen shows
    it. -> (the brim, the root's near arc as a mask: the crown's foot hidden under it, the bottom line per column: bot(x))"""
    xs = np.linspace(-rw, rw, n); xo = np.linspace(R, -R, n)
    top = [(xc - R, yr + h), (xc - rw, yr)] + [(xc + x, yr + er * math.sqrt(max(0.0, 1 - (x / rw) ** 2))) for x in xs] + [(xc + rw, yr), (xc + R, yr + h)]
    bot = lambda x: yr + h + eo * math.sqrt(max(0.0, 1 - ((x - xc) / R) ** 2)) + th
    m = c.poly(top + [(xc + x, bot(xc + x)) for x in xo])
    return m, bot
def bucket(c):
    """(round 2) a bucket hat: a soft rounded crown with a stitched seam round its foot, the brim a skirt sloping down all round (lit on its
    sloped top, its near edge a step down, two rings of stitching), its edge bound in the second colour"""
    out = []; hx, hy = hspace(c)
    if c.side:
        K = BUCKET2_S; xc = (K['x0'] + K['x1']) / 2.0; rw = (K['x1'] - K['x0']) / 2.0
        L = K['L'] * (bow_share(c) if bowed(c) else 1.0)
        bv, bot = skirt(c, xc, rw, L, K['yr'], K['h'], K['er'], K['eo'], K['th'])
        x0, x1, t = K['x0'], K['x1'], K['top']
        crown = c.poly([(x0, K['yr'] + K['er'] + 0.6), (x0 + 0.5, 36.8), (x0 + 1.6, 34.0), (x0 + 3.4, 32.4), (x0 + 6.2, t + 0.2), (xc, t), (x1 - 5.8, t - 0.1),
                        (x1 - 3.0, t + 0.9), (x1 - 1.4, 34.2), (x1 - 0.4, 37.2), (x1, K['yr'] + K['er'] + 0.6)]) & ~bv
        sy = K['yr'] - 1.4
    else:
        K = BUCKET2; rw, t = K['rw'], (K['top'] if c.fac != 'N' else BUCKET_BACK_TOP)
        bv, bot = skirt(c, 48.0, rw, K['R'], K['yr'], K['h'], K['er'], K['eo'], K['th'])
        ft = K['yr'] + K['er'] + 0.6; yf = lambda f: ft - (ft - t) * f   # (the profile's rows as shares of the crown's height: from behind, lower)
        crown = c.poly([(48 - rw, ft), (48 - rw + 0.5, yf(0.574)), (48 - rw + 1.7, yf(0.803)), (48 - rw + 3.5, yf(0.934)), (48 - rw + 6.4, yf(0.975)), (48, yf(0.975)),
                        (48 + rw - 6.4, yf(0.975)), (48 + rw - 3.5, yf(0.934)), (48 + rw - 1.7, yf(0.803)), (48 + rw - 0.5, yf(0.574)), (48 + rw, ft)]) & ~bv
        sy = K['yr'] - 1.4
    stitch = crown & (np.abs(hy - sy) < 0.5) & ((np.floor(hx).astype(int) % 3) != 0)   # the seam round the foot, in dashes
    pat = np.full((H, W), BUCKET_CROWN_PAT, int); pat[stitch] = BUCKET_CROWN_PAT - 1
    ln = light(c, 44.0 if not c.side else BUCKET_LX_S[c.fac][0], BUCKET_CROWN_LY, 15, 12, 0.7)   # (the crown's upper half at the canvas's own value, its foot shaded by the brim)
    out.append(part('hat_crown', crown, 'h2_hat', ln, HAT_Z, pat))
    bind = under_edge(bv); line = np.zeros((H, W), bool)   # (round 2: the binding LIT, straight over the near-black bottom row, no dark line between:
    # by moonlight the canvas sits at the skin's value, and the bottom row (0.05) beside the dark hair (0.08-0.12) needs the lit binding in from it)
    rg = bv & ~ndi.binary_erosion(bv, iterations=1)
    bind |= bv & ~rg & (roll(rg, 1, 0) | roll(rg, -1, 0)) & ~roll(bv, 0, -3) & (PY > np.nonzero(bv.any(1))[0].min() + 2)   # (and round the tips' ends: the
    # binding one px in from the end's outline on the brim's lowest rows, or the end's outline met the hair with no lit px in from it)
    edge = bv & ~roll(bv, 0, -2) & ~bind & ~line   # the near edge (the brim's thickness toward us)
    bys = np.broadcast_to(np.array([bot(float(x)) for x in np.clip(hx[0], -100, 200)])[None, :], (H, W))
    ring = bv & ~edge & ~bind & ~line & ((np.abs(hy - (bys - K['th'] - 1.6)) < 0.5) | (np.abs(hy - (bys - K['th'] - 3.6)) < 0.5)) & ((np.floor(hx).astype(int) % 3) != 1)
    bpat = np.where(bv, BUCKET_SKIRT_PAT, 0); bpat[ring] = BUCKET_SKIRT_PAT - 1; bpat[edge] = BUCKET_SKIRT_PAT - 2   # (the sloped top lit a step up; the stitching and the near edge under it)
    bx, by = c.hp(44.0 if not c.side else BUCKET_LX_S[c.fac][1], 52.0)
    nm = n_ell(bx, by, 30, 16, 0.5)   # (the sloped top faces up, toward the light: its normals from a centre under the brim)
    out += [part('hat_brim', bv & ~bind, BUCKET_LIT, nm, HAT_Z + 0.5, bpat), part('hat_bind', bind, BUCKET_BIND, nm, HAT_Z + 0.51, None, contour=0),
            part('hat_line', np.zeros((H, W), bool), BUCKET_BIND, nm, HAT_Z + 0.51, None, contour=0)]   # (an empty line in the binding's
    # material: sprite()'s line_fix then gives the LIT binding's colour to the upper px wherever the near-black bottom is two px deep, and (ENDS_FIX)
    # to the inner of the two dark px where the bold outline doubles a tip's end: the last unparted px at night, 1 a frame at the tip)
    return dark_bottom(out)

def bucket_r1(c):
    """round 1's bucket (the flat ellipse band), kept for the round's old rows"""
    out = []
    if c.side:
        crown = c.poly(BUCKET_CROWN_S); xc = crown_mid(BUCKET_CROWN_S); K = BUCKET_SIDE
        brim, cl = brim_side(c, xc, K['L'], K['yc0'], lambda u: K['dip'] * u ** 1.3, lambda u: K['dip_b'] * u ** 1.3, depth=1.4, thick=1.4,
                             bow=(min(p[0] for p in BUCKET_CROWN_S), bow_share(c)) if bowed(c) else None)
        bv = side_visible(c, brim, cl, crown, xc, K['L'])
    else:
        B = BUCKET_F; brim, cl = brim_front(c, **B)
        crown = c.poly(BUCKET_CROWN_F) & over_bottom(brim)
        bv = near_half(c, brim, cl, R=B['R']) | (brim & ~crown)
    hx, hy = hspace(c)
    stitch = crown & ~bv & (np.abs(hy - (43.0 if not c.side else 43.6)) < 0.5) & ((np.floor(hx).astype(int) % 3) != 0)   # the seam round the foot, in dashes
    pat = np.zeros((H, W), int); pat[stitch] = -1
    ln = light(c, 44.0 if not c.side else 48.0, 34.0, 15, 10)
    out.append(part('hat_crown', crown & ~bv, 'h2_hat', ln, HAT_Z, pat))
    bp = brim_parts(c, bv, HAT_Z + 0.5, 'h2_hat2b', 'h2_hatd', ly=34.0)
    br = bp[0]; d = ndi.distance_transform_cdt(br.mask | bp[1].mask | (bp[2].mask if len(bp) > 2 else False), metric='taxicab')
    rings = br.mask & ((d == 3) | (d == 5)) & ((np.floor(hx).astype(int) % 3) != 1) & ~lit_rows(br.mask, 1)   # the brim's two stitched rings
    br.pattern = np.where(rings, -1, br.pattern)
    return dark_bottom(out + bp)

BOATER = dict(hw0=12.8, hw1=12.4, ytop=31.4, yb=38.6, R=16.4)   # (round 2: the crown SHALLOW, its top at 31.4 (2+ px over the hoe's blade from
# behind, the tool in front at the wind-ups as every low hat's), 7 px tall: round 1's 13 px crown over a short side brim read as a box)   # the crown's half-width at its foot and top, its flat top (from behind 25.4:
# it covers the hoe's blade, the axe's head at N3 over it), the brim's root row, the brim's reach front on
BOATER_BAND = 3.2   # the ribbon's height (a boater's wide band; round 2 on the shallow crown 3.2, round 1's 5.4)
BOATER_SIDE_L = 17.2   # (round 1's scan: the flat brim at rows ~41 sits beside the axe's and pick's heads at their leads; 17 and 16 left 0-1 px)
BOATER_SIDE_X = (42.2, 63.4)   # side on the crown's front and back columns (round 2, the critic: side on round 1 read as a box, 30 long against 39
# front on. Its front tip can come no further than column 35.6 (the axe's and pick's heads at their leads fill to 33 on the brim's rows), so the
# crown sits 2 px further back on the head and 3.4 px narrower, and the brim reaches 17.2 either side of it: 34 long against the front's 33)
BOATER_SIDE_DIP = (0.4, 0.4)   # side on the brim's front and back dips (the lock polish, the critic's ragged, bitten edge: round 2's 0.8 in front
# against the lens's own curve laid its bottom on a row boundary, so the near-black bottom and the lit line over it stepped down and up again
# for 8 px; even, the bottom is one row and the line one unbroken row over it)
BOATER_TOP_S = 2.8   # side on the lit top's depth under the crown's top (the lock polish, the critic: in the reach the crown's back corner stood a
# pixel proud: at round 2's 1.8 the top's lit row was the inner contour side on, so only in the pitched frames did a lit block show, at the back
# corner; at 2.8 one lit row runs along the whole top, as front on)
BOATER_BACK_CORNER = (0.2, 0.0, 0.3)   # side on the crown's back top corner: in from the back, down from the top; the back's top (the lock polish:
# a crisper corner, so in the reach's deepest frame the slanted top steps 7, 7, 6 px to the back (round 2's 0.6/1.0: 7, 7, 5, the short run at
# the corner standing up); a rounder corner left a 2 px bump there)
BOATER_FRONT = dict(depth=4.6, curl=1.0, dip=1.4, curl_p=2.0, thick=1.3)   # front and back: the brim's top surface (round 2: R 16.4, 33 across,
# its top surface deeper so the front lip reads; the crown 2 px narrower each side)
def boater(c):
    """a straw boater: a flat-topped straight crown, its top surface lit, a wide ribbon band in the second colour, a stiff flat brim; the
    straw's weave as quiet dashes, the brim's under edge a dark line (the pale straw's night edge)"""
    T = BOATER; out = []
    if c.side:
        x0, x1 = BOATER_SIDE_X; xc = (x0 + x1) / 2.0; L = BOATER_SIDE_L; yc0 = T['yb'] + 1.8
        brim, cl = brim_side(c, xc, L, yc0, lambda u: BOATER_SIDE_DIP[0] * u ** 2.0, lambda u: BOATER_SIDE_DIP[1] * u ** 2.0, depth=1.5, thick=1.3,
                             bow=(x0, bow_share(c)) if bowed(c) else None)
        bk = BOATER_BACK_CORNER; crown = c.poly([(x0, yc0 + 0.6), (x0 - 0.2, T['ytop'] + 1.0), (x0 + 0.6, T['ytop']), (x1 - bk[0], T['ytop'] + bk[1]), (x1 + 0.2, T['ytop'] + bk[2]), (x1, yc0 + 0.6)])
        topm = crown & c.above(T['ytop'] + BOATER_TOP_S)
        bv = side_visible(c, brim, cl, crown, xc, L)
    else:
        R = T['R']; yt = T['yb'] + 0.6
        brim, cl = brim_front(c, R, yt, **BOATER_FRONT)
        crown = c.poly([(48 - T['hw0'], yt + 1.6), (48 - T['hw1'], T['ytop'] + 1.6), (48 - T['hw1'] + 0.8, T['ytop']), (48 + T['hw1'] - 0.8, T['ytop']),
                        (48 + T['hw1'], T['ytop'] + 1.6), (48 + T['hw0'], yt + 1.6)]) & over_bottom(brim)
        topm = crown & c.above(T['ytop'] + 2.4)
        bv = near_half(c, brim, cl, R=R) | (brim & ~crown)
    band = crown & c.below(T['yb'] - BOATER_BAND + (1.6 if c.side else 0.6)) & ~bv & ~topm
    side_ = crown & ~band & ~topm & ~bv
    hx, hy = hspace(c)
    wv = side_ & ((np.floor(hy).astype(int) % 3) == 0) & ((np.floor(hx).astype(int) + np.floor(hy).astype(int)) % 5 != 0)   # the plait's rows
    pat = np.zeros((H, W), int); pat[wv] = -1
    ln = light(c, 42.0 if not c.side else 46.0, 35.0, 14, 12)   # (round 2: on the shallow crown the straw at its own value, not in shade)
    out += [part('hat_crown', side_, 'h2_hat', ln, HAT_Z, pat), part('hat_top', topm & ~bv, 'h2_hatl', light(c, 44.0, 22.0, 16, 4, 0.5), HAT_Z + 0.05, None),
            part('hat_band', band, 'h2_hat2', ln, HAT_Z + 0.1, np.where(lit_rows(band, 1), 1, 0), contour=0)]
    bp = brim_parts(c, bv, HAT_Z + 0.5, BOATER_LINE[0], BOATER_LINE[1], ly=33.0)
    br = bp[0]; rg = br.mask & ((np.floor(hx).astype(int) + 2 * np.floor(hy).astype(int)) % 4 == 0) & ~lit_rows(br.mask, 1) & (br.pattern > 0)
    br.pattern = np.where(rg, 0, br.pattern)   # (the brim's plait: a px a step down in every fourth)
    return dark_bottom(out + bp)

FEDORA_CROWN_S = [(40.2, 41.6), (40.4, 37.6), (41.4, 33.6), (43.4, 30.8), (46.0, 29.8), (49.4, 30.8), (52.6, 29.4), (56.6, 28.0), (60.0, 27.8),
                  (62.2, 29.4), (63.4, 33.8), (63.8, 41.6)]   # side on: the pinched front lower, the crease's dip along the top, the back tallest
FEDORA_SIDE = dict(L=17.5, yc0=41.4, dip=6.0, flip=2.6)   # the snap brim: down in front, up behind
FEDORA_F = dict(R=16.6, yt=37.0, depth=4.6, curl=1.2, dip=3.6, curl_p=1.8)   # (the lock: R 16.6, so the side on brim (34) is the longer view; round 1's 19 gave 37)
FEDORA_BACK_TOP = 25.4   # from behind its top level (covering the hoe's blade, the axe's head at N3 over it)
FEDORA_BOW = 1   # the ribbon's bow on the wearer's left
FEDORA_BIND = 'h2_hat2l'
def fedora(c):
    """a fedora: a teardrop crown (a crease down the top, two pinches at the front), a ribbon band in the second colour with a flat bow on the
    wearer's left, a snap brim (down in front, up behind)"""
    out = []; hx, hy = hspace(c)
    if c.side:
        crown = c.poly(FEDORA_CROWN_S); xc = crown_mid(FEDORA_CROWN_S); K = FEDORA_SIDE
        brim, cl = brim_side(c, xc, K['L'], K['yc0'], lambda u: K['dip'] * u ** 1.6, lambda u: -K['flip'] * u ** 2.0,
                             bow=(min(p[0] for p in FEDORA_CROWN_S), bow_share(c)) if bowed(c) else None)
        bv = side_visible(c, brim, cl, crown, xc, K['L'])
        band = crown & c.below(37.4) & ~bv
        pat = np.zeros((H, W), int)
        pat[c.poly([(46.8, 31.4), (59.4, 29.2), (59.2, 30.6), (47.0, 32.8)]) & crown] = -1   # the crease along the top
        pat[c.poly([(42.4, 33.6), (44.4, 31.2), (46.0, 32.2), (44.2, 35.0)]) & crown] = -1   # the front pinch
        bowm = (c.poly([(55.0, 37.2), (59.6, 36.2), (60.4, 39.0), (59.6, 41.6), (55.0, 40.6)]) & crown) if c.fac == 'W' else np.zeros((H, W), bool)   # (the wearer's left shows
        # facing W: STANDARD 7; round 1 drew it facing E, the critic's side-of-wearer finding)
    else:
        back = c.fac == 'N'; B = FEDORA_F; yt = B['yt']
        brim, cl = brim_front(c, **B)
        if back:
            t = FEDORA_BACK_TOP
            crown = c.poly([(48 - 14.0, yt + 5.0), (48 - 13.8, yt + 0.4), (48 - 12.6, yt - 4.6), (48 - 10.0, t + 2.6), (48 - 6.0, t + 0.2), (48, t),
                            (48 + 6.0, t + 0.2), (48 + 10.0, t + 2.6), (48 + 12.6, yt - 4.6), (48 + 13.8, yt + 0.4), (48 + 14.0, yt + 5.0)])
        else:
            crown = c.poly([(48 - 14.0, yt + 5.0), (48 - 13.8, yt + 0.4), (48 - 12.8, yt - 4.4), (48 - 10.6, yt - 7.8), (48 - 7.6, yt - 9.6), (48 - 4.2, yt - 10.0),
                            (48 - 1.6, yt - 8.6), (48, yt - 7.8), (48 + 1.6, yt - 8.6), (48 + 4.2, yt - 10.0), (48 + 7.6, yt - 9.6), (48 + 10.6, yt - 7.8),
                            (48 + 12.8, yt - 4.4), (48 + 13.8, yt + 0.4), (48 + 14.0, yt + 5.0)])
        crown &= over_bottom(brim)
        bv = near_half(c, brim, cl, R=B['R']) | (brim & ~crown)
        band = crown & c.below(yt - 2.8) & ~bv
        pat = np.zeros((H, W), int)
        if not back:   # the two pinches, a dark stroke each from under the notch down and out, the felt beside them lit on the left
            for sg in (-1, 1): pat[c.poly([(48 + sg * 1.0, yt - 7.2), (48 + sg * 2.4, yt - 7.6), (48 + sg * 5.6, yt - 3.6), (48 + sg * 4.2, yt - 3.2)]) & crown & ~band] = -1
            pat[c.poly([(48 - 2.8, yt - 8.4), (48 - 3.8, yt - 8.8), (48 - 6.8, yt - 4.4), (48 - 5.8, yt - 3.8)]) & crown & (pat == 0) & ~band] = 1
        else: pat[c.poly([(46.8, t + 1.6), (49.2, t + 1.6), (49.0, t + 3.0), (47.0, t + 3.0)]) & crown] = -1
        bx = 48.0 + FEDORA_BOW * (8.6 if not back else -8.6)
        bowm = c.poly([(bx - 2.2, yt - 3.0), (bx + 2.2, yt - 3.4), (bx + 2.6, yt - 0.6), (bx - 2.2, yt - 0.2)]) & crown & ~bv
    ln = light(c, 44.0 if not c.side else 48.0, 31.0, 15, 11)
    out += [part('hat_crown', crown & ~band & ~bv, 'h2_hat', ln, HAT_Z, pat), part('hat_band', band & ~bowm, 'h2_hat2', ln, HAT_Z + 0.1, None, contour=0),
            part('hat_bow', bowm, 'h2_hat2', ln, HAT_Z + 0.15, np.where(lit_rows(bowm, 1), 1, 0), contour=1)]
    return dark_bottom(out + brim_parts(c, bv, HAT_Z + 0.5, FEDORA_BIND, 'h2_hatd', ly=32.0))   # (the binding in the ribbon's colour: the night's lit edge)

BOWLER = dict(hw=13.4, top=25.6, yb=38.4, R=14.2)   # the dome's half-width at its foot, its top (from behind 25.6: it covers the hoe's blade, the
# axe's head at N3 over it), the brim's root row, the brim's reach front on (curled at the sides)
BOWLER_SIDE_L = 15.4   # (the lock, the critic: the side on brim the LONGER view, as a real round brim's: round 1's 27 against 33 front on; the
# front narrowed to R 14.2 with the curl 3.0 (side 29 against front 27), the side lengthened to the most that keeps 2 px off the axe's and pick's heads at their leads)
def bowler(c):
    """a bowler: a round hard dome with one crisp crescent of sheen on its lit shoulder, a narrow band in the second colour, a short brim
    curled up at the sides (side on: at the front and back)"""
    T = BOWLER; out = []
    if c.side:
        x0, x1 = 39.0, 63.2; xc = (x0 + x1) / 2.0; yc0 = T['yb'] + 1.8; L = BOWLER_SIDE_L
        brim, cl = brim_side(c, xc, L, yc0, lambda u: -1.8 * u ** 2.4, lambda u: -2.0 * u ** 2.4, depth=1.5)
        pts = [(xc + (x1 - xc) * math.cos(a), yc0 + 0.4 - (yc0 + 0.4 - T['top']) * math.sin(a) ** 0.8) for a in np.linspace(0, math.pi, 25)]
        crown = c.poly(pts)
        bv = side_visible(c, brim, cl, crown, xc, L)
    else:
        R = T['R']; yt = T['yb'] + 0.6
        brim, cl = brim_front(c, R, yt, depth=2.6, curl=3.0, dip=1.4, curl_p=2.6)
        pts = [(48 + T['hw'] * math.cos(a), yt + 1.4 - (yt + 1.4 - T['top']) * math.sin(a) ** 0.8) for a in np.linspace(0, math.pi, 25)]
        crown = c.poly(pts) & over_bottom(brim)
        bv = near_half(c, brim, cl, R=R) | (brim & ~crown)
    band = crown & c.below(T['yb'] - 2.6 + (1.2 if c.side else 0.0)) & ~bv
    hx, hy = hspace(c); cx_ = 51.1 if c.side else 48.0
    shine = crown & ~band & (((hx - (cx_ - 5.6)) / 3.0) ** 2 + ((hy - (T['top'] + 4.0)) / 1.6) ** 2 < 1.0) & ~lit_rows(crown, 1)
    ln = light(c, 42.0 if not c.side else 46.0, 29.0, 14, 11)
    out += [part('hat_crown', crown & ~band & ~bv & ~shine, 'h2_hat', ln, HAT_Z), part('hat_shine', shine, 'h2_hatg', ln, HAT_Z + 0.05, None, contour=0),
            part('hat_band', band, 'h2_hat2', ln, HAT_Z + 0.1, np.where(lit_rows(band, 1), 1, 0), contour=0)]
    return dark_bottom(out + brim_parts(c, bv, HAT_Z + 0.5, 'h2_hat2g', 'h2_hatd', ly=31.0, under=False))

ALPINE_CROWN_F = [(48 - 13.4, 42.4), (48 - 12.9, 37.6), (48 - 11.0, 32.6), (48 - 8.2, 28.2), (48 - 5.6, 25.4), (48 - 3.4, 24.2), (48 - 1.6, 25.0),
                  (48, 26.6), (48 + 1.6, 25.0), (48 + 3.4, 24.2), (48 + 5.6, 25.4), (48 + 8.2, 28.2), (48 + 11.0, 32.6), (48 + 12.9, 37.6), (48 + 13.4, 42.4)]
# (round 2, the critic: round 1's crown read as the fedora's) a TAPERED, PINCHED crown: the top 7 px across between two pinched corners, a V
# notch where the crease ends, the sides drawn in from the foot
ALPINE_CROWN_N = [(48 - 13.4, 42.4), (48 - 12.9, 37.6), (48 - 11.2, 32.8), (48 - 8.8, 28.8), (48 - 6.8, 26.2), (48 - 4.6, 24.8), (48 - 2.0, 24.2),
                  (48, 24.4), (48 + 2.0, 24.2), (48 + 4.6, 24.8), (48 + 6.8, 26.2), (48 + 8.8, 28.8), (48 + 11.2, 32.8), (48 + 12.9, 37.6), (48 + 13.4, 42.4)]
# (from behind tapered to a ridge, the crease's dip at its middle: it covers the hoe's blade at rows 26-28 over head columns 42-53, its top
# over 41-51 at 24.2-24.8, so the axe's head at N3 shows over it)
ALPINE_CROWN_S = [(40.8, 41.6), (41.0, 37.0), (42.6, 32.2), (44.6, 28.8), (47.4, 26.8), (50.0, 26.6), (52.4, 28.0), (55.4, 25.6), (58.2, 24.6),
                  (60.2, 25.8), (61.6, 30.6), (62.8, 36.4), (63.2, 41.6)]   # side on tapered to a narrow top, the front lower, the crease's dip, the back tallest
ALPINE_UP = dict(front=7.0, back=5.2)   # (round 2) the brim turned UP at the back: front on its far half rises this much over its flat place at
# the middle, beside the crown (two wings rising behind its sides); from behind the near half is the turned-up brim, a cuff up the crown's back
ALPINE_BIND = 'h2_hat2l'
ALPINE_UPBIND = 'h2_hatl'   # (batch 3's lock polish, the critic: front on the cord-coloured binding ran round the crown like a ring, the near half's
# under edge and the turned-up far half's top edge) the far half's edge lit in the felt's own light step: the ring broken, the cord colour only
# at the near edge (the night's lit edge at the hair)
ALPINE_FEATHER_MAT = 'h2_hat2l'   # (the lock polish, the critic: the dark red feather melted into the band) the feather at the second colour's light
ALPINE_TWIST_LIT = 0              # step held, the band's twist calmed to its base and deep steps: two steps apart where it tucks in
ALPINE_F = dict(R=16.8, yt=37.6, depth=3.6, curl=2.0, dip=2.2, curl_p=2.0)   # (round 2: R 16.8, 34 across: side on the longer view)
ALPINE_SIDE = dict(L=17.2, yc0=41.2, dip=5.6, flip=6.4)   # down in front, flipped up behind (round 2: L 17.2 with the front pulled down 5.6,
# the cowboy's way, 2+ px clear of every haft side on (scanned: 16.4/4.4, 16.8/5.0, 17.2/5.6 and 6.4 all clear); the back flipped up 6.4, round 1's 3.4)
ALPINE_FEATHER = {'S': [(60.4, 36.2), (62.4, 33.0), (65.4, 27.6), (67.0, 25.6), (66.2, 28.4), (63.8, 33.4), (61.8, 36.8)],
                  'N': [(35.6, 36.2), (33.6, 33.0), (30.6, 27.6), (29.0, 25.6), (29.8, 28.4), (32.2, 33.4), (34.2, 36.8)],
                  'W': [(58.0, 37.4), (60.0, 33.4), (63.6, 27.0), (66.2, 24.0), (65.4, 27.6), (62.2, 33.6), (60.0, 37.8)]}   # (the wearer's left: front on the screen's right,
# from behind its left (off the raised tools' columns, FREE_X), side on it shows facing W (STANDARD 7: facing W shows the wearer's left; round 1
# drew it facing E, the critic's blocking side-of-wearer finding); drawn in the band's colour, its rib a step up)
ALPINE_FEATHER_W = 1.5   # (the lock polish) the feather widened this much: 2 px wide it was all outline (the second colour's near-black red), so no
# step of its own showed beside the band's; 3-4 px wide its middle shows at the light step, a rib from its foot to its tip (1.0 left the top dark front on)
def widen(pts, d):
    """a thin strip's polygon (one edge base to tip, the tip at index 3, the other edge back) widened by d: its second edge moved out, the
    tip half as far"""
    if not d: return pts
    P = [np.array(p, float) for p in pts]; ax = P[3] - P[0]; ax /= np.linalg.norm(ax); nv = np.array([-ax[1], ax[0]])
    if np.dot(P[5] - P[1], nv) < 0: nv = -nv
    return [tuple(q + (d * nv if k > 3 else 0.5 * d * nv if k == 3 else 0)) for k, q in enumerate(P)]
ALPINE_FEATHER_R1 = dict(ALPINE_FEATHER); ALPINE_FEATHER_R1['E'] = ALPINE_FEATHER_R1.pop('W')   # (round 1's, facing E: the wearer-side can-fail)
def alpine(c, feather=None):
    """an alpine hat: a tapered felt crown with a crease, a twisted cord band in the second colour with a feather tucked in on the wearer's
    left, a short brim turned down in front and up behind"""
    out = []; hx, hy = hspace(c)
    if c.side:
        crown = c.poly(ALPINE_CROWN_S); xc = crown_mid(ALPINE_CROWN_S); K = ALPINE_SIDE
        brim, cl = brim_side(c, xc, K['L'], K['yc0'], lambda u: K['dip'] * u ** 1.6, lambda u: -K['flip'] * u ** 1.8,
                             bow=(min(p[0] for p in ALPINE_CROWN_S), bow_share(c)) if bowed(c) else None)
        bv = side_visible(c, brim, cl, crown, xc, K['L'])
        band = crown & c.below(38.6) & ~bv
        pat = np.zeros((H, W), int); pat[c.poly([(48.4, 28.8), (59.6, 27.0), (59.4, 28.4), (48.6, 30.2)]) & crown] = -1
        up = np.zeros((H, W), bool); upedge = up
    else:
        back = c.fac == 'N'; B = ALPINE_F; yt = B['yt']; R = B['R']
        brim, cl = brim_front(c, **B)
        crown = c.poly(ALPINE_CROWN_N if back else ALPINE_CROWN_F) & over_bottom(brim)
        hb = lambda x: 0.3 + B['depth'] * math.sqrt(max(0.0, 1.0 - (x / R) ** 2)); xs = np.linspace(-R, R, 49)
        if not back:   # (round 2) the far half turned up: from its flat place (the crown's foot line) to its outer edge raised at the middle
            f = ALPINE_UP['front']
            up = c.poly([(48 + x, cl(x) + 0.4) for x in xs] + [(48 + x, cl(x) - hb(x) - f * math.sqrt(max(0.0, 1.0 - (x / R) ** 2))) for x in xs[::-1]])
            bv = near_half(c, brim, cl, R=R)
            up &= ~crown & ~bv; upedge = lit_rows(up, 1)
        else:   # from behind the near half IS the turned-up brim: its fold at the crown's foot, its outer edge raised up the crown's back
            f = ALPINE_UP['back']
            bv = c.poly([(48 + x, cl(x) + hb(x) * 0.35 + B.get('thick', 1.0)) for x in xs] + [(48 + x, cl(x) - f * math.sqrt(max(0.0, 1.0 - (x / R) ** 2)) - 0.6) for x in xs[::-1]])
            up = np.zeros((H, W), bool); upedge = lit_rows(bv, 1)   # (its outer edge, on top: the binding's lit row)
        band = crown & c.below(yt - 2.4) & ~bv
        pat = np.zeros((H, W), int)
        if not back:   # the pinch: the crease's V notch at the top, two dents from either side of it down and out, a lit ridge outside the left one
            for sg in (-1, 1): pat[c.poly([(48 + sg * 1.2, 26.4), (48 + sg * 2.6, 25.6), (48 + sg * 5.4, 31.8), (48 + sg * 4.0, 32.4)]) & crown] = -1
            pat[c.poly([(48 - 3.4, 25.0), (48 - 4.6, 24.8), (48 - 7.4, 31.0), (48 - 6.2, 31.6)]) & crown & (pat == 0)] = 1
    twist = band & ((np.floor(hx).astype(int) + np.floor(hy).astype(int)) % 3 == 0)   # the cord's twist
    bpat = np.zeros((H, W), int); bpat[twist] = -1; bpat[band & roll(twist, 1, 0) & ~twist] = ALPINE_TWIST_LIT
    FE = feather or ALPINE_FEATHER; fk = c.fac if c.fac in FE else None
    fth = (c.poly(widen(FE[fk], ALPINE_FEATHER_W)) & ~(crown & ~band if fk == 'N' else np.zeros((H, W), bool))) if fk else np.zeros((H, W), bool)
    fpat = np.zeros((H, W), int); fpat[fth & roll(fth, -1, 0) & roll(fth, 1, 0)] = 1   # its rib
    ln = light(c, 44.0 if not c.side else 48.0, 31.0, 15, 11)
    out += [part('hat_crown', crown & ~band & ~bv, 'h2_hat', ln, HAT_Z, pat), part('hat_band', band, 'h2_hat2', ln, HAT_Z + 0.1, bpat, contour=0)]
    if fth.any(): out.append(part('hat_feather', fth, ALPINE_FEATHER_MAT, light(c, 60.0, 26.0, 8, 10, 0.6), HAT_Z + (0.2 if fk != 'N' else -0.3), fpat, contour=2))
    if up.any():   # (round 2) front on the turned-up back brim beside the crown, a step into the crown's shade, its outer edge bound
        out += [part('hat_brimup', up & ~upedge, 'h2_hat', light(c, 48.0, 36.0, 20, 8, 0.5), HAT_Z - 0.2, None),
                part('hat_upbind', upedge & up, ALPINE_UPBIND, light(c, 48.0, 36.0, 20, 8, 0.5), HAT_Z - 0.19, None, contour=0)]
    bp = brim_parts(c, bv, HAT_Z + 0.5, ALPINE_BIND, 'h2_hatd', ly=32.0)
    if c.fac == 'N' and not c.side:   # from behind the cuff's outer edge on top takes the binding too
        bp[1].mask = bp[1].mask | (upedge & bv); bp[0].mask = bp[0].mask & ~upedge
    return dark_bottom(out + bp)   # (the binding in the cord's colour: the night's lit edge)

TRICORN_LINE = 'h2_met'   # the walls' under-line in the braid's metal: lit in the black and in the palest dye (the felt's light step
# broke night-hair in the black, its deep step parted nothing in the pale dye: 237 px; the metal 161)
TRICORN_F = dict(l=(27.6, 35.0), r=(68.4, 35.0), top=29.6, front=(48.0, 45.4), crown=27.6)   # front on: the side corners, the upturned walls'
# top edge, the front point, the crown peeking over them
TRICORN_N = dict(l=(27.2, 24.0), r=(68.8, 24.0), top=25.6, foot=40.4)   # (the back corners the highest points, off the raised tools' columns 36-55)   # from behind the back wall (its top covering the hoe's blade, the axe's head at N3 over it)
TRICORN_S = dict(front=(35.6, 43.0), back=(66.6, 26.6), crown=28.0, foot=44.6)   # (the lock: the back corner in from 69.0, so the walls are centred
# on the head side on within 2 px: the front point stays clear of the hafts)   # side on: the front point, the back
# corner, the side wall's top edge from the point to the corner, the crown peeking over it
def tricorn(c):
    """a tricorn: the brim cocked up on three sides into walls round a low crown, a point at the front and at each back corner; a braid in
    metal along the walls' top edge (the night's lit edge), a cockade on the wearer's left"""
    out = []; hx, hy = hspace(c)
    if c.side:
        T = TRICORN_S; fx, fy = T['front']; bx, by = T['back']
        wall = c.poly([(fx, fy), (fx + 2.4, fy - 2.8), (44.0, 36.4), (52.0, 33.6), (60.0, 31.0), (66.0, 28.2), (bx, by), (bx - 0.6, by + 2.0),
                       (65.6, 34.0), (64.0, 40.0), (54.0, T['foot'] - 0.6), (42.0, T['foot']), (fx + 1.4, fy + 1.2)])
        crown = c.poly([(41.0, 38.0), (42.4, 31.6), (46.0, T['crown'] + 0.4), (52.0, T['crown']), (58.0, T['crown'] + 0.6), (61.6, 30.6), (63.0, 34.0)]) & ~wall
        topedge = wall & ~roll(wall, 0, 1) | (wall & ~roll(wall, 0, 2) & ~roll(wall, 1, 1))
        lit = np.zeros((H, W), bool); shade = wall & (hy > T['foot'] - 3.6)
        cock = (c.poly([(58.4, 33.0), (61.6, 32.6), (62.0, 35.6), (58.8, 36.0)]) & wall) if c.fac == 'W' else np.zeros((H, W), bool)   # (the wearer's left
        # shows facing W; round 1 drew it facing E)
    elif c.fac == 'S':
        T = TRICORN_F; (lx, ly), (rx, ry), (fx, fy) = T['l'], T['r'], T['front']
        wall = c.poly([(lx, ly), (lx + 2.4, ly - 2.6), (38.0, T['top'] + 0.6), (44.0, T['top'] + 2.6), (48.0, T['top'] + 4.6), (52.0, T['top'] + 2.6),
                       (58.0, T['top'] + 0.6), (rx - 2.4, ry - 2.6), (rx, ry), (rx - 1.4, ry + 1.6), (58.0, 40.6), (fx + 1.2, fy - 0.6), (fx, fy),
                       (fx - 1.2, fy - 0.6), (38.0, 40.6), (lx + 1.4, ly + 1.6)])
        crown = c.poly([(37.0, 36.0), (38.4, 30.6), (42.0, T['crown'] + 0.4), (48.0, T['crown']), (54.0, T['crown'] + 0.4), (57.6, 30.6), (59.0, 36.0)]) & ~wall
        topedge = wall & ~roll(wall, 0, 1)
        lit = wall & (hx < 48.0); shade = wall & (hx > 48.0) & ~(lit_rows(wall, 2))
        cock = c.poly([(56.6, 34.6), (60.0, 34.2), (60.4, 37.4), (57.0, 37.8)]) & wall   # (the wearer's left: the screen's right)
    else:
        T = TRICORN_N; (lx, ly), (rx, ry) = T['l'], T['r']
        wall = c.poly([(lx, ly), (34.0, T['top'] - 0.4), (42.0, T['top']), (48.0, T['top'] + 0.2), (54.0, T['top']), (62.0, T['top'] - 0.4), (rx, ry),
                       (rx - 0.6, ry + 2.4), (66.0, 31.0), (63.0, 37.4), (56.0, T['foot'] - 0.4), (48.0, T['foot']), (40.0, T['foot'] - 0.4), (33.0, 37.4),
                       (30.0, 31.0), (lx + 0.6, ly + 2.4)])
        crown = np.zeros((H, W), bool)
        topedge = wall & ~roll(wall, 0, 1)
        lit = wall & (hx < 40.0) & ~topedge; shade = wall & (hx > 58.0)
        cock = c.poly([(36.0, 31.6), (39.4, 31.2), (39.8, 34.4), (36.4, 34.8)]) & wall   # (the wearer's left: from behind the screen's left)
    braid = (topedge | (roll(topedge, 0, 1) & wall)) & ~cock   # (the top edge's row is the outline: the braid shows on the row under it)
    wline = under_edge(wall) & ~braid & ~cock & ~roll(braid, 0, 1)   # (round 1: the walls' under edge a px in from the outline, lit: in the
    # maker's palest colour by moonlight the walls met the shaded hair with only their outline between, 211 px unparted)
    pat = np.zeros((H, W), int); pat[lit & ~braid] = 1; pat[shade & ~braid] = -1
    ln = light(c, 44.0 if not c.side else 48.0, 32.0, 16, 10)
    out += [part('hat_crown', crown, 'h2_hat', light(c, 46.0, 26.0, 10, 6, 0.6), HAT_Z - 0.1),
            part('hat_wall', wall & ~braid & ~cock & ~wline, 'h2_hat', ln, HAT_Z, pat), part('hat_wline', wline, TRICORN_LINE, ln, HAT_Z + 0.02, None, contour=0),
            part('hat_braid', braid, 'h2_met', ln, HAT_Z + 0.05, np.where(lit_rows(braid, 1), 1, 0), contour=0),
            part('hat_cockade', cock, 'h2_hat', ln, HAT_Z + 0.08, np.where(lit_rows(cock, 1), 1, -1), contour=1)]
    return out

# ---- batch 4: the helmets (hard hat, miner's helmet), the head coverings (hood, sack hood, balaclava), the earmuffs and the deerstalker
MUFF_BREAK = ('earmuffs',)   # (round 3b) sprite(): the muffs' ring broken at the lumps' crests off the skin
NO_CUT = ('earmuffs',)   # (batch 4) no hair cut: its item has no hairCut flag (the composer cuts by any #ff00ff it finds), the band and the muffs
# lie over the hair
COVER = ('hood', 'sackhood', 'balaclava')   # (batch 4, the hair-under rule for the coverings) the covering gathers ALL the hair in, today's art's
# rule: every px of the cell the covering does not draw is the composer's cut, so no hair and no beard shows anywhere (nothing pokes out past
# its edge, through an opening or below it); its openings (the face, the eye holes) show the base's face through the cut
def head_cover(c, m, rows=(44.0, 200.0)):
    """(batch 4) a covering over the face: its mask with the bare head's own silhouette and the ears added under row rows[0] (head space), so
    no px of the face's outline (the nose, the lips, the chin side on; the ears front on) shows past the covering's edge"""
    hd = np.zeros((H, W), bool)
    for p in c.F.parts:
        if p.name in ('head', 'ear'): hd |= p.mask
    hx, hy = hspace(c)
    return m | (ndi.binary_dilation(hd, iterations=1) & (hy >= rows[0]) & (hy <= rows[1]))
def dome(c, pts, mirror=True):
    """a closed outline from half a profile (front on: the screen's left half, x < 48, top to foot, mirrored about 48)"""
    if not mirror: return c.poly(pts)
    return c.poly(pts + [(96.0 - x, y) for x, y in pts[::-1]])

HARD_BIND = 'h2_hatl'
HARD_UNDER = False   # the brim's dark under-line (the cowboy's) between the lit binding and the near-black bottom row
HARD_LINE = False   # (round 2 tried: the empty line moved the unparted px to the axe's wind-up S2, 9 px; without it 3 px at the rim's tips W0, 1 at axe S2)
HARD_F = [(48 - 14.4, 42.6), (48 - 14.2, 38.4), (48 - 13.4, 33.8), (48 - 11.8, 29.8), (48 - 9.2, 27.0), (48 - 6.6, 25.8), (48 - 3.0, 25.2), (48, 25.0)]
# front and back (half, mirrored): a dome flattened on top (from behind it covers the hoe's blade at rows 26-28 over head columns 42-53, its
# top over 41-51 at 25.0-25.9: the axe's head at N3 shows over it)
HARD_S = [(38.8, 43.0), (39.0, 38.6), (40.2, 33.6), (42.6, 29.6), (46.2, 27.0), (50.6, 25.8), (55.6, 25.8), (59.6, 27.4), (62.6, 30.6),
          (64.2, 35.4), (64.6, 43.0)]   # side on
HARD_BRIM = dict(R=15.4, yt=41.6, depth=3.2, curl=0.4, dip=2.6, curl_p=2.2, thick=1.2)   # front on: a narrow rim, the front peak deeper
# (round 2: dip 2.6, round 1's 2.2: at the axe's wind-up S2 the blade's lower corner lay over the rim's lit row at its middle and left the
# near-black px under it beside the shaded fringe, 1 px unparted; a px deeper the lit row shows under the corner)
HARD_SIDE = dict(L=15.4, yc0=43.0, dip=1.6, flip=0.8)   # side on: the peak's tip at column 36.3 (the axe's and pick's heads at their leads fill
# to 33 on its rows), the back rim as long
HARD_LX_S = {'W': 53.0, 'E': 48.0}   # (round 2, the bucket's lesson) side on the dome's light centre (head column) at one place on the screen facing W
# and E: at 48 in both, W's mirror put its centre 5 px further toward the front and the dome showed a third less lit plastic, its median by
# moonlight on the step boundary (0.134, 2 px from 0.192), so the near-black rim tips (0.06) sat 0.074 from it and parted nothing (3 px a frame)
def helmet_shell(c, F, S, brim, side):
    """a helmet's shell and its rim: (crown, brim mask, brim's visible part)"""
    if c.side:
        crown = c.poly(S); xc = crown_mid(S)
        bm, cl = brim_side(c, xc, side['L'], side['yc0'], lambda u: side['dip'] * u ** 2.0, lambda u: -side['flip'] * u ** 2.0, depth=1.4, thick=1.2,
                           bow=(min(p[0] for p in S), bow_share(c)) if bowed(c) else None)
        bv = side_visible(c, bm, cl, crown, xc, side['L'])
    else:
        bm, cl = brim_front(c, **brim); crown = dome(c, F) & over_bottom(bm)
        bv = near_half(c, bm, cl, R=brim['R']) | (bm & ~crown)
    return crown, bv
def hardhat(c):
    """a hard hat: a smooth dome flattened on top with a raised ridge from front to back, a narrow rim all round with a short front peak; one
    hard plastic, its rim's under edge lit (the night's edge) over the near-black bottom row"""
    crown, bv = helmet_shell(c, HARD_F, HARD_S, HARD_BRIM, HARD_SIDE); hx, hy = hspace(c)
    pat = np.zeros((H, W), int)
    if c.side:   # the ridge along the top: its lit crest (the top rows) and the shadow under it from front to back
        pat[crown & ~roll(crown, 0, 2) & ~roll(crown, 0, 1) & (hx > 42.0) & (hx < 62.0)] = 1
        pat[crown & (np.abs(hy - (26.0 + 0.10 * np.abs(hx - 53.0) ** 1.35 + 2.6)) < 0.55) & (hx > 43.0) & (hx < 61.0)] = -1
    else:   # the ridge up the middle: a lit strip on its left, its shadow on its right
        pat[crown & (hx >= 46.2) & (hx < 48.4) & (hy < 40.0)] = 1
        pat[crown & (hx >= 48.4) & (hx < 49.6) & (hy < 40.0) & (hy > 26.4)] = -1
    ln = light(c, 44.0 if not c.side else HARD_LX_S[c.fac], 35.0, 15, 11)
    out = [part('hat_crown', crown & ~bv, 'h2_hat', ln, HAT_Z, pat)]
    bp = brim_parts(c, bv, HAT_Z + 0.5, HARD_BIND, 'h2_hatd', ly=33.0, under=HARD_UNDER)
    if HARD_LINE: bp.append(part('hat_line', np.zeros((H, W), bool), HARD_BIND, bp[0].normal, HAT_Z + 0.51, None, contour=0))   # (round 2, the bucket's way: an empty
    # line in the binding's material, so line_fix gives the lit binding's colour to the upper of two near-black px and (ENDS_FIX) to the inner px
    # where the bold outline doubles the rim's tips: there the outline met the hair with no lit px in from it, 1-3 px a frame)
    return dark_bottom(out + bp)

MINER_BIND = 'h2_met'   # (round 2, the caps' lesson) the rim's under edge in the lamp's metal, held at its light step: the dark green dome and its
# dark band sit on the hair's value by moonlight (night-hair 0%), and the felt's own light step is too dark to part them
MINER_F = [(48 - 14.6, 42.4), (48 - 14.4, 37.8), (48 - 13.4, 33.0), (48 - 11.4, 29.0), (48 - 8.6, 26.6), (48 - 5.4, 25.4), (48 - 2.4, 25.0), (48, 25.0)]
MINER_S = [(38.6, 42.6), (38.8, 38.0), (40.2, 33.0), (42.8, 29.2), (46.4, 26.8), (51.0, 25.6), (55.6, 25.8), (59.6, 27.4), (62.6, 30.6), (64.2, 35.4),
           (64.6, 42.6)]
MINER_BRIM = dict(R=15.4, yt=41.2, depth=2.6, curl=0.8, dip=1.6, curl_p=2.2, thick=1.1)
MINER_SIDE = dict(L=15.4, yc0=42.6, dip=1.2, flip=1.0)
MINER_LAMP = dict(front=(48.0, 35.0, 5.0, 4.6), side=(36.2, 44.6, 37.6, 2.6))   # (the lock polish, the coordinator: side on at 1x a grey spike at
# the dome's top) lowered to the brow, front on and side on; side on the barrel lies along the dome's lower front, tilted forward and down
# (MINER_TILT: its back end higher), its tip at 36.2 (the rod's power at 33: 2 px clear), the warm glass at the tip
MINER_TILT = 1.6   # (round 3b, the coordinator: at 1x the lamp read as a grey dot or a
# badge, side on a 1-2 px tab) front on the lamp's face: centre and radii (10 px across, 5 at 1x); side on a BARREL: its front face's column
# (36.2: the rod's power stands at 33 on every row, so its tip keeps 2 px off), its back (inside the dome), its middle row and half-height: on
# the dome's upper front, it stands 6-7 px forward of the dome (3 at 1x)
MINER_GLASS_R = 3.2   # front on the glass's radius inside the lit rim
def minerhat(c):
    """a miner's helmet: a round dome with a band in the second colour round its foot holding a lamp at the front (a metal rim lit on its top
    left, a warm pale glass: lit glass, not a light), a short rim; side on the lamp's barrel stands forward off the dome, its glass face at the
    front; from behind the lamp's cable clip on the band"""
    crown, bv = helmet_shell(c, MINER_F, MINER_S, MINER_BRIM, MINER_SIDE); hx, hy = hspace(c)
    band = crown & ~bv & (hy > (37.4 if not c.side else 38.0))
    ln = light(c, 44.0 if not c.side else 48.0, 35.0, 15, 11)
    out = [part('hat_crown', crown & ~bv & ~band, 'h2_hat', ln, HAT_Z), part('hat_band', band, 'h2_hat2', ln, HAT_Z + 0.1, np.where(lit_rows(band, 1), 1, 0), contour=0)]
    if c.fac == 'S':
        x, y, rx, ry = MINER_LAMP['front']; gr = MINER_GLASS_R
        lamp = c.poly([(x + rx * math.cos(a), y + ry * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 33)])
        glass = c.poly([(x - 0.2 + gr * math.cos(a), y - 0.2 + gr * 0.96 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 29)])
        brk = c.poly([(x - 2.4, y + ry - 0.6), (x + 2.4, y + ry - 0.6), (x + 2.8, 38.4), (x - 2.8, 38.4)]) & ~lamp
        rim = lamp & ~glass; rim_lit = rim & ((hx - x) + (hy - y) < -0.6)   # the rim's top-left arc lit
        gl_hi = glass & ((hx - (x - 1.2)) ** 2 + (hy - (y - 1.2)) ** 2 < 1.7 ** 2)   # the glass's catch light, top left
        gl_lo = glass & ~ndi.binary_erosion(glass, iterations=1) & ((hx - x) + (hy - y) > 0.8)   # its lower-right edge a step down (the rim's shadow)
        out += [part('hat_lampbrk', brk, 'h2_met', ln, HAT_Z + 0.2, np.where(lit_rows(brk, 1), 1, 0), contour=1),
                part('hat_lamp', rim & ~rim_lit, 'h2_met', light(c, x, y, rx, ry, 0.6), HAT_Z + 0.3, None, contour=2),
                part('hat_lamplit', rim_lit, 'h2_metg', light(c, x, y, rx, ry, 0.6), HAT_Z + 0.31, None, contour=0),
                part('hat_glass', glass & ~gl_hi & ~gl_lo, 'h2_glass', light(c, x, y, gr, gr, 0.3), HAT_Z + 0.32, np.full((H, W), 1), contour=0),
                part('hat_glasslo', gl_lo, 'h2_glass', light(c, x, y, gr, gr, 0.3), HAT_Z + 0.33, np.full((H, W), -1), contour=0),
                part('hat_glasshi', gl_hi, 'h2_glass', light(c, x, y, gr, gr, 0.3), HAT_Z + 0.33, np.full((H, W), 3), contour=0)]
    elif c.side:
        x0, x1, yc, hh = MINER_LAMP['side']; tl = MINER_TILT
        bar = c.poly([(x0 + 2.2, yc - hh), (x1, yc - hh + 0.6 - tl), (x1, yc + hh - 0.6 - tl), (x0 + 2.2, yc + hh)])   # the barrel: metal, lit along its
        # top, tilted forward and down (its back end tl higher)
        bz = c.poly([(x0 + 1.5 + 1.5 * math.cos(a), yc + (hh + 1.0) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 25)])   # the bezel: the front face
        # a narrow ellipse (the face turned a touch toward the camera in the 3/4 view), a ring round the glass
        glass = c.poly([(x0 + 1.3 + 0.9 * math.cos(a), yc - 0.1 + (hh - 0.3) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 21)])
        body = bar & ~bz; top = body & lit_rows(body, 1); under = body & ~roll(body, 0, -1)
        ring = bz & ~glass; ring_lit = ring & (hy < yc + 0.6)
        brk = np.zeros((H, W), bool)   # (the lock polish: the lamp sits on the band at the brow, no bracket)
        out += [
                part('hat_lamp', bar | bz, 'h2_met', light(c, x0 + 3.0, yc - 1.0, 5, 3, 0.6), HAT_Z + 0.3, np.where(under, -1, 0), contour=2),
                part('hat_lamplit', (top | ring_lit) & ~glass, 'h2_metg', ln, HAT_Z + 0.31, None, contour=0),
                part('hat_glass', glass, 'h2_glass', ln, HAT_Z + 0.32, np.where(hy < yc, 2, 1), contour=0)]
    else:   # from behind: the cable's clip on the band
        clip = c.poly([(46.2, 37.0), (49.8, 37.0), (49.8, 41.2), (46.2, 41.2)]) & crown
        out.append(part('hat_clip', clip, 'h2_met', ln, HAT_Z + 0.2, np.where(lit_rows(clip, 1), 1, 0), contour=1))
    bp = brim_parts(c, bv, HAT_Z + 0.5, MINER_BIND, 'h2_hatd', ly=33.0, under=False)
    bp.append(part('hat_line', np.zeros((H, W), bool), MINER_BIND, bp[0].normal, HAT_Z + 0.51, None, contour=0))
    return dark_bottom(out + bp)

def lift(pts, k, y0=46.0, ytop=None):
    """(round 3b) a profile's top raised k px at its highest point, easing to 0 at row y0 (the T-pin: from behind the hoe's edge-on blade, head rows
    26-28 over columns 42-53, wholly hidden by a crown reaching row 26 there)"""
    ytop = min(y for _, y in pts) if ytop is None else ytop
    return [(x, y - k * min(1.0, max(0.0, (y0 - y) / (y0 - ytop)))) for x, y in pts]
HOOD_OUT_F = [(48 - 16.6, 80.2), (48 - 17.4, 76.0), (48 - 18.6, 70.0), (48 - 19.6, 62.0), (48 - 19.8, 54.0), (48 - 19.0, 46.0), (48 - 17.2, 39.6),
              (48 - 14.2, 35.0), (48 - 10.0, 32.2), (48 - 5.0, 31.4), (48, 31.4)]   # front and back (half): round over the head (its top at 31.4: 2+ px
# over the hoe's blade from behind; the tools drawn in front at the wind-ups, a low hat's way), over the ears, in under the jaw to the shoulders' tops
HOOD_BOT = [(48 + 16.6, 80.2), (48 + 10.0, 81.0), (48, 81.4), (48 - 10.0, 81.0), (48 - 16.6, 80.2)]
HOOD_OPEN_F = [(48 - 9.6, 44.6), (48 - 12.0, 47.8), (48 - 12.8, 53.6), (48 - 12.4, 61.4), (48 - 10.4, 67.6), (48 - 6.8, 72.0), (48, 73.6)]   # the face
# opening (half): from over the brows round the cheeks to under the chin
HOOD_S = [(39.6, 39.8), (41.0, 35.8), (44.0, 32.8), (49.0, 31.0), (55.0, 30.8), (60.4, 32.0), (64.0, 33.8), (66.8, 35.4), (67.0, 40.0), (66.8, 48.0),
          (66.4, 58.0), (65.0, 66.0), (63.0, 73.0), (61.6, 77.2), (59.0, 80.4), (52.0, 81.2), (45.4, 80.6), (44.4, 76.4), (44.0, 72.0), (42.4, 66.0),
          (40.4, 59.0), (39.0, 52.0), (38.8, 45.0)]   # side on: the front edge framing the face (forehead to under the chin), round over the head, the
# point at the back, down the nape to the shoulder's top
HOOD_S_HUG = [(39.6, 39.8), (41.0, 35.8), (44.0, 32.8), (49.0, 31.0), (55.0, 30.8), (60.4, 32.0), (64.0, 33.8), (66.0, 35.8), (66.2, 40.0),
              (66.0, 48.0), (65.6, 58.0), (64.6, 64.0), (62.6, 67.2), (59.2, 69.4), (55.0, 71.0), (50.4, 72.6), (46.6, 75.8), (45.4, 77.4),
              (44.4, 76.4), (44.0, 72.0), (42.4, 66.0), (40.4, 59.0), (39.0, 52.0), (38.8, 45.0)]   # (the coordinator's ruling 3: the strike clip's own
# shape side on) the back hugging the skull, its point dropped, its hem drawn up from the shoulder to the nape and slanting down to under the
# chin: at the wind-up the club rests on the shoulder right behind the neck (head columns 47-55 on rows 73-84), so the drape must stop there
HOOD_LIFT = 6.0   # (round 3b, the coordinator: from behind the hoe's edge-on blade stood on the top like a T-pin) the dome's top raised to row 25.4 in
# every facing (lift: a roomier hood), so from behind the blade at its wind-up is wholly hidden, and the axe's head at N3 still shows over it
HOOD_RIM = 2.2   # px: the hood's turned edge round the face, lit
HOOD_FOLDS_N = [((35.6, 63.4), (42.0, 66.2)), ((54.0, 66.2), (60.4, 63.4)), ((40.4, 67.6), (36.8, 79.4)), ((47.2, 69.0), (46.4, 80.2)),
                ((55.0, 67.6), (58.6, 79.4))]   # (round 3) from behind: the nape's crease (two arcs either side of the seam) and three folds below
# (round 3b: no longer drawn, HOOD_RIDGES_N and HOOD_NAPE_N replace it; HOOD_S_HUG above likewise unused since round 3: the record)
HOOD_RIDGES_N = [((41.4, 64.6), (34.8, 79.4), 2.8), ((46.0, 66.2), (43.8, 80.6), 2.4), ((51.4, 66.0), (53.6, 80.6), 2.4), ((55.2, 64.4), (61.2, 78.8), 2.0)]
# (round 3b, the coordinator: the folds barely showed on the dark first pick; drawn as 1 px lit edges they read as claw marks) from behind the
# drape's folds as RIDGES fanning from the nape to the hem: root, end (head space) and the ridge's widest (px, at 60% of its length,
# tapering to both ends), lit on the side toward the light (`HOOD_FOLD_LIT`), a valley a step down on its shadow side (`HOOD_VALLEY` px)
HOOD_NAPE_N = ((35.4, 61.4), (48.0, 64.4), (60.6, 61.4))   # the crease where the hood leaves the skull: a shallow U (its ends and middle)
HOOD_FOLD_LIT = 'h2_hatb'   # the ridges' lit side: the base step held (the drape renders at the deep and shadow steps there)
HOOD_VALLEY = 1.3
HOOD_INNER_Y = 45.4   # the hood's dark inside over the forehead down to this head row (round 2: at round 1's 49.4 it lay on the brows, night-hair 0% lit on him)
def hood(c):
    """a cloth hood: round over the head with a soft point at the back, over the ears, closed under the chin and resting on the shoulders'
    tops; the face framed by its turned edge (lit), the hood's inside in shadow over the forehead; from behind a seam down the middle"""
    hx, hy = hspace(c)
    if c.side:
        m = c.poly(lift(HOOD_S, HOOD_LIFT, 50.0))
        face = c.poly([(28.0, 36.0), (39.6, 39.8), (38.8, 45.0), (39.0, 52.0), (40.4, 59.0), (42.4, 66.0), (44.0, 72.0), (44.4, 76.4), (28.0, 76.4)]) & ~m
        rim = m & ndi.binary_dilation(face, iterations=int(round(HOOD_RIM))) & (hy < 74.0)   # the turned edge along the face
        inner = np.zeros((H, W), bool); seam = np.zeros((H, W), bool)
        ln = light(c, 52.0, 44.0, 18, 22, 0.7)
    else:
        m = dome(c, lift(HOOD_OUT_F, HOOD_LIFT, 50.0)) | c.poly(HOOD_BOT + [(48 - 16.6, 76.0), (48 + 16.6, 76.0)])
        if c.fac == 'S':
            op = dome(c, HOOD_OPEN_F); m &= ~op
            ring = ndi.binary_dilation(op, iterations=int(round(HOOD_RIM))) & m
            rim = ring & ~(hy > 69.0)   # the turned edge round the face (under the chin the hood's fold is in shade)
            inner = op & ndi.binary_dilation(m, iterations=2) & (hy < HOOD_INNER_Y) & ~roll(op, 0, 3)   # the hood's inside over the forehead
        else:
            rim = np.zeros((H, W), bool); inner = rim.copy()
        seam = (m & (np.abs(hx - 48.4) < 0.5) & (hy > 33.0) & (hy < 64.0)) if c.fac == 'N' else np.zeros((H, W), bool)
        ln = light(c, 46.0, 48.0, 20, 24, 0.7)
    pat = np.zeros((H, W), int); pat[seam] = -1
    folds = m & ~rim & (((np.abs(hx - (48 - 15.6)) < 0.5) | (np.abs(hx - (48 + 15.6)) < 0.5)) & (hy > 62.0) & (hy < 77.0)) if not c.side else m & (np.abs(hx - 58.0 + 0.35 * (hy - 60.0)) < 0.5) & (hy > 60.0) & (hy < 76.0)
    pat[folds] = -1   # the drape's folds over the shoulders
    flit = np.zeros((H, W), bool); fcr = np.zeros((H, W), bool)
    if c.fac == 'N':   # (round 3, the critic: from behind a smooth bullet) where the hood leaves the skull a soft crease across the nape, and the drape
        # below it in folds spreading to the shoulders. (round 3b, the coordinator: on the dark first pick a crease a step down clamps at the
        # drape's deep step and its lit side a step up barely shows) each fold a tapered RIDGE lit toward the light (HOOD_FOLD_LIT, two steps
        # over the drape's own) with a valley in the deep step on its shadow side; the nape's crease a shallow U, its lit lip under it
        inside = m & ~seam & ndi.binary_erosion(m, iterations=2)
        for (x0, y0), (x1, y1), wmax in HOOD_RIDGES_N:
            dx, dy = x1 - x0, y1 - y0; L_ = math.hypot(dx, dy); ux, uy = dx / L_, dy / L_
            nx_, ny_ = -uy, ux   # the normal toward the light (the top left)
            if nx_ + ny_ > 0: nx_, ny_ = -nx_, -ny_
            t_ = ((hx - x0) * ux + (hy - y0) * uy) / L_; sd = (hx - x0) * nx_ + (hy - y0) * ny_
            on = (t_ > 0.0) & (t_ < 1.0); w_ = wmax * np.clip(np.where(t_ < 0.6, t_ / 0.6, (1.0 - t_) / 0.4), 0, 1) ** 0.6
            flit |= inside & on & (sd >= 0.0) & (sd < w_)
            fcr |= inside & on & (sd < 0.0) & (sd > -HOOD_VALLEY * np.clip(w_ / wmax + 0.35, 0, 1))
        (ax_, ay_), (mx_, my_), (bx_, by_) = HOOD_NAPE_N
        u_ = np.clip((hx - ax_) / (bx_ - ax_), 0, 1); yu = ay_ + (my_ - ay_) * (1.0 - (2.0 * u_ - 1.0) ** 2)
        band = inside & (hx > ax_) & (hx < bx_)
        fcr |= band & (np.abs(hy - yu) < 0.55); flit |= band & (hy - yu >= 0.55) & (hy - yu < 1.6) & (np.abs(hx - mx_) > 2.0)
        flit &= ~fcr
    out = [part('hat_hood', m & ~rim & ~flit & ~fcr, 'h2_hat', ln, HAT_Z, pat), part('hat_rim', rim & ~inner, 'h2_hatl', ln, HAT_Z + 0.05, None, contour=0)]
    if fcr.any(): out += [part('hat_fold', fcr, 'h2_hatd', ln, HAT_Z + 0.01, None, contour=0), part('hat_foldlit', flit, HOOD_FOLD_LIT, ln, HAT_Z + 0.01, None, contour=0)]
    if inner.any(): out.append(part('hat_inner', inner, 'h2_hatd', ln, HAT_Z + 0.02, None, contour=0))
    return out

SACK_OUT_F = [(48 - 10.6, 79.8), (48 - 8.4, 77.0), (48 - 9.0, 74.6), (48 - 13.6, 70.4), (48 - 17.4, 63.0), (48 - 18.6, 54.0), (48 - 18.2, 45.6),
              (48 - 17.0, 39.6), (48 - 15.0, 35.4), (48 - 11.8, 32.6), (48 - 7.4, 31.6), (48 - 3.0, 31.8), (48 - 1.0, 32.8), (48, 33.2)]   # (round 1b:
# no corners poking up: two read as a cat's ears) a lumpy round top, a crease's dent at its middle   # (half: the
# top's left corner pokes up at column 31.6 from behind its right one is mirrored: both off the raised tools' columns 36-55; the top between them at
# 31.8-32.4, 2+ px over the hoe's blade)
SACK_SKIRT = [(48 - 8.4, 77.0), (48 - 11.4, 79.0), (48 - 13.4, 81.0), (48 - 11.0, 81.8), (48 - 9.4, 80.8), (48 - 7.4, 82.2), (48 - 4.4, 81.0), (48 - 2.0, 82.2),
              (48 + 1.0, 81.0), (48 + 3.6, 82.4), (48 + 6.4, 81.0), (48 + 8.6, 82.0), (48 + 11.0, 80.8), (48 + 13.4, 81.0), (48 + 11.4, 79.0), (48 + 8.4, 77.0)]   # the
# frayed sack below the tie, its ragged hem
SACK_TIE = (72.6, 76.0)   # the rope round the neck: its rows
SACK_EYES = [((40.0, 55.0), 3.6, 3.0, 0.0), ((56.4, 54.6), 3.2, 3.4, 0.7)]   # front on the two ragged eye holes: centre, radii, the second a touch higher and rounder
SACK_S = [(37.2, 44.0), (36.4, 50.0), (36.4, 56.0), (37.4, 63.0), (41.0, 69.0), (44.6, 72.6), (45.0, 76.4), (43.4, 79.4), (44.0, 81.6), (48.0, 80.6),
          (52.0, 82.0), (56.0, 80.8), (58.8, 79.0), (56.8, 76.4), (58.8, 72.6), (64.6, 67.0), (67.8, 58.0), (68.4, 48.0), (67.6, 40.4), (65.0, 35.0),
          (60.8, 32.0), (55.0, 31.2), (49.0, 31.6), (43.4, 33.6), (39.6, 38.0)]   # side on: the sack over the face (its front on the face's own
# outline), the back corner poking up, the tie at the neck, the frayed hem
SACK_EYE_S = ((38.8, 55.4), 2.2, 3.0)
SACK_EDGE = 6   # (the lock polish) the weave only this far in from the outline (and 2 px round the folds)
SACK_FOLDS = {'S': [((42.6, 72.2), (38.4, 61.6)), ((54.4, 72.2), (58.6, 62.6))], 'N': [((43.6, 72.2), (39.6, 62.2)), ((53.2, 72.2), (57.4, 62.6))],
              'side': [((47.6, 72.2), (43.8, 63.2)), ((55.8, 72.4), (60.8, 63.6))]}   # the folds gathered up from the tie (head space: from the tie, up and out)
def ragged(c, ctr, rx, ry, seed):
    pts = []
    for k in range(14):
        a = 2 * math.pi * k / 14; r = 1.0 + 0.16 * math.sin(3 * a + seed) + 0.1 * math.cos(5 * a + 2 * seed)
        pts.append((ctr[0] + rx * r * math.cos(a), ctr[1] + ry * r * math.sin(a)))
    return c.poly(pts)
def sackhood(c):
    """a burlap sack over the head: lumpy, a corner poking up on each side of the top, two ragged eye holes (the wearer's eyes show through,
    their frayed rims dark), tied at the neck with a rope in the second colour, frayed below the tie; the burlap's weave as sparse crossed
    threads a step down"""
    hx, hy = hspace(c)
    if c.side:
        m = c.poly(SACK_S); (ex, ey), rx, ry = SACK_EYE_S
        holes = ragged(c, (ex, ey), rx, ry, 1.0) if c.fac in 'WE' else np.zeros((H, W), bool)
        ln = light(c, 52.0, 46.0, 18, 20, 0.7)
    else:
        m = dome(c, SACK_OUT_F) | c.poly(SACK_SKIRT)
        holes = np.zeros((H, W), bool)
        if c.fac == 'S':
            for k, ((ex, ey), rx, ry, sd) in enumerate(SACK_EYES): holes |= ragged(c, (ex, ey), rx, ry, sd + k)
        ln = light(c, 46.0, 48.0, 20, 22, 0.7)
    m = head_cover(c, m, (40.0, 72.0)) & ~holes
    fray = m & ndi.binary_dilation(holes, iterations=1)   # the holes' frayed rims
    tie = m & (hy >= SACK_TIE[0]) & (hy <= SACK_TIE[1])
    ix, iy = np.floor(hx).astype(int), np.floor(hy).astype(int)
    weave = m & ~tie & (((iy % 4 == 0) & ((ix + 3 * (iy // 4)) % 7 < 4)) | ((ix % 5 == 2) & ((iy + 2 * (ix // 5)) % 8 < 3)))   # crossed threads: 4 px
    # runs across, 3 px runs down, staggered (runs the renderer's cluster melt keeps)
    crease = np.zeros((H, W), bool)   # (the lock polish, the critic: the even dashes over the whole sack read as brick or a pinecone, METHOD step 4)
    # two soft folds gathered up from the tie, and the weave only near the edges and along the folds; the inside quiet
    for (x0, y0), (x1, y1) in SACK_FOLDS['S' if c.fac == 'S' else 'N' if c.fac == 'N' else 'side']:
        t_ = np.clip(((hx - x0) * (x1 - x0) + (hy - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0.0, 1.0)
        d_ = np.hypot(hx - (x0 + t_ * (x1 - x0)) - 0.6 * np.sin(math.pi * t_), hy - (y0 + t_ * (y1 - y0)))   # (a touch of curve)
        crease |= m & ~tie & (d_ < 0.55) & (t_ > 0.02) & (t_ < 0.98)
    fold_lit = m & ~tie & roll(crease, -1, 0) & ~crease   # the fold's lit side, toward the light
    keep_w = (m & ~ndi.binary_erosion(m, iterations=SACK_EDGE)) | ndi.binary_dilation(crease, iterations=2)
    weave = weave & keep_w & ~fold_lit
    lump = m & ~tie & (((hx - (44.0 if not c.side else 54.0)) / 9.0) ** 2 + ((hy - 40.0) / 5.0) ** 2 < 1.0)   # a lit lump on the crown's top left
    shade_side = hx > (48.0 if not c.side else 54.0) + 3.0   # (on the shaded side a thread a step DOWN clamps at the ramp's foot and vanishes: there
    # the threads catch the light a step up)
    pat = np.zeros((H, W), int); pat[weave] = -1; pat[weave & shade_side] = 1; pat[lump & ~weave] = 1; pat[crease] = -1; pat[fold_lit & ~lump] = 1
    twist = tie & ((np.floor(hx).astype(int) + np.floor(hy).astype(int)) % 3 == 0)
    tpat = np.zeros((H, W), int); tpat[twist] = -1; tpat[tie & roll(twist, 1, 0) & ~twist] = 1
    out = [part('hat_sack', m & ~fray & ~tie, 'h2_hat', ln, HAT_Z, pat, mincl=2), part('hat_fray', fray & ~tie, 'h2_hatd', ln, HAT_Z + 0.02, None, contour=0),
           part('hat_tie', tie, 'h2_hat2', ln, HAT_Z + 0.1, tpat, contour=1)]
    return out

BALA_F = [(48 - 9.0, 80.0), (48 - 9.4, 76.0), (48 - 12.6, 72.4), (48 - 15.4, 66.0), (48 - 16.6, 58.0), (48 - 16.6, 50.0), (48 - 15.6, 43.0),
          (48 - 13.2, 38.4), (48 - 9.6, 35.6), (48 - 5.0, 34.6), (48, 34.4)]   # front and back (half): the knit hugging the skull (its top at 34.4: 2+
# px over the hoe's blade from behind), over the ears, the neck to the shoulders' tops
BALA_SLIT = [(36.4, 51.2), (59.6, 51.2), (60.6, 54.4), (59.8, 58.4), (49.6, 58.0), (48.0, 59.0), (46.4, 58.0), (36.2, 58.4), (35.4, 54.4)]   # front on
# the eye slit (both eyes and the bridge of the nose)
BALA_S = [(36.6, 46.0), (35.0, 50.0), (34.8, 54.0), (35.2, 60.0), (36.6, 66.0), (40.6, 70.0), (44.2, 73.0), (44.6, 80.0), (55.6, 80.2), (56.4, 75.8),
          (60.6, 72.0), (64.6, 66.0), (66.6, 58.0), (67.2, 48.0), (66.2, 41.4), (63.2, 37.4), (58.4, 35.0), (52.0, 34.2), (45.6, 34.8), (40.8, 37.8),
          (37.8, 41.6)]   # side on: on the face's own outline in front (the forehead, the nose, the chin), the skull, the neck
BALA_SLIT_S = [(34.0, 51.4), (42.6, 51.4), (43.4, 54.6), (42.4, 58.2), (34.0, 58.2)]   # side on the eye slit (the near eye)
BALA_FOLDS = [(69.6, 2.2, 11.0), (75.2, 1.6, 9.0)]   # (the lock polish) the folds under the jaw and at the neck: head row, sag, half-width
def balaclava(c):
    """a knit balaclava: the whole head and neck in ribbed knit, an eye slit (both eyes and the bridge of the nose), a lit row round the slit
    (the knit's turned edge), a fold where it meets the shoulders"""
    hx, hy = hspace(c)
    if c.side:
        m = c.poly(BALA_S); slit = c.poly(BALA_SLIT_S) if c.fac in 'WE' else np.zeros((H, W), bool)
        ln = light(c, 52.0, 48.0, 18, 22, 0.7)
    else:
        m = dome(c, BALA_F); slit = c.poly(BALA_SLIT) if c.fac == 'S' else np.zeros((H, W), bool)
        ln = light(c, 46.0, 50.0, 20, 24, 0.7)
    m = head_cover(c, m, (40.0, 74.0)) & ~slit
    edge = m & ndi.binary_dilation(slit, iterations=1)   # the slit's turned edge, lit
    neck = m & (hy > 74.0)
    ribs = m & ~edge & ((np.floor(hx).astype(int) % 3) == 0) & (hy > 36.0)
    pat = np.zeros((H, W), int); pat[ribs] = -1; pat[neck & ((np.floor(hy).astype(int) % 2) == 0)] = -1
    fold = np.zeros((H, W), bool)   # (the lock polish, the critic: a smooth shell with one shade) the knit bunched under the jaw and at the neck:
    # two sagging folds, each a crease a step down with its lit side over it
    for yc, sag, hw in BALA_FOLDS:
        if c.side: yy = yc + sag * np.clip((hx - 40.0) / 24.0, 0, 1) ** 1.4   # side on from under the chin down and back to the nape
        else: yy = yc + sag * (1.0 - np.clip(np.abs(hx - 48.0) / hw, 0, 1) ** 2)   # front and back a curve sagging at the middle
        fold |= m & ~edge & (np.abs(hy - yy) < 0.55) & ((np.abs(hx - 48.0) < hw) if not c.side else (hx > 41.0) & (hx < 63.0))
    pat[fold] = -1; pat[m & ~edge & roll(fold, 0, -1) & ~fold] = 1
    return [part('hat_bala', m & ~edge, 'h2_hat', ln, HAT_Z, pat), part('hat_rim', edge, 'h2_hatl', ln, HAT_Z + 0.05, None, contour=0)]

MUFF_BAND = 'h2_hat'   # (round 3, the critic: a dark band read as headphones) the band in the fluff's own colour, fluffed like the muffs (round 1-2: h2_hat2)
MUFF_BAND_W = 0.0   # front on the band's thickness over round 1's 2.2 px
INK_LINE = ('earmuffs', 'deerstalker')   # (round 2) sprite(): the whole outline in the near-black brim line (BRIM_INK, ruling 3's): lying on the hair, the dark band and
# the pale muffs' own outline step (0.087 by moonlight) sat within 0.08 of the hair (0.08-0.15) and the muffs on the skin's value, 15-29 px a
# frame unparted and night-hair 12% lit from behind; the near-black (0.05) is 0.08+ from the hair's and the hat's medians, a line all round
MUFF_LUMPS = (6, 2.0)   # (round 3: 2 px at 1x, the critic) the puff's lumps: how many round it and how far each stands out (px); side on 1 more (round 2b: 9, 0.9)
MUFF_SOFT = False   # (round 3, the critic: the dark ring read as a headphone cup) the muffs' outline a lit step (contour 1), no near-black ring
MUFF_X, MUFF_RX = 17.4, 4.0   # front and back the muff's centre out from the head's middle and its half-width (round 2b: 4.0, a fuller puff; round 2: a disc on the ear seen
# edge on from the front and from behind, 7 px across (round 1's 10 px oval stood 4 px past the head, and the club raised beside the face ran
# along its rim: a kiss); side on it shows round
MUFF = dict(front=(48 - MUFF_X, 56.0, MUFF_RX, 6.0), side=(54.6, 56.2, 5.4, 6.2))   # front on the left muff's centre and radii (the right mirrored), side on
# the near one's: over the ear (front on at head columns 29.5-31.5 and 64.5-66.5, rows 52.5-59.5; side on 52.5-56.5)
# (round 3b, the coordinator: the lumps read spiky and the band's near-black edges dark side on) the muff a CLOUD: a core and round lumps, each
# a disc standing out of it (`MUFF_PUFF`: front on and from behind (core rx, ry, the lumps' count, radius, how far out, phase), side on the same),
# so its outline is rounded bumps with soft notches between; lit as one mass from the top left (the top-left lumps' crests lit, the lower right
# a step down); its near-black ring only where the muff can lie on skin, broken at the lumps' crests elsewhere (`MUFF_BREAK`, sprite())
MUFF_PUFF = dict(front=(2.8, 5.8, 7, 2.2, 1.7, 0.0), side=(6.0, 6.4, 6, 3.4, 2.8, 0.35))
MUFF_FLAT = 0.3   # the muffs' normals' depth (light()'s f): a soft puff lit nearly evenly, its form carried by the lumps' crests and the shade crescent
MUFF_BAND_EDGE = 'h2_hatn'   # the band's edges: the fluff's mid step held, a step under the band (by moonlight 0.235: 0.08+ from the hair's median
# 0.147 and the hat's 0.35, so it parts them where the band lies on the hair; the near-black is 0.05)
MUFF_BAND_CURVE, MUFF_BAND_WOB = 2.4, 0.45   # (the lock polish) side on the band's curve back over the skull (px at its top; at 3.6 its back edge lay on the skull outline's skin px, 2 a frame by moonlight) and its edges' wobble
MUFF_BAND_UP = -1.0   # px: front on and from behind the band's arc lifted over (or, negative, lowered onto) the skull's top
MUFF_BAND_INK = (43.0, 44.0)   # head row (front and back, side on): the band's edges under it a step under the fluff, its lowest rows near-black
MUFF_SCALP = (44.0, 50.5)   # head row (front and back, side on): above it the muff's top lies on the scalp's hair in every style (front on over the
# temples, which are skin under 44 on the short cuts; side on over the ear)
MUFF_BAND_TH = dict(front=4.0, side=3.4)   # the band's thickness (px): a thin fluff strip, its edges a step under the fluff (h2_hatb held; sprite() gives
# the bold outline's near-black on it the same step: MUFF_BREAK)
def muff_cloud(c, cx, cy, spec, mirror=False):
    """(round 3b) a muff as a cloud: (its mask, the lumps' crest px (out past the core), the core mask) in head space; mirror: the right muff
    front on (its lumps placed mirrored)"""
    hx, hy = hspace(c); rxc, ryc, n, rl, out, ph = spec
    core = ((hx - cx) / rxc) ** 2 + ((hy - cy) / ryc) ** 2 < 1.0
    m = core.copy(); crest = np.zeros((H, W), bool); lit = np.zeros((H, W), bool)
    for k in range(n):
        t = 2 * math.pi * k / n + ph; t = (math.pi - t) if mirror else t
        lx, ly = cx + (rxc + out - rl) * math.cos(t), cy + (ryc + out - rl) * math.sin(t)
        d = np.hypot(hx - lx, hy - ly); disc = d < rl; m |= disc
        crest |= disc & ~core
        lit |= disc & ((hx - lx) + (hy - ly) < -0.4 * rl)   # (each lump's top-left half: its crest toward the light)
    return m, crest, core, lit
def earmuffs(c):
    """earmuffs: two fluffy muffs over the ears in the hat colour (seen edge on from the front and from behind, round side on), joined by a band
    arching over the head; no hair cut (the band lies over the hair). (round 3b) each muff a cloud of round lumps lit as one mass, the band a fluff
    strip in the muffs' colour with its edges a step under the fluff"""
    hx, hy = hspace(c); out = []
    if c.side:
        cx, cy, rx, ry = MUFF['side']; muffs, crest, core, llit = muff_cloud(c, cx, cy, MUFF_PUFF['side'])
        th = MUFF_BAND_TH['side']; top = cy - MUFF_PUFF['side'][1] + 0.6
        # (the lock polish, the coordinator: side on a straight pale bar hinted at headphones) the band curves back over the skull as it rises,
        # its edges wobbling softly (a fur-covered band): a centre line from the muff's top to the crown, the edges th/2 off it plus a wobble
        n_ = 14; L_, R_ = [], []
        for k in range(n_ + 1):
            u = k / n_; y = top + (34.4 - top) * u; x = cx - 0.4 + MUFF_BAND_CURVE * u ** 2
            w = th / 2 + MUFF_BAND_WOB * math.sin(u * math.pi * 5.0 + 0.6)
            L_.append((x - w, y)); R_.append((x + w + 0.3 * u, y))
        band = c.poly(L_ + R_[::-1]) & ~muffs
        lc = (cx - 1.6, cy - 1.8)
    else:
        cx, cy, rx, ry = MUFF['front']; sp = MUFF_PUFF['front']
        m1, c1, k1, l1 = muff_cloud(c, cx, cy, sp); m2, c2, k2, l2 = muff_cloud(c, 96.0 - cx, cy, sp, mirror=True)
        muffs, crest, core, llit = m1 | m2, c1 | c2, k1 | k2, l1 | l2
        th = MUFF_BAND_TH['front']; y0 = cy - sp[1] + 0.8
        u_ = MUFF_BAND_UP   # (the arc lowered a px onto the skull's top: its inner edge lay on the skull outline's skin px there, 2 a frame
        # by moonlight; lifted 1.6 px it bared more of them)
        outer = [(cx - 0.4, y0), (30.4, 44.0 - 0.5 * u_), (33.0, 38.2 - u_), (38.2, 34.8 - u_), (44.0, 33.4 - u_), (48.0, 33.2 - u_)]
        inner = [(cx + th - 0.2, y0), (30.4 + th, 44.6 - 0.5 * u_), (33.0 + 0.8 * th, 38.2 + 0.6 * th - u_), (38.2 + 0.4 * th, 34.8 + 0.8 * th - u_), (44.0, 33.4 + th - u_), (48.0, 33.2 + th - u_)]
        band = c.poly(outer + [(96.0 - x, y) for x, y in outer[::-1]] + [(96.0 - x, y) for x, y in inner] + inner[::-1]) & ~muffs
        lc = (48.0, cy - 2.0)
    ix, iy = np.floor(hx).astype(int), np.floor(hy).astype(int)
    # (round 3b) the fluff in HELD steps, so its value is the same in every facing and frame (by moonlight the hat's median then sits on the
    # light step, 0.35, with margin: the band's mid-step edge parts it from the hair): the puff at the light step, the lumps' crests toward the
    # light at the highlight, a soft shade crescent on the core's lower right and the lower lumps a step down, a few tufts at the mid step
    mx_ = cx if c.side else 48.0
    shade = muffs & ~ndi.binary_erosion(core, iterations=1) & ((hx - mx_) * (1.0 if c.side else 0.4) + (hy - cy) > 1.2) & ~llit
    shade |= crest & (hy > cy + 1.0) & ~llit
    shade &= ndi.binary_erosion(muffs, iterations=1)   # (off the muff's own outline: where it can lie on skin the near-black parts them)
    hi = llit & (hy < cy - 1.0) & ndi.binary_erosion(muffs, iterations=1)
    tuft = core & ndi.binary_erosion(core, iterations=1) & ~shade & ~hi & (((ix * 5 + iy * 3) % 11) < 2) & (((ix + iy) % 2) == 0)
    tuft = ndi.binary_dilation(tuft, structure=np.array([[0, 0, 0], [0, 1, 1], [0, 0, 0]], bool)) & core & ~shade & ~hi   # (2 px runs: kept by the melt)
    edge = band & ~ndi.binary_erosion(band, structure=C4, iterations=1)   # the band's edge: a step under the fluff, never the near-black
    bl = light(c, 48.0, 36.0, 18, 6, 0.6)
    low = edge & (hy >= MUFF_BAND_INK[1 if c.side else 0])   # (its lowest rows by the muffs: there the band can lie on the temple's or the ear's skin)
    out = [part('hat_band', band & ~edge, 'h2_hatl', bl, HAT_Z + 0.1, None, contour=0),
           part('hat_bandedge', edge & ~low, MUFF_BAND_EDGE, bl, HAT_Z + 0.1, None, contour=0), part('hat_bandlow', low, 'h2_ink', bl, HAT_Z + 0.1, None, contour=0),
           part('hat_muff', muffs, 'h2_hatl', light(c, lc[0], lc[1], 22 if not c.side else 7, 9, MUFF_FLAT), HAT_Z + 0.2, None, contour=1 if MUFF_SOFT else 2),
           part('hat_muffsh', shade, 'h2_hatb', bl, HAT_Z + 0.21, None, contour=0), part('hat_mufftuft', tuft, 'h2_hatn', bl, HAT_Z + 0.22, None, contour=0),
           part('hat_muffhi', hi, 'h2_hatg', bl, HAT_Z + 0.22, None, contour=0)]
    sp_ = MUFF_PUFF['side' if c.side else 'front']
    out[2].crest = muffs & (ndi.distance_transform_edt(~core) >= sp_[4] - 1.0)   # (the lumps' tops, past the notches: sprite() breaks the ring there)
    return out

DEER_EDGE = 'h2_hatg'   # (round 3b, the coordinator: by moonlight it sat at the skin's value: the parting a step lighter, the highlight held;
# round 2: the light step) front on and from behind the peaks' front edge, straight over the near-black bottom row, in the hat's own light step held:
# the night's lit edge where the peaks' ends meet the hair at the temples and the back peak lies on the nape (round 2's first try, the second
# colour's light step h2_hat2l, reads 0.19 by moonlight in the first pick, the hat's own median, and parted nothing: 1-5 px a frame; the hat's
# light step reads 0.30, 0.11 over the median and 0.15+ over the hair)
DEER_PEAK_F = (31.8, 64.2, 2.0)   # front on the front peak's ends (head columns) and their thickness: a touch past the crown's foot each side, so the
# ear flaps' doubled outline ends on the peak and not on the hair at the temples (round 2's 33.6-62.4 left it there, 2 px a frame on her: the
# near-black beside the shaded hair), the ends 2.0 thick so the lit edge reaches them (at 1.6 the drooped tip doubled into a 2x2 near-black end)
DEER_LIFT = 0.0   # (round 3b, the T-pin as the hood's, tried: 5.2 left the blade's ends 1 px past the crown's shoulders and 6.2 made the crown 11 px
# over the skull, a tall hat: not a covering, it keeps its crown and the blade stands 2+ px over it, the rule's clear case)
DEER_CHK_EDGE = 5   # px: the check's lines only this near the crown's outline
DEER_BOW = {False: (48.0, 34.6), True: (50.4, 34.4)}   # the bow's knot (head space): front and back, side on (on the crown's top surface,
# under its outline's rows)
DEER_PEAK_S = dict(front=dict(L=13.0, dip=4.4, th=5.6, p=1.3, taper=0.6), back=dict(L=6.4, dip=4.8, th=5.0, p=1.0, taper=0.45))   # side on the peaks
# (round 3b, the coordinator: side on it read as a bush hat with long thin peaks) shorter and thicker: the back peak 7.2 (round 2: 9.4), 5.2 thick at
# its root; the front a thick wedge 5.6 at its root tapering to 2.2 at its tip. The front's reach stays 13.0 (the side-on hat rule: a front past the
# brow is crossed by the hafts, its tip at column 23 or less; shorter ones kiss the pick's lift and the rod, scanned); thicker at its tip, the rod's
# lift (frame 1) lay along its underside (a kiss) and at a steeper drop its wait (frame 4) came 1 px off the tip. The back peak's tip no lower than
# head row 55 (a lower hat reaches the nose's rows, and side_root's head columns then run forward to the nose: the rod's power at 33 within 2 px)
DEER_LINE = 'h2_hatg'   # (round 3b: the highlight, as DEER_EDGE) the crown's foot line (the lit row one px in from the foot, where it sits on the hair) the same, for the same reason
DEER_F = [(48 - 15.2, 46.0), (48 - 15.0, 42.0), (48 - 14.0, 37.6), (48 - 11.8, 34.0), (48 - 8.4, 31.8), (48 - 4.4, 31.0), (48, 30.8)]   # front and back
# (half): a soft six-panel crown, its top at 30.8-31.0 over head columns 42-53 from behind (2+ px over the hoe's blade)
DEER_S = [(35.8, 47.4), (35.6, 42.8), (37.0, 38.2), (40.0, 34.4), (44.4, 32.0), (50.0, 31.0), (56.0, 31.4), (60.6, 33.6), (63.8, 37.4), (65.6, 42.4),
          (66.0, 47.6)]
DEER_FLAP_F = [(48 - 15.4, 46.2), (48 - 15.6, 40.4), (48 - 13.6, 36.2), (48 - 10.6, 35.4), (48 - 10.8, 41.0), (48 - 12.0, 46.6)]   # front on the left
# ear flap folded up against the crown's side (the right mirrored), its tie running up to the top
DEER_FLAP_S = [(46.6, 47.6), (45.8, 41.0), (48.0, 36.4), (54.0, 35.8), (58.4, 37.8), (59.4, 43.0), (57.6, 47.8)]   # side on the near flap, tied up
def deerstalker(c):
    """the deerstalker of round DEER_ROUND (4: the last pass; 3: round 3's, kept so the better can be locked)"""
    return deerstalker_r4(c) if DEER_ROUND == 4 else deerstalker_r3(c)
def deerstalker_r3(c):
    """(round 3) a deerstalker: a soft six-panel crown in a check (the second colour's lines a step down), a short peak in front AND behind, the ear
    flaps folded up the sides and tied over the top (the tie a flat knot inside the crown's outline: off the tools' path)"""
    hx, hy = hspace(c); out = []
    pts = lift(DEER_S if c.side else DEER_F, DEER_LIFT, 47.0)
    m = c.poly(pts) if c.side else dome(c, pts)
    m &= soft_clip(c)
    ln = light(c, 48.0 if not c.side else 50.0, 38.0, 17, 12)
    chk = m & (((np.floor(hx).astype(int) + 1) % 6 == 0) | ((np.floor(hy).astype(int) + 2) % 6 == 0))
    chk &= ~ndi.binary_erosion(m, iterations=DEER_CHK_EDGE)   # (round 3b, the coordinator: the check quiet inside, a texture at the edges)
    flap = (c.poly(DEER_FLAP_S) if c.side else (dome(c, DEER_FLAP_F, mirror=False) | c.poly([(96.0 - x, y) for x, y in DEER_FLAP_F]))) & m
    # (round 3b, the coordinator: the ear flaps tied up on top with a small bow) the flaps' cords run up to a bow lying on the crown's top (inside its
    # outline: off the tools' path from behind), two loops either side of a knot, each loop's hole a step down, two short tails
    bx, by = DEER_BOW[c.side]; inside_ = m & ~lit_rows(m, 1)
    knot = c.poly([(bx - 1.0, by - 1.0), (bx + 1.0, by - 1.0), (bx + 1.0, by + 1.0), (bx - 1.0, by + 1.0)]) & inside_
    loops = np.zeros((H, W), bool); holes = np.zeros((H, W), bool)
    for sg in (-1, 1):
        lx = bx + sg * 3.5; loops |= ((hx - lx) / 2.8) ** 2 + ((hy - (by - 0.3)) / 2.0) ** 2 < 1.0
        holes |= (np.abs(hx - (lx + sg * 0.4)) < 0.8) & (np.abs(hy - (by - 0.3)) < 0.6)
    tails = np.zeros((H, W), bool)
    for sg in (-1, 1): tails |= c.poly([(bx + sg * 0.4, by + 0.6), (bx + sg * 1.6, by + 0.6), (bx + sg * 2.6, by + 2.8), (bx + sg * 1.4, by + 2.8)])
    loops &= inside_ & ~knot; holes &= loops; tails &= inside_ & ~knot & ~loops
    tie = np.zeros((H, W), bool)
    if not c.side:
        for sg in (-1, 1): tie |= c.poly([(48 + sg * 11.2, 36.4), (48 + sg * 10.2, 35.6), (bx + sg * 5.8, by + 0.4), (bx + sg * 6.0, by + 1.6)]) & m
    else:
        tie |= c.poly([(52.8, 36.2), (54.0, 36.0), (bx + 3.0, by + 0.8), (bx + 2.2, by + 1.4)]) & m
    tie &= ~loops & ~knot
    pat = np.zeros((H, W), int); pat[chk & ~flap] = -1
    vm = None; vb = None
    if c.side: vm = visor_side(c, **DEER_PEAK_S['front']); vb = visor_side(c, back=True, **DEER_PEAK_S['back'])
    elif c.fac == 'S': vm = visor_front(c, x0=DEER_PEAK_F[0], x1=DEER_PEAK_F[1], yt=45.4, sag=0.6, depth=4.6, droop=1.0, end_th=DEER_PEAK_F[2])
    else: vm = visor_front(c, x0=34.4, x1=61.6, yt=45.6, sag=0.6, depth=3.8, droop=1.0, end_th=1.6)   # from behind the back peak
    fl = foot_line(c, m, mat=DEER_LINE, skip=vm if not c.side else None)
    if c.side and fl.any(): fl &= ~(hx < hx[m].min() + 2.6)   # (round 3b: the lit line stops short of the crown's front foot, where it lay on the brow's
    # lit skin at the skin's value by moonlight; the crown's fill parts them there)
    bowm = knot | tie | loops | tails
    out = [part('hat_crown', m & ~flap & ~fl & ~bowm, 'h2_hat', ln, HAT_Z, pat), part('hat_flap', flap & ~bowm & ~fl, 'h2_hat', ln, HAT_Z + 0.05, np.where(chk, 0, 1), contour=2),
           part('hat_line', fl, DEER_LINE, ln, HAT_Z + 0.02, None, contour=0)]
    if (knot | tie).any(): out.append(part('hat_knot', tie | tails, 'h2_hat2b', ln, HAT_Z + 0.1, None, contour=0))
    if loops.any():   # (the loops lit, their lower rim a step down and the holes deep: a bow, not two dark blocks)
        lrim = loops & ~roll(loops, 0, -1) & ~holes
        out += [part('hat_bow', loops | knot, 'h2_hat2l', ln, HAT_Z + 0.11, None, contour=2), part('hat_bowrim', lrim, 'h2_hat2b', ln, HAT_Z + 0.115, None, contour=0),
                part('hat_bowhole', holes | knot, 'h2_hat2d', ln, HAT_Z + 0.12, None, contour=0)]   # (outlined: the loops read as a bow on the crown)
    if vm is not None:
        fp = visor_parts(c, vm & ~(m if not c.side else np.zeros((H, W), bool)), z=HAT_Z + 0.3, edge_mat=DEER_EDGE if not c.side else None)
        if c.side and c.fac == 'E':   # (round 3b) the thicker front peak's inner end meets the head facing E: his sideburn's dark hair, her temple's
            # skin (its deep step sat on the hair's value by moonlight, lit it sat on the skin's): there the near-black, the occlusion under the
            # crown's foot, which parts both (facing W the brow's lit skin: the deep step parts it)
            root = fp[0].mask & ~roll(vm, 1 if getattr(c.F, 'mir', False) else -1, 0) & ~m
            fp[0].mask = fp[0].mask & ~root; fp.append(part('hat_visorroot', root, 'h2_hatd', fp[0].normal, fp[0].z + 0.01, None, contour=0)); fp[-1].force_ink = True
            # (force_ink: sprite() paints it the near-black after line_fix, which gives the upper of two stacked near-black px the line's colour)
        out += fp
    if vb is not None:
        bp = visor_parts(c, vb, z=HAT_Z + 0.3, edge_mat=DEER_EDGE if not c.side else None)
        if c.side:   # (round 2) the back peak's root column, where it hangs under the crown's foot beside the hair: the px straight over its
            # near-black bottom row lit too (lit_rows leaves a shape's side columns out, so the root's lowest px was body over near-black, beside
            # the shaded hair: 1 px unparted facing W)
            bot = vb & ~roll(vb, 0, -1); root = vb & ~bot & roll(bot, 0, -1) & ~(roll(vb, 1, 0) & roll(vb, -1, 0))
            dx_ = -1 if getattr(c.F, 'mir', False) else 1   # (round 3b: the steeper back peak hangs 3-4 rows at its inner end beside the nape's hair:
            # that whole inner side lit over its near-black bottom, not its lowest px only)
            root |= vb & ~bot & ~roll(vb, dx_, 0) & ~m & ~roll(bot, 0, 1)
            bp[0].mask = bp[0].mask & ~root; bp[1].mask = bp[1].mask & ~root
            bp.append(part('hat_peakroot', root, DEER_EDGE, bp[0].normal, bp[0].z + 0.01, None, contour=0))   # (round 3b: in the highlight, DEER_EDGE: over the
            # pixie's dark nape, 0.109 by moonlight, the light step sat within 0.08 of the hat's median)
        for q in bp: q.name = q.name.replace('hat_visor', 'hat_peakb').replace('hat_bind_out', 'hat_peakbout')   # (side on the back peak: no part of
        # the front visor, so `turned` reads the front one pointing the facing's way)
        out += bp
    return out

DEER_ROUND = 4   # (LOCKED: the critic's blind round 4 scored 6.0, round 3 5.5; the coordinator locked round 4 with the lock polish, HATS2.md "The
# deerstalker LOCKED"; 3 draws round 3, kept whole for the record)
DEER4_LIFT, DEER4_LIFT_Y = 0.0, 40.0   # (round 4, the T-pin) the crown 5.8 px taller at its top, easing to nothing at row 40 (its shoulders rise too): from
# behind it wholly hides the hoe's edge-on blade (rows 26-28 over columns 42-53); its top at row 25.0, the axe's head at N3 still over it
DEER4_PEAK = dict(front=dict(L=13.0, dip=3.6, th=4.6, p=1.2, taper=0.3), back=dict(L=10.6, dip=3.4, th=4.6, p=1.2, taper=0.3))   # (round 4, the critic: a
# point flat at the brow edged in the highlight read as a brim) side on BLUNT peaks: 3.2-3.4 thick at the tip, a rounded end, drooping 3.4-3.6.
# (the lock polish, the critic's first fix: round 4's back peak, 6.4 long dropping 3.6 in a straight slope, read as a neck flap behind a long bill)
# the back peak nearly the front's: 10.6 long, dropping 3.4 as the front does (p 1.2), its tip's lowest px over head row 55
DEER4_PEAK_F = dict(x0=31.6, x1=64.4, yt=45.2, sag=0.8, depth=4.6, droop=0.0, end_th=1.6)   # front on the front peak (the lock polish: round 4's ends
# bent down 2.6 and 3 px thick made a level band under the crown, a cap's band; now a crescent: its front edge curves down toward the camera at the
# middle, 4 rows lower than at its thin ends, which rise to the crown's foot, its middle no lower than round 4's (the eyes stay clear), and its top
# surface is lit: DEER4_FTOP)
DEER4_FTOP = True   # (the lock polish) front on the front peak's top surface lit (the cloth's light step, plain: warp lines read as a ribbed band), its front edge
# (the bill's thickness) the base step over the near-black bottom; no seam row (round 4's deep row under the crown read as part of a dark band)
DEER4_SHADE_X, DEER4_SHADE_JIT = 8.0, (0, 1, 1, 0, -1, -1)   # (the lock polish, the critic: the tweed at one contrast edge to edge read as graph paper
# and flattened the dome; LESSONS "ring or weave texture at the same contrast edge to edge") the crown's shaded right a step down (the cloth's mid
# step), past this many px right of its middle (less toward its foot), the border stepping in and out row by row; the tweed there half as dense
DEER4_PEAK_N = dict(x0=33.4, x1=62.6, yt=45.4, sag=0.8, depth=3.8, droop=2.4, end_th=3.0)   # from behind the back peak
DEER4_TWEED = 4   # px: the tweed's period in the head's space (1 px lines each way, a step under the cloth): small, regular, quiet, two values
DEER4_FLAP_F = [(33.8, 46.4), (42.4, 46.2), (38.4, 33.6)]   # front on the left flap, a triangle up the crown's side (base on the foot, apex up)
DEER4_FLAP_S = [(45.6, 47.4), (60.4, 47.6), (53.2, 35.2)]   # side on the near flap
DEER4_BOW = {False: (48.0, 34.4), True: (50.8, 34.2)}   # the bow's knot on the crown's top surface (head space): front and back, side on
DEER4_BRIDGE = True   # (round 4b, the night fixes) front on and from behind the peak's top edge no lower than the crown's foot in the crown's columns: its
# ends droop below the foot, and the temple's or the ear's skin showed between the two as a 1-2 px fleck (5-8 px a frame unparted from behind)
DEER4_FOOT = 'h2_hatg'   # (round 4b) side on the crown's foot line (one px in from the foot, over the hair) in the highlight held: the cloth's light step
# (0.302 by moonlight) sits within 0.08 of the hat's median (its base step, 0.247), so it parted nothing; front on and from behind no foot line shows
# (the peaks cover the foot), but line_fix paints its colour where the bold outline doubles at the front peak's rising ends over the temples (the
# lock polish: the highlight in every facing, 1 px a frame unparted there in the light step)
DEER4_NBOT = 'light'   # (round 4b) from behind the back peak's bottom row in the cloth's light step, no near-black ('ink': round 4's; 'inkhi': the ink with
# the highlight over it, round 3's). The hair under it is lit at its top (0.19 by moonlight) and dark lower down (0.08): the near-black sat on the dark
# hair's value and the base on the lit hair's; the light step clears both by 0.11+, and draws no pale line over a dark one (a hatband from behind)
DEER4_SEAM_END = 2   # (round 4b) from behind the seam row stops this many columns short of the peak's ends (its deep px sat beside the hair there)
DEER4_SEND, DEER4_SEND_N = 'hi', 5   # (round 4b) front on the front peak's last columns each end: the highlight over the near-black bottom (a tick where the
# end lies on the temple's hair; the brow between stays free of any pale line). (the lock polish: 5, round 4b's 3: the crescent's ends rise over
# the temple's hair for 5 columns)
def bridge(v, m):
    """(round 4b) the px between the crown's lowest row and a peak's top in every column where both are drawn"""
    out = np.zeros_like(v)
    for x in np.nonzero(v.any(0) & m.any(0))[0]:
        yb = np.nonzero(m[:, x])[0].max(); yt = np.nonzero(v[:, x])[0].min()
        if yt > yb + 1: out[yb + 1:yt, x] = True
    return out
def deerstalker_r4(c):
    """(round 4, the last pass) a deerstalker: a taller rounded crown in a quiet two-value tweed, BLUNT peaks front and back (a rounded tip 3+ px
    thick drooping 3.6, edged in the cloth's light step), the ear flaps as triangular panels up the crown's sides, their cords tied in a bow on
    the top big enough to read at 1x; no pale line across the brow. (4b) the night's partings: see DEER4_BRIDGE to DEER4_SEND"""
    hx, hy = hspace(c); out = []
    m = (c.poly(lift(DEER_S, DEER4_LIFT, DEER4_LIFT_Y)) if c.side else dome(c, lift(DEER_F, DEER4_LIFT, DEER4_LIFT_Y))) & soft_clip(c)
    ln = light(c, 48.0 if not c.side else 50.0, 34.0, 17, 12)
    ix, iy = np.floor(hx).astype(int), np.floor(hy).astype(int)
    tweed = (((ix % DEER4_TWEED) == 0) | ((iy % DEER4_TWEED) == 2)) & ndi.binary_erosion(m, iterations=1)   # (the night fixes: kept off the
    # crown's outline ring: a tweed px on the ring broke the near-black outline over the hair, a mid px beside the dark hair)
    sx_, sy_ = PX.astype(float), PY.astype(float)   # (the lock polish: the light and the shade placed on the SCREEN, toward its top left in every
    # facing; round 4 placed them in the head's space, which is mirrored facing E: its lit patch sat on the screen's right there)
    cxs = sx_[m].mean() if m.any() else 48.0; tys = sy_[m].min() if m.any() else 30.0
    lit = m & ((sx_ - cxs) + 0.8 * (sy_ - tys) < -1.5)   # the top-left of the crown toward the light, a step up (form, not texture)
    jit_ = np.array(DEER4_SHADE_JIT)[iy % len(DEER4_SHADE_JIT)]
    shade = m & ~lit & ((sx_ - cxs) + 0.35 * (sy_ - tys) + jit_ > DEER4_SHADE_X) & ndi.binary_erosion(m, iterations=1)   # the shaded right, a step
    # down (off the outline ring: there a contour-0 part replaced the crown's near-black over the forehead, 6 px a frame unparted facing E)
    tweed &= ~shade | ((ix % (2 * DEER4_TWEED)) == 0) | ((iy % (2 * DEER4_TWEED)) == 2)   # (the tweed there half as dense: quieter in the shade)
    if c.side: fl_ = DEER4_FLAP_S; flap = c.poly(fl_) & m
    else: fl_ = DEER4_FLAP_F; flap = (c.poly(fl_) | c.poly([(96.0 - x, y) for x, y in fl_])) & m
    bx, by = DEER4_BOW[c.side]; inside_ = m & ndi.binary_erosion(m, iterations=1)
    knot = (np.abs(hx - bx) < 1.3) & (np.abs(hy - by) < 1.3)
    loops = np.zeros((H, W), bool); holes = np.zeros((H, W), bool); tails = np.zeros((H, W), bool)
    for sg in (-1, 1):
        lx = bx + sg * 4.0; loops |= ((hx - lx) / 3.2) ** 2 + ((hy - (by - 0.2)) / 2.3) ** 2 < 1.0
        holes |= (np.abs(hx - (lx + sg * 0.5)) < 0.9) & (np.abs(hy - (by - 0.2)) < 0.7)
        tails |= c.poly([(bx + sg * 0.6, by + 0.8), (bx + sg * 2.0, by + 0.8), (bx + sg * 3.2, by + 3.8), (bx + sg * 1.8, by + 3.8)])
    knot &= inside_; loops &= inside_ & ~knot; holes &= loops; tails &= inside_ & ~knot & ~loops
    cord = np.zeros((H, W), bool)   # each flap's apex up to the bow
    apexes = [fl_[2]] if c.side else [fl_[2], (96.0 - fl_[2][0], fl_[2][1])]
    for ax_, ay_ in apexes:
        ex_ = bx + (3.0 if (ax_ > bx or c.side) else -3.0); ey_ = by + 0.8
        t_ = np.clip(((hx - ax_) * (ex_ - ax_) + (hy - ay_) * (ey_ - ay_)) / ((ex_ - ax_) ** 2 + (ey_ - ay_) ** 2), 0, 1)
        cord |= np.hypot(hx - (ax_ + t_ * (ex_ - ax_)), hy - (ay_ + t_ * (ey_ - ay_))) < 0.75
    cord &= inside_ & ~loops & ~knot
    bowm = loops | knot | tails | cord
    vf_ = visor_front(c, **(DEER4_PEAK_F if c.fac == 'S' else DEER4_PEAK_N)) if not c.side else None
    fl = foot_line(c, m, skip=vf_) & ~bowm
    body = m & ~bowm & ~fl
    out = [part('hat_line', fl, DEER4_FOOT, ln, HAT_Z + 0.02, None, contour=0), part('hat_crown', body & ~lit & ~tweed, 'h2_hatb', ln, HAT_Z), part('hat_crownlit', body & lit & ~tweed, 'h2_hatl', ln, HAT_Z + 0.01, None, contour=0),
           part('hat_tweed', body & tweed & ~lit & ~shade, 'h2_hatn', ln, HAT_Z + 0.01, None, contour=0), part('hat_tweedlit', body & tweed & lit, 'h2_hatb', ln, HAT_Z + 0.01, None, contour=0),
           part('hat_crownsh', body & shade & ~tweed, 'h2_hatn', ln, HAT_Z + 0.01, None, contour=0), part('hat_tweedsh', body & shade & tweed, 'h2_hatd', ln, HAT_Z + 0.01, None, contour=0)]
    fe = flap & ~ndi.binary_erosion(flap, iterations=1)
    fl_lit = flap & ((hx < 48.0) if not c.side else np.ones((H, W), bool))
    if c.side and flap.any():   # (the lock polish) side on the near flap lit on its upper left only, the rest the cloth's base: the whole flap at the
        # light step put 44% of the hat's fill on it by moonlight, the median 5% off the light step (a highlight line then parts nothing)
        fcx = sx_[flap].mean(); fty = sy_[flap].min(); fl_lit &= (sx_ - fcx) + 0.7 * (sy_ - fty) < 3.0
    out += [part('hat_flap', flap & ~bowm, 'h2_hatb', ln, HAT_Z + 0.05, None, contour=2), part('hat_flaplit', fl_lit & ~fe & ~bowm, 'h2_hatl', ln, HAT_Z + 0.06, None, contour=0)]
    out += [part('hat_knot', cord | tails, 'h2_hat2b', ln, HAT_Z + 0.1, None, contour=0),
            part('hat_bow', loops | knot, 'h2_hat2l', ln, HAT_Z + 0.11, None, contour=2), part('hat_bowrim', loops & ~roll(loops, 0, -1) & ~holes, 'h2_hat2b', ln, HAT_Z + 0.115, None, contour=0),
            part('hat_bowhole', holes | knot, 'h2_hat2d', ln, HAT_Z + 0.12, None, contour=0)]
    def blunt(v, spec, back):   # the visor with a rounded end: a disc at its tip as thick as the tip
        r_ = spec['th'] * (1 - spec['taper']) / 2 + 0.15
        L_ = spec['L'] * (bow_share(c) if bowed(c) and not back else 1.0)   # (round 4b: at the reach's bowed share, as visor_side's own length:
        # at the full length the disc stood past the foreshortened front and ran off the cell, reach W2 3 px, E2 1 px)
        tx = (66.0 + L_ - r_) if back else (VISOR_SIDE['x0'] - L_ + r_); ty = VISOR_SIDE['y0'] + spec['dip'] + spec['th'] * (1 - spec['taper']) / 2
        return v | c.ell(tx, ty, r_, r_)   # (round 4b: through the head's pitch, as the visor's own outline; laid in the unpitched head space the
        # disc came off the peak's tip in the bowed-over frames, the axe's hit, the rod's cast and the can's pour, a detached plus behind the head)
    if c.side:
        vm = blunt(visor_side(c, **DEER4_PEAK['front']), DEER4_PEAK['front'], False); vb = blunt(visor_side(c, back=True, **DEER4_PEAK['back']), DEER4_PEAK['back'], True)
        mir = getattr(c.F, 'mir', False)
        for v, nm in ((vm, 'hat_visor'), (vb, 'hat_peakb')):
            bot = v & ~roll(v, 0, -1); top2 = lit_rows(v, 2) & ~bot
            vt = ((ix % DEER4_TWEED) == 0) & v & ~bot & ~top2
            root = np.zeros((H, W), bool)
            if nm == 'hat_peakb':   # (round 4b, round 3's) the back peak's inner side where it hangs under the crown's foot beside the nape's
                # hair: lit in the highlight over its near-black bottom (the cloth's light step sits within 0.08 of the hat's median, 0.247)
                dx_ = -1 if mir else 1
                root = (v & ~bot & roll(bot, 0, -1) & ~(roll(v, 1, 0) & roll(v, -1, 0))) | (v & ~bot & ~roll(v, dx_, 0) & ~m & ~roll(bot, 0, 1))
                vcs = np.nonzero(v.any(0))[0]   # (the lock polish: the longer back peak's underside lies over the nape's hair for 2 more columns
                # from its inner side: the row over its near-black bottom lit there too)
                if len(vcs): ix0 = vcs.max() if mir else vcs.min(); root |= v & ~bot & roll(bot, 0, -1) & (np.abs(PX - ix0) <= 2)
            out += [part(nm, v & ~bot & ~top2 & ~vt & ~root, 'h2_hatb', ln, HAT_Z + 0.3, None, contour=0), part(nm + 'lit', top2 & ~root, 'h2_hatl', ln, HAT_Z + 0.31, None, contour=0),
                    part(nm + 'tw', vt & ~root, 'h2_hatn', ln, HAT_Z + 0.31, None, contour=0), part('hat_bind_out' if nm == 'hat_visor' else 'hat_peakbout', bot, 'h2_ink', ln, HAT_Z + 0.31)]
            if root.any(): out.append(part('hat_peakroot', root, 'h2_hatg', ln, HAT_Z + 0.315, None, contour=0))
            if nm == 'hat_visor' and c.fac == 'E':   # (round 4b, round 3's) the front peak's inner end facing E meets the shaded temple: the near-black
                # (painted after line_fix: force_ink)
                fr_ = v & ~roll(v, 1 if mir else -1, 0) & ~m
                if fr_.any(): p_ = part('hat_visorroot', fr_, 'h2_hatd', ln, HAT_Z + 0.32, None, contour=0); p_.force_ink = True; out.append(p_)
    else:
        v = visor_front(c, **(DEER4_PEAK_F if c.fac == 'S' else DEER4_PEAK_N)) & ~m
        if DEER4_BRIDGE: v = v | bridge(v, m)
        bot = v & ~roll(v, 0, -1); seam = v & roll(m, 0, 1) & ~bot
        vc = np.nonzero(v.any(0))[0]
        if c.fac == 'N' and DEER4_SEAM_END and len(vc): seam &= (PX >= vc.min() + DEER4_SEAM_END) & (PX <= vc.max() - DEER4_SEAM_END)
        vt = (((ix % DEER4_TWEED) == 0) | ((iy % DEER4_TWEED) == 2)) & v & ~bot & ~seam & ndi.binary_erosion(v, iterations=1)   # (off the peak's
        # outline ring: a mid tweed px at the peak's end beside the hair sat on its value by moonlight)
        hi = np.zeros((H, W), bool); bm = 'h2_ink'; bcont = 2   # (hi: the highlight over the near-black bottom; bm: the bottom row's material)
        if c.fac == 'N':
            if DEER4_NBOT == 'inkhi': hi = v & roll(bot, 0, -1) & ~bot
            elif DEER4_NBOT == 'light': bm = 'h2_hatl'; bcont = 0   # (no contour: the row itself is the edge)
        elif DEER4_SEND == 'hi' and len(vc):
            hi = v & roll(bot, 0, -1) & ~bot & ((PX < vc.min() + DEER4_SEND_N) | (PX > vc.max() - DEER4_SEND_N))
        vt &= ~hi & ~roll(bot, 0, -1) if (c.fac == 'N' and DEER4_NBOT == 'light') else ~hi   # (no tweed on the row over a light bottom: a mid px there sat
        # beside the lit row and broke it)
        if c.fac == 'S' and DEER4_FTOP:   # (the lock polish) the lit top surface (plain), the base-step front edge over the near-black bottom (the
            # ends' highlight ticks in place of the edge there)
            edge = v & ~bot & roll(bot, 0, -1) & ~hi; topp = v & ~bot & ~edge & ~hi
            out += [part('hat_visor', topp, 'h2_hatl', ln, HAT_Z + 0.3, None, contour=0),
                    part('hat_visoredge', edge, 'h2_hatb', ln, HAT_Z + 0.305, None, contour=0), part('hat_bind_out', bot, bm, ln, HAT_Z + 0.31, None, contour=bcont)]
        else:
            out += [part('hat_visor', v & ~bot & ~seam & ~vt & ~hi, 'h2_hatb', ln, HAT_Z + 0.3, None, contour=0), part('hat_visortw', vt, 'h2_hatn', ln, HAT_Z + 0.3, None, contour=0),
                    part('hat_visorseam', seam, 'h2_hatd', ln, HAT_Z + 0.305, None, contour=0), part('hat_bind_out', bot, bm, ln, HAT_Z + 0.31, None, contour=bcont)]
        if hi.any(): out.append(part('hat_visorhi', hi, 'h2_hatg', ln, HAT_Z + 0.307, None, contour=0))
    return out

HATS = {'cowboy': dict(label='Cowboy hat', fn=cowboy, keys=('hatColor', 'hat2'), over=True, defs={'hatColor': '#3a2416', 'hat2': '#d8ccb0'}),
        'witch': dict(label='Witch\u2019s hat', fn=witch, keys=('hatColor', 'hat2', 'metal'), over=False, defs={'hatColor': '#2a2236', 'hat2': '#7a4a98', 'metal': '#e6be46'}),
        'top': dict(label='Top hat', fn=top, keys=('hatColor', 'hat2'), over=False, defs={'hatColor': '#1c1a20', 'hat2': '#a83030'}),
        'straw': dict(label='Straw hat', fn=straw, keys=('hatColor', 'hat2'), over=True, defs={'hatColor': '#e8cc76', 'hat2': '#7a3a2a'})}
HATS.update({
    'beanie': dict(label='Beanie', fn=beanie, keys=('hatColor', 'hat2'), over=True, defs={'hatColor': '#381418', 'hat2': KNIT2_OF['beanie']}),
    'beret': dict(label='Beret', fn=beret, keys=('hatColor', 'hat2'), over=True, defs={'hatColor': '#2a2a3a', 'hat2': KNIT2}),
    'slouch': dict(label='Slouch beanie', fn=slouch, keys=('hatColor', 'hat2'), over=True, defs={'hatColor': '#2c2440', 'hat2': KNIT2_OF['slouch']}),
    'watchcap': dict(label='Watch cap', fn=watchcap, keys=('hatColor', 'hat2'), over=True, defs={'hatColor': '#1c2638', 'hat2': KNIT2_OF['watchcap']}),
    'toque': dict(label='Chef\u2019s hat', fn=toque, keys=('hatColor',), over=True, defs={'hatColor': '#cfc8b8'}),
    'furhat': dict(label='Fur hat', fn=furhat, keys=('hatColor', 'hat2'), over=True, defs={'hatColor': '#363230', 'hat2': KNIT2_OF['furhat']})})   # (round 4:
# a dark charcoal grey (#5c5650 sat 0.046 from his skin by moonlight, #4e4a46 0.059 from behind: his shaded neck reads 0.177), the critic: round 3's dark brown #3e3026 read as the default brown hair's own curls; the roll a taupe #7a6e60, round 3's tan)
HATS.update({
    'cap': dict(label='Cap', fn=cap, keys=('hatColor', 'hat2'), over=True, defs={'hatColor': '#4a1c1c', 'hat2': '#d8d0c0'}),
    'trucker': dict(label='Trucker cap', fn=trucker, keys=('hatColor', 'hat2', 'metal'), over=True, defs={'hatColor': '#1c2636', 'hat2': '#d8d0c0', 'metal': '#9a9aa2'}),
    'backcap': dict(label='Cap, backward', fn=backcap, keys=('hatColor', 'hat2', 'metal'), over=True, back=True, defs={'hatColor': '#22382a', 'hat2': '#d8d0c0', 'metal': '#9a9aa2'}),
    'peaked': dict(label='Peaked cap', fn=peaked, keys=('hatColor', 'hat2', 'metal'), over=True, defs={'hatColor': '#2e3448', 'hat2': '#1e1c22', 'metal': '#c8a040'}),
    'newsboy': dict(label='Newsboy cap', fn=newsboy, keys=('hatColor', 'hat2'), over=True, defs={'hatColor': '#3a3838', 'hat2': '#9a8e78'}),
    'flatcap': dict(label='Flat cap', fn=flatcap, keys=('hatColor', 'hat2'), over=True, defs={'hatColor': '#3a3e38', 'hat2': '#9a8e78'})})   # (the caps' lock
# polish, the critic: round 2's brown #463a2c sat on the default brown hair from behind and read as darker hair: a slate grey-green tweed, off
# the hair's hue; by moonlight from behind 0.090 from his shaded neck (#3e4034 olive 0.087, #424632 0.082, #4a4c3e 0.075)
HATS.update({
    'bucket': dict(label='Bucket hat', fn=bucket, keys=('hatColor', 'hat2'), over=True, defs={'hatColor': '#7a7458', 'hat2': '#c8bc9c'}),   # (round 2:
    # a mid khaki canvas, the coordinator's night note: round 1's olive #4a4a34 read by moonlight as the fedora's and bowler's dark dome with a
    # light rim; the binding a cream at its light step held, the lit edge the canvas's night value needs at the hair)
    'boater': dict(label='Straw boater', fn=boater, keys=('hatColor', 'hat2'), over=True, defs={'hatColor': '#c8a860', 'hat2': '#2a2a3a'}),
    'fedora': dict(label='Fedora', fn=fedora, keys=('hatColor', 'hat2'), over=True, defs={'hatColor': '#342e2a', 'hat2': '#8a7a62'}),
    'bowler': dict(label='Bowler', fn=bowler, keys=('hatColor', 'hat2'), over=True, defs={'hatColor': '#1e1c22', 'hat2': '#6a6070'}),
    'alpine': dict(label='Alpine hat', fn=alpine, keys=('hatColor', 'hat2'), over=True, defs={'hatColor': '#2c3824', 'hat2': '#9a4430'}),
    'tricorn': dict(label='Tricorn', fn=tricorn, keys=('hatColor', 'metal'), over=True, defs={'hatColor': '#1e1c22', 'metal': '#c8a040'})})
HATS.update({
    'hardhat': dict(label='Hard hat', fn=hardhat, keys=('hatColor',), over=True, defs={'hatColor': '#b8902c'}),
    'minerhat': dict(label='Miner\u2019s helmet', fn=minerhat, keys=('hatColor', 'hat2', 'metal'), over=True, defs={'hatColor': '#3e4a3a', 'hat2': '#2a2a2e', 'metal': '#8a8a90'}),
    'hood': dict(label='Hood', fn=hood, keys=('hatColor',), over=True, defs={'hatColor': '#4a4458'}),
    'sackhood': dict(label='Sack hood', fn=sackhood, keys=('hatColor', 'hat2'), over=True, defs={'hatColor': '#a08a60', 'hat2': '#5a4028'}),
    'balaclava': dict(label='Balaclava', fn=balaclava, keys=('hatColor',), over=True, defs={'hatColor': '#2a2a2e'}),
    'earmuffs': dict(label='Earmuffs', fn=earmuffs, keys=('hatColor', 'hat2'), over=True, defs={'hatColor': '#d0a8a0', 'hat2': '#4a3a40'}),   # (round 2:
    # a low hat from behind: the band over the crown, the overhead tools passed behind it and showed over it only, "one side only"; now drawn
    # in front at the wind-ups as every low hat's) (round 2b, the cold read: the wardrobe's pale grey #b8b0a0 with the dark grey band read as
    # headphones; a dusty rose fluff with a dark band. A dark red (#9a3c36) read best by day but sat on the hair's value by moonlight, night-hair
    # 0% lit; the pale picks pass: cream #ded2be the same)
    'deerstalker': dict(label='Deerstalker', fn=deerstalker, keys=('hatColor', 'hat2'), over=True, defs={'hatColor': '#9a8a68', 'hat2': '#5a4a38'})})
SAMPLE = ['cowboy', 'witch', 'top', 'straw']
BATCH1 = ['beanie', 'beret', 'slouch', 'watchcap', 'toque', 'furhat']
BATCH2 = ['cap', 'trucker', 'backcap', 'peaked', 'newsboy', 'flatcap']
BATCH3 = ['bucket', 'boater', 'fedora', 'bowler', 'alpine', 'tricorn']
BATCH4 = ['hardhat', 'minerhat', 'hood', 'sackhood', 'balaclava', 'earmuffs', 'deerstalker']

# ---------------------------------------------------------------- the sprite, the cut and the paste (hair2v's machinery)
KIND = {'head': 1, 'ear': 2}
CUT_RGBA = (255, 0, 255, 255)
CUT_REACH_OF = {'flatcap': 22, 'newsboy': 20, 'bucket': 18}   # (batch 2) a low cap: the mohawk's crest stands more than 14 px over its front
CUT_REACH = 14   # px round the head and the hat in which the hair above the hat's lowest row is cut

def hat_parts(F, hid):
    c = hairs2.HC(F); return HATS[hid]['fn'](c)

def rend(parts):
    return np.array(S.bolden(X2.render(parts, (), [], bold=True)))

def off(F): return (-1 if F.mir else 1) * F.hox, F.hy

_SPR = {}
_BK = {}
def bow_of(F, hid=None, body=None):
    """side on, the reach's two deepest frames: the brim's front share there (the longest that keeps every hat px a px off the cell's two
    edge columns, `bow_k`); elsewhere False"""
    if not (F.side and tuple(F.frame) in BOW_FRAMES): return False
    return bow_k(hid, body or F.body, F) if hid else True

def bow_k(hid, body, F):
    k = (hid, body, F.fac, tuple(F.frame))
    if k in _BK: return _BK[k]
    ref = HV.pitch_ref(body)[(F.fac, F.pitch)]; got = BOW_KS[-1]
    for share in BOW_KS:
        a = hatmask(paste(sprite(hid, body, ref, share), F, F.zk))[:FH]
        if not (a[:, :2].any() or a[:, -2:].any()): got = share; break
    _BK[k] = got; return got

DRAPE = {'hood': 62.0}   # (batch 4 round 3) a covering's drape: from this head row down, off the head, it takes DRAPE_Z (sprite())
DRAPE_Z = 44.0
CLIP_VAR = {'newsboy': {'rod': 'clear'}, 'hood': {'strike': 'auto'}, 'sackhood': {'strike': 'auto'}, 'balaclava': {'strike': 'auto'}}   # (round 3: the hood's
# side-on 'hug' dropped for DRAPE and 'auto': 0 px off the everyday hood at the strike's first frame and at its end, 9-13 px off the drape's back
# edge on the two wind-up frames, each its own head pitch)   # (the coordinator's ruling on the newsboy's round 3, STANDARD 7's per-clip shape) side on, a shape
# a clip holds from its first frame to its last: the newsboy's puff 2 px clear of the rod through the whole rod clip (the rod's power is a held pose);
# (batch 4, the coordinator's ruling 3) the hood's back drawn up off the club through the strike clip (side on the club rests on the shoulder
# behind the neck at the wind-up: HOOD_S_HUG)
CLIP_VAR_S = {'sackhood': {'strike': 'auto', 'pick': 'auto60'}, 'balaclava': {'strike': 'auto', 'pick': 'auto60'}}
# (batch 4 round 2) front on the clips where the rod or the club is raised beside the face on the wearer's right, or the pick is held up
# under the chin: the covering's cloth drawn in off the tool (hug_keep); 'auto60' only under head row 60 (the pick's head under the chin at
# its lift; over the crown the raised pick crosses the dome in front, and drawn in there the dome lost a corner)
CLIP_VAR_N = {'sackhood': {'rod': 'auto', 'strike': 'auto'}, 'balaclava': {'rod': 'auto', 'strike': 'auto'},
              }   # (the lock polish: the hood's and the earmuffs' entries replaced by TOOL_CUT, the frame's own cut) (the earmuffs: from behind the club raised beside the head passes the right muff's rim; (round 3b)
# the bigger cloud muff's lower lump the rod's too, 2 px a frame at N2 and N8)
# (batch 4 round 2) from behind, through the clips where the right hand holds the rod or the club raised beside the head: the covering's side on
# the wearer's right (the screen's right from behind) drawn in to the head and the neck, as the raised arm gathers the cloth there (hug_keep)
def var_of(F, hid):
    v = (CLIP_VAR if F.side else CLIP_VAR_N if F.fac == 'N' else CLIP_VAR_S).get(hid, {}).get(F.frame[0])
    return f'auto:{F.frame[0]}:{v[4:] or 0}' if v and v.startswith('auto') else v
_HK = {}
def hug_keep(body, fac, pitch, clip, F0):
    """(batch 4 round 2, a covering's per-clip shape 'auto') the px a covering may keep through a clip, in the sprite of that facing and pitch:
    in every frame of the clip with that facing and pitch, on the bare figure (a px round: fig_of, the figure's own) or 3+ px (chessboard) off
    the tool as it shows (its front part, and its back part where the figure does not hide it); each frame moved back by the head's offset"""
    k = (body, fac, pitch, clip)
    if k in _HK: return _HK[k]
    fr = HV.frames(body); tf = HV.tool_frames(body); keep = np.ones((H, W), bool); x0, y0 = off(F0)
    for i in range(pl2x.CLIPS[clip]['n']):
        F = fr[(clip, fac, i)]
        if F.pitch != pitch: continue
        t = tf[(clip, fac, i)]; bf = bare_fig(body, clip, fac, i); shown = t['tool'] | (t['tool_back'] & ~bf)
        if fac == 'N': shown = (tool_back(body, clip, i)[0][..., 3] > 0) & ~t['player']   # (from behind the shared sheet's whole tool, its smear
        # too, where the frame's player does not hide it: the hat rule's reading)
        if fac in 'WE': shown = t['tool'] | t['tool_back']   # (side on the check holds the tool off the covering over the head whatever its depth)
        if not shown.any(): continue
        ok = ndi.binary_dilation(bf, K8, iterations=1) | (ndi.distance_transform_cdt(~shown, metric='chessboard') >= 3)
        x, y = off(F); keep &= roll(ok, -int(x - x0), -int(y - y0))
    _HK[k] = keep; return keep
def spr(hid, body, F):
    """the sprite a frame pastes: its facing's and pitch's, the reach's bow, the clip's shape"""
    return sprite(hid, body, HV.pitch_ref(body)[(F.fac, F.pitch)], bow_of(F, hid, body), var_of(F, hid))
def sprite(hid, body, F0, bow=False, var=None):
    """the hat on F0's head (its facing and pitch; bow: the reach's bowed brim; var: a clip's own shape), drawn on the bald head: {rgba, z,
    kind (0 the hat, 3 the hair's cut), off, hat}"""
    key = (hid, body, F0.fac, F0.pitch, bow, var)
    if key in _SPR: return _SPR[key]
    F = S.build(body, F0.fac, F0.frame, 'base_' + body, None); F.lag = (0, 0, 0); F.bow = bow; F.var = var
    head = [p for p in F.parts if p.name in KIND]; hp = hat_parts(F, hid)
    keep = None
    if var and var.startswith('auto:'):   # (batch 4 round 2) the clip's own shape: the covering drawn in off its tools (hug_keep)
        _, clip_, y0_ = var.split(':'); keep = hug_keep(body, F0.fac, F0.pitch, clip_, F0)
        if int(y0_): keep = keep | (hspace(hairs2.HC(F))[1] < int(y0_))   # (only under that head row)
        for p in hp: p.mask = p.mask & keep
    A = rend(head); B = rend(head + hp)
    z = np.full((H, W), -1e9, np.float32); own = np.zeros((H, W), bool)
    for p in sorted(head + hp, key=lambda q: q.z): z[p.mask] = p.z; own = np.where(p.mask, p.name.startswith('hat'), own)
    hat = ((A != B).any(-1) | own) & (B[..., 3] > 0)
    if keep is not None: hat &= keep   # (the bold outline's doubled px past a drawn-in edge too)
    ln = [p for p in hp if p.name == 'hat_line']
    if ln:
        brim = np.zeros((H, W), bool)
        for p in hp:
            if p.name in BRIM_PARTS: brim |= p.mask
        lrgb = X2.hx(RAMPS[ln[0].mat][X2.FLOOR.get(ln[0].mat, 1)])
        B0 = B; B = line_fix(B.copy(), hat, brim, lrgb, ends=hid in ENDS_FIX)
        if hid in CALM_BILL and (F.side or hid in CAP_BILL_F):   # (the caps' lock polish) the bill's line a step down (front on too where
            # the bill is widened: its drooped ends past the head showed it as two pale tips)
            vz = np.zeros((H, W), bool)
            for p in hp:
                if p.name in VISOR_PARTS: vz |= p.mask
            got = ndi.binary_dilation(vz, iterations=2) & (B[..., :3] == np.array(lrgb, np.uint8)).all(-1) & (B0[..., :3] != B[..., :3]).any(-1)
            B[got, :3] = X2.hx(RAMPS[ln[0].mat][max(1, X2.FLOOR.get(ln[0].mat, 1) - 1)])
        if hid in CORNER_FIX:   # (the chef's hat's lock polish) the bold outline doubles at the band's lower corners and line_fix lit those
            # px, so the lit line's corner stuck out 1-2 px past the band (the critic's framed label): a line px on or under the near-black
            # bottom line's row (per column; past its ends, its end column's) is that line
            bm = np.zeros((H, W), bool)
            for p in hp:
                if p.name == 'hat_bind_out': bm |= p.mask
            bcols = np.nonzero(bm.any(0))[0]
            if len(bcols):
                top_ = np.full(W, H, int)
                for x in bcols: top_[x] = int(np.nonzero(bm[:, x])[0].min())
                top_[:bcols.min()] = top_[bcols.min()]; top_[bcols.max() + 1:] = top_[bcols.max()]
                B[(B[..., :3] == np.array(lrgb, np.uint8)).all(-1) & hat & (PY >= top_[None, :]), :3] = BRIM_INK
                # the band's four corners in its outline columns take the line (inside the band's silhouette, no corner past it): the pale
                # whites at night (night-skin on the first pick, the boundary test): the outline px at the corner sat 0.05-0.06 from the
                # shaded hair under the puff's overhang, with no line within a px (round 2's last FAIL, 2 px a frame facing S)
                bnd = [p.mask for p in hp if p.name == 'hat_band']
                yb_ = int(top_[bcols].min()) - 1; xs_ = np.nonzero(hat[yb_])[0]   # the lit bottom line's row: to the band's outline at both ends
                for x in ((xs_.min(), xs_.max()) if len(xs_) else ()): B[yb_, x, :3] = lrgb
                if bnd and bnd[0].any() and len(xs_) and not F.side:   # the band's top row in the same outline columns (front and back: side on
                    # the puff meets the band flush, and a lit px there stood out past the puff's edge)
                    yt_ = int(np.nonzero(bnd[0].any(1))[0].min())
                    for x in (xs_.min(), xs_.max()):
                        if hat[yt_, x] and hat[yt_ + 1, x]: B[yt_, x, :3] = lrgb
    if hid in EDGE_CLEAN and ln: B, hat = edge_clean(B, hat, hp, lrgb)
    if hid in INK_LINE:   # (batch 4 round 2) the outline steps of the hat's colours in the near-black brim line
        outc = [np.array(X2.hx(RAMPS[m_][0]), np.uint8) for m_ in ('h2_hat', 'h2_hat2')]
        B = B.copy(); B[hat & ((B[..., :3] == outc[0]).all(-1) | (B[..., :3] == outc[1]).all(-1)), :3] = BRIM_INK
    fi = [p for p in hp if getattr(p, 'force_ink', False)]
    if fi:   # (round 3b) a part painted the near-black after line_fix (the deerstalker's front peak root facing E)
        B = B.copy()
        for p in fi: B[p.mask & hat, :3] = BRIM_INK
    if hid in MUFF_BREAK:   # (round 3b, the coordinator: the earmuffs' near-black ring read as a headphone cup) the ring broken at the lumps'
        # crests wherever the muff cannot lie on skin: where the px beside it outside the hat is the background (past the bald head's own
        # silhouette) or the scalp (over MUFF_SCALP: hair in every style); there the crest's outline px take the fluff's colour beside them.
        # Where the muff can lie on skin (the cheek, the jaw, the neck) the near-black stays: by moonlight the pale fluff sits on the skin's value
        hsil = np.zeros((H, W), bool)
        for p in head: hsil |= p.mask
        hy_ = hspace(hairs2.HC(F))[1]; ink = hat & (B[..., :3] == np.array(BRIM_INK, np.uint8)).all(-1)
        okz = ndi.binary_dilation(~hat & ~hsil, structure=C4) | (hy_ < MUFF_SCALP[F.fac in 'WE'])
        sil = ndi.binary_dilation(hat & ~ndi.binary_erosion(hat, structure=C4), iterations=1)
        cz = np.zeros((H, W), bool)
        for p in hp:
            if p.name == 'hat_muff' and getattr(p, 'crest', None) is not None: cz |= ndi.binary_dilation(p.crest, iterations=1)
        brk = ink & okz & sil & cz; B = B.copy()
        bd = np.zeros((H, W), bool)
        for p in hp:
            if p.name in ('hat_band', 'hat_bandedge'): bd |= p.mask
        bink = ink & okz & ndi.binary_dilation(bd, iterations=2) & ~cz & (hy_ < MUFF_BAND_INK[F.fac in 'WE'])   # (its lowest rows by the muffs keep the
        # near-black: there the band can lie on the temple's or the ear's skin)
        bink &= ~ndi.binary_dilation(np.logical_or.reduce([p.mask for p in hp if p.name == 'hat_muff']), iterations=1)
        B[bink, :3] = X2.hx(RAMPS[MUFF_BAND_EDGE][HELD[MUFF_BAND_EDGE]])   # (the band's edges a step under the fluff, never the near-black: the coordinator)
        for _ in range(3):   # (the bold outline doubles a crest's edge: the inner px takes the fluff beside it, then the outer one the inner's)
            done = np.zeros((H, W), bool)
            for y, x in zip(*np.nonzero(brk)):
                for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                    yy, xx = y + dy, x + dx
                    if 0 <= yy < H and 0 <= xx < W and hat[yy, xx] and not brk[yy, xx] and not (B[yy, xx, :3] == np.array(BRIM_INK, np.uint8)).all():
                        B[y, x, :3] = B[yy, xx, :3]; done[y, x] = True; break
            brk &= ~done
            if not brk.any(): break
    if hid in DRAPE:   # (batch 4 round 3, the critic's first fix on the hood) the drape lies on the shoulders, under the arms: its px off the head
        # (below the jaw, not over the head part) take a depth over the torso's (40) and under the near arm's (46) and hand's (47), so where the
        # hand and the arm come in front (the club raised over the shoulder at the strike's wind-up side on) the paste cuts the cloth the way it
        # cuts the hair, and the hand reads over it; the everyday drape stays through every clip (round 2's HOOD_S_HUG dropped a fifth of the
        # hood at the strike's first frame and put it back at its end)
        hd_ = np.zeros((H, W), bool)
        for p in head: hd_ |= p.mask if p.name == 'head' else False
        z = np.where(hat & ~ndi.binary_dilation(hd_, iterations=1) & (hspace(hairs2.HC(F))[1] >= DRAPE[hid]), DRAPE_Z, z)
    if hid in ZFIX: z = np.where(hat & ~own & (z > -1e8), HAT_Z + 0.6, z)   # (batch 3) a hat px over the head part (the hat's outline drawn on
    # the head) kept the head's depth, so the paste dropped it and the hair showed through (the bucket's brim side on, 1 px)
    z = np.where(hat & (z < -1e8), HAT_Z + 0.6, z)   # (the bold outline's doubled pixels lie outside every part: the hat's depth, or the
    # paste dropped them and the hair showed through where the cut had left them to the hat)
    rgba = np.where(hat[..., None], B, 0).astype(np.uint8); kind = np.where(hat, 0, -1).astype(np.int8)
    hd = np.zeros((H, W), bool)
    for p in head: hd |= p.mask
    near = ndi.binary_dilation(hd | hat, iterations=CUT_REACH_OF.get(hid, CUT_REACH)); cut = np.zeros((H, W), bool)
    for x, y in seat_line(hat, hid).items(): cut[:y + 1, x] = True
    cut &= near & ~hat
    if hid in NO_CUT: cut[:] = False   # (batch 4: the earmuffs cut no hair)
    if hid in COVER: cut = ~hat   # (batch 4: a covering gathers all the hair in; layer() fills the rest of the cell too)
    rgba[cut] = CUT_RGBA; kind[cut] = 3
    zz = np.where(hat, z, -1e9).astype(np.float32)
    sh = brow_shade(hid, F, hp, hat, hd) if hid in BROW_SHADE else None
    if sh is not None and sh.any():   # (kind 4: no part of the hat, so the paste's clean-up and every check that reads the hat skips it)
        rgba[sh, :3] = SHADE_RGB; rgba[sh, 3] = SHADE_A; kind[sh] = 4; zz[sh] = HAT_Z + 0.3
    out = dict(rgba=rgba, z=zz, kind=kind, off=off(F), hat=hat)
    _SPR[key] = out
    return out

EDGE_CLEAN = ('boater',)   # (batch 3's lock polish, the critic: the boater's brim edge ragged and bitten, METHOD step 5) the brim's bottom edge
# rebuilt after the render as one clean stair: the near-black bottom row, the lit line one px over it, nothing under it
BRIM_GEO = ('hat_brim', 'hat_bind', 'hat_line', 'hat_bind_out')
def clean_profile(yb):
    """{column: the brim's lowest row} over its columns -> the same as one clean arc: unimodal (from each tip inward a notch up between
    deeper rows is filled, the middle at the lowest row) and on each side the runs that step one row apart sorted shortest at the tip
    (a 2-1-2 stair read as a bite)"""
    xs = sorted(yb); v = [yb[x] for x in xs]; M = max(v)
    i0 = v.index(M); i1 = len(v) - 1 - v[::-1].index(M)
    def side(s):
        cur = -10 ** 6; o = []
        for y in s: cur = max(cur, y); o.append(cur)
        runs = []
        for y in o:
            if runs and runs[-1][0] == y: runs[-1][1] += 1
            else: runs.append([y, 1])
        seg = [0]
        for k in range(1, len(runs)):
            if runs[k][0] - runs[k - 1][0] != 1: seg.append(k)
        seg.append(len(runs))
        for a_, b_ in zip(seg[:-1], seg[1:]):
            ls = sorted(r[1] for r in runs[a_:b_])
            for r, l in zip(runs[a_:b_], ls): r[1] = l
        return [y for y, l in runs for _ in range(l)]
    out = side(v[:i0]) + [M] * (i1 - i0 + 1) + side(v[i1 + 1:][::-1])[::-1]
    return dict(zip(xs, out))
def edge_clean(B, hat, hp, lrgb):
    """(EDGE_CLEAN) the brim's bottom edge as drawn by its parts (no bold-outline doubling under it), its profile made one clean arc
    (clean_profile); per column the near-black bottom px, the lit line straight over it, the binding over that where the line or the
    near-black had doubled; what the brim had under the clean bottom dropped; a line px on the silhouette's side is its outline"""
    geo = np.zeros((H, W), bool)
    for p in hp:
        if p.name in BRIM_GEO: geo |= p.mask
    cols = np.nonzero(geo.any(0))[0]
    if not len(cols): return B, hat
    B = B.copy(); hat = hat.copy(); ink = np.array(BRIM_INK, np.uint8); ln = np.array(lrgb, np.uint8)
    bm = [p for p in hp if p.name == 'hat_bind']; brgb = np.array(X2.hx(RAMPS[bm[0].mat][X2.FLOOR.get(bm[0].mat, 3)]), np.uint8) if bm else ln
    out_c = np.array(X2.hx(RAMPS['h2_hat'][0]), np.uint8)
    yc = clean_profile({int(x): int(np.nonzero(geo[:, x])[0].max()) for x in cols})
    for x, y in yc.items():
        for yy in range(y + 1, min(H, y + 4)):
            if hat[yy, x]: hat[yy, x] = False; B[yy, x] = 0
        hat[y, x] = True; B[y, x, :3] = ink; B[y, x, 3] = 255
        if y - 1 >= 0 and hat[y - 1, x]: B[y - 1, x, :3] = ln
        if y - 2 >= 0 and hat[y - 2, x] and ((B[y - 2, x, :3] == ink).all() or (B[y - 2, x, :3] == ln).all()): B[y - 2, x, :3] = brgb
    zone = np.zeros((H, W), bool); zone[:, cols.min():cols.max() + 1] = True; zone &= PY >= int(np.nonzero(geo.any(1))[0].min())
    side_ = hat & zone & (~roll(hat, 1, 0) | ~roll(hat, -1, 0)) & (B[..., :3] == ln).all(-1)
    B[side_, :3] = out_c
    return B, hat

def brow_shade(hid, F, hp, hat, hd):
    """(the caps' lock polish) facing S, the brim's soft shadow on the brow: in each column of the bill, the px straight under the hat's
    lowest px, where the bald head lies (on the skin or any fringe over it; never in the air past the head's sides): one row"""
    if F.side or F.fac != 'S': return None
    bill = np.zeros((H, W), bool)
    for p in hp:
        if p.name in ('hat_visor', 'hat_visoredge', 'hat_visorg'): bill |= p.mask
    out = np.zeros((H, W), bool)
    for x in np.nonzero(bill.any(0))[0]:
        y = int(np.nonzero(hat[:, x])[0].max()) + 1
        if y < H and hd[y, x] and not hat[y, x]: out[y, x] = True
    return out

CUT_SIDE_OF = {'flatcap': 10, 'newsboy': 10}   # (batch 2) a short-fronted cap: the mohawk's crest, tallest over the brow side on, poked out
# 2-3 px in front of the brim's lip past the 6 px
CUT_SIDE = 6   # px past the hat's own columns on each side where the hair above its end's lowest row is cut too (the space buns and an afro
# beside a narrow brim poked out over it)
def seat_line(hat, hid=None):
    """per column, the row down to which the hair is cut: the hat's lowest row in each of its columns, and CUT_SIDE px past them on each
    side the lowest row of its outermost column"""
    xs = np.nonzero(hat.any(0))[0]; out = {}
    if not len(xs): return out
    for x in xs: out[int(x)] = int(np.nonzero(hat[:, x])[0].max())
    for k in range(1, CUT_SIDE_OF.get(hid, CUT_SIDE) + 1):
        if xs.min() - k >= 0: out[int(xs.min() - k)] = out[int(xs.min())]
        if xs.max() + k < W: out[int(xs.max() + k)] = out[int(xs.max())]
    return out

HAT_CLEAN_CANFAIL = ('cowboy', 'm', ('axe', 'W', 5))   # (the can-fail's frame, a hand cutting the hat; none of the installed hats has a 1-2 px piece
# away from a cut, so round 2's clean-up changed none of their sheets (measured Dec 12): the can-fail plants one, `plant_speck`)
CUT_LAST = [None]   # the last paste's cut (the hat's pixels a part in front dropped), for `cleanup_reach`
def plant_speck(sp):
    """the can-fail's sprite: a lone hat px 3 rows over the hat's top, over its middle (a speck no cut is near)"""
    sp = dict(sp); a = sp['rgba'].copy(); z = sp['z'].copy(); kd = sp['kind'].copy(); hm = sp['hat']
    ys, xs = np.nonzero(hm); y, x = int(ys.min()) - 3, int(np.median(xs))
    a[y, x] = a[ys.min(), xs[np.argmin(ys)]]; z[y, x] = HAT_Z + 1.0; kd[y, x] = 0
    sp.update(rgba=a, z=z, kind=kd); return sp
def cleanup_reach(hid, body, clean=None, only=None, plant=False):
    """(the paste's clean-up, Dec 12; hair2v.cleanup_reach for a hat) on each frame a part in front cuts, the pixels the clean-up drops lie
    beside the cut (a piece of 1-2 px is dropped only where it touches the cut's 8-neighbours). -> (frames with a cut, [faults])"""
    fr = HV.frames(body); bad = []; n = 0
    for k in (only or sorted(fr)):
        F = fr[k]; sp = spr(hid, body, F)
        if plant: sp = plant_speck(sp)
        a = paste(sp, F, F.zk, clean=clean); cutm = CUT_LAST[0]
        if cutm is None: continue
        a0 = paste(sp, F, F.zk, clean='none'); n += 1
        d = (a != a0).any(-1)
        if not d.any(): continue
        dist = ndi.distance_transform_cdt(~cutm, metric='chessboard'); lab, _ = ndi.label(d, structure=K8)
        far = [j for j in range(1, lab.max() + 1) if dist[lab == j].min() > 1]   # a dropped piece none of whose px is beside the cut
        if far: bad.append(f'{k[0]} {k[1]}{k[2]}: {len(far)} piece(s) dropped {int(max(dist[lab == j].min() for j in far))} px from the cut')
    return n, bad

def paste(sp, F, zk=None, clean=None):
    """the sprite on frame F at the head's whole-pixel offset, cut where the frame has a part of a higher depth in front (the cut kept).
    clean: hair2v.PASTE_CLEAN's modes ('near', the default: the clean-up only beside the cut; 'whole': round 2's, every small piece of the
    whole sprite on a frame a hand cuts, a one-frame flicker)"""
    fz = (zk if zk is not None else HV.zmap(F))[0]
    (x, y), (x0, y0) = off(F), sp['off']; dx, dy = int(x - x0), int(y - y0)
    out = np.zeros((H, W, 4), np.uint8)
    ys, xs = np.nonzero(sp['rgba'][..., 3]); y2, x2 = ys + dy, xs + dx
    ok = (y2 >= 0) & (y2 < H) & (x2 >= 0) & (x2 < W); ys, xs, y2, x2 = ys[ok], xs[ok], y2[ok], x2[ok]
    sk = sp['kind'][ys, xs]; keep = (sk == 3) | (sp['z'][ys, xs] > fz[y2, x2])
    out[y2[keep], x2[keep]] = sp['rgba'][ys[keep], xs[keep]]
    CUT_LAST[0] = None
    if (~keep & (sk == 0)).any():   # (where a hand cuts it, no hat pixel is left alone: hair2v.paste's rule, only beside the cut)
        cutm = np.zeros((H, W), bool); cutm[y2[~keep & (sk == 0)], x2[~keep & (sk == 0)]] = True; CUT_LAST[0] = cutm
        mode = clean or HV.PASTE_CLEAN
        if mode == 'none': return out
        hat = hatmask(out); lab, n = ndi.label(hat, structure=K8)   # (the brow's shade is no part of the hat: never dropped as a piece)
        if n:
            sz = ndi.sum(hat, lab, range(1, n + 1))
            near = None if mode == 'whole' else ndi.binary_dilation(cutm, structure=K8)
            for j in np.nonzero(sz <= 2)[0] + 1:
                if near is None or (near & (lab == j)).any(): out[lab == j] = 0
    return out

def is_cut(a): return (a[..., 0] == 255) & (a[..., 1] == 0) & (a[..., 2] == 255) & (a[..., 3] > 0)
SHADE_SKIP = [True]   # (the shade-skip can-fail turns it off: hatmask then counts the brow's shade as the hat)
def is_shade(a):
    """the brow's soft shadow (BROW_SHADE): see-through px in SHADE_RGB at SHADE_A, no part of the hat"""
    return (a[..., 3] == SHADE_A) & (a[..., 0] == SHADE_RGB[0]) & (a[..., 1] == SHADE_RGB[1]) & (a[..., 2] == SHADE_RGB[2])

# ---------------------------------------------------------------- the tool in front of a low hat (the hat rule's crossing, facing N)
OVER_CLIPS = ('axe', 'pick', 'hoe')
_TB = {}
def tool_back(body, c, i):
    """facing N, the tool's back part as the shared tool sheet has it (the whole tool, what the body hides of it too: pl2x.tool_layers),
    in the body frame's coordinates (96 x H): (rgba, its head's mask, the axe's/pick's/hoe's iron), cached"""
    k = (body, c, i)
    if k in _TB: return _TB[k]
    os.makedirs(os.path.join(RUN, 'cache'), exist_ok=True); pk = os.path.join(RUN, 'cache', f'tb_{body}_{c}.pkl')
    if os.path.exists(pk):
        for kk, v in pickle.load(open(pk, 'rb')).items(): _TB[kk] = v
        if k in _TB: return _TB[k]
    got = {}
    for j in range(pl2x.CLIPS[c]['n']):
        G = S.build(body, 'N', (c, j), 'base_' + body, None); im = np.array(S.draw(body, 'N', (c, j), 'base_' + body, None, G))
        back, lay, front = pl2x.tool_layers(G, im)
        b = back[:, pl2x.TOX:pl2x.TOX + W].copy()
        th = np.zeros((H, W), bool)
        for p in G.parts:
            if p.name in S.TOOL_PARTS and p.name not in ('haft', 'grip'): th |= p.mask
        got[(body, c, j)] = (b, th & (b[..., 3] > 0))
    pickle.dump(got, open(pk, 'wb')); _TB.update(got)
    return _TB[k]

WOOD = {tuple(pl2x.TOOL_PAL[k]) for k in 'KDML'}
WINDUP = (2, 3)   # the overhead tools' wind-up frames facing N (the tool leant back over the crown, nearest the camera from behind)
def over_of(hid, body, c, i, F, L):
    """over_frame with ONE DEPTH across the wind-up (the chef's hat's lock polish, the critic: the pick was drawn in front at N2 and hidden
    at N3, so between the frames it passed through the head): on a hat outside the locked sample, where the tool is drawn in front on one
    wind-up frame of a clip, it is drawn in front on the other too, even where the hat would hide it wholly there"""
    ov = over_frame(hid, body, c, i, F, L)
    if ov or hid in SAMPLE or c not in OVER_CLIPS or i not in WINDUP or F.fac != 'N' or not HATS[hid].get('over'): return ov
    j = WINDUP[1] if i == WINDUP[0] else WINDUP[0]; G = HV.frames(body)[(c, 'N', j)]
    Lj = paste(sprite(hid, body, HV.pitch_ref(body)[('N', G.pitch)], bow_of(G, hid, body)), G, G.zk)
    return over_frame(hid, body, c, i, F, L, force=True) if over_frame(hid, body, c, j, G, Lj) else None

def over_frame(hid, body, c, i, F, L, force=False):
    """a low hat's frame facing N with an overhead tool: the tool in front of it (HATS2.md). Where the tool's head stands over the skull's
    top the hat is cut (#ff00ff: the game's own tool, its grade's metal, shows through, the hair cut too); below the skull's top, where the
    base's head lies over the tool, the layer paints the tool's haft (the wood: the metal is regraded by the engine, the wood is not)
    from the shared sheet's back part down to the nape. -> (L, the painted px, the cut px), or None where no tool stands over the hat"""
    if not HATS[hid].get('over') or c not in OVER_CLIPS or F.fac != 'N': return None
    tb, th = tool_back(body, c, i); T = tb[..., 3] > 0
    if not T.any(): return None
    hat = hatmask(L)
    fr = HV.frames(body); G = fr[(c, 'N', i)]
    top = int(np.nonzero(HV.tool_frames(body)[(c, 'N', i)]['head'].any(1))[0].min())
    if not (ndi.binary_dilation(T, K8, iterations=2) & hat).any(): return None   # (clear of the hat: nothing to do)
    seen = T & ~HV.tool_frames(body)[(c, 'N', i)]['player'] & ~hat
    if not force and not (ndi.binary_dilation(seen, K8, iterations=2) & hat).any(): return None   # (wholly hidden by the hat as the rig has it, behind the
    # head: the axe's head at its lift under the crown's top, the haft's end as it swings down in front)
    if not (T & (PY < top)).any(): return None   # (the tool held low, under the skull's top: behind the head, the hat over it)
    L = L.copy(); t = HV.tool_frames(body)[(c, 'N', i)]; body_ = t['player']
    nape = int(np.nonzero(t['head'].any(1))[0].max())
    if hid in COVER: nape = max(nape, int(np.nonzero(hat.any(1))[0].max()))   # (batch 4: a covering reaches past the nape to the shoulders' tops:
    # the tool painted in front down to its lowest row, or it lay partly in front of the covering and partly behind it)
    T &= PY <= nape   # (the tool from its top down to the nape: under it the neck and the back, where the raised arms show)
    cutm = T & ~body_   # where nothing of the body lies over the tool (over the skull's top): the hat and the hair give way to the game's tool
    key = tb[..., 0].astype(int) << 16 | tb[..., 1].astype(int) << 8 | tb[..., 2]
    paint = T & body_   # where the body lies over it: the layer paints the tool, copied from the shared sheet (the haft, and the axe's head
    # where it reaches under the skull's top: its metal in the iron keys, which the engine must regrade with the tool's grade: HATS2.md)
    L[cutm] = CUT_RGBA
    L[paint] = tb[paint]
    return L, paint, cutm

def X2_lum(a): return a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114

# ---------------------------------------------------------------- the layers
TOOL_CUT = {'hood': {'S': ('rod', 'strike'), 'N': ('rod', 'strike')}, 'earmuffs': {'N': ('rod', 'strike')}}   # (the lock polish, the coordinator:
# the per-clip scoops front on and from behind took a fifth of the hood at the strike's first frame, before the club rose, and a notch at the
# right shoulder from behind: a pop, STANDARD 7) frame by frame instead: where THIS frame's tool (as it shows) comes within 2 px of the hat's
# px off the bare figure, those px give way (the cloth pushed aside by the club and the arm raising it); the arm and hand cut it by the paste's
# depth (DRAPE). Nothing changes before the tool arrives
def tool_cut(hid, body, F, L):
    """the frame's own cut (TOOL_CUT): the hat px off the bare figure within 2 px (chessboard) of the frame's tool as shown, dropped -> L"""
    c, i = F.frame
    if c not in TOOL_CUT.get(hid, {}).get(F.fac, ()): return L
    t = HV.tool_frames(body)[(c, F.fac, i)]; bf = bare_fig(body, c, F.fac, i)
    shown = (tool_back(body, c, i)[0][..., 3] > 0) & ~t['player'] if F.fac == 'N' else t['tool'] | (t['tool_back'] & ~bf)
    if not shown.any(): return L
    drop = hatmask(L) & ~ndi.binary_dilation(bf, K8, iterations=1) & (ndi.distance_transform_cdt(~shown, metric='chessboard') < 3)
    if not drop.any(): return L
    L = L.copy(); L[drop] = CUT_RGBA if hid in COVER else 0
    return L
def layer(hid, body, F):
    sp = spr(hid, body, F)
    L = tool_cut(hid, body, F, paste(sp, F, F.zk))
    c, i = F.frame
    ov = over_of(hid, body, c, i, F, L)
    L = ov[0] if ov else L
    if hid in COVER: L = L.copy(); L[L[..., 3] == 0] = CUT_RGBA   # (batch 4: every px of the cell the covering does not draw is the cut)
    return L

def sheets(hid, body):
    fr = HV.frames(body); out = {}
    for g, clips in pl2x.GROUPS.items():
        w, h = pl2x.group_size(g); sh = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        for c in clips:
            if c not in pl2x.DRAWN: continue
            cl = pl2x.CLIPS[c]
            if c == 'strike': S.WEAPON[0] = 'club'
            for k, fac in enumerate(FACINGS):
                for i in range(cl['n']):
                    a = layer(hid, body, fr[(c, fac, i)])
                    sh.alpha_composite(Image.fromarray(a[:FH], 'RGBA'), (i * W, (cl['row'] + k) * FH))
        out[g] = sh
    return out

def sheet_name(hid, g, body): return f'pl2_hat_{hid}' + ('' if g == 'move' else '_' + g) + f'_{body}.png'
def write(hid, out=None):
    out = out or os.path.join(RUN, 'layers'); os.makedirs(out, exist_ok=True)
    for body in ('m', 'f'):
        for g, im in sheets(hid, body).items(): im.save(os.path.join(out, sheet_name(hid, g, body)), optimize=True)
    return out

# ---------------------------------------------------------------- the look as the game stacks it (for the sheets and the checks)
DEF_HAIR = {'m': 'short', 'f': 'pixie'}
def recolour(a, cols):
    out = a.copy()
    for slot, hx_ in cols.items():
        base = HI.ramp2(pl2x.SLOT[slot], HI.kind2(slot)); to = HI.ramp2(X2.hx(hx_), HI.kind2(slot))
        for f, t in zip(base, to):
            m = (a[..., 0] == f[0]) & (a[..., 1] == f[1]) & (a[..., 2] == f[2]) & (a[..., 3] > 0); out[m, :3] = t
    return out

def figure(hid, body, c, fac, i, hair=None, outfit=None, cols=None, hair_dye=None):
    """a frame with the hat on: the look drawn bald, the hair layer over it (cut by the hat's #ff00ff), the hat layer, recoloured to its
    first pick (or cols); the tool's back part under and front part over as the game stacks them (a 96 x H image)"""
    if c == 'strike': S.WEAPON[0] = 'club'
    fr = HV.frames(body); F = fr[(c, fac, i)]
    G = S.build(body, fac, (c, i), outfit or HV.LOOK[body], None)
    im = np.array(S.draw(body, fac, (c, i), outfit or HV.LOOK[body], None, G))
    tool = pl2x.tool_pixels(G, im) if any(p.name in S.TOOL_PARTS for p in G.parts) else np.zeros((H, W), bool)
    base = im.copy(); base[tool] = 0
    if tool.any(): base = np.where(tool[..., None], np.array(pl2x.render_only(G, lambda p: p.name not in S.TOOL_PARTS)), base).astype(np.uint8)
    out = np.zeros((H, W, 4), np.uint8)
    if tool.any():   # the back part: facing N the whole tool (the shared sheet's), else the tool drawn behind the torso
        if fac == 'N': tb = tool_back(body, c, i)[0]; out = tb.copy()
        else: bk = HV.tool_back_part(G, tool); out[bk] = im[bk]
    def over(a):
        m = a[..., 3] > 0; out[m] = a[m]
    over(base)
    L = layer(hid, body, F) if hid else np.zeros((H, W, 4), np.uint8); cut = is_cut(L)
    if hair != 'bald':
        st = hair or DEF_HAIR[body]
        sp = HV.sprite(st, body, HV.pitch_ref(body)[(fac, F.pitch)], F.lag[:2], c)
        hl = HV.paste(sp, G, HV.zmap(G), HV.ends_of(st, sp, F, HV.prev_of(body, c, fac, i)))
        if hair_dye: hl = HV.dyed(hl, hair_dye)
        hl[cut] = 0; over(hl)
    Lc = L.copy(); Lc[cut] = 0; Lr = recolour(Lc, cols if cols is not None else HATS[hid]['defs']) if hid else Lc
    sh = is_shade(Lr); Lr[sh] = 0; over(Lr)
    FIG_LAST.update(shade=sh, under=out.copy() if sh.any() else None)
    if sh.any(): out = shade_blend(out, sh)   # (the brow's shade blended over what lies beneath, as the composer does)
    FIG_LAST['front'] = None; FIG_LAST['pre'] = None
    if tool.any() and fac != 'N':
        fp = tool & ~HV.tool_back_part(G, tool); FIG_LAST['pre'] = out.copy(); out[fp] = im[fp]; FIG_LAST['front'] = fp
        if sh.any(): FIG_LAST['under'][fp] = im[fp]
    return out
FIG_LAST = dict(shade=None, under=None, front=None, pre=None)   # the last figure's brow shade and the composite under it (night_regions reads what
# lies beneath), the tool's front part (drawn over the hat: no px of the hat's) and the composite before it was drawn (the hat's own colours)
def shade_blend(dst, sh):
    """see-through px over dst as wdComposeRows lays them: the shade's colour at SHADE_A over what is beneath"""
    out = dst.copy(); sa = float(SHADE_A); da = dst[sh, 3].astype(float); k = da * (255.0 - sa) / 255.0; oa = sa + k
    out[sh, :3] = np.round((np.array(SHADE_RGB, float)[None, :] * sa + dst[sh, :3].astype(float) * k[:, None]) / oa[:, None]).astype(np.uint8)
    out[sh, 3] = np.round(oa).astype(np.uint8); return out

# ---------------------------------------------------------------- the checks (HATS2.md; each runs on both bodies, every clip, every facing)
def hatmask(L):
    m = (L[..., 3] > 0) & ~is_cut(L)
    return m & ~is_shade(L) if SHADE_SKIP[0] else m

def drift(hid, body, plant=None):
    """each frame's hat (the sprite as pasted, the tool a low hat carries in front left out) against its clip's first frame with the same
    facing and pitch, moved by the heads' whole-pixel offsets, over the pixels both show: (worst px, frames compared, [frames])"""
    fr = HV.frames(body); ref = HV.pitch_ref(body); first = {}; bad = []; worst = 0; n = 0
    for (c, fac, i), F in sorted(fr.items()):
        if c == 'strike': S.WEAPON[0] = 'club'
        L = paste(spr(hid, body, F), F, F.zk)
        if plant == (c, fac, i): L = np.roll(L, 1, 1)
        o = off(F); k = (c, fac, F.pitch, bow_of(F, hid, body))
        if k not in first: first[k] = (L, o); continue
        L0, o0 = first[k]; dx, dy = int(o[0] - o0[0]), int(o[1] - o0[1]); B = np.roll(np.roll(L0, dy, 0), dx, 1)
        both = ndi.binary_erosion(hatmask(L) & hatmask(B), structure=K8); n += 1
        d = int((both & (L[..., :3] != B[..., :3]).any(-1)).sum())
        if d: bad.append(f'{c} {fac}{i}: {d} px'); worst = max(worst, d)
    return worst, n, bad

def in_frame(hid, body):
    fr = HV.frames(body); out = []
    for (c, fac, i), F in fr.items():
        a = hatmask(layer(hid, body, F))[:FH]; e = int(a[:, :1].sum() + a[:, -1:].sum())
        if e: out.append(f'{c} {fac}{i}: {e} px')
    return out

def empty(hid, body):
    return [f'{c} {fac}{i}' for (c, fac, i), F in HV.frames(body).items() if not hatmask(layer(hid, body, F))[:FH].any()]

def plus_cross(comp, tool, hm):
    """a tool in front of a brim at one overlap: a PLUS-shaped crossing, which hair2v's `parallel` (a haft lying along a crest or a lock)
    misreads where a thick brim near its tip is as tall as the haft is long across it (the straw's rod): the tool shows 3+ px past the hat
    at both ends along its own axis, the hat shows 3+ px past the tool on both sides across it, and the hat shows on both sides of the
    overlap on 2+ scanlines (meet_kind's crossing)"""
    if HV.meet_kind(tool, hm, comp, np.ones((H, W), bool)) != 'cross': return False
    lab, k = ndi.label(tool, structure=K8); ids = set(np.unique(lab[ndi.binary_dilation(comp, K8)])) - {0}
    tc = np.isin(lab, list(ids)) & ndi.binary_dilation(comp, K8, iterations=10)
    v = axis_of(tc); nv = np.array([-v[1], v[0]])
    ys, xs = np.nonzero(comp); pa = xs * v[0] + ys * v[1]; pn = xs * nv[0] + ys * nv[1]
    ty, tx = np.nonzero(tc & ~hm); qa = tx * v[0] + ty * v[1]
    hy, hx = np.nonzero(hm & ~tool & ndi.binary_dilation(comp, K8, iterations=4)); qn = hx * nv[0] + hy * nv[1]
    return (qa < pa.min() - 0.5).sum() >= 3 and (qa > pa.max() + 0.5).sum() >= 3 and (qn < pn.min() - 2.5).sum() >= 1 and (qn > pn.max() + 2.5).sum() >= 1

def meet_hat(fac, tool, player, head, hm):
    """hair2v's tool-meets-hair reading of a tool and the hat, a plus-shaped crossing of a brim (`plus_cross`) kept as a crossing:
    [(px, kind, box, ...)]"""
    HV.MEET_DBG = []
    try: got = HV.meet_frame(fac, tool, player, head, hm, detail=True)
    finally: dbg = HV.MEET_DBG; HV.MEET_DBG = None
    if fac == 'N': return got
    ok = [HV._box(m) for m, kd in dbg if kd == 'kiss' and plus_cross(m, tool, hm)]
    return [g for g in got if not (g[1] == 'kiss' and g[2] in ok)]

def side_root(hm, head, to_head=False):
    """side on, the hat over the head: its px in the columns the head spans (from the brow's front to the back of the skull, over the rows
    from the head's top to the hat's lowest row), 1 px either side. A haft in the body's middle plane never crosses it (STANDARD 8: it
    would pass through the head or the crown)"""
    ys = np.nonzero(head.any(1))[0]; hy = np.nonzero(hm.any(1))[0]
    if not len(ys) or not len(hy): return np.zeros_like(hm)
    y1 = min(hy.max(), ys.max()) if to_head else hy.max()   # (batch 4 round 3, to_head: a DRAPE hat's cloth below the head's lowest row lies on the
    # shoulders, not over the head: there hair2v's reading applies, as to hair on the shoulders: behind a broad edge, never a kiss)
    cols = np.nonzero(head[ys.min():y1 + 1].any(0))[0]
    if not len(cols): return np.zeros_like(hm)   # (batch 4: a hat lying on the figure keeps no px over the head's rows: nothing over the head)
    return hm & (PX >= cols.min() - 1) & (PX <= cols.max() + 1) & ((PY <= y1) if to_head else True)

def side_meet(t, hm, plant=None, to_head=False):
    """side on, one frame: the tool in front (the game stacks its front part over the hat). Over the head (`side_root`) the tool keeps
    2+ px off the hat (a collision with the head); past the brow, where a centred brim reaches beyond it, hair2v's tool-meets-hair reading
    (round 2: the axe's, pick's and rod's hafts stand 29-33 px out from the crown to the chin, rows 27-63, so a brim reaching past the brow
    is crossed, never cleared by a tilt): a crossing (the brim shows on both sides of the haft, the haft above and below the brim), behind a
    broad edge, or hidden; never a kiss, a 1 px gap or a sliver. -> [(px, kind)]"""
    tl = t['tool'] | t['tool_back']
    root = side_root(hm, t['head'], to_head)
    out = []
    k = int((ndi.binary_dilation(tl, K8, iterations=2) & root).sum())
    if k: out.append((k, 'within 2 px of the crown'))
    out += [(px, kd) for px, kd, *_ in meet_hat('W', t['tool'], t['player'], t['head'], hm)]
    if t['tool_back'].any(): out += [(px, kd) for px, kd, *_ in HV.meet_frame('N', t['tool_back'], t['player'], t['head'], hm, detail=True)]
    return out

ON_FIG = COVER + ('earmuffs',)   # (batch 4 round 2) the hats that lie on the figure: the coverings, and the earmuffs on the ears
COVER_FIG = [True]   # (batch 4 round 2: ruling 2 from behind, for the coordinator) the hat rule reads a covering's px on the bare figure as the figure
_BF = {}
def bare_fig(body, c, fac, i):
    """the frame's bare figure as drawn with no tool (what a tool in front of it hides counted in), cached"""
    k = (body, c, fac, i)
    if k not in _BF:
        if c == 'strike': S.WEAPON[0] = 'club'
        G = S.build(body, fac, (c, i), 'base_' + body, None)
        _BF[k] = pl2x.render_only(G, lambda p: p.name not in S.TOOL_PARTS, extras=False)[..., 3] > 0
    return _BF[k]
def fig_of(hid, key):
    """(batch 4 round 2, ruling 2 (on_face) carried round the figure and to facing N) a covering lies on the head, the neck and the shoulders:
    its px on the bare figure's own silhouette (bare_fig of key = (body, clip, facing, frame), a px round) are the figure's, so a tool passing
    the covering where it lies on the body passes the body, as with no hat; only the covering's px outside the figure (its dome over the
    skull, a flare past the shoulders) are the hat's in the tool checks and the hat rule. None for any other hat"""
    if hid not in ON_FIG or not COVER_FIG[0]: return None
    return ndi.binary_dilation(bare_fig(*key), K8, iterations=1)
def on_fig(hid, hm, t, key):
    """(batch 4 round 2: ruling 2 carried from the face to the whole bare figure, for the coordinator) facing S, W and E a covering's px on the
    bare figure's own silhouette (the frame's player without the tool, a px round: the face, the neck, the shoulders) are the figure's, as
    fig_of does from behind: a tool passes them as it passes the bare figure (the tool-meets-cloth rules hold there); only the covering's px
    outside the figure are the hat's in the tool checks"""
    return hm & ~fig_of(hid, key) if hid in ON_FIG and COVER_FIG[0] else on_face(hid, hm, t['head'])
def on_face(hid, hm, head):
    """(batch 4) a covering's px on the bare head's own silhouette (its outline as drawn, a px round) are the face's outline: the tools pass
    them as they pass the bare face (the rod's power side on, W2, comes within 1 px of the face itself), so the tool checks read only the
    covering's px outside it"""
    return hm & ~ndi.binary_dilation(head, K8, iterations=1) if hid in COVER else hm
OVERHANG = ('newsboy',)   # (the newsboy's round 3) side on the crown's front puffed past the brow: cross_show measures its crossings
def cross_show(hid, body):
    """(the newsboy's round 3, the coordinator's ruling: the overhang is crossed by the hafts like a bill) side on, past the brow (head
    columns 35 and under, in front of side_root), each frame where the tool lies over the hat: the hat's px in FRONT of the tool on those
    rows (a crossing shows the hat on both sides of the haft: 3+ px in front; a tip ending under the tool shows 0, hair2v's "behind a
    broad edge"). -> (frames overlapping, [(frame, the fewest px in front on any of its rows, held)])"""
    tf = HV.tool_frames(body); fr = HV.frames(body); out = []; n = 0
    for k, t in sorted(tf.items()):
        if k[1] not in 'WE': continue
        F = fr[k]; ox = off(F)[0]; tool = t['tool']; hm = hatmask(layer(hid, body, F))
        hx = (W - PX) + ox if F.mir else PX - ox
        ov = tool & hm & (hx <= 35)
        if not ov.any(): continue
        n += 1; fronts = []
        for y in np.nonzero(ov.any(1))[0]:
            tx = np.nonzero(tool[y])[0]; hxs = np.nonzero(hm[y])[0]
            fronts.append(int((hxs > tx.max()).sum()) if F.mir else int((hxs < tx.min()).sum()))
        out.append((f'{k[0]} {k[1]}{k[2]}', min(fronts), held_pose(k[0], k[2])))
    return n, out
def held_pose(c, i):
    """a key pose held on screen: hair2v's (140 ms or more, the hit, the overhead wind-up) and the rod's power, cast and wait (the
    coordinator's ruling: the rod's power is a held pose)"""
    ph = pl2x.CLIPS[c].get('phases', {})
    return HV.held(c, i) or (c == 'rod' and any(i in ph.get(k, ()) for k in ('power', 'cast', 'wait')))

CLEAR_SIDE = ('cowboy', 'top', 'beanie', 'beret', 'slouch', 'watchcap', 'toque', 'furhat', 'bucket', 'boater', 'fedora', 'bowler', 'alpine', 'tricorn')   # (the lock round, the coordinator's ruling) the brims that CLEAR the hafts side on instead of crossing them
def side_clear(hid, body, clips=None):
    """side on, every tool frame: every hat px 2+ px off the tool (its front and back parts: a chessboard distance of 3 or more). The
    coordinator's ruling for the cowboy (round 2 crossed the hafts at 25 px and the tip ended under the axe's wind-up haft, a junction): a
    brim either crosses a haft cleanly or keeps 2 px off it; the short brims keep off. -> (frames, [faults])"""
    tf = HV.tool_frames(body); fr = HV.frames(body); bad = []; n = 0
    for k in sorted(tf):
        if k[1] not in 'WE' or (clips is not None and k[0] not in clips): continue
        tl = tf[k]['tool'] | tf[k]['tool_back']
        if not tl.any(): continue
        n += 1; hm = on_fig(hid, hatmask(layer(hid, body, fr[k])), tf[k], (body,) + tuple(k))
        d = ndi.distance_transform_cdt(~tl, metric='chessboard'); m = int(d[hm].min()) if hm.any() else 99
        if m < 3: bad.append(f'{k[0]} {k[1]}{k[2]}: {m - 1} px')
    return n, bad

def side_meet_det(t, hm, to_head=True):
    """(the coordinator's ruling on the hood's drape, batch 4 round 3) side on, a DRAPE hat: (px within 2 px of the hat over the head and
    above the chin, the strict zone: side_root to the head's lowest row; hair2v's readings of the rest with their detail, for BELOW_CHIN)"""
    tl = t['tool'] | t['tool_back']; root = side_root(hm, t['head'], to_head)
    k = int((ndi.binary_dilation(tl, K8, iterations=2) & root).sum())
    got = list(meet_hat('W', t['tool'], t['player'], t['head'], hm))
    if t['tool_back'].any(): got += HV.meet_frame('N', t['tool_back'], t['player'], t['head'], hm, detail=True)
    return k, got
def drape_chin(dets, roots, held_fn=None):
    """(the coordinator's ruling) the drape below the chin side on follows the hair's BELOW_CHIN rule: a tool may pass behind it (hair2v's
    'behind a broad edge'), a touch (0 px, a kiss) always fails, a 1 px near miss passes only when it is BELOW_CHIN px long or less AND in
    one frame (the same miss in the frame before or after fails both), in a held frame (held_pose: hair2v's and the rod's power, cast and
    wait) it is strict; over the head and above the chin the 2 px zone stays strict (roots). -> {(clip, facing, frame): [faults]}"""
    det, _ = HV.below_chin(dets, held_fn=held_fn or held_pose)
    out = {}
    for k in set(det) | set(roots):
        g = [f'{kd} {px} px' for px, kd, *_ in det.get(k, [])]
        if roots.get(k): g.insert(0, f'within 2 px of the crown {roots[k]} px')
        if g: out[k] = g
    return out
def drape_canfail():
    """the ruling's can-fail on drawn cases (side on, facing W): a head, the hood round it and its drape hanging 22 px under the chin, a
    tool 1 px off the drape for 4 px: one transitional frame passes; the same in two frames running fails both; in a held frame it fails;
    7 px long fails; edge to edge (0 px) fails; 1 px over the hood on the head (above the chin) fails. -> (ok, text)"""
    head = np.zeros((H, W), bool); head[30:60, 36:66] = True
    hm = np.zeros((H, W), bool); hm[26:60, 34:68] = True; hm &= ~head; hm[60:84, 44:60] = True
    def t_(rows, cols):
        tl = np.zeros((H, W), bool); tl[rows[0]:rows[1], cols[0]:cols[1]] = True
        return dict(tool=tl, tool_back=np.zeros((H, W), bool), player=head.copy(), head=head)
    def run(cases, held=lambda c, i: False):
        dets, roots = {}, {}
        for key, (rows, cols) in cases.items(): roots[key], dets[key] = side_meet_det(t_(rows, cols), hm)
        return drape_chin(dets, roots, held_fn=held)
    miss = ((66, 70), (41, 43)); far = ((10, 14), (10, 12))   # (1 px off the drape's front, 4 rows; a frame with the tool far away)
    one = run({('rod', 'W', 4): miss, ('rod', 'W', 5): far}); two = run({('rod', 'W', 4): miss, ('rod', 'W', 5): miss})
    hld = run({('rod', 'W', 4): miss}, held=lambda c, i: True); lng = run({('rod', 'W', 4): ((64, 71), (41, 43))})
    zero = run({('rod', 'W', 4): ((66, 70), (42, 44))}); top = run({('rod', 'W', 4): ((23, 25), (44, 50))})   # (top: 1 px over the hood's crown)
    got = ['fail' if one.get(('rod', 'W', 4)) else 'pass', 'fail' if two.get(('rod', 'W', 4)) and two.get(('rod', 'W', 5)) else 'pass',
           'fail' if hld.get(('rod', 'W', 4)) else 'pass', 'fail' if lng.get(('rod', 'W', 4)) else 'pass',
           'fail' if zero.get(('rod', 'W', 4)) else 'pass', 'fail' if top.get(('rod', 'W', 4)) else 'pass']
    nm = ['one frame, 4 px', 'two frames running', 'held', '7 px long', 'edge to edge (0 px)', '1 px over the hood on the head']
    return got == ['pass', 'fail', 'fail', 'fail', 'fail', 'fail'], ', '.join(f'{a} {b}' for a, b in zip(nm, got))
def meet(hid, body):
    """facing S, W and E, the tool as the game stacks it over the hat (its front part; a part drawn behind the torso under it): side on
    `side_meet` (a DRAPE hat: its drape below the chin by BELOW_CHIN, `drape_chin`); front on hair2v's tool-meets-hair reading on the hat
    (a crossing, behind a broad edge, or hidden; never a kiss, a 1 px gap or a sliver). -> (frames, [faults])"""
    fr = HV.frames(body); tf = HV.tool_frames(body); bad = []; n = 0; det = {}; dets = {}; roots = {}
    for (c, fac, i), t in tf.items():
        if fac == 'N': continue
        F = fr[(c, fac, i)]; hm = on_fig(hid, hatmask(layer(hid, body, F)), t, (body, c, fac, i)); n += 1
        if F.side:
            if hid in DRAPE: roots[(c, fac, i)], dets[(c, fac, i)] = side_meet_det(t, hm); continue
            got = side_meet(t, hm, to_head=hid in DRAPE)
            if got: bad.append(f'{c} {fac}{i}: ' + ', '.join(f'{k} {px} px' for px, k in got))
            continue
        got = meet_hat(fac, t['tool'], t['player'], t['head'], hm)
        if t['tool_back'].any(): got += HV.meet_frame('N', t['tool_back'], t['player'], t['head'], hm, detail=True)
        det[(c, fac, i)] = got
    if dets or roots: bad += [f'{c} {fac}{i}: ' + ', '.join(g) for (c, fac, i), g in sorted(drape_chin(dets, roots).items())]
    det, _ = HV.below_chin(det)
    bad += [f'{c} {fac}{i}: ' + ', '.join(f'{k} {px} px' for px, k, *_ in g) for (c, fac, i), g in det.items() if g]
    return n, bad

# ---- the hat rule facing N (the coordinator's; the crossing test fixed after the cowboy's round 3, HATS2.md)
def axis_of(m):
    ys, xs = np.nonzero(m)
    if len(ys) < 3: return np.array([0.0, 1.0])
    w, v = np.linalg.eigh(np.cov(np.vstack([xs, ys]).astype(float))); return v[:, 1]

FRONT_DEPTH = 3   # px: a tool's end lying over a hat in front of it keeps this far inside the hat's outline (2+ rows of hat round it)
def wholly_front(sil, inside, front, behind, shown, out_n):
    """(the chef's hat's lock polish: one depth across the wind-up) the tool wholly IN FRONT of the hat where it overlaps it (none of it
    behind), running on past the hat's outline at one end (3+ px: the haft to the hands), its other end lying over the hat well inside the
    outline: every tool px inside the silhouette within FRONT_DEPTH - 1 px of the outline is where the tool leaves the hat (a shown tool px
    outside the hat within 3 px). A tip resting at the outline is no such end (the head's tip in a dip of the puff's top)"""
    if behind.sum() >= 3 or front.sum() < 3 or out_n < 3: return False
    d = ndi.distance_transform_cdt(sil, metric='chessboard')
    shallow = inside & (d < FRONT_DEPTH)
    exit_ = ndi.binary_dilation(shown & ~sil, K8, iterations=3)
    return not (shallow & ~exit_).any()

def rule_frame(L0, L, tool, player, painted=None, fig=None):
    """one frame facing N. L0: the hat as pasted (its own silhouette); L: the layer as the game gets it (a low hat's cut and painted tool);
    tool: the tool's whole (the shared sheet's back part); player: the frame's player under the hat (base and hair); painted: the tool's
    px the layer draws in front; fig: (a covering) the bare figure's own silhouette, its px there no part of the hat's outline (fig_of).
    -> None (clear, hidden or a crossing) or the fault"""
    sil = hatmask(L0)                                  # the hat's own outline
    if fig is not None: sil = sil & ~fig
    if not tool.any() or not sil.any(): return None
    if painted is None: painted = np.zeros((H, W), bool)
    shown = (tool & ~player & ~hatmask(L)) | painted   # the tool as seen: where nothing is over it, and where the layer paints it
    if not (ndi.binary_dilation(shown, K8, iterations=2) & sil).any(): return None   # clear by 2 px, or hidden by the hat
    inside = tool & sil; front = inside & shown; behind = inside & ~shown
    if front.sum() >= 3 and behind.sum() >= 3: return 'partly in the crown (in front of it in part, behind it in part)'
    if not inside.any(): return 'touching the hat\'s outline'
    if front.sum() < 3 and behind.sum() < 3: return 'touching the hat\'s outline'
    # along the tool's own axis (round 3's fault: the crown on both sides of the blade is no crossing): the tool shows past the hat's
    # outline on two OPPOSITE ends of the place where they overlap, 3+ px of it on each (less is a speck at the outline)
    win = ndi.binary_dilation(inside, K8, iterations=6) & tool
    v = axis_of(win); ys, xs = np.nonzero(inside); pr = xs * v[0] + ys * v[1]; a, b = pr.min(), pr.max()
    out_ = shown & ~sil & ndi.binary_dilation(inside, K8, iterations=8)
    oy, ox = np.nonzero(out_); po = ox * v[0] + oy * v[1]
    lo, hi = int((po < a).sum()), int((po > b).sum())
    if (lo < 3 or hi < 3) and not wholly_front(sil, inside, front, behind, shown, max(lo, hi)):
        return f'shows past the hat on one side only along its own axis ({lo} and {hi} px)'
    # never touching beside the crossing: every piece of the tool as seen within 2 px of the hat is part of the crossing
    lab, k = ndi.label(shown, structure=K8); near = ndi.binary_dilation(sil, K8, iterations=2)
    for j in range(1, k + 1):
        cm = lab == j
        if (cm & near).any() and not (ndi.binary_dilation(cm, K8) & inside).any(): return 'a piece of the tool touching the hat beside the crossing'
    return None

def hoe_lid(hid, body):
    """(the lock round, the critic's lid on the cowboy) facing N at the hoe's wind-up (N2, N3) the edge-on blade either wholly hidden or
    2+ px over the hat's top in its columns: a blade shown with its lowest row 0-2 px over the hat (or on it) lies on the crown like a lid.
    -> [faults]"""
    fr = HV.frames(body); bad = []
    for i in (2, 3):
        F = fr[('hoe', 'N', i)]; L = layer(hid, body, F); hm = hatmask(paste(sprite(hid, body, HV.pitch_ref(body)[('N', F.pitch)]), F, F.zk))
        tb, th = tool_back(body, 'hoe', i); t = HV.tool_frames(body)[('hoe', 'N', i)]
        painted = th & (L[..., 3] > 0) & ~is_cut(L) & (L[..., :3] == tb[..., :3]).all(-1)   # the blade the layer paints in front
        shown = (th & is_cut(L)) | painted | (th & ~t['player'] & ~hatmask(L))   # cut (the game's tool shows), painted, or uncovered
        if not shown.any() or not hm.any(): continue
        cols = [x for x in np.nonzero(shown.any(0))[0] if hm[:, x].any()]
        gaps = [int(np.nonzero(hm[:, x])[0].min()) - int(np.nonzero(shown[:, x])[0].max()) - 1 for x in cols]
        if gaps and min(gaps) < 2: bad.append(f'hoe N{i}: the blade {min(gaps)} px over the hat\'s top')
    return bad

TOOLC = ('axe', 'pick', 'hoe', 'can', 'rod', 'strike')
def hat_rule(hid, body):
    """facing N, every frame of every tool clip (held or not): [(clip, frame, fault, held)]"""
    fr = HV.frames(body); tf = HV.tool_frames(body); ref = HV.pitch_ref(body); bad = []; n = 0
    for c in TOOLC:
        for i in range(pl2x.CLIPS[c]['n']):
            F = fr[(c, 'N', i)]; t = tf[(c, 'N', i)]
            L0 = tool_cut(hid, body, F, paste(spr(hid, body, F), F, F.zk)); ov = over_of(hid, body, c, i, F, L0)   # (batch 4 round 2: the clip's own shape, CLIP_VAR_N; the lock: the frame's own cut, TOOL_CUT)
            L, painted = (ov[0], ov[1]) if ov else (L0, None)
            tool = tool_back(body, c, i)[0][..., 3] > 0
            player = t['player'] | hair_on(body, c, 'N', i, L)
            got = rule_frame(L0, L, tool, player, painted, fig_of(hid, (body, c, 'N', i))); n += 1
            if got: bad.append((c, i, got, HV.held(c, i)))
    return n, bad

def hair_on(body, c, fac, i, L, style=None):
    """the default look's hair as pasted on that frame, the hat's cut taken out"""
    st = style or DEF_HAIR[body]; fr = HV.frames(body); F = fr[(c, fac, i)]
    sp = HV.sprite(st, body, HV.pitch_ref(body)[(fac, F.pitch)], F.lag[:2], c)
    hm = HV.hair_mask(sp, F, HV.ends_of(st, sp, F, HV.prev_of(body, c, fac, i)))
    return hm & ~is_cut(L)

def rule_canfail(body='m'):
    """the hat rule's crossing test on round 3's own frame (the cowboy at the axe's wind-up facing N, clothes2's crown yield: the blade in
    front of the crown, ending inside its outline, no handle under the band), on the same drawn here with the cut and no painted haft,
    and on round 2's whole hat (the axe's head sitting in the crown): each must fail"""
    out = []; fr = HV.frames(body); F = fr[('axe', 'N', 2)]; t = HV.tool_frames(body)[('axe', 'N', 2)]
    tool = tool_back(body, 'axe', 2)[0][..., 3] > 0
    pk = os.path.join(RUN, 'cache', f'r3_cowboy_{body}.pkl')
    if os.path.exists(pk):
        r3 = pickle.load(open(pk, 'rb'))[('axe', 'N', 2)]
        L = np.zeros((H, W, 4), np.uint8); L[:FH] = r3['L']; Y = np.unpackbits(r3['yld'])[:H * W].reshape(H, W).astype(bool)
        L0 = L.copy(); L0[Y] = (60, 40, 30, 255)   # (its own outline: the hat before the yield)
        out.append(('round 3\'s frame', rule_frame(L0, L, tool, t['player'] | hair_on(body, 'axe', 'N', 2, L))))
    L0 = paste(sprite('cowboy', body, HV.pitch_ref(body)[('N', F.pitch)]), F, F.zk); L = layer('cowboy', body, F)
    nopaint = L0.copy(); ov = over_frame('cowboy', body, 'axe', 2, F, L0)
    if ov: nopaint[ov[2]] = CUT_RGBA
    out.append(('the cut alone, no haft', rule_frame(L0, nopaint, tool, t['player'] | hair_on(body, 'axe', 'N', 2, nopaint))))
    out.append(('the whole hat (round 2)', rule_frame(L0, L0, tool, t['player'] | hair_on(body, 'axe', 'N', 2, L0))))
    return out

# ---- turned: side on each hat's own direction item
CROWN_SKIP = ('hat_feather', 'hat_bow', 'hat_cockade')   # (batch 3) a feature on one side of the crown is no part of the crown's middle
BRIM_PARTS = ('hat_brim', 'hat_bind', 'hat_rim', 'hat_rimlow', 'hat_notch', 'hat_bind_out', 'hat_line')   # (a hat without a brim part: turned skips it)
CENTRE_TOL = 2   # px: a brim's reach either side of its crown's middle column may differ by this much (round 2, the coordinator's)
HEAD_MID_SIDE = 50.5   # side on (W's design) the skull's middle column (side_root's head columns 36-65)
WALL_PARTS = ('hat_wall', 'hat_braid', 'hat_wline', 'hat_cockade')
def brim_reach(parts, mid=None):
    """(the crown's middle column, the brim's reach to the screen's left of it, to the right): the crown's middle measured over its lower
    half (a witch's tip bends off it), the brim the brim's parts as drawn (its outline adds the same px on both ends)"""
    crown = np.zeros((H, W), bool); brim = np.zeros((H, W), bool)
    walls = any(p.name == 'hat_wall' for p in parts)   # (batch 3's lock: the tricorn's cocked walls are its brim; its crown, hidden from
    # behind, gives way to the head's middle: mid)
    if not any(p.name == 'hat_brim' for p in parts) and not walls: return None   # (round 2: a cuff's or band's edge lines are no brim: nothing to centre)
    for p in parts:
        if p.name in BRIM_PARTS or (walls and p.name in WALL_PARTS): brim |= p.mask
        elif p.name.startswith('hat') and p.name not in CROWN_SKIP: crown |= p.mask
    if walls and mid is not None: bc = np.nonzero(brim.any(0))[0]; return mid, mid - bc.min(), bc.max() - mid   # (walls: centred on the head's middle)
    if not crown.any() or not brim.any(): return None
    rows = np.nonzero(crown.any(1))[0]; low = crown[(rows.min() + rows.max()) // 2:]
    cols = np.nonzero(low.any(0))[0]; mid = (cols.min() + cols.max()) / 2.0; bc = np.nonzero(brim.any(0))[0]
    return mid, mid - bc.min(), bc.max() - mid

VISOR_PARTS = ('hat_visor', 'hat_visorlit', 'hat_visoredge', 'hat_visorg', 'hat_bind_out')
def visor_reach(parts):
    """(the crown's middle column, the visor's reach to the screen's left of it, to the right, the visor's middle column), or None for a hat
    without a visor ('hat_visor'); the crown's middle over its lower half, as brim_reach"""
    if not any(p.name == 'hat_visor' for p in parts): return None
    vis = np.zeros((H, W), bool); crown = np.zeros((H, W), bool)
    for p in parts:
        if p.name in VISOR_PARTS: vis |= p.mask
        elif p.name.startswith('hat'): crown |= p.mask
    if not crown.any() or not vis.any(): return None
    rows = np.nonzero(crown.any(1))[0]; low = crown[(rows.min() + rows.max()) // 2:]
    cols = np.nonzero(low.any(0))[0]; mid = (cols.min() + cols.max()) / 2.0; vc = np.nonzero(vis.any(0))[0]
    return mid, mid - vc.min(), vc.max() - mid, float(np.nonzero(vis)[1].mean())

def turned(hid, body, fn=None, facings=FACINGS):
    """the brim CENTRED on its crown in every facing (round 2, the coordinator's blocking point: s0's side-on brims stopped at the brow and
    ran 17 px past the back of the skull, "goes the wrong way from the sideways view"): its reach either side of the crown's middle column
    within CENTRE_TOL px, side on (front against back) and front on and from behind (left against right); the witch's tip bent back and to
    the wearer's right. fn: another hat function (the can-fail's s0 brim). -> [faults]"""
    fr = HV.frames(body); bad = []
    for fac in facings:
        F = fr[('idle', fac, 0)]; G = S.build(body, fac, ('idle', 0), 'base_' + body, None)
        c_ = hairs2.HC(G); parts = (fn or HATS[hid]['fn'])(c_); r = brim_reach(parts, mid=c_.hp(HEAD_MID_SIDE if fac in 'WE' else 48.0, 40.0)[0]); v = visor_reach(parts)
        if v:   # (the caps' lock polish) a visor points the facing's way side on (the backcap's the other way), centred front on and behind
            mid, lft, rgt, cx = v; back = bool(HATS[hid].get('back')); fwd = (cx < mid) if fac == 'W' else (cx > mid)
            if fac in 'WE' and fwd == back: bad.append(f'{fac}: the visor points {"forward" if fwd else "back"} (its middle at x {cx:.1f}, the crown\'s {mid:.1f}; want {"back" if back else "forward"})')
            if fac in 'SN' and abs(lft - rgt) > CENTRE_TOL: bad.append(f'{fac}: the visor {lft:.1f} px left of its crown\'s middle, {rgt:.1f} right')
        if r:
            mid, lft, rgt = r; fr_, bk = (lft, rgt) if fac == 'W' else (rgt, lft)
            if fac in 'WE' and abs(fr_ - bk) > CENTRE_TOL: bad.append(f'{fac}: the brim {fr_:.1f} px in front of its crown\'s middle, {bk:.1f} behind')
            if fac in 'SN' and abs(lft - rgt) > CENTRE_TOL: bad.append(f'{fac}: the brim {lft:.1f} px left of its crown\'s middle, {rgt:.1f} right')
        if hid == 'witch' and fn is None:   # the tip: front on to the screen's left (the wearer's right), from behind to the right, side on toward the back
            hm = hatmask(layer(hid, body, F))
            ys = np.nonzero(hm.any(1))[0]; tip = np.nonzero(hm[ys.min() + 1])[0].mean(); base = np.nonzero(hm[ys.min() + 22])[0].mean()
            want = {'S': tip < base, 'N': tip > base, 'W': tip > base, 'E': tip < base}[fac]
            if not want: bad.append(f'{fac}: the tip at x {tip:.1f} over the cone at {base:.1f}')
    return bad

def shade_check(hid, body, fac='S'):
    """(the caps' lock polish) the brow's shade at the idle: (its px in the layer, how many hatmask reads as the hat, how many the night
    measures read over the figure (not in the air: blended over an opaque px), (of those read as the skin, as the hair: night_regions))"""
    F = HV.frames(body)[('idle', fac, 0)]; L = layer(hid, body, F); sh = is_shade(L)
    a, nl, L2, hm, SK, HR, fill = night_regions(hid, body, 'idle', fac, 0)
    return int(sh.sum()), int((hatmask(L) & sh).sum()), int(((a[..., 3] == 255) & sh).sum()), (int((SK & sh).sum()), int((HR & sh).sum()))

# ---- one-sided features on the wearer's side (batch 3's lock, the critic's blocking finding, STANDARD 7)
SIDE_FEATURE = {'alpine': ('hat_feather',), 'fedora': ('hat_bow',), 'tricorn': ('hat_cockade',)}   # each on the wearer's LEFT. (The
# installed hats' one-sided shapes are drawn into their crowns, not as parts: the beanie's tip (shown facing W, the dome hides it facing E), the
# beret's droop and stalk (front on to the screen's right, from behind its left), the slouch's slack (facing E the far side, SLOUCH_S_FAR))
def wearer_side(hid, body, fn=None):
    """a feature on the wearer's left: facing S on the screen's right of the head's middle, from behind on its left, and facing W (which
    shows the wearer's left) more of it shows than facing E (the far side): [faults]"""
    if hid not in SIDE_FEATURE: return []
    names = SIDE_FEATURE[hid]; vis = {}; bad = []
    for fac in FACINGS:
        G = S.build(body, fac, ('idle', 0), 'base_' + body, None); c = hairs2.HC(G); parts = (fn or HATS[hid]['fn'])(c)
        fm = np.zeros((H, W), bool); zf = None
        for p in parts:
            if p.name in names: fm |= p.mask; zf = p.z if zf is None else max(zf, p.z)
        for p in parts:
            if p.name not in names and zf is not None and p.z > zf: fm &= ~p.mask
        vis[fac] = int(fm.sum())
        if fac in 'SN' and fm.any():
            cx = float(np.nonzero(fm)[1].mean()); mid = c.hp(48.0, 40.0)[0]
            if (fac == 'S') != (cx > mid): bad.append(f'{fac}: its middle at x {cx:.1f}, the head\'s {mid:.1f} (want the screen\'s {"right" if fac == "S" else "left"})')
        elif fac in 'SN': bad.append(f'{fac}: not drawn')
    if not (vis['W'] >= 4 and vis['E'] < vis['W']): bad.append(f'side on {vis["W"]} px show facing W (the wearer\'s left) and {vis["E"]} facing E (want more facing W)')
    return bad

# ---- the hair under the hat
HAIR_ALL = hairs2.BATCHES['b1'] + hairs2.BATCHES['b2'] + hairs2.BATCHES['b3']
COVER_PICKS = [('idle', 'S', 0), ('idle', 'W', 0), ('idle', 'N', 0), ('idle', 'E', 0), ('walk', 'S', 2), ('run', 'W', 1), ('axe', 'N', 2), ('axe', 'W', 5),
               ('reach', 'E', 3), ('sit', 'S', 0)]
def cover_all(hid, body, styles=None):
    """(batch 4) a covering: every style and every beard, on the idle S W N E and six more frames: no hair and no beard px shows anywhere in
    the cell (the composer's cut hides it). -> (comparisons, [faults])"""
    styles = styles or (HAIR_ALL + ['beard_' + b for b in hairs2.BEARDS]); fr = HV.frames(body); bad = []; n = 0
    for c, fac, i in COVER_PICKS:
        F = fr[(c, fac, i)]; L = layer(hid, body, F); hm = hatmask(L); cut = is_cut(L)
        for st in styles:
            sp = HV.sprite(st, body, HV.pitch_ref(body)[(fac, F.pitch)], F.lag[:2], c)
            hl = HV.paste(sp, F, F.zk); k = int(((hl[..., 3] > 0) & ~cut & ~hm).sum()); n += 1
            if k: bad.append(f'{st} {c} {fac}{i}: {k} px')
    return n, bad
def muffs_on(hid, body):
    """(batch 4) the earmuffs: in every facing of the idle the ear(s) that show are covered by a muff (front on and from behind both, side on
    the near one), and the layer cuts no hair (no #ff00ff px in any frame). -> [faults]"""
    fr = HV.frames(body); bad = []
    for fac in FACINGS:
        F = fr[('idle', fac, 0)]; L = layer(hid, body, F); hm = hatmask(L)
        ear = np.zeros((H, W), bool)
        for p in F.parts:
            if p.name == 'ear': ear |= p.mask
        ear &= ~ndi.binary_dilation(np.zeros((H, W), bool))
        lab, nn = ndi.label(ear)
        for j in range(1, nn + 1):
            e = lab == j; cov = (e & hm).sum() / max(1, e.sum())
            if cov < 0.9: bad.append(f'idle {fac}: an ear {cov:.0%} covered')
    nc = sum(int(is_cut(paste(spr(hid, body, F), F, F.zk)).sum()) for F in fr.values())   # (the hat's own cut: none. At the overhead wind-ups
    # facing N the layer cuts the hair where the tool it carries in front stands over the skull, as every low hat's: that is the tool's)
    if nc: bad.append(f'{nc} cut px')
    return bad
def hair_under(hid, body, styles=HAIR_ALL):
    """every style on the idle, S W N E: no hair shows above the hat's lowest row in its columns, nor CUT_SIDE px past them above its end
    (outside the hat): the hair stays under it. -> [faults]"""
    fr = HV.frames(body); bad = []
    for st in styles:
        for fac in FACINGS:
            F = fr[('idle', fac, 0)]; L = layer(hid, body, F); hm = hatmask(L)
            sp = HV.sprite(st, body, HV.pitch_ref(body)[(fac, F.pitch)], F.lag[:2], 'idle')
            hl = HV.paste(sp, F, F.zk); hair = (hl[..., 3] > 0) & ~is_cut(L) & ~hm
            k = int(sum(int(hair[:y, x].sum()) for x, y in seat_line(hm, hid).items()))
            if k: bad.append(f'{st} {fac}: {k} px')
    return bad

# ---- night: the hat against the skin and the hair (moonlight only, sheets2x.night as clothes2.night)
NIGHT_GAP, LIT_SHARE = 0.08, 0.60
def night_regions(hid, body, c, fac, i, cols=None, skin=None, plant=None):
    """a look's frame on the night plate: (the composite, its night luma, the hat layer, the hat's px, the skin's, the hair's, the hat's
    fill without its outline). skin: another skin tone (the palest, as the white tops' ruling tests); plant(a, hm): a fault painted"""
    a = figure(hid, body, c, fac, i, cols=cols); fr = HV.frames(body); F = fr[(c, fac, i)]
    sh, und, front, pre = FIG_LAST['shade'], FIG_LAST['under'], FIG_LAST['front'], FIG_LAST['pre']
    if sh is not None and sh.any():   # (the brow's shade: no part of the hat; the px under it are read as what lies beneath, the skin or the
        # hair, at their shaded value by moonlight)
        und = C2.skin_to(und, skin) if skin else und; a = shade_blend(und, sh)
    else:
        und = None
        if skin: a = C2.skin_to(a, skin)
    L = layer(hid, body, F); L0 = paste(spr(hid, body, F), F, F.zk)
    hm = hatmask(L) & hatmask(L0) & (a[..., 3] > 0)   # (batch 3: the tool a low hat's layer paints in front at the N wind-ups is the tool, not the hat)
    hm0 = hm.copy()
    if front is not None: hm &= ~front   # (batch 4 round 2) nor the game's tool drawn over the hat: the contacts and lines are read where the hat
    # shows, and the hat's median over its OWN px, under the tool too (its colours before the tool was drawn): facing S at the axe's wind-up the
    # blade's grey counted as the hat lifted the hard hat's and the deerstalker's medians a step (0.19 to 0.25), so their lit edges no longer
    # read as lines, and the shown part alone moves with how much the blade covers (the boater's 40%: 0.223 to 0.294)
    if plant is not None: a = plant(a, hm)
    st = C2.step_of(); kd = np.zeros((H, W), np.int8)
    for y, x in zip(*np.nonzero(a[..., 3] > 0)):
        v = st.get(tuple(int(q) for q in (und if und is not None and sh[y, x] else a)[y, x, :3]))
        if v: kd[y, x] = 1 if v[1] == 'skin' and v[0] > 0 else 2 if v[1] == 'hair' and v[0] > 0 else 0
    hm = hm & ~(kd == 1); hm0 &= ~(kd == 1)   # (batch 4 round 2) a px of the head's skin the hat's render re-shades (the head's outline turned skin
    # where the hat's outline now lies outside it, ZFIX's depth) is skin, not the hat: the hat's edge is its outline beside it
    kd[hm0] = 0; SK = kd == 1; HR = (kd == 2) & ~hm0
    R = HI.ramp2(pl2x.SLOT['hatColor'], 'cloth'); fill = hm0 & ~C2.in_set(L, {tuple(R[0])} | ({BRIM_INK} if hid in INK_LINE else set()))   # (the outline left
    # out; an INK_LINE hat's outline is the near-black)
    nl = C2.lum(C2.night(a))
    if front is not None and pre is not None:   # (the hat's own value under the tool, for its median: no px there is read as a contact)
        pr = C2.skin_to(pre, skin) if skin else pre; nl = np.where(front & hm0, C2.lum(C2.night(pr)), nl)
    return a, nl, L, hm, SK, HR, fill

def boundary(hid, body, c, fac, i, cols=None, skin=None, plant=None):
    """the coordinator's ruling for a pale hat at night (as the white tops' ruling 2): wherever the hat meets the skin or the hair (a hat px
    4-beside one of theirs), a line parts them: the other's px, or the hat's px or the one in from it, 0.08+ on the night plate from BOTH
    the hat's median and the other's (the outline, the brim's under edge, the band), or the two px themselves 0.08 apart. -> {'skin'|'hair': (contacts, unparted)}"""
    a, nl, L, hm, SK, HR, fill = night_regions(hid, body, c, fac, i, cols, skin, plant)
    if not fill.any(): return {}
    hmed = float(np.median(nl[fill])); out = {}
    for nm, R in (('skin', SK), ('hair', HR)):
        if not R.any(): continue
        rmed = float(np.median(nl[R])); line = (np.abs(nl - hmed) >= NIGHT_GAP) & (np.abs(nl - rmed) >= NIGHT_GAP)
        # the hat's side of the boundary is its outline and the px in from it: a line there parts them (the brim's under edge lies a px in
        # from the outline, which by moonlight sits on dark hair's value)
        hline = hm & (line | (ndi.binary_dilation(line & hm, structure=C4) & hm))
        touch = np.zeros((H, W), bool); bad = np.zeros((H, W), bool)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nb = roll(R, dx, dy); touch |= hm & nb
            bad |= hm & ~hline & roll(R & ~line, dx, dy) & (np.abs(nl - roll(nl, dx, dy)) < NIGHT_GAP)
        out[nm] = (int(touch.sum()), int(bad.sum()))
    return out

NIGHT_SKIN_EDGE = ('trucker',)   # (batch 2 round 1, the coordinator's ruling 2) the trucker's cream mesh from behind sits on his shaded neck's
# value (0.012 apart); the mesh keeps its value and is parted from the skin where they meet by a line 0.08+ from both along 60%+ of the contact
def skin_part_share(hid, body, c, fac, i, plant=None):
    """the parting edge along the hat's contact with the skin (a hat px 4-beside a skin px): parted where the hat px, or a px 4-beside it in the
    hat, is 0.08+ on the night plate from both the hat's fill median and the skin's (a seam, a lit rim), or the pair is 0.08 apart. -> (contact
    px, parted px)"""
    a, nl, L, hm, SK, HR, fill = night_regions(hid, body, c, fac, i, plant=plant)
    if not fill.any() or not SK.any(): return 0, 0
    hmed = float(np.median(nl[fill])); smed = float(np.median(nl[SK])) if SK.sum() >= C2.SKIN_LOW else C2.skin_mid_night()
    line = (np.abs(nl - hmed) >= NIGHT_GAP) & (np.abs(nl - smed) >= NIGHT_GAP)
    hline = hm & (line | (ndi.binary_dilation(line & hm, structure=C4) & hm))
    touch = np.zeros((H, W), bool); ok = np.zeros((H, W), bool)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nb = roll(SK, dx, dy) & hm; touch |= nb; ok |= nb & (hline | (np.abs(nl - roll(nl, dx, dy)) >= NIGHT_GAP))
    return int(touch.sum()), int(ok.sum())
def skin_flat(a, hm):
    """the parting-edge rule's can-fail: the hat's px within 2 px of its edge and the skin's px within 2 px of the hat all painted the frame's
    commonest skin colour (the hat meets the skin in the skin's own value: no seam, no rim, no contrast across the contact)"""
    st = C2.step_of(); a = a.copy()
    sk = np.array([[(lambda v: v[1] == 'skin' and v[0] > 0)(st.get(tuple(int(q) for q in a[y, x, :3]), (0, ''))) for x in range(W)] for y in range(H)]) & (a[..., 3] > 0) & ~hm
    if not sk.any(): return a
    cols_, cnt = np.unique(a[sk][:, :3], axis=0, return_counts=True); mode = cols_[np.argmax(cnt)]   # (a lit skin step: the outline step is not skin)
    edge = hm & ~ndi.binary_erosion(hm, iterations=2); near = sk & ndi.binary_dilation(hm, iterations=2)
    a[edge | near, :3] = mode; return a
def flat_edge(a, hm):
    """the boundary test's can-fail: every hat px within 2 px of its edge painted in the hat's own median fill colour (no outline, no lit
    or dark under edge, no band at the edge: nothing parts the hat from what it meets)"""
    a = a.copy(); edge = hm & ~ndi.binary_erosion(hm, iterations=2); inner = hm & ~edge
    if inner.any():
        cols_ = a[inner][:, :3]; med = np.median(cols_, axis=0).astype(np.uint8); a[edge, :3] = med
    return a

PALE_HAT = '#e0d8c8'   # (the maker's palest hat colour, LOOK_OPTS.hatColor: every hat is tested in it on the palest skin too)
NIGHT_PICKS = [('idle', 'S', 0), ('idle', 'W', 0), ('idle', 'N', 0), ('idle', 'E', 0), ('walk', 'S', 2), ('axe', 'S', 2), ('axe', 'N', 2), ('sit', 'S', 0)]
def night_frame(hid, body, c, fac, i, cols=None):
    """(the hat's median against the skin's over the figure; at the hat's contact with the hair: their gap and the share of the contact
    along which a lit edge (the hat's own px 0.08+ from both the hair there and the hat's median) runs; the second colour's band against
    the skin where it is a band (3+ px thick, bordering the skin 4+ px: the band rule), else None)"""
    a, nl, L, hm, SK, HR, fill = night_regions(hid, body, c, fac, i, cols)
    med = lambda m: float(np.median(nl[m])) if m.any() else None
    sk = med(SK) if SK.sum() >= C2.SKIN_LOW else C2.skin_mid_night()
    main = fill & C2.in_set(L, keys_of('hatColor'))   # (batch 1 round 2) the hat's own colour: a second colour has its own test, the band
    # rule (a knit's 6-7 px cream cuff pulled the whole hat's median onto the skin's value by moonlight while the dark knit stood clear)
    out = dict(skin=abs(med(main if main.sum() >= 20 else fill) - sk) if fill.any() else None)
    g = fill & ndi.binary_dilation(HR, K8, iterations=3); h = HR & ndi.binary_dilation(hm, K8, iterations=3)
    if g.sum() >= 6 and h.sum() >= 6:
        out['hair_gap'] = abs(med(g) - med(h)); hmed = med(h); pmed = med(fill)
        edge = hm & ndi.binary_dilation(HR, K8, iterations=3)   # the hat's px along the contact (its outline and the row or two in from it)
        lit = edge & (np.abs(nl - hmed) >= NIGHT_GAP) & (np.abs(nl - pmed) >= NIGHT_GAP)
        # a lit run counts along the contact: each contact column (the hair under the hat) with a lit px within 3 px of it
        cont = HR & ndi.binary_dilation(hm, K8, iterations=1); cc = np.nonzero(cont.any(0))[0]
        near = ndi.binary_dilation(lit, K8, iterations=3)
        ok = [x for x in cc if (near[:, x] & cont[:, x]).any()]
        out['lit_share'] = len(ok) / max(1, len(cc)); out['hat_med'] = pmed; out['hair_med'] = hmed
    out['hat'] = med(fill) if fill.any() else None; out['skin_ref'] = sk
    k2 = HATS[hid]['keys'][1:]
    if k2:
        A2 = hm & C2.in_set(L, keys_of(*k2)); band = np.zeros_like(A2); lab, n_ = ndi.label(A2, structure=K8)
        for j in range(1, n_ + 1):
            cm = lab == j
            if ndi.binary_erosion(cm, structure=K8).any() and int((cm & ndi.binary_dilation(SK, C4)).sum()) >= 4: band |= cm
        if band.any():
            g2 = band & ndi.binary_dilation(SK, K8, iterations=3); r2 = SK & ndi.binary_dilation(band, K8, iterations=3)
            if g2.sum() >= 6 and r2.sum() >= 6: out['band'] = abs(med(g2) - med(r2))
    return out

# ---------------------------------------------------------------- the judge folder
BG = (78, 74, 52, 255); INK = (24, 22, 20, 255)
def cell(hid, body, c, fac, i, box=(8, 0, 88, 104), moon=False, cols=None, hair=None):
    a = figure(hid, body, c, fac, i, cols=cols, hair=hair) if hid else figure(None, body, c, fac, i, hair=hair)
    im = Image.new('RGBA', (W, H), BG); im.alpha_composite(Image.fromarray(a, 'RGBA'))
    if moon: im = Image.fromarray(C2.night(np.array(im)), 'RGBA')
    return im.crop(box)
def label(im, t, xy, col=(236, 230, 210, 255)): ImageDraw.Draw(im).text(xy, t, fill=col)
def grid(rows, k=2, top=14, lw=0, title=''):
    """rows: [(label, [cells])] -> one image, scaled k"""
    cw = max(sum(c.width + 2 for c in cs) for _, cs in rows) + lw; ch = sum(cs[0].height + 2 for _, cs in rows)
    o = Image.new('RGBA', (cw, ch + top), INK); label(o, title, (2, 1)); y = top
    for lab, cs in rows:
        x = lw
        for c in cs: o.paste(c, (x, y)); x += c.width + 2
        label(o, lab, (2, y + 2)); y += cs[0].height + 2
    return o.resize((o.width * k, o.height * k), Image.NEAREST)
PICKS = [('idle', 0), ('walk', 2), ('run', 1), ('axe', 2), ('axe', 5), ('sit', 0)]
HAT_DYES = ['#8a5a2a', '#b83a2a', '#2a4a7a', '#3a6a3a', '#e0d8c8', '#2a2a2e', '#c89a3a']   # (LOOK_OPTS.hatColor)
def piece_sheet(hid, path):
    rows = []
    for body in ('m', 'f'):
        for fac in FACINGS:
            rows.append((f'{body} {fac}', [cell(hid, body, c, fac, i) for c, i in PICKS]))
    rows.append(('night', [cell(hid, b, 'idle', f, 0, moon=True) for b in 'mf' for f in ('S', 'W', 'N')]))
    rows.append(('dyes', [cell(hid, 'm', 'idle', 'S', 0, cols=dict(HATS[hid]['defs'], hatColor=d)) for d in HAT_DYES[:6]]))
    grid(rows, k=2, lw=0, title=f'{HATS[hid]["label"]}: male then female, S W N E: idle, walk, run, axe wind-up, axe hit, sit; night (moonlight only); '
         f'six hat dyes').save(path, optimize=True)
def zoom_sheet(hids, path):
    rows = []
    for hid in hids:
        rows.append((hid, [cell(hid, b, c, f, i, box=(4, 0, 92, 74)) for b in 'mf' for c, f, i in (('idle', 'S', 0), ('idle', 'W', 0), ('idle', 'N', 0), ('idle', 'E', 0))]))   # (round 2:
        # the box widened for the straw's 65 px brim)
    grid(rows, k=3, title='idle S W N E, male | female, at 3x').save(path, optimize=True)
RULE_PICKS = [('axe', 1), ('axe', 2), ('axe', 3), ('pick', 2), ('pick', 3), ('hoe', 2), ('hoe', 3), ('rod', 3), ('strike', 1)]
def rule_sheet(hids, path, r3=True):
    rows = [(hid, [cell(hid, 'm', c, 'N', i, box=(4, 0, 92, 96)) for c, i in RULE_PICKS]) for hid in hids]
    # round 3 beside round 4: the cowboy at the axe's wind-up from behind
    pk = os.path.join(RUN, 'cache', 'r3_cowboy_m.pkl')
    if r3 and os.path.exists(pk):
        r3 = pickle.load(open(pk, 'rb'))
        cs = []
        for i in (1, 2, 3):
            L = np.zeros((H, W, 4), np.uint8); L[:FH] = r3[('axe', 'N', i)]['L']; a = figure(None, 'm', 'axe', 'N', i)
            cut = is_cut(L); Lc = L.copy(); Lc[cut] = 0
            hl = figure(None, 'm', 'axe', 'N', i)   # (the base with the hair; the r3 hat over it, its cut taken out of the hair)
            G = HV.frames('m')[('axe', 'N', i)]; base = figure(None, 'm', 'axe', 'N', i, hair='bald')
            st = DEF_HAIR['m']; sp = HV.sprite(st, 'm', HV.pitch_ref('m')[('N', G.pitch)], G.lag[:2], 'axe')
            hr = HV.paste(sp, G, G.zk); hr[cut] = 0; m_ = hr[..., 3] > 0; base[m_] = hr[m_]
            Lr = recolour(Lc, {'hatColor': '#3a2416', 'hat2': '#d8ccb0'}); m2 = Lr[..., 3] > 0; base[m2] = Lr[m2]
            im = Image.new('RGBA', (W, H), BG); im.alpha_composite(Image.fromarray(base, 'RGBA')); cs.append(im.crop((4, 0, 92, 96)))
        cs += [cell('cowboy', 'm', 'axe', 'N', i, box=(4, 0, 92, 96)) for i in (1, 2, 3)]
        rows.append(('r3|r4', cs))
    grid(rows, k=2, lw=0, title='the hat rule facing N (male): axe N1 N2 N3, pick N2 N3, hoe N2 N3, rod N3 (power), club N1' + ('; last row: the cowboy, round 3 '
         '(axe N1-N3) beside round 4' if r3 and os.path.exists(pk) else '')).save(path, optimize=True)
HELD_POSES = [('axe', 2), ('axe', 5), ('pick', 2), ('hoe', 2), ('rod', 3), ('rod', 5), ('can', 2), ('strike', 1)]   # (not HELD: that
# name is the held materials' table, which this list overwrote at import, so no held line held its step in s0)
def held_sheet(hids, path):
    rows = [(f'{hid} {f}', [cell(hid, 'm', c, f, i, box=(0, 0, 96, 104)) for c, i in HELD_POSES]) for hid in hids for f in ('S', 'W', 'E')]
    grid(rows, k=2, title='the held poses, male, S W E: axe wind-up, axe hit, pick wind-up, hoe wind-up, rod power, rod cast, can pour, club wind-up').save(path, optimize=True)
HAIR_SHOW = ['short', 'pixie', 'afro', 'long', 'spacebuns', 'ponytail', 'mohawk', 'topknot']
def hair_sheet(hids, path):
    rows = [(f'{hid} {f}', [cell(hid, 'm' if st not in ('long', 'spacebuns', 'ponytail', 'pixie') else 'f', 'idle', f, 0, box=(10, 0, 86, 100), hair=st) for st in HAIR_SHOW])
            for hid in hids for f in ('S', 'N')]
    grid(rows, k=2, title='the hair stays under the hat: ' + ', '.join(HAIR_SHOW) + ' (idle S and N)').save(path, optimize=True)
def strip_1x(hids, path):
    rows = []
    for moon in (False, True):
        for hid in hids:
            rows.append(((' night' if moon else '') + hid, [cell(hid, b, 'idle', f, 0, box=(6, 0, 90, 104), moon=moon) for b in 'mf' for f in FACINGS]))
    o = grid(rows, k=1, title='')
    o = o.resize((o.width // 2, o.height // 2), Image.LANCZOS); o.resize((o.width * 2, o.height * 2), Image.NEAREST).save(path, optimize=True)
TODAY_HATS = {h: h for h in ('cowboy', 'witch', 'top', 'straw', 'beanie', 'beret', 'slouch', 'watchcap', 'toque', 'furhat', 'cap', 'trucker', 'backcap', 'peaked', 'newsboy', 'flatcap',
                               'bucket', 'boater', 'fedora', 'bowler', 'alpine', 'tricorn', 'hardhat', 'minerhat', 'hood', 'sackhood', 'balaclava',
                               'earmuffs', 'deerstalker')}
def today_vs_new(hids, path):
    D2 = os.path.normpath(os.path.join(HERE, '..', '..')); rows = []
    base = Image.open(os.path.join(D2, 'spr', 'lpc', 'pl', 'pl_body_shirt.png')).convert('RGBA'); R1 = {'S': 10, 'W': 9, 'N': 8, 'E': 11}
    for hid in hids:
        im = Image.open(os.path.join(D2, 'spr', 'lpc', 'pl', f'pl_hat_{TODAY_HATS[hid]}.png')).convert('RGBA'); cs = []
        for f in FACINGS:
            c1 = Image.new('RGBA', (48, 52), BG); c1.alpha_composite(base.crop((0, R1[f] * 64, 48, R1[f] * 64 + 52))); c1.alpha_composite(im.crop((0, R1[f] * 64, 48, R1[f] * 64 + 52)))
            cs.append(c1)
        for f in FACINGS:
            c2 = cell(hid, 'm', 'idle', f, 0, box=(0, 0, 96, 104)); cs.append(c2.resize((48, 52), Image.LANCZOS))
        rows.append((hid, cs))
    grid(rows, k=3, title='today (1x) S W N E | v2 at the game\'s 1x S W N E').save(path, optimize=True)

NOTE_PALE = ('beanie', 'beret', 'slouch', 'watchcap', 'toque', 'furhat', 'cap', 'trucker', 'backcap', 'peaked', 'newsboy', 'flatcap',
             'bucket', 'boater', 'fedora', 'bowler', 'alpine', 'tricorn', 'hardhat', 'minerhat', 'hood', 'sackhood', 'balaclava', 'earmuffs', 'deerstalker')   # (the coordinator, after batch 3 round 1: on batch 3 and every remaining hat too)   # (the caps:
# the coordinator's ruling 1 on batch 2 round 1, the knits' ruling)   # (the coordinator's ruling on batch 1 round 2) a pale soft hat in the
# maker's palest colour on the palest skin leaving 1-9 px a frame unparted is an edge case of two extremes (a pale knit and its cream cuff
# share one value by moonlight); the cuff and the outline part it everywhere else: a NOTE with its counts, the critic's eye decides
NOTE_1PX = ('straw',)   # (the lock round, the coordinator's ruling) the straw's last unparted px at night, 1 a frame facing S (the bold outline's
# doubled px under the brim's corner over the temple), is a NOTE, not a fault
def note1(hid, u_):
    """the unparted contacts (clip, facing+frame, ..., px) are a NOTE: a NOTE_1PX hat, every one facing S, 1 px a frame"""
    return hid in NOTE_1PX and bool(u_) and all(str(f).startswith('S') and int(px) <= 1 for _, f, *_m, px in u_)

def check_lines(hids, bodies=('m', 'f')):
    # (batch 4 round 2) every line prints EVERY fault it finds: round 1's printed only each line's first four and hid most of its scope
    L = []; P = lambda ok: 'PASS' if ok else 'FAIL'
    for hid in hids:
        L.append(''); L.append(f'{HATS[hid]["label"]} ({hid}), first pick {HATS[hid]["defs"]}')
        for b in bodies:
            w, n, bad = drift(hid, b); L.append(f'{P(w == 0 and n > 0)} hat-drift {hid} {b}: {w} px over {n} comparisons (every frame of every clip against its clip\'s first with that facing and pitch, moved by the head\'s offset; none compared is a FAIL)' + (f' ({", ".join(bad)})' if bad else ''))
            wp = drift(hid, b, plant=('walk', 'S', 2))[0]; L.append(f'{P(wp > 0)} hat-drift-can-fail {hid} {b}: a planted 1 px shift on walk S2 measures {wp} px')
            e = in_frame(hid, b); L.append(f'{P(not e)} hat-in-frame {hid} {b}' + (f': {", ".join(e)} (FOR A RULING: the reach\'s deepest frames carry the head 25-28 px forward and bow it 8-10 degrees, so a brim reaching past the brow side on runs off the cell; HATS2.md round 2)' if e else ': no frame cuts it at its sides'))
            nC, bC = cleanup_reach(hid, b); L.append(f'{P(not bC)} paste-clean {hid} {b}: {nC} frames where a part in front cuts it; every piece the clean-up drops touches the cut' + (f': {"; ".join(bC)}' if bC else ''))
            em = empty(hid, b); L.append(f'{P(not em)} hat-shown {hid} {b}: ' + (f'empty in {", ".join(em)}' if em else f'drawn in all {len(HV.frames(b))} frames (no hide list)'))
            n, bad = meet(hid, b); L.append(f'{P(not bad)} tool-meets-hat {hid} {b}: {n} tool frames facing S, W and E (side on 2+ px off the hat over the head, and past the brow a crossing of the brim; front on a crossing, behind a broad edge or hidden; never a kiss, a 1 px gap or a sliver)' + (f': {"; ".join(bad)}' if bad else ''))
            if hid in CLEAR_SIDE:
                n, bad = side_clear(hid, b); L.append(f'{P(not bad)} side-clear {hid} {b}: {n} tool frames side on, every hat px 2+ px off the tool (the brim clears the hafts, the coordinator\'s ruling)' + (f': {"; ".join(bad)} clear' if bad else ''))
            if hid in OVERHANG:   # (the coordinator's ruling on the newsboy's round 3) a tip ending under the tool: reported in a transitional
                # frame (under 140 ms, no key pose), a fault in a held one; the rod clip draws the puff 2 px clear (CLIP_VAR)
                n_, fs_ = cross_show(hid, b); cr_ = [f for f, k, _ in fs_ if k >= 3]
                hb_ = [f'{f} ({k} px)' for f, k, hd in fs_ if k < 3 and hd]; tr_ = [f'{f} ({k} px)' for f, k, hd in fs_ if k < 3 and not hd]
                L.append(f'{"FAIL" if hb_ else "PASS"} overhang-cross {hid} {b}: side on {n_} tool frames lie over the puff past the brow; a crossing (3+ px in front) in '
                         f'{len(cr_)}; held frames with the tip under the tool: ' + (', '.join(hb_) if hb_ else 'none') + '; transitional (reported, not failed): ' + (', '.join(tr_) if tr_ else 'none'))
                cv = [k for k in CLIP_VAR.get(hid, {})]; nC, bC = side_clear(hid, b, clips=cv)
                L.append(f'{P(not bC and nC > 0)} clip-clear {hid} {b}: side on every frame of its own-shape clips ({", ".join(cv)}: {nC} frames), every hat px 2+ px off the tool' + (f': {"; ".join(bC)}' if bC else ''))
            if hid in CLIP_VAR and hid not in OVERHANG:   # (batch 4 round 2) a clip's own shape side on: every frame of it 2+ px off the tool
                cv = [k for k in CLIP_VAR[hid]]; nC, bC = side_clear(hid, b, clips=cv)
                L.append(f'{P(not bC and nC > 0)} clip-clear {hid} {b}: side on every frame of its own-shape clips ({", ".join(cv)}: {nC} frames), every hat px off the figure 2+ px off the tool' + (f': {"; ".join(bC)}' if bC else ''))
            lb = hoe_lid(hid, b); L.append(f'{P(not lb)} hoe-lid {hid} {b}: facing N at the hoe\'s wind-up (N2, N3) the edge-on blade wholly hidden or 2+ px over the hat\'s top (never lying on it like a lid)' + (f': {"; ".join(lb)}' if lb else ''))
            n, bad = hat_rule(hid, b); L.append(f'{P(not bad)} hat-rule {hid} {b}: {n} tool frames facing N, held or not (the tool clears the hat by 2+ px, is wholly hidden, or crosses it: past its outline on two opposite ends along the tool\'s own axis, in front of it or behind it, never both)' + (f': {"; ".join(f"{c} N{i} {k}" + (" (held)" if hd else "") for c, i, k, hd in bad)}' if bad else ''))
            t = turned(hid, b); cs_ = {f: hairs2.HC(S.build(b, f, ('idle', 0), 'base_' + b, None)) for f in FACINGS}; pp = {f: HATS[hid]['fn'](cs_[f]) for f in FACINGS}
            rr = {f: brim_reach(pp[f], mid=cs_[f].hp(HEAD_MID_SIDE if f in 'WE' else 48.0, 40.0)[0]) for f in 'WS'}; vv = {f: visor_reach(pp[f]) for f in FACINGS}
            vs = [f'facing {f} its middle at x {vv[f][3]:.1f} against the crown\'s {vv[f][0]:.1f}' for f in 'WE' if vv[f]] + [f'facing {f} {vv[f][1]:.1f} and {vv[f][2]:.1f} either side' for f in 'SN' if vv[f]]
            vtxt = (f'the visor points {"back" if HATS[hid].get("back") else "forward"} side on and is centred front on within {CENTRE_TOL} px (' + '; '.join(vs) + ')') if vs else ''
            L.append(f'{P(not t)} turned {hid} {b}: ' + ('; '.join(t) if t else (f'the brim centred on its crown within {CENTRE_TOL} px in every facing (side on {rr["W"][1]:.1f} px in front, {rr["W"][2]:.1f} behind; front on {rr["S"][1]:.1f} and {rr["S"][2]:.1f})' if rr['W'] and rr['S'] else vtxt or 'no brim (nothing to centre)') + ('; the tip bent back and to the wearer\'s right in every facing' if hid == 'witch' else '')))
            if hid in SIDE_FEATURE:
                ws = wearer_side(hid, b); L.append(f'{P(not ws)} wearer-side {hid} {b}: the {"/".join(SIDE_FEATURE[hid])} on the wearer\'s left (front on the screen\'s right, from behind its left, more of it facing W than E: facing W shows the wearer\'s left)' + (f': {"; ".join(ws)}' if ws else ''))
            if hid in BROW_SHADE:
                n_, k_, u_, hd_ = shade_check(hid, b)
                L.append(f'{P(n_ > 0 and k_ == 0 and u_ == n_)} brow-shade {hid} {b}: facing S {n_} see-through px (alpha {SHADE_A}) under the bill on the brow at the idle; '
                         f'{k_} of them read as the hat (hatmask: so drift, hat-in-frame, the tool and hat-rule checks and the night\'s hat px skip them; the paste\'s clean-up never drops them), '
                         f'{u_} lie over the figure, none in the air past the head (the night measures read the px beneath: skin {hd_[0]}, hair {hd_[1]}, the rest the eyes and brows)')
            if hid in COVER:   # (batch 4) the coverings gather all the hair in
                n_, cv = cover_all(hid, b); L.append(f'{P(not cv and n_ > 0)} cover-all {hid} {b}: every style and beard ({n_} pastes over {len(COVER_PICKS)} frames): no hair and no beard px shows anywhere in the cell (the covering\'s cut)' + (f': {"; ".join(cv)}' if cv else ''))
            elif hid in NO_CUT:   # (batch 4) the earmuffs: on the ears, no hair cut
                mo = muffs_on(hid, b); L.append(f'{P(not mo)} muffs-on-ears {hid} {b}: every ear that shows on the idle S W N E 90%+ under a muff, and no #ff00ff cut in any frame (the band and the muffs lie over the hair)' + (f': {"; ".join(mo)}' if mo else ''))
            else:
                hu = hair_under(hid, b); L.append(f'{P(not hu)} hair-under {hid} {b}: every style ({len(HAIR_ALL)}) on the idle, S W N E: no hair above the hat\'s lowest row in its columns outside it' + (f': {"; ".join(hu)}' if hu else ''))
            res = [(c, f, i, night_frame(hid, b, c, f, i)) for c, f, i in NIGHT_PICKS]
            sk = min(r['skin'] for *_, r in res if r.get('skin') is not None)
            flag = ' (FLAGGED: within 5% of the line)' if NIGHT_GAP <= sk < NIGHT_GAP * 1.05 else ''
            if sk >= NIGHT_GAP:
                L.append(f'PASS night-skin {hid} {b}: the hat against the skin over the figure at least {sk:.3f} (want {NIGHT_GAP}; idle S W N E, walk, axe wind-up S and N, sit){flag}')
            elif hid in NIGHT_SKIN_EDGE:   # (batch 2 round 1's ruling 2) where the area gap fails, the parting edge along the skin contact
                fails_ = [(c, f, i) for c, f, i, r in res if r.get('skin') is not None and r['skin'] < NIGHT_GAP]
                sh = [(c, f, i) + skin_part_share(hid, b, c, f, i) for c, f, i in fails_]
                bad_ = [x for x in sh if x[3] and x[4] / x[3] < LIT_SHARE]
                L.append(f'{P(not bad_)} night-skin {hid} {b}: the hat against the skin over the figure {sk:.3f}, under {NIGHT_GAP}: the parting-edge rule '
                         f'(the coordinator\'s ruling) where the gap fails: a line 0.08+ from both along {LIT_SHARE:.0%}+ of the skin contact: '
                         + ', '.join(f'{c} {f}{i} {pa} of {n_} px ({pa / max(1, n_):.0%})' for c, f, i, n_, pa in sh))
            else:   # (the coordinator's ruling: a pale hat is parted from the skin and the hair by a line, measured at the boundary)
                bb = [(c, f, i, boundary(hid, b, c, f, i)) for c, f, i in NIGHT_PICKS]
                n_ = sum(v[0] for *_, r in bb for v in r.values()); u_ = [(c, f, i, k, v[1]) for c, f, i, r in bb for k, v in r.items() if v[1]]
                st_ = P(not u_) if not note1(hid, u_) else 'NOTE'
                L.append(f'{st_} night-skin {hid} {b}: the hat against the skin over the figure {sk:.3f}, under {NIGHT_GAP} (a pale hat by moonlight): '
                         f'the ruling\'s boundary test instead, {n_} contact px with the skin and the hair in the same frames, '
                         + (f'unparted: ' + ', '.join(f'{c} {f}{i} {k} {u} px' for c, f, i, k, u in u_) if u_ else 'every one parted by a line 0.08+ from both (the outline, the brim\'s under edge, the band) or 0.08 apart'))
            hb = [(c, f, i, r) for c, f, i, r in res if 'hair_gap' in r and r['hair_gap'] < NIGHT_GAP and r['lit_share'] < LIT_SHARE]
            ls = [r['lit_share'] for *_, r in res if 'hair_gap' in r and r['hair_gap'] < NIGHT_GAP]
            L.append(f'{P(not hb)} night-hair {hid} {b}: where it meets the hair, 0.08 apart or a lit edge (0.08+ from both) along {LIT_SHARE:.0%}+ of the contact; '
                     + (f'the lit edge along at least {min(ls):.0%} where the gap is under 0.08' if ls else 'every contact 0.08+ apart') + (f'; fails: ' + ', '.join(f'{c} {f}{i} gap {r["hair_gap"]:.3f} lit {r["lit_share"]:.0%}' for c, f, i, r in hb) if hb else ''))
            bd = [r['band'] for *_, r in res if 'band' in r]
            L.append(f'{P(all(x >= NIGHT_GAP for x in bd))} band-rule {hid} {b}: ' + (f'the second colour where it is a band against the skin at least {min(bd):.3f}' if bd else 'no band of the second colour borders the skin (the band rule does not apply)'))
    L.append(''); L.append(f'pale hats at night (the coordinator\'s ruling, as the white tops\' ruling 2): each hat in the maker\'s palest colour {PALE_HAT} '
                           f'on the palest skin {C2.PALE_SKIN}, the boundary test in the night frames, both bodies')
    for hid in hids:
        cols = dict(HATS[hid]['defs'], hatColor=PALE_HAT); n_ = 0; u_ = []
        for b in bodies:
            for c, f, i in NIGHT_PICKS:
                for k, v in boundary(hid, b, c, f, i, cols=cols, skin=C2.PALE_SKIN).items():
                    n_ += v[0]
                    if v[1]: u_.append(f'{b} {c} {f}{i} {k} {v[1]} px')
        st_ = P(not u_) if not note1(hid, [tuple(x.split(' ')[1:3]) + (None, None, int(x.split(' ')[-2])) for x in u_]) else 'NOTE'
        tot = sum(int(x.split(' ')[-2]) for x in u_)
        if u_ and hid in NOTE_PALE: st_ = 'NOTE'
        L.append(f'{st_} night-pale {hid}: {n_} contact px with the skin and the hair, ' + (f'unparted {tot} px in {len(u_)} of {2 * len(NIGHT_PICKS)} frames: ' + ', '.join(u_) if u_ else 'every one parted by a line')
                 + (' (the coordinator\'s ruling: a NOTE)' if st_ == 'NOTE' else ''))
    L.append(''); L.append('can-fail self-tests')
    got = boundary('straw', 'm', 'idle', 'S', 0, plant=flat_edge)
    L.append(f'{"PASS" if any(v[1] for v in got.values()) else "FAIL"} night-boundary-can-fail: the straw with every px within 2 px of its edge painted its own '
             f'median fill (no outline, no under edge, no band at the edge), idle S: ' + ', '.join(f'{k} {v[1]} of {v[0]} contact px unparted' for k, v in got.items()) + ' (want some)')
    got = boundary('hardhat', 'm', 'axe', 'S', 2, plant=flat_edge)   # (batch 4 round 2: the tool drawn over the hat and the skin the hat's render
    # re-shades are left out of the hat's px; the measure still bites on a frame with the tool over the crown)
    L.append(f'{"PASS" if any(v[1] for v in got.values()) else "FAIL"} night-front-can-fail: the hard hat at the axe\'s wind-up S2 (the blade over the crown, '
             f'no px of the hat\'s) with its edge painted flat: ' + ', '.join(f'{k} {v[1]} of {v[0]} contact px unparted' for k, v in got.items()) + ' (want some)')
    keep = dict(COWBOY_SIDE); COWBOY_SIDE['L'] = 21.0; _SPR.clear(); _BK.clear(); bad = []
    tf = HV.tool_frames('m'); fr = HV.frames('m')
    for k in (('axe', 'W', 3), ('pick', 'W', 3), ('axe', 'E', 3)):
        got = side_meet(tf[k], hatmask(layer('cowboy', 'm', fr[k])))
        if got: bad.append(f'{k[0]} {k[1]}{k[2]} ' + ', '.join(f'{kd} {px} px' for px, kd in got))
    COWBOY_SIDE.update(keep); _SPR.clear(); _BK.clear()
    L.append(f'{"PASS" if len(bad) == 3 else "FAIL"} side-meet-can-fail: the cowboy\'s side-on brim at 21 px (its tip on the haft) reads ' + ('; '.join(bad) if bad else 'clean') + ' (want a fault on all three)')
    keep = dict(COWBOY_SIDE); COWBOY_SIDE['L'] = 19.0; _SPR.clear(); _BK.clear(); n, bad = side_clear('cowboy', 'm'); COWBOY_SIDE.update(keep); _SPR.clear(); _BK.clear()
    L.append(f'{"PASS" if bad else "FAIL"} side-clear-can-fail: the cowboy\'s side-on brim at 19 px reads ' + ('; '.join(bad) if bad else 'clear') + ' (want a fault: the rod\'s power frame)')
    for b in bodies:
        ws = wearer_side('alpine', b, fn=lambda c: alpine(c, feather=ALPINE_FEATHER_R1))
        L.append(f'{"PASS" if ws else "FAIL"} wearer-side-can-fail {b}: the alpine with round 1\'s feather (drawn facing E) reads ' + ('; '.join(ws) if ws else 'right') + ' (want a fault)')
        t = turned('cap', b, fn=lambda c: cap(c, 'cap', back=True), facings='WE')
        L.append(f'{"PASS" if len(t) == 2 else "FAIL"} turned-visor-can-fail {b}: the cap with its visor drawn backward reads ' + ('; '.join(t) if t else 'turned the right way') + ' (want a fault facing W and E)')
        SHADE_SKIP[0] = False; n_, k_, u_, hd_ = shade_check('cap', b); SHADE_SKIP[0] = True
        L.append(f'{"PASS" if n_ and k_ == n_ else "FAIL"} shade-skip-can-fail {b}: with the shade not set apart, the cap\'s hatmask counts {k_} of its {n_} brow-shade px as the hat (want all)')
    for b in bodies:
        t = turned('cowboy', b, fn=cowboy_side_s0, facings='WE')
        L.append(f'{"PASS" if len(t) == 2 else "FAIL"} turned-can-fail {b}: s0\'s cowboy brim (front 15.4, back 33) reads ' + ('; '.join(t) if t else 'centred') + ' (want a fault facing W and E)')
    keep = COWBOY_BACK_TOP; globals()['COWBOY_BACK_TOP'] = 8.0; _SPR.clear(); _BK.clear(); lb = hoe_lid('cowboy', 'm'); globals()['COWBOY_BACK_TOP'] = keep; _SPR.clear(); _BK.clear()
    L.append(f'{"PASS" if lb else "FAIL"} hoe-lid-can-fail: the cowboy with round 4\'s crown (8.0 from behind) reads ' + ('; '.join(lb) if lb else 'clear') + ' (want a fault)')
    for nm, got in rule_canfail('m'): L.append(f'{"PASS" if got else "FAIL"} hat-rule-can-fail: {nm} at the axe\'s wind-up facing N reads: {got or "passed"} (want a fault)')
    keep = (TOQUE_DIP, HATS['toque']['fn']); globals()['TOQUE_DIP'] = 2.4; _SPR.clear()
    HATS['toque']['fn'] = toque_r2; got = [k for c_, i_, k, _ in hat_rule('toque', 'm')[1] if c_ == 'pick' and i_ == 3]
    globals()['TOQUE_DIP'], HATS['toque']['fn'] = keep; _SPR.clear()
    L.append(f'{"PASS" if got else "FAIL"} wholly-front-can-fail: the chef\'s hat with round 2\'s lobes, the pick in front at N3 (its tip 1 px under the puff\'s top) reads: {got[0] if got else "passed"} (want a fault)')
    hid_, b_, k_ = HAT_CLEAN_CANFAIL
    n_, bad_ = cleanup_reach(hid_, b_, clean='whole', only=[k_], plant=True); n2, bad2 = cleanup_reach(hid_, b_, only=[k_], plant=True)
    L.append(f'{"PASS" if bad_ and not bad2 else "FAIL"} paste-clean-can-fail: the {hid_} ({b_}) at {k_} with a lone speck planted over its top, pasted the old way '
             f'(every small piece of the whole sprite dropped once a hand cuts it), reads {bad_[0] if bad_ else "clean"} (want a fault); pasted now, {bad2[0] if bad2 else "clean"}')
    n_, pa = skin_part_share('trucker', 'm', 'idle', 'N', 0, plant=skin_flat)
    L.append(f'{"PASS" if n_ and pa / n_ < LIT_SHARE else "FAIL"} skin-edge-can-fail: the trucker from behind with every px within 2 px of its edge and the skin '
             f'beside it painted the skin\'s commonest colour (no seam, nothing parting them) reads {pa} of {n_} skin contact px parted (want under {LIT_SHARE:.0%})')
    if any(h in COVER for h in hids):   # (batch 4 round 2) the coverings' two new readings, each shown to matter
        COVER_FIG[0] = False; _SPR.clear(); got = [k for c_, i_, k, _ in hat_rule('hood', 'm')[1] if c_ == 'pick' and i_ == 2]; COVER_FIG[0] = True; _SPR.clear()
        # (round 3b: the taller hood hides the axe's lift N1 wholly, the round-2 case; the pick's held wind-up N2 is the case now)
        L.append(f'{"PASS" if got else "FAIL"} cover-fig-can-fail: the hood with its px on the bare figure read as the hat (fig_of off) at the pick\'s wind-up N2 reads: {got[0] if got else "passed"} (want a fault)')
        keep = (dict(CLIP_VAR_S), dict(CLIP_VAR_N), dict(CLIP_VAR)); [d.pop('sackhood', None) for d in (CLIP_VAR_S, CLIP_VAR_N, CLIP_VAR)]; _SPR.clear()
        got = meet('sackhood', 'm')[1]; CLIP_VAR_S.update(keep[0]); CLIP_VAR_N.update(keep[1]); CLIP_VAR.update(keep[2]); _SPR.clear()
        L.append(f'{"PASS" if got else "FAIL"} clip-shape-can-fail: the sack hood with every clip in its everyday shape reads {"; ".join(got) if got else "clean"} (want a fault)')
    if any(h in DRAPE for h in hids):   # (the coordinator's ruling, round 3: the hood's drape below the chin side on by BELOW_CHIN)
        ok, info = drape_canfail(); L.append(f'{"PASS" if ok else "FAIL"} drape-chin-can-fail: side on, the drape below the chin by the hair\'s BELOW_CHIN rule, the strict 2 px zone over the head and above the chin, on drawn cases: {info} (want pass, then fail on the other five)')
    ok, info = HV.meet_selftest(); L.append(f'{"PASS" if ok else "FAIL"} tool-meets-can-fail: hair2v\'s drawn cases read {info}')
    ok, info = HV.crossing_selftest(); L.append(f'{"PASS" if ok else "FAIL"} crossing-can-fail: {info}')
    return L

# ---- round 2's lean folder: old (s0's own sheets) beside new
S0_DIR = os.path.join(HERE, 'judge', 'pl2_p1h_hats_s0')
def _rows_of(path, top, rh, n):
    im = Image.open(path).convert('RGBA'); return [im.crop((0, top + k * rh, im.width, top + (k + 1) * rh)) for k in range(n)]
def _stack(rows, title, k=1):
    w = max(r.width for _, r in rows); o = Image.new('RGBA', (w, 16 * k + sum(r.height + 4 * k for _, r in rows)), INK); label(o, title, (2, 2)); y = 16 * k
    for lab, r in rows:
        o.paste(r, (0, y)); ImageDraw.Draw(o).rectangle((0, y, 52, y + 11), fill=INK); label(o, lab, (2, y)); y += r.height + 4 * k
    return o
def reach_sheet(hids, path, old=None, lab=('old', 'new')):
    """the reach's two deepest frames side on (the bowed brim, ruling 2), W2 W3 E2 E3, each body, at 3x: the old rows (old/reach_<b>.png)
    over the new"""
    rows = []
    for hid in hids:
        for b in 'mf':
            op = [q for q in (os.path.join(old, f'reach_{hid}_{b}.png'), os.path.join(old, f'reach_{b}.png')) if old and os.path.exists(q)]   # (per hat, else the one hat's)
            if op: rows.append((f'{lab[0]} {hid} {b}' if len(hids) > 1 else f'{lab[0]} {b}', Image.open(op[0]).convert('RGBA')))
            cs = [cell(hid, b, 'reach', f, i, box=(0, 0, 96, 96)) for f in 'WE' for i in (2, 3)]
            o = Image.new('RGBA', (sum(c.width + 2 for c in cs), 96)); x = 0
            for c in cs: o.paste(c, (x, 0)); x += c.width + 2
            rows.append((f'{lab[1]} {hid} {b}' if len(hids) > 1 else f'{lab[1]} {b}', o))
    g = _stack(rows, 'the reach side on, its two deepest frames (the bowed brim): W2 W3 E2 E3; ' + f'{lab[0]} over {lab[1]}, each body', k=1)
    g.resize((g.width * 3, g.height * 3), Image.NEAREST).save(path, optimize=True)

def clip_sheet(hids, path, body='m'):
    """(batch 4 round 2) every per-clip shape at its clip's start (STANDARD 7's per-clip rule: the shape set from the clip's first frame and
    fixed through it): per hat, clip and facing, the idle (the everyday shape), the clip's first frame drawn in the everyday shape, the same with
    the px the clip's shape changes marked red, then the clip's frames as the game shows them"""
    rows = []; box = (10, 6, 86, 98); T = (CLIP_VAR, CLIP_VAR_S, CLIP_VAR_N); fr = HV.frames(body)
    for hid in hids:
        for tab, facs in zip(T, ('WE', 'S', 'N')):
            for clip in list(tab.get(hid, {})):
                for fac in facs:
                    if clip == 'strike': S.WEAPON[0] = 'club'
                    keep = [t.pop(hid, None) for t in T]
                    try: ev0 = cell(hid, body, clip, fac, 0, box=box); evL = layer(hid, body, fr[(clip, fac, 0)])
                    finally:
                        for t, k in zip(T, keep):
                            if k is not None: t[hid] = k
                    L0 = layer(hid, body, fr[(clip, fac, 0)]); d = hatmask(evL) ^ hatmask(L0)
                    a = np.array(cell(hid, body, clip, fac, 0, box=(0, 0, W, H))); a[d] = (230, 40, 40, 255); mk = Image.fromarray(a, 'RGBA').crop(box)
                    cs = [cell(hid, body, 'idle', fac, 0, box=box), ev0, mk] + [cell(hid, body, clip, fac, i, box=box) for i in range(pl2x.CLIPS[clip]['n'])]
                    rows.append((f'{hid} {clip} {fac}: {int(d.sum())} px', cs))
    if rows:
        grid(rows, k=2, title=f'the per-clip shapes at their clip\'s start ({"male" if body == "m" else "female"}): idle (the everyday shape) | the clip\'s first frame '
             'in the everyday shape | the same, the px the clip\'s shape changes in red | the clip\'s frames as the game shows them (the shape fixed from its first frame)').save(path, optimize=True)
    return len(rows)

def lean_judge(hids, J, old=S0_DIR, lab=('s0', 's1'), reach=False):
    """the round's lean folder: old_new_idle_3x.png (s0's row over s1's for each hat), side_held.png (side on, the held poses: s0's W row
    over s1's W and E rows), hat_rule_N.png, strip_1x.png, today_vs_new.png, check.txt"""
    setup(); os.makedirs(J, exist_ok=True)
    OH = open(os.path.join(old, 'hids.txt')).read().strip().split(',') if os.path.exists(os.path.join(old, 'hids.txt')) else SAMPLE   # (the old
    # folder's hats in its sheets' order: hids.txt beside them, else the sample's four)
    zoom_sheet(hids, os.path.join(J, '_new_idle.png')); new = _rows_of(os.path.join(J, '_new_idle.png'), 42, 228, len(hids))
    oldr = _rows_of(os.path.join(old, 'idle_3x.png'), 42, 228, len(OH)) if os.path.exists(os.path.join(old, 'idle_3x.png')) else None
    rows = []
    for k, hid in enumerate(hids):
        if oldr and hid in OH: rows.append((f'{lab[0]} {hid}', oldr[OH.index(hid)]))
        rows.append((f'{lab[1]} {hid}', new[k]))
    _stack(rows, f'idle S W N E, male | female, at 3x: {lab[0]} (old) over {lab[1]} (new) for each hat').save(os.path.join(J, 'old_new_idle_3x.png'), optimize=True)
    os.remove(os.path.join(J, '_new_idle.png'))
    held_sheet(hids, os.path.join(J, '_new_held.png')); newh = _rows_of(os.path.join(J, '_new_held.png'), 28, 212, 3 * len(hids))
    oldh = _rows_of(os.path.join(old, 'held.png'), 28, 212, 3 * len(OH)) if os.path.exists(os.path.join(old, 'held.png')) else None
    rows = []
    for k, hid in enumerate(hids):
        if oldh and hid in OH: rows.append((f'{lab[0]} {hid} W', oldh[3 * OH.index(hid) + 1]))
        rows += [(f'{lab[1]} {hid} W', newh[3 * k + 1]), (f'{lab[1]} {hid} E', newh[3 * k + 2])]
    _stack(rows, 'side on, the held poses (male): axe wind-up, axe hit, pick wind-up, hoe wind-up, rod power, rod cast, can pour, club wind-up; '
           f'{lab[0]} W over {lab[1]} W and E').save(os.path.join(J, 'side_held.png'), optimize=True)
    os.remove(os.path.join(J, '_new_held.png'))
    rule_sheet(hids, os.path.join(J, 'hat_rule_N.png'), r3=False); strip_1x(hids, os.path.join(J, 'strip_1x.png')); today_vs_new(hids, os.path.join(J, 'today_vs_new.png'))
    if reach: reach_sheet(hids, os.path.join(J, 'reach_deep_3x.png'), old, lab)
    cv_ = [h for h in hids if h in ON_FIG and any(h in t for t in (CLIP_VAR, CLIP_VAR_S, CLIP_VAR_N))]
    if cv_: clip_sheet(cv_, os.path.join(J, 'clip_start.png'))   # (batch 4 round 2: the coverings' per-clip shapes at their clip's start)
    L = check_lines(hids)
    open(os.path.join(J, 'check.txt'), 'w').write('\n'.join(L) + '\n')
    return L

def judge(hids, J):
    setup(); os.makedirs(J, exist_ok=True)
    for hid in hids: piece_sheet(hid, os.path.join(J, f'piece_{hid}.png'))
    zoom_sheet(hids, os.path.join(J, 'idle_3x.png')); rule_sheet(hids, os.path.join(J, 'hat_rule_N.png')); held_sheet(hids, os.path.join(J, 'held.png'))
    hair_sheet(hids, os.path.join(J, 'hair_under.png')); strip_1x(hids, os.path.join(J, 'strip_1x.png')); today_vs_new(hids, os.path.join(J, 'today_vs_new.png'))
    L = check_lines(hids)
    open(os.path.join(J, 'check.txt'), 'w').write('\n'.join(L) + '\n')
    return L

if __name__ == '__main__':
    a = sys.argv[1]; hids = SAMPLE if sys.argv[2] in ('s0', 's1', 'sample') else BATCH1 if sys.argv[2] == 'b1' else BATCH2 if sys.argv[2] == 'b2' else sys.argv[2].split(',')
    if a == 'layers': setup(); [write(h, sys.argv[3] if len(sys.argv) > 3 else None) for h in hids]
    elif a == 'judge': print('\n'.join(judge(hids, sys.argv[3])))
    elif a == 'lean': print('\n'.join(lean_judge(hids, sys.argv[3])))
