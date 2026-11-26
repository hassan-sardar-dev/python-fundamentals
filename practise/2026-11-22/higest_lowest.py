prices = [450, 1200, 300, 980, 75]
max = prices[0]
for i in prices:
    if i > max:
        max = i
print(f"Maximum price: {max}")

min = prices[0]  
for i in prices:
    if i < min:
     min = i 
print(f"Minimum price: {min}")