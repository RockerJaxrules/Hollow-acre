"""touch.py: where a piece touches the ground, in its own pixels: [[x0, x1, y], ...], one run for each leg, wall or stone that stands on it. It is written beside
the foot in every table we hand over, so the map's checker can tell whether what a thing stands on is ground."""
import numpy as np


def touch(c, foot, reach=3, least=2):
    """the bottoms of a picture's columns that end within `reach` px over its foot (or under it), gathered into runs that lie side by side"""
    m = c.a[..., 3] > 0 if hasattr(c, 'a') else np.asarray(c)[..., 3] > 0
    h = m.shape[0]
    low = np.where(m.any(0), h - 1 - m[::-1].argmax(0), -99)
    on = np.abs(low - foot[1]) <= reach
    runs, x = [], 0
    while x < len(on):
        if on[x]:
            a = x
            while x < len(on) and on[x] and abs(int(low[x]) - int(low[max(a, x - 1)])) <= 3:
                x += 1
            if x - a >= least:
                runs.append([int(a), int(x - 1), int(np.median(low[a:x]))])
        else:
            x += 1
    return runs
