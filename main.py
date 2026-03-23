import streamlit as st

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(page_title="Student Mega Dashboard", layout="wide")

# =========================
# CUSTOM CSS (🌸 Lavender Theme)
# =========================
st.markdown("""
    <style>
    body {
        background: linear-gradient(135deg, #E6E6FA, #D8BFD8);
    }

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

    .stMetric {
        background-color: #F8F0FF;
        padding: 10px;
        border-radius: 10px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
    }

    .stButton>button {
        background-color: #9370DB;
        color: white;
        border-radius: 10px;
    }

    .stSidebar {
        background-color: #E6E6FA;
    }
    </style>
""", unsafe_allow_html=True)

# =========================
# SIDEBAR
# =========================
st.sidebar.title("📌 Navigation")
module = st.sidebar.selectbox("Select Module", [
    "Module 1 - Performance Analysis",
    "Module 2 - Clustering",
    "Module 3 - AI Study Planner",
    "Module 4 - Monitoring System"
])

# ============================================================
# MODULE 1
# ============================================================
if module == "Module 1 - Performance Analysis":

    import pandas as pd
    import matplotlib.pyplot as plt

    st.markdown("<h1>🎓 Student Performance Dashboard</h1>", unsafe_allow_html=True)

    uploaded_file = st.file_uploader("📂 Upload CSV File", type=["csv"])

    if uploaded_file:

        data = pd.read_csv(uploaded_file)
        data.columns = data.columns.str.strip()

        st.subheader("🔍 Missing Value Analysis")
        missing_values = data.isnull().sum()
        st.dataframe(missing_values)

        fig, ax = plt.subplots()
        missing_values.plot(kind="bar", ax=ax)
        st.pyplot(fig)

        # Fill missing
        for col in data.select_dtypes(include=['number']):
            data[col].fillna(data[col].mean(), inplace=True)

        for col in data.select_dtypes(include=['object']):
            data[col].fillna(data[col].mode()[0], inplace=True)

        st.subheader("📊 Visual Insights")

        col1, col2 = st.columns(2)

        with col1:
            fig, ax = plt.subplots()
            ax.plot(data['Midterm_Score'], data['Final_Score'])
            ax.set_title("Midterm vs Final")
            st.pyplot(fig)

        with col2:
            fig, ax = plt.subplots()
            ax.scatter(data['Assignments_Avg'], data['Quizzes_Avg'])
            ax.set_title("Assignments vs Quizzes")
            st.pyplot(fig)

        col3, col4 = st.columns(2)

        with col3:
            fig, ax = plt.subplots()
            ax.hist(data['Total_Score'], bins=15)
            st.pyplot(fig)

        with col4:
            avg = data.groupby("Gender")[['Total_Score']].mean()
            fig, ax = plt.subplots()
            avg.plot(kind="bar", ax=ax)
            st.pyplot(fig)

        st.dataframe(data.head())

# ============================================================
# MODULE 2
# ============================================================
elif module == "Module 2 - Clustering":

    import pandas as pd
    import matplotlib.pyplot as plt
    from sklearn.cluster import KMeans

    st.markdown("<h1>📊 Student Clustering</h1>", unsafe_allow_html=True)

    df = pd.read_csv("Students Performance Dataset.csv")

    columns = df.select_dtypes(include=['number']).columns.tolist()

    x_axis = st.selectbox("X Axis", columns)
    y_axis = st.selectbox("Y Axis", columns)

    if st.button("✨ Generate Clusters"):

        data = df[[x_axis, y_axis]].dropna()

        kmeans = KMeans(n_clusters=4)
        data["Cluster"] = kmeans.fit_predict(data)

        fig, ax = plt.subplots()

        for i in range(4):
            cluster = data[data["Cluster"] == i]
            ax.scatter(cluster[x_axis], cluster[y_axis], label=f"C{i}")

        ax.legend()
        st.pyplot(fig)

# ============================================================
# MODULE 3
# ============================================================
elif module == "Module 3 - AI Study Planner":

    import pandas as pd
    import random

    st.markdown("<h1>🤖 AI Study Planner</h1>", unsafe_allow_html=True)

    df = pd.read_csv("Students Performance Dataset.csv")
    df["Student_ID"] = range(1001,1001+len(df))

    student_id = st.number_input("Enter Student ID", 1001, 1000+len(df))

    student = df[df["Student_ID"] == student_id]

    if len(student):

        st.success("Student Found ✅")
        st.dataframe(student)

        st.subheader("📅 Study Plan")

        col1,col2,col3 = st.columns(3)

        col1.metric("Slot", random.choice(["Morning","Evening"]))
        col2.metric("Duration", f"{random.randint(45,90)} mins")
        col3.metric("Effectiveness", f"{random.randint(80,95)}%")

        st.subheader("📈 Weekly Plan")

        import matplotlib.pyplot as plt
        days = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
        hours = [random.randint(2,6) for _ in days]

        fig, ax = plt.subplots()
        ax.bar(days, hours)
        st.pyplot(fig)

# ============================================================
# MODULE 4
# ============================================================
elif module == "Module 4 - Monitoring System":

    import pandas as pd
    import matplotlib.pyplot as plt

    st.markdown("<h1>📡 Monitoring Dashboard</h1>", unsafe_allow_html=True)

    if "logs" not in st.session_state:
        st.session_state.logs = pd.DataFrame(columns=["Student","Hours","Score"])

    name = st.text_input("Student Name")
    hours = st.slider("Study Hours",1,12)
    score = st.slider("Quiz Score",0,100)

    if st.button("💾 Save"):
        new = pd.DataFrame([[name,hours,score]], columns=["Student","Hours","Score"])
        st.session_state.logs = pd.concat([st.session_state.logs,new], ignore_index=True)

    if len(st.session_state.logs):

        st.subheader("📊 Progress")

        df = st.session_state.logs
        fig, ax = plt.subplots()
        ax.plot(df["Hours"], label="Hours")
        ax.plot(df["Score"], label="Score")
        ax.legend()
        st.pyplot(fig)