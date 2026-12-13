cart = {}

while True:
    print("\n--- Shopping Cart Menu ---")
    print("1. Add item")
    print("2. View cart")
    print("3. Checkout")
    
    choice = input("Enter your choice (1-3): ")
    
    if choice == '1':
        name = input("Enter item name: ")
        price = float(input("Enter item price (Rs): "))
        cart[name] = price
        print(f"'{name}' added to the cart.")
        
    elif choice == '2':
        if not cart:
            print("Your cart is empty.")
        else:
            print("\nItems in your cart:")
            for item, price in cart.items():
                print(f"- {item}: Rs {price:.2f}")
            print(f"Current Total: Rs {sum(cart.values()):.2f}")
            
    elif choice == '3':
        total = sum(cart.values())
        print(f"\nSubtotal: Rs {total:.2f}")
        
        if total > 5000:
            discount = total * 0.10
            total -= discount
            print(f"Discount (10%): -Rs {discount:.2f}")
            
        print(f"Final Total: Rs {total:.2f}")
        print("Thank you for shopping!")
        break
        
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")
