#!/usr/bin/env python3
"""people_t.py: the rest of the town's men on the reset's body, one careful round each (P3, breadth; artist B).

    python3 -I people_t.py check [who,who]            grids, edges, soles, outlines apart, the walks, the sheets in the game
    python3 -I people_t.py gaps [sheet.png ...]       no see-through row between a head and a belt, in any frame (all of spr/v3/people by default)
    python3 -I people_t.py review <folder> [who,who]  the critic's folder for a group (brief.txt included)
    python3 -I people_t.py looks <folder> <who,who> <letters>  the folder that only asks: good to look at? anything deformed? (people_t_judge.py)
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
ROWS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../src/people3.js')
FW, FH, SOLE, GROUND = 48, 64, 61, 3
WHO = ['gideon', 'abel', 'otto', 'dunn', 'ezra', 'wes', 'tobias', 'bram', 'corwin', 'finn', 'lyle', 'quinn', 'hob', 'moss']
IN_GAME = WHO                                                 # whose sheets are in the game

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
    'trousers.forge': [B1, mix(B2, T('cloth', 'navy', 2), 0.3), mix(B3, T('cloth', 'navy', 3), 0.3), mix(mix(B3, B4, 0.6), T('cloth', 'navy', 4), 0.35)],      # Gideon's: the light step blue as well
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
    'plaid.red': [mix(mix(T('cloth', 'oxblood', 1), T('cloth', 'red', 1), 0.6), T('cloth', 'red', 2), 0.45), mix(T('cloth', 'red', 1), T('cloth', 'red', 2), 0.6), mix(T('cloth', 'red', 2), T('cloth', 'red', 3), 0.7), T('cloth', 'red', 4)],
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
    'hair.bowl': ['#2f2b2f', '#4a4547', '#6b6463', '#938a86', '#bfb6ac'],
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
    'coat.char.black': ['#221c20', mix(B2, T('cloth', 'grey', 1), 0.6), mix(T('cloth', 'grey', 1), T('cloth', 'grey', 2), 0.35), mix(T('cloth', 'grey', 2), T('cloth', 'grey', 3), 0.3)],      # (the same, with the black cloth's own line)
    'collar.white': [T('cloth', 'white', 1), T('cloth', 'white', 2), T('cloth', 'white', 4)],
    'star.dim': [B1, T('cloth', 'grey', 2), T('cloth', 'grey', 3)],
})
P.LOOK.update({
    'gideon': {'skin': 'skin.deep', 'hair': 'hair.black', 'beard': 'beard.black', 'shirt': 'linen.white', 'trousers': 'trousers.forge', 'boots': 'boots.dark',
               'coat': 'shirt.soot', 'collar': 'leather.saddle', 'hat': 'wood.haft', 'accent': 'kerchief.red'},
    'abel': {'skin': 'skin.tan', 'hair': 'hair.dusty', 'beard': 'beard.dark', 'shirt': 'sacking', 'trousers': 'cornflower', 'boots': 'boots.floured',
             'coat': 'shirt.oat', 'collar': 'apron.flour', 'hat': 'cap.cream', 'accent': 'stripe.blue'},
    'otto': {'skin': 'skin.ruddy', 'hair': 'hair.white', 'beard': 'beard.dark', 'shirt': 'linen.white', 'trousers': 'trousers.navy', 'boots': 'rubber.sea',
             'coat': 'knit.mustard', 'collar': 'wicker', 'hat': 'cap.mustard', 'accent': 'gold'},
    'dunn': {'skin': 'skin.tan', 'hair': 'hair.dark', 'beard': 'beard.dark', 'shirt': 'linen.white', 'trousers': 'trousers.dunn', 'boots': 'boots.dark',
             'coat': 'coat.dunn', 'collar': 'tie.umber', 'hat': 'hat.dunn', 'accent': 'star.gold'},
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
    'quinn': {'skin': 'skin.lined', 'hair': 'hair.bowl', 'beard': 'temple.grey', 'shirt': 'linen.white', 'trousers': 'trousers.quinn', 'boots': 'boots.dark',
              'coat': 'coat.quinn', 'collar': 'linen.white', 'hat': 'cap.olive', 'accent': 'patch.white'},
    'hob': {'skin': 'skin.hearth', 'hair': 'hair.walnut', 'beard': 'beard.walnut', 'shirt': 'pot.copper', 'trousers': 'trousers.hob', 'boots': 'boots.dark',
            'coat': 'shirt.hob', 'collar': 'apron.striped', 'hat': 'cloth.red', 'accent': 'apron.stripe'},
    'moss': {'skin': 'skin.ridge', 'hair': 'hair.auburn', 'beard': 'beard.fox', 'shirt': 'wicker.pack', 'trousers': 'trousers.spruce', 'boots': 'fur.moss',
             'coat': 'hide.buckskin', 'collar': 'scarf.spruce', 'hat': 'knit.red', 'accent': 'strap.brown'},
})
# by moonlight the lightest step has to part them from the ground: a cooler one for the dark clothes (hats, coats, trouser tops, furs)
rim = lambda name, k=0.3: P.RAMPS[name][:-1] + [mix(P.RAMPS[name][-1], '#aab7c5', k)]
P.RAMPS.update({'shirt.hob': rim('shirt.viridian'), 'trousers.hob': rim('trousers.brown', 0.4), 'coat.dunn': rim('khaki'), 'trousers.dunn': rim('trousers.umber', 0.4),
                'hat.dunn': rim('hat.umber'), 'coat.quinn': ['#2f2422', '#4b3932', '#6b5344', '#9a8570'], 'trousers.quinn': ['#2a282f', '#3d4050', '#4e5a69', '#8b9096'], 'fur.moss': rim('boots.brown', 0.35),
                'trousers.school': ['#23232b', '#3e3f4a', '#5a5c69', '#80838f']})      # grey, for the boys at a funeral: shirt, arms and legs are three things
P.FUNERAL.update({
    'gideon': {'coat': 'coat.char.black', 'collar': 'apron.black', 'accent': 'collar.white', 'trousers': 'trousers.black', 'boots': 'boots.black'},
    'abel': {'coat': 'coat.black', 'collar': 'apron.black', 'trousers': 'trousers.black', 'boots': 'boots.black', 'hat': 'cap.black', 'accent': 'band.black', 'shirt': 'plaid.black'},
    'otto': {'coat': 'knit.black', 'trousers': 'trousers.black', 'boots': 'boots.black', 'hat': 'cap.black'},
    'dunn': {'coat': 'coat.black', 'collar': 'fleece.black', 'trousers': 'trousers.black', 'boots': 'boots.black', 'hat': 'cap.black', 'accent': 'star.dim'},
    'ezra': {'coat': 'plaid.mourn', 'collar': 'coat.char', 'trousers': 'trousers.black', 'boots': 'boots.black', 'hat': 'cap.black'},
    'wes': {'coat': 'plaid.mourn', 'collar': 'apron.black', 'trousers': 'trousers.school', 'boots': 'boots.black', 'accent': 'collar.white'},
    'tobias': {'coat': 'plaid.mourn', 'trousers': 'trousers.black', 'boots': 'boots.black', 'accent': 'collar.white', 'shirt': 'linen.white'},
    'bram': {'coat': 'plaid.mourn', 'collar': 'apron.black', 'trousers': 'trousers.school', 'boots': 'boots.black', 'accent': 'collar.white'},
    'corwin': {'coat': 'coat.char', 'collar': 'linen.white', 'trousers': 'trousers.black', 'boots': 'boots.black', 'hat': 'cap.black', 'accent': 'band.black'},
    'finn': {'coat': 'knit.black', 'collar': 'coat.char', 'trousers': 'trousers.school', 'boots': 'boots.black'},
    'lyle': {'coat': 'coat.char', 'collar': 'apron.black', 'trousers': 'trousers.black', 'boots': 'boots.black', 'accent': 'band.black'},
    'quinn': {'coat': 'coat.char', 'trousers': 'trousers.black', 'boots': 'boots.black'},
    'hob': {'coat': 'coat.char', 'collar': 'apron.black', 'trousers': 'trousers.black', 'boots': 'boots.black', 'accent': 'band.black'},
    'moss': {'coat': 'coat.char', 'collar': 'linen.white', 'trousers': 'trousers.black', 'boots': 'boots.black', 'accent': 'band.black'},
})
P.EYES.update({
    'gideon': {'w': '#e6ddcf', 'g': '#ffffff', 'i': '#2a1710', 'j': '#8a5230', '7': mix(P.RAMPS['skin.deep'][2], T('cloth', 'red', 4), 0.2), 'p': mix(T('skin', 'brown', 2), T('cloth', 'red', 3), 0.35), '%': mix(T('skin', 'brown', 3), T('cloth', 'red', 3), 0.4),
               '8': T('metal', 'iron', 3), '9': T('metal', 'iron', 5)},
    'abel': {'7': '#a4481c', 'K': '#d07a34', '0': T('cloth', 'brown', 1), '8': T('cloth', 'mustard', 3), '9': T('cloth', 'mustard', 5), 'w': '#f0e8da', 'g': '#ffffff', 'i': '#3a2012', 'j': '#9a6234', '%': mix(P.RAMPS['skin.tan'][2], T('cloth', 'red', 4), 0.22), 'p': mix(P.RAMPS['skin.tan'][1], T('cloth', 'red', 3), 0.4)},
    'otto': {'w': '#f0ece2', 'g': '#ffffff', 'i': '#26456a', 'j': '#6da6cc', '7': mix(P.RAMPS['skin.ruddy'][2], T('cloth', 'red', 4), 0.4), '%': mix(P.RAMPS['skin.ruddy'][1], T('cloth', 'red', 2), 0.5),
             '8': mix(T('cloth', 'denim', 3), T('cloth', 'teal', 4), 0.45), '9': mix(T('cloth', 'denim', 5), T('cloth', 'white', 4), 0.65)},
    'dunn': {'w': '#efe8da', 'g': '#ffffff', 'i': '#2f2a16', 'j': '#84804a', '7': mix(P.RAMPS['skin.tan'][2], T('cloth', 'red', 4), 0.2), 'p': mix(P.RAMPS['skin.tan'][1], T('cloth', 'red', 2), 0.35), '8': '#756b66', '9': '#a0968f', '0': mix(P.RAMPS['skin.tan'][1], T('cloth', 'brown', 2), 0.45)},
    'ezra': {'w': '#efe8da', 'g': '#ffffff', 'i': '#3b2a16', 'j': '#94793f', '7': mix(P.RAMPS['skin.weathered'][2], T('cloth', 'red', 4), 0.2), '%': mix(P.RAMPS['skin.weathered'][1], T('cloth', 'red', 2), 0.45), '8': T('cloth', 'mustard', 4)},
    'wes': {'w': '#efe8da', 'g': '#ffffff', 'i': T('cloth', 'navy', 1), 'j': T('cloth', 'denim', 4), 'p': mix(P.RAMPS['skin.tan'][1], T('cloth', 'red', 2), 0.35),
            '8': T('metal', 'iron', 3), '9': T('metal', 'iron', 5)},
    'tobias': {'i': T('cloth', 'green', 1), 'j': T('cloth', 'green', 4), 'p': mix(P.RAMPS['skin.fair'][1], T('cloth', 'red', 2), 0.4), '7': mix(P.RAMPS['skin.fair'][2], T('cloth', 'brown', 4), 0.45),
               '8': T('cloth', 'tan', 4), '9': T('cloth', 'white', 5)},
    'bram': {'i': T('cloth', 'green', 1), 'j': T('cloth', 'green', 4), 'p': mix(P.RAMPS['skin.fair'][1], T('cloth', 'red', 2), 0.4), '7': P.RAMPS['skin.fair'][2]},
    'corwin': {'w': '#efe8da', 'g': '#ffffff', 'i': '#1c3653', 'j': '#47799e', '7': mix(P.RAMPS['skin.wan'][2], T('cloth', 'red', 4), 0.2), '0': mix(P.RAMPS['skin.wan'][2], T('hair', 'grey', 1), 0.55), 'p': mix(P.RAMPS['skin.wan'][1], P.RAMPS['skin.wan'][0], 0.35),
               '9': T('metal', 'gold', 4)},
    'finn': {'w': '#efe8da', 'g': '#ffffff', 'i': '#2a1a12', 'j': '#8a5c34', '7': mix(P.RAMPS['skin.bronze'][2], T('cloth', 'red', 4), 0.2), 'p': mix(P.RAMPS['skin.bronze'][1], T('cloth', 'red', 2), 0.35), '8': '#8f857b', '9': '#d3cabc'},
    'lyle': {'i': T('cloth', 'navy', 1), 'j': T('cloth', 'denim', 3), 'p': '#94675a', 'w': '#efe8da', 'g': '#ffffff', 'K': '#8a6a3a', '8': T('cloth', 'grey', 1), '9': T('metal', 'gold', 4)},
    'quinn': {'w': '#efe8da', 'g': '#ffffff', 'i': '#2e1c10', 'j': '#8a5c34', '7': mix(P.RAMPS['skin.lined'][2], T('cloth', 'red', 4), 0.2), 'p': mix(P.RAMPS['skin.lined'][1], T('cloth', 'red', 2), 0.22), '0': mix(P.RAMPS['skin.lined'][2], T('hair', 'grey', 1), 0.35), '8': T('cloth', 'brown', 1), '9': T('wood', 'light', 4)},
    'hob': {'w': '#efe8da', 'g': '#ffffff', 'i': '#3a2012', 'j': '#9a6234', '7': mix(P.RAMPS['skin.hearth'][2], T('cloth', 'red', 4), 0.2), '%': '#a0584a', '8': '#8a7c70', '9': '#b3a596'},
    'moss': {'w': '#efe8da', 'g': '#ffffff', 'i': '#1f3f22', 'j': '#62a055', '7': mix(P.RAMPS['skin.ridge'][2], T('cloth', 'red', 4), 0.2), 'p': '#6b3630', '0': mix(P.RAMPS['skin.ridge'][2], P.RAMPS['hair.auburn'][1], 0.42),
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


def mirror(part, pivot=48):
    """an arm with its hand, turned to the other side: every stretch of sleeve and of skin stays where the mirror puts it, and inside it the colours
    keep their order, so the light still falls from the left (G.turn would put the skin at the elbow where forearm and fist lie in one row)"""
    _, y0, rows = flip(part, pivot, plain=range(64))
    kind = lambda c: None if c in '.ol' else G.SLOT.get(c, c)
    out = []
    for r in rows:
        x, new = 0, ''
        while x < len(r):
            e = x + 1
            while e < len(r) and kind(r[x]) and kind(r[e]) == kind(r[x]):
                e += 1
            new, x = new + r[x:e][::-1], e
        out.append(new)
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
        if e and name == 'BODY' and who in BENT:                              # (his far leg stays the darker one)
            a, b = split(e, 53)
            return join(flip(a), G.turn(b))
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


HAIRLINE = {'gideon': 16, 'abel': 21, 'otto': 27, 'dunn': 21, 'ezra': 24, 'wes': 19, 'tobias': 33, 'bram': 24, 'corwin': 20, 'finn': 31, 'lyle': 16, 'quinn': 21, 'hob': 19, 'moss': 21}          # facing W, the first row that is a face and not only hair
FLIP_HAT = set()
# what is drawn at rest, back to front
REST = {
    'gideon': {f: 'BODY ARM HEAD' if f in 'EW' else 'BODY ARM_L ARM_R HEAD' for f in 'SENW'},      # his hands are empty: the hammer is at the anvil (smith_t.py)
    'abel': {'S': 'ARM_L BODY SACK ARM_UP HEAD HAT', 'E': 'SACK BODY ARM HEAD HAT', 'N': 'ARM_L ARM_UP BODY SACK HEAD HAT', 'W': 'BODY HEAD HAT SACK ARM_UP'},
    'otto': {'S': 'BODY STRAP ARM_L CREEL ARM_C HEAD HAT', 'E': 'CREEL ARM_FAR BODY STRAP ARM HEAD HAT', 'N': 'BODY STRAP ARM_L CREEL ARM_C HEAD HAT', 'W': 'BODY STRAP CREEL ARM_C HEAD HAT'},
    'dunn': {'S': 'BODY HEAD HAT', 'E': 'BODY ARM_X HEAD HAT', 'N': 'BODY HEAD HAT', 'W': 'BODY ARM_X HEAD HAT'},
    'ezra': {'S': 'BODY ARM_L HEN ARM_H HEAD HAT', 'E': 'HEN ARM_FAR BODY ARM HEAD HAT', 'N': 'BODY ARM_L HEN ARM_H HEAD HAT', 'W': 'BODY HEN ARM_H HEAD HAT'},
    'wes': {'S': 'BODY ARM_P TOOL ARM_R HEAD', 'E': 'TOOL ARM_FAR BODY ARM_P HEAD', 'N': 'BODY ARM_P TOOL ARM_R HEAD', 'W': 'BODY TOOL ARM HEAD'},
    'tobias': {f: 'BODY ARM HEAD' if f in 'EW' else 'BODY ARM_L ARM_R HEAD' for f in 'SENW'},
    'bram': {'S': 'BODY ARM_L BOOK ARM_B HEAD', 'E': 'BOOK ARM_FAR BODY ARM HEAD', 'N': 'BOOK BODY ARM_L ARM_B HEAD',
             'W': 'BODY BOOK ARM_B HEAD'},
    'corwin': {'S': 'BODY ARM_P TOOL ARM_R HEAD HAT', 'E': 'TOOL ARM_FAR BODY HEAD HAT ARM', 'N': 'BODY ARM_P TOOL ARM_R HEAD HAT', 'W': 'BODY TOOL HEAD HAT ARM_HOLD'},
    'finn': {'S': 'BODY ARM_T ARM_R HEAD', 'E': 'BODY ARM_T HEAD', 'N': 'BODY ARM_T ARM_R HEAD', 'W': 'ARM_T BODY ARM HEAD'},
    'lyle': {'S': 'BODY TOOL ARM_L ARM_C HEAD', 'E': 'BODY TOOL ARM HEAD', 'N': 'BODY TOOL ARM_L ARM_C HEAD', 'W': 'TOOL ARM_FAR BODY ARM_C HEAD'},
    'quinn': {'S': 'BODY ARM_KR ARM_K HEAD', 'E': 'BODY ARM_K HEAD', 'N': 'ARM_K ARM_KR BODY HEAD', 'W': 'BODY ARM_K HEAD'},
    'hob': {'S': 'BODY POT ARM_KR ARM_K TOWEL HEAD', 'E': 'BODY POT TOWEL ARM_K HEAD', 'N': 'ARM_K ARM_KR BODY TOWEL HEAD', 'W': 'BODY POT ARM_K HEAD'},
    'moss': {'S': 'PACK BODY ARM_L ARM_S HEAD HAT', 'E': 'PACK BODY ARM HEAD HAT', 'N': 'BODY ARM_L ARM_S HEAD HAT PACK TAIL', 'W': 'PACK BODY ARM_S HEAD HAT'},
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
# by day too nobody has a thing in his hand as he stands and walks (OWNER_QUEUE 181, 183): it comes out where he works. LADEN: how he stood with it, for the pose that will have it
EMPTY.update({w: {f: 'BODY ARM HEAD HAT' if f in 'EW' else 'BODY ARM_L ARM_R HEAD HAT' for f in 'SENW'} for w in ('ezra', 'corwin') if w not in EMPTY})
FREE = ('abel', 'otto', 'wes', 'bram', 'finn', 'lyle', 'hob', 'ezra', 'corwin')
LADEN = {w: REST[w] for w in FREE}
REST.update({w: {f: v.replace('CROWN', 'HAT') for f, v in EMPTY[w].items()} for w in FREE})
EMPTY['corwin'] = {'S': 'BODY ARM_P ARM_R HEAD CROWN', 'E': 'BODY ARM HEAD CROWN', 'N': 'BODY ARM_P ARM_R HEAD CROWN', 'W': 'BODY ARM HEAD CROWN'}
EMPTY['moss'] = {f: 'BODY ARM HEAD CROWN' if f in 'EW' else 'BODY ARM_L ARM_R HEAD CROWN' for f in 'SENW'}
EMPTY['ezra'] = {f: 'BODY ARM HEAD CROWN' if f in 'EW' else 'BODY ARM_L ARM_R HEAD CROWN' for f in 'SENW'}
SHOD = {'bram': str.maketrans('4321', 'ZYXW'), 'finn': str.maketrans('4321', 'NMHG')}     # barefoot by day: black shoes for a funeral; bare knees: long trousers
SLEEVES = {'finn': str.maketrans('4321', 'qnml')}           # short sleeves by day, long ones for a funeral: all of the arm but the hand
APART = str.maketrans('lmn', 'mnq')                           # in mourning the arms a step off the coat, or arms, body and legs are one black block
LIFTED = ('wes', 'bram', 'finn', 'corwin', 'quinn')
# a thing typed for one facing and set for another: who, name, facing -> (from, dx, dy); from T: the front's turned round
SET = {('hob', 'POT', 'E'): ('S', 14, 0), ('hob', 'POT', 'W'): ('S', -14, 0), ('corwin', 'TOOL', 'E'): ('S', -1, 0), ('corwin', 'TOOL', 'W'): ('N', 10, 0), ('lyle', 'TOOL', 'E'): ('S', 10, 0), ('lyle', 'TOOL', 'W'): ('S', 5, 0),
       ('gideon', 'TOOL', 'E'): ('S', 0, -1),
       ('abel', 'SACK', 'E'): ('S', -26, 0), ('abel', 'SACK', 'W'): ('S', 0, 0), 
       ('otto', 'CREEL', 'E'): ('S', 0, 0), ('otto', 'CREEL', 'W'): ('S', -1, 0),
       ('ezra', 'HEN', 'E'): ('S', 0, 3), ('ezra', 'HEN', 'W'): ('T', 0, 5), ('wes', 'TOOL', 'E'): ('S', 0, 0), ('wes', 'TOOL', 'W'): ('S', -6, 0),
       ('bram', 'BOOK', 'E'): ('S', -3, 0), ('bram', 'BOOK', 'W'): ('S', -24, 0), ('bram', 'BOOK', 'S'): ('S', 3, 0), ('bram', 'BOOK', 'N'): ('N', -3, 0)}


def shifted(p, dx, dy=0):
    x, y, rows = full(p)
    return 0, y + dy, [('.' * dx + r)[:FW] if dx >= 0 else r[-dx:] + '.' * -dx for r in rows]


def thing(who, n, f, black=False):
    p = as_worn(who, n, f, black)
    if not black or n[:3] != 'ARM' or not p:
        return p
    x, y, rows = p
    if who in SLEEVES:
        rows = [r.translate(SLEEVES[who]) if j < len(rows) - 4 else r for j, r in enumerate(rows)]
    rows = [r.translate(APART) for r in rows] if who in LIFTED else rows
    if who == 'bram' and f in 'SN' and n in ('ARM_L', 'ARM_R'):      # (in his jacket his arms hang, they don't stand off)
        d = 1 if (n == 'ARM_L') == (f == 'S') else -1
        x, y, rows = full((x, y, rows))
        rows = [r if j < 4 else (('.' * k + r)[:FW] if (k := d if j < 7 else 2 * d) > 0 else r[-k:] + '.' * -k) for j, r in enumerate(rows)]
    return x, y, rows


def as_worn(who, n, f, black):
    if black and n == 'HEAD' and g(who, 'SAD', f):           # (a mouth that doesn't smile, a washed face)
        return join(part(who, n, f), g(who, 'SAD', f))
    if black and n in ('ARM', 'ARM_L') and g(who, 'BARE', 'E'):      # (no pebble at a funeral)
        return (G.turn(bare(who)) if f == 'W' else bare(who)) if n == 'ARM' else G.turn(part(who, 'ARM_R', f), 47)
    if black and who == 'bram' and n == 'BODY':              # (no pocket on what he wears to a funeral)
        x, y, rows = part(who, n, f)
        return x, y, [r.replace('trrrrt', 'tttttt').replace('trttrt', 'tttttt') for r in rows]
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
    return x, y, [r.translate(SHOD[who]) if y + j > HIP[who] - (who == 'finn') else r for j, r in enumerate(rows)]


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
SEATED = set(SITS) | set(W.SIT)                               # (Hollis and Silas sit in people_m3_g.py)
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
# lamp: raised with something hanging from the fist: the forearm leans outward, so that what hangs plumb below the fist is clear of it.
# both: both fists before the belly (a rope, a tray, a knife): neither arm is drawn where it hung, nor what he had in his hands. Typed: P_BOTH_S (his
# right arm; the left is the same one turned), P_BOTH_E (the near arm) and P_BOTHFAR_E (the other fist, in front of it).
FREED = {'abel': {f: 'BODY ARM HEAD HAT' if f in 'EW' else 'ARM_L ARM_R BODY HEAD HAT' for f in 'SENW'}}      # (the sack takes both his hands: he puts it down)
PAGES = (('hold', 'lift', 'raise', 'give'), ('lamp', 'both'))
POSES = PAGES[0]
HANGS = ('hold', 'give', 'lamp')                             # the poses a thing hangs from: never lift or raise, where it would hide the arm
CLIPS = {'use': (0, False), 'sup': (0, True), 'use2': (1, False), 'sup2': (1, True)}      # their rows on a sheet: which page, seated or not
FIST = {('gideon', 'hold'): {'S': (12, 40, 19, 46), 'E': (28, 40, 35, 46), 'N': (28, 40, 35, 46), 'W': (9, 40, 16, 46)},      # the box his hand is in, by facing
        ('gideon', 'lift'): {'S': (2, 27, 9, 33), 'E': (38, 27, 45, 33)},
        ('gideon', 'raise'): {'S': (3, 16, 10, 22), 'E': (37, 20, 44, 26)},
        ('gideon', 'give'): {'S': (13, 49, 27, 51), 'E': (37, 37, 45, 43), 'N': (36, 27, 42, 33)},
        ('gideon', 'lamp'): {'S': (1, 16, 8, 21), 'E': (39, 20, 46, 25)},                        # (W is E turned, N is S)
        ('hollis', 'hold'): {'S': (16, 43, 21, 48), 'E': (29, 42, 34, 47), 'N': (28, 43, 33, 48), 'W': (8, 42, 13, 47)},
        ('hollis', 'lift'): {'S': (3, 28, 8, 32), 'E': (38, 27, 43, 31)}, ('hollis', 'raise'): {'S': (3, 19, 8, 23), 'E': (41, 20, 46, 24)},
        ('hollis', 'give'): {'S': (18, 50, 27, 52), 'E': (35, 39, 42, 44), 'N': (36, 27, 41, 32)}, ('hollis', 'lamp'): {'S': (1, 20, 6, 24), 'E': (41, 24, 46, 28)},
        ('silas', 'hold'): {'S': (17, 45, 22, 50), 'E': (27, 44, 32, 49), 'N': (28, 45, 33, 50), 'W': (12, 43, 16, 48)},
        ('silas', 'lift'): {'S': (3, 27, 8, 31), 'E': (39, 27, 44, 31)}, ('silas', 'raise'): {'S': (3, 19, 8, 23), 'E': (41, 20, 46, 24)},
        ('silas', 'give'): {'S': (17, 50, 26, 52), 'E': (34, 41, 41, 46), 'N': (35, 26, 40, 30)}, ('silas', 'lamp'): {'S': (1, 20, 6, 24), 'E': (41, 24, 46, 28)},
        ('hale', 'hold'): {'S': (17, 43, 22, 48), 'E': (31, 42, 36, 47), 'N': (28, 43, 33, 48), 'W': (12, 41, 16, 46)},
        ('hale', 'lift'): {'S': (3, 25, 8, 29), 'E': (41, 25, 46, 29)}, ('hale', 'raise'): {'S': (3, 17, 8, 21), 'E': (41, 18, 46, 22)},
        ('hale', 'give'): {'S': (17, 48, 26, 50), 'E': (38, 39, 45, 44), 'N': (35, 24, 40, 28)}, ('hale', 'lamp'): {'S': (1, 18, 6, 22), 'E': (41, 22, 46, 26)},
        ('abel', 'hold'): {'S': (17, 45, 23, 50), 'E': (31, 45, 37, 50), 'N': (28, 45, 33, 50), 'W': (7, 43, 12, 48)},
        ('abel', 'lift'): {'S': (2, 27, 8, 31), 'E': (39, 27, 45, 31)}, ('abel', 'raise'): {'S': (2, 19, 8, 23), 'E': (40, 20, 46, 24)},
        ('abel', 'give'): {'S': (18, 50, 27, 52), 'E': (37, 40, 44, 45), 'N': (35, 26, 41, 30)}, ('abel', 'lamp'): {'S': (1, 20, 7, 24), 'E': (40, 24, 46, 28)},
        ('ezra', 'hold'): {'S': (16, 43, 21, 48), 'E': (25, 43, 30, 48), 'N': (28, 42, 33, 47), 'W': (10, 41, 14, 46)},
        ('ezra', 'lift'): {'S': (4, 35, 10, 39), 'E': (27, 37, 33, 41)}, ('ezra', 'raise'): {'S': (4, 28, 10, 32), 'E': (30, 31, 36, 35)},
        ('ezra', 'give'): {'S': (16, 45, 23, 49), 'E': (28, 41, 36, 46), 'N': (35, 28, 41, 32), 'W': (11, 41, 15, 46)}}
PAIR = {'gideon': {'S': ((17, 43, 23, 49),), 'E': ((28, 43, 35, 49), (33, 41, 40, 46))},
        'hollis': {'S': ((18, 46, 23, 51),), 'E': ((29, 45, 34, 50), (34, 42, 39, 47))},
        'hale': {'S': ((18, 44, 23, 48),), 'E': ((30, 44, 35, 48), (35, 42, 40, 47))},
        'silas': {'S': ((18, 46, 23, 50),), 'E': ((26, 46, 31, 50), (31, 44, 36, 49))}, 'abel': {'S': ((18, 47, 23, 52),), 'E': ((31, 47, 36, 52), (36, 44, 41, 49))}}      # both: his right fist from the front; the near one and the far one from the side
ARM_OF = {'S': 'ARM_L', 'N': 'ARM_L', 'E': 'ARM', 'W': 'ARM_FAR'}            # his right arm's name in a facing
NOD = {'give': 1}                                             # how far his head goes with it, facing E or W


PALM = {('gideon', 'give', 'S'): (22, 47), ('hollis', 'give', 'S'): (22, 47), ('silas', 'give', 'S'): (21, 47), ('hale', 'give', 'S'): (21, 45), ('abel', 'give', 'S'): (22, 47), ('ezra', 'give', 'S'): (19, 45)}                     # an open hand, palm up: where what lies on it stands
BEHIND = {('hold', 'N'), ('hold', 'W'), ('give', 'N'), ('both', 'N')}
POSED = ['gideon', 'hollis', 'silas', 'abel', 'hale', 'ezra']                                                    # whose poses go on their sheets: rows use N W S E, then (who has a sit) sup N W S E


def pages(who):
    """the pages of poses that are drawn for him"""
    return [i for i, page in enumerate(PAGES) if any(g(who, 'P_' + q.upper(), 'S') for q in page)]


def two(who, f):
    """both arms before his belly, the far one first"""
    e = lambda p: mirror(p) if f == 'W' else p
    if f in 'EW':
        return [e(far(g(who, 'P_BOTHFAR', 'E'))), e(g(who, 'P_BOTH', 'E'))]
    a = g(who, 'P_BOTH', f) or g(who, 'P_HOLD', 'N')
    return [mirror(a, 47), a]


def posed(who, f, pose, L, down=lambda p: p):
    """(his drawing, the hand alone): the parts L with his right arm in a pose instead of where it hung"""
    L0 = L
    if pose == 'both':
        L = [q for q in L if q[0][:3] != 'ARM' and q[0] not in LOAD]
        at, arms = [n for n, _ in L].index('HEAD') if not (f == 'N' and L0 and L0[0][0] == 'ARM_L') else 0, [('POSE', down(p)) for p in two(who, f)]
    else:
        name = 'P_' + pose.upper()
        arms = [('POSE', down(g(who, name, f) or (mirror(g(who, name, 'E')) if f == 'W' else mirror(g(who, name, 'S'), 47))))]
        if L[0][0] in ('LAP', 'FAR') or any(n == 'LAP' for n, _ in L):       # seated: his right arm leaves his lap, the other stays there
            i = [i for i, (n, _) in enumerate(L) if n == 'ARM']
            if f != 'W':
                L = [q for k, q in enumerate(L) if k != i[-1 if f == 'N' else 0]]
        else:
            L = [q for q in L if q[0] != ARM_OF[f]]
            if (who, f) == ('hale', 'E'):                    # his book stays in his other hand, a little lower, on the far side of him
                L = [('BOOK', shifted(p, 0, 3)) for n, p in L if n == 'BOOK'] + [q for q in L if q[0] != 'BOOK']
        at = 0 if f == 'W' or (f, pose) == ('N', 'hold') and L0[0][0] == 'ARM_L' else len(L) if f == 'E' and pose in ('lift', 'raise', 'lamp') else [n for n, _ in L].index('HEAD')
    L = L[:at] + arms + L[at:]
    lean = NOD.get(pose, 0) * (1 if f == 'E' else -1 if f == 'W' else 0)
    out, mine = [], []
    for n, p in L:
        if n in ('HEAD', 'HAT', 'CROWN') and lean:
            p = shifted(p, lean, 0)
        p = inked(n, p, f)
        out.append(G.seam(p, out) if (n in ('POSE', 'BOO', 'HEN') or n[:3] == 'ARM') and out and not (n == 'ARM' and f == 'N') else p)
        if n == 'POSE':
            mine.append((out[-1][2], out[-1][0], out[-1][1]))
    whole, mine = C.compose([(rows, x, y) for x, y, rows in out]), C.compose(mine)
    only = np.full_like(whole, '.')
    for a, b, c, d in boxes(who, f, pose, down) if (pose, f) != ('both', 'N') else []:
        box = np.s_[b:d + 1, a:c + 1]
        only[box] = np.where(whole[box] == mine[box], mine[box], '.')
    return whole, only


def boxes(who, f, pose, down=lambda p: p):
    """the box his hand is in, or both of them: his right one first, from the side the near one, then the one in front"""
    over = lambda q, m: (m - q[2], q[1], m - q[0], q[3])
    if pose == 'both':
        near = PAIR[who]['E' if f in 'EW' else 'S']
        L = [over(q, 48) for q in near] if f == 'W' else list(near) if f == 'E' else [near[0], over(near[0], 47)][::1 if f == 'S' else -1]
    else:
        L = FIST[who, pose]
        L = [L[f] if f in L else over(L['E'], 48) if f == 'W' else over(L['S'], 47)]
    dy = down((0, 0, ['.']))[1]
    return [(a, b + dy, c, d + dy) for a, b, c, d in L]


def hand_box(who, f, pose, down=lambda p: p):
    q = np.array(boxes(who, f, pose, down))
    return tuple(int(v) for v in (*q[:, :2].min(0), *q[:, 2:].max(0)))


def pair(who, f):
    """both: the middle of each fist, [x, y, x2, y2]: his right one first, from the side the near one, then the one in front"""
    return [int(v) for a, b, c, d in boxes(who, f, 'both') for v in ((a + c) // 2 - 24, (b + d) // 2 - 60)] + [1] * (f == 'N')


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


# Hale, Hollis and Silas were drawn first, in people_m3_g.py, and walk in people_m_w.py: their arms have other names there (his right arm is ARM_L from the
# front and behind, ARM from the side; facing W it is the far one)
RENAME = {'hollis': {'ARM_HIP': 'ARM_L', 'ARM_HANG': 'ARM_R', 'ARMS': 'ARM'}, 'hale': {'ARM_HANG': 'ARM_L', 'ARM_BOOK': 'ARM_B'}, 'silas': {'ARM_HANG': 'ARM_L', 'ARM_SPADE': 'ARM_R'}}


def first_men(who, f, black=False, seat=False):
    """their parts at rest, or on a chair, by the names used here"""
    if seat:
        L = list(W.SIT[who][f])
        if who == 'silas' and f == 'S':                      # his hands are clasped: one lets go, the other stays on his knee
            i = [i for i, (n, _) in enumerate(L) if n == 'ARM']
            L[i[-1]] = ('HAND', inked('ARM', g(who, 'SIT_ONE', 'S'), f))
        return L
    return [('ARM_HOLD' if n[:3] == 'ARM' and f == 'W' else RENAME[who].get(n, n), p) for n, p in W.parts(who, f, black)]


def use(who, f, k, black=False, seat=False, page=0):
    """frames 0 to 3: the poses of the page; 4 to 7: the hand alone"""
    if k % 4 >= len(PAGES[page]):
        return np.full((FH, FW), '.')
    pose = PAGES[page][k % 4]
    if who in RENAME:
        return posed(who, f, pose, first_men(who, f, black, seat), (lambda p: shifted(p, 0, DOWN.get(who, 3))) if seat else lambda p: p)[k // 4]
    if seat:
        return sit(who, f, 0, black, pose)[k // 4]
    names = (EMPTY.get(who, REST[who]) if black else FREED.get(who, REST[who]))[f].split()
    L = [(n, thing(who, n, f, black)) for n in names]
    return posed(who, f, pose, [(n, shod(who, p, black) if n == 'BODY' else p) for n, p in L if p is not None])[k // 4]


# ---- what one scene asks of one man ------------------------------------------------------------------------------------------
# more rows under his others, on the day's sheet: (clip, facing, frames). Gideon at his anvil: smith_t.py, a row behind the anvil and a row
# before it for each. free: Abel without his sack. play: Abel's fiddle: four strokes of the bow, the bow held still, the blink.
# In people3.js: clips:{hammer:{S:[row, frames],...}}
ACTS = {'gideon': [('smith_t', f, n) for f, n in (('S', 9), ('S', 9), ('S', 8), ('S', 8), ('E', 9), ('E', 9), ('E', 8), ('E', 8), ('W', 8), ('W', 8), ('N', 8), ('N', 9), ('S', 9))],
        'abel': [('free', f, 4) for f in 'NWSE'] + [('play', 'S', 6)]}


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
    return play(k) if clip == 'play' else idle(who, f, k, bare=True)


# ---- the walk: one rig, eight steps, 3 px of ground a frame -------------------------------------------------------------
# facing E, the left px of a leg's rows 50 to 57 (from x20) at each step, and which boot is under it: 1 the heel lands, 2 the weight comes
# on, 3 under him, 4 behind, 5 the heel up with the toe still down, 6 off the ground, 7 PASSING: the knee before him, the foot by the standing
# ankle, 8 out in front (without the 7th he hops: feet_track.py)
PATH = [((0, 1, 2, 3, 4, 5, 6, 6), 'HEEL', 0), ((0, 1, 2, 3, 3, 4, 4, 4), 'FLAT', 0), ((0, 0, 0, 1, 1, 1, 1, 1), 'FLAT', 0),
        ((0, 0, 0, -1, -1, -2, -2, -2), 'FLAT', 0), ((0, 0, 0, -1, -2, -3, -4, -5), 'TOE', 0), ((0, 1, 1, 0, -1, -3, -4, -4), 'HANG', -2),
        ((0, 2, 3, 4, 4, 3, 1, -1), 'HANG', -2), ((0, 1, 2, 3, 4, 5, 5, 5), 'HEEL', -1)]
STEP = W.STEP                                                 # facing us and away: the sole's row, one table for every man
# an arm at his side, swung: px sideways for each row from the shoulder down (forward is +), and the rows its bend takes out
# who has been drawn again with an elbow in his swing; the others walk as they stand in the game until their turn comes
ELBOW = ('bram', 'lyle', 'wes')                                # whose arm bends in the walk too
BENT = ('gideon', 'abel', 'otto', 'hob', 'moss', 'ezra', 'dunn', 'corwin', 'quinn', 'tobias')
# (the elbow: back, the upper arm goes and the forearm hangs from it; forward, the upper arm hangs and the forearm goes)
SWING = {'mid': ((0,), ()), 'fwd1': ((0, 0, 0, 0, 0, 1, 1, 2, 3, 4, 4), ()), 'fwd2': ((0, 0, 0, 0, 1, 2, 3, 4, 6, 7, 8), (5, 9)),
         'far1': ((0, 0, 0, 0, 1, 2, 4, 6, 8, 9, 10), (9,)), 'far2': ((0, 0, 0, 0, 1, 2, 4, 6, 8, 9, 10), (5, 9)),
         'back1': ((0, 0, -1, -1, -2, -3, -3, -4, -4, -4, -4), ()), 'back2': ((0, -1, -2, -3, -4, -5, -6, -7, -7, -8, -8), (5, 9))}
ROD = {'mid': ((0,), ()), 'fwd1': ((0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4), ()), 'fwd2': ((0, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8), (6, 9)),
       'back1': ((0, 0, 0, 0, -1, -1, -2, -2, -3, -3, -4), ()), 'back2': ((0, 0, 0, -1, -2, -3, -4, -5, -6, -7, -7), (6, 9))}
# a child's short arm: the fist goes as one piece, or the pebble in it is drawn out to a blade
SHORT = {'mid': ((0,), ()), 'fwd1': ((0, 0, 0, 0, 1, 1, 2, 3), ()), 'fwd2': ((0, 0, 0, 0, 1, 2, 4, 5), (5,)),
         'back1': ((0, 0, -1, -1, -2, -2, -2), ()), 'back2': ((0, -1, -2, -3, -3, -4, -4, -5), (5,))}
SIDE = ['back2', 'back1', 'mid', 'fwd1', 'fwd2', 'fwd1', 'mid', 'back1']       # the near arm, while the near leg goes 1 to 8
FRONT = ['back', 'back', 'mid', 'fwd', 'fwd', 'fwd', 'mid', 'back']            # an arm facing us, while the leg on its side goes 1 to 8
# frames a second; the body up and down by step; the shoulders (sway) and the head on them (roll) over the planted foot; the head's own nod and
# lean; how far the arms go (rows a raised one loses; small: half a swing)
GAIT = {'gideon': {'reach': 4, 'swings': 1, 'heavy': 1, 'grip': 18, 'fps': 8, 'bob': (0, 1, 0, 0), 'roll': (0, -1, -1, 0, 0, 1, 1, 0), 'back': (6, 9)},           # heavy, even
        'abel': {'reach': 5, 'both': 'EW', 'fps': 9, 'bob': (0, 1, 1, 0), 'sway': (0, -1, -1, 0, 0, 1, 1, 0), 'roll': (-1, -1, -1, 0, 1, 1, 1, 0), 'back': (6, 9)},   # waddles
        'otto': {'reach': 3, 'both': 'E', 'fps': 9, 'bob': (0, 1, 0, -1), 'sway': (0, -1, -1, 0, 0, 1, 1, 0), 'roll': (-1, -1, 0, 0, 1, 1, 0, 0), 'back': (5, 8)},   # rolls
        'ezra': {'reach': 3, 'fps': 8, 'bob': (0, 1, 0, 0), 'small': 1, 'roll': (0, -1, -1, 0, 0, 1, 1, 0), 'back': (6, 8)},              # bow-legged, careful of the hen
        'wes': {'reach': 3, 'far': 1, 'fps': 8, 'bob': (1, 0, -1, 0), 'swings': 1, 'small': 1, 'sway': (0, -1, -1, 0, 0, 1, 1, 0), 'lean': 1, 'roll': (0,) * 8, 'back': (6, 9)},   # slouches along, the spanner swinging
        'tobias': {'reach': 2, 'low': 56, 'knee': 2, 'fps': 11, 'small': 1, 'bob': (0, 1, 0, -1), 'roll': (0, 1, 1, 0, 0, -1, -1, 0), 'back': (4, 6)},                       # bounces
        'bram': {'reach': 3, 'pass': -2, 'small': 1, 'fps': 10, 'bob': (0, 1, 0, -1), 'roll': (0,) * 8, 'back': (4, 6)},                     # light on his toes
        'corwin': {'reach': 3, 'fps': 7, 'bob': (1, 0, -1, 0), 'small': 1, 'lean': 1, 'roll': (0, -1, -1, 0, 0, 1, 1, 0), 'back': (6, 9)},      # drifts along, flares flapping
        'finn': {'reach': 2, 'knee': 1, 'pass': -2, 'fps': 11, 'short': 1, 'bob': (0, 1, 0, -1), 'roll': (0,) * 8, 'back': (3, 5)},                                        # skips
        'lyle': {'reach': 3, 'low': 56, 'knee': 1, 'fps': 8, 'right': 1, 'swings': 1, 'steady': 'W', 'tuck': 1, 'hem': 4, 'bob': (0, 1, 0, 0), 'small': 1, 'roll': (0,) * 8, 'back': (6, 9)},                                # upright, on his rounds
        'quinn': {'reach': 4, 'knee': 1, 'far': 1, 'pass': -2, 'fps': 8, 'hem': 4, 'bob': (0, 1, 0, 0), 'lean': 1, 'roll': (0,) * 8, 'back': (6, 9)},                    # small steps under a long coat
        'hob': {'reach': 3, 'fps': 8, 'wide': 1.3, 'both': 'EW', 'bob': (0, 1, 0, 0), 'sway': (0, -1, -1, 0, 0, 1, 1, 0), 'roll': (0, -1, -1, 0, 0, 1, 1, 0), 'back': (6, 9)},   # both hands on the pot, not a drop spilt
        'moss': {'reach': 4, 'low': 56, 'knee': 1, 'fps': 9, 'both': 'E', 'hem': 3, 'bob': (0, 1, 1, 0), 'lean': 1, 'roll': (0,) * 8, 'back': (6, 9)},                      # long quiet strides
        'dunn': {'reach': 7, 'trail': 1, 'far': 1, 'fps': 8, 'bob': (0, 1, 1, 0), 'nod': (1, 1, 1, 1), 'lean': 1, 'small': 1, 'roll': (0,) * 8, 'back': (6, 8)}}             # trudges
WALKS = {'dunn': {'S': 'TORSO ARM_L ARM_R HEAD HAT', 'N': 'TORSO ARM_L ARM_R HEAD HAT', 'E': 'BODY ARM HEAD HAT', 'W': 'BODY ARM HEAD HAT'},
         'corwin': {f: 'BODY TOOL HEAD HAT ARM' if f == 'E' else 'BODY TOOL HEAD HAT ARM_HOLD' if f == 'W' else 'BODY ARM_L TOOL ARM_R HEAD HAT' for f in 'SENW'},
         'finn': {f: 'BODY ARM HEAD' if f in 'EW' else 'BODY ARM_L ARM_R HEAD' for f in 'SENW'},
         'lyle': {f: 'BODY TOOL ARM HEAD' if f in 'EW' else 'BODY ARM_L TOOL ARM_R HEAD' for f in 'SENW'},
         'quinn': {f: 'BODY ARM HEAD' if f in 'EW' else ('TORSO' if f == 'S' else 'BODY') + ' ARM_L ARM_R HEAD' for f in 'SENW'},
         'wes': {'S': 'BODY ARM_L TOOL ARM_R HEAD', 'N': 'BODY ARM_L TOOL ARM_R HEAD', 'E': 'TOOL BODY ARM HEAD', 'W': 'BODY TOOL ARM HEAD'}}      # his hand out of his pocket
HIP = {'gideon': 49, 'abel': 52, 'otto': 52, 'dunn': 52, 'ezra': 47, 'wes': 47, 'tobias': 54, 'bram': 49, 'corwin': 50, 'finn': 54, 'lyle': 54, 'quinn': 52, 'hob': 53, 'moss': 52}      # the last row of the body that goes on over the legs
DIM = str.maketrans('NZq', 'MYn')


for _w in FREE:                                               # and they walk as they stand, both arms swinging
    WALKS.pop(_w, None)
    if _w == 'wes':                                           # (his hand comes out of the pocket when he walks)
        WALKS[_w] = {f: 'BODY ARM HEAD' if f in 'EW' else 'BODY ARM_L ARM_R HEAD' for f in 'SENW'}
    GAIT[_w].pop('both', None)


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
        if i == 6 and y0 + j > 55:                           # (pass: the passing foot behind the standing one, or a long coat shows one foot)
            d += GAIT[who].get('pass', 0)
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
        return shod(who, (0, hip - 1, [low[2][0]] * (a[1] - hip + 1) + a[2]), black)      # (a row or two of spare leg under the hem, never up to his shoulders)
    return shod(who, (0, hip - 1, [low[2][0]] * 2 + low[2]), black)


def hem(who, p, dx):
    """his body down to the hip; the last rows of a long coat go with the step"""
    p = cut(p, 0, HIP[who])
    n = GAIT[who].get('hem')
    if not n or not dx:
        return p
    x, y, rows = full(p)
    return closed((0, y, [(('.' + r)[:FW] if dx > 0 else r[1:] + '.') if y + j > HIP[who] - n else r for j, r in enumerate(rows)]))


def kneed(p, q, n):
    """the hem on the viewer's left ('L') or right n rows higher"""
    x, y, rows = full(p)
    j = len(rows) - 3
    half = lambda r: r[:24] if q == 'L' else r[24:]
    other = lambda r: r[24:] if q == 'L' else r[:24]
    mine = [half(r) for r in rows]
    mine = mine[:j - n + 1] + mine[j + 1:] + ['.' * 24] * n
    return x, y, [a + other(r) if q == 'L' else other(r) + a for a, r in zip(mine, rows)]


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
    names = [n for n in names if n != 'ARM_FAR' or not black and f in gait.get('both', '')]      # (a far arm that holds on stays as it is)

    def put(p, dx=0, dy=0, over=False, n=''):
        p = shifted(inked(n, p, f), dx, dy)
        if over:
            p = G.seam(p, [(a, b, r) for r, a, b in L])
        L.append((p[2], p[0], p[1]))

    if f in 'EW':
        face_w = (lambda p: G.turn(p)) if f == 'W' else (lambda p: p)
        near, back = SIDE[i], SIDE[(i + 4) % 8]
        arm = g(who, 'ARM', 'E') if not black else bare(who)
        ahead = lambda a: (1 if f == 'E' else -1) * (gait['reach'] * (a[:3] in ('fwd', 'far')) - gait.get('trail', 0) * (a[:4] == 'back'))      # the far shoulder comes round, so its hand shows
        slow = (0, 1, 1, 0, 0, -1, -1, 0)[i] * (1 if f == 'E' else -1)
        lean = gait.get('lean', 0) * (1 if f == 'E' else -1)
        small = lambda a: a.replace('2', '1') if gait.get('small') else a
        near, back = small(near), {'fwd1': 'far1', 'fwd2': 'far2'}.get(back, small(back)) if gait.get('far') else small(back)      # (far: his far arm goes on before him, or only its fist would show past his belly)
        if held and gait.get('heavy'):                       # the arm with a hammer swings half as far
            near = near if f == away else near.replace('2', '1')
        spare = bare(who)
        full_arm = SWING if who in BENT + ELBOW else ROD
        swing = SHORT if gait.get('short') else full_arm
        hand = lambda a: full_arm[a][0][-1] * (1 if f == 'E' else -1)
        if held and gait.get('swings') and f not in gait.get('steady', ''):      # a light tool goes with its hand (steady: facing that way he holds it still before him)
            if f == away and gait.get('heavy'):               # a hammer is carried before him, its arm goes to and fro a little
                d = (1, 1, -1, -2, -3, -2, -1, 0)[i]
                put(thing(who, held, f), d, up)
                put(part(who, 'ARM_FAR', f), d, up, True)
            elif f == away:
                put(thing(who, held, f), ahead(back) + hand(back) - gait.get('grip', 13) * (1 if f == 'E' else -1), up)
            if f != away or not gait.get('heavy'):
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
                put(hem(who, thing(who, n, f, black), (0, -1, -1, 0)[i % 4] * (1 if f == 'E' else -1)), 0, up)
            elif n == 'ARM':
                put(face_w(bend(arm if f == 'E' else spare, *swing[near])), 0, up, True)
            elif n in LOAD + HOLD:
                if f != away:
                    put(thing(who, n, f, black), hand(near) if gait.get('swings') else slow, min(up, 0) if gait.get('heavy') else up, n != 'TOOL')      # (a hammer's weight stays where it is as he sinks)
            else:
                top = n in ('HEAD', 'HAT', 'CROWN')
                put(thing(who, n, f, black), lean * top, up + (top and gait.get('nod', (0,) * 4)[i % 4]), n in ('ARM_UP', 'SACK', 'CREEL', 'ARM_C', 'ARM_FAR'), n)
        return C.compose(L)
    low = gait.get('low', 0)                                  # (a hem hides the boot that is highest up the screen: two of its rows show)
    sole = {'L': max(STEP[f][i], low), 'R': max(STEP[f][(i + 4) % 8], low)}
    for q in sorted('LR', key=lambda q: sole[q]):             # the leg nearer to us last
        put(foot(who, f, q, i, black), 0, sole[q] - SOLE)
    a = {'L': FRONT[i], 'R': FRONT[(i + 4) % 8]}
    if f == 'N':                                              # from behind, the arm that goes back is the one that comes toward us
        a = {q: {'back': 'fwd', 'fwd': 'back', 'mid': 'mid'}[v] for q, v in a.items()}
    side = lambda n: n[-1] if f == 'S' else {'L': 'R', 'R': 'L'}[n[-1]]       # his ARM_L is on the viewer's right from behind
    for n in names:
        if n in ('BODY', 'TORSO'):
            p = hem(who, thing(who, n, f, black), (0, 1, 1, 0, 0, -1, -1, 0)[i])
            for q in 'LR' if gait.get('knee') else '':        # over the foot that is far up the screen the hem (a boy's shorts, a coat) goes up with the knee
                if sole[q] <= HIP[who] + 3:
                    p = kneed(p, q, gait['knee'])
            put(p, sway, up)
        elif n in ('ARM_L', 'ARM_R'):
            pose = a[side(n)]
            p = thing(who, n, f, black)
            s = 1 if side(n) == 'L' else -1
            if pose == 'fwd':
                edge = [r.index('o') if s > 0 else -r.rindex('o') for r in full(p)[2]]       # from the row where the sleeve is widest, or a px sticks out there
                p = bend(p, (0,) * (edge.index(min(edge)) if who in BENT else 5) + (s,) * 20)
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


