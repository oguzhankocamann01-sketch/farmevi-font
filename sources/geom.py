"""Vector drawing kit for Farmevi Sans.

Shapes are lists of closed contours; a contour is a list of segments
(p0, p1) for lines or (p0, c0, c1, p1) for cubics, with complex points.
Glyphs are drawn from skeleton strokes with modulated width, ovals and
polygons, then merged and given softly rounded corners.
"""
import cmath
import math

import numpy as np
import pathops


def pol(deg, r=1.0):
    return cmath.rect(r, math.radians(deg))


# ---------------------------------------------------------------- cubics
def bez(s, t):
    if len(s) == 2:
        return s[0] + (s[1] - s[0]) * t
    a, b, c, d = s
    m = 1 - t
    return m**3 * a + 3 * m * m * t * b + 3 * m * t * t * c + t**3 * d


def split(s, t):
    if len(s) == 2:
        m = bez(s, t)
        return (s[0], m), (m, s[1])
    a, b, c, d = s
    ab, bc, cd = a + (b - a) * t, b + (c - b) * t, c + (d - c) * t
    abc, bcd = ab + (bc - ab) * t, bc + (cd - bc) * t
    m = abc + (bcd - abc) * t
    return (a, ab, abc, m), (m, bcd, cd, d)


def tan0(s):
    for p in s[1:]:
        if abs(p - s[0]) > 1e-3:
            return (p - s[0]) / abs(p - s[0])
    return 1


def tan1(s):
    return -tan0(s[::-1])


def seglen(s, n=24):
    p = [bez(s, i / n) for i in range(n + 1)]
    return sum(abs(b - a) for a, b in zip(p, p[1:]))


def t_at(s, dist, n=200):
    """Parameter at a given arc length from the start."""
    if len(s) == 2:
        return dist / abs(s[1] - s[0])
    acc, prev = 0, s[0]
    for i in range(1, n + 1):
        p = bez(s, i / n)
        step = abs(p - prev)
        if acc + step >= dist:
            return (i - 1 + (dist - acc) / step) / n
        acc, prev = acc + step, p
    return 1.0


def hobby(z0, d0, z1, d1, tension=0.94):
    """Cubic through z0/z1 leaving along d0 and arriving along d1 (degrees)."""
    ch = z1 - z0
    ang = cmath.phase(ch)
    th = math.radians(d0) - ang
    ph = ang - math.radians(d1)
    th = (th + math.pi) % (2 * math.pi) - math.pi
    ph = (ph + math.pi) % (2 * math.pi) - math.pi
    if abs(th) < 1e-3 and abs(ph) < 1e-3:
        return (z0, z1)

    def f(a, b):
        r2, r5 = math.sqrt(2), math.sqrt(5)
        n = 2 + r2 * (math.sin(a) - math.sin(b) / 16) * (
            math.sin(b) - math.sin(a) / 16) * (math.cos(a) - math.cos(b))
        return n / (3 * (1 + (r5 - 1) / 2 * math.cos(a) + (3 - r5) / 2 * math.cos(b)))

    L = abs(ch) / tension
    return (z0, z0 + pol(d0, L * f(th, ph)), z1 - pol(d1, L * f(ph, th)), z1)


def fit(points, u0, u1):
    """Least-squares cubic through sampled points with fixed end tangents."""
    P = np.array(points)
    a, d = P[0], P[-1]
    chord = abs(d - a)
    t = np.concatenate([[0], np.cumsum(np.abs(np.diff(P)))])
    t = t / t[-1]
    al = be = chord / 3
    for _ in range(25):
        m = 1 - t
        b1, b2 = 3 * m * m * t, 3 * m * t * t
        base = (m**3 + b1) * a + (t**3 + b2) * d
        A1, A2 = b1 * u0, -b2 * u1
        r = P - base
        M = np.array([[np.sum((A1 * A1.conj()).real), np.sum((A1 * A2.conj()).real)],
                      [np.sum((A1 * A2.conj()).real), np.sum((A2 * A2.conj()).real)]])
        v = np.array([np.sum((r * A1.conj()).real), np.sum((r * A2.conj()).real)])
        try:
            al, be = np.linalg.solve(M, v)
        except np.linalg.LinAlgError:
            break
        al, be = max(al, chord * .04), max(be, chord * .04)
        s = (a, a + al * u0, d - be * u1, d)
        c = bez(s, t)  # Newton reparametrisation
        d1 = 3 * (m * m * (s[1] - a) + 2 * m * t * (s[2] - s[1]) + t * t * (d - s[2]))
        dt = ((c - P) * d1.conj()).real / np.maximum(np.abs(d1) ** 2, 1e-6)
        t = np.clip(t - dt * .7, 0, 1)
        t[0], t[-1] = 0, 1
        t = np.maximum.accumulate(t)
    return (complex(a), complex(a + al * u0), complex(d - be * u1), complex(d))


# ------------------------------------------------------------ primitives
def poly(*pts):
    z = [complex(*p) for p in pts]
    c = [(a, b) for a, b in zip(z, z[1:] + z[:1])]
    return [c if area(c) > 0 else reverse(c)]


