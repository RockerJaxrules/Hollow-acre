"""garment_motion_run_f.py: the typed parts of her garments through her RUN (P1 B5 in motion; garment_motion.py places them by the
passed run's own tables, sample.run_S, run_E, run_N, run_W). Every pixel is typed by hand.

Poses side by side: a block's first line names each column's pose (and, after a colon, its offset from the passed arm part's own
place); a column is one part. Letters as in garment_motion_f.py: o the outline, 1-4 her skin deep to light, Q R T U the cloth deep
to light, x y z the cuff's rib (CUFF). The poses are the passed run's: E and W fwd2 fwd1 mid back1 back2; S bust fwd elbow seam
back; N pump short toward away.
"""


def _t(text):
    rows = [l.split() for l in text.strip().split('\n')]
    out = {}
    for i, h in enumerate(rows[0]):
        nm, _, at = h.partition(':')
        dx, dy = (int(v) for v in at.split(',')) if at else (0, 0)
        col = [r[i] for r in rows[1:] if i < len(r) and r[i] != '-']
        assert len({len(c) for c in col}) == 1, (nm, [len(c) for c in col])
        out[nm] = (dx, dy, '\n'.join(col))
    return out


def _bare(part, text):
    return {(part, q): r for q, (_, _, r) in _t(text).items()}


# ---- her bare arms: the rows down to the elbow and round it, over the passed arm's own rows (its forearm and hand go on below)
BARE_ARM = {}
BARE_ARM.update(_bare('ARM_EN', """
fwd2                    fwd1              mid              back1             back2
....................... ..oooo........... .oooo.......oo.. ...........oooo.. .............oooo..
...........oooo.....oo. .o4432o.......... .o443o.....o33o. ..........o4432o. ............o4432o.
..........o4432o...o33o ..o432o......oo.. .o432o....o3321o ..........o432o.. ............o432o..
...........o432o..o322o ..o4432o....o33o. .o432o...o3321o. ..........o432o.. ..........oo432o...
............o432ooo321o ...o432o...o3321o .o432o..o3321o.. .........o432o... .......ooo4432o....
.............o432oo32oo ....o4332oo3321o. .o4322o3321oo... ........o432o.... ......o44432oo.....
.............o332oo32o. ....o4332o3321o.. .o3333321oo..... .......o332oo.... .....o4332oo.......
.............o333332o.. .....o322322oo... -                -                 -
..............o222oo... -                 -                -                 -
"""))
BARE_ARM.update(_bare('ARM_WN', """
fwd2                    fwd1              mid              back1             back2
....................... ...........oooo.. ..oo.......oooo. ..oooo........... ..oooo.............
.oo.....oooo........... ..........o4432o. .o33o......o443o .o4432o.......... .o4432o............
o33o...o4432o.......... ..oo......o432o.. o3321o.....o432o ..o432o.......... ..o432o............
o322o..o432o........... .o33o....o4432o.. .o3321o....o432o ..o432o.......... ...o432oo..........
o321ooo432o............ o3321o...o432o... ..o3321o...o432o ...o432o......... ....o4432oo........
oo32oo432o............. .o3321ooo432o.... ...oo3321oo4432o ....o432o........ .....oo4432oo......
.o32oo432o............. ..o3321o4332o.... .....oo3322333o. ....oo432o....... .......oo4332o.....
..o333332o............. ...oo223322o..... -                -                 -
...oo222o.............. -                 -                -                 -
"""))
BARE_ARM.update(_bare('ARM_SL', """
bust            fwd             elbow           seam            back
......ooo...... ......ooo...... ......ooo...... ......ooo...... ......ooo......
.....o444o..... .....o444o..... .....o322o..... .....o444o..... .....o433o.....
.....o443o..... .....o443o..... .....o322o..... .....o443o..... .....o332o.....
.....o432o.ooo. .....o432o..... ......o21o..... .....o432o..... ....o3321o.....
.....o432oo333o .....o433oo.... ......o21o..... .....o432o..... ....o321o......
.....o433oo332o ......o3333o... .......o21o.... .....o432o..... ....o21o.......
.....o3333321o. -               .......o11o.... .....o433oo.... -
-               -               -               ......o3333o... -
"""))
BARE_ARM.update(_bare('ARM_SR', """
bust            fwd             elbow           seam            back
......oo....... ......oo....... ......oo....... ......oo....... ......oo.......
......33o...... ......33o...... ......32o...... ......33o...... ......32o......
......322o..... ......322o..... ......221o..... ......322o..... ......221o.....
.ooo..o22o..... .....o322o..... .....o21o...... .....o322o..... .....o2211o....
o222o.o22o..... ....oo322o..... .....o21o...... .....o322o..... ......o221o....
o221ooo22o..... ...o2222o...... ....o21o....... .....o322o..... .......o21o....
.o2221221o..... -               ....o11o....... ....oo322o..... -
-               -               -               ...o2222o...... -
"""))
BARE_ARM.update(_bare('ARM_NL', """
pump            short           toward          away
......ooo...... ......ooo...... ......ooo...... ......ooo......
.....o444o..... .....o433o..... .....o444o..... .....o433o.....
....o4443o..... .....o332o..... .....o443o..... .....o332o.....
....o4432o..... .....o332o..... .....o432o..... .....o332o.....
....o432o...... .....o332o..... .....o432o..... .....o332o.....
....o432o...... .....o322o..... ......o32o..... .....o322o.....
...o4332o...... .....o321o..... ......o43o..... .....o321o.....
....o332o...... -               ......o32o..... -
"""))
BARE_ARM.update(_bare('ARM_NR', """
pump            short           toward          away
......oo....... ......oo....... ......oo....... ......oo.......
......33o...... ......32o...... ......33o...... ......32o......
......322o..... ......221o..... ......322o..... ......221o.....
.....o322o..... .....o221o..... .....o322o..... .....o221o.....
......o22o..... .....o221o..... .....o322o..... .....o221o.....
......o322o.... .....o221o..... .....o21o...... .....o221o.....
......o3221o... .....o221o..... .....o32o...... .....o221o.....
......o221o.... -               .....o21o...... -
"""))


