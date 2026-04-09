import ast


def max_in_array(nums):
    if not nums:
        return None
    m = nums[0]
    for x in nums[1:]:
        if x > m:
            m = x
    return m


if __name__ == "__main__":
    nums = ast.literal_eval(input("Enter nums list: "))
    print(max_in_array(nums))