def rect(x0, y0, x1, y1):
    return poly((x0, y0), (x1, y0), (x1, y1), (x0, y1))


def oval(x0, y0, x1, y1, tension=0.94):
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    n = [(complex(x1, cy), 90), (complex(cx, y1), 180),
         (complex(x0, cy), 270), (complex(cx, y0), 0)]
    return [[hobby(*n[i], *n[(i + 1) % 4], tension) for i in range(4)]]


def disc(cx, cy, r):
    return oval(cx - r, cy - r, cx + r, cy + r, 1.0)


def stroke(*nodes, cut0=0, cut1=0, tension=0.94):
    """Skeleton stroke. nodes: (x, y, direction, width[, tension]).

    cut0/cut1 skew the end terminals: the left edge moves forward and the
    right edge back by that many units.
    """
    left, right = [], []
    last = len(nodes) - 1

    def edge(i, side):
        x, y, d, w = nodes[i][:4]
        p = complex(x, y) + pol(d + 90 * side, w / 2)
        if i == 0:
            p += pol(d, cut0 * side)
        if i == last:
            p += pol(d, cut1 * side)
        return p

    for i, (a, b) in enumerate(zip(nodes, nodes[1:])):
        k = b[4] if len(b) > 4 else tension
        mid = hobby(complex(*a[:2]), a[2], complex(*b[:2]), b[2], k)
        for side, out in ((1, left), (-1, right)):
            p0, p1 = edge(i, side), edge(i + 1, side)
            if len(mid) == 2:
                out.append((p0, p1))
                continue
            raw = []
            for j in range(33):
                t = j / 32
                m = 1 - t
                dv = m * m * (mid[1] - mid[0]) + 2 * m * t * (mid[2] - mid[1]) + t * t * (mid[3] - mid[2])
                w = a[3] + (b[3] - a[3]) * t * t * (3 - 2 * t)
                raw.append(bez(mid, t) + side * 1j * dv / abs(dv) * w / 2)
            # blend sheared terminals in
            e0, e1 = p0 - raw[0], p1 - raw[-1]
            raw = [r + e0 * (1 - j / 32) ** 2 + e1 * (j / 32) ** 2 for j, r in enumerate(raw)]
            out.append(fit(raw, pol(a[2]), pol(b[2])))
    c = right + [(right[-1][-1], left[-1][-1])] + reverse(left) + [(left[0][0], right[0][0])]
    return [c if area(c) > 0 else reverse(c)]


def path(*nodes, tension=0.94):
    """Closed contour; node (x, y) is a corner, (x, y, d) smooth,
    (x, y, d_in, d_out) a corner between curves."""
    c = []
    for a, b in zip(nodes, nodes[1:] + nodes[:1]):
        za, zb = complex(*a[:2]), complex(*b[:2])
        ch = math.degrees(cmath.phase(zb - za))
        if len(a) == 2 and len(b) == 2:
            c.append((za, zb))
        else:
            c.append(hobby(za, a[-1] if len(a) > 2 else ch, zb, b[2] if len(b) > 2 else ch, tension))
    return [c if area(c) > 0 else reverse(c)]


# ------------------------------------------------------------ operations
def reverse(c):
    return [s[::-1] for s in c[::-1]]


def area(c):
    pts = [bez(s, i / 8) for s in c for i in range(8)] if any(len(s) == 4 for s in c) else [s[0] for s in c]
    return sum((a.conjugate() * b).imag for a, b in zip(pts, pts[1:] + pts[:1])) / 2


def xf(shape, a=1, b=0, c=0, d=1, e=0, f=0):
    """Affine map x' = ax + cy + e, y' = bx + dy + f."""
    def m(p):
        return complex(a * p.real + c * p.imag + e, b * p.real + d * p.imag + f)
    out = [[tuple(m(p) for p in s) for s in k] for k in shape]
    return [reverse(k) for k in out] if a * d - b * c < 0 else out


def move(shape, dx=0, dy=0):
    return xf(shape, e=dx, f=dy)


def scale(shape, s, dx=0, dy=0):
    return xf(shape, a=s, d=s, e=dx, f=dy)


def rot180(shape, cx, cy):
    return xf(shape, a=-1, d=-1, e=2 * cx, f=2 * cy)


def flip(shape, cx):
    return xf(shape, a=-1, e=2 * cx)


def _path(shape, k=8.0):
    p = pathops.Path()
    pen = p.getPen()
    for c in shape:
        pen.moveTo((c[0][0].real * k, c[0][0].imag * k))
        for s in c:
            q = [(z.real * k, z.imag * k) for z in s[1:]]
            (pen.lineTo if len(s) == 2 else pen.curveTo)(*q)
        pen.closePath()
    return p


def _shape(p, k=8.0):
    out, cur, start, first = [], [], None, None
    for op, pts in p.segments:
        z = [complex(x, y) / k for x, y in pts]
        if op == "moveTo":
            cur, start, first = [], z[0], z[0]
        elif op == "lineTo":
            cur.append((start, z[0]))
            start = z[0]
        elif op == "curveTo":
            cur.append((start, *z))
            start = z[-1]
        elif op == "qCurveTo":
            assert len(z) == 2, "unexpected implied quadratics"
            c, e = z
            cur.append((start, start + (c - start) * 2 / 3, e + (c - e) * 2 / 3, e))
            start = e
        elif op in ("closePath", "endPath"):
            if abs(start - first) > 1e-6:
                cur.append((start, first))
            if cur:
                out.append(cur)
    return out