def _kit(d, part, text):
    """a sleeve kit's poses; where a column shows her hand (digits), to place the cuff by, the hand stays her own arm's"""
    for q, (dx, dy, rows) in _t(text).items():
        g = rows.split('\n')
        at = lambda i, j: g[j][i] if 0 <= j < len(g) and 0 <= i < len(g[0]) else '.'
        out = []
        for j, r in enumerate(g):
            row = ''
            for i, c in enumerate(r):
                near = [at(i + a, j + b) for a in (-1, 0, 1) for b in (-1, 0, 1)]
                edge = [at(i + a, j + b) for a, b in ((0, 1), (0, -1), (1, 0), (-1, 0))]
                hand = c in '1234' or c == 'o' and set(near) & set('1234') and not set(edge) & set('QRTUxyz')
                row += '.' if hand else c
            out.append(row)
        d[(part, q)] = (dx, dy, '\n'.join(out))


# ---- LONG SLEEVES (sweater, hoodie): a px wider than her arm, the cuff's rib at the wrist, her hand out of it
LONG = {}
_kit(LONG, 'ARM_EN', """
fwd2                    fwd1              mid:-1,0          back1              back2
...........oooo........ ..oooo........... ..oooo........... ...........oooo... .............oooo..
..........oUUUTo....oo. .oUUUTo.......... .oUUUTo......oo.. ..........oUUUTo.. ............oUUUTo.
.........oUUTTTRo..o33o oUUTTTRo.....oo.. oUUTTTRo....o33o. .........oUUTTRo.. ..........ooUUTTRo.
..........oUUTTRo.o322o .oUUTTRo....o33o. oUUTTRo..oxy321o. .........oUUTTRo.. ........ooUUTTTRo..
...........oUUTTRooxyxo ..oUUTTRo..ox321o oUUTTRo.oUTxyzo.. ........oUUTTRo... ......ooUUTTTRRo...
............oUUTTRoyzyo ...oUUTTRoUTTyxo. oUUTTRooUTTRzo... .......oUUTTRo.... .....oUUTTTRRoo....
............oUUTTRUTTRo ...oUUTTRUTTyzo.. .oRTTRTTTRRoo.... ......oxyxyo...... ....oxyxyRoo.......
.............oUUTTTTRo. ....oRTTTTRRoo... ..oooooooooo..... .....oyzyzo....... ....oyzyzo.........
..............oRTTRRo.. .....oooooooo.... -                 -                  -
...............ooooo... -                 -                 -                  -
""")
_kit(LONG, 'ARM_WN', """
fwd2                    fwd1              mid               back1              back2
........oooo........... ...........oooo.. ...........oooo.. ..oooo............ ..oooo.............
.oo....oUUUTo.......... ..........oUUUTo. ..oo......oUUUTo. .oUUUTo........... .oUUUTo............
o33o..oUUTTTRo......... ..oo.....oUUTTTRo .o33o....oUUTTTRo .oUUTTRo.......... .oUUTTRoo..........
o322o.oUUTTRo.......... .o33o....oUUTTRo. .o332xyo..oUUTTRo .oUUTTRo.......... ..oUUTTTRoo........
oxyxooUUTTRo........... o332xo..oUUTTRo.. ..oxyzTRo.oUUTTRo ..oUUTTRo......... ...oUUTTTTRoo......
oyzyoUUTTRo............ .oxyTRooUUTTRo... ...oyUTTToUUTTRo. ...oUUTTRo........ ....ooUUTTTTRo.....
oUTRRUTTTRo............ ..oyzUTTTTTRo.... ....ooRTTTTTTRo.. ....ooxyxyo....... .......ooxyxyo.....
.oUTTTTTRo............. ...ooRTTTTRo..... ......oooooooo... ......oyzyzo...... .........oyzyzo....
..oRTTRRo.............. ....oooooooo..... -                 -                  -
...ooooo............... -                 -                 -                  -
""")
_kit(LONG, 'ARM_SL', """
bust            fwd             elbow           seam            back
......ooo...... ......ooo...... ......ooo...... ......ooo...... ......ooo......
.....oUTTT..... .....oUTTT..... .....oTTRR..... .....oUTTT..... .....oTTRR.....
....oUUTRT..... ....oUUTRT..... ....oTRRQo..... ....oUUTRT..... ....oTTRRR.....
....oUTTRo.ooo. ....oUTTRo..... ....oTRRQo..... ....oUTTRo..... ...oTTRRQo.....
....oUTTRoo333o ....oUTTTRo.... .....oRRQo..... ....oUTTRo..... ...oTRRQo......
....oUTTRoxy32o ....oUUTTxyo... .....oRRQQo.... ....oUTTRo..... ...oTRQo.......
....oRTTRTTyzo. .....oooyz..... ......oRQQo.... ....oUTTTRo.... ...oyzyo.......
.....ooRTTRzo.. -               .......ooo..... ....oUUTTxyo... ...ozyzo.......
.......ooooo... -               -               .....oooyz..... -
""")
_kit(LONG, 'ARM_SR', """
bust            fwd             elbow           seam            back
......oo....... ......oo....... ......oo....... ......oo....... ......oo.......
.....RTToo..... .....RTToo..... .....RTRoo..... .....RTToo..... .....RTRoo.....
.....RTRRQo.... .....RTRRQo.... .....RRRQQo.... .....RTRRQo.... .....RRRQQo....
.ooo.oTRRQo.... .....oRRRQo.... .....oRRQQo.... .....oTRRQo.... .....oRRRQQo...
o222ooTRRQo.... ....oRRRRQo.... .....oRRQo..... .....oTRRQo.... ......oRRQQo...
o22yxoTRRQo.... ...oyzRRRQo.... ....oRRQQo..... .....oTRRQo.... .......oRQQo...
.ozyRRRRQQo.... .....zyooo..... ....oRQQo...... ....oTRRRQo.... .......oyzyo...
..ozRRRRoo..... -               .....ooo....... ...oyzRRRQo.... .......ozyzo...
...ooooo....... -               -               .....zyooo..... -
""")
_kit(LONG, 'ARM_NL', """
pump            short           toward          away
......ooo...... ......ooo...... ......ooo...... ......ooo......
.....oUTTT..... .....oTTRR..... .....oUTTT..... .....oTTRR.....
....oUUTRT..... ....oTTRRR..... ....oUUTRT..... ....oTTRRR.....
...oUUTTRo..... ....oTTRQo..... ....oUTTRo..... ....oTTRQo.....
...oUUTRo...... ....oTTRQo..... ....oUTTRo..... ....oTTRQo.....
..oUUTTRo...... .....oTRQo..... ....oUTTRo..... .....oTRQo.....
..oUUTTRo...... .....oxyxo..... .....oUTRo..... .....oTRQo.....
...ooxyxo...... .....ooyzyo.... .....oxyxo..... .....oxyxo.....
....oyzyo...... -               .....oyzyo..... .....oyzyo.....
""")
_kit(LONG, 'ARM_NR', """
pump            short           toward          away
......oo....... ......oo....... ......oo....... ......oo.......
.....RTToo..... .....RTRoo..... .....RTToo..... .....RTRoo.....
.....RTRRQo.... .....RRRQQo.... .....RTRRQo.... .....RRRQQo....
.....oTRRRQo... .....oRRQQo.... .....oTRRQo.... .....oRRQQo....
......oTRRQo... .....oRRQQo.... .....oTRRQo.... .....oRRQQo....
......oTRRRQo.. .....oRRQo..... .....oTRRQo.... .....oRRQo.....
......oTRRQQo.. .....oyzyo..... .....oTRQo..... .....oRRQo.....
......oyzyoo... ....ozyzoo..... .....oyzyo..... .....oyzyo.....
......ozyzo.... -               .....ozyzo..... .....ozyzo.....
""")

