def print_menu():
    print("Boudreaux and Thibodeaux's Restaurant")
    print("Menu:")
    print("1. King Cake Slice: $4.95")
    print("2. Croissant: $3.95")
    print("3. Catfish Po-boy: $14.95")
    print("4. Roast Beef Po-boy: $13.95")
    print("5. Sausage Po-boy: $12.95")
    print("6. Gumbo: $5.95 ")
    print("7. Crawfish Pie: $3.65 per slice ")

def get_item_price(item_name):
        """Return the price of a menu item."""
        if item_name == "King Cake Slice":
            return 4.95
        elif item_name == "Croissant":
            return 3.95
        elif item_name == "Catfish Po-boy":
            return 14.95
        elif item_name == "Roast Beef Po-boy":
            return 13.95
        elif item_name == "Sausage Po-boy":
            return 12.95
        elif item_name == "Gumbo":
            return 5.95
        elif item_name == "Crawfish Pie":
            return 3.65
        else:
            return None

      
def get_quantity(item_name):
    """Ask for quantity and validate it using exceptions."""
    while True:
        try:
            qty = int(input(f"How many {item_name}s do you want?"))
            if qty < 1:
                raise ValueError("Quantity must be at least 1.")
            return qty
        except ValueError as e:
            print("Invalid quantity:",e)

def process_order():
    """Handles the full order loop and returns subtotal"""
    subtotal = 0

    while True:
        item = input("Enter the item you want to order:").strip().lower()

        if item == "done":
            break

        price = get_item_price(item)

        if price is None:
            print("That item is not on the menu. Try again.")
            continue

        quantity = get_quantity(item)
        item_total = price * quantity
        subtotal += item_total

        print(f"Added {quantity} {item}(s). Item total: ${item_total:.2f}\n")

    return subtotal

def calculate_total(subtotal, tax_rate=0.0945):
    """Return tax amount and final total."""
    tax = subtotal * tax_rate
    total = subtotal + tax
    return tax, total

def main():
    print_menu()
    subtotal = process_order()

    if subtotal == 0:
        print("You did not order anything.")
        return
    
    tax, total = calculate_total(subtotal)

    print("\nOrder Summary:")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Sales Tax: ${tax:.2f}")
    print(f"Total Due: ${total:.2f}")

main()