def unladen(who, f, k):
    """step k with nothing carried (and facing us or away without his arms), for feet_track.py: a doctor's bag, a spanner or a boy's hand hangs
    before his feet and would be taken for one"""
    if who in RENAME:
        return C.render(sealed(W.walk(who, f, k, True)), P.palette(who, False))
    had = who in WALKS
    mine = WALKS.get(who) or REST[who]
    WALKS[who] = {q: ' '.join(n for n in v.split() if n != 'TOOL' and not (q in 'SN' and n[:3] == 'ARM')) for q, v in mine.items()}
    try:
        return rgba(who, f, k, 'walk')
    finally:
        if had:
            WALKS[who] = mine
        else:
            del WALKS[who]


def frame(who, f, k, clip='walk', black=False):
    MOURN[0] = bool(black)
    try:
        return framed(who, f, k, clip, black)
    finally:
        MOURN[0] = False


def framed(who, f, k, clip, black):
    if clip in ('free', 'play'):
        return sealed(act(who, clip, f, k))
    if clip in CLIPS:
        ch = use(who, f, k, black, CLIPS[clip][1], CLIPS[clip][0])
        return sealed(ch) if k < 4 else ch
    if who in RENAME:
        return W.frame(who, f, k, clip, black)
    ch = sealed(walk(who, f, k, black) if clip == 'walk' and k else sit(who, f, k, black) if clip == 'sit' else idle(who, f, k, black))
    return ch


