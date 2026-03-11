import streamlit as st
import pandas as pd
import datetime

st.set_page_config(page_title="Student Study Planner", page_icon="📚", layout="wide")

page = st.sidebar.radio("Navigation", ["Home", "Study Planner", "Productivity Tracker", "Settings", "About"])

if page == "Home":
    st.title("📚 Student Study Planner App")

    name = st.text_input("Enter your name")

    if name:
        st.success(f"Hello {name}! Let's plan your study schedule.")

    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135755.png")

    st.button("Start Planning")

elif page == "Study Planner":
    st.title("📝 Study Planner")

    col1, col2 = st.columns(2)

    with col1:
        subject = st.text_input("Subject")
        difficulty = st.selectbox("Difficulty", ["Easy","Medium","Hard"])
        hours = st.slider("Study Hours",1,10)
        date = st.date_input("Study Date")

    with col2:
        time = st.time_input("Study Time")
        method = st.multiselect(
            "Study Method",
            ["Pomodoro","Flashcards","Practice Problems","Reading","Group Study"]
        )

        focus = st.radio("Focus Level",["Low","Medium","High"])

    notes = st.text_area("Notes")

    if st.button("Save Plan"):
        st.success("Study Plan Saved!")

elif page == "Productivity Tracker":

    st.title("📊 Productivity Tracker")

    productivity = st.slider("Today's Productivity",0,100)

    st.progress(productivity/100)

    mood = st.select_slider(
        "Mood",
        options=["😴","😐","🙂","🔥"]
    )

    tasks = st.number_input("Tasks Completed",0,20)

    if st.checkbox("Show Study Data"):
        df = pd.DataFrame({
            "Day":["Mon","Tue","Wed","Thu","Fri"],
            "Hours":[2,3,1,4,2]
        })
        st.dataframe(df)

elif page == "Settings":

    st.title("⚙ Settings")

    theme = st.selectbox("Theme",["Light","Dark"])

    notify = st.toggle("Enable Notifications")

    upload = st.file_uploader("Upload Study Files")

    color = st.color_picker("Theme Color")

elif page == "About":

    st.title("About This App")

    st.subheader("What the App Does")
    st.write("""
    This application helps students organize study schedules
    and track productivity.
    """)

    st.subheader("Target Users")
    st.write("""
    College students and senior high students who want
    to improve time management.
    """)

    st.subheader("Inputs Collected")
    st.write("""
    Name, subject, study hours, focus level,
    study methods and productivity levels.
    """)

    st.subheader("Outputs")
    st.write("""
    Study plan summary, productivity tracker
    and progress visualization.
    """)
