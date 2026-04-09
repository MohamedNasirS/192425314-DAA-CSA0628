import ast


def sort_and_find_max(nums):
    if not nums:
        return None
    arr = nums[:]
    arr.sort()
    return arr[-1]


if __name__ == "__main__":
    nums = ast.literal_eval(input("Enter nums list: "))
    print(sort_and_find_max(nums))
