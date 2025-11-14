import streamlit as st
import numpy as np
import joblib
import os

st.set_page_config(page_title="🏋️ Gym Recommender", page_icon="💪", layout="centered")
st.title("🏋️ AI-Powered Gym & Meal Plan Recommender")

# ------------------------------
# LOAD MODEL
# ------------------------------
model_path = "gym_model.pkl"
if os.path.exists(model_path):
    model = joblib.load(model_path)
else:
    st.warning("⚠️ No trained model found.")
    model = None

# ------------------------------
# USER INPUTS
# ------------------------------
age = st.number_input("Age", min_value=10, max_value=80, value=25)
gender = st.selectbox("Gender", ["Male", "Female"])
height = st.number_input("Height (cm)", min_value=100, max_value=220, value=170)
weight = st.number_input("Weight (kg)", min_value=30, max_value=150, value=70)
activity = st.selectbox("Activity Level", ["Low", "Medium", "High"])
goal_choice = st.selectbox("Fitness Goal", ["Weight Loss", "Muscle Gain", "Maintenance"])

# Encode categorical inputs
gender_encoded = 1 if gender == "Male" else 0
activity_map = {"Low": 0, "Medium": 1, "High": 2}
activity_encoded = activity_map[activity]

# Dummy features for the model (match 22 features)
features = np.zeros((1, 22))
features[0, 0] = age
features[0, 1] = weight
features[0, 2] = height / 100
features[0, 15] = gender_encoded
features[0, 10] = activity_encoded

# ------------------------------
# PREDICTION
# ------------------------------
if st.button("🚀 Generate My Plan"):
    if model:
        try:
            prediction_numeric = model.predict(features)[0]

            # Map your goal (currently matches user choice)
            predicted_goal = goal_choice  

            # Recommend calories based on goal
            if predicted_goal == "Weight Loss":
                calories = weight * 22
            elif predicted_goal == "Muscle Gain":
                calories = weight * 28
            else:  # Maintenance
                calories = weight * 25

            # ✅ Store both in session_state
            st.session_state["goal"] = predicted_goal
            st.session_state["recommended_calories"] = calories

            # Show result
            st.success(f"✅ Predicted Goal: {predicted_goal}")
            st.info(f"🔥 Recommended Daily Calories: {calories} kcal")

        except Exception as e:
            st.error(f"❌ Prediction failed: {str(e)}")
    else:
        st.warning("⚠️ No model loaded, cannot predict.")

# ------------------------------
# Show basic metrics
# ------------------------------
st.markdown("### Your Metrics")
st.write(f"Age: {age} | Gender: {gender} | Height: {height} cm | Weight: {weight} kg | Activity: {activity}")
