"""people_w_g.py: the town's women and Everett, typed (people_w.py draws, checks and walks them).

A grid is '@facing part x y' and its rows; '.' is empty. W is E turned round (people_w.west) with 'W FIX part' typed over it ('_' clears a px).
The letters are people_w.SLOTS: skin r e 1 2 3 4 (blush p, lip L), hair A-F, main cloth G-K, second M-Q, light T-W, low a c d f,
shoes X R Y Z, eyes k w i j b, rims q z, a pin v u, an odd colour h t s, soles o."""
from people_f import SKIN_PEACH, T, mix

OUTLINE = '#2e1a01'
WHO = ['pip', 'ida', 'june', 'cora']
GRIDS, COLOURS, BLACK, GAIT, ORDER, BLACK_SKIP = {}, {}, {}, {}, {}, {}
FAIR = {'r': '#4a2018', 'e': '#7a3a2c', '1': SKIN_PEACH[1], '2': SKIN_PEACH[2]}
# the town's mourning: black cloth in three near ramps, so a coat keeps its edge on a skirt
COAL = dict(zip('GHIJK', ('#141218', '#26232d', '#3a3743', '#5d596a', '#8a8698')))
SLATE = dict(zip('MNPQ', ('#17151b', '#2f2c38', '#4a4654', '#7d7788')))
SOOT = dict(zip('acdf', ('#131117', '#24212a', '#34313c', '#565262')))
BOOT = dict(zip('XRYZ', ('#141116', '#2a2731', '#46424f', '#8a8698')))

# ======================================================================================================================
# EVERETT (id pip, 12), Caitlyn's cousin: works her till, writes everything down. A child's body: a big head on narrow shoulders, 38 px
# to her 46, short legs. Who he is at 1x: the cowlick, the round glasses, the green jumper, the school satchel across him with
# his notebook sticking out and one hand on it.
# ======================================================================================================================
COLOURS['pip'] = dict(FAIR, **{
    '3': '#f3c09c', '4': '#fde0b8', 'p': '#e08e78', 'L': '#a8483e',
    'A': '#3f2417', 'B': '#5e3822', 'C': '#754826', 'D': '#976535', 'E': '#bd8c4c', 'F': '#dfb573',
    'G': '#1c3d2d', 'H': '#25593f', 'I': '#2f8259', 'J': '#55ab78',
    'M': '#3a2012', 'N': '#6b4222', 'P': '#9a6633', 'Q': '#cf9a55',
    'T': '#6b4412', 'U': '#a9751f', 'V': '#dba93c', 'W': '#f6d885',
    'a': '#221e29', 'c': '#3f3a49', 'd': '#625c70', 'f': '#8f899c',
    'X': '#21140f', 'R': '#38231a', 'Y': '#5a3a28', 'Z': '#96684a',
    'k': '#2a1a1c', 'w': '#e6ebe6', 'i': '#3b2517', 'j': '#7d5431', 'b': '#5d3a22',
    'q': '#2c2b3b', 'v': '#4b3478', 'u': '#8a68bd', 'h': '#6e2328', 't': '#b2413c'})
