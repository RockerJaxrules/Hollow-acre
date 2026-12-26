"""people_w_g.py: the town's women and Everett, typed (people_w.py draws, checks and walks them).

A grid is '@facing part x y' and its rows; '.' is empty. W is E turned round (people_w.west) with 'W FIX part' typed over it ('_' clears a px).
The letters are people_w.SLOTS: skin r e 1 2 3 4 (blush p, lip L), hair A-F, main cloth G-K, second M-Q, light T-W, low a c d f,
shoes X R Y Z, eyes k w i j b, rims q z, a pin v u, an odd colour h t s, soles o."""
from people_f import SKIN_PEACH, T, mix

OUTLINE = '#2e1a01'
WHO = ['pip', 'ida', 'june', 'cora', 'nell', 'orla', 'della', 'maud']
GRIDS, COLOURS, BLACK, GAIT, ORDER, BLACK_SKIP = {}, {}, {}, {}, {}, {}
FAIR = {'r': '#4a2018', 'e': '#7a3a2c', '1': SKIN_PEACH[1], '2': SKIN_PEACH[2]}
# the town's mourning: black cloth in three near ramps, so a coat keeps its edge on a skirt
COAL = dict(zip('GHIJK', ('#141218', '#26232d', '#3a3743', '#5d596a', '#8a8698')))
SLATE = dict(zip('MNPQ', ('#17151b', '#2f2c38', '#4a4654', '#7d7788')))
ASH = dict(zip('acdf', ('#1f1d26', '#3d3a47', '#5b5767', '#8f8a9c')))      # trousers under a black coat: a step up, or the two are one block at night
BOOT = dict(zip('XRYZ', ('#141116', '#2a2731', '#46424f', '#8a8698')))

# ======================================================================================================================
# EVERETT (id pip, 12), Caitlyn's cousin: works her till, writes everything down. A child's body: a big head on narrow shoulders, 38 px
# to her 46, short legs. Who he is at 1x: the cowlick, the round glasses, the green jumper, the school satchel across him with
# his notebook sticking out and one hand on it.
# ======================================================================================================================
COLOURS['pip'] = dict(FAIR, **{
    '3': '#f3c09c', '4': '#fde0b8', 'p': '#eba686', 'L': '#a8483e',
    'A': '#3f2417', 'B': '#5e3822', 'C': '#754826', 'D': '#976535', 'E': '#bd8c4c', 'F': '#dfb573',
    'G': '#1c3d2d', 'H': '#25593f', 'I': '#358c61', 'J': '#66bd88',
    'M': '#3a2012', 'N': '#6b4222', 'P': '#9a6633', 'Q': '#cf9a55',
    'T': '#6b4412', 'U': '#a9751f', 'V': '#dba93c', 'W': '#f6d885',
    'a': '#221e29', 'c': '#464153', 'd': '#6f6980', 'f': '#a29cb0',
    'X': '#21140f', 'R': '#38231a', 'Y': '#5a3a28', 'Z': '#96684a',
    'k': '#2a1a1c', 'w': '#e6ebe6', 'i': '#3b2517', 'j': '#7d5431', 'b': '#5d3a22',
    'q': '#2c2b3b', 'v': '#4b3478', 'u': '#8a68bd', 'h': '#6e2328', 't': '#b2413c'})
BLACK['pip'] = dict({k: COAL[k] for k in 'GHIJ'}, **ASH, **BOOT, **{'v': '#26232d', 'u': '#5d596a', 'M': '#241c18', 'N': '#54443a', 'P': '#7a6654', 'Q': '#a48e74', 'T': '#1b1920', 'U': '#46424f', 'V': '#6d6878', 'W': '#a19bab'})
GAIT['pip'] = {'fps': 12, 'bob': (1, 0, -1, 0), 'roll': (0, 0, 0, 0, 0, 0, 0, 0), 'reach': 3, 'drop': (5,), 'hip': 48, 'small': 1, 'still': ()}
GRIDS['pip'] = """
@E RUN fwd 19 40
..HJI.........
.HJIIG........
.HJIIG........
..HJIIG...rr..
..HJIIIG.r43r.
...HJIIIH4433r
...GHIIIIH33r.
....GHHHHGrr..
.....GGGG.....
@E RUN mid 19 40
..HJI.......
.HJIIG......
.HJIIG......
.HJIIG......
.HJIIG......
.HJIIIG.rr..
.HIJIIIHe43r
..HHIIIHe33r
...GGGGG.rr.
@E RUN back 12 40
.......HJI.
......HJIIG
.....HJIIG.
...HHJIIG..
..HJIIIG...
.HJIIGG....
.HJIIG.....
..HJIIG....
...HIHe43r.
....GGe33r.
......rrr..
@S RUN fwd 13 40
..HJI....
.HJIG....
HJIIG....
HJIIGrr..
HJIIr43r.
HJIIH433r
.HIIIHrr.
..GGGG...
@S RUN mid 13 40
..HJI...
.HJIG...
HJIIG...
HJIIG...
HJIIG...
HJIIIG..
.HIIH43r
..GGe33r
.....rr.
@S RUN back 13 40
..HJI
.HJIG
HJIIG
HJIIG
HIIHG
HIHHG
.GGG.
@N RUN fwd 30 39
IHG..
IIHG.
IIHG.
IIHG.
HIHG.
HHHG.
.GGG.
@N RUN mid 30 39
IHG..
IIHG.
IIHG.
IIIHG
HIIHG
HIIHG
HHHG.
e32r.
e32r.
.rr..
@N RUN back 30 39
IHG...
IIHG..
IIIHG.
.IIIHG
.GIIHG
..IIHG
.IIHG.
.HHHG.
e43r..
e32r..
.rr...
@S head 12 18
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
.BCCDC3CCC3CDC3CCC32CCA.
..BC33qqqq3333qqqq32CA..
.e433qkiikq33qkiikq322r.
.e323qwijwqqqqwijwq321r.
..e23qwijwq33qwijwq31r..
...e33cddc3223cddc32r...
...e3pp3333333333pp2r...
....e3333L3333L3322r....
.....e3333LLLL3222r.....
.......e33322222r.......
@S blink 18 30
3333....3333
b33b....b33b
3bb3....3bb3
@S body 17 37
....TUUUUT....
..HTVWWVVVTG..
.HJTVVVVUUTIG.
HJJPNTUUVVTIHG
HJJIPNIIVWUTHG
HJIIHPNIUVUTHG
HJIIIHPNUVUTHG
HJIIIIHPNTTIHG
HJIIIIHPNTTIHG
HJIIIIIHPNIIHG
HJIIIIIIHPNIHG
HIHHHHHHHHPNHG
GHHHHHHHHHHPNG
.acfdddadddcc.
.acfddcaddcca.
@S WALK legl 17 50
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cffdca.
..uuva..
.XZYYYX.
XZYYYRX.
ooooooo.
@S WALK legr 23 50
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cffdca.
..uuva..
.XZYYRX.
.XZYYYRX
.ooooooo
@S legl 16 50
..cfddca.
..cfddca.
..cfddca.
..cfddca.
..cfddca.
..cfddca.
.cfddca..
.cffdca..
..uuva...
.XZYYYX..
XZYYYRX..
ooooooo..
@S legr 23 50
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cffdca..
..uuva...
.XZYYRX..
.XZYYYRX.
.ooooooo.
@S airl 17 51
.cfddca.
.cfddca.
.cfddca.
.cffdca.
.XZYYRX.
.XYYYRX.
.XRYRRX.
..oooo..
@S airr 23 51
.cfddca.
.cfddca.
.cfddca.
.cffdca.
.XZYYRX.
.XYYYRX.
.XRYRRX.
..oooo..
@S armr 13 40
..HJI
.HJIG
.HJIG
HJIIG
HJIIG
HJIHG
HIHHG
HJIHG
HJIHG
.HHHG
.e43r
.e33r
..rr.
@S arml 28 39
IHG...
IIHG..
IIIHG.
HIIIHG
.HIIHG
.HIIHG
..HIHG
..GIHG
.GHHG.
e433r.
.r32r.
..rr..
@S bag 28 45
..htww..
..htww..
.MMMMMM.
MPQQPPNM
MPPPPPNM
MNPPPNNM
MPNWNPNM
MPPNPPNM
.MMMMMM.
@E head 12 18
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
.BCDDDDDCCCADCC3qqqq4r..
.BCCDDDCCe432qqq3wkiqr..
..BCCDDCCe3r223q3wjiqr..
..BCCCDCCe3r233q3wjiq4r.
...BCCCCAe32233cddc332r.
.....BCCAAe2233333333Lr.
......AAAe22223333333r..
.........e2222233333r...
.........eee22222rr.....
@E blink 28 30
3333
3b33
33bb
@E body 16 37
...TUUUUT.....
..HTVWWVVTG...
..HTTVVVVUTG..
.HJIITTTPNUTG.
.HJIIIIIIPNTG.
HJIIIIIIIIPNG.
HJIIIIIIIIIPG.
HJIIIIIIIIIIG.
HJIIIIIIIIIIG.
HJIIIIIIIIIIG.
HJIIIIIIIIIHG.
HIHHHHHHHHHHG.
GHHHHHHHHHHG..
.cffdddddcca..
.cffdddddcca..
@E arm 19 40
..HJI.
.HJIIG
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
@E leg 20 48
cffddca
cffddca
cffddca
cffddca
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
@W bag 19 45
...htww...
...htww...
.MMMMMMMM.
MPQQQPPPNM
MPPPPPPPNM
MNPPPPPNNM
MPNNWWNNNM
MPPPNNPPNM
.MMMMMMMM.
@W FIX body 20 38
.......N....
......PN....
.....PN.....
....PN......
....PN......
....PN......
...PN.......
...PN.......
@N head 12 18
............BB..........
.......BB..BFEB.........
......BDEBBDEEDBB.......
....BBDEEEEDEEFEDDBAA...
...BDEEFFEEDEFFEEDDCAA..
..BDEEFFEEDDEEFEEEDDCCA.
..BDEEFEEDCDDEEEEEDDCCA.
.BDDEEEEDDCCDDEEEEDDCCA.
.BDDEEEDDCDDDDDEEDDCCCA.
.BDDDEDDCDDEEDDDDDDCCCA.
.BCDDDDCCDEEDDDCDDDDCCA.
.BCDDDCCDDEEDDCDDDDDCCA.
.BCCDDCDDDDDDCCDDDDCCCA.
.e3CDCCDDDDDDCDDDDCCA2r.
.e32CCCDDDDDCCDDDCCCA1r.
..e2CDCCDDDCCDDDCCDCr...
....BDDCCDDCBCDDCCCA....
.....BCCBCDCABCCABCA....
......BA.BCA..BA..A.....
.......TUVVVUUT.........
@N body 17 37
....UVVVVU....
..HTVWVVVVUG..
.HJTTUUUUTTNG.
HJJIIIIIINPHHG
HJJIIIIINPHIHG
HJIIIIINPHIIHG
HJIIIINPHIIIHG
HJIIINPHIIIIHG
HJIIINPHIIIIHG
HJIINPHIIIIIHG
HJINPHIIIIIIHG
HINPHHHHHHHHHG
GNPHHHHHHHHHGG
.acfdddadddcc.
.acfddcaddcca.
@N legl 17 50
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cffdca.
..uuva..
.XZYYYX.
.XYYYRX.
.oooooo.
@N legr 23 50
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cffdca.
..uuva..
.XZYYRX.
.XYYYRX.
.oooooo.
@N armr 30 39
IHG..
IIHG.
IIHG.
IIIHG
HIIHG
HIIHG
HIIHG
HIIHG
HIIHG
HHHG.
e32r.
e32r.
.rr..
@N arml 14 39
..HJI
.HJIH
HJIIG
HJIH.
HJIG.
HJIG.
HJIG.
HJIH.
.HIHG
.e43r
.e33r
..rr.
@N bag 12 45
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
# IDA HALE (id ida, 50): the pastor's wife; plays the organ, bakes, hums the hymn. Round and soft: the widest thing about
# her head is the curls at her jaw, and her skirt is a bell. Who she is at 1x: sky blue under a rose apron, a set bob with a flower
# at the temple, the hymn book held to her heart.
# ======================================================================================================================
COLOURS['ida'] = dict(FAIR, **{
    '3': '#f4c3a4', '4': '#fee3c4', 'p': '#f0b09a', 'L': '#b84a52',
    'A': '#40281a', 'B': '#664226', 'C': '#8f6438', 'D': '#b88a55', 'E': '#d9b377', 'F': '#f2dcae',
    'G': '#1f2f4c', 'H': '#385781', 'I': '#4a74a4', 'J': '#7fa8cf',
    'M': '#5f2c3a', 'N': '#b06d74', 'P': '#dda39f', 'Q': '#f4cfc6',
    'T': '#6f7690', 'U': '#b4bccb', 'V': '#e2e5ea', 'W': '#ffffff',
    'a': '#5a3a30', 'c': '#94694f', 'd': '#c4937a', 'f': '#e6bd9f',
    'X': '#21140f', 'R': '#38231a', 'Y': '#5e3c2a', 'Z': '#9a6c4c',
    'k': '#35222a', 'w': '#eef0ec', 'i': '#2f4a74', 'j': '#6f97c2', 'b': '#7a5a3c',
    'v': '#a03a56', 'u': '#e98a98', 'h': '#33202c', 't': '#6d2c3a', 's': '#e0b657'})
BLACK['ida'] = dict({k: COAL[k] for k in 'GHIJ'}, **SLATE, **BOOT, **{'a': '#131117', 'c': '#2b2833', 'd': '#474351', 'f': '#6f6a7a',
                    'v': '#8f8a9c', 'u': '#e6e1e6', 't': '#5a2a34', 'h': '#2a1820'})
GAIT['ida'] = {'fps': 11, 'bob': (1, 0, -1, 0), 'sway': (0, -1, -1, 0, 0, 1, 1, 0), 'roll': (0, 1, 0, 0, 0, -1, 0, 0), 'reach': 3, 'drop': (6,), 'hip': 51, 'small': 1, 'still': (), 'low': 59}      # she rolls over the foot she stands on, her head a step behind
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
...e323ppp332233ppp32222r...
....ee33333L3333L33322rr....
.....e333333LLLL333322r.....
.....e3333333223333322r.....
......e33333333333222r......
........e3333332222r........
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
....GHNNNNNNNNNNNNNHG.....
....HJIQQPPPPPPPPNIHG.....
...HJIIQPPPPNPPPPNIIHG....
...HJIIQPPPPNPPPPPNIHG....
..HJJIQQPPPPPNPPPPNIIHG...
..HJJIQPPNPPPPPPPPNIIHG...
..HJJIQPPNPPPPPNPPNIHHG...
.HJJIIMNNNNNNNNNNNMIIHHG..
.HJIIHIIIIHIIIIIHIIIHIHG..
.GHHHGHHHHGHHHHHGHHHGHGG..
@S legl 17 55
..cfda.
..cfda.
..cfda.
..cfda.
.XZYYX.
XZYYYRX
ooooooo
@S legr 25 55
.cfda..
.cfda..
.cfda..
.cfda..
.XZYRX.
.XZYYRX
.oooooo
@S armr 12 39
..HJJI
.HJJIG
.HJJIG
HJJIIG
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
.BDEDBCDDEEDDCe44333kkkk3r..
BDEFEDBCDEDDCCe43233kwij34r.
BEFFEDBCCDDCCBe43233p33333r.
BEFEDDBCCCCCB.e2333ppp333r..
BDEDDCBBBBBB..e2333pp333Lr..
.BDDCCA.....e32233333333r...
..BAAA......e32123333333r...
............e3211r33333r....
............e3221.rrrrr.....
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
.........e322r..........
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
..e32BCDCCBDDDDDCCBCCCA2r...
...eeBCCCCCBDDDCCBCCCCArr...
......BBCCCCBBBBBCCCBA......
........AABBBBBBBAAA........
.........e33333222r.........
.........e33332222r.........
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
....HJJIIIQPNIQPNIIIIHG...
....HJJIIQPNIIIQPNIHIHG...
...HJJIHIQPNIIIQPNIIHIHG..
...HJJIHIMMIIIIIMMIIHIHG..
...HJJIHIIIIHIIIIIHIIHIHG.
..HJJIIHIIIIHIIIIIHIIHIIHG
..HJIIHIIIIIHIIIIIHIIIHIHG
..GHHHGHHHHHGHHHHHGHHHGHGG
@N legl 17 55
..cfda.
..cfda.
..cfda.
..cfda.
..XZYX.
.XZYYRX
.oooooo
@N legr 24 55
.cfda..
.cfda..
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
@W FIX body 26 50
IHI...
IHI..H
IHI..H
IHI..H
@S WALK legr 24 55
.cfda..
.cfda..
.cfda..
.cfda..
.XZYRX.
.XZYYRX
.oooooo
@S WALK armr 12 39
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
"""

