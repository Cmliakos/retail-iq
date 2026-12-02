import pandas as pd

# Load the dataset
file_path = "data/raw/sample_superstore.xls"
workbook = pd.ExcelFile(file_path, engine="calamine")
print(workbook.sheet_names)