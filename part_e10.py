def apply_twice(func, value):
  return func(func(value))


print(apply_twice(lambda n: n + 3, 10))