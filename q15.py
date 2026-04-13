import ast


def find_kth_positive(arr, k):
    lo = 0
    hi = len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] - mid - 1 < k:
            lo = mid + 1
        else:
            hi = mid
    return lo + k


if __name__ == "__main__":
    arr = ast.literal_eval(input())
    k = int(input())
    print(find_kth_positive(arr, k))
