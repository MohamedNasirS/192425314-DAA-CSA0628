import ast


def string_matching(words):
    n = len(words)
    out = []
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            if words[i] in words[j]:
                out.append(words[i])
                break
    return out


if __name__ == "__main__":
    words = ast.literal_eval(input())
    print(string_matching(words))
