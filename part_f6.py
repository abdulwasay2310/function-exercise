def digit_sum(n):
    return (n < 10 and n) or (n % 10 + digit_sum(n // 10))

print(digit_sum(4567))