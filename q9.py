import ast


def binary_search(arr, key):
    l, r = 0, len(arr) - 1
    while l <= r:
        m = (l + r) // 2
        if arr[m] == key:
            return m
        if arr[m] < key:
            l = m + 1
        else:
            r = m - 1
    return -1


if __name__ == "__main__":
    x = ast.literal_eval(input("Enter nums list: "))
    key = int(input("Enter key: "))
    x.sort()
    idx = binary_search(x, key)
    if idx != -1:
        print(f"Element {key} is found at position {idx + 1}")
    else:
        print(f"Element {key} is not found")
