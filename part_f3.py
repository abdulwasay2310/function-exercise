def sum_to(n):
    return (n <= 1 and n) or (n + sum_to(n - 1))
print(sum_to(10))