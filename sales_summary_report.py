import pandas as pd

# Load cleaned data
df = pd.read_csv('archive (1)/train_cleaned.csv')
df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d/%m/%Y', errors='coerce')
df['Year-Month'] = df['Order Date'].dt.to_period('M')

print("=" * 80)
print("SALES ANALYSIS SUMMARY REPORT")
print("=" * 80)

# ============================================================================
# TOTAL REVENUE
# ============================================================================
total_revenue = df['Sales'].sum()
total_orders = df['Order ID'].nunique()

print("\n📊 TOTAL REVENUE")
print("-" * 80)
print(f"Total Revenue:              ${total_revenue:,.2f}")
print(f"Total Number of Orders:     {total_orders:,}")
print(f"Average Order Value:        ${total_revenue/total_orders:,.2f}")

# ============================================================================
# MOST SOLD ITEMS
# ============================================================================
print("\n🏆 TOP 10 MOST SOLD ITEMS")
print("-" * 80)
print("\nBy Revenue:")
items_by_revenue = df.groupby(['Product Name', 'Category'])['Sales'].sum().sort_values(ascending=False).head(10)
for idx, ((product, category), revenue) in enumerate(items_by_revenue.items(), 1):
    print(f"{idx:2d}. {product[:55]:55s} | ${revenue:>12,.2f} | {category}")

print("\nBy Quantity:")
items_by_qty = df.groupby(['Product Name', 'Category']).size().sort_values(ascending=False).head(10)
for idx, ((product, category), qty) in enumerate(items_by_qty.items(), 1):
    print(f"{idx:2d}. {product[:55]:55s} | {qty:>4d} units | {category}")

# ============================================================================
# MONTHLY TRENDS
# ============================================================================
print("\n📈 MONTHLY TRENDS")
print("-" * 80)
monthly_revenue = df.groupby('Year-Month')['Sales'].sum().reset_index()
monthly_revenue['Year-Month'] = monthly_revenue['Year-Month'].astype(str)
monthly_revenue = monthly_revenue.sort_values('Year-Month')

print("\nYearly Revenue Summary:")
yearly = df.groupby(df['Order Date'].dt.year)['Sales'].sum()
for year, revenue in yearly.items():
    if pd.notna(year):
        print(f"  {int(year)}: ${revenue:,.2f}")

print("\nBest Performing Months:")
best = monthly_revenue.nlargest(5, 'Sales')
for idx, row in best.iterrows():
    print(f"  {row['Year-Month']}: ${row['Sales']:,.2f}")

print("\nWorst Performing Months:")
worst = monthly_revenue.nsmallest(5, 'Sales')
for idx, row in worst.iterrows():
    print(f"  {row['Year-Month']}: ${row['Sales']:,.2f}")

# Growth trend
print("\nRecent Month-over-Month Growth (Last 6 months):")
monthly_sorted = monthly_revenue.sort_values('Year-Month').reset_index(drop=True)
monthly_sorted['Growth'] = monthly_sorted['Sales'].pct_change() * 100
for idx, row in monthly_sorted.tail(6).iterrows():
    if pd.notna(row['Growth']):
        symbol = "📈" if row['Growth'] > 0 else "📉"
        print(f"  {row['Year-Month']}: {symbol} {row['Growth']:+.1f}% (${row['Sales']:,.2f})")

print("\n" + "=" * 80)

