import os
import pandas as pd

def generate_inventory_recommendations():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    anomaly_path = os.path.join(base_dir, 'data', 'processed', 'sales_with_anomalies.csv')

    df = pd.read_csv(anomaly_path)

    if 'Anomaly' not in df.columns:
        raise ValueError("Anomaly column missing. Run detect_anomalies() first.")

    # Add recommendation
    df['Recommend_Stock'] = df['Anomaly'].apply(
        lambda x: 'Increase stock' if x else 'Maintain stock'
    )

    rec_path = os.path.join(base_dir, 'data', 'processed', 'inventory_recommendations.csv')
    df.to_csv(rec_path, index=False)

    return df
