import streamlit as st
import pandas as pd
import plotly.express as px

# ----------------------------
# Page Config
# ----------------------------
st.set_page_config(
    page_title="Analytics",
    page_icon="📊",
    layout="wide"
)

# ----------------------------
# Load Dataset
# ----------------------------
df = pd.read_csv("hospital_readmission_dataset.csv")

# ----------------------------
# Page Title
# ----------------------------
st.title("📊 Healthcare Analytics Dashboard")
st.markdown("Real-time insights from the Hospital Readmission dataset.")

st.divider()

# ----------------------------
# KPI Calculations
# ----------------------------
total_patients = len(df)

high_risk = df[df["label"] == 1].shape[0]

low_risk = df[df["label"] == 0].shape[0]

average_age = round(df["age"].mean(), 1)

average_stay = round(df["length_of_stay"].mean(), 1)

average_risk = round(df["readmission_risk_score"].mean(), 2)

# ----------------------------
# KPI Cards
# ----------------------------
c1, c2, c3 = st.columns(3)

with c1:
    st.metric(
        "👥 Total Patients",
        f"{total_patients:,}"
    )

with c2:
    st.metric(
        "🔴 High Risk Patients",
        high_risk
    )

with c3:
    st.metric(
        "🟢 Low Risk Patients",
        low_risk
    )

c4, c5, c6 = st.columns(3)

with c4:
    st.metric(
        "🎂 Average Age",
        average_age
    )

with c5:
    st.metric(
        "🏥 Avg Stay (Days)",
        average_stay
    )

with c6:
    st.metric(
        "⚠ Avg Risk Score",
        average_risk
    )

st.divider()

label_counts = df["label"].value_counts().reset_index()
label_counts.columns = ["Readmission", "Count"]

label_counts["Readmission"] = label_counts["Readmission"].map({
    0: "Low Risk",
    1: "High Risk"
})

fig = px.pie(
    label_counts,
    names="Readmission",
    values="Count",
    hole=0.55,
    title="Readmission Distribution",
    color="Readmission",
    color_discrete_map={
        "High Risk": "#EF4444",
        "Low Risk": "#10B981"
    }
)

st.plotly_chart(fig, use_container_width=True)

diagnosis = (
    df[df["label"] == 1]
    .groupby("primary_diagnosis")
    .size()
    .reset_index(name="Patients")
    .sort_values("Patients", ascending=True)
)

fig = px.bar(
    diagnosis,
    x="Patients",
    y="primary_diagnosis",
    orientation="h",
    title="Top Diagnoses Causing Readmission",
    color="Patients",
)

st.plotly_chart(fig, use_container_width=True)

fig = px.histogram(
    df,
    x="age",
    nbins=20,
    title="Age Distribution",
    color_discrete_sequence=["#2563EB"]
)

st.plotly_chart(fig, use_container_width=True)

fig = px.histogram(
    df,
    x="readmission_risk_score",
    nbins=25,
    title="Risk Score Distribution",
    color_discrete_sequence=["#F97316"]
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# Age Distribution & Risk Score
# ==========================================

st.subheader("📈 Patient Demographics & Risk Analysis")

col1, col2 = st.columns(2)

# -----------------------------------------
# Age Distribution
# -----------------------------------------
with col1:

    fig = px.histogram(
        df,
        x="age",
        nbins=20,
        title="Age Distribution",
        color_discrete_sequence=["#2563EB"]
    )

    fig.update_layout(
        title_x=0.5,
        xaxis_title="Age",
        yaxis_title="Patients",
        bargap=0.08
    )

    st.plotly_chart(fig, use_container_width=True)


# -----------------------------------------
# Risk Score Distribution
# -----------------------------------------
with col2:

    fig = px.histogram(
        df,
        x="readmission_risk_score",
        nbins=20,
        title="Risk Score Distribution",
        color_discrete_sequence=["#EF4444"]
    )

    fig.update_layout(
        title_x=0.5,
        xaxis_title="Risk Score",
        yaxis_title="Patients",
        bargap=0.08
    )

    st.plotly_chart(fig, use_container_width=True)

    