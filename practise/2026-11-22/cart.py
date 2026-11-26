press_num = int(input("Enter 1 for add item , 2 for view cart , 3 for checkout "))
while True:
    if press_num == 1:
        item = input("Enter the item you want to add to the cart: ")
        quantity = int(input("Enter the quantity: "))
        price = int(input("Enter the price of the item: "))
        cart_items = item, quantity, price  # Assuming cart_items is a list or dictionary to store the items in the cart
        # Add item and quantity to the cart (you can implement this part)
        print(f"{quantity} of {item} added to the cart.")
    elif press_num == 2:
        # View cart items (you can implement this part)
        print("Viewing cart items...")
        print(f"Cart items: {item}, {quantity}")  # Assuming cart_items is a list or dictionary containing the items in the cart
    elif press_num == 3:
        # Checkout process (you can implement this part)

        print("Proceeding to checkout...")
        print(f"Total amount: {quantity * pr}")  # Assuming you have a way to calculate the total amount
        break
    else:
        print("Invalid option. Please try again.")
    
    press_num = int(input("Enter 1 for add item , 2 for view cart , 3 for checkout "))