def rgba(who, f, k=0, clip='idle', black=False):
    return C.render(frame(who, f, k, clip, black), P.palette(who, black))


# ---- the sheets in the game --------------------------------------------------------------------------------------------
def clips(who):
    """the poses' clips on his sheet, in the order of their rows"""
    return [c for c, (page, seat) in CLIPS.items() if who in POSED and page in pages(who) and (who in SEATED or not seat)]


def sheet(who, black):
    acts, top = ACTS.get(who, []), 12 if who in SEATED else 8
    poses = [(c, f) for c in clips(who) for f in 'NWSE']
    im = Image.new('RGBA', (9 * FW, (top + len(acts) + len(poses)) * FH), (0, 0, 0, 0))
    for r, (clip, f) in enumerate(poses):
        for k in range(8):
            im.paste(Image.fromarray(rgba(who, f, k, clip, black)), (k * FW, (top + len(acts) + r) * FH))
    for r, (clip, f, n) in enumerate(acts):                  # (nobody hammers or fiddles at a funeral: there he stands)
        if clip == 'smith_t':
            import smith_t
            if not black:
                im.paste(smith_t.row(r), (0, (top + r) * FH))
                continue
            n *= smith_t.ROWS[r][2] == 0
        for k in range(n):
            im.paste(Image.fromarray(rgba(who, f, *((k % 4, 'idle', True) if black else (k, clip)))), (k * FW, (top + r) * FH))
    for r, f in enumerate('NWSE'):
        for k in range(9):
            im.paste(Image.fromarray(rgba(who, f, k, 'walk', black)), (k * FW, r * FH))
        for k in range(4):
            im.paste(Image.fromarray(rgba(who, f, k, 'idle', black)), (k * FW, (4 + r) * FH))
            if who in SEATED:
                im.paste(Image.fromarray(rgba(who, f, k, 'sit', black)), (k * FW, (8 + r) * FH))
    return im


