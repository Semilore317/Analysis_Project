# QUESTION NINE

def generate_fibonacci(n: int) -> list:
    # generate the first n fibonacci numbers
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]

    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i - 1] + fib[i - 2])

    return fib


def sum_fibonacci(n: int) -> int:
    return sum(generate_fibonacci(50))