portfolio = {}

while True:
    print("\n--- Stock Portfolio Tracker ---")
    print("1. Add Stock")
    print("2. View Portfolio")
    print("3. Calculate Total Investment")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        stock = input("Enter stock name: ")
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price per share: "))
        portfolio[stock] = {"quantity": quantity, "price": price}
        print("Stock added successfully!")

    elif choice == "2":
        if not portfolio:
            print("Portfolio is empty.")
        else:
            print("\nYour Portfolio:")
            for stock, details in portfolio.items():
                print(
                    f"{stock} - Quantity: {details['quantity']}, "
                    f"Price: ₹{details['price']}"
                )

    elif choice == "3":
        total = 0
        for details in portfolio.values():
            total += details["quantity"] * details["price"]
        print(f"Total Investment Value: ₹{total}")

    elif choice == "4":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Try again.")