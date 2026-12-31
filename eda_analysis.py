
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_excel("data/Sample data (1).xlsx")

# Clean column names
df.columns = df.columns.str.strip()

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Create output folder
os.makedirs("visuals", exist_ok=True)

sns.set_theme(style="whitegrid")

print("\n========== DATASET OVERVIEW ==========")

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())


# ==========================================
# 2. DATA QUALITY CHECKS
# ==========================================

print("\n========== DATA QUALITY CHECKS ==========")

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nDate Range:")
print(df["Date"].min(), "to", df["Date"].max())

print("\nDiscount Band Distribution:")
print(df["Discount Band"].value_counts(dropna=False))

# Financial validation
print("\n========== FINANCIAL VALIDATION ==========")

print(
    "Sales = Gross Sales - Discounts:",
    np.allclose(df["Sales"], df["Gross Sales"] - df["Discounts"])
)

print(
    "Profit = Sales - COGS:",
    np.allclose(df["Profit"], df["Sales"] - df["COGS"])
)


# ==========================================
# 3. BASIC BUSINESS ANALYSIS
# ==========================================

print("\n========== BASIC BUSINESS ANALYSIS ==========")

print("\nTotal Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())
print("Total Units Sold:", df["Units Sold"].sum())
print("Average Profit:", df["Profit"].mean())

print("\nSales by Segment:")
print(df["Segment"].value_counts())

print("\nSales by Country:")
print(df["Country"].value_counts())

print("\nSales by Product:")
print(df["Product"].value_counts())


# ==========================================
# 4. PROFIT BY BUSINESS SEGMENT
# ==========================================

segment_analysis = df.groupby("Segment").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Average_Profit=("Profit", "mean"),
    Transaction_Count=("Profit", "count")
)

print("\n========== PROFIT BY SEGMENT ==========")
print(segment_analysis)


# ==========================================
# 5. PROFIT BY PRODUCT
# ==========================================

product_analysis = df.groupby("Product").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Average_Profit=("Profit", "mean")
).sort_values(by="Total_Profit", ascending=False)

print("\n========== PROFIT BY PRODUCT ==========")
print(product_analysis)


# ==========================================
# 6. PROFIT BY COUNTRY
# ==========================================

country_analysis = df.groupby("Country").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Average_Profit=("Profit", "mean")
).sort_values(by="Total_Profit", ascending=False)

print("\n========== PROFIT BY COUNTRY ==========")
print(country_analysis)


# ==========================================
# 7. DISCOUNT BAND ANALYSIS
# ==========================================

discount_analysis = df.groupby("Discount Band", dropna=False).agg(
    Transaction_Count=("Profit", "count"),
    Average_Discount=("Discounts", "mean"),
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Average_Profit=("Profit", "mean")
)

print("\n========== DISCOUNT BAND ANALYSIS ==========")
print(discount_analysis)


# ==========================================
# 8. LOSS-MAKING TRANSACTIONS
# ==========================================

loss_records = df[df["Profit"] < 0].copy()

print("\n========== LOSS ANALYSIS ==========")

print("Total Loss-Making Records:", len(loss_records))
print("Total Loss Amount:", loss_records["Profit"].sum())

print("\nLosses by Segment:")
print(loss_records.groupby("Segment").agg(
    Loss_Records=("Profit", "count"),
    Total_Loss=("Profit", "sum")
))


# ==========================================
# 9. ENTERPRISE SEGMENT DEEP DIVE
# ==========================================

enterprise_df = df[df["Segment"] == "Enterprise"].copy()

print("\n========== ENTERPRISE ANALYSIS ==========")

print("Total Enterprise Records:", len(enterprise_df))

print(
    "Loss-Making Records:",
    (enterprise_df["Profit"] < 0).sum()
)

print(
    "Profitable Records:",
    (enterprise_df["Profit"] > 0).sum()
)

print(
    "Zero-Profit Records:",
    (enterprise_df["Profit"] == 0).sum()
)

enterprise_losses = enterprise_df[
    enterprise_df["Profit"] < 0
]

print("\nEnterprise Losses by Product:")
print(enterprise_losses.groupby("Product").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Loss_Records=("Profit", "count")
).sort_values(by="Total_Profit"))

