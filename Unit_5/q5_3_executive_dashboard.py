# Name: Sugandh Vishwakarma
# Roll Number: 11762
# Unit: Unit 5
# Question Number: 5.3 - Executive Business Analytics Dashboard

import matplotlib.pyplot as plt
import numpy as np


def main():
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    revenue = np.array([120, 135, 128, 150, 165, 172, 160, 180, 195, 210, 225, 240])
    expenses = np.array([85, 92, 90, 98, 105, 110, 108, 115, 120, 128, 135, 142])
    profit = revenue - expenses
    ad_spend = np.array([10, 12, 11, 15, 18, 20, 17, 22, 24, 26, 30, 32])

    categories = ["Electronics", "Clothing", "Furniture", "Accessories", "Home Decor"]
    category_sales = [680, 420, 350, 210, 180]

    np.random.seed(42)
    order_values = np.random.normal(loc=2500, scale=650, size=200)
    order_values = np.clip(order_values, 500, 5000)

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle("Executive Business Analytics Dashboard (2026)", fontsize=15, fontweight="bold")

    # 1. Line Plot: Monthly Revenue vs. Expenses
    axes[0, 0].plot(months, revenue, marker="o", linewidth=2, color="#2563eb", label="Revenue ($K)")
    axes[0, 0].plot(months, expenses, marker="s", linewidth=2, color="#dc2626", label="Expenses ($K)")
    axes[0, 0].set_title("Monthly Revenue vs. Expenses")
    axes[0, 0].set_xlabel("Month")
    axes[0, 0].set_ylabel("Amount ($K)")
    axes[0, 0].legend()
    axes[0, 0].grid(True, linestyle="--", alpha=0.5)

    # 2. Scatter Plot: Ad Spend vs. Profit
    axes[0, 1].scatter(ad_spend, profit, color="#16a34a", s=70, alpha=0.85, edgecolors="black")
    axes[0, 1].set_title("Advertising Spend vs. Profit")
    axes[0, 1].set_xlabel("Ad Spend ($K)")
    axes[0, 1].set_ylabel("Profit ($K)")
    axes[0, 1].grid(True, linestyle="--", alpha=0.5)

    # 3. Bar Chart: Category-Wise Sales
    bars = axes[1, 0].bar(categories, category_sales, color=["#3b82f6", "#8b5cf6", "#f59e0b", "#10b981", "#ef4444"])
    axes[1, 0].set_title("Category-Wise Sales ($K)")
    axes[1, 0].set_xlabel("Category")
    axes[1, 0].set_ylabel("Sales ($K)")
    axes[1, 0].tick_params(axis="x", rotation=15)
    for bar in bars:
        height = bar.get_height()
        axes[1, 0].text(bar.get_x() + bar.get_width() / 2, height + 10, f"{height}", ha="center", va="bottom", fontsize=9)
    axes[1, 0].grid(axis="y", linestyle="--", alpha=0.5)

    # 4. Histogram: Order Value Distribution
    axes[1, 1].hist(order_values, bins=15, color="#0ea5e9", edgecolor="black", alpha=0.8)
    axes[1, 1].set_title("Order Value Distribution")
    axes[1, 1].set_xlabel("Order Value (Rs.)")
    axes[1, 1].set_ylabel("Frequency")
    axes[1, 1].grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.savefig("dashboard.png", dpi=150)
    print("Dashboard saved successfully as dashboard.png")


if __name__ == "__main__":
    main()
