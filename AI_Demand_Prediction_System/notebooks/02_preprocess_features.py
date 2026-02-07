import pandas as pd
import os

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_PATH = os.path.join(BASE_DIR, "..", "data", "raw", "sales_data.csv")
OUTPUT_PATH = os.path.join(BASE_DIR, "..", "data", "processed", "processed_sales_data.csv")

# Load data
df = pd.read_csv(INPUT_PATH)

# Clean up column names
df.columns = df.columns.str.strip()  # remove spaces
df.columns = df.columns.str.replace(r'\(.*\)', '', regex=True)  # remove units like (°C)
df.columns = df.columns.str.replace('%', '', regex=True)        # remove % signs

# Validate required columns
required_cols = [
    'Date', 'Product_ID', 'Sales_Quantity',
    'Price', 'Discount', 'Is_Festival', 'Temperature'
]
for col in required_cols:
    if col not in df.columns:
        raise ValueError(f"CSV must contain '{col}' column")

# Parse Date column
df['Date'] = pd.to_datetime(df['Date'])

# Sort by date
df = df.sort_values('Date')

# Feature Engineering
df['DayOfWeek'] = df['Date'].dt.dayofweek
df['Is_Weekend'] = df['DayOfWeek'].apply(lambda x: 1 if x >= 5 else 0)

# Lag Features
df['Sales_Lag_1'] = df['Sales_Quantity'].shift(1)
df['Sales_Lag_7'] = df['Sales_Quantity'].shift(7)

# Rolling Mean
df['Rolling_7'] = df['Sales_Quantity'].rolling(window=7).mean()

# Anomaly detection (based on deviation from rolling mean)
df['Anomaly'] = abs(df['Sales_Quantity'] - df['Rolling_7']) > 15

# Drop initial NaN rows (from lag and rolling calculations)
df = df.dropna()

# Save processed data
df.to_csv(OUTPUT_PATH, index=False)

print("Preprocessing completed successfully!")
print(df.head())


