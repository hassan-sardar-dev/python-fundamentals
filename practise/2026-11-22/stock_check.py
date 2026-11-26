# Each tuple is (name, price, quantity). Unpack each tuple in the loop, then: print the items that are out of stock (quantity 0) print the items with low stock (1 to 4) print the total stock value (price × quantity, added up) Expected: out of stock Mouse · low stock Laptop, Monitor · total 600000
products = [("Laptop", 150000, 3),
             ("Mouse", 2500, 0),
               ("Keyboard", 5000, 12), 
               ("Monitor", 45000, 2)]

for i in products:
    name, price, quantity = i
    if quantity == 0:
        print(f"{name} is out of stock.")
    elif 1 <= quantity <= 4:
        print(f"{name} has low stock.")
    total_stock_value = sum(price * quantity for _, price, quantity in products)