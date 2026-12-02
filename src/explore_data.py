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

# Exploratory Statistical Analysis

# Generate descriptive statistics for key numerical columns
print("Descriptive statistics: \n", orders_df[['Sales', 'Quantity', 'Discount', 'Profit']].describe())

# Business KPIs

# Calculate total sales
sales_total = orders_df['Sales'].sum()
print(f"Total Sales: ${sales_total:,.2f}")

# Calculate total profit
profit_total = orders_df['Profit'].sum()
print(f"Total Profit: ${profit_total:,.2f}")

# Calculate total quantity sold
quantity_total = orders_df['Quantity'].sum()
print(f"Total Quantity Sold: {quantity_total:,}")

# Calculate average discount
discount_avg = orders_df['Discount'].mean()
print(f"Average Discount: {discount_avg:.2%}")

# Derived Business KPIs

# Calculate overall profit margin
profit_margin = profit_total / sales_total
print(f"Overall Profit Margin: {profit_margin:.2%}")

# Calculate average order value
order_value_avg = sales_total / orders_df['Order ID'].nunique()
print(f"Average Order Value: ${order_value_avg:,.2f}")

# Calculate percentage of unprofitable line items
unprofitable_items_percentage = (orders_df['Profit'] < 0).sum() / orders_df.shape[0]
print(f"Percentage of Unprofitable Line Items: {unprofitable_items_percentage:.2%}")

# Supporting Worksheet Exploration

# People Worksheet

# Load the People worksheet
people_df = pd.read_excel(workbook, sheet_name="People")

# Header
print("\n--- People Worksheet ---")

# Display the first five records
print(people_df.head())

# Display dimensions
print("Total rows: ", people_df.shape[0])
print("Total columns: ", people_df.shape[1])

# Display column names and data types
print("Column Names: \n", people_df.columns)
print("Data Types: \n", people_df.dtypes)

# People Data Quality Assessment

# Check missing values by column
print("Missing values by column: \n", people_df.isna().sum())

# Check total number of missing values in the DataFrame
print("Total missing values: ", people_df.isna().sum().sum())

# Check duplicate rows
print("Total duplicate rows: ", people_df.duplicated().sum())

# Count unique regions and regional managers
print("Unique Regions: ", people_df['Region'].nunique())
print("Unique Regional Managers: ", people_df['Regional Manager'].nunique())

# Evaluate potential primary keys
print("Is Region unique: ", people_df['Region'].is_unique)
print("Is Regional Manager unique: ", people_df['Regional Manager'].is_unique)

# Returns Worksheet

# Load the Returns worksheet
returns_df = pd.read_excel(workbook, sheet_name="Returns")

# Header
print("\n--- Returns Worksheet ---")

# Display the first five records
print(returns_df.head())

# Display dimensions
print("Total rows: ", returns_df.shape[0])
print("Total columns: ", returns_df.shape[1])

# Display column names and data types
print("Column Names: \n", returns_df.columns)
print("Data Types: \n", returns_df.dtypes)

# Returns Data Quality Assessment

# Check missing values by column
print("Missing values by column: \n", returns_df.isna().sum())

# Check total missing values
print("Total missing values: ", returns_df.isna().sum().sum())

# Check duplicate rows
print("Total duplicate rows: ", returns_df.duplicated().sum())

# Count unique Order IDs
print("Unique Order IDs: ", returns_df['Order ID'].nunique())

# Evaluate potential primary key
print("Is Order ID unique: ", returns_df['Order ID'].is_unique)

# Identify distinct return status values
print("Distinct Return Status Values: ", returns_df['Returned'].unique())

# Count occurrences of each return status
print("Return Status Counts: \n", returns_df['Returned'].value_counts())

# Relationship Validation

# Header
print("\n--- Relationship Validation ---")

# Count order line items with unmatched regions
print("Order Line Items With Unmatched Regions: ", (~orders_df['Region'].isin(people_df['Region'])).sum())

# Count returned Order IDs missing from Orders
print("Returned Order IDs Missing From Orders: ", (~returns_df["Order ID"].isin(orders_df["Order ID"])).sum())

# Calculate order return rate
unique_returns = returns_df['Order ID'].nunique()
unique_orders = orders_df['Order ID'].nunique()
order_return_rate = unique_returns / unique_orders * 100
print(f"Order Return Rate: {order_return_rate:.2f}%")