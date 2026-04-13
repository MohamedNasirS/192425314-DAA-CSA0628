import ast
import math

EPS = 1e-12


def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def on_segment(a, b, p):
    if abs(cross(a, b, p)) > EPS:
        return False
    return (
        min(a[0], b[0]) - EPS <= p[0] <= max(a[0], b[0]) + EPS
        and min(a[1], b[1]) - EPS <= p[1] <= max(a[1], b[1]) + EPS
    )


def is_hull_edge(pts, i, j):
    a = pts[i]
    b = pts[j]
    pos = 0
    neg = 0
    for k in range(len(pts)):
        if k == i or k == j:
            continue
        c = cross(a, b, pts[k])
        if c > EPS:
            pos += 1
        elif c < -EPS:
            neg += 1
        else:
            if not on_segment(a, b, pts[k]):
                return False
    if pos > 0 and neg > 0:
        return False
    return True


def convex_hull_extreme_vertices_bruteforce(pts):
    n = len(pts)
    if n <= 1:
        return pts[:]
    verts = set()
    for i in range(n):
        for j in range(i + 1, n):
            if is_hull_edge(pts, i, j):
                verts.add(i)
                verts.add(j)
    v = list(verts)
    cx = sum(pts[i][0] for i in v) / len(v)
    cy = sum(pts[i][1] for i in v) / len(v)
    v.sort(key=lambda i: math.atan2(pts[i][1] - cy, pts[i][0] - cx))
    return [pts[i] for i in v]


def euclidean_distance(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def convex_hull_bruteforce(points):
    h = convex_hull_extreme_vertices_bruteforce(points)
    if len(h) <= 2:
        return h
    out = []
    m = len(h)
    for i in range(m):
        a = h[i]
        b = h[(i + 1) % m]
        if not out or out[-1] != a:
            out.append(a)
        mid = [
            p
            for p in points
            if p != a and p != b and on_segment(a, b, p)
        ]
        mid.sort(key=lambda p: euclidean_distance(a, p))
        out.extend(mid)
    return out


if __name__ == "__main__":
    pts = ast.literal_eval(input())
    print(convex_hull_bruteforce(pts))
