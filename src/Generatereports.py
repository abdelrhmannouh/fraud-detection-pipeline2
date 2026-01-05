import os
import pandas as pd
from src.sus import RiskAnalyzer

class GenerateReports:
    def __init__(self, df, analyzer, output_dir=None):
        self.df = df
        self.analyzer = analyzer
        self.output_dir = output_dir or "GeneratedReports"
        os.makedirs(self.output_dir, exist_ok=True)

    def Flagged_csv(self):
        path = os.path.join(self.output_dir, "Flagged.csv")
        flagged = self.df[self.df["isFlaggedFraud"] == 1]
        flagged.to_csv(path, index=False)

    def customerRisk(self):
        df_1 = self.analyzer.compute_z_scores(self.df)
        df_2 = self.analyzer.classify_risk_band(df_1)
        customer_df = self.analyzer.customer_risk_bands(df_2)
        path = os.path.join(self.output_dir, "customer_risk.csv")
        customer_df.to_csv(path, index=False)
