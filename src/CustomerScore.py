
class CustomerScore:
    def __init__(self, df, enable_rolling=False, rolling_window=3):
        self.df = df.copy()
        self.enable_rolling = enable_rolling
        self.rolling_window = rolling_window

    def build_score(self):
        g = self.df.groupby("nameOrig")
        base = g["amount"].agg(txn_count="size", total_amount="sum", avg_amount="mean", max_amount="max")

        velocity = (
            self.df.groupby(["nameOrig", "step"]).size()
            .groupby("nameOrig").mean()
            .rename("velocity")
        )

        if self.enable_rolling:
            self.df = self.df.sort_values(["nameOrig", "step"])
            r_mean = (
                self.df.groupby("nameOrig")["amount"]
                .rolling(self.rolling_window, min_periods=1).mean()
                .reset_index(level=0, drop=True)
            )
            r_max = (
                self.df.groupby("nameOrig")["amount"]
                .rolling(self.rolling_window, min_periods=1).max()
                .reset_index(level=0, drop=True)
            )
            self.df["r_mean"] = r_mean
            self.df["r_max"] = r_max
            rolling = self.df.groupby("nameOrig")[["r_mean", "r_max"]].mean()
        else:
            rolling = pd.DataFrame(index=base.index, data={"r_mean": 0.0, "r_max": 0.0})

        score = (
            base.join(velocity, how="left")
            .join(rolling, how="left")
        )

        score["customer_score"] = (
            score["txn_count"].rank(pct=True) * 0.3 +
            score["total_amount"].rank(pct=True) * 0.3 +
            score["avg_amount"].rank(pct=True) * 0.15 +
            score["velocity"].fillna(0).rank(pct=True) * 0.15 +
            score["r_mean"].rank(pct=True) * 0.05 +
            score["r_max"].rank(pct=True) * 0.05
        )

        print(score.sort_values("customer_score", ascending=False).head(10))

    def print_reports(self):
        print("Transaction count per customer:")
        print(self.df.groupby("nameOrig")["amount"].count(), "\n")

        print("Total, average, and maximum transaction amounts per customer:")
        print(self.df.groupby("nameOrig")["amount"].agg(["sum", "mean", "max"]), "\n")

        print("Daily transaction velocity (using step):")
        print(self.df.groupby(["nameOrig", "step"]).size().groupby("nameOrig").mean(), "\n")

        if self.enable_rolling:
            self.df = self.df.sort_values(["nameOrig", "step"])
            r_mean = (
                self.df.groupby("nameOrig")["amount"]
                .rolling(self.rolling_window, min_periods=1).mean()
                .reset_index(level=0, drop=True)
            )
            r_max = (
                self.df.groupby("nameOrig")["amount"]
                .rolling(self.rolling_window, min_periods=1).max()
                .reset_index(level=0, drop=True)
            )
            self.df["Rolling_Mean"] = r_mean
            self.df["Rolling_Max"] = r_max
            print("Rolling statistics (first 10 rows):")
            print(self.df[["amount", "Rolling_Mean", "Rolling_Max"]].head(10), "\n")
        else:
            print("Rolling statistics disabled. Enable by setting enable_rolling=True.\n")
