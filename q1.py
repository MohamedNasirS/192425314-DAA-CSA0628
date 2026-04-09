import ast


def first_palindrome(words):
    for w in words:
        if w == w[::-1]:
            return w
    return ""


if __name__ == "__main__":
    words = ast.literal_eval(input("Enter words list: "))
    print(first_palindrome(words))
