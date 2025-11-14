import streamlit as st
import pandas as pd
import calendar
from datetime import datetime
import random

st.set_page_config(page_title="🏋️ Workout Plan", page_icon="💪", layout="wide")
st.title("🏋️ Personalized Workout Planner")

# -------------------------------
# Load workout dataset
# -------------------------------
try:
    workout_df = pd.read_csv("workout_plan.csv")
except FileNotFoundError:
    st.error("⚠️ workout_plan.csv file not found. Please ensure it’s in your main app directory.")
    st.stop()

# Normalize column names
workout_df.columns = [c.strip().capitalize() for c in workout_df.columns]

# -------------------------------
# Workout Split Definitions
# -------------------------------
splits = {
    "Push/Pull/Legs (PPL)": {
        "Day 1": ["Chest", "Shoulders", "Triceps"],
        "Day 2": ["Back", "Biceps"],
        "Day 3": ["Quads", "Hamstrings", "Glutes", "Calves"],
        "Day 4": ["Rest"],
        "Day 5": ["Chest", "Shoulders", "Triceps"],
        "Day 6": ["Back", "Biceps"],
        "Day 7": ["Rest"],
    },
    "Upper/Lower Split": {
        "Day 1": ["Chest", "Back", "Shoulders", "Arms"],
        "Day 2": ["Quads", "Hamstrings", "Glutes", "Calves"],
        "Day 3": ["Rest"],
        "Day 4": ["Chest", "Back", "Shoulders", "Arms"],
        "Day 5": ["Quads", "Hamstrings", "Glutes", "Calves"],
        "Day 6": ["Rest"],
        "Day 7": ["Rest"],
    },
    "Full-Body Split": {
        "Day 1": ["Chest", "Back", "Legs", "Shoulders", "Arms"],
        "Day 2": ["Rest"],
        "Day 3": ["Chest", "Back", "Legs", "Shoulders", "Arms"],
        "Day 4": ["Rest"],
        "Day 5": ["Chest", "Back", "Legs", "Shoulders", "Arms"],
        "Day 6": ["Rest"],
        "Day 7": ["Rest"],
    },
    "Body Part Split (Bro Split)": {
        "Day 1": ["Chest"],
        "Day 2": ["Back"],
        "Day 3": ["Shoulders"],
        "Day 4": ["Arms"],
        "Day 5": ["Legs"],
        "Day 6": ["Rest"],
        "Day 7": ["Rest"],
    },
    "Antagonist/Agonist Split": {
        "Day 1": ["Chest", "Back"],
        "Day 2": ["Biceps", "Triceps"],
        "Day 3": ["Quads", "Hamstrings"],
        "Day 4": ["Rest"],
        "Day 5": ["Chest", "Back"],
        "Day 6": ["Biceps", "Triceps"],
        "Day 7": ["Rest"],
    },
    "Athletic/Functional Split": {
        "Day 1": ["Lower body strength"],
        "Day 2": ["Upper body power"],
        "Day 3": ["Agility", "Cardio", "Full-body"],
        "Day 4": ["Rest"],
        "Day 5": ["Lower body strength"],
        "Day 6": ["Upper body power"],
        "Day 7": ["Rest"],
    },
}

# -------------------------------
# Month, Week, and Split Selection
# -------------------------------
months = list(calendar.month_name[1:])
current_month = datetime.now().month - 1

selected_month = st.selectbox("🗓️ Select Month", months, index=current_month)
split_choice = st.selectbox("🏋️ Choose Workout Split", list(splits.keys()))
week_choice = st.selectbox("📅 Select Week", ["Week 1", "Week 2", "Week 3", "Week 4"])

st.markdown(f"### 💪 {split_choice} – {selected_month}, {week_choice}")

# -------------------------------
# Display Weekly Plan
# -------------------------------
selected_split = splits[split_choice]
week_days = list(selected_split.keys())

for day in week_days:
    muscles = selected_split[day]
    with st.expander(f"📅 {day} — {', '.join(muscles)}"):
        if "Rest" in muscles:
            st.info("😌 Rest & Recovery Day — take it easy and focus on stretching, hydration, and recovery.")
        else:
            day_exercises_list = []

            for muscle in muscles:
                filtered = workout_df[workout_df["Target muscle"].str.contains(muscle, case=False, na=False)]
                if not filtered.empty:
                    # Bro Split: allow up to 8 exercises for a single body part
                    if split_choice == "Body Part Split (Bro Split)":
                        sample_size = min(len(filtered), 8)
                    else:
                        # Multi-muscle days: pick 2-3 per muscle
                        max_sample = min(len(filtered), 3)
                        sample_size = random.randint(2, max_sample) if max_sample >= 2 else max_sample
                    sampled = filtered.sample(n=sample_size)
                    day_exercises_list.append(sampled)

            if day_exercises_list:
                # Combine all muscle exercises and remove duplicates
                day_exercises = pd.concat(day_exercises_list).drop_duplicates()
                # Limit total exercises to 8 per day for multi-muscle splits
                if split_choice != "Body Part Split (Bro Split)" and len(day_exercises) > 8:
                    day_exercises = day_exercises.sample(n=8)
                
                st.dataframe(
                    day_exercises[["Workout name", "Category", "Target muscle", "Instructions"]],
                    use_container_width=True,
                    hide_index=True
                )
            else:
                st.warning(f"No exercises found for {', '.join(muscles)} in workout_plan.csv")

st.success(f"🏁 {split_choice} ready for **{selected_month} – {week_choice}**! Stay consistent 💥")
