import ast


def unique_elements(nums):
    seen = set()
    out = []
    for x in nums:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


if __name__ == "__main__":
    nums = ast.literal_eval(input("Enter nums list: "))
    print(unique_elements(nums))
