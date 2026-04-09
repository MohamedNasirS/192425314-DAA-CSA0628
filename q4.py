from collections import defaultdict
from math import gcd
import ast


def count_pairs(nums, k):
    pos = defaultdict(list)
    ans = 0
    for j, v in enumerate(nums):
        g_j = gcd(j, k)
        need = k // g_j
        for i in pos[v]:
            if i % need == 0:
                ans += 1
        pos[v].append(j)
    return ans


if __name__ == "__main__":
    nums = ast.literal_eval(input("Enter nums list: "))
    k = int(input("Enter k: "))
    print(count_pairs(nums, k))
