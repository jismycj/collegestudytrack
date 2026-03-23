


import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page config
st.set_page_config(page_title="Student Performance Dashboard", layout="wide")

st.title("🎓 Student Performance Analysis Dashboard")

# File upload
uploaded_file = st.file_uploader("Upload Student Dataset CSV", type=["csv"])

if uploaded_file is not None:

    # Load dataset
    data = pd.read_csv(uploaded_file)
    data.columns = data.columns.str.strip()

    # =========================
    # Missing Value Analysis
    # =========================
    st.subheader("🔍 Missing Value Analysis")

    missing_values = data.isnull().sum()

    st.write("Missing values in each column:")
    st.dataframe(missing_values)

    # Visualization of missing values
    fig, ax = plt.subplots()
    missing_values.plot(kind="bar", ax=ax)

    ax.set_xlabel("Columns")
    ax.set_ylabel("Number of Missing Values")
    ax.set_title("Missing Values per Column")

    st.pyplot(fig)

    # =========================
    # Handle Missing Values
    # =========================
    numeric_columns = data.select_dtypes(include=['int64','float64']).columns
    categorical_columns = data.select_dtypes(include=['object']).columns

    for col in numeric_columns:
        data[col] = data[col].fillna(data[col].mean())

    for col in categorical_columns:
        data[col] = data[col].fillna(data[col].mode()[0])

    # =========================
    # Visualizations
    # =========================
    st.subheader("📊 Data Visualizations")

    col1, col2 = st.columns(2)

    # 1 Line Plot
    with col1:
        st.subheader("1️⃣ Midterm vs Final Score")

        fig, ax = plt.subplots()
        ax.plot(data['Midterm_Score'], data['Final_Score'])

        ax.set_xlabel("Midterm Score")
        ax.set_ylabel("Final Score")

        st.pyplot(fig)

    # 2 Scatter Plot
    with col2:
        st.subheader("2️⃣ Assignments vs Quizzes")

        fig, ax = plt.subplots()
        ax.scatter(data['Assignments_Avg'], data['Quizzes_Avg'])

        ax.set_xlabel("Assignments Avg")
        ax.set_ylabel("Quizzes Avg")

        st.pyplot(fig)

    # Row 2
    col3, col4 = st.columns(2)

    # 3 Histogram
    with col3:
        st.subheader("3️⃣ Total Score Distribution")

        fig, ax = plt.subplots()
        ax.hist(data['Total_Score'], bins=15)

        ax.set_xlabel("Total Score")
        ax.set_ylabel("Frequency")

        st.pyplot(fig)

    # 4 Bar Chart
    with col4:
        st.subheader("4️⃣ Average Score by Gender")

        avg_gender = data.groupby("Gender")[['Midterm_Score','Final_Score','Total_Score']].mean()

        fig, ax = plt.subplots()
        avg_gender.plot(kind="bar", ax=ax)

        ax.set_xlabel("Gender")
        ax.set_ylabel("Average Score")

        st.pyplot(fig)

    # Row 3
    col5, col6 = st.columns(2)

    # 5 Box Plot
    with col5:
        st.subheader("5️⃣ Final Score Spread")

        fig, ax = plt.subplots()
        ax.boxplot(data['Final_Score'])

        ax.set_ylabel("Final Score")

        st.pyplot(fig)

    # 6 Area Plot
    with col6:
        st.subheader("6️⃣ Sleep Hours Area Plot")

        fig, ax = plt.subplots()
        ax.fill_between(range(len(data)), data['Sleep_Hours_per_Night'])

        ax.set_xlabel("Students")
        ax.set_ylabel("Sleep Hours")

        st.pyplot(fig)

    # Row 4
    col7, col8 = st.columns(2)

    # 7 Pie Chart
    with col7:
        st.subheader("7️⃣ Gender Distribution")

        gender_count = data['Gender'].value_counts()

        fig, ax = plt.subplots()
        ax.pie(gender_count, labels=gender_count.index, autopct='%1.1f%%')

        st.pyplot(fig)

    # 8 Stress vs Score
    with col8:
        st.subheader("8️⃣ Stress Level vs Total Score")

        fig, ax = plt.subplots()
        ax.scatter(data['Stress_Level (1-10)'], data['Total_Score'])

        ax.set_xlabel("Stress Level")
        ax.set_ylabel("Total Score")

        st.pyplot(fig)

    # Dataset preview
    st.subheader("📄 Dataset Preview")
    st.dataframe(data.head())

