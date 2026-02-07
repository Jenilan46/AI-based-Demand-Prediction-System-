import pandas as pd
import os

# Get absolute path of current file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Build correct path to CSV
file_path = os.path.join(BASE_DIR, "..", "data", "raw", "sales_data.csv")

# Load dataset
df = pd.read_csv(file_path)

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'])

print("Dataset Info:")
print(df.info())

print("\nFirst 5 Rows:")
print(df.head())

print("\nBasic Statistics:")
print(df.describe())
