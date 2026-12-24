#!/usr/bin/env python3
"""people_t.py: the rest of the town's men on the reset's body, one careful round each (P3, breadth; artist B).

    python3 -I people_t.py check [who,who]            grids, edges, soles, outlines apart, the walks, the sheets in the game
    python3 -I people_t.py gaps [sheet.png ...]       no see-through row between a head and a belt, in any frame (all of spr/v3/people by default)
    python3 -I people_t.py review <folder> [who,who]  the critic's folder for a group (brief.txt included)
    python3 -I people_t.py install [who,who]          spr/v3/people/<id>.png and <id>_black.png (rows: walk N W S E, idle N W S E, sit N W S E)

Grids: people_t_g.py. Colours are named ramps in people_m's slots; mourning names other ramps for the same px. The rig (how a leg and an arm go
through the eight steps, where a planted foot is on the ground) is one table for everybody; each man's body, head, hat, sleeves,
hands, legs and boots are his own, and so are his stride, his bob and his roll (GAIT)."""
import os
import sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core as C
import people_m as P
import people_m3_g as G
import people_m_w as W
import people_t_g as D
from people_m_g import R

T, mix = C.T, C.mix
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', '..', 'spr', 'v3', 'people')
FW, FH, SOLE, GROUND = 48, 64, 61, 3
WHO = ['gideon', 'abel', 'otto', 'dunn', 'ezra', 'wes', 'tobias', 'bram', 'corwin', 'finn', 'lyle', 'quinn', 'hob', 'moss']
IN_GAME = WHO[:12]                                            # whose sheets are in the game; the others wait for the critics

