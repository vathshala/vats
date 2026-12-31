import pandas as pd
df = pd.read_csv("personal.csv")
print(df)
print("-----------------------")
print(df.nunique())
result = df[df["Age"] == 48]
print(result)
print("-----------------------")
qualify = df[df["Qualification"] == "Msc(IT)"]
print(qualify)