import os
import pandas as pd

def preprocess_sales_data(raw_filename):
    # Build paths
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    raw_path = os.path.join(base_dir, 'data', 'raw', raw_filename)

    # Try reading the CSV and parsing Date column
    try:
        df = pd.read_csv(raw_path, parse_dates=['Date'])
    except FileNotFoundError:
        raise ValueError(f"File '{raw_filename}' not found in data/raw/")
    except Exception as e:
        raise ValueError(f"Error reading '{raw_filename}': {e}")

    # Clean up column names
    df.columns = df.columns.str.strip()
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

    # Fill missing values with 0
    df = df.fillna(0)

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

    # Anomaly detection
    df['Anomaly'] = abs(df['Sales_Quantity'] - df['Rolling_7']) > 15

    # Recommendation logic
    def recommend(row):
        if row['Anomaly'] and row['Is_Festival'] == 1:
            return "Increase stock"
        elif row['Anomaly'] and row['Sales_Quantity'] < row['Rolling_7']:
            return "Decrease stock"
        else:
            return "Maintain stock"

    df['Recommend_Stock'] = df.apply(recommend, axis=1)

    # Drop initial NaN rows (from lag and rolling calculations)
    df = df.dropna()

    # Save processed file
    processed_path = os.path.join(base_dir, 'data', 'processed', 'processed_sales.csv')
    df.to_csv(processed_path, index=False)

    print(f"Preprocessing complete. Processed file saved to {processed_path}")
    print(df.head())

    return df
