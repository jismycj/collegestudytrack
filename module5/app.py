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