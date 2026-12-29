import pandas as pd

# 1. Create sales data
data = {
    'Product': [
        'Laptop', 'Mobile', 'Headphones', 'Keyboard', 'Mouse',
        'Monitor', 'Tablet', 'Printer', 'Speaker', 'Smartwatch'
    ],

    'Category': [
        'Electronics', 'Electronics', 'Accessories', 'Accessories',
        'Accessories', 'Electronics', 'Electronics', 'Electronics',
        'Accessories', 'Electronics'
    ],

    'Quantity': [2, 5, 10, 8, 15, 3, 4, 2, 6, 5],

    'Price': [50000, 20000, 1500, 1200, 500,
              12000, 25000, 8000, 3000, 5000],

    'Date': [
        '2026-12-01', '2026-12-02', '2026-12-03',
        '2026-12-04', '2026-12-05', '2026-12-06',
        '2026-12-07', '2026-12-08', '2026-12-09',
        '2026-12-10'
    ]
}

# 2. Create DataFrame
df = pd.DataFrame(data)

# 3. Convert Date into datetime format
df['Date'] = pd.to_datetime(df['Date'])

# 4. Calculate Revenue
df['Revenue'] = df['Quantity'] * df['Price']

# 5. Display all sales records
print("\n========== SALES RECORDS ==========")
print(df.to_string(index=False))

# 6. Calculate total revenue
print("\n========== TOTAL REVENUE ==========")
print("Rs.", df['Revenue'].sum())

# 7. Calculate average revenue
print("\n========== AVERAGE REVENUE ==========")
print("Rs.", df['Revenue'].mean())

# 8. Find highest revenue
print("\n========== HIGHEST REVENUE SALE ==========")
print(df[df['Revenue'] == df['Revenue'].max()].to_string(index=False))

# 9. Category-wise revenue
print("\n========== CATEGORY-WISE REVENUE ==========")
print(df.groupby('Category')['Revenue'].sum())

# 10. Display DataFrame information
print("\n========== DATAFRAME INFORMATION ==========")
print(df.info())