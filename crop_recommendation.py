import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv("crop_recommendation.csv")
print("Available columns:", df.columns)


X = df[['Temperature', 'pH_Value']]
y = df['Crop']


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)


model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)


y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f" Model Accuracy with limited inputs: {accuracy * 100:.2f}%")


def predict_crop():
    print("\nEnter the following details:")
    temperature = float(input("Temperature (°C): "))
    ph = float(input("pH value: "))

    data = np.array([[temperature, ph]])
    prediction = model.predict(data)
    print(f"\n Recommended Crop:-- {prediction[0]}")


predict_crop()
