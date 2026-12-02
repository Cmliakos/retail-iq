import pandas as pd

# Load the dataset
file_path = "data/raw/sample_superstore.xls"
workbook = pd.ExcelFile(file_path, engine="calamine")
print(workbook.sheet_names)

# Load the orders worksheet into a DataFrame
orders_df = pd.read_excel(workbook, sheet_name="Orders")
print(orders_df.head())

# Display basic information about the DataFrame
print("Total rows: ", orders_df.shape[0])
print("Total columns: ", orders_df.shape[1])

# Display column names and data types
print("Column Names: \n", orders_df.columns)
print("Data Types: \n", orders_df.dtypes)

# Display the order date range
print("Earliest Order Date: ", orders_df['Order Date'].min())
print("Latest Order Date: ", orders_df['Order Date'].max())

# Data Quality Assessment

# Check for missing values by column
print("Missing values by column: \n", orders_df.isna().sum())

# Total number of missing values in the DataFrame
print("Total missing values: ", orders_df.isna().sum().sum())

# Check for duplicate rows
print("Total duplicate rows: ", orders_df.duplicated().sum())

# Check if Row ID is unique
print("Is Row ID unique: ", orders_df['Row ID'].is_unique)

# Count unique identifiers

# Total unique orders
print("Total unique orders: ", orders_df['Order ID'].nunique())

# Total unique customers
print("Total unique customers: ", orders_df['Customer ID'].nunique())

# Total unique products
print("Total unique products: ", orders_df['Product ID'].nunique())

# Investigate postal code

# Display the first 10 postal codes
print("First 10 postal codes: \n", orders_df['Postal Code'].head(10))

# Count unique postal codes
print("Total unique postal codes: ", orders_df['Postal Code'].nunique())

# Identify and count underlying data types in the postal code column
print ("Postal Code Data Types: \n", orders_df['Postal Code'].map(type).unique())
print ("Total underlying data types in Postal Code: ", orders_df['Postal Code'].map(type).nunique())
print ("Postal Code Data Type Counts: \n", orders_df['Postal Code'].map(type).value_counts())

# Numerical Data Validation

# Count non-positive sales
print("Count of non-positive sales: ", (orders_df['Sales'] <= 0).sum())

# Count non-positive quantities
print("Count of non-positive quantities: ", (orders_df['Quantity'] <= 0).sum())

# Count negative discounts
print("Count of negative discounts: ", (orders_df['Discount'] < 0).sum())

# Count discounts greater than 100%
print("Count of discounts greater than 100%: ", (orders_df['Discount'] > 1).sum())

# Count negative profits
print("Count of negative profits: ", (orders_df['Profit'] < 0).sum())

# Data Validation

# Count records where the ship data is earlier than the order date
print("Count of invalid shipping dates: ", (orders_df['Ship Date'] < orders_df['Order Date']).sum())