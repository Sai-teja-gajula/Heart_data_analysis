import pandas as pd
df = pd.read_csv("heart.csv")
df.to_excel("heart_dataset.xlsx", index=False)
print(df.info())
print(df.shape)
print(df.head())
print(df.isna().sum()) 
high_chol=(
    df[(df["Age"]>50) & (df["Cholesterol"]>250)].sort_values("Cholesterol", ascending=False)
)
print(high_chol)

gender = (df.groupby("Sex", as_index=False).agg(
    Avg_age= ("Age", "mean"),
    Avg_Chol= ("Cholesterol", "mean"),
    Avg_bp = ("RestingBP", "mean")
)
)
print(gender)

Target = (df.groupby("HeartDisease", as_index=False).agg(
    Count= ("HeartDisease", "count"),
    Avg_age= ("Age", "mean"),
    Avg_Chol= ("Cholesterol", "mean"),
    Avg_bp = ("RestingBP", "mean")
)
)
print(Target)

gender["GroupType"] = "gender"
Target["GroupType"] = "Target"
Combined_Summary = pd.concat([gender, Target], ignore_index=True)
Combined_Summary.set_index("GroupType", inplace=True)
print(Combined_Summary)

with pd.ExcelWriter("heart_full_analysis.xlsx") as writer:
    df.to_excel(writer, sheet_name="Clean_Data", index=False)
    high_chol.to_excel(writer, sheet_name="High_Cholesterol", index=False)
    gender.to_excel(writer, sheet_name="Gender", index=False)
    Target.to_excel(writer, sheet_name="Target", index=False)
    Combined_Summary.to_excel(writer, sheet_name="Combined_Summary", index=False)