BLACK['pip'] = dict({k: COAL[k] for k in 'GHIJ'}, **SOOT, **BOOT, **{'v': '#26232d', 'u': '#5d596a', 'M': '#1d1714', 'N': '#3a2e28', 'P': '#5a4a40', 'Q': '#8a7666', 'T': '#1b1920', 'U': '#46424f', 'V': '#6d6878', 'W': '#a19bab'})
GAIT['pip'] = {'fps': 12, 'bob': (1, 0, -1, 0), 'roll': (0, 0, 0, 0, 0, 0, 0, 0), 'reach': 2, 'drop': (5,), 'hip': 52, 'small': 1, 'still': ()}
GRIDS['pip'] = """
@S head 12 23
..........BB............
.........BEFB.BB........
......BBBDEEBBDEB.......
....BBDEEEDDDEEEDBAA....
...BDEEFFEDDEEFEEDCAA...
..BDEEFFEEDDEFFEEDDCCA..
..BDEEFEEDDDEEEEDDCDCA..
.BDDEEEEDDCDEEEDDCCDDCA.
.BDDDEDDC3CDDEDDC3CDDCA.
.BCDDDDC334CDDDC3332CCA.
.BCCDC3bbb3CDC3bbb32CCA.
..BC33qqqq3333qqqq32CA..
.e433qkiikq33qkiikq322r.
.e323qwijwqqqqwijwq321r.
..e23qwijwq33qwijwq31r..
...e33qqqq3223qqqq32r...
...e3pp3333333333pp2r...
....e3333L3333L3322r....
.....e3333LLLL3222r.....
.......e33322222r.......
@S blink 18 35
3333....3333
3333....3333
kkkk....kkkk
@S body 17 42
....TUUUUT....
..HTVWWVVVTG..
.HJTVVVVUUTIG.
HJJPNTUUVVTIHG
HJJIPNIIVWUTHG
HJIIHPNIUVUTHG
HJIIIHPNUVUTHG
HJIIIIHPNTTIHG
HJIIIIIHPNIIHG
HJIIIIIIHPNIHG
HIHHHHHHHHPNHG
GHHHHHHHHHHPNG
.acfdddadddcc.
.acfddcaddcca.
@S legl 17 54
.cfddca.
.cfddca.
.cfddca.
.cffdca.
..uuva..
.XZYYYX.
XZYYYRX.
ooooooo.
@S legr 23 54
.cfddca.
.cfddca.
.cfddca.
.cffdca.
..uuva..
.XZYYRX.
.XZYYYRX
.ooooooo
@S airl 17 52
.cfddca.
.cfddca.
.cffdca.
.XZYYRX.
.XYYYRX.
.XRYRRX.
..oooo..
@S airr 23 52
.cfddca.
.cfddca.
.cffdca.
.XZYYRX.
.XYYYRX.
.XRYRRX.
..oooo..
@S armr 13 44
..HJI
.HJIG
.HJIG
HJIIG
HJIIG
HJIIG
HJIHG
HJIHG
.HHHG
.e43r
.e33r
..rr.
@S arml 28 44
IHG...
IIHG..
IIIHG.
HIIIHG
.HIIHG
..HIHG
..GIHG
.GHHG.
e433r.
.r32r.
..rr..
@S bag 28 49
..htww..
..htww..
.MMMMMM.
MPQQPPNM
MPPPPPNM
MNPPPNNM
MPNWNPNM
MPPNPPNM
.MMMMMM.
@E head 12 23
.......BB...............
......BEFBBB............
....BBDEEBDEBBB.........
...BDEEEEEDDEEDBBA......
..BDEEFFEEDDEEEDDCAA....
.BDEEFFFEEDDEEEEDDCCA...
.BDEEFFEEEDDDEEEEDDCA...
BDDEEEEEEDDDDEEEEDC3CA..
BDDEEEEEDDDCDDEEDC333r..
BDDDEEEDDDCCDDDDC3334r..
BCDDDDDDDCCCDDCC3bbb4r..
BCDDDDDDCCCA3CC3qqqq4r..
BCCDDDDCCCe4qqqq3wkkqr..
BCCCDDDCCAe3233q3wjiq3r.
.BCCDDCCCAe2133q3wjiq43r
.BCCCDCCAA233333qqqq33r.
..BCCCCAA233pp333333Lr..
...BCCAA2233pp33332Lr...
....AAAA2222333333r.....
........rr2222222r......
@E blink 28 35
3333
3333
3kkk
@E body 16 42
...TUUUUT.....
..HTVWWVVTG...
..HTTVVVVUTG..
.HJIITTTPNUTG.
.HJIIIIIIPNTG.
HJIIIIIIIIPNG.
HJIIIIIIIIIPG.
HJIIIIIIIIIIG.
HJIIIIIIIIIIG.
HJIIIIIIIIIHG.
HIHHHHHHHHHHG.
GHHHHHHHHHHG..
.cffdddddcca..
.cffdddddcca..
@E arm 19 45
..HJI.
.HJIIG
.HJIIG
.HJIIG
.HJIIG
.HJIHG
.HJIHG
.GHHHG
..e43r
..e33r
...rr.
@E leg 20 52
cffddca
cffddca
cffddca
cffddca
cffddca
cfffdca
.auuva.
@E flat 19 59
.XZYYYYX.
.XYYYYYYX
.oooooooo
@E heel 19 58
........X.
.XZYYYYYYX
.XYYYYRXo.
.oooo.....
@E toe 19 57
.XYYX....
.XZYYYX..
..XYYYYX.
....oooo.
@E hang 19 57
.XZYYX...
.XYYYYYX.
..XRYYYRX
....oooo.
@W bag 19 49
...htww...
...htww...
.MMMMMMMM.
MPQQQPPPNM
MPPPPPPPNM
MNPPPPPNNM
MPNNWWNNNM
MPPPNNPPNM
.MMMMMMMM.
@W FIX body 20 43
.......N....
......PN....
.....PN.....
....PN......
....PN......
...PN.......
...PN.......
@N head 12 23
............BB..........
.......BB..BFEB.........
......BDEBBDEEDBB.......
....BBDEEEEDDEEEDDBAA...
...BDEEFFEEDDEEEEDDCAA..
..BDEEFFFEEDDEFFEEDDCCA.
..BDEEFFEEEDDEEFEEDDCCA.
.BDDEEEEEEDDDEEEEEDDCCA.
.BDDEEEEEDDCDDEEEDDCCCA.
.BDDDEEEDDDCDDDEEDDCCCA.
.BCDDDEDDDCCDDDDEDCCCCA.
.BCDDDDDDCCCDDDDDDCCCCA.
.BCCDDDDDCCCCDDDDDCCCA..
.e3CDDDDCCCCCDDDDCCCA2r.
.e32CDDDCCACCCDDDCCCA1r.
..e2CCDDCCACCCDDCCCA1r..
....BCCDDCACCCDDCCA.....
.....BCCDCACCDCCAA......
......ABCABACCBAA.......
.......TUVVVUUT.........
@N body 17 42
....UVVVVU....
..HTVWVVVVUG..
.HJTTUUUUTTNG.
HJJIIIIIINPHHG
HJJIIIIINPHIHG
HJIIIIINPHIIHG
HJIIIINPHIIIHG
HJIIINPHIIIIHG
HJIINPHIIIIIHG
HJINPHIIIIIIHG
HINPHHHHHHHHHG
GNPHHHHHHHHHGG
.acfdddadddcc.
.acfddcaddcca.
@N legl 17 54
.cfddca.
.cfddca.
.cfddca.
.cffdca.
..uuva..
.XZYYYX.
.XYYYRX.
.oooooo.
@N legr 23 54
.cfddca.
.cfddca.
.cfddca.
.cffdca.
..uuva..
.XZYYRX.
.XYYYRX.
.oooooo.
@N armr 30 44
IHG..
IIHG.
IIHG.
IIIHG
HIIHG
HIIHG
HIIHG
HIIHG
HHHG.
e32r.
e32r.
.rr..
@N arml 14 44
..HJI
.HJIH
HJIIG
HJIH.
HJIG.
HJIG.
HJIH.
.HIHG
.e43r
.e33r
..rr.
@N bag 12 49
..wwth..
..wwth..
.MMMMMM.
MPPPPPNM
MPPPPPNM
MPPPPPNM
MPPPPNNM
MNPPNNNM
.MMMMMM.
"""

