import streamlit as st
import pickle
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder

# Load model
with open("healthcare_model.pkl", "rb") as file:
    model = pickle.load(file)

# Load dataset to get encoders for categorical variables
df = pd.read_csv("hospital_readmission_dataset.csv")
df.dropna(inplace=True)

# Process dates
df['admission_date'] = pd.to_datetime(df['admission_date'], dayfirst=True)
df['admission_year'] = df['admission_date'].dt.year
df['admission_month'] = df['admission_date'].dt.month
df = df.drop('admission_date', axis=1)

# Create encoders for categorical columns
categorical_cols = ['season', 'gender', 'region', 'primary_diagnosis', 'treatment_type', 'insurance_type', 'discharge_disposition']
encoders = {}
for col in categorical_cols:
    le = LabelEncoder()
    le.fit(df[col])
    encoders[col] = le

st.title("Healthcare Risk & Hospital Readmission Prediction")

st.sidebar.header("Patient Information")

age = st.sidebar.number_input("Age", 1, 120, 50)
comorbidities = st.sidebar.number_input("Comorbidities Count", 0, 10, 2)
length_of_stay = st.sidebar.number_input("Length of Stay (days)", 1, 365, 7)
medications_count = st.sidebar.number_input("Number of Medications", 1, 50, 10)
followup_visits = st.sidebar.number_input("Follow-up Visits Last Year", 0, 20, 3)
prev_readmissions = st.sidebar.number_input("Previous Readmissions", 0, 10, 1)
readmission_risk_score = st.sidebar.number_input("Readmission Risk Score", 0.0, 100.0, 50.0)

season = st.sidebar.selectbox("Season", df['season'].unique())
gender = st.sidebar.selectbox("Gender", df['gender'].unique())
region = st.sidebar.selectbox("Region", df['region'].unique())
primary_diagnosis = st.sidebar.selectbox("Primary Diagnosis", df['primary_diagnosis'].unique())
treatment_type = st.sidebar.selectbox("Treatment Type", df['treatment_type'].unique())
insurance_type = st.sidebar.selectbox("Insurance Type", df['insurance_type'].unique())
discharge_disposition = st.sidebar.selectbox("Discharge Disposition", df['discharge_disposition'].unique())

# Get admission date
admission_date = st.sidebar.date_input("Admission Date")
admission_year = admission_date.year
admission_month = admission_date.month

if st.sidebar.button("Predict Readmission Risk"):
    # Create sample with EXACT features in EXACT order as training data
    sample = pd.DataFrame({
        "season": [encoders['season'].transform([season])[0]],
        "age": [age],
        "gender": [encoders['gender'].transform([gender])[0]],
        "region": [encoders['region'].transform([region])[0]],
        "primary_diagnosis": [encoders['primary_diagnosis'].transform([primary_diagnosis])[0]],
        "comorbidities_count": [comorbidities],
        "length_of_stay": [length_of_stay],
        "treatment_type": [encoders['treatment_type'].transform([treatment_type])[0]],
        "medications_count": [medications_count],
        "followup_visits_last_year": [followup_visits],
        "prev_readmissions": [prev_readmissions],
        "insurance_type": [encoders['insurance_type'].transform([insurance_type])[0]],
        "discharge_disposition": [encoders['discharge_disposition'].transform([discharge_disposition])[0]],
        "readmission_risk_score": [readmission_risk_score],
        "admission_year": [admission_year],
        "admission_month": [admission_month]
    })
    
    # Exact column order from training (matching the notebook's numeric_cols order)
    expected_cols = ['season', 'age', 'gender', 'region', 'primary_diagnosis', 'comorbidities_count', 
                     'length_of_stay', 'treatment_type', 'medications_count', 'followup_visits_last_year', 
                     'prev_readmissions', 'insurance_type', 'discharge_disposition', 'readmission_risk_score',
                     'admission_year', 'admission_month']
    sample = sample[expected_cols]
    
    try:
        prediction = model.predict(sample)
        probability = model.predict_proba(sample)
        
        st.divider()
        
        if prediction[0] == 1:
            st.error("⚠️ HIGH READMISSION RISK")
        else:
            st.success("✅ LOW READMISSION RISK")
        
        st.info(f"Risk Probability: {probability[0][1]:.2%}")
    except Exception as e:
        st.error(f"Prediction Error: {str(e)}")