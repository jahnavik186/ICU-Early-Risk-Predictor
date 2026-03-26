import joblib
import pandas as pd
import numpy as np                     # <-- add this
from sklearn.ensemble import GradientBoostingClassifier
from app.preprocess import compute_features

# Load ICU dataset (synthetic for demo)
df = pd.read_csv("app/synthetic_icu_data.csv")

X = []
y = []
for patient_id in df['patient_id'].unique():
    patient_df = df[df['patient_id'] == patient_id].sort_values('time')
    X.append(compute_features(patient_df))
    y.append(patient_df['deterioration'].iloc[-1])  # 1 = ICU deterioration event

X = np.array(X)
y = np.array(y)

model = GradientBoostingClassifier(n_estimators=200, random_state=42)
model.fit(X, y)

joblib.dump(model, "model/icu_risk_model.pkl")
print("Model saved to model/icu_risk_model.pkl")
