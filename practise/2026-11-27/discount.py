price = 2000
discount = lambda x: x * 0.1 - price
final = price - discount(price)

print(final - price)
