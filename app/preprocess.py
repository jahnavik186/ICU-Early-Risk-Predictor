import pandas as pd
import numpy as np

def compute_features(df):
    """
    df: DataFrame with columns: hr, bp_sys, bp_dia, spo2, rr, temp, labs...
    Returns: features with trends
    """
    features = []
    # Simple current vitals
    vitals = ['hr','bp_sys','bp_dia','spo2','rr','temp']
    for v in vitals:
        features.append(df[v].iloc[-1])  # last measurement
        features.append(df[v].diff().mean())  # trend
    # Lab features
    labs = ['wbc','creatinine','lactate']
    for lab in labs:
        features.append(df[lab].iloc[-1])
        features.append(df[lab].diff().mean())
    return np.array(features)
