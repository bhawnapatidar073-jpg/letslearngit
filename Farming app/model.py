import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import pickle

# Sample dataset (real project me CSV use karna)
data = {
    'N': [90, 85, 60, 45, 70],
    'P': [40, 42, 35, 30, 38],
    'K': [40, 43, 20, 25, 30],
    'temperature': [25, 28, 30, 22, 26],
    'humidity': [80, 75, 60, 70, 85],
    'rainfall': [200, 180, 150, 100, 220],
    'crop': ['Rice', 'Rice', 'Maize', 'Wheat', 'Rice']
}

df = pd.DataFrame(data)

X = df.drop('crop', axis=1)
y = df['crop']

model = DecisionTreeClassifier()
model.fit(X, y)

# Save model
pickle.dump(model, open('crop_model.pkl', 'wb'))

print("Model trained and saved!")