# ---- colours --------------------------------------------------------------------------------------------------------
r4 = lambda f, n, k=(1, 2, 3, 4): [T(f, n, i) for i in k]
B1, B2, B3, B4 = r4('cloth', 'black')
P.RAMPS.update({
    # Gideon: dark-skinned, black hair cropped close, a saddle-leather apron over a soot-brown shirt, a red neckcloth
    'skin.deep': [T('skin', 'brown', 1), mix(T('skin', 'brown', 2), T('skin', 'deep', 3), 0.4), mix(T('skin', 'brown', 3), T('skin', 'deep', 4), 0.4), mix(T('skin', 'brown', 4), T('skin', 'brown', 3), 0.3)],
    'hair.black': [mix(T('hair', 'black', 1), '#0c0810', 0.35), T('hair', 'black', 1), T('hair', 'black', 2), T('hair', 'black', 3), T('hair', 'black', 4)],
    'beard.black': [mix(T('hair', 'black', 1), '#0c0810', 0.2), T('hair', 'black', 2)],
    'shirt.soot': [mix(T('cloth', 'brown', 1), B1, 0.55), mix(T('cloth', 'brown', 2), B2, 0.5), mix(T('cloth', 'brown', 3), B3, 0.5), mix(T('cloth', 'brown', 4), B4, 0.45)],
    'leather.saddle': [mix(T('cloth', 'ochre', 1), T('cloth', 'brown', 1), 0.5), mix(T('cloth', 'ochre', 2), T('metal', 'rust', 3), 0.5), mix(T('cloth', 'ochre', 3), T('metal', 'rust', 4), 0.5), mix(T('cloth', 'ochre', 4), T('cloth', 'tan', 4), 0.45)],
    'trousers.soot': [B1, mix(B2, T('cloth', 'navy', 2), 0.3), mix(B3, T('cloth', 'navy', 3), 0.3), mix(B4, T('cloth', 'grey', 2), 0.4)],
    'wood.haft': [T('wood', 'mid', 1), T('wood', 'mid', 2), T('wood', 'mid', 3), T('wood', 'mid', 4), T('wood', 'light', 4)],
    # Abel: a cream cap and apron white with flour, oat sleeves, cornflower trousers and garters
    'cap.cream': [T('cloth', 'tan', 1), T('cloth', 'tan', 3), mix(T('cloth', 'tan', 4), T('cloth', 'tan', 3), 0.3), mix(T('cloth', 'tan', 5), T('cloth', 'tan', 4), 0.35), mix(T('cloth', 'white', 4), T('cloth', 'tan', 5), 0.3)],
    'apron.flour': [mix(T('cloth', 'tan', 2), T('cloth', 'grey', 2), 0.45), mix(T('cloth', 'tan', 4), T('cloth', 'white', 2), 0.55), mix(T('cloth', 'white', 4), T('cloth', 'tan', 5), 0.25), T('cloth', 'white', 5)],
    'shirt.oat': [mix(T('cloth', 'tan', 1), T('cloth', 'brown', 2), 0.3), mix(T('cloth', 'tan', 1), T('cloth', 'tan', 2), 0.5), mix(T('cloth', 'tan', 2), T('cloth', 'tan', 3), 0.6), T('cloth', 'tan', 4)],
    'sacking': [T('cloth', 'tan', 1), mix(T('cloth', 'tan', 2), T('cloth', 'tan', 3), 0.5), mix(T('cloth', 'tan', 4), T('cloth', 'white', 2), 0.35), mix(T('cloth', 'tan', 5), T('cloth', 'white', 4), 0.3)],
    'cornflower': [T('cloth', 'denim', 1), T('cloth', 'denim', 2), T('cloth', 'denim', 3), T('cloth', 'denim', 4)],
    'stripe.blue': [T('cloth', 'denim', 1), T('cloth', 'denim', 3), T('cloth', 'denim', 4)],
    'boots.floured': [mix(a, T('cloth', 'white', 2), 0.22) for a in P.RAMPS['boots.brown']],
    # Otto: weathered, white-haired, everything knitted in mustard, sea-green rubber boots, a wicker creel
    'skin.ruddy': [mix(T('skin', 'light', 1), T('cloth', 'red', 2), 0.15), mix(T('skin', 'light', 2), T('cloth', 'red', 4), 0.15), mix(T('skin', 'light', 3), T('skin', 'medium', 4), 0.3), T('skin', 'light', 4)],
    'hair.white': [mix(T('hair', 'white', 1), T('hair', 'grey', 1), 0.5), mix(T('hair', 'white', 1), T('hair', 'white', 2), 0.35), mix(T('hair', 'white', 2), T('hair', 'white', 3), 0.5), T('hair', 'white', 4), T('hair', 'white', 5)],
    'knit.mustard': [T('cloth', 'mustard', 1), T('cloth', 'mustard', 2), T('cloth', 'mustard', 3), T('cloth', 'mustard', 4)],
    'cap.mustard': [mix(T('cloth', 'mustard', 1), T('cloth', 'brown', 1), 0.4), T('cloth', 'mustard', 2), T('cloth', 'mustard', 3), T('cloth', 'mustard', 4), T('cloth', 'mustard', 5)],
    'rubber.sea': [mix(T('cloth', 'teal', 1), B1, 0.35), mix(T('cloth', 'teal', 2), B2, 0.25), T('cloth', 'teal', 3), mix(T('cloth', 'teal', 4), T('cloth', 'teal', 5), 0.4)],
    'trousers.navy': [mix(T('cloth', 'navy', 1), B1, 0.4), T('cloth', 'navy', 2), T('cloth', 'navy', 3), T('cloth', 'navy', 4)],
    'wicker': [T('cloth', 'brown', 1), T('cloth', 'brown', 3), T('cloth', 'tan', 3), T('cloth', 'tan', 4)],
    # Dunn: a brown campaign hat, khaki, a dark tie, a gold star
    'hat.umber': [T('cloth', 'brown', 1), T('cloth', 'brown', 2), T('cloth', 'brown', 3), T('cloth', 'brown', 4), T('cloth', 'tan', 3)],
    'khaki': [mix(T('cloth', 'olive', 1), T('cloth', 'brown', 2), 0.5), mix(T('cloth', 'olive', 2), T('cloth', 'tan', 2), 0.55), mix(T('cloth', 'olive', 3), T('cloth', 'tan', 3), 0.6), mix(T('cloth', 'olive', 4), T('cloth', 'tan', 4), 0.65)],
    'tie.umber': [T('cloth', 'brown', 1), T('cloth', 'brown', 2), T('cloth', 'brown', 3), T('cloth', 'brown', 4)],
    'trousers.umber': [mix(T('cloth', 'brown', 1), B1, 0.5), mix(T('cloth', 'brown', 2), B2, 0.4), mix(T('cloth', 'brown', 3), B3, 0.35), mix(T('cloth', 'brown', 4), B4, 0.3)],
    'star.gold': [T('metal', 'gold', 2), T('metal', 'gold', 3), T('metal', 'gold', 4)],
    # Ezra: weathered, white side hair and goatee, an olive cap, a red plaid shirt, a brown waistcoat, corduroys; a white hen
    'skin.weathered': [mix(T('skin', 'tan', 1), T('cloth', 'brown', 2), 0.3), '#a9775c', mix(T('skin', 'tan', 3), T('skin', 'medium', 3), 0.5), mix(T('skin', 'medium', 4), T('skin', 'tan', 5), 0.4)],
    'skin.sun': ['#6c3c35', '#c08565', '#e3ab8a', '#fed298'],
    'cap.olive': [mix(T('cloth', 'olive', 1), T('cloth', 'brown', 1), 0.5), T('cloth', 'olive', 2), mix(T('cloth', 'olive', 3), T('cloth', 'brown', 4), 0.25), mix(T('cloth', 'olive', 4), T('cloth', 'tan', 3), 0.35), mix(T('cloth', 'olive', 5), T('cloth', 'tan', 4), 0.45)],
    'plaid.red': [mix(T('cloth', 'oxblood', 1), T('cloth', 'red', 1), 0.6), mix(T('cloth', 'red', 1), T('cloth', 'red', 2), 0.6), mix(T('cloth', 'red', 2), T('cloth', 'red', 3), 0.7), T('cloth', 'red', 4)],
    'waistcoat.brown': [T('cloth', 'brown', 1), mix(T('cloth', 'brown', 2), T('wood', 'dark', 3), 0.4), T('cloth', 'brown', 3), T('cloth', 'brown', 4)],
    'cord.tan': [mix(T('cloth', 'tan', 1), T('cloth', 'brown', 1), 0.5), mix(T('cloth', 'tan', 1), T('cloth', 'tan', 2), 0.4), mix(T('cloth', 'tan', 2), T('cloth', 'tan', 3), 0.4), mix(T('cloth', 'tan', 3), T('cloth', 'tan', 4), 0.5)],
    'feather': [mix(T('cloth', 'tan', 1), T('cloth', 'grey', 2), 0.5), mix(T('cloth', 'tan', 3), T('cloth', 'grey', 3), 0.6), mix(T('cloth', 'tan', 4), T('cloth', 'grey', 4), 0.55), mix(T('cloth', 'tan', 5), T('cloth', 'white', 3), 0.5)],
    'comb.red': [T('cloth', 'red', 2), T('cloth', 'red', 4), T('cloth', 'red', 5)],
    # Wes: a straw-blond mop, a blue neckerchief, a cream shirt with a stripe, grey-blue dungarees
    'hair.straw': [mix(T('hair', 'blonde', 1), T('hair', 'brown', 1), 0.35), mix(T('hair', 'blonde', 2), T('cloth', 'mustard', 2), 0.35), mix(T('hair', 'blonde', 3), T('cloth', 'mustard', 4), 0.4), mix(T('hair', 'blonde', 4), T('cloth', 'mustard', 5), 0.45), mix(T('hair', 'blonde', 5), T('cloth', 'mustard', 5), 0.25)],
    'stripe.cream': [mix(T('cloth', 'tan', 1), B1, 0.55), mix(T('cloth', 'tan', 3), T('cloth', 'grey', 3), 0.5), mix(T('cloth', 'tan', 5), T('cloth', 'white', 2), 0.4), mix(T('cloth', 'white', 4), T('cloth', 'tan', 5), 0.3)],
    'dungaree.grey': [mix(T('cloth', 'navy', 1), '#17131b', 0.6), mix(T('cloth', 'denim', 1), T('cloth', 'grey', 1), 0.5), mix(T('cloth', 'denim', 2), T('cloth', 'grey', 2), 0.5), mix(T('cloth', 'denim', 3), T('cloth', 'grey', 3), 0.5)],
    'kerchief.blue': [T('cloth', 'denim', 1), T('cloth', 'denim', 3), T('cloth', 'denim', 5)],
    # Tobias: ginger, green-eyed, a yellow neckerchief, a blue plaid shirt, sand-coloured shorts, pale socks
    'skin.fair': [T('skin', 'light', 1), mix(T('skin', 'light', 2), T('cloth', 'red', 4), 0.08), mix(T('skin', 'light', 3), T('skin', 'light', 4), 0.35), T('skin', 'light', 5)],
    'hair.ginger': [mix(T('hair', 'red', 1), T('cloth', 'ochre', 1), 0.35), mix(T('hair', 'red', 2), T('metal', 'copper', 2), 0.5), mix(T('hair', 'red', 3), T('metal', 'copper', 4), 0.5), mix(T('hair', 'red', 4), T('cloth', 'mustard', 4), 0.45), mix(T('hair', 'red', 5), T('cloth', 'mustard', 5), 0.6)],
    'plaid.blue': [mix(T('cloth', 'navy', 2), T('cloth', 'denim', 2), 0.45), T('cloth', 'denim', 2), T('cloth', 'denim', 3), T('cloth', 'denim', 4)],
    'kerchief.yellow': [T('cloth', 'mustard', 2), T('cloth', 'mustard', 4), T('cloth', 'mustard', 5)],
    'shorts.sand': [mix(T('cloth', 'tan', 1), T('cloth', 'olive', 1), 0.5), mix(T('cloth', 'tan', 2), T('cloth', 'olive', 2), 0.35), mix(T('cloth', 'tan', 3), T('cloth', 'olive', 4), 0.3), T('cloth', 'tan', 4)],
    'sock.cream': [T('cloth', 'tan', 1), T('cloth', 'tan', 3), T('cloth', 'tan', 5), T('cloth', 'white', 4)],
    # Bram: a chestnut shag, an orange-red check shirt, blue dungarees rolled to the shin, no shoes, a drawing pad
    'hair.chestnut': [T('hair', 'brown', 1), mix(T('hair', 'brown', 2), T('hair', 'light_brown', 1), 0.4), mix(T('hair', 'brown', 3), T('hair', 'light_brown', 2), 0.5), mix(T('hair', 'brown', 4), T('hair', 'light_brown', 3), 0.5), mix(T('hair', 'light_brown', 4), T('hair', 'red', 5), 0.15)],
    'check.orange': [mix(T('cloth', 'red', 1), T('cloth', 'red', 2), 0.5), mix(T('cloth', 'red', 3), T('metal', 'copper', 2), 0.4), mix(T('cloth', 'red', 4), T('metal', 'copper', 4), 0.45), mix(T('cloth', 'red', 5), T('metal', 'copper', 5), 0.55)],
    'dungaree.blue': [T('cloth', 'navy', 1), T('cloth', 'denim', 1), mix(T('cloth', 'denim', 2), T('cloth', 'denim', 3), 0.5), mix(T('cloth', 'denim', 3), T('cloth', 'denim', 4), 0.7)],
    'pad': [T('cloth', 'brown', 1), mix(T('cloth', 'brown', 3), T('cloth', 'green', 2), 0.3), mix(T('cloth', 'white', 2), T('cloth', 'tan', 4), 0.5), mix(T('cloth', 'white', 5), T('cloth', 'tan', 5), 0.25)],
    # Corwin: a filling-station cap, long grey hair, a slate jacket over a yellow shirt, flared cords, a red petrol can
    'skin.wan': [mix(T('skin', 'light', 1), T('cloth', 'grey', 1), 0.3), mix(T('skin', 'light', 2), T('cloth', 'grey', 3), 0.3), mix(T('skin', 'light', 3), T('cloth', 'grey', 4), 0.12), mix(T('skin', 'light', 5), T('cloth', 'grey', 4), 0.25)],
    'hair.ash': [mix(T('hair', 'grey', 1), B1, 0.3), T('hair', 'grey', 1), T('hair', 'grey', 2), T('hair', 'grey', 3), mix(T('hair', 'grey', 4), T('hair', 'white', 3), 0.5)],
    'cap.canary': ['#4a2f1c', '#a9741f', '#e0ac2c', '#f6cd4a', '#fdeb95'],
    'jacket.slate': [mix(T('cloth', 'navy', 1), B1, 0.5), mix(T('cloth', 'navy', 2), T('cloth', 'grey', 2), 0.2), mix(T('cloth', 'navy', 3), T('cloth', 'grey', 3), 0.25), mix(T('cloth', 'navy', 4), T('cloth', 'grey', 4), 0.35)],
    'shirt.butter': [T('cloth', 'mustard', 1), T('cloth', 'mustard', 3), mix(T('cloth', 'mustard', 4), '#f6cd4a', 0.4), mix(T('cloth', 'mustard', 5), '#fdeb95', 0.4)],
    'cord.rust': [mix(T('cloth', 'brown', 1), B1, 0.35), mix(T('cloth', 'brown', 2), T('metal', 'rust', 2), 0.5), mix(T('cloth', 'brown', 3), T('metal', 'rust', 3), 0.6), mix(T('cloth', 'brown', 4), T('metal', 'rust', 4), 0.6)],
    'can.red': ['#5a1a20', '#8f2a28', '#c03c30', '#e06a4c'],
    'patch.white': [T('cloth', 'white', 1), T('cloth', 'white', 3), T('cloth', 'white', 5)],
    # Finn: nine, a cloud of dark curls, a yellow shirt with a white band, blue shorts, red rubber boots
    'skin.bronze': [mix(T('skin', 'brown', 1), T('skin', 'tan', 1), 0.4), mix(T('skin', 'brown', 3), T('skin', 'tan', 2), 0.5), mix(T('skin', 'tan', 3), T('cloth', 'ochre', 3), 0.3), mix(T('skin', 'tan', 3), T('skin', 'tan', 5), 0.45)],
    'hair.curl': ['#241a1c', '#33241f', '#4a3429', '#664934', '#8a6544'],
    'tee.sun': ['#7c4d1a', '#c9861f', '#efb332', '#fbd566'],
    'band.cream': [T('cloth', 'tan', 1), T('cloth', 'tan', 4), T('cloth', 'white', 4), T('cloth', 'white', 5)],
    'trunks.blue': [T('cloth', 'navy', 2), mix(T('cloth', 'denim', 2), T('cloth', 'navy', 3), 0.3), T('cloth', 'denim', 4), T('cloth', 'denim', 5)],
    'rubber.red': ['#4e1a22', '#86282c', '#b83a34', '#dc6a50'],
    # Dr Ashby: a long white coat, grey hair brushed back, spectacles, a bottle-green waistcoat, a wine bow tie, the oxblood bag
    'skin.doctor': ['#6c3f36', '#b98468', '#e0ae8b', '#f8d4a2'],
    'coat.white': ['#6b6c78', '#b4b5bc', '#e4e1da', '#fbf7ee'],
    'waistcoat.bottle': [mix(T('cloth', 'green', 1), B1, 0.4), mix(T('cloth', 'green', 1), T('cloth', 'teal', 1), 0.4), mix(T('cloth', 'green', 2), T('cloth', 'teal', 2), 0.4), mix(T('cloth', 'green', 3), T('cloth', 'teal', 3), 0.4)],
    'bow.wine': [T('cloth', 'oxblood', 1), T('cloth', 'oxblood', 3), T('cloth', 'red', 4)],
    'bag.oxblood': [mix(T('cloth', 'oxblood', 1), B1, 0.3), mix(T('cloth', 'oxblood', 2), T('cloth', 'brown', 2), 0.5), mix(T('cloth', 'oxblood', 3), T('cloth', 'brown', 4), 0.45), mix(T('cloth', 'oxblood', 5), T('cloth', 'tan', 3), 0.5)],
    # Brother Quinn: a dark bowl of hair, a plain dark brown coat to the shins, a white collar, a small wooden cross on a cord
    'temple.grey': ['#8b807a', '#b1a79d'],
    'hair.bowl': ['#29262a', '#3f3a3d', '#5b5353', '#7b716e', '#a3988f'],
    'skin.lined': ['#5f443a', '#a67f67', '#caa283', '#ecd0aa'],
    'coat.peat': ['#2a1f1e', '#43322c', '#5f493c', '#826853'],
    # Hob: a cook; a round brown beard, a green shirt with the sleeves up, a striped apron, a copper pot, a cloth on his shoulder
    'skin.hearth': ['#6c3f36', '#b67d60', '#deaa85', '#f7cfa0'],
    'hair.walnut': ['#33211c', '#4a2e22', '#65402b', '#835739', '#a87a52'],
    'beard.walnut': ['#4c3024', '#7a5238'],
    'pot.copper': ['#5a2a1e', '#96492b', '#cb7342', '#f3b275'],
    'shirt.viridian': ['#1e3a35', '#2c594e', '#3f7d69', '#6bab90'],
    'apron.striped': ['#8a775c', '#c9b790', '#e9dcbb', '#fbf4df'],
    'cloth.red': ['#77664f', '#a8443a', '#cdbf9f', '#efe5ca', '#fffaf0'],
    'apron.stripe': ['#3c4a63', '#52688c', '#6f88ad'],
    # Moss: a trapper; a red knitted cap, auburn hair, a fringed buckskin coat, a green scarf, a pack basket with a roll of pelts on it
    'skin.ridge': ['#643c33', '#ae7859', '#d6a27b', '#f3c997'],
    'hair.auburn': ['#38191a', '#5c2a20', '#86422b', '#ad5f38', '#d79157'],
    'beard.fox': ['#5c2a20', '#965030'],
    'knit.red': ['#4a1620', '#7a2328', '#a8352f', '#cf5440', '#ee8a64'],
    'hide.buckskin': ['#4c3024', '#86603f', '#b38757', '#dcb77c'],
    'scarf.spruce': ['#1c2f2c', '#2c4b42', '#42705d', '#6b9b80'],
    'trousers.spruce': ['#232b2b', '#34413d', '#4a5b52', '#697a6d'],
    'wicker.pack': ['#4b3322', '#7c5a34', '#a9824a', '#d6b474'],
    'strap.brown': ['#38251f', '#64412e', '#956a4a'],
    # mourning
    'plaid.mourn': [mix(B2, T('cloth', 'grey', 1), 0.35), mix(B2, T('cloth', 'grey', 1), 0.6), mix(B3, T('cloth', 'grey', 1), 0.7), mix(T('cloth', 'grey', 1), T('cloth', 'grey', 2), 0.4)],      # (a check that whispers: a dark grid reads as padding)
    'apron.black': ['#1d1922', B2, B3, mix(T('cloth', 'grey', 1), T('cloth', 'grey', 2), 0.5)],
    'cap.black': ['#1d1922', B1, B2, B3, mix(B4, T('cloth', 'grey', 2), 0.4)],
    'knit.black': ['#1d1922', B1, B3, mix(B4, T('cloth', 'grey', 2), 0.35)],
    'coat.char': ['#221c20', mix(B2, T('cloth', 'grey', 1), 0.6), mix(T('cloth', 'grey', 1), T('cloth', 'grey', 2), 0.35), mix(T('cloth', 'grey', 2), T('cloth', 'grey', 3), 0.3)],
    'collar.white': [T('cloth', 'white', 1), T('cloth', 'white', 2), T('cloth', 'white', 4)],
    'star.dim': [B1, T('cloth', 'grey', 2), T('cloth', 'grey', 3)],
})
P.LOOK.update({
    'gideon': {'skin': 'skin.deep', 'hair': 'hair.black', 'beard': 'beard.black', 'shirt': 'linen.white', 'trousers': 'trousers.soot', 'boots': 'boots.dark',
               'coat': 'shirt.soot', 'collar': 'leather.saddle', 'hat': 'wood.haft', 'accent': 'kerchief.red'},
    'abel': {'skin': 'skin.tan', 'hair': 'hair.dusty', 'beard': 'beard.dark', 'shirt': 'sacking', 'trousers': 'cornflower', 'boots': 'boots.floured',
             'coat': 'shirt.oat', 'collar': 'apron.flour', 'hat': 'cap.cream', 'accent': 'stripe.blue'},
    'otto': {'skin': 'skin.ruddy', 'hair': 'hair.white', 'beard': 'beard.dark', 'shirt': 'linen.white', 'trousers': 'trousers.navy', 'boots': 'rubber.sea',
             'coat': 'knit.mustard', 'collar': 'wicker', 'hat': 'cap.mustard', 'accent': 'gold'},
    'dunn': {'skin': 'skin.tan', 'hair': 'hair.dark', 'beard': 'beard.dark', 'shirt': 'linen.white', 'trousers': 'trousers.umber', 'boots': 'boots.dark',
             'coat': 'khaki', 'collar': 'tie.umber', 'hat': 'hat.umber', 'accent': 'star.gold'},
    'ezra': {'skin': 'skin.weathered', 'hair': 'hair.white', 'beard': 'beard.dark', 'shirt': 'feather', 'trousers': 'cord.tan', 'boots': 'boots.brown',
             'coat': 'plaid.red', 'collar': 'waistcoat.brown', 'hat': 'cap.olive', 'accent': 'comb.red'},
    'wes': {'skin': 'skin.sun', 'hair': 'hair.straw', 'beard': 'beard.dark', 'shirt': 'linen.white', 'trousers': 'dungaree.grey', 'boots': 'boots.brown',
            'coat': 'stripe.cream', 'collar': 'dungaree.grey', 'hat': 'cap.olive', 'accent': 'kerchief.blue'},
    'tobias': {'skin': 'skin.fair', 'hair': 'hair.ginger', 'beard': 'beard.dark', 'shirt': 'sock.cream', 'trousers': 'shorts.sand', 'boots': 'boots.brown',
               'coat': 'plaid.blue', 'collar': 'waistcoat.brown', 'hat': 'cap.olive', 'accent': 'kerchief.yellow'},
    'bram': {'skin': 'skin.fair', 'hair': 'hair.chestnut', 'beard': 'beard.dark', 'shirt': 'pad', 'trousers': 'dungaree.blue', 'boots': 'boots.brown',
             'coat': 'check.orange', 'collar': 'dungaree.blue', 'hat': 'cap.olive', 'accent': 'kerchief.yellow'},
    'corwin': {'skin': 'skin.wan', 'hair': 'hair.ash', 'beard': 'beard.dark', 'shirt': 'can.red', 'trousers': 'cord.rust', 'boots': 'boots.brown',
               'coat': 'jacket.slate', 'collar': 'shirt.butter', 'hat': 'cap.canary', 'accent': 'patch.white'},
    'finn': {'skin': 'skin.bronze', 'hair': 'hair.curl', 'beard': 'beard.dark', 'shirt': 'linen.white', 'trousers': 'trunks.blue', 'boots': 'rubber.red',
             'coat': 'tee.sun', 'collar': 'band.cream', 'hat': 'cap.olive', 'accent': 'kerchief.yellow'},
    'lyle': {'skin': 'skin.doctor', 'hair': 'hair.grey', 'beard': 'beard.dark', 'shirt': 'bag.oxblood', 'trousers': 'trousers.soot', 'boots': 'boots.dark',
             'coat': 'coat.white', 'collar': 'waistcoat.bottle', 'hat': 'cap.olive', 'accent': 'bow.wine'},
    'quinn': {'skin': 'skin.lined', 'hair': 'hair.bowl', 'beard': 'temple.grey', 'shirt': 'linen.white', 'trousers': 'trousers.soot', 'boots': 'boots.dark',
              'coat': 'coat.peat', 'collar': 'linen.white', 'hat': 'cap.olive', 'accent': 'patch.white'},
    'hob': {'skin': 'skin.hearth', 'hair': 'hair.walnut', 'beard': 'beard.walnut', 'shirt': 'pot.copper', 'trousers': 'trousers.brown', 'boots': 'boots.dark',
            'coat': 'shirt.viridian', 'collar': 'apron.striped', 'hat': 'cloth.red', 'accent': 'apron.stripe'},
    'moss': {'skin': 'skin.ridge', 'hair': 'hair.auburn', 'beard': 'beard.fox', 'shirt': 'wicker.pack', 'trousers': 'trousers.spruce', 'boots': 'boots.brown',
             'coat': 'hide.buckskin', 'collar': 'scarf.spruce', 'hat': 'knit.red', 'accent': 'strap.brown'},
})
P.FUNERAL.update({
    'gideon': {'coat': 'coat.char', 'collar': 'apron.black', 'accent': 'collar.white', 'trousers': 'trousers.black', 'boots': 'boots.black'},
    'abel': {'coat': 'coat.black', 'collar': 'apron.black', 'trousers': 'trousers.black', 'boots': 'boots.black', 'hat': 'cap.black', 'accent': 'band.black', 'shirt': 'plaid.black'},
    'otto': {'coat': 'knit.black', 'trousers': 'trousers.black', 'boots': 'boots.black', 'hat': 'cap.black'},
    'dunn': {'coat': 'coat.black', 'collar': 'fleece.black', 'trousers': 'trousers.black', 'boots': 'boots.black', 'hat': 'cap.black', 'accent': 'star.dim'},
    'ezra': {'coat': 'plaid.mourn', 'collar': 'coat.char', 'trousers': 'trousers.black', 'boots': 'boots.black', 'hat': 'cap.black'},
    'wes': {'coat': 'plaid.mourn', 'collar': 'apron.black', 'trousers': 'trousers.black', 'boots': 'boots.black', 'accent': 'collar.white'},
    'tobias': {'coat': 'plaid.mourn', 'trousers': 'trousers.black', 'boots': 'boots.black', 'accent': 'collar.white', 'shirt': 'linen.white'},
    'bram': {'coat': 'plaid.mourn', 'collar': 'apron.black', 'trousers': 'trousers.black', 'boots': 'boots.black', 'accent': 'collar.white'},
    'corwin': {'coat': 'coat.char', 'collar': 'linen.white', 'trousers': 'trousers.black', 'boots': 'boots.black', 'hat': 'cap.black', 'accent': 'band.black'},
    'finn': {'coat': 'knit.black', 'collar': 'coat.char', 'trousers': 'trousers.ash', 'boots': 'boots.black'},
    'lyle': {'coat': 'coat.char', 'collar': 'apron.black', 'trousers': 'trousers.black', 'boots': 'boots.black', 'accent': 'band.black'},
    'quinn': {'coat': 'coat.char', 'trousers': 'trousers.black', 'boots': 'boots.black'},
    'hob': {'coat': 'coat.char', 'collar': 'apron.black', 'trousers': 'trousers.black', 'boots': 'boots.black', 'accent': 'band.black'},
    'moss': {'coat': 'coat.char', 'collar': 'linen.white', 'trousers': 'trousers.black', 'boots': 'boots.black', 'accent': 'band.black'},
})
P.EYES.update({
    'gideon': {'w': mix(T('cloth', 'white', 3), T('skin', 'brown', 4), 0.45), 'i': '#1a1015', 'j': T('cloth', 'brown', 2), 'p': mix(T('skin', 'brown', 2), T('cloth', 'red', 3), 0.35), '%': mix(T('skin', 'brown', 3), T('cloth', 'red', 3), 0.4),
               '8': T('metal', 'iron', 3), '9': T('metal', 'iron', 5)},
    'abel': {'7': '#a4481c', 'K': '#d07a34', '0': T('cloth', 'brown', 1), '8': T('cloth', 'mustard', 3), '9': T('cloth', 'mustard', 5), 'i': T('cloth', 'brown', 1), 'j': T('cloth', 'brown', 3), 'p': mix(P.RAMPS['skin.tan'][1], T('cloth', 'red', 2), 0.4)},
    'otto': {'i': T('cloth', 'navy', 1), 'j': T('cloth', 'denim', 4), '7': mix(P.RAMPS['skin.ruddy'][2], T('cloth', 'red', 4), 0.4), '%': mix(P.RAMPS['skin.ruddy'][1], T('cloth', 'red', 2), 0.5),
             '8': mix(T('cloth', 'denim', 3), T('cloth', 'teal', 4), 0.45), '9': mix(T('cloth', 'denim', 5), T('cloth', 'white', 4), 0.65)},
    'dunn': {'i': T('cloth', 'brown', 1), 'j': mix(T('cloth', 'olive', 4), T('cloth', 'tan', 4), 0.4), 'p': mix(P.RAMPS['skin.tan'][1], T('cloth', 'red', 2), 0.35)},
    'ezra': {'i': T('cloth', 'brown', 1), 'j': T('cloth', 'brown', 3), '%': mix(P.RAMPS['skin.weathered'][1], T('cloth', 'red', 2), 0.45), '8': T('cloth', 'mustard', 4)},
    'wes': {'i': T('cloth', 'navy', 1), 'j': T('cloth', 'denim', 4), 'p': mix(P.RAMPS['skin.tan'][1], T('cloth', 'red', 2), 0.35),
            '8': T('metal', 'iron', 3), '9': T('metal', 'iron', 5)},
    'tobias': {'i': T('cloth', 'green', 1), 'j': T('cloth', 'green', 4), 'p': mix(P.RAMPS['skin.fair'][1], T('cloth', 'red', 2), 0.4), '7': mix(P.RAMPS['skin.fair'][2], T('cloth', 'brown', 4), 0.45),
               '8': T('cloth', 'tan', 4), '9': T('cloth', 'white', 5)},
    'bram': {'i': T('cloth', 'green', 1), 'j': T('cloth', 'green', 4), 'p': mix(P.RAMPS['skin.fair'][1], T('cloth', 'red', 2), 0.4), '7': P.RAMPS['skin.fair'][2]},
    'corwin': {'i': T('cloth', 'navy', 1), 'j': T('cloth', 'denim', 4), '0': mix(P.RAMPS['skin.wan'][2], T('hair', 'grey', 1), 0.42), 'p': mix(P.RAMPS['skin.wan'][1], T('cloth', 'red', 2), 0.3),
               '9': T('metal', 'gold', 4)},
    'finn': {'i': '#1f1716', 'j': T('cloth', 'brown', 4), 'p': mix(P.RAMPS['skin.bronze'][1], T('cloth', 'red', 2), 0.35), '8': '#8f857b', '9': '#d3cabc'},
    'lyle': {'i': T('cloth', 'navy', 1), 'j': T('cloth', 'denim', 3), 'p': '#94675a', 'K': '#3a3238', '8': T('cloth', 'grey', 1), '9': T('metal', 'gold', 4)},
    'quinn': {'i': T('cloth', 'brown', 1), 'j': T('cloth', 'brown', 3), 'p': mix(P.RAMPS['skin.lined'][0], T('cloth', 'red', 2), 0.35), '0': mix(P.RAMPS['skin.lined'][2], T('hair', 'grey', 1), 0.35), '8': T('cloth', 'brown', 1), '9': T('wood', 'light', 4)},
    'hob': {'i': T('cloth', 'brown', 1), 'j': T('cloth', 'brown', 3), '%': '#5e2f2a', '8': '#8a7c70', '9': '#b3a596'},
    'moss': {'i': T('cloth', 'green', 1), 'j': T('cloth', 'green', 3), 'p': '#6b3630', '0': mix(P.RAMPS['skin.ridge'][2], P.RAMPS['hair.auburn'][1], 0.42),
             '8': '#8b5c3c', '9': '#c08f62', 'K': '#54362a'},
})
TODAY = {w: w for w in WHO}