# ======================================================================================================================
# JUNE PRUITT (id june), 26, carries the mail. Who she is at 1x: a navy postman's cap over copper hair, one thick plait over
# her shoulder, a red band at her neck and her shirt open at the collar, a pale canvas mailbag nearly as wide as she is, tall brown boots, and a letter held out to you.
# In mourning the bag and the letter stay at the post office and the coat is buttoned to the neck.
# ======================================================================================================================
COLOURS['june'] = dict(FAIR, **{
    '3': '#f2bd98', '4': '#fddcb6', 'p': '#e39070', 'L': '#ad4a42',
    'A': '#481b10', 'B': '#702e1a', 'C': '#9a4420', 'D': '#c4622e', 'E': '#e48a48', 'F': '#f8bb78',
    'G': '#161c3c', 'H': '#253363', 'I': '#3a4f94', 'J': '#6680c0',
    'M': '#584429', 'N': '#a18759', 'P': '#d0b987', 'Q': '#f0e2ba',
    'T': '#6f6a78', 'U': '#bcb7c0', 'V': '#e4e0df', 'W': '#fffdf4',
    'a': '#1b1d28', 'c': '#343847', 'd': '#525869', 'f': '#7e8599',
    'X': '#2a170e', 'R': '#4c2c1a', 'Y': '#7c4c2c', 'Z': '#b27a48',
    'k': '#3a1f1a', 'w': '#eef0ea', 'i': '#2f5a4a', 'j': '#6ea486', 'b': '#8a4422',
    'q': '#1a1b2b', 'z': '#59627f', 'v': '#8a2426', 'u': '#d24a3c', 'h': '#3a2114', 't': '#7c4a2a', 's': '#ecc054'})
BLACK['june'] = dict({k: COAL[k] for k in 'GHIJ'}, **ASH, **BOOT, **{'v': '#46424f', 'u': '#8a8698', 't': COAL['I'], 'h': COAL['I'], 's': '#8a8698',
                     'q': '#17151b', 'z': '#46424f'})
