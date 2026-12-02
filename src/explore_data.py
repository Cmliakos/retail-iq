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