# ---- parts ----------------------------------------------------------------------------------------------------------
SWAP = str.maketrans('qmusNHZXyvxURPLCDBE', 'mqsuHNXZyxvRULPDCEB')


def full(part):
    x, y, rows = part
    return 0, y, [('.' * x + r).ljust(FW, '.')[:FW] for r in rows]


def flip(part, pivot=48, plain=()):
    """E turned round for W: the px mirrored (x' = pivot - x) and, but for the rows in plain, each fill's light and dark steps exchanged"""
    _, y0, rows = full(part)
    out = []
    for j, r in enumerate(rows):
        new = ['.'] * FW
        for x, c in enumerate(r):
            if c != '.' and 0 <= pivot - x < FW:
                new[pivot - x] = c
        r = ''.join(new)
        out.append(r if y0 + j in plain else r.translate(SWAP))
    return 0, y0, out


def closed(part, floor=SOLE):
    """a part moved row by row, its line closed again: an empty px beside a fill becomes line"""
    _, y0, rows = full(part)
    g = [list(r) for r in ['.' * FW] + rows + ['.' * FW]]
    src = [r[:] for r in g]
    for y in range(1, len(g) - 1):
        for x in range(FW):
            if src[y][x] not in '.o':
                for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    if 0 <= x + a < FW and src[y + b][x + a] == '.' and y0 - 1 + y + b <= floor:
                        g[y + b][x + a] = 'o'
    return 0, y0 - 1, [''.join(r) for r in g]


