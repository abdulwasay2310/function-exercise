def make_profile(name, age, city="Bahawalpur"):
    return f"{name}, {age}, {city}"

print(make_profile("Ali", 21))
print(make_profile(age=19, name="Hira", city="Multan"))

