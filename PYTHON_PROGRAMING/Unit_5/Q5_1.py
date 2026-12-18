
# Name: Kunal Kumar Sinha
# Roll Number: RU-25-10727
# Unit: 5
# Question: 5.1

import pandas as pd
import numpy as np

# Create sales dataset
data = {
    'Order_ID': [101, 102, 103, 104, 105, 106, 107, 108,
                 109, 110, 111, 112, 113, 114, 115],
    'Date': ['2026-01-01', '2026-01-02', '2026-01-03',
             '2026-01-04', '2026-01-05', '2026-01-06',
             '2026-01-07', '2026-01-08', '2026-01-09',
             '2026-01-10', '2026-01-11', '2026-01-12',
             '2026-01-13', '2026-01-14', '2026-01-15'],
    'Region': ['North', 'South', 'East', 'West', 'North',
               'South', 'East', 'West', 'North', 'South',
               'East', 'West', 'North', 'South', 'East'],
    'Category': ['Electronics', 'Clothing', 'Food', 'Electronics',
                 'Clothing', 'Food', 'Electronics', 'Clothing',
                 'Food', 'Electronics', 'Clothing', 'Food',
                 'Electronics', 'Clothing', 'Food'],
    'Product': ['Laptop', 'Shirt', 'Rice', 'Mobile', 'Jeans',
                'Wheat', 'Tablet', 'Shoes', 'Sugar', 'Laptop',
                'Shirt', 'Rice', 'Mobile', 'Jeans', 'Wheat'],
    'Units_Sold': [2, 5, 10, np.nan, 4, 8, 3, 6, 12, 2,
                   5, 10, 3, 4, 8],
    'Unit_Price': [50000, 800, 60, 20000, np.nan, 50,
                   15000, 1200, 45, 50000, 800, 60,
                   20000, 1500, 50]
}

df = pd.DataFrame(data)

# Add duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Dataset:")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Handle missing values
df['Units_Sold'] = df['Units_Sold'].fillna(
    df['Units_Sold'].median()
)

df['Unit_Price'] = df['Unit_Price'].fillna(
    df['Unit_Price'].median()
)

# Calculate total sales
df['Total_Sales'] = df['Units_Sold'] * df['Unit_Price']

# Display using loc
print("\nUsing loc:")
print(df.loc[0:4, ['Product', 'Total_Sales']])

# Display using iloc
print("\nUsing iloc:")
print(df.iloc[0:5, 0:4])

# Group by Region
print("\nRegion-wise Summary:")
print(df.groupby('Region')['Total_Sales'].agg(
    ['sum', 'mean', 'count']
))

# Group by Category
print("\nCategory-wise Summary:")
print(df.groupby('Category')['Total_Sales'].agg(
    ['sum', 'mean', 'count']
))

# Statistical description
print("\nStatistical Description:")
print(df.describe())

print("\nFinal Cleaned Dataset:")
print(df)
