import ast
import itertools
import math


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


if __name__ == "__main__":
    pts = ast.literal_eval(input())
    a, b, d = closest_pair_bruteforce(pts)
    if a is None:
        print("Closest pair: None Minimum distance: inf")
    else:
        print(f"Closest pair: {a} - {b} Minimum distance: {d}")
