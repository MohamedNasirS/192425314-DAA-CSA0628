import itertools
import math

EPS = 1e-12


def euclidean_distance(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def closest_pair_bruteforce(points):
    n = len(points)
    if n < 2:
        return None, None, float("inf")
    best = float("inf")
    best_pair = (points[0], points[1])
    for i, j in itertools.combinations(range(n), 2):
        d = euclidean_distance(points[i], points[j])
        if d < best:
            best = d
            best_pair = (points[i], points[j])
    return best_pair[0], best_pair[1], best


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


def convex_hull_with_collinear_boundary(points):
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


def labels_for_points(coords, labels, hull_coords):
    out = []
    used = set()
    for p in hull_coords:
        for i, c in enumerate(coords):
            if c == p and i not in used:
                out.append(labels[i])
                used.add(i)
                break
    return out


if __name__ == "__main__":
    print(
        "Closest pair brute force time complexity: O(n^2) pairwise distance checks."
    )
    print(
        "Convex hull extreme-edge brute force time complexity: O(n^3) for checking all point pairs and scanning all other points each time; ordering uses O(h log h) sorting by angle for h hull vertices."
    )
    print(
        "Collinear boundary handling: after extreme hull vertices are found, insert all input points that lie on each hull edge segment between consecutive extreme vertices, ordered along the edge."
    )
    pts8 = [
        (10, 0),
        (11, 5),
        (5, 3),
        (9, 3.5),
        (15, 3),
        (12.5, 7),
        (6, 6.5),
        (7.5, 4.5),
    ]
    labs = ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8"]
    a, b, d = closest_pair_bruteforce(pts8)
    print(f"Sample closest pair: {a} - {b} distance: {d}")
    hull_ext = convex_hull_extreme_vertices_bruteforce(pts8)
    hull_all = convex_hull_with_collinear_boundary(pts8)
    print("Convex hull extreme vertices:", labels_for_points(pts8, labs, hull_ext))
    print(
        "Convex hull with collinear boundary points:",
        labels_for_points(pts8, labs, hull_all),
    )