BLACK_SKIP['june'] = ('bag', 'back')
GAIT['june'] = {'fps': 12, 'reach': 3, 'drop': (6,), 'hip': 51}
ORDER['june'] = {'W': 'back armf legf leg low body hat arm head', 'N': 'legl legr low body arml bag armr head hat'}
GRIDS['june'] = """
@S head 10 15
........GGGGGGGGGGGG........
......GHJJJJIIIIIIIIHG......
.....HJJJJJIIssIIIIIHHG.....
.....HJJJIIIsssshIIIHHG.....
.....GqqqqqqqqqqqqqqqqG.....
...BEqzzzzzqqqqqqqqqqqqCA...
..BEFqqqqqqqqqqqqqqqqqqEDA..
..BEFDC22222222222222CDEDA..
..BEFDC3bbb334433bbb2CDEDA..
..BEEDC3kkk334433kkk2CDEDA..
..BDEDC4wij333333jiw2CDDCA..
..BDDDC3wjj332333jjw2CDDCA..
...BDDC3pp33322333pp2BDCA...
...BCDB3333L3333L3322BCCA...
....BCBe3333LLLL3322rBCA....
....BDEBe3333332222rAA......
...BEFDDBee333322rr.........
....BEFDCA..................
....BDDCEA..................
.....BCEFDA.................
......BEFDCA................
......BDDCEA................
.......BCEFA................
......BEFDCA................
......BDDCEA................
.......BCEFA................
......BEFDCA................
.......BDDCA................
.......vuuv.................
.......BEDA.................
.......BEDCA................
........BDA.................
.........B..................
@S blink 18 24
333334433333
333333333333
kkk332333kkk
@S body 10 32
..........e122221r..........
..........vuuuuuvv..........
.......GHHWe3333rVHHG.......
......HJJIWe3443rVItHG......
......HJIIIW3pp3VItthG......
......HJIIIIW33VItthHG......
......HJIIIIHWVItthIHG......
......HJIIIIHIItthIIHG......
.......HIIIIHstthIIHG.......
.......HJIIIItthIIIHG.......
.......HJIIItthIIIIHG.......
......HJIIItthsIIIIIHG......
......HJIItthIHIIIIIIHG.....
.......HJtthIIHIIIIIIHG.....
......HJJthIIIHIIIIIIIHG....
......HJIhIIIIHIIIIIHIHG....
......GHHGHHHHGHHHHHGHHG....
@S BLACK body 10 32
..........e122221r..........
..........vuuuuuuv..........
.......GHHvuuuuvvvHHG.......
......HJJIIvuuvIIIItHG......
......HJIIIIvvIIIItthG......
......HJIIIIHsIIItthHG......
......HJIIIIHIIItthIHG......
......HJIIIIHIItthIIHG......
.......HIIIIHstthIIHG.......
.......HJIIIItthIIIHG.......
.......HJIIItthIIIIHG.......
......HJIIItthsIIIIIHG......
......HJIItthIHIIIIIIHG.....
.......HJtthIIHIIIIIIHG.....
......HJJthIIIHIIIIIIIHG....
......HJIhIIIIHIIIIIHIHG....
......GHHGHHHHGHHHHHGHHG....
@S low 18 49
cfdddddaddddca
cfddddaacfddca
@S WALK legl 16 49
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cffdca.
.XZZYYX.
.XZYYRX.
.XZYYRX.
.XZYYRX.
.XZYYYX.
XZYYYYRX
XZYYYRRX
oooooooo
@S WALK legr 24 49
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cffdca.
.XZZYYX.
.XZYYRX.
.XZYYRX.
.XZYYRX.
.XZYYYX.
XZYYYYRX
XZYYYRRX
oooooooo
@S legl 14 49
...cfddca.
...cfddca.
...cfddca.
..cfddca..
..cffdca..
.XZZYYX...
.XZYYRX...
.XZYYRX...
.XZYYRX...
.XZYYYX...
XZYYYYRX..
XZYYYRRX..
oooooooo..
@S legr 25 49
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cffdca.
.XZZYYX.
.XZYYRX.
.XZYYRX.
.XZYYRX.
.XZYYYX.
XZYYYYRX
XZYYYRRX
oooooooo
@S airl 16 49
.cfddca.
.cfddca.
.cffdca.
.XZZYYX.
.XZYYRX.
.XZYYRX.
.XZYYYX.
.XYYYRX.
.XRYRRX.
..oooo..
@S airr 24 49
.cfddca.
.cfddca.
.cffdca.
.XZZYYX.
.XZYYRX.
.XZYYRX.
.XZYYYX.
.XYYYRX.
.XRYRRX.
..oooo..
@S bag 7 42
.TTT........
TWWWT.TTT...
TWVWWTWWWT..
.MMMMMMMMMM.
MQQQQQQPPPNM
MQQPPPPPPPNM
MQPPPPPPPPNM
MPPPPPPPPNNM
MNPPPPPPNNPM
MQNNNssNNPNM
MQQPPhhPPPNM
MQPPPPPPPPNM
MQPPPPPPPNNM
MNPPPPPNNNNM
.MNNPPNNNNM.
..MMMMMMMM..
@S armr 11 36
...HJJ
..HJJI
..HJII
.HJJIG
.HJIIG
.HJIIG
HJJIG.
HJIIG.
HJIHG.
HJIHG.
TWVU..
e433r.
e332r.
.rrr..
@S arml 21 35
........IIHG..
........IIIHG.
........HIIHG.
........HIIIHG
TTTTTTTTTGIIHG
TWWWWWWWTGIIHG
TUWWWWWUTGIIHG
TWUWvWUWTIIIHG
TWWUuUWe4WJIHG
TWWWWWWe3VIIHG
TTTTTTTTrrTGG.
@S BLACK arml 31 35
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
.e43r.
.e32r.
..rr..
@E head 10 15
........GGGGGGGGGGGG........
......GHJJJJIIIIIIIIHG......
.....HJJJJJIIIIIIIIIIHG.....
.....HJJJIIIIIIIIIIssHG.....
.....GqqqqqqqqqqqqqqqqqG....
....BEDCCqqqqqqqqqzzzzzzzq..
...BEFEDDCCDDCqqqqqqqqqqqqq.
...BEFEDDDCDDCB2222222222r..
...BEEDDDCDDDC333333bbb34r..
...BEDDDCCDDCBe44233kkkk3r..
...BDDDCCDDDCBe41423kwij34r.
...BDDDCCDDCBAe434233wjj34r.
....BDDCCDDCBAe2433ppp333r..
....BCDDCDDCBAe2233pp333Lr..
.....BCDDDCBe11r22333333r...
......BEDDCBe11r2223333r....
.......BEDDCBe1rr22222r.....
.........BEFDCA.............
...........BDDCEA...........
............BCEFDA..........
.............BEFDCA.........
.............BDDCEA.........
..............BCEFA.........
.............BEFDCA.........
.............BDDCEA.........
..............BCEFA.........
..............BDDCA.........
..............vuuv..........
..............BEDA..........
..............BEDCA.........
...............BDA..........
................B...........
@E blink 30 24
3333
3333
3kkk
@E body 14 32
.......e1122r.......
.......vuuuuv.......
.....GHWe3333rG.....
....HJJIWV333rIG....
...HJJIIIIWV3tIHG...
...HJIIIIIIthIIHG...
...HJIIIIItthIIHG...
...HJIIIItthIIIHG...
...HJIIItthIIIHG....
....HJItthIIIIHG....
....HJtthIIIIIHG....
....HtthIIIIIIHG....
....HthIIIIIIIHG....
...HJJIIIIIIIIIHG...
...HJIIIHIIIIIIHG...
...HJIIIHIIIIIIHG...
...GHHHHGHHHHHHGG...
....cffddddddcca....
....cffddddddcca....
@E BLACK body 14 32
.......e1122r.......
.......vuuuuv.......
.....GHvuuuuuvG.....
....HJJIvvuuvIIG....
...HJJIIIIvvtIIHG...
...HJIIIIIIthIIHG...
...HJIIIIItthIIHG...
...HJIIIItthIIIHG...
...HJIIItthIIIHG....
....HJItthIIIIHG....
....HJtthIIIIIHG....
....HtthIIIIIIHG....
....HthIIIIIIIHG....
...HJJIIIIIIIIIHG...
...HJIIIHIIIIIIHG...
...HJIIIHIIIIIIHG...
...GHHHHGHHHHHHGG...
....cffddddddcca....
....cffddddddcca....
@E leg 20 51
cffddca
cffddca
cffddca
XZZYYYX
.XZYYRX
.XZYYRX
.XZYYRX
.XZYYRX
@E flat 20 59
.XZYYYYX.
.XYYYYYYX
.oooooooo
@E heel 20 58
.XZYYYYX.
.XYYYYYYX
.oooooRo.
@E toe 20 57
.XYYX....
.XZYYYX..
..XYYYYX.
....oooo.
@E hang 20 57
.XZYYX...
.XYYYYYX.
..XRYYYRX
....oooo.
@E bag 12 41
.TTT........
TWWWT...TT..
TWVWWT.TWWT.
.MMMMMMMMMM.
MQQQQQQPPPNM
MQQPPPPPPPNM
MQPPPPPPPPNM
MPPPPPPPPNNM
MNPPPPPPNNPM
MQNNNssNNPNM
MQQPPhhPPPNM
MQPPPPPPPPNM
MQPPPPPPPNNM
MNPPPPPNNNNM
.MNNPPNNNNM.
..MMMMMMMM..
@E arm 17 35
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
.TWVU.
..e43r
..e33r
...rr.
@E back 29 37
.....TTTT
....TWWWT
....TWvWT
...TWWUT.
HHHe4WWT.
IIVe433T.
IIVe33r..
GGGrrr...
@W body 17 32
.....e2211r.....
.....vuuuuv.....
...He3333rVHG...
..HJe333VTItIG..
.HJIe3VTIIthIHG.
.HJIIIIIIthIIHG.
.HJIIIIItthIIHG.
.HJIIIItthIIIHG.
..HJItthIIIIIHG.
..HtthIIIIIIHG..
..HthIIIIIIIHG..
..HJIIIIIIIIHG..
..HJIIIIIIIIHG..
.HJJIIIIIIIIIHG.
.HJIIIIIIHIIIHG.
.HJIIIIIIHIIIHG.
.GHHHHHHHGHHHGG.
..cffddddddcca..
..cffddddddcca..
@W BLACK body 17 32
.....e2211r.....
.....vuuuuv.....
...HvuuuuuvHG...
..HJIvuuvvItIG..
.HJIIIvvIIthIHG.
.HJIIIIIIthIIHG.
.HJIIIIItthIIHG.
.HJIIIItthIIIHG.
..HJItthIIIIIHG.
..HtthIIIIIIHG..
..HthIIIIIIIHG..
..HJIIIIIIIIHG..
..HJIIIIIIIIHG..
.HJJIIIIIIIIIHG.
.HJIIIIIIHIIIHG.
.HJIIIIIIHIIIHG.
.GHHHHHHHGHHHGG.
..cffddddddcca..
..cffddddddcca..
@W back 27 41
....TTT.
...TWWWT
...TWVWT
MMMMMMM.
PPPPPPNM
PPPPPPNM
PPPPPPNM
PPPPPNNM
PPPPPPNM
PPPPPPNM
PPPPPNNM
PPPPPPNM
PPPPPNNM
PPPNNNNM
PPNNNNM.
MMMMMM..
@W arm 11 35
..............HJIG..
.............HJIIG..
.............HJIIHG.
TTTTTT.......HJIIHG.
TWWWWT.......HJIIHG.
TWvuWT......HJIIHHG.
TWWWe4WVHHHHJJIIHG..
TUWWe33UJIIIIIIIHG..
TTTTTrrTHIIIIIIHG...
........GHHHHHHG....
@W BLACK arm 23 35
..HJIG..
.HJIIG..
.HJIIHG.
.HJIIHG.
.HJIIHG.
.HJIIHG.
.HJIIHG.
.HJIHG..
.HJIHG..
.HJIHG..
.TWVU...
.e43r...
.e33r...
..rr....
@N head 10 15
........GGGGGGGGGGGG........
......GHJJJJIIIIIIIIHG......
.....HJJJJJIIIIIIIIIHHG.....
.....HJJJIIIIIIIIIIIHHG.....
.....GqqqqqqqqqqqqqqqqG.....
....BGqqqqqqqqqqqqqqqqGA....
...BEDCCCCCCCCCCCCCCCCDCA...
..BEFEDCDEEFDDCDDEEDCDDCCA..
..BEFEDDCDEEFDDCDDEEDCDDCA..
..BEEDDDDCDEEFDDCDDEEDCDCA..
..BDDCDDDDCDEEFDDCDDEDCDCA..
..BDEDCCDDDCDEEFDDCDEDCDCA..
...BDEEDCCDDCDDEEFDCDEDCCA..
....BDDEEDCCDCDDEEDCDEDCCA..
....eBCDDEEDCCCDDEEDCDDCA...
.....eeBCCDDEEDCCDDEDCDCA...
........e1BBCCDDEDCCDDCA....
..........e122BBCCDDCCAA....
..................BCCDCA....
..................BEFDCA....
..................BDDCEA....
...................BCEFA....
....................BDCA....
.....................BA.....
@N body 10 32
..........e122221r..........
.........vuuuuuuuuv.........
.......GHHvvuuuuvvHHG.......
......HJItIIIvuvIIIIHG......
......HJItthIIvIIIIIHG......
......HJIItthIIIIIIIHG......
......HJIIItthIIIIIIHG......
......HJIIIItthIIIIIHG......
.......HJIIIItthIIIHG.......
.......HJIIIIItthIIHG.......
.......HJIIIIIItthIHG.......
......HJIIIIIIIItthIHG......
......HJIIIIIIIIItthHG......
......HJIIIIHIIIIIttHG......
.....HJJIIIIHIIIIIIIHHG.....
.....HJIIIIIHIIIIIIIIHG.....
.....GHHHHHHGHHHHHHHHGG.....
@N low 17 49
cfdddddaddddca
cfddddaacfddca
@N legl 16 49
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cffdca.
.XZZYYX.
.XZYYRX.
.XZYYRX.
.XZYYRX.
.XZYYRX.
.XZYYYRX
.XYYYRRX
.ooooooo
@N legr 24 49
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cffdca.
.XZZYYX.
.XZYYRX.
.XZYYRX.
.XZYYRX.
.XZYYRX.
XZYYYRX.
XYYYRRX.
ooooooo.
@N bag 29 41
........TTT.
.......TWWWT
.TWWT.TWWVWT
.MMMMMMMMMM.
MQQQQPPPPPNM
MQQPPPPPPPNM
MQPPPPPPPPNM
MQPPPPPPPNNM
MPPPPPPPPPNM
MPPPNPPPPPNM
MQPPPNNPPNNM
MQPPPPPPPPNM
MPPPPPPPPNNM
MNPPPPPNNNNM
.MNNPPNNNNM.
..MMMMMMMM..
@N armr 30 35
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
@N arml 12 35
..HJJI
.HJJIG
.HJJIG
HJJIIG
HJJIIG
HJJIHG
HJIIG.
.HIIHG
..GGG.
@N BLACK arml 12 35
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
.TWVU.
.e43r.
.e33r.
..rr..
@W FIX head 16 18
HssJIIIIIIIIIIIIHG
..................
..................
..................
..................
..................
..................
..................
..................
..................
..................
..................
..................
..................
........_BBCCB....
....________......
....________......
....________......
....________......
....________......
....________......
....________......
....________......
....________......
....________......
....________......
....________......
....________......
....________......
@W hat 17 35
..BD
.BEC
BEFC
BDDC
.BEC
BEFC
BDDC
.vuv
.BEC
.BDC
..B.
"""

# ======================================================================================================================
# CORA VANCE (id cora), 51, the schoolteacher: she counts things. Who she is at 1x: tall and narrow, a high dark knot with a
# pencil through it, cat's-eye glasses, a white collar on a long straight burgundy dress, and a school slate with a tally on it
# held at her side. In mourning the slate stays at school.
# ======================================================================================================================
COLOURS['cora'] = dict(FAIR, **{
    '3': '#f1c2a4', '4': '#fbe0c6', 'p': '#df9484', 'L': '#a63a44',
    'A': '#17111b', 'B': '#261b28', 'C': '#3b2a36', 'D': '#554049', 'E': '#83707a', 'F': '#c6bcc2',
    'G': '#2c0e1a', 'H': '#571a2e', 'I': '#8c2d45', 'J': '#bf5a69',
    'M': '#3e2616', 'N': '#7a5230', 'P': '#a97a48', 'Q': '#d6ad72',
    'T': '#77707e', 'U': '#bcb8c4', 'V': '#e4e2e6', 'W': '#ffffff',
    'a': '#28222e', 'c': '#474050', 'd': '#696072', 'f': '#938a9a',
    'X': '#141118', 'R': '#25202a', 'Y': '#463e4a', 'Z': '#8c8292',
    'k': '#2c1c22', 'w': '#eef0ee', 'i': '#4c3a26', 'j': '#94784e', 'b': '#4a343c',
    'q': '#232b36', 'v': '#571a2e', 'u': '#a8405a', 'h': '#6e4a20', 't': '#e8c9a0', 's': '#e6b246'})
