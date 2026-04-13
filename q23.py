import itertools


def total_cost(assignment, cost_matrix):
    s = 0
    for worker, task in enumerate(assignment):
        s += cost_matrix[worker][task]
    return s


def assignment_problem(cost_matrix):
    n = len(cost_matrix)
    if n == 0:
        return [], 0
    best = float("inf")
    best_perm = None
    for perm in itertools.permutations(range(n)):
        c = total_cost(perm, cost_matrix)
        if c < best:
            best = c
            best_perm = perm
    pairs = [(i + 1, best_perm[i] + 1) for i in range(n)]
    return pairs, int(best)


if __name__ == "__main__":
    tests = [
        [[3, 10, 7], [8, 5, 12], [4, 6, 9]],
        [[15, 9, 4], [8, 7, 18], [6, 12, 11]],
    ]
    for idx, mat in enumerate(tests, 1):
        pairs, cost = assignment_problem(mat)
        print(f"Test Case {idx}:")
        print(
            "Optimal Assignment: ["
            + ", ".join([f"(worker {w}, task {t})" for w, t in pairs])
            + "]"
        )
        print(f"Total Cost: {cost}")