# ---- ROLLED TO THE ELBOW (the shirt)
ROLL = {}
_kit(ROLL, 'ARM_EN', """
fwd2                    fwd1              mid:-1,0          back1              back2
...........oooo........ ..oooo........... ..oooo........... ...........oooo... .............oooo..
..........oUUUTo....... .oUUUTo.......... .oUUUTo.......... ..........oUUUTo.. ............oUUUTo.
.........oUUTTTRo...... oUUTTTRo......... oUUTTTRo......... .........oUUTTRo.. ..........ooUUTTRo.
..........oUUTTRo...... .oUUTTRo......... oUUTTTRo......... .........oUUTTRo.. ........ooUUTTTRo..
...........oUUTTRo..... ..oUUTTRo........ oUUTTRo.......... ........oUUUUTo... .......oUUUTTRRo...
............oUUTTRo.... ...oUUTTRo....... oUUUUTo.......... .......oTTTRRo.... ......oUUTTRRoo....
............oUUUUTo.... ...oUUUUTo....... .oTTRRo.......... .......ooooo...... ......oTTRRoo......
.............oTTTRo.... ....oTTRRo....... ..oooo........... -                  -
..............ooooo.... .....ooooo....... -                 -                  -
""")
_kit(ROLL, 'ARM_WN', """
fwd2                    fwd1              mid               back1              back2
........oooo........... ...........oooo.. ...........oooo.. ..oooo............ ..oooo.............
.......oUUUTo.......... ..........oUUUTo. ..........oUUUTo. .oUUUTo........... .oUUUTo............
......oUUTTTRo......... .........oUUTTTRo .........oUUTTTRo .oUUTTRo.......... .oUUTTRoo..........
......oUUTTRo.......... .........oUUTTRo. .........oUUTTTRo .oUUTTRo.......... ..oUUTTTRoo........
.....oUUTTRo........... ........oUUTTRo.. ..........oUUTTRo ..oUUUUTo......... ...oUUUTTTRo.......
....oUUTTRo............ .......oUUTTRo... ..........oUUUUTo ...oTTTRRo........ ....ooUUTTRRo......
....oUUUUTo............ .......oUUUUTo... ..........oTTRRo. .....ooooo........ ......ooTTRRo......
....oTTRRo............. .......oTTRRo.... ...........oooo.. -                  -
....ooooo.............. .......ooooo..... -                 -                  -
""")
_kit(ROLL, 'ARM_SL', """
bust            fwd             elbow           seam            back
......ooo...... ......ooo...... ......ooo...... ......ooo...... ......ooo......
.....oUTTT..... .....oUTTT..... .....oTTRR..... .....oUTTT..... .....oTTRR.....
....oUUTRT..... ....oUUTRT..... ....oTTRRR..... ....oUUTRT..... ....oTTRRR.....
....oUTTRo..... ....oUUUTo..... ....oTTTRo..... ....oUTTRo..... ...oTTTRQo.....
....oUTTRo..... ....oTTRRo..... ....oRRQQo..... ....oUUUTo..... ...oRRQQo......
....oUUUTo..... .....oooo...... .....oooo...... ....oTTRRo..... ....oooo.......
....oTTRRo..... -               -               .....oooo...... -
.....oooo...... -               -               -               -
""")
_kit(ROLL, 'ARM_SR', """
bust            fwd             elbow           seam            back
......oo....... ......oo....... ......oo....... ......oo....... ......oo.......
.....RTToo..... .....RTToo..... .....RTRoo..... .....RTToo..... .....RTRoo.....
.....RTRRQo.... .....RTRRQo.... .....RRRQQo.... .....RTRRQo.... .....RRRQQo....
.....oTRRQo.... .....oTTTRo.... .....oTRRQo.... .....oTRRQo.... .....oRRRQQo...
.....oTRRQo.... .....oRRQQo.... .....oRQQQo.... .....oTTTRo.... ......oRQQQo...
.....oTTTRo.... ......oooo..... ......oooo..... .....oRRQQo.... .......oooo....
.....oRRQQo.... -               -               ......oooo..... -
......oooo..... -               -               -               -
""")
_kit(ROLL, 'ARM_NL', """
pump            short           toward          away
......ooo...... ......ooo...... ......ooo...... ......ooo......
.....oUTTT..... .....oTTRR..... .....oUTTT..... .....oTTRR.....
....oUUTRT..... ....oTTRRR..... ....oUUTRT..... ....oTTRRR.....
...oUUTTRo..... ....oTTRQo..... ....oUTTRo..... ....oTTRQo.....
...oUUTRo...... ....oTTTRo..... ....oUTTRo..... ....oTTTRo.....
..oUUUUTo...... ....oRRQQo..... ....oUUUTo..... ....oRRQQo.....
..oTTTRRo...... .....oooo...... ....oTTRRo..... .....oooo......
...ooooo....... -               .....oooo...... -
""")
_kit(ROLL, 'ARM_NR', """
pump            short           toward          away
......oo....... ......oo....... ......oo....... ......oo.......
.....RTToo..... .....RTRoo..... .....RTToo..... .....RTRoo.....
.....RTRRQo.... .....RRRQQo.... .....RTRRQo.... .....RRRQQo....
.....oTRRRQo... .....oRRQQo.... .....oTRRQo.... .....oRRQQo....
......oTRRQo... .....oTTRQo.... .....oTRRQo.... .....oTTRQo....
......oTTTTRo.. .....oRQQQo.... .....oTTTRo.... .....oRQQQo....
......oRRQQQo.. ......oooo..... .....oRRQQo.... ......oooo.....
.......ooooo... -               ......oooo..... -
""")