BLACK['cora'] = dict({k: COAL[k] for k in 'GHIJ'}, **SLATE, **BOOT, **{'v': '#1b1920', 'u': '#5d596a'})
BLACK_SKIP['cora'] = ('bag', 'back')
GAIT['cora'] = {'fps': 10, 'bob': (0, 0, -1, -1), 'reach': 2, 'drop': (6,), 'hip': 51, 'small': 1, 'low': 59}      # upright and even: her head hardly moves
ORDER['cora'] = {'W': 'armf legf leg low body arm head hat', 'N': 'legl legr low body arml armr head hat'}
GRIDS['cora'] = """
@S head 10 13
...........BBBBBB...........
.........BBDEEDDCBBhhh......
.........BDEFEDDCCAssth.....
.......hhBDEEDDDCCAhhh......
......hssABCDDDCCBA.........
.......hBBvuuuuuvvBA........
......BBDEEEDDDDDDCCBA......
.....BDEFFEEDDDDEEDDDCA.....
....BDEFFEEDDCCDDEEEDDCA....
....BDEFEEDCCCCCCDDEEDCA....
....BDEEDCC333333CCDEDCA....
....BDEDC3333443333CDDCA....
....BDDC333444433332CDCA....
....BDDq3bbb3443bbb2qDCA....
....BDDqqqqqq33qqqqqqDCA....
....BCDCqwiiqqqqiiwqCDCA....
....BCCeqwjjq33qjjwqrCCA....
.....BCe3qqq3223qqq2rCA.....
......Be3pp233332pp2rA......
.......e3333LLLL3322r.......
........e3333332222r........
..........ee3322rr..........
@S blink 19 28
333qqqq333
kkkq33qkkk
@S body 10 35
...........e1221r...........
.........TWWe21rVVT.........
........HTWWWssVVUTG........
.......HJITTWWVVTTIHG.......
.......HJIIITTTTIIIHG.......
.......HJIIIIHIIIIIHG.......
.......HJIIIIHIIIIIHG.......
........HJIIIHIIIIHG........
........HJIIIHIIIIHG........
.........HJIIHIIIHG.........
.........MPPPNssNPM.........
.......HJIIIHIIIIHG.........
......HJJIIIHIIIIIHG........
......HJIIIIHIIIHIHG........
......HJIIHIIIIIHIHG........
......HJIIHIIIIIHIHG........
......HJIIHIIIIIHIHG........
.....HJJIIHIIIIIHIIHG.......
.....HJJIIHIIIIIHIIHG.......
.....GHHHHGHHHHHHGHGG.......
@S legl 16 55
..cfda.
..cfda.
..cfda.
..cfda.
..XZYX.
.XZYYRX
.oooooo
@S legr 26 55
cfda...
cfda...
.cfda..
.cfda..
.XZYX..
XZYYRX.
oooooo.
@S bag 21 40
MMMMMMMMMMMMM
MQQQQQQQQQPPM
MQqqqqqqqqqNM
MQqUqUqUqUqNM
MQqUqUqUqWWNM
MQqUqUWWWUqNM
MQqWWWqUqUqNM
MQWUqUqUqUqNM
MQqqqqqqqqqNM
MPNNNNNNNNNNM
MMMMMMMMMMMMM
@S armr 13 37
..HJJ
.HJII
.HJII
HJIIG
HJIG.
HJIG.
HJIG.
HJIG.
HJIG.
HJIG.
HJHG.
HJHG.
TWVU.
e43r.
e32r.
.rr..
@S arml 27 38
..IHG...
..IIHG..
..HIIHG.
...HIIHG
....HIHG
....HIHG
....HIHG
....HIHG
....IIHG
.e44WIHG
e433VIHG
e332UHG.
.rrrTG..
@S BLACK arml 30 37
IHG..
IIHG.
IIHG.
HIIHG
.HIHG
.HIHG
.HIHG
.HIHG
.HIHG
.HIHG
.HIHG
.HIHG
.TWVU
.e43r
.e32r
..rr.
@E head 10 13
........BBBBBB..............
......BBDEEDDCBBhhh.........
......BDEFEDDCCAssth........
....hhBDEEDDDCCAhhh.........
...hssABCDDDCCBA............
....hh.BvuuuuvvBBB..........
.......BDDEEDDDDDDBBB.......
......BDEFFEEDDDEEDDDBA.....
......BDEFEEDDEEFFEDDDCA....
.....BDDEEDDDEEFFEDDCCCr....
.....BDDDDDDEEFEDDCC3334r...
.....BCDDDDEEEDDCC333344r...
.....BCDDDDEEDDC33333334r...
.....BCCDDDDDDCC3333bbb3r...
.....ABCDDDDDCCe43qqqqqqr...
......ABCDDDDCCe43q3wiiqr...
.......ABCDDCCAe43q3wjjqr...
........ABCCCAA.e33qqqq34r..
.........AAAA...e233ppp3r...
................e223333Lr...
................r223333r....
.................rr222r.....
@E blink 29 28
3333
3kkk
@E body 14 33
........e3211r......
........e3221r......
........e3322r......
.......TWWe22VT.....
......HTWWWWVVT.....
.....HJJTTWVVTIG....
....HJJIIITTTIIHG...
....HJIIIIIIIIIHG...
....HJIIIIIIIIIHG...
....HJIIIIIIIIHG....
.....HJIIIIIIIHG....
.....HJIIIIIIHG.....
.....MPPPPPPNNM.....
.....HJIIIIIIHG.....
....HJJIIIIIIIHG....
....HJIIIHIIIIHG....
....HJIIIHIIIIHG....
....HJIIIHIIIIHG....
....HJIIIHIIIIIHG...
....HJIIIHIIIIIHG...
...HJJIIIHIIIIIHG...
...GHHHHHGHHHHHGG...
@E arm 18 38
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
.HJIHG
.TWVU.
..e43r
..e33r
...rr.
@E back 26 41
....MMMM
....MQPM
....MQPM
....MQPM
....MQPM
HIIIMQPM
HIIVe44M
GHHUe33M
...Trr.M
....MNNM
....MMMM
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
.oo.oooo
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
@W arm 11 38
..............HJIG..
.............HJIIG..
.............HJIIHG.
MMMMMMMMMMM..HJIIHG.
MQQQQQQQPPM..HJIIHG.
MQqqqqqqqNM..HJIIHG.
MQUqUqUqWNM..HJIIHG.
MQUqUqWWUNMHHJJIIHG.
MQUqUWUe4WVJJIIIIHG.
MQUWWqe433UIIIIIHG..
MPNNNNe332THHHHHG...
MMMMMMMrrrGGGGGG....
@W BLACK arm 23 38
..HJIG.
.HJIIG.
.HJIIHG
.HJIIHG
.HJIIHG
.HJIIHG
.HJIIHG
.HJIHG.
.HJIHG.
.HJIHG.
.HJIHG.
.TWVU..
.e43r..
.e33r..
..rr...
@N head 10 13
...........BBBBBB...........
......hhhBBDEEDDCBB.........
.....htssBDEFEDDCCA.........
......hhhBDEEDDDCCAhh.......
.........ABCDDDCCBAssh......
........BBvuuuuuvvBA........
......BBDEEEDDDDDDCCBA......
.....BDEFFEEDDDDEEDDDCA.....
....BDEFFEEDDDDDDEEEDDCA....
....BDEFEEDDDDDDDDEEDDCA....
....BDEEDDDDCCDDDDDEEDCA....
....BDEDDCDDDDDDCDDDEDCA....
....BDDDDCDDEDDDCDDDDCCA....
....BDDDCDDEEDDDDCDDDCCA....
....BCDDCDDEDDDDDCDDCCCA....
....BCDCDDDDDDDDDDCDCCCA....
....eBCCDDDDDDDDDDCCCCAr....
....e3BCCDDDDDDDDCCCCA1r....
.....eeBCCDDDDDDCCCCArr.....
.......BBCCDDDDCCCCAA.......
.........ABBCCCCBBA.........
@N body 10 33
...........e3222r...........
...........e3322r...........
...........e2222r...........
.........TWWWWVVVUT.........
........HTWWVVVVVUTG........
.......HJITTTTTTTTIHG.......
.......HJIIIIIHIIIIHG.......
.......HJIIIIIHIIIIHG.......
.......HJIIIIIHIIIIHG.......
........HJIIIIHIIIHG........
........HJIIIIHIIIHG........
.........HJIIIHIIHG.........
.........MPPPPPPNNM.........
........HJIIIIHIIIHG........
.......HJJIIIIHIIIIHG.......
.......HJIIHIIIIIHIHG.......
.......HJIIHIIIIIHIHG.......
.......HJIIHIIIIIHIHG.......
.......HJIIHIIIIIHIHG.......
......HJJIIHIIIIIHIIHG......
......HJJIIHIIIIIHIIHG......
......GHHHHGHHHHHGHHGG......
@N legl 16 55
..cfda.
..cfda.
..cfda.
..cfda.
..XZYX.
.XZYYRX
.oooooo
@N legr 25 55
.cfda..
.cfda..
.cfda..
.cfda..
.XZYX..
XZYYRX.
oooooo.
@N armr 30 37
IHG..
IIHG.
IIHG.
HIIHG
.HIHG
.HIHG
.HIHG
.HIHG
.HIHG
.HIHG
.HIHG
.HIHG
.TWVU
.e32r
.e32r
..rr.
@N arml 13 37
..HJJ
.HJII
.HJII
HJIIG
HJIG.
HJIG.
HJIG.
HJIHG
.HIHG
.HIIH
..GGG
@N BLACK arml 13 37
..HJJ
.HJII
.HJII
HJIIG
HJIG.
HJIG.
HJIG.
HJIG.
HJIG.
HJIG.
HJHG.
HJHG.
TWVU.
e43r.
e32r.
.rr..
@S WALK body 10 35
...........e1221r...........
.........TWWe21rVVT.........
........HTWWWssVVUTG........
.......HJITTWWVVTTIHG.......
.......HJIIITTTTIIIHG.......
.......HJIIIIHIIIIIHG.......
.......HJIIIIHIIIIIHG.......
........HJIIIHIIIIHG........
........HJIIIHIIIIHG........
.........HJIIHIIIHG.........
.........MPPPNssNPM.........
........HJIIIHIIIIHG........
.......HJJIIIHIIIIIHG.......
.......HJIIIIHIIIHIHG.......
.......HJIIHIIIIIHIHG.......
.......HJIIHIIIIIHIHG.......
.......HJIIHIIIIIHIHG.......
......HJJIIHIIIIIHIIHG......
......HJJIIHIIIIIHIIHG......
......GHHHHGHHHHHHGHGG......
@S WALK legr 25 55
.cfda..
.cfda..
.cfda..
.cfda..
.XZYX..
XZYYRX.
oooooo.
"""

# ======================================================================================================================
# NELL HARTLEY (id nell), 39, the carpenter: cheerful, blunt, says every number twice. Who she is at 1x: a red-gold
# ponytail flung out to one side, a coral headband, a green checked shirt with the sleeves rolled, a tool belt, a hand on her hip and a
# saw in the other. In mourning the saw and the pouch stay in the shop and the sleeves are down.
# ======================================================================================================================
COLOURS['nell'] = dict(FAIR, **{
    '3': '#efb892', '4': '#fbd8b0', 'p': '#e59b7c', 'L': '#a8443e',
    'A': '#4a200f', 'B': '#6e3416', 'C': '#965020', 'D': '#c07a30', 'E': '#e0a24a', 'F': '#f8d080',
    'G': '#16301c', 'H': '#27502b', 'I': '#3f7a3e', 'J': '#76a85c',
    'M': '#3a2112', 'N': '#704422', 'P': '#a06a38', 'Q': '#d09a5c',
    'T': '#42464f', 'U': '#848a94', 'V': '#b9bec5', 'W': '#eef1f2',
    'a': '#231a16', 'c': '#43332a', 'd': '#66503f', 'f': '#927660',
    'X': '#1f140e', 'R': '#36241a', 'Y': '#5c3f2a', 'Z': '#94694a',
    'k': '#331c14', 'w': '#eef0ea', 'i': '#2f5c30', 'j': '#77a65a', 'b': '#7a4420',
    'v': '#a03a2c', 'u': '#ec7050', 'h': '#7a5010', 't': '#e6c49a', 's': '#f0c040'})
BLACK['nell'] = dict({k: COAL[k] for k in 'GHIJ'}, **SLATE, **ASH, **BOOT, **{'v': '#26232d', 'u': '#5d596a', 's': '#8a8698', 'h': '#965020', 't': '#c07a30'})
BLACK_SKIP['nell'] = ('bag', 'held', 'armb')
GAIT['nell'] = {'fps': 12, 'reach': 3, 'drop': (5, 8), 'hip': 51, 'swing': 1, 'pass': 1, 'held': {'S': 'arml', 'N': 'arml', 'E': 'armb', 'W': 'arm'}}
ORDER['nell'] = {'S': 'tail legl legr low body bag held arml armr head hat', 'N': 'legl legr low body bag held arml armr head hat',
                 'E': 'held armb armf legf leg low body bag arm head hat', 'W': 'armf legf leg low body held arm head hat'}
