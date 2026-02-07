import pandas as pd
from sklearn.ensemble import IsolationForest
import os

# --------------------------------------------------
# 1. Resolve paths safely using BASE_DIR
# --------------------------------------------------

# Directory of this file → notebooks/
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Project root → AI_Demand_Prediction_System/
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, ".."))

# data/processed directory
DATA_PROCESSED_DIR = os.path.join(PROJECT_ROOT, "data", "processed")

# Ensure processed directory exists
os.makedirs(DATA_PROCESSED_DIR, exist_ok=True)

# --------------------------------------------------
# 2. Load processed sales data
# --------------------------------------------------

data_path = os.path.join(DATA_PROCESSED_DIR, "processed_sales_data.csv")
df = pd.read_csv(data_path)

# --------------------------------------------------
# 3. Anomaly detection using Sales_Quantity
# --------------------------------------------------

X = df[['Sales_Quantity']]

model = IsolationForest(
    contamination=0.1,
    random_state=42
)

df['Anomaly'] = model.fit_predict(X)
# -1 = anomaly, 1 = normal

# --------------------------------------------------
# 4. Save output
# --------------------------------------------------

output_path = os.path.join(DATA_PROCESSED_DIR, "demand_anomalies.csv")
df.to_csv(output_path, index=False)

print("Anomaly detection completed successfully!")
print(df['Anomaly'].value_counts())