# ---- SHORT SLEEVES (the tee): the cap over her shoulder; facing S and N the walk's own caps, but where a fist comes up beside it
SHORT = {}
_kit(SHORT, 'ARM_EN', """
fwd2                    fwd1              mid:-1,0          back1              back2
...........oooo........ ..oooo........... ..oooo........... ...........oooo... .............oooo..
..........oUUUTo....... .oUUUTo.......... .oUUUTo.......... ..........oUUUTo.. ............oUUUTo.
.........oUUTTTRo...... oUUTTTRo......... oUUTTTRo......... .........oUUTTTRo. ..........ooUUTTRo.
.........oUTTTTRo...... oUTTTTRo......... oTTRRRRo......... .........oTTTTRRo. .........oUUTTTRRo.
..........oTTRRRo...... .oTTRRRo......... oooooooo......... .........oTRRRRo.. .........oTTTRRRo..
...........oooooo...... ..ooooo.......... -                 ..........ooooo... ..........oRRRoo...
-                       -                 -                 -                  ...........ooo.....
""")
_kit(SHORT, 'ARM_WN', """
fwd2                    fwd1              mid               back1              back2
........oooo........... ...........oooo.. ...........oooo.. ..oooo............ ..oooo.............
.......oUUUTo.......... ..........oUUUTo. ..........oUUUTo. .oUUUTo........... .oUUUTo............
......oUUTTTRo......... .........oUUTTTRo .........oUUTTTRo oUUTTTRo.......... .oUUTTRoo..........
......oUTTTTRo......... .........oUTTTTRo .........oTTRRRRo oUTTTRRo.......... .oUUTTTRRo.........
......oTTRRRo.......... .........oTTRRRo. .........oooooooo .oTTRRRo.......... ..oTTTRRRo.........
......oooooo........... ..........ooooo.. -                 ..ooooo........... ...ooRRRo..........
-                       -                 -                 -                  .....ooo...........
""")
# the far arm swung back (frame 5): past her back the sleeve's hem and her forearm under it, not a hand alone
FAR_SHORT = {}
_kit(FAR_SHORT, 'ARM_EN', """
back2
.............oooo..
............oUUUTo.
..........ooUUTTRo.
.......oooUUTTTRo..
......oUUTTTTRRo...
......oTTTRRRoo....
......oooooo.......
""")
_kit(FAR_SHORT, 'ARM_WN', """
back2
..oooo.............
.oUUUTo............
.oUUTTRoo..........
..oUUTTTRooo.......
...oUUTTTTRRo......
....ooTTRRRRo......
.......oooooo......
""")
SHORT_WALK = {'ARM_SL': {'fwd': 'fwd2', 'bust': 'fwd2', 'seam': 'mid', 'elbow': 'back2', 'back': 'back1'},
              'ARM_SR': {'fwd': 'fwd2', 'bust': 'fwd2', 'seam': 'mid', 'elbow': 'back2', 'back': 'back1'},
              'ARM_NL': {'pump': 'fwd2', 'toward': 'mid', 'short': 'back2', 'away': 'back1'},
              'ARM_NR': {'pump': 'fwd2', 'toward': 'mid', 'short': 'back2', 'away': 'back1'}}


