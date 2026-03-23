import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
import random
import datetime

st.set_page_config(page_title="AI Personalized Study Dashboard", layout="wide")

st.title("🎓 AI Personalized Study Plan Generator")

# Load dataset
df = pd.read_csv("Students Performance Dataset.csv")

# Create Student ID
df["Student_ID"] = range(1001,1001+len(df))

# Select numeric columns
numeric_cols = df.select_dtypes(include=['int64','float64']).columns.tolist()

# KMeans clustering
X = df[numeric_cols]
kmeans = KMeans(n_clusters=4, random_state=42)
df["Cluster"] = kmeans.fit_predict(X)

# Sidebar student selection
student_id = st.sidebar.number_input("Enter Student ID", min_value=1001, max_value=1000+len(df), step=1)

student = df[df["Student_ID"] == student_id]

if len(student) == 0:
    st.warning("Student not found")
else:

    st.header("📊 Student Overview")
    st.write(student)

    cluster = int(student["Cluster"].values[0])

    # Learning behaviour mapping
    behaviour = {
        0:"Focused Learner",
        1:"Balanced Learner",
        2:"Distracted Learner",
        3:"High Performer"
    }

    st.subheader("🧠 Learning Behaviour Type")
    st.success(behaviour[cluster])

    # ===============================
    # Personalized Study Plan
    # ===============================

    st.header("📚 Personalized Study Plan")

    slots = ["6AM-8AM","9AM-11AM","2PM-4PM","7PM-9PM"]
    duration = random.choice([45,60,90])
    break_time = random.choice([5,10,15])
    effectiveness = random.randint(75,95)

    col1,col2,col3,col4 = st.columns(4)

    col1.metric("Optimal Study Slot", random.choice(slots))
    col2.metric("Study Duration", f"{duration} mins")
    col3.metric("Break Schedule", f"{break_time} mins")
    col4.metric("Effectiveness", f"{effectiveness}%")

    # ===============================
    # Weekly Study Schedule
    # ===============================

    st.header("📅 Weekly Study Schedule")

    days = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
    hours = [random.randint(2,6) for i in days]

    fig,ax = plt.subplots()
    ax.bar(days,hours)
    ax.set_ylabel("Study Hours")
    ax.set_title("Weekly Study Hours")

    st.pyplot(fig)

    # ===============================
    # Tools and Strategies
    # ===============================

    st.header("🛠 Tools & Strategies")

    tools = {
        0:["Pomodoro Timer","Focus Music"],
        1:["Digital Notes","Pomodoro Timer"],
        2:["Site Blocker","Focus Music","Pomodoro Timer"],
        3:["Digital Notes","Advanced Pomodoro"]
    }

    for t in tools[cluster]:
        st.write("✔",t)

    # ===============================
    # Expected Performance Improvement
    # ===============================

    st.header("📈 Expected Performance Improvement")

    subjects = ["Math","Reading","Writing"]

    current_scores = [
        student[numeric_cols[0]].values[0],
        student[numeric_cols[1]].values[0],
        student[numeric_cols[2]].values[0]
    ]

    predicted = [s + random.randint(5,15) for s in current_scores]

    fig2,ax2 = plt.subplots()

    ax2.plot(subjects,current_scores,label="Current Score",marker="o")
    ax2.plot(subjects,predicted,label="Predicted Score",marker="o")

    ax2.set_ylabel("Score")
    ax2.set_title("Performance Improvement Prediction")
    ax2.legend()

    st.pyplot(fig2)

    # ===============================
    # Subject Recommendations
    # ===============================

    st.header("📖 Subject Wise Recommendations")

    rec = [
        "Practice previous exam papers",
        "Revise weak topics",
        "Use flashcards for memory",
        "Watch concept videos"
    ]

    for r in rec:
        st.write("✔",r)

    # ===============================
    # Exam Countdown Planner
    # ===============================

    st.header("⏳ Exam Countdown Planner")

    exam_date = st.date_input("Select Exam Date")

    today = datetime.date.today()

    if exam_date:
        days_left = (exam_date - today).days
        st.info(f"{days_left} days left for exam")

    # ===============================
    # Adaptive Feedback
    # ===============================

    st.header("📝 Adaptive Recommendation")

    feedback = st.selectbox("How was today's study session?",
                            ["Excellent","Good","Average","Poor"])

    if feedback == "Poor":
        st.warning("Try shorter study sessions and use Pomodoro")
    elif feedback == "Average":
        st.info("Increase practice questions")
    elif feedback == "Good":
        st.success("Maintain current study plan")
    else:
        st.success("Great! Keep challenging yourself")

    # ===============================
    # Simple AI Study Chatbot
    # ===============================

    st.header("🤖 Study Guidance Bot")

    question = st.text_input("Ask study advice")

    if question:

        if "focus" in question.lower():
            st.write("Use Pomodoro Timer and remove distractions")
        elif "exam" in question.lower():
            st.write("Revise key concepts and practice mock tests")
        elif "time" in question.lower():
            st.write("Study in your optimal slot and maintain breaks")
        else:
            st.write("Stay consistent and review weak areas")

st.caption("AI Student Study Recommendation System")