def bend(part, offs, drop=(), dy=0):
    """a limb swung: every row goes offs[row - first] px sideways (the last value holds on), the rows in drop are taken out"""
    _, y0, rows = full(part)
    out = []
    for j, r in enumerate(rows):
        if j in drop:
            continue
        d = offs[min(j, len(offs) - 1)]
        out.append(('.' * d + r)[:FW] if d >= 0 else (r[-d:] + '.' * -d))
    return closed((0, y0 + dy, out))


MOURN = [False]                                              # a frame in mourning is being drawn: a part typed for it (<WHO>_M_<PART>_<FACING>) comes first


def g(who, name, f):
    if MOURN[0]:
        p = getattr(D, '%s_M_%s_%s' % (who.upper(), name, f), None)
        if p:
            return p
    return getattr(D, '%s_%s_%s' % (who.upper(), name, f), None)


def part(who, name, f):
    """a part for a facing: typed for it, or (W) his E turned round, or (N) the front's arm seen from behind"""
    p = g(who, name, f)
    if f == 'W' and name in ('HEAD', 'HAT'):
        e, fix = g(who, name, 'E'), p
        if name == 'HAT':
            p = G.turn(e) if who not in FLIP_HAT else flip(e)
        else:
            k = HAIRLINE[who]
            a, b = split(e, k)
            p = join(G.turn(a), flip(b, plain=range(k, 64))) if a[2] else flip(b, plain=range(k, 64))
        return join(p, fix) if fix else p
    if name == 'ARM_R' and f in 'SN' and g(who, name, 'S') is None:       # the other arm is the same one turned
        return G.turn(g(who, 'ARM_L', 'S'), 47) if f == 'S' else g(who, 'ARM_L', 'S')
    if name == 'ARM_KR':
        return G.turn(part(who, 'ARM_K', f), 47)
    if f == 'E' and name == 'ARM_UP':
        return G.turn(shifted(g(who, name, 'W'), 6))
    if f == 'W' and p is None:
        e = g(who, name, 'E')
        return e and (G.turn(bare(who)) if name == 'ARM' else flip(e))
    if f == 'N' and p is None:
        s = g(who, name, 'S')
        if name == 'HAT':                                    # no badge on the back of a hat
            x, y, rows = G.turn(s, 47)
            return x, y, [r.translate(str.maketrans('vyx', 'III')) for r in rows]
        return s and (G.turn(s, 47) if name.startswith('ARM') else flip(s, 47))
    return p


def bare(who):
    """his near arm from the side, when the other hand has the pebble"""
    return g(who, 'BARE', 'E') or g(who, 'ARM', 'E')


def split(p, k):
    x, y, rows = full(p)
    n = max(0, min(len(rows), k - y))
    return (0, y, rows[:n]), (0, y + n, rows[n:])


def join(a, b):
    """b laid over a: a row of b replaces that row"""
    _, y0, ra = full(a)
    _, y1, rb = full(b)
    d = {y0 + i: r for i, r in enumerate(ra)}
    d.update({y1 + i: r for i, r in enumerate(rb)})
    lo, hi = min(d), max(d)
    return 0, lo, [d.get(y, '.' * FW) for y in range(lo, hi + 1)]


HAIRLINE = {'gideon': 16, 'abel': 21, 'otto': 27, 'dunn': 21, 'ezra': 24, 'wes': 19, 'tobias': 30, 'bram': 24, 'corwin': 20, 'finn': 31, 'lyle': 16, 'quinn': 24, 'hob': 19, 'moss': 21}          # facing W, the first row that is a face and not only hair
FLIP_HAT = set()
# what is drawn at rest, back to front
REST = {
    'gideon': {'S': 'BODY ARM_L TOOL ARM_R HEAD', 'E': 'TOOL ARM_FAR BODY ARM HEAD', 'N': 'BODY ARM_L TOOL ARM_R HEAD', 'W': 'ARM_FAR BODY TOOL ARM_HOLD HEAD'},
    'abel': {'S': 'ARM_L BODY SACK ARM_UP HEAD HAT', 'E': 'BODY HEAD HAT SACK ARM_UP', 'N': 'ARM_L ARM_UP BODY SACK HEAD HAT', 'W': 'BODY HEAD HAT SACK ARM_UP'},
    'otto': {'S': 'BODY STRAP ARM_L CREEL ARM_C HEAD HAT', 'E': 'CREEL BODY STRAP ARM HEAD HAT', 'N': 'BODY STRAP ARM_L CREEL ARM_C HEAD HAT', 'W': 'BODY STRAP CREEL ARM HEAD HAT'},
    'dunn': {'S': 'BODY HEAD HAT', 'E': 'BODY ARM_X HEAD HAT', 'N': 'BODY HEAD HAT', 'W': 'BODY ARM_X HEAD HAT'},
    'ezra': {'S': 'BODY ARM_L ARM_S HEN ARM_H HEAD HAT', 'E': 'HEN ARM_FAR BODY ARM HEAD HAT', 'N': 'HEN BODY ARM_L ARM_H HEAD HAT', 'W': 'BODY HEN ARM_H HEAD HAT'},
    'wes': {'S': 'BODY ARM_P TOOL ARM_R HEAD', 'E': 'TOOL ARM_FAR BODY ARM_P HEAD', 'N': 'BODY ARM_P TOOL ARM_R HEAD', 'W': 'BODY TOOL ARM HEAD'},
    'tobias': {f: 'BODY ARM HEAD' if f in 'EW' else 'BODY ARM_L ARM_R HEAD' for f in 'SENW'},
    'bram': {'S': 'BODY ARM_L BOOK ARM_B HEAD', 'E': 'BOOK ARM_FAR BODY ARM HEAD', 'N': 'BOOK BODY ARM_L ARM_B HEAD',
             'W': 'BODY BOOK ARM_B HEAD'},
    'corwin': {'S': 'BODY ARM_P TOOL ARM_R HEAD HAT', 'E': 'TOOL ARM_FAR BODY ARM HEAD HAT', 'N': 'BODY ARM_P TOOL ARM_R HEAD HAT', 'W': 'BODY TOOL ARM_HOLD HEAD HAT'},
    'finn': {'S': 'BODY ARM_T ARM_R HEAD', 'E': 'BODY ARM_T HEAD', 'N': 'BODY ARM_T ARM_R HEAD', 'W': 'BODY ARM HEAD'},
    'lyle': {'S': 'BODY TOOL ARM_L ARM_C HEAD', 'E': 'BODY TOOL ARM HEAD', 'N': 'BODY TOOL ARM_L ARM_C HEAD', 'W': 'TOOL ARM_FAR BODY ARM_C HEAD'},
    'quinn': {'S': 'BODY ARM_KR ARM_K HEAD', 'E': 'BODY ARM_K HEAD', 'N': 'ARM_K ARM_KR BODY HEAD', 'W': 'BODY ARM_K HEAD'},
    'hob': {'S': 'BODY POT ARM_KR ARM_K TOWEL HEAD', 'E': 'BODY POT ARM_K TOWEL HEAD', 'N': 'ARM_K ARM_KR BODY TOWEL HEAD', 'W': 'BODY POT ARM_K HEAD'},
    'moss': {'S': 'PACK BODY ARM_L ARM_S HEAD HAT', 'E': 'PACK BODY ARM HEAD HAT', 'N': 'BODY ARM_L HEAD HAT PACK TAIL ARM_S', 'W': 'PACK BODY ARM_S HEAD HAT'},
}
LOAD = ('TOOL', 'HEN', 'BOOK')                                # carried in one hand: it breathes with him and goes a px with his step
HOLD = ('ARM_HOLD', 'ARM_H', 'ARM_B')                         # and the arm that has it
# without what he carries (a funeral): the arm that held it hangs; Abel and Ezra have their caps off
EMPTY = {'gideon': {f: 'ARM_FAR BODY ARM HEAD' if f in 'EW' else 'BODY ARM_L ARM_R HEAD' for f in 'SENW'},
         'abel': {f: 'BODY ARM HEAD CROWN' if f in 'EW' else 'ARM_L ARM_R BODY HEAD CROWN' for f in 'SENW'},
         'otto': {f: 'BODY ARM HEAD HAT' if f in 'EW' else 'BODY ARM_L ARM_R HEAD HAT' for f in 'SENW'},
         'wes': {'S': 'BODY ARM_P ARM_R HEAD', 'E': 'BODY ARM_P HEAD', 'N': 'BODY ARM_P ARM_R HEAD', 'W': 'BODY ARM HEAD'},
         'bram': {f: 'BODY ARM HEAD' if f in 'EW' else 'BODY ARM_L ARM_R HEAD' for f in 'SENW'}}