print("\nEnterprise Discount Analysis:")
print(enterprise_df.groupby("Discount Band", dropna=False).agg(
    Records=("Profit", "count"),
    Average_Discount=("Discounts", "mean"),
    Total_Profit=("Profit", "sum"),
    Average_Profit=("Profit", "mean")
))


# ==========================================
# 10. MONTHLY SALES AND PROFIT ANALYSIS
# ==========================================

df["Year"] = df["Date"].dt.year
df["Month Number"] = df["Date"].dt.month
df["Month Name"] = df["Date"].dt.strftime("%B")

monthly_analysis = df.groupby(
    ["Year", "Month Number", "Month Name"]
).agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Units_Sold=("Units Sold", "sum"),
    Transactions=("Profit", "count")
).reset_index()

monthly_analysis = monthly_analysis.sort_values(
    ["Year", "Month Number"]
).reset_index(drop=True)

# Create Period column for visualization
monthly_analysis["Period"] = (
    monthly_analysis["Month Name"] + " " +
    monthly_analysis["Year"].astype(str)
)

print("\n========== MONTHLY PERFORMANCE ==========")
print(monthly_analysis)


# ==========================================
# 11. YEAR-WISE PERFORMANCE
# ==========================================

yearly_analysis = df.groupby("Year").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Units_Sold=("Units Sold", "sum")
)

print("\n========== YEAR-WISE PERFORMANCE ==========")
print(yearly_analysis)


# ==========================================
# 12. BEST AND WORST MONTHS
# ==========================================

best_month = monthly_analysis.loc[
    monthly_analysis["Total_Profit"].idxmax()
]

worst_month = monthly_analysis.loc[
    monthly_analysis["Total_Profit"].idxmin()
]

print("\n========== MONTHLY PERFORMANCE INSIGHTS ==========")

print("\nBest Month by Profit:")
print(best_month[["Period", "Total_Sales", "Total_Profit"]])

print("\nWorst Month by Profit:")
print(worst_month[["Period", "Total_Sales", "Total_Profit"]])


# ==========================================
# 13. VISUALIZATIONS
# ==========================================

print("\n========== GENERATING VISUALIZATIONS ==========")


# GRAPH 1: MONTHLY SALES TREND

plt.figure(figsize=(12, 5))

plt.plot(
    monthly_analysis["Period"],
    monthly_analysis["Total_Sales"],
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("visuals/monthly_sales_trend.png")
plt.close()


# GRAPH 2: MONTHLY PROFIT TREND

plt.figure(figsize=(12, 5))

plt.plot(
    monthly_analysis["Period"],
    monthly_analysis["Total_Profit"],
    marker="o"
)

plt.title("Monthly Profit Trend")
plt.xlabel("Month")
plt.ylabel("Total Profit")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("visuals/monthly_profit_trend.png")
plt.close()


# GRAPH 3: YEAR-WISE SALES AND PROFIT

yearly_analysis[["Total_Sales", "Total_Profit"]].plot(
    kind="bar",
    figsize=(9, 5)
)

plt.title("Year-wise Sales and Profit")
plt.xlabel("Year")
plt.ylabel("Amount")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("visuals/yearly_performance.png")
plt.close()


# GRAPH 4: PROFIT BY BUSINESS SEGMENT

segment_profit = df.groupby("Segment")["Profit"].sum().sort_values()

plt.figure(figsize=(10, 5))

sns.barplot(
    x=segment_profit.index,
    y=segment_profit.values
)

plt.title("Total Profit by Business Segment")
plt.xlabel("Business Segment")
plt.ylabel("Total Profit")
plt.xticks(rotation=25)
plt.tight_layout()

plt.savefig("visuals/profit_by_segment.png")
plt.close()


# ==========================================
# 14. FINAL STATUS
# ==========================================

print("\n========== PROJECT EXECUTION COMPLETED ==========")

print("Dataset analyzed successfully.")
print("Data quality checks completed.")
print("Business analysis completed.")
print("Enterprise loss analysis completed.")
print("Monthly and yearly analysis completed.")

print("\nAll 4 visualizations saved in the visuals folder:")

print("1. monthly_sales_trend.png")
print("2. monthly_profit_trend.png")
print("3. yearly_performance.png")
print("4. profit_by_segment.png")

print("\nProject execution successful!")
