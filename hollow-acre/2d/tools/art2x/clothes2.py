"""P1 clothes and accessories on player sheet v2 (CLOTHES2.md; PIPELINE.md 10.6): the garments as parts of style2x's rig, so a
garment moves with the joints, the bend, the lean and the follow-through in every clip and facing, and is depth-sorted against the
arms, hands and tools. The locked body code (style2x.py, pl2x.py) is not edited: each garment is the base outfit with its own
slot material and a `dress` step that edits the figure's parts after style2x's front() or side() has built them.

How a layer is made (CLOTHES2.md, the plan):
  - the base frame A: the locked base body as the game's sheet has it (spr/hd/pl2_base[_<group>]_<m|f>.png: the move group's
    frame, or a tool clip's body layer, the tool split off as pl2x.tool_layers does);
  - the garment frame B: the same frame drawn with the garment on (and everything else the base's), split the same way;
  - the layer: B's pixels that differ from A and are in the garment's own slot keys or the skin slots' keys (the skin a garment
    bares: a midriff, thighs, a neckline). What lies in front of the garment is the base's own (an arm over the torso is the same
    in A and B), so it stays a hole and the base shows; shading the garment throws onto the base's own greys is left out.
  - check: base + layer composes to B (cloth-fit).
Hats are drawn the way the hair is (hair2v.py): once per body, facing and head pitch on the bald head, pasted on the head's
whole-pixel offset, cut only where a part with a higher depth is in front; the hair under the crown is marked in #ff00ff for the
composer's cut (PIPELINE 5).

The colours: key set (b), each slot's six v2 steps of its default colour (hd_index.ramp2), so the maker's dyes work:
  top: top_phase0 (the top slot); bottom: pants; neck: acc and acc2; hat: hatColor and hat2; skin: the skin slots.

  python3 clothes2.py sample [DIR]   -> the style sample: the layers (staged in DIR/layers, NOT installed), the checks and the
                                         judge sheets in DIR (default judge/pl2_p1g_clothes_s0)
  python3 clothes2.py preview OUT    -> a quick look at every sample garment, idle S W N E and a few frames, both bodies
"""
import os, sys, math, json
os.environ.setdefault('ART2X_H', '168')
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
import pl2x
S = pl2x.S
import player2x as X2
from player2x import (H, W, PX, PY, RAMPS, MAT_ID, MAT_NAME, CAP, poly_mask, ell_mask, cap_mask, seg_param, n_ell, n_cap, n_limb,
                      n_dome, mat_split)
import hd_index as HI

HERE = os.path.dirname(os.path.abspath(__file__))
FACINGS, FH = pl2x.FACINGS, pl2x.FH
hexc = pl2x.hexc

# ---------------------------------------------------------------- the slot materials (key set b)
MATS = {'c2_shoe': 'shoes', 'c2_shoe2': 'shoes2', 'c2_shoeg': 'shoes', 'c2_shoel': 'shoes', 'c2_shoeb': 'shoes', 'c2_sole2': 'shoes2', 'c2_sheen': 'shoes2', 'c2_glint2': 'shoes2', 'c2_top': 'top_phase0', 'c2_bot': 'pants', 'c2_bot2': 'bottom2', 'c2_acc': 'acc', 'c2_acc2': 'acc2', 'c2_hat': 'hatColor',
        'c2_hat2': 'hat2', 'c2_top2': 'top2', 'c2_topd': 'top_phase0', 'c2_top2d': 'top2', 'c2_shoed': 'shoes',
        'c2_topm': 'top_phase0', 'c2_topp': 'top_phase0', 'c2_topl': 'top_phase0', 'c2_topf': 'top_phase0', 'c2_met': 'metal',
        'c2_belt': 'top2', 'c2_beltl': 'top2', 'c2_rsl': 'top2', 'c2_topb': 'top_phase0', 'c2_rib': 'top_phase0', 'c2_seam2': 'top2', 'c2_pearl': 'metal', 'c2_yokel': 'top2',
        'c2_patch': 'bottom2', 'c2_patchl': 'bottom2', 'c2_botg': 'pants', 'c2_botl': 'pants', 'c2_sock': 'ankle', 'c2_sockl': 'ankle', 'c2_sockr': 'ankle', 'c2_sockb': 'ankle',
        'c2_botd': 'pants', 'c2_sockk': 'ankle',
        'c2_topg': 'top_phase0', 'c2_top2g': 'top2', 'c2_topl1': 'top_phase0', 'c2_out': 'extra', 'c2_out2': 'outer2', 'c2_outd': 'extra', 'c2_out2d': 'outer2', 'c2_outl': 'extra',
        'c2_outl1': 'extra', 'c2_out2l': 'outer2', 'c2_outm': 'extra', 'c2_outb': 'extra', 'c2_outr': 'extra', 'c2_outg': 'extra',
        'c2_accl': 'acc', 'c2_accd': 'acc', 'c2_acc2l': 'acc2', 'c2_acc2d': 'acc2', 'c2_gem': 'gem', 'c2_gemg': 'gem', 'c2_metg': 'metal',
        'c2_accg': 'acc', 'c2_accb': 'acc', 'c2_acc2g': 'acc2'}   # (batch 6: the neck and back pieces; c2_acc2g a strap's lit edge, the lock)
SKIN_SLOTS = ('skin', 'hand', 'wrist', 'knee', 'shin', 'ankle')
_SET = []
def setup():
    if _SET: return
    pl2x.setup()
    for m, slot in MATS.items():
        RAMPS[m] = pl2x.style_ramp(slot)
        if m not in MAT_ID: MAT_ID[m] = len(MAT_NAME); MAT_NAME.append(m)
        CAP[m] = 4          # cloth stops at the light step (STANDARD 3); the highlight key is left to hair, metal and glass
        X2.MINCL[m] = 5     # big clean shapes (no speckle that would flicker frame to frame)
    # (shoes round 2) the shine and the rim at the highlight, the lit line parting the near boot from the far one at the light step:
    # each its own material held at one step (shaded, a line broke into 1-3 px pieces that the cluster rule melted into specks)
    CAP['c2_shoeg'] = 5; X2.FLOOR['c2_shoeg'] = 5; X2.MINCL['c2_shoeg'] = 2
    CAP['c2_shoel'] = 4; X2.FLOOR['c2_shoel'] = 4; X2.MINCL['c2_shoel'] = 2
    # (the coordinator, after round 2: the welly's shine and rim 1-2 steps brighter, its night-safe base kept) the rubber's sheen in the
    # second colour, a cool grey-green held at its base step: the shoes ramp's highlight is its top step, so brighter is another colour
    CAP['c2_sheen'] = 3; X2.FLOOR['c2_sheen'] = 3; X2.MINCL['c2_sheen'] = 2
    CAP['c2_glint2'] = 5; X2.FLOOR['c2_glint2'] = 5; X2.MINCL['c2_glint2'] = 2   # (round 3: the leather's warm glint, the second colour's top)
    X2.FLOOR['c2_sole2'] = 3   # (a sneaker's cream sole never shades under the cream's base: facing down it went grey-mauve)
    # (riding boots round 4, the critic: ONE unbroken highlight down the shin's lit front, held at the boot's own light step) the shaft's
    # leather stops at its base step, so that line is the only light on it and never melts into a lit plane
    CAP['c2_shoeb'] = 3
    # (batch 2, ruling 2) a top's seam where it meets the skin, and its hem's edge over a bottom: its deep step, held in any light
    for m in ('c2_topd', 'c2_top2d', 'c2_shoed'): CAP[m] = 1; X2.FLOOR[m] = 1; X2.MINCL[m] = 1   # (c2_shoed: the riding boot's shadow side)
    # (batch 2, the critic's round 1 on the shirt: "quiet the front", METHOD step 4) the cloth's quiet marks, each its own material in the
    # top's keys: c2_topm never under the MID step (v2 step 2: the bust's form and its shadow, the elbow creases: no deep blots inside the
    # cloth), c2_topp never under the base step (the plain band either side of a placket, so its buttons read as dots at 1x), c2_topl
    # the light step held (a lit edge: a pocket's top, the hem's roll side on), c2_topf the mid step held (a flap's line)
    X2.FLOOR['c2_topm'] = 2
    X2.FLOOR['c2_topp'] = 3
    CAP['c2_topl'] = 4; X2.FLOOR['c2_topl'] = 4; X2.MINCL['c2_topl'] = 2
    CAP['c2_topf'] = 2; X2.FLOOR['c2_topf'] = 2; X2.MINCL['c2_topf'] = 2
    CAP['c2_met'] = 4; X2.FLOOR['c2_met'] = 4; X2.MINCL['c2_met'] = 2   # (batch 2: a snap or a button in the metal slot, its light step held)
    # (batch 2, the uniform's belt) a band of the second colour held at its base step, its top row at the light step: shaded with the
    # torso, whose light sits on the hips while the belt rides the chest, its steps moved 1 px against the torso on the breath (drift)
    CAP['c2_belt'] = 3; X2.FLOOR['c2_belt'] = 3; CAP['c2_beltl'] = 4; X2.FLOOR['c2_beltl'] = 4; X2.MINCL['c2_beltl'] = 2
    # (batch 2 round 3) a knit rib in its own material: its 1 px columns (or rows round a cuff) are 3-4 px clusters, which the cluster rule
    # (MINCL 5) melted, so round 2's rib read as one grey row at 1x; never under the deep step's neighbour, the shadow step (floor 2)
    X2.MINCL['c2_rib'] = 2; X2.FLOOR['c2_rib'] = 1
    # a seam line in the second colour's deep step, held (the raglan's diagonal from the neck to the armpit); the western's pearl snaps,
    # the metal slot's highlight held (lit dots); a yoke's lit seam edge, the second colour's light step held
    CAP['c2_seam2'] = 1; X2.FLOOR['c2_seam2'] = 1; X2.MINCL['c2_seam2'] = 2
    CAP['c2_pearl'] = 5; X2.FLOOR['c2_pearl'] = 5; X2.MINCL['c2_pearl'] = 2
    CAP['c2_yokel'] = 4; X2.FLOOR['c2_yokel'] = 4; X2.MINCL['c2_yokel'] = 2
    # (raglan round 4, the critic: "a neutral grey tube with a highlight reads as metal pauldrons") the raglan's sleeves stop at their
    # base step: no lit stripe down the tube
    CAP['c2_rsl'] = 3
    CAP['c2_topb'] = 3; X2.FLOOR['c2_topb'] = 3   # (the raglan's hem roll side on, the body's base step held: no lit belt line)
    # (batch 3, the work trousers' lock polish) the knee patch filled in the second colour at its base step, its top edge lit, each held
    CAP['c2_patch'] = 3; X2.FLOOR['c2_patch'] = 3
    CAP['c2_patchl'] = 4; X2.FLOOR['c2_patchl'] = 4; X2.MINCL['c2_patchl'] = 2
    # (batch 3 round 2, the skirts: the coordinator, "carry form with HELD lines in the highlight step" on the dark night-safe base, as
    # the riding boot's shin line and the welly's sheen) a skirt's lit lines: c2_botg the bottom's highlight held (a pleat's lit edge,
    # the hem's lit edge, the lit side's rim), c2_botl its light step held (the lit side plane beside the rim). One pixel a row, so
    # 8-connected only: never melted (MINCL 1); a piece a part in front cuts under 3 px is dropped where it is drawn (skirt_lines)
    for m_, st_ in (('c2_botg', 5), ('c2_botl', 4)): CAP[m_] = st_; X2.FLOOR[m_] = st_; X2.MINCL[m_] = 1
    # (batch 3, the lock polish) a fold's crease beside its lit line, the bottom's deep step held (on the near-black skirts a pattern step
    # off the shading barely moved: the pleats side on read as pinstripes, the lit lines with no dark beside them)
    CAP['c2_botd'] = 1; X2.FLOOR['c2_botd'] = 1; X2.MINCL['c2_botd'] = 1
    # (batch 3, the socks as their own layers: the coordinator's ruling) drawn in the ankle slot's v2 keys, which the game maps to the
    # socks' colour (wardrobe378 wdMaps2: the ankle band is the sock's); the sock's lit top edge (its highlight step held) and the rib row
    # under the band (its shadow step held)
    CAP['c2_sockl'] = 5; X2.FLOOR['c2_sockl'] = 5; X2.MINCL['c2_sockl'] = 2   # (its highlight: on a dark sock the light step sat 0.03 over the fill by moonlight)
    CAP['c2_sockr'] = 2; X2.FLOOR['c2_sockr'] = 2; X2.MINCL['c2_sockr'] = 2
    CAP['c2_sockb'] = 3; X2.FLOOR['c2_sockb'] = 3; X2.MINCL['c2_sockb'] = 2   # (the band held at the base step: lit by the shin's normal it took
    # the light step and sat on the shaded skin's value by moonlight, seated facing S, where the band is all that shows)
    # (the lock polish, the critic: at 1x a knee sock and a shoe read as one boot) the knee sock's row just over the shoe, its light step held
    CAP['c2_sockk'] = 5; X2.FLOOR['c2_sockk'] = 5; X2.MINCL['c2_sockk'] = 2
    # (batch 4) a one-piece's skirt lines in the top's keys (the skirts' c2_botg and c2_botl, moved: the highlight and the light step held,
    # one pixel a row); the outers' materials as the top's they are moved from (TOP2OUT, BOT2OUT)
    for m_, st_ in (('c2_topg', 5), ('c2_topl1', 4), ('c2_outg', 5), ('c2_outl1', 4), ('c2_top2g', 5)): CAP[m_] = st_; X2.FLOOR[m_] = st_; X2.MINCL[m_] = 1   # (c2_top2g:
    # the second colour's highlight held, the robe's gold collar edge from behind)
    for m_ in ('c2_outd', 'c2_out2d'): CAP[m_] = 1; X2.FLOOR[m_] = 1; X2.MINCL[m_] = 1
    for m_ in ('c2_outl', 'c2_out2l'): CAP[m_] = 4; X2.FLOOR[m_] = 4; X2.MINCL[m_] = 2
    X2.FLOOR['c2_outm'] = 2; CAP['c2_outb'] = 3; X2.FLOOR['c2_outb'] = 3; X2.MINCL['c2_outr'] = 2; X2.FLOOR['c2_outr'] = 1
    # (batch 6) the neck and back pieces' held lines: a chain, a strap's lit edge, a gem and its glint, a buckle's glint (one px a row, never melted)
    for m_, st_ in (('c2_accl', 4), ('c2_accd', 1), ('c2_acc2l', 4), ('c2_acc2d', 1), ('c2_gem', 3), ('c2_gemg', 5), ('c2_metg', 5), ('c2_accg', 5), ('c2_accb', 3), ('c2_acc2g', 5)): CAP[m_] = st_; X2.FLOOR[m_] = st_; X2.MINCL[m_] = 1
    # (round 1's fixes: c2_accg, the choker's satin sheen, its acc highlight held; c2_accb its band held at the base step)
    S.OUTLINE_COLS.update(X2.hx(RAMPS[m][0]) for m in MATS)
    S.BODY_OCC = tuple(S.BODY_OCC) + ('neckband', 'necktri', 'necklace', 'pendant', 'bagstrap', 'bag', 'pack', 'packstrap', 'sash', 'apron', 'skirt', 'hood', 'scarf_wrap', 'scarf_knot', 'scarf_front', 'scarf_back', 'scarf_end', 'scarf_over', 'shawl_cap', 'shawl_fringe', 'boot', 'shirt_collar', 'trouser_hem', 'neck_roll', 'tank_skin', 'trouser_patch', 'sock')   # (this process:
    # the arm check counts what lies on the body as body, as the torso)
    _SET.append(1)

def keys_of(*slots):
    """the colours of these slots' v2 keys (all six steps), as (r, g, b)"""
    out = set()
    for s in slots: out |= {tuple(c) for c in HI.ramp2(pl2x.SLOT[s], HI.kind2(s))}
    return out

def slot_step(slot, rgb):
    """the step (0 outline .. 5 highlight) of a colour in a slot's v2 keys, or -1"""
    R = [tuple(c) for c in HI.ramp2(pl2x.SLOT[slot], HI.kind2(slot))]
    return R.index(tuple(rgb)) if tuple(rgb) in R else -1

# ---------------------------------------------------------------- the garments
def base_outfit(b):
    return dict(S.OUTFITS['base_' + b])

def _front_geo(F):
    """facing S or N: the upper body's middle cx, the chest's drop cdy, the hips' middle lx, the body's bob dy"""
    J = F.rig['J']; cx, ny = J['neck']; lx, py = J['pelvis']
    return cx, ny - 77.0, lx, py - S.HIP_Y

def part(F, name):
    return [p for p in F.parts if p.name == name]

def remat(p, rules):
    """a part's material with some pixels moved to other materials: rules [(mask, material)] over its own"""
    old = p.mat
    def f(m, old=old):
        out = old(m) if callable(old) else np.where(m, MAT_ID[old], -1)
        for mk, mt in rules: out = np.where(m & mk & (out >= 0), MAT_ID[mt], out)
        return out
    p.mat = f

def addpat(p, arr):
    p.pattern = arr if p.pattern is None else p.pattern + arr

def torso_skin_band(F, top_y, bot_y, side=False):
    """the torso's pixels between two heights on the cloth (the midriff a crop bares)"""
    Y = F.PYl if side else PY
    return (Y >= top_y) & (Y < bot_y)

WAIST = 94.6   # every bottom covers the torso from here down (the crop's midriff ends here, so a top's bared skin never lies over
# a bottom's waistband: the top layer is drawn over the bottom layer, WD_Z)

# ---- the hoodie: long sleeves with ribbed cuffs, a ribbed hem over the hips, a kangaroo pocket, the hood down on the back
def hoodie_outfit(b):
    return dict(top='c2_top', kind='tee', hem=98.0, sleeve=1.0, bust_w=0.45)

def hood_front(F, back):
    b = F.body; d = S.DIM[b]; cx, cdy, lx, dy = _front_geo(F); lag = F.lag[2]
    rw = 10.2 if b == 'f' else 11.4
    if not back:
        rw -= 1.2   # (the roll a little narrower than the back's pouch: wider, the strike's club behind the shoulder crossed it)
        # from the front the hood lies behind the neck: a thick roll round it between the jaw and the shoulders (the neck and the
        # head drawn over it)
        m = ell_mask(cx, 73.2 + cdy, rw, 4.6) & ~ell_mask(cx, 72.4 + cdy, rw - 4.2, 2.6)
        # the opening's lining, cream, along the roll's inner edge (its upper half, facing up at us), and the roll's outer top
        # edge lit: at night both part it from the hair
        lin = m & ell_mask(cx, 72.4 + cdy, rw - 2.6, 4.0) & (PY < 73.6 + cdy)
        pat = np.where(lit_top(m) & ~lin & (PY < 72.6 + cdy), 1, 0)
        F.add('hood', m, mat_split([(lin, 'c2_top2')], 'c2_top'), n_ell(cx - 1.5, 71.5 + cdy, rw, 6.0, 0.7), 29, contour=2, pattern=pat)
    else:
        # from behind it hangs on the upper back: a rounded pouch from shoulder blade to shoulder blade, its rim (the opening)
        # a darker band across its top under the head, a seam down its middle
        top = 70.6 + cdy; bot = 86.2 + cdy + lag
        pts = [(cx - rw + 0.6, top + 1.2), (cx - rw + 1.6, top + 6.0), (cx - 6.4, bot - 4.0), (cx - 2.4, bot - 0.6), (cx, bot),
               (cx + 2.4, bot - 0.6), (cx + 6.4, bot - 4.0), (cx + rw - 1.6, top + 6.0), (cx + rw - 0.6, top + 1.2), (cx, top - 0.6)]
        m = poly_mask(pts)
        lin = m & (PY < top + 3.2) & ~ell_mask(cx, top + 6.5, rw - 3.0, 4.4)   # the opening's inside: its cream lining, in shadow
        pat = np.where(lin, -1, 0)
        pat[cap_mask((cx + 0.2, top + 3.4), (cx + 0.2, bot - 1.4), 0.5) & m] -= 1                 # the seam
        rim = m & ~lin & shift(lin, 0, 1) & ~shift(lin, 0, 2)   # the rim's lit edge under the lining
        pat[rim] = 1
        F.add('hood', m, mat_split([(lin, 'c2_top2')], 'c2_top'), n_ell(cx - 3.0, top + 4.0, rw + 2.0, 12.0, 0.75), 41.5, contour=2, pattern=pat)

def hood_side(F):
    lag = F.lag[2]
    # a rounded lump at the nape and the upper back, standing 2-3 px off the back (behind the head)
    # (round 2: with the tool split in, it stands well past the back's outline, a full hood bunched behind the neck; a tool the rig
    # draws behind the torso goes to the back part, under it, as the rig sorts it)
    pts = [(49.8, 69.8), (53.6, 67.8), (57.6, 68.2), (60.4, 70.2), (61.4, 73.2), (60.8, 76.8), (59.0, 80.4), (56.6, 83.6 + lag),
           (54.2, 85.4 + lag), (52.6, 85.2 + lag), (51.8, 79.0), (51.0, 75.0)]
    m = poly_mask(F.PT(pts))
    # (it yields to the far arm raised behind the back, as the strike's wind-up does: hidden part way, the arm check read its hand cut
    # off from the arm) and to a tool the game stacks over the layer
    m &= ~parts_mask(F, lambda n: n in ('arm_far', 'hand_far')) & ~(front_tools(F) & ~part(F, 'torso')[0].mask)
    # the opening at the nape: its cream lining, in shadow, and the lit rim round its top edge (at night both part it from the hair)
    lin = poly_mask(F.PT([(49.8, 69.8), (53.4, 68.6), (56.6, 69.4), (54.0, 71.2), (51.0, 72.4)])) & m
    pat = np.where(lin, -1, 0)
    pat[lit_top(m) & ~lin] = 1
    pat[cap_mask(F.T(53.8, 76.0), F.T(53.4, 83.6 + lag), 0.5) & m] -= 1   # where it leaves the back, a fold
    pat[cap_mask(F.T(58.6, 72.6), F.T(56.4, 80.6), 0.5) & m & (pat == 0)] = -1   # its far side turning away
    c = F.T(57.0, 74.0)
    F.add('hood', m, mat_split([(lin, 'c2_top2')], 'c2_top'), n_ell(c[0] - (1.2 if not F.mir else -1.2), c[1], 5.6, 8.6, 0.8), 41.5, contour=2, pattern=pat)

def cuffs(F):
    """each sleeve's last 2.4 px a ribbed band, a step darker"""
    for p in F.parts:
        if p.name.startswith('arm') and hasattr(p, 'bones') and not p.name.startswith('armside'):
            S0, E0, W0, hc = p.bones
            L = math.dist(S0, E0) + math.dist(E0, W0)
            t2, _, _ = seg_param(E0, W0); ld = math.dist(E0, W0)
            near_wrist = p.mask & (t2 * ld > ld - 2.6) & (np.hypot(*seg_param(E0, W0)[1:]) < 4.0)
            addpat(p, np.where(near_wrist, -1, 0))

def hem_band(F, side=False, rows=2.0):
    tor = part(F, 'torso')[0]; hem = F.o['hem'] + F.dy + F.lag[2]; Y = F.PYl if side else PY
    addpat(tor, np.where(tor.mask & (Y >= hem - rows) & (Y < hem), -1, 0))

def hoodie_dress(F):
    back = F.fac == 'N'
    hem_band(F, F.side, 2.2); cuffs(F)
    tor = part(F, 'torso')[0]
    if F.side:
        hood_side(F)
        # the pocket's opening on the belly, a slant toward the hem
        pk = np.zeros((H, W), int); hem = F.o['hem'] + F.lag[2]
        pk[cap_mask(F.T(43.4, 89.4), F.T(44.6, 94.6), 0.5) & tor.mask] = -1
        pk[cap_mask(F.T(43.6, 88.6), F.T(47.6, 88.6), 0.5) & tor.mask] = -1
        addpat(tor, pk)
    else:
        hood_front(F, back)
        if not back:
            cx, cdy, lx, dy = _front_geo(F); pk = np.zeros((H, W), int)
            top = 89.6 + dy; bot = F.o['hem'] + dy + F.lag[2] - 2.4
            # the kangaroo pocket: a seam across the belly with a lit ridge over it, its two hand openings slanting out to the
            # sides in deep shadow (the pocket's mouth), the panel's lower corners rounding into the hem band
            pk[cap_mask((lx - 5.2, top), (lx + 5.2, top), 0.5) & tor.mask] = -1
            for sg in (-1, 1):
                pk[cap_mask((lx + sg * 5.2, top), (lx + sg * 8.4, bot), 0.55) & tor.mask] = -2
                pk[cap_mask((lx + sg * 5.8, top + 0.8), (lx + sg * 8.8, bot), 0.5) & tor.mask & (pk == 0)] = 1 if sg < 0 else 0
            pk[cap_mask((lx - 4.8, top - 1.0), (lx + 2.0, top - 1.0), 0.5) & tor.mask & (pk == 0)] = 1   # the ridge, lit on the left
            addpat(tor, pk)
            # the drawstrings: two cords in the trim colour from the neckline, the left a little longer, each ending in a darker tip
            cords = np.zeros((H, W), bool); tips = np.zeros((H, W), bool)
            for sg, ln in ((-1, 7.0), (1, 6.0)):
                x0 = cx + sg * 2.4; y0 = 78.0 + cdy
                cords |= cap_mask((x0, y0), (x0 + sg * 0.4, y0 + ln), 0.5)
                tips |= cap_mask((x0 + sg * 0.4, y0 + ln - 1.0), (x0 + sg * 0.4, y0 + ln), 0.5)
            put_cords(F, cords, tips)
    if F.side and not back:
        # side on one cord hangs from the neckline down the chest's front (over her bust), ending in its darker tip
        cords = cap_mask(F.T(43.8, 76.4), F.T(43.0 if F.body == 'm' else 42.2, 82.6), 0.5)
        tips = cap_mask(F.T(43.1 if F.body == 'm' else 42.3, 81.6), F.T(43.0 if F.body == 'm' else 42.2, 82.6), 0.5)
        put_cords(F, cords, tips)
    skin_seams(F)   # (batch 2, ruling 2: the cuffs and the neckline parted from the skin in any dye)

def front_tools(F, grow=1):
    """the tool pixels the game may stack over a layer: a tool part the rig draws in front of the torso, or lying over the body
    (the split's front part), grown by `grow` px. What a garment adds past the body yields to them, so the stack and the rig agree"""
    tz = min([p.z for p in F.parts if p.name == 'torso'] or [40])
    body = parts_mask(F, lambda n: n not in S.TOOL_PARTS and n not in GARMENT_PARTS)
    out = np.zeros((H, W), bool)
    for p in F.parts:
        if p.name in S.TOOL_PARTS: out |= p.mask & ((p.z >= tz) | body)
    return ndi.binary_dilation(out, iterations=grow) if grow and out.any() else out
GARMENT_PARTS = ('sash', 'apron', 'skirt', 'hood', 'scarf_wrap', 'scarf_knot', 'scarf_front', 'scarf_back', 'scarf_end', 'scarf_over', 'shawl_cap', 'shawl_fringe', 'boot', 'shirt_collar', 'trouser_hem', 'neck_roll', 'tank_skin', 'trouser_patch', 'sock')

def lit_top(m):
    """the row just under a shape's top outline (the outline drawn on its own top row): its lit edge"""
    top = m & ~shift(m, 0, 1)
    return m & shift(top, 0, 1) & ~top

def put_cords(F, cords, tips):
    """the drawstrings in the trim colour over the torso and the bust (on her the bust is drawn over the torso: under it they hid)"""
    for p in part(F, 'torso') + part(F, 'bust'):
        c_, t_ = cords & p.mask, tips & p.mask
        if not c_.any(): continue
        remat(p, [(c_, 'c2_top2')]); addpat(p, np.where(t_, -1, np.where(c_, 1, 0)))

# ---- the crop top (round 1's scoop, a ribbed hem, the midriff bare to the waist)
def crop_outfit(b):
    return dict(top='c2_top', kind='crop', hem=88.6, sleeve=0.24, bust_w=0.7)   # (0.18, round 1's, left one pixel of the far hand's edge unoutlined on the strike)

def crop_dress(F):
    # (the round-1 neckline line belongs to the low-cut top's cleavage option now: STANDARD 2b, one gentle line, only there)
    F.stamps = [st for st in F.stamps if not (st[3] == [list(".2"), list(".2"), list("2.")])]

# ---- the low-cut top: a fitted top tucked in at the waist, cap sleeves, a deep scoop trimmed with a narrow band; the cleavage
# option one gentle 1 px line, about 4 px long, in the skin's mid step (SKIN_MID: v2 step 2), never dark, never forked
def lowcut_outfit(b):
    return dict(top='c2_top', kind='crop', hem=96.6, sleeve=0.26, bust_w=0.75)

LOW = {'f': (7.4, 82.6), 'm': (8.0, 82.0)}   # the scoop's half-width at the shoulders and its lowest row at the middle
def lowcut_neck_front(F):
    cx, cdy, lx, dy = _front_geo(F); hw, lo = LOW[F.body]
    pts = [(cx - hw, 74.2 + cdy), (cx + hw, 74.2 + cdy), (cx + hw - 0.6, 77.4 + cdy), (cx + 4.8, 80.6 + cdy), (cx + 2.2, lo - 0.6 + cdy),
           (cx, lo + cdy), (cx - 2.2, lo - 0.6 + cdy), (cx - 4.8, 80.6 + cdy), (cx - hw + 0.6, 77.4 + cdy)]
    return poly_mask(pts)

def lowcut_neck_side(F):
    # side on the scoop shows as the chest's front bared from the collarbone to the bust's top
    return poly_mask(F.PT([(43.6, 73.8), (49.4, 73.8), (47.2, 76.6), (44.2, 79.6), (41.0, 81.2), (40.2, 78.2), (41.4, 75.6)]))

def lowcut_dress(F, cleavage=False):
    crop_dress(F)
    tor = part(F, 'torso')[0]; busts = part(F, 'bust')
    if F.side:
        nk = lowcut_neck_side(F)
        remat(tor, [(nk, 's2_skin')])
        trim = ndi.binary_dilation(nk, iterations=1) & ~nk & tor.mask
        addpat(tor, np.where(trim, -1, 0))
        # (the crop kind's midriff rule ends the top at its hem: here the hem is the waist, so nothing is bared below the bust)
        # round 2 (STANDARD 10b, folds): from under the arm down to the tuck at the waist, a shaded fold and a lit one before it
        fd = np.zeros((H, W), int)
        fd[cap_mask(F.T(48.4, 83.6), F.T(47.2, 93.6), 0.5)] = -1
        fd[cap_mask(F.T(45.8, 86.4), F.T(45.0, 93.4), 0.5)] = 1
        fd[cap_mask(F.T(53.0, 81.6), F.T(51.8, 93.0), 0.5)] = -1   # (batch 2, ruling 2) a fold down the back: the hanging arm hides the front ones
        addpat(tor, np.where(tor.mask & ~nk & ~trim, fd, 0))
    elif F.fac == 'S':
        nk = lowcut_neck_front(F)
        # the crop kind's own scoop is shallower: everything inside this one is skin, on the torso and over the bust's top
        remat(tor, [(nk, 's2_skin')])
        for p in busts: remat(p, [(nk, 's2_skin')])
        cx, cdy, lx, dy = _front_geo(F); lo = LOW[F.body][1] + cdy
        # the scoop's edge a narrow band a step darker, but not at its lowest point: there the cloth stays even (a dark knot under
        # the cleavage line read as the stem of a "Y")
        trim = ndi.binary_dilation(nk, iterations=1) & ~nk & ~ell_mask(cx - 0.5, lo + 0.6, 2.6, 2.2)
        knot = ell_mask(cx - 0.5, lo + 1.0, 3.2, 2.6) & ~nk
        addpat(tor, np.where(trim & tor.mask, -1, 0) + np.where(knot & tor.mask, 1, 0))
        for p in busts: addpat(p, np.where(trim & p.mask, -1, 0) + np.where(knot & p.mask, 1, 0))
        # round 2 (STANDARD 10b, folds): the cloth drawn in to the waist: drape folds from under the bust (on him from under the
        # arms) toward the middle, the left one with a lit ridge beside it, and three short folds where it tucks in at the waist
        # (on the chest's own place, cx and cdy, so they move with the torso as one: placed on the hips, the walk's sway redrew them)
        fd = np.zeros((H, W), int); wy = WAIST + cdy
        y0 = 88.2 if F.body == 'f' else 83.0; x0 = 8.6 if F.body == 'f' else 10.4
        for sg in (-1, 1): fd[cap_mask((cx + sg * x0, y0 + cdy), (cx + sg * 3.8, wy - 1.6), 0.5)] = -1
        fd[cap_mask((cx - x0 + 1.6, y0 + 0.8 + cdy), (cx - 2.4, wy - 1.8), 0.5) & (fd == 0)] = 1
        for xo, ln in ((-5.6, 2.6), (0.6, 4.8), (5.2, 2.8)): fd[cap_mask((cx + xo, wy - ln - 0.4), (cx + xo + 0.3, wy - 0.4), 0.5)] = -1   # (batch 2: the
        # middle tuck fold runs up 4.8 px: seated, the arms' shadows hid the drape folds and no fold showed on the torso)
        if F.body == 'f':
            for sg in (-1, 1): fd[cap_mask((cx + sg * 8.6, 86.4 + cdy), (cx + sg * 1.0, 87.2 + cdy), 0.55)] = -1   # the empire seam
        addpat(tor, np.where(tor.mask & ~nk & ~trim & ~knot, fd, 0))
        if F.body == 'f':
            if cleavage:
                # ONE line, 1 px wide, 4 px long, from the scoop's lowest point up between the busts, in the skin's mid step
                x = int(round(cx - 1.0)); y1 = int(math.floor(lo)) - 1   # (the scoop's last skin row)
                # only where the chest shows and the arms' shadow doesn't fall (an arm across the chest on the spellcast took the stamp,
                # and in its cast shadow the line showed as a lighter streak)
                arms = parts_mask(F, lambda n: n.startswith(('arm', 'hand')))
                shade = arms | np.roll(np.roll(arms, 1, 0), 1, 1)
                for yy in range(y1 - 3, y1 + 1):
                    if shade[yy, x]: continue
                    for only in ('torso', 'bust'): F.stamps.append(('tok', x, yy, [['2']], False, only))
    else:
        # facing N (round 2, folds): a plain back drawn in to the waist: a fold from each shoulder blade to the tuck, the left lit
        cx, cdy, lx, dy = _front_geo(F); fd = np.zeros((H, W), int); wy = WAIST + cdy
        for sg in (-1, 1): fd[cap_mask((cx + sg * 6.4, 82.6 + cdy), (cx + sg * 3.4, wy - 1.6), 0.5)] = -1
        fd[cap_mask((cx - 8.2, 84.0 + cdy), (cx - 5.0, wy - 1.8), 0.5) & (fd == 0)] = 1
        addpat(tor, np.where(tor.mask, fd, 0))
    # (batch 2, ruling 2) the seams where the cloth meets the skin, but never at the scoop's lowest point (a dark knot under the cleavage
    # line reads as the stem of a "Y", STANDARD 2b): that point is left even, and the pale check leaves it out (scoop_knot)
    kn = scoop_knot(F)
    seam = skin_seams(F, keep_out=kn)

def scoop_knot(F):
    """the low-cut's scoop's lowest point (facing S), where no seam goes"""
    if F.fac != 'S': return np.zeros((H, W), bool)
    cx, cdy, lx, dy = _front_geo(F); lo = LOW[F.body][1] + cdy
    return ell_mask(cx - 0.5, lo + 1.0, 3.2, 2.6)

# ---- the bottoms. Every bottom covers the torso from WAIST down; the legs under a skirt are skin to the hips, so a lifted
# thigh shows thigh and never anything under it
def bottom_outfit_common(b):
    return dict(top='undl', kind='tee', hem=WAIST, sleeve=0.36, bottom='c2_bot', bot='short')

def legs_of(F):
    """per leg: (part, hip, knee, ankle) on the screen"""
    J = F.rig['J']; out = []
    for p in F.parts:
        if not p.name.startswith('leg'): continue
        w = getattr(p, 'side', None) if not F.side else p.name.split('_')[1][0]
        if w is None or 'hip_' + w not in J: continue
        h0, k0, a0 = J['hip_' + w], J['knee_' + w], J['ank_' + w]
        if F.side: h0, k0, a0 = (F.X(h0[0]), h0[1]), (F.X(k0[0]), k0[1]), (F.X(a0[0]), a0[1])
        out.append((p, h0, k0, a0, w))
    return out

def leg_s(h0, k0, a0):
    """each pixel's distance along a leg from the hip (px), by the nearer of thigh and shin"""
    L1, L2 = math.dist(h0, k0), math.dist(k0, a0)
    t1, dx1, dy1 = seg_param(h0, k0); t2, dx2, dy2 = seg_param(k0, a0)
    return np.where(np.hypot(dx1, dy1) <= np.hypot(dx2, dy2), t1 * L1, L1 + t2 * L2), L1

def shorts_legs(F, inseam):
    """the legs bare from `inseam` px down the thigh: each leg opening a turned-up cuff (its fold lit over a dark under-edge)"""
    for p, h0, k0, a0, w in legs_of(F):
        s, L1 = leg_s(h0, k0, a0)
        remat(p, [(s > inseam, 's2_skin')])
        cuff = np.where((s > inseam - 1.0) & (s <= inseam) & p.mask, -1, 0) + np.where((s > inseam - 2.2) & (s <= inseam - 1.0) & p.mask, 1, 0)
        p.pattern = cuff + (0 if p.pattern is None else np.where(s > inseam, p.pattern, 0))

SHORT_INSEAM = 4.6   # px down the thigh from the hip joint (the base's shorts end at 5.9: a third of the leg)
def shorts_outfit(b):
    return dict(bottom_outfit_common(b))

def waist_fixed(F):
    """a bottom's waist rides the hips, never the hem's follow-through: the rows the lag leaves the undershirt in are cloth"""
    tor = part(F, 'torso')[0]; Y = F.PYl if F.side else PY
    remat(tor, [(Y >= WAIST + F.dy, 'c2_bot')])

SHORTS_INSEAM = 7.4   # the normal-length shorts (the wardrobe's 'shorts'): about four fifths down the thigh (9.4), above the knee
def shorts_dress(F, inseam=SHORT_INSEAM):
    shorts_legs(F, inseam); waist_fixed(F)
    tor = part(F, 'torso')[0]; Y = F.PYl if F.side else PY; dy = F.dy
    # the waistband: two rows a step darker under the waist, its fly on the front
    addpat(tor, np.where(tor.mask & (Y >= WAIST + dy) & (Y < WAIST + dy + 1.6), -1, 0))
    if not F.side and F.fac == 'S':
        cx, cdy, lx, dy = _front_geo(F); fl = np.zeros((H, W), int)
        fl[cap_mask((lx - 0.6, WAIST + dy + 2.0), (lx - 0.6, WAIST + dy + 5.4), 0.45) & tor.mask] = -1   # the fly
        for sg in (-1, 1): fl[cap_mask((lx + sg * 5.6, WAIST + dy + 0.4), (lx + sg * 5.6, WAIST + dy + 1.4), 0.5) & tor.mask] = 1   # belt loops
        addpat(tor, fl)

# the mini skirt: a flared piece from the waist past the hips; its hem rides on the thighs (a stride pushes it out front and back,
# a lifted knee lifts it) and swings a frame late. Under it the legs are skin to the hips
SKIRT_LEN = 9.6     # px from the waist to the hem at the middle (the hem about two fifths down the thigh: an ordinary mini)
SKIRT_FLARE_SIDE = 0.0   # side on, past the thighs' front and back (the can held at the far hip sits just past it)
SKIRT_FLARE = 0.8   # px the hem stands out past the thighs (wider, its back hid the far hand on the walk and its front the can)
def skirt_outfit(b):
    return dict(bottom_outfit_common(b))

def skirt_cfg(cfg=None):
    """(batch 3) a skirt's cut: its length from the waist, its flare front and back and side on, its drop off the seat; the mini's by
    default (its installed sheets drawn exactly as before)"""
    out = dict(len=SKIRT_LEN, flare=SKIRT_FLARE, flare_side=SKIRT_FLARE_SIDE, drop=SKIRT_DROP, flare_front=SKIRT_FLARE_FRONT, kind='mini')
    out.update(cfg or {}); return out

def skirt_shape_front(F, cfg=None):
    cfg = skirt_cfg(cfg); cx, cdy, lx, dy = _front_geo(F); b = F.body
    tor = part(F, 'torso')[0].mask; J = F.rig['J']
    wy = WAIST + dy
    hw = (13.0 if b == 'f' else 12.6)   # the hips' half-width at the hem (the torso's own at its foot is 12.4)
    hem = wy + cfg['len'] + F.lag[2]
    pts_l, pts_r, knees_, txs = [], [], [], []
    for w, sg in (('L', -1), ('R', 1)):
        h0, k0 = J['hip_' + w], J['knee_' + w]
        # the hem over this thigh: where the thigh is at the skirt's length, lifted with the knee (foreshortened toward us it rises)
        L = max(1e-6, math.dist(h0, k0)); u = ((k0[0] - h0[0]) / L, (k0[1] - h0[1]) / L)
        reach = hem - h0[1]
        if cfg['kind'] == 'mini':   # (the installed mini, as approved)
            ty = h0[1] + u[1] * reach if u[1] > 0.05 else h0[1] + reach * 0.4
            ty = min(hem, max(h0[1] + 3.0, ty))
            tx = h0[0] + u[0] * (ty - h0[1]) / max(0.05, u[1]) if u[1] > 0.05 else h0[0]
        else:   # (batch 3) the hem at its share of the TRUE thigh: a thigh turned toward the camera (seated facing S, a stride) shows short,
            # and extrapolated along its screen line the knee skirt ran on down the shins; past a foreshortened knee the cloth falls a
            # little over it
            fr = float(np.clip(reach / THIGH_LEN, 0.0, 1.0))
            tx, ty = h0[0] + (k0[0] - h0[0]) * fr, h0[1] + (k0[1] - h0[1]) * fr + (1.0 - min(1.0, L / THIGH_LEN)) * KNEE_FALL
            if cfg['kind'] == 'long':   # (the long skirt: past the knee the hem follows the shin, a share of its true length: seated, the
                # knee comes toward the camera and the shin hangs from it, so the hem falls down the shin, never on along the thigh's line)
                fs = float(np.clip((reach - THIGH_LEN) / SHIN_LEN, 0.0, 1.0))
                if fs > 0: tx, ty = k0[0] + (J['ank_' + w][0] - k0[0]) * fs, k0[1] + (J['ank_' + w][1] - k0[1]) * fs
                knees_.append((k0[0] + sg * (S.DIM[b]['thigh'] + cfg['flare']), k0[1], sg))
            else:
                ty += max(0.0, reach - THIGH_LEN)   # (round 2: a length past the thigh hangs straight down from the knee, the cloth's weight)
        xo = (tx + sg * (S.DIM[b]['thigh'] + cfg['flare']))   # (a hair past the thigh: a club or a can hangs just past it)
        if cfg['kind'] != 'mini' and cfg.get('hem_out') is not None:
            # (round 2, the batch note: an OUTLINE of its own) the hem stands `hem_out` px past the hips' half-width at the least: the knee
            # skirt's A-line front on (narrow at the waist, wider at the hem), the pleated skirt's straight box fall from the hips
            xo = sg * max(sg * xo, sg * (lx + sg * (hw + cfg['hem_out'])))
        (pts_l if sg < 0 else pts_r).append((xo, ty + 0.4)); txs.append(tx)
    F._hem_tx = (min(txs), max(txs))   # (the legs' x at the hem: hem_round keeps the hem's lowest point over them)
    ytop = wy - 0.4
    pts = [(lx - hw + 1.6, ytop), (lx + hw - 1.6, ytop), pts_r[0], (lx, min(pts_l[0][1], pts_r[0][1]) + 0.6), pts_l[0]]
    if cfg['kind'] == 'knee':   # (the lock polish, the critic: the flare gathered in the last rows, a bell) a straight A from the hips:
        # fitted over them to the torso's foot (the hands hide it), then one straight line out to the hem
        yh = wy + KNEE_HIP[0]
        pts = [pts[0], pts[1], (lx + KNEE_HIP[1], yh), pts_r[0], pts[3], pts_l[0], (lx - KNEE_HIP[1], yh)]
    if knees_:   # (the long skirt: over each knee as well, so a bent knee never pokes out of the cloth)
        kr = [k for k in knees_ if k[2] > 0][0]; kl = [k for k in knees_ if k[2] < 0][0]
        kro = (max(kr[0], pts_r[0][0]) if pts_r[0][1] > kr[1] else kr[0], kr[1]); klo = (min(kl[0], pts_l[0][0]) if pts_l[0][1] > kl[1] else kl[0], kl[1])
        if cfg.get('hem_min'):   # (the lock polish: with the wider hem, the knee points made the side line bend in, a bell) one straight
            # line from the hips (as the knee skirt's A) to the hem, the knee kept only where it stands outside that line
            yh = wy + KNEE_HIP[0]
            def outside(k, h, sg):
                t = (k[1] - yh) / max(1e-6, h[1] - yh); xl_ = lx + sg * KNEE_HIP[1] + (h[0] - (lx + sg * KNEE_HIP[1])) * t
                return sg * k[0] > sg * xl_
            R_ = [(lx + KNEE_HIP[1], yh)] + ([kro] if outside(kro, pts_r[0], 1) else []); L_ = ([klo] if outside(klo, pts_l[0], -1) else []) + [(lx - KNEE_HIP[1], yh)]
            pts = [(lx - hw + 1.6, ytop), (lx + hw - 1.6, ytop)] + R_ + [pts_r[0], (lx, min(pts_l[0][1], pts_r[0][1]) + 0.6), pts_l[0]] + L_
        else: pts = [(lx - hw + 1.6, ytop), (lx + hw - 1.6, ytop), kro, pts_r[0], (lx, min(pts_l[0][1], pts_r[0][1]) + 0.6), pts_l[0], klo]
    m = poly_mask(pts) | (tor & (PY >= wy))
    return m, (pts_l[0], pts_r[0])

def row_line(p0, p1):
    """a 1 px line from p0 down to p1, one pixel a row (so 8-connected and unbroken whatever its slant)"""
    out = np.zeros((H, W), bool); y0, y1 = int(round(p0[1])), int(round(p1[1]))
    for y in range(min(y0, y1), max(y0, y1) + 1):
        t = 0.0 if y1 == y0 else (y - y0) / float(y1 - y0); x = int(round(p0[0] + (p1[0] - p0[0]) * t))
        if 0 <= y < H and 0 <= x < W: out[y, x] = True
    return out

def front_of(F, z):
    """what the parts drawn over depth z cover (an arm, a hand, a tool in front)"""
    m = np.zeros((H, W), bool)
    for q in F.parts:
        if q.z > z: m |= q.mask
    return m

def keep_shown(m, front, minpx=3):
    """m less the pieces that show under `minpx` px past what lies in front (a line cut by a hand leaves no 1-2 px stub to flicker)"""
    lab, n = ndi.label(m & ~front, structure=np.ones((3, 3), bool)); out = m.copy()
    for k in range(1, n + 1):
        if (lab == k).sum() < minpx: out &= ~(lab == k)
    return out

def flare_slope(m, core):
    """a hem flares at most 1 px a row past the row above (outside the thighs' own cut): a stride's foreshortened thigh lifts one hem
    corner, and the polygon's acute corner stood out as a 1-2 row spike"""
    out = m.copy(); pl = pr = None
    for y in range(H):
        xs = np.nonzero(out[y])[0]
        if not len(xs): pl = pr = None; continue
        if pl is not None:
            cut = np.zeros(W, bool); cut[:max(0, pl - 1)] = True; cut[pr + 2:] = True
            out[y] &= ~(cut & ~core[y]); xs = np.nonzero(out[y])[0]
            if not len(xs): pl = pr = None; continue
        pl, pr = xs.min(), xs.max()
    return out

def boot_hem(F, m, above=None):
    """(batch 3 round 2) a skirt drawn over tall boots closes a 1-row sliver of leg between its hem and a boot's top (a garter, the
    boot-gap rule): where a tall boot's top (its cached layer, as the game draws it) lies two rows under the hem with one row of leg
    between, the hem drops a row in that column and meets it. Each tall boot in turn, until none leaves such a row"""
    c, i = F.frame; legs = parts_mask(F, lambda n: n.startswith('leg')); tops = []
    for k in TALL_BOOTS:
        if not os.path.exists(pkl('g', k, F.body)): continue
        L = layer_of(k, F.body, c, F.fac, i); bm = np.zeros((H, W), bool); bm[:FH] = (L[..., 3] > 0) & ~in_set(L, keys_of(*SKIN_SLOTS))
        tops.append(bm & ~shift(bm, 0, 1))   # (its TOP only: tested against the whole boot the hem ran on down a boot's side)
    # above (batch 4 round 1's fixes, the one-pieces): more of the piece's cloth whose edge is a hem too, its torso, all of it cloth (the
    # bodice bent over the thigh at the reach's half-kneel it lay right over the boot's top with one row of the far leg between),
    # and the outline style2x.bolden doubles into the empty pixel under that cloth's edge (a sliver two rows under it): the hem drops over
    # the sliver and that pixel
    anyp = parts_mask(F, lambda n: True)
    for _ in range(4):
        gap = np.zeros((H, W), bool); bridge = np.zeros((H, W), bool); cl = m if above is None else (m | above)
        dbl = shift(cl, 0, 1) & ~anyp
        for bm in tops:
            gap |= ~m & legs & shift(cl, 0, 1) & shift(bm, 0, -1)
            if above is not None:
                g2 = ~m & legs & shift(dbl, 0, 1) & shift(bm, 0, -1); gap |= g2; bridge |= shift(g2, 0, -1) & dbl
        if not gap.any(): break
        m = m | gap | bridge
    return m

def cone_plane(m, y0, y1, a=0.14, b=0.36):
    """the lit plane of a flared skirt seen as a cone lit from the top left (the light's side, the left on the screen in every facing):
    per row, the band from a to b of the row's width from its left edge, so it widens with the flare (round 2: a rim along the left
    outline was hidden behind the hanging hand)"""
    out = np.zeros_like(m)
    for y in range(max(0, int(math.ceil(y0))), min(H, int(y1) + 1)):
        xs = np.nonzero(m[y])[0]
        if len(xs) < 6: continue
        x0, w = xs.min(), xs.max() - xs.min()
        out[y, int(round(x0 + a * w)):int(round(x0 + b * w)) + 1] = True
    return out & m

def hem_round(m, xl, xr, y_from):
    """(batch 3, the lock polish: the critic, walk S2 and run S) a hem never drops toward the outside: from each leg's column at the
    hem outward its lowest row stays level or rises, so a stride's slanted hem keeps its lowest point over the forward leg. The polygon's
    outer corner below that, an acute wedge, read as a torn flap; where a corner is cut it is rounded (its outer column a row shorter)"""
    out = m.copy(); W_ = m.shape[1]
    bot = np.full(W_, -1)
    for x in range(W_):
        ys = np.nonzero(m[:, x])[0]
        if len(ys) and ys.max() >= y_from: bot[x] = ys.max()
    nb = bot.copy(); xl, xr = int(round(xl)), int(round(xr))
    for x in range(xl - 1, -1, -1):
        if nb[x] >= 0 and nb[x + 1] >= 0: nb[x] = min(nb[x], nb[x + 1])
    for x in range(xr + 1, W_):
        if nb[x] >= 0 and nb[x - 1] >= 0: nb[x] = min(nb[x], nb[x - 1])
    for sd in (-1, 1):   # (a cut corner rounded: its outermost column one row shorter than the one inside it)
        xs = [x for x in range(W_) if nb[x] >= 0 and (x < xl if sd < 0 else x > xr)]
        if not xs: continue
        xo = min(xs) if sd < 0 else max(xs)
        if any(nb[x] < bot[x] for x in xs) and 0 <= xo - sd < W_ and nb[xo - sd] >= 0 and nb[xo] >= nb[xo - sd]: nb[xo] = nb[xo - sd] - 1
    for x in range(W_):
        if nb[x] >= 0 and nb[x] < bot[x]: out[nb[x] + 1:, x] = False
    return out

KNEE_HIP = (5.0, 12.4)   # (the lock polish) the knee skirt's A starts at the torso's foot, this far under the waist and this far out
KNEE_FOLDS = ((-4.5, 0.36), (3.5, 0.70))   # (the lock polish) its two flare folds front and back: from the hips (px off the middle) to
# the hem (a share of its width from the screen's left)
KNEE_FOLDS_SIDE = ((45.8, 0.18), (51.0, 0.80))   # side on: from the hips (W's design x) to the hem (a share from the front edge)
PLEAT_FAN = 0.7   # (the lock polish) side on, the pleats' tops drawn in toward the middle: they fan from the waist
def flare_folds(m, tops, y0, y1, side_front=None):
    """(batch 3, the lock polish: the critic, "one tone plus a side shade", STANDARD 10b) held folds from the hips down to the flare: a
    lit ridge (the light step held) with its crease on the shade side, right of it (the deep step held). tops: [(x at y0, share of the
    hem row's width at y1)]; side on the share runs from the front edge (side_front: -1 the front on the screen's left, +1 its right).
    Returns (ridges, creases)"""
    ridge = np.zeros_like(m); crease = np.zeros_like(m)
    y1 = int(y1); xs = np.nonzero(m[y1])[0]
    if not len(xs): return ridge, crease
    x0, x1 = xs.min(), xs.max()
    for xt, f in tops:
        xb = (x0 + f * (x1 - x0)) if (side_front or -1) < 0 else (x1 - f * (x1 - x0))
        pt = xt if isinstance(xt, tuple) else (xt, y0)
        ln = row_line(pt, (xb, y1)) & m
        ridge |= ln; crease |= shift(ln, 1, 0) & m & ~ln
    return ridge, crease & ~ridge

LONG_PLANE = ((0.05, 0.19), (0.03, 0.16))   # (round 3) the long skirt's lit plane, front and side on: along the lit side's edge
LONG_CREASES = (((-5.5, 0.24), (0.5, 0.52), (6.0, 0.80)), ((45.6, 0.30), (50.4, 0.70)))   # its creases, front (px off the middle, a share of
# the hem's width from the left) and side on (W's design x, a share from the front edge), from the thighs to the hem band
def long_marks(m, hemrow, fr, plane, tops, y0, side_front=None):
    """(round 3, the critic: the long skirt must not share the knee skirt's lit hem and side plane) a faced hem: a 2-row band in the deep
    step under a lit seam line (the light step); the lit plane along the light side's edge; long creases (the deep step) falling from the
    thighs to the band. Rules for remat"""
    band2 = hemrow | (shift(hemrow, 0, -1) & m)
    seam = shift(hemrow, 0, -2) & m & ~band2
    ys = np.nonzero(seam.any(1))[0]
    crease = flare_folds(m & ~band2 & ~seam, tops, y0, int(np.median(ys)) - 1 if len(ys) else y0, side_front)[0] if len(ys) else np.zeros_like(m)
    plane = plane & ~band2 & ~seam & ~crease
    return [(keep_shown(plane, fr), 'c2_botl'), (keep_shown(crease, fr), 'c2_botd'), (keep_shown(band2, fr), 'c2_botd'), (keep_shown(seam, fr), 'c2_botl')]

def skirt_front2(F, cfg, cover=None):
    """(batch 3 round 2) the knee skirt and the pleated skirt, front and back: the dark night-safe cloth, its form carried by HELD lines
    in the highlight step (the coordinator; LESSONS shoes r3: on a dark cloth the light step does not show).
      knee: an A-line (narrow at the waist, the hem `hem_out` px past the hips), one lit hem edge and a lit side plane (the light's
            side: a highlight rim inside the outline and a light-step plane beside it, hips to hem);
      pleated: a straight box fall from the hips, a little shorter; four knife pleats, each one unbroken 1 px lit edge (the highlight,
            held) from under the waistband to the hem beside its dark fold, each notching the hem `notch` rows deep"""
    cx, cdy, lx, dy = _front_geo(F); wy = WAIST + dy
    m, (hl, hr) = skirt_shape_front(F, cfg)
    # what the hem's stand-off adds past the thighs' own cut yields to a tool, grown 3 px (the strike's weapon hangs at the hip from
    # behind: the A-line's flare kissed it; grown 2, the tool's doubled outline left a 1 px gap), as the drape does side on
    core, _ = skirt_shape_front(F, dict(cfg, hem_out=None)); tm = tool_mask(F)
    if cfg['kind'] == 'long': core = parts_mask(F, lambda n: n.startswith('leg') or n == 'torso')   # (the long skirt: all it adds past
    # the body yields, as it stands off the shins and the can hangs beside them)
    if tm.any(): m &= ~(m & ~core & ndi.binary_dilation(tm, structure=np.ones((3, 3), bool), iterations=4 if cfg['kind'] == 'long' else 3))   # (the long
    # skirt 4: at the hoe's hit from behind its hem by the blade left a 1 px gap at 3)
    m = flare_slope(m, core)
    if cfg['kind'] in ('knee', 'long'): m = hem_round(m, F._hem_tx[0], F._hem_tx[1], wy + 8.0)   # (the lock polish: no torn-flap corner)
    if cover is not None: m |= cover   # (OVER_BOOTS: the cloth over everything the base's shorts drew, so the layer bares no skin)
    pat = np.zeros((H, W), int)
    pat[m & (PY >= wy) & (PY < wy + 1.8)] = -1   # the waistband
    ys = np.nonzero(m.any(1))[0]; ybot = int(ys.max())
    lines = []
    if cfg['kind'] == 'pleated':
        hw = (13.0 if F.body == 'f' else 12.6) - 1.6
        for k in range(1, 5):
            f = k / 5.0; xt = lx - hw + 2 * hw * f; xb = hl[0] + (hr[0] - hl[0]) * f
            col = np.nonzero(m[:, int(round(xb))])[0]; yb = int(col.max()) if len(col) else ybot
            fold = row_line((xt, wy + 2.2), (xb, yb)) & m
            lit = shift(fold, -1, 0) & m & ~fold
            pat[fold] = -1; lines.append(lit)
            # the notch: the fold's foot cut `notch` rows up from the hem, so the hem reads pleated at 1x
            xs_ = np.nonzero(fold[yb])[0] if fold[yb].any() else [int(round(xb))]
            for x in xs_:   # (never through the cloth that covers the base's shorts)
                c_ = np.nonzero(m[:, x])[0]
                if len(c_): m[max(c_.max() - cfg['notch'] + 1, 0):c_.max() + 1, x] &= (cover[max(c_.max() - cfg['notch'] + 1, 0):c_.max() + 1, x] if cover is not None else False)
    m = boot_hem(F, m, above=part(F, 'torso')[0].mask if cfg.get('hem_torso') else None)
    hem = ndi.binary_erosion(m, iterations=1)
    pat[m & ~hem & (PY > wy + 4)] = 0   # (the silhouette's own outline there)
    dn1 = np.zeros_like(m); dn1[:-1] = m[1:]; dn2 = np.zeros_like(m); dn2[:-2] = m[2:]
    hemrow = m & dn1 & ~dn2 & (PY > wy + 5.0)
    rules = []
    fr = front_of(F, 41)
    if cfg['kind'] == 'long':   # (round 3) its own hem and light, never the knee skirt's
        rules += long_marks(m, hemrow, fr, cone_plane(m, wy + 2.4, ybot - 4, *LONG_PLANE[0]), [(lx + dx, f) for dx, f in LONG_CREASES[0]], wy + 8.0)
    elif cfg['kind'] == 'knee':
        plane = cone_plane(m, wy + 2.4, ybot - 2) & ~hemrow
        rules += [(keep_shown(hemrow, fr), 'c2_botg'), (keep_shown(plane, fr), 'c2_botl')]
        if cfg['kind'] == 'knee':   # (the lock polish) two held folds from the hips down to the flare
            rg, cr = flare_folds(m & ~hemrow, [(lx + dx, f) for dx, f in KNEE_FOLDS], wy + 3.5, ybot - 2)
            rules += [(keep_shown(rg, fr), cfg.get('ridge_mat', 'c2_botl')), (keep_shown(cr, fr), 'c2_botd')]   # (ridge_mat: the dress's in the highlight)
    else:
        pat[hemrow] = 1
        rules += [(keep_shown(np.any(lines, axis=0) & ~hemrow, fr), 'c2_botg')]
    hem_shadow(F, m, thigh_only=True)
    p = F.add('skirt', m, 'c2_bot', n_ell(lx - 4.0, wy + 4.0, 16, 14, 0.8), 41, contour=2, pattern=pat)
    remat(p, rules)

def skirt_front(F, cfg=None, cover=None):
    cfg = skirt_cfg(cfg); back = F.fac == 'N'; cx, cdy, lx, dy = _front_geo(F)
    if cfg['kind'] != 'mini': return skirt_front2(F, cfg, cover)
    m, (hl, hr) = skirt_shape_front(F, cfg)
    wy = WAIST + dy
    pat = np.zeros((H, W), int)
    pat[m & (PY >= wy) & (PY < wy + 1.8)] = -1   # the waistband
    hy = min(hl[1], hr[1]) - 1.0
    # folds from the hips to the hem: two shaded, one lit, fanning out
    for x0, x1, v in ((lx - 4.0, hl[0] + 4.4, -1), (lx + 3.2, hr[0] - 3.6, -1), (lx - 8.0, hl[0] + 1.6, 1)):
        pat[cap_mask((x0, wy + 2.6), (x1, hy), 0.5) & m] += v
    hem = ndi.binary_erosion(m, iterations=1)
    pat[m & ~hem & (PY > wy + 4)] = 0   # (the silhouette's own outline there)
    lit_hem(m, pat, PY > wy + 5.0); hem_shadow(F, m)
    F.add('skirt', m, 'c2_bot', n_ell(lx - 4.0, wy + 4.0, 16, 14, 0.8), 41, contour=2, pattern=pat)

def nmix_dome(m, x, y):
    return S.nmix((0.6, n_ell(x, y, 16, 14, 0.8)), (0.4, n_dome(m, R=5, f=0.6)))

def skirt_side(F, cfg=None, cover=None):
    """side on: the skirt's waist on the torso, its hem pushed by each thigh: the hull of the hips and both thighs down to the
    hem's length, flared"""
    cfg = skirt_cfg(cfg); b = F.body; J = F.rig['J']; dy = F.dy
    wa = F.T(52.0, WAIST); wb = F.T(44.6, WAIST)
    pts = [wa, wb]; hems = []
    for w in 'nf':
        h0, k0 = J['hip_' + w], J['knee_' + w]
        h0s, k0s = (F.X(h0[0]), h0[1]), (F.X(k0[0]), k0[1])
        L = max(1e-6, math.dist(h0s, k0s)); u = ((k0s[0] - h0s[0]) / L, (k0s[1] - h0s[1]) / L); nrm = (-u[1], u[0])
        sl = cfg['len'] - (h0[1] - (WAIST + dy)) + 0.4 + F.lag[2]
        e = (h0s[0] + u[0] * sl, h0s[1] + u[1] * sl)
        r = S.DIM[b]['thigh'] - 0.4 - 0.8 * min(1.0, sl / max(1e-6, L)) + cfg['flare_side']   # (the thigh's own half-width there)
        if cfg['kind'] == 'long' and sl > L:   # (the long skirt: past the knee the hem follows the shin, and the cloth covers the knee)
            a0 = J['ank_' + w]; a0s = (F.X(a0[0]), a0[1]); L2 = max(1e-6, math.dist(k0s, a0s))
            v = ((a0s[0] - k0s[0]) / L2, (a0s[1] - k0s[1]) / L2); ex = min(L2, (sl - L) * L2 / SHIN_LEN)
            rk = S.DIM[b]['thigh'] - 0.8 + cfg['flare_side']
            kp = [(k0s[0] + nrm[0] * rk, k0s[1] + nrm[1] * rk), (k0s[0] - nrm[0] * rk, k0s[1] - nrm[1] * rk)]
            e = (k0s[0] + v[0] * ex, k0s[1] + v[1] * ex); nv = (-v[1], v[0]); r = S.DIM[b]['shin'] + cfg['flare_side'] + 0.6 + cfg.get('hem_flare', 0.0)
            hp = [(e[0] + nv[0] * r, e[1] + nv[1] * r), (e[0] - nv[0] * r, e[1] - nv[1] * r)]
            pts += kp + hp; hems.append(e); continue
        pts += [(e[0] + nrm[0] * r, e[1] + nrm[1] * r), (e[0] - nrm[0] * r, e[1] - nrm[1] * r)]; hems.append(e)
    # the hull, so the cloth spans between the thighs in a stride
    from scipy.spatial import ConvexHull
    P = np.array(pts); hull = ConvexHull(P)
    m = poly_mask([tuple(P[i]) for i in hull.vertices])
    tor = part(F, 'torso')[0]
    # (side on it lies on the body: the hips and thighs as drawn, and the cloth spanning between the thighs in a stride; the hull's
    # straight edge across the hip's front corner covered the can held there)
    legs = parts_mask(F, lambda n: n.startswith('leg'))
    span = poly_mask([F.T(48.4, WAIST + 3.0), hems[0], hems[1]]) | poly_mask([F.T(47.0, WAIST + 6.0), F.T(51.0, WAIST + 6.0), hems[0], hems[1]])
    if cfg['kind'] != 'long': m &= tor.mask | legs | span
    elif cfg.get('hem_flare'):
        # (round 3, the critic's first fix: side on the long skirt was a narrow column, the knee skirt's width) one straight A from the
        # waist to a hem `hem_flare` px further off each shin, front and back (22 px across against the knee skirt's 18). What it adds
        # past the body keeps 2 px off any tool (side on a tool lies in the body's middle plane: the meet check); the can held at the
        # far hip shows in front of it (at round 2 the hull hid its body, 19-20 px at can W0 and W4)
        # (the lock polish: the hull followed the legs, so the run's flight read as trousers and the walk's forward shin made a lump at
        # the hem's front) straight lines from the waist's front and back to the hem's, the hem at least `hem_min` px across about its
        # middle; the cloth over the legs where the hull reaches them kept (a raised calf lifts it there)
        ys0 = np.nonzero(m.any(1))[0]
        if len(ys0) and cfg.get('straight'):
            # (the long coat's lock polish, the critic: side on her front pinched in at the waist under the bust and the back hem kicked out)
            # a straight overcoat: the front hangs straight down from the chest's front-most point (her bust), the back straight down
            # from the seat; at a stride the line runs out to the forward or back leg's hem (the coat swings with it), never in
            yb = int(ys0.max()); rows_ = np.nonzero(m[yb - 1:yb + 1].any(0))[0]; fx, bx = rows_.min(), rows_.max()
            xf, yf, xbk = straight_coat_line(F)
            if not F.mir: xfb, xbb = min(fx, xf), max(bx, xbk)
            else: xfb, xbb = max(bx, xf), min(fx, xbk)
            at = lambda y: xf + (xfb - xf) * float(np.clip((y - yf) / max(1.0, yb - yf), 0, 1))
            top_y = WAIST + dy - 0.6
            behind = np.zeros((H, W), bool)   # (an arm behind the body, the far arm swung forward at the walk's contact: the coat's front
            # running out to the forward leg covered its hand, and the arm read as hidden part way; it shows past the coat's edge instead)
            for q in F.parts:
                if (q.name.startswith('arm') or q.name.startswith('hand')) and q.z <= tor.z: behind |= q.mask
            m = (poly_mask([(at(top_y), top_y), (xbk, top_y), (xbb, yb + 0.5), (xfb, yb + 0.5)]) & ~(ndi.binary_dilation(behind, structure=np.ones((3, 3), bool)) & ~(tor.mask | legs))) | (m & legs)
            F._coat_front = (xf, yf, xfb, yb)
        elif len(ys0) and cfg.get('hem_min'):
            yb = int(ys0.max()); rows_ = np.nonzero(m[yb - 1:yb + 1].any(0))[0]; fx, bx = rows_.min(), rows_.max()
            half = max((bx - fx) / 2.0, cfg['hem_min'] / 2.0); mid = (fx + bx) / 2.0
            top = sorted([wa, wb], key=lambda q: q[0])
            m = poly_mask([top[0], top[1], (mid + half, yb + 0.5), (mid - half, yb + 0.5)]) | (m & legs)
        tm_ = tool_mask(F)
        if tm_.any(): m &= ~(ndi.binary_dilation(tm_, structure=np.ones((3, 3), bool), iterations=2) & ~(tor.mask | legs))
    m &= ~(F.PYl < WAIST + dy - 0.4) if not (F.hinge or F.hb) else ~(poly_mask(F.PT([(30, 40), (70, 40), (70, WAIST - 0.4), (30, WAIST - 0.4)])))
    m |= tor.mask & (F.PYl >= WAIST + dy)
    m = skirt_drape(F, m, cfg)
    if cover is not None: m |= cover   # (OVER_BOOTS: as front on)
    pat = np.zeros((H, W), int)
    band = poly_mask(F.PT([(30, WAIST - 0.4), (70, WAIST - 0.4), (70, WAIST + 1.6), (30, WAIST + 1.6)]))
    pat[m & band] = -1
    # two folds fanning from the hips to the hem over the near thigh, the front one lit: the cloth hangs as one piece across both
    # legs (without them, side on it read as shorts)
    J_ = F.rig['J']; hn = J_['hip_n']; hs = (F.X(hn[0]), hn[1])
    lines = []; folds = []
    if cfg['kind'] == 'pleated':
        # (round 2) four knife pleats spread across the skirt's width (the hanging arm hides the middle side on: round 1's three over the
        # near thigh hardly showed), each one unbroken 1 px lit edge (the highlight, held) on the light's side of its dark fold
        # (the lock polish, the critic: four evenly spaced parallel lit lines read as pinstripes) the pleats fan from the waist
        # (PLEAT_FAN: their tops drawn in toward the middle) and each fold beside its lit edge is the deep step, held
        yt = int(round(F.T(48.0, WAIST + 2.6)[1])); ys_ = np.nonzero(m.any(1))[0]; yq = int(ys_.max()) - 2
        xt_ = np.nonzero(m[yt] & ~band[yt])[0]; xq_ = np.nonzero(m[yq])[0]
        for f in ((0.14, 0.38, 0.62, 0.86) if len(xt_) and len(xq_) else ()):
            ft = 0.5 + (f - 0.5) * PLEAT_FAN
            top = (xt_.min() + ft * (xt_.max() - xt_.min()), yt); xb = xq_.min() + f * (xq_.max() - xq_.min())
            col = np.nonzero(m[:, int(round(xb))])[0]
            yb = int(col.max()) if len(col) else yq
            fold = row_line(top, (xb, yb)) & m & ~band
            pat[fold] -= 1; lines.append(shift(fold, -1, 0) & m & ~fold & ~band); folds.append(fold)
            # (no notch side on: four 2-row notches across the narrow side view read as a fringe, and a 1-row notch bared a single
            # pixel of the far leg, a speck; the lit lines carry the pleats there)
    else:
        for k_, (ux, v) in enumerate(((-2.4, 1), (1.6, -1))):
            top = F.T(48.0 + ux * 0.6, WAIST + 2.4); e_ = hems[0]
            ln = cap_mask(top, (e_[0] + (ux if not F.mir else -ux), e_[1] - 0.6), 0.5) & m & ~band
            pat[ln] += v
    if cfg['kind'] != 'mini': m = boot_hem(F, m, above=part(F, 'torso')[0].mask if cfg.get('hem_torso') else None)
    c = F.T(47.0, WAIST + 4.0)
    # (lit as one volume riding the hips, so its waist keeps its shading whatever the legs do; the hem's own edge a step darker)
    pat[m & ~ndi.binary_erosion(m, iterations=1) & (F.PYl > WAIST + F.dy + 5.0)] -= 1
    rules = []
    if cfg['kind'] == 'mini':
        lit_hem(m, pat, F.PYl > WAIST + F.dy + 5.0)
    else:   # (round 2) the lit lines held: the knee skirt's hem edge and its lit side (rim and plane), the pleats' edges
        dn1 = np.zeros_like(m); dn1[:-1] = m[1:]; dn2 = np.zeros_like(m); dn2[:-2] = m[2:]
        hemrow = m & dn1 & ~dn2 & (F.PYl > WAIST + F.dy + 5.0); fr = front_of(F, 41)
        if cfg['kind'] == 'long':   # (round 3: the light on the lit side's edge, off the middle: centred it read as the gap between two
            # trouser legs) its own hem band and creases
            ys = np.nonzero(m.any(1))[0]
            rules += long_marks(m, hemrow, fr, cone_plane(m & ~band, WAIST + F.dy + 2.4, int(ys.max()) - 4, *LONG_PLANE[1]),
                                [(tuple(F.T(x_, WAIST + 9.0)), f) for x_, f in LONG_CREASES[1]], WAIST + F.dy + 9.0, side_front=1 if F.mir else -1)
        elif cfg['kind'] == 'knee':
            ys = np.nonzero(m.any(1))[0]
            plane = cone_plane(m & ~band, WAIST + F.dy + 2.4, int(ys.max()) - 2) & ~hemrow
            rules += [(keep_shown(hemrow, fr), 'c2_botg'), (keep_shown(plane, fr), 'c2_botl')]
            if cfg['kind'] == 'knee':   # (the lock polish) two held folds from the hips down to the flare, one either side of the arm
                rg, cr = flare_folds(m & ~band & ~hemrow, [(tuple(F.T(x_, WAIST + 3.5)), f) for x_, f in KNEE_FOLDS_SIDE], WAIST + F.dy + 3.5, int(ys.max()) - 2,
                                     side_front=1 if F.mir else -1)
                rules += [(keep_shown(rg, fr), cfg.get('ridge_mat', 'c2_botl')), (keep_shown(cr, fr), 'c2_botd')]
        else:
            lit_ = np.any(lines, axis=0) & ~hemrow
            pat[hemrow] = 1; rules += [(keep_shown(lit_, fr), 'c2_botg'), (keep_shown(np.any(folds, axis=0) & ~hemrow & ~lit_, fr), 'c2_botd')]
    hem_shadow(F, m, thigh_only=cfg['kind'] != 'mini')
    p = F.add('skirt', m, 'c2_bot', n_ell(c[0] - (2.0 if not F.mir else -2.0), c[1], 10, 12, 0.8), 41, contour=2, pattern=pat)
    if rules: remat(p, rules)

SKIRT_DROP = 2.0   # px the back hem stands off the body at the hem, side on: the cloth hangs straight down from the seat
SKIRT_FLARE_FRONT = 1.0   # and the front, past the front thigh
def skirt_drape(F, m, cfg=None):
    """side on, the cloth hangs from the seat: each row reaches back as far as any row above it (so the back edge drops straight
    down from the buttock instead of following the thigh in, which read as shorts), standing off up to SKIRT_DROP px at the hem;
    the rows between the thighs fill, so the hem is one line across both legs"""
    cfg = skirt_cfg(cfg); sg = -1 if F.fac == 'E' else 1   # +1: the back is to the right on the screen (facing E the face is on the right)
    ys = np.nonzero(m.any(1))[0]
    if not len(ys): return m
    y0, y1 = int(ys[0]), int(ys[-1]); out = m.copy(); cum = None; wy = WAIST + F.dy
    for y in range(y0, y1 + 1):
        row = np.nonzero(m[y])[0]
        if not len(row): continue
        b_ = int(row.max() if sg > 0 else row.min()); f_ = int(row.min() if sg > 0 else row.max())
        cum = b_ if cum is None else (max(cum, b_) if sg > 0 else min(cum, b_))
        t = max(0.0, (y - (wy + 3.0)) / max(1.0, y1 - (wy + 3.0)))
        ext = cum + sg * int(round(cfg['drop'] * t))
        fr = f_ - sg * int(round(cfg['flare_front'] * t))
        lo, hi = sorted((fr, ext)); out[y, lo:hi + 1] = True
    # the back half of the hem a row longer: the cloth hangs over the seat (not the straight long coat's: it read as a kick at the back hem)
    row = np.nonzero(out[y1])[0]
    if len(row) > 3 and not cfg.get('straight'):
        mid = (row.min() + row.max()) / 2.0
        back = row[(row > mid) if sg > 0 else (row < mid)]
        if y1 + 1 < H: out[y1 + 1, back] = True
    # (what it adds yields to a tool the rig draws in front of the torso: the game stacks that tool's front part over the layer)
    for p in F.parts:   # (round 2: any tool there, grown 1 px: the can held at the far hip lies over the far leg, so the split
        # stacks it over the layer though the rig draws it under the skirt)
        if p.name in S.TOOL_PARTS: out &= ~(ndi.binary_dilation(p.mask, iterations=1) & ~m)
    return out

def hem_shadow(F, m, thigh_only=False):
    """the skin just under the hem a step darker, the skirt's own shadow on the thighs: it stands off the legs. thigh_only (the skirts
    drawn over tall boots, OVER_BOOTS): on the thighs alone, so the skirt's layer carries no skin on a shin, where a boot's top lies"""
    dn = np.zeros_like(m); dn[1:] = m[:-1]; dn2 = np.zeros_like(m); dn2[2:] = m[:-2]
    sh = (dn | dn2) & ~m
    thighs = None
    if thigh_only:
        thighs = np.zeros((H, W), bool)
        for p, h0, k0, a0, w in legs_of(F):
            t1, dx1, dy1 = seg_param(h0, k0); t2, dx2, dy2 = seg_param(k0, a0)
            thighs |= p.mask & (np.hypot(dx1, dy1) < np.hypot(dx2, dy2)) & (t1 < 0.999)
    for p in F.parts:
        if p.name.startswith('leg'):
            if p.pattern is None: p.pattern = np.zeros((H, W), int)
            p.pattern[sh & p.mask & (True if thighs is None else thighs)] = -1

def lit_hem(m, pat, where):
    """one lit line along the hem, the row above its bottom outline, right across: the hanging arm doesn't split it in two"""
    dn1 = np.zeros_like(m); dn1[:-1] = m[1:]; dn2 = np.zeros_like(m); dn2[:-2] = m[2:]
    row = m & dn1 & ~dn2 & where
    pat[row] = 1

def skirt_dress(F, cfg=None):
    waist_fixed(F)
    # (batch 3 round 2) a skirt drawn over tall boots (OVER_BOOTS: the knee, pleated and long skirts) covers with its cloth every pixel
    # the base's shorts drew, so its layer needs no bared skin at all (seated from behind the shorts project down onto the shin's top,
    # where a boot's top lies: that skin over the boot was why boots went over the bottoms); the rest is trimmed (skirt_trim)
    cover = None
    if skirt_cfg(cfg)['kind'] != 'mini':
        cover = np.zeros((H, W), bool)
        for p, h0, k0, a0, w in legs_of(F):
            mm = p.mat(p.mask) if callable(p.mat) else np.where(p.mask, MAT_ID[p.mat], -1)
            cover |= p.mask & (mm == MAT_ID['c2_bot'])
    for p, h0, k0, a0, w in legs_of(F):   # the legs skin to the hips
        remat(p, [(np.ones((H, W), bool), 's2_skin')]); p.pattern = None
    (skirt_side if F.side else skirt_front)(F, cfg, cover)

# (batch 3) the knee skirt: an A-line to just over the knee, its flare standing off the knees front and back and a little side on, the
# back hanging further off the seat; and the pleated skirt: a straighter fall a little shorter, four knife pleats that fan with the
# stride and notch the hem. Both are the mini's machinery with their own cut (the modesty, the drape and the yield to tools as the mini's)
THIGH_LEN = 9.4   # the thigh's true length (STANDARD 8: the legs 9.4 and 9.0 at 2x)
KNEE_FALL = 2.0   # px the cloth falls past a knee turned fully toward the camera
KNEE_SKIRT = dict(len=16.4, flare=2.2, flare_side=1.4, drop=3.0, flare_front=2.0, kind='knee', hem_out=3.0)
SHIN_LEN = 9.0    # the shin's true length (STANDARD 8)
LONG_SKIRT = dict(len=22.0, flare=1.6, flare_side=1.0, drop=2.4, flare_front=1.6, kind='long', hem_out=4.6, hem_flare=2.6, hem_min=19.0)   # (round 3: side on
# a straight A to a hem 22 px across, against the knee skirt's 18: hem_flare px more off each shin)   # (to the lower calf, over the shoes' tops: 3+ rows past the knee skirt; hem_out 2.6 came 1 px from the hoe's clods from behind)
PLEATED = dict(len=12.0, flare=1.0, flare_side=0.8, drop=1.8, flare_front=1.0, kind='pleated', hem_out=1.4, notch=2)

# ---- the scarf: a thick wrap round the neck, knotted on the wearer's left; one short tail hangs at the left collarbone, the
# other thrown over the left shoulder down the back. The tails hang from their roots by their own weight (straight down the
# screen, so a bend at the hips swings them off the chest) and trail: each tail's end stays a frame where it was, up to 2 px
# (as the hair's long ends), and on the walk and run it streams 1-2 px back
TAIL = {'front': 6.0, 'back': 9.0, 'end': 3.6}   # (round 2: shorter; 'end' the knot's second, short end beside the front tail)
TAIL_W = {'front': 4.2, 'back': 3.6, 'end': 3.4}
TAIL_FOLLOW = 2
TRAIL = {'walk': 1.0, 'run': 2.0}
RUN_LAG = 3   # px: on the run a tail's end stays where its root was a frame before (it swings a frame late)
def scarf_outfit(b):
    return {}

def scarf_roots(F):
    """the two tails' roots and the wrap's place, on the screen: dict(front=(x, y), back=(x, y))"""
    if F.side:
        # (round 2: the tails hang free from the knot at the throat's side and the nape, past the body's outline: with the tool
        # split a tool the rig draws behind the torso goes under them, as the rig sorts it)
        return dict(front=F.T(44.4, 76.8), back=F.T(54.0, 75.6), end=F.T(45.4, 77.2))
    cx, cdy, lx, dy = _front_geo(F)
    sg = 1 if F.fac == 'S' else -1   # the wearer's left: the screen's right facing S, its left facing N
    # the knot well off to the wearer's left, by the collarbone's end (in the middle, on him, the knot and its tail read as a tie)
    return dict(front=(cx + sg * 7.0, 77.4 + cdy), back=(cx + sg * 7.6, 74.6 + cdy), end=(cx + sg * 5.8, 77.6 + cdy))

def _prev_fig(F):
    """the frame before in the clip (a loop's first: its last; a one-shot's first: none), built bare for its roots"""
    c, i = F.frame; cl = pl2x.CLIPS[c]
    if i == 0 and not cl.get('loop'): return None
    j = i - 1 if i > 0 else cl['n'] - 1
    return S.build(F.body, F.fac, (c, j), 'base_' + F.body, None)

def tail_ends(F, which, root, prev_root):
    """a tail's end: straight down from its root by its length, held back toward where it was a frame before (its own
    weight lags), and on the walk and run streaming back from the facing"""
    L = TAIL[which] + F.lag[2]
    # it hangs straight down the screen by its own weight (a bend at the hips leaves it hanging off the chest, STANDARD 8.5); facing
    # S and N the knot's two ends splay a little apart
    a = 0.0 if F.side else math.radians({'front': 6.0, 'back': 0.0, 'end': -10.0}[which]) * (1 if F.fac == 'S' else -1)
    ex, ey = root[0] + L * math.sin(a), root[1] + L * math.cos(a)
    run = F.frame[0] == 'run'
    if prev_root is not None:
        k = RUN_LAG if run else TAIL_FOLLOW
        ex += float(np.clip(prev_root[0] - root[0], -k, k)); ey += float(np.clip(prev_root[1] - root[1], -k, k))
    tr = TRAIL.get(F.frame[0], 0.0)
    if F.side and tr: ex += tr if F.fac == 'W' else -tr
    return (round(ex * 2) / 2, round(ey * 2) / 2)

def scarf_tail(F, which, root, end, z):
    w = TAIL_W[which]; L = math.dist(root, end)
    m = cap_mask(root, end, w / 2.0 + 0.2, w / 2.0 - 0.2)
    if F.side:   # (past the body it yields to a tool the game stacks over the layer: the club's strike W2 met it)
        m &= ~(front_tools(F) & ~parts_mask(F, lambda n: n in ('torso', 'bust')))
    t, _, _ = seg_param(root, end)
    # its end two stripes in the trim colour, the last row a frayed edge (a step darker)
    st = m & (((t * L) > L - 4.4) & ((t * L) <= L - 3.2) | ((t * L) > L - 2.2) & ((t * L) <= L - 1.0))
    mat = mat_split([(st, 'c2_acc2')], 'c2_acc')
    pat = np.where(m & (t * L > L - 0.8), -1, 0)
    side = -1 if (F.side and F.fac == 'E') else 1
    p = F.add('scarf_' + which, m, mat, n_cap(root, end, w / 2.0 + 0.8, w / 2.0 + 0.6, 0.8), z, contour=2, pattern=pat)
    return p

def wrap_mat(m):
    """the wrap's cloth with a stripe in the trim colour along its top edge (two rows under the outline): at night it parts the
    scarf from the hair"""
    lt = lit_top(m); lt2 = m & shift(lt, 0, 1) & ~lt   # (two rows: facing N the hair's ends hide the first at the nape)
    return mat_split([(lt | lt2, 'c2_acc2')], 'c2_acc')

def scarf_dress(F):
    J = F.rig['J']; R = scarf_roots(F); P = _prev_fig(F); RP = scarf_roots(P) if P is not None else {'front': None, 'back': None, 'end': None}
    if F.side:
        near = F.fac == 'W'   # the wearer's left faces the camera facing W
        zt = 44 if near else 39
        # the wrap: a thick band round the neck from the throat to the nape, over the neck and the collar, under the jaw
        wp = [(42.2, 69.8), (47.6, 68.8), (53.0, 69.0), (56.2, 70.8), (56.8, 75.6), (54.0, 77.8), (48.2, 78.0), (43.2, 79.0), (41.2, 75.4)]
        wm = poly_mask(F.PT(wp))
        c = F.T(47.0, 72.0)
        pat = np.zeros((H, W), int); pat[cap_mask(F.T(43.6, 74.0), F.T(54.6, 73.4), 0.5) & wm] = -1   # the fold between its two turns
        F.add('scarf_wrap', wm, wrap_mat(wm), n_ell(c[0], c[1], 7, 5, 0.8), 45, contour=2, pattern=pat)
        for which in ('front', 'back') + (('end',) if near else ()):
            e = tail_ends(F, which, R[which], RP[which]); scarf_tail(F, which, R[which], e, zt + (0.2 if which == 'end' else 0))
        if near:
            F.add('scarf_knot', ell_mask(*F.T(44.6, 75.8), 2.6, 2.4), 'c2_acc', n_ell(*F.T(44.0, 75.0), 3.0, 3.0, 0.9), 45.5, contour=2)
    else:
        back = F.fac == 'N'; cx, cdy, lx, dy = _front_geo(F); b = F.body
        rx = S.DIM[b]['nw'] + 6.4   # (round 2: wider, past the neck onto the collarbones: narrower, on him the wrap read as a collar)
        ring = ell_mask(cx, 73.8 + cdy, rx, 4.6) | ell_mask(cx, 71.4 + cdy, rx - 1.6, 3.2)
        pat = np.zeros((H, W), int); pat[(np.abs(PY - (73.4 + cdy)) < 0.6) & ring & (np.abs(PX - cx) < rx - 1.5)] = -1   # the fold between its two turns
        F.add('scarf_wrap', ring, wrap_mat(ring), n_ell(cx - 2.0, 72.0 + cdy, rx + 2, 5, 0.8), 45, contour=2, pattern=pat)
        if not back:
            kx, ky = R['front']
            for which in ('end', 'front'):
                e = tail_ends(F, which, R[which], RP[which]); scarf_tail(F, which, R[which], e, 44.5 + (0.2 if which == 'front' else 0))
            F.add('scarf_knot', ell_mask(kx - 0.6, ky - 1.0, 2.8, 2.4), 'c2_acc', n_ell(kx - 1.4, ky - 2.0, 3.0, 3.0, 0.9), 45.5, contour=2)
            # the back tail goes over the left shoulder: its fold shows on the shoulder's top
            sx, sy = R['back']; F.add('scarf_over', ell_mask(sx + 3.0, sy + 0.6, 2.6, 1.8) & ~ring, 'c2_acc', n_ell(sx + 2.4, sy, 3, 2.4, 0.8), 43, contour=2)
        else:
            e = tail_ends(F, 'back', R['back'], RP['back']); scarf_tail(F, 'back', R['back'], e, 44.5)

# ---- the cowboy hat (hats are head pieces, drawn like the hair: once per body, facing and head pitch, on the bald head; see
# hat_sprite). Felt crown with a cattleman crease and front pinches, a band in the hat's second colour, a wide brim curled up at
# the sides. Side on its brim reaches 4.8 px past the brow (the axe's lead passes 8 px in front of it) and 6 px behind the skull
HAT_Z = 52
HAT_R = {'f': 32.0, 'm': 32.6}   # the brim's half-width front and back (round 2: the curled tip at 30 near-missed the rod's back-cast
# at N2 by 1 px; at 32 it crosses the rod)
CROWN_TOP = {'S': (6.4, 9.0, 6.4), 'N': (6.0, 7.2, 6.2)}   # facing S and N: the humps' x and height over the brim's top, and the crease's dent (from behind a shallower dent: the deep one near-missed the pick's head at its back wind-up)
HAT_SIDE = dict(xc=52.0, front=17.0, back=33.0)   # side on (W's design x): the brim's middle and its reach front and back (48 long: the front reach stops 2 px short of the axe's and the pick's haft at the wind-up side on)
def cowboy_parts(F):
    """the hat as parts on F's head (W's design coordinates side on, carried by the head's offset and pitch through F.hpt; facing
    S and N on the head's own middle and drop). The crown covers the skull down to a band just over the brows, as wide as the
    skull there; the brim's lowest edge stays above the brows, so the eyes and brows read under it"""
    b = F.body; out = []
    if F.side:
        P = lambda pts: [F.hpt(x, y) for x, y in pts]
        # the brim seen a little from above: its top surface a lens, lit, as long as the front view's brim is wide (a round brim),
        # its front dipping a touch over the eyes and its back flipped up a touch (only the back curls: both ends hooking up
        # read as a bowler's); the crown hides the far half of the top surface
        xc, Lf, Lb, yc0 = HAT_SIDE['xc'], HAT_SIDE['front'], HAT_SIDE['back'], 40.8
        def cl(x):
            if x < xc: return yc0 + 0.6 * ((xc - x) / Lf) ** 2
            return yc0 - 1.4 * ((x - xc) / Lb) ** 2.2
        def hb(x):
            u = (x - xc) / (Lf if x < xc else Lb); return 0.3 + 1.7 * math.sqrt(max(0.0, 1.0 - u * u))
        xs = np.linspace(xc - Lf, xc + Lb, 57)
        brim = poly_mask(P([(x, cl(x) - hb(x)) for x in xs] + [(x, cl(x) + hb(x) + 1.1) for x in xs[::-1]]))
        crown = poly_mask(P([(40.4, 41.0), (40.8, 36.0), (42.0, 32.4), (44.2, 30.4), (47.0, 29.6), (52.0, 28.6), (57.0, 28.0), (60.4, 28.6),
                             (62.6, 30.8), (63.6, 35.6), (63.8, 41.0)]))
        line = [F.hpt(x, cl(x)) for x in np.linspace(xc - Lf - 1, xc + Lb + 1, 120)]
        lx_, ly_ = np.array([q[0] for q in line]), np.array([q[1] for q in line]); o_ = np.argsort(lx_)
        cly = np.interp(PX, lx_[o_], ly_[o_])
        near = PY >= cly - 0.2                      # the brim's near half, in front of the crown's foot
        brim_v = brim & (near | ~crown)
        band = poly_mask(P([(39.4, 41.0), (39.8, 37.6), (64.2, 37.6), (64.2, 41.0)])) & crown & ~brim_v
        pinch = poly_mask(P([(41.6, 34.0), (43.6, 30.8), (45.8, 31.8), (43.6, 35.6)])) & crown   # the front pinch, a shaded dent
        crease = poly_mask(P([(45.6, 30.2), (59.8, 29.2), (59.4, 30.6), (46.0, 31.6)])) & crown  # the crease's far wall
        hc = F.hpt(51.0, 33.0)
        pat = np.zeros((H, W), int); pat[crease] = -1; pat[pinch] = -1
        pat[band] -= 2   # the band: the felt's deep step (the second colour is the brim's binding)
        out.append(('hat_crown', crown, 'c2_hat', n_ell(hc[0] - (3 if not F.mir else -3), hc[1] - 3, 13, 10, 0.8), HAT_Z, pat))
        # the top surface lit, its near edge (the brim's thickness, toward us) a step darker
        edge = brim_v & ~shift(brim_v, 0, -2)
        bp = np.where(brim_v, 1, 0); bp[edge] = -1; bp[binding(brim_v)] = 1
        out.append(('hat_brim', brim_v, bound(brim_v), n_ell(hc[0], hc[1] - 8, 24, 7, 0.6), HAT_Z + 0.5, bp))
    else:
        back = F.fac == 'N'; cx = 48.0 + F.hox; yt = 36.0 + F.hy; R_ = HAT_R[b]
        # the brim seen a little from above: its top surface an ellipse, lit, the sides curled up, the front dipping over the
        # brows (its lowest edge still above them); the crown hides the far half
        xs = np.linspace(-R_, R_, 61)
        # (round 3: the near half's top surface 4-5 rows deep across the brow, its foot where it was; round 2's read as a line)
        cl = lambda x: yt + 3.4 - 4.6 * (abs(x) / R_) ** 2.4
        hb = lambda x: 0.3 + 3.8 * math.sqrt(max(0.0, 1.0 - (x / R_) ** 2))
        brim = poly_mask([(cx + x, cl(x) - hb(x)) for x in xs] + [(cx + x, cl(x) + hb(x) + 1.0) for x in xs[::-1]])
        # a cattleman crown: tapering sides, two humps either side of the crease's dent (the dent leaves the axe's head clear
        # above it at the back wind-up)
        hx_, hy_, dy_ = CROWN_TOP['N' if back else 'S']
        crown = poly_mask([(cx - 14.6, yt + 5.0), (cx - 14.2, yt + 0.6), (cx - 12.8, yt - 4.4), (cx - 10.4, yt - 7.6), (cx - hx_, yt - hy_),
                           (cx - 3.6, yt - hy_ + 0.6), (cx - 1.2, yt - dy_), (cx + 1.2, yt - dy_), (cx + 3.6, yt - hy_ + 0.6), (cx + hx_, yt - hy_),
                           (cx + 10.4, yt - 7.6), (cx + 12.8, yt - 4.4), (cx + 14.2, yt + 0.6), (cx + 14.6, yt + 5.0)])
        cly = np.interp(PX - cx, xs, np.array([cl(x) for x in xs]))
        brim_v = brim & ((PY >= cly - 0.2) | ~crown)
        band = crown & (PY >= yt + 0.2) & (PY < yt + 2.8) & ~brim_v
        pat = np.zeros((H, W), int)
        if not back:   # the two front pinches, shaded dents either side of the crease
            for sg in (-1, 1): pat[cap_mask((cx + sg * 4.2, yt - 6.2), (cx + sg * 6.6, yt - 1.0), 0.8) & crown] = -1
        pat[cap_mask((cx - 1.0, yt - 5.8), (cx + 1.0, yt - 5.8), 0.6) & crown] = -1   # the crease's dent
        pat[band] -= 2
        out.append(('hat_crown', crown, 'c2_hat', n_ell(cx - 4.0, yt - 3.0, 15, 11, 0.8), HAT_Z, pat))
        edge = brim_v & ~shift(brim_v, 0, -2)
        bp = np.where(brim_v, 1, 0); bp[edge] = -1; bp[binding(brim_v)] = 1
        out.append(('hat_brim', brim_v, bound(brim_v), n_ell(cx - 5.0, yt + 2.0, R_ + 3, 6, 0.6), HAT_Z + 0.5, bp))
    return out

def bound(brim):
    """the brim's binding: a ribbon round its edge in the hat's second colour, the ring just inside the outline; at night
    the light line parts the brim from the hair under it (the round-2 lit edge)"""
    return mat_split([(binding(brim), 'c2_hat2')], 'c2_hat')

def binding(brim):
    """the binding's pixels; they catch the light (a step up: in the brim's shaded edge the cream's own shadow step sat on the hair)"""
    ring = brim & ~ndi.binary_erosion(brim, iterations=1)
    inner = brim & ~ring & ndi.binary_dilation(ring, iterations=1) & ~ndi.binary_erosion(brim, iterations=2)
    # only its lower run, along the brim's under edge where it meets the hair (all round, the thin brim read as a pale one)
    return inner & shift(ring, 0, -1)

def brim_line(F, parts):
    """per column, the brim's lowest row (the hair above it, outside the hat, is cut): {x: y}"""
    brim = [m for n, m, *_ in parts if n == 'hat_brim'][0]
    out = {}
    for x in np.nonzero(brim.any(0))[0]: out[int(x)] = int(np.nonzero(brim[:, x])[0].max())
    return out

# ---- (batch 2, the coordinator's ruling 2) the seam where a top meets skin
SEAM_OF = {'c2_top': 'c2_topd', 'c2_top2': 'c2_top2d', 'c2_topm': 'c2_topd', 'c2_topp': 'c2_topd', 'c2_topl': 'c2_topd', 'c2_belt': 'c2_top2d', 'c2_beltl': 'c2_top2d',
           'c2_rib': 'c2_topd', 'c2_yokel': 'c2_top2d', 'c2_rsl': 'c2_top2d', 'c2_topb': 'c2_topd', 'c2_topg': 'c2_topd', 'c2_topl1': 'c2_topd'}
QUIET_CLOTH = ('c2_top', 'c2_top2', 'c2_topm', 'c2_topp', 'c2_topl')   # (the top's cloth and its quiet marks: all of it gets the seams)
def skin_seams(F, cloth=('c2_top', 'c2_top2'), keep_out=None):
    """wherever a top's cloth meets the skin with no outline between (the same part's cloth and skin: a neckline, a sleeve's end,
    a crop's midriff; or a part the renderer draws no contour against: the hand at the cuff (its nocontour), the neck under the
    collar line (the torso's contour is 1)), the cloth's pixel beside the skin is a seam in the cloth's DEEP step, held there in any
    light (c2_topd): by moonlight a white top on pale skin has the skin's own value, and this line is what parts them. Where the
    renderer outlines one of the two (a contour-2 part over the other), it is parted already"""
    order = sorted(F.parts, key=lambda p: p.z)
    pid = np.zeros((H, W), int); mat = np.full((H, W), -1)
    for k, p in enumerate(order):
        m = p.mask
        if not m.any(): continue
        mm = p.mat(m) if callable(p.mat) else np.where(m, MAT_ID[p.mat], -1)
        sel = m & (mm >= 0); pid[sel] = k + 1; mat[sel] = mm[sel]
    cl = np.isin(mat, [MAT_ID[c] for c in cloth]); sk = mat == MAT_ID['s2_skin']
    seam = np.zeros((H, W), bool)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        qp = shift(pid, dx, dy); qs = shift(sk, dx, dy)
        for y, x in zip(*np.nonzero(cl & qs & ~seam)):
            pc, pq = order[pid[y, x] - 1], order[qp[y, x] - 1]
            if pc is not pq:
                up, lo = (pc, pq) if pc.z > pq.z else (pq, pc)
                if up.contour == 2 and lo.name not in getattr(up, 'nocontour', ()): continue   # (outlined already)
            # (never on a pixel the renderer outlines: the silhouette, or a contour-2 part's edge over a part behind it. A seam there
            # despeckled that outline pixel into the seam's step, and the arm check lost the sleeve's outline over the body)
            nb = [(y + j, x + i) for j, i in ((0, 1), (0, -1), (1, 0), (-1, 0)) if 0 <= y + j < H and 0 <= x + i < W]
            if any(pid[q] == 0 for q in nb): continue
            if pc.contour == 2 and any(pid[q] != pid[y, x] and order[pid[q] - 1].z < pc.z and order[pid[q] - 1].name not in getattr(pc, 'nocontour', ()) for q in nb): continue
            seam[y, x] = True
    if keep_out is not None: seam &= ~keep_out
    for k, p in enumerate(order):
        own = seam & (pid == k + 1)
        if own.any():
            mm = p.mat(p.mask) if callable(p.mat) else np.where(p.mask, MAT_ID[p.mat], -1)
            remat(p, [(own & (mm == MAT_ID[c]), SEAM_OF[c]) for c in cloth])
    return seam

# ---- batch 2, led by the default look (the coordinator, Dec 11): the shirt and the trousers first
# the shirt: style2x's shirt kind (the collar's two wings and the placket's line facing S), long sleeves with cuffs, untucked over
# the waist with a stitched hem; buttons as light 2 px dashes beside the placket (a 1 px button is a lone pixel); from behind the
# collar's band at the nape and a yoke seam with a lit edge over the shoulder blades; side on the collar standing at the neck and the
# placket down the chest's front
def shirt_outfit(b):
    return dict(top='c2_top', kind='shirt', hem=96.4, sleeve=1.0, bust_w=0.6)

def hem_edge(F, mat='c2_top'):
    """the top's last row over the bottom held in its deep step: the hem's edge (at night the default red shirt and blue trousers sit
    0.03 apart in value; this line parts them, as an untucked hem's shadow does)"""
    tor = part(F, 'torso')[0]; hem = F.o['hem'] + F.dy + F.lag[2]; Y = F.PYl if F.side else PY
    mm = tor.mat(tor.mask) if callable(tor.mat) else np.where(tor.mask, MAT_ID[tor.mat], -1)
    remat(tor, [(tor.mask & (Y >= hem - 1.0) & (Y < hem) & (mm == MAT_ID[mat]), SEAM_OF[mat])])

def mat_map(p):
    """a part's material id per pixel (-1 off it)"""
    return p.mat(p.mask) if callable(p.mat) else np.where(p.mask, MAT_ID[p.mat], -1)

def elbow_creases(F, mid=False):
    """the sleeve gathers at the inside of the elbow: a short crease across it with a lit ridge over it (the arm's own place, so it
    swings with the arm); none from behind, where the elbow's point shows. mid: (batch 2, the critic on the shirt) the crease never
    under the mid step (c2_topm): on the shaded sleeve it went to the deep step, a dark blot at 1x"""
    if F.fac == 'N': return
    for p in F.parts:
        if not (p.name.startswith('arm') and hasattr(p, 'bones')) or p.name.startswith('armside'): continue
        S0, E0, W0, hc = p.bones; L = max(1e-6, math.dist(E0, W0)); u = ((W0[0] - E0[0]) / L, (W0[1] - E0[1]) / L); n = (-u[1], u[0])
        c0 = (E0[0] + u[0] * 1.2, E0[1] + u[1] * 1.2)
        cr = cap_mask((c0[0] - n[0] * 1.4, c0[1] - n[1] * 1.4), (c0[0] + n[0] * 1.4 + u[0] * 0.8, c0[1] + n[1] * 1.4 + u[1] * 0.8), 0.5) & p.mask
        rg = shift(cr, 0, -1) & p.mask & ~cr
        addpat(p, np.where(cr, -1, 0) + np.where(rg, 1, 0))
        if mid: remat(p, [(cr & ndi.binary_erosion(p.mask, structure=np.ones((3, 3), bool), iterations=2) & (mat_map(p) == MAT_ID['c2_top']), 'c2_topm')])   # (not on
            # the sleeve's edge: an outline pixel in its own material there had no neighbour of its kind and melted into the crease)

def quiet_zone(F, grow=2):
    """where a quiet mark may change the torso's or the bust's material: the pixels where one of them is on top, `grow` px inside
    (8-neighbours) from anything else and from the silhouette. The renderer's despeckle reads its neighbours' material: a mark beside an
    arm's outline (or on the figure's edge) in its own material left that outline pixel with no neighbour of its kind, and it melted
    into the sleeve (the arm check: the shirt's band down the placket, female axe S1, 12/14)"""
    nm = pl2x.top_names(F); own = (nm == 'torso') | (nm == 'bust')
    return ndi.binary_erosion(own, structure=np.ones((3, 3), bool), iterations=grow)

def quiet_bust(F):
    """(batch 2, the critic on the shirt: "take the bust marks up to the mid step") her bust's form, and its cast shadow on the ribs
    (STANDARD 5: one step), never under the mid step: the bust's cloth in c2_topm, and the cast drawn as a step down on c2_topm pixels
    of the torso instead of by the renderer (its casts run after a material's floor, so on the shaded side they reached the deep step).
    Within 2 px of an arm, a hand, a tool or the silhouette the bust and the cast stay as the renderer draws them (quiet_zone)"""
    busts = part(F, 'bust')
    if not busts: return
    nm = pl2x.top_names(F); vis = nm == 'bust'; zone = quiet_zone(F)
    tor = part(F, 'torso')[0]
    cast = shift(vis, 0, 1) & ~vis & tor.mask & (nm == 'torso')
    for p in busts: remat(p, [((mat_map(p) == MAT_ID['c2_top']) & zone, 'c2_topm')])
    F.casts = [c for c in F.casts if tuple(c[0]) != ('bust',)]
    band = cast & (mat_map(tor) == MAT_ID['c2_top'])
    remat(tor, [(band & zone, 'c2_topm')]); addpat(tor, np.where(band, -1, 0))   # (the cast as the renderer threw it: one step; where the
    # zone leaves the torso's own material, a plain step down, as before)

def placket_band(F, px, y0, y1, xs=(-1, 0, 1, 2)):
    """(batch 2, the critic on the shirt: "clear fold pixels away from the placket so the three buttons read as dots at 1x") a plain
    band down the placket, its columns px+xs from row y0 to y1, never under the base step (c2_topp) and with no fold or crease in it
    (only inside quiet_zone: where an arm crosses the chest it is left as drawn)"""
    band = np.zeros((H, W), bool)
    for dx in xs:
        if 0 <= px + dx < W: band[max(0, int(y0)):int(y1), px + dx] = True
    band &= quiet_zone(F)
    for p in part(F, 'torso') + part(F, 'bust'):
        sel = band & p.mask & np.isin(mat_map(p), [MAT_ID['c2_top'], MAT_ID['c2_topm']])
        if not sel.any(): continue
        remat(p, [(sel, 'c2_topp')])
        if p.pattern is not None: p.pattern = np.where(sel, 0, p.pattern)
    return band

def shirt_dress(F):
    """(batch 2, round 1 for the critic) the default look's shirt: cloth with form (STANDARD 10b: a lit plane, a mid, a shade, folds).
    Facing S: collar points lying on the chest, lit on top; the placket's line with three buttons; on him a chest pocket on his left;
    the pulls from the armpits running on down as drape folds to the hem, the left one lit; creases at the elbows; ribbed cuffs. From
    behind: the collar's band, the yoke's seam lit over its shadow, two folds from the shoulder blades to the hem. Side on: the collar
    standing, the placket and its buttons, a fold down the back. The hem's edge held deep over the trousers, and a seam wherever the
    cloth meets skin (skin_seams: the coordinator's ruling 2)"""
    # (batch 2 polish, the critic's round 1: SHIRT 6.5, "quiet the shirt front", METHOD step 4, STANDARD 10b and 11.1) the two armpit
    # drape folds and the hem line stay; the elbow creases and her bust's form never under the mid step; the placket a plain band, so
    # the three buttons read as dots at 1x; his pocket a lit top edge over a flap line, in the shirt's own red; the tee kind's short
    # creases at the hem gone; side on the hem's deep line and a lit roll over it run right across (at night side on the shirt and the
    # jeans closed into one dark column)
    cuffs(F); hem_band(F, F.side, 2.0); elbow_creases(F, mid=True)
    tor = part(F, 'torso')[0]; cx, cdy, lx, dy = _front_geo(F) if not F.side else (0, 0, 0, F.dy)
    hem = F.o['hem'] + F.dy + F.lag[2]
    yld = ndi.binary_dilation(tool_mask(F), structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool))   # (the collar yields to a tool
    # there, grown 1 px: facing N at the axe's ready pose its band changed the axe head's own edge, 4 px from the shared sheets)
    if F.fac == 'S':
        inside = tor.mask & (PY < hem)
        for x0 in (-6.4, 5.0):   # (style2x's tee_folds gives the shirt kind two short creases at the hem: undone, the front stays quiet)
            addpat(tor, np.where(cap_mask((cx + x0, hem - 3.6), (cx + x0 + 0.5, hem - 1.0), 0.5) & inside, 1, 0))
        for sg in (-1, 1):   # the collar points, lying on the chest either side of the V, their top surface lit
            m = poly_mask([(cx + sg * 0.6, 79.6 + cdy), (cx + sg * 3.6, 74.2 + cdy), (cx + sg * 5.0, 73.2 + cdy), (cx + sg * 7.4, 74.6 + cdy),
                           (cx + sg * 6.4, 79.6 + cdy), (cx + sg * 2.0, 80.6 + cdy)]) & ~yld
            pat = np.where(lit_top(m), 1, 0) + np.where(m & ~shift(m, 0, -1) & ~lit_top(m), -1, 0)   # (its lower edge turns under)
            F.add('shirt_collar', m, 'c2_top', n_ell(cx + sg * 4.0 - 1.0, 75.6 + cdy, 5.0, 5.0, 0.5), 42.5, contour=2, pattern=pat)
        quiet_bust(F)
        px = int(round(cx)); x = px + 1
        placket_band(F, px, 80 + cdy, hem - 2.0)
        for y0 in (82, 86, 90):   # three buttons beside the placket's line (2 px, so no lone pixel), the top step: a button is not cloth
            # (in the light step they vanished into the lit chest)
            for only in ('torso', 'bust'): F.stamps.append(('tok', x, int(round(y0 + cdy)), [['5'], ['5']], False, only))
        fd = np.zeros((H, W), int)
        for sg in (-1, 1):   # the pulls from the armpits run on down to the hem: the shirt hangs from the chest
            fd[cap_mask((cx + sg * 6.6, 86.0 + cdy), (cx + sg * 7.4, hem - 2.4), 0.5)] = -1
        fd[cap_mask((cx - 5.4, 86.8 + cdy), (cx - 6.2, hem - 2.6), 0.5) & (fd == 0)] = 1   # its lit ridge on the left
        addpat(tor, np.where(tor.mask & (PY < hem - 2.0), fd, 0))
        if F.body == 'm':   # a chest pocket on his left, in the shirt's own red: its top edge lit, the flap's line a mid step under it
            # (round 1's dark opening and stitching read as a black mark at 1x); the armpit's pull passes under it
            p0 = px + 4; p1 = p0 + 4; y0 = int(round(82.0 + cdy))   # (a row under the collar points' outline, inside quiet_zone)
            box = np.zeros((H, W), bool); box[y0 - 1:y0 + 5, p0 - 1:p1 + 2] = True
            tor.pattern = np.where(box & tor.mask, 0, tor.pattern)
            top_ = np.zeros((H, W), bool); top_[y0, p0:p1 + 1] = True
            flap = np.zeros((H, W), bool); flap[y0 + 2, p0:p1 + 1] = True
            body = np.zeros((H, W), bool); body[y0 + 1:y0 + 5, p0:p1 + 1] = True; body &= ~flap   # (the pocket stands proud: never under
            # the base step, so on the chest's shaded side it shows as a patch of cloth with its flap)
            zone = quiet_zone(F)   # (where an arm crosses the chest, it is left as drawn)
            remat(tor, [(top_ & tor.mask & zone, 'c2_topl'), (flap & tor.mask & zone, 'c2_topf'), (body & tor.mask & zone, 'c2_topp')])
    elif F.fac == 'N':
        nw = S.DIM[F.body]['nw']
        band = ell_mask(cx, 74.6 + cdy, nw + 2.6, 2.2) & (PY >= 73.0 + cdy) & ~yld
        pat = np.where(lit_top(band), 1, 0)
        F.add('shirt_collar', band, 'c2_top', n_ell(cx - 2.0, 73.6 + cdy, nw + 4, 3.0, 0.7), 42, contour=2, pattern=pat)
        y = 79.6 + cdy; yk = np.zeros((H, W), int)
        yk[(np.abs(PY - y) < 0.5) & tor.mask & (np.abs(PX - cx) < 11.0)] = -1
        yk[(np.abs(PY - (y - 1.0)) < 0.5) & tor.mask & (np.abs(PX - cx) < 11.0)] = 1
        # (round 1: the box pleat's 3 px under the yoke read as a tag) two folds from the shoulder blades down to the hem, the left lit
        for sg in (-1, 1): yk[cap_mask((cx + sg * 6.2, 82.0 + cdy), (cx + sg * 4.2, hem - 2.6), 0.5) & tor.mask & (yk == 0)] = -1
        yk[cap_mask((cx - 7.8, 83.2 + cdy), (cx - 5.8, hem - 2.8), 0.5) & tor.mask & (yk == 0)] = 1
        addpat(tor, yk)
    else:
        col = poly_mask(F.PT([(43.4, 73.6), (47.6, 72.4), (52.6, 72.2), (54.6, 73.2), (54.6, 75.4), (49.6, 75.8), (46.0, 77.2), (43.2, 76.4)])) & ~yld
        F.add('shirt_collar', col, 'c2_top', n_ell(*F.T(47.0, 73.0), 6, 3, 0.7), 44, contour=2, pattern=np.where(lit_top(col), 1, 0))
        pk = np.zeros((H, W), int)
        pk[cap_mask(F.T(43.4, 77.6), F.T(44.6, F.o['hem'] - 1.0), 0.5) & tor.mask] = -1
        for y0 in (81.0, 85.0, 89.0):
            pk[cap_mask(F.T(44.4, y0), F.T(44.5, y0 + 1.0), 0.5) & tor.mask & (pk == 0)] = 2
        pk[cap_mask(F.T(53.2, 81.0), F.T(52.0, F.o['hem'] - 2.4), 0.5) & tor.mask & (pk == 0)] = -1   # a fold down the back
        # (polish) style2x's two short creases at the hem side on, undone; and the hem's roll: one lit row right across over the deep
        # line (at night side on the red and the blue sit 0.03 apart, the back of both in shadow: the lit row over the deep one parts them)
        inside = tor.mask & (F.PYl < hem)
        for p0, p1 in (((46.0, F.o['hem'] - 4.0), (46.4, F.o['hem'] - 1.0)), ((51.4, F.o['hem'] - 3.6), (51.6, F.o['hem'] - 1.0))):
            pk[cap_mask(F.T(*p0), F.T(*p1), 0.5) & inside] += 1
        addpat(tor, pk)
        roll = tor.mask & (F.PYl >= hem - 2.0) & (F.PYl < hem - 1.0) & (mat_map(tor) == MAT_ID['c2_top'])
        remat(tor, [(roll, 'c2_topl')])
    hem_edge(F); skin_seams(F, cloth=QUIET_CLOTH)

# the trousers: style2x's long bottom (the fly and the front pockets under the waistband, the folds at the knees), a waistband with
# belt loops, a pressed crease down each leg's front, and a hem band a little wider than the shin that sits over the shoe's top (the
# bottom layer is drawn over the shoes, so the trousers fall over them, never into them)
def trousers_outfit(b):
    return dict(top='undl', kind='tee', hem=WAIST, sleeve=0.36, bottom='c2_bot', bot='long')

def trousers_dress(F, crease=True):
    waist_fixed(F)
    tor = part(F, 'torso')[0]; Y = F.PYl if F.side else PY; dy = F.dy
    addpat(tor, np.where(tor.mask & (Y >= WAIST + dy) & (Y < WAIST + dy + 1.6), -1, 0))   # the waistband
    if not F.side:
        cx, cdy, lx, dy_ = _front_geo(F); lp = np.zeros((H, W), int)
        for sg in ((-1, 1) if F.fac == 'S' else (-1, 0, 1)):
            lp[cap_mask((lx + sg * 5.6, WAIST + dy + 0.4), (lx + sg * 5.6, WAIST + dy + 1.4), 0.5) & tor.mask] = 1   # belt loops
        addpat(tor, lp)
    d = S.DIM[F.body]
    for leg, h0, k0, a0, w in legs_of(F):
        s_, L1 = leg_s(h0, k0, a0); L2 = math.dist(k0, a0)
        if leg.pattern is None: leg.pattern = np.zeros((H, W), int)
        if not F.side and F.fac == 'S':   # the pressed crease: a lit line down the middle of each leg's front, a step up
            cr = (cap_mask((h0[0], h0[1] + 3.0), k0, 0.5) | cap_mask(k0, (a0[0], a0[1] - 1.5), 0.5)) & leg.mask
            if crease: leg.pattern = leg.pattern + np.where(cr, 1, 0)
            # (batch 2, cloth has form) the pull from the crotch out across the top of each thigh
            sg = 1 if h0[0] > (F.rig['J']['pelvis'][0]) else -1; py_ = F.rig['J']['pelvis'][1]
            pl = cap_mask((F.rig['J']['pelvis'][0] + sg * 0.8, py_ + 3.4), (F.rig['J']['pelvis'][0] + sg * 3.6, py_ + 5.6), 0.5) & leg.mask
            leg.pattern = leg.pattern + np.where(pl & (leg.pattern == 0), -1, 0)
        # the hem: a band round the ankle, over the shoe's top, its last row a step darker
        along, across, L = shin_axis(k0, a0)
        r_ = (d['shin'] - 0.6 + 0.6) if F.side else (d['shin'] - 0.6 + 0.8)
        # (batch 2) the break: the cloth bunches over the shoe, a fold across the shin over the hem band, lit above it
        brk = (along >= L - 4.4) & (along < L - 3.4) & (np.abs(across) <= r_) & leg.mask
        leg.pattern = leg.pattern + np.where(brk, -1, 0) + np.where(shift(brk, 0, -1) & leg.mask & ~brk, 1, 0)
        hm = (along >= L - 2.2) & (along <= L + 0.9) & (np.abs(across) <= r_)
        sp = shoe_of(F, w)
        if not hm.any(): continue
        pat = np.where(hm & ~shift(hm, 0, -1), -1, 0)
        F.add('trouser_hem', hm, 'c2_bot', n_cap(k0, a0, r_ + 0.4, r_ + 0.4, 0.8), sp.z + 0.3, contour=2,
              shift=getattr(leg, 'shift', 0), pattern=pat).nocontour = (leg.name,)

# (batch 3) the work trousers: the trousers' make (the waistband, the fly, the front pockets, the break and the hem band) in a fuller,
# straight cut (each leg 1 px wider each side: the outline change), knee patches in the second colour as their own part (filled, lit
# along the top: the lock polish) facing S and side on, a cargo pocket's flap on each outer thigh (a lit edge over a dark line), and
# from behind two back pockets; no pressed crease (a work cut)
PATCH_FILL, PATCH_EDGE = 'c2_patch', 'c2_patchl'   # (the lock polish: the knee patch's fill and its lit top edge, each held at one step)
def worktrousers_dress(F):
    trousers_dress(F, crease=False)
    yl = tool_clear(F); hands = parts_mask(F, lambda n: n.startswith(('hand', 'arm')))
    for leg, h0, k0, a0, w in legs_of(F):
        along, across, L = shin_axis(h0, a0)
        new = ndi.binary_dilation(leg.mask, structure=np.array([[1, 1, 1]], bool)) & ~leg.mask & ~yl & ~hands & (PY > WAIST + F.dy + 2.0) & (along < L - 2.4)
        grow_part(leg, new)
    for leg, h0, k0, a0, w in legs_of(F):
        inner = ndi.binary_erosion(leg.mask, structure=np.ones((3, 3), bool))
        if F.fac == 'N':   # from behind: a back pocket on each seat, its flap a dark line with a lit edge over it
            continue
        if F.side and w != 'n': continue   # (side on only the near leg's knee and pocket show)
        fx = (-1.0 if not F.mir else 1.0) if F.side else 0.0   # (side on the knee's front: toward the facing)
        rx, ry = (3.0 if not F.side else 2.4), 2.8   # (lock polish: a rounded square, as a sewn patch is cut, not round round 1's oval)
        pm = ((np.abs(PX - (k0[0] + fx)) / rx) ** 4 + (np.abs(PY - (k0[1] - 0.4)) / ry) ** 4 <= 1.0) & inner & ~yl
        # (a part in front, a hand swung across or the run's tucked shoe, leaves only a sliver of the patch: a piece under 4 px as it shows
        # is dropped, never a lone pixel)
        front = np.zeros((H, W), bool)
        for q in F.parts:
            if q.z > leg.z + 0.2: front |= q.mask
        lab, n_ = ndi.label(pm & ~front, structure=np.ones((3, 3), bool))
        for k_ in range(1, n_ + 1):
            if (lab == k_).sum() < 4: pm &= ~(lab == k_)
        if pm.sum() >= 6 and (pm & ~front).sum() >= 4:
            # (the lock polish, the critic: at 3x round 1's outlined patches were dark rings, so at 1x they read as holes or dirt, "a ring
            # reads as a 0", STANDARD 4) a FILLED patch: the second colour held at its base step, no outline of its own, its top edge lit
            # (the patch's thickness catching the light), each held at one step; under it, down and right, the leg a step darker (its
            # small shadow: the light is from the top left), so it sits ON the leg
            pp = F.add('trouser_patch', pm, PATCH_FILL, leg.normal, leg.z + 0.2, contour=0, shift=getattr(leg, 'shift', 0))
            remat(pp, [(pm & ~shift(pm, 0, 1), PATCH_EDGE)])
            if leg.pattern is None: leg.pattern = np.zeros((H, W), int)
            leg.pattern = leg.pattern + np.where(shift(pm, 1, 1) & ~pm & leg.mask, -1, 0)
        # the cargo pocket's flap on the thigh's outer side, under the hip: a dark line with its lit edge over it
        sg = (1 if h0[0] > F.rig['J']['pelvis'][0] else -1) if not F.side else (1 if not F.mir else -1)
        y0 = h0[1] + 4.2; x_out = h0[0] + sg * (S.DIM[F.body]['thigh'] - 1.4) if not F.side else h0[0] + sg * 1.4
        flap = cap_mask((x_out - sg * 3.2, y0), (x_out, y0), 0.5) & inner
        if leg.pattern is None: leg.pattern = np.zeros((H, W), int)
        leg.pattern = leg.pattern + np.where(flap, -1, 0) + np.where(shift(flap, 0, -1) & inner & ~flap, 1, 0)
    if F.fac == 'N':
        tor = part(F, 'torso')[0]; cx, cdy, lx, dy = _front_geo(F); bp = np.zeros((H, W), int)
        for sg in (-1, 1):
            fl = cap_mask((lx + sg * 2.4, WAIST + dy + 3.6), (lx + sg * 7.2, WAIST + dy + 3.6), 0.5) & tor.mask
            bp[fl] = -1; bp[shift(fl, 0, -1) & tor.mask & ~fl] = 1
        addpat(tor, bp)

# ---- batch 2: the ten everyday tops (CLOTHES2.md, the plan). The shirt's lesson from the start (the critic, round 1: "quiet the front",
# METHOD step 4): quiet interiors, marks only where they name the garment (a polo's placket and collar, a western's yoke and snaps, a
# raglan's sleeve seam, a sweater's rib, a turtleneck's roll, a tank's straps, a blouse's collar and gathers, a uniform's collar, belt and
# buttons); otherwise the armpit pulls and the hem line. Her bust's form never under the mid step (quiet_bust); side on the hem's roll
# over its deep line (the shirt's night fix); a seam wherever the cloth meets skin (ruling 2)
def quiet_front_folds(F):
    """facing S: style2x's tee_folds (the tee kind's line on the chest's shaded side and its three creases at the hem, the shirt kind's
    two creases; the tee's ridge two steps up) swapped for the two armpit pulls alone, each ridge one step up (its back view's set)"""
    if F.side or F.fac != 'S' or F.o['kind'] == 'crop': return
    tor = part(F, 'torso')[0]; cx, cdy, lx, dy = _front_geo(F); hem = F.o['hem'] + F.dy + F.lag[2]
    old = S.tee_folds(cx, cdy, tor.mask, hem, F.o['kind'], F.body); new = S.tee_folds(cx, cdy, tor.mask, hem, 'back', F.body)
    addpat(tor, new - old)

def side_hem(F, roll=True):
    """side on: style2x's two short creases at the hem undone, and the hem's roll, one lit row right across over the deep line (the
    shirt's night fix: side on the top's and the trousers' backs sit in one shadow). roll False: no lit roll (the sweater's rib is there)"""
    if not F.side: return
    tor = part(F, 'torso')[0]; hem = F.o['hem'] + F.dy + F.lag[2]; inside = tor.mask & (F.PYl < hem); u = np.zeros((H, W), int)
    if F.o['kind'] != 'crop':
        for p0, p1 in (((46.0, F.o['hem'] - 4.0), (46.4, F.o['hem'] - 1.0)), ((51.4, F.o['hem'] - 3.6), (51.6, F.o['hem'] - 1.0))):
            u[cap_mask(F.T(*p0), F.T(*p1), 0.5) & inside] += 1
    addpat(tor, u)
    # one fold down the back from the shoulder blade (the shirt's): with the creases gone, a pale dye side on (her idle W, the arm
    # hanging over the front) showed no fold shadow at night (ruling 2)
    fd = cap_mask(F.T(53.2, 81.0), F.T(52.0, F.o['hem'] - 2.4), 0.5) & tor.mask & (F.PYl < hem - 2.0)
    # and one down the chest's front from under the bust (her) or the pecs (him), where the hanging arm leaves the torso in view: the
    # back's fold lies in the arm's cast shadow side on, and a pale dye showed no fold there
    p0, p1 = ((40.4, 84.6), (46.8, 84.6)) if F.body == 'f' else ((42.8, 84.0), (43.2, 90.0))   # (hers level across the bust's shaded
    # side, one row: on its lit underside a white's light and base steps sit at one value by moonlight, and a diagonal 1 px line breaks
    # into 1 px clusters the renderer's cluster rule melts, as it melts any run under 5 px: it runs on under the arm)
    addpat(tor, np.where(fd & (tor.pattern == 0), -1, 0))
    ch = cap_mask(F.T(*p0), F.T(*p1), 0.5) & tor.mask & (F.PYl < hem - 2.0) & ndi.binary_erosion(tor.mask, structure=np.ones((3, 3), bool))
    tor.pattern = np.where(ch, -1, tor.pattern)   # (set, not added: the front pull's lit ridge crossing it split it under 5 px)
    if roll: remat(tor, [(tor.mask & (F.PYl >= hem - 2.0) & (F.PYl < hem - 1.0) & (mat_map(tor) == MAT_ID['c2_top']), 'c2_topl')])

def quiet_top(F, rib=None):
    """the common quiet: the folds, the hem (a band, its last row deep over the bottoms; side on the roll), her bust. rib: rows of a
    knit rib at the hem instead of the plain band (the sweater)"""
    quiet_front_folds(F)
    if rib: rib_band(F, rib)
    else: hem_band(F, F.side, 2.0)
    side_hem(F)

def rib_band(F, rows):
    """a knit rib along the hem: every other column a step down, locked to the torso's middle (it sways with the body, never swims),
    under a lit row where the rib starts (the band stands a little proud)"""
    tor = part(F, 'torso')[0]; hem = F.o['hem'] + F.dy + F.lag[2]; Y = F.PYl if F.side else PY
    ox = int(round(F.rig['J']['neck'][0])) if not F.side else int(round(F.T(49.0, 90.0)[0]))
    band = tor.mask & (Y >= hem - rows) & (Y < hem)
    addpat(tor, np.where(band, -1, 0) + np.where(band & ((PX.astype(int) - ox) % 2 == 0), -1, 0))   # (the band a step down, its ribs
    # two: in a light first pick one step was the same value as the body and the sweater read as the long tee at 1x)
    top = tor.mask & (Y >= hem - rows - 1.0) & (Y < hem - rows)
    addpat(tor, np.where(top, 1, 0))

def rib_cuffs(F, ln=3.4):
    """the sleeves' rib at the wrists: a band ln px long, every other row across the arm a step down (the cuff's ribs run along it)"""
    for p in F.parts:
        if not (p.name.startswith('arm') and hasattr(p, 'bones')) or p.name.startswith('armside'): continue
        S0, E0, W0, hc = p.bones; L = max(1e-6, math.dist(E0, W0)); t2, _, _ = seg_param(E0, W0)
        near = p.mask & (t2 * L > L - ln) & (np.hypot(*seg_param(E0, W0)[1:]) < 4.0)
        u = ((W0[0] - E0[0]) / L, (W0[1] - E0[1]) / L); n = (-u[1], u[0])
        k = np.floor((PX - E0[0]) * n[0] + (PY - E0[1]) * n[1]).astype(int)
        addpat(p, np.where(near, np.where(k % 2 == 0, -2, -1), 0))

def collar_points(F, cx, cdy, s=1.0, z=42.5, mat='c2_top', yld=None, rnd=False):
    """two collar points lying on the chest either side of the neck, their top surface lit and their lower edge turned under (the
    shirt's, scaled by s; rnd: rounded ends, a blouse's)"""
    for sg in (-1, 1):
        if not rnd:
            pts = [(0.6, 79.6), (3.6, 74.2), (5.0, 73.2), (7.4, 74.6), (6.4, 79.6), (2.0, 80.6)]
            m = poly_mask([(cx + sg * (0.6 + (x - 0.6) * s), 73.2 + cdy + (y - 73.2) * s) for x, y in pts])
        else:   # a rounded flat collar lying round the neckline from the shoulder seam to the front, its two ends rounding off at the
            # middle (a small notch between them); a compact pair of flaps at the throat read as a bow tie
            neck = poly_mask([(cx - 4.6, 74.4 + cdy), (cx + 4.6, 74.4 + cdy), (cx + 2.6, 77.4 + cdy), (cx - 2.6, 77.4 + cdy)])
            m = ell_mask(cx, 73.6 + cdy, 9.8, 7.4) & ~neck & (PY >= 74.4 + cdy) & (sg * (PX - cx) >= 0.5)
            m &= ~ell_mask(cx + sg * 0.4, 81.6 + cdy, 2.2, 2.0)   # the end's rounding at the front
        if yld is not None: m &= ~yld
        pat = np.where(lit_top(m), 1, 0) + np.where(m & ~shift(m, 0, -1) & ~lit_top(m), -1, 0)
        nrm = n_ell(cx + sg * 4.0 - 1.0, 75.6 + cdy, 5.0, 5.0, 0.5) if not rnd else n_ell(cx + sg * 4.0 - 2.0, 76.0 + cdy, 10.0, 8.0, 0.35)   # (flat: it lies on the chest)
        F.add('shirt_collar', m, mat, nrm, z, contour=2, pattern=pat)

def nape_band(F, cx, cdy, mat='c2_top', yld=None, h=2.2, z=42):
    """facing N: a collar's band at the nape, lit along its top"""
    nw = S.DIM[F.body]['nw']
    band = ell_mask(cx, 74.6 + cdy, nw + 2.6, h) & (PY >= 73.0 + cdy)
    if yld is not None: band &= ~yld
    F.add('shirt_collar', band, mat, n_ell(cx - 2.0, 73.6 + cdy, nw + 4, 3.0, 0.7), z, contour=2, pattern=np.where(lit_top(band), 1, 0))

def side_collar(F, mat='c2_top', yld=None, low=False):
    """side on: a collar standing at the neck (the shirt's); low: a lower band (a polo's, a blouse's)"""
    pts = [(43.4, 73.6), (47.6, 72.4), (52.6, 72.2), (54.6, 73.2), (54.6, 75.4), (49.6, 75.8), (46.0, 77.2), (43.2, 76.4)]
    if low: pts = [(x, y + 0.8 if y < 75 else y) for x, y in pts]
    col = poly_mask(F.PT(pts))
    if yld is not None: col &= ~yld
    F.add('shirt_collar', col, mat, n_ell(*F.T(47.0, 73.0), 6, 3, 0.7), 44, contour=2, pattern=np.where(lit_top(col), 1, 0))

def tool_yield(F, below=None):
    """the tools grown 1 px, where a collar yields to them. below (batch 4 round 1's fixes): only the tool parts deeper than that, the ones
    the rig can draw under a collar while the split stacks them over the layer (a tool behind, from behind); a tool nearer than every
    collar (the rod's haft at 53 facing S) covers the collar in the rig and in the game alike, and yielding to it cut a lapel's tip
    differently frame to frame (drift)"""
    m = tool_mask(F) if below is None else parts_mask(F, lambda n: False)
    if below is not None:
        for p in F.parts:
            if p.name in S.TOOL_PARTS and p.z < below: m |= p.mask
    return ndi.binary_dilation(m, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool))
YIELD_Z = 46   # (batch 4) every collar part lies at 42-45

def stud(F, x, y, mat='c2_met', h=2):
    """a button or a snap: h px tall, 1 wide, its own material held (metal: the metal slot's light step) on the torso or the bust,
    inside quiet_zone (beside an arm's outline it would melt the outline)"""
    m = np.zeros((H, W), bool)
    if 0 <= x < W: m[int(y):int(y) + h, int(x)] = True
    stud_mask(F, m, mat, h)

def stud_mask(F, m, mat='c2_met', n=2):
    """a stud's pixels: all of them inside quiet_zone or none (an arm over half a button left a lone pixel: the speckle check)"""
    if not m.any() or (m & ~quiet_zone(F, 1)).any() or m.sum() < n: return
    for p in part(F, 'torso') + part(F, 'bust'): remat(p, [(m & p.mask, mat)])

def col_stamp(F, x, y0, rows, ch):
    """a 1 px column of stamp pixels (a placket's line, a button) on the torso or the bust, only where 2+ of them in a run show
    (an arm crossing it left a lone pixel)"""
    nm = pl2x.top_names(F); ys = [y for y in range(int(y0), int(y0) + rows) if 0 <= y < H and nm[y, x] in ('torso', 'bust')]
    runs, cur = [], []
    for y in ys:
        if cur and y != cur[-1] + 1: runs.append(cur); cur = []
        cur.append(y)
    if cur: runs.append(cur)
    for r in runs:
        if len(r) < 2: continue
        for y in r: F.stamps.append(('tok', x, y, [[ch]], False, nm[y, x]))

def sleeves_to(F, mat):
    """the sleeves' cloth in another material (the raglan's sleeves in top2)"""
    for p in F.parts:
        if p.name.startswith('arm'): remat(p, [(mat_map(p) == MAT_ID['c2_top'], mat)])

def cuff_band(F, mat, ln=2.4, reach=4.0):
    """the sleeve's last ln px in another material (a blouse's or a uniform's cuff); reach: how far from the arm's line (a wide sleeve's)"""
    for p in F.parts:
        if not (p.name.startswith('arm') and hasattr(p, 'bones')) or p.name.startswith('armside'): continue
        S0, E0, W0, hc = p.bones; L = max(1e-6, math.dist(E0, W0)); t2, _, _ = seg_param(E0, W0)
        near = p.mask & (t2 * L > L - ln) & (np.hypot(*seg_param(E0, W0)[1:]) < reach) & ndi.binary_erosion(p.mask, structure=np.ones((3, 3), bool))
        remat(p, [(near & (mat_map(p) == MAT_ID['c2_top']), mat)])   # (off the sleeve's edge: a cuff's outline pixel of its own material
        # alone among the sleeve's melted into the cuff, the arm check)

# the tee: short sleeves, the crew neck's rib, the armpit pulls, the hem
def tee_outfit(b): return dict(top='c2_top', kind='tee', hem=96.4, sleeve=0.36, bust_w=0.6)
def tee_dress(F):
    quiet_top(F)
    if F.fac == 'S': quiet_bust(F)
    hem_edge(F); skin_seams(F, cloth=QUIET_CLOTH)

# the long tee: the tee with long sleeves, narrow cuffs, the elbows' creases at the mid step, a little longer
def longtee_outfit(b): return dict(top='c2_top', kind='tee', hem=97.2, sleeve=1.0, bust_w=0.6)
def longtee_dress(F):
    quiet_top(F); cuffs(F); elbow_creases(F, mid=True)
    if F.fac == 'S': quiet_bust(F)
    hem_edge(F); skin_seams(F, cloth=QUIET_CLOTH)

# ---- (batch 2 round 3, the critic: "all ten share one outline and differ mainly by colour; Stardew changes the outline per garment")
# the outline changes where the garment does: bagginess, cuffs, collars, the hem's shape. Helpers for the sweater, the raglan, the western
def local_xy(F):
    """each pixel's place on the cloth before the bend at the hips: front and back the screen's; side on W's design coordinates
    (unmirrored), as style2x's PYl"""
    if not F.side: return PX, PY
    xw = (W - PX) if F.mir else PX
    if not F.hinge: return xw, PY
    a = math.radians(F.hinge); px, py = 49.6 + F.hb, S.HIP_Y + F.dy
    return px + (xw - px) * math.cos(a) - (PY - py) * math.sin(a), F.PYl

def tool_clear(F):
    """the tools grown 2 px (8-neighbours): what an outline change adds past the base's arm or body keeps 1 px clear of a tool side on
    (tool-meets-cloth) and never changes a pixel the shared tool sheets' outline sits on (tool-depth)"""
    m = tool_mask(F)
    return ndi.binary_dilation(m, structure=np.ones((3, 3), bool), iterations=2) if m.any() else m

def grow_part(p, new):
    """a part grown by the pixels `new`: each takes the normal of the part's nearest old pixel (the edge's turn), no pattern step"""
    if not new.any(): return
    _, (iy, ix) = ndi.distance_transform_edt(~p.mask, return_indices=True)
    n = np.array(p.normal, dtype=float)
    if n.ndim == 3 and n.shape[0] == 3: p.normal = np.where(new[None], n[:, iy, ix], n)
    p.mask = p.mask | new
    if p.pattern is not None: p.pattern = np.where(new, 0, p.pattern)

def fuller_sleeves(F, grow=0.8, cuff=None, upto=None, ease=0.0, bell=0.0, over=0.0):
    """the sleeves fuller than the arm, grown `grow` px across: down to `cuff` px short of the wrist (a rib cuff gathered under the
    baggy sleeve at the arm's own width: the sweater), or to the sleeve's end at t `upto` (a 3/4 sleeve standing off the bare forearm:
    the raglan). What it adds yields to every tool (grown 1 px: the shared tool sheets were cut against the base's arm), keeps 2 px off
    the face, and never covers a hand"""
    yl = tool_clear(F); face = ndi.binary_dilation(parts_mask(F, lambda n: n in ('head', 'ear')), iterations=2)
    hands = parts_mask(F, lambda n: n.startswith('hand'))
    d = S.DIM[F.body]; r0, r1 = d['arm_r']
    for p in F.parts:
        if not (p.name.startswith('arm') and hasattr(p, 'bones')) or p.name.startswith('armside'): continue
        S0, E0, W0, hc = p.bones; L2 = math.dist(E0, W0)
        if cuff is not None:
            k = max(0.0, (L2 - cuff) / max(1e-6, L2)); Wc = (E0[0] + (W0[0] - E0[0]) * k, E0[1] + (W0[1] - E0[1]) * k)
            add = cap_mask(S0, E0, r0 + 0.3 + grow * 0.5, r0 + grow) | cap_mask(E0, Wc, r0 + grow, r1 + grow)
        else:
            t = seg_param(S0, W0)[0]
            We = (W0[0] + (W0[0] - E0[0]) * over / max(1e-6, L2), W0[1] + (W0[1] - E0[1]) * over / max(1e-6, L2))   # (bell: past the wrist)
            add = (cap_mask(S0, E0, r0 + 0.3 + grow - ease, r0 + grow) | cap_mask(E0, We, r0 - 0.2 + grow, r1 + grow + bell)) & (t <= upto + over / max(1e-6, L2))   # (ease:
            # the fullness taken off at the shoulder's end, so the shoulder line stays the body's; bell (batch 4, the robe's wide sleeves): the
            # forearm widening to an open end `bell` px wider each side, reaching `over` px past the wrist round the hand's root)
        old = p.mask.copy(); new = add & ~old & ~yl & ~face & ~hands
        grow_part(p, new)
        if over > 0: remat(p, [(p.mask & (mat_map(p) == MAT_ID['s2_skin']), 'c2_top')])   # (a bell covers the wrist: the arm part is all sleeve, and the
        # hand, its own part outlined against it, shows out of the opening. In the forearm's own material the reach past the wrist drew as skin
        # round the hand (the hands read oversized), and the wrist's rounded end sat inside the opening with no outline: by moonlight in white
        # the seam there had the shaded hand's value)
        if p.name.startswith('arm_') and p.z > 40 and p.pattern is not None:   # (arm_part's lit edge inside the outline, moved out with it)
            p.pattern = p.pattern - np.where(S.lit_edge(old), 1, 0) + np.where(S.lit_edge(p.mask), 1, 0)

def blouson(F, rib, g=2, rows_over=1, top=86.0):
    """the body bloused over a hem rib: from under the armpits (chest row `top`) the torso stands out `g` px each side (1 px for its first
    two rows), down to `rows_over` rows over the rib's top, so the body hangs over the rib and the rib, at the torso's own width, reads
    pulled in. What it adds never covers an arm or a hand (behind the body, a forearm passing the waist would be cut in two: the arm
    check) and yields to every tool"""
    tor = part(F, 'torso')[0]; X, Y = local_xy(F); hem = F.o['hem'] + F.dy + F.lag[2]
    y0 = top + (F.dy if F.side else _front_geo(F)[1])
    band = tor.mask & (Y >= y0) & (Y < hem - rib + rows_over)
    k = np.array([[1, 1, 1]], bool)
    one = ndi.binary_dilation(band, structure=k, iterations=1)
    two = ndi.binary_dilation(band & (Y >= y0 + 2.0), structure=k, iterations=g)
    behind = np.zeros((H, W), bool)   # (an arm in front of the body covers what grows under it: front and back the hanging arms lie over
    # the torso's sides, so the blouson shows where they leave it, side on at the back, at the wind-ups, on the swings)
    for q in F.parts:
        if (q.name.startswith('arm') or q.name.startswith('hand')) and q.z <= tor.z: behind |= q.mask
    new = (one | two) & ~tor.mask & ~behind & ~tool_clear(F) & (Y >= y0) & (Y < hem - rib + rows_over)
    grow_part(tor, new)
    return new

def rib_hem(F, rows, over=None):
    """the sweater's hem rib, under the bloused body: `rows` rows a step down with every other column a further step (the knit's ribs,
    locked to the torso's middle), its top row in the overhang's shadow; the blouson's last row (over the rib) turns under, a step down"""
    tor = part(F, 'torso')[0]; X, Y = local_xy(F); hem = F.o['hem'] + F.dy + F.lag[2]
    ox = int(round(F.rig['J']['neck'][0])) if not F.side else int(round(F.T(49.0, 90.0)[0]))
    band = tor.mask & (Y >= hem - rows) & (Y < hem)
    rib = band & ((PX.astype(int) - ox) % 2 == 0)
    pat = np.where(band, -1, 0) + np.where(rib, -1, 0)
    turn = tor.mask & (Y >= hem - rows - 1.0) & (Y < hem - rows) & ~band
    if over is not None: turn = turn | (over & (Y >= hem - rows - 1.0))
    addpat(tor, pat + np.where(turn, -1, 0))
    remat(tor, [(band & quiet_zone(F, 1) & (mat_map(tor) == MAT_ID['c2_top']), 'c2_rib')])   # (its own material, off the arms' outlines)

# the sweater (round 3, the critic's 4.5: "the long tee's outline and almost its value; at 1x its rib is one grey hem row"): the body
# bloused 2 px each side over a 3-row hem rib at the torso's own width (the body hangs a row over it), baggy sleeves gathered into rib
# cuffs at the wrist, a thick crew neck standing proud (its own part, outlined), and a first pick in a red's ramp (brick)
SWEATER_RIB = 4.0
def sweater_outfit(b): return dict(top='c2_top', kind='tee', hem=98.6, sleeve=1.0, bust_w=0.5)   # (round 3: a hip-length knit)
def crew_neck(F, yld):
    """a thick crew neck: a band round the neckline standing proud of the body (its own part, so the renderer outlines it), lit along
    its top; from behind a band over the nape, side on a band round the neck's base"""
    if F.side:
        m = poly_mask(F.PT([(43.8, 74.0), (53.2, 73.6), (54.8, 74.8), (54.8, 77.6), (44.0, 78.0)]))
        nrm = n_ell(*F.T(48.0, 74.6), 6.0, 3.0, 0.7)
    else:
        cx, cdy, lx, dy = _front_geo(F); tor = part(F, 'torso')[0]
        if F.fac == 'S':
            neck = poly_mask([(cx - 4.6, 74.4 + cdy), (cx + 4.6, 74.4 + cdy), (cx + 2.6, 77.4 + cdy), (cx - 2.6, 77.4 + cdy)])
            m = ndi.binary_dilation(neck, iterations=3) & ~neck & tor.mask
        else:
            nw = S.DIM[F.body]['nw']; m = ell_mask(cx, 74.8 + cdy, nw + 3.0, 2.8) & (PY >= 72.8 + cdy)
        nrm = n_ell(cx - 2.0, 74.6 + cdy, 9.0, 4.0, 0.6)
    m &= ~yld
    if F.fac == 'N':   # (the lock polish, the critic: from behind, at the wind-up under the hair, the outlined band read as a hood or a patch)
        # a rib roll with no outline of its own: the back's cloth rolled over at the nape, its top row lit and its underside a step down
        under = m & ~shift(m, 0, -1) & ~lit_top(m)
        F.add('shirt_collar', m, 'c2_top', nrm, 42.5, contour=0, pattern=np.where(lit_top(m), 1, 0) + np.where(under, -1, 0))
        return
    F.add('shirt_collar', m, 'c2_top', nrm, 42.5, contour=2, pattern=np.where(lit_top(m), 1, 0))
def rib_cuff_mat(F, ln=3.6):
    """the cuffs' rib in its own material (its stripes along the arm are 3-4 px clusters), off the sleeve's edge over another part"""
    for p in F.parts:
        if not (p.name.startswith('arm') and hasattr(p, 'bones')) or p.name.startswith('armside'): continue
        S0, E0, W0, hc = p.bones; L = max(1e-6, math.dist(E0, W0)); t2, _, _ = seg_param(E0, W0)
        near = p.mask & (t2 * L > L - ln) & (np.hypot(*seg_param(E0, W0)[1:]) < 4.0) & ndi.binary_erosion(p.mask, structure=np.ones((3, 3), bool))
        remat(p, [(near & (mat_map(p) == MAT_ID['c2_top']), 'c2_rib')])
def sweater_dress(F):
    fuller_sleeves(F, grow=1.2, cuff=3.6)
    over = blouson(F, SWEATER_RIB)
    quiet_front_folds(F); side_hem(F, roll=False)
    rib_hem(F, SWEATER_RIB, over); rib_cuffs(F, 3.6); rib_cuff_mat(F, 3.6)
    crew_neck(F, tool_yield(F))
    if F.fac == 'N':   # two soft folds from the shoulder blades down to the rib, the left lit (in white by moonlight from behind the back
        # showed no fold: ruling 2), on the chest's own place so they move with the torso
        tor = part(F, 'torso')[0]; cx, cdy, lx, dy = _front_geo(F); hem = F.o['hem'] + F.dy + F.lag[2]; yk = np.zeros((H, W), int)
        inside = tor.mask & (PY < hem - SWEATER_RIB - 1.0) & quiet_zone(F, 1)
        for sg in (-1, 1): yk[cap_mask((cx + sg * 5.6, 81.0 + cdy), (cx + sg * 4.4, 89.6 + cdy), 0.5) & inside] = -1
        yk[cap_mask((cx - 7.2, 82.0 + cdy), (cx - 6.0, 89.6 + cdy), 0.5) & inside & (yk == 0)] = 1
        addpat(tor, yk)
    if F.fac == 'S': quiet_bust(F)
    hem_edge(F); hem_edge(F, 'c2_rib'); skin_seams(F, cloth=QUIET_CLOTH + ('c2_rib',))

# the turtleneck: a rolled collar up the neck to under the jaw, its roll's lower edge a line across; long sleeves with cuffs
def turtleneck_outfit(b): return dict(top='c2_top', kind='tee', hem=97.2, sleeve=1.0, bust_w=0.6)
def neck_roll(F, yld):
    b = F.body; nw = S.DIM[b]['nw']
    if F.side:
        m = poly_mask([(F.X(44.0 + F.hox), 69.6 + F.hy), (F.X(53.6 + F.hox), 69.6 + F.hy)] + F.PT([(54.8, 77.8), (43.0, 77.8)]))
        top = 69.6 + F.hy; bot = F.T(49.0, 77.8)[1]; c = F.T(48.6, 74.0); nrm = n_ell(c[0] - (1.0 if not F.mir else -1.0), c[1], 6.0, 6.0, 0.6)
    else:
        cx, cdy, lx, dy = _front_geo(F); w = nw + 1.6; top = 69.0 + F.hy; bot = 77.8 + cdy
        m = poly_mask([(cx - w, top), (cx + w, top), (cx + w + 0.6, bot), (cx - w - 0.6, bot)])
        nrm = n_cap((cx - 0.8, top), (cx - 0.8, bot), w + 0.6, w + 0.6, 0.6)
    m &= ~yld
    fold = (PY >= top + 0.55 * (bot - top)) & (PY < top + 0.55 * (bot - top) + 1.0)   # the roll's lower edge: where it folds back
    pat = np.where(m & fold, -1, 0) + np.where(m & shift(fold, 0, -1) & ~fold, 1, 0)
    F.add('neck_roll', m, 'c2_top', nrm, 45, contour=2, pattern=pat)
def turtleneck_dress(F):
    quiet_top(F); cuffs(F); elbow_creases(F, mid=True)
    neck_roll(F, tool_yield(F))
    if F.fac == 'S': quiet_bust(F)
    hem_edge(F); skin_seams(F, cloth=QUIET_CLOTH)

# the tank: no sleeves, a round scoop, straps over the shoulders, the armholes cut to the armpit (above the bust's side), tucked in at
# the waist (the crop kind, as the low-cut top); a shallow scoop at the back
TANK = {'f': dict(strap=10.0, flare=0.26, pit=82.6), 'm': dict(strap=10.8, flare=0.30, pit=83.4)}
def tank_outfit(b): return dict(top='c2_top', kind='crop', hem=96.6, sleeve=-0.6, bust_w=0.75)   # (sleeve under 0: the whole arm bare,
# and the sleeve's hem line, drawn at t just under it, falls off the arm)
def tank_armholes(F):
    tor = part(F, 'torso')[0]; t = TANK[F.body]
    if F.side:
        # side on the arm hangs over the armhole and the strap; the back panel runs up to the shoulder (bared there, the top read as
        # strapless from the side)
        return
    else:
        cx, cdy, lx, dy = _front_geo(F)
        lim = t['strap'] + t['flare'] * np.clip(PY - (75.0 + cdy), 0, None)
        m = (np.abs(PX - cx) > lim) & (PY < t['pit'] + cdy - (2.0 if F.fac == 'N' else 0.0))
        # (from behind the back runs up to the nape, and the armholes stop 2 px higher)
    m &= tor.mask
    remat(tor, [(m, 's2_skin')])
    for p in part(F, 'bust'): remat(p, [(m & p.mask, 's2_skin')])
    # the bared shoulder is its own part just over the torso, so the renderer outlines it against the cloth (the armhole's edge) and
    # nowhere else (no line at the neck or the arm: a doll's joint). Seated from behind, in the arms' cast shadow, the cloth's deep seam
    # sat on the shaded skin's own value by moonlight in white (ruling 2); the skin's outline step parts them in any light
    sk = F.add('tank_skin', m, 's2_skin', tor.normal, 40.2, contour=2)
    sk.nocontour = tuple({p.name for p in F.parts if p.name not in ('torso', 'tank_skin')})
def tank_dress(F):
    crop_dress(F); tank_armholes(F)
    if F.fac == 'S': quiet_bust(F)
    skin_seams(F, cloth=QUIET_CLOTH)

# the polo: a soft collar, a short placket with two buttons, short sleeves with a band, the armpit pulls, the hem
def polo_outfit(b): return dict(top='c2_top', kind='tee', hem=96.8, sleeve=0.38, bust_w=0.6)
def polo_dress(F):
    quiet_top(F); tor = part(F, 'torso')[0]; yld = tool_yield(F)
    if F.fac == 'S':
        cx, cdy, lx, dy = _front_geo(F)
        neck = poly_mask([(cx - 4.6, 74.4 + cdy), (cx + 4.6, 74.4 + cdy), (cx + 2.6, 77.4 + cdy), (cx - 2.6, 77.4 + cdy)])
        addpat(tor, np.where(ndi.binary_dilation(neck, iterations=1) & ~neck & tor.mask, 1, 0))   # (the tee's crew rib: a collar instead)
        opening = poly_mask([(cx - 1.4, 76.6 + cdy), (cx + 1.4, 76.6 + cdy), (cx + 0.5, 79.4 + cdy), (cx - 0.5, 79.4 + cdy)])
        remat(tor, [(opening, 's2_skin')])   # the open top button: a small V at the throat
        collar_points(F, cx, cdy, s=0.86, yld=yld)
        quiet_bust(F)
        px = int(round(cx)); placket_band(F, px, 79 + cdy, 86.0 + cdy)
        col_stamp(F, px, int(round(79.4 + cdy)), 6, '1')
        for y0 in (80.6, 83.6): col_stamp(F, px + 1, int(round(y0 + cdy)), 2, '5')
    elif F.fac == 'N':
        cx, cdy, lx, dy = _front_geo(F); nape_band(F, cx, cdy, yld=yld)
    else:
        side_collar(F, yld=yld, low=True)
        pk = np.zeros((H, W), int)
        pk[cap_mask(F.T(43.4, 77.4), F.T(43.8, 83.0), 0.5) & tor.mask] = -1
        pk[cap_mask(F.T(44.4, 80.0), F.T(44.5, 81.0), 0.5) & tor.mask & (pk == 0)] = 2
        addpat(tor, pk)
    hem_edge(F); skin_seams(F, cloth=QUIET_CLOTH)

# the raglan (round 3, the critic's 5: "a waistcoat over a white shirt: the seam is 2-3 px; at night the white sleeves sit at the skin's
# value, a vest with bare arms"): the sleeves' colour carried up to the neckline on a long diagonal from the armpit, the seam a bold dark
# line its whole length (the second colour's deep step, held); two mid colours a clear value step apart, both off the skin at night (no
# white); the 3/4 sleeves fuller than a tee's, standing off the bare forearm; a ringer's cuffs and crew rib in the body's colour
def sleeve_form(F):
    """(the raglan's lock, the critic's first fix) each sleeve's form without a metal stripe: a light-step plane on its top-left side
    (the light's side), broken at the elbow, kept off the middle of the tube (60-90% of the way from the bone to the edge) and inside the
    outline; and one pull from the armpit up onto the sleeve, a step down on its shaded side"""
    lx_, ly_ = LIGHT_DIR; sl = F.o['sleeve']
    for p in F.parts:
        if not (p.name.startswith('arm') and hasattr(p, 'bones')) or p.name.startswith('armside'): continue
        S0, E0, W0, hc = p.bones; d = S.DIM[F.body]; r0 = d['arm_r'][0] + 0.8
        inner = ndi.binary_erosion(p.mask, structure=np.ones((3, 3), bool)); t = seg_param(S0, W0)[0]
        plane = np.zeros((H, W), bool)
        for A_, B_, t0 in ((S0, E0, 0.0), (E0, W0, 1.0)):
            L = max(1e-6, math.dist(A_, B_)); u = ((B_[0] - A_[0]) / L, (B_[1] - A_[1]) / L); n = (-u[1], u[0])
            if n[0] * lx_ + n[1] * ly_ < 0: n = (-n[0], -n[1])   # (the normal toward the light)
            ts, _, _ = seg_param(A_, B_); off = (PX - A_[0]) * n[0] + (PY - A_[1]) * n[1]
            seg = (ts > (0.12 if t0 == 0.0 else 0.22)) & (ts < (0.80 if t0 == 0.0 else 0.95))   # (broken at the elbow)
            plane |= seg & (off > 0.6 * r0) & (off < 0.9 * r0 + 0.5)
            if t0 == 0.0:   # the armpit pull: from the arm's shaded side near the shoulder, up and out onto the sleeve
                a = (A_[0] + u[0] * L * 0.45 - n[0] * r0 * 0.55, A_[1] + u[1] * L * 0.45 - n[1] * r0 * 0.55)
                b = (A_[0] + u[0] * L * 0.18 - n[0] * r0 * 0.05, A_[1] + u[1] * L * 0.18 - n[1] * r0 * 0.05)
                pull = cap_mask(a, b, 0.5) & inner & (mat_map(p) == MAT_ID['c2_rsl'])
                addpat(p, np.where(pull, -1, 0))
        plane &= inner & (t <= sl - 0.05) & (mat_map(p) == MAT_ID['c2_rsl'])
        remat(p, [(plane, 'c2_yokel')])   # (the second colour's light step, held: one plane, not a highlight)

RAGLAN_PIT = {'m': (8.6, 85.0), 'f': (8.0, 84.2)}   # the seam's turn at the armpit (x from the middle, the row: the hanging arm's inner
# edge, so its whole diagonal shows at rest); from there it runs on under the arm to the side seam, 2.5 rows lower. Locked to the torso:
# placed by the arm's edge frame by frame, it moved 1 px against the rigid torso on the swings (cloth-drift)
RAGLAN_SIDE = 14.0
RAGLAN_NECK = (5.4, 74.8)   # (round 4: right at the crew rib's side, so at rest the grey covers the whole shoulder top)
def raglan_outfit(b): return dict(top='c2_top', kind='tee', hem=96.8, sleeve=0.78, bust_w=0.6)
def raglan_dress(F):
    # (front and back only: side on the fuller arm covered the torso's 3-4 px strip in front of it, where a white body's only fold shows
    # by moonlight (ruling 2; facing E that strip is on the shaded side, and one lit column fewer left no fold at all); side on a 3/4
    # sleeve's fullness lies toward and away from the camera, so it barely shows there anyway)
    # (the lock polish, the critic's note: front on the male's fuller sleeves made a boxy shoulder; eased 1 px at the shoulder)
    if not F.side: fuller_sleeves(F, grow=0.8, upto=F.o['sleeve'] - 0.02, ease=1.0 if F.body == 'm' else 0.0)
    # (round 4: side on no lit roll at the hem: on the oxblood the thin lit row read as a belt)
    quiet_front_folds(F); hem_band(F, F.side, 2.0); side_hem(F, roll=False)
    sleeves_to(F, 'c2_rsl'); tor = part(F, 'torso')[0]
    sleeve_form(F)
    if F.side:   # the hem's roll at the body's base step, held: the hem merges with the body (no lit line), and a white body seated side
        # on, whose visible strip is otherwise all in deep shade, keeps a lit row for its fold line to read against (ruling 2)
        hm_ = F.o['hem'] + F.dy + F.lag[2]
        remat(tor, [(tor.mask & (F.PYl >= hm_ - 2.0) & (F.PYl < hm_ - 1.0) & (mat_map(tor) == MAT_ID['c2_top']), 'c2_topb')])
    for p in F.parts:   # a ringer's cuff: the sleeve's last 2 px in the body's colour (no dark hem line on it), and the crew neck's rib in
        # the body's colour too, so the sleeves' colour never borders the skin
        if p.name.startswith('arm') and hasattr(p, 'bones') and not p.name.startswith('armside'):
            S0, E0, W0, hc = p.bones; sl = F.o['sleeve']; t = seg_param(S0, W0)[0]; L = math.dist(S0, E0) + math.dist(E0, W0)
            end = p.mask & (t > sl - 2.2 / L) & (t <= sl) & ~ndi.binary_dilation(parts_mask(F, lambda n, q=p.name: n != q and not n.startswith('hand')) & ~p.mask, structure=np.ones((3, 3), bool))
            # (not on the sleeve's edge over another part: there an outline pixel of the cuff's own material alone among the sleeve's
            # melted, the arm check; on the silhouette and at the forearm it stays, or the sleeve's colour touches the skin there)
            addpat(p, np.where(p.mask & (t > sl - 0.09) & (t <= sl), 1, 0))
            remat(p, [(end & (mat_map(p) == MAT_ID['c2_rsl']), 'c2_top')])
    # (round 3) wherever a sleeve meets skin as the frame shows it (the neck at the shoulder side on, the neck and ears beside the raised
    # sleeves at the wind-ups from behind, a forearm or a hand against the cuff), its pixel beside the skin is the body's colour, so the
    # sleeves' colour never borders the skin (the band rule: a mid sleeve sits on a shaded skin's value at night)
    nm = pl2x.top_names(F); vis = np.zeros((H, W), bool)
    for q in F.parts:   # (not the hands: a sleeve's pixel beside a hand gripping in front of it is the arm's outline over the body, and in
        # the body's colour it was alone of its kind and melted, the arm check; a 3/4 sleeve never ends at the hand)
        if not q.name.startswith('hand'): vis |= (nm == q.name) & (mat_map(q) == MAT_ID['s2_skin'])
    near = ndi.binary_dilation(vis, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool))
    for q in F.parts:
        if q.name.startswith('arm') and hasattr(q, 'bones'):
            ring = near & (nm == q.name) & (mat_map(q) == MAT_ID['c2_rsl'])
            # (a ring piece under 3 px on the sleeve's edge over another part is an outline pixel alone of its material: the despeckle
            # melted it and the arm check lost the outline over the body. A run along the neck stays)
            edge = ndi.binary_dilation(parts_mask(F, lambda n, qn=q.name: n != qn) & ~q.mask, structure=np.ones((3, 3), bool))
            own_skin = ndi.binary_dilation((nm == q.name) & (mat_map(q) == MAT_ID['s2_skin']), structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool))
            lab, n_ = ndi.label(ring, structure=np.ones((3, 3), bool))
            for j in range(1, n_ + 1):
                cm = lab == j
                # (front and back only, where the arms cross the body on the swings; side on the arm always lies over the torso, and
                # dropping its cuff's corner pixels and the shoulder's top at the neck left the sleeve's colour on the skin there)
                if cm.sum() < 3 and (cm & edge).any() and not (F.side and (cm & own_skin).any()): ring &= ~cm   # (side on a cuff's corner
                # beside its own forearm stays ringed; a lone pixel at the shoulder's top beside the neck melted the outline, ruling 2's
                # seam check)
            remat(q, [(ring, 'c2_top')])
    # the crew rib in the body's colour: 1 px round the skin AS IT SHOWS (round 3 grew it from the neck part's whole mask, most of it
    # hidden behind the torso, and the rib came out 3 px wide, so the grey stopped short of the neck at rest)
    off = ndi.binary_dilation(vis, structure=np.ones((3, 3), bool), iterations=1)
    seam = np.zeros((H, W), bool)
    if F.side:
        m = poly_mask(F.PT([(45.0, 73.8), (52.4, 73.6), (55.0, 76.2), (55.4, 81.0), (52.6, 81.6), (49.4, 77.2), (46.4, 79.4), (43.6, 80.4), (43.4, 76.0)]))
        for a_, b_ in (((43.6, 80.0), (46.4, 79.0)), ((46.4, 79.0), (49.4, 76.8)), ((49.4, 76.8), (52.6, 81.2))):
            seam |= cap_mask(F.T(*a_), F.T(*b_), 0.6)
    else:
        cx, cdy, lx, dy = _front_geo(F); pit = RAGLAN_PIT[F.body]; nk = RAGLAN_NECK
        m = np.zeros((H, W), bool)
        for sg in (-1, 1):
            x0, y0 = cx + sg * pit[0], pit[1] + cdy; x1, y1 = cx + sg * nk[0], nk[1] + cdy; x2, y2 = cx + sg * RAGLAN_SIDE, y0 + 2.5
            # the sleeve's panel lies OUTSIDE the seam (toward the shoulder and the arm), from the neckline to the armpit; the body
            # narrows up to the neck between the two seams (round 2's panel, between the seam and the neck, read as a waistcoat)
            xl = np.where(PY <= y0, x1 + (x0 - x1) * np.clip((PY - y1) / max(1e-6, y0 - y1), 0, 1), x0 + (x2 - x0) * np.clip((PY - y0) / (y2 - y0), 0, 1))
            m |= (sg * (PX - xl) >= 0) & (PY < y2 + 0.5)
            seam |= cap_mask((x1, y1), (x0, y0), 0.6) | cap_mask((x0, y0), (x2, y2), 0.6)
    m &= tor.mask & ~off; seam &= tor.mask & ~off & quiet_zone(F, 1)
    # (the lock: round 4's grey rib touched the skin at 0.042 by night and made three parallel lines beside the neck; the spec puts a
    # ringer's rib in the body's colour) the rib is the 1 px keep-out round the skin, in the body's colour, its dark seam against the skin
    if F.side:   # (side on the gap between the shoulder panel and the neck is a pixel of the body's colour, which the cluster rule melted
        # into the grey, so the grey touched the neck: held at the body's deep step, a seam that cannot melt, in the body's keys)
        gap = off & tor.mask & ndi.binary_dilation(m, structure=np.ones((3, 3), bool)) & ~m
        remat(tor, [(gap & (mat_map(tor) == MAT_ID['c2_top']), 'c2_topd')])
    remat(tor, [(m & (mat_map(tor) == MAT_ID['c2_top']), 'c2_rsl')])
    for p in part(F, 'bust'): remat(p, [(m & p.mask & (mat_map(p) == MAT_ID['c2_top']), 'c2_rsl')])
    if F.fac == 'S': quiet_bust(F)
    # the seam last, over the bust's quiet marks: a bold line from the neck to the armpit
    for p in part(F, 'torso') + part(F, 'bust'):
        sel = seam & p.mask & np.isin(mat_map(p), [MAT_ID[c] for c in ('c2_top', 'c2_rsl', 'c2_topm')])
        if sel.any(): remat(p, [(sel, 'c2_seam2')])
    hem_edge(F); skin_seams(F, cloth=QUIET_CLOTH + ('c2_rsl',))

# the blouse: a rounded flat collar in the second colour (it alone names it), long sleeves with cuffs
def blouse_outfit(b): return dict(top='c2_top', kind='tee', hem=96.4, sleeve=1.0, bust_w=0.6)
def blouse_dress(F):
    quiet_top(F); cuffs(F); tor = part(F, 'torso')[0]; yld = tool_yield(F)   # (cuffs in the body's colour: the collar alone names it)
    if F.fac == 'S':
        cx, cdy, lx, dy = _front_geo(F)
        neck = poly_mask([(cx - 4.6, 74.4 + cdy), (cx + 4.6, 74.4 + cdy), (cx + 2.6, 77.4 + cdy), (cx - 2.6, 77.4 + cdy)])
        addpat(tor, np.where(ndi.binary_dilation(neck, iterations=1) & ~neck & tor.mask, 1, 0))
        collar_points(F, cx, cdy, mat='c2_top2', yld=yld, rnd=True)
        # (lock polish, the critic's round 2: "the gathers don't show at 1x") the two soft gathers are gone: tried as two and three 5 px
        # folds with lit ridges, at 1x they were two faint dashes on him and nothing on her bust (its mid-step floor); the collar alone
        # names the blouse and the front stays quiet
        quiet_bust(F)
    elif F.fac == 'N':
        cx, cdy, lx, dy = _front_geo(F); nape_band(F, cx, cdy, mat='c2_top2', yld=yld, h=2.6)
    else:
        side_collar(F, mat='c2_top2', yld=yld, low=True)
    hem_edge(F); skin_seams(F, cloth=QUIET_CLOTH)

# the western (round 3, the critic's 5.5: "the dark front yoke on rust reads as shoulder shadow, not a pointed yoke; from behind it merges
# with the hair's shaded nape"): a lighter yoke (buckskin) with a clear point over each side of the chest and one at the back, its seam
# edge lit (the yoke's light step, held) over a dark seam line (its deep step, held); pearl snaps as lit dots (the metal slot's highlight,
# held); and the outline's own change, a curved shirttail: the hem dips at the middle front and back and rises at the side seams
WEST_TAIL = (3.2, 0.4)   # px the hem dips under its plain line at the middle, and rises over it at the side seams (every bottom covers
# the torso from WAIST down, so the side seams' 96.0 stays well over it)
TAIL_HALF = {'f': (11.5, 5.5), 'm': (12.0, 6.0)}   # the hem's half-width front and side on (the idle's)
TAIL_SIDE = {'f': 49.0, 'm': 48.5}                 # side on, the hem's middle (W's design x)
def western_outfit(b): return dict(top='c2_top', kind='shirt', hem=96.4, sleeve=1.0, bust_w=0.6)   # (round 2's: at 97.0 the rigid
# torso reached row 94 side on, where the run's swinging arm shades the back edge: cloth-drift)
def shirttail(F):
    """the curved shirttail: the torso's hem line per column (front and back low at the middle, side on low at the front and back and high
    at the side seam); returns that line, after moving the cloth to it"""
    tor = part(F, 'torso')[0]; X, Y = local_xy(F); hem = F.o['hem'] + F.dy + F.lag[2]; low, high = WEST_TAIL
    # (the middle and the half-width at the hem, from the rig: front and back the hips' middle; side on the torso's own middle, measured on
    # the idle, moved with the hips pushed back. Measured per frame, the run's lean moved the curve 1 px: cloth-drift)
    if F.side: xm, half = TAIL_SIDE[F.body] + F.hb, TAIL_HALF[F.body][1]
    else: xm, half = F.rig['J']['pelvis'][0], TAIL_HALF[F.body][0]
    u = np.clip(np.abs(X - xm) / half, 0, 1)
    hc = (hem + low - (low + high) * u ** 2) if not F.side else (hem - high + (low + high) * u ** 2)
    mm = mat_map(tor)
    remat(tor, [(tor.mask & (Y >= hc) & (Y < hem) & (mm == MAT_ID['c2_top']), F.o['bottom']),
                (tor.mask & (Y < hc) & (Y >= hem) & (Y < hem + low + 0.5) & (mm == MAT_ID[F.o['bottom']]), 'c2_top')])
    return hc
def tail_hem(F, hc):
    """the shirttail's hem band along the curve: two rows a step down (front and back) or the lit roll (side on), the last row deep"""
    tor = part(F, 'torso')[0]; X, Y = local_xy(F); mm = mat_map(tor); own = tor.mask & (mm == MAT_ID['c2_top'])
    if F.side: remat(tor, [(own & (Y >= hc - 2.0) & (Y < hc - 1.0), 'c2_topl')])
    else: addpat(tor, np.where(own & (Y >= hc - 3.0) & (Y < hc - 1.0), -1, 0))
    remat(tor, [(own & (Y >= hc - 1.0) & (Y < hc), 'c2_topd')])
def yoke_edge(F, m):
    """the yoke's seam: its lower edge row lit (the second colour's light step, held), the body's row under it dark (the second colour's
    deep step, held), each only inside quiet_zone (off the arms' outlines)"""
    tor = part(F, 'torso')[0]; z = quiet_zone(F, 1); body = tor.mask & ~m
    edge = m & (shift(body, 0, -1) | ((shift(body, 1, -1) | shift(body, -1, -1)) & ~shift(m, 0, 1)))
    under = body & (shift(edge, 0, 1)) & ~m
    for p in part(F, 'torso') + part(F, 'bust'):
        mm = mat_map(p)
        remat(p, [(edge & z & p.mask & (mm == MAT_ID['c2_top2']), 'c2_yokel'), (under & z & p.mask & np.isin(mm, [MAT_ID['c2_top'], MAT_ID['c2_topm']]), 'c2_seam2')])
def pearl(F, x, y):
    m = np.zeros((H, W), bool)
    if 0 <= x < W: m[int(y):int(y) + 2, int(x)] = True
    stud_mask(F, m, 'c2_pearl')
def western_dress(F):
    quiet_front_folds(F); side_hem(F, roll=False); cuffs(F); elbow_creases(F, mid=True)
    hc = shirttail(F); tail_hem(F, hc)
    tor = part(F, 'torso')[0]; yld = tool_yield(F); hem = F.o['hem'] + F.dy + F.lag[2]
    if F.side:
        m = tor.mask & (F.PYl < 80.4 + F.dy)
        side_collar(F, yld=yld)
        pk = np.zeros((H, W), int); pk[cap_mask(F.T(43.4, 77.6), F.T(44.6, F.o['hem'] - 1.0), 0.5) & tor.mask] = -1
        addpat(tor, pk)
    else:
        cx, cdy, lx, dy = _front_geo(F); dx = np.abs(PX - cx)
        if F.fac == 'S':   # the yoke's edge: from the placket down to a clear point over each side of the chest, up to the armhole
            line = np.where(dx < 6.2, 80.4 + (dx - 1.6).clip(0) / 4.6 * 4.2, 84.6 - (dx - 6.2) / 8.8 * 5.2) + cdy
        else:              # from behind one point at the middle of the back
            line = 84.6 - np.minimum(dx, 14.0) / 14.0 * 5.0 + cdy
        m = tor.mask & (PY < line)
        if F.fac == 'S': collar_points(F, cx, cdy, yld=yld)
        else: nape_band(F, cx, cdy, yld=yld)
    remat(tor, [(m & (mat_map(tor) == MAT_ID['c2_top']), 'c2_top2')])
    for p in part(F, 'bust'): remat(p, [(m & p.mask & (mat_map(p) == MAT_ID['c2_top']), 'c2_top2')])
    if F.fac == 'S':
        quiet_bust(F); px = int(round(cx)); placket_band(F, px, 80 + cdy, hem - 2.0)
        for y0 in (81.6, 85.4, 89.2): pearl(F, px + 1, int(round(y0 + cdy)))
    elif F.side:
        for y0 in (81.0, 85.0, 89.0):
            mk = cap_mask(F.T(44.4, y0), F.T(44.5, y0 + 1.0), 0.5) & tor.mask
            if mk.sum() >= 2: stud_mask(F, mk, 'c2_pearl')
    yoke_edge(F, m & tor.mask)
    skin_seams(F, cloth=QUIET_CLOTH + ('c2_yokel',))

# the uniform tunic: a standing band collar and a belt in the second colour, a brass buckle and four buttons in the metal slot, long
# sleeves with cuffs in the second colour, the hem over the hips
def uniform_outfit(b): return dict(top='c2_top', kind='tee', hem=99.6, sleeve=1.0, bust_w=0.6)
BELT_Y = 91.6   # the tunic's belt, its top row (2.4 rows deep, over the waist)
def uniform_dress(F):
    quiet_top(F); cuff_band(F, 'c2_top2', 2.4); tor = part(F, 'torso')[0]; yld = tool_yield(F)
    Y = F.PYl if F.side else PY; by = F.dy if F.side else _front_geo(F)[1]   # (front and back with the chest, as the buttons: on the
    # waist's own height it moved 1 px against the torso's rigid offset on the spellcast's and the pick's breath)
    belt = tor.mask & (Y >= BELT_Y + by) & (Y < BELT_Y + 2.4 + by)
    own = belt & (mat_map(tor) == MAT_ID['c2_top'])
    remat(tor, [(own, 'c2_belt'), (own & lit_top(belt), 'c2_beltl')])
    if F.side:
        col = poly_mask(F.PT([(43.6, 72.8), (53.0, 72.6), (54.8, 74.0), (54.6, 77.0), (44.2, 77.4)])) & ~yld
        F.add('shirt_collar', col, 'c2_top2', n_ell(*F.T(47.0, 73.0), 6, 3, 0.7), 44, contour=2, pattern=np.where(lit_top(col), 1, 0))
        stud_mask(F, cap_mask(F.T(43.6, 84.0), F.T(43.7, 85.0), 0.5) & tor.mask)
    else:
        cx, cdy, lx, dy = _front_geo(F); nw = S.DIM[F.body]['nw']
        col = (np.abs(PX - cx) < nw + 1.8) & (PY >= 73.2 + cdy) & (PY < 77.4 + cdy)
        if F.fac == 'S': col &= ~(poly_mask([(cx - 1.2, 73.0 + cdy), (cx + 1.2, 73.0 + cdy), (cx + 0.4, 77.6 + cdy), (cx - 0.4, 77.6 + cdy)]))   # its opening
        F.add('shirt_collar', col & ~yld, 'c2_top2', n_ell(cx - 2.0, 74.6 + cdy, nw + 4, 3.4, 0.6), 42.5, contour=2, pattern=np.where(lit_top(col), 1, 0))
        if F.fac == 'S':
            quiet_bust(F); px = int(round(cx))
            for y0 in (79.4, 83.0, 86.6): stud(F, px, int(round(y0 + cdy)))
            bk = np.zeros((H, W), bool); yb = int(round(BELT_Y + 0.4 + by)); bk[yb:yb + 2, px - 1:px + 1] = True; stud_mask(F, bk, n=4)   # the buckle
    hem_edge(F); skin_seams(F, cloth=QUIET_CLOTH)

TOPS10 = ['tee', 'longtee', 'sweater', 'turtleneck', 'tank', 'polo', 'raglan', 'blouse', 'western', 'uniform']

# ---- the socks (batch 3, the coordinator's ruling: their own v2 layers, not a recolour of the base's leg slots, which gave a few-pixel
# ankle band, a ragged knee top and no line parting sock from skin at night). Each sock is its own part over the leg, from its top down
# over the foot (the shoe covers the foot): the leg's own outline (a sock hugs the leg), the top a clean straight line across the shin
# that the renderer outlines against the leg, the row under it lit, a 2-row band and a rib row under it. Tops as a share of the shin
# from the knee: ankle socks just over the ankle bone, crew socks at mid-shin, knee socks under the kneecap
SOCK_TOP = {'ankle': 0.55, 'crew': 0.33, 'knee': 0.11}   # (the chibi shin shows 6.4 rows over the plain shoe: tops 1.5-2 rows apart)
# (round 3, the critic: the ankle sock's top sat about 1 row from the crew's, twins at 1x) the ankle sock's top 1-1.5 rows over the plain
# shoe's (which lies 0.76-0.78 of the shin down), 2.5 rows under the crew's (0.50 before)
def sock_outfit(b): return dict(base_outfit(b))
def sock_dress(F, kind):
    for leg, h0, k0, a0, w in legs_of(F):
        along, across, L = shin_axis(k0, a0)
        top = min(max(SOCK_TOP[kind] * L, 1.0), L - 2.0)
        m = leg.mask & (along >= top)
        if m.sum() < 6: continue
        lit = lit_top(m)
        band = m & (along < top + 2.6) & ~lit; rib = m & (along >= top + 2.6) & (along < top + 3.6)
        p = F.add('sock', m, 'c2_sock', leg.normal, leg.z + 0.1, contour=2, shift=getattr(leg, 'shift', 0))
        p.nocontour = tuple(q.name for q in F.parts if q.name.startswith('shoe'))
        rules = [(lit, 'c2_sockl'), (band, 'c2_sockb'), (rib & ~band, 'c2_sockr')]
        if kind == 'ankle':   # (round 3) the short sock's whole fill under its lit edge held at one step (seated facing S the few lit-side
            # pixels beside the shoe sat 0.058 from the shaded shin by moonlight); (the lock polish, the critic: at the shadow step it read as
            # the shoe a row taller and vanished at night) the base step, one row of mid navy between the lit edge and the shoe
            rules = [(lit, 'c2_sockl'), (m & ~lit, 'c2_sockb')]
        if kind in SOCK_ANKLE: rules.append((over_shoe(F, m) & ~lit, 'c2_sockk'))
        remat(p, rules)
SOCK_KINDS = ('ankle', 'crew', 'knee')
SOCK_LOW = ('socks_ankle',)   # (round 3) the socks whose top lies under the base's ankle band (sock_trim)
SOCK_ANKLE = ('knee',)   # (the lock polish, the critic: at 1x a knee sock and a shoe read as one boot) the kinds whose row over the shoe is lit
def over_shoe(F, m):
    """the sock's pixels just over the plain shoe's top as the game draws it (its cached layer): a lit row parts the sock from the shoe"""
    c, i = F.frame; out = np.zeros((H, W), bool)
    if not os.path.exists(pkl('g', 'shoes', F.body)): return out
    L = layer_of('shoes', F.body, c, F.fac, i); sh = np.zeros((H, W), bool); sh[:FH] = (L[..., 3] > 0) & ~in_set(L, keys_of(*SKIN_SLOTS))
    # one straight row across the sock, just over the shoe's top (its median under the leg): where the shoe stands higher (its tongue,
    # its heel) it covers the row (following each column's top, the row broke into a two-row staircase)
    tops = [int(np.nonzero(sh[:, x])[0].min()) for x in np.nonzero(m.any(0))[0] if sh[:, x].any()]
    if not tops: return out
    out[int(np.median(tops)) - 1] = True
    return m & out & ~sh

GARMENTS = {
    'hoodie': dict(slot='top', label='Hoodie', outfit=hoodie_outfit, dress=hoodie_dress, mats=('c2_top', 'c2_top2'), keys=('top_phase0', 'top2')),
    'crop': dict(slot='top', label='Crop top', outfit=crop_outfit, dress=lambda F: (crop_dress(F), skin_seams(F)), mats=('c2_top',), keys=('top_phase0',)),
    'lowcut': dict(slot='top', label='Low-cut top', outfit=lowcut_outfit, dress=lambda F: lowcut_dress(F, False), mats=('c2_top',), keys=('top_phase0',)),
    'lowcut_cl': dict(slot='top', label='Low-cut top, cleavage on', outfit=lowcut_outfit, dress=lambda F: lowcut_dress(F, True), mats=('c2_top',), keys=('top_phase0',)),
    'miniskirt': dict(slot='bottom', label='Mini skirt', outfit=skirt_outfit, dress=skirt_dress, mats=('c2_bot',), keys=('pants',)),
    'shortshorts': dict(slot='bottom', label='Short shorts', outfit=shorts_outfit, dress=shorts_dress, mats=('c2_bot',), keys=('pants',)),
    'shorts': dict(slot='bottom', label='Shorts', outfit=shorts_outfit, dress=lambda F: shorts_dress(F, SHORTS_INSEAM), mats=('c2_bot',), keys=('pants',)),
    'scarf': dict(slot='neck', label='Scarf', outfit=scarf_outfit, dress=scarf_dress, mats=('c2_acc', 'c2_acc2'), keys=('acc', 'acc2')),
    'shirt': dict(slot='top', label='Shirt', outfit=shirt_outfit, dress=shirt_dress, mats=('c2_top',), keys=('top_phase0',)),
    'trousers': dict(slot='bottom', label='Trousers', outfit=trousers_outfit, dress=trousers_dress, mats=('c2_bot',), keys=('pants',)),
    # batch 3, the bottoms
    'skirt': dict(slot='bottom', label='Skirt', outfit=skirt_outfit, dress=lambda F: skirt_dress(F, KNEE_SKIRT), mats=('c2_bot',), keys=('pants',)),
    'pleated': dict(slot='bottom', label='Pleated skirt', outfit=skirt_outfit, dress=lambda F: skirt_dress(F, PLEATED), mats=('c2_bot',), keys=('pants',)),
    'longskirt': dict(slot='bottom', label='Long skirt', outfit=skirt_outfit, dress=lambda F: skirt_dress(F, LONG_SKIRT), mats=('c2_bot',), keys=('pants',)),
    'worktrousers': dict(slot='bottom', label='Work trousers', outfit=trousers_outfit, dress=worktrousers_dress, mats=('c2_bot', 'c2_bot2'), keys=('pants', 'bottom2')),
    # batch 3, the socks (sheets pl2_socks_<kind>: the layer id without the prefix)
    **{f'socks_{k}': dict(slot='socks', label=f'{k.capitalize()} socks', outfit=sock_outfit, dress=(lambda F, k=k: sock_dress(F, k)), keys=('ankle',), layer_id=k) for k in SOCK_KINDS},
    # batch 2, the ten everyday tops
    'tee': dict(slot='top', label='T-shirt', outfit=tee_outfit, dress=tee_dress, keys=('top_phase0',)),
    'longtee': dict(slot='top', label='Long tee', outfit=longtee_outfit, dress=longtee_dress, keys=('top_phase0',)),
    'sweater': dict(slot='top', label='Sweater', outfit=sweater_outfit, dress=sweater_dress, keys=('top_phase0',)),
    'turtleneck': dict(slot='top', label='Turtleneck', outfit=turtleneck_outfit, dress=turtleneck_dress, keys=('top_phase0',)),
    'tank': dict(slot='top', label='Tank top', outfit=tank_outfit, dress=tank_dress, keys=('top_phase0',)),
    'polo': dict(slot='top', label='Polo shirt', outfit=polo_outfit, dress=polo_dress, keys=('top_phase0',)),
    'raglan': dict(slot='top', label='Raglan tee', outfit=raglan_outfit, dress=raglan_dress, keys=('top_phase0', 'top2')),
    'blouse': dict(slot='top', label='Blouse', outfit=blouse_outfit, dress=blouse_dress, keys=('top_phase0', 'top2')),
    'western': dict(slot='top', label='Western shirt', outfit=western_outfit, dress=western_dress, keys=('top_phase0', 'top2', 'metal')),
    'uniform': dict(slot='top', label='Uniform tunic', outfit=uniform_outfit, dress=uniform_dress, keys=('top_phase0', 'top2', 'metal')),
}
# ---- batch 4: the one-pieces and the outers (CLOTHES2.md, batch 4). The batch notes from the start: the OUTLINE changes per garment
# (length, fullness, sleeves, collars, the hem's shape), cloth has form (a lit plane, folds), first picks contrast with what is worn with
# them and clear the skin by 0.10 at night where they can, pale dyes on the pale rule (ruling 2). A hem that reaches the boot tops is
# OVER_BOOTS (the skirts' cover, skirt_trim, boot_hem).
# How they are built: each reuses the machinery as it stands and then moves its materials to its own slot's keys (`remap`):
#  - a one-piece (slot top: dress, nightgown, robe, pinafore) is a bodice (the top helpers, in c2_top) over a skirt from the waist (the
#    skirt machinery, drawn in the bottom's materials and moved to the top's: BOT2TOP), worn with no bottom: its skirt covers everything
#    the base's shorts drew (skirt_dress's cover), the legs under it skin;
#  - an outer (slot outer: the wardrobe's `extra`, `outer2` and `metal` keys) is drawn as a top (c2_top) over the base and moved to the
#    outer's keys (TOP2OUT; a coat's skirt BOT2OUT). Its layer carries no skin (`noskin`: an outer never bares skin, so it never paints the
#    base's skin over a top's sleeve), and what it leaves open (a cardigan's front, a vest's arms, an open shirt) it leaves as the base's
#    undershirt, which is no key of its own: a hole in its layer, where the top under it shows.
ONEPIECES = ['dress', 'nightgown', 'robe', 'pinafore']
OUTERS = ['jacket', 'cardigan', 'longcoat', 'vest', 'openshirt', 'overalls', 'barncoat', 'puffer', 'trench', 'apron', 'peacoat', 'shawl', 'raincoat']
BOT2TOP = {'c2_bot': 'c2_top', 'c2_botg': 'c2_topg', 'c2_botl': 'c2_topl1', 'c2_botd': 'c2_topd'}
TOP2OUT = {'c2_top': 'c2_out', 'c2_top2': 'c2_out2', 'c2_topd': 'c2_outd', 'c2_top2d': 'c2_out2d', 'c2_topl': 'c2_outl', 'c2_topm': 'c2_outm',
           'c2_topp': 'c2_outb', 'c2_topb': 'c2_outb', 'c2_topf': 'c2_outd', 'c2_rib': 'c2_outr', 'c2_yokel': 'c2_out2l', 'c2_topg': 'c2_outg', 'c2_topl1': 'c2_outl1'}
BOT2OUT = {'c2_bot': 'c2_out', 'c2_botg': 'c2_outg', 'c2_botl': 'c2_outl1', 'c2_botd': 'c2_outd', 'c2_bot2': 'c2_out2'}
OUT_CLOTH = ('c2_top', 'c2_top2', 'c2_topm', 'c2_topp', 'c2_topl', 'c2_topg', 'c2_topl1')

def remap(F, mapping):
    """every part's materials moved by `mapping` (material -> material): the machinery draws in the top's or the bottom's keys"""
    ids = {MAT_ID[a]: MAT_ID[b] for a, b in mapping.items()}
    for p in F.parts:
        old = p.mat
        def f(m, old=old):
            out = old(m) if callable(old) else np.where(m, MAT_ID[old], -1)
            res = out.copy()
            for a, b in ids.items(): res[out == a] = b
            return res
        p.mat = f

def to_under(p, m):
    """an opening: these pixels of the part go back to the base's undershirt (no key of an outer: the top under it shows there)"""
    remat(p, [(m, 'undl')])

def band_line(F, p0, p1, w=1.0):
    return cap_mask(p0, p1, w * 0.5)

def onepiece_outfit(kind='tee', sleeve=0.36, bust=0.6):
    return lambda b: dict(top='c2_top', kind=kind, hem=WAIST, sleeve=sleeve, bust_w=bust, bottom='c2_bot', bot='short')
def outer_outfit(kind='tee', hem=97.0, sleeve=1.0, bust=0.55):
    return lambda b: dict(top='c2_top', kind=kind, hem=hem, sleeve=sleeve, bust_w=bust)

def bodice(F):
    """a one-piece's bodice as the quiet tops: the armpit pulls, her bust at the mid step, the folds side on (no hem band: the skirt's
    waistband is its waist seam)"""
    quiet_front_folds(F); side_hem(F, roll=False)
    if F.fac == 'S': quiet_bust(F)
    if F.side:   # (ruling 2, pale dyes) side on one crease down the back from the shoulder blade, the deep step held: the sleeves' puff
        # hid the chest's fold on him, and a white's pattern step sat on its base's value by moonlight
        tor = part(F, 'torso')[0]
        cr = cap_mask(F.T(53.2, 81.0), F.T(52.2, WAIST - 1.4), 0.5) & tor.mask & quiet_zone(F, 1)
        remat(tor, [(cr & (mat_map(tor) == MAT_ID['c2_top']), 'c2_topd')])

def onepiece_folds(F, ridge='c2_topl'):
    """(batch 4 round 1's fixes, ruling 2 on the one-pieces: in white by moonlight from behind and side on no fold showed on the torso) the
    deep step held, so a white shows them at night (its pattern steps sit on its base's value by moonlight). Call it after the sleeves
    are drawn, so it sees what shows of the torso.
      facing N: two creases from the shoulder blades down toward the waist, the left one with a lit ridge beside it (the sweater's back
        folds), on the main cloth only;
      side on: one crease a px inside the chest's front edge, from under the bust (the pecs on him) down to the waist: the full and the
        puffed sleeves hang over the side's middle and the bodice's back crease lies in the arm's cast facing W, so the front's strip of
        torso in front of the arm is where a fold shows"""
    tor = part(F, 'torso')[0]; nm = pl2x.top_names(F); vis = np.isin(nm, ['torso', 'bust'])
    cloth = lambda p: (mat_map(p) == MAT_ID['c2_top'])
    if F.fac == 'N':
        cx, cdy, lx, dy = _front_geo(F); inside = tor.mask & vis & quiet_zone(F, 1) & (PY < WAIST + dy - 1.0)
        cr = np.zeros((H, W), bool)
        for sg in (-1, 1): cr |= cap_mask((cx + sg * 5.6, 81.0 + cdy), (cx + sg * 4.4, 90.2 + cdy), 0.5)
        rg = cap_mask((cx - 6.8, 81.8 + cdy), (cx - 5.6, 90.2 + cdy), 0.5) & ~ndi.binary_dilation(cr)
        remat(tor, [(cr & inside & cloth(tor), 'c2_topd'), (rg & inside & cloth(tor), ridge)])
    elif F.side:
        busts = part(F, 'bust'); bm = parts_mask(F, lambda n: n == 'bust')
        y0 = (np.nonzero(bm.any(1))[0].max() + 1.0) if bm.any() else 82.6 + F.dy   # (under the bust; him: under the pecs)
        y1 = WAIST + F.dy - 1.0; ln = np.zeros((H, W), bool); sg = 1 if not F.mir else -1   # (W: the front is the screen's left)
        for y in range(int(math.ceil(y0)), int(y1) + 1):
            xs = np.nonzero(vis[y])[0]
            if not len(xs): continue
            xf = xs.min() if not F.mir else xs.max()
            if vis[y, xf + sg] and vis[y, xf + 2 * sg]: ln[y, xf + sg] = True
        lab, n_ = ndi.label(ln, structure=np.ones((3, 3), bool))
        for j in range(1, n_ + 1):
            if (lab == j).sum() < 3: ln[lab == j] = False   # (a piece under 3 px is dropped: a speck)
        for p in [tor] + busts: remat(p, [(ln & p.mask & cloth(p), 'c2_topd')])

def no_waistband(F):
    """(the nightgown, the robe) no seam at the waist: the skirt's waistband rows (a step down) undone"""
    for p in part(F, 'skirt') + part(F, 'torso'):
        if p.pattern is None: continue
        Y = F.PYl if F.side else PY; band = (Y >= WAIST + F.dy - 0.6) & (Y < WAIST + F.dy + 2.0)
        p.pattern = np.where(band & (p.pattern < 0), 0, p.pattern)

def sash(F, y0, rows, mat, knot=True, z=41.6):
    """a band round the waist over the bodice and the skirt's top (its own part, so it lies over the skirt): front and back across the
    torso's width, side on across the body; front on a knot on the wearer's left with two short tails"""
    tor = part(F, 'torso')[0].mask; sk = parts_mask(F, lambda n: n == 'skirt'); Y = F.PYl if F.side else PY
    m = (tor | sk) & (Y >= y0 + F.dy) & (Y < y0 + F.dy + rows)
    if knot and F.fac == 'S':
        cx, cdy, lx, dy = _front_geo(F)
        k = ell_mask(lx + 4.6, y0 + dy + rows * 0.5, 1.8, 1.6) | cap_mask((lx + 4.4, y0 + dy + rows), (lx + 3.6, y0 + dy + rows + 5.0), 0.8) \
            | cap_mask((lx + 5.2, y0 + dy + rows), (lx + 6.4, y0 + dy + rows + 4.2), 0.8)
        m |= k & ~ndi.binary_dilation(tool_mask(F), iterations=2)
    m &= ~front_of(F, z)
    if m.sum() < 4: return None
    return F.add('sash', m, mat, n_ell(*((part(F, 'torso')[0].mask.nonzero()[1].mean() - 3.0, y0 + F.dy)), 14, 3, 0.6), z, contour=2,
                 pattern=np.where(lit_top(m), 1, 0))

def front_mid(F):
    """facing S or N the body's middle column; side on None"""
    if F.side: return None
    return F.rig['J']['neck'][0]

# -- the one-pieces
DRESS = dict(len=14.4, flare=2.4, flare_side=1.6, drop=3.2, flare_front=2.4, kind='knee', hem_out=4.4, hem_torso=True, ridge_mat='c2_botg')   # a
# fit-and-flare to above the knee (round 1's fixes: its flare folds' ridges in the highlight held, as the skirts' lock: on the near-black first pick
# the light step sat on the fill and the dress read as one dark shape at 1x)
def dress_dress(F):
    skirt_dress(F, DRESS); bodice(F)
    fuller_sleeves(F, grow=1.0, upto=0.30)   # puffed short sleeves
    if not F.side and F.fac == 'S':
        cx, cdy, lx, dy = _front_geo(F); tor = part(F, 'torso')[0]
        addpat(tor, np.where(ell_mask(cx, 76.6 + cdy, 4.2, 2.0) & tor.mask & (PY >= 75.0 + cdy), -1, 0))   # a soft scoop's shadow
    dress_lines(F)
    onepiece_folds(F, ridge='c2_topg'); remap(F, BOT2TOP); skin_seams(F, cloth=OUT_CLOTH)

def dress_lines(F):
    """(round 1's fixes, the coordinator: "the dress's form is weak at 1x; carry it with held lines in the highlight step, as the skirts")
    each a 1 px line in the highlight held, where it names the garment: the waist seam's lit lip (the skirt's row under its seam line,
    across), each puffed sleeve's lit top (the row under its top outline), and facing S the bodice's lit drape down the lit side from the
    armpit to the waist (on her under the bust). A piece a part in front cuts under 3 px is dropped (keep_shown)"""
    tor = part(F, 'torso')[0]; nm = pl2x.top_names(F); K3 = np.array([[1, 1, 1]], bool)
    second = lambda m: m & shift(m, 0, 1) & ~shift(m, 0, 2)   # (the row under a part's top row, which the renderer outlines)
    for p in part(F, 'skirt'):
        Y = F.PYl if F.side else PY
        lip = second(p.mask) & (Y < WAIST + F.dy + 3.0) & ndi.binary_erosion(p.mask, structure=K3, iterations=2) & (nm == 'skirt')
        remat(p, [(keep_shown(lip, front_of(F, p.z)), 'c2_botg')])
    for p in F.parts:
        if not (p.name.startswith('arm') and hasattr(p, 'bones')) or p.name.startswith('armside'): continue
        if F.side and p.name.endswith('far'): continue
        top = second(p.mask) & (mat_map(p) == MAT_ID['c2_top']) & ndi.binary_erosion(p.mask, structure=K3) & (nm == p.name)
        remat(p, [(keep_shown(top, front_of(F, p.z)), 'c2_topg')])
    if F.fac == 'S':
        cx, cdy, lx, dy = _front_geo(F); bm = parts_mask(F, lambda n: n == 'bust')
        y0 = (np.nonzero(bm.any(1))[0].max() + 1.0) if bm.any() else 83.4 + cdy
        dr = row_line((cx - 7.6, y0), (cx - 4.8, WAIST + dy - 1.6)) & tor.mask & (nm == 'torso') & quiet_zone(F, 1) & (mat_map(tor) == MAT_ID['c2_top'])
        remat(tor, [(keep_shown(dr, front_of(F, tor.z)), 'c2_topg')])

NIGHTGOWN = dict(LONG_SKIRT, len=23.4, hem_out=3.0, hem_flare=3.4, drop=2.8, flare_front=2.0, kind='long', hem_min=20.0, hem_torso=True)
def nightgown_dress(F):
    skirt_dress(F, NIGHTGOWN); bodice(F); no_waistband(F)
    fuller_sleeves(F, grow=0.9, cuff=3.0); rib_cuffs(F, 3.0)   # full sleeves gathered at the wrists
    neck_roll(F, tool_yield(F, YIELD_Z))   # a high gathered collar
    onepiece_folds(F); hair_rim(F); remap(F, BOT2TOP); skin_seams(F, cloth=OUT_CLOTH)

ROBE_SLEEVE = (1.0, 2.4, 1.2)   # (grow, bell, over): the robe's wide sleeves
ROBE = dict(len=19.6, flare=1.8, flare_side=1.2, drop=2.6, flare_front=1.8, kind='long', hem_out=2.6, hem_flare=1.8, hem_min=19.0, hem_torso=True)
def robe_dress(F):
    skirt_dress(F, ROBE); bodice(F); no_waistband(F)
    fuller_sleeves(F, grow=ROBE_SLEEVE[0], upto=1.0, bell=ROBE_SLEEVE[1], over=ROBE_SLEEVE[2])   # wide sleeves (round 1's lock: the critic found
    # them missing from the outline at grow 1.6; now they widen from the elbow to an open bell past the wrist, the robe's own outline)
    cuff_band(F, 'c2_top2', 2.2, reach=8.0)
    tor = part(F, 'torso')[0]
    if F.fac == 'S':   # the wrap: the front's edge, trimmed in the second colour, from the left of the neck down to the right hip
        cx, cdy, lx, dy = _front_geo(F)
        edge = cap_mask((cx - 2.6, 74.6 + cdy), (lx + 5.4, WAIST + dy), 1.1) | cap_mask((lx + 5.4, WAIST + dy), (lx + 5.6, 140.0), 1.1)
        rgt = cap_mask((cx - 1.4, 74.8 + cdy), (lx + 6.6, WAIST + dy), 0.5) | cap_mask((lx + 6.6, WAIST + dy), (lx + 6.8, 140.0), 0.5)
        for p in part(F, 'torso') + part(F, 'bust') + part(F, 'skirt'):
            remat(p, [(edge & quiet_zone(F, 1), 'c2_top2'), (rgt & ~edge & quiet_zone(F, 1), 'c2_topd')])
        collar = cap_mask((cx + 2.6, 74.6 + cdy), (cx + 0.6, 80.0 + cdy), 1.0)   # the collar's far side
        remat(tor, [(collar & tor.mask & quiet_zone(F, 1), 'c2_top2')])
    elif F.fac == 'N':
        cx, cdy, lx, dy = _front_geo(F)
        nape_band(F, cx, cdy, mat='c2_top2', yld=tool_yield(F, YIELD_Z), h=2.8)   # the collar standing at the nape (its own part, lit along its top)
    else:   # side on: the front edge down the chest and the skirt's front
        for p in part(F, 'torso') + part(F, 'skirt'):
            X, Y = local_xy(F); fe = p.mask & ~shift(p.mask, 1 if not F.mir else -1, 0)
            remat(p, [(fe & (Y > 78 + F.dy) & quiet_zone(F, 1), 'c2_top2')])   # (round 1's fixes: side on, local Y is the screen's row with the
            # bob in it, so every row here rides F.dy, as style2x's PYl rules do; a fixed row moved 1 px against the torso on the walk: drift)
    onepiece_folds(F); sash(F, WAIST - 0.8, 2.4, 'c2_top2')
    hair_rim(F, 'c2_top2', collar='c2_top2g'); ring_second(F); remap(F, BOT2TOP); skin_seams(F, cloth=OUT_CLOTH)   # (the lock: from behind its gold
    # collar's top edge in the gold's highlight; in the robe's own near-black highlight the back sat on the hair's value at 1x)   # (the robe's raised sleeves edged in
    # its trim's colour: dark enough to clear the shaded skin from behind, its own highlight sat on the hair's value)

def ring_second(F, mat2='c2_top2', mat='c2_top'):
    """(batch 4, the night's band rule) wherever the second colour meets skin, its pixel beside the skin turns the main colour: a ring
    that parts the band from the skin (a raglan's lesson), so a blouse's or a trim's pale or bright second colour never borders the skin
    (skin_seams then draws that ring as the seam)"""
    order = sorted(F.parts, key=lambda p: p.z); pid = np.zeros((H, W), int); mt = np.full((H, W), -1)
    for k, p in enumerate(order):
        if not p.mask.any(): continue
        mm = p.mat(p.mask) if callable(p.mat) else np.where(p.mask, MAT_ID[p.mat], -1); sel = p.mask & (mm >= 0); pid[sel] = k + 1; mt[sel] = mm[sel]
    sk = mt == MAT_ID['s2_skin']; ring = np.isin(mt, [MAT_ID[mat2], MAT_ID['c2_top2g']]) & ndi.binary_dilation(sk, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool))   # (and
    # the second colour's held highlight: the robe's gold collar edge from behind touched the nape)
    for k, p in enumerate(order):
        own = ring & (pid == k + 1)
        if own.any(): remat(p, [(own, mat)])

PIN_BACK = 8.6   # (round 1's fixes) the pinafore's back panel, rows up from the waist
PINAFORE = dict(len=16.6, flare=1.6, flare_side=1.0, drop=2.4, flare_front=1.6, kind='pleated', hem_out=2.4, notch=0, hem_torso=True)
def pinafore_dress(F):
    skirt_dress(F, PINAFORE); bodice(F)
    fuller_sleeves(F, grow=0.9, upto=0.32); sleeves_to(F, 'c2_top2')   # the blouse under it: its short puffed sleeves, its collar
    tor = part(F, 'torso')[0]; busts = part(F, 'bust')
    if not F.side:
        cx, cdy, lx, dy = _front_geo(F); back = F.fac == 'N'
        if not back:   # the bib to the waist, its straps up over the shoulders; the blouse above and beside it
            bib = poly_mask([(cx - 5.6, 82.0 + cdy), (cx + 5.6, 82.0 + cdy), (lx + 6.4, WAIST + dy + 1), (lx - 6.4, WAIST + dy + 1)])
            straps = cap_mask((cx - 5.0, 82.4 + cdy), (cx - 6.6, 74.0 + cdy), 1.2) | cap_mask((cx + 5.0, 82.4 + cdy), (cx + 6.6, 74.0 + cdy), 1.2)
        else:   # from behind the straps cross on the back to a back panel (round 1's fixes: it rises PIN_BACK rows from the waist, with a
            # dart under each strap's end; at 3 rows the back's main cloth was the straps alone, and in white by moonlight no fold showed)
            bib = (PY >= WAIST + dy - PIN_BACK)
            straps = cap_mask((cx - 6.6, 74.0 + cdy), (lx + 4.0, WAIST + dy - PIN_BACK + 1.0), 1.2) | cap_mask((cx + 6.6, 74.0 + cdy), (lx - 4.0, WAIST + dy - PIN_BACK + 1.0), 1.2)
        blouse = ~(bib | straps) & (PY < WAIST + dy + 1)
        for p in [tor] + busts: remat(p, [(blouse & p.mask, 'c2_top2')])
        edge = (bib | straps) & ~ndi.binary_erosion(bib | straps, structure=np.ones((3, 3), bool)) & (PY < WAIST + dy)
        for p in [tor] + busts: remat(p, [(edge & ~blouse & p.mask & quiet_zone(F, 1), 'c2_topd')])
        if not back: collar_points(F, cx, cdy, s=0.9, mat='c2_top2', yld=tool_yield(F, YIELD_Z), rnd=True)
        else:
            nape_band(F, cx, cdy, mat='c2_top2', yld=tool_yield(F, YIELD_Z))
            dt = np.zeros((H, W), bool)
            for sg in (-1, 1): dt |= cap_mask((lx + sg * 3.4, WAIST + dy - PIN_BACK + 2.2), (lx + sg * 2.8, WAIST + dy - 1.6), 0.5)
            for p in [tor] + busts: remat(p, [(dt & p.mask & ~blouse & quiet_zone(F, 1), 'c2_topd')])
    else:   # side on: the bib's edge down the chest's front, the strap over the shoulder, the blouse behind them
        X, Y = local_xy(F)
        bib = (X < 47.6) & (Y >= 82.0 + F.dy) | (Y >= WAIST + F.dy - 0.4)
        strap = cap_mask(F.T(47.0, 82.0), F.T(48.6, 74.0), 1.2)
        for p in [tor] + busts: remat(p, [(~(bib | strap) & p.mask, 'c2_top2')])
        side_collar(F, mat='c2_top2', yld=tool_yield(F, YIELD_Z), low=True)
    onepiece_folds(F); ring_second(F); remap(F, BOT2TOP); skin_seams(F, cloth=OUT_CLOTH + ('c2_top2',))

# -- the outers (drawn as tops over the base, then moved to the outer's keys)
def open_front(F, w0, w1, y0, y1=None):
    """the front left open between the edges: w0 px either side of the middle at y0, w1 at the hem (facing S)"""
    if F.fac != 'S': return np.zeros((H, W), bool)
    cx, cdy, lx, dy = _front_geo(F); y1 = (F.o['hem'] + F.dy + F.lag[2]) if y1 is None else y1
    return poly_mask([(cx - w0, y0 + cdy), (cx + w0, y0 + cdy), (lx + w1, y1 + 1.0), (lx - w1, y1 + 1.0)])

def edge_lit(F, hole, mat='c2_topl'):
    """the cloth's edge along an opening, lit (a front edge, a button band), one px"""
    for p in part(F, 'torso') + part(F, 'bust'):
        e = p.mask & ~hole & ndi.binary_dilation(hole, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)) & quiet_zone(F, 1)
        remat(p, [(e, mat)])

def opening(F, hole, lit=True):
    if not hole.any(): return
    if lit: edge_lit(F, hole)
    for p in part(F, 'torso') + part(F, 'bust') + part(F, 'skirt'): to_under(p, hole & p.mask)

def button_col(F, x, ys, mat='c2_met'):
    for y in ys: stud(F, x, y, mat)

def coat_skirt(F, cfg):
    """a coat's skirt below the waist: the skirt machinery (its cover keeps the base's shorts under cloth), the legs left to the base"""
    hold = {p.name: (p.mat, p.pattern) for p in F.parts if p.name.startswith('leg')}
    skirt_dress(F, cfg)
    for p in F.parts:   # (the legs as the base draws them: a coat does not bare them, and its layer carries no skin)
        if p.name in hold: p.mat, p.pattern = hold[p.name]

RIM_RAISED = True
def hair_rim(F, mat='c2_topg', collar='c2_topg'):
    """(batch 4, the night's hair rule) facing N, where a sleeve rises beside the head (the wind-ups) or a collar meets the nape, a lit edge
    along it: one px inside the sleeve's outline above the neck, and a collar's top row, in the highlight held (on a dark cloth the light
    step sits about 0.03 over the fill by moonlight). No mid or dark cloth clears the default hair by 0.08, so the contact passes lit
    (ruling: 60% of it or more)"""
    if F.fac != 'N': return
    ny = F.rig['J']['neck'][1]; K = np.ones((3, 3), bool)
    for p in F.parts:
        if p.name.startswith('arm') and hasattr(p, 'bones') and not p.name.startswith('armside'):
            if RIM_RAISED and p.bones[1][1] >= p.bones[0][1]: continue   # (round 1's fixes: only a RAISED sleeve, its elbow over its shoulder,
            # rises beside the head; on a hanging arm the rim lay on the shoulder caps, which never touch the hair, and the robe's gold read as
            # two shoulder arcs from behind)
            e1 = ndi.binary_erosion(p.mask, structure=K); rim = e1 & ~ndi.binary_erosion(e1, structure=K, iterations=2) & (PY < ny + 5.0)   # (2 px:
            # one left half a wide sleeve's contact unlit)
            remat(p, [(rim & (mat_map(p) == MAT_ID['c2_top']), mat)])
        elif p.name in ('neck_roll', 'shirt_collar', 'hood'):
            remat(p, [(lit_top(p.mask), collar)])   # (collar: the lit edge's material; the robe's gold band takes the gold's own highlight)

def finish_outer(F, extra_cloth=()):
    hair_rim(F); skin_seams(F, cloth=OUT_CLOTH + tuple(extra_cloth)); remap(F, BOT2OUT); remap(F, TOP2OUT)

def jacket_dress(F):   # a bomber: the body bloused over a rib waistband, rib cuffs, a big collar, a zip
    quiet_top(F, rib=None); blouson(F, 3, g=1, rows_over=1, top=84.0); rib_hem(F, 3)
    fuller_sleeves(F, grow=0.7, cuff=3.0); rib_cuffs(F, 3.0)
    cx = front_mid(F); yl = tool_yield(F, YIELD_Z)
    if F.fac == 'S':
        cdy = _front_geo(F)[1]; collar_points(F, cx, cdy, s=1.3, yld=yl)
        z = cap_mask((cx + 0.4, 80.0 + cdy), (_front_geo(F)[2] + 0.4, F.o['hem'] + F.dy - 1.0), 0.5)
        for p in part(F, 'torso') + part(F, 'bust'): remat(p, [(z & p.mask & quiet_zone(F, 1), 'c2_topd')])
    elif F.fac == 'N': nape_band(F, cx, _front_geo(F)[1], yld=yl, h=2.6)
    else: side_collar(F, yld=yl)
    finish_outer(F, ('c2_rib',))

CARD_RIB = 4.0
CARD_HEM = 103.0   # (the lock polish) hip length, past the seat: the torso's foot is 100.4, so the body is carried down to it (torso_down)
CARD_V = (5.0, 75.0, 89.6)   # (the lock polish) the V: half its width at the neckline, the neckline's row, the row of its point
def torso_down(F, hem):
    """(the cardigan's lock polish) the torso carried straight down past its foot (100.4) to `hem` (screen rows with the bob and the hem's
    lag): across the span of its last rows, the shorts' fork between the legs filled; never over an arm or a hand behind the body, clear of
    the tools"""
    tor = part(F, 'torso')[0]; m = tor.mask; ys = np.nonzero(m.any(1))[0]
    if not len(ys): return
    yb = int(ys.max()); xs = np.nonzero(m[yb - 1:yb + 1].any(0))[0]
    new = np.zeros((H, W), bool); new[int(98 + F.dy):int(round(hem)), xs.min():xs.max() + 1] = True
    behind = np.zeros((H, W), bool)
    for q in F.parts:
        if (q.name.startswith('arm') or q.name.startswith('hand')) and q.z <= tor.z: behind |= q.mask
    new &= ~m & ~behind & ~tool_clear(F)
    grow_part(tor, new)

def cardigan_dress(F):   # (round 2: its own outline and texture) a knit cardigan: baggy sleeves gathered into rib cuffs, a knit of vertical ribs
    # down the body, a lit 2 px button band, buttons on the left.
    # (the lock polish, the critic: from behind and side on round 2 matched the shipped bomber, its width, its blousing over a hip rib and nearly
    # its red) its own outline: hip length (CARD_HEM, past the seat, against the bomber's 98.4), hanging straight to a flush rib (no blousing),
    # and in front a deep V-neck (CARD_V) whose fronts meet at its point and button down the middle; first pick a moss (DEF)
    torso_down(F, CARD_HEM + F.dy + F.lag[2])
    fuller_sleeves(F, grow=1.1, cuff=3.4)
    quiet_front_folds(F); side_hem(F, roll=False)
    rib_hem(F, CARD_RIB); rib_cuffs(F, 3.4); rib_cuff_mat(F, 3.4)
    tor = part(F, 'torso')[0]; X, Y = local_xy(F); hem = F.o['hem'] + F.dy + F.lag[2]
    x0_ = F.X(F.rig['J']['neck'][0]) if F.side else F.rig['J']['neck'][0]; y0 = (F.dy if F.side else _front_geo(F)[1])
    knit = tor.mask & (((np.floor(PX - x0_).astype(int)) % 3) == 0) & (Y >= 81.0 + y0) & (Y < hem - CARD_RIB - 1.0) & quiet_zone(F, 1) & (mat_map(tor) == MAT_ID['c2_top'])
    remat(tor, [(knit, 'c2_rib')]); addpat(tor, np.where(knit, -1, 0))   # (vertical knit ribs, 1 px every 3, locked to the neck's column, in the
    # knit rib's own material: as pattern steps on the shaded cloth the renderer's cluster melt flipped them as the arm's shadow moved: drift)
    if F.fac == 'N': nape_band(F, front_mid(F), _front_geo(F)[1], yld=tool_yield(F, YIELD_Z), h=2.4)   # the back neckline's rib
    if F.fac == 'S':
        cx, cdy, lx, dy = _front_geo(F); hw, yn, yp = CARD_V
        hole = poly_mask([(cx - hw, yn + cdy), (cx + hw, yn + cdy), (cx + 0.5, yp + cdy), (cx - 0.5, yp + cdy)])
        opening(F, hole, lit=False)
        # the button band: 2 px lit round the V's edges and down the middle from its point to the rib, its right edge a deep line (the
        # left front lies over the right)
        xm = cx + (lx - cx) * np.clip((PY - (yp + cdy)) / max(1.0, hem - (yp + cdy)), 0, 1)   # (the middle from the chest's to the hips': the sway)
        band = (ndi.binary_dilation(hole, structure=np.array([[1, 1, 1, 1, 1]], bool)) & ~hole) | \
               ((PX >= xm - 1.5) & (PX < xm + 0.5) & (PY >= yp + cdy - 0.5) & (PY < hem - CARD_RIB))
        edge = (PX >= xm + 0.5) & (PX < xm + 1.5) & (PY >= yp + cdy) & (PY < hem - CARD_RIB)
        for p in part(F, 'torso') + part(F, 'bust'):
            remat(p, [(band & p.mask & quiet_zone(F, 1) & (mat_map(p) != MAT_ID['undl']), 'c2_topl'),
                      (edge & p.mask & quiet_zone(F, 1) & (mat_map(p) != MAT_ID['undl']), 'c2_topd')])
        for y in (yp + 1.6, yp + 5.4, yp + 9.2): stud(F, int(round(cx - 1.0)), y + cdy, 'c2_topd')
    finish_outer(F, ('c2_rib',))

LONGCOAT = dict(len=15.4, flare=1.0, flare_side=0.6, drop=0.0, flare_front=0.0, kind='long', hem_out=1.2, hem_flare=0.6, hem_min=16.0, straight=True)   # (round 2:
# a straight overcoat, against the robe's, the trench's and the raincoat's A-lines)
# (the lock polish, the critic's first fix: drawn almost to the shoe top, though the spec says mid-calf) len 15.4 (was 19.4): 4-6 rows of
# the trousers show over the shoes in every facing, the hem 2+ rows over the robe's, the trench's and the raincoat's; side on `straight`
# (straight_coat_line: the front hangs from the bust, no waist pinch; no drop, no back-row kick at the hem)
def straight_coat_line(F):
    """side on, the straight coat's lines (screen x, edges as poly_mask takes them): the front's x at the chest's front-most point (her
    bust; his chest) and its row, and the back's x at the seat. W's front is the screen's left, E's the right"""
    dy = F.dy; body = parts_mask(F, lambda n: n in ('torso', 'bust')); tor = part(F, 'torso')[0].mask
    best = None
    for y in range(int(78 + dy), int(WAIST + dy) + 1):
        xs = np.nonzero(body[y])[0]
        if not len(xs): continue
        x = (xs.min() if not F.mir else xs.max() + 1)
        if best is None or (x < best[0] if not F.mir else x > best[0]) or x == best[0]: best = (x, y)
    xb = None
    for y in range(int(WAIST + dy - 2), int(WAIST + dy + 5)):
        xs = np.nonzero(tor[y])[0]
        if not len(xs): continue
        x = (xs.max() + 1 if not F.mir else xs.min())
        xb = x if xb is None else (max(xb, x) if not F.mir else min(xb, x))
    if best is None: best = (F.T(44.6, WAIST)[0], WAIST + dy)
    if xb is None: xb = F.T(52.0, WAIST)[0]
    return float(best[0]), float(best[1]), float(xb)

def coat_front_fill(F):
    """side on (the straight long coat), the coat's front hangs straight down from the bust: the torso grown forward to that line under the
    bust, down to the waist (where the skirt's front starts on the same line); never over an arm or a hand behind the body, and clear of the
    tools"""
    if not F.side or not hasattr(F, '_coat_front'): return
    xf, yf, xfb, yb = F._coat_front; tor = part(F, 'torso')[0]
    behind = np.zeros((H, W), bool)
    for q in F.parts:
        if (q.name.startswith('arm') or q.name.startswith('hand')) and q.z <= tor.z: behind |= q.mask
    new = np.zeros((H, W), bool); y1 = int(WAIST + F.dy)
    for y in range(int(yf) + 1, y1 + 1):
        xs = np.nonzero(tor.mask[y])[0]
        if not len(xs): continue
        if not F.mir: new[y, int(xf):xs.min()] = True
        else: new[y, xs.max() + 1:int(xf)] = True
    new &= ~behind & ~tool_clear(F) & ~tor.mask
    grow_part(tor, new)

def wedge_round(F, p, xo):
    """(the lock polish, the torn-flap lesson) the long coat's split at the stride (and the vent from behind), each panel's hem as one smooth
    edge: a lone low tooth of 1-2 columns (the lowest point over the forward leg) raised to its neighbours' level, the hem never dropping
    toward the opening from the leg's column, and the corner beside the opening rounded (that column a row shorter than the one outside
    it: a square step read as a torn flap). The rows it takes go to the opening (the trousers show there). xo: the opening's middle"""
    cloth = p.mask & (mat_map(p) != MAT_ID['undl']); bot = np.full(W, -1)
    for x in range(W):
        ys = np.nonzero(cloth[:, x])[0]
        if len(ys): bot[x] = ys.max()
    xc = int(math.floor(xo)); near = [bot[x] for x in list(range(xc - 6, xc - 2)) + list(range(xc + 3, xc + 7)) if 0 <= x < W and bot[x] >= 0]
    if not near: return
    yr = int(np.median(near)) - 1   # (a row just over the panels' hem beside the opening)
    il = ir = None
    for x in range(xc, max(-1, xc - 6), -1):
        if 0 <= x < W and cloth[yr, x]: il = x; break
    for x in range(xc, min(W, xc + 7)):
        if cloth[yr, x]: ir = x; break
    if il is None or ir is None or ir - il < 2: return
    nb = bot.copy(); xl, xr = (int(round(v)) for v in getattr(F, '_hem_tx', (il - 4, ir + 4)))
    for lo_, hi_ in ((0, il), (ir, W - 1)):   # a lone low tooth (1-2 columns lower than both sides) raised to the lower side's level
        for x in range(lo_ + 1, hi_):
            for wd in (1, 2):
                if x + wd > hi_ or nb[x - 1] < 0 or nb[x + wd] < 0: continue
                run = nb[x:x + wd]
                if (run >= 0).all() and run.min() > max(nb[x - 1], nb[x + wd]): nb[x:x + wd] = max(nb[x - 1], nb[x + wd])
    for x in range(max(1, min(xl, il)), il + 1):   # (the left panel, toward the opening)
        if nb[x] >= 0 and nb[x - 1] >= 0: nb[x] = min(nb[x], nb[x - 1])
    for x in range(min(W - 2, max(xr, ir)), ir - 1, -1):   # (the right panel)
        if nb[x] >= 0 and nb[x + 1] >= 0: nb[x] = min(nb[x], nb[x + 1])
    for xi, xn in ((il, il - 1), (ir, ir + 1)):   # each panel's column beside the opening a row shorter than the one outside it
        if 0 <= xi < W and 0 <= xn < W and nb[xi] >= 0 and nb[xn] >= 0 and nb[xi] >= nb[xn]: nb[xi] = nb[xn] - 1
    cut = np.zeros((H, W), bool)
    for x in range(W):
        if 0 <= nb[x] < bot[x]: cut[nb[x] + 1:bot[x] + 1, x] = True
    to_under(p, cut & cloth)
def lapels(F, cx, cdy, yld):
    """notched lapels: each a collar piece over a lapel with the notch between them, from the neck's side down to a V at the chest; the V
    between them open (the top shows)"""
    tor = part(F, 'torso')[0]
    v = poly_mask([(cx - 1.0, 85.4 + cdy), (cx - 2.6, 74.4 + cdy), (cx + 2.6, 74.4 + cdy), (cx + 1.0, 85.4 + cdy)]); opening(F, v & tor.mask, lit=False)
    for sg in (-1, 1):
        m = poly_mask([(cx + sg * 2.6, 74.2 + cdy), (cx + sg * 6.8, 73.8 + cdy), (cx + sg * 7.4, 76.2 + cdy), (cx + sg * 6.0, 76.8 + cdy),
                       (cx + sg * 8.6, 78.0 + cdy), (cx + sg * 1.2, 85.4 + cdy)]) & ~yld & ndi.binary_dilation(tor.mask, iterations=1)
        pat = np.where(lit_top(m), 1, 0)
        F.add('shirt_collar', m, mat_split([(m & ~shift(m, sg, 0) & ~lit_top(m), 'c2_topd')], 'c2_top'), n_ell(cx + sg * 4.6 - 1.0, 78.0 + cdy, 6.0, 7.0, 0.4), 42.5, contour=2, pattern=pat)
def longcoat_dress(F):   # (round 2, BLOCKING: it read as the robe or a dress) a straight overcoat to mid-calf: notched lapels and one row of
    # buttons, the front's opening down the skirt that splits at the walk, a back vent, straight sleeves with turned-back cuffs
    coat_skirt(F, LONGCOAT); quiet_front_folds(F); side_hem(F, roll=False)
    coat_front_fill(F)   # (the lock polish: side on the front hangs straight from the bust, no waist pinch)
    fuller_sleeves(F, grow=0.7, upto=1.0); cuff_band(F, 'c2_topl', 2.6)   # (the cuff lit, turned back: against the robe's bells)
    yl = tool_yield(F, YIELD_Z); J = F.rig['J']
    stride = abs(J['knee_L'][1] - J['knee_R'][1]) + abs(J['ank_L'][1] - J['ank_R'][1]) if not F.side else 0.0
    w = min(2.6, stride * 0.35)   # (how far the two fronts part at the hem: front and back the stride shows as height)
    if F.fac == 'S':
        cx, cdy, lx, dy = _front_geo(F); lapels(F, cx, cdy, yl)
        ln = row_line((cx + 0.6, 85.4 + cdy), (lx + 0.6, 140.0)); lit = shift(ln, -1, 0) & ~ln
        for p in part(F, 'torso') + part(F, 'bust') + part(F, 'skirt'): remat(p, [(ln & p.mask & quiet_zone(F, 1), 'c2_topd'), (lit & p.mask & quiet_zone(F, 1), 'c2_topl')])
        for y in (87.0, 91.4, 95.8): stud(F, int(round(cx - 1.4)), y + cdy, 'c2_topl')
    elif F.fac == 'N':
        cx, cdy, lx, dy = _front_geo(F); nape_band(F, cx, cdy, yld=yl, h=2.8)
        ln = row_line((lx, WAIST + dy + 4.0), (lx, 140.0))   # the back vent from the seat down
        for p in part(F, 'skirt'): remat(p, [(ln & p.mask & quiet_zone(F, 1), 'c2_topd')])
    else: side_collar(F, yld=yl)
    if not F.side and w >= 0.8:   # the hem splits at the walk: a wedge up from the hem along the opening (the vent from behind), the trousers in it
        cx, cdy, lx, dy = _front_geo(F); xo = (lx + 0.6) if F.fac == 'S' else lx
        for p in part(F, 'skirt'):
            ys = np.nonzero(p.mask.any(1))[0]
            if not len(ys): continue
            yb = ys.max() + 1.0; wp = poly_mask([(xo, yb - 6.0 * w), (xo + w, yb), (xo - w, yb)]); wedge = wp & p.mask & ~front_of(F, p.z)
            mm0 = mat_map(p); to_under(p, wedge)
            wedge_round(F, p, xo)   # (the lock polish: no stepped corner at the split)
            # (and boot_hem again on what is left: the split and the rounding opened the 1-row slivers over a tall boot's top that the skirt had
            # closed, boot-gap at the hoe's hit facing S) the cloth put back where the hem must meet a boot's top
            cl = p.mask & (mat_map(p) != MAT_ID['undl']); back = boot_hem(F, cl) & ~cl & p.mask & (mm0 != MAT_ID['undl']) & (mm0 >= 0)
            if back.any(): remat(p, [(back & (mm0 == mid), MAT_NAME[mid]) for mid in np.unique(mm0[back])])
    finish_outer(F)

def vest_dress(F):   # sleeveless, a deep V, a pointed front hem, buttons
    quiet_top(F)
    tor = part(F, 'torso')[0]
    if F.fac == 'S':
        cx, cdy, lx, dy = _front_geo(F)
        v = poly_mask([(cx - 4.4, 74.0 + cdy), (cx + 4.4, 74.0 + cdy), (cx, 87.0 + cdy)]); opening(F, v)
        for y in (88.0, 91.0, 94.0): stud(F, int(round(cx)), y + cdy, 'c2_topl')
    finish_outer(F)
def vest_outfit(b): return dict(top='c2_top', kind='crop', hem=97.4, sleeve=-0.6, bust_w=0.6)

OPEN_TAIL = (3.0, 0.6)   # (round 2) px each front panel's tail dips under the hem at its middle, and rises at the side seam
def openshirt_dress(F):   # (round 2: its own outline) an unbuttoned shirt over the top: its collar points, the fronts hanging open with curved
    # shirttails past the tee's hem, the sleeves rolled to just under the elbow in a thick lit roll (the forearm under it shows the top's sleeve or
    # the arm)
    quiet_top(F)
    tor = part(F, 'torso')[0]; X, Y = local_xy(F); hem = F.o['hem'] + F.dy + F.lag[2]; low, high = OPEN_TAIL; mm = mat_map(tor)
    if not F.side:   # the two tails: each front (and the back's halves) dips at its own middle, the hem rising at the side seams and the middle
        xm = F.rig['J']['pelvis'][0]; half = TAIL_HALF[F.body][0] * 0.5
        u = np.clip(np.abs(np.abs(X - xm) - half) / half, 0, 1)
    else:
        xm = TAIL_SIDE[F.body] + F.hb; u = np.clip(np.abs(X - xm) / TAIL_HALF[F.body][1], 0, 1)
    hc = hem + low - (low + high) * u ** 2
    remat(tor, [(tor.mask & (Y >= hc) & (Y < hem) & (mm == MAT_ID['c2_top']), 'undl'),
                (tor.mask & (Y < hc) & (Y >= hem) & (mm != MAT_ID['c2_top']), 'c2_top')])
    remat(tor, [(tor.mask & (Y >= hc - 1.0) & (Y < hc) & (mat_map(tor) == MAT_ID['c2_top']), 'c2_topd')])
    for p in F.parts:   # the rolled sleeve: the roll a thick band at the sleeve's end, lit along its top, deep under
        if not (p.name.startswith('arm') and hasattr(p, 'bones')) or p.name.startswith('armside'): continue
        S0, E0, W0, hc_ = p.bones; m = p.mask & (mat_map(p) == MAT_ID['c2_top'])
        if not m.any(): continue
        t = seg_param(S0, W0)[0]; tm = float(t[m].max()); roll = m & (t >= tm - 0.16)
        remat(p, [(roll & ndi.binary_erosion(p.mask, structure=np.ones((3, 3), bool)), 'c2_topl')])
    if F.fac == 'S':
        hole = open_front(F, 2.2, 5.2, 77.0, y1=hem + low + 1.0); opening(F, hole)
        cx, cdy, lx, dy = _front_geo(F); collar_points(F, cx, cdy, s=1.15, yld=tool_yield(F, YIELD_Z))
    elif F.fac == 'N': nape_band(F, front_mid(F), _front_geo(F)[1], yld=tool_yield(F, YIELD_Z))
    else: side_collar(F, yld=tool_yield(F, YIELD_Z))
    finish_outer(F)

def overalls_outfit(b): return dict(top='undl', kind='tee', hem=WAIST, sleeve=0.36, bottom='c2_bot', bot='long')
def overalls_dress(F):   # a bib and straps over the top, the trousers' legs, buckles at the strap ends
    trousers_dress(F, crease=False)
    tor = part(F, 'torso')[0]
    if not F.side:
        cx, cdy, lx, dy = _front_geo(F); back = F.fac == 'N'
        if not back:
            bib = poly_mask([(cx - 5.4, 81.4 + cdy), (cx + 5.4, 81.4 + cdy), (lx + 6.0, WAIST + dy + 1), (lx - 6.0, WAIST + dy + 1)])
            straps = cap_mask((cx - 4.8, 82.0 + cdy), (cx - 6.8, 73.6 + cdy), 1.1) | cap_mask((cx + 4.8, 82.0 + cdy), (cx + 6.8, 73.6 + cdy), 1.1)
            pocket = poly_mask([(cx - 2.6, 84.6 + cdy), (cx + 2.6, 84.6 + cdy), (cx + 2.4, 89.0 + cdy), (cx - 2.4, 89.0 + cdy)])
        else:
            bib = poly_mask([(lx - 5.0, WAIST + dy - 4.0), (lx + 5.0, WAIST + dy - 4.0), (lx + 6.0, WAIST + dy + 1), (lx - 6.0, WAIST + dy + 1)])
            straps = cap_mask((cx - 6.6, 73.6 + cdy), (lx + 3.2, WAIST + dy - 3.0), 1.1) | cap_mask((cx + 6.6, 73.6 + cdy), (lx - 3.2, WAIST + dy - 3.0), 1.1)
            pocket = np.zeros((H, W), bool)
        cloth = (bib | straps) & tor.mask & (PY < WAIST + dy + 1)
        remat(tor, [(cloth, 'c2_bot')])
        for p in part(F, 'bust'): remat(p, [((bib | straps) & p.mask, 'c2_bot')])
        e = (bib | straps) & ~ndi.binary_erosion(bib | straps, structure=np.ones((3, 3), bool))
        for p in [tor] + part(F, 'bust'): remat(p, [(e & p.mask & quiet_zone(F, 1) & (PY < WAIST + dy), 'c2_botd'), (pocket & p.mask & lit_top(pocket), 'c2_botl')])
        if not back:
            for sg in (-1, 1): stud(F, int(round(cx + sg * 5.0)), 81.6 + cdy, 'c2_botl')
    else:
        X, Y = local_xy(F)
        bib = (X < 47.0) & (Y >= 81.4 + F.dy) & (Y < WAIST + F.dy + 1)
        strap = cap_mask(F.T(46.4, 81.6), F.T(49.0, 73.6), 1.1)
        for p in [tor] + part(F, 'bust'): remat(p, [((bib | strap) & p.mask & (F.PYl < WAIST + F.dy + 1), 'c2_bot')])
    remap(F, BOT2OUT); remap(F, TOP2OUT)

def barncoat_dress(F):   # boxy to the hips, a corduroy collar in the second colour, patch pockets with flaps, cuffs
    quiet_top(F); fuller_sleeves(F, grow=0.8, upto=1.0); cuff_band(F, 'c2_topd', 2.0)
    tor = part(F, 'torso')[0]; X, Y = local_xy(F); hem = F.o['hem'] + F.dy + F.lag[2]
    yl = tool_clear(F); behind = np.zeros((H, W), bool)
    for q in F.parts:
        if (q.name.startswith('arm') or q.name.startswith('hand')) and q.z <= tor.z: behind |= q.mask
    box = ndi.binary_dilation(tor.mask & (Y >= 86.0 + (F.dy if F.side else _front_geo(F)[1])), structure=np.array([[1, 1, 1]], bool)) & ~tor.mask & ~behind & ~yl & (Y < hem)
    grow_part(tor, box)
    cx = front_mid(F)
    if F.fac == 'S':
        cx, cdy, lx, dy = _front_geo(F); collar_points(F, cx, cdy, s=1.35, mat='c2_top2', yld=tool_yield(F, YIELD_Z))
        ln = cap_mask((cx + 0.6, 81.0 + cdy), (lx + 0.6, hem), 0.5)
        remat(tor, [(ln & tor.mask & quiet_zone(F, 1), 'c2_topd')])
        for sg in (-1, 1):
            pk = poly_mask([(lx + sg * 3.6, 91.0 + dy), (lx + sg * 9.6, 91.0 + dy), (lx + sg * 9.6, 96.6 + dy), (lx + sg * 3.6, 96.6 + dy)]) & tor.mask & quiet_zone(F, 1)
            remat(tor, [(pk & lit_top(pk), 'c2_topl'), (pk & shift(lit_top(pk), 0, 2) & ~lit_top(pk), 'c2_topd')])
    elif F.fac == 'N': nape_band(F, cx, _front_geo(F)[1], mat='c2_top2', yld=tool_yield(F, YIELD_Z), h=2.8)
    else: side_collar(F, mat='c2_top2', yld=tool_yield(F, YIELD_Z))
    finish_outer(F)

def puffer_dress(F):   # quilted: the body 2 px fuller each side, fuller sleeves, baffles every 4 rows, a stand collar
    quiet_top(F); tor = part(F, 'torso')[0]; X, Y = local_xy(F); hem = F.o['hem'] + F.dy + F.lag[2]
    blouson(F, 2, g=2, rows_over=2, top=80.0)
    fuller_sleeves(F, grow=1.3, upto=1.0)
    y0 = 80.0 + (F.dy if F.side else _front_geo(F)[1]); pat = np.zeros((H, W), int)
    for k in range(6):
        y = y0 + 3.6 * k
        if y > hem - 3.0: break
        seam = tor.mask & (Y >= y) & (Y < y + 1.0); lit = tor.mask & (Y >= y + 1.0) & (Y < y + 2.0)
        remat(tor, [(seam & quiet_zone(F, 1), 'c2_topd')]); pat[lit] += 1
    addpat(tor, pat)
    for p in F.parts:   # the sleeves' baffles across the arm, every 3.4 px along it
        if not (p.name.startswith('arm') and hasattr(p, 'bones')) or p.name.startswith('armside'): continue
        S0, E0, W0, hc = p.bones; L1 = math.dist(S0, E0); L2 = math.dist(E0, W0)
        t1 = seg_param(S0, E0)[0] * L1; t2 = L1 + seg_param(E0, W0)[0] * L2
        d1 = np.hypot(*seg_param(S0, E0)[1:]); d2 = np.hypot(*seg_param(E0, W0)[1:]); s = np.where(d1 <= d2, t1, t2)
        ring = p.mask & (np.mod(s, 3.4) < 0.9) & (s > 2.0) & ndi.binary_erosion(p.mask, structure=np.ones((3, 3), bool))
        remat(p, [(ring, 'c2_topd')])
    neck_roll(F, tool_yield(F, YIELD_Z))
    finish_outer(F)

TRENCH = dict(len=18.6, flare=1.8, flare_side=1.2, drop=2.6, flare_front=1.8, kind='long', hem_out=2.6, hem_flare=1.6, hem_min=19.0)
def trench_dress(F):   # long, double-breasted (two rows of metal buttons), a belt in the second colour with a buckle, wide lapels
    coat_skirt(F, TRENCH); quiet_front_folds(F); side_hem(F, roll=False)
    fuller_sleeves(F, grow=0.7, upto=1.0); cuff_band(F, 'c2_top2', 1.8)
    cx = front_mid(F); yl = tool_yield(F, YIELD_Z)
    if F.fac == 'S':
        cx, cdy, lx, dy = _front_geo(F); collar_points(F, cx, cdy, s=1.55, yld=yl)
        for y in (83.0, 88.0): stud(F, int(round(cx - 3.4)), y + cdy); stud(F, int(round(cx + 3.4)), y + cdy)
    elif F.fac == 'N': nape_band(F, cx, _front_geo(F)[1], yld=yl, h=3.0)
    else: side_collar(F, yld=yl)
    s = sash(F, WAIST - 1.0, 2.4, 'c2_top2', knot=False)
    if s is not None and F.fac == 'S':
        cx, cdy, lx, dy = _front_geo(F); bk = poly_mask([(lx - 1.4, WAIST - 1.0 + dy), (lx + 1.6, WAIST - 1.0 + dy), (lx + 1.6, WAIST + 1.4 + dy), (lx - 1.4, WAIST + 1.4 + dy)]) & s.mask
        if bk.sum() >= 6: remat(s, [(bk, 'c2_met')])
    finish_outer(F, ('c2_top2',))

APRON_LEN = 13.6
def apron_outfit(b): return dict(top='undl', kind='tee', hem=WAIST, sleeve=0.36)
def apron_dress(F):   # a bib and a skirt panel down the front, a strap round the neck, ties at the back with a bow
    yl = tool_clear(F); tor = part(F, 'torso')[0]
    if F.fac == 'S':
        cx, cdy, lx, dy = _front_geo(F)
        bib = poly_mask([(cx - 5.0, 80.6 + cdy), (cx + 5.0, 80.6 + cdy), (lx + 6.4, WAIST + dy), (lx - 6.4, WAIST + dy)])
        panel = poly_mask([(lx - 7.6, WAIST + dy - 1.0), (lx + 7.6, WAIST + dy - 1.0), (lx + 9.4, WAIST + dy + APRON_LEN), (lx - 9.4, WAIST + dy + APRON_LEN)])
        strap = cap_mask((cx - 4.4, 81.0 + cdy), (cx - 3.8, 74.0 + cdy), 0.8) | cap_mask((cx + 4.4, 81.0 + cdy), (cx + 3.8, 74.0 + cdy), 0.8)
        m = (bib | panel | strap) & ~front_of(F, 42.5) & ~yl
        pat = np.where(lit_top(m), 1, 0)
        band = m & (PY >= WAIST + dy - 1.0) & (PY < WAIST + dy + 0.6); pat[band] -= 1   # the waist tie across the front
        pk = poly_mask([(lx - 4.4, WAIST + dy + 3.0), (lx + 4.4, WAIST + dy + 3.0), (lx + 4.4, WAIST + dy + 6.6), (lx - 4.4, WAIST + dy + 6.6)]) & m
        pat[lit_top(pk)] += 1; pat[pk & shift(lit_top(pk), 0, 1) & ~lit_top(pk)] -= 1
        # (round 2: it read as a flat near-black shape) a lit plane down the lit side of the bib and the panel, and two held folds down the panel
        # from the waist tie, each a deep crease with its lit ridge on the light's side; all held lines, one pixel a row
        panel_m = m & (PY >= WAIST + dy + 1.0); bib_m = m & (PY < WAIST + dy - 1.0)
        plane = (cone_plane(panel_m, WAIST + dy + 1.0, WAIST + dy + APRON_LEN - 1.0, 0.10, 0.26) | cone_plane(bib_m, 81.6 + cdy, WAIST + dy - 1.0, 0.10, 0.28)) & ~lit_top(m) & ~band & ~pk
        cr = np.zeros((H, W), bool)
        for x0_, x1_ in ((lx - 2.2, lx - 3.6), (lx + 3.0, lx + 4.6)): cr |= row_line((x0_, WAIST + dy + 1.4), (x1_, WAIST + dy + APRON_LEN - 1.6)) & panel_m & ~pk
        rg = shift(cr, -1, 0) & panel_m & ~cr & ~pk
        # (the lock polish, the critic: by moonlight the panel merged into the jeans) a lit edge one px inside the panel's outline down both
        # its sides and along its hem (where it lies on the jeans), in the highlight held, so a lit line runs between the dark leather and
        # the outline over the denim; pieces a hand cuts under 3 px dropped
        K = np.ones((3, 3), bool); e1 = ndi.binary_erosion(panel_m, structure=K)
        rim = e1 & ~ndi.binary_erosion(e1, structure=K) & ~(e1 & ~shift(e1, 0, 1)) & ~pk   # (the sides and the hem: not its top, under the tie)
        rim = keep_shown(rim, front_of(F, 42.5))
        F.add('apron', m, mat_split([(rim, 'c2_topg'), (cr & ~rim, 'c2_topd'), ((rg | plane) & ~rim, 'c2_topl')], 'c2_top'), n_ell(cx - 3.0, 86.0 + cdy, 12, 18, 0.5), 42.5, contour=2, pattern=pat)
    elif F.fac == 'N':
        cx, cdy, lx, dy = _front_geo(F)
        tie = tor.mask & (PY >= WAIST + dy - 1.2) & (PY < WAIST + dy + 0.8)
        bow = ell_mask(lx - 2.8, WAIST + dy - 0.4, 2.4, 1.8) | ell_mask(lx + 2.8, WAIST + dy - 0.4, 2.4, 1.8) | cap_mask((lx - 0.6, WAIST + dy), (lx - 2.0, WAIST + dy + 6.4), 0.8) \
            | cap_mask((lx + 0.6, WAIST + dy), (lx + 2.2, WAIST + dy + 5.6), 0.8)   # (round 2: the bow a size up, so it reads at 1x from behind)
        strap = ell_mask(cx, 72.6 + cdy, S.DIM[F.body]['nw'] + 1.0, 1.0)
        m = (tie | bow | strap) & ~front_of(F, 42.5) & ~yl
        F.add('apron', m, mat_split([(lit_top(bow & m), 'c2_topl')], 'c2_top'), n_ell(lx - 2.0, WAIST + dy, 8, 4, 0.6), 42.5, contour=2, pattern=np.where(lit_top(m), 1, 0))
    else:   # side on: the panel stands 1 px proud of the front from the chest to the knee, the tie round the waist
        X, Y = local_xy(F); body = tor.mask | parts_mask(F, lambda n: n.startswith('leg_n') or n == 'bust'); sg = 1 if not F.mir else -1
        edge = body & ~shift(body, sg, 0)   # (the front edge: W's front is on the screen's left)
        m = (edge | (shift(edge, sg, 0) & body) | (shift(edge, -sg, 0) & ~body)) & (Y >= 81.0 + F.dy) & (Y < WAIST + F.dy + APRON_LEN) & (X < 50.0)
        m |= tor.mask & (F.PYl >= WAIST + F.dy - 1.2) & (F.PYl < WAIST + F.dy + 0.8)
        m &= ~front_of(F, 42.5) & ~yl
        fe = m & ~shift(m, sg, 0) & ~lit_top(m) & (Y >= 82.0 + F.dy)   # (round 2) its front edge lit (the light's side)
        fe = shift(fe, -sg, 0) & m
        F.add('apron', m, mat_split([(fe, 'c2_topl')], 'c2_top'), n_ell(*F.T(46.0, 90.0), 6, 14, 0.5), 42.5, contour=2, pattern=np.where(lit_top(m), 1, 0))
    remap(F, TOP2OUT)

PEACOAT = dict(len=8.6, flare=0.8, flare_side=0.6, drop=1.6, flare_front=1.0, kind='mini')
def peacoat_dress(F):   # to the upper thigh, double-breasted metal buttons, wide notched lapels, a vent at the back
    coat_skirt(F, PEACOAT); quiet_front_folds(F); side_hem(F, roll=False)
    fuller_sleeves(F, grow=0.6, upto=1.0); cuff_band(F, 'c2_topd', 1.8)
    cx = front_mid(F); yl = tool_yield(F, YIELD_Z)
    if F.fac == 'S':
        cx, cdy, lx, dy = _front_geo(F); collar_points(F, cx, cdy, s=1.6, yld=yl)
        for y in (84.0, 88.5, 93.0): stud(F, int(round(cx - 3.0)), y + cdy); stud(F, int(round(cx + 3.0)), y + cdy)
    elif F.fac == 'N':   # (the lock) its broad collar from behind held at the light step, the hair_rim's highlight along its top: on the dark
        # navy the back sat on the hair's value at 1x
        nape_band(F, cx, _front_geo(F)[1], yld=yl, h=3.0)
        for p in part(F, 'shirt_collar'): remat(p, [(p.mask & ~lit_top(p.mask) & ndi.binary_erosion(p.mask, structure=np.ones((3, 3), bool)), 'c2_topl')])
    else: side_collar(F, yld=yl)
    finish_outer(F)

SHAWL_Z = 45.3   # (round 2, the critic's first fix, BLOCKING) its caps OVER the arms (45), under the club (45.5) and the hands (46): over the club it
# yielded round it and left 1 px windows onto the arm at the strike's wind-up: under them (round 1's 44.5) the tee's
# sleeves covered its ends and it never reached the outline, so it read as a vest or a bib
SHAWL_TORSO_Z = 44.5   # (round 2) its parts on the torso under the arms (an arm crossing the chest in front of its ends)
SHAWL_ARM = (0.55, 1.3)   # how far down the upper arm it drapes (a share of the shoulder-to-elbow bone) and how far it stands off the arm (px)
SHAWL_ROWS = (5, 12)   # (the lock polish) its woven stripes, rows down from its top edge: two, unevenly spaced (round 2: a knit row every 4)
SHAWL_DRAPE = 6.5   # (the lock polish) px the cap hangs down the side from the shoulder where the arm is raised (the wind-ups, front and back)
def shawl_dress(F):   # (round 2) a knit shawl draped OVER the shoulders and upper arms (the shoulder line 1-2 px wider), its two ends hanging
    # down the chest with the top showing between them, a triangle down the back to a point; a fringe of short tassels hanging from its lower
    # edges (the back point's and the ends'), never along its top
    yl = tool_clear(F); tor = part(F, 'torso')[0]; face = ndi.binary_dilation(parts_mask(F, lambda n: n in ('head', 'ear')), iterations=2)
    hands = parts_mask(F, lambda n: n.startswith('hand')); d = S.DIM[F.body]; r0 = d['arm_r'][0]
    caps = np.zeros((H, W), bool); arm_z = [p.z for p in F.parts if p.name.startswith('arm') and hasattr(p, 'bones') and not p.name.startswith('armside')]
    # (the lock polish, the critic: seated facing S the arms come forward (the rig draws them at 54, over everything at the chest) and hid the
    # caps: the shawl showed as two side straps) the caps lie just over the arms wherever the arms come forward of their resting depth
    cap_z = SHAWL_Z if F.side or not arm_z or max(arm_z) < 50 else max(arm_z) + 0.3   # (side on the near arm stays over the cap, as approved)
    for p in F.parts:   # over each upper arm from the shoulder, standing off it
        if not (p.name.startswith('arm') and hasattr(p, 'bones')) or p.name.startswith('armside'): continue
        if F.side and p.name.endswith('far'): continue
        S0, E0, W0, hc = p.bones; t, k = SHAWL_ARM; up = (S0[0] + (E0[0] - S0[0]) * t, S0[1] + (E0[1] - S0[1]) * t)
        if not F.side and E0[1] < S0[1] - 1.0:   # (the lock polish, the critic: at the wind-ups from behind the raised arms took the caps
            # and left a ruler-straight band across the back, the bib again) a raised arm leaves the shawl draped from the shoulder: the
            # cap hangs down the body's side from the shoulder point instead of along the arm
            sg = -1 if S0[0] < (front_mid(F) or 48.0) else 1
            up = (S0[0] + sg * 0.8, S0[1] + SHAWL_DRAPE)
        others = parts_mask(F, lambda n, me=p.name: n.startswith(('arm', 'hand')) and n != me and n != me.replace('arm', 'hand'))
        caps |= cap_mask(S0, up, r0 + k, r0 + k - 0.3) & ~ndi.binary_dilation(others, iterations=1)   # (over its own arm only: the other arm
        # crossing in front of the shoulder at the strike stays in front, or it read hidden part way)
    fore = np.zeros((H, W), bool)   # (the forearms: one folded back over its shoulder (the strike's wind-up) lies in front of the cap)
    for p in F.parts:
        if p.name.startswith('arm') and hasattr(p, 'bones') and not p.name.startswith('armside'):
            S0, E0, W0, hc = p.bones; fore |= cap_mask(E0, W0, d['arm_r'][0] + 0.6, d['arm_r'][1] + 0.6) & p.mask
    caps &= ~ndi.binary_dilation(fore, iterations=1)
    cx = front_mid(F); fr = np.zeros((H, W), bool)   # fr: the lower edges the fringe hangs from
    if not F.side:
        cx, cdy, lx, dy = _front_geo(F); y0 = 72.6 + cdy
        if F.fac == 'S':   # the two ends: from the shoulders down the chest's sides to a point each, the top showing between them
            body = np.zeros((H, W), bool)
            for sg in (-1, 1):
                end = poly_mask([(cx + sg * 2.8, y0 + 0.6), (cx + sg * 14.0, y0 + 1.0), (cx + sg * 13.0, 84.0 + cdy), (cx + sg * 7.4, 92.6 + cdy), (cx + sg * 3.4, 86.0 + cdy)])
                body |= end
            body &= tor.mask | caps
        else:   # from behind: a triangle from shoulder to shoulder down to a point at the lower back
            body = poly_mask([(cx - 15.0, y0), (cx + 15.0, y0), (cx, 99.0 + cdy)]) & (tor.mask | caps)
        m = (body | (caps & (PY < 84.0 + cdy))) & (PY >= y0)
    else:
        X, Y = local_xy(F); y0 = 72.6 + F.dy; sg = 1 if not F.mir else -1
        # side on: over the shoulder and the upper arm; down the back a long drape (the triangle seen edge on) to the lower back; the end down the
        # chest's front to the bust
        back = tor.mask & (X > 48.6) & (Y < 96.0 + F.dy - (X - 48.6) * -0.2) & (Y >= y0)
        front = tor.mask & (X <= 48.6) & (Y < 86.0 + F.dy) & (Y >= y0)
        m = back | front | (caps & (Y < 84.0 + F.dy))
    m &= ~face & ~hands & ~(yl & ~tor.mask)   # (what stands past the body yields to the tools, grown 2 px: tool-meets-cloth side on)
    capm = m & caps & ~tool_yield(F, below=cap_z + 0.2)   # (the caps
    # over the shoulders and upper arms lie over the arms; they yield to a tool the rig draws under them, which the game stacks over the layer)
    if m.sum() < 10: return remap(F, TOP2OUT)
    low = m & ~shift(m, 0, -1)   # each column's lowest pixel: the lower edge
    flat = low & shift(low, 1, 0) & shift(low, -1, 0)   # (a level run is the band across the shoulders' line, never fringed: round 1's checkered row)
    if F.side: fr = low & (local_xy(F)[1] > y0 + 6.0)
    else: fr = low & ~flat & (PY > y0 + 6.0)
    x0_ = int(round(F.X(F.rig['J']['neck'][0]) if F.side else F.rig['J']['neck'][0]))
    alt = fr & (((PX.astype(int) - x0_) % 2) == 0)
    tas = (shift(alt, 0, 1) | shift(alt, 0, 2)) & ~m & ~hands & ~face & ~(yl & ~tor.mask)   # (short tassels hanging straight down, 2 px each)
    pat = np.zeros((H, W), int)
    # (the lock polish, the critic: knit rows every 2 px across the back and both caps read as banding and shoulder armour) a few woven stripes
    # at uneven spacing (SHAWL_ROWS, rows down from the top, locked to the torso), on the shawl's body only (none on the caps), 2 px inside its
    # edges, in the second colour's deep step held: the second colour's one place now that the tassels are the shawl's own colour
    inner = ndi.binary_erosion(m & ~capm, structure=np.ones((3, 3), bool), iterations=2)
    rib = np.zeros((H, W), bool)
    for r in SHAWL_ROWS: rib |= (np.floor(PY - y0).astype(int) == r)
    rib &= inner & (F.fac == 'N')   # (on the back only: on the ends in front the arm's swing cut them to stubs that came and went, drift)
    lab, n_ = ndi.label(rib, structure=np.ones((3, 3), bool))
    for j in range(1, n_ + 1):
        if (lab == j).sum() < 3: rib[lab == j] = False   # (a stub under 3 px is dropped: a speck)
    nrm = n_ell((cx if cx is not None else F.T(49.0, 78.0)[0]) - 3.0, y0 + 8.0, 24, 18, 0.4)
    rules = [(lit_top(m), 'c2_topl'), (rib, 'c2_top2d')]
    # (round 2's own check) two parts: on the torso (the ends, the back's triangle) UNDER the arms, so an arm crossing the chest passes in
    # front of the ends (over them it read hidden part way); over the shoulders and upper arms the caps lie OVER the arms
    F.add('scarf_over', m & ~capm, mat_split(rules, 'c2_top'), nrm, SHAWL_TORSO_Z, contour=2, pattern=pat)
    if capm.sum() >= 4: F.add('shawl_cap', capm, mat_split(rules[:1], 'c2_top'), nrm, cap_z, contour=2, pattern=pat)   # (its own name: the arm check
    # groups parts by name, and one name over the arm and under it read as an arm through it)
    if tas.sum() >= 2: F.add('shawl_fringe', tas, 'c2_topl', nrm, SHAWL_TORSO_Z + 0.1, contour=0)   # (the lock polish, the critic: the cream
    # tassels sat 0.019 from the skin on the forearm by moonlight, walk E2 and sit W0: they are the shawl's own colour, its light step held)
    remap(F, TOP2OUT)

RAINCOAT = dict(len=18.0, flare=2.0, flare_side=1.4, drop=2.8, flare_front=2.0, kind='long', hem_out=3.0, hem_flare=2.0, hem_min=20.0)
def raincoat_dress(F):   # long and full, the hood down at the back, snaps down the front, a rubber shine down the lit side
    coat_skirt(F, RAINCOAT); quiet_front_folds(F); side_hem(F, roll=False)
    fuller_sleeves(F, grow=0.9, upto=1.0); cuff_band(F, 'c2_topd', 2.0)
    back = F.fac == 'N'
    if F.side: hood_side(F)
    else: hood_front(F, back)
    for p in part(F, 'hood'): remap_one(p, {'c2_top2': 'c2_topd'})   # (no lining colour: the hood's opening in the coat's deep step)
    if F.fac == 'S':
        cx, cdy, lx, dy = _front_geo(F)
        ln = cap_mask((cx + 0.8, 80.0 + cdy), (lx + 0.8, 140.0), 0.5)
        for p in part(F, 'torso') + part(F, 'bust') + part(F, 'skirt'): remat(p, [(ln & p.mask & quiet_zone(F, 1), 'c2_topd')])
        for y in (83.0, 88.0, 93.0): stud(F, int(round(cx - 0.6)), y + cdy, 'c2_topl')
    for p in part(F, 'torso') + part(F, 'skirt'):   # the shine: one unbroken highlight line down the lit side (a rubberised cloth)
        sh = np.zeros((H, W), bool)
        for y in range(H):
            xs = np.nonzero(p.mask[y] & ~front_of(F, p.z))[0]
            if len(xs) >= 8: sh[y, xs.min() + max(2, int(round((xs.max() - xs.min()) * 0.2)))] = True
        sh &= quiet_zone(F, 1) & (PY >= 80.0 + (F.dy if F.side else _front_geo(F)[1]))
        remat(p, [(keep_shown(sh, front_of(F, p.z), 4), 'c2_topg')])
    finish_outer(F)

def remap_one(p, mapping):
    ids = {MAT_ID[a]: MAT_ID[b] for a, b in mapping.items()}; old = p.mat
    def f(m, old=old):
        out = old(m) if callable(old) else np.where(m, MAT_ID[old], -1); res = out.copy()
        for a, b in ids.items(): res[out == a] = b
        return res
    p.mat = f

# ---- batch 6: the neck pieces (slot neck: the acc keys, the item's neck colour; the necklace's gem) and the back pieces (slot back: acc the
# bag, acc2 its strap and trim, metal the buckles), drawn as rig parts like the scarf, so they move with the neck and the chest and sort
# against the arms and the tools frame by frame. The wearer's sides as STANDARD 7: the satchel's strap over the LEFT shoulder, its bag at
# the RIGHT hip (facing S the wearer's right is the screen's left; facing N its right; facing W the left side faces the camera)
NECK_ROWS = (72.2, 2.4)   # the bandana's band: its top row on the neck (the chest's rows) and its height
CHOKER_ROWS = (71.8, 3.0)   # (round 1's fixes) the choker's three rows on the neck's visible part (her rows 71-74, his 72-74 at rest)
K8_ = np.ones((3, 3), bool)
def pieces_ge(m, n):
    """m less its 8-connected pieces under n px (a strap, a chain or a bag cut by an arm leaves no 1-2 px stub to flicker)"""
    lab, k = ndi.label(m, structure=K8_)
    if not k: return m
    sz = ndi.sum(m, lab, range(1, k + 1)); keep = np.isin(lab, np.nonzero(sz >= n)[0] + 1)
    return m & keep

def no_sliver(m, n=4):
    """m without its 1 px slivers (a column or a row the arm's cut leaves at a box's edge) and its pieces under n px"""
    if not m.any(): return m
    m = ndi.binary_opening(m, structure=np.ones((1, 2), bool)) & ndi.binary_opening(m, structure=np.ones((2, 1), bool))
    return pieces_ge(m, n)

def tool_behind(F, z, grow=2):
    """(batch 6) the tool parts deeper than z (behind a piece at z) grown `grow` px: where the piece yields. A tool in front of the piece is
    drawn over it by the depth sort in the rig and in the game alike, so the piece never yields to it (a satchel's bag yielding to the axe's
    haft in front of it at the ready pose changed its edge frame to frame: drift)"""
    m = np.zeros((H, W), bool)
    for p in F.parts:
        if p.name in S.TOOL_PARTS and p.z < z: m |= p.mask
    return ndi.binary_dilation(m, structure=np.ones((3, 3), bool), iterations=grow) if m.any() else m

def neck_band(F, y0, h, grow=0.6, z=31.0, name='neckband', mat='c2_acc', rules=None, contour=2):
    """a band round the neck: the neck's own rows from y0, `grow` px proud of it each side; rules(m) its material (default: lit along
    its top, the bandana's); outlined against what lies behind when contour"""
    nk = part(F, 'neck')
    if not nk: return None
    nm = nk[0].mask; dy = F.dy if F.side else _front_geo(F)[1]; Y = PY
    rows = (Y >= y0 + dy) & (Y < y0 + dy + h)
    it = int(round(grow)); m = (ndi.binary_dilation(nm & rows, structure=np.array([[1, 1, 1]], bool), iterations=it) if it > 0 else (nm & rows)) & rows   # (iterations=0 dilates until nothing changes)
    body = nm | parts_mask(F, lambda n: n in ('torso', 'bust'))
    m &= ~(tool_behind(F, z) & ~body)   # (round 1's fixes: the band grown past the neck covered part of the axe head beside it from behind, axe N0,
    # and the renderer's cluster melt re-stepped the tool's own pixels: what it adds past the body yields to a tool there)
    if m.sum() < 3: return None
    mt = rules(m) if rules else mat_split([(lit_top(m), 'c2_accl')], mat)
    return F.add(name, m, mt, n_ell(*((np.nonzero(m)[1].mean() - 1.0, y0 + dy)), 8, 3, 0.6), z, contour=contour)

def choker_dress(F):   # (round 1's fixes) a snug satin band on the neck, three rows held: a sheen along its top (the highlight on its lit
    # left, the light step on the rest), the base, a deep row along its foot; no outline of its own (round 1's two rows with contour 2 were
    # outline top and bottom, a black slab, and the gem's glint was lost to the outline); facing S a 2x2 gem at the throat, its glint pair
    # over its base pair (each pixel beside one of its own colour: never a speck)
    cx = F.X(F.rig['J']['neck'][0]) if F.side else F.rig['J']['neck'][0]
    def rules(m):   # (its own top row: with no outline it is not lit_top's row under an outline. mat_split lets a later rule win, so the
        # sheen on the lit left goes after the light row. From behind this top row is the one the nape's hair meets: its lit edge by moonlight,
        # where the band's own value sits on the shaded hair's)
        t0 = m & ~shift(m, 0, 1); bot = m & ~shift(m, 0, -1) & ~t0
        return mat_split([(t0, 'c2_accl'), (t0 & (PX < cx + 1.0), 'c2_accg'), (bot, 'c2_accd')], 'c2_accb')
    p = neck_band(F, CHOKER_ROWS[0], CHOKER_ROWS[1], grow=0.4, rules=rules, contour=0)
    if p is not None and F.fac == 'S':
        dy = _front_geo(F)[1]; y = int(CHOKER_ROWS[0] + dy + 1.5); x = int(round(cx - 1.0))
        g = np.zeros((H, W), bool); g[y:y + 2, x:x + 2] = True
        if (g & p.mask).sum() == 4: remat(p, [(g, 'c2_gem'), (g & (PY < y + 1), 'c2_gemg')])   # (a later rule wins: the glint pair last)

def necklace_dress(F):   # a fine chain from the neck's sides down onto the chest, a pendant gem at its lowest point; side on the chain down the
    # chest's front; from behind its arc across the nape (under the hair: underHairN). (round 1's fixes) the pendant a filled 2x3 gem, its
    # glint pair over its base, no outline (an outlined 2 px gem read as a dark ring: STANDARD 4, small features solid); chain pieces under
    # 3 px as they show dropped (the neck's edge or a hand cut a 1 px stub off)
    tor = part(F, 'torso')[0]; body = tor.mask | parts_mask(F, lambda n: n == 'bust') | parts_mask(F, lambda n: n == 'neck')
    nw = S.DIM[F.body]['nw']
    if not F.side:
        cx, cdy, lx, dy = _front_geo(F)
        if F.fac == 'S':
            ch = row_line((cx - nw - 0.6, 74.6 + cdy), (cx - 3.0, 80.0 + cdy)) | row_line((cx + nw + 0.6, 74.6 + cdy), (cx + 3.0, 80.0 + cdy)) | hline_(cx - 2.0, cx + 2.0, 80.6 + cdy)
            px_, py_ = int(round(cx - 1.0)), int(81.6 + cdy)
        else:
            ch = hline_(cx - nw - 1.0, cx + nw + 1.0, 75.4 + cdy); px_ = None
    else:
        ch = row_line(F.T(46.6, 74.4), F.T(44.6, 80.6)); q = F.T(44.4, 81.4); px_, py_ = int(round(q[0] - 1.0)), int(q[1])
    fr = front_of(F, 42.8); ch &= body & ~fr; ch = pieces_ge(ch, 3)
    if ch.sum() >= 3: F.add('necklace', ch, 'c2_accl', n_ell(48, 78, 8, 6, 0.4), 42.8, contour=0)
    if px_ is not None:
        pend = np.zeros((H, W), bool); pend[py_:py_ + 3, px_:px_ + 2] = True; pend &= body & ~fr
        if pend.sum() == 6: F.add('pendant', pend, mat_split([(pend & (PY < py_ + 1), 'c2_gemg')], 'c2_gem'), n_ell(48, 82, 2, 2, 0.6), 42.9, contour=0)

def hline_(x0, x1, y):
    m = np.zeros((H, W), bool); y = int(y)
    if 0 <= y < H: m[y, max(0, int(round(x0))):min(W, int(round(x1)) + 1)] = True
    return m

def bandana_dress(F):   # a kerchief knotted round the neck: front a triangle hanging on the chest, lit along its upper left edge with one fold;
    # from behind the knot and two short tails at the nape; side on the band, the triangle's edge proud of the chest's front and the knot at the
    # nape (round 1's fixes: it turns: the point in front, the knot behind; what stands past the body yields to a tool there, grown 2 px)
    neck_band(F, NECK_ROWS[0], NECK_ROWS[1], grow=1.0, z=43.2, name='neckband')
    tor = part(F, 'torso')[0]; body = tor.mask | parts_mask(F, lambda n: n == 'bust') | parts_mask(F, lambda n: n == 'neck')
    past = tool_behind(F, 43.0) & ~body   # (a tool beside the body, behind the kerchief: what it adds past the body never meets it)
    if F.fac == 'S':
        cx, cdy, lx, dy = _front_geo(F)
        tri = poly_mask([(cx - 6.4, 74.2 + cdy), (cx + 6.4, 74.2 + cdy), (cx + 0.6, 83.4 + cdy), (cx - 0.6, 83.4 + cdy)])
        lit = tri & shift(tri, 1, 1) & ~shift(tri, 2, 2) & (PY > 75.6 + cdy)   # (one px inside the upper left edge: the edge itself is the outline)
        fold = row_line((cx + 1.6, 75.6 + cdy), (cx + 0.4, 80.4 + cdy)) & ndi.binary_erosion(tri, structure=K8_)
        tri &= ~front_of(F, 43) & ~past
        if tri.sum() >= 8: F.add('necktri', tri, mat_split([(pieces_ge(lit & tri, 3), 'c2_accl'), (pieces_ge(fold & tri, 3), 'c2_accd')], 'c2_acc'), n_ell(cx - 2.0, 77.0 + cdy, 8, 7, 0.5), 43, contour=2)
    elif F.fac == 'N':
        cx, cdy, lx, dy = _front_geo(F); y = NECK_ROWS[0] + cdy + 1.0
        kn = ell_mask(cx, y, 1.8, 1.6); tl = cap_mask((cx - 0.6, y + 1.0), (cx - 1.8, y + 5.0), 0.8) | cap_mask((cx + 0.6, y + 1.0), (cx + 2.2, y + 4.4), 0.8)
        m = (kn | tl) & ~front_of(F, 43) & ~past
        F.add('necktri', m, mat_split([(lit_top(kn) & m, 'c2_accl')], 'c2_acc'), n_ell(cx - 1.0, y, 3, 3, 0.7), 43, contour=2)
    else:
        tri = poly_mask(F.PT([(43.2, 74.0), (47.0, 74.2), (44.4, 80.6), (42.6, 79.0)])) & ~front_of(F, 43) & ~past
        if tri.sum() >= 5: F.add('necktri', tri, 'c2_acc', n_ell(*F.T(44.0, 76.0), 4, 5, 0.5), 43, contour=2)
        k0 = F.T(53.6, 73.6); kn = ell_mask(k0[0], k0[1], 1.8, 1.6) | cap_mask(F.T(53.6, 74.4), F.T(54.8, 78.4), 0.8)   # the knot at the nape, a tail
        kn &= ~front_of(F, 43) & ~past
        if kn.sum() >= 5: F.add('necktri', kn, mat_split([(lit_top(kn), 'c2_accl')], 'c2_acc'), n_ell(*F.T(53.0, 73.0), 3, 3, 0.7), 43, contour=2)

def bag_strap(F, p0, p1, w=1.2, z=43.0, name='bagstrap'):
    """a strap from p0 to p1 over the body (acc2, lit along its upper edge, read off the whole strap before anything cuts it), outside the
    body cut away; pieces under 3 px as it shows dropped"""
    tor = part(F, 'torso')[0]; body = tor.mask | parts_mask(F, lambda n: n == 'bust')
    s = cap_mask(p0, p1, w)
    lit = (s & shift(s, 0, 1) & ~shift(s, 0, 2)) | (s & shift(s, 1, 0) & ~shift(s, 2, 0))   # (the lock) the lit line one px INSIDE its top-left
    # edge: the edge itself is the outline the renderer draws against the shirt (LESSONS shoes r1), which ate round 1's lit row
    m = pieces_ge(s & body & ~front_of(F, z), 3)
    if m.sum() < 4: return None
    return F.add(name, m, mat_split([(lit & m, STRAP_LIT)], 'c2_acc2'), n_ell(*p0, 6, 6, 0.4), z, contour=2)

STRAP_LIT = 'c2_accg'   # (the lock: the straps vanished into a dark tee by moonlight) a strap's lit edge in the BAG's colour's highlight, held
# (the strap's own dark acc2 tops out at 0.17-0.19 by moonlight, under the tee's 0.14 + 0.08; the bag's highlight reads 0.24)
STRAP_PIECES = ('satchel', 'backpack')
STRAP_FRAMES = (('idle', 0), ('walk', 2), ('axe', 2), ('sit', 0))
def strap_night(gid, body, cols=None, layer=None):
    """(the lock) a strap against the top it lies on, on the night plate: the strap's pixels (its acc2 keys: the fill, the deep, the lit edge)
    within 3 px of the top's against the top's within 3 px of the strap (medians); a frame passes 0.08 apart, or with a lit edge (a strap px
    0.08+ from both) within 1 px of 60%+ of the strap's contact with the top (its px 4-beside a top px). Facing S, W and E (from behind the pack
    covers the straps). Returns [(frame, gap, share)]"""
    out = []; K = np.ones((3, 3), bool); K4 = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)
    import hd_index as HI
    sk2 = keys_of('acc2') | {tuple(int(v) for v in HI.ramp2(pl2x.SLOT['acc'], HI.kind2('acc'))[5])}; ol = outline_keys(('acc2',))   # (the strap: its acc2 keys
    # and its lit edge, the acc highlight, which no other part of these two pieces uses)
    for c, i in STRAP_FRAMES:
        for fac in ('S', 'W', 'E'):
            ls = look_layers([gid] + LOOKS[gid][body], body, c, fac, i)
            P = comp(*[l for _, l in ls]); nl = lum(night(P))
            L = dict(ls)[gid] if gid in dict(ls) else None
            raw = (layer or layer_of)(gid, body, c, fac, i)
            st = in_set(raw, sk2) & (raw[..., 3] > 0)
            tops = [l for g_, l in ls if g_ in GARMENTS and GARMENTS[g_]['slot'] == 'top']
            if not tops or st.sum() < 4: continue
            tp = (tops[0][..., 3] > 0) & ~(raw[..., 3] > 0)
            fill = st & ~in_set(raw, ol)
            g = fill & ndi.binary_dilation(tp, K, iterations=3); r = tp & ndi.binary_dilation(st, K, iterations=3)
            if g.sum() < 4 or r.sum() < 4: continue
            fm, tm = float(np.median(nl[g])), float(np.median(nl[r]))
            contact = st & ndi.binary_dilation(tp, K4); edge = st & (np.abs(nl - fm) >= 0.08) & (np.abs(nl - tm) >= 0.08)
            share = float((contact & ndi.binary_dilation(edge, K)).sum() / max(1, contact.sum()))
            out.append((f'{c} {fac}{i}', abs(fm - tm), share))
    return out

def bag_box(F, x0, y0, w, h, z, name='bag'):
    """a satchel's body: a rounded box (acc), its flap over the top third lit along its top edge and a deep line under it, a buckle (metal).
    (round 1's fixes) the marks are read off the whole box, then the parts in front and the tool cut it, leaving no 1 px sliver"""
    m0 = poly_mask([(x0 + 1, y0), (x0 + w - 1, y0), (x0 + w, y0 + 1), (x0 + w, y0 + h - 1), (x0 + w - 1, y0 + h), (x0 + 1, y0 + h), (x0, y0 + h - 1), (x0, y0 + 1)])
    fl = m0 & (PY < y0 + h * 0.42); line_ = m0 & shift(fl, 0, 1) & ~fl
    bk = np.zeros((H, W), bool); bx = int(round(x0 + w / 2.0)); bk[int(y0 + h * 0.42) - 1:int(y0 + h * 0.42) + 1, bx] = True; bk &= m0
    m = no_sliver(m0 & ~tool_behind(F, z), 6)   # (round 1's fixes: the arm in front hides it by depth, never a cut: cut by the arm, the bag was not
    # drawn at all on the walk's passing frame facing E, and a cut box changed its marks; the depth sort leaves the arm's outline over it)
    if m.sum() < 6: return None
    if (bk & m).sum() < 2: bk = np.zeros((H, W), bool)   # (a buckle whole or not at all)
    return F.add(name, m, mat_split([(lit_top(m0) & m, 'c2_accl'), (line_ & m, 'c2_accd'), (bk, 'c2_met')], 'c2_acc'), n_ell(x0 + w * 0.4, y0 + h * 0.4, w, h, 0.6), z, contour=2)

def satchel_dress(F):
    J = F.rig['J']
    if not F.side:
        cx, cdy, lx, dy = _front_geo(F); s = 1 if F.fac == 'S' else -1   # (s: the wearer's left on the screen)
        bx = lx - 11.0 if s > 0 else lx + 2.4   # the bag on the front of the wearer's right hip, between the middle and the hanging arm (under it)
        bag_strap(F, (cx + s * 8.0, 74.6 + cdy), (bx + 4.3 + s * 2.0, 94.4 + dy), z=43.0)
        bag_box(F, bx, 93.6 + dy, 8.6, 7.0, 44.6)
    else:
        near = F.fac == 'E'   # facing E the right side (the bag's) faces the camera
        if F.fac == 'W':   # (round 2, the critic's 5.5: the strap must show side on) the strap crosses the NEAR (left) shoulder: up the chest's
            # front from the far hip, OVER the top of the shoulder (over the arm's top, so it reads as lying on the shoulder), and down the back
            # (the lock: at 1x it was a short dark tick) a 3 px strap with a lit edge, the whole way: down the chest's front to the waist's
            # front, over the shoulder's top, and down the back to the waist
            bag_strap(F, F.T(48.8, 74.2), F.T(40.4, 88.8), w=1.6, z=43.0)
            shoulder_strap(F, [F.T(44.4, 77.0), F.T(48.6, 73.6), F.T(52.8, 75.4)], w=1.6)
            bag_strap(F, F.T(52.6, 75.4), F.T(55.4, 89.0), w=1.6, z=43.0, name='bagstrap')
        else:   # facing E the bag's side: the strap leaves the bag's top front and back and runs up the chest and the back to the far shoulder
            bag_strap(F, F.T(46.2, 75.2), F.T(43.6, 92.6), w=1.6, z=43.0)
            bag_strap(F, F.T(52.8, 75.6), F.T(50.6, 92.6), w=1.6, z=43.0, name='bagstrap')
        if near: x_ = F.T(42.6, 93.0)[0]; bag_box(F, x_ if not F.mir else x_ - 7.6, 93.0 + F.dy, 7.6, 7.0, 44.6)   # (over the hip's front, under the near arm)

def shoulder_strap(F, pts, w=1.3, z=46.4, name='bagstrap'):
    """(round 2) a strap over the top of the near shoulder, side on: over the torso and the arm's top (within 5 px of the near shoulder joint),
    drawn over the arm there (z over arm_near's 46), lit along its upper edge, pieces under 3 px dropped"""
    s = np.zeros((H, W), bool)
    for a, b in zip(pts, pts[1:]): s |= cap_mask(a, b, w)
    lit = (s & shift(s, 0, 1) & ~shift(s, 0, 2)) | (s & shift(s, 1, 0) & ~shift(s, 2, 0))
    sj = F.T(*F.rig['J']['sho_n']); ej = F.T(*F.rig['J']['elb_n'])
    hang = (ej[1] - sj[1]) > 0.8 * math.hypot(ej[0] - sj[0], ej[1] - sj[1])   # (the upper arm within about 37 degrees of hanging straight)
    arm = parts_mask(F, lambda n: n == 'arm_near') & (np.hypot(PX - sj[0], PY - sj[1]) < 5.0)
    if not hang:   # a raised or swung arm leaves the shoulder's top: the strap lies on the torso under it (over the raised arm it hid the arm
        # part way, spellcast W4: the arm check)
        arm = np.zeros((H, W), bool); z = 43.0
    body = part(F, 'torso')[0].mask | parts_mask(F, lambda n: n == 'bust') | arm
    m = pieces_ge(s & body & ~front_of(F, z), 3)
    if m.sum() < 4: return None
    return F.add(name, m, mat_split([(lit & m, STRAP_LIT)], 'c2_acc2'), n_ell(*pts[1], 6, 6, 0.4), z, contour=2)

PACK_Z = 44.9   # (round 1's fixes) from behind the pack lies over the back under the arms (45): an arm reaching round the back (the can facing N)
# passes over it; at 46.5 it covered that arm, which then came out of it (the arm check)
def backpack_dress(F):
    J = F.rig['J']
    if not F.side:
        cx, cdy, lx, dy = _front_geo(F)
        if F.fac == 'S':   # the two straps over the shoulders and down the chest to under the arms; the pack's top peeks over the shoulders
            # (round 2, the critic's 5.5, LESSONS wardrobe accessories: straps need 3 px and the pack's top showing over the shoulders) each strap
            # 3 px wide, lit along its upper edge; the pack's top behind the neck and shoulders (z under the neck and the torso), so only its
            # rounded top edge shows over each shoulder, lit along the top
            for sg in (-1, 1): bag_strap(F, (cx + sg * 6.2, 73.6 + cdy), (cx + sg * 7.4, 89.0 + cdy), w=1.55, z=43.0, name='packstrap')   # (inside the chest, off the sleeves' edge)
            top = poly_mask([(cx - 10.4, 77.0 + cdy), (cx - 10.0, 72.4 + cdy), (cx - 8.6, 71.0 + cdy), (cx + 8.6, 71.0 + cdy), (cx + 10.0, 72.4 + cdy), (cx + 10.4, 77.0 + cdy)])
            m = no_sliver(top & ~front_of(F, 29.0) & ~tool_behind(F, 29.0), 4)
            if m.sum() >= 6:
                F.add('pack', m, mat_split([(lit_top(top) & m, 'c2_accl')], 'c2_acc'), n_ell(cx - 3.0, 72.0 + cdy, 12, 4, 0.7), 29.0, contour=2)
        else:   # from behind: the pack over the back, a top flap (acc2) and a front pocket, buckles
            m0 = poly_mask([(cx - 8.0, 77.0 + cdy), (cx + 8.0, 77.0 + cdy), (cx + 9.0, 79.0 + cdy), (lx + 9.0, 94.0 + dy), (lx + 7.6, 96.0 + dy), (lx - 7.6, 96.0 + dy), (lx - 9.0, 94.0 + dy), (cx - 9.0, 79.0 + cdy)])
            flap = m0 & (PY < 82.6 + cdy); pk = poly_mask([(lx - 5.4, 87.0 + dy), (lx + 5.4, 87.0 + dy), (lx + 5.4, 94.0 + dy), (lx - 5.4, 94.0 + dy)]) & m0
            bk = np.zeros((H, W), bool)   # (the lock: two matching pale buckles on the flap read as eyes on a dark square by moonlight) the buckles
            # sit LOW, on the straps' ends at the pack's two bottom corners, outside the pocket
            BKX = (lx - 6.6, lx + 6.6)
            for bx_ in BKX: bk[int(91.4 + dy):int(93.4 + dy), int(round(bx_))] = True
            m = no_sliver(m0 & ~front_of(F, PACK_Z) & ~tool_behind(F, PACK_Z), 6)
            for bx_ in BKX:   # (each buckle whole or not at all)
                b1 = bk & (np.abs(PX - round(bx_)) < 1.0)
                if (b1 & m).sum() < 2: bk &= ~b1
            if m.sum() >= 20:
                F.add('pack', m, mat_split([(flap & m, 'c2_acc2'), (lit_top(m0) & flap & m, 'c2_acc2l'), (pk & ~shift(pk, 0, 1) & m, 'c2_accl'), (pk & ~shift(pk, 0, -1) & m, 'c2_accd'), (bk & m, 'c2_met')], 'c2_acc'),   # (a later rule wins: the flap's lit edge after the flap)
                      n_ell(cx - 3.0, 84.0 + cdy, 12, 14, 0.7), PACK_Z, contour=2)
    else:   # side on: the pack behind the back, a box standing 5 px off it from the shoulder blade to the waist; the strap down the chest's front
        m0 = poly_mask(F.PT([(52.0, 76.6), (56.6, 77.6), (57.6, 80.0), (57.6, 93.0), (56.0, 95.0), (52.0, 95.0)]))
        tor = part(F, 'torso')[0]; lit = lit_top(m0 & ~tor.mask)
        far = parts_mask(F, lambda n: n.startswith(('arm_far', 'hand_far')))   # (round 1's fixes: the far arm swung back on the run, W3, passed
        # behind the pack and came out of it, the arm check's "hidden part way": the pack yields to it, so the arm reads as one limb)
        m = no_sliver(m0 & ~tor.mask & ~front_of(F, 30.0) & ~tool_behind(F, 30.0) & ~far, 6)
        if m.sum() >= 10:
            fl = m & (F.PYl < 81.0 + F.dy)
            F.add('pack', m, mat_split([(lit & m, 'c2_accl'), (fl, 'c2_acc2'), (lit & fl, 'c2_acc2l')], 'c2_acc'), n_ell(*F.T(55.0, 84.0), 5, 10, 0.6), 30.0, contour=2)   # (the lit edge in each colour)
        # (the lock: 3 px, so its lit line sits inside it; under the hanging arm it hid, so it runs down the chest's FRONT, in front of the arm,
        # and crosses the shoulder's top over the arm as the satchel's does)
        bag_strap(F, F.T(49.2, 74.2), F.T(44.0, 79.4), w=1.55, z=43.0, name='packstrap')
        bag_strap(F, F.T(44.0, 79.4), F.T(44.8, 89.0), w=1.55, z=43.0, name='packstrap')
        shoulder_strap(F, [F.T(46.6, 76.0), F.T(49.4, 73.6), F.T(52.6, 75.8)], w=1.55, name='packstrap')

GARMENTS.update({
    'bandana': dict(slot='neck', label='Bandana', outfit=scarf_outfit, dress=bandana_dress, noskin=True, keys=('acc',)),
    'necklace': dict(slot='neck', label='Necklace', outfit=scarf_outfit, dress=necklace_dress, noskin=True, keys=('acc', 'gem')),
    'choker': dict(slot='neck', label='Choker', outfit=scarf_outfit, dress=choker_dress, noskin=True, keys=('acc', 'gem')),
    'satchel': dict(slot='back', label='Satchel', outfit=scarf_outfit, dress=satchel_dress, noskin=True, keys=('acc', 'acc2', 'metal')),
    'backpack': dict(slot='back', label='Backpack', outfit=scarf_outfit, dress=backpack_dress, noskin=True, keys=('acc', 'acc2', 'metal')),
})
NECKBACK = ['bandana', 'necklace', 'choker', 'satchel', 'backpack']
NB_PARTS = ('neckband', 'necktri', 'necklace', 'pendant', 'bagstrap', 'bag', 'pack', 'packstrap')   # (their parts: the drift check's region)

_O = lambda g, lab, outfit, dress, keys=('extra',), **kw: dict(slot='outer', label=lab, outfit=outfit, dress=dress, keys=keys, noskin=True, **kw)
GARMENTS.update({
    'dress': dict(slot='top', label='Dress', outfit=onepiece_outfit('tee', 0.30), dress=dress_dress, keys=('top_phase0',), onepiece=True),
    'nightgown': dict(slot='top', label='Nightgown', outfit=onepiece_outfit('tee', 1.0), dress=nightgown_dress, keys=('top_phase0',), onepiece=True),
    'robe': dict(slot='top', label='Robe', outfit=onepiece_outfit('tee', 1.0), dress=robe_dress, keys=('top_phase0', 'top2'), onepiece=True, cuff_line=True),
    'pinafore': dict(slot='top', label='Pinafore', outfit=onepiece_outfit('tee', 0.32), dress=pinafore_dress, keys=('top_phase0', 'top2'), onepiece=True),
    'jacket': _O('jacket', 'Jacket', outer_outfit('tee', 98.4, 1.0), jacket_dress),
    'cardigan': _O('cardigan', 'Cardigan', outer_outfit('tee', CARD_HEM, 1.0), cardigan_dress),   # (the lock polish: hip length)
    'longcoat': _O('longcoat', 'Long coat', outer_outfit('tee', WAIST, 1.0), longcoat_dress),
    'vest': _O('vest', 'Vest', vest_outfit, vest_dress),
    'openshirt': _O('openshirt', 'Open shirt', outer_outfit('tee', 98.6, 0.62), openshirt_dress),   # (round 2: the hem past the tee's, the sleeve to under the elbow)
    'overalls': _O('overalls', 'Overalls', overalls_outfit, overalls_dress),
    'barncoat': _O('barncoat', 'Barn coat', outer_outfit('tee', 99.8, 1.0), barncoat_dress, keys=('extra', 'outer2')),
    'puffer': _O('puffer', 'Puffer jacket', outer_outfit('tee', 98.2, 1.0, 0.5), puffer_dress),
    'trench': _O('trench', 'Trench coat', outer_outfit('tee', WAIST, 1.0), trench_dress, keys=('extra', 'outer2', 'metal')),
    'apron': _O('apron', 'Apron', apron_outfit, apron_dress),
    'peacoat': _O('peacoat', 'Peacoat', outer_outfit('tee', WAIST, 1.0), peacoat_dress, keys=('extra', 'metal')),
    'shawl': _O('shawl', 'Shawl', apron_outfit, shawl_dress, keys=('extra', 'outer2')),
    'raincoat': _O('raincoat', 'Raincoat', outer_outfit('tee', WAIST, 1.0), raincoat_dress),
})

# ---- the shoes (rollout batch 1): today's four kinds on the base's bare feet, every facing and clip. The rig's own shoe (style2x:
# the foot's pose, heel strike, push-off, the planted foot on its ground point) in the shoe's colour, a sole, a lit top; boots carry
# the shoe up the shin (the leg's own outline: a boot hugs it) to a rim
# Round 2 (the critic's 5/10: "colour changes on one rig shoe; nothing in the outline tells them apart"): each kind has its own
# outline. The plain shoes (approved, installed) are drawn exactly as in round 1. The others:
#  - wellies: a rubber tube 1 px wider than the shin each side, straight (a cylinder, not the calf's taper), to a hand under the
#    knee, flaring at the top to an open rim seen a little from above (the dark inside beside the leg, the front lip lit to the
#    highlight); a broad rounded toe; a soft rubber shine down the shaft (a highlight streak beside a light one) and on the toe;
#  - riding boots: slim leather following the calf to just under the knee, its top cut higher at the knee's front side on (a
#    Spanish top); a 2-row cuff in the second colour with the outline along its top (the boot is its own part over the leg, so
#    the renderer draws that line, so the cuff is 3 rows: the line and two of colour); a crisp 1 px leather shine; a long narrow toe, a thin sole and a heel block with the arch
#    cut out under the instep side on;
#  - sneakers: a chunky toe (taller, the sole's line kept), a cream sole whose side edge is lit (its own material, floored at the
#    cream's base step: facing down it was shaded grey-mauve and lost at 1x) and a step wider than the upper from the front, a
#    cream toe bumper, cream laces across the tongue (front) and along the instep (side), a cream heel tab from behind.
# Side on, the near boot over the far one gets a lit line inside its outline (LESSONS, shoes stacking: the walk's passing frames
# merged two near-black boots into one block), and the far boot is a step darker with its leg.
SHOE_KINDS = {'shoes': dict(label='Shoes', sole='deep'),
              'wellies': dict(label='Wellies', sole='deep', boot='welly'),
              'sneakers': dict(label='Sneakers', sole='shoes2', sneaker=True),
              'ridingboots': dict(label='Riding boots', sole='deep', boot='riding')}
BOOT = {
    # top: the rim's place down the shin (a share of its length from the knee); grow: px past the shin each side; flare: px more at
    # the rim; straight: a tube (the top's width all the way down) or the calf's taper; spanish: px the top rises at the leg's front
    # side on; cuff: rows of the second colour under the top
    # (shoes round 4, the critic: the welly approved at 6, its polish: one streak a boot, never 2-3 parallel dashes that read as tape,
    # no lone sheen pixel; the riding boot read as a black lace-up work boot: its tan dashes made a V/X of laces and front on the cuff a
    # sock's band) shine 1: one line down the shaft, no light line beside it; the riding boot's line at its own light step on a shaft
    # held at its base (c2_shoeb), its cuff a fold of leather 0.6 px proud of the shaft with a dark line under it. The line is the
    # leather's own HIGHLIGHT step (line_mat), never the second colour: its light step is 0.06-0.09 luma over the fill on a dark leather and
    # did not show at 1x (tried on the near-black and on a dark brown)
    'welly': dict(top=0.24, grow=1.0, grow_side=0.8, flare=0.6, straight=True, open=True, cuff=0, spanish=0.0, shine=1, sheen=True,
                  foot=dict(heel=2.9, toe=2.8, ext=0.5, ank=(3.1, 2.6))),
    'riding': dict(top=0.28, grow=0.5, flare=0.0, straight=False, open=False, cuff=3, spanish=3.2, shine=1, swell=0.8, line=True,
                   cuff_flare=0.6, fill='c2_shoeb', line_mat='c2_shoeg', shade_side=True, sit_rise=2.0, no_toe_glint=True, foot=dict(heel=2.6, toe=1.8, ext=1.0, ank=(2.7, 2.4))),
}
SNEAKER_FOOT = dict(heel=2.8, toe=2.9, ext=0.5, ank=(3.0, 2.6))
LIGHT_DIR = (-0.6, -0.8)   # the light's side on the screen (top left), for the shines
def bottom_rows(m, n):
    return m & ~shift(m, 0, -n)

def shin_axis(k0, a0):
    """per pixel: along the shin from the knee (px, unclipped), across it (px, + toward the light's side), and its length"""
    L = max(1e-6, math.dist(k0, a0)); ux, uy = (a0[0] - k0[0]) / L, (a0[1] - k0[1]) / L
    nx, ny = -uy, ux
    if nx * LIGHT_DIR[0] + ny * LIGHT_DIR[1] < 0: nx, ny = -nx, -ny
    along = (PX - k0[0]) * ux + (PY - k0[1]) * uy; across = (PX - k0[0]) * nx + (PY - k0[1]) * ny
    return along, across, L

def shoe_of(F, w):
    """the shoe part of leg w ('L'/'R' front and back, 'n'/'f' side on)"""
    if F.side: return part(F, 'shoe_' + {'n': 'near', 'f': 'far'}[w])[0]
    return [p for p in F.parts if p.name == 'shoe' and getattr(p, 'side', None) == w][0]

def side_foot(F, w, cfg):
    """side on: the foot drawn again from the rig's heel, toe and ankle with the kind's own radii; the toe and heel grow upward, so
    the sole keeps its line on the ground (the shoe-plant check)"""
    J = F.rig['J']; h = (F.X(J['heel_' + w][0]), J['heel_' + w][1]); t = (F.X(J['toe_' + w][0]), J['toe_' + w][1])
    a = (F.X(J['ank_' + w][0]), J['ank_' + w][1])
    L = max(1e-6, math.dist(h, t)); u = ((t[0] - h[0]) / L, (t[1] - h[1]) / L)
    t2 = (t[0] + u[0] * cfg['ext'], t[1] + u[1] * cfg['ext'])
    h2 = (h[0], h[1] - (cfg['heel'] - 2.7)); t2 = (t2[0], t2[1] - (cfg['toe'] - 2.3))
    m = cap_mask(h2, t2, cfg['heel'], cfg['toe']) | ell_mask(a[0], a[1] + 0.8, *cfg['ank'])
    return m, h, t2, a

def front_foot(p, kind):
    """facing S and N: the rig's foot reshaped by rows (its bottom row kept): wider and rounder (wellies), a sole a step wider
    than the upper (sneakers), a narrow toe (riding boots)"""
    m = p.mask; ys = np.nonzero(m.any(1))[0]
    if not len(ys): return m
    y0, y1 = ys.min(), ys.max(); Y = np.arange(H)[:, None]
    wide = m | shift(m, 1, 0) | shift(m, -1, 0)
    if kind == 'wellies': return np.where(Y < y1, wide, m)
    if kind == 'sneakers': return np.where(Y >= y1 - 1, wide, m)
    narrow = m & shift(m, 1, 0) & shift(m, -1, 0)
    return np.where(Y >= (y0 + y1) / 2.0 + 0.5, narrow, m)

BOOT_HEMS = ('shortshorts', 'shorts', 'miniskirt')   # the bottoms with v2 art whose hems a boot's top must keep clear of
def real_hems(F):
    """per bottom in BOOT_HEMS with a cached layer, this frame: (its cloth on the legs, the skin as it is composed over the base),
    H rows. (Round 4: the last cloth row per column read the hem's outline the boot covers as the hem, so a 1-row line of skin between
    the hem and the boot's top passed the search: the male body's mini skirt at sit S, held, read as a garter. The search now tests the
    rows themselves, as boot-gap does)"""
    c, i = F.frame; out = []; sk = keys_of(*SKIN_SLOTS)
    A = base_of(F.body, c, F.fac, i)['A'][:FH]
    for g in BOOT_HEMS:
        if not os.path.exists(pkl('g', g, F.body)): continue
        L = layer_of(g, F.body, c, F.fac, i); cl = np.zeros((H, W), bool); skn = np.zeros((H, W), bool)
        cl[:FH] = (L[..., 3] > 0) & ~in_set(L, sk); cl[:90] = False
        skn[:FH] = in_set(comp(A, L), sk)
        out.append((cl, skn))
    return out

def boot_shaft(F, kind, cfg, leg, h0, k0, a0, w):
    """the shaft as its own part over its leg: (mask, the inside of an open rim, the lip, the cuff, along, across, the shaft's
    length, the top, the top's half-width, the tube)"""
    d = S.DIM[F.body]
    along, across, L = shin_axis(k0, a0)
    rk, ra = (d['shin'], d['shin'] - 0.6) if F.side else (d['shin'] + 0.2, d['shin'] - 0.6)
    r = lambda a_: rk + (ra - rk) * np.clip(a_ / L, 0, 1)
    grow = cfg.get('grow_side', cfg['grow']) if F.side else cfg['grow']
    def shape(top):
        Rtop = r(top) + grow
        R = (Rtop if cfg['straight'] else r(along) + grow) + cfg['flare'] * np.clip(1.0 - (along - top) / 1.6, 0, 1)
        if cfg.get('swell'): R = R + cfg['swell'] * np.exp(-((along / L - 0.38) / 0.16) ** 2)   # (round 3: the calf's swell)
        cut = np.full((H, W), top)
        if F.side and cfg['spanish']:   # (the top rises toward the leg's front: the toes' side, the facing)
            front = across if F.fac == 'W' else -across
            if abs(a0[1] - k0[1]) < 0.5 * L: front = np.zeros((H, W))   # (a shin lying near level, the kneel's: a straight top)
            cut = top - cfg['spanish'] * np.clip(front / Rtop, 0, 1)
        if cfg['cuff'] and cfg.get('cuff_flare'):   # (round 4) the cuff a fold of leather turned down: it stands proud of the shaft, its
            # sides on the boot's own outline (front on, flush with the shaft, it read as a sock's band over the shin)
            R = R + cfg['cuff_flare'] * (along < cut + cfg['cuff'])
        tube = (along >= cut) & (along <= L + 1.5) & (np.abs(across) <= R)
        inside = lip = np.zeros((H, W), bool)
        if cfg['open']:   # the opening seen a little from above: an ellipse round the top, the inside dark
            Rr = Rtop + cfg['flare']; ry = 1.5 if not F.side else 1.2
            E = (across / Rr) ** 2 + ((along - top) / ry) ** 2 <= 1.0
            Eup = (across / Rr) ** 2 + ((along - top + 1.0) / ry) ** 2 <= 1.0
            inside = E & ~(E & ~Eup & (along >= top - 0.3))
            tube |= E
        # (round 2) the leg's own pixels under the top line are the boot's too: the knee's rounded end is wider than the shaft, and its
        # skin peeked out beside the boot's top (sit N's warm line)
        tube |= leg.mask & (along >= cut) & (along <= L + 1.5)
        # the leg shows through the opening (it comes out of the boot), but never as a single row (a foreshortened knee): there the rim
        # stays closed
        show = inside & leg.mask; one = show & ~shift(show, 0, 1) & ~shift(show, 0, -1)
        m = tube & ~(show & ~one)
        if cfg['open']:   # the front lip: the row under the top edge (that edge is the outline the renderer draws against the leg)
            lip = lit_top(m) & (along < top + 2.6) & ~inside
        cuff = m & (along < cut + cfg['cuff']) if cfg['cuff'] else np.zeros((H, W), bool)
        return m, inside & m, lip & m, cuff, Rtop, tube
    # (round 2: the top under the kneecap, never on it, at least 2.2 px down the shin on the screen where the shin is foreshortened)
    top0 = min(max(cfg['top'] * L, 2.2), L - 3.0)
    if cfg.get('sit_rise') and F.frame[0] == 'sit' and not F.side:   # (riding boots, at the lock) seated facing us or away, the knee bent,
        # the boot's top rides up to the kneecap: under the lap's shadow a band of shaded shin between the lap and the cuff had the
        # cuff's own value at night (male, sit S: 0.048)
        top0 = max(0.6, top0 - cfg['sit_rise'])
    # (round 2, the critic: a warm 1 px line along the hem at sit N) a hem must never end 2 rows over the boot's top: the one row of
    # skin between two outlines reads as a seam. Where a knee comes toward or away from the camera (sit N, the hurt, the reach's
    # kneel) a hem projects near the boot, so the top moves, by the least it can, against the hems of the bottoms drawn so far (their
    # layers, this frame: a new bottom means cutting the boots again, and boot-gap checks it)
    hems = real_hems(F)
    cols_ = np.arange(W); occ_all = parts_mask(F, lambda n: True)
    def ok(m):
        # (a tall boot is drawn over the bottoms: its top row shows as it is) no column where the row over the boot's top is skin as
        # composed and the row over that the bottom's cloth: a 1-row sliver between two outlines. (The top as it shows: style2x.bolden
        # doubles a dark edge into the empty pixel right of it or under it; a doubled pixel under the skin made the female body's
        # sliver at hoe N5)
        m = m | (~occ_all & (shift(m, 1, 0) | shift(m, 0, 1)))
        has = m.any(0); bt = np.argmax(m, axis=0); bad = np.zeros(W, bool)
        y1, y2 = np.clip(bt - 1, 0, H - 1), np.clip(bt - 2, 0, H - 1)
        for cl, skn in hems:
            bad |= has & (bt >= 2) & skn[y1, cols_] & cl[y2, cols_]
        return not bad.any()   # (round 4: one column allowed a boot let two boots' columns add up to 3 px on a held frame)
    best = None
    # (up to 4 px up the shin, under the hems: seated, a boot rides up; at most 2 px down: lower, sit W's welly sank to the ankle.
    # Where a bottom's bared skin is drawn over the boot's top (the base's grey shorts project onto the shin's top in sit N, the hurt
    # and the reach's kneel) no top clears it: the boots would have to be drawn over the bottoms; boot-gap lists those frames)
    for dt in sorted(np.arange(-4.0, 2.01, 0.5), key=lambda v: (abs(v), v > 0)):
        t = top0 + dt
        if t < 0.6 or t > L - 2.5: continue
        res = shape(t)
        if ok(res[0]): best = (t, res); break
    t, res = best if best else (top0, shape(top0))
    m, ins, lip, cuff, Rtop, tube = res
    return m, ins, lip, cuff, along, across, L, t, Rtop, tube

def shoe_dress(kind):
    k = SHOE_KINDS[kind]
    def f(F):
        if k.get('boot') or k.get('sneaker'): return shoe_dress2(F, kind, k)
        for p in F.parts:
            if not p.name.startswith('shoe'): continue
            m = p.mask; pat = np.zeros((H, W), int); sole = bottom_rows(m, 2)
            if k['sole'] == 'deep': pat[sole] = -2   # (the sole, the leather's deep step)
            pat[lit_top(m) & ~sole] = 1                # (the lit instep)
            addpat(p, pat)
    return f

def shoe_dress2(F, kind, k):
    cfg = BOOT.get(k.get('boot')); back = F.fac == 'N'
    near_parts, far_parts, boots = [], [], []
    Fb = S.build(F.body, F.fac, F.frame, 'base_' + F.body, None)   # (the bare feet: every shoe covers its own, whatever its shape, since a
    # layer cannot take away a pixel of the bare foot the base draws)
    bare = {(getattr(p, 'side', None) if not F.side else {'shoe_near': 'n', 'shoe_far': 'f'}.get(p.name)): p.mask for p in Fb.parts if p.name.startswith('shoe')}
    tl = ndi.binary_dilation(tool_mask(F), iterations=1)   # (what a boot adds past the leg and the bare foot yields to a tool there, grown
    # 1 px, as the skirt's drape: the game stacks the tool's front part over the layer; the can held at the far hip met a shaft W0)
    for leg, h0, k0, a0, w in legs_of(F):
        sp = shoe_of(F, w); far = F.side and w == 'f'
        # the foot
        m0 = sp.mask.copy()
        if F.side:
            fcfg = cfg['foot'] if cfg else SNEAKER_FOOT
            m, heel, toe, ank = side_foot(F, w, fcfg); sp.mask = m
        else:
            sp.mask = front_foot(sp, kind); heel = toe = ank = None
        sp.mask = sp.mask & ~(tl & ~m0)
        m = sp.mask; pat = np.zeros((H, W), int); rules = []
        ys = np.nonzero(m.any(1))[0]; y1 = ys.max() if len(ys) else 0
        if kind == 'sneakers':
            sole = bottom_rows(m, 2)
            if F.side: sole &= (m.sum(0) >= 4)[None, :]   # (round 3: sitting side on the sole ran past the heel and toe as a pale slab:
            # it lies only under the foot's full height)
            rules.append((sole, 'c2_sole2'))
            pat[sole & ~shift(sole, 0, 1)] = 1                     # (its side edge lit, the top row of the sole)
            if F.side:   # the toe bumper: the toe's end over the sole, cream; the laces: dots along the instep
                along_f = ((PX - heel[0]) * (toe[0] - heel[0]) + (PY - heel[1]) * (toe[1] - heel[1])) / max(1e-6, math.dist(heel, toe)) ** 2
                bump = m & ~sole & (along_f > 0.86) & (PY > toe[1] - 1.6)
                rules.append((bump, 'c2_sole2'))
                inst = lit_top(m) & ~sole & (along_f > 0.30) & (along_f < 0.78)
                xs = np.nonzero(inst.any(0))[0]
                dots = np.zeros((H, W), bool)
                for x in xs:
                    if (x - xs.min()) % 2 == 0: dots[:, x] = inst[:, x]
                rules.append((dots, 'c2_sole2')); pat[dots] += 1
            elif not back:   # facing S: two lace bars across the tongue
                ax = J_ank(F, w)[0]; ay = int(math.floor(J_ank(F, w)[1]))
                lace = np.zeros((H, W), bool)
                for yy in (ay - 1, ay + 1):
                    if 0 <= yy < H: lace[yy] = np.abs(PX[yy] - ax) <= 1.6
                lace &= m & ~sole; rules.append((lace, 'c2_sole2')); pat[lace] += 1
            else:   # from behind: a cream heel tab at the collar's middle
                ax = J_ank(F, w)[0]; top_ = ys.min() if len(ys) else 0
                tab = m & (np.abs(PX - ax) <= 1.1) & (PY >= top_ + 1) & (PY < top_ + 3.5)
                rules.append((tab, 'c2_sole2'))
        else:
            # boots: the sole the leather's deep step (wellies: 2 rows of tread; riding boots: a thin sole and a heel block)
            if kind == 'wellies': pat[bottom_rows(m, 2)] = -2
            else:
                pat[bottom_rows(m, 1)] = -2
                if F.side:   # the heel block 2 rows at the back, and the arch cut out under the instep
                    along_f = ((PX - heel[0]) * (toe[0] - heel[0]) + (PY - heel[1]) * (toe[1] - heel[1])) / max(1e-6, math.dist(heel, toe)) ** 2
                    pat[bottom_rows(m, 2) & (along_f < 0.22)] = -2
                    arch = bottom_rows(m, 1) & (along_f > 0.30) & (along_f < 0.52)
                    if F.rig['contact'].get(w): pat[arch] = -4   # (painted dark, not cut away: a layer cannot remove the bare foot under it)
            # the toe's glint (the shine's end): two pixels on the toe's lit top
            if F.side:   # (inside the toe, never on its edge: on the edge it read as spikes)
                inner = m & shift(m, 1, 0) & shift(m, -1, 0) & shift(m, 0, -1) & shift(m, 0, 1)
                tg = shift(lit_top(m), 0, 1) & inner & (np.hypot(PX - toe[0], PY - toe[1]) < 3.4)
                ys_, xs_ = np.nonzero(tg); o_ = np.argsort(np.hypot(xs_ + 0.5 - toe[0], ys_ + 0.5 - toe[1]))[2:]
                tg[ys_[o_], xs_[o_]] = False
            else:
                tg = np.zeros((H, W), bool)
                if len(ys) and not back:
                    yy = y1 - 3; xs = np.nonzero(m[yy])[0] if 0 <= yy < H else []
                    if len(xs): tg[yy, xs.min() + 1:xs.min() + 3] = True
            # (round 4: the riding boot's second colour on its cuff only; its glints the leather's own light step)
            toe_rule = (rules, len(rules), pat, tg); rules.append((tg, 'c2_sheen' if (cfg or {}).get('sheen') else (cfg or {}).get('line_mat', 'c2_shoel'))); pat[tg] = 3
        sp.mat = (lambda base, rules: (lambda mm: _apply(base(mm), mm, rules)))(sp.mat, rules)
        sp.pattern = pat
        if F.side: (far_parts if far else near_parts).append(sp)
        if not cfg: continue
        # the shaft
        bm, ins, lip, cuff, along, across, L, top, Rtop, tube = boot_shaft(F, kind, cfg, leg, h0, k0, a0, w)
        bm = bm & ~(tl & ~leg.mask)
        # one boot: inside the shaft's tube the foot gives way to the shaft (its shading carries down to the sole; the foot's own lit
        # instep across it read as a seam), so the foot shows as the toe forward of it and the sole under it
        keep = bottom_rows(sp.mask, 2)   # (the sole's two rows stay the foot's: the planted-shoe drift check compares them)
        sp.mask = sp.mask & ~(tube & (along <= L + 1.5) & ~keep)
        if not sp.mask.any(): sp.mask = keep
        sp.mask = sp.mask | bare.get(w, np.zeros((H, W), bool))
        bpat = np.zeros((H, W), int); brules = []
        bpat[ins] = -4
        # (round 3: every glint its own colour, well over the dark fill; round 4: the riding boot's line in the leather's own ramp)
        gl = 'c2_sheen' if cfg.get('sheen') else cfg.get('line_mat', 'c2_shoel')
        if cfg['open']: brules.append((lip, 'c2_shoeg')); bpat[lip] = 3   # (the rim on the boot's own highlight: in the sheen it read as piping)
        ucl = np.zeros((H, W), bool)
        if cfg['cuff']:
            brules.append((cuff, 'c2_shoe2'))
            bpat[cuff & ~shift(cuff, 0, 1)] = 1   # (its top row, just under the outline, lit)
            # (round 4) the fold's dark line under the cuff, on the shaft: the cuff is leather turned down, not a band on the shin
            ucl = bm & ~cuff & shift(cuff, 0, 1); bpat[ucl] = -3
        # the shine: ONE line down the shaft on the light's side (rubber: the sheen; leather: from under the cuff to the ankle), over the
        # foot's upper too where the foot is drawn over the shaft (front on the foot covers the shaft's lower half: the line was hidden)
        sx = 0.42 * Rtop
        ln = (bm | sp.mask) & ~ins & ~lip & ~cuff & ~ucl & (along < L + 1.2) & ~bottom_rows(sp.mask, 2)
        if cfg['open']: ln &= along > top + 2.0
        hi = ln & (np.abs(across - sx) < 0.5)   # (each material held at one step: no pattern needed)
        line_i = len(brules); brules.append((hi & bm, gl)); foot_i = len(rules); rules.append((hi & sp.mask, gl))
        U = (bm | sp.mask) & ~ins & ~cuff & ~ucl & (along < L + 1.2) & ~bottom_rows(sp.mask, 2) & ~hi   # (the shadow side's reach)
        bz = min(leg.z + 0.5, sp.z - 0.05)
        bp = F.add('boot', bm, mat_split(brules, cfg.get('fill', 'c2_shoe')), n_cap(k0, a0, Rtop + 0.6, Rtop + 0.4, 0.8), bz, contour=2,
                   shift=getattr(leg, 'shift', 0), pattern=bpat)
        bp.side = w; boots.append((bp, sp, brules, line_i, rules, foot_i, gl, hi, w, toe_rule, U))
        sp.nocontour = tuple(getattr(sp, 'nocontour', ())) + ('boot',)   # (the foot and its shaft are one boot: no seam)
        if F.side: (far_parts if far else near_parts).append(bp)
    if F.side and near_parts and far_parts and not (cfg or {}).get('shade_side'):   # (the riding boots at the lock: one shine a piece;
        # their shadow side and the far boot's step down part the pair, and a lit line beside the shadow side melted into a lone pixel)
        # the near boot over the far one: a lit line just inside the outline the renderer draws between them
        nm = np.zeros((H, W), bool); fm = np.zeros((H, W), bool)
        for p in near_parts: nm |= p.mask
        for p in far_parts: fm |= p.mask
        K4 = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)
        edge = nm & ndi.binary_dilation(fm & ~nm, structure=K4)
        ring = nm & ndi.binary_dilation(edge, structure=K4) & ~edge & ~ndi.binary_dilation(~nm & ~fm, structure=K4)
        lab, k_ = ndi.label(ring, structure=np.ones((3, 3), bool))
        for j in range(1, k_ + 1):
            if (lab == j).sum() < 2: ring[lab == j] = False   # (no lone pixel: the speckle check)
        for p in near_parts:
            r_ = ring & p.mask & (p.name == 'boot' or not cfg)   # (round 3: along the shaft only; round the foot it zigzagged)
            # (round 3: a real light step, its own colour; round 4: the welly's in its own highlight, the riding boot's in its own light
            # step: in the sheen beside the streak, idle W read as 2-3 parallel dashes of tape)
            pm_ = 'c2_shoeg' if (cfg or {}).get('sheen') else 'c2_shoel'
            if r_.any(): p.mat = (lambda base, r_, pm_: (lambda mm: _apply(base(mm) if callable(base) else np.where(mm, MAT_ID[base], -1), mm, [(r_, pm_)])))(p.mat, r_, pm_)
    # (round 4) ONE streak a boot, as it shows: what the parts in front leave of the line, its largest 8-connected piece if 3 px or more
    # (the cut pieces were lone sheen pixels that flickered on the walk N). Side on the far boot, in the near one's shade, has none; a
    # welly with its streak showing has no toe glint (two pale dashes on one boot read as tape)
    bm_of = lambda q: q.mask & ~sp_any
    sp_any = parts_mask(F, lambda n: n.startswith('shoe'))
    def shown(q):
        occ = np.zeros((H, W), bool)
        for p in F.parts:
            if p is not q and p.z > q.z: occ |= p.mask
        return q.mask & ~occ
    for bp, sp, brules, li, frules, fi, gl, hi, w, toe, U in boots:
        far = F.side and w == 'f'; vb, vf = shown(bp), shown(sp)
        if cfg.get('shade_side'):   # (riding boots, at the lock: the critic's first fix) a 1 px shadow side down the shaft's right edge (away
            # from the light), just inside the outline as the boot shows, in the leather's deep step: the shaft reads as a round tube, and on a
            # white dye a stiff boot, never a sock's flat pale column. Pieces under 2 px dropped (a lone deep pixel at the axe's W1)
            vis = (bp.mask & ~sp.mask & vb) | (sp.mask & vf)
            sd = U & vis & shift(vis & ~shift(vis, -1, 0), -1, 0)
            lab, n_ = ndi.label(sd, structure=np.ones((3, 3), bool))
            for j in range(1, n_ + 1):
                if (lab == j).sum() < 2: sd[lab == j] = False
            brules.append((sd & bm_of(bp), 'c2_shoed')); frules.append((sd & sp.mask, 'c2_shoed'))
        vis = hi & ((bp.mask & ~sp.mask & vb) | (sp.mask & vf)); keep = np.zeros((H, W), bool)
        if not far and vis.any():
            lab, n_ = ndi.label(vis, structure=np.ones((3, 3), bool)); sz = ndi.sum(vis, lab, range(1, n_ + 1)); j = int(np.argmax(sz))
            if sz[j] >= 3: keep = lab == j + 1
        brules[li] = (keep & bp.mask, gl); frules[fi] = (keep & sp.mask, gl)
        # the toe's glint: none on the far boot side on; none where the line shows (one shine a piece: LESSONS; at the riding boots' lock
        # the critic dropped its toe glint side on too)
        rl, ti, tpat, tg = toe
        if far or keep.any() or cfg.get('no_toe_glint'): rl[ti] = (np.zeros((H, W), bool), rl[ti][1]); tpat[tg] = 0

def seam_fix(A, B, keep=None):
    """(batch 2, ruling 2) after the render and its clean pass: a top's fill pixel (its shadow step or lighter) 4-beside a skin fill pixel
    is painted the top's deep step (the renderer's despeckle and the clean pass melted lone seam pixels and a lone contour pixel back
    into the cloth); a seam pixel left alone gets one more beside it along the skin, so no lone pixel flickers. keep: pixels no seam
    goes on (the low-cut's scoop at its lowest point, scoop_knot: skin_seams kept it even, and this pass painted it deep again, a dark
    bar right under the cleavage line)"""
    B = B.copy(); st = step_of(); topk = {}
    keep = np.zeros((H, W), bool) if keep is None else keep
    for sl in ('top_phase0', 'top2'):
        R = [tuple(c) for c in HI.ramp2(pl2x.SLOT[sl], HI.kind2(sl))]
        for c in R[2:]: topk[c] = R[1]
    key = lambda q: tuple(int(v) for v in q[:3])
    cl = np.zeros((H, W), bool); sk = np.zeros((H, W), bool)
    for y, x in zip(*np.nonzero(B[..., 3] > 0)):
        k = key(B[y, x]); v = st.get(k)
        if k in topk: cl[y, x] = True
        elif v and v[1] == 'skin' and v[0] >= 2: sk[y, x] = True   # (skin's deep step is a line already)
    K4 = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)
    fix = cl & ndi.binary_dilation(sk, structure=K4) & ~sk & ~keep[:B.shape[0]]
    near_sk = ndi.binary_dilation(sk, structure=np.ones((3, 3), bool))
    lab, n_ = ndi.label(fix, structure=np.ones((3, 3), bool))
    for j in range(1, n_ + 1):
        cm = lab == j
        if cm.sum() >= 2: continue
        y, x = [int(v[0]) for v in np.nonzero(cm)]
        cand = [(y + dy, x + dx) for dy, dx in ((0, -1), (0, 1), (-1, 0), (1, 0)) if 0 <= y + dy < H and 0 <= x + dx < W and cl[y + dy, x + dx] and not fix[y + dy, x + dx] and not keep[y + dy, x + dx]]
        cand.sort(key=lambda q: not near_sk[q])
        if cand: fix[cand[0]] = True
    for y, x in zip(*np.nonzero(fix)): B[y, x, :3] = topk[key(B[y, x])]
    # no lone pixel left by the seams (the speckle check): a lone seam pixel takes a cloth neighbour into the seam, or with none (a
    # sliver between outlines) turns the outline step; a lone cloth pixel the seams boxed in joins the seam
    rof = {}
    for sl in ('top_phase0', 'top2'):
        R = [tuple(c) for c in HI.ramp2(pl2x.SLOT[sl], HI.kind2(sl))]
        for c in R[1:]: rof[c] = R
    for _ in range(2):
        tm = np.zeros((H, W), bool)
        for y, x in zip(*np.nonzero(B[..., 3] > 0)):
            if key(B[y, x]) in rof: tm[y, x] = True
        for y, x in zip(*np.nonzero(lone(B, tm))):
            R = rof[key(B[y, x])]; nb = [(y + j, x + i) for j, i in ((0, -1), (0, 1), (-1, 0), (1, 0)) if 0 <= y + j < H and 0 <= x + i < W]
            same = [q for q in nb if tm[q] and rof.get(key(B[q])) == R]
            if key(B[y, x]) == R[1]:
                fill = [q for q in same if key(B[q]) in R[2:] and not keep[q]]
                if fill: fill.sort(key=lambda q: not near_sk[q]); B[fill[0]][:3] = R[1]
                else: B[y, x, :3] = R[0]
            elif any(key(B[q]) == R[1] for q in same): B[y, x, :3] = R[1]
            elif same:   # (else the cloth round it, as the clean pass does)
                ks = [key(B[q]) for q in same]; B[y, x, :3] = max(set(ks), key=ks.count)
            else:   # (no neighbour in its own colour's ramp: a trim's pixel boxed in; the top's cloth beside it takes it)
                ks = [key(B[q]) for q in nb if tm[q]]
                if ks: B[y, x, :3] = max(set(ks), key=ks.count)
    return B

def lone_fix(B, slots, A=None):
    """(batch 4) after sliver_fix: a fill pixel of the piece's ramps still with no same-colour 8-neighbour takes the colour most of its
    8-neighbours of the same ramps have (the speckle check: an arm crossing a front edge left 1-2 such pixels). (round 1's fixes) A given:
    the bared skin too, where the garment changed it (a one-piece carries skin: a lone shadow pixel under a puffed sleeve's cast, a skin
    pixel boxed in by outlines at the neck); one with no fill of its ramp beside it takes the outline step its 4-neighbours have most"""
    B = B.copy(); key = lambda q: tuple(int(v) for v in q[:3]); rof = {}
    for sl in slots:
        R = [tuple(c) for c in HI.ramp2(pl2x.SLOT[sl], HI.kind2(sl))]
        for c in R[1:]: rof[c] = R
    m = np.zeros((H, W), bool)
    for y, x in zip(*np.nonzero(B[..., 3] > 0)):
        if key(B[y, x]) in rof: m[y, x] = True
    for y, x in zip(*np.nonzero(lone(B, m))):
        R = rof[key(B[y, x])]
        ks = [key(B[y + j, x + i]) for j in (-1, 0, 1) for i in (-1, 0, 1) if (j or i) and 0 <= y + j < B.shape[0] and 0 <= x + i < W and B[y + j, x + i, 3] > 0 and key(B[y + j, x + i]) in R]
        if ks: B[y, x, :3] = max(set(ks), key=ks.count)
    if A is not None:
        sk = {}; outl = set()
        for sl in SKIN_SLOTS:
            R = [tuple(c) for c in HI.ramp2(pl2x.SLOT[sl], HI.kind2(sl) or 'skin')]
            for c in R[1:]: sk.setdefault(c, R)
            outl.add(R[0])
        for r in ramp_of().values(): outl.add(r[0])
        d = (A[:B.shape[0]] != B).any(-1) & (B[..., 3] > 0); m = np.zeros(d.shape, bool)
        for y, x in zip(*np.nonzero(d)):
            if key(B[y, x]) in sk: m[y, x] = True
        for y, x in zip(*np.nonzero(lone(B, m))):
            R = sk[key(B[y, x])]; nb8 = [(y + j, x + i) for j in (-1, 0, 1) for i in (-1, 0, 1) if (j or i) and 0 <= y + j < B.shape[0] and 0 <= x + i < W]
            ks = [key(B[q]) for q in nb8 if B[q][3] > 0 and sk.get(key(B[q])) == R] \
                or [key(B[q]) for q in nb8 if B[q][3] > 0 and key(B[q]) in sk]   # (or another skin slot's: a 'skin' pixel the shorter
            # sleeve bared inside the base's wrist band, which the game maps to a cuff's colour when one is worn)
            if ks: B[y, x, :3] = max(set(ks), key=ks.count); continue
            o = [key(B[q]) for q in nb8 if abs(q[0] - y) + abs(q[1] - x) == 1 and B[q][3] > 0 and key(B[q]) in outl]
            if o: B[y, x, :3] = max(set(o), key=o.count)
    return B

def nb_lone(A, B, slots):
    """(batch 6) the neck and back pieces: lone_fix, then a fill pixel of the piece's keys still with no same-colour 8-neighbour (none of its
    ramp beside it: a chain's or a strap's end a hand cut off) is left to the base, up to three passes"""
    B = lone_fix(B, slots); fills = keys_of(*slots) - outline_keys(slots)
    for _ in range(3):
        m = lone(B, in_set(B, fills) & (B[..., 3] > 0))
        if not m.any(): break
        B = B.copy(); B[m] = A[:B.shape[0]][m]
    return B

def arm_outline_fix(F, B):
    """(batch 4 round 1's fixes) after the render: every pixel of an arm (its sleeve and its hand) that shows over a part behind it
    (style2x.arm_check's edge: 4-beside a deeper part that is neither arm, hand nor tool) is the outline step of its ramp (STANDARD 8:
    "a dark inner outline all along the overlap"). The renderer's despeckle melts an arm's outline pixel whose outline neighbours lie in
    another material (a robe's cuff, a pinafore's blouse sleeve, the hand out of a wide cuff), so a fuller sleeve's corner over the torso
    lost its line (the arm check, 17/20)"""
    parts = F.parts; pid = np.full((H, W), -1)
    for k in sorted(range(len(parts)), key=lambda k: parts[k].z): pid[parts[k].mask] = k
    limbs = {}
    for k, p in enumerate(parts):
        if hasattr(p, 'limb'): limbs.setdefault(p.limb, []).append(k)
    tools = {k for k, p in enumerate(parts) if p.name in S.TOOL_PARTS}
    out = B.copy(); ro = dict(ramp_of()); key = lambda q: tuple(int(v) for v in q[:3]); hb = B.shape[0]
    for m_ in ('undl', 'undl2'):   # (round 2) and the base's undershirt sleeve under an outer: the top's own layer draws that edge outlined in the
        # game, but in the outer's frame its outline melted where the shawl's cap changed its neighbours (never in the outer's layer: not its keys)
        R_ = [X2.hx(c) for c in RAMPS[m_]]
        for c in R_[1:]: ro.setdefault(c, R_)
    for lb, own in limbs.items():
        bridge = set(own) | {k for l2, v in limbs.items() if l2 != lb for k in v} | tools
        for y, x in zip(*np.nonzero(np.isin(pid, list(own)))):
            if y >= hb or B[y, x, 3] == 0: continue
            zo = parts[pid[y, x]].z
            for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= ny < H and 0 <= nx < W:
                    q = pid[ny, nx]
                    if q >= 0 and q not in bridge and parts[q].z < zo:
                        c = key(B[y, x])
                        if c not in S.OUTLINE_COLS and c in ro: out[y, x, :3] = ro[c][0]
                        break
    return out

def cuff_outline(F, B, slots):
    """(batch 4, the robe's bell sleeves) after the render: the sleeve's cloth 4-beside the hand where the hand comes out of it takes its ramp's
    outline step. The hand draws no contour against its own arm (one limb, STANDARD 4), so only the cloth's seam parted them; from behind in
    white by moonlight the seam (the deep step) had the shaded hand's value. A wide sleeve's opening against the hand is a hard overlap of
    two materials, which takes the outline step"""
    B = B.copy(); key = lambda q: tuple(int(v) for v in q[:3]); rof = {}
    for sl in slots:
        R = [tuple(c) for c in HI.ramp2(pl2x.SLOT[sl], HI.kind2(sl))]
        for c in R[1:]: rof[c] = R
    nm = pl2x.top_names(F)[:B.shape[0]]; hand = np.char.startswith(nm.astype(str), 'hand') & in_set(B, keys_of(*SKIN_SLOTS))
    near = ndi.binary_dilation(hand, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)) & ~hand & np.char.startswith(nm.astype(str), 'arm')
    for y, x in zip(*np.nonzero(near)):
        R = rof.get(key(B[y, x]))
        if R is not None: B[y, x, :3] = R[0]
    return B

def sliver_fix(B, slots):
    """(batch 2, the ten tops) after seam_fix: a fill pixel of the top's own ramps with no same-colour 8-neighbour and none of its
    ramp's fills 4-beside it (a sliver of collar or yoke boxed in by outlines where an arm crosses: the speckle check) takes its ramp's
    outline step"""
    B = B.copy(); key = lambda q: tuple(int(v) for v in q[:3]); rof = {}
    for sl in slots:
        R = [tuple(c) for c in HI.ramp2(pl2x.SLOT[sl], HI.kind2(sl))]
        for c in R[1:]: rof[c] = R
    m = np.zeros((H, W), bool)
    for y, x in zip(*np.nonzero(B[..., 3] > 0)):
        if key(B[y, x]) in rof: m[y, x] = True
    for y, x in zip(*np.nonzero(lone(B, m))):
        R = rof[key(B[y, x])]
        nb = [(y + j, x + i) for j, i in ((0, -1), (0, 1), (-1, 0), (1, 0)) if 0 <= y + j < B.shape[0] and 0 <= x + i < W]
        if not any(B[q][3] > 0 and key(B[q]) in R[1:] for q in nb): B[y, x, :3] = R[0]
    return B

def boot_trim(F, L):
    """(shoes round 4) a tall boot is drawn over the bottoms, so its layer must not carry skin outside the boot: the knee's skin
    the boot frame only re-shaded beside its top (its outline next to it) painted a row of skin over the mini skirt's hem at the male
    body's sit S, held: a garter. Its skin is kept only inside the boot (the leg seen through a welly's open top). (layer, trimmed)"""
    own = parts_mask(F, lambda n: n == 'boot' or n.startswith('shoe'))
    trim = (L[..., 3] > 0) & in_set(L, keys_of(*SKIN_SLOTS)) & ~own
    L = L.copy(); L[trim] = 0
    return L, trim

def skirt_trim(F, A, L, legs_only=False):
    """(batch 3 round 2) a skirt drawn over tall boots (OVER_BOOTS) must not carry skin a boot's top can lie under. Its cloth covers
    everything the base's shorts drew (skirt_dress), so it needs no bared skin: the skin it only re-shaded (the hem's shadow, a leg's
    outline turned skin under the hem, the legs drawn without their patterns) is left to the base, as boot_trim does; no-underwear and
    cloth-fit prove it. (layer, trimmed). legs_only (batch 4 round 1's fixes, a one-piece): the skin where an upper-body part is on top
    (an arm, a hand, the neck) is kept, since no boot reaches it; trimmed there too, a puffed sleeve's cast on the arm lost its lower pixel
    and left its top one alone (the speckle check)"""
    hide = in_set(A, {X2.hx(c) for c in RAMPS['undl2']} | {X2.hx(c) for c in RAMPS['undl']})   # (a pixel that hides the base's own
    # shorts stays: style2x.bolden's doubled outline beside the leg, which extract paints)
    trim = (L[..., 3] > 0) & in_set(L, keys_of(*SKIN_SLOTS)) & ~hide
    if legs_only:   # (the upper body's skin kept, except where a tall boot's own layer draws the boot: a hand reaching to the ground at the
        # reach lies over the leg where the boot is drawn in front of it. Trimmed by a shape instead (any leg, a lower leg), the hands
        # hanging by the thigh or resting on the lap lost half their sliver past a wide sleeve, which went lone. Trimmed as before: the
        # legs, and an outline extract paints into empty space beside them)
        c, i = F.frame; boots = np.zeros(L.shape[:2], bool)
        for k in TALL_BOOTS:
            if os.path.exists(pkl('g', k, F.body)):
                Lk = layer_of(k, F.body, c, F.fac, i); hk = min(Lk.shape[0], L.shape[0])
                boots[:hk] |= ((Lk[..., 3] > 0) & ~in_set(Lk, keys_of(*SKIN_SLOTS)))[:hk]
        up = parts_mask(F, lambda n: n.startswith(('arm', 'hand')) or n in ('neck', 'head', 'ear', 'torso', 'bust'), top=True)[:L.shape[0]]
        trim &= ~(up & ~boots)
    L = L.copy(); L[trim] = 0
    return L, trim

def sock_fill(F, B, L):
    """(batch 3) a sock layer carries every pixel of the sock as it shows, even one the base's own ankle band has in the same colour
    (a layer is cut from what differs, and the game draws the base's bands as skin under a sock layer, clothes2.js wdMaps2: those would
    be holes)"""
    vis = (pl2x.top_names(F)[:B.shape[0]] == 'sock') & (B[..., 3] > 0) & in_set(B, keys_of('ankle'))
    L = L.copy(); L[vis] = B[vis]
    return L

def sock_trim(L, F=None, A=None):
    """(batch 3) a sock layer keeps only its own pixels (the ankle band's keys it is drawn in): the leg's skin it only re-shaded beside
    it (the knee's or the shin's keys) is left to the base, since the game maps those bands to the socks' colour for a crew or knee sock
    and they would show above its clean top. (round 3, the ankle sock: F and A given) its top lies under the base's own ankle band, and
    the band's pixels the frame re-shaded over it (ankle keys in the base too, outside the sock's parts) took the sock's colour in the
    game, a 3-4 px fringe over its top seated facing S: those are left to the base; its outline stays wherever it lies. (layer, trimmed)"""
    trim = (L[..., 3] > 0) & ~in_set(L, keys_of('ankle'))
    if F is not None and A is not None:
        own = parts_mask(F, lambda n: n == 'sock')[:L.shape[0]]; ol = {tuple(HI.ramp2(pl2x.SLOT['ankle'], HI.kind2('ankle'))[0])}
        trim |= (L[..., 3] > 0) & ~own & ~in_set(L, ol) & in_set(A[:L.shape[0]], keys_of('ankle'))
    L = L.copy(); L[trim] = 0
    return L, trim

def J_ank(F, w):
    a = F.rig['J']['ank_' + w]; return (F.X(a[0]) if F.side else a[0], a[1])

def _apply(out, m, rules):
    for mk, mt in rules: out = np.where(m & mk & (out >= 0), MAT_ID[mt], out)
    return out

for _k, _v in SHOE_KINDS.items():
    GARMENTS[_k] = dict(slot='shoes', label=_v['label'], outfit=(lambda sole: (lambda b: dict(shoes='c2_shoe', sole=sole, bare=False)))('c2_shoe2' if _v['sole'] == 'shoes2' else 'c2_shoe'),
                        dress=shoe_dress(_k), mats=('c2_shoe', 'c2_shoe2'), keys=('shoes', 'shoes2'))
SHOES = list(SHOE_KINDS)
SHOE_DRIFT = ('idle', 'sit', 'axe', 'pick', 'hoe', 'can', 'rod', 'strike')   # the clips whose feet stay planted (the drift check)
def shoe_plant(gid, b, plant=None):
    """(frames, [faults]): each frame's lowest opaque row with the shoes on against the bare base's"""
    n, bad = 0, []
    for c in ('idle', 'walk', 'run', 'sit'):
        for fac in FACINGS:
            for i in range(pl2x.CLIPS[c]['n']):
                A = base_of(b, c, fac, i)['A'][:FH]; L = layer_of(gid, b, c, fac, i)
                if plant == (c, fac, i): L = shift(L, 0, -2)
                low = lambda a: int(np.nonzero(a[..., 3].any(1))[0].max())
                d = low(L) - low(A); n += 1   # (the shoe's own lowest row against the bare foot's)
                if d not in (0, 1): bad.append(f'{c} {fac}{i}: {d:+d} px')
    return n, bad

def shod(pieces):
    """a look's pieces with shoes on (the plain shoes, unless one of the shoe kinds is the piece)"""
    return list(pieces) + ([] if any(g in SHOE_KINDS for g in pieces) else ['shoes'])
HATS = {'cowboy': dict(slot='hat', label='Cowboy hat', parts=cowboy_parts, keys=('hatColor', 'hat2'))}

def outfit_name(gid, b):
    setup()
    n = f'c2_{gid}_{b}'
    if n not in S.OUTFITS:
        o = base_outfit(b); o.update(GARMENTS[gid]['outfit'](b)); S.OUTFITS[n] = o
    return n

def build(gid, body, fac, clip, i):
    """the figure with the garment on (gid None: the base)"""
    setup()
    if clip == 'strike': S.WEAPON[0] = 'club'
    if gid is None:
        F = S.build(body, fac, (clip, i), 'base_' + body, None)
    else:
        F = S.build(body, fac, (clip, i), outfit_name(gid, body), None)
        GARMENTS[gid]['dress'](F)
    pl2x.slotify(F)
    return F

def draw(F):
    return S.draw(F.body, F.fac, F.frame, F.oname, None, F)

def body_layer(F):
    """the frame as the game's body sheet has it (a tool clip's body layer: the tool split off), 96 x FH"""
    im = draw(F)
    if pl2x.CLIPS[F.frame[0]].get('tool'):
        back, lay, front = pl2x.tool_layers(F, im, neutral=F.frame[0] == 'strike')
        return lay[:FH].copy()
    return np.array(im)[:FH].copy()

# ---------------------------------------------------------------- hats: drawn like the hair (hair2v.py), locked to the head
KIND = {'head': 1, 'ear': 2}
CUT_RGBA = (255, 0, 255, 255)   # the composer's hair cut (PIPELINE 5: new hats mark their cut in #ff00ff)
CUT_REACH = 12                  # px round the head and the crown in which the hair above the brim's line is cut

def hparts(F, hid):
    out = []
    for name, m, mat, nrm, z, pat in HATS[hid]['parts'](F):
        p = X2.Part(name, m, mat, nrm, z, contour=2, pattern=pat); out.append(p)
    return out

def rend(F, parts):
    return np.array(S.bolden(X2.render(parts, (), [], bold=True)))

def head_off(F):
    sx = -1 if F.mir else 1; return sx * F.hox, F.hy

_HSPR = {}
def hat_sprite(hid, body, F0):
    """the hat on F0's head (its facing and pitch), drawn on the bald head (no face marks: the hat lies over them): {rgba, z,
    kind (0 the hat, 3 the hair cut), off}"""
    key = (hid, body, F0.fac, F0.pitch)
    if key in _HSPR: return _HSPR[key]
    F = S.build(body, F0.fac, F0.frame, 'base_' + body, None)
    head = [p for p in F.parts if p.name in KIND]; hp = hparts(F, hid)
    A = rend(F, head); B = rend(F, head + hp)
    z = np.full((H, W), -1e9, np.float32); own = np.zeros((H, W), bool)
    for p in sorted(head + hp, key=lambda q: q.z):
        z[p.mask] = p.z; own = np.where(p.mask, p.name.startswith('hat'), own)
    hat = ((A != B).any(-1) | own) & (B[..., 3] > 0)
    rgba = np.where(hat[..., None], B, 0).astype(np.uint8); kind = np.where(hat, 0, -1).astype(np.int8)
    # the hair cut: above the brim's lowest row, round the head and the crown, where the hat isn't
    hd = np.zeros((H, W), bool)
    for p in head + hp: hd |= p.mask
    near = ndi.binary_dilation(hd, iterations=CUT_REACH)
    bl = brim_line(F, [(p.name, p.mask) for p in hp]); cut = np.zeros((H, W), bool)
    for x, y in bl.items(): cut[:y + 1, x] = True
    cut &= near & ~hat
    rgba[cut] = CUT_RGBA; kind[cut] = 3
    out = dict(rgba=rgba, z=np.where(hat, z, -1e9).astype(np.float32), kind=kind, off=head_off(F))
    _HSPR[key] = out
    return out

def zmap(F):
    """the frame's top part's depth per pixel, the tool left out"""
    z = np.full((H, W), -1e9, np.float32)
    for p in sorted(F.parts, key=lambda q: q.z):
        if p.name in S.TOOL_PARTS: continue
        z[p.mask] = p.z
    return z

def hat_paste(sp, F, fz=None):
    """the sprite on frame F: moved by the head's whole-pixel offset, cut only where a part with a higher depth is in front (a
    hand at the face); the tool is its own layer, so the hat under it is kept"""
    fz = zmap(F) if fz is None else fz
    (x, y), (x0, y0) = head_off(F), sp['off']; dx, dy = int(x - x0), int(y - y0)
    out = np.zeros((H, W, 4), np.uint8)
    ys, xs = np.nonzero(sp['rgba'][..., 3]); y2, x2 = ys + dy, xs + dx
    ok = (y2 >= 0) & (y2 < H) & (x2 >= 0) & (x2 < W); ys, xs, y2, x2 = ys[ok], xs[ok], y2[ok], x2[ok]
    sk = sp['kind'][ys, xs]; keep = (sk == 3) | (sp['z'][ys, xs] > fz[y2, x2])
    out[y2[keep], x2[keep]] = sp['rgba'][ys[keep], xs[keep]]
    return out

_HREF = {}
def hat_ref(body, fac, pitch, clip, i):
    """the first frame with this facing and pitch (the idle's for the level head), as hair2v.pitch_ref"""
    k = (body, fac, pitch)
    if k not in _HREF: _HREF[k] = (clip, i)
    return _HREF[k]

# ---------------------------------------------------------------- the layers, frame by frame
def frames_all():
    for c in pl2x.DRAWN:
        for fac in FACINGS:
            for i in range(pl2x.CLIPS[c]['n']): yield c, fac, i

GROUP_OF = {c: pl2x.CLIPS[c]['group'] for c in pl2x.CLIPS}
def allowed_keys(gid):
    G = GARMENTS[gid] if gid in GARMENTS else HATS[gid]
    return keys_of(*G['keys']) | (set() if G.get('noskin') else keys_of(*SKIN_SLOTS))   # (batch 4: an outer never carries skin)

GREYS = None
def greys():
    global GREYS
    if GREYS is None: GREYS = {X2.hx(c) for c in RAMPS['undl'] + RAMPS['undl2']}
    return GREYS

def in_set(a, cols):
    """a boolean map: each pixel's colour is in cols"""
    key = (a[..., 0].astype(np.int64) << 16) | (a[..., 1].astype(np.int64) << 8) | a[..., 2]
    return np.isin(key, np.array([(r << 16) | (g << 8) | b for r, g, b in cols], np.int64)) & (a[..., 3] > 0)

def clean(A, B, keys):
    """the garment frame's last pass (STANDARD 6.3, as the renderer's before its stamps): a fill pixel the garment changed that has no
    same-colour 8-neighbour takes the colour most of its 4-neighbours in the garment's or the skin's keys have (fills first: a cord or
    a stripe left a pixel between two forearms, a cloth sliver between two outlines)"""
    B = B.copy(); d = (A != B).any(-1) & (B[..., 3] > 0)
    fills = in_set(B, keys) & ~in_set(B, {tuple(r[0]) for r in ramp_of().values()})
    key = (B[..., 0].astype(np.int64) << 16) | (B[..., 1].astype(np.int64) << 8) | B[..., 2]
    for y, x in zip(*np.nonzero(lone(B, d & fills))):
        nb = [(y + dy, x + dx) for dy, dx in ((0, -1), (-1, 0), (0, 1), (1, 0)) if 0 <= y + dy < B.shape[0] and 0 <= x + dx < W]
        cand = [key[q] for q in nb if fills[q]] or [key[q] for q in nb if in_set(B[q[0]:q[0] + 1, q[1]:q[1] + 1], keys)[0, 0]]
        if cand:
            k = max(set(cand), key=cand.count); B[y, x, :3] = ((k >> 16) & 255, (k >> 8) & 255, k & 255)
    return B

def extract(A, B, keys):
    """the layer: B's pixels that differ from A and are in the garment's or the skin's keys. Where the base has a bold outline
    pixel that B has not (style2x.bolden doubled the base's dark edge there; a layer can add pixels, never take one away), it is
    painted with the outline it touches in B, so no base colour (the shorts' dark edge) shows past the garment"""
    diff = (A != B).any(-1) & (B[..., 3] > 0)
    L = np.where((diff & in_set(B, keys))[..., None], B, 0).astype(np.uint8)
    lum_ = lambda q: q[..., 0] * 0.299 + q[..., 1] * 0.587 + q[..., 2] * 0.114
    ok = (B[..., 3] > 0) & (lum_(B) < 70) & in_set(B, keys)
    sk = in_set(B, keys) & (B[..., 3] > 0)
    for y, x in zip(*np.nonzero((A[..., 3] > 0) & (B[..., 3] == 0) & (lum_(A) < 70))):
        nb = [(y + dy, x + dx) for dy, dx in ((0, -1), (-1, 0), (0, 1), (1, 0)) if 0 <= y + dy < B.shape[0] and 0 <= x + dx < W]
        d_ = [q for q in nb if ok[q]]
        if d_: L[y, x] = B[d_[0]]; continue
        o = [q for q in nb if sk[q] and tuple(int(v) for v in B[q][:3]) in ramp_of()]   # (none dark: the outline of the ramp it touches)
        if o: L[y, x] = list(ramp_of()[tuple(int(v) for v in B[o[0]][:3])][0]) + [255]
    return L

_RAMPOF = {}
def ramp_of():
    """every v2 key colour -> its slot's six steps"""
    if not _RAMPOF:
        for n, h in HI._slots():
            k = HI.kind2(n)
            if not k: continue
            R = [tuple(c) for c in HI.ramp2(pl2x.SLOT[n], k)]
            for c in R: _RAMPOF.setdefault(c, R)
    return _RAMPOF

def comp(*layers):
    """layers stacked in order (the game's composer: opaque pixels over, no masks)"""
    out = layers[0].copy()
    for l in layers[1:]:
        m = l[..., 3] > 0; out[m] = l[m]
    return out

def fit_count(A, L, B, trim=None):
    """base + layer against the frame drawn with the garment on: (pixels apart; of them the base's own greys the garment only
    re-shaded, which are left to the base and lie under any top or bottom; and the base's bold outline pixels beside the
    garment's own outline (style2x.bolden doubles the silhouette's dark edge into an empty pixel, and a garment drawn there
    moves which pixel that is: a layer can add pixels, never take one away)). trim: the skin a tall boot only re-shaded beside it,
    left to the base (boot_trim), counted with the greys"""
    c = comp(A, L); d = (c != B).any(-1)
    left = d & (in_set(B, greys()) | (trim if trim is not None else False))
    lum = lambda q: q[..., 0] * 0.299 + q[..., 1] * 0.587 + q[..., 2] * 0.114
    sil = B[..., 3] > 0
    kept = d & ~sil & (A[..., 3] > 0) & (lum(A) < 70)   # (extract paints each with the outline it touches)
    return int((d & ~left & ~kept).sum()), int(left.sum()), int(kept.sum())

def tool_mask(F):
    m = np.zeros((H, W), bool)
    for p in F.parts:
        if p.name in S.TOOL_PARTS: m |= p.mask
    return m

def parts_mask(F, pred, top=False):
    """the union of the parts pred() takes (top: only where one of them is the part on top)"""
    m = np.zeros((H, W), bool)
    if not top:
        for p in F.parts:
            if pred(p.name): m |= p.mask
        return m
    nm = pl2x.top_names(F)
    for n in set(nm.ravel()):
        if n and pred(n): m |= nm == n
    return m

# ---- pass 1: the base, as the game's sheets have it (and each tool frame's back and front parts, which every garment shares)
def base_task(args):
    body, clip = args; setup(); out = {}
    for fac in FACINGS:
        for i in range(pl2x.CLIPS[clip]['n']):
            F = build(None, body, fac, clip, i); im = draw(F); rec = {}
            if pl2x.CLIPS[clip].get('tool'):
                back, lay, front = pl2x.tool_layers(F, im, neutral=clip == 'strike')
                rec.update(A=lay.copy(), back=back, front=front, tool=tool_mask(F), arm=[v for v in S.arm_check(F, im) if v[1] != 'PASS'])
            else:
                rec.update(A=np.array(im).copy(), arm=[v for v in S.arm_check(F, im) if v[1] != 'PASS'])
            out[(fac, i)] = rec
    return body, clip, out

# ---- pass 2: one garment on one body, every frame of one clip
def rigid_region(gid, F, L):
    """the garment's pixels that ride one rigid part of the body (CLOTHES2 cloth-drift): a top's torso (not the hem band, which
    swings a frame late, nor the hood), a bottom's hips and the skirt's waist, the scarf's wrap; less what the arms, the hands or
    the head cover or shade (their cast shadows move with them). Returns (mask, the key its shape and pose give, its origin)"""
    G = GARMENTS[gid]; tor = part(F, 'torso')[0].mask
    if G['slot'] == 'top':
        hem = F.o['hem'] + F.dy + F.lag[2]; Y = F.PYl if F.side else PY
        reg = tor & (Y < hem - 3.0); ref = tor
    elif G['slot'] == 'bottom':
        Y = F.PYl if F.side else PY; reg = tor & (Y >= WAIST + F.dy) & (Y < WAIST + F.dy + 2.2); ref = tor   # (the waistband; the skirt's
        # folds start under it and follow the knees)
    elif G['slot'] == 'shoes':
        # (shoes round 2: round 1 fell through to the scarf's wrap here and compared nothing) a planted foot holds its spot on the
        # ground: its sole, the bottom 2 rows of each shoe whose foot is planted, on every frame of the clips that keep the
        # feet planted (idle, sit, every tool swing), against the clip's first frame in that facing, where it lies (no offset)
        if F.frame[0] not in SHOE_DRIFT: return np.zeros((H, W), bool), b'', (0, 0)
        reg = np.zeros((H, W), bool)
        for p in F.parts:
            if p.name.startswith('shoe'):
                w = getattr(p, 'side', None) if not F.side else {'shoe_near': 'n', 'shoe_far': 'f'}.get(p.name)
                if F.rig['contact'].get(w): reg |= bottom_rows(p.mask, 2)   # (the sole: the boots' tube trims the foot above it as the shin tilts)
        ref = reg
        cover = parts_mask(F, lambda n: n.startswith(('arm', 'hand')))
        reg &= ~ndi.binary_dilation(cover, iterations=2) & ~ndi.binary_dilation(tool_mask(F), iterations=2) & (L[..., 3] > 0)
        return reg, (b'planted' if reg.any() else b''), (0, 0)
    elif G['slot'] == 'socks':
        # (batch 3) as the shoes: on the clips whose feet stay planted, the sock's 2 rows just over each planted shoe's top (the ankle
        # holds its spot), against the clip's first frame in that facing, where it lies
        if F.frame[0] not in SHOE_DRIFT: return np.zeros((H, W), bool), b'', (0, 0)
        reg = np.zeros((H, W), bool)
        for p in F.parts:
            if p.name.startswith('shoe'):
                w = getattr(p, 'side', None) if not F.side else {'shoe_near': 'n', 'shoe_far': 'f'}.get(p.name)
                if F.rig['contact'].get(w): reg |= (shift(p.mask, 0, -1) | shift(p.mask, 0, -2)) & ~p.mask
        cover = parts_mask(F, lambda n: n.startswith(('arm', 'hand')))
        reg &= ~ndi.binary_dilation(cover, iterations=2) & ~ndi.binary_dilation(tool_mask(F), iterations=2) & (L[..., 3] > 0)
        return reg, (b'planted' if reg.any() else b''), (0, 0)
    elif G['slot'] == 'outer':   # (batch 4) what it lays on the torso above the waist (its own parts or the torso's cloth)
        Y = F.PYl if F.side else PY; ref = tor; own = ('apron', 'sash', 'shirt_collar', 'scarf_over', 'shawl_cap', 'shawl_fringe')
        reg = (tor | parts_mask(F, lambda n: n in own)) & (Y < min(F.o['hem'], WAIST) + F.dy - 3.0)
        # (round 1's fixes) its own parts are what it lays there, never a cover over it: with the scarf parts counted as covers, the
        # shawl's own scarf_over took its whole region away and the check compared nothing (0 comparisons)
        cover = parts_mask(F, lambda n: n.startswith(('arm', 'hand')) or n in ('head', 'ear', 'hood', 'skirt'))
        reg &= ~ndi.binary_dilation(cover, iterations=3) & ~ndi.binary_dilation(tool_mask(F), iterations=2) & (L[..., 3] > 0)
        ys, xs = np.nonzero(ref)
        if not len(ys): return reg, b'', (0, 0)
        y0, x0 = ys.min(), xs.min(); sh = ref[y0:ys.max() + 1, x0:xs.max() + 1]
        return reg, sh.tobytes() + bytes(str(sh.shape) + str(F.lag) + str(F.blink), 'ascii') + bust_key(F, y0, x0), (int(x0), int(y0))
    elif gid in NECKBACK:   # (batch 6) the neck and back pieces: their own parts, riding the torso; a neck piece also rides the neck, so the
        # neck's place against the torso's origin is in the key (round 1 fell through to the scarf's wrap here and compared nothing)
        reg = parts_mask(F, lambda n: n in NB_PARTS); ref = tor
        cover = parts_mask(F, lambda n: n.startswith(('arm', 'hand')) or n in ('head', 'ear', 'hood'))
        reg &= ~ndi.binary_dilation(cover, iterations=3) & ~ndi.binary_dilation(tool_mask(F), iterations=2) & (L[..., 3] > 0)
        ys, xs = np.nonzero(ref)
        if not len(ys): return reg, b'', (0, 0)
        y0, x0 = ys.min(), xs.min(); sh = ref[y0:ys.max() + 1, x0:xs.max() + 1]; nk = b''
        if G['slot'] == 'neck':
            nm = parts_mask(F, lambda n: n == 'neck')
            if nm.any():
                ny, nx = np.nonzero(nm); nk = bytes(f'|neck {ny.min() - y0},{nx.min() - x0}|', 'ascii') + nm[ny.min():ny.max() + 1, nx.min():nx.max() + 1].tobytes()
        pv = F.rig['J']['pelvis']; px_ = F.X(pv[0]) if F.side else pv[0]   # (the hips' place against the torso's origin: the satchel's bag rides the
        # hips, which move against the torso on the axe's lift, the knees giving)
        nk += bytes(f'|hips {round(px_ - x0, 1)},{round(pv[1] - y0, 1)}|', 'ascii')
        return reg, sh.tobytes() + bytes(str(sh.shape) + str(F.lag) + str(F.blink), 'ascii') + bust_key(F, y0, x0) + nk, (int(x0), int(y0))
    else:
        wr = parts_mask(F, lambda n: n == 'scarf_wrap'); reg = wr.copy(); ref = wr
    cover = parts_mask(F, lambda n: n.startswith(('arm', 'hand', 'scarf_front', 'scarf_back', 'scarf_end', 'scarf_knot', 'scarf_over')))
    cover |= parts_mask(F, lambda n: n in ('head', 'ear', 'hood') or (n == 'skirt' and G['slot'] != 'bottom'))
    reg &= ~ndi.binary_dilation(cover, iterations=3)
    reg &= ~ndi.binary_dilation(tool_mask(F), iterations=2)   # (under a tool the body layer is the body drawn without it, which the tool's
    # front part covers in the game)
    reg &= L[..., 3] > 0
    ys, xs = np.nonzero(ref)
    if not len(ys): return reg, b'', (0, 0)
    y0, x0 = ys.min(), xs.min()
    sh = ref[y0:ys.max() + 1, x0:xs.max() + 1]
    key = sh.tobytes() + bytes(str(sh.shape) + str(F.lag) + str(F.blink), 'ascii') + (bust_key(F, y0, x0) if gid in ONEPIECES else b'')
    return reg, key, (int(x0), int(y0))

def bust_key(F, y0, x0):
    """(batch 4 round 1's fixes) the bust's place against the torso's origin, for the drift key: the bust is a soft part that moves on
    its own (the walk's bounce, the rod's settle), so a piece lying on it (a lapel's tip, the apron's bib side on, the pinafore's bib)
    moves with it; a frame is compared with the first that has the same torso AND bust (the same body shape)"""
    bm = parts_mask(F, lambda n: n == 'bust')
    if not bm.any(): return b''
    ys, xs = np.nonzero(bm); sl = (slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1))
    nk = b''.join(np.round(np.where(p.mask[None], p.normal, 0)[(slice(None),) + sl], 2).astype(np.float32).tobytes() for p in F.parts if p.name == 'bust')   # (its
    # form too: the rig blends the bust's dome with the torso's normal by the pose, so on the rod's settle the same mask is lit a step apart)
    return bytes(f'|bust {ys.min() - y0},{xs.min() - x0},{ys.max() - y0},{xs.max() - x0}|', 'ascii') + bm[sl].tobytes() + nk

FEATS = {'hoodie': ('hood',), 'scarf': ('scarf_front', 'scarf_back'), 'crop': ('neckline',), 'lowcut': ('neckline',), 'lowcut_cl': ('neckline',),
         'satchel': ('bag',)}   # (batch 6: the satchel's bag at the wearer's RIGHT hip)
def features(gid, F, L):
    """where each of the garment's direction features shows (CLOTHES2 turned): {name: (px, centroid x from the neck)}"""
    J = F.rig['J']; nx = F.X(J['neck'][0]) if F.side else J['neck'][0]
    out = {}; vis = L[..., 3] > 0
    for f in FEATS.get(gid, ()):
        if f == 'neckline':
            sk = in_set(L, keys_of(*SKIN_SLOTS))
            m = sk & parts_mask(F, lambda n: n in ('torso', 'bust'), top=True) & (PY < J['neck'][1] + 8.0)
        elif f == 'bag':   # (batch 6) where the satchel's bag is DRAWN (its side), whether or not the swinging arm passes in front of it: on the
            # walk's passing frames the hanging arm hides it wholly, which is the arm's occlusion, not a side
            m = parts_mask(F, lambda n: n == 'bag')
        else:
            m = parts_mask(F, lambda n, f=f: n == f, top=True) & vis
        xs = np.nonzero(m)[1]
        out[f] = (int(m.sum()), float(xs.mean() + 0.5 - nx) if len(xs) else 0.0)
    return out

def garment_task(args):
    gid, body, clip, BASE = args; setup()
    import pickle
    base = pickle.load(open(BASE, 'rb')); out = {}
    for fac in FACINGS:
        for i in range(pl2x.CLIPS[clip]['n']):
            out[(fac, i)] = cut_frame(gid, body, fac, clip, i, base[(fac, i)])
    return gid, body, clip, out

def cut_frame(gid, body, fac, clip, i, rb, full=False):
    """one frame of a garment's layer and its check records, against the base record rb (base_task's). full: also (F, B, im)"""
    keys = allowed_keys(gid); tool = bool(pl2x.CLIPS[clip].get('tool'))
    if True:
        if True:
            A = rb['A']
            F = build(gid, body, fac, clip, i); im = draw(F)
            if tool: back, B, front = pl2x.tool_layers(F, im, neutral=clip == 'strike')
            else: B = np.array(im)
            B = clean(A, B, keys)
            if GARMENTS.get(gid, {}).get('slot') == 'top': B = seam_fix(A, B, keep=scoop_knot(F) if gid in ('lowcut', 'lowcut_cl') else None)
            if gid in TOPS10 or gid in ONEPIECES or gid in OUTERS: B = sliver_fix(B, GARMENTS[gid]['keys'])
            if gid in ONEPIECES or gid in OUTERS:
                B = arm_outline_fix(F, B)
                if GARMENTS[gid].get('cuff_line'): B = cuff_outline(F, B, GARMENTS[gid]['keys'])
                B = lone_fix(B, GARMENTS[gid]['keys'], A if gid in ONEPIECES else None)   # (last: it mends only fills, so the outlines stay)
            if gid in NECKBACK: B = nb_lone(A, B, GARMENTS[gid]['keys'])   # (batch 6: a lone pixel where an arm or a hand cuts a strap, a chain or a band)
            L = extract(A, B, keys); trim = None
            if gid in TALL_BOOTS: L, trim = boot_trim(F, L)
            if gid in OVER_BOOTS: L, trim = skirt_trim(F, A, L, legs_only=gid in ONEPIECES)
            if GARMENTS.get(gid, {}).get('slot') == 'socks': L, trim = sock_trim(sock_fill(F, B, L), *((F, A) if gid in SOCK_LOW else ()))
            if GARMENTS.get(gid, {}).get('noskin'):   # (batch 4) the skin an outer's frame only re-shaded is left to the base: its layer
                # never carries skin (the top under it covers the base there in the game)
                ns = (np.abs(B.astype(int) - A.astype(int)).max(-1) > 0) & in_set(B, keys_of(*SKIN_SLOTS)) & (L[..., 3] == 0)
                trim = ns if trim is None else (trim | ns)
            rec = dict(L=L[:FH].copy())
            rec['fit'] = fit_count(A[:FH], L[:FH], B[:FH], None if trim is None else trim[:FH])
            reg, key, org = rigid_region(gid, F, L); rec['rigid'] = (np.packbits(reg[:FH]), key, org)
            rec['feat'] = features(gid, F, L)
            rec['arm'] = [v for v in S.arm_check(F, B if (gid in ONEPIECES or gid in OUTERS) else im) if v[1] != 'PASS']   # (batch 4: on the
            # frame as it ships, after arm_outline_fix; under a tool the check reads only the arm's own visible pixels, which the body layer has)
            if tool:
                # the tool's parts as the garment frame draws them against the base's (the shared tool sheets): equal, so the
                # tool's depth order with the garment is the rig's (pl2.js draws the back part, the player, the front part)
                rec['tparts'] = int((np.abs(back.astype(int) - rb['back'].astype(int)).max(-1) > 0).sum() + (np.abs(front.astype(int) - rb['front'].astype(int)).max(-1) > 0).sum())
                # the tool's depth as the game stacks it: the base's tool parts (the sheets every look shares), base + layer
                # between them, against the whole frame drawn with the garment on
                got = np.array(pl2x.stack(rb['back'], comp(A, L), rb['front'], size=(pl2x.TW, H))).astype(int)
                want = np.array(pl2x.stack(back, B, front, size=(pl2x.TW, H))).astype(int)
                left = np.zeros((H, W), bool); c_ = comp(A, L); d_ = (c_ != B).any(-1)
                left = d_ & (in_set(B, greys()) | ((B[..., 3] == 0) & (A[..., 3] > 0)) | (trim if trim is not None else False))   # (as cloth-fit: the
                # base's own garments, its bold outline, a tall boot's trimmed skin)
                wl = np.zeros((H, pl2x.TW), bool); wl[:, pl2x.TOX:pl2x.TOX + W] = left
                dk = lambda q: (q[..., 3] == 0) | (q[..., 0] * 0.299 + q[..., 1] * 0.587 + q[..., 2] * 0.114 < 70)
                rim = dk(got) & dk(want)   # (an outline pixel against another outline or nothing: style2x.bolden's doubling follows
                # the pixels beside it, as hair2v.fit leaves out)
                tf = (rb['front'][..., 3] == 255) | (rb['back'][..., 3] == 255) | (front[..., 3] == 255) | (back[..., 3] == 255)
                rim |= (dk(got) != dk(want)) & ndi.binary_dilation(tf, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool))   # (the tool's own
                # doubled outline, one pixel either side of its edge: it follows what the garment puts beside it)
                rim |= ((rb['front'][..., 3] > 0) & (rb['front'][..., 3] < 255)) | ((rb['back'][..., 3] > 0) & (rb['back'][..., 3] < 255))   # (under
                # the translucent smear the tint follows what lies beneath)
                # (batch 2 round 3) and a translucent smear pixel the garment frame draws in EMPTY space, where neither the base + layer nor
                # the garment frame has a body pixel: the rig clips the smear round the figure's silhouette (style2x.bolden's doubled
                # edge), so a fuller sleeve moves the clip by a pixel; the game draws the shared smear, and no garment pixel is involved
                emp = np.zeros((H, pl2x.TW), bool); emp[:, pl2x.TOX:pl2x.TOX + W] = (c_[..., 3] == 0) & (B[..., 3] == 0)
                emp[:, :pl2x.TOX] = True; emp[:, pl2x.TOX + W:] = True
                rim |= emp & (((front[..., 3] > 0) & (front[..., 3] < 255)) | ((back[..., 3] > 0) & (back[..., 3] < 255)))
                rec['depth'] = int(((np.abs(got - want).max(-1) > 3) & ~wl & ~rim).sum())
                # the garment's own silhouette past the base's (a skirt's flare, the hood, the tails) and the tool
                add = (L[..., 3] > 0) & (A[..., 3] == 0) & (pl2x.top_names(F) != ''); tm = rb['tool']   # (the garment's parts; its bold outline
                # doubling, which follows what lies beside it, left out)
                if F.side:   # side on the tool is in the body's middle plane: any overlap is a collision; keep 1 px clear
                    rec['meet'] = int((ndi.binary_dilation(tm, structure=np.ones((3, 3), bool)) & add).sum())
                else:
                    rec['meet_masks'] = (add, tm, rb['front'][:, pl2x.TOX:pl2x.TOX + W, 3] > 0, rb['back'][:, pl2x.TOX:pl2x.TOX + W, 3] > 0)
    return (rec, F, B, im) if full else rec

def hat_task(args):
    """a hat on one body, every frame of every clip: {(clip, facing, i): dict(L, off, pitch, fit)}"""
    hid, body = args; setup(); out = {}
    order = [c for c in pl2x.DRAWN if c != 'hurt'] + ['hurt']   # (as hair2v.pitch_ref: the hurt's frames last)
    figs = {}
    for c in order:
        if c == 'strike': S.WEAPON[0] = 'club'
        for fac in FACINGS:
            for i in range(pl2x.CLIPS[c]['n']):
                figs[(c, fac, i)] = S.build(body, fac, (c, i), 'base_' + body, None)
    ref = {}
    for fac in FACINGS: ref[(fac, 0.0)] = figs[('idle', fac, 0)]
    for k, F in figs.items(): ref.setdefault((F.fac, F.pitch), F)
    for (c, fac, i), F in figs.items():
        sp = hat_sprite(hid, body, ref[(fac, F.pitch)]); fz = zmap(F)
        L = hat_paste(sp, F, fz)
        # the per-frame drawing: the hat drawn on this frame's own head with the rest of the frame, against the base + layer
        G = S.build(body, fac, (c, i), 'base_' + body, None); pl2x.slotify(G)
        hp = hparts(G, hid)
        whole = np.array(S.bolden(X2.render([p for p in G.parts if p.name not in S.TOOL_PARTS] + hp, [], G.casts, bold=True)))
        bare = np.array(S.bolden(X2.render([p for p in G.parts if p.name not in S.TOOL_PARTS], [], G.casts, bold=True)))
        hatm = (L[..., 3] > 0) & ~((L[..., 0] == 255) & (L[..., 1] == 0) & (L[..., 2] == 255))
        top = np.full((H, W), -1e9, np.float32)
        for p in sorted(G.parts + hp, key=lambda q: q.z):
            if p.name not in S.TOOL_PARTS: top[p.mask] = p.z
        own = np.zeros((H, W), bool)
        for p in hp: own |= p.mask & (top == p.z)
        cmp_ = np.where(hatm[..., None], L, bare)
        clear = ~ndi.binary_dilation(~own & (top > HAT_Z + 1), iterations=1)
        fitpx = int((own & clear & ((cmp_[..., :3] != whole[..., :3]).any(-1))).sum())
        hands = parts_mask(G, lambda n: n.startswith(('hand', 'arm')) and not n.startswith('armside'))
        Y = crown_yield(body, c, fac, i, G, hatm, F)
        L = L.copy(); L[Y] = CUT_RGBA
        out[(c, fac, i)] = dict(L=L[:FH].copy(), off=head_off(F), pitch=F.pitch, fit=fitpx, hands=np.packbits(hands), yld=np.packbits(Y))
    return hid, body, out

# ---- the hat rule (the coordinator's, after round 2: the axe's head sat in the crown's dent facing N with no handle showing, so
# it read as resting on the hat). Facing N an overhead tool must clear the hat by 2 px or more, cross it (what is behind showing on
# two opposite sides of what is in front), or be wholly hidden; never sit partly in the crown, never touch it. The locked swing
# puts the axe's head at the wind-up 4 px down into the skull's top (the chibi limit, STANDARD 8): no crown can clear it, and one
# that hid it would stand 25 px tall. The head is tipped 4 degrees back, nearer the camera than the crown's top, so the crown
# yields: where a tool lies above the skull (behind the head in the rig, in the tool's back part) over the crown, the hat is cut
# there, as it cuts the hair, and the tool shows in front of the crown with the crown on both sides of it: a crossing
def crown_yield(body, c, fac, i, G, hatm, F):
    Y = np.zeros((H, W), bool)
    if fac != 'N' or c not in TOOLC: return Y
    tb = base_of(body, c, fac, i)['back'][:, pl2x.TOX:pl2x.TOX + W, 3] == 255
    T = np.zeros((H, W), bool); T[:min(H, tb.shape[0])] = tb[:H]
    head = part(G, 'head')[0].mask
    top = int(np.nonzero(head.any(1))[0].min()) if head.any() else 0
    cx = 48.0 + F.hox
    return hatm & T & (PY < top) & (np.abs(PX - cx) <= 15.5)

HELD_MS = 140   # a frame shown this long or longer is a held frame (the wind-ups, the hits, the can's pour, the rod's wait)
def overhead(hid, b, plant=None, held_only=False):
    """the hat rule facing N on every tool frame: [(clip, i, kind)] for each frame that breaks it (kind: 'in the crown',
    'touch')"""
    r = load('h', hid, b); tab = json.load(open(os.path.join(pl2x.HD, 'pl2.json'))); bad = []; K8 = np.ones((3, 3), bool)
    for c in TOOLC:
        ms = tab['clips'][c]['ms']
        for i in range(pl2x.CLIPS[c]['n']):
            if held_only and ms[i] < HELD_MS: continue
            rec = r[(c, 'N', i)]; L = rec['L'].copy()
            Y = np.unpackbits(rec['yld'])[:H * W].reshape(H, W).astype(bool)[:FH] if 'yld' in rec else np.zeros((FH, W), bool)
            if plant == (c, i): L[Y] = (0, 0, 0, 0); Y = np.zeros_like(Y)   # (the yield undone: the hat drawn whole)
            hat = (L[..., 3] > 0) & ~is_cut(L)
            if plant == (c, i): hat |= np.unpackbits(rec['yld'])[:H * W].reshape(H, W).astype(bool)[:FH]
            rb = base_of(b, c, 'N', i); A = rb['A'][:FH, :, 3] > 0
            T = rb['back'][:FH, pl2x.TOX:pl2x.TOX + W, 3] == 255
            hr = hair_layer(HAIR[b], b, c, 'N', i); hair = (hr[..., 3] > 0) & ~is_cut(L)
            vis = T & ~hat & ~A & ~hair                     # the tool as seen
            full = hat | Y                                  # the hat's own silhouette
            if not (ndi.binary_dilation(vis, K8, iterations=2) & full).any(): continue   # clear by 2 px, or hidden
            kind = None
            if (vis & Y).any():   # in front of the crown: the crown must show on both sides of it, row by row
                O = vis & Y; rows = [y for y in range(FH) if O[y].any()]; ok = 0
                for y in rows:
                    xs = np.nonzero(O[y])[0]
                    if hat[y, max(0, xs.min() - 3):xs.min()].any() and hat[y, xs.max() + 1:xs.max() + 4].any(): ok += 1
                kind = None if ok >= 0.6 * len(rows) else 'in front of the crown on one side only'
                rest = vis & ~ndi.binary_dilation(Y, K8, iterations=1)   # (and nowhere else touching the hat)
                if kind is None and (ndi.binary_dilation(rest, K8, iterations=2) & hat & ~ndi.binary_dilation(Y, K8, iterations=3)).any(): kind = 'touch beside the crossing'
            elif (T & hat & ~A).any():   # behind the hat: it must show on two opposite sides of it
                Hd = T & hat & ~A
                cols = [x for x in range(W) if Hd[:, x].any()]; rows = [y for y in range(FH) if Hd[y].any()]
                up = sum(1 for x in cols if vis[:max(0, np.nonzero(Hd[:, x])[0].min()), x][-3:].any() and vis[np.nonzero(Hd[:, x])[0].max() + 1:, x][:3].any())
                lr = sum(1 for y in rows if vis[y, :np.nonzero(Hd[y])[0].min()][-3:].any() and vis[y, np.nonzero(Hd[y])[0].max() + 1:][:3].any())
                kind = None if (cols and up >= 0.6 * len(cols)) or (rows and lr >= 0.6 * len(rows)) else 'in the crown (partly hidden, on one side)'
            else: kind = 'touch'
            if kind: bad.append((c, i, kind, ms[i] >= HELD_MS))
    return bad

def meet_lib():
    import hair2v   # (read only: the hair's tool-meets-hair reading, reused for hats and garments)
    return hair2v

def meet_front(fac, tool, thing, player):
    """facing S or N, a tool and a worn thing as the game stacks them: [(px, 'kiss' | 'miss')]. Where they overlap it must be a
    crossing (the part behind showing on two opposite sides of the part in front), the part behind leaving the front's broad edge,
    or the part behind wholly hidden; never a kiss; and never a 1 px gap between them (hair2v.meet_frame's reading)"""
    hv = meet_lib(); K8 = np.ones((3, 3), bool)
    pad = lambda m: np.concatenate([m, np.zeros((H - m.shape[0], W), bool)]) if m.shape[0] < H else m[:H]
    tool, thing, player = pad(tool), pad(thing), pad(player)
    if not thing.any() or not tool.any(): return []
    front, back = (thing | player, tool) if fac == 'N' else (tool, thing)
    vis = back & ~front; out = []
    hidden = tool & thing & ~player if fac == 'N' else back & front   # (from behind only what the thing hides beyond the body)
    lab, k = ndi.label(hidden, structure=K8)
    for j in range(1, k + 1):
        comp_ = lab == j
        if comp_.sum() < 2: continue
        kind = hv.meet_kind(front, back, comp_, np.ones((H, W), bool))
        if kind != 'kiss' and hv.parallel(comp_, tool): kind = 'kiss'
        if (ndi.binary_dilation(comp_, structure=K8) & vis).sum() < 2: kind = 'hidden'
        if kind == 'kiss': out.append((int(comp_.sum()), 'kiss'))
    hid = ndi.binary_dilation(hidden, structure=K8, iterations=2); bg = ~front & ~back
    n1 = lambda m: ndi.binary_dilation(m, structure=K8)
    c4 = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)
    miss = ((bg & n1(vis) & n1(front)) | (vis & ndi.binary_dilation(front, structure=c4))) & n1(thing) & ~hid
    lab, k = ndi.label(n1(miss), structure=K8)
    for j in range(1, k + 1):
        m = (lab == j) & miss
        if m.sum() >= 2: out.append((int(m.sum()), 'miss'))
    return out

def preview(out, gids=None, frames=(('idle', 0), ('walk', 2), ('run', 1), ('axe', 2), ('axe', 5), ('sit', 0))):
    setup(); gids = gids or [g for g in GARMENTS if g != 'scarf']
    k = 2; cw = 96
    rows = []
    for gid in gids:
        for b in ('f', 'm'):
            im = Image.new('RGBA', ((4 + len(frames)) * cw, FH), (78, 74, 52, 255))
            for j, fac in enumerate(FACINGS):
                F = build(gid, b, fac, 'idle', 0); im.alpha_composite(Image.fromarray(body_layer(F)), (j * cw, 0))
            for j, (c, i) in enumerate(frames):
                fac = 'S' if c == 'sit' else 'W'
                F = build(gid, b, fac, c, i); im.alpha_composite(Image.fromarray(body_layer(F)), ((4 + j) * cw, 0))
            ImageDraw.Draw(im).text((2, 2), f'{gid} {b}', fill=(240, 230, 200, 255))
            rows.append(im)
    sheet = Image.new('RGBA', (rows[0].width, len(rows) * FH), (24, 22, 20, 255))
    for r, im in enumerate(rows): sheet.alpha_composite(im, (0, r * FH))
    sheet.resize((sheet.width * k, sheet.height * k), Image.NEAREST).save(out)

# ---------------------------------------------------------------- the style sample: run, layers, looks
RUN = os.environ.get('CLOTHES_RUN') or os.path.join(HERE, 'judge', '_c2run')   # (cache and staged layers: local, gitignored)
JUDGE = os.path.join(HERE, 'judge', 'pl2_p1g_clothes_s1')
SAMPLE = ['hoodie', 'crop', 'lowcut', 'lowcut_cl', 'miniskirt', 'shortshorts', 'shorts', 'scarf', 'shoes']
SAMPLE_HATS = ['cowboy']
BODIES = ('f', 'm')
HAIR = {'f': 'pixie', 'm': 'short'}   # locked batch-1 styles (installed in spr/hd), worn by the looks
# the first-pick colours each new item is shown in (its wardrobe entry's def), chosen by value first (LESSONS: a top two steps
# under the skin it borders; never the hair's value where they touch)
SOCK_DEF = '#1e2434'   # (a dark navy: by sock_night 0.086 ankle and crew, 0.146 knee; navy #262c40 fell to 0.073 seated facing S, where the
# shin above the sock lies in the lap's shadow and the band is all that shows)
DEF = {'hoodie': {'top_phase0': '#2e3a52', 'top2': '#d8ccb0'}, 'crop': {'top_phase0': '#3c5a36'}, 'lowcut': {'top_phase0': '#6e2434'},
       'lowcut_cl': {'top_phase0': '#6e2434'}, 'miniskirt': {'pants': '#3e1c34'}, 'shortshorts': {'pants': '#363c22'}, 'shorts': {'pants': '#30364a'},
       'scarf': {'acc': '#6a2222', 'acc2': '#d8ccb0'}, 'shoes': {'shoes': '#2e1e14'}, 'wellies': {'shoes': '#1c3022', 'shoes2': '#a8b8a8'},
       'sneakers': {'shoes': '#3a1e24', 'shoes2': '#a89c80'}, 'ridingboots': {'shoes': '#30241e', 'shoes2': '#56442f'},
       'cowboy': {'hatColor': '#3a2416', 'hat2': '#d8ccb0'},
       # batch 2, led by the default look: its own colours (the look's top and bottom, custom.js LOOK_BASE shirt and pants)
       'shirt': {'top_phase0': '#b8402c'}, 'trousers': {'pants': '#3a4e7a'},
       # batch 2, the ten tops: first picks against the default trousers' blue, each tested on the night plate (nightpick: 0.08+ from the
       # skin over the figure, the hair contact 0.08 apart or lit, a second colour's band 0.08 from the skin). Mid values fail from behind
       # with long sleeves (the shaded nape and hands are the reference) and dark ones beside the hair at the wind-up, so the long tee and
       # the sweater are light, the tank near-black, the raglan a ringer (white sleeves ringed in the body's colour)
       # (lock polish, the critic's round 2) white was the brightest mass on screen, ahead of the face: the long tee and the blouse's collar
       # one step down to an off-white, #eae5da, the darkest light value that keeps the night gap (0.082 and the collar's band 0.082; the
       # next step, #e8e3d8, fell to 0.078). The turtleneck's khaki sat on the ground's value (the soil 0.34-0.37, the grass 0.33-0.36 by
       # day); the night gap pins a crew-necked long sleeve to a day median of about 0.33-0.37 (lighter: male sit E 0.057; darker: the nape
       # contact from behind 0.069), so it leaves the ground by chroma instead: a charcoal grey, #58585c (0.091, the nape 0.090)
       'tee': {'top_phase0': '#3e5230'}, 'longtee': {'top_phase0': '#eae5da'}, 'sweater': {'top_phase0': '#9a4434'},
       'turtleneck': {'top_phase0': '#58585c'}, 'tank': {'top_phase0': '#222226'}, 'polo': {'top_phase0': '#24484a'},
       'raglan': {'top_phase0': '#4a1a1e', 'top2': '#726a60'}, 'blouse': {'top_phase0': '#7a4a5a', 'top2': '#eae5da'},
       'western': {'top_phase0': '#8a4a2a', 'top2': '#a8865a', 'metal': '#d8d0c0'}, 'uniform': {'top_phase0': '#5a6440', 'top2': '#2a2018', 'metal': '#b89a4a'},
       # batch 3, the bottoms: with bare legs every mid value sits on the skin's value at night (from behind on the male, the legs' backs
       # are the reference: #3a4e7a 0.026, #5a4a6a 0.017), so the skirts are dark: a dark wine and an aubergine (0.088, 0.089).
       # (the work trousers' lock polish) the knee patches a tan duck, #8a7a50, over the wardrobe's #3a3a28: on the dark pick a filled patch
       # read as a dark smudge (dirt, the critic's note), and its lit edge, the second colour's light step, sat under the olive leg's own
       # light step, so no edge showed
       'skirt': {'pants': '#2e2228'}, 'pleated': {'pants': '#2a2030'}, 'worktrousers': {'pants': '#5a5a3a', 'bottom2': '#8a7a50'}, 'longskirt': {'pants': '#2e2e3e'},
       # batch 4, the one-pieces and the outers: first picks by the night check (nightpick), each against what it is worn with. With bare
       # legs (the dress) or seen from behind on him (the nape and hands the skin; the shawl, the apron's ties, the overalls) mid values sit
       # on the skin's value, so those are dark; long sleeves raised beside the hair at the wind-ups pass by the lit rim (hair_rim)
       # (round 1's fixes) the dress a deep wine, #3a1a2a (night 0.089), over the near-black #221a24 (0.100): its held highlight lines (the
       # waist's lip, the puffs' tops, the drape, the flare folds' ridges) barely lifted off the near-black at 1x
       'dress': {'top_phase0': '#3a1a2a'}, 'nightgown': {'top_phase0': '#4a5a6a'}, 'robe': {'top_phase0': '#2e1e26', 'top2': '#c8a860'},
       'pinafore': {'top_phase0': '#2a3a5a', 'top2': '#2a2228'}, 'jacket': {'extra': '#5a2626'}, 'cardigan': {'extra': '#5e6232'},
       'longcoat': {'extra': '#4a3a30'}, 'vest': {'extra': '#4a3a2a'}, 'openshirt': {'extra': '#eae5da'}, 'overalls': {'extra': '#28324e'},
       'barncoat': {'extra': '#6a4a2a', 'outer2': '#2a1e16'}, 'puffer': {'extra': '#a8442e'}, 'trench': {'extra': '#8a7450', 'outer2': '#5a4830', 'metal': '#b89a4a'},
       'apron': {'extra': '#4a3a2e'}, 'peacoat': {'extra': '#3a4258', 'metal': '#b89a4a'}, 'shawl': {'extra': '#5a2a2a', 'outer2': '#d0c0a0'},
       'raincoat': {'extra': '#9a7a24'},
       # batch 6 (the wardrobe's own defs; the legacy three take the maker's first acc colours)
       # (round 1's fixes) the bandana a deep oxblood: the wardrobe's #7a2e26 sat 0.063 from his nape from behind (#6a2622 0.083 is inside the 5% band)
       'bandana': {'acc': '#5e221e'}, 'necklace': {'acc': '#c8a84a', 'gem': '#5ab0c8'}, 'choker': {'acc': '#7a2a44', 'gem': '#e0b84a'},   # (round 1's fixes) a wine velvet band with a gold gem: the black #1e1a1c sat 0.008 from
       # the nape's shaded hair by moonlight from behind, and no step of a near-black ramp clears it (its highlight 0.118 against the hair's 0.080); on the wine
       # its sheen row is the lit edge along 82% of the contact (skin 0.091)
      
       'satchel': {'acc': '#6a4428', 'acc2': '#4a2e1c', 'metal': '#b89a4a'}, 'backpack': {'acc': '#7a3a22', 'acc2': '#3a2a1c', 'metal': '#b89a4a'},
       # (the long skirt's lock polish, the critic: #22222e sat near its outline's value, so its creases and outline vanished at 1x and it read
       # as a flat cut-out) a step lighter slate, #2e2e3e (night 0.089; #323244 0.085 and #363648 0.081 come within 5% of the line)
       # the socks (drawn in the ankle slot's keys, which the game maps to the socks' colour): a navy, by sock_night
       **{f'socks_{k}': {'ankle': SOCK_DEF} for k in SOCK_KINDS}}
# each piece's look: the pieces worn with it (the critic judges the piece; the rest is context)
LOOKS = {'hoodie': {'f': ['shortshorts'], 'm': ['shortshorts']}, 'crop': {'f': ['miniskirt'], 'm': ['shortshorts']},
         'lowcut': {'f': ['miniskirt'], 'm': ['shortshorts']}, 'lowcut_cl': {'f': ['miniskirt'], 'm': ['shortshorts']},
         'miniskirt': {'f': ['crop'], 'm': ['lowcut']}, 'shortshorts': {'f': ['lowcut'], 'm': ['hoodie']},
         'shorts': {'f': ['crop'], 'm': ['hoodie']},
         **{k: {'f': ['crop', 'miniskirt'], 'm': ['hoodie', 'shortshorts']} for k in ('shoes', 'wellies', 'sneakers', 'ridingboots')},
         'scarf': {'f': ['crop', 'miniskirt'], 'm': ['hoodie', 'shortshorts']},
         'cowboy': {'f': ['crop', 'miniskirt'], 'm': ['hoodie', 'shortshorts']},
         'shirt': {'f': ['trousers'], 'm': ['trousers']}, 'trousers': {'f': ['shirt'], 'm': ['shirt']},
         **{k: {'f': ['trousers'], 'm': ['trousers']} for k in TOPS10},
         **{k: {'f': ['shirt'], 'm': ['shirt']} for k in ('skirt', 'pleated', 'longskirt', 'worktrousers')},
         **{f'socks_{k}': {'f': ['shirt', 'shortshorts'], 'm': ['shirt', 'shortshorts']} for k in SOCK_KINDS},
         # batch 4: the one-pieces alone (no bottom), the outers over the tee and trousers (the vest over the shirt, the overalls over the long tee)
         **{k: {'f': [], 'm': []} for k in ONEPIECES}, **{k: {'f': ['tee', 'trousers'], 'm': ['tee', 'trousers']} for k in OUTERS},
         'vest': {'f': ['shirt', 'trousers'], 'm': ['shirt', 'trousers']}, 'overalls': {'f': ['longtee', 'trousers'], 'm': ['longtee', 'trousers']},
         # (the cardigan's lock polish: its moss first pick over the moss tee read as one green mass in the V; shown over the long tee)
         'cardigan': {'f': ['longtee', 'trousers'], 'm': ['longtee', 'trousers']},
         # batch 6: the neck and back pieces over the tee and trousers (the default shirt's red hid the bandana's)
         **{k: {'f': ['tee', 'trousers'], 'm': ['tee', 'trousers']} for k in NECKBACK}}
WD_ORDER = {'base': 10, 'socks': 18, 'shoes': 20, 'bottom': 30, 'top': 40, 'outer': 50, 'back': 55, 'hair': 65, 'neck': 70, 'hat': 80}   # wardrobe378.js WD_Z
TALL_BOOTS = ('wellies', 'ridingboots')   # drawn over the bottoms, under the top (clothes2.js overBottom: v2's per-item order)
OVER_BOOTS = ('skirt', 'pleated', 'longskirt', 'nightgown', 'robe', 'pinafore', 'longcoat', 'trench', 'raincoat')   # (batch 3 round 2) the skirts hang OVER tall boots: with one of them worn a tall boot keeps
# its slot's place under the bottom (clothes2.js overBoots, at their install); the installed mini keeps today's order (its hem never
# reaches a boot's top)
LAYER_NAME = {'top': 'top', 'bottom': 'bottom', 'neck': 'acc', 'back': 'acc', 'hat': 'hat', 'shoes': 'shoes', 'socks': 'socks', 'outer': 'outer'}

def slot_of(gid): return (GARMENTS.get(gid) or HATS[gid])['slot']
def pkl(*a): return os.path.join(RUN, 'cache', '_'.join(a) + '.pkl')

def run(gids=SAMPLE, hats=SAMPLE_HATS, nproc=4, force=False):
    import pickle
    from multiprocessing import Pool
    os.makedirs(os.path.join(RUN, 'cache'), exist_ok=True)
    with Pool(nproc, initializer=setup) as pool:
        miss = [(b, c) for b in BODIES for c in pl2x.DRAWN if force or not os.path.exists(pkl('base', b, c))]
        for b, c, out in pool.imap_unordered(base_task, miss): pickle.dump(out, open(pkl('base', b, c), 'wb')); print('base', b, c, flush=True)
        res = {}
        for g, b, c, out in pool.imap_unordered(garment_task, [(g, b, c, pkl('base', b, c)) for g in gids for b in BODIES for c in pl2x.DRAWN]):
            res.setdefault((g, b), {})[c] = out; print(g, b, c, flush=True)
        for (g, b), r in res.items(): pickle.dump(r, open(pkl('g', g, b), 'wb'))
        for h, b, out in pool.imap_unordered(hat_task, [(h, b) for h in hats for b in BODIES]):
            pickle.dump(out, open(pkl('h', h, b), 'wb')); print(h, b, flush=True)

_LD = {}
def load(kind, *a):
    import pickle
    k = (kind,) + a
    if k not in _LD: _LD[k] = pickle.load(open(pkl(kind, *a), 'rb'))
    return _LD[k]

def layer_of(gid, body, c, fac, i):
    """a piece's layer for one frame (128 x 96)"""
    if gid in HATS: return load('h', gid, body)[(c, fac, i)]['L']
    return load('g', gid, body)[c][(fac, i)]['L']

def base_of(body, c, fac, i): return load('base', body, c)[(fac, i)]

def write_layers(gids, out=None):
    """the staged sheets, frame for frame on the body's (pl2_<layer>_<id>[_<group>]_<m|f>.png); NOT installed in spr/hd"""
    out = out or os.path.join(RUN, 'layers'); os.makedirs(out, exist_ok=True)
    for gid in gids:
        for b in BODIES:
            for g, clips in pl2x.GROUPS.items():
                w, h = pl2x.group_size(g); sh = Image.new('RGBA', (w, h), (0, 0, 0, 0))
                for c in clips:
                    cl = pl2x.CLIPS[c]
                    for k, fac in enumerate(FACINGS):
                        for i in range(cl['n']): sh.alpha_composite(Image.fromarray(layer_of(gid, b, c, fac, i)), (i * W, (cl['row'] + k) * FH))
                n = f'pl2_{LAYER_NAME[slot_of(gid)]}_{GARMENTS.get(gid, {}).get("layer_id", gid)}' + ('' if g == 'move' else '_' + g) + f'_{b}.png'
                sh.save(os.path.join(out, n), optimize=True)
    return out

def recolour(a, gid, cols=None):
    """a layer in other colours, as the game maps its slot keys (key set b: step for step to the chosen colour's v2 ramp)"""
    cols = DEF.get(gid, {}) if cols is None else cols; out = a.copy()
    for slot, hx_ in cols.items():
        base = HI.ramp2(pl2x.SLOT[slot], HI.kind2(slot)); to = HI.ramp2(X2.hx(hx_), 'cloth' if slot == 'ankle' else HI.kind2(slot))
        for f, t in zip(base, to):
            m = (a[..., 0] == f[0]) & (a[..., 1] == f[1]) & (a[..., 2] == f[2]) & (a[..., 3] > 0); out[m, :3] = t
    return out

_HAIRS = {}
def hair_layer(style, body, c, fac, i):
    g = pl2x.CLIPS[c]['group']; n = f'pl2_hair_{style}' + ('' if g == 'move' else '_' + g) + f'_{body}.png'
    if n not in _HAIRS: _HAIRS[n] = np.array(Image.open(os.path.join(pl2x.HD, n)).convert('RGBA'))
    r = pl2x.CLIPS[c]['row'] + FACINGS.index(fac)
    return _HAIRS[n][r * FH:(r + 1) * FH, i * W:(i + 1) * W]

def is_cut(a): return (a[..., 0] == 255) & (a[..., 1] == 0) & (a[..., 2] == 255) & (a[..., 3] > 0)

def look_layers(pieces, body, c, fac, i, cols=True, hair=True):
    """the look's layers in the composer's order (WD_Z), each recoloured to its first pick: [(name, layer)]. Facing N the scarf
    goes under the hair (underHairN: the nape's hair falls over the wrap)"""
    A = base_of(body, c, fac, i)['A'][:FH]
    ls = [('base', A)]
    hat = [g for g in pieces if g in HATS]; cut = is_cut(layer_of(hat[0], body, c, fac, i)) if hat else None
    zs = []
    for g in pieces:
        z = WD_ORDER[slot_of(g)]
        if g in TALL_BOOTS and not any(q in OVER_BOOTS and slot_of(q) == 'bottom' for q in pieces): z = WD_ORDER['bottom'] + 5   # (as the game's
        # tallOrder: over the bottom unless the BOTTOM is overBoots, a skirt. Batch 4's critic: with any overBoots piece the judge sheets kept the
        # welly under the jeans, so under a long coat the jeans showed down to the foot and the boots read as ankle shoes)
        if slot_of(g) == 'neck' and fac == 'N': z = WD_ORDER['hair'] - 1
        zs.append((z, g))
    if hair: zs.append((WD_ORDER['hair'], '_hair'))
    for z, g in sorted(zs):
        if g == '_hair':
            hl = hair_layer(HAIR[body], body, c, fac, i).copy()
            if cut is not None: hl[cut] = 0
            ls.append(('hair', hl))
        else:
            L = layer_of(g, body, c, fac, i).copy()
            if g in HATS: L[is_cut(L)] = 0
            ls.append((g, recolour(L, g) if cols else L))
    return ls

def look_frame(pieces, body, c, fac, i, cols=True, hair=True, stage=True):
    """a look's frame as the game stacks it: the tool's back part, the player's layers, the tool's front part, over its target
    (tool clips: the tool frame, 192 x 168); 96 x 128 otherwise"""
    ls = look_layers(pieces, body, c, fac, i, cols, hair); P = comp(*[l for _, l in ls])
    if not pl2x.CLIPS[c].get('tool'): return P
    rb = base_of(body, c, fac, i); full = np.zeros((H, W, 4), np.uint8); full[:FH] = P; full[FH:] = rb['A'][FH:]
    cl = pl2x.CLIPS[c]
    if not stage: return np.array(pl2x.stack(rb['back'], full, rb['front'], size=(pl2x.TW, H)))
    return np.array(pl2x.stage(fac, rb['back'], full, rb['front'], jolt=1 if i in cl.get('jolt', []) else 0, kind=c if c in ('axe', 'pick', 'hoe', 'rod') else c))

# ---------------------------------------------------------------- the night plate (sheets2x.night: moonlight only, per pixel)
def night(a):
    a = a.astype(float); l = 0.3 * a[..., 0] + 0.59 * a[..., 1] + 0.11 * a[..., 2]
    out = a.copy()
    out[..., 0] = np.minimum(255, (l * 0.75 + a[..., 0] * 0.25) * 0.34 + 6)
    out[..., 1] = np.minimum(255, (l * 0.75 + a[..., 1] * 0.25) * 0.40 + 8)
    out[..., 2] = np.minimum(255, (l * 0.75 + a[..., 2] * 0.25) * 0.56 + 14)
    return out.astype(np.uint8)
def lamp(a, lx=-6, ly=62, rad=120):
    a = a.astype(float); n = night(a).astype(float); Hh, Ww = a.shape[:2]
    yy, xx = np.mgrid[0:Hh, 0:Ww]; k = np.clip(1 - np.hypot(xx - lx, yy - ly) / rad, 0, 1) ** 1.4
    lit = a[..., :3] * np.array([1.02, 0.86, 0.64]); n[..., :3] = n[..., :3] + (lit - n[..., :3]) * k[..., None]
    return np.clip(n, 0, 255).astype(np.uint8)
def lum(a): return (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0

# ---------------------------------------------------------------- the checks (CLOTHES2.md; both bodies, every clip, every facing)
def unpack(b): return np.unpackbits(b)[:FH * W].reshape(FH, W).astype(bool)
def shift(a, dx, dy):
    out = np.zeros_like(a); h, w = a.shape[:2]
    ys0, ys1 = max(0, dy), min(h, h + dy); xs0, xs1 = max(0, dx), min(w, w + dx)
    out[ys0:ys1, xs0:xs1] = a[ys0 - dy:ys1 - dy, xs0 - dx:xs1 - dx]
    return out

def installed_base(body, c, fac, i):
    g = GROUP_OF[c]; n = 'pl2_base' + ('' if g == 'move' else '_' + g) + f'_{body}.png'
    if n not in _HAIRS: _HAIRS[n] = np.array(Image.open(os.path.join(pl2x.HD, n)).convert('RGBA'))
    r = pl2x.CLIPS[c]['row'] + FACINGS.index(fac)
    return _HAIRS[n][r * FH:(r + 1) * FH, i * W:(i + 1) * W]

def check_base_match(plant=None):
    worst, bad = 0, []
    for b in BODIES:
        for c, fac, i in frames_all():
            A = base_of(b, c, fac, i)['A'][:FH]; I = installed_base(b, c, fac, i)
            if plant == (b, c, fac, i): A = shift(A, 1, 0)
            n = int(((A != I).any(-1) & ((A[..., 3] > 0) | (I[..., 3] > 0))).sum())
            if n: bad.append(f'{b} {c} {fac}{i}: {n} px'); worst = max(worst, n)
    return worst, bad

def check_fit(gid, b, layers=None):
    r = load('g', gid, b); worst, frames, left, kept = 0, [], 0, 0
    for c, d in r.items():
        for (fac, i), rec in d.items():
            n, l_, k_ = rec['fit']; left += l_; kept += k_
            if n: frames.append(f'{c} {fac}{i}: {n}'); worst = max(worst, n)
    return worst, frames, left, kept

def drift(gid, b, plant=None):
    """each frame's rigid region against the first frame of its clip and facing with the same body shape there, moved by its
    whole-pixel offset: the colours over the pixels both show (eroded a pixel). plant: (clip, facing, i) shifted 1 px"""
    r = load('g', gid, b); worst, bad, n_cmp = 0, [], 0
    for c in pl2x.DRAWN:
        first = {}
        for fac in FACINGS:
            for i in range(pl2x.CLIPS[c]['n']):
                rec = r[c][(fac, i)]; L = rec['L']; reg = unpack(rec['rigid'][0]); key, org = rec['rigid'][1], rec['rigid'][2]
                if plant == (c, fac, i): L = shift(L, 1, 0); reg = shift(reg, 1, 0)
                k = (fac, key)
                if not key or not reg.any(): continue
                if k not in first: first[k] = (L, reg, org); continue
                L0, r0, o0 = first[k]; dx, dy = org[0] - o0[0], org[1] - o0[1]
                if plant == (c, fac, i): dx, dy = dx, dy
                L0s, r0s = shift(L0, dx, dy), shift(r0, dx, dy)
                both = (reg & r0s) if gid in SHOE_KINDS else ndi.binary_erosion(reg & r0s, structure=np.ones((3, 3), bool)); n_cmp += 1   # (a planted
                # shoe is compared exactly: eroded, its 3-row region kept only the sole's even middle row, and a 1 px slide measured 0)
                n = int((both & (L[..., :3] != L0s[..., :3]).any(-1)).sum())
                if n: bad.append(f'{c} {fac}{i}: {n} px'); worst = max(worst, n)
    return worst, bad, n_cmp

def lone(a, mask):
    """pixels of mask with no same-colour 8-neighbour in a"""
    key = (a[..., 0].astype(np.int64) << 24) | (a[..., 1].astype(np.int64) << 16) | (a[..., 2].astype(np.int64) << 8) | a[..., 3]
    same = np.zeros(mask.shape, bool)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dx or dy: same |= shift(key, dx, dy) == key
    return mask & ~same

def outline_keys(slots):
    return {tuple(HI.ramp2(pl2x.SLOT[s], HI.kind2(s))[0]) for s in slots}

def speckle(gid, b):
    """anti-flicker (STANDARD 6.3): the garment's and the bared skin's fills with no same-colour 8-neighbour in the frame as
    composed (base + layer); outlines left out (a 1 px outline corner is drawn)"""
    G = GARMENTS.get(gid) or HATS[gid]; fills = (keys_of(*G['keys']) | keys_of(*SKIN_SLOTS)) - outline_keys(G['keys'] + SKIN_SLOTS)
    worst, bad = 0, []
    for c, fac, i in frames_all():
        L = layer_of(gid, b, c, fac, i)
        if gid in HATS: L = L.copy(); L[is_cut(L)] = 0
        rb = base_of(b, c, fac, i); a = comp(rb['A'][:FH], L)
        shown = np.ones((FH, W), bool)
        if 'front' in rb:   # (what the tool's front part covers, and the pixel beside it, never shows)
            shown = ~ndi.binary_dilation(rb['front'][:FH, pl2x.TOX:pl2x.TOX + W, 3] > 0, iterations=1)
        n = int((lone(a, (L[..., 3] > 0) & in_set(a, fills)) & shown).sum())
        if n: bad.append(f'{c} {fac}{i}: {n}'); worst = max(worst, n)
    return worst, bad

RULES = {'hood': {'S': 'centre', 'N': 'centre', 'W': 'right', 'E': 'left'},
         'neckline': {'S': 'present', 'N': 'absent', 'W': 'left', 'E': 'right'},
         'scarf_front': {'S': 'right', 'N': 'absent', 'W': 'left?', 'E': 'right?'},
         'scarf_back': {'S': 'absent', 'N': 'left', 'W': 'right?', 'E': 'left?'},   # (?: on the far side, hidden or on its side)
         'bag': {'S': 'left', 'N': 'right', 'W': 'absent', 'E': 'present'}}   # (batch 6) the satchel's bag at the wearer's right hip: facing S the
# screen's left, facing N its right; side on it shows only facing E (the right side toward the camera)
def rule_ok(rule, px, dx):
    if rule.endswith('?'): return px <= 2 or rule_ok(rule[:-1], max(px, 4), dx)
    return {'present': px >= 4, 'absent': px <= 2, 'centre': px >= 4 and abs(dx) <= 1.5, 'left': px >= 4 and dx <= -2.0,
            'right': px >= 4 and dx >= 2.0}[rule]
def turned(gid, b, mirror=False):
    """each direction feature where it belongs in every facing (STANDARD 7), on every idle, walk and run frame: (bad, n)"""
    r = load('g', gid, b); bad = []; n = 0
    for c in ('idle', 'walk', 'run'):
        for (fac, i), rec in r[c].items():
            for f, (px, dx) in rec['feat'].items():
                if mirror and fac in ('W', 'E'): dx = -dx
                n += 1
                if not rule_ok(RULES[f][fac], px, dx): bad.append(f'{f} {c} {fac}{i} ({px} px, {dx:+.1f} from the neck; want {RULES[f][fac]})')
    return bad, n

BOTTOMS = [g for g in SAMPLE if GARMENTS[g]['slot'] == 'bottom']; TOPS = [g for g in SAMPLE if GARMENTS[g]['slot'] == 'top']
def underwear(a): return int(in_set(a, {X2.hx(c) for c in RAMPS['undl2']}).sum())
def undershirt(a): return int(in_set(a, {X2.hx(c) for c in RAMPS['undl']}).sum())
def no_underwear(b, bottoms=None, tops=None):
    """no pixel of the base's shorts (undl2) under any hem, in any frame (sit and every swing included): each bottom on the
    base; then every top over every bottom, where the base's undershirt (undl) must not show either"""
    bad, n = [], 0
    for g in bottoms if bottoms is not None else BOTTOMS:
        for c, fac, i in frames_all():
            a = comp(base_of(b, c, fac, i)['A'][:FH], layer_of(g, b, c, fac, i)); n += 1; u = underwear(a)
            if u: bad.append(f'{g} {c} {fac}{i}: {u} px')
    for t in tops if tops is not None else TOPS:
        if GARMENTS.get(t, {}).get('onepiece'):   # (batch 4) a one-piece is worn with no bottom: on the bare base, neither shorts nor undershirt
            for c, fac, i in frames_all():
                a = comp(base_of(b, c, fac, i)['A'][:FH], layer_of(t, b, c, fac, i)); n += 1; u = underwear(a) + undershirt(a)
                if u: bad.append(f'{t} alone {c} {fac}{i}: {u} px')
        for g in bottoms if bottoms is not None else BOTTOMS:
            for c, fac, i in frames_all():
                a = comp(base_of(b, c, fac, i)['A'][:FH], layer_of(g, b, c, fac, i), layer_of(t, b, c, fac, i)); n += 1
                u = underwear(a) + undershirt(a)
                if u: bad.append(f'{t}+{g} {c} {fac}{i}: {u} px')
    return bad, n

# the skin's MID step (STANDARD 10b: the cleavage line in the skin's mid step): today's skin ramp's mid key (hd_index.ramp()[2],
# value .79) is the step the game's wdKeys2 maps onto the v2 ramp's step 2; the v2 key set's six steps have no step named mid, so
# the line is drawn and checked in that key (STANDARD 2's older wording calls it the shadow step: the same key)
SKIN_MID = tuple(HI.ramp2(pl2x.SLOT['skin'], 'skin')[2])
def line_ok(d, a):
    """the cleavage option's change in one frame: '' if it is one gentle line (1 px wide, 3-5 px long, one stroke with no fork,
    every pixel the skin's mid step, SKIN_MID), else why not"""
    n = int(d.sum())
    if not n: return ''
    if n > 5: return f'{n} px (want 5 or fewer)'
    if any(tuple(a[y, x, :3]) != SKIN_MID for y, x in zip(*np.nonzero(d))): return 'not all in the skin\'s mid step'
    if (d.sum(1) > 1).any(): return 'wider than 1 px'
    lab, k = ndi.label(d, structure=np.ones((3, 3), bool))
    if k != 1: return f'{k} pieces'
    nb = ndi.convolve(d.astype(int), np.ones((3, 3), int), mode='constant') - 1
    if (nb[d] > 2).any(): return 'forked'
    return ''
def cleavage(b, plant=None):
    """the option against the top without it, every frame: (frames with the line, bad)"""
    seen, bad = 0, []
    for c, fac, i in frames_all():
        A = base_of(b, c, fac, i)['A'][:FH]   # (as composed: a pixel the base already has in the line's colour drops out of one layer)
        x = comp(A, layer_of('lowcut_cl', b, c, fac, i)); y = comp(A, layer_of('lowcut', b, c, fac, i))
        if plant is not None and (c, fac, i) == ('idle', 'S', 0): x = plant(x.copy(), y)
        d = (x != y).any(-1)
        if b == 'm':
            if d.any(): bad.append(f'{c} {fac}{i}: the male body changed ({int(d.sum())} px)')
            continue
        if d.any(): seen += 1
        if fac != 'S' and d.any(): bad.append(f'{c} {fac}{i}: shows facing {fac}')
        why = line_ok(d, x)
        if d.any() and (int(d.sum()) < 3 and c == 'idle'): why = why or f'{int(d.sum())} px (want 3-5)'
        if why: bad.append(f'{c} {fac}{i}: {why}')
    return seen, bad

def arm_new(gid, b):
    """the arm check (style2x: every arm one connected limb, never through the head or the body) on the garment's frames: the
    verdicts it fails that the base's same frame passes"""
    r = load('g', gid, b); bad = []
    for c in pl2x.DRAWN:
        for (fac, i), rec in r[c].items():
            base = {(x[0], x[1]) for x in base_of(b, c, fac, i)['arm']}
            new = [x for x in rec['arm'] if (x[0], x[1]) not in base]
            if new: bad.append(f'{c} {fac}{i}: ' + '; '.join(f'{x[0]} {x[2]}' for x in new))
    return bad

TOOLC = [c for c in pl2x.DRAWN if pl2x.CLIPS[c].get('tool')]
MIDLINE = ('axe', 'pick', 'hoe', 'rod')   # two-handed tools, held in the body's middle plane side on
OFF_BODY = 3   # px past the body's own silhouette from which a garment stands off it (as the hair's crown features, hair2v.FEATURE)
def tool_checks(gid, b):
    """(the tool's parts the garment frame draws against the shared sheets', the stack against the whole frame, side-on meetings,
    front and back meetings)"""
    r = load('g', gid, b); tp, dp, side, fb = [], [], [], []
    for c in TOOLC:
        for (fac, i), rec in r[c].items():
            if rec['tparts']: tp.append(f'{c} {fac}{i}: {rec["tparts"]} px')
            if rec['depth']: dp.append(f'{c} {fac}{i}: {rec["depth"]} px')
            if 'meet' in rec and rec['meet'] and c in MIDLINE: side.append(f'{c} {fac}{i}: {rec["meet"]} px')
            if 'meet_masks' in rec:
                add, tm, fr, bk = rec['meet_masks']
                if not add.any(): continue
                tool = fr if fac == 'S' else bk
                player = base_of(b, c, fac, i)['A'][..., 3] > 0
                off = add & ~ndi.binary_dilation(player, structure=np.ones((3, 3), bool), iterations=OFF_BODY)   # (standing off the body)
                got = meet_front(fac, tool, off, player)
                if got: fb.append(f'{c} {fac}{i}: ' + ', '.join(f'{k} {px} px' for px, k in got))
    return tp, dp, side, fb

# ---- hats
def hat_checks(hid, b, plant=None):
    """hat-drift (each frame against the first with its facing and pitch, moved by the head's offset: 0 px), hat-fit (base +
    layer against the hat drawn on that frame's own head, at most 4 px), hat-in-frame, tool-meets-hat (side on the tool and the
    hands keep 2 px of background from the hat; facing S and N as the game stacks them, a crossing, the part behind leaving a broad
    edge, or hidden; never a kiss or a 1 px gap) and the brim turned (side on its short front toward the facing)"""
    r = load('h', hid, b); worst, bad, first = 0, [], {}
    fitw, fitb, edge, meets = 0, [], [], []
    for (c, fac, i), rec in sorted(r.items(), key=lambda kv: (kv[0][0], kv[0][1], kv[0][2])):
        L = rec['L']; hm = (L[..., 3] > 0) & ~is_cut(L)
        if plant == (c, fac, i): L = shift(L, 1, 0); hm = shift(hm, 1, 0)
        k = (c, fac, rec['pitch'])
        if k not in first: first[k] = (L, hm, rec['off'])
        else:
            L0, h0, o0 = first[k]; dx, dy = rec['off'][0] - o0[0], rec['off'][1] - o0[1]
            L0s, h0s = shift(L0, dx, dy), shift(h0, dx, dy)
            both = ndi.binary_erosion(hm & h0s, structure=np.ones((3, 3), bool))
            n = int((both & (L[..., :3] != L0s[..., :3]).any(-1)).sum())
            if n: bad.append(f'{c} {fac}{i}: {n} px'); worst = max(worst, n)
        if rec['fit'] > 4: fitb.append(f'{c} {fac}{i}: {rec["fit"]} px')
        fitw = max(fitw, rec['fit'])
        e = int(hm[:, :1].sum() + hm[:, -1:].sum())
        if e: edge.append(f'{c} {fac}{i}: {e} px')
        if c in TOOLC:
            rb = base_of(b, c, fac, i); tm = rb['tool'][:FH]
            if fac in ('W', 'E'):
                hands = np.unpackbits(rec['hands'])[:H * W].reshape(H, W).astype(bool)[:FH]
                K8 = np.ones((3, 3), bool)
                n1 = int((ndi.binary_dilation(tm, structure=K8, iterations=2) & hm).sum())
                n2 = int((ndi.binary_dilation(hands, structure=K8, iterations=1) & hm).sum())
                if n1 or n2: meets.append(f'{c} {fac}{i}: ' + (f'tool within 2 px {n1} px' if n1 else '') + (f' hands {n2} px' if n2 else ''))
            elif fac == 'S':   # (facing N: the hat rule, overhead(), below)
                tool = rb['front'][:FH, pl2x.TOX:pl2x.TOX + W, 3] == 255   # (the smear is no solid tool)
                got = meet_front(fac, tool, hm, rb['A'][:FH, :, 3] > 0)
                if got: meets.append(f'{c} {fac}{i}: ' + ', '.join(f'{k} {px} px' for px, k in got))
    # the brim turned: side on, its short front reach toward the facing (beyond the head, measured on the idle at the brim's rows)
    tb = []
    for fac in FACINGS:
        L = r[('idle', fac, 0)]['L']; hm = (L[..., 3] > 0) & ~is_cut(L); A = base_of(b, 'idle', fac, 0)['A'][:FH]
        rows = [y for y in range(FH) if hm[y].any() and (A[y, :, 3] > 0).any() and y < 50]
        lo = max(np.nonzero(A[y, :, 3])[0].min() - np.nonzero(hm[y])[0].min() for y in rows)
        hi = max(np.nonzero(hm[y])[0].max() - np.nonzero(A[y, :, 3])[0].max() for y in rows)
        want = {'W': lo < hi, 'E': hi < lo, 'S': abs(lo - hi) <= 1, 'N': abs(lo - hi) <= 1}[fac]
        if not want: tb.append(f'{fac}: past the head {lo} px left, {hi} px right')
    ov = overhead(hid, b, plant=plant if isinstance(plant, tuple) and len(plant) == 2 else None)
    return dict(drift=(worst, bad), fit=(fitw, fitb), edge=edge, meet=meets, turned=tb, overhead=ov)

# ---- the night plate: every garment against the skin and the hair, in value
_STEP = {}
def step_of():
    """each v2 key colour's step (0 outline .. 5 highlight) and its kind: 'skin', 'hair' or 'cloth'"""
    if not _STEP:
        for n, h in HI._slots():
            k = HI.kind2(n)
            if not k: continue
            for j, c in enumerate(HI.ramp2(pl2x.SLOT[n], k)): _STEP.setdefault(tuple(c), (j, k))
    return _STEP

def regions(piece, pieces, body, c, fac, i, cols=None):
    """a look's composite and, per pixel, what is on top: 1 skin, 2 hair, 3 the piece, 4 another piece, 5 the rest; its step"""
    st = step_of(); A = base_of(body, c, fac, i)['A'][:FH]
    def classify(a, own):
        kd = np.zeros((FH, W), np.int8); sp = np.full((FH, W), -1, np.int8)
        for y, x in zip(*np.nonzero(a[..., 3])):
            v = st.get(tuple(int(q) for q in a[y, x, :3]))
            if v is None: kd[y, x] = 5; continue
            sp[y, x] = v[0]; kd[y, x] = 1 if v[1] == 'skin' else 2 if v[1] == 'hair' else own
        return kd, sp
    out = A.copy(); kd, sp = classify(A, 5)
    raw = dict(look_layers(pieces, body, c, fac, i, cols=False)); colr = dict(look_layers(pieces, body, c, fac, i, cols=True))
    for name in [n for n, _ in look_layers(pieces, body, c, fac, i, cols=False)][1:]:
        L = raw[name]; m = L[..., 3] > 0
        k2, s2 = classify(L, 3 if name == piece else 4)
        if name == 'hair': k2 = np.where(m, 2, 0).astype(np.int8)
        L2 = colr[name] if not (cols is not None and name == piece) else recolour(L, name, cols)
        out[m] = L2[m]; kd[m] = k2[m]; sp[m] = s2[m]
    return out, kd, sp

NIGHT_GAP = 0.08
# (batch 2, the coordinator's ruling 1) fully clothed, a frame shows only a little skin, and from behind only the shaded neck and hands:
# the skin's median there drops to the cloth's (the default look's red shirt read 0.004 from the skin at axe N2). Where a frame shows
# under SKIN_LOW px of skin fill, the piece is measured against the skin tone's mid step on the night plate, a constant: the middle of
# STANDARD 5's five lit steps (deep, shadow, base, light, highlight), the base (v2 step 3), the value that skin measures where it shows
SKIN_LOW = 200   # (the ruling said 60; fully clothed from behind the shaded neck, ears and hands come to 123-185 px, facing S, W, E 400-611)
def skin_mid_night(hexs=None):
    """the skin tone's mid step (v2 step 3) as the night plate shows it"""
    R = HI.ramp2(X2.hx(hexs) if hexs else tuple(pl2x.SLOT['skin']), 'skin')
    return float(lum(night(np.array([[list(R[3]) + [255]]], np.uint8)))[0, 0])
def skin_ref(nl, SK, hexs=None):
    """(the skin's night value a piece is measured against, whether it is the constant)"""
    if int(SK.sum()) >= SKIN_LOW: return float(np.median(nl[SK])), False
    return skin_mid_night(hexs), True

def night_measure(piece, pieces, body, c='idle', fac='S', i=0, cols=None, plant_skin=None):
    """on the night plate (moonlight only): the piece against the skin over the whole figure, and at every place it touches the
    skin or the hair, the piece's pixels within 3 px of the other's against the other's within 3 px of it (outlines left out).
    plant_skin: a number of skin pixels to keep (the can-fail: a frame made to show under SKIN_LOW)"""
    a, kd, sp = regions(piece, pieces, body, c, fac, i, cols); nl = lum(night(a))
    G = (kd == 3) & (sp > 0); SK = (kd == 1) & (sp > 0); HR = (kd == 2)
    if piece in STRAP_PIECES:   # (batch 6 lock, a DECISION for the coordinator) a strap's 1 px lit line (the bag's highlight, held) is left out of
        # the area median like a glint: a 3 px strap is outline, lit line, outline, so in a frame showing only straps (the satchel facing W) its
        # lit line WAS the piece's median and sat on the skin's value. The strap's own night line is night-strap's; such a frame reads as a trim
        G &= ~in_set(layer_of(piece, body, c, fac, i), {tuple(int(v) for v in HI.ramp2(pl2x.SLOT['acc'], HI.kind2('acc'))[5])})
    if plant_skin is not None:
        ys, xs = np.nonzero(SK); SK = np.zeros_like(SK); SK[ys[:plant_skin], xs[:plant_skin]] = True
    HR &= ~in_set(a, outline_keys(('hair',)) | {(0, 0, 0)})
    K = np.ones((3, 3), bool); out = {}
    if not G.any(): return None
    med = lambda m: float(np.median(nl[m])) if m.any() else None
    sref, const = skin_ref(nl, SK) if SK.any() else (None, False)
    out['skin'] = abs(med(G) - sref) if sref is not None else None
    out['skin_const'] = 1.0 if const else 0.0
    # (the riding boots' lock: at night, male, idle S, the knee's skin and the taupe cuff came out the same grey) a piece's second
    # colour where it touches the skin: its pixels within 3 px of the skin against the skin's within 3 px of them, 0.08 apart
    # (the coordinator, after the lock) enforced only where the second colour is a BAND against the skin: a piece of it 3+ px thick (a 3x3
    # block fits in it, its outline counted) that borders the skin along 4+ px, as the cuff did; a thinner trim (a sneaker's sole edge, a
    # hoodie's cords, a scarf's stripe) is a NOTE (touch2_skin). band2_skin: the bands' fill within 3 px of the skin against that skin
    k2 = (GARMENTS.get(piece) or HATS.get(piece))['keys'][1:]
    if k2:
        raw = layer_of(piece, body, c, fac, i)
        A2 = (kd == 3) & in_set(raw, keys_of(*k2)); G2 = A2 & (sp > 0); band = np.zeros_like(A2)
        lab, n_ = ndi.label(A2, structure=K); SKA = kd == 1; K4 = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)
        for j in range(1, n_ + 1):
            cm = lab == j
            if ndi.binary_erosion(cm, structure=K).any() and int((cm & ndi.binary_dilation(SKA, K4)).sum()) >= BAND_BORDER: band |= cm
        for nm_, R2 in (('band2_skin', G2 & band), ('touch2_skin', G2 & ~band)):
            g2 = R2 & ndi.binary_dilation(SK, K, iterations=3); r2 = SK & ndi.binary_dilation(R2, K, iterations=3)
            if g2.sum() >= 6 and r2.sum() >= 6: out[nm_] = abs(med(g2) - med(r2))
    out['hair_whole'] = abs(med(G) - med(HR)) if HR.any() else None
    for nm, R in (('skin', SK), ('hair', HR)):
        gl = G & ndi.binary_dilation(R, K, iterations=3); rl = R & ndi.binary_dilation(G, K, iterations=3)
        if rl.sum() >= 6 and gl.sum() >= 6:   # (a contact: 6 px or more on each side; round 2: the hood's corner 3 px from the hair
            # across the neck, 2 px of it, read as one)
            out['touch_' + nm] = abs(med(gl) - med(rl))
            if nm == 'hair':
                # the lit edge (the coordinator's round-2 ruling): where the piece meets the hair, a rim, a lining or a lit top plane
                # parts them if it is 0.08+ from BOTH the hair there and the piece over the figure. Its share: of the piece's pixels
                # at the contact (within 3 px of the hair, as above), those with such a pixel within 2 px of them
                Gall = (kd == 3)   # (the piece's own pixels, its outline included: the lit edge is a step of its ramp)
                lit = Gall & ~in_set(a, {(0, 0, 0)}) & (np.abs(nl - med(rl)) >= NIGHT_GAP) & (np.abs(nl - med(G)) >= NIGHT_GAP) & (sp > 0)
                out['lit_hair'] = float((gl & ndi.binary_dilation(lit, K, iterations=2)).sum() / max(1, gl.sum()))
    return out

def night_check(piece, cols=None, frames=(('idle', 0), ('walk', 2), ('axe', 2), ('sit', 0)), facings=FACINGS, plant_skin=None):
    pieces_for = lambda b: [piece] + LOOKS[piece][b]
    worst = {'skin_const': 0}; bad = []
    for b in BODIES:
        for c, i in frames:
            for fac in facings:
                m = night_measure(piece, pieces_for(b), b, c, fac, i, cols, plant_skin=plant_skin)
                if m is None: continue
                for k, v in m.items():
                    if v is None: continue
                    if k == 'skin_const': worst[k] += int(v); continue   # (how many frames measured against the constant)
                    if k == 'lit_hair' and m.get('touch_hair', 1.0) >= NIGHT_GAP: continue   # (batch 6 verdict: the share is read only where the contact needs
                    # it, under 0.08; a frame that passes by value (the choker's axe N2, 0.136 apart, 0% lit) printed "at least 0%" beside the 82% it has)
                    worst[k] = min(worst.get(k, 1.0), v)
                    if k == 'touch2_skin' and v < NIGHT_GAP:
                        worst.setdefault('touch2_notes', []).append(f'{b} {c} {fac}{i} {v:.3f}'); continue
                    if k == 'skin' and v < NIGHT_GAP: bad.append(f'{b} {c} {fac}{i} {k} {v:.3f}')
                    if k == 'band2_skin' and v < NIGHT_GAP: bad.append(f'{b} {c} {fac}{i} a band of its second colour at the skin {v:.3f}')
                    # where it touches the hair: the whole contact 0.08 apart, or a lit edge along most of it
                    if k == 'touch_hair' and v < NIGHT_GAP and m.get('lit_hair', 0.0) < LIT_SHARE:
                        bad.append(f'{b} {c} {fac}{i} hair contact {v:.3f}, lit edge along {m.get("lit_hair", 0.0):.0%}')
    return worst, bad
def sock_night(g, cols=None, frames=(('idle', 0), ('walk', 2), ('sit', 0))):
    """(batch 3) a sock is drawn in the ankle slot's keys (skin keys to the classifier), so night_check can't tell it from the skin: here
    the sock is its own layer's pixels as they show; against the skin within 3 px of them (medians on the night plate), every frame given,
    S W N E, both bodies; its fill only (its held lit top edge and its outline are lines, left out as night_check leaves outlines out):
    (worst gap, [(frame, gap)] under NIGHT_GAP, (the lit edge's least gap to the fill, its frame))"""
    cols = cols or DEF[g]; worst, bad, edge = 9.0, [], None; sk = keys_of(*SKIN_SLOTS)
    for b in BODIES:
        for c, i in frames:
            for fac in FACINGS:
                ls = look_layers(LOOKS[g][b] + [g, 'shoes'], b, c, fac, i, cols=True)
                ls = [(n, recolour(layer_of(g, b, c, fac, i), g, cols) if n == g else l) for n, l in ls]
                a = comp(*[l for _, l in ls]); nl = lum(night(a))
                Lg = dict(ls)[g]; raw = layer_of(g, b, c, fac, i); sock = (Lg[..., 3] > 0) & (a == Lg).all(-1)
                R = [tuple(q) for q in HI.ramp2(pl2x.SLOT['ankle'], HI.kind2('ankle'))]
                lit = sock & in_set(raw, {R[5]}); line = sock & in_set(raw, {R[0]})   # (its held lit top edge, its outline: lines, left out)
                fill = sock & ~lit & ~line
                skin = in_set(a, sk) & ~sock
                gs = fill & ndi.binary_dilation(skin, iterations=3); rs = skin & ndi.binary_dilation(sock, iterations=3)
                if gs.sum() < 4 or rs.sum() < 4: continue
                gap = abs(float(np.median(nl[gs])) - float(np.median(nl[rs]))); worst = min(worst, gap)
                if gap < NIGHT_GAP: bad.append(f'{b} {c} {fac}{i} {gap:.3f}')
                if lit.sum() >= 3 and fill.any():
                    le = abs(float(np.median(nl[lit])) - float(np.median(nl[fill])))
                    if edge is None or le < edge[0]: edge = (le, f'{b} {c} {fac}{i}')
    return worst, bad, edge

def is_trim(gid):
    """(batch 6) no part of the piece 3 px thick (a 3x3 block of its own fill keys) in any idle facing, either body: a trim, not a band"""
    fills = keys_of(*GARMENTS[gid]['keys']) - outline_keys(GARMENTS[gid]['keys'])
    for b in BODIES:
        for fac in FACINGS:
            L = layer_of(gid, b, 'idle', fac, 0)
            if ndi.binary_erosion(in_set(L, fills), structure=np.ones((3, 3), bool)).any(): return False
    return True

LIT_SHARE = 0.6   # of the contact with the hair a lit edge runs along (a rim, a lining, a lit top plane)
BAND_BORDER = 4   # px: a second colour's band (3+ px thick) bordering the skin along this many or more must clear it at night (the cuff)

# ---- (batch 2, the critic's note for every batch) a top's pale and white dyes at night on the palest skin the maker offers: the top
# must never read as unclothed. Each dye against the pale skin (medians on the night plate, outlines left out), idle S W N E
PALE_SKIN = '#fbe4d4'
PALE_DYES = ('#f4f0e8', '#e8e0d0', '#d8ccb0')
def skin_to(a, hexs):
    """the skin slots' keys mapped onto another skin's v2 ramp (as the game's wdKeys2 does for the maker's skin)"""
    out = a.copy(); to = HI.ramp2(X2.hx(hexs), 'skin')
    for sl in SKIN_SLOTS:
        for f, t in zip(HI.ramp2(pl2x.SLOT[sl], HI.kind2(sl) or 'skin'), to):
            m = (a[..., 0] == f[0]) & (a[..., 1] == f[1]) & (a[..., 2] == f[2]) & (a[..., 3] > 0); out[m, :3] = t
    return out

def night_pale(piece, slot='top_phase0', dyes=PALE_DYES, skin=PALE_SKIN, frames=(('idle', 0),)):
    """[(dye, worst gap, where)]: each pale dye of the piece against the pale skin on the night plate (under SKIN_LOW px of skin:
    against the pale skin's mid step)"""
    out = []
    for hx_ in dyes:
        cols = dict(DEF.get(piece, {})); cols[slot] = hx_; worst = (9.0, '')
        for b in BODIES:
            for c, i in frames:
                for fac in FACINGS:
                    a, kd, sp = regions(piece, [piece] + LOOKS[piece][b], b, c, fac, i, cols)
                    nl = lum(night(skin_to(a, skin))); G = (kd == 3) & (sp > 0); SK = (kd == 1) & (sp > 0)
                    if G.any() and SK.any():
                        g = abs(float(np.median(nl[G])) - skin_ref(nl, SK, skin)[0])
                        if g < worst[0]: worst = (g, f'{b} {c} {fac}{i}')
        out.append((hx_, worst[0], worst[1]))
    return out

# ---- (batch 2, the coordinator's ruling 2) a white top by moonlight has the skin's own value, so no whole-area gap is possible and
# the maker's whites stay. "Never reads as unclothed" (STANDARD 3) means: wherever a pale piece meets skin (the neckline, the sleeve
# ends, the hem, the midriff's edge) a 1 px seam or edge line parts them, 0.08+ from BOTH the cloth and the skin on the night plate,
# AND at least one fold shadow shows on the torso. Run for every dye whose area gap is under 0.08, on every top
PALE_FRAMES = (('idle', 0), ('walk', 2), ('sit', 0))
FOLD_MIN = 3   # px: a fold shadow on the torso, one connected run this long or longer
_TORSO = {}
def torso_area(piece, b, c, fac, i):
    """the piece's torso as the frame shows it (its torso and bust parts on top), less the cast shadows of the arms, the hands and
    the head (they are shadows, not folds) and the hem's band (its last 3 rows)"""
    k = (piece, b, c, fac, i)
    if k not in _TORSO:
        F = build(piece, b, fac, c, i); nm = pl2x.top_names(F)
        t = np.isin(nm, ['torso', 'bust'])[:FH]
        # (the frame's own cast shadows, exactly as the renderer throws them, and 1 px round each caster: its outline)
        cast = np.zeros((H, W), bool); near = np.zeros((H, W), bool)
        for cname, dx, dy, recv, steps in F.casts:
            cm = parts_mask(F, lambda n, cname=cname: n in cname); cast |= shift(cm, dx, dy) | shift(cm, dx, 0) | shift(cm, 0, dy); near |= cm
        t &= ~(ndi.binary_dilation(cast, iterations=1) | ndi.binary_dilation(near, iterations=1))[:FH]
        ys = np.nonzero(t.any(1))[0]
        if len(ys): t[max(0, ys.max() - 2):] = False
        _TORSO[k] = t
    return _TORSO[k]

def pale_edges(piece, cols, b, c, fac, i, skin=PALE_SKIN, plant=None):
    """one frame: (the piece's pixels touching skin, of them unparted, the longest fold shadow on the torso in px). A contact is
    a piece pixel 4-beside a skin pixel; it is parted when either is a line: 0.08+ on the night plate from both the cloth's median
    and the skin's (an outline, a seam or trim, a cloth or skin shadow). plant(a, kd): a fault painted on the composite"""
    a, kd, sp = regions(piece, [piece] + LOOKS[piece][b], b, c, fac, i, cols)
    a = skin_to(a, skin)
    if plant is not None: a = plant(a, kd)
    nl = lum(night(a)); G = kd == 3; SKo = kd == 1
    if not G.any() or not SKo.any(): return 0, 0, 0
    gmed = float(np.median(nl[G & (sp > 0)])); smed = skin_ref(nl, SKo & (sp > 0), skin)[0]
    # (round 3) the dyed cloth's own median: a two-tone top's second colour (the raglan's grey sleeves, half the piece) pulled the whole
    # piece's median down onto a white body's deep seam, which then read as no line. For a one-colour top it is the same median
    raw = layer_of(piece, b, c, fac, i); own = G & (sp > 0) & in_set(raw, keys_of('top_phase0'))
    if own.sum() >= 20: gmed = float(np.median(nl[own]))
    line = (np.abs(nl - gmed) >= NIGHT_GAP) & (np.abs(nl - smed) >= NIGHT_GAP)
    touch = np.zeros_like(G); bad = np.zeros_like(G)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nb = shift(SKo, dx, dy); touch |= G & nb
        bad |= G & ~line & shift(SKo & ~line, dx, dy) & (np.abs(nl - shift(nl, dx, dy)) < NIGHT_GAP)   # (or the two pixels are 0.08 apart there)
    if piece in ('lowcut', 'lowcut_cl'): bad &= ~scoop_knot(build(piece, b, fac, c, i))[:FH]   # (the scoop's lowest point: STANDARD 2b)
    # a fold shadow is a LINE (1-2 px wide): the dark pixels a 3x3 opening removes; the torso's shaded plane is a shade, not a fold
    fold = 0; dark = torso_area(piece, b, c, fac, i) & G & (sp > 0) & (nl <= gmed - NIGHT_GAP)   # (the dyed cloth's median, as above)
    dark &= ~ndi.binary_opening(dark, structure=np.ones((3, 3), bool))
    if dark.any():
        lab, n_ = ndi.label(dark, structure=np.ones((3, 3), bool)); fold = int(max(ndi.sum(dark, lab, range(1, n_ + 1))))
    return int(touch.sum()), int(bad.sum()), fold

def pale_check(piece, slot='top_phase0', dyes=PALE_DYES, skin=PALE_SKIN, frames=PALE_FRAMES, plant=None):
    """[(dye, area gap, its frame, [faults])]: for each dye under NIGHT_GAP by area, the edge and fold rule in every frame and facing,
    both bodies"""
    out = []
    for hx_, g, wh in night_pale(piece, slot, dyes, skin):
        bad = []
        if g < NIGHT_GAP:
            cols = dict(DEF.get(piece, {})); cols[slot] = hx_
            for b in BODIES:
                for c, i in frames:
                    for fac in FACINGS:
                        t, u, fold = pale_edges(piece, cols, b, c, fac, i, skin, plant)
                        why = ([f'{u} of {t} px at the skin unparted'] if u else []) + ([f'no fold shadow on the torso (longest {fold} px)'] if fold < FOLD_MIN else [])
                        if why: bad.append(f'{b} {c} {fac}{i}: ' + ', '.join(why))
        out.append((hx_, g, wh, bad))
    return out

# ---- the can-fail self-tests: each new check fails on a planted fault
def selftests():
    out = []
    b = 'f'; c, fac, i = 'walk', 'S', 2
    A = base_of(b, c, fac, i)['A'][:FH]; L = layer_of('crop', b, c, fac, i).copy()
    B = comp(A, L); L2 = L.copy(); ys, xs = np.nonzero(in_set(L, keys_of('top_phase0'))); L2[ys[:3], xs[:3]] = 0
    n = fit_count(A, L2, B)[0]; out.append(('cloth-fit-can-fail', n >= 1, f'3 garment pixels dropped from the crop top\'s layer measure {n} px'))
    w, _, _ = drift('hoodie', b, plant=('walk', 'S', 2)); out.append(('cloth-drift-can-fail', w > 0, f'a planted 1 px shift on the hoodie\'s walk S2 measures {w} px'))
    if os.path.isdir(os.path.join(RUN, 'cache_shoes_r1')):   # (shoes round 2: round 1's riding boots showed the sliver the critic saw)
        bad_, n_ = with_cache('cache_shoes_r1', ['ridingboots'], lambda: boot_gap('ridingboots', 'm'))
        out.append(('boot-gap-can-fail', bool(bad_), f'round 1\'s riding boots on him read {len(bad_)} frames with a 1-row sliver ({bad_[0] if bad_ else "passed"})'))
    for sk in [g for g in SHOES if os.path.exists(pkl('g', g, b))][:1]:   # (shoes round 2: the planted-shoe drift can fail)
        w, _, n_ = drift(sk, b, plant=('axe', 'W', 3)); out.append(('cloth-drift-shoes-can-fail', w > 0 and n_ > 0, f'the {sk} shifted 1 px on the axe\'s W3 (a planted foot) measure {w} px over {n_} comparisons'))
    bad, _ = turned('scarf', b, mirror=True); out.append(('turned-can-fail', len(bad) > 0, f'the scarf with its side-on features mirrored reads {len(bad)} faults'))
    bad, _ = no_underwear(b, bottoms=['crop'], tops=[]); out.append(('no-underwear-can-fail', len(bad) > 0, f'the crop top over the bare base (no bottom) shows the base\'s shorts in {len(bad)} frames'))
    sh, dp = list(SKIN_MID) + [255], list(HI.ramp2(pl2x.SLOT['skin'], 'skin')[1]) + [255]
    def p6(x, y): x[76:82, 47] = sh; return x                                      # (the line drawn 6 px long)
    def pfork(x, y): x[81, 47] = y[81, 47]; x[77, 46] = x[77, 48] = sh; return x   # (3 px with a fork at its top: a "Y", 5 px)
    def pdark(x, y): x[78:82, 47] = dp; return x                                   # (the line in the deep step)
    res = [cleavage('f', plant=f)[1] for f in (p6, pfork, pdark)]
    want = (('want 5 or fewer',), ('forked', 'wider than 1 px'), ('mid step',))   # (a "Y"'s arms widen its top row)
    got = [next((x.split(': ', 1)[1] for x in r if 'idle S0' in x), 'passed') for r in res]
    out.append(('cleavage-line-can-fail', all(any(w in g for w in ws) for ws, g in zip(want, got)), 'a 6 px line, a forked "Y" and a line in the deep step each fail for '
                'their own reason: ' + '; '.join(got)))
    w, bad = night_check('crop', cols={'top_phase0': '#e8b48c'}, frames=(('idle', 0),))
    out.append(('night-can-fail', len(bad) > 0, f'the crop top dyed the skin\'s own colour: {len(bad)} readings under {NIGHT_GAP} (worst against the skin {w.get("skin", 0):.3f})'))
    # (the coordinator's ruling 1) under SKIN_LOW px of skin a piece is measured against the skin's mid step: the hoodie dyed that step's
    # own colour, its frame cut to 40 px of skin, must fail there, against the constant
    mid = '#%02x%02x%02x' % tuple(HI.ramp2(pl2x.SLOT['skin'], 'skin')[3])
    w, bad = night_check('hoodie', cols={'top_phase0': mid, 'top2': mid}, frames=(('idle', 0),), facings=('S',), plant_skin=40)
    out.append(('night-mid-step-can-fail', bool(bad) and w.get('skin_const', 0) == 2, f'the hoodie dyed the skin\'s mid step ({mid}), each frame cut to '
                f'40 px of skin: measured against the constant in {w.get("skin_const", 0)} frames, {len(bad)} under {NIGHT_GAP} (worst {w.get("skin", 0):.3f})'))
    if os.path.exists(pkl('g', 'ridingboots', b)):   # (the riding boots' lock) round 4's taupe cuff, seated facing us, at the knee
        w, bad = night_check('ridingboots', cols={'shoes': DEF['ridingboots']['shoes'], 'shoes2': '#8a7860'}, frames=(('sit', 0),), facings=('S',))
        out.append(('night-cuff-can-fail', any('band' in x for x in bad), f'the riding boots with round 4\'s taupe cuff (#8a7860), sit S, a band: {bad[0] if bad else "passed"}'))
    hc_ = '#%02x%02x%02x' % tuple(pl2x.SLOT['hair'])
    w, bad = night_check('hoodie', cols={'top_phase0': hc_, 'top2': hc_}, frames=(('idle', 0),))
    out.append(('night-lit-edge-can-fail', any('hair contact' in x for x in bad), f'the hoodie and its lining both dyed the hair\'s colour (no lit '
                f'edge left): {sum("hair contact" in x for x in bad)} hair contacts fail (worst lit-edge share {w.get("lit_hair", 0):.0%})'))
    # a garment blob planted on the tool side on
    rec = load('g', 'miniskirt', b)['axe'][('W', 5)]; tm = base_of(b, 'axe', 'W', 5)['tool']
    add = np.zeros((H, W), bool); ys, xs = np.nonzero(tm); add[ys[len(ys) // 2], xs[len(xs) // 2]] = True
    n = int((ndi.binary_dilation(tm, structure=np.ones((3, 3), bool)) & add).sum())
    out.append(('tool-meets-cloth-can-fail', n > 0, f'a garment pixel planted on the axe\'s haft side on measures {n} px'))
    rb = base_of(b, 'axe', 'S', 2); L = layer_of('hoodie', b, 'axe', 'S', 2); full = rb['A'].copy(); full[:FH] = comp(rb['A'][:FH], L)
    good = np.array(pl2x.stack(rb['back'], full, rb['front'], size=(pl2x.TW, H))).astype(int)
    swap = np.array(pl2x.stack(rb['back'], rb['front'], full, size=(pl2x.TW, H))).astype(int)
    n = int((np.abs(good - swap).max(-1) > 3).sum())
    out.append(('tool-depth-can-fail', n > 0, f'the axe\'s front part drawn under the player instead of over it, wind-up S: {n} px apart'))
    w, _ = check_base_match(plant=('f', 'walk', 'S', 2)); out.append(('base-match-can-fail', w > 0, f'a planted 1 px shift of the base\'s walk S2 measures {w} px'))
    a = comp(base_of(b, 'idle', 'S', 0)['A'][:FH], layer_of('hoodie', b, 'idle', 'S', 0)); m = layer_of('hoodie', b, 'idle', 'S', 0)[..., 3] > 0
    ys, xs = np.nonzero(m & in_set(a, keys_of('top_phase0'))); y, x = ys[len(ys) // 2], xs[len(xs) // 2]; a2 = a.copy(); a2[y, x, :3] = (255, 255, 255)
    n = int(lone(a2, m).sum() - lone(a, m).sum()); out.append(('speckle-can-fail', n >= 1, f'a lone pixel planted in the hoodie measures {n}'))
    for hid in SAMPLE_HATS:
        hc = hat_checks(hid, b, plant=('walk', 'S', 2)); out.append(('hat-drift-can-fail', hc['drift'][0] > 0, f'a planted 1 px shift of the {hid} hat on walk S2 measures {hc["drift"][0]} px'))
        rec = load('h', hid, b)[('axe', 'W', 3)]; hm = (rec['L'][..., 3] > 0) & ~is_cut(rec['L']); hm2 = shift(hm, -7, 0)
        tm = base_of(b, 'axe', 'W', 3)['tool'][:FH]
        n = int((ndi.binary_dilation(tm, structure=np.ones((3, 3), bool), iterations=2) & hm2).sum())
        out.append(('hat-clears-can-fail', n > 0, f'the {hid} hat pushed 7 px forward on the axe\'s lead W3 meets the tool over {n} px'))
        n_, got_ = shoe_plant('shoes', b, plant=('walk', 'E', 3)) if 'shoes' in GARMENTS and os.path.exists(pkl('g', 'shoes', b)) else (0, [])
        out.append(('shoe-plant-can-fail', bool(got_), f'the shoes lifted 2 px on the walk E3 read: {got_[0] if got_ else "passed"}'))
        ov = overhead(hid, b, plant=('axe', 2)); got = [k for c, i, k, h in ov if (c, i) == ('axe', 2)]
        out.append(('hat-rule-can-fail', bool(got), f'the {hid} hat drawn whole (no yield) at the axe\'s wind-up facing N reads: {got[0] if got else "passed"}'))
    ok, info = meet_lib().meet_selftest(); out.append(('tool-meets-can-fail', ok, f'hair2v\'s drawn cases read {info} (want kiss, cross, behind, kiss)'))
    if os.path.exists(pkl('g', 'satchel', b)):   # (batch 6) the satchel's bag drawn on the wrong side (its readings mirrored) must fail
        r_ = load('g', 'satchel', b); bad_ = [f'{fac}{i}' for (fac, i), rec in r_['idle'].items() if 'bag' in rec['feat'] and not rule_ok(RULES['bag'][fac], rec['feat']['bag'][0], -rec['feat']['bag'][1])]
        out.append(('turned-satchel-can-fail', len(bad_) > 0, f'the satchel with its bag mirrored to the wearer\'s left reads {len(bad_)} idle faults ({", ".join(bad_[:4])})'))
    if os.path.exists(pkl('g', 'cardigan', b)):   # (batch 4) an outer's drift measures: the cardigan's vertical knit shifted 1 px (round 2: the
        # shawl's interior is horizontal knit rows, which a 1 px sideways shift leaves the same inside; its own "no comparison is a FAIL" guards it)
        w, _, n_ = drift('cardigan', 'm', plant=('walk', 'S', 2))
        out.append(('cloth-drift-outer-can-fail', w > 0 and n_ > 0, f'the cardigan on him shifted 1 px on the walk S2 measures {w} px over {n_} comparisons'))
    if os.path.exists(pkl('base', 'm', 'axe')):   # (batch 4 round 1's fixes) the arm check reads the frame as it ships: the pinafore's raw render at
        # the axe S0 (the despeckle melted the arm's outline corners beside the blouse's sleeve) fails it, the frame after arm_outline_fix passes
        # (round 1 used the robe's run S2, which its wide sleeves at the lock no longer fail raw)
        rec, F_, B_, im_ = cut_frame('pinafore', 'm', 'S', 'axe', 0, base_of('m', 'axe', 'S', 0), full=True)
        raw = [v for v in S.arm_check(F_, im_) if v[1] != 'PASS']
        out.append(('arm-outline-can-fail', bool(raw) and not rec['arm'], f'the pinafore on him, axe S0: the raw render reads {raw[0][2] if raw else "passed"}; '
                    f'the shipped frame {rec["arm"][0][2] if rec["arm"] else "passes"}'))
    if 'shirt' in GARMENTS and os.path.exists(pkl('g', 'shirt', b)):   # (ruling 2) the shirt in white, painted flat (no seam, no outline, no fold)
        flat_c = tuple(HI.ramp2(X2.hx(PALE_DYES[0]), 'cloth')[3])
        def flat(a, kd): a = a.copy(); a[kd == 3, :3] = flat_c; return a
        res = pale_check('shirt', dyes=PALE_DYES[:1], frames=(('idle', 0),), plant=flat)[0][3]
        out.append(('night-pale-can-fail', any('unparted' in x for x in res) and any('no fold' in x for x in res),
                    f'the shirt dyed {PALE_DYES[0]} and painted flat: {len(res)} of 8 frames fail ({res[0] if res else "passed"})'))
    return out

# ---------------------------------------------------------------- the report and the judge sheets
NFR = sum(pl2x.CLIPS[c]['n'] for c in pl2x.DRAWN) * 4   # frames per body (every clip, all four facings)
def report(gids=SAMPLE, hats=SAMPLE_HATS):
    P = lambda ok: 'PASS' if ok else 'FAIL'; L = []; head = lambda t: L.append('\n' + t)
    J = lambda bad, k=4: (' (' + '; '.join(bad[:k]) + (f'; and {len(bad) - k} more' if len(bad) > k else '') + ')') if bad else ''
    w, bad = check_base_match()
    L.append(f'{P(w == 0)} base-match: the base each layer is cut against, re-rendered, against the installed spr/hd/pl2_base sheets: '
             f'{len(bad)} of {2 * NFR} frames apart, at most {w} px' + J(bad))
    for gid in gids:
        G = GARMENTS[gid]; head(f'{G["label"]} ({gid}, {G["slot"]})')
        for b in BODIES:
            w, fr, left, kept = check_fit(gid, b)
            L.append(f'{P(w == 0)} cloth-fit {gid} {b}: base + layer against the frame drawn with it on, {NFR} frames: at most {w} px apart'
                     f' (left to the base: {left} px of its own greys only re-shaded, under any top or bottom; {kept} px of its bold outline beside the garment\'s, which a layer cannot take away)' + J(fr))
            if True:   # (round 1's stand-in shoes skipped these; the shoe kinds are judged now)
                w, bad, n = drift(gid, b)
                L.append(f'{P(w == 0 and n > 0)} cloth-drift {gid} {b}: {w} px over {n} comparisons (' + ("each planted shoe's sole and toe on idle, sit and every tool clip against the clip's first frame in that facing" if gid in SHOE_KINDS else "each frame\'s rigid part against its clip\'s first with the same body shape, moved by its whole-pixel offset") + '; no comparison is a FAIL)' + J(bad))
                w, bad = speckle(gid, b)
                L.append(f'{P(w == 0)} speckle {gid} {b}: {w} lone fill pixels in a frame at most (no pixel of the garment or the bared skin without a same-colour neighbour)' + J(bad))
            if gid in SHOE_KINDS:
                n, bad = shoe_plant(gid, b)
                L.append(f'{P(not bad)} shoe-plant {gid} {b}: {n} frames (idle, walk, run, sit, every facing): the shoe\'s lowest row is the bare '
                         f'foot\'s or one under it (the sole), never above it (a float) nor lower (a sink), and so every planted foot keeps its ground point' + J(bad))
                if SHOE_KINDS[gid].get('boot'):
                    bad, n = boot_gap(gid, b); tab_ = json.load(open(os.path.join(pl2x.HD, 'pl2.json')))
                    held = [x for x in bad if tab_['clips'][x.split()[1]]['ms'][int(x.split()[2][1:].rstrip(':'))] >= HELD_MS]
                    fast = [x for x in bad if x not in held]
                    L.append(f'{P(not held)} boot-gap {gid} {b}: {n} frames (every clip and facing, under the short shorts, the shorts and the mini skirt): on the held '
                             f'frames ({HELD_MS} ms or longer: idle, sit, the holds and hits) no 1-row sliver of skin between a hem and the boot\'s top (more than 2 px in a '
                             f'frame; round 1: the line along the hem at sit N)' + J(held))
                    L.append(f'NOTE boot-gap-fast {gid} {b}: {len(fast)} of the fast frames (under {HELD_MS} ms: the walk\'s and run\'s passing and flight frames, the reach) keep '
                             f'a 1-row line where a knee comes toward or away from the camera and the hem projects onto the boot\'s top' + J(fast, 6))
            if gid in OVER_BOOTS:   # (batch 3 round 2) a skirt drawn over tall boots
                tab_ = json.load(open(os.path.join(pl2x.HD, 'pl2.json')))
                hold = lambda x: tab_['clips'][x.split()[1]]['ms'][int(x.split()[2][1:].rstrip(':'))] >= HELD_MS
                bad, n = boot_under(gid, b); held = [x for x in bad if hold(x)]
                L.append(f'{P(n > 0 and not held)} boot-under {gid} {b}: {n} frames (every clip and facing, each tall boot drawn under it): on the held frames '
                         f'no skin of its layer on a boot\'s own pixels (a skirt is drawn over the boots; its cloth covers what the base\'s shorts drew)' + J(held)
                         + (f'; NOTE fast frames: {len(bad) - len(held)}' + J([x for x in bad if not hold(x)], 3) if len(bad) > len(held) else ''))
                for k in TALL_BOOTS:
                    bad, n = boot_gap(k, b, bottoms=(gid,)); held = [x for x in bad if hold(x)]
                    L.append(f'{P(n > 0 and not held)} boot-gap {gid} over {k} {b}: {n} frames: on the held frames no 1-row sliver of leg between the hem and the '
                             f'boot\'s top (more than 2 px in a frame)' + J(held) + (f'; NOTE fast frames: {len(bad) - len(held)}' + J([x for x in bad if not hold(x)], 3) if len(bad) > len(held) else ''))
            if gid in FEATS:
                bad, n = turned(gid, b)
                L.append(f'{P(not bad)} turned {gid} {b}: {n} readings on every idle, walk and run frame (' + ', '.join(f'{f}: ' + ' '.join(f'{k} {v}' for k, v in RULES[f].items()) for f in FEATS[gid]) + ')' + J(bad))
            bad = arm_new(gid, b)
            L.append(f'{P(not bad)} no-clip (arms) {gid} {b}: style2x\'s arm check on every frame with it on, no verdict the base passes failing' + J(bad))
            tp, dp, side, fb = tool_checks(gid, b)
            L.append(f'{P(not dp)} tool-depth {gid} {b}: the shared tool sheets\' back part, base + layer, their front part (pl2.js\'s order) against the whole frame drawn '
                     f'with it on (the rig\'s depth sort), every tool frame of every tool: {len(dp)} apart (an outline against an outline left out)' + J(dp))
            L.append(f'NOTE tool-parts {gid} {b}: {len(tp)} tool frames where the tool\'s own parts, cut with the garment on, differ from the shared sheets\' (the smear or an '
                     f'outline pixel where the garment widens the figure; the stack above is what shows)' + J(tp, 3))
            L.append(f'{P(not side and not fb)} tool-meets-cloth {gid} {b}: where it stands past the body: side on 1 px clear of the axe, pick, hoe and rod (held in the '
                     f'body\'s middle plane); front and back, where it stands {OFF_BODY}+ px off the body, a crossing, behind a broad edge or hidden, no kiss, no 1 px gap' + J(side + fb))
    outs = [g for g in gids if g in GARMENTS and GARMENTS[g]['slot'] == 'outer']
    if outs:
        head('the outers carry only their own keys (batch 4): no skin, no undershirt, no other piece\'s colour, so drawn over any top and bottom they '
             'can only cover them, never bare anything (modesty follows from the tops\' and bottoms\' own checks)')
        for g in outs:
            ok_ = keys_of(*GARMENTS[g]['keys']); badf = []
            for b in BODIES:
                for c, fac, i in frames_all():
                    L_ = layer_of(g, b, c, fac, i); m_ = (L_[..., 3] > 0) & ~in_set(L_, ok_)
                    if m_.any(): badf.append(f'{b} {c} {fac}{i}: {int(m_.sum())} px')
            L.append(f'{P(not badf)} outer-keys {g}: {2 * NFR} frames, every pixel in its own keys ({", ".join(GARMENTS[g]["keys"])})' + J(badf))
    head('no underwear')
    for b in BODIES:
        bad, n = no_underwear(b)
        L.append(f'{P(not bad)} no-underwear {b}: {n} frames (each bottom on the base; every top over every bottom), no pixel of the base\'s shorts (or its undershirt under a top) in any frame, sit and every swing included' + J(bad))
    head('the cleavage option (STANDARD 2b)')
    for b in BODIES:
        seen, bad = cleavage(b)
        L.append(f'{P(not bad and (seen > 0 or b == "m"))} cleavage-line {b}: ' + (f'in {seen} frames one line, 1 px wide, 3-5 px, the skin\'s mid step (v2 step 2, today\'s mid key\'s), no fork, facing S only' if b == 'f' else 'the male body: the option changes nothing') + J(bad))
    head('night (moonlight only, sheets2x.night): each piece in its first-pick colour, the default skin and hair, idle, walk, axe wind-up, sit, S W N E. '
         'Every piece 0.08+ from the skin over the figure (medians, outlines left out; round 1: the crop top read as skin). Against the hair, where a piece touches it, the '
         'contact passes 0.08 apart, or (round 2, the coordinator\'s ruling) with a lit edge along it: a rim, a lining or a lit top plane, 1 px or more, '
         f'0.08+ from both the hair and the piece, along {int(LIT_SHARE * 100)}% or more of the contact')
    for gid in [g for g in gids if slot_of(g) == 'socks']:
        w, bad, edge = sock_night(gid); wc, badc, _ = sock_night(gid, cols={'ankle': '#e8e0d0'})
        L.append(f'{P(not bad)} night {gid} ({DEF.get(gid)}): the sock\'s fill against the skin within 3 px of it {w:.3f} (want {NIGHT_GAP} or more; idle, walk 2, sit, '
                 f'S W N E, both bodies; its own layer\'s pixels as they show, its lit top edge and outline left out)' + J(bad))
        if edge: L.append(f'NOTE night-lit-edge {gid}: its lit top edge (the highlight, held) over its fill at least {edge[0]:.3f} by moonlight ({edge[1]})')
        L.append(f'NOTE night-cream {gid}: in the slot\'s cream (#e8e0d0) {wc:.3f}' + (f', {len(badc)} readings under {NIGHT_GAP} (the outline at the sock\'s top parts it)' if badc else ''))
    for gid in [g for g in list(gids) if slot_of(g) != 'socks'] + list(hats):
        w, bad = night_check(gid)
        if gid in NECKBACK and is_trim(gid) and bad:   # (batch 6) a piece with no part 3 px thick (a chain and a 2 px gem) is a trim: the band rule's trims
            L.append(f'NOTE night {gid} ({DEF.get(gid)}): a trim (no part of it 3 px thick in any idle facing: a 1 px chain and a 2 px gem), so the area gap is a NOTE, as '
                     f'the band rule\'s trims: against the skin over the figure {w.get("skin", 0):.3f}' + J(bad)); continue
        L.append(f'{P(not bad)} night {gid} ({DEF.get(gid)}): against the skin over the figure {w.get("skin", 0):.3f} (want {NIGHT_GAP} or more)'
                 + (f'; frames measured against the skin\'s mid step (under {SKIN_LOW} px of skin): {w.get("skin_const", 0)}' if w.get('skin_const') else '')
                 + (f'; a band of its second colour (3+ px thick, along the skin {BAND_BORDER}+ px) at the skin {w["band2_skin"]:.3f}' if 'band2_skin' in w else '') + J(bad))
        if w.get('touch2_notes'):
            L.append(f'NOTE night-second-colour {gid}: where a trim of its second colour (thinner than a band) touches the skin, under {NIGHT_GAP} in '
                     f'{len(w["touch2_notes"])} readings (a trim, not enforced: the coordinator\'s ruling)' + J(w['touch2_notes'], 3))
        if 'touch_hair' in w:
            L.append(f'NOTE night-hair {gid}: at the hair contact {w["touch_hair"]:.3f} apart; its lit edge (0.08+ from both the hair and the piece) runs along at '
                     f'least {w.get("lit_hair", 1.0):.0%} of the contact in every frame where the contact is under 0.08 (want {LIT_SHARE:.0%}; the others pass by value)')
        if gid in STRAP_PIECES:   # (batch 6 lock) the straps against the top they lie on
            r_ = []
            for b_ in BODIES: r_ += [(b_,) + x for x in strap_night(gid, b_)]
            bs_ = [f'{b_} {f_} {g_:.3f} lit {s_:.0%}' for b_, f_, g_, s_ in r_ if g_ < NIGHT_GAP and s_ < LIT_SHARE]
            L.append(f'{P(r_ and not bs_)} night-strap {gid}: its straps against the top under them ({LOOKS[gid]["f"][0]}), {len(r_)} frames (idle, walk 2, axe 2, sit; S W E; '
                     f'both bodies): {NIGHT_GAP} apart, or a lit edge (0.08+ from both) along {LIT_SHARE:.0%}+ of the contact; worst gap {min([x[2] for x in r_], default=0):.3f}, '
                     f'lowest lit share where under {NIGHT_GAP} {min([x[3] for x in r_ if x[2] < NIGHT_GAP], default=1):.0%}' + J(bs_))
    tops_ = [g for g in gids if g in GARMENTS and GARMENTS[g]['slot'] in ('top', 'outer')]
    if tops_:
        head(f'pale and white dyes at night on the palest skin ({PALE_SKIN}): each top dyed {", ".join(PALE_DYES)}, both bodies (the coordinator\'s '
             f'ruling 2: a white top by moonlight has the skin\'s own value, so no area gap; "never reads as unclothed" means): for each dye under '
             f'{NIGHT_GAP} by area, wherever the top meets skin a 1 px seam or edge line {NIGHT_GAP}+ from BOTH the cloth and the skin, and at least one '
             f'fold shadow (a line of {FOLD_MIN}+ px, 1-2 px wide) on the torso; idle, walk 2 and sit, S W N E')
        for g in tops_:
            res = pale_check(g, slot=DYE_SLOT[GARMENTS[g]['slot']]); bad = [f'{d}: {x}' for d, w, wh, bb in res for x in bb]
            outer_ = GARMENTS[g]['slot'] == 'outer'   # (batch 4: an outer is worn over a top, so it cannot read as unclothed; reported, not ruled)
            L.append(f'{"NOTE" if outer_ else P(not bad)} night-pale {g}' + (' (an outer, over a top: reported)' if outer_ else '') + ': area gaps ' + '; '.join(f'{d} {w:.3f}' for d, w, wh, bb in res) + ' (the edge and fold rule for those under '
                     f'{NIGHT_GAP}): ' + (f'{len(bad)} frames fail' if bad else 'every frame parted at the skin, a fold on the torso') + J(bad))
    for hid in hats:
        head(f'{HATS[hid]["label"]} ({hid})')
        for b in BODIES:
            hc = hat_checks(hid, b)
            L.append(f'{P(hc["drift"][0] == 0)} hat-drift {hid} {b}: {hc["drift"][0]} px (every frame against the first with its clip, facing and pitch)' + J(hc['drift'][1]))
            L.append(f'{P(not hc["fit"][1])} hat-fit {hid} {b}: at most {hc["fit"][0]} px against the hat drawn on each frame\'s own head (want 4 or less)' + J(hc['fit'][1]))
            L.append(f'{P(not hc["edge"])} hat-in-frame {hid} {b}' + J(hc['edge']))
            L.append(f'{P(not hc["meet"])} tool-meets-hat {hid} {b}: {sum(pl2x.CLIPS[c]["n"] for c in TOOLC) * 4} tool frames (axe, pick, hoe, can, rod, strike), side on the tool and the hands 2 px clear of it; '
                     f'front and back a crossing, behind a broad edge or hidden, never a kiss or a 1 px gap' + J(hc['meet']))
            L.append(f'{P(not hc["overhead"])} hat-rule {hid} {b}: facing N, every tool frame (held or not), an overhead tool clears the hat by 2 px, '
                     f'crosses it (what is behind showing on two opposite sides of what is in front) or is hidden; never partly in the crown, '
                     f'never touching (the crown yields to a tool above the skull: the tool in front of it)' + J([f'{c} N{i}: {k}' + (' (held)' if h else '') for c, i, k, h in hc['overhead']]))
            L.append(f'{P(not hc["turned"])} turned {hid} {b}: side on its short front brim toward the facing, front and back even' + J(hc['turned']))
            bad = []
            for c, fac, i in frames_all():
                Lh = layer_of(hid, b, c, fac, i); m = (Lh[..., 3] > 0) & ~is_cut(Lh)
                if not m.any(): bad.append(f'{c} {fac}{i}')
            L.append(f'{P(not bad)} hat-shown {hid} {b}: drawn in all {NFR} frames (no hide list needed)' + J(bad))
    head('can-fail self-tests')
    for name, ok, info in selftests(): L.append(f'{P(ok)} {name}: {info}')
    return [x for x in L]

INK, BG, DARK = (236, 230, 210, 255), (78, 74, 52, 255), (24, 22, 20, 255)
def label(im, t, xy, col=INK): ImageDraw.Draw(im).text(xy, t, fill=col)
def cell(pieces, b, c, fac, i, cols=True, hair=True, cw=112, ch=150, mode=None):
    a = look_frame(pieces, b, c, fac, i, cols, hair)
    im = Image.new('RGBA', (cw, ch), BG)
    if a.shape[1] == W:
        f = Image.fromarray(a)
        if c == 'sit': f = pl2x.seated(S.build(b, fac, (c, i), 'base_' + b, None), f)
        im.alpha_composite(f, ((cw - W) // 2, 6))
    else:
        f = Image.fromarray(a).crop((pl2x.TOX - (cw - W) // 2, 0, pl2x.TOX - (cw - W) // 2 + cw, ch)); im.alpha_composite(f)
    if mode == 'night': im = Image.fromarray(night(np.array(im)))
    elif mode == 'lamp': im = Image.fromarray(lamp(np.array(im)))
    return im

PICKS = [('idle', 0, 'idle'), ('walk', 2, 'walk'), ('run', 1, 'run'), ('axe', 2, 'axe wind-up'), ('axe', 5, 'axe hit'), ('sit', 0, 'sit'),
         ('idle', 0, 'night (moon)'), ('idle', 0, 'night, a lantern')]
DYES = {'top': ['#3e6a9a', '#7a4a8a', '#c89a3a', '#e8e0d0', '#2a2a30'], 'bottom': ['#4a3e2e', '#7a3a2e', '#8a8a90', '#5a6a3e', '#1e1e24'],
        'neck': ['#e86a8a', '#3a5a8a', '#4f7a3e', '#e8e8f0', '#2a2a30'], 'hat': ['#b83a2a', '#2a4a7a', '#3a6a3a', '#e0d8c8', '#2a2a2e'],
        'shoes': ['#7a4a2a', '#8a2a2a', '#2a3a5a', '#d8d0c0', '#1a1a1e'], 'outer': ['#6a7a3a', '#8a2e26', '#2a2e3a', '#c8b89a', '#3a2a1e']}
DYE_SLOT = {'top': 'top_phase0', 'bottom': 'pants', 'neck': 'acc', 'hat': 'hatColor', 'shoes': 'shoes', 'outer': 'extra'}
def label_of(g): return (GARMENTS.get(g) or HATS[g])['label']

def piece_sheet(piece):
    cw, ch = 112, 150; blocks = []
    for b in BODIES:
        pieces = [piece] + LOOKS[piece][b]
        blk = Image.new('RGBA', (len(PICKS) * cw + 30, 4 * ch + 30), DARK)
        label(blk, f'{label_of(piece)}, {"female" if b == "f" else "male"} body; worn with ' + ', '.join(label_of(g).lower() for g in LOOKS[piece][b]) +
              f', {HAIR[b]} hair' + ('' if piece in SHOE_KINDS else ', the plain shoes'), (4, 1))   # (round 1 said "stand-in shoes" on the shoes' own sheets)
        for j, (c, i, nm) in enumerate(PICKS):
            label(blk, nm, (30 + j * cw + 4, 15))
            for k, fac in enumerate(FACINGS):
                mode = 'night' if 'moon' in nm else 'lamp' if 'lantern' in nm else None
                blk.alpha_composite(cell(shod(pieces), b, c, fac, i, mode=mode), (30 + j * cw, 30 + k * ch))
                if j == 0: label(blk, fac, (10, 30 + k * ch + 66))
        blocks.append(blk)
    # five dyes on the idle, S W N E
    sl = GARMENTS.get(piece, HATS.get(piece))['slot']; dyes = DYES[sl]
    # (shoes round 2: the feet were too small to judge in the dye strip; for footwear it shows the legs and feet at 3x)
    crop, zk = ((28, 98, 68, 124), 3) if sl == 'shoes' else ((18, 22, 78, 112), 1)
    cw_, ch_ = (crop[2] - crop[0]) * zk, (crop[3] - crop[1]) * zk
    dy = Image.new('RGBA', (len(dyes) * (4 * cw_ + 6) + 40, 2 * (ch_ + 2) + 30), DARK)
    label(dy, 'five dyes (key set b, as the game maps them), idle S W N E' + (', the legs and feet at 3x' if zk > 1 else ''), (4, 2))
    for bi, b in enumerate(BODIES):
        for d, hx_ in enumerate(dyes):
            cols = dict(DEF.get(piece, {})); cols[DYE_SLOT[sl]] = hx_
            for k, fac in enumerate(FACINGS):
                a = comp(*[(recolour(l, n, cols) if n == piece else recolour(l, n) if n in DEF else l)
                           for n, l in look_layers(shod([piece] + LOOKS[piece][b]), b, 'idle', fac, 0, cols=False)])
                f = Image.fromarray(a).crop(crop); c_ = Image.new('RGBA', f.size, BG); c_.alpha_composite(f)
                if zk > 1: c_ = c_.resize((cw_, ch_), Image.NEAREST)
                dy.alpha_composite(c_, (20 + (d * 4 + k) * cw_ + d * 6, 16 + bi * (ch_ + 2)))   # (a gap between the dyes)
    out = Image.new('RGBA', (max(x.width for x in blocks + [dy]), sum(x.height + 8 for x in blocks) + dy.height + 4), DARK); y = 0
    for x in blocks + [dy]: out.alpha_composite(x, (0, y)); y += x.height + 8
    return out

def closeup(piece, k=3):
    """the piece at 3x: idle S W N E and the axe's wind-up S W N, both bodies"""
    picks = [('idle', 0, f) for f in FACINGS] + [('axe', 2, f) for f in 'SWN']; cw, ch = 70, 112; rows = []
    for b in BODIES:
        row = Image.new('RGBA', (len(picks) * cw, ch), BG)
        for j, (c, i, fac) in enumerate(picks):
            a = look_frame(shod([piece] + LOOKS[piece][b]), b, c, fac, i)
            if a.shape[1] == W: f = Image.fromarray(a).crop((13, 14, 13 + cw, 14 + ch))
            else: f = Image.fromarray(a).crop((pl2x.TOX + 13, 14 - 8, pl2x.TOX + 13 + cw, 14 - 8 + ch))
            c_ = Image.new('RGBA', (cw, ch), BG); c_.alpha_composite(f); row.alpha_composite(c_, (j * cw, 0))
        rows.append(row)
    im = Image.new('RGBA', (rows[0].width, len(rows) * ch + 2), DARK)
    for r_, row in enumerate(rows): im.alpha_composite(row, (0, r_ * ch + r_ * 2))
    im = im.resize((im.width * k, im.height * k), Image.NEAREST)
    t = Image.new('RGBA', (im.width, im.height + 16), DARK); t.alpha_composite(im, (0, 16))
    label(t, f'{label_of(piece)} at 3x: idle S W N E, the axe\'s wind-up S W N; female above, male below', (4, 2)); return t

def strip_1x(pieces=None):
    pieces = pieces or [g for g in SAMPLE if g != 'shoes'] + SAMPLE_HATS; rows = []
    for b in BODIES:
        row = Image.new('RGBA', (len(pieces) * 4 * 64, 104), BG)
        for j, g in enumerate(pieces):
            for k, fac in enumerate(FACINGS):
                a = look_frame(shod([g] + LOOKS[g][b]), b, 'idle', fac, 0)
                row.alpha_composite(Image.fromarray(a).crop((16, 22, 80, 126)), ((j * 4 + k) * 64, 0))
        rows.append(row)
    im = Image.new('RGBA', (rows[0].width, 2 * 104 + 30), DARK)
    label(im, 'at 1x (the art\'s own pixels, as the game draws it): ' + ' | '.join(label_of(g) for g in pieces) + '; idle S W N E each; female, then male', (4, 2))
    for r_, row in enumerate(rows): im.alpha_composite(row, (0, 16 + r_ * 106))
    return im

TODAY = {'shoes': 'pl_shoes_shoes', 'wellies': 'pl_shoes_wellies', 'sneakers': 'pl_shoes_sneakers', 'ridingboots': 'pl_shoes_ridingboots', 'hoodie': 'pl_top_hoodie', 'miniskirt': 'pl_bottom_skirt', 'shortshorts': 'pl_bottom_shorts', 'shorts': 'pl_bottom_shorts', 'cowboy': 'pl_hat_cowboy', 'scarf': 'pl_acc_scarf'}
ROW1 = {'idle': {'N': 8, 'W': 9, 'S': 10, 'E': 11}, 'walk': {'N': 0, 'W': 1, 'S': 2, 'E': 3}}
def today_frame(name, b, c, fac, i):
    D = os.path.join(pl2x.D2, 'spr', 'lpc', 'pl'); out = Image.new('RGBA', (48, 64), (0, 0, 0, 0))
    for n in ('pl_base', name):
        p_ = os.path.join(D, f'{n}_{b}.png') if os.path.exists(os.path.join(D, f'{n}_{b}.png')) else os.path.join(D, n + '.png')
        im = Image.open(p_).convert('RGBA'); r = ROW1[c][fac]
        out.alpha_composite(im.crop((i * 48, r * 64, i * 48 + 48, r * 64 + 64)))
    return out.resize((96, 128), Image.NEAREST)

def today_new():
    cw = 72; blocks = []
    for g, n in TODAY.items():
        blk = Image.new('RGBA', (2 * 5 * cw + 40, 2 * 104 + 18), DARK)
        label(blk, f'{label_of(g)}: TODAY (the 1x layer, doubled) | NEW (the 2x layer, as drawn in the slot\'s default colour); on the bare base; idle S W N E, walk W', (4, 2))
        for bi, b in enumerate(BODIES):
            for j, (c, fac, i) in enumerate([('idle', f, 0) for f in FACINGS] + [('walk', 'W', 2)]):
                old = today_frame(n, b, c, fac, i)
                ls = [base_of(b, c, fac, i)['A'][:FH], layer_of(g, b, c, fac, i).copy()]
                if g in HATS: ls[1][is_cut(ls[1])] = 0
                new = Image.fromarray(comp(*ls))
                for q, im in enumerate((old, new)):
                    c_ = Image.new('RGBA', (cw, 104), BG); c_.alpha_composite(im.crop((12, 22, 12 + cw, 126)))
                    blk.alpha_composite(c_, (20 + q * (5 * cw + 10) + j * cw, 16 + bi * 104))
        blocks.append(blk)
    out = Image.new('RGBA', (max(x.width for x in blocks), sum(x.height + 6 for x in blocks)), DARK); y = 0
    for x in blocks: out.alpha_composite(x, (0, y)); y += x.height + 6
    return out

GROUND_INK, PLANT_INK = (40, 32, 20, 255), (236, 196, 72, 255)
def ground(fr, b, c, fac, i):
    """the ground under a frame, as style2x's in-place walk draws it (shoes round 2: the critic could not judge slide by eye): the
    line under the soles, with ticks every 8 px that scroll by the planted foot's travel (the walk's WALK_STEP, the run's RUN_STEP
    a frame side on; a fifth of it front and back, where the step is depth), and a yellow mark under each planted foot's ground
    point. A foot that holds keeps its place against the ticks"""
    d = ImageDraw.Draw(fr); side = fac in 'WE'
    step = {'walk': S.WALK_STEP, 'run': S.RUN_STEP}.get(c, 0.0) * (1.0 if side else S.FRONT_K)
    off = {'W': 1, 'E': -1, 'S': -1, 'N': 1}[fac] * step * i
    if side:
        d.line((0, 121, W, 121), fill=GROUND_INK)
        for x0 in range(-16, W + 16, 8):
            xx = int(round(x0 + off % 8)); d.line((xx, 122, xx + 1, 122), fill=GROUND_INK)
    else:
        for x0 in range(4, W, 12):
            for y0 in range(100, 128, 7):
                yy = 100 + int(round(y0 - 100 + off + (x0 % 5))) % 28; d.line((x0, yy, x0 + 1, yy), fill=GROUND_INK)
    F = S.build(b, fac, (c, i), 'base_' + b, None); J = F.rig['J']
    for w, pose in F.rig['contact'].items():
        if not pose: continue
        if side: x = F.X((J['heel_' + w][0] + J['toe_' + w][0]) / 2.0); y = 123
        else: x, y = J['gnd_' + w][0], min(126, int(J['gnd_' + w][1]) + 6)
        d.line((int(round(x)) - 1, y, int(round(x)) + 1, y), fill=PLANT_INK)
    return fr

def motion_strip(rows, frames, box, k=3, title='', grounds=False, layers_of=None):
    """a strip of looks through frames (the shoes' foot plant, the scarf's tails): rows [(label, pieces, body)], frames
    [(clip, facing, i)], each frame cropped to box (x0, y0, x1, y1 in the 96 x 128 frame), at k x; grounds: the ground drawn under
    each (ground()); layers_of: a frame maker in place of look_frame (old against new)"""
    cw, ch = box[2] - box[0], box[3] - box[1]
    im = Image.new('RGBA', (110 + len(frames) * (cw * k + 4), 22 + len(rows) * (ch * k + 4)), BG); d = ImageDraw.Draw(im)
    d.text((4, 4), title, fill=(240, 236, 228, 255))
    for r, (lab, pieces, b) in enumerate(rows):
        for q, t in enumerate(lab.split('\n')): d.text((4, 22 + r * (ch * k + 4) + ch * k // 2 - 6 + 12 * q), t, fill=(240, 236, 228, 255))
        for j, (c, fac, i) in enumerate(frames):
            a = (layers_of or (lambda pieces, b, c, fac, i: look_frame(pieces, b, c, fac, i, stage=False)))(pieces, b, c, fac, i)
            if a.shape[1] != W: a = a[:FH, pl2x.TOX:pl2x.TOX + W]
            fr = Image.new('RGBA', (W, FH), BG)
            if grounds: ground(fr, b, c, fac, i)
            fr.alpha_composite(Image.fromarray(np.ascontiguousarray(a[:FH])))
            im.paste(fr.crop(box).resize((cw * k, ch * k), Image.NEAREST), (110 + j * (cw * k + 4), 22 + r * (ch * k + 4)))
    return im

def boot_gap(kind, b, bottoms=('shortshorts', 'shorts', 'miniskirt')):
    """(shoes round 2; the critic, r1: in the male sit facing N a warm 1 px line ran along the hem in the welly and riding-boot rows:
    the back of the knee between the short shorts and the boot, a sliver that reads as a seam) no 1-row run of skin between a
    bottom's hem and a boot's top: [(frame, px)] where a skin pixel has the bottom's cloth right above it and the boot right under
    it, more than 2 px in a frame; every frame, each bottom"""
    skin = keys_of(*SKIN_SLOTS); bad = []; n = 0
    for g in bottoms:
        if not os.path.exists(pkl('g', g, b)): continue
        for c, fac, i in frames_all():
            A = base_of(b, c, fac, i)['A'][:FH]; Lb = layer_of(kind, b, c, fac, i); Lg = layer_of(g, b, c, fac, i)
            over = kind in TALL_BOOTS and g not in OVER_BOOTS   # (a tall boot is drawn over the bottom, but under a skirt)
            a = comp(A, Lg, Lb) if over else comp(A, Lb, Lg); n += 1
            boot = (Lb[..., 3] > 0) & ~in_set(Lb, skin) & (True if over else ~(Lg[..., 3] > 0))
            cloth = (Lg[..., 3] > 0) & ~in_set(Lg, skin) & (~(Lb[..., 3] > 0) if over else True)
            sl = in_set(a, skin) & shift(cloth, 0, 1) & shift(boot, 0, -1)
            if int(sl.sum()) > 2: bad.append(f'{g} {c} {fac}{i}: {int(sl.sum())} px')
    return bad, n

def boot_under(g, b):
    """(batch 3 round 2) a skirt drawn over a tall boot (OVER_BOOTS) carries no skin onto the boot: [(frame, px)] where the skirt's layer
    has a skin pixel on the boot's own pixels, every frame, each tall boot; and its count of frames"""
    skin = keys_of(*SKIN_SLOTS); bad = []; n = 0
    for kind in TALL_BOOTS:
        if not os.path.exists(pkl('g', kind, b)): continue
        for c, fac, i in frames_all():
            Lb = layer_of(kind, b, c, fac, i); Lg = layer_of(g, b, c, fac, i); n += 1
            k = int(((Lg[..., 3] > 0) & in_set(Lg, skin) & (Lb[..., 3] > 0) & ~in_set(Lb, skin)).sum())
            if k: bad.append(f'{kind} {c} {fac}{i}: {k} px')
    return bad, n

def with_cache(cdir, gids, fn):
    """fn() with these pieces' layers read from another cache folder (round 1's, for old against new)"""
    import pickle
    keep = {}
    for g in gids:
        for b in BODIES:
            k = ('g', g, b); keep[k] = _LD.get(k); _LD[k] = pickle.load(open(os.path.join(RUN, cdir, f'g_{g}_{b}.pkl'), 'rb'))
    try: return fn()
    finally:
        for k, v in keep.items():
            if v is None: _LD.pop(k, None)
            else: _LD[k] = v

FEET = (24, 92, 72, 126)   # the legs and feet in a 96 x 128 frame
def old_new_shoes(kinds, cdir='cache_shoes_r1', old_label='ROUND 1', frames=(('idle', 'S', 0), ('idle', 'W', 0), ('idle', 'N', 0), ('idle', 'E', 0), ('walk', 'E', 2),
                                                      ('walk', 'E', 6), ('run', 'E', 1), ('sit', 'N', 0), ('sit', 'W', 0))):
    """each kind's round 1 above its round 2, both bodies, in its look, at 3x: idle S W N E, the walk's passing frames E2 and E6,
    the run's flight E1, sit N and W"""
    blocks = []
    for g in kinds:
        for b in BODIES:
            rows = [(f'{label_of(g)} {b}\n{old_label}', shod([g] + LOOKS[g][b]), b)]
            blocks.append(with_cache(cdir, [g], lambda: motion_strip(rows, list(frames), FEET, 3)))
            blocks.append(motion_strip([(f'{label_of(g)} {b}\nNEW', shod([g] + LOOKS[g][b]), b)], list(frames), FEET, 3))
    head = Image.new('RGBA', (blocks[0].width, 20), DARK)
    label(head, f'OLD beside NEW: each kind\'s {old_label.lower()} (above) and the new round (below), both bodies, in their looks, at 3x. Frames: ' +
          ', '.join(f'{c} {f}{i}' for c, f, i in frames), (4, 4))
    out = Image.new('RGBA', (blocks[0].width, 20 + sum(x.height - 18 for x in blocks)), DARK); out.alpha_composite(head); y = 20
    for x in blocks: out.alpha_composite(x.crop((0, 18, x.width, x.height)), (0, y)); y += x.height - 18
    return out

def shoes_judge(judge, kinds=None, old='cache_shoes_r1', old_label='ROUND 1'):
    """the shoes' lean judge folder: a piece sheet per kind, the walk and the run side on with the ground (8 and 6 frames), the walk
    facing S and sit, old beside new, the strip at 1x, the checks"""
    kinds = kinds or SHOES; os.makedirs(judge, exist_ok=True)
    for g in kinds: piece_sheet(g).save(os.path.join(judge, f'piece_{g}.png'), optimize=True); print('sheet', g, flush=True)
    rows = [(f'{label_of(g)} {b}', shod([g] + LOOKS[g][b]), b) for g in kinds for b in BODIES]
    t = '. Under each frame the ground: the line, ticks every 8 px that scroll with the planted foot, a yellow mark under each planted foot'
    motion_strip(rows, [('walk', 'E', i) for i in range(8)], FEET, 3, 'The walk, facing E, every frame (the foot plant)' + t, grounds=True).save(os.path.join(judge, 'feet_walk_E.png'), optimize=True)
    motion_strip(rows, [('run', 'E', i) for i in range(6)], FEET, 3, 'The run, facing E, every frame' + t, grounds=True).save(os.path.join(judge, 'feet_run_E.png'), optimize=True)
    motion_strip(rows, [('walk', 'S', i) for i in range(8)] + [('sit', f, 0) for f in FACINGS], FEET, 3,
                 'The walk facing S (the ticks scroll up the screen a fifth of the stride), then sit S W N E' + t, grounds=True).save(os.path.join(judge, 'feet_walk_S_sit.png'), optimize=True)
    if os.path.isdir(os.path.join(RUN, old)):
        old_new_shoes([g for g in kinds if g != 'shoes'], cdir=old, old_label=old_label).save(os.path.join(judge, 'old_vs_new.png'), optimize=True)
    strip_1x(kinds).save(os.path.join(judge, 'strip_1x.png'), optimize=True)

def sheets(judge=JUDGE, pieces=None):
    os.makedirs(judge, exist_ok=True)
    for g in pieces or [g for g in SAMPLE if g != 'shoes'] + SAMPLE_HATS:
        piece_sheet(g).save(os.path.join(judge, f'piece_{g}.png'), optimize=True)
        closeup(g).save(os.path.join(judge, f'piece_{g}_3x.png'), optimize=True); print('sheet', g, flush=True)
    strip_1x().save(os.path.join(judge, 'strip_1x.png'), optimize=True)
    today_new().save(os.path.join(judge, 'today_vs_new.png'), optimize=True)

# ---- batch 7: the pattern tiles locked to the torso on v2 (CLOTHES2 batch 7's finding). wardrobe378's tile path indexed the 16 px tile by the 1x
# frame's anchor table, which has no rows for v2 frames: the tile hung at a fixed place in each 1x quarter, fixed to the FRAME (the plaid stood
# still while the body bobbed) and each tile pixel a 2x2 block. src/clothes2.js now gives the v2 composer each frame's torso origin and the
# composer indexes the tile at v2's own pixels from it. The origin is the drift check's (rigid_region): the top-left of the rig's torso part,
# a rigid point that moves with the torso; x is offset to the torso's middle at idle (per body and facing), so the tile is centred there
JS_TORSO = os.path.join(pl2x.HD, '..', '..', 'src', 'clothes2.js')
def torso_origins():
    """{body: {clip: [x, y, ...]}} each v2 frame's torso origin in frame pixels (facings S W N E, frames in order), and {body: {facing: ox}}"""
    out, ox = {}, {}
    for b in BODIES:
        out[b], ox[b] = {}, {}
        for c in pl2x.DRAWN:
            if c == 'strike': S.WEAPON[0] = 'club'
            v = []
            for fac in FACINGS:
                for i in range(pl2x.CLIPS[c]['n']):
                    F = S.build(b, fac, (c, i), 'base_' + b, None); ys, xs = np.nonzero(part(F, 'torso')[0].mask); v += [int(xs.min()), int(ys.min())]
                    if c == 'idle' and i == 0: ox[b][fac] = int(round((xs.max() + 1 - xs.min()) / 2.0))
            out[b][c] = v
    return out, ox

def bone_table():
    """(batch 7 round 2, the critic's blocking fault: every part used the one torso anchor) {body: {clip: [33 ints per frame]}}, each v2 frame's
    limbs and torso, every value doubled (half-pixel steps): for each arm (front views the screen's left then right, side on the near then the
    far) its shoulder, elbow and wrist (x, y) and whether the rig draws it over the torso (1) or under it (0); the same for each leg (hip,
    knee, ankle); the torso's box (x0, y0, x1, y1, as the torso part's mask bounds); the bust's lowest row (her; -1 him). src/clothes2.js
    lays each pattern tile per part from it: the torso from the torso's origin, each sleeve from its shoulder along the arm, each trouser leg
    from its hip along the leg"""
    out = {}
    for b in BODIES:
        out[b] = {}
        for c in pl2x.DRAWN:
            if c == 'strike': S.WEAPON[0] = 'club'
            v = []
            for fac in FACINGS:
                for i in range(pl2x.CLIPS[c]['n']):
                    F = S.build(b, fac, (c, i), 'base_' + b, None); J = F.rig['J']; tor = part(F, 'torso')[0]
                    P = lambda k: (F.T(*J[k][:2]) if F.side else (float(J[k][0]), float(J[k][1])))
                    def zfront(names, ref):   # the part among `names` nearest to the joint ref: drawn over the torso?
                        best = None
                        for p in F.parts:
                            if p.name in names and p.mask.any():
                                ys, xs = np.nonzero(p.mask); d = abs(xs.mean() - ref[0]) + abs(ys.mean() - ref[1]) * 0.2
                                if best is None or d < best[0]: best = (d, p.z)
                        return 1 if best and best[1] > tor.z else 0
                    sides = (('n', 'arm_near', 'leg_near'), ('f', 'arm_far', 'leg_far')) if F.side else (('L', 'arm', 'leg'), ('R', 'arm', 'leg'))
                    row = []
                    for sd, an, ln in sides:
                        sh, el, wr = P('sho_' + sd), P('elb_' + sd), P('wri_' + sd)
                        row += [sh[0], sh[1], el[0], el[1], wr[0], wr[1]]; row.append(zfront((an,), el) * 0.5)
                    for sd, an, ln in sides:
                        hp, kn, ak = P('hip_' + sd), P('knee_' + sd), P('ank_' + sd)
                        row += [hp[0], hp[1], kn[0], kn[1], ak[0], ak[1]]; row.append(zfront((ln,), kn) * 0.5)
                    ys, xs = np.nonzero(tor.mask); row += [xs.min(), ys.min(), xs.max(), ys.max()]
                    bu = parts_mask(F, lambda n: n == 'bust'); row.append(np.nonzero(bu)[0].max() if bu.any() else -0.5)
                    v += [int(round(float(x) * 2)) for x in row]
            out[b][c] = v
    return out

def write_bones_js(path=None):
    """the bone table into src/clothes2.js between its /*BONES*/ markers"""
    path = path or JS_TORSO; js = open(path).read()
    i0, i1 = js.index('/*BONES*/'), js.index('/*/BONES*/')
    blob = json.dumps(bone_table(), separators=(',', ':'))
    open(path, 'w').write(js[:i0 + len('/*BONES*/')] + blob + js[i1:]); return len(blob)

def write_torso_js(path=None):
    """the table into src/clothes2.js between its /*TORSO*/ markers"""
    path = path or JS_TORSO; o, ox = torso_origins(); js = open(path).read()
    i0, i1 = js.index('/*TORSO*/'), js.index('/*/TORSO*/')
    blob = json.dumps({'o': o, 'ox': ox}, separators=(',', ':'))
    open(path, 'w').write(js[:i0 + len('/*TORSO*/')] + blob + js[i1:]); return len(blob)

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'preview'
    if cmd == 'torso':
        setup(); print('torso table', write_torso_js(), 'chars')
    if cmd == 'bones':
        setup(); print('bone table', write_bones_js(), 'chars')
    if cmd == 'report':
        setup(); lines = report(); txt = '\n'.join(lines) + '\n'; print(txt)
        os.makedirs(JUDGE, exist_ok=True); open(os.path.join(JUDGE, 'check.txt'), 'w').write(txt)
    if cmd == 'sheets':
        setup(); sheets(pieces=sys.argv[2].split(',') if len(sys.argv) > 2 else None)
    if cmd == 'layers':
        setup(); print(write_layers(SAMPLE + SAMPLE_HATS))
    if cmd == 'run':
        run([g for g in sys.argv[2].split(',') if g] if len(sys.argv) > 2 and sys.argv[2] != 'all' else SAMPLE, SAMPLE_HATS if len(sys.argv) <= 3 else [h for h in sys.argv[3].split(',') if h])
    if cmd == 'preview':
        preview(sys.argv[2], sys.argv[3].split(',') if len(sys.argv) > 3 else None)
