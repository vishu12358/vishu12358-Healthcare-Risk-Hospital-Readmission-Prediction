import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder

# Load and process exactly as in notebook
df = pd.read_csv("hospital_readmission_dataset.csv")
print("Original columns:", df.columns.tolist())

df = df.drop("patient_id", axis=1, errors="ignore")
df.dropna(inplace=True)

df['admission_date'] = pd.to_datetime(df['admission_date'], dayfirst=True)
df['admission_year'] = df['admission_date'].dt.year
df['admission_month'] = df['admission_date'].dt.month
df = df.drop('admission_date', axis=1)

categorical_cols = ['season', 'gender', 'region', 'primary_diagnosis', 'treatment_type', 'insurance_type', 'discharge_disposition']

for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])

y = df["label"]
X = df.drop("label", axis=1)

# Check numeric columns only
numeric_cols = X.select_dtypes(include=[np.number]).columns.tolist()
print("\nNumeric columns used in training:")
for i, col in enumerate(numeric_cols):
    print(f"  {i}: {col}")
print(f"\nTotal features: {len(numeric_cols)}")