GRIDS['nell'] = """
@S tail 30 19
..BBBB...
.BEEEDB..
.EEFFEDB.
.DEFFEDCA
..DEFEDCA
..DEEEDCA
..CDEEDCA
..CDEEDCA
..CDEEDCA
..CDEDDCA
..CDEDDCA
..CDDDDCA
...CDDDCA
...CDDCCA
...CDDCA.
....CDCA.
....CDCA.
....CCA..
.....BA..
@S head 10 17
.........BBBBBBBBBB.........
.......BBEEFFEEDDDDBB.......
......BEEFFEEEDDDDDDCB......
.....BEFEuuuuuuuuuuDDCB.....
....BEuuuuEEFFEEDDDuuvvB....
....uuuBEEFFEEDDDCC3Cuvv....
....BBEEFFEEDDCC3443CBCA....
....BEEFEEDCC3344433CBCA....
....BEDDCC333444433332CA....
....BDC3bbbb3443bbbb2CCA....
....BDC3kkk334433kkk2CCA....
....BCe4wij333333jiw2rCA....
....e3e3wjj332333jjw2r2r....
....e2e3pp33322333pp2r2r....
.....ee3333L3333L3322rr.....
.......e3333LLLL3322r.......
........e3333332222r........
..........ee2222rr..........
@S blink 18 27
333334433333
333333333333
kkk332333kkk
@S body 10 35
...........e1221r...........
.........HJe3322rJG.........
.......GHJH433332GJHG.......
......HJIJH443332GJIHG......
......HJIJH433332GJIHG......
......HJIIJH4233GJIIHG......
......HJJIIH4232GIHIHG......
......HIJIHIH22GIHIIHG......
.......HIIHIIHGIIHIHG.......
.......GHHGHHIHHHGHHG.......
........HIHIIIIIHIHG........
.......HJIHIIIIIHIIHG.......
......MQPPPPPssPPPPPNM......
......MNNNNNNNNNNNNNNM......
@S low 16 49
cfdddddaddddca
cfddddaacfddca
@S legl 15 50
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cffdca..
.cfffca..
.XZYYX...
XZYYYRX..
XZYYRRX..
ooooooo..
@S legr 24 50
cfddca...
cfddca...
.cfddca..
.cfdddca.
..cfddca.
..cfddca.
..cffdca.
..cfffca.
..XZYYRX.
..XZYYYRX
..XZYYRRX
..ooooooo
@S airl 15 50
..cfddca.
..cfddca.
.cfdddca.
.cffdca..
.cfffca..
.XZYYX...
.XZYYRX..
.XYYYRX..
.XRYRRX..
..oooo...
@S airr 24 50
.cfddca..
.cfddca..
.cfdddca.
..cffdca.
..cfffca.
..XZYYRX.
..XZYYRX.
..XYYYRX.
..XRYRRX.
...oooo..
@S bag 14 47
MMMMM.
MQQPNM
MNNNNM
MQPPNM
MQPPNM
MQPPNM
MPPNNM
.MMMM.
@S armr 8 38
.....HJJ..
....HJJI..
...HJJIG..
..HHHGG...
.HJJIIG...
.HHHHHG...
.e443r....
.e4433r...
..e4433r..
...e4433r.
....e433r.
.....rrr..
@S WALK armr 11 38
...HJJ.
..HJJI.
..HJII.
.HHHGG.
.HJIIG.
.HHHHG.
.e443r.
.e433r.
.e433r.
.e43r..
.e43r..
e433r..
e332r..
.rrr...
@S BLACK armr 12 38
..HJJ.
.HJJI.
.HJII.
HJJIG.
HJIIG.
HJIIG.
HJIIG.
HJIG..
HJIG..
HJIG..
HJHG..
e433r.
e332r.
.rrr..
@S arml 30 38
.IIHG..
.IIIHG.
.HIIHG.
.HHHGG.
.HIIIHG
.HHHHHG
..e443r
..e433r
..e433r
..e43r.
..e43r.
..e433r
..e332r
...rrr.
@S BLACK arml 30 38
IIHG..
IIIHG.
HIIHG.
HIIIHG
HIIIHG
.HIIHG
.HIIHG
..HIHG
..HIHG
..HIHG
..HIHG
.e433r
.e332r
..rrr.
@E head 10 17
.........BBBBBBBBB..........
.......BBDEEuuEFFEBB........
......BDEFFEuvEEFFEDB.......
.BBB.BDEFFEDuvDEEFFEDB......
BEEDBDDEEEDuuvDDEEFFEDC.....
BEFEEuDDDDDuvCCDDEEFFEDr....
BEFFEDBDDDDuvCCC3DDEEFCr....
BEFFEDBCDDDuvCe33CDDEC4r....
BDEFEDABCDDuvCe333CCC334r...
BDEEDDA.BCCuvhssst33bbb34r..
BDDEDDA..BCCABe44333kkkk3r..
BCDDDCA...BCAAe43433kwij3r..
.BCDDCA....BAAe434333wjj34r.
.BCDDCA......Ae2433ppp3332r.
..BCDCA.....e3e2333pp333Lr..
..BCDCA.....e32123333333r...
...BCCA.....e3211r33333r....
...BCA......e3221.rrrrr.....
....BA......................
@E blink 30 27
3333
3333
3kkk
@E body 14 35
........JJe322r.....
......GHJJe333r.....
.....HJJIIJH433r....
....HJJIIHIJH433r...
...HJJIIIHIIJH433r..
...HJIIIHIIIIJH32r..
...HHHIHGHHIHIHHHG..
...HJIIIHIIIIHIIHG..
....HJIIHIIIHIHHG...
.....HHIGHHHGHHG....
....HJIIHIIIHIHG....
....HJIIHIIIHIHG....
....MQPPPPPPPPNM....
....MNNNNNNNNNNM....
....cffddddddcca....
....cffddddddcca....
@E leg 20 51
cffddca
cffddca
cffddca
cffddca
cffddca
cffddca
cfffdca
.XZYYX.
@E flat 20 59
.XZYYYYX.
.XYYYYYYX
.oooooooo
@E heel 20 58
........X.
.XZYYYYYYX
.XYYYYRXo.
.oooo.....
@E toe 20 57
.XYYX....
.XZYYYX..
..XYYYYX.
....oooo.
@E hang 20 57
.XZYYX...
.XYYYYYX.
..XRYYYRX
....oooo.
@E bag 17 48
MMMMM.
MQQPNM
MNNNNM
MQPPNM
MQPPNM
MQPPNM
MPPNNM
.MMMM.
@E arm 13 38
.....HJII..
....HJJIIG.
...HJJIIG..
..HHHHHG...
.HJJIIG....
.HHHHHG....
.e4433r....
..e44433r..
...e44333r.
.....e433r.
......rrr..
@E WALK arm 18 38
.HJII.
HJJIIG
HJJIIG
HHHHGG
HJIIHG
HHHHHG
.e443r
.e433r
.e433r
..e43r
..e43r
..e433r
..e332r
...rrr.
@E BLACK arm 18 38
.HJII..
HJJIIG.
HJJIIG.
HJJIIG.
HJIIHG.
HJIIHG.
.HJIHG.
.HJIHG.
.HJIHG.
.HJIHG.
..HIHG.
..e433r
..e332r
...rrr.
@W arm 19 38
......IIHG.
.....HJIIHG
.....HJIIHG
.....HHHHGG
....HJIIHG.
....HHHHHG.
....e443r..
...e443r...
...e433r...
..e433r....
.e433r.....
.e433r.....
.e332r.....
..rrr......
@W BLACK arm 23 38
..IIHG.
.HJIIHG
.HJIIHG
.HJIIHG
.HJIIHG
.HJIIHG
.HJIIHG
.HJIHG.
.HJIHG.
.HJIHG.
.HJIHG.
.e433r.
.e332r.
..rrr..
@N head 10 17
.........BBBBBBBBBB.........
.......BBEEFFEEDDDDBB.......
......BEEFFEEEDDDDDDCB......
.....BEFFEEEDDDDDDDDDCB.....
....uBEFFEEDDBBBBDDDDCBv....
....uuEEFEEDBuuuuBDDDCvv....
....BuEEEEDDBEFEDBDDDCvA....
....BDEEEDDBEFFEDDBDDCCA....
....BDEEDDCBEFFEDDCBDCCA....
....BDDDDDCBEFEEDDCBDCCA....
....BCDDDCCBDEEEDDCBCCCA....
....e3CDDCCBDEEDDDCBCCAr....
....e32CDCCBDEEDDCCBCA2r....
.....ee2CCCBDEEDDCCBCArr....
.......BBCCBDDEDDCCBBA......
..........eBDDDDDCCA........
..........eBCDDDDCCAr.......
...........BCDDDCCA.........
...........BCDDDCCA.........
...........BCDDCCA..........
............BCDDCA..........
............BCDCA...........
............BCDCA...........
.............BCA............
@N body 10 35
..........e222222r..........
.........GHHHHHHHHG.........
.......GHJJJIIIIIIHHG.......
......HJJIHIIIIIHIIIHG......
......HJIIHIIIIIHIIIHG......
......HHHIGHHIHHGHHIHG......
......HJIIHIIIIIHIIIHG......
......HJIIHIIIIIHIIIHG......
.......HIIHIIIIIHIIHG.......
.......HHHGHIIHHGHIHG.......
.......HJIHIIIIIHIIHG.......
.......HJIHIIIIIHIIHG.......
......MQPPPPPPPPPPPPNM......
......MNNNNNNNNNNNNNNM......
@N low 17 49
cfdddddaddddca
cfddddaacfddca
@N bag 27 47
.MMMMM.
MQQPNNM
MNNNNNM
MQPPPNM
MQPPPNM
MQPPPNM
MPPPNNM
.MMMMM.
@N armr 30 38
..IIHG....
..HIIHG...
..HHIIHG..
...HHHGG..
...HIIIHG.
...HHHHHG.
....e332r.
...e3322r.
..e3322r..
.e3322r...
.e332r....
..rrr.....
@N WALK armr 30 38
.IIHG..
.IIIHG.
.HIIHG.
.HHHGG.
.HIIIHG
.HHHHHG
..e432r
..e332r
..e332r
..e32r.
..e32r.
..e332r
..e322r
...rrr.
@N BLACK armr 30 38
IIHG..
IIIHG.
HIIHG.
HIIIHG
HIIIHG
.HIIHG
.HIIHG
..HIHG
..HIHG
..HIHG
..HIHG
.e332r
.e322r
..rrr.
@N arml 11 38
...HJJ.
..HJJI.
..HJII.
.HHHGG.
.HJIIG.
.HHHHG.
.e443r.
.e433r.
.e433r.
.e43r..
.e43r..
e433r..
e332r..
.rrr...
@N BLACK arml 12 38
..HJJ.
.HJJI.
.HJII.
HJJIG.
HJIIG.
HJIIG.
HJIIG.
HJIG..
HJIG..
HJIG..
HJHG..
e433r.
e332r.
.rrr..
@S BLACK body 10 35
...........e1221r...........
.........HJJe33rIIG.........
.......GHJJIHeeHIIIHG.......
......HJJIIHIHHIIHIIHG......
......HJIIIIIHIIIIIIHG......
......HJIIIIIHJIIIIIHG......
......HJIIIIIHIIIIIIHG......
......HHIIIIIHIIIIIHHG......
.......HHIIIIHJIIIHHG.......
........HIIIIHIIIIHG........
........HJIIIHIIIIHG........
.......HJIIIIHJIIIIHG.......
......MQPPPPPssPPPPPNM......
......MNNNNNNNNNNNNNNM......
@S WALK low 17 49
cfdddddaddddca
cfddddaacfddca
@S WALK legl 15 50
..cfddca.
..cfddca.
..cfddca.
.cfdddca.
.cfddca..
.cfddca..
.cffdca..
.cfffca..
.XZYYX...
XZYYYRX..
XZYYRRX..
ooooooo..
@S WALK legr 24 50
.cfddca..
.cfddca..
.cfddca..
.cfdddca.
..cfddca.
..cfddca.
..cffdca.
..cfffca.
..XZYYRX.
..XZYYYRX
..XZYYRRX
..ooooooo
@N legl 15 50
..cfddca.
..cfddca.
..cfddca.
.cfdddca.
.cfddca..
.cfddca..
.cffdca..
.cfffca..
.XZYYX...
.XZYYRX..
.XYYYRX..
.oooooo..
@N legr 24 50
.cfddca..
.cfddca..
.cfddca..
.cfdddca.
..cfddca.
..cfddca.
..cffdca.
..cfffca.
...XZYYX.
..XZYYRX.
..XYYYRX.
..oooooo.
@E BLACK body 14 35
........e322r.......
......HJJe33rG......
.....HJJIIeerHG.....
....HJJIIIIIIHHG....
...HJJIIIIIIIHIHG...
...HJIIIIIIIIIHIHG..
...HJIIIIIIIIIHIHG..
...HHIIIIIIIIIHIHG..
...HHIIIIIIIIIHHG...
....HHIIIIIIIIHG....
.....HJIIIIIIIHG....
....HJIIIIIIIIHG....
....MQPPPPPPPPNM....
....MNNNNNNNNNNM....
....cffddddddcca....
....cffddddddcca....
@N BLACK body 10 35
..........e222222r..........
.........GHHHHHHHHG.........
.......GHJJJIIIIIIHHG.......
......HJJIIIIIIIIIIIHG......
......HJIIIIIIHIIIIIHG......
......HJIIIIIIHIIIIIHG......
......HJIIIIIIHIIIIIHG......
......HJIIHIIIHIIHIIHG......
.......HJIHIIIHIIHIHG.......
.......HJIIIIIHIIIIHG.......
.......HJIIIIIHIIIIHG.......
.......HJIIIIIHIIIIHG.......
......MQPPPPPPPPPPPPNM......
......MNNNNNNNNNNNNNNM......
@S held 31 47
.MMMMM.
MQPPPPM
MQ...PM
MQ...PM
MNPPPNM
TWVVVUT
.TWVVT.
.TWVVUT
.TWVVT.
.TWVUT.
.TWVT..
.TTTT..
@N held 10 47
.MMMMM.
MQPPPPM
MQ...PM
MQ...PM
MNPPPNM
TWVVVUT
.TWVVT.
TWVVVT.
.TWVVT.
.TWVVT.
..TWVT.
..TTTT.
@E armb 27 43
.HIHG..
.HHHG..
..e32r.
..e32r.
..e332r
..e322r
...e32r
...e22r
....rr.
@E held 28 46
..MMMM...........
.MQQPPMT.........
MQQ..PMWTT.......
MQ...PMWWWTT.....
MQ...PMVVWWWTT...
MQQ.PPMVVVVWWWTT.
.MPPPMTUVVVVVVWWT
..MMM.T.TUUVVVVVT
........T.T.TUUVT
............T.TTT
@W held 9 46
...........MMMM..
.........TMQQPPM.
.......TTWMQ..PPM
.....TTWWWMQ...PM
...TTWWWVVMQ...PM
.TTWWWVVVVMQQ.PPM
TWWVVVVVVUTMPPPM.
TVVVVVUUT.T.MMM..
TVUUT.T.T........
TTT.T............
"""

