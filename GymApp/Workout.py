import streamlit as st

st.title("🏋️ Personalized Workout Plans")
goal = st.selectbox("Select your fitness goal:", ["Weight Gain", "Weight Loss", "Maintenance"])

if goal == "Weight Gain":
    st.header("💪 Weight Gain Workout")
    st.write("Recommended: 4–6 days/week")
    st.subheader("Gym Equipment")
    for w in ["Bench Press", "Squats", "Deadlift", "Lat Pulldown", "Bicep Curl"]*10:
        st.write(f"- {w}")
    st.subheader("Bodyweight Workouts")
    for w in ["Push-ups", "Pull-ups", "Dips", "Lunges", "Plank"]*5:
        st.write(f"- {w}")

elif goal == "Weight Loss":
    st.header("🏃 Weight Loss Workout")
    st.write("Recommended: 5–6 days/week")
    st.subheader("Gym Equipment")
    for w in ["Treadmill HIIT", "Elliptical", "Rowing Machine", "Cable Crunch", "Leg Press"]*10:
        st.write(f"- {w}")
    st.subheader("Bodyweight Workouts")
    for w in ["Burpees", "Jump Squats", "Mountain Climbers", "Push-ups", "Plank"]*5:
        st.write(f"- {w}")

else:
    st.header("⚖️ Maintenance Workout")
    st.write("Recommended: 3–4 days/week")
    st.subheader("Gym Equipment")
    for w in ["Bench Press", "Squat", "Deadlift", "Shoulder Press", "Lat Pulldown"]*10:
        st.write(f"- {w}")
    st.subheader("Bodyweight Workouts")
    for w in ["Push-ups", "Squats", "Lunges", "Plank", "Glute Bridge"]*5:
        st.write(f"- {w}")
