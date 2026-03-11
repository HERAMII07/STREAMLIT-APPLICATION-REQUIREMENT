import streamlit as st
import pandas as pd
import datetime
import time
import random

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Ultimate Student Study Planner",
    page_icon="📚",
    layout="wide"
)

# ---------------- SESSION STORAGE ----------------
if "plans" not in st.session_state:
    st.session_state.plans = []

if "tasks" not in st.session_state:
    st.session_state.tasks = []

if "streak" not in st.session_state:
    st.session_state.streak = 0

if "productivity_log" not in st.session_state:
    st.session_state.productivity_log = []

# ---------------- SIDEBAR ----------------
st.sidebar.title("📚 Study Planner")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "📝 Study Planner",
        "✅ Task Manager",
        "🍅 Pomodoro Timer",
        "📊 Productivity Analytics",
        "⚙ Settings",
        "ℹ About"
    ]
)

st.sidebar.divider()

st.sidebar.metric("🔥 Study Streak", f"{st.session_state.streak} days")

st.sidebar.info("Stay consistent and keep your study streak alive!")

# ---------------- DASHBOARD ----------------
if page == "🏠 Dashboard":

    st.title("📚 Student Productivity Dashboard")

    name = st.text_input("Enter your name")

    if name:
        st.success(f"Welcome back {name}! Let's stay productive today.")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Study Plans", len(st.session_state.plans))
    col2.metric("Tasks Created", len(st.session_state.tasks))
    col3.metric("Current Streak", st.session_state.streak)

    st.divider()

    quote = random.choice([
        "Small progress is still progress.",
        "Consistency beats motivation.",
        "Study now, succeed later.",
        "Focus on your goals."
    ])

    st.info(f"💡 Motivation: {quote}")

    st.subheader("Quick Productivity Chart")

    if st.session_state.productivity_log:

        df = pd.DataFrame(st.session_state.productivity_log)

        st.line_chart(df.set_index("Date"))

# ---------------- STUDY PLANNER ----------------
elif page == "📝 Study Planner":

    st.title("📝 Study Planner")

    with st.form("study_form"):

        col1, col2 = st.columns(2)

        with col1:
            subject = st.text_input("Subject")
            difficulty = st.selectbox("Difficulty", ["Easy","Medium","Hard"])
            hours = st.slider("Study Hours",1,10)
            date = st.date_input("Study Date")

        with col2:
            time_input = st.time_input("Study Time")
            method = st.multiselect(
                "Study Method",
                ["Pomodoro","Flashcards","Practice Problems","Reading","Group Study"]
            )
            focus = st.radio("Focus Level",["Low","Medium","High"])

        notes = st.text_area("Notes")

        submitted = st.form_submit_button("Save Study Plan")

        if submitted:

            plan = {
                "Subject": subject,
                "Difficulty": difficulty,
                "Hours": hours,
                "Date": date,
                "Time": time_input,
                "Method": ", ".join(method),
                "Focus": focus,
                "Notes": notes
            }

            st.session_state.plans.append(plan)

            st.success("Study Plan Saved!")

    st.divider()

    if st.session_state.plans:

        st.subheader("📋 Your Study Plans")

        df = pd.DataFrame(st.session_state.plans)

        st.dataframe(df, use_container_width=True)

        st.download_button(
            "Download Study Plans",
            df.to_csv(index=False),
            "study_plans.csv"
        )

# ---------------- TASK MANAGER ----------------
elif page == "✅ Task Manager":

    st.title("Task Manager")

    task = st.text_input("New Task")

    if st.button("Add Task"):

        if task != "":
            st.session_state.tasks.append(
                {"task": task, "done": False}
            )

    st.subheader("Your Tasks")

    for i, t in enumerate(st.session_state.tasks):

        col1, col2 = st.columns([8,1])

        done = col1.checkbox(t["task"], value=t["done"], key=i)

        st.session_state.tasks[i]["done"] = done

        if done:
            st.session_state.streak += 1

# ---------------- POMODORO TIMER ----------------
elif page == "🍅 Pomodoro Timer":

    st.title("Pomodoro Study Timer")

    minutes = st.slider("Minutes",1,60,25)

    if st.button("Start Timer"):

        timer = minutes * 60

        progress_bar = st.progress(0)

        for i in range(timer):

            time.sleep(1)

            progress_bar.progress((i+1)/timer)

        st.success("Session Complete! Take a short break.")

# ---------------- PRODUCTIVITY ANALYTICS ----------------
elif page == "📊 Productivity Analytics":

    st.title("Productivity Analytics")

    productivity = st.slider("Today's Productivity (%)",0,100)

    mood = st.select_slider(
        "Mood",
        options=["😴","😐","🙂","🔥"]
    )

    tasks_completed = st.number_input("Tasks Completed",0,20)

    if st.button("Save Productivity Log"):

        log = {
            "Date": datetime.date.today(),
            "Productivity": productivity,
            "Tasks": tasks_completed
        }

        st.session_state.productivity_log.append(log)

        st.success("Productivity Saved")

    if st.session_state.productivity_log:

        df = pd.DataFrame(st.session_state.productivity_log)

        st.subheader("Productivity Chart")

        st.bar_chart(df.set_index("Date")["Productivity"])

        st.subheader("Tasks Completed")

        st.line_chart(df.set_index("Date")["Tasks"])

# ---------------- SETTINGS ----------------
elif page == "⚙ Settings":

    st.title("Settings")

    theme = st.selectbox("Theme",["Light","Dark"])

    notifications = st.toggle("Enable Notifications")

    color = st.color_picker("Theme Color")

    st.info("Settings will apply in future versions.")

# ---------------- ABOUT ----------------
elif page == "ℹ About":

    st.title("About This App")

    st.write("""
    The **Ultimate Student Study Planner** helps students stay organized,
    track productivity, and maintain focus during study sessions.

    Features included:

    • Study planner  
    • Task manager  
    • Pomodoro timer  
    • Productivity analytics  
    • Motivation quotes  
    • Study streak tracker  
    """)

    st.success("Built with Streamlit for students.")