EMPTY.update({w: {f: 'BODY ARM HEAD' if f in 'EW' else 'BODY ARM_L ARM_R HEAD' for f in 'SENW'} for w in ('finn', 'lyle', 'hob')})
EMPTY['corwin'] = {'S': 'BODY ARM_P ARM_R HEAD CROWN', 'E': 'BODY ARM HEAD CROWN', 'N': 'BODY ARM_P ARM_R HEAD CROWN', 'W': 'BODY ARM HEAD CROWN'}
EMPTY['moss'] = {f: 'BODY ARM HEAD CROWN' if f in 'EW' else 'BODY ARM_L ARM_R HEAD CROWN' for f in 'SENW'}
EMPTY['ezra'] = {f: 'BODY ARM HEAD CROWN' if f in 'EW' else 'BODY ARM_L ARM_R HEAD CROWN' for f in 'SENW'}
SHOD = {'bram': str.maketrans('4321', 'ZYXW')}               # barefoot by day: black shoes for a funeral
# a thing typed for one facing and set for another: who, name, facing -> (from, dx, dy); from T: the front's turned round
SET = {('hob', 'POT', 'E'): ('S', 14, 0), ('hob', 'POT', 'W'): ('S', -14, 0), ('corwin', 'TOOL', 'E'): ('S', -6, 0), ('corwin', 'TOOL', 'W'): ('N', 11, -3), ('lyle', 'TOOL', 'E'): ('S', 10, 0), ('lyle', 'TOOL', 'W'): ('S', 5, 0),
       ('gideon', 'TOOL', 'E'): ('S', 0, -1),
       ('abel', 'SACK', 'E'): ('S', -28, 0), ('abel', 'SACK', 'W'): ('S', 0, 0), ('abel', 'ARM_UP', 'W'): ('W', 6, 0),
       ('otto', 'CREEL', 'E'): ('S', -32, 0), ('otto', 'CREEL', 'W'): ('S', -2, 0),
       ('ezra', 'HEN', 'E'): ('S', 0, 5), ('ezra', 'HEN', 'W'): ('T', 0, 5), ('wes', 'TOOL', 'E'): ('S', 0, 0), ('wes', 'TOOL', 'W'): ('S', -6, 0),
       ('bram', 'BOOK', 'E'): ('S', -3, 0), ('bram', 'BOOK', 'W'): ('S', -24, 0)}


def shifted(p, dx, dy=0):
    x, y, rows = full(p)
    return 0, y + dy, [('.' * dx + r)[:FW] if dx >= 0 else r[-dx:] + '.' * -dx for r in rows]


def thing(who, n, f, black=False):
    if black and n == 'HEAD' and g(who, 'SAD', f):           # (a mouth that doesn't smile, a washed face)
        return join(part(who, n, f), g(who, 'SAD', f))
    if black and n in ('ARM', 'ARM_L') and g(who, 'BARE', 'E'):      # (no pebble at a funeral)
        return (G.turn(bare(who)) if f == 'W' else bare(who)) if n == 'ARM' else G.turn(part(who, 'ARM_R', f), 47)
    if (who, n, f) in SET:
        a, dx, dy = SET[who, n, f]
        return shifted(flip(g(who, n, 'S'), 47) if a == 'T' else g(who, n, a), dx, dy)
    return part(who, n, f)


def inked(n, p, f):
    """a part's line in its fills' own dark"""
    return G.ink(p, face=n == 'HEAD' and f != 'N')


def shod(who, p, black):
    """his feet in shoes: only the rows of p from the ankle down"""
    if not black or who not in SHOD:
        return p
    x, y, rows = p
    return x, y, [r.translate(SHOD[who]) if y + j > HIP[who] else r for j, r in enumerate(rows)]


def parts(who, f, black=False, bare=False):
    """bare: by day with nothing in his hands (his hat stays on)"""
    out, done = [], []
    names = (EMPTY.get(who, REST[who]) if black or bare else REST[who])[f]
    for n in (names.replace('CROWN', 'HAT') if bare else names).split():
        p = thing(who, n, f, black)
        if p is None:
            continue
        p = inked(n, shod(who, p, black) if n == 'BODY' else p, f)
        out.append((n, G.seam(p, done) if n[:3] in ('ARM', 'SAC', 'CRE', 'HEN', 'BOO') else p))
        done.append(p)
    return out


def blink(who, f):
    return g(who, 'BLINK', f) or (f == 'W' and g(who, 'BLINK', 'E') and flip(g(who, 'BLINK', 'E'), plain=range(64)))


def idle(who, f, k=0, black=False, bare=False):
    """0 rest, 1 and 2 a breath (the arms and what they carry settle 1 px), 3 the blink"""
    L = []
    for n, (x, y, rows) in parts(who, f, black, bare):
        if who == 'dunn' and k in (1, 2):                    # his arms are crossed: his head sinks
            L.append((rows, x, y + (n in ('HEAD', 'HAT'))))
            continue
        L += [(rows, x, y + 1), (rows[:5], x, y)] if n[:3] == 'ARM' and k in (1, 2) else [(rows, x, y + ((n in LOAD or n == 'POT') and k in (1, 2)))]
    b = blink(who, f)
    if k == 3 and b:
        L.append((b[2], b[0], b[1]))
    return C.compose(L)


# ---- on a chair (a supper, a wake, a bucket by the pond) ------------------------------------------------------------------
# his own head and body 3 px lower, the body down to the row given; his lap, legs and arms typed for the chair. Dunn's arms stay crossed
SITS = {'gideon': 47, 'otto': 47, 'dunn': 48, 'ezra': 47, 'wes': 47, 'tobias': 51, 'bram': 47}
DOWN = {'tobias': 2}                                          # how far he comes down onto the seat, if not 3 px
CALF = {'otto': 55, 'tobias': 58}                             # the row the far leg shows from, under the seat, if not 56


def sit(who, f, k=0, black=False, pose=None):
    """0 rest, 1 and 2 a breath (his head goes down a px), 3 the blink. pose: one arm off his lap (see POSES)"""
    dy = DOWN.get(who, 3)
    down, side = (lambda p, more=0: shifted(p, 0, dy + more)), f in 'EW'
    turned = (lambda p: G.turn(p)) if f == 'W' else (lambda p: p)
    lap = turned(shod(who, g(who, 'LAP', 'E' if side else f), black))
    body = [('BODY', down(cut(part(who, 'BODY', f), 0, SITS[who])))]
    legs = [('LAP', lap)]
    if side:                                                 # the far foot, drawn back under the chair, a step darker
        _, y, rows = full(shod(who, g(who, 'LAP', 'E'), black))
        top = CALF.get(who, 56)
        legs.insert(0, ('FAR', turned(far(shifted((0, top, rows[top - y:]), -7)))))
        legs = legs[:1] + body + legs[1:]
        arm = part(who, 'ARM_X', f) if who == 'dunn' else turned(g(who, 'SIT_ARM', 'E'))
        L = legs + [('ARM', down(arm) if who == 'dunn' else arm)]
    elif who == 'dunn':
        L = body + legs
    else:
        a = g(who, 'SIT_ARM', 'S')
        pair = [('ARM', a), ('ARM', G.turn(a, 47))]
        L = pair + body + legs if f == 'N' else body + legs + pair
    names = (EMPTY.get(who, REST[who]) if black else REST[who])[f].split()
    L += [(n, down(thing(who, n, f, black), int(k in (1, 2)))) for n in names if n in ('HEAD', 'HAT', 'CROWN')]
    if pose:
        return posed(who, f, pose, L, down)
    out = []
    for n, p in L:
        p = G.ink(p, face=n == 'HEAD' and f != 'N')
        out.append(G.seam(p, out) if n == 'ARM' and f != 'N' or n == 'LAP' and side else p)
    b = blink(who, f)
    if k == 3 and b:
        out.append((b[0], b[1] + dy, b[2]))
    return C.compose([(rows, x, y) for x, y, rows in out])


# ---- his own hand, for whatever a scene gives him -----------------------------------------------------------------------------
# A scene never draws an arm: he takes hold of the thing himself. hold: a fist before his chest. lift: half way up. raise: up beside his head.
# give: out in front of him. All four with his right hand (LEFT: with his left), in the four facings, standing and from the sit; what he carries stays in the
# other. Typed: P_HOLD, P_LIFT, P_RAISE, P_GIVE; the arm that hung there isn't drawn. The fist is closed round nothing: the scene puts the thing
# at the hand (grip: px from the feet) and draws the hand alone over it (the same row, 4 frames on), or, where grip ends in 1, the thing first and
# then him: that hand is on his far side.
POSES = ('hold', 'lift', 'raise', 'give')
FIST = {('gideon', 'hold'): {'S': (12, 40, 19, 46), 'E': (28, 40, 35, 46), 'N': (28, 40, 35, 46), 'W': (9, 40, 16, 46)},      # the box his hand is in, by facing
        ('gideon', 'lift'): {'S': (2, 27, 9, 33), 'E': (38, 27, 45, 33), 'N': (38, 27, 45, 33), 'W': (3, 27, 10, 33)},
        ('gideon', 'raise'): {'S': (3, 16, 10, 22), 'E': (37, 20, 44, 26), 'N': (37, 16, 44, 22), 'W': (4, 20, 11, 26)},
        ('gideon', 'give'): {'S': (13, 49, 27, 51), 'E': (37, 37, 45, 43), 'N': (36, 27, 42, 33), 'W': (2, 37, 9, 43)}}
ARM_OF = {'S': 'ARM_L', 'N': 'ARM_L', 'E': 'ARM', 'W': 'ARM_FAR'}            # his right arm's name in a facing
NOD = {'give': 1}                                             # how far his head goes with it, facing E or W


PALM = {('gideon', 'give', 'S'): (22, 47)}                     # an open hand, palm up: where what lies on it stands
BEHIND = {('hold', 'N'), ('hold', 'W'), ('give', 'N')}
POSED = ['gideon']                                                    # whose poses go on their sheets: rows use N W S E, then (who has a sit) sup N W S E