# ======================================================================================================================
# IDA HALE (id ida, about 50): the pastor's wife; plays the organ, bakes, hums the hymn. Round and soft: the widest thing about
# her head is the curls at her jaw, and her skirt is a bell. Who she is at 1x: sky blue under a rose apron, a set bob with a flower
# at the temple, the hymn book held to her heart.
# ======================================================================================================================
COLOURS['ida'] = dict(FAIR, **{
    '3': '#f4c3a4', '4': '#fee3c4', 'p': '#ea9c8c', 'L': '#b84a52',
    'A': '#41301f', 'B': '#664c33', 'C': '#8c6c4a', 'D': '#ad8f6c', 'E': '#cfb492', 'F': '#efe0c6',
    'G': '#1f2f4c', 'H': '#385781', 'I': '#5c86b4', 'J': '#8fb4d6',
    'M': '#5f2c3a', 'N': '#9c5562', 'P': '#c98289', 'Q': '#e8b4b0',
    'T': '#6f7690', 'U': '#b4bccb', 'V': '#e2e5ea', 'W': '#ffffff',
    'a': '#5a3a30', 'c': '#94694f', 'd': '#c4937a', 'f': '#e6bd9f',
    'X': '#21140f', 'R': '#38231a', 'Y': '#5e3c2a', 'Z': '#9a6c4c',
    'k': '#35222a', 'w': '#eef0ec', 'i': '#2f4a74', 'j': '#6f97c2', 'b': '#7a5a3c',
    'v': '#a03a56', 'u': '#e98a98', 'h': '#33202c', 't': '#6d2c3a', 's': '#e0b657'})
