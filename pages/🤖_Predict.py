import streamlit as st

st.title("🤖 Patient Risk Prediction")

age = st.number_input("Age", 1, 100)

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

st.number_input("Number of Lab Procedures")

st.number_input("Number of Medications")

st.number_input("Number of Diagnoses")

st.number_input("Time in Hospital")

if st.button("Predict Risk"):
    st.success("Prediction will be shown here.")