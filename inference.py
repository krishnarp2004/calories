import pandas as pd
import numpy as np
import joblib
import joblib
import pandas as pd

# Load saved model
model = joblib.load("calories_model.pkl")

print("===== Calories Prediction System =====")

# User inputs
id = int(input("Enter ID: "))
sex = input("Enter Gender (male/female): ").lower()
age = int(input("Enter Age: "))
height = float(input("Enter Height (cm): "))
weight = float(input("Enter Weight (kg): "))
duration = float(input("Enter Exercise Duration (minutes): "))
heart_rate = float(input("Enter Heart Rate: "))
body_temp = float(input("Enter Body Temperature: "))

# Convert gender to numeric
sex = 1 if sex == "male" else 0

# Create DataFrame
user_data = pd.DataFrame({
    'id': [id],
    'Sex': [sex],
    'Age': [age],
    'Height': [height],
    'Weight': [weight],
    'Duration': [duration],
    'Heart_Rate': [heart_rate],
    'Body_Temp': [body_temp]
})

# Predict
prediction = model.predict(user_data)

print("\n===== Prediction Result =====")
print(f"Estimated Calories Burned: {prediction[0]:.2f}")