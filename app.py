import streamlit as st
import pandas as pd
import joblib

# Load Model
model = joblib.load("calories_model.pkl")

# Page Configuration
st.set_page_config(
    page_title="Calories Burned Prediction",
    page_icon="🔥",
    layout="centered"
)

# Header
st.markdown("""
<h1 style='text-align:center;color:#FF5733;'>
🔥 Calories Burned Prediction System 🔥
</h1>

<h3 style='text-align:center;'>
🏃 AI Powered Fitness Calculator 💪
</h3>

<p style='text-align:center;'>
Predict your calories burned using Machine Learning 🤖
</p>

<hr>
""", unsafe_allow_html=True)

# Input Section
st.subheader("📝 Enter Your Details")

user_id = st.number_input(
    "🆔 Enter ID",
    min_value=0,
    step=1
)

gender = st.selectbox(
    "👤 Select Gender",
    ["male", "female"]
)

age = st.number_input(
    "🎂 Enter Age",
    min_value=1,
    max_value=100
)

height = st.number_input(
    "📏 Enter Height (cm)",
    min_value=100.0,
    max_value=250.0
)

weight = st.number_input(
    "⚖️ Enter Weight (kg)",
    min_value=20.0,
    max_value=200.0
)

duration = st.number_input(
    "⏱️ Exercise Duration (minutes)",
    min_value=1.0
)

heart_rate = st.number_input(
    "❤️ Heart Rate (bpm)",
    min_value=40.0,
    max_value=220.0
)

body_temp = st.number_input(
    "🌡️ Body Temperature (°C)",
    min_value=35.0,
    max_value=45.0,
    value=39.0
)

# Predict Button
if st.button("🔥 Predict Calories Burned"):

    gender_encoded = 1 if gender == "male" else 0

    user_data = pd.DataFrame({
        "id": [user_id],
        "Sex": [gender_encoded],
        "Age": [age],
        "Height": [height],
        "Weight": [weight],
        "Duration": [duration],
        "Heart_Rate": [heart_rate],
        "Body_Temp": [body_temp]
    })

    prediction = model.predict(user_data)[0]

    if prediction < 0:
        prediction = 0

    # Celebration Animation
    st.balloons()

    st.markdown("---")

    st.markdown("## 🎯 Prediction Result")

    st.metric(
        label="🔥 Calories Burned",
        value=f"{prediction:.2f} kcal"
    )

    # Activity Classification
    if prediction < 100:
        st.info("🚶 Light Activity Level")
        activity = "Light"

    elif prediction < 300:
        st.success("🏃 Moderate Activity Level")
        activity = "Moderate"

    elif prediction < 600:
        st.warning("🔥 High Activity Level")
        activity = "High"

    else:
        st.error("🏆 Extreme Activity Level")
        activity = "Extreme"

    st.markdown("---")

    st.markdown(f"""
### 📋 User Summary

👤 **Gender:** {gender.title()}

🎂 **Age:** {age} Years

📏 **Height:** {height} cm

⚖️ **Weight:** {weight} kg

⏱️ **Exercise Duration:** {duration} Minutes

❤️ **Heart Rate:** {heart_rate} bpm

🌡️ **Body Temperature:** {body_temp} °C

🏅 **Activity Level:** {activity}

---

# 🔥 Estimated Calories Burned

## {prediction:.2f} kcal

💪 Great job! Keep tracking your fitness journey.

🏃 Stay Active | 🥗 Eat Healthy | 😴 Sleep Well
""")

# Footer
st.markdown("""
<hr>

<center>
✨ Developed using Streamlit & Machine Learning ✨
</center>
""", unsafe_allow_html=True)