def table(who):
    """what src/people3.js needs to know of his poses (pe3Use): their first rows, how much lower he sits, the hand's places S N E W"""
    top, have = (12 if who in SEATED else 8) + len(ACTS.get(who, [])), [q for p in pages(who) for q in PAGES[p]]
    js = lambda F, L: ','.join('%s:%s' % (p, str([F(p, f) for f in 'SNEW']).replace(' ', '')) for p in L)
    rows = ['%s:%d' % ({'use': 'row', 'sup': 'sit', 'use2': 'row2', 'sup2': 'sit2'}[c], top + 4 * i) for i, c in enumerate(clips(who))]
    return 'use:{%s,%s%s,hang:{%s}%s}' % (','.join(rows), 'dy:%d,' % DOWN.get(who, 3) if who in SEATED else '', js(lambda p, f: grip(who, f, p), have),
                                          js(lambda p, f: grip(who, f, p, False, True), [p for p in have if p in HANGS]), ',pair:{%s}' % js(lambda p, f: pair(who, f), ['both']) if 'both' in have else '')


def eyes(who):
    """where the night's glow lies on his eyes, for his row in src/people3.js (people_m_w.glow)"""
    return W.glow(lambda f, k, clip: framed(who, f, k, clip, False), who in SEATED)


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


