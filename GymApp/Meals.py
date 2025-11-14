import streamlit as st

st.title("🍽️ Full Meal Plans")
goal = st.selectbox("Select your goal:", ["Weight Gain", "Weight Loss", "Maintenance"])

st.write(f"Showing meals for **{goal}**")

if goal == "Weight Gain":
    st.subheader("Breakfast")
    for meal in ["Oatmeal with peanut butter", "Eggs with toast", "Banana smoothie"]*50:
        st.write(f"- {meal}")
    st.subheader("Lunch")
    for meal in ["Chicken with rice", "Beef stir-fry", "Quinoa salad"]*50:
        st.write(f"- {meal}")
    st.subheader("Dinner")
    for meal in ["Salmon with veggies", "Pasta with chicken", "Tofu stir-fry"]*50:
        st.write(f"- {meal}")

elif goal == "Weight Loss":
    st.subheader("Breakfast")
    for meal in ["Oatmeal with berries", "Greek yogurt with fruits", "Green smoothie"]*50:
        st.write(f"- {meal}")
    st.subheader("Lunch")
    for meal in ["Grilled chicken salad", "Vegetable soup", "Quinoa & veggies"]*50:
        st.write(f"- {meal}")
    st.subheader("Dinner")
    for meal in ["Steamed fish & salad", "Veggie stir-fry", "Chicken & broccoli"]*50:
        st.write(f"- {meal}")

else:  # Maintenance
    st.subheader("Breakfast")
    for meal in ["Oats with fruits", "Eggs & toast", "Smoothie bowl"]*50:
        st.write(f"- {meal}")
    st.subheader("Lunch")
    for meal in ["Balanced chicken & rice", "Fish & quinoa", "Veggie pasta"]*50:
        st.write(f"- {meal}")
    st.subheader("Dinner")
    for meal in ["Salmon & vegetables", "Chicken stir-fry", "Tofu & veggies"]*50:
        st.write(f"- {meal}")
