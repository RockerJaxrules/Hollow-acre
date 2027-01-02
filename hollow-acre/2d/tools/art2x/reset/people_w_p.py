"""people_w_p.py: the seats and the working arms of the town's women and Everett (people_w.py puts them together); every pixel typed here.

POSE[who]   '@S hold x y  x0 y0 x1 y1' and its rows: the right arm facing S and E, and the box its hand is in. hold: a fist before the chest; lift: half way
            up; raise: up beside the head; lamp: raised, leaning out, for a thing that hangs plumb below the fist; give: out in front, the hand open,
            palm up. Not typed: N is S's arm turned round (hold: behind the body), W is E's, a step darker behind the body, unless it is typed too.
SEAT[who]   '@S lap x y': the lap and the legs, and the arms that rest on it. What isn't here is the standing part, DOWN px lower. W is E turned round.
ACT[who]    parts for one person's own work (people_w.ACTS says how they move)
The letters are people_w's (SLOTS), the colours the person's own (people_w_g.COLOURS)."""
POSES, POSES2 = ('hold', 'lift', 'raise', 'give'), ('lamp',)
PALM, DOWN, WAIST = {}, {}, {}                                # an open palm: where what lies on it stands; how far a seat is below standing; the body's last row on it
POSE, SEAT, ACT, ORDER = {}, {}, {}, {}                        # ORDER: a seat's layers, if they aren't people_w.SIT_ORDER's
REST = {}                                                    # what the other arm changes to while the right one works: 'S arml' -> a part, '' for none

