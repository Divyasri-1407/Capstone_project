
import pandas as pd
import os

# 1. Load original dataset
df = pd.read_excel("data/Sample data (1).xlsx")

# 2. Clean column names
df.columns = df.columns.str.strip()

# 3. Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# 4. Handle missing discount bands
# Missing bands have zero discounts in this dataset.
df["Discount Band"] = df["Discount Band"].fillna("No Discount")

# 5. Create useful date columns
df["Year"] = df["Date"].dt.year
df["Month Number"] = df["Date"].dt.month
df["Month Name"] = df["Date"].dt.strftime("%B")
df["Month-Year"] = df["Date"].dt.strftime("%b %Y")

# 6. Create profit margin percentage
df["Profit Margin %"] = (
    df["Profit"] / df["Sales"].replace(0, pd.NA)
) * 100

# 7. Create discount percentage
df["Discount %"] = (
    df["Discounts"] / df["Gross Sales"].replace(0, pd.NA)
) * 100

# 8. Create profit status
df["Profit Status"] = df["Profit"].apply(
    lambda x: "Loss" if x < 0 else
    ("Break-even" if x == 0 else "Profit")
)

# 9. Export prepared dataset
os.makedirs("powerbi_data", exist_ok=True)

df.to_csv(
    "powerbi_data/sales_data_cleaned.csv",
    index=False
)

# 10. Final validation
print("\n========== POWER BI DATA PREPARATION ==========")

print("Dataset shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nProfit status:")
print(df["Profit Status"].value_counts())

print("\nDiscount band:")
print(df["Discount Band"].value_counts())

print("\nFinancial summary:")
print(df[["Sales", "Profit", "Units Sold"]].sum())

print("\nExport completed:")
print("powerbi_data/sales_data_cleaned.csv")

print("\nPower BI dataset is ready!")
