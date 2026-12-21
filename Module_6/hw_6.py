import math


def factorial_safe(n):
    if n < 0:
        return None
    return math.factorial(n)


print(factorial_safe(5))