def _clean(c, eps=1.2):
    """Drop slivers left behind by the boolean engine and merge
    consecutive collinear lines."""
    c = [s for s in c if seglen(s) > 1e-3]
    i = 0
    while len(c) > 2 and i < len(c):
        if seglen(c[i]) < eps:
            nxt = (i + 1) % len(c)
            c[nxt] = (c[i][0],) + c[nxt][1:]
            c.pop(i)
            continue
        i += 1
    i = 0
    while len(c) > 3 and i < len(c):
        a, b = c[i], c[(i + 1) % len(c)]
        if len(a) == 2 and len(b) == 2 and abs(cmath.phase(tan0(b) / tan0(a))) < .01:
            c[i] = (a[0], b[1])
            c.pop((i + 1) % len(c))
            continue
        i += 1
    return c


def union(*shapes):
    p = _path([c for s in shapes for c in s])
    p.simplify(fix_winding=True, keep_starting_points=False)
    return [k for k in (_clean(c) for c in _shape(p)) if len(k) > 1 and abs(area(k)) > 30]


def minus(a, *b):
    r = pathops.op(_path(union(a)), _path(union(*b)), pathops.PathOp.DIFFERENCE, fix_winding=True)
    return [k for k in (_clean(c) for c in _shape(r)) if len(k) > 1 and abs(area(k)) > 30]


def _soften(c, r, r_in):
    n = len(c)
    L = [seglen(s) for s in c]
    corner = []
    for i in range(n):  # corner at the start of segment i
        turn = cmath.phase(tan0(c[i]) / tan1(c[i - 1]))
        if abs(turn) < math.radians(9):
            corner.append((0, 0))
            continue
        rad = r if turn > 0 else r_in
        corner.append((min(rad * math.tan(min(abs(turn), 2.5) / 2), r * 1.5), turn))
    cut = []
    for i in range(n):
        d = corner[i][0]
        cut.append(min(d, L[i] * (.48 if corner[(i + 1) % n][0] else .85),
                       L[i - 1] * (.48 if corner[i - 1][0] else .85)))
    out = []
    trimmed = []
    for i, s in enumerate(c):
        a, b = cut[i], cut[(i + 1) % n]
        if b:
            s = split(s, t_at(s, L[i] - b))[0]
        if a:
            s = split(s, t_at(s, a))[1]
        trimmed.append(s)
    for i in range(n):
        if cut[i]:
            p, q = trimmed[i - 1], trimmed[i]
            z0, z1, u0, u1 = p[-1], q[0], tan1(p), tan0(q)
            th = abs(cmath.phase(u1 / u0))
            h = abs(z1 - z0) / (2 * math.sin(max(th, .05) / 2)) * 4 / 3 * math.tan(th / 4)
            out.append((z0, z0 + u0 * h, z1 - u1 * h, z1))
        out.append(trimmed[i])
    return out


def soften(shape, r=30, r_in=9):
    return [_soften(c, r, r_in) for c in shape]


def add_extrema(shape):
    out = []
    for c in shape:
        k = []
        for s in c:
            if len(s) == 2:
                k.append(s)
                continue
            ts = set()
            for f in (lambda z: z.real, lambda z: z.imag):
                a, b, cc, d = map(f, s)
                A, B, C = d - 3 * cc + 3 * b - a, 2 * (cc - 2 * b + a), b - a
                for t in np.roots([A, B, C]) if abs(A) > 1e-6 else ([-C / B] if abs(B) > 1e-6 else []):
                    if abs(complex(t).imag) < 1e-9 and .06 < complex(t).real < .94:
                        ts.add(complex(t).real)
            prev = 0
            for t in sorted(ts):
                if t - prev < .05:
                    continue
                x, s = split(s, (t - prev) / (1 - prev))
                k.append(x)
                prev = t
            k.append(s)
        out.append(k)
    return out


def bounds(shape):
    p = [bez(s, i / 32) for c in shape for s in c for i in range(33)]
    return (min(z.real for z in p), min(z.imag for z in p),
            max(z.real for z in p), max(z.imag for z in p))


def draw(shape, pen):
    """Draw with integer coordinates, skipping zero-length segments."""
    def q(z):
        return (round(z.real), round(z.imag))
    for c in shape:
        segs, cur = [], q(c[0][0])
        first = cur
        for s in c:
            pts = [q(z) for z in s[1:]]
            if pts[-1] == cur:
                continue
            segs.append(pts)
            cur = pts[-1]
        if len(segs) < 2:
            continue
        pen.moveTo(first)
        for i, pts in enumerate(segs):
            if len(pts) == 1:
                if i == len(segs) - 1 and pts[0] == first:
                    break
                pen.lineTo(*pts)
            else:
                pen.curveTo(*pts)
        pen.closePath()
