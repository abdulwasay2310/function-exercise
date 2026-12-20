def power(base, exp):
    return (exp == 0) or (base * power(base, exp - 1))

print(power(3, 4))