

import pandas as pd

df = pd.read_csv("data/sales.csv", encoding="latin1")

# Check missing values
print("Missing Values:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Check data types
print("\nData Types:")
print(df.dtypes)

# Convert date formats
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="mixed",
    errors="coerce", dayfirst=False
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], format="mixed",
    errors="coerce", dayfirst=False
)

# Verify converted dates
print("\nConverted Dates:")
print(df[["Order Date", "Ship Date"]].head())

# Verify data types
print(df[["Order Date", "Ship Date"]].dtypes)

# Check for invalid dates
print(df[["Order Date", "Ship Date"]].isnull().sum())

#check data consistency
print("\nInvalid Shipping Dates:")
print((df["Ship Date"]<df["Order Date"]).sum())

#save the cleaned dataset
df.to_csv("data/cleaned_sales.csv",index=False)
print("Cleaned dataset saved successfully!")