BLACK['ida'] = dict({k: COAL[k] for k in 'GHIJ'}, **SLATE, **BOOT, **{'a': '#131117', 'c': '#2b2833', 'd': '#474351', 'f': '#6f6a7a',
                    'v': '#8f8a9c', 'u': '#e6e1e6', 't': '#2b2833', 'h': '#17151b'})
GAIT['ida'] = {'fps': 9, 'bob': (1, 0, -1, 0), 'reach': 3, 'drop': (6,), 'hip': 51, 'small': 1, 'still': ()}
ORDER['ida'] = {'W': 'back armf legf leg low body bag arm head', 'N': 'legl legr body arml armr head hat'}      # the flower is over her right ear
GRIDS['ida'] = """
@S head 10 17
.........BBBBBBBBBB.........
......BBBDEEEEEDDDDDBB......
....BBDEEFFFEEDDDEEEEDBA....
...BDEEFFFEEEDDDDDEEEEDCA...
..BDEEFFEEDDDDCCDDDEEEEDCA..
..BDEEEEDDDCCCCCCDDDDEEDCA..
.BDEFEDDDCC333333CCDDDEEDCA.
.BDFEDDCC33444433332CDDEDCA.
.BEFDC3344444444333332CDEDA.
.BEFDC3bbb33444433bbb2CDEDA.
..BEDC3333334444333332CDDA..
..BDDC3kkkk334433kkkk2CDDA..
..BDCe2kwij333333jiwk2rCCA..
...e4332pp33333333pp2232r...
...e323ppp332233ppp32221r...
....ee33332L3333L23322rr....
.....e333333LLLL333322r.....
......e33333322333322r......
.......e333333333222r.......
.........e33332222r.........
@S hat 11 24
.uu.
uuuv
usuv
.vv.
@S blink 18 28
33333444433333
kkkk333333kkkk
@S body 11 37
.........e122221r.........
.......TWWV1221VWVT.......
.....HJJVWWV11VWWVIIHG....
.....HJIIUVVVVVVUIIIHG....
....HJJIIIPQQPPPPNIIIHG...
....HJJIIIPQQPPPPNIIIHG...
....HJIIIIPQQPPPPNIIIHG...
.....HJIIIPQPPPPPNIIHG....
.....HJIIIPQPPPPPNIIHG....
.....GHNNNNNNNNNNNNNHG....
.....HJIQQPPPPPPPPNIHG....
.....HJIQQPPPPPPPPNIHG....
....HJIIQPPPPNPPPPNIIHG...
....HJIIQPPPPNPPPPPNIHG...
....HJIIQPPPPNPPPPPNIHG...
...HJJIQQPPPPPNPPPPNIIHG..
...HJJIQPPNPPPPPPPPNIIHG..
...HJJIQPPNPPPPPNPPNIHHG..
..HJJIIMNNNNNNNNNNNMIIHHG.
..HJIIHIIIIHIIIIIHIIIHIHG.
..GHHHGHHHHGHHHHHGHHHGHGG.
@S legl 17 57
..cfda.
..cfda.
.XZYYX.
XZYYYRX
ooooooo
@S legr 24 57
.cfda..
.cfda..
.XZYRX.
.XZYYRX
.oooooo
@S airl 18 56
.cfda.
.cfda.
.XZYYX
.XYYRX
..ooo.
@S airr 24 56
.cfda.
.cfda.
.XZYRX
.XYYRX
..ooo.
@S armr 12 39
..HJJI
.HJJIG
.HJJIG
HJJIIG
HJJIIG
HJIIHG
HJIIG.
HJIIG.
HJIHG.
HJIHG.
.UWVT.
.e43r.
.e33r.
..rr..
@S bag 22 40
hhhhhh
httsth
htsssh
httsth
httsth
htttth
hwwwwh
@S arml 26 39
.....IIHG..
.....IIIHG.
.....HIIHG.
.....HIIIHG
......GIIHG
.ee...GIIHG
e433WUHIIHG
e332VTHIHG.
.rrrGGGGG..
@E head 10 17
..........BBBBBBBB..........
.......BBBDEEEEEDDBB........
.....BBDEEFFFEEDDDDDBA......
....BDEEFFFEEEDDDEEEDCA.....
...BDEEFFEEEDDDDEEFFEDCA....
...BDEEEEEDDDDDEEFFEDDCA....
..BDDEEEDDDDDDEEFEDDCC3r....
..BDDEEDDDDDDEEEDDCC3334r...
..BDDDDDDDDDEEDDCC334444r...
..BCDDDDDDDEEDDC333bbb344r..
..BBBCDDDDEEDDC3333333344r..
.BDEDBCDDEEDDCe44233kkkk3r..
BDEFEDBCDEDDCCe41423kwij34r.
BEFFEDBCCDDCCBe43423p33334r.
BEFEDDBCCCCCB.e2423ppp333r..
BDEDDCBBBBBB..e22233p333Lr..
.BDDCCA........r22333333r...
..BAAA.........r22233333r...
................r222333r....
................r22222r.....
@E blink 28 28
3333333
3kkkk33
@E hat 21 23
.uu.
uuuv
usuv
.vv.
@E back 31 40
hhh.
htsh
htsh
htth
htth
hwwh
hhh.
@E body 13 37
.........1122r..........
.......TVW221WVT........
......HJVWWVVWWVH.......
......HJIIIVVIIQPN......
.....HJJIIIIIIIQPPN.....
.....HJIIIIIIIIQPPN.....
.....HJIIIIIIIIQPPN.....
......HJIIIIIIIQPPN.....
..MQPMHJIIIIIIIQPN......
..MPPNNNNNNNNNNNNM......
...MPNJIIIIIIIIQPPN.....
...MNHJIIIIIIIIQPPN.....
....HJJIIIIIIIQPPPPN....
....HJJIIIIIIIQPPPPN....
....HJJIIHIIIIQPPPPN....
...HJJIIIHIIIIQPPNPPN...
...HJJIIHIIIIIQPPNPPN...
...HJJIIHIIIHIQPPPPPNN..
..HJJIIHIIIIHIMNNNNNNM..
..HJIIIHIIIHIIIIIIHIIG..
..GHHHGHHHHGHHHHHHGHHG..
@E arm 19 39
.HJII.
HJJIIG
HJJIIG
HJJIIG
HJJIIG
HJIIHG
HJIIHG
.HJIHG
.HJIHG
.HJIHG
..UWVT
..e43r
..e33r
...rr.
@E leg 21 53
cfdda
cfdda
cfdda
cfdda
cfdda
@E flat 19 58
..cfda..
.XZYYX..
.XYYYYYX
.ooooooo
@E heel 19 57
..cfda..
..cfda.X
.XZYYYYX
.XYYYXo.
.oooo...
@E toe 19 56
.cfda...
.XYYa...
.XZYYX..
..XYYYYX
....ooo.
@E hang 19 56
.cfda...
.XZYYX..
.XYYYYX.
..XRYYRX
....ooo.
@W arm 14 39
...........HJIG..
.hth......HJIIG..
.hth......HJIIHG.
.hth......HJIIHG.
.hth......HJIIHG.
.hthHHHHHHJJIIHG.
e433WJJJIIIIIIHG.
e332VIIIIIIIIHG..
.rrrTHHHHHHHGG...
@N head 10 17
..........BBBBBBBB..........
......BBBDEEEEEDDDDDBB......
....BBDEEFFFEEDDDEEEEDBA....
...BDEEFFFEEEDDDDDEEEEDCA...
..BDEEFFFEEEDDDDDDDEEEEDCA..
..BDEEFFEEEDDDCCDDDDEEEDCA..
.BDEEEEEEDDDDCCCCDDDDEEEDCA.
.BDEEEEEDDDDCCCCCCDDDDEEDCA.
.BDDEEEDDDDCCCBBCCCDDDDEDCA.
.BDDDEEDDDCCBBDDBBCCDDDDDCA.
..BDDDDDDCCBDEEDDDBCCDDDCA..
..BCDDDDCCBDEFFEDDDBCCDDCA..
..BCCDDDCCBDEFEEDDDBCCDCCA..
..e3BCDDCCBDEEEDDCDBCCA2r...
..e32BCDCCBDDDDDCCBCCCA1r...
...eeBCCCCCBDDDCCBCCCCArr...
......BBCCCCBBBBBCCCBA......
........AABBBBBBBAAA........
.........e22222222r.........
.........e22222221r.........
@N body 11 37
.........e122221r.........
.......TVWWWWWWVVUT.......
.....HJJQPIIIIIIQPIIHG....
.....HJIIQPIIIIQPIIIHG....
....HJJIIIQPIIQPIIIIIHG...
....HJIIIIIQPQPIIIIIIHG...
....HJIIIIIIQPIIIIIIIHG...
.....HJIIIIQPQPIIIIIHG....
.....HJIIIQPIIQPIIIIHG....
.....GHNNNMQPNQPMNNNHG....
.....HJIIIPPNMPPNIIIHG....
.....HJIIIQPNNQPNIIIHG....
....HJJIIIQPNIQPNIIIIHG...
....HJJIIQPNIIIQPNIHIHG...
....HJJHIQPNIIIQPNIHIHG...
...HJJIHIQPNIIIQPNIIHIHG..
...HJJIHIMMIIIIIMMIIHIHG..
...HJJIHIIIIHIIIIIHIIHIHG.
..HJJIIHIIIIHIIIIIHIIHIIHG
..HJIIHIIIIIHIIIIIHIIIHIHG
..GHHHGHHHHHGHHHHHGHHHGHGG
@N legl 17 57
..cfda.
..cfda.
..XZYX.
.XZYYRX
.oooooo
@N legr 24 57
.cfda..
.cfda..
.XZYX..
XZYYRX.
oooooo.
@N armr 30 39
IIHG..
IIIHG.
HIIHG.
HIIIHG
HIIIHG
HIIIHG
.HIIHG
.HIIHG
.HIIHG
.HIIHG
.TWVU.
.e32r.
.e32r.
..rr..
@N arml 12 39
..HJJI
.HJJIG
.HJJIG
HJJIIG
HJJIIG
HJJIHG
HJIIG.
.HIIHG
..GGG.
@N hat 29 25
.uu.
uuuv
usuv
.vv.
@W FIX head 24 27
BDDEEDDDDCBBB..
.BDDEEDDCBDEDA.
.BDDEDDCBDEFEDA
.BDDDDCCBEFFEDA
..BCDDCCBEFEDCA
...ABBBBBDEDDCA
@W FIX body 26 51
IHI...
IHI...
IHI..H
IHI..H
IHI..H
"""
