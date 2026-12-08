# Campus Canteen Billing & Sales Analyzer

A Python-based, menu-driven canteen billing system. The program allows
users to view the canteen menu, create customer orders, generate bills,
save sales records, view best-selling items, and run sales analytics.

## Features

-   **View menu:** Displays item ID, name, category, price, and
    available stock.
-   **Create customer orders:** Accepts a customer name and lets the
    user add menu items by ID.
-   **Input validation:** Checks that the customer name is not empty,
    the item ID is valid, and the quantity is a whole number. It also
    handles invalid quantities and stock-related errors.
-   **Generate bills:** Creates and displays a receipt for a completed
    order.
-   **Save sales:** Appends order details to `sales_orders.csv` and
    saves updated menu stock.
-   **Best-selling items:** Displays up to five top-selling items using
    the saved sales data.
-   **Sales analytics:** Runs the project's analytics module to generate
    three charts.

## Requirements

-   Python 3
-   pandas

Install pandas with:

``` bash
python -m pip install pandas
```

The application also imports project-specific modules:

-   `models.py` --- provides `Order`, `Bill`, and
    `InvalidQuantityError`.
-   `storage.py` --- provides menu loading/saving and CSV order storage.
-   `analysis.py` --- provides best-seller/category calculations and
    full analytics.

These modules must be present in the project directory for the
application to run.

## Project Files

The main program expects the following supporting files or modules:

``` text
project-folder/
├── main.py
├── models.py
├── storage.py
├── analysis.py
├── menu.json
└── sales_orders.csv
```

`menu.json` is loaded when the application starts. If it is missing or
contains no menu data, the program displays a message instructing you to
run `generate_sample_data.py` first. The sales CSV is used by the
best-sellers feature and is populated when orders are saved.

> Note: The exact contents and setup of the supporting modules and data
> files are not shown in `main.py`; the list above describes the
> dependencies referenced by the main program.

## How to Run

1.  Place `main.py` and all required supporting modules in the same
    project folder.

2.  Install the required dependency:

    ``` bash
    python -m pip install pandas
    ```

3.  Make sure the menu data has been created. If `menu.json` is not
    available, run the project's `generate_sample_data.py` script if
    provided:

    ``` bash
    python generate_sample_data.py
    ```

4.  Start the application:

    ``` bash
    python main.py
    ```

## Menu Options

When the program starts, it displays these options:

  Option   Action
  -------- ---------------------------------------------
  1        View Canteen Menu
  2        Create New Customer Order & Generate Bill
  3        View Top Best-Selling Items
  4        Run Full Data Analytics & Generate 3 Charts
  5        Exit

## Order Workflow

1.  Enter the customer's name.
2.  Enter an item ID from the displayed menu.
3.  Enter the required quantity.
4.  Add more items, or enter `DONE` to generate the bill.
5.  Enter `CANCEL` to abort the order.
6.  After a successful order, the receipt is displayed, the order is
    appended to `sales_orders.csv`, and the updated menu stock is saved.

## Error Handling

The main program handles: - Empty customer names - Invalid menu item
IDs - Non-integer quantity input - Quantity or stock errors raised by
`InvalidQuantityError` - Empty carts when the user attempts to finish an
order

## Technologies Used

-   **Python** --- application logic and menu-driven interaction
-   **pandas** --- reading and processing sales data
-   **CSV** --- storing order records
-   **JSON** --- menu data storage (through the storage module)

## Author

Add your name and course details here.
