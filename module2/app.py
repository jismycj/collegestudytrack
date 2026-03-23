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