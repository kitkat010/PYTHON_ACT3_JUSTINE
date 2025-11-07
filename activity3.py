# Product Inventory Manager
# Lists to store products and prices
products = []
prices = []

# Function to display lists
def display_lists():
    print("----------------------------------------")
    print("Product List:", products)
    print("Price List:", prices)
    print("----------------------------------------")

# Input number of products
while True:
    try:
        num_products = int(input("Enter number of products: "))
        if num_products <= 0:
            print("Number of products must be positive. Try again.")
            continue
        break
    except ValueError:
        print("Invalid input. Please enter a number.")

# Input products and prices with validation
for i in range(num_products):
    name = input(f"Enter product {i+1} name: ").strip()
    while True:
        try:
            price = float(input(f"Enter price of {name}: "))
            if price < 0:
                print("Price cannot be negative. Try again.")
                continue
            break
        except ValueError:
            print("Invalid price. Please enter a number.")
    products.append(name)
    prices.append(price)

# Initial display
display_lists()

# Main loop
while True:
    print("Choose an action:")
    print("1 - Add a new product")
    print("2 - Remove a product")
    print("3 - Sort products by price")
    print("4 - Search for a product")
    
    choice = input("Enter your choice: ").strip()
    
    if choice == "1":
        # Add product
        name = input("Enter new product name: ").strip()
        while True:
            try:
                price = float(input(f"Enter price of {name}: "))
                if price < 0:
                    print("Price cannot be negative. Try again.")
                    continue
                break
            except ValueError:
                print("Invalid price. Please enter a number.")
        products.append(name)
        prices.append(price)
        print(f"{name} added successfully!")
        display_lists()
    
    elif choice == "2":
        # Remove product
        name = input("Enter the product name to remove: ").strip()
        if name in products:
            index = products.index(name)
            products.pop(index)
            prices.pop(index)
            print(f"{name} removed successfully!")
        else:
            print(f"Product '{name}' not found.")
        display_lists()
    
    elif choice == "3":
        # Sort by price
        print("Sort by price:")
        print("1 - Ascending")
        print("2 - Descending")
        sort_choice = input("Enter your choice: ").strip()
        if sort_choice == "1":
            # Sort ascending: combine, sort, unzip
            combined = list(zip(prices, products))
            combined.sort()
            prices, products = zip(*combined)
            prices = list(prices)
            products = list(products)
            print("Products sorted in ascending order by price!")
        elif sort_choice == "2":
            # Sort descending
            combined = list(zip(prices, products))
            combined.sort(reverse=True)
            prices, products = zip(*combined)
            prices = list(prices)
            products = list(products)
            print("Products sorted in descending order by price!")
        else:
            print("Invalid choice. No sorting performed.")
        display_lists()
    
    elif choice == "4":
        # Search product
        name = input("Enter product name to search: ").strip()
        if name in products:
            index = products.index(name)
            print("Product Found!")
            print(f"{name} - Price: {prices[index]}")
        else:
            print(f"Product '{name}' not found.")
        print("----------------------------------------")
    
    else:
        print("Invalid choice. Please select 1-4.")
        continue
    
    # Continue prompt
    cont = input("Do you want to continue? (yes/no): ").strip().lower()
    if cont != "yes":
        print("Program terminated.")
        print("Thank you for using the Product List Manager!")
        break
