import itertools


def total_value(selected, values):
    return sum(values[i] for i in selected)


def is_feasible(selected, weights, capacity):
    return sum(weights[i] for i in selected) <= capacity


def knapsack_exhaustive(weights, values, capacity):
    n = len(weights)
    best_val = -1
    best_sel = []
    for r in range(n + 1):
        for comb in itertools.combinations(range(n), r):
            if is_feasible(comb, weights, capacity):
                v = total_value(comb, values)
                if v > best_val:
                    best_val = v
                    best_sel = list(comb)
    return best_sel, best_val


if __name__ == "__main__":
    tests = [
        ([2, 3, 1], [4, 5, 3], 4),
        ([1, 2, 3, 4], [2, 4, 6, 3], 6),
    ]
    for idx, (w, v, cap) in enumerate(tests, 1):
        sel, val = knapsack_exhaustive(w, v, cap)
        print(f"Test Case {idx}:")
        print(f"Optimal Selection: {sel}")
        print(f"Total Value: {val}")
