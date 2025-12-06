import pandas as pd
import numpy as np
from datetime import datetime

# Read the data
print("Loading data...")
df = pd.read_csv('archive (1)/train.csv')

print(f"Original dataset shape: {df.shape}")
print(f"Original columns: {list(df.columns)}\n")

# ============================================================================
# 1. CLEAN SALES DATA
# ============================================================================
print("=" * 60)
print("CLEANING SALES DATA")
print("=" * 60)

# Check sales data type and convert if needed
if df['Sales'].dtype == 'object':
    # Remove any currency symbols, commas, and convert to float
    df['Sales'] = df['Sales'].astype(str).str.replace('$', '').str.replace(',', '').astype(float)

# Ensure Sales is numeric
df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')

# Check for issues
negative_sales = (df['Sales'] < 0).sum()
zero_sales = (df['Sales'] == 0).sum()
null_sales = df['Sales'].isnull().sum()

print(f"Negative sales found: {negative_sales}")
print(f"Zero sales found: {zero_sales}")
print(f"Null/NaN sales found: {null_sales}")

# Remove rows with negative or zero sales (or handle as needed)
if negative_sales > 0:
    print(f"Removing {negative_sales} rows with negative sales")
    df = df[df['Sales'] > 0]

# Handle null sales - remove rows with null sales
if null_sales > 0:
    print(f"Removing {null_sales} rows with null sales")
    df = df[df['Sales'].notna()]

print(f"Sales range: ${df['Sales'].min():.2f} - ${df['Sales'].max():.2f}")
print(f"Sales mean: ${df['Sales'].mean():.2f}")

# ============================================================================
# 2. CLEAN CUSTOMER DATA
# ============================================================================
print("\n" + "=" * 60)
print("CLEANING CUSTOMER DATA")
print("=" * 60)

# Clean Customer ID
print(f"Original unique Customer IDs: {df['Customer ID'].nunique()}")
# Remove whitespace and standardize format
df['Customer ID'] = df['Customer ID'].astype(str).str.strip().str.upper()
print(f"After cleaning unique Customer IDs: {df['Customer ID'].nunique()}")

# Clean Customer Name
print(f"Original unique Customer Names: {df['Customer Name'].nunique()}")
# Remove extra whitespace, standardize capitalization
df['Customer Name'] = df['Customer Name'].astype(str).str.strip()
# Title case for consistency
df['Customer Name'] = df['Customer Name'].str.title()
print(f"After cleaning unique Customer Names: {df['Customer Name'].nunique()}")

# Check for missing customer data
missing_customer_id = df['Customer ID'].isnull().sum() | (df['Customer ID'] == 'NAN').sum()
missing_customer_name = df['Customer Name'].isnull().sum() | (df['Customer Name'] == 'NAN').sum()

if missing_customer_id > 0 or missing_customer_name > 0:
    print(f"Removing rows with missing customer data: {missing_customer_id + missing_customer_name}")
    df = df[(df['Customer ID'].notna()) & (df['Customer ID'] != 'NAN')]
    df = df[(df['Customer Name'].notna()) & (df['Customer Name'] != 'NAN')]

# Clean Segment
print(f"Original unique Segments: {df['Segment'].unique()}")
df['Segment'] = df['Segment'].astype(str).str.strip().str.title()
print(f"After cleaning unique Segments: {df['Segment'].unique()}")

# Remove rows with missing segment
missing_segment = df['Segment'].isnull().sum() | (df['Segment'] == 'NAN').sum()
if missing_segment > 0:
    print(f"Removing {missing_segment} rows with missing segment")
    df = df[(df['Segment'].notna()) & (df['Segment'] != 'NAN')]

# ============================================================================
# 3. CLEAN PRODUCT CATEGORY DATA
# ============================================================================
print("\n" + "=" * 60)
print("CLEANING PRODUCT CATEGORY DATA")
print("=" * 60)