def posed(who, f, pose, L, down=lambda p: p):
    """(his drawing, the hand alone): the parts L with his right arm in a pose instead of where it hung"""
    arm = down(g(who, 'P_' + pose.upper(), f))
    if L[0][0] in ('LAP', 'FAR') or any(n == 'LAP' for n, _ in L):       # seated: his right arm leaves his lap, the other stays there
        arms = [i for i, (n, _) in enumerate(L) if n == 'ARM']
        if f != 'W':
            L = [q for i, q in enumerate(L) if i != arms[-1 if f == 'N' else 0]]
    else:
        L = [q for q in L if q[0] != ARM_OF[f]]
    at = 0 if f == 'W' else len(L) if f == 'E' and pose in ('lift', 'raise') else [n for n, _ in L].index('HEAD')
    L = L[:at] + [('POSE', arm)] + L[at:]
    lean = NOD.get(pose, 0) * (1 if f == 'E' else -1 if f == 'W' else 0)
    out = []
    for n, p in L:
        if n in ('HEAD', 'HAT', 'CROWN') and lean:
            p = shifted(p, lean, 0)
        p = inked(n, p, f)
        out.append(G.seam(p, out) if (n in ('POSE', 'BOO', 'HEN') or n[:3] == 'ARM') and out and not (n == 'ARM' and f == 'N') else p)
        if n == 'POSE':
            mine = C.compose([(out[-1][2], out[-1][0], out[-1][1])])
    whole = C.compose([(rows, x, y) for x, y, rows in out])
    a, b, c, d = hand_box(who, f, pose, down)
    only = np.full_like(whole, '.')
    box = np.s_[b:d + 1, a:c + 1]
    only[box] = np.where(whole[box] == mine[box], mine[box], '.')
    return whole, only


def hand_box(who, f, pose, down=lambda p: p):
    a, b, c, d = FIST[who, pose][f]
    dy = down((0, 0, ['.']))[1]
    return a, b + dy, c, d + dy


def grip(who, f, pose, seat=False, hang=False):
    """where the thing is held, px from his feet (24, 60). In the fist: [x, y], the middle of the hand, or of the open palm (what lies there stands
    on it). Hanging (hang: a lantern, a bag, a basket, a bucket), always plumb below the fist: [x, y, y2], the plumb line, the row its wire or handle
    lies on over the knuckles, the row its top is in. A 1 at the end: drawn before him, his body in front"""
    down = (lambda p: shifted(p, 0, DOWN.get(who, 3))) if seat else (lambda p: p)
    a, b, c, d = hand_box(who, f, pose, down)
    mid, last = (a + c) // 2, [1] * ((pose, f) in BEHIND)
    if hang:
        return [mid - 24, b - 60, d + 1 - 60] + last
    if (who, pose, f) in PALM:
        x, y = PALM[who, pose, f]
        return [x - 24, y + down((0, 0, ['.']))[1] - 60]
    x, y = mid - 24, (b + d) // 2 - 60
    if pose == 'give':                                       # by the fingers
        x, y = x + (f == 'E'), y + 1
    return [x, y] + last


