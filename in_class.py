import pandas as pd

df = pd.read_csv('national_parks_sample.csv')

# print(df.loc[
#     (df["Region"] == "Southeast") & 
#     (df['CampingAvailable'] == 'Yes'),
#     ["Park","StateOrStates", "AnnualVisitorsThousands", "TrailMiles"]
#     ].to_string(index=False))

print(
    df.query("Park == 'Everglades'")[
    ["Park", "Region","TrailMiles"]
    ].to_string(index=False))