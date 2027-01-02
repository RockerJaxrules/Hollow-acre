#!/usr/bin/env python3
# Usage: python3 bake.py <name>.src ../<name>.pxg  (from bust3d/grids/src). The .src is the authoring source of a grid; the .pxg is the asset.
"""bake a hand-authored source (cell coordinates) into a pure .pxg grid.
source lines (applied in order, later on top):
    head ...            copied verbatim into the .pxg header (pal / ramp / map / erase / front / name lines): prefix 'H '
    box X0 Y0 X1 Y1     the grid's area in the cell (inclusive); writes 'at X0 Y0'
    mass <ch> x,y ...   a block-in polygon (pass 1-2), cell coords
    row Y X <chars> [X <chars> ...]   explicit pixels ('.' in chars = skip, '_' = clear back to empty)
    px <ch> x,y ...     single pixels
    ring <dark> <lit> [skip]   a 1 px ring outside the silhouette (lit where the solid is below/right of it)
    clear x0,y0,x1,y1   empty a rectangle
"""
import sys
src, out = sys.argv[1], sys.argv[2]
head, G = [], None
X0 = Y0 = 0


def put(x, y, ch):
    if G is None: return
    if Y0 <= y < Y0 + len(G) and X0 <= x < X0 + len(G[0]):
        G[y - Y0][x - X0] = '.' if ch == '_' else ch


for raw in open(src):
    ln = raw.rstrip('\n')
    if ln.startswith('H '): head.append(ln[2:]); continue
    t = ln.split('#', 1)[0].split()
    if not t: continue
    if t[0] == 'box':
        X0, Y0, X1, Y1 = map(int, t[1:5]); G = [['.'] * (X1 - X0 + 1) for _ in range(Y1 - Y0 + 1)]
    elif t[0] == 'mass':
        ch = t[1]; pts = [tuple(int(v) for v in q.split(',')) for q in t[2:]]; ys = [q[1] for q in pts]
        for y in range(min(ys), max(ys) + 1):
            xs = []
            for a, b in zip(pts, pts[1:] + pts[:1]):
                if (a[1] <= y + .5 < b[1]) or (b[1] <= y + .5 < a[1]): xs.append(a[0] + (y + .5 - a[1]) / (b[1] - a[1]) * (b[0] - a[0]))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                for x in range(int(round(xs[k])), int(round(xs[k + 1]))): put(x, y, ch)
    elif t[0] == 'row':
        y = int(t[1]); rest = t[2:]
        for i in range(0, len(rest), 2):
            x = int(rest[i])
            for j, ch in enumerate(rest[i + 1]):
                if ch != '.': put(x + j, y, ch)
    elif t[0] == 'px':
        for q in t[2:]:
            x, y = map(int, q.split(',')); put(x, y, t[1])
    elif t[0] == 'tr':   # translate chars inside a rect: tr <from> <to> x0,y0,x1,y1
        fr, to = t[1], t[2]; a, b, c, d = map(int, t[3].replace(',', ' ').split())
        for y in range(b, d + 1):
            for x in range(a, c + 1):
                if Y0 <= y < Y0 + len(G) and X0 <= x < X0 + len(G[0]) and G[y - Y0][x - X0] in fr:
                    G[y - Y0][x - X0] = to[fr.index(G[y - Y0][x - X0])]
    elif t[0] == 'drop':   # drop <ch> <over> x0,y0,x1,y1: an empty cell straight under one of <over> takes ch (a cast shadow 1 px deep)
        ch, over = t[1], t[2]; a, b, c, d = map(int, t[3].replace(',', ' ').split())
        for y in range(d, b - 1, -1):
            for x in range(a, c + 1):
                gy, gx = y - Y0, x - X0
                if 0 < gy < len(G) and 0 <= gx < len(G[0]) and G[gy][gx] == '.' and G[gy - 1][gx] in over: G[gy][gx] = ch
    elif t[0] == 'shift':   # shift x0,y0,x1,y1 dy: move a block of rows down (a curl), the vacated cells emptied
        a, b, c, d = map(int, t[1].replace(',', ' ').split()); dy = int(t[2])
        blk = {(x, y): G[y - Y0][x - X0] for y in range(b, d + 1) for x in range(a, c + 1)}
        for (x, y) in blk: G[y - Y0][x - X0] = '.'
        for (x, y), ch in blk.items():
            if ch != '.' and Y0 <= y + dy < Y0 + len(G): G[y + dy - Y0][x - X0] = ch
    elif t[0] == 'trp':   # trp <from> <to> x,y x,y ...: translate chars inside a hand-placed polygon (a wave's lit crest or trough)
        fr, to = t[1], t[2]; pts = [tuple(int(v) for v in q.split(',')) for q in t[3:]]; ys = [q[1] for q in pts]
        for y in range(min(ys), max(ys) + 1):
            xs = []
            for a, b in zip(pts, pts[1:] + pts[:1]):
                if (a[1] <= y + .5 < b[1]) or (b[1] <= y + .5 < a[1]): xs.append(a[0] + (y + .5 - a[1]) / (b[1] - a[1]) * (b[0] - a[0]))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                for x in range(int(round(xs[k])), int(round(xs[k + 1]))):
                    gy, gx = y - Y0, x - X0
                    if 0 <= gy < len(G) and 0 <= gx < len(G[0]) and G[gy][gx] in fr: G[gy][gx] = to[fr.index(G[gy][gx])]
    elif t[0] == 'clear':
        a, b, c, d = map(int, t[1].replace(',', ' ').split())
        for y in range(b, d + 1):
            for x in range(a, c + 1): put(x, y, '_')
    elif t[0] == 'ring':
        dark, lit = t[1], t[2]; skip = set(t[3]) if len(t) > 3 else set()
        H, W = len(G), len(G[0]); S = lambda x, y: 0 <= x < W and 0 <= y < H and G[y][x] not in '.' and G[y][x] not in skip
        add = []
        for y in range(H):
            for x in range(W):
                if G[y][x] != '.': continue
                br = S(x, y + 1) or S(x + 1, y); al = S(x, y - 1) or S(x - 1, y)
                if br or al: add.append((x, y, lit if (br and not al) else dark))
        for x, y, ch in add: G[y][x] = ch
with open(out, 'w') as f:
    f.write('\n'.join(head) + '\n')
    f.write('at %d %d\n' % (X0, Y0))
    f.write('grid\n' + '\n'.join(''.join(r) for r in G) + '\nend\n')
print(out, len(G[0]), 'x', len(G))
