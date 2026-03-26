import pandas as pd
import numpy as np

def generate_synthetic_icu_data(n_patients=500):
    records = []
    for pid in range(n_patients):
        timepoints = np.arange(0,24)  # 24 hours
        for t in timepoints:
            hr = np.random.normal(80,15)
            bp_sys = np.random.normal(120,15)
            bp_dia = np.random.normal(80,10)
            spo2 = np.random.normal(95,2)
            rr = np.random.normal(18,3)
            temp = np.random.normal(37,0.5)
            wbc = np.random.normal(7,2)
            creatinine = np.random.normal(1,0.2)
            lactate = np.random.normal(1.5,0.5)
            # Random deterioration label
            deterioration = 1 if np.random.rand() > 0.95 else 0
            records.append([pid,t,hr,bp_sys,bp_dia,spo2,rr,temp,wbc,creatinine,lactate,deterioration])
    df = pd.DataFrame(records,columns=['patient_id','time','hr','bp_sys','bp_dia','spo2','rr','temp','wbc','creatinine','lactate','deterioration'])
    df.to_csv("app/synthetic_icu_data.csv", index=False)
    print("Synthetic ICU dataset generated.")
