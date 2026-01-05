import pandas as pd
import numpy as np
class RiskAnalyzer:
    def __init__(self, z_threshold=3):
        self.z_threshold = z_threshold

    def compute_z_scores(self, df):
        mu = df["amount"].mean()
        sigma = df["amount"].std()
        df["z_score"] = (df["amount"] - mu) / sigma
        df["is_anomalous"] = (df["z_score"].abs() > self.z_threshold).astype(int)
        return df

    def classify_risk_band(self, df):
        bins = [-np.inf, 1, 2, 3, np.inf]
        labels = ["Low", "Medium", "High", "Critical"]
        df["risk_band"] = pd.cut(df["z_score"].abs(), bins=bins, labels=labels)
        return df

    def customer_risk_bands(self, df):
        customer_df = df.groupby("nameOrig")["risk_band"].max().reset_index()
        return customer_df[customer_df["risk_band"] == "Critical"]
