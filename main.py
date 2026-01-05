from src.dataclass import datastore
from src.CustomerScore import CustomerScore
from src.Features import FeatureEngineer
from src.sus import RiskAnalyzer
from src.Generatereports import GenerateReports
import numpy as np
import pandas as pd
def menu() :
    print("""Welcome to the main menu
1. Load dataset(s)
2. Clean and validate data
3. Build features
4. Score customers
5. Flag suspicious transactions
6. Export reports
7. Display summary in console
0. Exit application
""")





def main():
    df_location = False
    while True:
        menu()
        try :
            choice = int(input("Enter your choice: "))
        except :
            print ("Invalid choice")
            continue

        match choice :
            case 0 :
                print ("Thanks for using this program ;)")
                c = input()
                break
            case 1 :
                df_location = input("enter data location: ")

                data = datastore()
                try :

                    df = data.load_data(df_location)
                    print (df.head())
                except :
                    print ("Invalid Location")

                c = input("back to main menu")
            case 2 :
                if df_location :
                    data.clean_validate()

                else :
                    print ("no data")
                c = input("back to main menu")
            case 3 :
                if df_location:
                    analysis = FeatureEngineer(df)

                    analysis.transaction_count_per_customer()
                    analysis.transaction_summary()
                    analysis.daily_velocity()
                    analysis.rolling_statistics()

                else :
                    print ("no data")
                c = input("back to main menu")
            case 4 :
                if df_location:
                    analysiss = CustomerScore(df, enable_rolling=False)
                    analysiss.print_reports()
                    analysiss.build_score()


                else :
                    print ("no data")
                c = input("back to main menu")
            case 5 :
                if df_location:
                    print ("please Wait")
                    analyzer = RiskAnalyzer()

                    df_1 = analyzer.compute_z_scores(df)
                    df_2 = analyzer.classify_risk_band(df_1)
                    customer_df = analyzer.customer_risk_bands(df_2)
                    print (customer_df.head())
                else :
                    print ("no data")
                c = input("back to main menu")
            case 6 :
                if df_location:
                    print("Enter the full path to the output directory:")
                    output_dir = input("Directory path: ").strip()

                    analyzer = RiskAnalyzer()
                    generate = GenerateReports(df, analyzer, output_dir)

                    print("""Welcome! What report do you want to create?
                    1 - Flagged Transactions
                    2 - Risky Users""")

                    try:
                        choice = int(input("Enter your choice: "))
                        if choice == 1:
                            generate.Flagged_csv()
                            print("Flagged transactions report saved.")
                        elif choice == 2:
                            generate.customerRisk()
                            print("Customer risk report saved.")
                        else:
                            print("Invalid choice.")
                    except Exception as e:
                        print(f"Error: {e}")

            case 7 :

                print (df_location)
                if df_location :
                    data.summary()
                    c = input("back to main menu")

                else :
                    print ("no data")
                    c = input("back to main menu")


if __name__ == "__main__":
    main()