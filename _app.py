%%writefile app.py

import streamlit as st
import pandas as pd
import numpy as np 
import seaborn as sns
import matplotlib.pyplot as plt

import plotly.express as px

st.set_page_config(page_title="Student Data Dashboard", layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv("student_dataset.csv")

df = load_data()

st.title("Student Performance Analysis Dashboard")
st.write("Explore student study habits, attendance and academic performance.")

# Sidebar filters
st.sidebar.header("Filters")

placement = st.sidebar.multiselect(
    "Placement Status",
    options=df["placement_status"].unique(),
    default=df["placement_status"].unique()
)

hours = st.sidebar.slider(
    "Study Hours",
    int(df["study_hours"].min()),
    int(df["study_hours"].max()),
    (int(df["study_hours"].min()), int(df["study_hours"].max()))
)

filtered = df[
    (df["placement_status"].isin(placement)) &
    (df["study_hours"].between(hours[0], hours[1]))
]

# Key numbers
st.subheader("Key Performance Indicators")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Students", len(filtered))
c2.metric("Average Exam Score", round(filtered["exam_score"].mean(), 2))
c3.metric("Average Attendance", round(filtered["attendance"].mean(), 2))
c4.metric("Average Study Hours", round(filtered["study_hours"].mean(), 2))

# Graph 1
st.subheader("1. Exam Score Distribution")
fig1 = px.histogram(filtered, x="exam_score", title="Distribution of Exam Scores")
st.plotly_chart(fig1, use_container_width=True)

# Graph 2
st.subheader("2. Placement Status")
fig2 = px.bar(filtered["placement_status"].value_counts().reset_index(),
              x="placement_status", y="count",
              title="Students by Placement Status")
st.plotly_chart(fig2, use_container_width=True)

# Graph 3
st.subheader("3. Study Hours vs Exam Score")
fig3 = px.scatter(filtered, x="study_hours", y="exam_score",
                  title="Study Hours vs Exam Score")
st.plotly_chart(fig3, use_container_width=True)

# Graph 4
st.subheader("4. Correlation Heatmap")
numeric = filtered.select_dtypes(include="number")
fig4 = px.imshow(numeric.corr(), text_auto=True,
                 title="Correlation Between Numerical Variables")
st.plotly_chart(fig4, use_container_width=True)

# Graph 5
st.subheader("5. Exam Score by Placement")
fig5 = px.box(filtered, x="placement_status", y="exam_score",
              title="Exam Scores by Placement Status")
st.plotly_chart(fig5, use_container_width=True)

# Findings
st.subheader("Key Findings")
st.write("1. Study hours can be compared with exam scores.")
st.write("2. Attendance can be explored alongside academic performance.")
st.write("3. Exam scores can be compared between placed and not-placed students.")

# Raw data
if st.checkbox("Show Raw Data"):
    st.dataframe(filtered)
