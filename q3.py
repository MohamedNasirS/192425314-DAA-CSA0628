import ast


def sum_counts(nums):
    n = len(nums)
    total = 0
    for i in range(n):
        seen = set()
        distinct = 0
        for j in range(i, n):
            if nums[j] not in seen:
                seen.add(nums[j])
                distinct += 1
            total += distinct * distinct
    return total


if __name__ == "__main__":
    nums = ast.literal_eval(input("Enter nums list: "))
    print(sum_counts(nums))
