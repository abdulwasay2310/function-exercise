def price_after_discount(price, discount=10):
    return price - (price * discount / 100)

print(price_after_discount(2000), price_after_discount(2000, 25))