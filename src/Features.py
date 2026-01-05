class FeatureEngineer:
    def __init__(self, df):
        self.df = df

    def transaction_count_per_customer(self):
        print("Transaction count per customer:")
        print(self.df.groupby("nameOrig")["amount"].count().head())
        print("\n")

    def transaction_summary(self):
        print("Total, average, and maximum transaction amounts per customer:")
        print(self.df.groupby("nameOrig")["amount"].agg(["sum", "mean", "max"]))
        print("\n")

    def daily_velocity(self):
        self.df["day"] = self.df["step"]/24
        self.df["day"] = self.df["day"].astype(int)
        print("Daily transaction velocity:")
        print(self.df.groupby("day")["amount"].count())
        print("\n")

    def rolling_statistics(self, window=3):
        self.df["Rolling_Mean"] = self.df["amount"].rolling(window=window).mean()
        self.df["Rolling_Max"] = self.df["amount"].rolling(window=window).max()
        print("Rolling statistics (first 10 rows):")
        print(self.df[["amount", "Rolling_Mean", "Rolling_Max"]].head(10))
        print("\n")

