"""
Read the CSV file into a pandas DataFrame.

Display the first 5 rows and basic information (.info(), .shape).

Identify if there are any missing values.
"""
import pandas as pd
df = pd.read_csv("heart.csv")
df.to_excel("heart_dataset.xlsx", index=False)
print(df.info())
print(df.shape)
print(df.head())
print(df.isna().sum()) 