# ======================================================================================================================
# ORLA QUILL (id orla), 58, keeps the orchard, a widow who jokes about dying. Who she is at 1x: a white bun on top of a square, tanned
# head, a coral scarf tied at the nape, a terracotta dress under a cream apron, and a basket of red apples in both hands. In mourning
# the basket stays in the orchard.
# ======================================================================================================================
COLOURS['orla'] = {'r': '#4a2018', 'e': '#74382a', '1': '#a35e44', '2': '#c98762',
    '3': '#e4ab82', '4': '#f5cda4', 'p': '#d98f6c', 'L': '#a04434',
    'A': '#4d4a52', 'B': '#75717a', 'C': '#a29fa6', 'D': '#c8c6ca', 'E': '#e2e1e2', 'F': '#f9f8f5',
    'G': '#3f1a10', 'H': '#6e3019', 'I': '#a24e28', 'J': '#cf7d48',
    'M': '#3f2814', 'N': '#74491f', 'P': '#a9763a', 'Q': '#d9ab66',
    'T': '#8a7a5e', 'U': '#c3b492', 'V': '#e6dabb', 'W': '#faf3dd',
    'a': '#2e2620', 'c': '#564a40', 'd': '#7d6d5e', 'f': '#a3917e',
    'X': '#1f140e', 'R': '#3a2618', 'Y': '#64432a', 'Z': '#936842',
    'k': '#3a2a20', 'w': '#f0efe8', 'i': '#2f5c34', 'j': '#6fa35a', 'b': '#8f8a8c',
    'v': '#a8402c', 'u': '#e87a54', 'h': '#7a1420', 't': '#c42c34', 's': '#f0806a'}
BLACK['orla'] = dict({k: COAL[k] for k in 'GHIJ'}, **BOOT, **ASH, **{'T': '#1f1d26', 'U': '#3a3743', 'V': '#4a4654', 'W': '#64606f', 'v': '#26232d', 'u': '#5d596a'})
BLACK_SKIP['orla'] = ('bag',)
GAIT['orla'] = {'fps': 10, 'sway': (0, 0, -1, -1, 0, 0, 1, 1), 'reach': 3, 'hip': 51, 'small': 1, 'swing': 1, 'pass': 1, 'drop': (5, 8), 'still': ('arm', 'armf', 'arml', 'armr'), 'low': 59}
GRIDS['orla'] = """
@S head 10 14
...........BBBBBB...........
.........BBEFFEDCBB.........
.........BEFFEDDDCB.........
.........BEDDDDDCCB.........
.........BBDDDCCCBB.........
.......BBEFFEDDEEDDBB.......
......BuuuuuuuuuuuuvvB......
.....BuuuuEEFFEEDDuuvvB.....
.....BuuEFC333333CDEvvB.....
.....uuEDC33444333CDEvv.....
.....BEDC3344444333CDCB.....
.....BDC333444433332CCB.....
.....BC3bbb334433bbb2CB.....
.....Be3kkk333333kkk2rB.....
....e3e3wij333333jiw2r2r....
....e2e32ij332233ji22r2r....
.....ee3ppp332233ppp2rr.....
......e3333L3333L3322r......
......e33333LLLL33322r......
.......e333332233222r.......
........e3333322222r........
..........ee2222rr..........
@S blink 18 27
333333333333
333333333333
kkk332233kkk
@S body 10 36
...........e1221r...........
........GHJe1221rIHG........
......HJJIIWe21rVIIIHG......
.....HJJIIIWWeeVVIIIIHG.....
.....HJIIIIWWWWVVIIIIHG.....
.....HJIIIWWWWWVVVIIIHG.....
......HIIIWWWWWVVVIIHG......
......HIIIWWWWWVVVIIHG......
......HJIIWWWWWVVVIIHG......
......TTTTTTTTTTTTTTTT......
......HJIWWWWWWVVVVIHG......
.....HJJIWWWWWWVVVVIIHG.....
.....HJIWWWWWVWVVVVUIHG.....
.....HJIWWWVWWVVVVVUIHG.....
...HJJIWWWVWWVVUVVUIIHG.....
...HJIIWWVWWWVVUVVUIIHG.....
...HJIIWWVWWVVVUVVUIIHG.....
...HJIIUUUUUUUUUUUUIIHG.....
...HJIIHIIIIHIIIIHIIIHG.....
...GHHHGHHHHGHHHHGHHHGG.....
@S legl 17 56
..cfda.
..cfda.
.XZYRX.
.XZYYX.
XZYYYRX
ooooooo
@S legr 25 56
.cfda..
.cfda..
.XZYRX.
.XZYYX.
.XZYYRX
.oooooo
@S WALK legr 24 56
.cfda..
.cfda..
.XZYRX.
.XZYYX.
.XZYYRX
.oooooo
@S bag 14 43
.....hhhh..hhhh.....
..hhhstththstthhhh..
.hsttthtthstththstth
MQQQPPQQPPQPPPPPPPNM
MNNNNNNNNNNNNNNNNNNM
.MQPNQPNQPNQPNQPNNM.
.MPNQPNQPNQPNQPNNNM.
..MQPNQPNQPNQPNNNM..
..MPNQPNQPNQPNNNNM..
...MMMMMMMMMMMMMM...
@S armr 10 39
....HJJ..
...HJJI..
..HJJII..
..HJIIG..
..HJIIG..
..HHHHG..
..e443r..
..e4433r.
...e4433r
...e3333r
....rrrr.
@S arml 31 39
JIHG...
IIIHG..
IIIIHG.
HIIIHG.
HIIIHG.
HHHHGG.
.e433r.
e4433r.
4433r..
3332r..
rrrr...
@S BLACK armr 11 39
...HJJ
..HJJI
..HJII
.HJJIG
.HJIIG
.HJIIG
.HJIIG
.HJIG.
.HJIG.
.HJIG.
.HJHG.
.HJHG.
.e43r.
.e33r.
..rr..
@S BLACK arml 31 39
JIHG..
IIIHG.
HIIHG.
HIIIHG
.HIIHG
.HIIHG
.HIIHG
..HIHG
..HIHG
..HIHG
..HIHG
..HIHG
..e43r
..e32r
...rr.
@E head 10 14
........BBBBB...............
.......BEFFEDB..............
......BEFFEDDCB.............
......BEFEDDDCB.............
......BDEDDDCCBBBBBB........
.......BDDCCBEuuvEFEDBB.....
.....BBEDCCDEEuuvDEEFEDB....
....BEEEDDDDEuuvDDDEEFEDB...
....BEFEDDDEEuuvCDDDDEEDB...
....BEEDDDDEDuuvCC3333CCr...
....BDEDDDDDuuvCC3334443r...
....BDDDDDDDuuvC333344443r..
....BCDDDDDCuuvC3333bbb34r..
....BCCDDDDCuvCe4433kkkk3r..
.....BCCDDDCCCe43233kwij34r.
......BCCDDCCBe432333wij32r.
.......BBCCCBBe233ppp3333r..
.........BBBB.e2333pp333Lr..
..........BCe3e2333333333r..
...........e3321233333333r..
...........e332211333333r...
...........e33221.rrrrrr....
@E blink 30 27
3333
3333
3kkk
@E body 14 36
......HJe332rG......
.....HJJIe33rVG.....
....HJJIIIeeWVIG....
...HJJIIIIIWWVVT....
...HJIIIIIIWWVVVT...
...HJIIIIIIWWVVVT...
...HJIIIIIIWWVVVT...
...HJIIIIIIWWVVVT...
....HJIIIIIWWVVT....
...TTTTTTTTTTTTT....
..UWHJIIIIIWWVVVT...
..TUHJIIIIIWWVVVT...
...TJIIIIIWWWVVVVT..
...HJIIIIIWWVVVUVT..
...HJIIHIIWWVVVUVT..
..HJJIIHIIWWVVVUVT..
..HJIIHIIIWWVVVUVT..
..HJIIHIIIUUUUUUUT..
..HJIIHIIIIHIIIHIHG.
..GHHHGHHHHGHHHGHGG.
@E bag 28 42
...hhh....
..hstthhh.
.hstthstth
.httthttth
MQQPPPPPNM
MNNNNNNNNM
.MQPNQPNM.
.MPNQPNNM.
.MQPNQPNM.
..MMMMMM..
@E arm 18 39
.HJII.......
HJJIIG......
HJJIIG......
HJIIHG......
HJIIHG......
HHHHHG......
.e4433r.....
..e444433r..
...e3344433r
....rre3332r
.......rrrr.
@E BLACK arm 18 39
.HJII.
HJJIIG
HJJIIG
HJJIIG
HJIIHG
HJIIHG
HJIIHG
.HJIHG
.HJIHG
.HJIHG
.HJIHG
.HJIHG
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
..XZYX..
.XZYYX..
.XYYYYYX
.ooooooo
@E heel 19 57
..cfda..
..XZYX.X
.XZYYYYX
.XYYYXo.
.oooo...
@E toe 19 56
.cfda...
.XZYX...
.XZYYX..
..XYYYYX
....ooo.
@E hang 19 56
.cfda...
.XZYX...
.XZYYYX.
..XRYYRX
....ooo.
@N head 10 14
...........BBBBBB...........
.........BBEFFEDCBB.........
.........BEFFEDDDCB.........
.........BEDDDDDCCB.........
.........BBDDDCCCBB.........
.......BBEDBBCCBBEDBB.......
......BEEFEDBCCBDEEDCB......
.....BEFEEDDCBBCDDEEDCB.....
.....uuFEDDCEDDECDDEDvv.....
.....uuEDDCEEDDECCDDDvv.....
.....uuDDDCEDDDDECDDDvv.....
.....BuDDCDEDDDDECDDDvB.....
.....BDDDCDEDDDDDDCDDCB.....
.....BDDCDDEDDDDDDCDCCB.....
....e3BDCDDEDDDDDDCDCB2r....
....e2BCCDDDDDDDDDDCCB2r....
.....eBCCCDDDDDDDDCCCBr.....
.......BBCCCDDDDCCCBB.......
.........BBCCCCCCBB.........
..........e222222r..........
..........e332222r..........
..........e333322r..........
@N body 10 36
...........e3322r...........
........GHJWe22rVIHG........
......HJJIIWIIIIVIIIHG......
.....HJJIIIWIIIIVIIIIHG.....
.....HJIIIIIWIIVIIIIIHG.....
.....HJIIIIIWIIVIIIIIHG.....
......HIIIIIIWVIIIIIHG......
......HIIIIIIWVIIIIIHG......
......HJIIIIIWVIIIIIHG......
......TUUUUTWWWUTUUUUT......
......HJIIIWVTTWVIIIHG......
.....HJJIIIWVIIWVIIIIHG.....
.....HJIIIIWVIIIWVIIIHG.....
.....HJIIIWVIIIIWVIIIHG.....
....HJJIIIWVIIIIWVIIIIHG....
....HJIIHIITIIIIITIIHIHG....
....HJIIHIIIIHIIIIIIHIHG....
....HJIIHIIIIHIIIIIIHIHG....
....HJIIHIIIIHIIIIIIHIHG....
....GHHHGHHHHGHHHHHHGHGG....
@N legl 17 56
..cfda.
..cfda.
..XZYX.
..XZYX.
.XZYYRX
.oooooo
@N legr 24 56
.cfda..
.cfda..
.XZYX..
.XZYX..
XZYYRX.
oooooo.
@N arml 10 39
....HJJ
...HJJI
..HJJII
..HJIIG
..HJIIG
..HHHHG
...e32r
....err
@N armr 31 39
JIHG..
IIIHG.
IIIIHG
HIIIHG
HIIIHG
HHHHGG
e32r..
rrr...
@N BLACK arml 11 39
...HJJ
..HJJI
..HJII
.HJJIG
.HJIIG
.HJIIG
.HJIIG
.HJIG.
.HJIG.
.HJIG.
.HJHG.
.HJHG.
.e32r.
.e32r.
..rr..
@N BLACK armr 31 39
JIHG..
IIIHG.
HIIHG.
HIIIHG
.HIIHG
.HIIHG
.HIIHG
..HIHG
..HIHG
..HIHG
..HIHG
..HIHG
..e32r
..e32r
...rr.
"""

# ======================================================================================================================
# DELLA FENN (id della), 62, the midwife, Abel's wife: gentle and certain. Who she is at 1x: two long dark plaits down the front, going
# grey, thin gold glasses, a long lilac coat over an ochre top, and a dark doctor's bag. In mourning the bag stays at home.
# ======================================================================================================================
COLOURS['della'] = {'r': '#2c1510', 'e': '#54301f', '1': '#74452e', '2': '#93603f',
    '3': '#b57d57', '4': '#d4a27a', 'p': '#bd7558', 'L': '#7f302e',
    'A': '#17131c', 'B': '#29232f', 'C': '#423a49', 'D': '#645b69', 'E': '#9d95a1', 'F': '#dbd5dc',
    'G': '#352a50', 'H': '#554678', 'I': '#8470ae', 'J': '#b3a1d6',
    'M': '#5a3410', 'N': '#98621c', 'P': '#cf9430', 'Q': '#eec468',
    'a': '#23242c', 'c': '#3e414d', 'd': '#5f6472', 'f': '#8b909c',
    'X': '#120e10', 'R': '#262026', 'Y': '#43393f', 'Z': '#766a70',
    'k': '#1a1014', 'w': '#efece6', 'i': '#2e1c14', 'j': '#6a4428', 'b': '#33282e', 'q': '#d6a23c',
    'v': '#9a6a18', 'u': '#f4d060', 'h': '#1c1418', 't': '#463039', 's': '#80626c'}
