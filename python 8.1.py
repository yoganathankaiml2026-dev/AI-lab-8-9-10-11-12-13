import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def read_number(prompt):
    value = input(prompt).strip()
    return float(value) if value else np.nan

def read_text(prompt):
    value = input(prompt).strip()
    return value if value else np.nan

records = []
print("----- STUDENT PERFORMANCE DATA ENTRY -----")
print("(Press Enter to leave a value blank / missing)")
n = int(input("Enter number of student records: "))

for i in range(1, n + 1):
    print(f"\nRecord {i}")
    records.append({
        "Student_ID": read_text("Enter Student ID: "),
        "Name": read_text("Enter Name: "),
        "Department": read_text("Enter Department: "),
        "Attendance_Percentage": read_number("Enter Attendance Percentage: "),
        "Assignment_Score": read_number("Enter Assignment Score: "),
        "Exam_Score": read_number("Enter Exam Score: ")
    })

df = pd.DataFrame(records)

print("\n----- ORIGINAL DATASET -----")
print(df)
print("\nDataset Shape:", df.shape)

print("\n----- MISSING VALUES -----")
print(df.isnull().sum())
print("\nDuplicate Records:", df.duplicated().sum())

# Handle missing numerical values (median)
num_cols = df.select_dtypes(include=np.number).columns
for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

# Handle missing categorical values (mode)
cat_cols = df.select_dtypes(include="object").columns
for col in cat_cols:
    mode = df[col].mode()
    df[col] = df[col].fillna(mode[0] if len(mode) > 0 else "Unknown")

# Remove duplicate records
df.drop_duplicates(inplace=True)

# Calculate average score
df["Average_Score"] = df[["Assignment_Score", "Exam_Score"]].mean(axis=1)

# Classify student performance
df["Performance"] = pd.cut(
    df["Average_Score"],
    bins=[-1, 50, 70, 85, 100],
    labels=["Needs Improvement", "Average", "Good", "Excellent"]
)

print("\n----- CLEANED DATASET -----")
print(df)
print("\nCleaned Dataset Shape:", df.shape)

print("\n----- STATISTICAL SUMMARY -----")
print(df.describe().round(2))

dept_analysis = df.groupby("Department")["Exam_Score"].mean()
print("\n----- DEPARTMENT-WISE AVERAGE -----")
print(dept_analysis.round(2))

print("\n----- PERFORMANCE DISTRIBUTION -----")
print(df["Performance"].value_counts())

# Visualization 1: Department-wise average score
plt.figure(figsize=(8, 5))
dept_analysis.plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Department-wise Average Exam Score")
plt.xlabel("Department")
plt.ylabel("Average Exam Score")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

# Visualization 2: Student performance distribution
plt.figure(figsize=(8, 5))
df["Performance"].value_counts().plot(kind="bar", color="orange", edgecolor="black")
plt.title("Student Performance Distribution")
plt.xlabel("Performance Category")
plt.ylabel("Number of Students")
plt.xticks(rotation=15)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

print("\nData Cleaning and EDA Completed Successfully!")
plt.show()   # shows both charts (close one window to see the next)