# ---- her bare legs, each inside her trousers' and boots' own silhouette on that frame. A row is "column:pixels" (more than one run
# parted by a comma), so the run's long strides can be read against the passed legs (grids_f.LEGS_RUN_*)
def _rows(text, w):
    out = []
    for l in text.strip().split('\n'):
        r = ['.'] * w
        for part in l.strip().split(','):
            x, px = part.split(':')
            assert int(x) + len(px) <= w, l
            r[int(x):int(x) + len(px)] = px
        out.append(''.join(r))
    return '\n'.join(out)


def _legs(w, *text):
    assert len(text) == 8
    return [_rows(t, w) for t in text]


LEGS = {
    # side on: one leg by its phase; a frame is the far leg (phase k + 4, FAR_SKIN) under the near one (phase k), both at x 12
    'E': _legs(26, """
8:o44333332o
9:o443332o
10:o443332o
11:o43332o
12:o4332o
13:o4332o
14:o432o
14:o432o
14:o432o
15:o32o
15:o332o
15:o4332o
15:o43322o
15:ooooooo
""", """
8:o44333332o
9:o443332o
10:o443332o
11:o443332o
12:o443332o
12:o43332o
12:o4332o
11:o4332o
11:o432o
11:o332o
11:o4332o
11:o43322o
11:ooooooo
""", """
8:o44333332o
8:o443332o
7:o443332o
7:o43332o
6:o43332o
5:o43332o
5:o4332o
4:o4332o
3:o4332o
4:o332o
4:o3322o
5:o3322o
6:o3222o
6:oooooo
""", """
8:o44333332o
2:ooo,8:o443332o
1:o322o,7:o443332o
1:o3322o,7:o433332o
2:o223343332o
3:o2oo4332o
4:o,7:ooooo
""", """
8:o44333332o
8:o443332o
7:o4433332o
7:o443332o
3:ooo,7:o43332o
2:o322o,7:o43332o
2:o3322443332o
3:o22333332o
3:o22o3332o
4:oo,7:oooo
""", """
8:o44333332o
8:o4433332o
8:o4433332o
5:ooo,9:o443332o
4:o322o4433332o
4:o33224333332o
5:o223333332o
5:o22ooooooo
6:oo
""", """
8:o44333332o
9:o444333332o
10:o44433332o
12:o4433332oo
15:o433332o
16:o433332o
15:o332oooo
14:o4332o
14:o3322o
15:o322o
15:ooooo
""", """
8:o44333332o
9:o443332o
10:o4433332o
11:o443332o
13:o43332o
14:o4332o
15:o432o
16:o32o
16:o332o
16:o4332o
16:o43322o
16:ooooooo
"""),
    'W': _legs(26, """
8:o44333332o
9:o443332o
8:o443332o
8:o43332o
8:o4332o
7:o4332o
7:o432o
7:o432o
7:o432o
7:o32o
6:o332o
5:o4332o
4:o43322o
4:ooooooo
""", """
8:o44333332o
9:o443332o
8:o443332o
7:o443332o
6:o443332o
7:o43332o
8:o4332o
9:o4332o
10:o432o
10:o332o
9:o4332o
8:o43322o
8:ooooooo
""", """
8:o44333332o
10:o443332o
11:o443332o
12:o43332o
13:o43332o
14:o43332o
15:o4332o
16:o4332o
17:o4332o
17:o332o
16:o3322o
15:o3322o
14:o3222o
14:oooooo
""", """
8:o44333332o
10:o443332o,21:ooo
11:o443332o,20:o332o
11:o443332o,19:o3322o
13:o433332322o
14:o43332o22o
14:oooooo,21:oo
""", """
8:o44333332o
10:o443332o
10:o4433332o
11:o443332o
12:o43332o,20:ooo
12:o43332o,19:o332o
12:o4433332332o
13:o43333322o
14:o3332o22o
15:oooo,20:oo
""", """
8:o44333332o
9:o4433332o
9:o4433332o
9:o443332o,18:ooo
9:o4433332o332o
9:o43333332332o
10:o433333322o
11:ooooooo22o
18:oo
""", """
8:o44333332o
6:o444333332o
6:o44433332o
4:oo433332o
3:o443332o
2:o443332o
3:oooo332o
6:o4332o
6:o3322o
6:o322o
6:ooooo
""", """
8:o44333332o
9:o443332o
7:o4433332o
7:o443332o
6:o43332o
6:o4332o
6:o432o
6:o32o
5:o332o
4:o4332o
3:o43322o
3:ooooooo
"""),
    # facing S (x 13) and N (x 17): both legs, the driven one darker
    'S': _legs(23, """
6:o4332o3322o
6:o4332o3322o
6:o4332o3322o
6:o4332o3322o
6:o4332o3322o
6:o4322o2221o
6:o4432o2211o
6:o3431ooo221oo
6:o4322o,14:o221o
6:o432o,14:o2121o
6:o432o,14:oooooo
6:o432o
6:o332o
5:o44332o
5:o32323o
5:ooooooo
""", """
6:o4332o3322o
6:o4332o3322o
6:o4332o3322o
6:o4432o3321o
6:o3431o2221o
6:o4322o2221o
6:o432oo2221o
6:o332oo2121o
6:o332ooooooo
5:o44332o
5:o32323o
5:ooooooo
""", """
6:o4332o3322o
6:o4332o3322o
6:o4322o4322o
6:o3321o4332o
6:o3221o4432o
6:o2221o3431o
6:o221oo4322o
6:o221oo3322o
6:o2121oo332o
6:ooooooo332o
11:o2323o
11:oooooo
""", """
6:o4332o3322o
6:o4332o3322o
6:o3322o4332o
6:o2221o4432o
6:o221oo3431o
6:o221oo4322o
6:o2211oo332o
6:o2121oo332o
6:ooooooo322o
12:o322o
12:o322o
12:o232o
12:ooooo
""", """
6:o4332o3322o
6:o4332o3322o
6:o3322o4332o
6:o3322o4332o
6:o3221o4332o
4:oo222ooo4432o
4:o221o,11:o3431o
3:o2121o,11:o4322o
3:oooooo,12:o332o
12:o332o
12:o332o
12:o322o
12:o322o
11:o33322o
11:o23232o
11:ooooooo
""", """
6:o4332o3322o
6:o4332o3322o
6:o3322o4332o
6:o3321o4432o
6:o2221o3431o
6:o2221o4322o
6:o2221oo332o
6:o2121oo332o
6:ooooooo322o
11:o33322o
11:o23232o
11:ooooooo
""", """
6:o4332o3322o
6:o4332o3322o
6:o4332o3322o
6:o4332o3221o
6:o4432o2221o
6:o3431o2221o
6:o4322oo221o
6:o432ooo221o
6:o332oo2121o
6:o332ooooooo
6:o3322o
6:oooooo
""", """
6:o4332o3322o
6:o4332o3322o
6:o4332o3221o
6:o4432o2221o
6:o3431oo221o
6:o4322oo221o
6:o432oo2211o
6:o432oo2121o
6:o332ooooooo
7:o332o
7:o322o
7:o232o
7:ooooo
"""),
    'N': _legs(15, """
2:o4332o3322o
2:o4332o3322o
2:o4332o3322o
2:o3322o3322o
2:o321oo3221o
2:o321oo3322o
1:o433o,8:o322o
1:o332o,8:o332o
2:ooo,7:o3322o
7:oooooo
""", """
2:o4332o3322o
2:o4332o3322o
2:o321oo3322o
1:o321o,7:o3322o
1:o322o,7:o3322o
1:o433o,7:o3221o
1:o332o,7:o3322o
2:ooo,8:o322o
8:o322o
8:o332o
7:o3322o
7:oooooo
""", """
2:o4332o3322o
2:o4332o3322o
2:o3221o3322o
2:o4332o3322o
2:o4332o3322o
2:o432oo3322o
2:o432oo3221o
2:o332ooo322o
2:o3322oo322o
2:oooooo,8:o322o
8:o322o
8:o332o
8:o3322o
8:o4433o
8:o3322o
8:oooooo
""", """
2:o4332o3322o
2:o4332o3322o
2:o4332o3322o
2:o4332o3322o
2:o3221o3322o
2:o4332o3321o
2:o432oooo321o
2:o432o,8:oo321o
2:o332o,9:o433o
2:o322o,9:o332o
2:o3322o,10:ooo
2:oooooo
""", """
2:o4332o3322o
2:o4332o3322o
2:o4332o3322o
2:o4332o3322o
2:o3221ooo321o
2:o4322ooo321o
2:o432o,9:o433o
2:o322o,9:o332o
2:o3322o,10:ooo
2:oooooo
""", """
2:o4332o3322o
2:o4332o3322o
2:o4332oo321o
2:o4332o,10:o321o
2:o4332o,10:o322o
2:o3221o,9:o433o
2:o4332o,9:o332o
2:o432o,10:ooo
2:o432o
2:o322o
2:o3322o
2:oooooo
""", """
2:o4332o3322o
2:o4332o3322o
2:o4332o3221o
2:o4332o3322o
2:o4332o3322o
2:o4332oo322o
2:o3221oo322o
2:o432ooo332o
2:o432oo3322o
2:o432o,7:oooooo
2:o322o
2:o332o
1:o3322o
1:o4433o
1:o3322o
1:oooooo
""", """
2:o4332o3322o
2:o4332o3322o
2:o4332o3322o
2:o4332o3322o
2:o4322o3221o
2:o4321o3322o
2:o321oo3322o
2:o321ooo322o
1:o433o,8:o322o
1:o332o,8:o332o
2:ooo,7:o3322o
7:oooooo
"""),
}
LEGS_X = {'E': 12, 'W': 12, 'S': 13, 'N': 17}

