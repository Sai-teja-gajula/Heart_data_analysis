"""
Group the data by sex and calculate:
average age,
average cholesterol,
average resting blood pressure (trestbps).
"""
import pandas as pd
df= pd.read_excel("heart_dataset.xlsx")
gender = (df.groupby("Sex", as_index=False).agg(
    Avg_age= ("Age", "mean"),
    Avg_Chol= ("Cholesterol", "mean"),
    Avg_bp = ("RestingBP", "mean")
)
)
print(gender)

"""
Group the data by target (heart-disease indicator) and calculate:

count of records,

average age,

average cholesterol,

average resting BP.

Sort each grouped result by the average cholesterol column (highest first).
"""
Target = (df.groupby("HeartDisease", as_index=False).agg(
    Count= ("HeartDisease", "count"),
    Avg_age= ("Age", "mean"),
    Avg_Chol= ("Cholesterol", "mean"),
    Avg_bp = ("RestingBP", "mean")
)
)
print(Target)

"""
Combine both grouped summaries into one DataFrame using pd.concat() (reset index).

Export everything into a single Excel workbook named heart_full_analysis.xlsx with these sheets:
Clean_Data
High_Cholesterol
Gender
Target
Combined_Summary
"""
gender["GroupType"] = "gender"
Target["GroupType"] = "Target"
Combined_Summary = pd.concat([gender, Target], ignore_index=True)
Combined_Summary.set_index("GroupType", inplace=True)
print(Combined_Summary)

