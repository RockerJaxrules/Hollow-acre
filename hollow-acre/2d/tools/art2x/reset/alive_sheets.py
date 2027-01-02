#!/usr/bin/env python3
"""alive_sheets.py: the poses of alive_poses.py (and sit_poses.py) as the game's sheets, him and her, every garment and every haircut that has the new art.

  python3 alive_sheets.py write <alive|sit> [m|f]     spr/sh/<set>/<layer>_<m|f>.png, things_<m|f>.png and hands.json

hands_sheets.py does the work and its files are laid out the same way; src/alive3.js reads them. What lies on the things' sheets here is no thing but a mask:
the near arm with its sleeve and hand, where it lies over Max, who is drawn before it and after the rest of the body."""
import importlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
import hands as HD
import hands_sheets as HS

SET = {'alive': 'alive_poses', 'sit': 'sit_poses'}


def main(name, bodies):
    M = importlib.import_module(SET[name])
    HS.CLIPS = dict(M.CLIPS); HS.src = lambda c: HD; HS.OUT = os.path.join(os.path.dirname(HS.OUT), name)
    HS.FRAMES = [(c, f, k) for c, fs in HS.CLIPS.items() for f in fs for k in range(len(HD.POSE['him'][c][f]))]

    def things(who):
        out = []
        for c, f, k in HS.FRAMES:
            m = M.arm_mask(who, c, f, k); a = np.zeros((HS.TH, HS.TW, 4), np.uint8)
            for x, y in m:
                if 0 <= x < 48 and 0 <= y < 64:
                    a[y, x + HS.TX] = 255
            out.append([None, a if m else None])
        if not any(b is not None for _, b in out):
            out[0][1] = np.full((HS.TH, HS.TW, 4), 255, np.uint8)
        return out
    HS.things = things
    if hasattr(M, 'parts_of'):
        HS.parts_of = M.parts_of
    HS.write(bodies, HS.OUT)


if __name__ == '__main__':
    main(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else 'mf')
