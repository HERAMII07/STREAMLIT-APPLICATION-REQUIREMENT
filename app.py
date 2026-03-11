import streamlit as st
import pandas as pd
import datetime

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Student Study Planner",
    page_icon="📚",
    layout="wide"
)

# ---------------- SESSION STORAGE ----------------
if "plans" not in st.session_state:
    st.session_state.plans = []

# ---------------- SIDEBAR ----------------
st.sidebar.title("📚 Study Planner")
st.sidebar.write("Organize your study and track productivity")

page = st.sidebar.radio(
    "Navigate",
    ["🏠 Home", "📝 Study Planner", "📊 Productivity Tracker", "⚙ Settings", "ℹ About"]
)

# ---------------- HOME ----------------
if page == "🏠 Home":

    st.title("📚 Student Study Planner")

    col1, col2 = st.columns([2,1])

    with col1:
        name = st.text_input("Enter your name")

        if name:
            st.success(f"Welcome {name}! Ready to start studying?")

        st.write("""
        This app helps you:

        • Plan your study schedule  
        • Track your productivity  
        • Improve your time management  
        """)

        if st.button("Start Planning 🚀"):
            st.info("Go to the Study Planner from the sidebar.")

    with col2:
        st.image("https://cdn-icons-png.flaticon.com/512/3135/3135755.png")

# ---------------- STUDY PLANNER ----------------
elif page == "📝 Study Planner":

    st.title("📝 Create Study Plan")

    with st.form("study_form"):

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

        submitted = st.form_submit_button("Save Study Plan")

        if submitted:

            new_plan = {
                "Subject": subject,
                "Difficulty": difficulty,
                "Hours": hours,
                "Date": date,
                "Time": time,
                "Method": ", ".join(method),
                "Focus": focus,
                "Notes": notes
            }

            st.session_state.plans.append(new_plan)
            st.success("✅ Study Plan Saved!")

    # Show saved plans
    if st.session_state.plans:

        st.subheader("📋 Your Study Plans")

        df = pd.DataFrame(st.session_state.plans)

        st.dataframe(df, use_container_width=True)

        st.download_button(
            "⬇ Download Study Plan",
            df.to_csv(index=False),
            "study_plans.csv",
            "text/csv"
        )

# ---------------- PRODUCTIVITY ----------------
elif page == "📊 Productivity Tracker":

    st.title("📊 Productivity Tracker")

    productivity = st.slider("Today's Productivity (%)",0,100)

    st.progress(productivity/100)

    mood = st.select_slider(
        "Mood Today",
        options=["😴","😐","🙂","🔥"]
    )

    tasks = st.number_input("Tasks Completed",0,20)

    st.metric("Tasks Completed", tasks)

    if st.checkbox("Show Study Chart"):

        data = pd.DataFrame({
            "Day":["Mon","Tue","Wed","Thu","Fri"],
            "Hours":[2,3,1,4,2]
        })

        st.bar_chart(data.set_index("Day"))

# ---------------- SETTINGS ----------------
elif page == "⚙ Settings":

    st.title("⚙ Settings")

    theme = st.selectbox("Theme",["Light","Dark"])

    notify = st.toggle("Enable Notifications")

    upload = st.file_uploader("Upload Study Materials")

    color = st.color_picker("Theme Color")

    st.info("Settings will apply on future versions.")

# ---------------- ABOUT ----------------
elif page == "ℹ About":

    st.title("ℹ About This App")

    st.write("""
    **Student Study Planner** helps students stay organized
    and improve productivity.

    ### Features
    - Study schedule planner
    - Productivity tracker
    - Study method selection
    - Downloadable study plans

    ### Target Users
    - College students
    - Senior high students

    ### Inputs
    - Subject
    - Study hours
    - Focus level
    - Productivity

    ### Outputs
    - Study schedule
    - Productivity charts
    - Progress tracking
    """)
