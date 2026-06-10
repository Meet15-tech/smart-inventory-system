# Function to process all inventory transactions
def process_inventory(transactions):

    # Dictionary to store product name and available quantity
    inventory = {}

    # List to store invalid transactions
    invalid = []

    # List to store products whose quantity becomes zero
    out_of_stock = []


    # Loop through every transaction
    for product, operation, quantity in transactions:

        # Check if quantity is zero or negative
        if quantity <= 0:
            invalid.append((product, operation, quantity))
            continue


        # ADD operation increases product quantity
        if operation == "ADD":

            # If product already exists, increase its stock
            if product in inventory:
                inventory[product] += quantity

            # If product is new, add it to inventory
            else:
                inventory[product] = quantity


        # SELL operation decreases product quantity
        elif operation == "SELL":

            # Check if product does not exist or selling quantity is more than stock
            if product not in inventory or quantity > inventory[product]:
                invalid.append((product, operation, quantity))

            else:
                # Reduce the quantity after selling
                inventory[product] -= quantity

                # If quantity becomes zero, add it to out of stock list
                if inventory[product] == 0:
                    out_of_stock.append(product)


        # If operation is neither ADD nor SELL, it is invalid
        else:
            invalid.append((product, operation, quantity))


    # Find the product with highest available quantity
    top_product = ""

    if inventory:
        max_qty = -1

        for product in inventory:

            if inventory[product] > max_qty:
                max_qty = inventory[product]
                top_product = product


    # Calculate total quantity of all products in inventory
    total = 0

    for quantity in inventory.values():
        total += quantity


    # Display final inventory details
    print("\nInventory Details:")
    print(inventory)

    # Display products that have zero stock
    print("\nOut of Stock Products:")
    print(out_of_stock)

    # Display all invalid transactions
    print("\nInvalid Transactions:")
    print(invalid)

    # Display product with maximum quantity
    print("\nTop Product:")
    print(top_product)

    # Display total number of items available in inventory
    print("\nTotal Inventory Count:")
    print(total)


# ---------------- MAIN PROGRAM ----------------

# Empty list to store all user transactions
transactions = []

# Take total number of transactions from user
n = int(input("Enter number of transactions: "))


# Take input for each transaction
for i in range(n):

    print("\nTransaction", i + 1)

    # Input product name
    product = input("Enter product name: ")

    # Input operation and convert it into uppercase
    operation = input("Enter operation (ADD/SELL): ").upper()

    # Input quantity of product
    quantity = int(input("Enter quantity: "))

    # Store transaction as a tuple inside list
    transactions.append((product, operation, quantity))


# Call function to process and display inventory result
process_inventory(transactions)