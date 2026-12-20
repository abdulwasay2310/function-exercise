def slab_one_cost(units):
    slab_units = min(units, 100)
    return slab_units * 10

def slab_two_cost(units):
    if units <= 100:
        return 0
    slab_units = min(units - 100, 100)
    return slab_units * 15

def slab_three_cost(units):
    if units <= 200:
        return 0
    slab_units = units - 200
    return slab_units * 20

def electricity_bill(units):
    if units < 0:
        return 0
    return slab_one_cost(units) + slab_two_cost(units) + slab_three_cost(units)

print(electricity_bill(80), electricity_bill(150), electricity_bill(250))

