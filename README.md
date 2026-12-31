# Sales Performance Analysis & Power BI Dashboard

## Project Overview

This project focuses on analyzing sales data to identify business trends, evaluate profitability, and understand the performance of different products, countries, and business segments.

The project uses **Python for data analysis and preprocessing** and **Microsoft Power BI for interactive dashboard development**.

## Objectives

- Analyze overall sales and profit performance.
- Identify top-performing products and countries.
- Compare profitability across business segments.
- Understand monthly sales and profit trends.
- Identify loss-making transactions.
- Build an interactive Power BI dashboard for business insights.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Microsoft Power BI
- DAX
- Excel

## Project Structure

```text
Week4_Capstone_Project/
│
├── data/
│   └── Sample data (1).xlsx
│
├── visuals/
│   ├── monthly_sales_trend.png
│   ├── monthly_profit_trend.png
│   ├── yearly_performance.png
│   └── profit_by_segment.png
│
├── powerbi_data/
│   └── sales_data_cleaned.csv
│
├── eda_analysis.py
├── prepare_powerbi_data.py
├── requirements.txt
├── Sales_Performance_Dashboard.pbix
└── README.md
```

## Dataset Information

- **Total Records:** 700
- **Original Features:** 16
- **Countries:** 5
- **Products:** 6
- **Business Segments:** 5
- **Date Range:** September 2013 – December 2014

The dataset includes sales, discounts, units sold, manufacturing price, sale price, cost of goods sold, profit, country, product, and business segment information.

## Data Cleaning & Preparation

The following preprocessing steps were performed:

- Inspected missing values and duplicate records.
- Converted date columns into appropriate datetime formats.
- Handled missing discount-band values by identifying transactions with zero discounts and categorizing them as `No Discount` in the prepared dataset.
- Created additional analytical features.
- Validated financial calculations:
  - Sales = Gross Sales − Discounts
  - Profit = Sales − COGS
- Exported the cleaned dataset for Power BI.

## Exploratory Data Analysis

Python was used to explore the dataset and generate visualizations, including:

- Monthly sales trends.
- Monthly profit trends.
- Yearly performance.
- Profit contribution by business segment.

## Power BI Dashboard

The interactive dashboard includes:

- Total Sales
- Total Profit
- Total Units Sold
- Profit Margin
- Monthly Sales Trend
- Monthly Profit Trend
- Profit by Product
- Profit by Country
- Profit by Business Segment

**Interactive Filters:**
- Country
- Product
- Year

## Key Business Insights

1. **Government** was the highest-performing business segment, generating approximately 11.39 million in total profit.
2. **Small Business** generated approximately 4.14 million in total profit.
3. **Enterprise** recorded an overall loss of approximately 614,545.62.
4. **Paseo** was the highest revenue-generating product, with approximately 33.01 million in sales.
5. **France** recorded the highest total profit among the five countries, at approximately 3.78 million.
6. December 2014 recorded the highest monthly profit, at approximately 2.03 million.
7. October 2014 recorded the highest monthly sales, at approximately 12.38 million.

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/Divyasri-1407/Week4_Capstone_Project.git
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Python Analysis

```bash
python eda_analysis.py
```

### 4. Prepare Power BI Dataset

```bash
python prepare_powerbi_data.py
```

### 5. Open the Dashboard

Open `Sales_Performance_Dashboard.pbix` using Microsoft Power BI Desktop.

## Project Outcome

This project demonstrates practical skills in data cleaning, exploratory data analysis, business intelligence, data visualization, and interpreting business performance using Python and Power BI.

---

**Author:** Divyasri Yenuganti

**GitHub:** [Divyasri-1407](https://github.com/Divyasri-1407)