BLACK['della'] = dict({k: COAL[k] for k in 'GHIJ'}, **SLATE, **ASH, **BOOT, **{'v': '#5d596a', 'u': '#b9b4c4'})
BLACK_SKIP['della'] = ('held', 'armb')
GAIT['della'] = {'fps': 10, 'bob': (0, 0, -1, 0), 'reach': 2, 'drop': (5, 8), 'hip': 51, 'small': 1, 'swing': 1, 'pass': 1,
                 'held': {'S': 'arml', 'N': 'arml', 'E': 'armb', 'W': 'arm'}}
ORDER['della'] = {'S': 'legl legr low body held arml armr braid head', 'N': 'held arml armr legl legr low body head',
                  'E': 'held armb armf legf leg low body arm braid head', 'W': 'armf legf leg low body held arm braid head'}
GRIDS['della'] = """
@S head 10 16
..........BBBBBBBB..........
.......BBBEFDCCDEFBBB.......
......BDEFFEDCBCDEFEDB......
.....BDEFFEDDCBCDDEFEDB.....
.....BEFFEDDCCBCCDDEFDB.....
....BDEFEDDC3443CDDEFEDB....
....BEFEDEC334433CEDEFDB....
....BEFEDC33444433CDEFDB....
....BDFEC3334444333CEFDB....
....BDEDCbbb3443bbbCDEDB....
....BDDC333334433333CDDB....
....BDCeqwi3qqqq3iwqrCDB....
....BCCeqwj3q22q3jwqrCCB....
....BCCe3q33q33q33q3rCCB....
....BDCue3qq3333qq2ruCDB....
....BEDCe332L33L223rCDDB....
....BDEDCe32LLLL321rCDEB....
.....BDCBAe333322rABCDB.....
.....BCDB..ee22rr..BDCB.....
@S blink 18 27
q333qqqq333q
qkk3q22q3kkq
@S braid 16 35
BDCB........BDCB
BEDA........BEDA
.BDCB......BDCB.
.BEDA......BEDA.
.BDCB......BDCB.
.BEDA......BEDA.
.BDCB......BDCB.
.BEDA......BEDA.
.BDCB......BDCB.
.vuuv......vuuv.
.BDCB......BDCB.
..BB........BB..
@S body 10 35
...........e1221r...........
........GHJQe21rNIHG........
......GHJJIQQe1PNIIIHG......
......HJJIIQQPPPNIIIHG......
......HJIIIQPPPPNIIIHG......
......HJIIIQPPPPNIIIHG......
.......HJIIQPPPPNIIHG.......
........HJIQPPPPNIHG........
........HJIQPPPPNIHG........
........HJIMMMMMMIHG........
.......HJIIHcddaGIIHG.......
.......HJIIHcddaGIIHG.......
.......HJIIHcddaGIIHG.......
......HJIIIHcddaGIIIHG......
......HJIIHccddaaGIIHG......
......HJIIHccddaaGIIHG......
......HJIIHccddaaGIIHG......
......GHHHGccddaaGHHGG......
@S legl 15 50
..cfddca.
..cfddca.
..cfddca.
..cfddca.
..cfddca.
..cfddca.
..cfddca.
..cfddca.
..cffdca.
..XZYYX..
.XZYYYRX.
.ooooooo.
@S legr 25 50
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cffdca..
..XZYYX..
.XZYYYRX.
.ooooooo.
@S WALK legr 24 50
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cffdca..
..XZYYX..
.XZYYYRX.
.ooooooo.
@S held 28 51
....hhhhh...
...h.....h..
..hhhuvhhhh.
.hssstttttth
hsstttttttth
hsttttttttth
hsttttttttth
hhhhhhhhhhhh
@S armr 11 37
..HJJ.
.HJJI.
.HJII.
HJJIG.
HJIIG.
HJIIG.
HJIIG.
HJIG..
HJIG..
HJIG..
HJHG..
GHHG..
e43r..
e332r.
.rrr..
@S arml 31 38
.IHG..
.IIHG.
.IIHG.
.HIIHG
.HIIHG
.HIIHG
.HIIHG
..HIHG
..HIHG
..HIHG
..HHHG
..GHHG
..e43r
.e433r
..rrr.
@E head 10 16
.........BBBBBBBB...........
.......BBDEECDECDBB.........
......BDDEEECDEECDDB........
.....BDDEFECDEFECDDDB.......
.....BDEEFDCDEFDCEEDCB......
.....BDEFEDCEEDCEFECC4r.....
.....BDEEDCDEDCEFEDC344r....
.....BDDDDCDDDCEFC334444r...
.....BDDDCDDDCDECC33bbb4r...
.....BCDDCDDCDDCDC3333334r..
.....BCCDCDDCDCAee3333334r..
......BCDCDDCCAe43eq3wi3qr..
.......BCCDDCCAe32eq3wj3q4r.
........BBCDCCAe3e3q3333q2r.
..........BBCCBBu333qqqq3r..
............BEDBv3333pp23r..
............BDEBe3333323Lr..
............BEDBe3221333r...
............BDEB3221rrrr....
@E blink 29 27
q333q
q3kkq
@E braid 20 35
..BDCB..
..BEDA..
..BDCB..
...BEDA.
...BDCB.
...BEDA.
...BDCB.
...BEDA.
...BDCB.
...vuuv.
...BDCB.
....BB..
@E body 14 35
..........Je32r.....
......GHJJIe32rQG...
.....HJJIIIIeQPNG...
....HJJIIIIIHQPPN...
....HJIIIIIIHQPPN...
....HJIIIIIIHQPPN...
....HJIIIIIIHQPPN...
.....HJIIIIIHQPN....
.....HJIIIIIHQPN....
.....HJIIIIIHMMM....
.....HJIIIIIHcda....
....HJJIIIIIHcda....
....HJIIIIIIHcda....
....HJIIIIIIHcdda...
....HJIIHIIIHcdda...
....HJIIHIIIHcdda...
...HJJIIHIIIHcdda...
...GHHHHGHHHGcdda...
@E arm 18 38
.HJII..
HJJIIG.
HJJIIG.
HJJIIG.
HJIIHG.
HJIIHG.
.HJIHG.
.HJIHG.
.HJIHG.
.HJIHG.
.GHHHG.
..e433r
..e332r
...rrr.
@E leg 20 51
cffddca
cffddca
cffddca
cffddca
cffddca
cffddca
cfffdca
.XZYYX.
@E flat 20 59
.XZYYYYX.
.XYYYYYYX
.oooooooo
@E heel 20 58
........X.
.XZYYYYYYX
.XYYYYRXo.
.oooo.....
@E toe 20 57
.XYYX....
.XZYYYX..
..XYYYYX.
....oooo.
@E hang 20 57
.XZYYX...
.XYYYYYX.
..XRYYYRX
....oooo.
@W head 11 16
...........BBBBBBBB.........
.........BBDCEDCEEDBB.......
........BDDCEEDCEEEDDB......
.......BDDDCEFEDCEFEDDB.....
......BCDEECDFEDCDFEEDB.....
.....e4CCEFECDEECDEFEDB.....
....e443CDEFECDEDCDEEDB.....
...e444433CFECDDDCDDDDB.....
...e4bbb33CCEDCDDDCDDDB.....
..e4333333CDCDDCDDCDDCB.....
..e4333333rrACDCDDCDCCB.....
..eq3iw3qr34rACCDDCDCB......
.e4q3jw3qr23rACCDDCCB.......
.e2q3333q3r3rACCDCBB........
..e3qqqq333uBBCCBB..........
..e32pp3333vBDEB............
..eL3233333rBEDB............
...e3331223rBDEB............
....eeee1223BEDB............
@W held 20 51
....hhhhh...
...h.....h..
..hhhuvhhhh.
.hssstttttth
hsstttttttth
hsttttttttth
hsttttttttth
hhhhhhhhhhhh
@W arm 23 38
..IIHG.
.HJIIHG
.HJIIHG
.HJIIHG
.HJIIHG
.HJIIHG
.HJIIHG
.HJIHG.
.HJIHG.
.HJIHG.
.GHHHG.
.e433r.
.e332r.
..rrr..
@N head 10 16
..........BBBBBBBB..........
.......BBBEEDCCDEEBBB.......
......BDEFFEDCBCDEEDDB......
.....BDEFFEDDCBCDDEEDDB.....
.....BEFFEDDCCBCCDDEEDB.....
....BDEFEDDDCCBCCDDDEEDB....
....BDEEDDDDCCBCCDDDDEDB....
....BDEDDDDCCCBCCCDDDDDB....
....BDEDDDCDCCBCCDCDDDDB....
....BDDDDCDDCCBCCDDCDDDB....
....BDDDCDDCCBBBCCDDCDDB....
....BDDCDDCCBBBBBCCDDCDB....
....BDCDDCCBBBBBBCCCDDCB....
....BBCDCCBBe22rBBCCDCBB....
.....BDCCBBe2222rBBCCDB.....
.....BCCBAe333322rABCCB.....
......BCBAe333322rABCB......
......BDCBe333322rBDCB......
......BEDA.e3322r.BEDA......
......BDCB........BDCB......
.......BA..........BA.......
@N body 10 35
...........e3322r...........
........GHJJIIIIIIHG........
......GHJJIIIIIIIIIIHG......
......HJJIIIIIIIIIIIHG......
......HJIIIIIIHIIIIIHG......
......HJIIIIIIHIIIIIHG......
.......HJIIIIIHIIIIHG.......
........HJIIIIHIIIHG........
........HGGGGGGGGGHG........
........HJIIIIHIIIHG........
.......HJIIIIIHIIIIHG.......
.......HJIIIIIHIIIIHG.......
.......HJIIIIIHIIIIHG.......
......HJIIIIIIHIIIIIHG......
......HJIIHIIIHIIIHIHG......
......HJIIHIIIHIIIHIHG......
......HJIIHIIIHIIIHIHG......
......GHHHGHHHGHHHGHGG......
@N legl 15 50
..cfddca.
..cfddca.
..cfddca.
..cfddca.
..cfddca.
..cfddca.
..cfddca.
..cfddca.
..cffdca.
..XZYYX..
..XYYYRX.
..oooooo.
@N legr 24 50
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cffdca..
..XZYYX..
.XZYYRX..
.oooooo..
@N held 8 51
....hhhhh...
...h.....h..
..hhhuvhhhh.
.hssstttttth
hsstttttttth
hsttttttttth
hsttttttttth
hhhhhhhhhhhh
@N arml 11 38
..HJJ.
.HJJI.
.HJII.
HJJIG.
HJIIG.
HJIIG.
HJIIG.
HJIG..
HJIG..
HJIG..
HJHG..
GHHG..
e32r..
e332r.
.rrr..
@N armr 31 37
.IHG..
.IIHG.
.IIHG.
.HIIHG
.HIIHG
.HIIHG
.HIIHG
..HIHG
..HIHG
..HIHG
..HHHG
..GHHG
..e32r
.e332r
..rrr.
@E armb 27 38
...HG...
...HIG..
...HIHG.
...HIHG.
..HIIHG.
..HIIHG.
..HHIIHG
...HIIHG
...HIIHG
...HHIHG
....GHHG
....e32r
....e322r
.....rrr.
@E held 27 51
....hhhhh...
...h.....h..
..hhhuvhhhh.
.hssstttttth
hsstttttttth
hsttttttttth
hsttttttttth
hhhhhhhhhhhh
@W FIX body 18 38
NQPN
NQPN
NQPN
NQPN
.NQP
.NQP
"""

# ======================================================================================================================
# MAUD THORNE (id maud), 45, the quarry's foreman: blunt, strong, fair. Who she is at 1x: a high red-brown ponytail over a red band,
# gold hoops, a square jaw, a canvas jacket over a brick red top, heavy boots and both fists on her hips.
# ======================================================================================================================
COLOURS['maud'] = {'r': '#3a1a12', 'e': '#6a3524', '1': '#8f5238', '2': '#b06c4a',
    '3': '#cf9166', '4': '#ebbb90', 'p': '#cf7e5e', 'L': '#943a30',
    'A': '#2c0f0c', 'B': '#4c1c14', 'C': '#74301e', 'D': '#9c4a2a', 'E': '#c46e3c', 'F': '#eaa264',
    'G': '#46351a', 'H': '#83683a', 'I': '#bd9c5e', 'J': '#e6cd96',
    'M': '#33090c', 'N': '#5c1418', 'P': '#86221f', 'Q': '#b4402f',
    'a': '#1b2230', 'c': '#36435a', 'd': '#54678a', 'f': '#8198ba',
    'X': '#17110c', 'R': '#33261a', 'Y': '#5a4228', 'Z': '#8c6a40',
    'k': '#2a120e', 'w': '#f0ebe2', 'i': '#4a2e18', 'j': '#8a5c2c', 'b': '#7e3d24',
    'v': '#a06a18', 'u': '#f0c048', 'h': '#7c1418', 't': '#cc3a30', 's': '#f07a5c'}