# ---- the shorts. Facing S and N the walk's own legs by which knee is planted (her waist over them); side on a leg by its phase as
# her bare legs, the far one a shade down (FAR_SHORTS)
SHORTS_OF = {'S': 'L L R R R R L L'.split(), 'N': 'R R R L L L L R'.split()}
FAR_SHORTS = {ord('N'): 'H', ord('M'): 'G', ord('H'): 'G'}
SHORTS = {
    # the run, round 2: each leg's opening square to its thigh and a row or two over the other's, a wedge of dark (or of the ground)
    # between them; on the flight (4 and 8) the raised leg's hem stops short of its knee, so 3-4 px of shin show before the boot
    'E': _legs(26, """
8:oNMMMMMMHHo
8:oNMMMMMMHo
9:oNMMMMMHo
10:oNMMMMMHo
11:oNMMMNHo
12:oNNoooo
13:oo
""", """
8:oNMMMMMMHHo
8:oNMMMMMMHo
9:oNMMMMMMHo
10:oNMMMMMMHo
11:oNMMNNNNHo
11:oNNNooooo
11:oooo
""", """
8:oNMMMMMMHHo
7:oNMMMMMMHo
6:oNMMMMMMHo
6:oNMMMMMHo
5:oNNNNNMHo
5:ooooNNHo
9:ooo
""", """
8:oNMMMMMMHHo
8:oNMMMMMMHo
8:oNMMMMMHo
9:oNNMMMHo
9:oooNNHo
12:oooo
""", """
8:oNMMMMMMHHo
8:oNMMMMMMHo
7:oNMMMMMMHo
6:oNMMMMMMHo
6:oNNNNMMHo
6:oooooNHo
11:ooo
""", """
8:oNMMMMMMHHo
8:oNMMMMMMHHo
8:oNMMMMMMHo
8:oNMMMMMMHo
8:oNNNNNNMHo
8:oooooooooo
""", """
8:oNMMMMMMHHo
8:oNMMMMMMMHHo
9:oNMMMMMMMNHo
11:oHMMMMMNNo
14:oHMNNo
15:ooooo
""", """
8:oNMMMMMMHHo
8:oNMMMMMMHo
9:oNMMMMMMHo
10:oNMMMMMMHo
12:oNMNNNHo
13:oNNoooo
14:oo
"""),
    'W': _legs(26, """
7:oNMMMMMMHHo
7:ooNMMMMMMHo
8:oNMMMMMHo
7:oNMMMMMHo
7:oNNMMMHo
7:ooooNHo
11:oo
""", """
7:oNMMMMMMHHo
8:oNMMMMMMHo
7:oNMMMMMMHo
6:oNMMMMMMHo
5:oNNNNMMMHo
6:oooooNNHo
11:oooo
""", """
7:oNMMMMMMHHo
9:oNMMMMMMHo
10:oNMMMMMMHo
11:oNMMMMMHo
12:oNMMNNNHo
13:oNNNoooo
14:ooo
""", """
7:oNMMMMMMHHo
7:ooNMMMMMMHo
9:oNMMMMMHo
9:oNMMMNHo
10:oNNHooo
10:oooo
""", """
7:oNMMMMMMHHo
7:ooNMMMMMMHo
9:oNMMMMMMHo
10:oNMMMMMMHo
11:oNMMNNNHo
12:oNNooooo
12:ooo
""", """
7:oNMMMMMMHHo
7:oNMMMMMMHHo
8:oNMMMMMMHo
8:oNMMMMMMHo
8:oNNNNNNMHo
8:oooooooooo
""", """
7:oNMMMMMMHHo
6:oNMMMMMMMHHo
5:oNNMMMMMMMHo
5:oNNMMMMHHo
6:oNNMHo
6:ooooo
""", """
7:oNMMMMMMHHo
7:ooNMMMMMMHo
7:oNMMMMMMHo
6:oNMMMMMMHo
6:oNNNNMHo
6:ooooNHo
10:oo
"""),
}
# ---- the skirt: the walk's drawings by the run's own strides (the wide ones on contact and over a driving knee)
SKIRT_OF = {'S': 'L L PL PL R R PR PR'.split(), 'N': 'R R PR PR L L PL PL'.split(),
            'E': 'near trail far up far trail near up'.split(), 'W': 'near trail far up far trail near up'.split()}