# Clean Category
print(f"Original unique Categories: {df['Category'].unique()}")
df['Category'] = df['Category'].astype(str).str.strip().str.title()
print(f"After cleaning unique Categories: {df['Category'].unique()}")

# Remove rows with missing category
missing_category = df['Category'].isnull().sum() | (df['Category'] == 'NAN').sum()
if missing_category > 0:
    print(f"Removing {missing_category} rows with missing category")
    df = df[(df['Category'].notna()) & (df['Category'] != 'NAN')]

# Clean Sub-Category
print(f"Original unique Sub-Categories: {df['Sub-Category'].nunique()}")
df['Sub-Category'] = df['Sub-Category'].astype(str).str.strip().str.title()
print(f"After cleaning unique Sub-Categories: {df['Sub-Category'].nunique()}")

# Remove rows with missing sub-category
missing_subcategory = df['Sub-Category'].isnull().sum() | (df['Sub-Category'] == 'NAN').sum()
if missing_subcategory > 0:
    print(f"Missing sub-categories: {missing_subcategory}")
    if missing_subcategory > 0:
        df = df[(df['Sub-Category'].notna()) & (df['Sub-Category'] != 'NAN')]

# ============================================================================
# 4. ADDITIONAL CLEANING
# ============================================================================
print("\n" + "=" * 60)
print("ADDITIONAL CLEANING")
print("=" * 60)

# Remove duplicate rows
duplicates_before = df.duplicated().sum()
print(f"Duplicate rows found: {duplicates_before}")
if duplicates_before > 0:
    df = df.drop_duplicates()
    print(f"Removed {duplicates_before} duplicate rows")

# Clean Product Name
df['Product Name'] = df['Product Name'].astype(str).str.strip()

# Clean Product ID
df['Product ID'] = df['Product ID'].astype(str).str.strip().str.upper()

# ============================================================================
# 5. HANDLE POSTAL CODE MISSING VALUES
# ============================================================================
print("\n" + "=" * 60)
print("HANDLING POSTAL CODE")
print("=" * 60)
missing_postal = df['Postal Code'].isnull().sum()
print(f"Missing postal codes: {missing_postal}")
# Convert postal code to string and handle missing values
df['Postal Code'] = df['Postal Code'].astype(str)
df.loc[df['Postal Code'] == 'nan', 'Postal Code'] = 'Unknown'
print(f"Postal codes handled: {missing_postal} set to 'Unknown'")

# ============================================================================
# 6. FINAL SUMMARY
# ============================================================================
print("\n" + "=" * 60)
print("CLEANING SUMMARY")
print("=" * 60)
print(f"Final dataset shape: {df.shape}")
print(f"Rows removed: {9800 - len(df)}")
print(f"\nFinal data quality check:")
print(f"  - Missing values in critical fields:")
critical_fields = ['Sales', 'Customer ID', 'Customer Name', 'Segment', 'Category', 'Sub-Category']
for field in critical_fields:
    missing = df[field].isnull().sum()
    if missing > 0:
        print(f"    {field}: {missing} missing")
    else:
        print(f"    {field}: ✓ No missing values")
print(f"  - Duplicate rows: {df.duplicated().sum()}")
print(f"  - Negative sales: {(df['Sales'] < 0).sum()}")
print(f"  - Zero sales: {(df['Sales'] == 0).sum()}")
print(f"  - Unique customers: {df['Customer ID'].nunique()}")
print(f"  - Unique categories: {df['Category'].nunique()}")
print(f"  - Unique sub-categories: {df['Sub-Category'].nunique()}")
print(f"\nCategory breakdown:")
print(df['Category'].value_counts())
print(f"\nSegment breakdown:")
print(df['Segment'].value_counts())

# Save cleaned data
output_file = 'archive (1)/train_cleaned.csv'
df.to_csv(output_file, index=False)
print(f"\nCleaned data saved to: {output_file}")

print("\n" + "=" * 60)
print("CLEANING COMPLETE!")
print("=" * 60)