# side on nobody but a grown woman has a chest that comes to a point: a man's front is one straight line from the collar to the belt (rows), and
# a stout one's belly rounds only below his chest
FRONT_LINE = {'gideon': (37, 50), 'abel': (38, 50, 'belly'), 'otto': (39, 50, 'belly'), 'dunn': (38, 50), 'ezra': (37, 48), 'wes': (36, 49), 'tobias': (46, 54),
              'bram': (40, 54), 'corwin': (38, 48), 'finn': (47, 54), 'lyle': (37, 48), 'quinn': (38, 47), 'hob': (39, 50, 'belly'), 'moss': (39, 48),
              'hale': (38, 49), 'hollis': (37, 50, 'belly'), 'silas': (40, 49), 'pip': (39, 51)}


def front_faults(rows, f, belly=False):
    """rows: what is drawn from the collar to the belt, a string each. Its foremost px may vary by 1, and none may stand more than 1 before both the
    collar and the belt. With a belly that holds for his chest, the upper five rows; below it the line goes out a px a row, 3 at most"""
    front = [len(r.rstrip('.')) if f == 'E' else len(r.lstrip('.')) for r in rows]
    if belly:
        chest, low = front[:5], front[4:]
        return ['the chest is not straight, %s' % front] * (max(chest) - min(chest) > 1) + \
               ['the belly is a point, %s' % front] * (any(abs(b - a) > 1 for a, b in zip(low, low[1:])) or max(low) - min(chest) > 3 or max(low) < max(chest))
    return ['the front line is not straight, %s' % front] * (max(front) - min(front) > 1 or max(front) > max(front[0], front[-1]) + 1)