BLACK['maud'] = dict({k: COAL[k] for k in 'GHIJ'}, **SLATE, **ASH, **BOOT, **{'h': '#17151b', 't': '#3a3743', 's': '#6b6778', 'v': '#5d596a', 'u': '#b9b4c4'})
ORDER['maud'] = {'S': 'tail legl legr low body bag arml armr head hat', 'N': 'legl legr low body arml armr head hat'}
GAIT['maud'] = {'fps': 10, 'sway': (0, -1, -1, 0, 0, 1, 1, 0), 'reach': 3, 'drop': (5, 8), 'hip': 51, 'swing': 1, 'pass': 1, 'far': 1}      # her weight goes over each foot
GRIDS['maud'] = """
@S tail 7 12
.........BBBBBB.......
......BBBEEFFEDBB.....
....BBEEFFFEEDDDDB....
...BEEFFFEEDDDDDCB....
..BEEFFEEDDCCCDDCB....
.BEEFEEDDCBBBBDCCB....
.BEFFEDDCB....BCCB....
.BEFEDDDCB............
.BEFEDDCCB............
.BEEDDDCB.............
.BDEEDDCB.............
.BDEEDDCB.............
.BDDEDCCB.............
..BDEDDCB.............
..BDDDDCB.............
..BDDDCB..............
...BDDCB..............
...BDDCB..............
....BDCB..............
.....BB...............
@S head 10 18
.........BBBBthhhBBB........
.......BBEFFEtshDDCBB.......
......BEEFFEDDDDEEDDCB......
.....BEFFEEDCDDCDEEDDCB.....
.....tttssttttttttthhhh.....
.....htttttttttttthhhhh.....
.....BEDC3344444333CDCB.....
.....BDC333444433332CCB.....
.....BC3bb33344333bb2CB.....
.....Bekkkk333333kkkkrB.....
....e3e3wij333333jiw2r2r....
....e2e33ij332233ji32r2r....
....uee3ppp332233ppp2rru....
....u.e333L333333L322r.v....
....uv.e333LLLLLL322r.vv....
.......e333332233322r.......
........e3333322222r........
..........ee2222rr..........
@S blink 18 27
333333333333
333333333333
kkk332233kkk
@S body 10 36
..........e122221r..........
.......GHJQe1221rNIHG.......
.....GHJJIQQPeePPNNIIHG.....
.....HJJIIQQPPPPPNIIIHG.....
.....HJIIIQPPPPPPNIIIHG.....
.....HJIIIQPPPPPPNIIIHG.....
......HJIIQPPPPPPNIIHG......
......HJIIQPPPPPPNIIHG......
......HJIIQPPPPPPNIIHG......
.......HJIQPPPPPPNIHG.......
.......GHHMNNNNNNMHHG.......
......XZYYYYYssYYYYYRX......
@S low 16 48
cfdddddaadddddca
cfddddaaaaddddca
@S legl 14 50
..cfdddca
..cfdddca
.cfdddca.
.cfdddca.
.cfdddca.
.XZZYYRX.
.XZYYYRX.
.XZYYYRX.
.XZYYYRX.
XZYYYYRX.
XZYYYYYRX
ooooooooo
@S legr 25 50
cfdddca...
cfdddca...
.cfdddca..
..cfdddca.
..cfdddca.
..XZZYYRX.
..XZYYYRX.
..XZYYYRX.
..XZYYYRX.
..XZYYYYRX
.XZYYYYYRX
.ooooooooo
@S WALK legr 25 50
cfdddca..
cfdddca..
.cfdddca.
.cfdddca.
.cfdddca.
.XZZYYRX.
.XZYYYRX.
.XZYYYRX.
.XZYYYRX.
.XZYYYYRX
XZYYYYYRX
ooooooooo
@S armr 6 38
.......HJJ..
......HJJI..
.....HJJII..
....HJJIIG..
...HJJIIG...
..HJJIIG....
..HJIIIG....
...HJIIIG...
....HHIIHG..
......GHe43r
.......e433r
.......e332r
........rrr.
@S arml 30 38
..IHG.......
..IIHG......
..IIIHG.....
..HIIIHG....
...HIIIHG...
....HIIIHG..
....HIIIHG..
...HIIIHG...
..HIIHHG....
e43rHG......
e433r.......
e332r.......
.rrr........
@S WALK armr 9 38
...HJJ.
..HJJI.
..HJII.
.HJJIIG
.HJIIHG
.HJIIHG
HJJIIG.
HJIIHG.
HJIIHG.
HJIHG..
GHHHG..
e443r..
e433r..
e332r..
.rrr...
@S WALK arml 32 38
.IIHG..
.IIIHG.
.HIIHG.
HIIIHG.
HIIIHG.
HIIIHG.
.HIIIHG
.HIIIHG
.HIIIHG
..HIIHG
..GHHHG
..e443r
..e433r
..e332r
...rrr.
@S BLACK armr 9 38
...HJJ.
..HJJI.
..HJII.
.HJJIIG
.HJIIHG
.HJIIHG
HJJIIG.
HJIIHG.
HJIIHG.
HJIHG..
GHHHG..
e443r..
e433r..
e332r..
.rrr...
@S BLACK arml 32 38
.IIHG..
.IIIHG.
.HIIHG.
HIIIHG.
HIIIHG.
HIIIHG.
.HIIIHG
.HIIIHG
.HIIIHG
..HIIHG
..GHHHG
..e443r
..e433r
..e332r
...rrr.
@E head 10 12
....BBBB....................
..BBEFEDBB..................
.BEFFEDDDDBB................
BEFFEDDCDDCDB...............
BEFEDDCBDDDCCB..............
BDEDCCBBBDDCthB.............
BDEDCB..BBCBtshBBBBB........
BDDCB....BBDhhEEEFEDBB......
BDDCB...BDEDDDDEEFEDDDB.....
BDCB...BDEEDDDEEFFEDDDCB....
BDCB...tttttttttsssttttr....
.BCB...httttttttttttthhhr...
..BB...BCDDDDDCCCCC33344r...
.......BCDDDDCCC33333444r...
.......BCCDDDCCC3333bbb3r...
.......BCCDDDCCe4433kkkk3r..
........BCCDDCCe43233wij34r.
........ABCCDCBe432333ij32r.
.........BBCCCBe233ppp333r..
..........BBBBue2333p3333r..
............eu3v33333LLLr...
............e3v233333333r...
............e33211333333r...
............e33221.rrrrr....
@E blink 30 27
3333
3333
3kkk
@E body 14 36
.....GHJe3322rNG....
....GHJJIIQeePPNG...
...HJJIIIIQQPPPNG...
...HJIIIIIQQPPPPN...
...HJIIIIIQQPPPPN...
...HJIIIIIQQPPPPN...
...HJIIIIIQPPPPN....
....HJIIIIQPPPPN....
....HJIIIIQPPPPN....
....HJIIIIQPPPPN....
....GHHHHHMNNNNM....
....XZYYYYYYYYRX....
....cffddddddcca....
....cffddddddcca....
....cffddddddcca....
@E arm 12 38
......HJII...
.....HJJIIG..
....HJJIIG...
...HJJIIG....
..HJJIIG.....
..HJIIG......
..HJIIIG.....
...HJIIIG....
....HHIIHG...
......GHe43r.
.......e4433r
........e332r
.........rrr.
@E WALK arm 17 38
.HJII..
HJJIIG.
HJJIIG.
HJJIIG.
HJIIHG.
HJIIHG.
HJIIHG.
HJIIHG.
.HJIHG.
.GHHHG.
.e443r.
.e4433r
.e3332r
..rrr..
@E BLACK arm 17 38
.HJII..
HJJIIG.
HJJIIG.
HJJIIG.
HJIIHG.
HJIIHG.
HJIIHG.
HJIIHG.
.HJIHG.
.GHHHG.
.e443r.
.e4433r
.e3332r
..rrr..
@E leg 20 51
cffddca
cffddca
cffddca
cffddca
XZZYYRX
XZYYYRX
XZYYYRX
.XZYYX.
@E flat 20 59
.XZYYYYX.
.XYYYYYYX
.oooooooo
@E heel 20 58
........X.
.XZYYYYYYX
.XYYYYRXo.
.oooo.....
@E toe 20 57
.XYYX....
.XZYYYX..
..XYYYYX.
....oooo.
@E hang 20 57
.XZYYX...
.XYYYYYX.
..XRYYYRX
....oooo.
@N head 10 18
........BBBthhhBBBB.........
.......BBDDEEtshDDCBB.......
......BDEEDCDDCDDDDCCB......
.....BDEEDDCDDDCDDDDCCB.....
.....ttsssttttttttthhhh.....
.....htttttttttttthhhhh.....
.....BDECDDEEDCDDCDDCCB.....
.....BDECDDEEDCDDCDDCCB.....
.....BDEDCDEEDCDDCDCDCB.....
.....BDDDCDEDDCDDCDCDCB.....
....e3BDDCDDEDCDDCDCCB2r....
....e2BDDCDDEDCDDCDCCB2r....
....ueBCDDCDEDCDCDDCCBrv....
....u..BCDCDDDCDCDCCB..v....
....uv...BBCDDCDCBB...vv....
..........e322222r..........
..........e322222r..........
..........e332222r..........
@N hat 19 12
.......BBBBBB.........
.....BBEFFEDDBBB......
....BEEFFFEEDDDDBB....
....BEFFEEDDDDDDCCB...
....BEFEDCCCDDDDDCCB..
....BEDCBBBBEEDDDDCCB.
....BCCB....BEFEDDDCB.
............BEFEDDDCB.
............BEFEDDCCB.
.............BEEDDDCB.
.............BEEDDDCB.
.............BDEDDCCB.
.............BDEDDCCB.
.............BDEDDCB..
.............BDEDDCB..
..............BDDDCB..
..............BDDCB...
..............BDDCB...
..............BDCB....
...............BB.....
@N body 10 36
..........e332222r..........
.......GHJJIIIIIIIIHG.......
.....GHJJJIIIIIIIIIIIHG.....
.....HJJIIIIIIHIIIIIIHG.....
.....HJIIIIIIIHIIIIIIHG.....
.....HJIIIIIIIHIIIIIIHG.....
......HJIIIIIIHIIIIIHG......
......HJIIIIIIHIIIIIHG......
......HJIIIIIIHIIIIIHG......
.......HJIIIIIHIIIIHG.......
.......GHHHHHHGHHHHGG.......
......XZYYYYYYYYYYYYRX......
@N low 16 48
cfdddddaadddddca
cfddddaaaaddddca
@N legl 14 50
..cfdddca
..cfdddca
.cfdddca.
.cfdddca.
.cfdddca.
.XZZYYRX.
.XZYYYRX.
.XZYYYRX.
.XZYYYRX.
.XZYYYRX.
.XZYYYYRX
.oooooooo
@N legr 25 50
cfdddca..
cfdddca..
.cfdddca.
.cfdddca.
.cfdddca.
.XZZYYRX.
.XZYYYRX.
.XZYYYRX.
.XZYYYRX.
.XZYYYRX.
XZYYYYRX.
oooooooo.
@N arml 6 38
.......HJJ..
......HJJI..
.....HJJII..
....HJJIIG..
...HJJIIG...
..HJJIIG....
..HJIIIG....
...HJIIIG...
....HHIIHG..
......GHe43r
.......e433r
.......e332r
........rrr.
@N armr 30 38
..IHG.......
..IIHG......
..IIIHG.....
..HIIIHG....
...HIIIHG...
....HIIIHG..
....HIIIHG..
...HIIIHG...
..HIIHHG....
e43rHG......
e433r.......
e332r.......
.rrr........
@N WALK arml 9 38
...HJJ.
..HJJI.
..HJII.
.HJJIIG
.HJIIHG
.HJIIHG
HJJIIG.
HJIIHG.
HJIIHG.
HJIHG..
GHHHG..
e443r..
e433r..
e332r..
.rrr...
@N WALK armr 32 38
.IIHG..
.IIIHG.
.HIIHG.
HIIIHG.
HIIIHG.
HIIIHG.
.HIIIHG
.HIIIHG
.HIIIHG
..HIIHG
..GHHHG
..e443r
..e433r
..e332r
...rrr.
@N BLACK arml 9 38
...HJJ.
..HJJI.
..HJII.
.HJJIIG
.HJIIHG
.HJIIHG
HJJIIG.
HJIIHG.
HJIIHG.
HJIHG..
GHHHG..
e443r..
e433r..
e332r..
.rrr...
@N BLACK armr 32 38
.IIHG..
.IIIHG.
.HIIHG.
HIIIHG.
HIIIHG.
HIIIHG.
.HIIIHG
.HIIIHG
.HIIIHG
..HIIHG
..GHHHG
..e443r
..e433r
..e332r
...rrr.
@W FIX body 18 38
.NQPPPN
NQQPPPN
NQPPPPN
NQPPPPN
.NQPPPN
.NQPPPN
.NQPPPN
.NQPPPN
"""
