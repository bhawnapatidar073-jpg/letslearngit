import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from datetime import datetime

# Load dataset
data = pd.read_csv("expenses.csv")

# Convert date to datetime
data['date'] = pd.to_datetime(data['date'])

# Convert date to ordinal number (ML needs numbers)
data['date_ordinal'] = data['date'].map(datetime.toordinal)

# Input and Output for ML model
X = data[['date_ordinal']]
y = data['amount']

# Train the model
model = LinearRegression()
model.fit(X, y)

# Predict future expense (next 7 days)
future_dates = pd.date_range(start=data['date'].max(), periods=7)
future_ordinal = np.array([d.toordinal() for d in future_dates]).reshape(-1, 1)

predicted_expense = model.predict(future_ordinal)

# Display prediction
print("🔮 Predicted Expenses for Next 7 Days:")
for date, amount in zip(future_dates, predicted_expense):
    print(f"{date.date()} → ₹{int(amount)}")

# Visualization
plt.figure()
plt.plot(data['date'], data['amount'], label="Actual Expense")
plt.plot(future_dates, predicted_expense, linestyle='dashed', label="Predicted Expense")
plt.xlabel("Date")
plt.ylabel("Amount (₹)")
plt.title("AI Personal Expense Tracker with Prediction")
plt.legend()
plt.show()
