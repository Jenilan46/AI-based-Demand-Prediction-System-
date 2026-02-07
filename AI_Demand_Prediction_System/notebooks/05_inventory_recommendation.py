import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(BASE_DIR, "..", "data", "processed", "demand_anomalies.csv")

df = pd.read_csv(data_path)

def recommend_inventory(row):
    if row['Anomaly'] == -1:
        return int(row['Rolling_7'] * 1.5)  # safety stock
    else:
        return int(row['Rolling_7'])

df['Recommended_Stock'] = df.apply(recommend_inventory, axis=1)

# Ensure the output directory exists
output_dir = os.path.join(BASE_DIR, "..", "data", "processed")
os.makedirs(output_dir, exist_ok=True)

output_path = os.path.join(output_dir, "inventory_recommendations.csv")
df.to_csv(output_path, index=False)

print("Inventory recommendations generated successfully!")
print(df[['Date', 'Product_ID', 'Sales_Quantity', 'Recommended_Stock']].tail())
