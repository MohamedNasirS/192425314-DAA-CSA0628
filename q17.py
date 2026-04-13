def str_str(haystack, needle):
    if not needle:
        return 0
    nh = len(haystack)
    nn = len(needle)
    for i in range(nh - nn + 1):
        if haystack[i : i + nn] == needle:
            return i
    return -1


if __name__ == "__main__":
    haystack = input()
    needle = input()
    print(str_str(haystack, needle))
