"""The style 2 player for the game: the v2 sheets (PIPELINE.md section 10), drawn with style2x.py's rig and checks.

Rollout phase P1, the bodies: the male and female base bodies (bald, in the base's plain undershirt and shorts, barefoot) in
the character maker's slot colours, so its skin, eye and brow dyes, gloves and socks still work:
  - every slot in its v2 keys (key set (b): the six steps of hd_index.ramp2 of the slot's default colour, which the game maps
    to the chosen colour's v2 ramp); the eye keeps today's ramp;
  - skin in the skin slot; the hands in the hand slot; a band at each wrist in the wrist slot; down each leg below the
    shorts the knee, shin and ankle slots (socks recolour those); the feet in the skin slot (as the 1a bodies);
  - the irises in the eye slot, the brows in the brow slot's deep step, the mouth line in the skin's deep step and the lip and
    nose in its shadow step; the lash line, the whites and the glints fixed (as today);
  - the undershirt and shorts in the base's fixed greys (not a slot);
  - her blush is left to the blush face item, which recolours with the skin.
Every clip is drawn in all four facings, S W N E; E is lit on its own, never a flipped W.

The tool clips (batch 2 on: the axe) are drawn with the body, then split for the game (PIPELINE 10.3, 10.6): the body layer
(spr/hd/pl2_base_<group>_<m|f>.png, the tool left out) and the tool's back and front parts (spr/hd/pl2_tool_<kind>_<m|f>.png),
each frame's pixels going to the part that draws them the same way the whole frame shows them. The tool is in TOOL_PAL's
colours (the wood K D M L, the iron s b m l e, which the engine swaps for the grade).

  python3 pl2x.py                 -> spr/hd/pl2_base_{m,f}.png, the tool groups' body layers and tool sheets, and
                                     spr/hd/pl2.json (the clips drawn so far), then the judge sheets: per clip S W N E side by
                                     side (sheets and GIFs; judge/pl2_p1a/ the moves, judge/pl2_p1b/ the axe, over its target),
                                     dressed previews in the sample looks, and the checks
  python3 pl2x.py check           the checks only (style2x's on the drawn clips, every facing), the colour audits, and the
                                     tool clips' layers composed back against the whole frames
"""
import os, sys, json, math
os.environ.setdefault('ART2X_H', '168')   # render tall enough for the tool cells (they reach 40 px below the body's frame);
                                          # the bodies are cropped to the frame's 128 (FH)
import numpy as np
from PIL import Image, ImageDraw
import style2x as S
import player2x as X2
from player2x import H, W, PX, PY, RAMPS, MAT_ID, MAT_NAME, FACE, CAP, seg_param
import hd_index as HI

HERE = os.path.dirname(os.path.abspath(__file__))
D2 = os.path.normpath(os.path.join(HERE, '..', '..'))
HD = os.path.join(D2, 'spr', 'hd')
JUDGE = os.path.join(HERE, 'judge', 'pl2_p1a')     # batch 1: the moves
JUDGE_E = os.path.join(HERE, 'judge', 'pl2_p1e_polish')     # P1 step 4 (P1e): the tool art and icons; the axe's, pick's and hoe's sheets
JUDGE_E0 = os.path.join(HERE, 'judge', 'pl2_p1e_tools_r2')   # (round 2, locked: for the old/new sheets)
# with their finish go in its subfolders, old/new against their locked rounds
JUDGE_T = os.path.join(JUDGE_E, 'axe')   # batch 2: the axe (b3 locked: pl2_p1b3; pl2_p1b, pl2_p1b2 the rounds before)
JUDGE_T0 = os.path.join(JUDGE_E0, 'axe')   # (b3 locked: pl2_p1b3; P1e r1's finish the round before)
JUDGE_M = os.path.join(HERE, 'judge', 'pl2_p1c_move5')   # P1c: the move group (move3 shipped and is locked; move4: the body-only
# check's lean on the spellcast; move5: the polish pass, one round)
JUDGE_M0 = os.path.join(HERE, 'judge', 'pl2_p1c_move4')   # (the round before, for the old/new sheets)
JUDGE_O = os.path.join(HERE, 'judge', 'pl2_p1c_onehand3b')   # P1c: the one-handed tools (the can; the strike's club, sickle, machete,
# blade); onehand2 and onehand3 the critic's fixes, onehand3b the must-fix and polish before the owner
JUDGE_O0 = os.path.join(HERE, 'judge', 'pl2_p1c_onehand3')
JUDGE_P = os.path.join(JUDGE_E, 'pick')   # P1d: the pick (pick2 shipped, pick2b its polish, locked); P1e its finish
JUDGE_H = os.path.join(JUDGE_E, 'hoe')    # P1d: the hoe (hoe4 shipped, locked); P1e its polish and finish
JUDGE_P0, JUDGE_H0 = os.path.join(JUDGE_E0, 'pick'), os.path.join(JUDGE_E0, 'hoe')   # (the rounds before: P1e r1's; pick2b and hoe4 locked)
JUDGE_R = os.path.join(HERE, 'judge', 'pl2_p1d_rod4p')    # P1d: the rod; rod2 front and back off the centre line (the owner's yes), rod3
# and rod4 the critic's fixes
JUDGE_R0 = os.path.join(HERE, 'judge', 'pl2_p1d_rod4')
def judge_dir(c):
    return JUDGE_R if c == 'rod' else JUDGE_H if c == 'hoe' else JUDGE_P if c == 'pick' else JUDGE_O if c in ('can', 'strike') else JUDGE_T if CLIPS[c].get('tool') else JUDGE_M if c in ('reach', 'hurt', 'sit', 'spellcast') else JUDGE
FH = 128   # the body's frame (pl2.json frame.fh); H is the render's, taller for the tool cells

# ---------------------------------------------------------------- the clip table (PIPELINE.md 10.2), the one source of truth
FACINGS = ['S', 'W', 'N', 'E']
GROUPS = {'move': ['idle', 'walk', 'run', 'reach', 'hurt', 'sit', 'spellcast'], 'axe': ['axe'], 'pick': ['pick'], 'hoe': ['hoe'],
          'can': ['can'], 'rod': ['rod'], 'strike': ['strike']}
CLIPS = {
    'idle': dict(n=4, ms=[300] * 4, loop=True, blink=3),
    'walk': dict(n=8, ms=[100] * 8, loop=True),
    'run': dict(n=6, ms=[85] * 6, loop=True),
    'reach': dict(n=6, ms=[90, 110, 120, 140, 110, 90], hit=3),
    'hurt': dict(n=4, ms=[80, 120, 160, 140], hold=2),
    'sit': dict(n=4, ms=[500] * 4, loop=True, blink=3),
    'spellcast': dict(n=6, ms=[110] * 6, hold=5),
    'axe': dict(n=8, ms=[100, 110, 160, 60, 50, 150, 90, 120], hit=5, smear=[4], fx=[5, 6], jolt=[5], tool=True),
    'pick': dict(n=8, ms=[100, 110, 160, 60, 50, 150, 90, 120], hit=5, smear=[4], fx=[5, 6], jolt=[5], tool=True),
    'hoe': dict(n=7, ms=[90, 110, 120, 60, 50, 140, 110], hit=5, smear=[4], fx=[5, 6], tool=True),
    'can': dict(n=5, ms=[120, 160, 160, 160, 120], hit=1, pour=[1, 2, 3], tool=True),
    'rod': dict(n=9, ms=[200, 120, 120, 140, 70, 160, 400, 110, 90], smear=[4], tool=True,
                phases={'power': [1, 2, 3], 'cast': [4, 5], 'wait': [6], 'bite': [7, 6], 'reel': [8, 7]}),   # (P1d: no state drives a
                # 'ready' phase: fish.state goes from off straight to power on the press; frame 0, the rod held out, stays unused)
    'strike': dict(n=6, ms=[80, 140, 50, 40, 140, 110], hit=4, smear=[3], jolt=[4], tool=True),
}
for g, cl in GROUPS.items():
    for i, c in enumerate(cl): CLIPS[c].update(group=g, row=4 * i)
DRAWN = ['idle', 'walk', 'run', 'reach', 'hurt', 'sit', 'spellcast', 'axe', 'can', 'strike', 'pick', 'hoe', 'rod']   # the clips drawn (batch 1: the moves; 2: the
# axe; P1c: the rest of the moves, then the one-handed tools)
TOOL_KIND = {'axe': 'axe', 'can': 'can', 'strike': 'club', 'pick': 'pick', 'hoe': 'hoe', 'rod': 'rod'}   # a tool clip's tool (its sheet pl2_tool_<kind>); the strike draws each
# of S.WEAPONS on the same frames (pl2_tool_club, _sickle, _machete, _blade over one body layer)
def kinds(c):
    """the tool sheets of a tool clip"""
    return list(S.WEAPONS) if c == 'strike' else [TOOL_KIND[c]]
def targets():
    """where each drawn swing lands, per facing (PIPELINE 10.3): side on the stump on the next square; front and back where the
    hit's bite comes down, its sink over it (style2x.axe_target)"""
    out = {c: {f: list(S.axe_target(f, c)) for f in FACINGS} for c in DRAWN if c in S.SWINGS and c != 'rod'}
    out.update({c: {f: list(S.held_target(c, f)) for f in FACINGS} for c in DRAWN if c in ('can', 'strike')})
    return out
BODIES = ('m', 'f')

# ---------------------------------------------------------------- the slot colours (as the character maker builds them)
SLOT = {n: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) for n, h in HI._slots()}
hexc = lambda c: '#%02x%02x%02x' % tuple(c)
def slot_fill(n): return [hexc(c) for c in HI.ramp(SLOT[n])]                  # deep, shadow, mid, base, light
def slot_out(n): return [hexc(HI.outline(c)) for c in HI.ramp(SLOT[n])]
def style_ramp(n):
    """STANDARD's 6 steps (outline, deep, shadow, base, light, highlight) for a slot: the v2 ramp of its default colour
    (hd_index.ramp2, the same numbers as wardrobe378.js rampV2), key set (b): every step its own key, so the game maps each to
    the chosen colour's v2 ramp and the default shows as drawn. (Batch 1 keyed today's ramp, key set (a): outline of the base,
    shadow, mid, base, light twice.) The eye keeps today's ramp"""
    return [hexc(c) for c in HI.ramp2(SLOT[n], HI.kind2(n))]

# the tool's colours in the game (src/toolfx.js TOOL_PAL; PIPELINE 10.5): the wood K D M L, the iron's five steps s b m l e (the
# engine swaps those five for the grade's METAL2 ramp by exact colour), the outline K
TOOL_PAL = {'K': (26, 16, 12), 'D': (84, 52, 28), 'M': (124, 82, 46), 'L': (176, 126, 76),
            's': (60, 64, 76), 'b': (92, 98, 112), 'm': (150, 156, 170), 'l': (204, 210, 222), 'e': (244, 248, 252),
            'g': (70, 73, 83), 'h': (134, 138, 147), 'i': (215, 216, 218)}   # (g h i: toolfx's fixed steel greys, the rod's reel)
# the rod's level ramp (src/toolfx.js ROD_RAMP(1), bamboo): what the engine swaps the rod's iron five for; the judge sheets show it
ROD_RAMP1 = [(91, 68, 29), (166, 124, 52), (199, 160, 82), (232, 196, 112), (240, 217, 162)]
def tool_ramps():
    """style2x's tool materials on TOOL_PAL (STANDARD's 6 steps: outline, deep, shadow, base, light, highlight): the wood's 4
    colours doubled up at the shadow and the highlight (the haft's cap stops at the light), the iron one step each"""
    P = {k: hexc(v) for k, v in TOOL_PAL.items()}
    RAMPS['s2_wood'] = [P['K'], P['D'], P['D'], P['M'], P['L'], P['L']]
    RAMPS['s2_steel'] = [P['K'], P['s'], P['b'], P['m'], P['l'], P['e']]
    RAMPS['s2_rod'] = [P['K'], P['s'], P['b'], P['m'], P['l'], P['e']]   # (the rod's shaft in the iron's five: the engine's rod slot,
    # swapped for the rod's level ramp by exact colour, as pl2.js does for kind 'rod')
    RAMPS['s2_reel'] = [P['K'], P['g'], P['g'], P['h'], P['i'], P['i']]   # (its reel in the fixed steel greys, never swapped)

