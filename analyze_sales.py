import pandas as pd
import numpy as np
from datetime import datetime
import matplotlib.pyplot as plt

# Load cleaned data
print("Loading cleaned data...")
df = pd.read_csv('archive (1)/train_cleaned.csv')

print("=" * 70)
print("SALES ANALYSIS REPORT")
print("=" * 70)

# ============================================================================
# 1. TOTAL REVENUE
# ============================================================================
print("\n" + "=" * 70)
print("TOTAL REVENUE ANALYSIS")
print("=" * 70)

total_revenue = df['Sales'].sum()
total_orders = df['Order ID'].nunique()
avg_order_value = total_revenue / total_orders
total_items = len(df)

print(f"Total Revenue: ${total_revenue:,.2f}")
print(f"Total Number of Orders: {total_orders:,}")
print(f"Total Items Sold: {total_items:,}")
print(f"Average Order Value: ${avg_order_value:,.2f}")
print(f"Average Item Price: ${df['Sales'].mean():,.2f}")

# Revenue by category
print("\nRevenue by Category:")
revenue_by_category = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
for category, revenue in revenue_by_category.items():
    percentage = (revenue / total_revenue) * 100
    print(f"  {category}: ${revenue:,.2f} ({percentage:.1f}%)")

# Revenue by segment
print("\nRevenue by Customer Segment:")
revenue_by_segment = df.groupby('Segment')['Sales'].sum().sort_values(ascending=False)
for segment, revenue in revenue_by_segment.items():
    percentage = (revenue / total_revenue) * 100
    print(f"  {segment}: ${revenue:,.2f} ({percentage:.1f}%)")

# ============================================================================
# 2. MOST SOLD ITEMS
# ============================================================================
print("\n" + "=" * 70)
print("MOST SOLD ITEMS ANALYSIS")
print("=" * 70)

# Most sold items by quantity (number of times sold)
print("\nTop 20 Most Sold Items (by Quantity):")
items_by_quantity = df.groupby(['Product ID', 'Product Name', 'Category', 'Sub-Category']).size().reset_index(name='Quantity_Sold')
items_by_quantity = items_by_quantity.sort_values('Quantity_Sold', ascending=False).head(20)
for idx, row in items_by_quantity.iterrows():
    print(f"  {row['Product Name'][:60]:60s} | Qty: {row['Quantity_Sold']:3d} | {row['Category']}")

# Most sold items by revenue
print("\nTop 20 Most Sold Items (by Revenue):")
items_by_revenue = df.groupby(['Product ID', 'Product Name', 'Category', 'Sub-Category'])['Sales'].sum().reset_index(name='Total_Revenue')
items_by_revenue = items_by_revenue.sort_values('Total_Revenue', ascending=False).head(20)
for idx, row in items_by_revenue.iterrows():
    print(f"  {row['Product Name'][:60]:60s} | Revenue: ${row['Total_Revenue']:,.2f} | {row['Category']}")

# Most sold sub-categories
print("\nTop 10 Most Sold Sub-Categories (by Revenue):")
subcat_revenue = df.groupby('Sub-Category')['Sales'].sum().sort_values(ascending=False).head(10)
for subcat, revenue in subcat_revenue.items():
    percentage = (revenue / total_revenue) * 100
    print(f"  {subcat:20s}: ${revenue:,.2f} ({percentage:.1f}%)")

# ============================================================================
# 3. MONTHLY TRENDS
# ============================================================================
print("\n" + "=" * 70)
print("MONTHLY TRENDS ANALYSIS")
print("=" * 70)

# Convert Order Date to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d/%m/%Y', errors='coerce')
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month
df['Year-Month'] = df['Order Date'].dt.to_period('M')

# Monthly revenue trends
print("\nMonthly Revenue Trends:")
monthly_revenue = df.groupby('Year-Month')['Sales'].sum().reset_index()
monthly_revenue['Year-Month'] = monthly_revenue['Year-Month'].astype(str)
monthly_revenue = monthly_revenue.sort_values('Year-Month')

for idx, row in monthly_revenue.iterrows():
    print(f"  {row['Year-Month']}: ${row['Sales']:,.2f}")

# Yearly summary
print("\nYearly Revenue Summary:")
yearly_revenue = df.groupby('Year')['Sales'].sum().sort_index()
for year, revenue in yearly_revenue.items():
    if pd.notna(year):
        print(f"  {int(year)}: ${revenue:,.2f}")

# Monthly order count trends
print("\nMonthly Order Count Trends:")
monthly_orders = df.groupby('Year-Month')['Order ID'].nunique().reset_index()
monthly_orders['Year-Month'] = monthly_orders['Year-Month'].astype(str)
monthly_orders = monthly_orders.sort_values('Year-Month')

for idx, row in monthly_orders.iterrows():
    print(f"  {row['Year-Month']}: {row['Order ID']} orders")

# Best and worst months
print("\nBest Performing Months (Top 5):")
best_months = monthly_revenue.nlargest(5, 'Sales')
for idx, row in best_months.iterrows():
    print(f"  {row['Year-Month']}: ${row['Sales']:,.2f}")

print("\nWorst Performing Months (Bottom 5):")
worst_months = monthly_revenue.nsmallest(5, 'Sales')
for idx, row in worst_months.iterrows():
    print(f"  {row['Year-Month']}: ${row['Sales']:,.2f}")

# Growth rate calculation
print("\nMonth-over-Month Growth:")
monthly_revenue_sorted = monthly_revenue.sort_values('Year-Month').reset_index(drop=True)
monthly_revenue_sorted['Growth'] = monthly_revenue_sorted['Sales'].pct_change() * 100
for idx, row in monthly_revenue_sorted.tail(12).iterrows():
    if pd.notna(row['Growth']):
        growth_symbol = "↑" if row['Growth'] > 0 else "↓"
        print(f"  {row['Year-Month']}: {growth_symbol} {row['Growth']:+.1f}% (${row['Sales']:,.2f})")

# ============================================================================
# 4. ADDITIONAL INSIGHTS
# ============================================================================
print("\n" + "=" * 70)
print("ADDITIONAL INSIGHTS")
print("=" * 70)

# Peak sales day of week
df['DayOfWeek'] = df['Order Date'].dt.day_name()
daily_revenue = df.groupby('DayOfWeek')['Sales'].sum().sort_values(ascending=False)
print("\nRevenue by Day of Week:")
for day, revenue in daily_revenue.items():
    if pd.notna(day):
        print(f"  {day}: ${revenue:,.2f}")

# Top regions
print("\nRevenue by Region:")
region_revenue = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
for region, revenue in region_revenue.items():
    percentage = (revenue / total_revenue) * 100
    print(f"  {region}: ${revenue:,.2f} ({percentage:.1f}%)")

print("\n" + "=" * 70)
print("ANALYSIS COMPLETE!")
print("=" * 70)

# Save detailed results to CSV
print("\nSaving detailed results...")
monthly_revenue.to_csv('monthly_revenue_trends.csv', index=False)
items_by_revenue.to_csv('top_items_by_revenue.csv', index=False)
items_by_quantity.to_csv('top_items_by_quantity.csv', index=False)
print("Results saved to:")
print("  - monthly_revenue_trends.csv")
print("  - top_items_by_revenue.csv")
print("  - top_items_by_quantity.csv")

