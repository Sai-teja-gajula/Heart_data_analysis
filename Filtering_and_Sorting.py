"""
Create a subset of all patients over 50 years old who have cholesterol greater than 250.

Sort this subset by cholesterol in descending order.

Save this filtered data into a variable named high_chol.
"""
import pandas as pd
df = pd.read_excel("heart_dataset.xlsx")
high_chol=(
    df[(df["Age"]>50) & (df["Cholesterol"]>250)].sort_values("Cholesterol", ascending=False)
)
print(high_chol)