def use(who, f, k, black=False, seat=False):
    """frames 0 to 3: POSES; 4 to 7: the hand alone"""
    pose = POSES[k % 4]
    if seat:
        return sit(who, f, 0, black, pose)[k // 4]
    names = (EMPTY.get(who, REST[who]) if black else REST[who])[f].split()
    L = [(n, thing(who, n, f, black)) for n in names]
    return posed(who, f, pose, [(n, shod(who, p, black) if n == 'BODY' else p) for n, p in L if p is not None])[k // 4]


# ---- what one scene asks of one man ------------------------------------------------------------------------------------------
# more rows under his others, on the day's sheet: (clip, facing, frames). hammer: Gideon at the anvil with his back to us: the hammer leaves
# the iron, goes up, hangs behind him, lands (the 4th), jumps, lies there. free: Abel without his sack. play: Abel's fiddle: four strokes of the
# bow, the bow held still, the blink. In people3.js: clips:{hammer:{N:[row, frames],...}}
ACTS = {'gideon': [('hammer', 'N', 6)], 'abel': [('free', f, 4) for f in 'NWSE'] + [('play', 'S', 6)]}


def hammer(k):
    who, up = 'gideon', (0, 0, -1, 1, 1, 0)[k]              # he stretches as it goes back and drops as it lands
    body, arm = part(who, 'BODY', 'N'), {0: 'HIT', 1: 'RAISE', 2: 'COCK'}.get(k, 'HIT')
    lift = {0: -3, 4: -2}.get(k, 0)
    top = lambda p: shifted(p, 0, up)
    right = join(cut(part(who, 'ARM_L', 'N'), 0, 41), g(who, 'TONGS', 'N'))
    L = [('ARM', top(right)), ('BODY', body), ('BODY', top(cut(body, 0, HIP[who]))),
         ('ARM', shifted(g(who, arm, 'N'), 0, up + lift)), ('HEAD', shifted(part(who, 'HEAD', 'N'), 0, up + (k == 3)))]
    if k == 2:
        L.append(('ARM', top(g(who, 'FIST', 'N'))))
    out = []
    for n, p in L:
        p = G.ink(p)
        out.append(G.seam(p, out) if n == 'ARM' and out else p)
    return C.compose([(rows, x, y) for x, y, rows in out])


def play(k):
    who, dx = 'abel', (0, -2, -4, -2, 2, 2)[k]
    away = lambda p: shifted(p, dx, -dx // 2)
    L = [('BODY', part(who, 'BODY', 'S')), ('ARM', g(who, 'ARM_BOW', 'S')), ('ARM', g(who, 'ARM_NECK', 'S')), ('FIDDLE', g(who, 'FIDDLE', 'S')),
         ('HAND', g(who, 'HAND_NECK', 'S')), ('BOW', away(g(who, 'BOW', 'S'))), ('HAND', away(g(who, 'HAND', 'S'))),
         ('HEAD', part(who, 'HEAD', 'S')), ('HAT', part(who, 'HAT', 'S'))]
    out = []
    for n, p in L:
        p = G.ink(p, face=n == 'HEAD')
        out.append(G.seam(p, out) if n in ('ARM', 'FIDDLE', 'HAND') else p)
    if k == 5:
        out.append(blink(who, 'S'))
    return C.compose([(rows, x, y) for x, y, rows in out])


def act(who, clip, f, k):
    return hammer(k) if clip == 'hammer' else play(k) if clip == 'play' else idle(who, f, k, bare=True)


# ---- the walk: one rig, eight steps, 3 px of ground a frame -------------------------------------------------------------
# facing E, the left px of a leg's rows 50 to 57 (from x20) at each step, and which boot is under it: 1 the heel lands, 2 the weight comes
# on, 3 under him, 4 behind, 5 the heel up with the toe still down, 6 to 8 through the air
PATH = [((0, 1, 2, 3, 4, 5, 6, 6), 'HEEL', 0), ((0, 1, 2, 3, 3, 4, 4, 4), 'FLAT', 0), ((0, 0, 0, 1, 1, 1, 1, 1), 'FLAT', 0),
        ((0, 0, 0, -1, -1, -2, -2, -2), 'FLAT', 0), ((0, 0, 0, -1, -2, -3, -4, -5), 'TOE', 0), ((0, 0, 0, -1, -3, -5, -6, -6), 'HANG', -1),
        ((0, 0, -1, -2, -3, -4, -5, -5), 'HANG', -2), ((0, 1, 2, 3, 4, 4, 4, 4), 'HEEL', -1)]
STEP = W.STEP                                                 # facing us and away: the sole's row, one table for every man
# an arm at his side, swung: px sideways for each row from the shoulder down (forward is +), and the rows its bend takes out
SWING = {'mid': ((0,), ()), 'fwd1': ((0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4), ()), 'fwd2': ((0, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8), (6, 9)),
         'back1': ((0, 0, 0, 0, -1, -1, -2, -2, -3, -3, -4), ()), 'back2': ((0, 0, 0, -1, -2, -3, -4, -5, -6, -7, -7), (6, 9))}
# a child's short arm: the fist goes as one piece, or the pebble in it is drawn out to a blade
SHORT = {'mid': ((0,), ()), 'fwd1': ((0, 0, 0, 1, 1, 2), ()), 'fwd2': ((0, 0, 1, 2, 3, 4, 5), (4,)),
         'back1': ((0, 0, 0, -1, -1, -2), ()), 'back2': ((0, 0, -1, -2, -3, -4, -5), (4,))}
SIDE = ['back2', 'back1', 'mid', 'fwd1', 'fwd2', 'fwd1', 'mid', 'back1']       # the near arm, while the near leg goes 1 to 8
FRONT = ['back', 'back', 'mid', 'fwd', 'fwd', 'fwd', 'mid', 'back']            # an arm facing us, while the leg on its side goes 1 to 8
# frames a second; the body up and down by step; the shoulders (sway) and the head on them (roll) over the planted foot; the head's own nod and
# lean; how far the arms go (rows a raised one loses; small: half a swing)
GAIT = {'gideon': {'reach': 4, 'fps': 8, 'bob': (0, 1, 0, 0), 'roll': (0, -1, -1, 0, 0, 1, 1, 0), 'back': (6, 9)},           # heavy, even
        'abel': {'reach': 5, 'fps': 9, 'bob': (0, 1, 1, 0), 'sway': (0, -1, -1, 0, 0, 1, 1, 0), 'roll': (-1, -1, -1, 0, 1, 1, 1, 0), 'back': (6, 9)},   # waddles
        'otto': {'reach': 3, 'fps': 9, 'bob': (0, 1, 0, -1), 'sway': (0, -1, -1, 0, 0, 1, 1, 0), 'roll': (-1, -1, 0, 0, 1, 1, 0, 0), 'back': (5, 8)},   # rolls
        'ezra': {'reach': 3, 'fps': 8, 'bob': (0, 1, 0, 0), 'small': 1, 'roll': (0, -1, -1, 0, 0, 1, 1, 0), 'back': (6, 8)},              # bow-legged, careful of the hen
        'wes': {'reach': 2, 'fps': 8, 'bob': (0, 1, 1, 0), 'swings': 1, 'small': 1, 'sway': (0, -1, -1, 0, 0, 1, 1, 0), 'nod': (0, 0, 1, 1), 'lean': 1, 'roll': (0,) * 8, 'back': (6, 9)},   # slouches along, the spanner swinging
        'tobias': {'reach': 2, 'fps': 11, 'low': 59, 'small': 1, 'bob': (0, 1, -1, -1), 'roll': (0, 1, 1, 0, 0, -1, -1, 0), 'back': (4, 6)},                       # bounces
        'bram': {'reach': 3, 'fps': 10, 'bob': (0, 1, 0, -1), 'roll': (0,) * 8, 'back': (4, 6)},                     # light on his toes
        'corwin': {'reach': 3, 'fps': 7, 'bob': (0, 1, 1, 0), 'nod': (0, 0, 1, 0), 'small': 1, 'lean': 1, 'roll': (0, -1, -1, 0, 0, 1, 1, 0), 'back': (6, 9)},      # drifts along, flares flapping
        'finn': {'reach': 2, 'fps': 11, 'short': 1, 'low': 59, 'bob': (0, 1, -1, -1), 'roll': (0,) * 8, 'back': (3, 5)},                                        # skips
        'lyle': {'reach': 3, 'fps': 8, 'right': 1, 'swings': 1, 'hem': 4, 'bob': (0, 1, 0, 0), 'small': 1, 'roll': (0,) * 8, 'back': (6, 9)},                                # upright, on his rounds
        'quinn': {'reach': 2, 'fps': 8, 'tuck': 1, 'hem': 5, 'low': 59, 'bob': (0, 1, 0, 0), 'small': 1, 'lean': 1, 'roll': (0,) * 8, 'back': (6, 9)},                    # small steps under a long coat
        'hob': {'reach': 3, 'fps': 8, 'low': 59, 'wide': 1.3, 'both': 'EW', 'bob': (0, 1, 0, 0), 'sway': (0, -1, -1, 0, 0, 1, 1, 0), 'roll': (0, -1, -1, 0, 0, 1, 1, 0), 'back': (6, 9)},   # both hands on the pot, not a drop spilt
        'moss': {'reach': 4, 'fps': 9, 'low': 59, 'both': 'E', 'hem': 3, 'bob': (0, 1, 1, 0), 'lean': 1, 'roll': (0,) * 8, 'back': (6, 9)},                      # long quiet strides
        'dunn': {'reach': 3, 'fps': 8, 'bob': (0, 1, 1, 0), 'nod': (1, 1, 1, 0), 'lean': 1, 'small': 1, 'roll': (0,) * 8, 'back': (6, 8)}}             # trudges
WALKS = {'dunn': {'S': 'TORSO ARM_L ARM_R HEAD HAT', 'N': 'TORSO ARM_L ARM_R HEAD HAT', 'E': 'BODY ARM HEAD HAT', 'W': 'BODY ARM HEAD HAT'},
         'corwin': {f: 'BODY TOOL ARM HEAD HAT' if f == 'E' else 'BODY TOOL ARM_HOLD HEAD HAT' if f == 'W' else 'BODY ARM_L TOOL ARM_R HEAD HAT' for f in 'SENW'},
         'finn': {f: 'BODY ARM HEAD' if f in 'EW' else 'BODY ARM_L ARM_R HEAD' for f in 'SENW'},
         'lyle': {f: 'BODY TOOL ARM HEAD' if f in 'EW' else 'BODY ARM_L TOOL ARM_R HEAD' for f in 'SENW'},
         'quinn': {f: 'BODY ARM HEAD' if f in 'EW' else 'BODY ARM_L ARM_R HEAD' for f in 'SENW'},
         'wes': {'S': 'BODY ARM_L TOOL ARM_R HEAD', 'N': 'BODY ARM_L TOOL ARM_R HEAD', 'E': 'TOOL BODY ARM HEAD', 'W': 'BODY TOOL ARM HEAD'}}      # his hand out of his pocket
HIP = {'gideon': 49, 'abel': 52, 'otto': 52, 'dunn': 52, 'ezra': 47, 'wes': 47, 'tobias': 54, 'bram': 49, 'corwin': 50, 'finn': 55, 'lyle': 54, 'quinn': 56, 'hob': 53, 'moss': 52}      # the last row of the body that goes on over the legs
DIM = str.maketrans('NZq', 'MYn')


def cut(p, a, b):
    x, y, rows = full(p)
    a, b = max(a, y), min(b, y + len(rows) - 1)
    return 0, a, rows[a - y:b - y + 1] if b >= a else []


def far(p):
    return W.far(p)


def leg(who, i, black=False):
    """one leg facing E at step i (0 to 7)"""
    path, boot, dy = PATH[i]
    top = HIP[who] - 2
    _, y0, rows = full(join(g(who, 'LEG', 'E'), g(who, boot, 'E')))
    out = []
    for j, r in enumerate(rows):
        d = round(path[max(0, min((y0 + j - top) * 7 // (57 - top), 7))] * GAIT[who].get('wide', 1))
        out.append(('.' * d + r)[:FW] if d >= 0 else r[-d:] + '.' * -d)
    if dy:                                                   # in the air the knee takes the row
        del out[4:4 - dy]
    return shod(who, closed((0, y0, out)), black)


def foot(who, f, q, i, black=False):
    """a leg facing us or away: planted (the standing one) or in the air, long enough to go up under the hem"""
    air = i in (4, 5, 6) if q == 'L' else (i + 4) % 8 in (4, 5, 6)
    body = full(g(who, 'LEGS', f) or g(who, 'BODY', f))      # (who stands with his weight on one leg walks on another pair)
    lo, hi = (0, 24) if q == 'L' else (24, FW)
    only = lambda p: (0, p[1], ['.' * lo + r[lo:hi] + '.' * (FW - hi) for r in p[2]])
    hip = HIP[who]
    low = only(cut(body, hip + 1, SOLE))
    if air:
        a = full(g(who, 'AIR_L', f))
        if q == 'R':
            a = full(G.turn(a, 47))
            a = a[0], a[1], [r.translate(DIM) for r in a[2]]
        return shod(who, (0, hip - 6, [low[2][0]] * (a[1] - hip + 6) + a[2]), black)
    return shod(who, (0, hip - 6, [low[2][0]] * 7 + low[2]), black)


def hem(who, p, dx):
    """his body down to the hip; the last rows of a long coat go with the step"""
    p = cut(p, 0, HIP[who])
    n = GAIT[who].get('hem')
    if not n or not dx:
        return p
    x, y, rows = full(p)
    return closed((0, y, [(('.' + r)[:FW] if dx > 0 else r[1:] + '.') if y + j > HIP[who] - n else r for j, r in enumerate(rows)]))


def walk(who, f, k, black=False):
    """step k (1 to 8)"""
    i, L = k - 1, []
    gait = GAIT[who]
    up, roll = gait['bob'][i % 4], gait['roll'][i]
    names = (WALKS.get(who) or (EMPTY.get(who, REST[who]) if black else REST[who]))[f].split()
    if black:
        names = [n for n in names if n not in LOAD]
    away = 'W' if gait.get('right') else 'E'                 # the facing in which the hand with the load is the far one
    held = next((n for n in names if n in LOAD), None)       # a hammer that heavy (or a hen) doesn't swing: it goes a px with his step
    sway = gait.get('sway', (0,) * 8)[i]
    names = [n for n in names if n != 'ARM_FAR']

    def put(p, dx=0, dy=0, over=False, n=''):
        p = shifted(inked(n, p, f), dx, dy)
        if over:
            p = G.seam(p, [(a, b, r) for r, a, b in L])
        L.append((p[2], p[0], p[1]))

    if f in 'EW':
        face_w = (lambda p: G.turn(p)) if f == 'W' else (lambda p: p)
        near, back = SIDE[i], SIDE[(i + 4) % 8]
        arm = g(who, 'ARM', 'E') if not black else bare(who)
        ahead = lambda a: (1 if f == 'E' else -1) * gait['reach'] * (a[:3] == 'fwd')      # the far shoulder comes round, so its hand shows
        slow = (0, 1, 1, 0, 0, -1, -1, 0)[i] * (1 if f == 'E' else -1)
        lean = gait.get('lean', 0) * (1 if f == 'E' else -1)
        small = lambda a: a.replace('2', '1') if gait.get('small') else a
        near, back = small(near), small(back)
        spare = bare(who)
        swing = SHORT if gait.get('short') else SWING
        hand = lambda a: SWING[a][0][-1] * (1 if f == 'E' else -1)
        if held and gait.get('swings'):                      # a light tool goes with its hand
            if f == away:
                put(thing(who, held, f), ahead(back) + hand(back) - (13 if f == 'E' else -13), up)
            put(far(face_w(bend(arm, *swing[back]))), ahead(back), up)
        elif held and f == away:
            put(thing(who, held, f), slow, up)
            put(part(who, 'ARM_FAR', f), slow, up, True)
        elif not (gait.get('tuck') and back[:4] == 'back') and (black or f not in gait.get('both', '')):  # (a long coat hides the far hand as it goes back)
            if not (f == 'W' and not black and g(who, 'PEEK_fwd2', 'W')):
                put(far(face_w(bend(arm if f == 'W' else spare, *swing[back]))), ahead(back), up)
            peek = f == 'W' and not black and g(who, 'PEEK_' + back, 'W')      # his other hand is on the strap: the far one comes and goes before him
            if peek:
                put(far(peek), 0, up)
        put(far(face_w(leg(who, (i + 4) % 8, black))))
        put(face_w(leg(who, i, black)), over=True)
        for n in names:
            if n == 'BODY':
                put(hem(who, part(who, n, f), (0, -1, -1, 0)[i % 4] * (1 if f == 'E' else -1)), 0, up)
            elif n == 'ARM':
                put(face_w(bend(arm if f == 'E' else spare, *swing[near])), 0, up, True)
            elif n in LOAD + HOLD:
                if f != away:
                    put(thing(who, n, f, black), hand(near) if gait.get('swings') else slow, up, n != 'TOOL')
            else:
                top = n in ('HEAD', 'HAT', 'CROWN')
                put(thing(who, n, f, black), lean * top, up + (top and gait.get('nod', (0,) * 4)[i % 4]), n in ('ARM_UP', 'SACK', 'CREEL'), n)
        return C.compose(L)
    low = gait.get('low', 0)                                  # (legs of six rows can't lift a boot four)
    sole = {'L': max(STEP[f][i], low), 'R': max(STEP[f][(i + 4) % 8], low)}
    for q in sorted('LR', key=lambda q: sole[q]):             # the leg nearer to us last
        put(foot(who, f, q, i, black), 0, sole[q] - SOLE)
    a = {'L': FRONT[i], 'R': FRONT[(i + 4) % 8]}
    if f == 'N':                                              # from behind, the arm that goes back is the one that comes toward us
        a = {q: {'back': 'fwd', 'fwd': 'back', 'mid': 'mid'}[v] for q, v in a.items()}
    side = lambda n: n[-1] if f == 'S' else {'L': 'R', 'R': 'L'}[n[-1]]       # his ARM_L is on the viewer's right from behind
    for n in names:
        if n in ('BODY', 'TORSO'):
            put(hem(who, part(who, n, f), (0, 1, 1, 0, 0, -1, -1, 0)[i]), sway, up)
        elif n in ('ARM_L', 'ARM_R'):
            pose = a[side(n)]
            p = thing(who, n, f, black)
            s = 1 if side(n) == 'L' else -1
            if pose == 'fwd':
                p = bend(p, (0, 0, 0, 0, 0) + (s,) * 9)
            elif pose == 'back':
                p = bend(p, (0,), gait['back'])
            put(p, sway, up, True)
        elif n == 'TOOL':
            pose = a['R' if (f == 'S') == (away == 'E') else 'L']
            s = -1 if (f == 'S') == (away == 'E') else 1
            put(thing(who, n, f, black), sway + (s if pose == 'fwd' else 0), up - (len(gait['back']) if pose == 'back' else 0))
        else:
            top = n in ('HEAD', 'HAT', 'CROWN')
            inner = (n in ('SACK', 'ARM_UP', 'CREEL', 'ARM_C', 'HEN', 'ARM_H', 'BOOK', 'ARM_B')) * (-1 if f == 'S' else 1)      # what sticks out keeps clear of the frame's edge
            put(thing(who, n, f, black), sway + inner + roll * top, up + (top and gait.get('nod', (0,) * 4)[i % 4]), n in ('SACK', 'ARM_UP', 'CREEL', 'ARM_C', 'HEN', 'ARM_H', 'BOOK', 'ARM_B'), n)
    return C.compose(L)


def sealed(ch):
    """where two parts part company and leave a fill open to the air, that px is line: its fill's dark one"""
    ch = ch.copy()
    for _ in range(2):
        for x, y, c in P.edges(ch):
            ch[y, x] = G.INK[G.SLOT[c]][1] if c in G.SLOT else 'o'
    return ch


def frame(who, f, k, clip='walk', black=False):
    MOURN[0] = bool(black)
    try:
        return framed(who, f, k, clip, black)
    finally:
        MOURN[0] = False


def framed(who, f, k, clip, black):
    if clip in ('hammer', 'free', 'play'):
        return sealed(act(who, clip, f, k))
    if clip in ('use', 'sup'):
        ch = use(who, f, k, black, clip == 'sup')
        return sealed(ch) if k < 4 else ch
    ch = sealed(walk(who, f, k, black) if clip == 'walk' and k else sit(who, f, k, black) if clip == 'sit' else idle(who, f, k, black))
    return ch


def rgba(who, f, k=0, clip='idle', black=False):
    return C.render(frame(who, f, k, clip, black), P.palette(who, black))


# ---- the sheets in the game --------------------------------------------------------------------------------------------
def sheet(who, black):
    acts, top = ACTS.get(who, []), 12 if who in SITS else 8
    poses = [(c, f) for c in (('use', 'sup') if who in SITS else ('use',)) for f in 'NWSE'] if who in POSED else []
    im = Image.new('RGBA', (9 * FW, (top + len(acts) + len(poses)) * FH), (0, 0, 0, 0))
    for r, (clip, f) in enumerate(poses):
        for k in range(8):
            im.paste(Image.fromarray(rgba(who, f, k, clip, black)), (k * FW, (top + len(acts) + r) * FH))
    for r, (clip, f, n) in enumerate(acts):                  # (nobody hammers or fiddles at a funeral: there he stands)
        for k in range(n):
            im.paste(Image.fromarray(rgba(who, f, *((k % 4, 'idle', True) if black else (k, clip)))), (k * FW, (top + r) * FH))
    for r, f in enumerate('NWSE'):
        for k in range(9):
            im.paste(Image.fromarray(rgba(who, f, k, 'walk', black)), (k * FW, r * FH))
        for k in range(4):
            im.paste(Image.fromarray(rgba(who, f, k, 'idle', black)), (k * FW, (4 + r) * FH))
            if who in SITS:
                im.paste(Image.fromarray(rgba(who, f, k, 'sit', black)), (k * FW, (8 + r) * FH))
    return im


def table(who):
    """what src/people3.js needs to know of his poses: the first row standing and seated, how much lower he sits, the hand's places S N E W"""
    top = (12 if who in SITS else 8) + len(ACTS.get(who, []))
    js = lambda hang: ','.join('%s:%s' % (p, str([grip(who, f, p, False, hang) for f in 'SNEW']).replace(' ', '')) for p in POSES)
    return 'use:{row:%d,%s%s,hang:{%s}}' % (top, 'sit:%d,dy:%d,' % (top + 4, DOWN.get(who, 3)) if who in SITS else '', js(False), js(True))


def install(who, out=OUT):
    os.makedirs(out, exist_ok=True)
    for w in who:
        for black, tail in ((False, ''), (True, '_black')):
            sheet(w, black).save(os.path.join(out, w + tail + '.png'), optimize=True)
            print('wrote', os.path.join(out, w + tail + '.png'))


# ---- checks ---------------------------------------------------------------------------------------------------------------
def planted(who, f, k):
    """facing E or W: the first and last px on the ground"""
    xs = np.where(frame(who, f, k)[SOLE] != '.')[0]
    return [(int(r[0]), int(r[-1])) for r in np.split(xs, np.where(np.diff(xs) > 1)[0] + 1)] if len(xs) else []


def neck(a):
    """rows between the crown and the belt where the ground shows through him: a row with next to nothing in it, or a slit a row or two high with
    him above it and below. a: one frame, True where it is opaque"""
    ys = np.where(a.any(1))[0]
    if len(ys) < 20:
        return []
    solid = a[:, 14:34].sum(1) >= 6                          # (the crown: not a hammer held over it)
    top = next((y for y in range(56) if solid[y:y + 8].all()), ys[0])
    belt = top + (ys[-1] - top) * 6 // 10
    head = a[top:top + (ys[-1] - top) * 4 // 10]
    c = int(round(np.nonzero(head)[1].mean()))
    lo, hi, out = max(0, c - 7), c + 8, []
    for y in range(top + 8, belt):
        band = a[y, lo:hi]
        slit = [x for x in range(lo, min(hi, a.shape[1])) if not a[y, x] and a[y - 2:y, x].any() and a[y + 1:y + 3, x].any()]
        if band.sum() < 4 or len(slit) > 4 and slit[-1] - slit[0] == len(slit) - 1:
            out.append(int(y))
    return out


def gaps(files):
    """every frame of the sheets given (48 x 64 a frame): no grass through anybody's neck"""
    bad = 0
    for q in files:
        a = np.array(Image.open(q).convert('RGBA'))[..., 3] > 0
        for r in range(a.shape[0] // FH):
            for k in range(a.shape[1] // FW):
                rows = neck(a[r * FH:(r + 1) * FH, k * FW:(k + 1) * FW])
                if rows:
                    bad += 1
                    print('   FAIL %s row %d frame %d: see-through at px rows %s' % (os.path.basename(q), r, k, rows))
    print('%d sheets, %s' % (len(files), 'nobody is see-through' if not bad else '%d frames see-through' % bad))
    return bad


def check(who, sheets=True):
    bad = 0

    def fail(*a):
        nonlocal bad
        bad += 1
        print('   FAIL', *a)
    for w in who:
        pals = [P.palette(w, b) for b in (False, True)]
        size, firm = [], []
        for f in 'SENW':
            rest = frame(w, f, 0)
            for black in (False, True):
                for clip, k in [('idle', i) for i in range(4)] + [('walk', i) for i in range(1, 9)] + [('sit', i) for i in range(4 * (w in SITS))] + \
                        [(c, i) for c, fc, n in ACTS.get(w, []) if fc == f and not black for i in range(n)]:
                    ch = frame(w, f, k, clip, black)
                    miss = set(ch.ravel()) - set(pals[black]) - {'.'}
                    if miss:
                        fail(w, f, clip, k, 'letters with no colour', miss)
                    e = P.edges(ch)
                    if e:
                        fail(w, f, clip, k, 'black' if black else '', 'a fill open to the outside', e[:6])
                    ys, xs = np.nonzero(ch != '.')
                    if ys.min() < 1 or xs.min() < 0 or (ch[:, 0] != '.').any() or (ch[:, -1] != '.').any():
                        fail(w, f, clip, k, 'touches the frame\'s edge')
                    if neck(ch != '.'):
                        fail(w, f, clip, k, 'black' if black else '', 'the ground shows through him, rows', neck(ch != '.'))
                    if clip != 'walk' and ys.max() != SOLE:
                        fail(w, f, clip, k, 'the soles are on row', ys.max())
                    if clip != 'walk' and k and (f != 'N' or k != 3) and not (ch != frame(w, f, 0, clip, black)).any():
                        fail(w, f, clip, k, 'does not move')
            ys, xs = np.nonzero(rest != '.')
            size.append('%s %d x %d' % (f, ys.max() - ys.min() + 1, xs.max() - xs.min() + 1))
            op, side = np.pad(rest != '.', 1), ([], [])
            for _, x, y, c in C.lint(rest, edge_ok=set()):
                side[bool(op[y + 1, x + 2] and op[y + 2, x + 1])].append(P.lstar(pals[0][c]))
            firm.append('%d/%d%%' % (100 * np.mean(np.array(side[0]) < 16), 100 * np.mean(np.array(side[1]) < 22)))
            if np.mean(np.array(side[0]) < 16) < 0.85:
                fail(w, f, 'the line lets go on his weight side', firm[-1])
            if f in 'EW':                                    # the near foot, from the step it is flat to the step it leaves
                s = 1 if f == 'E' else -1
                back = [planted(w, f, k) for k in (2, 3, 4)]
                heel = [(min(a for a, _ in r) if s == 1 else max(b for _, b in r)) for r in back[1:]]
                if heel[0] - heel[1] != s * round(GROUND * GAIT[w].get('wide', 1)):
                    fail(w, f, 'the planted foot slides', back)
        print('%-7s %s; line, weight / lit side: %s; %d frames a second' % (w, ', '.join(size), ' '.join(firm), GAIT[w]['fps']))
        if sheets and w in IN_GAME:
            for black, tail in ((False, ''), (True, '_black')):
                q = os.path.join(OUT, w + tail + '.png')
                if not os.path.exists(q) or (np.array(Image.open(q).convert('RGBA')) != np.array(sheet(w, black))).any():
                    fail(w + tail + '.png is not what this file draws: run install')
    print('outlines: how far apart each pair is')
    others = [w for w in P.PEOPLE + WHO if w not in who] + ['her']
    for f in 'SENW':
        m = {w: (frame(w, f, 0) if w in WHO else P.her(f) if w == 'her' else P.frame(w, f)) != '.' for w in list(who) + others}
        d = {(a, b): 100 * (1 - (m[a] & m[b]).sum() / (m[a] | m[b]).sum()) for i, a in enumerate(who) for b in list(who)[i + 1:] + others}
        print('  %s nearest: %s' % (f, ', '.join('%s-%s %d%%' % (a, b, v) for (a, b), v in sorted(d.items(), key=lambda t: t[1])[:5])))
        for k, v in d.items():
            if v < 15:
                fail(f, 'two outlines under 15% apart', k)
    return bad


if __name__ == '__main__':
    cmd, rest = (sys.argv[1] if len(sys.argv) > 1 else ''), sys.argv[2:]
    if cmd == 'check':
        n = check(rest[0].split(',') if rest else WHO)
        print('clean' if not n else '%d problems' % n)
        sys.exit(1 if n else 0)
    elif cmd == 'gaps':
        import glob
        sys.exit(1 if gaps(rest or sorted(glob.glob(os.path.join(OUT, '*.png')))) else 0)
    elif cmd == 'install':
        install(rest[0].split(',') if rest else IN_GAME)
    elif cmd == 'table' and rest:
        print('\n'.join(table(w) for w in rest))
    elif cmd == 'review' and rest:
        import people_t_judge as J
        J.review(rest[0], rest[1].split(',') if len(rest) > 1 else WHO[:4])
    else:
        sys.exit(__doc__)
