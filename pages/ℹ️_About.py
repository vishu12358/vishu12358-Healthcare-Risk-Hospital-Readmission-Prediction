import streamlit as st

st.set_page_config(
    page_title="About",
    page_icon="ℹ️",
    layout="wide"
)

st.title("ℹ️ About This Project")

st.markdown("---")

st.markdown("""
# 🏥 Healthcare Risk & Hospital Readmission Prediction

This project uses **Machine Learning** to predict whether a patient is likely
to be readmitted to the hospital after discharge.

The prediction helps healthcare professionals identify high-risk patients
early and improve patient care.
""")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:

    st.subheader("🎯 Project Objective")

    st.write("""
- Predict hospital readmission risk.
- Assist doctors with data-driven decisions.
- Improve patient outcomes.
- Reduce unnecessary hospital readmissions.
""")

with col2:

    st.subheader("🧠 Machine Learning")

    st.write("""
**Algorithm Used**

- Random Forest Classifier

**Target Variable**

- label

**Prediction Classes**

- 🟢 Low Risk
- 🔴 High Risk
""")

st.markdown("---")

st.subheader("📊 Dataset Information")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("Patients", "10,000+")

with c2:
    st.metric("Features", "16")

with c3:
    st.metric("Target", "Readmission")

st.markdown("---")

st.subheader("🛠️ Technologies Used")

tech1, tech2, tech3 = st.columns(3)

with tech1:
    st.success("""
Python

Pandas

NumPy
""")

with tech2:
    st.success("""
Scikit-learn

Streamlit

Joblib
""")

with tech3:
    st.success("""
Plotly

Matplotlib

Machine Learning
""")

st.markdown("---")

st.subheader("🚀 Project Workflow")

st.write("""
1. Patient Data Collection

2. Data Preprocessing

3. Feature Engineering

4. Model Training

5. Readmission Prediction

6. Risk Assessment

7. Clinical Decision Support
""")

st.markdown("---")

st.info(
    "⚠️ This prediction system is designed to assist healthcare professionals "
    "and should not replace medical judgment."
)

st.markdown(
    "<center><h4>Developed using ❤️ with Streamlit & Machine Learning</h4></center>",
    unsafe_allow_html=True,
)