import streamlit as st
import pandas as pd
import plotly.express as px

# Page config
st.set_page_config(page_title="Heart Disease Dashboard", layout="wide")

# Load data
df = pd.read_csv("heart.csv")

# Title
st.title("❤️ Heart Disease Dashboard")

# Sidebar filters
st.sidebar.header("Filters")

sex_filter = st.sidebar.selectbox(
    "Select Sex",
    ["All", "Male", "Female"]
)

# Apply filter
filtered_df = df.copy()

if sex_filter == "Male":
    filtered_df = filtered_df[filtered_df["sex"] == 1]
elif sex_filter == "Female":
    filtered_df = filtered_df[filtered_df["sex"] == 0]

# KPIs
c1, c2, c3 = st.columns(3)

with c1:
    st.metric("Total Patients", len(filtered_df))

with c2:
    st.metric("Heart Disease", filtered_df["target"].sum())

with c3:
    st.metric("No Disease", (filtered_df["target"] == 0).sum())

st.divider()

# Charts layout
left, right = st.columns(2)

# Sex distribution
with left:
    st.subheader("Sex Distribution")
    sex_count = filtered_df["sex"].value_counts().reset_index()
    sex_count.columns = ["sex", "count"]
    sex_count["sex"] = sex_count["sex"].map({0: "Female", 1: "Male"})

    fig_sex = px.bar(
        sex_count,
        x="sex",
        y="count",
        title="Male vs Female",
        text="count"
    )
    st.plotly_chart(fig_sex, use_container_width=True)

# Target distribution
with right:
    st.subheader("Heart Disease Distribution")
    target_count = filtered_df["target"].value_counts().reset_index()
    target_count.columns = ["target", "count"]
    target_count["target"] = target_count["target"].map({0: "No Disease", 1: "Disease"})

    fig_target = px.pie(
        target_count,
        names="target",
        values="count",
        title="Heart Disease Ratio"
    )
    st.plotly_chart(fig_target, use_container_width=True)

st.divider()

# Age vs Max Heart Rate
st.subheader("Age vs Max Heart Rate")

fig_scatter = px.scatter(
    filtered_df,
    x="age",
    y="thalach",
    color="target",
    labels={"target": "Heart Disease"},
    title="Age vs Max Heart Rate"
)

st.plotly_chart(fig_scatter, use_container_width=True)

st.divider()

# Cholesterol distribution
st.subheader("Cholesterol Distribution")

fig_chol = px.histogram(
    filtered_df,
    x="chol",
    color="target",
    nbins=30,
    title="Cholesterol Levels"
)

st.plotly_chart(fig_chol, use_container_width=True)

st.divider()

# Data preview
st.subheader("Dataset Preview")
st.dataframe(filtered_df.head(20))