def setup():
    """switch style2x's materials to the slot colours (this process only; the style sample keeps its own)"""
    tool_ramps()
    RAMPS['s2_skin'] = style_ramp('skin')
    # (not a material: the renderer's last pass, a lone skin pixel taking its neighbours' colour, knows skin by a ramp named
    # skin*; under key set (a) the base skin was skin_s's colours, so it keeps that pass working on it as before)
    RAMPS['skin_base_v2'] = RAMPS['s2_skin']
    for n in ('hand', 'wrist', 'knee', 'shin', 'ankle'):
        RAMPS['skin_' + n] = style_ramp(n)
    RAMPS['undl'] = ['#1a1520', '#3a3348', '#51495e', '#6e6a72', '#8c8884', '#8c8884']    # the base's undershirt: today's greys
    RAMPS['undl2'] = ['#130f18', '#262032', '#352e42', '#48444e', '#5e5a5c', '#5e5a5c']   # and shorts
    for k in ('skin_hand', 'skin_wrist', 'skin_knee', 'skin_shin', 'skin_ankle', 'undl', 'undl2'):
        if k not in MAT_ID: MAT_ID[k] = len(MAT_NAME); MAT_NAME.append(k)
        CAP[k] = 4
    X2.FLOOR.update({'undl': 2, 'undl2': 2})
    X2.MINCL.update({'skin_hand': 3, 'skin_wrist': 3, 'skin_knee': 3, 'skin_shin': 3, 'skin_ankle': 3, 'undl': 5, 'undl2': 5})
    e, b, sk = slot_fill('eye'), style_ramp('brow'), style_ramp('skin')
    FACE.update({'f1': e[1], 'f2': e[3], 'f3': e[4], 'm1': e[1], 'm2': e[3], 'm3': e[4], 'P': e[0],   # the irises: the eye slot (today's ramp)
                 'l': b[1],                                                                            # the brows: the brow slot's deep
                 'r': sk[1], 'R': sk[2], 'n': sk[2]})                                                  # mouth deep, lip and nose shadow: skin
    S.BLUSH = False
    S.OUTLINE_COLS.update(X2.hx(v[0]) for v in RAMPS.values())   # the arm check's outline test knows the slot ramps' outlines
    for b_ in BODIES:
        S.OUTFITS['base_' + b_] = dict(top='undl', kind='tee', hem=96.6, sleeve=0.36, bottom='undl2', bot='short', shoes='s2_skin',
                                       sole='s2_skin', bare=True, belt=None, bust_w=0.0 if b_ == 'f' else 0.7)
        # (P1 critic: her grey undershirt's bust domes lit as pale blobs, camouflage; the form stays in the silhouette and the
        # chest's lower fold, the light is the chest's one shape, as his tee)
FIXED = ['#1a0a0c', '#f4eee4', '#cfc4b8', '#ffffff']   # the lash line, the whites, their shade, the glints (S.FACE L W w G)

def mat_on(base, rules):
    """a part's material with some of its skin pixels moved to the hand, wrist or leg slots"""
    def f(m):
        out = base(m) if callable(base) else np.where(m, MAT_ID[base], -1)
        sk = out == MAT_ID['s2_skin']
        for mk, mt in rules: out = np.where(sk & mk, MAT_ID[mt], out)
        return out
    return f

def slotify(F):
    """the hands in the hand slot, a wrist band, and the knee, shin and ankle bands down the bare legs (1a's lengths)"""
    J = F.rig['J']; X = F.X
    for p in F.parts:
        if p.name.startswith('hand'):
            p.mat = mat_on(p.mat, [(np.ones((H, W), bool), 'skin_hand')])
        elif p.name.startswith('arm') and hasattr(p, 'bones'):
            S0, E0, W0, hc = p.bones
            t2, _, _ = seg_param(E0, W0); t1, _, _ = seg_param(S0, E0)
            d1 = np.hypot(PX - (S0[0] + t1 * (E0[0] - S0[0])), PY - (S0[1] + t1 * (E0[1] - S0[1])))
            d2 = np.hypot(PX - (E0[0] + t2 * (W0[0] - E0[0])), PY - (E0[1] + t2 * (W0[1] - E0[1])))
            p.mat = mat_on(p.mat, [((d2 < d1) & (t2 > 0.74), 'skin_wrist')])
        elif p.name.startswith('leg'):
            w = getattr(p, 'side', None) if not F.side else p.name.split('_')[1][0]
            if w is None or 'hip_' + w not in J: continue
            h0, k0, a0 = J['hip_' + w], J['knee_' + w], J['ank_' + w]
            if F.side: h0, k0, a0 = (X(h0[0]), h0[1]), (X(k0[0]), k0[1]), (X(a0[0]), a0[1])
            L1, L2 = math.dist(h0, k0), math.dist(k0, a0)
            t1, _, _ = seg_param(h0, k0); t2, _, _ = seg_param(k0, a0)
            d1 = np.hypot(PX - (h0[0] + t1 * (k0[0] - h0[0])), PY - (h0[1] + t1 * (k0[1] - h0[1])))
            d2 = np.hypot(PX - (k0[0] + t2 * (a0[0] - k0[0])), PY - (k0[1] + t2 * (a0[1] - k0[1])))
            s = np.where(d1 <= d2, t1 * L1, L1 + t2 * L2)
            p.mat = mat_on(p.mat, [(s > L1 - 2.6, 'skin_knee'), (s > L1 + 2.4, 'skin_shin'), (s > L1 + L2 - 3.8, 'skin_ankle')])
    return F

def frame(body, fac, kind, i, outfit=None, hair=None):
    """one frame of a body: the built figure (rig, parts) and its image"""
    outfit = outfit or 'base_' + body
    F = S.build(body, fac, (kind, i), outfit, hair)
    if outfit.startswith('base_'): slotify(F)
    return F, S.draw(body, fac, (kind, i), outfit, hair, F)

# ---------------------------------------------------------------- per-frame points (PIPELINE.md 10.3)
q2 = lambda p: [round(p[0] * 2) / 2, round(p[1] * 2) / 2]   # to the half pixel
def hands(F):
    """the right and left hands' centres in the frame as drawn. Facing S the right hand is on the screen's left; facing N on
    its right; side on facing W the right hand is the far one, facing E the near one"""
    J = F.rig['J']
    if F.side:
        n, f = (F.X(J['hand_n'][0]), J['hand_n'][1]), (F.X(J['hand_f'][0]), J['hand_f'][1])
        right, left = (f, n) if F.fac == 'W' else (n, f)
    else:
        right, left = (J['hand_L'], J['hand_R']) if F.fac == 'S' else (J['hand_R'], J['hand_L'])
    return [q2(right), q2(left)]

def tool_points(F, depth):
    """a tool frame's points: the hands; the grip (the haft under the hand nearest the head: the near hand side on, the one at
    the swing's grip front and back); the tip (the axe's bite, the middle of its edge, which hitFx reads); the depth"""
    if getattr(F, 'held', None) and F.frame[0] not in S.SWINGS:   # a one-handed tool: its grip under the hand and its tip (the can's rose, the weapon's point)
        return {'hand': hands(F), 'grip': q2(F.held['grip']), 'tip': q2(F.held['tip']), 'depth': depth}
    (gx, gy), (ux, uy) = F.axe['grip'], F.axe['d']
    if F.side:
        nx, ny = uy, -ux   # (style2x: the edge's side)
        bu, bv = S.TOOL_HEADS[F.frame[0]]['bite']; L_ = S.TOOL_HEADS[F.frame[0]].get('len', S.AXE_LEN) + bu
        grip, tip = (F.X(gx), gy), (F.X(gx + L_ * ux + bv * nx), gy + L_ * uy + bv * ny)
        if F.frame[0] == 'rod': tip = (F.X(F.axe['tip'][0]), F.axe['tip'][1])   # (the rod's tip as drawn, bent on the release and bite)
    else:
        grip, tip = F.axe.get('gs') or F.afront['P']((gx, gy), 0.0), F.axe['bite']   # (the grip where the hands hold it: the rod's off the centre line)
    return {'hand': hands(F), 'grip': q2(grip), 'tip': q2(tip), 'depth': depth}

def anchors(F):
    """a frame's face and torso anchors (PIPELINE.md 10.3), for the game's face items, the fear face and the gore wound:
    face: c the face's middle (between the eye line and the mouth; facing N the back of the head's middle), eye the eye line's
    middle, eyes each eye's middle (one side on, none facing N), mouth the mouth's middle (none facing N); torso: c the chest's
    middle (the torso's top 45%), wound the torso's middle (facing N on the back)"""
    def cen(m):
        ys, xs = np.nonzero(m); return q2((float(xs.mean()) + 0.5, float(ys.mean()) + 0.5)) if len(xs) else None
    a = F.anchor; head = [p for p in F.parts if p.name == 'head'][0].mask; tor = [p for p in F.parts if p.name == 'torso'][0].mask
    if F.fac == 'N': face = {'c': cen(head), 'eye': None, 'eyes': [], 'mouth': None}
    else:
        eyes = a['eyes'] if 'eyes' in a else [a['eye']]
        ey = (sum(x for x, _ in eyes) / len(eyes), sum(y for _, y in eyes) / len(eyes)); mo = a['mouth']
        face = {'c': q2(((ey[0] + mo[0]) / 2, (ey[1] + mo[1]) / 2)), 'eye': q2(ey), 'eyes': [q2(e) for e in eyes], 'mouth': q2(mo)}
    ys = np.nonzero(tor.any(1))[0]; top = tor & (PY < ys.min() + 0.45 * (ys.max() - ys.min() + 1))
    return {'face': face, 'torso': {'c': cen(top), 'wound': cen(tor)}}

# ---------------------------------------------------------------- a tool frame split for the game (PIPELINE.md 10.3, 10.6)
def top_names(F):
    """the part drawn on top at each pixel, as render() stacks them ('' where none)"""
    nm = np.full((H, W), '', object)
    for p in sorted(F.parts, key=lambda p: p.z):
        m = p.mask
        if not m.any(): continue
        mm = p.mat(m) if callable(p.mat) else np.where(m, MAT_ID[p.mat], -1)
        nm[m & (mm >= 0)] = p.name
    return nm.astype(str)

def tool_pixels(F, a):
    """the tool's pixels in a frame drawn without its effects (a): where a tool part is on top, and the bold outline's extra
    pixels (style2x.bolden) where it copied them from one"""
    nm = top_names(F); tool = np.isin(nm, list(S.TOOL_PARTS)); filled = nm != ''
    al = a[..., 3] > 0; dark = al & (a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114 < 70)
    for y, x in zip(*np.nonzero(al & ~filled)):
        if x > 0 and filled[y, x - 1] and dark[y, x - 1] and not (x + 1 < W and filled[y, x + 1]): tool[y, x] = tool[y, x - 1]
        elif y > 0: tool[y, x] = tool[y - 1, x]
    return tool

def render_only(F, keep, extras=True):
    """the frame's parts that keep() takes, drawn as style2x.draw draws the whole (with its stamps and cast shadows: extras)"""
    st = [(t[1], t[2], t[3], t[4]) + tuple(t[5:6]) for t in F.stamps] if extras else []
    ca = F.casts + [(('hair',), 1 if not F.mir else -1, 2, ('head', 'ear'), 1)] if extras else []
    return np.array(S.bolden(X2.render([p for p in F.parts if keep(p)], st, ca, bold=True, stamp_skip=S.stamp_skip(F))))

