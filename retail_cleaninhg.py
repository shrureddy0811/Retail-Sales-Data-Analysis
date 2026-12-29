import pandas as pd

# Step 1: Load CSV dataset
df = pd.read_csv("retail_sales.csv")

# Step 2: Display first 10 records
print("\n===== FIRST 10 RECORDS =====")
print(df.head(10).to_string(index=False))

# Step 3: Check dataset shape
print("\n===== DATASET SHAPE =====")
print(df.shape)

# Step 4: Find missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# Step 5: Find duplicate records
print("\n===== DUPLICATE RECORDS =====")
print(df.duplicated().sum())



import pandas as pd

# Load dataset
df = pd.read_csv("retail_sales.csv")

print("ORIGINAL DATASET SHAPE:", df.shape)

# 1. Remove duplicate records
df = df.drop_duplicates()

print("\nAFTER REMOVING DUPLICATES:")
print(df.shape)

# 2. Handle missing customer names
df['Customer_Name'] = df['Customer_Name'].fillna('Unknown')

# 3. Handle missing prices
df['Price'] = pd.to_numeric(df['Price'], errors='coerce')

df['Price'] = df['Price'].fillna(
    df.groupby('Product')['Price'].transform('median')
)

# 4. Remove extra spaces
text_columns = ['Customer_Name', 'Product', 'Category', 'City']

for column in text_columns:
    df[column] = df[column].str.strip()

# 5. Standardize city names
df['City'] = df['City'].str.title()

# 6. Convert Order_Date into datetime
df['Order_Date'] = pd.to_datetime(
    df['Order_Date'],
    errors='coerce'
)

# Check cleaned dataset
print("\nCLEANED DATASET:")
print(df.head(10).to_string(index=False))

print("\nMISSING VALUES AFTER CLEANING:")
print(df.isnull().sum())

print("\nFINAL DATASET SHAPE:")
print(df.shape)

# Save cleaned dataset
df.to_csv("cleaned_retail_sales.csv", index=False)

print("\nCleaned dataset saved successfully!")


# 1. Total number of orders
print("\n===== TOTAL ORDERS =====")

total_orders = df['Order_ID'].nunique()

print("Total Orders:", total_orders)


# 2. City with highest orders
print("\n===== CITY WITH HIGHEST ORDERS =====")

city_orders = df.groupby('City')['Order_ID'].nunique()

print(city_orders.sort_values(ascending=False))

print("Highest Orders City:", city_orders.idxmax())


# 3. Product with highest sales quantity
print("\n===== HIGHEST SELLING PRODUCT =====")

product_sales = df.groupby('Product')['Quantity'].sum()

print(product_sales.sort_values(ascending=False))

print("Top Product:", product_sales.idxmax())


# 4. Calculate revenue
print("\n===== TOTAL REVENUE =====")

df['Revenue'] = df['Quantity'] * df['Price']

total_revenue = df['Revenue'].sum()

print("Total Revenue: Rs.", round(total_revenue, 2))



# 5. Category-wise revenue
print("\n===== CATEGORY-WISE REVENUE =====")

category_revenue = df.groupby('Category')['Revenue'].sum()

print(category_revenue.sort_values(ascending=False))

print("Highest Revenue Category:", category_revenue.idxmax())



# Save final cleaned dataset
df.to_csv('cleaned_retail_sales.csv', index=False)

print("\nFinal business analysis completed!")


