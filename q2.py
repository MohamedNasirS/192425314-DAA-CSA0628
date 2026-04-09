import ast


def find_intersection_values(nums1, nums2):
    s1 = set(nums1)
    s2 = set(nums2)
    answer1 = sum(1 for x in nums1 if x in s2)
    answer2 = sum(1 for x in nums2 if x in s1)
    return [answer1, answer2]


if __name__ == "__main__":
    nums1 = ast.literal_eval(input("Enter nums1 list: "))
    nums2 = ast.literal_eval(input("Enter nums2 list: "))
    print(find_intersection_values(nums1, nums2))
