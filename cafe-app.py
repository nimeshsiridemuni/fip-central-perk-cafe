# Central Perk Smart Cafe Management System

# Cafe items menu
cafe_menu = {
    1: {"name": "Espresso", "category": "Coffee", "price": 500},
    2: {"name": "Cappuccino", "category": "Coffee", "price": 750},
    3: {"name": "Latte", "category": "Coffee", "price": 800},
    4: {"name": "Americano", "category": "Coffee", "price": 500},
    5: {"name": "Mocha", "category": "Coffee", "price": 800},
    6: {"name": "Hot Chocolate", "category": "Hot Drinks", "price": 800},
    7: {"name": "Green Tea", "category": "Tea", "price": 600},
    8: {"name": "Chai Tea", "category": "Tea", "price": 700},
    9: {"name": "Chocolate Muffin", "category": "Dessert", "price": 650},
    10: {"name": "Chocolate Brownie", "category": "Dessert", "price": 550},
    11: {"name": "Cheesecake Slice", "category": "Dessert", "price": 1200},
    12: {"name": "Club Sandwich", "category": "Main", "price": 1500},
    13: {"name": "Chicken Fried Rice", "category": "Main", "price": 1800},
    14: {"name": "Carbonara", "category": "Main", "price": 1800},
    15: {"name": "Garlic Bread", "category": "Appetizers", "price": 1000},
}

# Display menu
def display_item_menu(menu):
    print("\n=== ITEM MENU ===")

    for key, item in menu.items():
        print(
            key, ".", item["name"],
            "-", item["category"],
            "- LKR", item["price"]
        )


# Item search
def search_item(menu):
    search_name = input("Enter the item name: ").lower()

    item_found = False

    for key, item in menu.items():
        if item["name"].lower() == search_name:
            print("Item found:", key, ".", item["name"], "- LKR", item["price"])
            item_found = True
            break

    if not item_found:
        print("Item not found")


# Sorting items
def sort_menu(menu):
    print("\n1. Alphabetical")
    print("2. Price High to Low")
    print("3. Price Low to High")

    choice = input("Choose option: ")

    items = list(menu.items())

    match choice:

        # Alphabetical sort
        case "1":
            for i in range(len(items)):
                for j in range(i + 1, len(items)):
                    if items[i][1]["name"].lower() > items[j][1]["name"].lower():
                        items[i], items[j] = items[j], items[i]

        # Price high to low
        case "2":
            for i in range(len(items)):
                for j in range(i + 1, len(items)):
                    if items[i][1]["price"] < items[j][1]["price"]:
                        items[i], items[j] = items[j], items[i]

        # Price low to high
        case "3":
            for i in range(len(items)):
                for j in range(i + 1, len(items)):
                    if items[i][1]["price"] > items[j][1]["price"]:
                        items[i], items[j] = items[j], items[i]

        case _:
            print("Invalid choice")
            return menu

    print("The menu has been sorted! View menu to see the changes")
    return dict(items)


# Making a customer order
def take_order(menu):
    customer_order = {}

    while True:
        item_id = input("Enter item number (or type 'done' to proceed): ")

        if item_id.lower() == "done":
            break

        if not item_id.isdigit():
            print("Invalid input")
            continue

        item_id = int(item_id)

        if item_id not in menu:
            print("Invalid item")
            continue

        item_qty = input("Enter quantity between 1 to 10: ")

        if not item_qty.isdigit():
            print("Invalid quantity")
            continue

        item_qty = int(item_qty)

        if item_qty <= 0 or item_qty > 10:
            print("Quantity must be between 1 and 10")
            continue

        if item_id in customer_order:
            customer_order[item_id] += item_qty
        else:
            customer_order[item_id] = item_qty

    return customer_order


# Calculate subtotal before final price
def calculate_subtotal(customer_order, menu):
    subtotal = 0

    for item_id, item_qty in customer_order.items():
        subtotal += menu[item_id]["price"] * item_qty

    return subtotal


# Apply discount if the bill is more than 2000 LKR
def calculate_discount(subtotal):
    if subtotal > 2000:
        return subtotal * 0.10
    return 0


# Calculate the final price after discount
def calculate_final_total(subtotal, discount):
    return subtotal - discount


# Printing the receipt
def print_receipt(order, customer_name, menu):
    print("\n=========== RECEIPT ===========\n")

    print("Customer:", customer_name)
    print()

    # Header
    print(f"{'Item':<20}{'Qty':<6}{'Price':<8}{'Total':<8}")
    print("-" * 40)

    subtotal = 0

    for item_no, qty in order.items():
        item = menu[item_no]
        price = item["price"]
        total = price * qty
        subtotal += total

        print(f"{item['name']:<20}{qty:<6}{price:<8}{total:<8}")

    print("-" * 40)

    discount = calculate_discount(subtotal)
    final_total = calculate_final_total(subtotal, discount)

    print(f"{'Subtotal:':<26}LKR {subtotal}")
    print(f"{'Discount:':<26}LKR {discount}")
    print(f"{'Final Total:':<26}LKR {final_total}")

    print("=" * 40)

    print("Thank you for your order!")


# main program function
def main():
    current_menu = dict(cafe_menu)

    while True:
        print("\n=== CAFE SYSTEM ===")
        print("1. Display Menu")
        print("2. Search Item")
        print("3. Sort Menu")
        print("4. Place Order")
        print("5. Reset Menu")
        print("6. Exit")

        choice = input("Enter choice: ")

        match choice:
            case "1":
                display_item_menu(current_menu)

            case "2":
                search_item(current_menu)

            case "3":
                current_menu = sort_menu(current_menu)

            case "4":
                display_item_menu(current_menu)
                customer_order = take_order(current_menu)

                if not customer_order:
                    print("No order placed")
                else:
                    customer_name = input("Enter customer name: ")
                    print_receipt(customer_order, customer_name, current_menu)

            case "5":
                current_menu = dict(cafe_menu)
                print("Menu reset")

            case "6":
                print("Exiting...")
                break

            case _:
                print("Invalid choice")


if __name__ == "__main__":
    main()