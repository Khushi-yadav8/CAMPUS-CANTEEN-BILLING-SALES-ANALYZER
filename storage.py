# storage.py - Unit 3: JSON & CSV File Handling
import json
import csv
import os
from models import MenuItem, ComboItem

MENU_FILE = "menu.json"
ORDERS_FILE = "sales_orders.csv"


def load_menu() -> dict:
    """Loads menu items from JSON into a dictionary {item_id: MenuItem/ComboItem}."""
    if not os.path.exists(MENU_FILE):
        return {}
    with open(MENU_FILE, "r", encoding="utf-8") as f:
        raw_list = json.load(f)

    menu_dict = {}
    for entry in raw_list:
        if entry.get("is_combo", False):
            obj = ComboItem(
                entry["item_id"], entry["name"], entry["category"],
                entry["base_price"], entry["stock"], entry.get("discount_pct", 10.0)
            )
        else:
            obj = MenuItem(
                entry["item_id"], entry["name"], entry["category"],
                entry["base_price"], entry["stock"]
            )
        menu_dict[obj.item_id] = obj
    return menu_dict


def save_menu(menu_dict: dict):
    """Saves updated menu stock and items back to JSON."""
    data = [item.to_dict() for item in menu_dict.values()]
    with open(MENU_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def append_order_to_csv(order, line_items: list):
    """Appends each sold line item to sales_orders.csv."""
    file_exists = os.path.exists(ORDERS_FILE)
    with open(ORDERS_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow([
                "order_id", "timestamp", "customer_name",
                "item_id", "item_name", "category", "quantity", "total_price"
            ])
        for item_id, name, category, qty, amt in line_items:
            writer.writerow([
                order.order_id, order.timestamp, order.customer_name,
                item_id, name, category, qty, amt
            ])