SHORTS_CUT = {('W', 3): 19, ('W', 7): 19}      # the waist's first column on the flight facing W, where a top's hem hangs a px back
# side on the run has its own hems (x0, y0 at the bob's 0, rows): a row longer than the walk's (more of it shows under a long top),
# the pleat beside the lit edge a step up; on the flight ('up') the trailing hem rides up over the raised leg, whose shin shows
SKIRT_LOW = {
    'E': {'near': (13, 50, """
....oNNMHMMMNMMMMHGo...
..ooNNMHMMMMNNMMMMHGo..
..oNNMHMMMMMMNMMMMHHGo.
.oNNMMHMMMMMMNMMMMMHGo.
.oNNNNoNNNNNNNNNNoNNHGo
..oooo.oooooooooo.oooo.
"""), 'far': (13, 50, """
....oNNMHMMMNMMMMHGo...
..ooNNMMHMMMNMMMMMHGo..
..oNNMMHMMMMNMMMMMHHGo.
.oNNMMMHMMMMNMMMMMMHGo.
.oNNNNNoNNNNNNNNNNoNHGo
..ooooo.oooooooooo.ooo.
"""), 'trail': (13, 50, """
....oNNMHMMMNMMMHHGo...
...oNNMHMMMMNMMMHHGo...
..oNNMMHMMMMNMMMMHHGo..
..oNNMMHMMMMNMMMMHHGo..
..oNNNNoNNNNNNNNNoNHo..
...ooooooooooooooooo...
"""), 'up': (13, 50, """
....oNNMHMMMNMMMMHGo...
.....ooooNNMNMMMMMHGo..
.........oooNNNMMMMHGo.
............ooNNNNNHGo.
..............oooooooo.
""")},
    'W': {'near': (12, 50, """
....oNNMHMMMNMMMMHGo...
..ooNNMHMMMMNNMMMMHGo..
..oNNMHMMMMMMNMMMMHHGo.
.oNNMMHMMMMMMNMMMMMHGo.
.oNNNNoNNNNNNNNNNoNNHGo
..oooo.oooooooooo.oooo.
"""), 'far': (12, 50, """
....oNNMHMMMNMMMMHGo...
..ooNNMMHMMMNMMMMMHGo..
..oNNMMHMMMMNMMMMMHHGo.
.oNNMMMHMMMMNMMMMMMHGo.
.oNNNNNoNNNNNNNNNNoNHGo
..ooooo.oooooooooo.ooo.
"""), 'trail': (12, 50, """
....oNNMHMMMNMMMHHGo...
....oNNHMMMMNMMMHHHGo..
...oNNMHMMMMNMMMMMHHGo.
...oNNMHMMMMNMMMMMHHGo.
...oNNNoNNNNNNNNNNoNHo.
....ooooooooooooooooo..
"""), 'up': (12, 50, """
....oNNMHMMMNMMMMHGo...
...oNNMMMMMMNMMoooo....
..oNNMMMMMMHooo........
..oNNNNNNHoo...........
..oooooooo.............
""")},
}
# the outline between the skirt's top and its lower part, where the lower part trails the hips by a frame (as the walk's 'join')
SKIRT_JOIN = {('S', 1): (31, 50), ('S', 3): (16, 48), ('S', 5): (17, 50), ('S', 7): (32, 48),
              ('N', 1): (17, 50), ('N', 3): (32, 48), ('N', 5): (31, 50), ('N', 7): (16, 48)}
