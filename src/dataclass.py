import pandas as pd
import matplotlib.pyplot as plt
class datastore :
    def __init__(self ):
        self.df = None
    def load_data(self,df: pd.DataFrame):
        print("Loading data...")


        self.df = pd.read_csv(df)
        print ("data loaded Successfully")
        return self.df

    def summary(self):
        print("lets have a summary about our data")
        print("our numircal desription : ", self.df.describe())
        print("\nour columns is :", list(self.df.columns))
        print("\nour columns dtype : ", self.df.info)
        print("\n Number of flagged Fraud is ", int((self.df['isFlaggedFraud'] == 1).sum()))
        print("\nNumber of transactions that may be Fraud ", int((self.df['isFraud'] == 1).sum()))
        print("Thanks for reading our summary ")
    def clean_validate(self):
        if self.df.empty:
            print("Empty Data")
        elif list(self.df.columns) != ['step', 'type', 'amount', 'nameOrig', 'oldbalanceOrg', 'newbalanceOrig',
                                   'nameDest', 'oldbalanceDest', 'newbalanceDest', 'isFraud',
                                   'isFlaggedFraud']:
            print("Invalid Data Formate")
        print("cleaning data...")
        self.df = self.df.dropna()
        print("The data is cleaned <;")
