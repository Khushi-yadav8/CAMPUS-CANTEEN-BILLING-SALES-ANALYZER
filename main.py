# main.py - Unit 1: Menu-Driven Main Loop, Type Casting & Input Validation
from datetime import datetime
from models import Order, Bill, InvalidQuantityError
from storage import load_menu, save_menu, append_order_to_csv
from analysis import run_full_analytics, get_best_sellers_and_categories
import pandas as pd


def display_menu(menu_dict: dict):
    print("\n" + "=" * 62)
    print(f"{'ID':<6} {'Item Name':<24} {'Category':<14} {'Price (Rs)':>10} {'Stock':>6}")
    print("=" * 62)
    # Lambda sorting by Item ID
    for item in sorted(menu_dict.values(), key=lambda x: x.item_id):
        tag = " [10% OFF]" if getattr(item, "discount_pct", 0) > 0 else ""
        print(f"{item.item_id:<6} {item.name + tag:<24} {item.category:<14} {item.price:>10.2f} {item.stock:>6}")
    print("=" * 62)


def take_new_order(menu_dict: dict):
    customer = input("Enter Customer Name: ").strip()
    if not customer:
        print("Customer name cannot be empty.")
        return

    order_id = f"ORD{datetime.now().strftime('%H%M%S')}"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    order = Order(order_id, customer, timestamp)

    while True:
        display_menu(menu_dict)
        choice = input("Enter Item ID to add (or 'DONE' to generate bill, 'CANCEL' to abort): ").strip().upper()
        if choice == "CANCEL":
            print("Order cancelled.")
            return
        if choice == "DONE":
            if not order.cart:
                print("Cart is empty! Add at least one item.")
                continue
            break
        if choice not in menu_dict:
            print("Invalid Item ID. Please try again.")
            continue

        try:
            qty = int(input(f"Enter quantity for {menu_dict[choice].name}: "))
            order.add_item(menu_dict[choice], qty)
            print(f"Added {qty} x {menu_dict[choice].name} to cart.")
        except ValueError:
            print("Invalid input! Please enter a whole number for quantity.")
        except InvalidQuantityError as e:
            print(f"Stock Error: {e}")

    # Generate Bill, Save to CSV, Update JSON Stock
    bill = Bill(order, menu_dict)
    receipt_text, _, _, _ = bill.generate_receipt()
    print(receipt_text)
    append_order_to_csv(order, bill.get_line_items())
    save_menu(menu_dict)
    print("Order saved to sales_orders.csv and menu stock updated!")


def show_best_sellers():
    df = pd.read_csv("sales_orders.csv").drop_duplicates()
    sellers, _ = get_best_sellers_and_categories(df)
    print("\n--- TOP 5 BEST-SELLING ITEMS ---")
    for rank, (name, qty) in enumerate(sellers[:5], start=1):
        print(f"{rank}. {name:<24} -> {qty} units sold")


def main():
    menu_dict = load_menu()
    if not menu_dict:
        print("menu.json not found! Run generate_sample_data.py first.")
        return

    while True:
        print("\n=== CAMPUS CANTEEN BILLING & SALES ANALYZER ===")
        print("1. View Canteen Menu")
        print("2. Create New Customer Order & Generate Bill")
        print("3. View Top Best-Selling Items")
        print("4. Run Full Data Analytics & Generate 3 Charts")
        print("5. Exit")

        option = input("Select an option (1-5): ").strip()
        if option == "1":
            display_menu(menu_dict)
        elif option == "2":
            take_new_order(menu_dict)
        elif option == "3":
            show_best_sellers()
        elif option == "4":
            run_full_analytics()
        elif option == "5":
            print("Exiting Canteen System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
