import ast


def selection_sort_steps(nums):
    a = nums[:]
    n = len(a)
    if n <= 1:
        print(a)
        return
    for i in range(n - 1):
        m = i
        for j in range(i + 1, n):
            if a[j] < a[m]:
                m = j
        a[i], a[m] = a[m], a[i]
        print(a)


if __name__ == "__main__":
    nums = ast.literal_eval(input())
    selection_sort_steps(nums)
