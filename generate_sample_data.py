# generate_sample_data.py - Generates initial menu.json & 65 sample CSV records
import csv
import random
from datetime import datetime, timedelta
from models import MenuItem, ComboItem
from storage import save_menu, ORDERS_FILE


def seed_data():
    items = [
        MenuItem("M101", "Masala Dosa", "South Indian", 60.0, 120),
        MenuItem("M102", "Idli Sambar (2 pcs)", "South Indian", 40.0, 150),
        MenuItem("M103", "Veg Sandwich", "Snacks", 45.0, 100),
        MenuItem("M104", "Samosa (2 pcs)", "Snacks", 30.0, 200),
        MenuItem("M105", "Cold Coffee", "Beverages", 55.0, 110),
        MenuItem("M106", "Masala Chai", "Beverages", 20.0, 250),
        MenuItem("M107", "Chole Bhature", "North Indian", 75.0, 90),
        MenuItem("M108", "Paneer Roll", "North Indian", 65.0, 100),
        ComboItem("C201", "Dosa + Chai Combo", "Combos", 80.0, 80, discount_pct=10.0),
        ComboItem("C202", "Samosa + Coffee Combo", "Combos", 85.0, 80, discount_pct=12.0),
    ]
    menu_dict = {item.item_id: item for item in items}
    save_menu(menu_dict)

    customers = ["Deepika", "Aarav", "Riya", "Kabir", "Ananya", "Rohan", "Sneha", "Vikram"]
    base_date = datetime(2026, 11, 25, 8, 30)

    with open(ORDERS_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "order_id", "timestamp", "customer_name",
            "item_id", "item_name", "category", "quantity", "total_price"
        ])

        for i in range(1, 66):
            order_id = f"ORD{1000 + i}"
            day_offset = random.randint(0, 9)
            # Peak canteen hours around 10 AM - 2 PM
            hour = random.choice([9, 10, 11, 12, 12, 13, 13, 14, 16, 17])
            minute = random.randint(0, 59)
            ts = (base_date + timedelta(days=day_offset)).replace(hour=hour, minute=minute)
            ts_str = ts.strftime("%Y-%m-%d %H:%M")

            chosen_item = random.choice(items)
            qty = random.randint(1, 4)
            total_price = chosen_item.calculate_price(qty)
            cust = random.choice(customers)

            writer.writerow([
                order_id, ts_str, cust,
                chosen_item.item_id, chosen_item.name, chosen_item.category,
                qty, total_price
            ])

        # Add 2 intentional duplicate/dirty rows so Unit 4 Pandas cleaning is demonstrated
        writer.writerow(["ORD1001", "2026-11-25 12:15", "Deepika", "M104", "Samosa (2 pcs)", "Snacks", 2, 60.0])
        writer.writerow(["ORD1001", "2026-11-25 12:15", "Deepika", "M104", "Samosa (2 pcs)", "Snacks", 2, 60.0])

    print("Generated menu.json (10 items) and sales_orders.csv (67 records) successfully!")


if __name__ == "__main__":
    seed_data()
