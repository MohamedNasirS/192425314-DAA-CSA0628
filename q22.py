import itertools
import math


def distance(city1, city2):
    return math.hypot(city1[0] - city2[0], city1[1] - city2[1])


def tsp(cities):
    if not cities:
        return float("inf"), []
    if len(cities) == 1:
        p = cities[0]
        return 0.0, [p, p]
    start = cities[0]
    rest = cities[1:]
    best = float("inf")
    best_path = []
    for perm in itertools.permutations(rest):
        path = [start] + list(perm) + [start]
        total = 0.0
        for i in range(len(path) - 1):
            total += distance(path[i], path[i + 1])
        if total < best:
            best = total
            best_path = path
    return best, best_path


if __name__ == "__main__":
    tests = [
        [(1, 2), (4, 5), (7, 1), (3, 6)],
        [(2, 4), (8, 1), (1, 7), (6, 3), (5, 9)],
    ]
    for idx, cities in enumerate(tests, 1):
        dist, path = tsp(cities)
        print(f"Test Case {idx}:")
        print(f"Shortest Distance: {dist}")
        print(f"Shortest Path: {path}")