# ---- EVERETT (pip), 12: short arms, small hands ----------------------------------------------------------------------------------
DOWN['pip'], WAIST['pip'], PALM['pip'] = 5, 49, {'S': (24, 46)}
POSE['pip'] = """
@S hold 12 40 21 43 25 47
...HJI
..HJIIG
..HJIIG
.HJIIG....ee
.HJIIG...e443r
HJIIIGHHGe432r
HJIIIIIIHe332r
GHIIIIIHG.rrr
.GHHHHGG
..GGGG
@E hold 18 40 29 42 33 46
...HJI
..HJIIG
..HJIIG.....ee
..HJIIG....e443r
..HJIIIHHHGe432r
..HJIIIIIIHe332r
...HHIIIIHG.rrr
....GGGGGG
@S lift 5 32  6 32 10 35
..eer
.e443r
.e432r
.e332r
.HHHG
.HJIG
.HJIG
.HJIIG....HJ
.HJIIG..HJJI
.HJIIGHHJIII
HJJIIGHJIIII
HJIIIHJIIIIH
HIIIIIIIIIH
.HIIIIIIHH
..GHHHHG
....GG
@E lift 18 33  37 33 41 36
....................eer
...................e443r
...................e432r
...................e332r
..................HHGrr
..................HJIG
.................HJIG
...HJJG.........HJIIG
..HJJIIG.......HJIIG
..HJIIIIG.....HJIIG
..HJIIIIIG...HJIIG
...HJIIIIIG.HJIIG
....HJIIIIIGHIIG
.....HHIIIIIHIIG
.......HHIIIIIG
.........GHHHG
...........GG
@S raise 4 25  5 25 9 28
..eer
.e443r
.e432r
.e332r
.HHHG
.HJIG
.HJIG
.HJIG
.HJIIG
.HJIIG
.HJIIG
.HJIIG
HJJIIG
HJIIIG....HJI
HJIIIHHHHJJII
HJIIIIJJJJIIII
HIIIIIIIIIIIII
.HIIIIIIIIIIHH
..GHHHHHHHHGG
....GGGG
@E raise 18 25  37 25 41 28
....................eer
...................e443r
...................e432r
...................e332r
...................HHHG
...................HJIG
...................HJIG
...................HJIG
..................HJIIG
..................HJIIG
..................HJIIG
.................HJIIG
.................HJIIG
.................HJIIG
................HJIIIG
...HJJJG.......GHIIIIG
..HJJIIIHHHHHHHHJIIIIG
..HJIIIIIJJJJJJJIIIIIG
..HIIIIIIIIIIIIIIIIIIG
...HHIIIIIIIIIIIIIIHG
.....GGHHHHHHHHHHGG
........GGGGGGGG
@S lamp 1 31  2 31 6 34
..eer
.e443r
.e432r
.e332r
..rHHHG
...HJIG
...HJIIG
....HJIIG
....HJIIG.....HJ
.....HJIIG..HHJI
.....HJIIGHHJIII
......HJIIHJIIII
......HIIIIIIIIH
.......HHIIIIIHH
.........GGGGG
@E lamp 18 31  39 31 43 34
......................eer
.....................e443r
.....................e432r
.....................e332r
...................HHHGr
..................HJIIG
.................HJIIG
................HJIIG
...............HJIIG
...HJJG.......HJIIG
..HJJIIGG....HJIIG
..HJIIIIIGG.HJIIG
..HJIIIIIIIGHJIIG
...HHIIIIIIIHIIG
.....HHIIIIIIIG
.......GGHHHHG
..........GGG
@S give 12 40 20 43 27 49
...HJI
..HJIIG
.HJIIG
.HJIIG..ee.eeer
HJIIIIGGe4e3333r
HJIIIIIIe443223r
GHIIIIIHe444333r
.GHHHHHGe424243r
..GGGGG.e4e4e4r
.........r.r.r
@E give 18 40 33 40 40 45
...HJJJJG.........e
..HJJIIIIIJJJJG..e4r
..HJIIIIIIIIIIGee43eee
..HIIIIIIIIIIIGe334443r
...HHIIIIIHHHHGr233332r
.....GGGGGG....rrrrrr
@N give 30 36 35 36 41 39
......e.e.r
.....e4e4e4r
.....e44443r
.....e3333r
......HJIG
JI....HJIG
IIII.HJIIG
IIIIIIIIIG
.HIIIIIIG
..GGGGGG
"""
SEAT['pip'] = """
@S lap 15 53
.acfddddcacfdddcca
acffddddcacffdddcca
acfddddccaccddddcca
.acfddca..acfddca
.acffdca..acffdca
..auuva....auuva
..XZYYX....XZYRX
.XZYYYX...XZYYYRX
.oooooo...ooooooo
@S armr 13 45
..HJI
.HJIG
.HJIG
HJIIG
HJIIG
HJIIG
HJIIHG
.HJIIHG
..HHe43r
...e332r
....rrr
@E lapf 23 56
accca
accca
.avva
.XRRYYX
.XRRRYX
.oooooo
@E lap 17 52
acfffdddddddca
acffdddddddddca
.acddddddddddca
..aaaaaaacfddca
.........cfddca
.........cffdca
.........auuva
.........XZYYYYX
.........XYYYYYYX
.........oooooooo
@E arm 19 45
..HJI
.HJIIG
.HJIIG
.HJIIG
.HJIIG
.HJIIHG
.GHIIIHGe4r
...GHHHHe332r
.....GGG.rrr
@N lap 15 53
.acfddddaddddcca
acfdddddadddddcca
aaaaaaaaaaaaaaaaa
..acfdca..acfdca
..acfdca..acfdca
..auuva....auuva
..XZYYRX..XZYYRX
..XYYYRX..XYYYRX
..oooooo..oooooo
@N arml 14 44
..HJI
.HJIH
HJIIG
HJIH
HJIG
HJIIG
HJIIG
.HJIIG
..HHHG
@W bag 23 50
...htww
...htww
.MMMMMMMM
MPQQQPPPNM
MPPPPPPPNM
MNPPPPPNNM
MPNNWWNNNM
MPPPNNPPNM
.MMMMMMMM
"""
ORDER['pip'] = {'W': 'lapf body lap bag arm head'}            # his satchel lies on the seat beside him
# his notebook and a pencil: S the open book lies before his chest, the left hand under its corner, the right one writes along the lines
ACT['pip'] = """
@S book 17 41
..hhhhhhhhhh
.hwwwwhwwwwwh
.hwffwhwddwwh
hwwwwwhwwwwwwh
hwffwwhwwwwwwh
httttthttttthh
.hhhhhhhhhhhh
@S armr 12 40
...HJI
..HJIIG
.HJIIG
.HJIIG
HJIIIG
HJIIIIHG
GHIIIIHG
.GHHHGG
..GGG
@S arml 28 40
IIHG
IIIHG
.IIIHG
.HIIHG
..HIIHG
.HHIIHG
e4HIIHG
e33HHG
.rrGG
@S hand 18 41
.....h
....V
.eeV
e44er
e332r
orrr
@E book 28 41
.........hh
......hhwwh
...hhwwfwh
.hhwwfwwth
hwwfwwtthh
.hhttthh
...hhh
@E arm 18 40
...HJI
..HJIIG
..HJIIG
..HJIIG
..HJIIIHHG
..HJIIIIIIG
...HHIIIHG
....GGGG
@E armf 26 44
HHHH.
HIIIIG.e3r
.HHIIIe33r
...GGG.rr
@E hand 27 39
.....h
....V
.eeV
e44er
e332r
.rro
"""