else:
    st.info("Please upload a CSV file to start the dashboard.")
    module 2....

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
import numpy as np

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(page_title="Student Clustering Dashboard", layout="wide")

# =========================
# CUSTOM CSS (Lavender Theme)
# =========================
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #E6E6FA, #F3E8FF);
    }

    h1 {
        color: #6A0DAD;
        text-align: center;
        font-weight: bold;
    }

    h2, h3 {
        color: #4B0082;
    }

    .stButton>button {
        background-color: #9370DB;
        color: white;
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# =========================
# TITLE
# =========================
st.markdown("<h1>🎯 Student Behavior Clustering Dashboard</h1>", unsafe_allow_html=True)

# =========================
# LOAD DATA
# =========================
df = pd.read_csv("Students Performance Dataset.csv")

# =========================
# SELECT NUMERIC COLUMNS
# =========================
columns = df.select_dtypes(include=['int64','float64']).columns.tolist()

# =========================
# DATA PREVIEW
# =========================
st.subheader("📊 Dataset Preview")
st.dataframe(df.head())

# =========================
# AXIS SELECTION
# =========================
col1, col2 = st.columns(2)

with col1:
    x_axis = st.selectbox("📌 Select X Axis", columns)

with col2:
    y_axis = st.selectbox("📌 Select Y Axis", columns)

# =========================
# BUTTON
# =========================
if st.button("🚀 Generate Clusters"):

    # Prepare data
    data = df[[x_axis, y_axis]].dropna()

    # KMeans
    kmeans = KMeans(n_clusters=4, random_state=0)
    data["Cluster"] = kmeans.fit_predict(data)

    # =========================
    # SCATTER PLOT
    # =========================
    st.subheader("📍 Clustering Visualization")

    fig, ax = plt.subplots()

    for i in range(4):
        cluster = data[data["Cluster"] == i]
        ax.scatter(cluster[x_axis], cluster[y_axis], label=f"Cluster {i}")

    ax.set_xlabel(x_axis)
    ax.set_ylabel(y_axis)
    ax.set_title("Student Behavior Clustering")
    ax.legend()

    st.pyplot(fig)

    # =========================
    # CLUSTER DISTRIBUTION
    # =========================
    st.subheader("📊 Cluster Distribution")

    cluster_counts = data["Cluster"].value_counts()

    fig2, ax2 = plt.subplots()
    cluster_counts.plot(kind="bar", ax=ax2)

    ax2.set_xlabel("Cluster")
    ax2.set_ylabel("Number of Students")

    st.pyplot(fig2)

    # =========================
    # RADAR CHART
    # =========================
    st.subheader("🕸️ Cluster Characteristics (Radar Chart)")

    # Use all numeric columns for radar
    numeric_data = df[columns].dropna()

    kmeans_full = KMeans(n_clusters=4, random_state=0)
    numeric_data["Cluster"] = kmeans_full.fit_predict(numeric_data)

    means = numeric_data.groupby("Cluster").mean()

    categories = list(means.columns)
    N = len(categories)

    angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
    angles += angles[:1]

    fig3 = plt.figure(figsize=(6,6))
    ax3 = plt.subplot(111, polar=True)

    for i in range(4):
        values = means.loc[i].tolist()
        values += values[:1]

        ax3.plot(angles, values, label=f"Cluster {i}")
        ax3.fill(angles, values, alpha=0.1)

    ax3.set_xticks(angles[:-1])
    ax3.set_xticklabels(categories)
    ax3.set_title("Cluster Feature Comparison")

    ax3.legend(loc="upper right", bbox_to_anchor=(1.3, 1.1))

    st.pyplot(fig3)

# =========================
# FOOTER
# =========================
st.write("📌 Student Performance Clustering Analysis")
module3....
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
module 4...
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
from datetime import datetime

st.set_page_config(layout="wide")

st.title("Student Study Monitoring Dashboard")

# =============================
# SESSION STATE
# =============================

if "logs" not in st.session_state:
    st.session_state.logs = pd.DataFrame(columns=["Student","Study_Hours","Quiz"])

if "active_students" not in st.session_state:
    st.session_state.active_students = 0

if "study_sessions" not in st.session_state:
    st.session_state.study_sessions = 0

if "model_accuracy" not in st.session_state:
    st.session_state.model_accuracy = 0

if "last_retrain" not in st.session_state:
    st.session_state.last_retrain = "0"

if "dataset" not in st.session_state:
    st.session_state.dataset = None

# Layout
left, right = st.columns(2)

# =================================================
# STUDENT INTERFACE
# =================================================

with left:

    st.header("Student Interface")

    student = st.text_input("Student Name")
    hours = st.slider("Study Hours",1,12)
    quiz = st.slider("Quiz Score",0,100)

    if st.button("Save Log"):

        new_row = pd.DataFrame({
            "Student":[student],
            "Study_Hours":[hours],
            "Quiz":[quiz]
        })

        st.session_state.logs = pd.concat(
            [st.session_state.logs,new_row],
            ignore_index=True
        )

        st.session_state.study_sessions += 1
        st.session_state.active_students = st.session_state.logs["Student"].nunique()

        st.success("Study Log Saved")

    # =============================
    # RECOMMENDATION
    # =============================

    st.subheader("Study Recommendation")

    if len(st.session_state.logs) > 0:

        avg = st.session_state.logs["Quiz"].mean()

        if avg < 50:
            st.error("Increase study hours and review basics")
        elif avg < 75:
            st.warning("Practice quizzes daily")
        else:
            st.success("Excellent performance")

    # =============================
    # DUAL AXIS GRAPH
    # =============================

    st.subheader("Performance Graph (Dual Axis)")

    if len(st.session_state.logs) > 0:

        df = st.session_state.logs.copy()
        df["Session"] = range(1,len(df)+1)

        fig, ax1 = plt.subplots()

        ax2 = ax1.twinx()

        ax1.plot(df["Session"], df["Study_Hours"], marker="o", label="Study Hours")
        ax2.plot(df["Session"], df["Quiz"], marker="s", label="Quiz Score")

        ax1.set_xlabel("Session")
        ax1.set_ylabel("Study Hours")
        ax2.set_ylabel("Quiz Score")

        st.pyplot(fig)

# =================================================
# ADMIN PANEL
# =================================================

with right:

    st.header("Admin Panel")

    # =============================
    # CSV UPLOAD
    # =============================

    uploaded = st.file_uploader("Upload CSV Dataset",type=["csv"])

    if uploaded:

        data = pd.read_csv(uploaded)

        st.session_state.dataset = data

        st.success("Dataset Uploaded")

        st.write(data.head())

    # =============================
    # SYSTEM METRICS
    # =============================

    st.subheader("System Metrics")

    m1,m2,m3,m4 = st.columns(4)

    m1.metric("Active Students",st.session_state.active_students)
    m2.metric("Study Sessions",st.session_state.study_sessions)
    m3.metric("Model Accuracy",f"{st.session_state.model_accuracy}%")
    m4.metric("Last Retrain",st.session_state.last_retrain)

    # =============================
    # RETRAIN SECTION
    # =============================

    st.subheader("Model Retraining")

    if st.session_state.dataset is not None:

        df = st.session_state.dataset

        # Select only numeric columns
        numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()

        st.write("Select Training Inputs")

        X_cols = st.multiselect("Input Features (X)", numeric_cols)
        y_col = st.selectbox("Target Variable (Y)", numeric_cols)

        # QUICK RETRAIN
        if st.button("Quick Retrain"):

            if len(X_cols) > 0:

                X = df[X_cols]
                y = df[y_col]

                model = LinearRegression()
                model.fit(X,y)

                accuracy = model.score(X,y)

                st.session_state.model_accuracy = round(accuracy*100,2)
                st.session_state.last_retrain = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                st.success("Quick Retrain Completed")

            else:
                st.warning("Select input features")

        # FULL RETRAIN
        if st.button("Full Retrain"):

            if len(X_cols) > 0:

                X = df[X_cols]
                y = df[y_col]

                X_train,X_test,y_train,y_test = train_test_split(
                    X,y,test_size=0.2,random_state=None
                )

                model = LinearRegression()
                model.fit(X_train,y_train)

                predictions = model.predict(X_test)

                accuracy = r2_score(y_test,predictions)

                st.session_state.model_accuracy = round(accuracy*100,2)
                st.session_state.last_retrain = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                st.success("Full Retrain Completed")

            else:
                st.warning("Select input features")

    else:
        st.info("Upload dataset to enable retraining")