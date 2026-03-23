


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

