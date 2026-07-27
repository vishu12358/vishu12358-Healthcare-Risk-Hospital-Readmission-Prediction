import streamlit as st
# from src.pdf_report import generate_report
st.set_page_config(
    page_title="Patient Readmission Prediction",
    page_icon="🤖",
    layout="wide"
)
import pandas as pd
import joblib
from sklearn.preprocessing import LabelEncoder
model = joblib.load("healthcare_model.pkl")
df = pd.read_csv("hospital_readmission_dataset.csv")
categorical_cols = [
    "season",
    "gender",
    "region",
    "primary_diagnosis",
    "treatment_type",
    "insurance_type",
    "discharge_disposition"
]

encoders = {}

for col in categorical_cols:
    encoder = LabelEncoder()
    encoder.fit(df[col])
    encoders[col] = encoder
st.title("🤖 AI Patient Readmission Prediction")

st.markdown("""
Enter the patient's medical information below.  
The AI model will predict whether the patient is at **High Risk** or **Low Risk** of hospital readmission.
""")

st.divider()

with st.form("prediction_form"):

    st.subheader("🩺 Patient Information")

    col1, col2 = st.columns(2)

    with col1:

        season = st.selectbox(
            "Season",
            sorted(df["season"].unique())
        )

        age = st.number_input(
            "Age",
            min_value=0,
            max_value=120,
            value=45
        )

        gender = st.selectbox(
            "Gender",
            sorted(df["gender"].unique())
        )

        region = st.selectbox(
            "Region",
            sorted(df["region"].unique())
        )

        diagnosis = st.selectbox(
            "Primary Diagnosis",
            sorted(df["primary_diagnosis"].unique())
        )

        comorbidities = st.number_input(
            "Comorbidities Count",
            min_value=0,
            max_value=20,
            value=2
        )

        length = st.number_input(
            "Length of Stay",
            min_value=1,
            max_value=100,
            value=5
        )
        admission_year = st.number_input(
    "Admission Year",
    min_value=2020,
    max_value=2035,
    value=2024
)

    admission_month = st.selectbox(
         "Admission Month",
         list(range(1, 13))
)

    with col2:

        treatment = st.selectbox(
            "Treatment Type",
            sorted(df["treatment_type"].unique())
        )

        medications = st.number_input(
            "Medication Count",
            min_value=0,
            max_value=50,
            value=5
        )

        followup = st.number_input(
            "Follow-up Visits (Last Year)",
            min_value=0,
            max_value=20,
            value=2
        )

        previous = st.number_input(
            "Previous Readmissions",
            min_value=0,
            max_value=20,
            value=0
        )

        insurance = st.selectbox(
            "Insurance Type",
            sorted(df["insurance_type"].unique())
        )

        discharge = st.selectbox(
            "Discharge Disposition",
            sorted(df["discharge_disposition"].unique())
        )

        risk_score = st.slider(
            "Readmission Risk Score",
            min_value=0,
            max_value=100,
            value=50
        )

    submitted = st.form_submit_button(
        "🔍 Predict Readmission Risk",
        use_container_width=True
    )
if submitted:
    season = encoders["season"].transform([season])[0]
    gender = encoders["gender"].transform([gender])[0]
    region = encoders["region"].transform([region])[0]
    diagnosis = encoders["primary_diagnosis"].transform([diagnosis])[0]
    treatment = encoders["treatment_type"].transform([treatment])[0]
    insurance = encoders["insurance_type"].transform([insurance])[0]
    discharge = encoders["discharge_disposition"].transform([discharge])[0]
    input_df = pd.DataFrame({
    "season": [season],
    "age": [age],
    "gender": [gender],
    "region": [region],
    "primary_diagnosis": [diagnosis],
    "comorbidities_count": [comorbidities],
    "length_of_stay": [length],
    "treatment_type": [treatment],
    "medications_count": [medications],
    "followup_visits_last_year": [followup],
    "prev_readmissions": [previous],
    "insurance_type": [insurance],
    "discharge_disposition": [discharge],
    "readmission_risk_score": [risk_score],
    "admission_year": [admission_year],
    "admission_month": [admission_month]
    })
    prediction = model.predict(input_df)[0]
st.divider()
st.subheader("📋 Patient Summary")
st.dataframe(input_df, use_container_width=True)
with st.spinner("Analyzing patient data..."):

        prediction = model.predict(input_df)[0]

        probabilities = model.predict_proba(input_df)[0]

        high_risk_probability = probabilities[1] * 100

        low_risk_probability = probabilities[0] * 100
st.divider()
st.subheader("🤖 AI Prediction")
if prediction == 1:

    st.error("🔴 High Risk of Hospital Readmission")
    st.metric(
        "Confidence",
         f"{high_risk_probability:.2f}%"
        )
    st.progress(high_risk_probability / 100)
else:

        st.success("🟢 Low Risk of Hospital Readmission")

        st.metric(
            "Confidence",
            f"{low_risk_probability:.2f}%"
        )

        st.progress(low_risk_probability / 100)
# pdf = generate_report(
    # patient_info,
    # "High Risk" if prediction == 1 else "Low Risk",
    # confidence,
# )

# st.download_button(
#     label="📄 Download Prediction Report",
#     data=pdf,
#     file_name="Patient_Prediction_Report.pdf",
#     mime="application/pdf",
# )