def chests(who=None):
    """front_faults of every man and boy without his arms, by day and in mourning, standing and at every step (his body goes up and down with a step,
    and a coat's hem to and fro); then two planted faults, which must be found"""
    import people_w as PW
    bad = []
    for w in who or FRONT_LINE:
        a, b = FRONT_LINE[w][:2]
        for f in 'EW':
            for black in (False, True):
                p = PW.part(w, f, 'body') if w == 'pip' else dict(W.parts(w, f, black))['BODY'] if w in RENAME else thing(w, 'BODY', f, black)
                for d in (0, 1, -1) if w in GAIT else (0,):
                    _, y, rows = full(hem(w, p, d) if d else p)
                    bad += ['%s %s%s: %s' % (w, f, ' in mourning' if black else '', t) for t in front_faults(rows[a - y:b - y + 1], f, len(FRONT_LINE[w]) > 2)]
    straight = ['..oqqnnmo...'] * 9
    assert not front_faults(straight, 'E') and front_faults(straight[:3] + ['..oqqnnnnmo.'] * 3 + straight[6:], 'E') and front_faults(straight[:2] + ['..oqqnnnmmo.'] * 7, 'E', True)
    return sorted(set(bad))


def check(who, sheets=True):
    bad = 0

    def fail(*a):
        nonlocal bad
        bad += 1
        print('   FAIL', *a)
    for t in chests([w for w in who if w in FRONT_LINE] + ['hale', 'hollis', 'silas', 'pip'] * (len(who) > 9)):
        fail(t)
    for w in who:
        pals = [P.palette(w, b) for b in (False, True)]
        size, firm = [], []
        if w == 'gideon':                                    # (his work at the anvil is checked by its own measures)
            import smith_t
            for q in smith_t.check():
                fail(*q)
        for f in 'SENW':
            rest = frame(w, f, 0)
            for black in (False, True):
                for clip, k in [('idle', i) for i in range(4)] + [('walk', i) for i in range(1, 9)] + [('sit', i) for i in range(4 * (w in SITS))] + \
                        [(c, i) for c, fc, n in ACTS.get(w, []) if fc == f and not black and c != 'smith_t' for i in range(n)]:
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
            if f in 'EW' and w in GAIT:                      # (Hale's, Hollis's and Silas's steps: people_m_w.py checks them) the near foot, from the step it is flat to the step it leaves
                s = 1 if f == 'E' else -1
                back = [planted(w, f, k) for k in (2, 3, 4)]
                heel = [(min(a for a, _ in r) if s == 1 else max(b for _, b in r)) for r in back[1:]]
                if heel[0] - heel[1] != s * round(GROUND * GAIT[w].get('wide', 1)):
                    fail(w, f, 'the planted foot slides', back)
        print('%-7s %s; line, weight / lit side: %s; %d frames a second' % (w, ', '.join(size), ' '.join(firm), GAIT[w]['fps'] if w in GAIT else W.FPS[w]))
        if sheets and (w in IN_GAME or w in RENAME):         # (Hale, Hollis, Silas: people_m_w.py reads only their first twelve rows, not the poses)
            for black, tail in ((False, ''), (True, '_black')):
                q = os.path.join(OUT, w + tail + '.png')
                if not os.path.exists(q) or not np.array_equal(np.array(Image.open(q).convert('RGBA')), np.array(sheet(w, black))):
                    fail(w + tail + '.png is not what this file draws: run install')
            if eyes(w) not in open(ROWS).read():
                fail(w, 'src/people3.js has another place for his eyes at night, not', eyes(w))
    print('outlines: how far apart each pair is')
    others = [w for w in P.PEOPLE + WHO if w not in who] + ['her']
    for f in 'SENW':
        m = {w: (frame(w, f, 0) if w in WHO else P.her(f) if w == 'her' else P.frame(w, f)) != '.' for w in list(who) + others}
        d = {(a, b): 100 * (1 - (m[a] & m[b]).sum() / (m[a] | m[b]).sum()) for i, a in enumerate(who) for b in list(who)[i + 1:] + others}
        print('  %s nearest: %s' % (f, ', '.join('%s-%s %d%%' % (a, b, v) for (a, b), v in sorted(d.items(), key=lambda t: t[1])[:5])))
        # with empty hands (OWNER_QUEUE 183) some pairs fail here, and that is accepted: what they carried was what told their outlines apart; hats, beards, colours and gait still do.
        # The limit stays: whoever is new to the town is held to it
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
        print('\n'.join(eyes(w) + (',\n' + table(w) if w in POSED else '') for w in rest))
    elif cmd == 'review' and rest:
        import people_t_judge as J
        J.review(rest[0], rest[1].split(',') if len(rest) > 1 else WHO[:4])
    elif cmd == 'looks' and len(rest) == 3:
        import people_t_judge as J
        J.looks(rest[0], rest[1].split(','), rest[2])
    else:
        sys.exit(__doc__)
