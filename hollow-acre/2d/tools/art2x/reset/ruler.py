"""ruler.py: the limb ruler (OWNER_QUEUE 148): no arm is ever longer or thicker than it is standing, in any frame of any tool.

An arm's grid (letters UTRQ its sleeve, 1-4 its skin, o the line) is measured by itself: its length is the shortest way through its own pixels
from the shoulder's end to the hand's, its thickness the largest square that fits into it. TRUE holds what his and her standing sheets give
(`standing`): shoulder's top to finger tips, with the parts of it the joints are set by. A grid whose two ends are both sleeve is both arms with
their fists on the haft: twice the length, less the fist they share."""
import heapq, math

CLOTH, SKIN = set('UTRQ'), set('1234')
#        reach: the whole arm, px; up, fore: shoulder to elbow, elbow to the middle of the fist; wide: its thickness
TRUE = {'him': dict(reach=14.2, up=5., fore=5., wide=3), 'her': dict(reach=14.7, up=5.5, fore=5.5, wide=3)}
SLACK = 1.              # a slanting way counts up to a pixel more than the arm it goes through


def cells(rows):
    g = [list(r) for r in (rows.strip('\n').split('\n') if isinstance(rows, str) else rows)]
    H, W = len(g), max(map(len, g))
    at = lambda x, y: g[y][x] if 0 <= y < H and 0 <= x < len(g[y]) else '.'
    soft = lambda x, y: at(x, y) == 'Q' and any(at(x + a, y + b) == '.' for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))       # (a sleeve's line drawn in Q)
    return {(x, y): at(x, y) for y in range(H) for x in range(W) if at(x, y) in CLOTH | SKIN and not soft(x, y)}


def steps(p, m):
    """from pixel to pixel; the line at the cuff, one pixel wide between sleeve and skin, is stepped over"""
    for a in range(-2, 3):
        for b in range(-2, 3):
            q = (p[0] + a, p[1] + b)
            if (a or b) and q in m and (max(abs(a), abs(b)) == 1 or (m[p] in CLOTH) != (m[q] in CLOTH) and a * b == 0):
                yield q, math.hypot(a, b)


def parts(m):
    left, out = set(m), []
    while left:
        todo = [left.pop()]; one = set(todo)
        while todo:
            for q, _ in steps(todo.pop(), m):
                if q in left:
                    left.discard(q); one.add(q); todo.append(q)
        out.append({p: m[p] for p in one})
    return out


def way(m):
    def far(s):
        d, h = {s: 0.}, [(0., s)]
        while h:
            v, p = heapq.heappop(h)
            if v > d[p]:
                continue
            for q, w in steps(p, m):
                if v + w < d.get(q, 1e9):
                    d[q] = v + w; heapq.heappush(h, (v + w, q))
        e = max(d, key=d.get)
        return e, d[e]
    a, _ = far(next(iter(m))); b, _ = far(a); c, n = far(b)
    return n + 1, b, c


def square(m):
    """the side of the largest square that fits into the arm"""
    n = 0
    while any(all((x + i, y + j) in m for i in range(n + 1) for j in range(n + 1)) for x, y in m):
        n += 1
    return n


def measure(rows):
    """[(length, thickness, both arms in one?)] of a grid"""
    out = []
    for m in parts(cells(rows)):
        if len(m) < 6:
            continue
        n, a, b = way(m)
        both = m[a] in CLOTH and m[b] in CLOTH and any(c in SKIN for c in m.values())
        out.append((round(n, 1), square({p: c for p, c in m.items() if c in CLOTH} if both else m), both))
    return out


def over(rows, who='him'):
    """what a grid has too much: [(what, px, allowed)]"""
    T, bad = TRUE[who], []
    for n, w, both in measure(rows):
        lim = T['reach'] * (2 if both else 1) - (3 if both else 0) + SLACK * (1 + both)
        if n > lim:
            bad.append(('long', n, lim))
        if w > T['wide']:
            bad.append(('thick', w, T['wide']))
    return bad


def bend(sh, hand, way, who='him', short=1.):
    """the elbow of an arm from the shoulder to the middle of the fist: `way` (x, y) the side it goes to; short: how much of the arm's length
    shows (1 all of it, less when it points toward us or away). A hand out of reach stops the build: he must step, bend or lean"""
    U, F = TRUE[who]['up'], TRUE[who]['fore']
    dx, dy = hand[0] - sh[0], hand[1] - sh[1]; d = math.hypot(dx, dy)
    if d > U + F + .05:
        raise ValueError('an arm of %.1f px where his is %g: shoulder %s, hand %s' % (d, U + F, sh, hand))
    k = max(short, min(1., d / (U + F) + 1e-6)); U, F = U * k, F * k
    a = (U * U - F * F + d * d) / (2 * d); h = math.sqrt(max(0., U * U - a * a)); n = (-dy / d, dx / d)
    if n[0] * way[0] + n[1] * way[1] < 0:
        n = (-n[0], -n[1])
    return sh[0] + dx / d * a + n[0] * h, sh[1] + dy / d * a + n[1] * h