TW, TH, TOX, TOY = 192, 224, 96 - 48, 176 - 120   # the tool frame (pl2.json tool) and where the body's frame sits in it
def smear_wide(F):
    """the smear's steps across the tool frame's whole width (W + 2 TOX: the body's frame in the middle), so a sweep that runs
    past the body's frame goes on into the cell's room instead of being cut at its border: three windows on the scene, each
    used away from its own borders"""
    out = np.full((H, TW), -1)
    for dx, (x0, x1) in ((TOX, (0, 72)), (0, (72, 120)), (-TOX, (120, TW))):
        lv = S.smear_level(F, dx)   # (its x is the cell's x + dx - TOX)
        out[:, x0:x1] = lv[:, x0 + dx - TOX:x1 + dx - TOX]
    return out

def tool_layers(F, im, neutral=False):
    """one tool frame split for the game: (back, body, front). The body layer is the render's size (96 x H, the body's frame at
    its top); the tool's parts are the tool frame's width (TW, the body's frame TOX in). Each pixel the whole frame shows goes
    to the part that draws it, so back, then body, then front composes to the frame:
      - S, W and E (the tool in front of the body): the tool's pixels to the front part, the rest to the body layer; but a tool the
        rig draws behind the torso (the strike's club and the can held at the far side) goes to the BACK part where no body lies
        under it, so a layer's garment or hair past the body's outline covers it (P1g clothes r2; toolsplit2.py checks the bare
        composite is unchanged). Under the
        tool the body layer carries the body as drawn without it (hidden in this frame; whole under the clothes drawn on it);
        the hands and the near arm over the haft stay in the body (the front part leaves them out);
      - N (the tool behind everything): the tool to the back part, whole (what the body hides of it too), the rest to the body;
      - the smear on empty pixels to the back part, behind the figure, on past the body's frame where it sweeps out of it;
        facing S its part over the body to the front part, translucent (PIPELINE 10.3); the chips and the slit (on empty
        pixels) with the blade, front (back facing N)
    neutral (the strike, four weapons over one body layer): the body layer is the body drawn without the tool at all, the
    same for every weapon (drawn with one, its outline against the body differs from weapon to weapon); the tool part is the
    tool's pixels as the frame shows them (from behind, those over the body go to the front part, the rest to the back)"""
    full = np.array(im)
    fx_ = (F.smear, F.chips, F.slit, F.lip); F.smear = F.chips = F.slit = F.lip = None
    a = np.array(S.draw(F.body, F.fac, F.frame, F.oname, F.hair, F)); F.smear, F.chips, F.slit, F.lip = fx_
    tool = tool_pixels(F, a); free = a[..., 3] == 0; fx = (full != a).any(-1); none = np.zeros_like(a)
    sm = (S.smear_where(F, a)[0] >= 0) & free if F.smear else np.zeros((H, W), bool)   # (in the frame: the smear behind)
    if neutral:
        bo = render_only(F, lambda p: p.name not in S.TOOL_PARTS); body = bo.copy(); back, front = none.copy(), none.copy()
        if F.fac == 'N':
            over = tool & (bo[..., 3] > 0); front[over] = a[over]; back[tool & ~over] = a[tool & ~over]; back[fx] = full[fx]
        else:
            front[tool] = a[tool]; back[sm] = full[sm]
            if F.smear:
                lv, ov = S.smear_where(F, a)
                for k in range(4): front[ov & (lv == k)] = S.SMEAR_RGB[k] + (S.SMEAR_A[k],)
            rest = fx & free & ~sm; front[rest] = full[rest]
    elif F.fac == 'N':
        back = render_only(F, lambda p: p.name in S.TOOL_PARTS, extras=False)
        back[free] = 0; back[tool] = a[tool]; back[fx] = full[fx]
        body = a.copy(); body[tool] = 0; front = none.copy()
    else:
        bo = render_only(F, lambda p: p.name not in S.TOOL_PARTS)
        body = a.copy(); body[tool] = bo[tool]
        front = none.copy(); front[tool] = a[tool]; back = none.copy()
        back[sm] = full[sm]
        if F.smear:
            lv, over = S.smear_where(F, a)
            for k in range(4): front[over & (lv == k)] = S.SMEAR_RGB[k] + (S.SMEAR_A[k],)
        rest = fx & free & ~sm; front[rest] = full[rest]
    # a pixel in the tool's colours the bold outline gave the body (a held tool's outline beside the hand): the tool's (P1c)
    if not _OK: audit(a, '')
    tp = {tuple(v) for v in TOOL_PAL.values()} - _OK[0]
    stray = np.zeros((H, W), bool) if neutral else ((body[..., 3] > 0) & np.array([[tuple(int(c) for c in px[:3]) in tp for px in row] for row in body]))
    if stray.any():
        if F.fac == 'N': back[stray] = body[stray]; body[stray] = 0
        else:
            bo2 = render_only(F, lambda p: p.name not in S.TOOL_PARTS); front[stray] = body[stray]; body[stray] = bo2[stray] * (bo2[stray][:, 3:] > 0)
    # (P1g clothes r2: the tool split by depth) a tool the rig draws BEHIND the torso (its part deeper than the torso's: the strike's
    # club and the can held at the far side, facing W) goes to the BACK part wherever no body lies under it, so a garment or hair a
    # layer adds past the body's outline there covers it, as the rig's own depth sort does; over a body part it is in front of, it
    # stays in the front part. The composite of the bare body is unchanged (clothes2's tool-split invariant)
    tz = np.full((H, W), np.nan)
    for p in sorted(F.parts, key=lambda q: q.z):
        if p.name in S.TOOL_PARTS: tz[p.mask] = p.z
    tz = np.where(tool, tz, np.nan)
    for _ in range(2):   # (the bold outline's extra pixels have no part: they take a neighbour's depth, as tool_pixels takes its owner)
        miss = tool & np.isnan(tz)
        if not miss.any(): break
        for y, x in zip(*np.nonzero(miss)):
            nb = [tz[y + j, x + i] for i, j in ((-1, 0), (0, -1), (1, 0), (0, 1), (-1, -1), (1, -1), (-1, 1), (1, 1))
                  if 0 <= y + j < H and 0 <= x + i < W and not np.isnan(tz[y + j, x + i])]
            if nb: tz[y, x] = max(nb)
    torso_z = min([p.z for p in F.parts if p.name == 'torso'] or [40])
    if F.fac != 'N':
        bo_ = bo if 'bo' in dir() else render_only(F, lambda p: p.name not in S.TOOL_PARTS)
        deep = tool & ~np.isnan(tz) & (tz < torso_z) & (bo_[..., 3] == 0) & (front[:, TOX:TOX + W, 3] == 255 if front.shape[1] != W else front[..., 3] == 255)
        if deep.any():
            fr_ = front if front.shape[1] == W else front[:, TOX:TOX + W]
            bk_ = back if back.shape[1] == W else back[:, TOX:TOX + W]
            bk_[deep] = fr_[deep]; fr_[deep] = 0
    if not neutral:   # (P1d: the smear over an outline pixel the tool's bold edge drew outside its parts, where the body layer
        # has its own outline: the layers must still stack to the frame, so that tool pixel goes to the back part with the body
        # layer clear over it, and the smear lies over it from the front as drawn)
        got = np.array(stack(Image.fromarray(back.astype(np.uint8), 'RGBA'), Image.fromarray(body.astype(np.uint8), 'RGBA'),
                             Image.fromarray(front.astype(np.uint8), 'RGBA'))).astype(int)
        off = (np.abs(got - full.astype(int)).max(-1) > 2) & (full[..., 3] == 255) & tool & (front[..., 3] < 255)
        back[off] = a[off]; body[off] = 0
    wide = lambda arr: np.concatenate([np.zeros((H, TOX, 4), arr.dtype), arr, np.zeros((H, TW - TOX - W, 4), arr.dtype)], 1)
    back, front = wide(back), wide(front)
    if F.smear and F.side:   # past the body's frame (inside it the frame's own smear, as above; front and back it stays in it)
        lw = smear_wide(F); out = np.ones((H, TW), bool); out[:, TOX:TOX + W] = False
        for k in range(4): back[out & (lw == k)] = S.SMEAR_RGB[k] + (S.SMEAR_A[k],)
    return back, body, front

def depth_of(back, front):
    return {(True, False): 'back', (False, True): 'front', (True, True): 'both'}.get((bool(back[..., 3].any()), bool(front[..., 3].any())), '')