# her neck leans a px past her shoulders side on: the hood's lining and outline reach it
EDGE = {('hoodie', 'E'): [(23, 35, "o"), (26, 36, "q")]}

# ---- HER TROUSERS UNDER THE APRON, side on with a knee driven up (frames 3 and 7): her lock only ever showed the knee past the apron's
# edge. Without it: a thigh that narrows to the knee, its underside in shade, air between the legs. (x0, y0, rows); only pixels the
# apron covers may differ from her lock's own drawing (garment_motion.whole_of asserts it)
UNDER_APRON = {
    ('E', 2): (12, 51, """
......oNMMMMHooMMMMMHo....
......oNMMMHo..oMMMMMHo...
.....oNMMMHo....oHMMMMHo..
.....oNMMHo....oHHHHHoo...
"""),
    ('E', 6): (12, 51, """
......oMMMMooNMMMMMMHo....
......oMMMMHooooNMMMMHo...
.....oMMMMHo....oHMMMMHo..
.....oMMMHo....oHMMMHoo...
"""),
    ('W', 2): (12, 51, """
....oMMMMMMooNMMMMHo......
...oMMMMMHo..oNMMMHo......
..oMMMMMHo....oNMMMHo.....
...ooMHHHHo....oNMMHo.....
"""),
    ('W', 6): (12, 51, """
....oNMMMMMMHooMMMHo......
...oNMMMMHooooMMMMHo......
..oMMMMMHo....oMMMMHo.....
...ooNMMMHo....oMMMHo.....
"""),
}

# ---- THE NEAR FOREARM ACROSS HER FRONT, side on (frames 3 and 7): the cloth under a bare forearm a step darker, (x, y) from the arm's
# own place
FOREARM_SHADE = {'E': [(3, 8), (4, 8), (5, 8), (6, 8), (7, 8), (8, 7), (9, 7), (10, 7), (11, 6)],
                 'W': [(12, 8), (11, 8), (10, 8), (9, 8), (8, 8), (7, 7), (6, 7), (5, 7), (4, 6)]}
