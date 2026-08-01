import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# ===========================
# Load Dataset
# ===========================
data = pd.read_csv("retail_hr_seasonal_labor_forecasting_80k.csv")

# ===========================
# Select Features and Target
# ===========================
X = data[['Projected_Order_Volume',
          'Avg_Orders_Per_Worker_Hr',
          'Shift_Duration_Hrs',
          'Calculated_Labor_Gap']]

y = data['Required_Seasonal_Headcount']

# ===========================
# Split Dataset
# ===========================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# ===========================
# Train Model
# ===========================
model = LinearRegression()
model.fit(X_train, y_train)

# ===========================
# Predict Test Data
# ===========================
y_pred = model.predict(X_test)

# ===========================
# Model Accuracy
# ===========================
accuracy = r2_score(y_test, y_pred)

print("=" * 50)
print("Seasonal Headcount Forecasting using Linear Regression")
print("=" * 50)
print(f"R2 Score : {accuracy:.4f}")

# ===========================
# Interactive Prediction
# ===========================
print("\nEnter Details to Predict Seasonal Headcount")

projected_order_volume = int(input("Projected Order Volume : "))
avg_orders_per_worker = float(input("Average Orders Per Worker Hour : "))
shift_duration = int(input("Shift Duration (Hours) : "))
labor_gap = int(input("Calculated Labor Gap : "))

new_data = [[
    projected_order_volume,
    avg_orders_per_worker,
    shift_duration,
    labor_gap
]]

prediction = model.predict(new_data)

print("\n====================================")
print(f"Predicted Seasonal Headcount : {round(prediction[0])} Employees")
print("====================================")

# ===========================
# Visualization
# ===========================
plt.figure(figsize=(8,6))

plt.scatter(
    y_test,
    y_pred,
    alpha=0.5,
    label="Predicted Values"
)

plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    color="red",
    linewidth=2,
    label="Perfect Prediction"
)

plt.xlabel("Actual Headcount")
plt.ylabel("Predicted Headcount")
plt.title("Actual vs Predicted Seasonal Headcount")
plt.legend()

plt.show()