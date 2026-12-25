
USERNAME = "Ronak"
PASSWORD = "Ronak 18"

attempts = 3
authenticated = False

print("=" * 35)
print("       SHOPZONE LOGIN")
print("=" * 35)

while attempts > 0:
    user_input = input("Enter username: ").strip()
    pass_input = input("Enter password: ").strip()

    if user_input == USERNAME and pass_input == PASSWORD:
        print(f"\nWelcome, {USERNAME}!")
        authenticated = True
        break

    attempts -= 1
    print(f"Invalid login. Attempts left: {attempts}")

if not authenticated:
    print("Login failed. Exiting.")
    raise SystemExit

products = {
    201: {"name": "Smart Watch", "price": 1200},
    202: {"name": "Keyboard", "price": 700},
    203: {"name": "Mouse", "price": 350},
    204: {"name": "Speaker", "price": 900},
    205: {"name": "USB Cable", "price": 150},
}

cart = []
history = []

while True:
    print("\n" + "=" * 35)
    print("        SHOPZONE ONLINE")
    print("=" * 35)
    print("1. Display Products")
    print("2. Add Product to Cart")
    print("3. Place Order")
    print("4. Display Cart")
    print("5. Order History")
    print("6. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        print("\nAVAILABLE PRODUCTS")
        print("-" * 35)

        for pid, item in products.items():
            print(
                pid, "-", item["name"],
                "- Rs.", item["price"]
            )

    elif choice == "2":
        pid = input("Enter Product ID: ").strip()

        if pid.isdigit() and int(pid) in products:
            pid = int(pid)
            cart.append(pid)
            print(products[pid]["name"], "added successfully!")
        else:
            print("Invalid Product ID.")

    elif choice == "3":
        if not cart:
            print("\nYour cart is empty.")
        else:
            total = 0

            print("\n       ORDER DETAILS")
            print("-" * 35)

            for pid in cart:
                item = products[pid]
                print(
                    pid, "-", item["name"],
                    "- Rs.", item["price"]
                )
                total += item["price"]

            print("-" * 35)
            print("Grand Total: Rs.", total)

            confirm = input(
                "Confirm order? (yes/no): "
            ).strip().lower()

            if confirm == "yes":
                history.extend(cart)
                cart.clear()
                print("Order placed successfully!")
                print("Thank you for shopping!")
            else:
                print("Order cancelled.")

    elif choice == "4":
        print("\n       YOUR SHOPPING CART")
        print("-" * 35)

        total = 0

        if not cart:
            print("Your cart is empty.")
        else:
            for pid in cart:
                item = products[pid]
                print(
                    pid, "-", item["name"],
                    "- Rs.", item["price"]
                )
                total += item["price"]

            print("-" * 35)
            print("Cart Total: Rs.", total)

    elif choice == "5":
        print("\n       ORDER HISTORY")
        print("-" * 35)

        total = 0

        if not history:
            print("No orders placed yet.")
        else:
            for pid in history:
                item = products[pid]
                print(
                    pid, "-", item["name"],
                    "- Rs.", item["price"]
                )
                total += item["price"]

            print("-" * 35)
            print("Total Purchased: Rs.", total)

    elif choice == "6":
        print("\nThank you for visiting ShopZone!")
        print("Have a great day!")
        break

    else:
        print("Invalid choice. Please try again.")
