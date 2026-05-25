import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sample_data.csv")

print(df)

df = df.drop_duplicates()

df["Name"] = df["Name"].fillna("Unknown")

df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

df["Department"] = df["Department"].str.strip().str.title()

df.to_csv("cleaned_data.csv", index=False)

summary = df.describe(include="all")
summary.to_csv("report_summary.csv")

df["Department"].value_counts().plot(kind="bar")

plt.tight_layout()
plt.savefig("department_summary.png")

print("Done")