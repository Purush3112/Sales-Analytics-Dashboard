
import pandas as pd

# Load dataset
df = pd.read_csv("data/cleaned_sales.csv")

# Convert dates
df["Order Date"] = pd.to_datetime(df["Order Date"])

print("\n===== BUSINESS INSIGHTS =====")

# 1. Sales by category
print("\nSales by Category:")
print(df.groupby("Category")["Sales"].sum().sort_values(ascending=False))

# 2. Profit by category
print("\nProfit by Category:")
print(df.groupby("Category")["Profit"].sum().sort_values(ascending=False))

# 3. Sales by region
print("\nSales by Region:")
print(df.groupby("Region")["Sales"].sum().sort_values(ascending=False))

# 4. Profit by region
print("\nProfit by Region:")
print(df.groupby("Region")["Profit"].sum().sort_values(ascending=False))

# 5. Top 10 products
print("\nTop 10 Products:")
print(df.groupby("Product Name")["Sales"].sum().nlargest(10))

# 6. Customer segment
print("\nSales by Customer Segment:")
print(df.groupby("Segment")["Sales"].sum())

# 7. Overall business performance
print("\nTotal Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())
print("Total Orders:", df["Order ID"].nunique())
