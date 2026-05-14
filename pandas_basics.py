# ================================
# Pandas Basics for Data Engineers
# ================================
import pandas as pd

# 1. READ CSV FILE
# One line instead of 10 lines before!
df = pd.read_csv("sample-data.csv")

print("--- Full Data ---")
print(df)

print("\n--- First 3 Rows ---")
print(df.head(3))

print("\n--- Column Names ---")
print(df.columns.tolist())

print("\n--- Data Shape ---")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\n--- Basic Statistics ---")
print(df.describe())

print("\n--- Average Salary ---")
print(df["salary"].mean())

print("\n--- Highest Salary ---")
print(df["salary"].max())

print("\n--- Lowest Salary ---")
print(df["salary"].min())

print("\n--- Filter: salary above 65000 ---")
high_earners = df[df["salary"] > 65000]
print(high_earners)

print("\n--- Group by Department ---")
dept_avg = df.groupby("department")["salary"].mean()
print(dept_avg)