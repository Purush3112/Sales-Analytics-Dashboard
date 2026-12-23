
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load cleaned dataset
df = pd.read_csv("data/cleaned_sales.csv")

# 2. Calculate business KPIs
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_quantity = df["Quantity"].sum()

profit_margin = (total_profit / total_sales) * 100
average_order = total_sales / total_orders

print("========== BUSINESS KPIs ==========")

print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Total Quantity:", total_quantity)
print("Profit Margin:", round(profit_margin, 2), "%")
print("Average Order Value:", round(average_order, 2))


# 3. Sales by Category
print("\n========== SALES BY CATEGORY ==========")

category_sales = df.groupby("Category")["Sales"].sum()

print(category_sales)


# 4. Profit by Category
print("\n========== PROFIT BY CATEGORY ==========")

category_profit = df.groupby("Category")["Profit"].sum()

print(category_profit)


# 5. Sort Categories by Sales
print("\n========== HIGHEST SALES CATEGORIES ==========")

print(category_sales.sort_values(ascending=False))

# 6. Regional Sales Analysis

print("\n========== SALES BY REGION ==========")

region_sales = df.groupby("Region")["Sales"].sum()

print(region_sales)

# 7. Sort regions by sales

print("\n========== TOP PERFORMING REGIONS ==========")

print(region_sales.sort_values(ascending=False))


import matplotlib.pyplot as plt


import matplotlib.pyplot as plt

# 8. Visualize Regional Sales

plt.figure(figsize=(8, 5))

region_sales.sort_values(ascending=False).plot(
    kind="bar", color="skyblue"
)

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()


# 9. Visualize Sales by Category

plt.figure(figsize=(8, 5))

category_sales.sort_values(ascending=False).plot(
    kind="bar", color="orange"
)

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()


# 10. Visualize Profit by Category

plt.figure(figsize=(8, 5))

category_profit.sort_values(ascending=False).plot(
    kind="bar", color="green"
)

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)

plt.tight_layout()

# 11. Profit by Region

region_profit = df.groupby("Region")["Profit"].sum()

print("\n========== PROFIT BY REGION ==========")

print(region_profit.sort_values(ascending=False))


# 11. Profit by Region

region_profit = df.groupby("Region")["Profit"].sum()

print("\n========== PROFIT BY REGION ==========")

print(region_profit.sort_values(ascending=False))


# 12. Monthly Sales Analysis

df["Order Date"] = pd.to_datetime(df["Order Date"])

df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

print("\n========== MONTHLY SALES ==========")
print(monthly_sales)

# 13. Visualize Monthly Sales

plt.figure(figsize=(12, 5))

monthly_sales.plot(
    kind="line",
    marker="o",
    color="purple"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.grid(True)
plt.tight_layout()



# 14. Discount Analysis

print("\n========== DISCOUNT ANALYSIS ==========")

discount_analysis = df.groupby("Category").agg({
    "Discount": "mean",
    "Profit": "sum",
    "Sales": "sum"
})

print(discount_analysis)

# 15. PROFITABILITY ANALYSIS

print("\n========== PROFITABILITY ANALYSIS ==========")

df["Profit Margin"] = (df["Profit"] / df["Sales"]) * 100

profitability = df.groupby("Category").agg({
    "Profit Margin": "mean",
    "Profit": "sum"
})

print(profitability)


# 16. SUB-CATEGORY ANALYSIS

print("\n========== SUB-CATEGORY ANALYSIS ==========")

subcategory_analysis = df.groupby("Sub-Category").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Quantity": "sum"
})

print("\n========== TOP 10 SUB-CATEGORIES BY SALES ==========")

print(
    subcategory_analysis
    .sort_values(by="Sales", ascending=False)
    .head(10)
)

print("\n========== TOP 10 SUB-CATEGORIES BY PROFIT ==========")

print(
    subcategory_analysis
    .sort_values(by="Profit", ascending=False)
    .head(10)
)

print("\n========== LOWEST PROFIT SUB-CATEGORIES ==========")

print(
    subcategory_analysis
    .sort_values(by="Profit", ascending=True)
    .head(5)
)


# 17. SHIPPING MODE ANALYSIS

print("\n========== SHIPPING MODE ANALYSIS ==========")

shipping_analysis = df.groupby("Ship Mode").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Order ID": "nunique"
})

shipping_analysis = shipping_analysis.rename(
    columns={"Order ID": "Total Orders"}
)

print(shipping_analysis.sort_values(
    by="Sales", ascending=False
))


# 18. CUSTOMER SEGMENT ANALYSIS

print("\n========== CUSTOMER SEGMENT ANALYSIS ==========")

segment_analysis = df.groupby("Segment").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Quantity": "sum",
    "Order ID": "nunique"
})

segment_analysis = segment_analysis.rename(
    columns={"Order ID": "Total Orders"}
)

print(segment_analysis.sort_values(
    by="Sales", ascending=False
))

print("\n========== TOP CUSTOMER SEGMENT ==========")

print(segment_analysis["Sales"].idxmax())

# 19. CORRELATION ANALYSIS

print("\n========== CORRELATION ANALYSIS ==========")

correlation = df[
    ["Sales", "Profit", "Quantity", "Discount"]
].corr()

print(correlation)



# 20. CUSTOMER ANALYSIS

print("\n========== TOP 10 CUSTOMERS BY SALES ==========")

top_customers_sales = (
    df.groupby("Customer ID")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_customers_sales)

print("\n========== TOP 10 CUSTOMERS BY PROFIT ==========")

top_customers_profit = (
    df.groupby("Customer ID")["Profit"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_customers_profit)

# Customer Sales Chart

plt.figure(figsize=(10, 6))

top_customers_sales.plot(
    kind="bar",
    color="teal"
)

plt.title("Top 10 Customers by Sales")
plt.xlabel("Customer ID")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()



# CUSTOMER SALES CHART

plt.figure(figsize=(10, 6))

top_customers_sales.plot(kind="bar")

plt.title("Top 10 Customers by Sales")
plt.xlabel("Customer Name")
plt.ylabel("Total Sales")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()


# Correlation Heatmap

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Sales Data Correlation Heatmap")
plt.tight_layout()

plt.show()
