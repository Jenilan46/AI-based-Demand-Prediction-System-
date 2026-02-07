import os
import pandas as pd

def detect_anomalies():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    processed_path = os.path.join(base_dir, 'data', 'processed', 'processed_sales.csv')

    df = pd.read_csv(processed_path)

    # Ensure column exists
    if 'Sales_Quantity' not in df.columns:
        raise ValueError("CSV must contain 'Sales_Quantity' column")

    # Calculate threshold
    mean_val = df['Sales_Quantity'].mean()
    std_val = df['Sales_Quantity'].std()
    threshold = mean_val + 2 * std_val

    # Flag anomalies
    df['Anomaly'] = df['Sales_Quantity'] > threshold

    anomaly_path = os.path.join(base_dir, 'data', 'processed', 'sales_with_anomalies.csv')
    df.to_csv(anomaly_path, index=False)

    return df
