import streamlit as st
from PIL import Image

# ------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="Healthcare Risk Prediction",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------- CSS --------------------
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ------------------- LOGO --------------------
logo = Image.open("assets/images/logo.png")

# ------------------- SIDEBAR --------------------
with st.sidebar:
    st.image(logo, width=150)
    st.markdown("## Healthcare Risk Prediction")
    st.markdown("---")
    st.success("Machine Learning Dashboard")
    st.info("Predict Hospital Readmission Risk")

# ------------------- HERO --------------------
col1, col2 = st.columns([1.3,1])

with col1:

    st.markdown("""
    <h1 class='title'>
    🏥 Healthcare Risk & Hospital Readmission Prediction
    </h1>
    """, unsafe_allow_html=True)

    st.write("")

    st.markdown("""
Machine Learning powered system that predicts whether a patient is likely to be readmitted after discharge.

### Features

✅ Hospital Readmission Prediction

✅ Healthcare Analytics

✅ Model Performance

✅ Interactive Dashboard

✅ Machine Learning Insights
""")

    st.button("🚀 Start Prediction")

with col2:

    st.image("assets/images/hero_doctor.png")

st.divider()

st.subheader("📊 Dashboard Overview")

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.metric("Patients", "2,000", "+14")

with c2:
    st.metric("High Risk", "417", "-8")

with c3:
    st.metric("Low Risk", "1,583", "+22")

with c4:
    st.metric("Model Accuracy", "91.4%", "+0.8%")

st.write("")
st.subheader("📌 Project Overview")

col1,col2=st.columns([2,1])

with col1:

    st.markdown("""
Hospital readmission is one of the biggest challenges in healthcare.

This machine learning application helps hospitals identify patients who are at higher risk of readmission.

The model analyzes multiple clinical features and predicts whether a patient may require readmission, enabling healthcare providers to intervene early and improve patient outcomes.
""")

with col2:

    st.image("assets/images/hospital.png")