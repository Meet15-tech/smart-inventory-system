def process_inventory(transactions):

    inventory = {}
    out_of_stock = []
    invalid_transactions = []

    # Process each transaction
    for product, operation, quantity in transactions:

        # Invalid quantity
        if quantity <= 0:
            invalid_transactions.append((product, operation, quantity))

        # Add quantity to inventory
        elif operation == "ADD":
            inventory[product] = inventory.get(product, 0) + quantity

            # If product was out of stock and new stock is added
            if product in out_of_stock:
                out_of_stock.remove(product)

        # Sell product from inventory
        elif operation == "SELL":

            # Invalid if product does not exist or stock is insufficient
            if product not in inventory or quantity > inventory[product]:
                invalid_transactions.append((product, operation, quantity))

            else:
                inventory[product] -= quantity

                # Add to out of stock list if quantity becomes zero
                if inventory[product] == 0:
                    out_of_stock.append(product)

        # Invalid operation
        else:
            invalid_transactions.append((product, operation, quantity))


    # Find product with maximum quantity
    if inventory:
        top_product = max(inventory, key=inventory.get)
        top_quantity = inventory[top_product]
    else:
        top_product = None
        top_quantity = 0


    # Calculate total quantity of all products
    total_inventory = sum(inventory.values())


    # Display results
    print("\n------ Inventory Details ------")
    print(inventory)

    print("\n------ Out of Stock Products ------")
    print(out_of_stock)

    print("\n------ Invalid Transactions ------")
    print(invalid_transactions)

    print("\n------ Top Product ------")
    print(top_product, ":", top_quantity)

    print("\n------ Total Inventory Count ------")
    print(total_inventory)


# ---------------- Main Program ----------------

transactions = []

# Number of transactions
n = int(input("Enter number of transactions: "))

for i in range(n):

    print("\nTransaction", i + 1)

    # Take product name and make it consistent
    product = input("Enter product name: ").strip().lower()

    # Convert operation into uppercase
    operation = input("Enter operation (ADD/SELL): ").strip().upper()

    # Take quantity
    quantity = int(input("Enter quantity: "))

    # Store transaction as tuple
    transactions.append((product, operation, quantity))


# Process inventory transactions
process_inventory(transactions)