def stack(*layers, size=(W, H)):
    """layers stacked in order; one narrower than size (the body's frame in a tool frame's width) sits in the middle"""
    out = Image.new('RGBA', size, (0, 0, 0, 0))
    for l in layers:
        l = l if isinstance(l, Image.Image) else Image.fromarray(l, 'RGBA')
        out.alpha_composite(l, ((size[0] - l.width) // 2, 0))
    return out

# ---------------------------------------------------------------- the sheets
crop = lambda im: im.crop((0, 0, W, FH))
def group_size(g):
    return max(CLIPS[c]['n'] for c in GROUPS[g]) * W, len(GROUPS[g]) * 4 * FH

def build_body(body, clips=DRAWN):
    """the move sheet of a body and its points: {clip: {facing: [frame points]}}"""
    w, h = group_size('move'); sheet = Image.new('RGBA', (w, h), (0, 0, 0, 0)); pts = {}
    for c in clips:
        cl = CLIPS[c]
        if cl['group'] != 'move': continue
        pts[c] = {}
        for k, fac in enumerate(FACINGS):
            pts[c][fac] = []
            for i in range(cl['n']):
                F, im = frame(body, fac, c, i)
                sheet.alpha_composite(crop(im), (i * W, (cl['row'] + k) * FH))
                pts[c][fac].append(dict({'hand': hands(F)}, **anchors(F)))
    return sheet, pts

def build_tool(body, c):
    """a tool clip, split: its group's body layer (pl2_base_<group>), its tool sheets {kind: sheet} (each the back part's rows
    S W N E, then the front part's, in tool frames; the strike one per weapon over the same body layer), its points
    {facing: [frame points]} (the strike's tip and depth per weapon in tips and depths), and per kind and facing its frames'
    (back, body, front, staged over the target) and its (figure, whole frame) for judging"""
    cl = CLIPS[c]; n = cl['n']
    w, h = group_size(cl['group']); bsheet = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    tsheets, pts, lay4s, figss = {}, {f: [] for f in FACINGS}, {}, {}
    for kind in kinds(c):
        if c == 'strike': S.WEAPON[0] = kind
        first = kind == kinds(c)[0]
        tsheet = Image.new('RGBA', (n * TW, 2 * len(FACINGS) * TH), (0, 0, 0, 0)); lay4, figs = {}, {}
        for k, fac in enumerate(FACINGS):
            lay4[fac], figs[fac] = [], []
            for i in range(n):
                F, im = frame(body, fac, c, i)
                back, lay, front = tool_layers(F, im, neutral=c == 'strike')
                for part, arr in ((0, back), (1, front)):
                    tsheet.alpha_composite(Image.fromarray(arr, 'RGBA'), (i * TW, (part * len(FACINGS) + k) * TH + TOY))
                tp = tool_points(F, depth_of(back, front))
                if first:
                    bsheet.alpha_composite(crop(Image.fromarray(lay, 'RGBA')), (i * W, (cl['row'] + k) * FH))
                    pts[fac].append(dict(tp, **anchors(F)))
                if c == 'strike':
                    pts[fac][i].setdefault('tips', {})[kind] = tp['tip']; pts[fac][i].setdefault('depths', {})[kind] = tp['depth']
                wat = (F.held['tip'], S.held_target(c, fac)) if c == 'can' and i in cl.get('pour', []) else None
                ln = (tp['tip'], rod_water(fac)) if c == 'rod' and i >= 5 else None   # (the judge's fishing line: from the tip)
                lay4[fac].append((back, lay, front, stage(fac, back, lay, front, jolt=1 if i in cl.get('jolt', []) else 0, kind=c, water=wat, line=ln)))
                figs[fac].append((F, im))
        tsheets[kind], lay4s[kind], figss[kind] = tsheet, lay4, figs
    if c == 'strike': S.WEAPON[0] = 'club'
    return bsheet, tsheets, pts, lay4s, figss

def table(points):
    return {'v': 2, 'facings': FACINGS, 'frame': {'fw': 96, 'fh': 128, 'ax': 48, 'ay': 120},
            'tool': {'fw': 192, 'fh': 224, 'ax': 96, 'ay': 176}, 'groups': GROUPS,
            'clips': {c: {k: v for k, v in CLIPS[c].items()} for c in CLIPS}, 'points': points, 'target': targets(),
            'fixed': FIXED + [c for c in dict.fromkeys(RAMPS['undl'] + RAMPS['undl2'])],   # (the base's undershirt and shorts never recolour)
            'note': 'written by tools/art2x/pl2x.py; PIPELINE.md section 10'}

_OK = []
def audit(im, name):
    """colours outside the slots' ramps and the fixed face colours"""
    if not _OK: _OK.append(HI.slot_colours() | HI.slot_keys2() | {tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in FIXED + RAMPS['undl'] + RAMPS['undl2']})
    ok = _OK[0]
    a = np.array(im); cols = {tuple(int(v) for v in c) for c in a[a[..., 3] > 0][:, :3]}
    off = sorted(cols - ok)
    return [f'{name}: {len(off)} colours outside the slots and the fixed list: ' + ', '.join(hexc(c) for c in off[:8])] if off else []

def tool_audit(arr, name):
    """a tool part's colours: TOOL_PAL (solid), the chips' browns and the slit (solid), the smear's steps (each at its own
    translucency)"""
    ok = set(TOOL_PAL.values()) | {c for v in S.CHIP_RGB.values() for c in v} | {(26, 14, 8)}
    sm = {c + (al,) for c, al in zip(S.SMEAR_RGB, S.SMEAR_A)}
    cols = {tuple(int(v) for v in c) for c in arr[arr[..., 3] > 0]}
    off = sorted(c for c in cols if not ((c[3] == 255 and c[:3] in ok) or c in sm))
    return [f'{name}: {len(off)} colours outside TOOL_PAL and the effects: ' + ', '.join(hexc(c[:3]) + '/%d' % c[3] for c in off[:8])] if off else []

# ---------------------------------------------------------------- judging: every clip in all four facings side by side
BG = (78, 74, 52, 255)
def label(img, text, xy, col=(236, 230, 210, 255)):
    ImageDraw.Draw(img).text(xy, text, fill=col)

def facing_sheet(frames, title, k=2, names=None):
    """columns S W N E, a row per frame (named, with names)"""
    n = len(frames['S']); top = 14; fw, fh = frames['S'][0].size
    out = Image.new('RGBA', (4 * fw * k, top + n * fh * k), BG)
    for j, fac in enumerate(FACINGS):
        label(out, fac, (j * fw * k + 4, 2))
        for i, im in enumerate(frames[fac]):
            out.alpha_composite(im.resize((fw * k, fh * k), Image.NEAREST), (j * fw * k, top + i * fh * k))
    for i, nm in enumerate(names or []): label(out, f'{i} {nm}', (4, top + i * fh * k + 3))
    label(out, title, (4 * fw * k - 6 * len(title) - 4, 2))
    return out

def ground_inplace(frames, fac, step, k=1):
    """frames over ground that scrolls by the planted foot's travel (side on step px a frame, front and back FRONT_K of it)"""
    rng = np.random.RandomState(3); out = []
    side = fac in 'WE'; st = step if side else step * S.FRONT_K
    sgn = {'W': 1, 'E': -1, 'S': -1, 'N': 1}[fac]
    marks = [(rng.randint(0, 96), rng.randint(104, 126)) for _ in range(9)]
    for i, fr in enumerate(frames):
        g = Image.new('RGBA', (96, fr.height), (0, 0, 0, 0)); d = ImageDraw.Draw(g); off = sgn * st * i
        if side:
            d.line((0, 121, 96, 121), fill=(40, 32, 20, 255))
            for x, _ in marks: xx = int(round(x + off)) % 112 - 8; d.line((xx, 122, xx + 2, 122), fill=(40, 32, 20, 255))
        else:
            for x, y in marks: yy = 100 + int(round(y - 100 + off)) % 28; d.line((x, yy, x + 2, yy), fill=(40, 32, 20, 255))
        g.alpha_composite(fr); out.append(g)
    return out

def facing_gif(frames, path, ms, step=0.0, cycles=2, k=3, rows=None):
    """the four facings side by side, animated (gaits over scrolling ground); rows: the frames' rows shown (from 18 down)"""
    n = len(frames['S']) * cycles; y0, y1 = rows or (18, frames['S'][0].height); fw = frames['S'][0].width
    seq = {f: ground_inplace([frames[f][i % len(frames[f])] for i in range(n)], f, step) if step else
           [frames[f][i % len(frames[f])] for i in range(n)] for f in FACINGS}
    out = []
    for i in range(n):
        g = Image.new('RGBA', (4 * fw, y1 - y0), BG)
        for j, f in enumerate(FACINGS): g.alpha_composite(seq[f][i].crop((0, y0, fw, y1)), (j * fw, 0))
        out.append(g.resize((g.width * k, g.height * k), Image.NEAREST).convert('P', palette=Image.ADAPTIVE))
    dur = ms if isinstance(ms, int) else [ms[i % len(ms)] for i in range(n)]
    out[0].save(path, save_all=True, append_images=out[1:], duration=dur, loop=0)

# the target, for judging only (never part of a sprite): style2x.stump's stump, its top's middle on the facing's target
STUMP = ((176, 140, 92), (92, 62, 38), (26, 14, 8))   # its cut top, its bark, its outline
def stump_layer(fac, jolt=0):
    """the stump on the facing's target, jolt px lower (the engine jolts the target 1 px down on the hit)"""
    tx, ty = S.axe_target(fac); ty += jolt; rx, ry = S.TARGET_TOP[2], S.TARGET_TOP[3]
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g); x0, x1 = int(round(tx - rx)), int(round(tx + rx))
    d.rectangle((x0, math.floor(ty + 0.5), x1, math.floor(ty + 13.5)), fill=STUMP[1] + (255,), outline=STUMP[2] + (255,))
    d.ellipse((x0, math.floor(ty - ry), x1, math.floor(ty + ry)), fill=STUMP[0] + (255,), outline=STUMP[2] + (255,))
    return g

ROCK = ((132, 120, 100), (94, 84, 72), (24, 22, 26))   # the pick's rock, for judging: its lit top, its side, its outline (a warm
# stone a step darker than the steel's lit greys, so the point reads in it: grey on grey it was lost, pick2 critic)
MOSS = ((96, 118, 64), (66, 86, 46))   # the rock's moss, for judging: lit and shaded
def rock_layer(fac, jolt=0):
    """the rock on the pick's target (judging only): its top's middle on the target, as the stump's. (pick2b critic: a
    rounded block with a flat oval top read as a stump) An irregular faceted boulder: a lit top facet, two side facets in
    shade with a dark crease between them, moss on its top left"""
    tx, ty = S.axe_target(fac, 'pick'); ty += jolt; rx = S.TARGET_TOP[2] + 1.0
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    P = lambda pts: [(tx + x, ty + y) for x, y in pts]
    d.polygon(P([(-rx - 1, 1), (-rx + 2, -3), (-3, -4.5), (4, -4), (rx, -1), (rx + 1, 5), (rx - 2, 11), (-2, 12), (-rx + 1, 10)]),
              fill=ROCK[1] + (255,), outline=ROCK[2] + (255,))
    d.polygon(P([(-rx + 2, -2), (-3, -3.5), (4, -3), (rx - 1, -1), (3, 1.5), (-4, 1)]), fill=ROCK[0] + (255,))
    d.line(P([(3, 2), (5, 7), (rx - 2, 10)]), fill=ROCK[2] + (255,))
    for x, y, k in ((-rx + 3, -2, 0), (-rx + 4, -2, 0), (-rx + 5, -3, 0), (-rx + 3, -1, 1), (-rx + 2, 0, 1), (-rx + 6, -3, 1)):
        d.point((tx + x, ty + y), fill=MOSS[k] + (255,))
    return g

ROD_WATER_N = (74.0, 99.0)   # from behind, where the float lies: on the water square beyond him, under the rod's tip out at his right
def rod_water(fac):
    """where the judge's line meets the water (the float): side on and facing S the can's target square's middle; from behind
    (rod3 critic: the line ran back into his back in a white V) on the water beyond him, straight under the rod's tip"""
    return ROD_WATER_N if fac == 'N' else S.held_target('can', fac)

def pond_layer(fac):
    """the rod's stand-in water square (judging only): a pond patch where the line lands, as the can's soil; from behind a
    wide one beyond him, showing right of his legs"""
    tx, ty = S.held_target('can', fac); g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    rx, ry = (13, 3) if fac in 'WE' else (15, 5)
    if fac == 'N': (tx, ty), rx, ry = (ROD_WATER_N[0] - 12.0, ROD_WATER_N[1]), 26, 6
    d.ellipse((tx - rx, ty - ry, tx + rx, ty + ry), fill=POND[0] + (255,), outline=POND[2] + (255,))
    d.line((tx - rx + 4, ty + 1, tx + rx - 4, ty + 1), fill=POND[1] + (255,))
    return g

SOIL = ((98, 70, 46), (70, 48, 30), (26, 14, 8))   # the watered square, for judging the can: tilled soil, its furrow, its outline
GROUND = ((138, 118, 76), (86, 112, 54), (40, 34, 20), (104, 86, 56))   # the hoe's square before it is cut, for judging: dry rough
# earth, a green tuft, its outline, its speckled clods (hoe4 critic: near the background's olive it read as a shadow)
SACK = ((176, 140, 92), (128, 94, 58), (26, 14, 8))   # a training sack, for judging the strike: burlap, its shade, its outline
def held_target_layer(kind, fac, jolt=0):
    """the one-handed clips' stand-in targets (judging only, never part of a sprite): the can's square of tilled soil under
    its target; the strike's training sack, its chest on the target, jolted jolt px down on the hit"""
    tx, ty = S.axe_target(fac, 'hoe') if kind == 'hoe' else S.held_target(kind, fac); g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    if kind == 'can' and fac == 'N': tx, ty = CAN_SOIL_N   # (onehand3b: drawn where it shows, the square beyond him, past both
    # sides, under the rose out at his right)
    if kind in ('can', 'hoe'):
        rx, ry = (11, 3) if fac in 'WE' else ((34 if fac == 'N' else 30, 6) if kind == 'can' else (13, 5))
        if kind == 'hoe':   # (hoe3 critic: the hoe's square starts as UNTILLED ground, so the furrow it cuts is the change: firm
            # earth with a few tufts, no furrow drawn in it)
            d.ellipse((tx - rx, ty - ry, tx + rx, ty + ry), fill=GROUND[0] + (255,), outline=GROUND[2] + (255,))
            for dx, dy in ((-7, -1), (-2, 1), (4, -1), (8, 1)):
                if abs(dx) < rx - 2: d.line((tx + dx, ty + dy - 1, tx + dx, ty + dy), fill=GROUND[1] + (255,))
            for dx, dy in ((-5, 1), (-9, 0), (1, -1), (6, 1), (2, 2), (-3, -2), (9, -1)):   # (rough: clods of a darker earth)
                if abs(dx) < rx - 1 and abs(dy) < ry: d.point((tx + dx, ty + dy), fill=GROUND[3] + (255,))
        else:
            d.ellipse((tx - rx, ty - ry, tx + rx, ty + ry), fill=SOIL[0] + (255,), outline=SOIL[2] + (255,))
            d.line((tx - rx + 3, ty, tx + rx - 3, ty), fill=SOIL[1] + (255,))
    else:
        hw = 6
        if fac == 'N': tx, hw = 72.0, 8   # (from behind the sack stands on the square beyond, its chest at the hit's tip and its
        # foot on that square's ground right of his legs, a shadow under it: centred behind him it hid, onehand3b; at his
        # shoulder with no ground under it, it read as a board on his back; at the tip alone it floated beside his head,
        # onehand3 cold read)
        ty += jolt; foot = 121 if fac in 'WE' else (100 if fac == 'N' else ty + 16)
        if fac == 'N': d.ellipse((tx - hw - 3, foot - 2, tx + hw + 3, foot + 2), fill=SOIL[2] + (255,))
        d.rounded_rectangle((tx - hw, ty - 9, tx + hw, foot), 4, fill=SACK[0] + (255,), outline=SACK[2] + (255,))
        d.line((tx - hw + 2, ty + 3, tx + hw - 2, ty + 3), fill=SACK[1] + (255,))
    return g

WATER = ((150, 202, 236), (98, 160, 212))   # the judge's stand-in for the engine's water stream: its light and its shade
CAN_SOIL_N = (58.0, 104.0)   # from behind, the judge's soil square beyond him (its middle), where the drops land
def water_path(tip, target, fac=None):
    """the can's stream as drawn on the judge sheets (the engine draws the real one), in the body frame's pixels: from the
    rose, already falling (onehand3 critic: starting level it arced out like a jet), only ever descending, its drift toward
    the target easing off as it falls. From behind the square beyond is behind the body (toward its middle the stream ran
    flat into his back like a wire): it falls onto the square's near edge, drifting a little toward the middle"""
    (x0, y0), (x1, y1) = tip, target
    if fac == 'N': x1, y1 = x0, max(y0 + 6.0, CAN_SOIL_N[1])   # (straight down from the rose onto the soil beyond, onehand3b)
    elif fac == 'S': x1, y1 = x0, y1 - 1.0   # (onehand3b: facing S the drops fall straight from the rose, out at his side, onto the
    # square in front; carried toward its middle the stream crossed his shin, the last shape that could read as peeing)
    return [(x0 + (x1 - x0) * (1 - (1 - q) ** 2), y0 + (y1 - y0) * (0.55 * q + 0.45 * q * q)) for q in (k / 12.0 for k in range(13))]

def water_layer(tip, target, fac=None):
    """the stand-in stream (water_path), 2 px wide, a few drops at its end (in the tool frame's coordinates)"""
    g = Image.new('RGBA', (TW, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    pts = [(x + TOX, y) for x, y in water_path(tip, target, fac)]; x1, y1 = pts[-1]
    # (onehand3b: drops falling from the rose and a splash on the soil, never one continuous line)
    for k in range(1, len(pts) - 1, 2):
        x, y = pts[k]; d.rectangle((round(x) - 1, round(y) - 1, round(x), round(y) + 1), fill=WATER[1] + (255,)); d.point((round(x) - 1, round(y) - 1), fill=WATER[0] + (255,))
    for dx, dy in ((-3, -1), (-2, -2), (0, -3), (2, -2), (3, -1), (-1, 0), (1, 0)): d.point((round(x1) + dx, round(y1) + dy), fill=WATER[0] + (255,))
    for dx, dy in ((-3, -2), (3, -3), (-1, -4)): d.point((x1 + dx, y1 + dy), fill=WATER[0] + (255,))
    return g

def rod_level(arr, ramp=ROD_RAMP1):
    a = np.array(arr).copy()
    for k, c in zip('sbmle', ramp):
        m = (a[..., 0] == TOOL_PAL[k][0]) & (a[..., 1] == TOOL_PAL[k][1]) & (a[..., 2] == TOOL_PAL[k][2]) & (a[..., 3] > 0); a[m, :3] = c
    return a

def feret(m):
    """a mask's longest extent (its two furthest pixels apart)"""
    ys, xs = np.nonzero(m)
    if len(xs) < 2: return 0.0
    from scipy.spatial import ConvexHull
    pts = np.stack([xs, ys], 1).astype(float)
    try: h = pts[ConvexHull(pts).vertices]
    except Exception: h = pts
    d = h[:, None, :] - h[None, :, :]; return float(np.sqrt((d ** 2).sum(-1)).max()) + 1.0

CAN_LEN_TOL = 0.10   # the can's longest extent across a facing's frames, within this share of the longest
def can_check(Fs, fac):
    """the can (onehand3 critic: side on its pour read as a boy peeing; from behind the can stretched 40% and the stream ran
    into his back): on each pour frame the stream starts above the knees and only falls, and side on it starts 8+ px ahead of
    the body's outline at its height (the torso, hips and legs, without the arms); in each facing the can keeps its length"""
    out = []
    for i in CLIPS['can']['pour']:
        F = Fs[i]; tip = F.held['tip']; pts = water_path(tip, S.held_target('can', fac), fac)
        knee = min(v[1] for k, v in F.rig['J'].items() if k.startswith('knee'))
        rises = any(b[1] < a[1] - 1e-6 for a, b in zip(pts, pts[1:]))
        ok = tip[1] < knee and not rises
        det = f'frame {i}: the stream starts at y {tip[1]:.1f}, the knees at {knee:.1f}, and ' + ('rises' if rises else 'only falls')
        if F.side:
            bm = S.body_mask(F); y0 = int(round(tip[1])); xs = np.nonzero(bm[max(0, y0 - 4):y0 + 5].any(0))[0]
            ahead = float(xs.min() - tip[0]) if fac == 'W' else float(tip[0] - xs.max())
            ok = ok and ahead >= 8.0; det += f'; it starts {ahead:.1f} px ahead of the body (want 8+)'
        out.append(('can-stream', 'PASS' if ok else 'FAIL', det))
        # (onehand3b, every facing: the stream never crosses the body or a leg: its path, 2 px wide, over none of the figure's own
        # pixels, the tool's aside)
        fig = np.zeros((H, W), bool)
        for p in F.parts:
            if p.name not in S.TOOL_PARTS: fig |= p.mask
        from scipy import ndimage as ndi
        fig = ndi.binary_dilation(fig, iterations=1)   # (its outline too)
        hit = 0
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            for q in np.linspace(0, 1, 6):
                x_, y_ = int(round(xa + (xb - xa) * q)), int(round(ya + (yb - ya) * q))
                for dx in (-1, 0):
                    if 0 <= y_ < H and 0 <= x_ + dx < W and fig[y_, x_ + dx]: hit += 1
        out.append(('can-stream-clear', 'PASS' if not hit else 'FAIL', f'frame {i}: the stream crosses ' + (f'the figure at {hit} points' if hit else 'none of the body, legs or arms')))
    L = []
    for F in Fs:
        m = np.zeros((H, W), bool)
        for p in F.parts:
            if p.name in S.TOOL_PARTS: m |= p.mask
        L.append(feret(m))
    sp = (max(L) - min(L)) / max(L)
    out.append(('can-length', 'PASS' if sp <= CAN_LEN_TOL else 'FAIL',
                'its longest extent ' + ', '.join(f'{v:.1f}' for v in L) + f' px: within {100 * sp:.0f}% (want {100 * CAN_LEN_TOL:.0f}% or less)'))
    return out

POND = ((74, 118, 150), (52, 88, 118), (26, 30, 40))   # the rod's water square, for judging: its surface, its shade, its edge
def line_layer(tip, target):
    """the judge's stand-in for the engine's fishing line and bobber (the engine draws the real ones from `tip`): a 1 px pale line
    sagging a little from the rod's tip to the water, a red and white float where it lands"""
    g = Image.new('RGBA', (TW, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    (x0, y0), (x1, y1) = (tip[0] + TOX, tip[1]), (target[0] + TOX, target[1])
    pts = [(x0 + (x1 - x0) * q, y0 + (y1 - y0) * q + 3.0 * math.sin(math.pi * q)) for q in (k / 16.0 for k in range(17))]
    d.line(pts, fill=(232, 232, 226, 255), width=1)
    d.rectangle((x1 - 1, y1 - 2, x1, y1 - 1), fill=(230, 60, 50, 255)); d.rectangle((x1 - 1, y1, x1, y1), fill=(244, 244, 240, 255))
    return g

def stage(fac, back, body, front, jolt=0, kind='axe', water=None, line=None):
    """a tool frame as the game stacks it over its target (PIPELINE 10.6): back part, body, target, front part (facing S and
    side on the front part lands on the target, drawn after it); facing N the target is on the square beyond, behind it all"""
    st, sz = (stump_layer(fac, jolt) if kind == 'axe' else rock_layer(fac, jolt) if kind == 'pick' else
              pond_layer(fac) if kind == 'rod' else held_target_layer(kind, fac, jolt)), (TW, H)
    if kind == 'rod':   # (the judge sees the rod as the game draws it: its iron five swapped for the bamboo rod's ramp)
        back, front = rod_level(back), rod_level(front)
    if line:   # (the rod's line: over everything but the near figure facing S and side on; from behind it goes out beyond him)
        out = stack(st, *([line_layer(*line)] if fac == 'N' else []), back, body, front, size=sz)
        if fac != 'N': out.alpha_composite(line_layer(*line))
        return out
    if fac == 'N':   # (from behind the stream falls to the square beyond: behind the body)
        return stack(st, back, body, front, *([water_layer(*water, fac='N')] if water else []), size=sz)
    out = stack(back, body, st, front, size=sz)
    if water: out.alpha_composite(water_layer(*water, fac=fac))
    return out

def layer_sheet(frames_layers, title, picks, k=2, cols=None):
    """how a tool frame splits: per picked frame, rows back part, body layer, front part, and the three over the target;
    columns S W N E (the parts on a checker, so what is empty shows), the tool frame's columns cols (x0, x1)"""
    rows = [(i, j) for i in picks for j in range(4)]; top = 14; x0, x1 = cols or (0, TW); w = x1 - x0
    out = Image.new('RGBA', (4 * w * k, top + len(rows) * H * k), BG)
    chk = Image.new('RGBA', (TW, H)); cd = ImageDraw.Draw(chk)
    for y in range(0, H, 8):
        for x in range(0, TW, 8): cd.rectangle((x, y, x + 7, y + 7), fill=(96, 92, 70, 255) if (x + y) // 8 % 2 else (70, 66, 46, 255))
    for c, fac in enumerate(FACINGS):
        label(out, fac, (c * w * k + 4, 2))
        for r, (i, j) in enumerate(rows):
            back, body, front, staged = frames_layers[fac][i]
            im = stack(chk, (back, body, front, staged)[j], size=(TW, H)).crop((x0, 0, x1, H))
            out.alpha_composite(im.resize((w * k, H * k), Image.NEAREST), (c * w * k, top + r * H * k))
            if c == 0: label(out, f'{i} {("back part", "body layer", "front part", "stacked on the target")[j]}', (4, top + r * H * k + 3))
    label(out, title, (4 * w * k - 6 * len(title) - 4, 2))
    return out

# the rig's sheets for a tool clip (as judge_style2.py's for the style sample, now in all four facings): every frame round the
# body's frame (the window of the tool frame), at 3x
INK, DARK = (226, 220, 204, 255), (24, 22, 26, 255)
def titled(im, text, h=14):
    out = Image.new('RGBA', (im.width, im.height + h), DARK); out.alpha_composite(im, (0, h)); label(out, text, (3, 1), INK); return out

def hrow(ims, gap=4):
    out = Image.new('RGBA', (sum(i.width for i in ims) + gap * (len(ims) - 1), max(i.height for i in ims)), BG); x = 0
    for i in ims: out.alpha_composite(i, (x, 0)); x += i.width + gap
    return out

def vstack(ims, gap=6):
    out = Image.new('RGBA', (max(i.width for i in ims), sum(i.height for i in ims) + gap * (len(ims) - 1)), BG); y = 0
    for i in ims: out.alpha_composite(i, (0, y)); y += i.height + gap
    return out

WIN = (TOX, 12, TOX + W, 148)   # the body's frame in a staged tool frame, from over the tool's head to under the S stump
def window(staged, k=3, dim=False):
    g = Image.new('RGBA', (TW, H), BG); g.alpha_composite(staged); g = g.crop(WIN)
    if dim:
        a = np.array(g).astype(float); a[..., :3] = a[..., :3] * 0.55 + np.array(BG[:3]) * 0.45; g = Image.fromarray(a.astype(np.uint8), 'RGBA')
    return g.resize((g.width * k, g.height * k), Image.NEAREST)

def arms_sheet(figs, lay4, title, k=3):
    """every frame in every facing round the arms, each labelled with the arm check per arm (side on the near and far arm,
    front and back L and R, the character's left and right): one connected limb, never through the head or body, outlined
    over it"""
    rows = []
    for fac in FACINGS:
        tiles = []
        for i, (F, im) in enumerate(figs[fac]):
            v = '  '.join(f'{lb} {"ok" if ok == "PASS" else "FAIL"}' for lb, ok, _ in S.arm_check(F, im))
            tiles.append(titled(window(lay4[fac][i][3], k), f'{i} {v}'))
        rows.append(titled(hrow(tiles), f'{title} {fac}: the arm check per arm, every frame', 16))
    return vstack(rows, 8)

def skeleton_sheet(figs, lay4, body, c, title, k=3):
    """the rig over every frame in every facing: the bones as lines (orange the near (side) or screen-left (front) limbs, blue the
    far or screen-right, white the spine and neck), the joints as dots, the grips as green rings, a planted foot's ground point
    as a red bar; each row labelled with the rig check's verdict for that facing"""
    NEAR, FAR, MID, JNT, GRIP, GND = (255, 168, 40, 255), (80, 176, 255, 255), (244, 244, 244, 255), (20, 18, 22, 255), (90, 230, 110, 255), (240, 60, 50, 255)
    rows = []
    for fac in FACINGS:
        tiles = []
        for i, (F, im) in enumerate(figs[fac]):
            g = window(lay4[fac][i][3], k, dim=True); d = ImageDraw.Draw(g)
            R = F.rig; Jn = R['J']; side = R['view'] == 'side'
            sx = lambda x: (W - x) if (side and F.mir) else x
            P = lambda q: (sx(Jn[q][0]) * k, (Jn[q][1] - WIN[1]) * k)
            near = ('n', 'f') if side else ('L', 'R')
            for nm, a_, b_, _ in S.rig_bones(R['view']):
                if a_ in Jn and b_ in Jn:
                    w = nm.split('_')[-1]; d.line([P(a_), P(b_)], fill=MID if w == nm else (NEAR if w == near[0] else FAR), width=2)
            for q in Jn:
                if q.startswith(('gnd_', 'heel_', 'toe_')): continue
                x, y = P(q); d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=JNT, outline=MID if '_' not in q else NEAR if q.endswith(near[0]) else FAR, width=1)
            for w, gp in R['grip'].items():
                x, y = sx(gp[0]) * k, (gp[1] - WIN[1]) * k; d.ellipse((x - 5, y - 5, x + 5, y + 5), outline=GRIP, width=2)
            for w, pose in R['contact'].items():
                if not pose: continue
                for q in ((['heel_' + w] if pose in ('heel', 'flat') else []) + (['toe_' + w] if pose in ('toe', 'flat') else []) if side else ['gnd_' + w]):
                    if q in Jn: x, y = P(q); d.line([(x - 6, y + 4), (x + 6, y + 4)], fill=GND, width=2)
            tiles.append(titled(g, f'{i} {S.AXE_NAMES[i]}' if c == 'axe' else str(i)))
        bad = [lb for lb, v, _ in S.rig_check([f for f, _ in figs[fac]], [m for _, m in figs[fac]], body, c, fac) if v == 'FAIL']
        rows.append(titled(hrow(tiles), f'{title} {fac}: rig check ' + ('PASS (bones in 3D, limits, grips, feet, jumps)' if not bad else 'FAIL ' + ', '.join(bad)), 16))
    key = titled(Image.new('RGBA', (rows[0].width, 2), BG), 'orange: the near (side) or screen-left (front) limbs; blue: the far or screen-right; white: spine and neck; '
                 'dots: joints; green rings: the grips; red bars: a planted foot', 16)
    return vstack([key] + rows, 8)

def rod_path_sheet(figs_by_body, lays_by_body, k=3):
    """the rod's path (rod3 critic: it traced the reel under the axe's labels): frame 0 staged with the other frames' rods faint
    over it, and the rod's TIP per frame (numbered, where the line leaves it) joined in order, in every facing"""
    S.HEAD[0] = 'rod'; rows = []
    for body, figs in figs_by_body.items():
        panels = []
        for fac in FACINGS:
            Fs = [f for f, _ in figs[fac]]
            base = Image.new('RGBA', (TW, H), BG); base.alpha_composite(lays_by_body[body][fac][0][3])
            for F in Fs[1:]:
                ax = np.array(S.bolden(X2.render([p for p in F.parts if p.name in S.TOOL_PARTS], [], [], bold=True))); ax[..., 3] = (ax[..., 3] * 0.45).astype(np.uint8)
                base.alpha_composite(Image.fromarray(ax, 'RGBA'), (TOX, 0))
            big = base.crop(WIN).resize(((WIN[2] - WIN[0]) * k, (WIN[3] - WIN[1]) * k), Image.NEAREST); d = ImageDraw.Draw(big)
            tips = [tool_points(F, '')['tip'] for F in Fs]
            pts = [((x - WIN[0] + TOX) * k, (y - WIN[1]) * k) for x, y in tips]
            d.line(pts, fill=(255, 196, 40, 255), width=3); placed = []
            for i, (X0, Y0) in enumerate(pts):
                X_, Y_ = X0, Y0
                while any(math.hypot(X_ - a_, Y_ - b_) < 17 for a_, b_ in placed): X_ += 18
                if X_ != X0: d.line([(X0, Y0), (X_ - 8, Y_)], fill=(255, 196, 40, 255), width=1)
                placed.append((X_, Y_))
                d.ellipse((X_ - 8, Y_ - 8, X_ + 8, Y_ + 8), fill=DARK, outline=(255, 196, 40, 255), width=2); d.text((X_ - 3, Y_ - 6), str(i), fill=INK)
            panels.append(titled(big, f'{fac}: the rod tip, frame by frame', 16))
        rows.append(titled(hrow(panels, 10), f'base {body} rod: the rod TIP\'s path (where the line leaves it), frame by frame, in every facing', 16))
    return vstack(rows, 10)

def held_path_sheet(figs_by_body, lays_by_body, c, lab, k=3):
    """a held tool's path over its clip in every facing (onehand3 critic: a tool-path picture per clip, as the axe's): frame 0
    staged with the other frames' tools faint over it, and the tool's tip per frame (numbered) joined in order"""
    rows = []
    for body, figs in figs_by_body.items():
        panels = []
        for fac in FACINGS:
            Fs = [f for f, _ in figs[fac]]
            base = Image.new('RGBA', (TW, H), BG); base.alpha_composite(lays_by_body[body][fac][0][3])
            for F in Fs[1:]:
                ax = np.array(S.bolden(X2.render([p for p in F.parts if p.name in S.TOOL_PARTS], [], [], bold=True))); ax[..., 3] = (ax[..., 3] * 0.45).astype(np.uint8)
                base.alpha_composite(Image.fromarray(ax, 'RGBA'), (TOX, 0))
            big = base.crop(WIN).resize(((WIN[2] - WIN[0]) * k, (WIN[3] - WIN[1]) * k), Image.NEAREST); d = ImageDraw.Draw(big)
            pts = [((F.held['tip'][0] - WIN[0] + TOX) * k, (F.held['tip'][1] - WIN[1]) * k) for F in Fs]
            d.line(pts, fill=(255, 196, 40, 255), width=3)
            for i, (X_, Y_) in enumerate(pts):
                d.ellipse((X_ - 8, Y_ - 8, X_ + 8, Y_ + 8), fill=DARK, outline=(255, 196, 40, 255), width=2); d.text((X_ - 3, Y_ - 6), str(i), fill=INK)
            panels.append(titled(big, f'{fac}', 16))
        rows.append(titled(hrow(panels, 10), f'base {body} {lab}: the tip\'s path, frame by frame, in every facing', 16))
    return vstack(rows, 10)

def path_sheet(figs_by_body, lays_by_body, c, k=3):
    """the axe head's path over the swing in every facing: frame 0 over its target with the other frames' axes faint (over
    the body even where it hides them, so facing N shows where the head goes behind the head), the
    head's middle per frame (numbered) and its path between them (the grip moving straight, the haft turning the short way,
    as the smear sweeps), so the arc reads as one up the front and back down it, in all four facings"""
    S.HEAD[0] = c   # (the swing's own frames: the pick's, the hoe's)
    rows = []
    for body, figs in figs_by_body.items():
        panels = []
        for fac in FACINGS:
            Fs = [f for f, _ in figs[fac]]; n = len(Fs)
            base = Image.new('RGBA', (TW, H), BG); base.alpha_composite(lays_by_body[body][fac][0][3])
            for F in Fs[1:]:
                ax = np.array(S.bolden(X2.render([p for p in F.parts if p.name in S.TOOL_PARTS], [], [], bold=True))); ax[..., 3] = (ax[..., 3] * 0.45).astype(np.uint8)
                base.alpha_composite(Image.fromarray(ax, 'RGBA'), (TOX, 0))
            def head(F, g, a):
                d_ = (math.cos(a), math.sin(a))
                if F.side: hx_, hy_ = S.axe_head_c(g, d_); return F.X(hx_), hy_
                return S.axe_front_shape(F.afront, g, d_)['hc']
            poses = [S.axe_pose(S.axe_frame(fac, i)) for i in range(n)]
            cen = []
            for F, (g_, d_) in zip(Fs, poses):   # (a head hidden behind the body, as the hoe's blade from behind: where it would be)
                hm = [p for p in F.parts if p.name == 'axehead'][0].mask; ys, xs = np.nonzero(hm)
                cen.append((xs.mean() + 0.5, ys.mean() + 0.5) if len(xs) else tuple(head(F, g_, math.atan2(d_[1], d_[0]))))
            ang = [math.atan2(d_[1], d_[0]) for _, d_ in poses]
            steps = [((math.degrees(ang[(i + 1) % n] - ang[i]) + 180.0) % 360.0) - 180.0 for i in range(n)]
            curve = []
            for i in range(n):
                j = (i + 1) % n; (g0, _), (g1, _) = poses[i], poses[j]; da = math.radians(steps[i])
                h0 = head(Fs[i], g0, ang[i]); h1 = head(Fs[j], g1, ang[i] + da)
                e0 = (cen[i][0] - h0[0], cen[i][1] - h0[1]); e1 = (cen[j][0] - h1[0], cen[j][1] - h1[1])
                for q in range(16):
                    f = q / 16.0; g = (g0[0] + (g1[0] - g0[0]) * f, g0[1] + (g1[1] - g0[1]) * f); a = ang[i] + da * f
                    pa, pb = head(Fs[i], g, a), head(Fs[j], g, a)   # (the in-between in each frame's view of the body, blended)
                    x = pa[0] * (1 - f) + pb[0] * f + e0[0] * (1 - f) + e1[0] * f; y = pa[1] * (1 - f) + pb[1] * f + e0[1] * (1 - f) + e1[1] * f
                    curve.append(((x - WIN[0] + TOX) * k, (y - WIN[1]) * k))
            big = base.crop(WIN).resize(((WIN[2] - WIN[0]) * k, (WIN[3] - WIN[1]) * k), Image.NEAREST); d = ImageDraw.Draw(big)
            if fac == 'N' and c == 'hoe':   # (hoe4 critic: from behind the target is hidden by the body: outlined over it, so the bite
                # can be checked against it)
                tx, ty = S.axe_target('N', c); X0, Y0 = (tx - WIN[0] + TOX) * k, (ty - WIN[1]) * k
                d.ellipse((X0 - 13 * k, Y0 - 5 * k, X0 + 13 * k, Y0 + 5 * k), outline=(120, 220, 255, 255), width=2)
                d.text((X0 + 13 * k + 4, Y0 - 6), 'target', fill=(120, 220, 255, 255))
            d.line(curve + [curve[0]], fill=(255, 196, 40, 255), width=3)
            placed = []
            for i, (x, y) in enumerate(cen):   # a label that would cover another's is moved aside, with a leader to its point
                X0, Y0 = (x - WIN[0] + TOX) * k, (y - WIN[1]) * k; X_, Y_ = X0, Y0
                while any(math.hypot(X_ - a_, Y_ - b_) < 17 for a_, b_ in placed): X_ += 18
                if X_ != X0: d.line([(X0, Y0), (X_ - 8, Y_)], fill=(255, 196, 40, 255), width=1)
                placed.append((X_, Y_))
                d.ellipse((X_ - 8, Y_ - 8, X_ + 8, Y_ + 8), fill=DARK, outline=(255, 196, 40, 255), width=2); d.text((X_ - 3, Y_ - 6), str(i), fill=INK)
            up_, dn = sum(v for v in steps if v > 0), -sum(v for v in steps if v < 0)
            panels.append(titled(big, f'{fac}: the haft turns {up_:.0f} up, {dn:.0f} down', 16))
        rows.append(titled(hrow(panels, 10), f'base {body} {c}: the head\'s path, up the front and back down it, in every facing', 16))
    return vstack(rows, 10)

def content_box(frames, pad=2):
    """the columns and rows any of the frames uses, padded: ((x0, x1), (y0, y1))"""
    xs, ys = [], []
    for fr in frames.values():
        for im in fr:
            al = np.array(im)[..., 3] > 0
            xs += list(np.nonzero(al.any(0))[0][[0, -1]]); ys += list(np.nonzero(al.any(1))[0][[0, -1]])
    w, h = frames['S'][0].size
    return (max(0, min(xs) - pad), min(w, max(xs) + 1 + pad)), (max(0, min(ys) - pad), min(h, max(ys) + 1 + pad))

def dye(im, to):
    """the character maker's skin dye on a frame: every skin-slot key (and hand, wrist, knee, shin, ankle; key set (b)) to the
    same step of the v2 ramp of the colour `to` (exact colour, as wdRamp2 does)"""
    a = np.array(im).copy(); R = HI.ramp2(to, 'skin')
    for n in ('skin', 'hand', 'wrist', 'knee', 'shin', 'ankle'):
        for src, dst in zip(HI.ramp2(SLOT[n], HI.kind2(n)), R):
            m = (a[..., 0] == src[0]) & (a[..., 1] == src[1]) & (a[..., 2] == src[2]) & (a[..., 3] > 0)
            a[m, :3] = dst
    return Image.fromarray(a, 'RGBA')

# ---------------------------------------------------------------- checks: style2x's, on the bodies, every clip and facing
def tool_frame_check(F, im, name):
    """a tool frame's layers: the body layer in the slot colours and inside the body's frame; the tool's parts in TOOL_PAL and
    the effects, nothing cut off (the tool at the body frame's edges, anything at the tool frame's)"""
    back, lay, front = tool_layers(F, im, neutral=F.frame[0] == 'strike'); out = audit(lay, name + ' body layer')
    if lay[FH:, :, 3].any(): out.append(f'{name}: the body layer reaches below its frame (row {FH})')
    for part, arr in (('back', back), ('front', front)):
        out += tool_audit(arr, f'{name} {part} part')
        al = arr[..., 3] > 0; solid = arr[..., 3] == 255
        if al[0].any() or al[-1].any() or al[:, 0].any() or al[:, -1].any(): out.append(f'{name} {part} part: runs off the tool frame (cut off)')
        edge = solid if F.side else al   # (side on the smear goes on past the body's frame; the art may not, nor front and back)
        if edge[:, TOX].any() or edge[:, TOX + W - 1].any():
            out.append(f'{name} {part} part: the tool cut off at the body frame\'s edge')
    return out

def sheet_check(c, ims, kind=None):
    """the files the game reads, against the frames as drawn: for each body, facing and frame of a tool clip, the body layer
    (its group's sheet), then the tool sheet's back and front cells, stacked as the game stacks them, give the frame back
    (within 2 of a step for the translucent smear), and pl2.json's depth names the parts that have art"""
    out = []; cl = CLIPS[c]; kind = kind or TOOL_KIND[c]
    pj = os.path.join(HD, 'pl2.json'); tab = json.load(open(pj)) if os.path.exists(pj) else {}
    for body in BODIES:
        pb, pt = os.path.join(HD, f'pl2_base_{cl["group"]}_{body}.png'), os.path.join(HD, f'pl2_tool_{kind}_{body}.png')
        if not (os.path.exists(pb) and os.path.exists(pt)):
            out.append(f'{c} {body}: no {os.path.basename(pb)} or {os.path.basename(pt)}'); continue
        bs, ts = Image.open(pb).convert('RGBA'), Image.open(pt).convert('RGBA')
        for k, fac in enumerate(FACINGS):
            P = tab.get('points', {}).get(body, {}).get(c, {}).get(fac, [])
            for i in range(cl['n']):
                cell = lambda part: ts.crop((i * TW + TOX, (part * 4 + k) * TH + TOY, i * TW + TOX + W, (part * 4 + k) * TH + TOY + H))
                back, front = cell(0), cell(1)
                lay = stack(bs.crop((i * W, (cl['row'] + k) * FH, (i + 1) * W, (cl['row'] + k + 1) * FH)))
                got = np.array(stack(back, lay, front)).astype(int); want = np.array(ims[body, fac, i]).astype(int)
                bad = int((np.abs(got - want).max(-1) > 2).sum())
                if bad: out.append(f'{c} {kind} {body} {fac}{i}: the layers stacked differ from the frame in {bad} px')
                d = depth_of(np.array(back), np.array(front))
                dj = (P[i].get('depths', {}).get(kind, P[i].get('depth')) if i < len(P) else None)
                if d != dj: out.append(f'{c} {body} {fac}{i}: pl2.json says depth {dj!r}, the parts say {d!r}')
                if not d: out.append(f'{c} {body} {fac}{i}: the tool is not drawn')
    return out

def check(clips=DRAWN, verbose=False):
    fails = 0; lines = []
    def rep(rows, tag, always=False):
        nonlocal fails
        for lb, v, det in rows:
            fails += v == 'FAIL'
            if v == 'FAIL' or verbose: lines.append(f'{v} {tag} {lb}: {det}')
        if always:
            bad = [lb for lb, v, _ in rows if v == 'FAIL']
            lines.append(f'rig {tag}: ' + ('PASS' if not bad else 'FAIL (' + ', '.join(bad) + ')'))
    def fail(msgs, what):
        nonlocal fails
        for m in msgs: lines.append(f'FAIL {what} {m}'); fails += 1
    tool_ims = {}
    for body in BODIES:
        outfit = 'base_' + body
        for c in clips:
            tool = CLIPS[c].get('tool')
            for kind in (kinds(c) if tool else [None]):
                if c == 'strike': S.WEAPON[0] = kind
                tg = f'{c} {kind}' if c == 'strike' else c
                for fac in FACINGS:
                    Fs, ims = [], []
                    for i in range(CLIPS[c]['n']):
                        F, im = frame(body, fac, c, i); Fs.append(F); ims.append(im)
                        rep(S.arm_check(F, im) + S.tool_check(F), f'{body} {tg} {fac}{i}')
                        if tool:
                            fail(tool_frame_check(F, im, f'{body} {tg} {fac}{i}'), 'tool layers')
                            if c == 'strike':   # (the game's frame: the weapon's parts over the one body layer)
                                b_, l_, f_ = tool_layers(F, im, neutral=True)
                                im = stack(Image.fromarray(b_[:, TOX:TOX + W], 'RGBA'), Image.fromarray(l_, 'RGBA'), Image.fromarray(f_[:, TOX:TOX + W], 'RGBA'))
                            tool_ims[c, kind, body, fac, i] = im
                        else: fail(audit(im, f'{body} {c} {fac}{i}'), 'colours')
                    if kind is None or kind == kinds(c)[0]: rep(S.rig_check(Fs, ims, body, c, fac), f'{body} {c} {fac}', always=True)
                    if c in S.GAITS: rep(S.limp_check(body, fac, outfit, None, c), f'{body} {c} {fac}')
                    if c in S.SWINGS: rep(S.swing_check(body, fac, outfit, None, kind=c) + (S.strike_check(body, fac, outfit, None, kind=c) if c != 'rod' else [])
                                          + S.silhouette_check(body, fac, outfit, None, kind=c), f'{body} {c} {fac}')
                    if c in S.SIL_PAIRS: rep(S.silhouette_check(body, fac, outfit, None, kind=c), f'{body} {tg} {fac}')
                    if (c in S.BODY_PAIRS or c in S.SWINGS) and (kind is None or kind == kinds(c)[0]):
                        rep(S.body_silhouette_check(body, fac, outfit, None, c), f'{body} {c} {fac}')
                    if c == 'can': rep(can_check(Fs, fac), f'{body} can {fac}')
            S.WEAPON[0] = 'club'
    # the hair drift (STANDARD 6, hair2x's drift line): the base is bald, so the hair is measured on the sample looks, every drawn
    # clip and facing, each frame against the clip's first at the same pitch, moved by the head's whole-pixel offset (expect 0)
    for name, body, outfit, hair in LOOKS:
        for c in clips:
            for fac in FACINGS:
                Fs = [S.build(body, fac, (c, i), outfit, hair) for i in range(CLIPS[c]['n'])]
                dr, bad = S.hair_drift(Fs, [S.draw(body, fac, (c, i), outfit, hair, F) for i, F in enumerate(Fs)])
                rep([('drift', 'PASS' if not dr else 'FAIL', f'{dr} px' + (' (frames ' + ', '.join(bad) + ')' if bad else ''))], f'hair {name} {c} {fac}')
    # the facing check: every drawn clip has all four facings and every frame, drawn (not blank), in its group's body sheet;
    # a tool clip's layers, from the files, stack back to the frames as drawn
    for body in BODIES:
        for c in clips:
            cl = CLIPS[c]; g = cl['group']
            p = os.path.join(HD, f'pl2_base_{body}.png' if g == 'move' else f'pl2_base_{g}_{body}.png')
            if not os.path.exists(p):
                fail([f'{os.path.basename(p)}: missing'], 'facings'); continue
            a = np.array(Image.open(p).convert('RGBA'))
            for k, fac in enumerate(FACINGS):
                for i in range(cl['n']):
                    if not a[(cl['row'] + k) * FH:(cl['row'] + k + 1) * FH, i * W:(i + 1) * W, 3].any():
                        fail([f'{os.path.basename(p)} {c} {fac}{i}: blank'], 'facings')
    for c in clips:
        if CLIPS[c].get('tool'):
            for kind in kinds(c):
                fail(sheet_check(c, {(b, f, i): v for (c_, k_, b, f, i), v in tool_ims.items() if c_ == c and k_ == kind}, kind), 'tool sheets')
    lines.append('checks (arms, tool clearance, limp, swing path, strike, silhouette, rig, colours, hair drift, facings, tool layers and sheets): '
                 + ('PASS' if not fails else f'FAIL ({fails})'))
    return fails, lines

# ---------------------------------------------------------------- the whole batch
LOOKS = [('m_tee_swept', 'm', 'tee_m', 'swept'), ('f_plaid_bob', 'f', 'plaid_f', 'bob'), ('f_crop_bob', 'f', 'crop_f', 'bob')]
def main():
    for d in (JUDGE, JUDGE_T, JUDGE_M, JUDGE_O, JUDGE_P, JUDGE_H, JUDGE_R): os.makedirs(d, exist_ok=True)
    import icons2x; icons2x.main(JUDGE_E, JUDGE_E0)   # (P1e: the 32 px icons, spr/hd/icon32_*, and their judge sheets, old/new against r1)
    tool_ramps()   # (the looks' tools in the game's tool colours too)
    step = {'walk': S.WALK_STEP, 'run': S.RUN_STEP, 'idle': 0.0}
    def judge(fr, c, who, title, lay=None, lab=None):
        cl = CLIPS[c]; lab = lab or c
        if cl.get('tool'):   # the tool frame's width, cropped to what the clip uses
            D = judge_dir(c); names = S.SWING_NAMES[c] if c in S.SWINGS else S.HELD_NAMES[c]
            (x0, x1), rows = content_box(fr); fr = {f: [im.crop((x0, 0, x1, H)) for im in v] for f, v in fr.items()}
            facing_sheet(fr, f'{title} {lab}', names=names).save(os.path.join(D, f'{who}_{lab}.png'))
            facing_gif(fr, os.path.join(D, f'{who}_{lab}.gif'), cl['ms'], rows=rows)
            picks = [cl['smear'][0], cl.get('hit', cl['smear'][0] + 2)] if cl.get('smear') else [0, cl['hit']]
            if lay: layer_sheet(lay, f'{title} {lab}: the parts', picks, cols=(x0, x1)).save(os.path.join(D, f'{who}_{lab}_parts.png'))
        else:
            D = judge_dir(c)
            facing_sheet(fr, f'{title} {c}').save(os.path.join(D, f'{who}_{c}.png'))
            facing_gif(fr, os.path.join(D, f'{who}_{c}.gif'), cl['ms'][0] if c in step and c != 'idle' else cl['ms'], step.get(c, 0.0))
    for name, body, outfit, hair in LOOKS:   # the sample looks first, in style2x's own colours (setup() switches to the slots)
        for c in DRAWN:
            cl = CLIPS[c]
            if cl.get('tool'):
                for kind in kinds(c):
                    if c == 'strike': S.WEAPON[0] = kind
                    fr = {}
                    for f in FACINGS:
                        fr[f] = []
                        for i in range(cl['n']):
                            F = S.build(body, f, (c, i), outfit, hair)
                            wat = (F.held['tip'], S.held_target(c, f)) if c == 'can' and i in cl.get('pour', []) else None
                            ln = (tool_points(F, '')['tip'], rod_water(f)) if c == 'rod' and i >= 5 else None
                            fr[f].append(stage(f, *tool_layers(F, S.draw(body, f, (c, i), outfit, hair, F), neutral=c == 'strike'), jolt=1 if i in cl.get('jolt', []) else 0, kind=c, water=wat, line=ln))
                    judge(fr, c, 'look_' + name, name, lab=c if c != 'strike' else f'{c}_{kind}')
                S.WEAPON[0] = 'club'
                continue
            else:
                fr = {f: [] for f in FACINGS}
                for f in FACINGS:
                    for i in range(cl['n']):
                        F = S.build(body, f, (c, i), outfit, hair); fr[f].append(crop(seated(F, S.draw(body, f, (c, i), outfit, hair, F))))
            judge(fr, c, 'look_' + name, name)
    setup()
    points, lays, figs = {}, {}, {}
    for body in BODIES:
        sheet, pts = build_body(body)
        sheet.save(os.path.join(HD, f'pl2_base_{body}.png'), optimize=True)
        print('wrote', f'spr/hd/pl2_base_{body}.png')
        for c in DRAWN:
            cl = CLIPS[c]
            if not cl.get('tool'): continue
            bs, ts, pts[c], lays[body, c], figs[body, c] = build_tool(body, c)
            bs.save(os.path.join(HD, f'pl2_base_{cl["group"]}_{body}.png'), optimize=True)
            for kind, t in ts.items():
                t.save(os.path.join(HD, f'pl2_tool_{kind}_{body}.png'), optimize=True)
                print('wrote', f'spr/hd/pl2_base_{cl["group"]}_{body}.png', f'spr/hd/pl2_tool_{kind}_{body}.png')
        points[body] = pts
    json.dump(table(points), open(os.path.join(HD, 'pl2.json'), 'w'), separators=(',', ':'))
    print('wrote spr/hd/pl2.json')
    # judge sheets and GIFs: the bodies as the game gets them (a tool clip's parts stacked over its target)
    for c in DRAWN:
        cl = CLIPS[c]
        for body in BODIES:
            if cl.get('tool'):
                D = judge_dir(c)
                for kind in kinds(c):
                    if c == 'strike': S.WEAPON[0] = kind
                    lab = c if c != 'strike' else f'{c}_{kind}'
                    L = {f: v for f, v in ((f, lays[body, c][kind][f]) for f in FACINGS)}
                    judge({f: [t[3] for t in L[f]] for f in FACINGS}, c, f'base_{body}', f'base {body}', lay=L, lab=lab)
                    arms_sheet(figs[body, c][kind], L, f'base {body} {lab}').save(os.path.join(D, f'arms_{body}_{lab}_3x.png'))
                    if kind == kinds(c)[0]:
                        skeleton_sheet(figs[body, c][kind], L, body, c, f'base {body} {c}').save(os.path.join(D, f'skeleton_{body}_{c}_3x.png'))
                S.WEAPON[0] = 'club'
            else:
                FI = {f: [frame(body, f, c, i) for i in range(cl['n'])] for f in FACINGS}
                judge({f: [crop(seated(F, im)) for F, im in FI[f]] for f in FACINGS}, c, f'base_{body}', f'base {body}')
                if c in S.POSES:   # the rig's sheets for the new moves too (the frame set in a tool frame's room, as the axe's)
                    def room(im):
                        r = Image.new('RGBA', (TW, H), (0, 0, 0, 0)); r.alpha_composite(im, (TOX, 0)); return r
                    L = {f: [(None, None, None, room(im)) for _, im in FI[f]] for f in FACINGS}
                    arms_sheet(FI, L, f'base {body} {c}').save(os.path.join(JUDGE_M, f'arms_{body}_{c}_3x.png'))
                    skeleton_sheet(FI, L, body, c, f'base {body} {c}').save(os.path.join(JUDGE_M, f'skeleton_{body}_{c}_3x.png'))
        if c == 'rod':
            rod_path_sheet({b: figs[b, c][c] for b in BODIES}, {b: lays[b, c][c] for b in BODIES}).save(os.path.join(judge_dir(c), f'{c}_path_3x.png'))
        elif c in S.SWINGS:
            path_sheet({b: figs[b, c][c] for b in BODIES}, {b: lays[b, c][c] for b in BODIES}, c).save(os.path.join(judge_dir(c), f'{c}_path_3x.png'))
        elif c in ('can', 'strike'):
            for kind in kinds(c):
                if c == 'strike': S.WEAPON[0] = kind
                lab = c if c != 'strike' else f'{c}_{kind}'
                held_path_sheet({b: figs[b, c][kind] for b in BODIES}, {b: lays[b, c][kind] for b in BODIES}, c, lab).save(os.path.join(judge_dir(c), f'{lab}_path_3x.png'))
            S.WEAPON[0] = 'club'
    old_new('axe', JUDGE_T0, JUDGE_T, facs=FACINGS)
    for c in S.MOVES: old_new(c, JUDGE_M0, JUDGE_M, facs=FACINGS)
    for c in ('can', 'strike'):
        for kind in kinds(c): old_new(c, JUDGE_O0, JUDGE_O, facs=FACINGS, lab=c if c != 'strike' else f'{c}_{kind}')
    old_new('pick', JUDGE_P0, JUDGE_P, facs=FACINGS); old_new('hoe', JUDGE_H0, JUDGE_H, facs=FACINGS); old_new('rod', JUDGE_R0, JUDGE_R, facs=FACINGS)
    print('wrote', JUDGE, JUDGE_T, JUDGE_M)

def seated(F, im):
    """a sit frame with a seat put under it for the judge (the engine draws the real one): a plank at the hips' bottom over
    the seat's span (the rig's seat), on two legs to the ground, behind the figure"""
    if not F.rig.get('seat'): return im
    x0, x1 = sorted(F.rig['seat']); y0 = int(round(F.rig['J']['pelvis'][1])) + 3
    if not F.side: x0, x1 = x0 - 5, x1 + 5   # (move3: facing S and N a bench wider than the lap, so the seat shows beside it)
    a = np.zeros((im.height, im.width, 4), np.uint8); wood, dark, line = (122, 84, 52, 255), (84, 56, 34, 255), (40, 26, 16, 255)
    a[y0:y0 + 4, x0:x1 + 1] = wood; a[y0 + 3, x0:x1 + 1] = dark
    for lx in (x0 + 1, x1 - 2): a[y0 + 4:121, lx:lx + 2] = dark
    m = a[..., 3] > 0; ring = np.zeros_like(m)
    ring[1:] |= m[:-1]; ring[:-1] |= m[1:]; ring[:, 1:] |= m[:, :-1]; ring[:, :-1] |= m[:, 1:]
    a[ring & ~m] = line
    out = Image.fromarray(a, 'RGBA'); out.alpha_composite(im); return out

def old_new(c='axe', old=os.path.join(HERE, 'judge', 'pl2_p1b2'), D=None, facs=('S', 'N'), lab=None):
    """the round before (the old judge folder's sheets) against now, per base body and look, side by side per facing (the
    axe: S and N, P1 b2r and b3; the moves: all four, P1c move2). Reads the two folders' .png sheets (columns S W N E, a row
    per frame)"""
    D = D or JUDGE_T; n = len(S.AXE) if c == 'axe' else CLIPS[c]['n']; lab = lab or c
    names = S.AXE_NAMES if c == 'axe' else S.HELD_NAMES[c] if c in S.HELD_NAMES else [''] * n
    def cols(path):
        im = Image.open(path).convert('RGBA'); w = im.width // 4; fh = (im.height - 14) // n
        return {f: [im.crop((j * w, 14 + i * fh, (j + 1) * w, 14 + (i + 1) * fh)) for i in range(n)] for j, f in enumerate(FACINGS)}, w, fh
    for fn in sorted(os.listdir(D)):
        if not (fn.endswith(f'_{lab}.png') and fn.startswith(('base_', 'look_'))) or not os.path.exists(os.path.join(old, fn)): continue
        o, wo, ho = cols(os.path.join(old, fn)); nw, wn, hn = cols(os.path.join(D, fn))
        cw, rh, top, gap = max(wo, wn), max(ho, hn), 30, 6
        heads = [p for f in facs for p in ((f + ' before', o[f]), (f + ' now', nw[f]))]
        out = Image.new('RGBA', (len(heads) * cw + (len(heads) - 1) * gap + 8 * (len(facs) - 1), top + n * rh), DARK); d = ImageDraw.Draw(out)
        for j, (h, fr) in enumerate(heads):
            x = j * (cw + gap) + 8 * (j // 2); d.text((x + 4, 16), h, fill=INK)
            for i, t in enumerate(fr):
                cell = Image.new('RGBA', (cw, rh), BG); cell.alpha_composite(t, ((cw - t.width) // 2, 0)); out.alpha_composite(cell, (x, top + i * rh))
        for i, nm in enumerate(names): d.text((4, top + i * rh + 3), f'{i} {nm}'.strip(), fill=INK)
        d.text((4, 2), f'{fn[:-4].replace("_", " ")}: the round before ({os.path.basename(old)}) against now, facing {" and ".join(facs) if len(facs) == 2 else ", ".join(facs)}, 2x', fill=INK)
        out.save(os.path.join(D, 'old_new_' + fn))

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'check':
        setup(); n, lines = check(verbose='-v' in sys.argv); print('\n'.join(lines)); sys.exit(1 if n else 0)
    main()
