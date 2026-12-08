# analysis.py - Unit 2 (Recursion, Sets, Tuples, Frequency Count, Lambda) & Unit 4 (Pandas, NumPy, 3 Charts)
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from storage import ORDERS_FILE


def recursive_revenue_sum(amounts: list) -> float:
    """Unit 2: Recursive function to compute total revenue from a list of prices."""
    if not amounts:
        return 0.0
    return round(amounts[0] + recursive_revenue_sum(amounts[1:]), 2)


def get_best_sellers_and_categories(df: pd.DataFrame) -> tuple:
    """Unit 2: Uses dictionary frequency counting, sets, tuples, and lambda sorting."""
    freq_dict = {}
    unique_categories = set()  # Set of distinct menu categories

    for _, row in df.iterrows():
        name = row["item_name"]
        qty = int(row["quantity"])
        freq_dict[name] = freq_dict.get(name, 0) + qty
        unique_categories.add(row["category"])

    # Sort best-sellers using a lambda key (highest units sold first)
    sorted_sellers = sorted(freq_dict.items(), key=lambda pair: pair[1], reverse=True)
    return sorted_sellers, unique_categories


def run_full_analytics():
    """Unit 4: Cleans CSV data with Pandas, computes NumPy stats, saves 3 charts & insights.txt."""
    df = pd.read_csv(ORDERS_FILE)
    raw_count = len(df)

    # 1. Data Cleaning (drop exact duplicates and missing values)
    df.drop_duplicates(inplace=True)
    df.dropna(inplace=True)
    df["quantity"] = df["quantity"].astype(int)
    df["total_price"] = df["total_price"].astype(float)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["date"] = df["timestamp"].dt.date
    df["hour"] = df["timestamp"].dt.hour

    # 2. Unit 2 Recursion & Frequency Pattern
    total_rev_recursive = recursive_revenue_sum(df["total_price"].tolist())
    sorted_sellers, categories_set = get_best_sellers_and_categories(df)

    # 3. Unit 4 NumPy Statistics
    prices_arr = df["total_price"].to_numpy()
    mean_order = np.mean(prices_arr)
    median_order = np.median(prices_arr)
    std_order = np.std(prices_arr)

    # 4. Pandas Filtering & Grouping
    daily_rev = df.groupby("date")["total_price"].sum().reset_index()
    cat_rev = df.groupby("category")["total_price"].sum()
    hourly_orders = df.groupby("hour")["order_id"].count().reset_index()
    peak_hour = int(hourly_orders.loc[hourly_orders["order_id"].idxmax(), "hour"])

    # High-value orders filter (> Rs. 150)
    high_value_df = df[df["total_price"] > 150]

    sns.set_theme(style="whitegrid")

    # CHART 1: Daily Revenue Line Chart
    plt.figure(figsize=(8, 4.5))
    plt.plot(daily_rev["date"].astype(str), daily_rev["total_price"], marker="o", color="#2563eb", linewidth=2)
    plt.title("Daily Canteen Revenue Trend")
    plt.xlabel("Date")
    plt.ylabel("Revenue (Rs.)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("chart1_daily_revenue.png")
    plt.close()

    # CHART 2: Revenue Share by Category (Pie Chart)
    plt.figure(figsize=(6.5, 6.5))
    plt.pie(cat_rev.values, labels=cat_rev.index, autopct="%1.1f%%", startangle=140, colors=sns.color_palette("pastel"))
    plt.title("Sales Revenue Share by Food Category")
    plt.tight_layout()
    plt.savefig("chart2_category_pie.png")
    plt.close()

    # CHART 3: Peak-Hour Order Volume (Seaborn Bar Chart)
    plt.figure(figsize=(8, 4.5))
    sns.barplot(data=hourly_orders, x="hour", y="order_id", hue="hour", palette="viridis", legend=False)
    plt.title("Peak-Hour Canteen Traffic (Orders per Hour)")
    plt.xlabel("Hour of Day (24-Hour Format)")
    plt.ylabel("Number of Orders")
    plt.tight_layout()
    plt.savefig("chart3_peak_hours.png")
    plt.close()

    # 5. Write Short Insights Summary to Text File
    top_item, top_qty = sorted_sellers[0]
    insights_text = (
        "CANTEEN BILLING & SALES ANALYTICS SUMMARY\n"
        "==========================================\n"
        f"Records Processed       : {len(df)} clean rows (removed {raw_count - len(df)} duplicates)\n"
        f"Active Food Categories  : {', '.join(sorted(categories_set))}\n"
        f"Total Revenue (Recursive): Rs. {total_rev_recursive:.2f}\n"
        f"Mean Order Value (NumPy): Rs. {mean_order:.2f} | Median: Rs. {median_order:.2f} | Std Dev: Rs. {std_order:.2f}\n"
        f"Best-Selling Item       : {top_item} ({top_qty} units sold)\n"
        f"Peak Operating Hour     : {peak_hour}:00 hrs\n"
        f"High-Value Orders (>150): {len(high_value_df)} orders\n"
        "Charts Saved            : chart1_daily_revenue.png, chart2_category_pie.png, chart3_peak_hours.png\n"
    )
    with open("sales_insights.txt", "w", encoding="utf-8") as f:
        f.write(insights_text)

    print("\n" + insights_text)
