def factorial_rec(n):
    if n < 0:
        return None
    if n == 0:
        return 1
    return n * factorial_rec(n - 1)


print(factorial_rec(5))
