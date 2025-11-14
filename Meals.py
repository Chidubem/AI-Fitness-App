import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="🍎 Meal Plan", page_icon="🥗", layout="wide")
st.title("🍎 Personalized Meal Plan")

# ------------------------------
# Check if goal exists
# ------------------------------
if "goal" not in st.session_state:
    st.warning("Please go to the Home page and generate a recommendation first.")
else:
    goal = st.session_state["goal"]
    st.markdown(f"### Your Recommended Goal: {goal}")

    # Month & day selection
    month = st.selectbox("Select Month", [
        "January", "February", "March", "April", "May", "June", "July",
        "August", "September", "October", "November", "December"
    ])

    days_in_month = {
        "January": 31, "February": 28, "March": 31, "April": 30,
        "May": 31, "June": 30, "July": 31, "August": 31,
        "September": 30, "October": 31, "November": 30, "December": 31
    }

    day = st.selectbox("Select Day", range(1, days_in_month[month] + 1))

    # ------------------------------
    # Load meals from CSV
    # ------------------------------
    meals_df = pd.read_csv("meal_plan.csv")  # Make sure meal_plan.csv is in your folder

    # Filter based on goal
    if goal == "Weight Loss":
        filtered_meals = meals_df[meals_df['Type'] == 'Low-Calorie']
    elif goal == "Muscle Gain":
        filtered_meals = meals_df[meals_df['Type'] == 'High-Calorie']
    else:  # Maintenance
        filtered_meals = meals_df[meals_df['Type'] == 'Medium-Calorie']

    # Randomly select meals for the day
    breakfast = filtered_meals.sample(1)
    lunch = filtered_meals.sample(1)
    dinner = filtered_meals.sample(1)
    snack = filtered_meals.sample(1)

    # Combine into one DataFrame to display
    day_meals = pd.concat([breakfast, lunch, dinner, snack])
    day_meals.index = ["Breakfast", "Lunch", "Dinner", "Snack"]

    st.header(f"📅 {month} {day} - {goal} Meal Plan")
    st.table(day_meals[['Meal Name', 'Calories', 'Ingredients', 'Steps']])
