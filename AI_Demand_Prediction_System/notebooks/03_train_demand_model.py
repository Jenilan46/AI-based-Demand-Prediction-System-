import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
import joblib
import os
import numpy as np

# Load processed data
import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_path = os.path.join(BASE_DIR, "data", "processed", "processed_sales_data.csv")

df = pd.read_csv(data_path)
print("Dataset loaded successfully")


# Define features and target
X = df.drop(columns=['Sales_Quantity', 'Date', 'Product_ID'])
y = df['Sales_Quantity']

# Train-test split (time-aware)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=False
)

# Train model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print("Model Evaluation:")
print("MAE:", mae)
print("RMSE:", rmse)

# Save model
os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/demand_forecast_model.pkl")

print("Model trained and saved successfully!")
